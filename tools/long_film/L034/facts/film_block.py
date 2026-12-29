# ======================================================================== THE FILM BLOCK (stage 1, 29 Dec 2026)
# Every on-screen and spoken figure, computed from the MODEL BLOCK and asserted. Later stages add blocks BELOW this one.
# (cond = Rajdhani SemiBold, fig = Rajdhani Bold: both have ₹ ≈ · − – but NO →; paint = Yatra One; mono = JetBrains Mono)


# ---------------------------------------------------------------- 1. formatters (Indian grouping)
def inr(v, d=0):
    """rupees -> '₹1,27,562' (Indian digit grouping: lakh, crore)"""
    neg = v < 0
    s = f"{abs(v):.{d}f}"
    whole, _, frac = s.partition(".")
    if len(whole) > 3:
        head, tail = whole[:-3], whole[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:]); head = head[:-2]
        if head:
            parts.insert(0, head)
        whole = ",".join(parts + [tail])
    return ("−" if neg else "") + "₹" + whole + ("." + frac if frac else "")


def grp(v):
    """a count in Indian grouping, no symbol: 95,000 / 4,80,93,972"""
    return inr(v)[1:]


assert inr(127562) == "₹1,27,562" and inr(10_000) == "₹10,000" and inr(37.59, 2) == "₹37.59" and grp(48093972) == "4,80,93,972"

# ---------------------------------------------------------------- 2. dated source labels (short, for the screen)
SRC_ISMR = "NSE · INDIAN SECURITIES MARKET: A REVIEW · 2000"
SRC_NCL_CM = "NSE CLEARING · EQUITIES CLEARING & SETTLEMENT · 10 MAR 2026"
SRC_NSE_TS = "NSE · TRADING SYSTEM PAGE · UPDATED 28 FEB 2024"
SRC_NSE_PRE = "NSE · PRE-OPEN WEB PAGE · UPDATED 4 SEP 2026"
SRC_NSE_ABOUT = "NSE · ABOUT NSE · UPDATED 1 SEP 2026"
SRC_SEBI_T0 = "SEBI CIRCULAR · 21 MAR 2024"
SRC_MP = "NSE MARKET PULSE · DEC 2026 (NOV 2026 DATA)"
SRC_SGF = "NSE CLEARING · CORE SGF · NOV 2026"
SRC_SEC = "SEC · 21 MAY 2024"
SRC_BBG = "BLOOMBERG VIA BUSINESS STANDARD · 24 JAN 2023"
SRC_NSDL = "NSDL · OUR STORY · NSDL AT A GLANCE (30 NOV 2026)"
SRC_SEBI_FAQ = "SEBI · FAQ ON THE DEPOSITORY SYSTEM"
SRC_RTA = "SEBI · INVESTOR CHARTER (RTAs) · 26 NOV 2021"
SRC_DEMAT = "BUSINESS STANDARD · 5 SEP 2022; 7 DEC 2026"
SRC_BT = "BUSINESS TODAY · 19 DEC 2026"
SRC_RATES = "AN EXAMPLE · RATES AS OF 29 DEC 2026"
SRC_LEVIES = "NSE CIRCULARS 27 FEB & 31 MAR 2026 · NSE LEVIES PAGE"
SRC_TARIFFS = "SCENARIOS AS PUBLISHED BY LARGE BROKERS · 29 DEC 2026"
SRC_BUDGET = "UNION BUDGET · 23 JUL 2024 · UNCHANGED IN BUDGET 2026"
SRC_KARVY = "SEBI ORDER · 29 NOV 2019 (INTERIM ORDER OF 22 NOV 2019)"
SRC_PTI = "PTI · 2 DEC 2019"
SRC_BS_KARVY = "BUSINESS STANDARD · 28 APR 2023"
SRC_IPF = "NSE · 13 AUG 2024"
SRC_BSE = "BUSINESS STANDARD · 'BSE AT 150' · 2025"
RECREATION = "RECREATION · ONLY THE PUBLISHED WORDS"
EXAMPLE = "EXAMPLE"
ILLUSTRATION = "ARITHMETIC ILLUSTRATION · NOT A STRATEGY"
COMPUTED = "COMPUTED"
NOMINAL = "ALL ₹ FIGURES NOMINAL"
NOT_ADVICE = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
NOT_AFFILIATED = "NOT AFFILIATED WITH NSE, BSE, SEBI OR ANY BROKER"
DISCLAIMER = NOT_ADVICE + " · " + NOT_AFFILIATED
PAST_RETURNS = "PAST RETURNS DO NOT PREDICT FUTURE RETURNS · NOTHING HERE IS A RECOMMENDATION"
GENERIC_APP = "A GENERIC APP · NO REAL BROKER"

