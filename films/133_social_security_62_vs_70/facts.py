"""133_social_security_62_vs_70: every figure the film may say or show (NEW topic, new research, verified 26 Dec 2026).

THE STORY: for anyone born in 1960 or later, Social Security's full retirement age (FRA) is 67. Claim at 62 and the
monthly benefit is 70% of the full benefit, for life; each year of waiting past 67 adds a delayed retirement credit of
8% (2/3 of 1% a month), up to age 70, where the benefit is 124% of the full amount. 124 / 70 = 1.77: the check at 70 is
77% bigger than the check at 62. The catch: waiting from 62 to 70 means 8 years (96 months) with no check, so in a
simple running total (no cost-of-living raises, no interest) the bigger checks only pull ahead at about age 80 (80.4).

Every number shown or spoken is a constant here with its source (name, URL, publication date); anything computed is
asserted. The *_TXT strings are exactly what goes on screen, pinned to the constants, so a typo cannot reach the
picture. Importing this module re-runs every check (quietly; run it as a script to print the figures).

Access note (26 Dec 2026): ssa.gov answers 403 (Akamai "Access Denied") to this machine, for WebFetch and curl alike, so
the SSA pages were confirmed through web search (mode "standard") restricted to ssa.gov, which returned the pages' own
text quoted below. The AARP page was opened directly (HTTP 200) and read in full.

The film's world is A SMALL-TOWN POST OFFICE LOBBY AFTER HOURS: dark walnut panelling, banks of brass P.O. box doors,
gold-leaf lettering on glass, sheets of postage stamps (1 STAMP = 1% OF THE FULL BENEFIT) and postmarks.
"""
from datetime import date

ACCESSED = date(2026, 12, 26)

# ---------------------------------------------------------------- sourced facts
# PRIMARY 1: Social Security Administration, "Benefits Planner: Retirement | Delayed Retirement Credits" (undated;
# accessed 26 Dec 2026 via ssa.gov-restricted web search, the page itself answers 403 here):
# https://www.ssa.gov/benefits/retirement/planner/delayret.html
#   Table "Increase for Delayed Retirement": year of birth "1943 or later": yearly rate of increase 8%, monthly rate of
#   increase 2/3 of 1%. "The benefit increase no longer applies when you reach age 70, even if you continue to delay
#   taking benefits."
SSA_DRC_URL = "https://www.ssa.gov/benefits/retirement/planner/delayret.html"
DRC_BORN_FROM = 1943                # delayed retirement credits of 8% a year apply to people born 1943 or later
DRC_PER_YEAR = 8                    # % of the full benefit per year of delay past FRA
DRC_PER_MONTH_NUM, DRC_PER_MONTH_DEN = 2, 3     # 2/3 of 1% per month
MAX_AGE = 70                        # credits stop at age 70

# PRIMARY 2: Social Security Administration, "Benefits Planner: Retirement | Delayed Retirement" for people born in 1960
# or later (undated; accessed 26 Dec 2026 via ssa.gov-restricted web search):
# https://www.ssa.gov/benefits/retirement/planner/1960-delay.html
#   "If you start receiving benefits at age 67 you get 100 percent of your monthly benefit." ... "If you start receiving
#   retirement benefits at age 70, you'll get 124 percent of the monthly benefit because you delayed getting benefits
#   for 36 months."
SSA_1960_DELAY_URL = "https://www.ssa.gov/benefits/retirement/planner/1960-delay.html"
PCT_FRA = 100
PCT_70 = 124
DELAY_MONTHS = 36

# PRIMARY 3: Social Security Administration, "Benefits Planner: Retirement | Retirement Age and Benefit Reduction" for
# people born in 1960 (undated; accessed 26 Dec 2026 via ssa.gov-restricted web search):
# https://www.ssa.gov/benefits/retirement/planner/1960.html
#   "If you were born in 1960 your full retirement age is 67." Reduction table: at age 62 the wage earner's benefit is
#   "70.0%" of the full amount. And SSA, "Program Explainer: Benefit Claiming Age" (undated; accessed 26 Dec 2026):
#   https://www.ssa.gov/policy/docs/program-explainers/benefit-claiming-age.html : "workers born in 1960 or later (FRA
#   of 67) will have their monthly benefits reduced by 30 percent if they claim at age 62"; "Workers who claim before
#   their FRA receive permanently reduced monthly benefits".
SSA_1960_URL = "https://www.ssa.gov/benefits/retirement/planner/1960.html"
SSA_EXPLAINER_URL = "https://www.ssa.gov/policy/docs/program-explainers/benefit-claiming-age.html"
BORN_FROM = 1960                    # FRA 67 for people born in 1960 or later (born Jan 1: use the year before)
FRA = 67
EARLY_AGE = 62
PCT_62 = 70                         # % of the full benefit when claimed at 62 (a permanent, 30% reduction)
CUT_62 = 30

