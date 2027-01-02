# ======================================================================================================================
# ============================== THE FILM BLOCK (stage 1, 2 Jan 2027 UTC): everything the film shows or says ===========
# Built ONLY from the MODEL BLOCK above (no new research). Every string that carries a figure is computed and asserted
# here; chapters read them as F.NAME. Later stages add their own blocks below this one (above the "later stages" line).
# ======================================================================================================================

_DOC = " ".join(__doc__.split())          # the docstring with its line breaks closed up (quotes span lines)
_SRC_TEXT = " ".join((CARE + LEFT_OUT + STORY + PHOTOS).split())


def usd(n, d=0):
    """'$51,091'; d=2: '$1,071.92'; negative: '−$389'"""
    s = f"{abs(n):,.{d}f}"
    return ("−" if n < 0 else "") + "$" + s


def pct(x, d=0):
    """'34%' from a fraction"""
    return f"{x * 100:.{d}f}%"


_MON = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
_DAY = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]


def dmy(d, day=False):
    """'9 DEC 2026' (day=True: 'WED 9 DEC 2026')"""
    s = f"{d.day} {_MON[d.month - 1]} {d.year}"
    return (_DAY[d.weekday()] + " " + s) if day else s


def my(label):
    """'Nov 2026' -> 'NOV 2026'"""
    return label.upper()


assert usd(51_091) == "$51,091" and usd(AAA_MONTHLY, 2) == "$1,071.92" and usd(-389) == "−$389" and pct(0.344) == "34%"
assert dmy(ATP["Nov 2026"]["released"]) == "9 DEC 2026" and dmy(AIR_DATE, True) == "WED 17 FEB 2027"
assert dmy(EXPERIAN_RELEASED) == "3 DEC 2026" and dmy(AAA_RELEASED) == "15 SEP 2026" and dmy(BLS_CE_RELEASED) == "29 OCT 2026"

# ---------------------------------------------------------------- honesty labels (on screen)
EDUCATION = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
COMPUTED = "COMPUTED"
ILLUSTRATION = "ILLUSTRATION"
RECREATION = "RECREATION · REAL WORDS"
US_ONLY = "US FIGURES ONLY"
NOT_ADVICE_SET_ASIDE = "ILLUSTRATION · NOT A FORECAST · NOT ADVICE"    # the set-aside piles (VI)
AAA_ASSUME = f"NEW CAR · {AAA_YEARS} YEARS · {AAA_MILES:,} MILES"            # EVERY time $12,863 / $1,072 is on screen (CARE)
assert AAA_ASSUME == "NEW CAR · 5 YEARS · 75,000 MILES"

# ---------------------------------------------------------------- the dated labels (THE DATE RULE: every "today" figure)
SRC_KBB = f"KBB · NOV 2026 · AS FIRST PUBLISHED {dmy(ATP['Nov 2026']['released'])}"      # on the $51,091 EVERY time
SRC_KBB_19 = f"KBB · DEC 2019 · AS FIRST PUBLISHED {dmy(ATP['Dec 2019']['released'])}"
SRC_KBB_21 = f"KBB · DEC 2021 · AS FIRST PUBLISHED {dmy(ATP['Dec 2021']['released'])}"
SRC_EXP = f"EXPERIAN · Q3 2026 · RELEASED {dmy(EXPERIAN_RELEASED)}"
SRC_AAA = f"AAA · YOUR DRIVING COSTS 2026 · {dmy(AAA_RELEASED)}"
SRC_BLS = f"BLS · 2025 · RELEASED {dmy(BLS_CE_RELEASED)}"
SRC_EIA = "EIA · NOV 2026"
SRC_ACS = "CENSUS ACS · 2025"
SRC_COX = "COX AUTOMOTIVE · NOV 2026 · AS FIRST PUBLISHED 11 DEC 2026"
SRC_CPI = "COMPUTED · CPI-U, NOV 2026 DOLLARS"
SRC_DEP_KBB = "KBB CAR DEPRECIATION PAGE · READ 1 JAN 2027"
SRC_ISC = "ISEECARS · MARCH 2026 · ASKING PRICES"
assert SRC_KBB == "KBB · NOV 2026 · AS FIRST PUBLISHED 9 DEC 2026"
assert SRC_KBB_19 == "KBB · DEC 2019 · AS FIRST PUBLISHED 3 JAN 2020" and SRC_KBB_21 == "KBB · DEC 2021 · AS FIRST PUBLISHED 11 JAN 2022"
assert SRC_EXP == "EXPERIAN · Q3 2026 · RELEASED 3 DEC 2026" and SRC_AAA == "AAA · YOUR DRIVING COSTS 2026 · 15 SEP 2026"
assert SRC_BLS == "BLS · 2025 · RELEASED 29 OCT 2026"
assert "Dec. 11, 2026" in _DOC and "The average used-vehicle listing price was $26,955 in November" in _DOC      # SRC_COX's date

