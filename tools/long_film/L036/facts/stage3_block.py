# ============ THE STAGE-3 BLOCK (30 Dec 2026): chapters IV-V (lines 56-87); every new on-screen string, asserted =======
# ============ (the MODEL BLOCK, stage 1's FILM BLOCK and the STAGE-2 BLOCK above are untouched; stage 4 adds below) ====
# =====================================================================================================================
def _f2(v):
    """₹ with Indian grouping and two decimals: _f2(1967.84) -> '₹1,967.84'"""
    return f"₹{grp(int(v))}.{round((v % 1) * 100):02d}"


assert _f2(1_967.84) == "₹1,967.84" and _f2(104.83) == "₹104.83" and _f2(exposure) + " CRORE" == EXPO_S
# ---------------------------------------------------------------- 4A: the RBI's question (JC-1, 31 May 1992)
S4_HEAD_A = "SBI'S BOOKS · APRIL 1992"
S4_ENQ_S = "RBI ENQUIRIES SINCE JAN 1992"                       # [JC-1] "since January 1992" (rule 5: not the voice's words)
assert "since January 1992" in _DOC1
S4_ASK_S = S3_ASK_D + " · THE REQUEST TO SBI"                    # "2 APR 1992 · THE REQUEST TO SBI"
S4_ONLY_S = "ONLY JANUARY'S STATEMENT"
assert "could give only January 1992" in _DOC1
S4_MONTHS = ("JAN 1992", "FEB 1992", "MAR 1992")                  # a picture: statement slots; only January's is given
S4_MONTH_STRIP = ("JAN", "FEB", "MAR", "APR")                     # 4A's painted month strip (1992)
S4_SRC_A = SRC_JC1.replace("RBI JANAKIRAMAN COMMITTEE", "RBI COMMITTEE")   # "RBI COMMITTEE · FIRST REPORT · 31 MAY 1992"
# ---------------------------------------------------------------- 4B: SBI's hole, the money paid back, NHB's cheques (JC-6)
S4_SHORT_B = buckets(SBI_SHORTFALL_CRORE)                         # 6.49 buckets (dashed: the hole)
S4_REPAID_B = buckets(sbi_repaid)                                 # 6.2272 buckets poured back
S4_NHB_B = buckets(NHB_FUNDED_CRORE)                              # 4.8975 buckets traced to NHB
assert (round(S4_SHORT_B, 2), round(S4_REPAID_B, 2), round(S4_NHB_B, 2)) == (6.49, 6.23, 4.90)
assert S4_NHB_B < S4_REPAID_B < S4_SHORT_B
S4_SHORT_S = SHORT_S + " SHORT"                                   # "₹649 CRORE SHORT"
S4_REPAID_S = f"≈ ₹{round(sbi_repaid)} CRORE PAID BACK"           # "≈ ₹623 CRORE PAID BACK" (the voice: "about ₹623 crore")
S4_REPAID_SUB = REPAID_S + " · 13–24 APR 1992"                    # "₹622.72 CRORE · 13–24 APR 1992"
assert S4_REPAID_S == "≈ ₹623 CRORE PAID BACK" and "13-24 April 1992" in _DOC1 and REPAY_DAYS == 12
S4_NHB_S = NHB_S                                                  # "₹489.75 CRORE"
S4_CHEQUES = 7
assert "seven cheques drawn by the NHB" in _DOC1
S4_NHB_SUB = "TRACED TO SEVEN NHB CHEQUES"                        # rule 5: not "seven cheques drawn by"
S4_NHB_SRC = "THE COMMITTEE'S FINDING · 29 APR 1993"
S4_HEAD_B = "SBI'S HOLE · APRIL 1992"
# ---------------------------------------------------------------- 4C: musical chairs (the committee's image, JC-6)
assert MUSICAL_CHAIRS.startswith("like a game of musical chairs") and MUSICAL_CHAIRS.endswith("when the music stopped.")
S4_CHAIRS_QUOTE = "“... " + MUSICAL_CHAIRS + "”"                  # on a RECREATION page (an excerpt)
S4_CHAIRS_TAG = "MUSICAL CHAIRS · THE COMMITTEE'S IMAGE"
S4_CHAIRS_NOTE = "EACH TANK = A BANK · NO REAL BANK"
S4_CAUGHT_S = "CAUGHT HERE"
# ---------------------------------------------------------------- 4D: the report (23 Apr 1992), the committee a week later (JC-1)
S4_DAYS = tuple(range(23, 31))                                    # 23 .. 30 APR 1992
assert days_report_to_committee == 7 and S4_DAYS[-1] - S4_DAYS[0] == days_report_to_committee
S4_WEEK_S = f"{days_report_to_committee} DAYS"                   # "7 DAYS"
S4_COMMITTEE_S = ("RBI COMMITTEE SET UP", "30 APR 1992", "THE JANAKIRAMAN COMMITTEE")
assert any(d == date(1992, 4, 30) and "Janakiraman Committee" in e for (d, e, _s) in TIMELINE)
S4_TOI = (TOI_CARD.split(" · ")[0], TOI_CARD.split(" · ")[1], TOI_SUB)   # the same plain dated card as 1A
# ---------------------------------------------------------------- 4E: the fall, honestly (RBI monthly averages, Apr 1992 -> Jul 1993)
S4_FALL_S = "≈ " + FALL_AVG_S                                     # "≈ −47%"
S4_FALL_SUB = ("SENSEX MONTHLY AVERAGE", "APR 1992 TO JUL 1993 · RBI")
S4_AVG_JUL93_S = grp(mavg["Jul 1993"])                            # "2,190"
assert S4_FALL_S == "≈ −47%" and S4_AVG_JUL93_S == "2,190" and low_month == "Jul 1993"
S4_AVG_TAGS = ((TUBE_PEAK_I, mavg["Apr 1992"], AVG_APR92_S, "APR 1992 · MONTHLY AVG"),
               (TUBE_END_I, mavg["Jul 1993"], S4_AVG_JUL93_S, "JUL 1993 · MONTHLY AVG"))
