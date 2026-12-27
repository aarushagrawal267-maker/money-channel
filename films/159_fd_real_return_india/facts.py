"""159_fd_real_return_india: every figure the film may say or show (NEW topic, new research, verified 27 Dec 2026).

THE STORY: State Bank of India's one-year fixed deposit (1 year to less than 2 years, general public, below Rs 3 crore)
pays 6.50% a year from 15 December 2026. On Rs 1,00,000, with the interest paid out, that is Rs 6,500 a year. In the
30% income-tax slab, Rs 1,950 of it goes in tax (cess and surcharge left out), so you keep Rs 4,550: 4.55%. All-India
retail (CPI) inflation was 6.17% in November 2026 (provisional). If prices keep rising at that pace, the real return
is (1.0455 / 1.0617) - 1 = -1.53%: a year later the money buys less than it did. Even with zero tax:
(1.065 / 1.0617) - 1 = +0.31%. Lesson: judge every return after tax and inflation; "safe" is not the same as growing.

SOURCES (all opened 27 Dec 2026):
  1. Ministry of Statistics and Programme Implementation (MoSPI), National Statistics Office, "Press Release of
     Consumer Price Index on base 2024=100 for November, 2026", dated 14 DEC 2026 (embargoed till 4:00 PM that day):
     https://www.mospi.gov.in/uploads/latestReleases/latest_release_1797244360891_8394876e-f412-48b4-b0b5-0ebbf643aa45_Press_Release_of_CPI_for_November_2026.pdf
     "Retail inflation based on Consumer Price Index in November, 2026 is 6.17%"
     "Year-on-year inflation rate based on All India Consumer Price Index (CPI) with base year 2024 for the month of
     November, 2026 over November, 2025 is 6.17%(Provisional)." (October 2026 final: 6.09%.)
  2. State Bank of India, "Interest Rates On Retail Domestic term deposits (Below Rs. 3 crore)": "Revision in
     Interest Rates on Retail Domestic Term Deposits (Below Rs. 3 crore) w.e.f 15.12.2026" ... "1 Year to less than
     2 years | 6.50 | 7.00" (Public | Senior Citizen, % p.a.); page "Last Updated On : Monday, 14-12-2026":
     https://sbi.co.in/web/interest-rates/deposit-rates/retail-domestic-term-deposits (now served from sbi.bank.in)
     SBI fixed deposit page (same day): "Interest on a Term Deposit is payable to the depositor quarterly from the date
     of issue or at maturity along with principal. But on request from the depositor, interest may be paid at monthly,
     half-yearly or yearly intervals in case of Term Deposits fixed for a term of twelve months and above."
     https://sbi.co.in/web/personal-banking/investments-deposits/deposits/fixed-deposit
     -> Rs 1,00,000 x 6.50% = Rs 6,500 of interest in a year when the interest is PAID OUT (quarterly Rs 1,625, or
     yearly). Reinvested (compounded quarterly) it would be about Rs 6,660 (real return about -1.4%): not shown.
  3. Income Tax Department, e-filing portal, "Individual having Income from Business / Profession for AY 2026-2027"
     (tax-rate tables), "Page Last Reviewed or Updated: 18-Aug-2026":
     https://www.incometax.gov.in/iec/foportal/help/individual-business-profession
     New regime u/s 115BAC: "Above Rs 24,00,000 | Rs 3,00,000 + 30% above Rs 24,00,000"; old regime: "Above
     Rs 10,00,000 | ... + 30% above Rs 10,00,000"; "Health & Education cess @ 4% to be paid on the amount of income tax
     plus Surcharge (if any) in both the regimes." Interest is income from "Other sources (Interest, Family Pension,
     Dividend etc.)", taxed at the slab rate. Business Today, "Income Tax slabs FY 2026-27: Will rates change from April
     1 under new tax rules?", 1 APR 2026: "The government has retained the existing slab structure under both the old
     and new tax regimes for FY 2026-27." https://www.businesstoday.in/amp/personal-finance/tax/story/income-tax-slabs-fy-2026-27-will-rates-change-from-april-1-under-new-tax-rules-details-523303-2026-04-01
  Leads from the brief, checked:
   - CPI Nov 2026 6.17% (provisional, base 2024=100): CONFIRMED (1).
   - SBI 1-2 year general rate 6.50% from 15 Dec 2026: CONFIRMED on SBI's own rate sheet (2). ("Up to 30 bps": not
     checked against the old sheet and NOT used.)
   - 6.50% x (1 - 0.30) = 4.55%; (1.0455 / 1.0617) - 1 = -1.53% (ignores cess and surcharge): CONFIRMED (asserted below).
     With the 4% cess (31.2%) it would be about -1.60%: said in the description, not on screen as a figure.
   - Zero tax: (1.065 / 1.0617) - 1 = +0.31% ("about 0.3%"): CONFIRMED (asserted).

!!! THE DECEMBER 2026 CPI comes out about 12 Jan 2027, the day before air. Every inflation-dependent figure below is
computed from ONE constant, CPI (with CPI_MONTH / CPI_DATE / CPI_URL). See update_cpi.md for the re-voice steps.

THE WORLD: STEEL ON GRANITE (make_board.py, scene.py): an Indian kitchen counter at night from above: polished black
granite, a warm bulb, steel katoris (bowls) of rice. TRUE SCALE: one bowl = what Rs 1,000 buys today. Rs 1 lakh =
100 bowls; the interest adds 6.5 (turmeric rice); tax takes 1.95; inflation empties 6.08; 98.47 of the first 100 stay
full: the 1.53 empty bowls ARE the -1.5%. Every number shown or spoken is a constant here; computed ones are asserted.
Importing this module re-runs every check.
"""
from datetime import date

