"""099_four_percent_rule: every figure the film may say or show.

REMAKE of 067_four_percent_rule (owner order, 15 Dec 2026: no new research). The constants, their source comments and
the asserts are copied from pipeline/specs/067_four_percent_rule.py; nothing is added. Importing this module (or
running it) re-runs the old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of
them to the old constants, so a typo cannot reach the picture."""

# ---------------------------------------------------------------- sourced facts (verbatim from the old spec)
# William P. Bengen, "Determining Withdrawal Rates Using Historical Data", Journal of Financial Planning,
# October 1994 (pp. 14-24). Uses historical US stock, bond and inflation data. Key findings (quoted in the paper's
# summary): "Assuming a minimum requirement of 30 years of portfolio longevity, a first-year withdrawal of 4
# percent, followed by inflation-adjusted withdrawals in subsequent years, should be safe"; "In no past case has
# it caused a portfolio to be exhausted before 33 years" (that test, Figure 1(B), is a 50/50 stock/bond mix; the
# 75%-stock minimum is "a year or less" different, so the 33 years is NOT claimed for 50-75% stocks); recommended
# starting allocation "between 50-percent and 75-percent" stocks. (Fact-checked 2026-12-02 vs JFP reprint, Mar 2004.)
BENGEN_YEAR = 1994
RULE = 0.04
HORIZON_YEARS = 30
SHORTEST_LASTED = 33
STOCKS_MIN, STOCKS_MAX = 50, 75
# Cooley, Hubbard & Walz ("Trinity study"), "Retirement Savings: Choosing a Withdrawal Rate That Is Sustainable",
# AAII Journal, Feb 1998 (US data 1926-1995): 3%-4% inflation-adjusted withdrawals gave high success rates for
# stock-heavy portfolios. Mentioned in the description only.
TRINITY_YEAR = 1998
# Morningstar, "The State of Retirement Income" (published Dec 3, 2025, for 2026): base-case safe starting
# withdrawal rate 3.9% for a 30-year retirement, 90% probability of not running out, 30%-50% in stocks,
# excluding Social Security. Down to 3.5% for a 35-year horizon (same research).
MSTAR_RATE = 0.039
MSTAR_35Y = 0.035

# ---------------------------------------------------------------- illustration (not a forecast)
NEST_EGG = 1_000_000
INFLATION_EXAMPLE = 0.03                     # example inflation rate, clearly labelled on screen
Y1 = NEST_EGG * RULE
Y2 = Y1 * (1 + INFLATION_EXAMPLE)
MSTAR_Y1 = NEST_EGG * MSTAR_RATE
MULTIPLE = 1 / RULE                          # "25 times your yearly spending"

# ---------------------------------------------------------------- the old spec's checks behind spoken / shown claims
assert Y1 == 40_000                                          # "forty thousand a year"
assert round(Y2) == 41_200                                   # "forty-one thousand two hundred"
assert round(MSTAR_Y1) == 39_000 and MSTAR_RATE * 1000 == 39  # "three point nine percent" -> $39,000 a year
assert round(MULTIPLE) == 25 and abs(40_000 * MULTIPLE - NEST_EGG) < 1e-6   # "twenty-five times" / $40K x 25 = $1M
assert BENGEN_YEAR == 1994 and SHORTEST_LASTED == 33 and HORIZON_YEARS == 30
assert (STOCKS_MIN, STOCKS_MAX) == (50, 75)                  # description: "he suggested 50-75% stocks"
assert MSTAR_35Y < MSTAR_RATE < RULE                         # longer retirement -> lower safe rate

