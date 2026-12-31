# =====================================================================================================================
# ============================== THE STAGE-3 BLOCK (31 Dec 2026): chapters IV-V (lines 48-74) =========================
# =====================================================================================================================
# Every on-screen string of chapters IV and V that is not in the FILM BLOCK or the STAGE-2 BLOCK, computed from the MODEL
# BLOCK and the blocks above and asserted. Quotes and quoted phrases are checked word for word against the research file's
# docstring (_in_doc, defined in the STAGE-2 BLOCK); every source label's date too. No new research; nothing here changes a
# figure the voice says. CARE: Bhargava's 93 percent only as his words (2022) on a typed RECREATION card; the 1980s
# localisation percentages (SECOND) are left out; supplier stakes AS OF 31 MAR 2026; the $20 billion is the WHOLE component
# industry's; the market-share dots are passenger CARS per Ward's, never joined to later measures; no names or blame in the
# 1997 dispute; the government renounced the 2002 rights issue; the IPO without any return figure; "the government" only.

# ------------------------------------------------------------------------- dated source labels (stage 3)
SRC_WARDS01 = "WARD'S · MAY 2001"                          # [WARDS-2001] (May 2001 per the search listing)
SRC_SMC02 = "SUZUKI GLOBAL NEWS · 16 MAY 2002"             # [SMC-2002]
SRC_SMCHIST = "SUZUKI · CORPORATE HISTORY"                 # [SMC-HIST] (1997 arbitration, 1998 settled, 2002 majority, 2007 renamed)
SRC_ES0203 = "ECONOMIC SURVEY 2002-03"                     # [ES-2002-03] rights offer renunciation
SRC_ES0304 = "ECONOMIC SURVEY 2003-04"                     # [ES-2003-04] offer for sale, 27.5% of equity
SRC_BT06 = "BUSINESS TODAY · 30 NOV 2006"                  # [BT-2006] Rs 125, 10.68 times
SRC_UNI07 = "UNI · 10 MAY 2007"                            # [UNI-2007] two tranches, the last 10.27%, Rs 2,360 crore
SRC_WARDS07 = "WARD'S · MAY 2007"                          # [WARDS-2007] 32 financial institutions
assert _in_doc("May 2001", "16 May 2002", "Economic Survey 2002-03", "Economic Survey 2003-04", "Business Today, 30 Nov 2006",
               "via OneIndia, 10 May 2007", "\"Indian Government Exits Maruti\", May 2007", "Suzuki Motor Corporation, corporate History")
assert SRC_ACP07 == "AUTOCAR PROFESSIONAL · 4 SEP 2007" and _in_doc("Autocar Professional, 4 Sep 2007")
assert SRC_PR2008 == "MARUTI SUZUKI · PRESS RELEASE · 13 DEC 2008" and _in_doc("13 Dec 2008")

# ------------------------------------------------------------------------- IV · THE SUPPLIERS (lines 48-59)
# 4A kits from Japan assembled at Gurgaon (Autocar Professional, 2022); Bhargava's phased plan in his own words (2022)
S4_KITS_HEAD = "ASSEMBLED FROM KITS"
S4_KIT_ROWS = ("CKD KIT", "FROM: JAPAN", "TO: GURGAON")                          # crate stencils (plain type)
S4_KIT_NOTE = ("CKD = COMPLETELY KNOCKED-DOWN", "DEC 1983 ONWARD · " + SRC_ACP800)
S4_PHASED_Q = ("we adopted a phased manufacturing programme under which we had to reduce the level of global content in "
               "the car by about 93 percent within five years.")                # Bhargava, 14 Aug 2022: HIS words, not a measure
