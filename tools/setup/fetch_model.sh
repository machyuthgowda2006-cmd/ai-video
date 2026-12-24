#!/bin/bash
# Download one Hugging Face file into ComfyUI. Re-runnable: resumes partial files, and only installs
# a file whose SHA-256 matches the published one.
# Usage: fetch_model.sh REPO PATH_IN_REPO MODELS_SUBFOLDER
set -u
[ $# -eq 3 ] || { echo "usage: $0 REPO PATH_IN_REPO MODELS_SUBFOLDER"; exit 2; }
repo=$1; path=$2; f=$(basename "$path"); dest="/c/AI/ComfyUI/models/$3"
[ -d "$dest" ] || { echo "$dest does not exist"; exit 2; }
mkdir -p /c/AI/downloads && cd /c/AI/downloads || exit 1

read -r want size < <(curl -sSfL --retry 5 -m 60 "https://huggingface.co/api/models/$repo?blobs=true" | node -e '
  let s=""; process.stdin.on("data",d=>s+=d).on("end",()=>{
    const x=JSON.parse(s).siblings.find(a=>a.rfilename===process.argv[1]);
    console.log(x.lfs.sha256,x.size)})' "$path")
[ "${#want}" -eq 64 ] || { echo "$f: NO PUBLISHED HASH"; exit 1; }

matches(){ [ -f "$1" ] && [ "$(stat -c %s "$1")" -eq "$size" ] && [ "$(sha256sum "$1" | cut -d' ' -f1)" = "$want" ]; }
matches "$dest/$f" && { echo "$f: already installed, sha256 OK"; exit 0; }

for i in $(seq 40); do
  [ "$(stat -c %s "$f" 2>/dev/null || echo 0)" -ge "$size" ] && break
  curl -sSfL -C - --speed-limit 20000 --speed-time 60 -o "$f" "https://huggingface.co/$repo/resolve/main/$path" \
    || { echo "$f: resume $i"; sleep 5; }
done
matches "$f" || { echo "$f: HASH MISMATCH OR INCOMPLETE"; exit 1; }
mv "$f" "$dest/$f" && echo "$f: installed, sha256 OK $(date +%T)"
