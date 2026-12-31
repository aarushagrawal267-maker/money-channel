# =====================================================================================================================
# ============================== THE STAGE-2 BLOCK (31 Dec 2026): chapters II-III (lines 23-47) ========================
# =====================================================================================================================
# Every on-screen string of chapters II and III that is not in the FILM BLOCK, computed from the MODEL BLOCK and the
# FILM BLOCK above and asserted. Quotes are checked word for word against the research file's docstring (__doc__, with its
# line breaks folded); every source label's date too. Nothing here changes a figure the voice says.
_DOC = " ".join(__doc__.split())


def _in_doc(*phrases):
    return all(" ".join(p.split()) in _DOC for p in phrases)


# ------------------------------------------------------------------------- dated source labels (stage 2)
SRC_ACI09 = "AUTOCAR INDIA · 16 DEC 2009"                 # [ACI-2009]: 796cc, 39bhp
SRC_ACI13 = "AUTOCAR INDIA · 14 DEC 2013"                 # [ACI-30Y-2013]: "willing to pay more than Rs 1 lakh"
SRC_ACIGST = "AUTOCAR INDIA · 22 SEP 2025"                # [ACI-GST-2025]: the Alto K10 dealer price list
SRC_WARDS = "WARD'S · 2001"                          # [WARDS-2001]: "decades-old duopoly" (May 2001 per the listing)
assert _in_doc("Autocar India, 16 Dec 2009", "Autocar India, 14 Dec 2013", "Autocar India, 22 Sep 2025", "May 2001")
assert _in_doc("Autocar Professional, 15 Aug 2022", "Autocar Professional, 15 Dec 2023", "Autocar Professional, 14 Aug",
               "via The Hans India, 14 Dec 2023", "16 Nov 2026")
assert SRC_ACP800 == "AUTOCAR PROFESSIONAL · 15 AUG 2022" and SRC_PTI23 == "PTI · 14 DEC 2023" and SRC_FIVA.endswith("16 NOV 2026")

# ------------------------------------------------------------------------- II · THE CAR (lines 23-33)
# 2A the survey: four seats (four or fewer on board); the car sized to the need (an illustration: no sizes)
S2_SURVEY_HEAD = "THE MARKET SURVEY"
S2_SEATS = 4
S2_SURVEY_ON = "4 OR FEWER ON BOARD"
S2_SURVEY_TIME = "OF THE TIME"
S2_SIZED = "SIZED TO THE NEED"
S2_SIZED_SUB = ("SMALL · LIGHT", "LOWER RUNNING COST")
S2_SIZED_NOTE = "ILLUSTRATION · A LARGER CAR, DASHED"
assert SURVEY_SHARE_4_OR_FEWER == 0.90 and SURVEY_S == "MORE THAN 90%" and S2_SEATS == 4
assert _in_doc("more than 90 percent of the time, a car had four or less people in it")
# 2B the engine and the firsts
S2_ENGINE_HEAD = "SUZUKI'S ENGINE"
S2_CC = f"{ENGINE['cc']} CC"                                                     # 796 CC
S2_CYL = f"{ENGINE['cylinders']} CYLINDERS"                                      # 3 CYLINDERS
S2_BHP = f"≈ {ENGINE['bhp']} BHP"                                                # ≈ 39 BHP ("about thirty-nine")
S2_CRATE = (f"{ENGINE['cc']} CC", f"{ENGINE['cylinders']} CYL", f"{ENGINE['bhp']} BHP")   # stencilled on the crate
S2_DRIVE = ("DRIVE", "TO THE FRONT WHEELS")                                      # front-wheel drive [ACP-800-2022]
S2_BRAKES = ("BRAKES", "DISCS AT THE FRONT")                                     # front disc brakes [ACP-800-2022]
S2_FIRSTS_SRC = ("ON AUTOCAR PROFESSIONAL'S LIST OF FIRSTS", SRC_ACP800)
assert S2_CC == "796 CC" and S2_CYL == "3 CYLINDERS" and S2_BHP == "≈ 39 BHP" and ENGINE_S == "796 cc · 3 CYLINDERS · 39 BHP"
assert FIRSTS[:2] == ["front-wheel drive", "front disc brakes"] and _in_doc("796cc, three-cylinder", "develops 39bhp")
# 2C fourteen months, Gurgaon, the first buyer, the restored car
_m0 = (JV["signed"].year, JV["signed"].month)
_m1 = (FIRST_DELIVERY.year, FIRST_DELIVERY.month)
S2_MONTHS = []                                                                   # the date strip: OCT 1982 ... DEC 1983
_y, _m = _m0
while (_y, _m) <= _m1:
    S2_MONTHS.append((date(_y, _m, 1).strftime("%b").upper(), _y))
    _y, _m = (_y + 1, 1) if _m == 12 else (_y, _m + 1)
