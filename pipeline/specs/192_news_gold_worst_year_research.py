"""Research for NEWS Short 192_news_gold_worst_year (airs Sun 3 Jan 2027, 22:30 IST = 17:00 UTC = noon ET).
Fact base only. Researched Fri 1 Jan 2027 (UTC). For education only. Not financial advice.

STORY (one line): gold ended 2026 with its worst calendar year since 2013. Spot gold fell about 17% in US dollars, from
$4,318 at the 31 Dec 2025 close to $3,577 at the 31 Dec 2026 close (Thu 31 Dec 2026 was the last trading day of 2026). The main
reasons reported are interest rates and the dollar: the US Federal Reserve RAISED its target range twice in 2026 (16 Sep and 9 Dec,
to 4.00-4.25%), the 10-year US Treasury yield ended the year above 5%, and the dollar strengthened. Gold pays no interest, so higher
safe yields raise the cost of holding it. The Fed's December minutes, released Wed 30 Dec 2026 (in the story window), say "almost
all participants judged that further increases ... would likely be appropriate".

TAGS: READ = opened today and read in full (raw file or full page text). READ* = read through a page-reading tool that returns
quotes and summaries, not the raw page (quotes below are the tool's quoted words). SNIPPET = seen only as a search-result snippet:
never the only support for an on-screen number. COMPUTED = arithmetic here from READ figures (asserted below).
NOT CONFIRMED = could not be confirmed from a source I read: left out of the numbers.

Two gold measures are used and must not be mixed on one screen:
  SPOT  = spot gold, US$ per troy ounce, at the close of the last trading day of each year (the brief's rule). HERO NUMBERS.
  PM    = World Gold Council (Goldhub) daily series, US$/oz. Its values match the London afternoon (PM) benchmark time: on 30 Dec
          2026 the daily value 3,553.15 equals WGC's own intraday spot at 15:00 UTC (3,553.59), and its 31 Dec 2011/2012/2013
          values are 1,531.00 / 1,657.50 / 1,204.50. There is no PM value on 31 Dec (24 and 31 Dec have no PM value in the series),
          so the last PM value of a year is 30 Dec (or earlier). USED ONLY for the "worst since 2013" ranking and the rupee check.
"""

