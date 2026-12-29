#!/bin/bash
# Stage 3 (L033): the two 720p drafts with the voice, one after the other (run detached: nohup setsid ... &)
cd /home/user/money-channel
L=/tmp/claude-0/s/304593061043/scratchpad/L033/s3
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L033_nokia --t0 205.5 --t1 307.5 --size 1280x720 --out out/draft_ch04.mp4 --audio audio/narration.m4a --workers 3 > $L/draft_ch04.log 2>&1
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L033_nokia --t0 305.8 --t1 370.0 --size 1280x720 --out out/draft_ch05.mp4 --audio audio/narration.m4a --workers 3 > $L/draft_ch05.log 2>&1
echo DONE > $L/drafts.done
