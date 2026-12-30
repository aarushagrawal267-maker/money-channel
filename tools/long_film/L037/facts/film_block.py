# =====================================================================================================================
# ============================== THE FILM BLOCK (stage 1, 30 Dec 2026): what the film shows and says ==================
# =====================================================================================================================
# Every on-screen string of chapter 1 and the voice's figures for chapters II-VI, computed from the MODEL BLOCK above and
# asserted (the rounding the narrator says). Later stages: add your own block BELOW this one (above the last line).

import math as _m


def grp(n):
    """Indian digit grouping: 1500000 -> '15,00,000'"""
    s = str(int(round(n)))
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:]); head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts + [tail])


def inr(n):
    return "₹" + grp(n)


def usd(n):
    return "${:,.0f}".format(n)


def lakh_s(x, nd=0):
    v = x / LAKH
    return ("₹{:." + str(nd) + "f} LAKH").format(v)


def crore_s(x, nd=1):
    v = x / CRORE
    s = ("{:." + str(nd) + "f}").format(v)
    if nd and s.endswith("0") and "." in s and float(s) == int(float(s)):
        s = str(int(float(s)))
    return "₹" + s + " CRORE"


assert grp(1_500_000) == "15,00,000" and grp(32_51_033) == "32,51,033" and grp(999) == "999"
assert crore_s(POT_IN[0.04]) == "₹1.5 CRORE" and crore_s(POT_IN[0.03]) == "₹2 CRORE" and lakh_s(GAP_IN_25_33) == "₹50 LAKH"

# ------------------------------------------------------------------------- honesty labels (on screen)
RECREATION = "RECREATION"
ILLUSTRATION = "ILLUSTRATION"
COMPUTED = "COMPUTED"
NOT_ADVICE = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
PAST_RESULTS = "PAST RESULTS DON'T GUARANTEE FUTURE RETURNS"
DISCLAIMER = "For education only. Not financial advice. Past results don't guarantee future returns."
SEPARATE = "$ AND ₹ ARE SEPARATE EXAMPLE HOUSEHOLDS (NOT A CONVERSION)"

# ------------------------------------------------------------------------- dated source labels (short, for cards)
SRC_BENGEN = "W. BENGEN · JOURNAL OF FINANCIAL PLANNING · OCT 1994"
SRC_BENGEN_DATA = "DATA: IBBOTSON 1992 YEARBOOK (US)"
SRC_TRINITY98 = "COOLEY, HUBBARD & WALZ · AAII JOURNAL · FEB 1998"
SRC_TRINITY99 = "TABLE: THEIR 1999 UPDATE · US DATA 1926–1997 · 43 PERIODS"
SRC_AAII08 = "95% FOR 50/50 CONFIRMED BY AAII JOURNAL (JUL 2008)"
SRC_PFAU15 = "PFAU (2015): A COUNT OF PAST PERIODS, NOT A FORECAST"
SRC_PFAU10 = "PFAU · JOURNAL OF FINANCIAL PLANNING · DEC 2010"
SRC_MONEY25 = "BENGEN, AS REPORTED BY MONEY.COM · 15 AUG 2025"
SRC_MSTAR = {2021: "MORNINGSTAR · 2021 REPORT", 2022: "MORNINGSTAR · 2022 REPORT",
             2023: "MORNINGSTAR · PUBLISHED 13 NOV 2023", 2024: "MORNINGSTAR · PUBLISHED 11 DEC 2024",
             2025: "MORNINGSTAR · PUBLISHED 3 DEC 2025 (\"FOR 2026\")", 2026: "MORNINGSTAR · PUBLISHED 8 DEC 2026 (\"2027\")"}
