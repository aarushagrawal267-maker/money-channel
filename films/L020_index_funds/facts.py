"""L020_index_funds: every figure the film may show or say.

REMAKE of L003_index_funds (owner order, 15 Dec 2026: no new research). Constants, source comments and asserts are
copied from pipeline/specs/L003_index_funds.py (sources checked there on 2026-11-21); nothing is added. Importing this
module re-runs the asserts. Date labels (the *_LABEL strings) go on screen next to their figure.
"""
# ---------------------------------------------------------------- sourced figures (verbatim from the old spec)
# S&P Dow Jones Indices, SPIVA U.S. Scorecard Mid-Year 2026 (data to June 30, 2026), Report 1a,
# "All Large-Cap Funds vs S&P 500", % of funds underperforming. Primary PDF blocks automated
# fetches; figures as reproduced identically by two independent summaries of the report
# (retirementliteracyfoundation.org, assetwhisper.com), checked 2026-11-21.
LC_UNDER = {"5 yrs": 89.32, "10 yrs": 83.33, "15 yrs": 90.49, "20 yrs": 92.61}
# Same report, Report 2 (survivorship): share of large-cap funds alive in mid-2006 still alive in mid-2026.
LC_SURVIVE_20Y = 0.3652
# SPIVA U.S. Year-End 2025 (S&P DJI, March 2026): 79% of large-cap funds trailed the S&P 500 in 2025.
LC_UNDER_2025 = 0.79

# S&P DJI, U.S. Persistence Scorecard Year-End 2025 (published May 2026):
# 164 large-cap funds in the top quartile at end-2021; 0.00% still top quartile at end-2023, -2024, -2025.
PERSIST_TOPQ_START = 164
PERSIST_TOPQ_STAYED = 0
# Same report: large-cap funds above median in 2021 that stayed above median through 2025.
PERSIST_TOPHALF = 0.045

# ICI Research Perspective "Trends in the Expenses and Fees of Funds, 2025" (Vol. 32 No. 1, March 2026),
# Figure 6: asset-weighted average expense ratios, 2025.
FEE_ACTIVE = 0.0064         # actively managed equity mutual funds
FEE_INDEX = 0.0005          # index equity mutual funds

# ICI 2026 Investment Company Fact Book (April 2026), ch. 2: index mutual funds + index ETFs.
INDEX_SHARE_2025 = 0.52     # share of long-term fund assets, year-end 2025
INDEX_SHARE_2010 = 0.19     # year-end 2010
INDEX_TNA_2025 = 19.1e12    # total net assets, year-end 2025

# William F. Sharpe, "The Arithmetic of Active Management", Financial Analysts Journal 47(1), Jan/Feb 1991.
SHARPE_YEAR = 1991

# Vanguard press release, Aug 31, 2026 (50th anniversary of the Vanguard 500 Index Fund):
# First Index Investment Trust launched Aug 31, 1976; raised $11.3M vs a $150M target.
FIRST_INDEX_RAISED = 11.3e6
FIRST_INDEX_TARGET = 150e6
VANGUARD_FOUNDED = 1975     # old spec script: "In 1975, John Bogle founded Vanguard."

# Berkshire Hathaway 2017 shareholder letter (Feb 24, 2018), "The Bet is Over" section.
BET_FINAL = {"A": 21.7, "B": 42.3, "C": 87.7, "D": 2.8, "E": 27.0}   # cumulative gain 2008-2017, %
BET_ANNUAL = {"A": 2.0, "B": 3.6, "C": 6.5, "D": 0.3, "E": 2.4}      # average annual gain, %
BET_INDEX_FINAL, BET_INDEX_ANNUAL = 125.8, 8.5
BET_INDEX_2008 = -37.0      # S&P index fund, 2008
BET_HEDGE_FUNDS = 200       # "more than 200 hedge funds"
BET_FIXED_FEE = 0.025       # "fixed fees averaging a staggering 2 1/2% of assets or so"
BET_PRIZE = 1e6
BET_DONATED = 2_222_279     # received by Girls Inc. of Omaha
BET_YEAR = 2007             # old spec script: "In 2007, he made a one million dollar bet"
# The quote (old spec, ch. 5, from the same letter): typeset in the film, words exactly as the old spec has them.
QUOTE = ("Performance comes,", "performance goes.", "Fees never falter.")
QUOTE_SRC = "WARREN BUFFETT  ·  BERKSHIRE HATHAWAY 2017 SHAREHOLDER LETTER (FEB 24, 2018)"

