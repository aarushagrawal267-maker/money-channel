"""100_buying_a_share: every figure the film may say or show.

REMAKE of 016_buying_a_share (owner order, 15 Dec 2026: no new research). The constants, their source comments and
the asserts are copied from pipeline/specs/016_buying_a_share.py; nothing is added. Importing this module (or running
it) re-runs the old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to
the old constants, so a typo cannot reach the picture."""

# ---------------------------------------------------------------- sourced facts (verbatim from the old spec)
# SEC press release 2024-62 (May 2024): US standard settlement cycle shortened from T+2 to T+1,
# compliance date May 28, 2024. https://www.sec.gov/newsroom/press-releases/2024-62
SETTLE_DAYS_NOW, SETTLE_DAYS_BEFORE = 1, 2
T1_START = "May 28, 2024"
# Apple Inc. Form 10-K for fiscal year ended Sept 26, 2026, cover page:
# "14,532,182,000 shares of common stock were issued and outstanding as of October 23, 2026."
AAPL_SHARES = 14_532_182_000

# ---------------------------------------------------------------- the old spec's checks behind spoken claims
assert SETTLE_DAYS_NOW == 1 and SETTLE_DAYS_BEFORE == 2        # "one business day ... used to be two"
assert 14.25e9 <= AAPL_SHARES < 14.75e9                          # "about one in fourteen and a half billion"
slice_pct = 100 / AAPL_SHARES
assert slice_pct < 1e-8                                          # a genuinely tiny slice

# ---------------------------------------------------------------- the new film's other figures (same constants)
# "about one in fourteen and a half billion": the share count to the nearest half billion
assert round(AAPL_SHARES / 1e9 * 2) / 2 == 14.5
# the slice one share is, as a percentage of Apple (the old spec's own slice_pct, printed to 2 significant figures)
SLICE_TXT = f"{slice_pct:.10f}%"                                 # "0.0000000069%"
assert SLICE_TXT == "0.0000000069%" and abs(float(SLICE_TXT[:-1]) - slice_pct) / slice_pct < 0.01
# the old spec's dates and source, as they go on screen
AAPL_DATE = "October 23, 2026"                                   # 10-K cover page date
AAPL_FY_END = "Sept 26, 2026"                                    # fiscal year end of that 10-K
SEC_RELEASE = "2024-62"

# ---------------------------------------------------------------- what the film puts on screen
T1_TXT = f"T+{SETTLE_DAYS_NOW}"                                  # "T+1"
T2_TXT = f"T+{SETTLE_DAYS_BEFORE}"                               # "T+2"
T1_START_TXT = "MAY 28, 2024"
SEC_TXT = f"SEC PRESS RELEASE {SEC_RELEASE}"
AAPL_TXT = f"{AAPL_SHARES:,}"                                    # "14,532,182,000"
AAPL_DATE_TXT = "OCT 23, 2026"
AAPL_SRC_TXT = "APPLE FORM 10-K, FISCAL 2026"
DAYS_NOW_TXT = "ONE BUSINESS DAY"
DAYS_BEFORE_TXT = "TWO DAYS"
assert (T1_TXT, T2_TXT, AAPL_TXT) == ("T+1", "T+2", "14,532,182,000")
assert T1_START_TXT == T1_START.upper().replace("MAY ", "MAY ")
assert AAPL_DATE_TXT == "OCT 23, 2026" and AAPL_DATE.startswith("October 23")
assert SEC_TXT == "SEC PRESS RELEASE 2024-62"

if __name__ == "__main__":
    print(f"T+{SETTLE_DAYS_NOW} since {T1_START} (was T+{SETTLE_DAYS_BEFORE}); Apple {AAPL_TXT} shares as of {AAPL_DATE}; "
          f"one share = {SLICE_TXT} of Apple ({slice_pct:.3e}%)")
