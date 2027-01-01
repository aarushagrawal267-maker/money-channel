#!/bin/bash
# L043 stage 1: re-voice lines 3, 57, 63, 67 one at a time, re-splitting between splices (the L042 trap).
cd /home/user/money-channel
T=/tmp/claude-0/s/304593061043/scratchpad/L043/tools
for spec in "3 lakh" "57 rode" "63 month" "67 sebi"; do
  set -- $spec
  echo "=== line $1 (REQUIRE=$2)"
  REQUIRE=$2 /home/user/tts-venv/bin/python $T/splice43.py $1 2>&1 | grep -v -i "warn\|deprec\|Sampling\|sdpa\|self.gen\|loaded"
  KEEP_TAKES=1 tools/film_build.sh films/L043_sip_explained voice 2>&1 | tail -2
done
python3 films/_kit/word_times.py films/L043_sip_explained 2>&1 | tail -1
echo CHAIN DONE
