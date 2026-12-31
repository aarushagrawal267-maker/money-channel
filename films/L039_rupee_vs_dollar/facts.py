r"""L039_rupee_vs_dollar: the film's facts. Every on-screen and spoken number of the film is computed (or copied) HERE.

    WHY DOES THE RUPEE KEEP FALLING? AND IS A WEAKER RUPEE BAD?   (long film, 1920x1080, airs Wed 3 Feb 2027, 23:30 IST)

Layout of this file (python3 films/L039_rupee_vs_dollar/facts.py re-runs every assert):
  1. this header;
  2. the research file's docstring, VERBATIM (every source tag: [RBI-FAQ-1945-71], [RBI-CHRON], [FBIL], ...);
  3. THE MODEL BLOCK: pipeline/specs/L039_rupee_vs_dollar_research.py lines 250-815, VERBATIM (constants, source
     comments, derived values, TRUE_SCALE, every assert, TITLE_IDEA / TITLE_ALTERNATES, TIME_SENSITIVE, LEFT_OUT, CARE,
     STORY, PHOTOS). LATER STAGES NEVER CHANGE IT;
  4. the stage-1 FILM BLOCK: formatters, honesty labels, dated source labels, THE UNIT, every on-screen string of chapter 1,
     the voice's figures for chapters II-VI and the finale (asserted now), the chapter plates (CHAPTERS) and payoffs (PAYOFF);
  5. later stages add their own blocks ABOVE the "later stages" line at the end (insert_block39_sN.py; never re-run
     assemble_facts39.py once a later block exists).

CARE (short form; STATE.md has the full rules): no politics ("the government", "the RBI", with dates; no minister, party or
Prime Minister); no forecasts and no advice (never where the rupee "will" go; "For education only. Not financial advice. Not a
forecast."); every "today" figure carries its date and source; name the source type of each rate (RBI fiscal-year averages
1945-64, World Bank (IMF) calendar averages, New York rates for 1991 / 1993 days, RBI reference rate 2000-2018, FBIL since
July 2018) and never mix them on one label; say "fall" one way per sentence; the inflation gap honestly (1993-2025: 3.3% a
year vs a 3.9% gap, COMPUTED, close not exact); weaker is not worse, but show the costs; 1991 exactly as the documents word
it; reserves honestly ("the RBI used part of its reserves"; 1991 vs now on the same measure); causes only where sourced
(1991, 2013, 2026); winners / losers arithmetic is "on paper" and COMPUTED; coins, not notes (drawn coins are generic).
THE 2026 LOW: Rs 96.8441 on 20 May 2026 is FBIL's weakest REFERENCE rate of 2026 up to 23 Dec, not the all-time intraday
record: never "record low" or "all-time low"; on screen LOW_2026_LABEL; in the voice "about ninety-seven rupees at its
weakest, in May 2026".

======================================== THE RESEARCH FILE'S DOCSTRING (VERBATIM) ====================================
Research for long film L039_rupee_vs_dollar (7-9 min, airs Wed 3 Feb 2027, 23:30 IST). Fact base only: no script.

New topic: why the Indian rupee keeps falling against the US dollar, explained plainly. The long path (about Rs 3.32 a dollar
in 1947-48 while the rupee was tied to sterling; 1949 and 6 June 1966 devaluations; the 1991 balance-of-payments crisis with gold
sent abroad and the 1 & 3 July 1991 devaluation; LERMS in March 1992 and a market-determined, unified rate from 1 March 1993;
dated rates since: 2000, 2008, 2013's taper tantrum, 2020, 2022, 2024-2026 including the record low of 20 May 2026); the three
forces (the India-US inflation gap, the current account, capital flows); what the RBI does (reserves, smoothing, no target
level, the June 2026 FCNR(B) swap window); who wins and who loses; and why "weaker" is not the same as "worse". The script and
film agents must use these figures and must not go beyond them. Researched 2026-12-31 (UTC). For education only. Not
investment advice, not a forecast.

DATE RULE (brief): the rate on 3 Feb 2027 will differ from every rate here. Every "today" figure carries its date and source.
The latest reference rate read is FBIL's Rs 92.9061 per US$ on Wed 23 Dec 2026 (the FBIL data API had nothing later when read on
31 Dec 2026). Latest reserves: US$ 700,869 million as on Fri 18 Dec 2026 (RBI WSS released 25 Dec 2026).

Related films (go deeper, do not repeat):
  L036_scam_1992 (1991-92 Sensex boom, bank ready-forwards, the securities scam). It mentions 1991 only as the banks' setting. This
          film tells the 1991 PAYMENTS crisis (reserves, gold, devaluation, LERMS) - do NOT reuse L036's Sensex 956 -> 4,467, the
          Rs 3,542 crore exposure, the SLR/CRR figures or anything about the scam.
  L024_inflation (US CPI explained: 3.7% in Sep 2026, the 9.1% peak of 2022, "a 1913 dollar now buys about 3 cents", the Fed's 2%)
          and 087_inflation_100: reuse the IDEA of inflation only; do not repeat their US numbers. This film's inflation figures
          are the India-vs-US GAP (World Bank / FRED index levels, 1993-2025), not a US inflation lesson.
  L037_retirement_number used India 6.1% vs US 2.6% (2000-2024, World Bank yearly rates). This film computes a different span
          from index levels (1993-2025 and 2000-2025); do not quote L037's figures as if new.
  159_fd_real_return_india (FD real return; India CPI 6.17% Nov 2026) - the same MoSPI figure appears here only as a dated aside.
  L034_buy_a_stock (share-buying plumbing) and L030_upi: no overlap in figures; FPIs here are only capital flows in the BoP.
  Planned Short "rupee_1947_myth" (pipeline/queue.json, status idea: "Was Rs 1 Equal to $1 in 1947? No, It Was About Rs 3.30")
          - this film now has the RBI's own table for it ([RBI-FAQ-1945-71]: Rs 3.3175 in 1947-48). If that Short is made, it is
          the natural door into this film; keep its title different (it must not compete in search).
Analytics [ANALYTICS] (docs/analytics/2026-12-30.md): YouTube search = 35% of views (up from 9%); searchable question-style titles
("How much...", "What is...", "Why did...") get found and watched; India topics pull views; long films need links from Shorts.

Units: Rs; 1 lakh = 1e5, 1 crore = 1e7, 1 lakh crore = 1e12. US$ bn = 1e9. "Rs per US$" (rupees for one dollar) is the quoted
rate: a HIGHER number = a WEAKER rupee. Two ways to say a fall - keep them apart (see CARE): "the dollar cost 23% more rupees" vs
"the rupee lost 19% of its dollar value" (the RBI's own devaluation percentages use the second). Indian fiscal years run April-
March ("FY2025-26" = Apr 2025 - Mar 2026). Calendar-year averages (World Bank, FRED) are labelled as such.
READ     = opened today (31 Dec 2026) and read there (RBI web pages and press releases, FBIL and World Bank data APIs, FRED CSV,
           federalreserve.gov, MoSPI PDF, indiabudget.gov.in PDFs; scanned PDFs OCR'd here with tesseract - OCR noted).
READ*    = read through a page-reading tool that returns quotes/summaries (Free Press Journal/PTI, Grant Thornton).
SECOND   = seen only second-hand: a search-result snippet or a page that refused automated reading. Never on screen as fact
           without its label; better left out.
COMPUTED = arithmetic here from READ figures (asserted below).
Refused or unreachable today: rbidocs.rbi.org.in (bot/captcha page: RBI History volumes and Handbook of Statistics PDFs NOT read -
the Handbook's annual rate table was replaced by the World Bank/IMF official rate and FRED H.10), dbie.rbi.org.in (no connection),
imf.org and data.imf.org (403), bls.gov (403: US CPI read via FRED), business-standard.com (403), economictimes (403),
pib.gov.in (403), commerce.gov.in release PDF ("page not found"), fpi.nsdl.co.in (no connection: FPI flows taken from RBI BoP data
instead), reuters.com (401), api.openverse.org (403), Wikimedia Commons API (429: category and file pages read as HTML at a low
rate instead). www.rbi.org.in HTML pages, FBIL's data API, the World Bank API, FRED, federalreserve.gov, mospi.gov.in and
indiabudget.gov.in were READ.

Sources (tag, date, what was taken):
  [RBI-FAQ-1945-71] RBI FAQ "Exchange Rate - 1945-1971" (Financial Markets Operation Department), page dated 15 Sep 2016,
          https://rbi.org.in/Scripts/FAQDisplay.aspx?Id=118. READ. Table "Average of Working Days | INR To 100 USD": 1945-46 332.25;
          1946-47 331.96875; 1947-48 331.75; 1948-49 331.75; 1949-50 407.4375; 1950-51 477.50; 1951-52 478.15625; 1952-53 478.25;
          1953-54 476.25; 1954-55 477.78125; 1955-56 478.9375; 1956-57 479.22; 1957-58 478.32; 1958-59 476.54; 1959-60 476.80;
          1960-61 476.82; 1961-62 477.20; 1962-63 477.20; 1963-64 478.29. Then "1 USD to INR 100" (i.e. US$ per Rs 100): 1960-61
          20.97; 1965-66 20.90; 1966-67 "20.86 / 13.20" (before / after 6 Jun 1966); 1967-68 13.22; 1968-69 13.12; 1969-70 13.26;
          1970-71 13.23. The FAQ also points to the Handbook (Table 147) for 1970-71 to 2013-14 and to the reference-rate archive.
  [RBI-CHRON] RBI History "Chronology of Events" pages (rbi.org.in/Scripts/chro_1935.aspx, chro_1960.aspx, chro_1968.aspx,
          chro_1991.aspx; commonman Brief_Chro1935to1949.aspx). READ. "19 Sep 1949 - Rupee devalued by 30.5 % as a defensive
          measure consequent to the devaluation by other 'sterling area' countries." "6 Jun 1966 - Rupee devalued by 36.5 % The US
          Dollar which earlier was equivalent to Rs 4.75 now rose to Rs 7.50." "01 Feb 1969 - Gold Holdings of RBI revalued at the
          current official IMF rate of 0.118489 grammes of fine gold per rupee (to take into account the devaluation of the Rupee by
          36.5 % in June 1966)". "25 Sep 1975 - Exchange value of Rupee linked to movements in a basket of selected foreign
          currencies (major trading partners)". "1 & 3 Jul 1991 - External Payments Crisis. Rupee Devalued in two stages.
          Cumulative devaluation about 18 percent in USD terms." "Mar 1992 - A dual exchange rate system called Liberalised Exchange
          Rate Management System (LERMS) introduced. This was the initial step to enable a transition to a market determined
          exchange rate system." "1993 - Unified Exchange rate." "Aug 1994 - Rupee made convertible on the Current Account.
          Acceptance of Article VIII of the Articles of Agreement of the IMF." (A governor named on the 1991 page is not used.)
  [RBI-RCF-2004] RBI, Report on Currency and Finance 2002-03, ch. VII "Foreign Exchange Reserves (Part 2 of 2)", page dated 28 Jan
          2004, https://www.rbi.org.in/scripts/PublicationsView.aspx?id=10847. READ. 7.71: "The period after Independence in 1947 was
          followed by a fixed exchange rate regime where the Indian rupee was pegged to the pound sterling on account of historic
          links with Britain"; "devaluation of the Indian rupee by 36.5 per cent on June 6, 1966"; "effective September 1975, was
          delinked from the pound sterling"; 1975-1992: rate "officially determined by the Reserve Bank within a nominal band of +/- 5
          per cent of the weighted basket of currencies of India's major trading partners". 7.72: "India's foreign currency assets
          depleted rapidly from US $ 3.1 billion in August 1990 to US $ 975 million on July 12, 1991."; "A conscious decision was
          taken to honour all debt without seeking rescheduling"; "(i) a part of gold reserves was sent abroad to get some immediate
          liquidity"; IDBs (Oct 1991) "yielded US $ 1.6 billion". 7.73: "A two-step downward adjustment of 18-19 per cent in the
          exchange rate of the Indian rupee was made on July 1 and 3, 1991 with a view to placing it at an appropriate level in line
          with the inflation differential with major trading partners so as to maintain the competitiveness of exports."; LERMS
          "instituted in March 1992": "40 per cent of exchange earnings had to be surrendered at an official rate determined by the
          Reserve Bank, which in turn was obliged to sell foreign exchange only for import of certain essential commodities such as
          oil, fertiliser and life saving drugs besides the Government's debt servicing. The balance 60 per cent of exchange earnings
          was to be converted at rates determined by the market."; "ultimate convergence of the dual rates was made effective from
          March 1, 1993"; current-account convertibility "finally achieved in August 1994"; "On unification, the exchange rate of the
          Indian rupee became market determined and its downward adjustment both against the US dollar and also against a trade-
          weighted basket nullified the impact of the prevailing inflation differential." 7.76: "the nominal exchange rate of the
          Indian rupee vis-a-vis the US dollar remained virtually unchanged at around Rs.31.37 per US dollar over an extended period
          from March 1993 to August 1995." (The chapter's committee chairman's name is not used.)
  [ES-1991-92] Ministry of Finance, Economic Survey 1991-92, Part I, ch. 2 "The Payments Crisis" (scanned PDF, indiabudget.gov.in/
          budget_archive/es1991-92_A/2 The Payments Crisis.pdf). READ (OCR here; OCR typos fixed only where obvious). "The first signs
          of the current payments crisis became evident in the second half of 1990-91 when the Gulf War led to a sharp increase in oil
          prices."; reserves "declined from a level of Rs.5480 crore ($3.11 billion) at the end of August 1990 to Rs.1666 crore ($896
          million) on 16 January 1991"; "By June 1991, the balance of payments crisis had become overwhelmingly a crisis of confidence";
          "A default on payments, for the first time in our history had become a serious possibility in June 1991."; "The Government
          leased 20 tonnes of gold out of its stock to the State Bank of India to enable it to sell the gold abroad with an option to
          repurchase it at the end of six months. This export took place in May 1991. In addition, the Government allowed Reserve
          Bank of India to ship 47 tonnes of gold to the Bank of England in July. This helped to raise about $ 600 million. The
          exchange rate of the Rupee was also adjusted in July 1991 to bring it to a credible level which could be defended.";
          "foreign currency assets, which had declined to $1.1 billion at their lowest point in June 1991, had risen to about $4.4
          billion by 19 February 1992"; "the Government was able to bring back the gold pledged to the Bank of England and the Bank of
          Japan in July. The value of this gold was approximately $600 million."; "a downward adjustment of about 18 per cent in the
          external value of the Rupee on 1 and 3 July 1991"; India Development Bonds "$1.605 billion"; the Immunity Scheme "$793
          million". (The survey names the "new Government" of June 1991 - this film says "the government" only.)
  [ES-1993-94] Economic Survey 1993-94, ch. 5 "The External Sector" (scanned; OCR here). READ (OCR). "The year 1993-94 started on a
          high note with the announcement of the unification of the exchange rate and the floating of the Rupee. The exchange rate was
          henceforth to be determined by demand for and supply of foreign exchange in the market."; "a year-long experience with the
          dual exchange rate regime under the Liberalised Exchange Rate Management System (LERMS)"; foreign currency assets "$6.4
          billion" by end-March 1993 "as compared to $2.2 billion at the end of March 1991 (and $1.1 billion in June 1991)".
  [BUDGET-1991] Union Budget 1991-92, budget speech of 24 Jul 1991 (indiabudget.gov.in/doc/bspeech/bs199192.pdf). READ. "The current
          level of foreign exchange reserves, in the range of Rs.2500 crores, would suffice to finance imports for a mere fortnight.";
          "The exchange rate adjustments on 1st and 3rd July 1991 ..."; export subsidies "abolished with effect from 3 July 1991";
          "As a result of the exchange rate adjustments ... there would be an increase in the rupee value of the import bill for
          crude oil and petroleum products." (Speaker, party and its tributes: NOT used.)
  [BUDGET-1992] Union Budget 1992-93, speech of 29 Feb 1992 (indiabudget.gov.in/doc/bspeech/bs199293.pdf). READ. "The foreign
          exchange reserves were barely enough for two weeks of imports."; "Our foreign exchange reserves have been rebuilt to about
          Rs.11,000 crores." (Its political lines about "the previous Government": NOT used.)
  [FRED-FX] Federal Reserve Board H.10 via FRED, read 31 Dec 2026 (CSV): DEXINUS (daily noon buying rates in New York, Rs per US$),
          EXINUS (monthly), AEXINUS (annual). READ. Daily: 28 Jun 1991 21.13; 1 Jul 1991 23.09; 3 Jul 1991 26.28; 8 Jul 1991 25.86;
          26 Feb 1993 30.27; 1 Mar 1993 33.50; 28 Aug 2013 68.80; 20 May 2026 96.82 (all-time high in the series); 24 Dec 2026 92.84
          (last value). Monthly: Jun 1991 21.0620, Jul 1991 25.6127. Annual: see RATE_FRED_ANNUAL. These are New York market rates,
          not RBI/FBIL reference rates - use them for 1991 only, labelled.
  [WB-WDI] World Bank, World Development Indicators API (last updated 16 Dec 2026), read 31 Dec 2026. READ (JSON). India and US:
          PA.NUS.FCRF "Official exchange rate (LCU per US$, period average)" (IMF data) 1960-2025; FP.CPI.TOTL "Consumer price index
          (2010 = 100)" (India 1960-2025; US 1960-2024); FP.CPI.TOTL.ZG; BX.TRF.PWKR.CD.DT "Personal remittances, received (current
          US$)" (all countries 2024-2025); FI.RES.TOTL.CD "Total reserves (includes gold, current US$)"; FI.RES.TOTL.MO "Total reserves
          in months of imports"; BN.CAB.XOKA.GD.ZS "Current account balance (% of GDP)" (calendar years).
  [FRED-CPI] US BLS CPI-U, not seasonally adjusted (FRED CPIAUCNS), annual averages read 31 Dec 2026. READ (CSV). 1960 29.575; 1966
          32.458; 1991 136.192; 1993 144.458; 2000 172.200; 2024 313.689; 2025 321.943 (FRED's average of 11 months: no October 2025
          value exists in the series). Nov 2025 324.122; Nov 2026 336.040.
  [RBI-REF] RBI Reference Rate Archive (www.rbi.org.in/scripts/ReferenceRateArchive.aspx; RBI published the reference rate until
          early July 2018), queried 31 Dec 2026. READ. 3 Jan 2000 43.4802; 29 Dec 2000 46.7500; 4 Jan 2008 39.3200; 20 Nov 2008
          50.5200; 31 Dec 2008 48.4500; 5 Mar 2009 52.0600; 22 May 2013 55.5220; 28 Aug 2013 68.3611; 3 Sep 2013 66.8875; 31 Dec 2013
          61.8970; 27 Jan 2014 62.7145; 6 Jul 2018 68.8757. (No 1990s data in the archive.)
  [FBIL] Financial Benchmarks India Ltd, USD/INR reference rate, FBIL data API (www.fbil.org.in/wasdm/refrates/fetchfiltered),
          read 31 Dec 2026. READ (JSON). Series from 10 Jul 2018 to 23 Dec 2026 (latest). Highest (weakest rupee) each year:
          11 Oct 2018 74.3875; 22 Apr 2020 76.8084; 20 Oct 2022 83.2042; 31 Dec 2024 85.6232; 16 Dec 2025 91.0202; 20 May 2026
          96.8441 (record). First close at or above 80: 29 Aug 2022 (80.0906); 85: 19 Dec 2024 (85.0739); 90: 3 Dec 2025 (90.2697).
          Calendar averages (COMPUTED from the daily values): 2019 70.4086; 2020 74.0648; 2021 73.9783; 2022 78.6531; 2023 82.5999;
          2024 83.6786; 2025 87.1661; 2026 (1 Jan - 23 Dec, 236 days) 93.9747. 2026 monthly averages in FBIL_2026_MONTHLY.
  [RBI-MMD-2014] RBI, "Macroeconomic and Monetary Developments: Third Quarter Review 2013-14", 28 Jan 2014: Overview (rbi.org.in/
          Scripts/PublicationsView.aspx?id=15709), ch. IV (id=15713), ch. V (id=15714). READ. "The rupee exchange rate depreciated by 17
          per cent against the US dollar, amid a foreign exchange reserve depletion of nearly US$17 billion, between the first
          indication of tapering and September 3, 2013. There were net FII disinvestments of over US$13.4 billion (US$10.5 billion in
          debt and US$2.8 billion in equity) over this period."; "when the Fed first announced its taper intention in May 2013, the
          rupee depreciated sharply, hitting a historic low in end-August"; "Unlike the May 22 situation when the tapering
          announcement unnerved markets"; MSF rate hiked "by 200 bps"; NFA "beefed up following the US$ 34 billion inflow under
          FCNR(B) funds and banks' overseas borrowing related swap facilities"; "rupee has appreciated 6.7 per cent (till January,
          27, 2014)". (Its named Fed chairman is not needed: "the US Federal Reserve, on 22 May 2013".)
  [RBI-BOP-FY26] RBI press release 2026-2027/412, "Developments in India's Balance of Payments during the Fourth Quarter (January-
          March) of 2025-26", 8 Jun 2026 (rbi.org.in/scripts/BS_PressReleaseDisplay.aspx?prid=62890). READ. "India's current account
          deficit stood at US$ 25.2 billion (0.6 per cent of GDP) in 2025-26 as compared to US$ 22.9 billion (0.6 per cent of GDP)
          during 2024-25"; Table 1, 2025-26 (US$ bn): goods credit 446.1, debit 783.4, net -337.3; POL credit 53.8, debit 173.9, net
          -120.1; services credit 421.3, debit 204.7, net 216.6; primary income net -48.2; secondary income credit 155.3, net 143.6;
          FDI net 6.9; portfolio net -16.4 ("FPIs recorded net outflows of US$ 16.4 billion in 2025-26 as against net inflows of US$
          3.6 billion a year ago"); NRI deposits net 14.4; reserves "depleted by US$ 23.6 billion (on a BoP basis)". Q4 2025-26: a
          surplus of US$ 7.1 billion (0.7% of GDP); personal transfer receipts US$ 43.5 billion in the quarter.
  [RBI-BOP-Q2FY27] RBI press release 2026-2027/1616, BoP for July-September 2026, 1 Dec 2026 (prid=64095). READ. CAD "US$ 19.2
          billion (2.0 per cent of GDP)" in Q2:2026-27; H1:2026-27 CAD US$ 25.4 billion (1.4% of GDP); POL imports Apr-Sep 2026 US$
          113.8 bn (Apr-Sep 2025: 92.1); "Personal transfer receipts ... rose to US$ 39.3 billion in Q2:2026-27"; FPI net inflow US$
          0.3 bn in Q2 but "FPI recorded higher net outflows of US$ 9.3 billion in H1:2026-27"; "Non-resident deposits (NRI deposits)
          recorded a net inflow of US$ 122.8 billion in Q2:2026-27 as compared to US$ 2.5 billion in Q2:2025-26"; H1 NRI deposits
          US$ 125.6 bn; "Foreign exchange reserves increased by US$ 74.9 billion (on a BoP basis) in Q2:2026-27".
  [RBI-WSS] RBI "Bulletin Weekly Statistical Supplement - Extract" press releases, 2 Jan - 25 Dec 2026 (one each week; latest
          prid=64256, 25 Dec 2026, "As on December 18, 2026"). READ. 18 Dec 2026: total reserves Rs 64,71,516 crore = US$ 700,869
          million (week -1,173; over end-March 2026 +9,762; year +7,551); foreign currency assets US$ 584,629 mn; gold 93,289; SDRs
          18,224; reserve position in the IMF 4,726. 2026 path in RESERVES_2026 (high US$ 785,706 mn on 4 Sep 2026; low US$ 666,933
          mn on 26 Jun 2026).
  [RBI-GOV-2026-06] RBI, "Governor's Statement: June 05, 2026" (prid=62864). READ. "Global economic outlook remains clouded by the
          continuing geopolitical impasse in West Asia, as sharply escalating energy prices and global supply chain disruptions
          continue to hinder economic activity."; footnote: prior to the conflict, vessels passing the Strait "accounted for close to
          35 and 20 per cent, respectively, of global seaborne trade in crude oil and refined petroleum products"; Indian crude basket
          (PPAC) "averaged $114.5 in April and $106.2 in May" 2026; "Petrol and Diesel prices were cumulatively increased by 7.4 per
          cent and 8.4 per cent, respectively, in May"; "As on May 29, 2026, India's foreign exchange reserves stood at a healthy US$
          682.3 billion, adequate in terms of the standard metrics of reserve adequacy including import cover (about 11 months)";
          measures incl. "Fourth, a similar facility for bearing the full hedging cost shall be provided till 30th September 2026 to AD
          banks for raising fresh 3-5-year FCNR (B) deposits."; para 29 (exact): "As I have often reiterated, our exchange rate policy
          remains unchanged. We do not target any specific level or band; instead, we allow the exchange rate to be determined by
          market forces. Our experience, however, suggests that it may sometimes witness movements, often caused by speculative
          pressures, especially in the wake of heightened uncertainty, that are not in sync with fundamentals and are disruptive of
          economic activity. While our objective is not to resist market-driven adjustments, we will curb excessive volatility and
          prevent disorderly market movements."
  [RBI-FCNR-2026] RBI circular RBI/2026-27/99 FMOD.MAOG.No.S-56/01.06.016/2026-27, "Swap Facility for FCNR (B) Deposits", 8 Jun 2026
          (rbi.org.in/Scripts/NotificationUser.aspx?Id=13468). READ. "It has been decided to introduce a US Dollar-Rupee Forex Swap
          Facility for fresh FCNR (B) deposits, mobilised for a minimum tenor of three years and maximum tenor of five years."; "In the
          first leg of the transaction, the bank will sell US Dollars to RBI at FBIL Reference Rate."; "The second leg of the swap will
          take place at the same rate as the first leg."; lock-in one year; "The Swap Facility comes into effect immediately and will
          remain open up to October 16, 2026 for deposits mobilized between the date of this circular and September 30, 2026."
  [RBI-GOV-2026-12] RBI, "Governor's Statement, December 4, 2026" (prid=64117). READ. MPC raised the repo rate "by 50 basis points to
          6.00 per cent"; "Headline CPI inflation rose to 6.1 per cent in October, exceeding the upper tolerance level for the first time
          in two years"; "net FPI inflows in November surging to US$ 17.8 billion"; "net FPI inflows in this financial year till
          November stood at US$ 7.8 billion"; "India's foreign exchange reserves continue to remain adequate with import cover of around
          10 months and external debt cover of 89.9 per cent"; footnote "As on November 27, 2026, India's forex reserves stood at US$
          699.4 billion"; Indian crude basket "average US$ 119.9 per barrel in October from US $116.1 per barrel in September, but it
          moderated to average US$ 93.3 per barrel in November"; NRI deposits "rose sharply to US$ 125.6 billion in H1:2026-27 from US$
          6.1 billion a year ago due to US dollar-rupee forex swap facility for FCNR(B) deposits"; net transfers (mainly remittances)
          US$ 78.0 bn in H1:2026-27; para 17 (exact): "Exchange rate adjustments can be absorbers or amplifiers of macroeconomic
          shocks, depending on the scale of movement, their underlying drivers, country-specific features and exposures." and "We
          remain committed to ensuring orderly adjustments in the exchange rate that are in sync with the underlying macroeconomic
          fundamentals by curbing excessive volatility."
  [RBI-REER] RBI Bulletin, Current Statistics Table 37 "Indices of Nominal Effective Exchange Rate (NEER) and Real Effective Exchange
          Rate (REER) of the Indian Rupee", dated 23 Oct 2026 (rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=24560) and 22 Jul 2026
          (Id=24346). READ. 40-currency, trade-weighted, base 2015-16 = 100: NEER 2024-25 91.03; 2025-26 84.73; Sep 2025 84.49; Aug
          2026 78.04; Sep 2026 78.10. REER 105.41; 97.44; 97.31; 91.96; 92.24 (Jun 2026 91.26; Jun 2025 99.93). "Increase in indices
          indicates appreciation of rupee and vice versa."; "REER figures are based on Consumer Price Index (combined)."; 2025-26 and
          2026-27 provisional. (The 24 Dec 2026 bulletin's table page carried no figures when read.)
  [RBI-SW-FY26] RBI press release 2026-2027/1147, "Survey on Computer Software and Information Technology Enabled Services Exports:
          2025-26", 18 Sep 2026 (prid=63625). READ. Software services exports US$ 221.4 billion in 2025-26 (+8.2%), Rs 19,55,947 crore;
          2024-25 US$ 204.7 bn; computer services 153.4; "The United States of America remained the major software exports destination
          with a share of 54.1 per cent"; "The US dollar was the principal invoicing currency for India's software exports"; incl.
          overseas commercial presence US$ 239.3 bn.
  [MOSPI-CPI-NOV2026] NSO, MoSPI, CPI press release (base 2024=100) for November 2026, 14 Dec 2026 (mospi.gov.in/uploads/
          latestReleases/...Press_Release_of_CPI_for_November_2026.pdf). READ. "Retail inflation based on Consumer Price Index in
          November, 2026 is 6.17%" (provisional); October 2026 final 6.09%; food 9.04%.
  [FED-FOMC-2026] Federal Reserve press releases (federalreserve.gov/newsevents/pressreleases/monetary20260916a.htm and
          monetary20261209a.htm). READ. 16 Sep 2026: "The Committee decided to raise the target range for the federal funds rate by 1/4
          percentage point to 3-3/4 to 4 percent"; 9 Dec 2026: "... by 1/4 percentage point to 4 to 4-1/4 percent".
          [FRED-FEDFUNDS] DFEDTARU / DFEDTARL (target range history, READ): 0-0.25% from 16 Mar 2020; 0.25-0.50% 17 Mar 2022; 4.25-4.50%
          15 Dec 2022; 5.25-5.50% 27 Jul 2023 (to Sep 2024); 3.50-3.75% 11 Dec 2025; 3.75-4.00% 17 Sep 2026; 4.00-4.25% 10 Dec 2026.
  [FRED-MKT] FRED, read 31 Dec 2026 (CSV). READ. DCOILBRENTEU (Brent, EIA): 2 Jan 2026 $61.98; 7 Apr 2026 $138.21 (2026 high); 20
          May 2026 $108.93; 29 Dec 2026 $88.09. DTWEXBGS (broad trade-weighted US dollar index, Jan 2006 = 100): 26 Sep 2022 128.45
          (highest up to then); all-time high 130.04 on 13 Jan 2025;
          2 Jan 2026 119.61; 20 May 2026 119.16; 18 Dec 2026 125.88. DEXJPUS / DEXCHUS (2 Jan -> 24 Dec 2026: yen 156.72 -> 161.83; yuan
          6.9877 -> 6.6785); AEXJPUS 2012 79.8180, 2024 151.4551.
  [PTI-GOLD-FY26] PTI, "India's Gold Imports Jump 24 Per Cent To Record $71.98 Billion In FY26 As Prices Surge, Widening Trade
          Deficit", Free Press Journal, Fri 17 Apr 2026 (commerce ministry data). READ*. Gold imports 2025-26 US$ 71.98 bn (+24%;
          2024-25 US$ 58 bn); 721.03 tonnes (-4.76%); merchandise trade deficit US$ 333.2 bn.
  [GT-2026] Grant Thornton Bharat, "Why the rupee fell in 2026 and what helped it recover" (Economist's View; no date shown; data
          to 7 Dec 2026). READ*. Cross-check only: 8 Jan 2026 89.89 -> 20 May 2026 96.84 (7.7%); 7 Dec 2026 92.69; net foreign equity
          sales Rs 2.18 lakh crore 1 Jan - 20 May 2026 (NSDL); RBI spot net sales US$ 14.9 bn Jan-May 2026; FCNR(B) gross inflows
          "reportedly USD 132.98 billion" vs US$ 34.3 bn in 2013; peers to 20 May 2026: rupiah -5.3%, baht -4.1%, peso -4.0%, won
          -3.8%; RBI repo +25 bp to 5.50% on 7 Oct 2026 and +50 bp to 6.00% on 4 Dec 2026. Used only where a READ source agrees.
  [COMMONS] Wikimedia Commons category and file pages, read 31 Dec 2026 (HTML pages via curl, low rate; API refused). READ. See PHOTOS.
  SECOND only (not for screen without a label; most are better left out):
  [SECOND-STERLING] "1s. 6d." (Rs 13.33 per pound) and a pound "worth about $4.03" in 1947: encyclopedia.com snippet and the
          Wikipedia note in pipeline/topics/new_shorts_2027-01.json. Consistent with [RBI-FAQ-1945-71] (13.33 / 4.03 = 3.31), but not
          read in a primary source today. Say "tied to the pound sterling" (RBI) without the shilling figure.
  [SECOND-1991-BUYER] "20 tonnes to the Union Bank of Switzerland" / "about $600 million from 67 tonnes": search summaries. The READ
          source ([ES-1991-92]) says the 20 tonnes were leased to the State Bank of India "to sell the gold abroad" - it does not name
          the buyer. Do not name UBS.
  [SECOND-OIL-1RS] Analyst estimates that each Rs 1 fall adds about Rs 8,000-12,000 crore a year to the crude import bill, and a
          government reply in Parliament that the one-to-one impact "cannot be isolated": search snippets (Upstox, Business Standard,
          Mar-May 2026). Use the COMPUTED arithmetic in WINNERS_LOSERS instead, clearly labelled.
  [SECOND-GOLD-DUTY] Gold import duty raised from 6% to 15% in May 2026 (Business Standard topic page snippet, 403). Not used.
  [SECOND-REC-2013] RBI reference rate 68.85 intraday / "68.80" (FRED) for 28 Aug 2013: different sources and times. Use RBI's 68.3611.
  [SECOND-BNS-182] Bharatiya Nyaya Sanhita, 2023, s.182 "Making or using documents resembling currency-notes or bank-notes" (formerly
          IPC s.489E): bare-act mirror snippets, India Code not opened. Basis for the banknote care rule in CARE.
"""

