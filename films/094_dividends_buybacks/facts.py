"""094_dividends_buybacks: every figure the film may say or show.

REMAKE of 050_dividends_buybacks (owner order, 15 Dec 2026: no new research). The first two blocks are copied from
pipeline/specs/050_dividends_buybacks.py (constants, source comments, arithmetic and asserts); nothing is added. The
third block re-checks the arithmetic behind every string the film puts on screen. Importing this module (or running
it) re-runs every assert.
"""

# ---------------------------------------------------------------- sourced facts (old spec, verbatim)
# S&P Dow Jones Indices press release, "S&P 500 Q3 2025 Buybacks Post Modest 6.2% Gain to $249.0 Billion ..."
# (Dec 18, 2025; via PR Newswire, read 2026-11-25): "The 12-month September 2025 expenditure was a record $1.020
# trillion"; "For the 12-month September 2025 period, dividends set a record $664.9 billion payment"; "Total
# shareholder returns for the 12-month September 2025 period increased 9.8% to a record $1.685 trillion".
# (This is the latest S&P DJI buyback release we could confirm; the Q4 2025 / later releases did not surface.)
BUYBACKS_12M = 1_020e9
DIVIDENDS_12M = 664.9e9
TOTAL_RETURN_12M = 1_685e9
# Same release: buybacks are subject to a 1% US excise tax on net buybacks (in force since 2023).

# ---------------------------------------------------------------- simplified example (old spec, verbatim)
# A company worth $10,000 (including $100 of spare cash) with 100 shares. You own 1 share. It returns the $100.
# Assumes the market values the company at exactly its worth (no price noise), no taxes, no fees.
COMPANY_VALUE, SHARES, CASH_OUT = 10_000, 100, 100
price0 = COMPANY_VALUE / SHARES
# Dividend: $1 per share paid out; company now worth $9,900 over 100 shares.
div_per_share = CASH_OUT / SHARES
price_after_div = (COMPANY_VALUE - CASH_OUT) / SHARES
you_div = price_after_div + div_per_share
# Buyback: company buys shares at $100 each with the $100; company worth $9,900 over 99 shares.
bought = CASH_OUT / price0
shares_after = SHARES - bought
price_after_bb = (COMPANY_VALUE - CASH_OUT) / shares_after
you_bb = price_after_bb

assert price0 == 100 and div_per_share == 1 and price_after_div == 99     # "one dollar", "drops to ninety-nine"
assert you_div == 100                                                        # $99 share + $1 cash
assert bought == 1 and shares_after == 99                                    # "buys one share", "ninety-nine shares"
assert COMPANY_VALUE - CASH_OUT == 9_900 and price_after_bb == 100           # "still one hundred each"
assert you_div == you_bb                                                     # "same value either way" (day one)
assert abs(BUYBACKS_12M + DIVIDENDS_12M - TOTAL_RETURN_12M) < 1e9            # release totals add up
assert BUYBACKS_12M > 1e12                                                   # "over a trillion dollars"
assert round(DIVIDENDS_12M / 1e9) == 665                                     # "six hundred sixty-five billion"

DATE_LABEL = "12 MONTHS TO SEPT 2025"                     # the release's period, on screen with both totals
SOURCE_LABEL = "S&P DOW JONES INDICES · RELEASE OF DEC 18, 2025"
EXAMPLE_LABEL = "SIMPLIFIED EXAMPLE · NO TAXES, NO FEES, NO PRICE NOISE"   # old spec: "no price noise, no taxes, no fees"

# ---------------------------------------------------------------- checks behind the film's own screen text
usd = lambda v: f"${v:,.0f}"                                                   # noqa: E731
AFTER = COMPANY_VALUE - CASH_OUT                                               # what the company is worth once the cash is out
assert usd(COMPANY_VALUE) == "$10,000" and usd(price0) == "$100" and usd(CASH_OUT) == "$100"
assert usd(AFTER) == "$9,900"
assert usd(div_per_share) == "$1" and usd(price_after_div) == "$99"            # "$1 PER SHARE", "$99"
assert f"{usd(price_after_div)} + {usd(div_per_share)} = {usd(you_div)}" == "$99 + $1 = $100"
assert f"{usd(AFTER)} ÷ {SHARES:.0f} = {usd(price_after_div)}" == "$9,900 ÷ 100 = $99"
assert f"{usd(AFTER)} ÷ {shares_after:.0f} = {usd(price_after_bb)}" == "$9,900 ÷ 99 = $100"
assert usd(you_bb) == "$100" and usd(you_div) == "$100"                        # the two paths of the hook
assert CASH_OUT == bought * price0                                             # the buyback pays a fair $100 for one $100 share
# "YOUR SLICE: 1 OF 100 -> 1 OF 99": you hold 1 share before and after; 1/99 > 1/100
assert 1 / shares_after > 1 / SHARES
# the ring: 100 slices of 3.6 degrees; after the buyback 99 slices share the full circle
assert abs(360 / SHARES - 3.6) < 1e-9 and 360 / shares_after > 360 / SHARES
# the coins: one $1 coin per share, 100 coins = the $100 of spare cash
assert SHARES * div_per_share == CASH_OUT

# the real-world bars, to one scale
BB_TXT = f"${BUYBACKS_12M / 1e12:.3f}T"                       # the release says "$1.020 trillion"
DV_TXT = f"${DIVIDENDS_12M / 1e9:.1f}B"                       # the release says "$664.9 billion"
TOT_TXT = f"${TOTAL_RETURN_12M / 1e12:.3f}T"
assert BB_TXT == "$1.020T" and DV_TXT == "$664.9B" and TOT_TXT == "$1.685T"
BAR_RATIO = DIVIDENDS_12M / BUYBACKS_12M                       # dividend bar length / buyback bar length
assert abs(BAR_RATIO - 0.6519) < 1e-3

if __name__ == "__main__":
    print(f"dividend: ${price_after_div:.0f} + ${div_per_share:.0f}; buyback: {shares_after:.0f} shares @ ${price_after_bb:.0f}")
    print(f"buybacks {BB_TXT}, dividends {DV_TXT}, total {TOT_TXT}; dividend bar = {BAR_RATIO:.4f} x buyback bar")
    print("all asserts pass")
