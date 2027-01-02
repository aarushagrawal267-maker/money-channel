"""Stage 3: the landing moments of chapters IV-V (before / after each figure's word) for frames.py, relative to a draft's start.
python3 landings45_s3.py PROJECT CH T0  -> prints 'times labels' (two lines) for frames.py"""
import io, contextlib, sys, pathlib
sys.path.insert(0, "/home/user/money-channel/.claude/skills/cinematic-film/scripts")
sys.path.insert(0, "/home/user/money-channel/films/_kit")
from engine import Doc
import kit
proj, ch, t0 = pathlib.Path(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
with contextlib.redirect_stderr(io.StringIO()):
    doc = Doc(proj)
    T = kit.Timing(doc)
W, E = T.W, T.E
IV = [("$43,898", W(48, "forty-three")), ("6.36%", W(49, "six")), ("69.3", W(49, "sixty-nine")), ("35.5%", W(50, "thirty-five")),
      ("73+ hdr", W(50, "longer")), ("29.0%", W(51, "twenty-nine")), ("31.1%", W(51, "twenty-nine") + 1.0), ("19.1%", W(52, "five")),
      ("$1,000+", W(52, "thousand")), ("ILLUSTR", W(53, "illustration")), ("$1,038", W(54, "one")), ("$5,936", W(54, "five")),
      ("60 row", E(54) + 0.08), ("$735", W(55, "seven", 1)), ("$9,022", W(55, "nine")), ("$649", W(56, "six")),
      ("-$389", W(56, "three")), ("$10,609", W(57, "ten")), ("B +$4,673", W(57, "four") + 0.15), ("smaller", W(58, "smaller")),
      ("bigger", W(58, "bigger")), ("cushions", W(59, "owed")), ("SHORTFALL", W(60, "shortfall")), ("roll", W(60, "roll") + 0.6)]
V = [("TRANSP", W(62, "transportation") + 0.5), ("16.5%", W(62, "sixteen")), ("$13,492", W(63, "thirteen")), ("$1,124", W(63, "one")),
     ("#2", W(63, "second")), ("1.9", W(64, "one")), ("$12,863", W(65, "Triple")), ("95%", W(65, "about")), ("3 YRS", W(67, "three")),
     ("$64,315", W(68, "sixty-four")), ("$55,401", W(69, "fifty-five")), ("-$9,312", W(69, "nine")), ("+$396", W(69, "three", 1)),
     ("x1.5 grow", W(70, "fifty") + 0.3), ("$59,800", W(70, "fifty") + 0.6), ("HALF", W(70, "halves")), ("$64,199/LEVEL", W(70, "gone")),
     ("C tick", W(70, "gone") + 0.3)]
ts, labs = [], []
for lab, t in (IV if ch == 4 else V):
    for d, tag in ((-0.12, "before"), (0.22, "after")):
        ts.append(f"{t + d - t0:.2f}"); labs.append(f"{lab} {tag}")
print(",".join(ts)); print("|".join(labs))
