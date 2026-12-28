"""168_penny_doubling_30_days: every figure the film may say or show (NEW topic, verified 28 Dec 2026).

THE STORY: start with one cent and double it every day. Day n holds $0.01 x 2^(n-1): day 1 $0.01, day 10 $5.12,
day 20 $5,242.88, day 25 $167,772.16, day 29 $2,684,354.56, day 30 $5,368,709.12. Day 30 is 2^10 = 1,024 times day
20 (shown as 1,024 dominoes, one domino = day 20's whole pile). Half of the day-30 pile arrives on the last day (the
day-29 pile doubles), and 96.875% (about 97%) of it in the last five days (all but the day-25 pile). Real money does
not double daily: at an example rate of 7% a year it doubles about every 10 years (Rule of 72: 72 / 7 = 10.3; exact
ln 2 / ln 1.07 = 10.2). $10,000 at 7% a year compounded yearly: $19,672 after 10 years ... $149,745 after 40; the
last 10 years add $73,622, almost half (49.2%). Lesson: compounding pays most at the end, so stopping early costs
the most.

SOURCES (opened 28 Dec 2026):
  1. The doubling penny: OWN CALCULATION (the brief's lead: "Day n = $0.01 x 2^(n-1) ... own calculation, n/a: n/a").
     Every amount below is computed here exactly (Decimal) and asserted; each matches the lead (day 20 = $5,242.88,
     day 25 = $167,772.16 = 3.1% of final, day 29 = $2,684,354.56, day 30 = $5,368,709.12). The lead's 'about 97% in
     the last five' = (day 30 - day 25) / day 30 = 96.875% (asserted); 'half on the last day' = (day 30 - day 29) /
     day 30 = 50% exactly (asserted).
  2. U.S. Securities and Exchange Commission, Investor.gov, "What is compound interest?" (Teachers' classroom
     resources; undated web page, read 28 Dec 2026):
     https://www.investor.gov/additional-resources/information/youth/teachers-classroom-resources/what-compound-interest
     "The Rule of 72 is a great way to estimate how your investment will grow over time. If you know the interest
     rate, the Rule of 72 can tell you approximately how long it will take for your investment to double in value.
     Simply divide the number 72 by your investment's expected rate of return (interest rate). Assuming an expected
     rate of return of 9%, your investment will double in value about every 8 years (72 divided by 9 equals 8)."
  3. Nebraska Department of Banking and Finance, "Doubling Your Money With the 'Rule of 72'" (undated web page, read
     28 Dec 2026): https://ndbf.nebraska.gov/node/806  "Take 72 and divide it by the annual interest rate (or
     return) you expect on your investment. The result is the number of years it will take for your money to
     double." (a second official statement of the rule; also "past performance is no guarantee of future results").

  7% a year is an EXAMPLE RATE (the brief's "about 7% a year"), not a claim about any market and not a promise: it is
  labelled EXAMPLE RATE, NOT A PROMISE on screen. The $10,000 example is an ILLUSTRATION (yearly compounding).

  Leads checked:
   - Day n = $0.01 x 2^(n-1); day 20 = $5,242.88; day 25 = $167,772.16 (3.1% of final); day 29 = $2,684,354.56;
     day 30 = $5,368,709.12: CONFIRMED by exact arithmetic (asserts below).
   - "Half the final pile arrives on the last day and about 97% in the last five": CONFIRMED (50%; 96.875%).
   - "At about 7% a year it doubles roughly every 10 years (Rule of 72)": the rule CONFIRMED from the SEC (2) and the
     Nebraska regulator (3); 72 / 7 = 10.29 and the exact doubling time ln 2 / ln 1.07 = 10.24 years (asserted).
   - Nothing dropped. Added (own calculation, asserted): day 10 = $5.12 = 512 pennies; day 30 / day 20 = 1,024;
     the $10,000-at-7% decade values.
"""
import datetime as dt
import math
from decimal import ROUND_HALF_UP, Decimal

# ------------------------------------------------------------------ sources
CALC_NAME = "Own calculation: day n = $0.01 x 2^(n-1)"
SEC_NAME = "U.S. SEC, Investor.gov: What is compound interest? (Rule of 72)"
SEC_URL = ("https://www.investor.gov/additional-resources/information/youth/teachers-classroom-resources/"
           "what-compound-interest")
NE_NAME = "Nebraska Department of Banking and Finance: Doubling Your Money With the 'Rule of 72'"
NE_URL = "https://ndbf.nebraska.gov/node/806"
AS_OF = dt.date(2026, 12, 28)              # both pages are undated; read on this day

