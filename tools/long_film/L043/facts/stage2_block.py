# ======================================================================================================================
# ============================== THE STAGE-2 BLOCK (chapters II and III, 1 Jan 2027 UTC): every on-screen string of II-III ==
# Built ONLY from the MODEL BLOCK and the FILM BLOCK above (no new research). Every string that carries a figure is computed
# here and asserted; chapters/ch02.py and ch03.py read them as F.NAME. No figure is typed by hand in the chapters (axis ticks,
# the RECREATION lines and the 319 window results come from here too).
# ======================================================================================================================

def _q2(s):
    """a RECREATION line (or a run of lines) must stand word for word in the research docstring (_DOC)"""
    assert s in _DOC, s
    return s


def _units_s(u):
    """'1,000' / '≈ 833' (a whole number of units shows as is; a fraction is rounded and marked ≈)"""
    return ("≈ " if abs(u - round(u)) > 1e-9 else "") + grp(u)


# ---------------------------------------------------------------- chapter III's honesty stamp in two lines (it is long)
ILLUS_A, ILLUS_B = "ILLUSTRATION · ASSUMED 10% A YEAR", "NOT A FORECAST · AMFI CALCULATOR METHOD"
assert ILLUS_A + " · " + ILLUS_B == ILLUS

# ================================================================ CHAPTER II · AVERAGING, HONESTLY (lines 25-40)
# ---- 2A (25-29): five SAME ₹10,000 sacks at five made-up prices; heaps sized true to their units; the two averages
S2A_HEAD = "FIVE MONTHS · FIVE PRICES"
S2A_TAG = ILLUS_NAV                                                                  # on every frame of 2A-2C
S2A_SAME = D_SAME                                                                    # "SAME ₹10,000" (1D's words)
S2A_MONTHS = tuple(f"MONTH {k}" for k in range(1, len(NAVS_UP) + 1))
S2A_PRICES = tuple(rs(p) for p in NAVS_UP)                                           # ₹10 ... ₹25
S2A_UNITS = tuple(_units_s(u) for u in units_up)                                    # 1,000 / ≈ 833 / ≈ 667 / 500 / 400
S2A_UNIT_WORD = "UNITS"
S2A_HEAP_NOTE = "HEAP AREA = UNITS, TO SCALE"
S2A_IN = f"{len(NAVS_UP)} SACKS = {rs(rca['put_in'])}"                             # "5 SACKS = ₹50,000"
S2A_TOTAL = f"{grp(total_units)} UNITS"                                              # "3,400 UNITS"
S2A_AXIS = "₹ PER UNIT"
S2A_TICKS = [(v, rs(v)) for v in (0, 5, 10, 15, 20, 25)]
S2A_COST = ("AVERAGE COST", f"₹{avg_cost:.2f}")                                     # ₹14.71
S2A_COST_SUB = (f"{rs(rca['put_in'])} ÷ {grp(total_units)} UNITS", COMPUTED)
S2A_PRICE = ("AVERAGE PRICE", f"₹{avg_nav:.2f}")                                    # ₹16.40
S2A_PRICE_SUB = ("(" + " + ".join(str(p) for p in NAVS_UP) + f") ÷ {len(NAVS_UP)}", COMPUTED)
S2A_CHEAP = "LOW PRICE · MORE GRAIN"
assert S2A_PRICES == ("₹10", "₹12", "₹15", "₹20", "₹25") and S2A_UNITS == ("1,000", "≈ 833", "≈ 667", "500", "400")
assert S2A_IN == "5 SACKS = ₹50,000" and S2A_TOTAL == "3,400 UNITS" and rca["put_in"] == SIP * len(NAVS_UP)
assert S2A_COST[1] == "₹14.71" and S2A_PRICE[1] == "₹16.40" and avg_cost <= avg_nav
assert S2A_COST_SUB == ("₹50,000 ÷ 3,400 UNITS", "COMPUTED") and S2A_PRICE_SUB == ("(10 + 12 + 15 + 20 + 25) ÷ 5", "COMPUTED")
assert round(sum(NAVS_UP) / len(NAVS_UP), 2) == 16.40 and round(rca["put_in"] / total_units, 2) == 14.71

