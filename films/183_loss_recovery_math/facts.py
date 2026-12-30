"""183_loss_recovery_math: every figure the film may say or show (NEW topic, verified 30 Dec 2026).

THE STORY: Lose 50% and $100 becomes $50; getting back to $100 means doubling what is left: +100%. The S&P 500 closed
at a record 1,565.15 on 9 Oct 2007 and at its crisis low, 676.53, on 9 Mar 2009: down 56.8% ("about 57%"). From
676.53, getting back to 1,565.15 took +131.35% ("131%"). The index closed above its old record only on 28 Mar 2013
(1,569.19), five and a half years after the old high. Small losses need small gains (-10% needs +11.1%, -20% needs
+25%), big ones need far bigger gains (-50% needs +100%). Lesson: the big loss is the one to avoid: spread your money
(SEC: diversification may limit losses), never invest borrowed money (SEC: margin can lose more than you put in) or
cash you will need soon (SEC: stocks are inappropriate for a short-term goal). Not a stock tip.
All index figures are S&P 500 PRICE-index closes (no dividends), as the leads and the news reports use them.

SOURCES (opened and read 30 Dec 2026; text copies in scratch 183/src/)
  1. S&P Dow Jones Indices, S&P 500 daily closes (^GSPC, exchange "SNP"), as served by Yahoo Finance's chart service
     (query1.finance.yahoo.com/v8/finance/chart/%5EGSPC, daily, 17 Sep 2007 - 12 Apr 2013, read 30 Dec 2026):
     9 Oct 2007 close 1565.15 (the highest close before 2008); 9 Mar 2009 close 676.53 (the lowest close of the
     series); 28 Mar 2013 close 1569.19, the first close above 1565.15 after 9 Oct 2007. Month-end closes below come
     from the same series. S&P DJI's own site (spglobal.com/spdji) answers 403 to this machine, so the index owner's
     closes are read through this redistribution and cross-checked against sources 2-4.
     Page for people: https://finance.yahoo.com/quote/%5EGSPC/history/
  2. NPR, Eyder Peralta, "1,569: S&P 500 Closes At All-Time High, Rising Above Oct. 2007 Mark", 28 Mar 2013:
     https://www.npr.org/sections/thetwo-way/2013/03/28/175610809/1-569-s-p-closes-at-all-time-high-rising-above-oct-2007-mark
     (npr.org answers 403/503 here; read in NPR's syndicated copy on KUNC, same headline and byline:
     https://www.kunc.org/npr-news/2013-03-28/1-569-s-p-500-closes-at-all-time-high-rising-above-oct-2007-mark)
     "closing at 1,569, an all-time high that erased the record set on Oct. 9, 2007."
  3. NBC News / Reuters, Ryan Vlastelica, "Pullback possible after stocks reach milestone", 31 Mar 2013:
     https://www.nbcnews.com/business/business-news/pullback-possible-after-stocks-reach-milestone-flna1C9133634
     "lifting the S&P to its record close of 1,569.19 on Thursday" (Thursday = 28 Mar 2013); "pushed the S&P above
     the previous record set on October 9, 2007."
  4. Stacker (Matthew Adams for Plus500), "Every major stock market correction since 1950 and how long recovery took",
     11 Aug 2026 (the lead called it undated; the page shows Aug 11, 2026):
     https://stacker.com/stories/business-economy/every-major-stock-market-correction-1950-and-how-long-recovery-took
     2007-09: from the 9 Oct 2007 peak to the 9 Mar 2009 trough the S&P 500 fell 56.8% "over 517 calendar days";
     it regained its previous closing high in March 2013. (No index values on the page: those come from 1.)
  5. U.S. SEC, Office of Investor Education and Advocacy, "Beginners' Guide to Asset Allocation, Diversification, and
     Rebalancing", 27 Aug 2009: https://www.sec.gov/investor/pubs/assetallocation.htm (PDF on investor.gov:
     https://www.investor.gov/sites/investorgov/files/2019-02/Beginners-Guide-to-Asset-Allocation.pdf)
     "The practice of spreading money among different investments to reduce risk is known as diversification. By
     picking the right group of investments, you may be able to limit your losses"; "if you include too much risk in
     your portfolio, the money for your goal may not be there when you need it. A portfolio heavily weighted in stock
     or stock mutual funds, for instance, would be inappropriate for a short-term goal".
  6. Investor.gov (SEC), "Investor Resilience - World Investor Week 2022: Investor Bulletin", 3 Oct 2022:
     https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/investor-resilience-world-investor-week-2022-investor-bulletin
     "Using margin (borrowed money from your investment firm) to buy stocks or other securities can be very risky.
     ... you can lose more money than you have invested."; "Diversification is a strategy where you spread your money
     among different investments to reduce your overall investment risk."

  Leads checked:
   - "S&P 500 closed at a record 1,569 on 28 March 2013, above its 9 Oct 2007 record (1,565)" (NPR, 2013-03-28):
     CONFIRMED (2): 1,569; exact closes 1,569.19 and 1,565.15 from (1) and (3).
   - "S&P 500 fell 56.8% from 9 Oct 2007 to 9 March 2009 (closing low 676.53)" (Stacker): CONFIRMED: 56.8% and the
     dates on Stacker (4) (dated 11 Aug 2026, not undated); 676.53 is not on Stacker's page, it is the 9 Mar 2009
     close in (1); (1565.15 - 676.53) / 1565.15 = 56.78% (asserted).
   - "1,565.15 / 676.53 = 2.31, i.e. +131% needed" (own calculation): CONFIRMED, 2.3135 -> +131.35% (asserted).
   - The brief asks to confirm the closes with S&P Dow Jones Indices: spglobal.com refuses this machine (HTTP 403 on
     every page and PDF tried); the closes are S&P DJI's index values as redistributed by (1) and agree with (2), (3).
"""
import datetime as _dt

