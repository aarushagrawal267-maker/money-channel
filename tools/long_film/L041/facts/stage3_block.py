# ======================================================================================================================
# ================================ THE STAGE-3 BLOCK (1 Jan 2027 UTC): chapters IV and V, lines 52-75 ===================
# Built ONLY from the MODEL BLOCK, the FILM BLOCK and the STAGE-2 BLOCK above (no new research). Every on-screen string of
# IV-V that carries a figure is computed here and asserted. IV's loan is the 2022-23 ILLUSTRATION (SHOCK_*: 6.75% for 12
# EMIs, then +2.5 points, EMI kept; ASSUME_SHOCK on screen); V's figures are the example (₹50 LAKH · 20 YEARS · 8.5%) with
# the ₹5 lakh part-prepayment after EMI 60 (PP_*). Rule dates from RESET_RULE / PREPAY_RULE; quotes only through _q().
# The voice of V says no year: its dates are on screen only. Strings are worded so none repeats 3+ consecutive words of a
# line spoken while it is on screen (rule441), except the quotes on RECREATION cards.
# ======================================================================================================================

# ---------------------------------------------------------------- IV: the 2022-23 ILLUSTRATION, shared
assert SHOCK_BAL_12 == SHOCK_BASE[RISE_AFTER - 1][3]                           # the rise comes after 12 EMIs (as RISE_AFTER)
SHOCK_PCT_A = f"{SHOCK_START * 100:.2f}%"                                       # 6.75%
SHOCK_PCT_B = f"{SHOCK_RATE_AFTER * 100:.2f}%"                                  # 9.25%
S4_RISE = f"+{SHOCK_RISE * 100:g} POINTS"                                       # +2.5 POINTS
SHOCK_SHARES = ([r_[1] / E_SHOCK for r_ in SHOCK_BASE[:RISE_AFTER]]              # each of the 599 EMIs' interest share
                + [r_[1] / E_SHOCK for r_ in schedule(SHOCK_BAL_12, SHOCK_RATE_AFTER, E_SHOCK, start_month=RISE_AFTER + 1)])
assert (SHOCK_PCT_A, SHOCK_PCT_B, S4_RISE) == ("6.75%", "9.25%", "+2.5 POINTS")
assert SHOCK_RISE * 100 == REPO_RISE_2022_23 == SBI_EBLR_RISE_2022_23           # the same +2.5 as chapter III's 2022-23
assert len(SHOCK_SHARES) == SHOCK_TOTAL_MONTHS == 599 and abs(SHOCK_SHARES[RISE_AFTER] - SHOCK_INTEREST_MONTH13 / E_SHOCK) < 1e-12
assert SHOCK_SHARES[RISE_AFTER] > 0.98 and max(SHOCK_SHARES[:RISE_AFTER]) < 0.75

