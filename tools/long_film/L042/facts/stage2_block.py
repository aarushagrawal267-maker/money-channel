# ======================================================================================================================
# ============================== THE STAGE-2 BLOCK (chapters II and III, 1 Jan 2027 UTC): every on-screen string of II-III ==
# Built ONLY from the MODEL BLOCK and the FILM BLOCK above (no new research). Every string that carries a figure is computed
# here and asserted; chapters/ch02.py and ch03.py read them as F.NAME. No number is typed by hand in the chapters (axis ticks,
# index points, the illustration's made-up heights and the RECREATION lines come from here too).
# ======================================================================================================================

def _q(s):
    """a RECREATION line (or a run of lines) must stand word for word in the research docstring (_DOC)"""
    assert s in _DOC, s
    return s


def _card(lines):
    """the lines of a RECREATION card: joined with spaces they are an exact quote from the research docstring"""
    _q(" ".join(lines))
    return list(lines)


def _sgn(x, d=1):
    """'+1.7%' / '−4.1%' (a true minus sign, U+2212)"""
    return ("+" if x >= 0 else "\u2212") + f"{abs(x):.{d}f}%"


def _idx(v, d=1):
    return f"{v:.{d}f}"


assert _sgn(0.0172 * 100) == "+1.7%" and _sgn(-4.13) == "\u22124.1%"

OCC = OCCUPATION_REGULAR_2025
WIL_TAG = f"RESEARCH ESTIMATE · INCOME PER ADULT · NOT SALARY · 2022-23 · PUBLISHED MAR 2024"     # on every frame WIL figures show
assert "2022-23" in SRC_WIL and "PUBLISHED MAR 2024" in SRC_WIL and "RESEARCH ESTIMATE" in RESEARCH and "NOT SALARY" in NOT_SALARY

# ---------------------------------------------------------------- 2A · HOW AN AVERAGE WORKS (line 26): an ILLUSTRATION, no rupee values
S2A_HEAD = "HOW AN AVERAGE WORKS"
S2A_NOTE = f"{ILLUSTRATION} · 10 MADE-UP EARNERS · NO REAL VALUES"
S2A_BARS = (255, 330, 205, 350, 275, 315, 240, 300, 290, 310)        # ILLUSTRATION: bar heights in world px (made up)
S2A_GROW = {8: 960, 9: 1100}                                            # the two big earners grow to these (made up)
S2A_SUM = "TOTAL ÷ 10"
S2A_LINE = "THE AVERAGE"
_a0 = sum(S2A_BARS) / len(S2A_BARS)
_after = [S2A_GROW.get(i, h) for i, h in enumerate(S2A_BARS)]
_a1 = sum(_after) / len(_after)
S2A_BELOW0 = sum(1 for h in S2A_BARS if h < _a0)
S2A_BELOW1 = sum(1 for h in _after if h < _a1)
S2A_AFTER = f"{S2A_BELOW1} OF 10 NOW UNDER IT"
assert S2A_BELOW1 == 8 and S2A_BELOW0 < 8 and _a1 > max(h for i, h in enumerate(S2A_BARS) if i not in S2A_GROW)   # the line now clears all 8

# ---------------------------------------------------------------- 2B · THE NINE JOB GROUPS (lines 27-30), PLFS 2025 Table 51
S2B_HEAD = "AVERAGE PAY BY JOB GROUP"
S2B_SUB = f"{MEASURE['sal']} · GROUP AVERAGES, NOT HEAD COUNTS"
S2B_SHORT = {"Managers": "MANAGERS", "Professionals": "PROFESSIONALS",
             "Technicians and associate professionals": "TECHNICIANS, ASSOCIATE PROF.",
             "Clerical support workers": "CLERICAL SUPPORT", "Plant and machine operators": "PLANT, MACHINE OPERATORS",
             "Craft and related trades": "CRAFT AND RELATED TRADES", "Service and sales workers": "SERVICE AND SALES",
             "Skilled agricultural, forestry, fishery": "SKILLED FARM, FOREST, FISHERY",
             "Elementary occupations": "ELEMENTARY OCCUPATIONS"}
