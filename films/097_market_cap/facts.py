"""097_market_cap: every figure the film may say or show.

REMAKE of 028_market_cap (owner order, 15 Dec 2026: no new research). The constants, their source comments and the
asserts are copied from pipeline/specs/028_market_cap.py; nothing is added. Importing this module (or running it)
re-runs the old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to the
old constants, so a typo cannot reach the picture. Every share price is the close of PRICE_DATE (Nov 18, 2026)."""

# ---------------------------------------------------------------- sourced facts (verbatim from the old spec)
# Revenue and net income, last full fiscal year (SEC XBRL company facts from each Form 10-K):
# Walmart FY2026 (Feb 1, 2025 - Jan 31, 2026), Form 10-K filed Mar 13, 2026: total revenues $713,163M,
# consolidated net income attributable to Walmart $21,893M.
WMT_REVENUE = 713.163e9
WMT_NET_INCOME = 21.893e9
# Microsoft FY2026 (Jul 1, 2025 - Jun 30, 2026), Form 10-K filed Jul 29, 2026: revenue $331,839M, net income $133,749M.
MSFT_REVENUE = 331.839e9
MSFT_NET_INCOME = 133.749e9
# Shares outstanding, cover page of the latest filing (SEC EDGAR):
# Microsoft Form 10-Q filed Oct 28, 2026: 7,426,194,552 shares as of Oct 22, 2026.
# Walmart Form 10-Q filed Aug 28, 2026: 7,933,746,241 shares as of Aug 26, 2026.
MSFT_SHARES = 7_426_194_552
WMT_SHARES = 7_933_746_241
# Closing share prices on Nov 18, 2026 (stockanalysis.com price history, checked 2026-11-22; MSFT close also
# reported by Gotrade news, Nov 19, 2026).
PRICE_DATE = "Nov 18, 2026"
MSFT_PRICE = 508.29
WMT_PRICE = 127.36

# ---------------------------------------------------------------- the old spec's checks behind spoken / shown claims
msft_cap = MSFT_PRICE * MSFT_SHARES
wmt_cap = WMT_PRICE * WMT_SHARES
assert 3.75e12 < msft_cap < 3.85e12, msft_cap          # "about three point eight trillion dollars"
assert 0.95e12 < wmt_cap < 1.05e12, wmt_cap            # "about one trillion"
sales_ratio = WMT_REVENUE / MSFT_REVENUE
assert 2.0 < sales_ratio < 2.3, sales_ratio            # "more than twice as much"
value_ratio = msft_cap / wmt_cap
assert 3.5 < value_ratio < 4.0, value_ratio            # "almost four times as much"
msft_margin = MSFT_NET_INCOME / MSFT_REVENUE
wmt_margin = WMT_NET_INCOME / WMT_REVENUE
assert round(msft_margin * 100) == 40, msft_margin     # "about forty cents of every dollar"
assert round(wmt_margin * 100) == 3, wmt_margin        # "about three cents"
msft_ps = msft_cap / MSFT_REVENUE
wmt_ps = wmt_cap / WMT_REVENUE
assert round(msft_ps) == 11, msft_ps                   # "about eleven dollars per dollar of sales"
assert round(wmt_ps, 1) == 1.4, wmt_ps                 # "about one dollar forty"
assert round(MSFT_PRICE) == 508 and round(MSFT_SHARES / 1e9, 1) == 7.4
cap_b = {"Microsoft": round(msft_cap / 1e9), "Walmart": round(wmt_cap / 1e9)}

# ---------------------------------------------------------------- the new script's other figures (same constants)
# Walmart's price x shares is SHOWN (not spoken) beside "Walmart? About one trillion."; both come from the old spec.
assert round(WMT_PRICE) == 127 and round(WMT_SHARES / 1e9, 1) == 7.9
assert WMT_REVENUE > MSFT_REVENUE and msft_cap > wmt_cap        # "the bigger seller isn't always worth more"
assert 1 / value_ratio < 1 < sales_ratio

