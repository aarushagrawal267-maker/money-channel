r"""L037_retirement_number: THE FACT BASE of the film (read STATE.md first). Every figure, date and quote on screen or in the
voice comes from here. Built in stage 1 (30 Dec 2026) by tools/long_film/L037/assemble_facts37.py:

  1. this header (the care rules in short),
  2. the research file's docstring, VERBATIM (every source tag, what was READ / READ* / SECOND),
  3. THE MODEL BLOCK: pipeline/specs/L037_retirement_number_research.py lines 197-754 copied VERBATIM (constants, source
     comments, derived values, every assert, TRUE_SCALE, TITLE_IDEA / TITLE_ALTERNATES, TIME_SENSITIVE, LEFT_OUT, CARE,
     STORY, PHOTOS). LATER STAGES NEVER EDIT IT.
  4. the stage-1 FILM BLOCK: formatters, dated source labels, the unit, every on-screen string of chapter 1, the voice's
     figures for chapters II-VI (asserted now, so later stages only lay them out), the J plates, the U plates, the legend.
  5. later stages append their own blocks at the END (above the "later stages" line), never inside 3 or 4, and never
     re-run the assembler. Scan for names already bound before adding one.

CARE (from the research file's CARE section; follow it exactly):
  - NO ADVICE for any person: the film explains a rule of thumb and what research found; never what rate to use, what
    to buy or when to retire. NOT_ADVICE + PAST_RESULTS on screen throughout the money sections.
  - No product, fund, annuity, insurer, broker or advisory firm named as a recommendation. Morningstar = a research
    source only. Ravi Saraogi = only the author of the Indian studies (never his firm).
  - Every Rs / $ projection says ILLUSTRATION with its assumptions (steady 7% return, 6% inflation, no tax or fees; same
    30 returns in opposite order, not real data). The 6% / 3% inflation rates are assumptions close to the sourced
    averages, never forecasts.
  - Attribute and date every research number; Morningstar's report names run a year ahead: the PUBLICATION month is on
    screen (SRC_MSTAR).
  - Quotes exact (BENGEN_Q), or paraphrased and marked. Bengen's rule quote may drop only "[Figure 1(B)]" (as "...").
  - No fear-mongering: not "you can never retire", not "4% is dead".
  - India: the "longer retirement" claim is NOT true on averages (life at 60: India 18.8 vs US 23.3 years, WHO 2023);
    use the long tail: about 26 in 100 Indians who reach 60 live past 85 (SRS 2016-20).
  - $ and Rs examples are SEPARATE example households: never convert one into the other.

======================================== THE RESEARCH FILE'S DOCSTRING (VERBATIM) ====================================
Research for long film L037_retirement_number (7-9 min, airs Fri 29 Jan 2027, 23:30 IST). Fact base only: no script.

New topic: "How much money do you need to retire?" answered honestly. Where the 4% rule comes from (William Bengen, Journal of
Financial Planning, Oct 1994; the Trinity study, AAII Journal, Feb 1998), what it really says (a FIRST-YEAR withdrawal of 4% of
the starting pot, then that rupee/dollar amount raised with inflation; a 30-year horizon; US stocks and bonds; the worst
historical start years), the "25 times your yearly spending" shortcut, why researchers' starting rates move from year to year
(Morningstar's yearly estimates, 2021-2026), sequence-of-returns risk, and what changes for someone in India (higher
inflation, Indian studies, longevity, few pensions), with worked examples in $ and Rs side by side. The script and film agents
must use these figures and must not go beyond them. Researched 2026-12-30 (UTC). For education only. Not financial advice.

Related films (go deeper, do not repeat):
  099_four_percent_rule (Short, remake of 067: "$1 million = $40,000 a year", year 2 $41,200 at an example 3%, Bengen's 33 years
          at 50/50, Morningstar 3.9% / 3.5% (Dec 2025), "25 times your yearly spending", coin tray 1 coin = $10,000). Every figure
          it used is RE-VERIFIED below ([BENGEN-1994], [MSTAR-2025]). CORRECTION: its description cites Bengen's paper as
          "pp. 14-24" - that is the page range of Bierwirth's Jan 1994 article that Bengen cites. Morningstar's footnote gives
          Bengen's paper as Vol. 7, No. 4, p. 171 (with the year misprinted 2007). Do not reuse "pp. 14-24".
  106_save_for_million (how much to SAVE a month for $1M at an assumed 7%) and 123_start_early (25 vs 35) - the accumulation
          side; this film is the SPENDING side. Link, don't recompute.
  133_social_security_62_vs_70 (claiming ages) - mention Social Security only as a concept here; link.
  166_gratuity_formula_india (gratuity) - not needed.
  L022_compounding (Rule of 72, fees, real vs nominal) and L024_inflation (US CPI, Fed 2% target) - reuse the IDEA of real
          return; do not repeat their US CPI numbers.
Analytics [ANALYTICS] (docs/analytics/2026-12-30.md): the 4% rule Short held 85.3% average watched (29 views, 22-28 Dec 2026);
YouTube search = 35% of views; "What is the 4% rule?"-style question titles get found. Long films need links from Shorts.

Units: Rs; 1 lakh = 1e5, 1 crore = 1e7. $ and Rs examples are SEPARATE example households: never convert one into the other.
READ     = opened today and read there (PDFs downloaded and searched in full text; JSON/CSV data APIs read directly).
READ*    = read through a page-reading tool that returns short verbatim quotes or summaries (news and trade-press pages,
           Wikimedia Commons file pages).
SECOND   = seen only second-hand: a search-result snippet, a blog/vendor summary, or a page that refused automated reading.
           Never on screen as fact without its label; better left out.
COMPUTED = arithmetic here from READ figures (asserted below).
ILLUSTRATION = an assumption chosen here to show the arithmetic (returns, the example household). Never a forecast.
Refused or unreachable today: aaii.com (403: the 1998 Trinity article itself was NOT opened; an archived copy was not used),
morningstar.com article pages and global.morningstar.com (403: the Dec 2026 report and Morningstar's own articles were not
opened; the 2023, 2024 and 2025 report PDFs on Morningstar's CDN WERE read), papers.ssrn.com and researchgate.net (403: the
Indian SWR papers were not opened), business-standard.com (403), fa-mag.com (403), ssa.gov (403), epfindia.gov.in (403),
censusindia.gov.in (connection reset / 503: SRS 2016-20 read from the Human Life-Table Database copy instead; SRS 2020-24 not
read), mospi.gov.in PLFS 2023-24 report (404), api.openverse.org (429 all day: photo leads from Commons pages instead).
rbidocs.rbi.org.in was not tried (refused in L036): RBI's Handbook of Statistics was NOT used; India CPI comes from the World
Bank (IMF data), the Finance Ministry's release and MoSPI's own CPI press releases.

Sources (tag, date, what was taken):
  [BENGEN-1994] William P. Bengen, "Determining Withdrawal Rates Using Historical Data", Journal of Financial Planning, October
          1994 (Vol. 7, No. 4, p. 171 per [MSTAR-2025] footnote). READ in full: the Journal's own reprint, "FPA Journal - The
          Best of 25 Years" (March 2004 issue, editor's note: "published in the October 1994 issue of the Journal"), PDF at
          financialplanningassociation.org. Data: "actual historical performance of investments and inflation, as presented in
          Ibbotson Associates' Stocks, Bonds, Bills and Inflation: 1992 Yearbook". Test portfolio: "50-percent intermediate-term
          Treasury notes and 50-percent common stocks (an arbitrary asset allocation chosen for purposes of illustration)",
          rebalanced; first bar = a client who "began retirement on Jan. 1, 1926"; 51 scenario (start) years ("Twenty-four of
          the 51 scenario years"). Quotes (exact): "Assuming a minimum requirement of 30 years of portfolio longevity, a
          first-year withdrawal of 4 percent [Figure 1(B)], followed by inflation-adjusted withdrawals in subsequent years,
          should be safe. In no past case has it caused a portfolio to be exhausted before 33 years, and in most cases it will
          lead to portfolio lives of 50 years or longer. By comparison, a 4.25-percent first-year withdrawal could exhaust a
          portfolio in as little as 28 years, were past conditions to repeat themselves." (OCR prints "Figure l (B)").
          "After the first year, the withdrawal rate is no longer used for computing the amount withdrawn; that will be
          computed instead from last year's withdrawal, plus an inflation factor." "It is clear from Figure l(A) that an
          "absolutely safe" (to the extent history is a guide) initial withdrawal level is 3 percent, in that it ensures that
          portfolio longevity is never less than 50 years." "The logical fallacy that got our hypothetical planner into trouble
          was assuming that average returns and average inflation rates are a sound basis for computing how much a client can
          safely withdraw from a retirement fund over a long time." "An initial five-percent withdrawal rate is risky; six
          percent or more is "gambling."" "Somewhere between 50-percent and 75-percent stocks will be a client's "comfort
          zone."" Shortest life: the 1966 start year ("portfolio year 1966, which is shortened by one year, from 33 to 32
          years" when moving from 50/50 to 75/25). At 4%: 40 start years reached the 50-year chart cap at 50/50, 47 at 75/25.
          6%: "31 scenario years when he would outlive his assets, and only 20 which would have been adequate" ("less than a
          40-percent chance"). The planner's averages: stocks 10.3% compounded, intermediate Treasuries 5.1%, inflation 3%,
          60/40 = 8.2%. 1929 retiree: $500,000 "dwindle to less than $200,000 by the end of 1932"; withdrawals $20,000 (1929) ->
          $15,300 (1932, deflation) = "about 7.6 percent of his portfolio". Flexibility: cut the 1930 withdrawal "by only 5
          percent" -> "by 1949 he will have 20 percent more wealth than otherwise ... After 30 years, the wealth is 25 percent
          greater"; reducing withdrawals "does not depend on the fickle performance of markets, but on factors the client
          controls completely: his spending." Horizon: "generally the client's life expectancy plus 5 or 10 years"; "For a
          client of age 60-65, this will usually be about 4 percent." Tax: "we are assuming that all retirement assets are held
          in tax-deferred accounts". NOTE: the Fig. 1(B) caption text says "no client enjoys less than about 35 years" - his
          own summary says 33; the film uses 33 (the stated minimum).
  [TRINITY-1998] Philip L. Cooley, Carl M. Hubbard, Daniel T. Walz (Trinity University), "Retirement Savings: Choosing a
          Withdrawal Rate That Is Sustainable", AAII Journal, February 1998. NOT OPENED (aaii.com 403). What is confirmed,
          via [AAII-2008] and [PFAU-2015] and [TRINITY-1999]: data "1926 to 1995" (30-year results); S&P 500 stocks and high-
          grade corporate bonds; withdrawal rates 3%-12%; payout periods 15/20/25/30 years; 4% inflation-adjusted, 50/50, 30
          years "survived 95% of the 30-year periods" ([AAII-2008]); at 4%/30 years the shortfall risk was lowest with "75%
          stocks and 25% bonds" ([AAII-2008]). Its other table cells were NOT seen: do not quote them.
  [TRINITY-1999] Cooley, Hubbard, Walz, "Sustainable Withdrawal Rates From Your Retirement Portfolio", Financial Counseling and
          Planning, Volume 10(1), 1999 (copyright 1999 AFCPE). READ in full (PDF copy hosted at everywhereonce.com). The same
          authors extend the 1998 study to monthly withdrawals and data to December 1997: S&P 500, long-term high-grade
          corporate bonds, CPI-U; "43 overlapping 30-year payout periods". Table 2 "Portfolio Success Rate with Inflation
          Adjusted Monthly Withdrawals: 1926 to 1997" (values in TRINITY_1999_30Y). Abstract: "the study suggests that
          portfolios of at least 75% stock provide 4% to 5% inflation-adjusted withdrawals." It describes the 1998 study:
          "a minimum allocation of 50% in equities is necessary to support withdrawal rates of 4% or more per year."
  [TRINITY-2011] Cooley, Hubbard, Walz, "Portfolio Success Rates: Where to Draw the Line", Journal of Financial Planning, April
          2011. READ* (FPA page; table image not readable). Data January 1926 - December 2009, 55 overlapping 30-year periods;
          75/25 at 5%: 82% success; at 7%: 45%. 4% cells not seen.
  [AAII-2008] William Reichenstein, "Will Your Savings Last? What the Withdrawal Rate Studies Show", AAII Journal, July 2008.
          READ*. The 1998 study appeared "in the February 1998 issue of the AAII Journal"; 30-year results "based on actual
          returns from 1926 to 1995"; 50/50 at 4% "survived 95% of the 30-year periods"; lowest shortfall at 4%/30y with "75%
          stocks and 25% bonds".
  [PFAU-2015] Wade D. Pfau, "Sustainable Retirement Spending with Low Interest Rates: Updating the Trinity Study", Journal of
          Financial Planning, August 2015. READ*. The 1998 study "calculated that a 4 percent initial spending rate ... would
          have survived in 95 percent of the historical rolling 30-year periods when using a 50/50 portfolio"; Pfau cautions
          that this is a historical count, not a 95% chance for retirees today.
  [PFAU-2010] Wade D. Pfau, "An International Perspective on Safe Withdrawal Rates: The Demise of the 4 Percent Rule?", Journal
          of Financial Planning, December 2010, pp. 52-61. READ (PDF, FPA). "109 years of financial market data for 17 developed
          market countries"; retirements 1900-1979, 30-year horizon. "From an international perspective, a 4 percent real
          withdrawal rate is surprisingly risky. Even with some overly optimistic assumptions, it would have only provided
          "safety" in 4 of the 17 countries. A fixed asset allocation split evenly between stocks and bonds would have failed
          at some point in all 17 countries." "the United States enjoyed a particularly favorable climate for asset returns in
          the 20th century". On Bengen's later work (book "Conserving Client Portfolios During Retirement", FPA Press, 2006): by
          adding small-company stocks "the safe withdrawal rate could be increased from 4.15 percent to 4.58 percent"; Bengen
          "later coined the term "SAFEMAX"" (India is NOT one of the 17 countries).
  [MONEY-2025] Liliana Hall, "The Popular 4% Rule for Retirees Just Got an Update", Money.com, 15 Aug 2025 (modified 29 Aug
          2025). READ*. Bengen's updated research: 4.7% ($47,000 in year one on $1 million, then inflation-adjusted); Bengen:
          "The 4.7% rule is the worst-case scenario"; more asset classes (international, small and mid-size company stocks);
          "Inflation, in my opinion, is the greatest enemy of retirees". His book title "A Richer Retirement: Supercharging the
          4% Rule to Spend More and Enjoy More" and its release date (5 Aug 2025) are SECOND (search snippets of Bankrate).
  [MSTAR-2023] Amy C. Arnott, Christine Benz et al., "The State of Retirement Income: 2023", Morningstar Portfolio and Planning
          Research, 13 November 2023. READ (PDF, Morningstar's CDN). "4.0% is the highest safe starting withdrawal rate for
          retirees spending from an investment portfolio (assuming a 90% probability of having funds remaining at the end of an
          assumed 30-year retirement period)"; "the highest starting safe withdrawal percentage since Morningstar began creating
          this research in 2021"; "3.3% in 2021 and 3.8% in 2022"; equities "between 20% and 40%"; why up: "higher fixed-income
          yields, along with a lower long-term inflation estimate".
  [MSTAR-2024] Arnott, Benz, Kephart, Guo, "The State of Retirement Income: 2024", 11 Dec 2024. READ (PDF). 3.7% (same 90% /
          30-year wording); "down slightly from ... 4.0%"; why: "higher equity valuations and lower fixed-income yields, which
          result in lower return assumptions"; equities "between 20% and 50%"; actual retiree spending patterns -> 4.8%.
  [MSTAR-2025] Arnott, Benz, Kephart, Guo, "The State of Retirement Income: 2025", 3 Dec 2025 (Morningstar's site calls it
          "for 2026"). READ (PDF, 54 pages). "3.9% is the highest starting safe withdrawal rate for retirees seeking a
          consistent level of inflation-adjusted spending from year to year (assuming a 90% probability of having funds
          remaining at the end of an assumed 30-year retirement period)", "excluding Social Security or other nonportfolio
          income sources"; history "3.3% in 2021, 3.8% in 2022, and 4.0% in 2023", 3.7% in 2024; equities "between 30% and
          50%"; Monte Carlo, 1,000 trials, success = at least 900 end positive; fixed real withdrawals ("the convention used in
          William Bengen's original research"); example "$39,000 ... in year 1, $39,959 in year 2, $40,942 in year 3" at 2.46%
          inflation; inflation assumption 2.29% (2024) -> 2.46% (2025); methodology change: old method would give 3.6% for
          50/50; 35 years: "reduces the starting safe withdrawal rate from 3.9% to 3.5%"; 40-year horizon "just 3.3%"; flexible
          methods: "two of which lifted the starting safe withdrawal rate to 5.7%"; actual spending patterns: 5%; historical
          (1926-2024) returns instead of forecasts: 4.4% (50/50), 4.7% (90% equity); costs: "it doesn't incorporate the impact
          of expenses or taxes"; 1% fees on 60/40 -> 3.4%; long-term-care shock -> 3.5%; sequence risk: "nearly 70% of these
          "failures" involved trials in which the retiree's investments had lost value by the end of year 5"; after gains in
          the first five years "only about a 4% chance" of later depletion; inflation: "An annual "consumption basket" priced
          at $40,000 as of the end of 2020 would cost about $49,900 by Sept. 30, 2025."; a 60/40, 5% retiree from the start of
          1966 had "a cumulative inflation rate of more than 25% in the first five years" and "depleted the portfolio after a
          period of 19 years"; Social Security "paychecks include an annual cost-of-living adjustment to keep pace with
          inflation"; Fed target "2.0%".
  [MSTAR-2026] Morningstar, "2027 State of Retirement Income" (published Tue 8 Dec 2026). NOT OPENED (403). READ* via
          [BLOOMBERG-2026]: Suzanne Woolley (Bloomberg), "New Retirees Can Spend More in 2027 Thanks to Rising Rates",
          WealthManagement.com, 8 Dec 2026: "4.1%", "a record for the annual report"; "up from 3.9%"; portfolio "40% in stocks";
          30 years; author Amy Arnott; 10-year Treasury yield 5.01% on 4 Dec 2026 vs 4.15% at the start of 2026. And
          [THINKADVISOR-2026] Dinah Wisenberg Brin, "New 'Safe' Retirement Withdrawal Rate Tops 4%: Morningstar", ThinkAdvisor,
          22 Dec 2026, READ*: Morningstar: "Higher bond yields are providing a more stable cash flow"; flexible approach "a 6%
          withdrawal". SECOND (vendor blog [BOLDIN-2026], Scott Staton, boldin.com, 9 Dec 2026; and search snippets of
          Morningstar's own article): 90% / 30 years; 40-year horizon 3.5%; flexible methods 4.5%-6.0% (guardrails 5.4%); bond
          return assumption 4.64% -> 5.49%; inflation forecast 2.46% -> 2.43%; Morningstar: "higher than any of our estimates
          over the past several years".
  [MSTAR-2021] [MSTAR-2022] Rates 3.3% (2021) and 3.8% (2022) READ in [MSTAR-2023/2024/2025]. Dates and mixes SECOND: Nov
          2021, 50/50 base (search summaries); Dec 2022 (ThinkAdvisor 12 Dec 2022 headline), 50/50 base, "down to 30%" equity.
  [WB-CPI] World Bank, World Development Indicators, "Inflation, consumer prices (annual %)" FP.CPI.TOTL.ZG (IMF IFS data),
          last updated 16 Dec 2026. READ (API JSON). India 1990-2025, US 1990-2024 (US 2025 blank). Values in CPI_* below
          (rounded to 2 decimals).
  [FRED-CPI] US BLS CPI-U, not seasonally adjusted (FRED series CPIAUCNS), read 30 Dec 2026. READ (CSV). Annual averages 1999
          166.575, 2024 313.689; Nov 2025 324.122; Nov 2026 336.040 (Oct 2025: no value - shutdown).
  [PIB-CPI-2025] Ministry of Finance via PIB, "India's Retail Inflation Hits Six-Year Low", 16 Apr 2025. READ (PDF). CPI
          inflation "6.7 percent in 2022-23 to 5.4 percent in 2023-24, and further to 4.6 percent in 2024-25"; "the average
          annual inflation between 2004-05 and 2013-14 stood at 8.2 percent"; 2015-16 to 2024-25 "the average rate coming down
          to 5 percent". (Numbers only: the release's praise of policy is NOT used - no politics.)
  [MOSPI-CPI-NOV2026] NSO, MoSPI, "Press Release of Consumer Price Index on Base 2024=100 for November, 2026", 14 Dec 2026.
          READ (PDF). All-India CPI inflation Nov 2026 "6.17%(Provisional)" (rural 6.74%, urban 5.46%); Oct 2026 final 6.09%;
          food (CFPI) 9.04%. [MOSPI-CPI-SEP2026] 12 Oct 2026, READ: Sep 2026 5.54%. New series base 2024=100 (index from Jan
          2025): the old 2012=100 series and the World Bank annual series are a different basket - label which is used.
  [RBI-FIT] RBI, "Monetary Policy Framework" page (rbi.org.in FS_Overview fn=2752). READ*. "4 per cent Consumer Price Index
          (CPI) inflation as the target for the period from August 5, 2016 to March 31, 2021 with the upper tolerance limit of
          6 per cent and the lower tolerance limit of 2 per cent"; retained for 2021-26 and, at the review of 25 Mar 2026, for
          1 Apr 2026 - 31 Mar 2031.
  [SRS-2016-20] Office of the Registrar General & Census Commissioner, India, "SRS Based Abridged Life Tables 2016-20" (2022).
          READ (3-page India table, Human Life-Table Database copy "Downloaded from: www.censusindia.gov.in (23.05.2023)").
          Expectation of life at 60-65: total 18.3, male 17.5, female 19.2; rural 17.7; urban 19.7. Survivors lx: total l60
          79,348, l80 35,080, l85 20,364; male l60 76,784, l85 17,528; female l60 82,091, l85 23,592; urban l60 83,463, l85
          26,297. (SRS 2020-24 tables were published - SECOND, May 2026 - but not opened.)
  [WHO-GHE] WHO Global Health Observatory, indicator WHOSIS_000015 "Life expectancy at age 60 (years)" (Global Health
          Estimates), read 30 Dec 2026. READ (API JSON). 2023: India 18.8 (male 17.8, female 19.9); USA 23.3 (male 22.1,
          female 24.5). India 2021: 16.8 (pandemic year).
  [BT-SWR-2025] Business Today Desk, "Senior savings at risk? Advisor says Indian retirees must ditch the 4% withdrawal rule",
          21 Jul 2025 (summarising a Mint column by Ravi Saraogi, CFA). READ*. Saraogi's 2022 study: Monte Carlo, "in nearly
          one-third of cases, a 4% withdrawal led to premature portfolio depletion"; 2024 follow-up with Rajan Raju: "a safer
          withdrawal range of 3% to 3.5%"; "India's asset returns have steadily declined over time"; Sensex history from 1979
          ("barely covering a typical retirement span"); his earlier rolling 30-year back-test found historical rates "often
          exceeded 4%", which he cautioned against relying on.
  [SARAOGI-2022] Ravi Saraogi, "Computing the Safe Withdrawal Rate for a Retirement Portfolio in India", SSRN abstract 4216077
          (2022). NOT OPENED (403). SECOND (search snippet of the abstract): "A more robust computation shows that the SWR for
          India is lower than 4 percent. For an average Indian investor, a SWR of 3 percent is suitable, and for a
          risk-conservative investor, it should be no more than 2.6 percent." Working paper, not peer-reviewed.
  [RAJU-SARAOGI-2024] Rajan Raju and Ravi Saraogi, "Balancing Acts: Safe Withdrawal Rates in the Indian Context", SSRN 4697720
          (2024). NOT OPENED. 3%-3.5% READ* via [BT-SWR-2025]. Working paper, not peer-reviewed.
  [BT-EPS-2025] Business Today Desk, "Pension crisis: 4.9 mn retirees under EPS-95 get meagre pensions below Rs 1,500, govt data
          shows", 23 Aug 2025 (Labour Ministry data in Parliament, via PTI). READ*. EPS-95 pensioners 8.15 million (31 Mar 2025);
          4.915 million under Rs 1,500 a month; 53,541 over Rs 6,000; minimum pension "remains Rs 1,000 per month".
  [PLFS-2024] PLFS Annual Report Jul 2023 - Jun 2024: "53.4 per cent" of regular wage/salaried employees not eligible for any
          social security benefit - SECOND (secondary summaries only; MoSPI PDF 404). Not for screen.
  [COMMONS] Wikimedia Commons category and file pages, read 30 Dec 2026. READ* (see PHOTOS).
"""

