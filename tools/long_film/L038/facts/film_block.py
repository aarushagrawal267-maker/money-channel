# =====================================================================================================================
# ============================== THE FILM BLOCK (stage 1, 31 Dec 2026): what the film shows and says ==================
# =====================================================================================================================
# Every on-screen string of chapter 1 and the voice's figures for chapters II-VI, computed from the MODEL BLOCK above and
# asserted (the rounding the narrator says). Later stages: add your own block BELOW this one (above the last line).


def grp(n):
    """Indian digit grouping: 2422713 -> '24,22,713'"""
    s = str(int(round(n)))
    neg = s.startswith("-")
    s = s.lstrip("-")
    if len(s) <= 3:
        return ("-" if neg else "") + s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:]); head = head[:-2]
    if head:
        parts.insert(0, head)
    return ("-" if neg else "") + ",".join(parts + [tail])


def inr(n):
    return "₹" + grp(n)


def lakh_s(x, nd=0):
    return ("₹{:." + str(nd) + "f} LAKH").format(x / LAKH)


def crore_s(x, nd=0):
    return "₹" + grp(round(x / CRORE)) + " CRORE" if nd == 0 else ("₹{:." + str(nd) + "f} CRORE").format(x / CRORE)


def lakh_crore_s(x, nd=2):
    return ("₹{:." + str(nd) + "f} LAKH CRORE").format(x / LAKH_CRORE)


assert grp(2_422_713) == "24,22,713" and grp(120_000) == "1,20,000" and grp(100_000) == "1,00,000" and grp(999) == "999"
assert inr(PRICE_1983) == "₹47,500" and grp(FY26["exports"]) == "4,47,774" and grp(Q2FY27["total_units"]) == "6,96,654"

# ------------------------------------------------------------------------- honesty labels (on screen)
RECREATION = "RECREATION"
COMPUTED = "COMPUTED"
NOMINAL = "ALL ₹ FIGURES NOMINAL"
NOT_ADVICE = "FOR EDUCATION ONLY · NOT INVESTMENT ADVICE"
PAST_RESULTS = "PAST RESULTS DO NOT PREDICT FUTURE RETURNS"
NOT_AFFILIATED = "NOT AFFILIATED WITH MARUTI SUZUKI OR SUZUKI"
DISCLAIMER = "For education only. Not financial advice. Not affiliated with Maruti Suzuki or Suzuki."
CARE_PAST = "Past results do not predict future returns. For education only. Not investment advice."   # CARE, verbatim
DRAWN_CAR = "DRAWN CARS ARE GENERIC SHAPES, NOT THE REAL DESIGN"

# ------------------------------------------------------------------------- dated source labels (short, for job cards)
SRC_PR2008 = "MARUTI SUZUKI · PRESS RELEASE · 13 DEC 2008"
SRC_FY26 = "MARUTI SUZUKI · FY2025-26 RESULTS · 28 APR 2026"
SRC_AR26 = "MARUTI SUZUKI · ANNUAL REPORT 2025-26"
SRC_Q2 = "QUARTER TO SEP 2026 · RESULTS 27 OCT 2026"
SRC_MCAP = "AS OF 29 DEC 2026 · COMPUTED FROM THE NSE CLOSE"
SRC_BHAR22 = "BHARGAVA · AUTOCAR PROFESSIONAL · 14 AUG 2022"
SRC_BHAR23 = "BHARGAVA · AUTOCAR PROFESSIONAL · 15 DEC 2023"
SRC_ACP07 = "AUTOCAR PROFESSIONAL · 4 SEP 2007"
SRC_ACP800 = "AUTOCAR PROFESSIONAL · 15 AUG 2022"
SRC_PTI23 = "PTI · 14 DEC 2023"
SRC_WB = "WORLD BANK · GNI PER PERSON, 1983 AND 2025"
SRC_PRICE = "AUTOCAR INDIA · 2013, 2018 · AUTOCAR PROFESSIONAL · 2023"
SRC_ALTO = "ALTO K10 FROM ₹3.70 LAKH · EX-SHOWROOM · 22 SEP 2025"
SRC_FIVA = "MARUTI SUZUKI · 16 NOV 2026"
FY26_LABEL = "FY2025-26 (YEAR TO MARCH 2026)"
Q2_LABEL = "QUARTER TO SEP 2026"
WEEKDAY = ("MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN")