SRC_MSTAR26_VIA = "4.1% AS REPORTED BY BLOOMBERG · 8 DEC 2026"
SRC_WB = "WORLD BANK · CONSUMER PRICES · 2000–2024"
SRC_MOSPI = "MOSPI · NOV 2026 (PROVISIONAL) · BLS VIA FRED"
SRC_SRS = "SRS ABRIDGED LIFE TABLES 2016–20 · REGISTRAR GENERAL OF INDIA"
SRC_WHO = "WHO GLOBAL HEALTH ESTIMATES · 2023"
SRC_SARAOGI = "RAVI SARAOGI · 2022 · WORKING PAPER"
SRC_RAJU = "RAJAN RAJU & RAVI SARAOGI · 2024 · WORKING PAPER"
SRC_SWR_VIA = "AS SUMMARISED BY BUSINESS TODAY · 21 JUL 2025"
SRC_EPS = "EPS-95 · LABOUR MINISTRY DATA (VIA PTI) · 31 MAR 2025"

# ------------------------------------------------------------------------- THE UNIT: ONE GLASS = ONE YEAR OF SPENDING
UNIT_S = "ONE GLASS = ONE YEAR OF SPENDING"
UNIT_IN = "₹50,000 / MONTH = ₹6 LAKH / YEAR"
UNIT_US = "OR A US EXAMPLE: $40,000 / YEAR"
assert SPEND_IN_MONTH == 50_000 and SPEND_IN == 6 * LAKH and SPEND_US == 40_000
GLASSES_A = MULT[0.04]                                   # 25 glasses
GLASSES_B = MULT[0.03]                                   # 33.33 glasses (33 and a third)
GLASSES_B_TOP = MULT[0.035]                              # 28.57: the top of Raju & Saraogi's range (a tick on row B)
GLASSES_GAP = GLASSES_B - GLASSES_A                      # 8.33 glasses = Rs 50 lakh
assert GLASSES_A == 25 and abs(GLASSES_B - 100 / 3) < 1e-9 and abs(GLASSES_GAP - 25 / 3) < 1e-9
assert abs(GLASSES_GAP * SPEND_IN - GAP_IN_25_33) < 1e-6 and abs(GLASSES_B * SPEND_IN - POT_IN[0.03]) < 1e-6

# ------------------------------------------------------------------------- 1A: the hook (frame 0)
HOOK_Q = ("HOW MUCH DO YOU NEED", "TO RETIRE?")             # the title's question (accepted rule-5 exception: line 1 says it)
ROW_A_HEAD = "THE 4% RULE"
ROW_A_X = "25×"
ROW_A_SUM = crore_s(POT_IN[0.04])                            # ₹1.5 CRORE
ROW_A_USD = usd(POT_US[0.04])                                # $1,000,000
ROW_B_HEAD = "INDIA STUDIES: 3%"
ROW_B_X = ("33", "⅓×")                                       # drawn with frac_text
ROW_B_SUM = crore_s(POT_IN[0.03])                            # ₹2 CRORE
ROW_B_NOTE = ("RAJU & SARAOGI · 2024", "WORKING PAPER: 3–3.5%", "TICK: 3.5% = 28.6×")
ROW_B_TICK = "3.5% = 28.6×"
GAP_S = lakh_s(GAP_IN_25_33)                                 # ₹50 LAKH
GAP_SUB = "THE GAP"
HOOK_NOTE = "ILLUSTRATION · AN EXAMPLE HOUSEHOLD · $ AND ₹ ARE SEPARATE EXAMPLES"
assert ROW_A_SUM == "₹1.5 CRORE" and ROW_A_USD == "$1,000,000" and ROW_B_SUM == "₹2 CRORE" and GAP_S == "₹50 LAKH"
assert round(GLASSES_B_TOP, 1) == 28.6 and INDIA_SWR_RANGE == (0.03, 0.035)

# ------------------------------------------------------------------------- 1B: three open questions (linen drapes)
LOOPS = [("A", "WHICH START YEARS", "NEARLY FAILED?", "ANSWERED IN III"),
         ("B", "WHY DOES ONE INDIAN", "STUDY LAND BELOW 4%?", "ANSWERED IN V"),
         ("C", "THREE LEVERS THAT COUNT", "FOR MORE THAN 25× OR 33×", "ANSWERED IN VI")]
