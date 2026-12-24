# Still Image Test: FLUX.2 klein 4B

**Author:** Claude Code
**Run:** 2026-12-24, on the project PC
**Result:** With two reference crops and a detailed prompt, it places a recognisable Kaelen in the
observatory in about 20 s per image. Tested on one shot (`S01-SH05`) and one character only.

| Test at 1280x704, 4 steps | Time per image | Result |
| :--- | :--- | :--- |
| One upper-body reference | 12-18 s | Good light and set, but black slicked hair, wrong braids and no chest strap |
| Face crop plus upper-body crop, details named in the prompt | 20-24 s | Hair, braids, strap and pauldrons match in 3 of 3 |

Judged by eye. In the second test:

- **Seed 2 is the strongest.** He looks down, as the shot asks.
- Seed 1 looks at the camera instead of down. Seed 3 has a stray dark shape at the right edge.
- The faint scratches on his forehead and cheeks are mostly lost, and lowered eyes hide the eye colour.
- His hand near the belt, from the shot list, is outside this framing.

## How to repeat it

Files, installed with `tools/setup/fetch_model.sh` (8.26 GB in total, repositories marked Apache 2.0):

| File | Repository | Folder in `ComfyUI/models` |
| :--- | :--- | :--- |
| `flux-2-klein-4b-fp8.safetensors` | `black-forest-labs/FLUX.2-klein-4b-fp8` | `diffusion_models` |
| `qwen_3_4b_fp4_flux2.safetensors` | `Comfy-Org/Flux-2-Klein-4B` | `text_encoders` |
| `flux2-vae.safetensors` | `Comfy-Org/Flux-2-Klein-4B` | `vae` |

This replaces the Q6 GGUF in `model_comparison.md`: it is the official model, and the compact encoder saves
4.2 GB of download. The full encoder was not compared.

References are FFmpeg crops of `01_kaelen_voss.jpg`, which also leave out the watermark:
face `crop=400:400:550:100,scale=1024:1024`, upper body `crop=1000:1150:260:60`. Run
`claude_code/scripts/generate_still.py` with both, face first, seeds 1 2 3. The prompt adapts Antigravity's `S01-SH05` prompt:

> Place the man from image 1 and image 2 in a new scene. Keep his face exactly as in image 1: same nose, jaw, heavy brows, blue-grey eyes and short trimmed medium-brown beard. Keep his hair exactly as in image 1: tousled, messy, warm medium-brown, swept back with loose strands, and one short thin braid hanging behind each ear to the collar. Keep his costume exactly as in image 2: navy-blue leather coat with upturned collar, layered brown leather shoulder pauldrons, brown laced tunic, and one wide brown leather strap crossing his chest diagonally. Cinematic close-up of his head and shoulders, 85mm f/1.8, shallow depth of field. He faces the camera with his head tilted slightly down and his eyes lowered, expression guarded and dry. Soft warm amber candlelight from below-left, gentle cold steel-blue rim light from above-right, falling gray ash. Softly blurred ruined circular stone observatory behind him. Photorealistic film still.
