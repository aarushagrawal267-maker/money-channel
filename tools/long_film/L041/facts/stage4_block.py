# ======================================================================================================================
# ================================ THE STAGE-4 BLOCK (1 Jan 2027 UTC): chapter VI (lines 76-92) and the finale (93-94) ===
# Built ONLY from the MODEL BLOCK, the FILM BLOCK and the STAGE-2 / STAGE-3 BLOCKS above (no new research). Every on-screen
# string of VI and the finale that carries a figure is computed here and asserted. 6A's rates come from REPO / SBI_EBLR /
# SBI_CARD (dated: SRC_REPO, SRC_SBI); 6B's figures are the example with +0.75 point from EMI 13 (RISE[0.0075], ILLUSTRATION,
# COMPUTED); 6C's limits from TAX (SRC_TAX; no rupee savings, no regime advice); 6D's from BANK_HOUSING / BANK_CREDIT_SEP_2026
# (SRC_CREDIT; "about 15%": different RBI returns); 6E's KFS line through _q() (the RBI template's own words). Strings are
# worded so none repeats 3+ consecutive words of a line spoken while it is on screen (rule441), except quotes on RECREATION
# cards; none says "today", "now" or "current".
# ======================================================================================================================

# ---------------------------------------------------------------- 6A (76-77): the repo, 2025-26, and SBI's EBLR (step lines)
S6A_HEAD = "THE REPO AND SBI'S EBLR, 2025–26"
S6A_RANGE = (date(2025, 1, 1), date(2026, 12, 31))                             # the chart's time axis
S6A_REPO0 = (date(2023, 2, 8), REPO[date(2023, 2, 8)])                          # 6.50% since 8 Feb 2023 (chapter III's last step)
S6A_EBLR0 = (date(2023, 2, 15), SBI_EBLR[date(2023, 2, 15)])                    # 9.15% since 15 Feb 2023
S6A_REPO = [(d_, REPO[d_]) for d_ in sorted(REPO) if S6A_RANGE[0] <= d_ <= S6A_RANGE[1]
            and REPO[d_] != REPO[max(k_ for k_ in REPO if k_ < d_)]]           # the six moves: 4 cuts in 2025, 2 rises in 2026
S6A_EBLR = [(d_, v_) for d_, v_ in sorted(SBI_EBLR.items()) if S6A_RANGE[0] <= d_ <= S6A_RANGE[1]]
S6A_CUTS = [p_ for p_ in S6A_REPO if p_[0].year == 2025]
S6A_RISES = [p_ for p_ in S6A_REPO if p_[0].year == 2026]
S6A_TICKS = [f"{d_.day} {_MON[d_.month - 1]}" for d_, _v in S6A_REPO]           # 7 FEB ... 4 DEC (the move dates)
S6A_YEARS = ("2025", "2026")
S6A_AXIS = "% A YEAR · FROM 0"
S6A_YTICKS = [(v_, f"{v_}%") for v_ in range(0, 11, 2)]
S6A_NAMES = ("REPO · RBI", "SBI'S EBLR")
S6A_CUT = f"−{REPO_CUTS_2025:.2f} POINTS"                                        # −1.25 POINTS (lands on "one")
S6A_CUT_SUB = f"{S6A_REPO0[1]:.2f}% TO {S6A_CUTS[-1][1]:.2f}% · 4 CUTS"          # 6.50% TO 5.25% · 4 CUTS
S6A_END = f"{REPO_LATEST[1]:.2f}%"                                               # 6.00% (lands on "six")
S6A_END_SRC = tuple(SRC_REPO.split(" · ", 1))                                    # AS OF DEC 2026 / RBI · 4 DEC 2026
S6A_EBLR_END = f"SBI'S EBLR {SBI_CARD['eblr']:.2f}%"                             # SBI'S EBLR 8.65% (screen only, dated)
S6A_CARD = ("SBI HOME LOAN (TL) CARD", f"{SBI_CARD['low']:.2f}%–{SBI_CARD['high']:.2f}%")
S6A_SBI_SRC = SRC_SBI
S6A_EXAMPLE = f"OUR EXAMPLE: {PCT}"                                              # 8.5% sits inside the card range
_lags = [(b_ - a_).days for a_, b_ in REPO_TO_SBI]
S6A_LAG = (f"SBI'S EBLR MOVED {min(_lags)}–{max(_lags)} DAYS AFTER EACH REPO CHANGE, "
           f"{REPO_TO_SBI[0][0].year}–{REPO_TO_SBI[-1][0].year % 100} · {COMPUTED}")
