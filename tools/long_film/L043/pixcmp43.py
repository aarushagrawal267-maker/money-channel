"""(stage 3) chapters I-III draw exactly as before: python3 pixcmp43.py REF_PROJECT NEW_PROJECT t1,t2,...  (max abs difference per frame)"""
import io, contextlib, sys, pathlib
import numpy as np
sys.path.insert(0, "/home/user/money-channel/.claude/skills/cinematic-film/scripts")
import render
a, b = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
ts = [float(t) for t in sys.argv[3].split(",")]
with contextlib.redirect_stdout(io.StringIO()):
    fa, ra, _ = render.make(a, "960x540")
fr_a = {t: np.asarray(ra.frame(round(t * fa.fps))).astype(int) for t in ts}
for k in list(sys.modules):
    if k in ("facts", "items") or k.startswith("l043_"):
        del sys.modules[k]
with contextlib.redirect_stdout(io.StringIO()):
    fb, rb, _ = render.make(b, "960x540")
for t in ts:
    d = np.abs(fr_a[t] - np.asarray(rb.frame(round(t * fb.fps))).astype(int)).max()
    print(f"t={t:7.2f}  max diff {d}")
