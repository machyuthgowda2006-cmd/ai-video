# Technical Architecture

**Task:** `TECH-02`
**Author:** Claude Code
**Written:** 2026-12-23

Status words: **Tested** means it ran on this PC and passed its checks. **Planned** means it has not run yet.

## Pipeline

```
Antigravity: shot list + prompts + approved references
        |
        v
1. Keyframe image -> 2. Image to video -> 3. Lip-sync (2 shots) -> 4. Upscale
        |                                                              |
        |   5. Voices   6. Music   7. Sound effects                    |
        |        \          |          /                               |
        v         v         v         v                                v
   video_generation/generated -> creative approval -> video_generation/approved
                                                                       |
                         editing/timelines/scene_NN.json               |
                                    |                                  |
                                    v                                  v
                            8. Assemble (FFmpeg) -> 9. Technical QC -> review
```

| Stage | Tool | Status |
| :--- | :--- | :--- |
| 1. Keyframes | FLUX.2 klein 4B in ComfyUI | Tested on one shot |
| 2. Image to video | Wan 2.2 TI2V-5B in ComfyUI, `claude_code/scripts/video_benchmark.py` | Tested, about 20 minutes per clip |
| 3. Lip-sync | MuseTalk 1.5 | Planned |
| 4. Upscale | SeedVR2 3B | Planned |
| 5. Voices | VoxCPM2; FFmpeg filter for Nyx-7's speaker | Planned |
| 6. Music | ACE-Step 1.5 | Planned |
| 7. Sound effects | FFmpeg synthesis, then Stable Audio 3 if its licence allows | Planned |
| 8. Assemble | `claude_code/scripts/ffmpeg_pipeline/assemble.py` | Tested |
| 9. Technical QC | `tools/verification/qc.py` | Tested |

Model choices and licences are in `model_comparison.md`.

## Decisions

1. **One timeline file per scene drives assembly.** `editing/timelines/scene_NN.json` holds shot lengths,
   cue times, mix levels and subtitle text. Changing the edit means changing that file, not the code.
2. **Files are named by ID, one clip per angle.** `S01-SH05-B.mp4`, `S01-DLG-02.wav`. The assembler finds them by name, so
   approving a shot means placing it in `video_generation/approved/`.
3. **Shots are encoded once.** Each is conformed at delivery quality, then joined without re-encoding.
4. **Problems stop the build.** A missing file, short clip or speech longer than its slot is an error.
   `--allow-missing` is the explicit exception and lists what is missing. With `--stills DIR`, a missing
   clip shows its still, `DIR/<shot id>.png`. A shot with a `title` is a title card made by the assembler.
5. **Ducking follows the cue times**, not the signal, so the result is repeatable: music and effects drop
   6 dB while a line plays, with 0.25 s ramps.
6. **One GPU job at a time.** 8 GB of VRAM does not hold two of these models.
7. **Models and environments live in `C:\AI`**, outside OneDrive and Git.
8. **The pipeline and QC use only Python's standard library and FFmpeg.** Nothing extra to install.

## Delivery format

3840x1606, 24 fps, H.264, BT.709, AAC 48 kHz stereo, embedded English subtitles plus an `.srt`.
Audio target from Antigravity's cue sheet: -14 LUFS, at most -1.0 dBTP.

## Usage

```powershell
python claude_code/scripts/ffmpeg_pipeline/assemble.py editing/timelines/scene_01.json --out editing/exports/scene_01.mp4
```

```powershell
python tools/verification/qc.py editing/exports/scene_01.mp4 --seconds 150 --lufs -14
```

Add `--allow-missing --quality draft` to the first command for an animatic with labelled slates. For a storyboard
animatic, also add `--stills C:/AI/stills/clip_input`. Its quality check then reports the stills as a frozen picture,
which is expected.

Tests:

```powershell
python -m unittest discover -s claude_code/scripts/ffmpeg_pipeline
```

```powershell
python -m unittest discover -s tools/verification
```

## Known limits

- QC measures the file. It cannot tell whether Kaelen looks like Kaelen; that stays a human review.
- Shots are joined with straight cuts. Dissolves are not built, because Scene 1 does not list any.
- A shot made of several generated clips needs one timeline entry per clip.
