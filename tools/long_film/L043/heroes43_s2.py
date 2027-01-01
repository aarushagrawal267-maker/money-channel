"""Stage 2: hero / typed of lines 25-53 (chapters II-III) of films/L043_sip_explained/script.json, as chapters/ch02.py and
ch03.py build them (stage 1's PLAN notes replaced). The typed strings are built from facts.py (the same constants the
chapters draw). Asserts id / text / spoken / gap_after of ALL lines unchanged against the voiced copy
(scratchpad/L043/script_voiced.json, or tools/long_film/L043/script_voiced.json). Lines outside 25-53 are not touched. The
quotes on the RECREATION cards (lines 38-39 FINRA, line 52 AMFI) are described, not copied.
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
 25: ("2A (ILLUSTRATION · MADE-UP PRICES on every frame of 2A-2C): five chalked price slates (₹? until each price is said), "
      "five SAME ₹10,000 sacks drop in on 'ten thousand'; pour spots chalked under them",
      J([F.S2A_HEAD, F.S2A_TAG, F.S2A_SAME] + list(F.S2A_MONTHS) + list(F.S2A_PRICES) + [F.S2A_AXIS])),
 26: ("2A: each sack pours into a heap whose AREA is true to its units: 1,000 on 'thousand', ≈ 833 / ≈ 667 / 500 follow, "
      "400 on 'four'", J([f"{u} {F.S2A_UNIT_WORD}" for u in F.S2A_UNITS] + [F.S2A_HEAP_NOTE])),
 27: ("2A: a bracket under the five counts; 5 SACKS = ₹50,000 on 'fifty', 3,400 UNITS on 'three'", J([F.S2A_IN, F.S2A_TOTAL])),
 28: ("2A: a ₹ ruler from ₹0 with the five prices marked; the red chalk line AVERAGE COST ₹14.71 on 'fourteen', the white one "
      "AVERAGE PRICE ₹16.40 on 'sixteen'", J([" ".join(F.S2A_COST), F.S2A_COST_SUB[0], " ".join(F.S2A_PRICE),
                                             F.S2A_PRICE_SUB[0], F.COMPUTED])),
 29: ("2A: the two cheap heaps ringed vermilion on 'more' / 'cheap' (the method's name is never typed while it is said)",
      F.S2A_CHEAP),
 30: ("2B: the same five columns; on 'backwards' the heaps drain and the slates glide along arcs into reverse order, the heaps "
      "re-form (₹25 in month 1 ... ₹10 in month 5); the bin fills with five bands of jute (₹50,000 put in)",
      J([F.S2B_HEAD] + list(F.S2B_PRICES))),
 31: ("2B: STILL 3,400 UNITS on 'three'; AVERAGE COST ₹14.71 · UNCHANGED on 'cost'", J([F.S2B_TOTAL, F.S2B_COST])),
 32: ("2B: the ₹10 slate ringed on 'ten'; on 'worth' the jute drains into a hatched empty band: WORTH ₹34,000 on 'thirty-four'; "
      "the red chalk line at ₹50,000 on 'fifty'", J([" ".join(F.S2B_WORTH), F.S2B_WORTH_SUB, F.S2B_PUT, F.S2B_SHORT,
                                                     F.S2B_SHORT_SUB])),
 33: ("2C: two bins on one scale (₹85,000 above the red line, ₹34,000 with the hatched loss below it); ANSWER B: a NEW small slate "
      "with a vermilion tick on 'costs'", J([F.S2C_HEAD, F.S2C_NOTE] + [J(b) for b in F.S2C_BINS] + list(F.S2C_B))),
 34: ("2D (PAST · SRC_TRI · RESCALED on every frame; the chapter's revealing move): the camera arrives pushed in on Jan 2008; "
      "the first heap pours on 'first', 1,000 UNITS on 'thousand'",
      J([F.S2D_HEAD, F.S2D_RESCALE, F.S2D_PAST, F.S2D_SRC] + list(F.S2D_FIRST))),
 35: ("2D: the camera pulls back on 'Eleven' while the 2008 heaps pour (UNITS_2008); the Dec 2008 heap ringed, ≈ 2,270 UNITS on "
      "'two'; the 2009 heaps follow", J([F.S2D_LATER] + list(F.S2D_MOST) + [F.S2D_NOTE])),
 36: ("2E (PAST · SRC_TRI on every frame): all 319 past 12-month windows as chalk tally marks in a calendar (row = start year)",
      J([F.S2E_HEAD] + list(F.S2E_SUB) + [F.S2E_NOTE] + list(F.S2E_LEG) + [F.S2E_PAST, F.S2E_SRC])),
 37: ("2E: from 'hand' a sweep lights the 223 lump-sum windows vermilion; 223 OF 319 and ≈ 7 IN 10 on 'seven', with its "
      "condition", J([F.S2E_COUNT, F.S2E_SHARE] + list(F.S2E_COND) + [F.S2E_CASH6])),
 38: ("2F: FINRA's words on a RECREATION card (19 May 2026), marked on 'lower'",
      J([F.S2F_HEAD, F.S2F_CARD_HEAD, "[FINRA's sentence on spreading out]", F.S2F_CARD_FOOT])),
 39: ("2F: the card's flip-side quote marked on 'earned'; PAY ARRIVES MONTH BY MONTH; twelve sacks drop in on 'salary' (1C's "
      "twelve); NO LUMP SUM IN HAND on 'comparison'", J(["[FINRA's sentence on money invested as it is earned]"]
                                                          + list(F.S2F_SALARY))),
 40: ("2F: NEXT and the vermilion arrow out LEFT; then the turn: U2, over the cross-aisle to J3",
      J([F.S2F_NEXT, "(U2) " + " / ".join(F.PAYOFF[2])])),
 41: ("3A (ILLUSTRATION on every frame of III): AMFI's formula on a slate, lit on 'calculator' / 'method'",
      J([F.S3A_HEAD, F.ILLUS] + list(F.S3A_FORM) + [F.S3A_SRC])),
 42: ("3A: 120 sacks drop in a year a row from 'Ten years'; the 10-year bin: ₹12 LAKH PUT IN on 'twelve', ₹20.7 LAKH on 'twenty'",
      J([F.S3A_SACKS, F.S3A_IN, F.S3A_VAL, F.S3A_YRS])),
 43: ("3B: three bins on one scale from ₹0; the 20-year bin fills, ₹76.6 LAKH on 'seventy-six'",
      J([F.S3B_HEAD, F.S3B_SCALE] + list(F.S3B_LEGEND) + [b[1] + " " + b[3] for b in F.S3B_BINS] + [F.S3B_BINS[1][2]])),
 44: ("3B: on 'Thirty' the 30-year bin fills and runs off the top; the camera climbs it (the chapter's revealing move); "
      "₹2.28 CRORE on 'two'; 3× THE YEARS on 'Three', 11× THE MONEY on 'eleven'",
      J([F.S3B_BINS[2][2], F.S3B_X3, F.S3B_X11] + list(F.S3B_X_SUB))),
 45: ("3B (the camera at the top): a dashed line at the 20-year level; a bracket on the last ten years: +₹1.51 CRORE on 'more'",
      J(list(F.S3B_ADD))),
 46: ("3C: bins lying along the aisle on the same scale: AGE 30–60 fills on 'thirty', ₹2.28 CRORE on 'two'",
      J([F.S3C_HEAD] + list(F.S3C_ROWS[0][1:]))),
 47: ("3C: AGE 35–60 on 'thirty-five', ₹1.34 CRORE on 'one'; AGE 40–60 on 'forty', ₹76.6 LAKH on 'seventy-six'",
      J(list(F.S3C_ROWS[1][1:]) + list(F.S3C_ROWS[2][1:]))),
 48: ("3C: a dashed outline stretches the 40-60 bin to the 30-60 bin's length: ₹29,768 A MONTH on 'thirty'",
      J(list(F.S3C_CATCH))),
 49: ("3D: twenty sacks, one a year, each 5% bigger in area, drop in from 'five'; +5% A YEAR lit",
      J([F.S3D_HEAD, F.S3D_FIRST, F.S3D_LAST, F.S3D_NOTE, F.S3D_STEP[0]])),
 50: ("3D: the step-up bin beside the flat one: ₹39.7 LAKH IN on 'thirty-nine', ₹1.08 CRORE on 'one'",
      J(list(F.S3D_FLAT) + list(F.S3D_STEP[1:]) + [F.S3D_YRS])),
 51: ("3E: the 20-year bin at 10% with faint dashed marks at the 8% and 12% levels on 'eight' / 'twelve' (no rupee figure for "
      "either)", J([F.S3E_HEAD] + list(F.S3E_MAIN) + [g[1] for g in F.S3E_GHOST] + [F.S3E_NOTE])),
 52: ("3E: AMFI's calculator disclaimer on a RECREATION card, marked on 'fixed'",
      J([F.S3E_CARD_HEAD, "[AMFI's calculator disclaimer]", F.S3E_CARD_FOOT])),
 53: ("3F: ten equal heaps (the assumed steady years) struck through on 'nobody'; NEXT and the arrow out RIGHT; then the turn: "
      "U3, over the cross-aisle to J4", J([F.S3F_HEAD, F.S3F_ROW, F.S3F_REAL, F.S3F_NEXT, "(U3) " + " / ".join(F.PAYOFF[3])])),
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
assert n == len(H) == 29 and len(rl) == 96
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print("hero / typed written for lines 25-53:", n)
