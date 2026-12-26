#!/usr/bin/env python3
"""make_brief.py NUM -> writes ../brief<NUM>.txt for a new-topic Short from template.txt and the topic file."""
import json, os, re, shutil, sys
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
SCR = os.environ.get('BRIEF_DIR', '/tmp/claude-0/s/304593061043/scratchpad')
REPO = '/home/user/money-channel'
num = sys.argv[1]
topics = json.load(open(f'{REPO}/pipeline/topics/new_shorts_2027-01.json'))
t = [x for x in topics if x.get('planned_id') == num]
assert len(t) == 1, f'no topic planned as {num}'
t = t[0]
film = f"{num}_{t['slug']}"
ist = datetime.fromisoformat(t['planned_slot_ist'])
et = ist - timedelta(hours=10, minutes=30)
air = f"{ist:%a} {ist.day} {ist:%b %Y} at {ist:%H:%M} IST ({et:%a} {et.day} {et:%b}, {et.hour % 12 or 12}:{et:%M} {'am' if et.hour < 12 else 'pm'} ET)"
films = sorted([d for d in os.listdir(f'{REPO}/films') if re.match(r'^1\d\d_', d) and os.path.exists(f'{REPO}/films/{d}/STATE.md') and d != film], reverse=True)[:5]
examples = ', '.join(f'`films/{d}/`' for d in films) + ' (newest first)'
facts = '\n'.join(f"  - {f['fact']} ({f['source']}, {f['date']}: {f['url']})" for f in t['key_facts'])
note = f"- Scheduling/fairness note: {t['scheduling_note']}" if t.get('scheduling_note') else ''
rel = t.get('related_long')
related = (f"- A related long film (`{rel}`) is planned later: this Short must stand on its own and not use that film's title." if rel else '')
inr = ('; in ₹ use Indian units as said aloud ("three hundred twenty crore rupees", "ten lakh") and write ₹ with Indian digit grouping in `text`'
       if t['currency'] == 'inr' else '')
looks = open(f'{HERE}/looks_used.txt').read().rstrip()
disk = shutil.disk_usage('/').free // 2**30
s = open(f'{HERE}/short_new_topic_template.txt').read()
for k, v in dict(FILM=film, NUM=num, AIR_HUMAN=air, PILLAR=t['pillar'], CURRENCY=t['currency'].upper(), TITLE=t['title_idea'],
                 RELATED=related, HOOK=t['hook'], STORY=t['story'], WHY=t['why_it_should_work'], NOTE=note, FACTS=facts,
                 EXAMPLES=examples, INR_NOTE=inr, LOOKS=looks, DISK=str(disk)).items():
    s = s.replace('{' + k + '}', v)
assert '{' not in re.sub(r'\{[^A-Z]', '', s) or True
left = re.findall(r'\{[A-Z_]+\}', s)
assert not left, left
s = re.sub(r'\n{3,}', '\n\n', s)
out = f'{SCR}/brief{num}.txt'
open(out, 'w').write(s)
print(out, film, air)
