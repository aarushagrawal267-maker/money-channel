# ======================================================================== THE STAGE-2 BLOCK (chapters II-III, 29 Dec 2026)
# Every on-screen string of chapters 2-3 that stage 1's FILM BLOCK does not already hold, each computed from the MODEL
# BLOCK (or stage 1's block) and asserted. Rule 5 (show a phrase one way) shaped several strings: see the comments.
from datetime import timedelta as _td


def _norm(s):
    return " ".join(s.split())


# ---------------------------------------------------------------- II · 2A / 2B the order book (GENERIC EXAMPLE slips)
NEAT_S = "NSE · NEAT+"                                                   # [NSE-TS]
assert "NEAT+" in NSE_TRADING_SYSTEM
STAMP_RULE_S = "EVERY ORDER TIME-STAMPED ON RECEIPT"                     # NSE: "first numbered and time-stamped on receipt"
EXAMPLE_ORDERS_S = "EXAMPLE ORDERS · NO REAL COMPANY"
BOOK_HEAD_S = "THE ORDER BOOK"
# The example: our ₹10,000 limit buy = 100 shares at a limit of ₹100.00 (arithmetic only; generic prices, no company).
EX_QTY, EX_LIMIT = 100, 100.0
assert EX_QTY * EX_LIMIT == TRADE_VALUE
# slips in ARRIVAL order: (side, price, number, time stamp, yours?)
SLIPS = [("SELL", 100.20, "#0411", "09:15", False), ("BUY", 99.80, "#0412", "09:15", False),
         ("BUY", 100.00, "#0417", "09:16", True), ("SELL", 100.00, "#0419", "09:16", False),
         ("BUY", 99.90, "#0420", "09:16", False), ("SELL", 100.10, "#0421", "09:17", False),
         ("BUY", 100.00, "#0423", "09:17", False), ("SELL", 100.30, "#0426", "09:17", False)]