S6A_SRC = "REPO: " + SRC_MPC + " · SBI'S EBLR: " + SRC_SBI_HIST
assert [d_ for d_, _v in S6A_CUTS] == [date(2025, 2, 7), date(2025, 4, 9), date(2025, 6, 6), date(2025, 12, 5)]
assert [v_ for _d, v_ in S6A_CUTS] == [6.25, 6.00, 5.50, 5.25] and len(S6A_RISES) == 2
assert S6A_RISES == [(date(2026, 10, 7), 5.50), (date(2026, 12, 4), 6.00)] and S6A_RISES[-1] == REPO_LATEST
assert S6A_TICKS == ["7 FEB", "9 APR", "6 JUN", "5 DEC", "7 OCT", "4 DEC"]
assert S6A_CUT == "−1.25 POINTS" and S6A_CUT_SUB == "6.50% TO 5.25% · 4 CUTS" and S6A_END == "6.00%"
assert S6A_END_SRC == ("AS OF DEC 2026", "RBI · 4 DEC 2026") and S6A_EBLR_END == "SBI'S EBLR 8.65%"
assert [v_ for _d, v_ in S6A_EBLR] == [8.90, 8.65, 8.15, 7.90, 8.15, 8.65] and S6A_EBLR[-1][0] == SBI_CARD["wef"]
assert all(abs(eb_[1] - rp_[1] - SBI_EBR_MARGIN) < 1e-9 for eb_, rp_ in zip(S6A_EBLR, S6A_REPO))   # each EBLR move follows one repo move
assert all(6 <= (eb_[0] - rp_[0]).days <= 11 for eb_, rp_ in zip(S6A_EBLR, S6A_REPO))
assert S6A_LAG == "SBI'S EBLR MOVED 6–11 DAYS AFTER EACH REPO CHANGE, 2023–26 · COMPUTED"
assert S6A_CARD[1] == "8.00%–9.30%" and SBI_CARD["low"] < RATE * 100 < SBI_CARD["high"] and S6A_EXAMPLE == "OUR EXAMPLE: 8.5%"
assert S6A_REPO0 == (date(2023, 2, 8), 6.50) and S6A_EBLR0 == (date(2023, 2, 15), 9.15)
assert not any(S6A_REPO0[0] < d_ < S6A_RANGE[0] and REPO[d_] != 6.50 for d_ in REPO)         # 6.50% held until 7 Feb 2025
assert not any(S6A_EBLR0[0] < d_ < S6A_RANGE[0] for d_ in SBI_EBLR)
assert max(v_ for _d, v_ in S6A_EBLR + [S6A_EBLR0]) < S6A_YTICKS[-1][0] and SBI_CARD["high"] < S6A_YTICKS[-1][0]

# ---------------------------------------------------------------- 6B (78-81): one rise, two prices (+0.75 from EMI 13), answer C
_R6 = RISE[0.0075]
_KEEP_ROWS = schedule(BAL_12, RATE + 0.0075, E, start_month=RISE_AFTER + 1)        # keep the EMI: 267 more rows (the last partial)
_RAISE_ROWS = schedule(BAL_12, RATE + 0.0075, _R6["new_emi"], start_month=RISE_AFTER + 1)
S6B_KEEP_SHARES = SHARES[:RISE_AFTER] + [r_[1] / (r_[1] + r_[2]) if k_ == len(_KEEP_ROWS) - 1 else r_[1] / E
                                          for k_, r_ in enumerate(_KEEP_ROWS)]     # each tread's interest share (279)
