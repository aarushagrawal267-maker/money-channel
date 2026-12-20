"""112_mcdonalds_rent: every figure the film may say or show.

REMAKE of 056_mcdonalds_rent (owner order, 15 Dec 2026: no new research). The sourced facts (McDonald's Corporation
Form 10-K for 2025, filed Feb 24, 2026; Q4 / full-year 2025 results release, Feb 11, 2026) and the asserts are copied
from pipeline/specs/056_mcdonalds_rent.py; nothing is added. Importing this module (or running it) re-runs the old
checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to the computed values,
so a typo cannot reach the picture.

The plat's unit charts are drawn from these numbers too: 20 lots of 5% (19 franchised), two 5 x 5 grids of 4%
(14 lots of land, 20 buildings), parcels whose lengths are the dollars on one scale, and one margins parcel cut
where 91% falls."""

# ---------------------------------------------------------------- sourced facts (old spec, verbatim)
# McDonald's Corp. Form 10-K for 2025 (filed Feb 24, 2026, SEC EDGAR accession 0000063908-26-000035), $ millions.
# Franchise Arrangements note, "Revenues from franchised restaurants consisted of": Rents 10,442; Royalties 6,018;
# Initial fees 88; total 16,548 (2024: 10,017 / 5,606 / 92 / 15,715).
RENT, ROYALTIES, INITIAL_FEES, FRANCHISED_REV = 10_442e6, 6_018e6, 88e6, 16_548e6
# Consolidated statement of income: sales by Company-owned and operated restaurants 9,690; total revenues 26,885.
COMPANY_OP_SALES, TOTAL_REV = 9_690e6, 26_885e6
# MD&A "Restaurant margins": franchised $13,930M; Company-owned and operated $1,422M (= 9,690 sales - 8,268 expenses,
# also in the Q4/FY2025 results release, Feb 11, 2026).
FRANCHISED_MARGIN, COMPANY_OP_MARGIN = 13_930e6, 1_422e6
COMPANY_OP_EXPENSES = 8_268e6
# Business description: "Of the 45,356 McDonald's restaurants at year-end 2025, approximately 95% were franchised."
RESTAURANTS, FRANCHISED_SHARE = 45_356, 95
# MD&A: "As of December 31, 2025 and 2024, the Company owned approximately 56% of the land and approximately 80% of
# the buildings for restaurants in its consolidated markets." Conventional franchise: "the Company generally owns or
# secures a long-term lease on the land and building for the restaurant location".
LAND_OWNED, BUILDINGS_OWNED = 56, 80
YEAR = 2025

# ---------------------------------------------------------------- the old spec's checks (verbatim)
assert abs(RENT + ROYALTIES + INITIAL_FEES - FRANCHISED_REV) < 1e6          # note ties out
assert abs(COMPANY_OP_SALES - COMPANY_OP_EXPENSES - COMPANY_OP_MARGIN) < 1e6
assert RENT > 10e9 and round(RENT / 1e9, 1) == 10.4                         # "over ten billion" / "ten point four billion"
assert round(ROYALTIES / 1e9) == 6                                         # "six billion in royalties"
assert RENT > ROYALTIES                                                    # "rent is the bigger check"
assert 45_000 < RESTAURANTS < 46_000                                       # on screen: 45,356 restaurants
assert RENT > COMPANY_OP_SALES                                             # twist: rent > sales of its own restaurants
assert round(COMPANY_OP_SALES / 1e9, 1) == 9.7
share_margin = FRANCHISED_MARGIN / (FRANCHISED_MARGIN + COMPANY_OP_MARGIN)
assert round(share_margin * 100) == 91                                      # "about ninety one percent" / 91%
rent_share_rev = RENT / TOTAL_REV
assert 0.38 < rent_share_rev < 0.40                                        # description: "almost 40% of all revenue"

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert YEAR == 2025                                                        # line 1  "In twenty twenty-five"
assert round(RENT / 1e9, 1) == 10.4                                        # lines 1, 7 "ten point four billion"
assert FRANCHISED_SHARE == 95                                              # line 3  "about ninety-five percent"
assert round(RESTAURANTS, -3) == 45_000                                    # line 3  "its forty-five thousand restaurants"
assert LAND_OWNED > 50 and BUILDINGS_OWNED > 50                            # line 5  "over half the land and most buildings"
assert round(ROYALTIES / 1e9) == 6                                         # line 7  "six billion dollars"
assert RENT > COMPANY_OP_SALES                                             # line 8  "rent beats the sales of every restaurant
                                                                           #          McDonald's runs itself"