# ------------------------------------------------------------------ sources
SPX_NAME = "S&P Dow Jones Indices: S&P 500 daily closes (via Yahoo Finance, ^GSPC history)"
SPX_URL = "https://finance.yahoo.com/quote/%5EGSPC/history/"
SPX_PUB = "closes of Oct 9, 2007, Mar 9, 2009 and Mar 28, 2013; read Dec 30, 2026"
NPR_NAME = "NPR (Eyder Peralta): '1,569: S&P 500 Closes At All-Time High, Rising Above Oct. 2007 Mark'"
NPR_URL = ("https://www.npr.org/sections/thetwo-way/2013/03/28/175610809/"
           "1-569-s-p-closes-at-all-time-high-rising-above-oct-2007-mark")
NPR_PUB = "Mar 28, 2013"
NBC_NAME = "NBC News / Reuters (Ryan Vlastelica): 'Pullback possible after stocks reach milestone'"
NBC_URL = "https://www.nbcnews.com/business/business-news/pullback-possible-after-stocks-reach-milestone-flna1C9133634"
NBC_PUB = "Mar 31, 2013"
STK_NAME = "Stacker (Matthew Adams for Plus500): 'Every major stock market correction since 1950 and how long recovery took'"
STK_URL = "https://stacker.com/stories/business-economy/every-major-stock-market-correction-1950-and-how-long-recovery-took"
STK_PUB = "Aug 11, 2026"
SEC_NAME = "U.S. SEC: 'Beginners' Guide to Asset Allocation, Diversification, and Rebalancing'"
SEC_URL = "https://www.sec.gov/investor/pubs/assetallocation.htm"
SEC_PUB = "Aug 27, 2009"
INV_NAME = "Investor.gov (SEC): 'Investor Resilience - World Investor Week 2022: Investor Bulletin'"
INV_URL = ("https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/"
           "investor-bulletins/investor-resilience-world-investor-week-2022-investor-bulletin")
INV_PUB = "Oct 3, 2022"

