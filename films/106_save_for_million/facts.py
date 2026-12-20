"""106_save_for_million: every figure the film may say or show.

REMAKE of 041_save_for_million (owner order, 15 Dec 2026: no new research). The assumptions, monthly_needed() /
balance(), their comments and the asserts are copied from pipeline/specs/041_save_for_million.py; nothing is added.
It is an ILLUSTRATION: every number is computed here from stated assumptions (no sourced data, no promise):
deposits at the END of each month from age 25, a steady 7% yearly return compounded monthly, no fees or taxes, and
3% yearly inflation for the "what will a million buy" caveat. Importing this module (or running it) re-runs the old
checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to the old constants, so
a typo cannot reach the picture."""

# ---------------------------------------------------------------- assumptions (illustration, not a forecast)
GOAL = 1_000_000
START_AGE = 25
TARGET_AGES = (50, 60, 65)
ANNUAL = 0.07              # assumed average yearly return, compounded monthly (same convention as 018_start_early_us)
INFL = 0.03                # assumed yearly inflation, for the "what will a million buy" caveat
r = ANNUAL / 12


def monthly_needed(years):
    """Deposit at the end of each month so the balance reaches GOAL after `years` (future value of an annuity)."""
    n = years * 12
    return GOAL * r / ((1 + r) ** n - 1)


need = {a: monthly_needed(a - START_AGE) for a in TARGET_AGES}
put_in = {a: need[a] * (a - START_AGE) * 12 for a in TARGET_AGES}
growth65 = GOAL - put_in[65]
ratio_50_65 = need[50] / need[65]
real_value_65 = GOAL / (1 + INFL) ** (65 - START_AGE)       # a million at 65, in today's dollars

# balance path for the age-65 plan (the old spec's line chart; here: the jar filling, to scale)
ages = list(range(START_AGE, 66))


def balance(months, pmt):
    return pmt * ((1 + r) ** months - 1) / r


bal65 = [balance((a - START_AGE) * 12, need[65]) for a in ages]
dep65 = [need[65] * (a - START_AGE) * 12 for a in ages]

# ---------------------------------------------------------------- the old spec's checks behind spoken / shown claims
assert 380 < need[65] < 382, need[65]                     # "about three hundred eighty dollars a month"
assert 555 < need[60] < 556, need[60]                     # "about five hundred fifty-five a month"
assert 1234 < need[50] < 1235, need[50]                   # "over twelve hundred thirty a month"
assert 3 < ratio_50_65 < 3.3, ratio_50_65                  # "more than triple"
assert 65 - 50 == 15                                       # "fifteen years earlier"
assert 182_500 < put_in[65] < 183_500, put_in[65]          # "just one hundred eighty-three thousand"
assert 816_500 < growth65 < 817_500, growth65              # "the other eight hundred seventeen thousand"
assert 306_000 < real_value_65 < 307_000, real_value_65    # "about three hundred seven thousand today"
assert 65 - START_AGE == 40                                # "in forty years"
assert abs(bal65[-1] - GOAL) < 1e-6

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert round(need[65]) == 381                              # line 2 "about three hundred and eighty-one dollars a month"
assert round(need[60]) == 555                              # line 4 "about five hundred and fifty-five a month"
assert round(need[50]) == 1234                             # line 5 "about twelve hundred and thirty-four a month"
assert START_AGE == 25 and round(ANNUAL * 100) == 7        # line 3 "starting at twenty-five ... seven percent a year"
assert ratio_50_65 > 3                                     # line 6 "more than triple, every month"
assert TARGET_AGES[2] - TARGET_AGES[0] == 15               # line 6 "fifteen years sooner" (by 50 instead of 65)
assert round(put_in[65] / 1000) == 183                     # line 7 "one hundred and eighty-three thousand"
assert round(growth65 / 1000) == 817                       # line 8 "the other eight hundred and seventeen thousand"
assert round(put_in[65] / 1000) + round(growth65 / 1000) == GOAL // 1000      # 183 + 817 = 1,000 on screen as well
assert round(INFL * 100) == 3                              # line 9 "say three percent a year"
assert 65 - START_AGE == 40 and round(real_value_65 / 1000) == 307            # line 10 "in forty years ... three
                                                           # hundred and seven thousand buys today"