# ---------------------------------------------------------------- THE UNITS
UNIT = "1 TAPE SEGMENT = $100 A MONTH"          # the floor-marking tape: a printed joint every $100 (monthly figures)
SEG = 100.0
UNIT_PRICE = "PRICE TAPE · $0 – $60,000"         # the price of the car (a different axis: no segments)

# ---------------------------------------------------------------- the six parts of AAA's cost (colours = tape colours)
# order on the $1,072 tape (left -> right); depreciation LAST (the dashed block with no bill until III names it)
PART_ORDER = ("Insurance", "Fuel", "Maintenance, repair, tires", "Finance charges", "Licence, registration, taxes", "Depreciation")
PART_LABEL = {"Insurance": "INSURANCE", "Fuel": "FUEL", "Maintenance, repair, tires": "MAINTENANCE + TIRES",
              "Finance charges": "LOAN INTEREST", "Licence, registration, taxes": "LICENSE + TAXES", "Depreciation": "DEPRECIATION"}
assert set(PART_ORDER) == set(AAA_PARTS) and abs(sum(PART_MONTHLY.values()) - AAA_MONTHLY) < 0.05
DEP_FROM = sum(PART_MONTHLY[k] for k in PART_ORDER[:-1])             # where the dashed depreciation block starts on the tape
assert round(DEP_FROM, 2) == 703.46 and round(PART_MONTHLY["Depreciation"], 2) == 368.50

# ---------------------------------------------------------------- the chapters (J boards: numeral, title, sub)
CHAPTERS = {
    1: ("I", "THE PRICE OF ENTRY", "KBB · CPI-U · EXPERIAN"),
    2: ("II", "THE WHOLE BILL", "AAA 2026 · SIX PARTS"),
    3: ("III", "THE COST WITH NO BILL", "DEPRECIATION"),
    4: ("IV", "THE LOAN", "EXPERIAN · Q3 2026"),
    5: ("V", "THE BUDGET · USED OR NEW", "BLS 2025 · ILLUSTRATION"),
    6: ("VI", "WHAT YOU CAN TAKE", "LIMITS · QUESTIONS"),
}
# U boards (the payoff written on as a chapter closes): kicker, line, accent line. Stage 1's DRAFTS for II-VI: a later stage
# overrides its own with PAYOFF_OVERRIDE.update({n: (...)}) in its block (scene.py reads both).
PAYOFF = {
    1: ("CLOSED · I · THE PRICE OF ENTRY", f"{usd(ATP_LATEST)} · ABOUT LEVEL WITH 2019, REAL TERMS", "THE PAYMENT ROSE ABOUT 40%"),
    2: ("CLOSED · II · THE WHOLE BILL", f"{usd(AAA_TOTAL)} A YEAR · {AAA_ASSUME}", "ONE BLOCK HAS NO BILL"),
    3: ("CLOSED · III · THE COST WITH NO BILL", f"DEPRECIATION · {usd(W['dep'])} A YEAR · ABOUT 1/3", "ANSWER A: PAID WHEN IT'S SOLD"),
    4: ("CLOSED · IV · THE LOAN", f"84 MONTHS: {usd(pay_drop_84_vs_48)} LESS A MONTH", f"ANSWER B: {usd(extra_84_vs_48)} MORE INTEREST"),
    5: ("CLOSED · V · BUDGET · USED OR NEW", "ONE NEW CAR ≈ A HOUSEHOLD'S TRANSPORT", "ANSWER C: CLOSER THAN IT LOOKS"),
    6: ("CLOSED · VI · WHAT YOU CAN TAKE", "AVERAGES, DATED · QUESTIONS, NOT RULES", "FOR EDUCATION ONLY"),
}
PAYOFF_OVERRIDE = {}
assert PAYOFF[1][1] == "$51,091 · ABOUT LEVEL WITH 2019, REAL TERMS" and PAYOFF[3][1] == "DEPRECIATION · $4,422 A YEAR · ABOUT 1/3"
assert PAYOFF[4][1] == "84 MONTHS: $389 LESS A MONTH" and PAYOFF[4][2] == "ANSWER B: $4,673 MORE INTEREST"
LEGEND = (UNIT, "EVERY FIGURE DATED · US DATA", "FOR EDUCATION ONLY")

