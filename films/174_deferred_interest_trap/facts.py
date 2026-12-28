"""174_deferred_interest_trap: every figure the film may say or show (NEW topic, verified 28 Dec 2026).

THE STORY: The US Consumer Financial Protection Bureau (CFPB) explains deferred interest with one example: a $400 TV
bought on a store card with "No interest if paid in full in 12 months". You pay $25 a month, so $300 in 12 months,
and $100 is still owed when the promotion ends. The card then charges the interest it had been recording since the
purchase date at the card's 25% rate: $65, so you owe $165. With a true 0% promotion you would owe $100. The tell,
says the CFPB, is the word "if". Bankrate's 2025 retail card study (110 cards, 21 Jul 2025) found retail credit cards
charge 30.14% APR on average (store-only cards 31.64%). Lesson: "if" means deferred interest; divide the price by one
month less than the promotion and pay that every month, or pick a true 0% offer.

SOURCES (both opened and read 28 Dec 2026; page texts saved in scratch 174/src/):
  1. CFPB blog, Gail Hillebrand, "How to understand special promotional financing offers on credit cards",
     JUN 08, 2017 (archived content; "Page last modified Jun. 25, 2026"):
     https://www.consumerfinance.gov/about-us/blog/how-understand-special-promotional-financing-offers-credit-cards/
       "How do you tell the difference between a zero interest and deferred, or "no" interest credit card offer?
       Look for the "if." Zero interest offers use language like "0% intro APR on purchases for 12 months."
       Deferred interest offers use language like "No interest if paid in full within 12 months.""
       "Deferred interest means that if you do not pay off the entire balance of the promotional purchase you've made
       on your card, then interest going back to the date of the purchase will be added on top of the remaining
       balance."
       The example table ("based on buying a $400 TV"; "just an example. An actual billing statement might be slightly
       different."): Promotional offer "0% for 12 months" / "No interest if paid in full in 12 months"; Purchase
       amount $400 / $400; What you pay off during the promotional period (assume payment of $25 per month) $300 /
       $300; Remaining principal balance after promo ends $100 / $100; Interest rate during the promotional period
       0% / 25%; Accrued interest during the first 12 months $0 / $65; Interest rate starting after the promotional
       period 25% / 25%; Amount you owe at the end of the promotional period $100 / $165.
       "you will owe $165 after the promotional period ends - $100 on the TV itself and another $65 in interest
       charges"; "the credit card company will charge you the $65 interest that had been accruing during the
       promotional period"; "Store credit cards normally carry a much higher rate than a typical bank credit card.";
       "figure out how much you will need to pay each month to pay off the promotional balance before the
       promotional period ends."
  2. Bankrate press release, "Average Retail Credit Card APR Remains Above 30%, Near a Record High",
     September 15, 2025:
     https://www.bankrate.com/press-releases/average-retail-credit-card-apr-remains-above-30-near-a-record-high/
       "Retail credit cards charge an average 30.14% APR this year, according to Bankrate's annual Retail Cards
       Study. That's down from 30.45% in 2024 but still the second-highest since Bankrate started tracking retail
       credit card interest rates in 2008." "Among store-only cards ... the average APR is 31.64%." "The average APR
       among cobranded cards is slightly lower at 28.65%." Methodology: "Bankrate surveyed 110 retail credit cards on
       July 21, 2025". The study page (https://www.bankrate.com/credit-cards/news/retail-store-credit-card-survey/,
       modified 26 Oct 2026) is still the 2025 study: no newer retail-card study exists to replace it.

  Leads checked:
   - $400 TV, 'no interest if paid in full in 12 months', 25%; $100 left -> $65 deferred interest, $165 owed (CFPB
     blog, 2017-06-08): CONFIRMED (1), word for word in the table. The $25 a month and the $300 also from (1).
   - average retail credit card APR 30.14% (store-only 31.64%) (Bankrate, 2025-09-15): CONFIRMED (2).
   - 'divide the price by one month less than the promo': the film's own rule of thumb (CFPB (1) says only to work out
     the monthly payment that clears the balance before the promotion ends); shown as arithmetic, not as a source.
"""
import math
from fractions import Fraction