# ===================================================================================================================
# ======= THE MODEL BLOCK: pipeline/specs/L037_retirement_number_research.py lines 197-754, VERBATIM ========
# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================
# ===================================================================================================================
from datetime import date

LAKH, CRORE = 1e5, 1e7
M = 1e6

# ================================================================ 1. the origin: Bengen 1994
BENGEN = dict(published="Journal of Financial Planning, October 1994 (Vol. 7, No. 4, p. 171)",
              reprint="JFP March 2004, 'The Best of 25 Years'",
              data="Ibbotson Associates, Stocks, Bonds, Bills and Inflation: 1992 Yearbook (US)",
              test_mix="50% common stocks / 50% intermediate-term Treasury notes, rebalanced",
              first_start=date(1926, 1, 1), n_start_years=51)              # [BENGEN-1994]
BENGEN_RATE = 0.04                    # first-year withdrawal [BENGEN-1994]
BENGEN_MIN_YEARS = 30                 # "a minimum requirement of 30 years" [BENGEN-1994]
BENGEN_SHORTEST_50_50 = 33            # "In no past case ... exhausted before 33 years" (50/50) [BENGEN-1994]
BENGEN_WORST_START = 1966             # the 33-year case (32 years at 75/25) [BENGEN-1994]
BENGEN_425 = dict(rate=0.0425, shortest=28)   # "as little as 28 years" [BENGEN-1994]
BENGEN_ABS_SAFE = dict(rate=0.03, years=50, up_to=0.035)   # "absolutely safe" 3% (true up to "approximately 3.5 percent") [BENGEN-1994]
BENGEN_STOCKS = (50, 75)              # "comfort zone" % stocks [BENGEN-1994]
BENGEN_AVERAGES = dict(stocks=10.3, int_treasuries=5.1, inflation=3.0, mix_60_40=8.2)   # the planner's trap [BENGEN-1994]
BENGEN_6PCT = dict(outlived=31, adequate=20)                 # 6% at 50/50, 30-year need [BENGEN-1994]
BENGEN_CAP50_AT_4PCT = {"50/50": 40, "75/25": 47}            # start years reaching the 50-year chart cap [BENGEN-1994]
BENGEN_1929 = dict(start=500_000, end_1932_below=200_000, w_1929=20_000, w_1932=15_300, rate_1932_pct=7.6)  # [BENGEN-1994]
BENGEN_CUT = dict(cut=0.05, year=1930, more_by_1949=0.20, more_after_30y=0.25)   # flexibility [BENGEN-1994]
BENGEN_Q = {
    "rule": ("Assuming a minimum requirement of 30 years of portfolio longevity, a first-year withdrawal of 4 percent "
             "[Figure 1(B)], followed by inflation-adjusted withdrawals in subsequent years, should be safe."),
    "33": ("In no past case has it caused a portfolio to be exhausted before 33 years, and in most cases it will lead to "
           "portfolio lives of 50 years or longer."),
    "4.25": ("By comparison, a 4.25-percent first-year withdrawal could exhaust a portfolio in as little as 28 years, were "
             "past conditions to repeat themselves."),
    "how": ("After the first year, the withdrawal rate is no longer used for computing the amount withdrawn; that will be "
            "computed instead from last year's withdrawal, plus an inflation factor."),
    "fallacy": ("The logical fallacy that got our hypothetical planner into trouble was assuming that average returns and "
                "average inflation rates are a sound basis for computing how much a client can safely withdraw from a "
                "retirement fund over a long time."),
    "gambling": 'An initial five-percent withdrawal rate is risky; six percent or more is "gambling."',
    "spending": ("it does not depend on the fickle performance of markets, but on factors the client controls completely: "
                 "his spending."),
    "horizon": "generally the client's life expectancy plus 5 or 10 years, depending on the conservatism of the client",
}   # all [BENGEN-1994], Oct 1994. On screen the "[Figure 1(B)]" may be replaced by "..." (an ellipsis), nothing else.
HOW_IT_WORKS = ("year 1: withdraw 4% of the STARTING pot; every later year: last year's amount + inflation. NOT 4% of "
                "whatever is left.")                                        # [BENGEN-1994] "how"; [MSTAR-2025] fixed real
BENGEN_LATER = [  # (when, figure, what, source)
    ("2006", (4.15, 4.58), "his safe rate rose from 4.15% to 4.58% when small-company stocks were added", "[PFAU-2010]"),
    ("Aug 2025", 4.7, "'the worst-case scenario' with more asset classes (international, small and mid-size stocks)", "[MONEY-2025]"),
]

# ================================================================ 2. the Trinity study (1998) and its 1999 table
TRINITY_1998 = dict(journal="AAII Journal", issue="February 1998", data=(1926, 1995), stocks="S&P 500",
                    bonds="high-grade corporate bonds", rates_pct=(3, 12), horizons=(15, 20, 25, 30),
                    success_4pct_30y_50_50=95)                    # [AAII-2008] [PFAU-2015]; other cells NOT seen
TRINITY_1999_N30 = 43                 # overlapping 30-year periods, Jan 1926 - Dec 1997 [TRINITY-1999]
TRINITY_1999_30Y = {                  # % of 30-year periods that never ran out; inflation-adjusted monthly withdrawals [TRINITY-1999] Table 2
    "100% stocks":           {3: 100, 4: 98, 5: 81, 6: 65, 7: 56},
    "75% stocks/25% bonds":  {3: 100, 4: 100, 5: 86, 6: 63, 7: 47},
    "50% stocks/50% bonds":  {3: 100, 4: 95, 5: 70, 6: 51, 7: 19},
    "25% stocks/75% bonds":  {3: 100, 4: 74, 5: 26, 6: 19, 7: 7},
    "100% bonds":            {3: 79, 4: 19, 5: 16, 6: 12, 7: 0},
}
TRINITY_2011 = dict(data=("Jan 1926", "Dec 2009"), n30=55, s_75_25={5: 82, 7: 45})   # [TRINITY-2011]

# ================================================================ 3. the doubts, dated: Morningstar's base case by report
# Base case: highest starting withdrawal (then raised with inflation) with a 90% chance (900 of 1,000 simulated paths) of
# money left after 30 years, forward-looking return and inflation assumptions, no taxes or fees, excluding Social Security.
MSTAR = {  # report year -> facts. "published" is the report's date; Morningstar labels the Dec 2025 report "for 2026" and the Dec 2026 one "2027".
    2021: dict(rate=3.3, published="Nov 2021 (SECOND)", equity="50/50 base (SECOND)", status="rate READ in [MSTAR-2023/24/25]"),
    2022: dict(rate=3.8, published="Dec 2022 (SECOND)", equity="50/50 base; same rate down to 30% stocks (SECOND)", status="rate READ in [MSTAR-2023/24/25]"),
    2023: dict(rate=4.0, published="13 Nov 2023", equity="20%-40% stocks", status="READ [MSTAR-2023]",
               why="higher fixed-income yields, along with a lower long-term inflation estimate"),
    2024: dict(rate=3.7, published="11 Dec 2024", equity="20%-50% stocks", status="READ [MSTAR-2024]",
               why="higher equity valuations and lower fixed-income yields"),
    2025: dict(rate=3.9, published="3 Dec 2025", equity="30%-50% stocks", status="READ [MSTAR-2025]",
               why="method change (forecasts now blend in analysts' company views); inflation assumption 2.29% -> 2.46%"),
    2026: dict(rate=4.1, published="8 Dec 2026", equity="40% stocks (base case)", status="READ* [BLOOMBERG-2026]",
               why="higher bond yields ('Higher bond yields are providing a more stable cash flow' [THINKADVISOR-2026])"),
}
MSTAR_RECORD_2026 = "a record for the annual report"                      # [BLOOMBERG-2026], 8 Dec 2026
MSTAR_2025 = dict(h35=3.5, h40=3.3, flexible_max=5.7, actual_spending=5.0, hist_50_50=4.4, hist_90_equity=4.7,
                  fees_1pct=3.4, ltc_shock=3.5, old_method_50_50=3.6, infl_assumed=2.46, infl_assumed_2024=2.29,
                  example_withdrawals=(39_000, 39_959, 40_942),             # $1M at 3.9%, 2.46% inflation, years 1-3
                  failures_with_loss_by_y5="nearly 70%", fail_after_good_5y="only about a 4% chance",
                  basket_2020=40_000, basket_sep2025=49_900,
                  y1966=dict(mix="60/40", rate=0.05, infl_5y="more than 25%", depleted_after=19))   # [MSTAR-2025]
MSTAR_2026_SECOND = dict(h40=3.5, flexible=(4.5, 6.0), guardrails=5.4, bond_assumption=(4.64, 5.49),
                         infl_assumption=(2.46, 2.43))                      # [BOLDIN-2026] - SECOND, label or leave out
UST10_2026 = dict(start_2026=4.15, dec_4_2026=5.01)                         # % [BLOOMBERG-2026]
PFAU_2010 = dict(countries=17, years_data=109, retire_years=(1900, 1979), safe_4pct_in=4, fifty_fifty_failed_in=17)  # [PFAU-2010]