# ====================================================================== CHAPTER I (stage 1): every on-screen string
# ---------------------------------------------------------------- 1A the hook (lines 1-8): two tapes on ONE linear axis from $0
A_HEAD = "PER MONTH"
A_AXIS_MAX = 1_100                                              # the tape measure: $0 .. $1,100, a tick every $100
A_TICKS = [(v, usd(v)) for v in range(0, A_AXIS_MAX + 1, 200)]
A_PAY_LABEL = "MONTHLY LOAN PAYMENT"                            # rule 5: line 1 says "the average new-car loan payment"
A_PAY = HOOK_PAYMENT                                            # $773 (Experian, Q3 2026)
A_PAY_FIG = usd(A_PAY)
A_PAY_SRC = SRC_EXP
A_COST_LABEL = "ALL-IN COST · NEW CAR"                          # rule 5: line 3 says "the full cost of owning and running"
A_COST = round(HOOK_COST, 2)                                    # $1,071.92 (AAA 2026) -> "$1,072"
A_COST_FIG = usd(HOOK_COST)
A_COST_SRC = SRC_AAA
A_ASSUME = AAA_ASSUME
A_NOTSUM = "TWO DIFFERENT MEASURES · NOT A SUM"                 # line 6 says "they measure different things ... never added"
A_RATIO = f"≈ {hook_ratio:.2f} ×"                              # line 7 "almost forty percent more"
A_RATIO_SUB = f"{usd(HOOK_COST)} ÷ {usd(HOOK_PAYMENT)} · {COMPUTED}"
A_THIRD = "≈ 1/3 · NO BILL"                                     # line 8 "about a third of it never arrives as a bill"
A_THIRD_SUB = f"{pct(PART_SHARE['Depreciation'])} OF THE COST · WHAT IS IT?"
assert (A_PAY_FIG, A_COST_FIG, A_RATIO) == ("$773", "$1,072", "≈ 1.39 ×") and A_RATIO_SUB == "$1,072 ÷ $773 · COMPUTED"
assert A_THIRD_SUB == "34% OF THE COST · WHAT IS IT?"
assert round(PART_SHARE["Depreciation"] * 3, 2) == 1.03                 # 34.4% = "about a third"

# ---------------------------------------------------------------- 1B the open questions (lines 9-12)
B_HEAD = "THREE QUESTIONS"
LOOPS = [("A", "THE COST", "WITH NO BILL?", "ANSWER: CHAPTER III"),
         ("B", "SMALLER PAYMENT,", "BIGGER WHAT?", "ANSWER: CHAPTER IV"),
         ("C", "USED:", "REALLY CHEAPER?", "ANSWER: CHAPTER V")]
B_US = "US DATA ONLY · EVERY FIGURE DATED · EVERY SOURCE SHOWN"
B_NEXT = "NEXT: I · PRICES, 2019 – 2026"

# ---------------------------------------------------------------- 1C the price (lines 13-16): KBB ATP, three dated points
C_HEAD = "THE PRICE OF ENTRY"
C_SUB = "KBB AVERAGE TRANSACTION PRICE · NEW · BEFORE INCENTIVES, TAXES, FEES"
C_AXIS_MAX = 60_000
C_TICKS = [(v, "$0" if v == 0 else f"${v // 1000}K") for v in range(0, C_AXIS_MAX + 1, 10_000)]
C_ROWS = [("DEC 2019", ATP["Dec 2019"]["usd"], SRC_KBB_19), ("DEC 2021", ATP["Dec 2021"]["usd"], SRC_KBB_21 + " · THEN A RECORD"),
          ("NOV 2026", ATP["Nov 2026"]["usd"], SRC_KBB)]
