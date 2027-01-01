"""Stage 2: hero / typed of lines 27-51 (chapters II-III) of films/L041_home_loan/script.json, as chapters/ch02.py and
ch03.py build them (stage 1's PLAN notes replaced). The typed strings are built from facts.py (the same constants the
chapters draw). Asserts id / text / spoken / gap_after of ALL lines unchanged against the voiced copy
(scratchpad/L041/script_voiced.json, or tools/long_film/L041/script_voiced.json). Lines outside 27-51 are not touched. The
quote on 3B's RECREATION card is described, not copied (make_beats flags a typed phrase that is also spoken).
Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L041_home_loan"""
import json
import pathlib
import sys

FILM = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L041_home_loan")
P = FILM / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L041/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
sys.path.insert(0, str(FILM))
import facts as F  # noqa: E402

J = " · ".join
H = {
 27: ("2A: three rows: the unit tread (width = the EMI, to scale, '?' on it) and a stair laid as a row of flights in 30 empty "
      "slots; the stairs are set on 'twenty' / 'twenty-five' / 'thirty' (240 / 300 / 360 EMIs, two-tone)",
      J([F.S2A_HEAD, F.S2A_NOTE] + F.S2A_YEARS + F.S2A_COUNT + [F.UNIT_SHORT, F.TO_SCALE])),
 28: ("2A: the EMIs land on the treads on their words; the 25- and 30-year treads NARROW to scale (a dashed sliver each)",
      J(F.S2A_EMI)),
 29: ("2B: three red-oxide columns rise on ONE rupee scale (1 lakh = 11 px) as the interest lands on each word",
      J([F.S2B_HEAD, F.S2B_NOTE, F.SCALE_NOTE] + F.S2B_INT)),
 30: ("2B: push in on the EMI treads (20 vs 30 years): a sliver of tread lifts out (₹4,945 a month); pull back as the 30-year "
      "column's block above the 20-year line is bracketed (₹34.3 lakh more)",
      J([F.S2B_LESS_NOTE, F.S2B_LESS, F.S2B_LESS_SUB, F.S2B_MORE, F.S2B_MORE_SUB])),
 31: ("2C: three treads at 8% / 8.5% / 9% (widths to scale); the 8% tread narrows on 'forty-one' as ₹41,822 lands",
      J([F.S2C_HEAD, F.S2C_NOTE, F.S2C_RATES[0], F.S2C_EMI[0], F.S2C_RATES[1], F.S2C_EMI[1]])),
 32: ("2C: the 9% tread widens on 'forty-four' as ₹44,986 lands", J([F.S2C_RATES[2], F.S2C_EMI[2]])),
 33: ("2C: the 8% row edged green; the total at 8% lands on 'one crore' (COMPUTED; never 'nearly')",
      J([F.S2C_TOTAL, F.S2C_OVER, F.S2C_OVER_SUB])),
 34: ("2D: three floors of 20 terrazzo tiles laid out grey (a home's value); the heading lights on 'caps'",
      J([F.S2D_HEAD, F.S2D_SUB, F.S2D_TILE])),
 35: ("2D: the bands fill on their words ('thirty' 90%, 'seventy-five' 75%, 'eighty' 80% framed green); the dated source",
      J([b for pair in F.S2D_BANDS for b in pair if b] + F.S2D_CAPS + [F.S2D_SRC, F.S2D_SRC2])),
 36: ("2E: P02 (housing under construction, CC0) with its credit; 16 tiles turn white on 'fifty' (LOAN · 80%), the frame "
      "lights as HOME ≥ ₹62.5 LAKH lands on 'sixty-two'",
      J([F.S2E_PHOTO[0], F.S2E_PHOTO[1], F.S2E_HOME, F.S2E_LOAN[0], F.S2E_LOAN[1], F.S2E_CALC, F.S2D_SRC])),
 37: ("2E: the bottom row edged green on 'twelve' (OWN MONEY · 20%); two dashed tiles outside the frame on 'stamp'",
      J([F.S2E_OWN[0], F.S2E_OWN[1], F.S2E_STAMP, F.S2E_STAMP2])),
 38: ("2F: the unit tread starts to rock on 'stay'; green arrows up and down; NEXT on 'who' and the green arrow out LEFT; "
      "then the turn: U2, down the flight to J3",
      J([F.S2F_HEAD, F.S2F_RATE, F.ILLUSTRATION, F.S2F_UPDOWN, F.UNIT_SHORT, F.ASSUME_A, F.S2F_NEXT,
         "(U2) " + " / ".join(F.PAYOFF[2])])),
 39: ("3A: P01 (the RBI building, CC BY 4.0) with its credit; the heading lights on 'repo'; the rule's slip laid out pale",
      J([F.S3A_HEAD, F.S3A_PHOTO[0], F.S3A_PHOTO[1], F.S3A_RULE[0]])),
 40: ("3A: FROM 1 OCT 2019 on 'first'; the rule's slip lights on 'banks'; a green link from the building on 'link'; its limits",
      J([F.S3A_FROM] + list(F.S3A_RULE[1:]) + list(F.S3A_LIMITS))),
 41: ("3B: four benchmark slips: REPO RATE lit and marked on 'repo', the rest on 'benchmarks'",
      J([F.S3B_HEAD] + list(F.S3B_BENCH))),
 42: ("3B: a SPREAD piece drops onto the BENCHMARK tread on 'spread', bracketed YOUR RATE; SET AT SANCTION on 'sanctioned'",
      J([F.S3B_FORMULA] + list(F.S3B_PARTS) + [F.S3B_SPREAD])),
 43: ("3B: the RBI's reset sentence on a RECREATION card, marked on 'reset' and 'three'; 1C's month ring lights 3 of 12",
      J([F.S3B_CARD_HEAD, "[the RBI's reset sentence, 4 Sep 2019]", F.RECREATION, F.S3B_RING])),
 44: ("3C: arrives pushed in on the repo at 4% (from 0); the dated 4.40% step of 4 May 2022; pulls back as 6.5% lands; NO line "
      "between 4 May 2022 and 8 Feb 2023 (a labelled gap: the research holds no other steps)",
      J([F.S3C_HEAD, F.S3C_AXIS, F.S3C_REPO_A[0], F.S3C_REPO_A[1], F.S3C_REPO_STEP, F.S3C_NOT_SHOWN, F.S3C_REPO_B[0],
         F.S3C_REPO_B[1],
         "REPO: " + F.S3C_SRC[0] + " · SBI'S EBLR: " + F.S3C_SRC[1]] + [s for _d, s in F.S3C_XTICKS])),
 45: ("3C: a brace at the right edge between the 4.00 and 6.50 levels on 'two' (+2.5 POINTS); the 4 May 2022 - 8 Feb 2023 span "
      "as a bracket under the axis on 'nine' (9 MONTHS): measures, not a rate path",
      J([F.S3C_RISE, F.S3C_RISE_SUB, F.S3C_MONTHS])),
 46: ("3C: SBI's EBLR climbs in its dated jumps (SBI · EBLR HISTORY); +2.5 · THE SAME RISE on 'same'; 2.65 above (COMPUTED)",
      J([F.S3C_EBLR_A[0], F.S3C_EBLR_A[1], F.S3C_EBLR_B, F.S3C_EBLR_RISE + " · " + F.S3C_SAME, F.S3C_GAP])),
 47: ("3D: the unit tread (₹43,391, to scale) and 1F's stair (240 treads); the heading lights on 'step'",
      J([F.S3D_HEAD, F.S3D_NOTE, F.S3D_L1, F.S3D_L2, F.UNIT_SHORT])),
 48: ("3D: +25 BP on 'Twenty-five'; the tread widens by a green sliver on 'eight' (+₹794); OR 12.4 treads are added on 'year'",
      J([F.S3D_BP, F.S3D_EMI, F.S3E_A_MONTH, F.S3D_OR, F.S3D_MON])),
 49: ("3E: +50 BP: the tread widens on 'one thousand' (+₹1,595), or the stair grows on 'two' (+27.2 months)",
      J([F.S3E_HEAD, F.S3E_NOTE] + list(F.S3E_ROWS[0]))),
 50: ("3E: the other way: a cut; −50 BP on 'down': the tread narrows (a dashed sliver) and 20 treads lift out of the stair",
      J([F.S3E_CUT] + list(F.S3E_ROWS[1]))),
 51: ("3F: a wider tread and a longer stair; WHO CHOOSES? on 'who'; a NEW tied file C (still tied); NEXT on 'decides' and the "
      "green arrow out RIGHT; then the turn: U3, down the flight to J4",
      J([F.S3F_HEAD, F.S3F_EMI, F.S3F_TEN, F.S3F_Q] + list(F.LOOPS["C"]) + [F.S3F_NEXT,
                                                                           "(U3) " + " / ".join(F.PAYOFF_OVERRIDE[3])])),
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
assert n == len(H) == 25 and len(rl) == 94
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print("hero / typed written for lines 27-51:", n)
