"""164_bessembinder_4_percent_stocks: every figure the film may say or show (NEW topic, new research, verified
27 Dec 2026).

THE STORY: Finance professor Hendrik Bessembinder (Arizona State University, W. P. Carey School of Business) followed
the lifetime returns of every US common stock in the CRSP database from 1926 to 2016. Most of them, 58%, did worse
over their lives than one-month Treasury bills. The best-performing 4% of companies (1,092 of 25,332) explain the
entire net gain of the US stock market over T-bills (about $35 trillion); the other 96% together just matched
T-bills. Why: positive skew. A stock can only fall 100%, but a winner can rise many times over, so a few giant winners
carry thousands of losers (90 companies made more than half of the gain). Lesson: picking a handful of stocks risks
missing the few winners; broad diversification is how you make sure you own them.

SOURCES (opened 27 Dec 2026):
  1. Hendrik Bessembinder, "Do stocks outperform Treasury bills?", Journal of Financial Economics 129(3):440-457, 2018,
     doi 10.1016/j.jfineco.2018.06.004. Abstract read on EconPapers (RePEc):
     https://econpapers.repec.org/RePEc:eee:jfinec:v:129:y:2018:i:3:p:440-457
     "The majority of common stocks that have appeared in the Center for Research in Security Prices (CRSP) database
     since 1926 have lifetime buy-and-hold returns less than one-month Treasuries. When stated in terms of lifetime
     dollar wealth creation, the best-performing 4% of listed companies explain the net gain for the entire US stock
     market since 1926, as other stocks collectively matched Treasury bills. These results highlight the important role
     of positive skewness in the distribution of individual stock returns, attributable to skewness in monthly returns
     and to the effects of compounding. The results help to explain why poorly diversified active strategies most
     often underperform market averages."
     The full text (ScienceDirect, SSRN 2900447) refused this machine (403 / "Content Blocked"): the paper's own
     tables were NOT read. Counts come from (2) and (3), both published by the author's school.
  2. Bessembinder's data file, "U.S. Public Stock Market Wealth Creation Since 1926 by Company, Measured as of
     December 31, 2016" (wealthcreation16_0.xlsx), linked from his ASU research page "Do stocks outperform Treasury
     bills?" (W. P. Carey School of Business, no date shown):
     https://wpcarey.asu.edu/department-finance/faculty-research/do-stocks-outperform-treasury-bills
     file: https://wpcarey.asu.edu/sites/default/files/2021-10/wealthcreation16_0.xlsx
     Downloaded and counted 27 Dec 2026 (one row per company, CRSP Permco, sorted by lifetime wealth creation, which
     the paper measures against one-month T-bills): 25,332 companies; total $34,823,942 million; 10,669 companies
     with positive and 14,663 with negative lifetime wealth creation; the top 1,092 reach 99.998% of the total (the
     sheet's own "Cumulative % of Total" column: 0.99998 at row 1,092, 1.00013 at 1,093); the top 90 reach 50.15%.
     The same ASU page: "net wealth creation in the U.S. public stock markets since 1926 increased from $34.824
     trillion as of December 2016 to $47.381 trillion" (its 2019 update; not used on screen).
  3. ASU W. P. Carey News, "Do stocks outperform Treasury bills?" (infographic by Carson Kamp), 17 Sep 2018:
     https://news.wpcarey.asu.edu/20180917-do-stocks-outperform-treasury-bills
     "58 percent of the stocks failed to beat Treasury bill returns over their lives"; "Just over 4 percent of stocks
     are responsible for boosting the market's overall returns higher than those on Treasury bills."; "all of the $35
     trillion in wealth that stocks created over and above Treasury bills returns between 1926 and 2016 could be
     attributed to just 1,092 companies, or 4.3 percent of the nearly 26,000 stocks that have been traded in the
     markets. More than half of the $35 trillion came from just 90 companies, or less than one-third of 1 percent.";
     "the remaining 96 percent of stocks collectively matched one-month Treasury bills."; takeaways: "The results
     reinforce the desirability of having a well-diversified portfolio" and "The odds are that picking just a few
     stocks will lead to underperformance." Also: "evaluated lifetime returns to every U.S. common stock traded on the
     New York and American stock exchanges and the Nasdaq since 1926."
  4. ASU W. P. Carey News, "Research shows most stocks haven't outperformed Treasury bills", 12 Dec 2018 (the lead's
     plain-language summary): https://news.wpcarey.asu.edu/20181212-research-shows-most-stocks-haven%E2%80%99t-outperformed-treasury-bills
     "among the nearly 26,00 [sic] companies that issued stocks from 1926 to 2016, only five of them accounted for
     10 percent of shareholder wealth creation." (The 4% and 58% are NOT on this page; it is listed as background.)

  Leads checked:
   - majority below one-month T-bills; best 4% explain the net gain since 1926 (JFE 2018): CONFIRMED in the abstract (1).
   - about 26,000 stocks: the paper's text could not be opened. ASU (3) says "nearly 26,000 stocks"; the author's data
     file (2) has 25,332 COMPANIES (a company can have several share classes, so "stocks" > companies). The film says
     "more than twenty-five thousand companies" and shows 25,332 COMPANIES (the file), with 1,092 = 4.3% of them.
   - ASU 12 Dec 2018 summary: opened; it has the ~26,000 and the "five companies = 10%" figure but not the 4% (that
     is on the ASU 17 Sep 2018 page and in the abstract).
   - Morningstar caveat ("the 4% maths doesn't hold in every period, e.g. strong bull markets"): the page answered 403
     (both URLs) and standard web search excerpts do not support that wording (they say the column re-checked
     2011-2020 and found that most stocks still disappointed). DROPPED: not used on screen or in the description.
"""
import datetime as dt
from math import comb

