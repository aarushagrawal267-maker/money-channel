"""python3 stills_png34.py PROJECT OUTDIR t1,t2,...  : 1080p PNG stills (the film's own camera) named t_<t>.png"""
import io, contextlib, sys, pathlib
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
from PIL import Image
proj, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(proj, "1920x1080")
for t in sys.argv[3].split(","):
    Image.fromarray(r.frame(round(float(t) * film.fps))).convert("RGB").save(out / f"t_{float(t):.2f}.png")
    print(out / f"t_{float(t):.2f}.png")