S4_PHASED_HEAD = "R. C. BHARGAVA"
S4_PHASED_SRC = SRC_BHAR22[11:]                                                  # AUTOCAR PROFESSIONAL · 14 AUG 2022
S4_PHASED_NOTE = "HIS WORDS · NOT A MEASURED SHARE"                 # quoted, never charted
S4_PLAN_YEARS = 5                                                                # "within five years" (his words)
S4_PLAN_SLATS = tuple(f"YEAR {k}" for k in range(1, S4_PLAN_YEARS + 1))
S4_PLAN_PERIOD = "PLAN PERIOD · " + LOCALISATION[1][0].replace("-", "–")        # PLAN PERIOD · 1983–88
assert EARLY_KITS.startswith("CKD kits from Japan assembled at Gurgaon") and LOCALISATION[0][0] == "Dec 1983"
assert _in_doc("completely-knocked-down kits from Japan, with local assembly at Gurgaon", S4_PHASED_Q,
               "While we started off as CKD assembly, " + S4_PHASED_Q)
assert LOCALISATION[1][2] == 93 and "quote, don't chart" in LOCALISATION[1][3]
assert all("SECOND" in row[3] for row in LOCALISATION[2:5])                      # the 1980s percentages: left out
# 4B the parts makers: set up and nurtured by Maruti (2008); three of them still part-owned (31 Mar 2026)
S4_MAKERS_HEAD = "THE PARTS MAKERS"
S4_NURTURE = ("IN MARUTI SUZUKI'S WORDS", "“SET UP AND NURTURED BY MARUTI SUZUKI”", SRC_PR2008)
S4_ASSOC = [(n.upper(), f"INCORPORATED {y}", s) for (n, y, s) in ASSOC_S]        # names in plain type, no logos
S4_STAKE_HEAD = ("MARUTI'S STAKE", "AS OF 31 MAR 2026")
S4_STAKE_NOTE = (S4_STAKE_HEAD[1], SRC_AR26[16:], "YEAR: FROM THE CIN")   # AS OF 31 MAR 2026 / ANNUAL REPORT 2025-26
S4_LANE_NOTE = ("ILLUSTRATION", "PARTS ON FEEDER LANES")
assert _in_doc("the auto component companies, set up and nurtured by Maruti Suzuki, became the foundation")
assert S4_ASSOC == [("BHARAT SEATS", "INCORPORATED 1986", "14.81%"), ("SKH METALS", "INCORPORATED 1986", "37.03%"),
                    ("JAY BHARAT MARUTI", "INCORPORATED 1987", "29.28%")]