# ---------------------------------------------------------------- 3. the unit: ONE TIER (one steel tiffin tier, lying flat)
# Stacks of tiers compare amounts on ONE scale, side by side; the unit is said on every stack.
# Hook / III: ONE TIER = ONE DAY (the 2000 bar: 7 solid + 7 pale tiers = "about 7 to 14" CALENDAR days; T+n = business days).
# IV: ONE TIER = ONE CRORE DEMAT ACCOUNTS (4.09 vs 24.65 tiers; the last tier cut to its fraction).
UNIT_DAY = "ONE TIER = ONE DAY"
UNIT_CRORE = "ONE TIER = 1 CRORE ACCOUNTS"
THEN_LO, THEN_HI = 7, SETTLEMENT_INDIA[0][2]                            # "about 7 to 14 days" (ISMR 2000, calendar days)
NOW_DAYS = SETTLEMENT_INDIA[-1][2]                                      # T+1
assert (THEN_LO, THEN_HI, NOW_DAYS) == (7, 14, 1) and "7 to 14" in SETTLEMENT_INDIA[0][1]
TIERS_DEMAT = (DEMAT_ACCOUNTS_M["Mar 2020"] * M / CRORE, CRORE_ACCOUNTS)  # 4.09 / 24.65 tiers
assert round(TIERS_DEMAT[0], 2) == 4.09 and round(TIERS_DEMAT[1], 2) == 24.65

# ---------------------------------------------------------------- 4. chapter I (the hook and the tap): every on-screen string
THEN_S = "ABOUT 7–14 DAYS"                                              # line 1
THEN_SUB = "2000 · CALENDAR DAYS · ACCOUNT-PERIOD SETTLEMENT"
NOW_S = "T+1"                                                           # line 2
NOW_SUB = "TODAY · ONE BUSINESS DAY"
PAYOUT_S = "IN YOUR DEMAT ACCOUNT BY 3:30 PM"
PAYOUT_SRC = "NSE CLEARING · PAYOUT DIRECT TO CLIENTS SINCE 11 NOV 2024"
assert T1_TIMELINE[-1][0] == "T+1, by 3:30 pm" and DIRECT_PAYOUT["nse_go_live"] == "11 Nov 2024"
INSTITUTIONS = ("BROKER", "EXCHANGE", "CLEARING CORPORATION", "DEPOSITORY")      # lines 4-5 ("at least four")
INST_SUB = ("YOUR APP", "NSE", "NSE CLEARING", "NSDL / CDSL")
assert len(TRUE_SCALE["The order's path (one map, times)"]["steps"]) == 5        # 4 institutions + your account
ORDER_S = inr(TRADE_VALUE)                                              # ₹10,000 (line 6, 14)
ORDER_TAG = "ONE ORDER · " + ORDER_S
LOOP_A = ("A", "THE APP SHOWS IT.", "DOES THE APP HOLD IT?", "ANSWERED AT STOP IV")
BILL_S = "≈ " + inr(round(a_rt))                                        # ≈ ₹38 (round trip, scenario A)
assert round(a_rt) == 38 and stt_share_a > 0.5
LOOP_B = ("B", "ZERO BROKERAGE, YET " + BILL_S, "MORE THAN HALF: ONE TAX", "ANSWERED AT STOP V")
LOOP_C = ("C", "2019 · A SEBI ORDER: CLIENTS'", "SHARES MOVED. WHAT STOPS IT NOW?", "ANSWERED AT STOP VI")
assert KARVY["interim_order"].year == 2019
LOOP_B_NOTE = "BUY ₹10,000, SELL LATER AT ₹10,000 · SCENARIO A · " + SRC_RATES
MONDAY_S = "MONDAY · BEFORE 9:00 AM"                                    # line 13 (LEFT_OUT: Monday -> Tuesday, no holiday)
BROKER_S = "YOUR STOCKBROKER"                                           # line 15
BROKER_SUB = "REGISTERED WITH SEBI"
LOT_S = "1 SHARE"                                                       # line 16
LOT_SUB = "MARKET LOT IN DEMAT · " + SRC_NSE_TS
assert MARKET_LOT_DEMAT == 1
LIMIT_S, LIMIT_SUB = "LIMIT", "YOU NAME THE PRICE"                      # line 17 (NSE: "allows the price to be specified")
MARKET_S, MARKET_SUB = "MARKET", "BEST PRICE ON OFFER, NOW"            # line 18 (NSE: "best price obtainable at the time")
assert ORDER_TYPES["limit"] == "you set the price"
PRE_OPEN_S = "PRE-OPEN 9:00–9:15"
PRE_OPEN_PARTS = ("ORDERS IN 9:00–9:10", "MATCH 9:10–9:12", "BUFFER 9:12–9:15")
assert SESSION["pre_open_entry"] == ("9:00", "9:10") and SESSION["pre_open_match"] == ("9:10", "9:12")
NORMAL_S = "NORMAL MARKET 9:15–3:30"
assert SESSION["normal"] == ("9:15", "15:30")
TO_EXCHANGE_S = "TO THE EXCHANGE: NSE"
SCREEN_1994_S = "1994"                                                  # line 23
SCREEN_1994_SUB = "NSE BEGINS SCREEN TRADING"
assert NSE_SCREEN_TRADING_FROM == 1994
OUTCRY_HEAD = "BEFORE SCREENS: OPEN OUTCRY"
OUTCRY_QUOTE = OPEN_OUTCRY_QUOTE                                        # shown on a RECREATION page (ISMR 2000)