# ------------------------------------------------------------------ the doubling penny (1)
PENNY = Decimal("0.01")


def day(n):
    """The pile on day n: one cent on day 1, doubled every day."""
    return PENNY * 2 ** (n - 1)


DAY1, DAY2, DAY3, DAY4, DAY5 = (day(n) for n in range(1, 6))
DAY10 = day(10)
DAY19 = day(19)
DAY20 = day(20)
DAY25 = day(25)
DAY29 = day(29)
DAY30 = day(30)
assert DAY1 == Decimal("0.01") and DAY10 == Decimal("5.12")
assert DAY20 == Decimal("5242.88")
assert DAY25 == Decimal("167772.16")
assert DAY29 == Decimal("2684354.56")
assert DAY30 == Decimal("5368709.12")
PENNIES10 = int(DAY10 / PENNY)
assert PENNIES10 == 512 and 2 ** 9 == 512
PEN_COLS, PEN_ROWS = 32, 16                 # day 10's 512 pennies drawn to scale, 32 x 16
assert PEN_COLS * PEN_ROWS == PENNIES10

# the true-scale hero: one domino = day 20's whole pile; day 30 = 1,024 dominoes (32 x 32)
DOMINOES = int(DAY30 / DAY20)
assert DOMINOES == 1024 == 2 ** 10 and DAY20 * DOMINOES == DAY30
COLS, ROWS = 32, 32
assert COLS * ROWS == DOMINOES
FALLEN = {n: int(day(n) / DAY20) for n in range(20, 31)}          # dominoes down on each day
assert FALLEN == {20: 1, 21: 2, 22: 4, 23: 8, 24: 16, 25: 32, 26: 64, 27: 128, 28: 256, 29: 512, 30: 1024}
assert FALLEN[25] == COLS                    # day 25 = one row
assert FALLEN[29] * 2 == DOMINOES            # day 29 = half the floor

PCT25 = DAY25 / DAY30 * 100
assert PCT25 == Decimal("3.125")
PCT29 = DAY29 / DAY30 * 100
assert PCT29 == 50
LAST_DAY_PCT = (DAY30 - DAY29) / DAY30 * 100
assert LAST_DAY_PCT == 50                    # half arrives on the last day
LAST5_PCT = (DAY30 - DAY25) / DAY30 * 100
assert LAST5_PCT == Decimal("96.875")        # "about 97%" in the last five days (days 26-30)
D20_ROUND = int(DAY20.quantize(Decimal("1"), rounding=ROUND_HALF_UP))
assert D20_ROUND == 5243                     # spoken "five thousand two hundred forty-three"
assert round(float(DAY30) / 1e6, 2) == 5.37  # spoken "five point three seven million"

# ------------------------------------------------------------------ real money (2, 3): example rate, Rule of 72
RATE = 7                                     # % a year, EXAMPLE RATE (not a promise)
R72 = 72 / RATE
EXACT = math.log(2) / math.log(1 + RATE / 100)
assert round(R72, 1) == 10.3 and round(EXACT, 1) == 10.2
assert abs(R72 - 10) < 0.5 and abs(EXACT - 10) < 0.5      # "about every ten years"

P0 = 10_000                                  # ILLUSTRATION: $10,000 at 7% a year, compounded yearly
YEARS = [0, 10, 20, 30, 40]
BAL = [P0 * (1 + RATE / 100) ** y for y in YEARS]
BAL_R = [round(b) for b in BAL]
assert BAL_R == [10000, 19672, 38697, 76123, 149745], BAL_R
LAST10 = BAL[4] - BAL[3]
FIRST10 = BAL[1] - BAL[0]
assert round(LAST10) == 73622 and round(FIRST10) == 9672
LAST10_SHARE = LAST10 / BAL[4] * 100
assert round(LAST10_SHARE, 1) == 49.2 and 45 < LAST10_SHARE < 50          # "almost half"
assert all(BAL[i + 1] - BAL[i] > BAL[i] - BAL[i - 1] for i in range(1, 4))  # each decade adds more than the last

# ------------------------------------------------------------------ on-screen text (every string the scene draws)


def usd(v, cents=True):
    v = Decimal(str(v))
    return f"${v:,.2f}" if cents else f"${int(v.quantize(Decimal('1'), rounding=ROUND_HALF_UP)):,}"


def pct1(v):
    return f"{Decimal(str(v)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)}%"


