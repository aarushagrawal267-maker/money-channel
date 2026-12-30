# =====================================================================================================================
# ============ THE STAGE-4 BLOCK (30 Dec 2026): chapter VI (lines 88-107) and the finale (108-109), asserted ============
# ============ (the MODEL BLOCK, stage 1's FILM BLOCK and the STAGE-2 / STAGE-3 BLOCKS above are untouched) ==========
# =====================================================================================================================
# Rule 5 (show a phrase one way): every string below was checked against its own line's spoken words (no 3 in a row):
# e.g. NOT "in dated securities" / "following the committee's" (91), "after the transfer form" (93), "a central
# depository" (95), "delivery versus payment" / "securities and money" (97), "what stands behind it" (102), "your name.
# Your" (104), "past results do not predict future returns" (107).
# ---------------------------------------------------------------- 6A: OPEN QUESTION C answered (SEBI-ACT-1992, SEBI-ABOUT)
S6_HEAD_A = "OPEN QUESTION C · SEBI'S POWERS"
S6_C_TAG = ("C · ANSWERED", "IN FORCE BEFORE THE NEWS")
S6_ACT_S = "SEBI ACT, 1992 (NO. 15)"
S6_ACT_D = "DATED 4 APR 1992"
S6_ACT_FORCE = LOOP_C[1]                                          # "IN FORCE FROM 30 JAN 1992" (1B's tag, now answered)
assert S6_ACT_FORCE == "IN FORCE FROM 30 JAN 1992"
assert "[4th April, 1992.]" in _DOC1 and "deemed to have come into force on the 30th day of January, 1992" in _DOC1
assert any(d == date(1992, 4, 4) and "SEBI Act" in e for (d, e, _s) in TIMELINE)
assert any(d == date(1992, 1, 30) and "SEBI" in e for (d, e, _s) in TIMELINE)
S6_DAYS = sebi_act_before_report_days                             # 19 (4 Apr -> 23 Apr 1992)
S6_DAYS_S = f"{S6_DAYS} DAYS BEFORE THE 23 APR REPORT"            # rule 5: line 89 says "days before that newspaper report"
S6_DAYS_SUB = "4 APR TO 23 APR 1992 · " + COMPUTED
assert S6_DAYS == 19 and (date(1992, 4, 23) - date(1992, 4, 4)).days == S6_DAYS
S6_STRIP_M = ("JAN", "FEB", "MAR", "APR")                         # 6A's painted strip: 1 Jan - 30 Apr 1992
S6_MARK_FORCE = "30 JAN · IN FORCE"
S6_MARK_ACT = "4 APR · DATED"
S6_MARK_TOI = "23 APR · THE REPORT"                              # 1A's dated card (A TIMES OF INDIA REPORT · 23 APR 1992)
S6_SRC_A = SRC_SEBI                                               # "SEBI ACT, 1992 (NO. 15) · SEBI.GOV.IN"
# ---------------------------------------------------------------- 6B: the banks' side, from June 1992 (RBI-REPO-1999, JC-3, JC-6)
S6_HEAD_B = "NEW VALVES · FROM JUN 1992"
S6_RF_PIPE = "READY FORWARD · BANK TO BANK"
S6_RF_TAG = ("NO BANK-TO-BANK READY FORWARDS", "IN DATED GOVT SECURITIES", "FROM 22 JUN 1992 · RBI",
             "PER THE COMMITTEE'S ADVICE")                         # "following the initial recommendations of the ..."
