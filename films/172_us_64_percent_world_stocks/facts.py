"""172_us_64_percent_world_stocks: every figure the film may say or show (NEW topic, verified 28 Dec 2026).

THE STORY: MSCI's All Country World Index (ACWI), the usual yardstick for "global stocks", put the United States at
64.66% of the index on 30 Nov 2026. Japan came next at 5.03%, then the United Kingdom (3.12%), Taiwan (3.06%) and
Canada (3.04%); India works out at about 1.56%. Yet the US is home to only about 4.2% of the world's people (US Census
Bureau, July 2026). Why: the index weights each company by its (free-float) market value, and America has the giants:
9 of the index's 10 biggest holdings are American, and Apple alone (5.32%) outweighs all of Japan (5.03%). The mix
shifts over decades: at the start of 1989 Japan was 40% of the world index and the US 29% (Dimson, Marsh and Staunton,
UBS Global Investment Returns Yearbook). Lesson: when headlines say "the market", they mostly mean American companies.

SOURCES (all opened and read 28 Dec 2026; PDFs saved in scratch 172/src/):
  1. MSCI Inc., "MSCI ACWI Index (USD)" index factsheet, data as of 30 Nov 2026 (PDF generated 2 Dec 2026):
     https://www.msci.com/documents/10199/255599/msci-acwi-net.pdf
       p.1: "captures large and mid cap representation across 23 Developed Markets (DM) and 24 Emerging Markets (EM)
            countries"; "With 2,414 constituents".
       p.2 (NOV 30, 2026): COUNTRY WEIGHTS United States 64.66%, Japan 5.03%, United Kingdom 3.12%, Taiwan 3.06%,
            Canada 3.04%, Other 21.09%. INDEX CHARACTERISTICS: Number of Constituents 2,414; Mkt Cap (USD Millions)
            Index 97,720,828.59. TOP 10 CONSTITUENTS (Country, Index Wt. %): APPLE US 5.32, NVIDIA US 3.59, MICROSOFT
            CORP US 3.52, AMAZON.COM US 2.56, ALPHABET A US 1.77, TAIWAN SEMICONDUCTOR MFG TW 1.74, BROADCOM US 1.50,
            META PLATFORMS A US 1.42, ALPHABET C US 1.40, TESLA US 1.21; Total 24.04. Weights are by "Float Adj Mkt
            Cap" (the factsheet's own column; keyword "Market cap Index").
     The lead's CAD factsheet (https://www.msci.com/documents/10199/255599/msci-acwi-cad-gross.pdf, same date, PDF of
     3 Dec 2026) shows the same country weights and 2,414 constituents: CONFIRMED; the USD sheet is the one cited.
  2. MSCI Inc., "MSCI Emerging Markets Index (USD)" factsheet, 30 Nov 2026 (PDF of 2 Dec 2026):
     https://www.msci.com/documents/10199/255599/msci-emerging-markets-index-usd-net.pdf
       COUNTRY WEIGHTS: Taiwan 27.2%, China 20.28%, South Korea 18.14%, India 13.87%. Mkt Cap (USD Millions) Index
       10,980,767.02.
  3. MSCI Inc., "MSCI World Index (USD)" factsheet, 30 Nov 2026 (PDF of 2 Dec 2026):
     https://www.msci.com/documents/10199/255599/msci-world-index-usd-net.pdf
       Mkt Cap (USD Millions) Index 86,740,061.57 (World + EM = ACWI, asserted below; used only for that check).
     India is not among the ACWI factsheet's top five, so its ACWI weight is COMPUTED from the same-date sheets:
     13.87% of EM x EM's share of ACWI (10,980,767.02 / 97,720,828.59 = 11.24%) = 1.56%. The same method gives
     Taiwan 3.06%, exactly the ACWI sheet's figure (asserted).
  4. U.S. Census Bureau, "World Population Day: July 11, 2026", Stats for Stories CB26-SFS.9, 2 Jul 2026:
     https://www.census.gov/newsroom/stories/world-population-day.html (lead's copy: cdn.www.census.gov/...)
       "The United States is among the world's five most populous countries with an estimated 342,620,143 people as
       of July 1, 2026." "... the IDB projects it [the world population] will reach 8.2 billion in July 2026".
       342,620,143 / 8,200,000,000 = 4.18% -> 4.2%.
     Corroborated by USAFacts, "How many people live in the US?" (updated 8 Sep 2026; data US Census Bureau):
     https://usafacts.org/answers/how-many-people-live-in-the-us/country/united-states/ : "4.2%" "share of the world
     population (2025)". CONFIRMED.
  5. Elroy Dimson, Paul Marsh, Mike Staunton, "UBS Global Investment Returns Yearbook 2024: Summary Edition", UBS /
     London Business School, Feb 2024 (PDF of 26 Feb 2024), chapter 1, p. 6-7 ("The evolution of equity markets"):
     https://www.ubs.com/content/dam/assets/ib/global/in-focus/doc/ubs-global-investment-returns-yearbook-2024-summary-edition.pdf
       "... apart from a short interval at the end of the 1980s when Japan briefly became the world's largest market.
       At its peak, at start-1989, Japan accounted for 40% of the world index, versus 29% for the US."
     Their world index is the DMS all-country index by full market value, not MSCI ACWI: the screen says so. (The same
     PDF's Japan page says "By the start of the 1990s ... a 45% weighting in the world index compared to 29% for the
     US"; the film uses the chapter's start-1989 figure, 40%, and says "about".)

  Leads checked:
   - ACWI 30 Nov 2026: US 64.66%, Japan 5.03%, UK 3.12%, Taiwan 3.06%, Canada 3.04%, 2,414 constituents: CONFIRMED (1).
   - "Standard ACWI US weight was 63.59% in the August 2026 factsheet": NOT CONFIRMED, DROPPED. The URL given now
     serves the 30 Nov 2026 sheet (US 64.66%); 63.59% is the US weight of the broader MSCI ACWI IMI on 30 Nov 2026
     (https://www.msci.com/documents/10199/255599/msci-acwi-imi-net.pdf), a different index.
   - US 4.2% of world population (USAFacts, 2025): CONFIRMED; the film uses the Census primary figures (4).
   - US population 342,620,143 on 1 Jul 2026 (Census, 2 Jul 2026 story): CONFIRMED (4).
   - Japan's 1989 share (brief: only with a source): from (5), labelled "start of 1989, DMS world index".
"""
import datetime as dt
from fractions import Fraction

