# =====================================================================================================================
# ============================== THE STAGE-3 BLOCK (30 Dec 2026): chapters IV-V (lines 59-86) =========================
# =====================================================================================================================
# Every on-screen string of chapters IV and V that the blocks above do not already hold, each computed from the MODEL
# BLOCK / FILM BLOCK / STAGE-2 BLOCK above and asserted. No new research: every figure is the research file's (or
# arithmetic on it). Names start with S4_ (chapter IV) or S5_ (chapter V) (+ NEXT_V, NEXT_VI). Rule 5: none of these
# strings repeats 3+ consecutive words of the line spoken while it is on screen (checked with rule437.py).

# ------------------------------------------------------------------------- IV-A (59-61): Morningstar's six dated estimates
S4_YEARS = sorted(MSTAR)                                    # report years 2021 ... 2026
S4_RATES = [MSTAR[y]["rate"] for y in S4_YEARS]
assert S4_RATES == MSTAR_RATES == [3.3, 3.8, 4.0, 3.7, 3.9, 4.1]
S4_RATES_S = ["{:.1f}%".format(r) for r in S4_RATES]
assert S4_RATES_S == ["3.3%", "3.8%", "4.0%", "3.7%", "3.9%", "4.1%"]


def _s4_pub(y):
    """the PUBLICATION month on screen (the report names run a year ahead); 2021-22: the month is SECOND -> the year only"""
    p = MSTAR[y]["published"]
    if "SECOND" in p:
        return str(y)
    _d, mon, yr = p.split()
    return (mon + " " + yr).upper()


S4_PUB = [_s4_pub(y) for y in S4_YEARS]
assert S4_PUB == ["2021", "2022", "NOV 2023", "DEC 2024", "DEC 2025", "DEC 2026"]
assert "SECOND" in MSTAR[2021]["published"] and "SECOND" in MSTAR[2022]["published"]
S4_SCALE_MAX = 5                                            # the tubes' scale: 0-5% (never start the axis at 3%)
S4_SCALE = {0: "0", 1: "1%", 2: "2%", 3: "3%", 4: "4%", 5: "5%"}
assert max(S4_RATES) < S4_SCALE_MAX and min(S4_SCALE) == 0
S4_HEAD_A = "MORNINGSTAR'S YEARLY ESTIMATE · SINCE {}".format(S4_YEARS[0])
S4_NOTE_A = "A RESEARCH SOURCE · US RETIREES · DATES = WHEN PUBLISHED · " + SRC_MSTAR26_VIA.split(" · ")[0]   # ... 4.1% AS REPORTED BY BLOOMBERG
S4_ROW_HEAD = ("PUBLISHED", "ESTIMATE")
S4_CITED = ("2021–22 RATES:", "AS CITED IN THE", "2023–25 REPORTS")    # [MSTAR-2021/2022]: rates READ in the later reports
S4_BENGEN_LINE = ("DASHED: 4%,", "BENGEN 1994")
assert BENGEN_RATE == 0.04 and S4_YEARS[0] == 2021
S4_RECORD = ("A RECORD", "HIGHEST OF THE SIX", "VIA BLOOMBERG", MSTAR[2026]["published"].upper())
assert S4_RECORD[3] == "8 DEC 2026" and MSTAR[2026]["rate"] == max(S4_RATES) and MSTAR_RECORD_2026 == "a record for the annual report"
assert SRC_MSTAR26_VIA == "4.1% AS REPORTED BY BLOOMBERG · 8 DEC 2026"

# ------------------------------------------------------------------------- IV-B (62-63): why it moves (a seesaw: a picture)
S4_HEAD_B = "WHY THE ESTIMATE MOVES"
S4_NOTE_B = "TWO PULLS NAMED IN MORNINGSTAR'S REPORTS · A PICTURE, NOT A MODEL"
S4_BOND_S, S4_SHARES_S = "BOND YIELDS UP", "SHARES EXPENSIVE"
S4_UP_S, S4_DOWN_S = "ESTIMATE UP", "ESTIMATE DOWN"
S4_UST_FIG = "{:.2f}% TO {:.2f}%".format(UST10_2026["start_2026"], UST10_2026["dec_4_2026"])
assert S4_UST_FIG == "4.15% TO 5.01%"                      # [BLOOMBERG-2026], READ*
S4_UST_SUB = ("US 10-YEAR TREASURY YIELD", "START OF 2026 TO 4 DEC 2026 · VIA BLOOMBERG")
S4_EG_UP = ("NOV 2023: UP TO {:.1f}%".format(MSTAR[2023]["rate"]), "ON HIGHER BOND YIELDS")
assert MSTAR[2023]["rate"] > MSTAR[2022]["rate"] and "higher fixed-income yields" in MSTAR[2023]["why"]
assert MSTAR[2023]["published"] == "13 Nov 2023" and S4_EG_UP[0] == "NOV 2023: UP TO 4.0%"
S4_EG_DOWN = ("DEC 2024: DOWN TO {:.1f}%".format(MSTAR[2024]["rate"]), "ON PRICIER SHARES, LOWER YIELDS")
assert MSTAR[2024]["rate"] < MSTAR[2023]["rate"] and "higher equity valuations" in MSTAR[2024]["why"]
assert "lower fixed-income yields" in MSTAR[2024]["why"] and MSTAR[2024]["published"] == "11 Dec 2024"
S4_PAN_S, S4_WEIGHT_S, S4_TUBE_S = "YIELDS", "SHARES", "THE ESTIMATE"