S2B_ROWS = [(S2B_SHORT[k], v, rs(v)) for k, v in sorted(OCC.items(), key=lambda kv: -kv[1])]   # managers at the top
assert [r_[1] for r_ in S2B_ROWS] == sorted(OCC.values(), reverse=True) and len(S2B_ROWS) == 9
assert S2B_ROWS[0] == ("MANAGERS", 50_408, "₹50,408") and S2B_ROWS[-1] == ("ELEMENTARY OCCUPATIONS", 12_270, "₹12,270")
S2B_AVG = r25["p"]
S2B_LINE = f"AVERAGE, ALL SALARIED · {rs(S2B_AVG)}"
S2B_TICKS = [(v, rs(v)) for v in (0, 20_000, 40_000)]
S2B_NOTE = "ONE SCALE FROM ₹0"
S2B_SRC = f"PLFS 2025 · TABLE 51 · REGULAR WAGE/SALARIED · JAN-DEC 2025 · RELEASED {dmy(SURVEY_2025['released'])}"
S2B_RATIO = f"≈ {occ_top_bottom:.1f}×"
S2B_RATIO_SUB = (f"{rs(OCC['Managers'])} ÷ {rs(OCC['Elementary occupations'])}", COMPUTED)
S2B_TILES = int(occ_top_bottom)                                          # 4 whole copies of the lowest bar in the highest
assert S2B_RATIO == "≈ 4.1×" and S2B_TILES == 4
S2B_BELOW = f"{len(occ_below_avg)} OF {len(OCC)}"
S2B_BELOW_SUB = "UNDER THE LINE"
S2B_BELOW_N = len(occ_below_avg)
assert S2B_BELOW == "5 OF 9" and [r_[1] < S2B_AVG for r_ in S2B_ROWS] == [False] * 4 + [True] * 5     # the bottom five rows
S2B_CARD_HEAD = "PLFS 2025 · TABLE 51"
S2B_CARD = _card(["Estimates may be subject", "to high sampling", "fluctuations."])
S2B_STAMP = "SELF-REPORTED"
assert " ".join(S2B_CARD).upper().rstrip(".") == SAMPLING and "SELF-REPORTED" in SELF_REPORTED

# ---------------------------------------------------------------- 2C · AVERAGE OR MEDIAN? (lines 31-33)
S2C_HEAD = "AVERAGE OR MEDIAN?"
S2C_PLATES = (("AVERAGE", "PUBLISHED"), ("MEDIAN", "NOT PUBLISHED"))
S2C_BOARD = "PLFS 2025 · THE SURVEY'S EARNINGS TABLES"
S2C_BARS = (150, 185, 210, 235, 265, 300, 350, 430, 620)              # ILLUSTRATION: nine made-up earners, lowest to highest
assert list(S2C_BARS) == sorted(S2C_BARS) and len(S2C_BARS) % 2 == 1
S2C_MID = len(S2C_BARS) // 2                                           # the 5th of 9: the middle
S2C_MEDIAN = f"MEDIAN = MIDDLE OF THE LINE · {ILLUSTRATION}"
S2C_LAB = "WORLD INEQUALITY LAB"                                       # lit only after line 32 (which says the name)
S2C_SLIP = (RESEARCH, f"2022-23 · PUBLISHED MAR 2024")
S2C_MONTH = ("SALARY", MEASURE["sal"])
S2C_YEAR_UNIT = "1 YEAR"
S2C_YEAR = ("PER ADULT (20+) · PRE-TAX", "NATIONAL INCOME")           # line 33 says "income per adult, before tax": not typed
S2C_STAMP = "NOT SALARY"
S2C_NOTE = "THE SURVEY REPORTS AVERAGES ONLY: NO MEDIAN"
assert "(20+)" in WIL_2022_23["measure"] and "pre-tax national income per adult" in WIL_2022_23["measure"]
assert "MoSPI publishes NO median" in _DOC

# ---------------------------------------------------------------- 2D · THE QUEUE OF 100 ADULTS (lines 34-36), WIL 2022-23
S2D_HEAD = "100 ADULTS · LOWEST TO HIGHEST INCOME"
S2D_ENDS = ("NO. 1", "NO. 50", "NO. 51", "NO. 100")
S2D_MEDIAN_AT = 50                                                     # the 50th percentile = the median adult
S2D_MEDIAN_TAG = "NO. 50 · THE MEDIAN"
S2D_AVG_AT = 90                                                        # "nearly the 90th percentile" (WIL)
S2D_AVG_TAG = "THE AVERAGE: ONLY NEAR NO. 90"
S2D_BARS = (("MEDIAN", wil["median_p50"], f"≈ {lakh(wil['median_p50'])}"),
            ("AVERAGE", wil["average"], f"≈ {lakh(wil['average'])}"))
