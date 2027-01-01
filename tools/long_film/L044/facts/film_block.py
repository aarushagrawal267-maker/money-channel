# ======================================================================================================================
# ============================== THE FILM BLOCK (stage 1, 1 Jan 2027 UTC): everything the film shows or says ===========
# Built ONLY from the MODEL BLOCK above (no new research). Every string that carries a figure is computed and asserted
# here; chapters read them as F.NAME. Later stages add their own blocks below this one (above the "later stages" line).
# ======================================================================================================================

_DOC = " ".join(__doc__.split())          # the docstring with its line breaks closed up (quotes span lines)
_SRC_TEXT = " ".join((CARE + LEFT_OUT + STORY + PHOTOS).split())
AIR_DATE = date(2027, 2, 15)             # Mon 15 Feb 2027, 23:30 IST (= 18:00 UTC)


def grp(n):
    """Indian digit grouping: 1947452 -> '19,47,452'; 12005 -> '12,005'"""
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


def rs(n, d=0):
    """'₹12,005' (Indian grouping); d=2: '₹3.50'"""
    if d:
        return f"₹{n:.{d}f}"
    return "₹" + grp(n)


def cr(n):
    """'₹2,520 CRORE' from a figure already in crore"""
    return f"₹{grp(n)} CRORE"


def pct(x, d=0):
    """'36%' from a fraction"""
    return f"{x * 100:.{d}f}%"


_MON = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
_DAY = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]


def dmy(d, day=False):
    """'28 MAY 2026' (day=True: 'THU 28 MAY 2026')"""
    s = f"{d.day} {_MON[d.month - 1]} {d.year}"
    return (_DAY[d.weekday()] + " " + s) if day else s


def my(d):
    """'DEC 2007'"""
    return f"{_MON[d.month - 1]} {d.year}"


assert grp(1_947_452) == "19,47,452" and grp(12_005) == "12,005" and grp(453) == "453" and rs(7_091) == "₹7,091"
assert rs(LAUNCH_HIGH, 2) == "₹3.50" and cr(FY26["soda_ash"]) == "₹2,520 CRORE" and cr(FY26["soaps_detergents"]) == "₹1,846 CRORE"
assert dmy(FY26["report_date"], True) == "THU 28 MAY 2026" and dmy(AIR_DATE, True) == "MON 15 FEB 2027"
assert my(SVM["completed"]) == "DEC 2007" and pct(soda_share) == "36%"

# ---------------------------------------------------------------- honesty labels (on screen)
EDUCATION = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
COMPUTED = "COMPUTED"
RECREATION = "RECREATION · REAL WORDS"
CONSO = "CONSOLIDATED · THE GROUP, INCL. US AND PHARMA"
STANDALONE = "STANDALONE · THE INDIA COMPANY"

# ---------------------------------------------------------------- the dated labels (THE DATE RULE: every "today" figure)
SRC_AR26 = f"NIRMA LTD · FY2025-26 · ANNUAL REPORT, {dmy(FY26['report_date'])}"       # "... ANNUAL REPORT, 28 MAY 2026"
SRC_H1 = f"APR-SEP 2026 · RESULTS OF {dmy(H1_FY27['approved'])}"                     # "APR-SEP 2026 · RESULTS OF 5 NOV 2026"
SRC_NUVOCO = "NUVOCO · FY2025-26 (REPORTED 12 OCT 2026)"
SRC_HUL = f"HUL · FY2025-26 · {dmy(HUL_FY26['released'])}"                          # "HUL · FY2025-26 · 30 APR 2026"
SRC_WHEEL = "WHEEL 1 KG MRP · AS REPORTED 10 NOV 2026"
SRC_WEB = f"NIRMA.CO.IN · READ {dmy(WEBSITE_TODAY['read'])}"                        # "NIRMA.CO.IN · READ 31 DEC 2026"
SRC_CPI = "COMPUTED · WORLD BANK CPI FOR INDIA, 1969 → 2025"
SRC_FX = "COMPUTED · 2016 AVERAGE RATE"
assert SRC_AR26 == "NIRMA LTD · FY2025-26 · ANNUAL REPORT, 28 MAY 2026" and SRC_H1 == "APR-SEP 2026 · RESULTS OF 5 NOV 2026"
assert SRC_HUL == "HUL · FY2025-26 · 30 APR 2026" and SRC_WEB == "NIRMA.CO.IN · READ 31 DEC 2026"
assert "12 Oct 2026" in _DOC and "10 Nov 2026" in _DOC and "World Bank WDI API" in _DOC and HUL_FY26["released"] == date(2026, 4, 30)
assert CPI_INDIA[1969] and CPI_INDIA[2025] and 2016 in RS_PER_USD

