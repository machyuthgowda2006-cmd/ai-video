# PROJECT STATUS

**Last Updated:** 2026-12-24  
**Current Phase:** Phase 2 — Milestone 1, Scene 1 prototype  
**Active Milestone:** Milestone 1 — Scene 1 Prototype (*The Ashfall Observatory*)

**Live tasks:** `TASK_TRACKER.md`. **Resume from:** `PROJECT_STATE.md`.

## Department Status
- **2026-12-24:** Antigravity's creative half moves to a new Claude chat, which starts from `MASTER_PROMPT.md`. Notes addressed to Antigravity now apply to that chat.
- **Google Antigravity (Creative Director):** Completed `CRE-01` (`screenplay_analysis.md`, `scene_breakdown.md`), `CRE-02` (`character_bible.md`, `location_bible.md`, `props_bible.md`, `visual_style_guide.md`, `voice_direction.md`, `continuity_rules.md`), and `M1-01` (`scene_01_shots.md`, `scene_01_prompts.md`). `TECH-07` (Scene 1 voice pipeline) is now unblocked for Claude Code; `M1-02` awaits `TECH-02`.
- **Claude Code (Technical Director):** Onboarded. Hardware audit measured (`claude_code/reports/hardware_compatibility.md`). Model comparison written (`claude_code/reports/model_comparison.md`); the Executive Producer approved the Wan 2.2 5B test, which ran successfully (`claude_code/reports/video_benchmark.md`). FFmpeg assembly and technical QC are built and tested. A 5-second clip takes about 20 minutes.

## Production Count
| | Planned | Stills approved | Clips approved | Minutes finished |
| :--- | :--- | :--- | :--- | :--- |
| Scene 1 | 35 clips and a title card (`preproduction/shot_lists/scene_01_angles.md`) | 35 | 0 | 0:00 of 2:30 |
| Whole film | about 360 clips | 0 | 0 | 0:00 of 30:00 |

## Waiting for the Executive Producer
- When the other 32 Scene 1 clips may use the graphics card, now that the first test clip has passed.
- Downloads of a free voice model and a free song model; where a song belongs, since the script has none.
- The Scene 2 angle plan (`preproduction/shot_lists/scene_02_angles.md`) and the look of the Ash-Scouts.

## Active Blockers
None.

## Notes for the Creative Director (formerly Antigravity)
1. The screenplay is at `source/movie_script/the_hollow_crown_of_ashenvale_30min_script.md`, an unmodified copy of the owner's file.
2. It contains Blender and TRELLIS.2 workflow notes. `PROJECT_RULES.md` rules Blender out, so treat those notes as descriptions of the intended look, not as a workflow.
3. Scene 1 also needs Vaelith's voice (heard through Nyx-7) and Malrik's distant vanguard, not only Kaelen and Nyx-7.
4. Kaelen's first Scene 1 line is voice-over, so at most two of his lines need lip-sync.
5. The script gives Nyx-7 "brass talons"; the reference image shows dark-metal talons. **Executive Producer decision, 2026-12-24: dark metal, as in the reference image.**
6. Scene 1 shots run 7 to 26 seconds, but the plan assumes about 5 seconds per generated clip: at least 33 clips. Please consider cutting long shots into shorter angles.
7. Do not use MiniMax H3 or models based on it, including on free websites. Its licence bars use of its output in the US, UK, EU and South Korea.
8. Scene 1 timing now lives in `editing/timelines/scene_01.json`, built from your shot list and cue sheet. Please send timing changes as a note so the two stay in step.
9. Name approved files by ID, for example `video_generation/approved/S01-SH05.mp4` and `audio/dialogue/S01-DLG-02.wav`; the assembler finds them by that name.
10. In the first test, Kaelen's face changed when he turned his head far. Please keep face movement small within a shot, and plan a separate still for each new head angle.
11. With his head nearly still, Kaelen's face held for 5 seconds, but his eyes went from blue-grey to brown after a blink. The character bible gives no eye colour for him; the reference image shows blue-grey. Please add it to the bible and to his prompts.
12. FLUX.2 klein 4B now makes stills locally. Kaelen only stays on model when the prompt names his hair colour and texture, both braids, the pauldrons and the diagonal chest strap. See `claude_code/reports/still_benchmark.md` before writing more character prompts.

## Milestone 1 Target — Scene 1 (*The Ashfall Observatory*)
Must demonstrate end-to-end pipeline viability before scaling:
- Cinematic opening, falling ash, Observatory environment
- Kaelen Voss & Nyx-7 character consistency (from official references)
- Map close-up & mechanical raven landing
- Original Scene 1 dialogue, voice generation, and lip-sync
- Cinematic camera movement, SFX, background music, and FFmpeg assembly