# ------------------------------------------------------------------ sources
JFE_NAME = "Hendrik Bessembinder, \"Do stocks outperform Treasury bills?\", Journal of Financial Economics 129(3):440-457"
JFE_YEAR = 2018
JFE_URL = "https://econpapers.repec.org/RePEc:eee:jfinec:v:129:y:2018:i:3:p:440-457"
JFE_DOI = "https://doi.org/10.1016/j.jfineco.2018.06.004"
DATA_NAME = "Bessembinder, US public stock market wealth creation by company, measured as of Dec 31, 2016 (data file, ASU)"
DATA_URL = "https://wpcarey.asu.edu/sites/default/files/2021-10/wealthcreation16_0.xlsx"
DATA_PAGE = "https://wpcarey.asu.edu/department-finance/faculty-research/do-stocks-outperform-treasury-bills"
DATA_ASOF = dt.date(2016, 12, 31)
ASU_NAME = "ASU W. P. Carey News, \"Do stocks outperform Treasury bills?\""
ASU_DATE = dt.date(2018, 9, 17)
ASU_URL = "https://news.wpcarey.asu.edu/20180917-do-stocks-outperform-treasury-bills"
ASU2_NAME = "ASU W. P. Carey News, \"Research shows most stocks haven't outperformed Treasury bills\""
ASU2_DATE = dt.date(2018, 12, 12)
ASU2_URL = "https://news.wpcarey.asu.edu/20181212-research-shows-most-stocks-haven%E2%80%99t-outperformed-treasury-bills"

# ------------------------------------------------------------------ the study
PROF = "HENDRIK BESSEMBINDER"            # (1), (3)
SCHOOL = "ARIZONA STATE UNIVERSITY"      # (3): W. P. Carey School of Business
Y0, Y1 = 1926, 2016                      # (3): "between 1926 and 2016"; (2): first month never precedes Jul 1926
YEARS = f"{Y0}\u2013{Y1}"

# ------------------------------------------------------------------ counts (data file (2), as of 31 Dec 2016)
N_COMPANIES = 25332                      # (2) rows (CRSP Permco); ASU (3): "nearly 26,000 stocks"
N_POSITIVE = 10669                       # (2) lifetime wealth creation > 0 (beat T-bills in dollar terms)
N_NEGATIVE = 14663                       # (2) lifetime wealth creation < 0 (did worse than T-bills)
TOP_N = 1092                             # (2) and (3): "just 1,092 companies"
TOP90 = 90                               # (2) top 90 = 50.15% of the total; (3) "more than half ... just 90 companies"
TOP90_SHARE = 0.5014705282               # (2) "Cumulative % of Total" at row 90
TOP_N_SHARE = 0.9999840618               # (2) "Cumulative % of Total" at row 1,092
TOTAL_MUSD = 34823942.15                 # (2) sum of lifetime wealth creation, $ million; ASU page: "$34.824 trillion"
TOTAL_T = 35                             # (3): "$35 trillion" (rounded)

PCT_TOP = 4                              # (1) "the best-performing 4%"; (3) "Just over 4 percent", "4.3 percent"
PCT_REST = 96                            # (3) "the remaining 96 percent of stocks collectively matched" T-bills
PCT_BELOW = 58                           # (3) "58 percent of the stocks failed to beat Treasury bill returns over their lives"

assert N_POSITIVE + N_NEGATIVE == N_COMPANIES
assert round(100 * TOP_N / N_COMPANIES, 1) == 4.3                  # 4.31%: the "4%" / "4.3 percent"
assert int(100 * TOP_N / N_COMPANIES) == PCT_TOP
assert PCT_TOP + PCT_REST == 100
assert round(100 * N_NEGATIVE / N_COMPANIES) == PCT_BELOW          # 57.9%: the data file agrees with ASU's 58%
assert abs(TOTAL_MUSD / 1e6 - 34.824) < 0.0005 and round(TOTAL_MUSD / 1e6) == TOTAL_T
assert TOP90_SHARE > 0.5 and round(100 * TOP90 / N_COMPANIES, 2) == 0.36   # 0.36% of companies (ASU's "less than one-third
#   of 1 percent" does not hold for 90 / 25,332 or 90 / 26,000: that phrase is NOT used)
assert TOP_N_SHARE > 0.9999
assert N_COMPANIES > 25000                                          # spoken "more than twenty-five thousand"

