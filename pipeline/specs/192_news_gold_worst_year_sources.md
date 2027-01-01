# 192_news_gold_worst_year: sources (researched Fri 1 Jan 2027, UTC)

Fact base: `pipeline/specs/192_news_gold_worst_year_research.py`. Run it to print every key number. All asserts pass.

Tags:
- **READ**: I opened it today and read the full text or the raw data file.
- **READ\***: I read it through a page-reading tool. That tool returns quotes and a summary, not the raw page.
- **SNIPPET**: I saw it only as a search-result snippet. A snippet is never the only support for an on-screen number.

**The story.** Gold had its worst calendar year since 2013. Spot gold fell about **17%** in US dollars in 2026:
- 31 Dec 2025 close: **$4,318**
- 31 Dec 2026 close: **$3,577** (Thursday 31 Dec was 2026's last trading day)

Reporters give the same main reasons: interest rates and the dollar. The US Federal Reserve **raised** rates twice in 2026, on 16 Sep and
9 Dec, to **4.00-4.25%**. Safe US government bonds ended the year paying about 5%, and gold pays nothing. The dollar also strengthened.
The story was still moving this week. The Fed's December minutes came out on **30 Dec 2026** and say "almost all participants judged
that further increases ... would likely be appropriate."

The year-end numbers are final. On airing, say "in 2026" and "31 Dec close", never "now" or "today".

## Primary sources (READ)

1. **World Gold Council, Goldhub "Gold prices" page.** https://www.gold.org/goldhub/data/gold-prices
   - Data read through the page's own chart request: `https://fsapi.gold.org/api/goldprice/v11/chart/price/{usd|inr}/oz/{from_ms},{to_ms}`.
   - Read 1 Jan 2027. READ (raw JSON). The page text itself was READ\*.
   - The Dec 2026 window is stamped "asOfDate":"2027-01-01 23:00:00".
   - **Supports:**
     - The 2026 spot close: $3,578.04 at 22:00 UTC on 31 Dec (17:00 ET). After that, $3,576.94, then $3,577.05, then $3,577.17,
       which stays unchanged through 1 Jan 2027 (markets were closed).
     - The daily (London PM-time) series used for the "worst since 2013" ranking. The last value of each year, 2011-2026, is in the
       .py file. Ranking: 2013 -27.33%; the worst year of 2014-2025 was 2015 at -12.11%; 2026 is -18.65%; 2025 is +67.41%.
     - The 2026 daily peak: $5,405.00 on 29 Jan 2026.
     - The INR series: -15.08% in rupees, 30 Dec 2025 to 30 Dec 2026.
   - **Limits:**
     - The page says historical LBMA Gold Price data was removed from the site on 18 March 2025. It does not name the source of the
       current series.
     - The daily values match the London PM time. For example, 30 Dec 2026 is 3,553.15, against WGC's own 15:00 UTC spot of 3,553.59.
       The 2011-2013 year-end values match the known PM fixes ($1,531.00, $1,657.50, $1,204.50).
     - I could not check this against LBMA itself: prices.lbma.org.uk refused automated reading (HTTP 403).
2. **Federal Reserve, FOMC statement, 16 Sep 2026.** https://www.federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm. READ.
   - "The Committee decided to raise the target range for the federal funds rate by 1/4 percentage point to 3-3/4 to 4 percent" (vote 12-0).
3. **Federal Reserve, FOMC statement, 9 Dec 2026.** https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm. READ.
   - "...raise the target range ... by 1/4 percentage point to 4 to 4-1/4 percent" (12-0).
   - "Inflation remains elevated."
4. **Federal Reserve, other FOMC statements of 2026.** 28 Jan, 18 Mar, 29 Apr, 17 Jun, 29 Jul and 28 Oct (monetary2026MMDDa.htm). READ.
   - The rate was held at 3-1/2 to 3-3/4 percent until September. 28 Oct held at 3-3/4 to 4.
   - 29 Jul: inflation is "in part reflecting supply shocks that have driven price increases in certain sectors, including energy."
5. **Federal Reserve, Minutes of the FOMC, December 8-9, 2026. Released 30 Dec 2026.** https://www.federalreserve.gov/monetarypolicy/fomcminutes20261209.htm. READ in full.
   - The release date is from the FOMC calendar ("Released December 30, 2026").
   - "almost all participants judged that further increases in the target range for the federal funds rate would likely be
     appropriate under their baseline outlooks."
   - "the U.S. dollar appreciated" (intermeeting).
   - "Most participants assessed that high energy prices continued to contribute to inflation."
6. **Federal Reserve, FOMC calendar.** https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm. READ.
   - The next meeting is 26-27 Jan 2027, after airing.
7. **FRED (St. Louis Fed), CSV downloads.** `https://fred.stlouisfed.org/graph/fredgraph.csv?id=<SERIES>`. Read 1 Jan 2027. READ (raw data).
   - **Fed target range** (DFEDTARL/DFEDTARU): 3.50-3.75% on 31 Dec 2025; 4.00-4.25% on 31 Dec 2026.
   - **10-year Treasury yield** (DGS10): 4.18% on 31 Dec 2025; 5.06% on 30 Dec 2026. The 31 Dec 2026 value was not posted yet.
   - **Broad dollar index** (DTWEXBGS, Fed H.10): 119.7456 on 31 Dec 2025; 125.3748 on 24 Dec 2026 (the latest weekly value), so +4.7%.
   - **US$ per euro** (DEXUSEU): 1.1736, then 1.0711.
   - **Rupees per US$** (DEXINUS): 89.84, then 92.84 (24 Dec 2026).
   - **US 30-year mortgage rate** (MORTGAGE30US, Freddie Mac PMMS): 6.15% on 31 Dec 2025; 7.25% on 31 Dec 2026, published Thursday 31 Dec.
   - Runner-up check: Nasdaq 24,493.17 and Dow 49,520.78 on 31 Dec 2026. The S&P 500 was posted only to 30 Dec (7,331.44).

## Reputable news (READ\*)

8. **Reuters, "Gold heads for worst year since 2013 as rate hikes dim its shine".** Via Emirates 24|7, 31 Dec 2026, 09:20 UAE.
   https://www.emirates247.com/business/gold-heads-for-worst-year-since-2013-as-rate-hikes-dim-its-shine/9408. READ\*.
   - Spot gold was $3,570.99 at 0328 GMT on 31 Dec. Gold "lost 17% so far this year": the biggest annual decline since 2013.
   - Gold was about 36% below January's record of $5,594.82.
   - The Fed raised rates twice, to 4.00%-4.25%. The minutes point to further hikes in 2027.
   - The dollar was at a 22-month high.
   - Tim Waterer (KCM Trade): gold "became collateral damage of the US-Iran war."
9. **ABC News (Good Morning America), Max Zahn, "Gold prices have fallen 17% this year. Here's why."** 29 Dec 2026, 5:17 PM.
   https://goodmorningamerica.com/news/story/gold-prices-plunged-17-year-139232405. READ\*.
   - Gold was down 17% for the year, at $3,569.
   - The reasons given are profit-taking and rising interest rates. Campbell Harvey (Duke): "the opportunity cost of holding gold
     increases because gold doesn't pay interest."
   - UBS: gold "traded more like a risk asset."
10. **Bloomberg via Fortune, "Gold and silver stumble at the end of best year since the 1970s".** 31 Dec 2025, 3:13 PM ET.
    https://fortune.com/2025/12/31/gold-and-silver-stumble-at-the-end-of-best-year-since-the-1970s/. READ\*.
    - $4,322.04 at 12:28 pm New York. Spot "hovered around $4,320".
    - The same story ran on The Star, 2 Jan 2026. READ\*.
11. **TexMetals, "Precious Metals Market Update 12-31-2025".** 31 Dec 2025.
    https://texmetals.com/all-news/precious-metals-market-update-12-31-2025. READ\*.
    - Spot gold "$4,318.11", "-0.47%".
    - TexMetals is a bullion dealer. I used its figure as the exact 2025 close only because Bloomberg's "around $4,320" agrees within $4.
    - If the builder prefers, show "about $4,320" instead.
12. **StockTwits via Yahoo Finance.** 30 Dec 2026. READ\*. Background only:
    - Fed hikes in September and December.
    - Gold's March fall, which the World Gold Council linked to ETF outflows.
13. **Reuters factbox via KELO, "S&P 500 advances for 2026 despite losses in final four months".** 31 Dec 2026, 5:42 PM. READ\*.
    Runner-up only.
    - S&P 500 +6.14%, Nasdaq +5.38%, Dow +3.03% for 2026.
    - All four of September-December were losing months for the S&P 500, its first four-month losing streak since 2011.
14. **Trading Economics gold news stream.** Dated 31 Dec 2026. READ\*. Cross-check only:
    - "nearly 17.5%", "steepest annual decline since 2013".
    - Its own dates and record figures are inconsistent, so nothing was taken from it.

**Seen only as snippets (not relied on):**
- Reuters close "$3,577.76" and "17.2%"
- WSJ "$740.90", "biggest dollar drop on record"
- Odaily "4,318.65" and GoldSilver.com "$4,318.175" (2025 close)
- Silver -39% to -44%, "worst since 1981"
- Brent +48% and WTI +41% in 2026 (The National, Bernama, Energynow)

**Refused automated reading (HTTP 403/451/503):** LBMA prices, CNN, FXStreet, SCMP, BabyPips, Mining.com, Nasdaq.com, GoldSilver.com,
the SPDR Gold Trust archive, and MarketScreener (served empty pages).

## Runners-up, and why gold won

- **Oil, Brent +48% in 2026** (biggest gain since 2021; 31 Dec settle $90.33 after +7% on the day).
  - It is big and affects fuel prices. But the driver is the Iran war, and the last-day jump came on reports of possible new strikes.
    The brief asks us to avoid war and rumour framing.
  - I saw it only in snippets; EIA/FRED daily data ends 29 Dec.
  - The price could swing hard on Fri 2 Jan.
- **US stocks: S&P 500 +6.14%, fourth straight annual gain**, despite four losing months in a row.
  - It is a modest, less surprising result. The S&P close for 31 Dec was not yet on FRED.
  - It is close to the channel's recent S&P Shorts (072/119).
- **Fed minutes of 30 Dec: more hikes likely in 2027.** This is important but abstract on its own. It is used here as the "why" and
  as this week's news hook.
- **US 30-year mortgage 7.25%** (31 Dec). It is US-only. It is used as the "what it means" line.
- **New 1 Jan 2027 rules** (US Roth catch-up, state leave laws). They are scattered, local and hard to explain in 40 seconds.
- **Not repeated:** 131 (US-China tariff truce). Gold's last video was 040 (Dec 2026), "Why Gold Rises When the World Is Scared (It
  Pays $0)". This news Short is the natural follow-up: 040 said "higher real rates make it less attractive", and 2026 showed that.

