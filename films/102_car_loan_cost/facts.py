"""102_car_loan_cost: every figure the film may say or show.

REMAKE of 031_car_loan_cost (owner order, 15 Dec 2026: no new research). The constants, the payment formula, the
source comments and the asserts are copied from pipeline/specs/031_car_loan_cost.py; nothing is added. The old spec
has no outside source: the 7% APR is an EXAMPLE rate (the same for both terms, so only the length changes), and
20/4/10 is "a common guideline, not a law". Importing this module (or running it) re-runs the old checks. The *_TXT
strings are what goes on screen; the checks at the bottom pin each of them to the old constants, so a typo cannot
reach the picture."""

# ---------------------------------------------------------------- the old spec, verbatim
PRICE = 35_000
APR = 0.07                 # example APR, same for both terms so only the length changes
r = APR / 12


def payment(principal, months):
    """Standard amortising loan payment."""
    return principal * r / (1 - (1 + r) ** -months)


p72, p48 = payment(PRICE, 72), payment(PRICE, 48)
tot72, tot48 = p72 * 72, p48 * 48
int72, int48 = tot72 - PRICE, tot48 - PRICE
extra = int72 - int48

# 20/4/10 rule of thumb: 20% down, loan of 4 years or less, car costs under 10% of gross income
DOWN, RULE_MONTHS, RULE_SHARE = 0.20, 48, 0.10
loan_rule = PRICE * (1 - DOWN)
p_rule = payment(loan_rule, RULE_MONTHS)
income_needed = p_rule * 12 / RULE_SHARE   # payment alone; insurance etc. would push this higher

assert 42_900 < tot72 < 43_000, tot72          # "almost forty-three thousand"
assert 596 < p72 < 597, p72                    # "about five hundred ninety-seven a month"
assert 838 < p48 < 839, p48                    # "about eight hundred thirty-eight"
assert 7_900 < int72 < 8_000, int72            # "almost eight thousand in interest"
assert 5_200 < int48 < 5_250, int48            # "about fifty-two hundred"
assert 2_700 < extra < 2_750, extra            # "over twenty-seven hundred dollars more"
assert loan_rule == 28_000
assert 670 < p_rule < 671, p_rule              # "about six hundred seventy a month"
assert 80_000 < income_needed < 81_000, income_needed   # "over eighty thousand dollars a year"


# ---------------------------------------------------------------- the new film's other checks (same constants)
def schedule(principal, months):
    """Month-by-month split of each payment into interest and principal (the same formula: interest = balance x r).
    Drawn as the columns of the interest display; only the totals are written on screen."""
    pay, bal, rows = payment(principal, months), principal, []
    for _ in range(months):
        i = bal * r
        rows.append((i, pay - i))
        bal -= pay - i
    assert abs(bal) < 1e-6, bal                                        # the loan is paid off exactly
    return pay, rows


_, SCHED72 = schedule(PRICE, 72)
_, SCHED48 = schedule(PRICE, 48)
assert abs(sum(i for i, _ in SCHED72) - int72) < 1e-6                  # the red parts add up to the interest
assert abs(sum(i for i, _ in SCHED48) - int48) < 1e-6
assert abs(SCHED72[0][0] - PRICE * r) < 1e-9 and SCHED72[0][0] == SCHED48[0][0]   # same first month's interest
EXTRA_MONTHS = 72 - 48
assert EXTRA_MONTHS == 24 and EXTRA_MONTHS / 12 == 2                   # "two extra years"
DOWN_AMT = PRICE * DOWN
assert DOWN_AMT == 7_000 and PRICE - DOWN_AMT == loan_rule             # $35,000 - $7,000 down = $28,000
assert RULE_MONTHS / 12 == 4                                            # "four years at most"
assert p72 < p_rule < p48                                               # the green needle lands between the two
# what the voice says, as numbers
assert round(p72) == 597 and round(p48) == 838 and round(p_rule) == 670
assert tot72 < 43_000 and round(tot72, -3) == 43_000                    # "almost forty-three thousand"
assert int72 < 8_000 and round(int72, -3) == 8_000                      # "almost eight thousand"
assert round(int48, -2) == 5_200                                        # "about fifty-two hundred"
assert int(extra // 100) * 100 == 2_700                                 # "over twenty-seven hundred"
assert int(income_needed // 1000) * 1000 == 80_000                      # "over eighty thousand"

# ---------------------------------------------------------------- what the film puts on screen
PRICE_TXT = f"${PRICE:,}"                                               # "$35,000"
APR_TXT = f"{APR * 100:.0f}% APR"                                       # "7% APR"
P72_TXT, P48_TXT, PRULE_TXT = f"${p72:,.0f}", f"${p48:,.0f}", f"${p_rule:,.0f}"   # "$597", "$838", "$670"
TOT72_TXT = f"${tot72:,.0f}"                                            # "$42,963"
INT72_TXT, INT48_TXT = f"${int72:,.0f}", f"${int48:,.0f}"               # "$7,963", "$5,230"
EXTRA_TXT = f"${int(extra // 100) * 100:,}"                             # "$2,700" (shown as OVER $2,700, as spoken;
#   the exact $2,733.81 is not written because $7,963 - $5,230 of the rounded figures would read $2,733)
DOWN_TXT, LOAN_RULE_TXT = f"${DOWN_AMT:,.0f}", f"${loan_rule:,.0f}"    # "$7,000", "$28,000"
INCOME_TXT = f"${int(income_needed // 1000) * 1000:,}"                  # "$80,000" (shown as OVER $80,000)
RULE_TXT = f"{DOWN * 100:.0f}/{RULE_MONTHS // 12}/{RULE_SHARE * 100:.0f}"   # "20/4/10"
assert (PRICE_TXT, APR_TXT, P72_TXT, P48_TXT, PRULE_TXT) == ("$35,000", "7% APR", "$597", "$838", "$670")
assert (TOT72_TXT, INT72_TXT, INT48_TXT, EXTRA_TXT) == ("$42,963", "$7,963", "$5,230", "$2,700")
assert (DOWN_TXT, LOAN_RULE_TXT, INCOME_TXT, RULE_TXT) == ("$7,000", "$28,000", "$80,000", "20/4/10")
assert int(INT72_TXT[1:].replace(",", "")) + PRICE == int(TOT72_TXT[1:].replace(",", ""))   # $7,963 + $35,000 = $42,963
assert int(INT72_TXT[1:].replace(",", "")) - int(INT48_TXT[1:].replace(",", "")) > 2_700     # OVER $2,700 holds on screen
EXAMPLE_TXT = "7% APR ON BOTH LOANS · AN EXAMPLE RATE · YOURS WILL DIFFER"
DIAL_MAX = 1_000                                                        # the payment dial's scale, $0-$1,000 a month

if __name__ == "__main__":
    print(f"72m ${p72:,.2f}/mo total ${tot72:,.2f} int ${int72:,.2f} | 48m ${p48:,.2f}/mo total ${tot48:,.2f} "
          f"int ${int48:,.2f} | extra ${extra:,.2f} | rule loan ${loan_rule:,.0f} pay ${p_rule:,.2f} "
          f"income ${income_needed:,.2f} | first month's interest ${SCHED72[0][0]:,.2f}, last "
          f"${SCHED72[-1][0]:,.2f} (72) / ${SCHED48[-1][0]:,.2f} (48)")