# ----------------------------------------------------------------------------------------------------------------------------
# SOURCES (tag: name, URL, publication date, date read)
# ----------------------------------------------------------------------------------------------------------------------------
# [WGC-API]  World Gold Council, Goldhub "Gold prices" page (https://www.gold.org/goldhub/data/gold-prices), read 1 Jan 2027
#            through the page's own chart data request https://fsapi.gold.org/api/goldprice/v11/chart/price/{usd|inr}/oz/{from},{to}
#            (epoch ms). READ (raw JSON). Windows under about a month return intraday spot quotes (5-10 min); longer windows return
#            one value per London business day (the PM series). Response for the Dec 2026 window: "asOfDate":"2027-01-01 23:00:00";
#            for long windows "asOfDate":"2026-12-30". The Goldhub page itself (READ*) says historical LBMA Gold Price data was
#            removed from the website as of 18 March 2025; it does not name the source of the current series.
# [FED-STMT-0916] Federal Reserve press release, FOMC statement, 16 Sep 2026
#            https://www.federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm  READ. Exact: "The Committee decided to
#            raise the target range for the federal funds rate by 1/4 percentage point to 3-3/4 to 4 percent" (vote 12-0).
# [FED-STMT-1028] FOMC statement, 28 Oct 2026 (monetary20261028a.htm). READ. Exact: "The Committee decided to maintain the target
#            range for the federal funds rate at 3-3/4 to 4 percent" (vote 10-2; Cook and Hammack preferred a 1/4 point rise).
# [FED-STMT-1209] FOMC statement, 9 Dec 2026 https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm READ.
#            Exact: "The Committee decided to raise the target range for the federal funds rate by 1/4 percentage point to 4 to
#            4-1/4 percent" (vote 12-0); "Inflation remains elevated."
# [FED-STMT-EARLY] FOMC statements 28 Jan, 18 Mar, 29 Apr, 17 Jun, 29 Jul 2026 (monetary2026MMDDa.htm). READ. Each: "maintain the
#            target range for the federal funds rate at 3-1/2 to 3-3/4 percent". 29 Jul: "Inflation remains elevated relative to
#            the Committee's 2 percent goal, in part reflecting supply shocks that have driven price increases in certain sectors,
#            including energy."
# [FED-MIN-1209] Minutes of the FOMC, December 8-9, 2026 https://www.federalreserve.gov/monetarypolicy/fomcminutes20261209.htm
#            Released 30 Dec 2026 (FOMC calendar: "Minutes: PDF | HTML (Released December 30, 2026)"; page "Last Update: December
#            30, 2026"). READ in full. Exact: "With regard to the outlook for monetary policy beyond the current meeting, almost all
#            participants judged that further increases in the target range for the federal funds rate would likely be appropriate
#            under their baseline outlooks." Also: "Prices of crude oil and refined petroleum products fell, and the U.S. dollar
#            appreciated." (intermeeting period) and "Most participants assessed that high energy prices continued to contribute to
#            inflation."
# [FED-CAL]  FOMC calendar https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm READ. Next meeting: "January 26-27" 2027
#            (after airing).
# [FRED]     Federal Reserve Bank of St. Louis, FRED, CSV downloads https://fred.stlouisfed.org/graph/fredgraph.csv?id=<SERIES>
#            read 1 Jan 2027. READ (raw CSV). DFEDTARL/DFEDTARU (Fed target range, Board of Governors), DGS10 (10-year Treasury
#            constant maturity, Board H.15), DTWEXBGS (nominal broad US dollar index, Board H.10, weekly release: latest 24 Dec
#            2026), DEXINUS and DEXUSEU (H.10 noon buying rates, latest 24 Dec 2026), MORTGAGE30US (Freddie Mac PMMS, 30-year
#            fixed, Thursday 31 Dec 2026), SP500 (S&P Dow Jones Indices; latest 30 Dec 2026 when read), NASDAQCOM, DJIA.
# [REUTERS-E247] Reuters, "Gold heads for worst year since 2013 as rate hikes dim its shine", via Emirates 24|7, 31 Dec 2026
#            09:20 UAE https://www.emirates247.com/business/gold-heads-for-worst-year-since-2013-as-rate-hikes-dim-its-shine/9408
#            READ*. Spot gold +1.3% to $3,570.99 by 0328 GMT; Feb futures $3,582.90; gold "lost 17% so far this year", on track for
#            biggest annual decline since 2013; about 36% below January's record $5,594.82; Fed raised twice to 4.00%-4.25%;
#            minutes showed further hikes seen in 2027; dollar at a 22-month high; Tim Waterer (KCM Trade): gold "became collateral
#            damage of the US-Iran war."
# [ABC]      ABC News (Good Morning America), Max Zahn, "Gold prices have fallen 17% this year. Here's why.", 29 Dec 2026 5:17 PM
#            https://goodmorningamerica.com/news/story/gold-prices-plunged-17-year-139232405  READ*. Gold down 17% in 2026, price
#            $3,569; Campbell Harvey (Duke): "the opportunity cost of holding gold increases because gold doesn't pay interest."
# [BBG-FORTUNE] Bloomberg via Fortune, "Gold and silver stumble at the end of best year since the 1970s", 31 Dec 2025 3:13 PM ET
#            https://fortune.com/2025/12/31/gold-and-silver-stumble-at-the-end-of-best-year-since-the-1970s/  READ*. "Gold slipped
#            0.4% to $4,322.04 an ounce as of 12:28 p.m. in New York"; spot "hovered around $4,320 an ounce". Same story on The Star
#            (2 Jan 2026): "Spot gold hovered around US$4,320 an ounce."
# [TEXMETALS] TexMetals, "Precious Metals Market Update 12-31-2025", 31 Dec 2025
#            https://texmetals.com/all-news/precious-metals-market-update-12-31-2025  READ*. Spot gold "$4,318.11", "-0.47%".
#            (A bullion dealer: used for the exact 2025 close only because Bloomberg's "around US$4,320" agrees within $2.)
# [REUTERS-KELO] Reuters factbox, "S&P 500 advances for 2026 despite losses in final four months", 31 Dec 2026 5:42 PM, via KELO
#            https://kelo.com/2026/12/31/factbox-sp-500-advances-for-2026-despite-losses-in-final-four-months/  READ*. Runner-up only.

