#!/bin/bash
# Take 3 again, from the untouched take (scratchpad/L042/takes_v1): one splice at a time, re-splitting between splices so each
# splice uses the CURRENT line positions (the first chain spliced 50, 53, 54 at positions made stale by 43's longer take).
cd /home/user/money-channel
PY=/home/user/tts-venv/bin/python
S=/tmp/claude-0/s/304593061043/scratchpad/L042
P=films/L042_india_salary
cp $S/takes_v1/T3_nominal_real.wav $P/audio/takes/T3_nominal_real.wav
for spec in "43:but" "50:salaried" "53:beat" "54:barely"; do
  id=${spec%%:*}; req=${spec#*:}
  python3 .claude/skills/cinematic-film/scripts/split_takes.py --project $P 2>&1 | grep -E "flagged"
  echo "=== line $id REQUIRE=$req"
  REQUIRE=$req $PY $S/tools/splice42.py $id 2>&1 | grep -E "attempt|chosen|spliced|NOTHING"
done
python3 .claude/skills/cinematic-film/scripts/split_takes.py --project $P 2>&1 | grep -E "flagged"
echo CHAIN DONE
