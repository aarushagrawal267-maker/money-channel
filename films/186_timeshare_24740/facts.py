"""186_timeshare_24740: every figure the film may say or show (NEW topic, verified 2 Jan 2027 UTC).

THE STORY: ARDA, the US timeshare industry's own trade body, says the average timeshare sale in the US in 2025 was
$24,740 (the average price per sales transaction; all its sales figures are first-generation / developer sales), and
the average billed maintenance fee was $1,550 a year per weekly interval equivalent (one week owned). That fee was
$1,120 in 2021 (the report's own five-year series: 2021 $1,120, 2022 $1,170, 2023 $1,260, 2024 $1,480, 2025 $1,550).
Ten years of fees at 2025's level add $15,500 (10 x $1,550), before any increase; the FTC says these fees "typically
increase at rates that equal or exceed inflation". The twist: you're buying a week of vacation plus a bill that comes
every year, even if you don't go (FTC: "You'll have to pay fees and taxes, even if you don't use your timeshare").
Getting out: the FTC says it "might be hard, if not impossible, to sell a timeshare", "Don't assume you'll get back
what you paid", and "Start by contacting your timeshare company directly" (it also warns about exit scams).
Lesson: before you sign, count every year of fees and know the way out. Not financial advice.

SOURCES (opened and read 2 Jan 2027; text copies in scratch 186/src/)
  1. ARDA (American Resort Development Association) Research & Insights, "State of the Vacation Timeshare Industry:
     United States Study, 2026 Edition", EXECUTIVE SUMMARY (survey by Ernst & Young; 610 of 1,434 resorts responded),
     published June 23, 2026 (ARDA's listing; PDF created Jun 18, 2026):
     https://www.arda.org/wp-content/uploads/2026/06/2026-state-of-industry-executive-summary.pdf
     "In 2025, sales volume(1) was $10.7 billion, with an average transaction price of $24,740. ... the average billed
     maintenance fee was $1,550 per weekly interval equivalent."  KEY PERFORMANCE METRICS 2025: "Number of timeshare
     transactions 432,780", "Sales price per transaction $24,740", "Average maintenance fee per interval or interval
     equivalent $1,550". Footnote 1: "All sales discussed in the report are first generation or developer sales,
     unless otherwise noted." KEY TIMESHARE INDUSTRY TRENDS 2021 TO 2025, "Average Maintenance Fee": 2021 $1,120,
     2022 $1,170, 2023 $1,260, 2024 $1,480, 2025 $1,550 (read off the page image: each year sits over its value).
     "The average maintenance fees increased 4.7% in 2025."
  2. The same study, FULL REPORT (47 pages), June 23, 2026:
     https://www.arda.org/wp-content/uploads/2026/06/2026-state-of-industry-full-report.pdf
     Figure 2.1 (the same metrics), Figures ES.1 / 3.1 (the same 2021-2025 series, years on each value), p. 16:
     "The average annual maintenance fee(15) billed was $1,550 per interval." Footnote 15: "This is the average
     maintenance fee billed to owners annually including contributions to reserves but excluding taxes and special
     assessments." p. 19: maintenance fees "Between 2022 and 2024 ... increased more than in prior years, likely due
     to overall inflation and rising insurance costs". p. 20 (Figure 3.2): overall industry metrics "may be impacted
     by changes to the respondent pool in a given year ... particularly maintenance fees and average transaction
     price" (resorts reporting both years: $1,436 -> $1,496, +4.2%). Weekly intervals are "seven nights worth of
     vacation time". The report does NOT state "17.5%" anywhere (the lead's press-release figure is dropped).
  3. US Federal Trade Commission, Consumer Advice, "Timeshares, Vacation Clubs, and Related Scams" (dated December
     2023 on the page; read 2 Jan 2027 with WebFetch twice, same words both times; curl gets a 404 from this machine):
     https://consumer.ftc.gov/articles/timeshares-vacation-clubs-and-related-scams
     "Most timeshares have an annual maintenance fee." "Those fees typically increase at rates that equal or exceed
     inflation, so ask whether your plan has a fee cap." "You'll have to pay fees and taxes, even if you don't use your
     timeshare." "The truth is, the timeshare market is overcrowded, and it might be hard, if not impossible, to sell a
     timeshare." "Don't assume you'll get back what you paid for your timeshare." "Want to explore your exit options?
     Start by contacting your timeshare company directly." Section heading: "How To Avoid Timeshare Exit Scams".
     "Find out the true cost." "You're committing to paying thousands of dollars - potentially for decades or for the
     rest of your life."

  Newer ARDA publications checked (none replaces the figures above):
   - "Financial Performance: A Survey of Timeshare & Vacation Ownership Companies, 2026 Edition" (executive summary,
     PDF created Jul 29, 2026; https://www.arda.org/wp-content/uploads/2026/08/2026-financial-performance-executive-
     summary.pdf): 2025 again, FIVE companies only ("weighted average transaction value $28,435"; new owners $20,382):
     a different sample and measure, not the industry-wide average.
   - "Pulse Survey, six months ended June 30, 2026" (results as of Jul 30, 2026; PDF created Aug 28, 2026;
     https://www.arda.org/wp-content/uploads/2026/08/2026-h1-pulse-report.pdf): 8 companies, weighted average
     transaction value $27,666 (Q1 2026) / $28,078 (Q2 2026); it says it "is not intended to be relied upon by any
     person or entity other than the ARDA International Foundation"; no maintenance-fee figure. Not used.
   - No later State of the Industry edition before 2 Jan 2027 (the 2026 edition covers calendar 2025).

  Leads checked:
   - "2025: sales volume $10.7 billion; average transaction price $24,740; average billed maintenance fee $1,550 per
     weekly interval equivalent; occupancy 79.9%": CONFIRMED word for word (1). $10.7B / 432,780 = $24,724 (asserted
     within 0.1% of the published $24,740; the $10.7B is rounded). Occupancy and sales volume are not used.
   - "fee series $1,120, $1,170, $1,260, $1,480, $1,550": CONFIRMED with years 2021-2025 (1, 2).
   - "Average maintenance fees rose 17.5% in 2024" (press release): DROPPED (ARDA's report does not state it).
   - "Ten years of fees at today's level = $15,500": computed, 10 x $1,550 (asserted), labelled "at 2025's level,
     before any increases"; no projected rise is shown.
"""

