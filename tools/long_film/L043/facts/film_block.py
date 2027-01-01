# ======================================================================================================================
# ============================== THE FILM BLOCK (stage 1, 1 Jan 2027 UTC): everything the film shows or says ===========
# Built ONLY from the MODEL BLOCK above (no new research). Every string that carries a figure is computed and asserted
# here; chapters read them as F.NAME. Later stages add their own blocks below this one (above the "later stages" line).
# ======================================================================================================================

_DOC = " ".join(__doc__.split())          # the docstring with its line breaks closed up (quotes span lines)
_SRC_TEXT = " ".join((CARE + LEFT_OUT + STORY + PHOTOS).split())
AIR_DATE = date(2027, 2, 12)             # Fri 12 Feb 2027, 23:30 IST (= 18:00 UTC)


def grp(n):
    """Indian digit grouping: 1947452 -> '19,47,452'; 31965 -> '31,965'"""
    s = str(int(round(n)))
    neg = s.startswith("-")
    s = s.lstrip("-")
    if len(s) <= 3:
        out = s
    else:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        out = ",".join(parts + [tail])
    return ("-" if neg else "") + out


def rs(n):
    """'₹31,965' (Indian grouping)"""
    return "₹" + grp(n)


def lakh_s(n, d=1):
    """'₹40.8 LAKH' from rupees"""
    return f"₹{n / LAKH:.{d}f} LAKH"


def crore_s(n, d=2):
    """'₹2.28 CRORE' from rupees"""
    return f"₹{n / CRORE:.{d}f} CRORE"


def pct(x, d=1):
    """'23.2%' from a fraction"""
    return f"{x * 100:.{d}f}%"


_MON = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
_DAY = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]


def dmy(d, day=False):
    """'10 DEC 2026' (day=True: 'THU 10 DEC 2026')"""
    s = f"{d.day} {_MON[d.month - 1]} {d.year}"
    return (_DAY[d.weekday()] + " " + s) if day else s


def my(d):
    """'OCT 2000'"""
    return f"{_MON[d.month - 1]} {d.year}"


assert grp(1_947_452) == "19,47,452" and grp(31_965) == "31,965" and grp(453) == "453" and rs(3_200) == "₹3,200"
assert lakh_s(BEST10["value"]) == "₹40.8 LAKH" and lakh_s(WORST10["value"]) == "₹15.2 LAKH" and crore_s(GRID[(MAIN, 30)]) == "₹2.28 CRORE"
assert pct(BEST10["xirr"]) == "23.2%" and pct(WORST10["xirr"]) == "4.6%"
assert dmy(AMFI_RELEASE_NOV_2026, True) == "THU 10 DEC 2026" and dmy(AIR_DATE, True) == "FRI 12 FEB 2027"
assert my(BEST10["start"]) == "OCT 2000" and my(BEST10["end"]) == "SEP 2010" and my(WORST10["start"]) == "APR 2010"
assert my(WORST10["end"]) == "MAR 2020"

# ---------------------------------------------------------------- honesty labels (on screen)
EDUCATION = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
COMPUTED = "COMPUTED"
RECREATION = "RECREATION · REAL WORDS"
PAST = "PAST · INDEX, NOT A FUND · BEFORE COSTS AND TAX · COMPUTED"                 # every real-window frame
CONV = "₹10,000 ON THE FIRST TRADING DAY OF EACH MONTH · VALUED AT THE LAST CLOSE · XIRR"   # the conventions, once
ILLUS = "ILLUSTRATION · ASSUMED 10% A YEAR · NOT A FORECAST · AMFI CALCULATOR METHOD"
ILLUS_NAV = "ILLUSTRATION · MADE-UP PRICES"
assert "Rs 10,000 on the first trading day of each month" in _SRC_TEXT and "value at the last close" in _SRC_TEXT
assert MAIN == 0.10 and "payments at the start of each month, annual rate / 12" in _SRC_TEXT