# ----------------------------------------------------------------------------------------------------------------------------
# HERO: spot gold, US$/oz, year-end closes
# ----------------------------------------------------------------------------------------------------------------------------
# [TEXMETALS] READ*: spot gold "$4,318.11" on Dec 31, 2025, daily change "-0.47%".
# Cross-check [BBG-FORTUNE] READ*: "$4,322.04 ... as of 12:28 p.m. in New York" (31 Dec 2025, intraday) and "around $4,320".
# SNIPPET only (not relied on): GoldSilver.com start price "$4,318.175"; Odaily "closed down 0.46% at 4,318.65".
GOLD_SPOT_CLOSE_2025 = 4318.11          # 31 Dec 2025 close (Wed; last trading day of 2025)
BBG_SPOT_MIDDAY_2025 = 4322.04          # 31 Dec 2025, 12:28 pm New York (Bloomberg), cross-check only

# [WGC-API] READ (raw JSON, window 30 Dec 2026 - 1 Jan 2027 23:59 UTC): [..., 2026-12-31T22:00Z 3578.04, 22:10Z 3576.94,
# 22:20Z 3576.94, 23:05Z 3577.05, 2027-01-01T00:05Z 3577.17, then 3577.17 all day 1 Jan 2027 (markets closed)].
GOLD_SPOT_CLOSE_2026 = 3577.17          # 31 Dec 2026 close (Thu; last trading day of 2026), value carried through 1 Jan 2027
GOLD_SPOT_2026_2200UTC = 3578.04        # 31 Dec 2026 22:00 UTC (17:00 ET) print, range check
# Cross-checks: [REUTERS-E247] $3,570.99 at 0328 GMT 31 Dec 2026 (intraday); [ABC] $3,569 on 29 Dec 2026.
# SNIPPET only: Reuters close "$3,577.76" and "down 17.2%"; WSJ "$740.90" annual drop (both NOT read in full).

# Reuters' intraday record (January 2026), [REUTERS-E247] READ*: "January's record high of $5,594.82".
GOLD_SPOT_RECORD_JAN_2026 = 5594.82     # context only; other outlets differ ($5,595, ~$5,599, $5,420): keep off screen

# ----------------------------------------------------------------------------------------------------------------------------
# PM series (WGC daily), US$/oz: last value of each year. [WGC-API] READ (windows 15 Nov - 31 Dec of each year).
# ----------------------------------------------------------------------------------------------------------------------------
PM_YEAR_END = {   # year: (date of last value, US$/oz)
    2011: ("2011-12-30", 1531.00),
    2012: ("2012-12-31", 1657.50),
    2013: ("2013-12-31", 1204.50),
    2014: ("2014-12-31", 1206.00),
    2015: ("2015-12-31", 1060.00),
    2016: ("2016-12-30", 1145.90),
    2017: ("2017-12-29", 1291.00),
    2018: ("2018-12-31", 1279.00),
    2019: ("2019-12-30", 1514.75),
    2020: ("2020-12-30", 1887.60),
    2021: ("2021-12-30", 1805.85),
    2022: ("2022-12-29", 1813.75),
    2023: ("2023-12-28", 2078.40),
    2024: ("2024-12-30", 2609.10),
    2025: ("2025-12-30", 4367.80),
    2026: ("2026-12-30", 3553.15),
}
PM_PEAK_2026 = ("2026-01-29", 5405.00)  # [WGC-API] daily max of 2026 (Jan-Mar window; Mar 2 5,313.90 is lower)
PM_FIRST_2026 = ("2026-01-02", 4352.95)

# Rupee check, same PM series in INR/oz ([WGC-API] .../price/inr/oz/...), READ:
PM_INR_2025 = ("2025-12-30", 392417.0)
PM_INR_2026 = ("2026-12-30", 333254.0)

# ----------------------------------------------------------------------------------------------------------------------------
# WHY: rates, yields, dollar  ([FED-STMT-*], [FRED] READ)
# ----------------------------------------------------------------------------------------------------------------------------
FFR_END_2025 = (3.50, 3.75)   # FRED DFEDTARL/DFEDTARU 2025-12-31: 3.50 / 3.75; held all of H1 2026 ([FED-STMT-EARLY])
FFR_AFTER_SEP_16_2026 = (3.75, 4.00)   # [FED-STMT-0916] "to 3-3/4 to 4 percent"
FFR_AFTER_DEC_9_2026 = (4.00, 4.25)    # [FED-STMT-1209] "to 4 to 4-1/4 percent"; FRED 2026-12-31: 4.00 / 4.25
HIKE_STEP = 0.25                        # "by 1/4 percentage point" (both statements)
HIKES_2026 = 2

