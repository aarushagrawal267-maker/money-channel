#!/bin/bash
cd /home/user/money-channel
T=/tmp/claude-0/s/304593061043/scratchpad/L039/tools
P=films/L039_rupee_vs_dollar
resplit() { KEEP_TAKES=1 tools/film_build.sh $P voice 2>&1 | grep -v Fontconfig | tail -2; }
echo "== splice 1"; REQUIRE=paise /home/user/tts-venv/bin/python $T/splice39.py 1 2>&1 | grep -v -i "warn\|deprec\|sampling\|it/s\|self.gen"; resplit
echo "== splice 13"; REQUIRE=rupee /home/user/tts-venv/bin/python $T/splice39.py 13 2>&1 | grep -v -i "warn\|deprec\|sampling\|it/s\|self.gen"; resplit
echo "== splice 22"; REQUIRE="paise|say" /home/user/tts-venv/bin/python $T/splice39.py 22 2>&1 | grep -v -i "warn\|deprec\|sampling\|it/s\|self.gen"; resplit
echo "== tail"; python3 $T/set_tail39.py; resplit
python3 films/_kit/word_times.py $P 2>&1 | tail -1
echo "== medium on 1,13,22"; python3 $T/medium_check.py $P 1,13,22
echo CHAIN DONE
