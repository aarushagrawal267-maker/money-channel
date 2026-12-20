"""105_bonds: every figure the film may say or show.

REMAKE of 046_bonds_friend (owner order, 15 Dec 2026: no new research). The example, the price() / irr() functions,
their comments and the asserts are copied from pipeline/specs/046_bonds_friend.py; nothing is added. It is an
ILLUSTRATION: every number is computed here, none is market data, and no real bond is meant. Simplified as in the old
spec: the interest (the coupon) is paid once a year (many government bonds pay twice a year), 10 years are left when
rates move, no fees or taxes. Importing this module (or running it) re-runs the old checks. The *_TXT strings are what
goes on screen; the checks at the bottom pin each of them to the old constants, so a typo cannot reach the picture."""

# ---------------------------------------------------------------- illustration (assumptions, verbatim from the old spec)
FACE = 1_000          # amount lent, repaid at maturity
COUPON_RATE = 0.04    # 4% a year -> $40, paid once a year (simplified; many government bonds pay twice a year)
YEARS = 10
NEW_RATE = 0.05       # rates rise: new 10-year bonds now pay 5%
coupon = FACE * COUPON_RATE
new_coupon = FACE * NEW_RATE


def price(market_rate, years=YEARS):
    """Present value of the remaining coupons + repayment, discounted at the rate new bonds pay."""
    return sum(coupon / (1 + market_rate) ** t for t in range(1, years + 1)) + FACE / (1 + market_rate) ** years


def irr(p, lo=0.0, hi=0.5):
    """Yearly return a buyer earns paying p and holding to maturity (bisection)."""
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if price(mid) > p else (lo, mid)
    return (lo + hi) / 2


p_new = price(NEW_RATE)
drop = FACE - p_new
rates_axis = [2, 3, 4, 5, 6, 7]                         # % paid by new bonds
prices_axis = [round(price(x / 100)) for x in rates_axis]

# ---------------------------------------------------------------- the old spec's checks behind spoken / shown claims
assert coupon == 40 and new_coupon == 50                 # "forty dollars a year" / "new bonds pay fifty"
assert abs(price(COUPON_RATE) - FACE) < 1e-9             # at 4%, the bond is worth exactly its $1,000
assert 922 < p_new < 923.5, p_new                        # "about nine hundred twenty-three"
assert 77 < drop < 78, drop                              # "lost seventy-seven dollars"
assert abs(irr(p_new) - NEW_RATE) < 1e-6                 # "where buyers earn five percent"
assert coupon * YEARS == 400                             # (shown) $400 of interest over ten years
assert all(a > b for a, b in zip(prices_axis, prices_axis[1:]))   # "rates up, prices down; rates down, prices up"

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert FACE == 1000 and YEARS == 10                      # lines 3, 5, 12: "a thousand dollars for ten years",
                                                          # "in year ten, he pays back the thousand"
assert round(COUPON_RATE * 100) == 4 and round(NEW_RATE * 100) == 5      # "four percent", "five percent"
assert round(drop) == 77 and round(p_new) == 923         # line 1 "seventy-seven dollars", line 8 "nine hundred twenty-three"
assert abs(irr(FACE) - COUPON_RATE) < 1e-6               # "still just four percent" (bought at $1,000, held to the end)
assert price(NEW_RATE) < FACE < price(0.03)              # line 10 "rates up, prices down" / line 11 "down, up"

# ---------------------------------------------------------------- the price curve shown (old spec's line chart)
CURVE = dict(zip(rates_axis, prices_axis))
assert CURVE == {2: 1180, 3: 1085, 4: 1000, 5: 923, 6: 853, 7: 789}, CURVE
for r_, p_ in CURVE.items():
    assert abs(price(r_ / 100) - p_) < 0.5               # every label is the rounded price at that rate

# ---------------------------------------------------------------- what the film puts on screen
FACE_TXT = f"${FACE:,}"                                  # "$1,000"
COUPON_TXT = f"${coupon:.0f}"                            # "$40"
NEW_COUPON_TXT = f"${new_coupon:.0f}"                    # "$50"
RATE_TXT = f"{COUPON_RATE:.0%}"                          # "4%"
NEW_RATE_TXT = f"{NEW_RATE:.0%}"                         # "5%"
YEARS_TXT = f"{YEARS} YEARS"                             # "10 YEARS"
YEAR_END_TXT = f"YEAR {YEARS}"                           # "YEAR 10"
PRICE_TXT = f"${p_new:,.0f}"                             # "$923" (shown with "ABOUT" or "≈")
DROP_TXT = f"−${drop:,.0f}"                              # "−$77" (true minus sign)
DROP_Q_TXT = f"${drop:,.0f}"                             # "$77" (in the hook question)
TOTAL_COUPONS_TXT = f"${coupon * YEARS:,.0f}"            # "$400"
COUPON_MATH_TXT = f"{FACE_TXT} × {RATE_TXT} = {COUPON_TXT} A YEAR"     # "$1,000 × 4% = $40 A YEAR"
CURVE_TXT = [(f"{r_}%", f"${p_:,}") for r_, p_ in CURVE.items()]     # ("2%", "$1,180") ... ("7%", "$789")
NOTE_TXT = "EXAMPLE · ONCE-A-YEAR COUPONS · NO FEES OR TAXES"
assert (FACE_TXT, COUPON_TXT, NEW_COUPON_TXT, RATE_TXT, NEW_RATE_TXT) == ("$1,000", "$40", "$50", "4%", "5%")
assert (YEARS_TXT, YEAR_END_TXT, PRICE_TXT, DROP_TXT, DROP_Q_TXT) == ("10 YEARS", "YEAR 10", "$923", "−$77", "$77")
assert TOTAL_COUPONS_TXT == "$400" and COUPON_MATH_TXT == "$1,000 × 4% = $40 A YEAR"
assert CURVE_TXT == [("2%", "$1,180"), ("3%", "$1,085"), ("4%", "$1,000"), ("5%", "$923"), ("6%", "$853"), ("7%", "$789")]
assert int(PRICE_TXT[1:]) + int(DROP_Q_TXT[1:]) == FACE  # $923 + $77 = $1,000 on screen as well
assert int(COUPON_TXT[1:]) * YEARS == int(TOTAL_COUPONS_TXT[1:])

if __name__ == "__main__":
    print(f"{FACE_TXT} at {RATE_TXT} for {YEARS_TXT}: {COUPON_TXT} a year ({TOTAL_COUPONS_TXT} in all). New bonds pay "
          f"{NEW_RATE_TXT} ({NEW_COUPON_TXT}): price ${p_new:,.2f} -> {PRICE_TXT}, drop ${drop:,.2f} -> {DROP_TXT}; "
          f"buyer earns {irr(p_new):.4%}; curve {CURVE}")
