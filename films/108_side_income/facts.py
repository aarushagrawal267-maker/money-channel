"""108_side_income: every figure the film may say or show.

REMAKE of 043_side_income (owner order, 15 Dec 2026: no new research). The sourced facts (IRS Tax Topic 554), the
assumptions, grow() and the asserts are copied from pipeline/specs/043_side_income.py; nothing is added. It is an
ILLUSTRATION: every growth figure is computed here from a stated assumption, not a forecast: $500 left after tax,
invested at the END of every month for 10 years, a steady 7% yearly return (as a monthly rate equivalent to 7% a
year), no fees, no tax on the growth, no inflation adjustment. Importing this module (or running it) re-runs the old
checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to the computed values,
so a typo cannot reach the picture.

The comb in the film is drawn to scale from these numbers: ONE CELL = $500 (one month of the side gig). Each column
is one year: 12 ivory cells (your own $500s) topped by the growth earned in that year, growth[y] / 500 amber cells
(the last one partly filled)."""

# ---------------------------------------------------------------- sourced facts (old spec, verbatim)
# IRS Tax Topic No. 554, Self-employment tax (page last reviewed 09-Nov-2026, read 2026-11-25): "This rate consists of
# 12.4% for Social Security and 2.9% for Medicare taxes"; "You usually must pay self-employment tax if you had net
# earnings from self-employment of $400 or more." (Description only: why "after tax" matters for US side income.)
SE_SOCIAL_SECURITY, SE_MEDICARE = 12.4, 2.9
SE_THRESHOLD = 400

# ---------------------------------------------------------------- assumptions + computed example (old spec)
MONTHLY, YEARS = 500, 10           # $500 left after tax, every month, for 10 years
ANNUAL = 0.07                      # ASSUMED average return per year (not guaranteed); no fees, no tax on growth
months = YEARS * 12


def grow(annual):
    """Deposit at the end of each month, monthly compounding equivalent to `annual` per year.
    Returns year-end balances (index 0..YEARS) and growth earned in each year."""
    g = (1 + annual) ** (1 / 12) - 1
    bal, bals, growth = 0.0, [0.0], []
    for _ in range(YEARS):
        earned = 0.0
        for _ in range(12):
            i = bal * g
            earned += i
            bal += i + MONTHLY
        bals.append(bal)
        growth.append(earned)
    return bals, growth


bals, growth = grow(ANNUAL)
fv = bals[-1]
put_in = MONTHLY * months
gain = fv - put_in
contrib = [MONTHLY * 12 * y for y in range(YEARS + 1)]
fv_low, fv_high = grow(0.04)[0][-1], grow(0.10)[0][-1]    # sensitivity (old spec: description)

g = (1 + ANNUAL) ** (1 / 12) - 1
assert abs(fv - MONTHLY * ((1 + g) ** months - 1) / g) < 0.01     # loop matches the annuity formula
assert put_in == 60_000                                           # "sixty thousand dollars over ten years"
assert 85_000 < fv < 86_000, fv                                   # "about eighty-five thousand dollars"
assert 25_000 < gain < 26_000, gain                               # "about twenty-five thousand more"
assert growth[0] < 200, growth[0]                                 # "year one, under two hundred dollars"
assert growth[-1] > 5_000, growth[-1]                             # "year ten, over five thousand"
assert abs(SE_SOCIAL_SECURITY + SE_MEDICARE - 15.3) < 1e-9        # description: 15.3% self-employment tax

# ---------------------------------------------------------------- the comb (one cell = one month's $500)
CELL = MONTHLY                                   # $ per cell
DEP_CELLS = 12                                   # ivory cells per year (column): 12 x $500 = $6,000
GROW_CELLS = [gy / CELL for gy in growth]        # amber cells per year (growth earned in that year)
assert abs(sum(GROW_CELLS) * CELL - gain) < 1e-6
assert abs((DEP_CELLS * YEARS + sum(GROW_CELLS)) * CELL - fv) < 1e-6        # the whole comb = the balance
assert DEP_CELLS * YEARS == months == 120 and DEP_CELLS * CELL * YEARS == put_in
assert all(b > a for a, b in zip(GROW_CELLS, GROW_CELLS[1:]))               # every year grows more than the last
assert GROW_CELLS[0] < 0.5 and GROW_CELLS[-1] > 10                           # < half a cell in year 1, > 10 in year 10
assert all(abs(bals[y] - (contrib[y] + CELL * sum(GROW_CELLS[:y]))) < 1e-6 for y in range(YEARS + 1))

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert MONTHLY == 500                                              # lines 1, 2, 12 "five hundred a month"
assert YEARS == 10 and round(ANNUAL * 100) == 7                    # lines 3-5 "ten years", "seven percent a year"
assert round(fv, -2) == 85_500                                     # lines 1, 5 "about eighty-five thousand five hundred"
assert round(gain, -2) == 25_500                                   # line 10 "about twenty-five thousand five hundred"
assert round(fv, -2) - put_in == round(gain, -2)                   # 60,000 + 25,500 = 85,500 on screen as well
assert growth[0] < 200                                             # line 7 "under two hundred dollars"
assert growth[-1] > 5_000                                          # line 8 "over five thousand"