# ---------------------------------------------------------------- 5. the voice's figures for chapters II-VI (asserted now)
# II THE BOOK
TRADES_DAY_S = "≈ 4 CRORE"                                              # line 32 "about four crore trades a day"
assert 4.0e7 < trades_per_day < 4.1e7
ADT_S = "≈ ₹1.28 LAKH CRORE"                                            # line 33
assert round(NSE_NOV26["adt_crore"] / 1e5, 2) == 1.28
PER_SEC_S = "≈ 1,800"                                                   # line 34 (9:15-3:30 average)
assert 1_790 < trades_per_second < 1_820
AVG_TRADE_S = inr(NSE_NOV26["avg_trade_rs"])                            # ₹31,330
THIRD_S = "≈ 1/3"                                                       # line 35
assert 0.31 < order_vs_avg_trade < 0.33
BSE_1875_S, BSE_1875_SUB = "1875", "9 JUL 1875 · BROKERS' ASSOCIATION"  # line 37
BOLT_S = "14 MAR 1995 · BSE ON-LINE TRADING (BOLT)"                     # line 38
assert BSE["founded"].year == 1875 and BSE["bolt"].year == 1995
# III THE MIDDLE
SGF_S = "OVER ₹13,700 CRORE"                                            # line 43 (Core SGF, Nov 2026)
assert 13_700 < CORE_SGF_NOV26_CRORE < 13_800
CLOCK = [("MON 9:00 PM", "PROVISIONAL OBLIGATIONS"), ("TUE 9:00 AM", "FINAL OBLIGATIONS"),
         ("TUE 10:30 AM", "SELLER'S SHARES IN"), ("TUE 3:30 PM", "PAID OUT TO YOUR DEMAT")]   # lines 47-50
assert [x[0] for x in T1_TIMELINE[1:]] == ["T, by 9:00 pm", "T+1, by 9:00 am", "T+1, by 10:30 am", "T+1, by 3:30 pm"]
CYCLES = [("ABOUT 7–14 DAYS", "2000", 14), ("T+5", "2001", 5), ("T+3", "2002", 3), ("T+2", "2003", 2), ("T+1", "27 JAN 2023", 1)]
assert [c[2] for c in CYCLES] == [s[2] for s in SETTLEMENT_INDIA]
T2_YEARS_S = "20 YEARS ON T+2"                                          # line 53
assert t1_years_since_t2 == 20
US_T1_S = "US: T+1 ON 28 MAY 2024"                                      # line 55
US_LAG_S = "≈ 16 MONTHS LATER"
assert t1_ahead_of_us_days == 487 and 15.5 < t1_ahead_of_us_days / 30.44 < 16.1
BBG_S = "'THE SECOND MARKET AFTER CHINA' · " + SRC_BBG                  # screen only (never "first")
T0_S = "OPTIONAL T+0 SINCE 28 MAR 2024"                                 # screen only, optional
# IV THE VAULT
NSDL_S, CDSL_S = "NSDL · NOV 1996", "CDSL · 1999"                       # line 57 (CDSL: "1999" only)
assert NSDL["operations_from"] == "Nov 1996" and CDSL_FOUNDED == 1999
DEMAT_ONLY_S = "TRANSFERS ONLY IN DEMAT · SINCE 1 APR 2019"            # line 62
DEMAT_2020_S, DEMAT_2026_S = "4.09 CRORE", "24.65 CRORE"                # lines 69-70
DEMAT_2020_SUB, DEMAT_2026_SUB = "MAR 2020", "30 NOV 2026"
MULT_S = "≈ 6×"
assert round(demat_mult_2020_2026) == 6
INVESTORS_S, INVESTORS_SUB = "14 CRORE", "UNIQUE NSE INVESTORS · 17 DEC 2026"   # line 71
assert NSE_UNIQUE_INVESTORS_CRORE["17 Dec 2026"] == 14
OWNER_S = "BENEFICIAL OWNER: YOU"                                       # line 65
# V THE BILL (scenario A unless marked)
NOTE_ROWS = [("STT · BUY", NOTE_A["buy"]["stt"]), ("STT · SELL", NOTE_A["sell"]["stt"]),
             ("STAMP DUTY · BUY ONLY", NOTE_A["buy"]["stamp"]),
             ("EXCHANGE + SEBI", exchange_plus_sebi_rt), ("GST", NOTE_A["buy"]["gst"] + NOTE_A["sell"]["gst"]),
             ("DP CHARGE · SELL", NOTE_A["sell"]["dp"])]
