"""138_lottery_cash_value: every figure the film may say or show (NEW topic, new research, verified 26 Dec 2026).

THE STORY: the Powerball drawing of Monday 7 Nov 2022 had an estimated (advertised) jackpot of $2.04 billion, the
largest lottery jackpot in U.S. history, with a cash value of $997.6 million. One ticket, sold in Los Angeles County,
California, won. The advertised jackpot is the annuity: 30 graduated payments over 29 years (one immediate payment and
29 annual payments, each 5% bigger than the last). The cash value is the money that must be in the jackpot prize pool on
the day of the drawing to fund that annuity (it is invested in securities; the interest is what grows it into the
advertised sum). The winner (named by the California Lottery on 14 Feb 2023) took the cash value, $997.6 million: less
than half (48.9%) of the headline. Both figures are before taxes. The top U.S. federal income tax rate is 37% (tax years
2023 and 2026 alike); if the whole sum were taxed at that rate, roughly $630 million would be left (997.6 x 0.63 =
628.5; federal only, before any deduction, and a ceiling: lower brackets are taxed less). The odds of winning the jackpot
are 1 in 292,201,338 per $2 play. Lesson: turn a big number into today's cash before you get excited.

PRIMARY SOURCES (all opened 26 Dec 2026 with curl, HTTP 200, unless noted):
  1. Powerball, draw result for Mon, Nov 7, 2022 ("Estimated Jackpot: $2.04 Billion  Cash Value: $997.6 Million",
     winning numbers 10 33 41 47 56, Powerball 10, jackpot winners: CA):
     https://www.powerball.com/draw-result?gc=powerball&date=2022-11-07
  2. California Lottery release "CA Lottery Announces Sole Winner of Record-Breaking $2.04 Billion Jackpot",
     Sacramento, 14 Feb 2023 (on powerball.com): "the only winner of the record-breaking $2.04 billion Powerball jackpot,
     which was hit with a single winning ticket sold in Los Angeles County"; "he had the choice to receive his winnings via
     the lump sum or 30 annual payments. Castro elected to take the cash value of his prize money, totaling $997.6
     million": https://www.powerball.com/ca-lottery-announces-sole-winner-of-record-breaking-2.04-billion-powerball-jackpot
  3. CBS News Los Angeles, "Edwin Castro announced as $2.04 billion Powerball jackpot winner" (updated 14 Feb 2023):
     "The overall jackpot was $2.04 billion, the largest lottery jackpot in U.S. history. Castro opted for the lump sum
     payment of $997.6 million."; "The odds of matching all five numbers and the Powerball number is 1 in 292.2 million":
     https://www.cbsnews.com/losangeles/news/edwin-castro-announced-as-2-04-billion-powerball-jackpot-winner/
  4. Powerball prize chart (undated page, accessed 26 Dec 2026): "Jackpot winners may choose to receive their prize as
     an annuity, paid in 30 graduated payments over 29 years, or a lump-sum payment."; "Grand Prize 1 in 292,201,338.00";
     "The odds presented here are based on a $2 play": https://www.powerball.com/powerball-prize-chart
  5. Powerball FAQs (undated page, accessed 26 Dec 2026): "A jackpot winner who selects the annuity will receive one
     immediate payment followed by 29 annual payments that increase by 5% each year. The cash value option, in general,
     is the amount of money required to be in the jackpot prize pool, on the day of the drawing, to fund the estimated
     jackpot annuity prize."; "Both advertised prize options are prior to federal and jurisdictional taxes."; "The
     annuity factor is made up of interest rates for securities purchased to fund prize payments.":
     https://www.powerball.com/faqs
  6. The Hill (WGHP, Nexstar; on Yahoo News), "Annuity or lump sum? Calculating how much a $1.9 billion Powerball win is
     worth", 7 Nov 2022 (the lead called it USA Today; the page's provider is The Hill): "30 payments over 29 years ...
     Each payment is supposed to be 5% larger than the last." (the same rule in Nov 2022):
     https://news.yahoo.com/annuity-lump-sum-calculating-much-174515536.html
  7. IRS news release IR-2025-103, 9 Oct 2025, tax year 2026 adjustments: "For tax year 2026, the top tax rate remains
     37% for individual single taxpayers with incomes greater than $640,600 ($768,700 for married couples filing
     jointly).": https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill
  8. IRS news release IR-2022-182, 18 Oct 2022, tax year 2023 adjustments (the year the prize was claimed): "For tax
     year 2023, the top tax rate remains 37%": https://www.irs.gov/newsroom/irs-provides-tax-inflation-adjustments-for-tax-year-2023
  9. Still the record (checked 26 Dec 2026): AP's list "A look at the 10 largest U.S. lottery jackpots ever won" (PBS
     NewsHour, 16 Dec 2025) puts "$2.04 billion, Powerball, Nov. 7, 2022" first:
     https://www.pbs.org/newshour/nation/a-look-at-the-10-largest-u-s-lottery-jackpots-ever-won ; the larger 2025-2026
     jackpots found were $1.817 billion (Powerball, 24 Dec 2025) and $1.04 billion (Powerball, 2026); powerball.com's
     home page on 26 Dec 2026 shows the next Powerball jackpot at $113 million, so no new record before the film airs.

Every number shown or spoken is a constant here with its source; anything computed is asserted. The *_TXT strings are
exactly what goes on screen, pinned to the constants. Importing this module re-runs every check (quietly; run it as a
script to print the figures). Currency: US dollars, nominal, before taxes unless said.

The film's world is THE DRAW STUDIO AFTER THE BROADCAST: a lottery-draw TV studio at night, a black velour starcloth
with fibre-optic twinkles, every cluster a glossy black set panel inside a ring of chasing marquee bulbs, the figures on
amber LED dot-matrix boards, white numbered balls in a clear acrylic drum. The key number is seen at TRUE SCALE: the 30
graduated payments stack into a $2.04B column, and the cash column beside it is drawn 48.9% as tall.
"""
from datetime import date