# ------------------------------------------------------------------ sources
MSCI_NAME = "MSCI ACWI Index (USD) factsheet"
MSCI_URL = "https://www.msci.com/documents/10199/255599/msci-acwi-net.pdf"
MSCI_ASOF = "Nov 30, 2026"                              # data date of (1), (2), (3)
MSCI_PUB = "Dec 2026"                                   # PDFs generated 2 Dec 2026
EM_NAME = "MSCI Emerging Markets Index (USD) factsheet"
EM_URL = "https://www.msci.com/documents/10199/255599/msci-emerging-markets-index-usd-net.pdf"
WORLD_URL = "https://www.msci.com/documents/10199/255599/msci-world-index-usd-net.pdf"
CENSUS_NAME = "U.S. Census Bureau: World Population Day: July 11, 2026 (CB26-SFS.9)"
CENSUS_URL = "https://www.census.gov/newsroom/stories/world-population-day.html"
CENSUS_PUB = "Jul 2, 2026"
USAF_NAME = "USAFacts: How many people live in the US?"
USAF_URL = "https://usafacts.org/answers/how-many-people-live-in-the-us/country/united-states/"
USAF_PUB = "Sep 8, 2026"
DMS_NAME = "Dimson, Marsh & Staunton: UBS Global Investment Returns Yearbook 2024, Summary Edition"
DMS_URL = ("https://www.ubs.com/content/dam/assets/ib/global/in-focus/doc/"
           "ubs-global-investment-returns-yearbook-2024-summary-edition.pdf")
DMS_PUB = "Feb 2024"
READ_ON = dt.date(2026, 12, 28)