# ---------------------------------------------------------------- the dated "today" labels (THE DATE RULE)
SRC_AMFI = f"AMFI · NOVEMBER 2026 · RELEASED {dmy(AMFI_RELEASE_NOV_2026)}"          # "AMFI · NOVEMBER 2026 · RELEASED 10 DEC 2026"
SRC_TRI = f"NIFTY 50 TRI · NSE INDICES · TO {dmy(TRI_LAST[(2026, 12)][0])}"          # "... TO 31 DEC 2026"
SRC_REGS = f"SEBI (MUTUAL FUNDS) REGULATIONS, 2026 · IN FORCE {dmy(MF_REGS_2026['in_force'])}"
SRC_DVR = "SEBI DATA · FY 2021-22 · PUBLISHED MAY 2023"
SRC_TAX = f"TAX LAW IN FORCE DEC 2026 · RATES SINCE {dmy(TAX_EQUITY_MF['from_date'])} · BEFORE SURCHARGE AND CESS"
SRC_MC = "SEBI MASTER CIRCULAR · 20 MAR 2026 · PARA 9.4.3"
SRC_AMFI_PAGE = "AMFI · SIP PAGE · READ 31 DEC 2026"
SRC_MFSH = "AMFI · MUTUAL FUNDS SAHI HAI · SIP CALCULATOR · READ 31 DEC 2026"
SRC_FINRA = "FINRA (US REGULATOR) · INVESTOR INSIGHT · 19 MAY 2026"
SRC_MSTAR = "MORNINGSTAR · MIND THE GAP 2026 · US FUNDS · DECADE TO DEC 2025"
SRC_FAJ = "FINANCIAL ANALYSTS JOURNAL · 12 MAY 2026 · SAME US DATA"
SRC_CPI = "MOSPI CPI (2012 = 100) · APR 2011 – MAR 2020 · COMPUTED"
assert SRC_AMFI == "AMFI · NOVEMBER 2026 · RELEASED 10 DEC 2026" and SRC_TRI == "NIFTY 50 TRI · NSE INDICES · TO 31 DEC 2026"
assert SRC_REGS == "SEBI (MUTUAL FUNDS) REGULATIONS, 2026 · IN FORCE 1 APR 2026"
assert SRC_TAX == "TAX LAW IN FORCE DEC 2026 · RATES SINCE 23 JUL 2024 · BEFORE SURCHARGE AND CESS"
assert "May 18, 2023" in _DOC and "FY 2021-22" in _DOC and "March 20, 2026" in _DOC and "May 19, 2026" in _DOC
assert "5 August 2026" in _DOC and "12 May 2026" in _DOC and round(infl_2011_2020 * 100, 1) == 5.9

# ---------------------------------------------------------------- THE UNIT (the godown's motif)
UNIT = "1 SACK = ONE MONTH'S ₹10,000"
UNIT_SUB = "THE GRAIN IN IT = THE UNITS IT BUYS"
assert SIP == 10_000

# ---------------------------------------------------------------- the J slate boards (chapter titles) and the U tally slates
CHAPTERS = {
    1: ("I", "THE MACHINE", "UNITS · NAV · THE TRUST · THE SCALE"),
    2: ("II", "AVERAGING, HONESTLY", "AVERAGE COST · REVERSED PRICES · LUMP SUM"),
    3: ("III", "THE MATHS OF TIME", "10 · 20 · 30 YEARS · STARTING LATER · A STEP-UP"),
    4: ("IV", "REAL HISTORY", "211 WINDOWS · 2008 · THE MARCH 2020 END"),
    5: ("V", "COSTS AND TAX", "EXPENSE CAPS · DIRECT VS REGULAR · TAX"),
    6: ("VI", "STAYING POWER", "STOPS · STOPPING IS NOT SELLING · QUESTIONS"),
}
PAYOFF = {   # (kicker, line, accent) chalked on the U tally slate as each chapter closes (drafts: a later stage may override
             # one with PAYOFF_OVERRIDE.update({n: (...)}) in its own block)
    1: ("CLOSED · I · THE MACHINE", "FIXED SUM · FIXED DATE · THAT DAY'S NAV", "UNITS, HELD IN A TRUST"),
    2: ("CLOSED · II · AVERAGING", "AVERAGE COST BELOW AVERAGE PRICE", "NO PROMISE OF A PROFIT"),
    3: ("CLOSED · III · THE MATHS OF TIME", "3× THE YEARS · 11× THE MONEY", "ILLUSTRATION · NOT A FORECAST"),
    4: ("CLOSED · IV · REAL HISTORY", "211 WINDOWS · NONE LOST · 5 UNDER 8%", "THE DATES DECIDED"),
    5: ("CLOSED · V · COSTS AND TAX", "ONE POINT ≈ ₹9.7 LAKH IN 20 YEARS", "CAPS CUT · TAX CAN CHANGE"),
    6: ("CLOSED · VI · STAYING POWER", "STOPPING IS NOT SELLING", "HABITS AND QUESTIONS · NOT ADVICE"),
}
PAYOFF_OVERRIDE = {}
assert round(GRID[(MAIN, 30)] / GRID[(MAIN, 10)]) == 11 and round(real_cost_gap / LAKH, 1) == 9.7
assert STATS[10]["n"] == 211 and STATS[10]["negative"] == 0 and STATS[10]["below_8"] == 5
LEGEND = ("THE GODOWN AT DUSK", UNIT + " · " + UNIT_SUB, "JUTE = MONEY PUT IN · WHEAT = GROWTH · VERMILION = THE MARK")

