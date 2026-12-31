#!/bin/bash
# stage 1 re-voice chain: lines 94 (rupee heard "Ruby"), 84 (lakh heard "Lake"), 85 (80C heard "ADC"), 59 (tenor heard "Tanner")
cd /home/user/money-channel
T=/tmp/claude-0/s/304593061043/scratchpad/L041/tools
PY=/home/user/tts-venv/bin/python
REQUIRE="rupee" $PY $T/splice41.py 94
REQUIRE="lakh|lac|lack" $PY $T/splice41.py 84
REQUIRE="80" $PY $T/splice41.py 85
REQUIRE="tenor" $PY $T/splice41.py 59
echo CHAIN-DONE
