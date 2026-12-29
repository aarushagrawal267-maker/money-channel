# =====================================================================================================================
# ============ THE FILM BLOCK (stage 1, 29 Dec 2026): every on-screen and spoken number, computed and asserted ===========
# ============ (later stages: never edit this block; add yours below it, above the `__main__` line) ==================
# =====================================================================================================================
import math as _math


def grp(n):
    """Indian digit grouping: 328594 -> '3,28,594'; 102400 -> '1,02,400'; 9500 -> '9,500'"""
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


def inr(n):
    """₹ with Indian grouping: inr(10000) -> '₹10,000'"""
    return "₹" + grp(n)


def usd(n):
    """US$ with Western grouping: usd(1100) -> '$1,100'"""
    return "$" + f"{int(round(n)):,}"


assert grp(328594) == "3,28,594" and grp(102400) == "1,02,400" and grp(9500) == "9,500" and grp(178650) == "1,78,650"
assert inr(10250) == "₹10,250" and usd(1100) == "$1,100" and grp(37500) == "37,500" and grp(5884480) == "58,84,480"

# ------------------------------------------------------------------ dated labels (source lines on screen; short forms)
NOMINAL = "NOMINAL ₹ · NOT ADJUSTED FOR INFLATION"
NOMINAL_ALL = "ALL ₹ FIGURES NOMINAL"
COMPUTED = "COMPUTED"
RECREATION = "RECREATION · ONLY THE PUBLISHED WORDS"
ILLUSTRATION = "ILLUSTRATION"
NOT_ADVICE = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
NOT_AFFILIATED = "NOT AFFILIATED WITH INFOSYS"
DISCLAIMER = NOT_ADVICE + " · " + NOT_AFFILIATED
PAST_RETURNS = "PAST RETURNS DO NOT PREDICT FUTURE RETURNS"
SRC_SUDHA = "SUDHA MURTY'S OWN ACCOUNT · BUSINESS TODAY · 15 MAR 2024"
SRC_SUDHA_SHORT = "HER ACCOUNT · BUSINESS TODAY · 15 MAR 2024"
SRC_FY26 = "INFOSYS RESULTS FOR FY2025-26 · 23 APR 2026"
SRC_20F = "INFOSYS 20-F · FILED 15 JUN 2026"
SRC_20F_EMP = "EMPLOYEES AT 31 MAR 2026 · INFOSYS 20-F"
SRC_KW = "N. R. NARAYANA MURTHY · WHARTON TALK · 20 MAY 2001"
SRC_CW = "N. R. NARAYANA MURTHY · COMPUTERWORLD · 1 AUG 2006"
SRC_AR2000 = "MURTHY'S NOTE 'ADIEU, NSR' · ANNUAL REPORT · 11 APR 2000"
SRC_F1 = "INFOSYS PROSPECTUS (NASDAQ) · 11 MAR 1999"
SRC_FI09 = "FORBES INDIA'S ACCOUNT · 5 JUN 2009"
SRC_BT11 = "BUSINESS TODAY · 9 JAN 2011"
SRC_FI15 = "FORBES INDIA (NEMISH SHAH'S ACCOUNT) · 2 FEB 2015"
SRC_FRED81 = "AT ₹8.91 PER $ · JUL 1981 AVERAGE · FRED · COMPUTED"
SRC_FRED93 = "AT ₹30.04 PER $ · FEB 1993 AVERAGE · FRED · COMPUTED"
SRC_MCAP = "AS OF 28 DEC 2026 · COMPUTED FROM THE NSE CLOSE AND THE SHARE COUNT"
SRC_Q2 = "QUARTER TO SEP 2026 · INFOSYS · 23 OCT 2026"
FY26_LABEL = "FY2025-26 · YEAR TO 31 MAR 2026"

# ------------------------------------------------------------------ the unit
UNIT_DOT = "ONE DOT = ONE PERSON"
DOT_GROUPS = FOUNDERS_N                                          # 1B: one block per founder (TRUE_SCALE: "46,942 dots behind each founder")
DOT_N = FY26["employees"]                                        # 3,28,594 dots in all
DOT_G_N = DOT_N // DOT_GROUPS                                    # 46,942 a block
DOT_G_COLS, DOT_G_ROWS = 91, 516                                 # a block: 91 x 516 cells, the last row cut short
DOT_G_EMPTY = DOT_G_COLS * DOT_G_ROWS - DOT_G_N                  # 14 cells left empty per block
assert DOT_G_N * DOT_GROUPS == DOT_N and DOT_G_N == employees_per_founder == 46_942
assert DOT_G_EMPTY == 14 and DOT_G_COLS * (DOT_G_ROWS - 1) < DOT_G_N
DOT_HEADS = "ONE CORAL DOT ABOVE EACH BLOCK = A FOUNDER"