assert _in_doc("As of 31st March 2026", "Bharat Seats 14.81%", "SKH Metals 37.03%", "Jay Bharat Maruti 29.28%")
# 4C the supplier base on one scale: about 225 vendors (Dec 2008) and 450+ Tier-I (direct) suppliers (FY2025-26)
S4_BASE_HEAD = "THE SUPPLIER BASE"
S4_V08 = (VENDORS_2008_S.split(" · ")[0].replace(" VENDORS", ""), "VENDORS · DEC 2008")       # ≈ 225 / VENDORS · DEC 2008
S4_V08_YEARS = f"{2008 - FIRST_DELIVERY.year} YEARS IN · " + SRC_PR2008                        # 25 YEARS IN
S4_LISTED = "MANY: LISTED COMPANIES"
S4_V26 = (SUPPLIERS_S.split(" ")[0], "TIER-I (DIRECT) SUPPLIERS", "FY2025-26 · " + SRC_AR26)   # 450+
S4_V26_YEAR = SUPPLIERS_S.split(" · ")[1]                                         # FY2025-26
S4_CARD08 = ("DEC 2008 · " + S4_V08_YEARS.split(" · ")[0], S4_LISTED, SRC_PR2008[:-14])     # ... · MARUTI SUZUKI · PRESS RELEASE
S4_V08_SRC = "MARUTI SUZUKI · " + SRC_PR2008[-11:]                                 # MARUTI SUZUKI · 13 DEC 2008 (by the 225)
S4_CARD26 = ("SOURCE · " + S4_V26_YEAR, SRC_AR26[16:])                             # ANNUAL REPORT 2025-26
S4_PEGS = (225, 450)                                                             # pegs on one board: 1 peg = 1 supplier
S4_PEG_UNIT = ("1 PEG = 1 SUPPLIER", "SAME SCALE ON BOTH BOARDS")
S4_PEG_NOTE = "COUNTS AS EACH SOURCE GIVES THEM"
assert VENDORS == {"Dec 2008": "around 225 vendors", "FY2025-26": "450+ Tier-I suppliers"}
assert S4_V08 == ("≈ 225", "VENDORS · DEC 2008") and S4_V26[0] == "450+" and S4_V08_YEARS.startswith("25 YEARS IN")
assert S4_CARD08 == ("DEC 2008 · 25 YEARS IN", "MANY: LISTED COMPANIES", "MARUTI SUZUKI · PRESS RELEASE")
assert S4_V08_SRC == "MARUTI SUZUKI · 13 DEC 2008"
assert S4_CARD26 == ("SOURCE · FY2025-26", "ANNUAL REPORT 2025-26") and S4_V26_YEAR == "FY2025-26"
assert S4_STAKE_NOTE[:2] == ("AS OF 31 MAR 2026", "ANNUAL REPORT 2025-26") and S4_PLAN_PERIOD == "PLAN PERIOD · 1983–88"
assert _in_doc("a strong base of around 225 vendors and many of them are listed on stock exchanges", "\"450+ Tier-I suppliers\"")
assert S4_PEGS[0] == int(VENDORS["Dec 2008"].split()[1]) and S4_PEGS[1] == int(VENDORS["FY2025-26"].split("+")[0])
# 4D 91 of every 100 coins lit (91.06%, FY2025-26; 94.36% in FY2024-25); the 2008 claim attributed to Maruti
S4_COIN_HEAD = "BOUGHT IN INDIA"
S4_COINS = (100, INPUTS_COINS)                                                   # 100 coins, 91 lit
S4_COIN_UNIT = "1 COIN = ₹1 OF EVERY ₹100 OF INPUTS"
S4_INPUTS_SUB = ("OF INPUTS BY VALUE, SOURCED", "DIRECTLY FROM WITHIN INDIA")
S4_INPUTS_SRC = "FY2025-26 · " + SRC_AR26[16:]                                  # FY2025-26 · ANNUAL REPORT 2025-26
S4_PREV = "FY2024-25: " + INPUTS_PREV_S                                          # FY2024-25: 94.36%
S4_EV = ("LOWER IN FY2025-26:", "“LARGELY ON ACCOUNT OF EVs”", SRC_AR26)
S4_FOUND = ("MARUTI SUZUKI, ON THE 1990s", "“…BECAME THE FOUNDATION FOR", "GLOBAL CAR COMPANIES AS WELL.”", SRC_PR2008[16:])
S4_FOUND_DIAG = ("INDIA'S PARTS MAKERS", "MARUTI", "OTHER CARMAKERS", "ILLUSTRATION · GENERIC SHAPES")
assert S4_COINS == (100, 91) and INPUTS_S == "91.06%" and S4_PREV == "FY2024-25: 94.36%"
assert _in_doc("Directly from within India\" 91.06% (FY26) and 94.36%", "(FY25), lower \"largely on account of EVs\"")
assert _in_doc("became the foundation for global car companies as well.", "foreign investment allowed into India")
# 4E component exports (the WHOLE industry, Bhargava, Dec 2023); service stations beyond the cities (2022)
S4_EXP_HEAD = "COMPONENT EXPORTS"
S4_EXP_FIG = f"OVER ${COMPONENT_EXPORTS_USD / 1e9:.0f} BILLION"                  # "more than USD20 billion" (re-worded: rule 5)
S4_EXP_PER = "EACH YEAR · IN COMPONENT EXPORTS"
S4_EXP_SUB = ("INDIA'S WHOLE COMPONENT INDUSTRY", "NOT MARUTI ALONE")
S4_EXP_SRC = SRC_BHAR23                                                          # BHARGAVA · AUTOCAR PROFESSIONAL · 15 DEC 2023
S4_BOX_ROWS = ("AUTO COMPONENTS", "EXPORT")                                      # stencils on the container
S4_SERVICE = ("SERVICE STATIONS", "BEYOND THE CITIES", "FOR 800 OWNERS", SRC_BHAR22[11:])   # the 2022 interview
S4_SERVICE_NOTE = "ILLUSTRATION · NOT A MAP"
S4_LEGEND = ("LARGE CITY", "SERVICE STATION")
assert COMP_EXPORTS_S == "MORE THAN $20 BILLION A YEAR" and COMPONENT_EXPORTS_USD == 20e9
assert S4_EXP_FIG == "OVER $20 BILLION" and COMP_EXPORTS_S[len("MORE THAN "):].startswith(S4_EXP_FIG[5:])
assert _in_doc("components today: \"They export more than USD20 billion worth of components at present.\"")
assert _in_doc("MASS service stations for 800 owners outside cities")
# 4F the market share then, a labelled dot (Ward's: passenger cars, about 1998); rivals; question B returns
S4_SHARE_HEAD = "MARKET SHARE · PASSENGER CARS"
S4_SHARE_DOT = (SHARE_98_S, "ABOUT 1998", "“THREE YEARS AGO”", SRC_WARDS01)    # Ward's, May 2001: "Three years ago ..."
S4_SHARE_NOTE = "ONE DOT = ONE SOURCE, ONE MEASURE"
S4_RIVALS = ("NEW RIVALS", "GENERIC SHAPES")
S4_NEXT = "NEXT: V · CONTROL"
assert MARKET_SHARE["about 1998, passenger cars ('three years ago' in a May 2001 article)"] == 83.0 and SHARE_98_S == "≈ 83%"
assert _in_doc("Three years ago, Maruti Udyog Ltd.", "owned 83% of the passenger car market")
assert "within five years" in S4_PHASED_Q and len(S4_PLAN_SLATS) == 5 and S4_FOUND[3] == "PRESS RELEASE · 13 DEC 2008"
assert S4_SERVICE[3] == "AUTOCAR PROFESSIONAL · 14 AUG 2022" and S4_INPUTS_SRC == "FY2025-26 · ANNUAL REPORT 2025-26"