LOOPS_HEAD = "THREE OPEN QUESTIONS"
ASSUME_HEAD = "TESTED ON US HISTORY"

# ------------------------------------------------------------------------- 1C: the paper and the test
PAPER_TITLE = "Determining Withdrawal Rates Using Historical Data"
PAPER_HEAD = "OCTOBER 1994"
PAPER_JOURNAL = "Journal of Financial Planning"
PAPER_BY = "WILLIAM P. BENGEN"
PAPER_FOOT = "RECREATION · AS PUBLISHED"
YEARS_FIRST, YEARS_LAST = BENGEN["first_start"].year, BENGEN["first_start"].year + BENGEN["n_start_years"] - 1
assert (YEARS_FIRST, YEARS_LAST) == (1926, 1976)
TEST_N_S = str(BENGEN["n_start_years"])                     # "51"
TEST_N_SUB = "START YEARS · ONE RETIREMENT EACH"
TEST_MIX = "HALF US STOCKS · HALF US TREASURY NOTES"
TEST_MIX_SUB = ("REBALANCED", SRC_BENGEN_DATA)
TEST_GOAL = "GOAL: MONEY THAT LASTS 30 YEARS"
assert BENGEN_MIN_YEARS == 30 and TEST_N_S == "51"

# ------------------------------------------------------------------------- 1D: the rule as a mechanism (₹ example)
RULE_POT = POT_IN[0.04]                                      # ₹1.5 crore
RULE_W = [SPEND_IN * (1 + INFL_IN) ** k for k in range(3)]   # ₹6.00 / 6.36 / 6.74 lakh (ILLUSTRATION: 6% inflation)
RULE_W_S = ["₹{:.2f} LAKH".format(w / LAKH) for w in RULE_W]
assert RULE_W_S == ["₹6.00 LAKH", "₹6.36 LAKH", "₹6.74 LAKH"] and abs(RULE_W[0] - 0.04 * RULE_POT) < 1e-6
RULE_POT_S = crore_s(RULE_POT) + " AT THE START"
RULE_Y1 = "YEAR 1 = 4% × THE POT AT THE START"
RULE_YN = "LATER YEARS: LAST YEAR'S SUM + INFLATION"
RULE_STEP = "+6%"                                            # the assumed inflation step
RULE_NOT = "4% OF WHAT'S LEFT"                               # struck through (a different, flexible method)
RULE_NOT_SUB = "A DIFFERENT METHOD"
RULE_NOTE = "ILLUSTRATION · 6% INFLATION ASSUMED (INDIA 2000–2024: 6.1%)"
assert round(avg_in_00_24 * 100, 1) == 6.1 and INFL_IN == 0.06
HOW_QUOTE = BENGEN_Q["how"]                                  # on a RECREATION page (exact)

# ------------------------------------------------------------------------- 1E: the 51 results (sorted, honest)
RES_CAP = 50                                                 # Bengen's chart stops at 50 years
RES_AT_CAP = BENGEN_CAP50_AT_4PCT["50/50"]                   # 40 start years reached the cap
RES_SHORT = BENGEN_SHORTEST_50_50                            # 33 years (the 1966 start)
RES_MID = BENGEN["n_start_years"] - RES_AT_CAP - 1           # 10 start years between 33 and 50 (heights not in the text)
assert (RES_AT_CAP, RES_MID, RES_SHORT) == (40, 10, 33) and RES_AT_CAP + RES_MID + 1 == 51
RES_HEAD = "AT 4%: HOW LONG THE MONEY LASTED"
RES_SORT = "51 START YEARS, SORTED BY RESULT (NOT BY YEAR)"
RES_CAP_S = "40 REACHED THE CHART'S 50-YEAR TOP"
RES_MID_S = ("10 MORE: 33 TO 50 YEARS", "(HEIGHTS NOT GIVEN)")
RES_SHORT_S = "33 YEARS"
RES_WORST = str(BENGEN_WORST_START)                          # "1966"
RES_WORST_SUB = "THE SHORTEST"
RES_425 = "4¼%: 28 YEARS"
RES_425_SUB = "IF THE PAST REPEATED"
RES_3 = "3%"
RES_GOAL = "30-YEAR GOAL"
assert BENGEN_425 == dict(rate=0.0425, shortest=28) and BENGEN_ABS_SAFE["rate"] == 0.03 and BENGEN_WORST_START == 1966
SAFE_QUOTE = ('an "absolutely safe" (to the extent history is a guide) initial withdrawal level is 3 percent')
assert SAFE_QUOTE.replace('"', "") in ("It is clear from Figure l(A) that an absolutely safe (to the extent history is a guide) "
                                       "initial withdrawal level is 3 percent, in that it ensures that portfolio longevity is "
                                       "never less than 50 years.")