def day_s(d):
    """'WED 14 DEC 1983'"""
    return f"{WEEKDAY[d.weekday()]} {d.day} {d.strftime('%b').upper()} {d.year}"


assert day_s(FIRST_DELIVERY) == "WED 14 DEC 1983" and day_s(JV["signed"]) == "SAT 2 OCT 1982" and day_s(M800_LAST) == "SAT 18 JAN 2014"

# ------------------------------------------------------------------------- THE UNIT (said on every station that counts cars)
TOKEN_CARS = 1_000                       # one car shape = 1,000 cars
TRAY_TOKENS = 40                         # one tray = 40 shapes = 40,000 cars = India's whole car output around 1983
TRAY_CARS = TOKEN_CARS * TRAY_TOKENS
assert TRAY_CARS == INDUSTRY_1983
UNIT_TOKEN = "ONE CAR SHAPE = 1,000 CARS"
UNIT_TRAY = "ONE TRAY = 40 SHAPES = 40,000 CARS"
UNIT_S = UNIT_TOKEN + " · " + UNIT_TRAY
TRAYS_FY26 = FY26["total_units"] / TRAY_CARS                        # 60.57 trays
TOKENS_FY26 = round(FY26["total_units"] / TOKEN_CARS)               # 2,423 shapes
TRAYS_FY26_FULL = int(TRAYS_FY26)                                   # 60 full trays
TRAY_LAST_TOKENS = TOKENS_FY26 - TRAYS_FY26_FULL * TRAY_TOKENS      # 23 shapes in the 61st tray (0.6 of a tray)
assert round(TRAYS_FY26, 1) == 60.6 and TOKENS_FY26 == 2_423 and TRAYS_FY26_FULL == 60 and TRAY_LAST_TOKENS == 23
assert abs(TRAY_LAST_TOKENS / TRAY_TOKENS - 0.6) < 0.05

# ------------------------------------------------------------------------- chapter 1 (lines 1-22): every on-screen string
# 1A (lines 1-4): the hook, at true scale (frame 0)
HOOK_Q = ("HOW DID ONE SMALL CAR", "PUT INDIA ON WHEELS?")          # line 4 speaks it (the accepted hook exception)
A_L_HEAD = "AROUND 1983"
A_L_SUB = "ALL OF INDIA · TWO MAKERS"
A_L_FIG = "≈ " + grp(INDUSTRY_1983)                                 # ≈ 40,000
A_L_NOTE = ("A YEAR · THE WHOLE INDUSTRY", SRC_PR2008)
A_R_HEAD = "FY2025-26 · MARUTI SUZUKI ALONE"
A_R_FIG = grp(FY26["total_units"])                                  # 24,22,713
A_R_SUB = f"SOLD · = {TRAYS_FY26:.1f} TRAYS"                        # = 60.6 TRAYS
A_R_NOTE = SRC_FY26
A_DAYS_FIG = f"≈ {days_for_1983_industry:.0f} DAYS"                 # ≈ 6 DAYS
A_DAYS_SUB = f"OF FY2025-26 SALES · ≈ {grp(fy26_per_day)} A DAY"    # ≈ 6,638 A DAY
A_TIMES = f"≈ {fy26_vs_industry_1983:.1f}×"                         # ≈ 60.6×
assert A_L_FIG == "≈ 40,000" and A_R_FIG == "24,22,713" and A_R_SUB == "SOLD · = 60.6 TRAYS" and A_DAYS_FIG == "≈ 6 DAYS"
assert A_DAYS_SUB == "OF FY2025-26 SALES · ≈ 6,638 A DAY" and A_TIMES == "≈ 60.6×" and fy26_vs_industry_1983 > 60