# ------------------------------------------------------------------ (1) MSCI ACWI, 30 Nov 2026 (weights in % x 100)
W_US = 6466                                 # United States 64.66%
W_JP = 503                                  # Japan 5.03%
W_UK = 312                                  # United Kingdom 3.12%
W_TW = 306                                  # Taiwan 3.06%
W_CA = 304                                  # Canada 3.04%
W_OTHER = 2109                              # Other 21.09%
assert W_US + W_JP + W_UK + W_TW + W_CA + W_OTHER == 10_000              # the factsheet's weights add to 100.00%
assert W_US > W_JP > W_UK > W_TW > W_CA                                  # the order on the board
N_STOCKS = 2414                             # Number of constituents
N_DM, N_EM = 23, 24                         # p.1
N_COUNTRIES = N_DM + N_EM
assert N_COUNTRIES == 47
ACWI_CAP_M = Fraction("97720828.59")        # Mkt Cap (USD millions), index (free-float adjusted)
ACWI_CAP_T = round(ACWI_CAP_M / 10 ** 6, 1)
assert ACWI_CAP_T == Fraction("97.7")       # $97.7 trillion
TOP10 = [("APPLE", "US", 532), ("NVIDIA", "US", 359), ("MICROSOFT", "US", 352), ("AMAZON.COM", "US", 256),
         ("ALPHABET A", "US", 177), ("TAIWAN SEMICONDUCTOR", "TW", 174), ("BROADCOM", "US", 150),
         ("META PLATFORMS A", "US", 142), ("ALPHABET C", "US", 140), ("TESLA", "US", 121)]
TOP10_TOTAL = 2404                          # 24.04%
assert abs(sum(w for _, _, w in TOP10) - TOP10_TOTAL) <= 1                # 24.03 vs the sheet's 24.04: rounding
assert [w for _, _, w in TOP10] == sorted([w for _, _, w in TOP10], reverse=True)
N_US_TOP10 = sum(1 for _, c, _ in TOP10 if c == "US")
assert N_US_TOP10 == 9 and len(TOP10) == 10                              # 'nine of the ten biggest holdings'
W_APPLE = TOP10[0][2]
assert W_APPLE > W_JP                                                    # Apple alone outweighs all of Japan

# ------------------------------------------------------------------ (2), (3) India, computed
EM_CAP_M = Fraction("10980767.02")
WORLD_CAP_M = Fraction("86740061.57")
assert WORLD_CAP_M + EM_CAP_M == ACWI_CAP_M                             # World + EM = ACWI, to the cent
EM_SHARE = EM_CAP_M / ACWI_CAP_M                                         # 11.24%
assert round(EM_SHARE * 10000) == 1124
IN_OF_EM = Fraction("13.87")                                             # India 13.87% of MSCI EM
TW_OF_EM = Fraction("27.2")
assert round(TW_OF_EM * EM_SHARE * 100) == W_TW                          # the method gives Taiwan's 3.06% exactly
W_IN = round(IN_OF_EM * EM_SHARE * 100)                                  # 1.5586% -> 156
assert W_IN == 156
IN_SPOKEN = round(Fraction(W_IN, 100), 1)
assert IN_SPOKEN == Fraction("1.6")                                      # 'about one point six percent'
assert W_IN < W_OTHER

# ------------------------------------------------------------------ (4) people
US_POP = 342_620_143                        # 1 Jul 2026
WORLD_POP_B = Fraction("8.2")               # July 2026 (IDB projection)
PEOPLE_PCT = round(Fraction(US_POP) / (WORLD_POP_B * 10 ** 9) * 100, 1)
assert PEOPLE_PCT == Fraction("4.2")                                     # 4.178% -> 4.2% (USAFacts: 4.2%, 2025)
US_POP_M = round(Fraction(US_POP, 10 ** 6), 1)
assert US_POP_M == Fraction("342.6")
W_PPL = int(PEOPLE_PCT * 100)                                            # 420 flaps of 10,000
assert W_PPL == 420
assert round(Fraction(W_US, W_PPL)) == 15                                # the stock share is ~15x the people share

# ------------------------------------------------------------------ (5) start of 1989 (DMS world index)
Y89 = 1989
W89_JP = 4000                               # Japan 40%
W89_US = 2900                               # US 29%
W89_REST = 10_000 - W89_JP - W89_US
assert W89_REST == 3100

