"""151_sensex_100_to_80000: every figure the film may say or show (NEW topic, new research, verified 26-27 Dec 2026).

THE STORY: The BSE Sensex is India's best-known stock index: 30 large companies listed on BSE (formerly the Bombay
Stock Exchange), with its base set at 100 for 1978-79. On 3 July 2024 it crossed 80,000 for the first time (intraday
high 80,074; it closed that day at 79,987). 80,000 / 100 = 800 times in about 45 years: about 16% a year, counting
the index level alone (before dividends and before inflation). The path was not smooth: by 10 October 2008 it was down
more than half (closed 10,528) from its January 2008 peak of 21,207. Since July 2024 it has dipped below 80,000 more
than once (RBI monthly averages of daily closes: 79,011 in Nov 2024, then 80,188 in Dec 2024; 75,318 in Mar 2025, then
81,328 in May 2025; 75,604 in Jun 2026). The film says nothing about the index level today. The catch: it is not the same 30 companies. The index
is reviewed and reconstituted twice a year; of the original 30 constituents at the launch in January 1986, only three
have never left (Reliance Industries, Hindustan Unilever, ITC). Lesson (the film's own, not a sourced figure): an index
is a basket that renews itself, so time in the market beats timing it; past returns are not a promise, and this is
not a stock tip.

SOURCES (each opened 26-27 Dec 2026):
  1. Reserve Bank of India, Handbook of Statistics on the Indian Economy 2024-25, Table 182 "Monthly and Annual
     Averages of BSE SENSEX (Base : 1978-79 = 100)", dated Aug 29, 2025 (source line: BSE Ltd.; note: "The averages
     are based on daily BSE Sensex closing index"): https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=23356
     (the researcher's link https://website.rbi.org.in/documents/d/rbi/182t_hbs-2024-25_29082025-21 now redirects to
     the RBI home page; the table page above is the same table, read in full).
  2. Reserve Bank of India, Handbook of Statistics on the Indian Economy 2025-26, Table 183 (same title, same base),
     dated Jul 31, 2026: https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=24008 (re-read 27 Dec 2026; rows
     2021-22 to 2026-27, the 2026-27 row filled for Apr, May and Jun 2026 only). Monthly averages used: Jul 2024
     80,451.76; Nov 2024 79,011.40; Dec 2024 80,187.59; Mar 2025 75,317.90; May 2025 81,327.90; Jun 2026 75,604.20.
  3. Sundar Sethuraman, "Sensex crosses 80k for the first time, gains 10k since result-day low", Business Standard,
     Jul 3, 2024 (first published 8:50 PM IST): https://www.business-standard.com/amp/markets/stock-market-news/sensex-crosses-80k-for-the-first-time-gains-10k-since-result-day-low-124070301090_1.html
     Verbatim: "The benchmark Sensex on Wednesday breached the 80,000 mark for the first time during intraday
     trading" ... "After peaking at an intraday high of 80,074, the 30-share index closed at 79,987".
  4. BS Reporter, "Sensex sheds another 800pts, down over 50% from peak", Business Standard, Oct 10, 2008:
     https://www.business-standard.com/article/markets/sensex-sheds-another-800pts-down-over-50-from-peak-108101000051_1.html
     Verbatim: "finally settled with a loss of 800 points (7%) at 10,528" ... "is down over 50% (10,679 points) from its
     peak of 21,207 touched in January this year."
  5. "In good company: Sensex names that stayed on, dropped out, returned", Business Standard, Jan 2, 2026:
     https://www.business-standard.com/amp/specials/supplements/in-good-company-sensex-names-that-stayed-on-dropped-out-returned-125122300755_1.html
     Verbatim: "this 30-stock index" ... "The index is reviewed and reconstituted twice a year" ... "Once-powerful names
     such as Zenith, Ballarpur Industries or Mukund Steel have faded into footnotes" ... "Among the original 30
     constituents at launch in January 1986, only three companies have never exited: Reliance Industries, Hindustan
     Unilever and ITC."
  6. Price index (before dividends): S&P Dow Jones Indices, Indexology blog, "Know Your Price Return Versus Total Return
     Indices", Jun 7, 2017 (page refused this machine, 403; read via the search result's quotation): "The version of
     the S&P BSE SENSEX that is tracked on television or in newspapers is the price return index, which is designed to
     measure only the capital appreciation (price change) of its constituents."
     https://www.indexologyblog.com/2017/06/07/know-your-price-return-versus-total-return-indices/
Leads checked: base 1978-79 = 100: CONFIRMED (1). Crossed 80,000 for the first time on 3 July 2024: CONFIRMED as an
intraday crossing (3); it closed just below (79,987), so the film says "crossed", never "closed above". 800x over about
45 years = about 16% a year, price only: our arithmetic, CONFIRMED below for any start inside the 1978-79 base year
(15.6% to 15.9%); shown as "about 16%". Crash figure (brief: source it first): 2008, down more than half from the peak,
CONFIRMED (4). Added: 30 companies, reviews twice a year, 3 of the original 30 never left (5); dipped below 80,000
more than once since (2: three separate dips, each followed by a month averaging above 80,000, except the last, for
which the film claims nothing about what came after). No inflation figure is used (the film only says the 16% is before inflation).

Every number shown or spoken is a constant here with its source; anything computed is asserted. The *_TXT strings are
exactly what goes on screen. Importing this module re-runs every check (run it as a script to print the figures).
Units: index points (no currency amount is shown or spoken).

The film's world is THE MARIGOLD STALL AT NIGHT (make_board.py, scene.py): the lime-washed blue wall of a flower-market
stall, a painted signboard, a bamboo pole with a curtain of marigold garlands, a round wicker tray of roses, kraft
price tags on cotton thread, a bare bulb. TRUE SCALE: one marigold = 100 index points. The lone marigold on the first
thread is the base of 100; the curtain of 32 strands x 25 marigolds = 800 marigolds = 80,000. The 2008 peak is 212
marigolds, the October 2008 low 105. One rose in the tray = one of the 30 companies.
"""
from datetime import date

