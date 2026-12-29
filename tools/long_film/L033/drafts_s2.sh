#!/bin/bash
cd /home/user/money-channel
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L033_nokia --t0 95.0 --t1 150.0 --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3 > /tmp/claude-0/s/304593061043/scratchpad/L033/s2/draft_ch02.log 2>&1
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L033_nokia --t0 146.5 --t1 210.0 --size 1280x720 --out out/draft_ch03.mp4 --audio audio/narration.m4a --workers 3 > /tmp/claude-0/s/304593061043/scratchpad/L033/s2/draft_ch03.log 2>&1
echo DONE > /tmp/claude-0/s/304593061043/scratchpad/L033/s2/drafts.done