UST10_END_2025 = 4.18   # FRED DGS10 2025-12-31 "4.18"
UST10_LATEST_2026 = 5.06  # FRED DGS10 2026-12-30 "5.06" (31 Dec 2026 not yet posted when read; 29 Dec 5.07; 2026 max 5.31 on 5 Oct)

USD_BROAD_END_2025 = 119.7456   # FRED DTWEXBGS 2025-12-31
USD_BROAD_LATEST = 125.3748      # FRED DTWEXBGS 2026-12-24 (latest weekly H.10 value when read)
EURUSD_END_2025 = 1.1736        # FRED DEXUSEU 2025-12-31 (US$ per euro)
EURUSD_LATEST = 1.0711          # FRED DEXUSEU 2026-12-24
USDINR_END_2025 = 89.84         # FRED DEXINUS 2025-12-31 (rupees per US$)
USDINR_LATEST = 92.84           # FRED DEXINUS 2026-12-24

# WHAT IT MEANS: a loan rate people pay. Freddie Mac PMMS via FRED MORTGAGE30US (weekly, Thursdays):
MORTGAGE30_END_2025 = 6.15      # 2025-12-31
MORTGAGE30_LATEST = 7.25        # 2026-12-31 (published Thu 31 Dec 2026, inside the story window)

# ----------------------------------------------------------------------------------------------------------------------------
# NOT CONFIRMED (left out of the numbers)
# ----------------------------------------------------------------------------------------------------------------------------
NOT_CONFIRMED = [
    "Reuters/WSJ exact close $3,577.76, 'down 17.2%' and the '$740.90' record dollar drop (snippets only; our own computed values "
    "below are within $1)",
    "'Biggest annual dollar drop on record' (WSJ via snippet) - not checked against a full price history: do not say it",
    "Silver 2026 fall (-39% to -44% by source) and 'worst year since 1981' (snippets and a Reuters intraday line only; the Reuters "
    "piece I read says silver was headed for its worst year since 2013, conflicting with others)",
    "CME FedWatch '85% chance' of a January 2027 hike (Reuters, changes daily)",
    "The dollar at a '22-month high' (Reuters READ*, not checked in index data; FRED broad index 2026 max was 126.1337 on 16 Dec)",
    "Indian retail gold prices (duty, GST, local premium not checked); the rupee figure below is the international price in rupees",
    "Central-bank gold buying and ETF flows for full-year 2026 (WGC full-year data not yet published)",
]

# ----------------------------------------------------------------------------------------------------------------------------
# COMPUTED (formulas from the sourced constants; round only for display)
# ----------------------------------------------------------------------------------------------------------------------------
def pct(new, old):
    return (new / old - 1.0) * 100.0

spot_change_2026 = pct(GOLD_SPOT_CLOSE_2026, GOLD_SPOT_CLOSE_2025)            # -17.16%
spot_drop_usd = GOLD_SPOT_CLOSE_2025 - GOLD_SPOT_CLOSE_2026                    # $740.94
spot_share_left = GOLD_SPOT_CLOSE_2026 / GOLD_SPOT_CLOSE_2025                  # 0.8284 of the bar remains
spot_change_vs_bbg = pct(GOLD_SPOT_CLOSE_2026, BBG_SPOT_MIDDAY_2025)           # -17.23% (robustness)
spot_change_2200 = pct(GOLD_SPOT_2026_2200UTC, GOLD_SPOT_CLOSE_2025)           # -17.14% (robustness)
below_record = pct(GOLD_SPOT_CLOSE_2026, GOLD_SPOT_RECORD_JAN_2026)            # -36.06%

pm_years = sorted(PM_YEAR_END)
pm_change = {y: pct(PM_YEAR_END[y][1], PM_YEAR_END[y - 1][1]) for y in pm_years[1:]}
pm_2026 = pm_change[2026]                                                      # -18.65%
pm_2025 = pm_change[2025]                                                      # +67.41%
pm_from_peak = pct(PM_YEAR_END[2026][1], PM_PEAK_2026[1])                      # -34.26%
pm_inr_2026 = pct(PM_INR_2026[1], PM_INR_2025[1])                              # -15.08%