# ---------------------------------------------------------------- 4A (52-54): the rate steps up; EMI 13 is almost all interest
S4A_HEAD = "THE 2022–23 RISE, ON ONE LOAN"                                      # no figure (ghost until "illustration")
S4A_TERMS = f"{lakh(P, 0)} · {YEARS} YEARS"                                     # lands on "years" (line 52)
S4A_AXIS = "RATE · % A YEAR · FROM 0"
S4A_YTICKS = [(v_, f"{v_}%") for v_ in range(0, 11, 5)]                         # 0% 5% 10% (from 0)
S4A_XTICKS = ("YEAR 1", "YEAR 2")                                              # axis labels (EMIs 1-12, 13-24)
S4A_FROM = f"FROM EMI {RISE_AFTER + 1}"                                         # FROM EMI 13
S4A_BACK = ("THE SAME RISE AS THE REPO AND", "SBI'S EBLR, 2022–23 (CHAPTER III)")
S4A_EMI = rs(E_SHOCK)                                                          # ₹38,018 (lands on "thirty-eight")
S4A_EMI_LBL = "THE EMI"
S4A_T1 = f"EMI 1 · {SHOCK_PCT_A}"                                               # EMI 1 · 6.75%
S4A_T13 = f"EMI {RISE_AFTER + 1} · {SHOCK_PCT_B}"                               # EMI 13 · 9.25%
S4A_T1_INT, S4A_T1_PRIN = rs(SHOCK_BASE[0][1]), rs(SHOCK_BASE[0][2])            # ₹28,125 + ₹9,893
S4A_INT13 = rs(SHOCK_INTEREST_MONTH13)                                          # ₹37,598 (lands on "thirty-seven")
S4A_PRIN13 = f"{rs(round(E_SHOCK) - round(SHOCK_INTEREST_MONTH13))} OFF THE LOAN"   # ₹420 OFF THE LOAN (= ₹38,018 − ₹37,598)
S4A_SHARE13 = f"{SHOCK_INTEREST_MONTH13 / E_SHOCK:.1%} INTEREST · {COMPUTED}"   # 98.9% INTEREST · COMPUTED
S4A_UNIT = f"{UNIT_SHORT} · {TO_SCALE}"
assert (S4A_EMI, S4A_INT13, S4A_T1_INT, S4A_T1_PRIN) == ("₹38,018", "₹37,598", "₹28,125", "₹9,893")
assert S4A_PRIN13 == "₹420 OFF THE LOAN" and abs(E_SHOCK - SHOCK_INTEREST_MONTH13 - 420) < 1
assert S4A_SHARE13.startswith("98.9%") and (S4A_T1, S4A_T13, S4A_FROM) == ("EMI 1 · 6.75%", "EMI 13 · 9.25%", "FROM EMI 13")
assert abs(SHOCK_BASE[0][1] + SHOCK_BASE[0][2] - E_SHOCK) < 1e-6 and S4A_TERMS == "₹50 LAKH · 20 YEARS"