assert all((i, v) in TUBE_PTS for (i, v, _s, _d) in S4_AVG_TAGS)
# ---------------------------------------------------------------- 4F: the honest scale (≈ 1%), IIMA's view attributed, line 71
S4_EXPO_B = buckets(exposure)                                     # 35.43 buckets, beside ≈ 3,234 (one scale)
S4_EXPO_B_S = f"≈ {round(S4_EXPO_B)} BUCKETS"                    # "≈ 35 BUCKETS"
S4_EXPO_GT_S = "> " + inr(3_500) + " CRORE"                       # "> ₹3,500 CRORE" (the voice: "over ₹3,500 crore")
assert S4_EXPO_B_S == "≈ 35 BUCKETS" and exposure > 3_500 and S4_EXPO_GT_S == "> ₹3,500 CRORE"
S4_PCT_NOTE = f"{_f2(exposure)} ÷ {inr(mcap[1992])} CRORE · {COMPUTED}"   # "₹3,542.79 ÷ ₹3,23,363 CRORE · COMPUTED"
assert EXPO_PCT_S == "≈ 1%" and 0.5 <= exposure_share_mcap * 100 < 1.5
S4_EXPO_LAB = ("PROBLEM EXPOSURE", "RBI COMMITTEE · JUL 1992")
S4_MCAP_LAB = ("BSE MARKET VALUE", "END-MAR 1992 · " + S3_MCAP92_B_S)
S4_PCT_LAB = "OF BSE MARKET VALUE, END-MAR 1992"
S4_IIMA_TAG = ("THEIR VIEW", "IIM AHMEDABAD WORKING PAPER", "1 SEP 1992")
S4_TAINTED_S = "“TAINTED” SHARES"                                 # IIMA's word, in quotes
assert '"tainted"' in _DOC1 and any(d == date(1992, 6, 6) for (d, _e, _s) in TIMELINE)
S4_TAINTED_SUB = ("PANIC, IN THEIR VIEW", "ORDINANCE OF 6 JUN 1992")   # the Special Court ordinance (the Act's deemed date)
S4_KIND_S = "ORDINARY INVESTORS: NOT AT FAULT"                    # line 71, plainly (rule 5: not "investors who lost")
NEXT_V = "NEXT: V · " + CHAPTERS[5][1]                            # "NEXT: V · WHAT WAS FOUND"
# ---------------------------------------------------------------- 5A: the first report's sentence (31 May 1992)
S5_DIV_QUOTE = "“" + DIVERSION + " ...”"                          # DIVERSION verbatim; an excerpt on a RECREATION page
S5_DIV_FOOT = "RECREATION · EXCERPT · FIRST REPORT · 31 MAY 1992"
S5_DIV_LABS = ("BANK MONEY", "BROKERS' ACCOUNTS")
# ---------------------------------------------------------------- 5B: problem exposure, Jul 1992 (JC-2): its three parts; what it is not
S5_PARTS = ((_f2(JC2_PARTS[0]), "NO SECURITIES, SGL FORMS OR BRs HELD"),
            (_f2(JC2_PARTS[1]), "AGAINST PAPER OF TWO SMALL BANKS"),
            (_f2(JC2_PARTS[2]), "A SHORTFALL AT ONE BANK SUBSIDIARY"))