ACCESSED = date(2026, 12, 27)
AIR = date(2027, 1, 13)
assert AIR.weekday() == 2                                    # a Wednesday
MID = "\u00b7"
APPROX = "\u2248"
MINUS = "\u2212"
RS = "\u20b9"

# ------------------------------------------------------------------ (1) inflation: THE ONE CONSTANT TO UPDATE
CPI = 6.17                       # % year on year, All-India CPI (combined), base 2024=100, PROVISIONAL
CPI_MONTH = "November 2026"      # the month the CPI figure is for (spoken: "in November twenty twenty-six")
CPI_MONTH_SHORT = "NOV 2026"
CPI_MONTH_SPOKEN = "November twenty twenty-six"
CPI_STATUS = "PROVISIONAL"
CPI_NAME = "MoSPI (NSO), Press Release of CPI (base 2024=100) for November 2026"
CPI_URL = ("https://www.mospi.gov.in/uploads/latestReleases/latest_release_1797244360891_8394876e-f412-48b4-b0b5-"
           "0ebbf643aa45_Press_Release_of_CPI_for_November_2026.pdf")
CPI_DATE = date(2026, 12, 14)
CPI_DATE_TXT = "14 DEC 2026"

# ------------------------------------------------------------------ (2) the deposit
RATE = 6.50                      # % p.a., SBI, 1 year to less than 2 years, general public, below Rs 3 crore
RATE_FROM = date(2026, 12, 15)
RATE_NAME = "State Bank of India, Interest Rates on Retail Domestic Term Deposits (below Rs 3 crore), w.e.f. 15.12.2026"
RATE_URL = "https://sbi.co.in/web/interest-rates/deposit-rates/retail-domestic-term-deposits"
RATE_PAGE_DATE = date(2026, 12, 14)                          # "Last Updated On : Monday, 14-12-2026"
assert RATE_PAGE_DATE.weekday() == 0                         # it was a Monday
FD_PAGE_URL = "https://sbi.co.in/web/personal-banking/investments-deposits/deposits/fixed-deposit"
SENIOR_RATE = 7.00               # the same row, senior citizens (not shown)
PRINCIPAL = 100_000              # Rs 1 lakh (the channel's example)

# ------------------------------------------------------------------ (3) tax
TAX = 30                         # % top income-tax slab (new regime above Rs 24 lakh; old regime above Rs 10 lakh)
TAX_NAME = "Income Tax Department e-filing portal, tax rates for individuals (AY 2026-27)"
TAX_URL = "https://www.incometax.gov.in/iec/foportal/help/individual-business-profession"
TAX_PAGE_DATE = date(2026, 8, 18)
CESS = 4                         # % Health & Education cess on the tax (LEFT OUT of the film's figures; noted)
BT_URL = ("https://www.businesstoday.in/amp/personal-finance/tax/story/income-tax-slabs-fy-2026-27-will-rates-change-"
          "from-april-1-under-new-tax-rules-details-523303-2026-04-01")