# ===================================================================================================================
# ========= THE MODEL BLOCK: pipeline/specs/L039_rupee_vs_dollar_research.py lines 250-815, VERBATIM ========
# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================
# ===================================================================================================================
from datetime import date

LAKH, CRORE, LAKH_CRORE = 1e5, 1e7, 1e12
M, BN = 1e6, 1e9

# ================================================================ 1. the rate over time
# 1a. Fixed years: RBI's own table, fiscal-year averages of working days, Rs per US$ [RBI-FAQ-1945-71] (INR per 100 USD / 100)
RATE_FY_RBI = {
    "1945-46": 3.3225, "1946-47": 3.3196875, "1947-48": 3.3175, "1948-49": 3.3175, "1949-50": 4.074375,
    "1950-51": 4.7750, "1951-52": 4.7815625, "1952-53": 4.7825, "1953-54": 4.7625, "1954-55": 4.7778125,
    "1955-56": 4.789375, "1956-57": 4.7922, "1957-58": 4.7832, "1958-59": 4.7654, "1959-60": 4.7680,
    "1960-61": 4.7682, "1961-62": 4.7720, "1962-63": 4.7720, "1963-64": 4.7829,
}
USD_PER_100RS_RBI = {"1960-61": 20.97, "1965-66": 20.90, "1966-67 before 6 Jun": 20.86, "1966-67 after 6 Jun": 13.20,
                     "1967-68": 13.22, "1968-69": 13.12, "1969-70": 13.26, "1970-71": 13.23}   # [RBI-FAQ-1945-71]
DEVALUATION_1949 = dict(date=date(1949, 9, 19), rupee_value_fall_pct=30.5)          # [RBI-CHRON] "defensive measure" (sterling area)
DEVALUATION_1966 = dict(date=date(1966, 6, 6), before=4.75, after=7.50, rupee_value_fall_pct=36.5)   # [RBI-CHRON] (RBI rounds 4.7619 to "4.75")
PAR_1966_GOLD_G_PER_RUPEE = 0.118489          # [RBI-CHRON] IMF rate after June 1966
USD_GOLD_G = 0.888671                         # US$ gold content under Bretton Woods ($35 per troy ounce of 31.1035 g) - standard constant, for the check only
OFFICIAL_1960_65 = 4.7619                     # [WB-WDI] PA.NUS.FCRF 1960-1965 (= 1/0.21)
BASKET_LINK_1975 = date(1975, 9, 25)          # [RBI-CHRON] [RBI-RCF-2004]: delinked from sterling, basket, +/-5% band 1975-1992

# 1b. Calendar-year averages, Rs per US$, official rate (IMF data) [WB-WDI] PA.NUS.FCRF
RATE_WB = {
    1960: 4.7619, 1965: 4.7619, 1966: 6.3591, 1967: 7.5, 1970: 7.5, 1975: 8.3759, 1980: 7.8629, 1985: 12.3687,
    1990: 17.5035, 1991: 22.7424, 1992: 25.9181, 1993: 30.4933, 1994: 31.3737, 1995: 32.4271, 1996: 35.4332, 1997: 36.3133,
    1998: 41.2594, 1999: 43.0554, 2000: 44.9416, 2001: 47.1864, 2002: 48.6103, 2003: 46.5833, 2004: 45.3165, 2005: 44.1,
    2006: 45.307, 2007: 41.3485, 2008: 43.5052, 2009: 48.4053, 2010: 45.7258, 2011: 46.6705, 2012: 53.4372, 2013: 58.5978,
    2014: 61.0295, 2015: 64.1519, 2016: 67.1953, 2017: 65.1216, 2018: 68.3895, 2019: 70.4203, 2020: 74.0996, 2021: 73.918,
    2022: 78.6045, 2023: 82.5993, 2024: 83.6693, 2025: 87.1584,
}
# Cross-check: New York noon buying rates, calendar averages [FRED-FX] AEXINUS
RATE_FRED_ANNUAL = {1973: 7.6541, 1980: 7.8868, 1990: 17.4922, 1991: 22.7116, 1992: 28.1558, 1993: 31.2911, 2000: 44.9975,
                    2008: 43.3859, 2013: 58.5149, 2020: 74.1429, 2022: 78.5792, 2024: 83.6566, 2025: 87.1468}
# FBIL reference rate, calendar averages COMPUTED from FBIL daily values [FBIL]
RATE_FBIL_AVG = {2019: 70.4086, 2020: 74.0648, 2021: 73.9783, 2022: 78.6531, 2023: 82.5999, 2024: 83.6786, 2025: 87.1661,
                 "2026 (1 Jan-23 Dec)": 93.9747}
FBIL_2026_MONTHLY = {"Jan": 90.7991, "Feb": 90.7308, "Mar": 92.7608, "Apr": 93.5502, "May": 95.5975, "Jun": 94.9695,
                     "Jul": 95.8210, "Aug": 95.4741, "Sep": 95.4641, "Oct": 95.5063, "Nov": 93.6503, "Dec (to 23rd)": 92.5116}  # [FBIL] COMPUTED

# 1c. Dated points (the ladder's labels)
DATED_RATES = [   # (date, Rs per US$, what, source)
    (date(1991, 6, 28), 21.13, "last Friday before the devaluation (New York rate)", "[FRED-FX]"),
    (date(1991, 7, 1), 23.09, "after step one (New York rate)", "[FRED-FX]"),
    (date(1991, 7, 3), 26.28, "after step two (New York rate, overshoot)", "[FRED-FX]"),
    (date(1991, 7, 8), 25.86, "settled (New York rate)", "[FRED-FX]"),
    (date(1993, 2, 26), 30.27, "last day of the dual rate (New York rate)", "[FRED-FX]"),
    (date(1993, 3, 1), 33.50, "first day of the unified market rate (New York rate)", "[FRED-FX]"),
    (date(2000, 1, 3), 43.4802, "RBI reference rate", "[RBI-REF]"),
    (date(2000, 12, 29), 46.75, "RBI reference rate", "[RBI-REF]"),
    (date(2008, 1, 4), 39.32, "RBI reference rate (strong rupee before the 2008 crisis)", "[RBI-REF]"),
    (date(2008, 11, 20), 50.52, "RBI reference rate (2008 crisis)", "[RBI-REF]"),
    (date(2013, 5, 22), 55.522, "RBI reference rate: the day the Fed signalled tapering", "[RBI-REF] [RBI-MMD-2014]"),
    (date(2013, 8, 28), 68.3611, "RBI reference rate: the taper-tantrum low ('historic low in end-August')", "[RBI-REF] [RBI-MMD-2014]"),
    (date(2013, 9, 3), 66.8875, "RBI reference rate (RBI's '17 per cent' end date)", "[RBI-REF]"),
    (date(2018, 10, 11), 74.3875, "FBIL: 2018 weakest", "[FBIL]"),
    (date(2020, 4, 22), 76.8084, "FBIL: Covid shock, 2020 weakest", "[FBIL]"),
    (date(2022, 8, 29), 80.0906, "FBIL: first close above 80", "[FBIL]"),
    (date(2022, 10, 20), 83.2042, "FBIL: 2022 weakest", "[FBIL]"),
    (date(2024, 12, 31), 85.6232, "FBIL: end-2024", "[FBIL]"),
    (date(2025, 12, 3), 90.2697, "FBIL: first close above 90", "[FBIL]"),
    (date(2025, 12, 16), 91.0202, "FBIL: 2025 weakest", "[FBIL]"),
    (date(2026, 1, 1), 89.9792, "FBIL: first 2026 rate", "[FBIL]"),
    (date(2026, 5, 20), 96.8441, "FBIL: RECORD weakest (to 23 Dec 2026)", "[FBIL]"),
    (date(2026, 10, 8), 96.7733, "FBIL: near-retest of the record", "[FBIL]"),
    (date(2026, 12, 23), 92.9061, "FBIL: LATEST READ (Wed 23 Dec 2026)", "[FBIL]"),
]
LATEST = dict(date=date(2026, 12, 23), rate=92.9061, source="FBIL USD/INR reference rate")   # [FBIL]
RECORD_2026 = dict(date=date(2026, 5, 20), rate=96.8441)                                       # [FBIL]
FRED_LAST = dict(date=date(2026, 12, 24), rate=92.84)                                         # [FRED-FX] (New York, not FBIL)
LERMS = dict(start="March 1992", official_share=0.40, market_share=0.60, unified=date(1993, 3, 1))   # [RBI-RCF-2004] [RBI-CHRON]
FLAT_1993_95 = dict(rate=31.37, period="March 1993 to August 1995")                                  # [RBI-RCF-2004]
CURRENT_ACCOUNT_CONVERTIBLE = "August 1994"                                                          # [RBI-CHRON] [RBI-RCF-2004]

# ================================================================ 2. 1991
FCA_1990_AUG_USD = 3.1 * BN                    # [RBI-RCF-2004] ($3.11 bn incl. Rs 5,480 crore [ES-1991-92])
RESERVES_1991_JAN = dict(date=date(1991, 1, 16), rs_crore=1_666, usd=896 * M)      # [ES-1991-92]
FCA_1991_LOW = dict(date=date(1991, 7, 12), usd=975 * M)                             # [RBI-RCF-2004] (the documented low)
FCA_1991_JUNE_ES = 1.1 * BN                    # "$1.1 billion at their lowest point in June 1991" [ES-1991-92] [ES-1993-94] - a second, rounder figure
RESERVES_JUL_1991 = dict(date=date(1991, 7, 24), rs_crore_range=2_500, import_cover="a mere fortnight")   # [BUDGET-1991]
TWO_WEEKS_1992_QUOTE = "The foreign exchange reserves were barely enough for two weeks of imports."      # [BUDGET-1992], 29 Feb 1992
GOLD_1991 = [
    dict(when="May 1991", tonnes=20, how="leased by the government to the State Bank of India to sell abroad, with an option to "
                                         "repurchase after six months", src="[ES-1991-92]"),
    dict(when="July 1991", tonnes=47, how="shipped by the RBI to the Bank of England (pledged; the survey later says 'the Bank of "
                                          "England and the Bank of Japan')", src="[ES-1991-92]"),
]
GOLD_1991_RAISED_USD = 600 * M                 # "This helped to raise about $ 600 million" [ES-1991-92]
GOLD_1991_BROUGHT_BACK = "by Feb 1992 (Economic Survey 1991-92: 'the Government was able to bring back the gold pledged')"
DEVALUATION_1991 = dict(dates=(date(1991, 7, 1), date(1991, 7, 3)), rupee_value_fall_pct=(18, 19))   # "about 18" [ES-1991-92] [RBI-CHRON]; "18-19" [RBI-RCF-2004]
FCA_1992_FEB = dict(date=date(1992, 2, 19), usd=4.4 * BN)                            # [ES-1991-92]
FCA_1993_MAR = 6.4 * BN                        # [ES-1993-94]
IDB_1991_USD = 1.605 * BN                      # India Development Bonds [ES-1991-92] ("US $ 1.6 billion" [RBI-RCF-2004])

# ================================================================ 3. the mechanics
# 3a. Inflation gap: CPI index levels (India: World Bank, 2010=100; US: BLS CPI-U annual averages via FRED)
CPI_INDIA = {1960: 2.5275, 1966: 3.7705, 1991: 26.1321, 1993: 31.0607, 2000: 54.3383, 2013: 131.1804, 2020: 182.9888,
             2024: 227.6033, 2025: 233.0631}                                         # [WB-WDI] FP.CPI.TOTL
