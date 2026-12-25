"""L027_mcdonalds: every figure the film may show or say.

REMAKE of L016_mcdonalds ("How McDonald's Really Makes Money"; owner order, 15 Dec 2026: no new research; owner order
for this film, 25 Dec 2026: OLD RESEARCH ONLY). The old spec's docstring (every source comment [K25] [K22] [K20] [RD]
[FDD] [CNBC] [Q325] [HS]) is kept below, verbatim. Between the two ==== markers further down, lines 50-168 of
pipeline/specs/L016_mcdonalds.py (its constants, derived values, every assert and its summary print) are copied
VERBATIM: that is the MODEL BLOCK, which later stages must never change. Then its LOOPS (as a record), SOURCES and
DESCRIPTION, verbatim. Below them: film-only checks (on-screen rounded forms, the units, labels, dates as the old spec
states them): arithmetic on those same figures, every one asserted. Importing this module re-runs every assert (and
prints the old spec's summary line). Later stages add their own blocks at the END, never inside an earlier block.

HONESTY NOTES (the old spec's; keep them on screen and in the description):
  - figures are from McDonald's 10-K filings ("2025", "end of 2025") unless stated; McDonald's fiscal year = calendar
    year; "margin" = restaurant margin as defined in the 10-K (franchised: franchised revenues less franchised
    occupancy costs; Company-operated: sales less food & paper, payroll & benefits, occupancy & other)
  - the $4 million restaurant is an ILLUSTRATIVE EXAMPLE (close to the US franchised average of about $3.99M); the
    ~10% rent rate is an ESTIMATE (US franchise fees were 14.2% of US franchisee sales in 2025, minus a 4% royalty);
    real rent varies widely by site
  - fee terms (4% / 5% royalty, at least 4% advertising, $45,000 initial fee, 20-year term) come from SUMMARIES of
    McDonald's Franchise Disclosure Document (Entrepreneur, Franchise Chatter) and Restaurant Dive
  - the Sonneborn line "We are not technically in the food business. We are in the real estate business" is WIDELY
    ATTRIBUTED, NO PRIMARY RECORD FOUND: the screen says so wherever it appears
  - the value-menu tension is reported fairly, both sides: the franchisee group's warning (CNBC, May 21, 2024),
    McDonald's Extra Value Meals and its co-investment of half the discount (Fortune, Sep 2, 2025; Q3 2025 call,
    Nov 5, 2025), and the CEO's reason (lower-income QSR traffic down nearly double digits, Q3 2025)
  - no stock recommendation ("for education only, not investment advice"); not affiliated with McDonald's; examples
    are examples. Documents drawn in code (a 10-K table, a franchise term sheet) are labelled RECREATION.

Old spec docstring (verbatim):

Long-form L016 (business breakdown): How McDonald's really makes money.

Sources (checked 2026-12-02). McDonald's fiscal year = calendar year. Dollar figures in $ millions unless noted.
  [K25] McDonald's Form 10-K for 2025 (filed Feb 24, 2026):
        revenues 2025: franchised restaurants $16,548 (rents $10,442, royalties $6,018, initial fees $88), sales by
        Company-owned and operated restaurants $9,690, other revenues $647, total $26,885; franchised sales $129,675
        (conventional franchised $93,761; US $51,946); US franchised revenues $7,371;
        restaurant margins: franchised $13,930 (= franchised revenues less franchised occupancy $2,618), Company-
        operated $1,422 (sales less food & paper $3,006, payroll & benefits $2,905, occupancy & other $2,358);
        "Franchised margins represented approximately 90% of restaurant margin dollars"; US Company-operated
        margins $360 vs $417 (-14%), "ongoing inflationary cost pressures";
        restaurants at year end 45,356: conventional franchised 22,570, developmental licensed 9,675, foreign
        affiliated 11,072 (affiliates "primarily China and Japan"), Company-owned and operated 2,039; "approximately
        95%" franchised (US 95%); US restaurants 13,706;
        over 150,000 Company employees; "over two million" people work in franchised restaurants;
        "owned approximately 56% of the land and approximately 80% of the buildings for restaurants in its
        consolidated markets"; property & equipment at cost: land $8,169, buildings on owned land $22,202,
        buildings on leased land $15,506, equipment/signs/seating $2,954, other $459 = $49,290; net $28,241;
        total assets $59,515; franchise arrangements generally 20 years, at the end McDonald's "maintains control of
        the underlying real estate and building" and can re-sign, pick a different franchisee or close;
        franchisees generally pay property taxes, insurance and site maintenance; minimum rent payments due under
        existing conventional franchise arrangements: 2026 $3,045, total $31,451; restaurant leases generally 20
        years; long-term debt $39,973; interest expense $1,582; operating income $12,393; net income $8,563;
        risk factor: success "relies to a large degree on the financial success and cooperation of our
        franchisees".
  [K22] McDonald's 10-K for 2022: rents 2020/2021/2022 $6,844.7 / $8,381.1 / $9,045.7; Company-operated sales
        2021/2022 $9,787 / $8,748.
  [K20] McDonald's 10-K for 2020: 2019 -> 2020 Company-operated sales $9,421 -> $8,139; franchised revenues
        $11,656 -> $10,726; rents $7,500.2 -> $6,844.7; franchised margins $9,455 -> $8,519; Company-operated
        margins $1,660 -> $1,158. [K25] rents 2023/2024 $9,840 / $10,017; Company-operated sales 2023/2024
        $9,742 / $9,782.
  [RD]  Restaurant Dive (Sept 22, 2023): royalty for new US franchised restaurants raised from 4% to 5% from
        Jan 1, 2024 (not for existing operators re-signing; applies to new restaurants, relocations, some sales).
  [FDD] McDonald's Franchise Disclosure Document as summarised by Entrepreneur (data as of Jul 31, 2024) and
        Franchise Chatter (2026 FDD review): initial franchise fee $45,000; advertising "not less than 4%" of gross
        sales; 20-year term. (Secondary summaries of the FDD; McDonald's own site blocks automated fetches.)
  [CNBC] CNBC (May 21, 2024, before the June 25 launch): the National Owners Association, a franchisee group, said
        the $5 meal deal could not be sustained without company investment. Fortune (Sept 2, 2025): Extra Value
        Meals from Sept 8, 2025, 15% less than buying items separately; $5 Meal Deal launched June 2024.
  [Q325] McDonald's Q3 2025 earnings call (Nov 5, 2025; transcript via The Motley Fool): CFO Ian Borden: "a
        minimum discount level of 15%, and we're co-investing half of that reduction"; half covered Sept-Dec 2025 (~$75M
        in Q4), smaller different support in Q1 2026, then ends; CFO separately said 'high single digit'; CEO: QSR traffic from lower-income consumers "declining nearly double digits" in Q3 2025.
  [HS]  Harry Sonneborn, McDonald's first president (1959-1967), proposed owning the land under restaurants and
        leasing it to franchisees (Ray Kroc, "Grinding It Out", 1977; Chicago Tribune obituary, Oct 6, 1992, via
        Wikipedia: appointed first president and CEO in 1959). The line "We are not technically in the food business. We are in the real estate business" is
        widely attributed to him in later retellings; we found no primary record, so the video labels it as such.
Left out: average franchisee profit, total investment to open (secondary sources disagree), exact US rent rate
(10-K does not split US rent from royalties; the example's 10% is derived and labelled as an estimate).
"""
# ==================================================================== VERBATIM from pipeline/specs/L016_mcdonalds.py (lines 50-168): THE MODEL BLOCK (never change)
import json, os
from collections import Counter

