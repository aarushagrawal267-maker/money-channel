# ======================================================================================================================
# ================================ STAGE-4 BLOCK (31 Dec 2026): chapter VI (lines 78-93) and the finale (94-95) ========
# Every on-screen string of chapter VI and the finale, built only from the MODEL BLOCK, stage 1's FILM BLOCK and the
# STAGE-2 / STAGE-3 BLOCKS (no new research, no figure typed by hand). Worded for rule 5 (no 3 consecutive words of the
# line spoken while a text shows; quotes on RECREATION cards excepted). Honest limits: each attributed and dated, factual.
# Inserted by insert_block40_s4.py; everything outside it is stage 3's facts.py (md5 asserted).
# ======================================================================================================================
_CARE = " ".join(CARE.split())
_STORY = " ".join(STORY.split())
_K = PEOPLE["Verghese Kurien"]

# ---------------------------------------------------------------- 6A: why it worked (78-79): 1C's chain without the middlemen
S6A_HEAD = "WHY IT WORKED"                                       # (J6's own title; line 78 says "It worked because")
S6A_OLD = ("1945 · 1C", "VILLAGES", "CONTRACTOR", "MIDDLEMAN", C_POLSON[0])    # 1C's chain, recalled
S6A_OLD_NOTE = "PRIVATE BUYERS IN BETWEEN"
S6A_NEW = "THE FARMERS' OWN ROUTE"                               # not "the whole route to the customer" (line 78)
S6A_STEPS = ("SOCIETY", "UNION DAIRY", "BRAND", "MARKET")        # the steps (single words or two: rule 5)
S6A_OWNED = "EVERY STEP OWNED BY THE FARMERS"                   # not "the farmers owned" (line 78)
S6A_OWNED_SRC = SRC_PATTERN
S6A_WHY = (("THE DRYER", "FOR BUFFALO MILK · 1955"),
           ("ONE SELLER", "UNIONS MARKET JOINTLY"),
           ("AN ELECTED BOARD", "IT HIRES THE MANAGERS"))           # not "the unions sold as one" / "managers answered" (79)
assert "established in 1973 to jointly market" in _DOC and "professionals are accountable to leaders elected by producers" in _DOC

# ---------------------------------------------------------------- 6B: outside money at both moments; a sheltered market (80-81)
S6B_HEAD = "OUTSIDE MONEY · TWICE"                               # not "outside money helped" (line 80)
S6B_1955 = ("1955 · " + S2D_LAKH_SUB, "UNICEF · NEW ZEALAND · FAO")          # not "the powder plant" (line 80)        # 2D's three crates (S2D_HELP)
S6B_OF = ("1970–1996 · OPERATION FLOOD", "EEC GIFT VIA THE WFP · WORLD BANK LOANS")   # 4C's sacks and drums; 4D's loans
S6B_SRC = SRC_HIST + " · " + SRC_NDDB_OF + " · " + SRC_WB98
S6B_WALL = ("A PROTECTED MARKET", "INDIAN DAIRY · ILLUSTRATION")    # the yard's wall: an ILLUSTRATION of her point
S6B_Q = [_frag("“…nurtured in a context where"), _frag("Indian dairy was sheltered"), _frag("from global competition…”")]
S6B_Q_HDR = "S. NARAYANAN · ECONOMIST · THE INDIA FORUM · 2 DEC 2019"
S6B_ROLE = ("SUDHA NARAYANAN", "ECONOMIST · HER OWN PUBLISHED WORDS")
assert S2D_HELP[0][0] == "UNICEF" and S2D_HELP[1][0] == "NEW ZEALAND" and S2D_HELP[2][0] == "FAO"
assert "(a protected market, a growing city demand)" in _CARE and "Sudha Narayanan (economist)" in _DOC and "2 Dec 2019" in _DOC and "World Bank loans" in _DOC
assert OF["launched"] == 1970 and OF["ended"] == 1996