S2_MONTHS_S = f"≈ {MONTHS_TO_FIRST} MONTHS"                                      # ≈ 14 MONTHS
S2_STRIP_HEAD = "FROM AGREEMENT TO FIRST CAR"
S2_STRIP_A = ("SIGNED", day_s(JV["signed"]))                                     # SAT 2 OCT 1982
S2_STRIP_B = ("FIRST CAR", day_s(FIRST_DELIVERY))                                # WED 14 DEC 1983
S2_SPAN = (f"{JV['signed'].day} {JV['signed'].strftime('%b').upper()} {JV['signed'].year} – "
           f"{FIRST_DELIVERY.day} {FIRST_DELIVERY.strftime('%b').upper()} {FIRST_DELIVERY.year} · {COMPUTED}")
S2_PLANT = ("GURGAON", "HARYANA · TODAY: GURUGRAM")
S2_BUYER = ("THE FIRST BUYER", FIRST_BUYER["name"].upper(), "INDIAN AIRLINES STAFF", "LUCKY-DRAW WINNER",
            "PAID " + B_PRICE)                                                   # name, job, lucky draw, price: nothing more
S2_TODAY = ("FIRST CAR, TODAY", "RESTORED", "DISPLAYED AT THE COMPANY'S HEADQUARTERS", SRC_PTI23)
assert S2_SPAN == "2 OCT 1982 – 14 DEC 1983 · COMPUTED"
assert len(S2_MONTHS) == 15 and S2_MONTHS[0] == ("OCT", 1982) and S2_MONTHS[-1] == ("DEC", 1983)
assert len(S2_MONTHS) - 1 == MONTHS_TO_FIRST and S2_MONTHS_S == "≈ 14 MONTHS"   # 14 month-steps; 14.4 months (COMPUTED)
assert 14.0 < (FIRST_DELIVERY - JV["signed"]).days / 30.44 < 14.5
assert FIRST_PLANT.startswith("Gurgaon (now Gurugram)") and FIRST_BUYER["job"] == "Indian Airlines employee"
assert FIRST_BUYER["how"] == "won the chance in a lucky draw" and FIRST_BUYER["paid"] == PRICE_1983 == 47_500
assert FIRST_BUYER["car_today"].startswith("restored, on display") and S2_BUYER[4] == "PAID ≈ ₹47,500"
# 2D / 2E the price in years of average income per person (World Bank GNI per person, current rupees; COMPUTED)
S2_INCOME_HEAD = "THE PRICE IN YEARS OF INCOME"
S2_CAL_UNIT = "1 CALENDAR = 1 YEAR'S AVERAGE INCOME PER PERSON"
S2_GNI83_S = "₹" + grp(round(GNI_PC[1983], -1))                                 # ₹3,040 a year (1983)
S2_GNI25_S = "₹" + grp(GNI_PC[2025])                                             # ₹2,32,986 a year (2025)
S2_INCOME_SUM = f"{B_PRICE[2:]} ÷ {S2_GNI83_S} A YEAR"                           # ₹47,500 ÷ ₹3,040 A YEAR
S2_ALTO_SUM = f"{ALTO_S} ÷ {S2_GNI25_S} A YEAR"                                  # ₹3.70 LAKH ÷ ₹2,32,986 A YEAR
S2_READ = ("HOW TO READ IT", "EARLY BUYERS: BETTER-OFF", "AVERAGE PER PERSON, NOT A HOUSEHOLD")
S2_CAL_N = (price_years_income_1983, alto_years_income_2025)                     # 15.63 and 1.59 calendars
S2_YEAR83 = str(FIRST_DELIVERY.year)                                             # "1983" on the price tag
S2_ROW83 = f"{FIRST_DELIVERY.year} · {B_PRICE}"                                  # 1983 · ≈ ₹47,500
S2_ROW25 = f"{ALTO_K10_2025['date'].year} · ALTO K10"                            # 2025 · ALTO K10
S2_ALTO_SRC = SRC_ACIGST + " · DEALER PRICE LIST"
S2_ENGINE_SRC = ("CC, CYLINDERS: " + SRC_ACP800, "BHP: " + SRC_ACI09)
S2_ALTO_HEAD = "THE CHEAPEST MARUTI"
S2_ALTO_TAG = ("ALTO K10", "FROM " + ALTO_S, "EX-SHOWROOM", "22 SEP 2025")
S2_SAME_SCALE = "SAME SCALE · 1 CALENDAR = 1 YEAR OF INCOME PER PERSON"
S2_CARS_DIFFER = "DIFFERENT CARS, DIFFERENT TAXES"
assert S2_GNI83_S == "₹3,040" and S2_GNI25_S == "₹2,32,986" and S2_INCOME_SUM == "₹47,500 ÷ ₹3,040 A YEAR"
assert S2_ALTO_SUM == "₹3.70 LAKH ÷ ₹2,32,986 A YEAR" and SRC_ALTO == "ALTO K10 FROM ₹3.70 LAKH · EX-SHOWROOM · 22 SEP 2025"
assert round(S2_CAL_N[0], 1) == 15.6 and round(S2_CAL_N[1], 1) == 1.6 and INCOME_YEARS_S == "≈ 15.6 YEARS"
assert S2_ROW83 == "1983 · ≈ ₹47,500" and S2_ROW25 == "2025 · ALTO K10" and S2_YEAR83 == "1983" and GNI_PC[2025] and GNI_PC[1983]
assert ALTO_YEARS_S == "≈ 1.6 YEARS" and ALTO_K10_2025["date"] == date(2025, 9, 22)
# 2F the test: a car nobody had seen (a covered car), an empty queue lane
S2_TEST = ("THE TEST", "WOULD BUYERS BOOK", "AN UNSEEN CAR?")
S2_LANE = "BOOKINGS"
S2_NEXT = "NEXT: III · THE QUEUE"