M = 1e6
# ---- [K25] 2025
REV = dict(franchised=16_548, company=9_690, other=647, total=26_885)
FEES = dict(rent=10_442, royalty=6_018, initial=88)
FR_SALES, CONV_SALES = 129_675, 93_761
US_FR_REV, US_FR_SALES, US_RESTAURANTS, US_FR_SHARE = 7_371, 51_946, 13_706, 0.95
FR_OCC, FR_MARGIN = 2_618, 13_930
CO_COSTS = dict(food=3_006, payroll=2_905, occupancy=2_358)
CO_MARGIN, TOTAL_MARGIN = 1_422, 15_351
US_CO_MARGIN = {2024: 417, 2025: 360}
UNITS = dict(conventional=22_570, developmental=9_675, affiliate=11_072, company=2_039)
UNITS_TOTAL = 45_356
EMPLOYEES, FR_WORKERS = 150_000, 2_000_000                # "over" both
LAND_OWNED, BLDG_OWNED = 0.56, 0.80
PPE = dict(land=8_169, bldg_owned_land=22_202, bldg_leased_land=15_506, equipment=2_954, other=459)
PPE_COST, PPE_NET, ASSETS = 49_290, 28_241, 59_515
MIN_RENT_2026, MIN_RENT_2027, MIN_RENT_TOTAL = 3_045, 2_943, 31_451
TERM_YEARS = 20
LT_DEBT, INTEREST = 39_973, 1_582
# ---- history [K20] [K22] [K25]
RENTS = {2019: 7_500.2, 2020: 6_844.7, 2021: 8_381.1, 2022: 9_045.7, 2023: 9_840, 2024: 10_017, 2025: 10_442}
CO_SALES = {2019: 9_421, 2020: 8_139, 2021: 9_787, 2022: 8_748, 2023: 9_742, 2024: 9_782, 2025: 9_690}
FR_REV = {2019: 11_656, 2020: 10_726}
FR_M = {2019: 9_455, 2020: 8_519}
CO_M = {2019: 1_660, 2020: 1_158}
CO_UNITS_2019 = 2_636                                   # [K20] Company-operated restaurants, end of 2019
# ---- franchise terms [RD] [FDD] [Q325]
ROYALTY_OLD, ROYALTY_NEW = 0.04, 0.05
AD_MIN = 0.04
INITIAL_FEE = 45_000
EVM_DISCOUNT, EVM_COMPANY_SHARE = 0.15, 0.5

# ---- derived (every spoken number asserted)
systemwide = FR_SALES + REV["company"]
rev_per_dollar = REV["total"] / systemwide
fr_share_rev = REV["franchised"] / REV["total"]
co_share_rev = REV["company"] / REV["total"]
rent_share_fees = FEES["rent"] / REV["franchised"]
rent_share_total = FEES["rent"] / REV["total"]
co_margin_pct = CO_MARGIN / REV["company"]
fr_margin_pct = FR_MARGIN / REV["franchised"]
fr_share_margin = FR_MARGIN / TOTAL_MARGIN
franchised_units = UNITS_TOTAL - UNITS["company"]
us_fee_rate = US_FR_REV / US_FR_SALES
us_avg_sales = US_FR_SALES * M / (US_RESTAURANTS * US_FR_SHARE)
conv_rent_rate = FEES["rent"] / CONV_SALES
ppe_share_assets = PPE_NET / ASSETS
co_sales_2020 = CO_SALES[2020] / CO_SALES[2019] - 1
rent_2020 = RENTS[2020] / RENTS[2019] - 1
fr_rev_2020 = FR_REV[2020] / FR_REV[2019] - 1
fr_m_2020 = FR_M[2020] / FR_M[2019] - 1
co_m_2020 = CO_M[2020] / CO_M[2019] - 1
fr_occ_2019, fr_occ_2020 = FR_REV[2019] - FR_M[2019], FR_REV[2020] - FR_M[2020]
us_co_m_change = US_CO_MARGIN[2025] / US_CO_MARGIN[2024] - 1

# worked example (illustrative): a US franchised restaurant with $4M of yearly sales
EX_SALES = 4_000_000
EX_RENT_RATE = 0.10                     # estimate: US fees ~14.2% of sales minus a 4% royalty
ex_royalty = EX_SALES * ROYALTY_OLD
ex_rent = EX_SALES * EX_RENT_RATE
ex_ads = EX_SALES * AD_MIN
ex_to_mcd = ex_royalty + ex_rent
ex_left = EX_SALES - ex_royalty - ex_rent - ex_ads
ex_month, ex_day = ex_to_mcd / 12, ex_to_mcd / 365
ex_stack = ROYALTY_OLD + EX_RENT_RATE + AD_MIN