S6B_LAST_FRAC = (_KEEP_ROWS[-1][1] + _KEEP_ROWS[-1][2]) / E                        # the last EMI is part-sized (0.26 of a tread)
S6B_RAISE_SHARES = SHARES[:RISE_AFTER] + [r_[1] / _R6["new_emi"] for r_ in _RAISE_ROWS]   # 240 treads, each from 13 wider
S6B_HEAD = "THE 2026 RISE, ON OUR LOAN"
S6B_BP = f"+{round(REPO_HIKES_2026 * 100)} BP"                                   # +75 BP (lands on "seventy-five")
S6B_FROM = f"FROM EMI {RISE_AFTER + 1} · {PCT} TO {(RATE + REPO_HIKES_2026 / 100) * 100:.2f}%"   # FROM EMI 13 · 8.5% TO 9.25%
S6B_NOTE = S5C_NOTE                                                              # ILLUSTRATION · ₹50 LAKH · 20 YEARS · 8.5% FLOATING · COMPUTED
S6B_L1 = "EMI KEPT"                                                             # row 1: the stair grows
S6B_L2 = "EMI RAISED"                                                            # row 2: the same 240 treads, each wider
S6B_MORE = f"+{_R6['extra_emis']} EMIs"                                          # +39 EMIs (lands on "thirty-nine")
S6B_MORE_SUB = f"{_R6['emis_total']} IN ALL · THE LAST ONE PART-SIZED"
S6B_INT_HEAD = "EXTRA INTEREST · " + SCALE_NOTE
S6B_INT_KEEP = "+" + lakh(TENURE_CREEP_COST_075)                                 # +₹16.6 LAKH (lands on "sixteen")
S6B_INT_RAISE = "+" + lakh(EMI_RISE_COST_075)                                    # +₹5.3 LAKH (lands on "five")
S6B_INT_SUB = f"OF INTEREST · {COMPUTED}"
S6B_UP = _sgn(_R6["emi_up"])                                                     # +₹2,321 (lands on "two thousand")
S6B_UP_SUB = f"{rs(E)} TO {rs(_R6['new_emi'])} · FROM EMI {RISE_AFTER + 1}"      # ₹43,391 TO ₹45,712 · FROM EMI 13
S6B_SAME = f"SAME {TREADS} EMIs · SAME END"
S6B_EMI_LBL = "THE EMI, TO SCALE"
S6B_X3 = "MORE THAN 3×"
S6B_X3_SUB = f"3 × {lakh(EMI_RISE_COST_075)} < {lakh(TENURE_CREEP_COST_075)}"      # 3 × ₹5.3 LAKH < ₹16.6 LAKH
ANSWER_C = ("C · ANSWERED", "KEEPING THE EMI COST", "OVER 3× AS MUCH")
assert len(S6B_KEEP_SHARES) == _R6["emis_total"] == 279 and len(S6B_RAISE_SHARES) == TREADS
assert _R6["extra_emis"] == 39 and 0 < S6B_LAST_FRAC < 1 and abs(_R6["keep_emi_months_total"] - (278 + S6B_LAST_FRAC)) < 0.002
assert all(s_ > b_ for s_, b_ in zip(S6B_KEEP_SHARES[RISE_AFTER:TREADS], SHARES[RISE_AFTER:]))   # every later tread redder
assert (S6B_BP, S6B_FROM, S6B_MORE, S6B_INT_KEEP, S6B_INT_RAISE, S6B_UP) == ("+75 BP", "FROM EMI 13 · 8.5% TO 9.25%", "+39 EMIs",
                                                                           "+₹16.6 LAKH", "+₹5.3 LAKH", "+₹2,321")
assert S6B_UP_SUB == "₹43,391 TO ₹45,712 · FROM EMI 13" and S6B_MORE_SUB.startswith("279 IN ALL") and S6B_L1 == "EMI KEPT"
assert 3 * round(EMI_RISE_COST_075 / LAKH, 1) < round(TENURE_CREEP_COST_075 / LAKH, 1) and TENURE_CREEP_COST_075 > 3 * EMI_RISE_COST_075
assert S6B_X3_SUB == "3 × ₹5.3 LAKH < ₹16.6 LAKH" and abs(REPO_HIKES_2026 - 0.75) < 1e-12
assert abs(_RAISE_ROWS[-1][3]) < 0.01 and _RAISE_ROWS[-1][0] == TREADS                  # raising the EMI keeps the end date

# ---------------------------------------------------------------- 6C (82-86): tax as dated facts (the sections as the law now names them)
S6C_HEAD = "TAX, AS DATED FACTS"
S6C_NOTE = "LIMITS ONLY · NO RUPEE SAVINGS · NOT TAX ADVICE"
S6C_LAW = ("ACT NO. " + TAX["act"].split("No. ")[1].rstrip(")").upper(),          # ACT NO. 30 OF 2025
           "IN FORCE " + dmy(TAX["in_force"]), "TAX YEAR 2026–27")
