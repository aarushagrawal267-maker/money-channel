"""Writes script.json for 159 from facts.py, so a new CPI (facts.CPI / CPI_MONTH...) re-words the inflation lines by
itself (see update_cpi.md). The CPI-dependent lines sit in takes of their own: T02_real_hook, T05_cpi, T06_real,
T07_taxfree.

    python3 films/159_fd_real_return_india/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

M, MID = F.MINUS, F.MID
real_t = f"{M}{abs(F.REAL_1):.1f}%"                       # "−1.5%"
cpi_t = f"{F.CPI:.2f}%"                                   # "6.17%"
tf_t = f"{F.TAXFREE_1:.1f}%"                              # "0.3%"

TITLE = f"FD Real Return: 6.5% Interest, -{abs(F.REAL_1):.1f}% After Tax & Inflation"
assert len(TITLE) <= 60, len(TITLE)

takes = [
    ("T01_hook", [
        dict(id=1, text="A 6.5% fixed deposit,",
             spoken="A six point five percent fixed deposit,",
             hero="frame 0, STEEL ON GRANITE: a black granite kitchen counter at night from above, a warm bulb; etched "
                  "WHAT DOES A 6.5% FD / REALLY EARN?; 6.5% ON PAPER (pulses on 'six'), an arrow to the red " + F.HOOK_REAL +
                  " AFTER TAX + INFLATION; one steel katori of rice",
             typed=" · ".join(F.Q_TXT + [F.HOOK_PAPER, F.HOOK_PAPER_LAB, F.HOOK_REAL, F.HOOK_REAL_LAB, F.HOOK_NOTE]),
             gap_after=0.12)]),
    ("T02_real_hook", [
        dict(id=2, text=f"after tax and inflation, earns minus {abs(F.REAL_1):.1f}%.",
             spoken=f"after tax and inflation, earns {F.SAY_REAL}.",
             hero=f"the red {F.HOOK_REAL} pulses on 'minus'; the camera eases onto it (CPI-dependent: its own take)",
             typed="", gap_after=0.35)]),
    ("T03_rate", [
        dict(id=3, text="State Bank of India pays 6.5% on a one-year deposit.",
             spoken="State Bank of India pays six point five percent on a one-year deposit.",
             hero="the camera drops down the counter: SBI etched, 6.50% lands on 'six' (?.??% before), "
                  "A YEAR · FD OF 1 TO UNDER 2 YEARS, the rate-sheet line FROM 15 DEC 2026",
             typed=" · ".join([F.RATE_BANK, F.RATE_TXT, F.RATE_SUB, F.RATE_SRC]), gap_after=0.3),
        dict(id=4, text="In a year, ₹1 lakh earns ₹6,500.",
             spoken="In a year, one lakh rupees earns six thousand five hundred.",
             hero="TRUE SCALE: 100 steel katoris of rice sweep onto the granite (10 x 10), 1 BOWL = WHAT ₹1,000 BUYS "
                  "TODAY; ₹1,00,000 lands on 'one'; then 6.5 katoris of turmeric rice drop in a new row and +₹6,500 "
                  "lands on 'six'",
             typed=" · ".join([F.GRID_HEAD, F.GRID_HEAD_LAB, F.GRID_KEY, F.INT_TXT, F.INT_LAB, F.INT_NOTE]),
             gap_after=0.3)]),
    ("T04_tax", [
        dict(id=5, text="In the 30% slab, tax takes ₹1,950.",
             spoken="In the thirty percent slab, tax takes one thousand nine hundred fifty.",
             hero="1.95 of the turmeric katoris are emptied and struck in chilli red; −₹1,950 TAX AT 30% lands on 'one'",
             typed=" · ".join([F.TAX_TXT, F.TAX_LAB, F.TAX_NOTE]), gap_after=0.3),
        dict(id=6, text="You keep ₹4,550: just 4.55%.",
             spoken="You keep four thousand five hundred fifty. Just four point five five percent.",
             hero="the 4.55 katoris left glow; YOU KEEP ₹4,550 lands on 'four', = 4.55% on 'four point'",
             typed=" · ".join([F.KEEP_LAB, F.KEEP_TXT, F.KEEP_PCT_TXT]), gap_after=0.35)]),
    ("T05_cpi", [
        dict(id=7, text=f"But retail inflation was {cpi_t} in {F.CPI_MONTH}.",
             spoken=f"But retail inflation was {F.SAY_CPI} in {F.CPI_MONTH_SPOKEN}.",
             hero=f"{F.CPI_TXT} lands on 'six' ({F.CPI_PH} before), {F.CPI_LAB}, {F.CPI_SRC}; a price line: "
                  f"{F.PRICE_TXT}; inflation empties {F.BOWLS_EATEN:.2f} katoris from the end of the grid",
             typed=" · ".join([F.CPI_TXT, F.CPI_LAB, F.CPI_SRC, F.PRICE_TXT]), gap_after=0.3)]),
    ("T06_real", [
        dict(id=8, text=f"At that pace, your real return is about {real_t}.",
             spoken=f"At that pace, your real return is about {F.SAY_REAL}.",
             hero=f"a chilli-red ring around the {F.BOWLS_GAP:.2f} empty katoris inside the first 100; {F.REAL_TXT} REAL "
                  f"RETURN lands on 'minus'; {F.REAL_SUB}; {F.REAL_F}",
             typed=" · ".join([F.REAL_TXT, F.REAL_LAB, F.REAL_SUB, F.REAL_F]), gap_after=0.3)]),
    ("T07_taxfree", [
        dict(id=9, text=f"Even tax-free, you'd gain only about {tf_t}.",
             spoken=f"Even tax-free, you'd gain only about {F.SAY_TAXFREE}.",
             hero=f"the taxed katoris come back as outlines; {F.TAXFREE_TXT} WITH ZERO TAX lands on 'zero'; "
                  f"{F.TAXFREE_F}",
             typed=" · ".join([F.TAXFREE_TXT, F.TAXFREE_LAB, F.TAXFREE_F]), gap_after=0.35)]),
    ("T08_lesson", [
        dict(id=10, text="So judge every return after tax and inflation.",
             spoken="So judge every return after tax and inflation.",
             hero="up the counter: CHECK ANY RETURN etched; AFTER TAX and AFTER INFLATION each get a ballpoint tick "
                  "on their words",
             typed=" · ".join([F.LESSON_HEAD, F.LESSON_A, F.LESSON_B]), gap_after=0.25),
        dict(id=11, text="'Safe' isn't the same as growing.",
             spoken="Safe isn't the same as growing.",
             hero="SAFE ≠ GROWING: SAFE in steel grey, the ≠ drawn in chilli red on 'isn't', GROWING in turmeric",
             typed=f"{F.SAFE_A} {F.SAFE_NE} {F.SAFE_B}", gap_after=0.2),
        dict(id=12, text="Because on paper…",
             spoken="Because on paper,",
             hero="a whip back across the granite to the hook, exactly as at frame 0 (ON PAPER pulses): the loop",
             typed="", gap_after=0.0)]),
]

notes = [
    f"A 6.5% fixed deposit: SBI rate sheet, {F.RATE_NAME}, page 'Last Updated On : Monday, 14-12-2026', {F.RATE_URL}: "
    "'1 Year to less than 2 years | 6.50 | 7.00' (Public | Senior Citizen, % p.a.), w.e.f. 15.12.2026. Shown as 6.5% "
    "in the hook (6.50% in line 3).",
    f"after tax and inflation, earns minus {abs(F.REAL_1):.1f}%: computed: 6.50% x (1 - 0.30) = 4.55% kept; "
    f"(1.0455 / {1 + F.CPI / 100:.4f}) - 1 = {F.REAL:.3f}% -> {F.REAL_1}% (asserted in facts.py). Inflation: {F.CPI_NAME}, "
    f"{F.CPI_DATE:%d %b %Y}, {F.CPI_URL}: 'Year-on-year inflation rate based on All India Consumer Price Index (CPI) with "
    f"base year 2024 for the month of {F.CPI_MONTH.replace(' ', ', ')} over November, 2025 is {F.CPI:.2f}%(Provisional).' "
    "Real return = (1 + after-tax return) / (1 + inflation) - 1 (the Fisher relation); it uses the latest year-on-year "
    "CPI as the pace prices keep rising at (line 8 says 'At that pace'). Tax at 30% leaves out the 4% Health & Education "
    f"cess and any surcharge (with the cess: {F.CESS_1}%, said in the description). CPI-DEPENDENT.",
    f"State Bank of India pays 6.5% on a one-year deposit: {F.RATE_URL} (retail domestic term deposits below Rs 3 crore, "
    "revision w.e.f. 15.12.2026, '1 Year to less than 2 years' general public 6.50% p.a.; page last updated 14-12-2026). "
    "The brief's lead was second-hand (Upstox, Dec 2026); confirmed on SBI's own page. 'Up to 30 bps' was not used.",
    f"In a year, Rs 1 lakh earns Rs 6,500: 1,00,000 x 6.50% = 6,500 (asserted). SBI's fixed deposit page ({F.FD_PAGE_URL}): "
    "'Interest on a Term Deposit is payable to the depositor quarterly from the date of issue or at maturity along with "
    "principal. But on request from the depositor, interest may be paid at monthly, half-yearly or yearly intervals in "
    "case of Term Deposits fixed for a term of twelve months and above.' Rs 6,500 is the year's interest PAID OUT "
    "(e.g. Rs 1,625 a quarter); on screen 'PAID OUT, NOT REINVESTED'. Reinvested quarterly it would be about Rs 6,660 "
    "(real return about -1.4%). TRUE SCALE: 1 bowl = what Rs 1,000 buys today: 100 bowls, +6.5 bowls (drawn props).",
    f"In the 30% slab, tax takes Rs 1,950: 6,500 x 30% = 1,950 (asserted). {F.TAX_NAME}, page updated "
    f"{F.TAX_PAGE_DATE:%d %b %Y}, {F.TAX_URL}: new regime 'Above Rs 24,00,000 ... + 30% above Rs 24,00,000', old regime "
    "30% above Rs 10,00,000; interest is income from 'Other sources (Interest, Family Pension, Dividend etc.)', taxed "
    "at the slab rate; 'Health & Education cess @ 4% to be paid on the amount of income tax plus Surcharge (if any) in "
    f"both the regimes' (left out; on screen 'CESS LEFT OUT'). Business Today, {F.BT_DATE:%d %b %Y}, {F.BT_URL}: 'The "
    "government has retained the existing slab structure under both the old and new tax regimes for FY 2026-27.'",
    "You keep Rs 4,550: just 4.55%: 6,500 - 1,950 = 4,550 = 4.55% of 1,00,000 (= 6.50% x 0.70; asserted).",
    f"But retail inflation was {F.CPI:.2f}% in {F.CPI_MONTH}: {F.CPI_NAME}, {F.CPI_DATE:%d %b %Y}, {F.CPI_URL}: 'Retail "
    f"inflation based on Consumer Price Index in November, 2026 is 6.17%' (All India, combined, base 2024=100, "
    f"provisional; October 2026 final: 6.09%). On screen: {F.CPI_TXT} · {F.CPI_LAB} · {F.CPI_SRC}; '{F.PRICE_TXT}' = "
    f"Rs 1,000 x {1 + F.CPI / 100:.4f} (if prices keep rising at that pace; asserted). CPI-DEPENDENT.",
    f"At that pace, your real return is about {F.REAL_1}%: (1.0455 / {1 + F.CPI / 100:.4f}) - 1 = {F.REAL:.3f}% "
    f"(asserted). TRUE SCALE: Rs 1,04,550 / Rs {F.PRICE_NEXT:,.2f} a bowl = {F.BOWLS_REAL:.2f} bowls of the first 100: "
    f"{F.BOWLS_GAP:.2f} empty bowls = the {F.REAL_1}% (asserted equal). On screen {F.REAL_SUB}; {F.REAL_F}. CPI-DEPENDENT.",
    f"Even tax-free, you'd gain only about {F.TAXFREE_1}%: (1.065 / {1 + F.CPI / 100:.4f}) - 1 = {F.REAL_TAXFREE:.3f}% "
    f"(asserted); {F.BOWLS_TAXFREE:.2f} bowls. On screen {F.TAXFREE_F}. CPI-DEPENDENT.",
    "So judge every return after tax and inflation: the channel's lesson (no product recommended).",
    "'Safe' isn't the same as growing: the lesson; 'safe' = the principal is not at market risk, not a claim about "
    "any product beyond the figures above.",
    "Because on paper: the loop line back into line 1 (6.5% is the rate on paper).",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