# ------------------------------------------------------------------------- 1F: the Trinity grid (1999 update) and 1998's 95%
TRIN_ROWS = ["100% stocks", "75% stocks/25% bonds", "50% stocks/50% bonds", "25% stocks/75% bonds", "100% bonds"]
TRIN_ROW_S = ["100% STOCKS", "75 / 25", "50 / 50", "25 / 75", "100% BONDS"]
TRIN_COLS = [3, 4, 5, 6, 7]
TRIN_COL_S = ["3%", "4%", "5%", "6%", "7%"]
TRIN_VALUES = [[TRINITY_1999_30Y[r][k] for k in TRIN_COLS] for r in TRIN_ROWS]
assert [row[1] for row in TRIN_VALUES] == [98, 100, 95, 74, 19] and TRINITY_1999_N30 == 43
TRIN_HEAD = "TRINITY UNIVERSITY · SHARE OF PAST 30-YEAR PERIODS THAT LASTED"
TRIN_98 = "95%"
TRIN_98_SUB = ("4% START · HALF STOCKS", "THE 1998 STUDY")
assert TRINITY_1998["success_4pct_30y_50_50"] == 95 and TRINITY_1998["data"] == (1926, 1995)
TRIN_COUNT = ("43 PAST PERIODS COUNTED", "NOT A FORECAST")
TRIN_AXIS_R = "STOCKS / BONDS"
TRIN_AXIS_C = "FIRST-YEAR WITHDRAWAL"
NEXT_II = ("NEXT: II", "THE 25× SHORTCUT")

