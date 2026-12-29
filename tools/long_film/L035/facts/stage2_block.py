# =====================================================================================================================
# ============ THE STAGE-2 BLOCK (29 Dec 2026): chapters II-III's on-screen strings, computed and asserted =============
# ============ (the MODEL BLOCK and stage 1's FILM BLOCK above are untouched; later stages add theirs below this one) ===
# =====================================================================================================================
_DOC = " ".join((__doc__ or "").split())          # the research docstring (whitespace-normalised) for quote checks


def _in_doc(s):
    return " ".join(s.split()) in _DOC


# ------------------------------------------------------------------ 2A: Pune -> Bengaluru by 1983; NSR employee No. 1; the scooter
BLR_YEAR = 1983                                                   # line 18 (Murthy, AR 2000)
BLR_YEAR_S = str(BLR_YEAR)
assert "by 1983 in Bangalore" in FIRST_OFFICE_NOTE and BLR_YEAR - FOUNDED.year == 2
assert _in_doc("across the streets of Bangalore during 1983!")
MAP_FROM_S, MAP_TO_S, MAP_TO_OLD_S = REG_PLACE, "BENGALURU", "(BANGALORE)"   # rule 5: never 'Bengaluru, then Bangalore'
MAP_FROM_SUB_S = REG_YEAR + " · REGISTERED"                       # 1981 (ch1)
MAP_TO_SUB_S = "BY " + BLR_YEAR_S                                 # BY 1983
SRC_NSR_S = "MURTHY'S NOTE 'ADIEU, NSR' · ANNUAL REPORT · 11 APR 2000"
assert SRC_NSR_S == SRC_AR2000
NSR_NO = 1                                                        # "was employee Number One" (Murthy, AR 2000)
assert "employee No. 1" in FOUNDERS[2][1] and _in_doc('N. S. Raghavan "was employee Number One"')
NSR_TAG_HEAD = "ILLUSTRATION"
NSR_TAG_NO = "EMPLOYEE NO."
NSR_TAG_NAME = "RAGHAVAN, N. S."                                  # surname first (a staff card), rule 5
SCOOTER_TAG = "rented"                                            # pencilled hire tag (Caveat)
SCOOTER_S = "A VESPA SCOOTER, RENTED"                             # his words re-ordered (rule 5: not 'a rented Vespa')
SCOOTER_SUB_S = "THE FIRST INFOSYS VEHICLE · " + BLR_YEAR_S
SCOOTER_NOTE_S = "GENERIC CUT-OUT · NO MAKER'S DESIGN"
CHAUFFEUR_S = "its chauffeur"                                     # pencil, from the tag to the seat
assert _in_doc("the first ever chauffeur of an Infosys vehicle - a rented Vespa scooter")

# ------------------------------------------------------------------ 2B: three founders in the US (1999 prospectus); advances
US_HEAD_S = "UNITED STATES"
US_ROWS = [("NILEKANI, NANDAN", "MARKETING", 1981, 1987), ("DINESH, K.", "PROJECTS", 1981, 1990),
           ("SHIBULAL, S. D.", "PROJECTS", 1981, 1991)]           # each founder's US years and role (FOUNDERS, 1999 prospectus)
assert "in the US 1981-87 on marketing" in FOUNDERS[1][1]
assert "managed US projects 1981-90" in FOUNDERS[4][1] and "US projects 1981-91" in FOUNDERS[5][1]
US_AXIS = (1981, 1991)                                            # the year ruler (one tick a year)
assert all(US_AXIS[0] <= a < b <= US_AXIS[1] for (_, _, a, b) in US_ROWS)
US_END_S = [f"TO {b}" for (_, _, a, b) in US_ROWS]                # TO 1987 / TO 1990 / TO 1991
US_DECADE_S = "≈ A DECADE"                                        # line 22 "for about a decade" (9 and 10 years)
assert [b - a for (_, _, a, b) in US_ROWS][1:] == [9, 10]
US_SRC_S = "US YEARS AND ROLES · " + SRC_F1
UNIT_YEAR = "ONE TICK = ONE YEAR"
ADV_SLIP_HEAD = "RECEIPT"
ADV_SLIP_BIG = "ADVANCE"
ADV_SLIP_SUB = "PAID BEFORE THE WORK"                             # what an advance is (illustration)
ADV_SLIP_FOOT = "ILLUSTRATION"
ADV_QUOTE = MURTHY_ADVANCES                                       # his words (Computerworld, 1 Aug 2006): not spoken verbatim
ADV_SRC_S = SRC_CW
assert _in_doc('Murthy: "' + ADV_QUOTE + '"') or _in_doc(ADV_QUOTE)

