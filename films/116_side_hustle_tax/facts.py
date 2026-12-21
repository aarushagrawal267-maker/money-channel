"""116_side_hustle_tax: every figure the film may say or show.

REMAKE of 074_side_hustle_tax (owner order, 15 Dec 2026: no new research). The sourced rules (IRS "Self-employment
tax (Social Security and Medicare taxes)"; IRS Topic no. 554 / Schedule SE line 4a; IRS "Estimated taxes" and
Form 1040-ES (2026); IRC section 199A as amended by Public Law 119-21), their source comments, the worked example and
the asserts are copied from pipeline/specs/074_side_hustle_tax.py; nothing is added. Importing this module (or
running it) re-runs the old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of
them to the computed values, so a typo cannot reach the picture.

The pies on the bench are drawn from these numbers: the whole pie is the $10,000 example profit, and every slice
that is cut out of it is to scale (its angle = its share of the profit x 360 degrees)."""

# ---------------------------------------------------------------- sourced rules (old spec 074, verbatim; checked 2026-12-02)
# IRS, "Self-employment tax (Social Security and Medicare taxes)": rate 15.3% = 12.4% Social Security + 2.9% Medicare;
# you must pay it and file Schedule SE if net earnings from self-employment were $400 or more; the
# "employer-equivalent portion" (half) of SE tax is deductible in figuring AGI; 2026 Social Security wage base
# $184,500 (not reached in our example).
SE_RATE, SS_RATE, MEDICARE_RATE = 0.153, 0.124, 0.029
SE_THRESHOLD = 400
SS_WAGE_BASE_2026 = 184_500
# IRS Topic no. 554 / Schedule SE line 4a: SE tax applies to 92.35% of net earnings from self-employment.
SE_BASE = 0.9235
# IRS, "Estimated taxes": individuals "generally have to make estimated tax payments if they expect to owe tax of
# $1,000 or more when their return is filed"; four payment periods. 2026 tax year, 4th payment due Jan 15, 2027
# (Form 1040-ES 2026 schedule: Apr 15, Jun 15, Sep 15 2026, Jan 15 2027).
EST_THRESHOLD = 1_000
NEXT_DUE = "Jan 15"
DUE_DATES_2026 = [("APR 15", 2026), ("JUN 15", 2026), ("SEP 15", 2026), ("JAN 15", 2027)]   # same comment
# Qualified business income deduction (IRC 199A): 20% of QBI, made permanent by the 2025 reconciliation law
# (Public Law 119-21, July 4, 2025). QBI is reduced by the deductible part of SE tax.
QBI_RATE = 0.20

# ---------------------------------------------------------------- worked example (ours; old spec, verbatim)
PROFIT = 10_000              # net side-hustle profit for the year, after business expenses
BRACKET = 0.12               # federal income tax bracket the extra income falls in (example; 2026 single filers
                             # are in the 12% bracket up to about $50K of taxable income)
assert abs(SS_RATE + MEDICARE_RATE - SE_RATE) < 1e-12
se_base = PROFIT * SE_BASE
se_tax = se_base * SE_RATE
half_se = se_tax / 2
qbi = PROFIT - half_se
qbi_ded = QBI_RATE * qbi
taxable_add = PROFIT - half_se - qbi_ded
income_tax = taxable_add * BRACKET
total = se_tax + income_tax
share = total / PROFIT

assert round(se_base) == 9_235                       # "$10,000 x 92.35% = $9,235"
assert round(se_tax) == 1_413                        # "about fourteen hundred dollars" (1,412.96)
assert se_base < SS_WAGE_BASE_2026                   # wage base not reached
assert 880 < income_tax < 900                        # "roughly nine hundred more" (892.18)
assert round(total) == 2_305                         # hook / bars total "about twenty-three hundred"
assert 0.22 < share < 0.25                           # "a quarter or more": 23% here (12% bracket, federal only)
assert se_tax + income_tax > EST_THRESHOLD           # this example would owe $1,000+ -> estimated payments apply
# cross-check: in the 22% bracket the same profit costs ~30% (plus any state tax), hence "a quarter or more"
assert 0.29 < (se_tax + taxable_add * 0.22) / PROFIT < 0.31

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
BRACKET_22 = 0.22                                    # the old cross-check's bracket
share_22 = (se_tax + taxable_add * BRACKET_22) / PROFIT
assert PROFIT == 10_000                              # line 1 / 5 "ten thousand (dollars)"
assert 2_250 <= total < 2_350                        # line 1 "about twenty-three hundred" (2,305.13)
assert round(SE_RATE * 1000) == 153                  # line 2 "fifteen point three percent"
assert (round(SS_RATE * 1000), round(MEDICARE_RATE * 1000)) == (124, 29)   # line 3 "twelve point four", "two point nine"
assert round(SE_BASE * 10000) == 9235                # line 4 "ninety-two point three five percent"
assert 1_350 <= se_tax < 1_450                       # line 5 "about fourteen hundred dollars" (1,412.96)
assert round(BRACKET * 100) == 12 and 850 <= income_tax < 950   # line 6 "twelve percent bracket, roughly nine hundred"
assert round(share * 100) == 23                      # line 7 "about twenty-three percent" (23.05%)
assert round(share_22 * 100) in (30, 31) and abs(share_22 - 0.30) < 0.01   # line 8 "about thirty" (30.49%)
assert SE_THRESHOLD == 400                           # line 9 "four hundred or more"
assert EST_THRESHOLD == 1_000                        # line 10 "a thousand or more"
assert len(DUE_DATES_2026) == 4                      # line 10 "four times a year" (four payment periods)
assert DUE_DATES_2026[-1] == ("JAN 15", 2027) and NEXT_DUE == "Jan 15"   # line 11 "January fifteenth, 2027"
assert share < 0.25 < share_22                       # line 12 "a quarter or more": 23% (12%) ... 30% (22%) + state


