#!/bin/bash
# stage 1 re-voices, round 2: 58 (attempt with seed offset 3: both models hear "SBI ... January's"), 94 (the "R B I" hitch)
cd /home/user/money-channel
echo "=== line 58"; /home/user/tts-venv/bin/python /tmp/claude-0/s/304593061043/scratchpad/L036/tools/splice36.py 58 3 2>&1 | grep -E "attempt|chosen|spliced|NOTHING"
echo "=== line 94"; /home/user/tts-venv/bin/python /tmp/claude-0/s/304593061043/scratchpad/L036/tools/splice36.py 94 2>&1 | grep -E "attempt|chosen|spliced|NOTHING"
echo ALLDONE