assert sum(FEES.values()) == REV["franchised"]                                   # 10,442 + 6,018 + 88
assert REV["franchised"] + REV["company"] + REV["other"] == REV["total"]           # 26,885
assert REV["franchised"] - FR_OCC == FR_MARGIN                                    # 13,930
assert abs(REV["company"] - sum(CO_COSTS.values()) - CO_MARGIN) <= 2               # 1,421 vs 1,422 (rounding)
assert abs(FR_MARGIN + CO_MARGIN - TOTAL_MARGIN) <= 1
assert sum(UNITS.values()) == UNITS_TOTAL                                         # 45,356
assert sum(PPE.values()) == PPE_COST                                              # 49,290
assert 10.4e3 < FEES["rent"] < 10.45e3          # "ten point four billion dollars in rent"
assert FEES["rent"] > FEES["royalty"]           # "more than it made in royalties"
assert 0.95 <= franchised_units / UNITS_TOTAL < 0.96   # "about ninety-five percent"
assert 2_000 < UNITS["company"] < 2_050         # "only about two thousand"
assert 139e3 < systemwide < 139.5e3             # "about a hundred and thirty-nine billion"
assert 0.19 < rev_per_dollar < 0.195            # "about nineteen cents"
assert 0.61 < fr_share_rev < 0.62 and 0.355 < co_share_rev < 0.365   # "about 62%", "about 36%"
assert 0.625 < rent_share_fees < 0.635          # "about sixty-three percent"
assert 0.385 < rent_share_total < 0.39          # "nearly four in ten"
assert 0.145 < co_margin_pct < 0.15             # "about fifteen cents on the dollar" (14.7%)
assert 0.84 < fr_margin_pct < 0.845             # "about eighty-four percent"
assert 0.90 < fr_share_margin < 0.91 and 0.09 < 1 - fr_share_margin < 0.10   # "about ninety" / "about nine"
assert 0.14 < us_fee_rate < 0.143               # "about fourteen point two percent"
assert 3.95e6 < us_avg_sales < 4.03e6           # "close to the average" for the $4M example
assert 0.11 < conv_rent_rate < 0.112            # cross-check: rent ~11% of conventional franchisees' sales
assert abs((us_fee_rate - ROYALTY_OLD) - EX_RENT_RATE) < 0.005   # "about ten percent"
assert 0.47 < ppe_share_assets < 0.48           # "nearly half"
assert ex_royalty == 160_000 and ex_rent == 400_000 and ex_ads == 160_000
assert ex_to_mcd == 560_000 and ex_left == 3_280_000
assert 46_600 < ex_month < 46_700               # "about forty-seven thousand a month"
assert 1_530 < ex_day < 1_540                   # "roughly fifteen hundred dollars every day"
assert abs(ex_to_mcd / EX_SALES - us_fee_rate) < 0.005   # example ~ matches the US average fee rate
assert abs(ex_stack - 0.18) < 1e-9              # "eighteen percent of sales"
assert -0.14 < co_sales_2020 < -0.13            # "about fourteen percent"
assert -0.09 < rent_2020 < -0.085               # "about nine percent"
assert -0.081 < fr_rev_2020 < -0.079            # "about eight percent"
assert -0.31 < co_m_2020 < -0.30                # "thirty percent"
assert -0.10 < fr_m_2020 < -0.098               # "about ten percent"
assert abs(fr_occ_2020 - fr_occ_2019) < 10      # franchised occupancy costs barely moved (2,201 -> 2,207)
years = list(RENTS)
assert all(RENTS[a] < RENTS[b] for a, b in zip(years[1:], years[2:]))   # "rose every year since"
assert 0 < CO_SALES[2025] / CO_SALES[2019] - 1 < 0.035   # "barely above twenty nineteen" (+2.9%)
assert UNITS["company"] < CO_UNITS_2019 * 0.8      # "though it now runs fewer of them" (2,636 -> 2,039, -23%)
assert all(2.9e3 < x < 3.1e3 for x in (MIN_RENT_2026, MIN_RENT_2027))   # "about three billion dollars of rent a year"
assert 3.0e3 < MIN_RENT_2026 < 3.05e3 and 31.4e3 < MIN_RENT_TOTAL < 31.5e3
assert -0.14 < us_co_m_change < -0.13           # "fell fourteen percent"
assert 39.9e3 < LT_DEBT < 40e3 and 1.55e3 < INTEREST < 1.6e3   # "about forty billion", "one point six billion"
print(f"systemwide ${systemwide/1e3:.1f}B · rev/$ {rev_per_dollar:.1%} · franchised {fr_share_rev:.1%} · co "
      f"{co_share_rev:.1%} · rent/fees {rent_share_fees:.1%} · rent/total {rent_share_total:.1%} · margins co "
      f"{co_margin_pct:.1%} fr {fr_margin_pct:.1%} · fr share of margin {fr_share_margin:.1%} · US fee rate "
      f"{us_fee_rate:.2%} · US avg ${us_avg_sales/1e6:.2f}M · conv rent {conv_rent_rate:.1%} · PPE/assets "
      f"{ppe_share_assets:.1%} · 2020: co sales {co_sales_2020:.1%} rent {rent_2020:.1%} fr rev {fr_rev_2020:.1%} "
      f"co m {co_m_2020:.1%} fr m {fr_m_2020:.1%} · ex ${ex_to_mcd:,.0f}/yr ${ex_month:,.0f}/mo ${ex_day:,.0f}/day")
# ==================================================================== end of the verbatim block

# ==================================================================== copied from the old spec's script part (lines 397-399, 406-432)
# (its other asserts, lines 384-404 and 481-484, check the old scene list itself: word counts, visual types, the old
#  first line, the old chapter loops, the old title / thumbnail lengths; not applicable to the film. LOOPS is kept as
#  a record of the old chapter endings.)
LOOPS = ["So where does that twenty-seven billion come from?", "What exactly are they paying rent for?",
         "So what does a franchisee actually pay, year after year?", "So what happens when sales themselves fall?",
         "But a landlord is only as strong as its tenants.", "So what can you take from all this?"]
SOURCES = [
    "McDonald's Form 10-K for 2025 (revenues, margins, restaurants, property, franchise terms, minimum rents, risks): https://www.sec.gov/Archives/edgar/data/63908/000006390826000035/mcd-20251231.htm",
    "McDonald's Form 10-K for 2022 (rents and own-restaurant sales 2020-2022): https://www.sec.gov/Archives/edgar/data/63908/000006390823000012/mcd-20221231.htm",
    "McDonald's Form 10-K for 2020 (2019 vs 2020): https://www.sec.gov/Archives/edgar/data/63908/000006390821000013/mcd-20201231.htm",
    "Restaurant Dive, McDonald's raises royalty rate on new restaurants (Sept 22, 2023): https://www.restaurantdive.com/news/mcdonalds-raises-royalty-rate-on-new-restaurants-by-25-percent/694463/",
    "Entrepreneur, McDonald's franchise listing (FDD summary: $45,000 initial fee, 4%+ advertising): https://www.entrepreneur.com/franchises/mcdonalds/282570",
    "CNBC, franchisee group says $5 value meal can't last without company investment (May 21, 2024): https://www.cnbc.com/2024/05/21/mcdonalds-franchisee-group-value-meal.html",
    "Fortune, McDonald's Extra Value Meals (Sept 2, 2025): https://fortune.com/2025/09/02/mcdonalds-slashes-prices-extra-value-meals-lower-income-consumer/",
    "McDonald's Q3 2025 earnings call transcript (Nov 5, 2025): https://www.fool.com/earnings/call-transcripts/2025/11/05/mcdonalds-mcd-q3-2025-earnings-call-transcript",
    "Ray Kroc, Grinding It Out (1977), and Harry J. Sonneborn biography: https://en.wikipedia.org/wiki/Harry_J._Sonneborn",
]

DESCRIPTION = (
    "How does McDonald's really make money? Its 2025 annual report shows McDonald's collected over $10 billion in "
    "rent from franchisees, more than it earned in royalties. We break down the McDonald's business model: who runs "
    "the restaurants (about 95% franchised), revenue from rent vs royalties vs its own restaurants, margins of 84% vs "
    "15%, the land and buildings it owns, one restaurant's payments worked out step by step, why rent is steadier "
    "than selling burgers, the value-menu fights with franchisees, and three money lessons.\n\n"
    "Notes: figures are from McDonald's 10-K filings unless stated. The $4 million restaurant is an illustrative "
    "example; the ~10% rent rate is our estimate (US franchise fees were 14.2% of US franchisee sales in 2025, minus "
    "a 4% royalty); real rent varies widely by site. Fee terms come from summaries of McDonald's Franchise "
    "Disclosure Document. The Sonneborn quote is widely attributed but we found no primary record of the exact "
    "wording. \"Margin\" = McDonald's restaurant margin as defined in its 10-K.\n\n"
    "Sources:\n" + "\n".join("- " + s for s in SOURCES) + "\n\n"
    "For education only. Not financial or investment advice. Not affiliated with McDonald's.\n\n"
    "#mcdonalds #businessmodel #franchise #realestate #business"
)

# ==================================================================== film-only checks (stage 1, 25 Dec 2026)
# Everything below is arithmetic on the figures above (no new source), rounded for the screen; every rounding is asserted.
# Dollar figures above are in $ millions (M = 1e6) unless noted.


def B(v_m, d=1):
    """$ billions from $ millions: B(10_442) -> '$10.4B'"""
    return f"${v_m / 1e3:,.{d}f}B"


def USD(v, d=0):
    """dollars: USD(45_000) -> '$45,000'"""
    return f"${v:,.{d}f}"


def K(v, d=0):
    """$ thousands: K(560_000) -> '$560K'"""
    return f"${v / 1e3:,.{d}f}K"


def PCT(v, d=0):
    return f"{v * 100:.{d}f}%"


def N(v):
    return f"{v:,}"