assert round(COMPANY_OP_SALES / 1e9, 1) == 9.7                             # line 9  "nine point seven billion"
assert round(share_margin * 100) == 91                                     # line 10 "about ninety-one percent"


def bn(v, d=1):
    return f"${v / 1e9:.{d}f}B"


# ---------------------------------------------------------------- what the film puts on screen
YEAR_TXT = str(YEAR)                                   # "2025"
RENT_TXT = bn(RENT)                                    # "$10.4B"
ROY_TXT = bn(ROYALTIES)                                # "$6.0B"
SALES_TXT = bn(COMPANY_OP_SALES)                       # "$9.7B"
REST_TXT = f"{RESTAURANTS:,}"                          # "45,356"
FR_TXT = f"{FRANCHISED_SHARE}%"                        # "95%"
LAND_TXT = f"{LAND_OWNED}%"                            # "56%"
BLD_TXT = f"{BUILDINGS_OWNED}%"                        # "80%"
MFR_TXT = bn(FRANCHISED_MARGIN)                        # "$13.9B"
MCO_TXT = bn(COMPANY_OP_MARGIN)                        # "$1.4B"
MSHARE_TXT = f"{round(share_margin * 100)}%"           # "91%"
SRC_TXT = "McDONALD'S 2025 FORM 10-K"
DISCLAIMER_TXT = "McDONALD'S 2025 10-K · NOT FINANCIAL ADVICE · NOT AFFILIATED"

assert (RENT_TXT, ROY_TXT, SALES_TXT) == ("$10.4B", "$6.0B", "$9.7B")
assert (REST_TXT, FR_TXT, LAND_TXT, BLD_TXT) == ("45,356", "95%", "56%", "80%")
assert (MFR_TXT, MCO_TXT, MSHARE_TXT) == ("$13.9B", "$1.4B", "91%")

# ---------------------------------------------------------------- the plat's unit charts (drawn to scale)
LOTS_B = 20                                            # block B: one lot = 5% of the restaurants
FR_LOTS = round(LOTS_B * FRANCHISED_SHARE / 100)       # 19 lots franchised, 1 company-run
assert FR_LOTS == 19 and FR_LOTS / LOTS_B == FRANCHISED_SHARE / 100
GRID_D = 25                                            # block D: one square = 4%
LAND_SQ = round(GRID_D * LAND_OWNED / 100)             # 14 of 25
BLD_SQ = round(GRID_D * BUILDINGS_OWNED / 100)         # 20 of 25
assert (LAND_SQ, BLD_SQ) == (14, 20)
assert LAND_SQ / GRID_D == LAND_OWNED / 100 and BLD_SQ / GRID_D == BUILDINGS_OWNED / 100
# parcels (block E): length = dollars on one scale, in $ billions
PARCEL_B = {"royalties": ROYALTIES / 1e9, "rent": RENT / 1e9, "sales": COMPANY_OP_SALES / 1e9}
assert PARCEL_B["rent"] > PARCEL_B["sales"] > PARCEL_B["royalties"]
# the margins parcel (block F) is cut where the franchised share ends
MARGIN_CUT = share_margin                              # 0.9074

if __name__ == "__main__":
    print(f"rent {RENT / 1e9:.3f}B royalties {ROYALTIES / 1e9:.3f}B sales {COMPANY_OP_SALES / 1e9:.3f}B; "
          f"rent/total rev {rent_share_rev:.1%}; franchised share of restaurant margins {share_margin:.2%}")
    print(RENT_TXT, ROY_TXT, SALES_TXT, REST_TXT, FR_TXT, LAND_TXT, BLD_TXT, MFR_TXT, MCO_TXT, MSHARE_TXT)
    print("lots", FR_LOTS, "/", LOTS_B, " land", LAND_SQ, "/", GRID_D, " buildings", BLD_SQ, "/", GRID_D)
