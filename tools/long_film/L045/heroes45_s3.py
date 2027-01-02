"""Stage 3: hero / typed of lines 48-71 (chapters IV-V) of films/L045_car_true_cost/script.json, as chapters/ch04.py and
ch05.py build them (stage 1's PLAN notes replaced). The typed strings are built from facts.py (the constants the chapters draw).
Asserts id / text / spoken / gap_after of ALL lines unchanged against the voiced copy (scratchpad/L045/script_voiced.json, or
tools/long_film/L045/script_voiced.json). Lines outside 48-71 are not touched.
Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L045_car_true_cost"""
import json
import pathlib
import sys

FILM = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L045_car_true_cost")
P = FILM / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L045/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
sys.path.insert(0, str(FILM))
import facts as F  # noqa: E402

J = " · ".join
form = "".join(s if k == 1.0 else "^" + s for (s, k, _d) in F.S4A_FORM + F.S4A_FORM2)
H = {
 48: ("4A: Experian's average new loan on a long thermal loan slip (Q3 2026, released 3 Dec 2026); AMOUNT lands on 'forty-three'; "
      "the loan formula once, in marker on masking tape; a generic car",
      J([F.S4A_HEAD] + list(F.S4A_SLIP) + [" ".join(F.S4A_ROWS[0])])),
 49: ("4A: RATE 6.36% on 'six', TERM 69.3 MONTHS on 'sixty-nine'; the formula and what its letters stand for",
      J([" ".join(F.S4A_ROWS[1]), " ".join(F.S4A_ROWS[2]), F.S4A_FORM_HEAD, form] + list(F.S4A_FORM_KEY))),
 50: ("4B: three dated 100% stacked term tapes (Experian's buckets; never a line); Q3 2026 unrolls first, 35.5% on 'thirty-five'; "
      "the 73+ MONTHS column header on 'longer'", J([F.S4B_HEAD, F.S4B_ROW[2026], F.S4B_LONG_LABEL, F.S4B_LONG_FIG[2026], F.S4B_NOTE])),
 51: ("4B: Q3 2024 unrolls, 29.0% on 'twenty-nine'; Q3 2025 (31.1%, no word) follows",
      J([F.S4B_ROW[2024], F.S4B_LONG_FIG[2024], F.S4B_ROW[2025], F.S4B_LONG_FIG[2025]])),
 52: ("4C: a 10 x 10 grid of floor-tape tiles, 19.08 painted orange on 'one in five'; 19.1% on 'five'; the $1,000+ note on 'thousand'",
      J([F.S4C_HEAD, F.S4C_FIG, F.S4C_ONE_IN] + list(F.S4C_NOTE))),
 53: ("4D: the loan grid laid out (PER MONTH on the monthly tape measure; TOTAL INTEREST · WHOLE LOAN on a steel rule; four terms); "
      "the ILLUSTRATION stamp on 'illustration'; tag B waits with its question",
      J([F.S4D_HEAD, F.UNIT, F.S4D_INT_HEAD, F.S4D_ILL, F.S4D_SAME, F.S4D_DIFFER, F.S4D_NOFEES, F.S4D_B[0]])),
 54: ("4D: 48 MO: the payment tape lands $1,038 on 'one', the interest tape $5,936 on 'five'; then the 60-month row (no word): its "
      "payment copies the row above and SHRINKS to $856, its interest GROWS to $7,464",
      J([F.S4D_TERM_LABEL[48], F.S4D_PAY_FIG[48], F.S4D_INT_FIG[48], F.S4D_TERM_LABEL[60], F.S4D_PAY_FIG[60], F.S4D_INT_FIG[60]])),
 55: ("4D: 72 MO: the payment shrinks to $735 on 'seven' (2nd), the interest grows to $9,022 on 'nine'",
      J([F.S4D_TERM_LABEL[72], F.S4D_PAY_FIG[72], F.S4D_INT_FIG[72]])),
 56: ("4D: 84 MO: the payment shrinks to $649 on 'six'; a dashed line at $1,038 and a bracket, -$389 A MONTH · COMPUTED on 'three'",
      J([F.S4D_TERM_LABEL[84], F.S4D_PAY_FIG[84], F.S4D_DROP_TXT])),
 57: ("4D: the 84-month interest grows to $10,609 on 'ten'; its excess over 48 months boxed on 'four'; ANSWER B: tag B lit (INTEREST: "
      "+$4,673) with an orange tick", J([F.S4D_INT_FIG[84]] + list(F.S4D_B[1:]))),
 58: ("4D: the 84-month payment boxed on 'smaller', the 84-month interest on 'bigger'", J([F.S4D_TERM_LABEL[84], F.S4D_INT_HEAD])),
 59: ("4E: value vs loan balance at YEAR MARKS ONLY (ILLUSTRATION): value tapes on 'loses', owed (84 months) on 'long', the 48-month "
      "balance after; the cushions boxed on 'little' and written on 'owed'; the revealing push-in on the cushions",
      J([F.S4E_HEAD] + list(F.S4E_CUSHION_FIG.values()) + list(F.S4E_KEY) + list(F.S4E_NOTE) + [F.S4E_CUSHION_KEY])),
 60: ("4F: a schematic with no figure: the car rolls away on 'trade'; a dashed SHORTFALL? block on 'shortfall' rolls onto a NEXT LOAN "
      "tape on 'roll'; the next loan unrolls on 'next' as another car rolls in",
      J([F.S4F_HEAD, F.S4F_OWED, F.S4F_VALUE, F.S4F_SHORT, F.S4F_NEXTLOAN] + list(F.S4F_NOTE))),
 61: ("4F: NEXT and the arrow out LEFT", F.S4F_NEXT),
 62: ("5A: a 10 x 10 floor-tape grid of household spending (BLS 2025): transportation painted on 'transportation', 16.5% on "
      "'sixteen'; the other categories after 'spending'; the BLS receipt (consumer units)",
      J([F.S5A_HEAD] + [f"{n} {f}" for (n, _v), f in zip(F.S5A_CATS, F.S5A_CAT_FIG)] + [F.S5A_GRID])),
 63: ("5A: $13,492 A YEAR on 'thirteen', ≈ $1,124 A MONTH (COMPUTED) on 'one', #2 AFTER HOUSING on 'second'; the housing tiles "
      "ringed on 'housing'", J([F.S5A_YEAR, F.S5A_YEAR_SUB, F.S5A_MONTH, F.S5A_MONTH_SUB, F.S5A_RANK])),
 64: ("5B (explained before compared): BLS's household transportation tape in its four parts; ALL HOUSEHOLDS on 'every'; a newer "
      "car rolls in on 'new', an older one on 'old'; 1.9 VEHICLES on 'one'",
      J([F.S5B_HEAD, F.S5B_TOTAL_SUB, F.S5B_TOTAL] + [f"{n} {f}" for (n, _v), f in zip(F.S5B_PARTS, F.S5B_PART_FIG)] +
        [F.S5B_ALL, F.S5B_VEH, F.S5B_HAVE])),
 65: ("5C: AAA's one new car ($12,863, orange) unrolls beside BLS's household ($13,492) on one yearly axis, landing on 'Triple'; ≈ 95% "
      "(COMPUTED) on 'about'; TWO DIFFERENT MEASURES · NOT A SUM on 'average'",
      J([F.S5C_HEAD, F.S2_UNIT] + [f"{a} {f}" for (a, _v, _x, _y), f in zip(F.S5C_ROWS, F.S5C_FIG)] + [F.AAA_ASSUME, F.S5C_RATIO,
                                                                                                    F.S5C_RATIO_SUB, F.S5C_DIFF])),
 66: ("5D: USED OR NEW · ILLUSTRATION: two generic cars (the new one tagged with AAA's average MSRP) and every assumption on its own "
      "thermal receipt", J([F.S5D_HEAD] + list(F.S5D_TAG_NEW) + [" ".join(r) for r in F.S5D_RECEIPTS[1:5]])),
 67: ("5D: the 3-year-old car's tag on 'three' (its receipt boxed); the 5 years / 75,000 miles receipt boxed on 'five'",
      J(list(F.S5D_TAG_USED) + [" ".join(F.S5D_RECEIPTS[0]), " ".join(F.S5D_RECEIPTS[5])])),
 68: ("5E: two stacked 5-year tapes from $0 in II's six colours (F.PART_ORDER) beside the two cars; NEW unrolls to $64,315 on "
      "'sixty-four' ($22,110 depreciation and $5,920 interest written on their blocks)",
      J([F.S5E_HEAD, F.S5E_UNIT, F.S5E_NEW_LABEL, F.S5E_NEW_FIG, F.S5E_DEP_FIG[0], F.S5E_INT_FIG[0], F.S5E_BOTH])),
 69: ("5E: 3 YEARS OLD unrolls to $55,401 on 'fifty-five'; both depreciation blocks boxed on 'nine', both interest blocks on 'three' "
      "(2nd); the gap bracketed", J([F.S5E_USED_LABEL, F.S5E_USED_FIG[1.0], F.S5E_DEP_FIG[1], F.S5E_INT_FIG[1], F.S5E_DEP_DIFF,
                                      F.S5E_INT_DIFF, F.S5E_GAP[1.0]])),
 70: ("5E: the used car's repair block GROWS to x 1.5 from 'fifty' ($59,800; the gap halves on 'halves') and to x 2 from 'double' "
      "($64,199; level on 'gone'); ANSWER C: tag C lit with an orange tick",
      J([F.S5E_USED_FIG[1.5], F.S5E_GAP[1.5], F.S5E_USED_FIG[2.0], F.S5E_GAP[2.0]] + list(F.S5E_C))),
 71: ("5E holds answer C, then 5F: 1B's three questions, each answered and ticked; NEXT and the arrow out RIGHT",
      J([l[0] + " ✓" for l in F.LOOPS] + [F.S5F_NEXT])),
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
assert n == 24
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print("heroes 48-71 written:", P)