SLIP_PRICE_S = {p: inr(p, 2) for (_, p, _, _, _) in SLIPS}
assert [s[2] for s in SLIPS] == sorted(s[2] for s in SLIPS)               # numbered in order of receipt
assert [s[3] for s in SLIPS] == sorted(s[3] for s in SLIPS)               # time-stamped in order of receipt
BUYS = [s for s in SLIPS if s[0] == "BUY"]
SELLS = [s for s in SLIPS if s[0] == "SELL"]
BUYS_SORTED = sorted(BUYS, key=lambda s: (-s[1], s[2]))                  # price-time priority [NSE-TS]: best (highest) first
SELLS_SORTED = sorted(SELLS, key=lambda s: (s[1], s[2]))                 # best (lowest) first, then the earlier
assert BUYS_SORTED[0][4] and BUYS_SORTED[0][1] == EX_LIMIT                # the best buy is ours (the earlier ₹100.00)
assert BUYS_SORTED[0][1] == BUYS_SORTED[1][1] and BUYS_SORTED[0][2] < BUYS_SORTED[1][2]   # same price: the earlier first
assert SELLS_SORTED[0][1] <= BUYS_SORTED[0][1]                            # the best buy meets the best sell: matched
MATCH_PRICE_S = inr(SELLS_SORTED[0][1], 2)                                # ₹100.00
assert MATCH_PRICE_S == "₹100.00"
RULE1_S, RULE2_S = "BEST PRICE FIRST", "SAME PRICE? EARLIEST STAMP FIRST"   # rule 5: the voice says "the best price goes",
RULE1_SUB = "BUY: HIGHEST · SELL: LOWEST"                                     # "at the same price, the earlier order"
RULE2_SUB = "'THE ORDER THAT IS ENTERED FIRST' · NSE"
assert "the order that is entered first gets the higher priority" in _norm(__doc__)      # [NSE-TS]
PRIORITY_S = "NSE · PRICE-TIME PRIORITY"
BEST_BUY_S, BEST_SELL_S = "BEST BUY", "BEST SELL"
MATCHED_S = "MATCHED"
YOURS_S = "YOURS"
assert "price-time priority" in MATCHING_RULE
# ---------------------------------------------------------------- II · 2C a low limit waits; anonymous
LOW_LIMIT = 98.50                                                         # example: a limit below every resting sell
NEXT_SELL = SELLS_SORTED[1][1]                                            # the best sell left after the match (₹100.10)
assert LOW_LIMIT < NEXT_SELL and NEXT_SELL == 100.10
LOW_LIMIT_S, NEXT_SELL_S = inr(LOW_LIMIT, 2), inr(NEXT_SELL, 2)
LIMIT_TAG_S = "LIMIT"                                                     # 1E's LIMIT, again
WAIT_HEAD_S = "BELOW THE LOWEST SELL"
WAITS_S = "IT WAITS"
LOWEST_SELL_S = "LOWEST SELL NOW"
ANON_S = "ANONYMOUS"
ANON_SUB_S = "NEITHER SIDE SEES THE OTHER'S NAME"                         # rule 5: not "each other's names"
ANON_SRC_S = "'AN ANONYMOUS ORDER DRIVEN SYSTEM' · NSE, 2000"
assert "an anonymous order driven system" in _norm(__doc__).lower()                  # [ISMR-2000], in this file's docstring
assert "numbered and time-stamped on receipt" in _norm(__doc__)                         # [NSE-TS]
# ---------------------------------------------------------------- II · 2D one day at NSE (Nov 2026 averages)
DAY_HEAD_S = "ONE DAY AT NSE · NOV 2026"
DAY_SUB_S = "CASH MARKET · DAILY AVERAGES"
TRADES_LBL_S, ADT_LBL_S = "TRADES", "TURNOVER"                            # rule 5: never "trades a day" (spoken)
GRID_N = int(round(trades_per_second, -2))                                # 1,800 dots = one second at the average pace
GRID_COLS, GRID_ROWS = 60, 30
assert GRID_N == 1800 == GRID_COLS * GRID_ROWS and PER_SEC_S == "≈ " + grp(GRID_N)
PER_SEC_LBL_S = "≈ 1,800 A SECOND"
assert PER_SEC_LBL_S.startswith(PER_SEC_S)
PER_SEC_NOTE_S = "AVERAGE, 9:15–3:30 · COMPUTED · 1 DOT = 1 TRADE"
assert CONTINUOUS_SECONDS == (15 * 60 + 30 - (9 * 60 + 15)) * 60
GRID_HEAD_S = "ONE SECOND"
AVG_LBL_S, OURS_LBL_S = "AVERAGE TRADE", "OUR ORDER"
THIRD_FRAC = order_vs_avg_trade                                           # 0.319: the bar lengths
THIRD_NOTE_S = "COMPUTED · " + ORDER_S + " ÷ " + AVG_TRADE_S
assert THIRD_NOTE_S == "COMPUTED · ₹10,000 ÷ ₹31,330" and abs(THIRD_FRAC - 1 / 3) < 0.02
# ---------------------------------------------------------------- II · 2E BSE, as BSE tells it
BSE_HEAD_S = "AS TOLD BY BSE"                                         # make_beats: not "As BSE tells its" (the caption)
BSE_MID_S = "MID-1800s"                                                   # BS: 1850s (2025) / 1840s (2015): "mid-1800s" only
BSE_TREE_S, BSE_TREE_SUB = "BANYAN TREE", "WHERE BROKERS MET"             # rule 5: not "under a banyan"
BSE_1875_DAY, BSE_1875_ASSOC = BSE_1875_SUB.split(" · ")                  # "9 JUL 1875", "BROKERS' ASSOCIATION"
assert BSE_1875_DAY == "9 JUL 1875" and BSE["founded"] == date(1875, 7, 9)
BSE_1995_S = "1995"
BOLT_DAY_S = "14 MAR 1995"
BOLT_SUB_S = "BOLT · BSE'S ON-LINE SYSTEM"                               # rule 5: not "on-line trading" (spoken)
assert BSE["bolt"] == date(1995, 3, 14) and BOLT_S.startswith(BOLT_DAY_S)
BSE_SRC_S = "BUSINESS STANDARD · 9 JUL 2015 & 18 JUL 2025"
P01_LBL_S = "BSE TOWER, DALAL STREET, MUMBAI"
P01_CREDIT_S = "PHOTO: NIYANTHA · CC BY 2.0"
# ---------------------------------------------------------------- II · 2F matched, not settled
ORDER_HEAD_S = "YOUR ORDER · " + ORDER_S
PAID_S, DELIVERED_S = "PAID?", "DELIVERED?"
# ---------------------------------------------------------------- III · 3A novation
BUYER_S, SELLER_S = "BUYER", "SELLER"
NCL_S = "NSE CLEARING"
NCL_SUB_S = "THE CLEARING CORPORATION"
NOV_LEFT_S, NOV_RIGHT_S = "SELLS TO ALL BUYERS", "BUYS FROM ALL SELLERS"  # rule 5: not "to every buyer"
FAIL_S = "IF A SIDE FAILS: THE TRADE STILL SETTLES"                       # rule 5: not "completes the settlement"
NOV_QUOTE_S = "'STANDS AS COUNTER PARTY FOR ALL TRADES'"
assert NOV_QUOTE_S.strip("'").lower() in NOVATION.lower()
NOV_SRC_S = "NSE REVIEW 2000 · ON NSCCL, NOW NSE CLEARING"
assert "formerly NSCCL" in CLEARING_CORPS["NSE"]
# ---------------------------------------------------------------- III · 3B the guarantee fund; not the price
SGF_NAME_S = "CORE SETTLEMENT GUARANTEE FUND"
SGF_OVER_S, SGF_FIG_S = SGF_S.split(" ", 1)                               # "OVER", "₹13,700 CRORE"
assert SGF_OVER_S == "OVER" and SGF_FIG_S == "₹13,700 CRORE" and CORE_SGF_NOV26_CRORE > 13_700
SGF_NOTE_S = "NSE CLEARING · ALL SEGMENTS · NOV 2026"
SAFETY_S = LESSONS[4]                                                     # "SETTLEMENT SAFETY ≠ INVESTMENT SAFETY"
assert SAFETY_S == "SETTLEMENT SAFETY ≠ INVESTMENT SAFETY"
NOT_COVERED_S = "NOT COVERED"
PRICE_NOTE_S = "ILLUSTRATION · NO REAL COMPANY"                         # the falling line is a shape, not data
PRICE_PTS = [(0.00, 0.30), (0.12, 0.26), (0.24, 0.32), (0.36, 0.22), (0.48, 0.28), (0.58, 0.24),
             (0.68, 0.46), (0.78, 0.58), (0.88, 0.72), (1.00, 0.80)]     # a shape only: no axis values, no data
