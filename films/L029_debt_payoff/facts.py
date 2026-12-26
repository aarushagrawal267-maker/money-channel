"""L029_debt_payoff: every figure the film may show or say.

REMAKE of L017_debt_payoff ("How to Pay Off Debt Fast: Avalanche vs Snowball, Real Math"; owner order, 15 Dec 2026: no
new research; owner order for this film: OLD RESEARCH ONLY). The old spec's docstring (every source comment [NYF] [G19]
[GM] [KT] [EXP] [CFPB] [APR] [REGZ] [FTC] [NFCC] and its example / assumption note) is kept below, verbatim. Between the
two ==== markers further down, lines 38-193 of pipeline/specs/L017_debt_payoff.py (its imports, the sourced constants,
the example household, card_min, simulate (exactly as written), the derived values, every assert, its summary prints
and its two formatters) are copied VERBATIM: that is the MODEL BLOCK, which later stages must never change. Then its
LOOPS (as a record), SOURCES and DESCRIPTION, verbatim. Below them: film-only checks (on-screen rounded forms, the unit,
the month-by-month balances for the charts, labels and dates as the old spec states them): arithmetic on those same
figures, every one asserted. Importing this module re-runs every assert (and prints the old spec's summary lines).
Later stages add their own blocks at the END, never inside an earlier block.

HONESTY NOTES (the old spec's; keep them on screen and in the description):
  - the example household and ALL its numbers are ours, an illustration: say so on screen (AN EXAMPLE HOUSEHOLD ·
    OUR SIMULATION) wherever its numbers appear
  - the card minimum is interest + 1% of the balance, at least $35: a common formula, OUR ASSUMPTION
  - rates are fixed and there is no new spending
  - the balance-transfer offer (0% for 15 months, 3% fee, 24% after) and the consolidation loan (24 months at the
    Fed's 11.9% average) are EXAMPLES: "your terms will differ"
  - the research [GM] [KT] is correlational field data plus lab studies: "linked to", never "proves"
  - the New York Fed figures are Q3 2026 (release Nov 10, 2026); the G.19 2026 rates are Q3 2026, PRELIMINARY
  - the FTC cautions stay accurate: a debt management plan covers unsecured debts and can take 48 months or more;
    non-profit status doesn't guarantee free services; settlement companies can't charge fees before they settle;
    you could be sued while waiting; forgiven debt may be taxable; a home-equity loan could cost you your home
  - "For education only, not financial advice." "We don't recommend any lender, card or company." No card network,
    bank or lender logo is drawn (cards are generic); documents drawn in code (the debt list, the offer letter, the
    card statement with the minimum payment warning) are labelled RECREATION / EXAMPLE

Old spec docstring (verbatim):
Long-form L017 (smart financing, USD): How to pay off debt fast, avalanche vs snowball with real math.

Sources (checked 2026-12-02):
  [NYF]  New York Fed, Household Debt and Credit Report Q3 2026, press release "Household Debt Increased
         Moderately; Delinquency Transition Rates Remain Flat" (Nov 10, 2026): total household debt +$334B (1.8%)
         to $19.1 trillion; credit card balances +$22B to $1.29 trillion; 5.0% of debt in some stage of delinquency.
  [G19]  Federal Reserve G.19 Consumer Credit, Nov 6, 2026 release, Terms of Credit (commercial banks, %):
         credit card plans, accounts assessed interest: 2021 16.45, 2022 17.91, 2023 22.15, 2024 22.89,
         2025 22.32, 2026 Q3 (preliminary) 22.36. 24-month personal loan: 2026 Q3 (p) 11.90.
         60-month new car loan: 2026 Q3 (p) 7.54.
  [GM]   Gal & McShane, "Can Small Victories Help Win the War? Evidence from Consumer Debt Management",
         Journal of Marketing Research 49(4), Aug 2012 (Kellogg School of Management summary, Aug 7, 2012):
         ~6,000 consumers in a debt settlement program; "closing debt accounts, independent of the dollar
         balances of the closed accounts, predicted successful debt elimination."
  [KT]   Kettle, Trudel, Blanchard & Haeubl, "Repayment Concentration and Consumer Motivation to Get Out of
         Debt", Journal of Consumer Research 43(3), 2016: concentrating repayments on one account (vs spreading
         them) increases motivation to get out of debt, most when it goes to the smallest balances. Described by
         Remi Trudel in Harvard Business Review, "Research: The Best Strategy for Paying Off Credit Card Debt"
         (Dec 27, 2016). Both are correlational field data + lab experiments: we say "linked to", not "proves".
  [EXP]  Experian, "What Is a Balance Transfer Fee?" (Sep 28, 2026): "typically 3% to 5% of the amount being
         transferred."
  [CFPB] CFPB blog "You could still end up paying interest on a zero percent interest credit card offer"
         (updated Jun 25, 2026): new purchases on the card "may get dinged with regular interest charges right
         away"; pay off promotional balances before the promotion ends.
  [APR]  CFPB Ask CFPB #733: "The Annual Percentage Rate (APR) is a measure of the interest rate plus the
         additional fees charged with the loan."
  [REGZ] Regulation Z, 12 CFR 1026.7(b)(12) (Credit CARD Act of 2009): card statements must show a minimum
         payment warning with how long paying only the minimum would take.
  [FTC]  FTC Consumer Advice, "How To Get Out of Debt" (Dec 2025): credit counselors review your finances and
         can set up a debt management plan (unsecured debts only; "can take 48 months or more"); non-profit
         status doesn't guarantee services are free; debt settlement companies can't collect fees before they
         settle a debt; you could be sued while waiting; forgiven debt may be taxable; consolidation loans can be
         "an expensive way to get money", and with a home equity loan "you could lose your home".
  [NFCC] National Foundation for Credit Counseling (nfcc.org): nonprofit network of credit counseling agencies.
Example household and all its numbers are ours (an illustration, said on screen). Card minimum = interest + 1% of
the balance, at least $35 (a common formula; our assumption, same as Short 014). No new spending, rates fixed.
"""

# ==================================================================== VERBATIM from pipeline/specs/L017_debt_payoff.py (lines 38-193): THE MODEL BLOCK (never change)
import json, os
from collections import Counter

# ---- sourced
HH_DEBT, HH_DEBT_QOQ = 19.1e12, 334e9               # [NYF] Q3 2026
CARD_DEBT, CARD_DEBT_QOQ = 1.29e12, 22e9            # [NYF]
APR_HIST = {2021: 16.45, 2022: 17.91, 2023: 22.15, 2024: 22.89, 2025: 22.32, 2026: 22.36}   # [G19] 2026 = Q3 p
CARD_AVG = APR_HIST[2026] / 100
PL_AVG = 0.1190                                     # [G19] 24-month personal loan, Q3 2026 (p)
CAR_AVG = 0.0754                                    # [G19] 60-month new car loan, Q3 2026 (p)
GM_N = 6_000                                        # [GM] "about 6,000"
BT_FEE_RANGE = (0.03, 0.05)                         # [EXP]
DMP_MONTHS = 48                                     # [FTC] "48 months or more"

# ---- the example household (ours)
DEBTS = [  # name, balance, APR, kind, fixed payment for loans
    ("Card A", 9_000, 0.24, "card", None),
    ("Card B", 1_500, 0.18, "card", None),
    ("Personal loan", 4_500, 0.12, "loan", 160),
    ("Car loan", 10_000, 0.075, "loan", 260),
]
BUDGET = 1_000            # fixed total a month for debt
FLOOR, PCT = 35, 0.01     # card minimum: interest + 1% of balance, at least $35
TOTAL = sum(d[1] for d in DEBTS)
assert TOTAL == 25_000
assert CARD_AVG < DEBTS[0][2] < CARD_AVG + 0.02         # Card A "a bit above the national average"
assert abs(DEBTS[2][2] - PL_AVG) < 0.002 and abs(DEBTS[3][2] - CAR_AVG) < 0.001   # loans near the Fed averages


def card_min(bal_before_interest, interest):
    return max(FLOOR, bal_before_interest * PCT + interest)


