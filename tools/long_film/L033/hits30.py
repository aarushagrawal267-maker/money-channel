"""Times of chapter 1's hit words (kit.Timing over audio/words.json) -> a frames.py call string."""
import io, contextlib, sys, json, pathlib
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts")); sys.path.insert(0, str(ROOT / "films/_kit"))
import render, kit
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(ROOT / "films/L030_upi", "640x360")
T = kit.Timing(doc)
H = [(0, None, 0.0), (1, "nine thousand", 0.3), (2, "one system", 0.6), (2, "U-P-I", 0.3), (3, "free", 0.4),
     (4, "thirteen", 0.5), (5, "eighty-eight", 1.6), (6, "six hundred", 0.4), (8, "works", 0.3), (8, "crack", 0.3),
     (9, "bill", 0.5), (10, "Ten", 1.3), (11, "nine", 0.8), (12, "six point", 0.3), (12, "fourteen", 0.4),
     (13, "batches", 0.4), (14, "twenty-two", 0.3), (15, "six and", 1.0), (16, "N-P-C-I", 0.5), (17, "connect", 0.7),
     (17, "every bank", 0.6), (17, "trickle", 0.6), ("U1", None, 0.9), ("J2", None, -0.2)]
ts, labs = [], []
for (i, w, d) in H:
    if i == 0:
        t = 0.0; lab = "frame 0"
    elif i == "U1":
        t = T.E(17) + d; lab = "U1 payoff"
    elif i == "J2":
        t = T.L(18) + d; lab = "J2"
    else:
        t = T.W(i, w) + d; lab = f"{i}:{w}+{d}"
    ts.append(round(t, 2)); labs.append(f"{lab} {t:.2f}")
print(",".join(map(str, ts)))
print("|".join(labs))