ffr_rise_pp = FFR_AFTER_DEC_9_2026[1] - FFR_END_2025[1]                        # 0.50 pp
ust10_rise_pp = UST10_LATEST_2026 - UST10_END_2025                             # +0.88 pp
usd_broad_change = pct(USD_BROAD_LATEST, USD_BROAD_END_2025)                   # +4.70%
usd_vs_eur_change = pct(EURUSD_END_2025, EURUSD_LATEST)                        # +9.57% (US$ bought 9.6% more euros)
usd_vs_inr_change = pct(USDINR_LATEST, USDINR_END_2025)                        # +3.34%
mortgage_rise_pp = MORTGAGE30_LATEST - MORTGAGE30_END_2025                     # +1.10 pp

# ----------------------------------------------------------------------------------------------------------------------------
# ASSERTS
# ----------------------------------------------------------------------------------------------------------------------------
assert round(spot_change_2026, 2) == -17.16, spot_change_2026
assert round(spot_change_2026) == -17                                  # on screen "17%" (spot, US$)
assert abs(spot_change_vs_bbg - spot_change_2026) < 0.1                # base choice does not move the rounded number
assert round(spot_change_vs_bbg) == -17 and round(spot_change_2200) == -17
assert round(spot_drop_usd, 2) == 740.94 and round(spot_drop_usd) == 741
assert abs(BBG_SPOT_MIDDAY_2025 - GOLD_SPOT_CLOSE_2025) < 5            # two READ* sources agree within $5
assert abs(GOLD_SPOT_2026_2200UTC - GOLD_SPOT_CLOSE_2026) < 1          # close value stable at the 17:00 ET close
assert 0.82 < spot_share_left < 0.83
assert round(below_record) == -36                                       # matches Reuters' "about 36% below"

# Fed path: two quarter-point hikes, 3.50-3.75 -> 4.00-4.25
assert FFR_AFTER_SEP_16_2026 == (FFR_END_2025[0] + HIKE_STEP, FFR_END_2025[1] + HIKE_STEP)
assert FFR_AFTER_DEC_9_2026 == (FFR_AFTER_SEP_16_2026[0] + HIKE_STEP, FFR_AFTER_SEP_16_2026[1] + HIKE_STEP)
assert abs(ffr_rise_pp - HIKES_2026 * HIKE_STEP) < 1e-9 and abs(ffr_rise_pp - 0.50) < 1e-9
assert UST10_LATEST_2026 > 5.0 and abs(ust10_rise_pp - 0.88) < 1e-9
assert round(usd_broad_change, 1) == 4.7
assert round(usd_vs_eur_change, 1) == 9.6
assert abs(mortgage_rise_pp - 1.10) < 1e-9

# "Worst year since 2013" on the PM series: 2026 is the worst year after 2013, and 2013 was worse.
after_2013 = {y: c for y, c in pm_change.items() if 2014 <= y <= 2025}
assert min(after_2013.values()) > pm_2026, (min(after_2013.values()), pm_2026)   # worst of 2014-2025 is 2015, -12.11%
assert round(pm_change[2015], 2) == -12.11
assert pm_change[2013] < pm_2026 and round(pm_change[2013], 2) == -27.33
assert round(pm_2026, 2) == -18.65 and round(pm_2025, 2) == 67.41
# ...and on the spot measure too: -17.16% is also worse than every 2014-2025 PM-series year (best check available here)
assert spot_change_2026 < min(after_2013.values())
assert round(pm_from_peak, 2) == -34.26
assert round(pm_inr_2026, 2) == -15.08 and pm_inr_2026 > pm_2026       # smaller fall in rupees (weaker rupee)
# rupee cross-check: PM INR / PM USD gives the rupee rate WGC used; near FRED's H.10 rates
assert abs(PM_INR_2025[1] / PM_YEAR_END[2025][1] - USDINR_END_2025) < 0.2
assert abs(PM_INR_2026[1] / PM_YEAR_END[2026][1] - USDINR_LATEST) < 1.5