# ---------------------------------------------------------------- THE UNITS (the salt works' motifs)
UNIT = "1 POUCH = 1 KILO"                          # every price in the film is for one kilo (stencilled in 1A)
UNIT_SUB = "EVERY PRICE HERE IS FOR ONE KILO"
UNIT_PAN = "1 PAN = ₹100 CRORE OF SALES A YEAR"    # (for stages 2-4: the salt-pan grid of revenue, e.g. FY26's 71 pans)
PAN_CR = 100
assert FY26["standalone_rs_crore"] / PAN_CR > 70 and FY26["soda_ash"] / PAN_CR > FY26["soaps_detergents"] / PAN_CR

# ---------------------------------------------------------------- the tin boards (J: chapter titles) and the payoff boards (U)
CHAPTERS = {
    1: ("I", "A PREMIUM-ONLY MARKET", "1959 – 1969 · SURF · THE 1968 STANDARD · ₹13 A KILO"),
    2: ("II", "CHEAP BY DESIGN", "1969 – 1981 · PROCESS · POUCH · SELLING · RULES"),
    3: ("III", "THE GIANT'S ANSWER", "THE 1980s – c.2001 · WHEEL · COSTS REBUILT · 38% EACH"),
    4: ("IV", "MAKING THE INGREDIENTS", "1987 – 2005 · LAB · SODA ASH · SALT PANS"),
    5: ("V", "TWO COUNTRIES AND CEMENT", "2007 – 2026 · CALIFORNIA · CEMENT · FY2025-26"),
    6: ("VI", "WHAT CHEAP COSTS", "2026 · RIVALS · THE US BILL · FOUR OBSERVATIONS"),
}
PAYOFF = {   # (kicker, line, accent) painted on the U board as each chapter closes (drafts: a later stage may override one with
             # PAYOFF_OVERRIDE.update({n: (...)}) in its own block)
    1: ("CLOSED · I · THE MARKET", "PREMIUM ONLY · BIG PLANTS · ₹13 A KILO", "A SEGMENT LEFT OUT"),
    2: ("CLOSED · II · CHEAP BY DESIGN", "PROCESS · POUCH · SELLING · RULES", "A LOW PRICE ON A LOW COST"),
    3: ("CLOSED · III · THE ANSWER", "WHEEL · DECENTRALISED · COSTS REBUILT", "40% (1997) → 38% EACH (c.2001)"),
    4: ("CLOSED · IV · INGREDIENTS", "LAB · SODA ASH · SALT PANS", "ITS OWN RAW MATERIALS"),
    5: ("CLOSED · V · FY2025-26 · STANDALONE", f"SODA ASH {cr(FY26['soda_ash'])}", f"POWDER AND SOAP {cr(FY26['soaps_detergents'])}"),
    6: ("CLOSED · VI · WHAT CHEAP COSTS", "A LOW PRICE NEEDS A LOW COST", "FOR EDUCATION ONLY"),
}
PAYOFF_OVERRIDE = {}
LEGEND = ("PENNY TO BILLION · L044 · THE SALT WORKS AT NOON",
          "ONE ROW OF PANS PER CHAPTER · ROSE = THE KEY FIGURE",
          f"{UNIT} · {UNIT_PAN}")
assert FY26["soda_ash"] > FY26["soaps_detergents"] and "38 percent market share each" in _DOC and MARKET_SHARE["1997"][0] == 40

