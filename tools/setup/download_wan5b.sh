#!/bin/bash
# Re-runnable: resumes partial files, then checks each against its published SHA-256.
cd /c/AI/downloads || exit 1
get(){ repo=$1; path=$2; f=$(basename "$path")
want=$(curl -sSf --retry 5 -m 60 "https://huggingface.co/api/models/$repo?blobs=true" | node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{const x=JSON.parse(s).siblings.find(a=>a.rfilename===process.argv[1]);console.log(x.lfs.sha256,x.size)})' "$path")
size=${want#* }; want=${want% *}; [ ${#want} -eq 64 ] || { echo "$f: NO PUBLISHED HASH"; return 1; }
for i in $(seq 40); do [ "$(stat -c %s "$f" 2>/dev/null || echo 0)" -ge "$size" ] && break
curl -sSfL -C - --speed-limit 20000 --speed-time 60 -o "$f" "https://huggingface.co/$repo/resolve/main/$path" || { echo "$f: resume $i"; sleep 5; }; done
[ "$(sha256sum "$f" | cut -d' ' -f1)" = "$want" ] && echo "$f: sha256 OK $(date +%T)" || { echo "$f: HASH MISMATCH"; return 1; }; }
get QuantStack/Wan2.2-TI2V-5B-GGUF Wan2.2-TI2V-5B-Q5_K_M.gguf & a=$!
get QuantStack/Wan2.2-TI2V-5B-GGUF VAE/Wan2.2_VAE.safetensors & b=$!
get city96/umt5-xxl-encoder-gguf umt5-xxl-encoder-Q5_K_M.gguf & c=$!
r=0; for p in $a $b $c; do wait $p || r=1; done
[ $r = 0 ] && echo "DOWNLOADS COMPLETE $(date +%T)" || echo "DOWNLOADS FAILED"; exit $r
