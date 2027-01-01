# ======================================================================================================================
# ============================== THE STAGE-3 BLOCK (chapters IV and V, 1 Jan 2027 UTC): every on-screen string of IV-V ====
# Built ONLY from the MODEL BLOCK, the FILM BLOCK and the STAGE-2 BLOCK above (no new research). Every string that carries a
# figure is computed here and asserted; chapters/ch04.py and ch05.py read them as F.NAME. Plotted points come from the embedded
# data only (TRI_LAST month-end closes, TRI_DAYS, W10 / WIN[5] windows, S2008_PATH, the SEBI tables) or from the model's own
# sip_window() (S4D_POT: the worst window's saver valued one month earlier, COMPUTED).
# ======================================================================================================================

def _split2(s):
    """a long ' · ' label in two lines (the join is asserted by the caller)"""
    p = s.split(" · ")
    k = (len(p) + 1) // 2
    return " · ".join(p[:k]), " · ".join(p[k:])


def _lvl(v):
    """an index level as the chart labels it: '17,349'"""
    return grp(round(v))


PAST_A, PAST_B = _split2(PAST)                                                       # on every real-window frame (two lines)
assert PAST_A + " · " + PAST_B == PAST and PAST_A == "PAST · INDEX, NOT A FUND" and PAST_B == "BEFORE COSTS AND TAX · COMPUTED"
MINUS = "−"                                                                           # U+2212 (all the film's fonts have it)


def _pct_s(x, d=1, plus=False):
    """'−2.8%' / '+31%' from a fraction (a true minus sign)"""
    s = f"{abs(x) * 100:.{d}f}%"
    return (MINUS if x < 0 else ("+" if plus else "")) + s


# ================================================================ CHAPTER IV · REAL HISTORY (lines 54-66), PAST on every frame
# ---- 4A (54-56): all 211 ten-year windows as grain tokens in 1-point bins (true scale), none lost, the median, the 5 under 8%
S4A_HEAD = "ALL TEN-YEAR WINDOWS"
S4A_SUB = f"STARTS {my(W10[0]['start'])} – {my(W10[-1]['start'])} · 120 MONTHS EACH"
S4A_COUNT = grp(len(W10))                                                            # "211"
S4A_COUNT_SUB = "WINDOWS · TO DEC 2026"
S4A_BINS = (0, 24)                                                                    # the axis: 0% .. 24% (bins 0 .. 23)
S4A_TOKENS = [(int(r["xirr"] * 100), r["xirr"] < 0.08) for r in W10]                  # in start order: (1-point bin, under 8%)
S4A_TICKS = [(v, f"{v}%") for v in range(0, 25, 4)]
S4A_AXIS = "XIRR A YEAR · 1-POINT BINS · ONE GRAIN = ONE WINDOW"
S4A_NONE = ("NONE LOST", "NO WINDOW BELOW 0%")
S4A_MEDIAN = f"MEDIAN {pct(MEDIAN10)}"                                                # "MEDIAN 13.5%"
S4A_LOW = f"{STATS[10]['below_8']} UNDER 8%"                                          # "5 UNDER 8%"
_low10 = sorted((r for r in W10 if r["xirr"] < 0.08), key=lambda r: r["end"])
_low20 = [r for r in _low10 if (r["end"].year, r["end"].month) >= (2020, 3)]
S4A_DATES_HEAD = f"{len(_low20)} OF THE {len(_low10)} END {_MON[_low20[0]['end'].month - 1]}–{_MON[_low20[-1]['end'].month - 1]} 2020"
S4A_DATES = [f"{my(r['start'])} – {my(r['end'])}" for r in _low20]
S4A_DATES_5TH = "THE 5TH: " + [f"{my(r['start'])} – {my(r['end'])}" for r in _low10 if r not in _low20][0]
S4A_BEST = f"{my(BEST10['start'])} – {my(BEST10['end'])}"                              # the best token, ringed (1A's callback)
assert len(S4A_TOKENS) == 211 and sum(f for _b, f in S4A_TOKENS) == 5 and min(b for b, _f in S4A_TOKENS) >= 0
assert max(b for b, _f in S4A_TOKENS) == 23 == int(BEST10["xirr"] * 100) and min(b for b, _f in S4A_TOKENS) == 4
assert all(HIST10[b] == sum(1 for bb, _f in S4A_TOKENS if bb == b) for b in HIST10)   # the tokens ARE the histogram
assert S4A_SUB == "STARTS JUL 1999 – JAN 2017 · 120 MONTHS EACH" and W10[-1]["end"] == date(2026, 12, 31)
assert S4A_COUNT == "211" and S4A_MEDIAN == "MEDIAN 13.5%" and S4A_LOW == "5 UNDER 8%" and STATS[10]["negative"] == 0
assert 13 <= MEDIAN10 * 100 < 14                                                      # the median sits in the 13% bin
assert S4A_DATES_HEAD == "4 OF THE 5 END MAR–JUN 2020" and S4A_DATES[0] == "APR 2010 – MAR 2020"
assert S4A_DATES_5TH == "THE 5TH: MAR 2006 – FEB 2016" and S4A_BEST == "OCT 2000 – SEP 2010"