# ---- 2B (30-32): the same prices reversed; the same heaps in reverse; the bin ends BELOW the money put in
S2B_HEAD = f"PRICES REVERSED · {rs(NAVS_DOWN[0])} → {rs(NAVS_DOWN[-1])}"          # "... ₹25 → ₹10"
S2B_PRICES = tuple(rs(p) for p in NAVS_DOWN)
S2B_UNITS = tuple(_units_s(SIP / p) for p in NAVS_DOWN)
S2B_TOTAL = f"STILL {grp(total_units)} UNITS"
S2B_COST = f"AVERAGE COST ₹{SIP * len(NAVS_DOWN) / sum(SIP / p for p in NAVS_DOWN):.2f} · UNCHANGED"
S2B_LAST = f"LAST PRICE {rs(NAVS_DOWN[-1])}"
S2B_WORTH = ("WORTH", rs(rca["down_end"]))                                           # ₹34,000
S2B_WORTH_SUB = f"{grp(total_units)} UNITS × {rs(NAVS_DOWN[-1])} · COMPUTED"
S2B_PUT = f"PUT IN: {rs(rca['put_in'])}"                                             # (never "₹50,000 PUT IN": line 32's words)
S2B_SHORT = f"SHORT BY {rs(rca['put_in'] - rca['down_end'])}"                        # "SHORT BY ₹16,000" (the loss, COMPUTED)
S2B_SHORT_SUB = f"IF SOLD AT {rs(NAVS_DOWN[-1])}"
S2B_TICKS = [(v, rs(v)) for v in (0, 20_000, 40_000, 60_000)]
S2B_BIN_TOP = 60_000                                                                 # the bin's inner top (₹; same scale as 2C)
BIN2_TOP = 90_000                                                                    # 2C's bins' inner top (₹85,000 fits)
assert S2B_HEAD == "PRICES REVERSED · ₹25 → ₹10" and S2B_UNITS == ("400", "500", "≈ 667", "≈ 833", "1,000")
assert S2B_COST == "AVERAGE COST ₹14.71 · UNCHANGED" and S2B_WORTH[1] == "₹34,000" and S2B_SHORT == "SHORT BY ₹16,000"
assert round(rca["down_end"]) == round(total_units * NAVS_DOWN[-1]) == 34_000 and rca["put_in"] - rca["down_end"] == 16_000
assert S2B_PUT == "PUT IN: ₹50,000" and rca["down_end"] < rca["put_in"] < S2B_BIN_TOP
assert S2B_SHORT_SUB == "IF SOLD AT ₹10"

# ---- 2C (33): two bins on one scale (₹85,000 / ₹34,000), the red line at ₹50,000; ANSWER B (a new slate, a vermilion tick)
S2C_HEAD = "SAME UNITS · SAME COST · TWO RESULTS"
S2C_BINS = ((f"{rs(NAVS_UP[0])} → {rs(NAVS_UP[-1])}", rs(rca["up_end"]), f"{grp(total_units)} × {rs(NAVS_UP[-1])}"),
            (f"{rs(NAVS_DOWN[0])} → {rs(NAVS_DOWN[-1])}", rs(rca["down_end"]), f"{grp(total_units)} × {rs(NAVS_DOWN[-1])}"))
S2C_NOTE = f"VALUE = {grp(total_units)} UNITS × LAST PRICE · COMPUTED"
S2C_TICKS = [(v, rs(v)) for v in (0, 20_000, 40_000, 60_000, 80_000)]
S2C_B = ("B · ANSWERED", LOOPS["B"][1] + " " + LOOPS["B"][2], "IT SETS THE AVERAGE COST", "NOT THE RESULT",
         "THE LAST PRICE DECIDES THAT")
assert S2C_BINS[0][:2] == ("₹10 → ₹25", "₹85,000") and S2C_BINS[1][:2] == ("₹25 → ₹10", "₹34,000")
assert round(rca["up_end"]) == round(total_units * NAVS_UP[-1]) == 85_000 < BIN2_TOP
assert S2C_B[1] == "AVERAGING: WHAT IT REALLY DOES"

