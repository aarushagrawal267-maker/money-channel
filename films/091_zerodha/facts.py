"""091_zerodha: every figure the film may say or show.

REMAKE of 030_zerodha (owner order, 15 Dec 2026: no new research). Constants, source comments and asserts are
copied from pipeline/specs/030_zerodha.py; nothing is added. Importing this module (or running it) re-runs the
asserts. The *_LABEL strings are the date labels that go on screen next to their figure."""

# ---------------------------------------------------------------- sourced facts (verbatim from the old spec)
# Zerodha FY2025-26 (year to Mar 31, 2026), from Zerodha's blog post "16 years of Zerodha: Fresh enthusiasm"
# (Nithin Kamath, zerodha.com/z-connect, Aug 26, 2026; figures are in charts there), as reported by Inc42
# (Aug 26, 2026, net profit corrected Aug 28, 2026) and Lapaas Voice (Aug 26, 2026):
# net profit ₹4,283 crore (FY25 ₹4,231 crore); brokerage income ₹2,738 crore; interest income ₹2,269 crore.
# IANS (Aug 27, 2026) quoting the same post: profit "approximately Rs 4,300 crore".
CRORE = 1e7
PROFIT_FY26 = 4283 * CRORE
BROKERAGE_FY26 = 2738 * CRORE
INTEREST_FY26 = 2269 * CRORE
# Same Zerodha blog post (text): "MTF [margin trading facility] currently makes up ~10% of our revenue."
MTF_SHARE = 0.10
# Zerodha charges page (zerodha.com/charges, checked 2026-11-22): equity delivery ₹0 brokerage; equity intraday
# and futures "0.03% or Rs. 20/executed order whichever is lower"; options "Flat Rs. 20 per executed order".
DELIVERY_FEE, MAX_ORDER_FEE = 0, 20
# Same charges page: delivery investors still pay a DP charge of "Rs. 15.34 per scrip ... irrespective of quantity"
# on every sell, and an account maintenance charge (AMC) of Rs. 300 + GST a year on non-BSDA demat accounts.
# STT (0.1% each side on delivery) and stamp duty also apply. So brokerage is zero, but investing isn't free.
DP_CHARGE_PER_SELL, AMC_PER_YEAR = 15.34, 300
# SEBI, "Profitability of Individual Traders in the Equity Derivatives Segment (FY25-FY26)", Aug 2026:
# "The share of loss-making individuals declined 3.2 percentage points, to 87.7% in FY26".
FO_LOSERS_FY26 = 0.877

# ---------------------------------------------------------------- date labels (on screen and in the description)
FY_LABEL = "YEAR TO MARCH 2026"                       # FY2025-26
ZERODHA_SRC = "ZERODHA, AUG 26, 2026 · AS REPORTED BY INC42"
CHARGES_SRC = "ZERODHA CHARGES PAGE, CHECKED NOV 22, 2026"
SEBI_SRC = "SEBI STUDY, AUG 2026 · FY2025-26"

# ---------------------------------------------------------------- checks behind spoken / shown claims (old spec)
bn = lambda v: v / 1e9                                       # rupees -> billions of rupees  # noqa: E731
cr = lambda v: v / CRORE                                     # rupees -> crore             # noqa: E731
assert round(bn(PROFIT_FY26)) == 43                          # "about forty-three billion rupees"
assert round(bn(BROKERAGE_FY26)) == 27                       # "about twenty-seven billion"
assert round(bn(INTEREST_FY26)) == 23                        # "about twenty-three billion"
assert INTEREST_FY26 / BROKERAGE_FY26 > 0.8                  # "almost as big"
assert abs(MTF_SHARE - 1 / 10) < 1e-9                        # "about a tenth of its revenue"
assert 0.85 < FO_LOSERS_FY26 < 0.9                           # "nearly nine in ten"
assert DELIVERY_FEE == 0 and MAX_ORDER_FEE == 20             # "zero brokerage" / "up to twenty rupees an order"
assert DP_CHARGE_PER_SELL > 0 and AMC_PER_YEAR > 0           # "small charges" (receipt card gives the amounts)

# ---------------------------------------------------------------- checks behind the film's own screen text
assert f"₹{cr(PROFIT_FY26):,.0f} CR" == "₹4,283 CR"
assert f"₹{cr(BROKERAGE_FY26):,.0f} CR" == "₹2,738 CR"
assert f"₹{cr(INTEREST_FY26):,.0f} CR" == "₹2,269 CR"
assert f"{FO_LOSERS_FY26:.1%}" == "87.7%"
LOSER_DOTS = round(FO_LOSERS_FY26 * 1000)                    # dot field: 1,000 dots, one per 0.1% of traders
assert LOSER_DOTS == 877
assert f"₹{DP_CHARGE_PER_SELL:.2f}" == "₹15.34"
assert 1 / 1.25 < INTEREST_FY26 / BROKERAGE_FY26 < 1         # river widths drawn to scale: interest just under brokerage

if __name__ == "__main__":
    print(f"profit ₹{bn(PROFIT_FY26):.2f}B (₹{cr(PROFIT_FY26):,.0f} cr), brokerage ₹{bn(BROKERAGE_FY26):.2f}B, "
          f"interest ₹{bn(INTEREST_FY26):.2f}B (ratio {INTEREST_FY26 / BROKERAGE_FY26:.3f}), MTF {MTF_SHARE:.0%} of revenue, "
          f"F&O losers {FO_LOSERS_FY26:.1%} ({LOSER_DOTS} of 1,000 dots)")
