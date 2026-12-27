"""155_net_worth_median_vs_average: every figure the film may say or show (NEW topic, new research, verified 27 Dec 2026).

THE STORY: the Federal Reserve's 2025 Survey of Consumer Finances (results published 9 Oct 2026) found that the mean
("average") US family had a net worth of $1,241,500 ($1.24 million) in 2025, but the median ("typical") family had
$215,900. Line every family up from lowest to highest net worth: the median is the family in the middle; the mean is
all the wealth divided evenly. The richest tenth of families (by net worth) average $8,975,200 each, which pulls the
mean far up: the 75th-percentile family has $812,800, still below the mean, so at least three in four families have
less than the "average". By age of the family head, the median runs from $33,000 (under 35) to $504,900 (75 or
older). Net worth = assets minus debts (the Fed: "the difference between families' gross assets and their
liabilities"). Lesson: compare yourself with the median for your age, not with the average.

All dollar figures are the Fed's, inflation-adjusted to 2025 dollars (CPI-U-RS), from the 2025 survey.

SOURCES (all opened 27 Dec 2026; copies in the scratchpad 155/src/):
  1. Federal Reserve Board, press release "Federal Reserve Board releases results of the 2025 Survey of Consumer
     Finances", October 09, 2026: https://www.federalreserve.gov/newsevents/pressreleases/other20261009a.htm
     "Between 2022 and 2025, real median net worth rose by 2 percent to $215,900, while real mean net worth rose by
     7 percent to $1.24 million."
  2. Federal Reserve Board, "Changes in U.S. Family Finances from 2022 to 2025: Evidence from the Survey of Consumer
     Finances" (Research & Analysis, October 2026). Web: https://www.federalreserve.gov/publications/october-2026-changes-in-us-family-finances-from-2022-to-2025.htm
     PDF: https://www.federalreserve.gov/publications/files/scf26.pdf
     a. Footnote 4: "all dollar amounts from the SCF are adjusted to 2025 dollars using the 'current methods' version
        of the consumer price index for all urban consumers (CPI-U-RS)".
     b. Table 2 "Family median and mean net worth, by selected characteristics of families, 2022 and 2025 surveys",
        thousands of 2025 dollars, 2025 column: All families median 215.9, mean 1,241.5. Age of reference person:
        less than 35 median 33.0 (-23 % from 2022); 35-44 155.6; 45-54 253.7; 55-64 411.9; 65-74 431.3; 75 or more
        504.9 (+37 %). Percentile of net worth 90-100: median 4,935.2, mean 8,975.2. Note: "Net worth is the
        difference between families' gross assets and their liabilities."
     c. Text, p. 11: "real median net worth increased 2 percent to $215,900 and real mean net worth rose 7 percent to
        $1,241,500 (table 2)"; p. 13: "Families younger than 35 saw median net worth decrease 23 percent to $33,000";
        "families aged 75 or older had the largest net worth".
     d. Table A.2 "Distribution of usual income and net worth by survey year, selected percentiles", 2025: percentile
        of net worth 25 = 27,900; 50 = 215,900; 75 = 812,800; 90 = 2,539,200.
  Leads from the brief, checked:
   - Fed press release (2026-10-09): $215,900 (+2 %), $1.24 million (+7 %): CONFIRMED (1).
   - Fed report (2026-10): CONFIRMED; it is the primary basis for every figure here (2).
   - CBS News, Aimee Picchi, Oct 9, 2026 (https://www.cbsnews.com/news/fed-data-americans-over-75-richest/): "median
     net worth of $504,000 in 2025" for families headed by someone 75 or older: the Fed's own Table 2 says 504.9
     thousand, so the film uses $504,900 (CHANGED). Under 35 "plunge 23%" to $33,000: CONFIRMED by (2b, 2c).

Every number shown or spoken is a constant here with its source; anything computed is asserted. The *_TXT strings are
exactly what goes on screen. Importing this module re-runs every check.

The film's world is THE CHECK-UP ROOM AFTER HOURS (make_board.py, scene.py). TRUE SCALE: on the wall, height is net
worth, 1 world px = $500 (WALL_USD_PER_PX), the same everywhere: the median post is 432 px tall, the average line 2,483 px
up, the richest tenth's post 17,950 px (41.6 times the median).
"""
from datetime import date

