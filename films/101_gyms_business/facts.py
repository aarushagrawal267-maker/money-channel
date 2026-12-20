"""101_gyms_business: every figure the film may say or show.

REMAKE of 059_gyms_business (owner order, 15 Dec 2026: no new research). The constants, their source comments and
the asserts are copied from pipeline/specs/059_gyms_business.py; nothing is added. Importing this module (or running
it) re-runs the old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to
the old constants, so a typo cannot reach the picture."""

# ---------------------------------------------------------------- sourced facts (verbatim from the old spec)
# Planet Fitness, Inc. Form 10-K for 2025 (filed Feb 25, 2026, SEC EDGAR accession 0001637207-26-000011):
# "We ended the year with approximately 20.8 million members and 2,896 clubs (2,604 franchisee-owned and 292
# corporate-owned)"; clubs "are typically 20,000 square feet"; Classic Card "starting at only $15 per month to new
# members"; "over 90% of both our corporate-owned club and franchise revenues consisted of recurring revenue streams,
# which include royalties, monthly dues and annual fees"; franchisees "are obligated to purchase fitness equipment from
# us or our required vendors for their new clubs and to replace this equipment approximately every five to nine years".
MEMBERS, CLUBS, CLUB_SQFT, CLASSIC_PRICE = 20.8e6, 2_896, 20_000, 15
FRANCHISE_CLUBS, CORPORATE_CLUBS = 2_604, 292          # the 10-K's own split of the 2,896 clubs (quoted above)
REPLACE_YEARS = (5, 9)                                  # "approximately every five to nine years" (quoted above)
# Segment revenue 2025 ($ thousands): Franchise 467,958; Corporate-owned clubs 546,097; Equipment 310,089;
# total 1,324,144.
REV = {"franchise": 467_958e3, "own_clubs": 546_097e3, "equipment": 310_089e3}
REV_TOTAL = 1_324_144e3
# DellaVigna, S. & Malmendier, U. (2006), "Paying Not to Go to the Gym", American Economic Review 96(3): 694-719.
# Data: 7,752 members of three U.S. (New England) health clubs, April 1997 - 2001. "Members who choose a contract
# with a flat monthly fee of over $70 attend on average 4.3 times per month. They pay a price per expected visit of
# more than $17, even though they could pay $10 per visit using a 10-visit pass." Price per average attendance in the
# first six months: $17.27. "Only 20 percent ... pays less than $10 per visit. The remaining 80 percent would have
# saved money choosing the pay-per-visit contract, holding constant the number of visits."
STUDY_MEMBERS, STUDY_CLUBS = 7_752, 3
STUDY_FEE_MIN, STUDY_VISITS = 70, 4.3
PRICE_PER_VISIT, PASS_PER_VISIT = 17.27, 10
SHARE_WOULD_SAVE = 80

# ---------------------------------------------------------------- the old spec's checks behind spoken / shown claims
per_club = MEMBERS / CLUBS
assert 7_100 < per_club < 7_250                                          # "about seven thousand members per gym"
assert round(MEMBERS / 1e6, 1) == 20.8                                   # "twenty point eight million members"
assert 2_850 < CLUBS < 2_900                                             # "nearly twenty nine hundred clubs"
assert abs(sum(REV.values()) - REV_TOTAL) < 1e3                          # segment revenues tie out
assert PRICE_PER_VISIT > 17 and PASS_PER_VISIT == 10                     # "over seventeen dollars ... ten"
assert STUDY_FEE_MIN / STUDY_VISITS > 16                                 # consistent: $70+/4.3 visits > $16
assert SHARE_WOULD_SAVE == 80                                            # "eighty percent"
assert 7_700 < STUDY_MEMBERS < 8_000 and STUDY_CLUBS == 3                # on screen: 3 U.S. gyms

# ---------------------------------------------------------------- the new film's other checks (same constants)
assert FRANCHISE_CLUBS + CORPORATE_CLUBS == CLUBS                        # the 10-K's split adds up
assert round(per_club) == 7_182                                          # the average shown on screen
assert 6_500 <= round(per_club, -3) == 7_000                             # spoken "about seven thousand"
assert round(CLUBS, -2) == 2_900 and CLUBS < 2_900                       # spoken "nearly twenty-nine hundred"
assert STUDY_VISITS == 4.3                                               # spoken "four point three"
assert round(PRICE_PER_VISIT) == 17 and int(PRICE_PER_VISIT) == 17       # spoken "over seventeen dollars"
# weight plates: each plate's AREA is its segment revenue (radius ~ square root), same scale for all three
PLATE_ORDER = ("own_clubs", "franchise", "equipment")
PLATE_R = {k: (REV[k] / REV["own_clubs"]) ** 0.5 for k in PLATE_ORDER}   # radius as a share of the biggest plate
assert PLATE_R["own_clubs"] == 1.0 and abs(PLATE_R["equipment"] ** 2 - REV["equipment"] / REV["own_clubs"]) < 1e-12

