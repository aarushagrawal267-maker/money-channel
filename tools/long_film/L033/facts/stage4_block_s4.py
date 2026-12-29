# ======================================================================== THE STAGE-4 BLOCK (chapter VI, the finale, 29 Dec 2026)
# Every on-screen string stage 4 adds, from the MODEL BLOCK and the earlier blocks (untouched), asserted. No new research.
# Rule 5 (show a phrase one way) shaped the wordings (comments). CARE: Apple, Microsoft, HMD, Alcatel-Lucent, Bell Labs in
# plain type; Apple's terms not public; Chennai's factory never claimed to be the old phone plant; the lessons general.

# ---------------------------------------------------------------- continuity: 4F's smartphone planks, shorter labels (540 px)
SMART_2010_SH = f"2010 · {SMART_DEVICES_M[2010]:g}M"                     # "2010 · 103.6M" (was "... MILLION": the 2012 label
SMART_2012_SH = f"2012 · {SMART_DEVICES_M[2012]:g}M"                     #  ran through its dashed loop; now bigger and inside)
assert (SMART_2010_SH, SMART_2012_SH) == ("2010 · 103.6M", "2012 · 35.1M") and SMART_FALL_S == "103.6M TO 35.1M"
FOOT4F_S = "NOKIA 20-F 2008, 2011, 2012"                                 # the 2012 share's source is in its own panel


