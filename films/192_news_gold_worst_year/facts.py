"""192_news_gold_worst_year: every figure the film may say or show (weekly NEWS Short, airs Sun 3 Jan 2027 17:00 UTC).

Copied from the research fact base pipeline/specs/192_news_gold_worst_year_research.py (researched Fri 1 Jan 2027 UTC,
all asserts pass) and its sources file pipeline/specs/192_news_gold_worst_year_sources.md. Source comments kept.
Nothing here is new research; the owner's corrections (brief 192) decide what may be shown:
  - ONE series for the headline: SPOT gold, US$, 31 Dec 2025 close -> 31 Dec 2026 close, "about 17%" (-17.16%).
    The London-PM series figure (-18.65%) is never shown. "Worst year since 2013" may be said (2013 was worse):
    never "worst ever", never "biggest drop on record".
  - The 2025 close $4,318 is shown labelled "31 DEC 2025 CLOSE" and SAID as "about four thousand three hundred and
    twenty dollars" (TexMetals $4,318.11, Bloomberg "around $4,320").
  - $3,577 is labelled "31 DEC 2026 CLOSE · WORLD GOLD COUNCIL".
  - Rupees: "in rupees about -15% · international price converted, before duty and GST" (WGC PM series in INR).
  - 10-year US Treasury 5.06% on 30 Dec 2026, nominal: labelled so on screen.
  - Fed minutes dated "released 30 Dec 2026", quoted as a judgement, word for word.
  - No forecasts, no buy/sell; never "now" / "today's price": labels say "31 DEC CLOSE" / "IN 2026".
For education only. Not financial advice.
"""

# ----------------------------------------------------------------------------------------------------------------------------
# SOURCES (tag: name, URL, publication date, date read) - copied from the research file
# ----------------------------------------------------------------------------------------------------------------------------
# [WGC-API]  World Gold Council, Goldhub "Gold prices" page (https://www.gold.org/goldhub/data/gold-prices), read 1 Jan 2027
#            through the page's own chart data request https://fsapi.gold.org/api/goldprice/v11/chart/price/{usd|inr}/oz/{from},{to}
#            (epoch ms). READ (raw JSON). Response for the Dec 2026 window: "asOfDate":"2027-01-01 23:00:00".
# [FED-STMT-0916] Federal Reserve press release, FOMC statement, 16 Sep 2026
#            https://www.federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm  READ. Exact: "The Committee decided to
#            raise the target range for the federal funds rate by 1/4 percentage point to 3-3/4 to 4 percent" (vote 12-0).
# [FED-STMT-1209] FOMC statement, 9 Dec 2026 https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm READ.
#            Exact: "The Committee decided to raise the target range for the federal funds rate by 1/4 percentage point to 4 to
#            4-1/4 percent" (vote 12-0); "Inflation remains elevated."
# [FED-STMT-EARLY] FOMC statements 28 Jan, 18 Mar, 29 Apr, 17 Jun, 29 Jul 2026. READ. Each: "maintain the target range for the
#            federal funds rate at 3-1/2 to 3-3/4 percent".
# [FED-MIN-1209] Minutes of the FOMC, December 8-9, 2026 https://www.federalreserve.gov/monetarypolicy/fomcminutes20261209.htm
#            Released 30 Dec 2026 (FOMC calendar: "Released December 30, 2026"). READ in full. Exact: "With regard to the outlook
#            for monetary policy beyond the current meeting, almost all participants judged that further increases in the target
#            range for the federal funds rate would likely be appropriate under their baseline outlooks." Also: "the U.S. dollar
#            appreciated" (intermeeting period).
# [FRED]     Federal Reserve Bank of St. Louis, FRED, CSV downloads https://fred.stlouisfed.org/graph/fredgraph.csv?id=<SERIES>
#            read 1 Jan 2027. READ (raw CSV). DFEDTARL/DFEDTARU (Fed target range), DGS10 (10-year Treasury constant maturity,
#            Board H.15), DTWEXBGS (nominal broad US dollar index, Board H.10, weekly: latest 24 Dec 2026), MORTGAGE30US (Freddie
#            Mac PMMS, 30-year fixed, Thursday 31 Dec 2026).
# [REUTERS-E247] Reuters, "Gold heads for worst year since 2013 as rate hikes dim its shine", via Emirates 24|7, 31 Dec 2026
#            09:20 UAE https://www.emirates247.com/business/gold-heads-for-worst-year-since-2013-as-rate-hikes-dim-its-shine/9408
#            READ*. Gold "lost 17% so far this year", on track for biggest annual decline since 2013; Fed raised twice to
#            4.00%-4.25%; minutes showed further hikes seen in 2027; dollar at a 22-month high.
# [ABC]      ABC News (Good Morning America), Max Zahn, "Gold prices have fallen 17% this year. Here's why.", 29 Dec 2026 5:17 PM
#            https://goodmorningamerica.com/news/story/gold-prices-plunged-17-year-139232405  READ*. Campbell Harvey (Duke): "the
#            opportunity cost of holding gold increases because gold doesn't pay interest."
# [BBG-FORTUNE] Bloomberg via Fortune, "Gold and silver stumble at the end of best year since the 1970s", 31 Dec 2025 3:13 PM ET
#            https://fortune.com/2025/12/31/gold-and-silver-stumble-at-the-end-of-best-year-since-the-1970s/  READ*. Spot "hovered
#            around $4,320 an ounce".
# [TEXMETALS] TexMetals, "Precious Metals Market Update 12-31-2025", 31 Dec 2025
#            https://texmetals.com/all-news/precious-metals-market-update-12-31-2025  READ*. Spot gold "$4,318.11", "-0.47%".

