"""Text widths in world px with the film's fonts: python3 tw39.py "font:size:TEXT" ...  (track 0.03 for condb/head; Num 0.0)"""
import sys, io, contextlib, pathlib
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(ROOT / "films/L039_rupee_vs_dollar", "1920x1080")
import kit
for a in sys.argv[1:]:
    f, s, t = a.split(":", 2)
    print(f"{kit.text_width(r.res, t, float(s), f, 0.03):7.0f}  {f} {s}  {t}")