# A: the hook (frame 0, lines 1-2, the loop)
Q_TXT = ["WHY SO LITTLE", "ON DAY 20?"]
KICK = "1¢, DOUBLED EVERY DAY"
D30_LBL = "DAY 30"
D30_BIG = usd(DAY30)
D20_LBL = "DAY 20"
D20_BIG = usd(DAY20)
HOOK_SRC = "$0.01 × 2 EVERY DAY · OWN CALCULATION"
assert D30_BIG == "$5,368,709.12" and D20_BIG == "$5,242.88"
# B: the penny (lines 3-4)
PEN_HEAD = "ONE PENNY, ×2 EVERY DAY"
PEN_DAYS = [(f"DAY {n}", f"{int(day(n) / PENNY)}¢") for n in range(1, 6)]
assert [v for _, v in PEN_DAYS] == ["1¢", "2¢", "4¢", "8¢", "16¢"]
D1_ROW = f"DAY 1: {usd(DAY1)}"
D10_LBL = "DAY 10"
D10_BIG = usd(DAY10)
D10_SUB = f"= {PENNIES10} PENNIES, TO SCALE"
assert D10_BIG == "$5.12"
# C: the domino floor (lines 5-10)
DOM_LBL = "1 DOMINO"
DOM_EQ = f"= DAY 20 = {usd(DAY20)}"
DOM5_EQ = f"= {usd(DAY20)}"
DOM5_SUB = "DAY 20'S WHOLE PILE"
FIELD_BIG = f"{DOMINOES:,}"
FIELD_TXT = "DOMINOES = DAY 30"
FIELD_SUB = f"10 MORE DOUBLINGS: ×{DOMINOES:,} · {COLS} × {ROWS}, TO SCALE"
READ = {25: ("DAY 25", usd(DAY25), f"{pct1(PCT25)} OF DAY 30", f"{FALLEN[25]} DOWN"),
        29: ("DAY 29", usd(DAY29), f"{int(PCT29)}% OF DAY 30", f"{FALLEN[29]} DOWN"),
        30: ("DAY 30", usd(DAY30), "100%", f"{FALLEN[30]:,} DOWN")}
assert READ[25][2] == "3.1% OF DAY 30" and READ[29][2] == "50% OF DAY 30"
S_LAST = f"DAY 30 ALONE: {int(LAST_DAY_PCT)}%"
S_LAST5 = f"DAYS 26–30: {pct1(LAST5_PCT)}"
S_REST = f"DAYS 1–25: {pct1(PCT25)} · THE TOP ROW"
assert S_LAST5 == "DAYS 26–30: 96.9%" and S_REST == "DAYS 1–25: 3.1% · THE TOP ROW"
CALC_SRC = "OWN CALCULATION · $0.01 × 2^(DAY − 1)"
# D: real money (lines 11-13)
REAL_HEAD = "REAL MONEY"
REAL_STRIKE = "×2 EVERY DAY"
R72_HEAD = "RULE OF 72"
R72_RATE = f"{RATE}% PER YEAR"
R72_EQ = f"72 ÷ {RATE} ≈ {R72:.1f} YEARS"
R72_EXACT = f"EXACT: {EXACT:.1f} YEARS · EXAMPLE RATE, NOT A PROMISE"
R72_SRC = f"SEC · INVESTOR.GOV · CHECKED {AS_OF:%b %Y}".upper()
assert R72_EQ == "72 ÷ 7 ≈ 10.3 YEARS"
BARS_HEAD = f"${P0:,} AT {RATE}% A YEAR"
BAR_LBL = ["START", "YEAR 10", "YEAR 20", "YEAR 30", "YEAR 40"]
BAR_VAL = [usd(b, cents=False) for b in BAL]
assert BAR_VAL == ["$10,000", "$19,672", "$38,697", "$76,123", "$149,745"]
BARS_NOTE = "ILLUSTRATION · COMPOUNDED YEARLY"
# E: the lesson (line 14)
LAST10_TXT = f"LAST 10 YEARS: +{usd(LAST10, cents=False)}"
LAST10_SUB = f"ALMOST HALF ({pct1(LAST10_SHARE)})"
LESSON = "THE END PAYS MOST"
assert LAST10_TXT == "LAST 10 YEARS: +$73,622" and LAST10_SUB == "ALMOST HALF (49.2%)"
# fixed lines
SOURCES_TXT = "Sources: own calculation · SEC Investor.gov (Rule of 72) · see description"
DISCLAIMER_TXT = "For education only. Not financial advice."

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper() and not k.endswith("_URL"):
            print(f"{k:16s} {v}")
