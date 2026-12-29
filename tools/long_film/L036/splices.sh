#!/bin/bash
# stage 1 re-voices (L035's single-line method): 56 (the "R B I" hitch), 58 (a questioning tone), 76 (re-worded "drop in")
cd /home/user/money-channel
for id in 56 58 76; do
  echo "=== line $id"; /home/user/tts-venv/bin/python /tmp/claude-0/s/304593061043/scratchpad/L036/tools/splice36.py $id 2>&1 | grep -v -i "warn\|sampling\|deprecat"
done
echo ALLDONE