ACCESSED = date(2026, 12, 26)

# ---------------------------------------------------------------- the draw (source 1; confirmed by sources 2 and 3)
DRAW_URL = "https://www.powerball.com/draw-result?gc=powerball&date=2022-11-07"
DRAW_DATE = date(2022, 11, 7)
assert DRAW_DATE.weekday() == 0                  # a Monday ("Mon, Nov 7, 2022")
JACKPOT_B = 2.04                                 # US$ billion, estimated (advertised) jackpot = the annuity
CASH_M = 997.6                                   # US$ million, cash value
WHITE_BALLS = (10, 33, 41, 47, 56)
POWERBALL_NO = 10
WINNING_TICKETS = 1                              # "the only winner", "a single winning ticket" (source 2)
WIN_STATE = "CALIFORNIA"                         # sold in Los Angeles County (source 2); CA (source 1)
CLAIM_DATE = date(2023, 2, 14)                   # California Lottery names the winner (source 2)
TOOK = "CASH"                                    # "elected to take the cash value ... $997.6 million" (source 2)

# ---------------------------------------------------------------- the annuity (sources 4, 5; 2022: source 6)
N_PAYMENTS = 30
YEARS = 29
STEP = 0.05                                      # each payment 5% bigger than the last
assert N_PAYMENTS == YEARS + 1                   # one immediate payment + 29 annual payments
GROWTH = [(1 + STEP) ** k for k in range(N_PAYMENTS)]      # relative sizes of the 30 payments
LAST_OVER_FIRST = GROWTH[-1]
assert 4.11 < LAST_OVER_FIRST < 4.12             # the 30th payment is about 4.1 x the first (bars drawn so)
FIRST_PAY_M = JACKPOT_B * 1000 / sum(GROWTH)     # implied first payment, about $30.7M (NOT shown or spoken)
LAST_PAY_M = FIRST_PAY_M * LAST_OVER_FIRST       # implied last payment, about $126.4M (NOT shown or spoken)
assert 30.6 < FIRST_PAY_M < 30.8 and 126.3 < LAST_PAY_M < 126.5
assert abs(sum(FIRST_PAY_M * g for g in GROWTH) - JACKPOT_B * 1000) < 1e-6   # the 30 segments add up to the column

# ---------------------------------------------------------------- the cash value vs the headline (computed)
CASH_SHARE = CASH_M / (JACKPOT_B * 1000)         # 0.489: "less than half the headline"
assert 0.488 < CASH_SHARE < 0.490 and CASH_SHARE < 0.5
CASH_SHARE_PCT = round(CASH_SHARE * 100, 1)
assert CASH_SHARE_PCT == 48.9