# ---- 4B (57): the best window: the index's month-end closes, Jan 2000 - Sep 2010 (the fall before it pale), the window lit
S4B_HEAD = "THE BEST OF 211"
S4B_WIN = S4A_BEST
S4B_XIRR = "XIRR " + pct(BEST10["xirr"]) + " A YEAR"                                   # "XIRR 23.2% A YEAR" (as 1A)
S4B_VAL = (f"{lakh_s(BEST10['invested'], 0)} IN", lakh_s(BEST10["value"]))           # "₹12 LAKH IN", "₹40.8 LAKH" (1A)
S4B_PATH = [(ym, TRI_LAST[ym][0], TRI_LAST[ym][1]) for ym in sorted(TRI_LAST) if (2000, 1) <= ym <= (2010, 9)]
S4B_PRE = sum(1 for ym, _d, _v in S4B_PATH if ym < (2000, 10))                        # points before the window (pale)
S4B_PRE_NOTE = "BEFORE IT: A FALL"
S4B_AXIS = "NIFTY 50 TRI · MONTH-END CLOSES · A POINT A MONTH"
S4B_TICKS = [(v, grp(v)) for v in (2000, 4000, 6000, 8000)]
S4B_YEARS = [(y, str(y)) for y in (2000, 2002, 2004, 2006, 2008, 2010)]
S4B_ENDS = (f"{dmy(BEST10['start'])}: {_lvl(TRI_FIRST[(2000, 10)][1])}", f"{dmy(BEST10['end'])}: {_lvl(TRI_LAST[(2010, 9)][1])}")
S4B_SLATE_HEAD = "ONE GRAIN OF 211 · RINGED"
assert len(S4B_PATH) == 129 and S4B_PRE == 9 and S4B_PATH[-1][1] == BEST10["end"] and S4B_XIRR == "XIRR 23.2% A YEAR"
assert S4B_VAL == ("₹12 LAKH IN", "₹40.8 LAKH") and max(v for _y, _d, v in S4B_PATH) < 8000
assert TRI_LAST[(2000, 2)][1] == max(v for ym, _d, v in S4B_PATH if ym < (2000, 10))   # the pre-window high (Feb 2000)
assert S4B_PATH[S4B_PRE - 1][2] < TRI_LAST[(2000, 2)][1]                                # ... falling into the start ("after a fall")
assert S4B_ENDS == ("3 OCT 2000: 1,374", "30 SEP 2010: 7,555")

# ---- 4C (58-59): the 2008 ride: 24 month-end bins, value vs money put in (S2008_PATH, the model's own method)
S4C_HEAD = "STARTED JAN 2008 · 24 MONTH-ENDS"
S4C_PATH = list(S2008_PATH)                                                           # (month-end, put in, value)
S4C_TOP = 340_000                                                                     # the bins' inner top (₹)
S4C_TICKS = [(v * LAKH, f"₹{v} LAKH") for v in (1, 2, 3)]
S4C_FALL = (f"THE INDEX, {dmy(CRASH_2008['peak'])[:-5]} → {dmy(CRASH_2008['low'])}", f"{_pct_s(fall_2008)} PEAK TO LOW · COMPUTED")
S4C_TEN = (f"{lakh_s(S2008_10M['invested'], 0)} PUT IN", "≈ " + rs(round(S2008_10M["value"], -3)),
           f"AFTER {S2008_10M['months']} INSTALMENTS · {dmy(S2008_10M['end'])}")
