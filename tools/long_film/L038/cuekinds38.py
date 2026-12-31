"""Count the items' own sound cues by item class and kind: python3 cuekinds38.py PROJECT"""
import collections, contextlib, io, pathlib, sys
proj = pathlib.Path(sys.argv[1]).resolve()
sys.path.insert(0, "/home/user/money-channel/.claude/skills/cinematic-film/scripts")
import render
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(proj, "1280x720")
cnt = collections.Counter()
for it in film.items:
    if not it.sfx:
        continue
    for kind, t, gain, kw in it.cues():
        if t is not None and 0 <= t <= film.duration:
            cnt[(type(it).__name__, kind)] += 1
for (c, k), n in sorted(cnt.items()):
    print(f"{c:16s} {k:8s} {n}")