S6C_SRC = SRC_TAX                                                               # shown from the end of line 82 (line 82 says the name)
S6C_A = ("SECTION 22", "FORMERLY 24(b)")
S6C_A_CAP = lakh(TAX["interest_cap_self_occupied"], 0)                          # ₹2 LAKH (lands on "two")
S6C_A_SUB = ("A YEAR, AT MOST · HOME-LOAN INTEREST", "SELF-OCCUPIED PROPERTY")
S6C_A_LOW = f"{rs(TAX['interest_cap_other'])} IF THE CONDITIONS ARE NOT MET"     # ₹30,000 ...
S6C_Y1 = ("YEAR-1 INTEREST", E_INT)                                              # ₹4.21 LAKH (lands on "four")
S6C_X2 = f"≈ {YEAR1_INTEREST_VS_CAP:.1f}× THE CAP"                               # ≈ 2.1× THE CAP (lands on "twice")
S6C_X2_SUB = f"THE EXAMPLE · {COMPUTED}"
S6C_B = ("SECTION 123 + SCHEDULE XV", "FORMERLY 80C")
S6C_B_CAP = lakh(TAX["principal_cap_shared"], 1)                                 # ₹1.5 LAKH (lands on "one point five")
S6C_B_SUB = ("A YEAR, AT MOST · SHARED WITH", "ALL SCHEDULE XV ITEMS")
S6C_B_PRIN = ("YEAR-1 PRINCIPAL", E_PRIN)                                        # ₹99,511 (chapter I's figure)
S6C_OLD = "ONLY IN THE OLD REGIME · BY OPTION"
S6C_NEW = ("SECTION 202 (DEFAULT REGIME)", "FORMERLY 115BAC · DEFAULT SINCE FY 2023-24")
S6C_NEITHER = ("NEITHER", "FOR SELF-OCCUPIED PROPERTY")
assert S6C_LAW == ("ACT NO. 30 OF 2025", "IN FORCE 1 APR 2026", "TAX YEAR 2026–27") and "No. 30 of 2025" in TAX["act"]
assert (S6C_A_CAP, S6C_B_CAP, S6C_Y1[1], S6C_B_PRIN[1]) == ("₹2 LAKH", "₹1.5 LAKH", "₹4.21 LAKH", "₹99,511")
assert S6C_A_LOW == "₹30,000 IF THE CONDITIONS ARE NOT MET" and S6C_X2 == "≈ 2.1× THE CAP"
assert "formerly section 24(b)" in TAX["interest_section"] and "formerly section 80C" in TAX["principal_section"]
assert "section 202 (formerly section 115BAC)" == TAX["new_regime_section"] and TAX["new_regime_default_from"].startswith("FY 2023-24")
assert "section 22(1)(b)" in _DOC and "Schedule XV" in _DOC and "unless the person exercises the option" in _DOC
assert YEAR1_PRINCIPAL < TAX["principal_cap_shared"] < TAX["interest_cap_self_occupied"] < YEAR1_INTEREST

# ---------------------------------------------------------------- 6D (87): for scale: a square of 100 cells = all bank credit
S6D_HEAD = "HOUSING IN BANK CREDIT"
S6D_CELLS = round(HOUSING_SHARE_OF_BANK_CREDIT * 100)                           # 15 cells of 100
S6D_ALL = ("GROSS BANK CREDIT · 100 CELLS", f"₹{BANK_CREDIT_SEP_2026 * CRORE / LAKH_CRORE:.1f} LAKH CRORE")
S6D_CELL = f"1 CELL ≈ ₹{BANK_CREDIT_SEP_2026 * CRORE / LAKH_CRORE / 100:.1f} LAKH CRORE"
S6D_HOUSING = ("HOUSING LOANS · BANKS", f"₹{BANK_HOUSING[date(2026, 9, 30)] * CRORE / LAKH_CRORE:.2f} LAKH CRORE")
S6D_SHARE = ("ABOUT 15 CELLS", "TWO RBI RETURNS: APPROXIMATE")
S6D_GROWTH = f"+{BANK_HOUSING_YOY_SEP_2026}% IN A YEAR · TO 30 SEP 2026"
S6D_SRC = SRC_CREDIT
S6D_SRC2 = "RBI BULLETIN · 25 NOV 2026 · TABLE 15"
assert S6D_CELLS == 15 and S6D_ALL[1] == "₹229.9 LAKH CRORE" and S6D_HOUSING[1] == "₹34.92 LAKH CRORE"
assert S6D_CELL == "1 CELL ≈ ₹2.3 LAKH CRORE" and S6D_GROWTH == "+11.5% IN A YEAR · TO 30 SEP 2026"
assert "so shares across the two are" in _DOC and "Table 15" in _DOC and "dated 25 Nov 2026" in _DOC and S6["share"] == S6D_CELLS