S4C_24 = (f"{lakh_s(S2008_24M['invested'])} IN → {lakh_s(S2008_24M['value'], 2)}",
          _pct_s(S2008_24M["value"] / S2008_24M["invested"] - 1, 0, plus=True), f"{dmy(S2008_24M['end'])} · 24 INSTALMENTS")
S4C_10Y = (f"TEN YEARS · {my(S2008_10Y['start'])} – {my(S2008_10Y['end'])}", "XIRR " + pct(S2008_10Y["xirr"]) + " A YEAR",
           f"{lakh_s(S2008_10Y['invested'], 0)} IN → {lakh_s(S2008_10Y['value'])}")
S4C_MON = S2D_MON
S4C_NOTE = "ONE BIN PER MONTH-END · JUTE = PUT IN · HATCHED = BELOW IT · WHEAT = ABOVE IT"
assert len(S4C_PATH) == 24 and all(p[1] == SIP * (k + 1) for k, p in enumerate(S4C_PATH)) and max(p[2] for p in S4C_PATH) < S4C_TOP
assert S4C_PATH[9] == (date(2008, 10, 31), LAKH, round(S2008_10M["value"])) and S4C_PATH[23][2] == round(S2008_24M["value"])
assert S4C_FALL == ("THE INDEX, 8 JAN → 27 OCT 2008", "−59.5% PEAK TO LOW · COMPUTED")
assert S4C_TEN == ("₹1 LAKH PUT IN", "≈ ₹62,000", "AFTER 10 INSTALMENTS · 31 OCT 2008")
assert S4C_24 == ("₹2.4 LAKH IN → ₹3.15 LAKH", "+31%", "31 DEC 2009 · 24 INSTALMENTS")
assert S4C_10Y == ("TEN YEARS · JAN 2008 – DEC 2017", "XIRR 12.7% A YEAR", "₹12 LAKH IN → ₹23.3 LAKH")

# ---- 4D (60-63): the worst window: the index's month-end closes Apr 2010 - Mar 2020 with the two crash days; the saver's pot
# one month before the end (COMPUTED with the model's own sip_window) and at the end; 4.6% vs CPI; ANSWER A
S4D_HEAD = "THE WORST OF 211"
S4D_WIN = f"{my(WORST10['start'])} – {my(WORST10['end'])}"                            # "APR 2010 – MAR 2020"
S4D_PATH = sorted([(TRI_LAST[ym][0], TRI_LAST[ym][1]) for ym in TRI_LAST if (2010, 4) <= ym <= (2020, 3)]
                  + [(CRASH_2020["peak"], TRI_DAYS[CRASH_2020["peak"]]), (CRASH_2020["low"], TRI_DAYS[CRASH_2020["low"]])])
S4D_AXIS = "NIFTY 50 TRI · MONTH-END CLOSES + THE TWO CRASH DAYS"
S4D_TICKS = [(v, grp(v)) for v in (5000, 10000, 15000)]
S4D_YEARS = [(y, str(y)) for y in (2011, 2014, 2017, 2020)]
S4D_DAYS = ((dmy(CRASH_2020["peak"]), _lvl(TRI_DAYS[CRASH_2020["peak"]])),
            (dmy(CRASH_2020["low"]), _lvl(TRI_DAYS[CRASH_2020["low"]])))
S4D_FALL = _pct_s(fall_2020, 0)                                                       # "−38%"
S4D_W119 = sip_window(2010, 4, 119)                                                   # the same saver, valued on 28 Feb 2020
S4D_POT_TOP = 22.0                                                                    # lakh, the pot's inner top
S4D_POT = ((f"{dmy(S4D_W119['end'])} · {S4D_W119['months']} SACKS", lakh_s(S4D_W119["value"]), "XIRR " + pct(S4D_W119["xirr"])),
           (f"{dmy(WORST10['end'])} · {WORST10['months']} SACKS", lakh_s(WORST10["value"]), "XIRR " + pct(WORST10["xirr"])))