# ------------------------------------------------------------------ figures (S&P 500 price index, daily closes)
PEAK = 1565.15                     # 9 Oct 2007 close, record (1); "the record set on Oct. 9, 2007" (2), (3)
PEAK_DATE = _dt.date(2007, 10, 9)
LOW = 676.53                       # 9 Mar 2009 close, the crisis closing low (1); trough date (4)
LOW_DATE = _dt.date(2009, 3, 9)
REC = 1569.19                      # 28 Mar 2013 close, the first close above PEAK (1); "1,569.19" (3); "1,569" (2)
REC_DATE = _dt.date(2013, 3, 28)
FALL_PCT_STACKER = 56.8            # (4)
FALL_DAYS_STACKER = 517            # (4) "over 517 calendar days"

# month-end closes, Oct 2007 - Mar 2013 (1): the route of holds on the wall (x = time, height = level)
MONTHLY = [
    ("2007-10-31", 1549.38), ("2007-11-30", 1481.14), ("2007-12-31", 1468.36), ("2008-01-31", 1378.55),
    ("2008-02-29", 1330.63), ("2008-03-31", 1322.7), ("2008-04-30", 1385.59), ("2008-05-30", 1400.38),
    ("2008-06-30", 1280.0), ("2008-07-31", 1267.38), ("2008-08-29", 1282.83), ("2008-09-30", 1166.36),
    ("2008-10-31", 968.75), ("2008-11-28", 896.24), ("2008-12-31", 903.25), ("2009-01-30", 825.88),
    ("2009-02-27", 735.09), ("2009-03-31", 797.87), ("2009-04-30", 872.81), ("2009-05-29", 919.14),
    ("2009-06-30", 919.32), ("2009-07-31", 987.48), ("2009-08-31", 1020.62), ("2009-09-30", 1057.08),
    ("2009-10-30", 1036.19), ("2009-11-30", 1095.63), ("2009-12-31", 1115.1), ("2010-01-29", 1073.87),
    ("2010-02-26", 1104.49), ("2010-03-31", 1169.43), ("2010-04-30", 1186.69), ("2010-05-28", 1089.41),
    ("2010-06-30", 1030.71), ("2010-07-30", 1101.6), ("2010-08-31", 1049.33), ("2010-09-30", 1141.2),
    ("2010-10-29", 1183.26), ("2010-11-30", 1180.55), ("2010-12-31", 1257.64), ("2011-01-31", 1286.12),
    ("2011-02-28", 1327.22), ("2011-03-31", 1325.83), ("2011-04-29", 1363.61), ("2011-05-31", 1345.2),
    ("2011-06-30", 1320.64), ("2011-07-29", 1292.28), ("2011-08-31", 1218.89), ("2011-09-30", 1131.42),
    ("2011-10-31", 1253.3), ("2011-11-30", 1246.96), ("2011-12-30", 1257.6), ("2012-01-31", 1312.41),
    ("2012-02-29", 1365.68), ("2012-03-30", 1408.47), ("2012-04-30", 1397.91), ("2012-05-31", 1310.33),
    ("2012-06-29", 1362.16), ("2012-07-31", 1379.32), ("2012-08-31", 1406.58), ("2012-09-28", 1440.67),
    ("2012-10-31", 1412.16), ("2012-11-30", 1416.18), ("2012-12-31", 1426.19), ("2013-01-31", 1498.11),
    ("2013-02-28", 1514.68), ("2013-03-28", 1569.19),
]

# the route: the peak day, the month-ends, the low day and the record day, in date order
ROUTE = sorted([(PEAK_DATE, PEAK), (LOW_DATE, LOW)] +
               [(_dt.date.fromisoformat(d), v) for d, v in MONTHLY if d != "2013-03-28"] + [(REC_DATE, REC)])
assert len(ROUTE) == 68 and ROUTE[0] == (PEAK_DATE, PEAK) and ROUTE[-1] == (REC_DATE, REC)
assert max(v for _, v in ROUTE[:-1]) == PEAK and min(v for _, v in ROUTE) == LOW
assert all(v < PEAK for _, v in ROUTE[1:-1]) and REC > PEAK      # no close above the old record before 28 Mar 2013