# RBC Wealth Management, "The Great Narrowing: S&P 500 concentration" (Jan 22, 2026):
TOP10_2025 = 0.407          # weight of 10 largest S&P 500 companies, year-end 2025 (record)
TOP10_RANGE = (0.18, 0.23)  # "hovered stably around 18%-23% between 1990 and 2015"

# ---------------------------------------------------------------- computed figures (asserts from the old spec)
under20 = LC_UNDER["20 yrs"] / 100
assert under20 > 0.9                                   # "more than nine out of ten"
assert 1 - under20 < 0.1                               # "fewer than one in ten" beat it
assert abs(LC_UNDER_2025 - 0.8) < 0.015                # "about four in five" trailed in 2025
assert 1 / 3 < LC_SURVIVE_20Y < 0.40                   # "just over a third" survived

PER_10K_ACTIVE = 10_000 * FEE_ACTIVE
PER_10K_INDEX = 10_000 * FEE_INDEX
assert round(PER_10K_ACTIVE) == 64 and round(PER_10K_INDEX) == 5    # "$64 vs $5 a year"
assert FEE_ACTIVE - FEE_INDEX < 0.01                   # "less than one percent"

# Fee drag illustration: $100,000, 30 years, 7% a year before fees (hypothetical).
P0, GROSS, YEARS = 100_000, 0.07, 30
def grow(fee, yrs=YEARS):
    return P0 * (1 + GROSS - fee) ** yrs
END_INDEX, END_ACTIVE = grow(FEE_INDEX), grow(FEE_ACTIVE)
FEE_GAP = END_INDEX - END_ACTIVE
assert 745_000 < END_INDEX < 755_000                   # "about seven hundred and fifty thousand"
assert 635_000 < END_ACTIVE < 637_000                  # "about six hundred and thirty-six thousand"
assert 110_000 < FEE_GAP < 115_000                     # "almost one hundred and fifteen thousand"

# Sharpe illustration: market 8%, average active dollar = market minus average fee.
MKT = 8.0
AVG_ACTIVE_NET = round(MKT - FEE_ACTIVE * 100, 2)
assert AVG_ACTIVE_NET == 7.36

# Persistence: chance of staying top half four more years by coin flip.
COIN4 = 0.5 ** 4
assert COIN4 == 0.0625                                 # "six point two five percent"
assert PERSIST_TOPHALF < COIN4                         # "worse than coin flips"

# Bet arithmetic
avg_final = sum(BET_FINAL.values()) / 5
avg_annual = sum(BET_ANNUAL.values()) / 5
assert round(avg_final, 1) == 36.3
assert abs(avg_annual - 3.0) < 0.05                    # "about three percent a year"
assert max(BET_ANNUAL.values()) == 6.5 and max(BET_FINAL.values()) == 87.7
assert min(BET_FINAL.values()) == 2.8
assert abs((1 + BET_INDEX_ANNUAL / 100) ** 10 - (1 + BET_INDEX_FINAL / 100)) < 0.01   # 8.5%/yr ~ +125.8%
assert BET_DONATED > 2.2e6                             # "over two point two million"
assert FIRST_INDEX_RAISED / FIRST_INDEX_TARGET < 0.08  # raised under a tenth of the goal
assert 0.40 < TOP10_2025 < 0.41                        # "about forty-one percent" (40.7)
assert INDEX_TNA_2025 / 1e12 == 19.1