# ------------------------------------------------------------------------- IV-C (64-66): what it assumes; 1% fees
S4_HEAD_C = "WHAT THE ESTIMATE ASSUMES"
S4_NOTE_C = "MORNINGSTAR'S BASE CASE FOR A NEW US RETIREE"
S4_TAGS = [("30", "YEARS"), ("9 IN 10", "TRIALS PASS"), ("≈ 40%", "IN SHARES"), ("TAXES", "& FEES")]
assert HORIZON == 30 and MSTAR_SUCCESS_MIN / MSTAR_TRIALS == 0.90 and MSTAR[2026]["equity"].startswith("40% stocks")
S4_TAG_X = "NOT INCLUDED"                                   # Morningstar: "it doesn't incorporate the impact of expenses or taxes"
S4_TAG_SRC = ("PASS = MONEY LEFT AFTER 30 YEARS", "40% SHARES: THE DEC 2026 BASE CASE, VIA BLOOMBERG")
S4_FEE_HEAD = "PUBLISHED DEC 2025"
assert MSTAR[2025]["published"] == "3 Dec 2025"
S4_FEE_NO = "NO FEES: {:.1f}%".format(FEES_S[0])
S4_FEE_WITH = "WITH 1% FEES:"
S4_FEE_FIG = "{:.1f}%".format(FEES_S[1])
assert (S4_FEE_NO, S4_FEE_FIG) == ("NO FEES: 3.9%", "3.4%") and MSTAR_2025["fees_1pct"] == 3.4
S4_FEE_DISH = "FEES"

# ------------------------------------------------------------------------- IV-D (67): 35 years -> 3.5% (Dec 2025)
S4_HEAD_D = "LONGER RETIREMENT, LOWER START"
S4_NOTE_D = "MORNINGSTAR · PUBLISHED DEC 2025 · SAME 90% TEST · " + UNIT_S
S4_ROWS_D = [("30 YEARS", "{:.1f}%".format(MSTAR[2025]["rate"])), ("35 YEARS", "{:.1f}%".format(H35_S))]
assert S4_ROWS_D == [("30 YEARS", "3.9%"), ("35 YEARS", "3.5%")] and MSTAR_2025["h35"] == 3.5
S4_PLUS5 = "+{} YEARS".format(35 - HORIZON)
assert S4_PLUS5 == "+5 YEARS"

# ------------------------------------------------------------------------- IV-E (68): Bengen now: 4.7% (Money.com, Aug 2025)
S4_HEAD_E = "BENGEN, THEN AND NOW"
S4_NOTE_E = SRC_MONEY25                                     # BENGEN, AS REPORTED BY MONEY.COM · 15 AUG 2025
S4_BENGEN_YEAR = 1994
assert "October {}".format(S4_BENGEN_YEAR) in BENGEN["published"] and PAPER_HEAD == "OCTOBER {}".format(S4_BENGEN_YEAR)
S4_TUBES_E = [(str(S4_BENGEN_YEAR), "{:.0f}%".format(BENGEN_RATE * 100)), (BENGEN_LATER[1][0].upper(), "{:.1f}%".format(BENGEN_NOW))]
assert S4_TUBES_E == [("1994", "4%"), ("AUG 2025", "4.7%")] and BENGEN["published"].startswith("Journal of Financial Planning, October 1994")
S4_NOW_USD = "= {} IN YEAR 1 ON $1M".format(usd(BENGEN_NOW / 100 * POT_US[0.04]))
assert S4_NOW_USD == "= $47,000 IN YEAR 1 ON $1M"          # [MONEY-2025]: "$47,000 in year one on $1 million"
S4_MIX = [("HIS 1994 TEST", ("HALF US STOCKS", "HALF US TREASURY NOTES")),
          ("HIS 2025 UPDATE ADDS", ("INTERNATIONAL STOCKS", "SMALL & MID-SIZE COMPANY STOCKS"))]
