"""Generate a still with FLUX.2 klein 4B from one or more reference images, on a local ComfyUI server.

Follows ComfyUI's official "Image Edit (FLUX.2 Klein 4B Distilled)" graph. Writes one PNG per seed and a
JSON record of the settings. Start ComfyUI first, then for example:
    C:/AI/venv/Scripts/python.exe generate_still.py --reference kaelen.png --prompt "..." --out C:/AI/stills --name S01-SH05 --seeds 1 2 3
"""
import argparse
import json
import shutil
import sys
import time
from pathlib import Path

from video_benchmark import call, wait_for_result

MODEL = "flux-2-klein-4b-fp8.safetensors"
ENCODER = "qwen_3_4b_fp4_flux2.safetensors"
VAE = "flux2-vae.safetensors"


def build_workflow(prompt, reference_names, seed, width, height, steps, prefix):
    graph = {
        "model": {"class_type": "UNETLoader", "inputs": {"unet_name": MODEL, "weight_dtype": "default"}},
        "clip": {"class_type": "CLIPLoader", "inputs": {"clip_name": ENCODER, "type": "flux2"}},
        "vae": {"class_type": "VAELoader", "inputs": {"vae_name": VAE}},
        "text": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["clip", 0], "text": prompt}},
        "zero": {"class_type": "ConditioningZeroOut", "inputs": {"conditioning": ["text", 0]}},
        "noise": {"class_type": "RandomNoise", "inputs": {"noise_seed": seed}},
        "sampler": {"class_type": "KSamplerSelect", "inputs": {"sampler_name": "euler"}},
        "sigmas": {"class_type": "Flux2Scheduler", "inputs": {"steps": steps, "width": width, "height": height}},
        "latent": {"class_type": "EmptyFlux2LatentImage", "inputs": {
            "width": width, "height": height, "batch_size": 1}},
    }
    positive, negative = ["text", 0], ["zero", 0]
    for i, name in enumerate(reference_names):
        graph[f"load{i}"] = {"class_type": "LoadImage", "inputs": {"image": name}}
        graph[f"scale{i}"] = {"class_type": "ImageScaleToTotalPixels", "inputs": {
            "image": [f"load{i}", 0], "upscale_method": "lanczos", "megapixels": 1.0, "resolution_steps": 1}}
        graph[f"encode{i}"] = {"class_type": "VAEEncode", "inputs": {"pixels": [f"scale{i}", 0], "vae": ["vae", 0]}}
        for side, source in (("pos", positive), ("neg", negative)):
            graph[f"{side}{i}"] = {"class_type": "ReferenceLatent", "inputs": {
                "conditioning": source, "latent": [f"encode{i}", 0]}}
        positive, negative = [f"pos{i}", 0], [f"neg{i}", 0]
    graph["guider"] = {"class_type": "CFGGuider", "inputs": {
        "model": ["model", 0], "positive": positive, "negative": negative, "cfg": 1.0}}
    graph["sample"] = {"class_type": "SamplerCustomAdvanced", "inputs": {
        "noise": ["noise", 0], "guider": ["guider", 0], "sampler": ["sampler", 0],
        "sigmas": ["sigmas", 0], "latent_image": ["latent", 0]}}
    graph["decode"] = {"class_type": "VAEDecode", "inputs": {"samples": ["sample", 0], "vae": ["vae", 0]}}
    graph["save"] = {"class_type": "SaveImage", "inputs": {"images": ["decode", 0], "filename_prefix": prefix}}
    return graph


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--reference", type=Path, nargs="+", required=True)
    p.add_argument("--prompt", required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--name", required=True)
    p.add_argument("--seeds", type=int, nargs="+", default=[20261224])
    p.add_argument("--width", type=int, default=1280)
    p.add_argument("--height", type=int, default=704)
    p.add_argument("--steps", type=int, default=4)
    p.add_argument("--timeout", type=int, default=900)
    p.add_argument("--comfy", type=Path, default=Path("C:/AI/ComfyUI"))
    a = p.parse_args()

    names = []
    for i, reference in enumerate(a.reference):
        names.append(f"{a.name}_ref{i}{reference.suffix}")
        shutil.copyfile(reference, a.comfy / "input" / names[-1])
    a.out.mkdir(parents=True, exist_ok=True)

    for seed in a.seeds:
        graph = build_workflow(a.prompt, names, seed, a.width, a.height, a.steps, f"stills/{a.name}_{seed}")
        started = time.monotonic()
        result = wait_for_result(call("/prompt", {"prompt": graph})["prompt_id"], a.timeout)
        seconds = round(time.monotonic() - started, 1)
        if result["status"]["status_str"] != "success":
            sys.exit(json.dumps([m for m in result["status"]["messages"] if m[0] == "execution_error"])[:3000])
        saved = result["outputs"]["save"]["images"][0]
        still = a.out / f"{a.name}_{seed}.png"
        shutil.copyfile(a.comfy / "output" / saved["subfolder"] / saved["filename"], still)
        record = {"model": MODEL, "encoder": ENCODER, "vae": VAE, "prompt": a.prompt, "seed": seed,
                  "references": [str(r) for r in a.reference], "width": a.width, "height": a.height,
                  "steps": a.steps, "seconds": seconds}
        still.with_suffix(".json").write_text(json.dumps(record, indent=2), encoding="utf-8")
        print(f"{still} {seconds} s", flush=True)


if __name__ == "__main__":
    main()