ACCESSED = date(2026, 12, 27)
MID = "\u00b7"
ARROW = "\u2192"
TIMES = "\u00d7"
APPROX = "\u2248"

# ------------------------------------------------------------------ sources (name, date, url)
RBI_182 = date(2025, 8, 29)        # RBI Handbook 2024-25, Table 182 (Base : 1978-79 = 100)
RBI_182_URL = "https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=23356"
RBI_183 = date(2026, 7, 31)        # RBI Handbook 2025-26, Table 183 (same series)
RBI_183_URL = "https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=24008"
BS_80K = date(2024, 7, 3)          # Business Standard (Sundar Sethuraman), Jul 3, 2024
BS_80K_URL = ("https://www.business-standard.com/amp/markets/stock-market-news/"
              "sensex-crosses-80k-for-the-first-time-gains-10k-since-result-day-low-124070301090_1.html")
BS_2008 = date(2008, 10, 10)       # Business Standard (BS Reporter), Oct 10, 2008
BS_2008_URL = ("https://www.business-standard.com/article/markets/"
               "sensex-sheds-another-800pts-down-over-50-from-peak-108101000051_1.html")
BS_30 = date(2026, 1, 2)           # Business Standard supplement, Jan 2, 2026
BS_30_URL = ("https://www.business-standard.com/amp/specials/supplements/"
             "in-good-company-sensex-names-that-stayed-on-dropped-out-returned-125122300755_1.html")
SPDJI_TR = date(2017, 6, 7)        # S&P Dow Jones Indices, Indexology blog, Jun 7, 2017 (price return index)
SPDJI_TR_URL = "https://www.indexologyblog.com/2017/06/07/know-your-price-return-versus-total-return-indices/"