# ------------------------------------------------------------------ 1A: THE HOOK (frame 0): ₹10,000 then vs every 0.18 s
SEED_S = inr(SEED_RS)                                            # ₹10,000
HOOK_YEAR = str(FOUNDED.year)                                    # 1981
HOOK_L_SUB = "SUDHA MURTY · HER SAVINGS"                # (rule 5: not the spoken 'from Sudha Murty's savings')
SECS_S = f"{seconds_per_seed:.2f} s"                             # 0.18 s
assert SECS_S == "0.18 s" and seconds_per_seed < 0.2             # the voice: "in under a fifth of a second"
PER_SEC_S = inr(round(rev_per_second, -1))                       # ₹56,650 a second (FY26 average)
assert PER_SEC_S == "₹56,650"
FY26_REV_CR_S = inr(FY26["rev_rs_crore"]) + " CRORE"             # ₹1,78,650 CRORE
assert FY26_REV_CR_S == "₹1,78,650 CRORE"
HOOK_R_HEAD = "FY2025-26"
HOOK_R_SUB = "₹10,000 OF REVENUE, ON AVERAGE, EVERY"
HOOK_R_NOTE = f"{FY26_REV_CR_S} IN THE YEAR = {PER_SEC_S} A SECOND"
WATCH_LABEL = "WHILE YOU WATCH · AT THE FY2025-26 AVERAGE"


def watch_rs(t):
    """1A's counter: whole ₹10,000 steps taken in at the FY2025-26 average rate in t seconds (never an in-between value:
    every value shown is n x ₹10,000, n = floor(t / 0.1765))"""
    n = int(max(0.0, t) / seconds_per_seed)
    return n * SEED_RS


assert watch_rs(1.0) == 50_000 and watch_rs(10.0) == 5_60_000 and watch_rs(0.1) == 0

# ------------------------------------------------------------------ 1B: seven founders vs 3,28,594 employees (one scale)
FOUNDERS_S = str(FOUNDERS_N)                                     # 7
EMP26_S = grp(FY26["employees"])                                 # 3,28,594
assert EMP26_S == "3,28,594" and FY26["employees"] == EMPLOYEES["FY2026"]
PER_FOUNDER_S = "≈ " + grp(employees_per_founder) + " FOR EVERY FOUNDER"   # ≈ 46,942
assert employees_per_founder == 46_942

# ------------------------------------------------------------------ 1C: the question (a phone line took a year), copyable?
PHONE_WAIT_S = f"{WAIT_TELEPHONE_YEARS} YEAR"                    # 1 YEAR
PHONE_HEAD = "A TELEPHONE CONNECTION"
COPY_CARDS = ("YOU CAN COPY", "YOU CAN'T COPY")                # flaps, opened in chapter VI

# ------------------------------------------------------------------ 1D: the three open questions (answered later)
LOOP_A = ("A", "1990 · AN OFFER TO SELL", "PRICE: $ ?", "OPENS AT STOP II")          # line 6; answered lines 29-33
LOOP_B = ("B", "1993 · THE PUBLIC ISSUE", "100 SHARES → ₹ ?", "OPENS AT STOP VI")     # line 7; answered lines 85-89
LOOP_C = ("C", "BY APRIL 2000", "DOLLAR MILLIONAIRES", "OPENS AT STOP V")             # lines 8-9; answered lines 71-75
assert NEAR_SALE["year"] - FOUNDED.year == 9                    # "nine years in"
assert IPO_LOT_SHARES == 100                                    # "a hundred shares"
MILLIONAIRES_S = "≈ " + str(DOLLAR_MILLIONAIRES_APR2000)        # ≈ 270 ("about 270"; their word: "around")
FOUNDERS_OUT_S = "FOUNDERS: OUTSIDE THE PLAN"                   # 1999 prospectus: "not eligible"; AR 2001: excluded themselves
ROUTE = [("I", "THE START"), ("II", "THE WAIT"), ("III", "THE ISSUE"), ("IV", "THE MODEL"), ("V", "THE SHARE"),
         ("VI", "TODAY")]

