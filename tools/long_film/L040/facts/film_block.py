# ======================================================================================================================
# ================================ THE FILM BLOCK (stage 1, 31 Dec 2026): everything the film shows or says ===========
# Built ONLY from the MODEL BLOCK above (no new research). Every string that carries a figure is computed and asserted
# here; chapters read them as F.NAME. Later stages add their own blocks below this one (above the "later stages" line).
# ======================================================================================================================

_DOC = " ".join(__doc__.split())          # the docstring with its line breaks closed up (quotes span lines)


def grp(n):
    """Indian digit grouping: 124000 -> '1,24,000'; 727846 -> '7,27,846'"""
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


_MON = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
_DAY = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]


def dmy(d, day=False):
    """'4 JAN 1946' (day=True: 'FRI 4 JAN 1946')"""
    s = f"{d.day} {_MON[d.month - 1]} {d.year}"
    return (_DAY[d.weekday()] + " " + s) if day else s


assert grp(124_000) == "1,24,000" and grp(727_846) == "7,27,846" and grp(18_600) == "18,600" and grp(250) == "250"
assert dmy(SAMARKHA_MEETING, True) == "FRI 4 JAN 1946" and dmy(REGISTERED, True) == "SAT 14 DEC 1946"
assert dmy(PLANT_1955["completed"], True) == "MON 31 OCT 1955"

# ---------------------------------------------------------------- honesty labels (on screen)
RECREATION = "RECREATION · REAL WORDS"
COMPUTED = "COMPUTED"
NOMINAL = "ALL ₹ FIGURES NOMINAL UNLESS MARKED COMPUTED"
EDUCATION = "FOR EDUCATION ONLY"
NOT_LISTED = "AMUL IS A CO-OPERATIVE, NOT A LISTED COMPANY"
DRAWN = "DRAWN CANS ARE GENERIC · NO BRAND"
ILLUSTRATION = "ILLUSTRATION"
NOT_TO_SCALE = "NOT TO SCALE"

# ---------------------------------------------------------------- the dated "today" labels (THE DATE RULE)
SRC_FY26 = "FY2025-26 · GCMMF · 5 APR 2026"                     # sales 73,450 cr; brand > 1 lakh cr; 3.6M farmers; 31M L/day; 18 unions
SRC_BAHS = "BAHS 2026 · RELEASED 26 NOV 2026"                  # 253.81 MT; 492 g/day
SRC_80 = "GCMMF STATEMENT · 11 NOV 2026"                       # the 80% share (its own figure)
SRC_WEB = "AMUL.COM · READ 31 DEC 2026"                        # undated website figures (18,600 societies)
SRC_HIST = "AMUL DAIRY · HISTORY PAGE"                         # [AMULDAIRY-HIST] (undated page, read 31 Dec 2026)
SRC_NDDB = "NDDB"
SRC_KURIEN04 = "V. KURIEN · WORLD BANK CASE STUDY · MAY 2004"
SRC_PIB22 = "PIB · 7 SEP 2022"
SRC_DAHD = "DAHD YEAR-END REVIEW · DD NEWS · 16 DEC 2026"
SRC_WB98 = "WORLD BANK OED · 1998"
SRC_TIF19 = "S. NARAYANAN · THE INDIA FORUM · 2 DEC 2019"
SRC_FAT = "AS REPORTED · DESHGUJARAT · 2 DEC 2026"
SRC_UNI06 = "UNI · 20 MAR 2006"
SRC_CPI = "COMPUTED · CPI, WORLD BANK"
assert FY26["released"] == date(2026, 4, 5) and AMUL_WEB["read"] == date(2026, 12, 31)
assert CONSUMER_PRICE_NOV26["effective"] == date(2026, 11, 12)          # the statement itself: 11 Nov 2026 [GCMMF-PRICE-NOV26]
assert "11 Nov 2026" in QUOTES["gcmmf_80pct_2026"][2]

