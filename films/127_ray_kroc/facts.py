"""127_ray_kroc: every figure the film may say or show.

REMAKE of 063_ray_kroc ("Did Ray Kroc Found McDonald's? The $2.7M Buyout"; owner order, 15 Dec 2026: no new
research). The sourced constants, their source comments and every assert are copied from
pipeline/specs/063_ray_kroc.py unchanged (only its print moved under __main__, so importing this file stays quiet in
the render workers); nothing is added but checks, spoken forms and the on-screen strings, all taken from the old
spec's own comments, script, visuals and description. Importing this module (or running it) re-runs the old checks.
The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to the constants, so a typo
cannot reach the picture.

The film's world is THE SODA FOUNTAIN AFTER CLOSING: a 1950s back bar of smoked mirror and engine-turned steel.
Two units, to scale and stated on screen:
  one soda GLASS = $1M of the buyout (line 6: $1M, $1M, $0.7M = 2.7 glasses)
  one DOT        = 1% of McDonald's restaurants (line 10: 95 of 100 dots = about 95% locally owned)"""

# ======================================================================== old spec 063, verbatim
# ---------------------------------------------------------------- sourced facts
# Wikipedia "Richard and Maurice McDonald" (citing McDonald's corporate history): the brothers bought eight Prince
# Castle Multimixers from Kroc, a salesman; he visited their San Bernardino restaurant in 1954 and they hired him as
# their franchise agent that year. Their 1948 redesign cut the menu to nine items (the "Speedee Service System").
MIXERS, VISIT_YEAR = 8, 1954
# Ray Kroc born Oct 5, 1902 (Wikipedia "Ray Kroc") -> 51 or 52 at the 1954 visit (spoken: "in his fifties").
KROC_BORN = 1902
# Marketplace (David Brancaccio interviewing Lisa Napoli, author of "Ray & Joan", Feb 9, 2017): the brothers asked
# for "$2.7 million", enough for "a million dollars" each plus $700,000 set aside for taxes; Harry Sonneborn found the
# money; Napoli says the brothers were "happy with" the buyout. Wikipedia "Ray Kroc" (citing American Dream Story /
# Entrepreneur 2008): "In 1961, he bought the company for $2.7 million".
BUYOUT_YEAR, BUYOUT = 1961, 2.7e6
EACH_AFTER_TAX, TAX_SET_ASIDE = 1.0e6, 0.7e6
# Wikipedia "Ray Kroc" (citing Kroc's memoir "Grinding It Out", 1977, p. 123, and American Dream Story): the brothers'
# original restaurant was "renamed the Big M because the brothers had neglected to retain rights to the name"; after
# Kroc opened a McDonald's nearby, "the Big M eventually closed".
# Disputed (description only, attributed): a claim by a McDonald brothers' nephew that Kroc promised an ongoing
# royalty on a handshake; Wikipedia says there is no evidence of this beyond that claim (its NYT citation, Kenneth
# Gilpin's 1998 obituary of Richard McDonald, supports only the next sentence: he reportedly said he had no regrets).
# Wikipedia "Richard and Maurice McDonald": the brothers said they were giving the original restaurant, "property and
# all, to the founding employees" (so it was left out of the sale; the brothers did not keep running it).
# Fact-check 2026-12-02: the Flickr source of kroc_multimixer_demo.jpg (taken 2022) gives no date for the scene, so
# the on-screen title no longer says 1951.
# McDonald's Q4 and full-year 2025 results release (Feb 11, 2026): "over 45,000 locations in over 100 countries";
# "Approximately 95% of McDonald's restaurants worldwide are owned and operated by independent local business owners";
# Global Systemwide sales "over $139 billion" in 2025.
LOCATIONS = 45_000
LOCAL_OWNED_SHARE = 0.95

