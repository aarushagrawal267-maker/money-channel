"""143_nikkei_34_years: every figure the film may say or show (NEW topic, new research, verified 26 Dec 2026).

THE STORY: On 29 Dec 1989, the last trading day of the year and the height of Japan's asset bubble, the Nikkei 225
closed at a record 38,915.87. The bubble burst; by 10 Mar 2009 the index had closed as low as 7,054.98 (its post-bubble
low, about 82 % below the record). It did not close above the 1989 record again until 22 Feb 2024 (39,098.68): more
than 34 years later. The companies kept earning: at the 1989 peak, Nikkei companies' price-to-earnings ratio was about
60; in Feb 2024, with the index near the same level, about 16 (Reuters). Lesson (the film's own reading, not a sourced
fact): the price you pay matters; spreading money across countries and over time avoids buying everything at one peak.

SOURCES (each opened 26 Dec 2026; curl, HTTP 200, text read from the page, unless noted):
  R1. Reuters, "Nikkei rockets to all-time peak as Nvidia optimism drives chips rally" (22 Feb 2024 Tokyo; Yahoo Finance
      shows "Updated 21 February 2024"): https://sg.finance.yahoo.com/news/nikkei-soars-past-time-closing-015731144.html
      - "The Nikkei closed up 2.19% at 39,098.68, having earlier risen to a high of 39,156.97, topping the previous
        all-time closing and intraday highs set on Dec. 29, 1989, at the peak of the nation's bubble economy. The
        previous intraday high for the index was 38,957.44 and closing high was 38,915.87."
  J1. The Japan Times (Kazuaki Nagata), "Nikkei tops late '80s peak, but is a bubble forming?", 22 Feb 2024 (the lead):
      https://www.japantimes.co.jp/business/2024/02/22/markets/japan-stocks-hits-record-high/
      - "surpassing 1989's 38,915.87. The index closed at 39,098.68, up by 836.52 points from the previous day."
  N1. Nippon.com (Japan Data), "Nikkei Index Sets First Record High Since 1989", 6 Mar 2024:
      https://www.nippon.com/en/japan-data/h01927/nikkei-index-sets-first-record-high-since-1989.html
      - "closed at 39,098.68 on February 22 ... It took 34 years and 2 months to surpass its former all-time high of
        38,915.87 recorded on December 29, 1989, the last trading day of that year."
      - "Following the collapse of an asset bubble ... caused the Nikkei index to fall to 7,054.98 in March 2009, its
        low point in the post-bubble period."
  I1. The Irish Times (Reuters), "Nikkei dips 0.4 % to fresh 26-year closing low", 10 Mar 2009:
      https://www.irishtimes.com/news/nikkei-dips-0-4-to-fresh-26-year-closing-low-1.837366
      - "The benchmark Nikkei shed 31.05 points in light trade to 7,054.98, a new 26-year closing low"
      (also RNZ, "Nikkei stock index drops to new low", 10 Mar 2009: https://www.rnz.co.nz/news/business/40848/nikkei-stock-index-drops-to-new-low)
  R2. Reuters (Rocky Swift), "FACTBOX-Japan's Nikkei then and now, as shares near '89 record", 21 Feb 2024 (Investing.com
      timestamp; curl got HTTP 403, read with WebFetch):
      https://www.investing.com/news/stock-market-news/factboxjapans-nikkei-then-and-now-as-shares-near-89-record-3310556
      - "The price-to-earnings ratio, a popular valuation measure, for Nikkei companies rose to about 60 during the
        previous peak, whereas now it is about 16."
      (Search results show other outlets giving a higher 1989 figure by other measures; those pages were not opened
      and no such figure is used: the film says "about 60", Reuters' figure.)
  D1. Daily closes, 6 Jan 1986 - 22 Feb 2024 (data/nikkei225_daily.csv): index data (c) Nikkei Inc., downloaded 26 Dec
      2026 from Yahoo Finance's chart service (^N225). Used to DRAW the chart line only. The official source
      (indexes.nikkei.co.jp) answers this machine with a Cloudflare challenge (HTTP 403). Checked below: the series'
      highest close up to 1990 is 38,915.87 on 1989-12-29; its first close above that is 39,098.68 on 2024-02-22; its
      lowest close in between is 7,054.98 on 2009-03-10 (R1, J1, N1, I1 agree).

Every number shown or spoken is a constant here with its source; anything computed is asserted. The *_TXT strings are
exactly what goes on screen, pinned to the constants. Importing this module re-runs every check.

The film's world is THE HANGING SCROLL: a long washi hanging scroll in a dark clay-walled alcove at night, painted in
sumi ink with vermilion seals and gold leaf. TRUE SCALE: the scroll's length is time, 1 year = YEAR_PX world px, so the
34 years below the record are 34 x YEAR_PX of scroll the camera travels down; the price-to-earnings ratios are drawn as
60 and 16 ink squares (1 square = 1 year's profit).
"""
import csv
import pathlib
from datetime import date