assert TEST_MIX == "HALF US STOCKS · HALF US TREASURY NOTES"

# ------------------------------------------------------------------------- IV-F (69-71): beyond the US (Pfau, Dec 2010)
S4_HEAD_F = "BEYOND THE US"
S4_NOTE_F = SRC_PFAU10                                      # PFAU · JOURNAL OF FINANCIAL PLANNING · DEC 2010
S4_US = ("THE US", "THE DATA BEHIND 4%", "A FAVORABLE CENTURY FOR RETURNS")    # Pfau: "a particularly favorable climate for asset returns in the 20th century"
S4_TRAY = "{} DEVELOPED MARKETS · {} YEARS OF DATA".format(PFAU_2010["countries"], PFAU_2010["years_data"])
assert S4_TRAY == "17 DEVELOPED MARKETS · 109 YEARS OF DATA"
S4_SAFE_FIG = "4% SAFE IN {} OF {}".format(*PFAU_S)
assert S4_SAFE_FIG == "4% SAFE IN 4 OF 17"
S4_SAFE_SUB = ("SAFE = LASTED 30 YEARS FROM EVERY START YEAR,", "EVEN WITH OPTIMISTIC ASSUMPTIONS")
assert PFAU_2010["retire_years"] == (1900, 1979)
S4_SORTED = "SCHEMATIC, SORTED · WHICH FOUR: NOT SHOWN"
S4_INDIA_NOT = "INDIA WAS NOT ONE OF THE 17"                # never "4% failed in India"
NEXT_V = ("NEXT: V", "INDIA")
assert NEXT_V[1] == CHAPTERS[5][1]

# ------------------------------------------------------------------------- V-A (72-75): prices; the bills (ILLUSTRATION)
S5_HEAD_A = "PRICES: INDIA AND THE US"
S5_NOTE_A = SRC_WB                                          # WORLD BANK · CONSUMER PRICES · 2000–2024
S5_TH_LAB = ("INDIA", "US")
S5_TH_FIG = ("≈ " + INFL_IN_S, "≈ " + INFL_US_S)            # ≈ 6.1% / ≈ 2.6%
S5_TH_SUB = "A YEAR, ON AVERAGE"
S5_TH_VAL = (avg_in_00_24 * 100, avg_us_00_24 * 100)        # the columns' heights (a picture of the averages)
S5_TH_TICKS = {2: "2%", 4: "4%", 6: "6%", 8: "8%"}
assert S5_TH_FIG == ("≈ 6.1%", "≈ 2.6%") and max(S5_TH_VAL) < max(S5_TH_TICKS)
S5_BILL_NOTE = ILLUSTRATION + " · BILLS RISING A STEADY 6% (₹) AND 3% ($) · NOT A FORECAST"
assert (INFL_IN, INFL_US) == (0.06, 0.03) and abs(INFL_IN * 100 - avg_in_00_24 * 100) < 0.1 and abs(INFL_US * 100 - avg_us_00_24 * 100) < 0.5
S5_BILL_IN = [MONTHLY_NEED_IN[k] / SPEND_IN_MONTH for k in range(HORIZON)]     # year 1 = 1.00 ... year 30 = 5.42
S5_BILL_US = [YEARLY_NEED_US[k] / SPEND_US for k in range(HORIZON)]            # year 1 = 1.00 ... year 30 = 2.36
assert round(S5_BILL_IN[-1], 2) == round(GROWTH_IN_Y30, 2) == 5.42 and round(S5_BILL_US[-1], 2) == round(GROWTH_US_Y30, 2) == 2.36
S5_ROW_IN = ("₹ EXAMPLE · 6% A YEAR", "YEAR 1: " + inr(SPEND_IN_MONTH) + " / MONTH", "YEAR 30:", BILL_IN_Y30_S)
S5_ROW_US = ("$ EXAMPLE · 3% A YEAR", "YEAR 1: " + usd(SPEND_US) + " / YEAR", "YEAR 30:", BILL_US_Y30_S)
assert S5_ROW_IN[1] == "YEAR 1: ₹50,000 / MONTH" and S5_ROW_US[1] == "YEAR 1: $40,000 / YEAR"
assert S5_ROW_IN[3] == "≈ ₹2.7 LAKH / MONTH" and S5_ROW_US[3] == "≈ $94,000 / YEAR"
S5_SEP = "$ AND ₹ ARE SEPARATE EXAMPLES · NOT A CONVERSION"            # F.SEPARATE, shorter (HOOK_NOTE's words)
assert "$ AND ₹ ARE SEPARATE EXAMPLES" in HOOK_NOTE