def simulate(order, budget=BUDGET, debts=DEBTS, minimum_only=False, promo=None, months_max=1200):
    """Month by month: each debt accrues a month of interest, every minimum is paid, then whatever is left of the
    budget goes to debts in `order` (freed-up payments roll into the next debt). promo = (index, months, fee):
    that debt's balance gets the fee added and 0% interest for `months`, then its normal rate again.
    Returns dict(months, interest, paid_off{name: month}, total[], cum_interest[], minimums_m1, per-debt bal)."""
    bal = [float(d[1]) for d in debts]
    if promo:
        bal[promo[0]] *= 1 + promo[2]
    m, interest, paid_off, total, cum, first_mins, hist = 0, 0.0, {}, [sum(bal)], [0.0], None, [list(bal)]
    while sum(bal) > 0.005 and m < months_max:
        m += 1
        mins = []
        for k, (name, _, apr, kind, pay) in enumerate(debts):
            if bal[k] <= 0:
                mins.append(0.0); continue
            rate = 0.0 if (promo and k == promo[0] and m <= promo[1]) else apr
            it = bal[k] * rate / 12
            interest += it
            due = card_min(bal[k], it) if kind == "card" else pay
            bal[k] += it
            mins.append(min(due, bal[k]))
        first_mins = first_mins or list(mins)
        for k in range(len(debts)):
            bal[k] -= mins[k]
        extra = 0.0 if minimum_only else budget - sum(mins)
        assert minimum_only or extra >= 0, "budget must cover the minimums"
        for k in order:
            if extra <= 0:
                break
            p = min(extra, bal[k]); bal[k] -= p; extra -= p
        for k in range(len(debts)):
            if bal[k] <= 0.005:
                bal[k] = 0.0
                paid_off.setdefault(debts[k][0], m)
        total.append(sum(bal)); cum.append(interest); hist.append(list(bal))
    return dict(months=m, interest=interest, paid_off=paid_off, total=total, cum=cum, mins1=first_mins, hist=hist)


AVAL = sorted(range(len(DEBTS)), key=lambda k: -DEBTS[k][2])   # highest rate first
SNOW = sorted(range(len(DEBTS)), key=lambda k: DEBTS[k][1])     # smallest balance first
assert [DEBTS[k][0] for k in AVAL] == ["Card A", "Card B", "Personal loan", "Car loan"]
assert [DEBTS[k][0] for k in SNOW] == ["Card B", "Personal loan", "Card A", "Car loan"]
A = simulate(AVAL)
SN = simulate(SNOW)
GAP_CUM = [SN["cum"][m] - A["cum"][min(m, A["months"])] for m in range(SN["months"] + 1)]
assert all(g >= -0.01 for g in GAP_CUM) and abs(GAP_CUM[-1] - (SN["interest"] - A["interest"])) < 0.01
MO = simulate(AVAL, minimum_only=True)
print("aval", A["months"], round(A["interest"], 2), A["paid_off"])
print("snow", SN["months"], round(SN["interest"], 2), SN["paid_off"])
print("min-only", MO["months"], round(MO["interest"], 2), MO["paid_off"])

mins1 = A["mins1"]
MIN_TOTAL = sum(mins1)
assert round(mins1[0]) == 270 and abs(mins1[1] - 37.5) < 0.01          # Card A $270, Card B $37.50
assert abs(MIN_TOTAL - 727.5) < 0.01                                      # "about seven hundred twenty-eight"
EXTRA1 = BUDGET - MIN_TOTAL
assert abs(EXTRA1 - 272.5) < 0.01                                         # "about two hundred seventy-two"

# race results
assert A["months"] == 30 and SN["months"] == 31                           # "thirty months" vs "thirty-one"
assert A["paid_off"] == {"Card A": 21, "Card B": 23, "Personal loan": 25, "Car loan": 30}
assert SN["paid_off"] == {"Card B": 5, "Personal loan": 14, "Card A": 26, "Car loan": 31}
assert 4_460 < A["interest"] < 4_475                                      # "about four thousand four hundred seventy"
assert 5_050 < SN["interest"] < 5_060                                     # "about five thousand fifty-five"
SAVE = SN["interest"] - A["interest"]
assert 585 < SAVE < 590                                                   # "about five hundred eighty-seven"
FIRST_A, FIRST_S = min(A["paid_off"].values()), min(SN["paid_off"].values())
assert FIRST_A - FIRST_S == 16                                            # first win "sixteen months sooner"
assert FIRST_A - 1 == 20                                                  # "for twenty months, not a single debt gets crossed off"
assert abs(SAVE / A["interest"] - 0.131) < 0.002                          # snowball: "about thirteen percent more interest"

# minimums only (the trap)
assert MO["months"] == 259 and 21 < MO["months"] / 12 < 22                # "more than twenty-one years"
assert 19_600 < MO["interest"] < 19_660                                   # "about nineteen thousand six hundred"
PAID_MO = TOTAL + MO["interest"]
assert 44_600 < PAID_MO < 44_660                                          # "about forty-four thousand six hundred"
# Card A's minimum shrinks as the balance shrinks
cardA_bal_y5 = MO["hist"][60][0]
it5 = cardA_bal_y5 * 0.24 / 12
min_y5 = card_min(cardA_bal_y5, it5)
print("card A min-only bal y5", round(cardA_bal_y5), "min", round(min_y5))
assert 4_900 < cardA_bal_y5 < 4_950 and 147 < min_y5 < 149              # five years in: still ~$4,900, minimum now ~$148
# fix: keep paying the first month's minimum total, never let it shrink
FX = simulate(AVAL, budget=MIN_TOTAL)
print("fixed min total", FX["months"], round(FX["interest"]))
assert FX["months"] == 47 and FX["interest"] < 0.45 * MO["interest"]       # "forty-seven months", "less than half the interest"
assert MO["months"] / FX["months"] > 5

# balance transfer: Card A to an example 0% offer for 15 months, 3% fee, then back to 24%
BT_FEE, BT_MONTHS = 0.03, 15
assert BT_FEE_RANGE[0] <= BT_FEE <= BT_FEE_RANGE[1]
FEE = DEBTS[0][1] * BT_FEE
assert FEE == 270                                                         # "two hundred seventy dollars"
BT = simulate(AVAL, promo=(0, BT_MONTHS, BT_FEE))
print("bt", BT["months"], round(BT["interest"]), BT["paid_off"], "cardA left m15", round(BT["hist"][15][0]))
BT_LEFT = BT["hist"][BT_MONTHS][0]
assert BT["months"] == 28                                                 # "twenty-eight months"
BT_COST = BT["interest"] + FEE
print("bt cost", round(BT_COST), "saves", round(A["interest"] - BT_COST))
assert 2_295 < BT["interest"] < 2_310                                     # interest ~$2,300 (fee is on top)
assert 2_565 < BT_COST < 2_580                                            # "about two thousand five hundred seventy" incl. fee
assert 1_890 < A["interest"] - BT_COST < 1_900                            # "about one thousand nine hundred less"
assert 1_100 < BT_LEFT < 1_110                                            # with the plan, Card A ~$1,105 left when the promo ends
# the 0% trap: only the minimum (1%, $35 floor) on the transferred card during the promo
lone = DEBTS[0][1] * (1 + BT_FEE)
for _ in range(BT_MONTHS):
    lone -= max(FLOOR, lone * PCT)
print("bt minimum-only left", round(lone))
assert 7_950 < lone < 8_000                                               # "almost eight thousand dollars"
# consolidation: the two cards ($10,500) into a 24-month loan at the Fed's average personal-loan rate
CONS = DEBTS[0][1] + DEBTS[1][1]
i_m = PL_AVG / 12
CONS_PMT = CONS * i_m / (1 - (1 + i_m) ** -24)
assert CONS == 10_500 and 493 < CONS_PMT < 495                            # "about four hundred ninety-four a month"
assert 1.85 < CARD_AVG / PL_AVG < 1.9                                     # card rate "almost double"

# hook / misc spoken numbers
assert abs(CARD_AVG / 12 * 100 - 1.86) < 0.01                             # "about one point eight six percent a month"
assert round(5_000 * CARD_AVG / 12) == 93                                 # "about ninety-three dollars"
assert 0.06 < CARD_DEBT / HH_DEBT < 0.07                                  # cards ~7% of household debt (not spoken)