# ---------------------------------------------------------------- 6C: copies did not succeed everywhere; ANSWER C (82-84)
S6C_HEAD = "NOT EVERYWHERE"                                      # not "did not succeed everywhere" (line 82)
S6C_COPIES = ILLUSTRATION + " · COPIES"
S6C_WB = (SRC_WB98, "STATE INTERFERENCE", "IN APPOINTMENTS, STAFFING, PRICES")   # "Where state governments interfere in
S6C_CRIT = ("CRITICS · AS S. NARAYANAN REPORTS · 2019", "POLITICS · CULTURE · CASTE")   # "managerial appointments, staffing
S6C_WOMEN = ("EXTRA WORK", "LARGELY ON WOMEN")                   # (CARE's words) not "the burden on women" (line 83)
_Q2 = _frag("“…'behave like multinationals'…”")                    # (the research's straight quotes; typeset curly)
S6C_Q = [_frag("“…increased the burden on women…”"), _Q2.replace("'", "‘", 1).replace("'", "’", 1)]
S6C_Q_HDR = SRC_TIF19
S6C_Q2_HDR = "CITED BY S. NARAYANAN · 2 DEC 2019"                 # not "observers she cites" (line 84)
S6C_Q_NOTE = ("LINE 1: HER WORDS", "LINE 2: OBSERVERS SHE CITES · IN OTHER STATES")
S6C_ANS = ("C · ANSWERED", "STATE INTERFERENCE,", "LOCAL POLITICS, CASTE")
assert "Where state governments interfere in managerial appointments, staffing levels or through price controls" in _DOC
assert "attributed variously to political interference, cultural differences, caste issues" in _DOC
assert "the extra work falls largely on women (Narayanan)" in _CARE
assert "OF \"increased the burden on women\"" in _DOC and "\"'behave like multinationals'\"" in _DOC
assert "\"Several observers have pointed out\"" in _DOC
assert LOOPS["C"][0] == "C" and "where state governments interfered or local politics and caste intruded" in _STORY

# ---------------------------------------------------------------- 6D: the March 2006 board; the December 2026 squeeze (85-87)
S6D_HEAD = "THE BOARD · 2006"
S6D_BOARD = ("GCMMF BOARD", f"{GOVERNANCE_2006['board_size']} UNION CHAIRMEN", "NO-CONFIDENCE MOVE BY MOST OF THEM")
S6D_CHAIR = ("V. KURIEN", "GCMMF CHAIRMAN · 1973–2006", ROLE_ONLY)
S6D_STAMP = ("RESIGNED", S6_RESIGNED)                            # RESIGNED · 20 MAR 2006
S6D_SRC = SRC_UNI06 + " · ACCEPTED " + dmy(GOVERNANCE_2006["accepted"])      # UNI · 20 MAR 2006 · ACCEPTED 24 MAR 2006
S6D_COST_HEAD = "COSTS · DEC 2026"
_FP = KAIRA_FAT_PRICE_DEC26
S6D_FAT = ("FAT PRICE · PER KG", f"₹{_FP['before_rs_per_kg_fat']} TO ₹{_FP['after_rs_per_kg_fat']}", f"+{S6_FAT[0]}%")
S6D_FEED = ("FEED · 70 KG BAG", f"₹{grp(_FP['feed_70kg'][0])} TO ₹{grp(_FP['feed_70kg'][1])}", f"+{S6_FAT[1]}%")
S6D_FAT_Q = ("+?.?%", "+??.?%")
S6D_AXIS = ("RISE IN ONE MONTH", (0, 4, 8, 12))
S6D_ONE = ("AMUL DAIRY (KAIRA UNION) · FROM " + dmy(_FP["effective"]), "ONE UNION, ONE MONTH")
S6D_SRC2 = SRC_FAT                                               # AS REPORTED · DESHGUJARAT · 2 DEC 2026
assert S6D_FAT[1:] == ("₹875 TO ₹895", "+2.3%") and S6D_FEED[1:] == ("₹1,720 TO ₹1,920", "+11.6%")   # (Hind has no →)
assert abs(_FP["after_rs_per_kg_fat"] / _FP["before_rs_per_kg_fat"] - 1 - S6_FAT[0] / 100) < 0.0005
assert abs(_FP["feed_70kg"][1] / _FP["feed_70kg"][0] - 1 - S6_FAT[1] / 100) < 0.0005
assert "chairman, GCMMF (1973-2006)" in _K["roles"] and GOVERNANCE_2006["accepted"] == date(2006, 3, 24)
assert "all the 12 district dairy cooperative producers' union chairmen, who constitute the GCMMF board" in _DOC
assert "a recent decision of majority of the board members to pass a no-confidence motion" in _DOC

