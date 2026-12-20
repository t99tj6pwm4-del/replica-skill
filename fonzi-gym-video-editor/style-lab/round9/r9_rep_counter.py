#!/usr/bin/env python3
"""Style Lab round 9, item 3: rep counter pop-up, 3 options (r9-3a big number + REP, r9-3b 12 ticks + growing number, r9-3c 'N / 12' digit roll).
Span 42.2-48.2 s of output/multicam_version.mp4 (lateral raise in progress, torso only, no head in frame). Look = text_look.stack (A2).
Tick every 2nd beat of the 160.14 bpm grid (half-time = one rep per 0.749 s). Curves: GSAP in node (r9_rep_curves.js), drawn with PIL."""
from __future__ import annotations
import json, subprocess, sys, shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from PIL import Image, ImageDraw, ImageFont
import text_look as TL                       # noqa: E402
from common import W, H, FPS                 # noqa: E402

SRC = ROOT / "output/multicam_version.mp4"; SONG = ROOT / "songs/alfonso_music_094Zku61.mp3"
START, DUR = 42.2, 6.0
SONG_START, BPM, OFFSET, VOL = 125.96, 160.14, 0.07, 0.85
P = 60 / BPM; NF = int(DUR * FPS); TOTAL = 12
FONTP = str(ROOT / "remotion/public/fonts/Montserrat.ttf")
def font(sz, wt):
    f = ImageFont.truetype(FONTP, sz)
    try: f.set_variation_by_axes([wt])
    except Exception: pass
    return f
SLOT = (40, 330, 640, 690)       # crop region (slot x56-560 y380-640 plus blur margin); left side, y inside safe 110-1500, below any top indicator
OX, OY = SLOT[0], SLOT[1]

def beats():
    b = (OFFSET - SONG_START - START) % P; out = []
    while b < DUR: out.append(round(b, 4)); b += P
    return out
BEATS = beats()
TICKS = [b for i, b in enumerate(BEATS) if i % 2 == 0 and b > 0.5][:TOTAL]   # every 2nd beat = one rep

def layer(): return Image.new("RGBA", (SLOT[2] - SLOT[0], SLOT[3] - SLOT[1]), (0, 0, 0, 0))
def scaled_text(txt, f, scale, anchor_xy, anchor="ls", sp=0):
    """draw txt at font f scaled about its anchor point; returns RGBA layer (slot size)."""
    L = layer(); tmp = Image.new("RGBA", (700, 500), (0, 0, 0, 0)); d = ImageDraw.Draw(tmp)
    d.text((350, 350), txt, font=f, fill=(255, 255, 255, 255), anchor=anchor)
    if scale != 1:
        tmp = tmp.resize((max(1, int(700 * scale)), max(1, int(500 * scale))), Image.LANCZOS)
    ox = anchor_xy[0] - int(350 * scale); oy = anchor_xy[1] - int(350 * scale)
    L.alpha_composite(tmp, (max(ox, 0), max(oy, 0)), (max(-ox, 0), max(-oy, 0))) if ox >= 0 and oy >= 0 else L.paste(tmp, (ox, oy), tmp)
    return L

def with_alpha(L, a):
    A = L.getchannel("A").point(lambda v: int(v * max(0, min(1, a)))); L = L.copy(); L.putalpha(A); return L

F_LAB = font(34, 800)
def rep_label(a):
    L = layer(); d = ImageDraw.Draw(L); x = 16 + 0
    for c in "REP":
        d.text((x, 52), c, font=F_LAB, fill=(255, 255, 255, 255), anchor="ls"); x += F_LAB.getlength(c) + 8
    return with_alpha(L, a)

def draw_a(n, pr, a):
    f = font(230, 900); sc = 0.55 + 0.45 * pr          # back.out overshoots >1: pops past full size
    num = scaled_text(str(max(n, 0)), f, sc, (16 + 0, 0 + 290), "ls")
    return with_alpha(Image.alpha_composite(rep_label(1), num), a)

def draw_b(n, pr, a):
    L = layer(); d = ImageDraw.Draw(L)
    tw, th, gap, x0, cy = 18, 64, 9, 16, 170
    for i in range(TOTAL):
        x = x0 + i * (tw + gap)
        if i < n:
            h = th * (1.0 if i < n - 1 else (0.5 + 0.5 * pr)); w = tw
            d.rounded_rectangle((x, cy - h / 2, x + w, cy + h / 2), radius=5, fill=(255, 255, 255, 255))
        else:
            d.rounded_rectangle((x, cy - th / 2, x + tw, cy + th / 2), radius=5, outline=(255, 255, 255, 110), width=3)
    base = 90 + 90 * (n / TOTAL)                          # number grows with the count
    f = font(int(base), 900); sc = 0.7 + 0.3 * pr
    nx = x0 + TOTAL * (tw + gap) + 18
    L = Image.alpha_composite(L, scaled_text(str(n), f, sc, (nx, cy + int(base * 0.36)), "ls"))
    return Image.alpha_composite(L, rep_label(1)) if False else with_alpha(Image.alpha_composite(L, rep_label_b()), a) if False else with_alpha(L, a)