# ---------------------------------------------------------------- the open loops (1C's four tin plates; answered in II, III, IV-V, VI)
LOOPS = {   # letter, line 1, line 2, answer line (rule 5: none repeats 3 spoken words of lines 10-13)
    "A": ("A", "PRICE", "OR COST?", "ANSWER: CHAPTER II"),
    "B": ("B", "THE GIANT'S", "REPLY?", "ANSWER: CHAPTER III"),
    "C": ("C", "SODA ASH IN", "CALIFORNIA?", "ANSWER: IV AND V"),
    "D": ("D", "CHEAP:", "DID IT LAST?", "ANSWER: CHAPTER VI"),
}

# ======================================================================== chapter I's strings (stations 1A .. 1F)
# 1A · THE HOOK: two troughs on ONE linear price axis, ₹0-14 a kilo (TRUE_SCALE "HOOK: price per kilo, 1969")
A_AXIS_MAX = 14
A_TICKS = [(v, f"₹{v}") for v in range(0, A_AXIS_MAX + 1, 2)]
A_HEAD = "ONE KILO · 1969"
A_LO = rs(LAUNCH_LOW)                                   # "₹3"    (line 1, "three")
A_LO_SRC = ("NIRMA'S OWN SITE", "OUTLOOK, 2017")
A_HI = rs(LAUNCH_HIGH, 2)                               # "₹3.50" (line 2, "fifty")
A_HI_SRC = ("OUTLOOK, 1997", "BUSINESS TODAY")
A_CHEAP = rs(CHEAPEST_BRAND_RS_PER_KG)                  # "₹13"   (line 3, "thirteen")
A_CHEAP_LAB = ("CHEAPEST BRAND · 1969", "NIRMA'S SITE · OUTLOOK, 1997")
A_POUCH_TAG = ("HOME-MADE",)                           # the plain pouch's typed tag (no price: the price lands on the axis)
A_CARTON_TAG = ("BRANDED",)                            # the plain carton's typed tag
A_QUARTER = "≈ ¼"                                       # line 4 ("quarter")
A_QUARTER_SUB = f"₹3–₹3.50 = {share_low * 100:.0f}–{share_high * 100:.0f}% OF ₹13 · COMPUTED"    # "₹3–₹3.50 = 23–27% OF ₹13 · COMPUTED"
A_QUESTION = ("CHEAP — AND STILL", "IN BUSINESS?")       # line 5 (stencilled; rule 5: not "stay in business")
A_UNIT = f"{UNIT} · {UNIT_SUB}"                          # "1 POUCH = 1 KILO · EVERY PRICE HERE IS FOR ONE KILO"
assert A_LO == "₹3" and A_HI == "₹3.50" and A_CHEAP == "₹13" and LAUNCH_LOW == 3.0 and START_YEAR == 1969
assert A_QUARTER_SUB == "₹3–₹3.50 = 23–27% OF ₹13 · COMPUTED"
assert 0.2 < share_low < share_high < 0.3                               # line 4: "roughly a quarter of the price"
assert "Rs. 3 per kg" in _DOC and "Rs 3.50 per kg" in _DOC and "Rs. 13 per kg" in _DOC and "Rs 3 per kg: launch price" in _DOC