# ================================================================ 4. India vs US: inflation, longevity, pensions
CPI_INDIA = {  # % a year, calendar years [WB-CPI] (IMF data; CPI basket as reported to the IMF)
    1995: 10.22, 1996: 8.98, 1997: 7.16, 1998: 13.23, 1999: 4.67,
    2000: 4.01, 2001: 3.78, 2002: 4.30, 2003: 3.81, 2004: 3.77, 2005: 4.25, 2006: 5.80, 2007: 6.37, 2008: 8.35, 2009: 10.88,
    2010: 11.99, 2011: 8.91, 2012: 9.48, 2013: 10.02, 2014: 6.67, 2015: 4.91, 2016: 4.95, 2017: 3.33, 2018: 3.94, 2019: 3.73,
    2020: 6.62, 2021: 5.13, 2022: 6.70, 2023: 5.65, 2024: 4.95, 2025: 2.40,
}
CPI_US = {  # % a year, calendar years [WB-CPI]; 2025 not yet in the World Bank series
    1995: 2.81, 1996: 2.93, 1997: 2.34, 1998: 1.55, 1999: 2.19,
    2000: 3.38, 2001: 2.83, 2002: 1.59, 2003: 2.27, 2004: 2.68, 2005: 3.39, 2006: 3.23, 2007: 2.85, 2008: 3.84, 2009: -0.36,
    2010: 1.64, 2011: 3.16, 2012: 2.07, 2013: 1.46, 2014: 1.62, 2015: 0.12, 2016: 1.26, 2017: 2.13, 2018: 2.44, 2019: 1.81,
    2020: 1.23, 2021: 4.70, 2022: 8.00, 2023: 4.12, 2024: 2.95,
}
US_CPIU_ANNUAL = {1999: 166.575, 2024: 313.689}                             # [FRED-CPI] annual averages (cross-check)
US_CPIU_NOV = {2025: 324.122, 2026: 336.040}                                # [FRED-CPI]
INDIA_CPI_FY = {"2022-23": 6.7, "2023-24": 5.4, "2024-25": 4.6}             # [PIB-CPI-2025]
INDIA_CPI_DECADES = {"2004-05 to 2013-14": 8.2, "2015-16 to 2024-25": 5.0}  # averages [PIB-CPI-2025]
INDIA_CPI_LATEST = dict(month="Nov 2026", pct=6.17, status="provisional", base="2024=100", food=9.04, oct_final=6.09)  # [MOSPI-CPI-NOV2026]
INFLATION_TARGET = {"India (RBI)": (4.0, "band 2-6%, since 5 Aug 2016, retained to 31 Mar 2031"),   # [RBI-FIT]
                    "US (Fed)": (2.0, "Morningstar 2025 cites the Fed's 2.0% target")}            # [MSTAR-2025]
SRS = dict(period="2016-20", e60=18.3, e60_m=17.5, e60_f=19.2, e60_rural=17.7, e60_urban=19.7,
           l60=79_348, l80=35_080, l85=20_364, l60_m=76_784, l85_m=17_528, l60_f=82_091, l85_f=23_592,
           l60_urban=83_463, l85_urban=26_297)                              # [SRS-2016-20]
WHO_E60 = {("India", 2023): 18.8, ("India", 2023, "M"): 17.8, ("India", 2023, "F"): 19.9, ("India", 2021): 16.8,
           ("USA", 2023): 23.3, ("USA", 2023, "M"): 22.1, ("USA", 2023, "F"): 24.5}        # [WHO-GHE]
INDIA_SWR_STUDIES = [  # (who, year, finding, status) - working papers by an Indian adviser-researcher; attribute, never as a rule
    ("Ravi Saraogi", 2022, "SWR for India lower than 4%: about 3% for an average investor, no more than 2.6% if risk-conservative; "
     "Monte Carlo: 4% ran out early in nearly one-third of cases", "3%/2.6% SECOND [SARAOGI-2022]; one-third READ* [BT-SWR-2025]"),
    ("Rajan Raju & Ravi Saraogi", 2024, "a safer withdrawal range of 3% to 3.5%", "READ* [BT-SWR-2025] [RAJU-SARAOGI-2024]"),
]
INDIA_SWR_RANGE = (0.03, 0.035)                                             # [BT-SWR-2025]
EPS95 = dict(as_of="31 Mar 2025", pensioners=8.15 * M, under_1500=4.915 * M, over_6000=53_541, min_pension=1_000)  # [BT-EPS-2025]

# ================================================================ 5. levers (concepts; at most one dated fact each)
LEVERS = {
    "flexible withdrawals": "Bengen 1994: a 5% cut in 1930 left the 1929 retiree 20% more wealth by 1949; Morningstar (3 Dec 2025): "
                            "two flexible methods lifted the starting rate to 5.7% (with more year-to-year swings)",
    "part-time or other income": "every Rs 1 lakh (or $10,000) a year of other income cuts the pot needed by 25x at 4% (COMPUTED)",
    "guaranteed income": "US Social Security includes an annual cost-of-living adjustment (Morningstar, 3 Dec 2025); in India, EPS-95: "
                         "more than half of 8.15 million pensioners got under Rs 1,500 a month (31 Mar 2025). Annuities: concept only.",
}

# ================================================================ worked examples (ILLUSTRATIONS, computed here)
SPEND_US = 40_000                     # $ a year (the 099 Short's example household)
SPEND_IN_MONTH = 50_000               # Rs a month today (the brief's example household)
SPEND_IN = SPEND_IN_MONTH * 12        # Rs 6 lakh a year
INFL_IN = 0.06                        # ILLUSTRATION: close to India's 2000-2024 average of 6.1% a year [WB-CPI]
INFL_US = 0.03                        # ILLUSTRATION: Bengen's 1926-1992 average was 3% [BENGEN-1994]; 2000-2024 average 2.6% [WB-CPI]
RETIRE_AGE, HORIZON = 60, 30          # ILLUSTRATION: retire at 60, plan to 90
RATES = (0.04, 0.035, 0.03)
RETURNS_GRID = (0.06, 0.07, 0.08, 0.09)   # ILLUSTRATION: steady nominal returns, Rs case
RETURNS_GRID_US = (0.04, 0.05, 0.06, 0.07)
R_IN_MAIN = 0.07                      # ILLUSTRATION: 1 point above the assumed inflation


def multiple(rate):
    return 1 / rate


def pot_needed(spend, rate):
    return spend / rate


def drawdown(pot, w1, infl, returns, age0=RETIRE_AGE):
    """Withdraw at the START of each year (raised by inflation after year 1), then the rest earns that year's return.
    Returns (rows, full_years_paid). A row: year, age, pot at start, withdrawal, pot at end (0 once it runs out)."""
    rows, w = [], w1
    for i, r in enumerate(returns):
        if pot < w:
            rows.append(dict(year=i + 1, age=age0 + i, start=pot, withdrawal=w, end=0.0, ran_out=True))
            return rows, i
        end = (pot - w) * (1 + r)
        rows.append(dict(year=i + 1, age=age0 + i, start=pot, withdrawal=w, end=end, ran_out=False))
        pot, w = end, w * (1 + infl)
    return rows, len(returns)


def years_lasted(pot, w1, infl, r, cap=60):
    """Full years of withdrawals plus the fraction of the next one (steady return)."""
    w = w1
    for y in range(1, cap + 1):
        if pot < w:
            return y - 1 + pot / w
        pot, w = (pot - w) * (1 + r), w * (1 + infl)
    return float(cap)


def annuity_due_factor(real, n):
    return float(n) if real == 0 else (1 - (1 + real) ** -n) / real * (1 + real)


def real_return_needed(rate, n=HORIZON):
    """Steady real return at which a start-of-year inflation-linked withdrawal of `rate` x pot lasts exactly n years."""
    lo, hi = -0.10, 0.20
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if annuity_due_factor(mid, n) > 1 / rate else (lo, mid)
    return (lo + hi) / 2


def geo_mean(series, a, b):
    p = 1.0
    for y in range(a, b + 1):
        p *= 1 + series[y] / 100
    return p ** (1 / (b - a + 1)) - 1, p


# ---- 25x
MULT = {r: multiple(r) for r in RATES}                                       # 25, 28.57, 33.33
POT_US = {r: pot_needed(SPEND_US, r) for r in RATES}                         # $1,000,000 / $1,142,857 / $1,333,333
POT_IN = {r: pot_needed(SPEND_IN, r) for r in RATES}                         # Rs 1.5 / 1.714 / 2 crore
GAP_IN_25_33 = POT_IN[0.03] - POT_IN[0.04]                                   # Rs 50 lakh
MSTAR_POT_40K = {y: pot_needed(SPEND_US, d["rate"] / 100) for y, d in MSTAR.items()}   # $1.21M (2021) ... $976K (2026)
MSTAR_POT_6L = {y: pot_needed(SPEND_IN, d["rate"] / 100) for y, d in MSTAR.items()}    # applying US research to Rs: label!
BENGEN_2025_MULT = multiple(0.047)                                           # 21.3x
INDIA_SWR_MULT = (multiple(INDIA_SWR_RANGE[1]), multiple(INDIA_SWR_RANGE[0]))   # 28.6x - 33.3x

# ---- inflation growing the bill (ILLUSTRATION rates) and the real-data multipliers
YEARLY_NEED_IN = [SPEND_IN * (1 + INFL_IN) ** (k - 1) for k in range(1, HORIZON + 1)]       # year 1..30
MONTHLY_NEED_IN = [SPEND_IN_MONTH * (1 + INFL_IN) ** (k - 1) for k in range(1, HORIZON + 1)]
YEARLY_NEED_US = [SPEND_US * (1 + INFL_US) ** (k - 1) for k in range(1, HORIZON + 1)]
GROWTH_IN_Y30, GROWTH_US_Y30 = YEARLY_NEED_IN[-1] / SPEND_IN, YEARLY_NEED_US[-1] / SPEND_US   # x5.42 vs x2.36
avg_in_00_24, mult_in_00_24 = geo_mean(CPI_INDIA, 2000, 2024)              # 6.06% a year; prices x4.36 (1999 -> 2024)
avg_us_00_24, mult_us_00_24 = geo_mean(CPI_US, 2000, 2024)                 # 2.56% a year; prices x1.88
avg_in_95_24, mult_in_95_24 = geo_mean(CPI_INDIA, 1995, 2024)              # 30 years: 6.52%, x6.65
avg_us_95_24, mult_us_95_24 = geo_mean(CPI_US, 1995, 2024)                 # 30 years: 2.53%, x2.12
avg_in_00_25, _ = geo_mean(CPI_INDIA, 2000, 2025)                          # 5.92% (with low 2025)
us_cpi_nov_yoy = US_CPIU_NOV[2026] / US_CPIU_NOV[2025] - 1                  # 3.68%
us_fred_mult_99_24 = US_CPIU_ANNUAL[2024] / US_CPIU_ANNUAL[1999]           # x1.883 (matches the World Bank product)

# ---- the Rs example, year by year (ILLUSTRATION: steady 7% return, 6% inflation; no tax, no fees)
TABLE_IN = {r: drawdown(POT_IN[r], SPEND_IN, INFL_IN, [R_IN_MAIN] * 45) for r in RATES}
LASTS_IN = {(rate, ret): years_lasted(POT_IN[rate], SPEND_IN, INFL_IN, ret) for rate in RATES for ret in RETURNS_GRID}
LASTS_US = {(rate, ret): years_lasted(POT_US[rate], SPEND_US, INFL_US, ret) for rate in RATES for ret in RETURNS_GRID_US}
rows4, full4 = TABLE_IN[0.04]                                               # Rs 1.5 crore at 4%: 28 full years
ran_out_age_4 = RETIRE_AGE + full4                                          # runs out in year 29 = age 88
rows3, _ = TABLE_IN[0.03]
left_at_90_3 = rows3[HORIZON - 1]["end"]                                    # Rs 2 crore at 3%: left after year 30 (Rs of year 30)
left_at_90_3_today = left_at_90_3 / (1 + INFL_IN) ** HORIZON                # the same in today's rupees
rows35, full35 = TABLE_IN[0.035]
left_at_90_35 = rows35[HORIZON - 1]["end"]
REAL_NEEDED = {r: real_return_needed(r) for r in RATES}                     # 4%: +1.31%; 3.5%: +0.34%; 3%: -0.71%
LASTS_ZERO_REAL_4 = years_lasted(POT_IN[0.04], SPEND_IN, INFL_IN, INFL_IN)  # returns = inflation -> exactly 25 years

# ---- sequence of returns (ILLUSTRATION: the same 30 yearly returns, opposite order; $1M, $40,000 + 3% a year)
SEQ_BAD_FIRST = [-0.20, -0.10, -0.06] + [0.08] * 27
SEQ_BAD_LAST = SEQ_BAD_FIRST[::-1]
seq_avg = sum(SEQ_BAD_FIRST) / len(SEQ_BAD_FIRST)                           # 6.0% a year, both
seq_growth_a = seq_growth_b = 1.0
for _r in SEQ_BAD_FIRST:
    seq_growth_a *= 1 + _r
for _r in SEQ_BAD_LAST:
    seq_growth_b *= 1 + _r                                                  # x5.41 either way with no withdrawals
SEQ_A, seq_a_full = drawdown(1 * M, SPEND_US, INFL_US, SEQ_BAD_FIRST, age0=1)
SEQ_B, seq_b_full = drawdown(1 * M, SPEND_US, INFL_US, SEQ_BAD_LAST, age0=1)
seq_b_end = SEQ_B[-1]["end"]                                                # ≈ $1.83M left after 30 years
seq_a_left_y23, seq_a_need_y23 = SEQ_A[-1]["start"], SEQ_A[-1]["withdrawal"]   # $62,445 left vs $76,644 needed

# ---- levers, computed
OTHER_INCOME_CUT_IN = {r: 1 * LAKH * multiple(r) for r in (0.04, 0.03)}     # Rs 25 lakh / Rs 33.3 lakh per Rs 1 lakh a year
OTHER_INCOME_CUT_US = 10_000 * multiple(0.04)                               # $250,000 per $10,000 a year
FEES_COST_PCT = (MSTAR[2025]["rate"] - MSTAR_2025["fees_1pct"]) / MSTAR[2025]["rate"]   # 1% fees: 3.9% -> 3.4% = -12.8%

# ---- longevity, computed from the SRS life table
p60_85 = SRS["l85"] / SRS["l60"]                                            # 25.7%: about 1 in 4 who reach 60 live past 85
p60_80 = SRS["l80"] / SRS["l60"]                                            # 44.2%
p60_85_urban = SRS["l85_urban"] / SRS["l60_urban"]                          # 31.5%
p60_85_m, p60_85_f = SRS["l85_m"] / SRS["l60_m"], SRS["l85_f"] / SRS["l60_f"]
p_couple_one_85 = 1 - (1 - p60_85_m) * (1 - p60_85_f)                       # 45% (ASSUMES independent lives: label it)
eps_under_1500_share = EPS95["under_1500"] / EPS95["pensioners"]            # 60%
eps_over_6000_share = EPS95["over_6000"] / EPS95["pensioners"]              # 0.66%
bengen_6pct_odds = BENGEN_6PCT["adequate"] / (BENGEN_6PCT["adequate"] + BENGEN_6PCT["outlived"])   # 39%
bengen_1929_rate = BENGEN_1929["w_1932"] / BENGEN_1929["end_1932_below"]    # >= 7.65% (portfolio was BELOW $200K)

