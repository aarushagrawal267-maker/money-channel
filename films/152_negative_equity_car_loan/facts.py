"""152_negative_equity_car_loan: every figure the film may say or show (NEW topic, new research, verified 27 Dec 2026).

THE STORY: Edmunds (the US car-shopping site) counts how many trade-ins toward new-vehicle purchases carry negative
equity: the loan payoff is bigger than the car is worth ("underwater"). Its latest quarterly analysis, for Q3 2026
(published Oct 21, 2026), puts the share at 29.1%, and those owners owed on average $7,107 more than the car was
worth. Unless the buyer covers the gap in cash, it is rolled into the new loan: the buyers who did so in Q3 2026 paid
on average $952 a month, at an 8.1% average APR, and face an estimated $16,610 in interest over the loan; 91.2% of
them financed for 72 months (six years) or longer. Long loans pay the balance down slowly while a car loses value
fast; a rolled-over balance makes the new loan start underwater too. Lesson (Edmunds' own advice, both releases):
before trading in, compare the loan payoff with the car's value; if under, keep the car longer / pay the loan down.

SOURCES (opened 27 Dec 2026):
  1. Edmunds, "America's Negative Equity Problem Is Fueling a New Cycle of Record Auto Loan Debt", Edmunds car news
     (Edmunds Insights, Q3 2026), Oct 21, 2026: https://www.edmunds.com/car-news/Q3-2026-negative-equity-report.html
     edmunds.com answers 403 to this machine (curl and WebFetch); its text was read through WebSearch restricted to
     edmunds.com (three searches on 27 Dec 2026), which returned from this page: 29.1% of trade-ins toward
     new-vehicle purchases underwater in Q3 2026 (30.9% in Q1 2026, 28.1% in Q3 2025); average negative equity
     $7,107; rollover buyers financed $57,235 on average, monthly payment $952 (from $646 in Q3 2019), 91.2% financed
     for 72 months or longer, estimated lifetime interest $16,610 at an 8.1% average APR; published Oct 21, 2026.
     The same figures, credited to this Edmunds analysis, in four outlets read in full:
       CBT News (Jason Becknell), Oct 22, 2026: https://www.cbtnews.com/?p=254066 (links the Edmunds page above)
         "In Q3, 29.1% of those trade-ins carried negative equity, up from 28.1% a year ago. Those buyers owed an
         average of $7,107 more than their vehicles were worth." ... "Buyers who rolled negative equity into a new loan
         financed an average of $57,235" ... "Their monthly payment rose 47.4%, from $646 to $952. At an average APR
         of 8.1%, they are on track to pay an estimated $16,610 in interest over the life of their loans." ... "Of
         these buyers, 91.2% financed for 72 months or longer".
       CarPro (Jerry Reynolds), Oct 27, 2026: https://www.carpro.com/blog/edmunds-car-buyers-are-getting-deeper-upside-down
         "According to Edmunds, 29.1% of trade-ins with outstanding loans toward new-vehicle purchases carried negative
         equity in the third quarter of 2026." ... "owed an average of $7,107 more than their vehicles were worth" ...
         "Their average monthly payment climbed from $646 to $952" ... "At an average annual percentage rate of 8.1%,
         those borrowers faced an estimated $16,610 in lifetime interest" ... "And 91.2% financed for 72 months or longer."
       The Epoch Times (Bill Pan), via ZeroHedge, Oct 29, 2026: https://www.zerohedge.com/personal-finance/nearly-3-10-new-car-trade-ins-are-underwater-edmunds-finds
         "about 29.1 percent of trade-ins with outstanding loans carried negative equity, according to an Oct. 21
         analysis by car-shopping platform Edmunds" ... "Keeping a vehicle longer or paying down the existing loan
         before trading can help reduce negative equity when circumstances allow," Caldwell wrote.
       Car Dealership Guy (Richard Greene), Oct 22, 2026: https://news.dealershipguy.com/p/negative-equity-pushes-monthly-payment-average-to-952
  2. Edmunds press release, "Q2 New-Vehicle Purchases With Negative-Equity Trade-Ins Hit Record Monthly Payments and
     Interest Costs, Edmunds Reports", July 2026 (the researcher's lead):
     https://www.edmunds.com/press/q2-new-vehicle-purchases-with-negative-equity-trade-ins-hit-record-monthly-payments-and-interest-costs-edmunds-reports.html
     (403 here; reproduced in full by CarPro, "Negative Equity Report: The Problem Worsens", Jul 27, 2026,
     https://www.carpro.com/blog/negative-equity-report-the-problem-worsens, and Carscoops, Jul 18, 2026). Confirms the
     lead: 29.6% in Q2 2026; average $6,884 (Q1 2026: $7,183; Q2 2025: $6,754). And Edmunds' advice: "review their
     loan payoff amount and compare it to their vehicle's current trade-in value to understand if they're underwater".
Leads checked: Q2 2026 29.6% / $6,884 / $7,183 / $6,754: CONFIRMED (2), but SUPERSEDED: Edmunds has published Q3 2026
(1), so the film uses Q3 2026: 29.1% and $7,107 (the brief's secondhand Q3 figures, now confirmed from Edmunds' own page
via search and four outlets). Nothing of Q2 is shown. Base of the share: Edmunds' wording is "trade-ins toward
new-vehicle purchases"; CarPro and The Epoch Times say "trade-ins with outstanding loans" (CBT: "financed trade-ins"):
the film says "new-car trade-ins" and shows "TRADE-INS TOWARD NEW CARS".

Every number shown or spoken is a constant here with its source; anything computed is asserted. The *_TXT strings are
exactly what goes on screen. Importing this module re-runs every check (run it as a script to print the figures).
Currency: US dollars.

The film's world is THE POOL AFTER CLOSING (make_board.py, scene.py): an indoor public pool at night seen from above,
lit from below. TRUE SCALE: 1,000 floor tiles = 1,000 new-car trade-ins, 291 of them red = 29.1%; the lane rope has
72 floats = a 72-month (six-year) loan, one float per month.
"""
from datetime import date

