"""158_amazon_aws_profit: every figure the film may say or show (NEW topic, new research, verified 27 Dec 2026).

THE STORY: most people picture Amazon as boxes on the doorstep, and the store side (Amazon's North America and
International segments: retail sales, sellers, advertising and subscriptions such as Prime) did bring in most of the
sales in 2025: $588.2 billion of $716.9 billion. But Amazon Web Services (AWS), which sells computing power, storage
and databases on demand to other organisations, made $128.7 billion of sales (18%) and $45.6 billion of the company's
$80.0 billion operating income (57%). Why: every $100 of AWS sales left about $35 of operating income; every $100 of
store-side sales, about $6. Lesson: to understand a company, follow the profit, not the sales.

SOURCES (both opened 27 Dec 2026):
  1. Amazon.com, Inc., "Amazon.com Announces Fourth Quarter Results" (news release), FEB 5, 2026:
     https://ir.aboutamazon.com/news-release/news-release-details/2026/Amazon-com-Announces-Fourth-Quarter-Results/default.aspx
     "Net sales increased 12% to $716.9 billion in 2025, compared with $638.0 billion in 2024."
     "North America segment sales increased 10% year-over-year to $426.3 billion."
     "International segment sales increased 13% year-over-year to $161.9 billion"
     "AWS segment sales increased 20% year-over-year to $128.7 billion."
     "Operating income increased to $80.0 billion in 2025, compared with $68.6 billion in 2024."
     "North America segment operating income was $29.6 billion, compared with operating income of $25.0 billion in 2024."
     "International segment operating income was $4.7 billion, compared with an operating income of $3.8 billion in 2024."
     "AWS segment operating income was $45.6 billion, compared with operating income of $39.8 billion in 2024."
  2. Amazon.com, Inc., Form 10-K for the fiscal year ended December 31, 2025 (in the "Amazon 2025 Annual Report"),
     signed FEB 5, 2026: https://s2.q4cdn.com/299287126/files/doc_financials/2026/ar/Amazon-2025-Annual-Report.pdf
     (SEC: https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm)
     Note 10, Segment Information (in millions), year ended Dec 31, 2025:
       North America  net sales 426,305  operating income 29,619
       International  net sales 161,894  operating income  4,750
       AWS            net sales 128,725  operating income 45,606
       Consolidated   net sales 716,924  operating income 79,975
     "The North America segment primarily consists of amounts earned from retail sales of consumer products (including
     from sellers) and advertising and subscription services through North America-focused online and physical stores."
     (International: the same "through internationally-focused online stores".)
     "The AWS segment consists of amounts earned from global sales of compute, storage, database, and other services for
     start-ups, enterprises, government agencies, and academic institutions."
     Net sales by group, 2025 (in millions): Advertising services 68,635; Subscription services 49,619 ("fees associated
     with Amazon Prime memberships ..."). (Shown only as words: "ads", "Prime".)
  Leads from the brief, checked:
   - 2025 net sales $716.9B: NA $426.3B, International $161.9B, AWS $128.7B (+20%): CONFIRMED (1), exact in (2).
   - 2025 operating income $80.0B; AWS $45.6B (vs $39.8B in 2024): CONFIRMED (1), exact in (2).
   - "AWS 128.7/716.9 = 18% of sales; 45.6/80.0 = 57% of operating income (segment vs consolidated, an
     approximation)": CONFIRMED 18% and 57%. Not an approximation after all: the 10-K's three segment operating incomes
     add up exactly to the consolidated $79,975 million (asserted below), so AWS's share is 57.0% of the whole.
   - "shopping ... $588 billion": CONFIRMED as North America + International = $588.2B (said "stores, ads and
     Prime": the 10-K says those segments are retail sales incl. sellers, advertising and subscription services).
   - Added (computed from (2)): operating income per $100 of sales: AWS $35.43 ("about $35"), North America +
     International $5.84 ("about $6").
  Timing: Amazon's 2026 results come in early Feb 2027, after the air date (Wed 13 Jan 2027): FY2025 is the latest full
  year on air day. Every figure is labelled FY2025 on screen.

Every number shown or spoken is a constant here with its source; anything computed is asserted. The *_TXT strings are
exactly what goes on screen. Importing this module re-runs every check.

THE WORLD: THE COLD AISLE (make_board.py, scene.py): a data hall at night seen from above. TRUE SCALE: one floor square
= $1 billion. 2025 sales are a field of 716.9 squares (27 to a row): 128.7 glowing cold-blue perforated squares (AWS)
and 588.2 squares with a parcel on them (stores, ads and Prime). The yellow fibre run leads to the operating income at
the SAME scale: 80.0 squares (10 to a row), 45.6 blue and 34.4 parcels. Then two 10 x 10 grids of $1 squares: what
$100 of sales leaves as operating income: 35.4 blue squares (AWS), 5.8 parcel squares (stores, ads and Prime).
"""
from datetime import date

