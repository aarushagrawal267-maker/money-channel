# L043_sip_explained - sources (researched 31 Dec 2026, UTC)

Fact base: `pipeline/specs/L043_sip_explained_research.py` (run it to print every key number; all asserts pass). READ = opened and
read in full today; READ* = read through a page tool (summaries/quotes); SECOND = seen only second-hand (news report or search
snippet). COMPUTED figures are in the `.py` file with their asserts.

**Key finding:** the real ten-year SIP results were computed from the official index data, not taken from a study. NSE Indices'
own historical-data page returned the daily Nifty 50 Total Return Index from 30 Jun 1999 to 31 Dec 2026. The computed 1-year and
5-year returns match the index provider's 31 Dec 2026 factsheet exactly (-2.15% and 9.09% a year). Rs 10,000 a month for ten years:
Oct 2000 - Sep 2010 gave Rs 40.8 lakh (XIRR 23.2%); Apr 2010 - Mar 2020 gave Rs 15.2 lakh (XIRR 4.6%). Both put in Rs 12 lakh.
These are past index figures, not a fund, before costs and tax.

**Rules changed in 2026:** the SEBI (Mutual Funds) Regulations, 2026 replaced the 1996 regulations. They were notified 14 Jan 2026 and
have been in force since 1 Apr 2026. The expense caps are now a "base expense ratio" with lower slabs, and the exit-load cap is 3%
(it was 5%). The tax rates are now in the Income-tax Act, 2025 (sections 196 and 198), unchanged from 23 Jul 2024.

## Primary and reputable sources (READ)

1. **NSE Indices, Historical Data, Total Returns Index, Nifty 50** (daily closes, read 31 Dec 2026 through the page's own data request,
   one calendar year at a time).
   https://www.niftyindices.com/reports/historical-data
   Taken: 6,842 daily TRI closes, 30 Jun 1999 to 31 Dec 2026. From them (COMPUTED):
   - all 211 ten-year monthly SIP windows: none negative, median 13.5%, 5 under 8%, best 23.2%, worst 4.6%;
   - the 5, 15 and 20-year windows;
   - the 2008 and 2020 crash paths;
   - the latest decade (11.8%);
   - lump sum vs SIP over 12 months: the lump sum was ahead in 223 of 319 windows.
2. **NSE Indices, Nifty 50 factsheet dated 31 Dec 2026.**
   https://www.niftyindices.com/Factsheet/ind_nifty50.pdf
   Taken: the index description, base date and launch date. Its TRI returns (1 year -2.15%, 5 years 9.09%) were used as a check on
   the downloaded data. Company names and weights were not used.
3. **NSE Indices, "Total Returns Index" concept page.**
   https://www.niftyindices.com/resources/index-concepts/total-return-index
   Taken: what TRI means (price moves plus dividends reinvested).
4. **AMFI, "SIP Collection Reaches ₹31,965 Crore in November 2026"** (read 31 Dec 2026).
   https://www.amfiindia.com/mutual-fund
   Taken:
   - AMFI's SIP definition, and the minimums (₹500 a month; ₹250 under Chhoti SIP);
   - month-wise SIP contributions, FY 2016-17 to FY 2026-27 (e.g. Nov 2016 ₹3,884 crore; FY 2016-17 ₹43,921 crore; FY 2020-21
     ₹96,080 crore, the only fall);
   - the account table: Nov 2026 has 1,079.21 lakh outstanding, 49.62 lakh new, 50.87 lakh "discontinued/tenure completed",
     998.92 lakh contributing, and SIP AUM of ₹19,47,452 crore; also monthly figures Apr-Nov 2026 and FY 2023-24 to FY 2025-26;
   - the SEBI definition of a discontinued SIP (three failed instalments for monthly SIPs).