# ---------------------------------------------------------------- 4B (55-58): the stair keeps going; the interest; never ends
S4B_HEAD = "SAME EMI · THE STAIR KEEPS GOING"
S4B_PER_ROW = 10                                                                # 10 flights (years) a row, 5 rows = 50 years
S4B_NROWS = -(-SHOCK_TOTAL_MONTHS // (FLIGHT * S4B_PER_ROW))                    # 5 rows
S4B_ROWS = [f"Y{k_ * S4B_PER_ROW + 1}–{(k_ + 1) * S4B_PER_ROW}" for k_ in range(S4B_NROWS)]   # Y1–10 ... Y41–50 (row labels)
S4B_PLAN = f"YEAR {YEARS} · THE PLANNED END"
S4B_EMIS = f"{SHOCK_TOTAL_MONTHS} EMIs"                                         # 599 EMIs (lands on "ninety-nine")
S4B_YM = "{} YEARS {} MONTHS".format(*divmod(SHOCK_TOTAL_MONTHS, FLIGHT))      # 49 YEARS 11 MONTHS (said "about fifty years")
S4B_KEEP_END = (f"TO KEEP THE {YEARS}-YEAR END DATE:", f"EMI {rs(SHOCK_NEW_EMI)} ({SHOCK_EMI_UP_PCT:+.0%}) · {COMPUTED}")
S4B_INT_HEAD = "INTEREST · " + SCALE_NOTE
S4B_INT = (lakh(SHOCK_BASE_INTEREST), crore(SHOCK_INTEREST_KEEP_EMI))          # ₹41.2 LAKH vs ₹1.78 CRORE
S4B_INT_LBL = (f"IF {SHOCK_PCT_A} STAYED", f"{SHOCK_PCT_B} · EMI KEPT")
S4B_BRK = f"ABOVE {SHOCK_BREAKEVEN_RATE * 100:.2f}%"                            # ABOVE 9.35% (lands on "nine", line 57)
S4B_RED = "INTEREST > EMI · IT NEVER ENDS"
S4B_NEGAM = ("NEGATIVE AMORTISATION:", "THE RBI'S 2023 RULES FORBID IT")
S4B_SHOCK = (" · ".join(ASSUME_SHOCK.split(" · ")[:2]), ASSUME_SHOCK.split(" · ")[2])   # F.ASSUME_SHOCK on two lines
assert S4B_NROWS == 5 and S4B_ROWS[0] == "Y1–10" and S4B_ROWS[-1] == "Y41–50" and SHOCK_TOTAL_MONTHS > (S4B_NROWS - 1) * 120
assert (S4B_EMIS, S4B_YM) == ("599 EMIs", "49 YEARS 11 MONTHS") and S4B_INT == ("₹41.2 LAKH", "₹1.78 CRORE")
assert S4B_KEEP_END[1] == "EMI ₹45,498 (+20%) · COMPUTED" and S4B_BRK == "ABOVE 9.35%"
assert months_to_repay(SHOCK_BAL_12, SHOCK_BREAKEVEN_RATE + 1e-6, E_SHOCK) == math.inf and RESET_RULE["no_negative_amortisation"]
assert " · ".join(S4B_SHOCK) == ASSUME_SHOCK and S4B_SHOCK == ("ILLUSTRATION · ARITHMETIC ONLY", "LENDERS CAP TENURE BY POLICY")
assert S4B_INT_LBL == ("IF 6.75% STAYED", "9.25% · EMI KEPT")

# ---------------------------------------------------------------- 4C (59-60): the RBI's words (RECREATION); answer B
S4C_HEAD = "THE RBI · " + dmy(RESET_RULE["announced"])                          # THE RBI · 10 AUG 2023
S4C_CARD = [_q(s_) for s_ in ("The supervisory reviews undertaken by the Reserve", "Bank and the feedback and references from",
                              "members of public have revealed", "several instances of unreasonable",
                              "elongation of tenor of floating rate loans", "by lenders without proper consent and",
                              "communication to the borrowers.")]
S4C_SRC = "STATEMENT ON DEVELOPMENTAL AND REGULATORY POLICIES · ITEM 3"
S4C_TITLE = "WHAT THE RBI FOUND"
ANSWER_B = ("B · ANSWERED", "THE EMI WAS KEPT,", "SO THE TENURE STRETCHED")
assert " ".join(S4C_CARD) == RBI_QUOTES["2023 statement"] and S4C_HEAD == "THE RBI · 10 AUG 2023"
assert "Statement on Developmental and Regulatory Policies" in _DOC and 'item 3 "Responsible Conduct in Lending' in _DOC

# ---------------------------------------------------------------- 4D (61-62): the 2023 rules, lit one by one (re-worded)
S4D_HEAD = "THE RBI'S 2023 RESET RULES"
S4D_DATE = f"CIRCULAR {dmy(RESET_RULE['circular'])} · EXISTING AND NEW LOANS BY {dmy(RESET_RULE['deadline'])}"
S4D_SCOPE = "EMI-BASED FLOATING-RATE LOANS · BANKS, CO-OP BANKS, NBFCs, HFCs"
S4D_R1 = ("AT SANCTION", "HOW A RATE CHANGE CAN MOVE", "THE EMI, THE TENURE, OR BOTH")
S4D_R2 = ("ANY INCREASE", "TOLD TO THE BORROWER", "IMMEDIATELY")
S4D_R3 = "AT A RESET, THE BORROWER CHOOSES"
S4D_OPTS = ("A BIGGER EMI", "MORE EMIs", "SOME OF EACH", "PREPAY, PART OR FULL, ANY TIME")
assert S4D_DATE == "CIRCULAR 18 AUG 2023 · EXISTING AND NEW LOANS BY 31 DEC 2023"
assert "extended to the existing as well as new loans suitably by December 31, 2023" in _DOC
assert "EMI and/or tenor or both" in _DOC and "shall be communicated to the borrower immediately" in _DOC
assert len(S4D_OPTS) == len(RESET_RULE["borrower_choices"]) == 4 and "co-op banks, NBFCs and HFCs" in RESET_RULE["covers"]

# ---------------------------------------------------------------- 4E (63-64): no growing balance; the quarterly statement; the switch
S4E_NEGAM = ("NEVER A GROWING BALANCE", "A LONGER LOAN MAY NOT LEAVE", "THE EMI BELOW THE INTEREST")
S4E_STMT_HEAD = "EVERY QUARTER, IN WRITING"
S4E_STMT = ("PRINCIPAL AND INTEREST RECOVERED TILL DATE", "EMI AMOUNT", "NUMBER OF EMIs LEFT",
            "ANNUALIZED RATE OF INTEREST / ANNUAL PERCENTAGE RATE (APR)")                  # the RBI's list (18 Aug 2023)
S4E_STMT_ROWS = [("PRINCIPAL AND INTEREST", "RECOVERED TILL DATE"), ("EMI AMOUNT",), ("NUMBER OF EMIs LEFT",),
                 ("ANNUALIZED RATE OF INTEREST /", "ANNUAL PERCENTAGE RATE (APR)")]      # as the form lays them out
S4E_STMT_NOTE = f"WHAT IT MUST SHOW · RBI · {dmy(RESET_RULE['circular'])}"
S4E_SW_HEAD = "FIXED-RATE SWITCH?"
S4E_SW_CARD_HEAD = f"RBI · FROM {dmy(RESET_RULE['fixed_switch_changed'])}"
S4E_SW_OLD = _q("“shall provide the option”")
S4E_SW_NEW = _q("“may, at its option, provide a choice”")
S4E_SW_NEW2 = [_q("“may, at its option,"), _q("provide a choice”")]                 # the new wording on two lines
S4E_FORM_NOTE = "A GENERIC FORM, NO REAL LOAN"
S4E_SW_NOTE = f"SINCE {dmy(RESET_RULE['fixed_switch_changed'])}: AT THE LENDER'S OPTION"
S4E_SW_NOTE2 = tuple(s_ + ":" if k_ == 0 else s_ for k_, s_ in enumerate(S4E_SW_NOTE.split(": ")))
assert " ".join(S4E_SW_NEW2) == S4E_SW_NEW and S4E_SW_NOTE2 == ("SINCE 1 OCT 2025:", "AT THE LENDER'S OPTION")
assert "the principal and interest recovered till date, EMI amount, number of EMIs left and annualized rate of interest" in _DOC
assert [" ".join(r_) for r_ in S4E_STMT_ROWS] == list(S4E_STMT)
assert "annualized rate of interest / Annual Percentage Rate (APR)" in _DOC
assert "does not result in negative amortisation" in _DOC and S4E_SW_NOTE == "SINCE 1 OCT 2025: AT THE LENDER'S OPTION"
assert S4E_SW_CARD_HEAD == "RBI · FROM 1 OCT 2025" and "in force 1 Oct 2025" in _DOC

# ---------------------------------------------------------------- 4F (65): fewer treads? the hand-off
S4F_Q = "FEWER TREADS?"
S4F_NOTE = f"THE EXAMPLE · {TREADS} TREADS · {PCT}"
S4F_NEXT = "NEXT: V · " + CHAPTERS[5][1]                                        # NEXT: V · PAYING EARLY
assert S4F_NEXT == "NEXT: V · PAYING EARLY" and S4F_NOTE == "THE EXAMPLE · 240 TREADS · 8.5%"

# ---------------------------------------------------------------- 5A (66-67): the pre-payment rules as a dated run of slips
S5A_HEAD = "PRE-PAYMENT CHARGES · THE RULES, DATED"
S5A_SLIPS = [(f"{dmy(PREPAY_RULE[0][0])} · BANKS", "NO PRE-PAYMENT PENALTY", "ON HOME LOANS AT A", "FLOATING INTEREST RATE"),
             (f"{dmy(PREPAY_RULE[1][0])} · BANKS", "ALL FLOATING-RATE", "TERM LOANS TO", "INDIVIDUAL BORROWERS"),
             (f"{dmy(PREPAY_RULE[2][0])} · CLARIFIED", "PURPOSES OTHER", "THAN BUSINESS, WITH OR", "WITHOUT CO-OBLIGANTS")]
S5A_CARD_HEAD = "RBI · CIRCULAR · " + dmy(PREPAY_RULE[1][0])
S5A_ICON = ("FLOATING RATE,", "PAID EARLY:", "NO PENALTY")                           # the small stair whose treads lift out
S5A_CARD = [_q(s_) for s_ in ("banks will not be permitted to charge foreclosure", "charges/ pre-payment penalties on all floating",
                              "rate term loans sanctioned to individual", "borrowers, with immediate effect.")]
assert [s_[0] for s_ in S5A_SLIPS] == ["5 JUN 2012 · BANKS", "7 MAY 2014 · BANKS", "2 AUG 2019 · CLARIFIED"]
assert " ".join(S5A_CARD) == RBI_QUOTES["prepay 2014"] and S5A_CARD_HEAD == "RBI · CIRCULAR · 7 MAY 2014"
assert "home loans on floating interest rate basis" in _DOC and "with or without co-obligant(s)" in _DOC
assert "for purposes other than business" in _DOC

# ---------------------------------------------------------------- 5B (68-69): the 2 Jul 2025 Directions and their scope
S5B_HEAD = f"{dmy(PREPAY_RULE[3][0])} · THE RBI'S PRE-PAYMENT DIRECTIONS"      # 2 JUL 2025
S5B_FROM = f"LOANS SANCTIONED OR RENEWED FROM {dmy(PREPAY_NEW_RULE_FROM)}"      # FROM 1 JAN 2026
S5B_DOORS = ("COMMERCIAL BANKS", "CO-OP BANKS", "NBFCs", "HFCs")
S5B_DOORS_NOTE = "NOT PAYMENTS BANKS · NBFCs INCL. HFCs"
S5B_SAME = "THE SAME RULE · ALL FOUR"
S5B_RULE = ("FLOATING RATE · INDIVIDUALS · NON-BUSINESS", "NO PRE-PAYMENT CHARGE")
S5B_SRC = ("WHATEVER THE SOURCE OF FUNDS", "NO MINIMUM LOCK-IN")
S5B_FIXED = "FIXED RATE: AS PER THE LENDER'S APPROVED POLICY"
S5B_FIXED2 = (S5B_FIXED.split(": ")[0] + ":", S5B_FIXED.split(": ")[1])
assert S5B_HEAD == "2 JUL 2025 · THE RBI'S PRE-PAYMENT DIRECTIONS" and S5B_FROM.endswith("FROM 1 JAN 2026")
assert "commercial banks (excluding payments banks), co-operative banks, NBFCs" in _DOC and "NBFCs (incl. HFCs)" in PREPAY_RULE[3][1]
assert "irrespective of the source of funds" in _DOC and "without any minimum lock-in period" in _DOC
assert "as per the approved policy of the bank" in _DOC and "floating-rate loans to individuals (non-business)" in PREPAY_RULE[3][2]

# ---------------------------------------------------------------- 5C (70-72): the race in reverse: ₹5 lakh after EMI 60, keep the EMI
PP_SHARES_KEEP_EMI = SHARES[:PREPAY_AFTER] + [r_[1] / E for r_ in schedule(BAL_60_AFTER, RATE, E, start_month=PREPAY_AFTER + 1)]
S5C_HEAD = CHAPTERS[5][2]                                                      # THE RACE IN REVERSE
S5C_NOTE = f"{ILLUSTRATION} · {ASSUME_A} · {COMPUTED}"
S5C_AT = f"AFTER EMI {PREPAY_AFTER}"                                            # AFTER EMI 60 (lands on "sixtieth")
S5C_OWED = f"{lakh(BAL_60, 2)} OWED"                                            # ₹44.06 LAKH OWED (lands on "forty-four")
S5C_PAID = lakh(PREPAY_AMT, 0)                                                  # ₹5 LAKH (lands on "five")
S5C_PAID_SUB = "EXTRA · IN ONE PAYMENT"
S5C_SAME = f"SAME EMI · {rs(E)}"
S5C_FEWER = f"−{PP_MONTHS_SAVED} EMIs"                                          # −36 EMIs (lands on "thirty-six")
S5C_END = f"LAST EMI: NO. {PP_EMIS_TOTAL} · IN YEAR {PP_EMIS_TOTAL // FLIGHT}"  # LAST EMI: NO. 204 · IN YEAR 17
S5C_INT_HEAD = "TOTAL INTEREST · " + SCALE_NOTE
S5C_INT0 = (lakh(TOTAL_INTEREST), "WITHOUT IT")                                # ₹54.1 LAKH (line 5's figure)
S5C_SAVE = ("−" + lakh(PP_SAVED_KEEP_EMI), f"OF INTEREST · {COMPUTED}")         # −₹10.7 LAKH (lands on "ten")
S5C_INT1 = lakh(PP_INTEREST_KEEP_EMI)                                           # ₹43.4 LAKH (COMPUTED, not spoken)
assert len(PP_SHARES_KEEP_EMI) == PP_EMIS_TOTAL == 204 and PP_EMIS_TOTAL % FLIGHT == 0 and PP_MONTHS_SAVED == 3 * FLIGHT
assert PP_SHARES_KEEP_EMI[PREPAY_AFTER] < SHARES[PREPAY_AFTER]                  # less interest from EMI 61 on
assert (S5C_AT, S5C_OWED, S5C_PAID, S5C_FEWER) == ("AFTER EMI 60", "₹44.06 LAKH OWED", "₹5 LAKH", "−36 EMIs")
assert S5C_END == "LAST EMI: NO. 204 · IN YEAR 17" and S5C_SAVE[0] == "−₹10.7 LAKH" and S5C_INT1 == "₹43.4 LAKH"
assert abs(TOTAL_INTEREST - PP_SAVED_KEEP_EMI - PP_INTEREST_KEEP_EMI) < 1e-6 and S5C_HEAD == "THE RACE IN REVERSE"

# ---------------------------------------------------------------- 5D (73): keep the end date: every tread narrows; the curves
PP_SHARES_KEEP_END = SHARES[:PREPAY_AFTER] + [r_[1] / PP_NEW_EMI for r_ in schedule(BAL_60_AFTER, RATE, PP_NEW_EMI,
                                                                                     start_month=PREPAY_AFTER + 1)]
S5D_HEAD = "SAME END DATE · A SMALLER EMI"
S5D_EMI_DOWN = _sgn(PP_NEW_EMI - E)                                             # −₹4,924 (lands on "four")
S5D_EMI_NEW = f"{rs(E)} TO {rs(PP_NEW_EMI)} · FROM EMI {PREPAY_AFTER + 1}"      # ₹43,391 TO ₹38,467 · FROM EMI 61
S5D_SAVE = ("−" + lakh(PP_SAVED_KEEP_TENURE), f"OF INTEREST · {COMPUTED}")      # −₹3.9 LAKH (lands on "three")


def _bal(rows_after):
    """the balance owed after each EMI (month 0 = ₹50 lakh): the example to EMI 60, the ₹5 lakh paid in, then rows_after"""
    out = [(0, P)] + [(r_[0], r_[3]) for r_ in BASE[:PREPAY_AFTER]]
    return out + [(PREPAY_AFTER, BAL_60_AFTER)] + [(r_[0], r_[3]) for r_ in rows_after]


BAL_ORIG = [(0, P)] + [(r_[0], r_[3]) for r_ in BASE]
BAL_KEEP_EMI = _bal(schedule(BAL_60_AFTER, RATE, E, start_month=PREPAY_AFTER + 1))
BAL_KEEP_END = _bal(schedule(BAL_60_AFTER, RATE, PP_NEW_EMI, start_month=PREPAY_AFTER + 1))
S5D_CHART = ("OWED · ₹ LAKH · FROM 0", [(0, "0"), (P / 2, f"{P / 2 / LAKH:g}"), (P, f"{P / LAKH:g}")],
             [(PREPAY_AFTER, f"EMI {PREPAY_AFTER}"), (PP_EMIS_TOTAL, f"EMI {PP_EMIS_TOTAL}"), (N, f"EMI {N}")])
S5D_LEGEND = ("ORIGINAL", f"SAME EMI · {S5C_SAVE[0]}", "SAME END DATE")             # the curves' key (5C's figure)
S5D_MARK = f"{S5C_PAID} PAID IN AFTER EMI {PREPAY_AFTER}"
assert S5D_LEGEND[1] == "SAME EMI · −₹10.7 LAKH" and S5D_MARK == "₹5 LAKH PAID IN AFTER EMI 60"
assert [s_ for _v, s_ in S5D_CHART[1]] == ["0", "25", "50"] and len(PP_SHARES_KEEP_END) == N and S5D_EMI_DOWN == "−₹4,924" and S5D_SAVE[0] == "−₹3.9 LAKH"
assert S5D_EMI_NEW == "₹43,391 TO ₹38,467 · FROM EMI 61" and round(E) - round(PP_NEW_EMI) == 4_924
assert BAL_KEEP_EMI[-1][0] == PP_EMIS_TOTAL and BAL_KEEP_END[-1][0] == N and BAL_ORIG[-1][0] == N
assert all(abs(b_) < 0.01 for (_m, b_) in (BAL_ORIG[-1], BAL_KEEP_EMI[-1], BAL_KEEP_END[-1]))
assert BAL_KEEP_EMI[PREPAY_AFTER + 1] == (PREPAY_AFTER, BAL_60_AFTER) and abs(BAL_60 - PREPAY_AMT - BAL_60_AFTER) < 1e-6
assert all(m1 == m2 and b2 < b1 for (m1, b1), (m2, b2) in zip(BAL_ORIG[PREPAY_AFTER + 1:-1], BAL_KEEP_END[PREPAY_AFTER + 2:-1]))   # always below the original

# ---------------------------------------------------------------- 5E (74): a trade-off, not advice
S5E_HEAD = "A TRADE-OFF · NOT ADVICE"
S5E_OPTS = ("PAY DOWN THE LOAN?", "EMERGENCY FUND?", "COSTLIER DEBT?")
S5E_NOTE = f"{ILLUSTRATION} · THE SAME {S5C_PAID}"
assert S5E_NOTE == "ILLUSTRATION · THE SAME ₹5 LAKH"

# ---------------------------------------------------------------- 5F (75): the next choice; the hand-off
S5F_HEAD = "THE NEXT CHOICE"
S5F_ONE = "CHOICE 1 · PAY EARLY"
S5F_TWO = "CHOICE 2 · AT EVERY RATE MOVE"
S5F_LEVERS = ("WIDER TREAD?", "MORE TREADS?")
S5F_NEXT = "NEXT: VI · " + CHAPTERS[6][1]                                       # NEXT: VI · ONE RISE, TWO PRICES
assert S5F_NEXT == "NEXT: VI · ONE RISE, TWO PRICES"

# ---------------------------------------------------------------- U5: the payoff chalked after line 75 (U4 keeps stage 1's draft)
PAYOFF_OVERRIDE = {**PAYOFF_OVERRIDE, 5: ("CLOSED · V · PAYING EARLY", "NO CHARGE: FLOATING-RATE, INDIVIDUAL, NON-BUSINESS",
                                          "A SHORTER LOAN, OR A SMALLER EMI")}
assert 3 in PAYOFF_OVERRIDE and 4 not in PAYOFF_OVERRIDE