ACCESSED = date(2026, 12, 27)
MID = "\u00b7"
APPROX = "\u2248"

# ------------------------------------------------------------------ sources (name, url, date)
REL_NAME = "Amazon.com, Inc.: Amazon.com Announces Fourth Quarter Results (news release)"
REL_URL = ("https://ir.aboutamazon.com/news-release/news-release-details/2026/"
           "Amazon-com-Announces-Fourth-Quarter-Results/default.aspx")                                  # (1)
REL_DATE = date(2026, 2, 5)
TENK_NAME = "Amazon.com, Inc.: Form 10-K for 2025 (Amazon 2025 Annual Report), Note 10 Segment Information"
TENK_URL = "https://s2.q4cdn.com/299287126/files/doc_financials/2026/ar/Amazon-2025-Annual-Report.pdf"  # (2)
TENK_SEC_URL = "https://www.sec.gov/Archives/edgar/data/1018724/000101872426000004/amzn-20251231.htm"
TENK_DATE = date(2026, 2, 5)
assert REL_DATE == TENK_DATE
FY = 2025
AIR = date(2027, 1, 13)
assert AIR.weekday() == 2                                   # a Wednesday (IST); results for 2026 come in Feb 2027

# ------------------------------------------------------------------ the 10-K, in $ millions (2)
NA_SALES, INTL_SALES, AWS_SALES, TOTAL_SALES = 426_305, 161_894, 128_725, 716_924
NA_OI, INTL_OI, AWS_OI, TOTAL_OI = 29_619, 4_750, 45_606, 79_975
assert NA_SALES + INTL_SALES + AWS_SALES == TOTAL_SALES     # the three segments are the whole company ...
assert NA_OI + INTL_OI + AWS_OI == TOTAL_OI                 # ... for operating income too (no unallocated rest)
AWS_SALES_2024, AWS_OI_2024 = 107_556, 39_834               # (2); the release: "$39.8 billion" in 2024
assert round(AWS_SALES / AWS_SALES_2024 - 1, 2) == 0.20     # "+20%" (1)

# ------------------------------------------------------------------ the release's rounded figures, $ billions (1)
TOTAL_SALES_B = 716.9
AWS_SALES_B = 128.7
NA_SALES_B, INTL_SALES_B = 426.3, 161.9
TOTAL_OI_B = 80.0
AWS_OI_B = 45.6
NA_OI_B, INTL_OI_B = 29.6, 4.7
for b, m in ((TOTAL_SALES_B, TOTAL_SALES), (AWS_SALES_B, AWS_SALES), (NA_SALES_B, NA_SALES), (INTL_SALES_B, INTL_SALES),
             (TOTAL_OI_B, TOTAL_OI), (AWS_OI_B, AWS_OI), (NA_OI_B, NA_OI)):
    assert round(m / 1000, 1) == b, (b, m)
assert abs(INTL_OI / 1000 - INTL_OI_B) <= 0.05 + 1e-9        # 4.750 -> the release writes "$4.7 billion"