ACCESSED = date(2026, 12, 27)
MID = "\u00b7"

# ------------------------------------------------------------------ sources (name, date, url)
ED_Q3 = date(2026, 10, 21)          # Edmunds, Q3 2026 negative equity analysis (car news), Oct 21, 2026
ED_Q3_URL = "https://www.edmunds.com/car-news/Q3-2026-negative-equity-report.html"
ED_Q3_TITLE = "America's Negative Equity Problem Is Fueling a New Cycle of Record Auto Loan Debt"
CBT = date(2026, 10, 22)            # CBT News, Oct 22, 2026 (same figures, links the Edmunds page)
CBT_URL = "https://www.cbtnews.com/?p=254066"
CARPRO_Q3 = date(2026, 10, 27)      # CarPro, Oct 27, 2026
CARPRO_Q3_URL = "https://www.carpro.com/blog/edmunds-car-buyers-are-getting-deeper-upside-down"
EPOCH = date(2026, 10, 29)          # The Epoch Times via ZeroHedge, Oct 29, 2026 (Caldwell's advice quoted)
EPOCH_URL = "https://www.zerohedge.com/personal-finance/nearly-3-10-new-car-trade-ins-are-underwater-edmunds-finds"
ED_Q2_URL = ("https://www.edmunds.com/press/q2-new-vehicle-purchases-with-negative-equity-trade-ins-hit-record-"
             "monthly-payments-and-interest-costs-edmunds-reports.html")   # Edmunds press release, Jul 2026 (lead)
CARPRO_Q2 = date(2026, 7, 27)       # CarPro reproduction of the Q2 release, Jul 27, 2026
CARPRO_Q2_URL = "https://www.carpro.com/blog/negative-equity-report-the-problem-worsens"

# ------------------------------------------------------------------ Q3 2026 (source 1)
SHARE = 29.1                        # % of trade-ins toward new-vehicle purchases with negative equity, Q3 2026
SHARE_Q1_2026 = 30.9                # Q1 2026 (not shown)
SHARE_Q3_2025 = 28.1                # Q3 2025 (not shown)
assert SHARE_Q3_2025 < SHARE < SHARE_Q1_2026
NEG = 7_107                         # $ average negative equity: owed more than the vehicle was worth, Q3 2026
FINANCED = 57_235                   # $ average amount financed by rollover buyers (not shown)
PAYMENT = 952                       # $ average monthly payment of buyers rolling negative equity into a new loan
PAYMENT_2019 = 646                  # $ the same, Q3 2019 (not shown)
assert abs((PAYMENT / PAYMENT_2019 - 1) * 100 - 47.4) < 0.05          # "rose 47.4%" (CBT): consistent
APR = 8.1                           # % average APR of those loans
INTEREST = 16_610                   # $ estimated interest over the life of those loans
LONG = 91.2                         # % of those buyers who financed for 72 months or longer
TERM = 72                           # months
assert TERM % 12 == 0 and TERM // 12 == 6                             # 72 months = six years ("six-year loans")
assert LONG > 90                                                       # spoken: "over nine in ten"