# ================================================================ true-scale pictures for the designer
TRUE_SCALE = {
    "HOOK: 25x vs 33x (Rs)": dict(unit=SPEND_IN, a=MULT[0.04], b=MULT[0.03], pot_a=POT_IN[0.04], pot_b=POT_IN[0.03],
        gap=GAP_IN_25_33, linear_ok=True,
        note="One block = one year's spending, Rs 6 lakh (Rs 50,000 a month). Stack A: 25 blocks = Rs 1.5 crore (4% rule). "
             "Stack B: 33 and a third blocks = Rs 2 crore (3%: the low end of Raju & Saraogi's 2024 range for India, READ*; "
             "the top of the range, 3.5%, = 28.6 blocks, can be a tick mark on stack B). The gap: 8.33 blocks = Rs 50 lakh. Draw blocks the same "
             "size; the third of a block is a sliver. $ twin: 25 blocks of $40,000 = $1,000,000."),
    "Bengen's 51 start years (bars)": dict(n=51, first=1926, shortest=(1966, 33), cap=50, at_cap_50_50=40, linear_ok=True,
        note="51 vertical bars (start years 1926-1976), height = years the money lasted at 4%, chart capped at 50 years as in "
             "Bengen's Figure 1(B); a 30-year goal line; the lowest bar is 1966 at 33 years; 40 bars reach the cap. Only the "
             "1966 height and the count at the cap are sourced: the other bar heights are NOT known (the figure image was not "
             "in the text) - draw them as an unlabelled schematic and label it so, or draw only the 1966 bar vs the goal line."),
    "Trinity table as a heat grid": dict(data=TRINITY_1999_30Y, n=TRINITY_1999_N30, linear_ok=True,
        note="5 rows (mixes) x 5 columns (3%-7%), each cell coloured by success share; 4% column highlighted: 98 / 100 / 95 / "
             "74 / 19. Caption: 'Cooley, Hubbard & Walz (1999 update of their 1998 Trinity study): US data 1926-1997, 43 "
             "overlapping 30-year periods'. The 1998 paper's own 50/50 figure is also 95%."),
    "Morningstar's estimate by year": dict(rates={y: d["rate"] for y, d in MSTAR.items()}, pot_40k=MSTAR_POT_40K,
        linear_ok=True,
        note="Six bars on a 0-5% axis (never start the axis at 3%): 3.3 (2021), 3.8 (2022), 4.0 (2023), 3.7 (2024), 3.9 (2025), "
             "4.1 (Dec 2026, 'a record'); a dashed line at 4% (Bengen 1994). Same picture in money: the pot for $40,000 a "
             "year = $1.21M, $1.05M, $1.00M, $1.08M, $1.03M, $0.98M. Label each bar with its report date."),
    "Two retirees, same returns, opposite order": dict(a=[(r["year"], round(r["end"])) for r in SEQ_A],
        b=[(r["year"], round(r["end"])) for r in SEQ_B], avg=seq_avg, linear_ok=True,
        note="Two lines from $1M over 30 years. Same 30 yearly returns (-20%, -10%, -6%, then +8% x 27; average 6.0%), opposite "
             "order; both withdraw $40,000 + 3% a year. Bad years first: empty in year 23. Bad years last: about $1.83M after "
             "year 30. ILLUSTRATION - not real market data."),
    "The bill over 30 years: India vs US": dict(india=YEARLY_NEED_IN, us=YEARLY_NEED_US, india_x=GROWTH_IN_Y30,
        us_x=GROWTH_US_Y30, linear_ok=True,
        note="Two rows of 30 bars, each row starting at the same height (index 1.0 = year 1). India at 6%: year 30 bar is "
             "5.42x (Rs 50,000 a month -> Rs 2.71 lakh a month). US at 3%: 2.36x ($40,000 -> $94,263 a year). Real data "
             "companion: prices x4.36 (India) vs x1.88 (US), 1999 -> 2024 (World Bank)."),
    "Rs 1.5 crore vs Rs 2 crore, drawn down year by year": dict(rows_4=rows4, rows_3=rows3[:HORIZON], linear_ok=True,
        note="Pot bars by age 60-90, ILLUSTRATION: steady 7% return, 6% inflation, Rs 6 lakh in year 1 rising 6% a year. "
             "4% (Rs 1.5 crore): last full withdrawal at age 87, empty in year 29 (age 88). 3% (Rs 2 crore): still about "
             "Rs 3.23 crore at the end of year 30 (age 90) in rupees of that time - about Rs 56 lakh in today's money. "
             "3.5% (Rs 1.71 crore): lasts 33 years, Rs 1.05 crore left at 90."),
    "Who reaches 85 in India": dict(total=p60_85, urban=p60_85_urban, couple=p_couple_one_85, linear_ok=True,
        note="Grid of 100 people aged 60 (SRS 2016-20): 26 live past 85 (urban: 32 of 100). Average remaining life at 60 = "
             "18.3 years - an average, not a plan. Couple: about 45 in 100 chance that at least one of a man and a woman both "
             "60 reaches 85 (COMPUTED, assumes independent lives)."),
}

# ================================================================ asserts: sources agree with each other
assert BENGEN["n_start_years"] == 1976 - 1926 + 1                                     # 51 start years, 1926-1976
assert BENGEN_SHORTEST_50_50 > BENGEN_MIN_YEARS > BENGEN_425["shortest"]              # 33 > 30 > 28
assert BENGEN_6PCT["outlived"] + BENGEN_6PCT["adequate"] == BENGEN["n_start_years"]   # 31 + 20 = 51
assert bengen_6pct_odds < 0.40                                                        # "less than a 40-percent chance"
assert BENGEN_1929["w_1929"] == BENGEN_RATE * BENGEN_1929["start"]                    # $20,000 = 4% of $500,000
assert bengen_1929_rate > 0.076                                                       # 15,300 / (< 200,000) -> "about 7.6 percent"
assert abs((1 + BENGEN_AVERAGES["mix_60_40"] / 100) / (1 + BENGEN_AVERAGES["inflation"] / 100) - 1 - 0.0505) < 0.001  # "almost 5.1 percent" real
for mix, row in TRINITY_1999_30Y.items():                                             # every cell is a whole number of the 43 periods
    assert all(any(round(k / TRINITY_1999_N30 * 100) == v for k in range(TRINITY_1999_N30 + 1)) for v in row.values()), mix
assert TRINITY_1999_30Y["50% stocks/50% bonds"][4] == TRINITY_1998["success_4pct_30y_50_50"] == 95
assert max(TRINITY_1999_30Y, key=lambda m: TRINITY_1999_30Y[m][4]) == "75% stocks/25% bonds"   # matches [AAII-2008]
assert [round(MSTAR_2025["example_withdrawals"][0] * (1 + MSTAR_2025["infl_assumed"] / 100) ** k) for k in range(3)] == \
       list(MSTAR_2025["example_withdrawals"])                                        # Morningstar's own $39,000 / $39,959 / $40,942
assert 1 * M * MSTAR[2025]["rate"] / 100 == MSTAR_2025["example_withdrawals"][0]
assert MSTAR[2026]["rate"] == max(d["rate"] for d in MSTAR.values())                  # "a record for the annual report"
assert MSTAR_2025["h40"] < MSTAR_2025["h35"] < MSTAR[2025]["rate"]                    # longer horizon -> lower rate
assert abs(mult_us_00_24 - us_fred_mult_99_24) < 0.002                                 # World Bank US series = BLS CPI-U annual averages
assert abs(SRS["e60_m"] - WHO_E60[("India", 2023, "M")]) < 0.5 and abs(SRS["e60"] - WHO_E60[("India", 2023)]) < 0.6  # SRS ~ WHO
assert all(v > INFLATION_TARGET["India (RBI)"][0] for v in INDIA_CPI_FY.values())    # FY23-FY25 all above RBI's 4% target
assert date(2026, 12, 8).weekday() == 1                                               # "released Tuesday" (8 Dec 2026)

# ================================================================ asserts: what a narrator may say (fixes the rounding)
assert MULT[0.04] == 25 and POT_US[0.04] == 1_000_000 and POT_IN[0.04] == 1.5 * CRORE   # "25x: $1 million / Rs 1.5 crore"
assert round(MULT[0.035], 1) == 28.6 and round(MULT[0.03], 1) == 33.3                # "about 29x" / "about 33x"
assert round(POT_IN[0.035] / CRORE, 2) == 1.71 and POT_IN[0.03] == 2 * CRORE          # "Rs 1.71 crore" / "Rs 2 crore"
assert round(POT_US[0.035]) == 1_142_857 and round(POT_US[0.03]) == 1_333_333
assert GAP_IN_25_33 == 50 * LAKH                                                      # "a Rs 50 lakh gap"
assert SPEND_IN == 6 * LAKH                                                           # Rs 50,000 a month = Rs 6 lakh a year
assert [round(MSTAR_POT_40K[y] / 1000) for y in sorted(MSTAR)] == [1212, 1053, 1000, 1081, 1026, 976]   # $ thousands
assert round(BENGEN_2025_MULT, 1) == 21.3                                             # 4.7% -> about 21x
assert round(INDIA_SWR_MULT[0], 1) == 28.6 and round(INDIA_SWR_MULT[1], 1) == 33.3
assert round(avg_in_00_24 * 100, 1) == 6.1 and round(avg_us_00_24 * 100, 1) == 2.6   # "about 6% vs about 2.6% a year, 2000-2024"
assert round(mult_in_00_24, 2) == 4.36 and round(mult_us_00_24, 2) == 1.88           # "prices x4.4 vs x1.9 since 1999"
assert round(avg_in_95_24 * 100, 1) == 6.5 and round(mult_in_95_24, 2) == 6.65       # 30 years: India x6.6
assert round(avg_us_95_24 * 100, 1) == 2.5 and round(mult_us_95_24, 2) == 2.12       # 30 years: US x2.1
assert round(avg_in_00_25 * 100, 1) == 5.9                                            # if 2025's 2.4% is included
assert round(us_cpi_nov_yoy * 100, 1) == 3.7 and INDIA_CPI_LATEST["pct"] == 6.17      # Nov 2026: US 3.7% vs India 6.17%
assert round(YEARLY_NEED_IN[-1]) == 3_251_033 and round(GROWTH_IN_Y30, 2) == 5.42    # Rs 6 lakh -> Rs 32.5 lakh in year 30
assert round(MONTHLY_NEED_IN[-1]) == 270_919                                          # Rs 50,000 -> "about Rs 2.71 lakh a month"
assert round(YEARLY_NEED_US[-1]) == 94_263 and round(GROWTH_US_Y30, 2) == 2.36       # $40,000 -> $94,263
assert round(YEARLY_NEED_US[1]) == 41_200                                             # the Short's year two (same 3%)
assert full4 == 28 and ran_out_age_4 == 88                                            # Rs 1.5 crore at 4%: empty in year 29 (age 88)
assert round(LASTS_IN[(0.04, 0.07)], 1) == 28.3 and round(LASTS_IN[(0.04, 0.08)], 1) == 33.3
assert round(LASTS_IN[(0.04, 0.06)], 6) == 25.0 and round(LASTS_ZERO_REAL_4, 6) == 25.0   # returns = inflation: 25x lasts 25 years
assert round(LASTS_IN[(0.03, 0.06)], 1) == 33.3 and LASTS_IN[(0.03, 0.07)] > HORIZON  # Rs 2 crore lasts 30 years even at 0% real
assert round(LASTS_IN[(0.035, 0.07)], 1) == 33.1
assert round(left_at_90_3 / CRORE, 2) == 3.23                                         # Rs 2 crore at 3%, 7%: about Rs 3.23 crore left at 90 (rupees of then)
assert round(left_at_90_3_today / LAKH) == 56                                         # = about Rs 56 lakh in today's money (deflated at 6%)
assert full35 == 33 and round(left_at_90_35 / CRORE, 2) == 1.05                       # 3.5% (Rs 1.71 crore): Rs 1.05 crore left at 90
assert round(LASTS_US[(0.04, 0.04)], 1) == 28.5 and round(LASTS_US[(0.04, 0.05)], 1) == 33.6   # $ twin, same real gap
assert round(REAL_NEEDED[0.04] * 100, 1) == 1.3 and round(REAL_NEEDED[0.03] * 100, 1) == -0.7   # 4% needs ~1.3% above inflation
assert round(REAL_NEEDED[0.035] * 100, 1) == 0.3
assert abs(seq_avg - 0.06) < 1e-12 and abs(seq_growth_a - seq_growth_b) < 1e-9        # same average, same growth without withdrawals
assert round(seq_growth_a, 2) == 5.41
assert seq_a_full == 22 and SEQ_A[-1]["ran_out"] and SEQ_A[-1]["year"] == 23          # bad years first: empty in year 23
assert round(seq_a_left_y23) == 62_445 and round(seq_a_need_y23) == 76_644
assert seq_b_full == 30 and round(seq_b_end / M, 2) == 1.83                           # bad years last: ~$1.83M left
assert OTHER_INCOME_CUT_IN[0.04] == 25 * LAKH and round(OTHER_INCOME_CUT_IN[0.03]) == 3_333_333
assert OTHER_INCOME_CUT_US == 250_000
assert round(FEES_COST_PCT * 100, 1) == 12.8                                          # 1% fees cut the safe rate by about an eighth
assert round(p60_85 * 100) == 26 and round(p60_85_urban * 100) == 32                  # "about 1 in 4 (urban: about 1 in 3) reach 85"
assert round(p60_80 * 100) == 44
assert round(p_couple_one_85 * 100) == 45                                             # couple: "close to a coin flip" (label)
assert round(eps_under_1500_share * 100) == 60 and round(eps_over_6000_share * 100, 2) == 0.66
assert SRS["e60"] == 18.3 and WHO_E60[("India", 2023)] == 18.8 and WHO_E60[("USA", 2023)] == 23.3
assert PFAU_2010["safe_4pct_in"] == 4 and PFAU_2010["countries"] == 17

# ================================================================ title (<= 60 chars, the searchable question first)
TITLE_IDEA = "How Much Money Do You Need to Retire? 25x or 33x?"     # pays off: 4% -> 25x; 3% -> 33x (Indian study); the film shows why
TITLE_ALTERNATES = ["How Much Money Do You Need to Retire? The 4% Rule, Tested",   # the brief's working title
                    "How Much Money Do You Need to Retire? 4% Rule in $ and ₹",
                    "How Much Money Do You Need to Retire? Is 25x Enough?"]
assert all(len(t) <= 60 for t in [TITLE_IDEA] + TITLE_ALTERNATES)
assert all(t.startswith("How Much Money Do You Need to Retire?") for t in [TITLE_IDEA] + TITLE_ALTERNATES)
assert TITLE_IDEA != "What Is the 4% Rule? $1 Million = $40,000 a Year?"          # must differ from the Short (099)

TIME_SENSITIVE = {
    "Morningstar": "Updated every December. The 8 Dec 2026 figure (4.1%) is the latest at airing (29 Jan 2027); say 'Morningstar, "
                   "December 2026'. Its own report was not opened (403): if the film agent can open it, re-check 4.1%, 40% "
                   "stocks, 90%, 30 years.",
    "CPI": "India Nov 2026 6.17% (provisional, MoSPI 14 Dec 2026); India's Dec 2026 CPI is due 12 Jan 2027 and the US Dec 2026 "
           "CPI in mid-January - before airing. Either keep 'November 2026' on screen or re-check on build day. The World Bank "
           "yearly averages do not change.",
    "SRS": "SRS 2020-24 life tables exist (May 2026, SECOND) but were not opened; the film uses SRS 2016-20 and WHO 2023 with dates.",
}

LEFT_OUT = """
MYTHS (say the opposite, with the source):
- "4% of whatever is left each year." FALSE: Bengen: "After the first year, the withdrawal rate is no longer used for computing
  the amount withdrawn" - year 1 is 4% of the starting pot, later years are last year's amount plus inflation (Morningstar's
  base case uses the same "fixed real" convention). Taking 4% of what is left is a different (flexible) method.
- "The rule guarantees your money lasts." FALSE: it is what would have worked in past US data (Bengen: "should be safe";
  Trinity: 95% of past periods for 50/50). Morningstar's figures target a 90% chance, i.e. 1 in 10 simulated paths fails.
- "4% works anywhere." Not shown: Pfau (2010): 4% would have been "safe" in only 4 of 17 developed countries' histories; Indian
  studies (Saraogi 2022; Raju & Saraogi 2024) suggest 3%-3.5%. India was not in Pfau's sample: never say "4% failed in India"
  as a historical fact.
- "25x lasts forever / you never touch the capital." FALSE: the rule spends capital; if returns only match inflation, 25x
  lasts exactly 25 years (COMPUTED).
- "Indians live longer in retirement than Americans." FALSE on averages: life expectancy at 60 is 18.8 (India) vs 23.3 (US)
  years (WHO, 2023). The honest India point is different: averages hide the tail (about 1 in 4 who reach 60 pass 85, SRS
  2016-20), and someone who stops work at 60 and plans to 90 needs 30 years. (The brief's "longer retirements" is reframed.)
OUT FOR LACK OF A PRIMARY SOURCE (or because it adds noise):
- The 1998 Trinity table's other cells (as quoted on websites): the AAII article could not be opened, and the archived copy
  was not used. Only "95% for 50/50" is confirmed for 1998. The heat grid uses the authors' 1999 update (READ).
- Bengen's "4.5% rule" label for his 1990s follow-ups: not confirmed; the dated later figures are 4.15% -> 4.58% (2006, via
  Pfau 2010) and 4.7% (Aug 2025, Money). His own 2025 view that today's retirees could start at "5.25% to 5.5%" (Money): a
  personal view in a book interview, not research; left out (it would read like a recommendation).
- Morningstar 2021 and 2022 asset mixes and exact dates (SECOND); the Dec 2026 report's 40-year (3.5%), guardrails (5.4%),
  6.0% and assumption details (vendor blog, SECOND). Use them only labelled, or not at all; the 4.1% headline is READ* (Bloomberg).
- Morningstar's "worst historical 30-year period for 50/50" (3.9%): the 2024 report dates it to 1929, the 2025 report to 1968 -
  method changes; not used. Bengen's own worst start (1966, 33 years) is used, plus Morningstar's 1966 inflation example.
- TIPS ladders (4.5% on 30 Sep 2025), annuity payout rates, specific annuity or pension products, NPS/EPF/SCSS/PPF rates,
  Indian bond yields, Indian stock-market returns (the conflicting yield quotes found were not reliable), "safe" Indian
  products: out - the film gives no product view. Indian returns appear only as labelled ILLUSTRATIONS.
- PLFS "53.4% of salaried employees have no social security" (SECOND); EPS-95 "minimum Rs 1,000 since 2014" (date not
  confirmed). Use only the EPS-95 figures in this file (31 Mar 2025, via Business Today/PTI), with their date.
- Currency conversion between the $ and Rs examples: out (separate example households).
- Sensex/Nifty long-run returns, Rule of 72, accumulation maths: in L022 / 106 / 123 - link, don't repeat.
- Health-care cost figures for India: none sourced - say only "health costs vary and can be large" (Morningstar's US
  long-term-care shock: 3.9% -> 3.5%, may be used with its label).
- Politics: the Finance Ministry release's credit to policy, EPS-95 pension demands and parliamentary exchanges: out.
"""

