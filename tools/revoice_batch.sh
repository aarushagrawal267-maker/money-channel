#!/usr/bin/env bash
# Re-voice finished films with the current narrator (films/_kit/voice.json) and re-render them, one at a time.
#   tools/revoice_batch.sh ID [ID ...]      log: output/revoice.log ; per film: out/revoice_sheet.jpg (8 frames)
# Does not upload: swap scheduled copies afterwards with tools/swap_upload.py (same slot, old copy deleted).
set -uo pipefail
cd "$(dirname "$0")/.."
for id in "$@"; do
  P="films/$id"; t0=$(date +%s)
  echo "$(date -u +%H:%M) $id start" >> output/revoice.log
  if tools/film_build.sh "$P" voice > "$P/out/revoice_voice.log" 2>&1 && tools/film_build.sh "$P" final > "$P/out/revoice_final.log" 2>&1 \
     && python3 tools/film_spec.py "$P" > /dev/null 2>&1; then
    D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$P/out/final_captions.mp4")
    python3 - "$P" "$D" <<'PY'
import subprocess, sys
from PIL import Image
p, d = sys.argv[1], float(sys.argv[2])
ts = [0.05] + [d * k / 7 for k in range(1, 7)] + [d - 0.1]
ims = []
for t in ts:
    f = f"{p}/out/_rv_{t:.2f}.jpg"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", f"{p}/out/final_captions.mp4", "-frames:v", "1", "-vf", "scale=360:-1", f], check=True)
    ims.append(Image.open(f).convert("RGB"))
w, h = ims[0].size
c = Image.new("RGB", (w * len(ims), h))
for i, im in enumerate(ims): c.paste(im, (i * w, 0))
c.save(f"{p}/out/revoice_sheet.jpg", quality=85)
PY
    bad=$(python3 -c "import json;r=json.load(open('$P/audio/voice_check.json'));print(sum(1 for x in r if x[1]<0.85 or not x[2]))" 2>/dev/null)
    echo "$(date -u +%H:%M) $id OK length=${D}s voice_flags=${bad:-?} took=$(( $(date +%s) - t0 ))s" >> output/revoice.log
  else
    echo "$(date -u +%H:%M) $id FAILED (see $P/out/revoice_*.log)" >> output/revoice.log
  fi
done
echo "$(date -u +%H:%M) BATCH DONE" >> output/revoice.log
