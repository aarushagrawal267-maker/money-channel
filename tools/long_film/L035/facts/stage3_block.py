
# =====================================================================================================================
# ============ THE STAGE-3 BLOCK (29 Dec 2026): chapters IV-V's on-screen strings, computed and asserted ===============
# ============ (the MODEL BLOCK and the stage-1 / stage-2 blocks above are untouched; stage 4 adds its block below) =====
# =====================================================================================================================
# dated sources (short forms for the screen)
SRC_20F99 = "INFOSYS 20-F · FY1999 · FILED 17 MAY 1999"                  # [INF-20F-1999]
SRC_20F00 = "INFOSYS 20-F · FY2000 · FILED 3 MAY 2000"                   # [INF-AR2000]
SRC_AR01 = "ANNUAL REPORT 2000-01 · FILED 4 MAY 2001"                    # [INF-AR2001]
SRC_20F04 = "INFOSYS 20-F · FY2004 · FILED 7 MAY 2004"                   # [INF-20F-2004]
assert _in_doc("filed 17 May 1999") and _in_doc("filed 3 May 2000") and _in_doc("filed 4 May 2001") and _in_doc("filed 7 May 2004")
TAG_1994, TAG_1999, TAG_2000, TAG_2001, TAG_2004 = "1994", "1999", "2000", "2001", "2004"   # THE CHAIN's year tags (spoken years)
assert ESOP_1994["adopted"].endswith(TAG_1994) and NASDAQ["date"].year == int(TAG_1999) and years_to_billion + 1981 == int(TAG_2004)

# ------------------------------------------------------------------ 4A: the Global Delivery Model (Infosys's term, 20-F 2004)
GDM_TERM_S = "INFOSYS'S TERM"
GDM_PHRASE = "Global Delivery Model"
GDM_HEAD = SRC_20F04
GDM_FOOT = "RECREATION · ONLY THE PUBLISHED WORDS"
assert GDM_PHRASE in GDM_IN_ITS_WORDS and _in_doc(GDM_IN_ITS_WORDS)
GDM_HI = ["Global Delivery Model", "divide projects into components", "simultaneously", "at the client site", "in India"]
assert all(h in GDM_IN_ITS_WORDS for h in GDM_HI)
PROJ_S = "A PROJECT"
PROJ_SUB_S = "ILLUSTRATION · NOT TO SCALE"
PROJ_PARTS = 8                                                    # the card is cut into 8 parts (a picture)
PROJ_SITE, PROJ_INDIA = 2, 6                                      # "some" at the client's site, "most" in India (a picture)
assert PROJ_SITE + PROJ_INDIA == PROJ_PARTS and PROJ_INDIA > PROJ_SITE
SITE_S = "CLIENT SITE"                                            # rule 5: not "the client's own site"
SITE_SUB_S = "WITH THE CUSTOMER"
INDIA_S = "INDIA"
INDIA_SUB_S = "DEVELOPMENT CENTERS"                               # Infosys's own words ("development centers in India")
assert "development centers in India" in GDM_IN_ITS_WORDS

# ------------------------------------------------------------------ 4B: ≈ 68% of billed person-months in India (FY2004); 82% NA (FY1999)
OFF_HEAD_S = "THE WORK · FY2004"
OFF_FIG_S = "≈ " + OFFSHORE_S                                     # ≈ 68% ("about two thirds")
OFF_EXACT_S = f"{OFFSHORE_SHARE_FY2004:.1%}"                      # 68.1%
OFF_L1_S = "OF BILLED PERSON-MONTHS"
OFF_L2_S = "AT ITS CENTRES IN INDIA"
OFF_SRC_S = OFF_EXACT_S + " · " + SRC_20F04
assert OFF_EXACT_S == "68.1%" and _in_doc("Approximately 68.1% of the total billed person months during fiscal 2004")
NA_HEAD_S = "THE CLIENTS · FY1999"
NA_FIG_S = NA99_S                                                 # 82% (82.0%)
NA_L1_S = "OF REVENUE:"
NA_L2_S = "NORTH AMERICA"
NA_SRC_S = SRC_20F99
assert abs(99_203_989 / 120_955_226 - NORTH_AMERICA_SHARE["FY1999"]) < 0.0005 and _in_doc("North America $99,203,989 (82.0%)")
UNIT_DISC4 = "EACH DISC = 100%"