CPI_US = {1960: 29.575, 1966: 32.458, 1991: 136.192, 1993: 144.458, 2000: 172.200, 2024: 313.689, 2025: 321.943}  # [FRED-CPI]
CPI_INDIA_NOV_2026 = 6.17                      # % y/y, provisional [MOSPI-CPI-NOV2026]
CPI_US_NOV = {2025: 324.122, 2026: 336.040}    # [FRED-CPI]

# 3b. Current account, FY2025-26 (US$ bn) [RBI-BOP-FY26]
FY26 = dict(cad=25.2, cad_pct_gdp=0.6, cad_prev=22.9, goods_x=446.1, goods_m=783.4, goods_net=-337.3,
            pol_x=53.8, pol_m=173.9, pol_net=-120.1, services_x=421.3, services_m=204.7, services_net=216.6,
            primary_net=-48.2, secondary_x=155.3, secondary_net=143.6, fdi_net=6.9, fpi_net=-16.4, fpi_prev=3.6,
            nri_dep_net=14.4, reserves_bop_change=-23.6)
GOLD_IMPORTS_FY26 = dict(usd_bn=71.98, prev_usd_bn=58.0, tonnes=721.03)      # [PTI-GOLD-FY26] (READ*)
SOFTWARE_FY26 = dict(usd_bn=221.4, rs_crore=19_55_947, prev_usd_bn=204.7, us_share_pct=54.1)   # [RBI-SW-FY26]
REMITTANCES_WB = {"India 2024": 137.67, "India 2025": 150.71, "Mexico 2025": 65.09, "France 2025": 44.54,
                  "Philippines 2025": 41.56, "Egypt 2025": 41.52, "Pakistan 2025": 40.48, "World 2025": 954.01,
                  "India 1991": 3.289}                                               # US$ bn [WB-WDI] BX.TRF.PWKR.CD.DT
H1FY27 = dict(cad=25.4, cad_pct_gdp=1.4, pol_m=113.8, pol_m_prev=92.1, fpi_net=-9.3, nri_dep_net=125.6, nri_dep_prev=6.1,
              reserves_bop_change=66.8, q2_cad=19.2, q2_cad_pct=2.0, q2_nri=122.8, net_transfers=78.0)   # [RBI-BOP-Q2FY27] [RBI-GOV-2026-12]
CAD_PCT_GDP_WB = {1990: -2.19, 1991: -1.59, 2012: -5.00, 2013: -2.65, 2020: 1.22, 2022: -2.43, 2025: -0.52}   # calendar years [WB-WDI]

# 3c. Capital flows and the US
TAPER_2013 = dict(signal=date(2013, 5, 22), low=date(2013, 8, 28), rate_signal=55.522, rate_low=68.3611,
                  rbi_fall_pct=17, rbi_end=date(2013, 9, 3), reserves_lost_usd=17 * BN, fii_out_usd=13.4 * BN,
                  fii_debt=10.5 * BN, fii_equity=2.8 * BN, msf_hike_bps=200, swap_inflow_usd=34 * BN)   # [RBI-MMD-2014] [RBI-REF]
FED_TARGET = {   # upper bound of the federal funds target range, % [FRED-FEDFUNDS] [FED-FOMC-2026]
    date(2020, 3, 16): 0.25, date(2022, 3, 17): 0.50, date(2022, 12, 15): 4.50, date(2023, 7, 27): 5.50,
    date(2025, 12, 11): 3.75, date(2026, 9, 17): 4.00, date(2026, 12, 10): 4.25,
}
FPI_RECENT_USD_BN = {"FY2024-25": 3.6, "FY2025-26": -16.4, "Apr-Sep 2026": -9.3, "Nov 2026": 17.8, "Apr-Nov 2026": 7.8}   # [RBI-BOP-FY26] [RBI-BOP-Q2FY27] [RBI-GOV-2026-12]
DOLLAR_INDEX = {date(2022, 9, 26): 128.45, date(2026, 1, 2): 119.61, date(2026, 5, 20): 119.16, date(2026, 12, 18): 125.88}  # [FRED-MKT] DTWEXBGS
BRENT = {date(2026, 1, 2): 61.98, date(2026, 4, 7): 138.21, date(2026, 5, 20): 108.93, date(2026, 12, 29): 88.09}             # [FRED-MKT]
INDIAN_BASKET_2026 = {"Apr": 114.5, "May": 106.2, "Sep": 116.1, "Oct": 119.9, "Nov": 93.3}   # US$/bbl, PPAC via [RBI-GOV-2026-06] [RBI-GOV-2026-12]
PUMP_MAY_2026 = dict(petrol_pct=7.4, diesel_pct=8.4)                                          # [RBI-GOV-2026-06]
PEERS_2026_TO_MAY20 = {"rupiah": -5.3, "baht": -4.1, "peso": -4.0, "won": -3.8}               # % vs US$ [GT-2026] READ*, single source

# 3d. Reserves now [RBI-WSS] (US$ mn, "as on" dates)
RESERVES_LATEST = dict(date=date(2026, 12, 18), usd_mn=700_869, rs_crore=64_71_516, fca_mn=584_629, gold_mn=93_289,
                       sdr_mn=18_224, imf_mn=4_726, week_change_mn=-1_173, year_change_mn=7_551)
FCA_2026 = {date(2026, 2, 27): 573_125, date(2026, 6, 26): 541_067, date(2026, 9, 4): 648_168, date(2026, 12, 18): 584_629}   # US$ mn [RBI-WSS]
GOLD_RES_2026 = {date(2026, 2, 27): 131_630, date(2026, 6, 26): 102_536, date(2026, 9, 4): 113_816, date(2026, 12, 18): 93_289}  # US$ mn, valued at market prices [RBI-WSS]
RESERVES_2026 = {date(2026, 2, 27): 728_494, date(2026, 5, 22): 681_384, date(2026, 5, 29): 682_321, date(2026, 6, 26): 666_933,
                 date(2026, 8, 28): 740_803, date(2026, 9, 4): 785_706, date(2026, 10, 30): 717_056,
                 date(2026, 11, 27): 699_390, date(2026, 12, 18): 700_869}
IMPORT_COVER_NOW = {date(2026, 5, 29): "about 11 months", date(2026, 11, 27): "around 10 months"}   # [RBI-GOV-2026-06] [RBI-GOV-2026-12]
RESERVES_WB_YEAREND = {1990: 5.637, 1991: 7.616, 2000: 41.059, 2008: 257.423, 2013: 298.092, 2020: 590.227, 2021: 638.485,
                       2022: 567.298, 2024: 643.043, 2025: 700.074}                  # US$ bn incl. gold [WB-WDI] FI.RES.TOTL.CD
FCNR_2026 = dict(announced=date(2026, 6, 5), circular=date(2026, 6, 8), tenor_years=(3, 5), deposits_until=date(2026, 9, 30),
                 window_until=date(2026, 10, 16), first_leg="FBIL reference rate")   # [RBI-GOV-2026-06] [RBI-FCNR-2026]
REPO_2026 = {date(2026, 10, 7): 5.50, date(2026, 12, 4): 6.00}  # % ; 6.00 [RBI-GOV-2026-12]; 5.50 implied (6.00 - 0.50) and [GT-2026]

# ================================================================ 4-5. winners, losers, real exchange rate
REER_40 = {"2024-25": 105.41, "2025-26": 97.44, "Sep 2025": 97.31, "Jun 2026": 91.26, "Aug 2026": 91.96, "Sep 2026": 92.24}  # [RBI-REER]
NEER_40 = {"2024-25": 91.03, "2025-26": 84.73, "Sep 2025": 84.49, "Jun 2026": 78.21, "Aug 2026": 78.04, "Sep 2026": 78.10}   # base 2015-16=100
YEN = {2012: 79.8180, 2024: 151.4551}          # yen per US$ [FRED-MKT] AEXJPUS (optional contrast)
TUITION_USD = 50_000                           # ILLUSTRATION: one year's cost of a foreign degree, chosen for round arithmetic

# ================================================================ derived values (COMPUTED)
def per_year(mult, years):
    return mult ** (1 / years) - 1

rate_1947 = RATE_FY_RBI["1947-48"]                                         # Rs 3.3175
hook_mult = LATEST["rate"] / rate_1947                                     # x28.0
years_1947_2026 = (LATEST["date"] - date(1947, 10, 1)).days / 365.25       # mid-FY1947-48 -> 23 Dec 2026
hook_per_year = per_year(hook_mult, years_1947_2026)                       # 4.3% a year
fall_1949 = 1 - RATE_FY_RBI["1948-49"] / RATE_FY_RBI["1950-51"]            # 30.5% (matches RBI's 30.5%)
before_1966 = 100 / USD_PER_100RS_RBI["1966-67 before 6 Jun"]              # Rs 4.79 (market average)
after_1966 = 100 / USD_PER_100RS_RBI["1966-67 after 6 Jun"]                # Rs 7.58 (market average)
more_rupees_1966 = 7.50 / OFFICIAL_1960_65 - 1                             # +57.5% rupees per dollar
value_fall_1966 = 1 - OFFICIAL_1960_65 / 7.50                              # 36.5% (RBI's figure)
gold_par_rate_1966 = USD_GOLD_G / PAR_1966_GOLD_G_PER_RUPEE                # 7.5000 Rs per $ from the IMF gold parity
value_fall_1991_settled = 1 - 21.13 / 25.86                                # 18.3% (New York rates, 28 Jun -> 8 Jul 1991)
more_rupees_1991 = 25.86 / 21.13 - 1                                       # +22.4%
fca_1991_fall = 1 - FCA_1991_LOW["usd"] / FCA_1990_AUG_USD                 # -69% in 11 months
fca_now_vs_1991 = RESERVES_LATEST["fca_mn"] * M / FCA_1991_LOW["usd"]      # ~600x
total_now_vs_1991_fca = RESERVES_LATEST["usd_mn"] * M / FCA_1991_LOW["usd"]  # ~719x (different measures: label)
gold_1991_tonnes = sum(g["tonnes"] for g in GOLD_1991)                     # 67 tonnes

# inflation gap vs the rupee's fall
def gap(a, b, rates):
    n = b - a
    mi, mu = CPI_INDIA[b] / CPI_INDIA[a], CPI_US[b] / CPI_US[a]
    mr = rates[b] / rates[a]
    return dict(years=n, india_mult=mi, us_mult=mu, india_pa=per_year(mi, n), us_pa=per_year(mu, n),
                gap_mult=mi / mu, gap_pa=per_year(mi / mu, n), rupee_mult=mr, rupee_pa=per_year(mr, n),
                ppp_rate=rates[a] * mi / mu, real_change=mr / (mi / mu) - 1)

G93 = gap(1993, 2025, RATE_FRED_ANNUAL)        # from the first year of the market rate
G00 = gap(2000, 2025, RATE_FRED_ANNUAL)
G60 = gap(1960, 2025, RATE_WB)                 # includes the fixed-rate era (honesty check)
G93_WB = gap(1993, 2025, RATE_WB)
us_cpi_nov_2026 = CPI_US_NOV[2026] / CPI_US_NOV[2025] - 1                  # 3.68%

# current account in pictures
oil_plus_gold = FY26["pol_m"] + GOLD_IMPORTS_FY26["usd_bn"]                # $245.9 bn
services_vs_oil_gold = FY26["services_x"] / oil_plus_gold                  # 1.71x
remit_india_vs_mexico = REMITTANCES_WB["India 2025"] / REMITTANCES_WB["Mexico 2025"]   # 2.3x
remit_share_world = REMITTANCES_WB["India 2025"] / REMITTANCES_WB["World 2025"]       # 15.8%
software_rate_implied = SOFTWARE_FY26["rs_crore"] * CRORE / (SOFTWARE_FY26["usd_bn"] * BN)   # Rs 88.34 (FY26 average used by RBI)
cad_gdp_implied_bn = FY26["cad"] / (FY26["cad_pct_gdp"] / 100)             # ~$4.2 trillion (rounded % - indicative only)

# taper tantrum, 2008, 2026
taper_days = (TAPER_2013["low"] - TAPER_2013["signal"]).days               # 98
taper_more_rupees = TAPER_2013["rate_low"] / TAPER_2013["rate_signal"] - 1 # +23.1%
taper_value_fall = 1 - TAPER_2013["rate_signal"] / TAPER_2013["rate_low"]  # 18.8%
taper_rbi_check = 1 - TAPER_2013["rate_signal"] / 66.8875                  # 17.0% (RBI's figure, to 3 Sep 2013)
gfc_more_rupees = 50.52 / 39.32 - 1                                        # +28.5% (4 Jan -> 20 Nov 2008)
y2026_to_record = RECORD_2026["rate"] / 89.9792 - 1                        # +7.6% (1 Jan -> 20 May 2026)
y2026_record_to_latest = LATEST["rate"] / RECORD_2026["rate"] - 1          # -4.1%: fewer rupees per dollar than at the low
y2026_days_record_to_latest = (LATEST["date"] - RECORD_2026["date"]).days  # 217
dollar_index_jan_to_may_2026 = DOLLAR_INDEX[date(2026, 5, 20)] / DOLLAR_INDEX[date(2026, 1, 2)] - 1   # -0.4%: the dollar was NOT broadly stronger
reserves_2026_swing_mn = RESERVES_2026[date(2026, 9, 4)] - RESERVES_2026[date(2026, 6, 26)]          # +$118.8 bn
fca_fall_feb_jun_mn = FCA_2026[date(2026, 2, 27)] - FCA_2026[date(2026, 6, 26)]                       # $32.1 bn
gold_fall_feb_jun_mn = GOLD_RES_2026[date(2026, 2, 27)] - GOLD_RES_2026[date(2026, 6, 26)]          # $29.1 bn: the gold PRICE, not sales
total_fall_feb_jun_mn = RESERVES_2026[date(2026, 2, 27)] - RESERVES_2026[date(2026, 6, 26)]          # $61.6 bn
reserves_implied_rate = RESERVES_LATEST["rs_crore"] * CRORE / (RESERVES_LATEST["usd_mn"] * M)         # Rs 92.34 (RBI's valuation rate)
fbil_2026_gain_vs_2025 = RATE_FBIL_AVG["2026 (1 Jan-23 Dec)"] / RATE_FBIL_AVG[2025] - 1               # +7.8% (averages)

# winners and losers: what Rs 1 on the rate means (COMPUTED arithmetic, NOT an estimate of the real effect)
per_rupee_crore = {
    "software exports FY26 ($221.4 bn)": SOFTWARE_FY26["usd_bn"] * BN / CRORE,       # Rs 22,140 crore more for exporters
    "remittances 2025 ($150.7 bn)": REMITTANCES_WB["India 2025"] * BN / CRORE,        # Rs 15,071 crore more for families
    "petroleum imports FY26 ($173.9 bn)": FY26["pol_m"] * BN / CRORE,                  # Rs 17,390 crore more for importers
    "gold imports FY26 ($72.0 bn)": GOLD_IMPORTS_FY26["usd_bn"] * BN / CRORE,          # Rs 7,198 crore
}
tuition_2022 = TUITION_USD * RATE_FBIL_AVG[2022]                            # Rs 39.33 lakh at 2022's average
tuition_latest = TUITION_USD * LATEST["rate"]                               # Rs 46.45 lakh at 23 Dec 2026
tuition_record = TUITION_USD * RECORD_2026["rate"]                          # Rs 48.42 lakh at 20 May 2026
tuition_rise = tuition_latest / tuition_2022 - 1                            # +18.1%
tuition_2013 = (TUITION_USD * TAPER_2013["rate_signal"], TUITION_USD * TAPER_2013["rate_low"])   # Rs 27.76 -> 34.18 lakh in 98 days
reer_change_since_fy25 = REER_40["Sep 2026"] / REER_40["2024-25"] - 1       # -12.5% (cheaper in real terms)
neer_change_since_fy25 = NEER_40["Sep 2026"] / NEER_40["2024-25"] - 1       # -14.2%
neer_fy25_vs_base = NEER_40["2024-25"] / 100 - 1                            # -9.0% nominal (vs 2015-16) ...
reer_fy25_vs_base = REER_40["2024-25"] / 100 - 1                            # ... +5.4% real: the nominal fall did not even cover the inflation gap
yen_value_fall = 1 - YEN[2012] / YEN[2024]                                  # 47%

# ================================================================ true-scale pictures for the designer
TRUE_SCALE = {
    "HOOK: the rate ladder, 1947-48 vs 23 Dec 2026": dict(a=rate_1947, b=LATEST["rate"], ratio=hook_mult, linear_ok=True,
        note="Two coins-in-a-stack or two bars on ONE axis from 0: Rs 3.32 (1947-48 average, RBI) and Rs 92.91 (FBIL, 23 Dec 2026) = 28 "
             "times as tall. Label the short one 'rupee tied to the pound sterling'. Mid rungs at true height: 4.78 (1950-51), 7.50 "
             "(June 1966), 17.50 (1990), 25.86 (July 1991), 31.37 (1993-95), 44.94 (2000), 58.60 (2013), 74.10 (2020), 87.16 (2025). "
             "Date on the tall bar is mandatory ('23 Dec 2026, FBIL')."),
    "The 80-year line": dict(series_fy=RATE_FY_RBI, series_wb=RATE_WB, series_fbil=RATE_FBIL_AVG, linear_ok=True,
        note="x = years 1945-2026, y = Rs per US$ from 0 to 100 (linear). 1945-1966 flat near 3.3 then 4.76; the 1966 step to 7.50; slow "
             "drift to 17.5 by 1990; the July 1991 step; flat at ~31.4 (1993-95); then a rising line with visible bumps in 2008, 2013, "
             "2022, and the 2026 spike to 96.84 (20 May) and back to 92.91 (23 Dec). Annual averages are World Bank (IMF) calendar years; "
             "1945-1964 are RBI fiscal-year averages; 2026 is FBIL Jan 1-Dec 23 (label 'to 23 Dec'). Mark 1 Mar 1993: 'market sets the "
             "rate from here'."),
    "Inflation gap vs the rupee (1993 = 100)": dict(g=G93, linear_ok=True,
        note="Two lines from 1993 = 100: the price GAP (India CPI / US CPI) reaches 337 by 2025; Rs per US$ reaches 279. Caption: 'Since "
             "1993 Indian prices rose about 7.5 times, US prices about 2.2 times. The rupee fell a little LESS than that gap (3.3% a year "
             "vs 3.9%).' COMPUTED from World Bank (India CPI) and BLS/FRED (US CPI) annual index levels; FRED annual rates."),
    "Reserves: July 1991 vs Dec 2026": dict(then=FCA_1991_LOW["usd"], now=RESERVES_LATEST["fca_mn"] * M, ratio=fca_now_vs_1991,
        linear_ok=False,
        note="Foreign currency assets: US$ 975 million (12 Jul 1991, RBI) vs US$ 584.6 billion (18 Dec 2026, RBI) = about 600 times. A "
             "linear bar would make 1991 invisible: use a grid (1 dot = $975 million: 1 lit dot vs ~600 dots) or a zoom-out. Side labels: "
             "'imports for a mere fortnight' (budget speech, 24 Jul 1991) vs 'import cover of around 10 months' (RBI, 4 Dec 2026). Same "
             "measure on both sides (foreign currency assets); total reserves incl. gold were US$ 700.9 bn on 18 Dec 2026."),
    "Current account FY2025-26 (US$ bn)": dict(linear_ok=True,
        note="Two stacks on one axis. OUT: petroleum imports 173.9 (RBI BoP 'POL' debit) + gold imports 72.0 (commerce ministry via PTI) "
             "= 245.9. IN: services exports 421.3 (of which software 221.4, RBI survey) and personal remittances ~150.7 (World Bank, "
             "calendar 2025; RBI's secondary-income credit for FY26 is 155.3). Result line: current-account deficit only 25.2 = 0.6% of "
             "GDP (RBI). Do not add the World Bank and RBI bars into one total (different years and measures)."),
    "Remittance bars, 2025 (US$ bn)": dict(series=REMITTANCES_WB, linear_ok=True,
        note="India 150.7, Mexico 65.1, France 44.5, Philippines 41.6, Egypt 41.5, Pakistan 40.5 (World Bank WDI, received). India = 2.3x "
             "the next country and about 16% of the world total (954.0). Ranking COMPUTED from the WDI table (countries only)."),
    "Reserves in 2026 (US$ bn, weekly)": dict(series=RESERVES_2026, linear_ok=True,
        note="Axis from 0 or a clearly broken axis: 728.5 (27 Feb) -> 666.9 low (26 Jun) -> 785.7 high (4 Sep, after the FCNR(B) swap "
             "window) -> 700.9 (18 Dec). RBI WSS. Draw it as two stacked bands - foreign currency assets (573.1 -> 541.1 -> 648.2 -> 584.6) "
             "and gold (131.6 -> 102.5 -> 113.8 -> 93.3) - because nearly half of the Feb-Jun fall ($29.1 of $61.6 bn) was a lower GOLD "
             "PRICE, not dollar sales. Overlay the rupee line (FBIL monthly averages) to show smoothing, not fixing."),
    "Nominal vs real rupee (40-currency, 2015-16 = 100)": dict(neer=NEER_40, reer=REER_40, linear_ok=True,
        note="Two points per series. FY2024-25: NEER 91.03 (rupee weaker in plain terms) but REER 105.41 (stronger after inflation). Sep "
             "2026: NEER 78.10, REER 92.24. Caption: 'Weaker on the board is not always weaker in real life' (RBI Bulletin, 23 Oct 2026; "
             "provisional)."),
}

