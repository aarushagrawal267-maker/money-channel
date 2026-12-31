#!/bin/bash
cd /home/user/money-channel
T=/tmp/claude-0/s/304593061043/scratchpad/L040/tools
PY=/home/user/tts-venv/bin/python
echo "== 95 (seed offset 1, chosen by medium.en)"; CHOOSE=medium REQUIRE="crore|core" $PY $T/splice40.py 95 1
echo "== resplit"; KEEP_TAKES=1 tools/film_build.sh films/L040_amul voice 2>&1 | tail -3
python3 $T/set_tail40.py
KEEP_TAKES=1 tools/film_build.sh films/L040_amul voice 2>&1 | tail -2
echo "== word_times"; python3 films/_kit/word_times.py films/L040_amul 2>&1 | tail -3
echo "== medium recheck"; python3 $T/medium_check.py films/L040_amul 2,32,34,59,71,95
echo "CHAIN DONE"
