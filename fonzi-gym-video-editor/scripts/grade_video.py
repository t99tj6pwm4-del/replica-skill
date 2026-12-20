#!/usr/bin/env python3
"""Alfonso's colour grade (his Lightroom edit, 2026-12-12), free and local: numpy .cube LUT + ffmpeg.

    python3 scripts/grade_video.py [--in output/multicam_version.mp4] [--out FILE] [--preview] [--ss S --t T]

Settings live in config/alfonso_grade.json (Lightroom slider values). Order, as in Lightroom:
 1. white balance (temp, tint)  2. tone (contrast S-curve, highlights, shadows, whites, blacks)
 3. 8-band HSL colour mix       4. vibrance + saturation          5. vignette (ffmpeg filter, after the LUT)
The LUT (33^3) is written to config/alfonso_grade.cube (reusable in CapCut). Picture only: audio is copied.

Default (pipeline): grades output/multicam_version.mp4 IN PLACE, first copying the original to
output/multicam_version_ungraded.mp4. Runs once: if the _ungraded copy exists and is newer than the
multicam file it prints 'already graded' and exits 0. Marker: output/work/grade.json.
Run it after Multicam and BEFORE Text/Visuals/title masks (those read multicam_version.mp4).
--preview : write a short graded test clip to output/work/grade_preview.mp4 (use --ss/--t), touch nothing else.
--out FILE: grade to FILE, leave the input alone (no in-place swap).
"""
from __future__ import annotations

import argparse
import hashlib
import shutil
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from common import FPS, OUT, ROOT, WORK, die, load_json, probe, rel, run, save_json  # noqa: E402

CFG = ROOT / "config" / "alfonso_grade.json"
CUBE = ROOT / "config" / "alfonso_grade.cube"
N = 33
BANDS = ["red", "orange", "yellow", "green", "aqua", "blue", "purple", "magenta"]


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def _smooth(x):
    x = np.clip(x, 0.0, 1.0)
    return x * x * (3 - 2 * x)


def _bump(x, c, w):
    return _smooth(1 - np.abs(x - c) / w)


# ---- colour space helpers (vectorised, last axis = 3) ----
def rgb_to_hsl(c):
    r, g, b = c[..., 0], c[..., 1], c[..., 2]
    mx, mn = c.max(-1), c.min(-1)
    l = (mx + mn) / 2
    d = mx - mn
    s = np.where(d < 1e-9, 0.0, d / np.maximum(1 - np.abs(2 * l - 1), 1e-9))
    dd = np.maximum(d, 1e-9)
    h = np.where(mx == r, ((g - b) / dd) % 6, np.where(mx == g, (b - r) / dd + 2, (r - g) / dd + 4)) * 60.0
    h = np.where(d < 1e-9, 0.0, h)
    return h % 360.0, np.clip(s, 0, 1), l


def hsl_to_rgb(h, s, l):
    c = (1 - np.abs(2 * l - 1)) * s
    hp = (h % 360.0) / 60.0
    x = c * (1 - np.abs(hp % 2 - 1))
    z = np.zeros_like(c)
    sel = [(hp < 1, (c, x, z)), (hp < 2, (x, c, z)), (hp < 3, (z, c, x)),
           (hp < 4, (z, x, c)), (hp < 5, (x, z, c)), (hp >= 5, (c, z, x))]
    r = np.select([m for m, _ in sel], [v[0] for _, v in sel])
    g = np.select([m for m, _ in sel], [v[1] for _, v in sel])
    b = np.select([m for m, _ in sel], [v[2] for _, v in sel])
    m0 = l - c / 2
    return np.stack([r + m0, g + m0, b + m0], -1)


def band_weights(h, centres):
    """Triangular blend between neighbouring band centres (circular). Returns (..., 8) summing to 1."""
    cs = np.array(centres, float)
    order = np.argsort(cs)
    w = np.zeros(h.shape + (len(cs),))
    for k in range(len(cs)):
        i = order[k]
        prev, nxt = cs[order[k - 1]], cs[order[(k + 1) % len(cs)]]
        d_prev = (cs[i] - prev) % 360 or 360
        d_next = (nxt - cs[i]) % 360 or 360
        dh = (h - cs[i] + 180) % 360 - 180            # signed distance to this centre
        w[..., i] = np.where(dh <= 0, np.clip(1 + dh / d_prev, 0, 1), np.clip(1 - dh / d_next, 0, 1))
    return w