# ================================================================ asserts: sources agree with each other
assert abs(fall_1949 - DEVALUATION_1949["rupee_value_fall_pct"] / 100) < 0.001          # RBI table vs RBI chronology: 30.5%
assert round(value_fall_1966 * 100, 1) == DEVALUATION_1966["rupee_value_fall_pct"]       # 36.5%
assert abs(gold_par_rate_1966 - DEVALUATION_1966["after"]) < 0.001                       # IMF gold parity gives exactly Rs 7.50
assert round(OFFICIAL_1960_65, 2) == 4.76 and round(before_1966, 2) == 4.79 and round(after_1966, 2) == 7.58
assert all(4.76 <= v < 4.80 for k, v in RATE_FY_RBI.items() if k >= "1950-51")           # flat for 14 years after 1950-51
assert 18 <= value_fall_1991_settled * 100 <= 19                                         # New York rates agree with "about 18" / "18-19"
assert FCA_1991_LOW["usd"] < FCA_1991_JUNE_ES and FCA_1991_LOW["date"] > date(1991, 6, 30)   # two documented lows; RBI's is lower and later
assert gold_1991_tonnes == 67
assert LERMS["official_share"] + LERMS["market_share"] == 1.0
assert DATED_RATES == sorted(DATED_RATES)                                                # chronological
assert max(r for _, r, _, _ in DATED_RATES) == RECORD_2026["rate"]                       # 20 May 2026 is the weakest in this file
assert abs(LATEST["rate"] - FRED_LAST["rate"]) < 0.2                                     # FBIL 23 Dec vs New York 24 Dec
assert abs(reserves_implied_rate - LATEST["rate"]) < 1.0                                 # RBI's rupee valuation of reserves ~ the rate
assert abs(taper_rbi_check - TAPER_2013["rbi_fall_pct"] / 100) < 0.002                   # RBI's "17 per cent" reproduced from RBI rates
assert TAPER_2013["fii_debt"] + TAPER_2013["fii_equity"] <= TAPER_2013["fii_out_usd"] + 0.15 * BN   # 10.5 + 2.8 ~ "over 13.4"
assert abs(FY26["goods_x"] - FY26["goods_m"] - FY26["goods_net"]) < 0.11
assert abs(FY26["pol_x"] - FY26["pol_m"] - FY26["pol_net"]) < 0.11
assert abs(FY26["services_x"] - FY26["services_m"] - FY26["services_net"]) < 0.11
assert abs(FY26["goods_net"] + FY26["services_net"] + FY26["primary_net"] + FY26["secondary_net"] + FY26["cad"]) < 0.2   # sums to -25.2
assert all(RATE_WB[y] < RATE_WB[y2] for y, y2 in [(1990, 2000), (2000, 2013), (2013, 2025)])
assert all(abs(RATE_WB[y] - RATE_FRED_ANNUAL[y]) / RATE_WB[y] < 0.005 for y in (2000, 2008, 2013, 2020, 2022, 2024, 2025))  # WB vs FRED within 0.5%
assert 0.02 < RATE_FRED_ANNUAL[1993] / RATE_WB[1993] - 1 < 0.03    # 1993 differs 2.6%: Jan-Feb 1993 was still the dual (official) rate in the IMF series
assert all(abs(RATE_FBIL_AVG[y] - RATE_WB[y]) < 0.2 for y in (2020, 2022, 2024, 2025))   # FBIL vs World Bank averages
assert abs(software_rate_implied - RATE_WB[2025]) < 2                                    # RBI's FY26 conversion ~ 2025 average
assert sorted(REMITTANCES_WB[k] for k in REMITTANCES_WB if "2025" in k and "World" not in k)[-1] == REMITTANCES_WB["India 2025"]
assert abs(RESERVES_LATEST["fca_mn"] + RESERVES_LATEST["gold_mn"] + RESERVES_LATEST["sdr_mn"] + RESERVES_LATEST["imf_mn"] - RESERVES_LATEST["usd_mn"]) <= 1   # 700,868 vs 700,869: RBI rounding
assert max(RESERVES_2026.values()) == RESERVES_2026[date(2026, 9, 4)] and min(RESERVES_2026.values()) == RESERVES_2026[date(2026, 6, 26)]
assert list(FED_TARGET) == sorted(FED_TARGET)
assert dollar_index_jan_to_may_2026 < 0 < y2026_to_record                                 # rupee fell while the broad dollar did not rise
assert DATED_RATES[0][0].weekday() == 4 and LATEST["date"].weekday() == 2 and RECORD_2026["date"].weekday() == 2   # Fri / Wed / Wed
assert TAPER_2013["signal"].weekday() == 2 and TAPER_2013["low"].weekday() == 2           # Wed 22 May / Wed 28 Aug 2013
assert DEVALUATION_1966["date"].weekday() == 0 and LERMS["unified"].weekday() == 0        # Mon 6 Jun 1966; Mon 1 Mar 1993

# ================================================================ asserts: what a narrator may say (fixes the rounding)
assert round(rate_1947, 2) == 3.32                                     # "about three rupees thirty-two paise"
assert round(hook_mult) == 28                                          # "twenty-eight times"
assert round(hook_per_year * 100, 1) == 4.3                            # "about 4.3% more rupees per dollar each year, on average"
assert round(more_rupees_1966 * 100, 1) == 57.5                        # "the dollar cost 57.5% more rupees overnight"
assert round(fca_1991_fall * 100) == 69                                # "$3.1 billion to $975 million: about seven-tenths gone in 11 months"
assert round(fca_now_vs_1991) == 600                                   # "about six hundred times"
assert round(G93["india_mult"], 1) == 7.5 and round(G93["us_mult"], 1) == 2.2      # prices x7.5 vs x2.2 (1993-2025)
assert round(G93["india_pa"] * 100, 1) == 6.5 and round(G93["us_pa"] * 100, 1) == 2.5
assert round(G93["gap_pa"] * 100, 1) == 3.9 and round(G93["rupee_pa"] * 100, 1) == 3.3   # gap 3.9%/yr vs rupee 3.3%/yr
assert round(G93["rupee_mult"], 2) == 2.79 and round(G93["gap_mult"], 2) == 3.37
assert round(G93["ppp_rate"]) == 105 and round(G93["real_change"] * 100) == -17          # "if it had tracked the gap exactly: ~105"
assert round(G93_WB["rupee_pa"] * 100, 1) == 3.3                                         # same answer on World Bank rates
assert round(G00["gap_pa"] * 100, 1) == 3.4 and round(G00["rupee_pa"] * 100, 1) == 2.7   # 2000-2025: same pattern
assert round(G60["gap_pa"] * 100, 1) == 3.3 and round(G60["rupee_pa"] * 100, 1) == 4.6   # 1960-2025: the opposite (fixed-rate era)
assert round(us_cpi_nov_2026 * 100, 1) == 3.7 and CPI_INDIA_NOV_2026 == 6.17
assert round(oil_plus_gold, 1) == 245.9 and round(services_vs_oil_gold, 1) == 1.7
assert round(remit_india_vs_mexico, 1) == 2.3 and round(remit_share_world * 100) == 16
assert round(taper_more_rupees * 100, 1) == 23.1 and round(taper_value_fall * 100, 1) == 18.8 and taper_days == 98
assert round(gfc_more_rupees * 100, 1) == 28.5
assert round(y2026_to_record * 100, 1) == 7.6 and round(y2026_record_to_latest * 100, 1) == -4.1
assert round(reserves_2026_swing_mn / 1000, 1) == 118.8
assert round(fca_fall_feb_jun_mn / 1000, 1) == 32.1 and round(gold_fall_feb_jun_mn / 1000, 1) == 29.1 and round(total_fall_feb_jun_mn / 1000, 1) == 61.6
assert 0.45 < gold_fall_feb_jun_mn / total_fall_feb_jun_mn < 0.5        # "nearly half of the Feb-Jun fall was the gold price"
assert round(fbil_2026_gain_vs_2025 * 100, 1) == 7.8
assert {k: round(v) for k, v in per_rupee_crore.items()} == {
    "software exports FY26 ($221.4 bn)": 22_140, "remittances 2025 ($150.7 bn)": 15_071,
    "petroleum imports FY26 ($173.9 bn)": 17_390, "gold imports FY26 ($72.0 bn)": 7_198}
assert round(tuition_2022 / LAKH, 2) == 39.33 and round(tuition_latest / LAKH, 2) == 46.45 and round(tuition_record / LAKH, 2) == 48.42
assert round(tuition_rise * 100) == 18
assert [round(x / LAKH, 2) for x in tuition_2013] == [27.76, 34.18]
assert round(reer_change_since_fy25 * 100, 1) == -12.5 and round(neer_change_since_fy25 * 100, 1) == -14.2
assert round(neer_fy25_vs_base * 100) == -9 and round(reer_fy25_vs_base * 100, 1) == 5.4
assert round(yen_value_fall * 100) == 47
assert round(RESERVES_LATEST["usd_mn"] / 1000, 1) == 700.9 and round(RESERVES_LATEST["fca_mn"] / 1000, 1) == 584.6

# ================================================================ title (<= 60 chars, the searchable phrase first)
TITLE_IDEA = "Why Does the Rupee Keep Falling? And Is a Weaker Rupee Bad?"   # pays off: 3 forces (ch 3) + "weaker is not worse" (ch 5)
TITLE_ALTERNATES = ["Why Does the Rupee Keep Falling Against the Dollar?",       # the brief's working title (safest)
                    "Rupee vs Dollar: Why ₹3.32 in 1947 Became ₹90+",          # historic anchor; "₹90+" true since 3 Dec 2025 - re-check on build day
                    "Why Does the Rupee Keep Falling? 1991 to 2026, Explained"]
assert len(TITLE_IDEA) <= 60 and all(len(t) <= 60 for t in TITLE_ALTERNATES)
assert TITLE_IDEA.startswith("Why Does the Rupee Keep Falling")

TIME_SENSITIVE = {
    "the rate": "Rs 92.9061 is FBIL's reference rate for Wed 23 Dec 2026 (latest in FBIL's API when read on 31 Dec 2026). The film "
                "airs 3 Feb 2027: show '23 Dec 2026' on screen every time, or re-read FBIL on build day and replace BOTH the number and "
                "the date (never the number alone). The record (96.8441, 20 May 2026) may also be broken or not by airing - re-check.",
    "reserves": "US$ 700.9 bn is 'as on 18 Dec 2026' (RBI WSS, 25 Dec 2026). New figures come every Friday; keep the date or update both.",
    "CPI and BoP": "India CPI Nov 2026 6.17% (MoSPI); December's CPI is due 12 Jan 2027. RBI's Oct-Dec 2026 BoP comes in March 2027 - "
                   "after airing. The FY2025-26 current account (8 Jun 2026) is the latest full year.",
    "Fed and RBI rates": "Fed target 4.00-4.25% from 10 Dec 2026; RBI repo 6.00% from 4 Dec 2026. The Fed meets 26-27 Jan 2027 and the "
                         "RBI MPC in early Feb 2027 (possibly on or after airing): say 'as of December 2026'.",
    "REER": "Latest READ table is Sep 2026 (RBI Bulletin 23 Oct 2026, provisional). Keep 'September 2026'.",
}

LEFT_OUT = """
POLITICS (owner rule: no politics):
- Every minister, Prime Minister, party or "previous/new government" named or blamed in the 1991 documents (both budget speeches and the
  Economic Survey use such lines) - OUT. Say "the government" and "the RBI" with dates. The 1992 speech's line about which government
  decided to pledge gold is political - OUT. RBI governors and the 2013 Fed chairman are not named either ("the RBI", "the US Federal
  Reserve"), to keep the film about mechanisms.
- 2026: "the West Asia conflict" / the Strait of Hormuz appear only as the RBI described them (energy prices, shipping). No country or
  leader blamed. The India-US trade deal, "tax benefits provided by the government" (RBI, 5 Jun 2026), a 2026 appeal for austerity in
  a news headline, and the May 2026 gold-duty rise (SECOND) - OUT.
- "The rupee falls because of bad government" / "strong rupee = strong nation" framings - OUT (a political judgement, and wrong as
  economics: see the REER and inflation-gap sections).
FORECASTS AND ADVICE:
- Where the rupee will be in 2027 or later, "will it hit 100?", bank/broker targets, RBI "lines in the sand" (e.g. "RBI seen protecting
  94", a Business Standard headline, SECOND) - OUT. The 3.3%-a-year history is never extended forward as a prediction.
- Any suggestion to buy dollars, gold, US stocks, NRI deposits, forex cards or any product; LRS limits as a "strategy" - OUT.
FOLKLORE AND WEAK NUMBERS:
- "Rs 1 = $1 in 1947": FALSE. RBI's own table: Rs 3.3175 per US$ in 1947-48. The rupee was tied to sterling (RBI), not the dollar.
  The shilling figure "1s 6d / Rs 13.33 per pound" is SECOND - use "tied to the pound sterling" only.
- "Rs 4 in 1947" (popular articles): wrong year (about Rs 4.07 is the 1949-50 average, the year of the sterling devaluation).
- "India pledged 67 tonnes to the Bank of England" / "20 tonnes to UBS": the READ source splits it 20 t (leased to SBI to sell abroad,
  May 1991) + 47 t (RBI to the Bank of England, July; later "the Bank of England and the Bank of Japan"). The buyer of the 20 t is not
  named in a READ source - do not name UBS. "Three weeks of imports" (common) vs "a mere fortnight" (budget speech, 24 Jul 1991) and
  "two weeks" (29 Feb 1992): use the documented fortnight/two weeks.
- "$1.1 billion" vs "$975 million" for the 1991 low: both documented (Economic Survey: "lowest point in June 1991"; RBI: 12 Jul 1991).
  The film uses RBI's $975 million with its date, or says "about a billion dollars".
- Analyst estimates of what Rs 1 does to the oil bill (Rs 8,000-12,000 crore) - SECOND; the government itself told Parliament the
  effect "cannot be isolated" (SECOND). Replaced by labelled arithmetic.
- Grant Thornton's FCNR(B) gross "USD 132.98 billion" ("reportedly") - SECOND. Use RBI's NRI-deposit net inflow (US$ 122.8 bn in
  Jul-Sep 2026; US$ 125.6 bn Apr-Sep 2026).
- RBI's 2026 dollar sales (US$ 14.9 bn spot Jan-May; forward book US$ 239.2 bn) - READ* single source (Grant Thornton); not RBI pages
  read today. Say "the RBI sold dollars" (Governor's statements describe curbing volatility) without the amounts.
- The 2013 RBI rate 68.85 (intraday) and FRED's 68.80 - superseded by the RBI reference rate 68.3611 for 28 Aug 2013.
- 1960-2025 "the rupee fell more than inflation": true only because the fixed-rate era (1949-1966, 1966-1991) held the rupee too high
  and two devaluations caught up. Not used as the headline; it is shown only as the honesty check beside the 1993-2025 result.
- India's FY2024-25 and earlier CAD history (e.g. the 2012-13 peak), IMF regime classifications (imf.org 403), and the RBI forward
  book: not read in a primary source today - OUT.
- Exchange-rate pass-through to inflation ("15% over five months", an RBI study cited by Grant Thornton) - READ* only - OUT.
- Big Mac index, hawala premiums (1993 survey mention), India Millennium Deposits (2000) - outside the spine; OUT.
- Zimbabwe/Venezuela hyperinflation comparisons - OUT (scare framing; a separate Short exists on Zimbabwe).
"""

CARE = """
NO POLITICS. "The government" and "the RBI", with dates. No minister, party or Prime Minister named, shown, praised or blamed. Do not
  connect a rupee move to any election or administration. Geopolitics only in the RBI's neutral words (West Asia conflict, energy
  prices, shipping through the Strait), no country blamed.
NO FORECASTS, NO ADVICE. Never say where the rupee "will" go, or that it is "cheap/expensive" to buy dollars now. No product, bank or
  scheme named as a recommendation (the FCNR(B) swap window is history: what the RBI did in June-October 2026). On screen: "For
  education only. Not financial advice. Not a forecast." The "what you can take" chapter gives planning habits, not trades.
DATES ON EVERY "TODAY" FIGURE. "Rs 92.91 per dollar on 23 December 2026 (FBIL reference rate)". "Reserves US$ 700.9 billion as on 18
  December 2026 (RBI)". Never "today the rupee is X" without the date. Prefer the decades story over the latest tick.
NAME THE SOURCE TYPE OF EACH RATE. 1945-1964: RBI fiscal-year averages. 1960-2025 annual: World Bank (IMF) calendar averages. 1991 and
  1993 days: New York rates (FRED/Fed H.10) - say "in New York trading". 2000-2018 days: RBI reference rate. Since July 2018: FBIL.
  Don't mix them on one label.
SAY "FALL" ONE WAY. Choose per sentence and keep it: (a) "a dollar cost 23% more rupees" (rupees per dollar up), or (b) "the rupee lost
  19% of its value against the dollar". 1966: +57.5% rupees per dollar = a 36.5% devaluation (RBI's number). 1991: about 18% (RBI/
  Economic Survey). 2013: RBI says 17% (22 May -> 3 Sep). Never "the rupee fell 57%" for 1966.
INFLATION GAP, HONESTLY. From 1993 (when the market set the rate) to 2025 the rupee fell about 3.3% a year while the India-US inflation
  gap was about 3.9% a year: CLOSE, not exact, and the rupee fell slightly LESS. From 1960 the answer flips because of the fixed-rate
  years. Say both if the start year is shown; never cherry-pick. India's CPI is the World Bank (IMF) series; US CPI is BLS CPI-U (via
  FRED; 2025 averages 11 months because October 2025 was not collected). All COMPUTED - label it.
"WEAKER" IS NOT "WORSE" - BUT DON'T SPIN IT. Balance: a falling rupee raises the cost of oil, gold, foreign degrees, travel and
  imported inputs (pump prices rose 7.4% / 8.4% in May 2026, RBI), and in 2026 the fall was sharper than many peers (single source:
  label it). The RBI itself says exchange-rate moves "can be absorbers or amplifiers" of shocks (4 Dec 2026). The REER point: in
  FY2024-25 the rupee was weaker than in 2015-16 in plain terms (NEER 91) but stronger after inflation (REER 105) - so "weaker on the
  board" did not mean "worse".
1991 FACTS EXACTLY. "20 tonnes of the government's gold leased to SBI to sell abroad (May 1991); 47 tonnes shipped by the RBI to the
  Bank of England (July 1991); together they helped raise about $600 million; the pledged gold was brought back within the year
  (Economic Survey 1991-92)." "Imports for a mere fortnight" is the budget speech's phrase (24 Jul 1991) - attribute as "the government
  told Parliament". No "India was bankrupt" - the documents say a default "had become a serious possibility" (it did not happen).
RESERVES, HONESTLY. Total reserves move with the gold price and with the dollar value of euro/yen holdings, not only with RBI dollar
  sales: between 27 Feb and 26 Jun 2026 total reserves fell $61.6 bn, of which $29.1 bn was gold (price), $32.1 bn foreign currency
  assets. Say "the RBI used part of its reserves" - not "the RBI spent $62 billion". The RBI's sale amounts were not read in an RBI
  source today (LEFT_OUT). Compare 1991 with now on the SAME measure (foreign currency assets: $975 mn vs $584.6 bn).
CAUSES ONLY WHERE SOURCED. Causal lines are sourced for 1991 (Gulf war oil prices, Economic Survey), 2013 (Fed taper signal, RBI) and
  2026 (West Asia conflict, energy prices, outflows - RBI statements). For 2008, 2020 and 2022 show dated facts side by side ("the same
  year the Fed raised rates from near zero to 4.5%") without "because".
WINNERS/LOSERS ARITHMETIC. "Rs 22,140 crore per rupee" etc. is plain arithmetic on a year's dollar flow (COMPUTED), not an estimate of
  any company's or family's gain: contracts, hedges, prices and volumes all move. Say "every rupee on the rate changes the rupee value
  of a year's software exports by about Rs 22,000 crore - on paper". No company named as a winner (no stock angle).
CURRENCY-NOTE IMAGES. Indian law makes it an offence to make or use a document resembling a currency note or bank-note (Bharatiya Nyaya
  Sanhita s.182, formerly IPC s.489E - SECOND, bare-act mirror). The RBI's own currency FAQ, read today, gives no permission for
  reproductions. So: prefer COINS (public-domain photos below) and charts; if a note is drawn, make it a GENERIC block clearly not a
  real note (no RBI name, no portrait, no serial number, no real colours or size, labelled "illustration"). No full-frame photo of
  a real banknote; a small, angled, partial note in a wider photo only if unavoidable. Same for US dollar bills (the repo's
  dollar_bills_100s.jpg is a photo of real notes - use small or not at all).
VOICE. "rupees per dollar" not "INR"; "ninety-two point nine one"; "three rupees thirty-two paise"; "F-C-N-R B deposits" -> say "NRI
  dollar deposits"; "FBIL" -> "the official benchmark, FBIL" (eff-bill?) - check pronunciation or avoid; "REER" -> say "the real
  exchange rate"; "lakh/crore" with US$ equivalents only where sourced.
"""