# ---- the film's units
# ONE BLOCK = $1 BILLION: a model-maker's massing block (a cube of foam / acrylic / basswood) on the site model.
# Materials code the money: RENT = TEAL ACRYLIC (the accent), ROYALTIES = BASSWOOD, SALES AT THE RESTAURANTS McDONALD'S
# RUNS = WHITE FOAM, OTHER = GREY CARD; SALES AT ALL RESTAURANTS (systemwide) = plain foam blocks.
BLOCK = 1_000                                          # $ millions per block
UNIT = "ONE BLOCK = $1 BILLION"
def blocks(v_m):
    return v_m / BLOCK
RENT_BLK, ROY_BLK, INIT_BLK = blocks(FEES["rent"]), blocks(FEES["royalty"]), blocks(FEES["initial"])   # 10.442, 6.018, 0.088
CO_BLK, OTHER_BLK, REV_BLK = blocks(REV["company"]), blocks(REV["other"]), blocks(REV["total"])        # 9.69, 0.647, 26.885
FR_REV_BLK = blocks(REV["franchised"])                  # 16.548 = rent + royalties + initial fees
SYS_BLK = blocks(systemwide)                           # 139.365 blocks: everything customers spent at McDonald's restaurants
assert abs(RENT_BLK + ROY_BLK + INIT_BLK + CO_BLK + OTHER_BLK - REV_BLK) < 1e-9
assert 139 < SYS_BLK < 140 and 26.8 < REV_BLK < 26.9
# ONE MODEL = 1% OF THE RESTAURANTS (ch1 C: 100 tiny restaurant models; ~454 restaurants each)
UNITS_PER_MODEL = UNITS_TOTAL / 100                    # 453.56
FR_MODELS = 100 * franchised_units / UNITS_TOTAL       # 95.5 franchised (basswood roofs)
CO_MODELS = 100 * UNITS["company"] / UNITS_TOTAL       # 4.5 run by McDonald's (white roofs)
assert abs(FR_MODELS + CO_MODELS - 100) < 1e-9 and 95.4 < FR_MODELS < 95.6 and 4.4 < CO_MODELS < 4.6
# ONE FIGURE = 100,000 PEOPLE (ch1 D: model-maker's scale figures)
FIGURE = 100_000
FR_FIG, CO_FIG = FR_WORKERS / FIGURE, EMPLOYEES / FIGURE   # 20 ("over" two million: a "+" follows) and 1.5 ("over")
assert (FR_FIG, CO_FIG) == (20, 1.5)
# ONE PARKING SPACE = $10,000 OF SALES (planned for chapter 5: the example restaurant's lot of 400 spaces)
SPACE = 10_000
EX_SPACES = dict(sales=EX_SALES / SPACE, royalty=ex_royalty / SPACE, rent=ex_rent / SPACE, ads=ex_ads / SPACE,
                 left=ex_left / SPACE)
assert EX_SPACES == dict(sales=400, royalty=16, rent=40, ads=16, left=328)

# ---- dated source labels (on screen with every figure; plain type, no logos)
SRC_K25 = "MCDONALD'S 10-K FOR 2025 · FILED FEB 24, 2026"
SRC_K25_S = "MCDONALD'S 10-K · 2025"
SRC_K22, SRC_K20 = "MCDONALD'S 10-K FOR 2022", "MCDONALD'S 10-K FOR 2020"
SRC_RD = "RESTAURANT DIVE · SEP 22, 2023"
SRC_FDD = "FRANCHISE DISCLOSURE DOCUMENT, AS SUMMARISED BY ENTREPRENEUR (JUL 31, 2024) AND FRANCHISE CHATTER (2026)"
SRC_CNBC, SRC_FORTUNE, SRC_Q325 = "CNBC · MAY 21, 2024", "FORTUNE · SEP 2, 2025", "MCDONALD'S Q3 2025 EARNINGS CALL · NOV 5, 2025"
SRC_HS = "WIDELY ATTRIBUTED TO HARRY SONNEBORN · NO PRIMARY RECORD FOUND"
RECREATION = "RECREATION"
MARGIN_NOTE = "MARGIN = RESTAURANT MARGIN AS DEFINED IN THE 10-K"
EXAMPLE_NOTE = "AN ILLUSTRATIVE EXAMPLE, NOT ONE REAL RESTAURANT"
RENT_EST_NOTE = "ESTIMATE: US FEES 14.2% OF US FRANCHISEE SALES − 4% ROYALTY · REAL RENT VARIES BY SITE"
NOT_ADVICE = "FOR EDUCATION ONLY · NOT INVESTMENT ADVICE · NOT AFFILIATED WITH MCDONALD'S"

# ---- chapter 1 (I · WHO RUNS THE RESTAURANTS): the hook, the restaurants, the people, the three kinds, 19 cents
RENT_S, ROY_S, INIT_S = B(FEES["rent"]), B(FEES["royalty"]), "$88M"                 # "$10.4B", "$6.0B", "$88M"
assert (RENT_S, ROY_S) == ("$10.4B", "$6.0B") and FEES["initial"] == 88
HOOK_BIG = "$10.4 BILLION"                             # frame 0 (spoken: "ten point four billion dollars")
assert HOOK_BIG == f"${FEES['rent'] / 1e3:.1f} BILLION"
HOOK_IN = "IN RENT"
HOOK_KICK = "COLLECTED BY MCDONALD'S IN 2025"
HOOK_Q = ("BURGERS", "OR LAND?")                       # line 3's question, typed in other words (rule 5)
RENT_GT_ROY = FEES["rent"] - FEES["royalty"]           # rent beat royalties by $4.4B
assert RENT_GT_ROY > 0 and B(RENT_GT_ROY) == "$4.4B"
TEASE_DAY_S = "≈ $1,500 A DAY"                         # line 6 (chapter V pays it off: $1,534)
assert 1_500 < ex_day < 1_550 and round(ex_day) == 1_534
UNITS_TOTAL_S = N(UNITS_TOTAL)                         # "45,356" (spoken in full)
FR_SHARE_S = "≈ 95%"                                   # 95.5% franchised ("about ninety-five percent")
assert 0.95 <= franchised_units / UNITS_TOTAL < 0.96 and franchised_units == 43_317
CO_UNITS_S = N(UNITS["company"])                       # "2,039" ("only about two thousand")
FR_UNITS_S = N(franchised_units)                       # "43,317"
FR_WORKERS_S, EMPLOYEES_S = "2,000,000+", "150,000+"   # both "over" in the 10-K; spoken "over two million",
                                                       # "about a hundred and fifty thousand"
CONV_S, DEV_S, AFF_S = N(UNITS["conventional"]), N(UNITS["developmental"]), N(UNITS["affiliate"])
assert (CONV_S, DEV_S, AFF_S) == ("22,570", "9,675", "11,072")
assert 22_400 < UNITS["conventional"] < 22_600         # "about twenty-two and a half thousand restaurants"
SYS_S = B(systemwide)                                  # "$139.4B" ("about a hundred and thirty-nine billion")
REV_S = B(REV["total"])                                # "$26.9B" ("just under twenty-seven billion")
assert (SYS_S, REV_S) == ("$139.4B", "$26.9B") and 26_500 < REV["total"] < 27_000
CENTS_S = f"{rev_per_dollar * 100:.0f}¢"               # "19¢" ("about nineteen cents of every dollar")
assert CENTS_S == "19¢"
SYS_NOTE = "SALES AT ALL MCDONALD'S RESTAURANTS $129.7B FRANCHISED + $9.7B RUN BY MCDONALD'S"
assert f"${FR_SALES / 1e3:.1f}B" == "$129.7B" and f"${REV['company'] / 1e3:.1f}B" == "$9.7B"