# ---------------------------------------------------------------- checks behind spoken / shown claims
assert MIXERS == 8                                                  # "had bought eight"
assert VISIT_YEAR == 1954 and BUYOUT_YEAR == 1961                   # "nineteen fifty-four" / "nineteen sixty-one"
assert 51 <= VISIT_YEAR - KROC_BORN <= 52                           # "Kroc, in his fifties"
assert round(BUYOUT / 1e6, 1) == 2.7                                # "two point seven million"
assert abs(2 * EACH_AFTER_TAX + TAX_SET_ASIDE - BUYOUT) < 1         # "one million each, after tax"
assert LOCATIONS >= 45_000                                          # "over forty-five thousand"
assert LOCAL_OWNED_SHARE >= 0.9                                     # "mostly run by local owners"
# ======================================================================== end of the old spec's block

# ---------------------------------------------------------------- from the old spec's own source comments / visuals
MENU_ITEMS, REDESIGN_YEAR = 9, 1948        # comment: "Their 1948 redesign cut the menu to nine items"
COUNTRIES = 100                            # comment: "over 45,000 locations in over 100 countries"
DES_PLAINES_YEAR = 1955                    # old spec photo label: "Replica of his first store, Des Plaines (1955)"
MEMOIR_YEAR = 1977                         # comment: Kroc's memoir "Grinding It Out", 1977
NYT_YEAR, MARKETPLACE_YEAR = 1998, 2017    # comment: NYT obituary 1998; Marketplace, Feb 9, 2017
RESULTS_DATE = "FEB 11, 2026"              # comment: results release (Feb 11, 2026)
assert (MENU_ITEMS, REDESIGN_YEAR, COUNTRIES, DES_PLAINES_YEAR, MEMOIR_YEAR) == (9, 1948, 100, 1955, 1977)
assert REDESIGN_YEAR < VISIT_YEAR < DES_PLAINES_YEAR < BUYOUT_YEAR < MEMOIR_YEAR   # story time only moves forward

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert round(BUYOUT / 1e6, 1) == 2.7                       # lines 1, 5 "two point seven million"
assert VISIT_YEAR == 1954 and MIXERS == 8                  # line 2 "In nineteen fifty-four ... eight of his Multimixers"
assert MENU_ITEMS == 9                                     # line 3 "nine items, made fast"
assert 51 <= VISIT_YEAR - KROC_BORN <= 52                  # line 4 "Kroc, in his fifties"
assert BUYOUT_YEAR == 1961                                 # line 5 "In nineteen sixty-one"
assert EACH_AFTER_TAX == 1e6 and TAX_SET_ASIDE == 7e5      # line 6 "A million each after tax, plus seven hundred thousand"
assert 45_000 <= LOCATIONS < 46_000                        # line 10 "over forty-five thousand"
assert round(LOCAL_OWNED_SHARE * 100) == 95                # line 10 "about ninety-five percent locally owned"
assert MIXERS == 8                                         # line 12 "All from eight milkshake mixers"


# ---------------------------------------------------------------- what the film puts on screen
def musd(v):
    """$2.7M / $1M / $0.7M"""
    m = v / 1e6
    return f"${m:.0f}M" if abs(m - round(m)) < 1e-9 else f"${m:.1f}M"