# ------------------------------------------------------------------ 1E: registered 2 Jul 1981, Pune; the seven founders
REG_DAY = "2 JUL"
REG_YEAR = str(FOUNDED.year)
REG_PLACE = "PUNE"
REG_NAME = "INFOSYS CONSULTANTS PVT. LTD."                       # FIRST_NAME, abbreviated (the voice says it in full)
assert FIRST_NAME == "Infosys Consultants Private Limited" and FOUNDED == date(1981, 7, 2)
SRC_REG = "INFOSYS 20-F · INCORPORATED 2 JULY 1981, PUNE"
NAMES = ["N. R. NARAYANA MURTHY", "NANDAN M. NILEKANI", "N. S. RAGHAVAN", "S. GOPALAKRISHNAN", "K. DINESH",
         "S. D. SHIBULAL", "ASHOK ARORA"]                        # FOUNDERS order; Arora SECOND (later lists)
assert [n.split(".")[-1].split()[-1] for n in NAMES[:6]] == [f[0].split()[-1].upper() for f in FOUNDERS[:6]]
NAMES_NOTE = "SIX NAMES AS IN THE 1999 PROSPECTUS · ASHOK ARORA AS IN LATER LISTS"

# ------------------------------------------------------------------ 1F: ₹10,250 -> ₹10,000 (40 of 41 squares of ₹250)
HAD_S = inr(SUDHA_HAD_RS)                                       # ₹10,250
GAVE_S = inr(SEED_RS)                                           # ₹10,000
SQUARE_RS = 250                                                 # one square of the strip = ₹250
SQ_N, SQ_GAVE = SUDHA_HAD_RS // SQUARE_RS, SEED_RS // SQUARE_RS
assert SQ_N * SQUARE_RS == SUDHA_HAD_RS and SQ_GAVE * SQUARE_RS == SEED_RS and (SQ_N, SQ_GAVE) == (41, 40)
LEFT_S = inr(SUDHA_HAD_RS - SEED_RS)                            # ₹250 (arithmetic)
SHARE_S = f"{seed_share_of_savings:.1%}"                        # 97.6%
assert SHARE_S == "97.6%"
UNIT_SQ = "ONE SQUARE = ₹250"
QUOTE_SRC = "SUDHA MURTY · INDIA TODAY CONCLAVE · 15 MAR 2024 (BUSINESS TODAY)"
WRITE_OFF_S = "READY TO WRITE IT OFF · HER WORDS, 2024"         # paraphrase of "I assumed I will write off ..."
USD81 = round(SEED_USD_1981, -2)                                # $1,100 ("about eleven hundred dollars at the time")
assert USD81 == 1_100 and abs(SEED_USD_1981 - 1_123) < 1
USD81_S = "≈ " + usd(USD81)
NEXT_I = "NEXT: II · THE WAIT"

