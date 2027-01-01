# ======================================================================================================================
# ================================ THE STAGE-2 BLOCK (31 Dec 2026): chapters II and III, lines 27-51 =====================
# Built ONLY from the MODEL BLOCK and the FILM BLOCK above (no new research). Every on-screen string of II-III that carries
# a figure is computed here and asserted. Chapter II's figures are the ILLUSTRATION (₹50 LAKH · 8.5% unless stated) and
# COMPUTED; chapter III's rule dates come from EBLR_RULE, its rates from REPO / SBI_EBLR (dated), its one-step figures from
# STEPS (COMPUTED from EMI 1). No years in chapter II's voice; dated sources on screen.
# ======================================================================================================================


def _q(s):
    """a quoted line typed on a RECREATION card: it must stand word for word in the research docstring"""
    core = " ".join(s.replace("“", "").replace("”", "").replace("…", "").split())
    assert core in _DOC, core
    return s


def _sgn(n, unit=""):
    """'+₹794' / '−₹1,569' (U+2212) from a rupee change"""
    return ("+" if n >= 0 else "−") + "₹" + grp(abs(n)) + unit


PCT = f"{RATE * 100:.1f}%"                                                     # 8.5% (the example's rate)
LTV_LIMITS = tuple(int(v_) for v_ in __import__("re").findall(r"Rs (\d+) lakh", " ".join(b for (b, _c) in LTV_CAPS)))[1:3]
UNIT_SHORT = f"1 TREAD = 1 EMI · {FLIGHT} TREADS = 1 YEAR"                       # the unit, without the example's figure
TO_SCALE = "TREAD WIDTH = THE EMI, TO SCALE"
assert UNIT_SHORT == "1 TREAD = 1 EMI · 12 TREADS = 1 YEAR" and PCT == "8.5%" and LTV_LIMITS == (30, 75)

# ---------------------------------------------------------------- 2A (27-28): one loan, three tenures (stairs side by side)
TENURES = (20, 25, 30)
S2A_HEAD = "ONE LOAN · THREE TENURES"                                           # no figure (ghost until "Same")
S2A_NOTE = f"{ILLUSTRATION} · {lakh(P, 0)} · {PCT} · RATE UNCHANGED · {COMPUTED}"   # lit on "percent" (line 27 says both)
S2A_YEARS = [f"{y} YEARS" for y in TENURES]
S2A_EMI = [rs(GRID[(RATE, y)]["emi"]) for y in TENURES]                         # ₹43,391 / ₹40,261 / ₹38,446
S2A_COUNT = [f"{y * FLIGHT} EMIs" for y in TENURES]                             # 240 / 300 / 360 treads
TEN_EMI = {y: GRID[(RATE, y)]["emi"] for y in TENURES}
TEN_SHARES = {y: [r_[1] / TEN_EMI[y] for r_ in schedule(P, RATE, TEN_EMI[y])] for y in TENURES}   # each tread's red part
assert S2A_EMI == ["₹43,391", "₹40,261", "₹38,446"] and S2A_COUNT == ["240 EMIs", "300 EMIs", "360 EMIs"]
assert [round(TEN_EMI[y]) for y in TENURES] == S2_EMIS and all(len(TEN_SHARES[y]) == y * 12 for y in TENURES)
assert TEN_SHARES[20] == SHARES and TEN_SHARES[30][0] > TEN_SHARES[25][0] > TEN_SHARES[20][0]   # same first interest, smaller EMI
assert abs(TEN_SHARES[30][0] * TEN_EMI[30] - FIRST_EMI_INTEREST) < 1e-6                     # EMI 1's interest is ₹35,417 in all three

# ---------------------------------------------------------------- 2B (29-30): the interest as tall columns on ONE scale
S2B_HEAD = "INTEREST OVER THE WHOLE LOAN"
S2B_INT = [lakh(GRID[(RATE, y)]["interest"]) for y in TENURES]                  # ₹54.1 / ₹70.8 / ₹88.4 LAKH
S2B_NOTE = f"{ILLUSTRATION} · {lakh(P, 0)} · {PCT} · {COMPUTED}"
S2B_LESS = rs(S2_SAVE)                                                          # ₹4,945 (a month less)
S2B_LESS_SUB = "A MONTH LESS"
S2B_LESS_NOTE = "THE EMI · 30 VS 20 YEARS"
S2B_MORE = f"+₹{S2_MORE} LAKH"                                                  # +₹34.3 LAKH (interest)
S2B_MORE_SUB = "MORE INTEREST · 30 VS 20 YEARS"
assert S2B_INT == ["₹54.1 LAKH", "₹70.8 LAKH", "₹88.4 LAKH"] and S2B_LESS == "₹4,945" and S2B_MORE == "+₹34.3 LAKH"
assert round(TEN_EMI[20] - TEN_EMI[30]) == S2_SAVE and S2_MORE == round((GRID[(RATE, 30)]["interest"] - GRID[(RATE, 20)]["interest"]) / LAKH, 1)