# ---------------------------------------------------------------- THE UNIT: ONE CAN = 250 LITRES; ONE POOL = 10,000 CANS
CAN_L = START["litres_a_day"]                                   # one drawn can = the whole June 1948 day (about 250 litres)
POOL_CANS = int(OLYMPIC_POOL_L / CAN_L)                         # 10,000 cans fill one Olympic pool (50 x 25 x 2 m)
CANS_TODAY = FY26["litres_a_day"] / CAN_L                       # 1,24,000 cans a day (FY2025-26)
POOLS_TODAY = FY26["litres_a_day"] / OLYMPIC_POOL_L             # 12.4 pools a day
CANS_END_1948 = START["litres_end_1948"] / CAN_L                # 20 cans (end of 1948)
CAN_M2 = OLYMPIC_POOL_L / 1000 / 2.0 / POOL_CANS                # at a pool's 2 m depth, one can's 250 litres cover 0.125 m2
CAN_SIDE_M = CAN_M2 ** 0.5                                      # a square 0.354 m on a side (the hook's true-scale tile)
assert CAN_L == 250 and POOL_CANS == 10_000 and CANS_TODAY == hook_ratio == 124_000 and round(POOLS_TODAY, 1) == 12.4
assert CANS_END_1948 == 20 == growth_1948 and abs(CAN_M2 - 0.125) < 1e-9 and round(CAN_SIDE_M, 3) == 0.354
assert abs(50 * 25 * 2 * 1000 - OLYMPIC_POOL_L) < 1e-6                 # 50 m x 25 m x 2 m = 2,500,000 litres
UNIT_CAN = "1 CAN = 250 LITRES"
UNIT_CAN_SUB = "THE WHOLE DAY OF JUNE 1948"
UNIT_POOL = "1 POOL = 10,000 CANS"
UNIT_POOL_SUB = "OLYMPIC POOL · 50 × 25 × 2 M · 25 LAKH LITRES"
TRUE_SCALE_NOTE = "TRUE SCALE · AREA AT A POOL'S 2 M DEPTH"
assert OLYMPIC_POOL_L / LAKH == 25

# ---------------------------------------------------------------- 1A: the hook (frame 0)
HOOK_Q = ("HOW DID 250 LITRES A DAY", "BECOME 3.1 CRORE?")
A_1948 = dict(head="JUNE 1948", fig="≈ 250 L", note1="A DAY · 2 VILLAGE SOCIETIES", note2="KAIRA UNION · " + SRC_HIST)
A_NOW = dict(head="FY2025-26", fig="3.1 CRORE", note1="LITRES EVERY DAY · 18 UNIONS", note2=SRC_FY26)
A_STEPS = [(10, "×10"), (100, "×100"), (1_000, "×1,000"), (10_000, "×10,000 = 1 POOL")]
A_TIMES = "×" + grp(hook_ratio)                                  # ×1,24,000
A_TIMES_SUB = "(1.24 LAKH TIMES)"
A_POOLS = f"{POOLS_TODAY:.1f} OLYMPIC POOLS"                     # 12.4 OLYMPIC POOLS
A_POOLS_SUB = "OF MILK · EVERY DAY"
A_SPECK = "THE 1948 DAY"
assert A_TIMES == "×1,24,000" and A_POOLS == "12.4 OLYMPIC POOLS" and hook_ratio / LAKH == 1.24
assert FY26["litres_a_day"] / CRORE == 3.1 and FY26["unions"] == 18

# ---------------------------------------------------------------- 1B: many hands; the three sealed cans (open questions)
B_HANDS = "NOT ONE HERO · MANY HANDS"
B_WHO = ["FARMERS", "MILK TESTERS", "ENGINEERS", "DONORS", "BUFFALOES"]
LOOPS = {   # (tag, title, sub, where answered): worded so no 3 spoken words repeat (rule 5; lines 7, 8, 9)
    "A": ("A", "SURPLUS MILK", "WHY IT NEARLY SANK THE UNION", "OPENED IN II"),
    "B": ("B", "OWNERSHIP", "WHOSE BRAND IS IT?", "WHERE DO THE RUPEES GO?", "OPENED IN III AND V"),
    "C": ("C", "LIMITS", "WHERE THE COPIES STRUGGLED", "OPENED IN VI"),
}
B_BRAND = ("AMUL BRAND: OVER ₹1 LAKH CRORE", SRC_FY26)
assert FY26["brand_floor_rs"] == 1 * LAKH_CRORE