# 1B · REAL TERMS: one linear axis ₹0-700 a kilo (TRUE_SCALE "REAL TERMS: 1969 prices in 2025 rupees vs a kilo today")
B_AXIS_MAX = 700
B_TICKS = [(v, f"₹{v}") for v in range(0, B_AXIS_MAX + 1, 100)]
B_HEAD = "THE SAME KILOS · AT 2025 PRICES"
B_CPI = SRC_CPI                                          # "COMPUTED · WORLD BANK CPI FOR INDIA, 1969 → 2025"
B_CPI_X = f"PRICES × {cpi_x:.1f} SINCE 1969"             # "PRICES × 53.3 SINCE 1969"
B_LO = rs(launch_low_2025)                              # "₹160" (from ₹3)      line 6 "sixty"
B_HI = rs(launch_high_2025)                             # "₹186" (from ₹3.50)   line 6 "eighty-six"
B_LO_SUB = "FROM ₹3"
B_HI_SUB = "FROM ₹3.50"
B_CHEAP = f"≈ ₹{round(cheapest_2025, -1):.0f}"   # "≈ ₹690" (from ₹13, shown; not spoken)
B_CHEAP_SUB = "FROM ₹13"
B_NOW = rs(WHEEL["mrp_1kg_nov2026"])                   # "₹93"  line 7 "ninety-three"
B_NOW_LAB = ("A MASS-MARKET KILO", SRC_WHEEL)           # "WHEEL 1 KG MRP · AS REPORTED 10 NOV 2026"
B_TWICE = "≈ 2×"                                        # line 8 "twice"
B_TWICE_SUB = (f"₹186 ÷ ₹93 = {then_vs_wheel_high:.1f} · ₹160 ÷ ₹93 = {then_vs_wheel_low:.1f}", "REAL TERMS · COMPUTED")
B_CAVEAT = ("NOT THE SAME PRODUCT OR PACK", "CPI TO 2025 ONLY · 57 YEARS")     # line 9 (rule 5: not "different products and")
B_PLATE = [B_CPI_X, "WORLD BANK CPI, INDIA", "1969 → 2025 · COMPUTED", "NOT THE SAME PRODUCT", "OR PACK · CPI TO 2025"]
assert B_CPI == "COMPUTED · WORLD BANK CPI FOR INDIA, 1969 → 2025" and B_CAVEAT[0] == " ".join(B_PLATE[3:4] + ["OR PACK"])
assert B_LO == "₹160" and B_HI == "₹186" and B_CHEAP == "≈ ₹690" and B_NOW == "₹93" and B_CPI_X == "PRICES × 53.3 SINCE 1969"
assert B_TWICE_SUB[0] == "₹186 ÷ ₹93 = 2.0 · ₹160 ÷ ₹93 = 1.7"
assert round(launch_low_2025) == 160 and round(launch_high_2025) == 186           # line 6: "about ₹160 to ₹186 in 2025 rupees"
assert WHEEL["mrp_1kg_nov2026"] == 93                                             # line 7: "reported at ₹93" (10 Nov 2026)
assert 1.6 < then_vs_wheel_low < then_vs_wheel_high < 2.05                        # line 8: "nearly twice as much" (1.7x-2.0x)
assert 2026 - START_YEAR == 57                                                    # lines 9, 92: "fifty-seven years"
assert abs(2 * WHEEL["mrp_1kg_nov2026"] - launch_high_2025) < 1                  # 1B's picture: two ₹93 columns = the ₹186 column

# 1C · FOUR OPEN QUESTIONS (lines 10-14)
C_HEAD = "FOUR OPEN QUESTIONS"
C_NEXT = "NEXT: THE MARKET, 1959 – 1969"
assert SVM["state"] == "California"                                              # line 12: "a soda ash works in a California desert"

# 1D · A PREMIUM-ONLY MARKET (lines 15-17)
D_HEAD = "THE MARKET BEFORE 1969"
D_SURF = (str(SURF_LAUNCH), "SURF LAUNCHED", "HUL CHRONOLOGY")                   # line 15 ("fifty-nine")
D_REC_HEAD = "NIRMA LTD · OUR HISTORY (WEBSITE)"
D_REC = [("It was way back in ‘60s and ‘70s, where the domestic detergent market had only premium segment, with very few "
          "players and was dominated by MNCs.")]
D_REC_FOOT = f"{RECREATION} · {SRC_WEB}"
D_YEARS = [1959, 1969]                                                          # the painted year line 1959 ... 1969
assert SURF_LAUNCH == 1959 and "1959 Surf launched." in _DOC                    # line 15
assert D_REC[0] in _DOC and MARKET_1960S in D_REC[0]                             # lines 16-17: the company's own words