assert [p[0] for p in S5_PARTS] == ["₹1,967.84", "₹1,470.12", "₹104.83"] and abs(sum(JC2_PARTS) - exposure) < 0.005
S5_EXPO_LAB = ("PROBLEM EXPOSURE · JUL 1992", "RBI COMMITTEE · SECOND REPORT")
S5_GROSS_NOTE = "GROSS, FINAL REPORT · 29 APR 1993: " + GROSS_S  # "... ₹4,024.45 CRORE" (screen only)
S5_EXPO_B = S4_EXPO_B                                             # the same 35.43 buckets as 4F
S5_BAY = "THE BANKS"
S5_OUT_S, S5_BACK_S = "PAID OUT", "IN RETURN: EMPTY"
S5_NOT_HEAD = "IT IS NOT"
S5_NOT = ("A PROFIT", "THE FALL IN PRICES")                       # rule 5: line 76 says "anyone's profit", "the drop in share prices"
assert "NOT the profit of anyone, NOT the fall in share prices" in AMOUNT_MEANS
S5_USD_S = EXPO_USD_S                                             # "≈ $1.2 BILLION"
S5_USD_SUB = ("AT ₹28.56 PER $ · JUL 1992 AVERAGE", "FRED · COMPUTED · DUAL-RATE YEAR")
assert f"{INR_PER_USD['Jul 1992']:.2f}" == "28.56" and SRC_FRED92.startswith(S5_USD_SUB[0].split(" · ")[0])
# ---------------------------------------------------------------- 5C: the Special Court Act (18 Aug 1992) and 32 CBI cases
S5_ACT_HEAD = "SPECIAL COURT ACT, 1992 (ACT 27)"
S5_ACT_D = "DATED 18 AUG 1992"
S5_ACT_FORCE = "IN FORCE FROM 6 JUN 1992"
S5_WINDOW = "OFFENCES COVERED: 1 APR 1991 – 6 JUN 1992"
assert any(d == date(1992, 8, 18) and "Act 27" in e for (d, e, _s) in TIMELINE)
assert "after the 1st day of April, 1991 and on and before the 6th June, 1992" in _DOC1
S5_WIN_M = (month_index("Apr 1991"), month_index("Jun 1992") + 5 / 30, month_index("Aug 1992") + 17 / 31)   # 3, 17.17, 19.55
S5_CASES = CBI_SPECIAL_COURT_CASES                                # 32
S5_CASES_LAB = "CBI CASES UNDER THE ACT"
S5_CASES_SRC = "SOURCE: " + SRC_SC03                              # "one of the 32 cases filed by the CBI"
assert S5_CASES == 32 and "one of the 32 cases filed by the Central Bureau of Investigation" in _DOC1
# ---------------------------------------------------------------- 5D: why nobody caught it (JC-6, 29 Apr 1993), the committee's words
S5_HEAD_D = "THE FINAL REPORT · 29 APR 1993"
S5_LEDGER_HEAD = "THE LEDGER · RBI PUBLIC DEBT OFFICE"         # rule 5: not "the RBI's ledger"
S5_MANUAL = "“MANUALLY MAINTAINED” · THE COMMITTEE'S WORDS"
assert 'PDO records "manually maintained"' in _DOC1
S5_PARKING_WORDS = ("a motorist's compliance with parking regulations. It was easier to park in a 'no parking' zone and "
                    "pay the fine than to have the inconvenience of searching for a parking space.")