# ---------------------------------------------------------------- 2C (31-33): the rate grid at 20 years
RATES_2C = (0.08, 0.085, 0.09)
S2C_HEAD = "20 YEARS · THREE RATES"                                             # "20 years" said in line 27
S2C_RATES = [f"{r_ * 100:g}%" for r_ in RATES_2C]                               # 8% / 8.5% / 9%
S2C_EMI = [rs(GRID[(r_, 20)]["emi"]) for r_ in RATES_2C]                        # ₹41,822 / ₹43,391 / ₹44,986
S2C_TOTAL = f"{TREADS} EMIs × {S2C_EMI[0]} = {crore(GRID[(0.08, 20)]['total'], 3)}"   # 240 EMIs × ₹41,822 = ₹1.004 CRORE
S2C_OVER = "MORE THAN ₹1 CRORE"                                                 # "just over ₹1 crore" (never "nearly")
S2C_OVER_SUB = f"AT {S2C_RATES[0]} · {COMPUTED}"
S2C_NOTE = f"{ILLUSTRATION} · {lakh(P, 0)} · 20 YEARS · {TO_SCALE}"
S2C_CARD = (f"SBI · HOME LOAN (TL) CARD RATES · {dmy(SBI_CARD['wef'])}",         # dated data (SBI only as data)
            f"{SBI_CARD['low']:.2f}%–{SBI_CARD['high']:.2f}% · ALL THREE RATES HERE ARE WITHIN IT", NO_LENDER)
assert S2C_CARD[0] == "SBI · HOME LOAN (TL) CARD RATES · 15 DEC 2026" and SBI_CARD["product"] == "Home Loan (TL)"
assert SBI_CARD["low"] <= min(RATES_2C) * 100 and max(RATES_2C) * 100 <= SBI_CARD["high"]
assert S2C_RATES == ["8%", "8.5%", "9%"] and S2C_EMI == ["₹41,822", "₹43,391", "₹44,986"] and S2C_TOTAL == "240 EMIs × ₹41,822 = ₹1.004 CRORE"
assert round(240 * round(GRID[(0.08, 20)]["emi"]) / CRORE, 3) == 1.004 and GRID[(0.08, 20)]["total"] > CRORE

