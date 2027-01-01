"""Stage 3: hero / typed of lines 54-77 (chapters IV-V) of films/L043_sip_explained/script.json, as chapters/ch04.py and
ch05.py build them (stage 1's PLAN notes replaced). The typed strings are built from facts.py (the same constants the
chapters draw). Asserts id / text / spoken / gap_after of ALL lines unchanged against the voiced copy
(scratchpad/L043/script_voiced.json, or tools/long_film/L043/script_voiced.json). Lines outside 54-77 are not touched.
Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L043_sip_explained"""
import json
import pathlib
import sys

FILM = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L043_sip_explained")
P = FILM / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L043/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
sys.path.insert(0, str(FILM))
import facts as F  # noqa: E402

J = " · ".join
H = {
 54: ("4A (PAST · INDEX, NOT A FUND · BEFORE COSTS AND TAX · COMPUTED and the source on every frame of IV): 211 wheat grains "
      "drop into a unit histogram in start order (1-point bins of XIRR, 0% .. 24%, true scale); 211 on 'eleven'",
      J([F.S4A_HEAD, F.S4A_SUB, F.S4A_COUNT + " " + F.S4A_COUNT_SUB, F.S4A_AXIS, F.PAST, F.SRC_TRI])),
 55: ("4A: a vermilion chalk line at 0%: NONE LOST on 'lost'; a dashed line at the median: MEDIAN 13.5% on 'thirteen'",
      J(list(F.S4A_NONE) + [F.S4A_MEDIAN])),
 56: ("4A: the 5 grains under 8% turn vermilion on 'five', the 8% line and 5 UNDER 8% on 'eight'; a slate of their end dates "
      "lit as the voice reaches 'the dates'; the best grain ringed as the camera leaves",
      J([F.S4A_LOW, F.S4A_DATES_HEAD] + list(F.S4A_DATES) + [F.S4A_DATES_5TH])),
 57: ("4B: the index's month-end closes Jan 2000 - Sep 2010 (the fall before the start pale); the window's path chalked point by "
      "point from 'October'; 23.2% A YEAR on 'twenty-three' (1A's ₹12 lakh -> ₹40.8 lakh)",
      J([F.S4B_HEAD, F.S4B_WIN, F.S4B_PRE_NOTE, F.S4B_AXIS] + list(F.S4B_ENDS) + [F.S4B_XIRR] + list(F.S4B_VAL))),
 58: ("4C: 24 month-end bins (money put in = jute, the part lost = hatched, the value above it = wheat) fill month by month; the "
      "camera arrives on 2008; ₹1 LAKH PUT IN on 'one', ≈ ₹62,000 on 'sixty-two' (the Oct 2008 bin ringed); the index's fall "
      "on 'peak'", J([F.S4C_HEAD] + list(F.S4C_FALL) + list(F.S4C_TEN))),
 59: ("4C: the chapter's revealing move: the camera glides into 2009 on 'After two years'; +31% on 'thirty-one' (the Dec 2009 "
      "bin ringed); TEN YEARS: 12.7% A YEAR on 'twelve'", J(list(F.S4C_24) + list(F.S4C_10Y[:2]) + [F.S4C_NOTE])),
 60: ("4D: the index's month-end closes Apr 2010 - Dec 2019 chalked from 'April'; the saver's pot fills to its 28 Feb 2020 value "
      "(COMPUTED)", J([F.S4D_HEAD, F.S4D_WIN, F.S4D_POT_HEAD] + list(F.S4D_POT[0]) + [F.S4D_PUT] + list(F.S4D_POT_NOTE))),
 61: ("4D: the crash chalked vermilion from 'fourteenth' (14 Jan, 31 Jan, 28 Feb, 23 Mar, 31 Mar 2020); −38% on 'thirty-eight'; "
      "the pot collapses to ₹15.2 lakh", J([d + " " + v for d, v in F.S4D_DAYS] + [F.S4D_FALL] + list(F.S4D_POT[1]))),
 62: ("4D: two bars on one scale from 0: the saver's 4.6% a year (nominal) and prices ≈ 5.9% a year (CPI, COMPUTED)",
      J(list(F.S4D_CPI) + [F.SRC_CPI])),
 63: ("4D: ANSWER A: a NEW slate with the question from 1B and a vermilion tick on 'nothing'", J(list(F.S4D_A))),
 64: ("4E: twelve sacks drop into APR 2020 - MAR 2021 slots on 'Twelve'; the pot lifts: ₹27.8 LAKH on 'twenty-seven', PUT IN: "
      "₹13.2 LAKH (the red line) on 'thirteen'", J([F.S4E_HEAD, F.S4E_SUB, F.S4E_RANGE, F.S4E_FROM, F.S4E_DATE, F.S4E_VAL,
                                                   F.S4E_XIRR, F.S4E_IN])),
 65: ("4F: 271 thin bars, one per five-year window by start month; the one below 0% lit vermilion on 'one', ringed on 'lose'",
      J([F.S4F_HEAD, F.S4F_SUB] + list(F.S4F_ONE))),
 66: ("4F: BEFORE COSTS AND TAX underlined on 'costs'; NEXT and the arrow out LEFT; then the turn: U4, over the cross-aisle to J5",
      J([F.S4F_NEXT, "(U4) " + " / ".join(F.PAYOFF[4])])),
 67: ("5A: a staircase of timber blocks (the 2026 caps) beside dashed outlines (the 2018 caps), on one % scale from 0; THESE ARE "
      "MAXIMUMS lit on 'caps'", J([F.S5A_HEAD, F.S5A_MAX] + list(F.S5A_SRC) + list(F.S5A_OLD) + [F.S5A_UNIT])),
 68: ("5A: 2.10% on 'two', FIRST ₹500 on 'first', the middle caps on 'steps', 0.95% on 'zero', ABOVE ₹50,000 on 'fifty'",
      J(["BER = BASE EXPENSE RATIO", F.S5A_VAL(F.S5A_STEPS[0][1]), F.S5A_VAL(F.S5A_LAST[1])] + list(F.S5A_RAMP[0]))),
 69: ("5A: vermilion '+' marks on every block; the slate lit as the voice names the costs on top; the exit-load cap on 'three'",
      J(list(F.S5A_TOP))),
 70: ("5B: SEBI's table as 8 pairs of chalk bars by fund size; the direct bars roll up on 'Direct'", J([F.S5B_HEAD] + list(F.S5B_SUB)
      + [F.S5B_SRC, F.S5B_DIRECT, F.S5B_AXIS])),
 71: ("5B: the regular bars roll up on 'regular'; the gap above the direct level turns vermilion; ≈ 0.9–1.1 POINTS A YEAR on "
      "'one'; SEBI's note on the commission, no judgement", J([F.S5B_KEY] + [F.S5B_GAPS(b[3]) for b in F.S5B_BANDS]
                                                               + list(F.S5B_NOTE) + [F.S5B_SERVICE])),
 72: ("5C: two ILLUSTRATION bins, 20 years of ₹10,000: ₹76.6 LAKH on 'seventy-six', ₹67.3 LAKH on 'sixty-seven'",
      J([F.S5C_HEAD] + list(F.S5C_ILLUS) + [F.S5C_SUB] + [" ".join(c) for c in F.S5C_ILL] + [F.S5C_IN] + list(F.S5C_ILL_GAP))),
 73: ("5C: the chapter's revealing move: the camera pushes in on the REAL path on 'real'; two bins pour to ₹89.5 lakh and leak "
      "the cost to ₹78.3 / ₹68.6 lakh; ₹9.7 LAKH on 'nine'; ANSWER C: a NEW slate with a vermilion tick",
      J(list(F.S5C_REAL_HEAD) + [F.S5C_UNTOUCHED] + [" ".join(c) for c in F.S5C_REAL] + [F.S5C_GAP] + list(F.S5C_C))),
 74: ("5D: the tax slate, chalked line by line: RATES SINCE 23 JUL 2024 on 'twenty-third', the Dec 2026 law on 'December'; "
      "the source line from the end of the line", J([F.S5D_HEAD, F.S5D_SUB, F.S5D_SINCE, F.S5D_LAW, F.S5D_BUDGET])),
 75: ("5D: ≤ 12 MONTHS: 20% on 'twenty'; LONGER: 12.5% on 'twelve'; the ILLUSTRATION slate (₹3 lakh long-term gain -> ₹21,875)",
      J([F.S5D_SHORT] + list(F.S5D_LONG) + list(F.S5D_SRC) + list(F.S5D_EX))),
 76: ("5E: the staircase again: its steps cut down on 'cut' (the 2018 caps struck), the 2026 caps chalked on 'April'; the tax "
      "dated again, ANY UNION BUDGET MAY REWRITE IT on 'Union'", J([F.S5E_HEAD, F.S5E_CUT, F.S5E_RAMP] + list(F.S5E_OLD_NOTE)
                                                                   + [F.S5E_TAX_HEAD, F.S5E_BUDGET])),
 77: ("5F: THE MATHS / THE COSTS / THE TAX ticked on their words; a sack marked '?' on 'investor'; NEXT and the arrow out RIGHT; "
      "then the turn: U5, over the cross-aisle to J6", J([F.S5F_HEAD] + list(F.S5F_ROWS) + [F.S5F_LAST, F.S5F_NEXT,
                                                                                            "(U5) " + " / ".join(F.PAYOFF[5])])),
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
assert n == len(H) == 24 and len(rl) == 96
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print("hero / typed written for lines 54-77:", n)