**Why gold won:**
- It is a clear, verified, final number.
- It has a real curiosity gap: a tense, high-inflation year, and the safe-haven metal still had its worst year in 13 years.
- There is a calm "why" that teaches something: gold pays no interest, so when rates rise, it loses appeal.
- It matters to a global and Indian audience.
- It links to 040.

## Honesty notes (say alongside the number)

- **"17%" is spot gold, in US dollars, from the 31 Dec 2025 close to the 31 Dec 2026 close.**
  - Other measures give 17-19%. For example, the London PM-time series gives -18.65% (30 Dec to 30 Dec).
  - Say "about 17%". Do not mix the two series on one screen.
- **"Worst year since 2013":** 2013 was worse (about -27% to -28%). Do not say "worst ever" or "biggest dollar drop ever". The
  dollar-drop record was not checked.
- **Rupees:** in rupees the fall was smaller, about 15%, because the rupee weakened. This is the international price converted to
  rupees, on the PM series, 30 Dec to 30 Dec. It is before Indian import duty and GST. Retail prices in India were not checked.
- **"Stronger dollar":** the Fed broad index rose 4.7% from 31 Dec 2025 to 24 Dec 2026, the latest weekly value. Against the euro
  the dollar rose about 9.6%.
- **"Safe bonds pay about 5%":** this is the 10-year US Treasury yield, 5.06% on 30 Dec 2026. It is a nominal rate, before
  inflation and tax.
