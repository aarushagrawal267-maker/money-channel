"""python3 measure33.py < lines of size|font|track|text : prints each string's width in world px (L034 fonts)."""
import io, contextlib, sys, pathlib
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(ROOT / "films/L034_buy_a_stock", "1280x720")
import kit
res = r.res
for line in sys.stdin:
    line = line.rstrip("\n")
    if not line: continue
    size, font, track, s = line.split("|", 3)
    print(f"{kit.text_width(res, s, float(size), font, float(track)):7.0f}  {size:>4} {font:5s} {s}")
