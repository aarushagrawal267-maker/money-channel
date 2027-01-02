"""Writes script.json for 197 from facts.py (every on-screen string comes from there).

    python3 films/197_dmart_4_81_per_100/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "How DMart Makes Money: \u20b94.81 Profit on Every \u20b9100"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join
ROWS = {k: (lab, v) for k, lab, v in F.C_ROWS}

takes = [
    ("T01_hook", [
        dict(id=1, text="\u20b94.81 from every \u20b9100 of sales: that's what DMart kept.",
             spoken="Four rupees eighty-one from every hundred rupees of sales: that's what DMart kept.",
             hero="frame 0, THE CRATE FLOOR AT NIGHT: a distribution centre's concrete floor from straight above under "
                  "cool high-bay light; painted in white floor paint HOW DOES / DMART MAKE MONEY?, in signal yellow "
                  "\u20b94.81 with PER \u20b9100 OF SALES; under it a 10 x 10 block of plastic crates (1 CRATE = \u20b91) "
                  "where only the last 4.81 crates are yellow; a barcode label 1 CRATE = \u20b91 \u00b7 FY2025-26",
             typed=J(F.A_Q + [F.A_NUM, F.A_PER, F.A_KEY]), gap_after=0.3)]),
    ("T02_scale", [
        dict(id=2, text="In the year to March 2026, sales were nearly \u20b967,000 crore.",
             spoken="In the year to March twenty twenty-six, sales were nearly sixty-seven thousand crore rupees.",
             hero="a whip right to cluster B: REVENUE FROM OPERATIONS painted; \u20b9??,??? CRORE in unpainted stencil "
                  "until 'sixty-seven', then \u20b966,968 CRORE rolls on in yellow paint; FY2025-26 \u00b7 YEAR TO 31 MAR 2026; "
                  "label AVENUE SUPERMARTS (DMART) / STANDALONE \u00b7 AUDITED / NSE FILING \u00b7 2 MAY 2026",
             typed=J([F.B_HEAD, F.B_NUM, F.B_FY] + F.B_TAG), gap_after=0.25),
        dict(id=3, text="It ended that year with 500 stores.",
             spoken="It ended that year with five hundred stores.",
             hero="down to 500 painted big, STORES AT 31 MAR 2026, and a 25 x 20 field of 500 small yellow floor dots "
                  "(1 DOT = 1 STORE) filling row by row; BRSR FY2025-26 \u00b7 NSE, 23 JUL 2026",
             typed=J([F.B_STORES, F.B_STORES_SUB, F.B_DOTS, F.B_STORES_SRC]), gap_after=0.35)]),
    ("T03_split", [
        dict(id=4, text="About \u20b985.70 of every \u20b9100 paid for the goods.",
             spoken="About eighty-five rupees seventy of every hundred paid for the goods.",
             hero="back to the crate block: on 'eighty-five' the first 85.70 crates take a slate-grey tint, row by row; "
                  "under the block the painted list starts: COST OF GOODS SOLD \u20b985.70; a ROUNDED tag",
             typed=J([ROWS["goods"][0], ROWS["goods"][1], F.C_ROUNDED, F.C_ROUND_NOTE]), gap_after=0.2),
        dict(id=5, text="Staff, \u20b92.02. Other running costs, \u20b94.43.",
             spoken="Staff, two rupees two. Other running costs, four forty-three.",
             hero="rows nine and ten: 2.02 crates turn blue on 'two' (EMPLOYEE BENEFITS \u20b92.02), then 4.43 crates "
                  "turn orange on 'four' (OTHER EXPENSES \u20b94.43)",
             typed=J([ROWS["staff"][0], ROWS["staff"][1], ROWS["othx"][0], ROWS["othx"][1]]), gap_after=0.2),
        dict(id=6, text="Depreciation and interest, \u20b91.59. Tax, \u20b91.63.",
             spoken="Depreciation and interest, one fifty-nine. Tax, one sixty-three.",
             hero="1.59 crates turn violet (DEPRECIATION + FINANCE COSTS \u20b91.59), 1.63 turn red (TAX \u20b91.63)",
             typed=J([ROWS["depfin"][0], ROWS["depfin"][1], ROWS["tax"][0], ROWS["tax"][1]]), gap_after=0.2),
        dict(id=7, text="With a little other income, \u20b94.81 was left.",
             spoken="With a little other income, four eighty-one was left.",
             hero="a 0.19-crate sliver of yellow slides in beside the block (OTHER INCOME +\u20b90.19); the 4.62 yellow "
                  "crates plus the sliver pulse: NET PROFIT \u20b94.81",
             typed=J([ROWS["oi"][0], ROWS["oi"][1], ROWS["kept"][0], ROWS["kept"][1]]), gap_after=0.35)]),
    ("T04_plan", [
        dict(id=8, text="It calls its plan \"Every Day Low Cost, Every Day Low Price\".",
             spoken="It calls its plan Every Day Low Cost, Every Day Low Price.",
             hero="down to cluster D: EDLC / EDLP painted big; a clipboard with the BRSR's own sentence (a recreation): "
                  "\u2026offering low prices on an everyday basis by achieving low procurement and operations cost "
                  "rather than as special promotion\u2026 (BRSR FY2025-26, P. 89 \u00b7 RECREATION)",
             typed=J([F.D_BIG, F.D_SUB, F.D_QUOTE_SRC]), gap_after=0.2),
        dict(id=9, text="Low buying and running costs, not special sales.",
             spoken="Low buying and running costs, not special sales.",
             hero="yellow marker highlights 'low procurement and operations cost' on 'costs', then 'rather than as special "
                  "promotion' on 'special'",
             typed="", gap_after=0.35)]),
    ("T05_turn", [
        dict(id=10, text="Goods sold through in about 36 days.",
             spoken="Goods sold through in about thirty-six days.",
             hero="across to cluster E: a floor calendar (7 columns, 1 SQUARE = 1 DAY): 36 squares fill with grey "
                  "crate-tint; STOCK AT 31 MAR 2026 \u224836 DAYS; INVENTORY \u20b95,630 CR \u00f7 COST OF GOODS "
                  "\u20b957,391 CR \u00d7 365",
             typed=J([F.E1_HEAD, F.E1_NUM, F.E1_HOW, F.E_KEY]), gap_after=0.2),
        dict(id=11, text="At year-end, it owed suppliers only about 8 days of purchases.",
             spoken="At year-end, it owed suppliers only about eight days of purchases.",
             hero="below it a second calendar: 8 squares fill in blue; TRADE PAYABLES AT 31 MAR 2026 \u22488 DAYS; TRADE "
                  "PAYABLES \u20b91,273 CR \u00f7 PURCHASES \u20b958,216 CR \u00d7 365",
             typed=J([F.E2_HEAD, F.E2_NUM, F.E2_HOW]), gap_after=0.35)]),
    ("T06_lesson", [
        dict(id=12, text="DMart's numbers show a thin margin can build a big business when money turns fast.",
             spoken="DMart's numbers show a thin margin can build a big business when money turns fast.",
             hero="LOW MARGIN / + HIGH TURNOVER painted at the bottom; the camera swoops out over the whole floor and "
                  "glides home to the frame-0 hook (the loop into line 1)",
             typed=J(F.F_LESSON + [F.F_SUB, F.END_Q]), gap_after=0.0)]),
]

N_ = f"{F.NSE_NAME} ({F.NSE_PUB}): {F.NSE_URL}"
B_ = f"{F.BRSR_NAME} ({F.BRSR_PUB}): {F.BRSR_URL}"
notes = [
    f"Rs 4.81 per Rs 100, FY2025-26 standalone: {N_}: net profit Rs 3,22,393 lakh / revenue from operations Rs "
    f"66,96,803 lakh x 100 = 4.814 -> Rs 4.81 (asserted in facts.py). 'DMart' = Avenue Supermarts Ltd, which runs the "
    f"DMart stores; STANDALONE results (no consolidated figure used).",
    f"Revenue Rs 66,968 crore in the year to 31 Mar 2026: {N_}: 66,96,803 lakh = Rs 66,968.03 crore; spoken 'nearly "
    f"sixty-seven thousand crore' (67,000 - 66,968 = 32 crore), shown exactly as Rs 66,968 CRORE.",
    f"500 stores at 31 Mar 2026: {B_}: p. 85 'Number of Stores 500'; p. 119 'a standalone entity as on 31 March 2026, "
    f"covering 500 stores'. Past tense only. No later (31 Dec 2026) count: no primary found on 2 Jan 2027.",
    f"Rs 85.70 for the goods: {N_}: cost of goods sold = purchases 58,21,611 + change in inventories (82,499) = "
    f"57,39,112 lakh = 85.70% of revenue. Parts are rounded to the paisa and do not add exactly (95.37 + 4.81 = 100.18 "
    f"vs 100.19): a ROUNDED tag is on screen.",
    f"Staff Rs 2.02, other running costs Rs 4.43: {N_}: employee benefit expense 1,35,242 lakh (2.02%); other expenses "
    f"2,96,927 lakh (4.43%).",
    f"Depreciation and interest Rs 1.59, tax Rs 1.63: {N_}: depreciation and amortisation 93,481 lakh (1.40%) + finance "
    f"costs 12,993 lakh (0.19%) = 1.59%; total tax expense 1,09,457 lakh (1.63%).",
    f"Other income and Rs 4.81 left: {N_}: other income 12,802 lakh (0.19%); exact check 100 + 0.191 - 95.377 = 4.814 "
    f"(asserted). TO SCALE: 1 crate = Rs 1: 95.38 crates of costs and tax, 4.62 crates + a 0.19-crate sliver of other "
    f"income = 4.81 kept.",
    f"'Every Day Low Cost / Every Day Low Price': {B_}, p. 89: 'Value Retailing: Our business model is based on the "
    f"concept of offering value retailing to our customers using the Every Day Low Cost / Every Day Low Price (EDLC/EDLP) "
    f"strategy.' The clipboard quotes p. 89 exactly (with ellipses) and is labelled RECREATION.",
    f"Low buying and running costs, not special sales: {B_}, p. 89: 'The EDLC/EDLP strategy is based on offering low "
    f"prices on an everyday basis by achieving low procurement and operations cost rather than as special promotion "
    f"limited to certain products or to a particular day, week or any other specific period in the year.'",
    f"About 36 days: {N_}: inventories at 31 Mar 2026 5,63,044 lakh / cost of goods sold 57,39,112 lakh x 365 = 35.8 days "
    f"(year-end balance, so 'about'; method in the description).",
    f"About 8 days: {N_}: trade payables at 31 Mar 2026 1,27,344 lakh (all current) / purchases 58,21,611 lakh x 365 = "
    f"8.0 days (year-end balance, so 'about'; method in the description).",
    "Lesson (descriptive, the film's reading of the two figures above, not a rule for every business): a Rs 4.81 margin "
    "on a big, fast-turning business. Loops into line 1. Not financial advice.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