# ------------------------------------------------------------------ sources
CFPB_NAME = "CFPB blog: How to understand special promotional financing offers on credit cards"
CFPB_AUTHOR = "Gail Hillebrand"
CFPB_URL = ("https://www.consumerfinance.gov/about-us/blog/"
            "how-understand-special-promotional-financing-offers-credit-cards/")
CFPB_PUB = "Jun 8, 2017"
BR_NAME = "Bankrate press release: Average Retail Credit Card APR Remains Above 30%, Near a Record High"
BR_URL = "https://www.bankrate.com/press-releases/average-retail-credit-card-apr-remains-above-30-near-a-record-high/"
BR_PUB = "Sep 15, 2025"
BR_SURVEYED = "Jul 21, 2025"

# ------------------------------------------------------------------ (1) the CFPB example
Y_CFPB = 2017
PRICE = 400                                  # "$400 TV" (1)
PROMO_MONTHS = 12                            # "No interest if paid in full in 12 months" (1)
APR = 25                                     # "Interest rate during the promotional period ... 25%" (1)
PAY_MONTH = 25                               # "assume payment of $25 per month" (1)
PAID = 300                                   # "What you pay off during the promotional period ... $300" (1)
LEFT = 100                                   # "Remaining principal balance after promo ends $100" (1)
INTEREST = 65                                # "Accrued interest during the first 12 months ... $65" (1)
OWE = 165                                    # "Amount you owe at the end of the promotional period ... $165" (1)
OWE_ZERO = 100                               # the same table, the 0% promotion: "$100" (1)
assert PAY_MONTH * PROMO_MONTHS == PAID                      # $25 x 12 = $300
assert PRICE - PAID == LEFT                                  # $400 - $300 = $100
assert LEFT + INTEREST == OWE                                # $100 + $65 = $165
assert OWE_ZERO == LEFT                                      # 0% promo: only the $100 left
# the CFPB's $65 re-checked: 25% a year on the balance owed before each $25 payment, month by month, from the
# purchase date (12 months, nothing charged until the end): 8.33 + 7.81 + ... + 2.60 = 65.625 -> "$65"
BAL_BEFORE = [PRICE - PAY_MONTH * k for k in range(PROMO_MONTHS)]          # 400, 375, ..., 125
MONTHLY = [Fraction(b) * Fraction(APR, 100) / 12 for b in BAL_BEFORE]
CUMUL = [sum(MONTHLY[: k + 1]) for k in range(PROMO_MONTHS)]
assert CUMUL[-1] == Fraction(525, 8) and math.floor(CUMUL[-1]) == INTEREST   # 65.625 -> 65
assert round(MONTHLY[0]) == 8                                # the blog: month one "roughly $8"
assert INTEREST * 100 // LEFT == 65                          # $65 on $100: 65% of what was left (not shown)

# ------------------------------------------------------------------ (2) Bankrate, 2025
RETAIL_APR = Fraction("30.14")               # average retail card APR, 110 cards, 21 Jul 2025 (2)
STORE_ONLY_APR = Fraction("31.64")           # store-only cards (2)
COBRAND_APR = Fraction("28.65")              # co-branded cards (2): description only
CARDS_SURVEYED = 110                         # (2)
Y_BR = 2025
assert RETAIL_APR > APR and STORE_ONLY_APR > RETAIL_APR > COBRAND_APR
assert RETAIL_APR - APR == Fraction("5.14")                  # 5.14 points above the example's 25% (not shown)

# ------------------------------------------------------------------ the rule of thumb (lesson)
TIP_MONTHS = PROMO_MONTHS - 1                # one month less than the promotion: 11
TIP_PAY = Fraction(math.ceil(Fraction(PRICE, TIP_MONTHS) * 100), 100)       # 400 / 11 = 36.3636.. -> $36.37
assert TIP_PAY == Fraction("36.37")
assert TIP_PAY * TIP_MONTHS >= PRICE > TIP_PAY * (TIP_MONTHS - 1)          # 11 x 36.37 = 400.07; 10 months not enough
assert TIP_PAY > PAY_MONTH                                   # more than the $25 that left $100 owed