# ------------------------------------------------------------------ Q2 2026 (source 2: the lead, confirmed, not shown)
SHARE_Q2 = 29.6
NEG_Q2, NEG_Q1, NEG_Q2_2025 = 6_884, 7_183, 6_754
assert NEG_Q2_2025 < NEG_Q2 < NEG_Q1 and SHARE < SHARE_Q2

# ------------------------------------------------------------------ the TRUE-SCALE world
TILES = 1_000                       # the floor grid: 1 tile = 1 trade-in toward a new car
COLS, ROWS = 40, 25
assert COLS * ROWS == TILES
RED_TILES = round(SHARE / 100 * TILES)                                 # 291 underwater
assert RED_TILES == 291 and abs(RED_TILES / TILES * 100 - SHARE) < 1e-9
FLOATS = TERM                       # the lane rope: 1 float = 1 month of a 72-month loan
assert FLOATS == 72


# ------------------------------------------------------------------ on-screen text (exactly as drawn)
def usd(n):
    return f"${n:,}"


SHARE_TXT = f"{SHARE:.1f}%"                           # "29.1%"
assert SHARE_TXT == "29.1%"
NEG_TXT = usd(NEG)                                    # "$7,107"
PAYMENT_TXT = usd(PAYMENT)                            # "$952"
INTEREST_TXT = usd(INTEREST)                          # "$16,610"
APR_TXT = f"{APR:.1f}% APR"                           # "8.1% APR"
LONG_TXT = f"{LONG:.1f}%"                             # "91.2%"
TERM_TXT = f"{TERM}+ MONTHS"                          # "72+ MONTHS"
assert (NEG_TXT, PAYMENT_TXT, INTEREST_TXT, LONG_TXT) == ("$7,107", "$952", "$16,610", "91.2%")

Q_TXT = ["UNDERWATER ON", "YOUR CAR LOAN?"]           # the hook question (deck paint)
SHARE_SUB_TXT = "OF TRADE-INS TOWARD NEW CARS"
WHEN_TXT = "Q3 2026"
GRID_TXT = f"1 TILE = 1 TRADE-IN {MID} {RED_TILES} OF {TILES:,}"     # "1 TILE = 1 TRADE-IN · 291 OF 1,000"
NEG_HEAD_TXT = "OWED MORE THAN"
NEG_HEAD2_TXT = "THE CAR WAS WORTH"
NEG_SUB_TXT = "AVERAGE " + MID + " Q3 2026"
CHART_LOAN_TXT = "LOAN OWED"
CHART_CAR_TXT = "CAR'S VALUE"
CHART_GAP_TXT = "UNDERWATER"
CHART_NOTE_TXT = "ILLUSTRATION, NOT REAL DATA"
CHART_X_TXT = "YEARS OF THE LOAN"
ROLL_TXT = "OLD DEBT"
CASH_TXT = "UNLESS YOU PAY IT IN CASH"
OLD_CAR_TXT = "TRADED IN"
NEW_CAR_TXT = "NEW LOAN"
GHOST_TXT = "STILL PAYING FOR IT"
DAY1_TXT = "UNDERWATER FROM DAY ONE"
PAY_SUB_TXT = "A MONTH " + MID + " AVERAGE"
INT_SUB_TXT = "EST. INTEREST " + MID + " " + APR_TXT
WHO_TXT = "BUYERS WHO ROLLED IT IN " + MID + " Q3 2026"
LONG_SUB_TXT = f"OF THEM TOOK {TERM_TXT}"             # "OF THEM TOOK 72+ MONTHS"
ROPE_TXT = f"1 FLOAT = 1 MONTH {MID} {FLOATS} = 6 YEARS"
RULES_HEAD_TXT = "TRADE-IN RULES"
RULE1_TXT = "CHECK: PAYOFF vs. VALUE"
RULE2_TXT = "UNDER? KEEP DRIVING"
RULE3_TXT = "PAY IT DOWN FIRST"
NFA_TXT = "NOT FINANCIAL ADVICE"

# source lines (name + date)
SRC_Q3_TXT = "EDMUNDS " + MID + " OCT 21, 2026"
SRC_Q3Q_TXT = "EDMUNDS " + MID + " Q3 2026"
SRC_ADVICE_TXT = "EDMUNDS' ADVICE " + MID + " JUL & OCT 2026"

# ------------------------------------------------------------------ fixed lines
SOURCES_TXT = "Sources: Edmunds (Q3 2026, Oct 21, 2026) " + MID + " see description"
DISCLAIMER_TXT = "For education only " + MID + " not financial advice"

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper():
            print(f"{k:16s} {v}")