# ------------------------------------------------------------------ what the Sensex is (sources 1, 3, 5)
BASE = 100                         # "(Base : 1978-79 = 100)", RBI Table 182, Aug 29, 2025
BASE_YEAR_TXT = "1978-79"          # the base period (an Indian financial year: Apr 1978 - Mar 1979)
N_COS = 30                         # "the 30-share index" (3); "this 30-stock index" (5)
LAUNCH_TXT = "JAN 1986"            # "the original 30 constituents at launch in January 1986" (5)
REVIEWS_A_YEAR = 2                 # "reviewed and reconstituted twice a year" (5)
NEVER_LEFT = 3                     # "only three companies have never exited" (5)
NEVER_LEFT_NAMES = ("RELIANCE", "HUL", "ITC")   # Reliance Industries, Hindustan Unilever, ITC (5)
assert len(NEVER_LEFT_NAMES) == NEVER_LEFT
LEFT_ONCE = N_COS - NEVER_LEFT     # 27 of the original 30 left at some point (some came back) (computed)
assert LEFT_ONCE == 27

# ------------------------------------------------------------------ the milestone (source 3)
LEVEL = 80_000                     # "breached the 80,000 mark for the first time during intraday trading"
CROSS_DATE = date(2024, 7, 3)      # "on Wednesday" in an article of Jul 3, 2024
assert CROSS_DATE.weekday() == 2   # a Wednesday
HIGH_0703 = 80_074                 # "an intraday high of 80,074"
CLOSE_0703 = 79_987                # "the 30-share index closed at 79,987"
assert CLOSE_0703 < LEVEL < HIGH_0703    # crossed during the day, closed just below: the film says "crossed"
JUL_2024_AVG = 80_451.76           # RBI Table 182: monthly average, Jul 2024 (not shown; consistent)

# ------------------------------------------------------------------ the 2008 fall (source 4)
PEAK_2008 = 21_207                 # "its peak of 21,207 touched in January this year" (Jan 2008)
LOW_2008 = 10_528                  # Oct 10, 2008: "settled with a loss of 800 points (7%) at 10,528"
FALL_PTS = 10_679                  # "down over 50% (10,679 points) from its peak"
assert PEAK_2008 - FALL_PTS == LOW_2008
FALL_PCT = 100 * FALL_PTS / PEAK_2008          # 50.36%: "more than half"
assert 50 < FALL_PCT < 51 and LOW_2008 < PEAK_2008 / 2

# ------------------------------------------------------------------ since (source 2: monthly averages of daily closes)
# A monthly average below 80,000 means at least one close below 80,000 that month; above 80,000, at least one close
# above it. So the three dips below are separate episodes: each is followed by a month back above 80,000 before the
# next one (the film says nothing about the level after Jun 2026, or today).
JUL_2024_AVG_183 = 80_451.76       # RBI Table 183: Jul 2024 (the month of the first crossing)
NOV_2024_AVG = 79_011.40           # RBI Table 183: Nov 2024   dip 1
DEC_2024_AVG = 80_187.59           # RBI Table 183: Dec 2024   back above
MAR_2025_AVG = 75_317.90           # RBI Table 183: Mar 2025   dip 2 (the lowest month of Jan-Apr 2025, all below)
MAY_2025_AVG = 81_327.90           # RBI Table 183: May 2025   back above
JUN_2026_AVG = 75_604.20           # RBI Table 183: Jun 2026   dip 3 (the lowest of Mar-Jun 2026; the last month shown)
assert JUL_2024_AVG_183 == JUL_2024_AVG
DIPS = [("NOV 2024", NOV_2024_AVG), ("MAR 2025", MAR_2025_AVG), ("JUN 2026", JUN_2026_AVG)]
assert all(v < LEVEL for _, v in DIPS) and DEC_2024_AVG > LEVEL and MAY_2025_AVG > LEVEL
assert len(DIPS) >= 2                                    # "more than once": two or more separate dips

# ------------------------------------------------------------------ the arithmetic (ours; asserted)
MULT = LEVEL // BASE               # 800 times
assert MULT == 800 and LEVEL % BASE == 0