# ---------------------------------------------------------------- what the film puts on screen
MONTHLY_TXT = f"${MONTHLY}"                          # "$500"
PUT_IN_TXT = f"${put_in:,}"                          # "$60,000"
FV_TXT = f"${round(fv, -2):,.0f}"                    # "$85,500" (shown with "≈")
GAIN_TXT = f"+${round(gain, -2):,.0f}"               # "+$25,500"
Y1_TXT = f"+${round(growth[0]):,}"                   # "+$190"  (said: "under two hundred dollars")
Y10_TXT = f"+${round(growth[-1]):,}"                 # "+$5,380" (said: "over five thousand")
RATE_TXT = f"{ANNUAL:.0%}"                           # "7%"
YEARS_TXT = f"{YEARS} YEARS"                         # "10 YEARS"
CELL_TXT = f"1 CELL = ${CELL}"                       # "1 CELL = $500"
CELLS_MATH_TXT = f"{DEP_CELLS} × {YEARS} = {months} CELLS"                   # "12 × 10 = 120 CELLS"
YEAR_MATH_TXT = f"{DEP_CELLS} × ${CELL} = ${DEP_CELLS * CELL:,} A YEAR"      # "12 × $500 = $6,000 A YEAR"
LOW_TXT = f"AT 4%: ≈ ${round(fv_low, -2):,.0f}"      # "AT 4%: ≈ $73,300"
HIGH_TXT = f"AT 10%: ≈ ${round(fv_high, -2):,.0f}"   # "AT 10%: ≈ $99,900"
SE_TXT = (f"US: SELF-EMPLOYMENT TAX {SE_SOCIAL_SECURITY + SE_MEDICARE:.1f}% ON ${SE_THRESHOLD}+ OF NET EARNINGS"
          " · IRS TOPIC 554")
DISCLAIMER_TXT = f"ASSUMED {ANNUAL:.0%} A YEAR, NOT GUARANTEED · NOT FINANCIAL ADVICE"
LEFT_TXT = "$0 LEFT"                                 # spent all of it: nothing stays
assert (MONTHLY_TXT, PUT_IN_TXT, FV_TXT, GAIN_TXT) == ("$500", "$60,000", "$85,500", "+$25,500")
assert (Y1_TXT, Y10_TXT, RATE_TXT, YEARS_TXT) == ("+$190", "+$5,380", "7%", "10 YEARS")
assert int(Y1_TXT[2:]) < 200 and int(Y10_TXT[2:].replace(",", "")) > 5000            # the shown figures fit the spoken
assert CELL_TXT == "1 CELL = $500" and CELLS_MATH_TXT == "12 × 10 = 120 CELLS"
assert YEAR_MATH_TXT == "12 × $500 = $6,000 A YEAR"
assert (LOW_TXT, HIGH_TXT) == ("AT 4%: ≈ $73,300", "AT 10%: ≈ $99,900")
assert SE_TXT.startswith("US: SELF-EMPLOYMENT TAX 15.3% ON $400+")
assert DISCLAIMER_TXT == "ASSUMED 7% A YEAR, NOT GUARANTEED · NOT FINANCIAL ADVICE"
assert put_in - MONTHLY * months == 0                                                # "$0 LEFT" when all is spent

if __name__ == "__main__":
    print(f"put in ${put_in:,}  worth ${fv:,.2f}  growth ${gain:,.2f}  y1 ${growth[0]:,.2f}  y10 ${growth[-1]:,.2f}  "
          f"4%: ${fv_low:,.0f}  10%: ${fv_high:,.0f}")
    print("cells per year (growth):", [round(c, 3) for c in GROW_CELLS], "total", round(sum(GROW_CELLS), 3))
    print(MONTHLY_TXT, PUT_IN_TXT, FV_TXT, GAIN_TXT, Y1_TXT, Y10_TXT, RATE_TXT, CELL_TXT, LOW_TXT, HIGH_TXT)
    print(SE_TXT)