# ------------------------------------------------------------------------- the voice's figures for chapters II-VI (asserted now)
# II: 25x and its hidden assumption (steady-return arithmetic; ILLUSTRATION)
MULT_S = {r: "{:.1f}×".format(MULT[r]) for r in RATES}                 # 25.0x / 28.6x / 33.3x
assert MULT_S == {0.04: "25.0×", 0.035: "28.6×", 0.03: "33.3×"}
assert round(MULT[0.035]) == 29 and round(MULT[0.03]) == 33            # "about twenty-nine / about thirty-three"
ZERO_REAL_YEARS = LASTS_ZERO_REAL_4                                    # 25.0: returns = inflation -> exactly 25 years
REAL_NEEDED_S = "+{:.1f}% A YEAR ABOVE INFLATION".format(REAL_NEEDED[0.04] * 100)   # +1.3%
assert REAL_NEEDED_S == "+1.3% A YEAR ABOVE INFLATION" and round(ZERO_REAL_YEARS, 6) == 25.0
REAL_3_S = "{:.1f}%".format(REAL_NEEDED[0.03] * 100)                    # -0.7%: 3% lasts 30 years if returns trail inflation by up to 0.7 points
assert REAL_3_S == "-0.7%"
US_1PT = LASTS_US[(0.04, 0.04)]                                        # 28.5 years ($1M, 3% inflation, steady 4% return)
US_2PT = LASTS_US[(0.04, 0.05)]                                        # 33.6 years
assert round(US_1PT, 1) == 28.5 and round(US_2PT, 1) == 33.6           # "about twenty-eight and a half / thirty-three and a half"
# III: the order of returns (ILLUSTRATION: same 30 returns, opposite order; $1M, $40,000 + 3% a year)
SEQ_RETURNS_S = ["−20%", "−10%", "−6%"] + ["+8%"] * 27
assert SEQ_BAD_FIRST[:3] == [-0.20, -0.10, -0.06] and SEQ_BAD_FIRST[3:] == [0.08] * 27
SEQ_A_EMPTY_YEAR = SEQ_A[-1]["year"]                                   # 23
SEQ_B_END_S = "≈ ${:.1f} MILLION".format(seq_b_end / M)                # ≈ $1.8 MILLION ($1.83M)
assert SEQ_A_EMPTY_YEAR == 23 and SEQ_B_END_S == "≈ $1.8 MILLION" and round(seq_b_end / M, 2) == 1.83
SEQ_FAIL_S = MSTAR_2025["failures_with_loss_by_y5"]                    # "nearly 70%"
SEQ_GOOD5_S = MSTAR_2025["fail_after_good_5y"]                         # "only about a 4% chance"
SEQ_1966_S = MSTAR_2025["y1966"]["infl_5y"]                            # "more than 25%"
# IV: researchers now (dated)
MSTAR_RATES = [MSTAR[y]["rate"] for y in sorted(MSTAR)]                 # 3.3 3.8 4.0 3.7 3.9 4.1
assert MSTAR_RATES == [3.3, 3.8, 4.0, 3.7, 3.9, 4.1] and MSTAR[2026]["rate"] == max(MSTAR_RATES)
MSTAR_GLASSES = {y: 100 / MSTAR[y]["rate"] for y in MSTAR}              # the multiple in glasses: 30.3 ... 24.4
assert [round(MSTAR_GLASSES[y], 1) for y in sorted(MSTAR)] == [30.3, 26.3, 25.0, 27.0, 25.6, 24.4]
FEES_S = (MSTAR[2025]["rate"], MSTAR_2025["fees_1pct"])                 # 3.9 -> 3.4 with 1% fees
H35_S = MSTAR_2025["h35"]                                              # 3.5% for 35 years (Dec 2025)
BENGEN_NOW = 4.7                                                       # [MONEY-2025]
assert BENGEN_LATER[1][1] == BENGEN_NOW and FEES_S == (3.9, 3.4) and H35_S == 3.5
PFAU_S = (PFAU_2010["safe_4pct_in"], PFAU_2010["countries"])            # 4 of 17
assert PFAU_S == (4, 17)
# V: India (WB averages; the bill at 6% vs 3%; the worked example; the studies; the tail; EPS-95)
INFL_IN_S, INFL_US_S = "{:.1f}%".format(avg_in_00_24 * 100), "{:.1f}%".format(avg_us_00_24 * 100)
assert (INFL_IN_S, INFL_US_S) == ("6.1%", "2.6%")
BILL_IN_Y30_S = "≈ ₹{:.1f} LAKH / MONTH".format(MONTHLY_NEED_IN[-1] / LAKH)   # ≈ ₹2.7 LAKH (₹2,70,919)
BILL_US_Y30_S = "≈ ${:,.0f} / YEAR".format(round(YEARLY_NEED_US[-1], -3))      # ≈ $94,000 ($94,263)
assert BILL_IN_Y30_S == "≈ ₹2.7 LAKH / MONTH" and BILL_US_Y30_S == "≈ $94,000 / YEAR"
WORKED_4 = (full4 + 1, ran_out_age_4)                                  # runs out in year 29, at age 88
WORKED_3 = (round(left_at_90_3 / CRORE, 1), round(left_at_90_3_today / LAKH))   # ≈ ₹3.2 crore at 90 = ≈ ₹56 lakh today
assert WORKED_4 == (29, 88) and WORKED_3 == (3.2, 56)
SWR_X_S = "≈ {:.0f}–{:.0f}×".format(INDIA_SWR_MULT[0], INDIA_SWR_MULT[1])     # ≈ 29–33×
assert SWR_X_S == "≈ 29–33×"
E60_S = SRS["e60"]                                                     # 18.3 years ("about eighteen")
TAIL_S = round(p60_85 * 100)                                           # 26 in 100 live past 85 ("about one in four")
COUPLE_S = round(p_couple_one_85 * 100)                                # 45 in 100 (independent lives assumed)
assert (E60_S, TAIL_S, COUPLE_S) == (18.3, 26, 45)
EPS_SHARE_S = round(eps_under_1500_share * 100)                        # 60% got under ₹1,500 a month ("more than half")
assert EPS_SHARE_S == 60 and EPS95["pensioners"] == 8.15 * M
# VI: levers and lessons
CUT_S = (round(BENGEN_CUT["cut"] * 100), round(BENGEN_CUT["more_by_1949"] * 100))   # 5% cut -> 20% more wealth by 1949
FLEX_MAX_S = MSTAR_2025["flexible_max"]                               # 5.7% (Dec 2025)
OTHER_INCOME_S = (lakh_s(1 * LAKH), lakh_s(OTHER_INCOME_CUT_IN[0.04]), usd(10_000), usd(OTHER_INCOME_CUT_US))
assert CUT_S == (5, 20) and FLEX_MAX_S == 5.7 and OTHER_INCOME_S == ("₹1 LAKH", "₹25 LAKH", "$10,000", "$250,000")
LESSONS = ["KNOW YOUR YEARLY SPENDING", "25× IS A STARTING ESTIMATE, NOT A PROMISE",
           "CHECK THE ASSUMPTIONS: YEARS, INFLATION, FEES", "IN INDIA: HIGHER INFLATION, A LONG TAIL",
           "START EARLY · REVIEW EVERY YEAR"]               # drafts: stage 4 re-words any that repeat 3+ spoken words
