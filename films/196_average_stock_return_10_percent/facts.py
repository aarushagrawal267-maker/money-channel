"""196_average_stock_return_10_percent: every figure the film may say or show (NEW topic, pillar markets, USD).
Airs Mon 25 Jan 2027 06:30 IST (Sun 24 Jan, 8:00 pm ET). Researched Sat 2 Jan 2027 UTC.

ONE primary source carries the film: Aswath Damodaran's data file at NYU Stern, histretSP.xls, downloaded 2 Jan 2027
(13:14 UTC) with curl into an empty scratch folder and read with python3 -I + xlrd. HTTP Last-Modified: Mon, 24 Aug 2026
15:39:01 GMT. Its yearly S&P 500 series runs 1928-2025 (98 years). Damodaran's January 2027 update (data to 2026) was NOT
online on 2 Jan 2027 (the file still ends in 2025), so the film says "1928 to 2025" / "DATA TO 2025", never "today".
Every count and average below is REBUILT here from the 98 yearly returns (the asserts), not copied from a lead.

Owner's rules (brief 196, "Extra checks from me"):
  - The ~10% is the COMPOUNDED (geometric) yearly return, WITH DIVIDENDS, NOMINAL (before inflation): said and shown so.
    The arithmetic 11.85% appears only as small print, labelled "simple average" with a few words of why it is higher.
    Nothing implies 10% is what a year "should" return.
  - Before 1957 the series is the S&P 500's forerunner (S&P's 90-stock composite): small type on screen.
  - The rack (the histogram) is TRUE: all 98 years, each in its shelf (4-point bands, boundary rule below), shelves labelled.
  - No "expect 10%", no "stay invested", no "buy index funds". Lesson: an average describes decades, not next year;
    know the range. "Past returns don't predict future returns" and "For education only. Not financial advice." on screen.
For education only. Not financial advice.
"""

# ----------------------------------------------------------------------------------------------------------------------------
# SOURCES (tag: name, URL, publication date, date read)
# ----------------------------------------------------------------------------------------------------------------------------
# [DAMO]   Aswath Damodaran, NYU Stern School of Business, "Historical Returns on Stocks, Bonds and Bills" data file
#          histretSP.xls, https://pages.stern.nyu.edu/~adamodar/pc/datasets/histretSP.xls
#          File last modified 24 Aug 2026 (HTTP Last-Modified header); data 1928-2025; downloaded and READ 2 Jan 2027.
#          Sheet "Returns by year": header row 20 "Year | S&P 500 (includes dividends) | ..."; rows 21-118 = 1928..2025;
#          row 121 "1928-2025" arithmetic average 0.11854651059830723; row 126 "1928-2025" geometric average
#          0.10017714854008042; column I "Value of $100 invested at start of 1928" = 1,157,009.09 at the end of 2025.
#          Sheet "Explanations and FAQ" (READ): "I use the S&P 500, which was created in 1957, and then back fill the data
#          using other indices of large market cap companies that existed prior." Annual return = price change plus
#          dividends over the start-of-year level. Geometric average: "A compounded average of the returns over the
#          period ... I assume that dividends/coupons get reinvested back." Arithmetic: "A simple average of the annual
#          returns". FAQ "How good are the averages as predictors?": "The returns, especially on stocks and bonds, are noisy,
#          with up years and down years. The averages that have been computed come with error".
# [DAMO-HTML] The same data as a web page, https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html
#          "Updated: January 5, 2026" (READ 2 Jan 2027). It shows 2025 as 17.78%; the later xls (24 Aug 2026) has 17.72%.
#          The film uses the xls (newer). 2025 sits in the 16-20% shelf either way, and the film shows no 2025 figure.
# [SPDJI]  S&P Dow Jones Indices, "Milestones timeline" and "Icons: The S&P 500 and The Dow"
#          https://www.spglobal.com/spdji/en/documents/additional-material/milestones-timeline.pdf
#          https://www.spglobal.com/spdji/en/index-literacy/the-sp-500-and-the-dow/  (both answer 403 to this machine; their
#          text read through web search results on 2 Jan 2027): 1926, Standard Statistics launches its 90-stock composite
#          price index (daily); 4 Mar 1957, the S&P 500 is launched. Cross-check in [DAMO] sheet "S&P 500 & Raw Data": the
#          index levels run as one linked series, 17.66 (end 1927), 24.35 (end 1928) ... 46.67 (end 1956), 39.99 (end 1957),
#          i.e. S&P's composite, which before March 1957 was the 90-stock index. Hence the small type
#          "S&P 500 · BEFORE 1957 ITS 90-STOCK FORERUNNER · DIVIDENDS INCLUDED".