STORY = """
Hook + six chapters, ~1,300-1,600 words, facts only from this file. Spine: the rupee "falls" mostly because prices in India rise faster
than in the US, plus swings from oil and money flows; the RBI smooths the swings but does not fix a level; and a weaker number is not
the same as a weaker economy.

HOOK (<= 45 s). Frame 0, true scale: a short bar - Rs 3.32 for one US dollar (1947-48, RBI's own table) - beside a bar 28 times taller:
Rs 92.91 (FBIL, 23 December 2026). Question in huge type: WHY DOES THE RUPEE KEEP FALLING? Twist, still in the hook: "In July 1991, when
a dollar cost about 26 rupees, India had foreign currency for about two weeks of imports and was sending gold abroad. On 18 December
2026, at about 93 rupees, it held US$ 700.9 billion." So a weaker rupee and a stronger India at the same time? Promise: the history,
the three forces, what the RBI does, who wins and loses, and what an ordinary family can honestly take from it.
OPEN LOOP A: "Why does it keep falling, decade after decade?" (pays ch. 3)
OPEN LOOP B: "Does the RBI try to stop it - and why doesn't it?" (pays ch. 4)
OPEN LOOP C: "Is a weaker rupee actually bad?" (pays ch. 5)

1. THE FIXED YEARS (1947-1990). After 1947 the rupee was pegged to the pound sterling (RBI): about Rs 3.32 a dollar (1947-48). On 19 Sep
   1949 it was devalued 30.5% with the sterling area - about Rs 4.78 - and stayed there for 17 years (RBI table: 4.76-4.79). 6 June
   1966: Rs 4.76 -> Rs 7.50 overnight, a 36.5% devaluation (the dollar cost 57.5% more rupees). From 1975 the RBI set it against a basket
   within a +/-5% band; it drifted to about Rs 17.50 by 1990. A fixed rate can't follow prices - pressure builds. Loop: "In 1991, it broke."

2. 1991: TWO WEEKS OF DOLLARS (do not repeat L036). Oil spiked with the Gulf war; foreign currency fell from $3.1 billion (Aug 1990) to
   $975 million (12 Jul 1991, RBI). The government told Parliament reserves would pay for imports for "a mere fortnight" (24 Jul 1991).
   Gold went abroad: 20 tonnes leased to SBI to sell (May 1991), 47 tonnes shipped by the RBI to the Bank of England (July) - about
   $600 million together; it came back within the year. 1 and 3 July 1991: the rupee cut about 18%, "in line with the inflation
   differential" (RBI) - plant the inflation idea here. March 1992: LERMS, 60% at market rates; 1 March 1993: one rate, set by the market;
   then about Rs 31.37 for two and a half years. Loop: "So once the market decides - why does the line keep climbing?"

3. THE THREE FORCES - pays LOOP A.
   (a) Prices: since 1993 Indian prices rose about 7.5 times, US prices about 2.2 times - a gap of about 3.9% a year. The rupee fell
       about 3.3% a year. Two lines on one chart, close but not identical (COMPUTED; honest that it's not exact).
   (b) The current account: FY2025-26 India paid $173.9 billion for petroleum and $72 billion for gold, but earned $421.3 billion from
       services ($221.4 billion software) and received about $150.7 billion in remittances (2025, the world's largest - 2.3 times Mexico).
       Net: a deficit of just $25.2 billion, 0.6% of GDP (RBI). Oil is the swing: Indian basket $114.5 (Apr 2026).
   (c) Money flows: when US rates rise or fear spreads, foreign money leaves. 22 May 2013, the Fed hinted at tapering: Rs 55.52 -> Rs 68.36
       by 28 Aug, 98 days (RBI), as foreign investors pulled $13.4 billion. 2022: the Fed went from near zero to 4.5%; the rupee crossed
       80 (29 Aug 2022), the year the broad dollar index hit 128.45 (26 Sep 2022) - say "the same year", no causal claim beyond the
       dated facts. 2026: oil above $110 and FPI outflows ($9.3 billion, Apr-Sep) - record Rs 96.84 on 20 May 2026, even though the
       broad dollar index was slightly LOWER than in January (FRED): this one was about India's oil bill and outflows. Loop: "So where was the RBI?"

4. WHAT THE RBI DOES - pays LOOP B. It holds reserves and sells (or buys) dollars to smooth moves; in its own words (5 Jun 2026): "We do
   not target any specific level or band; instead, we allow the exchange rate to be determined by market forces." 2026 in one chart:
   reserves $728.5 bn (27 Feb) -> $666.9 bn (26 Jun) - foreign currency assets down $32.1 bn (where the RBI's dollar sales show, along with
   valuation changes), the rest mostly a lower gold price; on 8 Jun 2026 it opened a swap window for NRI dollar deposits
   (3-5 years) - $122.8 bn of net NRI deposits flowed in during Jul-Sep - reserves hit $785.7 bn (4 Sep); the rupee came back to
   Rs 92.91 (23 Dec). It did the same in 2013 ($34 bn). "Managed float": the market sets the level, the RBI smooths the speed.
   Loop: "But someone still pays when the rupee falls - and someone gains."

5. WINNERS, LOSERS, AND IS WEAKER WORSE? - pays LOOP C. On paper, each rupee on the rate changes the rupee value of a year's flows by:
   software exports +Rs 22,140 crore (dollar-invoiced, RBI), remittances +Rs 15,071 crore for families, petroleum imports +Rs 17,390
   crore for importers (COMPUTED). At the pump: petrol +7.4%, diesel +8.4% in May 2026 (RBI). A student's $50,000 year: Rs 39.3 lakh at
   2022's average rate, Rs 46.5 lakh at 23 Dec 2026's (+18%). Then the real-terms view: in FY2024-25 the rupee was 9% weaker than in
   2015-16 against 40 currencies - but 5% STRONGER after inflation (RBI NEER 91 vs REER 105). The rupee's "fall" mostly cancels India's
   higher inflation; it keeps exports competitive (the RBI said so of 1991 and 1993). Optional contrast: Japan's yen went from 80 (2012)
   to 151 (2024) per dollar; nobody calls Japan poor. Balance: when the fall is fast (2013, 2026), it hurts - inflation and costs rise.

6. WHAT YOU CAN HONESTLY TAKE. (1) If you will pay in dollars - a foreign degree, a trip, an EMI abroad - plan in rupees and keep a cushion:
   in 2013 the same $50,000 went from Rs 27.8 lakh to Rs 34.2 lakh in 98 days. (2) A record low is a headline, not a signal: 20 May 2026's
   Rs 96.84 was followed by Rs 92.91 on 23 Dec. (3) Watch the drivers, not the tick: the inflation gap, oil, US rates. (4) The RBI smooths;
   it doesn't promise a level - and it said so. No product, no trade, no forecast. END: pull back to the hook - the 28x bar, now with the
   inflation-gap line drawn over it, labelled "mostly prices".
"""

PHOTOS = """
Freely licensed leads only (CC BY, CC BY-SA, CC0, public domain). Nothing downloaded. Commons API answered 429; category and file pages
were read as HTML (low rate) on 31 Dec 2026. tools/fetch_photo.py takes only CC BY / CC0 / PD: CC BY-SA files need the film agent's
care (credit + same licence for the photo) or a CC BY alternative. LOOK at every file before use (no identifiable private person as the
subject, no politician, no logo as artwork).
ALREADY IN THE REPO (credited, reusable):
- assets/photos/gold_bars_stack.jpg - "Gold Bars - City Museum of Melbourne", Brian Giesen, CC BY 2.0,
  https://www.flickr.com/photos/13658024@N00/3533411678 (generic gold; NOT India's 1991 gold - caption "gold bars (illustrative)").
- assets/photos/federal_reserve_eccles_building.jpg - "The Fed", pedrik, CC BY 2.0, https://www.flickr.com/photos/24388834@N04/27212720518
  (the US Federal Reserve, for "US rates"); also federal_reserve_building.jpg (Ken_Mayer, CC BY 2.0).
- assets/photos/airport_baggage_claim_suitcases.jpg - ToastyKen, CC BY 2.0, https://www.flickr.com/photos/24226200@N00/2619866851
  (students/travel abroad; check no face is the subject).
- assets/photos/india_vegetable_market.jpg - shankar s., CC BY 2.0, https://www.flickr.com/photos/77742560@N06/7637716258 (Indian prices).
- assets/photos/dalal_street_mumbai.jpg / bse_building_mumbai.jpg (Niyantha, CC BY 2.0) - only if FPI money is shown as "the market".
- assets/photos/dollar_bills_100s.jpg (Ervins Strauhmanis, CC BY 2.0) - real US notes: small or not at all (CARE).
- (Do NOT use bank_of_canada_gold_vault.jpg as India's gold, or yen_banknotes_on_blue.jpg except for the optional Japan contrast.)
RBI BUILDING, MUMBAI (exterior):
- BEST (CC BY): https://commons.wikimedia.org/wiki/File:Reserve_Bank_of_India,_Mumbai_HQ_in_September_2024.jpg - DesiBoy101, CC BY 4.0,
  22 Sep 2024, 4000x3000. Recent; no people listed - look first.
- https://commons.wikimedia.org/wiki/File:Mumbai,_reserve_bank_of_india_01.jpg - Sailko, CC BY 3.0, 1 Nov 2019, 3752x2808 (also L036's lead).
- https://commons.wikimedia.org/wiki/File:Side_angle_view_of_RBI,_Mumbai.jpg - AmanAgrahari01, CC BY-SA 4.0, 720x1280 (portrait; small).
- https://commons.wikimedia.org/wiki/File:RBI-Entrance.jpg - CC BY-SA 2.5/3.0/GFDL, 700x418 (small; the emblem is in frame - not as a logo).
RUPEE COINS (preferred over notes):
- https://commons.wikimedia.org/wiki/File:11_types_of_coins.JPG - Bhaskaranaidu, PUBLIC DOMAIN, 2592x1944 (L037's lead).
- https://commons.wikimedia.org/wiki/File:6_types_of_one_re..JPG - Bhaskaranaidu, PUBLIC DOMAIN, 2592x1944 (six kinds of Re 1 coin).
- https://commons.wikimedia.org/wiki/File:3_types_of_5_rupees_coins.JPG - Bhaskaranaidu, PUBLIC DOMAIN, 2592x1944.
- https://commons.wikimedia.org/wiki/File:1%E2%82%B9_coin.jpg - 7kaif, CC BY 3.0, 21 Aug 2022, 4160x3120 (one Re 1 coin, close-up).
  (Use as generic "rupee coins"; no claim about a coin's design or year.)
CONTAINER PORT (India):
- BEST (CC BY): https://commons.wikimedia.org/wiki/File:Chennai_Port_Container_terminal.JPG - VtTN, CC BY 3.0, 16 Mar 2011, 5184x3456
  ("Chennai Port Container terminal viewed from Marina").
- https://commons.wikimedia.org/wiki/File:Chennai_Container_Terminal_-_panoramio.jpg - raguleo, CC BY 3.0, 2010, 800x600 (small).
- https://commons.wikimedia.org/wiki/File:JNPT_Port_container_handling.jpg - Ccmarathe, CC BY-SA 4.0 / GFDL, 29 Nov 2017, 5344x3006
  (Nhava Sheva, cranes and containers - strong image, SA licence).
- https://commons.wikimedia.org/wiki/File:Mundra_port.jpg - Vijay8808, CC BY-SA 4.0, 26 Jan 2019, 4160x3120 (no company name in caption).
- AVOID in Category:Jawaharlal_Nehru_Port: the files showing politicians at foundation-stone ceremonies.
OIL TANKER:
- BEST (public domain): https://commons.wikimedia.org/wiki/File:Oil_tanker_Abqaiq_in_2003.jpg - U.S. Navy photo (Andrew M. Meyers),
  public domain, 29 Jun 2003, 3008x1960 (a supertanker at an offshore terminal). Caption only "an oil tanker" - do not mention where.
- https://commons.wikimedia.org/wiki/File:Alaskan_Navigator_in_Long_Beach_Harbor.jpg - Jon DiNisio, CC BY-SA 4.0, 11 Jul 2018, 4032x2268.
- https://commons.wikimedia.org/wiki/File:AK_Navigator_Inbound_Golden_Gate.jpg - Jon DiNisio, CC BY-SA 4.0, 10 Dec 2018, 4032x2268.
- Not suitable: File:MT_Pratibha_Cauvery.jpg (Vinoth Chandar, CC BY 2.0) shows a GROUNDED Indian tanker being salvaged (2012) - an
  accident, wrong mood.
DRAW, DON'T PHOTOGRAPH: the 28x rate bars, the 80-year line, the inflation-gap vs rupee lines, the reserves dot grid (1 vs 600), the
  current-account stacks, remittance bars, the 2026 reserves line, NEER vs REER, a weekly reserves "meter", the swap mechanism (bank
  sells dollars to the RBI now at the FBIL rate, buys them back at the same rate in 3-5 years), a simple world map pin for the Bank of
  England (1991 gold route Mumbai -> London) as a schematic. Documents may appear as labelled RECREATIONS quoting only the sentences in
  this file (the 24 Jul 1991 "mere fortnight" line, the Economic Survey gold sentence, the RBI's "We do not target any specific level or
  band"), listed in photos.json "recreations"; no RBI or government emblem as artwork.
DO NOT USE: photos of any politician or RBI governor, 1991 press photos of the gold shipment (none free found), real banknotes full-frame,
  AI images of people or events, bank/forex-dealer advertising, stock photos implying a product.
"""
# ===================================================================================================================
# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================
# ===================================================================================================================

# ======================================================================================================================
# ================================ THE FILM BLOCK (stage 1, 31 Dec 2026): everything the film shows or says ===========
# Built ONLY from the MODEL BLOCK above (no new research). Every string that carries a figure is computed and asserted
# here; chapters read them as F.NAME. Later stages add their own blocks below this one (above the "later stages" line).
# ======================================================================================================================

def grp(n):
    """Indian digit grouping: 6471516 -> '64,71,516'"""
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


def inr(v, d=2):
    """'₹92.91' (rupees per dollar, d decimals)"""
    return f"₹{v:,.{d}f}"


def usd_bn(v_bn, d=1):
    return f"${v_bn:,.{d}f} BILLION"


_MON = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
_DAY = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]


def dmy(d):
    return f"{d.day} {_MON[d.month - 1]} {d.year}"


def day_s(d):
    return f"{_DAY[d.weekday()]} {dmy(d)}"


assert grp(6471516) == "64,71,516" and grp(22140) == "22,140" and grp(100000) == "1,00,000" and grp(975) == "975"
assert dmy(date(2026, 12, 23)) == "23 DEC 2026" and day_s(date(2026, 12, 23)) == "WED 23 DEC 2026"

# ---------------------------------------------------------------------------------------------- honesty labels
RECREATION = "RECREATION"
COMPUTED = "COMPUTED"
NOMINAL = "ALL ₹ FIGURES NOMINAL"
ILLUSTRATION = "ILLUSTRATION"
DISCLAIMER = "For education only. Not financial advice. Not a forecast."
NOT_ADVICE = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT A FORECAST"
DRAWN_COINS = "DRAWN COINS AND WEIGHTS ARE GENERIC, NOT REAL DESIGNS"

# ---------------------------------------------------------------------------------------------- source types (one per label)
SRC_RBI_FY = "RBI · FISCAL-YEAR AVERAGE"                 # 1945-46 .. 1963-64 [RBI-FAQ-1945-71]
SRC_WB = "WORLD BANK (IMF) · CALENDAR-YEAR AVERAGE"      # 1960-2025 annual [WB-WDI]
SRC_NY = "NEW YORK RATE · FED H.10"                      # 1991 / 1993 days [FRED-FX]
SRC_RBI_REF = "RBI REFERENCE RATE"                       # 2000-2018 days [RBI-REF]
SRC_FBIL = "FBIL REFERENCE RATE"                         # since 10 Jul 2018 [FBIL]
SRC_RBI_CHRON = "RBI CHRONOLOGY"                         # devaluation dates and percentages [RBI-CHRON]

# ---------------------------------------------------------------------------------------------- the dated "today" figures
LATEST_S = inr(LATEST["rate"])                                                    # ₹92.91
assert LATEST_S == "₹92.91" and LATEST["date"] == date(2026, 12, 23)
LATEST_LABEL = f"{LATEST_S} PER DOLLAR · {dmy(LATEST['date'])} · {SRC_FBIL}"
assert LATEST_LABEL == "₹92.91 PER DOLLAR · 23 DEC 2026 · FBIL REFERENCE RATE"
RES_BN = RESERVES_LATEST["usd_mn"] / 1000                                         # 700.869
RES_S = usd_bn(RES_BN)                                                            # $700.9 BILLION
RES_LABEL = f"RESERVES {RES_S} · AS ON {dmy(RESERVES_LATEST['date'])} · RBI"
assert RES_LABEL == "RESERVES $700.9 BILLION · AS ON 18 DEC 2026 · RBI"
FCA_BN = RESERVES_LATEST["fca_mn"] / 1000                                         # 584.629
FCA_S = usd_bn(FCA_BN)                                                            # $584.6 BILLION
assert FCA_S == "$584.6 BILLION"
LOW_2026_S = inr(RECORD_2026["rate"])                                             # ₹96.84 (FBIL's weakest REFERENCE rate of 2026 to 23 Dec)
LOW_2026_LABEL = f"WEAKEST REFERENCE RATE OF 2026 (TO {dmy(LATEST['date'])[:-5]}): {LOW_2026_S} · {dmy(RECORD_2026['date'])[:-5]} · FBIL"
assert LOW_2026_LABEL == "WEAKEST REFERENCE RATE OF 2026 (TO 23 DEC): ₹96.84 · 20 MAY · FBIL"
assert round(RECORD_2026["rate"]) == 97                                           # voice: "about ninety-seven rupees at its weakest"
AS_OF_DEC = "AS OF DECEMBER 2026"                                                 # Fed and RBI rates

# ---------------------------------------------------------------------------------------------- THE UNIT
UNIT_COIN = "ONE COIN = ₹1"
UNIT_COIN_SUB = "A ROW OF COINS = THE RUPEES ONE US DOLLAR COST"
UNIT_TOKEN = "ONE BRASS TOKEN = $1 BILLION"                     # for dollar amounts (stages 2-4: reserves, flows)
UNIT_WEEK = "ONE SQUARE = ONE WEEK OF IMPORTS"
WEEKS_PER_MONTH = 52 / 12
COVER_1991_WEEKS = 2                                            # "a mere fortnight" [BUDGET-1991]; "two weeks" [BUDGET-1992]
COVER_2026_MONTHS = 10                                          # "around 10 months" [RBI-GOV-2026-12]
COVER_2026_WEEKS = COVER_2026_MONTHS * WEEKS_PER_MONTH          # 43.3 squares (same measure: import cover)
assert round(COVER_2026_WEEKS, 1) == 43.3 and round(COVER_2026_WEEKS / COVER_1991_WEEKS) == 22

# ---------------------------------------------------------------------------------------------- 1A · the hook (true scale)
HOOK_Q = ("WHY DOES THE RUPEE", "KEEP FALLING?")
A_R1 = dict(label="1947-48", fig=inr(rate_1947), coins=rate_1947, note="RBI FISCAL-YEAR AVERAGE · TIED TO STERLING")
A_R2 = dict(label=dmy(LATEST["date"]), fig=LATEST_S, coins=LATEST["rate"], note=SRC_FBIL)
assert A_R1["fig"] == "₹3.32" and A_R2["fig"] == "₹92.91"
A_TIMES = f"×{round(hook_mult)}"                                                  # ×28 ("twenty-eight times")
assert A_TIMES == "×28"
A_TIMES_SUB = "AS MANY RUPEES FOR ONE DOLLAR"
A_READ = ("THE RATE = RUPEES FOR $1", "BIGGER NUMBER = WEAKER RUPEE")
YEARS_SPAN = round(years_1947_2026)                                               # 79 ("seventy-nine years", finale)
assert YEARS_SPAN == 79

# ---------------------------------------------------------------------------------------------- 1B · the twist (same measure)
B_HEAD = "IMPORT COVER: THEN AND NOW"
B_91 = dict(label="JULY 1991", fig="≈ ₹26", note=f"8 JUL 1991: {inr(25.86)} · {SRC_NY}",
            cover="≈ 2 WEEKS", cover_src="“A MERE FORTNIGHT” · BUDGET SPEECH · 24 JUL 1991")
assert round(DATED_RATES[3][1]) == 26 and DATED_RATES[3][0] == date(1991, 7, 8)     # 25.86 New York, 8 Jul 1991 ("about twenty-six")
B_26 = dict(label="LATE 2026", fig="≈ ₹93", note=LATEST_LABEL,
            cover="≈ 10 MONTHS", cover_src="“AROUND 10 MONTHS” · RBI · 4 DEC 2026")
assert round(LATEST["rate"]) == 93 and round(FBIL_2026_MONTHLY["Nov"]) == 94 and round(FBIL_2026_MONTHLY["Dec (to 23rd)"]) == 93
B_GOLD = "GOLD SHIPPED ABROAD · MAY AND JULY 1991"
B_RES = RES_LABEL
B_HOW = "WEAKER RUPEE, STRONGER POSITION?"

# ---------------------------------------------------------------------------------------------- 1C · three open questions
LOOPS = [
    ("QUESTION A", "WHY THE LONG CLIMB,", "EVER SINCE 1947?", "OPENED IN III"),
    ("QUESTION B", "THE RBI:", "CAN IT HOLD THE LINE?", "OPENED IN IV"),
    ("QUESTION C", "WEAKER = WORSE?", "WHO GAINS, WHO PAYS", "OPENED IN V"),
]
C_HEAD = "THREE SEALED LEDGERS"

# ---------------------------------------------------------------------------------------------- 1D · tied to sterling, 1949
D_HEAD = "THE FIXED YEARS"
D_TIED = "PEGGED TO STERLING · RBI"
D_R47 = dict(label="1947-48", fig=inr(rate_1947), note=SRC_RBI_FY)
D_DEV49 = f"19 SEP 1949 · DEVALUED {DEVALUATION_1949['rupee_value_fall_pct']}%"
assert D_DEV49 == "19 SEP 1949 · DEVALUED 30.5%"
D_DEV49_NOTE = "WITH OTHER STERLING-AREA COUNTRIES · " + SRC_RBI_CHRON
D_R50 = dict(label="1950-51 TO 1963-64", fig="≈ " + inr(OFFICIAL_1960_65), note="RBI FISCAL-YEAR AVERAGES: ₹4.76–4.79")
_fy50s = [v for k, v in RATE_FY_RBI.items() if k >= "1950-51"]
assert round(OFFICIAL_1960_65, 2) == 4.76 and round(min(_fy50s), 2) == 4.76 and round(max(_fy50s), 2) == 4.79
FLAT_YEARS = (DEVALUATION_1966["date"] - DEVALUATION_1949["date"]).days / 365.25          # 16.7: "almost seventeen years"
assert 16.5 < FLAT_YEARS < 17
D_FLAT = f"SEP 1949 TO JUN 1966 · ≈ {FLAT_YEARS:.1f} YEARS · {COMPUTED}"
assert D_FLAT == "SEP 1949 TO JUN 1966 · ≈ 16.7 YEARS · COMPUTED"

# ---------------------------------------------------------------------------------------------- 1E · 6 June 1966
E_HEAD = f"{day_s(DEVALUATION_1966['date'])}"                                       # MON 6 JUN 1966
assert E_HEAD == "MON 6 JUN 1966"
E_BEFORE = dict(fig=inr(OFFICIAL_1960_65), note="OFFICIAL RATE 1960–65 · " + SRC_WB)
E_AFTER = dict(fig=inr(DEVALUATION_1966["after"]), note="FROM 6 JUN 1966 · " + SRC_RBI_CHRON)
assert E_BEFORE["fig"] == "₹4.76" and E_AFTER["fig"] == "₹7.50"
E_MORE = f"+{more_rupees_1966 * 100:.1f}%"                                          # +57.5% rupees per dollar
E_DEV = f"−{value_fall_1966 * 100:.1f}%"                                            # −36.5% dollar value of a rupee
assert E_MORE == "+57.5%" and E_DEV == "−36.5%"
E_MORE_SUB = ("RUPEES NEEDED", "PER DOLLAR")
E_DEV_SUB = ("DOLLAR VALUE OF", "ONE RUPEE · THE RBI'S MEASURE")
E_SAME = "ONE EVENT, TWO MEASURES"
E_USD100 = (100 / OFFICIAL_1960_65, 100 / DEVALUATION_1966["after"])               # $21.00 -> $13.33 for ₹100 (COMPUTED)
E_USD100_S = tuple(f"${v:.2f}" for v in E_USD100)
assert E_USD100_S == ("$21.00", "$13.33") and round((1 - E_USD100[1] / E_USD100[0]) * 100, 1) == 36.5

# ---------------------------------------------------------------------------------------------- 1F · the basket, 1990, the snap
F_BASKET = "FROM 25 SEP 1975: TIED TO A BASKET"
F_BAND = "SET BY THE RBI · ±5% BAND · TO 1992"
F_R90 = dict(label="1990", fig=inr(RATE_WB[1990]), note=SRC_WB)
assert F_R90["fig"] == "₹17.50"
F_ROWS = [(yr, f"{yr} · {inr(RATE_WB[yr])}", RATE_WB[yr]) for yr in (1975, 1980, 1985, 1990)]   # the drift (World Bank)
assert [r[1] for r in F_ROWS] == ["1975 · ₹8.38", "1980 · ₹7.86", "1985 · ₹12.37", "1990 · ₹17.50"]
F_SNAP = "1991"
F_NEXT = "NEXT: II · 1991"