# ---------------------------------------------------------------- what the film puts on screen
PER_CLUB_TXT = f"{per_club:,.0f}"                                        # "7,182"
MEMBERS_TXT = f"{MEMBERS / 1e6:.1f}M"                                    # "20.8M"
CLUBS_TXT = f"{CLUBS:,}"                                                 # "2,896"
FRAN_TXT, CORP_TXT = f"{FRANCHISE_CLUBS:,}", f"{CORPORATE_CLUBS:,}"      # "2,604", "292"
SQFT_TXT = f"{CLUB_SQFT:,}"                                              # "20,000"
CLASSIC_TXT = f"${CLASSIC_PRICE}"                                        # "$15"
REPLACE_TXT = f"EVERY {REPLACE_YEARS[0]}-{REPLACE_YEARS[1]} YEARS"       # "EVERY 5-9 YEARS"
REV_TXT = {k: f"${REV[k] / 1e6:,.0f}M" for k in PLATE_ORDER}             # $546M, $468M, $310M
REV_TOTAL_TXT = f"${REV_TOTAL / 1e9:.2f} BILLION"                        # "$1.32 BILLION"
STUDY_TXT = f"{STUDY_MEMBERS:,} MEMBERS"                                 # "7,752 MEMBERS"
FEE_TXT = f"${STUDY_FEE_MIN}+"                                           # "$70+"
VISITS_TXT = f"{STUDY_VISITS}"                                           # "4.3"
PPV_TXT = f"${PRICE_PER_VISIT:.2f}"                                      # "$17.27"
PASS_TXT = f"${PASS_PER_VISIT}"                                          # "$10"
SAVE_TXT = f"{SHARE_WOULD_SAVE} percent"                                 # inside the paper's own sentence
AS_OF_TXT = "END OF 2025"
SRC_PF_TXT = "PLANET FITNESS FORM 10-K FOR 2025"
SRC_STUDY_TXT = "DELLAVIGNA & MALMENDIER, AMERICAN ECONOMIC REVIEW, 2006"
# the one sentence the paper recreation quotes (verbatim from the old spec's source comment, after its "...")
PAPER_SENTENCE = ("The remaining 80 percent would have saved money choosing the pay-per-visit contract, "
                  "holding constant the number of visits.")
PAPER_TITLE = "Paying Not to Go to the Gym"
assert (PER_CLUB_TXT, MEMBERS_TXT, CLUBS_TXT, SQFT_TXT) == ("7,182", "20.8M", "2,896", "20,000")
assert (FRAN_TXT, CORP_TXT, CLASSIC_TXT, REPLACE_TXT) == ("2,604", "292", "$15", "EVERY 5-9 YEARS")
assert REV_TXT == {"own_clubs": "$546M", "franchise": "$468M", "equipment": "$310M"}
assert REV_TOTAL_TXT == "$1.32 BILLION"
assert (STUDY_TXT, FEE_TXT, VISITS_TXT, PPV_TXT, PASS_TXT) == ("7,752 MEMBERS", "$70+", "4.3", "$17.27", "$10")
assert SAVE_TXT in PAPER_SENTENCE

if __name__ == "__main__":
    print(f"members/club {per_club:,.1f} -> {PER_CLUB_TXT}; clubs {CLUBS_TXT} = {FRAN_TXT} franchise + {CORP_TXT} own; "
          f"revenue {REV_TXT} of {REV_TOTAL_TXT} (own {REV['own_clubs'] / REV_TOTAL:.0%}, franchise "
          f"{REV['franchise'] / REV_TOTAL:.0%}, equipment {REV['equipment'] / REV_TOTAL:.0%}); plate radii "
          + ", ".join(f"{k} {v:.3f}" for k, v in PLATE_R.items())
          + f"; study {STUDY_TXT} {FEE_TXT}/mo {VISITS_TXT} visits -> {PPV_TXT} vs {PASS_TXT}; "
          f"$70/4.3 = {STUDY_FEE_MIN / STUDY_VISITS:.2f}")
