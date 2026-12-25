"""126_term_vs_whole: every figure the film may say or show.

REMAKE of 051_insurance_types ("Term vs Whole Life Insurance: The $1M Question"; owner order, 15 Dec 2026: no new
research). The sourced constants, their source comments and every assert are copied from
pipeline/specs/051_insurance_types.py unchanged (only its print moved under __main__, so importing this file stays
quiet in the render workers); nothing is added but checks, spoken forms and the on-screen strings. Importing this
module (or running it) re-runs the old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin
each of them to the constants, so a typo cannot reach the picture.

The film's world is THE LANTERN GARDEN: a raked-gravel garden at night with two stepping-stone paths, one stone per
year of age from 30 down to 100. A paper lantern (term) and a stone lantern (whole life) give the same light (the same
$1M payout) for very different prices; the term light reaches 20 stones and ends, the whole-life light runs the
whole path. Two units, to scale and stated on screen:
  one DROP of lamp oil = $48.89 a month (one term premium; line 3: whole life = 18.8 drops)
  one bamboo SEGMENT    = $10,000 of premiums paid (lines 7-8: term 1.17 segments, whole life 22.08)"""

# ======================================================================== old spec 051, verbatim
# ---------------------------------------------------------------- sourced facts
# Policygenius, "How much does a $1 million life insurance policy cost?" (page updated Oct 15, 2024; read
# 2026-11-25): https://www.policygenius.com/life-insurance/million-dollar-life-insurance-policy/
# "Rate illustration valid as of 10/01/2024." $1,000,000 coverage, monthly premiums, age 30:
#  - 20-year term: female $36.90, male $48.89 (average of a composite of policies from 11 carriers, non-smokers,
#    Preferred health classification).
#  - Whole life: female $801, male $920 (sample rates, non-smokers, Preferred Plus health classification, whole life
#    policy paid up at age 100 offered through MassMutual).
# The two tables use different health classes and products, so the comparison is illustrative, not a quote.
TERM_M30, WHOLE_M30 = 48.89, 920
TERM_F30, WHOLE_F30 = 36.90, 801
RATE_DATE = "Oct 2024"
YEARS = 20

# ---------------------------------------------------------------- checks behind spoken / shown claims
ratio = WHOLE_M30 / TERM_M30
assert 18.5 < ratio < 19, ratio                         # "nearly nineteen times more"
assert round(TERM_M30) == 49                            # "forty-nine a month"
assert WHOLE_M30 == 920                                 # "nine hundred twenty"
term_20y = TERM_M30 * 12 * YEARS
whole_20y = WHOLE_M30 * 12 * YEARS
assert 11_500 < term_20y < 12_000, term_20y             # "about twelve thousand dollars"
assert round(whole_20y / 1e3) == 221, whole_20y         # "two hundred twenty-one thousand"
assert 20 < WHOLE_F30 / TERM_F30 < 23                   # women: ~21.7x (description only)
# ======================================================================== end of the old spec's block

# ---------------------------------------------------------------- from the old spec's source comment (same page)
COVER = 1_000_000            # "$1,000,000 coverage"
AGE = 30                     # "monthly premiums, age 30"
PAID_UP_AGE = 100            # whole life "paid up at age 100" (sample policy)
CARRIERS = 11                # term = "average of a composite of policies from 11 carriers"
END_AGE = AGE + YEARS        # the 20-year term bought at 30 ends at 50 (arithmetic)
assert (COVER, AGE, PAID_UP_AGE, CARRIERS, END_AGE) == (1_000_000, 30, 100, 11, 50)

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert COVER == 1e6                                   # line 1 "Same million-dollar payout"
assert round(TERM_M30) == 49 and WHOLE_M30 == 920     # line 1 "forty-nine dollars a month, or nine hundred twenty"
assert AGE == 30                                      # line 2 "a healthy thirty-year-old man" (Preferred / Preferred Plus)
assert 18.5 < ratio < 19 and round(ratio) == 19       # line 3 "nearly nineteen times more"
assert YEARS == 20                                    # line 7 "Twenty years of premiums"
assert round(term_20y, -3) == 12_000                  # line 7 "about twelve thousand dollars"
assert round(whole_20y, -3) == 221_000                # line 8 "versus two hundred twenty-one thousand"