# 1E · THE 1968 STANDARD (lines 18-20)
E_HEAD = "THE FIRST STANDARD · 1968"
E_REC_HEAD = "BUREAU OF INDIAN STANDARDS · IS 4955 · FOREWORD"
E_REC = [QUOTES["is4955"][0]]                          # "This Indian Standard was originally published in 1968 and it covered ..."
E_REC_FOOT = "RECREATION · IS 4955:2001 · DEC 2001"
E_TOWER = ("SPRAY TOWER", "GENERIC DIAGRAM")             # line 19
E_TOWER_PARTS = ("HOT SLURRY IN", "HOT AIR", "POWDER OUT")
E_PLANT = "LARGE-SCALE PLANTS"
E_SOAP = ("SOAP PRICES", "CONTROLLED INFORMALLY", f"{SOAP_PRICE_CONTROL[0]} – {SOAP_PRICE_CONTROL[1]}", "HUL CHRONOLOGY")   # line 20
assert IS4955["first"] == 1968 and E_REC[0].startswith("This Indian Standard was originally published in 1968")
assert SOAP_PRICE_CONTROL == (1968, 1974) and "informal price control on soap" in _DOC
assert "spray dried powders produced by large scale sector" in E_REC[0]

# 1F · A SEGMENT LEFT OUT (lines 21-22)
F_HEAD = "A SEGMENT LEFT OUT"
F_REC_HEAD = "DARDEN · HLL AND PROJECT STING · 3 SEP 2004"
F_REC = ["primarily because Nirma is being distributed and sold to this previously ignored market segment."]   # the second run
F_REC_SHOWN = "“… " + F_REC[0] + "”"                     # on the card: the run in quotes, an ellipsis where the sentence began
F_REC_FOOT = "RECREATION · CASE ABSTRACT, READ 31 DEC 2026"
F_PAN = ("1969 · AHMEDABAD", "A MIXING PAN · GENERIC")                           # line 22
F_NEXT = "NEXT: II · CHEAP BY DESIGN"
assert all(q in _DOC for q in F_REC) and "Darden" in _DOC and "3 Sep 2004" in _DOC          # line 21 (2004)
assert FOUNDER["degree"].startswith("B.Sc. chemistry") and "Department of Mining and Geology" in FOUNDER["job_1969"]   # line 22

