#!/usr/bin/env python3
"""TEXT / VISUALS AGENT tool. Layered Title ("Documentary Gold" by name; WHITE text_look since 2026-11-23):
ONE giant two-line title with the
person sandwiched in the middle: "FONZI" BEHIND him, "STAYS FIT" and the small intro line IN FRONT
(lines set in config/brand.json: layered_title_top / layered_title_bottom).

Only when it seems right (story / intro / documentary video, Alfonso introducing himself or a big idea,
a clean standing shot). Never on fast gym reels, song videos or quick cuts. Used through
`render_final.py --title-style layered-gold` (or storyboard "title_style": "layered-gold").

storyboard.json:
  "title_style": "layered-gold",
  "layered_title": {"at": 3.2, "dur": 3.5, "intro_line": "i'm a content creator"}   # times in the cut
  optional: "first_y" / "intro_y" / "last_y" (pixels from the top of 1920) to place the lines by hand,
  e.g. for a chest-up shot where the automatic layout lands on his face

The window is rebuilt frame by frame (bottom to top): the shot's background, the first name, the
person cut out of the same frame (rembg human segmentation), the last name, the intro line.
Still, no animation: it appears as one finished title, holds, cuts away. Gold #D4A017 (shipped) or, when config
text_look.enabled / --text-look white (Director answer 24, not the default until Alfonso picks), every word is pure
white with the text_look (config.yaml text_look: soft dark shadow -> wide white glow -> tight
white glow -> sharp white), no box / outline. The BACK word's glow and shadow sit behind him too: they are drawn
before his cut-out goes on, so nothing glows over him.
Picture only: the audio is copied untouched.
"""
from __future__ import annotations

import gc
import json
import shutil
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
from common import FPS, H, OUT, REMOTION, W, WORK, brand, die, load_json, probe, rel, run, save_json  # noqa: E402

import text_look as TL  # noqa: E402
TEXT_RGB = TL.text_rgb()                    # white (config text_look ON) or the shipped gold #D4A017 (off)
SERIF = REMOTION / "public" / "fonts" / "Montserrat.ttf"   # Alfonso (2026-11-16): Montserrat everywhere (Black)
TITLE_WEIGHT = "Black"
SANS = REMOTION / "public" / "fonts" / "Montserrat.ttf"
WIDTH_FRAC = 0.90


def font_at(path: Path, size: int, weight: str | None = None) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(path), size)
    if weight:
        try:
            f.set_variation_by_name(weight)
        except Exception:
            pass
    return f


def fit_font(path: Path, text: str, width: int, weight: str | None = TITLE_WEIGHT) -> ImageFont.FreeTypeFont:
    """Largest font size whose rendered text is `width` pixels wide."""
    lo, hi = 10, 1200
    while lo < hi:
        mid = (lo + hi + 1) // 2
        f = font_at(path, mid, weight)
        bb = f.getbbox(text)
        if bb[2] - bb[0] <= width:
            lo = mid
        else:
            hi = mid - 1
    return font_at(path, lo, weight)


def text_layer(text: str, font: ImageFont.FreeTypeFont, cy: int, color=TEXT_RGB) -> Image.Image:
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    bb = font.getbbox(text)
    x = (W - (bb[2] - bb[0])) // 2 - bb[0]
    y = cy - (bb[3] - bb[1]) // 2 - bb[1]
    d.text((x, y), text, font=font, fill=color + (255,))
    return layer


def person_mask(session, frame: Image.Image) -> Image.Image:
    from rembg import remove
    m = remove(frame, session=session, only_mask=True)        # L image, 255 = person
    # hard matte: rembg leaves half-transparent areas on dark clothes in low light, which shows the back word
    # through his body as a ghost of the letters. Binarise first, then only a ~1px soft edge.
    m = m.point(lambda v: 255 if v >= 128 else 0)
    return m.filter(ImageFilter.MinFilter(3))   # no halo; the soft edge is added after temporal smoothing