# 1B (lines 5-6): the car, the first delivery, the price
B_HEAD = "THE CAR · MARUTI 800"
B_KEY = ("FIRST DELIVERY", day_s(FIRST_DELIVERY), "GURGAON PLANT")
B_PRICE = "≈ " + inr(PRICE_1983)                                     # ≈ ₹47,500
B_PRICE_SUB = "WHAT THE FIRST BUYER PAID (AUTOCAR)"
B_OTHER = "OTHER REPORTS: ₹48,000–50,000"
B_OTHER_NOTE = "CITY AND EX-SHOWROOM BASIS NOT DOCUMENTED"
assert sorted(PRICE_1983_OTHER_REPORTS) == [48_000, 50_000] and B_PRICE == "≈ ₹47,500"

# 1C (lines 7-9): three open questions, three cars under dust covers (stages 2-4 pull a NEW cover off to answer)
LOOPS = [("QUESTION A", f"{grp(BOOKINGS_FIRST_YEAR)} BOOKED", f"{grp(PLAN[1])} PLANNED · WHY?", "ANSWERED IN III"),
         ("QUESTION B", "STATE-OWNED, THEN", "SUZUKI-CONTROLLED: HOW?", "ANSWERED IN V"),
         ("QUESTION C", "WHY STOP MAKING IT,", "AS THE COMPANY GREW?", "ANSWERED IN VI")]
C_HEAD = "THREE OPEN QUESTIONS"
assert bookings_vs_plan == 6

# 1D (lines 10-12): two makers, a market that did not grow
D_HEAD = "1981 · TWO MAKERS"
D_MAKERS = ("HINDUSTAN MOTORS · AMBASSADOR", "PREMIER · PADMINI")
D_TRAY_HEAD = "THE WHOLE MARKET, IN A YEAR"
D_TRAY_FIG = f"{grp(INDUSTRY_1981_RANGE[0])}–{grp(INDUSTRY_1981_RANGE[1])}"   # 35,000–40,000
D_QUOTE = "“STAGNANT AT AROUND 35,000–40,000 CARS”"
D_QUOTE_SRC = SRC_BHAR22
D_PHOTO_NOTE = "A LATER PHOTO: GOA, OCTOBER 1994"
assert D_TRAY_FIG == "35,000–40,000"

# 1E (lines 13-15): the government company and its goal
E_HEAD = "1981 · MARUTI UDYOG"
E_SUB = "SET UP BY THE GOVERNMENT"
E_SRC = SRC_AR26
E_GOAL = "GOAL: " + grp(TARGET_CARS_A_YEAR) + " A YEAR"            # GOAL: 1,00,000 A YEAR
E_TIMES = f"= {TARGET_CARS_A_YEAR / INDUSTRY_1983:g} TRAYS"          # = 2.5 TRAYS
E_TIMES_SUB = "2½ × ALL SALES THEN"
E_MARKET = "THE MARKET: 1 TRAY"
assert TARGET_CARS_A_YEAR / INDUSTRY_1983 == 2.5 and E_GOAL == "GOAL: 1,00,000 A YEAR" and E_TIMES == "= 2.5 TRAYS"

