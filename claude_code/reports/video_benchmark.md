# Video Benchmark: Wan 2.2 TI2V-5B

**Task:** `TECH-04`
**Author:** Claude Code
**Run:** 2026-12-24, on the project PC (RTX 5050 Laptop 8 GB, 23.3 GB RAM)
**Result:** It runs, and costume detail is strong. **Kaelen's face holds when his
head stays nearly still, but not through a large turn.** His eye colour shifted after a blink.

## Measurements

| | Small test | Full test |
| :--- | :--- | :--- |
| Size and length | 640x352, 25 frames | 1280x704, 121 frames (5.04 s) |
| Steps | 8 | 20 |
| Power | Battery | Charger |
| Total time, including model loading | 98 s | **20 min 28 s** |
| Peak VRAM (whole GPU) | 6.4 GB | 6.6 GB of 8 GB |
| Lowest free RAM | 0.49 GB | **0.0 GB** |
| Peak committed memory | 39.4 GB | **45.4 GB** (limit was 47.3 GB at the audit) |
| Peak GPU temperature | 61 C | 70 C |

Each full-size step took about 51 s. The full clip passed `tools/verification/qc.py` for size, frame
rate, frame count, duration, black picture and frozen picture.

## What the picture shows

Judged by eye from six frames, one per second.

| Point | Verdict |
| :--- | :--- |
| Coat, harness, buckles, gauntlet | **Pass.** Consistent throughout |
| Sharpness and skin | **Pass.** Clearly better than the small test |
| Face, facing forward | **Pass.** |
| Face, turned | **Fail.** From about 2 s the nose and profile change and he looks like a different man |
| Hair | **Fail.** The side braids fade into loose hair |
| Following the prompt | **Partial.** Asked for a slight turn to his left; he turned far to his right. The blink worked |

The reference shows Kaelen only from the front, so the model has to invent his profile.

## Second run: head nearly still

Same still, seed and settings; only the movement in the prompt changed. It took 20 min 27 s, with at least
1.0 GB of RAM free and 41.0 GB committed at peak. It passed the same QC checks. Judged from 13 frames, plus
a close view of the eyes.

| Point | Verdict |
| :--- | :--- |
| Face shape, beard, side braids | **Pass.** Recognisably Kaelen for all 5 seconds |
| Costume and gauntlet | **Pass.** |
| Eye colour | **Fail.** Blue-grey at the start, brown after the blink |
| Blink | **Weak.** Uneven, and the lids stay heavy for about 2 s |
| Small faults | Skin gets redder, a forehead mark appears, and a wisp of hair smears near the end |

So small movement fixes the changing face. For close-ups, state the eye colour in the prompt and avoid blinks
until a test shows the colour holds.

> Cinematic medium shot of a weathered cartographer in a dark blue leather coat and brown leather harness.
> He faces the camera the whole time, his head almost still, holding eye contact. He breathes slowly, blinks
> once, and his eyes narrow slightly. A light breeze moves loose strands of his hair. The amber crystal in his
> brass gauntlet glows and pulses softly. Locked-off camera, realistic skin and leather texture, subtle natural
> movement.

## What this means

- **Time:** Scene 1 needs at least 33 clips, about 11 hours of generating before retakes. The full film at
  360 clips would be about 123 hours before retakes.
- **Memory is the tighter limit.** RAM ran out and Windows used the disk. Close other apps, and expect a
  larger model such as Wan 2.2 A14B to risk failing without more RAM.
- **Avoid large head turns.** Start each shot from a still that already has the right angle, and keep
  the face movement small.

## Settings

ComfyUI v0.49.0, ComfyUI-GGUF `6ea2651`, PyTorch 2.14.1 for CUDA 13.0. `Wan2.2-TI2V-5B-Q5_K_M.gguf`,
`umt5-xxl-encoder-Q5_K_M.gguf`, `Wan2.2_VAE.safetensors`. Sampler `uni_pc`, scheduler `simple`, CFG 5,
shift 8, seed 20261223, tiled decoding. The start image was a crop of `01_kaelen_voss.jpg` without its watermark.

> Cinematic medium shot of a weathered cartographer in a dark blue leather coat and brown leather harness.
> He breathes slowly, blinks, then turns his head slightly to his left, eyes narrowing. A light breeze moves
> loose strands of his hair. The amber crystal in his brass gauntlet glows and pulses softly. Locked-off
> camera, realistic skin and leather texture, natural movement.

Clips and full records are in `C:\AI\benchmarks` on the project PC.

## Third run: S01-SH05 in the observatory

Started from the FLUX still `S01-SH05_v2_2.png`, 1280x704, 121 frames, 20 steps, seed 20261223. It passed the QC checks.
Judged from 13 frames. **Not good enough to approve:** a white streak appears on his forehead at about 2.5 s and stays.

| Point | Verdict |
| :--- | :--- |
| Likeness, beard, visible braid | **Pass.** Recognisably Kaelen throughout |
| Costume, candle, set | **Pass.** Stable |
| Forehead | **Fail.** A strand of hair turns into a bright white streak from about 2.5 s |
| Falling ash | **Fail.** Clear in the still, almost gone after the first second |
| Movement | **Partial.** Mouth stays closed, but his head sinks steadily instead of staying still |
| Detail | **Partial.** Skin and hair get softer towards the end |
| Eye colour | Not judged; his eyes stay lowered |

**Time:** 39 min, against 20 min for the earlier runs. Blender was opened partway through and held 2.3 GB of video
memory. The GPU peaked at 7.9 GB, free RAM fell to 0.2 GB and committed memory reached 54.1 GB. Keep other 3D programs
closed while generating.

**For the next take:** choose a still with no loose hair across the forehead, try another seed, and add the ash
afterwards in FFmpeg instead of relying on the model. None of these is tested yet.

> Cinematic close-up of a rugged man with blue-grey eyes in a navy-blue leather coat with brown leather shoulder armour, inside a ruined stone observatory at night. His head stays almost still, tilted slightly down, eyes lowered toward the table the whole time. He breathes slowly, his chest and shoulders rising gently, and his brow tightens a little. His mouth stays closed. Candlelight flickers softly on his face, fine gray ash drifts down through cold blue light, a few loose strands of hair stir. Locked-off camera, shallow depth of field, realistic skin and leather texture, subtle natural movement.
