#!/bin/bash
# Freeze the voice: md5s of the voice files -> scratchpad/L043/voice_hash.txt (+ tools/long_film/L043/), and copies of the
# voiced script. Check later with: cd films/L043_sip_explained && md5sum -c /tmp/claude-0/s/304593061043/scratchpad/L043/voice_hash.txt
cd /home/user/money-channel/films/L043_sip_explained || exit 1
S=/tmp/claude-0/s/304593061043/scratchpad/L043
md5sum audio/takes/*.wav audio/narration.m4a audio/timing.json audio/words.json > $S/voice_hash.txt
python3 -c "
import json
d = json.load(open('script.json'))
for t in d['takes']:
    for l in t['lines']:
        l['hero'], l['typed'] = '', ''
d['fact_notes'] = []
json.dump(d, open('$S/script_frozen.json', 'w'), indent=1, ensure_ascii=False)"
cp script.json $S/script_voiced.json
cat $S/voice_hash.txt