K = lambda v: f"${v / 1e3:,.1f}K"
D = lambda v: f"${v:,.0f}"
# ==================================================================== end of the verbatim block

# ==================================================================== copied from the old spec's script part (lines 415-417, 420-447)
# (its other asserts, lines 397-414, 418-419 and 495-498, check the old scene list itself: word counts, visual types, the
#  old first line, the old chapter loops, the old title / thumbnail lengths; not applicable to the film. LOOPS is kept
#  as a record of the old chapter endings.)
LOOPS = ["Where do you even start? With a list.", "that's exactly where the two methods split.",
         "Researchers have actually tested it.", "Both can help. Both have traps.",
         "the most common debt plan of all, and the most expensive one.", "there's help that doesn't cost a fortune."]

SOURCES = [
    "New York Fed, Household Debt and Credit Report, Q3 2026 (Nov 10, 2026): https://www.newyorkfed.org/newsevents/news/research/2026/20261110",
    "Federal Reserve, G.19 Consumer Credit (Nov 6, 2026; Terms of Credit, commercial banks): https://www.federalreserve.gov/releases/g19/current/default.htm",
    "Gal & McShane, Can Small Victories Help Win the War? Evidence from Consumer Debt Management, Journal of Marketing Research (2012); Kellogg summary: https://www.kellogg.northwestern.edu/news/blog/2012/08/07/the-snowball-approach-to-debt/",
    "Kettle, Trudel, Blanchard & Häubl, Repayment Concentration and Consumer Motivation to Get Out of Debt, Journal of Consumer Research 43(3) (2016); HBR summary (Dec 27, 2016): https://hbr.org/2016/12/research-the-best-strategy-for-paying-off-credit-card-debt",
    "Experian, What Is a Balance Transfer Fee? (Sep 28, 2026): https://www.experian.com/blogs/ask-experian/what-is-a-balance-transfer-fee/",
    "CFPB, You could still end up paying interest on a zero percent interest credit card offer: https://www.consumerfinance.gov/about-us/blog/you-could-still-end-up-paying-interest-on-a-zero-percent-interest-credit-card-offer/",
    "CFPB, What is the difference between a loan interest rate and the APR?: https://www.consumerfinance.gov/ask-cfpb/what-is-the-difference-between-a-loan-interest-rate-and-the-apr-en-733/",
    "Regulation Z, 12 CFR 1026.7(b)(12), minimum payment warning: https://www.consumerfinance.gov/rules-policy/regulations/1026/7/",
    "FTC, How To Get Out of Debt (Dec 2025): https://consumer.ftc.gov/articles/how-get-out-debt",
    "National Foundation for Credit Counseling: https://www.nfcc.org",
]

DESCRIPTION = (
    "How to pay off debt fast: we race the debt avalanche vs the debt snowball month by month for one example "
    "household with $25,000 of debt and a fixed $1,000 a month. The avalanche saves about $587 in interest and a "
    "month; the snowball crosses off the first debt 16 months sooner. Paying only the minimums would take more than "
    "21 years. Plus what research says about motivation, balance transfers, consolidation loans, credit counseling "
    "and a simple 4-step plan.\n\n"
    "Example (ours, an illustration): Card A $9,000 at 24%, Card B $1,500 at 18%, personal loan $4,500 at 12% "
    "($160/month), car loan $10,000 at 7.5% ($260/month). Card minimum = interest + 1% of the balance, at least $35 "
    "(a common formula). Rates fixed, no new spending. Balance transfer example: 0% for 15 months, 3% fee, 24% after. "
    "Consolidation example: $10,500 over 24 months at 11.9%. Your card terms and results will differ.\n\n"
    "Sources:\n" + "\n".join("- " + s for s in SOURCES) + "\n\n"
    "For education only. Not financial advice. We don't recommend any lender, card or company.\n\n"
    "#debtfree #personalfinance #creditcarddebt #debtsnowball #moneytips"
)

# ==================================================================== film-only checks (stage 1, 25 Dec 2026)
# Everything below is arithmetic on the figures and the model above (no new source), rounded for the screen; every
# rounding is asserted. The model's results: A (avalanche), SN (snowball), MO (minimums only), FX (the first month's
# minimum total kept fixed), BT (the balance-transfer example); each has months, interest, paid_off, total[m] (all four
# balances added, m = 0 .. months), cum[m] (interest paid so far) and hist[m] (the four balances after month m).


def USD(v, d=0):
    """dollars: USD(25_000) -> '$25,000'"""
    return f"${v:,.{d}f}"


def ABOUT(v, d=0):
    """an 'about' figure on screen: ABOUT(4_468.3, -1) -> '≈ $4,470' (d = -1 rounds to tens, -2 to hundreds)"""
    return "≈ " + USD(round(v, d))


def PCTS(v, d=0):
    """a share as text: PCTS(0.131) -> '13%' (named PCTS: the model block's PCT = 0.01 is the card minimum's 1%)"""
    return f"{v * 100:.{d}f}%"


def N(v):
    return f"{v:,}"


# ---- the example household as the board shows it (the old spec's DEBTS; ours, an illustration)
NAMES = ["CARD A", "CARD B", "PERSONAL LOAN", "CAR LOAN"]
SHORT = ["CARD A", "CARD B", "LOAN", "CAR"]
assert [d[0].upper() for d in DEBTS] == NAMES
BAL0 = [d[1] for d in DEBTS]                               # 9,000 / 1,500 / 4,500 / 10,000
RATE_S = ["24%", "18%", "12%", "7.5%"]
assert [f"{d[2] * 100:g}%" for d in DEBTS] == RATE_S
BAL0_S = [USD(b) for b in BAL0]
assert BAL0_S == ["$9,000", "$1,500", "$4,500", "$10,000"]
MINS1_S = ["$270", "$37.50", "$160", "$260"]               # month one's minimums (line 23-24)
assert [USD(m, 2 if m % 1 else 0) for m in mins1] == MINS1_S
TOTAL_S = USD(TOTAL)                                       # "$25,000"
MIN_TOTAL_S = ABOUT(MIN_TOTAL)                             # "≈ $728" ($727.50 rounds half to even -> 728)
assert MIN_TOTAL_S == "≈ $728" and round(MIN_TOTAL) == 728
EXTRA1_S = ABOUT(EXTRA1)                                   # "≈ $272" ($272.50)
assert EXTRA1_S == "≈ $272"
BUDGET_S = USD(BUDGET)                                     # "$1,000"
EXAMPLE = "AN EXAMPLE HOUSEHOLD · OUR SIMULATION"
ASSUME = "RATES FIXED · NO NEW SPENDING"
MIN_RULE = "CARD MINIMUM: INTEREST + 1% OF THE BALANCE, AT LEAST $35 (OUR ASSUMPTION)"

# ---- the film's unit: ONE MARK etched on the glass of a tank = $1,000. Every debt is a glass tank of ONE diameter, so a
# tank's ink stands as high as its balance: amounts compared side by side are on one scale. (For the nation's debt,
# 1C, one mark = $1 TRILLION, said on that panel.) The colours code the money: DEBT INK (indigo) = what is owed;
# VERMILION (the accent) = the plan's payment, the aimed extra and the key figure; BRASS = the plumbing; an empty
# tank = a debt paid off.
MARK = 1_000
MARK_T = 1e12
UNIT = "ONE MARK = $1,000"
UNIT_T = "ONE MARK = $1 TRILLION"
MARKS0 = [b / MARK for b in BAL0]
assert MARKS0 == [9, 1.5, 4.5, 10] and sum(MARKS0) == 25


def bal(sim, k, m):
    """debt k's balance after month m of a simulation (m clamped to 0 .. months; fractional m interpolates
    linearly between month ends: a picture of the draining, the facts land at whole months)"""
    m = max(0.0, min(float(m), sim["months"]))
    i = int(m)
    if i >= sim["months"]:
        return sim["hist"][sim["months"]][k]
    u = m - i
    return sim["hist"][i][k] * (1 - u) + sim["hist"][i + 1][k] * u