# 1F (lines 16-22): the partner (the share rack is chapter V's stake ladder too)
F_HEAD = "THE PARTNER · SUZUKI OF JAPAN"
F_RACK = "FOREIGN PARTNER'S SHARE OF MARUTI"
F_WANT = f"GOVERNMENT'S AIM: {JV['govt_wanted_foreign_pct']:.0f}% FOREIGN"     # 40%
F_ASK = "SUZUKI'S OFFER: 25%"
F_START = f"{JV['suzuki_initial_pct']:.0f}%"                                    # 26%
F_START_SUB = "AT THE START"
F_OPTION = f"TO {JV['option_to_pct']:.0f}% WITHIN {JV['option_years']} YEARS"   # TO 40% WITHIN 5 YEARS
F_TALKS = "TALKS BEGAN · APRIL 1982"
F_WHO = ("BHARGAVA RECALLS", "MARUTI SINCE 1981 · CHAIRMAN TODAY")
F_TERMS = ("SUZUKI'S CONDITIONS", f"PROJECT CAP: ${JV['suzuki_cost_cap_usd'] / M:.0f} MILLION", "SUZUKI'S STAKE: 25%")
F_SIGNED = ("SIGNED", day_s(JV["signed"]))
F_SRC = SRC_BHAR23
F_NEXT = "NEXT: II · THE CAR"
assert F_START == "26%" and F_OPTION == "TO 40% WITHIN 5 YEARS" and F_TERMS[1] == "PROJECT CAP: $200 MILLION"
assert SUZUKI_STAKE[1982] == 26.0 and JV["suzuki_initial_pct"] == 26.0

# ------------------------------------------------------------------------- the voice's figures for chapters II-VI (asserted now)
# II · THE CAR (lines 23-33)
SURVEY_S = "MORE THAN 90%"                                             # "more than nine times in ten"
SURVEY_SUB = "OF THE TIME: 4 OR FEWER ON BOARD"
ENGINE_S = f"{ENGINE['cc']} cc · {ENGINE['cylinders']} CYLINDERS · {ENGINE['bhp']} BHP"
FIRSTS_S = ("FRONT-WHEEL DRIVE", "FRONT DISC BRAKES")
MONTHS_TO_FIRST = round((FIRST_DELIVERY - JV["signed"]).days / 30.44)            # 14
INCOME_YEARS_S = f"≈ {price_years_income_1983:.1f} YEARS"                        # ≈ 15.6 YEARS ("fifteen and a half")
INCOME_MONTH_S = f"₹{gni_pc_month_1983:.0f} A MONTH"                             # ₹253 A MONTH (average per person, 1983)
ALTO_YEARS_S = f"≈ {alto_years_income_2025:.1f} YEARS"                           # ≈ 1.6 YEARS ("a year and a half")
ALTO_S = lakh_s(ALTO_K10_2025["rs"], 2)                                          # ₹3.70 LAKH
PRICE_USD_S = f"≈ ${round(price_1983_usd, -2):,.0f}"                             # ≈ $4,700 (1983 dollars)
PRICE_2025_S = f"≈ {lakh_s(price_1983_in_2025_rs, 1)} IN 2025 RUPEES"            # ≈ ₹8.3 LAKH (World Bank CPI): screen only
assert MONTHS_TO_FIRST == 14 and INCOME_YEARS_S == "≈ 15.6 YEARS" and 15.25 < price_years_income_1983 < 15.75
assert ALTO_YEARS_S == "≈ 1.6 YEARS" and 1.45 < alto_years_income_2025 < 1.65 and ALTO_S == "₹3.70 LAKH"
assert ENGINE_S == "796 cc · 3 CYLINDERS · 39 BHP" and PRICE_USD_S == "≈ $4,700" and PRICE_2025_S == "≈ ₹8.3 LAKH IN 2025 RUPEES"

# III · THE QUEUE (lines 34-47)
BOOK_S = grp(BOOKINGS_FIRST_YEAR)                                                # 1,20,000
PLAN_S = (grp(PLAN[1]), grp(PLAN[2]))                                            # 20,000 / 40,000
BOOK_X = f"{bookings_vs_plan:.0f}×"                                              # 6×
BOOK_TOKENS, PLAN_TOKENS = BOOKINGS_FIRST_YEAR // TOKEN_CARS, PLAN[1] // TOKEN_CARS   # 120 shapes vs 20
CAPACITY_S = "CAPACITY NOT RAISED UNTIL " + CAPACITY_RAISED.replace("-", "–")    # 1992–93
PREMIUM_S = "“MORE THAN RS 1 LAKH” · AUTOCAR INDIA, 14 DEC 2013"                  # attributed (willing to pay)
YEAR_LAKH_S = "MORE THAN " + grp(TARGET_CARS_A_YEAR) + " A YEAR"                 # Bhargava: after about 5-6 years
EXPORT_S = (str(FIRST_EXPORT["year"]), str(FIRST_EXPORT["first_lot"]), FIRST_EXPORT["to"].upper())
M800_MILESTONES = [(k, v / LAKH) for k, v in M800_CUMULATIVE.items()]           # (label, lakh), screen only
assert BOOK_TOKENS == 120 and PLAN_TOKENS == 20 and BOOK_X == "6×" and CAPACITY_S.endswith("1992–93")