assert "following the initial recommendations of the Janakiraman Committee" in _DOC1
assert "Banks were prohibited with effect from 22nd June 1992" in _DOC1
assert any(d == date(1992, 6, 22) and "ready forwards" in e for (d, e, _s) in TIMELINE) and days_report_to_rf_ban == 60
S6_SHUT = "SHUT"
S6_SGL = ("EVERY G-SEC DEAL VIA SGL", "SUBSIDIARY GENERAL LEDGER · RBI")
assert "should be put through SGL Accounts only" in _DOC1 and SGL_PLAIN.startswith("SGL = Subsidiary General Ledger")
S6_FORM = "SGL FORM"                                              # a generic transfer form (ILLUSTRATION)
S6_PAY = "PAYMENT ONLY ON RECEIPT OF THE SGL FORM"               # rule 5: not "only after the transfer form"
assert "should issue the cheques only after receipt of the SGL transfer forms from the selling banks" in _DOC1
S6_BROKER = "BROKER'S ROLE: BRINGING THE PARTIES TOGETHER"        # RBI: "restricted to that of bringing the two parties ..."
assert "restricted to that of bringing the two parties to the deal together" in _DOC1
S6_BROKER_BOX = "BROKER"
S6_COMP = ("SGL PROCESSING COMPUTERISED", "RBI COMMITTEE · THIRD REPORT · AUG 1992")
assert "has introduced a computerised system for the processing of SGL transactions in the PDO" in _DOC1
assert any(w_ == "1992 (Aug report)" and "computerises SGL" in e for (w_, e, _s) in CHANGES)
S6_DEPO = ("CENTRAL DEPOSITORY", "RECOMMENDED · RBI COMMITTEE · 29 APR 1993")
assert "There must be a central depository for all securities in which a bank normally deals" in _DOC1
S6_SRC_B = SRC_REPO99                                             # "RBI SUMMARY OF REPO INSTRUCTIONS · 6 AUG 1999"
# ---------------------------------------------------------------- 6C: IN THE YEARS AFTER (never "because of"): ISMR-2000, RBI-DVP-2000, NSDL, SEBI-2001
S6_HEAD_C = "IN THE YEARS AFTER"                                  # the CARE label; painted after line 96 says it (rule 5)
S6_NOT_TIED = "THE SOURCES DO NOT TIE THESE TO THE SCAM"
S6_NSE = ("NSE · SCREEN TRADING", "NOV 1994")
assert "November 1994 CM segment goes live through VSAT" in _DOC1
S6_DVP = ("DvP", "RBI, MUMBAI · JUL 1995", "SECURITIES FOR MONEY, AT ONCE")   # rule 5: not "delivery versus payment"
assert "The Delivery versus Payment (DVP) system established by RBI at Mumbai since July 1995" in _DOC1
S6_CLEAR = ("CLEARING CORPORATION", "NSCCL · APR 1996")
assert "April 1996 Commencement of clearing and settlement by NSCCL" in _DOC1
S6_DEMAT = ("DEPOSITORIES · DEMAT", "NSDL · NOV 1996", "DEMAT TRADING · DEC 1996")
assert "NSDL commenced its operations in November 1996" in _DOC1
assert "December 1996 Commencement of trading/settlement in dematerialised securities" in _DOC1
S6_CF = ("NO NEW CARRY-FORWARD POSITIONS", "SEBI · FROM 2 JUL 2001")
assert "No new deferred positions shall be permitted from July 2, 2001 onwards." in _DOC1
S6_FILM = ("SEE ALSO", "WHAT HAPPENS WHEN YOU BUY A SHARE IN INDIA?")  # the channel's film L034 (its title)
assert all(any(k in w_ for (w_, _e, _s) in CHANGES) for k in ("Nov 1994", "Jul 1995", "Apr 1996", "2 Jul 2001"))
# ---------------------------------------------------------------- 6D: three lessons (the research's STORY, re-worded for rule 5)
S6_HEAD_D = "THREE LESSONS"
S6_LESSONS = (("1", "TRACE THE MONEY", "A BORROWED BOOM CAN REVERSE"),
              ("2", "CHECK THE BACKING", "RECORDS > TIPS"),
              ("3", "CHECK YOUR CAS", "IT LISTS WHAT YOU HOLD"))
_STORY1 = " ".join(STORY.split())
assert "ask where the money is coming from" in _STORY1 and "only as good as what stands behind it" in _STORY1
assert "depository's statement (CAS" in _STORY1
S6_SRC_Q = ("BORROWED?", "DIVERTED?")                             # lesson 1: the source tanks, as questions
S6_BACKED = ("BACKED", "NOTHING BEHIND")                          # lesson 2: two receipts lifted
S6_CAS_FORM = ("STATEMENT (CAS)", ("NAME:", "HOLDINGS:", "AS OF:"), ILLUSTRATION)
assert "CAS" in _DOC1
# ---------------------------------------------------------------- 6E-6F: the limits (LIMITS re-worded), no advice
S6_HEAD_E = "THE LIMITS"
S6_HIND = ("HINDSIGHT", "SEEN IN APR 1992: TO HERE", "THE REST: KNOWN ONLY LATER")
S6_RISK = ("RISK REDUCED,", "NOT REMOVED")
S6_PAST = "PAST RESULTS ≠ FUTURE RETURNS"                         # F.PAST_RESULTS, re-worded (rule 5: line 107 says it)
assert PAST_RESULTS.startswith("PAST RESULTS") and PAST_RESULTS.endswith("FUTURE RETURNS")
S6_SOFAR = ("SO FAR", "AHEAD: NOT KNOWN")
S6_NOT_ADVICE = NOT_ADVICE                                        # on screen while line 107 plays
# ---------------------------------------------------------------- the payoff of VI (U6) and the finale
PAYOFF_OVERRIDE[6] = ("STOP VI · WHAT CHANGED", "BANK-TO-BANK READY FORWARDS BARRED · JUN 1992", "RISK REDUCED, NOT REMOVED")
END_FIGS = (CLOSE_A_S, CLOSE_B_S)                                 # line 108: "956", "4,467" (the committee's closes)
END_FIG_SUB = "SENSEX CLOSES · 25 JAN 1991 · 22 APR 1992"
END_ROWS = (NOT_ADVICE, NOMINAL_ALL)                              # the closing rows under the world (not words of line 109)
END_NUMERALS = tuple(CHAPTERS[n][0] for n in range(1, 7))         # I .. VI beside the six roofs in the far view
assert END_FIGS == ("956", "4,467") and END_NUMERALS == ("I", "II", "III", "IV", "V", "VI")
