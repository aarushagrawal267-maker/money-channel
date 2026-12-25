#!/usr/bin/env bash
# the steps of tools/film_build.sh final, with the synthesised night-garden score in the mix (mix_soundtrack --music)
set -euo pipefail
cd /home/user/money-channel
P=films/126_term_vs_whole; S=.claude/skills/cinematic-film/scripts
q() { grep -v "Fontconfig" || true; }
date
python3 $S/render.py --project $P --cues 2>&1 | q | tail -1
python3 $S/build_sfx.py --project $P 2>&1 | q | tail -1
python3 $P/make_score.py 2>&1 | q | tail -1
python3 $S/mix_soundtrack.py --project $P --music audio/score.wav --music-db -4 --sfx-db -6 --duck-ratio 4 --duck-threshold 0.03 --music-eq-dip 4 --fade-in 0.02 --fade-out 0.02 --stems 2>&1 | q | tail -1
python3 $S/render.py --project $P --size 1080x1920 --out out/final.mp4 --audio audio/mix.m4a 2>&1 | q | tail -1
date
python3 tools/film_captions_short.py $P 2>&1 | q | tail -1
python3 $S/burn_captions.py --project $P --srt-only --out out/captions.srt 2>&1 | q | tail -1
python3 $S/fetch_commons.py credits --project $P 2>&1 | q | tail -1
date
echo FINAL_DONE