assert abs(sum(v for _, v in NOTE_ROWS) - a_rt) < 1e-9
NOTE_ROWS_S = [(k, inr(v, 2)) for k, v in NOTE_ROWS]
assert [v for _, v in NOTE_ROWS_S] == ["₹10.00", "₹10.00", "₹1.50", "₹0.63", "₹0.11", "₹15.34"]
BILL_A_S, BILL_A_PCT = inr(a_rt, 2), "UNDER 0.4%"                       # ₹37.59 (line 78 "about ₹38")
BILL_B_S, BILL_B_PCT = inr(b_rt, 2), "≈ 0.7%"                           # ₹69.45 (line 80 "about ₹69")
assert BILL_A_S == "₹37.59" and BILL_B_S == "₹69.45" and round(b_rt) == 69
STT_S = "₹20 = STT"                                                     # line 79
DP_FLAT_S = "1.5% OF A ₹1,000 SALE"                                     # line 82
FREQ_S = "≈ " + inr(1800) + " A YEAR"                                   # line 83 (48 round trips: ₹1,804)
assert round(freq_cost_a, -2) == 1800
CGT_S = ("20% WITHIN A YEAR", "12.5% AFTER, ON GAINS ABOVE ₹1.25 LAKH A YEAR")    # line 84
# VI THE GUARD RAILS
KARVY_S = ("≈ ₹2,300 CRORE", "95,000+ CLIENTS", "NEARLY 83,000 GOT THEIRS BACK BY 2 DEC 2019")   # lines 87-90
FINAL_S = ("28 APR 2023", "7-YEAR BAN", "₹21 CRORE PENALTY")            # line 91 (in April 2023)
REFORMS_S = [("1 AUG 2020", "MARGIN = A PLEDGE IN YOUR OWN DEMAT"), ("1 JUL 2023", "NO CLIENT MONEY WITH BROKERS OVERNIGHT"),
             ("1 JAN 2024", "UPI BLOCK: MONEY STAYS IN YOUR BANK"), ("11 NOV 2024", "SHARES PAID OUT TO YOUR DEMAT")]
assert [r[0] for r in REFORMS][1:5] == ["1 Aug 2020 (title transfer ended 31 Aug 2020)", "1 Jul 2023", "1 Jan 2024", "11 Nov 2024"]
IPF_S = "UP TO ₹35 LAKH PER CLAIM"                                      # line 97
assert NSE_IPF["limit_per_claim"] == 35 * LAKH
LESSONS = ("READ YOUR CONTRACT NOTE", "COSTS ADD UP WHEN YOU TRADE OFTEN", "CHECK YOUR CAS, NOT ONLY THE APP",
           "LIMIT OR MARKET: KNOW WHICH", "SETTLEMENT SAFETY ≠ INVESTMENT SAFETY")

# ---------------------------------------------------------------- 6. the J boards (numeral, title, sub) and the U boards (payoff)
CHAPTERS = {1: ("I", "THE TAP", "YOUR APP · YOUR BROKER"), 2: ("II", "THE BOOK", "THE EXCHANGE MATCHES"),
            3: ("III", "THE MIDDLE", "CLEARING · OVERNIGHT"), 4: ("IV", "THE VAULT", "THE DEPOSITORY"),
            5: ("V", "THE BILL", "THE CONTRACT NOTE"), 6: ("VI", "THE GUARD RAILS", "AND THEIR LIMITS")}
PAYOFF = {1: ("I · THE TAP", "YOUR APP = A SEBI-REGISTERED BROKER", "ORDER SENT TO THE EXCHANGE"),
          2: ("II · THE BOOK", "BEST PRICE FIRST, THEN THE EARLIEST", "MATCHED · ANONYMOUS"),
          3: ("III · THE MIDDLE", "SETTLEMENT GUARANTEED, BY T+1", "NOT THE PRICE"),
          4: ("IV · THE VAULT", "THE DEPOSITORY HOLDS IT, IN YOUR NAME", "YOU: THE BENEFICIAL OWNER"),
          5: ("V · THE BILL", BILL_S + " ON " + ORDER_S + " · ZERO BROKERAGE", "₹20 OF IT IS STT"),
          6: ("VI · THE GUARD RAILS", "SAFER PLUMBING, STEP BY STEP", "NO GUARD RAIL FOR THE PRICE")}
LEGEND = ("ONE ORDER · ₹10,000 · FROM TAP TO DEMAT", NOT_ADVICE, NOT_AFFILIATED)
