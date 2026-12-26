# Graph Report - fonzi-gym-video-editor  (2026-12-26)

## Corpus Check
- 105 files · ~139,591 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 12 file(s) not represented in the graph (top: (none) 6, .ttf 4, .example 1)

## Summary
- 1448 nodes · 3054 edges · 109 communities (95 shown, 14 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 40 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `29ed4c24`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- roles
- package.json
- layered_title.py
- hyperframes_setup.sh
- multicam
- die
- load_config
- round5/build.py
- round1/build.py
- common.py
- google-flow
- beat_transition.py
- compilerOptions
- seedance-2.5
- wan-free
- providers
- kling-multicam
- ltx-cheap
- minimax-h3
- ltx-2.5
- install_extras.sh
- setup.sh
- Multicam shot library (100 shots)
- titles
- higgsfield
- generator
- Relight a clip (Higgsfield recipe)
- library
- fonzi-gym-video-editor
- load_json
- style_fx.py
- layered_title.py
- Manual way
- subprocess
- intro_smash.py
- openfilm_library.sh
- intro_video_text.py
- intro_glitch.py
- Logo3D
- HANDOVER (refreshed 2026-12-21 after a compaction; older UPDATE sections are in git history)
- die
- load_json
- finish_fx.py
- Colour grade + transitions spec (from Alfonso, 2026-11-19, verbatim intent)
- text_look
- cutout_hit
- intro_impact
- intro_whoosh
- logo_click
- logo_crackle
- popup_pop
- riser
- title_whoosh
- zoom_whoosh
- effects.py
- grade_video.py
- intro_glitch_gold.py
- Hook effects (Alfonso, 2026-11-21)
- video_text
- Tools and add-ons
- r9_front_title_curves.js
- rel
- cutout_hit
- cutout_pop
- cutout_whoosh
- intro_impact
- intro_whoosh
- logo_click
- logo_crackle
- opener_click
- opener_crackle
- opener_impact
- popup_pop
- riser
- snap_hit
- title_whoosh
- zoom_impact
- zoom_whoosh
- OverlayLegacy.tsx
- analyze_video.py
- numpy
- SmashPlan
- Fonzi style (Style Lab)
- Carousel.tsx
- Glow
- motion_cuts.py
- IntroUnfit
- Style Lab round 8 (2026-11-23): white text look + video-inside-text intro
- Style Lab round 7: HyperFrames intro options (plan)
- film_grade.py
- CLAUDE.md
- capcut_effects_library.md
- flash_cut.md
- xray_hit.md
- SETUP_PROMPT.md
- SOUND-LIBRARY.md
- config.yaml
- _selftest
- video_length
- opener
- Graph
- round6/build.py
- round9
- intro
- layers
- look.tsx

## God Nodes (most connected - your core abstractions)
1. `die()` - 71 edges
2. `load_json()` - 58 edges
3. `rel()` - 50 edges
4. `save_json()` - 49 edges
5. `run()` - 44 edges
6. `probe()` - 38 edges
7. `load_config()` - 27 edges
8. `main()` - 24 edges
9. `finish()` - 23 edges
10. `build()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `RULE ZERO-B: the video-inside-text intro (Alfonso, 2026-11-23, Director answer 25). PICKED: round 8b B5 (slower B1), DEFAULT for every gym video` --references--> `video_text()`  [INFERRED]
  style-lab/STYLE.md → scripts/style_fx.py
- `Production intro (Director, round 7 to production, 2026-11-22)` --references--> `intro()`  [INFERRED]
  docs/hyperframes.md → scripts/style_fx.py
- `b_shared()` --calls--> `load_json()`  [INFERRED]
  style-lab/round8/build.py → scripts/common.py
- `Overlay()` --calls--> `OverlayLegacy()`  [EXTRACTED]
  remotion/src/Overlay.tsx → remotion/src/OverlayLegacy.tsx
- `OverlayWhite()` --calls--> `useFonts()`  [EXTRACTED]
  remotion/src/Overlay.tsx → remotion/src/fonts.ts

## Import Cycles
- None detected.

## Communities (109 total, 14 thin omitted)

### Community 0 - "roles"
Cohesion: 0.50
Nodes (4): fallback, sound, cutout_click, roles

### Community 1 - "package.json"
Cohesion: 0.10
Nodes (20): gsap, react-dom, @remotion/cli, @types/react, typescript, dependencies, gsap@3.13.0, react@18.3.1 (+12 more)

### Community 2 - "layered_title.py"
Cohesion: 0.11
Nodes (18): _accent_line(), _back_out(), build(), build_exercise_titles(), cut_session(), depth_move(), drop_specks(), exercise_plans() (+10 more)

### Community 3 - "hyperframes_setup.sh"
Cohesion: 0.40
Nodes (3): DO_NOT_TRACK, HYPERFRAMES_NO_TELEMETRY, hyperframes_setup.sh script

### Community 4 - "multicam"
Cohesion: 0.20
Nodes (10): multicam, broll_seconds, flow_prompt, local_shot_seconds, max_shot_seconds, min_shot_seconds, require_top_down, shots (+2 more)

### Community 5 - "die"
Cohesion: 0.22
Nodes (9): boundaries(), main(), mid_word(), overlap(), parse_time(), rep_points(), retime(), scene_cuts() (+1 more)

### Community 6 - "load_config"
Cohesion: 0.06
Nodes (29): load_config(), atempo(), build_pieces(), cut_list_intro(), _edge_speed(), _effect_span(), keep_ranges(), main() (+21 more)

### Community 7 - "round5/build.py"
Cohesion: 0.13
Nodes (15): build_layers(), Checker, ease_out(), encode(), gold_drips(), line(), load_frames(), main() (+7 more)

### Community 8 - "round1/build.py"
Cohesion: 0.18
Nodes (20): clip(), finish(), frames(), grade_cards(), leak_frame(), logo_bg(), logo_cards(), logo_layers() (+12 more)

### Community 9 - "common.py"
Cohesion: 0.13
Nodes (11): find_duplicate(), fingerprint(), fingerprint_distance(), save_json(), sfx_file(), sha256(), main(), load_env() (+3 more)

### Community 10 - "google-flow"
Cohesion: 0.13
Nodes (15): api, aspect_ratio, broll_model, clip_seconds, daily_credits, if_blocked_at_peak, max_clip_seconds, min_clip_seconds (+7 more)

### Community 11 - "beat_transition.py"
Cohesion: 0.15
Nodes (7): apply(), lift_joins(), whip(), zoom(), beat_grid_cut(), pick(), _video()

### Community 12 - "compilerOptions"
Cohesion: 0.17
Nodes (11): compilerOptions, esModuleInterop, jsx, lib, module, moduleResolution, noEmit, skipLibCheck (+3 more)

### Community 13 - "seedance-2.5"
Cohesion: 0.18
Nodes (11): seedance-2.5, api, aspect_ratio, cost_per_second_usd, key_env, max_clip_seconds, min_clip_seconds, model (+3 more)

### Community 14 - "wan-free"
Cohesion: 0.22
Nodes (9): wan-free, api, key_env, max_clip_seconds, min_clip_seconds, model, seed, space (+1 more)

### Community 15 - "providers"
Cohesion: 0.29
Nodes (7): api, cost_per_second_usd, api, cost_per_second_usd, providers, free-local, local-reframe

### Community 16 - "kling-multicam"
Cohesion: 0.29
Nodes (7): api, aspect_ratio, key_env, max_clip_seconds, min_clip_seconds, model, kling-multicam

### Community 17 - "ltx-cheap"
Cohesion: 0.29
Nodes (7): api, aspect_ratio, cost_per_second_usd, key_env, model, resolution, ltx-cheap

### Community 18 - "minimax-h3"
Cohesion: 0.29
Nodes (7): api, generate_audio, key_env, max_clip_seconds, min_clip_seconds, model, minimax-h3

### Community 19 - "ltx-2.5"
Cohesion: 0.40
Nodes (5): api, broll_only, key_env, model, ltx-2.5

### Community 22 - "Multicam shot library (100 shots)"
Cohesion: 0.17
Nodes (11): Body detail close-ups, Camera height, Cinematic, Direction around you, Flow prompt template (one per shot), Lens and composition, Multicam shot library (100 shots), Point of view (+3 more)

### Community 23 - "titles"
Cohesion: 0.20
Nodes (10): back_push, drift_px, enabled, front_push, titles, cut_every, cut_model, max_back_cover (+2 more)

### Community 24 - "higgsfield"
Cohesion: 0.25
Nodes (8): higgsfield, aspect_ratio, clip_seconds, enabled, max_reference_images, mode, model, sound

### Community 25 - "generator"
Cohesion: 0.29
Nodes (7): generator, blocked, extend_provider, max_generated_seconds, order, paid_needs_yes_spend, provider

### Community 26 - "Relight a clip (Higgsfield recipe)"
Cohesion: 0.18
Nodes (10): 1. Connect Higgsfield, 2. Attach your clip and frame, paste the prompt, 3. Approve the still, then get the video, If it goes wrong, Relight a clip (Higgsfield recipe), The 21 looks, The 3 steps, The prompt (+2 more)

### Community 27 - "library"
Cohesion: 0.20
Nodes (10): hook, popup, title, sfx, enabled, events, library, licence (+2 more)

### Community 28 - "fonzi-gym-video-editor"
Cohesion: 0.20
Nodes (9): fonzi-gym-video-editor, Make it yours, Multicam angles: fully automatic, Notes, Posting to Meta, Run it, Safety rules (locked into the agents and the scripts), The team (+1 more)

### Community 29 - "load_json"
Cohesion: 0.11
Nodes (18): build_popups(), clip(), is_song_video(), main(), no_text_windows(), place(), popup_text_ok(), summary() (+10 more)

### Community 30 - "style_fx.py"
Cohesion: 0.05
Nodes (45): Allowed, House style every composition must follow, HyperFrames (Alfonso, 2026-11-21), Never, Production intro (Director, round 7 to production, 2026-11-22), assert_no_pad(), beat_frames(), big_logo() (+37 more)

### Community 31 - "layered_title.py"
Cohesion: 0.12
Nodes (13): box_pixels(), _demo(), enabled(), for_remotion(), hex_rgb(), look(), pad(), stack() (+5 more)

### Community 32 - "Manual way"
Cohesion: 0.22
Nodes (8): 1. Copy the repo to the new account's GitHub, 2. Connect GitHub in the new Claude account, 3. Make the cloud environment (claude.ai/code, Environments, New), 4. Start a session and paste this as the first message, Manual way, Moving the gym video editor to a NEW Claude account, The easy way (Claude sets itself up), What does NOT move (send again when needed)

### Community 33 - "subprocess"
Cohesion: 0.06
Nodes (45): a_child(), a_segments(), b_child(), b_shared(), env_for(), grab(), grid(), main() (+37 more)

### Community 34 - "intro_smash.py"
Cohesion: 0.16
Nodes (12): _back_out(), _box(), _cubic_out(), _frame_boxes(), _gap(), _min_gap(), _outside(), _poses() (+4 more)

### Community 35 - "openfilm_library.sh"
Cohesion: 0.70
Nodes (4): install(), music_allowed(), of(), openfilm_library.sh script

### Community 36 - "intro_video_text.py"
Cohesion: 0.12
Nodes (11): cfg(), checks(), clean_title(), _font(), Layout, _luma(), matte_frame(), render() (+3 more)

### Community 37 - "intro_glitch.py"
Cohesion: 0.13
Nodes (12): _beat_index(), _edge_keep(), glitch_fits(), glitch_frames(), glitch_offset(), glitch_stats(), glitch_title(), _parts() (+4 more)

### Community 38 - "Logo3D"
Cohesion: 0.15
Nodes (6): ease_in_out(), fade(), Logo3D, _rot(), _selftest(), run()

### Community 39 - "HANDOVER (refreshed 2026-12-21 after a compaction; older UPDATE sections are in git history)"
Cohesion: 0.22
Nodes (8): Done, HANDOVER (refreshed 2026-12-21 after a compaction; older UPDATE sections are in git history), Key decisions, Key files, Left to do, Next step, UPDATE 2026-12-21 (batch video 5 "Day Five" SHIPPED; batch of 5 complete), UPDATE 2026-12-26 (NEXT BATCH OF 5: planned, WAITING FOR ALFONSO'S MUSIC, nothing started)

### Community 40 - "die"
Cohesion: 0.14
Nodes (16): check_generator(), die(), resolve(), conform(), ltx_generate(), main(), main(), show() (+8 more)

### Community 41 - "load_json"
Cohesion: 0.13
Nodes (16): base_video(), probe(), run(), add_sfx(), browser_args(), check_text(), walk(), flag() (+8 more)

### Community 42 - "finish_fx.py"
Cohesion: 0.14
Nodes (16): beat_grid(), beats(), _box(), cfg(), _cycle(), finish(), intro_end(), intro_window() (+8 more)

### Community 43 - "Colour grade + transitions spec (from Alfonso, 2026-11-19, verbatim intent)"
Cohesion: 0.25
Nodes (7): Brandon Bartley, Brayan Jimenez, Can do from any footage vs needs filming, Colour grade: 5 steps, in this exact order (the LUT comes second, not last), Colour grade + transitions spec (from Alfonso, 2026-11-19, verbatim intent), Jon Cudi (about 2 s each), Transitions (in this order)

### Community 44 - "text_look"
Cohesion: 0.18
Nodes (11): behind, color, opacity, radius, text_look, box_alpha_max, card, color (+3 more)

### Community 45 - "cutout_hit"
Cohesion: 0.25
Nodes (8): dur, fade_out, id, match, name, original, start, cutout_hit

### Community 46 - "intro_impact"
Cohesion: 0.25
Nodes (8): dur, fade_out, id, match, name, original, start, intro_impact

### Community 47 - "intro_whoosh"
Cohesion: 0.25
Nodes (8): dur, fade_out, id, match, name, original, start, intro_whoosh

### Community 48 - "logo_click"
Cohesion: 0.25
Nodes (8): logo_click, dur, fade_out, id, match, name, original, start

### Community 49 - "logo_crackle"
Cohesion: 0.25
Nodes (8): logo_crackle, dur, fade_out, id, match, name, original, start

### Community 50 - "popup_pop"
Cohesion: 0.25
Nodes (8): popup_pop, dur, fade_out, id, match, name, original, start

### Community 51 - "riser"
Cohesion: 0.25
Nodes (8): riser, dur, fade_out, id, match, name, original, start

### Community 52 - "title_whoosh"
Cohesion: 0.25
Nodes (8): title_whoosh, dur, fade_out, id, match, name, original, start

### Community 53 - "zoom_whoosh"
Cohesion: 0.25
Nodes (8): zoom_whoosh, dur, fade_out, id, match, name, original, start

### Community 54 - "effects.py"
Cohesion: 0.18
Nodes (10): apply(), combo_key(), in_library(), library_names(), log(), log_title_style(), previous_combo(), recipe() (+2 more)

### Community 55 - "grade_video.py"
Cohesion: 0.23
Nodes (10): band_weights(), build_lut(), _bump(), encode(), grade_rgb(), hsl_to_rgb(), rgb_to_hsl(), sha256() (+2 more)

### Community 56 - "intro_glitch_gold.py"
Cohesion: 0.13
Nodes (12): _edge_keep(), glitch_fits(), glitch_frames(), glitch_offset(), glitch_stats(), glitch_title(), _selftest(), _sheet() (+4 more)

### Community 57 - "Hook effects (Alfonso, 2026-11-21)"
Cohesion: 0.29
Nodes (6): Effect 1: The Flash Effect (glowing white silhouette), Effect 2: Make Yourself Float (floating clones), Effect 3: The Speed Effect (super-speed jump), Effect 4: The Spiderweb Effect (fall from the sky and land), Hook effects (Alfonso, 2026-11-21), Rules for all 4

### Community 58 - "video_text"
Cohesion: 0.20
Nodes (10): video_text, dur, force_gain, hold_end, margin, max_dur, max_gain, min_dur (+2 more)

### Community 59 - "Tools and add-ons"
Cohesion: 0.29
Nodes (6): Built in (nothing to install beyond `scripts/setup.sh`), Claude Code infrastructure, Free coding option (only when you ask for a free run), Generator notes, Tools and add-ons, Video add-ons

### Community 60 - "r9_front_title_curves.js"
Cohesion: 0.06
Nodes (25): A, B, C, { gsap }, out, p, path, { gsap } (+17 more)

### Community 61 - "rel"
Cohesion: 0.23
Nodes (12): rel(), sfx_info(), sfx_log_entry(), audition(), card(), mont(), cfg(), listing() (+4 more)

### Community 62 - "cutout_hit"
Cohesion: 0.67
Nodes (3): fallback, sound, cutout_hit

### Community 63 - "cutout_pop"
Cohesion: 0.67
Nodes (3): fallback, sound, cutout_pop

### Community 64 - "cutout_whoosh"
Cohesion: 0.67
Nodes (3): fallback, sound, cutout_whoosh

### Community 65 - "intro_impact"
Cohesion: 0.67
Nodes (3): fallback, sound, intro_impact

### Community 66 - "intro_whoosh"
Cohesion: 0.67
Nodes (3): fallback, sound, intro_whoosh

### Community 67 - "logo_click"
Cohesion: 0.67
Nodes (3): fallback, sound, logo_click

### Community 68 - "logo_crackle"
Cohesion: 0.67
Nodes (3): fallback, sound, logo_crackle

### Community 69 - "opener_click"
Cohesion: 0.67
Nodes (3): fallback, sound, opener_click

### Community 70 - "opener_crackle"
Cohesion: 0.67
Nodes (3): fallback, sound, opener_crackle

### Community 71 - "opener_impact"
Cohesion: 0.67
Nodes (3): fallback, sound, opener_impact

### Community 72 - "popup_pop"
Cohesion: 0.67
Nodes (3): fallback, sound, popup_pop

### Community 73 - "riser"
Cohesion: 0.67
Nodes (3): fallback, sound, riser

### Community 74 - "snap_hit"
Cohesion: 0.67
Nodes (3): snap_hit, fallback, sound

### Community 75 - "title_whoosh"
Cohesion: 0.67
Nodes (3): title_whoosh, fallback, sound

### Community 76 - "zoom_impact"
Cohesion: 0.67
Nodes (3): zoom_impact, fallback, sound

### Community 77 - "zoom_whoosh"
Cohesion: 0.67
Nodes (3): zoom_whoosh, fallback, sound

### Community 78 - "OverlayLegacy.tsx"
Cohesion: 0.09
Nodes (32): MONTSERRAT, WEIGHT, CalloutMark(), Captions(), cardStyle, clamp, EndCard(), EventAccent() (+24 more)

### Community 79 - "analyze_video.py"
Cohesion: 0.23
Nodes (9): contact_sheets(), detect(), intersect(), main(), motion_curve(), ranges_where(), song_tempo(), main() (+1 more)

### Community 80 - "numpy"
Cohesion: 0.21
Nodes (10): drip_layer(), drip_tips(), flicker(), logo_cards(), luma(), raw(), warm_leak(), zoom() (+2 more)

### Community 82 - "Fonzi style (Style Lab)"
Cohesion: 0.17
Nodes (11): Fonzi style (Style Lab), Locked, Maybe, Not chosen (round 1, unrated), Open questions, Rejected, ROUND 9 VERDICTS (Alfonso, 2026-12-19, via the Style Lab page). NOT YET IN PRODUCTION CODE, RULE ZERO-A: the white text look (Alfonso, 2026-11-23, Director answer 24). PICKED: round 8 A2 "softer glow" (2026-11-23) (+3 more)

### Community 83 - "Carousel.tsx"
Cohesion: 0.19
Nodes (18): react, remotion, CarouselSlide(), CarouselWhite(), pad(), CarouselSlideLegacy(), pad(), BODY (+10 more)

### Community 84 - "Glow"
Cohesion: 0.19
Nodes (22): cardFor(), Glow(), useLook(), backOut(), CalloutMark(), Captions(), clamp, EndCard() (+14 more)

### Community 85 - "motion_cuts.py"
Cohesion: 0.06
Nodes (31): plan_motion_cuts(), audit_md(), beat_snap(), _blur(), clamp(), crop_filter(), cut_kind(), cut_limits() (+23 more)

### Community 86 - "IntroUnfit"
Cohesion: 0.18
Nodes (6): auto_side(), IntroUnfit, _layout(), build(), _side_keep_out(), _strips()

### Community 87 - "Style Lab round 8 (2026-11-23): white text look + video-inside-text intro"
Cohesion: 0.40
Nodes (4): Review checklist (supervisor), Section A: white text look (same Grind Day moments in all four), Section B: video-inside-text intro, GRIND DAY on the Grind Day opening, after the logo opener (3 beats, 1.77 s), Style Lab round 8 (2026-11-23): white text look + video-inside-text intro

### Community 89 - "film_grade.py"
Cohesion: 0.24
Nodes (6): filter_chain(), grade(), grade_rgb(), make_lut(), _sig(), warm_weight()

### Community 98 - "config.yaml"
Cohesion: 0.15
Nodes (12): audio, allow_generated_music, mute_baked_music, original_audio_is_truth, silence_original_audio, songs_dir, openfilm, allow_music (+4 more)

### Community 99 - "_selftest"
Cohesion: 0.28
Nodes (4): _selftest(), bbox(), check(), faces_of()

### Community 100 - "video_length"
Cohesion: 0.40
Nodes (5): video_length, max_seconds, min_seconds, target_seconds, tolerance_seconds

### Community 101 - "opener"
Cohesion: 0.25
Nodes (8): opener, beats, enabled, lead_frames, max_beats, min_beats, sfx_db, target

### Community 103 - "round6/build.py"
Cohesion: 0.17
Nodes (7): build(), big_logo(), brighten(), main(), option(), recolor(), title_state()

### Community 104 - "round9"
Cohesion: 0.50
Nodes (4): round9, rep, title, transition

### Community 105 - "intro"
Cohesion: 0.29
Nodes (7): intro, default_style, logo_sfx_db, logo_styles, max_dur, min_dur, title_styles

### Community 106 - "layers"
Cohesion: 0.40
Nodes (5): blur, color, name, opacity, layers

### Community 107 - "look.tsx"
Cohesion: 0.33
Nodes (5): DEFAULT_LOOK, LookCard, LookCtx, LookLayer, TextLook

## Knowledge Gaps
- **2 isolated node(s):** `DO_NOT_TRACK`, `HYPERFRAMES_NO_TELEMETRY`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 684 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **14 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `die()` connect `die` to `layered_title.py`, `die`, `load_config`, `Graph`, `common.py`, `load_json`, `finish_fx.py`, `analyze_video.py`, `load_json`, `motion_cuts.py`, `effects.py`, `grade_video.py`, `rel`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **What connects `DO_NOT_TRACK`, `HYPERFRAMES_NO_TELEMETRY` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.10144927536231885 - nodes in this community are weakly interconnected._
- **Why does `sfx` connect `library` to `roles`, `config.yaml`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Should `layered_title.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10756302521008404 - nodes in this community are weakly interconnected._
- **Why does `library` connect `library` to `cutout_hit`, `intro_impact`, `intro_whoosh`, `logo_click`, `logo_crackle`, `popup_pop`, `riser`, `title_whoosh`, `zoom_whoosh`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._
- **Should `load_config` be split into smaller, more focused modules?**
  _Cohesion score 0.06377551020408163 - nodes in this community are weakly interconnected._