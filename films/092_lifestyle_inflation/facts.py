"""092 LIFESTYLE INFLATION: the fact base, re-checked.
Remake of 027_lifestyle_inflation (owner order 15 Dec 2026: no new research). Every assumption and figure is
copied from pipeline/specs/027_lifestyle_inflation.py and its arithmetic is repeated here with the old asserts
(and a few more for the exact values the film puts on screen). scene.py imports this file.

    python3 films/092_lifestyle_inflation/facts.py        # prints every figure; fails loudly if one is off
"""
# --- example assumptions (labelled as an example on screen and in the description)    [old spec, verbatim]
RAISE = 5_000          # yearly raise, before tax
TAX = 0.30             # example combined tax on the extra pay (e.g. 22% federal bracket + 7.65% payroll ≈ 30%)
SAVE_SHARE = 0.5       # Sam saves half of the after-tax raise
ANNUAL, YEARS = 0.07, 20
r = ANNUAL / 12

kept_y = RAISE * (1 - TAX)
kept_m = kept_y / 12
save_m = kept_m * SAVE_SHARE


def fv(months):
    """Future value of save_m invested at the start of each month, compounded monthly."""
    return save_m * (((1 + r) ** months - 1) / r) * (1 + r) if months > 0 else 0.0


years = list(range(0, YEARS + 1))
sam = [fv(y * 12) for y in years]
alex = [0.0 for _ in years]
SAM = sam[-1]
put_in = save_m * 12 * YEARS

# --- the old spec's asserts, verbatim
assert abs(kept_y - 3_500) < 1e-6                 # "you keep three thousand five hundred a year"
assert 290 < kept_m < 300, kept_m                 # "almost three hundred dollars a month"
assert 145 < save_m < 146, save_m                 # "about one hundred forty-six a month" (145.83)
assert abs(put_in - 35_000) < 1e-6                # "thirty-five thousand of it put in"
assert 76_000 < SAM < 77_000, SAM                 # "about seventy-six thousand dollars"
assert SAM / put_in > 2                           # "more than double what Sam put in"

# --- what the film shows (each one is the old spec's own on-screen rounding)
SHOW_KEPT_M = round(kept_m)                       # "$292 A MONTH"  (old visual: f"${kept_m:,.0f}/mo")
SHOW_SAVE_M = round(save_m)                       # "$146 A MONTH"  (old visual: f"${save_m:,.0f}/mo")
SHOW_SAM = 76_000                                 # "ABOUT $76,000" (old line: "about seventy-six thousand dollars")
assert SHOW_KEPT_M == 292 and SHOW_SAVE_M == 146
assert abs(SAM - SHOW_SAM) < 1_000 and int(SAM // 1000) * 1000 == SHOW_SAM     # 76,411 -> "about $76,000"
assert abs(RAISE * TAX + kept_y - RAISE) < 1e-9 and abs(kept_y / RAISE - 0.70) < 1e-12   # the tax slice is 30% of the bar
assert abs(kept_m - save_m * 2) < 1e-9            # Sam's month splits into two equal halves (saved / enjoyed)
assert abs(kept_y / 12 - kept_m) < 1e-12          # the $3,500 bar cut into 12 equal months
assert put_in / YEARS == save_m * 12 == 1_750      # put-in line on the chart: a straight line, 1,750 a year (not shown)
assert all(b > a for a, b in zip(sam, sam[1:]))   # Sam's line only rises
assert all(s > save_m * 12 * y for s, y in zip(sam[1:], years[1:]))   # the line is above what was put in: growth > 0
assert SAM > 2 * put_in                           # "MORE THAN DOUBLE" (old assert comment)
assert sum(alex) == 0                             # Alex: +$0 extra wealth from the raise

if __name__ == "__main__":
    print(f"kept/yr ${kept_y:,.2f}  kept/mo ${kept_m:,.4f}  saved/mo ${save_m:,.4f}")
    print(f"Sam @20y ${SAM:,.2f}  put in ${put_in:,.2f}  growth ${SAM - put_in:,.2f} (not shown)  ratio {SAM / put_in:.3f}")
    print("Sam by year:", ", ".join(f"{y}:{v:,.0f}" for y, v in zip(years, sam)))