# ---- the grade ----
def grade_rgb(x: np.ndarray, cfg: dict) -> np.ndarray:
    ap, L, C, M = cfg["approximation"], cfg["light"], cfg["color"], cfg["color_mix"]
    x = x.copy()
    # 1. white balance: temp < 0 = cooler (red down, blue up); tint > 0 = magenta (green down)
    t, ti = C["temp"] / 100.0, C["tint"] / 100.0
    x[..., 0] *= 1 + ap["wb_gain_per_slider"] * t
    x[..., 2] *= 1 - ap["wb_gain_per_slider"] * t
    x[..., 1] *= 1 - ap["tint_gain_per_slider"] * ti
    x = np.clip(x, 0, 1)
    # 2. tone curve, per channel: S-curve contrast + smooth lobes for blacks/shadows/highlights/whites
    a = L["contrast"] / 100.0 * ap["contrast_s_amount_at_100"] * 0.5 / 1.0
    x = x - a * np.sin(2 * np.pi * x) / (2 * np.pi)
    amp = ap["tone_lobe_amp"]
    d = (L["blacks"] / 100 * amp["blacks"] * (1 - _smooth(x / 0.25))
         + L["shadows"] / 100 * amp["shadows"] * _bump(x, 0.25, 0.30)
         + L["highlights"] / 100 * amp["highlights"] * _bump(x, 0.75, 0.30)
         + L["whites"] / 100 * amp["whites"] * _smooth((x - 0.75) / 0.25))
    x = np.clip(x + d + L["exposure"] * 0.1, 0, 1)
    # 3. HSL colour mix
    h, s, l = rgb_to_hsl(x)
    w = band_weights(h, [ap["band_centres_deg"][b] for b in BANDS])
    dh = sum(w[..., i] * M[b]["hue"] for i, b in enumerate(BANDS)) / 100 * ap["hue_slider_100_deg"]
    ds = sum(w[..., i] * M[b]["sat"] for i, b in enumerate(BANDS)) / 100
    dl = sum(w[..., i] * M[b]["lum"] for i, b in enumerate(BANDS)) / 100 * ap["lum_slider_100_hsl_l"]
    chroma_w = np.clip(s / 0.15, 0, 1)                 # greys have no hue: fade the hue/lum moves in
    h = h + dh * chroma_w
    s = np.clip(s * (1 + ds), 0, 1)
    l = np.clip(l + dl * chroma_w, 0, 1)
    # 4. global saturation, then vibrance (negative = low-saturation colours lose more)
    s = np.clip(s * (1 + C["saturation"] / 100), 0, 1)
    s = np.clip(s * (1 + C["vibrance"] / 100 * (1 - s)), 0, 1)
    return np.clip(hsl_to_rgb(h, s, l), 0, 1)


def build_lut(cfg: dict) -> str:
    g = np.linspace(0, 1, N)
    b, gg, r = np.meshgrid(g, g, g, indexing="ij")     # .cube order: red fastest, then green, then blue
    grid = np.stack([r, gg, b], -1).reshape(-1, 3)
    y = grade_rgb(grid, cfg)
    lines = ['# Alfonso grade (Lightroom edit 2026-12-12), generated by scripts/grade_video.py',
             'TITLE "Alfonso grade"', f"LUT_3D_SIZE {N}", "DOMAIN_MIN 0 0 0", "DOMAIN_MAX 1 1 1"]
    lines += [f"{p[0]:.6f} {p[1]:.6f} {p[2]:.6f}" for p in y]
    CUBE.parent.mkdir(parents=True, exist_ok=True)
    CUBE.write_text("\n".join(lines) + "\n")
    return sha256(CUBE)


def vf_chain(cfg: dict) -> str:
    v = cfg["approximation"]["vignette_ffmpeg"]
    return ("scale=in_range=tv:in_color_matrix=bt709:out_range=pc,format=gbrp,"
            f"lut3d=file={CUBE}:interp=tetrahedral,"
            "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,"
            f"vignette=angle={v['angle_rad']}:mode={v['mode']}")


def encode(src: Path, dst: Path, cfg: dict, ss=None, t=None):
    cmd = ["ffmpeg", "-v", "error", "-y"]
    if ss is not None:
        cmd += ["-ss", ss]
    cmd += ["-i", src]
    if t is not None:
        cmd += ["-t", t]
    cmd += ["-vf", vf_chain(cfg), "-r", FPS, "-c:v", "libx264", "-crf", 16, "-preset", "medium", "-pix_fmt", "yuv420p",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
            "-c:a", "copy", "-movflags", "+faststart", dst]
    run(cmd)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", default=str(OUT / "multicam_version.mp4"))
    ap.add_argument("--out", default=None)
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--ss", default=None)
    ap.add_argument("--t", default=None)
    a = ap.parse_args()
    cfg = load_json(CFG)
    src = Path(a.inp).resolve()
    if not src.exists():
        die(f"missing input {rel(src)}")
    lut_sha = build_lut(cfg)
    print(f"LUT written: {rel(CUBE)} ({N}^3, sha256 {lut_sha[:12]})")

    if a.preview:
        dst = Path(a.out) if a.out else WORK / "grade_preview.mp4"
        dst.parent.mkdir(parents=True, exist_ok=True)
        encode(src, dst, cfg, a.ss, a.t or "5")
        print(f"preview {rel(dst)}")
        return
    if a.out:
        dst = Path(a.out)
        dst.parent.mkdir(parents=True, exist_ok=True)
        encode(src, dst, cfg, a.ss, a.t)
        print(f"graded {rel(dst)}")
        return

    # pipeline mode: in place, once
    ungraded = src.with_name(src.stem + "_ungraded" + src.suffix)
    mark = load_json(WORK / "grade.json", default={})
    st = src.stat()
    if mark.get("graded_mtime_ns") == st.st_mtime_ns and mark.get("graded_size") == st.st_size:
        print("already graded")                      # the file on disk is the one we wrote
        return
    if ungraded.exists() and ungraded.stat().st_mtime > st.st_mtime:
        print("already graded")                      # original copy is newer than the multicam file
        return
    src_sha = sha256(src)
    shutil.copy2(src, ungraded)
    tmp = src.with_name(src.stem + "_gradetmp" + src.suffix)
    encode(ungraded, tmp, cfg)
    tmp.replace(src)
    # the swapped-in file is newer than the _ungraded copy
    info = probe(src)
    st = src.stat()
    save_json(WORK / "grade.json", {"lut": rel(CUBE), "lut_sha256": lut_sha, "config": rel(CFG),
                                    "source_sha256": src_sha, "source": rel(ungraded),
                                    "graded_duration": info["duration"],
                                    "graded_mtime_ns": st.st_mtime_ns, "graded_size": st.st_size,
                                    "graded_at": time.strftime("%Y-%m-%dT%H:%M:%S")})
    print(f"graded in place: {rel(src)} (original kept as {rel(ungraded)})")


if __name__ == "__main__":
    main()
