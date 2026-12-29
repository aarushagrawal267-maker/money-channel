"""Print line starts / ends and the heard times of words: python3 times35.py PROJECT first last [word ...]
(builds the film once; words are looked up in every line of the range with ctx.W, a case-insensitive substring)"""
import json, pathlib, sys
sys.path.insert(0, "/home/user/money-channel/.claude/skills/cinematic-film/scripts")
import render
proj = pathlib.Path(sys.argv[1]).resolve()
a, b = int(sys.argv[2]), int(sys.argv[3])
film, r, _ = render.make(proj, "640x360")
ctx = film.ctx
wl = json.loads((proj / "audio" / "words.json").read_text())["lines"]
sc = json.loads((proj / "script.json").read_text())
sp = {ln["id"]: ln["spoken"] for tk in sc["takes"] for ln in tk["lines"]}
for i in range(a, b + 1):
    ws = sp[i].split()
    tt = wl.get(str(i), [])
    print(f"{i:3d}  L {ctx.L(i):8.3f}  E {ctx.E(i):8.3f}  ({ctx.E(i)-ctx.L(i):.2f}s)  " +
          " ".join(f"{w}@{t[0]:.2f}" for w, t in zip(ws, tt)))