# ---------------------------------------------------------------- 6E: Kurien's own caution, 1987 (88)
S6E_Q = [_frag("“Operation Flood is not an all"), _frag("purpose poverty removal program.”")]
S6E_Q_HDR = "V. KURIEN · 1987 · QUOTED IN HIS MAY 2004 CASE STUDY"
S6E_CHIT = ("HIS OWN CAUTION", "V. KURIEN · NDDB CHAIRMAN 1965–1998", ROLE_ONLY)
assert " ".join(s.strip("“”") for s in S6E_Q) == S6_QUOTE and "chairman, NDDB (1965-1998)" in _K["roles"]
assert QUOTES["not_poverty_program"][1:3] == ("Verghese Kurien, 1987", "quoted in his May 2004 case study")

# ---------------------------------------------------------------- 6F: four plain lessons, as objects (89-93)
S6F_HEAD = "FOUR LESSONS"
S6F_GENERAL = "GENERAL LESSONS · NOT ADVICE"
S6F_LESSONS = ("OWN THE ROUTE", "POOL TO BARGAIN", "FIX THE BOTTLENECK", "CHECK SOURCE AND DATE")   # not the spoken lines (90-93)
S6F_SUBS = ("FARM TO CUSTOMER", "MANY CANS, ONE SELLER", "LIKE THE 1955 DRYER", "EVERY FIGURE DATED")
S6F_HONEST = (EDUCATION, NOT_LISTED)
assert len(S6F_LESSONS) == len(S6_LESSONS) == 4

# ---------------------------------------------------------------- U6's payoff (chalked after line 93; held 0.5 s)
PAYOFF_OVERRIDE = {**PAYOFF_OVERRIDE, 6: (PAYOFF[6][0], "OWNERSHIP · A DRYER · ONE SELLER", "AND ITS LIMITS, EACH DATED")}
assert PAYOFF_OVERRIDE[5][2] == "≈ 1 LITRE IN 20 OF INDIA'S MILK · COMPUTED"

# ---------------------------------------------------------------- the finale (94-95): 1A's one can and 12.4 pools glow again
SF_94 = SF_1948[0] + " · " + SF_1948[1]                         # 1948 · 2 VILLAGE SOCIETIES (lands on "two")
SF_94_SUB = "ONE CAN · ≈ 250 L A DAY · " + SRC_HIST
SF_95A = SF_TODAY[0] + " · ≈ " + grp(VILLAGES["amul.com, read 31 Dec 2026"]) + " VILLAGE SOCIETIES"   # TODAY · ≈ 18,600 VILLAGE SOCIETIES
SF_95A_SRC = SRC_WEB
SF_95B = S5B_LITRES                                               # 3.1 CRORE L A DAY (lands on "three")
SF_95B_SUB = f"= {POOLS_TODAY:.1f} POOLS · " + SRC_FY26
assert SF_TODAY[1] == SF_95A.split(" · ", 1)[1] + " · " + SF_95A_SRC and SF_95B == "3.1 CRORE L A DAY"
assert END_ROWS == ("FOR EDUCATION ONLY · AMUL IS A CO-OPERATIVE, NOT A LISTED COMPANY", "ALL ₹ FIGURES NOMINAL UNLESS MARKED COMPUTED")