# ---------------------------------------------------------------- the open questions (1B's slates; answered in IV, II, V)
LOOPS = {
    "A": ("A", "THE LATER START:", "A MISTAKE?", "ANSWER: CHAPTER IV"),
    "B": ("B", "AVERAGING:", "WHAT IT REALLY DOES", "ANSWER: CHAPTER II"),
    "C": ("C", "A COST THAT", "COMPOUNDS", "ANSWER: CHAPTER V"),
}

# ================================================================ CHAPTER I (stage 1): every on-screen string
# ---- 1A · THE HOOK (lines 1-7): two grain bins on ONE linear ₹ scale, the red chalk line at ₹12 lakh
A_TAG = "PAST · 10 YEARS · INDEX, NOT A FUND"                                       # frame 0 and the thumbnail
A_SRC = "NIFTY 50 TRI · NSE INDICES · BEFORE COSTS AND TAX · COMPUTED"
A_CONV = CONV
A_SCALE_MAX = 45                                                                      # lakh, the bins' inner top
A_TICKS = [(v, f"₹{v} LAKH") for v in (10, 20, 30, 40)]
A_WIN = ((my(BEST10["start"]), "– " + my(BEST10["end"])), (my(WORST10["start"]), "– " + my(WORST10["end"])))
A_VAL = (lakh_s(BEST10["value"]), lakh_s(WORST10["value"]))                           # "₹40.8 LAKH", "₹15.2 LAKH"
A_VAL_L = (round(BEST10["value"] / LAKH, 1), round(WORST10["value"] / LAKH, 1))      # 40.8, 15.2 (bar heights, lakh)
A_XIRR = ("XIRR " + pct(BEST10["xirr"]) + " A YEAR", "XIRR " + pct(WORST10["xirr"]) + " A YEAR")
A_PUT_L = BEST10["invested"] / LAKH                                                   # 12.0
A_IN = "₹12 LAKH PUT IN, BOTH"
A_MONTHS = "120 MONTHS"
A_RATIO = f"{BEST10['value'] / WORST10['value']:.1f}×"                                # "2.7×"
A_RATIO_SUB = "COMPUTED · 40.8 ÷ 15.2"
A_TITLE = "HOW DOES SIP WORK?"
assert A_WIN == (("OCT 2000", "– SEP 2010"), ("APR 2010", "– MAR 2020")) and A_VAL == ("₹40.8 LAKH", "₹15.2 LAKH")
assert A_XIRR == ("XIRR 23.2% A YEAR", "XIRR 4.6% A YEAR") and A_PUT_L == 12.0 and A_RATIO == "2.7×"
assert BEST10["months"] == WORST10["months"] == 120 and A_VAL_L[0] < A_SCALE_MAX

# ---- 1B · THE OPEN QUESTIONS (lines 8-11)
B_HEAD = "THREE OPEN QUESTIONS"
B_NEXT = "NEXT: THE MACHINE"