# ---------------------------------------------------------------- what the film puts on screen


def usd(v, cents=False):
    return f"${v:,.2f}" if cents else f"${v:,.0f}"


KICKER_TXT = "TERM VS WHOLE LIFE INSURANCE"
HOOK1_TXT, HOOK2_TXT = "SAME $1M", "PAYOUT"                    # old spec compare title "$1M cover · man, 30 · per month"
WHO_TXT = f"MAN, {AGE} · NON-SMOKER · PER MONTH"
TERM_TAG_TXT = usd(TERM_M30, cents=True)                       # "$48.89"
WHOLE_TAG_TXT = usd(WHOLE_M30)                                 # "$920"
PER_MO_TXT = "A MONTH"
TERM_NAME_TXT = "TERM"
TERM_SUB_TXT = f"{YEARS} YEARS"                                # "20 YEARS"  (old spec "Term, 20 yrs")
WHOLE_NAME_TXT = "WHOLE LIFE"
WHOLE_SUB_TXT = "FOR LIFE"
PAYS_TXT = "PAYS $1M"                                          # under each lantern: the same payout
SRC_HEAD_TXT = "SAMPLE RATES"
SRC_TXT = "POLICYGENIUS · " + RATE_DATE.upper()                # "POLICYGENIUS · OCT 2024"
SRC_WHO_TXT = f"HEALTHY MAN, {AGE} · NON-SMOKER"
SRC_COVER_TXT = "$1,000,000 COVER · MONTHLY"
SRC_TERM_TXT = f"TERM: AVERAGE OF {CARRIERS} INSURERS"         # old source comment: "11 carriers"
SRC_WHOLE_TXT = "WHOLE LIFE: ONE SAMPLE POLICY"
ILLUS_TXT = "ILLUSTRATIVE, NOT A QUOTE"
RATIO_TXT = f"{ratio:.1f}×"                                    # "18.8×"
RATIO_SUB_TXT = f"{WHOLE_TAG_TXT} ÷ {TERM_TAG_TXT}"            # "$920 ÷ $48.89"
RATIO_LINE_TXT = "THE MONTHLY PRICE OF WHOLE LIFE"
DROP_TXT = f"1 DROP = {TERM_TAG_TXT} A MONTH"                  # the drop unit
DROPS_WHOLE = ratio                                            # 18.82 drops (18 full + 0.82 of one)
SPAN_TXT = f"{YEARS} YEARS"
ENDS_TXT = f"COVER ENDS AT {END_AGE}"                          # "COVER ENDS AT 50"
ZERO_TXT = "$0"
OUTLIVE_TXT = "IF YOU OUTLIVE IT"
LIFE_TXT = "COVER FOR LIFE"
CASH_TXT = "+ CASH VALUE"
TOT_HEAD_TXT = f"PREMIUMS PAID IN {YEARS} YEARS"
TERM_TOT_TXT = usd(term_20y)                                   # "$11,734"
WHOLE_TOT_TXT = usd(whole_20y)                                 # "$220,800"
CALC_TXT = f"{TERM_TAG_TXT} OR {WHOLE_TAG_TXT} × 12 × {YEARS}"  # "$48.89 OR $920 × 12 × 20"
SEG_UNIT = 10_000
SEG_TXT = "1 SEGMENT = $10,000"
TERM_SEGS = term_20y / SEG_UNIT                                # 1.17 segments
WHOLE_SEGS = whole_20y / SEG_UNIT                              # 22.08 segments
IGNORE1_TXT, IGNORE2_TXT, IGNORE3_TXT = "NOT IN THESE TOTALS:", "WHOLE LIFE'S CASH VALUE", "OR ANY DIVIDENDS"
Q1_TXT = "TERM OR WHOLE LIFE?"                              # old spec hook "Term or whole life insurance?"
Q2_TXT = "ONE QUESTION DECIDES"
Q3A_TXT, Q3B_TXT = "How long do others", "rely on your income?"   # old spec label "How long do others rely on your income?"
KIDS_TXT = "KIDS, A PARTNER, A MORTGAGE…"                      # old spec photo title "Kids, a partner, a mortgage..."
FIXED_TXT, TERM_FITS_TXT = "A NEED THAT ENDS", "TERM"
LIFELONG_TXT, WHOLE_FITS_TXT = "A NEED THAT LASTS", "WHOLE LIFE"
NEED1_TXT, NEED2_TXT = "NEED FIRST.", "POLICY SECOND."         # old spec cta
DISCLAIMER_TXT = f"SAMPLE RATES · POLICYGENIUS, {RATE_DATE.upper()} · NOT ADVICE"
AGES = list(range(AGE, PAID_UP_AGE + 1, 10))                   # 30, 40, ... 100: the age marks on the path
YEARS_TXT = str(YEARS)                                         # "20" (line 4, beside the 20 lit stones)
LANTERN_TXT = f"${COVER / 1e6:.0f}M"                           # "$1M" in each lantern's light (the same payout)
TOT_HEAD1_TXT, TOT_HEAD2_TXT = "PREMIUMS PAID", f"IN {YEARS} YEARS"