# ------------------------------------------------------------------ 2C: the licence years on ONE scale (months)
DAYS_PER_MONTH = 365.25 / 12
WAITS = [("PHONE LINE", WAIT_TELEPHONE_YEARS * 12, "≈ 1 YEAR"),
         ("COMPUTER IMPORT LICENCE", WAIT_COMPUTER_LICENCE_YEARS * 12, "≈ 2 YEARS"),
         ("FOREX FOR A TRIP", WAIT_FOREX_DAYS / DAYS_PER_MONTH, "≈ 15 DAYS")]       # months on one scale
assert [w[1] for w in WAITS][:2] == [12, 24] and abs(WAITS[2][1] - 0.493) < 0.001
assert WAITS[0][2] == "≈ " + PHONE_WAIT_S and WAITS[2][2] == f"≈ {WAIT_FOREX_DAYS} DAYS"
UNIT_TAB = "ONE TAB = ONE MONTH"
WAIT_HEAD_S = "AT HOME, THE 1980s"
PARA_S = "PARAPHRASE"
WAIT_SRC_S = SRC_KW                                               # "a year ... two years" his words; 15 days paraphrase

# ------------------------------------------------------------------ 2D: "interminable and frustrating", "floundering" (KW 2001)
TEN_HEAD = "REFLECTIONS OF AN ENTREPRENEUR · WHARTON · 20 MAY 2001"
TEN_FOOT = "RECREATION · ONLY HIS PUBLISHED WORDS (KNOWLEDGE AT WHARTON)"
assert all(_in_doc(s) for s in MURTHY_TEN_YEARS) and _in_doc("23 May 2001") and _in_doc("20 May 2001")
TEN_YEARS = list(range(FOUNDED.year, FOUNDED.year + 10))          # 1981 .. 1990: his "first ten years"
TEN_TABS = ["'" + str(y)[2:] for y in TEN_YEARS]                  # '81 .. '90
assert len(TEN_YEARS) == 10 and TEN_YEARS[-1] == 1990
TEN_LABEL_S = "1981–1990 · TEN YEARS"

# ------------------------------------------------------------------ 2E: 1990, an outside offer of $1 million (Forbes India's account)
OFFER_YEAR_S = str(NEAR_SALE["year"])                             # 1990
OFFER_WHO_S = NEAR_SALE["who"].upper()                            # AN EXTERNAL INVESTOR (Forbes India's word)
assert OFFER_WHO_S == "AN EXTERNAL INVESTOR"
OFFER_S = "$" + f"{NEAR_SALE['offer_usd'] / M:.0f}" + " MILLION"  # $1 MILLION
assert OFFER_S == "$1 MILLION"
OFFER_CARD_S = "AN OFFER FOR THE COMPANY"
FLAP_A = ("A", "1990 · AN OFFER TO SELL THE COMPANY", "PRICE: $ ?", "OPEN QUESTION A · ANSWERED")   # 1D's flap A again
FI09_ROWS = ["OTHER FOUNDERS: SELL", "MURTHY: A BUY-OUT OFFER", "NO MONEY IN HAND"]
assert "wanted to sell" in NEAR_SALE["account"] and "buy them out" in NEAR_SALE["account"]
assert "didn't have the money in his hand" in NEAR_SALE["account"]
FI09_NOTE = "THE MAGAZINE'S ACCOUNT, NOT A QUOTE"
NOT_SOLD_S = "NOT SOLD"

