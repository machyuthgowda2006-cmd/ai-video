# DIRECTOR'S REPORT

**2026-12-24.** Answers section 17 of the Executive Producer's new director's brief. Nothing was generated for it.

## Decisions needed first

| Question | Today's rule | New brief | Status |
| :--- | :--- | :--- | :--- |
| Look | `visual_style_guide.md`: photorealistic live action, "never cartoon, anime, or plastic CGI" | Premium Japanese theatrical anime | **Waiting for the Executive Producer** |
| Blender | `PROJECT_RULES.md`, `MASTER_PROMPT.md`: not used | "When working with Blender..." | Not used until the rule is changed. This film has no Blender files |

If the look becomes anime, the story, angle plan, timing, framing and prompt method stay. All 35 stills and the style
rules must be redone, and faces must be tested against the six photorealistic reference images.

## 1. Structure

`source/` script and six references. `production_bible/` characters, places, props, style, voices, continuity.
`preproduction/` breakdowns and shot lists. `video_generation/` prompts. `claude_code/`, `tools/` technical scripts.
`editing/`, `audio/`, `quality_control/`, `final_movie/`. Large files are in `C:\AI`, outside Git.

## 2. Status

| Part | State |
| :--- | :--- |
| Script, scene breakdown, bible | Done for all 12 scenes |
| Scene 1 | 35 angles approved. 35 stills made; storyboard approved 2026-12-24. No approved clip, voice, sound or music |
| Scenes 2 to 12 | Breakdown only. No angle plans, stills or clips |
| Finished film | 0:00 of 30:00 |

## 3 and 9. Scenes and execution plan

Every scene follows the same steps: angle plan, approval, stills, approval, clips, voices and sound, edit, review.

| Scene | Length | Story purpose | Directing approach |
| :--- | :--- | :--- | :--- |
| 1 Ashfall Observatory | 2:30 | The map ignites, the hunters are near | Stillness, macro detail, one slow push at a time |
| 2 Market of Whispering Lanterns | 2:30 | The chase begins | Tracking shots, wet reflections, amber against cyan |
| 3 Glass Sanctum | 2:30 | Gauntlet, Vault and deadline explained | Symmetry and mirrors, slow orbit, pale blue from above |
| 4 Petrified Causeway | 2:30 | First sight of Malrik's power, Nyx-7's leak | Extreme wides, ember light from below, a hidden red pulse |
| 5 Hollow Grove | 3:00 | Vaelith exposed as Architect | Low angles on Thornback, soft shafts, held reactions |
| 6 Sunken Vault | 3:00 | Midpoint: Nyx-7 is the leak | Slow dolly to the Reliquary, then a sudden break |
| 7 Mirror Hall ambush | 2:30 | Thornback holds Malrik off | Short cuts, fire through smoke, clear geography |
| 8 Fractured Truth | 2:30 | Vaelith's truth | Close-ups, long holds, near silence |
| 9 Causeway collapse | 3:00 | Thornback's sacrifice | Wide for scale, close for hands and face |
| 10 Spire duel | 2:30 | Final fight | Rim light from the eclipse, silhouettes |
| 11 Ash or Light | 2:00 | Kaelen's choice | Silence, slow push, white-gold flare |
| 12 Dawn | 1:30 | Release and cliffhanger | First warm wide shots, slow pull back |

## 4. Assets

Reference images: Kaelen, Vaelith, Thornback, Malrik, Nyx-7, Eclipse Reliquary. Made for Scene 1: master map, round-table
observatory, glass shard, close-up crops. Missing: Ash-Scouts have no reference image, and Vaelith without her mask
(Scene 8) has none. Scenes 2 to 12 have no set images.

## 5. Pipeline

FLUX.2 klein 4B stills (1280x544), padded to 1280x704, Wan 2.2 5B clips (24 fps), FFmpeg assembly, sound mix and export at
3840x1606, `qc.py` checks. Not chosen or tested: voices, lip-sync, music, sound effects, upscaler.

## 6. Technical limits

- 8 GB graphics card: one job at a time, clips up to 5 seconds, about 20 minutes per 5-second clip.
- Scene 1 needs about 10 hours of clips. The film cut at the same pace needs about 420 clips and 125 hours, before retakes.
  The earlier count in `PROJECT_STATUS.md` was about 360 clips.
- The card is shared with a separate Blender render.
- Long head turns and strong expressions made faces drift in tests.

## 7. Cinematic weaknesses

1. No clip has passed review yet. Motion is the biggest unknown.
2. Kaelen shares nearly the same framing in SH05-B, SH05-C, SH07-E and SH10-B. This can feel repetitive.
3. Kaelen and Nyx-7 share only one frame (SH09-B), so their relationship is barely seen.
4. SH01-B shows a whole dome and SH04-D does not grip the wax. Both are being redone.
5. Candles on the table differ between the wide shots and the close-ups.
6. Action scenes (2, 7, 9, 10) are the hardest for this pipeline.

## 8. Recommended improvements

1. Prove motion on three clips (a face, Nyx-7, a landscape) before animating the rest.
2. Reframe SH10-B tighter, and add an over-the-shoulder two-shot in SH06. Both need approval, as the plan is approved.
3. Vary lens and height by emotion: low for threat, level for trust, high for isolation.
4. Build action from short, simple shots, cut on impact, with ash and smoke hiding hard motion.
5. Use sound to join shots: raven gears before Nyx-7 is seen, and silence before "We leave now."
6. Score each finished sequence out of 10 in the ten categories of the brief, then fix the weakest points.