LIMITS = ["PAST US DATA", "THE FUTURE IS UNKNOWN", "TAXES, FEES AND HEALTH COSTS VARY", "GENERAL EDUCATION, NOT ADVICE"]

# ------------------------------------------------------------------------- the J plates (chapter titles) and U plates (payoffs)
CHAPTERS = {1: ("I", "WHERE 4% CAME FROM", "BENGEN 1994 · TRINITY 1998"),
            2: ("II", "THE 25× SHORTCUT", "AND ITS HIDDEN ASSUMPTION"),
            3: ("III", "THE ORDER OF RETURNS", "SAME RETURNS, OPPOSITE ORDER"),
            4: ("IV", "WHAT RESEARCHERS SAY NOW", "ESTIMATES, DATED"),
            5: ("V", "INDIA", "INFLATION, TIME, PENSIONS"),
            6: ("VI", "THE LEVERS AND THE LESSON", "WHAT MATTERS MORE THAN THE NUMBER")}
PAYOFF = {1: ("STOP I · WHERE 4% CAME FROM", "BENGEN: NO PAST START RAN OUT BEFORE 33 YEARS", "A RULE FROM US HISTORY"),
          2: ("STOP II · THE 25× SHORTCUT", "AT RETURNS = INFLATION, 25× LASTS 25 YEARS", "GROWTH STRETCHES IT"),
          3: ("STOP III · THE ORDER OF RETURNS", "SAME 30 RETURNS: EMPTY IN YEAR 23, OR ≈ $1.8M", "EARLY YEARS MATTER MOST"),
          4: ("STOP IV · WHAT RESEARCHERS SAY NOW", "MORNINGSTAR: 3.3% TO 4.1% IN SIX REPORTS", "AN ESTIMATE, NOT A LAW"),
          5: ("STOP V · INDIA", "HIGHER INFLATION · A LONG TAIL · SMALL PENSIONS", "STUDIES: 3–3.5%"),
          6: ("STOP VI · THE LEVERS", "FLEXIBILITY · OTHER INCOME · GUARANTEED INCOME", "KNOW YOUR SPENDING")}
LEGEND = ("HOW MUCH MONEY DO YOU NEED TO RETIRE?", UNIT_S + " · " + UNIT_IN + " · " + UNIT_US,
          NOT_ADVICE + " · " + PAST_RESULTS)
assert all(len(v[0]) <= 4 for v in CHAPTERS.values())