assert put_in[65] < growth65                               # "most of the million is growth, not deposits"
assert all(a > b for a, b in zip((need[50], need[60]), (need[60], need[65])))  # the fewer the years, the more a month
# the age-65 path the jar replays: your deposits rise in a straight line, the balance curves up (growth comes late)
assert all(b >= d for b, d in zip(bal65, dep65))
assert bal65[ages.index(45)] - dep65[ages.index(45)] < growth65 / 3          # by 45, less than a third of the growth
assert abs(dep65[-1] - put_in[65]) < 1e-6

# ---------------------------------------------------------------- what the film puts on screen
GOAL_TXT = f"${GOAL:,}"                                    # "$1,000,000"
M65_TXT = f"${need[65]:,.0f}"                              # "$381"
M60_TXT = f"${need[60]:,.0f}"                              # "$555"
M50_TXT = f"${need[50]:,.0f}"                              # "$1,234"
START_TXT = f"{START_AGE}"                                 # "25"
RATE_TXT = f"{ANNUAL:.0%}"                                 # "7%"
INFL_TXT = f"{INFL:.0%}"                                   # "3%"
INFL_STICKER_TXT = (f"+{INFL:.0%}", "A YEAR")              # the price sticker: "+3%" / "A YEAR"
YEARS_TXT = {a: f"{a - START_AGE} YEARS" for a in TARGET_AGES}          # 25 / 35 / 40 YEARS
SOONER_TXT = f"−{TARGET_AGES[2] - TARGET_AGES[0]} YEARS"                # "−15 YEARS" (by 50 instead of 65; true minus)
OVER3_TXT = f"OVER {int(ratio_50_65)}×"                                  # "OVER 3×" (more than triple a month)
PUT_IN_TXT = f"${put_in[65] / 1000:,.0f}K"                 # "$183K"
GROWTH_TXT = f"${growth65 / 1000:,.0f}K"                   # "$817K"
REAL_TXT = f"${real_value_65 / 1000:,.0f}K"                # "$307K" (shown with "≈")
DEPOSITS_MATH_TXT = f"{M65_TXT} × 12 × {65 - START_AGE} YEARS"          # "$381 × 12 × 40 YEARS"
NOTE_TXT = "EXAMPLE · 7% A YEAR ASSUMED · NOT A PROMISE"
DEPOSIT_FRAC = put_in[65] / GOAL                           # the gold layer's share of the jar (to scale)
REAL_FRAC = real_value_65 / GOAL                           # the "today's money" level (to scale)
assert (GOAL_TXT, M65_TXT, M60_TXT, M50_TXT) == ("$1,000,000", "$381", "$555", "$1,234")
assert (START_TXT, RATE_TXT, INFL_TXT) == ("25", "7%", "3%")
assert YEARS_TXT == {50: "25 YEARS", 60: "35 YEARS", 65: "40 YEARS"} and SOONER_TXT == "−15 YEARS"
assert OVER3_TXT == "OVER 3×" and 3 < ratio_50_65 < 4 and INFL_STICKER_TXT == ("+3%", "A YEAR")
assert (PUT_IN_TXT, GROWTH_TXT, REAL_TXT) == ("$183K", "$817K", "$307K")
assert DEPOSITS_MATH_TXT == "$381 × 12 × 40 YEARS"
assert int(PUT_IN_TXT[1:-1]) + int(GROWTH_TXT[1:-1]) == 1000
assert 0.18 < DEPOSIT_FRAC < 0.19 and 0.30 < REAL_FRAC < 0.31

if __name__ == "__main__":
    print({a: round(need[a], 2) for a in TARGET_AGES}, f"put in ${put_in[65]:,.0f}, growth ${growth65:,.0f}, "
          f"x{ratio_50_65:.2f}, real ${real_value_65:,.0f}")
    print(GOAL_TXT, M65_TXT, M60_TXT, M50_TXT, YEARS_TXT, SOONER_TXT, PUT_IN_TXT, GROWTH_TXT, REAL_TXT,
          DEPOSITS_MATH_TXT, f"{DEPOSIT_FRAC:.4f}", f"{REAL_FRAC:.4f}")