CARE = """
NO ADVICE FOR ANY PERSON. The film explains a rule of thumb and what research found; it never tells a viewer what rate to use,
  what to buy or when to retire. Say "researchers estimated", "in this example". On screen throughout the money sections:
  "For education only. Not financial advice. Past results don't guarantee future returns."
NO PRODUCT, FUND, ANNUITY, INSURER, BROKER OR ADVISORY FIRM NAMED as a recommendation. Morningstar is named as a research source
  only. Ravi Saraogi is named only as the author of the Indian studies (a CFA and SEBI-registered adviser who co-founded an
  advisory firm - never name or show the firm). Social Security, pensions, annuities and EPS-95 are concepts or dated facts.
ILLUSTRATIONS LABELLED. Every ₹/$ projection says ILLUSTRATION on screen with its assumptions: "steady 7% return, 6% inflation,
  no tax or fees" or "same 30 returns in opposite order - not real data". The 6% and 3% inflation rates are assumptions close to
  the sourced averages (India 6.1%, US 2.6% for 2000-2024; Bengen's US 3%); never call them forecasts.
ATTRIBUTE AND DATE EVERY RESEARCH NUMBER: "Bengen, 1994", "Cooley, Hubbard and Walz, 1998 (Trinity University)", "Morningstar,
  December 2026", "Saraogi, 2022; Raju and Saraogi, 2024 (working papers)". Morningstar names its reports one year ahead
  (Dec 2025 = "for 2026", Dec 2026 = "2027"): put the publication month on screen to avoid confusion.
QUOTES EXACT, or paraphrase and say so. Bengen's rule quote may drop only "[Figure 1(B)]" (shown as "...").
NO FEAR-MONGERING. The point is not "you can never retire" or "4% is dead": US estimates moved between 3.3% and 4.1% in six
  years and the latest is above 4%. In India the honest message is "plan for higher inflation and a long tail; a lower start or
  more flexibility buys safety", not doom. No red sirens on the India section; no "the rule is a lie".
DON'T CHERRY-PICK INFLATION. India's CPI fell to 2.4% in 2025 (World Bank) and was back at 6.17% in Nov 2026 (MoSPI): use the
  long averages for planning examples and show one recent month only with its date.
HONEST LIMITS ON SCREEN: historical US data; future returns unknown; taxes, fees and health costs vary (1% fees cut
  Morningstar's 3.9% to 3.4%); this is general education.
PEOPLE. Bengen (a financial planner, named as author of the 1994 paper) and the Trinity authors may be named; no photos of any
  of them unless freely licensed (none found). Generic photos: no identifiable private person as the subject.
NO POLITICS: no government, party or minister credited or blamed for inflation or pensions.
VOICE: "four percent", "twenty-five times", "thirty-three times", "one point five crore", "fifty lakh"; Kokoro/Chatterbox may
  need "Ben-jen" for Bengen - check phonemes.
"""

STORY = """
Hook + six chapters, ~1,300-1,600 words, facts only from this file. Spine: the famous answer (25x) is real but it is a
summary of one country's history; the honest answer depends on inflation, time and flexibility - and in India it is closer
to 29-33x for researchers who have checked.

HOOK (<= 45 s). Frame 0, true scale: one block = one year of spending, Rs 6 lakh (Rs 50,000 a month). Stack A: 25 blocks =
Rs 1.5 crore - "the 4% rule". Stack B rises beside it to 33 and a third blocks = Rs 2 crore. Question in huge type: HOW MUCH
DO YOU NEED TO RETIRE? The gap lights up: Rs 50 lakh. ($ twin, smaller, for the global viewer: 25 x $40,000 = $1,000,000.)
Promise: where 25 comes from, what it quietly assumes, and why researchers in India land nearer 33.
OPEN LOOP A: "The rule was built from one country's history. Which years almost broke it?" (pays ch. 1 and 3)
OPEN LOOP B: "And one researcher's number for India is lower than 4%. Why?" (pays ch. 5)
OPEN LOOP C: "By the end: the three things that matter more than the number itself." (pays ch. 6)

1. WHERE 4% CAME FROM (1994-1998). A US financial planner, William Bengen, tested 51 retirements starting each year from
   1926 (Ibbotson data, half stocks/half Treasury notes). Year 1: 4% of the starting pot; then last year's amount plus
   inflation ("After the first year, the withdrawal rate is no longer used..."). The money never ran out in under 33 years -
   the worst start was 1966. 4.25% could fail in 28. 3% was "absolutely safe". Four years later three Trinity University
   professors (Cooley, Hubbard, Walz) found 4% survived 95% of past 30-year periods with a 50/50 mix (the heat grid: 1999
   update). Loop: "So where does the number 25 come from?"

2. THE 25x SHORTCUT, AND ITS HIDDEN ASSUMPTION. 1 / 0.04 = 25: $40,000 a year -> $1,000,000; Rs 6 lakh -> Rs 1.5 crore. The
   twist few people see: 25x is exactly 25 years of spending if your money only keeps up with inflation. To stretch to 30 it
   needs about 1.3% a year above inflation, every year (steady-return arithmetic). 3% (33x) lasts 30 years even if returns
   trail inflation slightly. Loop: "But markets aren't steady - and the order of good and bad years matters more than the
   average."

3. THE ORDER OF RETURNS - pays LOOP A. Two retirees, $1M each, $40,000 + 3% a year, the same 30 returns averaging 6%: one gets
   the three bad years first and is empty in year 23; the other gets them last and ends with about $1.83M (ILLUSTRATION).
   Bengen's warning: "The logical fallacy ... was assuming that average returns and average inflation rates are a sound basis".
   Morningstar (Dec 2025): nearly 70% of failed simulations had lost money by year 5. The real 1966 retiree: inflation over
   25% in five years (Morningstar). Loop: "So what do researchers say today?"

4. THE DOUBTS, DATED. Morningstar's yearly estimate: 3.3% (2021), 3.8% (2022), 4.0% (2023), 3.7% (2024), 3.9% (2025), 4.1% (Dec
   2026, a record). Why it moves: bond yields (up -> higher; 10-year US yield 4.15% -> 5.01% during 2026) and share
   valuations (high -> lower). What it assumes: 30 years, a 90% chance, about 40% stocks, no taxes or fees (1% fees: 3.9% ->
   3.4%); 35 years: 3.5%, 40 years: 3.3% (Dec 2025). Bengen himself now says 4.7% with more asset classes (Aug 2025). But the US
   was lucky: across 17 countries' histories, 4% was "safe" in only 4 (Pfau, 2010). Loop: "Now carry the rule to India."

5. INDIA - pays LOOP B. Inflation: about 6.1% a year in India vs 2.6% in the US (2000-2024, World Bank); prices x4.4 vs x1.9
   since 1999; Nov 2026: 6.17% vs 3.7%; even the targets differ (RBI 4%, Fed 2%). The bill: Rs 50,000 a month becomes about
   Rs 2.71 lakh a month by year 30 at 6% (x5.4); $40,000 becomes $94,263 at 3% (x2.4). Worked example (ILLUSTRATION: steady 7%,
   6% inflation): Rs 1.5 crore at 4% runs out in year 29 (age 88); Rs 2 crore at 3% still holds about Rs 3.23 crore at 90
   (about Rs 56 lakh in today's money). The
   research: Saraogi (2022, working paper): 4% ran out early in nearly a third of his simulations; Raju & Saraogi (2024):
   3%-3.5% -> 29x-33x. (His 2022 "3% for an average investor / 2.6% conservative" is SECOND: abstract snippet only.) Time: average life at 60 is 18.3 years (SRS 2016-20) - but about 1 in 4 pass 85 (urban
   nearer 1 in 3); for a couple, close to a coin flip that one does (assumption: independent lives). Pensions: more than half
   of 8.15 million EPS-95 pensioners got under Rs 1,500 a month (Mar 2025) - most people's retirement is their own pot.
   Loop: "So is the only answer 'save more'?"

6. THE LEVERS, AND WHAT YOU CAN HONESTLY TAKE - pays LOOP C. Flexibility: Bengen's 1929 retiree who cut spending 5% had 20%
   more wealth by 1949; Morningstar's flexible methods allowed up to 5.7% at the start (Dec 2025). Other income: every Rs 1 lakh
   a year from work, rent or a pension cuts the pot needed by Rs 25 lakh (at 4%). Guaranteed income (pensions, annuities, US
   Social Security with its yearly inflation raise) as concepts only. USABLE: (1) know your yearly spending - the number is a
   multiple of it; (2) 25x is a starting estimate from US history, not a promise; (3) in India, plan for higher inflation and
   a long tail: a lower starting rate (researchers: 3%-3.5%) or more flexibility; (4) start early (link 123 / 106); (5) review
   every year. LIMITS: past US data; future returns unknown; taxes, fees and health costs vary; general education, not advice.
   END: pull back to the two stacks - 25 and 33 - with the three levers (inflation, time, flexibility) between them.
"""

PHOTOS = """
Freely licensed leads only (CC BY, CC BY-SA, CC0, public domain). Nothing downloaded. No identifiable private person as the
subject; no product, bank or insurer logos. Openverse (api.openverse.org) answered 429 all day, so new leads are Commons pages
(READ*, 30 Dec 2026); tools/fetch_photo.py accepts only CC BY / CC0 / PDM - CC BY-SA files need the film agent's care (credit +
same licence for the photo) or a non-SA alternative. No free photo of William Bengen or the Trinity authors was searched for or
is needed. Most of this film should be drawn (stacks, grids, bars, lines).
ALREADY IN THE REPO (credited, reusable):
- assets/photos/retired_couple_hand_in_hand.jpg - "Hand in Hand", garryknight, CC BY 2.0,
  https://www.flickr.com/photos/8176740@N05/5836253352 (an older couple seen from BEHIND at a London crossing; crop to the couple:
  small passers-by faces in the background). Used for the 099 thumbnail - pick another for this film's thumbnail if possible.
- assets/photos/piggy_bank_coins.jpg - "Piggy Bank", Images_of_Money, CC BY 2.0, https://www.flickr.com/photos/59937401@N07/5929478505
- assets/photos/piggy_bank_coin_drop.jpg - "Piggy savings bank", Alan Cleaver, CC BY 2.0, https://www.flickr.com/photos/11121568@N06/2638883650
- assets/photos/india_vegetable_market.jpg - "Indian vegetable market", shankar s., CC BY 2.0,
  https://www.flickr.com/photos/77742560@N06/7637716258 (prices / inflation in India; check no face is the subject)
- assets/photos/grocery_aisle_prices.jpg - "Sale aisles at Fiesta", rutlo, CC BY 2.0, https://www.flickr.com/photos/26809429@N02/3978605823 (US prices)
- assets/photos/gas_station_price_sign.jpg - Tate Nations, CC BY 2.0, https://www.flickr.com/photos/96247146@N00/5690658234 (US prices, 2011)
- assets/photos/dollar_bills_100s.jpg - "Money", Ervins Strauhmanis, CC BY 2.0, https://www.flickr.com/photos/76523360@N03/9544834557
- assets/photos/beach_hammock_palms.jpg - Lost In The RP, CC BY 2.0, https://www.flickr.com/photos/46175590@N08/4323800353 (the
  "retirement dream" cliché - use sparingly or not at all)
- assets/photos/family_beach_sunset.jpg - "Family Silhouette", Weekend Wayfarers, CC BY 2.0 (silhouettes only)
- (Do NOT use wall_street_sign / nyse_* as "the 4% rule"; Bengen's data were index returns, not a place.)
NEW LEADS (Wikimedia Commons file pages, READ*):
- Empty bench: https://commons.wikimedia.org/wiki/File:Lonely_Bench_(9743109864).jpg - Evgeniy Isaev (Flickr
  https://www.flickr.com/photos/43257267@N08/9743109864/), CC BY 2.0, 14 Sep 2013, 1280x852 ("Kolomenskoe. Moscow 2013.").
  CC BY: easiest licence. (Look at it first: the page text cannot confirm no person is in frame.)
- Empty bench: https://commons.wikimedia.org/wiki/File:Garden_lawn_bench_Waterperry_Gardens_Oxfordshire_England.jpg - Acabashi
  (own work), CC BY-SA 4.0, 6 Apr 2026, 6240x4160.
- Hourglass (time / horizon): https://commons.wikimedia.org/wiki/File:Hourglass_with_flowing_sand.jpg - Pauloleong2002 (own
  work), CC BY-SA 4.0, 11 Sep 2022, 2286x2934.
- Indian coins: https://commons.wikimedia.org/wiki/File:11_types_of_coins.JPG - Bhaskaranaidu (own work), released into the
  PUBLIC DOMAIN by the photographer, 1 Jun 2012, 2592x1944 (several Indian rupee coins; the page has no note on the coin designs -
  use as a generic "rupee coins" texture, no claim about any coin).
- Other Commons titles seen in Category:Empty_benches and Category:Hourglasses (not opened; read each page first): "Bench by
  the road.jpg", "Bench at Sortedams Sø.JPG", "Hourglass with sand.jpg", "Sand clock Enschede.jpg".
DRAW, DON'T PHOTOGRAPH: the 25x block stacks, Bengen's start-year bars (schematic, labelled), the Trinity heat grid,
  Morningstar's six bars, the two-retiree lines, the bill growing over 30 years, the 100-people longevity grid, a calendar
  (draw a generic one: no Commons calendar photo was found). Research papers may be shown as labelled recreations (PaperDoc)
  quoting only the sentences in this file (Bengen 1994; Morningstar 2025), listed in photos.json "recreations"; no journal
  logos or page scans (copyright not confirmed).
DO NOT USE: photos of real retirees' faces as "examples", insurer/annuity/bank ads, AI images of people, stock photos implying
  a product or endorsement.
"""
# ===================================================================================================================
# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================
# ===================================================================================================================

# =====================================================================================================================
# ============================== THE FILM BLOCK (stage 1, 30 Dec 2026): what the film shows and says ==================
# =====================================================================================================================
# Every on-screen string of chapter 1 and the voice's figures for chapters II-VI, computed from the MODEL BLOCK above and
# asserted (the rounding the narrator says). Later stages: add your own block BELOW this one (above the last line).

import math as _m


def grp(n):
    """Indian digit grouping: 1500000 -> '15,00,000'"""
    s = str(int(round(n)))
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:]); head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts + [tail])


def inr(n):
    return "₹" + grp(n)


def usd(n):
    return "${:,.0f}".format(n)


def lakh_s(x, nd=0):
    v = x / LAKH
    return ("₹{:." + str(nd) + "f} LAKH").format(v)


def crore_s(x, nd=1):
    v = x / CRORE
    s = ("{:." + str(nd) + "f}").format(v)
    if nd and s.endswith("0") and "." in s and float(s) == int(float(s)):
        s = str(int(float(s)))
    return "₹" + s + " CRORE"


assert grp(1_500_000) == "15,00,000" and grp(32_51_033) == "32,51,033" and grp(999) == "999"
assert crore_s(POT_IN[0.04]) == "₹1.5 CRORE" and crore_s(POT_IN[0.03]) == "₹2 CRORE" and lakh_s(GAP_IN_25_33) == "₹50 LAKH"

# ------------------------------------------------------------------------- honesty labels (on screen)
RECREATION = "RECREATION"
ILLUSTRATION = "ILLUSTRATION"
COMPUTED = "COMPUTED"
NOT_ADVICE = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
PAST_RESULTS = "PAST RESULTS DON'T GUARANTEE FUTURE RETURNS"
DISCLAIMER = "For education only. Not financial advice. Past results don't guarantee future returns."
SEPARATE = "$ AND ₹ ARE SEPARATE EXAMPLE HOUSEHOLDS (NOT A CONVERSION)"