# ------------------------------------------------------------------ computed (asserted)
FALL_PCT = (PEAK - LOW) / PEAK * 100                            # 56.775%
assert abs(FALL_PCT - 56.775) < 0.001 and round(FALL_PCT, 1) == FALL_PCT_STACKER
assert round(FALL_PCT) == 57                                    # spoken "about fifty-seven percent"
LEFT_PCT = LOW / PEAK * 100                                     # 43.22% of the peak was left
assert abs(LEFT_PCT - 43.225) < 0.001
NEED_X = PEAK / LOW                                             # 2.3135: what was left had to grow 2.31 times
NEED_PCT = (NEED_X - 1) * 100                                   # +131.35%
assert abs(NEED_X - 2.3135) < 0.0001 and abs(NEED_PCT - 131.35) < 0.01 and round(NEED_PCT) == 131
assert abs((1 - FALL_PCT / 100) * (1 + NEED_PCT / 100) - 1) < 1e-12   # the round trip
STACK_FULL = int(NEED_PCT // 100)                               # one whole copy of what was left (+100%) ...
STACK_PART = NEED_PCT / 100 - STACK_FULL                        # ... and 0.31 of another (+31%)
assert STACK_FULL == 1 and round(STACK_PART * 100) == 31
FALL_DAYS = (LOW_DATE - PEAK_DATE).days                         # 517
assert FALL_DAYS == FALL_DAYS_STACKER
FALL_MONTHS = (LOW_DATE.year - PEAK_DATE.year) * 12 + LOW_DATE.month - PEAK_DATE.month   # 17
assert FALL_MONTHS == 17
BACK_DAYS = (REC_DATE - LOW_DATE).days                          # 1,480 days: about 4 years from the low
assert BACK_DAYS == 1480 and round(BACK_DAYS / 365.25) == 4
GONE_DAYS = (REC_DATE - PEAK_DATE).days                         # 1,997 days from the old high to the new record
GONE_YEARS = GONE_DAYS / 365.25                                 # 5.47 years
assert GONE_DAYS == 1997 and abs(GONE_YEARS - 5.5) < 0.05       # spoken "five and a half years"
assert GONE_DAYS == FALL_DAYS + BACK_DAYS

# the rule: $100, lose half
START = 100
LOSS_HALF = 50
LEFT_HALF = START - LOSS_HALF
NEED_HALF = (START / LEFT_HALF - 1) * 100
assert (LEFT_HALF, NEED_HALF) == (50, 100.0)


def need(loss_pct):
    """The gain (%) that takes what is left after a loss of loss_pct back to where it started."""
    return (1 / (1 - loss_pct / 100) - 1) * 100


LADDER = [(10, need(10)), (20, need(20)), (50, need(50)), (FALL_PCT, NEED_PCT)]
assert [round(g) for _, g in LADDER] == [11, 25, 100, 131]
assert abs(need(10) - 11.11) < 0.01 and need(20) == 25.0 and need(50) == 100.0
assert abs(need(FALL_PCT) - NEED_PCT) < 1e-9

# ------------------------------------------------------------------ the wall's true scale
# the wall's height = money: 1% of the old high = U world px; the floor is 0, the old high 100% (= $100 of $100)
U = 40.0
assert abs(LOW / PEAK * 100 * U - 1728.99) < 0.01                # the low hold: 43.2% of the way up

# ------------------------------------------------------------------ on-screen strings
DOT = " \u00b7 "
MINUS = "\u2212"
ARROW = "\u2192"
HALF = "\u00bd"


def pts(v):
    return f"{v:,.2f}"


# A: the hook (frame 0; lines 1, 12)
A_BIG = f"+{NEED_PCT:.0f}%"                                     # +131%
A_Q = "JUST TO GET BACK TO EVEN?"
A_NOTE = f"S&P 500 AFTER A {FALL_PCT:.1f}% FALL{DOT}2007{chr(8211)}09"
A_DROP = f"{MINUS}{FALL_PCT:.1f}%"
assert (A_BIG, A_DROP) == ("+131%", "\u221256.8%")

# B: the rule (lines 2, 3)
B_HEAD = "THE RULE"
B_START = f"${START}"
B_LOSS = f"{MINUS}{LOSS_HALF}%"
B_LEFT = f"${LEFT_HALF}"
B_LEFT2 = "LEFT"
B_TICKS = [(0, "$0"), (50, "$50"), (100, "$100")]           # the wall's scale beside the column ($ of $100)
B_X2 = f"${LEFT_HALF} {chr(215)} 2"
B_X2B = f"= ${START}"
B_NEED = f"+{NEED_HALF:.0f}%"
B_SUB = f"DOUBLE WHAT'S LEFT"
B_KEY = "WALL HEIGHT = MONEY"
assert (B_LOSS, B_NEED) == ("\u221250%", "+100%")

# C: the S&P 500, 2007-2013 (lines 4-7)
C_HEAD = "S&P 500"
C_HEAD2 = "MONTH-END CLOSES" + DOT + "PRICE INDEX"
C_PEAK = pts(PEAK)                                              # 1,565.15
C_PEAK_D = "OCT 9, 2007"
C_PEAK_L = "RECORD CLOSE"
C_LOW = pts(LOW)                                                # 676.53
C_LOW_D = "MAR 9, 2009"
C_LOW_L = "LOW CLOSE"
C_DROP = f"{MINUS}{FALL_PCT:.1f}%"                              # -56.8%
C_LEFT = f"{LEFT_PCT:.1f}%"                                    # 43.2% (of the old high) left
C_LEFT2 = "LEFT"
C_STACK1 = "+100%"
C_STACK2 = f"+{STACK_PART * 100:.0f}%"                          # +31%
C_NEED = f"+{NEED_PCT:.0f}%"                                    # +131%
C_NEED_SUB = f"{pts(PEAK)} {chr(247)} {pts(LOW)} = {NEED_X:.2f}x"
C_REC = pts(REC)                                                # 1,569.19
C_REC_D = "MAR 28, 2013"
C_REC_L = "NEW RECORD"
C_DOWN = f"DOWN IN {FALL_MONTHS} MONTHS"
C_BACK = f"BACK IN ABOUT {round(BACK_DAYS / 365.25)} YEARS"
C_GONE = f"ABOUT 5{HALF} YEARS, HIGH TO HIGH"
C_SRC = "DATA: S&P DOW JONES INDICES"
assert (C_PEAK, C_LOW, C_REC, C_DROP, C_LEFT, C_NEED, C_STACK2) == (
    "1,565.15", "676.53", "1,569.19", "\u221256.8%", "43.2%", "+131%", "+31%")
assert C_NEED_SUB == "1,565.15 \u00f7 676.53 = 2.31x"
assert (C_DOWN, C_BACK) == ("DOWN IN 17 MONTHS", "BACK IN ABOUT 4 YEARS")

# D: the ladder (lines 8-10)
D_HEAD = "THE DEEPER THE FALL"
D_HEAD2 = "THE STEEPER THE CLIMB"
D_ROWS = [(f"{MINUS}{l:.0f}%", f"+{g:.0f}%") for l, g in LADDER]
D_COL_L = "LOSE"
D_COL_G = "NEED"
D_S_P = "S&P 500, 2007" + chr(8211) + "09"
assert D_ROWS == [("\u221210%", "+11%"), ("\u221220%", "+25%"), ("\u221250%", "+100%"), ("\u221257%", "+131%")]

# E: the lesson (lines 10, 11)
E_HEAD = "AVOID THE BIG LOSS"
E_TAGS = [("DIVERSIFY", "MANY INVESTMENTS, NOT ONE"), ("NO BORROWED MONEY", "MARGIN CAN LOSE MORE THAN YOU PUT IN"),
          ("NOT CASH FOR SOON", "STOCKS ARE RISKY SHORT-TERM")]
E_SRC = "SEC" + DOT + "INVESTOR.GOV"
E_NOTE = "NOT A STOCK TIP" + DOT + "NOT FINANCIAL ADVICE"

# fixed lines (all film long)
SOURCES_TXT = "SOURCES: S&P DOW JONES INDICES DATA, NPR (MAR 28, 2013), SEC" + DOT + "SEE DESCRIPTION"
DISCLAIMER_TXT = "S&P 500 PRICE INDEX, NO DIVIDENDS" + DOT + "EDUCATIONAL ONLY" + DOT + "NOT FINANCIAL ADVICE"
