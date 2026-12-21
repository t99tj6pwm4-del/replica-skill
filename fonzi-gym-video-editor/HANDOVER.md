# HANDOVER (refreshed 2026-12-21 after a compaction; older UPDATE sections are in git history)

## Done
- Earlier batches shipped (Turn Up, Curl Row, Leg Grind, Cable Burn, Iron Grind etc.). Alfonso posts himself.
- Round 9 Style Lab picks are wired in code, rotating per video: titles line<->pop, rep counter number<->ticks, transition whip<->zoom, progress dots default. Files: scripts/round9_style.py, layered_title.py, build_overlay_props.py (build_rep_counter), beat_transition.py, remotion/src/Overlay.tsx + types.ts, render_final.py.
- GSAP 3.13.0 installed (remotion/src/gsapFrame.ts). Gemini NOT plugged in (needs his key; he has no computer, do not ask again unless he does).
- Current batch: 5 gym videos from ONE raw input/icloud_0f8CCKF4.mov (album 0f8CCKF45wneI55Ds_eSsqtPA), songs day1..day5 in songs/alfonso_music_<id>.mp3.
  - Video 1 "Heavy Day" SHIPPED (exports/2026-12-20_heavy-day.mp4/.txt).
  - Video 2 "Grind Day" SHIPPED (exports/2026-12-21_grind-day.mp4/.txt; QA PASS; titles all front_only pop, ticks, zoom, wet drips; dots hidden ~83% lateral and 100% curl, accepted).
  - Video 3 "All In" SHIPPED (exports/2026-12-21_all-in.mp4/.txt; 100.2 s; QA PASS; titles 1,2,4,5 front_only line, title 3 layered; number counter; whip; slow drips).

## Left to do
- Videos 4, 5: songs 05bom6f0 (day 4, 3:07), 088-7BOS (day 5, 3:37). One at a time, unused raw ranges only (see batch_0f8C_ranges.json).
- Open question to Alfonso (unanswered): move progress dots to a corner/bottom when his head covers top-centre.
- Optional: re-check older videos for raw sound under music.

## Next step
Video 4 (day 4 song 05bom6f0): symlink input/icloud_0f8CCKF4_d4.mov, job.py init (brief), reuse_raw true, storyboard agent with used ranges (videos 1-3, see batch_0f8C_ranges.json; pool of fresh lifts is thin: shoulder press 700-748/765-775/1090-1119, lateral raise 430-470, 0-60 curls, 352-380 unknown machine). Round 9 rotation after video 3: title pop, rep ticks, transition zoom (pin in storyboard round9), drips rotate slow -> heavy. Intro title must not repeat past titles (Pump Day, Heavy Day, Grind Day, All In used). Workers each take 10-25 min; titles usually end front_only.

## Key files
- output/storyboard.json, cut_map.json, multicam_version.mp4 (1080x1920 30fps), output/visuals/{style_sheet,work_orders,face_map}.json, output/job.json (key input/icloud_0f8CCKF4_d2.mov, reuse_raw true).
- posted/batch_0f8C_ranges.json (used raw ranges per video), posted/style_rotation.json (ledger incl. round9 picks), config.yaml, style-lab/STYLE.md, ../.claude/agents/*.md.
- Used raw ranges: video 1 = 584-589.79, 499.5-517.05, 532-551.55, 613-631.55, 656-672.55, 750-764.55. Video 2 = 941-946.73, 985-1001.38, 1032-1048.38, 385-401.38, 1171-1184.1, 1189-1195.55, 1209-1222.1.
- Per-video setup for 3-5: ln -sf icloud_0f8CCKF4.mov input/icloud_0f8CCKF4_d<N>.mov; job.py init ... --own-footage yes; set reuse_raw true in output/job.json; storyboard agent must list used ranges and write raw_ranges_used.

## Key decisions
- Director only delegates; locked order Storyboard, Cuts, Multicam, Text/Visuals (supervisor + one worker per WO, strictly serial), QA.
- Answer 21: on QA pass approve, export, one-line caption, no carousel, send files, never post.
- Only his own footage/songs; original audio always silenced; NO colour grade; no hashtags; no text over his face; length 89-120 s OK (over 90 fine).
- Kling via Higgsfield is a standing yes (kling_o3_image_reference, std, 9:16, 3 s, sound off); never resubmit after a read error; at least one top-down angle.
- render_final.py runs once, alone, in background (~25 min). overlay_props built once then hand-edited; never add_popups twice.
- No secrets in files or chat. Commit/push every change to branch claude/blissful-hamilton-k7clws; run graphify update . after code changes.
