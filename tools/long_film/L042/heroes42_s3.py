"""Stage 3: hero / typed of lines 55-79 (chapters IV-V) of films/L042_india_salary/script.json, as chapters/ch04.py and
ch05.py build them (stage 1's PLAN notes replaced). The typed strings are built from facts.py (the same constants the
chapters draw). Asserts id / text / spoken / gap_after of ALL lines unchanged against the voiced copy
(scratchpad/L042/script_voiced.json, or tools/long_film/L042/script_voiced.json). Lines outside 55-79 are not touched. The
quote on the RECREATION card (line 72) is described, not copied; labels lit only AFTER a line (because that line says the
words) are listed under the next line (DIFFERENT JOBS, PLACES, HOURS -> 60; CODE ON WAGES -> 66; the measure -> 72; the tax
years -> 76). Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L042_india_salary"""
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
H = {
 55: ("4A: 1F's two grids come back (cities 48, villages 14 in 100 salaried), each lit as its place is named; two bars on ONE "
      "scale from ₹0: ₹26,247 lands on 'twenty-six', ₹17,841 on 'seventeen'",
      J([F.S4A_HEAD, F.S4A_SUB] + [r_[0] + " " + r_[2] for r_ in F.S4A_ROWS] + list(F.S4A_GRID)
        + [s_ for _v, s_ in F.S4A_TICKS] + [F.S4A_GRID_NOTE, F.S4A_SRC])),
 56: ("4A: one copy of the villages bar laid along the cities bar (+ a dashed remainder); ≈ 1.5× on 'half' (COMPUTED)",
      J([F.S4A_RATIO] + list(F.S4A_RATIO_SUB))),
 57: ("4B: 2B's nine job-group bars come back small (one scale from ₹0); four copies of the lowest bar along the highest; "
      "≈ 4.1× on 'four' (COMPUTED)",
      J([F.S4B_HEAD, F.S4B_SUB] + [F.S2B_ROWS[0][0] + " " + F.S2B_ROWS[0][2], F.S2B_ROWS[-1][0] + " " + F.S2B_ROWS[-1][2]]
        + [F.S4B_RATIO] + list(F.S4B_RATIO_SUB) + [F.S4B_SRC])),
 58: ("4C (revealing move: arrives CLOSE on the earnings): a woman and a man painted as station-sign figures (same colour, "
      "same size); bars on one scale from ₹0: ₹18,353 on 'eighteen', ₹24,217 on 'twenty-four'",
      J([F.S4C_HEAD, F.S4C_SUB] + [r_[0] + " " + r_[2] for r_ in F.S4C_ROWS])),
 59: ("4C: the men's bar beyond the women's hatched; ≈ ₹76 PER ₹100 on 'seventy-six' (COMPUTED); GROUP AVERAGES on 'group'; "
      "three small pictures (job groups, places, a clock) on 'jobs', 'places', 'hours'",
      J([F.S4C_RATIO] + list(F.S4C_RATIO_SUB) + [F.S4C_GROUP])),
 60: ("4C: the camera pulls back to reveal the hours: two station clocks sweep, two rows of hour cells fill (42.9 / 50.8); "
      "+7.9 HOURS on 'eight'; PER HOUR ≈ ₹90 PER ₹100 on 'ten' (COMPUTED, rough)",
      J([F.S4C_DIFF, F.S4C_HOURS_HEAD] + [h_[2] for h_ in F.S4C_HOURS] + [F.S4C_MORE, F.S4C_PERHOUR_HEAD, F.S4C_PERHOUR]
        + list(F.S4C_PERHOUR_SUB) + [F.S4C_CELL])),
 61: ("4C: NOT 'EQUAL WORK, LESS PAY' painted on 'not' (group averages across different jobs, places and hours)", F.S4C_NOT),
 62: ("4D: three 100-cell squares (non-farm salaried employees, 2025); the first paints in and 58.2% lands on 'fifty-eight'",
      J([F.S4D_HEAD, F.S4D_SUB, F.S4D_SQ[0][0], F.S4D_VAL[0], F.S4D_SRC])),
 63: ("4D: 47.3% on 'forty-seven' (no paid leave), 51.7% on 'fifty-one' (no social security)",
      J([F.S4D_SQ[1][0], F.S4D_VAL[1], F.S4D_SQ[2][0], F.S4D_VAL[2], F.S4D_SS_NOTE])),
 64: ("4E: a generic appointment letter (ILLUSTRATION) slides out of its envelope on 'appointment'; the 21 NOV 2025 plate on "
      "'twenty-first'", J([F.S4E_HEAD, F.S4E_LETTER, F.S4E_LETTER_NOTE, F.S4E_PLATES[0]] + list(F.S4E_ROW1))),
 65: ("4E: THE FLOOR WAGE on 'floor'; the 8 MAY 2026 plate on 'later' (the method, no amount)",
      J([F.S4E_FLOOR_HEAD, F.S4E_PLATES[1], F.S4E_FLOOR[1], F.S4E_FLOOR[2], F.S4E_FLOOR[0]])),
 66: ("4E: THE EARLIER FLOOR; ₹176 A DAY on 'seventy-six' with NON-STATUTORY · AS STATED MARCH 2021, boxed on 'advisory'",
      J([F.S4E_CODES, F.S4E_PLATES[2], F.S4E_OLD_HEAD, F.S4E_OLD[0], F.S4E_OLD[1], F.S4E_OLD_SUB])),
 67: ("4F: the chapter in four lines; the platform's convex mirror shows a generic tax return on 'mirror'; NEXT and the "
      "yellow arrow out LEFT; then the turn: U4, over the footbridge to J5",
      J([F.S4F_HEAD] + [n_ + " " + v_ for n_, v_ in F.S4F_RECAP] + [F.S4F_NOTE, F.S4F_MIRROR, F.S4F_NEXT,
                                                                    "(U4) " + " / ".join(F.PAYOFF[4])])),
 68: ("5A: a crowd of 100 pale painted workers and an EMPTY queue lane marked TAX RETURNS; MOST NEVER FILE on 'never' (no "
      "share computed)", J([F.S5A_HEAD, F.S5A_GRID, F.S5A_MOST] + list(F.S5A_NOTE) + [F.S5A_LANE])),
 69: ("5B: a teak booking window; the AY 2021-22 returns roll out as a slip stack and 6.37 CRORE lands on 'six point three "
      "seven'", J([F.S5B_HEAD, F.S5B_SUB, F.S5B_WINDOW, F.S5B_ROWS[1][0], F.S5B_ROWS[1][2]])),
 70: ("5B: the AY 2013-14 stack (3.36 crore) rolls out; ≈ +90% on 'ninety' (COMPUTED)",
      J([F.S5B_ROWS[0][0], F.S5B_ROWS[0][2], F.S5B_UP, F.S5B_UP_SUB])),
 71: ("5B: the first 3.47 crore of the slips tint yellow on 'half'; 3.47 CRORE on 'three point four seven'",
      J([F.S5B_PART, F.S5B_PART_LAB, F.S5B_PART_PCT, F.S5B_REST])),
 72: ("5B: the department's caveat on a RECREATION card (its own words), marked on 'taxable' and 'filing'",
      J(list(F.S5B_MEASURE) + [F.S5B_CARD_HEAD, "[the department's note on the ₹5 lakh range]", F.RECREATION])),
 73: ("5C (arrives CLOSE on a generic return, ILLUSTRATION): the total row boxed on 'declared'; ≈ ₹7 LAKH on 'seven'; FILERS "
      "ONLY stamped on 'filers'",
      J([F.S5C_HEAD, F.S5C_SUB, F.S5C_FORM, F.S5C_AVG[0], F.S5C_AVG[1]] + list(F.S5C_AVG_NOTE2) + [F.S5C_STAMP])),
 74: ("5C: pulls back to a tall rupee scale from ₹0: the average near the bottom, the scale draws up to a yellow line; "
      "OVER 2.16 LAKH on 'two point', ₹1 CRORE on 'crore'",
      J(list(F.S5C_SCALE) + [F.S5C_SCALE_AVG, F.S5C_SCALE_TOP, F.S5C_TOP_HEAD] + list(F.S5C_TOP) + list(F.S5C_TOP_LAB)
        + [F.S5C_TOP_SRC, F.S5C_TOP_NOTE])),
 75: ("5D: the salaried average's bar (₹22,699 a month) on one scale from ₹0; on 'line' a yellow line is painted "
      "across the platform far to the right: the nil-tax limit",
      J([F.S5D_HEAD, F.S5D_SUB, F.S5D_ROWS[0][0], F.S5D_ROWS[0][2], F.SRC_PLFS, F.S5D_LINE, F.S5D_SRC.split(" · EARNINGS")[0]])),
 76: ("5D: the date painted (as line 75 ends); ₹12 LAKH / A YEAR on 'twelve'",
      J([F.S5D_DATE, F.S5D_YEAR[0], F.S5D_YEAR[1], F.S5D_ROWS[1][0], F.S5D_SAL])),
 77: ("5D: the limit's bar (a month) rolls out to the line, ₹1,00,000 on 'one lakh'; four copies of the ₹22,699 bar along it; "
      "≈ 4.4× on 'four' (COMPUTED; earnings vs taxable income)",
      J([F.S5D_ROWS[1][2], F.S5D_DIV, F.S5D_RATIO] + list(F.S5D_RATIO_SUB) + [s_ for _v, s_ in F.S5D_TICKS])),
 78: ("5E: the platform mirror shows a stack of returns (glint on 'mirrors'); the 100 workers, pale; ≠ on 'not'",
      J([F.S5E_HEAD, F.S5E_MIRROR, F.S5E_GRID, F.S5E_NOTE])),
 79: ("5F: the chapter in three lines; an empty rack with five numbered slots, a '?' in each lit on 'honestly'; NEXT and the "
      "yellow arrow out RIGHT; then the turn: U5, over the footbridge to J6",
      J([F.S5F_HEAD] + list(F.S5F_RECAP) + [F.S5F_RACK, F.S5F_NEXT, "(U5) " + " / ".join(F.PAYOFF_OVERRIDE[5])])),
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
assert n == len(H) == 25 and len(rl) == 95
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print("hero / typed written for lines 55-79:", n)
