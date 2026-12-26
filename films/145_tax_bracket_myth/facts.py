"""145_tax_bracket_myth: every figure the film may say or show (NEW topic, new research, verified 26 Dec 2026).

THE STORY: for tax year 2026 (returns filed in 2027) a single filer pays 10% federal income tax on taxable income up to
$12,400, 12% on the part over $12,400 up to $50,400, and 22% only on the part over $50,400 (up to $105,700). At $55,000
of taxable income only the last $4,600 is taxed at 22%: 10% x 12,400 + 12% x 38,000 + 22% x 4,600 = $6,812, an average
of 12.4%. Each extra $100 above $50,400 costs $22 of federal income tax, so moving into a higher bracket cannot shrink
take-home pay (credit and benefit cliffs are a separate issue, said on screen). Lesson (the film's advice, not a
sourced fact): use the marginal rate for decisions and the average rate for budgeting.

PRIMARY SOURCES (opened 26 Dec 2026 with curl, HTTP 200; text read from the HTML / the PDF):
  1. IRS news release IR-2025-103, Oct. 9, 2025, "IRS releases tax inflation adjustments for tax year 2026, including
     amendments from the One, Big, Beautiful Bill":
     https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill
     - "The tax year 2026 adjustments described below generally apply to tax returns filed in 2027."
     - "For single taxpayers and married individuals filing separately, the standard deduction rises to $16,100 for tax
       year 2026"
     - "22% for incomes over $50,400 ($100,800 for married couples filing jointly); 12% for incomes over $12,400
       ($24,800 for married couples filing jointly). The lowest rate is 10% for incomes of single individuals with
       incomes of $12,400 or less"; "24% for incomes over $105,700"
  2. IRS Revenue Procedure 2025-32 (linked from the release; same date), section 4.01, TABLE 3 - Section 1(j)(2)(C),
     Unmarried Individuals: https://www.irs.gov/pub/irs-drop/rp-25-32.pdf
     - "Not over $12,400: 10% of the taxable income"
     - "Over $12,400 but not over $50,400: $1,240 plus 12% of the excess over $12,400"
     - "Over $50,400 but not over $105,700: $5,800 plus 22% of the excess over $50,400"
     - section 4.15 (standard deduction), Unmarried Individuals: $16,100
  The lead's own calculation (tax on $55,000 = $6,812, 12.4%) is re-done below from the rate schedule and checked
  against the schedule's own base amounts ($1,240, $5,800).

NOTE: these are the IRS tax RATE SCHEDULE figures. Returns with taxable income under $100,000 use the IRS Tax Table,
which works in $50 rows (tax computed at the middle of the row), so a return can show a few dollars more than the
schedule. Said in the description. Federal income tax only (no payroll or state tax).

Every number shown or spoken is a constant here with its source; anything computed is asserted. The *_TXT strings are
exactly what goes on screen, pinned to the constants. Importing this module re-runs every check (quietly; run it as a
script to print the figures). Currency: US dollars, tax year 2026, single filer.

The film's world is THE LECTURE THEATRE AFTER CLASS: a triple-tier sliding slate chalkboard on a board-formed concrete
wall, everything written in chalk. TRUE SCALE: on the chart taxable income runs UP (1 world px = $20) and the rate runs
ACROSS (1 percentage point = 75 world px), so each hatched band's AREA is that bracket's tax ($1,240 / $4,560 / $1,012),
and the flat 12.4% block has the same area as the bands ($6,812). The +$100 grid: 100 cells, 1 cell = $1, 22 shaded.
"""
from datetime import date

ACCESSED = date(2026, 12, 26)

# ------------------------------------------------------------------ the sources
IRS_RELEASE = "IR-2025-103"
IRS_DATE = date(2025, 10, 9)                 # "IR-2025-103, Oct. 9, 2025"
REV_PROC = "Rev. Proc. 2025-32"              # the rate tables behind the release (same date)
TAX_YEAR = 2026                              # "tax year 2026"
FILED_IN = 2027                              # "generally apply to tax returns filed in 2027"

# ------------------------------------------------------------------ 2026 single filer (IRS; Rev. Proc. 2025-32 Table 3)
RATE_1 = 10                                  # % "10% for incomes of single individuals with incomes of $12,400 or less"
TOP_1 = 12_400                               # USD taxable income, top of the 10% bracket
RATE_2 = 12                                  # % "12% for incomes over $12,400"
TOP_2 = 50_400                               # USD, top of the 12% bracket ("Over $12,400 but not over $50,400")
RATE_3 = 22                                  # % "22% for incomes over $50,400"
TOP_3 = 105_700                              # USD, top of the 22% bracket ("Over $50,400 but not over $105,700")
RATE_4 = 24                                  # % "24% for incomes over $105,700" (checked; not shown)
BASE_2 = 1_240                               # "$1,240 plus 12% of the excess over $12,400"
BASE_3 = 5_800                               # "$5,800 plus 22% of the excess over $50,400"
STD_DEDUCTION = 16_100                       # USD, single, tax year 2026 (release + Rev. Proc. 4.15)


