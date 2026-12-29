import io, contextlib, sys, pathlib, cProfile, pstats
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
import render
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(ROOT / "films/L029_debt_payoff", "1920x1080")
r.frame(90)
pr = cProfile.Profile(); pr.enable()
for k in range(3):
    r.frame(91 + k)
pr.disable()
st = pstats.Stats(pr); st.sort_stats("tottime").print_stats(14)