# IV · THE SUPPLIERS (lines 48-59)
VENDORS_2008_S = "≈ 225 VENDORS · DEC 2008"
SUPPLIERS_S = "450+ TIER-I SUPPLIERS · FY2025-26"
INPUTS_S = f"{LOCALISATION[-1][2]:.2f}%"                                         # 91.06%
INPUTS_PREV_S = f"{LOCALISATION[-2][2]:.2f}%"                                    # 94.36% (FY2024-25)
INPUTS_COINS = round(LOCALISATION[-1][2])                                        # 91 of 100 coins lit
ASSOC_S = [(n, d["incorporated"], f"{d['maruti_pct']:.2f}%") for n, d in SUPPLIER_ASSOCIATES.items()]
COMP_EXPORTS_S = f"MORE THAN ${COMPONENT_EXPORTS_USD / 1e9:.0f} BILLION A YEAR"  # Bhargava, Dec 2023 (whole industry)
SHARE_98_S = "≈ 83%"                                                             # Ward's: about 1998, cars
assert INPUTS_S == "91.06%" and INPUTS_PREV_S == "94.36%" and INPUTS_COINS == 91 and COMP_EXPORTS_S.endswith("$20 BILLION A YEAR")

# V · CONTROL (lines 60-74)
STAKE_S = [(y, f"{v:g}%") for y, v in stake_steps]                               # 26% 40% 50% 54.2% 58.53%
SHARE_2000_S = "56.8%"
RIGHTS_S = crore_s(rights_2002_check)                                            # ₹400 CRORE rights issue
PREMIUM_CTRL_S = crore_s(RIGHTS_2002["control_premium_rs"])                      # ₹1,000 CRORE
IPO_S = ("JUNE 2003", "₹" + str(IPO_2003["price_rs"]), f"{IPO_2003['oversubscribed']:.2f}×", f"{IPO_2003['govt_pct_sold']}%",
         "₹" + f"{IPO_2003['govt_rs_crore']:,.2f}" + " CRORE")
EXIT_S = (day_s(GOVT_EXIT_2007["date"]), f"{GOVT_EXIT_2007['pct']}%", crore_s(GOVT_EXIT_2007["rs_crore"] * CRORE))
STAKE_NOW_S = (f"{SUZUKI_STAKE[2026]}%", "31 MAR 2026")
CONTROL_YEARS = 2002 - JV["signed"].year                                         # "over twenty years"
assert [s for _, s in STAKE_S] == ["26%", "40%", "50%", "54.2%", "58.53%"] and RIGHTS_S == "₹400 CRORE"
assert PREMIUM_CTRL_S == "₹1,000 CRORE" and IPO_S[2] == "10.68×" and round(IPO_2003["oversubscribed"]) == 11 and CONTROL_YEARS == 20
assert EXIT_S[1] == "10.27%" and EXIT_S[2] == "₹2,360 CRORE"