# ------------------------------------------------------------------ the sluice (true scale: 1 pebble = 1 company)
COLS = 84                                # 84 x 13 = 1,092: the top 4% fills exactly the first thirteen rows
FULL_ROWS, LAST_ROW = divmod(N_COMPANIES, COLS)
ROWS = FULL_ROWS + (1 if LAST_ROW else 0)
TOP_ROWS = TOP_N // COLS
assert COLS * TOP_ROWS == TOP_N and TOP_ROWS == 13 and (FULL_ROWS, LAST_ROW) == (301, 48) and ROWS == 302
assert COLS * FULL_ROWS + LAST_ROW == N_COMPANIES
NEG_ROW, NEG_COL = divmod(N_POSITIVE, COLS)        # the first company that did worse than T-bills: row 127, col 1
assert (NEG_ROW, NEG_COL) == (127, 1)

# ------------------------------------------------------------------ pick a handful at random (illustration)
PICKS = 5
P_MISS = comb(N_COMPANIES - TOP_N, PICKS) / comb(N_COMPANIES, PICKS)   # hypergeometric: none of the 1,092
P_MISS_PCT = round(100 * P_MISS)
assert P_MISS_PCT == 80 and abs(P_MISS - 0.80225) < 1e-4

# ------------------------------------------------------------------ on-screen strings (every figure from above)
def fmt(n):
    return f"{n:,}"


HOOK_BIG = f"{PCT_TOP}%"
HOOK_TXT = ["OF US COMPANIES MADE", "THE MARKET'S WHOLE NET GAIN"]
HOOK_Q = "WHY SO FEW?"
HOOK_SRC = f"US STOCKS {YEARS} \u00b7 BESSEMBINDER, JFE {JFE_YEAR}"
STUDY_HEAD = "FINANCE PROFESSOR"
STUDY_NAME = PROF
STUDY_SUB = SCHOOL
STUDY_LINE = "EVERY US COMMON STOCK, BIRTH TO END"
STUDY_Y0, STUDY_Y1 = f"{Y0}", f"{Y1}"
STUDY_SRC = f"CRSP DATA, JUL {Y0} \u2013 DEC {Y1} \u00b7 JOURNAL OF FINANCIAL ECONOMICS, {JFE_YEAR}"
FIELD_BIG = fmt(N_COMPANIES)
FIELD_UNIT = "COMPANIES"
FIELD_KEY = ["1 PEBBLE = 1 COMPANY", "BEST FIRST, FROM THE TOP"]
FIELD_SRC = f"BESSEMBINDER DATA FILE, AS OF 31 DEC {Y1}"
BELOW_BIG = f"{PCT_BELOW}%"
BELOW_TXT = ["DID WORSE THAN", "1-MONTH T-BILLS"]
BELOW_SUB = "OVER THEIR LIVES"
BELOW_SRC = f"ASU W. P. CAREY, {ASU_DATE:%d %b %Y}".upper()
TOP_A = f"TOP {fmt(TOP_N)}"
TOP_B = f"COMPANIES = {PCT_TOP}%"
TOP_C = f"ALL ${TOTAL_T} TRILLION"
TOP_D = "OF NET GAIN OVER T-BILLS"
TOP_SRC = f"{YEARS} \u00b7 ASU W. P. CAREY, {ASU_DATE:%d %b %Y}".upper()
REST_BIG = f"{PCT_REST}%"
REST_TXT = ["ALL TOGETHER", "= T-BILLS"]
REST_SRC = f"{YEARS} \u00b7 ASU W. P. CAREY, {ASU_DATE:%d %b %Y}".upper()
ZERO_TXT = "0%"
FLOOR_HEAD = "A LOSER"
FLOOR_BIG = "\u2212100%"
FLOOR_TXT = "THE MOST IT CAN LOSE"
SKY_HEAD = "A WINNER"
SKY_MARKS = ["+100%", "+1,000%", "+10,000%"]
SKY_TXT = "NO CEILING"
SKY_NOTE = ["ILLUSTRATION", "OF THE MATHS,", "NOT REAL STOCKS"]
T90_BIG = f"{TOP90}"
T90_TXT = "COMPANIES"
T90_SUB = ["OVER HALF", "OF THE NET GAIN"]
T90_SRC = f"{YEARS} \u00b7 ASU W. P. CAREY, {ASU_DATE:%d %b %Y}".upper()
PICK_HEAD = f"PICK {PICKS} AT RANDOM"
PICK_BIG = f"{P_MISS_PCT}%"
PICK_TXT = ["CHANCE NONE IS IN", f"THE TOP {fmt(TOP_N)}"]
PICK_NOTE = [f"ILLUSTRATION: {PICKS} RANDOM PICKS FROM", f"THE {fmt(N_COMPANIES)} COMPANIES, {YEARS} DATA"]
LESSON_TXT = ["OWN THE MANY", "AND YOU OWN", "THE FEW WINNERS"]
SOURCES_TXT = f"Sources: Bessembinder, JFE {JFE_YEAR}; ASU W. P. Carey \u00b7 see description"
DISCLAIMER_TXT = "For education only \u00b7 Not financial advice"

assert TOP_A == "TOP 1,092" and FIELD_BIG == "25,332" and PICK_BIG == "80%"
