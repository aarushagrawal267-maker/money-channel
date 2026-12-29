"""python3 still33.py PROJECT OUT.jpg t [crop=x0,y0,x1,y1 as fractions]  one 1920x1080 still (optionally cropped)."""
import io, contextlib, sys, pathlib
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
from PIL import Image
proj, out, t = pathlib.Path(sys.argv[1]), sys.argv[2], float(sys.argv[3])
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(proj, "1920x1080")
im = Image.fromarray(r.frame(round(t * film.fps))).convert("RGB")
if len(sys.argv) > 4:
    x0, y0, x1, y1 = [float(v) for v in sys.argv[4].split(",")]
    im = im.crop((int(x0 * 1920), int(y0 * 1080), int(x1 * 1920), int(y1 * 1080)))
im.save(out, quality=90)
print(out, im.size)
