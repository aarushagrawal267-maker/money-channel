"""Stage 4: hero / typed of lines 76-94 (chapter VI and the finale) of films/L041_home_loan/script.json (or the film folder
given as argv[1]), as chapters/ch06.py and chapters/finale.py build them (stage 1's PLAN notes replaced). The typed strings are
built from facts.py (the same constants the chapters draw). Asserts id / text / spoken / gap_after of ALL lines unchanged
against the voiced copy (scratchpad/L041/script_voiced.json, or tools/long_film/L041/script_voiced.json). Lines outside 76-94
are not touched. The KFS template line on 6E's RECREATION form is described, not copied (make_beats flags a typed phrase
that is also spoken). Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L041_home_loan"""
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
 76: ("6A: step lines on a % axis from 0, 2025-26: the repo steps down from 6.50% four times across 'fell ... twenty-five' "
      "(each date with its step), the four dates light on 'four', −1.25 POINTS bracketed on 'one'; SBI's EBLR follows each move",
      J([F.S6A_HEAD, F.S6A_LAG, F.S6A_AXIS] + list(F.S6A_NAMES) + list(F.S6A_YEARS) + F.S6A_TICKS[:4]
        + [F.S6A_CUT, F.S6A_CUT_SUB, F.S6A_SRC])),
 77: ("6A: the two 2026 rises on 'two' and 'rises'; 6.00% lands on 'six' with AS OF DEC 2026 · RBI · 4 DEC 2026 (marked on "
      "'December'); SBI's EBLR 8.65% and the card range 8.00%-9.30% as a band, SBI · 15 DEC 2026",
      J(F.S6A_TICKS[4:] + [F.S6A_END] + list(F.S6A_END_SRC) + list(F.S6A_CARD) + [F.S6A_EBLR_END, F.S6A_SBI_SRC])),
 78: ("6B (the revealing move): two stairs of 240 treads on one tread scale; +75 BP on 'seventy-five'; on 'thirteenth' every "
      "tread of the upper stair from EMI 13 turns redder (FROM EMI 13 · 8.5% TO 9.25%); a tied file C with 1B's question",
      J([F.S6B_HEAD, F.S6B_NOTE, F.S6B_BP, F.S6B_FROM, F.S6B_L1, F.S6B_L2, F.S6B_EMI_LBL, F.rs(F.E), F.S6B_INT_HEAD]
        + list(F.LOOPS["C"]))),
 79: ("6B: the upper stair grows by 39 treads (the last part-sized): +39 EMIs on 'thirty-nine'; +₹16.6 LAKH as a red-oxide bar "
      "on one scale on 'sixteen'", J([F.S6B_MORE, F.S6B_MORE_SUB, F.S6B_INT_KEEP])),
 80: ("6B: the unit tread (the EMI, to scale) widens by a green part: +₹2,321 on 'two thousand'; the lower stair keeps its 240 "
      "treads, each from EMI 13 a little wider: SAME 240 EMIs · SAME END on 'same'; +₹5.3 LAKH on 'five'",
      J([F.S6B_UP, F.S6B_UP_SUB, F.rs(F.RISE[0.0075]["new_emi"]), F.S6B_SAME, F.S6B_INT_RAISE])),
 81: ("6B: two more ₹5.3 lakh bars slide in end to end: three still fall short of the ₹16.6 lakh bar, MORE THAN 3× on 'three'; "
      "ANSWER C: file C is untied on 'three times', its answer on the page, ringed",
      J([F.S6B_X3, F.S6B_X3_SUB] + list(F.ANSWER_C))),
 82: ("6C: three granite plates light on their words (the Act's number on 'Act', 1 APR 2026 on 'April', 2026-27 on 'year'); the "
      "Act's full dated label from the end of the line",
      J([F.S6C_HEAD, F.S6C_NOTE, "ACT", F.S6C_LAW[0].replace("ACT ", ""), "IN FORCE", F.S6C_LAW[1].replace("IN FORCE ", ""),
         "TAX YEAR", F.S6C_LAW[2].replace("TAX YEAR ", "")])),
 83: ("6C: SECTION 22 (FORMERLY 24(b)) on 'Section' / 'formerly'; a brass-framed niche of ₹2 LAKH a year on 'two'",
      J([F.SRC_TAX] + list(F.S6C_A) + [F.S6C_A_CAP, "A YEAR, AT MOST", "ON HOME-LOAN INTEREST", F.S6C_A_SUB[1],
                                       "₹30,000 IF THE CONDITIONS", "ARE NOT MET"])),
 84: ("6C: the example's year-1 interest rises beside the niche to ₹4.21 LAKH on 'four'; two niches' height stacked beside it: "
      "≈ 2.1× THE CAP on 'twice'", J(list(F.S6C_Y1) + [F.S6C_X2.split(" THE ")[0], "THE CAP", F.COMPUTED])),
 85: ("6C: SECTION 123 + SCHEDULE XV (FORMERLY 80C) on 'section'; a ₹1.5 LAKH niche on 'one point five', shared; the year-1 "
      "principal (white chips) inside it",
      J([F.S6C_B[0].split(" + ")[0], "+ " + F.S6C_B[0].split(" + ")[1] + " · " + F.S6C_B[1], F.S6C_B_CAP, "A YEAR, AT MOST",
         "SHARED WITH ALL", "SCHEDULE XV ITEMS"] + list(F.S6C_B_PRIN))),
 86: ("6C: OLD REGIME · BY OPTION on both sections on 'old-regime'; SECTION 202 (the default regime): two dashed empty niches "
      "struck on 'neither'",
      J(["OLD REGIME · BY OPTION", F.S6C_NEW[0].split(" (")[0], "DEFAULT REGIME · " + F.S6C_NEW[1].split(" · ")[0],
         F.S6C_NEW[1].split(" · ")[1]] + list(F.S6C_NEITHER))),
 87: ("6D: a square of 100 terrazzo cells = gross bank credit; 15 cells wash green on 'thirty-four' as ₹34.92 LAKH CRORE lands; "
      "ABOUT 15 CELLS framed on 'fifteen'",
      J([F.S6D_HEAD, F.S6D_SRC2, F.S6D_ALL[0]] + F.S6D_ALL[1].split(" ", 1) + [F.S6D_CELL, F.S6D_HOUSING[0]]
        + F.S6D_HOUSING[1].split(" ", 1) + [F.S6D_SRC, F.S6D_GROWTH]
        + list(F.S6D_SHARE))),
 88: ("6E: FIVE HABITS on 'habits' (FOR EDUCATION ONLY · NOT FINANCIAL ADVICE / NO LENDER IS RECOMMENDED in the world); 1 · "
      "READ THE KFS: a generic drawn KFS (RECREATION: the RBI template's total-interest line, marked on 'prints'); the "
      "example's ₹54.1 LAKH lands in its box on 'total'",
      J([F.S6E_HEAD] + list(F.S6E_HONEST) + [F.S6E_H1, F.S6E_KFS_TITLE, F.S6E_KFS_SUB, "[the RBI template's lines]",
                                             F.S6E_KFS_VALUE, F.RECREATION, F.S6E_KFS_NOTE[1], F.S6E_KFS_RULE])),
 89: ("6E: 2 · KNOW THE TERMS: a tread (BENCHMARK), a piece that drops onto it (SPREAD), the month ring (RESET DATES, 3 of 12) "
      "lit on their words", J([F.S6E_H2] + [s_ for pair in F.S6E_TERMS for s_ in pair])),
 90: ("6F: 3 · A QUESTION, IN WRITING: a slip lit on 'writing'; III's two levers as pictures: WIDER TREAD? on 'E M I', MORE "
      "TREADS? on 'tenure'", J([F.S6F_H3, F.S6F_Q[0]] + list(F.S6F_Q[1]) + list(F.S5F_LEVERS))),
 91: ("6F: 4 · CHECK THE STATEMENT: IV's generic quarterly statement, NUMBER OF EMIs LEFT marked on 'instalments'",
      J([F.S6F_H4, F.S4E_STMT_HEAD] + list(F.S4E_STMT) + [F.S4E_STMT_NOTE, F.ILLUSTRATION + " · " + F.S4E_FORM_NOTE])),
 92: ("6F: 5 · PREPAYING: APPLIED HOW? V's ₹5 lakh block and two arrows: SMALLER EMI? (a tread narrows) on 'smaller', SHORTER "
      "LOAN? (treads lift out) on 'shorter'; the green arrow out LEFT on 'loan'; then the turn onto U6, chalked early",
      J([F.S6F_H5, F.S5C_PAID] + list(F.S6F_OPTS) + ["(U6) " + " / ".join(F.PAYOFF[6])])),
 93: ("the finale: ONE lift-off from U6 to the whole stairwell (left 54 %, the right 40 % dark: the end screen); 1A's two bars "
      "return above it on one scale: ₹50 LAKH / BORROWED on 'borrowed', ₹1.04 CRORE / REPAID on 'paid'; 1A ringed in the world",
      J(list(F.S7_BORROWED) + list(F.S7_REPAID))),
 94: ("the finale: the three levers between the two bars light on 'rate', 'tenure', 'paid'; 1B's three files open in the "
      "world; the closing rows under the stairwell (F.END_ROWS); the hold to the end",
      J(list(F.S7_LEVERS) + list(F.END_ROWS))),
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
assert n == len(H) == 19 and len(rl) == 94
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print("hero / typed written for lines 76-94:", n)