ACCESSED = date(2026, 12, 26)
HERE = pathlib.Path(__file__).resolve().parent

# ------------------------------------------------------------------ the record and the wait (R1, J1, N1)
RECORD_1989 = 38_915.87                  # R1 "closing high was 38,915.87"; J1 "1989's 38,915.87"; N1
RECORD_1989_DATE = date(1989, 12, 29)    # R1 "set on Dec. 29, 1989"; N1 "December 29, 1989, the last trading day"
RECORD_2024 = 39_098.68                  # R1 "The Nikkei closed up 2.19% at 39,098.68"; J1; N1
RECORD_2024_DATE = date(2024, 2, 22)     # J1 (dated 22 Feb 2024, "Thursday"); N1 "on February 22"
INTRADAY_1989 = 38_957.44                # R1 "previous intraday high ... 38,957.44" (not shown; for the notes)

# ------------------------------------------------------------------ the fall (N1, I1)
LOW_2009 = 7_054.98                      # N1 "fall to 7,054.98 in March 2009, its low point in the post-bubble period"
LOW_2009_DATE = date(2009, 3, 10)        # I1 (Reuters, 10 Mar 2009) "to 7,054.98, a new 26-year closing low"; RNZ 10 Mar 2009

# ------------------------------------------------------------------ the price (R2)
PE_1989 = 60                             # R2 "about 60 during the previous peak" (spoken "about sixty")
PE_2024 = 16                             # R2 "whereas now it is about 16" (Feb 2024; spoken "about sixteen")

# ------------------------------------------------------------------ the broader index (description only, not shown)
TOPIX_RECORD_DATE = date(2024, 7, 4)     # J2 The Japan Times, "Japan's main stock indexes close at record highs",
TOPIX_CLOSE_2024 = 2_898.47              # 4 Jul 2024: "ended the day 0.92% higher, at 2,898.47 to exceed the December
                                         # 1989 record" https://www.japantimes.co.jp/business/2024/07/04/markets/japan-topix-record-high/

# ------------------------------------------------------------------ checks and computed figures
assert RECORD_2024 > RECORD_1989 > LOW_2009
assert RECORD_1989_DATE.weekday() == 4 and RECORD_2024_DATE.weekday() == 3   # Friday / Thursday ("Thursday", R1, J1)
# complete years between the two closes: 34 (34 years, 1 month and 24 days; N1 rounds it to "34 years and 2 months")
YEARS = RECORD_2024_DATE.year - RECORD_1989_DATE.year - (
    (RECORD_2024_DATE.month, RECORD_2024_DATE.day) < (RECORD_1989_DATE.month, RECORD_1989_DATE.day))
assert YEARS == 34
DAYS = (RECORD_2024_DATE - RECORD_1989_DATE).days
assert DAYS == 12_473 and 34 * 365.25 < DAYS < 35 * 365.25
DROP_PCT = (1 - LOW_2009 / RECORD_1989) * 100                          # 81.87 %: "over 80 %", shown as -82%
assert 81.8 < DROP_PCT < 81.9 and round(DROP_PCT) == 82 and DROP_PCT > 80
assert round(RECORD_2024 - 38_262.16, 2) == 836.52                     # J1 "up by 836.52 points" (prev close, D1)

# ------------------------------------------------------------------ the chart data (D1)
CSV = HERE / "data" / "nikkei225_daily.csv"


def load_daily():
    """[(date, close)] from data/nikkei225_daily.csv (comment lines start with #)."""
    rows = []
    with open(CSV) as f:
        for r in csv.reader(line for line in f if not line.startswith("#")):
            if r[0] == "date":
                continue
            y, m, d = map(int, r[0].split("-"))
            rows.append((date(y, m, d), float(r[1])))
    return rows