assert (HOOK1_TXT + " " + HOOK2_TXT) == "SAME $1M PAYOUT" and COVER == 1_000_000
assert (TERM_TAG_TXT, WHOLE_TAG_TXT) == ("$48.89", "$920")
assert (RATIO_TXT, RATIO_SUB_TXT) == ("18.8×", "$920 ÷ $48.89") and abs(DROPS_WHOLE - 18.82) < 0.005
assert (TERM_TOT_TXT, WHOLE_TOT_TXT) == ("$11,734", "$220,800")
assert abs(term_20y - 11_733.6) < 1e-6 and whole_20y == 220_800
assert abs(TERM_SEGS - 1.17336) < 1e-6 and abs(WHOLE_SEGS - 22.08) < 1e-9
assert abs(WHOLE_SEGS / TERM_SEGS - ratio) < 1e-9                    # the two bamboos are to one scale
assert ENDS_TXT == "COVER ENDS AT 50" and SPAN_TXT == "20 YEARS"
assert SRC_TXT == "POLICYGENIUS · OCT 2024" and DISCLAIMER_TXT == "SAMPLE RATES · POLICYGENIUS, OCT 2024 · NOT ADVICE"
assert AGES == [30, 40, 50, 60, 70, 80, 90, 100]
assert YEARS_TXT == "20" and LANTERN_TXT == "$1M" and f"{TOT_HEAD1_TXT} {TOT_HEAD2_TXT}" == TOT_HEAD_TXT
# the description's figures (old spec description, same rounding)
assert f"${TERM_M30:.2f}" == "$48.89" and f"${WHOLE_M30}" == "$920" and f"{ratio:.0f}" == "19"
assert f"${TERM_F30:.2f}" == "$36.90" and f"${WHOLE_F30}" == "$801" and round(WHOLE_F30 / TERM_F30, 1) == 21.7
assert 12 * YEARS == 240                                             # "multiply those monthly premiums by 240 months"

if __name__ == "__main__":
    print(f"ratio {ratio:.1f}x; 20 years: term ${term_20y:,.0f} vs whole ${whole_20y:,.0f}")
    print(f"segments: term {TERM_SEGS:.3f}, whole {WHOLE_SEGS:.2f}; drops {DROPS_WHOLE:.2f}; women {WHOLE_F30 / TERM_F30:.1f}x")
