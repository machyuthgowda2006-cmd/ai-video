# PROJECT STATE

**Read this first in a new session, then `TASK_TRACKER.md`. Then check both against the real files and `git log`.**
Last updated: 2026-12-24

## Where we are
Scene 1 of 12. The angle plan and all 35 stills are approved. Clips are being tested. Sound and music have a first
version. There are no voices, lip-sync or finished minutes yet.

## What is where
| What | Where |
| :--- | :--- |
| Instructions and rules | `MASTER_PROMPT.md`, `PROJECT_RULES.md` |
| Script and reference images | `source/` (never change these) |
| Shot plans and prompts | `preproduction/shot_lists/`, `video_generation/prompts/` |
| Character, place and continuity rules | `production_bible/` |
| Stills, clips and models | `C:\AI\stills\board`, `C:\AI\clips`, `C:\AI\ComfyUI` (outside Git) |
| Sound and music | Made by `python audio/scene_01_synth.py`; the WAV files stay out of Git |
| Surround sound | `claude_code/scripts/ffmpeg_pipeline/surround.py`; files in `C:\AI\animatics` |
| Review verdicts and lessons | `quality_control/visual/scene_01_review.md` |

## Rules that are easy to forget
- One graphics card job at a time. Ask the Blender chat before using the card, and tell it when finished.
- The technical chat owns `claude_code/`, `tools/` and `editing/timelines/`.
- Photorealistic, not anime. No Blender in this film.
- Ask first: downloads, spending, uploads, deleting source material, pushing to GitHub.
- The PC must stay awake and plugged in during long runs.
