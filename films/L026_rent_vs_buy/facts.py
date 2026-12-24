"""L026_rent_vs_buy: every figure the film may show or say.

REMAKE of L009_rent_vs_buy ("Rent vs Buy a Home: The Full Math Nobody Shows You"; owner order, 15 Dec 2026: no new
research; owner order for this film, 24 Dec 2026: OLD RESEARCH ONLY). The constants, the model functions (unchanged),
the derived numbers, the asserts and the source comments between the two ==== markers below are copied VERBATIM from
pipeline/specs/L009_rent_vs_buy.py (sources checked there on 2026-11-25); nothing is added there. Below the second
marker: film-only checks (on-screen rounded forms, the button unit, labels, dates as the old spec states them):
arithmetic on those same figures, every one asserted. Importing this module re-runs every assert (and prints the old
spec's two summary lines).

DATING (keep it honest, as the old spec did; the film airs Mon 4 Jan 2027): every figure is as of its own date.
  - the home price $421,900: the NAR median existing single-family price, OCTOBER 2026 (released Nov 12, 2026); the
    all-types median +0.4% from a year earlier (Oct 2025 -> Oct 2026)
  - the rent $2,243 a month: Zillow's typical single-family asking rent (ZORI), OCTOBER 2026 (released Nov 12, 2026),
    +3.2% in a year
  - the mortgage rate 7.28%: Freddie Mac PMMS 30-year fixed, NOV 19, 2026 (6.26% a year earlier; 6.48% on Jun 4, 2026)
  - property tax 0.9%: ATTOM's 2025 property tax analysis (released Apr 9, 2026)
  - insurance $2,564 a year: NerdWallet, early 2026 (report of Oct 2, 2026)
  - closing costs 2%-5%: Redfin (Apr 24, 2026); agent commission 5.46%: Clever Real Estate, 2026 edition (Oct 26, 2026)
  - Zillow's break-even (about 6 years nationally; Columbus 4.1, San Diego 23.3, SF / San Jose / New Orleans never):
    its release of JUN 4, 2026, its assumptions NOT given; Zillow's typical home value $364,812: OCTOBER 2026 (ZHVI,
    includes condos)
  - IRS Topics 409 (15%) and 701 ($250,000 / $500,000 exclusion)
ASSUMPTIONS (the old spec's, labelled as assumptions on screen): 20% down, 3% to buy, 6% to sell, repairs 1% of value
a year, prices / rent / costs +3% a year, investments 6% a year, 15% tax on investment gains when cashed out, the
buyers are a married couple (home gain tax-free up to $500,000), no mortgage-interest deduction, no renters insurance,
no PMI (20% down). The example is an EXAMPLE, not a forecast and not advice; no lender, agent or product is
recommended.

Old spec docstring (verbatim):

Long-form L009 (financing traps, USD): Rent vs buy, the full math.

Sources (checked 2026-11-25):
  [NAR] National Association of Realtors, "Existing-Home Sales Decreased 5.5% in October" (Nov 12, 2026):
        median existing single-family home price $421,900 in October 2026 (all types $416,700, up 0.4% from
        $414,900 a year earlier).
  [Z]   Zillow press release "A house doesn't have to mean a mortgage: Renting requires $14K less income than
        buying" (Nov 12, 2026, PR Newswire): typical US single-family rent $2,243/month in October 2026 (Zillow
        Observed Rent Index), up 3.2% from a year ago.
  [ZB]  Zillow press release "Rent or buy: How long it takes for buying a home to pay off in each metro"
        (Jun 4, 2026): typical buyer breaks even vs renting in "about six years nationally"; Columbus, OH 4.1 years;
        San Diego 23.3 years; San Francisco, San Jose and New Orleans: buying never surpasses renting within 30 years.
        Zillow's numeric assumptions are not given in the release.
  [ZV]  Zillow October 2026 market report release ("Newly pending listings fell 17% in October...", Nov 2026):
        typical US home value $364,812 (Zillow Home Value Index; includes condos).
  [FM]  Freddie Mac Primary Mortgage Market Survey (Nov 19, 2026): 30-year fixed averaged 7.28%; 6.26% a year
        earlier. Jun 4, 2026 release: 6.48%.
  [AT]  ATTOM 2025 property tax analysis (Apr 9, 2026): effective tax rate on US single-family homes 0.9%.
  [NW]  NerdWallet home insurance pricing report (Oct 2, 2026): typical US premium $2,564 a year in early 2026
        (dwelling coverage $300K-$500K, around a ~$410K typical rebuild cost).
  [RF]  Redfin, "What Are Closing Costs" (Apr 24, 2026): buyers usually pay 2%-5% of the purchase price.
  [CL]  Clever Real Estate, "True Cost of Selling a Home: 2026 Edition" (updated Oct 26, 2026): average agent
        commission 5.46% of the sale price.
  [IRS] IRS Topic 409 (most net capital gain taxed at no more than 15% for most individuals) and Topic 701
        (home-sale gain exclusion up to $250,000 single / $500,000 married filing jointly, 2-of-5-year tests).
Assumptions (ours, said on screen): 20% down, 3% buying costs (inside Redfin's range), 6% selling costs (agent fees
~5.5% plus other costs), maintenance 1% of value a year (rule of thumb), home prices, rent, tax, insurance and
repairs grow 3% a year, investments earn 6% a year, 15% tax on investment gains when cashed out, home gain
tax-free (within the IRS exclusion), no mortgage-interest deduction, no renters insurance, no PMI (20% down).
"""

# ==================================================================== VERBATIM from pipeline/specs/L009_rent_vs_buy.py (lines 31-176)
import json, os
from collections import Counter

# ---- sourced
PRICE = 421_900          # [NAR] Oct 2026 median existing single-family
PRICE_YOY = 0.004        # [NAR] all-types median, Oct 2026 vs Oct 2025
RENT = 2_243             # [Z] Oct 2026 typical single-family rent, $/month
RENT_YOY = 0.032         # [Z]
RATE = 0.0728            # [FM] Nov 19, 2026
RATE_YR_AGO = 0.0626     # [FM]
TAX_RATE = 0.009         # [AT]
INSURANCE = 2_564        # [NW] $/year
BUY_RANGE = (0.02, 0.05) # [RF]
COMMISSION = 0.0546      # [CL]
CGT = 0.15               # [IRS] Topic 409
EXCL_SINGLE, EXCL_JOINT = 250_000, 500_000   # [IRS] Topic 701
ZILLOW_BE, ZILLOW_COLUMBUS, ZILLOW_SD = 6, 4.1, 23.3   # [ZB]
ZHVI = 364_812          # [ZV] Zillow typical US home value (ZHVI, all homes incl. condos), Oct 2026
# ---- assumptions (labelled as such on screen)
DOWN, BUY_COST, SELL_COST, MAINT = 0.20, 0.03, 0.06, 0.01
GROWTH, RETURN = 0.03, 0.06     # home prices / rent / costs; investments
YEARS = 30
assert BUY_RANGE[0] <= BUY_COST <= BUY_RANGE[1] and SELL_COST > COMMISSION