# ---- 2D (34-35): the REAL path, Jan 2008 - Dec 2009: 24 monthly heaps from UNITS_2008 (index level rescaled, not a NAV)
S2D_HEAD = f"24 MONTHS · {my(UNITS_2008[0][0])} – {my(UNITS_2008[-1][0])}"
S2D_RESCALE = f"INDEX LEVEL RESCALED TO ₹10 ON {dmy(UNITS_2008[0][0])} · MECHANICS, NOT A FUND NAV"
S2D_HEAPS = [(d, lvl, u) for (d, lvl, u) in UNITS_2008]                              # (first trading day, rescaled level, units)
S2D_ROWS = tuple(str(y) for y in sorted({d.year for d, _l, _u in UNITS_2008}))     # "2008", "2009"
S2D_MON = tuple(m[0] for m in _MON)                                                  # J F M A M J J A S O N D
S2D_FIRST = (f"{dmy(UNITS_2008[0][0])} · ₹{UNITS_2008[0][1]:.2f}", f"{grp(UNITS_2008[0][2])} UNITS")
S2D_MOST = (f"{dmy(units_most[0])} · ₹{units_most[1]:.2f}", f"≈ {grp(round(units_most[2], -1))} UNITS")
S2D_LATER = "11 MONTHS LATER"
S2D_NOTE = f"HEAP AREA = UNITS BOUGHT · {rs(SIP)} EACH MONTH"
S2D_PAST, S2D_SRC = PAST, SRC_TRI                                                     # on every frame of 2D
assert S2D_HEAD == "24 MONTHS · JAN 2008 – DEC 2009" and len(S2D_HEAPS) == 24 and S2D_ROWS == ("2008", "2009")
assert S2D_RESCALE == "INDEX LEVEL RESCALED TO ₹10 ON 1 JAN 2008 · MECHANICS, NOT A FUND NAV"
assert S2D_FIRST == ("1 JAN 2008 · ₹10.00", "1,000 UNITS") and S2D_MOST == ("1 DEC 2008 · ₹4.41", "≈ 2,270 UNITS")
assert [d.month for d, _l, _u in UNITS_2008] == list(range(1, 13)) * 2 and max(u for *_r, u in UNITS_2008) == units_most[2]
assert (units_most[0].year - UNITS_2008[0][0].year) * 12 + units_most[0].month - UNITS_2008[0][0].month == int(S2D_LATER.split()[0])


# ---- 2E (36-37): lump sum vs 12 monthly sacks, all 319 past 12-month windows (the model's own method, window by window)
def _lump_list(cash_rate=0.0):
    """lump_vs_sip_12m() of the MODEL BLOCK, window by window: [((start year, month), lump sum ahead?)] (same formula)"""
    out, (y, m) = [], (1999, 7)
    while add_months(y, m, 11) <= (2026, 12):
        end_level = TRI_LAST[add_months(y, m, 11)][1]
        lump = 12 * SIP * end_level / TRI_FIRST[(y, m)][1]
        sip_val = sum(SIP * end_level / TRI_FIRST[add_months(y, m, k)][1] for k in range(12))
        sip_val += sum(SIP * ((1 + cash_rate / 12) ** k - 1) for k in range(12))
        out.append(((y, m), lump > sip_val))
        y, m = add_months(y, m, 1)
    return out


LUMP_LIST = _lump_list(0.0)
LUMP_LIST6 = _lump_list(0.06)
assert (len(LUMP_LIST), sum(w for _k, w in LUMP_LIST)) == LUMP_12M == (319, 223)
assert (len(LUMP_LIST6), sum(w for _k, w in LUMP_LIST6)) == LUMP_12M_CASH6 == (319, 195)
assert LUMP_LIST[0][0] == (1999, 7) and LUMP_LIST[-1][0] == (2026, 1)
S2E_HEAD = "LUMP SUM OR 12 MONTHLY SACKS?"
S2E_SUB = (f"{lakh_s(12 * SIP)} AT ONCE, OR {rs(SIP)} A MONTH FOR 12 MONTHS",
           "FIRST TRADING DAYS · BOTH VALUED AT MONTH 12'S LAST CLOSE")