# ------------------------------------------------------------------ the voice's figures for chapters II-VI (asserted now;
# later stages lay them out and add their own on-screen strings in their blocks)
assert 1983 - FOUNDED.year == 2                                  # line 18 "By 1983 ... Bengaluru" (Murthy, AR 2000)
assert (1990 - 1981, 1991 - 1981) == (9, 10)                     # line 22 Dinesh / Shibulal "for about a decade"
assert (WAIT_TELEPHONE_YEARS, WAIT_COMPUTER_LICENCE_YEARS, WAIT_FOREX_DAYS) == (1, 2, 15)   # lines 24-26
assert NEAR_SALE["offer_usd"] == 1_000_000                       # line 30 "one million dollars"
ISSUE_S = inr(IPO_PRICE_RS)                                      # ₹95 (line 38)
PAR_S, PREM_S = inr(IPO_PAR_RS), inr(IPO_PREMIUM_RS)             # ₹10 + ₹85 (line 39)
PRICE_X_PAR = IPO_PRICE_RS / IPO_PAR_RS                          # 9.5 times face value
ISSUE_USD = round(ipo_price_usd_1993)                            # "about three dollars a share" (line 40)
assert ISSUE_USD == 3 and abs(ipo_price_usd_1993 - 3.16) < 0.01 and PRICE_X_PAR == 9.5
MS_PCT_S = f"{MORGAN_STANLEY_PCT}%"                              # 13% (line 43, BT 2011)
IPO_USD_S = "$4.4 MILLION"                                       # line 45
assert IPO_GROSS_USD == 4.4e6
IPO_RS_S = f"≈ ₹{IPO_GROSS_RS / CRORE:.1f} CRORE"                # ≈ ₹13.2 CRORE ("around thirteen crore", COMPUTED)
assert IPO_RS_S == "≈ ₹13.2 CRORE" and round(IPO_GROSS_RS / CRORE) == 13
LOT_COST_S = inr(IPO_LOT_COST_RS)                                # ₹9,500 (line 47)
LAND_ACRES = CAMPUS["hq_1999_acres"]                             # about five acres (line 48), bought 1993
assert LAND_ACRES == 5 and CAMPUS["land_bought"] == 1993
OFFSHORE_S = f"{OFFSHORE_SHARE_FY2004:.0%}"                      # 68% ("about two thirds", line 53; FY2004 on screen)
assert abs(OFFSHORE_SHARE_FY2004 - 2 / 3) < 0.02
NA99_S = f"{NORTH_AMERICA_SHARE['FY1999']:.0%}"                  # 82% (line 54)
assert NA99_S == "82%"
REV94_S, REV98_S, REV99_S = "$9.5M", "$68M", "$121M"             # lines 55-58 (FY1994 unaudited, restated)
assert (round(REVENUE_USD_M[1994], 1), round(REVENUE_USD_M[1998]), round(REVENUE_USD_M[1999])) == (9.5, 68, 121)
assert (EMPLOYEES["FY1994"], 2_200) == (480, 2_200)              # line 57 "about 480 to about 2,200" IT professionals
Y2K_PEAK_S, Y2K_FY00_S = f"{Y2K_SHARE['FY1998']:.1%}", f"{Y2K_SHARE['FY2000']:.1%}"   # 23.3% -> 6.3% (lines 60-61)
assert round(Y2K_SHARE["FY1998"] * 4, 1) == 0.9 and round(Y2K_SHARE["FY2000"] * 100) == 6   # "nearly a quarter", "about 6%"
ESOP_PRICE_S = inr(ESOP_1994["price_rs"])                         # ₹100, five-year vesting (line 64)
assert ESOP_1994["vesting_years"] == 5 and not ESOP_1994["founders_eligible"]
NASDAQ_PRICE_S = f"${NASDAQ['price_usd']:.0f}"                   # $34 per ADS (line 70)
NASDAQ_RAISED_S = "≈ $70 MILLION"                                # $70.38M (line 70)
assert round(NASDAQ["raised_usd"] / 1e6) == 70 and NASDAQ["mar1999_low"] > NASDAQ["price_usd"]
ATTRITION_S = f"{ATTRITION_FY2000:.1%}"                          # 9.2% (line 73)
assert ATTRITION_S == "9.2%"
OPTIONS_S = f"{grp(EMPLOYEES_OFFERED_OPTIONS_MAR2001)} OF {grp(EMPLOYEES['FY2001'])}"   # 9,767 OF 9,831 (line 74)
assert round(options_offered_share * 100) == 99                  # "ninety-nine of every hundred"
assert REVENUE_USD_M[2004] > 1_000 and years_to_billion == 23    # line 76
BONUS_S = "≈ $23 MILLION"                                        # line 77 (one-time incentive, FY2004)
assert 2026 - 2004 > 20                                          # line 78 "more than twenty years on"
MCAP21_S = "$100 BILLION"                                        # line 79 (24 Aug 2021, BT; the 4th Indian firm)
assert MCAP_100B_2021["rank_100b"] == 4
FY26_REV_LK_S = f"≈ ₹{FY26['rev_rs_crore'] / LAKH:.2f} LAKH CRORE"   # ≈ ₹1.79 LAKH CRORE ("nearly 1.8", line 80)
assert FY26_REV_LK_S == "≈ ₹1.79 LAKH CRORE" and round(FY26["rev_rs_crore"] / LAKH, 1) == 1.8
FY26_USD_S = f"${FY26['rev_usd_m'] / 1e3:.1f} BILLION"           # $20.2 BILLION
PROFIT_S = "≈ ₹29,500 CRORE"                                     # line 81 (₹29,474 crore)
assert round(FY26["profit_rs_crore"], -2) == 29_500
GUIDE_S = "1%–2%"                                                # line 82 (FY27 guidance, cc; released 23 Oct 2026)
assert Q2FY27["guidance"].startswith("1%-2%")
MCAP26_S = f"≈ ₹{MCAP_28DEC26_RS / LAKH_CRORE:.2f} LAKH CRORE"    # ≈ ₹4.43 LAKH CRORE ("about 4.4", line 83)
MCAP26_USD_S = f"≈ ${MCAP_28DEC26_USD / B:.1f} BILLION"          # ≈ $47.4 BILLION (ECB ₹93.50/$)
assert MCAP26_S == "≈ ₹4.43 LAKH CRORE" and MCAP_28DEC26_USD / MCAP_100B_2021["usd"] < 0.5   # "less than half that peak"
LOT_SHARES_S = grp(IPO_LOT_SHARES_NOW)                            # 1,02,400 (line 86)
LOT_VALUE_S = f"≈ ₹{IPO_LOT_VALUE_NOW / CRORE:.1f} CRORE"         # ≈ ₹11.2 CRORE (line 87, price only, COMPUTED)
assert LOT_SHARES_S == "1,02,400" and LOT_VALUE_S == "≈ ₹11.2 CRORE" and 2 ** 10 == IPO_LOT_SHARES_NOW // IPO_LOT_SHARES
DROP26_S = f"≈ {price_drop_2026:.0%}"                             # ≈ 35% (16 Jan -> 28 Dec 2026, line 89)
assert DROP26_S == "≈ 35%"
assert (years_to_ipo, years_to_billion) == (12, 23)              # line 92
LESSONS = ["SHARE OWNERSHIP WITH THE PEOPLE WHO BUILD THE VALUE", "PATIENCE: 12 YEARS TO THE ISSUE, 23 TO $1 BILLION",
           "OPEN BOOKS BUILD TRUST", "SELL A SKILL TO A BIGGER MARKET"]       # stage 4 re-words any that repeat 3+ spoken words