SRC = dict(
    DAMO=("Aswath Damodaran, NYU Stern School of Business, 'Historical Returns on Stocks, Bonds and Bills' (histretSP.xls, "
          "sheet 'Returns by year'; file updated 24 Aug 2026, data 1928-2025)",
          "https://pages.stern.nyu.edu/~adamodar/pc/datasets/histretSP.xls"),
    DAMO_PAGE=("Aswath Damodaran, NYU Stern, data page 'Historical Returns on Stocks, Bonds and Bills'",
               "https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html"),
    SPDJI=("S&P Dow Jones Indices, 'Milestones timeline' (S&P 500 launched 4 Mar 1957; 90-stock index from 1926)",
           "https://www.spglobal.com/spdji/en/documents/additional-material/milestones-timeline.pdf"),
)
DATA_END = 2025
FILE_DATE = "24 Aug 2026"

# ----------------------------------------------------------------------------------------------------------------------------
# THE 98 YEARLY RETURNS  [DAMO] sheet 'Returns by year', column 'S&P 500 (includes dividends)', x100 (percent), 6 decimals.
# Written out by a script straight from the file (scratch 196/scripts/table.py); NOTHING typed by hand.
# ----------------------------------------------------------------------------------------------------------------------------
RETURNS = {   # year: S&P 500 (includes dividends), % for the calendar year, as stored in the file (x100)
    1928: 43.811155, 1929: -8.297947, 1930: -25.123636, 1931: -43.837549, 1932: -8.642365, 1933: 49.982225,
    1934: -1.188566, 1935: 46.740421, 1936: 31.943410, 1937: -35.336729, 1938: 29.282654, 1939: -1.097565,
    1940: -10.672873, 1941: -12.771456, 1942: 19.173763, 1943: 25.061310, 1944: 19.030677, 1945: 35.821084,
    1946: -8.429147, 1947: 5.200000, 1948: 5.704575, 1949: 18.303224, 1950: 30.805539, 1951: 23.678463,
    1952: 18.150989, 1953: -1.208205, 1954: 52.563321, 1955: 32.597332, 1956: 7.439512, 1957: -10.457360,
    1958: 43.719955, 1959: 12.056457, 1960: 0.336535, 1961: 26.637713, 1962: -8.811461, 1963: 22.611927,
    1964: 16.415456, 1965: 12.399242, 1966: -9.970954, 1967: 23.802967, 1968: 10.814863, 1969: -8.241371,
    1970: 3.561145, 1971: 14.221150, 1972: 18.755363, 1973: -14.308047, 1974: -25.901786, 1975: 36.995137,
    1976: 23.830999, 1977: -6.979704, 1978: 6.509284, 1979: 18.519490, 1980: 31.735246, 1981: -4.702390,
    1982: 20.419055, 1983: 22.337156, 1984: 6.146142, 1985: 31.235149, 1986: 18.494579, 1987: 5.812722,
    1988: 16.537193, 1989: 31.475184, 1990: -3.064452, 1991: 30.234843, 1992: 7.493728, 1993: 9.967051,
    1994: 1.325921, 1995: 37.195199, 1996: 22.680966, 1997: 33.103653, 1998: 28.337953, 1999: 20.885351,
    2000: -9.031819, 2001: -11.849759, 2002: -21.966048, 2003: 28.355800, 2004: 10.742776, 2005: 4.834478,
    2006: 15.612558, 2007: 5.484735, 2008: -36.552344, 2009: 25.935234, 2010: 14.821092, 2011: 2.098375,
    2012: 15.890585, 2013: 32.145086, 2014: 13.524422, 2015: 1.378892, 2016: 11.773081, 2017: 21.605481,
    2018: -4.226869, 2019: 31.211680, 2020: 18.023202, 2021: 28.468852, 2022: -18.037506, 2023: 26.060685,
    2024: 24.878611, 2025: 17.723658,
}
FILE_ARITH_1928_2025 = 11.854651059830722   # [DAMO] row 121, 'Arithmetic Average Historical Return', 1928-2025, x100
FILE_GEO_1928_2025 = 10.017714854008041     # [DAMO] row 126, 'Geometric Average Historical Return', 1928-2025, x100
FILE_VALUE_100_2025 = 1157009.0876078464    # [DAMO] column I: $100 at the start of 1928 -> end of 2025 (dividends reinvested)