# ------------------------------------------------------------------------- dated source labels (short, for cards)
SRC_BENGEN = "W. BENGEN · JOURNAL OF FINANCIAL PLANNING · OCT 1994"
SRC_BENGEN_DATA = "DATA: IBBOTSON 1992 YEARBOOK (US)"
SRC_TRINITY98 = "COOLEY, HUBBARD & WALZ · AAII JOURNAL · FEB 1998"
SRC_TRINITY99 = "TABLE: THEIR 1999 UPDATE · US DATA 1926–1997 · 43 PERIODS"
SRC_AAII08 = "95% FOR 50/50 CONFIRMED BY AAII JOURNAL (JUL 2008)"
SRC_PFAU15 = "PFAU (2015): A COUNT OF PAST PERIODS, NOT A FORECAST"
SRC_PFAU10 = "PFAU · JOURNAL OF FINANCIAL PLANNING · DEC 2010"
SRC_MONEY25 = "BENGEN, AS REPORTED BY MONEY.COM · 15 AUG 2025"
SRC_MSTAR = {2021: "MORNINGSTAR · 2021 REPORT", 2022: "MORNINGSTAR · 2022 REPORT",
             2023: "MORNINGSTAR · PUBLISHED 13 NOV 2023", 2024: "MORNINGSTAR · PUBLISHED 11 DEC 2024",
             2025: "MORNINGSTAR · PUBLISHED 3 DEC 2025 (\"FOR 2026\")", 2026: "MORNINGSTAR · PUBLISHED 8 DEC 2026 (\"2027\")"}
SRC_MSTAR26_VIA = "4.1% AS REPORTED BY BLOOMBERG · 8 DEC 2026"
SRC_WB = "WORLD BANK · CONSUMER PRICES · 2000–2024"
SRC_MOSPI = "MOSPI · NOV 2026 (PROVISIONAL) · BLS VIA FRED"
SRC_SRS = "SRS ABRIDGED LIFE TABLES 2016–20 · REGISTRAR GENERAL OF INDIA"
SRC_WHO = "WHO GLOBAL HEALTH ESTIMATES · 2023"
SRC_SARAOGI = "RAVI SARAOGI · 2022 · WORKING PAPER"
SRC_RAJU = "RAJAN RAJU & RAVI SARAOGI · 2024 · WORKING PAPER"
SRC_SWR_VIA = "AS SUMMARISED BY BUSINESS TODAY · 21 JUL 2025"
SRC_EPS = "EPS-95 · LABOUR MINISTRY DATA (VIA PTI) · 31 MAR 2025"

# ------------------------------------------------------------------------- THE UNIT: ONE GLASS = ONE YEAR OF SPENDING
UNIT_S = "ONE GLASS = ONE YEAR OF SPENDING"
UNIT_IN = "₹50,000 / MONTH = ₹6 LAKH / YEAR"
UNIT_US = "OR A US EXAMPLE: $40,000 / YEAR"
assert SPEND_IN_MONTH == 50_000 and SPEND_IN == 6 * LAKH and SPEND_US == 40_000
GLASSES_A = MULT[0.04]                                   # 25 glasses
GLASSES_B = MULT[0.03]                                   # 33.33 glasses (33 and a third)
GLASSES_B_TOP = MULT[0.035]                              # 28.57: the top of Raju & Saraogi's range (a tick on row B)
GLASSES_GAP = GLASSES_B - GLASSES_A                      # 8.33 glasses = Rs 50 lakh
assert GLASSES_A == 25 and abs(GLASSES_B - 100 / 3) < 1e-9 and abs(GLASSES_GAP - 25 / 3) < 1e-9
assert abs(GLASSES_GAP * SPEND_IN - GAP_IN_25_33) < 1e-6 and abs(GLASSES_B * SPEND_IN - POT_IN[0.03]) < 1e-6

# ------------------------------------------------------------------------- 1A: the hook (frame 0)
HOOK_Q = ("HOW MUCH DO YOU NEED", "TO RETIRE?")             # the title's question (accepted rule-5 exception: line 1 says it)
ROW_A_HEAD = "THE 4% RULE"
ROW_A_X = "25×"
ROW_A_SUM = crore_s(POT_IN[0.04])                            # ₹1.5 CRORE
ROW_A_USD = usd(POT_US[0.04])                                # $1,000,000
ROW_B_HEAD = "INDIA STUDIES: 3%"
ROW_B_X = ("33", "⅓×")                                       # drawn with frac_text
ROW_B_SUM = crore_s(POT_IN[0.03])                            # ₹2 CRORE
ROW_B_NOTE = ("RAJU & SARAOGI · 2024", "WORKING PAPER: 3–3.5%", "TICK: 3.5% = 28.6×")
ROW_B_TICK = "3.5% = 28.6×"
GAP_S = lakh_s(GAP_IN_25_33)                                 # ₹50 LAKH
GAP_SUB = "THE GAP"
HOOK_NOTE = "ILLUSTRATION · AN EXAMPLE HOUSEHOLD · $ AND ₹ ARE SEPARATE EXAMPLES"
assert ROW_A_SUM == "₹1.5 CRORE" and ROW_A_USD == "$1,000,000" and ROW_B_SUM == "₹2 CRORE" and GAP_S == "₹50 LAKH"
assert round(GLASSES_B_TOP, 1) == 28.6 and INDIA_SWR_RANGE == (0.03, 0.035)

# ------------------------------------------------------------------------- 1B: three open questions (linen drapes)
LOOPS = [("A", "WHICH START YEARS", "NEARLY FAILED?", "ANSWERED IN III"),
         ("B", "WHY DOES ONE INDIAN", "STUDY LAND BELOW 4%?", "ANSWERED IN V"),
         ("C", "THREE LEVERS THAT COUNT", "FOR MORE THAN 25× OR 33×", "ANSWERED IN VI")]
LOOPS_HEAD = "THREE OPEN QUESTIONS"
ASSUME_HEAD = "TESTED ON US HISTORY"

# ------------------------------------------------------------------------- 1C: the paper and the test
PAPER_TITLE = "Determining Withdrawal Rates Using Historical Data"
PAPER_HEAD = "OCTOBER 1994"
PAPER_JOURNAL = "Journal of Financial Planning"
PAPER_BY = "WILLIAM P. BENGEN"
PAPER_FOOT = "RECREATION · AS PUBLISHED"
YEARS_FIRST, YEARS_LAST = BENGEN["first_start"].year, BENGEN["first_start"].year + BENGEN["n_start_years"] - 1
assert (YEARS_FIRST, YEARS_LAST) == (1926, 1976)
TEST_N_S = str(BENGEN["n_start_years"])                     # "51"
TEST_N_SUB = "START YEARS · ONE RETIREMENT EACH"
TEST_MIX = "HALF US STOCKS · HALF US TREASURY NOTES"
TEST_MIX_SUB = ("REBALANCED", SRC_BENGEN_DATA)
TEST_GOAL = "GOAL: MONEY THAT LASTS 30 YEARS"
assert BENGEN_MIN_YEARS == 30 and TEST_N_S == "51"

# ------------------------------------------------------------------------- 1D: the rule as a mechanism (₹ example)
RULE_POT = POT_IN[0.04]                                      # ₹1.5 crore
RULE_W = [SPEND_IN * (1 + INFL_IN) ** k for k in range(3)]   # ₹6.00 / 6.36 / 6.74 lakh (ILLUSTRATION: 6% inflation)
RULE_W_S = ["₹{:.2f} LAKH".format(w / LAKH) for w in RULE_W]
assert RULE_W_S == ["₹6.00 LAKH", "₹6.36 LAKH", "₹6.74 LAKH"] and abs(RULE_W[0] - 0.04 * RULE_POT) < 1e-6
RULE_POT_S = crore_s(RULE_POT) + " AT THE START"
RULE_Y1 = "YEAR 1 = 4% × THE POT AT THE START"
RULE_YN = "LATER YEARS: LAST YEAR'S SUM + INFLATION"
RULE_STEP = "+6%"                                            # the assumed inflation step
RULE_NOT = "4% OF WHAT'S LEFT"                               # struck through (a different, flexible method)
RULE_NOT_SUB = "A DIFFERENT METHOD"
RULE_NOTE = "ILLUSTRATION · 6% INFLATION ASSUMED (INDIA 2000–2024: 6.1%)"
assert round(avg_in_00_24 * 100, 1) == 6.1 and INFL_IN == 0.06
HOW_QUOTE = BENGEN_Q["how"]                                  # on a RECREATION page (exact)

# ------------------------------------------------------------------------- 1E: the 51 results (sorted, honest)
RES_CAP = 50                                                 # Bengen's chart stops at 50 years
RES_AT_CAP = BENGEN_CAP50_AT_4PCT["50/50"]                   # 40 start years reached the cap
RES_SHORT = BENGEN_SHORTEST_50_50                            # 33 years (the 1966 start)
RES_MID = BENGEN["n_start_years"] - RES_AT_CAP - 1           # 10 start years between 33 and 50 (heights not in the text)
assert (RES_AT_CAP, RES_MID, RES_SHORT) == (40, 10, 33) and RES_AT_CAP + RES_MID + 1 == 51
RES_HEAD = "AT 4%: HOW LONG THE MONEY LASTED"
RES_SORT = "51 START YEARS, SORTED BY RESULT (NOT BY YEAR)"
RES_CAP_S = "40 REACHED THE CHART'S 50-YEAR TOP"
RES_MID_S = ("10 MORE: 33 TO 50 YEARS", "(HEIGHTS NOT GIVEN)")
RES_SHORT_S = "33 YEARS"
RES_WORST = str(BENGEN_WORST_START)                          # "1966"
RES_WORST_SUB = "THE SHORTEST"
RES_425 = "4¼%: 28 YEARS"
RES_425_SUB = "IF THE PAST REPEATED"
RES_3 = "3%"
RES_GOAL = "30-YEAR GOAL"
assert BENGEN_425 == dict(rate=0.0425, shortest=28) and BENGEN_ABS_SAFE["rate"] == 0.03 and BENGEN_WORST_START == 1966
SAFE_QUOTE = ('an "absolutely safe" (to the extent history is a guide) initial withdrawal level is 3 percent')
assert SAFE_QUOTE.replace('"', "") in ("It is clear from Figure l(A) that an absolutely safe (to the extent history is a guide) "
                                       "initial withdrawal level is 3 percent, in that it ensures that portfolio longevity is "
                                       "never less than 50 years.")

# ------------------------------------------------------------------------- 1F: the Trinity grid (1999 update) and 1998's 95%
TRIN_ROWS = ["100% stocks", "75% stocks/25% bonds", "50% stocks/50% bonds", "25% stocks/75% bonds", "100% bonds"]
TRIN_ROW_S = ["100% STOCKS", "75 / 25", "50 / 50", "25 / 75", "100% BONDS"]
TRIN_COLS = [3, 4, 5, 6, 7]
TRIN_COL_S = ["3%", "4%", "5%", "6%", "7%"]
TRIN_VALUES = [[TRINITY_1999_30Y[r][k] for k in TRIN_COLS] for r in TRIN_ROWS]
assert [row[1] for row in TRIN_VALUES] == [98, 100, 95, 74, 19] and TRINITY_1999_N30 == 43
TRIN_HEAD = "TRINITY UNIVERSITY · SHARE OF PAST 30-YEAR PERIODS THAT LASTED"
TRIN_98 = "95%"
TRIN_98_SUB = ("4% START · HALF STOCKS", "THE 1998 STUDY")
assert TRINITY_1998["success_4pct_30y_50_50"] == 95 and TRINITY_1998["data"] == (1926, 1995)
TRIN_COUNT = ("43 PAST PERIODS COUNTED", "NOT A FORECAST")
TRIN_AXIS_R = "STOCKS / BONDS"
TRIN_AXIS_C = "FIRST-YEAR WITHDRAWAL"
NEXT_II = ("NEXT: II", "THE 25× SHORTCUT")

# ------------------------------------------------------------------------- the voice's figures for chapters II-VI (asserted now)
# II: 25x and its hidden assumption (steady-return arithmetic; ILLUSTRATION)
MULT_S = {r: "{:.1f}×".format(MULT[r]) for r in RATES}                 # 25.0x / 28.6x / 33.3x
assert MULT_S == {0.04: "25.0×", 0.035: "28.6×", 0.03: "33.3×"}
assert round(MULT[0.035]) == 29 and round(MULT[0.03]) == 33            # "about twenty-nine / about thirty-three"
ZERO_REAL_YEARS = LASTS_ZERO_REAL_4                                    # 25.0: returns = inflation -> exactly 25 years
REAL_NEEDED_S = "+{:.1f}% A YEAR ABOVE INFLATION".format(REAL_NEEDED[0.04] * 100)   # +1.3%
assert REAL_NEEDED_S == "+1.3% A YEAR ABOVE INFLATION" and round(ZERO_REAL_YEARS, 6) == 25.0
REAL_3_S = "{:.1f}%".format(REAL_NEEDED[0.03] * 100)                    # -0.7%: 3% lasts 30 years if returns trail inflation by up to 0.7 points
assert REAL_3_S == "-0.7%"
US_1PT = LASTS_US[(0.04, 0.04)]                                        # 28.5 years ($1M, 3% inflation, steady 4% return)
US_2PT = LASTS_US[(0.04, 0.05)]                                        # 33.6 years
assert round(US_1PT, 1) == 28.5 and round(US_2PT, 1) == 33.6           # "about twenty-eight and a half / thirty-three and a half"
# III: the order of returns (ILLUSTRATION: same 30 returns, opposite order; $1M, $40,000 + 3% a year)
SEQ_RETURNS_S = ["−20%", "−10%", "−6%"] + ["+8%"] * 27
assert SEQ_BAD_FIRST[:3] == [-0.20, -0.10, -0.06] and SEQ_BAD_FIRST[3:] == [0.08] * 27
SEQ_A_EMPTY_YEAR = SEQ_A[-1]["year"]                                   # 23
SEQ_B_END_S = "≈ ${:.1f} MILLION".format(seq_b_end / M)                # ≈ $1.8 MILLION ($1.83M)
assert SEQ_A_EMPTY_YEAR == 23 and SEQ_B_END_S == "≈ $1.8 MILLION" and round(seq_b_end / M, 2) == 1.83
SEQ_FAIL_S = MSTAR_2025["failures_with_loss_by_y5"]                    # "nearly 70%"
SEQ_GOOD5_S = MSTAR_2025["fail_after_good_5y"]                         # "only about a 4% chance"
SEQ_1966_S = MSTAR_2025["y1966"]["infl_5y"]                            # "more than 25%"
# IV: researchers now (dated)
MSTAR_RATES = [MSTAR[y]["rate"] for y in sorted(MSTAR)]                 # 3.3 3.8 4.0 3.7 3.9 4.1
assert MSTAR_RATES == [3.3, 3.8, 4.0, 3.7, 3.9, 4.1] and MSTAR[2026]["rate"] == max(MSTAR_RATES)
MSTAR_GLASSES = {y: 100 / MSTAR[y]["rate"] for y in MSTAR}              # the multiple in glasses: 30.3 ... 24.4
assert [round(MSTAR_GLASSES[y], 1) for y in sorted(MSTAR)] == [30.3, 26.3, 25.0, 27.0, 25.6, 24.4]
FEES_S = (MSTAR[2025]["rate"], MSTAR_2025["fees_1pct"])                 # 3.9 -> 3.4 with 1% fees
H35_S = MSTAR_2025["h35"]                                              # 3.5% for 35 years (Dec 2025)
BENGEN_NOW = 4.7                                                       # [MONEY-2025]
assert BENGEN_LATER[1][1] == BENGEN_NOW and FEES_S == (3.9, 3.4) and H35_S == 3.5
PFAU_S = (PFAU_2010["safe_4pct_in"], PFAU_2010["countries"])            # 4 of 17
assert PFAU_S == (4, 17)
# V: India (WB averages; the bill at 6% vs 3%; the worked example; the studies; the tail; EPS-95)
INFL_IN_S, INFL_US_S = "{:.1f}%".format(avg_in_00_24 * 100), "{:.1f}%".format(avg_us_00_24 * 100)
assert (INFL_IN_S, INFL_US_S) == ("6.1%", "2.6%")
BILL_IN_Y30_S = "≈ ₹{:.1f} LAKH / MONTH".format(MONTHLY_NEED_IN[-1] / LAKH)   # ≈ ₹2.7 LAKH (₹2,70,919)
BILL_US_Y30_S = "≈ ${:,.0f} / YEAR".format(round(YEARLY_NEED_US[-1], -3))      # ≈ $94,000 ($94,263)
assert BILL_IN_Y30_S == "≈ ₹2.7 LAKH / MONTH" and BILL_US_Y30_S == "≈ $94,000 / YEAR"
WORKED_4 = (full4 + 1, ran_out_age_4)                                  # runs out in year 29, at age 88
WORKED_3 = (round(left_at_90_3 / CRORE, 1), round(left_at_90_3_today / LAKH))   # ≈ ₹3.2 crore at 90 = ≈ ₹56 lakh today
assert WORKED_4 == (29, 88) and WORKED_3 == (3.2, 56)
SWR_X_S = "≈ {:.0f}–{:.0f}×".format(INDIA_SWR_MULT[0], INDIA_SWR_MULT[1])     # ≈ 29–33×
assert SWR_X_S == "≈ 29–33×"
E60_S = SRS["e60"]                                                     # 18.3 years ("about eighteen")
TAIL_S = round(p60_85 * 100)                                           # 26 in 100 live past 85 ("about one in four")
COUPLE_S = round(p_couple_one_85 * 100)                                # 45 in 100 (independent lives assumed)
assert (E60_S, TAIL_S, COUPLE_S) == (18.3, 26, 45)
EPS_SHARE_S = round(eps_under_1500_share * 100)                        # 60% got under ₹1,500 a month ("more than half")
assert EPS_SHARE_S == 60 and EPS95["pensioners"] == 8.15 * M
# VI: levers and lessons
CUT_S = (round(BENGEN_CUT["cut"] * 100), round(BENGEN_CUT["more_by_1949"] * 100))   # 5% cut -> 20% more wealth by 1949
FLEX_MAX_S = MSTAR_2025["flexible_max"]                               # 5.7% (Dec 2025)
OTHER_INCOME_S = (lakh_s(1 * LAKH), lakh_s(OTHER_INCOME_CUT_IN[0.04]), usd(10_000), usd(OTHER_INCOME_CUT_US))
assert CUT_S == (5, 20) and FLEX_MAX_S == 5.7 and OTHER_INCOME_S == ("₹1 LAKH", "₹25 LAKH", "$10,000", "$250,000")
LESSONS = ["KNOW YOUR YEARLY SPENDING", "25× IS A STARTING ESTIMATE, NOT A PROMISE",
           "CHECK THE ASSUMPTIONS: YEARS, INFLATION, FEES", "IN INDIA: HIGHER INFLATION, A LONG TAIL",
           "START EARLY · REVIEW EVERY YEAR"]               # drafts: stage 4 re-words any that repeat 3+ spoken words