# ---------------------------------------------------------------- 1C: Bombay's milk (1945)
C_HEAD = "BOMBAY'S MILK · 1945"
C_SCHEME = ("BOMBAY MILK SCHEME", "STARTED 1945 · GOVERNMENT OF BOMBAY")
C_ANAND = "ANAND"
C_KAIRA = "KAIRA DISTRICT (KHEDA)"
C_BOMBAY = "BOMBAY (NOW MUMBAI)"
C_KM = f"{ANAND_TO_BOMBAY_KM} KM"
C_POLSON = ("POLSON", f"PRIVATE DAIRY · SINCE {POLSON_FOUNDED}")
C_MIDDLE = "CONTRACTORS AND MIDDLEMEN"
C_PRICE = ("PRICE TO THE FARMER", "NOT FIXED")
C_QUOTE = "No one had taken the trouble to fix the price of milk to be paid to the producers."
C_QUOTE_SRC = "AMUL DAIRY · HISTORY PAGE"
assert C_QUOTE in _DOC and ANAND_TO_BOMBAY_KM == 427 and POLSON_FOUNDED == 1929 and BOMBAY_MILK_SCHEME_START == 1945

# ---------------------------------------------------------------- 1D: Samarkha and the strike
D_MEET = ("SAMARKHA VILLAGE", dmy(SAMARKHA_MEETING, True))       # FRI 4 JAN 1946
D_DEMAND = ("THE DEMAND", "THEIR OWN CO-OPERATIVE")
D_DAYS = f"{STRIKE_DAYS} DAYS"
D_STRIKE = "MILK STRIKE"
D_QUOTE = "The farmers called a 'milk strike'. It lasted 15 days. Not a drop of milk was sold to the milk merchants."
assert D_QUOTE in _DOC
assert STRIKE_DAYS == 15

# ---------------------------------------------------------------- 1E: accepted; registered; the founding chairman
E_ACCEPT = ("DEMAND ACCEPTED", "BY BOMBAY'S MILK COMMISSIONER")
E_REG = ("REGISTERED", dmy(REGISTERED, True))                    # SAT 14 DEC 1946
E_UNDER = "UNDER BOMBAY ACT VII OF 1925"
E_UNION = "THE KAIRA UNION"
E_CHAIR = ("TRIBHUVANDAS PATEL", "FOUNDING CHAIRMAN · 1903–1994")
assert REGISTERED_UNDER == "Section 10 of Bombay Act VII of 1925"
assert PEOPLE["Tribhuvandas K. Patel"]["born"] == 1903 and PEOPLE["Tribhuvandas K. Patel"]["died"] == 1994

# ---------------------------------------------------------------- 1F: June 1948 -> end of 1948 (cans on the unit)
F_JUNE = ("JUNE 1948", "≈ 250 L A DAY", "2 VILLAGE SOCIETIES")
F_DEC = ("DEC 1948", f"{START['litres_end_1948']:,} L A DAY", f"{START['farmers_end_1948']} FARMERS")
F_TIMES = f"×{growth_1948:.0f}"
F_TIMES_SUB = "IN ABOUT 6 MONTHS"
F_CANS = f"{CANS_END_1948:.0f} CANS"
F_NEXT = "NEXT: II · TOO MUCH MILK"
assert F_DEC[1] == "5,000 L A DAY" and F_DEC[2] == "432 FARMERS" and F_TIMES == "×20" and F_CANS == "20 CANS"