- **Fed rate:** it is a target range, 4.00-4.25%. Both 2026 moves were hikes of 0.25 points (16 Sep and 9 Dec).
- **Minutes:** quote them as "almost all participants judged that further increases ... would likely be appropriate". That is a
  judgement, not a promise. The next decision is 27 Jan 2027.
- **Causes:** rates and the dollar are what reporters and analysts cite. Profit-taking after 2025's jump is another cited reason.
  No single cause is proven. Say "the main reasons reported".
- **No forecasts.** Past prices don't predict future ones. No buy/sell. Put "Not financial advice" on screen only.
- **Airing:** gold trades on Fri 2 Jan 2027, so the live price on Sunday will differ from $3,577. Use "31 Dec close" labels.
- **The Iran war:** mention it, if at all, as context ("a tense year"). Keep the war out of the title. Attribute any analyst line.

---

## Draft Short plan

**Title (52 characters):** `Why Did Gold Fall 17% in 2026? Worst Year Since 2013`
- Alternative (52): `Why Did Gold Fall in 2026? Its Worst Year Since 2013`
- The curiosity gap is "why would the safe haven fall in a tense year?". The video pays it off with rates, zero interest and the dollar.

**Hook number for frame 0:** **-17%**, stamped on a gold bar, with "2026" and the small label "spot gold, US$".