assert S2D_BARS[0][2] == "≈ ₹1.05 LAKH" and S2D_BARS[1][2] == "≈ ₹2.35 LAKH" and wil["median_p50"] < wil["average"]
S2D_AXIS = "₹ A YEAR, PER ADULT · ONE SCALE FROM ₹0"
S2D_TICKS = [(v * LAKH, "₹0" if v == 0 else f"₹{v} LAKH") for v in (0, 1, 2)]
S2D_TWICE = "MORE THAN 2×"
S2D_TWICE_SUB = f"{rs(wil['average'])} ÷ {rs(wil['median_p50'])} = {wil_avg_to_median:.1f}× · {COMPUTED}"
S2D_TILES = int(wil_avg_to_median)
assert S2D_TWICE_SUB == "₹2,34,551 ÷ ₹1,05,413 = 2.2× · COMPUTED" and S2D_TILES == 2
assert "one would have to be at nearly the 90th percentile to earn the average income in India" in _DOC
S2D_SRC = f"{SRC_WIL} · TABLE 2"

# ---------------------------------------------------------------- 2E · THE QUOTE AND WHO GETS THE INCOME (lines 37-38)
S2E_CARD_HEAD = "WORLD INEQUALITY LAB · WORKING PAPER · MAR 2024"
S2E_CARD = _card(["To get a sense of just how skewed the distribution is, one would have",
                  "to be at nearly the 90th percentile to earn the average income in India."])
S2E_ROWS = ("ADULTS", "NATIONAL INCOME")
S2E_GROUPS = (("BOTTOM 50%", 50, wil["bottom50_share"]), ("MIDDLE 40%", 40, wil["middle40_share"]),
              ("TOP 10%", 10, wil["top10_share"]))
S2E_SHARES = tuple(pct(g[2]) if g[2] != int(g[2]) else f"{int(g[2])}%" for g in S2E_GROUPS)
assert S2E_SHARES == ("15%", "27.3%", "57.7%") and sum(g[1] for g in S2E_GROUPS) == 100 and sum(g[2] for g in S2E_GROUPS) == 100
S2E_CELL = "1 CELL = 1% · 2022-23"
S2E_PER_HEAD = f"PER ADULT, THE TOP 10% AVERAGE ≈ {round(wil_top10_to_bottom50)}× THE BOTTOM 50% AVERAGE · {COMPUTED}"
assert round(wil_top10_to_bottom50) == 19
S2E_WIR = SRC_WIR
assert WIR_2026["top10_share_2024"] == 58

# ---------------------------------------------------------------- 2F · ANSWER B (lines 39-40)
S2F_HEAD = "SALARIED JOB GROUPS"
S2F_SUB = f"{S2B_BELOW} UNDER THE {rs(S2B_AVG)} AVERAGE · PLFS 2025 · TABLE 51"
ANSWER_B = ("B · ANSWERED", "AVERAGE ≠ TYPICAL")
S2F_NEXT = "NEXT: III · NOMINAL VS REAL"
assert CHAPTERS[3][1] == "NOMINAL VS REAL"

# ---------------------------------------------------------------- chapter III: the index (2022 = 100) and the real figures
YEARS = (2022, 2023, 2024, 2025)
PAY = {y: REGULAR_MONTHLY[y]["p"] for y in YEARS}
PAY_IDX = {y: PAY[y] / PAY[2022] * 100 for y in YEARS}
CPI_IDX = {y: cpi_year[y] / cpi_year[2022] * 100 for y in YEARS}
assert [round(PAY_IDX[y], 1) for y in YEARS] == [100.0, 105.7, 111.1, 117.5]
assert [round(CPI_IDX[y], 1) for y in YEARS] == [100.0, 105.7, 110.9, 113.3]
SRC_PAY = f"PLFS ANNUAL REPORT 2025 · STATEMENT 11 · RELEASED {dmy(SURVEY_2025['released'])}"