ACCESSED = date(2026, 12, 27)
MID = "\u00b7"

# ------------------------------------------------------------------ sources (name, url, date)
PR_NAME = "Federal Reserve Board press release, 2025 Survey of Consumer Finances"
PR_URL = "https://www.federalreserve.gov/newsevents/pressreleases/other20261009a.htm"            # (1)
PR_DATE = date(2026, 10, 9)
REPORT_NAME = "Changes in U.S. Family Finances from 2022 to 2025: Evidence from the Survey of Consumer Finances"
REPORT_URL = "https://www.federalreserve.gov/publications/october-2026-changes-in-us-family-finances-from-2022-to-2025.htm"
REPORT_PDF = "https://www.federalreserve.gov/publications/files/scf26.pdf"                       # (2)
REPORT_MONTH = "October 2026"
CBS_URL = "https://www.cbsnews.com/news/fed-data-americans-over-75-richest/"                     # lead, Oct 9, 2026
SURVEY_YEAR = 2025
DOLLARS = "2025 dollars"                       # (2a) CPI-U-RS
assert PR_DATE.weekday() == 4                  # "on Friday": 9 Oct 2026 was a Friday

# ------------------------------------------------------------------ all families, 2025 (1), (2b), (2c)
MEDIAN = 215_900                               # real median family net worth, 2025
MEAN = 1_241_500                               # real mean family net worth, 2025 ("$1.24 million" in (1))
MEDIAN_2022, MEAN_2022 = 211_100, 1_164_100    # (2b) 2022 column, 2025 dollars (not shown)
assert round(100 * (MEDIAN / MEDIAN_2022 - 1)) == 2           # "+2 percent"   (not said)
assert round(100 * (MEAN / MEAN_2022 - 1)) == 7               # "+7 percent"   (not said)
assert f"{MEAN / 1e6:.2f}" == "1.24"                          # "$1.24 million"
RATIO = MEAN / MEDIAN                                         # 5.75: the average is 5.75 times the median (not said)
assert 5.7 < RATIO < 5.8

# ------------------------------------------------------------------ the line-up of families (2b), (2d)
P25, P50, P75, P90 = 27_900, 215_900, 812_800, 2_539_200      # (2d) net worth at these percentiles, 2025
assert P50 == MEDIAN
assert P75 < MEAN < P90               # the mean sits above the 75th-percentile family: >= 3 in 4 families are below it
TOP10_MEAN = 8_975_200                # (2b) mean net worth of the top 10 % of families by net worth
TOP10_MEDIAN = 4_935_200              # (2b) (not shown)
assert 8_900_000 < TOP10_MEAN < 9_000_000                     # "almost nine million dollars each"
assert TOP10_MEAN / MEDIAN > 41                               # the richest tenth's post is 41.6 x the median's
# the top tenth alone: 10 % x $8.98M = $0.90M of the $1.24M mean (72 %): why it pulls the mean up (not said)
assert 0.70 < 0.10 * TOP10_MEAN / MEAN < 0.74

# ------------------------------------------------------------------ by age of the family head, medians (2b), (2c)
AGE = [("UNDER 35", 33_000), ("35\u201344", 155_600), ("45\u201354", 253_700), ("55\u201364", 411_900),
       ("65\u201374", 431_300), ("75+", 504_900)]
AGE_UNDER35 = AGE[0][1]               # $33,000, -23 % since 2022 (said: "thirty-three thousand dollars")
AGE_75UP = AGE[-1][1]                 # $504,900, +37 % since 2022 (said: "five hundred four thousand, nine hundred")
assert AGE_UNDER35 == 33_000 and AGE_75UP == 504_900
assert AGE_75UP == max(v for _, v in AGE)                     # the oldest group has the highest median
assert AGE_UNDER35 == min(v for _, v in AGE)
assert round(100 * (AGE_UNDER35 / 42_700 - 1)) == -23        # (2b) 2022: 42.7 (not said)
assert round(100 * (AGE_75UP / 367_300 - 1)) == 37           # (2b) 2022: 367.3 (not said)
CBS_75UP = 504_000                                           # the lead's figure: NOT used (the Fed says 504.9 thousand)
assert CBS_75UP != AGE_75UP