# ======================================================================== what the VOICE says in chapters II-VI (asserted now;
# the voice is frozen after stage 1). Line numbers in the comments.
assert FOUNDER["name"].startswith("Karsanbhai") and "Mining and Geology" in _DOC                       # 23
assert DOOR_TO_DOOR["packets_a_day"] == (15, 20) and DOOR_TO_DOOR["by"] == "bicycle"                  # 24 (as Business Today tells it)
assert "money back" in DOOR_TO_DOOR["guarantee"]                                                      # 25 (The Better India)
assert "indigenous process, packaging and low-profiled marketing" in QUOTES["nirma_how"][0]            # 26
assert "a new product formulation, low-cost manufacturing process" in _DOC                           # 27 (Prahalad & Hart)
assert PACKAGING_1997 == "plastic pouches"                                                            # 28 (Outlook)
assert JINGLE["first_aired"] == "late 1970s" and JINGLE["title_phrase"] == "Washing powder Nirma"     # 29
assert IS4955["dry_mix_grade_added"] == 1978                                                          # 30
assert COURT_1981["decided"].year == 1981 and COURT_1981["court"] == "Gujarat High Court"            # 31
assert COURT_1981["case"].startswith("Nirma Chemical Works & Ors.")                                  # 32
assert "overtakes the long-time market leader, Hindustan Lever" in QUOTES["insead"][0]               # 35 (INSEAD 2002, on screen)
assert "in typical MNC fashion, initially dismissed Nirma's strategy" in QUOTES["hll_dismissed"][0]  # 36
assert "STING" in PROJECT_STING and "Darden" in PROJECT_STING                                         # 37
assert WHEEL["launched"] == "the 1980s"                                                               # 38
assert "rivers and public water" in WHEEL["design"] and "oil to water" in WHEEL["design"]             # 39
assert "decentralised" in WHEEL["made_and_sold"] and "cost structure" in WHEEL["made_and_sold"]       # 40-41
assert MARKET_SHARE["1997"][0] == 40 and MARKET_SHARE["c.2001"][:2] == (38, 38)                      # 43-44
assert WHEEL["households_claim"] == 167 * M                                                           # 46 (HUL's claim, undated)
assert PLANTS[1987] == "detergent cake" and "bathing soap" in PLANTS[1990]                            # 48
assert LISTED["BSE"] == date(1994, 4, 4)                                                              # 49 (a date only)
assert DETERGENT_MARKET_1997["nirma_tonnes_a_year"] == 7 * LAKH                                       # 50 ("over seven lakh tonnes")
assert QUOTES["backward_integration"][0] == "I had backward integration in mind from day one."       # 51 (his only quote)
assert "18 months" in PLANTS[1997] or "18 months" in _DOC                                             # 54 ("in eighteen months")
assert "Kalatalav" in PLANTS[1997] and "salt" in _DOC                                                 # 55
assert 2005 in PLANTS and "Porbandar" in PLANTS[2005]                                                 # 57
assert "including its competitors" in QUOTES["captive"][0]                                           # 58
assert CAPACITY["soda ash, t/day"]["today, Kalatalav + Porbandar (undated page)"][0] == 4_000        # 59 (website, read 31 Dec 2026)
assert SVM["completed"] == date(2007, 12, 27) and SVM["state"] == "California"                       # 61
assert len(SVM["plants"]) == 3 and SVM["railway_miles"] == 30 and "not disclosed" in SVM["price"]    # 62
assert DELISTED["BSE"] == date(2012, 3, 28)                                                           # 63 (a date only)
assert CEMENT["nimbol_start"] == 2014 and CEMENT["nimbol_mmtpa"] == 2.3                              # 64
assert CEMENT["lafarge_deal"].year == 2016 and CEMENT["lafarge_mtpa"] == 11                          # 65
assert CEMENT["lafarge_ev_usd"] == 1.4e9 and round(lafarge_rs_crore, -2) == 9_400                    # 66 (COMPUTED, 2016 average rate)
assert CEMENT["listed"] == date(2021, 8, 23) and CEMENT["renamed_nuvoco"] == 2017                    # 67
assert ALIVUS["acquired"].year == 2024 and ALIVUS["stake_pct"] > 50                                   # 68 ("bought control")
assert CEMENT["capacity_mmtpa"]["FY2025-26"] == 27                                                    # 69 (FY2025-26, reported 12 Oct 2026)
assert FY26["report_date"] == date(2026, 5, 28)                                                       # 70
assert FY26["consolidated_rs_crore"] == 12_005                                                        # 71 (consolidated)
assert FY26["standalone_rs_crore"] == 7_091                                                           # 72 (standalone)
assert FY26["soda_ash"] == 2_520 and FY26["soaps_detergents"] == 1_846                               # 73 (standalone)
assert QUOTES["economy_segment"][1].startswith("Nirma Ltd") and "unorganized players" in QUOTES["economy_segment"][0]   # 77
assert round(SVM["impairment_fy26_rs_crore"]) == 533                                                  # 79 (FY26)
assert round(SVM["fy26_turnover_rs_crore"]) == 2_371 and round(SVM["fy26_loss_after_tax_rs_crore"]) == 211    # 80 (FY26, AOC-1)
assert round(SVM["guarantee_provision_q2fy27_rs_crore"]) == 346                                       # 81 (Jul-Sep 2026)
assert "earthquake in 2019" in _DOC and "regulatory environment in California" in _DOC                # 82 (the company's words)
assert H1_FY27["approved"] == date(2026, 11, 5)                                                       # 83 ("as of the November 2026 results")
assert "phosphate" in _DOC and "Indian Institute of Science" in _DOC                                 # 84 (IISc, March 2017: general)
assert DEMERGER_2026["approved"] == date(2026, 4, 15) and DEMERGER_2026["withdrawn"] == date(2026, 8, 25)      # 85
assert "change in business priorities" in _DOC                                                        # 86
assert 2026 - START_YEAR == 57 and WHEEL["mrp_1kg_nov2026"] == 93                                     # 92
assert FY26["soda_ash"] > FY26["soaps_detergents"]                                                    # 93 ("outsold the powder")
