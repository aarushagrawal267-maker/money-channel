"""1080p stills of a project at given times:  python3 still36.py PROJECT OUTDIR t1,t2,...  [--crop x0,y0,x1,y1 (fractions)]
Writes OUTDIR/f_<t>.jpg (full 1920x1080, or the crop) and prints the paths. (stage 4)"""
import io, contextlib, pathlib, sys
sys.path.insert(0, "/home/user/money-channel/.claude/skills/cinematic-film/scripts")
import render
from PIL import Image
proj, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
ts = [float(t) for t in sys.argv[3].split(",")]
crop = None
if "--crop" in sys.argv:
    crop = [float(v) for v in sys.argv[sys.argv.index("--crop") + 1].split(",")]
out.mkdir(parents=True, exist_ok=True)
with contextlib.redirect_stdout(io.StringIO()):
    film, r, _ = render.make(proj, "1920x1080")
for t in ts:
    im = Image.fromarray(r.frame(round(t * film.fps))).convert("RGB")
    if crop:
        W, H = im.size
        im = im.crop((int(crop[0] * W), int(crop[1] * H), int(crop[2] * W), int(crop[3] * H)))
    p = out / f"f_{t:.2f}.jpg"
    im.save(p, quality=90)
    print(p)
