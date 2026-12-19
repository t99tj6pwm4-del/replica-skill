#!/usr/bin/env python3
"""Style Lab round 9, item 2: progress indicator, 3 options (r9-2a pill bar, r9-2b dots, r9-2c top-edge line).
Same 6 s span of output/multicam_version.mp4 (36.5-42.5 s: bright wall behind y100-200 at 38-40.5 s, no head at the top).
Look = config text_look (A2) through text_look.stack; progress geometry copied from remotion/src/Overlay.tsx ProgressBar."""
from __future__ import annotations
import json, subprocess, sys, shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from PIL import Image, ImageDraw, ImageFont
import text_look as TL                       # noqa: E402
from common import W, H, FPS                 # noqa: E402

SRC = ROOT / "output/multicam_version.mp4"
SONG = ROOT / "songs/alfonso_music_094Zku61.mp3"
START, DUR = 36.5, 6.0
SONG_START, BPM, OFFSET, VOL = 125.96, 160.14, 0.07, 0.85
P = 60 / BPM
NF = int(DUR * FPS)
SEGS = json.load(open(ROOT / "output/work/overlay_props.json"))["progress"]      # Hook + 4 lifts
LIFTS = SEGS[1:]
FONT = ImageFont.truetype(str(ROOT / "remotion/public/fonts/Montserrat.ttf"), 28)
try: FONT.set_variation_by_axes([800])
except Exception: pass
BAND = (0, 60, W, 260)                       # crop band for all indicator drawing (y60-260, safe: content y>=100)

def beats():
    b = (OFFSET - SONG_START - START) % P
    out = []
    while b < DUR: out.append(round(b, 4)); b += P
    return out
BEATS = beats()

def seg_geom(x0=56, x1=W - 56, gap=10):
    tot = SEGS[-1]["to"] - SEGS[0]["from"]; avail = (x1 - x0) - gap * (len(SEGS) - 1); x = x0; g = []
    for s in SEGS:
        w = avail * (s["to"] - s["from"]) / tot; g.append((x, x + w, s)); x += w + gap
    return g

def clampf(v): return max(0.0, min(1.0, v))

def bar_layer(t, cy, vis=1.0):
    """production geometry: done part solid 4 px (rounded), part to come 2 px hairline at 35 %."""
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for x0, x1, s in seg_geom():
        d.rectangle((x0, cy - 1, x1, cy), fill=(255, 255, 255, int(255 * .35)))
        f = clampf((t - s["from"]) / (s["to"] - s["from"]))
        if f > 0: d.rounded_rectangle((x0, cy - 2, x0 + (x1 - x0) * f, cy + 1), radius=2, fill=(255, 255, 255, 255))
    return L

def label_layer(t, cy):
    cur = next((s for s in SEGS if s["from"] <= t < s["to"]), SEGS[-1])
    txt = cur["label"].upper(); sp = 3
    w = sum(FONT.getlength(c) + sp for c in txt) - sp
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); x = 56
    for c in txt:
        d.text((x, cy), c, font=FONT, fill=(255, 255, 255, 255), anchor="lm"); x += FONT.getlength(c) + sp
    return L

def dots_layer(t, pulse):
    cur = next((i for i, s in enumerate(LIFTS) if s["from"] <= t < s["to"]), len(LIFTS) - 1)
    R, GAP, cy = 14, 40, 152
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    x0 = W / 2 - (len(LIFTS) - 1) * (2 * R + GAP) / 2
    for i in range(len(LIFTS)):
        cx = x0 + i * (2 * R + GAP); r = R
        if i < cur or (i == cur and False): d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, 255))
        elif i == cur:
            r = R * (1 + 0.30 * pulse); d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, 255))
        else:
            d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 255, 255, 255), width=3)
    return L

def pill(vis):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(L).rounded_rectangle((40, 110, W - 40, 214), radius=36, fill=(0, 0, 0, int(255 * 0.5 * vis)))
    return L

def scale_alpha(L, a):
    if a >= 1: return L
    A = L.getchannel("A").point(lambda v: int(v * a)); L = L.copy(); L.putalpha(A); return L