S2E_NOTE = "EACH MARK = ONE 12-MONTH WINDOW, BY ITS START MONTH"
S2E_LEG = ("LUMP SUM AHEAD", "MONTHLY SACKS AHEAD")
S2E_COUNT = f"{LUMP_12M[1]} OF {LUMP_12M[0]}"                                        # "223 OF 319"
S2E_SHARE = f"≈ {round(LUMP_12M[1] / LUMP_12M[0] * 10)} IN 10 · COMPUTED"            # "≈ 7 IN 10 · COMPUTED"
S2E_COND = (f"ONLY IF ALL {lakh_s(12 * SIP)} IS READY ON DAY 1", "AND THE WAITING CASH EARNS NOTHING")
S2E_CASH6 = (f"IF IT EARNED 6% A YEAR: {LUMP_12M_CASH6[1]} OF {LUMP_12M_CASH6[0]} · "
             f"≈ {round(LUMP_12M_CASH6[1] / LUMP_12M_CASH6[0] * 100)}% · COMPUTED")
S2E_YEARS = [(y, str(y)) for y in (2000, 2005, 2010, 2015, 2020, 2025)]
S2E_MON = ("JAN", "DEC")
S2E_PAST, S2E_SRC = PAST, SRC_TRI                                                     # on every frame of 2E
assert S2E_SUB[0] == "₹1.2 LAKH AT ONCE, OR ₹10,000 A MONTH FOR 12 MONTHS" and S2E_COUNT == "223 OF 319"
assert S2E_SHARE == "≈ 7 IN 10 · COMPUTED" and S2E_CASH6 == "IF IT EARNED 6% A YEAR: 195 OF 319 · ≈ 61% · COMPUTED"
assert S2E_COND[0] == "ONLY IF ALL ₹1.2 LAKH IS READY ON DAY 1"
assert "waiting to be invested earns cash_rate" in lump_vs_sip_12m.__doc__ and round(LUMP_12M[1] / LUMP_12M[0] * 100) == 70

# ---- 2F (38-40): FINRA's words (RECREATION, 19 May 2026) and the flip side; NEXT: III
S2F_HEAD = "FINRA · AND A SALARY"
S2F_CARD_HEAD = "FINRA (US REGULATOR) · " + SRC_FINRA.split(" · ")[-1]                   # "... · 19 MAY 2026"
S2F_CARD = ["“… spreading out your investments gradually", "has lower risk but often produces lower returns",
            "than lump sum investing …”", "", "“… doesn't apply when your funds are coming", "from a defined contribution plan since",
            "you're investing the money as you earn it …”"]
_q2(" ".join(S2F_CARD[:3]).replace("“… ", "").replace(" …”", ""))
_q2(" ".join(S2F_CARD[4:]).replace("“… ", "").replace(" …”", ""))
S2F_CARD_FOOT = RECREATION + " · FINRA.ORG"
S2F_SALARY = ("PAY ARRIVES MONTH BY MONTH", "NO LUMP SUM IN HAND", "NOT A CHOICE AGAINST ONE")
S2F_MONTHS = C_MONTHS
S2F_NEXT = f"NEXT: {CHAPTERS[3][0]} · {CHAPTERS[3][1]}"                              # "NEXT: III · THE MATHS OF TIME"
assert S2F_NEXT == "NEXT: III · THE MATHS OF TIME" and S2F_CARD_HEAD == "FINRA (US REGULATOR) · 19 MAY 2026"

# ================================================================ CHAPTER III · THE MATHS OF TIME (lines 41-53), ILLUSTRATION
S3_PPL = 9.5                                                                         # world px per ₹1 lakh: ONE scale for every bin
# ---- 3A (41-42): AMFI's formula chalked; ten years = 120 sacks; a 10-year bin
S3A_HEAD = "THE CALCULATOR'S METHOD"
S3A_FORM = ("FV = P × ((1 + i)^n - 1) ÷ i × (1 + i)", "P = THE SUM PAID EACH MONTH", "i = YEARLY RATE ÷ 12",
            "n = NUMBER OF MONTHS", "PAID AT THE START OF EACH MONTH")