# ------------------------------------------------------------------------- V · CONTROL (lines 60-74)
# the stake ladder on 1F's rack (same scale: 100% = 1,850 world px); every step lands with its own year
S5_STEPS = [(26.0, "1982"), (40.0, "1987"), (50.0, "1992"), (54.2, "MAY 2002"), (58.53, "31 MAR 2026")]
S5_FMT = {26.0: "26%", 40.0: "40%", 50.0: "50%", 54.2: "54.2%", 58.53: "58.53%"}
S5_MARK = {26.0: "1982", 40.0: "1987", 50.0: "1992", 54.2: "2002", 58.53: "2026"}
S5_RACK_HEAD = "SUZUKI'S STAKE"
S5_RACK_TITLE = "SUZUKI'S SHARE OF MARUTI · THE RACK FROM CHAPTER I"
S5_RACK_SRC = ("1982: " + SRC_BHAR23, "1987, 1992: " + SRC_ACP07)
S5_EQUAL = ("EQUAL PARTNERS", "“A 50/50 JOINT VENTURE”", SRC_WARDS01)
S5_GHOST = "AGREED 1982: " + F_OPTION                                            # AGREED 1982: TO 40% WITHIN 5 YEARS
assert [(v, S5_FMT[v]) for v, _ in S5_STEPS] == [(v, s) for (_, s), (v, _) in zip(STAKE_S, S5_STEPS)]
assert [v for v, _ in S5_STEPS] == [SUZUKI_STAKE[y] for y in (1982, 1987, 1992, 2002, 2026)]
assert [y for y, _ in STAKE_S] == [1982, 1987, 1992, 2002, 2026] and S5_STEPS[3][1] == "MAY 2002" and RIGHTS_2002["signed"].month == 5
assert S5_STEPS[4][1] == STAKE_NOW_S[1] == "31 MAR 2026" and STAKE_NOW_S[0] == "58.53%"
assert _in_doc("a 50/50 joint venture between Japan's Suzuki Motor Corp. and the Indian government", "By 1992, it was an equal partner.")
assert JV["option_to_pct"] == SUZUKI_STAKE[1987] and S5_GHOST == "AGREED 1982: TO 40% WITHIN 5 YEARS"
# 5B the 1997 dispute (no names, no blame) and the market-share dots (Ward's: passenger cars), Bhargava's words on the edge
S5_DISPUTE_HEAD = "A DISPUTE, THEN RIVALS"
S5_ENVELOPE = ("ARBITRATION", "SEP 1997", "OVER AN APPOINTMENT")
S5_SETTLED = ("SETTLED", "JUN 1998")
S5_DISPUTE_SRC = SRC_SMCHIST
S5_SHARE_DOTS = ((83.0, SHARE_98_S, "≈ 1998"), (56.8, SHARE_2000_S, "2000"))
S5_SHARE_NOTE = ("PASSENGER CARS · " + SRC_WARDS01, "DOTS, NOT A TREND LINE")
S5_EDGE_Q = ("Low cost of ownership, and convenience in terms of access to dealers, were some of the key differentiators.")
S5_EDGE_HEAD = "R. C. BHARGAVA"
S5_EDGE_SRC = SRC_BHAR22[11:]
assert "Sep 1997" in DISPUTE_1997_98 and "Jun 1998" in DISPUTE_1997_98 and "senior executive" in DISPUTE_1997_98
assert _in_doc("1997 Sep arbitration", "1998 Jun dispute settled", "Maruti's market share plummeted to 56.8%", S5_EDGE_Q)
assert MARKET_SHARE["2000, passenger cars"] == 56.8 and SHARE_2000_S == "56.8%"
# 5C May 2002: the rights issue the government renounced; Suzuki to 54.2% (a majority); the control premium
S5_MAJ_HEAD = "CONTROL"
S5_RIGHTS = ("RIGHTS ISSUE · MAY 2002", RIGHTS_S, "THE GOVERNMENT RENOUNCED ITS RIGHTS")
S5_RIGHTS_SRC = ("₹400 CRORE, PREMIUM: " + SRC_SMC02, "RENOUNCED: " + SRC_ES0203)
S5_542_SRC = (S5_FMT[54.2] + ": " + SRC_SMC02[:-14], SRC_SMC02[-11:])          # 54.2%: SUZUKI GLOBAL NEWS / 16 MAY 2002
S5_CONTROL = "MAJORITY: OVER 50%"
S5_PREMIUM = ("CONTROL PREMIUM", PREMIUM_CTRL_S, "PAID TO THE GOVERNMENT")
assert RIGHTS_S == "₹400 CRORE" and RIGHTS_2002["total_rs"] == 4e9 and abs(rights_2002_check - RIGHTS_2002["total_rs"]) < 0.01e9
assert PREMIUM_CTRL_S == "₹1,000 CRORE" and RIGHTS_2002["control_premium_rs"] == 1_000 * CRORE
assert _in_doc("Suzuki's stake in Maruti will increase from 50 percent to 54.2 percent.", "rights offer renunciation and Control premium",
               "to the government as a control premium", "2002 May \"Suzuki gains a majority stake\"")