# ---------------------------------------------------------------- the J plaques (chapters) and U plaques (payoffs: drafts)
CHAPTERS = {
    1: ("I", "THE MIDDLEMAN PROBLEM", "1945–1948 · KAIRA DISTRICT"),
    2: ("II", "THE WINTER FLOOD", "1949–1955 · THE POWDER PLANT"),
    3: ("III", "THE ANAND PATTERN", "WHO OWNS WHAT"),
    4: ("IV", "OPERATION FLOOD", "1964–1996 · THE NATIONAL COPY"),
    5: ("V", "AMUL TODAY", "FY2025-26 · EVERY FIGURE DATED"),
    6: ("VI", "WHY IT WORKED", "AND WHERE IT FALLS SHORT"),
}
PAYOFF = {   # (kicker, line, accent line): drafts; a later stage may override one with PAYOFF_OVERRIDE in its own block
    1: ("CLOSED I · THE MIDDLEMAN PROBLEM", "A STRIKE, A UNION, ×20 BY DEC 1948", "FARMERS SELL TO THEIR OWN UNION"),
    2: ("CLOSED II · THE WINTER FLOOD", "WINTER MILK TURNED INTO POWDER", "ANSWER A: A DRYER FOR BUFFALO MILK"),
    3: ("CLOSED III · THE ANAND PATTERN", "SOCIETY · UNION · FEDERATION", "FARMERS OWN EVERY STEP"),
    4: ("CLOSED IV · OPERATION FLOOD", "21.2 TO 253.81 MILLION TONNES", "GIFTED POWDER BUILT DAIRIES"),
    5: ("CLOSED V · AMUL TODAY", "ITS OWN FIGURES, EACH DATED", "ABOUT 1 LITRE IN 20 OF INDIA'S MILK"),
    6: ("CLOSED VI · WHY IT WORKED", "OWN THE ROUTE TO THE CUSTOMER", "CHECK EVERY CLAIM'S SOURCE AND DATE"),
}
LEGEND = ("THE OTLA · L040", UNIT_CAN + " · " + UNIT_POOL, NOMINAL)
assert all(len(v[1]) <= 22 for v in CHAPTERS.values())