# ---- chapter 2 (II · WHERE THE MONEY COMES FROM) (the voice's figures; stage 2 builds it)
FR_REV_S, CO_REV_S, OTHER_S = B(REV["franchised"]), B(REV["company"]), B(REV["other"])   # "$16.5B", "$9.7B", "$0.6B"
assert (FR_REV_S, CO_REV_S, OTHER_S) == ("$16.5B", "$9.7B", "$0.6B")
FR_SHARE_REV_S, CO_SHARE_REV_S = PCT(fr_share_rev), PCT(co_share_rev)                   # "62%", "36%"
assert (FR_SHARE_REV_S, CO_SHARE_REV_S) == ("62%", "36%")
RENT_SHARE_FEES_S, RENT_SHARE_TOTAL_S = PCT(rent_share_fees), PCT(rent_share_total)     # "63%", "39%" ("nearly four in ten")
assert (RENT_SHARE_FEES_S, RENT_SHARE_TOTAL_S) == ("63%", "39%")
RENT_GT_CO = FEES["rent"] - REV["company"]             # line 31: rent alone topped the sales of every restaurant it runs
assert RENT_GT_CO > 0 and B(RENT_GT_CO) == "$0.8B"     # $10.4B vs $9.7B

# ---- chapter 3 (III · WHAT IT KEEPS)
CO_FOOD_S, CO_STAFF_S, CO_OCC_S = B(CO_COSTS["food"]), B(CO_COSTS["payroll"]), B(CO_COSTS["occupancy"])
assert (CO_FOOD_S, CO_STAFF_S, CO_OCC_S) == ("$3.0B", "$2.9B", "$2.4B")   # "about three", "two point nine", "two point four"
CO_MARGIN_S, CO_MARGIN_PCT_S = B(CO_MARGIN), f"{co_margin_pct * 100:.1f}%"   # "$1.4B", "14.7%" ("about fifteen cents")
assert (CO_MARGIN_S, CO_MARGIN_PCT_S) == ("$1.4B", "14.7%")
FR_OCC_S, FR_MARGIN_S, FR_MARGIN_PCT_S = B(FR_OCC), B(FR_MARGIN), PCT(fr_margin_pct)    # "$2.6B", "$13.9B", "84%"
assert (FR_OCC_S, FR_MARGIN_S, FR_MARGIN_PCT_S) == ("$2.6B", "$13.9B", "84%")
FR_SHARE_MARGIN_S, CO_SHARE_MARGIN_S = "≈ 90%", "≈ 9%"  # 90.7% / 9.3% ("about ninety", "about nine")
assert 0.90 < fr_share_margin < 0.91 and 0.09 < 1 - fr_share_margin < 0.10

# ---- chapter 4 (IV · THE LANDLORD UNDER THE ARCHES)
LAND_S, BLDG_S = PCT(LAND_OWNED), PCT(BLDG_OWNED)      # "56%", "80%" (consolidated markets)
PPE_LAND_S, PPE_BOWN_S, PPE_BLEASE_S = B(PPE["land"]), B(PPE["bldg_owned_land"]), B(PPE["bldg_leased_land"])
assert (PPE_LAND_S, PPE_BOWN_S, PPE_BLEASE_S) == ("$8.2B", "$22.2B", "$15.5B")   # "eight point two", "twenty-two
                                                       # point two", "fifteen and a half"
PPE_NET_S, ASSETS_S, PPE_SHARE_S = B(PPE_NET), B(ASSETS), PCT(ppe_share_assets)   # "$28.2B", "$59.5B", "47%" ("nearly half")
assert (PPE_NET_S, ASSETS_S, PPE_SHARE_S) == ("$28.2B", "$59.5B", "47%")
TERM_S = f"{TERM_YEARS} YEARS"
HS_QUOTE = ("WE ARE NOT TECHNICALLY IN THE FOOD BUSINESS.", "WE ARE IN THE REAL ESTATE BUSINESS.")   # on screen ONLY with SRC_HS

# ---- chapter 5 (V · ONE RESTAURANT'S CHECKS): the illustrative example
EX_SALES_S = "$4M"                                     # "four million dollars of food a year"
US_AVG_S = f"${us_avg_sales / 1e6:.2f}M"               # "$3.99M": "close to the average for a franchised US restaurant"
assert US_AVG_S == "$3.99M"
US_FEE_S = f"{us_fee_rate * 100:.1f}%"                 # "14.2%"
assert US_FEE_S == "14.2%"
ROY_OLD_S, ROY_NEW_S, AD_S, RENT_RATE_S = PCT(ROYALTY_OLD), PCT(ROYALTY_NEW), PCT(AD_MIN), "≈ " + PCT(EX_RENT_RATE)
assert (ROY_OLD_S, ROY_NEW_S, AD_S, RENT_RATE_S) == ("4%", "5%", "4%", "≈ 10%")
INITIAL_FEE_S = USD(INITIAL_FEE)                       # "$45,000"
EX_ROY_S, EX_RENT_S, EX_ADS_S = K(ex_royalty), K(ex_rent), K(ex_ads)   # "$160K", "$400K", "$160K"
EX_LEFT_S, EX_TO_MCD_S = f"${ex_left / 1e6:.2f}M", K(ex_to_mcd)       # "$3.28M", "$560K"
EX_MONTH_S, EX_DAY_S = USD(ex_month), USD(ex_day)      # "$46,667" ("about forty-seven thousand"), "$1,534"
assert (EX_ROY_S, EX_RENT_S, EX_ADS_S, EX_LEFT_S, EX_TO_MCD_S, EX_MONTH_S, EX_DAY_S) == \
    ("$160K", "$400K", "$160K", "$3.28M", "$560K", "$46,667", "$1,534")
EX_STACK_S = PCT(ex_stack)                             # "18%" (lesson three)
assert EX_STACK_S == "18%"

# ---- chapter 6 (VI · WHEN SALES FALL) and the lessons
CO_SALES_20_S, RENT_20_S, FR_REV_20_S = PCT(-co_sales_2020), PCT(-rent_2020), PCT(-fr_rev_2020)   # "14%", "9%", "8%"
CO_M_20_S, FR_M_20_S = PCT(-co_m_2020), PCT(-fr_m_2020)                                         # "30%", "10%"
assert (CO_SALES_20_S, RENT_20_S, FR_REV_20_S, CO_M_20_S, FR_M_20_S) == ("14%", "9%", "8%", "30%", "10%")
RENTS_S = {y: B(v) for y, v in RENTS.items()}          # $7.5B ... $10.4B (2019-2025)
assert RENTS_S[2019] == "$7.5B" and RENTS_S[2020] == "$6.8B" and RENTS_S[2025] == "$10.4B"
MIN_RENT_YR_S, MIN_RENT_TOTAL_S = "≈ $3B A YEAR", B(MIN_RENT_TOTAL)     # 2026 $3.0B, 2027 $2.9B; "$31.5B" in all
assert MIN_RENT_TOTAL_S == "$31.5B" and B(MIN_RENT_2026) == "$3.0B" and B(MIN_RENT_2027) == "$2.9B"
RISK_QUOTE = "RELIES TO A LARGE DEGREE ON THE FINANCIAL SUCCESS AND COOPERATION OF OUR FRANCHISEES"   # the 10-K's words
EVM_S, EVM_SHARE_S = "15%+ OFF", "HALF"                # Extra Value Meals at least 15% off; McDonald's covered half
assert EVM_DISCOUNT == 0.15 and EVM_COMPANY_SHARE == 0.5
L1_S = (CO_SHARE_REV_S, CO_SHARE_MARGIN_S)             # lesson one: 36% of revenue, ≈ 9% of restaurant margin