S4D_POT_HEAD = "THE SAVER'S POT"
S4D_POT_NOTE = ("VALUE = UNITS × THAT DAY'S CLOSE", COMPUTED)
S4D_PUT = f"PUT IN: {lakh_s(WORST10['invested'], 0)}"
S4D_CPI = ("XIRR " + pct(WORST10["xirr"]) + " A YEAR · THE SAVER · NOMINAL", "CPI ≈ " + pct(infl_2011_2020) + " A YEAR · PRICES")
S4D_CPI_SRC = _split2(SRC_CPI)
S4D_A = ("A · ANSWERED", LOOPS["A"][1] + " " + LOOPS["A"][2], f"NO: SAME {rs(SIP)} · SAME INDEX",
         f"MARCH 2020: {lakh_s(S4D_W119['value'])[:-5]} → {lakh_s(WORST10['value'])}", "THE DATES DECIDED")
assert S4D_WIN == "APR 2010 – MAR 2020" and len(S4D_PATH) == 122 and S4D_PATH[-1] == (date(2020, 3, 31), TRI_LAST[(2020, 3)][1])
assert [d for d, _v in S4D_PATH] == sorted(d for d, _v in S4D_PATH) and max(v for _d, v in S4D_PATH) == TRI_DAYS[date(2020, 1, 14)]
assert min(v for d_, v in S4D_PATH if d_ >= date(2020, 1, 1)) == TRI_DAYS[date(2020, 3, 23)]
assert S4D_DAYS == (("14 JAN 2020", "17,349"), ("23 MAR 2020", "10,710")) and S4D_FALL == "−38%"
assert S4D_W119["end"] == date(2020, 2, 28) and S4D_W119["invested"] == 11.9 * LAKH and S4D_W119["start"] == WORST10["start"]
assert S4D_POT == (("28 FEB 2020 · 119 SACKS", "₹19.7 LAKH", "XIRR 9.8%"), ("31 MAR 2020 · 120 SACKS", "₹15.2 LAKH", "XIRR 4.6%"))
assert S4D_W119["value"] / LAKH < S4D_POT_TOP and S4D_PUT == "PUT IN: ₹12 LAKH"
assert S4D_CPI == ("XIRR 4.6% A YEAR · THE SAVER · NOMINAL", "CPI ≈ 5.9% A YEAR · PRICES") and WORST10["xirr"] < infl_2011_2020
assert " · ".join(S4D_CPI_SRC) == SRC_CPI
assert S4D_A[1] == "THE LATER START: A MISTAKE?" and S4D_A[3] == "MARCH 2020: ₹19.7 → ₹15.2 LAKH"

# ---- 4E (64): twelve more sacks lift the pot (S2020_PLUS12: Apr 2010 - Mar 2021)
S4E_HEAD = "12 MORE SACKS"
S4E_SUB = f"{my(S2020_PLUS12['start'])} – {my(S2020_PLUS12['end'])} · {S2020_PLUS12['months']} MONTHS"
S4E_MONTHS = tuple(_MON[add_months(2020, 4, k)[1] - 1] for k in range(12))
S4E_YEARS = ("2020", "2021")
S4E_RANGE = f"{my(date(2020, 4, 1))} – {my(S2020_PLUS12['end'])}"                         # the twelve more sacks
assert S4E_RANGE == "APR 2020 – MAR 2021" and S2020_PLUS12["months"] - WORST10["months"] == 12
S4E_FROM = f"{dmy(WORST10['end'])}: {lakh_s(WORST10['value'])}"
S4E_VAL = lakh_s(S2020_PLUS12["value"])                                               # "₹27.8 LAKH"
S4E_IN = f"PUT IN: {lakh_s(S2020_PLUS12['invested'])}"                                # "PUT IN: ₹13.2 LAKH"
S4E_XIRR = "XIRR " + pct(S2020_PLUS12["xirr"]) + " A YEAR"                             # "XIRR 12.9% A YEAR"
S4E_DATE = dmy(S2020_PLUS12["end"])                                                   # "31 MAR 2021"
assert S4E_SUB == "APR 2010 – MAR 2021 · 132 MONTHS" and S4E_MONTHS[0] == "APR" and S4E_MONTHS[-1] == "MAR"
assert S4E_FROM == "31 MAR 2020: ₹15.2 LAKH" and S4E_VAL == "₹27.8 LAKH" and S4E_IN == "PUT IN: ₹13.2 LAKH"
assert S4E_XIRR == "XIRR 12.9% A YEAR" and S4E_DATE == "31 MAR 2021" and S2020_PLUS12["value"] / LAKH < 30