# SECONDARY (cross-check, opened directly): AARP, Phil Pruitt (expert review: Tom Margenau), "Collecting Social
# Security at 62 vs 67 vs 70", published Oct 12, 2026:
# https://www.aarp.org/social-security/62-vs-67-vs-70/
#   FRA "That's 67 for people born in 1960 and later"; "You'll get only 70 percent of your 'full' benefit if you file
#   when you turn 62"; delayed retirement credits "boost your eventual payment by two-thirds of 1 percent for each month
#   you delay, or up to 8 percent for each full year. The increase is capped at age 70"; "if you file for Social
#   Security at 70, for the rest of your life, you'll get 24 percent more per month than if you'd done so at full
#   retirement age - and 77 percent more than if you'd claimed at 62."
AARP_URL = "https://www.aarp.org/social-security/62-vs-67-vs-70/"
AARP_PUB = date(2026, 10, 12)
AARP_MORE_PCT = 77                  # "77 percent more than if you'd claimed at 62"

# ---------------------------------------------------------------- computed (asserted)
assert PCT_FRA - CUT_62 == PCT_62 == 70
assert DRC_PER_MONTH_NUM / DRC_PER_MONTH_DEN * 12 == DRC_PER_YEAR            # 2/3 of 1% a month = 8% a year
assert BORN_FROM >= DRC_BORN_FROM                                             # the 8% rule applies to the 1960+ group
assert (MAX_AGE - FRA) * 12 == DELAY_MONTHS == 36
assert PCT_FRA + DRC_PER_YEAR * (MAX_AGE - FRA) == PCT_70 == 124             # 100 + 3 x 8 = 124
STEPS = [PCT_FRA + DRC_PER_YEAR * k for k in range(MAX_AGE - FRA + 1)]       # at 67, 68, 69, 70
assert STEPS == [100, 108, 116, 124]

RATIO = PCT_70 / PCT_62                                                       # 124 / 70 = 1.7714...
RATIO_TXT_VAL = f"{RATIO:.2f}"
assert RATIO_TXT_VAL == "1.77" and abs(RATIO - 1.7714) < 1e-4
MORE_PCT = round((RATIO - 1) * 100)                                           # 77.14 -> 77
assert MORE_PCT == AARP_MORE_PCT == 77
assert round((PCT_70 / PCT_FRA - 1) * 100) == 24                              # AARP's "24 percent more" than at FRA

WAIT_YEARS = MAX_AGE - EARLY_AGE                                              # 8 years with no check
WAIT_MONTHS = WAIT_YEARS * 12
assert WAIT_YEARS == 8 and WAIT_MONTHS == 96

# Break-even (own calculation from the SSA percentages; simple running total in units of the full monthly benefit,
# no cost-of-living raises, no interest, no taxes): 0.70 x (age - 62) = 1.24 x (age - 70)
BREAKEVEN = (PCT_70 * MAX_AGE - PCT_62 * EARLY_AGE) / (PCT_70 - PCT_62)      # = (8680 - 4340) / 54
assert abs(BREAKEVEN - 80.37) < 0.01
BREAKEVEN_1 = round(BREAKEVEN, 1)
BREAKEVEN_AGE = round(BREAKEVEN)                                              # "about age 80"
assert BREAKEVEN_1 == 80.4 and BREAKEVEN_AGE == 80
assert abs(PCT_62 / 100 * (BREAKEVEN - EARLY_AGE) - PCT_70 / 100 * (BREAKEVEN - MAX_AGE)) < 1e-9
TOTAL_AT_BREAKEVEN = PCT_62 / 100 * (BREAKEVEN - EARLY_AGE)                  # ~12.9 years of full benefit each
assert abs(TOTAL_AT_BREAKEVEN - 12.86) < 0.01

# The stamp sheets (true scale): 1 stamp = 1% of the full monthly benefit; rows of 10.
STAMP_ROW = 10
STAMPS_62, STAMPS_FRA, STAMPS_70 = PCT_62, PCT_FRA, PCT_70
EXTRA = STAMPS_70 - STAMPS_62                                                 # 54 more stamps
assert EXTRA == 54 and round(EXTRA / STAMPS_62 * 100) == MORE_PCT
assert STAMPS_62 % STAMP_ROW == 0 and STAMPS_FRA % STAMP_ROW == 0 and STAMPS_70 == 12 * STAMP_ROW + 4