# ---------------------------------------------------------------- film-only checks (arithmetic on the facts above; no new data)
assert round(LC_UNDER["20 yrs"], 1) == 92.6            # the hook number, shown as 92.6%
assert round(under20 * 100) == 93                      # one dot = one fund in 100: 93 of 100 behind the pacer
assert round(LC_SURVIVE_20Y * 100, 1) == 36.5          # 36.5% still alive (100-dot field: 36.5 dots)
assert 2025 - 2010 == 15                               # "up from nineteen percent fifteen years earlier"
assert round(FIRST_INDEX_RAISED / FIRST_INDEX_TARGET * 100, 1) == 7.5   # "under a tenth of the goal"
assert round(PER_10K_ACTIVE / PER_10K_INDEX) == 13     # (not spoken) the active fee is about 13 x the index fee
# stage 2 (chapters 2 and 3): on-screen forms of figures above (arithmetic only)
assert f"{END_INDEX:,.0f}" == "750,626" and f"{END_ACTIVE:,.0f}" == "635,843" and f"{FEE_GAP:,.0f}" == "114,783"   # ch3 E, F labels
FEE_DIFF_PTS = round((FEE_ACTIVE - FEE_INDEX) * 100, 2)
assert FEE_DIFF_PTS == 0.59                            # ch3 F: 0.64% - 0.05% = 0.59 points a year ("less than one percent")
assert round(100 * FEE_ACTIVE, 2) == 0.64 and round(100 * FEE_INDEX, 2) == 0.05   # ch2 E, ch3 D labels
assert round(MKT - FEE_ACTIVE * 100, 2) == AVG_ACTIVE_NET    # ch3 D waterfall: 8% - 0.64% = 7.36%
# typeset cards (ch2 A, ch3 A): the words in the source comments above, nothing more
FIRST_INDEX_NAME, FIRST_INDEX_LAUNCHED, FIRST_INDEX_YEAR = "FIRST INDEX INVESTMENT TRUST", "AUG 31, 1976", 1976
assert FIRST_INDEX_YEAR - VANGUARD_FOUNDED == 1 and FIRST_INDEX_LAUNCHED.endswith(str(FIRST_INDEX_YEAR))
SHARPE_TITLE = ("The Arithmetic", "of Active", "Management")      # "The Arithmetic of Active Management"
SHARPE_AUTHOR, SHARPE_JOURNAL = "WILLIAM F. SHARPE", "FINANCIAL ANALYSTS JOURNAL  ·  JAN/FEB 1991"
assert SHARPE_JOURNAL.endswith(str(SHARPE_YEAR))
SRC_SPIVA = "S&P DJI SPIVA U.S. SCORECARD, MID-YEAR 2026"
SRC_SPIVA25 = "S&P DJI SPIVA U.S. SCORECARD, YEAR-END 2025"
SRC_PERSIST = "S&P DJI U.S. PERSISTENCE SCORECARD, YEAR-END 2025"
SRC_ICI_FEES = "ICI, TRENDS IN THE EXPENSES AND FEES OF FUNDS, 2025 (MARCH 2026)"
SRC_ICI_BOOK = "ICI 2026 INVESTMENT COMPANY FACT BOOK"
SRC_BET = "BERKSHIRE HATHAWAY 2017 SHAREHOLDER LETTER"
SRC_RBC = "RBC WEALTH MANAGEMENT, JAN 22, 2026"
SRC_VANGUARD = "VANGUARD, AUG 31, 2026"
L20Y = "20 YEARS TO JUNE 30, 2026"
FEE_LABEL = "2025 · ASSET-WEIGHTED AVERAGE · US STOCK MUTUAL FUNDS"
ILLUS = "ILLUSTRATION, NOT A PREDICTION"
DISCLAIMER = "PAST PERFORMANCE DOESN'T GUARANTEE FUTURE RESULTS · NOT INVESTMENT ADVICE"