C_UP = f"+{atp_chg_19 * 100:.0f}% IN DOLLARS · {COMPUTED}"
assert [usd(v) for _l, v, _s in C_ROWS] == ["$38,948", "$47,077", "$51,091"] and C_UP == "+31% IN DOLLARS · COMPUTED"
assert "incentives" in _DOC and "do not include applied consumer incentives" in _DOC          # C_SUB
assert "$38,948 in December 2019" in _DOC and "December 2021 to reach $47,077" in _DOC and "the November ATP was $51,091" in _DOC

# ---------------------------------------------------------------- 1D real terms (lines 17-19): the same three, in Nov 2026 dollars
D_HEAD = "IN NOV 2026 DOLLARS"
D_CPI = f"ALL PRICES +{cpi_chg_19 * 100:.0f}% · CPI-U, DEC 2019 → NOV 2026"
D_ROWS = [("DEC 2019", ATP["Dec 2019"]["usd"], ATP_2019_IN_2026_DOLLARS), ("DEC 2021", ATP["Dec 2021"]["usd"], ATP_2021_IN_2026_DOLLARS),
          ("NOV 2026", ATP_LATEST, float(ATP_LATEST))]
D_LEVEL = f"ABOUT LEVEL · {atp_real_chg_19 * 100:+.1f}%"
D_BELOW = f"≈ 10% BELOW THE 2021 PEAK · {atp_real_chg_21 * 100:+.1f}%"
D_SRC = SRC_CPI
D_KEY = "SOLID = DOLLARS OF THE DAY · STRIPED = INFLATION ADDED"
assert D_CPI == "ALL PRICES +31% · CPI-U, DEC 2019 → NOV 2026"
assert [usd(r) for _l, _n, r in D_ROWS] == ["$50,932", "$56,742", "$51,091"]
assert D_LEVEL == "ABOUT LEVEL · +0.3%" and D_BELOW == "≈ 10% BELOW THE 2021 PEAK · -10.0%"

# ---------------------------------------------------------------- 1E the payment then and now (lines 20-21), monthly tape
E_HEAD = "THE MONTHLY PAYMENT"
E_ROWS = [("Q3 2019", EXP_PAYMENT_Q3["new"][2019]), ("Q3 2026", EXP_PAYMENT_Q3["new"][2026])]
E_UP = f"+{pay_up_since_2019 * 100:.0f}% · {COMPUTED} · NOMINAL"
E_SRC = "EXPERIAN · Q3 2026 REPORT · RELEASED 3 DEC 2026"
assert [usd(v) for _l, v in E_ROWS] == ["$553", "$773"] and E_UP == "+40% · COMPUTED · NOMINAL"

# ---------------------------------------------------------------- 1F used, and the turn (lines 22-23)
F_HEAD = "A USED CAR"
F_USED = USED_LISTING["Nov 2026"]
F_USED_LABEL = "AVERAGE ASKING PRICE · USED"
F_USED_SRC = SRC_COX
F_NEW_GHOST = f"NEW · {usd(ATP_LATEST)} · KBB, NOV 2026"
F_NOTE = "A LISTING IS AN ASKING PRICE, NOT A SALE PRICE"
F_NEXT = "NEXT: II · THE WHOLE BILL"
assert usd(F_USED) == "$26,955" and F_NEW_GHOST == "NEW · $51,091 · KBB, NOV 2026"
assert "(a LISTING - asking - price)" in _DOC

