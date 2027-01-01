# L045_car_true_cost - sources (researched 1 Jan 2027, UTC)

Fact base: `pipeline/specs/L045_car_true_cost_research.py`. Run it to print every key number; all asserts pass.

- READ = opened and read in full today.
- READ* = read through a page tool that returns quotes and summaries. This was used for bls.gov, data.bls.gov, eia.gov and
  Wikimedia Commons, because those sites refuse direct downloads from this machine.
- SECOND = seen only second-hand, in a news report or a search snippet.
- COMPUTED figures are in the `.py` file with their asserts.

**Key finding:** AAA's 2026 "Your Driving Costs" (released 15 Sep 2026) puts the full cost of owning and running an average new car at
$12,863 a year, or $1,071.92 a month. That assumes 5 years and 75,000 miles, with 15,000 miles a year. The average new-car loan payment
is $773 a month (Experian, Q3 2026, released 3 Dec 2026). So "about $1,000 a month" understates the figure; "$1,072" or "over $1,000"
is true. The largest part is depreciation, at $4,422 a year (34%).

The average transaction price was $51,091 in November 2026 (Kelley Blue Book, released 9 Dec 2026). That is up 31% in dollars since
December 2019, but level once CPI inflation is taken out. Transportation is 16.5% of average household spending (BLS, 2025, released
29 Oct 2026).

## Primary and reputable sources (READ)

1. **AAA, "AAA: New Vehicle Ownership Costs Hit $12,863 Annually", 15 Sep 2026.**
   https://newsroom.aaa.com/2026/09/aaa-new-vehicle-ownership-costs-hit-12863-annually/
   Read through the site's own JSON feed.
   - Taken: $12,863 a year, $1,071.92 a month, and depreciation of $4,422 a year.
   - The sales-weighted MSRP is $39,376. Gas was $4.152 a gallon, up 31.8%, and home charging 18.0 cents a kWh, up 7.8%.
   - The 2025 figure was $11,577. AAA says it is "not directly comparable".
   - EV / hybrid takeaways: EV charging costs 66-70% less than gas, and an EV medium sedan costs 29.1% ($3,080) more a year than a gas one.
   - A half-ton pickup costs $1.10 a mile, 48 cents more than a small sedan, or $7,191 a year.
   - Method: five years, 75,000 miles, 7 categories, 34 models.
   - AAA's caveats: "Actual driving costs vary..." and "should not be directly compared".
   - Cross-check, same text: AAA Mountain West Group's release of the same date,
     https://mwg.aaa.com/news/press-release/september-15-2026
2. **AAA, Your Driving Costs 2026 fact sheet.**
   https://newsroom.aaa.com/wp-content/uploads/2026/09/AAA_YDC-Fact-Sheet_2026.pdf
   - Per mile: $1.10 at 10,000 miles a year, 86 cents at 15,000, and 74 cents at 20,000.
   - Each part with AAA's own definition:
     - depreciation is the purchase price minus the trade-in value after 5 years and 75,000 miles;
     - finance assumes a 5-year loan, 15% down, at the national average rate, including taxes and first-year fees;
     - fuel is 17.3 cents a mile at $4.152 a gallon;
     - insurance is $2,098 for full coverage, a driver under 65 with more than 6 years of driving, no accidents, in a suburb or city;
     - licence, registration and taxes are $802;
     - maintenance, repair and tires are 11.7 cents a mile, including an extended warranty and one set of tires.
   - Costs by category in cents a mile. Data come from several sources, including a data firm that is not named on screen.
3. **AAA, Your Driving Costs 2026 brochure (PDF created 9 Sep 2026).**
   https://newsroom.aaa.com/wp-content/uploads/2026/09/8-YDC-Brochure_2026-1.pdf
   - Taken: the full table for 7 categories and the weighted average. Fuel is 17.32 cents a mile and maintenance 11.73.
   - Yearly totals: ownership $8,506, and $10,992 / $12,863 / $14,799 at 10,000 / 15,000 / 20,000 miles. Per day: $30.12 / $35.24 / $40.54.
   - The EV / gas / hybrid comparison in 4 categories. For example, medium sedans cost $13,662 (EV), $10,582 (gas) and $10,204 (hybrid)
     a year, with fuel at $712.50 / $2,215 / $1,436.
