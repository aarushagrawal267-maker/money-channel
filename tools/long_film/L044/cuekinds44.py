"""(stage 4) which item classes cue which sounds (and how often): python3 cuekinds44.py PROJECT"""
import io, contextlib, sys, pathlib, collections
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(pathlib.Path(sys.argv[1]).resolve(), "1280x720")
c = collections.Counter()
for it in film.items:
    if not it.sfx:
        continue
    for cu in it.cues():
        c[(type(it).__name__, cu[0])] += 1
for k, v in sorted(c.items()):
    print(f"{k[0]:18s} {k[1]:10s} {v}")
print("auto whoosh:", sum(1 for q in type(film).all_cues(film) if q["type"] == "whoosh"))