# ---- 1C · WHAT AN SIP IS (lines 12-13): AMFI's definition (RECREATION, real words) and twelve monthly sacks
C_HEAD = "WHAT AN SIP IS"
C_REC_HEAD = "AMFI · WHAT SIP MEANS"
C_REC = ("“… one could invest a fixed amount in a",
         "mutual fund Scheme periodically at fixed",
         "intervals - say once a month instead of",
         "making a lump-sum investment.”")
C_REC_FOOT = "RECREATION · AMFI WEBSITE · READ 31 DEC 2026"
C_MONTHS = ("JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC")
C_MIN = f"MINIMUM ₹{SIP_MIN['regular']} A MONTH · ₹{SIP_MIN['chhoti']} UNDER CHHOTI SIP"
_def = ("one could invest a fixed amount in a mutual fund Scheme periodically at fixed intervals - say once a month instead "
        "of making a lump-sum investment.")
assert _def in _DOC and " ".join(C_REC).replace("“… ", "").replace("”", "") == _def
assert C_MIN == "MINIMUM ₹500 A MONTH · ₹250 UNDER CHHOTI SIP"

# ---- 1D · THE NAV (lines 14-17): the price slate, the formula, the 3 pm clock, a cheap day and a dear day
D_HEAD = "NAV · THE PRICE OF ONE UNIT"
D_FORM = ("NAV =", "NET ASSETS ÷ UNITS OUTSTANDING")
D_DAILY = "WORKED OUT DAILY · SEBI MF REGULATIONS, 2026 · REG. 43"
D_CUT = ("EQUITY SCHEMES · MONEY IN BY 3:00 PM", "CLOSING NAV OF THE DAY")
D_CUT_SRC = SRC_MC
D_CHEAP = ("CHEAP DAY", "MORE UNITS")
D_DEAR = ("DEAR DAY", "FEWER UNITS")
D_SAME = "SAME ₹10,000"
assert "compute the Net Asset Value of each scheme, on a daily basis, by dividing the net assets of the scheme" in _DOC
assert "the cut-off time for credit of funds to bank account of respective scheme shall be 3:00 pm." in _DOC
assert "Closing NAV of the day on which the funds are available for utilization shall be applicable" in _DOC

# ---- 1E · THE TRUST (lines 18-21): a sealed godown: trustee's padlock, the AMC's register, the custodian's strongbox
E_HEAD = "THE TRUST"
E_SRC = SRC_REGS
E_PARTS = {
    "holders": ("UNIT HOLDERS", "OWN THE UNITS"),
    "trustee": ("TRUSTEE COMPANY", "HOLDS IT IN TRUST · REG. 2(1)(BBB)"),
    "amc": ("AMC", "MANAGES THE SCHEME · REG. 12"),
    "custodian": ("CUSTODIAN", "SAFEKEEPING OF ASSETS · REG. 13"),
}
assert "A mutual fund shall be constituted in the form of a trust" in _DOC
assert "holds the property of the mutual fund in trust for the benefit of the unit holders" in _DOC
assert "shall appoint an asset management company" in _DOC and "for safekeeping of assets of the scheme" in _DOC

# ---- 1F · THE SCALE (lines 22-24): SIP money every November, 2016 -> 2026, on one scale
F_HEAD = "SIP MONEY, EVERY NOVEMBER"
F_BARS = [(int(fy[:4]), SIP_MONTHLY[fy]["Nov"]) for fy in reversed(_FY)]            # (2016, 3884) ... (2026, 31965)
F_VAL = rs(SIP_MONTHLY["2026-27"]["Nov"]) + " CRORE"                                  # "₹31,965 CRORE"
F_SRC = SRC_AMFI
F_ACC = f"{nov[3] / 100:.2f} CRORE SIP ACCOUNTS"                                      # "9.99 CRORE SIP ACCOUNTS"
F_ACC_SUB = "CONTRIBUTING · NOVEMBER 2026"
F_PER = f"≈ {rs(round(per_account, -2))} PER ACCOUNT"                                 # "≈ ₹3,200 PER ACCOUNT"
F_PER_SUB = "A MONTH · COMPUTED · ACCOUNTS, NOT PEOPLE"
F_GROW = f"{growth_nov_10y:.1f}× IN TEN YEARS · COMPUTED"                             # "8.2× IN TEN YEARS · COMPUTED"
F_NEXT = "NEXT: II · AVERAGING, HONESTLY"
assert F_BARS[0] == (2016, 3_884) and F_BARS[-1] == (2026, 31_965) and len(F_BARS) == 11
assert F_VAL == "₹31,965 CRORE" and F_ACC == "9.99 CRORE SIP ACCOUNTS" and F_PER == "≈ ₹3,200 PER ACCOUNT"
assert F_GROW == "8.2× IN TEN YEARS · COMPUTED"
ANSWER_NONE = None

