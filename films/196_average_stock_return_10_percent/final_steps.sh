#!/usr/bin/env bash
# the steps of tools/film_build.sh final, with the synthesised score in the mix (mix_soundtrack --music)
set -euo pipefail
cd /home/user/money-channel
P=films/196_average_stock_return_10_percent; S=.claude/skills/cinematic-film/scripts
q() { grep -v "Fontconfig" || true; }
date
rm -f films/196_average_stock_return_10_percent/audio/sfx_base.wav
python3 $S/render.py --project $P --cues 2>&1 | q | tail -1
python3 $S/build_sfx.py --project $P 2>&1 | q | tail -1
python3 $P/make_score.py 2>&1 | q | tail -1
python3 $S/mix_soundtrack.py --project $P --music audio/score.wav --music-db -0.5 --sfx-db -6 --duck-ratio 4 --duck-threshold 0.03 --music-eq-dip 4 --fade-in 0.02 --fade-out 0.02 --stems 2>&1 | q | tail -1
[ "${SOUND_ONLY:-0}" = 1 ] && { echo SOUND_DONE; exit 0; }
python3 $S/render.py --project $P --size 1080x1920 --out out/final.mp4 --audio audio/mix.m4a 2>&1 | q | tail -1
date
python3 tools/film_captions_short.py $P 2>&1 | q | tail -1
python3 $S/burn_captions.py --project $P --srt-only --out out/captions.srt 2>&1 | q | tail -1
date
echo FINAL_DONE
