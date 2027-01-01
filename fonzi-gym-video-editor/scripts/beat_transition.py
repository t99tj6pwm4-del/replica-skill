#!/usr/bin/env python3
"""Round 9 beat transition at every lift change (Alfonso 2026-12-19: kept r9-4a whip pan and r9-4b zoom blur, ROTATED per
video via config round9.transition; "off" = plain cuts). One effect per cut, 6 frames around the cut (3 outgoing, 3
incoming); every other frame stays byte-identical. The footage cut itself never moves (cuts already sit on the song
grid). Only joins between two DIFFERENT lifts get it (not the hook, not the outro).

    python3 scripts/beat_transition.py [--check]     # --check prints the joins it would touch
Runs inside render_final.py right after the effects pass (picture only, audio copied). Looks: style-lab/round9/r9_transition.py.
"""
from __future__ import annotations

import shutil
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
from common import FPS, H, W, WORK, load_json, probe, run  # noqa: E402
import round9_style  # noqa: E402

N = 17                                    # blur samples
CURVES = {"whip": [0.0123, 0.1975, 1.0, 1.0, 0.1975, 0.0123],      # GSAP power3.in / power3.out over 3 + 3 frames
          "zoom": [0.037, 0.2963, 1.0, 1.0, 0.2963, 0.037]}
PRE = 3                                   # frames before the cut that belong to the effect


def whip(img: Image.Image, val: float, direction: int) -> Image.Image:
    """direction -1 outgoing (slides left), +1 incoming (comes in from the right): horizontal motion blur, edge fill."""
    if val <= 0:
        return img
    a = np.asarray(img, dtype=np.float32)
    pad = int(0.7 * W)
    shift, blur = direction * 0.5 * W * val, 0.35 * W * val
    p = np.pad(a, ((0, 0), (pad, pad), (0, 0)), mode="edge")
    acc = np.zeros_like(a)
    for i in range(N):
        x0 = int(round(pad - (shift + blur * (i / (N - 1) - 0.5))))
        acc += p[:, x0:x0 + W]
    return Image.fromarray(np.clip(acc / N + 0.5, 0, 255).astype(np.uint8))


def zoom(img: Image.Image, val: float) -> Image.Image:
    """Radial punch-in blur: the average of copies scaled 1+z0 .. 1+z0+zb about the centre."""
    if val <= 0:
        return img
    z0, zb = 0.10 * val, 0.14 * val
    acc = np.zeros((H, W, 3), np.float32)
    for i in range(N):
        s = 1 + z0 + zb * i / (N - 1)
        w, h = round(W * s), round(H * s)
        r = img.resize((w, h), Image.BILINEAR)
        x, y = (w - W) // 2, (h - H) // 2
        acc += np.asarray(r.crop((x, y, x + W, y + H)), dtype=np.float32)
    return Image.fromarray(np.clip(acc / N + 0.5, 0, 255).astype(np.uint8))


def lift_joins(cm: dict) -> list[float]:
    """Cut-time joins where one LIFT hands over to a different one (the hook and the outro are no lifts)."""
    segs = cm.get("segments") or []
    out = []
    for prev, cur in zip(segs, segs[1:]):
        if prev.get("exercise") and cur.get("exercise") and prev["exercise"] != cur["exercise"]:
            out.append(float(cur["out_start"]))
    return out


def apply(base: Path, out: Path) -> dict | None:
    style = round9_style.pick("transition")
    if not style:
        return None
    cm = load_json(WORK / "cut_map.json", default={})
    joins = lift_joins(cm)
    if not joins:
        return None
    dur = probe(base)["duration"]
    nfr = int(round(dur * FPS))
    tmp = WORK / "beat_tr_tmp"
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True)
    patches, info = [], []
    for n, j in enumerate(joins):
        c = int(round(j * FPS))
        f0 = c - PRE
        if f0 < 0 or f0 + 6 > nfr:
            continue
        d = tmp / f"w{n}"
        d.mkdir()
        run(["ffmpeg", "-v", "error", "-y", "-i", base, "-vf",
             f"trim=start_frame={f0}:end_frame={f0 + 6},setpts=PTS-STARTPTS,scale={W}:{H}", "-fps_mode", "passthrough",
             d / "s%d.png"])
        for w in range(6):
            sp = d / f"s{w + 1}.png"
            img = Image.open(sp).convert("RGB")
            img = whip(img, CURVES["whip"][w], -1 if w < 3 else 1) if style == "whip" else zoom(img, CURVES["zoom"][w])
            img.save(d / f"o{w + 1}.png")
        patch = tmp / f"patch{n}.mp4"
        run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", d / "o%d.png", "-c:v", "libx264",
             "-preset", "medium", "-crf", "10", "-pix_fmt", "yuv420p", patch])
        patches.append((patch, f0))
        info.append({"at": round(j, 3), "frames": [f0, f0 + 5], "style": style})
    if not patches:
        shutil.rmtree(tmp, ignore_errors=True)
        return None
    # frame-exact splice in ONE graph: base pieces between the patches (trim by frame index) + the patches, concat, one
    # re-encode (an overlay+enable graph silently did nothing on long files: measured 2026-12-20)
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", base]
    for p, _ in patches:
        cmd += ["-i", p]
    fc, labels, pos = [], [], 0
    for i, (_, f0) in enumerate(patches, 1):
        if f0 > pos:
            fc.append(f"[0:v]trim=start_frame={pos}:end_frame={f0},setpts=PTS-STARTPTS,fps={FPS},format=yuv420p[b{i}]")
            labels.append(f"[b{i}]")
        fc.append(f"[{i}:v]setpts=PTS-STARTPTS,fps={FPS},format=yuv420p[q{i}]")
        labels.append(f"[q{i}]")
        pos = f0 + 6
    if pos < nfr:
        fc.append(f"[0:v]trim=start_frame={pos}:end_frame={nfr},setpts=PTS-STARTPTS,fps={FPS},format=yuv420p[bz]")
        labels.append("[bz]")
    fc.append("".join(labels) + f"concat=n={len(labels)}:v=1:a=0[vout]")
    cmd += ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "0:a?", "-c:v", "libx264", "-preset", "medium",
            "-crf", "15", "-c:a", "copy", "-t", f"{dur:.3f}", out]
    run(cmd)
    shutil.rmtree(tmp, ignore_errors=True)
    if abs(probe(out)["duration"] - dur) > 0.1:
        sys.exit("beat transition changed the video length: not passing it on")
    return {"style": style, "joins": info}


if __name__ == "__main__":
    if "--check" in sys.argv:
        cm = load_json(WORK / "cut_map.json", default={})
        print("style:", round9_style.pick("transition", record=False), "| lift joins:", lift_joins(cm))