# ------------------------------------------------------------------ 2F: a year on (1991)
CAL_FROM, CAL_TO = NEAR_SALE["year"], NEAR_SALE["year"] + 1       # 1990 -> 1991 (line 34 "a year later")
assert CAL_TO == 1991
YEAR_ON_S = "ONE YEAR ON"                                          # rule 5: not 'a year later'
NEXT_2 = "NEXT: III · THE ISSUE"

# ------------------------------------------------------------------ 3A: 1991, the reforms; the lifeboat; the 20-F on liberalisation
REFORM_YEAR_S = str(CAL_TO)                                       # 1991
REFORM_S = "THE ECONOMIC REFORMS"                                 # no politics: no ministers, parties or governments
assert MURTHY_LIFEBOAT_EXCERPT.endswith("Indian economic reforms") and _in_doc(MURTHY_LIFEBOAT_EXCERPT)
LIFE_HEAD = TEN_HEAD
LIFE_FOOT = "RECREATION · EXCERPT"
LIB_FULL = ("We have also benefited from the liberalization and deregulation of the Indian economy by the successive "
            "Indian governments since 1991.")                     # [INF-20F] FY2026, filed 15 Jun 2026
assert _in_doc(LIB_FULL)
LIB_EXCERPT = "We have also benefited from the liberalization and deregulation of the Indian economy ... since 1991."
assert LIB_EXCERPT.split(" ... ")[0] in LIB_FULL and LIB_FULL.endswith(LIB_EXCERPT.split(" ... ")[1])
LIB_HEAD = SRC_20F                                                # INFOSYS 20-F · FILED 15 JUN 2026
LIB_FOOT = "RECREATION · EXCERPT"

# ------------------------------------------------------------------ 3B: Feb 1993, ₹95 = ₹10 + ₹85; ≈ $3.16
ISSUE_MONTH_S = IPO_MONTH.upper()                                 # FEB 1993
assert ISSUE_MONTH_S == "FEB 1993"
ISSUE_USD_S = f"≈ ${ipo_price_usd_1993:.2f}"                     # ≈ $3.16 ("about three dollars")
assert ISSUE_USD_S == "≈ $3.16" and round(ipo_price_usd_1993) == ISSUE_USD
BAND_RS = IPO_PAR_RS                                              # one dashed band = ₹10 (the face value)
BANDS_PAR, BANDS_PREM = IPO_PAR_RS / BAND_RS, IPO_PREMIUM_RS / BAND_RS   # 1 and 8.5 bands
assert (BANDS_PAR, BANDS_PREM) == (1.0, 8.5) and BANDS_PAR + BANDS_PREM == PRICE_X_PAR
UNIT_BAND = "ONE BAND = " + inr(BAND_RS)
PAR_LABEL_S, PREM_LABEL_S = PAR_S + " FACE VALUE", PREM_S + " PREMIUM"
FORM_HEAD = "SHARE APPLICATION FORM"
FORM_SUB = "PUBLIC ISSUE"
FORM_FIELDS = ["DATE", "NO. OF EQUITY SHARES", "PRICE PER SHARE (₹)", "SIGNATURE"]
FORM_DATE = IPO_MONTH                                             # filled in by hand: Feb 1993 (on "February")
FORM_PRICE = str(IPO_PRICE_RS)                                    # filled in by hand: 95
FORM_FOOT = "GENERIC RECREATION · AN EXAMPLE"                   # no real form copied
ISSUE_SRC_S = "ISSUE: INFOSYS 20-F · ₹10 + ₹85: " + SRC_BT11
ISSUE_SRC_A, ISSUE_SRC_B = "FEB 1993 ISSUE · INFOSYS 20-F", SRC_BT11
FRED93_A, FRED93_B = "AT ₹30.04 PER $ · FEB 1993", "AVERAGE · FRED · COMPUTED"
assert SRC_FRED93 == FRED93_A + " AVERAGE · FRED · COMPUTED" and f"₹{INR_PER_USD_FEB1993:.2f}" == "₹30.04"
assert IPO_PAR_RS + IPO_PREMIUM_RS == IPO_PRICE_RS