4. **AAA, Your Driving Costs 2025 fact sheet.**
   https://newsroom.aaa.com/wp-content/uploads/2025/09/UPDATE-AAA-Fact-Sheet-Your-Driving-Cost-9.2025-1.pdf
   - Context only (not comparable): $11,577 across 9 categories, with gas at $3.151 and insurance at $1,694.
5. **Cox Automotive / Kelley Blue Book, November 2026 ATP report, 9 Dec 2026.**
   https://www.coxautoinc.com/insights-hub/nov-2026-atp-report/
   - The ATP was $51,091, October was revised to $51,108, and the year-on-year change was +1.9%.
   - Record MSRP of $53,167. The average incentive was $3,464, or 6.8% of the ATP.
   - Segment ATPs: compact car $28,066, subcompact SUV $31,275, compact SUV $37,723, mid-size SUV $50,223 and full-size pickup $67,702.
     The EV ATP was $57,096.
   - A Cox analyst's quote about keeping a current vehicle longer.
   - Data tables PDF (created 8 Dec 2026):
     https://www.coxautoinc.com/wp-content/uploads/2026/12/November-2026-Kelley-Blue-Book-Average-Transaction-Price-tables.pdf
     It gives November 2025 as $50,149 (revised), with the note "do not include applied consumer incentives".
6. **Kelley Blue Book, 3 Jan 2020 release.**
   https://mediaroom.kbb.com/2020-01-03-Average-New-Vehicle-Prices-Up-Nearly-2-Year-Over-Year-in-December-2019-According-to-Kelley-Blue-Book
   - The ATP for December 2019 was $38,948, as first published.
7. **Kelley Blue Book, 11 Jan 2022 release.**
   https://mediaroom.kbb.com/2022-01-11-Strong-Luxury-Vehicle-Sales-in-December-2021-Drive-Average-New-Vehicle-Prices-Further-into-Record-Territory,-According-to-Kelley-Blue-Book
   - The ATP for December 2021 was $47,077, a record then, as first published.
8. **Cox Automotive, used-vehicle inventory November 2026, 11 Dec 2026.**
   https://www.coxautoinc.com/insights/used-vehicle-inventory-november-2026/
   - The average used listing (asking) price was $26,955, up 4.2% on a year earlier. October was revised to $27,107.
9. **Kelley Blue Book, "Car Depreciation" page (undated; read 1 Jan 2027).**
   https://www.kbb.com/car-depreciation/
   - Value left after years 1-5: 84 / 72 / 61 / 52 / 45%.
   - Its text says "about 30% over the first 2 years", "8-12% each year after that" and "about 55%" within five years.
   - Its FAQ says "about 20% or more" in year 1 and "about 60%" in five years.
   - This is the same table the 068/111 Short used.
10. **iSeeCars, "The Top 25 Cars That Hold Their Value Best - and the 25 Worst", March 2026 (date from TFL, 24 Mar 2026).**
    https://www.iseecars.com/cars-that-hold-their-value-study
    - Average 5-year depreciation was 41.8% in 2026, against 45.6% in 2025, 38.8% in 2023 and 49.6% in 2019.
    - By segment: hybrids 35.4%, EVs 57.2%, SUVs 44.9% and trucks 34.2%. The average loss was $16,571, and models ranged from 9.6% to 63.1%.
    - Method: 950,000+ five-year-old cars sold from March 2025 to February 2026. Asking prices were compared with MSRP adjusted for
      inflation.
    - Model rankings are left out.
11. **Experian, State of the Automotive Finance Market Q3 2026 (PDF created 30 Nov 2026).**
    https://www.experian.com/content/dam/noindex/na/us/automotive/finance-trends/2026/experian-safm-q3-2026.pdf
    Chart values were read from the rendered slides (33, 34, 39 and 48).
    - New loans: $43,898 average at 6.36%, over 69.26 months, with a $773 payment.
    - Used loans: $28,358 at 11.16%, over 68.02 months, with a $551 payment. Q3 2024 and 2025 figures are also given.
    - Average payments for Q3 2016-2026; for new cars, $553 in 2019 and $617 in 2021. Experian's inflation note: the 2016 payment would
      be $698 today.
    - 19.08% of new loan payments are $1,000 or more (16.17% of all new payments, leases included).
    - Term shares: 35.47% of new loans run longer than 72 months, against 29.04% in Q3 2024, and 2.67% run 85 months or more.