# ----------------------------------------------------------------------------------------------------------------------------
# DATES: "as of" labels exactly as they should appear on screen
# ----------------------------------------------------------------------------------------------------------------------------
DATES = {
    "gold_spot_2025": "$4,318 · spot gold, 31 Dec 2025 close",
    "gold_spot_2026": "$3,577 · spot gold, 31 Dec 2026 close",
    "gold_change":    "-17% in 2026 · spot gold in US dollars, 31 Dec 2025 to 31 Dec 2026 closes",
    "worst_since":    "Worst calendar year since 2013 · World Gold Council daily (London PM) prices",
    "gold_rupee":     "About -15% in rupees · WGC London PM price in INR, 30 Dec 2025 to 30 Dec 2026 (before Indian duty and GST)",
    "fed_rate":       "Fed target 4.00-4.25% · raised 16 Sep and 9 Dec 2026",
    "ust10":          "10-year US Treasury 5.06% · 30 Dec 2026 (4.18% on 31 Dec 2025)",
    "dollar":         "US dollar +4.7% · Fed broad dollar index, 31 Dec 2025 to 24 Dec 2026",
    "mortgage":       "US 30-year mortgage 7.25% · Freddie Mac, 31 Dec 2026 (6.15% a year earlier)",
    "fed_minutes":    "Fed minutes of 8-9 Dec 2026 meeting · released 30 Dec 2026",
}

# Draft narration (copied from the sources file) - word count check for the 90-125 word rule
NARRATION = [
    "Gold just had its worst year since 2013.",
    "In 2026, an ounce fell about 17 percent, from roughly 4,318 dollars to 3,577.",
    "Many expected the opposite in such a tense year.",
    "The main reason: interest rates. The US Federal Reserve raised rates twice, to 4 to 4.25 percent.",
    "Gold pays no interest. When a safe US government bond pays about 5 percent, holding gold means giving that up.",
    "A stronger dollar added to the pressure.",
    "For buyers, gold coins and jewellery cost less than a year ago.",
    "But higher rates cut both ways: savings can earn more, and loans cost more.",
    "And Fed minutes out this week show almost all officials judged more rate rises likely to be appropriate.",
]
NARRATION_WORDS = sum(len(line.split()) for line in NARRATION)
assert 7 <= len(NARRATION) <= 10 and 90 <= NARRATION_WORDS <= 125, NARRATION_WORDS

TIME_SENSITIVE = (
    "Year-end figures are FINAL and will not change. Gold trades again on Fri 2 Jan 2027, so 'today's' gold price WILL differ from "
    "$3,577 by airing (Sun 3 Jan 17:00 UTC; the next session after Friday opens Sun 23:00 UTC, after airing). Say 'in 2026' and "
    "'31 Dec close', never 'now' or 'today'. FRED's 10-year yield for 31 Dec 2026 and the H.10 dollar/rupee rates for 25-31 Dec "
    "were not yet published when read; the labels above use the latest values read. Next FOMC decision: 27 Jan 2027 (after airing)."
)

if __name__ == "__main__":
    print("192_news_gold_worst_year - research summary (read 1 Jan 2027 UTC)")
    print(f"  Spot gold: ${GOLD_SPOT_CLOSE_2025:,.2f} (31 Dec 2025 close) -> ${GOLD_SPOT_CLOSE_2026:,.2f} (31 Dec 2026 close)")
    print(f"  2026 change: {spot_change_2026:.2f}% (display -17%), drop ${spot_drop_usd:,.2f}/oz, {spot_share_left:.1%} of the bar left")
    print(f"  PM series: 2026 {pm_2026:+.2f}%, 2025 {pm_2025:+.2f}%, worst 2014-2025 = 2015 {pm_change[2015]:+.2f}%, 2013 {pm_change[2013]:+.2f}%")
    print(f"  In rupees (PM, 30 Dec-30 Dec): {pm_inr_2026:+.2f}%   below Jan record (Reuters spot): {below_record:.1f}%")
    print(f"  Fed: {FFR_END_2025[0]:.2f}-{FFR_END_2025[1]:.2f}% -> {FFR_AFTER_DEC_9_2026[0]:.2f}-{FFR_AFTER_DEC_9_2026[1]:.2f}% (+{ffr_rise_pp:.2f} pp, {HIKES_2026} hikes)")
    print(f"  10y Treasury {UST10_END_2025:.2f}% -> {UST10_LATEST_2026:.2f}%; broad dollar {usd_broad_change:+.1f}%; $ vs euro {usd_vs_eur_change:+.1f}%")
    print(f"  US 30y mortgage {MORTGAGE30_END_2025:.2f}% -> {MORTGAGE30_LATEST:.2f}% (+{mortgage_rise_pp:.2f} pp)")
    print(f"  Narration: {len(NARRATION)} lines, {NARRATION_WORDS} words")
    print(f"  NOT CONFIRMED items left out: {len(NOT_CONFIRMED)}")
    print("  All asserts passed.")