**Draft narration (9 lines, 119 words):**
1. Gold just had its worst year since 2013.
2. In 2026, an ounce fell about 17 percent, from roughly 4,318 dollars to 3,577.
3. Many expected the opposite in such a tense year.
4. The main reason: interest rates. The US Federal Reserve raised rates twice, to 4 to 4.25 percent.
5. Gold pays no interest. When a safe US government bond pays about 5 percent, holding gold means giving that up.
6. A stronger dollar added to the pressure.
7. For buyers, gold coins and jewellery cost less than a year ago.
8. But higher rates cut both ways: savings can earn more, and loans cost more.
9. And Fed minutes out this week show almost all officials judged more rate rises likely to be appropriate.

On-screen support (not spoken):
- For line 7: "In rupees: about -15% (before duty & GST)".
- For line 8: "US 30-yr mortgage 7.25%, up from 6.15% (Freddie Mac, 31 Dec)".
- End card: "Past prices don't predict future ones · Not financial advice".

**The one number at true scale:** one ounce's price as a single gold bar, with length in proportion to dollars.
- It starts at $4,318 (31 Dec 2025 close).
- A wire cutter then takes off the last 17.2%, the $741 slice. The bar left is 82.8% as long, at $3,577.
- Draw both from a visible zero line so the cut is honest. Tick marks every $1,000.
- Optional second beat: a beam balance. One side is gold, labelled "pays 0%". The other is a US Treasury note, labelled "pays
  5.06%". It tips toward the note.

**Look ideas** (each is different from every entry in `looks_used.txt` and from 131's night container terminal):
1. **THE ASSAY BENCH AT DAWN.**
   - A refinery assay lab from above in cool north light: white soapstone bench, fire-clay crucibles, bone-ash cupels, tongs.
   - A precision beam balance sits under a glass case. Pencilled assay slips carry the numbers.
   - The true-scale bar lies on a steel ruler. Accent colour: oxide red.
   - It is not a jeweller's showcase (154) or gold pans (164).
2. **THE WEIGHTS-AND-MEASURES GALLERY AT NIGHT.**
   - A marble museum hall straight on, with one large brass beam balance under a single spotlight.
   - Engraved brass plaques hold the figures. A velvet rope and museum labels add detail.
   - Gold sits on one pan and a Treasury note on the other, and the balance tips as the rate rises. Accent colour: verdigris green.
3. **THE FROZEN CANAL AT DUSK.**
   - A long frozen canal from above, with amber street lamps.
   - The year's gold price is carved into the ice as a skate track. It climbs to the January peak, then glides down to the 31 Dec
     mark. Frost-white lettering.
   - It is outdoors, so it is distinct from the walk-in freezer (128) and the pool (152).

**Photos** (CC BY / CC BY-SA / CC0 / PD only). From `assets/photos/` (each has a .json credit):
- `gold_bars_stack.jpg`: "Gold Bars - City Museum of Melbourne", Brian Giesen, CC BY 2.0. Already used in 040.
- `bank_of_canada_gold_vault.jpg`: Bank of Canada gold vault delivery, BiblioArchives / LibraryArchives, CC BY 2.0.
- `federal_reserve_eccles_building.jpg`: "The Fed", pedrik, CC BY 2.0. Also `federal_reserve_building.jpg` (Ken_Mayer) and
  `federal_reserve_building_blue_sky.jpg` (ikarusmedia), both CC BY 2.0.
- `us_treasury_building.jpg` (Supermac1961, CC BY 2.0, used in 131) for the bond line, or `ny_fed_cornerstone.jpg` (epicharmus, CC BY 2.0).
- New ideas to search and verify the licence of on Wikimedia Commons: a gold bullion bar with assay stamp, an Indian gold jewellery
  shop window, and a US Treasury note or bond certificate. Each must be CC BY, CC BY-SA, CC0 or PD, and needs a .json credit before use.