S3A_SRC = SRC_MFSH
S3A_SACKS = f"{12 * 10} SACKS · 10 YEARS"
S3A_VAL = lakh_s(GRID[(MAIN, 10)])                                                   # "₹20.7 LAKH"
S3A_IN = lakh_s(PUT_IN[10], 0) + " PUT IN"                                           # "₹12 LAKH PUT IN"
S3A_YRS = "10 YEARS"
S3A_TICKS = [(v, f"₹{v} LAKH") for v in (10, 20)]
assert "FV = P * (((1 + i)^n - 1) / i) * (1 + i)" in _DOC and "by dividing the yearly rate by 12" in _DOC
assert "payments at the start of each month, annual rate / 12" in _SRC_TEXT and 12 * 10 * SIP == PUT_IN[10]
assert S3A_VAL == "₹20.7 LAKH" and S3A_IN == "₹12 LAKH PUT IN"

# ---- 3B (43-45): 10 / 20 / 30 years on ONE scale; the 30-year bin runs off the top; the last ten years
S3B_HEAD = "10 · 20 · 30 YEARS"
S3B_SCALE = "ONE SCALE · FROM ₹0"
S3B_LEGEND = ("JUTE = MONEY PUT IN", "WHEAT = GROWTH")
S3B_BINS = [(y, f"{y} YEARS", (lakh_s(GRID[(MAIN, y)]) if GRID[(MAIN, y)] < CRORE else crore_s(GRID[(MAIN, y)])),
             lakh_s(PUT_IN[y], 0) + " IN") for y in (10, 20, 30)]
S3B_TICKS = [(50, "₹50 LAKH"), (100, "₹1 CRORE"), (150, "₹1.5 CRORE"), (200, "₹2 CRORE")]
S3B_X3 = f"{30 // 10}× THE YEARS"
S3B_X11 = f"{round(GRID[(MAIN, 30)] / GRID[(MAIN, 10)])}× THE MONEY"
S3B_X_SUB = (f"{crore_s(GRID[(MAIN, 30)])} ÷ {lakh_s(GRID[(MAIN, 10)])}", COMPUTED)
S3B_ADD = ("YEARS 21–30 ADD", "+" + crore_s(GRID[(MAIN, 30)] - GRID[(MAIN, 20)]),
           f"VS {lakh_s(GRID[(MAIN, 20)])} IN YEARS 1–20 · COMPUTED")
S3B_LEVEL = "AFTER 20 YEARS"
assert [b[2] for b in S3B_BINS] == ["₹20.7 LAKH", "₹76.6 LAKH", "₹2.28 CRORE"] and [b[3] for b in S3B_BINS] == [
    "₹12 LAKH IN", "₹24 LAKH IN", "₹36 LAKH IN"]
assert S3B_X3 == "3× THE YEARS" and S3B_X11 == "11× THE MONEY" and S3B_X3 + " · " + S3B_X11 == PAYOFF[3][1]
assert S3B_ADD[1] == "+₹1.51 CRORE" and GRID[(MAIN, 30)] - GRID[(MAIN, 20)] > GRID[(MAIN, 20)]
assert GRID[(MAIN, 30)] / LAKH > S3B_TICKS[-1][0]

# ---- 3C (46-48): start at 30 / 35 / 40, all stop at 60; catching up from 40
S3C_HEAD = "START LATER · ALL STOP AT 60"
S3C_ROWS = [(a, f"AGE {a}–60", f"{60 - a} YEARS", crore_s(late[a]) if late[a] >= CRORE else lakh_s(late[a]),
             lakh_s(SIP * 12 * (60 - a), 0) + " IN") for a in (30, 35, 40)]