# ------------------------------------------------------------------ the store side = North America + International
STORE_SALES = NA_SALES + INTL_SALES                         # 588,199
STORE_OI = NA_OI + INTL_OI                                  # 34,369
STORE_SALES_B = round(STORE_SALES / 1000, 1)                # 588.2
assert STORE_SALES_B == 588.2 and round(STORE_SALES / 1000) == 588           # said "five hundred eighty-eight billion"
assert round(NA_SALES_B + INTL_SALES_B, 1) == STORE_SALES_B
assert round(AWS_SALES_B + STORE_SALES_B, 1) == TOTAL_SALES_B                 # 128.7 + 588.2 = 716.9
STORE_OI_B = round(TOTAL_OI_B - AWS_OI_B, 1)                # 34.4 (80.0 - 45.6); exact: 34.369
assert STORE_OI_B == 34.4 and round(STORE_OI / 1000, 1) == 34.4

# ------------------------------------------------------------------ the two shares (the hook)
AWS_SALES_SHARE = AWS_SALES / TOTAL_SALES                   # 0.1796 -> 18%
AWS_OI_SHARE = AWS_OI / TOTAL_OI                            # 0.5703 -> 57%
assert round(100 * AWS_SALES_SHARE) == 18 and round(100 * AWS_OI_SHARE) == 57
assert round(100 * AWS_SALES_B / TOTAL_SALES_B) == 18 and round(100 * AWS_OI_B / TOTAL_OI_B) == 57   # same from (1)
assert AWS_SALES_SHARE < 0.2 and AWS_OI_SHARE > 0.5         # "less than a fifth of sales, well over half the profit"
SALES_PCT, OI_PCT = 18, 57

# ------------------------------------------------------------------ operating income per $100 of sales (computed)
AWS_PER100 = 100 * AWS_OI / AWS_SALES                       # $35.43
STORE_PER100 = 100 * STORE_OI / STORE_SALES                 # $5.84
assert round(AWS_PER100, 2) == 35.43 and round(STORE_PER100, 2) == 5.84
assert round(AWS_PER100) == 35 and round(STORE_PER100) == 6                  # "about $35", "about $6"
assert round(100 * AWS_OI_B / AWS_SALES_B) == 35 and round(100 * STORE_OI_B / STORE_SALES_B) == 6