def model(price=PRICE, rent=RENT, rate=RATE, g=GROWTH, r=RETURN, years=YEARS, rg=GROWTH, excl=EXCL_JOINT):
    """Monthly simulation (example buyers: a married couple, $500K home-sale exclusion). Whoever spends less each month invests the difference at r.
    Returns (payment, rows) with rows[y] = (owner $/mo in year y, rent $/mo, buyer net worth, renter net worth),
    net worth = what each would have if they cashed out at the end of year y (y=0: day one)."""
    loan = price * (1 - DOWN)
    i = rate / 12
    pmt = loan * i / (1 - (1 + i) ** -360)
    mr = (1 + r) ** (1 / 12) - 1
    renter = basis_r = price * (DOWN + BUY_COST)
    buyer_pf = basis_b = 0.0
    bal = loan
    rows = [(0, 0, price * (1 - SELL_COST) - loan, renter)]
    for y in range(1, years + 1):
        v0 = price * (1 + g) ** (y - 1)
        rent_m = rent * (1 + rg) ** (y - 1)   # rent growth stays 3% when only home prices change
        own_m = (pmt if y <= 30 else 0) + (TAX_RATE * v0 + INSURANCE * (1 + g) ** (y - 1) + MAINT * v0) / 12
        for _ in range(12):
            if y <= 30:
                bal = bal * (1 + i) - pmt
            renter *= 1 + mr
            buyer_pf *= 1 + mr
            if own_m > rent_m:
                renter += own_m - rent_m; basis_r += own_m - rent_m
            else:
                buyer_pf += rent_m - own_m; basis_b += rent_m - own_m
        v = price * (1 + g) ** y
        home_gain = v * (1 - SELL_COST) - price * (1 + BUY_COST)
        b_nw = (v * (1 - SELL_COST) - max(bal, 0) + buyer_pf - CGT * (buyer_pf - basis_b)
                - CGT * max(0.0, home_gain - excl))   # [IRS 701] gain above the exclusion is taxed (married: $500K)
        r_nw = renter - CGT * (renter - basis_r)
        rows.append((own_m, rent_m, b_nw, r_nw))
    return pmt, rows


def breakeven(**kw):
    _, rows = model(**kw)
    return next((y for y in range(1, len(rows)) if rows[y][2] >= rows[y][3]), None)


# ---- base case: every spoken number asserted
pmt, ROWS = model()
down = PRICE * DOWN
loan = PRICE - down
closing = PRICE * BUY_COST
cash = down + closing
tax_m = PRICE * TAX_RATE / 12
ins_m = INSURANCE / 12
maint_m = PRICE * MAINT / 12
own_m = pmt + tax_m + ins_m + maint_m
gap_m = own_m - RENT
# year-one interest vs principal
bal, int_y1 = loan, 0.0
for _ in range(12):
    it = bal * RATE / 12; int_y1 += it; bal = bal + it - pmt
prin_y1 = loan - bal
paid_y1 = 12 * pmt
lost_return_y1 = cash * RETURN
gone_m = (int_y1 + PRICE * TAX_RATE + INSURANCE + PRICE * MAINT + lost_return_y1) / 12
apprec_y1 = PRICE * GROWTH
net_gone_m = gone_m - apprec_y1 / 12
value_5 = PRICE * (1 + GROWTH) ** 5
sell_5 = value_5 * SELL_COST
fees_5 = closing + sell_5
ratio = PRICE / (12 * RENT)
BE = breakeven()
gap = {y: ROWS[y][3] - ROWS[y][2] for y in (1, 5, 10, 15, 20, 30)}   # renter minus buyer

assert abs(pmt - 2_309.35) < 0.01                 # "two thousand three hundred nine dollars"
assert down == 84_380 and loan == 337_520         # "about eighty-four thousand" / "three hundred thirty-seven and a half thousand"
assert round(closing) == 12_657                   # "almost thirteen thousand"
assert round(cash) == 97_037                      # "about ninety-seven thousand"
assert abs(tax_m - 316.4) < 0.1                   # "about three hundred sixteen"
assert abs(ins_m - 213.7) < 0.1                   # "about two hundred fourteen"
assert abs(maint_m - 351.6) < 0.1                 # "about three hundred fifty"
assert 3_190 < own_m < 3_192                      # "about three thousand one hundred ninety"
assert 945 < gap_m < 950                          # "about nine hundred fifty more"
assert 27_700 < paid_y1 < 27_750                  # "about twenty-seven thousand seven hundred"
assert 24_400 < int_y1 < 24_500                   # "about twenty-four and a half thousand" (24,465)
assert 3_200 < prin_y1 < 3_300                    # "only about three thousand two hundred"
assert 0.11 < prin_y1 / paid_y1 < 0.12            # donut: ~12% principal
assert 5_800 < lost_return_y1 < 5_850             # "about five thousand eight hundred"
assert 3_390 < gone_m < 3_420                     # "about three thousand four hundred a month"
assert apprec_y1 == 12_657                        # "about twelve thousand seven hundred"
assert 1_050 < apprec_y1 / 12 < 1_060             # "about a thousand fifty-five a month"
assert 2_340 < net_gone_m < 2_360                 # "about two thousand three hundred fifty"
assert 488_500 < value_5 < 489_500                # "about four hundred eighty-nine thousand"
assert 29_000 < sell_5 < 29_500                   # "about twenty-nine thousand"
assert 41_500 < fees_5 < 42_500                   # "about forty-two thousand"
assert 15.6 < ratio < 15.75                       # "about fifteen point seven"
assert 26_900 < 12 * RENT < 27_000                # "about twenty-seven thousand" a year of rent
assert BE == 21 and 0 < gap[20] < 0.002 * ROWS[20][3]   # lines cross between year 20 and 21: "around year twenty"
assert 42_000 < gap[5] < 44_000                   # "about forty-three thousand dollars ahead"
assert 40_000 < gap[10] < 42_000                  # "about forty-one thousand"
assert 125_500 < -gap[30] < 126_500               # buyer "ahead by about a hundred and twenty-six thousand"
assert ROWS[0][3] > ROWS[0][2]                    # renter starts ahead
assert gap[5] > gap[10] > gap[15] > gap[20] > 0      # "the gap slowly shrinks" (after year 5)
assert ROWS[20][0] < ROWS[20][1]                  # by year 20 rent > owner's monthly cost
# home gain at break-even is within the married exclusion (single: partly taxable, see description)
gain_21 = PRICE * (1 + GROWTH) ** 21 * (1 - SELL_COST) - PRICE - closing
assert EXCL_SINGLE < gain_21 < EXCL_JOINT
GAIN = lambda y: PRICE * (1 + GROWTH) ** y * (1 - SELL_COST) - PRICE * (1 + BUY_COST)
Y_SINGLE = next(y for y in range(1, 31) if GAIN(y) > EXCL_SINGLE)
Y_JOINT = next(y for y in range(1, 31) if GAIN(y) > EXCL_JOINT)
BE_SINGLE = breakeven(excl=EXCL_SINGLE)
assert Y_SINGLE == 19 and Y_JOINT == 29          # single passes the limit "around year nineteen"; married "almost the end"
assert BE_SINGLE == BE + 1                        # single owner breaks even "about a year later"
BE_ZHVI = breakeven(price=ZHVI)
assert BE_ZHVI == 9                               # Zillow's typical value in our model: "about nine years"
assert ZHVI < PRICE