# ---- 4F (65-66): every five-year window by start month (271 bars), the one that lost; NEXT: V
S4F_HEAD = "ALL FIVE-YEAR WINDOWS"
S4F_SUB = f"{len(WIN[5])} OF THEM · ONE BAR PER START MONTH · {my(WIN[5][0]['start'])} – {my(WIN[5][-1]['start'])}"
S4F_BARS = [r["xirr"] for r in WIN[5]]
S4F_LOST = [k for k, r in enumerate(WIN[5]) if r["xirr"] < 0]
S4F_TICKS = [(v, f"{v}%") for v in (0, 10, 20, 30, 40)]
S4F_YEARS = [(k, str(r["start"].year)) for k, r in enumerate(WIN[5]) if r["start"].month == 1 and r["start"].year % 5 == 0]
S4F_ONE = (f"1 OF {len(WIN[5])} BELOW 0%", f"{my(WORST[5]['start'])} – {my(WORST[5]['end'])}", _pct_s(WORST[5]["xirr"]) + " A YEAR",
           f"{lakh_s(WORST[5]['invested'], 0)} IN → {lakh_s(WORST[5]['value'], 2)}")
S4F_AXIS = "XIRR A YEAR"
S4F_NEXT = f"NEXT: {CHAPTERS[5][0]} · {CHAPTERS[5][1]}"                              # "NEXT: V · COSTS AND TAX"
assert len(S4F_BARS) == 271 and S4F_LOST == [WIN[5].index(WORST[5])] and max(S4F_BARS) < 0.50 and min(S4F_BARS) > -0.05
assert S4F_SUB == "271 OF THEM · ONE BAR PER START MONTH · JUL 1999 – JAN 2022" and [y for _k, y in S4F_YEARS] == ["2000", "2005", "2010", "2015", "2020"]
assert S4F_ONE == ("1 OF 271 BELOW 0%", "APR 2015 – MAR 2020", "−2.8% A YEAR", "₹6 LAKH IN → ₹5.58 LAKH")
assert WORST[5]["end"] == WORST10["end"] and S4F_NEXT == "NEXT: V · COSTS AND TAX"

# ================================================================ CHAPTER V · COSTS AND TAX (lines 67-77)
# ---- 5A (67-69): the BER staircase (2026) beside the 2018 TER caps, MAXIMUMS; the extras on top; the exit-load cap
S5A_HEAD = "THE COST CAPS · EQUITY FUNDS"
S5A_SRC = _split2(SRC_REGS)
S5A_MAX = "THESE ARE MAXIMUMS"
S5A_BER = "BER = BASE EXPENSE RATIO · % OF DAILY NET ASSETS A YEAR"
_ramp_new = [round(BER_EQUITY_2026[4][1] - 0.05 * k, 2) for k in range(1, 9)]        # the "next 40,000" slab: 0.05 lower for
_ramp_old = [round(TER_EQUITY_2018[4][1] - 0.05 * k, 2) for k in range(1, 9)]        # every ₹5,000 crore (8 parts of 5,000)
S5A_STEPS = [(("FIRST", f"₹{grp(BER_EQUITY_2026[0][0])}"), BER_EQUITY_2026[0][1], TER_EQUITY_2018[0][1])] + [
    (("NEXT", f"₹{grp(b)}"), n, o) for (b, n), (_b, o) in zip(BER_EQUITY_2026[1:5], TER_EQUITY_2018[1:5])]