# ---------------------------------------------------------------- the new film's other figures (same constants)
# The coin tray: $1,000,000 drawn as 100 brass coins of $10,000 each (an illustration of the arithmetic).
COIN = 10_000
COINS = NEST_EGG / COIN
assert COINS == 100
COINS_Y1 = Y1 / COIN                                          # 4 coins = $40,000 (4% of 100 coins)
assert COINS_Y1 == 4 and COINS_Y1 == RULE * COINS
COINS_Y2 = Y2 / COIN                                          # 4.12 coins = $41,200 (a thin sliver more)
assert abs(COINS_Y2 - 4.12) < 1e-9
INFL_ADD = Y2 - Y1                                            # the year-two raise: $1,200
assert round(INFL_ADD) == 1_200
# Morningstar's two rates on the same $1M (the 35-year figure is the old spec's 3.5%, times the same $1M)
MSTAR_35Y_Y1 = NEST_EGG * MSTAR_35Y
assert round(MSTAR_35Y_Y1) == 35_000
COINS_MSTAR = MSTAR_Y1 / COIN                                 # 3.9 coins
COINS_35Y = MSTAR_35Y_Y1 / COIN                               # 3.5 coins
assert abs(COINS_MSTAR - 3.9) < 1e-9 and abs(COINS_35Y - 3.5) < 1e-9
MSTAR_HORIZON, MSTAR_HORIZON_35 = 30, 35                      # "for a 30-year retirement" / "a 35-year horizon"
MSTAR_PROB = 90                                               # "90% probability of not running out"
MSTAR_STOCKS = (30, 50)                                       # "30%-50% in stocks"
# The target: 25 x one year's spending. The tray regroups into 25 groups of 4 coins: 25 x 4 = 100 coins = $1M
GROUPS = round(MULTIPLE)
assert GROUPS * COINS_Y1 == COINS and GROUPS * Y1 == NEST_EGG
# Bengen's horizon and result on one ruler: aim 30 years, shortest case 33 years; the ruler runs to 35 (Morningstar)
assert HORIZON_YEARS < SHORTEST_LASTED < MSTAR_HORIZON_35
# Bengen's 33 years is for half stocks, half bonds (old spec note: not claimed for 50-75% stocks)
HALF_STOCKS = 50
assert HALF_STOCKS == STOCKS_MIN
# The 30 yearly withdrawals drawn on the ruler (illustration at the example 3% inflation): year n = Y1 x 1.03^(n-1).
# Only year 1 and year 2 carry a figure on screen; the rest are unlabelled heights.
YEARLY = [Y1 * (1 + INFLATION_EXAMPLE) ** (n - 1) for n in range(1, HORIZON_YEARS + 1)]
assert YEARLY[0] == Y1 and round(YEARLY[1]) == 41_200 and len(YEARLY) == 30

# ---------------------------------------------------------------- what the film puts on screen
NEST_TXT = f"${NEST_EGG:,.0f}"                                # "$1,000,000"
NEST_SHORT_TXT = f"${NEST_EGG / 1e6:.0f} MILLION"             # "$1 MILLION"
COIN_TXT = f"${COIN:,.0f}"                                    # "$10,000"
RULE_TXT = f"{RULE * 100:.0f}%"                               # "4%"
Y1_TXT = f"${Y1:,.0f}"                                        # "$40,000"
Y2_TXT = f"${round(Y2):,.0f}"                                 # "$41,200"
INFL_TXT = f"{INFLATION_EXAMPLE * 100:.0f}%"                  # "3%"
INFL_ADD_TXT = f"+${round(INFL_ADD):,.0f}"                    # "+$1,200"
HORIZON_TXT = f"{HORIZON_YEARS}"                              # "30"
LASTED_TXT = f"{SHORTEST_LASTED}"                             # "33"
YEAR_TXT = f"{BENGEN_YEAR}"                                   # "1994"
MSTAR_TXT = f"{MSTAR_RATE * 100:.1f}%"                        # "3.9%"
MSTAR_Y1_TXT = f"${round(MSTAR_Y1):,.0f}"                     # "$39,000"
M35_TXT = f"{MSTAR_35Y * 100:.1f}%"                           # "3.5%"
M35_Y1_TXT = f"${round(MSTAR_35Y_Y1):,.0f}"                   # "$35,000"
MULT_TXT = f"{GROUPS}"                                        # "25"
STOCKS_TXT = f"{STOCKS_MIN}–{STOCKS_MAX}%"                    # "50–75%"
assert (NEST_TXT, NEST_SHORT_TXT, COIN_TXT, RULE_TXT, Y1_TXT, Y2_TXT) == \
       ("$1,000,000", "$1 MILLION", "$10,000", "4%", "$40,000", "$41,200")
assert (INFL_TXT, INFL_ADD_TXT, HORIZON_TXT, LASTED_TXT, YEAR_TXT) == ("3%", "+$1,200", "30", "33", "1994")
assert (MSTAR_TXT, MSTAR_Y1_TXT, M35_TXT, M35_Y1_TXT, MULT_TXT) == ("3.9%", "$39,000", "3.5%", "$35,000", "25")

if __name__ == "__main__":
    print(f"Y1 ${Y1:,.0f}, Y2 ${Y2:,.0f}; Morningstar ${MSTAR_Y1:,.0f} (30 y), ${MSTAR_35Y_Y1:,.0f} (35 y); "
          f"target {MULTIPLE:.0f}x; coins {COINS:.0f}, {COINS_Y1:g}, {COINS_Y2:g}, {COINS_MSTAR:g}, {COINS_35Y:g}")