# ---------------------------------------------------------------- 6E / 6F (88-92): five habits, not instructions (re-worded)
S6E_HEAD = "FIVE HABITS"
S6E_HONEST = (EDUCATION, NO_LENDER)
S6E_H1 = "1 · READ THE KFS"
S6E_KFS_TITLE = "KFS"
S6E_KFS_SUB = "A GENERIC FORM · NO BANK"
S6E_KFS_ROWS = [_q("Annual Percentage Rate (APR)"), _q("Total Interest Amount to be charged"), _q("during the entire tenor of the loan")]
S6E_KFS_VALUE = lakh(TOTAL_INTEREST)                                             # ₹54.1 LAKH (the example; lands on "total")
S6E_KFS_NOTE = ("RECREATION · REAL WORDS: THE RBI'S KFS TEMPLATE", f"{ILLUSTRATION}: THE EXAMPLE'S FIGURE · NO LOGO")
S6E_KFS_RULE = f"KFS: NEW RETAIL TERM LOANS FROM {dmy(KFS_FROM)} · RBI"
S6E_H2 = "2 · KNOW THE TERMS"
S6E_TERMS = (("BENCHMARK", "E.G. THE REPO RATE"), ("SPREAD", "SET AT SANCTION"), ("RESET DATES", "EBLR: 3 MONTHS AT MOST"))
S6F_H3 = "3 · A QUESTION, IN WRITING"
S6F_Q = ("IN WRITING", ("EMI UP, OR MORE EMIs?", "COST OF EACH?"))
S6F_H4 = "4 · CHECK THE STATEMENT"
S6F_H5 = "5 · PREPAYING: APPLIED HOW?"
S6F_OPTS = ("SMALLER EMI?", "SHORTER LOAN?")
assert " ".join(S6E_KFS_ROWS[1:]) == "Total Interest Amount to be charged during the entire tenor of the loan"
assert S6E_KFS_VALUE == "₹54.1 LAKH" and S6E_KFS_RULE == "KFS: NEW RETAIL TERM LOANS FROM 1 OCT 2024 · RBI"
assert "all new retail and MSME term loans sanctioned on or after October 1, 2024" in _DOC
assert EBLR_RULE["reset_max_months"] == 3 and S6E_TERMS[2][1] == "EBLR: 3 MONTHS AT MOST"

# ---------------------------------------------------------------- the finale (93-94): 1A's two bars, the three levers; closing rows
S7_BORROWED = (A_BORROWED["head"], A_BORROWED["fig"])                            # BORROWED · ₹50 LAKH (lands on "borrowed")
S7_REPAID = (A_REPAID["head"], A_REPAID["fig"])                                  # REPAID · ₹1.04 CRORE (lands on "paid")
S7_LEVERS = ("RATE", "TENURE", "PAYING EARLY")                                  # lit on "rate", "tenure", "rupee"
S7_NOTE = f"{ILLUSTRATION} · {YEARS} YEARS · {PCT} · {COMPUTED}"
END_ROWS = (EDUCATION, NO_LENDER, "THE LOAN IS AN ILLUSTRATION · RATES AND TAX RULES CHANGE")
assert S7_BORROWED == ("BORROWED", "₹50 LAKH") and S7_REPAID == ("REPAID", "₹1.04 CRORE")
assert END_ROWS[0] == "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE" and S7_NOTE == "ILLUSTRATION · 20 YEARS · 8.5% · COMPUTED"
