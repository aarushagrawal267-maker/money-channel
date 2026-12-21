"""117_mortgage_prepay: every figure the film may say or show.

REMAKE of 048_mortgage_prepay (owner order, 15 Dec 2026: no new research). The sourced rate (Freddie Mac PMMS, 30-year
fixed 7.28% as of Nov 19, 2026), its source comment, the example loan, the amortisation code and the asserts are
copied from pipeline/specs/048_mortgage_prepay.py; nothing is added. Importing this module (or running it) re-runs the
old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to the computed
values, so a typo cannot reach the picture.

The tape measure on the wall is the loan's term: one foot per year, one inch per monthly payment (12 inches = 12
payments a year), so 30 ft = 360 payments and the 13-payments-a-year payoff (285 months) is 23 ft 9 in. The strips
of tape are the dollars, to scale (one length per dollar for every strip)."""

# ---------------------------------------------------------------- sourced facts (old spec 048, verbatim)
# Freddie Mac Primary Mortgage Market Survey (freddiemac.com/pmms, read 2026-11-25): "The 30-year fixed-rate
# mortgage averaged 7.28% as of November 19, 2026, up from last week when it averaged 7.11%. A year ago at this
# time, the 30-year FRM averaged 6.26%."
RATE = 0.0728
RATE_DATE = "Nov 19, 2026"

# ---------------------------------------------------------------- example loan (assumptions; old spec, verbatim)
LOAN, YEARS = 400_000, 30
r, N = RATE / 12, YEARS * 12


def payment(principal):
    """Standard fixed-rate monthly payment (principal + interest only; no taxes or insurance)."""
    return principal * r / (1 - (1 + r) ** -N)


pay = payment(LOAN)
interest_normal = pay * N - LOAN


def amortise(extra_every_12=False):
    """Month-by-month schedule. With the extra, one more full monthly payment goes to principal each 12th month.
    Returns (months to pay off, total interest, total extra paid, year-end balances)."""
    bal, m, interest, extra_paid, yearly = float(LOAN), 0, 0.0, 0.0, [float(LOAN)]
    while bal > 0.005:
        m += 1
        i = bal * r
        interest += i
        bal -= min(pay - i, bal)
        if extra_every_12 and m % 12 == 0 and bal > 0:
            x = min(pay, bal)
            bal -= x
            extra_paid += x
        if m % 12 == 0:
            yearly.append(max(bal, 0.0))
    if m % 12:
        yearly.append(0.0)
    return m, interest, extra_paid, yearly


m0, int0, _, bal_normal = amortise(False)
m1, int1, extra_paid, bal_extra = amortise(True)
saved = int0 - int1
months_early = m0 - m1

