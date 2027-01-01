# Graph Report - replica-skill  (2027-01-01)

## Corpus Check
- 171 files · ~215,435 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 18 file(s) not represented in the graph (top: (none) 10, .ttf 4, .lock 1)

## Summary
- 2155 nodes · 4080 edges · 176 communities (146 shown, 30 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 47 edges (avg confidence: 0.87)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `81dac61d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- motion_cuts.py
- common.py
- load_json
- text_look.py
- re
- capture.ts
- imgdiff.py
- compare.ts
- analyze_video.py
- OverlayLegacy.tsx
- layered_title.py
- numpy
- r9_front_title_curves.js
- die
- subprocess
- intro_video_text.py
- Overlay.tsx
- intro_glitch_gold.py
- gl-hooks.js
- shutil
- intro_glitch.py
- save_json
- json
- round5/build.py
- remotion/package.json
- Logo3D
- style_fx.py
- lib.ts
- Carousel.tsx
- intro_smash.py
- cut_video.py
- reviews.py
- effects.py
- easing.ts
- frames.ts
- TitleSpec
- fonzi-vfx-worker.md
- clock.js
- google-flow
- Feedback
- gl.ts
- os
- r9_rep_counter.py
- page
- Score
- fonzi-director.md
- fonzi-qa.md
- scripts/package.json
- config.yaml
- multicam_prompt.py
- parity.py
- score_map
- contrast.py
- replica-recon
- Workflow
- plan_motion_cuts
- Multicam shot library (100 shots)
- compilerOptions
- save_json
- shot_library.py
- fonzi-storyboard.md
- fonzi-text-visuals.md
- text_look
- seedance-2.5
- Relight a clip (Higgsfield recipe)
- HANDOVER (refreshed 2026-12-21 after a compaction; older UPDATE sections are in git history)
- round6/build.py
- Fonzi style (Style Lab)
- listing.py
- Recon map: {{app}} ({{platform}})
- fonzi-multicam.md
- library
- video_text
- multicam
- titles
- fonzi-gym-video-editor
- grade_video.py
- The Replica skill
- replica-backend
- replica-build
- Sweep
- wan-free
- Manual way
- Root.tsx
- replica-brand
- replica-deploy
- replica-entrepreneur
- replica-test
- Listing
- marketplace.json
- Capturing a reference
- Canvas, WebGL and 3D
- compareCaptures
- cutout_hit
- higgsfield
- intro_impact
- opener
- intro_whoosh
- logo_click
- logo_crackle
- popup_pop
- riser
- title_whoosh
- zoom_whoosh
- Colour grade + transitions spec (from Alfonso, 2026-11-19, verbatim intent)
- replica-architect
- sweep.py
- replica-design
- replica-diff
- replica-launch
- Verifying the clone
- providers
- generator
- intro
- kling-multicam
- ltx-cheap
- minimax-h3
- Hook effects (Alfonso, 2026-11-21)
- Tools and add-ons
- subprocess
- Architecture: {{your app}} (a rebuild of {{app}}'s core features)
- Repo
- Reading frames and writing the motion spec
- HyperFrames (Alfonso, 2026-11-21)
- _plan_cut
- Deploy checklist: {{your app}}
- Contrast
- higgsfield-prompt.md
- Implementing the motion in the user's stack
- layers
- ltx-2.5
- video_length
- Track
- hyperframes_setup.sh
- openfilm_library.sh
- Style Lab round 8 (2026-11-23): white text look + video-inside-text intro
- roles
- round9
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
- install_extras.sh
- Style Lab round 7: HyperFrames intro options (plan)
- reanimate/scripts/setup.sh
- CLAUDE.md
- capcut_effects_library.md
- flash_cut.md
- xray_hit.md
- fonzi-gym-video-editor/scripts/setup.sh
- SETUP_PROMPT.md
- SOUND-LIBRARY.md
- bug-report.md
- test-plan.md
- fonzi-cuts.md
- cut_limits
- cuts_from_map

## God Nodes (most connected - your core abstractions)
1. `die()` - 71 edges
2. `load_json()` - 58 edges
3. `rel()` - 50 edges
4. `save_json()` - 49 edges
5. `run()` - 44 edges
6. `probe()` - 38 edges
7. `load_config()` - 27 edges
8. `main()` - 24 edges
9. `build()` - 23 edges
10. `finish()` - 23 edges

## Surprising Connections (you probably didn't know these)
- `Planning rules` --references--> `punch_in()`  [INFERRED]
  .claude/agents/fonzi-storyboard.md → fonzi-gym-video-editor/style-lab/round1/build.py
- `Rules` --references--> `cutout()`  [INFERRED]
  .claude/agents/fonzi-cuts.md → fonzi-gym-video-editor/scripts/style_fx.py
- `Video-inside-text intro (Alfonso, 2026-11-23, Director answer 25): PENDING HIS PICK (round 8b B5 or B6)` --references--> `video_text()`  [INFERRED]
  .claude/agents/fonzi-qa.md → fonzi-gym-video-editor/scripts/style_fx.py
- `Video-inside-text intro (Alfonso, 2026-11-23, Director answer 25): PENDING HIS PICK (round 8b B5 or B6)` --references--> `video_text()`  [INFERRED]
  .claude/agents/fonzi-storyboard.md → fonzi-gym-video-editor/scripts/style_fx.py
- `Video-inside-text intro (Alfonso, 2026-11-23, Director answer 25): PENDING HIS PICK (round 8b B5 or B6)` --references--> `video_text()`  [INFERRED]
  .claude/agents/fonzi-text-visuals.md → fonzi-gym-video-editor/scripts/style_fx.py

## Import Cycles
- None detected.

## Communities (176 total, 30 thin omitted)

### Community 0 - "motion_cuts.py"
Cohesion: 0.14
Nodes (12): _blur(), clamp(), crop_filter(), cut_list_md(), frame_measures(), Move, part_for(), _phase_shift() (+4 more)

### Community 1 - "common.py"
Cohesion: 0.15
Nodes (16): probe(), rel(), sfx_file(), sfx_info(), sfx_log_entry(), audition(), card(), mont() (+8 more)

### Community 2 - "load_json"
Cohesion: 0.16
Nodes (9): apply(), lift_joins(), whip(), zoom(), load_json(), plan_from_storyboard(), beat_grid_cut(), pick() (+1 more)

### Community 3 - "text_look.py"
Cohesion: 0.06
Nodes (28): box_pixels(), _demo(), enabled(), for_remotion(), hex_rgb(), look(), pad(), stack() (+20 more)

### Community 4 - "re"
Cohesion: 0.08
Nodes (17): build_popups(), clip(), is_song_video(), main(), no_text_windows(), place(), summary(), walk_text() (+9 more)

### Community 5 - "capture.ts"
Cohesion: 0.05
Nodes (39): a, Action, assetIndex, assetJobs, clipOf(), duration, fps, framesDir (+31 more)

### Community 6 - "imgdiff.py"
Cohesion: 0.08
Nodes (19): compare(), edges(), gray(), main(), _over_white(), _paeth(), PngError, read_png() (+11 more)

### Community 7 - "compare.ts"
Cohesion: 0.06
Nodes (38): a, activity(), bar(), blur(), blurR, c0, capClone, capRef (+30 more)

### Community 8 - "analyze_video.py"
Cohesion: 0.13
Nodes (14): contact_sheets(), detect(), intersect(), main(), motion_curve(), ranges_where(), song_tempo(), run() (+6 more)

### Community 9 - "OverlayLegacy.tsx"
Cohesion: 0.10
Nodes (30): TextLook, CalloutMark(), Captions(), cardStyle, clamp, EndCard(), EventAccent(), ExerciseBar() (+22 more)

### Community 10 - "layered_title.py"
Cohesion: 0.10
Nodes (18): _accent_line(), _back_out(), build(), build_exercise_titles(), cut_session(), depth_move(), drop_specks(), exercise_plans() (+10 more)

### Community 11 - "numpy"
Cohesion: 0.12
Nodes (14): grade_rgb(), _sig(), warm_weight(), drip_layer(), drip_tips(), flicker(), logo_cards(), luma() (+6 more)

### Community 12 - "r9_front_title_curves.js"
Cohesion: 0.06
Nodes (25): A, B, C, { gsap }, out, p, path, { gsap } (+17 more)

### Community 13 - "die"
Cohesion: 0.14
Nodes (17): die(), beat_grid(), beats(), _box(), cfg(), _cycle(), finish(), intro_end() (+9 more)

### Community 14 - "subprocess"
Cohesion: 0.18
Nodes (20): clip(), finish(), frames(), grade_cards(), leak_frame(), logo_bg(), logo_cards(), logo_layers() (+12 more)

### Community 15 - "intro_video_text.py"
Cohesion: 0.12
Nodes (11): cfg(), checks(), clean_title(), _font(), Layout, _luma(), matte_frame(), render() (+3 more)

### Community 16 - "Overlay.tsx"
Cohesion: 0.18
Nodes (23): cardFor(), Glow(), useLook(), backOut(), CalloutMark(), Captions(), clamp, EndCard() (+15 more)

### Community 17 - "intro_glitch_gold.py"
Cohesion: 0.13
Nodes (12): _edge_keep(), glitch_fits(), glitch_frames(), glitch_offset(), glitch_stats(), glitch_title(), _selftest(), _sheet() (+4 more)

### Community 18 - "gl-hooks.js"
Cohesion: 0.16
Nodes (20): attribLayout(), babylonScenes(), describeEl(), describeSource(), frame(), frameStart(), hookRenderer(), hookWebGL() (+12 more)

### Community 19 - "shutil"
Cohesion: 0.15
Nodes (13): check_generator(), resolve(), conform(), ltx_generate(), main(), audio_md5(), env_key(), fal_generate() (+5 more)

### Community 20 - "intro_glitch.py"
Cohesion: 0.13
Nodes (12): _beat_index(), _edge_keep(), glitch_fits(), glitch_frames(), glitch_offset(), glitch_stats(), glitch_title(), _parts() (+4 more)

### Community 21 - "save_json"
Cohesion: 0.13
Nodes (15): popup_text_ok(), base_video(), load_config(), add_sfx(), browser_args(), check_text(), walk(), flag() (+7 more)

### Community 22 - "json"
Cohesion: 0.17
Nodes (17): a_child(), a_segments(), b_child(), b_shared(), env_for(), grab(), grid(), main() (+9 more)

### Community 23 - "round5/build.py"
Cohesion: 0.13
Nodes (15): build_layers(), Checker, ease_out(), encode(), gold_drips(), line(), load_frames(), main() (+7 more)

### Community 24 - "remotion/package.json"
Cohesion: 0.10
Nodes (20): dependencies, gsap@3.13.0, react@18.3.1, react-dom@18.3.1, remotion@4.0.290, @remotion/cli@4.0.290, description, devDependencies (+12 more)

### Community 25 - "Logo3D"
Cohesion: 0.15
Nodes (6): ease_in_out(), fade(), Logo3D, _rot(), _selftest(), run()

### Community 26 - "style_fx.py"
Cohesion: 0.08
Nodes (33): assert_no_pad(), beat_frames(), big_logo(), _black_frac(), crop_box(), cutout(), drip_layer(), drip_tips() (+25 more)

### Community 27 - "lib.ts"
Cohesion: 0.12
Nodes (13): capOf(), listFrames(), pad(), parseSize(), parseTime(), readJson(), SCRIPTS_DIR, a (+5 more)

### Community 28 - "Carousel.tsx"
Cohesion: 0.20
Nodes (17): CarouselSlide(), CarouselWhite(), pad(), CarouselSlideLegacy(), pad(), BODY, DISPLAY, loadOnce() (+9 more)

### Community 29 - "intro_smash.py"
Cohesion: 0.06
Nodes (23): auto_side(), _back_out(), _box(), _cubic_out(), _frame_boxes(), _gap(), IntroUnfit, _layout() (+15 more)

### Community 30 - "cut_video.py"
Cohesion: 0.19
Nodes (11): atempo(), cut_list_intro(), main(), q(), video_filter(), english_only(), fmt(), main() (+3 more)

### Community 31 - "reviews.py"
Cohesion: 0.16
Nodes (14): caption_pages(), clean(), analyse(), FeedbackError, _host(), load_reviews(), load_themes(), main() (+6 more)

### Community 32 - "effects.py"
Cohesion: 0.18
Nodes (10): apply(), combo_key(), in_library(), library_names(), log(), log_title_style(), previous_combo(), recipe() (+2 more)

### Community 33 - "easing.ts"
Cohesion: 0.14
Nodes (14): a, EASINGS, eps, extremes, firstChange, fits, fromMs, matrixPart() (+6 more)

### Community 34 - "frames.ts"
Cohesion: 0.13
Nodes (15): a, args, crop, dur, end, fps, info, input (+7 more)

### Community 35 - "TitleSpec"
Cohesion: 0.17
Nodes (7): _fit(), _font(), _line(), _lines(), _overlap_x(), place_title(), TitleSpec

### Community 36 - "fonzi-vfx-worker.md"
Cohesion: 0.33
Nodes (5): Before you start, Report back (always this shape), Rules (Alfonso's, never broken), Video-inside-text intro (Alfonso, 2026-11-23, Director answer 25): PENDING HIS PICK (round 8b B5 or B6), White text look (Alfonso, 2026-11-23, Director answer 24): THE DEFAULT, he picked round 8 A2 "softer glow"

### Community 37 - "clock.js"
Cohesion: 0.28
Nodes (10): addTimer(), advance(), arm(), call(), fire(), freeze(), keeper(), runFrame() (+2 more)

### Community 38 - "google-flow"
Cohesion: 0.13
Nodes (15): api, aspect_ratio, broll_model, clip_seconds, daily_credits, if_blocked_at_peak, max_clip_seconds, min_clip_seconds (+7 more)

### Community 40 - "gl.ts"
Cohesion: 0.23
Nodes (11): saveAsset(), Channel, classify(), r4(), slug(), suffix(), summarize(), writeGlArtifacts() (+3 more)

### Community 42 - "r9_rep_counter.py"
Cohesion: 0.34
Nodes (9): draw_a(), draw_b(), draw_c(), font(), layer(), main(), rep_label(), scaled_text() (+1 more)

### Community 43 - "page"
Cohesion: 0.22
Nodes (5): canvas(), Cli, Compare, page(), rect()

### Community 45 - "fonzi-director.md"
Cohesion: 0.15
Nodes (12): Alfonso's standing answers (2026-11-15, apply to every video, do not ask again), Approval and hand-off (Alfonso posts himself), Camera angles (Alfonso's standing rule, 2026-11-14), Extras, Fully automatic (standing rule), Layered Title (Documentary Gold), Safety rules (locked), The locked order (never change it, never skip a step) (+4 more)

### Community 46 - "fonzi-qa.md"
Cohesion: 0.14
Nodes (13): Alfonso's standing answers (2026-11-15), Camera angles: Alfonso's standing rule (2026-11-14), Fonzi style (Style Lab, locked 2026-11-20), Gold titles behind him (Alfonso, 2026-11-18), Layered Title (Documentary Gold) (Alfonso's rule, 2026-11-14), Length: HARD RULE, 90 seconds (Alfonso, 2026-11-17), Pop-up cards (Alfonso, 2026-11-17), Rules (+5 more)

### Community 47 - "scripts/package.json"
Cohesion: 0.21
Nodes (12): dependencies, ffmpeg-static@^5.2.0, pixelmatch@^8.0.0, playwright@1.64.1, pngjs@^7.0.0, name, private, type (+4 more)

### Community 48 - "config.yaml"
Cohesion: 0.15
Nodes (12): audio, allow_generated_music, mute_baked_music, original_audio_is_truth, silence_original_audio, songs_dir, openfilm, allow_music (+4 more)

### Community 49 - "multicam_prompt.py"
Cohesion: 0.22
Nodes (9): boundaries(), main(), mid_word(), overlap(), parse_time(), rep_points(), retime(), scene_cuts() (+1 more)

### Community 50 - "parity.py"
Cohesion: 0.29
Nodes (7): combine(), load(), main(), MatrixError, render(), score(), visual_scores()

### Community 51 - "score_map"
Cohesion: 0.24
Nodes (5): beat_snap(), _locked_in_map(), plan_zoom_edge(), score_map(), Tracks

### Community 52 - "contrast.py"
Cohesion: 0.26
Nodes (9): check(), colours(), default_pairs(), flatten(), luminance(), main(), parse_hex(), ratio() (+1 more)

### Community 53 - "replica-recon"
Cohesion: 0.15
Nodes (12): Output, replica-recon, Step 1: scope, Step 2: list the sources, Step 3: screen inventory, Step 4: user flows, Step 5: components, Step 6: inferred data model (+4 more)

### Community 54 - "Workflow"
Cohesion: 0.17
Nodes (11): 0. Scope, 1. Setup, 2. Capture the reference, 3. Write the motion spec, 4. Build, 5. Verify, fix, repeat, 6. Report, Pitfalls that waste rounds (+3 more)

### Community 55 - "plan_motion_cuts"
Cohesion: 0.31
Nodes (6): build_pieces(), _edge_speed(), _effect_span(), keep_ranges(), plan_motion_cuts(), seg_len()

### Community 56 - "Multicam shot library (100 shots)"
Cohesion: 0.17
Nodes (11): Body detail close-ups, Camera height, Cinematic, Direction around you, Flow prompt template (one per shot), Lens and composition, Multicam shot library (100 shots), Point of view (+3 more)

### Community 57 - "compilerOptions"
Cohesion: 0.17
Nodes (11): compilerOptions, esModuleInterop, jsx, lib, module, moduleResolution, noEmit, skipLibCheck (+3 more)

### Community 58 - "save_json"
Cohesion: 0.12
Nodes (12): find_duplicate(), fingerprint(), fingerprint_distance(), save_json(), sha256(), main(), show(), Graph (+4 more)

### Community 59 - "shot_library.py"
Cohesion: 0.26
Nodes (7): description(), last_video_shots(), load(), log_shots(), pick(), _pick(), top_down_rule()

### Community 60 - "fonzi-storyboard.md"
Cohesion: 0.17
Nodes (11): Alfonso's standing answers (2026-11-15), Fonzi style (Style Lab, locked 2026-11-20), Gold titles behind him (Alfonso, 2026-11-18), Length: HARD RULE, 90 seconds (Alfonso, 2026-11-17), Plan cuts on motion (Alfonso, 2026-11-23, Director standing answer 26), Planning rules, Pop-up cards: plan "lifts" and one "form_tip" on every gym reel (Alfonso, 2026-11-17), Steps (+3 more)

### Community 61 - "fonzi-text-visuals.md"
Cohesion: 0.17
Nodes (11): Cut-out, camera drift and sound effects (Alfonso, 2026-11-19), Fonzi style (Style Lab, locked 2026-11-20), Gold titles behind him (Alfonso, 2026-11-18), Layered Title (Documentary Gold): only when it seems right (Alfonso's rule, 2026-11-14), Pop-up cards on every gym reel (Alfonso's rule, 2026-11-17), Round 9 pieces (Alfonso 2026-12-19, kept in Style Lab, rotated per video; switches in config.yaml `round9:` and `progress:`), Rules, Steps (+3 more)

### Community 62 - "text_look"
Cohesion: 0.18
Nodes (11): behind, color, opacity, radius, text_look, box_alpha_max, card, color (+3 more)

### Community 63 - "seedance-2.5"
Cohesion: 0.18
Nodes (11): seedance-2.5, api, aspect_ratio, cost_per_second_usd, key_env, max_clip_seconds, min_clip_seconds, model (+3 more)

### Community 64 - "Relight a clip (Higgsfield recipe)"
Cohesion: 0.18
Nodes (10): 1. Connect Higgsfield, 2. Attach your clip and frame, paste the prompt, 3. Approve the still, then get the video, If it goes wrong, Relight a clip (Higgsfield recipe), The 21 looks, The 3 steps, The prompt (+2 more)

### Community 65 - "HANDOVER (refreshed 2026-12-21 after a compaction; older UPDATE sections are in git history)"
Cohesion: 0.12
Nodes (16): Done, HANDOVER (refreshed 2026-12-21 after a compaction; older UPDATE sections are in git history), Key decisions, Key files, Left to do, Next step, UPDATE 2026-12-21 (batch video 5 "Day Five" SHIPPED; batch of 5 complete), UPDATE 2026-12-26 (Leg Day SHIPPED, video 3 of 5) (+8 more)

### Community 66 - "round6/build.py"
Cohesion: 0.29
Nodes (6): big_logo(), brighten(), main(), option(), recolor(), title_state()

### Community 67 - "Fonzi style (Style Lab)"
Cohesion: 0.17
Nodes (11): Fonzi style (Style Lab), Locked, Maybe, Not chosen (round 1, unrated), Open questions, Rejected, ROUND 9 VERDICTS (Alfonso, 2026-12-19, via the Style Lab page). NOT YET IN PRODUCTION CODE, RULE ZERO-A: the white text look (Alfonso, 2026-11-23, Director answer 24). PICKED: round 8 A2 "softer glow" (2026-11-23) (+3 more)

### Community 68 - "listing.py"
Cohesion: 0.33
Nodes (6): has_emoji(), length(), lint(), main(), render(), words()

### Community 69 - "Recon map: {{app}} ({{platform}})"
Cohesion: 0.18
Nodes (10): Components, Core loop, Feature matrix, Flows, Inferred data model, Out of scope (cannot or should not be cloned), Recon map: {{app}} ({{platform}}), Screens (+2 more)

### Community 70 - "fonzi-multicam.md"
Cohesion: 0.20
Nodes (9): Extra generator job, only on the Director's order: EXTEND a too-short clip, free-local: make the angles yourself from his real footage, Identity references for Google Flow packs (Alfonso, 2026-11-19), Job (a): PROMPT-MAKER ONLY. This job NEVER generates video., Job (b): GENERATOR — fully automatic, nothing asked of Alfonso, Later upgrades (only when the Director says so), Rules for job (b), Top-down rule (Alfonso, 2026-11-15) (+1 more)

### Community 71 - "library"
Cohesion: 0.20
Nodes (10): hook, popup, title, sfx, enabled, events, library, licence (+2 more)

### Community 72 - "video_text"
Cohesion: 0.20
Nodes (10): video_text, dur, force_gain, hold_end, margin, max_dur, max_gain, min_dur (+2 more)

### Community 73 - "multicam"
Cohesion: 0.20
Nodes (10): multicam, broll_seconds, flow_prompt, local_shot_seconds, max_shot_seconds, min_shot_seconds, require_top_down, shots (+2 more)

### Community 74 - "titles"
Cohesion: 0.20
Nodes (10): back_push, drift_px, enabled, front_push, titles, cut_every, cut_model, max_back_cover (+2 more)

### Community 75 - "fonzi-gym-video-editor"
Cohesion: 0.20
Nodes (9): fonzi-gym-video-editor, Make it yours, Multicam angles: fully automatic, Notes, Posting to Meta, Run it, Safety rules (locked into the agents and the scripts), The team (+1 more)

### Community 76 - "grade_video.py"
Cohesion: 0.23
Nodes (11): band_weights(), build_lut(), _bump(), encode(), grade_rgb(), hsl_to_rgb(), main(), rgb_to_hsl() (+3 more)

### Community 77 - "The Replica skill"
Cohesion: 0.20
Nodes (9): Credit, Files, Fine print, How to use it, Install, License, The eleven, The Replica skill (+1 more)

### Community 78 - "replica-backend"
Cohesion: 0.20
Nodes (9): Auth, Database, Email and jobs, Integrations, Output, Payments, replica-backend, Security checklist (+1 more)

### Community 79 - "replica-build"
Cohesion: 0.20
Nodes (9): Definition of done, per screen, Output, replica-build, Step 1: the shell, Step 2: the vertical slice, Step 3: screen by screen, Step 4: the build log, The rules (+1 more)

### Community 81 - "wan-free"
Cohesion: 0.22
Nodes (9): wan-free, api, key_env, max_clip_seconds, min_clip_seconds, model, seed, space (+1 more)

### Community 82 - "Manual way"
Cohesion: 0.22
Nodes (8): 1. Copy the repo to the new account's GitHub, 2. Connect GitHub in the new Claude account, 3. Make the cloud environment (claude.ai/code, Environments, New), 4. Start a session and paste this as the first message, Manual way, Moving the gym video editor to a NEW Claude account, The easy way (Claude sets itself up), What does NOT move (send again when needed)

### Community 83 - "Root.tsx"
Cohesion: 0.28
Nodes (7): brand, demo, demoSlide, Root(), CarouselProps, OverlayProps, remotion

### Community 84 - "replica-brand"
Cohesion: 0.22
Nodes (8): Output, replica-brand, Step 1: the name, Step 2: the checks, run, not assumed, Step 3: palette, Step 4: logo brief, Step 5: voice, Step 6: the sweep

### Community 85 - "replica-deploy"
Cohesion: 0.22
Nodes (8): Output, replica-deploy, Step 1: preflight, Step 2: production services, Step 3: host and domain, Step 4: watch it, Step 5: mobile, if there is an app, The rules

### Community 86 - "replica-entrepreneur"
Cohesion: 0.22
Nodes (8): Output, replica-entrepreneur, Step 1: collect, Step 2: rank, Step 3: three lists, Step 4: the fix plan, Step 5: the angle, The rules, which are not negotiable

### Community 87 - "replica-test"
Cohesion: 0.22
Nodes (8): Output, replica-test, Step 1: the plan, Step 2: automate what you can, Step 3: click through the rest, Step 4: report bugs, Step 5: fix loop, The rule

### Community 89 - "marketplace.json"
Cohesion: 0.25
Nodes (7): description, name, owner, name, url, plugins, $schema

### Community 90 - "Capturing a reference"
Cohesion: 0.25
Nodes (7): Canvas, WebGL and 3D, Capturing a reference, Capturing the clone, Live website, Prototype and animation files, Through a real browser instead, Video, screen recording, gif

### Community 91 - "Canvas, WebGL and 3D"
Cohesion: 0.25
Nodes (7): Building, Canvas, WebGL and 3D, Capture, Limits that remain, Reading the trace into the spec, Verifying, What you get

### Community 93 - "cutout_hit"
Cohesion: 0.25
Nodes (8): dur, fade_out, id, match, name, original, start, cutout_hit

### Community 94 - "higgsfield"
Cohesion: 0.25
Nodes (8): higgsfield, aspect_ratio, clip_seconds, enabled, max_reference_images, mode, model, sound

### Community 95 - "intro_impact"
Cohesion: 0.25
Nodes (8): dur, fade_out, id, match, name, original, start, intro_impact

### Community 96 - "opener"
Cohesion: 0.25
Nodes (8): opener, beats, enabled, lead_frames, max_beats, min_beats, sfx_db, target

### Community 97 - "intro_whoosh"
Cohesion: 0.25
Nodes (8): dur, fade_out, id, match, name, original, start, intro_whoosh

### Community 98 - "logo_click"
Cohesion: 0.25
Nodes (8): logo_click, dur, fade_out, id, match, name, original, start

### Community 99 - "logo_crackle"
Cohesion: 0.25
Nodes (8): logo_crackle, dur, fade_out, id, match, name, original, start

### Community 100 - "popup_pop"
Cohesion: 0.25
Nodes (8): popup_pop, dur, fade_out, id, match, name, original, start

### Community 101 - "riser"
Cohesion: 0.25
Nodes (8): riser, dur, fade_out, id, match, name, original, start

### Community 102 - "title_whoosh"
Cohesion: 0.25
Nodes (8): title_whoosh, dur, fade_out, id, match, name, original, start

### Community 103 - "zoom_whoosh"
Cohesion: 0.25
Nodes (8): zoom_whoosh, dur, fade_out, id, match, name, original, start

### Community 104 - "Colour grade + transitions spec (from Alfonso, 2026-11-19, verbatim intent)"
Cohesion: 0.25
Nodes (7): Brandon Bartley, Brayan Jimenez, Can do from any footage vs needs filming, Colour grade: 5 steps, in this exact order (the LUT comes second, not last), Colour grade + transitions spec (from Alfonso, 2026-11-19, verbatim intent), Jon Cudi (about 2 s each), Transitions (in this order)

### Community 105 - "replica-architect"
Cohesion: 0.25
Nodes (7): Output, replica-architect, Step 1: the stack, Step 2: the schema, Step 3: the API, Step 4: the parts that bite, Step 5: build order

### Community 106 - "sweep.py"
Cohesion: 0.43
Nodes (6): build_patterns(), is_binary(), main(), norm_hex(), render(), sweep()

### Community 107 - "replica-design"
Cohesion: 0.25
Nodes (7): Output, replica-design, Step 1: measure, do not guess, Step 2: write the tokens, Step 3: component specs, Step 4: build the primitives, The rules

### Community 108 - "replica-diff"
Cohesion: 0.25
Nodes (7): Output, replica-diff, Step 1: feature parity, Step 2: layout diff, Step 3: behaviour diff, Step 4: the report, What parity means here

### Community 109 - "replica-launch"
Cohesion: 0.25
Nodes (7): Output, replica-launch, Step 1: landing page, Step 2: pricing, Step 3: store listing, Step 4: launch plan, The rules

### Community 110 - "Verifying the clone"
Cohesion: 0.29
Nodes (6): Pass criteria, Reading failures → usual fix, Report block, Verifying the clone, What compare.ts tells you, When to stop

### Community 111 - "providers"
Cohesion: 0.29
Nodes (7): api, cost_per_second_usd, api, cost_per_second_usd, providers, free-local, local-reframe

### Community 112 - "generator"
Cohesion: 0.29
Nodes (7): generator, blocked, extend_provider, max_generated_seconds, order, paid_needs_yes_spend, provider

### Community 113 - "intro"
Cohesion: 0.29
Nodes (7): intro, default_style, logo_sfx_db, logo_styles, max_dur, min_dur, title_styles

### Community 114 - "kling-multicam"
Cohesion: 0.29
Nodes (7): api, aspect_ratio, key_env, max_clip_seconds, min_clip_seconds, model, kling-multicam

### Community 115 - "ltx-cheap"
Cohesion: 0.29
Nodes (7): api, aspect_ratio, cost_per_second_usd, key_env, model, resolution, ltx-cheap

### Community 116 - "minimax-h3"
Cohesion: 0.29
Nodes (7): api, generate_audio, key_env, max_clip_seconds, min_clip_seconds, model, minimax-h3

### Community 117 - "Hook effects (Alfonso, 2026-11-21)"
Cohesion: 0.29
Nodes (6): Effect 1: The Flash Effect (glowing white silhouette), Effect 2: Make Yourself Float (floating clones), Effect 3: The Speed Effect (super-speed jump), Effect 4: The Spiderweb Effect (fall from the sky and land), Hook effects (Alfonso, 2026-11-21), Rules for all 4

### Community 118 - "Tools and add-ons"
Cohesion: 0.29
Nodes (6): Built in (nothing to install beyond `scripts/setup.sh`), Claude Code infrastructure, Free coding option (only when you ask for a free run), Generator notes, Tools and add-ons, Video add-ons

### Community 119 - "subprocess"
Cohesion: 0.17
Nodes (8): main(), up(), levels(), main(), main(), sha(), whip(), zoom()

### Community 120 - "Architecture: {{your app}} (a rebuild of {{app}}'s core features)"
Cohesion: 0.29
Nodes (6): API, Architecture: {{your app}} (a rebuild of {{app}}'s core features), Build order, Schema, Stack, The parts that bite

### Community 122 - "Reading frames and writing the motion spec"
Cohesion: 0.33
Nodes (5): How to read a sheet, Patterns worth recognising, Reading frames and writing the motion spec, spec.md template, Where the numbers come from

### Community 123 - "HyperFrames (Alfonso, 2026-11-21)"
Cohesion: 0.33
Nodes (5): Allowed, House style every composition must follow, HyperFrames (Alfonso, 2026-11-21), Never, Production intro (Director, round 7 to production, 2026-11-22)

### Community 124 - "_plan_cut"
Cohesion: 0.22
Nodes (5): motion_text(), plan_cut(), _plan_cut(), score_pair(), stillness_reason()

### Community 125 - "Deploy checklist: {{your app}}"
Cohesion: 0.33
Nodes (5): Deploy checklist: {{your app}}, Domain, Preflight (all must pass), Production, Watch

### Community 127 - "higgsfield-prompt.md"
Cohesion: 0.40
Nodes (4): IF SOMETHING IS MISSING, OUTPUT FORMAT (copy this structure exactly), QUALITY RULES WHEN WRITING THE PROMPT, STRICT RULES

### Community 128 - "Implementing the motion in the user's stack"
Cohesion: 0.40
Nodes (4): Details that make or break the match, Easing equivalents, Implementing the motion in the user's stack, Patterns

### Community 129 - "layers"
Cohesion: 0.40
Nodes (5): blur, color, name, opacity, layers

### Community 130 - "ltx-2.5"
Cohesion: 0.40
Nodes (5): api, broll_only, key_env, model, ltx-2.5

### Community 131 - "video_length"
Cohesion: 0.40
Nodes (5): video_length, max_seconds, min_seconds, target_seconds, tolerance_seconds

### Community 133 - "hyperframes_setup.sh"
Cohesion: 0.40
Nodes (3): DO_NOT_TRACK, HYPERFRAMES_NO_TELEMETRY, hyperframes_setup.sh script

### Community 134 - "openfilm_library.sh"
Cohesion: 0.70
Nodes (4): install(), music_allowed(), of(), openfilm_library.sh script

### Community 135 - "Style Lab round 8 (2026-11-23): white text look + video-inside-text intro"
Cohesion: 0.40
Nodes (4): Review checklist (supervisor), Section A: white text look (same Grind Day moments in all four), Section B: video-inside-text intro, GRIND DAY on the Grind Day opening, after the logo opener (3 beats, 1.77 s), Style Lab round 8 (2026-11-23): white text look + video-inside-text intro

### Community 136 - "roles"
Cohesion: 0.50
Nodes (4): fallback, sound, cutout_click, roles

### Community 137 - "round9"
Cohesion: 0.50
Nodes (4): round9, rep, title, transition

### Community 138 - "cutout_hit"
Cohesion: 0.67
Nodes (3): fallback, sound, cutout_hit

### Community 139 - "cutout_pop"
Cohesion: 0.67
Nodes (3): fallback, sound, cutout_pop

### Community 140 - "cutout_whoosh"
Cohesion: 0.67
Nodes (3): fallback, sound, cutout_whoosh

### Community 141 - "intro_impact"
Cohesion: 0.67
Nodes (3): fallback, sound, intro_impact

### Community 142 - "intro_whoosh"
Cohesion: 0.67
Nodes (3): fallback, sound, intro_whoosh

### Community 143 - "logo_click"
Cohesion: 0.67
Nodes (3): fallback, sound, logo_click

### Community 144 - "logo_crackle"
Cohesion: 0.67
Nodes (3): fallback, sound, logo_crackle

### Community 145 - "opener_click"
Cohesion: 0.67
Nodes (3): fallback, sound, opener_click

### Community 146 - "opener_crackle"
Cohesion: 0.67
Nodes (3): fallback, sound, opener_crackle

### Community 147 - "opener_impact"
Cohesion: 0.67
Nodes (3): fallback, sound, opener_impact

### Community 148 - "popup_pop"
Cohesion: 0.67
Nodes (3): fallback, sound, popup_pop

### Community 149 - "riser"
Cohesion: 0.67
Nodes (3): fallback, sound, riser

### Community 150 - "snap_hit"
Cohesion: 0.67
Nodes (3): snap_hit, fallback, sound

### Community 151 - "title_whoosh"
Cohesion: 0.67
Nodes (3): title_whoosh, fallback, sound

### Community 152 - "zoom_impact"
Cohesion: 0.67
Nodes (3): zoom_impact, fallback, sound

### Community 153 - "zoom_whoosh"
Cohesion: 0.67
Nodes (3): zoom_whoosh, fallback, sound

### Community 173 - "fonzi-cuts.md"
Cohesion: 0.22
Nodes (7): Cut on motion (Alfonso, 2026-11-23, Director standing answer 26), every gym video, Fonzi style (Style Lab, locked 2026-11-20), Length: HARD RULE, 90 seconds (Alfonso, 2026-11-17), Rules, Steps, hard_rules_ok(), matched()

## Knowledge Gaps
- **2 isolated node(s):** `DO_NOT_TRACK`, `HYPERFRAMES_NO_TELEMETRY`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1113 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **30 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `video_text()` connect `style_fx.py` to `Fonzi style (Style Lab)`, `fonzi-vfx-worker.md`, `numpy`, `fonzi-qa.md`, `subprocess`, `fonzi-storyboard.md`, `fonzi-text-visuals.md`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **What connects `DO_NOT_TRACK`, `HYPERFRAMES_NO_TELEMETRY` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `motion_cuts.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._
- **Why does `die()` connect `die` to `effects.py`, `common.py`, `load_json`, `motion_cuts.py`, `re`, `analyze_video.py`, `layered_title.py`, `grade_video.py`, `multicam_prompt.py`, `shutil`, `save_json`, `save_json`, `shot_library.py`, `cut_video.py`?**
  _High betweenness centrality (0.013) - this node is a cross-community bridge._
- **Should `text_look.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06334841628959276 - nodes in this community are weakly interconnected._
- **Why does `load_json()` connect `load_json` to `effects.py`, `common.py`, `motion_cuts.py`, `re`, `layered_title.py`, `grade_video.py`, `die`, `multicam_prompt.py`, `shutil`, `save_json`, `json`, `save_json`, `cut_video.py`?**
  _High betweenness centrality (0.012) - this node is a cross-community bridge._
- **Should `re` be split into smaller, more focused modules?**
  _Cohesion score 0.07676767676767676 - nodes in this community are weakly interconnected._