# VI · THE END OF THE CAR, AND THE LESSON (lines 75-96)
M800_TOTAL_S = f"{M800_TOTAL / LAKH:.1f} LAKH"                                   # 29.2 LAKH made ("some twenty-nine lakh")
M800_SPLIT_S = (f"{M800_SPLIT['domestic'] / LAKH:.1f} LAKH", f"{M800_SPLIT['exported'] / LAKH:.1f} LAKH")
M800_MONTHS = m800_life_in_fy26_years * 12                                       # 14.5 months ("less than fifteen months")
M800_TOKENS = round(M800_TOTAL / TOKEN_CARS)                                     # 2,920 shapes
FY26_SALES_S = lakh_crore_s(FY26["net_sales_rs"])                                # ₹1.74 LAKH CRORE
FY26_PROFIT_S = crore_s(FY26["net_profit_rs"])                                   # ₹14,445 CRORE
Q2_UNITS_S = grp(Q2FY27["total_units"])                                          # 6,96,654 (a record)
Q2_PROFIT_S = f"{q2_profit_change * 100:.1f}%"                                   # -26.9%
MCAP_S = "≈ " + lakh_crore_s(mcap_rs)                                            # ≈ ₹4.08 LAKH CRORE
EXPORTS_FY26_S = grp(FY26["exports"])
assert M800_TOTAL_S == "29.2 LAKH" and 14 < M800_MONTHS < 15 and M800_TOKENS == 2_920 and FY26_SALES_S == "₹1.74 LAKH CRORE"
assert FY26_PROFIT_S == "₹14,445 CRORE" and Q2_PROFIT_S == "-26.9%" and MCAP_S == "≈ ₹4.08 LAKH CRORE" and Q2_UNITS_S == "6,96,654"
assert M800_TOTAL / LAKH > 29 and round(m800_years) == 30                        # "some twenty-nine lakh", "about thirty years"
LESSONS = ("SIZE IT TO THE NEED", "BORROW KNOW-HOW", "BUILD THE CHAIN AROUND YOU", "RUNNING COST COUNTS")   # drafts (stage 4)
LIMITS = ("A PROTECTED MARKET", "A GOVERNMENT OWNER", "REPORTED TAX HELP", "TIMING", "SURVIVORSHIP")      # drafts (stage 4)

# ------------------------------------------------------------------------- the J plates (chapter titles), U plates (payoffs), legend
CHAPTERS = {1: ("I", "A FROZEN MARKET", "1981–1982 · TWO MAKERS, ONE NEW PLAN"),
            2: ("II", "THE CAR", "1982–1983 · SIZED TO THE NEED"),
            3: ("III", "THE QUEUE", "1983–1992 · SIX TIMES THE PLAN"),
            4: ("IV", "THE SUPPLIERS", "FROM KITS TO A LOCAL CHAIN"),
            5: ("V", "CONTROL", "1987–2007 · FROM 26% TO A MAJORITY"),
            6: ("VI", "THE END OF THE CAR", "2010–2026 · AND THE LESSON")}
PAYOFF = {1: ("STOP I · A FROZEN MARKET", "≈ 40,000 CARS A YEAR, TWO MAKERS", "A NEW COMPANY, A PARTNER"),
          2: ("STOP II · THE CAR", "SMALL, LIGHT, ≈ ₹47,500", "BUILT FOR FOUR OR FEWER"),
          3: ("STOP III · THE QUEUE", "1,20,000 BOOKED · 20,000 PLANNED", "SIX TIMES THE PLAN"),
          4: ("STOP IV · THE SUPPLIERS", "91 OF EVERY ₹100 OF INPUTS: BOUGHT IN INDIA", "FY2025-26"),
          5: ("STOP V · CONTROL", "26% · 40% · 50% · 54.2% · 58.53%", "THE GOVERNMENT LEFT IN 2007"),
          6: ("STOP VI · THE LESSON", "THE NEED · A PARTNER · LOCAL SUPPLIERS", "AND HONEST LIMITS")}
LEGEND = ("MARUTI 800 HISTORY", UNIT_S, NOT_ADVICE + " · " + NOT_AFFILIATED)
assert all(len(v[0]) <= 4 for v in CHAPTERS.values()) and set(CHAPTERS) == set(PAYOFF) == set(range(1, 7))