def cagr(years):
    return (LEVEL / BASE) ** (1 / years) - 1


# The base is the average of the 1978-79 year (Apr 1978 - Mar 1979); 3 Jul 2024 is 46.25 years after its start,
# 45.75 after its middle, 45.25 after its end (the researcher's Apr 1979). Every choice gives about 16% a year.
Y_START, Y_MID, Y_END = 46.25, 45.75, 45.25
assert abs((date(2024, 7, 3) - date(1979, 4, 1)).days / 365.25 - Y_END) < 0.01
R_START, R_MID, R_END = cagr(Y_START), cagr(Y_MID), cagr(Y_END)
assert 0.155 < R_START < R_MID < R_END < 0.160                 # 15.6% .. 15.9%
CAGR_PCT = 16
assert all(round(100 * r) == CAGR_PCT for r in (R_START, R_MID, R_END))
YEARS = 45                         # "about 45 years" (title): 45.25 to 45.75 years from the base year's end or middle
assert int(Y_END) == int(Y_MID) == YEARS
assert abs((1 + R_MID) ** Y_MID * BASE - LEVEL) < 1e-6

# ------------------------------------------------------------------ the TRUE-SCALE world: 1 marigold = 100 points
PTS_PER_FLOWER = 100
STRANDS, PER_STRAND = 32, 25       # the curtain: 32 strands of 25 marigolds
assert STRANDS * PER_STRAND * PTS_PER_FLOWER == LEVEL          # 800 marigolds = 80,000
F_BASE = BASE // PTS_PER_FLOWER                                # 1 marigold = the base of 100
F_PEAK = round(PEAK_2008 / PTS_PER_FLOWER)                     # 212 (21,207 rounded to the nearest marigold)
F_LOW = round(LOW_2008 / PTS_PER_FLOWER)                       # 105
F_JUN26 = round(JUN_2026_AVG / PTS_PER_FLOWER)                 # 756
F_DIPS = [round(v / PTS_PER_FLOWER) for _, v in DIPS]           # 790, 753, 756: 10, 47, 44 marigolds wilt
assert (F_BASE, F_PEAK, F_LOW, F_JUN26) == (1, 212, 105, 756) and F_DIPS == [790, 753, 756]
assert divmod(F_PEAK, PER_STRAND) == (8, 12) and divmod(F_LOW, PER_STRAND) == (4, 5)
assert F_PEAK - F_LOW > F_PEAK / 2                             # more than half the marigolds wilt in 2008
assert [STRANDS * PER_STRAND - f for f in F_DIPS] == [10, 47, 44]   # line 7: three dips, each one recovers
ROSES = N_COS                      # the tray: one rose per company
TRAY_COLS = (4, 5, 6, 6, 5, 4)     # roses per row in the round tray (30)
assert sum(TRAY_COLS) == ROSES

# ------------------------------------------------------------------ on-screen text (exactly as drawn)
def grp(n):
    return f"{n:,}"


