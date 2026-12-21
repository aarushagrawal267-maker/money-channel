"""114_payday_loans: every figure the film may say or show.

REMAKE of 069_payday_loans (owner order, 15 Dec 2026: no new research). The sourced facts (CFPB white paper
"Payday Loans and Deposit Advance Products", Apr 24, 2013; CFPB "What is an APR and why is it higher than the
interest rate for my payday loan?"; CFPB Data Point "Payday Lending" and press release, Mar 25, 2014; NCUA rule
12 CFR 701.21(c)(7)) and the asserts are copied from pipeline/specs/069_payday_loans.py; nothing is added.
Importing this module (or running it) re-runs the old checks. The *_TXT strings are what goes on screen; the checks
at the bottom pin each of them to the computed values, so a typo cannot reach the picture.

The time cards are drawn from these numbers too: one card per two-week round, ROUNDS_TO_EXCEED = 7 cards of $60 in
the example rack (to scale: one pocket = one $60 fee), the $400 loan as a card 400 / 60 = 6.67 pockets tall, and the
year strip of 365 days cut into 14-day terms (26 whole terms and a sliver: 365 / 14 = 26.07)."""

# ---------------------------------------------------------------- sourced facts (old spec, verbatim, checked 2026-12-02)
# CFPB, "Payday Loans and Deposit Advance Products" white paper (Apr 24, 2013) / "Payday Loans: Highlights from CFPB
# Research": median storefront fee $15 per $100 borrowed, median term 14 days -> "an annual percentage rate of 391
# percent". CFPB Ask CFPB "What is an APR and why is it higher than the interest rate for my payday loan?" uses the
# same example ($15 per $100 for two weeks, "391 percent").
FEE_PER_100, TERM_DAYS, CFPB_APR = 15, 14, 391
# CFPB press release + Data Point "Payday Lending" (Mar 25, 2014), 12 million loans in 30 states:
# "Four out of five payday loans are rolled over or renewed within 14 days" and "consumers who take out an initial
# loan and six renewals will have paid more in fees than the original loan amount."
ROLLED_SHARE = 4 / 5
ROUNDS_TO_EXCEED = 1 + 6          # initial loan + six renewals
STUDY_LOANS_M, STUDY_STATES = 12, 30
# NCUA rule 12 CFR 701.21(c)(7)(iii)-(iv): federal credit union "payday alternative loans" (PALs I up to $1,000,
# PALs II up to $2,000); "The federal credit union does not rollover any payday alternative loan."
PAL1_MAX, PAL2_MAX = 1000, 2000

# ---------------------------------------------------------------- the old spec's math (verbatim)
apr = FEE_PER_100 / 100 * 365 / TERM_DAYS
assert round(apr * 100) == CFPB_APR                        # 15% x 365 / 14 = 391.07% -> "three hundred ninety-one"
assert FEE_PER_100 * ROUNDS_TO_EXCEED > 100                # CFPB: 7 fees of $15 = $105 > the $100 borrowed

# our example: a $400 loan rolled over and over
LOAN = 400
fee = LOAN * FEE_PER_100 / 100
rounds = list(range(1, ROUNDS_TO_EXCEED + 1))
cum_fees = [fee * r for r in rounds]
assert fee == 60                                            # "sixty dollars every two weeks"
assert cum_fees[-1] == 420                                  # "after seven rounds, fees hit four hundred twenty"
assert cum_fees[-1] > LOAN and cum_fees[-2] < LOAN          # 7th fee is the one that passes the loan itself
assert ROUNDS_TO_EXCEED * TERM_DAYS == 98                   # 7 two-week rounds = 14 weeks (description)

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert FEE_PER_100 == 15                                    # line 1 / 2 "fifteen dollar(s)"; line 12 loop
assert CFPB_APR == 391                                      # line 1 / 3 "three hundred ninety-one percent"
assert TERM_DAYS == 2 * 7                                   # line 2 "for two weeks"; line 6 "every two weeks"
assert (ROLLED_SHARE * 5, 5) == (4, 5)                      # line 4 "four in five"
assert LOAN == 400 and fee == 60                            # line 6 "four hundred", "sixty dollars"
assert ROUNDS_TO_EXCEED == 7 and cum_fees[-1] == 420        # line 7 "seven rounds, four hundred twenty dollars"
assert ROUNDS_TO_EXCEED - 1 == 6                            # line 9 "a first loan plus six renewals"
WEEKS = ROUNDS_TO_EXCEED * TERM_DAYS // 7
assert WEEKS == 14                                          # on screen "14 WEEKS"