SRC = dict(
    WGC=("World Gold Council, Goldhub 'Gold prices' (data read 1 Jan 2027; Dec 2026 window as of 1 Jan 2027)",
         "https://www.gold.org/goldhub/data/gold-prices"),
    FED0916=("Federal Reserve, FOMC statement, 16 Sep 2026",
             "https://www.federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm"),
    FED1209=("Federal Reserve, FOMC statement, 9 Dec 2026",
             "https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm"),
    MIN=("Federal Reserve, Minutes of the FOMC, December 8-9, 2026 (released 30 Dec 2026)",
         "https://www.federalreserve.gov/monetarypolicy/fomcminutes20261209.htm"),
    FRED=("FRED, St. Louis Fed: DGS10, DTWEXBGS, DFEDTARL/DFEDTARU, MORTGAGE30US (read 1 Jan 2027)",
          "https://fred.stlouisfed.org/"),
    REUTERS=("Reuters via Emirates 24|7, 'Gold heads for worst year since 2013 as rate hikes dim its shine', 31 Dec 2026",
             "https://www.emirates247.com/business/gold-heads-for-worst-year-since-2013-as-rate-hikes-dim-its-shine/9408"),
    ABC=("ABC News (GMA), Max Zahn, 'Gold prices have fallen 17% this year. Here's why.', 29 Dec 2026",
         "https://goodmorningamerica.com/news/story/gold-prices-plunged-17-year-139232405"),
    BBG=("Bloomberg via Fortune, 'Gold and silver stumble at the end of best year since the 1970s', 31 Dec 2025",
         "https://fortune.com/2025/12/31/gold-and-silver-stumble-at-the-end-of-best-year-since-the-1970s/"),
    TEX=("TexMetals, 'Precious Metals Market Update 12-31-2025', 31 Dec 2025",
         "https://texmetals.com/all-news/precious-metals-market-update-12-31-2025"),
)