def total(sim, m):
    return sum(bal(sim, k, m) for k in range(len(DEBTS)))


assert all(abs(total(A, m) - A["total"][m]) < 0.01 for m in range(A["months"] + 1))
assert all(abs(total(SN, m) - SN["total"][m]) < 0.01 for m in range(SN["months"] + 1))
assert bal(A, 0, 21) == 0 and bal(A, 0, 20) > 0 and bal(SN, 1, 5) == 0 and bal(SN, 1, 4) > 0
assert all(min(A["hist"][m]) > 0 for m in range(21))       # months 0-20: the avalanche crosses off nothing

# ---- dated source labels (on screen with every figure; plain type, no logos)
SRC_NYF = "NEW YORK FED · HOUSEHOLD DEBT AND CREDIT · Q3 2026"
SRC_NYF_S = "NEW YORK FED · Q3 2026"
SRC_G19 = "FEDERAL RESERVE G.19 · COMMERCIAL BANKS · NOV 6, 2026"
SRC_G19_S = "FEDERAL RESERVE G.19"
P_NOTE = "2026 = Q3, PRELIMINARY"
SRC_GM = "GAL & MCSHANE · JOURNAL OF MARKETING RESEARCH · 2012"
SRC_KT = "KETTLE, TRUDEL, BLANCHARD & HÄUBL · JOURNAL OF CONSUMER RESEARCH · 2016"
SRC_EXP = "EXPERIAN · SEP 28, 2026"
SRC_CFPB = "CFPB · UPDATED JUN 25, 2026"
SRC_APR = "CFPB · ASK CFPB #733"
SRC_REGZ = "REGULATION Z · 12 CFR 1026.7(B)(12)"
SRC_FTC = "FTC · HOW TO GET OUT OF DEBT · DEC 2025"
SRC_NFCC = "NFCC.ORG"
RECREATION = "RECREATION"
LINKED = "LINKED TO, NOT PROOF"
NOT_ADVICE = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
NO_RECO = "WE DON'T RECOMMEND ANY LENDER, CARD OR COMPANY"
TERMS = "AN EXAMPLE · YOUR TERMS WILL DIFFER"

# ---- chapter 1 (I · WHY DEBT COSTS SO MUCH): the hook, the race tease, the nation's debt, the card rate, the tap
HOOK_BIG = "$25,000"                                       # line 1 (typed big; the voice says "twenty-five thousand")
assert HOOK_BIG == TOTAL_S
PLAN_MONTHS_S = f"{A['months']} MONTHS"                    # "30 MONTHS" (a fixed $1,000 a month, avalanche)
MO_MONTHS_S = f"{MO['months']} MONTHS"                     # "259 MONTHS"
MO_YEARS_S = f"{int(MO['months'] // 12)}+ YEARS"           # "21+ YEARS" (259 / 12 = 21.6)
assert (PLAN_MONTHS_S, MO_MONTHS_S, MO_YEARS_S) == ("30 MONTHS", "259 MONTHS", "21+ YEARS")
assert abs(MO["months"] / 12 - 21.58) < 0.01
PLAN_LABEL = "A FIXED " + BUDGET_S + " A MONTH"            # "A FIXED $1,000 A MONTH"
MO_LABEL = "MINIMUM PAYMENTS ONLY"
HOOK_TIME_SCALE = MO["months"]                             # the two pipes share one time scale: 30 vs 259 months
assert 8.6 < MO["months"] / A["months"] < 8.7
# 1B, the race tease: both rigs drain from the real balances; the snowball's first tank runs dry at month 5, the
# avalanche's first at month 21: 16 months later
FIRST_S_S, FIRST_A_S = f"MONTH {FIRST_S}", f"MONTH {FIRST_A}"
GAP_FIRST_S = f"{FIRST_A - FIRST_S} MONTHS"                # "16 MONTHS"
assert (FIRST_S_S, FIRST_A_S, GAP_FIRST_S) == ("MONTH 5", "MONTH 21", "16 MONTHS")
AVAL_RULE, SNOW_RULE = "HIGHEST RATE FIRST", "SMALLEST BALANCE FIRST"
# 1C, the nation ([NYF], Q3 2026, end of September 2026)
HH_S = f"${HH_DEBT / 1e12:.1f} TRILLION"                   # "$19.1 TRILLION"
CARD_S = f"${CARD_DEBT / 1e12:.2f} TRILLION"               # "$1.29 TRILLION"
HH_QOQ_S = f"+${HH_DEBT_QOQ / 1e9:.0f} BILLION"            # "+$334 BILLION"
CARD_QOQ_S = f"+${CARD_DEBT_QOQ / 1e9:.0f} BILLION"        # "+$22 BILLION"
assert (HH_S, CARD_S, HH_QOQ_S, CARD_QOQ_S) == ("$19.1 TRILLION", "$1.29 TRILLION", "+$334 BILLION", "+$22 BILLION")
HH_PCT_S = "+1.8%"                                         # [NYF]: "+$334B (1.8%)"
assert abs(HH_DEBT_QOQ / (HH_DEBT - HH_DEBT_QOQ) - 0.018) < 0.0005
HH_MARKS, CARD_MARKS = HH_DEBT / MARK_T, CARD_DEBT / MARK_T     # 19.1 and 1.29 marks (one mark = $1 trillion)
assert abs(HH_MARKS - 19.1) < 1e-9 and abs(CARD_MARKS - 1.29) < 1e-9
# 1D, the card rate ([G19]: card plans, accounts assessed interest, commercial banks; 2026 = Q3, preliminary)
APR_YEARS = list(APR_HIST)
APR_S = {y: f"{v:.2f}%" for y, v in APR_HIST.items()}
assert APR_S[2026] == "22.36%" and APR_S[2021] == "16.45%" and APR_YEARS == [2021, 2022, 2023, 2024, 2025, 2026]
APR_XLAB = [str(y) if y < 2026 else "Q3 2026" for y in APR_YEARS]
# 1E, the tap: 22.36% a year is about 1.86% a month; on $5,000 that is about $93 in the first month
MONTHLY_S = f"≈ {CARD_AVG / 12 * 100:.2f}% A MONTH"        # "≈ 1.86% A MONTH"
assert MONTHLY_S == "≈ 1.86% A MONTH"
TAP_BAL = 5_000
TAP_BAL_S = USD(TAP_BAL)                                   # "$5,000"
TAP_INT = TAP_BAL * CARD_AVG / 12                          # $93.17
TAP_INT_S = "≈ " + USD(TAP_INT)                            # "≈ $93"
assert TAP_INT_S == "≈ $93"
TAP_MARKS = TAP_BAL / MARK                                 # 5 marks; the first month's interest is 0.093 of a mark
DIV_S = "22.36% ÷ 12"
# 1F, several debts at very different rates: the example's four rates, as four taps at four speeds
TAP_SPEED = [d[2] for d in DEBTS]                          # 24% / 18% / 12% / 7.5%: drips a month in proportion
assert max(TAP_SPEED) / min(TAP_SPEED) == 3.2