# ---- the voice's spans (every spoken number in script.json, checked here)
assert FEES["rent"] > REV["company"]                   # line 33 "Rent even topped the combined sales of all the restaurants McDonald's runs itself"
assert -0.09 < rent_2020 < -0.085 and -0.14 < co_sales_2020 < -0.13   # lines 86-87 ("fell only about nine percent")
assert 0.355 < co_share_rev < 0.365 and EX_STACK_S == "18%"           # lessons one and three
assert CO_FIG == 1.5 and FR_FIG == 20                  # line 11-12 ("over two million", "about a hundred and fifty thousand")
assert ROYALTY_NEW == 0.05 and ROYALTY_OLD == 0.04     # line 69 ("five percent for new ones since twenty twenty-four":
                                                       # [RD] from Jan 1, 2024)

assert 43_000 < franchised_units < 43_500 and 2_000 < UNITS["company"] < 2_050   # line 26 "about forty-three thousand
                                                       # restaurants it doesn't run, and sales from two thousand it does"
assert 0.11 < conv_rent_rate < 0.112                   # line 80 "rent worldwide was about eleven percent of conventional
                                                       # franchisees' sales" (the old spec's own cross-check)
assert abs(fr_occ_2020 - fr_occ_2019) < 10             # line 95 "the landlord's own costs barely moved" ($2,201M -> $2,207M)

# ---- the chapter titles (the J plates) and payoffs (the U plates, laser-engraved at each chapter's end)
CHAPTERS = {1: ("I", "WHO RUNS THE RESTAURANTS", "END OF 2025 · MCDONALD'S 10-K"),
            2: ("II", "WHERE THE MONEY COMES FROM", "2025 REVENUE"),
            3: ("III", "WHAT IT KEEPS", "RESTAURANT MARGINS · 2025"),
            4: ("IV", "THE LANDLORD UNDER THE ARCHES", "LAND AND BUILDINGS · END OF 2025"),
            5: ("V", "ONE RESTAURANT'S CHECKS", "AN ILLUSTRATIVE EXAMPLE"),
            6: ("VI", "WHEN SALES FALL", "AND THREE LESSONS")}
PAYOFF = {1: ("I · WHO RUNS IT", UNITS_TOTAL_S + " RESTAURANTS · " + FR_SHARE_S + " FRANCHISED",
              "MCDONALD'S REVENUE: " + CENTS_S + " OF EACH $1 SPENT"),
          2: ("II · WHERE IT COMES FROM", "RENT " + RENT_S + " · ROYALTIES " + ROY_S, "RENT > SALES OF ITS OWN RESTAURANTS"),
          3: ("III · WHAT IT KEEPS", "15% VS " + FR_MARGIN_PCT_S + " MARGIN", FR_SHARE_MARGIN_S + " OF THE MARGIN FROM FRANCHISEES"),
          4: ("IV · THE LANDLORD", LAND_S + " OF THE LAND · " + BLDG_S + " OF THE BUILDINGS", "IT KEEPS THE SITE AFTER " + TERM_S),
          5: ("V · ONE RESTAURANT", EX_TO_MCD_S + " A YEAR · " + EX_DAY_S + " A DAY", "PAID ON SALES, NOT PROFIT"),
          6: ("VI · STEADY, NOT SAFE", "RENT −" + RENT_20_S + " WHEN SALES FELL " + CO_SALES_20_S, "ONLY AS STRONG AS ITS TENANTS")}
assert PAYOFF[1][1] == "45,356 RESTAURANTS · ≈ 95% FRANCHISED" and PAYOFF[5][1] == "$560K A YEAR · $1,534 A DAY"
assert round(co_margin_pct * 100) == 15                # "15% VS 84%" (14.7% rounds to 15)
DISCLAIMER = "Figures: McDonald's 10-K filings · the example restaurant is illustrative · not investment advice · not affiliated with McDonald's"

# ==================================================================== film-only checks (stage 2, 25 Dec 2026: chapters II-III)
# Arithmetic on the figures above only (no new source); every rounding the screen shows is asserted here.
# ---- chapter 2 (II · WHERE THE MONEY COMES FROM)
INIT_SLIVER_BLK = INIT_BLK                             # the initial fees: 0.088 of one block (2C / 2D)
assert INIT_SLIVER_BLK < 0.1                           # "LESS THAN 1/10 OF ONE BLOCK"
INIT_SHARE_FEES = FEES["initial"] / REV["franchised"]  # 0.53 % of the franchise fees
INIT_SHARE_FEES_S = "≈ " + f"{INIT_SHARE_FEES * 100:.1f}%"
assert INIT_SHARE_FEES_S == "≈ 0.5%"
OTHER_SHARE = REV["other"] / REV["total"]              # 2.4 % of revenue
OTHER_SHARE_S = "≈ " + PCT(OTHER_SHARE)
assert OTHER_SHARE_S == "≈ 2%"
assert abs(fr_share_rev + co_share_rev + OTHER_SHARE - 1) < 1e-9
RENT_TENTHS = rent_share_total * 10                    # 3.88 of every 10 revenue dollars ("nearly four in ten")
RENT_TENTHS_S = f"{RENT_TENTHS:.1f}"
assert RENT_TENTHS_S == "3.9" and 3.8 < RENT_TENTHS < 4.0
RENT_GT_CO_S = B(RENT_GT_CO)                           # "$0.8B": rent above the sales of the restaurants it runs (2F)
assert RENT_GT_CO_S == "$0.8B"
# ---- chapter 3 (III · WHAT IT KEEPS)
# its own restaurants as one stack of white blocks (3A-3B): from the top, food & paper, staff, occupancy & other come off;
# what stays is the margin (9,690 - 3,006 - 2,905 - 2,358 = 1,421: the 10-K's own figure is 1,422, each line rounded)
CO_TOP = CO_BLK
CO_FOOD_AT = CO_TOP - blocks(CO_COSTS["food"])         # 6.684
CO_STAFF_AT = CO_FOOD_AT - blocks(CO_COSTS["payroll"])  # 3.779
CO_OCC_AT = CO_STAFF_AT - blocks(CO_COSTS["occupancy"])  # 1.421 = what is left
assert abs(CO_OCC_AT - blocks(CO_MARGIN)) <= 0.002 and B(CO_OCC_AT * BLOCK) == CO_MARGIN_S == "$1.4B"
CO_ROUND_NOTE = ("EACH LINE ROUNDED IN THE 10-K: THEY ADD TO " + N(REV["company"] - sum(CO_COSTS.values())) + ", NOT "
                 + N(CO_MARGIN))                     # the sheet's note (3B)