# ------------------------------------------------------------------------- V-B (76-77): the ₹ pot drawn down (ILLUSTRATION)
S5_HEAD_B = "THE ₹ POT, YEAR BY YEAR"
S5_NOTE_B = ILLUSTRATION + " · RETURNS: A STEADY 7% · INFLATION: 6% · NO TAX OR FEES · RETIRE AT 60"   # not "steady 7% return" (line 76)
assert R_IN_MAIN == 0.07 and INFL_IN == 0.06 and RETIRE_AGE == 60
S5_UNIT_B = "1 GLASS = 1 YEAR'S SPENDING, AT THAT YEAR'S PRICES"
S5_ROW_A = (crore_s(POT_IN[0.04]) + " · 4%", "25 GLASSES")             # not "₹1.5 crore at 4%" (line 76 says it)
S5_ROW_B = (crore_s(POT_IN[0.03]) + " · 3%", ("33", "⅓"), "GLASSES")
assert S5_ROW_A[0] == "₹1.5 CRORE · 4%" and S5_ROW_B[0] == "₹2 CRORE · 3%"
# the pot in glasses of THAT year's spending, at the start of each year (after the last year: rupees left / next year's need)
S5_LV_A = [rows4[k]["start"] / YEARLY_NEED_IN[k] for k in range(len(rows4))]          # years 1..29 (29: runs out)
S5_LV_B = [rows3[k]["start"] / YEARLY_NEED_IN[k] for k in range(HORIZON)] + [rows3[HORIZON - 1]["end"] / (SPEND_IN * (1 + INFL_IN) ** HORIZON)]
assert len(S5_LV_A) == WORKED_4[0] == 29 and rows4[-1]["ran_out"] and 0 < S5_LV_A[-1] < 1 and all(v >= 1 for v in S5_LV_A[:-1])
assert abs(S5_LV_A[0] - GLASSES_A) < 1e-9 and abs(S5_LV_B[0] - GLASSES_B) < 1e-9 and len(S5_LV_B) == HORIZON + 1
assert abs(S5_LV_B[-1] * SPEND_IN - left_at_90_3_today) < 1e-3 and round(S5_LV_B[-1], 1) == 9.4
S5_AGES = {k: str(RETIRE_AGE + k) for k in range(0, HORIZON + 1, 5)}                   # ruler notches: age 60 .. 90
assert S5_AGES[0] == "60" and S5_AGES[30] == "90"
S5_EMPTY = ("EMPTY IN YEAR", str(WORKED_4[0]), "AGE", str(WORKED_4[1]))
assert S5_EMPTY[1:] == ("29", "AGE", "88") and RETIRE_AGE + WORKED_4[0] - 1 == WORKED_4[1]
S5_AT90 = ("AT {}:".format(RETIRE_AGE + HORIZON), "≈ ₹{:.1f} CRORE".format(WORKED_3[0]), "≈ ₹{} LAKH AT TODAY'S PRICES".format(WORKED_3[1]),
           "≈ {:.1f} GLASSES LEFT · {}".format(S5_LV_B[-1], COMPUTED))
assert S5_AT90 == ("AT 90:", "≈ ₹3.2 CRORE", "≈ ₹56 LAKH AT TODAY'S PRICES", "≈ 9.4 GLASSES LEFT · COMPUTED")
S5_AGE_S = "AGE"

# ------------------------------------------------------------------------- V-C (78-81): the Indian studies; loop B answered
S5_HEAD_C = "BELOW 4%: TWO STUDIES FOR INDIA"
S5_NOTE_C = "BOTH WORKING PAPERS · FINDINGS " + SRC_SWR_VIA         # AS SUMMARISED BY BUSINESS TODAY · 21 JUL 2025
S5_SAR = ("RAVI SARAOGI · WORKING PAPER, 2022", "SIMULATIONS AT A 4% START · SCHEMATIC")
S5_SAR_FIG, S5_SAR_SUB = "NEARLY 1 IN 3", "EMPTIED TOO SOON"
S5_TRIALS = (30, 9)                                         # the schematic tray: 9 of 30 = 30% ("nearly a third")
assert 0.25 < S5_TRIALS[1] / S5_TRIALS[0] < 1 / 3 and "nearly one-third" in INDIA_SWR_STUDIES[0][2]
S5_RAJU = "RAJAN RAJU & RAVI SARAOGI · WORKING PAPER, 2024"
S5_RANGE = "{:.0f}–{:.1f}%".format(INDIA_SWR_RANGE[0] * 100, INDIA_SWR_RANGE[1] * 100)
assert S5_RANGE == "3–3.5%"
S5_RANGE_X = SWR_X_S                                        # ≈ 29–33×
S5_TICKS = ("3.5%: " + MULT_S[0.035], "3%: " + MULT_S[0.03], "4%: 25×")
assert S5_TICKS == ("3.5%: 28.6×", "3%: 33.3×", "4%: 25×")
S5_UNIT_C = S2_UNIT_ALT                                     # 1 GLASS = 1 YEAR'S SPENDING (line 81 says "a year of spending")
S5_LOOP_B = ("QUESTION B", LOOPS[1][1], LOOPS[1][2], "ANSWERED: HIGHER INFLATION")     # 1B's question, answered by 5A-5B
assert LOOPS[1][0] == "B"

