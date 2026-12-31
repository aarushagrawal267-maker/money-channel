#!/bin/bash
# stage-1 re-voice chain for L040: lines 2, 32, (re-split), 34, 59, 71, 95; then re-split, set_tail, re-split, word_times
cd /home/user/money-channel
T=/tmp/claude-0/s/304593061043/scratchpad/L040/tools
PY=/home/user/tts-venv/bin/python
echo "== 2"; REQUIRE="crore|core" $PY $T/splice40.py 2
echo "== 32"; REQUIRE="rupee" $PY $T/splice40.py 32
echo "== resplit"; KEEP_TAKES=1 tools/film_build.sh films/L040_amul voice > /dev/null 2>&1
echo "== 34"; REQUIRE="amul" $PY $T/splice40.py 34
echo "== 59"; REQUIRE="kurien|kurian" $PY $T/splice40.py 59
echo "== 71"; REQUIRE="amul" $PY $T/splice40.py 71
echo "== 95"; REQUIRE="crore|core" $PY $T/splice40.py 95
echo "== resplit"; KEEP_TAKES=1 tools/film_build.sh films/L040_amul voice 2>&1 | tail -3
python3 $T/set_tail40.py
KEEP_TAKES=1 tools/film_build.sh films/L040_amul voice 2>&1 | tail -2
echo "== word_times"; python3 films/_kit/word_times.py films/L040_amul 2>&1 | tail -3
echo "== medium recheck"; python3 $T/medium_check.py films/L040_amul 2,32,34,59,71,95
echo "CHAIN DONE"