# ------------------------------------------------------------------ the beads: 1 bead = $1 (true scale)
BEAD_USD = 1
SQUARE = 100                                 # a square of 10 x 10 beads = $100
N_SQUARES = PRICE // SQUARE                  # the TV: 4 squares of gold beads = 400 beads
assert N_SQUARES * SQUARE == PRICE
PAY_BEADS = PAY_MONTH // BEAD_USD            # 25 beads leave each month
LEFT_BEADS = LEFT // BEAD_USD                # 100 gold beads still there at the deadline = 1 full square
RED_BEADS = INTEREST // BEAD_USD             # 65 red beads = 6 rows of 10 + 5
assert PAY_BEADS * PROMO_MONTHS == PRICE - LEFT_BEADS and LEFT_BEADS == SQUARE
assert RED_BEADS == 6 * 10 + 5 and LEFT_BEADS + RED_BEADS == OWE
# under the frosted lid the red beads arrive month by month as the interest is recorded (illustrative pacing from the
# re-check above, whole beads only; no figure is shown): 8, 16, 23, 30, 36, 42, 47, 52, 56, 59, 63, 65
RED_BY_MONTH = [math.floor(c) for c in CUMUL]
assert RED_BY_MONTH == [8, 16, 23, 30, 36, 42, 47, 52, 56, 59, 63, 65] and RED_BY_MONTH[-1] == RED_BEADS
# the tip, in beads: 400 beads leave in 11 handfuls of about 36 (36.37 a month), all gone a month early
TIP_BY_MONTH = [min(PRICE, math.ceil(TIP_PAY * (k + 1))) for k in range(TIP_MONTHS)]
assert TIP_BY_MONTH[-1] == PRICE and TIP_BY_MONTH[-2] < PRICE


# ------------------------------------------------------------------ number formats
def usd(v, dec=0):
    v = float(v)
    return f"${v:,.{dec}f}"


def pct(v, dec=0):
    return f"{float(v):.{dec}f}%"


assert usd(PRICE) == "$400" and usd(TIP_PAY, 2) == "$36.37" and pct(RETAIL_APR, 2) == "30.14%"
DOT = " \u00b7 "
DIV = "\u00f7"

