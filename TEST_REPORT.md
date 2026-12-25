# TEST REPORT

Only tests that were really run. "By eye" means still frames were inspected.

| Date | What | Test | Result |
| :--- | :--- | :--- | :--- |
| 2026-12-24 | First `S01-SH05` clip | `qc.py`, by eye | Technical pass, **rejected** by eye |
| 2026-12-24 | `S01-SH05-B_t1.mp4` | `qc.py` (size, rate, 121 frames, not black or frozen) | Pass |
| 2026-12-24 | `S01-SH05-B_t1.mp4` | By eye: face, hair, mouth, edges | Pass, ready for lip-sync. Lips barely move |
| 2026-12-24 | 12 sound and music files | Length against the timeline | Pass, all exact |
| 2026-12-24 | Scene 1 mix without voices | Loudness and true peak | -14.1 LUFS, -1.5 dBTP |
| 2026-12-24 | Scene 1 mix without voices | Listening | **Not done.** Claude cannot hear it |
| 2026-12-24 | Continuity list | 33 quotes against the script | Pass |
| 2026-12-24 | `S01-SH06-A_t1.mp4` | `qc.py` (size, rate, 105 frames, not black or frozen) | Pass |
| 2026-12-24 | `S01-SH06-A_t1.mp4` | By eye | **Rejected.** Body, ribs, legs and wings hold; the head fails (`B-11`) |
| 2026-12-24 | Timeline with 35 angles | 13 assembler tests | Pass |
| 2026-12-25 | Surround tool, commit `0fc1482` | 11 tests on a separate copy | Pass. An earlier run in the shared folder had one error while the files were being edited |
| 2026-12-25 | Scene 1 surround files | Layout, length, loudness, share of sound per speaker group | Levels and files pass. Horn 93 % in front and wings overhead longer after `2fe8071`; not listened to |
| 2026-12-25 | `check_movement.py` | 4 tests: frozen, zoomed, sliding and really moving pictures | Pass |
| 2026-12-25 | Whole Scene 1 preview and both clips | Inspection, see `quality_control/reports/inspection_2026-12-25.md` | **Fail**: 35 of 35 angles are frozen stills |
| 2026-12-25 | SH06-A take 2 | `check_movement.py`, 20 enlarged frames of the head | **Fail**: moves well, but the head becomes a living bird's |
| 2026-12-25 | SH08-A take 1, walking | `check_movement.py` (20 %), 28 frames by eye | Walking **passes**; the last 2 s fail. Retake advised |
| 2026-12-25 | SH01-A take 1 | `check_movement.py` (39 %), 12 frames by eye, dark-area check | **Fail**: a figure enters at 3.7 s and the moon does not move |