# ================================================================ the voice's figures (every line), asserted now (the voice is
# frozen after stage 1). Line numbers are script.json ids.
# I (1-24)
assert BEST10["start"] == date(2000, 10, 3) and WORST10["start"] == date(2010, 4, 1)                     # 2, 3
assert round(BEST10["value"] / LAKH, 1) == 40.8 and round(WORST10["value"] / LAKH, 1) == 15.2              # 2, 3
assert BEST10["invested"] == WORST10["invested"] == 12 * LAKH                                              # 4
assert 2.5 < BEST10["value"] / WORST10["value"] < 3.0                                                      # 5 "almost three times"
assert SIP_MIN["regular"] == 500                                                                           # 13
assert MF_REGS_2026["in_force"] == date(2026, 4, 1)                                                        # 18
assert SIP_MONTHLY["2026-27"]["Nov"] == 31_965 and AMFI_RELEASE_NOV_2026 == date(2026, 12, 10)             # 22
assert round(nov[3] / 100, 2) == 9.99 and round(per_account, -2) == 3_200                                  # 23
# II (25-40)
assert NAVS_UP == (10, 12, 15, 20, 25) and NAVS_DOWN == (25, 20, 15, 12, 10)                              # 25, 30
assert round(units_up[0]) == 1_000 and round(units_up[-1]) == 400                                          # 26
assert rca["put_in"] == 50_000 and round(total_units) == 3_400                                             # 27, 31
assert round(avg_cost, 2) == 14.71 and round(avg_nav, 2) == 16.40                                          # 28
assert round(rca["down_end"]) == 34_000                                                                    # 32
assert UNITS_2008[0][1] == 10.0 and UNITS_2008[0][2] == 1000.0                                             # 34
assert units_most[0] == date(2008, 12, 1) and round(units_most[2], -1) == 2_270                            # 35 "about 2,270"
assert (units_most[0].year - UNITS_2008[0][0].year) * 12 + units_most[0].month - UNITS_2008[0][0].month == 11   # 35 "eleven months later"
assert round(LUMP_12M[1] / LUMP_12M[0] * 10) == 7                                                          # 37 "about 7 of 10"
assert "often produces lower returns than lump sum investing" in _DOC and "as you earn it" in _DOC         # 38, 39
# III (41-53)
assert round(GRID[(MAIN, 10)] / LAKH, 1) == 20.7 and PUT_IN[10] == 12 * LAKH                              # 42
assert round(GRID[(MAIN, 20)] / LAKH, 1) == 76.6 and round(GRID[(MAIN, 30)] / CRORE, 2) == 2.28           # 43, 44
assert round(GRID[(MAIN, 30)] / GRID[(MAIN, 10)]) == 11                                                    # 44 "eleven times"
assert GRID[(MAIN, 30)] - GRID[(MAIN, 20)] > GRID[(MAIN, 20)]                                              # 45
assert late[30] == GRID[(MAIN, 30)] and round(late[35] / CRORE, 2) == 1.34 and round(late[40] / LAKH, 1) == 76.6   # 46, 47
assert 29_000 < catch_up_10 < 30_000                                                                       # 48 "nearly 30,000"
assert round(STEP5[1] / LAKH, 1) == 39.7 and round(STEP5[0] / CRORE, 2) == 1.08                           # 50
assert RATES == (0.08, 0.10, 0.12)                                                                         # 51
assert "Mutual Funds do not have a fixed rate of return" in _DOC                                          # 52
# IV (54-66)
assert W10[0]["start"] == date(1999, 7, 1) and len(W10) == 211                                             # 54
assert STATS[10]["negative"] == 0 and round(MEDIAN10 * 100, 1) == 13.5                                    # 55
assert STATS[10]["below_8"] == 5                                                                           # 56
assert BEST10["start"].month == 10 and round(BEST10["xirr"] * 100, 1) == 23.2                              # 57
assert TRI_FIRST[(2000, 10)][1] < TRI_LAST[(2000, 2)][1]                                                   # 57 "after a fall"
assert S2008_10M["start"] == date(2008, 1, 1) and S2008_10M["months"] == 10                                # 58
assert S2008_10M["invested"] == LAKH and round(S2008_10M["value"], -3) == 62_000                           # 58 "about 62,000"
assert round((S2008_24M["value"] / S2008_24M["invested"] - 1) * 100) == 31 and round(S2008_10Y["xirr"] * 100, 1) == 12.7   # 59
assert (WORST10["start"], WORST10["end"]) == (date(2010, 4, 1), date(2020, 3, 31))                        # 60
assert CRASH_2020["peak"] == date(2020, 1, 14) and CRASH_2020["low"] == date(2020, 3, 23) and round(fall_2020 * 100) == -38   # 61
assert round(WORST10["xirr"] * 100, 1) == 4.6 and round(infl_2011_2020 * 100, 1) == 5.9                   # 62
assert S2020_PLUS12["end"] == date(2021, 3, 31) and round(S2020_PLUS12["value"] / LAKH, 1) == 27.8         # 64
assert S2020_PLUS12["invested"] == 13.2 * LAKH                                                             # 64
assert STATS[5]["negative"] == 1 and WORST[5]["end"] == date(2020, 3, 31)                                  # 65 "the same crash"
# V (67-77)
assert BER_EQUITY_2026[0] == (500, 2.10) and BER_EQUITY_2026[-1] == ("balance", 0.95)                      # 67, 68
assert sum(b for b, _ in BER_EQUITY_2026[:5]) + 40_000 == 50_000                                           # 68 "above ₹50,000 crore"
assert EXIT_LOAD_CAP["2026 rules"] == 3.0                                                                  # 69
assert "lower expense ratio as no distribution commission is paid" in _DOC                                # 70
assert 0.85 <= min(gaps_total.values()) and max(gaps_total.values()) <= 1.15                               # 71 "about one point"
assert round(cost_hi / LAKH, 1) == 76.6 and round(cost_lo / LAKH, 1) == 67.3                              # 72
assert round(real_cost_gap / LAKH, 1) == 9.7 and REAL20_DRAG1["months"] == 240                            # 73
assert TAX_EQUITY_MF["from_date"] == date(2024, 7, 23)                                                     # 74
assert (TAX_EQUITY_MF["stcg_rate"], TAX_EQUITY_MF["ltcg_rate"], TAX_EQUITY_MF["ltcg_exempt"]) == (20.0, 12.5, 125_000)   # 75
assert TAX_EQUITY_MF["long_term_after_months"] == 12                                                       # 75
assert MF_REGS_2026["in_force"] == date(2026, 4, 1) and all(n < o for (_, n), (_, o) in zip(BER_EQUITY_2026[:5], TER_EQUITY_2018[:5]))   # 76
# VI (78-96)
assert LATEST10["end"] == date(2026, 12, 31) and round(LATEST10["xirr"] * 100, 1) == 11.8                 # 78
assert round(fy21_drop * 100, 1) == -4.0 and round(tri_fy21 * 100, 1) == 72.5                              # 79
assert SIP_ACCOUNTS["Oct-26"][2] == 59.12 and SIP_ACCOUNTS["Oct-26"][1] == 50.68 and tri_sep_2026 < 0      # 80
assert "3 consecutive instalments" in _DOC and "tenure completed" in _DOC                                  # 81
assert "about 1.2 percentage points per year less" in _DOC and "only 0.10% per year" in _DOC             # 85, 86
assert round(BEST10["value"] / LAKH, 1) == 40.8 and round(WORST10["value"] / LAKH, 1) == 15.2 and len(W10) == 211   # 94, 95