# ------------------------------------------------------------------ sources
ARDA_NAME = "ARDA (the US timeshare industry's trade body), 'State of the Vacation Timeshare Industry: United States Study, 2026 Edition' (executive summary)"
ARDA_URL = "https://www.arda.org/wp-content/uploads/2026/06/2026-state-of-industry-executive-summary.pdf"
ARDA_PUB = "June 23, 2026"
ARDA_FULL_NAME = "ARDA, 'State of the Vacation Timeshare Industry: United States Study, 2026 Edition' (full report)"
ARDA_FULL_URL = "https://www.arda.org/wp-content/uploads/2026/06/2026-state-of-industry-full-report.pdf"
FTC_NAME = "US Federal Trade Commission, Consumer Advice: 'Timeshares, Vacation Clubs, and Related Scams'"
FTC_URL = "https://consumer.ftc.gov/articles/timeshares-vacation-clubs-and-related-scams"
FTC_PUB = "December 2023"

# ------------------------------------------------------------------ figures (1, 2): calendar 2025, US
YEAR = 2025
PRICE = 24_740                     # "Sales price per transaction" / "average transaction price", 2025, $ (1)
TRANSACTIONS = 432_780             # "Number of timeshare transactions", 2025 (1)
SALES_VOLUME = 10.7e9              # "Sales volume $10.7 billion", 2025 (1) (rounded; used only in the check below)
FEE = 1_550                        # "average billed maintenance fee ... per weekly interval equivalent", 2025, $ a year (1)
FEES = {2021: 1_120, 2022: 1_170, 2023: 1_260, 2024: 1_480, 2025: 1_550}    # "Average Maintenance Fee" series (1, 2)
FEE_PCT_2025_PUB = 4.7             # "The average maintenance fees increased 4.7% in 2025." (1)
FEE_2021 = FEES[2021]

# ------------------------------------------------------------------ checks and computed figures (asserted)
assert FEES[YEAR] == FEE
assert abs(SALES_VOLUME / TRANSACTIONS - PRICE) / PRICE < 0.001          # $24,724 vs the published $24,740
assert round((FEES[2025] - FEES[2024]) / FEES[2024] * 100, 1) == FEE_PCT_2025_PUB   # 4.73% -> 4.7%
assert list(FEES) == [2021, 2022, 2023, 2024, 2025] and all(
    FEES[y + 1] > FEES[y] for y in range(2021, 2025))                    # it only went up, 2021-2025
YEARS = 10
TEN_YEARS = YEARS * FEE                                                  # $15,500, at 2025's level, no increases
assert TEN_YEARS == 15_500
FEE_RISE = FEE - FEE_2021                                                # $430 more a year than in 2021 (not shown)
assert FEE_RISE == 430
WEEKS = 52                                                               # weeks in a year (52 x 7 = 364 days)
assert WEEKS * 7 <= 365 < (WEEKS + 1) * 7

# ------------------------------------------------------------------ true scale (the towels, one scale)
# The price towel is PRICE long; the fee towel grows one stripe per year, each stripe FEE long: ten stripes are
# TEN_YEARS long, 62.7% of the price towel. The five series towels (2021-2025) share a second scale from $0.
TEN_SHARE = TEN_YEARS / PRICE
assert abs(TEN_SHARE - 0.6265) < 0.0001
ONE_SHARE = FEE / PRICE
assert abs(ONE_SHARE * YEARS - TEN_SHARE) < 1e-12

# ------------------------------------------------------------------ on-screen strings
DOT = " \u00b7 "
TIMES = "\u00d7"
LQ, RQ = "\u201c", "\u201d"
APOS = "\u2019"


def usd(v, d=0):
    return f"${v:,.{d}f}"