# The box wall (true scale): one P.O. box per month of waiting, 8 rows (ages 62 to 69) x 12 months.
BOX_ROWS, BOX_COLS = WAIT_YEARS, 12
assert BOX_ROWS * BOX_COLS == WAIT_MONTHS == 96
BOX_AGES = list(range(EARLY_AGE, MAX_AGE))
assert BOX_AGES == [62, 63, 64, 65, 66, 67, 68, 69]

# ---------------------------------------------------------------- spoken forms (same constants)
assert MORE_PCT == 77 and (EARLY_AGE, MAX_AGE) == (62, 70)   # line 1 "Seventy-seven percent more ... at sixty-two and at seventy"
assert (BORN_FROM, FRA) == (1960, 67)                          # line 2 "Born in nineteen sixty or later? ... sixty-seven"
assert PCT_62 == 70                                            # line 3 "seventy percent of your full benefit, for life"
assert DRC_PER_YEAR == 8                                       # line 4 "each year adds eight percent"
assert PCT_70 == 124                                           # line 5 "a hundred and twenty-four percent"
assert RATIO_TXT_VAL == "1.77"                                 # line 6 "... divided by seventy, is one point seven seven"
assert WAIT_YEARS == 8                                         # line 8 "for those eight years, you collect nothing"
assert BREAKEVEN_AGE == 80                                     # line 9 "at about age eighty"

# ---------------------------------------------------------------- what the film puts on screen
MORE_TXT = f"{MORE_PCT}%"                                      # "77%"
AGE62_TXT, AGE67_TXT, AGE70_TXT = str(EARLY_AGE), str(FRA), str(MAX_AGE)
BORN_TXT = f"BORN {BORN_FROM} OR LATER"                         # "BORN 1960 OR LATER"
PCT62_TXT, PCT100_TXT, PCT70_TXT = f"{PCT_62}%", f"{PCT_FRA}%", f"{PCT_70}%"
DRC_TXT = f"+{DRC_PER_YEAR}%"                                   # "+8%"
DRC_NOTE_TXT = f"+{DRC_PER_YEAR}% A YEAR ({DRC_PER_MONTH_NUM}/{DRC_PER_MONTH_DEN} OF 1% A MONTH), UNTIL {MAX_AGE}"
EQ_TXT = f"{PCT_70} \u00f7 {PCT_62} = {RATIO_TXT_VAL}"         # "124 ÷ 70 = 1.77"
WAIT_TXT = f"{WAIT_YEARS} YEARS"                                # "8 YEARS"
MONTHS_TXT = f"{WAIT_MONTHS} MONTHS"                            # "96 MONTHS"
BE_TXT = f"ABOUT AGE {BREAKEVEN_AGE}"                           # "ABOUT AGE 80"
BE_EQ_TXT = (f"0.{PCT_62} \u00d7 (AGE \u2212 {EARLY_AGE}) = {PCT_70 / 100:.2f} \u00d7 (AGE \u2212 {MAX_AGE})"
             f"  \u2192  AGE {BREAKEVEN_1}")
STAMP_KEY_TXT = "1 STAMP = 1% OF THE FULL BENEFIT"
SSA_DATE_TXT = "SSA RULES, AS OF 2026"
AARP_DATE_TXT = f"AARP, {AARP_PUB.strftime('%b %d, %Y').upper().replace(' 0', ' ')}"   # "AARP, OCT 12, 2026"
SOURCES_TXT = "Sources: SSA (2026 rules) \u00b7 AARP (Oct 2026) \u00b7 see description"
DISCLAIMER_TXT = "For education only \u00b7 Not financial advice"

assert MORE_TXT == "77%" and BORN_TXT == "BORN 1960 OR LATER" and (PCT62_TXT, PCT100_TXT, PCT70_TXT) == ("70%", "100%", "124%")
assert DRC_TXT == "+8%" and DRC_NOTE_TXT == "+8% A YEAR (2/3 OF 1% A MONTH), UNTIL 70"
assert EQ_TXT == "124 \u00f7 70 = 1.77" and WAIT_TXT == "8 YEARS" and MONTHS_TXT == "96 MONTHS" and BE_TXT == "ABOUT AGE 80"
assert BE_EQ_TXT == "0.70 \u00d7 (AGE \u2212 62) = 1.24 \u00d7 (AGE \u2212 70)  \u2192  AGE 80.4"
assert AARP_DATE_TXT == "AARP, OCT 12, 2026"

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper() and not k.startswith("_"):
            print(f"{k:20s} {v}")