def smooth_masks(masks: list, radius: int = 3, hold: bool = False) -> list:
    """Temporal median over 2*radius+1 frames so mask edges (e.g. where gym equipment meets his body) cannot
    blink a letter on and off from one frame to the next. Then a thin soft edge."""
    arr = np.stack([np.array(m) > 128 for m in masks])
    if hold:   # he barely moves: one steady mask (median of the whole window) for every frame
        med = (arr.sum(axis=0) * 2 > len(arr)).astype(np.uint8) * 255
        one = Image.fromarray(med, "L").filter(ImageFilter.GaussianBlur(0.8))
        return [one] * len(arr)
    out = []
    for k in range(len(arr)):
        win = arr[max(0, k - radius): k + radius + 1]
        med = (win.sum(axis=0) * 2 > len(win)) | arr[k]   # keep this frame's own cut-out: a fast fist/arm
        med = med.astype(np.uint8) * 255                    # must not be voted away (letter specks over it)
        out.append(Image.fromarray(med, "L").filter(ImageFilter.GaussianBlur(0.8)))
    return out


def drop_specks(masks: list, alpha: list, min_px: int = 2500) -> list:
    """Bits of the back word that peek out in small fragments (mask edge noise around a fast fist / arm) are
    hidden: a letter shows cleanly or not at all, no stray letter specks. Decided once per piece for the whole
    title (pieces are followed through time): a piece that is ever min_px big stays wherever it is visible, one that
    never is stays hidden. Deciding frame by frame made letters blink (QA fail, Leg Day 2026-12-26).
    alpha = the back word per frame as bool arrays."""
    try:
        from scipy import ndimage
    except ImportError:
        return masks
    ys, xs = np.where(np.logical_or.reduce(alpha))
    if not len(ys):
        return masks
    box = np.s_[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    ms = [np.array(m) for m in masks]
    lab, n = ndimage.label(np.stack([a[box] & (m[box] < 128) for a, m in zip(alpha, ms)]), np.ones((3, 3, 3)))
    if not n:
        return masks
    big = np.zeros(n + 1, bool)
    for f in lab:
        big |= np.bincount(f.ravel(), minlength=n + 1) >= min_px
    big[0] = True
    out = []
    for f, a, m in zip(lab, alpha, ms):
        small = ~big[f]
        if small.any():
            small = ndimage.binary_dilation(small, iterations=3) & a[box] & (f == 0) | small   # no thin letter rim left
            m = m.copy()
            m[box] = np.where(small, 255, m[box])
        out.append(Image.fromarray(m.astype(np.uint8), "L"))
    return out


def title_cfg() -> dict:
    from common import load_config
    return load_config().get("titles") or {}


def cut_session():
    """Cut-out model (Alfonso, 2026-11-19): birefnet-portrait gives cleaner edges round hair, cap, hands than
    u2net_human_seg. Falls back to u2net_human_seg if the big model cannot load (first use downloads ~1 GB)."""
    from rembg import new_session
    want = title_cfg().get("cut_model", "birefnet-general-lite")
    try:
        return new_session(want), want
    except Exception as e:   # no network / no disk: keep working with the small model
        print(f"cut-out model {want} not available ({e}); using u2net_human_seg")
        return new_session("u2net_human_seg"), "u2net_human_seg"


def raw_masks(session, model: str, frames: list) -> list:
    """Person cut-out for every frame of a title window. The big model is slow on CPU (~9 s a frame), so:
    - it runs on every `cut_every`-th frame; frames in between take the UNION of their two neighbours
      (a slightly bigger person outline never shows letter specks over a moving fist);
    - results are cached by the frames' own bytes + model, so a re-render that only moves a title is instant."""
    import hashlib
    step = max(1, int(title_cfg().get("cut_every", 2))) if model != "u2net_human_seg" else 1
    h = hashlib.sha1(f"{model}:{step}".encode())
    for f in frames:
        h.update(f.read_bytes())
    cache = WORK / "mask_cache" / f"{h.hexdigest()}.npz"
    if cache.exists():
        packed = np.load(cache)
        arr = np.unpackbits(packed["m"], axis=-1)[..., :W].astype(bool)
        return [Image.fromarray(a.astype(np.uint8) * 255, "L") for a in arr]
    keys = sorted(set(range(0, len(frames), step)) | {len(frames) - 1})
    print(f"cut-out ({model}): {len(keys)} of {len(frames)} frames, about {len(keys) * 9 // 60 + 1} min ...", flush=True)
    got = {k: np.array(person_mask(session, Image.open(frames[k]).convert("RGB"))) > 128 for k in keys}
    out = []
    for k in range(len(frames)):
        if k in got:
            out.append(got[k])
        else:
            lo = max(x for x in keys if x < k)
            hi = min(x for x in keys if x > k)
            out.append(got[lo] | got[hi])
    cache.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(cache, m=np.packbits(np.stack(out), axis=-1))
    return [Image.fromarray(a.astype(np.uint8) * 255, "L") for a in out]


def depth_move(layer: Image.Image, cy: int, t: float, push: float, drift: float) -> Image.Image:
    """Virtual camera (Alfonso, 2026-11-19): a slow push-in through the layers. The back word grows a little
    and drifts one way, the front words grow more and drift the other way, so the title sits in depth."""
    if not push and not drift:
        return layer
    e = 1 - (1 - t) ** 2                       # ease-out over the title window
    s = 1 + push * e
    w, h = int(round(W * s)), int(round(H * s))
    big = layer.resize((w, h), Image.BICUBIC)
    cx_new, cy_new = W * s / 2, cy * s         # the line's centre after scaling about (0,0)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.paste(big, (int(round(W / 2 - cx_new)), int(round(cy - cy_new + drift * e))), big)
    return out


def layout(mask: Image.Image) -> tuple[int, int, int]:
    """Where the lines go, from the person's outline: first name over the head/shoulders (so his head
    covers part of it), last name across the chest, the small line between them on the chest."""
    a = np.array(mask) > 128
    rows = np.where(a.any(axis=1))[0]
    if len(rows) < 50:
        die("layered title: no clear person in this shot. Pick a clean standing / waist-up shot.")
    top, bottom = int(rows[0]), int(rows[-1])
    hgt = bottom - top
    y1 = top + int(0.10 * hgt)          # first name: behind the head / shoulders
    y2 = top + int(0.42 * hgt)          # last name: in front, across the chest
    yi = (y1 + y2) // 2 + int(0.04 * hgt)
    return max(y1, int(0.16 * H)), min(y2, int(0.72 * H)), yi


def _back_out(t: float, s: float = 2.2) -> float:
    """GSAP back.out(s) at t in 0..1 (same closed form GSAP uses)."""
    t = min(1.0, max(0.0, t)) - 1.0
    return t * t * ((s + 1) * t + s) + 1.0


def _pow3_out(t: float) -> float:
    t = min(1.0, max(0.0, t))
    return 1 - (1 - t) ** 3


def _pop(lay: Image.Image, t_since: float, dur: float = 0.32) -> Image.Image:
    """Round 9 r9-1c: a word pops in (scale 0.6 -> 1 with a back.out overshoot about its own centre, fade in)."""
    if t_since < 0:
        return Image.new("RGBA", lay.size, (0, 0, 0, 0))
    bb = lay.getbbox()
    if not bb:
        return lay
    u = min(1.0, t_since / dur)
    sc = 0.6 + 0.4 * _back_out(u)
    al = min(1.0, u * 2.5)
    crop = lay.crop(bb)
    w, h = max(1, round(crop.width * sc)), max(1, round(crop.height * sc))
    crop = crop.resize((w, h), Image.BICUBIC)
    if al < 1:
        crop.putalpha(crop.getchannel("A").point(lambda v: int(v * al)))
    out = Image.new("RGBA", lay.size, (0, 0, 0, 0))
    cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2
    out.paste(crop, (round(cx - w / 2), round(cy - h / 2)), crop)
    return out


def _accent_line(words_a: Image.Image, words_b: Image.Image, frac: float) -> Image.Image:
    """Round 9 r9-1a: a thin white line (4 px, A2 glow) in the gap between the two words, drawn out from the centre.
    words_a above words_b (full-canvas RGBA layers, as drawn). No room (gap < 14 px) = no line."""
    L = Image.new("RGBA", words_a.size, (0, 0, 0, 0))
    ba, bb = words_a.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox(), \
        words_b.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
    if not ba or not bb or frac <= 0:
        return L
    top, bot = ba[3], bb[1]
    if bot - top < 14:
        return L
    cy = (top + bot) // 2
    full = int(min(ba[2] - ba[0], bb[2] - bb[0]) * 0.85)
    half = int(full * frac / 2)
    if half < 1:
        return L
    d = ImageDraw.Draw(L)
    d.rectangle((W // 2 - half, cy - 2, W // 2 + half, cy + 2), fill=(255, 255, 255, 255))
    return TL.stack(L) if TL.enabled() else L


def build(base: Path, out: Path, at: float, dur: float, first: str, last: str, intro: str,
          ys: dict | None = None, tag: str = "", hold_mask: bool = False, front_only: bool = False,
          src: Path | None = None, width_frac: float | None = None, variant: str | None = None) -> dict:
    try:
        import rembg  # noqa: F401
    except ImportError:
        die("rembg is not installed. Run: pip install 'rembg[cpu]'")
    for t in (first, last, intro):
        if "#" in t:
            die("layered title: no hashtags")
    total = probe(base)["duration"]
    if at < 0 or at + dur > total - 0.1:
        die(f"layered title window {at}-{at + dur}s is outside the video (0-{total:.2f}s)")
    tmp = WORK / "layered_tmp"
    shutil.rmtree(tmp, ignore_errors=True)
    (tmp / "in").mkdir(parents=True)
    (tmp / "out").mkdir()
    # frame-exact window (a time seek + fps filter at an off-grid "at" can drop a frame and shift the picture
    # ahead of the audio): snap to the 30 fps grid and cut by frame index
    k0, nf = int(round(at * FPS)), max(1, int(round(dur * FPS)))
    nf = min(nf, int(round(total * FPS)) - k0)
    at = k0 / FPS
    # src (optional): read the window's frames from this untouched video instead of `base` (chained titles: the
    # previous title's re-encode would change the frame bytes and miss output/work/mask_cache; windows never overlap)
    run(["ffmpeg", "-v", "error", "-y", "-i", src or base, "-vf",
         f"trim=start_frame={k0}:end_frame={k0 + nf},setpts=PTS-STARTPTS,scale={W}:{H}",
         "-fps_mode", "passthrough", tmp / "in" / "f%04d.png"])
    frames = sorted((tmp / "in").glob("f*.png"))
    if not frames:
        die("layered title: could not read frames from the video")
    # front_only with all three line positions given: no word goes behind him, so no cut-out is needed (saves ~4 min
    # and ~13 GB per title; Director 2026-11-30)
    skip_cut = front_only and all((ys or {}).get(k) for k in ("first_y", "intro_y", "last_y"))
    session, model = (None, "none (front_only)") if skip_cut else cut_session()
    par = title_cfg().get("parallax") or {}
    on = bool(par.get("enabled", True))
    back_push, front_push = (float(par.get("back_push", 0.03)), float(par.get("front_push", 0.05))) if on else (0, 0)
    drift = float(par.get("drift_px", 12)) if on else 0.0
    raws = None if skip_cut else raw_masks(session, model, frames)
    session = None        # the cut-out model holds ~13 GB: free it before the frame work (OOM kill 2026-12-27)
    gc.collect()
    y1, y2, yi = (0, 0, 0) if skip_cut else layout(raws[0])
    ys = ys or {}   # optional fixed line positions (pixels from the top), e.g. for a chest-up shot
    y1, yi, y2 = int(ys.get("first_y") or y1), int(ys.get("intro_y") or yi), int(ys.get("last_y") or y2)
    wf = float(width_frac) if width_frac else WIDTH_FRAC   # opt-in storyboard "width_frac" (WO-15: 0.64); default 0.90
    big1 = fit_font(SERIF, first.upper(), int(W * wf))
    big2 = fit_font(SERIF, last.upper(), int(W * wf))
    small = ImageFont.truetype(str(SANS), max(48, int(big2.size * 0.22)))
    try:
        small.set_variation_by_name("SemiBold")
    except Exception:
        pass
    behind = text_layer(first.upper(), big1, y1)
    front = text_layer(last.upper(), big2, y2)
    line = text_layer(intro, small, yi) if intro.strip() else Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bt1 = bt2 = 0.0
    if front_only and variant:
        import round9_style
        step, ph = round9_style.beat_grid_cut()
        n0 = int((at + 0.05 - ph) // step) + 1
        bt1 = ph + n0 * step
        bt2 = bt1 + step
        if bt2 > at + dur * 0.6:                    # the song grid does not fit this title window: land on its start
            bt1, bt2 = at + 0.02, at + 0.02 + min(step, dur * 0.3)
    covered = []
    masks = None if skip_cut else smooth_masks(raws, hold=hold_mask)
    raws = None
    n = max(1, len(frames) - 1)
    behind0, front0, line0 = behind, front, line
    # the text_look once per word (shadow + 2 white glows + sharp white), then moved with the virtual camera
    look = TL.stack if TL.enabled() else (lambda l: l)            # gold look: flat letters, as shipped
    behind_l, front_l, line_l = look(behind0), look(front0), look(line0)
    if not skip_cut:
        masks = drop_specks(masks, [np.array(depth_move(behind0, y1, k / n, back_push, -drift).getchannel("A")) > 0
                                    for k in range(len(frames))])
    for k, f in enumerate(frames):
        img = Image.open(f).convert("RGBA")
        t = k / n
        behind = depth_move(behind0, y1, t, back_push, -drift)       # back word drifts up (sharp: specks / QA)
        behind_look = depth_move(behind_l, y1, t, back_push, -drift)
        front = depth_move(front_l, y2, t, front_push, drift)         # front words drift down, grow more
        line = depth_move(line_l, yi, t, front_push, drift)
        if not skip_cut:
            mask = masks[k]
            person = img.copy()
            person.putalpha(mask)
        if front_only and variant:   # round 9 (kept 2026-12-19): "pop" = words land on beats, "line" = accent line on beat 2
            tc = at + k / FPS
            if variant == "pop":
                w1, w2 = _pop(behind_look, tc - bt1), _pop(front, tc - bt2)
                ln = _pop(line, tc - bt2)
                comp = Image.alpha_composite(img, w1)
                comp = Image.alpha_composite(comp, w2)
                comp = Image.alpha_composite(comp, ln)
                comp.convert("RGB").save(tmp / "out" / f.name)
                continue
            comp = Image.alpha_composite(img, behind_look)
            comp = Image.alpha_composite(comp, front)
            comp = Image.alpha_composite(comp, line)
            comp = Image.alpha_composite(comp, _accent_line(behind_look, front, _pow3_out((tc - bt2) / 0.4)))
            comp.convert("RGB").save(tmp / "out" / f.name)
            continue
        if front_only:   # no word behind him: the first word is drawn in front too, same look
            comp = Image.alpha_composite(img, behind_look)
        else:
            comp = Image.alpha_composite(img, behind_look)   # 1 background + 2 first name with its glow (behind)
            comp = Image.alpha_composite(comp, person)       # 3 the person over it: no back-word glow on him
        comp = Image.alpha_composite(comp, front)        # 4 last name in front (with its glow)
        comp = Image.alpha_composite(comp, line)         # 5 intro line in front (with its glow)
        comp.convert("RGB").save(tmp / "out" / f.name)
        if k == len(frames) // 2 and not front_only:
            ma, ba = np.array(mask) > 128, np.array(behind)[:, :, 3] > 0
            covered.append(round(float((ma & ba).sum()) / max(1, ba.sum()), 3))
    seg = tmp / "seg.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", tmp / "out" / "f%04d.png",
         "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p", seg])
    seg_len = len(frames) / FPS
    # splice the rebuilt window back in by frame index (frame-exact), picture only; audio copied untouched
    parts, k1 = [], k0 + len(frames)
    for name, trim in (("pre", f"trim=end_frame={k0}" if k0 > 0 else None),
                       ("post", f"trim=start_frame={k1}" if k1 < int(round(total * FPS)) else None)):
        if trim:
            p = tmp / f"{name}.mp4"
            run(["ffmpeg", "-v", "error", "-y", "-i", base, "-an",
                 "-vf", f"{trim},setpts=PTS-STARTPTS,format=yuv420p", "-r", str(FPS), "-c:v", "libx264",
                 "-preset", "medium", "-crf", "15", p])
            parts.append((name, p))
    order = [p for n, p in parts if n == "pre"] + [seg] + [p for n, p in parts if n == "post"]
    (tmp / "list.txt").write_text("".join(f"file '{p}'\n" for p in order))
    pic = tmp / "pic.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", tmp / "list.txt", "-c", "copy", pic])
    run(["ffmpeg", "-v", "error", "-y", "-i", pic, "-i", base, "-map", "0:v", "-map", "1:a", "-c", "copy",
         "-t", f"{total:.3f}", out])
    frame_png = WORK / f"layered_title{tag}_frame.png"
    shutil.copy(tmp / "out" / frames[len(frames) // 2].name, frame_png)
    shutil.rmtree(tmp, ignore_errors=True)
    if abs(probe(out)["duration"] - total) > 0.1:
        die("layered title changed the video length: not passing it on")
    info = {"style": "Layered Title (Documentary Gold)", "at": round(at, 3), "dur": round(seg_len, 3),
            "first": first.upper(), "last": last.upper(), "intro_line": intro,
            "gold": None if TL.enabled() else "#D4A017", "text_rgb": "#%02X%02X%02X" % TEXT_RGB,
            "text_look": TL.for_remotion() if TL.enabled() else None,
            "first_line_y": y1, "last_line_y": y2, "intro_y": yi,
            "first_name_covered_by_person": float(covered[0]) if covered else None, "front_only": front_only,
            "round9_variant": variant if front_only else None,
            "cut_model": model, "parallax": on, "frame": rel(frame_png)}
    save_json(WORK / f"layered_title{tag}.json", info)
    return info


def exercise_plans() -> list[dict]:
    """Per-exercise layered titles (Alfonso, 2026-11-15): each exercise name in the same layered style (white
    text_look since 2026-11-23),
    first word BEHIND him, the rest IN FRONT. storyboard.json:
      "exercise_titles": [{"at": 2.2, "dur": 1.8, "first": "DUMBBELL", "last": "CURL", "intro_line": "",
                           "first_y": 307, "intro_y": 1010, "last_y": 1130}, ...]   # *_y optional
    "front_only": true = no word behind him: the first word is drawn in front as well (busy / torso-filling shots)
    "hold_mask": true = one steady cut-out for the whole window (use when he is still and equipment edges flicker)"""
    sb = load_json(OUT / "storyboard.json", default={})
    out = []
    for it in sb.get("exercise_titles") or []:
        out.append({"at": float(it["at"]), "dur": float(it.get("dur", 1.8)), "first": it["first"],
                    "last": it.get("last", ""), "intro": it.get("intro_line", ""),
                    "ys": {k: it[k] for k in ("first_y", "intro_y", "last_y") if it.get(k)},
                    "hold_mask": bool(it.get("hold_mask")), "front_only": bool(it.get("front_only")),
                    "width_frac": float(it["width_frac"]) if it.get("width_frac") else None})
    return sorted(out, key=lambda x: x["at"])


def build_exercise_titles(base: Path, out: Path, clean: Path | None = None, touched: list | None = None) -> list[dict]:
    """Bake every per-exercise layered title into the picture, one after the other. Audio untouched.
    clean (optional): the same picture before the beat transitions, touched = their [first, last] frames. A title whose
    window holds no touched frame reads its frames from `clean`, so cut-outs made earlier on that file are found in
    mask_cache again (the transition pass re-encodes the video, which changed every frame's bytes: 4 min per title)."""
    plans = exercise_plans()
    if not plans:
        return []
    for a, b in zip(plans, plans[1:]):
        if a["at"] + a["dur"] > b["at"]:
            die(f"exercise titles overlap: {a['first']} {a['last']} and {b['first']} {b['last']}")
    infos, cur = [], base
    import round9_style
    r9 = round9_style.pick("title") if any(p.get("front_only") for p in plans) else None   # Alfonso 2026-12-19: rotate
    for n, p in enumerate(plans, 1):
        nxt = WORK / f"exercise_title_{n}.mp4"
        k0, k1 = int(round(p["at"] * FPS)), int(round((p["at"] + p["dur"]) * FPS))
        free = clean is not None and not any(a <= k1 and b >= k0 for a, b in touched or [])
        info = build(cur, nxt, p["at"], p["dur"], p["first"], p["last"], p["intro"], p["ys"], tag=f"_ex{n}",
                     hold_mask=p["hold_mask"], front_only=p.get("front_only", False), src=clean if free else base,
                     width_frac=p.get("width_frac"), variant=r9)
        infos.append(info)
        if cur != base:
            cur.unlink(missing_ok=True)
        cur = nxt
    shutil.move(str(cur), str(out))
    save_json(WORK / "exercise_titles.json", infos)
    return infos


def plan_from_storyboard() -> dict | None:
    sb = load_json(OUT / "storyboard.json", default={})
    lt = sb.get("layered_title")
    if not lt:
        return None
    b = brand()
    return {"at": float(lt["at"]), "dur": float(lt.get("dur", 3.5)),
            "first": lt.get("first") or b.get("layered_title_top", "FONZI"),
            "last": lt.get("last") or b.get("layered_title_bottom", "STAYS FIT"),
            "intro": lt.get("intro_line", ""),
            "ys": {k: lt[k] for k in ("first_y", "intro_y", "last_y") if lt.get(k)}}


if __name__ == "__main__":
    p = plan_from_storyboard()
    if not p:
        die('storyboard.json needs "layered_title": {"at": <cut time>, "dur": 3.5, "intro_line": "..."}')
    print(json.dumps(p))