S5A_RAMP = (("NEXT ₹40,000:", f"{MINUS}0.05 PER ₹5,000", f"{_ramp_new[0]:.2f}% → {_ramp_new[-1]:.2f}%"), _ramp_new, _ramp_old)
S5A_LAST = (("ABOVE", "₹50,000"), BER_EQUITY_2026[-1][1], TER_EQUITY_2018[-1][1])
S5A_UNIT = "SLABS IN ₹ CRORE OF A SCHEME'S ASSETS · WIDTHS NOT TO SCALE"
S5A_VAL = lambda v: f"{v:.2f}%"                                                       # noqa: E731  "2.10%"
S5A_OLD = ("DASHED: THE 2018 CAPS (TER)", "NOT QUITE THE SAME MEASURE", "TIMBER: THE 2026 CAPS (BER)")
S5A_TOP = ("ON TOP OF THE CAP:", f"+ BROKERAGE, UP TO {BROKERAGE_CAP_CASH['2026 rules']:.2f}%", "OF TRADE VALUE",
           "+ TRANSACTION COSTS", "+ STATUTORY LEVIES", f"EXIT LOAD: AT MOST {EXIT_LOAD_CAP['2026 rules']:.0f}% OF NAV")
S5A_TICKS = [(v, f"{v:.1f}%") for v in (0.5, 1.0, 1.5, 2.0)]
assert S5A_SRC == ("SEBI (MUTUAL FUNDS) REGULATIONS, 2026", "IN FORCE 1 APR 2026") and " · ".join(S5A_SRC) == SRC_REGS
assert [s[1] for s in S5A_STEPS] == [2.10, 1.90, 1.60, 1.50, 1.40] and [s[2] for s in S5A_STEPS] == [2.25, 2.00, 1.75, 1.60, 1.50]
assert [s[0][1] for s in S5A_STEPS] == ["₹500", "₹250", "₹1,250", "₹3,000", "₹5,000"] and S5A_RAMP[0][2] == "1.35% → 1.00%"
assert _ramp_new[-1] - 0.05 == BER_EQUITY_2026[-1][1] and round(_ramp_old[-1] - 0.05, 2) == TER_EQUITY_2018[-1][1]
assert sum(b for b, _ in BER_EQUITY_2026[:5]) == 10_000 and 10_000 + 8 * 5_000 == 50_000           # the ramp ends at ₹50,000 cr
assert S5A_LAST[1:] == (0.95, 1.05) and S5A_VAL(2.1) == "2.10%" and S5A_VAL(0.95) == "0.95%"
assert S5A_TOP[1] == "+ BROKERAGE, UP TO 0.06%" and S5A_TOP[5] == "EXIT LOAD: AT MOST 3% OF NAV"
assert "transaction cost" in _DOC and "statutory levy" in _DOC and "three per cent of the Net Asset Value" in _DOC

# ---- 5B (70-71): direct vs regular, SEBI's FY 2021-22 table: 8 fund-size bands, total TER, the gap = about one point
S5B_HEAD = "DIRECT VS REGULAR"
S5B_SRC = SRC_DVR
S5B_SUB = ("OPEN-ENDED EQUITY SCHEMES · TOTAL TER", "WEIGHTED AVERAGES BY FUND SIZE")


def _band(k):
    k = k.replace(" cr", "")
    if k.startswith("up to "):
        return ("UP TO", k[6:])
    if k.startswith("over "):
        return ("OVER", k[5:])
    a, b = k.split("-")
    return (f"{a}–", b)


S5B_BANDS = [(_band(k), v[2], v[4], round(v[4] - v[2], 2)) for k, v in DIRECT_VS_REGULAR_FY22.items()]
S5B_GAPS = lambda g: f"+{g:.2f}"                                                      # noqa: E731
S5B_KEY = f"≈ {min(gaps_total.values()):.1f}–{max(gaps_total.values()):.1f} POINTS A YEAR"
S5B_DIRECT = "DIRECT PLANS: NO COMMISSION"
S5B_NOTE = ("SEBI: THE BASE-COST GAP", "= DISTRIBUTION COMMISSION")
S5B_SERVICE = "A DISTRIBUTOR'S SERVICE HAS VALUE TO SOME"
S5B_LEG = ("DIRECT", "REGULAR", "THE GAP")
S5B_AXIS = "FUND SIZE IN ₹ CRORE"
S5B_TICKS = [(v, f"{v}%") for v in (1, 2, 3)]
assert len(S5B_BANDS) == 8 and S5B_BANDS[0][0] == ("UP TO", "500") and S5B_BANDS[-1][0] == ("OVER", "20,000")
assert S5B_BANDS[2][0] == ("751–", "2,000") and [b[3] for b in S5B_BANDS] == list(gaps_total.values())
assert S5B_KEY == "≈ 0.9–1.1 POINTS A YEAR" and max(b[2] for b in S5B_BANDS) < 3.0
assert "distribution commission charged to regular plans" in _DOC and "a distributor's service has value to some investors" in _SRC_TEXT