# ----------------------------------------------------------------------------------------------------------------------------
# HERO: spot gold, US$/oz, year-end closes
# ----------------------------------------------------------------------------------------------------------------------------
# [TEXMETALS] READ*: spot gold "$4,318.11" on Dec 31, 2025, daily change "-0.47%".
# Cross-check [BBG-FORTUNE] READ*: "$4,322.04 ... as of 12:28 p.m. in New York" (31 Dec 2025, intraday) and "around $4,320".
GOLD_SPOT_CLOSE_2025 = 4318.11          # 31 Dec 2025 close (Wed; last trading day of 2025)
BBG_SPOT_AROUND_2025 = 4320             # Bloomberg "hovered around $4,320 an ounce": how the 2025 close is SAID
# [WGC-API] READ (raw JSON, window 30 Dec 2026 - 1 Jan 2027 23:59 UTC): [..., 2026-12-31T22:00Z 3578.04, 22:10Z 3576.94,
# 22:20Z 3576.94, 23:05Z 3577.05, 2027-01-01T00:05Z 3577.17, then 3577.17 all day 1 Jan 2027 (markets closed)].
GOLD_SPOT_CLOSE_2026 = 3577.17          # 31 Dec 2026 close (Thu; last trading day of 2026)

# PM series (WGC daily): ONLY for the "worst since 2013" ranking and the rupee check. Never shown next to the hero.
PM_CHANGE_2013 = -27.33                 # [WGC-API] 2013 year-end to year-end (asserted in the research file)
PM_WORST_2014_2025 = -12.11             # 2015, the worst year of 2014-2025 (asserted in the research file)
PM_INR_2025 = ("2025-12-30", 392417.0)  # [WGC-API] .../price/inr/oz/...
PM_INR_2026 = ("2026-12-30", 333254.0)

# WHY: rates, yields, dollar ([FED-STMT-*], [FRED] READ)
FFR_END_2025 = (3.50, 3.75)             # FRED DFEDTARL/DFEDTARU 2025-12-31; held all of H1 2026 ([FED-STMT-EARLY])
FFR_AFTER_SEP_16_2026 = (3.75, 4.00)    # [FED-STMT-0916] "to 3-3/4 to 4 percent"
FFR_AFTER_DEC_9_2026 = (4.00, 4.25)     # [FED-STMT-1209] "to 4 to 4-1/4 percent"; FRED 2026-12-31: 4.00 / 4.25
HIKE_STEP = 0.25                        # "by 1/4 percentage point" (both statements)
HIKES_2026 = 2
UST10_LATEST_2026 = 5.06                # FRED DGS10 2026-12-30 "5.06" (nominal; 31 Dec not yet posted when read)
USD_BROAD_END_2025 = 119.7456           # FRED DTWEXBGS 2025-12-31
USD_BROAD_LATEST = 125.3748             # FRED DTWEXBGS 2026-12-24 (latest weekly H.10 value when read)
MORTGAGE30_END_2025 = 6.15              # FRED MORTGAGE30US (Freddie Mac PMMS) 2025-12-31
MORTGAGE30_LATEST = 7.25                # 2026-12-31 (published Thu 31 Dec 2026)
GOLD_INTEREST = 0                       # gold pays no interest ([ABC]: "gold doesn't pay interest")

# ----------------------------------------------------------------------------------------------------------------------------
# COMPUTED (formulas from the sourced constants; round only for display) - asserted as in the research file
# ----------------------------------------------------------------------------------------------------------------------------
def pct(new, old):
    return (new / old - 1.0) * 100.0