BUYOUT_TXT = musd(BUYOUT)                                  # "$2.7M"
EACH_TXT = musd(EACH_AFTER_TAX)                            # "$1M"
TAX_TXT = musd(TAX_SET_ASIDE)                              # "$0.7M"
# A: frame 0 (the old spec's hook "Did Ray Kroc found McDonald's?" and its stat card)
Q1_TXT, Q2_TXT, Q3_TXT = "DID RAY KROC", "FOUND", "McDONALD'S?"
MIXER_TAG1_TXT, MIXER_TAG2_TXT = "HIS JOB:", "SELLING MILKSHAKE MIXERS"
BUY_SUB_TXT = f"THE BUYOUT, {BUYOUT_YEAR}"                 # under $2.7M (old stat label "... McDonald brothers, 1961")
# B: line 2
VISIT_TXT = str(VISIT_YEAR)                                # "1954"
MIXERS_TXT = str(MIXERS)                                   # "8"
MIXERS_SUB1_TXT, MIXERS_SUB2_TXT = "MULTIMIXERS", "BOUGHT FROM KROC"   # old spec label "One stand had bought 8 of them"
STAND1_TXT, STAND2_TXT = "ONE BURGER STAND", "IN SAN BERNARDINO"   # old spec: "found one burger stand"
P01_TXT = ("RAY KROC", "DEMONSTRATES", "THE MULTIMIXER")  # the museum print's own title, no year
P01_CREDIT_TXT = "PHOTO: MILST1 \u00b7 CC BY 2.0"
# C: line 3
BROS_TXT = "RICHARD & MAURICE McDONALD"
CITY_TXT = "SAN BERNARDINO, CALIFORNIA"
ITEMS_TXT = str(MENU_ITEMS)                                # "9"
ITEMS_SUB_TXT = "ITEMS ON THE MENU"
SPEEDEE_TXT = f"{REDESIGN_YEAR}: THE \u201cSPEEDEE SERVICE SYSTEM\u201d"
# D: line 4
WAS_TXT = "MIXER SALESMAN"
NOW1_TXT, NOW2_TXT = "FRANCHISE", "AGENT"
FOR_TXT = f"FOR THE McDONALD BROTHERS, {VISIT_YEAR}"
BORN_TXT = f"RAY KROC, BORN {KROC_BORN}"
P02_TXT = f"REPLICA OF KROC'S {DES_PLAINES_YEAR} DES PLAINES STORE"
P02_CREDIT_TXT = "PHOTO: CHIEF_HUDDLESTON \u00b7 CC BY 2.0"
# E: line 5 (a diner guest check)
CHECK_HEAD_TXT = "THE BUYOUT"
CHECK_YEAR_TXT = str(BUYOUT_YEAR)                          # "1961"
CHECK_TOTAL_TXT = "TOTAL"
CHECK_DATE_TXT = "DATE"
CHECK_BY_TXT = "PAID BY RAY KROC"                          # old spec stat sub "paid by Ray Kroc, a mixer salesman"
CHECK_TO_TXT = "TO RICHARD & MAURICE McDONALD"
SONNEBORN_TXT = "MONEY FOUND BY HARRY SONNEBORN"           # comment: "Harry Sonneborn found the money"
# F: line 6
GLASS_UNIT_TXT = f"1 GLASS = {EACH_TXT}"                   # "1 GLASS = $1M"
GLASS_NAMES = ("RICHARD", "MAURICE", "TAXES")
GLASS_VALUES = (EACH_AFTER_TAX / 1e6, EACH_AFTER_TAX / 1e6, TAX_SET_ASIDE / 1e6)   # glass fill levels
SPLIT_HEAD_TXT = "AFTER TAX"
SPLIT_SUM_TXT = f"{EACH_TXT} + {EACH_TXT} + {TAX_TXT} = {BUYOUT_TXT}"
SPLIT_SRC_TXT = f"LISA NAPOLI ON MARKETPLACE, {MARKETPLACE_YEAR}"
# G: lines 7-8 (the name board over the counter)
NAME_TXT = "McDONALD'S"
NAME_SOLD_TXT = "THE NAME: SOLD"
REST1_TXT, REST2_TXT = "THE SAN BERNARDINO RESTAURANT:", "NOT IN THE DEAL"
BIGM1_TXT, BIGM2_TXT = "THE", "BIG M"                      # the board's new letters (a name: THE / BIG M)
CLOSED_TXT = "CLOSED"
NEARBY_TXT = "AFTER KROC OPENED A McDONALD'S NEARBY"
MEMOIR_TXT = f"KROC'S MEMOIR \u201cGRINDING IT OUT\u201d, {MEMOIR_YEAR}"
# H: line 9 (three order tickets)
TICKETS = (("THE BROTHERS", "BUILT IT"), ("KROC", "SCALED IT"), ("THE BROTHERS", "SOLD IT"))
NAPOLI1_TXT = "AUTHOR LISA NAPOLI: THE BROTHERS"
NAPOLI2_TXT = "WERE \u201cHAPPY WITH\u201d THE DEAL"
NAPOLI_SRC_TXT = f"MARKETPLACE, {MARKETPLACE_YEAR}"
# I: line 10
LOC_TXT = f"{LOCATIONS:,}+"                                # "45,000+"
LOC_SUB_TXT = "McDONALD'S TODAY"
COUNTRIES_TXT = f"IN {COUNTRIES}+ COUNTRIES"               # "IN 100+ COUNTRIES"
SHARE_TXT = f"{LOCAL_OWNED_SHARE:.0%}"                     # "95%"
SHARE1_TXT, SHARE2_TXT = "RUN BY INDEPENDENT", "LOCAL OWNERS"
DOT_TXT = "1 DOT = 1% OF RESTAURANTS"
DOTS_LIT = round(LOCAL_OWNED_SHARE * 100)                  # 95 of 100
RESULTS_TXT = f"McDONALD'S RESULTS, {RESULTS_DATE}"
P03_TXT = "TOKYO, JAPAN"
P03_CREDIT_TXT = "PHOTO: GOAT TREE DESIGNS \u00b7 CC BY 2.0"
# A again: line 11 (the lesson, the old spec's equation card "Selling? / Know exactly / what you keep." as a question)
LESSON_TXT = ("SELLING?", "WHAT, EXACTLY,", "DO YOU KEEP?")
# the fixed line (the old spec's disclaimer)
DISCLAIMER_TXT = "Sources: McDonald's, Marketplace, Kroc memoir \u00b7 see description"

