# TASK TRACKER

The live list of everything left to finish the film. `TASK_BOARD.md` keeps the history of the setup tasks.
**A task is `[x]` only after its test passed.** Anything creative also needs the Executive Producer's approval.

`[ ]` Not started · `[~]` In progress · `[!]` Blocked · `[?]` Needs the Executive Producer's decision · `[x]` Completed and verified

**Who:** EP = Executive Producer, CD = creative chat, TD = technical chat.

## Scene 1

| ID | Task | Priority | Depends on | Who | Status | Details | Test | Result |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `F1-01` | Angle plan | P1 | - | CD | `[x]` | 35 angles and a title card, `scene_01_angles.md` | Adds up to 150 s; EP approval | Approved 2026-12-24 |
| `F1-02` | Storyboard stills | P1 | `F1-01` | CD | `[x]` | 35 stills, `scene_01_review.md` | Checked by eye; EP approval | Approved 2026-12-24 |
| `F1-03` | Test clips | P1 | `F1-02` | CD | `[!]` | SH05-B and SH06-A. SH01-A waits for the graphics card | `qc.py`, then face, hands and edges by eye | See `TEST_REPORT.md` |
| `F1-04` | Other 32 clips | P1 | `F1-03` | CD | `[!]` | About 9 hours on the graphics card, before retakes | Same as `F1-03` | Waits for the Blender fixes to finish |
| `F1-05` | Sound effects and music | P1 | - | CD | `[?]` | 12 cues from `audio/scene_01_synth.py` | Loudness, length, effects against music; EP listens | Measured; not yet approved by ear |
| `F1-06` | Voices | P1 | Card time | TD, CD | `[~]` | VoxCPM2, approved by the EP and downloading (reported by the technical chat) | Lines match the script word for word; EP listens | Not tested yet |
| `F1-07` | Lip-sync | P1 | `F1-03`, `F1-06` | CD, TD | `[!]` | MuseTalk 1.5, not installed. SH05-B, SH05-C, SH10-B | Mouth matches the voice; face stays the same | - |
| `F1-08` | Timeline with 35 angles | P1 | - | TD | `[x]` | Commit `fbaf10c`. Stills stand in for missing clips; one approved clip per angle | Assembler tests | 13 of 13 pass, run again by CD 2026-12-24 |
| `F1-09` | One orange frame in SH09-A | P2 | SH09-A clip | CD | `[!]` | Exactly one frame, added in FFmpeg | Frame-by-frame check | - |
| `F1-10` | Upscale to 3840x1606 | P2 | `F1-04` | TD | `[!]` | SeedVR2 or a plain resize | `qc.py`; faces compared | - |
| `F1-11` | Join, review and score Scene 1 | P1 | all above | CD | `[!]` | Ten categories out of 10 | `qc.py` at 150 s; EP approval | - |
| `F1-12` | Partial eclipse in SH01-A and SH01-B | P1 | - | EP | `[x]` | Version 8 of both stills: about a third covered | Compared with the script; EP approval | Approved 2026-12-25 |
| `F1-13` | Kaelen's back in SH09-B | P1 | Card time | CD | `[ ]` | Strap, satchel and braid missing; brass on both arms. Use the mirrored reference | By eye; EP approval | - |
| `F1-14` | Surround mix with height (Dolby Atmos layout) | P2 | `F1-05` | TD | `[?]` | `surround.py`, commits `0fc1482` and `2fe8071`: 7.1.4, Eclipsa, 5.1 and headphone versions. Wings and horn moved as CD asked | Tests; loudness; where each sound comes from; EP listens | Files and levels checked by CD; not approved by ear. No voices yet |
| `F1-15` | Fix the faults in the inspection report | P1 | Card time | CD | `[~]` | `quality_control/reports/inspection_2026-12-25.md`. 12 movement prompts rewritten, two old pictures replaced | Inspect every new clip again | Critical: 35 of 35 angles do not move yet |

## Scenes 2 to 12

Every scene repeats the Scene 1 steps: angle plan, stills, clips, voices, lip-sync, sound, join, approval.

| ID | Task | Priority | Depends on | Who | Status | Details | Test | Result |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `F2-01` | Scene 2 angle plan | P2 | - | CD | `[x]` | `scene_02_angles.md`, 42 angles | Adds up to 150 s; every script beat present; EP approval | Approved 2026-12-25 |
| `F2-02` | Look of the Ash-Scouts | P2 | Card time | CD | `[ ]` | Dark shapes with hidden faces: agreed. First still is SH04-A | EP approves the first still | - |
| `F2-04` | Scene 2 prompts | P2 | `F2-01` | CD | `[~]` | `scene_02_prompts.md` | Same angles as the plan; references exist in time; then real stills | Written and cross-checked; no still made yet |
| `F2-03` | Rest of Scene 2 | P2 | `F1-11`, `F2-01`, `F2-02` | CD | `[ ]` | Second scene, no dialogue | As Scene 1 | - |
| `F3-01` to `F12-01` | Scenes 3 to 12, one task each | P3 | Scene before it | CD | `[ ]` | Four open script points in `continuity_rules.md`, section 3 | As Scene 1 | - |

## Whole film

| ID | Task | Priority | Depends on | Who | Status | Details | Test | Result |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `FF-01` | Song | P3 | Download approval | EP, CD | `[?]` | The script has no song. ACE-Step 1.5 is free (MIT), about 10 GB | EP listens; no words over dialogue | - |
| `FF-02` | Join the 12 scenes | P1 | all scenes | CD, TD | `[ ]` | 30:00, 3840x1606, 24 fps, -14 LUFS | `qc.py` at 1800 s; watched in full | - |
| `FF-04` | Official Dolby Atmos file | P3 | `FF-02` | EP | `[?]` | Needs Dolby's licensed encoder, a paid editor (DaVinci Resolve Studio) or a paid service. No free route found | Plays as Atmos on an Atmos device | Decide when the film is finished |
| `FF-03` | Push to GitHub | P3 | EP approval | EP | `[?]` | The repository is public | EP says yes | Nothing pushed |