# ---- sensitivity: change one number, keep everything else
SENS_RATIO = {x: breakeven(price=12 * RENT * x) for x in (10, 12, 14, 18)}
assert SENS_RATIO == {10: 3, 12: 5, 14: 10, 18: None}      # "about three / five / ten / not within thirty"
S_RATE6 = breakeven(rate=0.06)
S_G4, S_G2 = breakeven(g=0.04), breakeven(g=0.02)
S_R5, S_R7 = breakeven(r=0.05), breakeven(r=0.07)
print('sens', (S_RATE6, S_G4, S_G2, S_R5, S_R7))
assert (S_RATE6, S_G4, S_G2, S_R5, S_R7) == (9, 10, 30, 14, None)
assert breakeven(price=12 * RENT * 18, years=60) is None and breakeven(r=0.07, years=60) is None
print(f"pmt {pmt:,.2f} own {own_m:,.0f} gap {gap_m:,.0f} | int1 {int_y1:,.0f} prin1 {prin_y1:,.0f} | gone {gone_m:,.0f} "
      f"net {net_gone_m:,.0f} | fees5 {fees_5:,.0f} | ratio {ratio:.2f} | BE {BE} | gaps {gap}")
# ==================================================================== end of the verbatim block

# ==================================================================== copied from the old spec's script part (lines 395-396, 406-418)
# (its other asserts check the old scene list itself: word counts, visual types, the old chapter loops; not applicable)
assert SENS_RATIO[12] == 5 and BE in (20, 21)      # hook: "five years ... or twenty" (ratio 12 vs our base case)
SOURCES = [
    "National Association of Realtors, Existing-Home Sales Decreased 5.5% in October (Nov 12, 2026): https://www.nar.realtor/newsroom/existing-home-sales-decreased-5-5-percent-october-nar-report",
    "Zillow, A house doesn't have to mean a mortgage: Renting requires $14K less income than buying (Nov 12, 2026; typical single-family rent, Zillow Observed Rent Index): https://s25.q4cdn.com/975009107/files/doc_news/A-house-doesnt-have-to-mean-a-mortgage-Renting-requires-14K-less-income-than-buying-2026.pdf",
    "Zillow, Rent or buy: How long it takes for buying a home to pay off in each metro (Jun 4, 2026): https://zillow.mediaroom.com/2026-06-04-Rent-or-buy-How-long-it-takes-for-buying-a-home-to-pay-off-in-each-metro",
    "Zillow, Newly pending listings fell 17% in October (Nov 2026; typical home value, ZHVI): https://s25.q4cdn.com/975009107/files/doc_news/Newly-pending-listings-fell-17-in-October-the-biggest-year-over-year-drop-since-2023-2026.pdf",
    "Freddie Mac, Primary Mortgage Market Survey (Nov 19, 2026 and Jun 4, 2026): https://www.freddiemac.com/pmms",
    "ATTOM, 2025 property tax analysis (Apr 9, 2026): https://www.attomdata.com/news/market-trends/home-sales-prices/2025-annual-tax-report",
    "NerdWallet, Home insurance pricing report 2026 (Oct 2, 2026): https://www.nerdwallet.com/insurance/homeowners/home-insurance-pricing-report-2026",
    "Redfin, What are closing costs (Apr 24, 2026): https://www.redfin.com/blog/closing-costs-when-buying-a-home/",
    "Clever Real Estate, True cost of selling a home: 2026 edition (Oct 26, 2026): https://listwithclever.com/research/how-much-does-it-cost-to-sell-a-house/",
    "IRS Topic 409, Capital gains and losses: https://www.irs.gov/taxtopics/tc409",
    "IRS Topic 701, Sale of your home: https://www.irs.gov/taxtopics/tc701",
]

# ==================================================================== film-only checks (stage 1, 24 Dec 2026)
# Everything below is arithmetic on the figures above, rounded for the screen; every rounding is asserted.


def USD(v, d=0):
    """dollars for the screen: USD(421900) -> '$421,900'"""
    return f"${v:,.{d}f}"


def K(v, d=0):
    """$ thousands: K(42003) -> '$42K', K(337520, 1) -> '$337.5K'"""
    return f"${v / 1e3:,.{d}f}K"


def PCT(v, d=1):
    return f"{v * 100:.{d}f}%"


# ---- the film's unit: ONE BUTTON = $1,000 (a sewing button on the quilt; the renter's buttons are INDIGO, the buyer's
# TERRACOTTA; a MISSING button, an empty ring of thread holes, is money gone for good)
BUTTON = 1_000
UNIT = "ONE BUTTON = $1,000"
def buttons(v):
    return v / BUTTON
CASH_BTN = buttons(cash)                              # 97.04 buttons on day one
DOWN_BTN, CLOSE_BTN = buttons(down), buttons(closing) # 84.38 + 12.66
assert round(CASH_BTN, 1) == 97.0 and abs(DOWN_BTN + CLOSE_BTN - CASH_BTN) < 1e-9

# ---- dated source labels (on screen with every figure)
SRC_NAR = "NATIONAL ASSOCIATION OF REALTORS · OCT 2026 · MEDIAN EXISTING SINGLE-FAMILY"
SRC_NAR_S = "NAR · OCTOBER 2026"
SRC_Z = "ZILLOW OBSERVED RENT INDEX · OCT 2026 · TYPICAL SINGLE-FAMILY ASKING RENT"
SRC_Z_S = "ZILLOW · OCTOBER 2026"
SRC_FM = "FREDDIE MAC PRIMARY MORTGAGE MARKET SURVEY · 30-YEAR FIXED"
D_FM = "NOV 19, 2026"
SRC_AT = "ATTOM · 2025 PROPERTY TAX ANALYSIS · APR 9, 2026"
SRC_NW = "NERDWALLET · HOME INSURANCE PRICING REPORT · EARLY 2026"
SRC_RF = "REDFIN · WHAT ARE CLOSING COSTS · APR 24, 2026"
SRC_CL = "CLEVER REAL ESTATE · TRUE COST OF SELLING A HOME · 2026 EDITION"
SRC_ZB = "ZILLOW · RENT OR BUY · JUN 4, 2026 · ITS ASSUMPTIONS ARE NOT GIVEN"
SRC_ZV = "ZILLOW HOME VALUE INDEX · OCT 2026 · INCLUDES CONDOS"
SRC_IRS = "IRS TOPIC 409 (15%) · TOPIC 701 ($250,000 SINGLE / $500,000 MARRIED)"
MODEL_NOTE = "THIS FILM'S MODEL · ASSUMPTIONS ON SCREEN · AN EXAMPLE, NOT A FORECAST"

# ---- the assumptions, as the screen labels them (the old spec's list)
ASSUME = {"down": "20% DOWN", "buy": "3% TO BUY", "sell": "6% TO SELL", "maint": "REPAIRS 1% OF VALUE A YEAR",
          "growth": "PRICES, RENT, COSTS +3% A YEAR", "ret": "INVESTMENTS EARN 6% A YEAR",
          "cgt": "15% TAX ON INVESTMENT GAINS", "excl": "MARRIED COUPLE: HOME GAIN TAX-FREE TO $500,000",
          "nodeduct": "NO MORTGAGE-INTEREST DEDUCTION", "nopmi": "NO PMI (20% DOWN)", "norins": "NO RENTERS INSURANCE"}