# ---- 5C (72-73): the one-point gap: ILLUSTRATION 10% vs 9%, and the REAL Jan 2007 - Dec 2026 path minus 1% vs 2%; ANSWER C
S5C_HEAD = "THE ONE-POINT GAP"
S5C_SUB = f"20 YEARS OF {rs(SIP)} A MONTH"
S5C_ILLUS = ("ILLUSTRATION · ASSUMED 10% AND 9% A YEAR", "NOT A FORECAST · AMFI CALCULATOR METHOD")
S5C_IN = f"{lakh_s(PUT_IN[20], 0)} IN"                                                # "₹24 LAKH IN"
S5C_ILL = (("10% A YEAR", lakh_s(cost_hi)), ("9% A YEAR", lakh_s(cost_lo)))
S5C_ILL_GAP = (lakh_s(cost_gap), COMPUTED)
S5C_REAL_HEAD = ("REAL INDEX PATH", f"{my(LATEST20['start'])} – {my(LATEST20['end'])}")
S5C_REAL = (("1% A YEAR", lakh_s(REAL20_DRAG1["value"])), ("2% A YEAR", lakh_s(REAL20_DRAG2["value"])))
S5C_LEAK = "COST TAKEN EACH YEAR"
S5C_UNTOUCHED = f"UNTOUCHED: {lakh_s(LATEST20['value'])}"
S5C_GAP = lakh_s(real_cost_gap)                                                       # "₹9.7 LAKH"
S5C_C = ("C · ANSWERED", LOOPS["C"][1] + " " + LOOPS["C"][2], "1 POINT A YEAR, 20 YEARS",
         f"≈ {lakh_s(real_cost_gap)} LESS, REAL INDEX PATH", f"≈ {round(real_cost_gap / REAL20_DRAG1['value'] * 100)}% OF THE POT")
S5C_TOP = 96.0                                                                        # lakh, the bins' inner top
assert " · ".join(S5C_ILLUS) == ILLUS.replace("10% A YEAR", "10% AND 9% A YEAR") and PUT_IN[20] == 24 * LAKH
assert S5C_ILL == (("10% A YEAR", "₹76.6 LAKH"), ("9% A YEAR", "₹67.3 LAKH")) and S5C_ILL_GAP == ("₹9.3 LAKH", "COMPUTED")
assert S5C_REAL_HEAD[1] == "JAN 2007 – DEC 2026" and LATEST20["invested"] == 24 * LAKH == REAL20_DRAG1["invested"]
assert S5C_REAL == (("1% A YEAR", "₹78.3 LAKH"), ("2% A YEAR", "₹68.6 LAKH")) and S5C_UNTOUCHED == "UNTOUCHED: ₹89.5 LAKH"
assert S5C_GAP == "₹9.7 LAKH" and S5C_C[1] == "A COST THAT COMPOUNDS" and S5C_C[4] == "≈ 12% OF THE POT"
assert LATEST20["value"] / LAKH < S5C_TOP and cost_hi / LAKH < S5C_TOP

# ---- 5D (74-75): the tax slate, chalked line by line (equity-oriented funds; dated; the two rules; an ILLUSTRATION)
S5D_HEAD = "TAX ON GAINS · EQUITY-ORIENTED FUNDS"
S5D_SUB = f"{TAX_EQUITY_MF['equity_share_min']}%+ IN LISTED INDIAN SHARES"
S5D_SINCE = f"RATES SINCE {dmy(TAX_EQUITY_MF['from_date'])}"                          # "RATES SINCE 23 JUL 2024"
S5D_LAW = "THE LAW AS IT STOOD IN DEC 2026"
S5D_SHORT = f"≤ {TAX_EQUITY_MF['long_term_after_months']} MONTHS: {TAX_EQUITY_MF['stcg_rate']:.0f}%"
S5D_LONG = (f"LONGER: {TAX_EQUITY_MF['ltcg_rate']:.1f}%", f"ABOVE {lakh_s(TAX_EQUITY_MF['ltcg_exempt'], 2)} OF GAINS A YEAR")
S5D_SRC = _split2(SRC_TAX)
S5D_BUDGET = "A UNION BUDGET CAN CHANGE THE TAX"
S5D_EX = ("ILLUSTRATION", f"{lakh_s(ltcg_example_gain, 0)} LONG-TERM GAIN", "IN ONE YEAR",
          f"{lakh_s(ltcg_example_gain - TAX_EQUITY_MF['ltcg_exempt'], 2)} × {TAX_EQUITY_MF['ltcg_rate']:.1f}%",
          f"= {rs(ltcg_example_tax)}", "BEFORE SURCHARGE AND CESS")