# ---------------------------------------------------------------- what the film puts on screen
SALES_WMT_TXT = f"${WMT_REVENUE / 1e9:.0f}B"            # "$713B"
SALES_MSFT_TXT = f"${MSFT_REVENUE / 1e9:.0f}B"          # "$332B"
CAP_MSFT_TXT = f"${msft_cap / 1e12:.1f}T"              # "$3.8T"
CAP_WMT_TXT = f"${wmt_cap / 1e12:.1f}T"                # "$1.0T"
PRICE_MSFT_TXT = f"${MSFT_PRICE:.0f}"                  # "$508" (spoken "about five hundred and eight dollars")
PRICE_WMT_TXT = f"${WMT_PRICE:.0f}"                    # "$127"
CLOSE_MSFT_TXT = f"{MSFT_PRICE:.2f}"                   # "508.29" (ticker: the exact close)
CLOSE_WMT_TXT = f"{WMT_PRICE:.2f}"                     # "127.36"
SHARES_MSFT_TXT = f"{MSFT_SHARES / 1e9:.1f}B"          # "7.4B"
SHARES_WMT_TXT = f"{WMT_SHARES / 1e9:.1f}B"            # "7.9B"
CENTS_MSFT = round(msft_margin * 100)                  # 40 lit cents of 100
CENTS_WMT = round(wmt_margin * 100)                    # 3 lit cents of 100
MARGIN_MSFT_TXT = f"{CENTS_MSFT}¢"                     # "40¢"
MARGIN_WMT_TXT = f"{CENTS_WMT}¢"                       # "3¢"
PS_MSFT_TXT = f"${msft_ps:.0f}"                        # "$11"
PS_WMT_TXT = f"${round(wmt_ps, 1):.2f}"                # "$1.40" (1.417 rounded as the old spec's assert; "about one dollar forty")
SALES_X_TXT = "MORE THAN 2×"                           # sales_ratio 2.15
VALUE_X_TXT = "ALMOST 4×"                              # value_ratio 3.74
DATE_TXT = PRICE_DATE.upper()                          # "NOV 18, 2026"
FY_WMT_TXT = "YEAR TO JAN 31, 2026"                    # Walmart FY2026
FY_MSFT_TXT = "YEAR TO JUN 30, 2026"                   # Microsoft FY2026

assert SALES_WMT_TXT == "$713B" and SALES_MSFT_TXT == "$332B"
assert CAP_MSFT_TXT == "$3.8T" and CAP_WMT_TXT == "$1.0T"
assert PRICE_MSFT_TXT == "$508" and PRICE_WMT_TXT == "$127"
assert CLOSE_MSFT_TXT == "508.29" and CLOSE_WMT_TXT == "127.36"
assert SHARES_MSFT_TXT == "7.4B" and SHARES_WMT_TXT == "7.9B"
assert (CENTS_MSFT, CENTS_WMT) == (40, 3) and MARGIN_MSFT_TXT == "40¢" and MARGIN_WMT_TXT == "3¢"
assert PS_MSFT_TXT == "$11" and PS_WMT_TXT == "$1.40"
assert 2 < sales_ratio < 3 and 3.5 < value_ratio < 4         # MORE THAN 2x, ALMOST 4x
assert DATE_TXT == "NOV 18, 2026"

# drawn to scale: the market-cap blocks (width = shares, height = price: area = market cap), the cent grids
# (100 cents = $1 of sales) and the price-per-$1-of-sales stacks use these exact values, not the rounded strings
BLOCKS = {"Microsoft": (MSFT_SHARES, MSFT_PRICE), "Walmart": (WMT_SHARES, WMT_PRICE)}
STACKS = {"Microsoft": msft_ps, "Walmart": wmt_ps}

if __name__ == "__main__":
    print(f"MSFT cap ${msft_cap/1e12:.3f}T ({msft_ps:.2f}x sales, {msft_margin:.2%} margin); "
          f"WMT cap ${wmt_cap/1e12:.4f}T ({wmt_ps:.3f}x sales, {wmt_margin:.2%} margin); "
          f"sales {sales_ratio:.3f}x, value {value_ratio:.3f}x; cap_b {cap_b}")
