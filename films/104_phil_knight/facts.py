"""104_phil_knight: every figure the film may say or show.

REMAKE of 062_phil_knight (owner order, 15 Dec 2026: no new research). The constants, their source comments and the
asserts are copied from pipeline/specs/062_phil_knight.py; nothing is added. Importing this module (or running it)
re-runs the old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to the
old constants, so a typo cannot reach the picture.

The old spec's caution is kept: the $8,000 is "that first year" with NO year attached (the memoir's publisher says
1963, other sources date the Bowerman partnership to Jan 25, 1964), so no year is shown or spoken with it. The
$8,000 and the $46.4 billion are not inflation-adjusted (said in the description). Nike's figure is revenue for the
twelve months ended May 31, 2026 (its fiscal 2026), dated wherever it appears."""

# ---------------------------------------------------------------- sourced facts (verbatim from the old spec)
# Shoe Dog (Phil Knight, 2016), publisher's description as carried by Stanford GSB alumni books page
# ("Shoe Dog: A Memoir by the Creator of Nike", checked 2026-12-02): "Phil Knight borrowed fifty dollars from his
# father and launched a company"; "Selling the shoes from the trunk of his Plymouth Valiant, Knight grossed $8,000
# that first year, 1963." (Other sources date the partnership with Bill Bowerman to Jan 25, 1964, so the Short
# says "that first year" and gives no year for the $8,000.)
LOAN = 50
FIRST_YEAR_SALES = 8_000
# Wikipedia "Phil Knight", citing University of Virginia "Nike History and Timeline" and KGW: Tiger shoes made by
# Onitsuka Co. (Kobe, Japan) for which Knight got western US distribution rights (Nov 1962); he worked as a
# Certified Public Accountant (Coopers & Lybrand, then Price Waterhouse) while the business grew; "By 1969" he could
# work full-time for Blue Ribbon Sports. First sales at track meets from his Plymouth Valiant.
TIGER_YEAR, FULL_TIME_YEAR = 1962, 1969
# Wikipedia "Nike, Inc." (history section): tensions with Onitsuka grew in 1971 and the relationship ended in 1972;
# the Swoosh was first used in 1971 and the first Nike-branded shoes were ordered in 1971.
SPLIT_YEAR = 1972
# NIKE, Inc. Q4 FY2026 results, Form 8-K exhibit 99.1 (SEC EDGAR, June 30, 2026): "Full year revenues were $46.4
# billion" (income statement: $46,398 million for the twelve months ended May 31, 2026).
REVENUE_FY26 = 46_398e6

# ---------------------------------------------------------------- the old spec's checks behind spoken / shown claims
assert LOAN == 50                                             # "a fifty dollar loan from Dad"
assert FIRST_YEAR_SALES == 8000                               # "about eight thousand dollars"
assert round(REVENUE_FY26 / 1e9, 1) == 46.4                   # "forty-six point four billion dollars"
assert int(REVENUE_FY26 / 1e9) == 46                          # hook: "forty-six billion a year"
assert FULL_TIME_YEAR - TIGER_YEAR >= 5                       # "kept a day job for years"
assert SPLIT_YEAR == 1972                                     # "in nineteen seventy-two, that deal ended"

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
REV_BN = REVENUE_FY26 / 1e9                                   # 46.398
assert REV_BN > 46                                            # line 2: "over forty-six billion dollars a year"
assert round(REV_BN, 1) == 46.4                               # line 12: "forty-six point four billion dollars"
assert abs(REVENUE_FY26 / 1e6 - 46_398) < 1e-6               # the income statement figure, $46,398 million
assert FULL_TIME_YEAR == 1969                                 # line 7: "By nineteen sixty-nine ... full-time"
assert TIGER_YEAR < FULL_TIME_YEAR < SPLIT_YEAR               # story order: rights 1962, full-time 1969, split 1972

# ---------------------------------------------------------------- what the film puts on screen
LOAN_TXT = f"${LOAN}"                                         # "$50"
SALES_TXT = f"${FIRST_YEAR_SALES:,}"                          # "$8,000" (shown as ABOUT $8,000, FIRST YEAR; no year)
REV_TXT = f"${REV_BN:.1f}"                                    # "$46.4" (+ BILLION)
REV_FULL_TXT = REV_TXT + " BILLION"                           # "$46.4 BILLION"
REV_M_TXT = f"${REVENUE_FY26 / 1e6:,.0f} MILLION"             # "$46,398 MILLION" (8-K income statement)
FY_TXT = "12 MONTHS TO MAY 31, 2026"                          # Nike's fiscal 2026
FY_SHORT_TXT = "FISCAL 2026"
YEAR_TO_TXT = "YEAR TO MAY 31, 2026"
SRC_8K_TXT = "NIKE FORM 8-K, 30 JUN 2026"
SRC_BOOK_TXT = "SHOE DOG, PHIL KNIGHT'S MEMOIR (2016)"
SRC_BOOK_SHORT = "SHOE DOG (2016)"
TIGER_TXT = f"NOV {TIGER_YEAR}"                               # "NOV 1962": western US rights to sell Tiger shoes
FULL_TIME_TXT = f"BY {FULL_TIME_YEAR}"                        # "BY 1969" (the source's words: "By 1969")
SPLIT_TXT = f"{SPLIT_YEAR}"                                   # "1972"
assert (LOAN_TXT, SALES_TXT, REV_TXT, REV_FULL_TXT, REV_M_TXT) == ("$50", "$8,000", "$46.4", "$46.4 BILLION",
                                                                   "$46,398 MILLION")
assert (TIGER_TXT, FULL_TIME_TXT, SPLIT_TXT) == ("NOV 1962", "BY 1969", "1972")
assert int(REV_TXT[1:].split(".")[0]) == 46 and float(REV_TXT[1:]) > 46       # the hook's "over forty-six billion"
assert int(SALES_TXT[1:].replace(",", "")) == FIRST_YEAR_SALES and int(LOAN_TXT[1:]) == LOAN
assert "1963" not in SALES_TXT and "1964" not in SALES_TXT   # the old caution: no year on the $8,000

if __name__ == "__main__":
    print(f"{LOAN_TXT} loan, {SALES_TXT} first year -> {REV_FULL_TXT} revenue ({REV_M_TXT}, {FY_TXT}); "
          f"Tiger rights {TIGER_TXT}, full-time {FULL_TIME_TXT}, Onitsuka deal ended {SPLIT_TXT}")