assert (DOWN, BUY_COST, SELL_COST, MAINT, GROWTH, RETURN, CGT, EXCL_JOINT) == (0.20, 0.03, 0.06, 0.01, 0.03, 0.06, 0.15, 500_000)
ASSUMED = "ASSUMPTION"

# ---- chapter 1 (I · TWO HOMES, ONE STREET): the hook, the two households, the house, the rent, the loan, day one
HOOK_Q = ("5 YEARS", "OR 20?")                       # frame 0: years for buying to beat renting
HOOK_KICK = "UNTIL BUYING BEATS RENTING"
HOOK_SUB = "SAME RENT · DIFFERENT PRICE"
BE_LOW, BE_BASE = SENS_RATIO[12], BE                  # 5 (price = 12 years of rent), the base case (lines cross 20 -> 21)
assert BE_LOW == 5 and BE_BASE == 21 and 0 < gap[20] < 1_000   # "about twenty": the renter is still $514 ahead at 20
BE_LOW_S, BE_BASE_S = "≈ 5 YEARS", "≈ 20 YEARS"
PRICE_LOW = 12 * RENT * 12                            # the hook's cheaper price: 12 years of the same rent
assert PRICE_LOW == 322_992 and breakeven(price=PRICE_LOW) == 5
PRICE_LOW_S = USD(PRICE_LOW)                          # "$322,992" (12 x a year of rent)
RATIO_LOW_S, RATIO_S = "12 × A YEAR'S RENT", f"{ratio:.1f} × A YEAR'S RENT"
assert RATIO_S == "15.7 × A YEAR'S RENT"
PRICE_S = USD(PRICE)                                  # "$421,900"
RENT_S = USD(RENT)                                    # "$2,243"
RENT_YOY_S = f"+{RENT_YOY * 100:.1f}% IN A YEAR"      # "+3.2% IN A YEAR"
PRICE_YOY_S = f"+{PRICE_YOY * 100:.1f}%"              # "+0.4%" (all types, Oct 2025 -> Oct 2026)
assert (PRICE_S, RENT_S, RENT_YOY_S, PRICE_YOY_S) == ("$421,900", "$2,243", "+3.2% IN A YEAR", "+0.4%")
DOWN_S, LOAN_S = USD(down), USD(loan)                 # "$84,380", "$337,520"
assert (DOWN_S, LOAN_S) == ("$84,380", "$337,520")
assert 83_500 < down < 85_000 and 337_000 < loan < 338_000   # "about eighty-four thousand", "three hundred thirty-seven and a half thousand"
RATE_S, RATE_YR_AGO_S = f"{RATE * 100:.2f}%", f"{RATE_YR_AGO * 100:.2f}%"   # "7.28%", "6.26%"
assert (RATE_S, RATE_YR_AGO_S) == ("7.28%", "6.26%")
D_RATE_YR_AGO = "NOV 2025"
CLOSE_S = USD(closing)                                # "$12,657" (3%: "almost thirteen thousand")
assert CLOSE_S == "$12,657" and 12_500 < closing < 13_000
CLOSE_RANGE_S = f"{BUY_RANGE[0]:.0%}–{BUY_RANGE[1]:.0%}"   # "2%–5%" (Redfin: buyers usually pay)
assert CLOSE_RANGE_S == "2%–5%"
CASH_S = USD(cash)                                    # "$97,037" ("about ninety-seven thousand dollars in cash")
assert CASH_S == "$97,037" and 96_500 < cash < 97_500
CASH_K = K(cash)                                      # "$97K"
assert CASH_K == "$97K"
YEARS_S = "30 YEARS"
EXAMPLE = "AN EXAMPLE"
RENTER, BUYER = "THE RENTER", "THE BUYER"

# ---- chapter 2 (II · THE MONTHLY BILL, year one)
PMT_S = USD(pmt)                                      # "$2,309" (spoken: two thousand three hundred nine)
TAX_M_S, INS_M_S, MAINT_M_S = USD(tax_m), USD(ins_m), USD(maint_m)    # "$316", "$214", "$352"
OWN_M_S, GAP_M_S = USD(own_m), USD(gap_m)             # "$3,191", "$948"
assert (PMT_S, TAX_M_S, INS_M_S, MAINT_M_S, OWN_M_S, GAP_M_S) == ("$2,309", "$316", "$214", "$352", "$3,191", "$948")
assert abs(maint_m - 350) < 5                         # the voice: "about three hundred fifty"
INS_S = USD(INSURANCE) + " A YEAR"                    # "$2,564 A YEAR"
TAX_RATE_S, MAINT_RATE_S = f"{TAX_RATE * 100:.1f}%", f"{MAINT * 100:.0f}%"   # "0.9%", "1%"
BILL = [("MORTGAGE", "PRINCIPAL + INTEREST", pmt), ("PROPERTY TAX", "0.9% A YEAR", tax_m),
        ("INSURANCE", "$2,564 A YEAR", ins_m), ("REPAIRS", "1% A YEAR · RULE OF THUMB", maint_m)]
assert abs(sum(v for _, _, v in BILL) - own_m) < 1e-6

# ---- chapter 3 (III · GONE OR KEPT, year one)
PAID_Y1_S, INT_Y1_S, PRIN_Y1_S = USD(paid_y1), USD(int_y1), USD(prin_y1)   # "$27,712", "$24,465", "$3,248"
assert (PAID_Y1_S, INT_Y1_S, PRIN_Y1_S) == ("$27,712", "$24,465", "$3,248")
PRIN_SHARE_S = f"≈ {prin_y1 / paid_y1:.0%}"           # "≈ 12%" of the payments pays down the loan
assert PRIN_SHARE_S == "≈ 12%"
LOST_S = USD(lost_return_y1)                          # "$5,822" ($97,037 × 6%)
GONE_M_S, NET_GONE_M_S = USD(gone_m), USD(net_gone_m) # "$3,406", "$2,351"
APPREC_S, APPREC_M_S = USD(apprec_y1), USD(apprec_y1 / 12)   # "$12,657", "$1,055"
assert (LOST_S, GONE_M_S, NET_GONE_M_S, APPREC_S, APPREC_M_S) == ("$5,822", "$3,406", "$2,351", "$12,657", "$1,055")


def amort(loan_=loan, rate_=RATE, n=360):
    """Month by month: (interest, principal) of each fixed payment (the same loan and payment as model())."""
    i_ = rate_ / 12
    p_ = loan_ * i_ / (1 - (1 + i_) ** -n)
    b_, out = loan_, []
    for _ in range(n):
        it_ = b_ * i_
        out.append((it_, p_ - it_))
        b_ -= p_ - it_
    return out