LIMITS = ["PAST US DATA", "THE FUTURE IS UNKNOWN", "TAXES, FEES AND HEALTH COSTS VARY", "GENERAL EDUCATION, NOT ADVICE"]

# ------------------------------------------------------------------------- the J plates (chapter titles) and U plates (payoffs)
CHAPTERS = {1: ("I", "WHERE 4% CAME FROM", "BENGEN 1994 · TRINITY 1998"),
            2: ("II", "THE 25× SHORTCUT", "AND ITS HIDDEN ASSUMPTION"),
            3: ("III", "THE ORDER OF RETURNS", "SAME RETURNS, OPPOSITE ORDER"),
            4: ("IV", "WHAT RESEARCHERS SAY NOW", "ESTIMATES, DATED"),
            5: ("V", "INDIA", "INFLATION, TIME, PENSIONS"),
            6: ("VI", "THE LEVERS AND THE LESSON", "WHAT MATTERS MORE THAN THE NUMBER")}
PAYOFF = {1: ("STOP I · WHERE 4% CAME FROM", "BENGEN: NO PAST START RAN OUT BEFORE 33 YEARS", "A RULE FROM US HISTORY"),
          2: ("STOP II · THE 25× SHORTCUT", "AT RETURNS = INFLATION, 25× LASTS 25 YEARS", "GROWTH STRETCHES IT"),
          3: ("STOP III · THE ORDER OF RETURNS", "SAME 30 RETURNS: EMPTY IN YEAR 23, OR ≈ $1.8M", "EARLY YEARS MATTER MOST"),
          4: ("STOP IV · WHAT RESEARCHERS SAY NOW", "MORNINGSTAR: 3.3% TO 4.1% IN SIX REPORTS", "AN ESTIMATE, NOT A LAW"),
          5: ("STOP V · INDIA", "HIGHER INFLATION · A LONG TAIL · SMALL PENSIONS", "STUDIES: 3–3.5%"),
          6: ("STOP VI · THE LEVERS", "FLEXIBILITY · OTHER INCOME · GUARANTEED INCOME", "KNOW YOUR SPENDING")}
LEGEND = ("HOW MUCH MONEY DO YOU NEED TO RETIRE?", UNIT_S + " · " + UNIT_IN + " · " + UNIT_US,
          NOT_ADVICE + " · " + PAST_RESULTS)
assert all(len(v[0]) <= 4 for v in CHAPTERS.values())


# >>> STAGE-2 BLOCK BEGIN (insert_block37_s2.py)
# =====================================================================================================================
# ============================== THE STAGE-2 BLOCK (30 Dec 2026): chapters II-III (lines 26-58) =======================
# =====================================================================================================================
# Every on-screen string of chapters II and III that stage 1's FILM BLOCK does not already hold, each computed from the
# MODEL BLOCK / FILM BLOCK above and asserted. No new research: every figure is the research file's (or arithmetic on it).
# Names start with S2_ (chapter II) or S3_ (chapter III). Rule 5: none of these strings repeats 3+ consecutive words of
# the line spoken while it is on screen (checked with rule437.py; the RECREATION quote S3_FALLACY_Q is the exception).

# ------------------------------------------------------------------------- II-A (26-28): turn the rate over, three racks
S2_HEAD_A = "FROM A RATE TO A MULTIPLE"
S2_NOTE_A = "COMPUTED · MULTIPLE = 1 ÷ STARTING RATE"
S2_UNIT_ALT = "1 GLASS = 1 YEAR'S SPENDING"                 # F.UNIT_S re-worded: line 27 says "year of spending"
S2_FRAC = ("4", "100")                                     # the brass weight's face: 4 over 100 (= 4%)
assert int(S2_FRAC[0]) / int(S2_FRAC[1]) == BENGEN_RATE == RATES[0]
S2_RATE_EQ = "4% = 4 ÷ 100"
S2_FLIP_EQ = "1 ÷ 0.04 ="                                  # then "25" lands on "twenty-five"
S2_FLIP_N = round(1 / BENGEN_RATE)
assert abs(1 / 0.04 - 25) < 1e-9 and S2_FLIP_N == 25 == MULT[0.04] == GLASSES_A
S2_ROWS = [("4%", "25×"), ("3.5%", "≈ " + "{:.1f}".format(MULT[0.035]) + "×"), ("3%", ("33", "⅓×"))]   # 33⅓ via frac_text
S2_ROW_N = [MULT[0.04], MULT[0.035], MULT[0.03]]           # 25 / 28.57 / 33.33 glasses on ONE scale
assert S2_ROWS[1][1] == "≈ 28.6×" and abs(S2_ROW_N[2] - 100 / 3) < 1e-9 and MULT_S[0.035] == "28.6×"
assert round(MULT[0.035]) == 29 and round(MULT[0.03]) == 33                     # "about twenty-nine / thirty-three"

# ------------------------------------------------------------------------- II-B (29-32): the hidden assumption
S2_HEAD_B = "HOW LONG 25 GLASSES LAST"
S2_HIDDEN = "THE HIDDEN ASSUMPTION"                         # the card turned over on "assumption"
S2_HIDDEN_SUB = ("RETURNS = INFLATION", "NO REAL GROWTH · NO TAX OR FEES")
S2_NOTE_B = ILLUSTRATION + " · " + UNIT_S
S2_EACH = ("ONE GLASS = 1/25 OF THE POT AT THE START", "VALUED AT TODAY'S PRICES")
assert abs(1 / GLASSES_A - BENGEN_RATE) < 1e-12                                   # one glass = 1/25 = 4% of the pot
S2_YEARS = int(round(ZERO_REAL_YEARS))                      # 25: returns = inflation -> exactly 25 years
assert S2_YEARS == 25 and abs(ZERO_REAL_YEARS - 25) < 1e-6 and HORIZON == 30
S2_YEARS_S = "YEARS"
S2_NOT30 = "NOT 30"
S2_SLOTS_S = "YEARS 26–30: NOTHING LEFT"
S2_RULER = {0: "1", 4: "5", 9: "10", 14: "15", 19: "20", 24: "25", 29: "30"}      # year labels under notches 1..30
S2_RULER_HEAD = "YEAR"

# ------------------------------------------------------------------------- II-C (33-36): growth stretches it
S2_HEAD_C = "WHAT GROWTH ADDS"
S2_NOTE_C = "ILLUSTRATION · STEADY RETURNS, COMPUTED · " + UNIT_S       # never "steady returns one" (line 35)
S2_GLASSES_25 = "THE 25 GLASSES"
S2_GROWTH = "+ GROWTH ON THE MONEY STILL IN THE POT"
S2_REAL_S = "≈ " + REAL_NEEDED_S                            # ≈ +1.3% A YEAR ABOVE INFLATION
assert S2_REAL_S == "≈ +1.3% A YEAR ABOVE INFLATION"
assert abs(annuity_due_factor(REAL_NEEDED[0.04], HORIZON) - GLASSES_A) < 1e-6    # at +1.31% real, 25 glasses pay 30 years
S2_US_HEAD = "$ EXAMPLE · $1M · $40,000 + 3% A YEAR (3% INFLATION ASSUMED)"
assert POT_US[0.04] == 1_000_000 and SPEND_US == 40_000 and INFL_US == 0.03
S2_TUBE_LAB = ("1 POINT ABOVE", "2 POINTS ABOVE")           # steady returns 4% / 5% with 3% inflation
assert abs(RETURNS_GRID_US[0] - INFL_US - 0.01) < 1e-12
assert abs(RETURNS_GRID_US[1] - INFL_US - 0.02) < 1e-12
S2_TUBE_FIG = ("≈ {:.1f} YEARS".format(US_1PT), "≈ {:.1f} YEARS".format(US_2PT))
assert S2_TUBE_FIG == ("≈ 28.5 YEARS", "≈ 33.6 YEARS")
S2_AXIS = [0, 5, 10, 15, 20, 25, 30, 35]
S2_AXIS_HEAD = "YEARS"

# ------------------------------------------------------------------------- II-D (37-38): capital, not just growth
S2_HEAD_D = "CAPITAL, NOT JUST GROWTH"
S2_NOTE_D = "ILLUSTRATION · STEADY RETURNS · COMPUTED · " + UNIT_S
S2_GROWTH_GL = HORIZON - S2_YEARS                           # 5 glasses' worth come from growth (30 - 25)
assert S2_GROWTH_GL == 5
S2_TOP_FIG = "THE 4% RULE"
S2_TOP_SUB = "· 25 + 5 FROM GROWTH"
S2_EMPTY_FIG = "EMPTIED TO ZERO"
S2_EMPTY_SUB = "THE CAPITAL GOES, NOT ONLY THE GAINS"
S2_FROM_GROWTH = "FROM GROWTH"
S2_BOT_FIG = "3% START"
S2_BOT_N = ("33", "⅓")                                      # 33⅓ glasses (frac_text)
S2_BOT_SUB = "GLASSES"
S2_LOST_GL = GLASSES_B - HORIZON                            # 3⅓ glasses' worth eaten by a real return of -0.71%
assert abs(S2_LOST_GL - 10 / 3) < 1e-9
assert abs(annuity_due_factor(REAL_NEEDED[0.03], HORIZON) - GLASSES_B) < 1e-6    # 33⅓ glasses pay 30 years at -0.71% real
S2_REAL3_S = "≈ " + REAL_3_S.replace("-", "−") + " REAL A YEAR"                  # ≈ −0.7% REAL A YEAR
assert S2_REAL3_S == "≈ −0.7% REAL A YEAR"
S2_STILL30 = "STILL 30 YEARS"
S2_MARK30 = "30 YEARS"

# ------------------------------------------------------------------------- II-E / F (39-40): uneven years; order vs average
S2_HEAD_E = "REAL YEARS ARE UNEVEN"
S2_NOTE_E = "YEARLY RETURNS · ILLUSTRATION · NOT DATA"
S2_STEADY_S = "THE STEADY ASSUMPTION"
S2_UNEVEN = [0.55, -0.35, 0.95, 0.15, -0.75, 1.0, 0.4, -0.2, 0.8, -0.55, 0.3, 0.7]   # a SHAPE only (no figures shown)
S2_STEADY = 0.30                                            # the steady bar height in the same shape units
assert abs(sum(S2_UNEVEN) / len(S2_UNEVEN) - 0.25) < 0.01   # the uneven shape averages about the steady line
S2_HEAD_F = "SAME CARDS, ANOTHER ORDER"
S2_ROW_LAB = ("ONE ORDER", "REVERSED")
S2_ORDER_S = "ORDER > AVERAGE"
S2_AVG_S = "AVERAGE: UNCHANGED"
NEXT_III = ("NEXT: III", "ORDER OF RETURNS")               # not "the order of": line 40 says it

# ------------------------------------------------------------------------- III-A (41-44): two retirees, the same 30 cards
S3_HEAD_A = "TWO RETIREES"
S3_NOTE = "ILLUSTRATION · SAME 30 RETURNS IN OPPOSITE ORDER · NOT REAL DATA"
S3_WHO = ("RETIREE", "A", "B")
S3_POT_S = "$1M EACH = 25 GLASSES OF $40,000"
assert 25 * SPEND_US == 1 * M == POT_US[0.04]
S3_SPEND = ("$40,000 IN YEAR 1", "THEN +3% A YEAR")
S3_SPEND_W = [usd(YEARLY_NEED_US[k]) for k in range(3)]   # $40,000 / $41,200 / $42,436 (the glasses grow)
assert S3_SPEND_W == ["$40,000", "$41,200", "$42,436"]
S3_STEP = "+3%"
S3_AVG_S = "AVERAGE: {:.0f}% A YEAR".format(seq_avg * 100)
assert S3_AVG_S == "AVERAGE: 6% A YEAR"
S3_RET = list(SEQ_BAD_FIRST)                                # A's order (B's is reversed)
S3_RET_S = list(SEQ_RETURNS_S)                              # −20% −10% −6% +8% ...
S3_RUN_S = "+8% × 27"
assert S3_RET[3:] == [0.08] * 27 and S3_RUN_S == SEQ_RETURNS_S[3] + " × " + str(len(SEQ_BAD_FIRST) - 3)
S3_SWAP_S = "B: THE SAME CARDS, END FOR END"

# ------------------------------------------------------------------------- III-B / C (45-49): A's run, B's run
S3_HEAD_B = "RETIREE A: THE LOSSES COME FIRST"
S3_HEAD_C = "RETIREE B: THE LOSSES COME LAST"
S3_GLASS_S = "1 GLASS = $40,000"
S3_POT_A = [r["end"] / SPEND_US for r in SEQ_A]             # A's pot in $40,000 glasses after each year (0 in year 23)
S3_POT_B = [r["end"] / SPEND_US for r in SEQ_B]             # B's: 25.9 ... 75.1 (year 27) ... 45.8 (year 30)
assert len(S3_POT_A) == SEQ_A_EMPTY_YEAR == 23 and S3_POT_A[-1] == 0 and len(S3_POT_B) == 30
assert round(S3_POT_A[0], 1) == 19.2 and round(max(S3_POT_B), 1) == 75.1 and round(S3_POT_B[-1], 1) == 45.8
S3_A_YEAR = str(SEQ_A_EMPTY_YEAR)                           # "23"
S3_A_YEAR_S = ("YEAR", "THE POT IS EMPTY")
S3_WITHDRAW_S = "WITHDRAWALS: $40,000, THEN +3% A YEAR"
S3_SWAP_HINT = "SAME 30 CARDS · B GETS THEM END FOR END"
S3_A_SHORT = "A: EMPTY IN YEAR {}".format(SEQ_A_EMPTY_YEAR)
S3_B_END = SEQ_B_END_S                                      # ≈ $1.8 MILLION
S3_B_GL = round(seq_b_end / SPEND_US)                       # ≈ 46 glasses of $40,000
assert S3_B_GL == 46
S3_B_GL_S = "≈ {} GLASSES OF $40,000".format(S3_B_GL)
S3_SAME = ("RETURNS: SAME", "AVERAGE: SAME", "ORDER: REVERSED")   # three cards (one string would type line 49)

# ------------------------------------------------------------------------- III-D (50-51): selling low; Bengen's warning
S3_HEAD_D = "WHY THE ORDER MATTERS"
S3_NOTE_D = "ILLUSTRATION · A 20% FALL IN YEAR 1, THEN A RECOVERY"
S3_FALL = SEQ_BAD_FIRST[0]                                  # -20%: each glass is worth 0.8
S3_SELL_GL = 1 / (1 + S3_FALL)                              # 1.25 glasses sold to raise one year's spending
assert abs(S3_SELL_GL - 1.25) < 1e-12
S3_PRICES_DOWN = "PRICES −20%"
S3_SOLD_S = ("1¼ GLASSES SOLD", "FOR ONE YEAR'S SPENDING")
S3_MEASURE_S = "ONE YEAR'S SPENDING"
S3_RECOVER_S = ("PRICES RECOVER", "THE SOLD SAND MISSES IT")
S3_FALLACY_Q = BENGEN_Q["fallacy"]                          # exact, on a RECREATION page
S3_FALLACY_HEAD = "W. BENGEN · OCT 1994"
S3_FALLACY_FOOT = "RECREATION · HIS WORDS"