# ---------------------------------------------------------------- derived, for the picture only (not spoken)
TERMS_PER_YEAR = 365 / TERM_DAYS                            # 26.07 fourteen-day terms in a 365-day year
assert 26 < TERMS_PER_YEAR < 27 and round(TERMS_PER_YEAR, 2) == 26.07
assert abs(FEE_PER_100 * TERMS_PER_YEAR - apr * 100) < 1e-9 # 15% per term x 26.07 terms = 391.07%
CFPB_105 = FEE_PER_100 * ROUNDS_TO_EXCEED                   # $105 of fees per $100 borrowed after 7 fees
assert CFPB_105 == 105
LOAN_POCKETS = LOAN / fee                                   # the loan card is 6.67 fee-pockets tall
assert 6 < LOAN_POCKETS < 7


def usd(v):
    return f"${v:,.0f}"


# ---------------------------------------------------------------- what the film puts on screen
FEE15_TXT = usd(FEE_PER_100)                                # "$15"
APR_TXT = f"{CFPB_APR}%"                                    # "391%"
PER100_TXT = usd(100)                                       # "$100"
DAYS_TXT = f"{TERM_DAYS} DAYS"                              # "14 DAYS"
PCT_TXT = f"{FEE_PER_100}%"                                 # "15%" (a $15 fee on $100)
APR_EQ_TXT = f"{PCT_TXT} × 365 ÷ {TERM_DAYS}"               # "15% × 365 ÷ 14"
APR_EXACT_TXT = f"{apr * 100:.2f}%"                         # "391.07%"
FOUR_TXT, FIVE_TXT = "4", "5"
LOAN_TXT = usd(LOAN)                                        # "$400"
FEE60_TXT = usd(fee)                                        # "$60"
FEE_EQ_TXT = f"{LOAN_TXT} × {PCT_TXT} = {FEE60_TXT}"        # "$400 × 15% = $60"
CUM_TXT = [usd(v) for v in cum_fees]                        # "$60" ... "$420": one whole $60 step per card
TOTAL_TXT = CUM_TXT[-1]                                     # "$420"
WEEKS_TXT = f"{ROUNDS_TO_EXCEED} ROUNDS = {WEEKS} WEEKS"    # "7 ROUNDS = 14 WEEKS"
CFPB7_TXT = f"1 LOAN + {ROUNDS_TO_EXCEED - 1} RENEWALS"     # "1 LOAN + 6 RENEWALS"
CFPB_EQ_TXT = f"{ROUNDS_TO_EXCEED} × {FEE15_TXT} = {usd(CFPB_105)}"   # "7 × $15 = $105"
PAL1_TXT, PAL2_TXT = f"UP TO {usd(PAL1_MAX)}", f"UP TO {usd(PAL2_MAX)}"   # "UP TO $1,000", "UP TO $2,000"
STUDY_TXT = f"CFPB DATA POINT · MAR 2014 · {STUDY_LOANS_M} MILLION LOANS"
SRC_APR_TXT = "CFPB · MEDIAN STOREFRONT LOAN · 2013"
NCUA_TXT = "NCUA RULE 12 CFR 701.21(c)(7)"
DISCLAIMER_TXT = "CFPB DATA · FEES VARY BY STATE · $400 IS AN EXAMPLE · NOT ADVICE"

assert (FEE15_TXT, APR_TXT, PER100_TXT, DAYS_TXT, PCT_TXT) == ("$15", "391%", "$100", "14 DAYS", "15%")
assert APR_EQ_TXT == "15% × 365 ÷ 14" and APR_EXACT_TXT == "391.07%"
assert (LOAN_TXT, FEE60_TXT, FEE_EQ_TXT) == ("$400", "$60", "$400 × 15% = $60")
assert CUM_TXT == ["$60", "$120", "$180", "$240", "$300", "$360", "$420"]
assert WEEKS_TXT == "7 ROUNDS = 14 WEEKS" and CFPB7_TXT == "1 LOAN + 6 RENEWALS" and CFPB_EQ_TXT == "7 × $15 = $105"
assert (PAL1_TXT, PAL2_TXT) == ("UP TO $1,000", "UP TO $2,000")
assert all(b - a == fee for a, b in zip([0] + cum_fees, cum_fees))   # the running total only moves in $60 steps

if __name__ == "__main__":
    print(f"APR {apr:.4%}; {TERMS_PER_YEAR:.3f} terms a year; fees after {ROUNDS_TO_EXCEED} rounds "
          f"${cum_fees[-1]:.0f} on a ${LOAN} loan ({LOAN_POCKETS:.2f} pockets); CFPB 7 x $15 = ${CFPB_105}")
    print(FEE15_TXT, APR_TXT, APR_EQ_TXT, APR_EXACT_TXT, FEE_EQ_TXT, CUM_TXT, WEEKS_TXT, CFPB7_TXT, CFPB_EQ_TXT,
          PAL1_TXT, PAL2_TXT)