LIMITS = ["TIMING: THE 1991 REFORMS, Y2K, THE INTERNET BOOM", "SURVIVORSHIP: MOST START-UPS NEVER GET HERE",
          "NOMINAL ₹: NOT ADJUSTED FOR INFLATION", PAST_RETURNS]

# ------------------------------------------------------------------ the J boards (numeral, title, sub) and the U payoffs
CHAPTERS = {1: ("I", "THE START", "1981 · SEVEN FOUNDERS · ₹10,000"),
            2: ("II", "THE WAIT", "1981–1990 · A YEAR FOR A PHONE"),
            3: ("III", "THE ISSUE", "1991–1993 · ₹95 A SHARE"),
            4: ("IV", "THE MODEL", "WORK IN INDIA, FOR THE WORLD"),
            5: ("V", "THE SHARE", "1994–2004 · OPTIONS FOR NEARLY ALL"),
            6: ("VI", "TODAY", "WHAT YOU CAN, AND CAN'T, COPY")}
PAYOFF = {1: ("STOP I · THE START", "SEVEN FOUNDERS · ₹10,000 OF HER ₹10,250", "THEN, THE WAITING"),
          2: ("STOP II · THE WAIT", "PHONE: 1 YEAR · COMPUTER LICENCE: 2 YEARS", "OFFERED $1 MILLION, THEY STAYED"),
          3: ("STOP III · THE ISSUE", "₹95 A SHARE · IT SCRAPED THROUGH", "100 SHARES = ₹9,500"),
          4: ("STOP IV · THE MODEL", "SPLIT THE WORK · MOST OF IT IN INDIA", "FOR CLIENTS ABROAD"),
          5: ("STOP V · THE SHARE", "OPTIONS FOR 99 OF EVERY 100 · FOUNDERS OUT", "≈ 270 STAFF MILLIONAIRES"),
          6: ("STOP VI · TODAY", "SHARE IT · BE PATIENT · OPEN THE BOOKS", "THE TIMING CAN'T BE COPIED")}
LEGEND = ("THE FOLD-OUT · HOW INFOSYS WAS BUILT", UNIT_DOT + " · CORAL = THE KEY FIGURE",
          NOMINAL_ALL + " · " + NOT_ADVICE, NOT_AFFILIATED + " · NO LOGOS, PLAIN TYPE ONLY")
assert all(len(v) == 3 for v in CHAPTERS.values()) and all(len(v) == 3 for v in PAYOFF.values())