# ---------------------------------------------------------------- figures the voice says in II-VI (asserted now; stages 2-4 show them)
S2_WINTER = WINTER_YIELD_MULTIPLE                               # "about two and a half times"
S2_PLANT_LAKH = PLANT_1955["cost_rs"] / LAKH                    # "fifty lakh rupee plant"
S2_DONE = dmy(PLANT_1955["completed"], True)                    # MON 31 OCT 1955
S2_HELP = ("UNICEF", "NEW ZEALAND · COLOMBO PLAN", "FAO · TECHNICAL AID")
S2_NAME = ("AMUL", "FROM SANSKRIT 'AMULYA' = PRICELESS")
S2_QUOTE = QUOTES["snf_surplus"][0]
S2_KURIEN = ("VERGHESE KURIEN", "ENGINEER · ANAND FROM 13 MAY 1949", "MANAGER FROM APR 1950, LATER GENERAL MANAGER")
S2_DALAYA = ("H. M. DALAYA", "DAIRY TECHNOLOGIST · 1921–2004")
assert S2_WINTER == 2.5 and S2_PLANT_LAKH == 50 and SURPLUS_CRISIS_YEAR == 1953
assert PEOPLE["Verghese Kurien"]["arrived_anand"] == date(1949, 5, 13)
assert PEOPLE["H. M. (Harichand Megha) Dalaya"]["born"] == 1921 and PEOPLE["H. M. (Harichand Megha) Dalaya"]["died"] == 2004
S3_TIERS = ("VILLAGE SOCIETY", "DISTRICT UNION", "STATE FEDERATION")
S3_COUNTS = dict(farmers=FY26["farmers"], societies=VILLAGES["amul.com, read 31 Dec 2026"], unions=FY26["unions"], federation=1)
S3_PER_SOC = (round(farmers_per_society), round(litres_per_society, -2))      # 194 farmers, 1,700 litres a day (COMPUTED)
S3_QUOTES = (QUOTES["hire_fire"][0], QUOTES["first_find_a_bombay"][0])
assert S3_COUNTS["farmers"] / LAKH == 36 and S3_COUNTS["societies"] == 18_600 and S3_PER_SOC == (194, 1_700)
S4_NDDB = NDDB_FOUNDED
S4_1968 = INDIA_MILK_MT["1968-69"]
S4_1970_G = PER_CAPITA_G_DAY["1970"]
S4_MILKSHEDS = OF["milksheds"]["Phase I"]
S4_COOPS_1996 = OF["coops_1996"]
S4_COST_CR = round(of_invest_rs_crore, -2)
S4_GROWTH = ("UNDER 1% A YEAR", "OVER 4% A YEAR")
S4_NOW = INDIA_MILK_MT["2025-26"]
S4_X = round(india_x_since_1968)
S4_DAYS = round(days_now_for_1968_output)
S4_G = (PER_CAPITA_G_DAY["2025-26"], WORLD_AVG_G_DAY_2026)
S4_GCMMF = (GCMMF_FOUNDED, GCMMF_UNIONS[1973], GCMMF_TURNOVER_RS_CRORE["1973 (founding)"])
assert (S4_NDDB, S4_1968, S4_1970_G, S4_MILKSHEDS, S4_COOPS_1996, S4_COST_CR) == (1965, 21.2, 107, 18, 73_000, 1_700)
assert OF_GROWTH_PCT["1951-69"] < 1 < 4 < OF_GROWTH_PCT["1971-94"] and LARGEST_PRODUCER_SINCE == 1998
assert (S4_NOW, S4_X, S4_DAYS, S4_G, S4_GCMMF) == (253.81, 12, 30, (492, 333), (1973, 6, 121))
S5_SALES_CR = FY26["gcmmf_rs"] / CRORE
S5_GROWTH = FY26["gcmmf_growth_pct"]
S5_BRAND = "OVER ₹1 LAKH CRORE"
S5_USD = "OVER $10 BILLION"
S5_REAL_X = round(turnover_real_x)
S5_SHARE = FARMER_SHARE["11 Nov 2026, GCMMF statement"][0]
S5_ONE_IN = round(1 / gcmmf_share_of_india)
assert S5_SALES_CR == 73_450 and S5_GROWTH == 11.4 and S5_REAL_X == 15 and S5_SHARE == 80 and brand_usd_at_97 > 10e9
assert 20 <= 1 / gcmmf_share_of_india <= 23 and S5_ONE_IN in (21, 22)        # "about one litre in every twenty" (approximate)
S6_FAT = (round(fat_price_up * 100, 1), round(feed_up * 100, 1))                # +2.3% vs +11.6% (one union, one month)
S6_QUOTE = QUOTES["not_poverty_program"][0]
S6_RESIGNED = dmy(GOVERNANCE_2006["resigned"])                                  # 20 MAR 2006
S6_YEARS = years_since_registration
S6_LESSONS = ("WHOEVER OWNS THE ROUTE TO THE CUSTOMER KEEPS MOST OF THE VALUE",
              "POOLING GIVES SMALL PRODUCERS BARGAINING POWER",
              "FIXING A REAL BOTTLENECK BEATS A SLOGAN",
              "A BIG CLAIM DESERVES ITS SOURCE AND DATE")
assert S6_FAT == (2.3, 11.6) and S6_RESIGNED == "20 MAR 2006" and S6_YEARS == 80
assert S6_QUOTE == "Operation Flood is not an all purpose poverty removal program."
END_ROWS = (EDUCATION + " · " + NOT_LISTED, NOMINAL)
SF_1948 = ("1948", "2 VILLAGE SOCIETIES")
SF_TODAY = ("TODAY", "≈ 18,600 VILLAGE SOCIETIES · " + SRC_WEB)
assert VILLAGES["amul.com, read 31 Dec 2026"] == 18_600