assert REV["company"] - sum(CO_COSTS.values()) == 1_421 and CO_MARGIN == 1_422
CO_PCT_ROUND_S = f"{round(co_margin_pct * 100)}%"      # "15%" (14.7 % rounded, as U3's payoff)
assert CO_PCT_ROUND_S == "15%"
CO_CENTS_S = f"≈ {round(co_margin_pct * 100)}¢"        # "≈ 15¢" of each $1 of its restaurants' sales
assert CO_CENTS_S == "≈ 15¢"
US_CO_M_S = {y: f"${v}M" for y, v in US_CO_MARGIN.items()}   # "$417M" (2024), "$360M" (2025)
US_CO_DROP_S = "−" + PCT(-us_co_m_change)              # "−14%"
assert US_CO_M_S == {2024: "$417M", 2025: "$360M"} and US_CO_DROP_S == "−14%"
FR_OCC_BLK, FR_MARGIN_BLK = blocks(FR_OCC), blocks(FR_MARGIN)   # 2.618, 13.93 (3D)
assert abs(FR_REV_BLK - FR_OCC_BLK - FR_MARGIN_BLK) < 1e-9
FR_WOOD_BLK = ROY_BLK + INIT_BLK                       # 6.106: royalties + initial fees (basswood) under the rent (teal)
TOTAL_MARGIN_S = B(TOTAL_MARGIN)                       # "$15.4B": all restaurant margin, 2025 (3F)
assert TOTAL_MARGIN_S == "$15.4B"
assert abs(fr_share_margin + CO_MARGIN / TOTAL_MARGIN - 1) < 1e-3
MARGIN_NOTE_NP = MARGIN_NOTE + " · NOT NET PROFIT"      # restaurant margins are before office costs, interest and tax

# ==================================================================== film-only checks (stage 3, 25 Dec 2026: chapters IV-V)
# Arithmetic on the figures above only (no new source); every rounding the screen shows is asserted here.
# ---- chapter 4 (IV · THE LANDLORD UNDER THE ARCHES)
LAND_PARCELS = round(LAND_OWNED * 100)                 # 4C: 10 x 10 parcels, ONE PARCEL = 1% OF THE SITES: 56 teal
BLDG_MODELS = round(BLDG_OWNED * 100)                  # 4C: 80 of the 100 buildings owned
assert (LAND_PARCELS, BLDG_MODELS) == (56, 80) and LAND_S == "56%" and BLDG_S == "80%"
LEASE_YEARS = TERM_YEARS                               # [K25] (old spec docstring): "restaurant leases generally 20 years",
LEASE_S = "≈ " + f"{LEASE_YEARS} YEARS"                # the same 20 as the franchise term (line 60 "around twenty years")
assert LEASE_YEARS == 20 and LEASE_S == "≈ 20 YEARS"
CONTROL_QUOTE = "'MAINTAINS CONTROL OF THE UNDERLYING REAL ESTATE AND BUILDING'"   # [K25] the 10-K's words (old spec docstring)
# 4D: property at cost on ONE scale (ONE BLOCK = $1 BILLION)
PPE_LAND_BLK, PPE_BOWN_BLK, PPE_BLEASE_BLK = blocks(PPE["land"]), blocks(PPE["bldg_owned_land"]), blocks(PPE["bldg_leased_land"])
PPE_EQOTH = PPE["equipment"] + PPE["other"]            # equipment, signs, seating + other: shown as one pile
PPE_EQOTH_BLK = blocks(PPE_EQOTH)                      # 3.413
PPE_EQOTH_S, PPE_COST_S = B(PPE_EQOTH), B(PPE_COST)    # "$3.4B", "$49.3B"
assert (PPE_EQOTH_S, PPE_COST_S) == ("$3.4B", "$49.3B")
assert abs(PPE_LAND_BLK + PPE_BOWN_BLK + PPE_BLEASE_BLK + PPE_EQOTH_BLK - blocks(PPE_COST)) < 1e-9
assert round(sum(round(blocks(v), 1) for v in (PPE["land"], PPE["bldg_owned_land"], PPE["bldg_leased_land"], PPE_EQOTH)), 1) \
    == round(PPE_COST / 1e3, 1)                        # the four rounded piles (8.2 + 22.2 + 15.5 + 3.4) add to the rounded total
# 4E: net property in a tower of all assets (ONE BLOCK = $1 BILLION)
ASSETS_BLK, PPE_NET_BLK = blocks(ASSETS), blocks(PPE_NET)   # 59.515, 28.241
HALF_BLK = ASSETS_BLK / 2                              # the half-height line: 29.76
assert PPE_NET_BLK < HALF_BLK and PPE_NET_BLK / ASSETS_BLK == ppe_share_assets   # "nearly half": just under the line
DEPREC_S = B(PPE_COST - PPE_NET)                       # "$21.0B" of depreciation (at cost $49.3B -> net $28.2B)
assert DEPREC_S == "$21.0B"
# ---- chapter 5 (V · ONE RESTAURANT'S CHECKS): the illustrative example
SPACE_S = "ONE SPACE = " + USD(SPACE) + " OF SALES"   # "ONE SPACE = $10,000 OF SALES"
assert SPACE_S == "ONE SPACE = $10,000 OF SALES"
EX_N = {k: int(v) for k, v in EX_SPACES.items()}       # 400 = 16 + 40 + 16 + 328 spaces
assert EX_N["royalty"] + EX_N["rent"] + EX_N["ads"] + EX_N["left"] == EX_N["sales"] == 400
assert EX_N["royalty"] * SPACE == ex_royalty and EX_N["rent"] * SPACE == ex_rent and EX_N["ads"] * SPACE == ex_ads
assert EX_N["left"] * SPACE == ex_left
EX_CUT = ex_to_mcd / EX_SALES                          # McDonald's part: 4% royalty + ≈ 10% rent = 14% of sales
EX_CUT_S = PCT(EX_CUT)
assert EX_CUT_S == "14%" and abs(EX_CUT - (ROYALTY_OLD + EX_RENT_RATE)) < 1e-12
EX_MCD_SPACES = EX_N["royalty"] + EX_N["rent"]         # 56 spaces = $560K
assert EX_MCD_SPACES * SPACE == ex_to_mcd
MONTHS, DAYS = 12, 365                                 # a year
assert ex_month == ex_to_mcd / MONTHS and ex_day == ex_to_mcd / DAYS
US_FR_REV_S = B(US_FR_REV, 2)                          # "$7.37B": everything US franchisees paid McDonald's, 2025
US_FR_SALES_S = B(US_FR_SALES)                         # "$51.9B": US franchisees' sales, 2025
CONV_SALES_S = B(CONV_SALES)                           # "$93.8B": conventional franchisees' sales (all markets), 2025
CONV_RENT_S = "≈ " + PCT(conv_rent_rate)               # "≈ 11%" (line 80's cross-check)
assert (US_FR_REV_S, US_FR_SALES_S, CONV_SALES_S, CONV_RENT_S) == ("$7.37B", "$51.9B", "$93.8B", "≈ 11%")
assert f"{(US_FR_REV / US_FR_SALES) * 100:.1f}%" == US_FEE_S == "14.2%"
US_REST_S, US_FR_SHARE_S = N(US_RESTAURANTS), PCT(US_FR_SHARE)   # "13,706" US restaurants, "95%" franchised (the average's base)
assert (US_REST_S, US_FR_SHARE_S) == ("13,706", "95%") and f"${us_avg_sales / 1e6:.2f}M" == US_AVG_S
ROY_NEW_FROM = "JAN 1, 2024"                           # [RD]: 5% for new US franchised restaurants from Jan 1, 2024
AD_FDD_S = "NOT LESS THAN " + AD_S + " OF SALES"       # [FDD]: advertising "not less than 4%" of gross sales
assert AD_FDD_S == "NOT LESS THAN 4% OF SALES"
EX_SALES_LONG_S = USD(EX_SALES)                        # "$4,000,000" (= 400 spaces x $10,000)
assert EX_SALES_LONG_S == "$4,000,000" and EX_N["sales"] * SPACE == EX_SALES and EX_SALES_S == "$4M"
assert abs(ex_day - 1_500) < 50                         # 1B's ticket "≈ $1,500 A DAY" is $1,534 (punched on lot 5E)
SRC_HS_IDEA = "RAY KROC, 'GRINDING IT OUT' (1977) · CHICAGO TRIBUNE OBITUARY (OCT 6, 1992)"   # [HS]: his idea, first president