DAILY = load_daily()
_peak = max((r for r in DAILY if r[0].year <= 1990), key=lambda r: r[1])
assert _peak == (RECORD_1989_DATE, RECORD_1989), _peak
_after = [r for r in DAILY if r[0] > RECORD_1989_DATE]
assert [r for r in _after if r[1] > RECORD_1989][0] == (RECORD_2024_DATE, RECORD_2024)
assert all(r[1] <= RECORD_1989 for r in _after[:-1])                    # every close in between was below the record
assert min(_after, key=lambda r: r[1]) == (LOW_2009_DATE, LOW_2009)
assert DAILY[-1] == (RECORD_2024_DATE, RECORD_2024)
FEB21_2024 = [r for r in DAILY if r[0] == date(2024, 2, 21)][0][1]     # 38,262.16: "now" in R2 (published 21 Feb)
assert FEB21_2024 == 38_262.16 and 0.97 < FEB21_2024 / RECORD_1989 < 1.0   # "near the same level" (98 %)
# earnings behind the index (price / P/E), for the notes only: ~649 points in 1989, ~2,391 in Feb 2024 (~3.7x)
EARN_RATIO = (FEB21_2024 / PE_2024) / (RECORD_1989 / PE_1989)
assert 3.6 < EARN_RATIO < 3.8                                          # "the companies kept earning"

# ------------------------------------------------------------------ the film's own units (drawn, not sourced)
YEAR_PX = 400.0                                                        # 1 year of scroll = 400 world px
SQUARES_1989, SQUARES_2024 = PE_1989, PE_2024                          # 1 ink square = 1 year's profit
assert (SQUARES_1989, SQUARES_2024) == (60, 16)
AXIS_MAX = 40_000                                                      # the chart's value axis: 0 .. 40,000 points
assert AXIS_MAX > RECORD_2024

# ------------------------------------------------------------------ what goes on screen
YEARS_TXT = f"{YEARS} YEARS"                                           # "34 YEARS"
YEARS_N_TXT = str(YEARS)                                               # "34"
RECORD_1989_TXT = "38,915.87"
assert RECORD_1989_TXT == f"{RECORD_1989:,.2f}"
RECORD_2024_TXT = "39,098.68"
assert RECORD_2024_TXT == f"{RECORD_2024:,.2f}"
LOW_2009_TXT = "7,054.98"
assert LOW_2009_TXT == f"{LOW_2009:,.2f}"
DROP_TXT = "\u221282%"                                                 # "−82%"
assert DROP_TXT == f"\u2212{round(DROP_PCT)}%"
MON = "JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split()


def dtxt(d):
    return f"{MON[d.month - 1]} {d.day}, {d.year}"


DATE_1989_TXT = dtxt(RECORD_1989_DATE)                                 # "DEC 29, 1989"
DATE_2024_TXT = dtxt(RECORD_2024_DATE)                                 # "FEB 22, 2024"
DATE_2009_TXT = dtxt(LOW_2009_DATE)                                    # "MAR 10, 2009"
assert (DATE_1989_TXT, DATE_2024_TXT, DATE_2009_TXT) == ("DEC 29, 1989", "FEB 22, 2024", "MAR 10, 2009")
PE_1989_TXT = f"ABOUT {PE_1989}\u00d7"                                 # "ABOUT 60×"
PE_2024_TXT = f"ABOUT {PE_2024}\u00d7"                                 # "ABOUT 16×"
SPAN_TXT = f"{RECORD_1989_DATE.year} \u2192 {RECORD_2024_DATE.year}"   # "1989 → 2024"
AXIS_TXT = ["10,000", "20,000", "30,000"]
assert AXIS_TXT == [f"{v:,}" for v in (10_000, 20_000, 30_000)]

SOURCES_TXT = "SOURCES: REUTERS \u00b7 THE JAPAN TIMES \u00b7 NIPPON.COM \u00b7 SEE DESCRIPTION"
DISCLAIMER_TXT = "INDEX POINTS \u00b7 EDUCATION ONLY \u00b7 NOT FINANCIAL ADVICE"

if __name__ == "__main__":
    print("years", YEARS, "days", DAYS, "drop", round(DROP_PCT, 2), "earn ratio", round(EARN_RATIO, 2),
          "daily rows", len(DAILY))