5. **AMFI Monthly Note, November 2026** (with Crisil Intelligence; PDF created 11 Dec 2026).
   https://www.amfiindia.com/uploads/AMFI_Monthly_Note_Nov2026_de9a67eb76.pdf
   Taken: industry AUM ₹88.89 lakh crore; SIP ₹31,965 crore (-0.6% on the month, +8.6% on the year); SIP AUM ₹19.47 lakh crore (21.9%
   of industry); 9.99 crore contributing accounts. The companion AMFI Investor Trends (Nov 2026) gives Nifty 50 TRI +13.5% in
   November 2026 (it matches our data).
6. **AMFI Monthly Report, November 2026** (PDF created 9 Dec 2026; the .xls was last saved 10 Dec 2026).
   https://portal.amfiindia.com/spages/amnov2026repo.pdf
   Taken: grand-total AUM ₹88,88,835.32 crore on 30 Nov 2026. The file timestamp supports the 10 Dec 2026 release date.
7. **AMFI investor education (Mutual Funds Sahi Hai): SIP calculator and Step-Up SIP calculator pages.**
   https://www.mutualfundssahihai.com/calculators/sip-calculator and https://www.mutualfundssahihai.com/calculators/step-up-sip-calculator
   Taken:
   - the calculator formula (start-of-month payments, annual rate ÷ 12), used for every illustration;
   - the disclaimers ("Mutual Funds do not have a fixed rate of return and it is not possible to predict the rate of return.");
   - two worked examples, used as method checks: ₹6.60 lakh, and ₹16,87,163 / ₹9,56,245.
