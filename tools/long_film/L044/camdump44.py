"""(stage 4) dump the camera (and the light) of every frame f0..f1 of one build to .npy: python3 camdump44.py PROJECT OUT.npy F0 F1
Compare two dumps with numpy (np.abs(a - b).max()): frames rendered before a chapter was built stay valid if they match."""
import io, contextlib, sys, pathlib
import numpy as np
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(pathlib.Path(sys.argv[1]).resolve(), "1280x720")
f0, f1 = int(sys.argv[3]), int(sys.argv[4])
rows = []
for f in range(f0, f1):
    t = f / film.fps
    cam = film.camera(t)
    foc = film.focus_at(t) if hasattr(film, "focus_at") else (0, 0, 0, 0)
    rows.append(list(cam) + list(foc if isinstance(foc, (list, tuple)) else [foc]))
np.save(sys.argv[2], np.array(rows, dtype=float))
print(sys.argv[2], len(rows))