# ---------------------------------------------------------------- VI, 6A: 1F's network returns: what Nokia kept (line 77)
NET6_DATE_S = GSM_DATE_S                                                 # "1 JUL 1991" (lands on "first")
NET6_WHAT_S = GSM_S[0]                                                   # "FIRST CALL ON GSM" (never "first GSM call": line 77)
NET6_SUB_S = GSM_S[1] + " · " + GSM_S[2]                                 # "NOKIA PHONE · NOKIA-BUILT NETWORK"
NET6_REF_S = "THE NETWORK OF CHAPTER I · 20-F 2014"
KEPT6_S = "KEPT"                                                         # sprayed on "kept" (5A's KEPT, again)
LEFT6_HEAD_S = LEFT_HEAD_S + " · 2014"                                   # 5F's three planks, brought back
HERE6_SOLD_S = "SOLD " + HERE_SALE["closed"].upper()                     # "SOLD 4 DEC 2015" (20-F 2015)
HERE6_SRC_S = "TO AUDI, BMW AND DAIMLER · NOKIA 20-F 2015"
assert HERE6_SOLD_S == "SOLD 4 DEC 2015" and HERE_SALE["buyers"] == ("Audi", "BMW", "Daimler") and LEFT_PLANKS_S[1] == "HERE"
assert _in_doc("HERE sold to Audi, BMW and Daimler")
# ---------------------------------------------------------------- VI, 6B: Alcatel-Lucent (shares), Bell Labs, HMD (lines 78-80)
ALU_DATE_S = ALU["announced"].upper()                                    # "15 APR 2015" (lands on "twenty fifteen")
ALU_NAME_S = "ALCATEL-LUCENT"
ALU_FIG_S = ALU_S[0]                                                     # "€15.6 BILLION" (lands on "fifteen point six")
ALU_HOW_S = "ALL-SHARE DEAL"                                             # (never "in shares": line 78)
ALU_DONE_S = "COMPLETED JAN 2016 · 20-F 2015"
assert ALU_FIG_S == "€15.6 BILLION" and ALU_DATE_S == "15 APR 2015" and ALU["settled"].endswith("Jan 2016")
assert _in_doc("all-share transaction valued at") and _in_doc("EUR 15.6 billion on a fully diluted basis")
ALU_CERT_S = "ILLUSTRATION"                       # the certificates are generic
BELL_NAME_S = BELL_S[0]                                                  # "BELL LABS"
BELL_WHAT_S = "THE TRANSISTOR"                                           # lit on "transistor"
BELL_YEAR_S = f"{BELL_LABS['transistor']}"                               # "1947" (lands on "transistor": screen only)
BELL_NOBEL_S = BELL_S[2]                                                 # "10 NOBEL PRIZES · NOKIA SAYS" (attributed)
BELL_VIA_S = "VIA ALCATEL-LUCENT, 2016"
BELL_SYM_S = "ITS SYMBOL"
BELL_SRC_S = "NOKIA.COM · READ 29 DEC 2026"
assert BELL_YEAR_S == "1947" and BELL_NOBEL_S == "10 NOBEL PRIZES · NOKIA SAYS" and "\"10 Nobel Prizes\"" in __doc__
assert _in_doc("1947 Transistor: We invent the transistor") and _in_doc("(Bell Labs, now Nokia Bell Labs)")
HMD_YEAR_S = f"FROM {HMD['licence_from']}"                               # "FROM 2016" (lands on "twenty sixteen")
HMD_NAME_S = HMD_S[0]                                                    # "HMD" (plain type; lit on "HMD")
HMD_WHAT_S = "NOKIA-BRANDED PHONES"                                      # (never "phones with the Nokia name": line 80)
HMD_HOW_S = "UNDER LICENCE"
HMD_TAG_S = "NOKIA"                                                      # the name on a paper tag (the name lent)
HMD_TERMS_S = "EXCLUSIVE TO MAR 2026"
HMD_SRC_S = "NOKIA 20-F 2025"
HMD_GEN_S = "GENERIC DRAWING"
assert HMD_YEAR_S == "FROM 2016" and HMD["exclusive_to"] == "March 2026" and HMD_TERMS_S.endswith("MAR 2026")
# ---------------------------------------------------------------- VI, 6C: patents, licensees, OPEN QUESTION B (lines 81-83)
PAT_HEAD_S = LEFT_PLANKS_S[2] + " · PATENTS"                             # "NOKIA TECHNOLOGIES · PATENTS" (5F's third plank)
PAT_N = PATENT_FAMILIES["y2025"] // 1000                                 # 26 marked logs (ONE MARKED LOG = 1,000 FAMILIES)
PAT_FIG_S = f"{PATENT_FAMILIES['y2025']:,}+"                             # "26,000+" (lands on "twenty-six")
PAT_LABEL_S = "PATENT FAMILIES"
PAT_UNIT_S = "ONE MARKED LOG = 1,000 FAMILIES"                          # (never "1,000 patent families": line 81)
PAT_SRC_S = "NOKIA 20-F 2025"
assert PAT_N == 26 and PAT_FIG_S == "26,000+" and PATENTS_S == PAT_FIG_S + " " + PAT_LABEL_S and _in_doc('"26 000+ patent families"')
LIC_N = LICENSEES["count_min"]                                           # 250 tags (ONE TAG = ONE LICENSEE)
LIC_FIG_S = f"{LIC_N}+"                                                  # "250+" (lands on "two hundred")
LIC_LABEL_S = "LICENSEES"
LIC_UNIT_S = "ONE TAG = ONE LICENSEE"
LIC_APPLE_S = "APPLE"                                                    # plain type, no logo (lit on "Apple")
LIC_SRC_S = "NOKIA 20-F 2025 · ALL PROGRAMS"
assert LIC_N == 250 and LICENSEES_S.startswith(LIC_FIG_S + " " + LIC_LABEL_S) and "Apple" in LICENSEES["named"]
assert _in_doc("more than 250 licensees across all our programs")
LOOP_B_ANS_S = ("OPEN QUESTION B · ANSWERED", LOOP_B_S[1])               # ring B returns (as 4E's ring A)
APPLE_ANS_S = "APPLE: A LICENSEE OF NOKIA'S PATENTS"                     # (never "pays Nokia": line 83)
SETTLE_S = ("SETTLEMENT 14 JUN 2011: ONE-TIME PAYMENT + ONGOING ROYALTIES", "AMOUNTS NOT PUBLIC · NOKIA 20-F 2011")
assert " · ".join((SETTLE_S[0], SETTLE_S[1].split(" · ")[0])) == APPLE_SETTLE_S and APPLE_SETTLEMENT == "14 Jun 2011"
# ---------------------------------------------------------------- VI, 6D: Nokia today (lines 84-86)
FY_YEAR_S = "2025"                                                       # lands on "twenty twenty-five"
FY_HEAD_S = "NET SALES · ONE LOG = €1 BILLION"
LOGS_DS07_SALES = DS[2007]["sales"] / 1000                               # 37.7 logs: the 2007 phone unit's sales (3E)
LOGS_FY25 = NET_SALES[2025] / 1000                                       # 19.9 logs: all of Nokia, 2025
FY07_ROW_S, FY25_ROW_S = "2007 · THE PHONE UNIT ALONE", "2025 · ALL OF NOKIA"
FY07_S = eur_bs(DS[2007]["sales"], 1)                                    # "€37.7B" (laid out: chapter III's figure)
FY25_FIG_S = FY25_S                                                      # "€19.9 BILLION" (lands on "nineteen point nine")
FY_NOTE_S = NOMINAL + " · NOKIA 20-F 2008, 2025"
assert FY07_S == "€37.7B" and FY25_FIG_S == "€19.9 BILLION" and round(LOGS_DS07_SALES, 1) == 37.7 and round(LOGS_FY25, 1) == 19.9
assert LOGS_FY25 < LOGS_DS07_SALES and 1.89 < ds_sales_2007_vs_group_2025 < 1.90
SUBS_FIG_S = "4.4 BILLION+"                                              # lands on "four point four" (Nokia's own figure)
SUBS_LABEL_S = "SUBSCRIPTIONS ON NOKIA NETWORKS"                         # (never "billion mobile subscriptions": line 84)
SUBS_SRC_S = "NOKIA SAYS · NOKIA.COM, 2026"
assert GSM_TODAY_SUBS == 4.4e9 and SUBS_S.startswith(SUBS_FIG_S + " MOBILE " + SUBS_LABEL_S)
STAFF6_HEAD_S = "PEOPLE · 2025 AVERAGE"
STAFF6_N, INDIA6_N = 78, FY25["employees_india"] / 1000                  # 78 figures, 18.3 lit (ONE FIGURE = 1,000 PEOPLE)
STAFF6_FIG_S = STAFF_S[0]                                                # "≈ 78,000" (lands on "seventy-eight")
INDIA6_FIG_S = STAFF_S[1]                                                # "18,300 IN INDIA" (lands on "Eighteen")
ONE_IN_4_S = "≈ 1 IN 4 · " + COMPUTED                                    # lands on "one in four" (18,300 ÷ 78,000 = 23.5%)
STAFF6_UNIT_S = "ONE FIGURE = 1,000 PEOPLE"
STAFF6_SRC_S = "NOKIA 20-F 2025"
assert (STAFF6_FIG_S, INDIA6_FIG_S) == ("≈ 78,000", "18,300 IN INDIA") and INDIA6_N == 18.3 and abs(FY25["employees_avg"] - 78_000) < 100
assert abs(india_staff_share - 0.25) < abs(india_staff_share - 0.20) and india_staff_share < 0.25   # "nearly one in four"
CHN6_HEAD_S = "NOKIA FACTORY · 2025"
CHN6_NAME_S = CHENNAI_NOW_S[0]                                           # "CHENNAI" (lit on "Chennai")
CHN6_WHAT_S = CHENNAI_NOW_S[1]                                           # "BASE STATIONS, RADIO CONTROLLERS, TRANSMISSION"
CHN6_SIZE_S = CHENNAI_NOW_S[2]                                           # "15,500 m² · LARGEST SITE NOKIA OWNS"
CHN6_SRC_S = "NOKIA 20-F 2025 · BY FLOOR AREA"
CHN6_GEN_S = "GENERIC DRAWING"
assert _in_doc("Chennai: Base Stations, Radio Controllers and") and FY25["chennai_m2"] == 15_500
# ---------------------------------------------------------------- VI, 6E: twice; what to take from it (lines 87-94)
TWICE_HEAD_S = "THE SELL-OFFS"                                           # 2F's head (its tally stick gets the second notch)
TWICE_1_S = ("1ST", "1989-1996", "9 BUSINESSES")                         # 2B
TWICE_2_S = ("2ND", f"{_d(DEAL['announced']).year}-{_d(DEAL['closed']).year}", "THE PHONES")   # 5B / 5C
assert TWICE_1_S[1] == SOLD_YEARS_S.split()[-1] and len(DIVESTED_1989_1996) == 9 and TWICE_2_S[1] == "2013-2014"
LESSON_HEAD_S = "WHAT TO TAKE FROM IT"                                   # (never "take from this": line 88)
LESSONS6 = (("1", "STRONG NUMBERS CAN MASK CHANGE", "CHAPTER III: €7.58B PROFIT IN 2007"),
            ("2", "PLATFORMS OUTLAST DEVICES", "CHAPTER IV: SYMBIAN 52% TO 38%"),
            ("3", "FEAR KEEPS BAD NEWS DOWN", "CHAPTER IV: THE STUDY'S FINDING"),
            ("4", "A FIRM IS MORE THAN ITS HIT", "CHAPTER VI: NETWORKS, PATENTS, BELL LABS"),
            ("5", "A BIG SHARE IS NO SHIELD", "FOR INVESTORS · SEE CHAPTERS III-IV"))