# ---- the voice's figures for chapters II-VI (asserted now; later stages only lay them out)
# II: the list, the household, the minimums, the fixed $1,000, the extra
AVG_NOTE = f"NATIONAL AVERAGE {APR_S[2026]} · G.19, Q3 2026 (P)"            # Card A "a bit above the national average"
PL_S, CAR_S = f"{PL_AVG * 100:.1f}%", f"{CAR_AVG * 100:.2f}%"               # "11.9%", "7.54%" (Fed averages, Q3 2026 p)
assert (PL_S, CAR_S) == ("11.9%", "7.54%")
CARD_A_INT1 = DEBTS[0][1] * DEBTS[0][2] / 12                # $180: Card A's first month of interest
CARD_A_ONE1 = DEBTS[0][1] * PCT                            # $90: 1% of $9,000 (PCT is the model's 0.01)
assert (CARD_A_INT1, CARD_A_ONE1) == (180, 90) and card_min(DEBTS[0][1], CARD_A_INT1) == mins1[0] == 270
MIN_SUM_S = "$270 + $37.50 + $160 + $260 = $727.50"
assert abs(sum(mins1) - 727.5) < 1e-9
FIX_PAY_S = [USD(d[4]) for d in DEBTS[2:]]                 # "$160", "$260"
assert FIX_PAY_S == ["$160", "$260"]
# III: the race (simulate AVAL / SNOW), month by month
PAID_A = [A["paid_off"][d[0]] for d in DEBTS]              # [21, 23, 25, 30]
PAID_S = [SN["paid_off"][d[0]] for d in DEBTS]             # [26, 5, 14, 31]
assert PAID_A == [21, 23, 25, 30] and PAID_S == [26, 5, 14, 31]
A_INT_S, SN_INT_S = ABOUT(A["interest"], -1), ABOUT(SN["interest"])          # "≈ $4,470", "≈ $5,055"
assert (A_INT_S, SN_INT_S) == ("≈ $4,470", "≈ $5,055")
SAVE_S = ABOUT(SAVE)                                       # "≈ $587" (and a month: 30 vs 31)
assert SAVE_S == "≈ $587" and SN["months"] - A["months"] == 1
MORE_S = "≈ " + PCTS(SAVE / A["interest"]) + " MORE"       # "≈ 13% MORE" (the snowball's interest over the avalanche's)
assert MORE_S == "≈ 13% MORE"
A_INT_MARKS, SN_INT_MARKS = A["interest"] / MARK, SN["interest"] / MARK      # 4.47 and 5.06 marks (interest cylinders)
GAP_CUM_END = GAP_CUM[-1]                                  # the snowball's extra interest so far, month by month -> $586.81
assert abs(GAP_CUM_END - SAVE) < 0.01
GAP_FLAT_FROM = next(m for m in range(len(GAP_CUM)) if abs(GAP_CUM[m] - GAP_CUM_END) < 1.0)   # where the gap stops growing
assert GAP_FLAT_FROM == 30 and GAP_CUM[26] > 0.95 * GAP_CUM_END     # it grows while Card A waits (to month 26), then flattens
# IV: the research ([GM] about 6,000 people; [KT] 2016); the paper's own words for the highlight (4A)
GM_N_S = "≈ " + N(GM_N) + " PEOPLE"                        # "≈ 6,000 PEOPLE"
assert GM_N_S == "≈ 6,000 PEOPLE"
GM_QUOTE = ("closing debt accounts, independent of the dollar balances of the closed accounts, predicted successful "
            "debt elimination")                            # [GM] verbatim (Kellogg summary, Aug 7, 2012)
# V: the transfer and the consolidation (EXAMPLES)
BT_FEE_S = "3%–5%"                                         # [EXP] typical range
assert BT_FEE_RANGE == (0.03, 0.05)
FEE_S = USD(FEE)                                           # "$270"
BT_COST_S = ABOUT(BT_COST, -1)                             # "≈ $2,570"
assert (FEE_S, BT_COST_S) == ("$270", "≈ $2,570") and A["months"] - BT["months"] == 2
BT_LEFT_S = ABOUT(BT_LEFT, -2)                             # "≈ $1,100" (screen may say ≈ $1,105: USD(BT_LEFT))
assert BT_LEFT_S == "≈ $1,100" and USD(BT_LEFT) == "$1,105"
LONE_S = "ALMOST " + USD(round(lone, -3))                  # "ALMOST $8,000" ($7,973)
assert LONE_S == "ALMOST $8,000" and USD(lone) == "$7,973"
CONS_S, CONS_PMT_S = USD(CONS), ABOUT(CONS_PMT)            # "$10,500", "≈ $494"
assert (CONS_S, CONS_PMT_S) == ("$10,500", "≈ $494")
DOUBLE_S = f"×{CARD_AVG / PL_AVG:.2f}"                     # "×1.88" ("almost double")
assert DOUBLE_S == "×1.88"
# VI: the minimum trap, the fix, help
MO_INT_S = ABOUT(MO["interest"], -2)                       # "≈ $19,600"
PAID_MO_S = ABOUT(PAID_MO, -2)                             # "≈ $44,600"
assert (MO_INT_S, PAID_MO_S) == ("≈ $19,600", "≈ $44,600")
Y5_BAL_S, Y5_MIN_S = ABOUT(cardA_bal_y5, -2), ABOUT(min_y5)    # "≈ $4,900", "≈ $148" (month 60; it was $270)
assert (Y5_BAL_S, Y5_MIN_S) == ("≈ $4,900", "≈ $148")
FX_MONTHS_S = f"{FX['months']} MONTHS"                     # "47 MONTHS"
FX_SHARE = FX["interest"] / MO["interest"]                 # 0.43: "less than half the interest"
assert FX_MONTHS_S == "47 MONTHS" and FX_SHARE < 0.5
MO_INT_MARKS, PAID_MO_MARKS = MO["interest"] / MARK, PAID_MO / MARK          # 19.63 and 44.63 marks
DMP_S = f"{DMP_MONTHS}+ MONTHS"                            # "48+ MONTHS" ([FTC] "can take 48 months or more")
assert DMP_S == "48+ MONTHS"

# ---- the chapter titles (the J plates) and payoffs (the U plates, revealed at each chapter's end)
CHAPTERS = {1: ("I", "WHY DEBT COSTS SO MUCH", "THE NATION'S DEBT · THE CARD RATE · THE TAP"),
            2: ("II", "ONE HOUSEHOLD, FOUR DEBTS", "STEP ONE: THE LIST · AN EXAMPLE"),
            3: ("III", "THE RACE", "AVALANCHE VS SNOWBALL · MONTH BY MONTH"),
            4: ("IV", "WHAT RESEARCH SAYS", "SMALL WINS · 2012 · 2016"),
            5: ("V", "LOWER THE RATE?", "BALANCE TRANSFERS · CONSOLIDATION"),
            6: ("VI", "THE MINIMUM TRAP, AND YOUR PLAN", "21+ YEARS · HELP · FOUR STEPS")}
PAYOFF = {1: ("I · WHY DEBT COSTS SO MUCH", "CARD RATE " + APR_S[2026] + " · Q3 2026", "≈ 1.86% ADDED EVERY MONTH"),
          2: ("II · ONE HOUSEHOLD, FOUR DEBTS", TOTAL_S + " · MINIMUMS " + MIN_TOTAL_S, BUDGET_S + " FIXED: " + EXTRA1_S + " EXTRA"),
          3: ("III · THE RACE", "AVALANCHE: " + SAVE_S + " LESS INTEREST", "SNOWBALL: FIRST WIN " + GAP_FIRST_S + " SOONER"),
          4: ("IV · WHAT RESEARCH SAYS", "SMALL WINS: " + LINKED, "PICK THE ONE YOU'LL FINISH"),
          5: ("V · LOWER THE RATE?", "0% OFFER: " + BT_COST_S + " INSTEAD OF " + A_INT_S, "ONLY WITH THE CARDS KEPT AT $0"),
          6: ("VI · THE MINIMUM TRAP, AND YOUR PLAN", "MINIMUMS ONLY: " + MO_MONTHS_S, "ONE FIXED NUMBER: " + PLAN_MONTHS_S)}
assert PAYOFF[1][2].startswith(MONTHLY_S.split(" A ")[0])
DISCLAIMER = "Example household · our simulation · education, not financial advice · we don't recommend any lender, card or company"
LEGEND = ("HOW TO PAY OFF DEBT FAST · THE PUMP ROOM\n"
          "ONE MARK ON THE GLASS = $1,000 · AN EXAMPLE HOUSEHOLD, OUR SIMULATION · RATES FIXED, NO NEW SPENDING\n"
          "DRAWN FOR THIS VIDEO · FOR EDUCATION ONLY, NOT FINANCIAL ADVICE · WE DON'T RECOMMEND ANY LENDER, CARD OR COMPANY")

# ==================================================================== film-only checks (stage 2, 25 Dec 2026): chapters II-III
# Arithmetic on the model's own runs and figures above (no new source); every rounding asserted. Names never shadow a
# model name (simulate / card_min read the module globals).