S3C_CATCH = (f"{rs(round(catch_up_10))} A MONTH", "FROM 40 · COMPUTED", f"TO REACH {crore_s(late[30])} AT 60")
assert [r_[3] for r_ in S3C_ROWS] == ["₹2.28 CRORE", "₹1.34 CRORE", "₹76.6 LAKH"]
assert [r_[4] for r_ in S3C_ROWS] == ["₹36 LAKH IN", "₹30 LAKH IN", "₹24 LAKH IN"]
assert S3C_CATCH[0] == "₹29,768 A MONTH" and abs(fv(catch_up_10, MAIN, 20) - late[30]) < 1.0

# ---- 3D (49-50): a 5% step-up: one sack a year that grows 5% a row; the step-up bin beside the flat one
S3D_HEAD = "A RAISE EVERY YEAR"
S3D_PAY = [SIP * 1.05 ** k for k in range(20)]                                      # the monthly sum in years 1 ... 20
S3D_FIRST = f"YEAR 1: {rs(SIP)} A MONTH"
S3D_LAST = f"YEAR 20: {rs(round(STEP5[2]))} A MONTH"
S3D_NOTE = "ONE SACK PER YEAR · AREA = THAT YEAR'S MONTHLY SUM"
S3D_FLAT = ("FLAT ₹10,000", lakh_s(PUT_IN[20], 0) + " IN", lakh_s(GRID[(MAIN, 20)]))
S3D_STEP = ("+5% A YEAR", lakh_s(STEP5[1]) + " IN", crore_s(STEP5[0]))
S3D_YRS = "BOTH 20 YEARS"
S3D_TICKS = [(50, "₹50 LAKH"), (100, "₹1 CRORE")]
assert abs(S3D_PAY[-1] - STEP5[2]) < 1e-6 and S3D_LAST == "YEAR 20: ₹25,270 A MONTH" and len(S3D_PAY) == 20
assert S3D_FLAT[1:] == ("₹24 LAKH IN", "₹76.6 LAKH") and S3D_STEP[1:] == ("₹39.7 LAKH IN", "₹1.08 CRORE")
assert abs(sum(p * 12 for p in S3D_PAY) - STEP5[1]) < 1e-3

# ---- 3E (51-52): 8% and 12% as faint marks only (no figure for them); AMFI's disclaimer (RECREATION)
S3E_HEAD = "OTHER RATES, OTHER NUMBERS"
S3E_GHOST = [(r, f"{r * 100:.0f}%", GRID[(r, 20)] / LAKH) for r in (0.08, 0.12)]    # (rate, label, level in lakh: drawn only)
S3E_MAIN = ("20 YEARS · 10%", lakh_s(GRID[(MAIN, 20)]))
S3E_NOTE = "FAINT MARKS: 8% AND 12%, ALSO ASSUMED"
S3E_CARD_HEAD = "AMFI · MUTUAL FUNDS SAHI HAI · SIP CALCULATOR"
S3E_CARD = ["“Mutual Funds do not have a fixed rate of return", "and it is not possible to predict the rate of return.”",
            "", "“Please note that these calculators are for", "illustrations only and do not represent actual returns.”"]
_q2(" ".join(S3E_CARD[:2]).replace("“", "").replace("”", ""))
_q2(" ".join(S3E_CARD[3:]).replace("“", "").replace("”", ""))
S3E_CARD_FOOT = RECREATION + " · READ 31 DEC 2026"
assert [g[1] for g in S3E_GHOST] == ["8%", "12%"] and RATES == (0.08, 0.10, 0.12) and SRC_MFSH.startswith(S3E_CARD_HEAD)
assert S3E_GHOST[0][2] < GRID[(MAIN, 20)] / LAKH < S3E_GHOST[1][2]

# ---- 3F (53): the steady rate is an assumption; NEXT: IV
S3F_HEAD = "THE SAME 10%, EVERY YEAR?"
S3F_ROW = "ASSUMED: EVERY YEAR ALIKE"
S3F_REAL = "REAL YEARS: UP, DOWN, UNEVEN"
S3F_NEXT = f"NEXT: {CHAPTERS[4][0]} · {CHAPTERS[4][1]}"                              # "NEXT: IV · REAL HISTORY"
assert S3F_NEXT == "NEXT: IV · REAL HISTORY" and MAIN == 0.10