# ------------------------------------------------------------------------- V-D (82-84): the average and the tail (SRS 2016-20)
S5_HEAD_D = "TIME: THE AVERAGE AND THE TAIL"
S5_NOTE_D = SRC_SRS
S5_AGE_TICKS = {60: "60", 70: "70", 80: "80", 90: "90", 100: "100"}
S5_E60_FIG = "≈ {:.0f} MORE YEARS".format(E60_S)
S5_E60_SUB = "AN AVERAGE · {:.1f} AT 60".format(E60_S)
assert S5_E60_FIG == "≈ 18 MORE YEARS" and S5_E60_SUB == "AN AVERAGE · 18.3 AT 60"
S5_TOK_HEAD = "100 WHO REACH 60"
S5_TAIL_FIG, S5_TAIL_SUB = "{} IN 100".format(TAIL_S), "PASS 85"
assert S5_TAIL_FIG == "26 IN 100" and round(p60_85 * 100) == 26
S5_P85_M, S5_P85_F = round(p60_85_m * 100), round(p60_85_f * 100)
assert (S5_P85_M, S5_P85_F) == (23, 29)
S5_COUPLE = ("A MAN AND A WOMAN, BOTH 60:", "≈ {} IN 100".format(COUPLE_S), "ONE OR BOTH PASS 85",
             COMPUTED + " · INDEPENDENT LIVES ASSUMED", "MEN {} IN 100 · WOMEN {} IN 100 (SRS)".format(S5_P85_M, S5_P85_F))
assert S5_COUPLE[1] == "≈ 45 IN 100" and abs(1 - (1 - S5_P85_M / 100) * (1 - S5_P85_F / 100) - 0.45) < 0.01
S5_COIN = "COIN FLIP: 50"

# ------------------------------------------------------------------------- V-E (85): EPS-95 (31 Mar 2025)
S5_HEAD_E = "EPS-95 PENSIONS"
S5_NOTE_E = SRC_EPS                                         # EPS-95 · LABOUR MINISTRY DATA (VIA PTI) · 31 MAR 2025
assert EPS95["as_of"] == "31 Mar 2025"
S5_EPS_N = "{:.2f} MILLION PENSIONERS".format(EPS95["pensioners"] / M)
S5_EPS_FIG = "{}%".format(EPS_SHARE_S)
S5_EPS_SUB = "UNDER {} / MONTH".format(inr(1500))                      # not "got under ₹1,500" (line 85)
S5_EPS_CT = "≈ {:.1f} MILLION OF {:.2f} MILLION".format(EPS95["under_1500"] / M, EPS95["pensioners"] / M)
S5_EPS_FILL = eps_under_1500_share * 100                    # 60.3: the share tube's fill
assert (S5_EPS_N, S5_EPS_FIG, S5_EPS_SUB, S5_EPS_CT) == ("8.15 MILLION PENSIONERS", "60%", "UNDER ₹1,500 / MONTH",
                                                         "≈ 4.9 MILLION OF 8.15 MILLION") and S5_EPS_FILL > 50
S5_HALF = "HALF"

# ------------------------------------------------------------------------- V-F (86): save more?
S5_SAVE, S5_SAVE_SUB = "SAVE MORE?", "THE ONLY LEVER?"
S5_GAP_S = GAP_SUB + ": " + GAP_S                           # THE GAP: ₹50 LAKH (1A's 8⅓ glasses)
assert S5_GAP_S == "THE GAP: ₹50 LAKH"
NEXT_VI = ("NEXT: VI", "THE LEVERS")
assert CHAPTERS[6][1].startswith(NEXT_VI[1])