# ------------------------------------------------------------------ the TRUE-SCALE wall: height = net worth
WALL_USD_PER_PX = 500.0               # 1 world px of height = $500, everywhere on the wall


def h(usd):
    """Height in world px of a net worth on the wall."""
    return usd / WALL_USD_PER_PX


assert round(h(MEDIAN)) == 432 and round(h(MEAN)) == 2483 and round(h(TOP10_MEAN)) == 17950
assert round(h(TOP10_MEAN) / h(MEDIAN), 1) == 41.6

# ------------------------------------------------------------------ on-screen text (exactly as drawn)


def usd(v):
    return f"${v:,.0f}"


MEAN_TXT = f"${MEAN / 1e6:.2f}M"                 # "$1.24M"
MEDIAN_TXT = usd(MEDIAN)                         # "$215,900"
P75_TXT = usd(P75)                               # "$812,800"
TOP10_TXT = f"${TOP10_MEAN / 1e6:.2f}M"          # "$8.98M"
AGE_TXT = [(a, usd(v)) for a, v in AGE]          # "$33,000" ... "$504,900"
assert (MEAN_TXT, MEDIAN_TXT, P75_TXT, TOP10_TXT) == ("$1.24M", "$215,900", "$812,800", "$8.98M")
assert AGE_TXT[0][1] == "$33,000" and AGE_TXT[-1][1] == "$504,900"
NUM_PH = "$???,???"                              # a blank figure until it is spoken
NUM_PH_M = "$?.??M"

Q_TXT = ["IS THE TYPICAL", "US FAMILY A", "MILLIONAIRE?"]          # the hook question (3 lines)
AVG_LBL = "AVERAGE"
MED_LBL = "MEDIAN"
SRC_TXT = "ONE SOURCE: FEDERAL RESERVE"
SRC_SUB = "SURVEY OF CONSUMER FINANCES " + MID + " 2025 SURVEY " + MID + " PUBLISHED OCT 2026"

LINE_HEAD = ["100 US FAMILIES", "IN A ROW"]
LINE_SUB = "FROM LOWEST NET WORTH TO HIGHEST"
MIDDLE_LBL = "THE MIDDLE FAMILY"
AVG_LINE_LBL = "AVERAGE " + MEAN_TXT
AVG_LINE_SUB = "ALL THE WEALTH \u00f7 ALL THE FAMILIES"
TOP_LBL = "RICHEST 10%"
TOP_SUB = "AVERAGE, EACH"
P75_LBL = "FAMILY NO. 75"
BELOW_TXT = ["3 IN 4 FAMILIES", "SIT UNDER THE AVERAGE"]
LINE_NOTE = "FED SCF 2025 " + MID + " TABLES 2 + A.2 " + MID + " 2025 DOLLARS"
SCALE_TXT = "HEIGHT = NET WORTH, TO SCALE"

CHART_HEAD = "NET-WORTH-FOR-AGE CHART"
CHART_SUB = "MEDIAN US FAMILY " + MID + " BY AGE OF THE HEAD " + MID + " 2025"
CHART_NOTE = "FED SCF 2025 " + MID + " TABLE 2 " + MID + " 2025 DOLLARS"

FORM_HEAD = "NET WORTH CHECK-UP"
FORM_ROWS = [("ASSETS", "HOME, SAVINGS, RETIREMENT, CAR"), ("\u2212 DEBTS", "MORTGAGE, LOANS, CARDS"),
             ("= NET WORTH", "")]
YOU_TXT = "you?"

# ------------------------------------------------------------------ fixed lines
SOURCES_TXT = "Sources: Federal Reserve, 2025 Survey of Consumer Finances (Oct 2026) " + MID + " see description"
DISCLAIMER_TXT = "2025 dollars " + MID + " for education only " + MID + " not financial advice"

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper():
            print(f"{k:24s} {v}")