# ---------------------------------------------------------------- federal tax (sources 7, 8)
IRS_URL = "https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill"
TOP_RATE_PCT = 37                                # top federal income tax rate, tax year 2026 (and 2023)
AFTER_TOP_M = CASH_M * (1 - TOP_RATE_PCT / 100)  # 628.5: if all of it were taxed at the top rate (federal only)
assert abs(AFTER_TOP_M - 628.488) < 1e-6
AFTER_TOP_ROUGH_M = 630                          # "roughly $630 million"
assert abs(AFTER_TOP_M - AFTER_TOP_ROUGH_M) < 2.0
TAX_AT_TOP_M = CASH_M * TOP_RATE_PCT / 100       # 369.1 (the red slice; not shown as a figure)
assert abs(TAX_AT_TOP_M + AFTER_TOP_M - CASH_M) < 1e-9
AFTER_SHARE = AFTER_TOP_M / (JACKPOT_B * 1000)   # 0.308 of the headline (the third column, to scale)
assert 0.30 < AFTER_SHARE < 0.31

# ---------------------------------------------------------------- the odds (source 4; source 3 rounds it to 292.2 million)
ODDS = 292_201_338                               # 1 in ..., per $2 play
assert round(ODDS / 1e6, 1) == 292.2
ODDS_SPOKEN_M = 292                              # spoken "one in two hundred ninety-two million"
assert int(ODDS / 1e6) == ODDS_SPOKEN_M

# ---------------------------------------------------------------- the schedule (meta only)
AIR = "Wed 6 Jan 2027 06:30 IST (Tue 5 Jan 2027, 8:00 pm ET)"

DOT = "\u00b7"
MINUS = "\u2212"
APPROX = "\u2248"
TIMES = "\u00d7"

# ---------------------------------------------------------------- what the film puts on screen
JACKPOT_NUM_TXT = f"${JACKPOT_B:.2f}"                                  # "$2.04"  (LED, over BILLION)
JACKPOT_TXT = f"${JACKPOT_B:.2f} BILLION"                               # "$2.04 BILLION"
JACKPOT_SHORT = f"${JACKPOT_B:.2f}B"                                    # "$2.04B"
CASH_NUM_TXT = f"${CASH_M:.1f}"                                         # "$997.6" (LED, over MILLION)
CASH_TXT = f"${CASH_M:.1f} MILLION"                                     # "$997.6 MILLION"
CASH_SHORT = f"${CASH_M:.1f}M"                                          # "$997.6M"
PAY_TXT = f"{N_PAYMENTS} PAYMENTS"                                      # "30 PAYMENTS"
YEARS_TXT = f"OVER {YEARS} YEARS"                                       # "OVER 29 YEARS"
STEP_TXT = f"+{int(STEP * 100)}%"                                       # "+5%"
SHARE_TXT = f"{CASH_SHARE_PCT:.1f}%"                                    # "48.9%"
RATE_TXT = f"{TOP_RATE_PCT}%"                                           # "37%"
AFTER_TXT = f"{APPROX} ${AFTER_TOP_ROUGH_M}M"                           # "≈ $630M"
AFTER_MATH_TXT = f"{CASH_M:.1f} {TIMES} (1 {MINUS} 0.{TOP_RATE_PCT}) = {AFTER_TOP_M:.1f}"   # "997.6 × (1 − 0.37) = 628.5"
ODDS_TXT = f"{ODDS:,}"                                                  # "292,201,338"
BALLS_TXT = [str(b) for b in WHITE_BALLS] + [str(POWERBALL_NO)]
SOURCES_TXT = "Sources: Powerball.com, California Lottery (2023), IRS (2025) \u00b7 see description"
DISCLAIMER_TXT = "For education only \u00b7 Not financial advice"

assert (JACKPOT_NUM_TXT, JACKPOT_TXT, JACKPOT_SHORT) == ("$2.04", "$2.04 BILLION", "$2.04B")
assert (CASH_NUM_TXT, CASH_TXT, CASH_SHORT) == ("$997.6", "$997.6 MILLION", "$997.6M")
assert (PAY_TXT, YEARS_TXT, STEP_TXT, SHARE_TXT, RATE_TXT) == ("30 PAYMENTS", "OVER 29 YEARS", "+5%", "48.9%", "37%")
assert AFTER_TXT == "\u2248 $630M" and AFTER_MATH_TXT == "997.6 \u00d7 (1 \u2212 0.37) = 628.5"
assert ODDS_TXT == "292,201,338" and BALLS_TXT == ["10", "33", "41", "47", "56", "10"]

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper() and not k.startswith("_") and not isinstance(v, list):
            print(f"{k:20s} {v}")