# ------------------------------------------------------------------ the board: 1 flap = 0.01% (100 x 100 = 10,000)
COLS = ROWS = 100
N_FLAPS = COLS * ROWS
assert N_FLAPS == 10_000
FLAP_PCT = Fraction(100, N_FLAPS)                                        # 0.01% per flap
assert FLAP_PCT == Fraction(1, 100)
W_REST = W_OTHER - W_IN                                                  # 'other' without India: 1,953
assert W_US + W_JP + W_UK + W_TW + W_CA + W_REST + W_IN == N_FLAPS


# ------------------------------------------------------------------ number formats
def pct(w):
    """Weight in hundredths of a percent -> '64.66%'."""
    return f"{w // 100}.{w % 100:02d}%"


assert pct(W_US) == "64.66%" and pct(W_JP) == "5.03%" and pct(W_IN) == "1.56%"
DOT = " \u00b7 "

# ------------------------------------------------------------------ every string on screen
# A  the hook (frame 0) and the loop
Q_TXT = ["HOW MUCH OF THE", "WORLD STOCK MARKET", "IS AMERICAN?"]
HOOK_NUM = pct(W_US)                                                     # 64.66%
HOOK_KICK = "UNITED STATES"
HOOK_SUB = f"SHARE OF MSCI'S ALL COUNTRY WORLD INDEX{DOT}{MSCI_ASOF.upper()}"
# B  the flap wall (lines 2-3, 11-12)
B_HEAD = "MSCI ACWI: WEIGHT BY COUNTRY"
B_SUB = f"{MSCI_ASOF.upper()}{DOT}{N_STOCKS:,} STOCKS{DOT}{N_COUNTRIES} COUNTRIES"
B_KEY = "1 FLAP = 0.01%"
B_KEY2 = f"{N_FLAPS:,} FLAPS = 100%"
B_US = "UNITED STATES"
B_US_PCT = pct(W_US)
B_PPL_HEAD = "WORLD POPULATION"
B_PPL_SUB = f"JULY 2026{DOT}{float(WORLD_POP_B):g} BILLION PEOPLE"
B_PPL_PCT = f"{float(PEOPLE_PCT):g}%"                                    # 4.2%
B_PPL_TXT = f"{float(US_POP_M):g} MILLION AMERICANS"
B_PPL_GHOST = f"STOCKS: {pct(W_US)}"
B_SRC = f"MSCI ACWI INDEX FACTSHEET{DOT}{MSCI_ASOF.upper()}"
B_PPL_SRC = f"US CENSUS BUREAU{DOT}{CENSUS_PUB.upper()}"
B89_HEAD = f"START OF {Y89}: WORLD INDEX"
B89_SUB = "DMS ALL-COUNTRY INDEX, BY MARKET VALUE"
B89_JP = "JAPAN"
B89_JP_PCT = f"{W89_JP // 100}%"                                          # 40%
B89_US = "UNITED STATES"
B89_US_PCT = f"{W89_US // 100}%"                                          # 29%
B89_SRC = f"DIMSON, MARSH & STAUNTON: UBS YEARBOOK 2024{DOT}{DMS_PUB.upper()}"
# B' the departures list under the wall (lines 4-6)
LIST_HEAD = ["#", "MARKET", "WEIGHT"]
LIST_DATE = f"MSCI ACWI COUNTRY WEIGHTS{DOT}{MSCI_ASOF.upper()}"
LIST_ROWS = [("01", "UNITED STATES", pct(W_US)), ("02", "JAPAN", pct(W_JP)), ("03", "UNITED KINGDOM", pct(W_UK)),
             ("04", "TAIWAN", pct(W_TW)), ("05", "CANADA", pct(W_CA)), ("··", "INDIA", pct(W_IN) + "*")]
LIST_NOTE = (f"*INDIA: {float(IN_OF_EM):g}% OF MSCI EM \u00d7 EM'S {float(round(EM_SHARE * 100, 2)):g}% OF ACWI "
             f"(MSCI FACTSHEETS){DOT}{MSCI_ASOF.upper()}")
