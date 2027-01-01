#!/usr/bin/env python3
"""Style Lab round 9 item 4: beat-synced transition at the Romanian-DL -> Lateral Raise lift change (r9-4a whip, 4b zoom blur,
4c text glow pulse). Source output/multicam_version.mp4; span 26.1-30.1 s (120 frames); the real cut is between clip frames 59/60
(28.067 s, motion cut); nearest beat 28.100 s = clip frame 60 (0.033 s = 1 frame later). Effect window = clip frames 57-62 (cut in
the middle, beat frame = first incoming frame). Frames outside the window are the source PNGs untouched (hash-checked)."""
from __future__ import annotations
import hashlib, json, shutil, subprocess, sys
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from PIL import Image
import layered_title as LT, text_look as TL   # noqa: E402
from common import W, H, FPS                    # noqa: E402

SRC = ROOT / "output/multicam_version.mp4"; SONG = ROOT / "songs/alfonso_music_094Zku61.mp3"
START, DUR, NF = 26.1, 4.0, 120
SONG_START, BPM, OFFSET, VOL = 125.96, 160.14, 0.07, 0.85
CUT_F, BEAT_F, WIN0 = 60, 60, 57               # first incoming frame (real cut at 28.067 = frame 59/60 boundary), beat frame, window start
TEXT, TY, TWF = "LATERAL RAISE", 1180, 0.8     # incoming lift name, below the (absent) face: y 1180 inside safe 110-1500
N = 17                                          # blur samples
SCR = Path("/tmp/claude-0/s/132803510339/scratchpad/r9t")

def whip(img, val, direction):                  # direction -1 outgoing (slides left), +1 incoming (comes in from the right)
    a = np.asarray(img, dtype=np.float32); pad = int(0.7 * W)
    shift = direction * 0.5 * W * val; blur = 0.35 * W * val
    if val <= 0: return img
    p = np.pad(a, ((0, 0), (pad, pad), (0, 0)), mode="edge"); acc = np.zeros_like(a)
    for i in range(N):
        off = shift + blur * (i / (N - 1) - 0.5)
        x0 = int(round(pad - off)); acc += p[:, x0:x0 + W]
    return Image.fromarray(np.clip(acc / N + 0.5, 0, 255).astype(np.uint8))

def zoom(img, val):                             # radial punch-in blur: average of copies scaled 1+z0 .. 1+z0+zb about the centre
    if val <= 0: return img
    z0, zb = 0.10 * val, 0.14 * val; acc = np.zeros((H, W, 3), np.float32)
    for i in range(N):
        s = 1 + z0 + zb * i / (N - 1); w, h = round(W * s), round(H * s)
        r = img.resize((w, h), Image.BILINEAR); x, y = (w - W) // 2, (h - H) // 2
        acc += np.asarray(r.crop((x, y, x + W, y + H)), dtype=np.float32)
    return Image.fromarray(np.clip(acc / N + 0.5, 0, 255).astype(np.uint8))

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def main():
    cur = json.loads(subprocess.check_output(["node", str(Path(__file__).parent / "r9_transition_curves.js"), json.dumps({"fps": FPS})]))
    shutil.rmtree(SCR, ignore_errors=True); (SCR / "src").mkdir(parents=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{START}", "-i", str(SRC), "-t", f"{DUR}", "-vf", f"fps={FPS},scale={W}:{H}", "-an", str(SCR / "src/s%04d.png")], check=True)
    f = LT.fit_font(LT.SERIF, TEXT, int(W * TWF)); lay = LT.text_layer(TEXT, f, TY)
    beat_clip = (round((START + 125.96 - OFFSET) / (60 / BPM) + 1e-9) * 60 / BPM) - SONG_START + OFFSET - START
    for oid in ("r9-4a", "r9-4b", "r9-4c"):
        od = ROOT / "output/style_lab/r9" / oid; od.mkdir(parents=True, exist_ok=True); fd = SCR / oid; fd.mkdir()
        same = diff = 0
        for k in range(NF):
            sp = SCR / f"src/s{k+1:04d}.png"; img = Image.open(sp).convert("RGB"); w = k - WIN0; mod = False
            if oid in ("r9-4a", "r9-4b") and 0 <= w < 6:
                if oid == "r9-4a": img = whip(img, cur["whip"][w], -1 if w < 3 else 1)
                else: img = zoom(img, cur["zoom"][w])
                mod = True
            if oid == "r9-4c" and k >= BEAT_F:
                t = k - BEAT_F; boost = 2.0 * cur["pulse"][t] if t < 3 else 0.0
                al = 1.0 if t < 30 else max(0.0, 1 - (t - 30) / 6)       # shows 1 s, 6-frame fade out
                if al > 0:
                    L = TL.stack(lay, boost=boost)
                    if al < 1: L.putalpha(L.getchannel("A").point(lambda v: int(v * al)))
                    img = Image.alpha_composite(img.convert("RGBA"), L).convert("RGB"); mod = True
            img.save(fd / f"o{k+1:04d}.png")
            if not mod: same += int(sha(sp) == sha(fd / f"o{k+1:04d}.png")); diff += 1 - int(sha(sp) == sha(fd / f"o{k+1:04d}.png"))
        sk = {"r9-4a": BEAT_F, "r9-4b": BEAT_F, "r9-4c": BEAT_F + 1}[oid]
        Image.open(fd / f"o{sk+1:04d}.png").save(od / "clip.jpg", quality=92)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(fd / "o%04d.png"), "-ss", f"{SONG_START+START:.4f}", "-t", f"{DUR}", "-i", str(SONG),
                        "-af", f"volume={VOL},afade=t=in:d=0.05", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
                        "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-shortest", str(od / "clip.mp4")], check=True)
        piece = {"r9-4a": "whip pan, 6-frame horizontal motion-blur (GSAP power3.in out / power3.out in)", "r9-4b": "zoom blur, 6-frame radial punch-in blur (GSAP power2.in/out)",
                 "r9-4c": f"hard cut + 3-frame white-glow pulse on text only: '{TEXT}' (A2 look, glow boost x3 peak, footage untouched)"}[oid]
        (od / "meta.json").write_text(json.dumps({"id": oid, "item": "Beat transition", "piece": piece, "source": "output/multicam_version.mp4",
            "span_s": [START, START + DUR], "frames": NF, "lift_change": "Dumbbell Romanian Deadlift -> Seated Lateral Raise (overlay_props progress 28.067)",
            "real_cut_s": 28.067, "nearest_beat_s": round(START + beat_clip, 3), "beat_snap_s": round(START + beat_clip - 28.067, 3),
            "cut_frame_clip": CUT_F, "beat_frame_clip": BEAT_F, "effect_window_frames": [WIN0, WIN0 + 5] if oid != "r9-4c" else [BEAT_F, BEAT_F + 2],
            "outside_window_frames_unchanged": {"checked": same + diff, "byte_identical": same}, "bpm": BPM, "still_frame": sk,
            "audio": "songs/alfonso_music_094Zku61.mp3 from 125.96+span start, vol 0.85; original silent",
            "curves": "style-lab/round9/r9_transition_curves.js"}, indent=1))
        print(oid, "unchanged frames", same, "of", same + diff)
main()