BT_DATE = date(2026, 4, 1)

# ------------------------------------------------------------------ the arithmetic (computed, asserted)
INTEREST = round(PRINCIPAL * RATE / 100)                     # Rs 6,500 a year, paid out
TAX_AMT = round(INTEREST * TAX / 100)                        # Rs 1,950
KEEP = INTEREST - TAX_AMT                                    # Rs 4,550
KEEP_PCT = round(100 * KEEP / PRINCIPAL, 2)                  # 4.55 %
assert (INTEREST, TAX_AMT, KEEP, KEEP_PCT) == (6500, 1950, 4550, 4.55)
assert abs(RATE * (1 - TAX / 100) - KEEP_PCT) < 1e-9         # 6.50 x 0.70 = 4.55
QUARTER = INTEREST / 4                                       # Rs 1,625 a quarter when paid quarterly (not shown)
assert QUARTER == 1625
COMPOUNDED = PRINCIPAL * ((1 + RATE / 400) ** 4 - 1)         # ~Rs 6,660 if reinvested quarterly (not shown)
assert 6655 < COMPOUNDED < 6665

REAL = 100 * ((1 + KEEP_PCT / 100) / (1 + CPI / 100) - 1)    # -1.526 % (Fisher: real = (1+n)/(1+i) - 1)
REAL_TAXFREE = 100 * ((1 + RATE / 100) / (1 + CPI / 100) - 1)    # +0.311 %
REAL_CESS = 100 * ((1 + RATE * (1 - TAX * (1 + CESS / 100) / 100) / 100) / (1 + CPI / 100) - 1)   # -1.60 % (description)
REAL_1 = round(REAL, 1)                                      # -1.5  (shown and spoken)
TAXFREE_1 = round(REAL_TAXFREE, 1)                           # 0.3
REAL_2 = round(REAL, 2)                                      # -1.53 (the small formula line)
TAXFREE_2 = round(REAL_TAXFREE, 2)                           # 0.31
CESS_1 = round(REAL_CESS, 1)                                 # -1.6
if CPI == 6.17:                                              # the figures checked on 27 Dec 2026
    assert (REAL_1, REAL_2, TAXFREE_1, TAXFREE_2, CESS_1) == (-1.5, -1.53, 0.3, 0.31, -1.6), \
        (REAL_1, REAL_2, TAXFREE_1, TAXFREE_2, CESS_1)
assert REAL < 0 < REAL_TAXFREE, "the story needs: negative after tax, barely positive with zero tax (else rewrite)"
assert KEEP_PCT < CPI < RATE

# ------------------------------------------------------------------ TRUE SCALE: 1 bowl = what Rs 1,000 buys today
BOWL_RS = 1000
BOWLS0 = PRINCIPAL / BOWL_RS                                 # 100 bowls
BOWLS_INT = INTEREST / BOWL_RS                               # 6.5 bowls of interest
BOWLS_TAX = TAX_AMT / BOWL_RS                                # 1.95 bowls to tax
BOWLS_KEEP = KEEP / BOWL_RS                                  # 4.55 bowls kept
PRICE_NEXT = BOWL_RS * (1 + CPI / 100)                       # a bowl a year on, if prices rise CPI% : Rs 1,061.70
BOWLS_REAL = (PRINCIPAL + KEEP) / PRICE_NEXT                 # 98.47 bowls: what Rs 1,04,550 buys a year on
BOWLS_GAP = BOWLS0 - BOWLS_REAL                              # 1.53 empty bowls = the real loss
BOWLS_EATEN = BOWLS0 + BOWLS_KEEP - BOWLS_REAL               # 6.08 bowls emptied by inflation
BOWLS_TAXFREE = (PRINCIPAL + INTEREST) / PRICE_NEXT          # 100.31 bowls with zero tax
assert (BOWLS0, BOWLS_INT, BOWLS_TAX, BOWLS_KEEP) == (100, 6.5, 1.95, 4.55)
assert abs(BOWLS_GAP - (-REAL)) < 1e-9                       # the empty bowls ARE the real return, to scale
assert abs(BOWLS_TAXFREE - 100 - REAL_TAXFREE) < 1e-9
if CPI == 6.17:
    assert round(PRICE_NEXT, 2) == 1061.70 and round(BOWLS_REAL, 2) == 98.47 and round(BOWLS_EATEN, 2) == 6.08