# ---------------------------------------------------------------- the receipts (the sources, one fact per printed line)
A_PAY_SRC_LINES = ("EXPERIAN", "Q3 2026", "RELEASED", "3 DEC 2026")
A_COST_SRC_LINES = ("AAA", "YOUR DRIVING", "COSTS 2026", "15 SEP 2026")
C_SRC_LINES = ("KBB", "AS FIRST PUBLISHED", "DEC 2019: 3 JAN 2020", "DEC 2021: 11 JAN 2022", "NOV 2026: 9 DEC 2026")
D_SRC_LINES = ("BLS CPI-U · ALL ITEMS", "DEC 2019  256.974", "DEC 2021  278.802", "NOV 2026  336.040")
E_SRC_LINES = ("EXPERIAN · Q3 REPORTS", "Q3 2019 AND Q3 2026", "RELEASED 3 DEC 2026")
F_SRC_LINES = ("COX AUTOMOTIVE", "NOV 2026 · USED", "AS FIRST PUBLISHED", "11 DEC 2026")
assert " ".join(A_PAY_SRC_LINES) == SRC_EXP.replace(" ·", "") and " ".join(A_COST_SRC_LINES) == SRC_AAA.replace(" ·", "")
assert all(f"{CPI_U[k]:.3f}" in s for k, s in zip(("Dec 2019", "Dec 2021", "Nov 2026"), D_SRC_LINES[1:]))
assert C_SRC_LINES[2].endswith(dmy(ATP["Dec 2019"]["released"])) and C_SRC_LINES[3].endswith(dmy(ATP["Dec 2021"]["released"]))
assert C_SRC_LINES[4].endswith(dmy(ATP["Nov 2026"]["released"]))
PRICE_TICK = lambda v: "$0" if v == 0 else f"${v // 1000:.0f}K"      # the price tape measure's labels ($10K = $10,000)
A_TICK = lambda v: usd(v)                                          # the monthly tape measure's labels

