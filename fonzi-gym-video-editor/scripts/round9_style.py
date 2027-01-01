#!/usr/bin/env python3
"""Round 9 picks (Alfonso, 2026-12-19 "Rotate"): per video, one option of each section with two keeps, alternating
from video to video the way the logo drips do. Recorded per video in posted/style_rotation.json under "round9"
(a re-render of the same video keeps its picks; the next video takes the other option).

    title      : "line" (r9-1a) <-> "pop" (r9-1c)      front-only exercise titles
    rep        : "number" (r9-3a) <-> "ticks" (r9-3b)   rep counter pop-up
    transition : "whip" (r9-4a) <-> "zoom" (r9-4b)      beat transition at a lift change
The storyboard can force one: storyboard.json "round9": {"title": "pop", "rep": "ticks", "transition": "off"}.
config.yaml `round9: {title: rotation|line|pop|off, rep: ..., transition: ...}` is the switch ("off" = old look)."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import OUT, POSTED, load_config, load_json, save_json  # noqa: E402

ROTATION = POSTED / "style_rotation.json"
OPTIONS = {"title": ["line", "pop"], "rep": ["number", "ticks"], "transition": ["whip", "zoom"]}


def _video() -> str:
    return load_json(OUT / "job.json", default={}).get("video", "")


def pick(section: str, record: bool = True) -> str | None:
    """The option for this video, or None (= off, the old look)."""
    opts = OPTIONS[section]
    sb = load_json(OUT / "storyboard.json", default={})
    want = str((sb.get("round9") or {}).get(section) or (load_config().get("round9") or {}).get(section, "rotation"))
    if want == "off":
        return None
    if want in opts:
        return want
    data = load_json(ROTATION, default={"videos": []})
    vids = data.setdefault("videos", [])
    video = _video()
    mine = next((e for e in vids if e.get("video") == video), None)
    if mine and (mine.get("round9") or {}).get(section) in opts:
        return mine["round9"][section]                       # a re-render keeps its pick
    last = next((e["round9"][section] for e in reversed([e for e in vids if e.get("video") != video])
                 if (e.get("round9") or {}).get(section) in opts), None)
    choice = opts[(opts.index(last) + 1) % len(opts)] if last else opts[0]
    if record and video:
        if mine is None:
            mine = {"video": video}
            vids.append(mine)
        mine.setdefault("round9", {})[section] = choice
        save_json(ROTATION, data)
    return choice


def beat_grid_cut(max_step: float = 0.45) -> tuple[float, float]:
    """(step, phase) of the song grid in cut time from cut_map.json; a slow song (long period) is split in halves,
    thirds ... until the step is <= max_step so two steps always fit a short title."""
    b = (load_json(OUT / "work" / "cut_map.json", default={}) or {}).get("beat") or {}
    per = float(b.get("period") or 0.0) or 0.4
    ph = float(b.get("phase") or 0.0)
    n = 1
    while per / n > max_step:
        n += 1
    return per / n, ph % (per / n)


if __name__ == "__main__":
    for s in OPTIONS:
        print(s, pick(s, record=False))