assert BOWLS_REAL < BOWLS0 < BOWLS_TAXFREE < BOWLS0 + 1


def inr(v, dec=0):
    """Rs with Indian digit grouping: 100000 -> '₹1,00,000', 1061.7 -> '₹1,061.70'."""
    neg = v < 0
    v = abs(v)
    whole = int(round(v, dec)) if dec == 0 else int(v)
    s = str(whole)
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        s = ",".join(parts + [tail])
    if dec:
        s += f"{v - whole:.{dec}f}"[1:]
    return (MINUS if neg else "") + RS + s


assert inr(100000) == "\u20b91,00,000" and inr(104550) == "\u20b91,04,550" and inr(6500) == "\u20b96,500"
assert inr(1061.7, 2) == "\u20b91,061.70" and inr(-1950) == "\u22121,950".replace("1", "\u20b91", 1)


def pct(v, dec=1, sign=False):
    """'−1.5%', '+0.3%', '6.17%' (true minus sign)."""
    s = f"{abs(v):.{dec}f}%"
    if v < 0:
        return MINUS + s
    return ("+" if sign else "") + s


# ------------------------------------------------------------------ spoken numbers (for make_script.py)
_ONES = "zero one two three four five six seven eight nine".split()


def say_pct(v, dec):
    """6.17 -> 'six point one seven percent'; -1.5 -> 'minus one point five percent'; 0.3 -> 'zero point three'."""
    s = f"{abs(v):.{dec}f}"
    whole, frac = s.split(".") if "." in s else (s, "")
    w = int(whole)
    teens = ("ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen").split()
    if w < 10:
        ws = _ONES[w]
    elif w < 20:
        ws = teens[w - 10]
    else:
        raise ValueError("percentages under 20 only")
    out = ws + ((" point " + " ".join(_ONES[int(d)] for d in frac)) if frac else "") + " percent"
    return ("minus " if v < 0 else "") + out


assert say_pct(6.17, 2) == "six point one seven percent" and say_pct(-1.5, 1) == "minus one point five percent"
assert say_pct(0.3, 1) == "zero point three percent"

# ------------------------------------------------------------------ on-screen text (exactly as drawn)
Q_TXT = ["WHAT DOES A 6.5% FD", "REALLY EARN?"]
assert f"{RATE:.1f}%" in Q_TXT[0]
HOOK_PAPER = pct(RATE, 1)                                    # "6.5%"
HOOK_PAPER_LAB = "ON PAPER"
HOOK_REAL = pct(REAL_1, 1)                                   # "−1.5%"
HOOK_REAL_LAB = "AFTER TAX + INFLATION"
HOOK_NOTE = (f"SBI 1-YEAR FD, 15 DEC 2026 {MID} {TAX}% TAX SLAB {MID} CPI {pct(CPI, 2)}, {CPI_MONTH_SHORT}")
assert HOOK_PAPER == "6.5%"

RATE_BANK = "SBI"
RATE_TXT = pct(RATE, 2)                                      # "6.50%"
RATE_PH = "?.??%"
RATE_SUB = "PER YEAR " + MID + " ON FDs OF 1 TO UNDER 2 YEARS"
RATE_SRC = "SBI RATE SHEET " + MID + " GENERAL PUBLIC " + MID + " FROM 15 DEC 2026"
assert RATE_TXT == "6.50%" and RATE_FROM == date(2026, 12, 15)

GRID_HEAD = inr(PRINCIPAL)                                   # "₹1,00,000"
GRID_PH = RS + "?,??,???"
GRID_HEAD_LAB = "IN A ONE-YEAR FD"
GRID_KEY = f"1 BOWL = WHAT {inr(BOWL_RS)} BUYS TODAY"
INT_TXT = "+" + inr(INTEREST)                                # "+₹6,500"
INT_PH = "+" + RS + "?,???"
INT_LAB = "INTEREST, 1 YEAR"
INT_NOTE = "PAID OUT, NOT REINVESTED"
TAX_TXT = inr(-TAX_AMT)                                      # "−₹1,950"
TAX_PH = MINUS + RS + "?,???"
TAX_LAB = f"TAX AT {TAX}%, TOP SLAB"
TAX_NOTE = "FY 2026-27 " + MID + " CESS LEFT OUT"
KEEP_TXT = inr(KEEP)                                         # "₹4,550"
KEEP_PH = RS + "?,???"
KEEP_LAB = "YOU KEEP"
KEEP_PCT_TXT = "= " + pct(KEEP_PCT, 2)                       # "= 4.55%"
KEEP_PCT_PH = "= ?.??%"
assert (INT_TXT, TAX_TXT, KEEP_TXT, KEEP_PCT_TXT) == ("+\u20b96,500", "\u2212\u20b91,950", "\u20b94,550", "= 4.55%")