SPOT_CHANGE = pct(GOLD_SPOT_CLOSE_2026, GOLD_SPOT_CLOSE_2025)        # -17.16%
SHARE_LEFT = GOLD_SPOT_CLOSE_2026 / GOLD_SPOT_CLOSE_2025             # 0.8284: the bar left after the cut
INR_CHANGE = pct(PM_INR_2026[1], PM_INR_2025[1])                     # -15.08%
USD_BROAD_CHANGE = pct(USD_BROAD_LATEST, USD_BROAD_END_2025)         # +4.70%
assert round(SPOT_CHANGE, 2) == -17.16 and round(SPOT_CHANGE) == -17
assert 0.82 < SHARE_LEFT < 0.83
assert abs(BBG_SPOT_AROUND_2025 - GOLD_SPOT_CLOSE_2025) < 5          # "about $4,320" is honest for $4,318.11
assert SPOT_CHANGE < PM_WORST_2014_2025 and PM_CHANGE_2013 < SPOT_CHANGE   # worst since 2013, and 2013 was worse
assert round(INR_CHANGE, 2) == -15.08 and round(INR_CHANGE) == -15
assert round(USD_BROAD_CHANGE, 1) == 4.7
assert FFR_AFTER_SEP_16_2026 == (FFR_END_2025[0] + HIKE_STEP, FFR_END_2025[1] + HIKE_STEP)
assert FFR_AFTER_DEC_9_2026 == (FFR_AFTER_SEP_16_2026[0] + HIKE_STEP, FFR_AFTER_SEP_16_2026[1] + HIKE_STEP)
assert UST10_LATEST_2026 > 5.0 and round(UST10_LATEST_2026) == 5     # spoken "about five percent"

# ----------------------------------------------------------------------------------------------------------------------------
# ON-SCREEN STRINGS (every figure on screen comes from here)
# ----------------------------------------------------------------------------------------------------------------------------
DOT = " \u00b7 "
MINUS = "\u2212"
LQ, RQ = "\u201c", "\u201d"


def usd(v):
    return f"${v:,.0f}"


def pct_txt(v, sign=True):
    s = f"{abs(round(v)):.0f}%"
    return (MINUS if v < 0 else "+") + s if sign else s


def rng(lo_hi):
    return f"{lo_hi[0]:.2f}\u2013{lo_hi[1]:.2f}%"


HERO_PCT = pct_txt(SPOT_CHANGE)                  # -17%
P_2025 = usd(GOLD_SPOT_CLOSE_2025)               # $4,318
P_2026 = usd(GOLD_SPOT_CLOSE_2026)               # $3,577
INR_PCT = pct_txt(INR_CHANGE)                    # -15%
USD_PCT = f"+{USD_BROAD_CHANGE:.1f}%"            # +4.7%
FFR_0 = rng(FFR_END_2025)                        # 3.50-3.75%
FFR_1 = rng(FFR_AFTER_SEP_16_2026)               # 3.75-4.00%
FFR_2 = rng(FFR_AFTER_DEC_9_2026)                # 4.00-4.25%
UST10 = f"{UST10_LATEST_2026:.2f}%"              # 5.06%
GOLD0 = f"{GOLD_INTEREST}%"                      # 0%
MORT1 = f"{MORTGAGE30_LATEST:.2f}%"              # 7.25%
MORT0 = f"{MORTGAGE30_END_2025:.2f}%"            # 6.15%
assert (HERO_PCT, P_2025, P_2026, INR_PCT, USD_PCT) == ("\u221217%", "$4,318", "$3,577", "\u221215%", "+4.7%")
assert (FFR_0, FFR_1, FFR_2, UST10, GOLD0, MORT1, MORT0) == (
    "3.50\u20133.75%", "3.75\u20134.00%", "4.00\u20134.25%", "5.06%", "0%", "7.25%", "6.15%")

# the steel rule (true scale): ticks every $1,000 from a visible $0
RULE_MAX = 5000
RULE_TICKS = list(range(0, RULE_MAX + 1, 1000))