# ------------------------------------------------------------------ TRUE SCALE: one floor square = $1 billion
SQ_COLS = 27                                                # the sales field: 27 squares to a row
SALES_SQ = TOTAL_SALES_B                                    # 716.9 squares: 128.7 blue + 588.2 parcels
AWS_SQ = AWS_SALES_B
STORE_SQ = STORE_SALES_B
assert abs(AWS_SQ + STORE_SQ - SALES_SQ) < 1e-9
SALES_ROWS = -(-int(SALES_SQ + 0.999) // SQ_COLS)           # 717 squares -> 27 rows (the last row: 15 and a 0.9)
assert SALES_ROWS == 27
OI_COLS = 10                                                # operating income: the same square, 10 to a row
OI_SQ = TOTAL_OI_B                                          # 80.0 squares: 45.6 blue + 34.4 parcels
AWS_OI_SQ = AWS_OI_B
assert abs(AWS_OI_SQ + STORE_OI_B - OI_SQ) < 1e-9
OI_ROWS = int(OI_SQ) // OI_COLS                             # 8 rows
assert OI_ROWS * OI_COLS == OI_SQ
assert 7 < SALES_SQ / OI_SQ < 9.5                           # the profit field is about a ninth of the sales field
PER100_SQ_AWS = round(AWS_PER100, 1)                        # 35.4 of 100 $1 squares (one square = $1)
PER100_SQ_STORE = round(STORE_PER100, 1)                    # 5.8 of 100
assert (PER100_SQ_AWS, PER100_SQ_STORE) == (35.4, 5.8)


def bn(v):
    return f"${v:.1f}B"


# ------------------------------------------------------------------ on-screen text (exactly as drawn)
Q_TXT = ["HOW DOES AMAZON", "REALLY MAKE MONEY?"]           # the hook question
HOOK_KICK = "AWS, ITS CLOUD ARM, IS"
HOOK_SALES = f"{SALES_PCT}%"
HOOK_OI = f"{OI_PCT}%"
HOOK_SALES_LAB = "OF SALES"
HOOK_OI_LAB = "OF OPERATING PROFIT"
HOOK_SRC = f"FY{FY} " + MID + " AMAZON 10-K + Q4 RESULTS, FEB 5, 2026"
assert HOOK_SALES == "18%" and HOOK_OI == "57%"

UNDER_TXT = "UNDER THE FLOOR"                               # line 2: the lifted tile, the cold light below
SEE_TXT = "WHAT PEOPLE SEE"                                 # line 3: the parcel

SALES_HEAD = bn(TOTAL_SALES_B).replace("B", " BILLION")     # "$716.9 BILLION"
SALES_PH = "$???.? BILLION"
assert SALES_HEAD == "$716.9 BILLION"
SALES_SUB = f"AMAZON NET SALES " + MID + f" FY{FY}"
SQ_KEY = "1 SQUARE = $1 BILLION"
STORE_LAB = "STORES, ADS & PRIME"
STORE_TXT = f"${round(STORE_SALES / 1000)}B"                # "$588B": as spoken (588.2 exact)
STORE_PH = "$???B"
assert STORE_TXT == "$588B"
STORE_SRC = "NORTH AMERICA + INTERNATIONAL SEGMENTS"
AWS_LAB = "AMAZON WEB SERVICES (AWS)"
AWS_SUB = "COMPUTING POWER, STORAGE, DATABASES"
AWS_TXT = bn(AWS_SALES_B)                                   # "$128.7B"
AWS_PH = "$???.?B"
assert AWS_TXT == "$128.7B"
AWS_PCT_TXT = f"{SALES_PCT}%"
AWS_PCT_LAB = "OF SALES"

FOLLOW_TXT = "FOLLOW THE PROFIT"
OI_HEAD = bn(TOTAL_OI_B)                                    # "$80.0B"
OI_PH = "$??.?B"
assert OI_HEAD == "$80.0B"
OI_SUB = "OPERATING PROFIT " + MID + f" FY{FY}"
OI_KEY = "SAME SCALE: 1 SQUARE = $1 BILLION"
AWS_OI_TXT = "AWS " + bn(AWS_OI_B)                          # "AWS $45.6B"
AWS_OI_PH = "AWS $??.?B"
assert AWS_OI_TXT == "AWS $45.6B"
OI_PCT_TXT = f"{OI_PCT}%"
OI_PCT_LAB = "OF OPERATING PROFIT"
STORE_OI_TXT = "STORES, ADS & PRIME " + bn(STORE_OI_B)      # "STORES, ADS & PRIME $34.4B" (80.0 - 45.6)
assert STORE_OI_TXT.endswith("$34.4B")

PER_HEAD = "OPERATING PROFIT"
PER_SUB = "FROM EVERY $100 OF SALES " + MID + f" FY{FY}"
PER_KEY = "1 SQUARE = $1"
PER_AWS_LAB = "AWS"
PER_STORE_LAB = "STORES, ADS & PRIME"
PER_AWS_TXT = f"{APPROX}${round(AWS_PER100)}"               # "≈$35"
PER_STORE_TXT = f"{APPROX}${round(STORE_PER100)}"           # "≈$6"
PER_AWS_PH, PER_STORE_PH = f"{APPROX}$??", f"{APPROX}$?"
assert PER_AWS_TXT == "\u2248$35" and PER_STORE_TXT == "\u2248$6"
PER_SRC = "OPERATING INCOME \u00f7 SALES, FROM AMAZON'S 10-K"

LESSON = ["FOLLOW THE PROFIT,", "NOT THE SALES"]
LESSON_LAB = "THE LESSON"
for s in LESSON + [LESSON_LAB, FOLLOW_TXT, UNDER_TXT, SEE_TXT, STORE_LAB, AWS_LAB, AWS_SUB, PER_AWS_LAB] + Q_TXT:
    assert not any(ch.isdigit() for ch in s), s

# ------------------------------------------------------------------ fixed lines
SOURCES_TXT = "Sources: Amazon 10-K + Q4 2025 results (Feb 5, 2026) " + MID + " see description"
DISCLAIMER_TXT = "For education only " + MID + " not financial advice"

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper() and not callable(v):
            print(f"{k:22s} {v}")