# stage 3 (chapters 4 and 5): on-screen forms of figures above (arithmetic only; no new data)
BET_START, BET_END = 2008, 2017                        # "cumulative gain 2008-2017"; the bet ran ten years
assert BET_END - BET_START + 1 == 10 and BET_START == BET_YEAR + 1    # "made in 2007", "over ten years"
assert BET_INDEX_2008 == -37.0 and f"{BET_INDEX_FINAL:.1f}" == "125.8" and f"{BET_INDEX_ANNUAL:.1f}" == "8.5"
assert sorted(BET_FINAL) == list("ABCDE") and BET_FINAL["C"] == 87.7 and BET_FINAL["D"] == 2.8   # ch4 E lanes
assert max(BET_ANNUAL, key=BET_ANNUAL.get) == max(BET_FINAL, key=BET_FINAL.get) == "C"           # best of five = C
assert BET_INDEX_FINAL > max(BET_FINAL.values()) and BET_INDEX_ANNUAL > max(BET_ANNUAL.values())  # "the index fund still won"
assert f"{BET_DONATED:,.0f}" == "2,222,279" and 2.2 < BET_DONATED / BET_PRIZE < 2.3   # ch4 F: one scale, $1M -> $2.22M
assert round(BET_FIXED_FEE * 100, 1) == 2.5            # ch4 C: "~2.5%" (Buffett: "2 1/2% of assets or so")
PERSIST_YEARS = (2021, 2025)                           # top quarter / top half at end-2021, checked through 2025
assert PERSIST_YEARS[1] - PERSIST_YEARS[0] == 4        # four more years: coin flips 1/2 x 1/2 x 1/2 x 1/2
assert round(PERSIST_TOPHALF * 100, 1) == 4.5 and round(COIN4 * 100, 2) == 6.25
assert round(100 - LC_SURVIVE_20Y * 100, 1) == 63.5    # ch5 E: 63.5 rows of 100 struck (closed or merged)
assert f"${INDEX_TNA_2025 / 1e12:.1f}T" == "$19.1T"
assert round(INDEX_SHARE_2025 * 100) == 52 and round(INDEX_SHARE_2010 * 100) == 19
SCORECARD_TITLE = ("S&P DOW JONES INDICES", "U.S. PERSISTENCE SCORECARD", "YEAR-END 2025")   # ch5 A cover (title only)
assert SRC_PERSIST.endswith("YEAR-END 2025")

# stage 4 (chapter 6 and the finale): on-screen forms of figures above (arithmetic only; no new data)
TOP10_YEARS = (1990, 2015)                             # RBC: "between 1990 and 2015" (spoken "from the early 1990s to the mid-2010s")
assert f"{TOP10_2025 * 100:.1f}" == "40.7" and round(TOP10_2025 * 100) == 41      # "about forty-one percent"
TOP10_RANGE_LABEL = f"{TOP10_RANGE[0] * 100:.0f}–{TOP10_RANGE[1] * 100:.0f}%"
assert TOP10_RANGE_LABEL == "18–23%" and TOP10_2025 > TOP10_RANGE[1]               # a record, above the old range
TOP10_LABEL = "YEAR-END 2025"
assert BET_INDEX_2008 == -37.0 and BET_START == 2008   # ch6 C: "the bet's first year" = 2008, the S&P index fund
assert round(100 * FEE_INDEX, 2) == 0.05               # ch6 D, E: "minus a small fee" (the 2025 average index fee)
assert round(LC_UNDER_2025 * 100) == 79 and round(LC_UNDER["20 yrs"], 1) == 92.6     # ch6 F, the finale
assert round(under20 * 100) == 93 and 100 - round(under20 * 100) == 7                 # finale: 93 behind the pacer, 7 ahead
assert f"{P0:,.0f}" == "100,000" and f"{END_INDEX:,.0f}" == "750,626"                # ch6 F: low costs + time (ch3's illustration)

if __name__ == "__main__":
    print(f"20y under {under20:.2%} | fee gap ${FEE_GAP:,.0f} (index ${END_INDEX:,.0f}, active ${END_ACTIVE:,.0f}) "
          f"| bet avg final {avg_final:.1f}% avg annual {avg_annual:.2f}% | raised {FIRST_INDEX_RAISED / FIRST_INDEX_TARGET:.1%} of goal")