# ====================================================================== what the VOICE says (all 92 lines), asserted
# --- HOOK / I (lines 1-23)
assert HOOK_PAYMENT == 773                                              # 1 "seven hundred seventy-three dollars a month"
assert round(HOOK_COST) == 1_072                                        # 4 "one thousand seventy-two dollars a month"
assert (AAA_YEARS, AAA_MILES) == (5, 75_000)                            # 5 "five years ... seventy-five thousand miles"
assert 1.38 < hook_ratio < 1.40                                         # 7 "almost forty percent more"
assert 0.33 < PART_SHARE["Depreciation"] < 0.35                         # 8 "about a third of it never arrives as a bill"
assert round(ATP_LATEST, -3) == 51_000                                  # 13 "about fifty-one thousand dollars" (Nov 2026, dated)
assert round(ATP["Dec 2019"]["usd"], -3) == 39_000                      # 14 "about thirty-nine thousand"
assert round(ATP["Dec 2021"]["usd"], -3) == 47_000                      # 15 "about forty-seven thousand"
assert round(atp_chg_19 * 100) == 31                                    # 16 "up about thirty-one percent, in dollars"
assert round(cpi_chg_19 * 100) == 31                                    # 17 "prices in general rose about thirty-one percent"
assert round(ATP_2019_IN_2026_DOLLARS, -3) == 51_000                    # 18 "about fifty-one thousand as well"
assert abs(atp_real_chg_19) < 0.01 and round(atp_real_chg_21 * 100) == -10   # 19 "about level ... about ten percent below"
assert EXP_PAYMENT_Q3["new"][2019] == 553 and round(pay_up_since_2019 * 100) == 40   # 21 "$553 ... up about forty percent"
assert round(USED_LISTING["Nov 2026"], -3) == 27_000                    # 22 "about twenty-seven thousand dollars" (Nov 2026)
# --- II (lines 24-37)
assert W["ins"] == 2_098                                                # 25 "two thousand, ninety-eight dollars"
assert round(AAA_PARTS["Fuel"]) == 2_598 and round(AAA_GAS, 2) == 4.15  # 26 "$2,598 ... four dollars and fifteen cents"
assert round(eia_nov_2026, 2) == 3.82                                   # 27 "In November ... three dollars and eighty-two cents"
assert round(AAA_PARTS["Maintenance, repair, tires"]) == 1_760          # 28
assert W["fin"] == 1_184 and W["lrt"] == 802 and W["dep"] == 4_422      # 29, 30, 31
assert AAA_TOTAL == 12_863 and round(AAA_DAILY) == 35 and round(AAA_PER_MILE * 100) == 86   # 32
assert AAA_CAT_RANGE == (9_259, 16_449)                                 # 33
assert (W["tot10"], W["tot20"]) == (10_992, 14_799)                     # 34
assert int(ms["Electric"]["fuel"] + 0.5) == 713 and ms["Gas"]["fuel"] == 2_215   # 35 "about seven hundred thirteen" ($712.50, half-up) ...
assert (ms["Electric"]["total"], ms["Gas"]["total"], ms["Hybrid"]["total"]) == (13_662, 10_582, 10_204)   # 36
assert max(ms, key=lambda k: ms[k]["total"]) == "Electric"              # 36 "the electric car's total was the highest"
_ev_gap = {k: ms["Electric"][k] - ms["Gas"][k] for k in ("fuel", "maint", "dep", "ins", "lrt", "fin")}
assert max(_ev_gap, key=_ev_gap.get) == "dep" and _ev_gap["fuel"] < 0   # 37 "the biggest difference was ... the block with no bill"
# --- III (lines 38-47)
assert AAA_DEP_5Y == 22_110                                             # 39
assert max(PART_SHARE, key=PART_SHARE.get) == "Depreciation"            # 40 "about a third ... the largest part"
assert [round(KBB_LEFT[y] * 100) for y in (1, 2, 3, 5)] == [84, 72, 61, 45]   # 42, 43
assert ISEECARS["overall"][2026] == 41.8 and (ISEECARS["lowest"], ISEECARS["highest"]) == (9.6, 63.1)   # 44, 45
# --- IV (lines 48-61)
assert q3["new_loan"] == 43_898 and q3["new_rate"] == 6.36 and round(q3["new_term"]) == 69   # 48, 49 "about sixty-nine months"
assert round(new_over_72, 1) == 35.5 and new_over_72 > 100 / 3           # 50 "more than a third ... thirty-five point five"
assert round(new_over_72_2024) == 29                                    # 51 "two years earlier, it was twenty-nine percent"
assert round(EXP_PAY_DIST["Loan"]["$1,000+"]) == 19                     # 52 "about one in five"
assert [round(LOAN_GRID[n]["payment"]) for n in (48, 72, 84)] == [1_038, 735, 649]            # 54-56
assert [round(LOAN_GRID[n]["interest"]) for n in (48, 72, 84)] == [5_936, 9_022, 10_609]      # 54-57
assert round(pay_drop_84_vs_48) == 389 and round(extra_84_vs_48) == 4_673                     # 56, 57
assert all(3_500 < CUSHION[y]["m84"] < 5_400 and CUSHION[y]["m84"] < CUSHION[y]["m48"] for y in (1, 2, 3, 4))  # 59 "only a little above what's owed, for years" (ILLUSTRATION: $3,510-$5,352 for four years vs 48 months)
# --- V (lines 62-71)
assert round(transport_share * 100, 1) == 16.5                          # 62
assert ce["transport"] == 13_492 and round(transport_monthly) == 1_124  # 63
assert sorted(BLS_SHARES_2025, key=BLS_SHARES_2025.get)[-2] == "Transportation"   # 63 "second only to housing"
assert BLS_VEHICLES_PER_CU == 1.9                                       # 64
assert 0.9 < aaa_vs_household_transport < 1.0                           # 65 "about as much as"
assert USED_AGE == 3 and AAA_5Y == 64_315 and round(USED_5Y[1.0]) == 55_401   # 67, 68, 69
assert round(DEP_SAVING, -2) == 9_300 and round(FIN_EXTRA) == 396       # 69 "about nine thousand, three hundred ... three hundred ninety-six"
assert 0.45 < USED_GAP[1.5] / USED_GAP[1.0] < 0.55 and USED_GAP[2.0] < 0.02 * USED_GAP[1.0]   # 70 "halves ... gone"
# --- VI + finale (lines 72-92)
assert "Actual driving costs vary based on driving habits, location, operating conditions, and other factors." in _DOC   # 72
assert "publishes the average transaction price (ATP) monthly" in _DOC  # 74 "publishes a new average price every month"
assert COMMUTE_2025["drove_alone"] == 69.8 and COMMUTE_2025["transit"] == 3.8   # 75, 76
assert round(USED_GAP_MONTHLY[1.0]) == 149                              # 77
assert round(GAP_SET_ASIDE[0.0]) == 8_914 and round(GAP_SET_ASIDE[0.04]) == 9_849   # 78 (ILLUSTRATION, assumed 4%)
assert GAP_SET_ASIDE[0.04] / GAP_SET_ASIDE[0.0] < 1.11                  # 79 "most of that pile is the money itself"
assert round(rule_income_payment_only, -3) == 116_000 and rule_income_payment_only > ce["income_pre_tax"]   # 81, 82
assert HOOK_PAYMENT == 773 and round(HOOK_COST) == 1_072 and len(AAA_PARTS) == 6   # 90, 91 "in six parts"