def pay(sim, k, m):
    """what debt k received in month m (m >= 1) of a run: last month's balance + this month's interest - this month's
    balance (the model's own numbers; promo runs are not used here)"""
    b0 = sim["hist"][m - 1][k]
    return b0 * (1 + DEBTS[k][2] / 12) - sim["hist"][m][k]


def mins_due(sim, m):
    """the minimums due in month m (m >= 1) of a run, as simulate works them out (cards: card_min; loans: the fixed
    payment, never more than what is left)"""
    s_ = 0.0
    for k_, (_, _, apr_, kind_, pay_) in enumerate(DEBTS):
        b_ = sim["hist"][m - 1][k_]
        if b_ <= 0:
            continue
        it_ = b_ * apr_ / 12
        s_ += min(card_min(b_, it_) if kind_ == "card" else pay_, b_ + it_)
    return s_


assert all(abs(sum(pay(A, k, m) for k in range(4)) - BUDGET) < 0.01 for m in range(1, A["months"]))
assert all(abs(sum(pay(SN, k, m) for k in range(4)) - BUDGET) < 0.01 for m in range(1, SN["months"]))
# II, 2A: the list's columns (1F's form returns)
LIST_COLS = ("DEBT", "BALANCE", "RATE", "MINIMUM")
# II, 2B-2C: the four debts and the averages they sit near ([G19], Q3 2026, preliminary)
RATES = [d[2] * 100 for d in DEBTS]                        # 24, 18, 12, 7.5 (% a year)
AVG_RATES = {0: CARD_AVG * 100, 2: PL_AVG * 100, 3: CAR_AVG * 100}      # national card average; the Fed's loan averages
assert RATES == [24, 18, 12, 7.5] and abs(AVG_RATES[0] - 22.36) < 1e-9
AVG_CARD_S = "NATIONAL AVERAGE " + APR_S[2026]             # "NATIONAL AVERAGE 22.36%"
ABOVE_AVG_PTS = f"+{RATES[0] - AVG_RATES[0]:.2f} POINTS"    # "+1.64 POINTS" (Card A over the average)
assert ABOVE_AVG_PTS == "+1.64 POINTS"
PL_AVG_S, CAR_AVG_S = "FED AVERAGE " + PL_S, "FED AVERAGE " + CAR_S      # 11.9%, 7.54%
LOAN_AVG_NOTE = "24-MONTH PERSONAL LOAN · 60-MONTH NEW CAR LOAN · Q3 2026 (P)"
assert abs(RATES[2] - AVG_RATES[2]) < 0.2 and abs(RATES[3] - AVG_RATES[3]) < 0.1
# II, 2D: Card A's first minimum, worked out (the formula is OUR ASSUMPTION)
FLOOR_S = USD(FLOOR)                                       # "$35"
CARD_A_INT1_S, CARD_A_ONE1_S, CARD_A_MIN1_S = USD(CARD_A_INT1), USD(CARD_A_ONE1), USD(mins1[0])   # $180, $90, $270
assert (FLOOR_S, CARD_A_INT1_S, CARD_A_ONE1_S, CARD_A_MIN1_S) == ("$35", "$180", "$90", "$270")
CARD_A_INT_EQ = BAL0_S[0] + " × " + RATE_S[0] + " ÷ 12"    # "$9,000 × 24% ÷ 12"
CARD_A_ONE_EQ = "1% × " + BAL0_S[0]                        # "1% × $9,000"
CARD_A_SUM_EQ = CARD_A_INT1_S + " + " + CARD_A_ONE1_S + " = " + CARD_A_MIN1_S     # "$180 + $90 = $270"
assert BAL0[0] * DEBTS[0][2] / 12 == CARD_A_INT1 and PCT * BAL0[0] == CARD_A_ONE1 and CARD_A_INT1 + CARD_A_ONE1 > FLOOR
CARD_B_MIN1_S = MINS1_S[1]                                 # "$37.50" (Card B: $22.50 interest + $15)
assert abs(BAL0[1] * DEBTS[1][2] / 12 + PCT * BAL0[1] - 37.5) < 1e-9
# II, 2E: the pump: $25,000; the minimums ≈ $728; the fixed $1,000; the minimums fall month by month (avalanche run)
MINS_DUE_A = [mins_due(A, m) for m in range(1, A["months"] + 1)]   # month 1 .. 30
assert abs(MINS_DUE_A[0] - MIN_TOTAL) < 1e-9 and all(MINS_DUE_A[i + 1] <= MINS_DUE_A[i] + 1e-9 for i in range(29))
assert round(MINS_DUE_A[-1]) == 260 and max(MINS_DUE_A) < BUDGET
MIN_TOTAL_2S = USD(MIN_TOTAL, 2)                           # "$727.50"
EXTRA1_2S = USD(EXTRA1, 2)                                 # "$272.50"
assert (MIN_TOTAL_2S, EXTRA1_2S) == ("$727.50", "$272.50") and MIN_SUM_S.endswith(MIN_TOTAL_2S)
EXTRA_EQ = BUDGET_S + " − " + MIN_TOTAL_2S + " = " + EXTRA1_2S     # "$1,000 − $727.50 = $272.50"
DIAL_MAX, DIAL_STEP = 1_200, 200                           # the pump's dial: $0 .. $1,200 a month, labels every $200
assert BUDGET < DIAL_MAX and DIAL_MAX % DIAL_STEP == 0
# II, 2F: month one as flows on one width scale
FLOW_PX = 0.30                                             # world px of liquid width per $ a month ($1,000 = 300 px)
PAY1 = list(mins1) + [EXTRA1]                              # $270, $37.50, $160, $260 + the extra $272.50
assert abs(sum(PAY1) - BUDGET) < 1e-9
# III, 3A: the two orders (the model's AVAL / SNOW)
AVAL_POS = [AVAL.index(k) + 1 for k in range(4)]           # Card A 1, Card B 2, loan 3, car 4
SNOW_POS = [SNOW.index(k) + 1 for k in range(4)]           # Card B 1, loan 2, Card A 3, car 4
assert AVAL_POS == [1, 2, 3, 4] and SNOW_POS == [3, 1, 2, 4]
# III, 3B: the roll, in the snowball run: Card B is gone in month 5; from month 6 its payment goes to the loan
ROLL_M0, ROLL_M1 = 4, 6                                    # a month before, a month after
ROLL_B_PAY = pay(SN, 1, ROLL_M0)                           # Card B got ≈ $318 in month 4 (its minimum + the extra)
ROLL_L_PAY0, ROLL_L_PAY1 = pay(SN, 2, ROLL_M0), pay(SN, 2, ROLL_M1)       # the loan: $160 -> ≈ $483
assert PAID_S[1] == 5 and pay(SN, 1, ROLL_M1) == 0 and abs(ROLL_L_PAY0 - 160) < 1e-9
assert abs(ROLL_L_PAY1 - (ROLL_B_PAY + ROLL_L_PAY0)) < 6                 # Card B's payment moved on (Card A's minimum fell ≈ $5)
ROLL_B_S, ROLL_L0_S, ROLL_L1_S = ABOUT(ROLL_B_PAY), USD(ROLL_L_PAY0), ABOUT(ROLL_L_PAY1)
assert (ROLL_B_S, ROLL_L0_S, ROLL_L1_S) == ("≈ $318", "$160", "≈ $483")
ROLL_X = ROLL_L_PAY1 / ROLL_L_PAY0                         # the loan's payment ×3.0
assert abs(ROLL_X - 3.02) < 0.01
ROLL_X_S = f"×{ROLL_X:.1f}"                                # "×3.0"
# III, 3C / 3E: the dry months (PAID_A / PAID_S, stage 1); the month dial runs on the real balances (F.bal)
PAID_A_S = [f"MONTH {m}" for m in PAID_A]                  # MONTH 21 / 23 / 25 / 30 (Card A, Card B, loan, car)
PAID_S_S = [f"MONTH {m}" for m in PAID_S]                  # MONTH 26 / 5 / 14 / 31
assert sorted(PAID_A)[-1] == A["months"] and sorted(PAID_S)[-1] == SN["months"]
# III, 3D: twenty months with nothing crossed off (the avalanche's balances, month by month)
CROSSED_A = [sum(1 for b in A["hist"][m] if b <= 0) for m in range(A["months"] + 1)]
assert CROSSED_A[:FIRST_A] == [0] * FIRST_A and CROSSED_A[FIRST_A] == 1 and FIRST_A == 21
NONE_MONTHS_S = f"{FIRST_A - 1} MONTHS"                    # "20 MONTHS"
assert NONE_MONTHS_S == "20 MONTHS"
assert all(min(A["hist"][m]) > 100 for m in range(1, FIRST_A))      # every cell of 3D shows four non-empty columns
# III, 3E: the chart recorder: the snowball's extra interest so far (GAP_CUM, stage 1), month 0 .. 31, on $0 .. $600
GAP_TICKS = [0, 200, 400, 600]
assert max(GAP_CUM) < GAP_TICKS[-1] and len(GAP_CUM) == SN["months"] + 1
GAP_TICK_S = [USD(v) for v in GAP_TICKS]
# III, 3F: the final score
A_MONTHS_S, SN_MONTHS_S = f"{A['months']} MONTHS", f"{SN['months']} MONTHS"      # "30 MONTHS", "31 MONTHS"
MONTH_MORE_S = f"AND {SN['months'] - A['months']} MONTH"   # "AND 1 MONTH"
assert (A_MONTHS_S, SN_MONTHS_S, MONTH_MORE_S) == ("30 MONTHS", "31 MONTHS", "AND 1 MONTH")
INT_CAP = 5_500                                            # the interest cylinders' glass (5.5 marks)
assert SN["interest"] < INT_CAP and abs(A_INT_MARKS - 4.47) < 0.01 and abs(SN_INT_MARKS - 5.06) < 0.01
A_M20_LEFT = A["hist"][FIRST_A - 1][0]                     # 3D: Card A still owes $145 after month 20 (avalanche)
A_M20_LEFT_S = USD(A_M20_LEFT)
assert A_M20_LEFT_S == "$145" and A_M20_LEFT > 0
FIRST_EMPTY_S = ["FIRST EMPTY: " + FIRST_S_S, "FIRST EMPTY: " + FIRST_A_S]      # 1B's plates, paid off in 3F

