#!/usr/bin/env python3
"""Style Lab round 9, item 1: front-only two-word exercise title, 3 options (r9-1a/b/c). Reads production helpers
(layered_title fit_font/text_layer, text_look stack) without editing them, so the base look is identical to a
production front_only title: BULGARIAN / SPLIT SQUAT, width_frac 0.8, first_y 740, last_y 955, A2 white glow, 5% push."""
from __future__ import annotations
import json, subprocess, sys, shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from PIL import Image
import layered_title as LT, text_look as TL   # noqa: E402
from common import W, H, FPS                    # noqa: E402

SRC = ROOT / "output/multicam_version.mp4"
SONG = ROOT / "songs/alfonso_music_094Zku61.mp3"
START, DUR = 1492 / FPS, 5.0                    # the production window start (49.733 s), 5 s, same for all three
SONG_START, BPM, OFFSET, VOL = 125.96, 160.14, 0.07, 0.85
P = 60 / BPM
FIRST, LAST, Y1, Y2, WF = "BULGARIAN", "SPLIT SQUAT", 740, 955, 0.8
FRONT_PUSH, DRIFT = 0.05, 12                    # config titles.parallax
NF = int(DUR * FPS)
beat0 = (OFFSET - SONG_START - START) % P       # first beat after the clip start, clip time
b1 = beat0 + P if beat0 < 0.3 else beat0
b2 = b1 + P
HOLD_END = NF / FPS
PUSH_DUR = 1.8

def prep(text, y):
    f = LT.fit_font(LT.SERIF, text, int(W * WF))
    lay = TL.stack(LT.text_layer(text, f, y))
    return lay, f

def ease_out(t): t = min(1, max(0, t)); return 1 - (1 - t) ** 2

def place(lay, cy, scale, dy, alpha=1.0):
    """scale about (W/2, cy), shift dy; lay is a full-canvas RGBA."""
    bb = lay.getbbox()
    crop = lay.crop(bb)
    w, h = max(1, round(crop.width * scale)), max(1, round(crop.height * scale))
    crop = crop.resize((w, h), Image.BICUBIC)
    if alpha < 1:
        a = crop.getchannel("A").point(lambda v: int(v * alpha)); crop.putalpha(a)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cx0, cy0 = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
    nx = W / 2 + (cx0 - W / 2) * scale; ny = cy + (cy0 - cy) * scale + dy
    out.paste(crop, (round(nx - w / 2), round(ny - h / 2)), crop)
    return out

def accent(frac):
    """thin white line between the words in the same glow look; frac 0..1 draws out from the centre."""
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    full = int(W * 0.8 * 0.55); half = int(full * frac / 2); cy = (Y1 + Y2) // 2
    if half < 1: return L
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for x in range(W // 2 - half, W // 2 + half):
        for y in range(cy - 2, cy + 2): lay.putpixel((x, y), (255, 255, 255, 255))
    return TL.stack(lay)

def main():
    arg = json.dumps({"fps": FPS, "n": NF, "b1": b1, "b2": b2, "hold_end": HOLD_END})
    curves = json.loads(subprocess.check_output(["node", str(Path(__file__).parent / "r9_front_title_curves.js"), arg]))
    l1, _ = prep(FIRST, Y1); l2, _ = prep(LAST, Y2)
    tmp = ROOT / "output/style_lab/r9/_tmp_frames"; shutil.rmtree(tmp, ignore_errors=True)
    for oid, key in (("r9-1a", "a"), ("r9-1b", "b"), ("r9-1c", "c")):
        od = ROOT / "output/style_lab/r9" / oid; od.mkdir(parents=True, exist_ok=True)
        fd = tmp / oid; fd.mkdir(parents=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{START:.4f}", "-i", str(SRC), "-t", f"{DUR}", "-vf", f"fps={FPS},scale={W}:{H}", "-an", str(fd / "s%04d.png")], check=True)
        best, bestk = None, 0
        for k in range(NF):
            t = k / FPS; c = curves[key][k]
            img = Image.open(fd / f"s{k+1:04d}.png").convert("RGBA")
            since = t - b1
            ph = ease_out(since / PUSH_DUR) if since >= 0 else 0
            push = 1 + FRONT_PUSH * ph
            s1 = s2 = push; a1 = a2 = 1.0
            d1, d2 = -DRIFT * ph, DRIFT * ph                     # production: first word up, last word down
            vis1 = vis2 = since >= 0
            if key == "b":
                d1, d2 = -c["d"], c["d"]
            if key == "c":
                s1 *= max(0.01, c["s1"]); s2 *= max(0.01, c["s2"]); a1, a2 = c["a1"], c["a2"]
                vis1, vis2 = t >= b1, t >= b2
            if vis1: img = Image.alpha_composite(img, place(l1, Y1, s1, d1, a1))
            if vis2: img = Image.alpha_composite(img, place(l2, Y2, s2, d2, a2))
            if key == "a" and c["line"] > 0 and vis1:
                img = Image.alpha_composite(img, accent(c["line"]))
            img.convert("RGB").save(fd / f"o{k+1:04d}.png")
        # strongest frame: all words in, line / drift complete
        sk = {"a": min(NF - 1, int((b2 + 0.7) * FPS)), "b": NF - 8, "c": int((b2 + 0.4) * FPS)}[key]
        shutil.copy(fd / f"o{sk+1:04d}.png", fd / "still.png")
        Image.open(fd / "still.png").convert("RGB").save(od / "clip.jpg", quality=92)
        ss = SONG_START + START
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(fd / "o%04d.png"), "-ss", f"{ss:.4f}", "-t", f"{DUR}", "-i", str(SONG),
                        "-af", f"volume={VOL},afade=t=in:d=0.05", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
                        "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-shortest", str(od / "clip.mp4")], check=True)
        meta = {"id": oid, "item": "Front-only title", "text": [FIRST, LAST], "source": "output/multicam_version.mp4",
                "span_s": [round(START, 3), round(START + DUR, 3)], "frames": NF, "beats_clip_s": {"b1": round(b1, 3), "b2": round(b2, 3)},
                "bpm": BPM, "look": "A2 white glow via text_look.stack, Montserrat Black, width_frac 0.8, y 740 / 955 (as the production front_only title), 5% push",
                "face": "face_map: no head visible 49-56 s; text y 740-955 inside safe 110-1500", "still_frame": sk,
                "audio": "songs/alfonso_music_094Zku61.mp3 from 125.96+span start, vol 0.85; original silent",
                "motion": "GSAP 3.13 paused timelines sought per frame (style-lab/round9/r9_front_title_curves.js)"}
        (od / "meta.json").write_text(json.dumps(meta, indent=1))
    shutil.rmtree(tmp, ignore_errors=True)
main()
