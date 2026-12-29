"""python3 cuekinds34.py PROJECT : the items' own sound cues, counted by (item class, cue kind), and the engine's whooshes."""
import io, contextlib, sys, pathlib, collections
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
from engine import Doc
proj = pathlib.Path(sys.argv[1]).resolve()
with contextlib.redirect_stdout(io.StringIO()):
    film = render.load_scene(proj).build_film(Doc(proj))
cnt = collections.Counter()
first = {}
for it in film.items:
    if not it.sfx:
        continue
    for c in it.cues():
        k = (type(it).__name__, c[0])
        cnt[k] += 1
        first.setdefault(k, c[1])
for k, v in sorted(cnt.items()):
    print(f"{k[0]:16s} {k[1]:8s} {v:4d}   first {first[k]:.1f}")
wh = [c for c in film.all_cues() if c["type"] == "whoosh"]
print("whoosh (auto):", len(wh), "auto_cues", film.auto_cues, "room_tone", film.room_tone)
print("film.sfx placed:", len(getattr(film, "sfx", []) or []))