# ------------------------------------------------------------------ 4C: revenue on ONE scale (FY1994 -> FY1998 -> FY1999); people as dots
REV_HEAD_S = "REVENUE · US$ · ONE SCALE"
REV_BARS = [("FY1994", REVENUE_USD_M[1994], REV94_S), ("FY1998", REVENUE_USD_M[1998], REV98_S),
            ("FY1999", REVENUE_USD_M[1999], REV99_S)]             # $9.5M (unaudited, restated) / $68M / $121M
REV94_NOTE_S = "UNAUDITED, RESTATED"                              # the prospectus: FY1994-95 unaudited, restated from Indian GAAP
assert _in_doc("FY1994-95 unaudited, restated from Indian GAAP")
REV_SRC_A, REV_SRC_B = "FY1994, FY1998: " + SRC_F1, "FY1999: " + SRC_20F99
PPL_HEAD_S = "IT PROFESSIONALS"
PPL_NOTE_S = "NOT ALL STAFF"                                      # care: "IT professionals", not employees
PPL_94, PPL_98 = EMPLOYEES["FY1994"], 2_200                       # "from approximately 480 to approximately 2,200"
assert _in_doc("the number of the Company's IT professionals worldwide increased from approximately 480 to approximately 2,200")
PPL_94_S, PPL_98_S = "≈ " + grp(PPL_94), "≈ " + grp(PPL_98)       # ≈ 480, ≈ 2,200
PPL_FY = ("FY1994", "FY1998")
PPL_PITCH = 14.0                                                  # the dot pitch of 4C and 5D (one scale for the staff dots)
PPL_GRID = {PPL_94: (24, 20), PPL_98: (50, 44)}                   # cols x rows, every cell a person
assert all(c * r == n for n, (c, r) in PPL_GRID.items())
PPL_MULT_S = f"≈ {PPL_98 / PPL_94:.1f}×"                          # ≈ 4.6× (COMPUTED, shown small)
assert round(PPL_98 / PPL_94, 1) == 4.6

# ------------------------------------------------------------------ 4D: Y2K: old systems fixed before 2000
Y2K_S = "Y2K"
Y2K_TIMING_S = "PART OF IT: TIMING"                               # rule 5: not "some of it was timing"
Y2K_FIX_S = "FIXING OLD SYSTEMS BEFORE 2000"
Y2K_TERM_S = "'YEAR 2000 CONVERSION PROJECTS'"
Y2K_TERM_SRC_S = "AS INFOSYS'S FILINGS NAME THE WORK"
assert _in_doc("Year 2000 conversion projects represented 23.3%")
Y2K_CAL = (1999, 2000)
PUNCH_NOTE_S = "A GENERIC PUNCHED CARD · ILLUSTRATION"

# ------------------------------------------------------------------ 4E: Y2K's share of revenue: 23.3% (FY1998) -> 6.3% (FY2000)
Y2K_BAR_HEAD_S = "Y2K WORK · SHARE OF EACH YEAR'S REVENUE"
Y2K_ROWS = [("FY1998", Y2K_SHARE["FY1998"], Y2K_PEAK_S, SRC_F1), ("FY2000", Y2K_SHARE["FY2000"], Y2K_FY00_S, SRC_20F00)]
assert Y2K_PEAK_S == "23.3%" and Y2K_FY00_S == "6.3%" and _in_doc("represented 6.3% and 19.8% of the company's total revenue")
UNIT_Y2K = "EACH BAR = THAT YEAR'S REVENUE"
QUARTER_MARK = 0.25                                               # a pencil tick at ¼ ("nearly a quarter")
assert Y2K_SHARE["FY1998"] < QUARTER_MARK
FADE_S = "helped, then faded"                                     # pencil (rule 5: not "it helped, then it faded")

# ------------------------------------------------------------------ 4F: who owned it?
OWN_Q_S = "WHO OWNED IT?"                                         # rule 5: not "who owned the company"
OWN_DISC_S = "THE COMPANY"
OWN_DISC_SUB_S = "ALL ITS SHARES · A PICTURE"
NEXT_4 = "NEXT: V · THE SHARE"
assert NEXT_4.endswith(" · ".join(ROUTE[4]))