# ------------------------------------------------------------------------- III · THE QUEUE (lines 34-47)
S3_WARN_Q = "You don't get customers to book cars they have never seen or are even in production"   # Suzuki, as Bhargava recalls
S3_WARN_HEAD = "SUZUKI'S WORDS, AS BHARGAVA RECALLS THEM"
S3_SHOCK_Q = "they were shocked!"                                                # Bhargava recalls (Suzuki)
S3_TOSHI_Q = "At that time, Suzuki had no idea how big the Indian market would become."
S3_TOSHI_HEAD = "TOSHIHIRO SUZUKI · PRESIDENT"
S3_TOSHI_SRC = "MARUTI SUZUKI RELEASE · " + SRC_FIVA[-11:]                         # · 16 NOV 2026
S3_WARN_HEAD2 = "SUZUKI, AS BHARGAVA RECALLS"
S3_QSRC23 = SRC_BHAR23[11:]                                                       # AUTOCAR PROFESSIONAL · 15 DEC 2023
S3_ACP_HEAD = "IN AUTOCAR PROFESSIONAL'S WORDS"
S3_FOREX_Q = "we couldn't raise the capacity at Maruti till 1992-93 because it needed foreign exchange."
S3_PREMIUM_Q = "customers were willing to pay more than Rs 1 lakh"              # Autocar India staff, 14 Dec 2013
S3_ACP_Q = ("reliability and frugality", "low cost of maintenance")              # Autocar Professional, 15 Aug 2022
S3_WARDS_Q = "decades-old duopoly"                                               # Ward's, 2001
assert _in_doc(S3_WARN_Q, S3_SHOCK_Q, S3_TOSHI_Q, S3_FOREX_Q, S3_PREMIUM_Q, *S3_ACP_Q, S3_WARDS_Q)
assert S3_TOSHI_SRC == "MARUTI SUZUKI RELEASE · 16 NOV 2026" and S3_QSRC23 == "AUTOCAR PROFESSIONAL · 15 DEC 2023"
assert _in_doc("Toshihiro Suzuki (President, SMC)") and PREMIUM_REPORTS[0].startswith("customers were willing to pay more than Rs 1 lakh")
# 3A / 3B the bookings and the plan, in shapes and trays (one shape = 1,000 bookings / cars)
S3_BOOK_HEAD = "BOOKINGS, YEAR ONE"
S3_BOOK_UNIT = "ONE SHAPE = 1,000 BOOKINGS"
S3_BOOK_TRAYS = BOOKINGS_FIRST_YEAR / TRAY_CARS                                  # 3 trays of 40 shapes
S3_PLAN_TRAYS = (PLAN[1] / TRAY_CARS, PLAN[2] / TRAY_CARS)                       # 0.5 tray (20 shapes), 1 tray (40)
S3_PLAN_HEAD = "BOOKINGS AND THE PLAN"
S3_PLAN_LAB = "THE PLAN"
S3_UNIT = "ONE SHAPE = 1,000 · ONE TRAY = 40 SHAPES = 40,000"
S3_UNIT_TRAY = "ONE TRAY = " + grp(TRAY_CARS) + " CARS"
S3_UNIT_BC = "ONE SHAPE = 1,000 BOOKINGS OR CARS"                         # ONE TRAY = 40,000 CARS
S3_MARKET = f"{MUL_FOUNDED_YEAR} MARKET: 1 TRAY"                                  # 1E's market tray (the goal was set in 1981)
S3_PLAN_ROWS = (("YEAR ONE", PLAN_S[0]), ("YEAR TWO", PLAN_S[1]))
S3_BOOKED = BOOK_S + " BOOKED"
S3_X_NOTE = "BOOKINGS ÷ YEAR-ONE PLAN · COMPUTED"
S3_HALVES = int(BOOKINGS_FIRST_YEAR // PLAN[1])                                  # the 3 booked trays hold 6 year-one plans
assert S3_UNIT_BC == "ONE SHAPE = " + grp(TOKEN_CARS) + " BOOKINGS OR CARS" and S3_UNIT_TRAY == "ONE TRAY = 40,000 CARS" and S3_MARKET == "1981 MARKET: 1 TRAY"
assert S3_BOOK_TRAYS == 3 and S3_PLAN_TRAYS == (0.5, 1.0) and S3_HALVES == 6 == bookings_vs_plan and BOOK_X == "6×"
assert BOOK_TOKENS == 120 and PLAN_TOKENS == 20 and PLAN_S == ("20,000", "40,000") and S3_BOOKED == "1,20,000 BOOKED"
# 3C question A answered
S3_ANSWER = ("QUESTION A", "ANSWER: TWO MAKERS, FOR DECADES", "“DECADES-OLD DUOPOLY” · " + SRC_WARDS)
S3_TWO = ("TWO MAKERS", "FOR DECADES")
assert INCUMBENTS == ("Hindustan Motors (Ambassador)", "Premier Automobiles (Padmini)")
# 3D the first goal met (1E's 2.5 dashed trays fill)
S3_GOAL_TRAYS = TARGET_CARS_A_YEAR / TRAY_CARS                                   # 2.5
S3_GOAL_MET = YEAR_LAKH_S                                                        # MORE THAN 1,00,000 A YEAR
S3_GOAL_WHEN = "AFTER ABOUT 5–6 YEARS"                                           # Bhargava: "after about 5-6 years of inception"
S3_RUN_HEAD = "WHAT BUYERS GOT"
assert S3_GOAL_TRAYS == 2.5 and S3_GOAL_MET == "MORE THAN 1,00,000 A YEAR" and E_GOAL == "GOAL: 1,00,000 A YEAR"
assert _in_doc("Maruti reached all-India sales only after about 5-6 years of inception, when we were doing more than 1,00,000 cars a year.")
# 3E the waiting lists, the barrier, the premium (attributed)
S3_WAIT_HEAD = "THE WAITING LISTS"
S3_BARRIER = "FOREIGN EXCHANGE"
S3_QUEUE_NOTE = "ILLUSTRATION · NOT TO SCALE"
assert CAPACITY_S == "CAPACITY NOT RAISED UNTIL 1992–93" and CAPACITY_RAISED == "1992-93" and "1992-93" in S3_FOREX_Q
# 3F the first exports; the 800 count climbing (PTI's milestones)
S3_EXPORT = ("FIRST EXPORTS", str(FIRST_EXPORT["year"]), f"{FIRST_EXPORT['first_lot']} CARS", FIRST_EXPORT["to"].upper())
S3_MILE_HEAD = "MARUTI 800s MADE, IN ALL"
S3_MILES = [(k, M800_CUMULATIVE[k] / TRAY_CARS, f"{M800_CUMULATIVE[k] / LAKH:g} LAKH · BY {k}") for k in ("1986-87", "1992-93")]
S3_NEXT = "NEXT: IV · THE SUPPLIERS"
assert S3_EXPORT == ("FIRST EXPORTS", "1987", "500 CARS", "HUNGARY") and FIRST_EXPORT["first_lot"] / TOKEN_CARS == 0.5
assert [m[1] for m in S3_MILES] == [2.5, 12.5] and [m[2] for m in S3_MILES] == ["1 LAKH · BY 1986-87", "5 LAKH · BY 1992-93"]
assert M800_MILESTONES[0] == ("1986-87", 1.0) and M800_MILESTONES[1] == ("1992-93", 5.0)
