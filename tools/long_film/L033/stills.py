"""python3 stills.py PROJECT OUTPREFIX t,t,... [size]: several full-size stills (one render.make)."""
import io, contextlib, sys, pathlib
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
from PIL import Image
proj, out, ts = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3].split(",")]
size = sys.argv[4] if len(sys.argv) > 4 else "1280x720"
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(pathlib.Path(proj), size)
for t in ts:
    p = f"{out}_{t:.2f}.jpg"
    Image.fromarray(r.frame(round(t * film.fps))).convert("RGB").save(p, quality=92)
    print(p)