# ==================================================================== film-only checks (stage 4, 25 Dec 2026: chapter VI and the finale)
# Arithmetic on the figures above only (no new source); every rounding the screen shows is asserted here.
# ---- 6A: the pandemic year, 2020 VS 2019 (the voice says "the pandemic year"; the screen says 2020 VS 2019), [K20]
# five rows of blocks on ONE scale (ONE BLOCK = $1 BILLION): 2019 in pencil, 2020 in its material
Y20 = {"sales": (CO_SALES[2019], CO_SALES[2020]), "rent": (RENTS[2019], RENTS[2020]), "co_m": (CO_M[2019], CO_M[2020]),
       "fr_m": (FR_M[2019], FR_M[2020]), "occ": (fr_occ_2019, fr_occ_2020)}
Y20_BLK = {k: (blocks(a), blocks(b)) for k, (a, b) in Y20.items()}
Y20_DROP_S = {"sales": "−" + CO_SALES_20_S, "rent": "−" + RENT_20_S, "co_m": "−" + CO_M_20_S, "fr_m": "−" + FR_M_20_S}
assert Y20_DROP_S == {"sales": "−14%", "rent": "−9%", "co_m": "−30%", "fr_m": "−10%"}
Y20_S = {"sales": (B(CO_SALES[2019]), B(CO_SALES[2020])), "rent": (B(RENTS[2019]), B(RENTS[2020])),
         "co_m": (B(CO_M[2019], 2), B(CO_M[2020], 2)), "fr_m": (B(FR_M[2019], 2), B(FR_M[2020], 2)),
         "occ": (B(fr_occ_2019, 2), B(fr_occ_2020, 2))}
assert Y20_S == {"sales": ("$9.4B", "$8.1B"), "rent": ("$7.5B", "$6.8B"), "co_m": ("$1.66B", "$1.16B"),
                 "fr_m": ("$9.46B", "$8.52B"), "occ": ("$2.20B", "$2.21B")}
assert (fr_occ_2019, fr_occ_2020) == (2_201, 2_207)      # franchised occupancy: "barely moved" (+0.3 %)
assert abs(fr_occ_2020 / fr_occ_2019 - 1) < 0.005
FR_REV_20_NOTE = "ALL FRANCHISED REVENUES −" + FR_REV_20_S     # rent + royalties + fees: −8% (a note)
assert FR_REV_20_NOTE == "ALL FRANCHISED REVENUES −8%"
# ---- 6B: the rent skyline 2019-2025 and the floor (minimum rents under existing conventional franchise deals) [K25]
RENT_YR_BLK = {y: blocks(v) for y, v in RENTS.items()}   # 7.50, 6.84, 8.38, 9.05, 9.84, 10.02, 10.44 blocks
assert max(RENT_YR_BLK.values()) == RENT_BLK and RENT_YR_BLK[2025] == RENT_BLK
assert [RENTS_S[y] for y in range(2019, 2026)] == ["$7.5B", "$6.8B", "$8.4B", "$9.0B", "$9.8B", "$10.0B", "$10.4B"]
MIN_RENT_BLK = {2026: blocks(MIN_RENT_2026), 2027: blocks(MIN_RENT_2027)}     # 3.045, 2.943 blocks: the floor
MIN_RENT_YR = {2026: B(MIN_RENT_2026), 2027: B(MIN_RENT_2027)}
assert MIN_RENT_YR == {2026: "$3.0B", 2027: "$2.9B"} and MIN_RENT_YR_S == "≈ $3B A YEAR"
FLOOR_BLK = 3.0                                          # the floor line drawn at ≈ 3 blocks ("about three billion a year")
assert all(abs(v - FLOOR_BLK) < 0.1 for v in MIN_RENT_BLK.values())
assert MIN_RENT_TOTAL_S == "$31.5B"
# ---- 6C: the risk factor (the 10-K's own words) and the value-menu timeline, both sides [K25] [CNBC] [Q325]
RISK_SRC = "MCDONALD'S 10-K FOR 2025 · RISK FACTORS · " + RECREATION
VM_TIMELINE = [   # (date, title, sub, source, side)  side: 'wood' = the franchisees, 'white2' = McDonald's
    ("MAY 2024", "FRANCHISEES WARN ON THE $5 MEAL DEAL", "NOT SUSTAINABLE WITHOUT COMPANY INVESTMENT",
     "NATIONAL OWNERS ASSOCIATION · " + SRC_CNBC, "wood"),
    ("SEP 8, 2025", "VALUE MEALS BACK: " + EVM_S, "VS BUYING THE SAME ITEMS ONE BY ONE", SRC_FORTUNE, "white2"),
    ("SEP–DEC 2025", "MCDONALD'S PAYS " + EVM_SHARE_S + " THE DISCOUNT", "IT CO-INVESTS WITH ITS FRANCHISEES",
     "Q3 2025 CALL · NOV 5, 2025", "white2"),
    ("Q1 2026", "SMALLER SUPPORT, THEN NONE", "AS SET OUT ON THE SAME CALL", "Q3 2025 CALL · NOV 5, 2025", "white2"),
]
assert EVM_S == "15%+ OFF" and EVM_SHARE_S == "HALF" and EVM_DISCOUNT == 0.15 and EVM_COMPANY_SHARE == 0.5
CEO_LINE = "THE CEO: FEWER VISITS FROM LOW-INCOME DINERS"  # [Q325] QSR traffic from lower-income consumers "declining
                                                       # nearly double digits" (Q3 2025): the voice says the figure
# ---- 6E: lesson one: what it keeps (its own restaurants: 36% of revenue, ≈ 9% of restaurant margin) [K25]
L1_REV_FRAC, L1_MARGIN_FRAC = co_share_rev, CO_MARGIN / TOTAL_MARGIN       # 0.360, 0.093
assert (PCT(L1_REV_FRAC), "≈ " + PCT(L1_MARGIN_FRAC)) == L1_S == ("36%", "≈ 9%")
assert abs(L1_MARGIN_FRAC - (1 - fr_share_margin)) < 1e-3
# ---- 6F: lesson three: 5D's car park repainted (royalty 16 + rent 40 + advertising 16 = 72 of 400 spaces = 18%)
L3_SPACES = EX_N["royalty"] + EX_N["rent"] + EX_N["ads"]
L3_S = str(L3_SPACES) + " OF " + str(EX_N["sales"]) + " SPACES"
assert L3_SPACES == 72 and abs(L3_SPACES / EX_N["sales"] - ex_stack) < 1e-12 and EX_STACK_S == "18%" and L3_S == "72 OF 400 SPACES"
L3_SUM_S = ROY_OLD_S + " + " + RENT_RATE_S + " + " + AD_S + " = " + EX_STACK_S
assert L3_SUM_S == "4% + ≈ 10% + 4% = 18%"