YEARS = sorted(RETURNS)
N_YEARS = len(YEARS)
assert N_YEARS == 98 and YEARS[0] == 1928 and YEARS[-1] == DATA_END == 2025
assert YEARS == list(range(1928, 2026))                       # no year missing, none doubled

# ---------------------------------------------------------------- the averages, rebuilt from the 98 returns
ARITH = sum(RETURNS.values()) / N_YEARS                       # simple (arithmetic) average, %
_prod = 1.0
for _y in YEARS:
    _prod *= 1 + RETURNS[_y] / 100
GEO = (_prod ** (1 / N_YEARS) - 1) * 100                      # compounded (geometric) average, %
assert abs(ARITH - FILE_ARITH_1928_2025) < 1e-5, ARITH         # the file's own figure, to 6-decimal rounding of the table
assert abs(GEO - FILE_GEO_1928_2025) < 1e-5, GEO
assert abs(100 * _prod - FILE_VALUE_100_2025) < 0.5, 100 * _prod   # $100 -> $1,157,009: the growth the 10.02% compounds to
assert round(GEO, 2) == 10.02 and round(GEO, 1) == 10.0
assert round(ARITH, 2) == 11.85
assert ARITH > GEO                                            # ups and downs pull the compounded rate below the simple average
GEO_TXT = "10.0%"                                             # shown; said "ten percent"
HOOK_TXT = "10%"                                              # the hook: "about 10% a year"
ARITH_TXT = "11.85%"
assert GEO_TXT == f"{GEO:.1f}%" and HOOK_TXT == f"{round(GEO):d}%" and ARITH_TXT == f"{ARITH:.2f}%"

# ---------------------------------------------------------------- the counts, rebuilt (boundary rule stated)
# 8%-12%: 8.00% <= r <= 12.00%, on the file's unrounded value. Below 0%: r < 0. Above 20%: r > 20.00%.
BAND_LO, BAND_HI = 8.0, 12.0
BAND_YEARS = [y for y in YEARS if BAND_LO <= RETURNS[y] <= BAND_HI]
LOSS_YEARS = [y for y in YEARS if RETURNS[y] < 0]
BIG_YEARS = [y for y in YEARS if RETURNS[y] > 20.0]
assert BAND_YEARS == [1968, 1993, 2004, 2016]
assert len(BAND_YEARS) == 4 and len(LOSS_YEARS) == 26 and len(BIG_YEARS) == 36
assert not any(RETURNS[y] == 0 for y in YEARS)                 # no flat year to argue about
# nothing sits near a boundary, so no rounding of the table can move a year in or out of a count
for _y in YEARS:
    for _b in (0.0, 8.0, 12.0, 20.0):
        assert abs(RETURNS[_y] - _b) > 0.05, (_y, _b)
assert 12.0 < RETURNS[1959] < 12.06                           # the nearest miss: 1959, +12.06%, just outside the band
N_BAND, N_LOSS, N_BIG = len(BAND_YEARS), len(LOSS_YEARS), len(BIG_YEARS)
N_REST = N_YEARS - N_BAND - N_LOSS - N_BIG
assert N_REST == 32                                            # 0-8% (14) and 12-20% (18)
assert sum(0 <= RETURNS[y] < 8 for y in YEARS) == 14 and sum(12 < RETURNS[y] <= 20 for y in YEARS) == 18