AMORT = amort()
assert abs(sum(a for a, _ in AMORT[:12]) - int_y1) < 1e-6 and abs(sum(b for _, b in AMORT[:12]) - prin_y1) < 1e-6
assert abs(sum(b for _, b in AMORT) - loan) < 1e-3        # 360 payments pay the loan off
CROSS_MONTH = next(m for m, (a, b) in enumerate(AMORT) if b > a) + 1   # first payment that is more principal than interest
assert CROSS_MONTH == 247 and (CROSS_MONTH - 1) // 12 + 1 == 21   # year 21, month 7 (drawn in the 360-month quilt, not said)

# ---- chapter 4 (IV · IN AND OUT: the fees)
COMMISSION_S = f"{COMMISSION * 100:.2f}%"             # "5.46%" ("about five and a half percent")
VALUE_5_S, SELL_5_S, FEES_5_S = K(value_5), K(sell_5), K(fees_5)   # "$489K", "$29K", "$42K"
assert (COMMISSION_S, VALUE_5_S, SELL_5_S, FEES_5_S) == ("5.46%", "$489K", "$29K", "$42K")
CLOSE_K = K(closing)                                  # "$13K" ("the thirteen thousand to buy")
assert CLOSE_K == "$13K"

# ---- chapter 5 (V · THIRTY YEARS)
NW = {y: (ROWS[y][2], ROWS[y][3]) for y in range(0, YEARS + 1)}    # (buyer, renter) net worth if both cashed out
GAP5_S, GAP10_S, GAP30_S = K(gap[5]), K(gap[10]), K(-gap[30])     # "$43K" renter ahead, "$41K", "$126K" buyer ahead
assert (GAP5_S, GAP10_S, GAP30_S) == ("$43K", "$41K", "$126K")
CROSS_S = "≈ YEAR 20"                                 # the lines cross between year 20 and 21 (BE == 21)
assert ROWS[20][3] > ROWS[20][2] and ROWS[21][2] > ROWS[21][3]
Y_SINGLE_S, BE_SINGLE_S = f"YEAR {Y_SINGLE}", f"YEAR {BE_SINGLE}"  # "YEAR 19", "YEAR 22"
assert (Y_SINGLE_S, BE_SINGLE_S) == ("YEAR 19", "YEAR 22")
NW30_B_S, NW30_R_S = f"${ROWS[30][2] / 1e6:.2f}M", f"${ROWS[30][3] / 1e6:.2f}M"   # "$1.03M", "$0.91M" (screen only)
assert (NW30_B_S, NW30_R_S) == ("$1.03M", "$0.91M")

# ---- chapter 6 (VI · CHANGE ONE NUMBER) and the checks
RATIO_V = f"{ratio:.1f}"                              # "15.7"
YEAR_RENT_S = USD(12 * RENT)                          # "$26,916" ("about twenty-seven thousand")
assert (RATIO_V, YEAR_RENT_S) == ("15.7", "$26,916")
SENS_S = {10: "≈ 3 YEARS", 12: "≈ 5 YEARS", 14: "≈ 10 YEARS", 18: "NOT WITHIN 30 YEARS"}
assert all((SENS_RATIO[x] is None) == (x == 18) for x in SENS_S) and SENS_RATIO[10] == 3 and SENS_RATIO[14] == 10
ZILLOW_S = {"US": "≈ 6 YEARS", "COLUMBUS, OH": "4.1 YEARS", "SAN DIEGO": "23.3 YEARS",
            "SAN FRANCISCO · SAN JOSE · NEW ORLEANS": "NEVER WITHIN 30 YEARS"}
assert (ZILLOW_BE, ZILLOW_COLUMBUS, ZILLOW_SD) == (6, 4.1, 23.3)
ZHVI_S, BE_ZHVI_S = USD(ZHVI), f"≈ {BE_ZHVI} YEARS"  # "$364,812", "≈ 9 YEARS" (Zillow's typical value in this model)
assert (ZHVI_S, BE_ZHVI_S) == ("$364,812", "≈ 9 YEARS")
DIALS = [("MORTGAGE RATE 6%", S_RATE6), ("PRICES +4% A YEAR", S_G4), ("PRICES +2% A YEAR", S_G2),
         ("INVESTMENTS EARN 5%", S_R5), ("INVESTMENTS EARN 7%", S_R7)]
assert [v for _, v in DIALS] == [9, 10, 30, 14, None]
CHECKS = ["HOW LONG WILL YOU STAY?", "PRICE ÷ A YEAR OF RENT, WHERE YOU LIVE?", "THE FULL MONTHLY COST, NOT JUST THE MORTGAGE?",
          "THE FEES TO BUY AND TO SELL?", "IF YOU RENT: WILL YOU INVEST THE DIFFERENCE?"]   # the old spec's five questions

# ---- the chapter titles (the J labels) and payoffs (the U labels)
CHAPTERS = {1: ("I", "TWO HOMES, ONE STREET", "OCT 2026 PRICES · NOV 19, 2026 RATE"),
            2: ("II", "THE MONTHLY BILL", "YEAR ONE"),
            3: ("III", "GONE OR KEPT", "YEAR ONE"),
            4: ("IV", "IN AND OUT", "THE FEES · THE RULES"),
            5: ("V", "THIRTY YEARS", "THE RACE, YEAR BY YEAR"),
            6: ("VI", "CHANGE ONE NUMBER", "AND FIVE QUESTIONS")}
PAYOFF = {1: ("I · DAY ONE", "THE BUYER PAYS " + CASH_K, "THE RENTER INVESTS " + CASH_K),
          2: ("II · EVERY MONTH", OWN_M_S + " VS " + RENT_S, "+" + GAP_M_S + " A MONTH TO OWN"),
          3: ("III · GONE FOR GOOD, A MONTH", NET_GONE_M_S + " VS " + RENT_S, "IF PRICES RISE 3% A YEAR"),
          4: ("IV · THE FEES", "FEES COME FIRST", FEES_5_S + " IF SOLD IN YEAR 5"),
          5: ("V · THIRTY YEARS", "LINES CROSS " + CROSS_S, "ONLY IF THE RENTER INVESTS"),
          6: ("VI · IT DEPENDS", "PRICE ÷ RENT · HOW LONG YOU STAY", "AND INVESTING THE GAP")}
assert PAYOFF[2][1] == "$3,191 VS $2,243" and PAYOFF[3][1] == "$2,351 VS $2,243"
DISCLAIMER = "An example with stated assumptions · education, not financial advice · no lender, agent or product is recommended"
# the voice's spans (no year steps back in the spoken story: the screen carries the dates)
assert RATE - RATE_YR_AGO > 0.01                      # "A year earlier, it was six point two six"
# (stage 1, added with the script) the voice's extra derived figures
GAP_Y_S = USD(12 * gap_m)                             # "$11,376" a year ("more than eleven thousand dollars")
assert GAP_Y_S == "$11,376" and 12 * gap_m > 11_000
NW30_R_K = K(ROWS[30][3])                             # "$908K" ("about nine hundred and eight thousand")
assert NW30_R_K == "$908K" and NW30_B_S == "$1.03M"   # "about one point zero three million dollars"
NW0_B_K, NW0_R_K = K(ROWS[0][2]), K(ROWS[0][3])       # "$59K" (the buyer if sold on day one), "$97K"
assert (NW0_B_K, NW0_R_K) == ("$59K", "$97K")
CROSS_YEAR_S = f"YEAR {(CROSS_MONTH - 1) // 12 + 1}"  # "YEAR 21": principal first overtakes interest (line 39)
assert CROSS_YEAR_S == "YEAR 21"