def draw_c(n, pr, a):
    L = layer(); f = font(170, 900); fs = font(100, 800)
    asc = 250; x0 = 16; base_y = 240; win = (x0, base_y - 175, x0 + 130, base_y + 20)    # mask window of the digit
    dg = Image.new("RGBA", (130, 195), (0, 0, 0, 0)); d = ImageDraw.Draw(dg)
    off = 175 * (1 - pr) if pr <= 1 else 0
    pr = min(pr, 1.0)
    if n <= 1 or n == 0: prev = None
    prev = n - 1 if n > 1 else None
    d.text((0 + 2, 175 - 175 * pr * 0 + 0 + (-175 * pr) + 0), "", font=f)
    y_new = 175 + 175 * (1 - pr); y_old = 175 - 175 * pr * 1.0   # new digit slides in from below, old slides up and out
    if prev is not None: d.text((0, y_old), str(prev), font=f, fill=(255, 255, 255, int(255 * (1 - pr))), anchor="ls")
    d.text((0, y_new if prev is not None else 175), str(n), font=f, fill=(255, 255, 255, 255), anchor="ls")
    L.alpha_composite(dg, (win[0], win[1]))
    d2 = ImageDraw.Draw(L); d2.text((x0 + 150, base_y), "/ 12", font=fs, fill=(255, 255, 255, 235), anchor="ls")
    return with_alpha(L, a)

def draw_b_label(a): pass

def main():
    arg = lambda ease, dur: json.dumps({"fps": FPS, "n": NF, "ticks": TICKS, "dur": dur, "ease": ease})
    opts = (("r9-3a", draw_a, "back.out(2.6)", 0.45), ("r9-3b", draw_b, "back.out(2)", 0.4), ("r9-3c", draw_c, "power3.out", 0.28))
    tmp = ROOT / "output/style_lab/r9/_tmp_rep"; shutil.rmtree(tmp, ignore_errors=True)
    for oid, fn, ease, dur in opts:
        cv = json.loads(subprocess.check_output(["node", str(Path(__file__).parent / "r9_rep_curves.js"), arg(ease, dur)]))
        od = ROOT / "output/style_lab/r9" / oid; od.mkdir(parents=True, exist_ok=True); fd = tmp / oid; fd.mkdir(parents=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{START:.4f}", "-i", str(SRC), "-t", f"{DUR}", "-vf", f"fps={FPS},scale={W}:{H}", "-an", str(fd / "s%04d.png")], check=True)
        for k in range(NF):
            img = Image.open(fd / f"s{k+1:04d}.png").convert("RGBA")
            n = cv["count"][k]
            if n > 0:
                L = fn(n, cv["prog"][k], 1.0 if n > 0 else 0)
                M = 90; Lb = Image.new("RGBA", (L.width + 2 * M, L.height + 2 * M), (0, 0, 0, 0)); Lb.paste(L, (M, M)); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); lay.paste(TL.stack(Lb, 0.0), (OX - M, OY - M))
                img = Image.alpha_composite(img, lay)
            img.convert("RGB").save(fd / f"o{k+1:04d}.png")
        sk = int((TICKS[4] + 0.2) * FPS)
        Image.open(fd / f"o{sk+1:04d}.png").convert("RGB").save(od / "clip.jpg", quality=92)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", str(fd / "o%04d.png"), "-ss", f"{SONG_START + START:.4f}", "-t", f"{DUR}", "-i", str(SONG),
                        "-af", f"volume={VOL},afade=t=in:d=0.05", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
                        "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-shortest", str(od / "clip.mp4")], check=True)
        pieces = {"r9-3a": "big white number, bounce back.out(2.6) scale 0.55->1 (overshoot) each rep, small 'REP' label",
                  "r9-3b": "row of 12 ticks (filled = done, newest tick grows 50->100%), current rep number beside it grows 90->180 px with the count, back.out(2) pop",
                  "r9-3c": "'N / 12', digit rolls vertically (old up and out, new in from below, masked), power3.out 0.28 s"}
        (od / "meta.json").write_text(json.dumps({"id": oid, "item": "Rep counter", "piece": pieces[oid], "source": "output/multicam_version.mp4",
            "span_s": [START, START + DUR], "frames": NF, "still_frame": sk, "ticks_clip_s": TICKS, "reps_shown": len(TICKS), "bpm": BPM,
            "tick_rule": "every 2nd beat (half-time feel, one rep per %.3f s), first tick after 0.5 s" % (2 * P),
            "slot": "left side x56-560, y380-640 (crop x40-640,y330-690); torso/floor only, no head in frame 42.2-48.2; inside safe 110-1500; clear of a top progress indicator (y110-214)",
            "look": "A2 white glow via text_look.stack; Montserrat 800/900; pure white; no card", "audio": "his song from 125.96+span start, vol 0.85; original silent",
            "motion": "GSAP 3.13 paused timeline (style-lab/round9/r9_rep_curves.js)"}, indent=1))
    shutil.rmtree(tmp, ignore_errors=True)
main()
