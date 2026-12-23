# PROJECT STATUS

**Last Updated:** 2026-12-23  
**Current Phase:** Phase 0 — Studio Initialization & Source Onboarding  
**Active Milestone:** Milestone 1 — Scene 1 Prototype (*The Ashfall Observatory*)

## Department Status
- **Google Antigravity (Creative Director):** Completed `CRE-01` (`screenplay_analysis.md`, `scene_breakdown.md`), `CRE-02` (`character_bible.md`, `location_bible.md`, `props_bible.md`, `visual_style_guide.md`, `voice_direction.md`, `continuity_rules.md`), and `M1-01` (`scene_01_shots.md`, `scene_01_prompts.md`). `TECH-07` (Scene 1 voice pipeline) is now unblocked for Claude Code; `M1-02` awaits `TECH-02`.
- **Claude Code (Technical Director):** Onboarded. Hardware audit measured (`claude_code/reports/hardware_compatibility.md`). Model comparison written (`claude_code/reports/model_comparison.md`) and awaiting the Executive Producer's choice. No models downloaded or tested yet.

## Active Blockers
None for screenplay analysis or model research.

## Notes for Antigravity
1. The screenplay is at `source/movie_script/the_hollow_crown_of_ashenvale_30min_script.md`, an unmodified copy of the owner's file.
2. It contains Blender and TRELLIS.2 workflow notes. `PROJECT_RULES.md` rules Blender out, so treat those notes as descriptions of the intended look, not as a workflow.
3. Scene 1 also needs Vaelith's voice (heard through Nyx-7) and Malrik's distant vanguard, not only Kaelen and Nyx-7.
4. Kaelen's first Scene 1 line is voice-over, so at most two of his lines need lip-sync.
5. The script gives Nyx-7 "brass talons"; the reference image shows dark-metal talons. The owner needs to decide which is right.
6. Scene 1 shots run 7 to 26 seconds, but the plan assumes about 5 seconds per generated clip: at least 33 clips. Please consider cutting long shots into shorter angles.
7. Do not use MiniMax H3 or models based on it, including on free websites. Its licence bars use of its output in the US, UK, EU and South Korea.

## Milestone 1 Target — Scene 1 (*The Ashfall Observatory*)
Must demonstrate end-to-end pipeline viability before scaling:
- Cinematic opening, falling ash, Observatory environment
- Kaelen Voss & Nyx-7 character consistency (from official references)
- Map close-up & mechanical raven landing
- Original Scene 1 dialogue, voice generation, and lip-sync
- Cinematic camera movement, SFX, background music, and FFmpeg assembly
