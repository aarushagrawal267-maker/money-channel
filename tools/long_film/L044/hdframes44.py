"""(stage 3) python3 hdframes44.py PROJECT OUTDIR t1,t2,...  full 1920x1080 frames as JPEGs (one build; for 1080p close-ups)"""
import io, contextlib, sys, pathlib
sys.path.insert(0, "/home/user/money-channel/.claude/skills/cinematic-film/scripts")
import render
from PIL import Image
proj, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(proj, "1920x1080")
for t in [float(v) for v in sys.argv[3].split(",")]:
    Image.fromarray(r.frame(round(t * film.fps))).convert("RGB").save(out / f"f{t:07.2f}.jpg", quality=90)
print("wrote", out)