8. **SEBI (Mutual Funds) Regulations, 2026**, last amended 10 Oct 2026; in force 1 Apr 2026.
   https://www.sebi.gov.in/legal/regulations/oct-2026/securities-and-exchange-board-of-india-mutual-funds-regulations-2026-last-amended-on-october-10-2026-_105356.html
   (PDF: https://www.sebi.gov.in/sebi_data/attachdocs/oct-2026/1792659909505.pdf)
   Taken:
   - the NAV definition (regulation 43, exact);
   - the trust, trustee, AMC and custodian roles (regulations 2(1)(bbb), 9, 12, 13);
   - exit load: capped at 3% of NAV and credited to the scheme (regulation 44);
   - the base expense ratio slabs for equity schemes (2.10% / 1.90% / 1.60% / 1.50% / 1.40% / then 0.05% lower per ₹5,000 crore /
     0.95%), and 0.90% for index funds and ETFs (regulation 66(7));
   - brokerage up to 0.06% (regulation 66(9)) and what makes up the total expense ratio (regulation 67).
9. **SEBI circular "Borrowing by Mutual Funds", 13 Mar 2026.**
   https://www.sebi.gov.in/sebi_data/attachdocs/mar-2026/1773399435433.pdf
   Taken: the regulations were notified on 14 Jan 2026 and in force from 1 Apr 2026.
10. **SEBI Master Circular for Mutual Funds as on 20 Mar 2026.**
    https://www.sebi.gov.in/legal/master-circulars/mar-2026/master-circular-for-mutual-funds_100491.html
    Taken:
    - direct plans: a separate plan for investments not routed through a distributor, with a lower expense ratio "as no distribution
      commission is paid", and a separate NAV (para 3.4);
    - fees in a direct plan may not exceed those of the regular plan (11.3.5);
    - NAV cut-off for equity schemes: the NAV of the day the money is available, with a 3:00 pm cut-off for funds; redemptions by
      3 pm get that day's NAV (paras 9.4.2-9.4.3).
11. **SEBI consultation paper on Total Expense Ratio, 18 May 2023.**
    https://www.sebi.gov.in/sebi_data/attachdocs/may-2023/1684756281533.pdf
    Taken:
    - the old (2018) equity TER slabs (2.25% ... 1.05%; index funds 1.00%) and the additional expenses then allowed;
    - the FY 2021-22 weighted-average TER of open-ended equity schemes, direct vs regular, in 8 size bands. Regular plans cost 0.87 to
      1.12 points a year more (total TER, COMPUTED from the table). SEBI's note says the difference is the distribution commission;
    - "Direct plans were mandated by SEBI from January 01, 2013".
12. **SEBI Annual Report 2025-26, Chapter 5 "Fund Management Activities"** (Aug 2026).
    https://www.sebi.gov.in/reports-and-statistics/publications/aug-2026/Chapter%2005.pdf
    Taken:
    - the regulations were notified 14 Jan 2026;
    - the exit-load cap fell from 5% to 3%, and "exit loads are generally in the range of 1 per cent to 2 per cent";
    - transaction charges and upfront commissions were discontinued;
    - SIP accounts 10.05 → 10.45 crore in 2025-26, with 7.2 crore new and 6.8 crore "discontinued or reached maturity";
    - Table 5.10: gross ₹3,49,589 crore vs net ₹1,96,957 crore inflows through SIPs, 2025-26;
    - Table 5.11: SIP folios by "folio value": 76% at ₹3,000 or less, 91% at ₹5,000 or less, 3% above ₹10,000 (COMPUTED shares);
    - unique investors 6.1 crore.
13. **SEBI Handbook of Statistics 2025-26: contents only** (17 Aug 2026).
    https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1786967914812.pdf
    Taken: only that Table 69 covers SIPs. The table itself was not found online.
14. **ICAI Direct Taxes Committee, "Income Tax Act, 2025 (as amended by the Finance Act, 2026)"**, April 2026.
    https://assets.studycafe.in/uploads/2026/04/Income-Tax-Act-2025.pdf
    Taken:
    - section 196: 20% on short-term gains from units of an equity-oriented fund (STT paid);
    - section 198: 12.5% on long-term gains above ₹1,25,000;
    - an equity-oriented fund holds at least 65% in listed Indian shares;
    - units held 12 months or less are short-term (section 2(101));
    - the mapping to the old sections 111A and 112A.
15. **PIB (Ministry of Finance), "FAQs issued by CBDT on the new capital gains tax regime", 24 Jul 2024, 9:58 PM.**
    https://www.pib.gov.in/PressReleasePage.aspx?PRID=2036604
    Taken:
    - the new rates apply to transfers on or after 23 Jul 2024;
    - the short-term rate went from 15% to 20%, and the long-term rate from 10% to 12.5%;
    - the exemption went from ₹1 lakh to ₹1.25 lakh;
    - the holding period for listed securities is one year.
16. **MoSPI CPI API** (All-India CPI, Combined, base 2012 = 100), monthly Jan 2011 - Dec 2025, all final. Read 31 Dec 2026.
    https://api.mospi.gov.in/api/cpi/getCPIIndex?base_year=2012&year=2025&state_code=99&sector_code=3&group_code=0&Format=JSON&limit=20
    Taken: real XIRR for Jan 2016 - Dec 2025 (14.5% nominal, 9.5% real) and average inflation (4.6% a year 2016-2025; 5.9% a year
    Apr 2011 - Mar 2020). All COMPUTED.
17. **FINRA, "The Benefits and Limitations of Dollar-Cost Averaging", 19 May 2026.**
    https://www.finra.org/investors/insights/dollar-cost-averaging
    Taken: the caveat that spreading money out "often produces lower returns than lump sum investing"; that it "sometimes results
    in paying a lower average price per share"; and that the lump-sum comparison does not apply to money invested "as you earn it".
18. **Morningstar, "Mind the Gap 2026"** (US funds and ETFs), 5 Aug 2026.
    https://www.morningstar.com/content/cs-assets/v3/assets/blt9415ea4cc4157833/blt852a4301adc2f5db/6a7373d51f7b5ae2da78e1e8/US_Mind_the_Gap_2026.pdf
    Taken: investors earned 8.7% a year vs the funds' 9.9% over the 10 years to Dec 2025, a gap of about 1.2 points a year (about
    12% of total return). US data only.

## Read through a page tool (READ*)