# A: the hook (frame 0; lines 1, 12)
A_BADGE = "MONEY NEWS"
A_KICK = "YEAR-END 2026"
A_HEAD = "GOLD IN 2026"
A_SUB = "WORST CALENDAR YEAR SINCE 2013"
A_Q = "WHY DID THE SAFE HAVEN FALL?"
A_NOTE = "SPOT GOLD, US$" + DOT + "31 DEC 2025 TO 31 DEC 2026 CLOSES"
# B: the bar at true scale (line 2)
B_HEAD = "ONE OUNCE OF GOLD"
B_L25 = "31 DEC 2025 CLOSE"
B_L26 = "31 DEC 2026 CLOSE" + DOT + "WORLD GOLD COUNCIL"
B_KEY = "SPOT, US$ PER OUNCE" + DOT + "TO SCALE FROM $0"
# C: safe haven (line 3)
C_HEAD = "THE METAL CALLED"
C_HEAD2 = "A \u201cSAFE HAVEN\u201d"
C_YET = "YET IN 2026 IT FELL"
# D: rates (line 4)
D_HEAD = "WHY IT FELL"
D_HEAD2 = "INTEREST RATES"
D_STEPS = [("END OF 2025", FFR_0), ("16 SEP 2026", FFR_1), ("9 DEC 2026", FFR_2)]
D_KEY = "FED TARGET RANGE" + DOT + "TWO RISES OF 0.25 POINTS"
D_SRC = "REUTERS, 31 DEC 2026" + DOT + "ABC NEWS, 29 DEC 2026"
G_SPOT = "SPOT GOLD PER OUNCE" + DOT + "31 DEC CLOSES"
# E: zero interest vs bonds (lines 5, 6)
E_GOLD = "GOLD PAYS"
E_BOND = "10-YEAR US TREASURY"
E_BOND_NOTE = "YIELD ON 30 DEC 2026" + DOT + "NOMINAL" + DOT + "FRED"
E_GIVE = "THE COST OF HOLDING GOLD"
# F: dollar (line 7)
F_HEAD = "THE DOLLAR ROSE"
F_NOTE = "FED BROAD DOLLAR INDEX" + DOT + "31 DEC 2025 TO 24 DEC 2026"
# G: what it means (lines 8, 9)
G_HEAD = "CHEAPER THAN A YEAR AGO"
G_INR = "IN RUPEES ABOUT " + INR_PCT
G_INR_NOTE = "INTERNATIONAL PRICE CONVERTED, BEFORE DUTY AND GST"
G_INR_SRC = "WORLD GOLD COUNCIL" + DOT + "30 DEC 2025 TO 30 DEC 2026"
H_HEAD = "HIGHER RATES"
H_SAVE = "SAVERS CAN EARN MORE"
H_LOAN = "BORROWERS PAY MORE"
H_MORT = "US 30-YEAR MORTGAGE"
H_MORT_NOTE = "FREDDIE MAC, 31 DEC 2026" + DOT + MORT0 + " A YEAR EARLIER"
# I: the minutes (line 10) - a recreation: only the minutes' own words are quoted
I_HEAD = "FED MINUTES" + DOT + "RELEASED 30 DEC 2026"
I_DOC_T = "MINUTES OF THE FEDERAL OPEN MARKET COMMITTEE"
I_DOC_D = "DECEMBER 8\u20139, 2026"
I_QUOTE = ["almost all participants judged", "that further increases in the", "target range for the federal",
           "funds rate would likely be", "appropriate"]
I_QUOTE_FULL = " ".join(I_QUOTE)
assert I_QUOTE_FULL == ("almost all participants judged that further increases in the target range for the federal funds "
                        "rate would likely be appropriate")
I_REC = "RECREATION" + DOT + "QUOTED WORDS FROM THE MINUTES"
I_JUDGE = "A JUDGEMENT, NOT A PROMISE"

# fixed lines (all film long)
SOURCES_TXT = "SOURCES: WORLD GOLD COUNCIL, FEDERAL RESERVE, REUTERS" + DOT + "SEE DESCRIPTION"
DISCLAIMER_TXT = "PAST PRICES DON'T PREDICT FUTURE ONES" + DOT + "NOT FINANCIAL ADVICE"