# ---------------------------------------------------------------- 2D (34-35): the RBI's cap (loan-to-value), three bands as tiles
TILES = 20                                                                      # one tile = 5% of the home's value
TILE_PCT = 100 // TILES
S2D_HEAD = "THE RBI'S CAP · LOAN-TO-VALUE"
S2D_SUB = "MAX LOAN = HOME VALUE × CAP"
S2D_TILE = f"1 TILE = {TILE_PCT}% OF ITS VALUE · WHITE = THE LOAN · GREY = OWN MONEY"
_lo, _hi = LTV_LIMITS
S2D_BANDS = [(f"UP TO ₹{_lo} LAKH", ""), (f"OVER ₹{_lo} LAKH", f"AND ≤ ₹{_hi} LAKH"), (f"ABOVE ₹{_hi} LAKH", "")]   # loan size
S2D_CAPS = [f"{cap}%" for (_band, cap) in LTV_CAPS]                             # 90% / 80% / 75%
S2D_TILES = [cap // TILE_PCT for (_band, cap) in LTV_CAPS]                      # 18 / 16 / 15 white tiles
S2D_SRC = "RBI · CREDIT FACILITIES DIRECTIONS · UPDATED 1 OCT 2026"
S2D_SRC2 = "INDIVIDUAL HOUSING LOANS · COMMERCIAL BANKS"
assert S2D_CAPS == ["90%", "80%", "75%"] and S2D_TILES == [18, 16, 15] and all(c_ % TILE_PCT == 0 for (_b, c_) in LTV_CAPS)
assert [b for (b, _c) in LTV_CAPS] == ["up to Rs 30 lakh", "above Rs 30 lakh and up to Rs 75 lakh", "above Rs 75 lakh"]
assert "updated as on 1 Oct 2026" in _DOC and "Individual Housing Loans" in _DOC

# ---------------------------------------------------------------- 2E (36-37): the home behind a ₹50 lakh loan
S2E_HOME = f"HOME ≥ {lakh(MIN_HOME_VALUE_50L)}"                                 # HOME ≥ ₹62.5 LAKH
S2E_LOAN = (f"LOAN · {LTV_FOR_50L}%", lakh(P, 0))                               # ₹50 LAKH = 16 tiles
S2E_OWN = (f"OWN MONEY · {100 - LTV_FOR_50L}%", f"≥ {lakh(MIN_OWN_MONEY_50L)}")  # ≥ ₹12.5 LAKH = 4 tiles
S2E_CALC = f"{lakh(P, 0)} ÷ {LTV_FOR_50L}% = {lakh(MIN_HOME_VALUE_50L)} · {COMPUTED}"
S2E_STAMP = "STAMP DUTY + REGISTRATION"
S2E_STAMP2 = "PAID ON TOP · NOT IN THE HOME'S COST (RBI)"
S2E_PHOTO = ("PHOTO: SINDUGAB · CC0 1.0 · 2024", "HOUSING UNDER CONSTRUCTION, INDIA")
assert S2E_HOME == "HOME ≥ ₹62.5 LAKH" and S2E_LOAN[1] == "₹50 LAKH" and S2E_OWN[1] == "≥ ₹12.5 LAKH"
assert P / MIN_HOME_VALUE_50L == LTV_FOR_50L / 100 and (TILES * LTV_FOR_50L // 100, TILES - TILES * LTV_FOR_50L // 100) == (16, 4)
assert "shall not include stamp duty, registration and other documentation charges in the cost of the housing property" in _DOC

# ---------------------------------------------------------------- 2F (38): a floating tread; the hand-off
S2F_HEAD = "FLOATING RATE"
S2F_RATE = PCT
S2F_UPDOWN = "UP · OR DOWN"
S2F_NEXT = "NEXT: III · " + CHAPTERS[3][1]                                      # NEXT: III · WHO MOVES YOUR RATE
assert S2F_NEXT == "NEXT: III · WHO MOVES YOUR RATE"

# ---------------------------------------------------------------- 3A (39-40): the RBI; the external benchmark rule
S3A_HEAD = "THE RBI SETS THE REPO RATE"
S3A_PHOTO = ("PHOTO: DESIBOY101 · CC BY 4.0 · SEP 2024", "THE RBI, MUMBAI")
S3A_FROM = "FROM " + dmy(EBLR_RULE["effective"])                                # FROM 1 OCT 2019
S3A_RULE = ("THE EXTERNAL BENCHMARK RULE", "COMMERCIAL BANKS · FLOATING-RATE RETAIL LOANS",
            "(HOUSING, AUTO …) · NEW LOANS FROM THAT DATE", "RBI · CIRCULAR · " + dmy(EBLR_RULE["dated"]))
S3A_LIMITS = ("OLDER MCLR / BASE-RATE LOANS: TILL REPAID OR RENEWED",
              "HFCs AND NBFCs USE THEIR OWN BENCHMARKS")
assert S3A_FROM == "FROM 1 OCT 2019" and S3A_RULE[3] == "RBI · CIRCULAR · 4 SEP 2019"
assert "floating rate personal or retail loans (housing, auto, etc.)" in _DOC and '"shall continue till repayment or renewal"' in _DOC
assert "HFCs/NBFCs are not under the EBLR rule" in _DOC

# ---------------------------------------------------------------- 3B (41-43): the benchmarks; your rate; the reset
S3B_HEAD = "THE RULE'S BENCHMARKS"
S3B_BENCH = ("REPO RATE · RBI", "3-MONTH T-BILL YIELD · FBIL", "6-MONTH T-BILL YIELD · FBIL", "ANY OTHER FBIL BENCHMARK")
S3B_FORMULA = "YOUR RATE = BENCHMARK + SPREAD"
S3B_PARTS = ("BENCHMARK", "SPREAD", "YOUR RATE")
S3B_SPREAD = "SPREAD: SET AT SANCTION · RBI RULES LIMIT CHANGES"
S3B_CARD_HEAD = "RBI · CIRCULAR · " + dmy(EBLR_RULE["dated"])
S3B_CARD = [_q(s) for s in ("The interest rate under", "external benchmark shall", "be reset at least once", "in three months.")]
S3B_RING = f"RESET: {EBLR_RULE['reset_max_months']} MONTHS AT MOST"
assert " ".join(S3B_CARD) == EBLR_RULE["reset_quote"] and S3B_RING == "RESET: 3 MONTHS AT MOST"
assert len(EBLR_RULE["benchmarks"]) == len(S3B_BENCH) == 4 and "3-month" in EBLR_RULE["benchmarks"][1]
assert "Banks are free to decide the spread over the external benchmark" in _DOC

# ---------------------------------------------------------------- 3C (44-46): the step lines (from 0): repo and SBI's EBLR
REPO_A, REPO_B = REPO_BEFORE_MAY_2022, REPO[date(2023, 2, 8)]                   # 4.00 (COMPUTED) -> 6.50
D_REPO_A, D_REPO_B = date(2022, 5, 4), date(2023, 2, 8)
EBLR_2022 = [(date(2020, 7, 1), SBI_EBLR[date(2020, 7, 1)])] + sorted((d_, v_) for d_, v_ in SBI_EBLR.items()
                                                                     if date(2022, 1, 1) <= d_ <= date(2023, 2, 15))
CHART_3C = (date(2022, 3, 1), date(2023, 3, 31))                                # the chart's time axis
S3C_HEAD = "THE REPO AND SBI'S EBLR, 2022–23"
S3C_AXIS = "% A YEAR · FROM 0"
S3C_REPO_A = (f"REPO {REPO_A:.2f}%", "BEFORE " + dmy(D_REPO_A))                 # REPO 4.00% · BEFORE 4 MAY 2022
S3C_REPO_B = (f"REPO {REPO_B:.2f}%", "FROM " + dmy(D_REPO_B))                   # REPO 6.50% · FROM 8 FEB 2023
S3C_RISE = f"+{S3_RISE} POINTS"                                                  # +2.5 POINTS
S3C_MONTHS = f"{S3_MONTHS} MONTHS"                                               # 9 MONTHS
S3C_EBLR_A = (f"SBI'S EBLR {EBLR_2022[0][1]:.2f}%", "SINCE " + dmy(EBLR_2022[0][0]))   # 6.65% since 1 Jul 2020
S3C_EBLR_1 = dmy(EBLR_2022[1][0])                                               # 1 JUN 2022 (its first rise)
S3C_EBLR_B = f"{EBLR_2022[-1][1]:.2f}% · " + dmy(EBLR_2022[-1][0])              # 9.15% · 15 FEB 2023
S3C_EBLR_RISE = f"+{SBI_EBLR_RISE_2022_23}"                                      # +2.5
S3C_GAP = f"{SBI_EBR_MARGIN:.2f} ABOVE THE REPO · {COMPUTED}"                    # 2.65 ABOVE THE REPO · COMPUTED
S3C_SRC = (SRC_MPC, SRC_SBI_HIST)
REPO_MAY22 = REPO[D_REPO_A]                                                     # 4.40 from 4 May 2022 (READ)
S3C_REPO_STEP = f"{REPO_MAY22:.2f}% · {dmy(D_REPO_A)}"                          # 4.40% · 4 MAY 2022 (a dated step label)
S3C_NOT_SHOWN = "RISES IN BETWEEN NOT SHOWN"                                    # the research holds no other 2022 repo steps
S3C_RISE_SUB = f"{REPO_A:.2f}% TO {REPO_B:.2f}%"                                 # 4.00% TO 6.50% (the +2.5 brace)
assert S3C_REPO_STEP == "4.40% · 4 MAY 2022" and S3C_RISE_SUB == "4.00% TO 6.50%" and REPO_A < REPO_MAY22 < REPO_B
assert not any(D_REPO_A < d_ < D_REPO_B for d_ in REPO)                          # nothing READ between: draw no line there
S3C_XTICKS = [(d_, f"{_MON[d_.month - 1]} {d_.year}") for d_ in (CHART_3C[0], date(2023, 1, 1), CHART_3C[1])]
S3C_YTICKS = [(v_, f"{v_}%") for v_ in range(0, 11, 2)]                         # the % axis from 0 (not a broken axis)
assert [s_ for _d, s_ in S3C_XTICKS] == ["MAR 2022", "JAN 2023", "MAR 2023"] and S3C_YTICKS[-1] == (10, "10%")
assert max(v_ for _d, v_ in EBLR_2022) < S3C_YTICKS[-1][0] and S3C_YTICKS[0][0] == 0
assert [v_ for _d, v_ in EBLR_2022] == [6.65, 7.05, 7.55, 8.05, 8.55, 8.90, 9.15] and S3C_EBLR_1 == "1 JUN 2022"
assert S3C_REPO_A == ("REPO 4.00%", "BEFORE 4 MAY 2022") and S3C_REPO_B == ("REPO 6.50%", "FROM 8 FEB 2023")
assert S3C_RISE == "+2.5 POINTS" and S3C_MONTHS == "9 MONTHS" and S3C_EBLR_B == "9.15% · 15 FEB 2023" and S3C_EBLR_RISE == "+2.5"
assert abs(EBLR_2022[0][1] - REPO_A - SBI_EBR_MARGIN) < 1e-9 and abs(EBLR_2022[-1][1] - REPO_B - SBI_EBR_MARGIN) < 1e-9
assert (EBLR_2022[1][0] - D_REPO_A).days == 28                                   # NOT "within days" in 2022: shown as dates only
assert CHART_3C[0] < D_REPO_A < D_REPO_B < CHART_3C[1] and EBLR_2022[-1][0] < CHART_3C[1]
assert date(2022, 3, 1) > EBLR_2022[0][0] and not any(date(2020, 7, 1) < d_ < date(2022, 6, 1) for d_ in SBI_EBLR)

# ---------------------------------------------------------------- 3D (47-48): one step (+25 bp) on the example: two levers
S3D_HEAD = "ONE STEP · ON THE EXAMPLE"
S3D_NOTE = f"{ILLUSTRATION} · {lakh(P, 0)} · 20 YEARS · 8.5% · THE STEP FROM EMI 1 · {COMPUTED}"
S3D_BP = f"+{round(0.0025 * 1e4)} BP"                                           # +25 BP
S3D_L1 = "LEVER 1 · A WIDER TREAD (THE EMI)"
S3D_L2 = "LEVER 2 · MORE TREADS (THE TENURE)"
S3D_EMI = _sgn(STEPS[0.0025]["emi_change"])                                     # +₹794 (said "about ₹800")
S3D_MON = f"+{STEPS[0.0025]['months_change']:.1f} MONTHS"                       # +12.4 MONTHS (said "about a year")
S3D_OR = "OR"
assert S3D_BP == "+25 BP" and S3D_EMI == "+₹794" and S3D_MON == "+12.4 MONTHS"

# ---------------------------------------------------------------- 3E (49-50): a bigger step, and a cut
S3E_HEAD = "A BIGGER STEP · AND A CUT"
S3E_NOTE = f"{ILLUSTRATION} · FROM EMI 1 · {COMPUTED} · {TO_SCALE}"
S3E_ROWS = [(f"+{round(0.005 * 1e4)} BP", _sgn(STEPS[0.005]["emi_change"]), f"+{STEPS[0.005]['months_change']:.1f} MONTHS"),
            (f"−{round(0.005 * 1e4)} BP", _sgn(STEPS[-0.005]["emi_change"]), f"−{abs(round(STEPS[-0.005]['months_change']))} MONTHS")]
S3E_A_MONTH = "A MONTH"
S3E_CUT = "THE OTHER WAY: A CUT"
S3C_SAME = "THE SAME RISE"
assert S3E_ROWS == [("+50 BP", "+₹1,595", "+27.2 MONTHS"), ("−50 BP", "−₹1,569", "−20 MONTHS")]
assert round(STEPS[-0.005]["months_change"], 1) == -20.0                         # −19.98: "20 months sooner"

# ---------------------------------------------------------------- 3F (51): who chooses? (loop C stays tied); the hand-off
S3F_HEAD = "WHICH LEVER MOVES?"
S3F_EMI = "WIDER TREAD = BIGGER EMI"
S3F_TEN = "MORE TREADS = LONGER LOAN"
S3F_Q = "WHO CHOOSES?"
S3F_NEXT = "NEXT: IV · " + CHAPTERS[4][1]                                       # NEXT: IV · THE TENURE-CREEP TRAP
assert S3F_NEXT == "NEXT: IV · THE TENURE-CREEP TRAP"

# ---------------------------------------------------------------- U3: the payoff chalked after line 51 (stage 2's wording)
PAYOFF_OVERRIDE = {3: ("CLOSED · III · WHO MOVES YOUR RATE", S3B_FORMULA, "RESET AT LEAST EVERY 3 MONTHS")}
assert EBLR_RULE["reset_max_months"] == 3