# ---------------------------------------------------------------------------------------------- the voice's figures (II-VI), asserted now
V_FCA90 = FCA_1990_AUG_USD / BN                     # 3.1 ("three point one billion dollars that August")
V_FCA91 = FCA_1991_LOW["usd"] / M                   # 975 ("nine hundred and seventy-five million dollars", 12 Jul 1991)
assert V_FCA90 == 3.1 and V_FCA91 == 975 and FCA_1991_LOW["date"] == date(1991, 7, 12)
assert [g["tonnes"] for g in GOLD_1991] == [20, 47] and GOLD_1991_RAISED_USD == 600 * M
assert DEVALUATION_1991["rupee_value_fall_pct"][0] == 18                            # "about eighteen percent"
assert LERMS["market_share"] == 0.60 and LERMS["unified"] == date(1993, 3, 1)       # "sixty percent ... market rates"; 1 Mar 1993
assert round(G93["india_mult"], 1) == 7.5 and round(G93["us_mult"], 1) == 2.2         # "seven and a half times" / "two point two times"
assert round(G93["gap_pa"] * 100, 1) == 3.9 and round(G93["rupee_pa"] * 100, 1) == 3.3
assert TAPER_2013["signal"] == date(2013, 5, 22) and taper_days == 98
assert round(TAPER_2013["rate_signal"], 2) == 55.52 and round(TAPER_2013["rate_low"], 2) == 68.36
assert TAPER_2013["fii_out_usd"] / BN > 13                                         # (screen) "over $13.4 billion"
assert round(FY26["pol_m"]) == 174 and round(GOLD_IMPORTS_FY26["usd_bn"]) == 72     # "a hundred and seventy-four" / "seventy-two"
assert round(FY26["services_x"]) == 421 and SOFTWARE_FY26["usd_bn"] / FY26["services_x"] > 0.5   # "over half of it from software"
assert round(REMITTANCES_WB["India 2025"]) == 151                                   # "a hundred and fifty-one billion dollars a year"
assert FY26["cad"] == 25.2 and FY26["cad_pct_gdp"] == 0.6
assert round(RECORD_2026["rate"]) == 97 and dollar_index_jan_to_may_2026 < 0        # "about ninety-seven"; dollar no stronger
assert round(total_fall_feb_jun_mn / 1000, 1) == 61.6 and 0.45 < gold_fall_feb_jun_mn / total_fall_feb_jun_mn < 0.5
assert FCNR_2026["circular"] == date(2026, 6, 8) and FCNR_2026["tenor_years"] == (3, 5)
assert H1FY27["q2_nri"] == 122.8
assert round(RESERVES_2026[date(2026, 9, 4)] / 1000) == 786                         # "nearly seven hundred and eighty-six billion"
assert [round(v / 1000) * 1000 for k, v in per_rupee_crore.items()] == [22000, 15000, 17000, 7000]   # "about 22,000 / 15,000 / 17,000 crore"
assert PUMP_MAY_2026 == dict(petrol_pct=7.4, diesel_pct=8.4)
assert round(tuition_2022 / LAKH) == 39 and round(tuition_latest / LAKH, 1) == 46.5   # "about thirty-nine lakh" / "forty-six and a half"
assert round(neer_fy25_vs_base * 100) == -9 and round(reer_fy25_vs_base * 100) == 5   # "nine percent weaker" / "five percent stronger"
assert [round(x / LAKH, 1) for x in tuition_2013] == [27.8, 34.2]                   # "twenty-seven point eight" -> "thirty-four point two"
assert round(us_cpi_nov_2026 * 100, 1) == 3.7 and CPI_INDIA_NOV_2026 == 6.17
assert FED_TARGET[date(2026, 12, 10)] == 4.25 and REPO_2026[date(2026, 12, 4)] == 6.00
assert (RATE_FY_RBI["1947-48"], round(hook_mult)) == (3.3175, 28)

# ---------------------------------------------------------------------------------------------- the plates
CHAPTERS = {   # n: (numeral, title, sub) — engraved on the J plates
    1: ("I", "THE FIXED YEARS", "1947–1990 · A RATE THAT WAS SET, NOT FOUND"),
    2: ("II", "TWO WEEKS OF DOLLARS", "1990–1993 · THE PAYMENTS CRISIS"),
    3: ("III", "THE THREE FORCES", "PRICES · MONEY FLOWS · THE CURRENT ACCOUNT"),
    4: ("IV", "WHAT THE RBI DOES", "2026 · RESERVES, SMOOTHING, NO TARGET"),
    5: ("V", "WHO WINS, WHO LOSES", "ONE RUPEE ON THE RATE · AND AFTER INFLATION"),
    6: ("VI", "WHAT YOU CAN TAKE", "FOUR HABITS · NO FORECASTS"),
}
PAYOFF = {     # n: (kicker, line, accent) — engraved on the U plates as each chapter ends (drafts: a later stage may
               # override one with PAYOFF_OVERRIDE in its own block; check rule 5 against the chapter's last lines)
    1: ("CLOSED I · THE FIXED YEARS", "₹3.32 · ₹4.76 · ₹7.50 · ₹17.50", "SET BY OFFICIALS, NOT PRICES"),
    2: ("CLOSED II · 1991", "≈ 2 WEEKS OF IMPORTS · GOLD ABROAD", "FROM 1 MAR 1993: THE MARKET"),
    3: ("CLOSED III · THE THREE FORCES", "PRICES · MONEY FLOWS · CURRENT ACCOUNT", "PRICES SET THE TREND"),
    4: ("CLOSED IV · THE RBI", "NO TARGET LEVEL OR BAND", "IT SLOWS THE SPEED"),
    5: ("CLOSED V · WINNERS AND LOSERS", "EXPORTERS AND FAMILIES GAIN · IMPORTERS PAY", "WEAKER ≠ WORSE · FAST HURTS"),
    6: ("CLOSED VI · WHAT YOU CAN TAKE", "PLAN IN RUPEES · WATCH THE DRIVERS", NOT_ADVICE),
}
LEGEND = ("WHY DOES THE RUPEE KEEP FALLING?", f"{UNIT_COIN} · {UNIT_TOKEN} · {NOMINAL}",
          "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT A FORECAST")


# >>> STAGE-2 BLOCK BEGIN (insert_block39_s2.py)
# =====================================================================================================================
# ============================== THE STAGE-2 BLOCK (31 Dec 2026): chapters II-III (lines 25-51) ========================
# =====================================================================================================================
# Every on-screen string of chapters II and III that is not in the FILM BLOCK, computed from the MODEL BLOCK and the
# FILM BLOCK above and asserted. Quotes are checked word for word against the research file's docstring (__doc__, its
# line breaks folded); every source label's date too. Nothing here changes a figure the voice says. No new research.
_DOC = " ".join(__doc__.split())


def _in_doc(*phrases):
    return all(" ".join(p.split()) in _DOC for p in phrases)


def _q(*lines):
    """a quote split over typed lines: the joined words must be in the research docstring (without the marks)"""
    s = " ".join(lines).replace("“", "").replace("”", "").replace("…", "").strip()
    assert _in_doc(s), s
    return tuple(lines)


# ------------------------------------------------------------------------- dated source labels (stage 2)
SRC_ES9192 = "ECONOMIC SURVEY 1991-92"                       # [ES-1991-92]
SRC_RBI04 = "RBI · 28 JAN 2004"                              # [RBI-RCF-2004] Report on Currency and Finance 2002-03
SRC_RCF04 = "RBI · REPORT ON CURRENCY AND FINANCE"           # (its page date: 28 Jan 2004)
SRC_BUDGET91 = "BUDGET SPEECH · 24 JUL 1991"                 # [BUDGET-1991]
SRC_MMD14 = "RBI · 28 JAN 2014"                              # [RBI-MMD-2014]
SRC_BOP26 = "RBI · 8 JUN 2026"                               # [RBI-BOP-FY26]
SRC_SW26 = "RBI SURVEY · 18 SEP 2026"                        # [RBI-SW-FY26]
SRC_PTI26 = "COMMERCE MINISTRY DATA VIA PTI"                 # [PTI-GOLD-FY26] (17 Apr 2026)
SRC_WB25 = "WORLD BANK · CALENDAR 2025"                      # [WB-WDI] BX.TRF.PWKR.CD.DT
SRC_CPI = "INDIA CPI: WORLD BANK (IMF) · US CPI-U: BLS VIA FRED (2025: 11 MONTHS)"
assert _in_doc("Economic Survey 1991-92", "page dated 28 Jan 2004", "Report on Currency and Finance 2002-03",
               "budget speech of 24 Jul 1991", "28 Jan 2014", "8 Jun 2026", "18 Sep 2026", "Fri 17 Apr 2026",
               "commerce ministry data", "FP.CPI.TOTL", "BLS CPI-U", "average of 11 months")

# ------------------------------------------------------------------------- II · TWO WEEKS OF DOLLARS (lines 25-37)
# 2A 1990: the Gulf War and oil (the Economic Survey's words); foreign currency $3.1 bn in Aug 1990 (RBI) as 3.1 tokens
S2A_HEAD = "1990 · GULF WAR"
S2A_Q = _q("“The first signs of the current payments crisis", "became evident in the second half of 1990-91",
           "when the Gulf War led to a sharp increase", "in oil prices.”")
S2A_OIL = ("OIL PRICES", "UP SHARPLY")
S2A_FCA_N = V_FCA90                                                              # 3.1 tokens
S2A_FCA = usd_bn(V_FCA90)                                                        # $3.1 BILLION
S2A_FCA_SUB = ("FOREIGN CURRENCY ASSETS", "AUG 1990 · RBI")
S2A_DRAIN = "DRAINING"
assert S2A_FCA == "$3.1 BILLION" and _in_doc("from US $ 3.1 billion in August 1990")
# 2B May 1991: 20 tonnes leased to SBI to sell abroad (no buyer named); a default "had become a serious possibility"
S2B_HEAD = GOLD_1991[0]["when"].upper()                                          # MAY 1991
S2B_T = f"{GOLD_1991[0]['tonnes']} TONNES"                                       # 20 TONNES
S2B_HOW = ("LEASED TO SBI", "FOR SALE ABROAD", "OPTION TO REPURCHASE IN 6 MONTHS")
S2B_Q = _q("“A default on payments, for the first", "time in our history had become a", "serious possibility in June 1991.”")
S2_ES_HEAD = (SRC_ES9192, "THE PAYMENTS CRISIS")              # both Survey quotes: ch. 2
S2B_PHOTO = ("GOLD BARS (ILLUSTRATIVE)", "PHOTO: BRIAN GIESEN", "CC BY 2.0")
S2B_GONE = "GONE ABROAD"
assert S2B_HEAD == "MAY 1991" and S2B_T == "20 TONNES"
assert "leased by the government to the State Bank of India to sell abroad" in GOLD_1991[0]["how"]
assert "repurchase after six months" in GOLD_1991[0]["how"] and _in_doc("The Government leased 20 tonnes of gold", "This export took place in May 1991")
# 2C 1 & 3 July 1991: one row steps twice on New York rates; about 18% (RBI / Economic Survey); the RBI's reason
S2C_HEAD = "1 & 3 JULY 1991"
_ny = {d: r for d, r, _w, s in DATED_RATES if s == "[FRED-FX]" and d.year == 1991}
S2C_STEPS = [(d, r) for d, r in sorted(_ny.items())]                             # 28 Jun 21.13, 1 Jul 23.09, 3 Jul 26.28, 8 Jul 25.86
S2C_LAB = [f"{d.day} {_MON[d.month - 1]} · {inr(r)}" for d, r in S2C_STEPS]
assert S2C_LAB == ["28 JUN · ₹21.13", "1 JUL · ₹23.09", "3 JUL · ₹26.28", "8 JUL · ₹25.86"]
S2C_ROW = ("RUPEES FOR $1 IN 1991 · " + SRC_NY, "1990 AVERAGE · " + inr(RATE_WB[1990]) + " · WORLD BANK (IMF)")
S2C_CUT = f"≈ {DEVALUATION_1991['rupee_value_fall_pct'][0]}%"                   # ≈ 18%
S2C_CUT_SUB = ("OFF THE RUPEE'S DOLLAR VALUE", "RBI CHRONOLOGY · " + SRC_ES9192)
S2C_NY = f"NEW YORK: 28 JUN TO 8 JUL = {value_fall_1991_settled * 100:.1f}% · {COMPUTED}"
S2C_SETTLED = "SETTLED"
S2C_Q = _q("“…in line with the inflation differential", "with major trading partners so as to", "maintain the competitiveness of exports.”")
S2C_Q_HEAD = (SRC_RCF04 + " · 28 JAN 2004",)
S2C_FORCE = "FORCE 1 · PRICES · SEE III"
assert S2C_ROW[1] == "1990 AVERAGE · ₹17.50 · WORLD BANK (IMF)" and S2C_Q_HEAD[0].endswith("28 JAN 2004")
assert S2C_CUT == "≈ 18%" and S2C_NY == "NEW YORK: 28 JUN TO 8 JUL = 18.3% · COMPUTED"
assert _in_doc("Cumulative devaluation about 18 percent in USD terms", "a downward adjustment of about 18 per cent")
# 2D 12 July 1991: $975 million vs $584.6 billion (18 Dec 2026), the SAME measure (foreign currency assets): about 600x;
#    47 tonnes shipped by the RBI (the route is a schematic illustration; the voice names the Bank of England)
S2D_HEAD = dmy(FCA_1991_LOW["date"])                                             # 12 JUL 1991
S2D_TOK = (V_FCA90, V_FCA91 / 1000, FCA_BN)                                      # 3.1 -> 0.975 tokens; 584.6 tokens
S2D_975 = f"${V_FCA91:.0f} MILLION"                                              # $975 MILLION
S2D_975_SUB = ("FOREIGN CURRENCY ASSETS · RBI", f"AUG 1990: {S2A_FCA}", f"−{fca_1991_fall * 100:.0f}% · {COMPUTED}")
S2D_PUSH = (f"{S2D_HEAD} · FOREIGN CURRENCY ASSETS · RBI", f"−{fca_1991_fall * 100:.0f}% SINCE AUG 1990 · {COMPUTED}")   # the push-in's small labels
S2D_NOW = FCA_S                                                                  # $584.6 BILLION
S2D_NOW_SUB = f"{dmy(RESERVES_LATEST['date'])} · SAME MEASURE · RBI"            # 18 DEC 2026 · SAME MEASURE · RBI
S2D_X = f"≈ {round(fca_now_vs_1991)}×"                                           # ≈ 600×
S2D_X_SUB = "FOREIGN CURRENCY ASSETS, THEN AND NOW · " + COMPUTED
S2D_T = f"{GOLD_1991[1]['tonnes']} TONNES"                                       # 47 TONNES
S2D_HOW = ("SHIPPED BY THE RBI", "JULY 1991 · " + SRC_ES9192)
S2D_ROUTE = ("TO LONDON", "ROUTE: " + ILLUSTRATION + ",", "NOT A MAP")
assert S2D_HEAD == "12 JUL 1991" and S2D_975 == "$975 MILLION" and S2D_X == "≈ 600×" and S2D_NOW == "$584.6 BILLION"
assert S2D_975_SUB[2] == "−69% · COMPUTED" and S2D_T == "47 TONNES" and "shipped by the RBI to the Bank of England" in GOLD_1991[1]["how"]
assert _in_doc("to US $ 975 million on July 12, 1991", "ship 47 tonnes of gold to the Bank of England in July")
# 2E 24 July 1991: "a mere fortnight" (the government told Parliament; no speaker named); about $600 million; the pledged gold back
S2E_HEAD = "24 JUL 1991"
S2E_Q = _q("“The current level of foreign exchange", "reserves, in the range of Rs.2500 crores,", "would suffice to finance imports", "for a mere fortnight.”")
S2E_Q_HEAD = (SRC_BUDGET91, "THE GOVERNMENT, IN PARLIAMENT")
S2E_WEEKS = f"≈ {COVER_1991_WEEKS} WEEKS"                                        # ≈ 2 WEEKS (1B's slips)
S2E_WEEKS_SUB = UNIT_WEEK
S2E_600 = f"≈ ${GOLD_1991_RAISED_USD / M:.0f} MILLION"                          # ≈ $600 MILLION
S2E_600_SUB = ("RAISED BY THE GOLD, MAY AND JULY", SRC_ES9192)
S2E_SPOTS = (f"MAY · {GOLD_1991[0]['tonnes']} T", f"JULY · {GOLD_1991[1]['tonnes']} T")
S2E_SPOT_SUB = ("LEASED FOR SALE", "PLEDGED")
S2E_BACK = (f"PLEDGED {GOLD_1991[1]['tonnes']} T · BROUGHT BACK", "BY FEB 1992 · " + SRC_ES9192)
assert S2E_WEEKS == "≈ 2 WEEKS" and S2E_600 == "≈ $600 MILLION" and S2E_SPOTS == ("MAY · 20 T", "JULY · 47 T")
assert GOLD_1991_BROUGHT_BACK.startswith("by Feb 1992") and _in_doc("bring back the gold pledged", "This helped to raise about $ 600 million")
# 2F March 1992 (LERMS: 60% at market rates, 40% at the official rate); 1 Mar 1993 one market rate (New York 30.27 -> 33.50);
#    about Rs 31.37 from March 1993 to August 1995 (RBI); 1F's snapped thread lies loose
S2F_HEAD = f"{LERMS['start'].upper()} · LERMS"                                   # MARCH 1992 · LERMS
S2F_N = 10
S2F_K = round(LERMS["market_share"] * S2F_N)                                     # 6 of 10 slips
S2F_MKT = f"{LERMS['market_share'] * 100:.0f}%"                                  # 60%
S2F_MKT_SUB = "AT MARKET RATES"
S2F_OFF = (f"{LERMS['official_share'] * 100:.0f}%", "AT THE OFFICIAL RATE")
S2F_UNIT = "ONE SLIP = 10% OF EXCHANGE EARNINGS · " + SRC_RBI04
S2F_HEAD2 = f"{LERMS['unified'].day} MAR {LERMS['unified'].year} · ONE RATE"    # 1 MAR 1993 · ONE RATE
_ny93 = [(d, r) for d, r, _w, s in DATED_RATES if s == "[FRED-FX]" and d.year == 1993]
S2F_R0 = (f"{_ny93[0][0].day} FEB 1993 · {inr(_ny93[0][1])}", _ny93[0][1])       # 26 FEB 1993 · ₹30.27 (the dual rate's last day)
S2F_R1 = (f"{_ny93[1][0].day} MAR 1993 · {inr(_ny93[1][1])}", _ny93[1][1])       # 1 MAR 1993 · ₹33.50
S2F_R_SRC = "RUPEES FOR $1 · " + SRC_NY
S2F_UNIFIED = ("UNIFIED", "MARKET-DETERMINED · RBI")
S2F_FLAT = f"{FLAT_1993_95['period'].upper().replace('MARCH', 'MAR').replace('AUGUST', 'AUG')}: ≈ {inr(FLAT_1993_95['rate'])} · RBI"
S2F_PEG = "NO PEG · NO BAND"
S2F_NEXT = "NEXT: III · THE THREE FORCES"
assert S2F_HEAD == "MARCH 1992 · LERMS" and S2F_K == 6 and S2F_MKT == "60%" and S2F_OFF[0] == "40%"
assert S2F_HEAD2 == "1 MAR 1993 · ONE RATE" and LERMS["unified"] == _ny93[1][0]
assert S2F_R0[0] == "26 FEB 1993 · ₹30.27" and S2F_R1[0] == "1 MAR 1993 · ₹33.50"
assert S2F_FLAT == "MAR 1993 TO AUG 1995: ≈ ₹31.37 · RBI"
assert _in_doc("The balance 60 per cent of exchange earnings", "40 per cent of exchange earnings had to be surrendered",
               "became market determined", "around Rs.31.37 per US dollar")

# ------------------------------------------------------------------------- III · THE THREE FORCES (lines 38-51)
# 3A QUESTION A answered (a NEW ledger "A" opened); force 1, prices: one basket = 1993 prices; India x7.5, US x2.2
S3A_HEAD = "FIRST FORCE: PRICES"
S3A_PAGE = ("A · the long climb:", "1 · prices", "2 · money flows", "3 · the current account")   # the munim's pencil
S3A_Q = ("QUESTION A", "WHY THE LONG CLIMB?", "ANSWER: THREE FORCES")
S3A_UNIT = "ONE BASKET = PRICES IN 1993"
S3A_IN = ("INDIA", f"×{G93['india_mult']:.1f}", G93["india_mult"])               # ×7.5 (7.50 baskets)
S3A_US = ("US", f"×{G93['us_mult']:.1f}", G93["us_mult"])                        # ×2.2 (2.23 baskets)
S3A_SRC = ("CONSUMER PRICES, 1993 TO 2025 · " + COMPUTED, SRC_CPI)
S3A_PHOTO = ("AN INDIAN MARKET", "PHOTO: SHANKAR S.", "CC BY 2.0")
assert S3A_IN[1] == "×7.5" and S3A_US[1] == "×2.2"
# 3B two lines from 1993 = 100 (the price gap and rupees per dollar), only at the years with data on both
S3B_HEAD = "PRICE GAP VS RATE · 1993 = 100"
S3B_YEARS = (1993, 2000, 2024, 2025)
S3B_GAP = [100 * (CPI_INDIA[y] / CPI_INDIA[1993]) / (CPI_US[y] / CPI_US[1993]) for y in S3B_YEARS]
S3B_RUP = [100 * RATE_FRED_ANNUAL[y] / RATE_FRED_ANNUAL[1993] for y in S3B_YEARS]
assert [round(v) for v in S3B_GAP] == [100, 147, 337, 337] and [round(v) for v in S3B_RUP] == [100, 144, 267, 279]
assert round(S3B_GAP[-1]) == round(G93["gap_mult"] * 100) and round(S3B_RUP[-1]) == round(G93["rupee_mult"] * 100)
S3B_GAP_END = f"{S3B_GAP[-1]:.0f}"                                               # 337
S3B_RUP_END = f"{S3B_RUP[-1]:.0f}"                                               # 279
S3B_GAP_LAB = "PRICE GAP (INDIA ÷ US)"
S3B_RUP_LAB = "RUPEES PER $1"
S3B_GAP_PA = f"≈ {G93['gap_pa'] * 100:.1f}% A YEAR"                              # ≈ 3.9% A YEAR
S3B_RUP_PA = f"≈ {G93['rupee_pa'] * 100:.1f}% A YEAR"                            # ≈ 3.3% A YEAR
S3B_GAP_SUB = "PRICE GAP (INDIA ÷ US) · " + COMPUTED
S3B_RUP_SUB = "RUPEES PER $1 · " + COMPUTED
S3B_CLOSE = ("CLOSE, BUT NOT THE SAME", "THE RUPEE FELL A LITTLE LESS")
S3B_CHECK = ("HONESTY CHECK: FROM 1960", f"RUPEE {G60['rupee_pa'] * 100:.1f}% A YEAR · GAP {G60['gap_pa'] * 100:.1f}%",
             "FIXED YEARS HELD IT UP,", "THEN TWO DEVALUATIONS · " + COMPUTED)
