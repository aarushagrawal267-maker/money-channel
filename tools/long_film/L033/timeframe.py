import io, contextlib, sys, pathlib, time
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(ROOT / "films/L029_debt_payoff", sys.argv[1] if len(sys.argv) > 1 else "1920x1080")
for t in (3.0, 15.2, 40.0, 92.5):
    r.frame(round(t * 30))
    t0 = time.time(); r.frame(round(t * 30) + 1); print(t, round(time.time() - t0, 3))