BASE_TXT = grp(BASE)                                  # "100"
LEVEL_TXT = grp(LEVEL)                                # "80,000"
HOOK_TXT = f"{BASE_TXT} {ARROW} {LEVEL_TXT}"          # "100 → 80,000"
HOOK_Q_TXT = f"IN ~{YEARS} YEARS. HOW?"
BASE_TAG_TXT = f"BASE {BASE_YEAR_TXT}"                # tag on the lone marigold
LEVEL_TAG_TXT = "3 JUL 2024"
assert CROSS_DATE == date(2024, 7, 3)
HIGH_TXT = f"INTRADAY HIGH {grp(HIGH_0703)}"          # "INTRADAY HIGH 80,074"
FIRST_TXT = "FIRST TIME"
PEAK_TXT = grp(PEAK_2008)                             # "21,207"
PEAK_TAG_TXT = "JAN 2008 PEAK"
LOW_TXT = grp(LOW_2008)                               # "10,528"
LOW_TAG_TXT = "10 OCT 2008"
FALL_TXT = f"\u2212{int(FALL_PCT)}%"                   # "−50%"
assert FALL_TXT == "\u221250%"
FALL_NOTE_TXT = "DOWN MORE THAN HALF"
MULT_TXT = f"{MULT}{TIMES}"                           # "800×"
CAGR_TXT = f"{APPROX}{CAGR_PCT}% A YEAR"              # "≈16% A YEAR"
PRICE_NOTE_TXT = "NO DIVIDENDS \u00b7 NOT INFLATION-ADJUSTED"
MULT_MATH_TXT = f"{LEVEL_TXT} \u00f7 {BASE_TXT} = {MULT}"   # "80,000 ÷ 100 = 800"
CAGR_MATH_TXT = f"OVER ~{YEARS} YEARS"
DIPS_HEAD_TXT = "DIPS SINCE"                          # the line-7 card: past dips, dated
DIPS_HEAD2_TXT = "JUL 2024"
DIP_ROWS_TXT = [(m, grp(round(v))) for m, v in DIPS]   # ("NOV 2024", "79,011"), ("MAR 2025", "75,318"), ...
assert DIP_ROWS_TXT == [("NOV 2024", "79,011"), ("MAR 2025", "75,318"), ("JUN 2026", "75,604")]
DIPS_NOTE_TXT = "MONTHLY AVERAGES UNDER " + grp(LEVEL)  # "MONTHLY AVERAGES UNDER 80,000"
DIPS_BACK_TXT = f"ABOVE IT IN DEC 2024 AND MAY 2025"
assert round(DEC_2024_AVG) == 80_188 and round(MAY_2025_AVG) == 81_328
COS_TXT = f"{N_COS} COMPANIES, 1 ROSE EACH"           # "30 COMPANIES, 1 ROSE EACH"
BSE_TXT = "LISTED ON BSE, MUMBAI"
ROSE_TXT = "1 ROSE = 1 COMPANY"
FLOWER_TXT = f"1 MARIGOLD = {PTS_PER_FLOWER} POINTS"
CURTAIN_TXT = f"{STRANDS} {TIMES} {PER_STRAND} = {STRANDS * PER_STRAND} MARIGOLDS"   # "32 × 25 = 800 MARIGOLDS"
ORIG_TXT = f"THE ORIGINAL {N_COS} ({LAUNCH_TXT})"
NEVER_TXT = f"ONLY {NEVER_LEFT} NEVER LEFT"
REVIEW_TXT = "REVIEWED TWICE A YEAR"
FADE_TXT = "FADING ONES SWAPPED OUT"
LESSON1_TXT = "TIME IN"
LESSON2_TXT = "> TIMING"
PROMISE_TXT = "PAST \u2260 FUTURE"
NOTIP_TXT = "NOT A STOCK TIP"

# source lines under the tags (name + date)
SRC_BASE_TXT = "RBI HANDBOOK, TABLE 182 " + MID + " AUG 29, 2025"
SRC_80K_TXT = "BUSINESS STANDARD " + MID + " JUL 3, 2024"
SRC_2008_TXT = "BUSINESS STANDARD " + MID + " OCT 10, 2008"
SRC_JUN26_TXT = "RBI HANDBOOK, TABLE 183 " + MID + " JUL 31, 2026"
SRC_30_TXT = "BUSINESS STANDARD " + MID + " JAN 2, 2026"
SRC_MATH_TXT = "OUR ARITHMETIC " + MID + " INDEX LEVEL ONLY"
SENSEX_HEAD_TXT = "THE SENSEX " + MID + " BSE INDIA"

# ------------------------------------------------------------------ fixed lines
SOURCES_TXT = "Sources: RBI Handbook (2025, 2026), Business Standard " + MID + " see description"
DISCLAIMER_TXT = "Past returns, not a promise " + MID + " not a stock tip " + MID + " not financial advice"

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper():
            print(f"{k:22s} {v}")
    print(f"CAGR start/mid/end of 1978-79: {R_START:.4f} {R_MID:.4f} {R_END:.4f}")