# ---------------------------------------------------------------- checks behind spoken / shown claims (old spec, verbatim)
assert m0 == N and abs(int0 - interest_normal) < 0.01              # schedule matches the formula
assert round(RATE * 100, 1) == 7.3                                  # "about seven point three percent"
assert 2_735 < pay < 2_740, pay                                     # "about twenty-seven hundred forty a month"
assert 585_000 < interest_normal < 586_000, interest_normal         # "about five hundred eighty-five thousand"
assert interest_normal > LOAN                                       # "more than you borrowed"
assert m1 == 23 * 12 + 9, m1                                        # "twenty-three years and nine months"
assert 72 <= months_early < 78, months_early                        # "about six years early"
assert 142_500 < saved < 143_500, saved                             # "about one hundred forty-three thousand"
assert 62_000 < extra_paid < 63_500, extra_paid                     # "about sixty-three thousand extra" (description)
assert 441_500 < int1 < 442_500, int1                               # "about four hundred forty-two thousand"

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert LOAN == 400_000 and YEARS == 30                              # line 2 "four hundred thousand dollars", "thirty years"
assert round(RATE * 10000) == 728                                   # line 3 "seven point two eight percent"
assert round(pay) == 2_737                                          # line 4 "twenty-seven hundred thirty-seven dollars"
assert round(interest_normal, -3) == 585_000                        # line 5 "about five hundred eighty-five thousand"
assert interest_normal > LOAN                                       # line 5 "more than you borrowed"
assert N // YEARS == 12                                             # line 6 "thirteen times a year, not twelve"
assert (m1 // 12, m1 % 12) == (23, 9)                               # line 8 "twenty-three years and nine months"
assert round(months_early / 12) == 6                                # line 8 "about six years early" (6.25 years)
assert round(int1, -3) == 442_000                                   # line 9 "about four hundred forty-two thousand"
assert round(saved, -3) == 143_000                                  # line 1 / 9 "about one hundred forty-three thousand"
assert round(extra_paid, -3) == 63_000                              # on screen: "for ≈$63,000 of extra payments"


def usd(v):
    return f"${v:,.0f}"


def approx_k(v):
    """≈ and the value rounded to the thousand: 585265.69 -> '≈$585,000'."""
    return "≈" + usd(round(v, -3))


# ---------------------------------------------------------------- what the film puts on screen
LOAN_TXT = usd(LOAN)                                 # "$400,000"
YEARS_TXT = f"{YEARS} YEARS"                         # "30 YEARS"
PAYMENTS_TXT = f"{N} PAYMENTS"                       # "360 PAYMENTS"
RATE_TXT = f"{RATE * 100:.2f}%"                      # "7.28%"
RATE_SRC_TXT = f"FREDDIE MAC · AS OF {RATE_DATE.upper()}"   # "FREDDIE MAC · AS OF NOV 19, 2026"
PAY_TXT = usd(pay)                                   # "$2,737"
INT0_TXT = approx_k(interest_normal)                 # "≈$585,000"
INT1_TXT = approx_k(int1)                            # "≈$442,000"
SAVED_TXT = approx_k(saved)                          # "≈$143,000"
SAVED_K_TXT = f"≈${saved / 1e3:,.0f}K"               # "≈$143K" (thumbnail / hook short form)
EXTRA_TXT = approx_k(extra_paid)                     # "≈$63,000"
PAYOFF_TXT = f"{m1 // 12} YRS {m1 % 12} MO"          # "23 YRS 9 MO"
PAYOFF_FT_TXT = f"{m1 // 12}' {m1 % 12}\""           # "23' 9\"" (the tape reading: 1 ft = 1 year, 1 in = 1 month)
FULL_FT_TXT = f"{N // 12}'"                          # "30'"
EARLY_TXT = f"≈{round(months_early / 12)} YEARS EARLY"   # "≈6 YEARS EARLY"
EARLY_MO_TXT = f"{months_early} MONTHS SOONER"       # "75 MONTHS SOONER" (month 285 instead of month 360)
PER_YEAR_12, PER_YEAR_13 = 12, 13
FORMULA_TXT = f"INTEREST THIS MONTH = BALANCE × {RATE_TXT} ÷ 12"
DISCLAIMER_TXT = f"EXAMPLE LOAN · RATE AS OF {RATE_DATE.upper()} · NOT FINANCIAL ADVICE"

# strips of tape: one length per dollar (fractions of the interest strip, the longest)
FR_LOAN = LOAN / interest_normal                     # 0.683
FR_INT1 = int1 / interest_normal                     # 0.755: the tear point
FR_SAVED = saved / interest_normal                   # 0.245: the torn-off piece
# the tape measure: feet (years) and inches (months)
FT_FULL = N / 12                                     # 30.0
FT_PAYOFF = m1 / 12                                  # 23.75

assert (LOAN_TXT, YEARS_TXT, PAYMENTS_TXT, RATE_TXT, PAY_TXT) == ("$400,000", "30 YEARS", "360 PAYMENTS", "7.28%", "$2,737")
assert RATE_SRC_TXT == "FREDDIE MAC · AS OF NOV 19, 2026"
assert (INT0_TXT, INT1_TXT, SAVED_TXT, SAVED_K_TXT, EXTRA_TXT) == ("≈$585,000", "≈$442,000", "≈$143,000", "≈$143K", "≈$63,000")
assert (PAYOFF_TXT, PAYOFF_FT_TXT, FULL_FT_TXT, EARLY_TXT, EARLY_MO_TXT) == (
    "23 YRS 9 MO", "23' 9\"", "30'", "≈6 YEARS EARLY", "75 MONTHS SOONER")
assert FORMULA_TXT == "INTEREST THIS MONTH = BALANCE × 7.28% ÷ 12"
assert abs(FR_INT1 + FR_SAVED - 1) < 1e-12 and round(FR_LOAN, 3) == 0.683 and round(FR_SAVED, 3) == 0.245
assert FT_FULL == 30 and FT_PAYOFF == 23.75
# the description's figures (old spec description, same rounding)
assert f"${pay:,.0f}" == "$2,737" and f"${interest_normal/1e3:,.0f}K" == "$585K" and f"${saved/1e3:,.0f}K" == "$143K"
assert f"${extra_paid/1e3:,.0f}K" == "$63K"


if __name__ == "__main__":
    print(f"pay ${pay:,.2f}; interest ${int0:,.2f} -> ${int1:,.2f}; saved ${saved:,.2f}; payoff {m1} months "
          f"({months_early} early); extra paid ${extra_paid:,.2f}; saved per extra dollar {saved / extra_paid:.2f}")
    print(LOAN_TXT, RATE_TXT, PAY_TXT, INT0_TXT, INT1_TXT, SAVED_TXT, EXTRA_TXT, PAYOFF_TXT, PAYOFF_FT_TXT, EARLY_TXT)
    print(f"strips: loan {FR_LOAN:.4f}, kept {FR_INT1:.4f}, torn off {FR_SAVED:.4f} of the interest strip")
