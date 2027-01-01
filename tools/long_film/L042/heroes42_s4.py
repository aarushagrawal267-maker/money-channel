"""Stage 4: hero / typed of lines 80-95 (chapter VI and the finale) of films/L042_india_salary/script.json, as
chapters/ch06.py and chapters/finale.py build them (stage 1's PLAN notes replaced). The typed strings are built from facts.py (the same constants the
chapters draw). Asserts id / text / spoken / gap_after of ALL lines unchanged against the voiced copy
(scratchpad/L042/script_voiced.json, or tools/long_film/L042/script_voiced.json). Lines outside 80-95 are not touched.
Labels lit only AFTER a line (because that line says the words) are listed under the next line (NO WRITTEN CONTRACT -> 90;
the U6 payoff -> 92; the closing rows, from E(93) + 0.2 -> 94). Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L042_india_salary"""
import json
import pathlib
import sys

FILM = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L042_india_salary")
P = FILM / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L042/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
sys.path.insert(0, str(FILM))
import facts as F  # noqa: E402

J = " · ".join
Q = [f"{k + 1} {q}" for k, q in enumerate(F.S6_QS)]
H = {
 80: ("6A: 5 QUESTIONS · 3 HABITS with NOT ADVICE on 'advice'; 5F's teak rack, five numbered slots with a '?' in each; 1C's "
      "three lanes laid out empty; P01 (a market in India, CC BY 2.0) with its credit line",
      J([F.S6A_HEAD, F.S6A_NOT, F.UNIT, F.photo_label if hasattr(F, "photo_label") else "A MARKET IN INDIA",
         "PHOTO: SHANKAR S. · CC BY 2.0", F.S6A_SRC])),
 81: ("6A: ticket 1 WHOSE? slides into the rack on 'First'; the lanes fill on their words: 24 blue on 'Salaried', 56 "
      "terracotta on 'self-employed', 20 green on 'casual' (1 figure = 1 in 100 workers)",
      J([Q[0]] + list(F.S6A_LANES) + [str(F.PER100[k]) for k in ("sal", "se", "cas")])),
 82: ("6A: the salaried lane boxed on 'salaried'; 23.6% OF WORKERS lands on 'four'", J([F.S6A_SAL, F.S6A_SAL_SUB])),
 83: ("6B: ticket 2 WHICH MEASURE? on 'Second'; 1D's month page, 30-day strip and cash tin, day sheet fill in their world's "
      "colour on 'month's', 'thirty', 'single', each with its unit and chapter I's average; '≠' between them",
      J([Q[1], F.S6B_HEAD] + [F.WORLDS[k] for k in ("sal", "se", "cas")] + [F.MEASURE[k] + " " + F.FIG[k] for k in ("sal", "se", "cas")]
        + [F.S6B_NOTE, F.D_AVG + " · " + F.S6B_SRC])),
 84: ("6C: ticket 3 AVERAGE OR MEDIAN? on 'Third'; 2D's queue of 100 adults: no. 90 ringed and the AVERAGE bar on 'average', "
      "no. 50 and the MEDIAN bar on 'median'; two copies of the median bar along the average bar, MORE THAN 2× on 'twice'",
      J([Q[2], F.S6C_HEAD, F.S2D_ENDS[0], F.S2D_ENDS[3], F.S2D_MEDIAN_TAG, F.S2D_AVG_TAG] + [b_[0] + " " + b_[2] for b_ in F.S2D_BARS]
        + [F.S6C_TWICE, F.S6C_TWICE_SUB, F.WIL_TAG, F.S2D_AXIS, F.S2D_SRC])),
 85: ("6D: ticket 4 WHOSE NUMBERS? on 'Fourth'; three manila labels lit on 'official', 'research', 'tax'; the platform mirror "
      "shows a generic return (glint on 'tax'); MOST NEVER FILE on 'never'",
      J([Q[3], F.S6D_HEAD] + [J(s_) for s_ in F.S6D_SRCS] + [F.S5A_MOST, F.S6D_SRC])),
 86: ("6D: ticket 5 WHICH YEAR? on 'Fifth'; 3B's pay and price lines, small (2025 dashed); AS PAID +11.1% on 'before', AFTER "
      "PRICES: REAL +0.2% on 'after'",
      J([Q[4]] + list(F.S6D_NOTE) + [F.S6D_Q5, F.S3B_PAY, F.S3B_CPI, F.S6D_BEFORE, F.S6D_AFTER, F.S6D_SPAN, F.S6D_NEW])),
 87: ("6E: the enamel habit board (habit 1 lit on 'Comparing'); SAME JOB · SAME PLACE with IV's two ratios; a generic "
      "newspaper struck on 'not'; ONE HEADLINE AVERAGE MIXES BOTH on 'headline'",
      J([F.S6_BOARD] + list(F.S6_HABITS) + [F.S6E_LIKE] + [n_ + " " + r_ for n_, r_ in F.S6E_MOVES] + [F.S4F_NOTE, F.S6E_HEADLINE])),
 88: ("6E: habit 2 lit on 'Counting'; PAY = ₹ + PAPERWORK; 4D's three 100-cell squares named on their words (CONTRACT, PAID "
      "LEAVE, SOCIAL SECURITY: share without), the last two filled with their shares",
      J([F.S6E_PAY, F.S6E_SQ_HEAD] + list(F.S6E_SQ) + [F.S6E_SQ_SUB, F.S6E_SQ_VAL[1], F.S6E_SQ_VAL[2], F.S6E_SRC])),
 89: ("6E: the contract square boxed and painted in; 58.2% lands on 'half' (non-farm salaried employees, 2025)",
      J([F.S6E_FIG, F.S6E_SQ_HEAD.split(" · ", 1)[1]])),
 90: ("6F: habit 3 lit on 'checking'; 3C's three bars: the price part of 2022's pay at 2025 prices hatched on 'consumer', "
      "₹21,889 on 'index'", J([F.S6E_FIG_LAB, F.S6F_HEAD] + [r_[0] + " " + r_[1] for r_ in F.S6F_ROWS] + list(F.S6F_PARTS)
                             + [F.S6F_NOTE])),
 91: ("6F: the guide at 2022's pay in 2025 prices drawn on 'raise'; A SMALLER RAISE (ILLUSTRATION) falls short of it; "
      "SHORT OF THIS LINE: REAL PAY FALLS on 'fall'", J(list(F.S6F_GHOST) + [F.S6F_LINE])),
 92: ("6F: F.EDUCATION in the world on 'learning'; HOW THE SURVEY COUNTS, three lines ticked on 'self-reported', 'sampled', "
      "'dated'; the yellow arrow out LEFT; then U6 and the lift-off to the whole station",
      J([F.EDUCATION, F.S6F_DATA_HEAD] + list(F.S6F_DATA) + ["(U6) " + " / ".join(F.PAYOFF_OVERRIDE[6])])),
 93: ("finale: chapter I's hundred above the whole station; the first 24 fill blue on 'Twenty-two', 24 · ₹22,699 lands, / "
      "MONTH on 'month'; 1A ringed in the world on 'true'; a bracket beside the 24 on 'four'",
      J([F.S7_HEAD, f"{F.S7_ROWS[0][1]} {F.S7_ROWS[0][2]} {F.S7_ROWS[0][3]}"])),
 94: ("finale: 56 fill terracotta, 56 · ₹14,861 on 'fourteen', GROSS / 30 DAYS on 'gross'; 20 fill green, 20 · ₹453 on 'four "
      "hundred', / DAY WORKED on 'day'; the closing rows under the station",
      J([f"{r_[1]} {r_[2]} {r_[3]}" for r_ in F.S7_ROWS[1:]] + list(F.END_ROWS))),
 95: ("finale: a wave over the hundred on 'hundred'; the three rows flash on 'three'; NO SUM · NO SINGLE FIGURE on 'never' "
      "(end screen: the right 40 % plain dark)", F.S7_NOSUM),
}
doc = json.loads(P.read_text())
ref = json.loads(V.read_text())
rl = {l["id"]: l for t in ref["takes"] for l in t["lines"]}
n = 0
for t in doc["takes"]:
    for l in t["lines"]:
        r = rl[l["id"]]
        assert (l["id"], l["text"], l["spoken"], l["gap_after"]) == (r["id"], r["text"], r["spoken"], r["gap_after"]), l["id"]
        if l["id"] in H:
            l["hero"], l["typed"] = H[l["id"]]
            n += 1
assert n == len(H) == 16 and len(rl) == 95
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print("hero / typed written for lines 80-95:", n)