# ------------------------------------------------------------------------- III-E (52-54): Morningstar's simulations (3 Dec 2025)
S3_HEAD_E = "MORNINGSTAR · DEC 2025 · SIMULATIONS"
S3_NOTE_E = SRC_MSTAR[2025].replace("MORNINGSTAR · ", "") + " · A RESEARCH SOURCE"   # PUBLISHED 3 DEC 2025 ("FOR 2026")
MSTAR_TRIALS, MSTAR_SUCCESS_MIN = 1000, 900                 # research file [MSTAR-2025]: "Monte Carlo, 1,000 trials,
assert MSTAR_SUCCESS_MIN / MSTAR_TRIALS == 0.90             #  success = at least 900 end positive" (the 90% base case)
S3_TRIALS_S = ("1,000 SIMULATED TRIALS", "PASS = AT LEAST 900 END WITH MONEY LEFT")
S3_FAILED_HEAD = "THE TRIALS THAT RAN OUT:"
S3_FAIL_FIG = SEQ_FAIL_S.upper()                            # NEARLY 70%  (as facts.py words it)
S3_FAIL_SUB = "INVESTMENTS DOWN BY YEAR 5"
S3_GOOD_HEAD = "GAINS IN THE FIRST 5 YEARS:"
S3_GOOD_FIG = SEQ_GOOD5_S.replace("only ", "").replace("a ", "").replace(" chance", "").upper()   # ABOUT 4%
S3_GOOD_SUB = "LATER RAN OUT"
assert S3_FAIL_FIG == "NEARLY 70%" and S3_GOOD_FIG == "ABOUT 4%"
S3_FAIL_FILL, S3_GOOD_FILL = 0.68, 0.04                     # the share tubes' fill (a picture: "nearly 70%", "about 4%")

# ------------------------------------------------------------------------- III-F (55-58): inflation early; 1966; loop A answered
S3_HEAD_F = "WHEN PRICES JUMP EARLY"
S3_THERMO_S = "PRICES"
S3_THERMO_TICKS = {10: "+10%", 20: "+20%", 30: "+30%"}      # the thermometer's scale (not facts)
S3_1966 = str(BENGEN_WORST_START)                           # "1966" (Bengen's worst start, Oct 1994)
S3_1966_SUB = "BENGEN'S HARDEST START"
S3_INFL_FIG = SEQ_1966_S.upper().replace("25%", "+25%")     # MORE THAN +25%
S3_INFL_SUB = "IN THE FIRST 5 YEARS"
S3_INFL_SRC = "MORNINGSTAR · DEC 2025 (THE 1966 RETIREE)"
assert S3_INFL_FIG == "MORE THAN +25%" and MSTAR_2025["y1966"]["infl_5y"] == "more than 25%"
S3_EVENSO = ("EVEN SO: 4% LASTED", "33 YEARS")
S3_EVENSO_FIG = str(BENGEN_SHORTEST_50_50)
S3_EVENSO_SRC = "BENGEN · OCT 1994"
assert BENGEN_SHORTEST_50_50 == 33 and BENGEN_RATE == 0.04
S3_GOAL_S = "30 YRS"                                      # as 1E wrote it
S3_LOOP_A = ("QUESTION A", "WHICH START YEARS NEARLY FAILED?", "ANSWERED: STARTS LIKE 1966")
assert LOOPS[0][0] == "A"
NEXT_IV = ("NEXT: IV", "ESTIMATES, DATED")                  # not "what researchers say": line 58 asks it
assert NEXT_IV[1] == CHAPTERS[4][2]
# <<< STAGE-2 BLOCK END


# >>> STAGE-3 BLOCK BEGIN (insert_block37_s3.py)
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
# <<< STAGE-3 BLOCK END


# >>> STAGE-4 BLOCK BEGIN (insert_block37_s4.py)
# =====================================================================================================================
# ============================== THE STAGE-4 BLOCK (30 Dec 2026): chapter VI (lines 87-107), the finale (108-110) ======
# =====================================================================================================================
# Every on-screen string of chapter VI and the finale that the blocks above do not already hold, each computed from the
# MODEL BLOCK / FILM BLOCK / STAGE-2-3 BLOCKS above and asserted. No new research. Names start with S6_ (chapter VI) or
# END_ (the finale); PAYOFF_OVERRIDE softens stage 1's U5 wording and sets U6.

# ------------------------------------------------------------------------- U5: neutral wording for the EPS-95 fact
assert EPS_SHARE_S > 50                                     # "most" = more than half (60% of 8.15 million, 31 Mar 2025)
PAYOFF_OVERRIDE = {5: ("STOP V · INDIA", "HIGHER INFLATION · A LONG TAIL · EPS-95: MOST UNDER {}".format(inr(1500)),
                       "STUDIES: 3–3.5%")}
assert PAYOFF_OVERRIDE[5][1] == "HIGHER INFLATION · A LONG TAIL · EPS-95: MOST UNDER ₹1,500"   # (a month: 5E says so)
assert PAYOFF_OVERRIDE[5][2] == PAYOFF[5][2]

# ------------------------------------------------------------------------- VI-A (87-92): three levers; loop C; flexibility
S6_HEAD_A = "THREE LEVERS"
S6_NOTE_A = "1 FLEXIBILITY · 2 OTHER INCOME · 3 GUARANTEED INCOME"      # the three levers (their sources sit with them)
S6_LOOP_C = ("QUESTION C", LOOPS[2][1], LOOPS[2][2], "ANSWERED: LEVERS 1, 2 AND 3")     # 1B's question C, answered here
S6_LEVER = {1: ("LEVER 1", "FLEXIBILITY"), 2: ("LEVER 2", "OTHER INCOME"), 3: ("LEVER 3", "GUARANTEED INCOME")}
assert [v[1] for v in S6_LEVER.values()] == PAYOFF[6][1].split(" · ")           # the U6 payoff names the same three
# Bengen 1994: the 1929 retiree who cut his 1930 withdrawal by 5% had 20% more wealth by 1949 (no new figure: CUT_S)
S6_BEN_HEAD = "BENGEN · OCT 1994 · {} RETIREE".format(BENGEN_CUT["year"] - 1)
assert S6_BEN_HEAD == "BENGEN · OCT 1994 · 1929 RETIREE"
S6_CUT = "A {}% CUT IN {}".format(CUT_S[0], BENGEN_CUT["year"])
S6_MORE = "{}% MORE WEALTH BY {}".format(CUT_S[1], BENGEN_CUT["year"] + 19)
assert (S6_CUT, S6_MORE) == ("A 5% CUT IN 1930", "20% MORE WEALTH BY 1949") and BENGEN_1929["start"] == 500_000
S6_BEN_TUBES = ("NO CUT", "{}% CUT".format(CUT_S[0]))
S6_BEN_SCALE = "WEALTH IN 1949 · NO CUT = 100"                  # the tubes: 100 and 100 x (1 + 20%) = 120 (a picture)
S6_BEN_VALS = (100.0, 100.0 * (1 + BENGEN_CUT["more_by_1949"]))
assert abs(S6_BEN_VALS[1] - 120.0) < 1e-9
# Morningstar, published 3 Dec 2025: 3.9% for steady inflation-adjusted spending; flexible methods up to 5.7%
S6_MS_HEAD = "MORNINGSTAR · PUBLISHED DEC 2025"
S6_MS_ROWS = (("STEADY, INFLATION-ADJUSTED:", "{:.1f}%".format(MSTAR[2025]["rate"])),
              ("FLEXIBLE METHODS: UP TO", "{:.1f}%".format(FLEX_MAX_S)))
assert S6_MS_ROWS[0][1] == "3.9%" and S6_MS_ROWS[1][1] == "5.7%" and MSTAR[2025]["published"] == "3 Dec 2025"
S6_MS_VALS = (MSTAR[2025]["rate"], FLEX_MAX_S)
S6_MS_SCALE = {0: "0", 2: "2%", 4: "4%", 6: "6%"}                # the tubes' scale: 0-6% (never from 3%)
S6_TRADE = ("TRADE-OFF:", "YEARLY SPENDING MOVES")              # not "the trade-off: spending that ..." (line 91)
S6_TRADE_NOTE = ILLUSTRATION + " · NOT DATA"
S6_SPEND_Q = BENGEN_Q["spending"]                               # exact, on a RECREATION page (from "it does not depend")
assert S6_SPEND_Q.startswith("it does not depend") and S6_SPEND_Q.endswith("his spending.")
S6_SPEND_HEAD = "W. BENGEN · OCT 1994"
S6_SPEND_FOOT = "RECREATION · HIS WORDS"

# ------------------------------------------------------------------------- VI-B (93-95): other income (COMPUTED at 4%)
S6_NOTE_B = "COMPUTED AT A 4% START · " + S2_UNIT_ALT + " · " + "$ AND ₹ ARE SEPARATE EXAMPLES"
S6_ROW_IN = "₹ EXAMPLE · 25 GLASSES OF {} = {}".format(lakh_s(SPEND_IN), ROW_A_SUM)
S6_ROW_US = "$ EXAMPLE · 25 GLASSES OF {} = {}".format(usd(SPEND_US), ROW_A_USD)
assert S6_ROW_IN == "₹ EXAMPLE · 25 GLASSES OF ₹6 LAKH = ₹1.5 CRORE" and S6_ROW_US == "$ EXAMPLE · 25 GLASSES OF $40,000 = $1,000,000"
S6_INC_IN = ("+ {} / YEAR".format(OTHER_INCOME_S[0]), "WORK · RENT · PENSION")          # not "from work, rent" (line 94)
S6_INC_US = ("+ {} / YEAR".format(OTHER_INCOME_S[2]),)                 # not "$10,000 a year" (line 95)
S6_LESS_IN = "{} LESS POT".format(OTHER_INCOME_S[1])            # ₹25 LAKH LESS POT
S6_LESS_US = "{} LESS".format(OTHER_INCOME_S[3])                # $250,000 LESS
S6_KEEP_IN = GLASSES_A - OTHER_INCOME_CUT_IN[0.04] / SPEND_IN   # 25 - 4.17 = 20.83 glasses still needed
S6_KEEP_US = GLASSES_A - OTHER_INCOME_CUT_US / SPEND_US         # 25 - 6.25 = 18.75
S6_FEWER_IN = "≈ {:.1f} GLASSES FEWER · COMPUTED".format(GLASSES_A - S6_KEEP_IN)
S6_FEWER_US = "6¼ GLASSES FEWER · COMPUTED"
assert S6_LESS_IN == "₹25 LAKH LESS POT" and S6_LESS_US == "$250,000 LESS" and S6_FEWER_IN == "≈ 4.2 GLASSES FEWER · COMPUTED"
assert abs(GLASSES_A - S6_KEEP_US - 6.25) < 1e-9 and abs(OTHER_INCOME_CUT_IN[0.04] - 1 * LAKH * GLASSES_A) < 1e-6

# ------------------------------------------------------------------------- VI-C (96-98): guaranteed income (concepts only)
S6_KINDS = ("PENSION", "ANNUITY")
S6_CONCEPT = "CONCEPTS ONLY · NO PRODUCT, INSURER OR SCHEME SHOWN"
S6_TUBES_C = ("EACH TUBE: ONE YEAR'S SPENDING", "GOLD: THE GUARANTEED SHARE")
S6_TUBES_NOTE = ILLUSTRATION + " · PRICES +3% A YEAR (AS IN V) · NO FIGURES"
assert INFL_US == 0.03
S6_SS = ("SOCIAL SECURITY (US)", "A YEARLY COST-OF-LIVING RAISE", "MORNINGSTAR · 3 DEC 2025")
assert "cost-of-living adjustment" in LEVERS["guaranteed income"] and "3 Dec 2025" in LEVERS["guaranteed income"]
S6_EACH = "EACH LEVER: A LOWER NUMBER OR A SAFER ONE"

# ------------------------------------------------------------------------- VI-D (99-103): what to take away (rule 5: re-worded)
S6_HEAD_D = "WHAT TO TAKE AWAY"
S6_NOTE_D = "GENERAL LESSONS FROM THIS FILM · NOT PERSONAL ADVICE"
S6_LES = {1: ("ONE YEAR'S SPENDING", "× A MULTIPLE"),
          2: ("25×: A FIRST ESTIMATE", "BUILT ON US HISTORY"),
          3: ("CHECK:",),
          4: ("INDIA: HIGHER INFLATION,", "A LONG TAIL", "SAFER: START LOWER OR FLEX")}
S6_LES_TAGS = ("YEARS", "INFLATION", "FEES")
S6_LES2_SUB = "BENGEN · {} START YEARS".format(TEST_N_S)
S6_LES4_SUB = "RESEARCHERS: " + S5_RANGE                       # Raju & Saraogi, 2024 (5C)
S6_LES4_TH = S5_TH_FIG[0]                                       # ≈ 6.1% (World Bank, 2000-2024: 5A)
assert S6_LES2_SUB == "BENGEN · 51 START YEARS" and S6_LES4_SUB == "RESEARCHERS: 3–3.5%" and S6_LES4_TH == "≈ 6.1%"
# stage 1's drafts, re-worded so no card repeats 3+ consecutive spoken words
assert LESSONS[0] == "KNOW YOUR YEARLY SPENDING" and LIMITS[0] == "PAST US DATA"

# ------------------------------------------------------------------------- VI-E (104-106): start early, review yearly, the limits
S6_EARLY = ("START EARLY", "MORE YEARS TO FILL THE GLASSES", "SCHEMATIC · NO FIGURES")
S6_EARLY_ROWS = ("EARLIER START", "LATER START")
S6_REVIEW = ("REVIEW YEARLY", "SPENDING · POT · ASSUMPTIONS")
S6_LIMITS = ("THE LIMITS", "PAST DATA", "UNKNOWN FUTURE", "TAXES · FEES · HEALTH COSTS")
S6_PAST_SUB = "US HISTORY"
S6_TODAY = "TODAY"
S6_FEES_SUB = "1% FEES: {:.1f}% TO {:.1f}%".format(FEES_S[0], FEES_S[1])
S6_FEES_SRC = "MORNINGSTAR · DEC 2025"
assert S6_FEES_SUB == "1% FEES: 3.9% TO 3.4%"

# ------------------------------------------------------------------------- VI-F (107): a starting point; the honesty lines in the world
S6_START = ("A STARTING POINT,", "NOT PERSONAL ADVICE")          # not "a rule of thumb ... not advice for anyone" (line 107)
S6_ROWS_F = (ROW_A_X, ROW_B_X)                                  # 25× / 33⅓× (1A's two rows again)
S6_HONEST = (NOT_ADVICE, PAST_RESULTS)
PAYOFF_OVERRIDE[6] = PAYOFF[6]                                  # stage 1's U6 payoff, kept

# ------------------------------------------------------------------------- the finale: the closing rows under the wall
END_ROWS = (NOT_ADVICE, PAST_RESULTS)
assert " · ".join(END_ROWS) == "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · PAST RESULTS DON'T GUARANTEE FUTURE RETURNS"
# <<< STAGE-4 BLOCK END


# ======================================================================== (later stages: add your blocks ABOVE this line)
if __name__ == "__main__":
    print("L037_retirement_number facts: every assert passed.")
    print(f"hook: {ROW_A_HEAD} {ROW_A_X} = {ROW_A_SUM} / {ROW_A_USD}; {ROW_B_HEAD} {''.join(ROW_B_X)} = {ROW_B_SUM}; gap {GAP_S}")
    print(f"1C: {TEST_N_S} start years {YEARS_FIRST}-{YEARS_LAST}; 1D: {RULE_W_S}; 1E: cap {RES_AT_CAP}, mid {RES_MID}, short {RES_SHORT} ({RES_WORST})")
    print(f"1F: {TRIN_VALUES}")
    print(f"II: {MULT_S} zero-real {ZERO_REAL_YEARS:.1f}y, {REAL_NEEDED_S}, 3%: {REAL_3_S}; US 1pt {US_1PT:.1f}y 2pt {US_2PT:.1f}y")
    print(f"III: A empty year {SEQ_A_EMPTY_YEAR}, B {SEQ_B_END_S}; IV: {MSTAR_RATES}; V: {INFL_IN_S} vs {INFL_US_S}, {BILL_IN_Y30_S}, {BILL_US_Y30_S}, {WORKED_4}, {WORKED_3}, {SWR_X_S}")
    for n, c in CHAPTERS.items():
        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))