# ---------------------------------------------------------------- the named years
R1928, R1931, R1954 = RETURNS[1928], RETURNS[1931], RETURNS[1954]
assert f"{R1928:+.1f}" == "+43.8" and f"{R1931:+.1f}" == "-43.8"    # said "up forty-three point eight", "down ..."
assert f"{R1928:.2f}" == "43.81" and f"{R1931:.2f}" == "-43.84"
assert max(YEARS, key=RETURNS.get) == 1954 and min(YEARS, key=RETURNS.get) == 1931
assert f"{R1954:+.1f}" == "+52.6"
BAND_TXT = {y: f"{RETURNS[y]:+.2f}%" for y in BAND_YEARS}
assert BAND_TXT == {1968: "+10.81%", 1993: "+9.97%", 2004: "+10.74%", 2016: "+11.77%"}

MINUS = "\u2212"                                              # true minus sign for type on screen


def pct1(v):
    """+43.8% / -43.8% (true minus), one decimal."""
    return ("+" if v > 0 else MINUS) + f"{abs(v):.1f}%"


def pct2(v):
    return ("+" if v > 0 else MINUS) + f"{abs(v):.2f}%"


assert pct1(R1928) == "+43.8%" and pct1(R1931) == MINUS + "43.8%" and pct1(R1954) == "+52.6%"

# ---------------------------------------------------------------- THE RACK: shelves of 4 points, aligned so 8-12 is one shelf
# Shelf k holds 8+4k <= r < 12+4k (the 8-12 shelf also takes r == 12.00, per the boundary rule; no year is near any edge:
# asserted below). k runs from -13 (-44 to -40%) to +11 (+52 to +56%): 25 shelves, every year in exactly one.
SHELF_W = 4.0
K_MIN, K_MAX = -13, 11


def shelf_of(r):
    if BAND_LO <= r <= BAND_HI:
        return 0
    import math
    return math.floor((r - BAND_LO) / SHELF_W)


SHELVES = {k: [y for y in YEARS if shelf_of(RETURNS[y]) == k] for k in range(K_MIN, K_MAX + 1)}
assert sum(len(v) for v in SHELVES.values()) == N_YEARS                       # all 98 bottles racked
assert sorted(y for v in SHELVES.values() for y in v) == YEARS                 # each year once
for _k, _ys in SHELVES.items():
    for _y in _ys:
        lo, hi = BAND_LO + SHELF_W * _k, BAND_LO + SHELF_W * (_k + 1)
        assert lo <= RETURNS[_y] < hi or (_k == 0 and RETURNS[_y] == hi), (_y, _k)
        assert min(abs(RETURNS[_y] - lo), abs(RETURNS[_y] - hi)) > 0.02, (_y, _k)  # no year on a shelf edge
assert SHELVES[0] == BAND_YEARS
assert SHELVES[K_MIN] == [1931] and SHELVES[K_MAX] == [1954]
assert 1928 in SHELVES[8]                                      # +40 to +44%
SHELF_N = {k: len(v) for k, v in SHELVES.items()}
assert max(SHELF_N.values()) == 11                             # the rack is 11 bottles wide
assert sum(n for k, n in SHELF_N.items() if k <= -3) == N_LOSS           # the shelves below 0% hold the 26 losses
assert sum(n for k, n in SHELF_N.items() if k >= 3) == N_BIG             # the shelves from +20% hold the 36 big years
assert SHELF_N[0] == 4 and SHELF_N[-1] == 9 and SHELF_N[1] == 7          # 4-8%: 9 years, 8-12%: 4, 12-16%: 7


def shelf_label(k):
    lo, hi = int(BAND_LO + SHELF_W * k), int(BAND_LO + SHELF_W * (k + 1))
    f = lambda v: (MINUS + str(-v)) if v < 0 else str(v)
    return f"{f(lo)} TO {f(hi)}%"


assert shelf_label(0) == "8 TO 12%" and shelf_label(-3) == MINUS + "4 TO 0%" and shelf_label(-2) == "0 TO 4%" and shelf_label(K_MIN) == MINUS + "44 TO " + MINUS + "40%"
AXIS = [(40, "+40%"), (20, "+20%"), (0, "0%"), (-20, MINUS + "20%"), (-40, MINUS + "40%")]

