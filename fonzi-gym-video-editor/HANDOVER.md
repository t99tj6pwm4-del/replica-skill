# HANDOVER (refreshed 2026-12-21 after a compaction; older UPDATE sections are in git history)

## Done
- Earlier batches shipped (Turn Up, Curl Row, Leg Grind, Cable Burn, Iron Grind etc.). Alfonso posts himself.
- Round 9 Style Lab picks are wired in code, rotating per video: titles line<->pop, rep counter number<->ticks, transition whip<->zoom, progress dots default. Files: scripts/round9_style.py, layered_title.py, build_overlay_props.py (build_rep_counter), beat_transition.py, remotion/src/Overlay.tsx + types.ts, render_final.py.
- GSAP 3.13.0 installed (remotion/src/gsapFrame.ts). Gemini NOT plugged in (needs his key; he has no computer, do not ask again unless he does).
- Current batch: 5 gym videos from ONE raw input/icloud_0f8CCKF4.mov (album 0f8CCKF45wneI55Ds_eSsqtPA), songs day1..day5 in songs/alfonso_music_<id>.mp3.
  - Video 1 "Heavy Day" SHIPPED (exports/2026-12-20_heavy-day.mp4/.txt).
  - Video 2 "Grind Day" (song 03aY4ZuV): Storyboard done, Cuts done (90.10 s, song-only 0.994), Multicam done (4 Kling angles cut in), Text/Visuals plan done (output/visuals/work_orders.json, 13 WOs), storyboard.json hand-fixed (title `at` 6.73/23.5/39.6/56.17/75.4), WO-01 face map DONE (output/visuals/face_map.json + face_map/b1..b6.jpg).

## Left to do
- Video 2: WO-02..WO-13 (one fonzi-vfx-worker at a time), then one render_final.py (background), QA, approve, export, ONE-line caption, delete _carousel, SendUserFile mp4+txt, job.py set approval/posted done, record ranges, commit, push.
- Videos 3, 4, 5: songs 0c99MEd0 (day 3), 05bom6f0 (day 4), 088-7BOS (day 5). Same pipeline, one at a time, unused raw ranges only.
- Open question to Alfonso (unanswered): move progress dots to a corner/bottom when his head covers top-centre.
- Optional: re-check videos 1-4 of the earlier batch for raw sound under music; fix layered_title.py drop_specks thin-letter erasure.

## Next step
Dispatch WO-02/WO-03 (props, pop-ups, rep-counter windows, dots hide windows) to a fonzi-vfx-worker using face_map.json. Face-map facts: leg press (22.5-38.6) has no head visible; lateral (38.6-55.17) cap sits at the top edge so dots hide >60% there; curl (74.4-87.6) head high late, free only below y628; AI-1 (28.1-31.1 top-down) face at bottom [300,1340,740,1730]; AI-2 head [335,312,675,750]; AI-3 head [563,348,1019,730] on the right; AI-4 head [359,92,697,508]. Round 9 rotation for this video prints pop / ticks / zoom, drips wet.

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