12. **Experian press release, 3 Dec 2026.**
    https://www.experianplc.com/newsroom/press-releases/2026/car-segment-gains-ground-in-new-vehicle-financing-in-q3-2026--ac
    - The release date of the Q3 report.
    - Loan amounts rose $1,773 (new) and $957 (used). Rates fell from 6.47% to 6.36% (new) and from 11.29% to 11.16% (used).
13. **Federal Reserve Board, G.19 Consumer Credit, released 7 Dec 2026.**
    https://www.federalreserve.gov/releases/g19/current/default.htm
    - Commercial-bank new-car rates for 60 months (2021-2025, and 7.54% in Q3 2026) and 72 months (7.17% in Q3 2026).
    - Finance companies in Q3 2026: 6.4%, 67 months, $42,734.
    - Motor-vehicle loans outstanding were $1,592.0 billion at Q3 2026.
14. **BLS Consumer Expenditure Surveys, 2021-2025 table (xlsx; the file itself was parsed).**
    https://www.bls.gov/cex/tables/calendar-year/mean/cu-all-multi-year-2021-2025.xlsx
    Figures for 2025:
    - spending was $81,905 and transportation $13,492;
    - vehicle purchases were $5,023 (new $2,345, used $2,632);
    - gasoline and other fuels were $2,503;
    - other vehicle expenses were $4,765: finance $474, repairs $1,241, rentals, leases and licences $898, and insurance $2,153;
    - public transportation was $1,199;
    - pre-tax income was $110,847;
    - households had 1.9 vehicles, and 89% had at least one.
    2021-2024 are also given.
15. **US Census Bureau, "Commuting At A Glance", ACS 1-year estimates (read 1 Jan 2027).**
    https://www.census.gov/topics/employment/commuting/guidance/acs-1yr.html
    - In 2025, 69.8% of workers drove alone to work, 3.8% used public transport and 12.9% worked from home. The mean commute was 27.4
      minutes.
16. **The channel's own specs, read today** (the figures used by the related Shorts):
    - `pipeline/specs/068_car_depreciation.py` and `111_car_depreciation.json`: $51,109 (October 2026 ATP) x the KBB table gives $14,311
      over 2 years, $8,177 in year 1, year 3 $5,622 and year 5 $3,578.
    - `031_car_loan_cost.py` and `102_car_loan_cost.json`: $35,000 at an example 7%. Over 72 months that is $597 a month and $7,963 of
      interest; over 48 months it is $838 a month and $5,230 of interest. The 20/4/10 income for it is $80,459.
    - `152_negative_equity_car_loan.json`: Edmunds Q3 2026 figures of 29.1% and $7,107, rollover buyers' $952 payment, an 8.1% rate,
      $16,610 of interest, and 91.2% at 72 months or longer.

## Read through the page tool (READ*)

17. **BLS, "Consumer Expenditures--2025", USDL-26-1619, 29 Oct 2026.**
    https://www.bls.gov/news.release/cesan.nr0.htm
    - Transportation was 16.5% of spending, second to housing (33.9%). Food was 13.0%, personal insurance and pensions 12.4%, and
      healthcare 7.9%.
    - The footnote on a source change in "other vehicle expenses".
18. **BLS CPI Table 2, November 2026 (last modified 10 Dec 2026).**
    https://www.bls.gov/news.release/cpi.t02.htm
    - 12-month changes: all items +3.7%, gasoline +22.2%, new vehicles +0.8%, used cars and trucks -4.9%, maintenance and repair +6.5%.
      No figure is printed for insurance.
19. **BLS CPI-U all items index (NSA, 1982-84=100).**
    https://data.bls.gov/timeseries/CUUR0000SA0
    - December 2019: 256.974. December 2021: 278.802. November 2025: 324.122. November 2026: 336.040.