# ==================================================================== film-only checks (stage 2, 24 Dec 2026: chapters II and III)
# Arithmetic on the figures above only (no new source); every rounding the screen shows is asserted.
# ---- chapter 2: the bill, piece by piece (each yearly cost cut into 12 month-patches; one patch sewn onto the bill)
TAX_Y, MAINT_Y = PRICE * TAX_RATE, PRICE * MAINT      # $3,797.10 and $4,219 a year
TAX_Y_S, MAINT_Y_S, INS_Y_S = USD(TAX_Y), USD(MAINT_Y), USD(INSURANCE)
assert (TAX_Y_S, MAINT_Y_S, INS_Y_S) == ("$3,797", "$4,219", "$2,564")
assert abs(TAX_Y / 12 - tax_m) < 1e-9 and abs(MAINT_Y / 12 - maint_m) < 1e-9 and abs(INSURANCE / 12 - ins_m) < 1e-9
BILL_V = [pmt, tax_m, ins_m, maint_m]                 # the four pieces of the monthly bill (one scale on screen)
BILL_S = [PMT_S, TAX_M_S, INS_M_S, MAINT_M_S]
assert abs(sum(BILL_V) - own_m) < 1e-9
assert sum(round(v) for v in BILL_V) == round(own_m) == 3_191          # the rounded pieces add up to the rounded bill
assert round(own_m) - RENT == round(gap_m) == 948                       # $3,191 - $2,243 = $948
assert 12 * round(gap_m) == round(12 * gap_m) == 11_376                 # 12 x $948 = $11,376
PAYMENTS = 12 * YEARS                                 # 360 fixed payments (the 30 x 12 stitch grid)
assert PAYMENTS == 360
VALUE_PATCH = PRICE / 100                             # the home as 100 patches: one patch = 1% of the value = $4,219
TAX_PATCHES = TAX_RATE * 100                          # property tax: 0.9 of one patch a year
assert VALUE_PATCH == MAINT_Y and abs(TAX_PATCHES - 0.9) < 1e-12 and USD(VALUE_PATCH) == MAINT_Y_S
# ---- month 1 of the loan (ch2 F's glint, ch3 A's split): the same amortisation as the old spec's year-one loop
INT_M1, PRIN_M1 = AMORT[0]
PMT_C, INT_M1_C, PRIN_M1_C = f"${pmt:,.2f}", f"${INT_M1:,.2f}", f"${PRIN_M1:,.2f}"
assert (PMT_C, INT_M1_C, PRIN_M1_C) == ("$2,309.35", "$2,047.62", "$261.73")
assert round(INT_M1 * 100) + round(PRIN_M1 * 100) == round(pmt * 100)   # the cents add up exactly
assert abs(INT_M1 - loan * RATE / 12) < 1e-9
INT_M1_FRAC = INT_M1 / pmt                            # 0.887 of the first payment is interest
assert 0.88 < INT_M1_FRAC < 0.89
# ---- year one month by month (ch3 A's 12 strips) and the 30 year-patches (ch3 B)
SPLIT_M12 = [a / (a + b) for a, b in AMORT[:12]]      # interest share of each payment in year one (0.887 -> 0.879)
YEAR_INT = [sum(a for a, _ in AMORT[12 * y:12 * y + 12]) for y in range(YEARS)]
YEAR_PRIN = [sum(b for _, b in AMORT[12 * y:12 * y + 12]) for y in range(YEARS)]
YEAR_PRIN_SHARE = [p / (i + p) for i, p in zip(YEAR_INT, YEAR_PRIN)]
CROSS_Y = next(y + 1 for y in range(YEARS) if YEAR_PRIN[y] > YEAR_INT[y])
assert CROSS_Y == 21 and CROSS_YEAR_S == f"YEAR {CROSS_Y}"             # year 21 by the year's sums too (50.04%)
assert abs(YEAR_INT[0] - int_y1) < 1e-6 and abs(YEAR_PRIN[0] - prin_y1) < 1e-6
assert all(YEAR_PRIN_SHARE[k] < YEAR_PRIN_SHARE[k + 1] for k in range(YEARS - 1))
INT_SHARE_S = f"≈ {int_y1 / paid_y1:.0%}"             # "≈ 88%" of year one's payments is interest
assert INT_SHARE_S == "≈ 88%" and PRIN_SHARE_S == "≈ 12%"
# year one's three figures are each rounded: $24,465 + $3,248 = $27,713 vs $27,712 (a rounding dollar; the screen
# never writes them as a sum)
assert abs(int_y1 + prin_y1 - paid_y1) < 1e-6
# ---- chapter 3 C: gone for good in year one (ONE BUTTON = $1,000; a missing button = gone)
GONE_Y1 = [("INTEREST", int_y1), ("PROPERTY TAX", TAX_Y), ("INSURANCE", INSURANCE), ("REPAIRS", MAINT_Y)]
GONE_Y1_TOT = sum(v for _, v in GONE_Y1)
GONE_Y1_S = [USD(v) for _, v in GONE_Y1]
GONE_Y1_TOT_S = USD(GONE_Y1_TOT)                      # "$35,045"
assert GONE_Y1_S == ["$24,465", "$3,797", "$2,564", "$4,219"] and GONE_Y1_TOT_S == "$35,045"
assert sum(round(v) for _, v in GONE_Y1) == round(GONE_Y1_TOT)
PRIN_BTN = buttons(prin_y1)                           # 3.25 buttons kept (equity)
assert abs(PRIN_BTN - 3.248) < 0.001
PRIN_BTN_S = f"{PRIN_BTN:.1f}"                         # "3.2" buttons
assert PRIN_BTN_S == "3.2"
# ---- chapter 3 D: the lost return on day one's cash
LOST_BTN = buttons(lost_return_y1)                    # 5.82 buttons the cash could have earned
assert abs(LOST_BTN - CASH_BTN * RETURN) < 1e-9 and abs(lost_return_y1 - cash * RETURN) < 1e-9
LOST_BTN_S = f"{LOST_BTN:.1f}"                         # "5.8" buttons
assert LOST_BTN_S == "5.8"
# ---- chapter 3 E: gone each month, year one ($3,406 = five pieces)
GONE_M_PARTS = [("INTEREST", int_y1 / 12), ("TAX", tax_m), ("INSURANCE", ins_m), ("REPAIRS", maint_m),
                ("LOST RETURN", lost_return_y1 / 12)]