# ==================================================================== film-only checks (stage 3, 25 Dec 2026): chapters IV-V
# Arithmetic on the model's own runs and figures above (no new source); every rounding asserted. Names never shadow a
# model name. Quotes and labels are the old spec's own words and dates (its docstring, [GM] [KT] [EXP] [CFPB] [APR] [FTC]).
# IV, 4A: Gal & McShane (2012): the paper's own words (GM_QUOTE, stage 1), as the Kellogg summary quotes them
SRC_GM_K = "KELLOGG SCHOOL OF MANAGEMENT SUMMARY · AUG 7, 2012"
GM_HL = ("closing debt accounts", "predicted successful debt elimination")     # highlighted on "Closing" / "predicted"
assert all(h_ in GM_QUOTE for h_ in GM_HL) and GM_QUOTE.startswith(GM_HL[0]) and GM_QUOTE.endswith(GM_HL[1])
# IV, 4B: Kettle, Trudel, Blanchard & Häubl (2016), described by Remi Trudel in HBR (Dec 27, 2016)
SRC_KT_H = "HARVARD BUSINESS REVIEW SUMMARY · DEC 27, 2016"
# IV, 4C: the caveat: correlational field data + lab experiments ([GM] [KT] as the old spec states them)
STUDY_KIND = "FIELD DATA + LAB STUDIES"
# IV, 4C-4D: the math does not change: the avalanche's saving in the example (SAVE_S, stage 1: ≈ $587)
SAVE_MORE_S = SAVE_S + " MORE"                             # "≈ $587 MORE" (the snowball's extra cost, the example)
SAVE_LESS_S = SAVE_S + " LESS"                             # "≈ $587 LESS"
assert (SAVE_MORE_S, SAVE_LESS_S) == ("≈ $587 MORE", "≈ $587 LESS")
# V, 5A: a balance transfer and its typical fee ([EXP]: "typically 3% to 5% of the amount being transferred")
# V, 5B: the example offer (ours: 0% for 15 months, 3% fee, 24% after) and the fee added to Card A's balance
BT_TERMS = [f"0% INTRO RATE, {BT_MONTHS} MONTHS", f"{BT_FEE * 100:g}% TRANSFER FEE", f"{DEBTS[0][2] * 100:g}% AFTER"]
assert BT_TERMS == ["0% INTRO RATE, 15 MONTHS", "3% TRANSFER FEE", "24% AFTER"]     # (not the voice's words: line 61)
FEE_EQ = f"{BT_FEE * 100:g}% × {BAL0_S[0]} = {FEE_S}"     # "3% × $9,000 = $270"
assert FEE_EQ == "3% × $9,000 = $270" and FEE == BAL0[0] * BT_FEE
BT_BAL0 = BT["hist"][0][0]                                 # Card A after the transfer: $9,270 (the fee added)
BT_BAL0_S = USD(BT_BAL0)
assert BT_BAL0 == BAL0[0] + FEE == 9_270 and BT_BAL0_S == "$9,270"
BT_PLUS_S = "+ " + FEE_S                                   # "+ $270"
BT_PROMO_S = f"{BT_MONTHS} MONTHS AT 0%"                   # the tap's timer
# V, 5C: the same plan (the avalanche order) with the offer: interest + the fee, months, Card A at month 15
BT_INT = BT["interest"]                                    # ≈ $2,303 of interest; + the $270 fee = BT_COST ≈ $2,573
assert abs(BT_INT + FEE - BT_COST) < 1e-9 and 2.5 < BT_COST / MARK < 2.6
BT_SAVE = A["interest"] - BT_COST
BT_SAVE_S = ABOUT(BT_SAVE, -2)                             # "≈ $1,900" (the old spec: "about one thousand nine hundred less")
assert BT_SAVE_S == "≈ $1,900"
BT_MONTHS_S = f"{BT['months']} MONTHS"                     # "28 MONTHS"
SOONER_S = f"{A['months'] - BT['months']} MONTHS SOONER"   # "2 MONTHS SOONER"
assert (BT_MONTHS_S, SOONER_S) == ("28 MONTHS", "2 MONTHS SOONER")
BT_A_HIST = [BT["hist"][m][0] for m in range(BT_MONTHS + 1)]       # Card A, months 0-15 of the offer (same plan)
assert BT_A_HIST[0] == BT_BAL0 and BT_A_HIST[-1] == BT_LEFT and all(BT_A_HIST[i + 1] < BT_A_HIST[i] for i in range(BT_MONTHS))
BT_END_S = f"MONTH {BT_MONTHS}: THE 0% ENDS"               # "MONTH 15: THE 0% ENDS"
# V, 5D: the trap: only the card minimum (1%, $35 floor) on the transferred card for the 15 months (the model's loop)
LONE_HIST = [BT_BAL0]
for _m in range(BT_MONTHS):
    LONE_HIST.append(LONE_HIST[-1] - max(FLOOR, LONE_HIST[-1] * PCT))