# A: the hook (frame 0; lines 1, 2, 13)
A_Q1 = "ARE TIMESHARES"
A_Q2 = "WORTH IT?"
A_BIG = usd(PRICE)                                                       # $24,740
A_KICK = "AVERAGE PRICE PER SALE"
A_NOTE = "US" + DOT + str(YEAR) + DOT + "SOLD BY DEVELOPERS" + DOT + "ARDA"
A_THEN = "THEN"
A_FEE = usd(FEE)                                                         # $1,550
A_EVERY = "EVERY YEAR"
A_FEE_NOTE = "AVERAGE MAINTENANCE FEE" + DOT + "PER WEEK OWNED" + DOT + str(YEAR)
assert (A_BIG, A_FEE) == ("$24,740", "$1,550")

# B: the source and the fee, year by year (lines 3, 4)
B_HEAD = "ARDA"
B_SUB = "THE TIMESHARE DEVELOPERS" + APOS + " TRADE BODY"
B_SUB2 = "AMERICAN RESORT DEVELOPMENT ASSOCIATION"
B_SRC = "STATE OF THE VACATION TIMESHARE INDUSTRY" + DOT + "2026 EDITION"
B_SRC2 = "PUBLISHED JUNE 23, 2026" + DOT + "FIGURES FOR " + str(YEAR)
B_KEY = "AVERAGE YEARLY FEE, PER WEEK OWNED"
B_ROWS = [(str(y), usd(v)) for y, v in FEES.items()]
B_NOTE = "EACH YEAR" + APOS + "S INDUSTRY AVERAGE" + DOT + "ARDA 2026 EDITION"
assert B_ROWS[0] == ("2021", "$1,120") and B_ROWS[-1] == ("2025", "$1,550")

# C: ten years at 2025's level (lines 5, 6) - the fee towel grows beside the price towel
C_HEAD = "10 YEARS AT " + str(YEAR) + APOS + "S LEVEL"
C_BIG = "+" + usd(TEN_YEARS)                                             # +$15,500
C_SUM = f"{YEARS} {TIMES} {usd(FEE)} = {usd(TEN_YEARS)}"                 # 10 x $1,550 = $15,500
C_NOTE = "BEFORE ANY INCREASES"
C_FTC1 = "FTC: FEES " + LQ + "TYPICALLY INCREASE AT RATES"
C_FTC2 = "THAT EQUAL OR EXCEED INFLATION" + RQ
C_KEY = "TO SCALE" + DOT + "1 STRIPE = 1 YEAR = " + usd(FEE)
C_PRICE = usd(PRICE)
assert (C_BIG, C_SUM) == ("+$15,500", "10 \u00d7 $1,550 = $15,500")

# D: the twist (lines 7, 8)
D_HEAD = "ONE WEEK A YEAR"
D_GRID = "1 WEEK OF " + str(WEEKS)
D_YOURS = "YOUR WEEK"
D_BILL = "+ A BILL EVERY YEAR"
D_EVEN = "EVEN IF YOU DON" + APOS + "T GO"
D_FTC = "FTC: " + LQ + "YOU" + APOS + "LL HAVE TO PAY FEES AND TAXES, EVEN IF YOU DON" + APOS + "T USE YOUR TIMESHARE" + RQ
D_ENV = "MAINTENANCE FEE"
D_ENV2 = "ANNUAL BILL"
D_PHOTO = "THE WEEK YOU BUY"

# E: getting out (lines 9, 10, 11): the FTC's own words
E_HEAD = "GETTING OUT?"
E_SALE = "FOR SALE"
E_Q1 = [LQ + "THE TIMESHARE MARKET IS", "OVERCROWDED, AND IT MIGHT", "BE HARD, IF NOT IMPOSSIBLE,",
        "TO SELL A TIMESHARE." + RQ]
E_Q2 = [LQ + "DON" + APOS + "T ASSUME YOU" + APOS + "LL GET BACK", "WHAT YOU PAID FOR YOUR", "TIMESHARE." + RQ]
E_Q3 = [LQ + "START BY CONTACTING YOUR", "TIMESHARE COMPANY DIRECTLY." + RQ]
E_SCAM = "BEWARE OF EXIT SCAMS"
E_SRC = "US FTC" + DOT + "CONSUMER ADVICE" + DOT + "DEC 2023"

# F: the lesson (lines 12, 13)
F_HEAD = "CHECK FIRST"
F_C1 = "ALL THE FEES, ALL THE YEARS"
F_C2 = "HOW YOU" + APOS + "D GET OUT"
F_NOTE = "NOT FINANCIAL ADVICE"
F_ILLU = "ILLUSTRATION"
F_DOC = "PURCHASE AGREEMENT"

# fixed lines (all film long)
SOURCES_TXT = "SOURCES: ARDA 2026 REPORT (TRADE BODY) \u00b7 US FTC \u00b7 SEE DESCRIPTION"
DISCLAIMER_TXT = "US FIGURES" + DOT + "EDUCATIONAL ONLY" + DOT + "NOT FINANCIAL ADVICE"

if __name__ == "__main__":
    print("facts OK:", A_BIG, A_FEE, C_BIG, C_SUM, f"ten years = {TEN_SHARE:.1%} of the price", B_ROWS)
