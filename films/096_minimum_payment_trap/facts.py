"""096_minimum_payment_trap: every figure the film may say or show.

REMAKE of 014_minimum_payment_trap_us (owner order, 15 Dec 2026: no new research). The example, the simulation, its
comments and its asserts are copied from pipeline/specs/014_minimum_payment_trap_us.py; nothing is added. Importing
this module (or running it) re-runs the simulation and the asserts. The *_TXT strings are what goes on screen; the
checks at the bottom pin each of them to the simulation, so a typo cannot reach the picture."""

# ---------------------------------------------------------------- the example (verbatim from the old spec)
# Video 014 (global/US): the credit card minimum-payment trap. All numbers simulated here.
# Assumptions (old spec description): 22% APR (close to the 2026 US average for cards charging interest), minimum
# payment = 1% of balance + interest with a $35 floor, no new purchases. Minimum-payment formulas vary by card
# issuer; check your statement. Not financial advice.
BAL0, APR, FLOOR, PCT = 5000, 0.22, 35, 0.01
r = APR / 12
FIXED = 300                                          # the comparison: a fixed $300 a month


def simulate(fixed=None):
    """Monthly: interest accrues, then pay (minimum or fixed). Minimum = 1% of balance + interest, $35 floor.
    (The old spec's loop, unchanged; it also records the month-end balance, the interest paid so far and each
    month's minimum due, which the film draws: the chart's lines and the shrinking-minimum bars.)"""
    bal, months, interest, yearly, first_min = BAL0, 0, 0.0, [BAL0], None
    monthly_bal, monthly_int, monthly_min = [BAL0], [0.0], []
    while bal > 0.5 and months < 1200:
        i = bal * r
        interest += i; bal += i
        due = max(FLOOR, (bal - i) * PCT + i)
        first_min = first_min or due
        monthly_min.append(due)
        bal -= min(bal, fixed if fixed else due)
        months += 1
        monthly_bal.append(bal); monthly_int.append(interest)
        if months % 12 == 0:
            yearly.append(bal)
    yearly.append(0)
    return months, interest, yearly, first_min, monthly_bal, monthly_int, monthly_min


m_min, int_min, bal_min, first_min, MB_MIN, MI_MIN, MD_MIN = simulate()
m_fix, int_fix, bal_fix, _, MB_FIX, MI_FIX, _ = simulate(fixed=FIXED)

# ---------------------------------------------------------------- the old spec's asserts (spoken claims)
assert 140 <= first_min <= 143, first_min        # "about a hundred and forty"
assert 16 <= m_min / 12 < 16.5, m_min           # "sixteen years"
assert 7500 < int_min < 8000, int_min           # "over seven and a half thousand"
assert 1.45 < int_min / BAL0 < 1.55             # "one and a half times what you spent"
assert m_fix < 24, m_fix                        # "under two years"
assert 950 < int_fix < 1100, int_fix            # "about one thousand dollars"

# ---------------------------------------------------------------- the new script's other spoken claims (same simulation)
assert bal_min[5] > BAL0 / 2, bal_min[5]        # "you'd still owe more than half after five years" (yearly balances)
assert MD_MIN[0] == first_min                   # the minimum due on the first statement
assert all(b >= a for a, b in zip(MD_MIN[1:], MD_MIN[:-1]))   # "as the balance falls, the minimum falls too"
assert all(b <= a for a, b in zip(MB_MIN[:-1], MB_MIN[1:]))
assert min(MD_MIN) == FLOOR                     # ... down to the $35 floor (shown in small print)

# ---------------------------------------------------------------- what the film puts on screen
BAL_TXT = f"${BAL0:,}"                                   # "$5,000"
BAL_STMT_TXT = f"${BAL0:,.2f}"                           # statement: "$5,000.00"
APR_TXT = f"{APR * 100:.0f}% APR"                        # "22% APR"
APR_STMT_TXT = f"{APR * 100:.2f}%"                       # statement: "22.00%"
MIN_TXT = f"${first_min:,.2f}"                           # statement: "$141.67"
PCT_TXT = f"{PCT * 100:.0f}%"                            # "1%"
FLOOR_TXT = f"${FLOOR}"                                  # "$35"
YEARS_TXT = f"{int(m_min // 12)} YEARS"                  # "16 YEARS" (16 years 5 months)
MONTHS_MIN_TXT = f"{m_min} MONTHLY PAYMENTS"             # "197 MONTHLY PAYMENTS"
Y5_TXT = f"${bal_min[5]:,.0f}"                           # "$2,736" still owed after 5 years
INT_MIN_TXT = f"${int_min:,.0f}"                         # "$7,673"
RATIO_TXT = f"{int_min / BAL0:.1f}×"                     # "1.5×"
FIXED_TXT = f"${FIXED} EVERY MONTH"                      # "$300 EVERY MONTH"
MONTHS_FIX_TXT = f"{m_fix} MONTHS"                       # "21 MONTHS"
INT_FIX_TXT = f"${int_fix:,.0f}"                         # "$1,022"

assert BAL_TXT == "$5,000" and BAL_STMT_TXT == "$5,000.00"
assert APR_TXT == "22% APR" and APR_STMT_TXT == "22.00%"
assert MIN_TXT == "$141.67"
assert PCT_TXT == "1%" and FLOOR_TXT == "$35"
assert m_min == 197 and YEARS_TXT == "16 YEARS" and m_min - 16 * 12 == 5
assert MONTHS_MIN_TXT == "197 MONTHLY PAYMENTS"
assert Y5_TXT == "$2,736"
assert INT_MIN_TXT == "$7,673"
assert RATIO_TXT == "1.5×"
assert FIXED_TXT == "$300 EVERY MONTH"
assert m_fix == 21 and MONTHS_FIX_TXT == "21 MONTHS"
assert INT_FIX_TXT == "$1,022"
# the chart: y axis runs to $8,000 so the interest line (to $7,673) fits; it is drawn to scale from MB_* / MI_*
Y_MAX = 8000
assert int_min < Y_MAX and BAL0 < Y_MAX
X_YEARS = 17                                             # x axis: 0..17 years (the payoff month is 16.42 years)
assert m_min / 12 < X_YEARS

if __name__ == "__main__":
    print(f"first min ${first_min:.2f}; min-only {m_min} mo ({m_min / 12:.2f} yr), interest ${int_min:,.2f} "
          f"({int_min / BAL0:.3f}x); after 5 yr ${bal_min[5]:,.2f} owed; ${FIXED}/mo {m_fix} mo, interest ${int_fix:,.2f}")
    print("yearly balances (minimum only):", [round(v) for v in bal_min])