PRICE_FALL_FROM = 5
# ---------------------------------------------------------------- III · 3C the overnight clock (T -> T+1) [NCL-CM]
CLOCK_START_MIN = 15 * 60 + 30                                            # MON 3:30 PM: the normal market closes
assert SESSION["normal"][1] == "15:30"
CLOCK_MIN = [21 * 60, 24 * 60 + 9 * 60, 24 * 60 + 10 * 60 + 30, 24 * 60 + 15 * 60 + 30]   # minutes from MON 0:00
assert [x[0] for x in CLOCK] == ["MON 9:00 PM", "TUE 9:00 AM", "TUE 10:30 AM", "TUE 3:30 PM"]
assert CLOCK_MIN == [21 * 60, 33 * 60, 34 * 60 + 30, 39 * 60 + 30]
CLOCK_ROWS = [(CLOCK[0][0], CLOCK[0][1], ""), (CLOCK[1][0], CLOCK[1][1], ""), (CLOCK[2][0], CLOCK[2][1], ""),
              (CLOCK[3][0], "PAID INTO YOUR DEMAT", "DIRECT FROM NSE CLEARING · SINCE 11 NOV 2024")]   # rule 5: not "to your demat"
assert DIRECT_PAYOUT["nse_go_live"] == "11 Nov 2024" and "directly" in T1_TIMELINE[-1][1]
DAY_MON_S, DAY_TUE_S = "MONDAY", "TUESDAY"
NCL_SRC_S = "NSE CLEARING · SETTLEMENT PAGE · " + SRC_NCL_CM.rsplit(" · ", 1)[1]    # "... · 10 MAR 2026"
assert NCL_SRC_S == "NSE CLEARING · SETTLEMENT PAGE · 10 MAR 2026"
# ---------------------------------------------------------------- III · 3D T+1 as a picture
T1_DAY1_S, T1_DAY1_SUB = "MON", "TRADE DAY"
T1_DAY2_S, T1_DAY2_SUB = "TUE", "+1 BUSINESS DAY"                         # rule 5: not "the trade day" (spoken)
T1_PAY_S, T1_PAY_SUB = "TUE 3:30 PM", "SHARES IN YOUR DEMAT"
assert T1_PAY_S == CLOCK[3][0]
HOLIDAY_S = "IF NEITHER IS A HOLIDAY"
# ---------------------------------------------------------------- III · 3E the shrinking cycle on 1A's scale (ONE TIER = ONE DAY)
CYCLE_HEAD_S = "INDIA'S SETTLEMENT CYCLE"
CYCLE_2000_S, CYCLE_2000_SUB = CYCLES[0][1], "CALENDAR DAYS"            # as 1A: account-period settlement, ISMR 2000
CYCLE_STEPS = CYCLES[1:]                                                  # T+5 2001, T+3 2002, T+2 2003, T+1 27 JAN 2023
CYCLE_UNIT_SUB = "BUSINESS DAYS AFTER THE TRADE"
assert [c[2] for c in CYCLE_STEPS] == [5, 3, 2, 1] and CYCLES[0][0] == THEN_S
T2_YEARS_NOTE = "COMPUTED · 2003–2023"
T2_SPAN = (2003, T1_COMPLETE.year)
assert T2_SPAN[1] - T2_SPAN[0] == t1_years_since_t2 == 20
PHASED_S = "PHASED IN FROM " + T1_FIRST_PHASE.upper()                     # "PHASED IN FROM 25 FEB 2022" [BS-T1-EXPL]
assert PHASED_S == "PHASED IN FROM 25 FEB 2022"
AXIS_YEARS = (2000, 2001, 2002, 2003, 2023)                               # the year axis (true scale in years)
assert set(AXIS_YEARS) >= set(SETTLEMENT_DAYS_BY_YEAR)
CYCLE_SRC_S = "NSE REVIEW 2000 · SEBI · BUSINESS STANDARD"               # [ISMR-2000] [SEBI-RS-2001] [SEBI-T3-2002] [BS-T1-EXPL] [SEBI-T0-2024]
# ---------------------------------------------------------------- III · 3F the US, about 16 months later
IN_T1_S, IN_T1_DATE = "INDIA · T+1", "27 JAN 2023"
US_T1_LBL, US_T1_DATE = "US · T+1", "28 MAY 2024"
assert US_T1_S == "US: T+1 ON " + US_T1_DATE and CYCLES[-1][1] == IN_T1_DATE
TAPE_DAYS = t1_ahead_of_us_days                                           # 487
US_LAG_NOTE = "COMPUTED · " + str(TAPE_DAYS) + " DAYS · " + SRC_SEC
assert US_LAG_NOTE == "COMPUTED · 487 DAYS · SEC · 21 MAY 2024"
TAPE_TICKS = []                                                           # day offsets of each month's 1st after 27 Jan 2023
_d = date(2023, 2, 1)
while _d <= US_T1:
    TAPE_TICKS.append((_d - T1_COMPLETE).days)
    _d = date(_d.year + (_d.month // 12), _d.month % 12 + 1, 1)
assert len(TAPE_TICKS) == 16 and TAPE_TICKS[-1] == (date(2024, 5, 1) - T1_COMPLETE).days
TAPE_MARKS = [((date(2024, 1, 1) - T1_COMPLETE).days, "1 JAN 2024")]
BBG_Q_S, BBG_SRC_S = BBG_S.split(" · ", 1)                                # the quote; "BLOOMBERG VIA BUSINESS STANDARD · 24 JAN 2023"
assert BBG_Q_S == "'THE SECOND MARKET AFTER CHINA'" and BBG_SRC_S == SRC_BBG
WHERE_S = "WHERE DOES IT GO AT 3:30?"
US_HEAD_S = "T+1 · INDIA, THEN THE US"                                     # rule 5: not "does your share go"