# C1 why (line 7)
C1_Q = "WHY?"
C1_SIGN = ["WEIGHTED BY", "MARKET VALUE"]
C1_NUM = f"${float(ACWI_CAP_T):g}T"                                       # $97.7T
C1_NUM_TXT = f"ALL {N_STOCKS:,} STOCKS, FREE-FLOAT VALUE"
C1_SRC = f"MSCI ACWI FACTSHEET{DOT}{MSCI_ASOF.upper()}"
# C2 the top 10 (lines 8-9)
C2_HEAD = "TOP 10 HOLDINGS"
C2_SUB = f"MSCI ACWI{DOT}{MSCI_ASOF.upper()}"
C2_COLS = ["HOLDING", "CTRY", "WEIGHT"]
C2_ROWS = [(n, c, pct(w)) for n, c, w in TOP10]
C2_NINE = f"{N_US_TOP10} OF {len(TOP10)}"
C2_NINE_TXT = "ARE AMERICAN"
# C3 Apple vs Japan (line 10)
C3_HEAD = "ONE COMPANY VS ONE COUNTRY"
C3_A = "APPLE"
C3_A_PCT = pct(W_APPLE)
C3_J = ["ALL OF", "JAPAN"]
C3_J_PCT = pct(W_JP)
C3_KEY = "1 FLAP = 0.01% OF THE INDEX"
C3_SRC = f"MSCI ACWI FACTSHEET{DOT}{MSCI_ASOF.upper()}"
# D the lesson (line 13)
D_SIGN = ["IN THE HEADLINES", "\u201cTHE MARKET\u201d", "= MOSTLY US COMPANIES"]
D_SUB = "AND THE MIX SHIFTS OVER THE DECADES"
# fixed lines
SOURCES_TXT = f"SOURCES: MSCI ACWI FACTSHEET (NOV 2026){DOT}US CENSUS BUREAU{DOT}UBS YEARBOOK 2024{DOT}SEE DESCRIPTION"
DISCLAIMER_TXT = f"FOR EDUCATION ONLY{DOT}NOT FINANCIAL ADVICE{DOT}NO STOCK OR COUNTRY TIPS"

# every on-screen string that holds a digit, with its source or formula
FIGURES = {
    HOOK_NUM: "(1) p.2 United States 64.66%, 30 Nov 2026",
    HOOK_SUB: "(1) data date",
    B_SUB: "(1) p.1-2: 2,414 constituents; 23 DM + 24 EM = 47 countries",
    B_KEY: "scale: 10,000 flaps = 100%",
    B_KEY2: "100 x 100",
    B_PPL_SUB: "(4) world 8.2 billion in July 2026",
    B_PPL_PCT: "(4) 342,620,143 / 8.2 billion = 4.18% -> 4.2% (420 flaps)",
    B_PPL_TXT: "(4) 342,620,143 -> 342.6 million",
    B_PPL_GHOST: "(1)",
    B89_HEAD: "(5) start-1989",
    B89_JP_PCT: "(5) Japan 40% of the world index at start-1989 (4,000 flaps)",
    B89_US_PCT: "(5) US 29% (2,900 flaps)",
    B89_SRC: "(5)",
    **{f"{a} {b} {c}": "(1) p.2 country weights" for a, b, c in LIST_ROWS[:5]},
    f"{LIST_ROWS[5][0]} {LIST_ROWS[5][1]} {LIST_ROWS[5][2]}": "13.87% x 10,980,767.02/97,720,828.59 = 1.5586% (2)(1)",
    LIST_NOTE: "(2): India 13.87% of EM; EM cap / ACWI cap = 11.24%",
    C1_NUM: "(1) index mkt cap USD 97,720,828.59 million = $97.7 trillion",
    C1_NUM_TXT: "(1) 2,414 constituents",
    C2_HEAD: "(1) top 10 constituents",
    **{f"{n} {c} {w}": "(1) p.2 top 10 constituents" for n, c, w in C2_ROWS},
    C2_NINE: "(1) 9 of the 10 are US (TSMC is TW)",
    C3_A_PCT: "(1) Apple 5.32%",
    C3_J_PCT: "(1) Japan 5.03%",
    C3_KEY: "scale",
}