assert (BUYOUT_TXT, EACH_TXT, TAX_TXT) == ("$2.7M", "$1M", "$0.7M")
assert abs(sum(GLASS_VALUES) - BUYOUT / 1e6) < 1e-9 and GLASS_VALUES == (1.0, 1.0, 0.7)
assert SPLIT_SUM_TXT == "$1M + $1M + $0.7M = $2.7M"
assert BUY_SUB_TXT == "THE BUYOUT, 1961" and CHECK_YEAR_TXT == "1961" and VISIT_TXT == "1954" and MIXERS_TXT == "8"
assert ITEMS_TXT == "9" and SPEEDEE_TXT.startswith("1948")
assert FOR_TXT.endswith("1954") and BORN_TXT.endswith("1902") and P02_TXT == "REPLICA OF KROC'S 1955 DES PLAINES STORE"
assert "1951" not in " ".join(P01_TXT)                                # the photo's scene is undated (old spec fact-check)
assert LOC_TXT == "45,000+" and COUNTRIES_TXT == "IN 100+ COUNTRIES" and SHARE_TXT == "95%" and DOTS_LIT == 95
assert RESULTS_TXT == "McDONALD'S RESULTS, FEB 11, 2026" and MEMOIR_TXT.endswith("1977")
assert DISCLAIMER_TXT == "Sources: McDonald's, Marketplace, Kroc memoir \u00b7 see description"
assert not any("FIRST" in s.upper() for s in (P02_TXT, REST1_TXT, NEARBY_TXT))   # "original", never "first"

if __name__ == "__main__":
    print(f"{MIXERS} mixers ({VISIT_YEAR}) -> ${BUYOUT/1e6:.1f}M buyout ({BUYOUT_YEAR}) -> {LOCATIONS:,}+ locations")
    print(f"Kroc {VISIT_YEAR - KROC_BORN - 1}-{VISIT_YEAR - KROC_BORN} in {VISIT_YEAR}; split {SPLIT_SUM_TXT}; {DOTS_LIT} of 100 dots")
