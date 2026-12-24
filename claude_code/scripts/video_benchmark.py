"""Benchmark Wan 2.2 TI2V-5B image-to-video on a local ComfyUI server.

Submits one clip through the ComfyUI API, samples VRAM and RAM every second, and writes the
video plus a JSON record of every setting and measurement. Standard library only.

Start ComfyUI first, then for example:
    C:/AI/venv/Scripts/python.exe video_benchmark.py --image still.png --prompt "..." --out C:/AI/benchmarks --name smoke
"""
import argparse
import ctypes
import json
import shutil
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

SERVER = "http://127.0.0.1:8188"
NEGATIVE = ("cartoon, anime, 3d render, plastic skin, extra limbs, extra fingers, deformed face, "
            "modern clothing, text, watermark, static image, blurry, low quality")


def build_workflow(a, image_name):
    """The official ComfyUI Wan 2.2 5B graph, with GGUF loaders and tiled decoding."""
    return {
        "unet": {"class_type": "UnetLoaderGGUF", "inputs": {"unet_name": a.unet}},
        "clip": {"class_type": "CLIPLoaderGGUF", "inputs": {"clip_name": a.clip, "type": "wan"}},
        "vae": {"class_type": "VAELoader", "inputs": {"vae_name": a.vae}},
        "image": {"class_type": "LoadImage", "inputs": {"image": image_name}},
        "pos": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["clip", 0], "text": a.prompt}},
        "neg": {"class_type": "CLIPTextEncode", "inputs": {"clip": ["clip", 0], "text": NEGATIVE}},
        "shift": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["unet", 0], "shift": 8.0}},
        "latent": {"class_type": "Wan22ImageToVideoLatent", "inputs": {
            "vae": ["vae", 0], "start_image": ["image", 0],
            "width": a.width, "height": a.height, "length": a.frames, "batch_size": 1}},
        "sample": {"class_type": "KSampler", "inputs": {
            "model": ["shift", 0], "positive": ["pos", 0], "negative": ["neg", 0],
            "latent_image": ["latent", 0], "seed": a.seed, "steps": a.steps, "cfg": a.cfg,
            "sampler_name": "uni_pc", "scheduler": "simple", "denoise": 1.0}},
        "decode": {"class_type": "VAEDecodeTiled", "inputs": {
            "samples": ["sample", 0], "vae": ["vae", 0],
            "tile_size": 512, "overlap": 64, "temporal_size": 64, "temporal_overlap": 8}},
        "video": {"class_type": "CreateVideo", "inputs": {"images": ["decode", 0], "fps": 24.0}},
        "save": {"class_type": "SaveVideo", "inputs": {
            "video": ["video", 0], "filename_prefix": f"benchmark/{a.name}",
            "format": "auto", "format.codec": "auto"}},
    }


def call(path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    request = urllib.request.Request(SERVER + path, data=data, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        sys.exit(f"ComfyUI rejected {path}: {error.read().decode(errors='replace')}")


class MemoryStatus(ctypes.Structure):
    _fields_ = [("length", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [
        (name, ctypes.c_ulonglong) for name in
        ("total_ram", "free_ram", "total_commit", "free_commit", "total_virtual", "free_virtual", "extended")]


def sample_memory():
    status = MemoryStatus()
    status.length = ctypes.sizeof(status)
    ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status))
    gpu = subprocess.run(
        ["nvidia-smi", "--query-gpu=memory.used,temperature.gpu", "--format=csv,noheader,nounits"],
        capture_output=True, text=True, check=True).stdout.split(",")
    return {"vram_mib": int(gpu[0]), "gpu_c": int(gpu[1]),
            "free_ram_gb": round(status.free_ram / 2**30, 2),
            "commit_gb": round((status.total_commit - status.free_commit) / 2**30, 2)}


def monitor(samples, stop):
    while not stop.wait(1.0):
        samples.append(sample_memory())


def wait_for_result(prompt_id, timeout):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        history = call(f"/history/{prompt_id}")
        if prompt_id in history:
            return history[prompt_id]
        time.sleep(1.0)
    call("/interrupt", {})
    sys.exit(f"Timed out after {timeout} s; generation interrupted")


def saved_video(result):
    for output in result["outputs"].values():
        for items in output.values():
            for item in items if isinstance(items, list) else []:
                if isinstance(item, dict) and str(item.get("filename", "")).endswith(".mp4"):
                    return Path(item["subfolder"]) / item["filename"]
    sys.exit(f"No video in the result: {json.dumps(result['outputs'])[:500]}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--image", type=Path, required=True)
    p.add_argument("--prompt", required=True)
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--name", required=True)
    p.add_argument("--comfy", type=Path, default=Path("C:/AI/ComfyUI"))
    p.add_argument("--unet", default="Wan2.2-TI2V-5B-Q5_K_M.gguf")
    p.add_argument("--clip", default="umt5-xxl-encoder-Q5_K_M.gguf")
    p.add_argument("--vae", default="Wan2.2_VAE.safetensors")
    p.add_argument("--width", type=int, default=1280)
    p.add_argument("--height", type=int, default=704)
    p.add_argument("--frames", type=int, default=121)
    p.add_argument("--steps", type=int, default=20)
    p.add_argument("--cfg", type=float, default=5.0)
    p.add_argument("--seed", type=int, default=20261223)
    p.add_argument("--timeout", type=int, default=3600)
    a = p.parse_args()

    image_name = f"{a.name}{a.image.suffix}"
    shutil.copyfile(a.image, a.comfy / "input" / image_name)
    a.out.mkdir(parents=True, exist_ok=True)

    before = sample_memory()
    samples, stop = [before], threading.Event()
    thread = threading.Thread(target=monitor, args=(samples, stop), daemon=True)
    thread.start()
    started = time.monotonic()
    prompt_id = call("/prompt", {"prompt": build_workflow(a, image_name)})["prompt_id"]
    result = wait_for_result(prompt_id, a.timeout)
    seconds = round(time.monotonic() - started, 1)
    stop.set()
    thread.join()

    status = result["status"]
    record = {
        "settings": {k: str(v) if isinstance(v, Path) else v for k, v in vars(a).items()},
        "status": status["status_str"], "seconds": seconds, "before": before,
        "peak_vram_mib": max(s["vram_mib"] for s in samples),
        "peak_gpu_c": max(s["gpu_c"] for s in samples),
        "lowest_free_ram_gb": min(s["free_ram_gb"] for s in samples),
        "peak_commit_gb": max(s["commit_gb"] for s in samples),
    }
    if status["status_str"] == "success":
        video = a.out / f"{a.name}.mp4"
        shutil.copyfile(a.comfy / "output" / saved_video(result), video)
        record["video"] = str(video)
    else:
        record["messages"] = [m for m in status["messages"] if m[0] == "execution_error"]
    (a.out / f"{a.name}.json").write_text(json.dumps(record, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in record.items() if k != "settings"}, indent=2)[:3000])
    if status["status_str"] != "success":
        sys.exit(1)


if __name__ == "__main__":
    main()
