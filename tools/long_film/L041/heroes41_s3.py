"""Stage 3: hero / typed of lines 52-75 (chapters IV-V) of films/L041_home_loan/script.json, as chapters/ch04.py and
ch05.py build them (stage 1's PLAN notes replaced). The typed strings are built from facts.py (the same constants the
chapters draw). Asserts id / text / spoken / gap_after of ALL lines unchanged against the voiced copy
(scratchpad/L041/script_voiced.json, or tools/long_film/L041/script_voiced.json). Lines outside 52-75 are not touched. The
quotes on 4C's and 4E's / 5A's RECREATION cards are described, not copied (make_beats flags a typed phrase that is also spoken).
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
 52: ("4A: the 2022-23 ILLUSTRATION (ASSUME_SHOCK on screen): the rate as steps from 0, 6.75% for EMIs 1-12 on 'six'; two "
      "treads at the same width (the EMI, kept): ₹38,018 on 'thirty-eight', EMI 1 fills two-tone",
      J([F.S4A_HEAD, F.ASSUME_SHOCK, F.S4A_TERMS, F.S4A_AXIS, F.SHOCK_PCT_A, F.S4A_EMI, F.S4A_EMI_LBL, F.S4A_T1, F.S4A_T1_INT,
         F.S4A_T1_PRIN, F.S4A_UNIT])),
 53: ("4A: +2.5 POINTS bracketed on 'two' (the same rise as III's repo and SBI's EBLR); the jump to 9.25% from EMI 13 on 'nine'",
      J([F.S4_RISE, F.SHOCK_PCT_B, F.S4A_FROM, F.S4A_T13] + list(F.S4A_BACK))),
 54: ("4A: EMI 13's tread fills almost all red-oxide on 'thirty-seven' (₹37,598 of ₹38,018; ₹420 off the loan)",
      J([F.S4A_INT13, F.S4A_PRIN13, F.S4A_SHARE13])),
 55: ("4B (the reveal): pushed in on the first 20 years of flights (the planned end marked); pulls back as 30 more years are "
      "laid row by row, each darker (down the well): 599 EMIs on 'ninety-nine', 49 years 11 months on 'fifty'",
      J([F.S4B_HEAD] + list(F.S4B_SHOCK) + F.S4B_ROWS + [F.S4B_PLAN, F.S4B_EMIS, F.S4B_YM] + list(F.S4B_KEEP_END))),
 56: ("4B: two red-oxide columns on one scale rise: ₹1.78 CRORE on 'one', ₹41.2 LAKH on 'forty-one'",
      J([F.S4B_INT_HEAD] + list(F.S4B_INT) + list(F.S4B_INT_LBL))),
 57: ("4B: ABOVE 9.35% on 'nine'; a tread fills ALL red-oxide and its interest spills past its end on 'cover' (never ends; "
      "negative amortisation, which the RBI's 2023 rules forbid)",
      J([F.S4B_BRK, F.S4B_RED] + list(F.S4B_NEGAM))),
 58: ("4B: the 30 extra years turn to pale dashed outlines on 'arithmetic' (arithmetic only); the ILLUSTRATION label bracketed",
      J(list(F.S4B_SHOCK))),
 59: ("4C: the RBI's 10 Aug 2023 sentence on a RECREATION card (no emblem, no letterhead, no official named), marked on "
      "'several' and 'elongation'; a NEW tied file B with 1B's question",
      J([F.S4C_TITLE, F.S4C_HEAD, "[the RBI's sentence, 10 Aug 2023]", F.RECREATION, F.S4C_SRC] + list(F.LOOPS["B"]))),
 60: ("4C: the card's last words marked on 'Without' and 'consent'; answer B: file B is untied on 'consent' and ringed",
      J(list(F.ANSWER_B))),
 61: ("4D: the 2023 rules (dated); slips lit one by one: AT SANCTION on 'sanction', ANY INCREASE on 'increase'",
      J([F.S4D_HEAD, F.S4D_DATE, F.S4D_SCOPE] + list(F.S4D_R1) + list(F.S4D_R2))),
 62: ("4D: AT A RESET, THE BORROWER CHOOSES: four tread pictures lit on their words (a wider tread, more treads, some of each, "
      "treads lifted out)", J([F.S4D_R3] + list(F.S4D_OPTS))),
 63: ("4E: the all-red tread returns; a green stop bar cuts its overflow on 'negative'; a generic quarterly statement with "
      "NUMBER OF EMIs LEFT marked on 'instalments'",
      J([F.S4B_RED.split(" · ")[0]] + list(F.S4E_NEGAM) + [F.S4E_STMT_HEAD] + list(F.S4E_STMT)
        + [F.S4E_STMT_NOTE, F.ILLUSTRATION + " · " + F.S4E_FORM_NOTE])),
 64: ("4E: FIXED-RATE SWITCH? the RBI's wording before and after 1 Oct 2025 on a RECREATION card (the old one struck on "
      "'Since', the new one marked on 'only')",
      J([F.S4E_SW_HEAD, F.S4E_SW_CARD_HEAD, "[the RBI's old and new wording]", F.RECREATION] + list(F.S4E_SW_NOTE2))),
 65: ("4F: the example's 240 treads; the last 36 rise out as a question; NEXT on 'other' and the green arrow out LEFT; then the "
      "turn: U4, down the flight to J5",
      J([F.S4F_NOTE, F.S4F_Q, F.UNIT_SHORT, F.S4F_NEXT, "(U4) " + " / ".join(F.PAYOFF[4])])),
 66: ("5A: a brass rail of three dated slips (5 JUN 2012 lit on 'barred'); the 7 May 2014 sentence on a RECREATION card; a "
      "small stair whose last treads lift out on 'prepaying'",
      J([F.S5A_HEAD] + list(F.S5A_SLIPS[0]) + [F.S5A_CARD_HEAD, "[the RBI's sentence, 7 May 2014]", F.RECREATION]
        + list(F.S5A_ICON))),
 67: ("5A: 7 MAY 2014 lit on 'later' (the card marked on 'every', 'individuals'); 2 AUG 2019 lit on 'business'",
      J(list(F.S5A_SLIPS[1]) + list(F.S5A_SLIPS[2]))),
 68: ("5B: the 2 Jul 2025 Directions: four doorways' nameplates lit on their words, joined by one brass strip on 'one'; the "
      "rule on 'rule'; loans sanctioned or renewed from 1 Jan 2026 on 'loans'",
      J([F.S5B_HEAD, F.S5B_FROM, F.S5B_DOORS_NOTE] + list(F.S5B_DOORS) + [F.S5B_SAME] + list(F.S5B_RULE))),
 69: ("5B: whatever the source of funds on 'source', no minimum lock-in on 'lock'; fixed rate: the lender's approved policy",
      J(list(F.S5B_SRC) + list(F.S5B_FIXED2))),
 70: ("5C (the reveal): 1F's stair returns, pushed in on EMI 60 (walked green on 'sixtieth'; ₹44.06 lakh owed on "
      "'forty-four'); a ₹5 lakh block of white chips slides in on 'paid' and every later tread turns less red",
      J([F.S5C_HEAD, F.S5C_NOTE, F.S5C_AT, F.S5C_OWED, F.S5C_PAID, F.S5C_PAID_SUB])),
 71: ("5C: the camera pulls back as the last 36 treads (three flights) rise out on 'thirty-six'; the new end on 'three'",
      J([F.S5C_SAME, F.S5C_FEWER, F.S5C_END])),
 72: ("5C: chapter I's interest column (one scale) shrinks on 'ten'",
      J([F.S5C_INT0[0] + " · " + F.S5C_INT0[1]] + list(F.S5C_SAVE) + [F.S5C_INT_HEAD])),
 73: ("5D: every tread after EMI 60 narrows on 'drops'; the unit tread narrows (−₹4,924 on 'four'); three balance curves from "
      "0 (same end date drawn on 'end'); −₹3.9 lakh on 'three'",
      J([F.S5D_HEAD, F.S5C_NOTE, F.S5D_MARK, F.S4A_EMI_LBL, F.S5D_EMI_DOWN, F.S5D_EMI_NEW, F.S5D_CHART[0]] + list(F.S5D_LEGEND)
        + list(F.S5D_SAVE))),
 74: ("5E: the same ₹5 lakh block and three places it could go (the loan, a steel dabba, a block of red-oxide), each lit on "
      "its word", J([F.S5E_HEAD, F.S5E_NOTE, F.S5C_PAID] + list(F.S5E_OPTS))),
 75: ("5F: CHOICE 1 · PAY EARLY; CHOICE 2: the unit tread rocks on 'moves' (II's floating tread), wider or more treads; NEXT on "
      "'moves' and the green arrow out RIGHT; then the turn: U5, down the flight to J6",
      J([F.S5F_HEAD, F.S5F_ONE, F.S5F_TWO] + list(F.S5F_LEVERS) + [F.UNIT_SHORT, F.S5F_NEXT,
                                                                   "(U5) " + " / ".join(F.PAYOFF_OVERRIDE[5])])),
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
assert n == len(H) == 24 and len(rl) == 94
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print("hero / typed written for lines 52-75:", n)