# (each re-worded so no plank repeats 3 spoken words of lines 89-93; the planks of stage 1's LESSONS did)
assert PROFIT_S.startswith("€7.58") and SYMBIAN_S == ("52%", "38%")
INVEST_S = "FOR INVESTORS"
LESSON_NOTE_S = NOT_ADVICE                                               # FOR EDUCATION ONLY · NOT FINANCIAL ADVICE
PRICE6_HEAD_S = PRICE_HEAD_S                                             # "SHARE PRICE · HELSINKI" (4F's bars, small)
FOUR6_S = (FOUR_S, "PHONES · Q4 2007")                                   # "4 IN 10" (1A's row)
# ---------------------------------------------------------------- VI, 6F: the limits (lines 95-98)
HIND_HEAD_S = LIMITS[0]                                                  # "HINDSIGHT" (lit on "hindsight")
HIND_SUB_S = LIMITS[2]                                                   # "MANY CHOICES LOOKED REASONABLE THEN"
SURV_HEAD_S = LIMITS[1]                                                  # "SURVIVORSHIP BIAS" (lit on "survivorship")
SURV_ONE_S, SURV_MANY_S, SURV_ILL_S = "ONE STORY TOLD", "MANY NEVER TOLD", "ILLUSTRATION"
PAST6_S = ("PAST RESULTS · NO PREDICTION", "NOT A RECOMMENDATION")
PRICE6_SPAN_S = PRICE_HI_S.split(" · ")[1] + " → " + PRICE_LO_S.split(" · ")[1]   # "Q4 2007 HIGH → Q3 2012 LOW"
assert PRICE6_SPAN_S == "Q4 2007 HIGH → Q3 2012 LOW"       # F.PAST_RESULTS re-worded (line 98 says its words)
assert Q_HINDSIGHT.startswith("At that time,") and Q_HINDSIGHT.endswith("years behind.")
# ---------------------------------------------------------------- the U6 payoff (stage 1's, kept) and the finale
END_PROFIT_S = "2007 PROFIT · " + eur_bs(DS[2007]["op"])                 # "2007 PROFIT · €7.58B" (line 99 has no year: these do)
END_PRICE_S = "2013 PRICE · " + eur_bs(DEAL["total"])                    # "2013 PRICE · €5.44B"
assert END_PROFIT_S.endswith("€7.58B") and END_PRICE_S.endswith("€5.44B") and LOGS_PROFIT > LOGS_PRICE
CLOSE_ROWS = (NOT_ADVICE, NOT_AFFILIATED)                                # F.DISCLAIMER on two rows (not words of line 100)
assert " · ".join(CLOSE_ROWS) == DISCLAIMER