# 3A · the salaried average, 2022 -> 2024 (lines 41-42)
S3A_HEAD = "REGULAR WAGE/SALARIED · AVERAGE ₹ / MONTH"
S3A_COLS = [(str(y), PAY[y], rs(PAY[y]), "= 100" if y == 2022 else _idx(PAY_IDX[y])) for y in (2022, 2023, 2024)]
assert [c_[2] for c_ in S3A_COLS] == ["₹19,316", "₹20,408", "₹21,455"]
S3A_UP = _sgn(real[(2022, 2024)]["nominal"] * 100)
S3A_UP_SUB = ("2022 TO 2024", COMPUTED)
assert S3A_UP == "+11.1%"
S3A_IDX = f"INDEX, 2022 = 100 · {COMPUTED}"
S3A_SPAN = ("2022-2024:", "SAME SURVEY DESIGN")
S3A_TICKS = [(v, rs(v)) for v in (0, 10_000, 20_000)]
S3A_MONTH = ("1 MONTH", "PRECEDING CALENDAR MONTH")

# 3B · pay vs prices, one index (lines 43-47)
S3B_HEAD = f"PAY VS PRICES · INDEX, 2022 = 100, {COMPUTED}"
S3B_TICKS = [(v, str(v)) for v in (100, 105, 110, 115, 120)]
S3B_PAY = "PAY"
S3B_PAY_SUB = "SALARIED AVERAGE"
S3B_CPI = "PRICES"
S3B_CPI_SUB = "CPI, YEAR AVERAGE"
S3B_PAY_PTS = {y: _idx(PAY_IDX[y]) for y in YEARS}
S3B_CPI_PTS = {y: _idx(CPI_IDX[y]) for y in YEARS}
S3B_UP_PAY = S3A_UP
S3B_UP_CPI = _sgn(real[(2022, 2024)]["prices"] * 100)
assert S3B_UP_CPI == "+10.9%"
S3B_REAL = f"REAL {_sgn(real[(2022, 2024)]['real'] * 100)}"
S3B_REAL_SUB = (f"PAY {S3B_UP_PAY} VS PRICES {S3B_UP_CPI}", f"2022-24 · {COMPUTED}")
assert S3B_REAL == "REAL +0.2%"
S3B_LOUPE = "× 6 MAGNIFIED"
S3B_LOUPE_MAG = 6
S3B_NEW = "2025 · NEW SURVEY DESIGN"
S3B_UP25_PAY = _sgn(real[(2024, 2025)]["nominal"] * 100)
S3B_UP25_CPI = _sgn(real[(2024, 2025)]["prices"] * 100)
assert (S3B_UP25_PAY, S3B_UP25_CPI) == ("+5.8%", "+2.2%")
_oct = (CPI_COMBINED[2025][9] / CPI_COMBINED[2024][9] - 1) * 100
assert round(_oct, 2) == CPI_INFLATION_OCT_2025 == 0.25                # MoSPI CPI: Oct 2025 vs Oct 2024
S3B_OCT = ("OCT 2025", f"PRICES +{CPI_INFLATION_OCT_2025:.2f}% ON OCT 2024", "THE LOWEST IN THIS PERIOD")
S3B_REAL25 = f"REAL {_sgn(real[(2024, 2025)]['real'] * 100)} IN 2025"
S3B_REAL25_SUB = (f"{S3B_UP25_PAY} PAY VS {S3B_UP25_CPI} PRICES", COMPUTED)
assert S3B_REAL25 == "REAL +3.5% IN 2025"
S3B_NOTCOMP = "NOT STRICTLY COMPARABLE"                                 # line 47 says "may not be strictly comparable": not typed
assert "may not be strictly comparable" in _DOC and "STRICTLY COMPARABLE" in NOT_COMPARABLE
S3B_SRC = f"PAY: PLFS 2025 · STATEMENT 11 · PRICES: {SRC_CPI}"

# 3C · 2022's pay at 2025 prices (line 48)
S3C_HEAD = "2022'S PAY AT 2025 PRICES"
S3C_ROWS = (("2022 · AS PAID", rs(r22["p"])), ("2022 PAY · AT 2025 PRICES", rs(salary_2022_in_2025_rupees)),
            ("2025 · AS PAID", rs(r25["p"])))
assert [r_[1] for r_ in S3C_ROWS] == ["₹19,316", "₹21,889", "₹22,699"]
S3C_CALC = f"{rs(r22['p'])} × {cpi_year[2025]:.2f} ÷ {cpi_year[2022]:.2f} (CPI 2025 ÷ CPI 2022) · {COMPUTED}"
assert S3C_CALC.startswith("₹19,316 × 195.08 ÷ 172.15")
S3C_PARTS = ("PRICES", "REAL")
S3C_NEW = f"2025: NEW DESIGN · {S3B_NOTCOMP}"
S3C_TICKS = [(v, rs(v)) for v in (0, 10_000, 20_000)]
S3C_NOTE = f"{MEASURE['sal']} · ONE SCALE FROM ₹0 · {SRC_CPI}"
assert salary_2022_in_2025_rupees - r22["p"] > r25["p"] - salary_2022_in_2025_rupees      # the price part is the larger part

