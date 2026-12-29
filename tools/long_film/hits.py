import io, contextlib, sys, pathlib, json
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
sys.path.insert(0, str(ROOT / "films/_kit"))
import render
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(ROOT / "films/L029_debt_payoff", "640x360")
T = film.ctx.T
H = [(2, "started"), (2, "trunk"), (3, "invoice"), (3, "thirty"), (4, "short"), (5, "doubled"), (6, "supplier"), (6, "bank"),
     (7, "broke"), (7, "trap"), (8, "Phil"), (9, "Can"), (9, "shoes"), (9, "cameras"), (10, "Onitsuka"), (10, "western"),
     (11, "Blue"), (12, "Bill"), (13, "January"), (13, "five"), (14, "telling"), (14, "trunk"), (15, "thirteen"), (15, "eight"),
     (15, "six dollars"), (16, "twenty"), (16, "half"), (17, "side"), (17, "accounting"), (18, "one supplier"), (18, "problem")]
out = [(f"{i}:{w}", round(T.W(i, w), 2)) for i, w in H]
json.dump(out, open("/tmp/claude-0/s/304593061043/scratchpad/L029/hits.json", "w"))
print(out)