# ------------------------------------------------------------------ 5A: 1994, the stock option plan; ₹100; five-year vesting; founders not eligible
ESOP_YEAR_S = TAG_1994
ESOP_SENT = "In 1994, the Company established the ESOP, one of the first employee stock option plans in India"
ESOP_PHRASE = ESOP_1994["words"]                                  # "one of the first employee stock option plans in India"
assert _in_doc(ESOP_SENT) and ESOP_SENT.endswith(ESOP_PHRASE)
ESOP_HEAD = SRC_F1
ESOP_FOOT = "RECREATION · ONLY THE PUBLISHED WORDS"
OPT_TITLE_S = "STOCK OPTION"                                      # rule 5: not "employee stock option"
OPT_SUB_S = "FOR EMPLOYEES · " + ESOP_1994["adopted"].upper()     # FOR EMPLOYEES · SEP 1994
OPT_PRICE_LBL_S = "PRICE PER SHARE"
OPT_PRICE_S = ESOP_PRICE_S                                        # ₹100
OPT_BELOW_S = "SUBSTANTIALLY BELOW MARKET"                        # the prospectus: "substantially below the market price"
assert _in_doc('"substantially below the market price"') and _in_doc('purchase price "Rs.100" per share')
OPT_VEST_TABS = [f"YEAR {k}" for k in range(1, ESOP_1994["vesting_years"] + 1)]   # five tabs
OPT_VEST_S = f"{['ZERO', 'ONE', 'TWO', 'THREE', 'FOUR', 'FIVE'][ESOP_1994['vesting_years']]}-YEAR VESTING"   # FIVE-YEAR VESTING
assert len(OPT_VEST_TABS) == 5 and OPT_VEST_S == "FIVE-YEAR VESTING" and _in_doc('"five-year vesting"')
OPT_FOOT_S = "GENERIC · AN EXAMPLE"
FOUNDERS_NE_S = "FOUNDERS NOT ELIGIBLE"
FOUNDERS_NE_SRC_S = "1999 PROSPECTUS · " + SRC_F1.split(" · ")[1]  # 1999 PROSPECTUS · 11 MAR 1999
assert _in_doc('"Founders of the Company are not eligible to participate in the ESOP"') and not ESOP_1994["founders_eligible"]

# ------------------------------------------------------------------ 5B: US GAAP from fiscal 1995; quarterly audited results from fiscal 1998
GAAP_HEAD_S = "HOW IT REPORTED"
GAAP_STAMP_S = "US GAAP"
GAAP_FROM_S = "FROM FY" + US_GAAP_FROM.split()[-1]                    # FROM FY1995 (rule 5: not "from fiscal 1995")
QTR_FROM_S = "QUARTERLY AUDITS · FROM FY" + QUARTERLY_AUDITED_FROM.split()[-1]   # ... FROM FY1998
QTR_TABS = ["Q1", "Q2", "Q3", "Q4"]
GAAP_SENT = ("one of the first public Indian companies to adopt U.S. GAAP reporting in fiscal 1995 and quarterly audited "
             "Indian financial statements in fiscal 1998")        # the 1999 prospectus (an excerpt: "one of the first")
assert _in_doc(GAAP_SENT) and GAAP_SENT.startswith("one of the first")
GAAP_HI = ["one of the first public Indian companies", "U.S. GAAP reporting in fiscal 1995",
           "quarterly audited Indian financial statements in fiscal 1998"]
assert all(h in GAAP_SENT for h in GAAP_HI) and (GAAP_FROM_S, QTR_FROM_S[-11:]) == ("FROM FY1995", "FROM FY1998")
GAAP_PAGE_HEAD = "PROSPECTUS · 11 MAR 1999"                              # SRC_F1, short enough for the page
GAAP_PAGE_FOOT = "RECREATION · EXCERPT"
LEDGER_NOTE_S = "A LEDGER · ILLUSTRATION"

# ------------------------------------------------------------------ 5C: Nasdaq, 11 Mar 1999: $34 per ADS; $70.38M; March low $37.375
NAS_HEAD_S = "LISTED IN THE US"
NAS_DATE_S = NASDAQ["date"].strftime("%d %b %Y").upper().lstrip("0")       # 11 MAR 1999
assert NAS_DATE_S == "11 MAR 1999"
NAS_NAME_S = "NASDAQ"
NAS_PRICE_S = NASDAQ_PRICE_S + " PER ADS"                         # $34 PER ADS
NAS_ADS_S = "2 ADS = 1 SHARE (THEN)"
assert NASDAQ["ads_per_share"].startswith("2 ADS = 1 share") and _in_doc("each ADS = one-half of one equity share")
NAS_LETTER = ("On March 11, 1999, Infosys became the first India-registered company to be listed on a stock exchange in "
              "the United States.")                               # the FY1999 20-F's letter to shareholders
