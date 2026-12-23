# Hardware & Environment Audit

**Task:** `TECH-01` (part 1 of 2; part 2 is `model_comparison.md`)
**Author:** Claude Code
**Measured:** 2026-12-23, on the production machine

Everything under "Measured" came from a command run on this machine. No AI model has been
downloaded or run yet, so this report makes no claim about any model working.

## Measured: hardware

| Item | Value |
| :--- | :--- |
| GPU | NVIDIA GeForce RTX 5050 Laptop GPU, 8151 MiB VRAM |
| GPU driver | 610.91 (reports CUDA 13.3) |
| VRAM in use at audit | 1427 MiB, by desktop apps |
| CPU | AMD Ryzen 7 260, 8 cores, Radeon 780M integrated graphics |
| RAM | 23.3 GB usable, **2.7 GB free at audit** |
| Commit limit (RAM + page file) | 47.3 GB |
| Disk | 954 GB NVMe SSD, 450.4 GB free on C: |
| Windows long paths | Enabled |

## Measured: software

| Tool | Version | Status |
| :--- | :--- | :--- |
| FFmpeg | N-126636-g1ef0d9d701 (2026-09-18, GPL) | Present; encode test below |
| Python (default) | 3.14.7 | Present |
| Python (via uv) | 3.11.16, 3.12.14, 3.13.15 | Present |
| uv | 0.12.10 | Present |
| Git / Git LFS | 2.55.0 / 3.7.1 | Present |
| GitHub CLI | 2.100.0 | Present; login not checked |
| Node.js | 24.19.0 | Present |
| Ollama | 0.40.25 | Present, small models already installed |
| Docker | - | Command found; not tested |
| ComfyUI | - | Not found on PATH or in the usual folders |
| CUDA toolkit (`nvcc`) | - | Not on PATH |

FFmpeg lists the `loudnorm`, `subtitles`, `ass`, `xfade`, `minterpolate`, `zscale` and
`libplacebo` filters. They have not been exercised yet.

## Measured: delivery-format encode test

Five seconds (120 frames) of a synthetic test pattern with a sine tone, 3840x1606 at 24 fps.
Each output was re-read and its frames counted.

| Encoder | Time | Frames | Result |
| :--- | :--- | :--- | :--- |
| `h264_nvenc` | 2.2 s | 120 | Pass |
| `hevc_nvenc` | 2.0 s | 120 | Pass |
| `libx264` | 5.2 s | 120 | Pass |

One run each, on a test pattern. Real footage will differ.

## Constraints that shape the pipeline

1. **RAM is the tightest limit right now.** Offloading a model from VRAM moves it into system
   RAM, and 2.7 GB free is not enough for that. Close desktop apps before generation runs.
   Blender, ChatGPT, Gemini and Creative Cloud were all open during the audit.
2. **8 GB VRAM** means candidates must be small, quantized or offloaded. Which ones fit is
   decided by a benchmark, not a model card.
3. **Generation time is unknown.** The film is 43,200 frames, or 360 clips if each averaged
   5 seconds, before retakes. One measured clip time is needed before promising a schedule.
4. **The repository is inside OneDrive.** OneDrive was not running at the audit. If it runs, it
   can lock files under `.git` and will try to upload footage. Model weights, the ComfyUI install
   and caches should live outside OneDrive.
5. **The project path contains spaces.** All scripts must quote paths.
6. **Python 3.14 is the default.** AI packages often lag new Python releases, so the pipeline
   should pin its own uv environment. 3.12 is the proposed version, not yet tested.
7. **Python cannot use the Windows certificate store here.** HTTPS through Python's standard library
   fails on 3.11 to 3.14 with `ASN1 bad tag value met`, which points to an unreadable certificate in
   the store. Using the `certifi` bundle worked on 3.12. Never fix this by turning verification off.

## Reference images

- The repository holds JPEG copies at 1500x2000 (characters) and 2000x2000 (Nyx-7, Reliquary).
- Larger PNG versions exist in the owner's Downloads folder: 1728x2304 and 2048x2048.
- Every image has a sparkle watermark at the bottom right. Derived working copies should crop
  it out so it does not leak into generated footage. The originals stay untouched.

## Reproduce

```powershell
nvidia-smi
```

```powershell
ffmpeg -y -f lavfi -i "testsrc2=s=3840x1606:r=24:d=5" -f lavfi -i "sine=f=220:d=5" -c:v h264_nvenc -pix_fmt yuv420p -c:a aac "$env:TEMP\encode_test.mp4"
```

## Troubleshooting

- `h264_nvenc` fails to open: update the NVIDIA driver, or fall back to `libx264`.
- `ffmpeg` not found: open a new terminal so PATH reloads.
