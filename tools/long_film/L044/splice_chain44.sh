#!/bin/bash
# L044 stage 1: re-voice lines 26, 60, 75, 79 one at a time (each in a different take, so no re-split is needed between them),
# then re-split, rebuild the narration and the word times. (Line 2 was spliced first on its own: REQUIRE="half|3.5".)
cd /home/user/money-channel
T=/tmp/claude-0/s/304593061043/scratchpad/L044/tools
for spec in "26 was" "60 soda" "75 cheap" "79 crore"; do
  set -- $spec
  echo "=== line $1 (REQUIRE=$2)"
  REQUIRE=$2 /home/user/tts-venv/bin/python $T/splice44.py $1 2>&1 | grep -v -i "warn\|deprec\|Sampling\|sdpa\|self.gen\|loaded"
done
KEEP_TAKES=1 tools/film_build.sh films/L044_nirma voice 2>&1 | tail -3
python3 films/_kit/word_times.py films/L044_nirma 2>&1 | tail -1
echo CHAIN DONE