S3B_BUY = 1 / G93["india_mult"]                                                  # 0.13 of a 1993 basket
S3B_BUY_S = ("WHAT ₹1 BUYS IN INDIA · " + COMPUTED, "1993", f"2025: ≈ {S3B_BUY:.2f}")
S3B_SRC_LINES = ("DOTS: THE YEARS WITH DATA FOR BOTH · " + COMPUTED, "PRICES: INDIA CPI (WORLD BANK, IMF), US CPI-U",
                 "(BLS VIA FRED; 2025 = 11 MONTHS)", "RATES: NEW YORK (FED H.10), YEAR AVERAGES")
assert S3B_GAP_PA == "≈ 3.9% A YEAR" and S3B_RUP_PA == "≈ 3.3% A YEAR" and (S3B_GAP_END, S3B_RUP_END) == ("337", "279")
assert S3B_CHECK[1] == "RUPEE 4.6% A YEAR · GAP 3.3%" and S3B_BUY_S[2] == "2025: ≈ 0.13"
# 3C force 2, money flows: 22 May 2013 (the taper signal, per the RBI); FII net outflows over $13.4 bn; Rs 55.52 -> 68.36 in 98 days
S3C_HEAD = "SECOND FORCE: MONEY FLOWS"
S3C_DATE = day_s(TAPER_2013["signal"])                                           # WED 22 MAY 2013
S3C_CAUSE = ("CAUSE, PER THE RBI:", "THE FED'S TAPER SIGNAL · " + SRC_MMD14)
S3C_PHOTO = ("THE FED, WASHINGTON", "PHOTO: PEDRIK", "CC BY 2.0")
S3C_US = ("US RATES UP", "OR FEAR")
S3C_OUT_N = TAPER_2013["fii_out_usd"] / BN                                       # 13.4 tokens
S3C_OUT = f"OVER ${S3C_OUT_N:.1f} BILLION OUT"
S3C_OUT_SUB = ("FII NET OUTFLOWS · " + UNIT_TOKEN, f"22 MAY TO {dmy(TAPER_2013['rbi_end'])[:-5]} 2013 · RBI")
S3C_R0 = (f"{dmy(TAPER_2013['signal'])[:-5]} · {inr(TAPER_2013['rate_signal'])}", TAPER_2013["rate_signal"])    # 22 MAY · ₹55.52
S3C_R1 = (inr(TAPER_2013["rate_low"]), TAPER_2013["rate_low"])                                  # ₹68.36
S3C_R1_SUB = dmy(TAPER_2013["low"])                                                             # 28 AUG 2013
S3C_DAYS = f"{taper_days} DAYS"                                                                  # 98 DAYS
S3C_ROW_SRC = SRC_RBI_REF + " · " + UNIT_COIN
assert S3C_DATE == "WED 22 MAY 2013" and S3C_OUT == "OVER $13.4 BILLION OUT" and S3C_OUT_SUB[1] == "22 MAY TO 3 SEP 2013 · RBI"
assert S3C_R0[0] == "22 MAY · ₹55.52" and S3C_R1[0] == "₹68.36" and S3C_R1_SUB == "28 AUG 2013" and S3C_DAYS == "98 DAYS"
assert _in_doc("net FII disinvestments of over US$13.4 billion", "Unlike the May 22 situation when the tapering")
# 3D / 3E force 3, the current account FY2025-26 (RBI), tokens on one scale; remittances (World Bank, calendar 2025) SEPARATE
S3D_HEAD = "THIRD FORCE: CURRENT ACCOUNT"
S3D_SUB = "FY2025-26 (APR 2025 TO MAR 2026) · " + UNIT_TOKEN
S3D_POL_N, S3D_GOLD_N = FY26["pol_m"], round(GOLD_IMPORTS_FY26["usd_bn"], 1)    # 173.9 and 72.0 tokens
S3D_SERV_N, S3D_SW_N = FY26["services_x"], SOFTWARE_FY26["usd_bn"]               # 421.3 and 221.4 tokens
S3D_OUT = ("PAID", "OUT")
S3D_IN = ("EARNED",)
S3D_POL = f"PETROLEUM ${S3D_POL_N:.1f} BN · " + SRC_BOP26
S3D_GOLD = f"GOLD ${S3D_GOLD_N:.1f} BN · " + SRC_PTI26
S3D_OUT_SUM = (f"= ${oil_plus_gold:.1f} BN", COMPUTED)
S3D_SERV = ("SERVICES", f"${S3D_SERV_N:.1f} BN · RBI")
S3D_SW = f"OF WHICH SOFTWARE ${S3D_SW_N:.1f} BN · RBI SURVEY"   # (RBI survey of 18 Sep 2026)
assert (S3D_POL_N, S3D_GOLD_N, S3D_SERV_N, S3D_SW_N) == (173.9, 72.0, 421.3, 221.4) and S3D_OUT_SUM[0] == "= $245.9 BN"
assert S3D_POL == "PETROLEUM $173.9 BN · RBI · 8 JUN 2026" and S3D_SW_N / S3D_SERV_N > 0.5
S3E_HEAD = "SENT HOME, AND THE BALANCE"
S3E_REM_N = round(REMITTANCES_WB["India 2025"], 1)                               # 150.7 tokens
S3E_REM = f"${S3E_REM_N:.1f} BN"
S3E_REM_T = ("SENT", "HOME")
S3E_REM_SUB = ("PERSONAL REMITTANCES · " + SRC_WB25,
               f"MOST OF ANY COUNTRY · {remit_india_vs_mexico:.1f}× MEXICO · {COMPUTED}",
               "A SEPARATE STACK: NOT ADDED TO THE RBI'S FY FIGURES")
S3E_CAD_N = FY26["cad"]                                                          # 25.2 tokens
S3E_CAD_T = ("DEFICIT",)
S3E_CAD = f"${S3E_CAD_N:.1f} BN"
S3E_GDP = f"{FY26['cad_pct_gdp']:.1f}% OF GDP"
S3E_CAD_SUB = ("CURRENT-ACCOUNT DEFICIT · FY2025-26 · RBI", "ALL GOODS, SERVICES, INCOME AND TRANSFERS")
assert S3E_REM == "$150.7 BN" and S3E_CAD == "$25.2 BN" and S3E_GDP == "0.6% OF GDP" and S3E_REM_SUB[1].endswith("2.3× MEXICO · COMPUTED")
# 3F the payoff of question A: prices = the trend; oil and money flows = the swings
S3F_HEAD = "QUESTION A, ANSWERED"
S3F_TREND = ("PRICES", "= THE TREND")
S3F_SWING = ("OIL · MONEY FLOWS", "= THE SWINGS")
S3F_NOTE = ILLUSTRATION + " · NOT DATA"
S3F_NEXT = "NEXT: IV · WHAT THE RBI DOES"
# <<< STAGE-2 BLOCK END


# >>> STAGE-3 BLOCK BEGIN (insert_block39_s3.py)
# =====================================================================================================================
# ============================== THE STAGE-3 BLOCK (31 Dec 2026): chapters IV-V (lines 52-80) + the 3D/3E note =========
# =====================================================================================================================
# Every on-screen string of chapters IV and V (and stage 3's honesty note at 3D / 3E), computed from the MODEL BLOCK, the
# FILM BLOCK and the STAGE-2 BLOCK above and asserted. Quotes are checked word for word against the research file's
# docstring with stage 2's _q / _in_doc. Nothing here changes a figure the voice says. No new research; no figure typed
# by hand (every number below is read from a constant above or computed from one).

# ------------------------------------------------------------------------- dated source labels (stage 3)
SRC_GOV0626 = "RBI · 5 JUN 2026"                             # [RBI-GOV-2026-06] Governor's statement (no name shown)
SRC_GOV_DOC = "GOVERNOR'S STATEMENT"
SRC_WSS = "RBI WSS"                                          # [RBI-WSS] weekly statistical supplement, "as on" dates
SRC_FCNR = "RBI CIRCULAR · 8 JUN 2026"                       # [RBI-FCNR-2026]
SRC_BOP_Q2 = "RBI · 1 DEC 2026"                              # [RBI-BOP-Q2FY27]
SRC_FRED = "FRED"                                            # [FRED-MKT] DTWEXBGS
SRC_REER = "RBI BULLETIN · 23 OCT 2026"                      # [RBI-REER] Table 37
assert _in_doc("Governor's Statement: June 05, 2026", "As on December 18, 2026", "8 Jun 2026", "1 Dec 2026",
               "DTWEXBGS (broad trade-weighted US dollar index, Jan 2006 = 100)", "dated 23 Oct 2026")

# ------------------------------------------------------------------------- III · the 3D / 3E honesty note (stage 3 fix)
# 3D shows only petroleum + gold (paid out) and services (earned); 3E adds remittances. The deficit counts everything.
S3X_NOTE = ("NOT SHOWN: EVERY OTHER IMPORT AND EXPORT OF GOODS,", "SERVICES BOUGHT ABROAD, AND INCOME FLOWS")
S3X_NOTE_E = ("NOT PICTURED: OTHER GOODS TRADE, SERVICES BOUGHT", "ABROAD, INCOME FLOWS · THE DEFICIT COUNTS THEM ALL")
assert FY26["goods_m"] > FY26["pol_m"] + GOLD_IMPORTS_FY26["usd_bn"] and FY26["goods_x"] > 0 and FY26["services_m"] > 0
assert FY26["primary_net"] != 0                                  # income flows exist and are not pictured at 3D

# ------------------------------------------------------------------------- IV · WHAT THE RBI DOES (lines 52-67)
# 4A 2026: the RBI's words (5 Jun 2026); the coin row from 1 Jan 2026 to the weakest reference rate (LOW_2026_LABEL,
#    never "record"); the broad dollar index barely moved (FRED); the Indian crude basket (Apr 2026); FPI net outflows
S4A_HEAD = "2026 · THE SLIDE"
S4A_Q = _q("“…the continuing geopolitical impasse in West Asia,", "as sharply escalating energy prices…”")
S4A_Q_HEAD = (SRC_GOV0626, SRC_GOV_DOC)
_jan26 = [(d, r) for d, r, _w, s in DATED_RATES if d == date(2026, 1, 1)][0]
S4A_R0 = (f"1 JAN · {inr(_jan26[1])}", _jan26[1])                                  # 1 JAN · ₹89.98 (FBIL, first 2026 rate)
S4A_LOW_T, S4A_LOW_F = LOW_2026_LABEL.split(": ")                                  # the exact label, on two lines
assert S4A_LOW_T + ": " + S4A_LOW_F == LOW_2026_LABEL and S4A_LOW_F == "₹96.84 · 20 MAY · FBIL"
assert S4A_R0[0] == "1 JAN · ₹89.98" and "record" not in (S4A_LOW_T + S4A_LOW_F).lower()
S4A_LOW_N = RECORD_2026["rate"]                                                    # 96.84 coins
S4A_ROW_SRC = "RUPEES FOR $1 · " + SRC_FBIL + " · " + UNIT_COIN
S4A_DXY = ("BROAD DOLLAR INDEX · " + SRC_FRED, "JAN 2006 = 100")
_dx0, _dx1 = DOLLAR_INDEX[date(2026, 1, 2)], DOLLAR_INDEX[date(2026, 5, 20)]
S4A_DXY0 = (f"2 JAN · {_dx0:.2f}", _dx0)                                           # 2 JAN · 119.61
S4A_DXY1 = (f"20 MAY · {_dx1:.2f}", _dx1)                                          # 20 MAY · 119.16
S4A_DXY_CH = f"BARELY MOVED: {dollar_index_jan_to_may_2026 * 100:.1f}% · {COMPUTED}".replace("-", "−")
assert S4A_DXY0[0] == "2 JAN · 119.61" and S4A_DXY1[0] == "20 MAY · 119.16" and S4A_DXY_CH == "BARELY MOVED: −0.4% · COMPUTED"
S4A_OIL = (f"${INDIAN_BASKET_2026['Apr']:.1f}", "A BARREL · INDIAN CRUDE BASKET", "APR 2026 AVERAGE", "PPAC VIA " + SRC_GOV0626)
assert S4A_OIL[0] == "$114.5" and _in_doc("averaged $114.5 in April")
S4A_FPI_N = -FY26["fpi_net"]                                                       # 16.4 tokens
S4A_FPI = f"${S4A_FPI_N:.1f} BN OUT"
S4A_FPI_SUB = ("FPI NET OUTFLOWS · FY2025-26", SRC_BOP26)
S4A_UNITS = UNIT_COIN + " · " + UNIT_TOKEN
assert S4A_FPI == "$16.4 BN OUT" and _in_doc("FPIs recorded net outflows of US$ 16.4 billion in 2025-26")
S4A_INDIA = "INDIA"
# 4B the reserves as a brass strongbox (18 Dec 2026): foreign currency assets (dollars and other currencies), gold, SDR,
#    the IMF position; sells / buys as an ILLUSTRATION with no amounts (the RBI's 2026 sale amounts are NOT confirmed)
S4B_HEAD = "FOREIGN EXCHANGE RESERVES"
S4B_TOT = (RES_S, f"AS ON {dmy(RESERVES_LATEST['date'])} · RBI")
assert "RESERVES " + S4B_TOT[0] + " · " + S4B_TOT[1] == RES_LABEL
S4B_N = dict(fca=RESERVES_LATEST["fca_mn"] / 1000, gold=RESERVES_LATEST["gold_mn"] / 1000,
             sdr=RESERVES_LATEST["sdr_mn"] / 1000, imf=RESERVES_LATEST["imf_mn"] / 1000)  # tokens ($1 bn each)
S4B_FCA = ("FOREIGN CURRENCY ASSETS", "DOLLARS AND OTHER CURRENCIES", f"${S4B_N['fca']:.1f} BN")
S4B_GOLD = ("GOLD", f"${S4B_N['gold']:.1f} BN")
S4B_SDR = ("SDR", f"${S4B_N['sdr']:.1f} BN")
S4B_IMF = ("IMF", f"${S4B_N['imf']:.1f} BN")
assert (S4B_FCA[2], S4B_GOLD[1], S4B_SDR[1], S4B_IMF[1]) == ("$584.6 BN", "$93.3 BN", "$18.2 BN", "$4.7 BN")
assert abs(sum(S4B_N.values()) - RES_BN) < 0.01                                   # the four parts make the total
S4B_SELL = ("SELLS $", "IN A FAST SLIDE")
S4B_BUY = ("BUYS $", "WHEN MONEY POURS IN")
S4B_MKT = "THE MARKET"
S4B_ILL = ILLUSTRATION + " · NO AMOUNTS"
S4B_PHOTO = ("THE RBI, MUMBAI", "PHOTO: DESIBOY101 · CC BY 4.0", "SEP 2024")
# 4C QUESTION B answered (a NEW ledger "B" opened); the RBI's words (5 Jun 2026) on two RECREATION sheets
S4C_HEAD = "QUESTION B, ANSWERED"
S4C_PAGE = ("B · hold the line?", "1 · no level, no band", "2 · damps fast swings")
S4C_Q1 = _q("“We do not target any specific level", "or band; instead, we allow the exchange",
            "rate to be determined by market forces.”")
S4C_Q2 = _q("“…we will curb excessive volatility", "and prevent disorderly market movements.”")
S4C_Q_HEAD = (SRC_GOV0626, SRC_GOV_DOC)
S4C_Q2_HEAD = ("THE SAME STATEMENT", SRC_GOV0626)
S4C_SLIP = ("QUESTION B", "CAN IT HOLD THE LINE?", "ANSWER: NO TARGET; IT DAMPS SWINGS")
# 4D / 4E reserves in 2026 on ONE axis from 0 (RBI WSS, as-on dates), in bands: foreign currency assets, gold, SDR + IMF
_RD = [date(2026, 2, 27), date(2026, 6, 26), date(2026, 9, 4), date(2026, 12, 18)]
S4_RES = [dict(d=d, lab=f"{d.day} {_MON[d.month - 1]}", tot=RESERVES_2026[d] / 1000, fca=FCA_2026[d] / 1000,
               gold=GOLD_RES_2026[d] / 1000, other=(RESERVES_2026[d] - FCA_2026[d] - GOLD_RES_2026[d]) / 1000) for d in _RD]
S4_RES_LAB = [f"{p['lab']} · ${p['tot']:.1f} BN" for p in S4_RES]
assert S4_RES_LAB == ["27 FEB · $728.5 BN", "26 JUN · $666.9 BN", "4 SEP · $785.7 BN", "18 DEC · $700.9 BN"]
assert all(0 < p["other"] < 25 for p in S4_RES) and RESERVES_2026[_RD[3]] == RESERVES_LATEST["usd_mn"]
assert max(RESERVES_2026.values()) == RESERVES_2026[_RD[2]] and min(RESERVES_2026.values()) == RESERVES_2026[_RD[1]]
S4_RES_AXIS = "ONE AXIS FROM $0 · " + SRC_WSS + ", AS-ON DATES"
S4_RES_KEY = ("FOREIGN CURRENCY ASSETS", "GOLD, AT MARKET PRICES", "SDR + IMF")
S4_RES_JOIN = "DOTS: DATED WEEKS · STRAIGHT JOINS"
S4D_HEAD = "RESERVES IN 2026"
S4D_FALL = f"−${total_fall_feb_jun_mn / 1000:.1f} BN"                                  # −$61.6 BN
S4D_FALL_SUB = "27 FEB TO 26 JUN · " + SRC_WSS
S4D_FALL_N = (fca_fall_feb_jun_mn / 1000, gold_fall_feb_jun_mn / 1000,
              (total_fall_feb_jun_mn - fca_fall_feb_jun_mn - gold_fall_feb_jun_mn) / 1000)   # 32.06 / 29.09 / 0.41 tokens
S4D_GOLD_SHARE = gold_fall_feb_jun_mn / total_fall_feb_jun_mn                         # 0.473: "nearly half"
S4D_GOLD = (f"GOLD: −${S4D_FALL_N[1]:.1f} BN", "VALUED AT A LOWER PRICE", f"≈ {S4D_GOLD_SHARE * 100:.0f}% OF THE FALL · {COMPUTED}")
S4D_FCA = (f"FOREIGN CURRENCY: −${S4D_FALL_N[0]:.1f} BN", "PART OF IT USED TO STEADY THE RUPEE",
           "WITH VALUATION CHANGES", "NO SALE AMOUNT SHOWN")
S4D_OTHER = f"+ ${S4D_FALL_N[2]:.1f} BN SDR AND IMF"
S4D_FALL_T = "THE FALL, AS TOKENS · " + UNIT_TOKEN
assert S4D_FALL == "−$61.6 BN" and S4D_GOLD[0] == "GOLD: −$29.1 BN" and S4D_FCA[0] == "FOREIGN CURRENCY: −$32.1 BN"
assert S4D_GOLD[2] == "≈ 47% OF THE FALL · COMPUTED" and 0.45 < S4D_GOLD_SHARE < 0.5 and S4D_OTHER == "+ $0.4 BN SDR AND IMF"
assert abs(sum(S4D_FALL_N) - total_fall_feb_jun_mn / 1000) < 1e-9
# 4E the swap window (history: 8 Jun to 16 Oct 2026), net NRI deposits Jul-Sep 2026, reserves to the 2026 high (4 Sep)
S4E_HEAD = f"{FCNR_2026['circular'].day} JUN 2026 · SWAP WINDOW"                        # 8 JUN 2026 · SWAP WINDOW
S4E_LEG1 = ("FIRST", "THE BANK SELLS $ TO THE RBI", "AT THE " + SRC_FBIL)
S4E_LEG2 = (f"AT MATURITY ({FCNR_2026['tenor_years'][0]} TO {FCNR_2026['tenor_years'][1]} YEARS)", "IT BUYS THEM BACK",
            "AT THE SAME RATE")
S4E_WHO = ("FOR FRESH FCNR(B) DEPOSITS", SRC_FCNR, f"HISTORY: OPEN TO {dmy(FCNR_2026['window_until'])}",
           "NOT A RECOMMENDATION")
assert S4E_HEAD == "8 JUN 2026 · SWAP WINDOW" and S4E_LEG2[0] == "AT MATURITY (3 TO 5 YEARS)"
assert S4E_WHO[2] == "HISTORY: OPEN TO 16 OCT 2026"
assert _in_doc("the bank will sell US Dollars to RBI at FBIL Reference Rate", "at the same rate as the first leg",
               "minimum tenor of three years and maximum tenor of five years", "remain open up to October 16, 2026")
S4E_NRI_N = H1FY27["q2_nri"]                                                      # 122.8 tokens
S4E_NRI = f"${S4E_NRI_N:.1f} BN"
S4E_NRI_SUB = ("NET NRI DEPOSITS · JUL-SEP 2026", SRC_BOP_Q2)
assert S4E_NRI == "$122.8 BN" and _in_doc("recorded a net inflow of US$ 122.8 billion in Q2:2026-27")
S4E_HIGH = "2026 HIGH · " + SRC_WSS
S4E_LATEST = RES_LABEL.replace("RESERVES ", "")                                    # $700.9 BILLION · AS ON 18 DEC 2026 · RBI
S4E_2013 = ("2013: FCNR(B) FUNDS AND SWAPS", f"BROUGHT ${TAPER_2013['swap_inflow_usd'] / BN:.0f} BN · " + SRC_MMD14)
assert S4E_2013[1] == "BROUGHT $34 BN · RBI · 28 JAN 2014"
assert _in_doc("US$ 34 billion inflow under FCNR(B) funds and banks' overseas borrowing related swap facilities")
S4E_RES2 = "RESERVES, CONTINUED · THE SAME SCALE"
# 4F the level and the speed (a schematic, ILLUSTRATION); NEXT: V
S4F_HEAD = "LEVEL AND SPEED"
S4F_LEVEL = ("WHERE IT SITS:", "MARKET FORCES")
S4F_SPEED = ("HOW FAST IT MOVES:", "RBI SMOOTHING")
S4F_BRAKE = "A BRAKE, NOT A WALL"
S4F_NOTE = ILLUSTRATION + " · NOT DATA"
S4F_NEXT = "NEXT: V · WHO WINS, WHO LOSES"

