# Model Comparison

**Task:** `TECH-01` (part 2 of 2)
**Author:** Claude Code
**Researched:** 2026-12-23
**Status:** Recommendation, awaiting the Executive Producer's model choice

**Nothing here has been run on our PC.** Licences and file sizes were read from each project's
Hugging Face or GitHub page. Speed and memory claims come from the sources named and are leads to
test, not facts about our machine.

## Recommended set

All of it runs locally, so the screenplay and artwork are not uploaded anywhere.

| Job | First choice | Licence | Download | Why |
| :--- | :--- | :--- | :--- | :--- |
| Workflow engine | ComfyUI + ComfyUI-GGUF | GPL-3.0 / Apache 2.0 | - | Runs most of the models below; can offload to RAM |
| Keyframe images | FLUX.2 klein 4B (Q6 GGUF) | Apache 2.0 | 11.6 GB | Edits from reference images; small enough to offload |
| Image to video | Wan 2.2 TI2V-5B (Q5_K_M GGUF) | Apache 2.0 | 9.4 GB | ComfyUI's documentation says it should fit 8 GB; 24 fps output |
| Voices | VoxCPM2 | Apache 2.0 | 5.0 GB | Designs a new voice from a text description, then reuses it; 48 kHz |
| Lip-sync | MuseTalk 1.5 | MIT | 3.4 GB + helper models | Its authors tested it on a 4 GB laptop GPU under Windows |
| Music | ACE-Step 1.5 | MIT | 10.0 GB | Paper claims under 4 GB VRAM |
| Sound effects | Stable Audio 3 Small SFX | Stability Community | 3.5 GB | Small; needs an account and accepted terms (see below) |
| Upscaling | SeedVR2 3B (fp8) | Apache 2.0 | 3.9 GB | Video-aware upscaler with offloading |
| Editing | FFmpeg + `ffmpeg-skill` | GPL / MIT | Installed | Cut, join and loudness already tested at 3840x1606 |

Total is about 47 GB plus ComfyUI, PyTorch and helper files. 450 GB is free.

## Video models

| Model | Licence | Smallest practical files | Fit for our PC | Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **Wan 2.2 TI2V-5B** | Apache 2.0 | 3.8 GB model + 4.2 GB text encoder + 1.4 GB VAE | Best fit | **Test first** |
| **Wan 2.2 I2V-A14B** | Apache 2.0 | Two models of 6.5 GB (Q3) or 8.8 GB (Q4), used in turn | Heavy offloading | **Test second**, for quality |
| LTX-2.5 (22B) | Free under $10M yearly revenue | 8.5-9.5 GB model + 15-26 GB text encoder in the files checked | RAM is the problem | Later, if RAM is upgraded |
| MiniMax H3 (33B) | Excludes US, UK, EU, South Korea | 6.7 GB model + 13.1 GB text encoder + VAE | Community calls 8 GB experimental | **Rejected: licence** |
| FramePack | Not stated on the model page | 25.7 GB | Authors say 6 GB VRAM | Backup for long takes, once its licence is checked |

**MiniMax H3** is the most capable option on paper: up to 15 seconds per clip and up to 9 reference
images. Its licence says the model "or any of their Outputs" may not be used or displayed outside its
Applicable Territory, which excludes the European Union, the United Kingdom, South Korea and the
United States. A film made with it could not be shown in those places without separate permission.
The Pika H3 Flex and "Singularity" variants are based on H3, so treat them the same way.

**Wan 5B versus 14B:** one published test on an 8 GB RTX 4060 reported 111 seconds per clip with a
fast 14B variant, after the 5B model failed three times. That is why both are on the test list.

## Image models

| Model | Licence | Notes |
| :--- | :--- | :--- |
| **FLUX.2 klein 4B** | Apache 2.0 | First choice. Takes multiple references. VRAM figures range from 8 to 13 GB, so use GGUF and offload |
| Qwen-Image-Edit-2511 | Apache 2.0 | Backup. 57.7 GB at full size, so it needs a quantized version |
| Z-Image-Turbo | Apache 2.0 | Text to image; useful for places without characters |
| FLUX.2 klein 9B | Non-commercial | Rejected: licence |
| FLUX.3 klein | Own licence, gated | Not reviewed |

## Voice models

| Model | Licence | Notes |
| :--- | :--- | :--- |
| **VoxCPM2** | Apache 2.0 | First choice. One model does voice design and controlled reuse |
| Qwen3-TTS 1.7B | Apache 2.0 | Backup. Same idea using two models of 4.5 GB each |
| Kokoro 82M | Apache 2.0 | Tiny and fast; useful for timing drafts |
| Chatterbox | MIT | Its authors retired it in August 2026; no updates or support |
| IndexTTS-2 | No licence tag on the model page | One guide says non-commercial; not used unless cleared |

Voices should be **designed from descriptions**, not cloned from a real person, so no consent is needed.

## Lip-sync models

| Model | Licence | Notes |
| :--- | :--- | :--- |
| **MuseTalk 1.5** | MIT | First choice. Authors report 8 seconds of video in about 5 minutes on a 4 GB RTX 3050 Ti laptop |
| LatentSync 1.5 | Code Apache 2.0, weights OpenRAIL++ | Backup. Authors state an 8 GB minimum |
| LatentSync 1.6 | Same | Rejected: authors state an 18 GB minimum |
| InfiniteTalk | Apache 2.0 | Needs a large Wan model alongside it; too heavy |