GONE_M_PARTS_S = [USD(v) for _, v in GONE_M_PARTS]
assert GONE_M_PARTS_S == ["$2,039", "$316", "$214", "$352", "$485"] and GONE_M_S == "$3,406"
assert abs(sum(v for _, v in GONE_M_PARTS) - gone_m) < 1e-9
assert sum(round(v) for _, v in GONE_M_PARTS) == round(gone_m) == 3_406
GROWTH_S, RETURN_S = f"+{GROWTH:.0%}", f"{RETURN:.0%}"   # "+3%" (ASSUMPTION), "6%" (ASSUMPTION)
assert (GROWTH_S, RETURN_S) == ("+3%", "6%")
# ---- chapter 3 F: growth taken off, the near-equal pair
assert round(gone_m) - round(apprec_y1 / 12) == round(net_gone_m) == 2_351      # $3,406 - $1,055 = $2,351
CLOSE_GAP = net_gone_m - RENT                         # $108 a month apart ("Close.")
CLOSE_GAP_S = USD(CLOSE_GAP)
assert CLOSE_GAP_S == "$108" and round(net_gone_m) - RENT == 108
assert PRICE_YOY < GROWTH                             # the past year's +0.4% (all types, NAR) is far below the assumed +3%
D_YOY = "OCT 2025 – OCT 2026"                  # (Bebas Neue has no arrow glyph)

# ==================================================================== film-only checks (stage 3, 24 Dec 2026: chapters IV and V)
# Arithmetic on the figures above only (no new source); every rounding the screen shows is asserted.
# ---- chapter 4 A: the two fees as patches of the home (ONE PATCH = 1% OF THE PRICE, as 2B's 100-patch square)
BUY_PCT_S, SELL_PCT_S = f"{BUY_COST:.0%}", f"{SELL_COST:.0%}"       # "3%" (to buy), "6%" (to sell): ASSUMPTIONS
assert (BUY_PCT_S, SELL_PCT_S) == ("3%", "6%")
BUY_PATCHES, COMM_PATCHES, SELL_PATCHES = BUY_COST * 100, COMMISSION * 100, SELL_COST * 100   # 3, 5.46, 6 patches
assert abs(BUY_PATCHES - 3) < 1e-9 and abs(COMM_PATCHES - 5.46) < 1e-9 and abs(SELL_PATCHES - 6) < 1e-9
assert COMM_PATCHES < SELL_PATCHES                    # the agents' 5.46% sits INSIDE the assumed 6%
assert SELL_COST == 2 * BUY_COST                      # getting out costs twice getting in (in this example)
# ---- chapter 4 B / C: selling in year 5 (ONE BUTTON = $1,000; a missing button = gone)
SELL_YEAR = 5
assert abs(value_5 - PRICE * (1 + GROWTH) ** SELL_YEAR) < 1e-6 and abs(sell_5 - SELL_COST * value_5) < 1e-9
SELL_5_BTN = buttons(sell_5)                          # 29.35 buttons to sell in year 5
FEES_5_BTN = buttons(fees_5)                          # 42.00 buttons: the $13K to buy + the $29K to sell
assert abs(CLOSE_BTN + SELL_5_BTN - FEES_5_BTN) < 1e-9 and round(FEES_5_BTN) == 42
assert int(CLOSE_K[1:-1]) + int(SELL_5_S[1:-1]) == int(FEES_5_S[1:-1]) == 42    # $13K + $29K = $42K (rounded add up)
# ---- chapter 4 D: what helps the buyer catch up (curves drawn by year; no figure printed but these)
VALUE_Y = [PRICE * (1 + GROWTH) ** y for y in range(YEARS + 1)]                      # the home's value, end of year y
BAL_Y = [loan - sum(b for _, b in AMORT[:12 * y]) for y in range(YEARS + 1)]         # the loan still owed, end of year y
assert abs(VALUE_Y[5] - value_5) < 1e-6 and BAL_Y[0] == loan and abs(BAL_Y[YEARS]) < 1e-3
assert all(BAL_Y[y + 1] < BAL_Y[y] for y in range(YEARS)) and all(VALUE_Y[y + 1] > VALUE_Y[y] for y in range(YEARS))
RENT_Y = [ROWS[y][1] for y in range(1, YEARS + 1)]                                   # rent a month in years 1..30
assert abs(RENT_Y[0] - RENT) < 1e-9 and all(abs(RENT_Y[k + 1] / RENT_Y[k] - (1 + GROWTH)) < 1e-12 for k in range(YEARS - 1))
assert RENT_Y[-1] > 2 * pmt                           # the rent's 30th year is more than twice the fixed payment
# ---- chapter 4 F: cashing out (IRS Topic 409: 15%; Topic 701: $250,000 single / $500,000 married filing jointly)
CGT_S = f"{CGT:.0%}"                                  # "15%"
EXCL_JOINT_S, EXCL_SINGLE_S = USD(EXCL_JOINT), USD(EXCL_SINGLE)   # "$500,000", "$250,000"
assert (CGT_S, EXCL_JOINT_S, EXCL_SINGLE_S) == ("15%", "$500,000", "$250,000")
GAIN_Y = [GAIN(y) for y in range(YEARS + 1)]          # the home's profit if sold at the end of year y (after 3% + 6%)
assert abs(GAIN_Y[0] + closing + PRICE * SELL_COST) < 1e-6                    # day one: minus both fees
assert GAIN_Y[Y_SINGLE - 1] <= EXCL_SINGLE < GAIN_Y[Y_SINGLE] and GAIN_Y[Y_JOINT - 1] <= EXCL_JOINT < GAIN_Y[Y_JOINT]
Y_JOINT_S = f"YEAR {Y_JOINT}"                         # "YEAR 29" ("until almost the end")
assert Y_JOINT_S == "YEAR 29" and Y_SINGLE_S == "YEAR 19" and BE_SINGLE_S == "YEAR 22"
# ---- chapter 5: the race (net worth if both cashed out, buyer minus renter, by year)
LEAD_Y = [ROWS[y][2] - ROWS[y][3] for y in range(YEARS + 1)]  # the BUYER's lead (negative = the renter is ahead)
assert all(LEAD_Y[y] < 0 for y in range(21)) and all(LEAD_Y[y] > 0 for y in range(21, YEARS + 1))
assert all(abs(LEAD_Y[y] + gap[y]) < 1e-9 for y in gap)
CROSS_X = 20 + LEAD_Y[20] / (LEAD_Y[20] - LEAD_Y[21])  # 20.07: where the drawn threads cross (a position, not a label)
assert 20 < CROSS_X < 20.1 and CROSS_S == "≈ YEAR 20"
GAP0 = -LEAD_Y[0]                                     # day one: $37,971 = the two fees (3% to buy + 6% to sell at once)
GAP0_S = K(GAP0)                                      # "$38K"
assert GAP0_S == "$38K" and abs(GAP0 - (closing + PRICE * SELL_COST)) < 1e-6
assert abs(NW[0][0] - (PRICE * (1 - SELL_COST) - loan)) < 1e-6 and abs(NW[0][1] - cash) < 1e-6
assert int(NW0_R_K[1:-1]) - int(NW0_B_K[1:-1]) == 38   # $97K - $59K = $38K
NW0_B_BTN, SELL0_BTN = buttons(NW[0][0]), buttons(PRICE * SELL_COST)   # 59.07 buttons kept, 25.31 to sell at once
assert abs(NW0_B_BTN + CLOSE_BTN + SELL0_BTN - CASH_BTN) < 1e-9          # 59.07 + 12.66 + 25.31 = 97.04
GAP5_BTN, GAP10_BTN = gap[5] / BUTTON, gap[10] / BUTTON                 # 42.92 and 40.72 buttons: the renter's lead
NW5_S = (K(NW[5][1]), K(NW[5][0]))                    # ("$184K", "$141K"): renter, buyer in year 5
NW10_S = (K(NW[10][1]), K(NW[10][0]))                 # ("$282K", "$241K") in year 10
assert NW5_S == ("$184K", "$141K") and NW10_S == ("$282K", "$241K")
assert int(NW5_S[0][1:-1]) - int(NW5_S[1][1:-1]) == int(GAP5_S[1:-1]) == 43
assert int(NW10_S[0][1:-1]) - int(NW10_S[1][1:-1]) == int(GAP10_S[1:-1]) == 41
OWN20_S, RENT20_S = USD(ROWS[20][0]), USD(ROWS[20][1])   # "$3,855" owning vs "$3,933" rent a month, year 20
RENT_OVER20 = ROWS[20][1] - ROWS[20][0]
RENT_OVER20_S = USD(RENT_OVER20)                      # "$78" a month more to rent
assert (OWN20_S, RENT20_S, RENT_OVER20_S) == ("$3,855", "$3,933", "$78") and 3_933 - 3_855 == 78
assert all(ROWS[y][0] > ROWS[y][1] for y in range(1, 19)) and ROWS[19][0] < ROWS[19][1]   # rent passes owning in year 19
assert abs(sum(BAL_Y[30:])) < 1e-3                    # year 30: the 360th payment clears the loan
NW30_GAP = ROWS[30][2] - ROWS[30][3]
assert int(NW30_R_K[1:-1]) + int(GAP30_S[1:-1]) == 1_034 and round(ROWS[30][2] / 1e3) == 1_034   # $908K + $126K = $1.034M