assert _in_doc(NAS_LETTER) and FIRST_US_LISTING_WORDS in NAS_LETTER
NAS_PAGE_HEAD = "LETTER TO SHAREHOLDERS · " + SRC_20F99
NAS_PAGE_FOOT = "RECREATION · ONLY THE PUBLISHED WORDS"
NAS_RAISED_S = f"${NASDAQ['raised_usd'] / M:.2f}M"                # $70.38M
NAS_RAISED_SUB_S = f"RAISED · {NASDAQ['ads_issued'] / M:.2f}M ADS"   # RAISED · 2.07M ADS
assert NAS_RAISED_S == "$70.38M" and NAS_RAISED_SUB_S == "RAISED · 2.07M ADS" and _in_doc("US$ 70.38 million")
RNG_HEAD_S = "MARCH 1999 · ADS PRICE"
RNG_AXIS = (30, 52)                                               # the ruler, US$ (labels every 5)
RNG_OFFER_S = "OFFER " + NASDAQ_PRICE_S                           # OFFER $34
RNG_LOW_S = f"LOW ${NASDAQ['mar1999_low']:.3f}"                   # LOW $37.375
RNG_HIGH_S = f"HIGH ${NASDAQ['mar1999_high']:.2f}"                # HIGH $50.00
RNG_ABOVE_S = "ABOVE THE " + NASDAQ_PRICE_S + " OFFER"
assert RNG_LOW_S == "LOW $37.375" and RNG_AXIS[0] < NASDAQ["price_usd"] < NASDAQ["mar1999_low"] < NASDAQ["mar1999_high"] < RNG_AXIS[1]
assert _in_doc("ADS on Nasdaq, March 1999: high $50.00, low $37.375")
P02_LABEL_S = "NASDAQ MARKETSITE, NEW YORK · A LATER PHOTO"
P02_CREDIT_S = "PHOTO: BFISHADOW · CC BY 2.0"

# ------------------------------------------------------------------ 5D: OPEN QUESTION C answered: ≈ 270 dollar millionaires; "a huge success"; 9.2%
FLAP_C = ("C", "APRIL 2000 · THE STAFF", MILLIONAIRES_S + " DOLLAR MILLIONAIRES", "OPEN QUESTION C · ANSWERED")   # 1D's flap C again
FLAP_C_UNDER_S = "THE STOCK OFFER PLAN"                           # their letter: "Our stock offer plan ... a huge success"
assert SHARE_WEALTH_QUOTE.startswith("Our stock offer plan")
MIL_N = DOLLAR_MILLIONAIRES_APR2000                               # ≈ 270 coral dots
MIL_STAFF = EMPLOYEES["FY2000"]                                   # ≈ 5,390 dots (31 Mar 2000)
MIL_GRID = (98, 55)                                               # cols x rows at PPL_PITCH, every cell a person
assert MIL_GRID[0] * MIL_GRID[1] == MIL_STAFF
MIL_FIG_S = MILLIONAIRES_S                                        # ≈ 270
MIL_L1_S = "IN CORAL: DOLLAR-EQUIVALENT MILLIONAIRES"             # their words: "dollar-equivalent millionaires"
MIL_L2_S = "OF ≈ " + grp(MIL_STAFF) + " EMPLOYEES · 31 MAR 2000"   # OF ≈ 5,390 EMPLOYEES
MIL_PCT_S = f"≈ {MIL_N / MIL_STAFF:.0%} · COMPUTED"               # ≈ 5%
assert round(MIL_N / MIL_STAFF, 2) == 0.05
LET_HEAD = "LETTER TO THE SHAREHOLDERS · 11 APR 2000"
LET_FOOT = "RECREATION · " + SRC_20F00
LET_A = SHARE_WEALTH_QUOTE                                        # "... a huge success" (no figure in it)
LET_B = "we have around 270 dollar-equivalent millionaires in our workforce today"   # prints in on "270"
assert _in_doc(LET_A + " - " + LET_B)
LET_A_EX = ("Our stock offer plan", "was and continues to be a huge success")   # shown as an EXCERPT: "...A1 ... A2 - B ..."
assert LET_A.startswith(LET_A_EX[0]) and LET_A.endswith(LET_A_EX[1])
LET_FOOT_EX = "RECREATION · EXCERPT · 20-F · 3 MAY 2000"                  # (fits the page: SRC_20F00 shortened)
ATT_FIG_S = ATTRITION_S                                           # 9.2%
ATT_L1_S = "ATTRITION · FY2000"                                   # their word ("our attrition rate")
ATT_SRC_S = "THE SAME LETTER · 11 APR 2000"
assert _in_doc("our attrition rate, at 9.2% for fiscal 2000")

