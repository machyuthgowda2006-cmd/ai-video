#!/bin/bash
# Re-runnable: skips finished steps.
set -eo pipefail
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cd /c/AI
clone(){ [ -d "$3/.git" ] && [ -f "$3/requirements.txt" ] && return 0; for i in 1 2 3 4 5; do git -c advice.detachedHead=false -c http.lowSpeedLimit=5000 -c http.lowSpeedTime=60 clone -q --depth 1 $1 "$2" "$3" && return 0; echo "clone retry $i: $2"; sleep 5; done; return 1; }
clone "--branch v0.49.0" https://github.com/Comfy-Org/ComfyUI.git ComfyUI
clone "" https://github.com/city96/ComfyUI-GGUF ComfyUI/custom_nodes/ComfyUI-GGUF
echo "ComfyUI $(git -C ComfyUI describe --tags), GGUF $(git -C ComfyUI/custom_nodes/ComfyUI-GGUF rev-parse --short HEAD) $(date +%T)"
P=C:/AI/venv/Scripts/python.exe
[ -f "$P" ] || uv venv --python 3.12 venv
export UV_HTTP_TIMEOUT=300
try(){ for i in 1 2 3 4; do "$@" 2>&1 | tail -5 && return 0; echo "pip retry $i"; sleep 5; done; return 1; }
# uv restarts a dropped download from zero, so the 2 GB PyTorch file is fetched with resuming curl.
TORCH=torch-2.14.1+cu130-cp312-cp312-win_amd64.whl
TORCH_SHA=0a09031e93632d14ef49553acd6211ece3ae9cdc0969a369b8c24e3cc4d15be9
TORCH_SIZE=1990608063
mkdir -p wheels
for i in $(seq 100); do
  [ "$(stat -c %s "wheels/$TORCH" 2>/dev/null || echo 0)" -ge $TORCH_SIZE ] && break
  curl -sSfL -C - --speed-limit 5000 --speed-time 60 -o "wheels/$TORCH" "https://download.pytorch.org/whl/cu130/${TORCH/+/%2B}" || { echo "torch resume $i $(date +%T)"; sleep 10; }
done
echo "$TORCH_SHA  wheels/$TORCH" | sha256sum -c - || { echo "torch checksum does not match"; exit 1; }
try uv pip install --python $P "wheels/$TORCH" torchvision torchaudio --index-url https://download.pytorch.org/whl/cu130
echo "torch done $(date +%T)"
try uv pip install --python $P -r ComfyUI/requirements.txt -r ComfyUI/custom_nodes/ComfyUI-GGUF/requirements.txt
cp "$HERE/sitecustomize.py" venv/Lib/site-packages/sitecustomize.py
$P -c "import ssl; c=ssl.create_default_context(); assert c.verify_mode==ssl.CERT_REQUIRED and c.check_hostname; print('certificates ok')"
$P -c "import torch;print(torch.__version__,torch.version.cuda,torch.cuda.get_device_name(0));x=torch.rand(2000,2000,device='cuda');print('gpu math ok',float((x@x).mean())>0)"
uv pip freeze --python $P > installed_versions.txt
echo "INSTALL COMPLETE $(date +%T)"
