# CHANGELOG

## 2026-12-23
- **[Antigravity]** Inspected workspace `c:\Users\achyuth gowda m\OneDrive\Desktop\ai video` (confirmed empty, no existing Git repository, screenplay, or reference images).
- **[Antigravity]** Scaffolded shared `AI-CINEMATIC-STUDIO` directory structure (`source/`, `production_bible/`, `preproduction/`, `antigravity/`, `claude_code/`, `video_generation/`, `audio/`, `editing/`, `quality_control/`, `final_movie/`, `tools/`).
- **[Antigravity]** Created `.gitignore`, `README.md`, `PROJECT_RULES.md`, `PROJECT_STATUS.md`, `TASK_BOARD.md`, and `CHANGELOG.md`.
- **[Antigravity]** Initialized Git repository on `main` branch (`INIT-01`).
- **[Antigravity]** Ingested all 6 official reference images into `source/character_references/` (`INIT-02a`) and created visual authority entries in `production_bible/characters/character_bible.md` (`CRE-02` partial).
- **[Antigravity]** Authored `production_bible/visual_style/visual_style_guide.md`, `production_bible/props/props_bible.md`, and `production_bible/continuity/continuity_rules.md` (`CRE-02` partial).
- **[Antigravity]** Completed `CRE-01` (`screenplay_analysis.md`, `scene_breakdown.md`), `CRE-02` (`location_bible.md`, `voice_direction.md`), and `M1-01` (`scene_01_shots.md`, `scene_01_prompts.md`). Unblocked `TECH-07` for Claude Code.
- **[Antigravity]** Completed `TECH-08` (extended `.gitignore` for audio/approved/exports; deferred Git LFS) and added `audio/dialogue/scene_01_audio_cue_sheet.md` and `preproduction/production_schedule/production_schedule.md`.
- **[Claude Code]** Copied the original screenplay, unmodified, to `source/movie_script/the_hollow_crown_of_ashenvale_30min_script.md` (`INIT-02b`); `CRE-01` moved to `READY`.
- **[Claude Code]** Measured hardware, tools and a 3840x1606 24 fps encode test in `claude_code/reports/hardware_compatibility.md` (`TECH-01` part 1).
- **[Claude Code]** Added tasks `TECH-03` to `TECH-08` to the task board.
- **[Claude Code]** Wrote `claude_code/reports/model_comparison.md` from current sources; `TECH-01` moved to `REVIEW` pending the owner's model choice. No models downloaded.
- **[Claude Code]** Built and tested the FFmpeg assembler (`TECH-05`) and technical QC (`TECH-06`); 19 tests pass. Added `editing/timelines/scene_01.json` and rendered a silent Scene 1 animatic of labelled slates.
- **[Claude Code]** Wrote the technical architecture, MCP registry and installation guide (`TECH-02`, in `REVIEW` until the first install is confirmed).
- **[Claude Code]** Installed ComfyUI and Wan 2.2 5B in `C:\AI` and generated the first test clip (640x352, 25 frames, 8 steps, 98 s on battery). Full-size benchmark still to run (`TECH-04`).
- **[Claude Code]** Benchmarked Wan 2.2 5B (`TECH-04`): 5 seconds at 1280x704 in 20 min 28 s. Costume held; Kaelen's face drifted during a large head turn. `TECH-02` and `TECH-03` completed.
- **[Claude Code]** Second Wan 2.2 5B test with a nearly still head: Kaelen's face held; eye colour shifted after a blink.
- **[Claude Code]** Installed FLUX.2 klein 4B and tested stills for `S01-SH05`: Kaelen matches his reference with two crops and a detailed prompt, about 20 s per image.
- **[Claude Code]** Added `MASTER_PROMPT.md`: the Executive Producer moved Antigravity's creative role to a new Claude chat.

## 2026-12-24
- **[Creative chat]** Added Kaelen's blue-grey eyes, face scratches and bare right hand to the bible and continuity rules.
- **[Creative chat]** Split Scene 1 into 35 angles that add up to 2:30, and rewrote the prompts per angle with the benchmark lessons. Awaiting approval.
- **[Executive Producer]** Approved the Scene 1 angle plan. Decided that Nyx-7's talons are dark metal.
- **[Creative chat]** Rejected the `S01-SH05` test clip (white streak on the forehead). Made test stills of Kaelen, Nyx-7, the gauntlet and the observatory, and found that stills must be generated at 1280x544.
- **[Creative chat]** Made the Scene 1 storyboard: 35 stills picked, faults and lessons recorded in `quality_control/visual/scene_01_review.md`. Awaiting approval.
- **[Executive Producer]** Approved the Scene 1 storyboard, then sent a new director's brief that asks for an anime look.
- **[Creative chat]** Wrote `preproduction/directors_report.md`. Prepared new prompts for SH01-B and SH04-D. Animation waits for the look decision.
- **[Executive Producer]** Decided that the film stays photorealistic, not anime.
- **[Creative chat]** With the owner's approval, added a list of character and Reliquary changes by scene to `continuity_rules.md`. Four points the script leaves open wait for the owner.
- **[Creative chat]** First clip checked: `S01-SH05-B` take 1 passed and is ready for lip-sync.
- **[Creative chat]** Made a first version of all 12 Scene 1 sound and music cues with `audio/scene_01_synth.py`. Levels measured; nobody has approved it by ear yet.
- **[Creative chat]** Added the tracker files the Executive Producer asked for, and a draft Scene 2 angle plan.
- **[Creative chat]** The technical chat spotted two faults in approved stills. Repainted the sun in SH01-A and SH01-B as a partial eclipse (awaiting approval); SH09-B still has to be redone.
- **[Creative chat]** Rejected the first Nyx-7 clip (the head fails) and wrote a gentler movement prompt.
- **[Creative chat]** At the Executive Producer's request for Dolby Atmos, made a test surround mix of Scene 1 with 5.1 and headphone versions. The technical chat's `surround.py` will be the film's version. Neither is an official Dolby Atmos file.

## 2026-12-25
- **[Executive Producer]** Approved the partial-eclipse sky in SH01-A and SH01-B.
- **[Executive Producer]** Gave the Scene 1 clips the graphics card before the long Blender render.
- **[Executive Producer]** Approved the Scene 2 angle plan.
- **[Creative chat]** Wrote picture and movement prompts for all 42 Scene 2 angles. Not tested yet.
- **[Creative chat]** Checked the technical chat's surround tool and asked for two sound position changes.
- **[Creative chat]** Inspected Scene 1: failed, because no angle moves yet. Rewrote 12 movement prompts and replaced two old pictures.
