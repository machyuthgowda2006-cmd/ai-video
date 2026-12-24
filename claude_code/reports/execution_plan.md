# Execution Plan

**Author:** Claude Code (technical chat) · **Written:** 2026-12-25

How the rest of the film gets made, by whom, and in what order. Live task status stays in `TASK_TRACKER.md`.

## Overview

A 30:00 photorealistic dark-fantasy film in 12 scenes, 3840x1606 at 24 fps, made with free tools on one laptop.
Scene 1 has an approved angle plan and approved stills. Its clips, voices, lip-sync and final export are not done.

## Who does what

| Who | Work |
| :--- | :--- |
| Executive Producer | Approves looks, sound, downloads, spending and publishing |
| Creative chat (Claude) | Angle plans, stills, clips, sound design, continuity, tracker files |
| Technical chat (Claude) | Assembly, surround, voices, lip-sync, upscaling, quality checks, integration |
| Local model `qwen3.5:4b` | First-pass text checks only. Claude reviews every answer |
| Scripts | Anything with one right answer: lengths, sums, loudness, exact line matching |

## Local models: what the test showed

Ollama 0.40.25 on the processor, so the graphics card stays free. Three small jobs with known answers, one run each.

| Model | Write a function | Spot changed lines | Sum and filter shots | Speed |
| :--- | :--- | :--- | :--- | :--- |
| `qwen2.5-coder:3b` | Wrong: crashes on the comma | Missed one of two | Right | 6-14 tokens/s |
| `qwen2.5:3b` | Right | Wrong | Wrong shots | 7 tokens/s |
| `qwen3.5:4b` | Right | Right | Wrong sum (28, not 27) | 5-7 tokens/s |

- No new model is needed. A larger one does not fit beside the film's own models in about 3 GB of free memory.
- `llama3.2:3b` and `qwen3:latest` (5.2 GB) are installed but were not tested.
- `claude-sonnet-4-6:latest` in Ollama is not Claude. It has the same ID as `qwen3.5:4b`.
- Script lines, continuity and code are never accepted from a local model without a check.
- Local models run only when no clip is being made, one at a time, and are unloaded after use.

## Hardware limits

RTX 5050 Laptop (8 GB), Ryzen 7 260, 23.3 GB of memory with about 3 GB free, 397 GB of free disk.
One graphics card job at a time, shared with the Blender project.

## Order of work for each scene

```
angle plan -> approval -> stills -> approval -> clips -> lip-sync -> upscale --+
     |                                            ^                           |
     +-> voices -> approval by ear ---------------+                           v
     +-> sound and music -> approval by ear ----------------> assemble -> surround -> checks -> approval
```

## Milestones

| # | Milestone | Done when |
| :--- | :--- | :--- |
| 1 | Scene 1 finished | Every row for Scene 1 in the tracker is `[x]` and the Executive Producer approves it |
| 2 | Scenes 2 to 12 | Same test, one scene at a time |
| 3 | Whole film | 30:00 passes `qc.py`, is watched in full, and is approved |

## Cost in time

A clip takes about 17 to 20 minutes. If every scene needs about 35 clips, the film needs about 420 clips, or
120 to 140 hours of graphics card time before retakes. This is the longest part of the project.

## Testing

Automatic: size, frame rate, length, frozen or black picture, loudness, true peak, where each sound plays.
By eye: face, hands, costume, continuity. By ear: voices, music, balance. Claude cannot hear, so the owner decides.

## Risks

| Risk | Answer |
| :--- | :--- |
| Graphics card time | Long runs overnight; approve stills before making clips |
| Faces drift in clips | Small head movements; a new still for each angle; check every clip |
| Voices sound artificial | Test on Scene 1 before making any others |
| Dolby Atmos cannot be made free | Open 7.1.4 format now; the WAV master can go into an Atmos encoder later |
| Memory runs out | One model at a time; close other apps |

## Deliverables

Per scene and for the film: 3840x1606 MP4 with subtitles, headphone, 5.1 and Eclipsa Audio versions, and a 7.1.4 WAV.