assert S5D_SUB == "65%+ IN LISTED INDIAN SHARES" and S5D_SINCE == "RATES SINCE 23 JUL 2024" and S5D_SHORT == "≤ 12 MONTHS: 20%"
assert S5D_LONG == ("LONGER: 12.5%", "ABOVE ₹1.25 LAKH OF GAINS A YEAR") and " · ".join(S5D_SRC) == SRC_TAX
assert S5D_SRC == ("TAX LAW IN FORCE DEC 2026 · RATES SINCE 23 JUL 2024", "BEFORE SURCHARGE AND CESS")
assert S5D_EX[1:5] == ("₹3 LAKH LONG-TERM GAIN", "IN ONE YEAR", "₹1.75 LAKH × 12.5%", "= ₹21,875") and ltcg_example_tax == 21_875

# ---- 5E (76): the old caps struck, the new chalked; tax can change too
S5E_HEAD = "RULES CHANGE"
S5E_COLS = ("2018", "2026")
S5E_ROWS = [(s[0][0] + " " + s[0][1] + " CR", S5A_VAL(s[2]), S5A_VAL(s[1])) for s in S5A_STEPS] + [
    ("NEXT ₹40,000 CR", f"{S5A_VAL(_ramp_old[0])}–{S5A_VAL(_ramp_old[-1])}", f"{S5A_VAL(_ramp_new[0])}–{S5A_VAL(_ramp_new[-1])}"),
    (S5A_LAST[0][0] + " " + S5A_LAST[0][1] + " CR", S5A_VAL(S5A_LAST[2]), S5A_VAL(S5A_LAST[1]))]
S5E_CUT = f"CAPS CUT · {dmy(MF_REGS_2026['in_force'])}"                              # "CAPS CUT · 1 APR 2026"
S5E_OLD_NOTE = ("STRUCK: THE 2018 TER CAPS, AS LISTED BY SEBI, 18 MAY 2023", "CHALKED: THE 2026 BER CAPS · IN FORCE 1 APR 2026")
S5E_RAMP = f"NEXT ₹40,000 CR: {MINUS}0.05 STEPS, AS BEFORE"
S5E_TAX = ("TAX:", S5D_SHORT, S5D_LONG[0] + " " + S5D_LONG[1])
S5E_BUDGET = "ANY UNION BUDGET MAY REWRITE IT"
S5E_TAX_HEAD = "THE TAX, DATED"
assert len(S5E_ROWS) == 7 and S5E_ROWS[0] == ("FIRST ₹500 CR", "2.25%", "2.10%") and S5E_ROWS[-1] == ("ABOVE ₹50,000 CR", "1.05%", "0.95%")
assert S5E_ROWS[5] == ("NEXT ₹40,000 CR", "1.45%–1.10%", "1.35%–1.00%") and S5E_CUT == "CAPS CUT · 1 APR 2026"
assert "May 18, 2023" in _DOC and S5E_OLD_NOTE[1].endswith(S5A_SRC[1])

# ---- 5F (77): what can be worked out; NEXT: VI
S5F_HEAD = "COUNTED SO FAR"
S5F_ROWS = ("THE MATHS", "THE COSTS", "THE TAX")
S5F_LAST = "AND THE SAVER?"
S5F_NEXT = f"NEXT: {CHAPTERS[6][0]} · {CHAPTERS[6][1]}"                              # "NEXT: VI · STAYING POWER"
assert S5F_NEXT == "NEXT: VI · STAYING POWER"