# 3D · six years on, rural and urban separately (lines 49-51)
S3D_HEAD = "SIX YEARS ON · AFTER PRICES"
S3D_SUB = "JUL-SEP 2017 VS JUL-SEP 2023 · RURAL AND URBAN SEPARATELY · OLD DESIGN"
S3D_SRC = f"{SRC_OLD} · REAL CHANGE {COMPUTED}"
S3D_CPI = "EACH PAIR DEFLATED BY MOSPI CPI (2012 = 100), RURAL OR URBAN, JUL-SEP AVERAGES"
S3D_PANELS = []
for _w, _k in (("sal", "regular"), ("se", "self"), ("cas", "casual")):
    _bars = []
    for _area in ("rural", "urban"):
        _e17, _e23 = QUARTER_JUL_SEP[f"{_k}_{_area}"]
        _bars.append(dict(area=_area.upper(), real=six_year[f"{_k}_{_area}"]["real"] * 100,
                          lab=_sgn(six_year[f"{_k}_{_area}"]["real"] * 100), y17=f"2017 {rs(_e17)}", y23=f"2023 {rs(_e23)}"))
    S3D_PANELS.append(dict(key=_w, name=WORLDS[_w], measure=MEASURE[_w], bars=_bars))
assert [b["lab"] for p in S3D_PANELS for b in p["bars"]] == ["+0.4%", "+1.7%", "\u22121.7%", "\u22124.1%", "+22.4%", "+21.7%"]
S3D_VERDICT = dict(sal="ROUGHLY FLAT", se="SLIGHTLY DOWN", cas="UP ≈ 22% · LOW BASE")
assert all(abs(b["real"]) < 2 for b in S3D_PANELS[0]["bars"]) and all(b["real"] < 0 for b in S3D_PANELS[1]["bars"])
assert all(round(b["real"]) == 22 for b in S3D_PANELS[2]["bars"])
assert S3D_PANELS[2]["bars"][1]["y17"] == "2017 ₹294" and S3D_PANELS[2]["bars"][1]["y23"] == "2023 ₹497"

# 3E · the IHD-ILO finding (line 52)
S3E_CARD_HEAD = "IHD AND ILO · INDIA EMPLOYMENT REPORT 2024 · MAR 2024"
S3E_CARD = _card(["While wages of casual labourers maintained a modest upward trend during",
                  "2012-22, real wages of regular workers either remained stagnant or declined."])
S3E_HEAD = "THREE LOOKS AT THE YEARS"
S3E_YEARS = tuple(range(2012, 2026))
S3E_SPANS = (("IHD-ILO REPORT · 2012-22", 2012.0, 2023.0, False),                 # year units: a year runs yr .. yr + 1
             ("OLDER SURVEY · JUL-SEP 2017 AND JUL-SEP 2023", 2017.625, 2023.625, True),   # two quarters (points, mid Jul-Sep)
             ("PLFS CALENDAR YEARS · 2022-2025 · 2025: NEW DESIGN", 2022.0, 2026.0, False))
assert "2012-22" in SRC_ILO

# 3F · ANSWER C (lines 53-54)
S3F_HEAD = "PAY VS PRICES · 2022 = 100"
ANSWER_C = ("C · ANSWERED", f"2022-24: {S3B_REAL} · 2025: {_sgn(real[(2024, 2025)]['real'] * 100)}")
S3F_SUB = f"{COMPUTED} · 2025: NEW DESIGN"
S3F_NEXT = "NEXT: IV · WHAT MOVES EARNINGS"
assert CHAPTERS[4][1] == "WHAT MOVES EARNINGS" and ANSWER_C[1] == "2022-24: REAL +0.2% · 2025: +3.5%"

# ---------------------------------------------------------------- U2 (the payoff plates after II): stage 1's accent plate repeated line
# 39 word for word ("a few high figures lift it"); the override says it another way, with no figure
PAYOFF_OVERRIDE = {2: ("CLOSED · II · AVERAGE VS TYPICAL", "AVERAGE ≠ TYPICAL", "THE TOP LIFTS THE AVERAGE")}
assert "a few high figures lift it" in PAYOFF[2][2].lower()