# ------------------------------------------------------------------------- V · WHO WINS, WHO LOSES (lines 68-80)
# 5A one coin added to the rate (23 Dec 2026); a year's dollar flows as tokens: each $1 bn token x Rs 1 = Rs 100 crore
S5A_HEAD = "ONE RUPEE MORE PER DOLLAR"
S5A_ROW = (f"{dmy(LATEST['date'])} · {LATEST_S}", SRC_FBIL + " · " + UNIT_COIN)
S5A_PLUS = "+ ₹1"
S5A_PLUS_SUB = ("IF A DOLLAR COST ₹1 MORE", ILLUSTRATION)
TOKEN_X_RS1_CRORE = BN * 1 / CRORE                                                  # $1 bn x Rs 1 = Rs 100 crore
S5A_EACH = f"EACH TOKEN ($1 BN) × ₹1 = ₹{TOKEN_X_RS1_CRORE:.0f} CRORE"
assert S5A_EACH == "EACH TOKEN ($1 BN) × ₹1 = ₹100 CRORE" and S5A_ROW[0] == "23 DEC 2026 · ₹92.91"
_pr = {k.split(" (")[0]: v for k, v in per_rupee_crore.items()}
S5_CR = dict(sw=_pr["software exports FY26"], rem=_pr["remittances 2025"], pol=_pr["petroleum imports FY26"])
S5_CR_S = {k: f"₹{grp(v)} CRORE" for k, v in S5_CR.items()}
assert S5_CR_S == dict(sw="₹22,140 CRORE", rem="₹15,071 CRORE", pol="₹17,390 CRORE")
assert all(abs(S5_CR[k] - n * TOKEN_X_RS1_CRORE) < 1e-6 for k, n in
           (("sw", SOFTWARE_FY26["usd_bn"]), ("rem", REMITTANCES_WB["India 2025"]), ("pol", FY26["pol_m"])))
S5A_SW_N, S5A_REM_N = SOFTWARE_FY26["usd_bn"], round(REMITTANCES_WB["India 2025"], 1)   # 221.4 and 150.7 tokens
S5A_SW = ("SOFTWARE EXPORTS", f"FY2025-26 · ${S5A_SW_N:.1f} BN", SRC_SW26, "INVOICED MAINLY IN DOLLARS")
S5A_REM = ("MONEY SENT HOME", f"${S5A_REM_N:.1f} BN", SRC_WB25)
S5A_SW_R = "+ ≈ " + S5_CR_S["sw"]
S5A_REM_R = "+ ≈ " + S5_CR_S["rem"]
S5_PAPER = "ON PAPER · " + COMPUTED
assert _in_doc("The US dollar was the principal invoicing currency for India's software exports")
# 5B petroleum importers pay more; the ON PAPER stamp; what really moves (no company named)
S5B_HEAD = "WHO PAYS"
S5B_POL_N = FY26["pol_m"]                                                          # 173.9 tokens
S5B_POL = ("PETROLEUM IMPORTS", f"FY2025-26 · ${S5B_POL_N:.1f} BN", SRC_BOP26)
S5B_POL_R = "− ≈ " + S5_CR_S["pol"]
S5B_RECAP = ("₹1 ON THE RATE, ONE YEAR OF FLOWS:", ("SOFTWARE EXPORTERS", "+ " + S5_CR_S["sw"]),
             ("FAMILIES", "+ " + S5_CR_S["rem"]), ("PETROLEUM IMPORTERS", "− " + S5_CR_S["pol"]))
S5B_MOVES = ("REAL RESULTS DIFFER:", "CONTRACT TERMS · CURRENCY HEDGES", "PRICE CHANGES · VOLUMES",
             "NO COMPANY'S GAIN OR LOSS IS SHOWN")
# 5C at the pump, May 2026 (RBI, 5 Jun 2026): each rise lands at once
S5C_HEAD = "AT THE PUMP · MAY 2026"
S5C_PETROL = ("PETROL", f"+{PUMP_MAY_2026['petrol_pct']:.1f}%", PUMP_MAY_2026["petrol_pct"])
S5C_DIESEL = ("DIESEL", f"+{PUMP_MAY_2026['diesel_pct']:.1f}%", PUMP_MAY_2026["diesel_pct"])
S5C_SRC = ("RISE OVER THE MONTH OF MAY 2026", SRC_GOV0626)
assert (S5C_PETROL[1], S5C_DIESEL[1]) == ("+7.4%", "+8.4%")
assert _in_doc("Petrol and Diesel prices were cumulatively increased by 7.4 per cent and 8.4 per cent, respectively, in May")
# 5D a $50,000 year abroad (ILLUSTRATION): Rs 39.33 lakh at 2022's FBIL average vs Rs 46.45 lakh at 23 Dec 2026's rate
S5D_HEAD = "A YEAR ABROAD"
S5D_USD = (f"${TUITION_USD:,}", "ONE YEAR OF STUDY ABROAD", ILLUSTRATION)
S5D_T1 = (f"≈ ₹{tuition_2022 / LAKH:.2f} LAKH", "2022 AVERAGE", f"{inr(RATE_FBIL_AVG[2022])} · FBIL")
S5D_T2 = (f"≈ ₹{tuition_latest / LAKH:.2f} LAKH", dmy(LATEST['date']), f"{LATEST_S} · FBIL")
S5D_RISE = f"+{tuition_rise * 100:.0f}% · {COMPUTED}"
S5D_PHOTO = ("BAGGAGE CLAIM (ILLUSTRATIVE)", "PHOTO: TOASTYKEN · CC BY 2.0")
assert S5D_USD[0] == "$50,000" and S5D_T1[0] == "≈ ₹39.33 LAKH" and S5D_T2[0] == "≈ ₹46.45 LAKH" and S5D_RISE == "+18% · COMPUTED"
assert S5D_T1[2] == "₹78.65 · FBIL" and S5D_T2[1:] == ("23 DEC 2026", "₹92.91 · FBIL")
# 5E nominal vs real (40 currencies, trade-weighted, base 2015-16 = 100; FY2024-25; RBI Bulletin 23 Oct 2026)
S5E_HEAD = ("NOMINAL VS REAL", "40 CURRENCIES, TRADE-WEIGHTED")
S5E_BASE = "100 = 2015-16, THE BASE YEAR"
S5E_NEER = ("NEER · PLAIN TERMS", f"{NEER_40['2024-25']:.2f}", f"{neer_fy25_vs_base * 100:.1f}% · WEAKER".replace("-", "−"))
S5E_REER = ("REER · AFTER INFLATION", f"{REER_40['2024-25']:.2f}", f"+{reer_fy25_vs_base * 100:.1f}% · STRONGER")
S5E_WHAT = "REER = NEER ADJUSTED FOR PRICES"
S5E_SRC = ("FY2024-25 · " + SRC_REER, "REER BASED ON CPI (COMBINED)")
assert S5E_NEER[1:] == ("91.03", "−9.0% · WEAKER") and S5E_REER[1:] == ("105.41", "+5.4% · STRONGER")
assert _in_doc("40-currency, trade-weighted, base 2015-16 = 100", "REER figures are based on Consumer Price Index (combined)")
REL_PRICES_FY25 = REER_40["2024-25"] / NEER_40["2024-25"]                          # REER / NEER = India's prices vs partners'
S5E_GAP = ("THE DIFFERENCE IS PRICES:", f"INDIA'S ROSE ≈ {(REL_PRICES_FY25 - 1) * 100:.0f}% MORE THAN ITS PARTNERS'",
           f"{COMPUTED}: {REER_40['2024-25']:.2f} ÷ {NEER_40['2024-25']:.2f}")
assert S5E_GAP[1] == "INDIA'S ROSE ≈ 16% MORE THAN ITS PARTNERS'" and round(REL_PRICES_FY25, 2) == 1.16
S5E_LATER = ("LATER, SEP 2026 (PROVISIONAL):", f"NEER {NEER_40['Sep 2026']:.2f} · REER {REER_40['Sep 2026']:.2f}")
assert S5E_LATER[1] == "NEER 78.10 · REER 92.24" and _in_doc("2025-26 and 2026-27 provisional")
# 5F QUESTION C answered (a NEW ledger "C" opened)
S5F_HEAD = "QUESTION C, ANSWERED"
S5F_PAGE = ("C · weaker = worse?", "1 · not by itself", "2 · speed matters")
S5F_SLIP = ("QUESTION C", "WEAKER = WORSE?", "ANSWER: NOT BY ITSELF; FAST FALLS HURT")
S5F_NEXT = "NEXT: VI · WHAT YOU CAN TAKE"
S5F_BIG = ("WEAKER", "≠ WORSE", "BUT FAST FALLS HURT")
# <<< STAGE-3 BLOCK END


# >>> STAGE-4 BLOCK BEGIN (insert_block39_s4.py)
# =====================================================================================================================
# ============================== THE STAGE-4 BLOCK (31 Dec 2026): chapter VI (lines 81-95) + the finale (96-97) =========
# =====================================================================================================================
# Every on-screen string of chapter VI and the finale, computed from the MODEL BLOCK, the FILM BLOCK and the STAGE-2 /
# STAGE-3 BLOCKS above and asserted. The RBI's words are checked word for word against the research file's docstring with
# stage 2's _q / _in_doc. Nothing here changes a figure the voice says. No new research; no figure typed by hand (every
# number below is read from a constant above or computed from one). Rule 5 (show a phrase one way) re-wordings are noted.

# ------------------------------------------------------------------------- dated source labels (stage 4)
SRC_GOV1226 = "RBI · 4 DEC 2026"                             # [RBI-GOV-2026-12] Governor's statement (no name shown)
SRC_MOSPI = "MoSPI · PROVISIONAL"                            # [MOSPI-CPI-NOV2026] (press release 14 Dec 2026)
SRC_USCPI = "BLS CPI-U VIA FRED"                             # [FRED-CPI] CPIAUCNS, Nov 2025 -> Nov 2026
assert _in_doc("Governor's Statement, December 4, 2026", "November, 2026 is 6.17%", "(provisional)",
               "US BLS CPI-U, not seasonally adjusted (FRED CPIAUCNS)", "4.00-4.25% 10 Dec 2026",
               "6.00 per cent", "moderated to average US$ 93.3 per barrel in November")

# ------------------------------------------------------------------------- VI · WHAT YOU CAN TAKE (lines 81-95)
# The four habits, as a rail of four numbered slips at the foot of 6B-6E (lit on "One" / "Two" / "Three" / "Four"). Rule 5:
# nothing types three spoken words of the line it is seen in (FOUR HABITS · NO FORECASTS -> HABITS, NOT PREDICTIONS; "plan
# in rupees, with a cushion" -> BUDGET THE ₹ COST / PLUS A BUFFER; "a new low is a headline, not a signal" -> A LOW IS NEWS /
# NOT A PREDICTION; "watch the drivers, not the daily tick" -> WATCH THE CAUSES / NOT DAILY MOVES; "the RBI smooths the
# speed" -> RBI DAMPS SPEED / NO TARGET LEVEL).
S6_HABITS = (("BUDGET THE ₹ COST", "PLUS A BUFFER"), ("A LOW IS NEWS", "NOT A PREDICTION"),
             ("WATCH THE CAUSES", "NOT DAILY MOVES"), ("RBI DAMPS SPEED", "NO TARGET LEVEL"))
S6_HABIT_N = ("1", "2", "3", "4")

# 6A (81-82) fast falls hurt: 2013 and 2026 side by side on ONE coin size; the RBI's own words (4 Dec 2026, para 17)
S6A_HEAD = "WHEN IT FALLS FAST"
S6A_UNIT = UNIT_COIN + " · ONE SCALE FOR BOTH ROWS"
S6A_R13 = dict(title="2013 · " + SRC_RBI_REF, r0=S3C_R0, r1=S3C_R1, r1_sub=S3C_R1_SUB, days=S3C_DAYS)       # 22 MAY · ₹55.52 -> ₹68.36
S6A_R26 = dict(title="2026 · " + SRC_FBIL, r0=S4A_R0, r1=(LOW_2026_S, RECORD_2026["rate"]), low_t=S4A_LOW_T, low_f=S4A_LOW_F)
assert S6A_R13["r0"][0] == "22 MAY · ₹55.52" and S6A_R13["r1"][0] == "₹68.36" and S6A_R13["days"] == "98 DAYS"
assert S6A_R26["r1"][0] == "₹96.84" and S6A_R26["low_t"] + ": " + S6A_R26["low_f"] == LOW_2026_LABEL
S6A_Q = _q("“Exchange rate adjustments can be absorbers", "or amplifiers of macroeconomic shocks,",
           "depending on the scale of movement…”")
S6A_Q_HEAD = (SRC_GOV1226, SRC_GOV_DOC + " · PARA 17")

# 6B (83-85) habit 1: the same $50,000 (ILLUSTRATION) in the taper tantrum, 22 May -> 28 Aug 2013 (98 days, RBI reference
#    rates): ≈ ₹27.8 lakh -> ≈ ₹34.2 lakh (COMPUTED); the gap a buffer would have had to cover: + ≈ ₹6.4 lakh (COMPUTED)
S6B_HEAD = "HABITS, NOT PREDICTIONS"
S6B_PAID = ("PAID IN DOLLARS:", "DEGREE", "TRIP", "LOAN ABROAD")       # lit on "dollars" / "degree" / "trip" / "loan"
S6B_L = tuple(x / LAKH for x in tuition_2013)                         # 27.761, 34.181 lakh
S6B_GAP_N = S6B_L[1] - S6B_L[0]                                       # 6.42 lakh
S6B_T1 = (f"≈ ₹{S6B_L[0]:.1f} LAKH", dmy(TAPER_2013["signal"]), f"{inr(TAPER_2013['rate_signal'])} · RBI")
S6B_T2 = (f"≈ ₹{S6B_L[1]:.1f} LAKH", dmy(TAPER_2013["low"]), f"{inr(TAPER_2013['rate_low'])} · RBI")
S6B_USD = ("$50,000 · THE SAME SUM", ILLUSTRATION + " · " + COMPUTED + " FROM RBI REFERENCE RATES")
S6B_GAP = (f"+ ≈ ₹{S6B_GAP_N:.1f} LAKH", "IN 98 DAYS · " + COMPUTED)
S6B_BUF = "BUFFER"
assert S6B_T1 == ("≈ ₹27.8 LAKH", "22 MAY 2013", "₹55.52 · RBI") and S6B_T2 == ("≈ ₹34.2 LAKH", "28 AUG 2013", "₹68.36 · RBI")
assert S6B_GAP[0] == "+ ≈ ₹6.4 LAKH" and TUITION_USD == 50_000 and taper_days == 98
assert abs(S6B_GAP_N - TUITION_USD * (TAPER_2013["rate_low"] - TAPER_2013["rate_signal"]) / LAKH) < 1e-9

# 6C (86-87) habit 2: May's weakest reference rate stepped back to 23 Dec 2026 on 4A's scale (both FBIL; never "record")
S6C_HEAD = "AFTER THE LOW"
S6C_LOW = (S4A_LOW_T + ":", S4A_LOW_F)                                # the exact LOW_2026_LABEL, on two lines
S6C_NOW = (LATEST_S, LATEST_LABEL.replace(LATEST_S + " PER DOLLAR · ", ""))   # ₹92.91 / 23 DEC 2026 · FBIL REFERENCE RATE
S6C_ROW_SRC = "RUPEES FOR $1 · " + SRC_FBIL + " · " + UNIT_COIN
S6C_BACK = f"{(LATEST['date'] - RECORD_2026['date']).days} DAYS LATER · " + COMPUTED          # 217 DAYS LATER
assert S6C_NOW == ("₹92.91", "23 DEC 2026 · FBIL REFERENCE RATE") and LATEST["rate"] < RECORD_2026["rate"]
assert S6C_BACK == "217 DAYS LATER · COMPUTED" and "record" not in " ".join(S6C_LOW).lower()

# 6D (88-90) habit 3: the drivers, dated: inflation (Nov 2026), oil (Nov 2026 average), interest rates (as of Dec 2026).
#    Rule 5: AS_OF_DEC ("AS OF DECEMBER 2026") would type line 90's "As of December" -> AS OF DEC 2026 (the same date).
S6D_HEAD = "THE DRIVERS, DATED"
S6D_ASOF = AS_OF_DEC.replace("DECEMBER", "DEC")                       # AS OF DEC 2026
S6D_INFL = ("INFLATION · NOV 2026", "CONSUMER PRICES OVER 12 MONTHS")
S6D_IN = ("INDIA", f"{CPI_INDIA_NOV_2026:.2f}%", "CPI · " + SRC_MOSPI)
S6D_US = ("US", f"≈ {us_cpi_nov_2026 * 100:.1f}%", SRC_USCPI + " · " + COMPUTED)
S6D_OIL = ("OIL", f"${INDIAN_BASKET_2026['Nov']:.1f}", "A BARREL · INDIAN CRUDE BASKET", "NOV 2026 AVERAGE · PPAC VIA " + SRC_GOV1226)
_fed_hi = FED_TARGET[date(2026, 12, 10)]
_fed_lo = _fed_hi - 0.25                                              # the range is a quarter point wide [FRED-FEDFUNDS]
S6D_RATES = ("INTEREST RATES · " + S6D_ASOF,)
S6D_FED = ("US FED", f"{_fed_lo:.2f}–{_fed_hi:.2f}%", "TARGET RANGE · FROM 10 DEC 2026")
S6D_REPO = ("RBI REPO", f"{REPO_2026[date(2026, 12, 4)]:.2f}%", "FROM 4 DEC 2026 · RBI")
assert S6D_ASOF == "AS OF DEC 2026" and S6D_IN[1] == "6.17%" and S6D_US[1] == "≈ 3.7%" and S6D_OIL[1] == "$93.3"
assert S6D_FED[1] == "4.00–4.25%" and S6D_REPO[1] == "6.00%" and _in_doc("4.00-4.25% 10 Dec 2026")
S6D_SCALE = "ONE SCALE FOR ALL FOUR: 0–10% A YEAR"

# 6E (91) habit 4: the RBI smooths the speed and promises no level: ledger B (4C) seen again, its own words cited, and
#    4F's recorder with the damper
S6E_HEAD = "SPEED, NOT LEVEL"
S6E_PAGE = S4C_PAGE                                                   # B · hold the line? / 1 · no level, no band / 2 · damps fast swings
S6E_SEE = ("ITS OWN WORDS, IN IV", SRC_GOV0626 + " · " + SRC_GOV_DOC)
S6E_REC = ("WHERE IT SITS: MARKET FORCES", "HOW FAST: RBI SMOOTHING", S4F_BRAKE, ILLUSTRATION + " · NOT DATA")

# 6F (92-95) the three ledgers, all open (1C's A, B, C): each answer in pencil on its word, re-worded where the voice
#    would be typed (A "mostly prices, plus oil and money flows"; B "it slows it, by design"; C "not by itself; speed is
#    what hurts"); line 95: what the film does not say (re-worded: "not a forecast" is line 95's own words)
S6F_HEAD = "THE THREE LEDGERS, OPEN"
S6F_PAGES = (("A · the long climb", "prices: the trend", "oil, flows: swings"),
             ("B · hold the line?", "no level promised", "it damps the speed"),
             ("C · weaker = worse?", "not on its own", "fast falls hurt"))
S6F_SEE = tuple(s[3] for s in LOOPS)                                  # OPENED IN III / IV / V (1C's own slips)
S6F_NEXT = ("WHERE THE RATE GOES NEXT:", "NOT SHOWN HERE")
S6F_STAMP = ("FOR EDUCATION ONLY", "NO ADVICE · NO FORECAST")
assert S6F_SEE == ("OPENED IN III", "OPENED IN IV", "OPENED IN V")

# U6: the payoff engraved after line 95 (a short accent so it reads in the short hold; NOT_ADVICE closes the film)
PAYOFF_OVERRIDE = {6: ("CLOSED VI · WHAT YOU CAN TAKE", "BUDGET IN ₹ · KEEP A BUFFER · WATCH THE CAUSES", "HABITS, NOT FORECASTS")}

# ------------------------------------------------------------------------- THE FINALE (lines 96-97)
# line 96: 1A's two rows glow again: 79 YEARS · ×28 (as chapter 1 has them), the two dated rates beneath
SF_79 = f"{YEARS_SPAN} YEARS"
SF_X = A_TIMES
SF_ROWS = (f"{A_R1['label']}: {A_R1['fig']} · RBI", f"{A_R2['label']}: {A_R2['fig']} · FBIL")
assert SF_79 == "79 YEARS" and SF_X == "×28" and SF_ROWS == ("1947-48: ₹3.32 · RBI", "23 DEC 2026: ₹92.91 · FBIL")
# line 97: since the market took over (1993-2025, New York calendar averages, as 3B): the rate as it was (≈ ₹87) and the
#    price-gap path from 1993's rate (≈ ₹105), COMPUTED: close, the rupee fell a little less. Never past 2025.
SF_R93 = RATE_FRED_ANNUAL[1993]                                       # ₹31.29 (1993, New York)
SF_PATH = SF_R93 * G93["gap_mult"]                                    # ≈ 105.4 (= G93 ppp_rate)
SF_ACT = RATE_FRED_ANNUAL[2025]                                       # ≈ 87.15 (2025, New York)
SF_HEAD = "SINCE 1993 · " + COMPUTED
SF_PATH_T = ("PRICE-GAP PATH", f"≈ ₹{SF_PATH:.0f}")
SF_ACT_T = ("ACTUAL (NEW YORK)", f"≈ ₹{SF_ACT:.0f}")
assert abs(SF_PATH - G93["ppp_rate"]) < 1e-9 and SF_PATH_T[1] == "≈ ₹105" and SF_ACT_T[1] == "≈ ₹87" and SF_ACT < SF_PATH
assert round(G93["rupee_mult"] * SF_R93, 4) == round(SF_ACT, 4)
# the closing rows under the room (not words of lines 96-97)
END_ROWS = ("FOR EDUCATION ONLY · NOT FINANCIAL ADVICE", "NOT A FORECAST · " + NOMINAL)
assert " · ".join(END_ROWS[0].split(" · ") + ["NOT A FORECAST"]) == NOT_ADVICE
# <<< STAGE-4 BLOCK END


# ======================================================================== (later stages: add your blocks ABOVE this line)
if __name__ == "__main__":
    print("L039_rupee_vs_dollar facts: every assert passed.")
    print(f"hook: {A_R1['fig']} ({A_R1['label']}) vs {A_R2['fig']} ({A_R2['label']}) = {A_TIMES}; {LATEST_LABEL}; {RES_LABEL}")
    print(f"twist: {B_91['cover']} vs {B_26['cover']} ({COVER_2026_WEEKS:.1f} weeks); {LOW_2026_LABEL}")
    print(f"1D {D_DEV49}; {D_R50['fig']} {D_FLAT}; 1E {E_BEFORE['fig']} -> {E_AFTER['fig']} {E_MORE} / {E_DEV}; 1F {F_R90['fig']}")
    for n, c in CHAPTERS.items():
        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))