# ----------------------------------------------------------------------------------------------------------------------------
# ON-SCREEN STRINGS (scene.py and make_script.py read these; every figure above is asserted)
# ----------------------------------------------------------------------------------------------------------------------------
DOT = " \u00b7 "
DASH = "\u2013"
PERIOD = f"1928{DASH}{DATA_END}"                               # "1928-2025"
# A  the hook (frame 0, line 1)
A_KICK = f"S&P 500{DOT}{PERIOD}"
A_Q = ["AVERAGE STOCK", "MARKET RETURN?"]
A_NUM = HOOK_TXT
A_UNIT = "PER YEAR"                          # not the spoken "10% a year" (line 1)
A_NOTE = "COMPOUNDED" + DOT + "DIVIDENDS INCLUDED" + DOT + "BEFORE INFLATION"
A_TEASE = "HOW MANY YEARS CAME CLOSE?"
# B  the source and which average (lines 2, 3)
B_WHO = "NYU STERN"
B_WHO_TAG = "ASWATH DAMODARAN" + DOT + "HISTRETSP.XLS" + DOT + f"DATA TO {DATA_END}"
B_SP = "S&P 500"
B_YEARS = PERIOD
B_SP_TAG = "S&P 500" + DOT + "BEFORE 1957 ITS 90-STOCK FORERUNNER" + DOT + "DIVIDENDS INCLUDED"
B_DIV = "DIVIDENDS REINVESTED"           # lands on "dividends" (never the spoken "with dividends")
B_INF = "INFLATION NOT SUBTRACTED"       # lands on "inflation" (never the spoken "before inflation")
B_COMP = "COMPOUNDED"
B_GEO = GEO_TXT
B_GEO_UNIT = "PER YEAR"
B_ARITH = [f"SIMPLE AVERAGE OF THE {N_YEARS} YEARS: {ARITH_TXT}.", "UPS AND DOWNS PULL THE COMPOUNDED RATE LOWER."]
# C  the rack (lines 4-10, 12)
C_HEAD = "ONE BOTTLE = ONE YEAR"
C_HEAD_TAG = f"S&P 500{DOT}{PERIOD}{DOT}{N_YEARS} YEARS{DOT}EACH SHELF = A 4-POINT BAND OF RETURN"
C_BAND = f"{N_BAND} OF {N_YEARS}"
C_BAND_SUB = "YEARS ENDED 8% TO 12%"
C_BAND_TAGS = {y: (str(y), BAND_TXT[y].replace("-", MINUS)) for y in BAND_YEARS}
C_LOSS = str(N_LOSS)
C_LOSS_SUB = "YEARS BELOW 0%"
C_BIG = str(N_BIG)
C_BIG_SUB = "YEARS ABOVE 20%"
C_AVG = "AVERAGE " + GEO_TXT
C_AVG_NOTE = "COMPOUNDED, 1928" + DASH + str(DATA_END)
C_WILD = {1928: ("1928", pct1(R1928)), 1931: ("1931", pct1(R1931))}
C_RANGE = ["RANGE", pct1(R1931) + " TO " + pct1(R1954)]
C_RANGE_NOTE = f"1931 TO 1954{DOT}WORST AND BEST YEAR, {PERIOD}"
assert C_BAND == "4 OF 98" and C_LOSS == "26" and C_BIG == "36" and C_AVG == "AVERAGE 10.0%"
assert C_RANGE[1] == MINUS + "43.8% TO +52.6%"
# D  the lesson (lines 11, 12)
D_LESSON = [f"THE {GEO_TXT} SUMS UP", f"{N_YEARS} YEARS"]
D_LESSON_SUB = "NOT A FORECAST FOR NEXT YEAR"
D_RANGE = "ITS FULL RANGE"                  # not the spoken "the range behind the average"
# fixed lines (all film long, above the captions)
SOURCES_TXT = f"Sources: NYU Stern, A. Damodaran, histretSP.xls (data to {DATA_END})" + DOT + "see description"
DISCLAIMER_TXT = "Past returns don't predict future returns. For education only. Not financial advice."

if __name__ == "__main__":
    print(f"98 years {YEARS[0]}-{YEARS[-1]}; compounded {GEO:.4f}% ({GEO_TXT}); simple {ARITH:.4f}% ({ARITH_TXT})")
    print("8-12%:", BAND_YEARS, BAND_TXT, "| below 0:", N_LOSS, "| above 20:", N_BIG, "| rest:", N_REST)
    for k in range(K_MAX, K_MIN - 1, -1):
        print(f"{shelf_label(k):>14}  {SHELF_N[k]:2d}  {SHELVES[k]}")
    print("all asserts pass")