20. **EIA, U.S. regular gasoline retail prices, monthly history and annual table (release 29 Dec 2026).**
    - https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=EMM_EPMR_PTE_NUS_DPG&f=M
    - https://www.eia.gov/dnav/pet/pet_pri_gnd_dcus_nus_a.htm
    - Monthly figures for 2019, 2021, 2025 and 2026: $3.820 in November 2026, $4.479 in May 2026 and $3.375 in December 2026 (partial).
    - Annual figures for 2020-2025, with 2025 at $3.097.
    - COMPUTED: June 2025 - May 2026 averaged $3.29, which is lower than AAA's stated $4.152 (see CARE in the `.py` file).
21. **Wikimedia Commons file pages** (the photo leads; licences in PHOTOS in the `.py` file):
    - File:Trafficjam.jpg (public domain, US Census Bureau)
    - File:Unleaded_gasoline_pump.jpg (CC BY-SA 3.0)
    - File:Gas_Station_Pump_Five_Octane_Ratings.jpg (CC BY-SA 2.5)
    - File:Lono_Avenue_Value_Center_Used_Car_Lot.JPG (CC BY-SA 3.0)
    - File:Used_car_dealership_Summer_Ave_Memphis_TN.jpg (CC BY 3.0 / GFDL)

## Figures seen only second-hand (SECOND: label them, or leave them out)

- **Edmunds Q3 2026 auto finance (released 1 Oct 2026).** edmunds.com refuses this machine. The figures were read in:
  - Repairer Driven News, 13 Oct 2026:
    https://www.repairerdrivennews.com/2026/10/13/reports-show-record-high-vehicle-financing-trends-and-steady-sales-in-resilient-market/
  - CBT News: https://www.cbtnews.com/new-car-loans-reach-record-highs/
  - KPRC Click2Houston, 19 Oct 2026:
    https://www.click2houston.com/news/local/2026/10/19/new-car-payments-hit-record-787-a-month-as-buyers-take-on-longer-loans-report-finds/

  The figures:
  - amount financed $44,664, at 7.0%, with a $787 payment;
  - 25.5% of loans run 84 months or longer (21.8% a year earlier);
  - 21.2% of payments are $1,000 or more (19.1% a year earlier), and 6.5% for used cars;
  - lifetime interest is $9,938;
  - 69% of the $1,000+ payers chose terms of 72 months or longer;
  - a used loan averages $30,703 at 10.6%;
  - a quote from Edmunds' director of insights, as printed by Repairer Driven News.

  A 70.5-month term and a $5,554 down payment appeared only in a search snippet and are left out.
- **Edmunds negative equity, Q3 2026 (21 Oct 2026; the 152 Short's source).** Re-read in CBT News, 22 Oct 2026:
  https://www.cbtnews.com/?p=254066
  - 29.1% of trade-ins were underwater, by $7,107 on average.
  - Rollover buyers financed $57,235 (against $39,732 in Q3 2019) and pay $952 a month (against $646). Their rate is 8.1%, with
    $16,610 of interest (against $9,093), and 91.2% are at 72 months or longer.
  - Deficits of $5,000-$5,500 were typical in 2016-2019.
- **iSeeCars study date:** March 2026, from TFL's report of 24 Mar 2026:
  https://tflcar.com/2026/03/used-car-depreciation-five-years-iseecars-study/
- **KBB November 2025 ATP as first published** ($49,814, from a search snippet). The revised figure, $50,149, is READ.
- **Average full-coverage premium estimates** from comparison sites and a credit bureau's blog (2025-2026): about $2,100 to $2,900 a
  year, depending on the data. They are not named and not used on screen. AAA's $2,098 is the film's figure.
- **The "20/4/10" rule of thumb**, as described on lender and personal-finance pages (not named). Versions differ on whether the 10% is
  of the payment only or all car costs, and of gross or take-home pay.

## Refused or unreachable today

- newsroom.aaa.com refused a plain client (403). It was read through its WordPress JSON and PDFs.
- edmunds.com: 403 both directly and through the page tool.
- gmauthority.com: 403.
- bls.gov and download.bls.gov refused direct downloads (403). The BLS API gave "daily threshold reached".
- fred.stlouisfed.org: the connection dropped.
- eia.gov refused direct downloads (403).
- api.openverse.org: 429, throttled for about 19 hours.
- The commons.wikimedia.org API: 429.
- api.census.gov: timed out.