assert len(LONE_HIST) == BT_MONTHS + 1 and abs(LONE_HIST[-1] - lone) < 1e-9          # ≈ $7,973: ALMOST $8,000
LONE_MIN1 = max(FLOOR, BT_BAL0 * PCT)                      # month 1's minimum at 0%: 1% of $9,270 = $92.70
assert abs(LONE_MIN1 - 92.70) < 1e-9
BACK_S = "BACK TO " + RATE_S[0]                            # "BACK TO 24%"
MIN_ONLY_S = "MINIMUM ONLY: 1% OF THE BALANCE, AT LEAST " + FLOOR_S     # our assumption (the card minimum at 0%)
CFPB_BUY_Q = "“MAY GET DINGED WITH REGULAR INTEREST CHARGES RIGHT AWAY”"  # [CFPB] new purchases, its own words
CFPB_PAYOFF = "PAY OFF PROMOTIONAL BALANCES BEFORE THE PROMOTION ENDS"     # [CFPB], as the old spec states it
# V, 5E: the consolidation example: the two cards ($10,500) into one 24-month loan at the Fed's 11.9%
CONS_N = 24
assert abs(CONS * i_m / (1 - (1 + i_m) ** -CONS_N) - CONS_PMT) < 1e-9 and CONS == BAL0[0] + BAL0[1]
CONS_TERMS_S = CONS_S + " · " + f"{CONS_N} MONTHS" + " · " + PL_S        # "$10,500 · 24 MONTHS · 11.9%"
assert CONS_TERMS_S == "$10,500 · 24 MONTHS · 11.9%"
CONS_MARKS = CONS / MARK                                   # 10.5 marks: the loan tank (the two cards' ink)
assert CONS_MARKS == MARKS0[0] + MARKS0[1] == 10.5
RATE_CMP = [PL_AVG * 100, CARD_AVG * 100]                  # 11.9 vs 22.36 (% a year) on one scale
assert DOUBLE_S == f"×{RATE_CMP[1] / RATE_CMP[0]:.2f}" and 1.85 < RATE_CMP[1] / RATE_CMP[0] < 2.0
# V, 5F: compare the APR ([APR] Ask CFPB #733); the FTC's home-equity caution, in its own words
APR_EQ = "APR = RATE + FEES"
FTC_HOME_Q = "“YOU COULD LOSE YOUR HOME”"                  # [FTC] on a home equity loan, its own words
CARDS_ZERO_S = "CARDS KEPT AT $0"
# IV, 4A: about 6,000 people drawn as figures: ONE FIGURE = 100 PEOPLE (60 figures)
GM_FIG = 100
GM_FIGS = GM_N // GM_FIG
assert GM_FIGS * GM_FIG == GM_N and GM_FIGS == 60
GM_FIG_S = f"ONE FIGURE = {GM_FIG} PEOPLE"
# IV, 4E: finished: every tank empty
ZERO_S = USD(0)
assert ZERO_S == "$0" and A["total"][-1] == 0 and SN["total"][-1] == 0

# ==================================================================== film-only checks (stage 4, 25 Dec 2026): chapter VI and the finale
# Arithmetic on the model's own runs and figures above (no new source); every rounding asserted. Names never shadow a
# model name. Labels are the old spec's own words and dates ([REGZ] [FTC] [NFCC]).
# VI, 6A: the trap on ONE time scale (1A's two pipes + 1D's chart recorder): the balance left, all four debts, month by
# month, for the plan (A: a fixed $1,000, 30 months) and for minimums only (MO: 259 months)
CHART_MAX = TOTAL                                          # the chart's top line: $25,000 (both runs start there)
assert A["total"][0] == MO["total"][0] == CHART_MAX and A["total"][-1] == 0 and MO["total"][-1] == 0
assert len(A["total"]) == A["months"] + 1 == 31 and len(MO["total"]) == MO["months"] + 1 == 260
SAME_DEBTS_S = TOTAL_S + " · THE SAME FOUR DEBTS"          # the shared start of both traces (line 77)
# VI, 6B: why: Card A's minimum shrinks as its balance shrinks (minimums only). MO_MIN_A[m] = the minimum due on the
# balance left after month m (card_min of the model: interest + 1%, at least $35); m = 60 is five years in.
Y5_M = 60
MO_MIN_A = [card_min(MO["hist"][m][0], MO["hist"][m][0] * DEBTS[0][2] / 12) if MO["hist"][m][0] > 0 else 0.0
            for m in range(MO["months"] + 1)]
assert MO_MIN_A[0] == 270 and abs(MO_MIN_A[Y5_M] - min_y5) < 1e-9 and ABOUT(MO_MIN_A[Y5_M]) == Y5_MIN_S
assert all(MO_MIN_A[m + 1] <= MO_MIN_A[m] + 1e-9 for m in range(Y5_M))       # it only shrinks over the five years
assert abs(MO["hist"][Y5_M][0] - cardA_bal_y5) < 1e-9 and ABOUT(MO["hist"][Y5_M][0], -2) == Y5_BAL_S
Y5_LAB = f"AFTER {Y5_M} MONTHS"                            # "AFTER 60 MONTHS" (the voice: "five years in")
WAS_MIN_S = "WAS " + MINS1_S[0] + " IN MONTH 1"            # "WAS $270 IN MONTH 1"
WAS_BAL_S = "FROM " + BAL0_S[0]                            # "FROM $9,000"
CARD_A_DRY = MO["paid_off"]["Card A"]
assert CARD_A_DRY == MO["months"] == 259                   # Card A, minimums only: its last payment in month 259
CARD_A_DRY_S = f"CARD A RUNS DRY IN MONTH {CARD_A_DRY}"
MIN_CHART_MAX = 300.0                                      # 6B's chart: $0-$300 a month (Card A's minimum, months 0-60)
assert max(MO_MIN_A[:Y5_M + 1]) <= MIN_CHART_MAX
# VI, 6C: in total, minimums only: interest ≈ $19,600 on $25,000 borrowed, ≈ $44,600 in all (MO_INT_S, PAID_MO_S, stage 1);
# the fix: the first month's ≈ $728 kept every month (FX): 47 months, interest ≈ $8,500, less than half
FX_INT = FX["interest"]
FX_INT_S = ABOUT(FX_INT, -2)                               # "≈ $8,500" ($8,473)
assert FX_INT_S == "≈ $8,500" and FX_INT < 0.5 * MO["interest"] and abs(FX_SHARE - FX_INT / MO["interest"]) < 1e-12
FX_INT_MARKS = FX_INT / MARK                               # 8.47 marks beside the 19.63
assert 8.4 < FX_INT_MARKS < 8.5 and abs(PAID_MO_MARKS - (MARKS0[0] + MARKS0[1] + MARKS0[2] + MARKS0[3] + MO_INT_MARKS)) < 1e-9
assert abs(sum(FX["mins1"]) - MIN_TOTAL) < 0.01            # the fixed run pays month 1's minimums total, $727.50
MO_MINS_DUE = [mins_due(MO, m) for m in range(1, Y5_M + 2)]  # minimums only: the minimums due, months 1-61 (the dark needle)
assert abs(MO_MINS_DUE[0] - MIN_TOTAL) < 0.01 and MO_MINS_DUE[-1] < 0.3 * MIN_TOTAL
KEPT_S = "KEPT FROM MONTH 1"                               # what the locked needle shows (the voice: "the first month's")
# VI, 6D: the card statement with the minimum payment warning ([REGZ]): a RECREATION, grey rows, the box's words not shown
STATEMENT_NOTE = RECREATION + ": AN EXAMPLE STATEMENT, NO REAL CARD OR BANK · THE BOX'S OWN WORDS NOT SHOWN"
# VI, 6E: help ([NFCC] [FTC]): NFCC.ORG, one nonprofit network (plain type, no logo); the FTC's cautions as the old spec
# states them: non-profit status doesn't guarantee free; settlement companies can't collect fees before they settle a
# debt; you could be sued while waiting; forgiven debt may be taxable. A debt management plan (DMP): unsecured debts
# only, "can take 48 months or more".
NFCC_NOTE = "A US NETWORK OF NONPROFIT AGENCIES"
DMP_NOTE = "UNSECURED DEBTS ONLY"
CAUTIONS = ["NONPROFIT STATUS: NO GUARANTEE OF FREE", "SETTLEMENT FIRMS: NO FEE UNTIL A DEBT IS SETTLED",
            "SUED DURING THE WAIT: POSSIBLE", "FORGIVEN DEBT: POSSIBLY TAXABLE"]
# VI, 6F: the plan, four steps (general; the same for avalanche or snowball)
STEPS = [("THE LIST", "BALANCE · RATE · MINIMUM"), ("ONE FIXED NUMBER", "LOCKED, EVERY MONTH"),
         ("AIM THE EXTRA", "AVALANCHE / SNOWBALL"), ("ROLL IT ON", "A FREED PAYMENT MOVES ON")]
assert STEPS[0][1].split(" · ") == list(LIST_COLS[1:])
# the finale's closing line (not words of line 98)
CLOSE_1, CLOSE_2 = NOT_ADVICE, NO_RECO