# ==================================================================== film-only checks (stage 4, 24 Dec 2026: chapter VI and the finale)
# Arithmetic on the figures above only (no new source); every rounding the screen shows is asserted.
# ---- chapter 6 A: the ratio, the price measured in years of rent
YEAR_RENT = 12 * RENT                                 # $26,916 ("about twenty-seven thousand")
RATIO_PATCHES = PRICE / YEAR_RENT                     # 15.67 patches of a year's rent in the price
assert abs(RATIO_PATCHES - ratio) < 1e-12 and f"{RATIO_PATCHES:.1f}" == RATIO_V == "15.7"
RATIO_FORMULA = "PRICE ÷ (RENT × 12)"
# ---- chapter 6 B: the same rent, the price at 10 / 12 / 14 / 15.7 / 18 years of rent (the old spec's SENS_RATIO runs)
RATIO_ROWS = []                                       # (ratio label, the price, break-even label, stitches sewn, is this example)
for x_ in (10, 12, 14):
    RATIO_ROWS.append((f"{x_} ×", USD(YEAR_RENT * x_), SENS_S[x_], SENS_RATIO[x_], False))
RATIO_ROWS.append((RATIO_V + " ×", PRICE_S, BE_BASE_S, BE_BASE - 1, True))     # this example: the lines cross 20 -> 21
RATIO_ROWS.append(("18 ×", USD(YEAR_RENT * 18), SENS_S[18], 0, False))
assert [r[1] for r in RATIO_ROWS] == ["$269,160", "$322,992", "$376,824", "$421,900", "$484,488"]
assert RATIO_ROWS[1][1] == PRICE_LOW_S and [r[3] for r in RATIO_ROWS] == [3, 5, 10, 20, 0]
assert all(breakeven(price=YEAR_RENT * x_) == SENS_RATIO[x_] for x_ in (10, 12, 14, 18))
# ---- chapter 6 C: Zillow's break-even (its release of Jun 4, 2026; its assumptions not given) and this model at its value
ZILLOW_PLACES = [("COLUMBUS, OH", ZILLOW_COLUMBUS, ZILLOW_S["COLUMBUS, OH"]), ("THE U.S.", ZILLOW_BE, ZILLOW_S["US"]),
                 ("SAN DIEGO", ZILLOW_SD, ZILLOW_S["SAN DIEGO"])]
assert [p[2] for p in ZILLOW_PLACES] == ["4.1 YEARS", "≈ 6 YEARS", "23.3 YEARS"]
assert ZILLOW_COLUMBUS < ZILLOW_BE < BE_ZHVI < BE_BASE - 1 < ZILLOW_SD < YEARS   # the order along one tape of years
ZHVI_K = K(ZHVI, 1)                                   # "$364.8K" (not shown; the screen writes $364,812)
assert ZHVI_S == "$364,812" and PRICE - ZHVI == 57_088
# ---- chapter 6 D: the other dials (the old spec's sensitivity runs: one input changed, everything else as before)
DIAL_SET = {"rate": (RATE_S, "6%", 0.06), "g2": (GROWTH_S, "+2%", 0.02), "g4": (GROWTH_S, "+4%", 0.04),
            "r7": (RETURN_S, "7%", 0.07), "r5": (RETURN_S, "5%", 0.05)}
assert (breakeven(rate=DIAL_SET["rate"][2]), breakeven(g=DIAL_SET["g4"][2]), breakeven(g=DIAL_SET["g2"][2]),
        breakeven(r=DIAL_SET["r5"][2]), breakeven(r=DIAL_SET["r7"][2])) == (S_RATE6, S_G4, S_G2, S_R5, S_R7) == (9, 10, 30, 14, None)
DIAL_BE_S = {"rate": f"≈ {S_RATE6} YEARS", "g2": f"≈ {S_G2} YEARS", "g4": f"≈ {S_G4} YEARS", "r5": f"≈ {S_R5} YEARS",
             "r7": "RENTER AHEAD"}                    # 7%: the buyer never catches up (not within 30, nor 60, years)
assert DIAL_BE_S == {"rate": "≈ 9 YEARS", "g2": "≈ 30 YEARS", "g4": "≈ 10 YEARS", "r5": "≈ 14 YEARS", "r7": "RENTER AHEAD"}
assert all(ROWS_r7[2] < ROWS_r7[3] for ROWS_r7 in model(r=0.07)[1][1:])      # 7%: the renter is ahead in every year 1-30
# the range of this chapter's break-evens: from 3 years (10 x a year's rent) to never within 30 (18 x; investments at 7%)
RANGE_LO, RANGE_HI_S = min([v for v in SENS_RATIO.values() if v] + [S_RATE6, S_G4, S_G2, S_R5]), "30+ YEARS"
assert RANGE_LO == 3 and SENS_RATIO[18] is None and S_R7 is None
RANGE_LO_S = f"≈ {RANGE_LO} YEARS"
# ---- chapter 6 E: the five questions (the old spec's CHECKS, re-worded so the screen never types the voice's words)
QUESTIONS = ["HOW LONG YOU STAY", "PRICE ÷ A YEAR'S RENT, LOCALLY", "THE WHOLE COST, EACH MONTH", "THE FEES, IN AND OUT",
             "RENTING? INVEST THE GAP"]
assert len(QUESTIONS) == len(CHECKS) == 5
Q1_S = "−" + GAP5_S                                   # "−$43K": the buyer behind if sold in year 5 (= the renter's lead)
assert Q1_S == "−$43K" and 42 < GAP5_BTN < 43
assert abs(sum(v for _, v in GONE_M_PARTS) - gone_m) < 1e-6 and GONE_M_S == "$3,406"