19. **Fulkerson, Jordan, Riley and Yan, "Bad Timing Does Not Cost Investors 15% of Their Funds' Returns"**, Financial Analysts
    Journal 82(3), 12 May 2026.
    https://rpc.cfainstitute.org/research/financial-analysts-journal/2026/bad-timing-does-not-cost-investors-funds-returns
    Taken: the abstract only. On Morningstar's own sample, poor timing costs "only 0.10% per year", so the size of the gap is disputed.
20. **Wikimedia Commons file and category pages** (photo leads; licences as listed in the `.py` PHOTOS block).
    - https://commons.wikimedia.org/wiki/File:National_Stock_Exchange_of_India_in_August_2006.jpg (public domain)
    - https://commons.wikimedia.org/wiki/File:National_Stock_Exchange_of_India_seen_from_a_distance.jpg (CC BY-SA 2.0)
    - https://commons.wikimedia.org/wiki/File:The_New_SEBI_building_in_BKC_(305802417).jpg (CC BY-SA 2.0)
    - https://commons.wikimedia.org/wiki/File:NSE_Building.jpg (avoid: unclear provenance)
21. **Repo files** (no web): `pipeline/specs/177_step_up_sip_10_percent.json` and `films/177_step_up_sip_10_percent/facts.py`;
    `pipeline/specs/053_crash_and_sip.py`; the `meta.json` of `films/093_rule_of_72`, `films/L022_compounding` and
    `films/L020_index_funds`; and `docs/analytics/2026-12-30.md`. Used to record which figures those films used, so this one
    avoids them.

## Figures seen only second-hand (SECOND)

- **AMFI's November 2026 release date, 10 Dec 2026.** From Upstox News, updated 10 Dec 2026, 11:59 IST: "AMFI has released mutual fund
  data for the month of November on December 10." The AMFI xls timestamp (10 Dec 2026) agrees.
  https://upstox.com/news/personal-finance/mutual-funds/amfi-november-2026-data-equity-inflows-fall-79-to-rs-6-929-crore-as-aum-rises-to-rs-88-89-lakh-crore/article-204792/
- **The "SIP stoppage ratio": 116.65% in Oct 2026 and 102.52% in Nov 2026.** From Upstox News, 14 Dec 2026. It is a media metric. Our
  own COMPUTED ratios from AMFI's READ table give the same numbers.
- **SEBI Handbook Table 69, "premature terminations" of SIPs:** 43.75 lakh (2019-20), 190.49 lakh (2023-24), 482.09 lakh
  (2024-25) and 638.78 lakh (2025-26), with a top-30 vs beyond-top-30 city split. From Upstox News, 18 Aug 2026. Not read at SEBI;
  the city split is left out.
  https://upstox.com/news/personal-finance/mutual-funds/smaller-cities-add-more-new-sip-accounts-but-see-higher-premature-terminations-sebi-data/article-198835/
- **About 1.35 crore SIP accounts around FY 2016-17.** From Value Research and Morningstar India articles from 2017-18; one is undated.
  AMFI's online account table starts in FY 2023-24.
- **The 8-digit account counts "10,79,20,646" and "9,98,92,297" (Nov 2026).** From press reports. AMFI's own figures are 1,079.21 lakh
  and 998.92 lakh (READ).
- **Tax on each SIP instalment separately (its own 12-month clock, first-in-first-out).** From broker and fund-house education pages,
  and a 2008 Business Standard explainer. Not read in the Act or a CBDT circular.
- **Budget 2026 (1 Feb 2026) made no change to equity capital-gains rates.** From Business Standard, 1 Feb 2026, read by L034 on 29 Dec
  2026. The ICAI text "as amended by the Finance Act, 2026" (READ) confirms the same rates.

## Not reachable or not used

- valueresearchonline.com (403).
- The pib.gov.in page through the page tool (403). It was read by direct download instead.
- An RBI document link (it redirects to the home page).
- The SEBI Handbook 2025-26 tables (only the contents PDF was found).
- AMFI's own press-release text for November 2026 (not posted; its figures are on the AMFI SIP page).
- BSE Sensex TRI (not tried; one index is enough).
- Fund-house "investor return vs fund return" studies for India (left out: citing one would name an AMC).