def stack_band(L, boost=0.0):
    c = L.crop(BAND); s = TL.stack(c, boost); out = Image.new("RGBA", (W, H), (0, 0, 0, 0)); out.paste(s, BAND[:2]); return out

def frame_overlay(key, t, c):
    a = c["appear"][int(round(t * FPS))] if False else c["_a"]
    if key == "a":
        base = bar_layer(t, 134); lab = label_layer(t, 176)
        up = Image.alpha_composite(base, lab)
        return Image.alpha_composite(pill(a), scale_alpha(stack_band(up), a))
    if key == "b":
        return scale_alpha(stack_band(dots_layer(t, c["_p"]), 0), a) if False else scale_alpha(stack_band(dots_layer(t, c["_p"]), 0.5 * c["_p"] if False else 0.0), a)
    if key == "c":
        return scale_alpha(stack_band(bar_layer(t, 115)), a)

def main():
    arg = json.dumps({"fps": FPS, "n": NF, "beats": BEATS, "P": P})
    curves = json.loads(subprocess.check_output(["node", str(Path(__file__).parent / "r9_progress_curves.js"), arg]))
    tmp = ROOT / "output/style_lab/r9/_tmp_prog"; shutil.rmtree(tmp, ignore_errors=True)
    for oid, key in (("r9-2a", "a"), ("r9-2b", "b"), ("r9-2c", "c")):
        od = ROOT / "output/style_lab/r9" / oid; od.mkdir(parents=True, exist_ok=True)
        fd = tmp / oid; fd.mkdir(parents=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{START:.4f}", "-i", str(SRC), "-t", f"{DUR}", "-vf", f"fps={FPS},scale={W}:{H}", "-an", str(fd / "s%04d.png")], check=True)
        for k in range(NF):
            t = k / FPS; img = Image.open(fd / f"s{k+1:04d}.png").convert("RGBA")
            c = {"_a": curves["appear"][k], "_p": curves["pulse"][k]}
            img = Image.alpha_composite(img, frame_overlay(key, START + t, c)); img.convert("RGB").save(fd / f"o{k+1:04d}.png")
        sk = int(2.0 * FPS)    # source 38.5 s: bright wall behind the indicator
        Image.open(fd / f"o{sk+1:04d}.png").convert("RGB").save(od / "clip.jpg", quality=92)
        ss = SONG_START + START
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(fd / "o%04d.png"), "-ss", f"{ss:.4f}", "-t", f"{DUR}", "-i", str(SONG),
                        "-af", f"volume={VOL},afade=t=in:d=0.05", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
                        "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-shortest", str(od / "clip.mp4")], check=True)
        pieces = {"a": "Progress bar (5 segments, production geometry) + label on a black 50% rounded pill (x40-1040, y110-214, r36)",
                  "b": "4 white dots, one per lift: filled = done, current pulses on the beat (radius +30%), hollow ring = still to come; centred y152",
                  "c": "thin white progress line at y112-118 (4 px done / 2 px hairline to come, 5 segments, full width 56-1024), no label"}
        (od / "meta.json").write_text(json.dumps({"id": oid, "item": "Progress indicator", "piece": pieces[key], "source": "output/multicam_version.mp4",
            "span_s": [START, START + DUR], "frames": NF, "still_frame": sk, "beats_clip_s": BEATS[:4], "bpm": BPM,
            "state": "lift 2 (Seated Lateral Raise) in progress: hook + lift 1 done",
            "bright": "wall behind y100-200 luma ~150 at 38-40.5 s (mean 120-160), dark before/after",
            "look": "A2 white glow via text_look.stack (shadow 40/35, wide 16/30, tight 4/60); Montserrat 800 28 px label (a only)",
            "face": "face_map: no head at the top 36-42.5 s (head y328-590 at 38-40.5); indicator y110-214, inside safe 110-1500 except pill/line edge (line y112-118 inside)",
            "audio": "his song from 125.96+span start, vol 0.85; original silent",
            "motion": "GSAP 3.13 paused timelines (style-lab/round9/r9_progress_curves.js): fade-in power3.out 0.45 s, dot pulse on the beat"}, indent=1))
    shutil.rmtree(tmp, ignore_errors=True)
main()