# ------------------------------------------------------------------ 5E: 9,767 of 9,831 offered options (Mar 2001); founders on the board out by choice
OPT5_HEAD_S = "OPTIONS OFFERED · MAR 2001"
OPT5_FIG_S = OPTIONS_S                                            # 9,767 OF 9,831
OPT5_L1_S = "EMPLOYEES · ≈ " + f"{options_offered_share:.1%}" + " · COMPUTED"   # ≈ 99.3%
assert OPT5_L1_S == "EMPLOYEES · ≈ 99.3% · COMPUTED"
OPT5_SRC_S = SRC_AR01
assert _in_doc("The total number of existing employees offered stock options under 1994, 1998 and 1999 plans is 9,767")
UNIT_SQ5 = "ONE SQUARE = 1% OF EMPLOYEES"
GRID5_LIT = round(options_offered_share * 100)                    # 99 of 100 squares lit
assert GRID5_LIT == 99
BRD_N = FOUNDERS_STILL_THERE_1999                                 # six figures (the research's TRUE_SCALE note; see STATE)
BRD_S = "FOUNDERS ON THE BOARD"
BRD_Q_S = "\u2018VOLUNTARILY EXCLUDED THEMSELVES\u2019"           # their words (AR 2001)
BRD_SRC_S = "FROM THE 1994, 1998 AND 1999 PLANS"
BRD_SRC2_S = "ANNUAL REPORT 2001"
assert "voluntarily excluded themselves" in FOUNDERS_EXCLUDED_WORDS and all(
    f"{y} Stock" in FOUNDERS_EXCLUDED_WORDS for y in (1994, 1998, 1999))

# ------------------------------------------------------------------ 5F: FY2004 $1,062.6M: past $1 billion; 23 years; ≈ $23 million one-time incentive
BIL_HEAD_S = "REVENUE · US$ · ONE SCALE"
BIL_BARS = [("FY1999", REVENUE_USD_M[1999], f"${REVENUE_USD_M[1999]:.1f}M"), ("FY2004", REVENUE_USD_M[2004],
            f"${REVENUE_USD_M[2004]:,.1f}M")]                     # $121.0M -> $1,062.6M (the 20-F 2004's own pair)
assert [b[2] for b in BIL_BARS] == ["$121.0M", "$1,062.6M"] and _in_doc("from $121.0 million in fiscal 1999 to $1,062.6 million in fiscal 2004")
BIL_LINE = 1_000.0                                                # the printed $1 BILLION line ($ million)
BIL_LINE_S = "$1 BILLION"
BIL_PAST_S = "PAST $1 BILLION"
assert REVENUE_USD_M[2004] > BIL_LINE > REVENUE_USD_M[2003]
YRS_N = years_to_billion                                          # 23
YRS_TABS = ["'" + str(y)[2:] for y in range(1981, 1981 + YRS_N)]  # '81 .. '03: one tab = one year (to Mar 2004)
YRS_S = f"{YRS_N} YEARS"
YRS_NOTE_S = "JUL 1981 TO MAR 2004 · COMPUTED"
UNIT_TAB5 = "ONE TAB = ONE YEAR"
assert len(YRS_TABS) == 23 and YRS_TABS[-1] == "'03" and YRS_S == "23 YEARS"
BON_SENT = BILLION_BONUS                                          # "a one-time incentive payment to employees on the company ..."
BON_HEAD = SRC_20F04
BON_FOOT = "RECREATION · ONLY THE PUBLISHED WORDS"
BON_FIG_S = BONUS_S                                               # ≈ $23 MILLION
BON_L1_S = "PROVIDED FOR IT · FY2004"                             # "provision for a one-time incentive of approximately $23.0 million"
assert _in_doc(BON_SENT) and _in_doc("provision for a one-time incentive of approximately $23.0 million")
NEXT_5 = "NEXT: VI · TODAY"
assert NEXT_5.endswith(" · ".join(ROUTE[5]))