def tax_2026_single(x):
    """Federal income tax from the 2026 single rate schedule (brackets 10 / 12 / 22 / 24 %; enough for x <= $201,775)."""
    assert 0 <= x <= 201_775
    edges = [(0, TOP_1, RATE_1), (TOP_1, TOP_2, RATE_2), (TOP_2, TOP_3, RATE_3), (TOP_3, 201_775, RATE_4)]
    return sum(max(0, min(x, hi) - lo) * r for lo, hi, r in edges) / 100


assert TOP_1 * RATE_1 / 100 == BASE_2                                   # the schedule's own base amounts
assert BASE_2 + (TOP_2 - TOP_1) * RATE_2 / 100 == BASE_3
assert tax_2026_single(TOP_1) == BASE_2 and tax_2026_single(TOP_2) == BASE_3

# ------------------------------------------------------------------ the worked example (own calculation from the schedule)
TAXABLE = 55_000                             # USD taxable income (the example; after deductions)
PART_1 = TOP_1                               # 12,400 taxed at 10%
PART_2 = TOP_2 - TOP_1                       # 38,000 taxed at 12%
PART_3 = TAXABLE - TOP_2                     # 4,600 taxed at 22% ("just the last $4,600")
assert (PART_1, PART_2, PART_3) == (12_400, 38_000, 4_600) and PART_1 + PART_2 + PART_3 == TAXABLE
assert TOP_2 < TAXABLE <= TOP_3                                          # $55,000 sits in the 22% bracket
TAX_1 = PART_1 * RATE_1 // 100               # 1,240
TAX_2 = PART_2 * RATE_2 // 100               # 4,560
TAX_3 = PART_3 * RATE_3 // 100               # 1,012
assert (TAX_1, TAX_2, TAX_3) == (1_240, 4_560, 1_012)
assert PART_1 * RATE_1 % 100 == PART_2 * RATE_2 % 100 == PART_3 * RATE_3 % 100 == 0   # whole dollars, no rounding
TAX = TAX_1 + TAX_2 + TAX_3                  # 6,812
assert TAX == 6_812 == tax_2026_single(TAXABLE) == BASE_3 + PART_3 * RATE_3 / 100
AVG = TAX / TAXABLE                          # 0.12385...
AVG_PCT = 12.4                               # said "twelve point four percent" (rounded to one decimal)
assert round(AVG * 100, 1) == AVG_PCT and 0.1238 < AVG < 0.1239
assert AVG_PCT < RATE_3                                                  # the average sits well under the bracket
MYTH_TAX = TAXABLE * RATE_3 // 100           # 12,100: the myth (22% on every dollar); NOT shown or said, checked only
assert MYTH_TAX == 12_100 and MYTH_TAX > TAX
GROSS = TAXABLE + STD_DEDUCTION              # 71,100 of income with only the standard deduction (description only)
assert GROSS == 71_100

# ------------------------------------------------------------------ the raise
RAISE = 100                                  # USD, one extra $100 of taxable income above the 22% line
RAISE_TAX = RAISE * RATE_3 // 100            # 22: "costs $22"
assert RAISE_TAX == 22 == tax_2026_single(TAXABLE + RAISE) - tax_2026_single(TAXABLE)
assert TAXABLE + RAISE <= TOP_3                                          # still inside the 22% bracket
assert RATE_3 < 100                                                      # a bracket never takes the whole extra dollar
GRID = 100                                   # the grid: 100 cells = the $100 raise (1 cell = $1)
GRID_TAX = RAISE_TAX * GRID // RAISE         # 22 cells shaded
assert GRID_TAX == 22

# ------------------------------------------------------------------ the film's own scale (drawn, not sourced)
USD_PER_PX = 20                              # the chart: 1 world px up = $20 of taxable income
PX_PER_PT = 75                               # the chart: 1 percentage point = 75 world px across
CHART_H = TAXABLE // USD_PER_PX              # 2,750 px up for $55,000
Y_1, Y_2 = TOP_1 // USD_PER_PX, TOP_2 // USD_PER_PX                      # 620, 2,520 px up
assert (CHART_H, Y_1, Y_2) == (2_750, 620, 2_520) and CHART_H * USD_PER_PX == TAXABLE
# a band's area (px^2) = height (dollars / USD_PER_PX) x width (points x PX_PER_PT) = tax x AREA_PER_USD
AREA_PER_USD = PX_PER_PT * 100 / USD_PER_PX            # px^2 per dollar of tax (= 375)
assert abs(Y_1 * RATE_1 * PX_PER_PT - TAX_1 * AREA_PER_USD) < 1e-6
assert abs((Y_2 - Y_1) * RATE_2 * PX_PER_PT - TAX_2 * AREA_PER_USD) < 1e-6
assert abs((CHART_H - Y_2) * RATE_3 * PX_PER_PT - TAX_3 * AREA_PER_USD) < 1e-6
AVG_W = TAX * AREA_PER_USD / CHART_H         # the flat block's width in px (12.385 points)
assert abs(AVG_W - AVG * 100 * PX_PER_PT) < 1e-6

