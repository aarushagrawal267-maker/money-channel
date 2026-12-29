#!/bin/bash
cd /home/user/money-channel
for a in "44 0" "53 0" "69 0"; do
  set -- $a
  echo "=== line $1"
  /home/user/tts-venv/bin/python /tmp/claude-0/s/304593061043/scratchpad/L035/tools/splice35.py $1 $2 2>&1 | grep -v -i "warn\|deprecat\|Sampling\|sdpa\|self.gen"
done
echo SPLICES DONE