# ------------------------------------------------------------------ every string on screen
# A  the hook (frame 0) and the loop
A_NUM = usd(INTEREST)                                                      # $65
A_TXT = "OF INTEREST"
A_ON = f"ON A {usd(LEFT)} BALANCE?"
A_SRC = f"CFPB EXAMPLE{DOT}{Y_CFPB}"
A_KEY = f"1 BEAD = ${BEAD_USD}"
A_GOLD = f"{usd(LEFT)} LEFT"
A_RED = f"{usd(INTEREST)} INTEREST"
# B  the promise (line 2) and the tell (line 10): the store's promo card, words from (1)
B_PROMO = ["NO INTEREST", "if", "PAID IN FULL"]                           # "No interest if paid in full ..."
B_PROMO_SUB = f"IN {PROMO_MONTHS} MONTHS*"
B_FINE = "MEANS DEFERRED INTEREST"
B_TELL = "THE TELL"
B_IF = "if"
# C  the example (lines 3-4)
C_HEAD = "CFPB EXAMPLE"
C_SRC = f"US CONSUMER FINANCIAL PROTECTION BUREAU{DOT}{CFPB_PUB.upper()}"
C_TV = f"{usd(PRICE)} TV"
C_CARD = "STORE CARD"
C_TERMS = f"NO INTEREST IF PAID IN FULL IN {PROMO_MONTHS} MONTHS"
C_APR = f"{APR}%"
C_APR_TXT = "APR"
# D  the payments (lines 5-6)
D_PAY = f"{usd(PAY_MONTH)} EVERY MONTH"
D_MONTHS = [str(k) for k in range(1, PROMO_MONTHS + 1)]
D_PAID = f"{usd(PAID)} PAID"
D_LEFT = f"{usd(LEFT)} LEFT"
D_DEAD = "THE DEADLINE"
D_DEAD_SUB = f"MONTH {PROMO_MONTHS}"
# E  the reveal (lines 7-8)
E_LID = "INTEREST SINCE DAY ONE"
E_LID_SUB = f"{APR}% A YEAR, RECORDED, NOT CHARGED"
E_NUM = f"+{usd(INTEREST)}"
E_NUM_TXT = "DEFERRED INTEREST"
E_OWE = "YOU OWE"
E_OWE_NUM = usd(OWE)
E_OWE_SUB = f"{usd(LEFT)} + {usd(INTEREST)}"
E_SRC = f"CFPB{DOT}{CFPB_PUB.upper()}"
# F  Bankrate (line 9)
F_HEAD = "AVERAGE RETAIL CARD APR"
F_NUM = pct(RETAIL_APR, 2)                                                 # 30.14%
F_STORE = f"STORE-ONLY CARDS: {pct(STORE_ONLY_APR, 2)}"
F_EX = f"THE CFPB EXAMPLE: {APR}%"
F_SRC = f"BANKRATE{DOT}{CARDS_SURVEYED} CARDS{DOT}JUL {Y_BR}"
# G  the lesson (lines 11-12)
G_RULE = f"{PROMO_MONTHS} \u2212 1 = {TIP_MONTHS} MONTHS"
G_CALC = f"{usd(PRICE)} {DIV} {TIP_MONTHS}"
G_PAY = usd(TIP_PAY, 2)
G_PAY_TXT = "A MONTH"
G_DONE = f"PAID OFF IN {TIP_MONTHS} MONTHS"
G_ZERO = f"0% INTRO APR FOR {PROMO_MONTHS} MONTHS"
G_ZERO_OWE = f"OWE {usd(OWE_ZERO)}, NOT {usd(OWE)}"
G_ZERO_SUB = "TRUE 0%"
G_NOTE = "A RULE OF THUMB, NOT FINANCIAL ADVICE"
# fixed lines
SOURCES_TXT = f"SOURCES: CFPB (JUN 2017){DOT}BANKRATE (SEP 2025){DOT}SEE DESCRIPTION"
DISCLAIMER_TXT = f"FOR EDUCATION ONLY{DOT}NOT FINANCIAL ADVICE"

# every on-screen string that holds a digit, with its source or formula
FIGURES = {
    A_NUM: "(1) accrued interest $65",
    A_ON: "(1) remaining balance $100",
    A_SRC: "(1) 2017",
    A_KEY: "scale: 1 bead = $1",
    A_GOLD: "(1) $100 left (100 gold beads)",
    A_RED: "(1) $65 (65 red beads)",
    B_PROMO_SUB: "(1) 'No interest if paid in full in 12 months'",
    C_SRC: "(1) date",
    C_TV: "(1) $400 TV (400 gold beads)",
    C_TERMS: "(1) the deferred offer's wording, word for word",
    C_APR: "(1) 25% during the promotion",
    D_PAY: "(1) $25 per month",
    D_PAID: "(1) $300 = 12 x $25 (asserted)",
    D_LEFT: "(1) $100 = $400 - $300 (asserted)",
    D_DEAD_SUB: "(1) 12 months",
    E_LID_SUB: "(1) 25% during the promotion",
    E_NUM: "(1) $65",
    E_OWE_NUM: "(1) $165 = $100 + $65 (asserted)",
    E_OWE_SUB: "(1) $100 + $65",
    E_SRC: "(1) date",
    F_NUM: "(2) 30.14%, 110 cards, 21 Jul 2025",
    F_STORE: "(2) 31.64%",
    F_EX: "(1) 25%",
    F_SRC: "(2) 110 cards surveyed Jul 21, 2025",
    G_CALC: "rule of thumb: $400 / (12 - 1)",
    G_RULE: "12 - 1 = 11 months",
    G_PAY: "$400 / 11 = 36.36.. rounded up to the cent = $36.37 (asserted: 11 x 36.37 >= 400)",
    G_DONE: "11 months (asserted)",
    G_ZERO: "(1) '0% intro APR on purchases for 12 months'",
    G_ZERO_OWE: "(1) 0% promotion: owe $100; deferred: $165",
    SOURCES_TXT: "dates of (1) and (2)",
}
for _s in FIGURES:
    assert any(ch.isdigit() for ch in _s), _s
