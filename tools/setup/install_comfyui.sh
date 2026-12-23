#!/bin/bash
# Re-runnable: skips finished steps.
set -eo pipefail
cd /c/AI
clone(){ [ -d "$3/.git" ] && [ -f "$3/requirements.txt" ] && return 0; for i in 1 2 3 4 5; do git -c advice.detachedHead=false -c http.lowSpeedLimit=5000 -c http.lowSpeedTime=60 clone -q --depth 1 $1 "$2" "$3" && return 0; echo "clone retry $i: $2"; sleep 5; done; return 1; }
clone "--branch v0.49.0" https://github.com/Comfy-Org/ComfyUI.git ComfyUI
clone "" https://github.com/city96/ComfyUI-GGUF ComfyUI/custom_nodes/ComfyUI-GGUF
echo "ComfyUI $(git -C ComfyUI describe --tags), GGUF $(git -C ComfyUI/custom_nodes/ComfyUI-GGUF rev-parse --short HEAD) $(date +%T)"
P=C:/AI/venv/Scripts/python.exe
[ -f "$P" ] || uv venv --python 3.12 venv
export UV_HTTP_TIMEOUT=300
try(){ for i in 1 2 3 4; do "$@" 2>&1 | tail -5 && return 0; echo "pip retry $i"; sleep 5; done; return 1; }
try uv pip install --python $P torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu130
echo "torch done $(date +%T)"
try uv pip install --python $P -r ComfyUI/requirements.txt -r ComfyUI/custom_nodes/ComfyUI-GGUF/requirements.txt
$P -c "import torch;print(torch.__version__,torch.version.cuda,torch.cuda.get_device_name(0));x=torch.rand(2000,2000,device='cuda');print('gpu math ok',float((x@x).mean())>0)"
uv pip freeze --python $P > installed_versions.txt
echo "INSTALL COMPLETE $(date +%T)"