MuseTalk regenerates the face at 256x256 pixels. S01-SH05 is an 85mm close-up, so softness there is a
real risk. Framing slightly wider, or turning Kaelen partly away, would hide it.

## Sound and music

| Model | Licence | Notes |
| :--- | :--- | :--- |
| **ACE-Step 1.5** | MIT | First choice for music |
| **Stable Audio 3 Small SFX** | Stability Community | Licence text could not be opened; read it before use |
| MMAudio | Weights are non-commercial | Rejected: licence |
| HunyuanVideo-Foley | Tencent community licence | Not reviewed; territorial limits should be checked |

Several Scene 1 sounds need no AI. FFmpeg can synthesise the 38 Hz rumble, drones and the radio effect
on Vaelith's voice.

## What this means for Scene 1

1. **Shots are longer than clips.** Shots run 7 to 26 seconds. This plan assumes about 5 seconds per
   Wan clip. At that length the ten generated shots need **at least 33 clips** before retakes. Each long
   shot must either be cut into shorter angles or chained from clip to clip, which can drift.
   Cutting is safer, but that is Antigravity's decision.
2. **Resolution works out neatly.** 1280x536 upscaled three times is 3840x1608, one pixel trimmed from
   the top and bottom away from delivery size. Generate at 1280x544 or 1280x704 and crop.
3. **The one-frame orange eye flash (S01-SH09)** should be a precise edit, not generated.
4. **The title card and drifting ash** can be made without a video model.
5. **Close other apps first.** Offloaded models sit in RAM, and only 2.7 GB was free at the audit.

## Proposed first test (`TECH-04`)

**Needs the owner's approval: a download of about 9.4 GB**, plus ComfyUI and PyTorch.

| File | Source | Size |
| :--- | :--- | :--- |
| `Wan2.2-TI2V-5B-Q5_K_M.gguf` | `QuantStack/Wan2.2-TI2V-5B-GGUF` | 3.81 GB |
| `Wan2.2_VAE.safetensors` | same | 1.41 GB |
| `umt5-xxl-encoder-Q5_K_M.gguf` | `city96/umt5-xxl-encoder-gguf` | 4.15 GB |

1. Animate one still for about 5 seconds.
2. Record time, peak VRAM and peak RAM, and save the settings and seed.
3. Pass: it finishes without running out of memory and Kaelen's face, coat and gauntlet stay stable.
4. If it fails on quality, test Wan 2.2 A14B at Q3 or Q4 (13 to 17.5 GB more).

If neither passes, the options are more RAM or free cloud GPU time. Cloud use would upload artwork, so
it needs separate approval.

## Open questions

- Real speed and quality of every model on this PC
- Whether FLUX.2 klein 4B holds Kaelen's face across shots
- FramePack, FLUX.3 klein, HunyuanVideo-Foley and Stable Audio 3 licence terms
- Licences of helper models that MuseTalk downloads

## Sources

- Wan 2.2: [repository](https://github.com/Wan-Video/Wan2.2), [ComfyUI guide](https://docs.comfy.org/tutorials/video/wan/wan2_2), [5B GGUF](https://huggingface.co/QuantStack/Wan2.2-TI2V-5B-GGUF), [A14B GGUF](https://huggingface.co/QuantStack/Wan2.2-I2V-A14B-GGUF), [text encoder](https://huggingface.co/city96/umt5-xxl-encoder-gguf), [RTX 4060 test](https://lilting.ch/en/articles/wan22-comfyui-rtx4060-i2v)
- LTX-2.5: [model](https://huggingface.co/Lightricks/LTX-2.5), [licence](https://ltx.io/model/license), [GGUF](https://huggingface.co/unsloth/LTX-2.5-GGUF)
- MiniMax H3: [model](https://huggingface.co/MiniMaxAI/MiniMax-H3), [licence](https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE), [GGUF](https://huggingface.co/unsloth/MiniMax-H3-GGUF), [8 GB reports](https://hellogen.ai/blog/minimax-h3-local-deployment/)
- FramePack: [repository](https://github.com/lllyasviel/FramePack)
- Images: [FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), [GGUF](https://huggingface.co/unsloth/FLUX.2-klein-4B-GGUF), [Qwen-Image-Edit-2511](https://huggingface.co/Qwen/Qwen-Image-Edit-2511), [Z-Image-Turbo](https://huggingface.co/Tongyi-MAI/Z-Image-Turbo)
- Voice: [VoxCPM](https://github.com/OpenBMB/VoxCPM), [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS), [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M), [Chatterbox](https://github.com/resemble-ai/chatterbox), [IndexTTS-2](https://huggingface.co/IndexTeam/IndexTTS-2), [TTS roundup](https://pinggy.io/blog/best_open_source_self_hosted_text_to_speech_models/)
- Lip-sync: [MuseTalk](https://github.com/TMElyralab/MuseTalk), [LatentSync](https://github.com/bytedance/LatentSync), [InfiniteTalk](https://huggingface.co/MeiGen-AI/InfiniteTalk)
- Sound: [ACE-Step 1.5](https://huggingface.co/ACE-Step/Ace-Step1.5), [ACE-Step paper](https://arxiv.org/abs/2602.00744), [Stable Audio 3 SFX](https://huggingface.co/stabilityai/stable-audio-3-small-sfx), [MMAudio](https://huggingface.co/hkchengrex/MMAudio), [HunyuanVideo-Foley](https://huggingface.co/tencent/HunyuanVideo-Foley)
- Upscaling: [SeedVR2 for ComfyUI](https://github.com/numz/ComfyUI-SeedVR2_VideoUpscaler)