# 5D June 2003: the public offer (a RECREATION certificate: real words only), oversubscribed; later two tranches
S5_IPO_HEAD = "THE PUBLIC OFFER"
S5_CERT = ("MARUTI UDYOG LIMITED", "OFFER FOR SALE", IPO_S[0], "FINAL OFFER PRICE", IPO_S[1] + " A SHARE")
S5_CERT_NOTE = (RECREATION + " · WORDS FROM THE SOURCES", IPO_S[3] + " OF THE EQUITY · " + SRC_ES0304, "PRICE, DEMAND: " + SRC_BT06)
S5_OVER = ("OVERSUBSCRIBED", IPO_S[2])                                           # 10.68×
S5_TRAY = ("THE GOVERNMENT'S SHARES", "NOT TO SCALE")
S5_TRANCHES = ("TWO TRANCHES", "BOUGHT BY FINANCIAL INSTITUTIONS · " + SRC_UNI07)
S5_PUBLIC = "THE PUBLIC"
S5_BUNDLES = (IPO_S[0][-4:], str(GOVT_EXIT_2007["date"].year - 1), "LAST")      # 2003, 2006, the last (its date lands on its word)
S5_TRAY_HEAD = S5_TRAY[0] + " · " + S5_TRAY[1]
assert IPO_S[:4] == ("JUNE 2003", "₹125", "10.68×", "27.5%") and IPO_2003["opened"] == "June 2003" and IPO_2003["price_rs"] == 125
assert _in_doc("Maruti Udyog Ltd, \"Offer for sale\", 27.5% of equity", "final offer price of Rs 125", "oversubscribed 10.68 times")
assert _in_doc("Later in two tranches, it sold the remaining 18.27 per cent shares to financial institutions.")
assert GOVT_2006["rs_crore"] == 1_580 and GOVT_EXIT_2007["date"].year == 2007                  # the two tranches: 2006, May 2007
# 5E 10 May 2007: the last 10.27% (₹2,360 crore, to financial institutions); the government exits; the new name
S5_EXIT_HEAD = "THE LAST SHARES"
S5_EXIT = (EXIT_S[0], EXIT_S[1], EXIT_S[2], f"TO {GOVT_EXIT_2007['buyers']} FINANCIAL INSTITUTIONS")
S5_EXIT_SRC = SRC_UNI07 + " · " + SRC_WARDS07
S5_OWNERS = ("THE JOINT-VENTURE PARTNERS", "SUZUKI", "THE GOVERNMENT", "GOVERNMENT EXITS")
S5_PLATE_OLD = ("MARUTI UDYOG", "LIMITED")
S5_PLATE_NEW = ("MARUTI SUZUKI", "INDIA LIMITED")                               # a two-line plate (the name; plain type)
S5_RENAMED = ("RENAMED · " + str(RENAMED[0]), SRC_SMCHIST, SRC_ACP07)
assert EXIT_S == ("THU 10 MAY 2007", "10.27%", "₹2,360 CRORE") and GOVT_EXIT_2007["buyers"] == 32
assert _in_doc("Government exits from Maruti, sells 10.27 per cent stake", "\"29,679,709 shares\" to \"32 financial")
assert RENAMED == (2007, "Maruti Suzuki India Limited") and " ".join(S5_PLATE_NEW).upper() == RENAMED[1].upper()
assert _in_doc("2007 renamed Maruti Suzuki", "rename the company Maruti Suzuki India")
# 5F 58.53% (31 Mar 2026); question B answered; about twenty years from the agreement to control
S5_NOW = (STAKE_NOW_S[0], STAKE_NOW_S[1], STAKE_NOW_S[1] + ": " + SRC_AR26)
S5_LADDER_HEAD = "THE STAKE LADDER · " + S5_STEPS[0][1] + "–" + S5_STEPS[-1][1][-4:]   # 1982–2026
S5_YEARS = f"≈ {CONTROL_YEARS} YEARS · OCT 1982 – MAY 2002 · {COMPUTED}"
S5_ANSWER = ("QUESTION B", "ANSWER: IN AGREED STEPS", " · ".join(S5_FMT[v] for v, _ in S5_STEPS[:4]))
S5_NEXT = "NEXT: VI · THE END OF THE CAR"
assert S5_YEARS == "≈ 20 YEARS · OCT 1982 – MAY 2002 · COMPUTED" and JV["signed"].month == 10
assert 19.5 < (RIGHTS_2002["signed"] - JV["signed"]).days / 365.25 < 20.0 and CONTROL_YEARS == 20
assert S5_ANSWER[2] == "26% · 40% · 50% · 54.2%" and _in_doc("As of 31st March 2026, SMC holds 58.53% of its equity stake.")
assert S5_BUNDLES == ("2003", "2006", "LAST") and S5_LADDER_HEAD == "THE STAKE LADDER · 1982–2026"
assert S5_RIGHTS[1] == "₹400 CRORE" and S5_PREMIUM[1] == "₹1,000 CRORE" and S5_EQUAL[2] == "WARD'S · MAY 2001"
assert S5_542_SRC == ("54.2%: SUZUKI GLOBAL NEWS", "16 MAY 2002")