CPI_TXT = "PRICES +" + pct(CPI, 2)                           # "PRICES +6.17%"
CPI_PH = "PRICES +?.??%"
CPI_LAB = f"RETAIL INFLATION {MID} {CPI_MONTH_SHORT}"
CPI_SRC = f"ALL-INDIA CPI {MID} {CPI_STATUS} {MID} MOSPI, {CPI_DATE_TXT}"
PRICE_TXT = f"A YEAR ON, 1 BOWL COSTS {inr(PRICE_NEXT, 2)}"   # if prices keep rising CPI% a year

REAL_TXT = pct(REAL_1, 1)                                    # "−1.5%"
REAL_PH = MINUS + "?.?%"
REAL_LAB = "REAL RETURN"
REAL_SUB = f"{inr(PRINCIPAL + KEEP)} BUYS {APPROX}{BOWLS_REAL:.1f} BOWLS"     # "₹1,04,550 BUYS ≈98.5 BOWLS"
REAL_F = f"(1.0455 \u00f7 {1 + CPI / 100:.4f}) {MINUS} 1 = {pct(REAL_2, 2)}"   # "(1.0455 ÷ 1.0617) − 1 = −1.53%"
assert abs(1 + KEEP_PCT / 100 - 1.0455) < 1e-12

TAXFREE_TXT = pct(TAXFREE_1, 1, sign=True)                   # "+0.3%"
TAXFREE_PH = "+?.?%"
TAXFREE_LAB = "WITH ZERO TAX"
TAXFREE_F = f"(1.065 \u00f7 {1 + CPI / 100:.4f}) {MINUS} 1 = {pct(TAXFREE_2, 2, sign=True)}"   # "... = +0.31%"
assert abs(1 + RATE / 100 - 1.065) < 1e-12

LESSON_HEAD = "CHECK ANY RETURN"
LESSON_A = "AFTER TAX"
LESSON_B = "AFTER INFLATION"
SAFE_A, SAFE_B = "SAFE", "GROWING"
SAFE_NE = "\u2260"
for s in (LESSON_HEAD, LESSON_A, LESSON_B, SAFE_A, SAFE_B, RATE_BANK, HOOK_PAPER_LAB, HOOK_REAL_LAB, Q_TXT[1],
          INT_LAB.replace("1", ""), KEEP_LAB, REAL_LAB, TAXFREE_LAB):
    assert not any(ch.isdigit() for ch in s), s

if CPI == 6.17:
    assert HOOK_REAL == "\u22121.5%" and REAL_TXT == "\u22121.5%" and TAXFREE_TXT == "+0.3%"
    assert CPI_TXT == "PRICES +6.17%" and PRICE_TXT.endswith("\u20b91,061.70")
    assert REAL_SUB == "\u20b91,04,550 BUYS \u224898.5 BOWLS"
    assert REAL_F == "(1.0455 \u00f7 1.0617) \u2212 1 = \u22121.53%" and TAXFREE_F.endswith("= +0.31%")

# ------------------------------------------------------------------ fixed lines
SOURCES_TXT = (f"Sources: SBI rates (15 Dec 2026) {MID} MoSPI CPI ({CPI_DATE.day} {CPI_DATE:%b %Y}) {MID} "
               "see description")
DISCLAIMER_TXT = "For education only " + MID + " not financial advice"

# ------------------------------------------------------------------ the CPI-dependent spoken lines (make_script.py)
SAY_REAL = say_pct(REAL_1, 1)                                # "minus one point five percent"
SAY_CPI = say_pct(CPI, 2)                                    # "six point one seven percent"
SAY_TAXFREE = say_pct(TAXFREE_1, 1)                          # "zero point three percent"

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper() and not callable(v):
            print(f"{k:16s} {v}")
