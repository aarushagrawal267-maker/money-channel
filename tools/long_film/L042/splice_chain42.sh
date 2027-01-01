#!/bin/bash
# Re-voice the lines both Whisper models misheard (one at a time; each REQUIRE word must be heard by both models)
cd /home/user/money-channel
PY=/home/user/tts-venv/bin/python
S=/tmp/claude-0/s/304593061043/scratchpad/L042
for spec in "21:worked" "27:salaried" "43:but" "50:salaried" "53:beat" "54:barely"; do
  id=${spec%%:*}; req=${spec#*:}
  echo "=== line $id REQUIRE=$req"
  REQUIRE=$req $PY $S/tools/splice42.py $id 2>&1 | grep -E "attempt|chosen|spliced|NOTHING"
done
echo CHAIN DONE