def usd(v):
    return f"${v:,.0f}"


# ---------------------------------------------------------------- what the film puts on screen
PROFIT_TXT = usd(PROFIT)                             # "$10,000"
TOTAL_TXT = "≈" + usd(total)                         # "≈$2,305"
SE_RATE_TXT = f"{SE_RATE * 100:.1f}%"                # "15.3%"
SS_TXT = f"{SS_RATE * 100:.1f}%"                     # "12.4%"
MED_TXT = f"{MEDICARE_RATE * 100:.1f}%"              # "2.9%"
BASE_TXT = f"{SE_BASE * 100:.2f}%"                   # "92.35%"
SE_BASE_TXT = usd(se_base)                           # "$9,235"
SE_TAX_TXT = "≈" + usd(se_tax)                       # "≈$1,413"
INCOME_TXT = "≈" + usd(income_tax)                   # "≈$892"
SHARE_TXT = f"≈{share * 100:.0f}%"                   # "≈23%"
SHARE22_TXT = f"≈{share_22 * 100:.0f}%"              # "≈30%"
BRACKET_TXT = f"{BRACKET * 100:.0f}%"                # "12%"
BRACKET22_TXT = f"{BRACKET_22 * 100:.0f}%"           # "22%"
QBI_TXT = f"{QBI_RATE * 100:.0f}%"                   # "20%"
THRESH_TXT = usd(SE_THRESHOLD)                       # "$400"
EST_TXT = usd(EST_THRESHOLD)                         # "$1,000"
DUE_TXT = [f"{d}, {y}" for d, y in DUE_DATES_2026]   # "APR 15, 2026" ... "JAN 15, 2027"
QUARTER_TXT = "25%+"                                 # "a quarter or more"
DISCLAIMER_TXT = "IRS RULES · FEDERAL EXAMPLE · NOT TAX ADVICE"

# the formula lines on the recipe card (line 4-5) and on the income-tax tag (line 6)
F_BASE_TXT = f"{PROFIT_TXT} × {BASE_TXT} = {SE_BASE_TXT}"          # "$10,000 × 92.35% = $9,235"
F_SE_TXT = f"{SE_BASE_TXT} × {SE_RATE_TXT} {SE_TAX_TXT}"           # "$9,235 × 15.3% ≈$1,413"
F_INC_TXT = f"AFTER ½ SE TAX + {QBI_TXT} QBI DEDUCTIONS"           # income tax basis (old spec's arithmetic)

# the pie: shares of the $10,000 profit (fractions of the circle)
FR_SE = se_tax / PROFIT                              # 0.1413 (self-employment tax)
FR_SS = se_tax * SS_RATE / SE_RATE / PROFIT          # 0.1145 (its Social Security part, 12.4 of 15.3)
FR_MED = se_tax * MEDICARE_RATE / SE_RATE / PROFIT   # 0.0268 (its Medicare part, 2.9 of 15.3)
FR_INC = income_tax / PROFIT                         # 0.0892 (income tax, 12% bracket)
FR_TOTAL = share                                     # 0.2305
FR_22 = share_22                                     # 0.3049 (same profit, 22% bracket)
FR_QUARTER = 0.25

assert (PROFIT_TXT, TOTAL_TXT, SE_RATE_TXT, SS_TXT, MED_TXT, BASE_TXT) == (
    "$10,000", "≈$2,305", "15.3%", "12.4%", "2.9%", "92.35%")
assert (SE_BASE_TXT, SE_TAX_TXT, INCOME_TXT, SHARE_TXT, SHARE22_TXT) == ("$9,235", "≈$1,413", "≈$892", "≈23%", "≈30%")
assert (BRACKET_TXT, BRACKET22_TXT, QBI_TXT, THRESH_TXT, EST_TXT) == ("12%", "22%", "20%", "$400", "$1,000")
assert DUE_TXT == ["APR 15, 2026", "JUN 15, 2026", "SEP 15, 2026", "JAN 15, 2027"]
assert F_BASE_TXT == "$10,000 × 92.35% = $9,235" and F_SE_TXT == "$9,235 × 15.3% ≈$1,413"
assert abs(FR_SS + FR_MED - FR_SE) < 1e-12 and abs(FR_SE + FR_INC - FR_TOTAL) < 1e-12
assert round(FR_SE, 4) == 0.1413 and round(FR_INC, 4) == 0.0892 and round(FR_22, 4) == 0.3049

# the description's worked example (same arithmetic as the old spec, rounded to dollars)
assert (round(half_se), round(qbi_ded), round(taxable_add)) == (706, 1_859, 7_435)
assert usd(SS_WAGE_BASE_2026) == "$184,500"


if __name__ == "__main__":
    print(f"SE ${se_tax:,.2f}, income tax ${income_tax:,.2f}, total ${total:,.2f} ({share:.2%}); "
          f"22% bracket {share_22:.2%}; half SE ${half_se:,.2f}, QBI deduction ${qbi_ded:,.2f}, "
          f"taxable add ${taxable_add:,.2f}")
    print(PROFIT_TXT, TOTAL_TXT, F_BASE_TXT, F_SE_TXT, INCOME_TXT, SHARE_TXT, SHARE22_TXT, DUE_TXT)
    print(f"pie degrees: SE {FR_SE*360:.1f} (SS {FR_SS*360:.1f} + Medicare {FR_MED*360:.1f}), income {FR_INC*360:.1f}, "
          f"total {FR_TOTAL*360:.1f}, 22% {FR_22*360:.1f}, quarter 90")