# ------------------------------------------------------------------ 3C: two accounts, never merged
BT_HEADLINE = "1993: An IPO that flew; and how"
BT_WORDS = ("The Rs 95 per share issue (Rs 10 plus a premium of Rs 85) almost bombed.",
            "Investors clearly perceived the premium too high for an obscure company.",
            "The IPO scraped through after investment banker Morgan Stanley picked up 13 per cent of the company's equity")
assert _in_doc(BT_HEADLINE) and all(_in_doc(s) for s in BT_WORDS)
BT_HEAD = SRC_BT11                                                # BUSINESS TODAY · 9 JAN 2011
BT_FOOT = "RECREATION"
MS_LABEL_S = "MORGAN STANLEY · " + MS_PCT_S                       # 13% (BT 2011)
MS_SUB_S = "OF THE EQUITY · BUSINESS TODAY'S ACCOUNT"
UNIT_DISC = "ONE DISC = ALL THE EQUITY"
assert "13 per cent of the company's equity" in BT_WORDS[2] and MORGAN_STANLEY_PCT == 13
FI15_HEAD = "FORBES INDIA · 2 FEB 2015"
FI15_SUB = "NEMISH SHAH'S ACCOUNT"
FI15_ROWS = ["UNDERSUBSCRIBED", "INVESTORS HAD TO BE CONVINCED", "THE BANK: ENAM"]   # rule 5: re-worded
assert _in_doc("the issue was undersubscribed and his team and he had to convince a lot of people to invest")
assert _in_doc("it was Enam that took Infosys public in 1993.")
assert SRC_FI15 == "FORBES INDIA (NEMISH SHAH'S ACCOUNT) · 2 FEB 2015"
TWO_ACCOUNTS_S = "TWO ACCOUNTS · KEPT APART"
ACCOUNT_TAGS = ("ACCOUNT 1", "ACCOUNT 2")

# ------------------------------------------------------------------ 3D: $4.4 million ≈ ₹13.2 crore; listed Jun 1993; 100 shares = ₹9,500
LISTED_S = "LISTED · " + LISTED_MONTH.upper()                     # LISTED · JUN 1993
assert LISTED_S == "LISTED · JUN 1993"
RAISED_HEAD_S = "RAISED IN THE ISSUE"
LOT_HEAD_S = f"{IPO_LOT_SHARES} SHARES ="                         # 100 SHARES = (then ₹9,500 lands)
assert IPO_LOT_SHARES * IPO_PRICE_RS == IPO_LOT_COST_RS and LOT_COST_S == "₹9,500"
LOT_SUB_S = f"{IPO_LOT_SHARES} × {ISSUE_S} · AT THE ISSUE PRICE"
CERT_S = "SHARE CERTIFICATE"
CERT_SUB_S = f"EXAMPLE · {PAR_S} SHARES"                     # generic: no company's design
FLAP_B = ("B", "1993 · THE FIRST PUBLIC ISSUE", "100 SHARES: ₹ ?", "OPENS AT STOP VI")            # 1D's flap B, still shut
BUNDLE_NOTE_S = "THIS BUNDLE RETURNS AT STOP VI"                  # rule 5: not 'keep them in mind'

# ------------------------------------------------------------------ 3E: about five acres in Electronics City, 1993
LAND_S = f"≈ {LAND_ACRES} ACRES"                                  # ≈ 5 ACRES
assert LAND_S == "≈ 5 ACRES" and _in_doc("approximately five acres ... in Electronics City")
LAND_PLACE_S = "ELECTRONICS CITY"
LAND_CITY_S = "BENGALURU · ACQUIRED " + str(CAMPUS["land_bought"])   # BENGALURU · ACQUIRED 1993
LAND_CITY_A, LAND_CITY_B = "BENGALURU", "ACQUIRED " + str(CAMPUS["land_bought"])
LAND_SRC_S = "LAND ACQUIRED 1993 · " + SRC_F1
assert _in_doc("acquired the land from the State of Karnataka in 1993")
NEXT_3 = "NEXT: IV · THE MODEL"
assert NEXT_2.endswith(" · ".join(ROUTE[2])) and NEXT_3.endswith(" · ".join(ROUTE[3]))


