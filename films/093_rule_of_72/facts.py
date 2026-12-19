"""093_rule_of_72: every figure the film may say or show.

REMAKE of 015_rule_of_72 (owner order, 15 Dec 2026: no new research). The constants, comments and asserts in the
first block are copied from pipeline/specs/015_rule_of_72.py; nothing is added. The second block re-checks the
arithmetic behind every string the film puts on screen. Importing this module (or running it) re-runs every assert.
All figures are computed from stated assumptions (example rates, yearly compounding), so none carries an "as of" date.
"""
import math

# ---------------------------------------------------------------- the old spec (verbatim)
RATES = [4, 7, 10]                      # % per year, compounded yearly
rule = {r: 72 / r for r in RATES}       # Rule of 72 estimate (years to double)
exact = {r: math.log(2) / math.log(1 + r / 100) for r in RATES}

assert rule[4] == 18                                  # "eighteen years"
assert 10 < rule[7] < 10.5                            # "about ten years" (10.3)
assert rule[10] == 7.2                                # "just over seven"
assert round(exact[4], 1) == 17.7                     # "seventeen point seven"
assert round(exact[7], 1) == 10.2                     # "ten point two"
assert round(exact[10], 1) == 7.3                     # "seven point three"
assert all(abs(rule[r] - exact[r]) < 0.35 for r in RATES)   # "very close" (under 4 months off)

# $1,000 left to compound for 30 years at each rate
P, YEARS = 1000, 30
years = list(range(YEARS + 1))
paths = {r: [P * (1 + r / 100) ** y for y in years] for r in RATES}
end = {r: paths[r][-1] for r in RATES}
assert 3200 < end[4] < 3300                           # "about three thousand two hundred"
assert 7500 < end[7] < 7700                           # "about seven and a half thousand"
assert 17000 < end[10] < 18000                        # "over seventeen thousand"
assert 4 < YEARS / exact[10] < 4.2                    # "doubles four times" at 10%

# Works for prices too: 3% inflation
INF = 3
assert 72 / INF == 24                                 # "about twenty-four years"
assert 23 < math.log(2) / math.log(1 + INF / 100) < 24

DISCLAIMER = "Illustration · yearly compounding · returns not guaranteed · not financial advice"   # old spec

# ---------------------------------------------------------------- checks behind the film's own screen text
f1 = lambda x: f"{x:.1f}"                                                       # noqa: E731
RULE_TXT = {4: "18", 7: f1(rule[7]), 10: f1(rule[10])}                         # the orange (rule) numbers
EXACT_TXT = {r: f1(exact[r]) for r in RATES}                                   # the white (exact) numbers
assert RULE_TXT == {4: "18", 7: "10.3", 10: "7.2"}
assert EXACT_TXT == {4: "17.7", 7: "10.2", 10: "7.3"}
assert f"{rule[4]:.0f}" == "18" and rule[4] == int(rule[4])

# "UNDER 4 MONTHS APART" (the old spec's comment): the biggest gap is at 4%, 0.33 years = 3.9 months
GAP_MONTHS = {r: abs(rule[r] - exact[r]) * 12 for r in RATES}
assert max(GAP_MONTHS.values()) < 4 and max(GAP_MONTHS, key=GAP_MONTHS.get) == 4

# Hook: 72 ÷ 7 ≈ 10 YEARS (the rule says 10.3, the exact answer is 10.2: "about ten years")
assert round(72 / 7) == 10 and round(exact[7]) == 10

# Hook, line 2: $1,000 -> $2,000 (the old spec's first card: "$1,000 → $2,000 / how many years?")
assert 2 * P == 2000

# The rulers: a bar 72 units long, cut into blocks one rate wide; the number of blocks is the rule's answer
BLOCKS = {r: 72 / r for r in RATES + [INF]}
assert BLOCKS == {4: 18.0, 7: 72 / 7, 10: 7.2, 3: 24.0}
assert math.floor(BLOCKS[7]) == 10 and math.floor(BLOCKS[10]) == 7          # 10 blocks + a sliver; 7 + a sliver

# The money stacks: one block = $1,000; at 10% a year the pile doubles every exact[10] = 7.27 years
STACK = [2 ** k for k in range(5)]                                               # 1, 2, 4, 8, 16 blocks
T_DOUBLE = [k * exact[10] for k in range(5)]                                     # 0, 7.27, 14.5, 21.8, 29.1 years
assert T_DOUBLE[4] <= YEARS < T_DOUBLE[4] + exact[10]                             # four doublings fit in 30 years, not five
assert all(abs(P * 1.10 ** T_DOUBLE[k] - P * STACK[k]) < 1e-6 for k in range(5))  # the curve passes through each stack's top
END_10 = end[10]
assert f"${END_10:,.0f}" == "$17,449"                                            # the end label
assert P * STACK[4] < END_10 < P * 2 * STACK[4]                                  # over 16 blocks, under 32
assert f"{END_10 / P:.2f}" == "17.45"                                            # the last stack is 17.45 blocks tall
assert f"{rule[10]:.1f}" == "7.2"                                                # "DOUBLES ABOUT EVERY 7.2 YEARS (72 ÷ 10)"

if __name__ == "__main__":
    for r in RATES:
        print(f"{r:>2}%  rule {rule[r]:6.3f}  exact {exact[r]:6.3f}  gap {GAP_MONTHS[r]:.2f} months  $1,000 -> ${end[r]:,.2f}")
    print(f"10%: doublings at {', '.join(f'{x:.2f}' for x in T_DOUBLE)} years; 30 / {exact[10]:.3f} = {YEARS / exact[10]:.3f}")
    print(f"3% inflation: rule {72 / INF:.1f}, exact {math.log(2) / math.log(1 + INF / 100):.3f} years")
    print("all asserts pass")