assert S5_PARKING_WORDS in _DOC1
S5_NOPARK = "NO PARKING"
S5_IMAGE_LAB = "THE COMMITTEE'S IMAGE · 29 APR 1993"
S5_FINE = "FINE"
S5_INKLING = "“NO INKLING”"                                       # the committee's words (RBI "had no inkling ...")
assert "had no inkling that banks' funds were being diverted" in _DOC1
S5_INKLING_SUB = ("THE RBI, IN THE COMMITTEE'S WORDS", "FINAL REPORT · 29 APR 1993")
# ---------------------------------------------------------------- 5E: COURT OUTCOMES ONLY (SC-POPLI-2003; F.COURT_ROWS re-laid on cards)
S5_COURT_HEAD = "THE COURTS · HARSHAD MEHTA"                      # his name: on screen ONCE, plain type
S5_COURT_CARDS = (("SEP 1999", "SPECIAL COURT, BOMBAY: CONVICTED", MARUTI_S + " · MARUTI UDYOG FUNDS"),
                  ("31 DEC 2001", "DIED, APPEAL PENDING", ""),
                  ("14 JAN 2003", "SUPREME COURT, " + SC_SPLIT_S + ":", "CONVICTION CONFIRMED"))
assert S5_COURT_CARDS[0][0] in COURT_ROWS[0] and "CONVICTED" in COURT_ROWS[0] and "MARUTI UDYOG" in COURT_ROWS[0]
assert S5_COURT_CARDS[1][0] + " · " + S5_COURT_CARDS[1][1] == COURT_ROWS[1]
assert S5_COURT_CARDS[2][0] + " · " + S5_COURT_CARDS[2][1] + " " + S5_COURT_CARDS[2][2] == COURT_ROWS[2]
assert "Special Court, Bombay" in _DOC1 and MARUTI_S == "≈ ₹39 CRORE"
S5_COURT_DATES = (date(1999, 9, 28), date(2001, 12, 31), date(2003, 1, 14))   # the timeline strip (to scale)
assert all(any(d == dd for (dd, _e, _s) in TIMELINE) for d in S5_COURT_DATES)
S5_COURT_YEARS = (1999, 2000, 2001, 2002, 2003)
S5_COURT_SRC = "AS RECORDED IN THE SUPREME COURT'S JUDGMENT · 14 JAN 2003"
# ---------------------------------------------------------------- 5F: slow and fast (line 87, worded so it does not type the line)
S5_SLOW, S5_FAST = "SLOW", "FAST"
S5_CAL_YEARS = (1992, 2003)                                       # the courts: the scam's year to the Supreme Court's ruling
S5_SLOW_NOTE = f"THE COURTS · {S5_CAL_YEARS[0]} TO {S5_CAL_YEARS[1]}"
S5_FAST_NOTE = "THE PLUMBING · FROM JUN 1992"
assert any(d == date(1992, 6, 22) for (d, _e, _s) in TIMELINE) and S5_CAL_YEARS[1] == S5_COURT_DATES[2].year
NEXT_VI = "NEXT: VI · " + CHAPTERS[6][1]                          # "NEXT: VI · WHAT CHANGED"
# ---------------------------------------------------------------- the payoffs of IV and V (stage 3 re-words stage 1's drafts)
PAYOFF_OVERRIDE = {
    4: ("STOP IV · THE BREAK", "₹649 CRORE SHORT AT SBI · APR 1992", "SENSEX MONTHLY AVG ≈ −47%"),
    5: ("STOP V · WHAT WAS FOUND", "PROBLEM EXPOSURE ₹3,542.79 CRORE · JUL 1992", "THE PLUMBING CHANGED FASTER"),
}   # stage 4: ADD key 6 to this dict (PAYOFF_OVERRIDE[6] = ...) rather than rebinding it
assert PAYOFF_OVERRIDE[5][1].endswith(EXPO_S + " · JUL 1992") and SHORT_S in PAYOFF_OVERRIDE[4][1]