# ------------------------------------------------------------------ what goes on screen
DASH = "\u2013"
TIMES = "\u00d7"
ARROW = "\u2192"
MID = "\u00b7"


def usd(v):
    return f"${v:,}"


R1_TXT, R2_TXT, R3_TXT = f"{RATE_1}%", f"{RATE_2}%", f"{RATE_3}%"       # "10%", "12%", "22%"
AVG_TXT = f"{AVG_PCT}%"                                                   # "12.4%"
AVG_PH = "?"                                                              # the placeholder until "twelve point four"
TOP_1_TXT, TOP_2_TXT, TOP_3_TXT = usd(TOP_1), usd(TOP_2), usd(TOP_3)      # "$12,400", "$50,400", "$105,700"
TAXABLE_TXT = usd(TAXABLE)                                                # "$55,000"
PART_3_TXT = usd(PART_3)                                                  # "$4,600"
TAX_1_TXT, TAX_2_TXT, TAX_3_TXT = usd(TAX_1), usd(TAX_2), usd(TAX_3)      # "$1,240", "$4,560", "$1,012"
TAX_TXT = usd(TAX)                                                        # "$6,812"
STD_TXT = usd(STD_DEDUCTION)                                              # "$16,100"
ZERO_TXT = "$0"
RAISE_TXT = f"+{usd(RAISE)}"                                              # "+$100"
RAISE_TAX_TXT = f"${RAISE_TAX}"                                           # "$22"
SUM_TXT = f"{TAX_1_TXT} + {TAX_2_TXT} + {TAX_3_TXT}"                      # "$1,240 + $4,560 + $1,012"
DIV_TXT = f"{TAX_TXT} \u00f7 {TAXABLE_TXT}"                               # "$6,812 ÷ $55,000"
R3_RANGE_TXT = f"22% BRACKET: {TOP_2_TXT} {DASH} {TOP_3_TXT}"             # "22% BRACKET: $50,400 – $105,700"
YEAR_TXT = f"TAX YEAR {TAX_YEAR}"                                         # "TAX YEAR 2026"
FILED_TXT = f"FILED IN {FILED_IN}"                                        # "FILED IN 2027"
HOOK_KICKER_TXT = f"{TAX_YEAR} {MID} US FEDERAL {MID} SINGLE {MID} {TAXABLE_TXT} TAXABLE"
CHART_HEAD_TXT = f"{YEAR_TXT} {MID} SINGLE FILER"
CHART_SRC_TXT = f"IRS {IRS_RELEASE} {MID} {REV_PROC} {MID} OCT 9, 2025"
STD_NOTE_TXT = f"TAXABLE = INCOME AFTER DEDUCTIONS (STANDARD: {STD_TXT})"
GRID_KEY_TXT = f"1 SQUARE = $1"
SOURCES_TXT = f"Sources: IRS {IRS_RELEASE} & {REV_PROC} (Oct 9, 2025) {MID} see description"
DISCLAIMER_TXT = f"Federal income tax only {MID} For education, not financial advice"
CLIFF_TXT = "BRACKETS ONLY: CREDIT AND BENEFIT CLIFFS ARE A SEPARATE ISSUE"

assert (R1_TXT, R2_TXT, R3_TXT, AVG_TXT) == ("10%", "12%", "22%", "12.4%")
assert (TOP_1_TXT, TOP_2_TXT, TOP_3_TXT, TAXABLE_TXT, PART_3_TXT) == ("$12,400", "$50,400", "$105,700", "$55,000", "$4,600")
assert (TAX_1_TXT, TAX_2_TXT, TAX_3_TXT, TAX_TXT, STD_TXT) == ("$1,240", "$4,560", "$1,012", "$6,812", "$16,100")
assert (RAISE_TXT, RAISE_TAX_TXT) == ("+$100", "$22")
assert sum(int(s.strip(" $").replace(",", "")) for s in SUM_TXT.split("+")) == TAX
assert IRS_DATE.strftime("%b %-d, %Y").upper() in CHART_SRC_TXT
assert date(2027, 1, 8).weekday() == 4                     # airs Friday 8 Jan 2027

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper():
            print(f"{k:16s} {v}")
