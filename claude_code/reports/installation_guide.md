# Installation Guide

**Tasks:** `TECH-02`, `TECH-03`
**Author:** Claude Code
**Written:** 2026-12-23
**Status:** Installed and working on this PC, 2026-12-24.

## Before you start

| Need | This PC | State |
| :--- | :--- | :--- |
| NVIDIA GPU and driver | RTX 5050 Laptop 8 GB, driver 610.91 | Checked |
| Free disk | 450 GB; the first test needs roughly 20 GB | Checked |
| Free RAM | Close heavy apps before generating | Checked |
| Git for Windows, uv, Node.js, FFmpeg | Installed | Checked |

Everything goes in `C:\AI`. Do not put it in the project folder: OneDrive would try to upload it.

## 1. ComfyUI and PyTorch

Installs ComfyUI v0.49.0, the ComfyUI-GGUF loader (commit `6ea2651`), Python 3.12 and PyTorch 2.14.1 for CUDA 13.0.
ComfyUI's own instructions ask for CUDA 13.0 or newer on this GPU family.

```powershell
& "C:\Program Files\Git\bin\bash.exe" tools/setup/install_comfyui.sh
```

Safe to run again; finished steps are skipped. Success ends with `INSTALL COMPLETE`.
Exact package versions are saved to `C:\AI\installed_versions.txt`.

## 2. Wan 2.2 5B test files

Downloads 9.4 GB, resumes after interruptions and checks each file against its published SHA-256.

```powershell
& "C:\Program Files\Git\bin\bash.exe" tools/setup/download_wan5b.sh
```

Then the files go here:

| File | Folder in `C:\AI\ComfyUI\models` |
| :--- | :--- |
| `Wan2.2-TI2V-5B-Q5_K_M.gguf` | `unet` |
| `umt5-xxl-encoder-Q5_K_M.gguf` | `text_encoders` |
| `Wan2.2_VAE.safetensors` | `vae` |

## 3. Start ComfyUI

```powershell
C:\AI\venv\Scripts\python.exe C:\AI\ComfyUI\main.py
```

It listens on `http://127.0.0.1:8188`, reachable only from this PC.

## Troubleshooting

| Problem | Cause and fix |
| :--- | :--- |
| Python download fails with `ASN1 bad tag value met` | An unreadable certificate in the Windows store. Run project scripts with `C:\AI\venv\Scripts\python.exe`; the installer sets it to use the `certifi` list. Never turn verification off |
| Download stops with `Connection was reset` | Seen several times on this connection. The script resumes by itself; if it gives up, run it again |
| PyTorch step looks stuck | It is a 2 GB file and shows no progress. It resumes after drops; watch the file grow in `C:\AI\wheels` |
| Out of memory while generating | Close other apps, then lower the resolution or frame count |

## Remove everything

Delete `C:\AI`. Nothing in it is part of the project. This cannot be undone and the models would need
downloading again.
