"""python3 pixdump45.py PROJECT OUTDIR t1,t2,...  1920x1080 frames as .npy (for pixel comparisons between two builds)"""
import io, contextlib, sys, pathlib
import numpy as np
sys.path.insert(0, "/home/user/money-channel/.claude/skills/cinematic-film/scripts")
import render
proj, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(proj, "1920x1080")
for t in [float(v) for v in sys.argv[3].split(",")]:
    np.save(out / f"{t:.2f}.npy", np.asarray(r.frame(round(t * film.fps))))
print("dumped", out)
