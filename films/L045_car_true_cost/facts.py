r"""L045_car_true_cost facts: HOW MUCH DOES A NEW CAR REALLY COST? $1,072 A MONTH (16:9 long film, 1920x1080; airs Wed 17 Feb 2027,
23:30 IST = 18:00 UTC = 1 PM US Eastern). Pillar: financing_traps. Currency USD (nominal unless labelled "in November 2026
dollars"). US audience first; the voice says once that every figure is US data.

THIS FILE = (1) the research file's docstring VERBATIM (every source tag: [AAA-YDC-2026], [AAA-YDC-2026-FS], [AAA-YDC-2026-BR],
[AAA-YDC-2025], [KBB-ATP-2026-11], [KBB-ATP-2019-12], [KBB-ATP-2021-12], [COX-USED-2026-11], [KBB-DEP], [ISEECARS-2026],
[EXPERIAN-Q3-2026], [EXPERIAN-PR-2026-12-03], [FED-G19-2026-12], [BLS-CE-2025], [BLS-CPI-2026-11], [EIA-GAS], [CENSUS-ACS-2025],
[SHORTS], SECOND: [EDMUNDS-Q3-2026], [EDMUNDS-NEGEQ-Q3-2026], [INS-OTHER], [RULE-20-4-10]), then (2) THE MODEL BLOCK:
pipeline/specs/L045_car_true_cost_research.py lines 214-898 copied VERBATIM (every constant, payment(), balance_after(),
interest_in_months(), fv_monthly(), the derived values, TRUE_SCALE, every assert, SHORT_068_111, TITLE_IDEA / TITLE_ALTERNATES,
TIME_SENSITIVE, LEFT_OUT, CARE, STORY, PHOTOS). LATER STAGES NEVER CHANGE IT. Then (3) the stage-1 FILM BLOCK: the formatters, the
honesty and dated labels, the units, the J / U boards, every on-screen string of chapter I, and an assert for every figure and
rounding the VOICE says in all 92 lines, computed from the MODEL BLOCK (no new research). Later stages add their own blocks at the
END (above the "later stages" line) with insert_block45_sN.py, and never re-run assemble_facts45.py.
`python3 films/L045_car_true_cost/facts.py` re-runs every assert.

CARE (short form; the full text is the MODEL BLOCK's CARE / LEFT_OUT): NO ADVICE AS INSTRUCTIONS (VI asks questions; "For education
only. Not financial advice." on screen at the end and in the description). NO BRANDS, MODELS, DEALERS, LENDERS, INSURERS OR APPS
(category averages only; sources named only as sources; drawn cars are generic, no badge, no grille, no readable plate). NO SHAMING.
NO POLITICS (no cause for a price move: dates and figures only). AAA's $12,863 / $1,072 always with NEW CAR · 5 YEARS · 75,000
MILES on screen, and its range. TWO BASKETS: AAA's MSRP $39,376 is never summed with KBB's $51,091. PAYMENT vs COST ARE NEVER
ADDED. DEPRECIATION shown as a spread of measures. LOAN MATHS, USED vs NEW, SET-ASIDE and 20/4/10 are ILLUSTRATIONS with their
assumptions. BLS vs AAA explained before compared. NOMINAL unless "in November 2026 dollars". No other countries, no conversions.
THE DATE RULE: every "today" figure carries its date and source ON SCREEN (SRC_KBB, SRC_EXP, SRC_AAA, SRC_BLS, SRC_EIA, SRC_ACS,
SRC_COX, SRC_CPI). TIME_SENSITIVE (the voice is frozen): KBB's price and Cox's used listing price are DATED and ROUNDED in the
voice ("In November 2026 ... about $51,000"; "about $27,000"), exact on screen with "AS FIRST PUBLISHED"; the voice never says
today / now / currently / this year / latest / right now about a figure, price, rate or rule.

======================================== THE RESEARCH FILE'S DOCSTRING (VERBATIM) ====================================
Research for long film L045_car_true_cost (7-9 min, airs Wed 17 Feb 2027, 23:30 IST = 18:00 UTC = 1 PM US Eastern). Pillar
financing_traps. Fact base only: no script.

New topic: what owning a car really costs in the US, in plain maths and real dated data. Core story in one line: the average new-car
loan payment people look at is $773 a month (Experian, Q3 2026, released 3 Dec 2026), but AAA puts the full cost of owning and
running an average new car at $12,863 a year = $1,071.92 a month (AAA "Your Driving Costs" 2026, released 15 Sep 2026: five years,
75,000 miles, 15,000 a year). The biggest part never arrives as a bill: depreciation ($4,422 a year, 34% of the total). The price of
entry is $51,091 (Kelley Blue Book average transaction price, November 2026, released 9 Dec 2026) - up 31% since December 2019 in
dollars, but about level once general inflation is taken out. Loans are bigger and longer: $43,898 at 6.36% over 69.3 months on
average; 35.5% of new loans run longer than six years; 19.1% of new-car loan payments are $1,000 or more (Experian, Q3 2026). On the
average loan, 84 months instead of 48 costs $4,673 more interest (COMPUTED). Transportation takes 16.5% of the average US household
budget, second only to housing (BLS Consumer Expenditure Survey 2025, released 29 Oct 2026). The script and film agents must use
these figures and must not go beyond them. Researched 1 Jan 2027 (UTC). For education only. Not financial advice.

DATE RULE (brief): every "today" figure carries its period, release date and source. Kelley Blue Book publishes the average
transaction price (ATP) monthly: November 2026 came out 9 Dec 2026; DECEMBER 2026 is due around 12 Jan 2027 and JANUARY 2027 around
10-12 Feb 2027 - a week BEFORE AIRING. Cox Automotive's used listing price follows a day or two later. Edmunds' Q4 2026 finance
figures are due early January 2027 (Q3 came 1 Oct 2026). The Fed's G.19 (Dec 2026 data, with the Q4 2026 car-loan terms) is due
about 5 Feb 2027. BLS CPI for January 2027 is due about 10-11 Feb 2027. Experian's Q4 2026 report is due around early March 2027
(AFTER airing), AAA's next study around Sep 2027 and BLS's next Consumer Expenditure release around autumn 2027. See TIME_SENSITIVE.

Related films (go deeper, do not repeat their figures as new):
  068_car_depreciation / 111_car_depreciation (Shorts, "How Much Value Does a New Car Lose? About $14,000"; 111 held 96.4% average
          watched in the 30 Dec 2026 review): Kelley Blue Book ATP OCTOBER 2026 $51,109 (released 10 Nov 2026; since revised to
          $51,108 in KBB's 9 Dec 2026 tables) x KBB's average value-left table (84% / 72% / 61% / 52% / 45% after years 1-5, read 2 Dec
          2026): worth $42,932 after one year ($8,177 lost, "about $8,200"), $36,798 after two -> $14,311 gone in two years (28%; KBB
          text "about 30% over the first 2 years"); year 3 loss $5,622, year 5 loss $3,578. Thumbnail "-$14,311" "Gone in 2 years".
          THIS FILM uses the SAME KBB table (re-read today, unchanged) but applies it to no new hero dollar figure of its own except in
          the labelled used-vs-new ILLUSTRATION (on AAA's price basis); the $14,311 may be referred to as "the Short's figure".
  031_car_loan_cost / 102_car_loan_cost (Shorts, "Car Loan Math: 72 vs 48 Months on a $35,000 Car"): $35,000 at an EXAMPLE 7% APR:
          72 months $597 a month, $7,963 interest ($42,963 total); 48 months $838, $5,230; $2,734 more; 20/4/10 on that car: $7,000
          down, $28,000 over 48 months ~$670 a month, gross income from ~$80,459. NOT REUSED: this film's loan maths uses Experian's
          real average new loan ($43,898 at 6.36%, Q3 2026) and adds 60 and 84 months; its 20/4/10 check uses the Nov 2026 ATP.
  152_negative_equity_car_loan (Short, "Underwater on Your Car Loan? 29.1% of Trade-Ins Are"): Edmunds Q3 2026 (published 21 Oct
          2026): 29.1% of trade-ins toward new vehicles underwater (30.9% Q1 2026, 28.1% Q3 2025; Q2 2026 29.6%), by $7,107 on
          average (Q2 $6,884); rollover buyers $952 a month, 8.1% APR, about $16,610 interest, 91.2% at 72 months or longer.
          Re-confirmed today only SECOND (CBT News, 22 Oct 2026: also $57,235 financed vs $39,732 in Q3 2019; $646 -> $952; $9,093 ->
          $16,610). The long film may cite these as "Edmunds, Q3 2026" and link the Short; no new negative-equity figure is added.
  L038_maruti_800 (India car history) and the Tata Nano Shorts 064 / 088: no overlap (no India, no history of a model, no Rs).
  L041_home_loan (India home-loan EMI maths): same amortisation formula, different country and product; no figures shared.
Analytics [ANALYTICS] (docs/analytics/2026-12-30.md): YouTube search = 35% of views (up from 9%); money-math answers people search for
hold viewers best; "new-car value loss" Short 96.4% watched (22 views, 22-28 Dec 2026); long films get almost no impressions on their
own and need links from Shorts (111, 102, 152 are the doors: owner action, Studio "Related video" -> L045 once public).

Units: US dollars, nominal (not inflation-adjusted) unless a line says "in November 2026 dollars" (deflated with BLS CPI-U, all
items, not seasonally adjusted). APR = annual percentage rate; the loan maths uses the monthly rate APR / 12 and the standard
amortising-payment formula A = P r / (1 - (1 + r)^-n). "pp" = percentage point. ASCII is used for quote marks and dashes.
READ     = opened today (1 Jan 2027) and read there in full text (AAA newsroom JSON/PDFs; Cox Automotive pages and PDF; KBB press
           releases and depreciation page; Experian PDF (charts read as rendered slide images) and press release; Federal Reserve
           G.19 page; BLS Consumer Expenditure spreadsheet (the .xlsx file itself, parsed); iSeeCars study page; Census page).
READ*    = read through a page-reading tool that returns quotes/summaries (bls.gov release and CPI pages, data.bls.gov CPI-U levels,
           eia.gov gasoline tables, Wikimedia Commons file pages) because those sites refuse this machine's direct downloads.
SECOND   = seen only second-hand: a news report, a search-result snippet or a page that refused automated reading. Never on screen as
           fact without its label ("Edmunds data, as reported by ..."); better left out.
COMPUTED = arithmetic here from READ figures (asserted below). ILLUSTRATION = an ASSUMED figure or scenario chosen here to show the
           arithmetic (never a forecast, never a promise, never anyone's real car or loan).
Refused or unreachable today: newsroom.aaa.com HTML via a plain client (403; read through the site's own WordPress JSON and PDFs with a
browser user-agent), edmunds.com (403 directly and through the page tool: ALL Edmunds figures are SECOND), gmauthority.com (403),
bls.gov and download.bls.gov direct downloads (403; the BLS API answered "daily threshold ... reached"; read through the page tool
instead, and the CE spreadsheet file saved by that tool was parsed), fred.stlouisfed.org (connection dropped: no FRED series used),
eia.gov direct (403; read through the page tool), api.openverse.org (429: throttled for about 19 hours), commons.wikimedia.org API (429;
category and file pages read through the page tool), api.census.gov (timed out; the Census "Commuting at a Glance" page was read).

Sources (tag, date, what was taken):
  [AAA-YDC-2026] AAA (national newsroom), "AAA: New Vehicle Ownership Costs Hit $12,863 Annually", ORLANDO, FL, September 15, 2026
          (newsroom.aaa.com/2026/09/aaa-new-vehicle-ownership-costs-hit-12863-annually/; post date 2026-09-15 00:01). READ. Exact:
          "This year's analysis finds that the average annual cost to own and operate a new vehicle is $12,863, or $1,071.92 per
          month."; "In 2025, the total annual cost was estimated at $11,577, or $964.78 per month. Note: Methodology updates make this
          year's results not directly comparable with last year's estimate."; "the regular-grade gasoline used by nearly all YDC
          vehicles averaged $4.152 per gallon, while electricity for home EV charging averaged 18.0 cents per kilowatt hour. Gas prices
          are up 31.8% compared to 2025, while electricity prices rose only 7.8%"; "The difference between a car's purchase price and
          resale value remains the single largest ownership cost, with vehicles losing a weighted average of $4,422 per year."; "The
          sales-weighted average MSRP of new vehicles this year is $39,376. ... The actual purchase price is used to calculate finance
          costs and depreciation."; "gas-powered medium sedans cost $10,582 per year to own - $3,080 less than comparable EV medium
          sedans"; "charging costs for EVs about 66%-70% lower than fuel costs for traditional gas vehicles across the categories
          studied"; "medium-sedan EVs, for example, cost 29.1% more to own annually than gas-powered models"; "Hybrids were the most
          consistently lower-cost alternative to gas in the comparison categories."; "1/2-ton pickups cost $1.10 per mile to operate -
          48 cents more than small sedans - adding an average of $7,191 per year."; "Choosing a vehicle that fits actual
          transportation needs can help buyers manage long-term costs."; "Create a monthly and annual budget that includes ownership and
          operating costs before purchasing."; method: "estimates the cost of owning and operating a new vehicle for personal
          transportation over five years and 75,000 miles. Actual driving costs vary based on driving habits, location, operating
          conditions, and other factors."; "AAA evaluated seven vehicle categories and 34 top-selling models"; "Because the EV and
          hybrid comparison uses a smaller set of categories, its overall results should not be directly compared with the overall
          results from the full YDC study." The same text (with a different spokesperson) is in AAA Mountain West Group's release of
          the same date (mwg.aaa.com/news/press-release/september-15-2026) - READ, used only as a cross-check.
  [AAA-YDC-2026-FS] AAA, "Your Driving Costs 2026" fact sheet (newsroom.aaa.com/wp-content/uploads/2026/09/AAA_YDC-Fact-Sheet_2026.pdf,
          2 pages). READ. "AAA uses five top-selling models in each of seven vehicle categories"; average cost per mile: 10k miles a
          year $1.10, 15k 86 cents, 20k 74 cents; category costs "average calculated over five years and 75,000 miles": depreciation
          "$4,422 loss in value/year" ("difference between new-vehicle purchase price & estimated trade-in value at the end of five
          years & 75,000 miles"); finance "$1,184/year" ("Based on a 5-year loan, with 15% down, at the national average interest rate.
          Includes taxes & the first year's registration fees (national average)."); fuel "17.3 cents/mile" ("Based on average prices
          for a 12-month period ending 5/26. During this time, regular grade gas averaged $4.152/gallon."); insurance "$2,098/year"
          ("Based on a full coverage policy for personal use of a vehicle by a driver who is under 65 years of age, has more than 6
          years of driving experience, no accidents & lives in the suburbs or city."); license, registration & taxes "$802/year"
          ("Includes all government taxes & fees payable at time of purchase, as well as annual fees to keep the vehicle licensed &
          registered (national average)."); maintenance, repair & tires "11.7 cents/mile" ("routine maintenance specified by the
          vehicle manufacturer, a comprehensive extended warranty, repairs to wear-and-tear items ... & one set of replacement tires").
          Methodology: "Data is gathered from a variety of sources including Vincentric LLC" (a data firm; not for screen).
  [AAA-YDC-2026-BR] AAA, "Your Driving Costs 2026" brochure (newsroom.aaa.com/wp-content/uploads/2026/09/8-YDC-Brochure_2026-1.pdf, 3
          pages, PDF created 9 Sep 2026). READ. The full table per category and the "2026 Weighted Average" (AAA_CATS below): fuel 17.32
          cents and maintenance 11.73 cents a mile (operating 29.04 cents); insurance $2,098; license, registration, taxes $802;
          depreciation (15k mi/yr) $4,422; finance charges $1,184; ownership $8,506 a year ($23.31 a day); totals at 10k / 15k / 20k
          miles $10,992 / $12,863 / $14,799 a year ($30.12 / $35.24 / $40.54 a day; $1.0992 / $0.8575 / $0.7399 a mile). Page 3: the
          EV / gas / hybrid comparison in four categories (AAA_POWERTRAIN below), with AAA's footnote "*Not all categories and models
          are available for analysis and cannot be directly compared to the average ownership total."
  [AAA-YDC-2025] AAA "Your Driving Costs 2025" fact sheet (newsroom.aaa.com/wp-content/uploads/2025/09/UPDATE-AAA-Fact-Sheet-Your-
          Driving-Cost-9.2025-1.pdf). READ. $11,577 (nine categories then, incl. separate Hybrid and Electric), MSRP $38,938,
          depreciation $4,334, finance $1,131, fuel 13 cents/mile ("12-month period ending 5/25 ... $3.151/gallon"), insurance $1,694,
          license/registration/taxes $813, maintenance 11.04 cents/mile. NOT COMPARABLE with 2026 (AAA's own note) - context only.
  [KBB-ATP-2026-11] Cox Automotive, "Kelley Blue Book Report: New-Vehicle Transaction Prices Hold Near Record in November, Above $51,000
          for Second Consecutive Month", December 9, 2026 (coxautoinc.com/insights-hub/nov-2026-atp-report/). READ. "the November ATP
          was $51,091, just $17 below October's downwardly revised $51,108."; "Compared with November 2025, the industry ATP increased
          1.9%"; "The average manufacturer's suggested retail price, or MSRP, increased to a record-high of $53,167 in November";
          "the average estimated incentive package was $3,464" (6.8% of ATP); segments: compact car $28,066, subcompact SUV $31,275,
          compact SUV $37,723, mid-size SUV $50,223, full-size pickup $67,702; EV ATP $57,096. Quote (Erin Keating, Executive Analyst,
          Cox Automotive): "For others, it's increasingly about whether the financial commitment even makes sense in this economic
          environment, particularly when keeping their current vehicle a little longer is a perfectly reasonable alternative for many."
          Data tables PDF (coxautoinc.com/wp-content/uploads/2026/12/November-2026-Kelley-Blue-Book-Average-Transaction-Price-tables.pdf,
          created 8 Dec 2026): Industry Average Nov 2026 $51,091, Oct 2026 $51,108, Nov 2025 $50,149 (revised); footnote (exact):
          "*Kelley Blue Book average transaction prices do not include applied consumer incentives".
  [KBB-ATP-2019-12] Kelley Blue Book (PRNewswire), IRVINE, Calif., Jan. 3, 2020, "Average New-Vehicle Prices Up Nearly 2% Year-Over-Year
          in December 2019" (mediaroom.kbb.com/2020-01-03-...). READ. "the estimated average transaction price for a light vehicle in
          the United States was $38,948 in December 2019".
  [KBB-ATP-2021-12] Kelley Blue Book (PRNewswire), IRVINE, Calif., Jan. 11, 2022, "Strong Luxury Vehicle Sales in December 2021 Drive
          Average New-Vehicle Prices Further into Record Territory" (mediaroom.kbb.com/2022-01-11-...). READ. "New-vehicle average
          transaction prices (ATPs) increased further into record territory in December 2021 to reach $47,077"; incentives "only 3.9%
          of average transaction price". Both older figures are AS FIRST PUBLISHED (KBB revises recent months; Nov 2025 was first
          reported lower than the $50,149 now shown - SECOND).
  [COX-USED-2026-11] Cox Automotive, used-vehicle inventory, November 2026, Dec. 11, 2026 (coxautoinc.com/insights/used-vehicle-
          inventory-november-2026/; vAuto Live Market View data). READ. "The average used-vehicle listing price was $26,955 in
          November, up 4.2% from a year earlier but down 0.6% from a revised $27,107 in October." (a LISTING - asking - price).
  [KBB-DEP] Kelley Blue Book, "Car Depreciation" page (www.kbb.com/car-depreciation/, undated; read 1 Jan 2027). READ. Table "Average
          New Car Depreciation Breakdown": value left 100% / 84% / 72% / 61% / 52% / 45% at years 0-5 (yearly loss 16 / 12 / 11 / 9 / 7
          points) - the same table 068/111 read on 2 Dec 2026. Text (exact): "On average, new cars depreciate about 30% over the first 2
          years, and continue to depreciate 8-12% each year after that."; "New cars often shed about 55% of their original purchase price
          within the first five years." The FAQ on the same page (exact): "most vehicles losing about 20% or more of their original
          value" in the first year and "Cars often shed about 60% of their original purchase price within the first five years." The page
          gives no method beyond "average". Its brand remarks are OUT.
  [ISEECARS-2026] iSeeCars, "The Top 25 Cars That Hold Their Value Best - and the 25 Worst" (www.iseecars.com/cars-that-hold-their-
          value-study; published March 2026 - date SECOND: TFL, 24 Mar 2026). READ. Method (exact): "iSeeCars analyzed over 950,000
          5-year-old used cars sold from March 2025 to February 2026. ... MSRPs were inflation-adjusted to 2026 dollars based on data
          from the US Bureau of Labor Statistics. The difference in average asking price for each vehicle between its MSRP and its used
          car pricing was mathematically modeled to obtain the vehicle's depreciation." "average 5-year depreciation improved to 41.8% in
          2026, a 3.8 percentage point gain over 2025"; segment table 2019 / 2023 / 2025 / 2026: overall 49.6 / 38.8 / 45.6 / 41.8%;
          hybrids 56.7 / 37.4 / 40.7 / 35.4; EVs 67.1 / 49.1 / 58.8 / 57.2; SUVs 51.6 / 41.2 / 48.9 / 44.9; trucks 42.7 / 34.8 / 40.4 /
          34.2; overall average dollar difference from MSRP $16,571; model range 9.6% to 63.1%. Model rankings OUT.
  [EXPERIAN-Q3-2026] Experian, "State of the Automotive Finance Market Q3 2026" (www.experian.com/content/dam/noindex/na/us/automotive/
          finance-trends/2026/experian-safm-q3-2026.pdf, 68 slides, PDF created 30 Nov 2026). READ (chart values read from rendered
          slides 33, 34, 39 and 48). Slide 33 "New loan amounts reach nearly $44k; payments and terms increase despite decrease in rates":
          Q3 2024 / 2025 / 2026 average loan new $40,941 / $42,125 / $43,898, used $26,310 / $27,401 / $28,358; monthly payment new $735
          / $748 / $773, used $524 / $537 / $551; rate new 6.65% / 6.47% / 6.36%, used 11.84% / 11.29% / 11.16%; term new 68.25 / 68.81
          / 69.26 months, used 67.08 / 67.31 / 68.02. Slide 34: average payments Q3 2016-2026 (EXP_PAYMENT_Q3 below); "Inflation-
          adjusted* from 2016 the average new payment today would be $698 and used $505" (*BLS CPI Inflation Calculator). Slide 39
          "Over 19% of loan payments and over 16% of all new payments are $1k or more": new-vehicle payment distribution (EXP_PAY_DIST).
          Slide 48 "Growth occurring 73+ month loans; over 1/3 of all loans are over 6-years": term distribution (EXP_TERMS). Slide 30:
          "most new loans are Prime+ (81.72%)".
  [EXPERIAN-PR-2026-12-03] Experian press release, Schaumburg, Ill., December 3, 2026, "Car Segment Gains Ground in New Vehicle
          Financing in Q3 2026" (experianplc.com/newsroom/press-releases/2026/...). READ. "The average loan amount increased $1,773
          year-over-year to $43,898 this quarter, while the average interest rate trimmed down from 6.47% to 6.36%."; used "grew $957
          from last year, reaching $28,358"; "the average monthly payment for a new vehicle reached $773 in Q3 2026, up from $748 last
          year". (Release date of the Q3 2026 report = 3 Dec 2026.)
  [FED-G19-2026-12] Federal Reserve Board, G.19 Consumer Credit, October 2026, "Release Date: December 7, 2026"
          (www.federalreserve.gov/releases/g19/current/default.htm). READ. Terms of credit: commercial-bank new-car loan rates (APR,
          "simple unweighted averages of each bank's most common rate charged during the first calendar week of the middle month of each
          quarter") 60-month 2021-2025: 4.82 / 5.36 / 7.83 / 8.16 / 7.65%, Q3 2026 7.54%; 72-month 4.82 / 5.50 / 7.89 / 8.29 / 7.80%,
          Q3 2026 7.17%. Finance companies' new-car loans Q3 2026: 6.4%, 67 months, $42,734 financed. Memo: motor vehicle loans
          outstanding (not seasonally adjusted) $1,592.0 billion at Q3 2026 ($1,562.2 billion end-2025). Footnote: "This release is
          generally issued on the fifth business day of each month."
  [BLS-CE-2025] US Bureau of Labor Statistics, "Consumer Expenditures--2025", news release USDL-26-1619, Thursday, October 29, 2026
          (www.bls.gov/news.release/cesan.nr0.htm). READ*. "Average annual expenditures for all consumer units in 2025 were $81,905, a
          4.3-percent" [increase]; "The next largest shares of total expenditures were transportation (16.5 percent)"; Table 2 shares
          2025: housing 33.9, transportation 16.5, food 13.0, personal insurance and pensions 12.4, healthcare 7.9; average income before
          taxes $110,847. BLS footnote: a subcomponent of "other vehicle expenses" moved from the Interview to the Diary Survey, which
          contributed to its 2025 increase. Table "Average annual expenditures and characteristics of all consumer units, Consumer
          Expenditure Surveys, 2021-2025" (www.bls.gov/cex/tables/calendar-year/mean/cu-all-multi-year-2021-2025.xlsx) - READ (the
          file itself, parsed): BLS_CE below; vehicles per consumer unit 1.9; "At least one vehicle owned or leased" 89%.
  [BLS-CPI-2026-11] BLS CPI Table 2, November 2026 (www.bls.gov/news.release/cpi.t02.htm, last modified 10 Dec 2026). READ*.
          Unadjusted 12-month changes to Nov 2026: all items 3.7%; gasoline (all types) 22.2%; new vehicles 0.8%; used cars and trucks
          -4.9%; motor vehicle maintenance and repair 6.5%; motor vehicle insurance "-" (not shown). CPI-U all items index (1982-84=100,
          NSA) from data.bls.gov: Dec 2019 256.974, Dec 2021 278.802, Nov 2025 324.122, Nov 2026 336.040 (READ*).
  [EIA-GAS] US Energy Information Administration, "U.S. Regular All Formulations Retail Gasoline Prices" (dollars per gallon), monthly
          history (www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=EMM_EPMR_PTE_NUS_DPG&f=M) and annual table (www.eia.gov/dnav/pet/
          pet_pri_gnd_dcus_nus_a.htm), "Release Date: 12/29/2026", next 1/5/2027. READ*. Monthly 2019, 2021, 2025, 2026 (EIA_MONTHLY
          below; Dec 2026 from weekly data to 28 Dec); annual 2020-2025 (EIA_ANNUAL). No 2026 annual average yet.
  [CENSUS-ACS-2025] US Census Bureau, "United States Commuting At A Glance: American Community Survey 1-Year Estimates"
          (www.census.gov/topics/employment/commuting/guidance/acs-1yr.html, read 1 Jan 2027). READ. "The percentage of workers who drove
          alone to work in 2025 was 69.8 percent, higher than 69.2 percent in 2024."; "The percentage of workers who took public
          transportation to work in 2025 was 3.8 percent"; "worked from home in 2025 was 12.9 percent"; mean one-way travel time 27.4
          minutes.
  [SHORTS] pipeline/specs/068_car_depreciation.py, 111_car_depreciation.json, 031_car_loan_cost.py, 102_car_loan_cost.json,
          152_negative_equity_car_loan.json and films/111, 102, 152 script.json fact_notes (read today): the figures listed above.
  SECOND only (not for screen without a label; most are better left out):
  [EDMUNDS-Q3-2026] Edmunds Q3 2026 auto-finance analysis, released Oct. 1, 2026 (edmunds.com/press/new-car-financing-records-pile-up-
          in-q3-... - 403 here). Read in Repairer Driven News (13 Oct 2026), CBT News ("New-car loans reach record highs, even with rates
          flat at 7%") and KPRC Click2Houston (19 Oct 2026): new-vehicle amount financed $44,664 (Q2 2026 $44,156; Q3 2025 $42,744); APR
          7.0% (same in Q2 2026 and Q3 2025); monthly payment $787 ($777; $756); loans of 84 months or longer 25.5% of financed new-
          vehicle purchases (23.9%; 21.8%); payments of $1,000 or more 21.2% (20.3%; 19.1%), used 6.5%; lifetime interest $9,938 ($9,811;
          $9,442); of $1,000+ payers, 69% chose 72 months or longer; used amount financed $30,703 at 10.6%. Quote as printed in Repairer
          Driven News (Ivan Drury, Edmunds' director of insights): "When buyers are already financing nearly $45,000 and taking on another
          nearly $10,000 in interest, it's critical to think beyond whether the monthly payment works today and consider what you're
          committing to over the full life of the loan." (A search snippet also gave a 70.5-month term and $5,554 down: NOT seen in any
          page read - OUT.)
  [EDMUNDS-NEGEQ-Q3-2026] Edmunds, "America's Negative Equity Problem Is Fueling a New Cycle of Record Auto Loan Debt", 21 Oct 2026
          (the 152 Short's source; 403 here). Re-read in CBT News, 22 Oct 2026 (cbtnews.com/?p=254066): figures listed under 152 above;
          also "From 2016 to 2019, the average deficit typically ran between $5,000 and $5,500."
  [INS-OTHER] Commercial "average full-coverage premium" estimates seen in search snippets (four comparison sites and a credit bureau's
          blog, 2025-2026): roughly $2,100 to $2,900 a year depending on their data and driver profile. SECOND; names OUT (they sell
          insurance leads). Used only for "estimates differ by method"; AAA's $2,098 (with its stated driver profile) is the film's figure.
  [RULE-20-4-10] "20/4/10" car-budget rule of thumb (20% down, a loan of 4 years or less, car costs under 10% of income) as described on
          several lender and personal-finance pages (SECOND; none named). Versions differ: some count the loan payment only, others all
          car costs; some use gross income, others take-home pay.
"""

# ===================================================================================================================
# ======== THE MODEL BLOCK: pipeline/specs/L045_car_true_cost_research.py lines 214-897, VERBATIM ========
# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================
# ===================================================================================================================
from datetime import date

AIR_DATE = date(2027, 2, 17)
RESEARCHED = date(2027, 1, 1)

# ================================================================ 1. AAA Your Driving Costs 2026 [AAA-YDC-2026] [AAA-YDC-2026-FS] [AAA-YDC-2026-BR]
AAA_RELEASED = date(2026, 9, 15)
AAA_YEARS, AAA_MILES = 5, 75_000
AAA_MILES_PER_YEAR = AAA_MILES // AAA_YEARS                        # 15,000
AAA_TOTAL = 12_863                                                 # $ a year, weighted average, 15k miles a year
AAA_MONTHLY_PRINTED = 1_071.92
AAA_MSRP = 39_376                                                  # sales-weighted average MSRP of AAA's basket (NOT the ATP)
AAA_GAS = 4.152                                                    # $/gal regular, AAA's stated basis
AAA_KWH = 0.180                                                    # $/kWh home charging
AAA_GAS_UP, AAA_KWH_UP = 31.8, 7.8                                 # % vs the 2025 study
AAA_PICKUP_VS_SMALL = dict(per_mile_gap_cents=48, per_year=7_191)  # AAA's own sentence
# AAA_CATS: cents a mile (fuel, maintenance), $ a year (insurance, licence/registration/taxes, depreciation at 15k, finance),
# ownership $ a year, operating $ a year at 15k, total $ a year at 10k / 15k / 20k, total $ a mile at 15k. [AAA-YDC-2026-BR]
_CAT_KEYS = ("fuel_c", "maint_c", "ins", "lrt", "dep", "fin", "own", "op15", "tot10", "tot15", "tot20", "per_mile15")
AAA_CATS = {k: dict(zip(_CAT_KEYS, v)) for k, v in {
    "Small sedan":      (13.19, 11.10, 1_623,   512, 2_745,   736,  5_616, 3_643,  7_727,  9_259, 10_844, 0.6173),
    "Medium sedan":     (11.70, 11.42, 1_788,   675, 3_664,   961,  7_088, 3_467,  9_006, 10_555, 12_167, 0.7037),
    "Subcompact SUV":   (15.45, 11.62, 2_169,   587, 3_075,   861,  6_693, 4_060,  9_081, 10_752, 12_477, 0.7168),
    "Compact SUV":      (11.76, 12.06, 2_294,   741, 3_998, 1_063,  8_096, 3_574, 10_065, 11_670, 13_338, 0.7780),
    "Medium SUV":       (20.46, 12.16, 2_469,   867, 4_913, 1_304,  9_553, 4_894, 12_397, 14_447, 16_562, 0.9632),
    "Midsize pickup":   (22.96, 11.26, 1_867,   830, 4_040, 1_220,  7_956, 5_133, 10_952, 13_089, 15_290, 0.8726),
    "Half-ton pickup":  (23.87, 11.82, 2_134, 1_078, 6_248, 1_637, 11_096, 5_353, 14_152, 16_449, 18_826, 1.0966),
    "Weighted average": (17.32, 11.73, 2_098,   802, 4_422, 1_184,  8_506, 4_356, 10_992, 12_863, 14_799, 0.8575),
}.items()}
AAA_PER_MILE_FS = {10_000: 1.10, 15_000: 0.86, 20_000: 0.74}      # fact sheet, rounded
AAA_PER_DAY_PRINTED = {10_000: 30.12, 15_000: 35.24, 20_000: 40.54}
AAA_OWNERSHIP_PER_DAY_PRINTED = 23.31
# EV / gas / hybrid, $ a year at 15k miles [AAA-YDC-2026-BR p.3] - AAA: not comparable with the overall average
_PT_KEYS = ("fuel", "maint", "dep", "ins", "lrt", "fin", "total", "per_mile")
AAA_POWERTRAIN = {cat: {pt: dict(zip(_PT_KEYS, v)) for pt, v in d.items()} for cat, d in {
    "Medium sedan": {"Electric": (712.50, 1_602, 6_786, 2_070, 1_051, 1_441, 13_662, 0.911),
                     "Gas":      (2_215,  1_827, 3_330, 1_704,   609,   897, 10_582, 0.705),
                     "Hybrid":   (1_436,  1_619, 3_739, 1_706,   689, 1_016, 10_204, 0.680)},
    "Compact SUV":  {"Electric": (771,    1_402, 5_298, 2_277,   931, 1_208, 11_888, 0.793),
                     "Gas":      (2_382,  1_954, 3_568, 2_188,   631,   933, 11_656, 0.777),
                     "Hybrid":   (1_731,  1_506, 3_845, 2_294,   739, 1_087, 11_201, 0.747)},
    "Medium SUV":   {"Electric": (909,    1_784, 7_077, 2_070, 1_052, 1_440, 14_332, 0.955),
                     "Gas":      (3_066,  1_829, 5_052, 2_423,   827, 1_235, 14_431, 0.962),
                     "Hybrid":   (2_087,  1_902, 4_822, 2_534,   940, 1_412, 13_698, 0.913)},
    "Pickup truck": {"Electric": (1_222,  1_618, 8_624, 2_294, 1_507, 2_149, 17_414, 1.161),
                     "Gas":      (3_598,  1_788, 6_446, 2_139, 1_054, 1_601, 16_626, 1.108),
                     "Hybrid":   (3_153,  1_539, 6_370, 2_178, 1_148, 1_730, 16_117, 1.074)},
}.items()}
AAA_2025 = dict(total=11_577, monthly=964.78, msrp=38_938, dep=4_334, fin=1_131, fuel_c=13.0, ins=1_694, lrt=813, maint_c=11.04,
                gas=3.151, categories=9)                           # [AAA-YDC-2025] NOT comparable (AAA)

W = AAA_CATS["Weighted average"]
AAA_PARTS = {   # $ a year at 15,000 miles; fuel and maintenance COMPUTED from AAA's cents a mile
    "Depreciation": W["dep"],
    "Fuel": W["fuel_c"] / 100 * AAA_MILES_PER_YEAR,                # $2,598
    "Insurance": W["ins"],
    "Maintenance, repair, tires": W["maint_c"] / 100 * AAA_MILES_PER_YEAR,   # $1,759.50
    "Finance charges": W["fin"],
    "Licence, registration, taxes": W["lrt"],
}
PARTS_SUM = sum(AAA_PARTS.values())                                # $12,863.50 (AAA total $12,863: cents rounded)
PART_SHARE = {k: v / PARTS_SUM for k, v in AAA_PARTS.items()}
PART_MONTHLY = {k: v / 12 for k, v in AAA_PARTS.items()}
AAA_MONTHLY = AAA_TOTAL / 12                                       # $1,071.92
AAA_DAILY = AAA_TOTAL / 365                                        # $35.24
AAA_PER_MILE = AAA_TOTAL / AAA_MILES_PER_YEAR                      # 85.75 cents
AAA_5Y = AAA_TOTAL * AAA_YEARS                                     # $64,315
AAA_DEP_5Y = W["dep"] * AAA_YEARS                                  # $22,110
AAA_DEP_5Y_SHARE_MSRP = AAA_DEP_5Y / AAA_MSRP                      # 56.2% (AAA uses actual purchase price, so this is approximate)
AAA_RUNNING = AAA_PARTS["Fuel"] + AAA_PARTS["Insurance"] + AAA_PARTS["Maintenance, repair, tires"]   # $6,455.50 a year
AAA_CAT_RANGE = (AAA_CATS["Small sedan"]["tot15"], AAA_CATS["Half-ton pickup"]["tot15"])              # $9,259 - $16,449
ms = AAA_POWERTRAIN["Medium sedan"]
EV_FUEL_SAVING = {c: 1 - d["Electric"]["fuel"] / d["Gas"]["fuel"] for c, d in AAA_POWERTRAIN.items()}  # 66-70% (AAA's range)

# ================================================================ 2. the price of entry [KBB-ATP-*] [COX-USED-2026-11] [BLS-CPI-2026-11]
ATP = {   # Kelley Blue Book average new-vehicle transaction price, $ (before incentives, taxes and fees)
    "Dec 2019": dict(usd=38_948, released=date(2020, 1, 3), note="as first published"),
    "Dec 2021": dict(usd=47_077, released=date(2022, 1, 11), note="as first published; then a record"),
    "Nov 2025": dict(usd=50_149, released=date(2026, 12, 9), note="revised figure in the Nov 2026 tables"),
    "Oct 2026": dict(usd=51_108, released=date(2026, 12, 9), note="revised; first published $51,109 on 10 Nov 2026 (068/111)"),
    "Nov 2026": dict(usd=51_091, released=date(2026, 12, 9), note="latest at research date"),
}
ATP_LATEST = ATP["Nov 2026"]["usd"]
MSRP_NOV_2026, INCENTIVE_NOV_2026, EV_ATP_NOV_2026 = 53_167, 3_464, 57_096
SEGMENT_ATP_NOV_2026 = {"Compact car": 28_066, "Subcompact SUV": 31_275, "Compact SUV": 37_723, "Mid-size SUV": 50_223,
                        "Full-size pickup": 67_702}
USED_LISTING = {"Nov 2026": 26_955, "Oct 2026 (revised)": 27_107}  # Cox Automotive / vAuto, average LISTING price
USED_LISTING_YOY = 4.2
CPI_U = {"Dec 2019": 256.974, "Dec 2021": 278.802, "Nov 2025": 324.122, "Nov 2026": 336.040}   # [BLS-CPI-2026-11] READ*
CPI_12M_NOV_2026 = {"All items": 3.7, "Gasoline (all types)": 22.2, "New vehicles": 0.8, "Used cars and trucks": -4.9,
                    "Motor vehicle maintenance and repair": 6.5}            # %, unadjusted; insurance not shown by BLS
atp_chg_19 = ATP_LATEST / ATP["Dec 2019"]["usd"] - 1               # +31.2% in dollars
cpi_chg_19 = CPI_U["Nov 2026"] / CPI_U["Dec 2019"] - 1             # +30.8%
ATP_2019_IN_2026_DOLLARS = ATP["Dec 2019"]["usd"] * CPI_U["Nov 2026"] / CPI_U["Dec 2019"]       # $50,932
ATP_2021_IN_2026_DOLLARS = ATP["Dec 2021"]["usd"] * CPI_U["Nov 2026"] / CPI_U["Dec 2021"]       # $56,742
atp_real_chg_19 = ATP_LATEST / ATP_2019_IN_2026_DOLLARS - 1        # +0.3% after inflation
atp_real_chg_21 = ATP_LATEST / ATP_2021_IN_2026_DOLLARS - 1        # -10.0% after inflation
atp_yoy = ATP_LATEST / ATP["Nov 2025"]["usd"] - 1                  # +1.9%
incentive_share = INCENTIVE_NOV_2026 / ATP_LATEST                  # 6.8%

# ================================================================ 3. the loan [EXPERIAN-Q3-2026] [EXPERIAN-PR-2026-12-03] [FED-G19-2026-12] [EDMUNDS-*]
EXPERIAN_RELEASED = date(2026, 12, 3)
_EXP_KEYS = ("new_loan", "used_loan", "new_pay", "used_pay", "new_rate", "used_rate", "new_term", "used_term")
EXP_Q3 = {y: dict(zip(_EXP_KEYS, v)) for y, v in {
    2024: (40_941, 26_310, 735, 524, 6.65, 11.84, 68.25, 67.08),
    2025: (42_125, 27_401, 748, 537, 6.47, 11.29, 68.81, 67.31),
    2026: (43_898, 28_358, 773, 551, 6.36, 11.16, 69.26, 68.02),
}.items()}
EXP_PAYMENT_Q3 = {   # average monthly loan payment, Q3 of each year (slide 34)
    "new":  {2016: 500, 2017: 506, 2018: 533, 2019: 553, 2020: 565, 2021: 617, 2022: 701, 2023: 732, 2024: 735, 2025: 748, 2026: 773},
    "used": {2016: 362, 2017: 366, 2018: 380, 2019: 392, 2020: 401, 2021: 473, 2022: 529, 2023: 538, 2024: 524, 2025: 537, 2026: 551},
}
EXP_2016_IN_TODAYS_DOLLARS = {"new": 698, "used": 505}             # Experian's own inflation adjustment (BLS calculator)
_BANDS = ("<$400", "$400-499", "$500-599", "$600-699", "$700-799", "$800-899", "$900-999", "$1,000+")
EXP_PAY_DIST = {   # % of NEW-vehicle payments by size, Q3 2026 (slide 39)
    "Loan":  dict(zip(_BANDS, (8.48, 10.24, 14.93, 16.74, 13.80, 9.78, 6.95, 19.08))),
    "Lease": dict(zip(_BANDS, (21.15, 21.26, 18.99, 13.94, 8.41, 5.01, 3.02, 8.23))),
    "All new (loan + lease)": dict(zip(_BANDS, (11.87, 13.19, 16.02, 15.99, 12.36, 8.50, 5.89, 16.17))),
}
_TERMS = ("1-48", "49-60", "61-72", "73-84", "85+")
EXP_TERMS = {   # % of loans by term in months, Q3 of each year (slide 48)
    "new":  {2024: dict(zip(_TERMS, (11.77, 19.63, 39.57, 27.21, 1.83))), 2025: dict(zip(_TERMS, (10.59, 21.92, 36.41, 28.72, 2.37))),
             2026: dict(zip(_TERMS, (11.26, 19.39, 33.88, 32.80, 2.67)))},
    "used": {2024: dict(zip(_TERMS, (12.11, 18.78, 42.31, 25.84, 0.96))), 2025: dict(zip(_TERMS, (12.07, 18.50, 40.94, 27.35, 1.13))),
             2026: dict(zip(_TERMS, (10.90, 17.94, 39.07, 30.63, 1.45)))},
}
EXP_NEW_PRIME_PLUS = 81.72
G19 = dict(released=date(2026, 12, 7),
           bank_60m={2021: 4.82, 2022: 5.36, 2023: 7.83, 2024: 8.16, 2025: 7.65, "2026Q3": 7.54},
           bank_72m={2021: 4.82, 2022: 5.50, 2023: 7.89, 2024: 8.29, 2025: 7.80, "2026Q3": 7.17},
           fincos_2026Q3=dict(rate=6.4, months=67, financed=42_734),
           auto_loans_outstanding_bn={"2025Q4": 1_562.2, "2026Q3": 1_592.0})
EDMUNDS_Q3_2026_SECOND = dict(released=date(2026, 10, 1), financed=44_664, apr=7.0, payment=787, share_84plus=25.5,
                              share_84plus_q3_2025=21.8, share_1000plus=21.2, share_1000plus_q3_2025=19.1, used_1000plus=6.5,
                              interest=9_938, share_72plus_among_1000plus=69)
NEG_EQUITY_Q3_2026_SECOND = dict(published=date(2026, 10, 21), share=29.1, share_q1_2026=30.9, share_q3_2025=28.1, amount=7_107,
                                 rollover_payment=952, rollover_apr=8.1, rollover_interest=16_610, rollover_72plus=91.2)

q3 = EXP_Q3[2026]
new_over_72 = EXP_TERMS["new"][2026]["73-84"] + EXP_TERMS["new"][2026]["85+"]          # 35.47%: longer than 72 months
new_over_72_2024 = EXP_TERMS["new"][2024]["73-84"] + EXP_TERMS["new"][2024]["85+"]     # 29.04%
new_over_60 = new_over_72 + EXP_TERMS["new"][2026]["61-72"]                            # 69.35%: longer than 5 years
new_48_or_less = EXP_TERMS["new"][2026]["1-48"]                                          # 11.26%
pay_up_since_2019 = EXP_PAYMENT_Q3["new"][2026] / EXP_PAYMENT_Q3["new"][2019] - 1        # +39.8% (nominal)


def payment(principal, apr, months):
    """Standard amortising loan: A = P r / (1 - (1 + r)^-n), r = APR / 12."""
    r = apr / 12
    return principal * r / (1 - (1 + r) ** -months)


def balance_after(principal, apr, months, k):
    """Balance owed after k payments: B = P (1 + r)^k - A ((1 + r)^k - 1) / r."""
    r, a = apr / 12, payment(principal, apr, months)
    return principal * (1 + r) ** k - a * ((1 + r) ** k - 1) / r


def interest_in_months(principal, apr, months, first, last):
    """Interest paid in payments first..last (1-based)."""
    r = apr / 12
    return sum(balance_after(principal, apr, months, k - 1) * r for k in range(first, last + 1))


LOAN, APR = q3["new_loan"], q3["new_rate"] / 100                   # the hero loan: Experian's Q3 2026 averages (READ)
TERMS = (48, 60, 72, 84)
LOAN_GRID = {n: dict(payment=payment(LOAN, APR, n), total=payment(LOAN, APR, n) * n,
                     interest=payment(LOAN, APR, n) * n - LOAN,
                     first_year_interest=interest_in_months(LOAN, APR, n, 1, 12)) for n in TERMS}
extra_84_vs_48 = LOAN_GRID[84]["interest"] - LOAN_GRID[48]["interest"]   # $4,673 more interest
extra_72_vs_48 = LOAN_GRID[72]["interest"] - LOAN_GRID[48]["interest"]   # $3,086
pay_drop_84_vs_48 = LOAN_GRID[48]["payment"] - LOAN_GRID[84]["payment"]  # $389 a month lower
first_payment_interest = LOAN * APR / 12                                  # $232.66 in month 1, whatever the term
# ILLUSTRATION: the car bought at the Nov 2026 ATP with the average loan (the rest paid upfront); its value follows KBB's average
# table; balance vs value at each year mark, 48 vs 84 months. No taxes or fees financed. Shows how thin the cushion stays.
KBB_LEFT = {0: 1.00, 1: 0.84, 2: 0.72, 3: 0.61, 4: 0.52, 5: 0.45}  # [KBB-DEP] value left after each year
VALUE_VS_BALANCE = {y: dict(value=ATP_LATEST * KBB_LEFT[y],
                            owed_84=balance_after(LOAN, APR, 84, 12 * y),
                            owed_48=balance_after(LOAN, APR, 48, 12 * y) if 12 * y < 48 else 0.0) for y in range(1, 6)}
CUSHION = {y: dict(m84=v["value"] - v["owed_84"], m48=v["value"] - v["owed_48"]) for y, v in VALUE_VS_BALANCE.items()}

# ================================================================ 4. depreciation [KBB-DEP] [ISEECARS-2026] [AAA-*]
KBB_YEAR_LOSS = {y: KBB_LEFT[y - 1] - KBB_LEFT[y] for y in range(1, 6)}       # 16, 12, 11, 9, 7 points of the new price
ISEECARS = dict(overall={2019: 49.6, 2023: 38.8, 2025: 45.6, 2026: 41.8}, hybrids=35.4, evs=57.2, suvs=44.9, trucks=34.2,
                avg_dollars=16_571, lowest=9.6, highest=63.1, cars=950_000)
SHORT_068_111 = dict(atp_oct_2026=51_109, lost_2y=14_311, lost_y1=8_177, worth_y1=42_932, worth_y2=36_798, lost_y3=5_622,
                     lost_y5=3_578)
assert round(SHORT_068_111["atp_oct_2026"] * (1 - KBB_LEFT[2])) == SHORT_068_111["lost_2y"]    # the Short's maths, re-checked
assert round(SHORT_068_111["atp_oct_2026"] * (1 - KBB_LEFT[1])) == SHORT_068_111["lost_y1"]

# ================================================================ 5. new vs 3-year-old used: ILLUSTRATION on AAA's basis
# Same car type, same 5 years and 75,000 miles. NEW = AAA's own 2026 average, unchanged ($64,315).
# USED (3 years old) - every assumption:
#   price      = KBB's average value left after 3 years (61%) x AAA's average MSRP ($39,376) = $24,019 (AAA's basket, not the ATP)
#   value      = KBB table to year 5 (45%); years 6-8 ASSUMED to lose value at KBB's year-5 pace (52% -> 45%, i.e. 13.5% of what is
#                left each year): 38.9%, 33.7%, 29.2% -> the used car goes from 61% to 29.2% of the new price (31.8 points) while a
#                new car goes from 100% to 45% (55 points). Used depreciation = AAA's new-car $22,110 x 31.8 / 55.
#   finance    = AAA's own convention (5-year loan, 15% down) at Experian's average USED rate, 11.16% (Q3 2026); taxes not
#                financed (slightly understates it). New = AAA's $1,184 x 5.
#   insurance, licence/registration/taxes = held EQUAL to AAA's new-car figures (no source here for used-car premiums or fees;
#                in practice often lower for an older, cheaper car - so this is cautious against the used car)
#   fuel       = equal (same type of car, same miles)
#   repairs    = three cases: the same as AAA's new-car 11.73 cents a mile, 50% more, or double (AAA's figure includes an
#                extended warranty; an older car's repairs are usually higher - no source for how much)
USED_AGE = 3
USED_PRICE = KBB_LEFT[USED_AGE] * AAA_MSRP                         # $24,019
_pace = KBB_LEFT[5] / KBB_LEFT[4]                                  # 0.865 a year (ASSUMED to continue)
USED_LEFT = {6: KBB_LEFT[5] * _pace, 7: KBB_LEFT[5] * _pace ** 2, 8: KBB_LEFT[5] * _pace ** 3}
used_points = KBB_LEFT[USED_AGE] - USED_LEFT[8]                    # 0.318 of the new price
new_points = 1 - KBB_LEFT[5]                                       # 0.55
USED_DEP_5Y = AAA_DEP_5Y * used_points / new_points                # $12,798
USED_LOAN = 0.85 * USED_PRICE
USED_FIN_5Y = payment(USED_LOAN, q3["used_rate"] / 100, 60) * 60 - USED_LOAN   # $6,316
NEW_FIN_5Y = W["fin"] * AAA_YEARS                                  # $5,920
SAME_5Y = (W["ins"] + W["lrt"]) * AAA_YEARS + W["fuel_c"] / 100 * AAA_MILES   # insurance + licence/taxes + fuel, both cars
MAINT_NEW_5Y = W["maint_c"] / 100 * AAA_MILES                      # $8,797.50
USED_5Y = {m: USED_DEP_5Y + USED_FIN_5Y + SAME_5Y + MAINT_NEW_5Y * m for m in (1.0, 1.5, 2.0)}
USED_GAP = {m: AAA_5Y - v for m, v in USED_5Y.items()}             # $8,914 / $4,515 / $116 over 5 years
USED_GAP_MONTHLY = {m: g / 60 for m, g in USED_GAP.items()}        # $149 / $75 / $2 a month
DEP_SAVING = AAA_DEP_5Y - USED_DEP_5Y                              # $9,312 less depreciation
FIN_EXTRA = USED_FIN_5Y - NEW_FIN_5Y                               # $396 more interest (higher used rate)
BREAKEVEN_REPAIR_MULT = 1 + USED_GAP[1.0] / MAINT_NEW_5Y           # repairs ~2.01x AAA's new-car figure erase the gap

# ================================================================ 6. opportunity cost: ILLUSTRATION (ASSUMED rates, not advice)
def fv_monthly(amount, annual_rate, months):
    """Set aside `amount` at the end of each month, growing at annual_rate / 12 a month: FV = A ((1 + i)^n - 1) / i."""
    if annual_rate == 0:
        return amount * months
    i = annual_rate / 12
    return amount * ((1 + i) ** months - 1) / i


SET_ASIDE_RATES = (0.0, 0.04, 0.07)                                # ASSUMED, for illustration only
PER_100 = {(r, y): fv_monthly(100, r, 12 * y) for r in SET_ASIDE_RATES for y in (5, 10)}
GAP_SET_ASIDE = {r: fv_monthly(USED_GAP_MONTHLY[1.0], r, 60) for r in SET_ASIDE_RATES}         # the used-vs-new base gap
PICKUP_GAP_MONTHLY = (AAA_CATS["Half-ton pickup"]["tot15"] - AAA_CATS["Small sedan"]["tot15"]) / 12  # AAA's own category gap
PICKUP_GAP_SET_ASIDE = {r: fv_monthly(PICKUP_GAP_MONTHLY, r, 60) for r in SET_ASIDE_RATES}

# ================================================================ 7. rule of thumb "20/4/10" checked on today's averages (ILLUSTRATION)
RULE_DOWN, RULE_MONTHS, RULE_SHARE = 0.20, 48, 0.10
rule_down = RULE_DOWN * ATP_LATEST                                 # $10,218
rule_loan = ATP_LATEST - rule_down                                 # $40,873
rule_payment = payment(rule_loan, APR, RULE_MONTHS)                # $967 a month at Experian's 6.36%
rule_income_payment_only = rule_payment * 12 / RULE_SHARE          # ~$116,000 a year gross (payment-only version)
rule_income_all_costs = AAA_TOTAL / RULE_SHARE                     # $128,630 (version counting all car costs, AAA's $12,863)

# ================================================================ 8. the household budget [BLS-CE-2025]
BLS_CE_RELEASED = date(2026, 10, 29)
_CE_KEYS = ("spend", "transport", "veh_purchases", "new", "used", "gas_fuels", "gasoline", "other_veh", "finance", "maint",
            "rent_lease_lic", "insurance", "public", "income_pre_tax")
BLS_CE = {y: dict(zip(_CE_KEYS, v)) for y, v in {   # $ per consumer unit per year, all consumer units
    2021: (66_928, 10_961, 4_828, 2_210, 2_555, None, 1_948, 3_534, 272,   975, 760, 1_528,   452,  87_432),
    2022: (72_973, 12_295, 4_496, 2_195, 2_239, None, 2_805, 3_834, 295, 1_160, 787, 1_592,   845,  94_003),
    2023: (77_158, 13_174, 5_539, 2_896, 2_585, 2_694, 2_449, 3_845, 361,   975, 734, 1_775, 1_096, 101_805),
    2024: (78_527, 13_318, 5_337, 2_469, 2_818, 2_645, 2_411, 4_206, 418,   984, 811, 1_993, 1_131, 104_207),
    2025: (81_905, 13_492, 5_023, 2_345, 2_632, 2_503, 2_262, 4_765, 474, 1_241, 898, 2_153, 1_199, 110_847),
}.items()}
BLS_SHARES_2025 = {"Housing": 33.9, "Transportation": 16.5, "Food": 13.0, "Personal insurance and pensions": 12.4, "Healthcare": 7.9}
BLS_VEHICLES_PER_CU, BLS_WITH_VEHICLE_PCT = 1.9, 89
ce = BLS_CE[2025]
transport_share = ce["transport"] / ce["spend"]                    # 16.5%
car_only = ce["transport"] - ce["public"]                          # $12,293 (transport minus public and other transportation)
car_only_share = car_only / ce["spend"]                            # 15.0%
transport_monthly = ce["transport"] / 12                           # $1,124
transport_share_2021 = BLS_CE[2021]["transport"] / BLS_CE[2021]["spend"]   # 16.4%
aaa_vs_household_transport = AAA_TOTAL / ce["transport"]           # 0.95: one new car (AAA) ~ the average household's whole transport spend
aaa_vs_income = AAA_TOTAL / ce["income_pre_tax"]                   # 11.6% of average pre-tax income (mean, not median)
COMMUTE_2025 = dict(drove_alone=69.8, transit=3.8, from_home=12.9, minutes=27.4)   # [CENSUS-ACS-2025]

# ================================================================ 9. fuel and insurance [EIA-GAS] [AAA-*] [BLS-CE-2025]
EIA_RELEASED = date(2026, 12, 29)
EIA_MONTHLY = {   # $/gallon, regular, all formulations (Dec 2026 = weekly data to 28 Dec)
    2019: (2.248, 2.309, 2.516, 2.798, 2.859, 2.716, 2.740, 2.621, 2.592, 2.627, 2.598, 2.555),
    2021: (2.334, 2.501, 2.810, 2.858, 2.985, 3.064, 3.136, 3.158, 3.175, 3.291, 3.395, 3.307),
    2025: (3.076, 3.121, 3.096, 3.171, 3.150, 3.150, 3.125, 3.133, 3.166, 3.060, 3.050, 2.894),
    2026: (2.809, 2.908, 3.638, 4.103, 4.479, 4.050, 3.932, 4.058, 4.355, 4.310, 3.820, 3.375),
}
EIA_ANNUAL = {2020: 2.168, 2021: 3.008, 2022: 3.951, 2023: 3.519, 2024: 3.304, 2025: 3.097}
eia_12m_to_may_2026 = (sum(EIA_MONTHLY[2025][5:]) + sum(EIA_MONTHLY[2026][:5])) / 12   # $3.29 (Jun 2025 - May 2026)
eia_nov_2026 = EIA_MONTHLY[2026][10]                               # $3.820
eia_peak_2026 = max(EIA_MONTHLY[2026])                             # $4.479 (May 2026)
# ILLUSTRATION: AAA's fuel line re-priced at EIA's Nov 2026 average, ASSUMING fuel cost scales with the gas price (AAA's 17.32 cents
# also covers a few EVs/hybrids, so this is approximate)
fuel_at_nov_price = AAA_PARTS["Fuel"] * eia_nov_2026 / AAA_GAS     # ~$2,390 a year instead of $2,598
INSURANCE = dict(aaa=W["ins"], bls_per_household=ce["insurance"], other_estimates_second=(2_100, 2_900))

# ================================================================ derived: the hook and per-day figures (COMPUTED)
HOOK_PAYMENT = q3["new_pay"]                                       # $773 (Experian, Q3 2026)
HOOK_COST = AAA_MONTHLY                                            # $1,071.92 (AAA 2026)
hook_ratio = HOOK_COST / HOOK_PAYMENT                              # 1.39
# Cash out the door while paying an average loan (COMPUTED, mixes two sources - optional): Experian's average payment + AAA's fuel,
# insurance and repairs (licence/taxes left out, because taxes may already sit inside the loan).
cash_during_loan = HOOK_PAYMENT + AAA_RUNNING / 12                 # ~$1,311 a month

# ================================================================ true-scale pictures for the designer
TRUE_SCALE = {
    "HOOK: the payment vs the cost": dict(payment=HOOK_PAYMENT, cost=round(HOOK_COST, 2), linear_ok=True,
        note="Two bars on ONE linear axis from $0: $773 'average new-car loan payment (Experian, Q3 2026)' and $1,072 'full cost of "
             "owning and running an average new car, per month (AAA, 2026: 5 years, 75,000 miles)'. The cost bar is 1.39x the payment "
             "bar. Tag: 'two different measures - not added together'. The payment includes paying back the loan; AAA's cost counts "
             "the value the car loses instead."),
    "Where the $12,863 goes": dict(parts={k: round(v) for k, v in AAA_PARTS.items()}, linear_ok=True,
        note="One stacked bar or a 100-cell square, true proportions: depreciation 34.4%, fuel 20.2%, insurance 16.3%, maintenance/"
             "repair/tires 13.7%, finance charges 9.2%, licence/registration/taxes 6.2%. Per month: $368.50 / $216.50 / $174.83 / "
             "$146.62 / $98.67 / $66.83. Depreciation gets no bill - draw it as a dashed (invisible) block until it is named."),
    "By vehicle type (AAA)": dict(per_year={k: v["tot15"] for k, v in AAA_CATS.items()}, linear_ok=True,
        note="Seven bars from $0, 15,000 miles a year: small sedan $9,259 -> half-ton pickup $16,449 (1.78x), weighted average $12,863 "
             "as a line. Optional second row at 10k and 20k miles: $10,992 ($1.10 a mile) and $14,799 (74 cents a mile) for the average."),
    "Price of entry, then vs now": dict(atp={k: v["usd"] for k, v in ATP.items() if k in ("Dec 2019", "Dec 2021", "Nov 2026")},
                                        in_nov_2026_dollars=(round(ATP_2019_IN_2026_DOLLARS), round(ATP_2021_IN_2026_DOLLARS)),
                                        linear_ok=True,
        note="Three solid bars (KBB ATP): $38,948 (Dec 2019), $47,077 (Dec 2021), $51,091 (Nov 2026) - up 31% in dollars. Then ghost "
             "outlines in November 2026 dollars (CPI-U): $50,932 (2019) and $56,742 (2021): after inflation the 2026 price is level "
             "with 2019 (+0.3%) and 10% below the 2021 peak. Label 'nominal' / 'in Nov 2026 dollars'. Used listing $26,955 beside it."),
    "The loan at 48 / 60 / 72 / 84 months": dict(grid={n: (round(d["payment"]), round(d["interest"])) for n, d in LOAN_GRID.items()},
                                                 linear_ok=True,
        note="Experian's average new loan $43,898 at 6.36% (Q3 2026), same rate every term (ILLUSTRATION). Four pairs: payment "
             "$1,038 / $856 / $735 / $649 a month (bars shrink) and interest $5,936 / $7,464 / $9,022 / $10,609 (bars grow). 84 vs 48 "
             "months: $389 a month less, $4,673 more interest. Both on linear axes from $0."),
    "How long loans are now": dict(terms=EXP_TERMS["new"], linear_ok=True,
        note="Three 100% stacked bars (Q3 2024 / 2025 / 2026, new loans): the 'longer than 72 months' slice grows 29.0% -> 31.1% -> "
             "35.5%; 48 months or less is 11.3% in 2026. A second 100-cell grid: 19 of 100 new-car loan payments are $1,000+ (19.08%)."),
    "Value falls, the loan falls slower (ILLUSTRATION)": dict(rows={y: (round(v["value"]), round(v["owed_84"]), round(v["owed_48"]))
                                                                    for y, v in VALUE_VS_BALANCE.items()}, linear_ok=True,
        note="Line: the car's value (Nov 2026 ATP x KBB average table: $42,916 / $36,786 / $31,166 / $26,567 / $22,991 at years 1-5) "
             "and two balances: the average loan over 84 months ($38,755 / $33,275 / $27,437 / $21,216 / $14,587) and over 48 months "
             "($33,945 / $23,339 / $12,040 / paid). The 84-month cushion stays $3,510-$5,352 for four years ($8,404 at year 5); with 48 "
             "months it is $8,972 after one year. Label: 'ILLUSTRATION - average price, average loan, average depreciation; no taxes or fees "
             "financed; real cars and loans differ'."),
    "New vs 3-year-old, same 5 years (ILLUSTRATION)": dict(new=AAA_5Y, used={m: round(v) for m, v in USED_5Y.items()}, linear_ok=True,
        note="Two stacked bars from $0 with the same parts: new $64,315 (AAA) vs used $55,401 (repairs as AAA's new-car figure): "
             "depreciation $22,110 vs $12,798; finance $5,920 vs $6,316 (higher used rate); everything else equal. Then grow the used "
             "bar's repair block: +50% -> $59,800; double -> $64,199 (about level). 'ILLUSTRATION - assumptions in the description'."),
    "Set aside instead (ILLUSTRATION)": dict(per_100=PER_100, gap={r: round(v) for r, v in GAP_SET_ASIDE.items()}, linear_ok=True,
        note="$100 a month set aside for 10 years: $12,000 put in; at an ASSUMED 4% a year about $14,725; at 7% about $17,308. The "
             "used-vs-new gap ($149 a month for 5 years): $8,914 put in, about $9,849 at 4%. Stamp 'ILLUSTRATION - assumed rates, "
             "not a forecast, not advice'."),
    "Share of the household budget": dict(shares=BLS_SHARES_2025, transport=ce["transport"], linear_ok=True,
        note="A 100-cell square: housing 34, transportation 16.5 (second), food 13, personal insurance and pensions 12.4, healthcare "
             "7.9 (BLS CE 2025). Inside transportation ($13,492 = $1,124 a month): vehicle purchases $5,023, other vehicle expenses "
             "$4,765 (insurance $2,153, repairs $1,241, rentals/leases/licences $898, finance charges $474), gasoline and other fuels "
             "$2,503, public and other transportation $1,199. Averages over ALL households (1.9 vehicles each; 89% have one)."),
}

# ================================================================ asserts: the data agree with their sources and each other
for name, c in AAA_CATS.items():
    assert abs(c["ins"] + c["lrt"] + c["dep"] + c["fin"] - c["own"]) <= 1, name          # ownership parts add up (AAA rounding)
    assert abs(c["own"] + c["op15"] - c["tot15"]) <= 1, name                             # ownership + operating = total
    assert abs((c["fuel_c"] + c["maint_c"]) * 150 - c["op15"]) <= 3, name                 # cents a mile x 15,000
    assert abs(c["tot15"] / 15_000 - c["per_mile15"]) < 0.0001, name
assert W["tot15"] == AAA_TOTAL and round(AAA_MONTHLY, 2) == AAA_MONTHLY_PRINTED            # $12,863 = $1,071.92 a month
assert round(AAA_DAILY, 2) == AAA_PER_DAY_PRINTED[15_000] and abs(W["own"] / 365 - AAA_OWNERSHIP_PER_DAY_PRINTED) < 0.011
assert all(abs(W[k] / 365 - AAA_PER_DAY_PRINTED[m]) < 0.011 for k, m in (("tot10", 10_000), ("tot20", 20_000)))   # AAA's cents
assert round(W["tot10"] / 10_000, 2) == AAA_PER_MILE_FS[10_000] and round(W["tot20"] / 20_000, 2) == AAA_PER_MILE_FS[20_000]
assert round(AAA_PER_MILE, 2) == AAA_PER_MILE_FS[15_000]
assert abs(PARTS_SUM - AAA_TOTAL) < 1                                                     # the six parts = the total
assert round(W["fuel_c"], 1) == 17.3 and round(W["maint_c"], 1) == 11.7                    # fact sheet's rounded cents
half, small = AAA_CATS["Half-ton pickup"], AAA_CATS["Small sedan"]
assert abs((half["tot15"] - small["tot15"]) - AAA_PICKUP_VS_SMALL["per_year"]) <= 1          # AAA's "$7,191 per year"
assert round((half["per_mile15"] - small["per_mile15"]) * 100) == AAA_PICKUP_VS_SMALL["per_mile_gap_cents"]
assert round(half["per_mile15"], 2) == 1.10
for cat, d in AAA_POWERTRAIN.items():
    for pt, v in d.items():
        assert abs(sum(v[k] for k in ("fuel", "maint", "dep", "ins", "lrt", "fin")) - v["total"]) <= 1, (cat, pt)
        assert abs(v["total"] / 15_000 - v["per_mile"]) < 0.001, (cat, pt)
assert all(66 <= round(s * 100) <= 70 for s in EV_FUEL_SAVING.values())                    # AAA: "about 66%-70% lower"
assert ms["Electric"]["total"] - ms["Gas"]["total"] == 3_080 and round((ms["Electric"]["total"] / ms["Gas"]["total"] - 1) * 100, 1) == 29.1
assert round(AAA_2025["total"] / 12, 0) == round(AAA_2025["monthly"], 0)
assert round(AAA_GAS / AAA_2025["gas"] - 1, 3) == 0.318                                    # AAA's "up 31.8%"
assert ATP["Oct 2026"]["usd"] - ATP_LATEST == 17 and round(atp_yoy * 100, 1) == 1.9       # "$17 below", "+1.9%"
assert round(incentive_share * 100, 1) == 6.8
assert round(CPI_U["Nov 2026"] / CPI_U["Nov 2025"] - 1, 3) == 0.037                          # = BLS's 3.7% (levels agree with Table 2)
assert EXP_Q3[2026]["new_loan"] - EXP_Q3[2025]["new_loan"] == 1_773                         # press release "$1,773"
assert EXP_Q3[2026]["used_loan"] - EXP_Q3[2025]["used_loan"] == 957                          # press release "$957"
for kind in EXP_PAY_DIST:
    assert abs(sum(EXP_PAY_DIST[kind].values()) - 100) <= 0.02, kind
for kind in EXP_TERMS:
    for y in EXP_TERMS[kind]:
        assert abs(sum(EXP_TERMS[kind][y].values()) - 100) <= 0.02, (kind, y)
assert EXP_PAY_DIST["Loan"]["$1,000+"] > 19 and EXP_PAY_DIST["All new (loan + lease)"]["$1,000+"] > 16   # slide 39's title
assert round(LOAN_GRID[72]["payment"]) < q3["new_pay"] < round(LOAN_GRID[60]["payment"])      # the average payment sits where a
                                                                                              # ~69-month average loan would put it
assert abs(payment(LOAN, APR, 69) - q3["new_pay"]) < 15                                      # $761 vs $773 (averages of many loans)
assert G19["fincos_2026Q3"]["financed"] < LOAN < EDMUNDS_Q3_2026_SECOND["financed"]           # three sources, same ballpark
for y, v in BLS_CE.items():
    assert v["veh_purchases"] >= v["new"] + v["used"], y                                      # other vehicles in the total
    assert abs(v["other_veh"] - (v["finance"] + v["maint"] + v["rent_lease_lic"] + v["insurance"])) <= 1, y   # BLS rounding
    if v["gas_fuels"] is not None:                                   # 2021-22: only "Gasoline" printed, so no full check
        assert abs(v["transport"] - (v["veh_purchases"] + v["gas_fuels"] + v["other_veh"] + v["public"])) <= 2, y
assert round(transport_share * 100, 1) == BLS_SHARES_2025["Transportation"]
assert round(sum(EIA_MONTHLY[2025]) / 12, 3) == 3.099 and abs(sum(EIA_MONTHLY[2025]) / 12 - EIA_ANNUAL[2025]) < 0.02   # monthly
assert abs(sum(EIA_MONTHLY[2021]) / 12 - EIA_ANNUAL[2021]) < 0.01                             # means ~ EIA's annual (weekly-weighted)
assert eia_peak_2026 == EIA_MONTHLY[2026][4]                                                   # May 2026

# ================================================================ asserts: what a narrator may say (fixes the rounding)
# --- the hook
assert HOOK_PAYMENT == 773 and round(HOOK_COST) == 1_072                    # "seven hundred seventy-three" / "one thousand seventy-two"
assert round(hook_ratio, 2) == 1.39                                          # "almost forty percent more"
assert round(HOOK_COST, -2) == 1_100 and HOOK_COST > 1_000                   # "over a thousand dollars a month" (NOT "about $1,000")
assert round(cash_during_loan) == 1_311                                      # optional: "about thirteen hundred in cash a month"
# --- AAA's parts
assert AAA_TOTAL == 12_863 and AAA_5Y == 64_315 and round(AAA_DAILY, 2) == 35.24       # "$35 a day"; "$64,315 over five years"
assert round(AAA_PER_MILE * 100) == 86                                                 # "86 cents a mile"
assert round(AAA_PARTS["Fuel"]) == 2_598 and round(AAA_PARTS["Maintenance, repair, tires"]) == 1_760
assert {k: round(v * 100, 1) for k, v in PART_SHARE.items()} == {
    "Depreciation": 34.4, "Fuel": 20.2, "Insurance": 16.3, "Maintenance, repair, tires": 13.7, "Finance charges": 9.2,
    "Licence, registration, taxes": 6.2}                                               # "about a third is depreciation"
assert round(PART_MONTHLY["Depreciation"], 2) == 368.50 and round(PART_MONTHLY["Insurance"], 2) == 174.83
assert AAA_DEP_5Y == 22_110 and round(AAA_DEP_5Y_SHARE_MSRP * 100) == 56              # "about $22,000 in five years"
assert AAA_CAT_RANGE == (9_259, 16_449) and round(AAA_CAT_RANGE[1] / AAA_CAT_RANGE[0], 2) == 1.78
assert (ms["Electric"]["fuel"], ms["Gas"]["fuel"], ms["Hybrid"]["fuel"]) == (712.50, 2_215, 1_436)
assert (ms["Electric"]["total"], ms["Gas"]["total"], ms["Hybrid"]["total"]) == (13_662, 10_582, 10_204)
# --- price of entry
assert round(atp_chg_19 * 100) == 31 and round(cpi_chg_19 * 100) == 31                  # "up about 31%; prices overall up about 31%"
assert round(ATP_2019_IN_2026_DOLLARS) == 50_932 and round(atp_real_chg_19 * 100, 1) == 0.3
assert round(ATP_2021_IN_2026_DOLLARS) == 56_742 and round(atp_real_chg_21 * 100) == -10   # "about 10% less than at the 2021 peak"
assert MSRP_NOV_2026 == 53_167 and USED_LISTING["Nov 2026"] == 26_955
# --- the loan
assert (q3["new_loan"], q3["new_rate"], q3["new_pay"], round(q3["new_term"], 1)) == (43_898, 6.36, 773, 69.3)
assert (q3["used_loan"], q3["used_rate"], q3["used_pay"]) == (28_358, 11.16, 551)
assert round(new_over_72, 1) == 35.5 and round(new_over_72_2024, 1) == 29.0 and round(new_over_60) == 69          # "about 7 in 10 longer than five years"
assert EXP_TERMS["new"][2026]["85+"] == 2.67                                           # "fewer than 3 in 100: over seven years"
assert round(EXP_PAY_DIST["Loan"]["$1,000+"]) == 19                                    # "about one in five"
assert round(pay_up_since_2019 * 100) == 40 and EXP_PAYMENT_Q3["new"][2019] == 553
assert {n: round(d["payment"]) for n, d in LOAN_GRID.items()} == {48: 1_038, 60: 856, 72: 735, 84: 649}
assert {n: round(d["interest"]) for n, d in LOAN_GRID.items()} == {48: 5_936, 60: 7_464, 72: 9_022, 84: 10_609}
assert round(extra_84_vs_48) == 4_673 and round(extra_72_vs_48) == 3_086 and round(pay_drop_84_vs_48) == 389
assert round(first_payment_interest, 2) == 232.66
assert round(LOAN_GRID[84]["interest"] / LOAN_GRID[48]["interest"], 2) == 1.79          # "almost 80% more interest"
assert LOAN_GRID[48]["payment"] > 1_000                                                # the 48-month payment is a $1,000+ payment
assert all(c["m84"] > 0 for c in CUSHION.values())                                     # above water on AVERAGE assumptions ...
assert round(min(c["m84"] for c in CUSHION.values())) == 3_510 and round(CUSHION[1]["m48"]) == 8_972   # ... but thin on 84 months
# --- depreciation
assert [round(KBB_YEAR_LOSS[y] * 100) for y in range(1, 6)] == [16, 12, 11, 9, 7]
assert ISEECARS["overall"][2026] == 41.8 and ISEECARS["avg_dollars"] == 16_571
# --- used vs new (ILLUSTRATION)
assert round(USED_PRICE) == 24_019 and [round(USED_LEFT[y] * 100, 1) for y in (6, 7, 8)] == [38.9, 33.7, 29.2]
assert round(USED_DEP_5Y) == 12_798 and round(DEP_SAVING) == 9_312
assert round(USED_FIN_5Y) == 6_316 and round(FIN_EXTRA) == 396
assert {m: round(v) for m, v in USED_5Y.items()} == {1.0: 55_401, 1.5: 59_800, 2.0: 64_199}
assert {m: round(v) for m, v in USED_GAP.items()} == {1.0: 8_914, 1.5: 4_515, 2.0: 116}
assert round(USED_GAP_MONTHLY[1.0]) == 149 and round(BREAKEVEN_REPAIR_MULT, 2) == 2.01   # "repairs about double -> no saving"
# --- set aside (ILLUSTRATION)
assert {k: round(v) for k, v in PER_100.items()} == {(0.0, 5): 6_000, (0.0, 10): 12_000, (0.04, 5): 6_630, (0.04, 10): 14_725,
                                                     (0.07, 5): 7_159, (0.07, 10): 17_308}
assert {r: round(v) for r, v in GAP_SET_ASIDE.items()} == {0.0: 8_914, 0.04: 9_849, 0.07: 10_636}
assert round(PICKUP_GAP_MONTHLY) == 599 and round(PICKUP_GAP_SET_ASIDE[0.04]) == 39_724
# --- 20/4/10 (rule of thumb, never advice)
assert round(rule_down) == 10_218 and round(rule_loan) == 40_873 and round(rule_payment) == 967
assert round(rule_income_payment_only, -3) == 116_000 and rule_income_all_costs == 128_630
assert rule_income_payment_only > ce["income_pre_tax"]                  # above the AVERAGE (mean) household pre-tax income, 2025
# --- budget
assert round(transport_share * 100, 1) == 16.5 and round(transport_monthly) == 1_124 and car_only == 12_293
assert round(car_only_share * 100, 1) == 15.0 and round(transport_share_2021 * 100, 1) == 16.4
assert round(aaa_vs_household_transport, 2) == 0.95 and round(aaa_vs_income * 100, 1) == 11.6
assert ce["insurance"] == 2_153 and ce["gas_fuels"] == 2_503 and ce["veh_purchases"] == 5_023
# --- fuel
assert round(eia_12m_to_may_2026, 2) == 3.29 and eia_nov_2026 == 3.820 and EIA_ANNUAL[2025] == 3.097
assert round(fuel_at_nov_price, -1) == 2_390

# ================================================================ title (<= 60 chars, the searchable question first)
TITLE_IDEA = "How Much Does a New Car Really Cost? $1,072 a Month"
# $1,072 = AAA's $1,071.92 (Your Driving Costs 2026, released 15 Sep 2026; 5 years, 75,000 miles). The working title's "About $1,000 a
# Month" understates it by 7%: use the true figure (or "Over $1,000"). Description must date it and give AAA's assumptions.
TITLE_ALTERNATES = [
    "True Cost of Owning a Car: $1,072 a Month, Not $773",       # payment (Experian Q3 2026) vs full cost (AAA 2026); hook = title
    "How Much Does a Car Really Cost? Over $1,000 a Month",       # the brief's phrase, with a true rounding
    "How Much Car Can I Afford? The $1,072-a-Month Math",         # the affordability search phrase
    "True Cost of Owning a New Car: $12,863 a Year",              # the AAA yearly figure
]
assert all(len(t) <= 60 for t in [TITLE_IDEA] + TITLE_ALTERNATES)
assert all(t.startswith(("How Much Does a", "True Cost of Owning", "How Much Car Can I Afford")) for t in [TITLE_IDEA] + TITLE_ALTERNATES)
assert round(AAA_MONTHLY) == 1_072 and HOOK_PAYMENT == 773 and AAA_TOTAL == 12_863           # every title figure is in this file

TIME_SENSITIVE = {
    "KBB average transaction price": "Latest = NOVEMBER 2026, $51,091 (Cox Automotive, released 9 Dec 2026; MSRP $53,167). December 2026 "
                                     "is due about 12 Jan 2027 and JANUARY 2027 about 10-12 Feb 2027 - days before airing; KBB also "
                                     "revises the previous month (October went $51,109 -> $51,108). Re-check coxautoinc.com on build "
                                     "day and on 12 Feb 2027; if newer, replace figure AND label. Wording: 'In November 2026, the "
                                     "average new vehicle sold for $51,091, by Kelley Blue Book's figures released 9 December 2026.' "
                                     "Never 'today' or 'right now'. The 2019 and 2021 points are as first published.",
    "Used listing price": "Cox Automotive, November 2026, $26,955 (released 11 Dec 2026); December data mid-January, January data "
                          "mid-February 2027. A listing (asking) price, not a sale price.",
    "Experian loan figures": "Q3 2026 (released 3 Dec 2026): $43,898 at 6.36%, 69.26 months, $773; 35.47% over 72 months; 19.08% of "
                             "new loan payments $1,000+. Q4 2026 is due around early March 2027 - AFTER airing, so these should still "
                             "be the latest; check experian.com/automotive on build day. Wording: 'in the third quarter of 2026, "
                             "according to Experian'.",
    "Edmunds (SECOND)": "Q3 2026 figures (released 1 Oct 2026; 84+ months 25.5%, $1,000+ 21.2%, $787, 7.0%) and negative equity (21 Oct "
                        "2026; 29.1%, $7,107). Edmunds' Q4 2026 numbers are due in January 2027, before airing. Edmunds refuses this "
                        "machine: if used, label 'Edmunds data as reported by ...', or leave out (Experian's READ figures cover the "
                        "same points).",
    "Fed G.19": "Released 7 Dec 2026 (Oct data; bank new-car rates to Q3 2026; $1,592.0 billion of car loans at Q3 2026). Next: about 8 "
                "Jan 2027 and about 5 Feb 2027 (Dec data, Q4 2026 rates and the year-end loan total) - before airing.",
    "CPI": "November 2026 (BLS, 10 Dec 2026): all items +3.7% over 12 months, gasoline +22.2%, new vehicles +0.8%, used -4.9%, repairs "
           "+6.5%. December 2026 CPI about 13 Jan 2027; January 2027 CPI about 10-11 Feb 2027. The 'in November 2026 dollars' "
           "conversions use the Nov 2026 index and stay valid with that label.",
    "Gasoline": "EIA (release 29 Dec 2026): Nov 2026 $3.820; Dec 2026 $3.375 (partial, weekly data to 28 Dec). EIA updates weekly; the "
                "2026 annual average appears from 5 Jan 2027. Say 'in November 2026, regular gasoline averaged $3.82 a gallon (EIA)'. "
                "AAA's study assumed $4.152.",
    "AAA Your Driving Costs": "2026 edition (15 Sep 2026) stays the latest until about Sep 2027. Say 'AAA's 2026 study'.",
    "BLS Consumer Expenditure Survey": "2025 data (released 29 Oct 2026) stay the latest until autumn 2027. Say 'in 2025'.",
    "Census commuting": "ACS 2025 1-year estimates; next (2026) in autumn 2027.",
}

LEFT_OUT = """
POLITICS: tariff and trade-policy debates (news pages read today carried tariff headlines beside the car data), fuel-economy rule
  changes (Edmunds' Q3 release mentions "newly announced changes to federal fuel economy requirements"), EV tax credits and their
  expiry, interest-rate policy and the people who set it, any president, party, official or agency head by name - OUT. If a price moved,
  give dates and figures only ("gasoline averaged $2.81 in January 2026 and $4.48 in May 2026 (EIA)"), no cause; "the government" with
  dates if ever needed.
BRANDS, MODELS AND RANKINGS: iSeeCars' top-25 best/worst lists and every model named in it; KBB's brand remarks and "Cost to Own"
  awards; Cox's brand and model ATPs (the manufacturer/make tables); which make has the highest payment; "best cars to buy" - OUT. The
  film uses category averages only (small sedan, SUV, pickup; EV / gas / hybrid as AAA's own categories).
DEALERS, LENDERS, INSURERS, APPS, DATA FIRMS: AAA's car-buying program, AAA as a lender in its pre-approval tip, AAA's repair network;
  Experian's market-share tables (banks, captives, credit unions), its refinance-saving figures by lender type ("credit unions offered
  the largest payment difference ..."), Vincentric; the four insurance comparison sites and a credit bureau's insurance blog behind the
  $2,100-$2,900 range; the lenders' and apps' pages that describe "20/4/10" - OUT. Naming a lender TYPE as a better choice would read
  as a recommendation.
UNSOURCED OR WEAK CLAIMS: "a new car loses 10% (or 20%) the moment you drive it off the lot" (not in any source read; KBB's own year-1
  figures are 16% in its table and "about 20% or more" in its FAQ); "cars are the worst investment"; "never buy new"; "always buy
  used"; "lease vs buy" verdicts; "a car payment should be X% of take-home pay" as a rule with no source; Edmunds' 70.5-month term and
  $5,554 down payment (search snippet only); the originally published Nov 2025 ATP ($49,814, SECOND).
FORECASTS: Cox's 2026-2027 sales forecasts, Manheim's year-end outlook, KBB analysts' "anticipate pressure" lines, expected rates or
  prices for 2027 - OUT.
NOT COMPARABLE, SO NOT COMPARED: AAA 2026 vs AAA 2025 ("costs rose $1,286") - AAA says methodology changed (7 categories now, 9 then):
  OUT as a trend. AAA's EV/hybrid subset vs its overall average - AAA says not comparable: shown only side by side within a category.
  BLS "other vehicle expenses" 2024 -> 2025 (+13.3%) - partly a change in BLS's source (its own footnote): OUT as a trend.
SHAMING RISKS: Experian's growth in subprime and deep-subprime lending, delinquency rates, the negative-equity buyers' profile,
  comparisons of "who" buys pickups or luxury cars - OUT. Negative equity appears only as the 152 Short's dated figure.
DETAIL THAT ADDS NOISE: lease payments and lease share (the film is about owning); refinancing; state-by-state costs and taxes (the
  AAA calculator does this per state - not shown, no app/tool plug); the G.19 revolving-credit lines; Cox's EV incentive and Tesla
  figures; Experian's EV/hybrid share of financing; CPI motor vehicle insurance (BLS printed no 12-month change for Nov 2026).
GLOBAL: no conversions to other currencies and no other countries' car costs were researched - none may be added. India car
  history belongs to L038 and the Nano Shorts.
"""

CARE = """
NO ADVICE AS INSTRUCTIONS. No "buy used", "don't lease", "take 48 months", "put 20% down", "get pre-approved", "refinance", "keep your
  car longer". No brand, dealer, lender, insurer, data app or tool named, shown or recommended (sources are named only as sources:
  AAA, Kelley Blue Book / Cox Automotive, Experian, Edmunds, the Fed, BLS, EIA, Census, iSeeCars). The closing offers general habits
  and questions. "For education only. Not financial advice." on screen at the end and in the description.
NO SHAMING. Nobody's car, loan, payment or choice is mocked. Pickups and SUVs carry people, tools and work; EVs cut fuel bills; a long
  loan can be the only way to afford a needed car (Edmunds said as much). Say what the numbers cost, never what people "should have"
  done. Negative equity and $1,000 payments are facts about averages, not verdicts.
AVERAGES ARE AVERAGES - WITH THEIR ASSUMPTIONS. AAA's $12,863 = a NEW car, 34 top-selling models in 7 categories, 15,000 miles a year
  for 5 years, full-coverage insurance for a driver under 65 with 6+ years' experience and no accidents in a suburb or city, a 5-year
  loan with 15% down, national-average taxes and fees, gas at $4.152. Say at least "a new car, over five years and 75,000 miles"
  whenever it is on screen. AAA: "Actual driving costs vary based on driving habits, location, operating conditions, and other
  factors." Its own range: $9,259 (small sedan) to $16,449 (half-ton pickup); at 10,000 miles a year $10,992, at 20,000 $14,799.
TWO DIFFERENT BASKETS. AAA's sales-weighted MSRP ($39,376, 34 models, no luxury) is not KBB's transaction price ($51,091, every new
  vehicle sold incl. luxury, before incentives, taxes and fees). Never put them in one sum; never say "AAA assumes a $51,000 car".
PAYMENT vs COST - NOT ADDED. The $773 payment (principal + interest) and AAA's $1,072 (depreciation + interest + running costs) are two
  different measures of two different samples. The hook contrasts them; it never adds them. The optional "about $1,311 in cash a
  month" (payment + AAA fuel, insurance and repairs) must be labelled COMPUTED, mixing Experian and AAA, taxes left out.
AAA'S FUEL ASSUMPTION. AAA's text says gas "averaged $4.152" (release: "at the time of the study"; fact sheet: "a 12-month period
  ending 5/26"). EIA's monthly averages for June 2025 - May 2026 average about $3.29 (COMPUTED); EIA's April and May 2026 averages
  were $4.10 and $4.48, and November 2026 $3.82. So say "AAA priced fuel at $4.15 a gallon"; do not call it a 12-month average on
  screen. At November's $3.82 the fuel line would be roughly $2,390 instead of $2,598 (ILLUSTRATION, assumes fuel cost scales with
  the gas price) - the total barely moves (about -1.6%).
DEPRECIATION HONESTLY. It is a real cost paid when the car is sold or traded (or written off), not a monthly bill. Sources differ by
  method: KBB's table (value left 84/72/61/52/45% after years 1-5; its text says both "about 55%" and, in its FAQ, "about 60%" in five
  years), iSeeCars 41.8% after five years (asking prices of 5-year-old cars vs inflation-adjusted MSRP, sold Mar 2025 - Feb 2026;
  models from 9.6% to 63.1%), AAA's $22,110 over five years (about 56% of its average MSRP; AAA uses actual purchase prices). Show the
  spread; never one number as "the" truth. The 068/111 Short's $14,311 is KBB's table on the October 2026 ATP.
LOAN MATHS. Same APR for every term is an ILLUSTRATION (real rates vary by term, credit and lender; the Fed's bank survey shows 72-month
  rates no higher than 60-month ones in 2026). Formula shown once: payment = P x r / (1 - (1 + r)^-n), r = APR / 12. No fees, taxes or
  add-ons financed. The average payment ($773) is an average of many different loans - it does not have to equal the payment on the
  average loan ($761 over 69 months).
USED vs NEW IS AN ILLUSTRATION. Every assumption in the description (price = 61% of AAA's MSRP; value beyond year 5 at KBB's year-5
  pace; Experian's average used rate 11.16% vs AAA's new-car finance; insurance, fees and fuel held equal; repairs at 1x / 1.5x / 2x
  AAA's new-car rate). Its honest result: depreciation is the used car's big saving (about $9,300 over five years here); a higher loan
  rate (+$396) and higher repairs eat into it; at double the repair cost the gap is gone. Never "used always saves $X".
OPPORTUNITY COST. "Set aside instead" = ILLUSTRATION with ASSUMED rates (0%, 4%, 7% a year), stamped "not a forecast, not advice";
  show the 0% line so viewers see most of the pile is the money itself. Not a recommendation of any account or investment.
RULES OF THUMB. "20/4/10" is attributed as "a commonly cited rule of thumb"; versions differ (payment-only vs all costs; gross vs take-
  home). The computed check (payment about $967 -> about $116,000 gross income for the payment-only version; $128,630 counting AAA's
  full cost) is an ILLUSTRATION on averages, compared with the MEAN household pre-tax income ($110,847, BLS 2025 - mean, not median).
  Never the channel's advice.
A CAR CAN EARN ITS COST. 69.8% of US workers drove alone to work in 2025 and 3.8% took public transport (Census ACS): for many, a car
  is how income is earned. The film compares costs; it never says cars are a waste.
BLS vs AAA. BLS = cash spent by the average household (all consumer units, 1.9 vehicles, new and old, many with no purchase that
  year; vehicle purchases as net outlay when bought). AAA = the full economic cost of one new car. Compare only with that explanation
  ("one new car, by AAA's measure, costs about as much as the average household spends on all its transport").
NOMINAL vs REAL. All dollar figures are nominal (of their date). "In November 2026 dollars" only where CPI-U was applied (the 2019 and
  2021 ATPs). Experian's "$698 in today's dollars" is Experian's own adjustment.
DATES ON EVERY "TODAY" FIGURE: "Kelley Blue Book, November 2026 (released 9 Dec 2026)"; "Experian, Q3 2026 (released 3 Dec 2026)";
  "AAA's 2026 study (15 Sep 2026)"; "BLS, 2025 (released 29 Oct 2026)"; "EIA, November 2026". See TIME_SENSITIVE.
US FIRST, GLOBAL VIEWERS. All figures are US dollars and US data. Say so once; the method (list every part of the cost, per month and
  per mile) travels, the dollar amounts do not. No conversions.
VOICE. "AAA" spoken "Triple A"; "APR" as "A-P-R" (or "interest rate"); "MSRP" as "sticker price"; "EIA" as "the Energy Information
  Administration"; "BLS" as "the Bureau of Labor Statistics"; "Experian" (check the voice: ex-PEER-ee-un); numbers as words in `spoken`;
  "US" not "U.S.".
"""

STORY = """
Hook + six chapters, ~1,300-1,600 words, facts only from this file. Spine: the number people shop by (the monthly payment) is not the
number they pay (the full cost). AAA's full cost of an average new car is $1,072 a month - and its biggest part never arrives as a bill.

HOOK (<= 40 s). Frame 0: two bars on one axis, "$773" (average new-car loan payment, Experian, Q3 2026) and "$1,072" (full monthly cost
of owning and running an average new car, AAA 2026), tag "two different measures". Voice: the payment people look at vs what AAA says
the car really costs per month - nearly 40% more - and "about a third of it never shows up on a bill."
Promise: every part of the cost, the price of getting in, what the loan really charges, where it sits in a household budget, and the
used-vs-new maths with every assumption on screen.
OPEN LOOP A: "The biggest cost of owning a car has no bill, no due date and no reminder." (pays ch. 3: depreciation)
OPEN LOOP B: "Stretching a loan makes the payment smaller. What does it make bigger?" (pays ch. 4)
OPEN LOOP C: "And is a used car really cheaper? The maths is closer than most people think." (pays ch. 5)

1. THE PRICE OF GETTING IN. The average new vehicle sold for $51,091 in November 2026 (KBB, released 9 Dec 2026; sticker $53,167).
   December 2019: $38,948; December 2021: $47,077 - up 31% in dollars since 2019. Twist: prices overall rose 31% too (CPI-U), so in
   November 2026 dollars the 2019 car cost $50,932 - level; the 2021 peak was $56,742. The price kept pace; what changed is how it is
   paid (payments up 40% since Q3 2019: $553 -> $773). Used: the average LISTING price was $26,955. Loop: "So what does a car cost once
   you drive it away?"

2. THE WHOLE BILL, IN PARTS (AAA 2026: new car, 5 years, 75,000 miles). $12,863 a year = $1,072 a month = $35 a day = 86 cents a mile.
   Build the stack part by part: insurance $2,098 (full coverage, AAA's driver profile), fuel $2,598 (at AAA's $4.15 a gallon; EIA's
   November 2026 average was $3.82), maintenance and tires $1,760, finance charges $1,184, licence/registration/taxes $802 - and leave
   a blank block: $4,422. Range: small sedan $9,259 to half-ton pickup $16,449; 10,000 miles a year $10,992, 20,000 $14,799. EV vs gas
   vs hybrid (AAA's medium sedans): fuel $713 vs $2,215 vs $1,436, total $13,662 vs $10,582 vs $10,204 - the fuel saving is real, but
   another part decides. Loop: "What is the blank block?"

3. THE COST WITH NO BILL (pays A). Depreciation: $4,422 a year in AAA's study, $22,110 over five years - 34% of the total, the largest
   part. KBB's average table: 84% of the value left after a year, 72% after two (the Short's $14,311), 61% after three, 45% after five.
   Other measures differ: iSeeCars 41.8% lost after five years (asking prices; 9.6% to 63.1% by model). It is paid when the car is sold
   or traded - the gap between the price and what it fetches. Loop: "And most buyers pay it with borrowed money."

4. THE LOAN (pays B). Experian, Q3 2026: average new loan $43,898 at 6.36% for 69 months, $773 a month (used: $28,358 at 11.16%, $551).
   35.5% of new loans now run longer than six years (29.0% two years earlier); 19 in 100 new-car loan payments are $1,000+. The same
   average loan: 48 months $1,038 a month, $5,936 interest; 72 months $735, $9,022; 84 months $649, $10,609 - $389 a month less,
   $4,673 more interest. The value line vs the balance line (ILLUSTRATION): on 84 months the cushion stays thin for years; when the car
   is traded early, the gap can roll into the next loan - Edmunds: 29.1% of trade-ins underwater, $7,107 on average (Q3 2026; the 152
   Short). Loop: "So where does all this sit in a real household's money?"

5. THE BUDGET AND THE USED-CAR QUESTION (pays C). BLS 2025: transportation is 16.5% of household spending ($13,492, $1,124 a month) -
   second only to housing (33.9%); the average household has 1.9 vehicles. AAA's ONE new car ($12,863) is about what the average
   household spends on ALL its transport. Used vs new, same five years (ILLUSTRATION, every assumption on screen): $64,315 new vs
   $55,401 for a 3-year-old - $9,312 less depreciation, $396 more interest; if repairs run 50% higher the gap halves ($4,515); at double,
   it is gone. Set aside instead (ILLUSTRATION): $149 a month for five years = $8,914 (about $9,849 at an assumed 4%); per $100 a month
   for ten years: $12,000, about $14,725 at 4%. Loop: "So what can anyone honestly take from all this?"

6. HONEST LIMITS, AND WHAT YOU CAN TAKE. Averages hide wide ranges (region, driver, model, miles). A car can earn its cost: 69.8% of
   workers drive alone to work, 3.8% take transit (Census 2025). Rules of thumb exist - "20/4/10" (attributed, versions differ); on
   today's averages its payment-only version points to about $116,000 of gross income (ILLUSTRATION). Habits and questions, not
   instructions: look at the total cost, not the payment; ask the total interest for each term; ask what the car will be worth when
   the loan ends; get the insurance figure before deciding; count the per-mile cost of your own miles; decide how long you will keep
   it. For education only. END: pull back to the hook's two bars, now with the six coloured parts inside the $1,072.
"""

PHOTOS = """
Freely licensed leads only (CC BY, CC BY-SA, CC0, public domain). Nothing downloaded for this file. Openverse refused this machine
(429, throttled ~19 hours) and the Commons API refused (429): the Commons category and file pages below were read through the page
tool (READ*). tools/fetch_photo.py takes only CC BY / CC0 / PD: the CC BY-SA leads need the film agent's care (credit + same licence in
credits.md). LOOK at every file before use: no identifiable private person as the subject, no car-maker logo or badge as the hero, no
dealer name, no ads, no readable licence plates, no old prices that could pass for current ones.
ALREADY IN THE REPO (assets/photos/, 178 credited photos; looked at today):
- car_showroom_interior.jpg - "Inside the New Car Showroom", mercedes818, CC BY 2.0 (flickr.com/photos/60008550@N08/8345921563). Bright
  showroom, several cars; badges small - crop them, keep it wide. Usable for "the price of getting in". (102's thumbnail photo.)
- car_lot_buy_here_pay_here.jpg - "Car Dealership on Western Ave", David Hilowitz, CC BY 2.0 (flickr.com/photos/12176869@N00/4116113589).
  Big "BUY HERE PAY HERE" sign: it names a specific kind of dealer-lender - AVOID as a hero (reads as shaming / a lender type); at most
  a blurred background. (031's thumbnail; 111 used a "used-car lot" by the same author.)
- car_dealership_new_cars.jpg - Phillip Pessar, CC BY 2.0: a NAMED dealership with car-maker logos - AVOID (dealer + brand as hero).
- gas_station_price_sign.jpg - Tate Nations, CC BY 2.0: an oil-company logo and a 2011 price ($3.79) - AVOID (brand; an old price that
  could be mistaken for a current one).
NEW LEADS (Commons file pages, licences read):
- https://commons.wikimedia.org/wiki/File:Trafficjam.jpg - U.S. Census Bureau, PUBLIC DOMAIN (work of a federal employee; PD-USGov-
  DOC-Census), 1,600 x 1,200, "Traffic jam", US, c. 2003. For "a car can earn its cost" / commuting. Check plates (blur if readable);
  the cars are 2003 models - use as generic traffic, not "today".
- https://commons.wikimedia.org/wiki/File:Unleaded_gasoline_pump.jpg - UnifiedFunctionality, CC BY-SA 3.0, 29 Jun 2026, 2,983 x 2,983,
  "Close up of a non commercial unleaded gasoline pump with a rotary counter" (Vallejo, California). No brand named - check. Fuel chapter.
- https://commons.wikimedia.org/wiki/File:Gas_Station_Pump_Five_Octane_Ratings.jpg - Bobak Ha'Eri, CC BY-SA 2.5, 3 Sep 2006, 1,374 x
  1,200, "A gas station featuring five octane ratings". Check for a station brand and old prices before use.
- https://commons.wikimedia.org/wiki/File:Lono_Avenue_Value_Center_Used_Car_Lot.JPG - anonymous uploader, CC BY-SA 3.0, 10 Jun 2010,
  3,296 x 2,472, "A selection of used cars for sale, with red and yellow price tags" (Maui). Used-car chapter; models identifiable but
  no badge as hero - crop; price tags are 2010 (don't let them read as data).
- https://commons.wikimedia.org/wiki/File:Used_car_dealership_Summer_Ave_Memphis_TN.jpg - Thomas R Machnitzki, CC BY 3.0 / GFDL (dual),
  20 Feb 2011, 1,024 x 1,371, "Used car dealership sign on Summer Avenue". Check the sign text: if it names the business, AVOID.
- Not used: Commons categories of dealerships are almost all branded (named dealers, car-maker logos); "Parking lots in the United
  States" had no suitable wide shot of rows of cars.
DRAW, DON'T PHOTOGRAPH (most of this film): the two hook bars; the six-part cost stack and per-day/per-mile counters; the AAA category
  bars; the ATP bars with inflation ghosts; the 48/60/72/84 payment-vs-interest pairs; Experian's term-length stacks and the 100-cell
  $1,000+ grid; the value-vs-balance lines; the used-vs-new stacked bars; the set-aside piles; the BLS budget square; an odometer /
  fuel gauge / window-sticker style card may show ONLY figures from this file (generic drawings, no brand, labelled as drawings).
  A RECREATION card may quote only words in this file (e.g. AAA's "Actual driving costs vary..." sentence), labelled RECREATION; no
  AAA / KBB / Experian logo, no fake loan contract or statement.
"""
# ===================================================================================================================
# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================
# ===================================================================================================================

# ======================================================================================================================
# ============================== THE FILM BLOCK (stage 1, 2 Jan 2027 UTC): everything the film shows or says ===========
# Built ONLY from the MODEL BLOCK above (no new research). Every string that carries a figure is computed and asserted
# here; chapters read them as F.NAME. Later stages add their own blocks below this one (above the "later stages" line).
# ======================================================================================================================

_DOC = " ".join(__doc__.split())          # the docstring with its line breaks closed up (quotes span lines)
_SRC_TEXT = " ".join((CARE + LEFT_OUT + STORY + PHOTOS).split())


def usd(n, d=0):
    """'$51,091'; d=2: '$1,071.92'; negative: '−$389'"""
    s = f"{abs(n):,.{d}f}"
    return ("−" if n < 0 else "") + "$" + s


def pct(x, d=0):
    """'34%' from a fraction"""
    return f"{x * 100:.{d}f}%"


_MON = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
_DAY = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]


def dmy(d, day=False):
    """'9 DEC 2026' (day=True: 'WED 9 DEC 2026')"""
    s = f"{d.day} {_MON[d.month - 1]} {d.year}"
    return (_DAY[d.weekday()] + " " + s) if day else s


def my(label):
    """'Nov 2026' -> 'NOV 2026'"""
    return label.upper()


assert usd(51_091) == "$51,091" and usd(AAA_MONTHLY, 2) == "$1,071.92" and usd(-389) == "−$389" and pct(0.344) == "34%"
assert dmy(ATP["Nov 2026"]["released"]) == "9 DEC 2026" and dmy(AIR_DATE, True) == "WED 17 FEB 2027"
assert dmy(EXPERIAN_RELEASED) == "3 DEC 2026" and dmy(AAA_RELEASED) == "15 SEP 2026" and dmy(BLS_CE_RELEASED) == "29 OCT 2026"

# ---------------------------------------------------------------- honesty labels (on screen)
EDUCATION = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
COMPUTED = "COMPUTED"
ILLUSTRATION = "ILLUSTRATION"
RECREATION = "RECREATION · REAL WORDS"
US_ONLY = "US FIGURES ONLY"
NOT_ADVICE_SET_ASIDE = "ILLUSTRATION · NOT A FORECAST · NOT ADVICE"    # the set-aside piles (VI)
AAA_ASSUME = f"NEW CAR · {AAA_YEARS} YEARS · {AAA_MILES:,} MILES"            # EVERY time $12,863 / $1,072 is on screen (CARE)
assert AAA_ASSUME == "NEW CAR · 5 YEARS · 75,000 MILES"

# ---------------------------------------------------------------- the dated labels (THE DATE RULE: every "today" figure)
SRC_KBB = f"KBB · NOV 2026 · AS FIRST PUBLISHED {dmy(ATP['Nov 2026']['released'])}"      # on the $51,091 EVERY time
SRC_KBB_19 = f"KBB · DEC 2019 · AS FIRST PUBLISHED {dmy(ATP['Dec 2019']['released'])}"
SRC_KBB_21 = f"KBB · DEC 2021 · AS FIRST PUBLISHED {dmy(ATP['Dec 2021']['released'])}"
SRC_EXP = f"EXPERIAN · Q3 2026 · RELEASED {dmy(EXPERIAN_RELEASED)}"
SRC_AAA = f"AAA · YOUR DRIVING COSTS 2026 · {dmy(AAA_RELEASED)}"
SRC_BLS = f"BLS · 2025 · RELEASED {dmy(BLS_CE_RELEASED)}"
SRC_EIA = "EIA · NOV 2026"
SRC_ACS = "CENSUS ACS · 2025"
SRC_COX = "COX AUTOMOTIVE · NOV 2026 · AS FIRST PUBLISHED 11 DEC 2026"
SRC_CPI = "COMPUTED · CPI-U, NOV 2026 DOLLARS"
SRC_DEP_KBB = "KBB CAR DEPRECIATION PAGE · READ 1 JAN 2027"
SRC_ISC = "ISEECARS · MARCH 2026 · ASKING PRICES"
assert SRC_KBB == "KBB · NOV 2026 · AS FIRST PUBLISHED 9 DEC 2026"
assert SRC_KBB_19 == "KBB · DEC 2019 · AS FIRST PUBLISHED 3 JAN 2020" and SRC_KBB_21 == "KBB · DEC 2021 · AS FIRST PUBLISHED 11 JAN 2022"
assert SRC_EXP == "EXPERIAN · Q3 2026 · RELEASED 3 DEC 2026" and SRC_AAA == "AAA · YOUR DRIVING COSTS 2026 · 15 SEP 2026"
assert SRC_BLS == "BLS · 2025 · RELEASED 29 OCT 2026"
assert "Dec. 11, 2026" in _DOC and "The average used-vehicle listing price was $26,955 in November" in _DOC      # SRC_COX's date

# ---------------------------------------------------------------- THE UNITS
UNIT = "1 TAPE SEGMENT = $100 A MONTH"          # the floor-marking tape: a printed joint every $100 (monthly figures)
SEG = 100.0
UNIT_PRICE = "PRICE TAPE · $0 – $60,000"         # the price of the car (a different axis: no segments)

# ---------------------------------------------------------------- the six parts of AAA's cost (colours = tape colours)
# order on the $1,072 tape (left -> right); depreciation LAST (the dashed block with no bill until III names it)
PART_ORDER = ("Insurance", "Fuel", "Maintenance, repair, tires", "Finance charges", "Licence, registration, taxes", "Depreciation")
PART_LABEL = {"Insurance": "INSURANCE", "Fuel": "FUEL", "Maintenance, repair, tires": "MAINTENANCE + TIRES",
              "Finance charges": "LOAN INTEREST", "Licence, registration, taxes": "LICENSE + TAXES", "Depreciation": "DEPRECIATION"}
assert set(PART_ORDER) == set(AAA_PARTS) and abs(sum(PART_MONTHLY.values()) - AAA_MONTHLY) < 0.05
DEP_FROM = sum(PART_MONTHLY[k] for k in PART_ORDER[:-1])             # where the dashed depreciation block starts on the tape
assert round(DEP_FROM, 2) == 703.46 and round(PART_MONTHLY["Depreciation"], 2) == 368.50

# ---------------------------------------------------------------- the chapters (J boards: numeral, title, sub)
CHAPTERS = {
    1: ("I", "THE PRICE OF ENTRY", "KBB · CPI-U · EXPERIAN"),
    2: ("II", "THE WHOLE BILL", "AAA 2026 · SIX PARTS"),
    3: ("III", "THE COST WITH NO BILL", "DEPRECIATION"),
    4: ("IV", "THE LOAN", "EXPERIAN · Q3 2026"),
    5: ("V", "THE BUDGET · USED OR NEW", "BLS 2025 · ILLUSTRATION"),
    6: ("VI", "WHAT YOU CAN TAKE", "LIMITS · QUESTIONS"),
}
# U boards (the payoff written on as a chapter closes): kicker, line, accent line. Stage 1's DRAFTS for II-VI: a later stage
# overrides its own with PAYOFF_OVERRIDE.update({n: (...)}) in its block (scene.py reads both).
PAYOFF = {
    1: ("CLOSED · I · THE PRICE OF ENTRY", f"{usd(ATP_LATEST)} · ABOUT LEVEL WITH 2019, REAL TERMS", "THE PAYMENT ROSE ABOUT 40%"),
    2: ("CLOSED · II · THE WHOLE BILL", f"{usd(AAA_TOTAL)} A YEAR · {AAA_ASSUME}", "ONE BLOCK HAS NO BILL"),
    3: ("CLOSED · III · THE COST WITH NO BILL", f"DEPRECIATION · {usd(W['dep'])} A YEAR · ABOUT 1/3", "ANSWER A: PAID WHEN IT'S SOLD"),
    4: ("CLOSED · IV · THE LOAN", f"84 MONTHS: {usd(pay_drop_84_vs_48)} LESS A MONTH", f"ANSWER B: {usd(extra_84_vs_48)} MORE INTEREST"),
    5: ("CLOSED · V · BUDGET · USED OR NEW", "ONE NEW CAR ≈ A HOUSEHOLD'S TRANSPORT", "ANSWER C: CLOSER THAN IT LOOKS"),
    6: ("CLOSED · VI · WHAT YOU CAN TAKE", "AVERAGES, DATED · QUESTIONS, NOT RULES", "FOR EDUCATION ONLY"),
}
PAYOFF_OVERRIDE = {}
assert PAYOFF[1][1] == "$51,091 · ABOUT LEVEL WITH 2019, REAL TERMS" and PAYOFF[3][1] == "DEPRECIATION · $4,422 A YEAR · ABOUT 1/3"
assert PAYOFF[4][1] == "84 MONTHS: $389 LESS A MONTH" and PAYOFF[4][2] == "ANSWER B: $4,673 MORE INTEREST"
LEGEND = (UNIT, "EVERY FIGURE DATED · US DATA", "FOR EDUCATION ONLY")

# ====================================================================== CHAPTER I (stage 1): every on-screen string
# ---------------------------------------------------------------- 1A the hook (lines 1-8): two tapes on ONE linear axis from $0
A_HEAD = "PER MONTH"
A_AXIS_MAX = 1_100                                              # the tape measure: $0 .. $1,100, a tick every $100
A_TICKS = [(v, usd(v)) for v in range(0, A_AXIS_MAX + 1, 200)]
A_PAY_LABEL = "MONTHLY LOAN PAYMENT"                            # rule 5: line 1 says "the average new-car loan payment"
A_PAY = HOOK_PAYMENT                                            # $773 (Experian, Q3 2026)
A_PAY_FIG = usd(A_PAY)
A_PAY_SRC = SRC_EXP
A_COST_LABEL = "ALL-IN COST · NEW CAR"                          # rule 5: line 3 says "the full cost of owning and running"
A_COST = round(HOOK_COST, 2)                                    # $1,071.92 (AAA 2026) -> "$1,072"
A_COST_FIG = usd(HOOK_COST)
A_COST_SRC = SRC_AAA
A_ASSUME = AAA_ASSUME
A_NOTSUM = "TWO DIFFERENT MEASURES · NOT A SUM"                 # line 6 says "they measure different things ... never added"
A_RATIO = f"≈ {hook_ratio:.2f} ×"                              # line 7 "almost forty percent more"
A_RATIO_SUB = f"{usd(HOOK_COST)} ÷ {usd(HOOK_PAYMENT)} · {COMPUTED}"
A_THIRD = "≈ 1/3 · NO BILL"                                     # line 8 "about a third of it never arrives as a bill"
A_THIRD_SUB = f"{pct(PART_SHARE['Depreciation'])} OF THE COST · WHAT IS IT?"
assert (A_PAY_FIG, A_COST_FIG, A_RATIO) == ("$773", "$1,072", "≈ 1.39 ×") and A_RATIO_SUB == "$1,072 ÷ $773 · COMPUTED"
assert A_THIRD_SUB == "34% OF THE COST · WHAT IS IT?"
assert round(PART_SHARE["Depreciation"] * 3, 2) == 1.03                 # 34.4% = "about a third"

# ---------------------------------------------------------------- 1B the open questions (lines 9-12)
B_HEAD = "THREE QUESTIONS"
LOOPS = [("A", "THE COST", "WITH NO BILL?", "ANSWER: CHAPTER III"),
         ("B", "SMALLER PAYMENT,", "BIGGER WHAT?", "ANSWER: CHAPTER IV"),
         ("C", "USED:", "REALLY CHEAPER?", "ANSWER: CHAPTER V")]
B_US = "US DATA ONLY · EVERY FIGURE DATED · EVERY SOURCE SHOWN"
B_NEXT = "NEXT: I · PRICES, 2019 – 2026"

# ---------------------------------------------------------------- 1C the price (lines 13-16): KBB ATP, three dated points
C_HEAD = "THE PRICE OF ENTRY"
C_SUB = "KBB AVERAGE TRANSACTION PRICE · NEW · BEFORE INCENTIVES, TAXES, FEES"
C_AXIS_MAX = 60_000
C_TICKS = [(v, "$0" if v == 0 else f"${v // 1000}K") for v in range(0, C_AXIS_MAX + 1, 10_000)]
C_ROWS = [("DEC 2019", ATP["Dec 2019"]["usd"], SRC_KBB_19), ("DEC 2021", ATP["Dec 2021"]["usd"], SRC_KBB_21 + " · THEN A RECORD"),
          ("NOV 2026", ATP["Nov 2026"]["usd"], SRC_KBB)]
C_UP = f"+{atp_chg_19 * 100:.0f}% IN DOLLARS · {COMPUTED}"
assert [usd(v) for _l, v, _s in C_ROWS] == ["$38,948", "$47,077", "$51,091"] and C_UP == "+31% IN DOLLARS · COMPUTED"
assert "incentives" in _DOC and "do not include applied consumer incentives" in _DOC          # C_SUB
assert "$38,948 in December 2019" in _DOC and "December 2021 to reach $47,077" in _DOC and "the November ATP was $51,091" in _DOC

# ---------------------------------------------------------------- 1D real terms (lines 17-19): the same three, in Nov 2026 dollars
D_HEAD = "IN NOV 2026 DOLLARS"
D_CPI = f"ALL PRICES +{cpi_chg_19 * 100:.0f}% · CPI-U, DEC 2019 → NOV 2026"
D_ROWS = [("DEC 2019", ATP["Dec 2019"]["usd"], ATP_2019_IN_2026_DOLLARS), ("DEC 2021", ATP["Dec 2021"]["usd"], ATP_2021_IN_2026_DOLLARS),
          ("NOV 2026", ATP_LATEST, float(ATP_LATEST))]
D_LEVEL = f"ABOUT LEVEL · {atp_real_chg_19 * 100:+.1f}%"
D_BELOW = f"≈ 10% BELOW THE 2021 PEAK · {atp_real_chg_21 * 100:+.1f}%"
D_SRC = SRC_CPI
D_KEY = "SOLID = DOLLARS OF THE DAY · STRIPED = INFLATION ADDED"
assert D_CPI == "ALL PRICES +31% · CPI-U, DEC 2019 → NOV 2026"
assert [usd(r) for _l, _n, r in D_ROWS] == ["$50,932", "$56,742", "$51,091"]
assert D_LEVEL == "ABOUT LEVEL · +0.3%" and D_BELOW == "≈ 10% BELOW THE 2021 PEAK · -10.0%"

# ---------------------------------------------------------------- 1E the payment then and now (lines 20-21), monthly tape
E_HEAD = "THE MONTHLY PAYMENT"
E_ROWS = [("Q3 2019", EXP_PAYMENT_Q3["new"][2019]), ("Q3 2026", EXP_PAYMENT_Q3["new"][2026])]
E_UP = f"+{pay_up_since_2019 * 100:.0f}% · {COMPUTED} · NOMINAL"
E_SRC = "EXPERIAN · Q3 2026 REPORT · RELEASED 3 DEC 2026"
assert [usd(v) for _l, v in E_ROWS] == ["$553", "$773"] and E_UP == "+40% · COMPUTED · NOMINAL"

# ---------------------------------------------------------------- 1F used, and the turn (lines 22-23)
F_HEAD = "A USED CAR"
F_USED = USED_LISTING["Nov 2026"]
F_USED_LABEL = "AVERAGE ASKING PRICE · USED"
F_USED_SRC = SRC_COX
F_NEW_GHOST = f"NEW · {usd(ATP_LATEST)} · KBB, NOV 2026"
F_NOTE = "A LISTING IS AN ASKING PRICE, NOT A SALE PRICE"
F_NEXT = "NEXT: II · THE WHOLE BILL"
assert usd(F_USED) == "$26,955" and F_NEW_GHOST == "NEW · $51,091 · KBB, NOV 2026"
assert "(a LISTING - asking - price)" in _DOC

# ---------------------------------------------------------------- the receipts (the sources, one fact per printed line)
A_PAY_SRC_LINES = ("EXPERIAN", "Q3 2026", "RELEASED", "3 DEC 2026")
A_COST_SRC_LINES = ("AAA", "YOUR DRIVING", "COSTS 2026", "15 SEP 2026")
C_SRC_LINES = ("KBB", "AS FIRST PUBLISHED", "DEC 2019: 3 JAN 2020", "DEC 2021: 11 JAN 2022", "NOV 2026: 9 DEC 2026")
D_SRC_LINES = ("BLS CPI-U · ALL ITEMS", "DEC 2019  256.974", "DEC 2021  278.802", "NOV 2026  336.040")
E_SRC_LINES = ("EXPERIAN · Q3 REPORTS", "Q3 2019 AND Q3 2026", "RELEASED 3 DEC 2026")
F_SRC_LINES = ("COX AUTOMOTIVE", "NOV 2026 · USED", "AS FIRST PUBLISHED", "11 DEC 2026")
assert " ".join(A_PAY_SRC_LINES) == SRC_EXP.replace(" ·", "") and " ".join(A_COST_SRC_LINES) == SRC_AAA.replace(" ·", "")
assert all(f"{CPI_U[k]:.3f}" in s for k, s in zip(("Dec 2019", "Dec 2021", "Nov 2026"), D_SRC_LINES[1:]))
assert C_SRC_LINES[2].endswith(dmy(ATP["Dec 2019"]["released"])) and C_SRC_LINES[3].endswith(dmy(ATP["Dec 2021"]["released"]))
assert C_SRC_LINES[4].endswith(dmy(ATP["Nov 2026"]["released"]))
PRICE_TICK = lambda v: "$0" if v == 0 else f"${v // 1000:.0f}K"      # the price tape measure's labels ($10K = $10,000)
A_TICK = lambda v: usd(v)                                          # the monthly tape measure's labels

# ====================================================================== what the VOICE says (all 92 lines), asserted
# --- HOOK / I (lines 1-23)
assert HOOK_PAYMENT == 773                                              # 1 "seven hundred seventy-three dollars a month"
assert round(HOOK_COST) == 1_072                                        # 4 "one thousand seventy-two dollars a month"
assert (AAA_YEARS, AAA_MILES) == (5, 75_000)                            # 5 "five years ... seventy-five thousand miles"
assert 1.38 < hook_ratio < 1.40                                         # 7 "almost forty percent more"
assert 0.33 < PART_SHARE["Depreciation"] < 0.35                         # 8 "about a third of it never arrives as a bill"
assert round(ATP_LATEST, -3) == 51_000                                  # 13 "about fifty-one thousand dollars" (Nov 2026, dated)
assert round(ATP["Dec 2019"]["usd"], -3) == 39_000                      # 14 "about thirty-nine thousand"
assert round(ATP["Dec 2021"]["usd"], -3) == 47_000                      # 15 "about forty-seven thousand"
assert round(atp_chg_19 * 100) == 31                                    # 16 "up about thirty-one percent, in dollars"
assert round(cpi_chg_19 * 100) == 31                                    # 17 "prices in general rose about thirty-one percent"
assert round(ATP_2019_IN_2026_DOLLARS, -3) == 51_000                    # 18 "about fifty-one thousand as well"
assert abs(atp_real_chg_19) < 0.01 and round(atp_real_chg_21 * 100) == -10   # 19 "about level ... about ten percent below"
assert EXP_PAYMENT_Q3["new"][2019] == 553 and round(pay_up_since_2019 * 100) == 40   # 21 "$553 ... up about forty percent"
assert round(USED_LISTING["Nov 2026"], -3) == 27_000                    # 22 "about twenty-seven thousand dollars" (Nov 2026)
# --- II (lines 24-37)
assert W["ins"] == 2_098                                                # 25 "two thousand, ninety-eight dollars"
assert round(AAA_PARTS["Fuel"]) == 2_598 and round(AAA_GAS, 2) == 4.15  # 26 "$2,598 ... four dollars and fifteen cents"
assert round(eia_nov_2026, 2) == 3.82                                   # 27 "In November ... three dollars and eighty-two cents"
assert round(AAA_PARTS["Maintenance, repair, tires"]) == 1_760          # 28
assert W["fin"] == 1_184 and W["lrt"] == 802 and W["dep"] == 4_422      # 29, 30, 31
assert AAA_TOTAL == 12_863 and round(AAA_DAILY) == 35 and round(AAA_PER_MILE * 100) == 86   # 32
assert AAA_CAT_RANGE == (9_259, 16_449)                                 # 33
assert (W["tot10"], W["tot20"]) == (10_992, 14_799)                     # 34
assert int(ms["Electric"]["fuel"] + 0.5) == 713 and ms["Gas"]["fuel"] == 2_215   # 35 "about seven hundred thirteen" ($712.50, half-up) ...
assert (ms["Electric"]["total"], ms["Gas"]["total"], ms["Hybrid"]["total"]) == (13_662, 10_582, 10_204)   # 36
assert max(ms, key=lambda k: ms[k]["total"]) == "Electric"              # 36 "the electric car's total was the highest"
_ev_gap = {k: ms["Electric"][k] - ms["Gas"][k] for k in ("fuel", "maint", "dep", "ins", "lrt", "fin")}
assert max(_ev_gap, key=_ev_gap.get) == "dep" and _ev_gap["fuel"] < 0   # 37 "the biggest difference was ... the block with no bill"
# --- III (lines 38-47)
assert AAA_DEP_5Y == 22_110                                             # 39
assert max(PART_SHARE, key=PART_SHARE.get) == "Depreciation"            # 40 "about a third ... the largest part"
assert [round(KBB_LEFT[y] * 100) for y in (1, 2, 3, 5)] == [84, 72, 61, 45]   # 42, 43
assert ISEECARS["overall"][2026] == 41.8 and (ISEECARS["lowest"], ISEECARS["highest"]) == (9.6, 63.1)   # 44, 45
# --- IV (lines 48-61)
assert q3["new_loan"] == 43_898 and q3["new_rate"] == 6.36 and round(q3["new_term"]) == 69   # 48, 49 "about sixty-nine months"
assert round(new_over_72, 1) == 35.5 and new_over_72 > 100 / 3           # 50 "more than a third ... thirty-five point five"
assert round(new_over_72_2024) == 29                                    # 51 "two years earlier, it was twenty-nine percent"
assert round(EXP_PAY_DIST["Loan"]["$1,000+"]) == 19                     # 52 "about one in five"
assert [round(LOAN_GRID[n]["payment"]) for n in (48, 72, 84)] == [1_038, 735, 649]            # 54-56
assert [round(LOAN_GRID[n]["interest"]) for n in (48, 72, 84)] == [5_936, 9_022, 10_609]      # 54-57
assert round(pay_drop_84_vs_48) == 389 and round(extra_84_vs_48) == 4_673                     # 56, 57
assert all(3_500 < CUSHION[y]["m84"] < 5_400 and CUSHION[y]["m84"] < CUSHION[y]["m48"] for y in (1, 2, 3, 4))  # 59 "only a little above what's owed, for years" (ILLUSTRATION: $3,510-$5,352 for four years vs 48 months)
# --- V (lines 62-71)
assert round(transport_share * 100, 1) == 16.5                          # 62
assert ce["transport"] == 13_492 and round(transport_monthly) == 1_124  # 63
assert sorted(BLS_SHARES_2025, key=BLS_SHARES_2025.get)[-2] == "Transportation"   # 63 "second only to housing"
assert BLS_VEHICLES_PER_CU == 1.9                                       # 64
assert 0.9 < aaa_vs_household_transport < 1.0                           # 65 "about as much as"
assert USED_AGE == 3 and AAA_5Y == 64_315 and round(USED_5Y[1.0]) == 55_401   # 67, 68, 69
assert round(DEP_SAVING, -2) == 9_300 and round(FIN_EXTRA) == 396       # 69 "about nine thousand, three hundred ... three hundred ninety-six"
assert 0.45 < USED_GAP[1.5] / USED_GAP[1.0] < 0.55 and USED_GAP[2.0] < 0.02 * USED_GAP[1.0]   # 70 "halves ... gone"
# --- VI + finale (lines 72-92)
assert "Actual driving costs vary based on driving habits, location, operating conditions, and other factors." in _DOC   # 72
assert "publishes the average transaction price (ATP) monthly" in _DOC  # 74 "publishes a new average price every month"
assert COMMUTE_2025["drove_alone"] == 69.8 and COMMUTE_2025["transit"] == 3.8   # 75, 76
assert round(USED_GAP_MONTHLY[1.0]) == 149                              # 77
assert round(GAP_SET_ASIDE[0.0]) == 8_914 and round(GAP_SET_ASIDE[0.04]) == 9_849   # 78 (ILLUSTRATION, assumed 4%)
assert GAP_SET_ASIDE[0.04] / GAP_SET_ASIDE[0.0] < 1.11                  # 79 "most of that pile is the money itself"
assert round(rule_income_payment_only, -3) == 116_000 and rule_income_payment_only > ce["income_pre_tax"]   # 81, 82
assert HOOK_PAYMENT == 773 and round(HOOK_COST) == 1_072 and len(AAA_PARTS) == 6   # 90, 91 "in six parts"


# >>> STAGE-2 BLOCK BEGIN (insert_block45_s2.py)
# ======================================================================================================================
# ============================== THE STAGE-2 BLOCK (2 Jan 2027 UTC): chapters II and III (lines 24-47) ==================
# Built ONLY from the MODEL BLOCK and the FILM BLOCK above (no new research). Every on-screen string of chapters II-III that
# carries a figure is computed and asserted here; chapters/ch02.py and ch03.py read them as F.NAME. (insert_block45_s2.py)
# ======================================================================================================================
# ---------------------------------------------------------------- THE YEARLY UNIT (chapter II speaks YEARLY dollars)
# Lines 25-34 say the yearly figures, so II has its OWN axis: a second tape measure printed PER YEAR, its tape joints every
# $1,000 a year (said on screen). Monthly and yearly amounts never share one axis.
S2_PER_YEAR = "PER YEAR"
S2_UNIT = "1 TAPE SEGMENT = $1,000 A YEAR"
S2_SEG = 1_000.0
YEAR_TICK = lambda v: usd(v)                                           # the yearly tape measure's labels ($1,000 ...)
K_TICK = lambda v: "$0" if v == 0 else f"${v // 1000:.0f}K"            # the same, short ($2K = $2,000) where ticks sit close
PCT_TICK = lambda v: f"{v:.0f}%"                                       # III's percent tape measure
assert S2_UNIT != UNIT and YEAR_TICK(3_000) == "$3,000" and K_TICK(16_000) == "$16K" and PCT_TICK(40) == "40%"

# ---------------------------------------------------------------- the six parts, PER YEAR (AAA 2026, 15,000 miles a year)
S2_YEAR = {k: AAA_PARTS[k] for k in PART_ORDER}                        # tape lengths (exact: maintenance $1,759.50)
S2_FIG = {k: usd(round(v)) for k, v in S2_YEAR.items()}               # the figures the voice says
assert S2_FIG == {"Insurance": "$2,098", "Fuel": "$2,598", "Maintenance, repair, tires": "$1,760", "Finance charges": "$1,184",
                  "Licence, registration, taxes": "$802", "Depreciation": "$4,422"}                  # lines 25-31
# AAA's rounding (brief, extra check 2): the rounded parts add to $12,864 but AAA's total is $12,863 (the exact parts add to
# $12,863.50; maintenance is 11.73 cents x 15,000 = $1,759.50, said "$1,760"). The screen NEVER shows a sum of the rounded parts:
# the total is AAA's own $12,863, labelled AAA'S TOTAL.
assert AAA_PARTS["Maintenance, repair, tires"] == 1_759.5 and round(1_759.5) == 1_760 == round(AAA_PARTS["Maintenance, repair, tires"])
assert sum(round(v) for v in S2_YEAR.values()) == 12_864 and PARTS_SUM == 12_863.5 and AAA_TOTAL == 12_863
S2_TOTAL_FIG = usd(AAA_TOTAL)
S2_TOTAL_SUB = "A YEAR · AAA'S TOTAL"
S2_DAY = f"${round(AAA_PER_DAY_PRINTED[AAA_MILES_PER_YEAR])} / DAY"      # line 32 "about $35 a day" (AAA printed $35.24)
S2_MILE = f"{round(AAA_PER_MILE * 100)}¢ / MILE"                          # line 32 "86 cents a mile" (AAA $0.8575; fact sheet 86 cents)
S2_MONTH = f"= {usd(AAA_MONTHLY_PRINTED, 2)} A MONTH × 12 · {COMPUTED}"    # the tie to 1A's orange tape (the voice never says it)
assert (S2_TOTAL_FIG, S2_DAY, S2_MILE) == ("$12,863", "$35 / DAY", "86¢ / MILE") and AAA_PER_DAY_PRINTED[15_000] == 35.24
assert round(AAA_PER_MILE, 4) == 0.8575 and AAA_PER_MILE_FS[15_000] == 0.86 and round(AAA_MONTHLY_PRINTED * 12) == AAA_TOTAL
assert S2_MONTH == "= $1,071.92 A MONTH × 12 · COMPUTED"
S2_SRC_LINES = A_COST_SRC_LINES                                          # the AAA receipt on every station of II
assert " ".join(S2_SRC_LINES) == "AAA YOUR DRIVING COSTS 2026 15 SEP 2026"

# ---------------------------------------------------------------- 2A (lines 24-27): insurance, fuel; AAA's gas price beside EIA's
S2A_HEAD = S2_PER_YEAR
S2A_AXIS_MAX = 3_000
S2A_INS_DEF = ("FULL COVERAGE · DRIVER UNDER 65 · 6+ YEARS DRIVING", "NO ACCIDENTS · SUBURB OR CITY")      # AAA's fact-sheet profile
assert all(s in _DOC for s in ("full coverage policy", "under 65 years of age", "more than 6", "no accidents", "suburbs or city"))
S2A_FUEL_DEF = f"{W['fuel_c']:.2f}¢ A MILE × {AAA_MILES_PER_YEAR:,} MILES · {COMPUTED}"
assert S2A_FUEL_DEF == "17.32¢ A MILE × 15,000 MILES · COMPUTED" and round(W["fuel_c"] / 100 * 15_000) == 2_598
S2A_GAS_LINES = (f"AAA · {dmy(AAA_RELEASED)}", f"PRICED AT ${AAA_GAS:.2f}/GAL")        # line 26 "gas priced at $4.15" (never
S2A_EIA_LINES = (SRC_EIA, f"REGULAR ${eia_nov_2026:.2f}/GAL")                          # "a 12-month average"); line 27 EIA, Nov
assert S2A_GAS_LINES == ("AAA · 15 SEP 2026", "PRICED AT $4.15/GAL") and S2A_EIA_LINES == ("EIA · NOV 2026", "REGULAR $3.82/GAL")
assert "regular grade gas averaged $4.152/gallon" in _DOC

# ---------------------------------------------------------------- 2B (lines 28-30): maintenance + tires, loan interest, license + taxes
S2B_HEAD = "THREE MORE PARTS"
S2B_MAINT_DEF = (f"{W['maint_c']:.2f}¢ A MILE × {AAA_MILES_PER_YEAR:,} = {usd(AAA_PARTS['Maintenance, repair, tires'], 2)} "
                 f"≈ {S2_FIG['Maintenance, repair, tires']} · {COMPUTED}")
S2B_FIN_DEF = "5-YEAR LOAN · 15% DOWN · NATIONAL AVERAGE RATE"
S2B_LRT_DEF = "TAXES + FEES AT PURCHASE · YEARLY LICENSE FEES"
assert S2B_MAINT_DEF == "11.73¢ A MILE × 15,000 = $1,759.50 ≈ $1,760 · COMPUTED"
assert "Based on a 5-year loan, with 15% down, at the national average interest rate." in _DOC
assert "Includes all government taxes & fees payable at time of purchase, as well as annual fees to keep the vehicle licensed" in _DOC
assert "one set of replacement tires" in _DOC

# ---------------------------------------------------------------- 2C (lines 31-32): the block with no bill (dashed, unnamed), the total
S2C_HEAD = "THE WHOLE BILL · PER YEAR"
S2C_AXIS_MAX = 13_000
S2C_Q = "?"                                                               # the block stays UNNAMED in II (named in III, line 38)
S2C_NOBILL = "NO BILL"
S2C_LEGEND = [PART_LABEL[k] for k in PART_ORDER[:-1]] + ["? · NO BILL"]
assert S2C_LEGEND[-1] == "? · NO BILL" and "DEPRECIATION" not in S2C_LEGEND

# ---------------------------------------------------------------- 2D (line 33): seven categories, true to scale, one axis from $0
S2D_HEAD = "BY TYPE OF CAR · PER YEAR"
S2D_AXIS_MAX = 17_000
_CAT_NAME = {"Small sedan": "SMALL SEDAN", "Medium sedan": "MEDIUM SEDAN", "Subcompact SUV": "SUBCOMPACT SUV",
             "Compact SUV": "COMPACT SUV", "Medium SUV": "MEDIUM SUV", "Midsize pickup": "MIDSIZE PICKUP",
             "Half-ton pickup": "1/2-TON PICKUP"}      # AAA's own names ("1/2-ton pickups" in its release; rule 5: not "half-ton")
S2D_ROWS = sorted(((_CAT_NAME[k], v["tot15"]) for k, v in AAA_CATS.items() if k != "Weighted average"), key=lambda r: r[1])
S2D_AVG = f"AVERAGE {usd(AAA_TOTAL)}"
S2D_NOTE = "AAA · 7 TYPES · 34 TOP-SELLING MODELS"
assert [v for _n, v in S2D_ROWS] == [9_259, 10_555, 10_752, 11_670, 13_089, 14_447, 16_449] and len(S2D_ROWS) == 7
assert S2D_ROWS[0][0] == "SMALL SEDAN" and S2D_ROWS[-1][0] == "1/2-TON PICKUP" and "1/2-ton pickups" in _DOC
assert "seven vehicle categories and 34 top-selling models" in _DOC

# ---------------------------------------------------------------- 2E (line 34): the miles (AAA's own three totals)
S2E_HEAD = "BY MILEAGE · PER YEAR"
S2E_ROWS = [(f"{m:,} MI/YR", W[k], f"{usd(AAA_PER_MILE_FS[m], 2) if AAA_PER_MILE_FS[m] >= 1 else f'{AAA_PER_MILE_FS[m] * 100:.0f}¢'} / MILE")
            for m, k in ((10_000, "tot10"), (15_000, "tot15"), (20_000, "tot20"))]
S2E_BASE = "AAA'S BASE"
S2E_NOTE = "NEW CAR · 5 YEARS · MILES AS SHOWN"
assert S2E_ROWS == [("10,000 MI/YR", 10_992, "$1.10 / MILE"), ("15,000 MI/YR", 12_863, "86¢ / MILE"), ("20,000 MI/YR", 14_799, "74¢ / MILE")]

# ---------------------------------------------------------------- 2F (lines 35-37): medium sedans only, EV / gas / hybrid
S2F_HEAD = "MEDIUM SEDANS ONLY"
S2F_NOTE = f"AAA: NOT COMPARABLE WITH THE {usd(AAA_TOTAL)} AVERAGE"       # with AAA_ASSUME in the frame (CARE)
assert "cannot be directly compared to the average ownership total" in _DOC
S2F_ORDER = ("fuel", "ins", "maint", "fin", "lrt", "dep")                 # fuel first (line 35 compares it from $0), the block last
S2F_PART = {"fuel": "Fuel", "ins": "Insurance", "maint": "Maintenance, repair, tires", "fin": "Finance charges",
            "lrt": "Licence, registration, taxes", "dep": "Depreciation"}
S2F_ROWS = [(pt.upper(), {k: ms[pt][k] for k in S2F_ORDER}, ms[pt]["total"]) for pt in ("Electric", "Gas", "Hybrid")]
S2F_FUEL = {pt: f"FUEL {usd(ms[pt]['fuel'], 2 if ms[pt]['fuel'] % 1 else 0)}" for pt in ("Electric", "Gas", "Hybrid")}
S2F_TOTAL = {pt: usd(ms[pt]["total"]) for pt in ("Electric", "Gas", "Hybrid")}
S2F_DEP = {pt: usd(ms[pt]["dep"]) for pt in ("Electric", "Gas", "Hybrid")}
ev_fuel_saving = ms["Gas"]["fuel"] - ms["Electric"]["fuel"]                # $1,502.50 a year (COMPUTED): "the fuel saving was real"
S2F_SAVING = f"ELECTRIC FUEL: {usd(ev_fuel_saving, 2)} LESS A YEAR · {COMPUTED}"
S2F_AXIS_MAX = 14_000
S2F_NEXT = "NEXT: III · THE MISSING BILL"                                 # rule 5: not "the block with no bill" (line 37)
assert S2F_FUEL == {"Electric": "FUEL $712.50", "Gas": "FUEL $2,215", "Hybrid": "FUEL $1,436"}
assert S2F_TOTAL == {"Electric": "$13,662", "Gas": "$10,582", "Hybrid": "$10,204"}
assert S2F_DEP == {"Electric": "$6,786", "Gas": "$3,330", "Hybrid": "$3,739"} and S2F_SAVING == "ELECTRIC FUEL: $1,502.50 LESS A YEAR · COMPUTED"
assert all(abs(sum(p.values()) - tot) <= 1 for _n, p, tot in S2F_ROWS)      # the six parts add up to AAA's totals (rounding)
assert max(S2F_ORDER[:-1] + ("dep",), key=lambda k: ms["Electric"][k] - ms["Gas"][k]) == "dep"     # line 37: the block differs most

# ---------------------------------------------------------------- 3A (lines 38-41): the block named; answer A
S3A_HEAD = "THE SIXTH PART · PER YEAR"
S3A_NAME = PART_LABEL["Depreciation"]
S3A_DEF = "NEW PRICE − TRADE-IN VALUE AFTER 5 YEARS · AAA"                 # AAA's fact-sheet definition
assert "difference between new-vehicle purchase price & estimated trade-in value at the end of five years" in _DOC
S3A_A = ("THE COST WITH NO BILL?", S3A_NAME)                              # answer A: a new small tag + an orange tick
assert LOOPS[0][1] + " " + LOOPS[0][2] == S3A_A[0]
S3A_YEAR = "A YEAR"
S3A_5Y = usd(AAA_DEP_5Y)
S3A_5Y_SUB = f"OVER {AAA_YEARS} YEARS · {S2_FIG['Depreciation']} × {AAA_YEARS}"
S3A_PCT = pct(PART_SHARE["Depreciation"])
S3A_PCT_SUB = "≈ 1/3 · BIGGEST OF THE SIX"
S3A_TAG = ("PAID AT THE END:", "SOLD · TRADED ·", "WRITTEN OFF")           # line 41 (rule 5: not "sold, traded or written off")
assert (S3A_5Y, S3A_5Y_SUB, S3A_PCT) == ("$22,110", "OVER 5 YEARS · $4,422 × 5", "34%") and AAA_DEP_5Y == 5 * W["dep"]
assert round(W["dep"] / AAA_TOTAL * 100, 1) == 34.4 and max(S2_YEAR, key=S2_YEAR.get) == "Depreciation"

# ---------------------------------------------------------------- 3B (lines 42-43): KBB's average table, five year marks (never a curve)
S3B_HEAD = "KBB · VALUE LEFT"
S3B_ROWS = [("NEW" if y == 0 else f"{y} YEAR" + ("S" if y > 1 else ""), round(KBB_LEFT[y] * 100)) for y in range(6)]
S3B_NOTE = "% OF THE NEW PRICE · AVERAGE TABLE · YEAR MARKS ONLY"
S3B_SRC_LINES = ("KBB", "CAR DEPRECIATION", "PAGE · UNDATED", "READ 1 JAN 2027")
assert S3B_ROWS == [("NEW", 100), ("1 YEAR", 84), ("2 YEARS", 72), ("3 YEARS", 61), ("4 YEARS", 52), ("5 YEARS", 45)]
assert "www.kbb.com/car-depreciation/, undated; read 1 Jan 2027" in _DOC and SRC_DEP_KBB.endswith("READ 1 JAN 2027")

# ---------------------------------------------------------------- 3C (line 44): iSeeCars, asking prices
S3C_HEAD = "A SECOND MEASURE"
S3C_ISC = ISEECARS["overall"][2026]
S3C_LOST = f"{S3C_ISC:.1f}% LOST"
S3C_LEFT = 100 - S3C_ISC                                                  # the value-left tape's length (58.2%; not shown as a figure)
assert round(S3C_LEFT, 1) == 58.2
S3C_ROWS = ("NEW PRICE*", "5 YEARS OLD")
S3C_NOTE = ("ASKING PRICES OF 5-YEAR-OLD CARS", "VS THEIR NEW PRICE (*INFLATION-ADJUSTED)")
S3C_TAG = "ASKING PRICE"
S3C_KBB = f"KBB TABLE, 5 YEARS: {round(KBB_LEFT[5] * 100)}% LEFT"
S3C_SRC_LINES = ("ISEECARS", "MARCH 2026", "ASKING PRICES", f"{ISEECARS['cars']:,}+ CARS")
assert S3C_LOST == "41.8% LOST" and S3C_KBB == "KBB TABLE, 5 YEARS: 45% LEFT" and S3C_SRC_LINES[3] == "950,000+ CARS"
assert "analyzed over 950,000" in _DOC and "MSRPs were inflation-adjusted to 2026 dollars" in _DOC and "average asking price" in _DOC

# ---------------------------------------------------------------- 3D (line 45): by model (NO model names)
S3D_HEAD = "ISEECARS · BY MODEL"
S3D_ROWS = [("LOWEST", ISEECARS["lowest"]), ("AVERAGE", S3C_ISC), ("HIGHEST", ISEECARS["highest"])]       # no model names
S3D_FIG = [f"{v:.1f}%" for _n, v in S3D_ROWS]
S3D_RANGE = f"BY MODEL: {ISEECARS['lowest']:.1f}% TO {ISEECARS['highest']:.1f}%"
S3D_NOTE = "% LOST AFTER 5 YEARS · MODEL NAMES LEFT OUT"
assert S3D_FIG == ["9.6%", "41.8%", "63.1%"] and S3D_RANGE == "BY MODEL: 9.6% TO 63.1%"

# ---------------------------------------------------------------- 3E (line 46): the spread of measures (never one as "the" truth)
S3E_HEAD = "DIFFERENT MEASURES"
kbb_lost_5y = 1 - KBB_LEFT[5]                                              # 55% (KBB's table; its text: "about 55%")
S3E_MARKS = [("ISEECARS", S3C_ISC, f"{S3C_ISC:.1f}% ISEECARS", ("ASKING PRICES · MAR 2026",)),
             ("KBB", kbb_lost_5y * 100, f"{pct(kbb_lost_5y)} KBB", ("TABLE, YEAR 5 · READ 1 JAN 2027",)),
             ("AAA", AAA_DEP_5Y_SHARE_MSRP * 100, f"AAA ≈ {AAA_DEP_5Y_SHARE_MSRP * 100:.0f}%",
              (f"{usd(AAA_DEP_5Y)} ÷ ITS OWN", f"{usd(AAA_MSRP)} AVERAGE MSRP", f"{COMPUTED} · {dmy(AAA_RELEASED)}"))]
S3E_AXIS = "% OF THE NEW PRICE LOST IN 5 YEARS"
S3E_MODELS = f"MODELS: {ISEECARS['lowest']:.1f}–{ISEECARS['highest']:.1f}%"
S3E_STRIP = "EACH MEASURES SOMETHING DIFFERENT"
assert round(kbb_lost_5y * 100) == 55 and "shed about 55% of their original purchase price" in _DOC
assert [m[2] for m in S3E_MARKS] == ["41.8% ISEECARS", "55% KBB", "AAA ≈ 56%"] and round(AAA_DEP_5Y_SHARE_MSRP * 100, 2) == 56.15
assert " ".join(S3E_MARKS[2][3]) == "$22,110 ÷ ITS OWN $39,376 AVERAGE MSRP COMPUTED · 15 SEP 2026" and AAA_MSRP == 39_376   # AAA's basket, never KBB's $51,091

# ---------------------------------------------------------------- 3F (line 47): the hand-off to IV (1B's tag B; 1A's payment tape)
S3F_NEXT = "NEXT: IV · THE LOAN"
S3F_PAY_SRC = "EXPERIAN · Q3 2026 · RELEASED 3 DEC 2026"
S3F_AXIS_MAX = 900
assert S3F_PAY_SRC == SRC_EXP
assert LOOPS[1][0] == "B" and A_PAY == 773

# ---------------------------------------------------------------- the J panel of III (stage-2 review): its sub must not name the
# block before line 38 says "depreciation" (188.62 s): the panel is read during the II->III turn. Stage 1's CHAPTERS stays as it is;
# scene.py reads CHAPTERS_OVERRIDE (like PAYOFF_OVERRIDE).
CHAPTERS_OVERRIDE = {3: (CHAPTERS[3][0], CHAPTERS[3][1], "ONE BLOCK · THREE MEASURES")}
assert CHAPTERS[3] == ("III", "THE COST WITH NO BILL", "DEPRECIATION")               # stage 1's FILM BLOCK untouched
assert all("DEPRECIATION" not in " ".join(v).upper() for v in CHAPTERS_OVERRIDE.values())
assert len(S3E_MARKS) == 3                                                           # "THREE MEASURES" (iSeeCars, KBB, AAA)

# ---------------------------------------------------------------- the U panels of II and III (the payoff written as a chapter closes)
PAYOFF_OVERRIDE.update({3: ("CLOSED · III · THE COST WITH NO BILL", f"ANSWER A: DEPRECIATION · {S2_FIG['Depreciation']} A YEAR",
                            "A RANGE, NOT ONE NUMBER")})
assert PAYOFF[2][1] == "$12,863 A YEAR · NEW CAR · 5 YEARS · 75,000 MILES"      # U2 keeps stage 1's draft (AAA_ASSUME with it)
# <<< STAGE-2 BLOCK END


# >>> STAGE-3 BLOCK BEGIN (insert_block45_s3.py)
# ======================================================================================================================
# ============================== THE STAGE-3 BLOCK (2 Jan 2027 UTC): chapters IV and V (lines 48-71) ===================
# Built ONLY from the MODEL BLOCK, the FILM BLOCK and the STAGE-2 BLOCK above (no new research). Every on-screen string of
# chapters IV-V that carries a figure is computed and asserted here; chapters/ch04.py and ch05.py read them as F.NAME.
# (insert_block45_s3.py)
# ======================================================================================================================
# ---------------------------------------------------------------- IV · 4A (lines 48-49): Experian's average new loan; the formula once
S4A_HEAD = "THE AVERAGE LOAN"
S4A_SLIP = ("EXPERIAN · Q3 2026", "NEW VEHICLES · AVERAGES", f"RELEASED {dmy(EXPERIAN_RELEASED)}")
S4A_ROWS = [("AMOUNT", usd(q3["new_loan"])), ("RATE · APR", f"{q3['new_rate']:.2f}%"), ("TERM", f"{q3['new_term']:.1f} MONTHS")]
assert S4A_ROWS == [("AMOUNT", "$43,898"), ("RATE · APR", "6.36%"), ("TERM", "69.3 MONTHS")]      # 48 "$43,898"; 49 "6.36 ... about 69"
assert S4A_SLIP[2] == "RELEASED 3 DEC 2026" and SRC_EXP.endswith(S4A_SLIP[2])
# the formula once (CARE: "payment = P x r / (1 - (1 + r)^-n), r = APR / 12"): runs of a FormulaStrip, the exponent raised
S4A_FORM_HEAD = "THE STANDARD LOAN FORMULA"
S4A_FORM = (("PAYMENT =", 1.0, 0.0),)
S4A_FORM2 = (("P × r ÷ (1 − (1 + r)", 1.0, 0.0), ("−n", 0.64, -0.46), (")", 1.0, 0.0))     # dy in units of the strip's size
S4A_FORM_KEY = ("P = THE AMOUNT BORROWED", "r = APR ÷ 12 · n = MONTHS")
assert "A = P r / (1 - (1 + r)^-n), r = APR / 12" in payment.__doc__
assert "Formula shown once: payment = P x r / (1 - (1 + r)^-n), r = APR / 12" in " ".join(CARE.split())
_r = APR / 12
assert all(abs(LOAN * _r / (1 - (1 + _r) ** -n) - LOAN_GRID[n]["payment"]) < 1e-9 for n in TERMS)   # the strip's formula IS payment()

# ---------------------------------------------------------------- 4B (lines 50-51): term shares, three dated 100% tapes (never a line)
S4B_HEAD = "LOAN TERMS · NEW VEHICLES"
S4B_YEARS = (2024, 2025, 2026)
S4B_ROW = {y: f"Q3 {y}" for y in S4B_YEARS}
S4B_BUCKETS = _TERMS                                                       # Experian's own buckets (months), slide 48
S4B_BUCKET_LABEL = {"1-48": "1–48", "49-60": "49–60", "61-72": "61–72", "73-84": "73–84", "85+": "85+"}
S4B_KEY_HEAD = "TERM, MONTHS:"
S4B_SHARE = {y: dict(EXP_TERMS["new"][y]) for y in S4B_YEARS}
S4B_LONG = {y: S4B_SHARE[y]["73-84"] + S4B_SHARE[y]["85+"] for y in S4B_YEARS}          # longer than 72 months
S4B_LONG_FIG = {y: f"{v:.1f}%" for y, v in S4B_LONG.items()}
S4B_LONG_LABEL = "73+ MONTHS"                                              # Experian: "Growth occurring 73+ month loans"
S4B_NOTE = "% OF NEW-VEHICLE LOANS BY TERM · Q3 OF EACH YEAR · EACH ROW = 100%"
S4B_SRC_LINES = ("EXPERIAN", "Q3 2026 REPORT", "TERMS: Q3 2024-26", "RELEASED 3 DEC 2026")
assert S4B_LONG_FIG == {2024: "29.0%", 2025: "31.1%", 2026: "35.5%"}
assert abs(S4B_LONG[2026] - new_over_72) < 1e-9 and abs(S4B_LONG[2024] - new_over_72_2024) < 1e-9    # 50 "35.5"; 51 "29"
assert all(abs(sum(S4B_SHARE[y].values()) - 100) <= 0.02 for y in S4B_YEARS) and "73+ month loans" in _DOC
assert S4B_LONG[2026] > 100 / 3                                            # 50 "more than a third"

# ---------------------------------------------------------------- 4C (line 52): about 1 in 5 NEW-vehicle LOAN payments are $1,000+
# Experian Q3 2026, slide 39, the "Loan" row (not leases, not "all new"): 19.08%. Edmunds' 19.1% / 21.2% are SECOND and not used.
S4C_HEAD = "PAYMENT SIZE · NEW LOANS"                                  # no figure before "thousand" (the note lands on it)
S4C_SHARE = EXP_PAY_DIST["Loan"]["$1,000+"]
S4C_FIG = f"{S4C_SHARE:.1f}%"
S4C_ONE_IN = "≈ 1 IN 5"
S4C_NOTE = ("EXPERIAN · Q3 2026 · NEW-VEHICLE LOAN PAYMENTS OF $1,000+", "1 SQUARE = 1% OF PAYMENTS · LOANS ONLY, NOT LEASES")
S4C_SRC_LINES = ("EXPERIAN", "Q3 2026", "LOANS, NOT LEASES", "RELEASED 3 DEC 2026")
assert S4C_SHARE == 19.08 and S4C_FIG == "19.1%" and round(S4C_SHARE) == 19 and 0.18 < S4C_SHARE / 100 < 0.22   # 52 "about one in five"
assert "Over 19% of loan payments" in _DOC

# ---------------------------------------------------------------- 4D (lines 53-58): the loan grid, ILLUSTRATION (same rate, every term)
# payments on the MONTHLY tape measure (white tape, 2.0 px per dollar, F.UNIT); the total interest over the whole loan on its OWN
# axis (a steel rule, said on screen). The 60-month row is not spoken: it lands with no word between lines 54 and 55.
S4D_HEAD = A_HEAD
S4D_TERMS = TERMS
S4D_TERM_LABEL = {n: f"{n} MO" for n in TERMS}
S4D_PAY = {n: LOAN_GRID[n]["payment"] for n in TERMS}
S4D_INT = {n: LOAN_GRID[n]["interest"] for n in TERMS}
S4D_PAY_FIG = {n: usd(round(v)) for n, v in S4D_PAY.items()}
S4D_INT_FIG = {n: usd(round(v)) for n, v in S4D_INT.items()}
S4D_INT_HEAD = "TOTAL INTEREST · WHOLE LOAN"
S4D_INT_AXIS_MAX = 12_000
S4D_INT_TICK = lambda v: usd(v)                                           # the steel rule's labels ($2,000 ...)
S4D_ILL = ILLUSTRATION
S4D_SAME = f"SAME {q3['new_rate']:.2f}% RATE, EVERY TERM"                 # rule 5: line 53 says "one rate for every term"
S4D_DIFFER = "ACTUAL RATES DIFFER"                                      # rule 5: line 53 says "real rates vary"
S4D_NOFEES = "NO FEES OR TAXES FINANCED"
S4D_SRC_LINES = ("EXPERIAN", "Q3 2026", f"{usd(LOAN)} · {q3['new_rate']:.2f}%")
S4D_DROP = round(S4D_PAY[48]) - round(S4D_PAY[84])
S4D_EXTRA = round(S4D_INT[84]) - round(S4D_INT[48])
S4D_DROP_TXT = f"−{usd(S4D_DROP)} A MONTH · {COMPUTED}"
S4D_B = (LOOPS[1][1] + " " + LOOPS[1][2], f"INTEREST: +{usd(S4D_EXTRA)}", "84 VS 48 MONTHS · ILLUSTRATION")   # answer B
assert S4D_PAY_FIG == {48: "$1,038", 60: "$856", 72: "$735", 84: "$649"}                                 # 54-56 (60: no word)
assert S4D_INT_FIG == {48: "$5,936", 60: "$7,464", 72: "$9,022", 84: "$10,609"}                          # 54-57 (60: no word)
assert S4D_DROP == 389 == round(pay_drop_84_vs_48) and S4D_DROP == 1_038 - 649                          # 56 "$389 less than on 48"
assert S4D_EXTRA == 4_673 == round(extra_84_vs_48) and S4D_EXTRA == 10_609 - 5_936                      # 57 "$4,673 more"
assert S4D_DROP_TXT == "−$389 A MONTH · COMPUTED" and S4D_B == ("SMALLER PAYMENT, BIGGER WHAT?", "INTEREST: +$4,673",
                                                                "84 VS 48 MONTHS · ILLUSTRATION")
assert S4D_SAME == "SAME 6.36% RATE, EVERY TERM" and S4D_SRC_LINES[2] == "$43,898 · 6.36%"
assert max(S4D_INT.values()) < S4D_INT_AXIS_MAX and max(S4D_PAY.values()) < A_AXIS_MAX
assert "No fees, taxes or add-ons financed" in " ".join(CARE.split())

# ---------------------------------------------------------------- 4E (line 59): value vs balance, ILLUSTRATION at YEAR MARKS ONLY
# value = KBB's Nov 2026 ATP x KBB's value-left table; owed = Experian's average loan at 6.36% over 84 months (and 48). Separate
# marks per year (never a curve). Cushion = value - owed (84 months), COMPUTED.
S4E_HEAD = "VALUE VS LOAN BALANCE"
S4E_YEARS = (1, 2, 3, 4, 5)
S4E_ROW = {y: f"YEAR {y}" for y in S4E_YEARS}
S4E_VALUE = {y: VALUE_VS_BALANCE[y]["value"] for y in S4E_YEARS}
S4E_OWED84 = {y: VALUE_VS_BALANCE[y]["owed_84"] for y in S4E_YEARS}
S4E_OWED48 = {y: VALUE_VS_BALANCE[y]["owed_48"] for y in S4E_YEARS}
S4E_CUSHION = {y: CUSHION[y]["m84"] for y in S4E_YEARS}
S4E_CUSHION_FIG = {y: "+" + usd(round(v)) for y, v in S4E_CUSHION.items()}
S4E_KEY = ("VALUE", "OWED · 84-MONTH LOAN", "OWED · 48-MONTH LOAN")
S4E_CUSHION_KEY = "+$ = VALUE − OWED (84 MO)"
S4E_NOTE = (f"{ILLUSTRATION} · {COMPUTED}", "YEAR MARKS ONLY", "AVERAGE PRICE AND LOAN", "KBB AVERAGE DEPRECIATION", "NO TAXES OR FEES FINANCED")
S4E_PAID = "48 MO: PAID OFF BY YEAR 4"
S4E_SRC_LINES = ("KBB PRICE, NOV 2026", f"PUB. {dmy(ATP['Nov 2026']['released'])}", "EXPERIAN Q3 2026 LOAN")   # sources (no figure: dated)
S4E_AXIS_MAX = 50_000
assert S4E_CUSHION_FIG == {1: "+$4,161", 2: "+$3,510", 3: "+$3,729", 4: "+$5,352", 5: "+$8,404"}
assert all(S4E_CUSHION[y] > 0 for y in S4E_YEARS) and all(S4E_OWED48[y] == 0 for y in (4, 5))             # above water, on average
assert all(S4E_OWED48[y] < S4E_OWED84[y] < S4E_VALUE[y] for y in (1, 2, 3))
assert [round(S4E_VALUE[y]) for y in S4E_YEARS] == [42_916, 36_786, 31_166, 26_567, 22_991]
assert [round(S4E_OWED84[y]) for y in S4E_YEARS] == [38_755, 33_275, 27_437, 21_216, 14_587]
assert max(S4E_VALUE.values()) < S4E_AXIS_MAX and S4E_SRC_LINES[1] == "PUB. 9 DEC 2026" and SRC_KBB.endswith("9 DEC 2026")
assert all(len(s) <= 21 for s in S4E_SRC_LINES)
assert all(abs(S4E_VALUE[y] - ATP_LATEST * KBB_LEFT[y]) < 1e-6 for y in S4E_YEARS)

# ---------------------------------------------------------------- 4F (lines 60-61): a possible shortfall (no figure, no lender)
S4F_HEAD = "SOLD OR TRADED EARLY?"
S4F_OWED = "STILL OWED"
S4F_VALUE = "WHAT THE CAR FETCHES"
S4F_SHORT = "SHORTFALL?"
S4F_NEXTLOAN = "NEXT LOAN"
S4F_NOTE = ("IF THE CAR FETCHES LESS THAN IS STILL OWED", "A POSSIBILITY, NOT AN AVERAGE · NOT TO SCALE")
S4F_NEXT = "NEXT: V · THE BUDGET · USED OR NEW"
assert not any(ch.isdigit() for ch in " ".join((S4F_HEAD, S4F_OWED, S4F_VALUE, S4F_SHORT, S4F_NEXTLOAN) + S4F_NOTE))   # no figure

# ---------------------------------------------------------------- V · 5A (lines 62-63): BLS 2025, every $100 of household spending
S5A_HEAD = "EVERY $100 SPENT · 2025"
_other = round(100 - sum(BLS_SHARES_2025.values()), 1)
S5A_CATS = [("HOUSING", BLS_SHARES_2025["Housing"]), ("TRANSPORTATION", BLS_SHARES_2025["Transportation"]),
            ("FOOD", BLS_SHARES_2025["Food"]), ("PERSONAL INSURANCE + PENSIONS", BLS_SHARES_2025["Personal insurance and pensions"]),
            ("HEALTHCARE", BLS_SHARES_2025["Healthcare"]), ("ALL OTHER · COMPUTED", _other)]
S5A_CAT_FIG = [f"{v:.1f}%" for _n, v in S5A_CATS]
S5A_TRANS_FIG = f"{transport_share * 100:.1f}%"
S5A_YEAR = usd(ce["transport"])
S5A_YEAR_SUB = "A YEAR · TRANSPORTATION"
S5A_MONTH = f"≈ {usd(round(transport_monthly))} / MONTH"                 # (make_beats: "124 A MONTH" would match the caption)
S5A_MONTH_SUB = f"{usd(ce['transport'])} ÷ 12 · {COMPUTED}"
S5A_RANK = "#2 AFTER HOUSING"                                              # rule 5: line 63 says "second only to housing"
S5A_CU = "AVERAGE OF ALL HOUSEHOLDS (CONSUMER UNITS)"
S5A_GRID = "1 SQUARE = 1% OF SPENDING"
S5A_SRC_LINES = ("BLS", "CONSUMER EXPENDITURE", "SURVEY · 2025", f"RELEASED {dmy(BLS_CE_RELEASED)}")
S5A_SRC_LINES2 = ("BLS", "CONSUMER EXPENDITURE", "SURVEY · 2025", "ALL HOUSEHOLDS", "(CONSUMER UNITS)", f"RELEASED {dmy(BLS_CE_RELEASED)}")
assert _other == 16.3 and abs(sum(v for _n, v in S5A_CATS) - 100) < 1e-9                                    # ALL OTHER = 100 - the five
assert S5A_CAT_FIG == ["33.9%", "16.5%", "13.0%", "12.4%", "7.9%", "16.3%"] and S5A_TRANS_FIG == "16.5%"     # 62
assert (S5A_YEAR, S5A_MONTH) == ("$13,492", "≈ $1,124 / MONTH") and round(ce["transport"] / 12) == 1_124    # 63
assert sorted(BLS_SHARES_2025, key=BLS_SHARES_2025.get)[-2] == "Transportation"                              # 63 "#2"
assert "all consumer units" in _DOC and S5A_SRC_LINES[3] == "RELEASED 29 OCT 2026" and SRC_BLS.endswith("29 OCT 2026")

# ---------------------------------------------------------------- 5B (line 64): what the average covers (explained BEFORE compared)
S5B_HEAD = "WHAT THE AVERAGE COVERS"
S5B_PARTS = [("VEHICLE PURCHASES", ce["veh_purchases"]), ("GASOLINE + OTHER FUELS", ce["gas_fuels"]),
             ("OTHER VEHICLE EXPENSES", ce["other_veh"]), ("PUBLIC + OTHER TRANSPORTATION", ce["public"])]
S5B_PART_FIG = [usd(v) for _n, v in S5B_PARTS]
S5B_OTHER_SUB = "(INSURANCE, REPAIRS, LEASES, LICENSES, FINANCE)"
S5B_TOTAL = usd(ce["transport"])
S5B_TOTAL_SUB = "BLS · 2025 · A HOUSEHOLD'S TRANSPORTATION"
S5B_ROUND = "BLS'S PARTS AS PUBLISHED (ROUNDED)"
S5B_ALL = "ALL HOUSEHOLDS (CONSUMER UNITS) · NEW AND OLD VEHICLES"      # rule 5: line 64 says "every household, new cars and old"
S5B_VEH = f"{BLS_VEHICLES_PER_CU} VEHICLES PER HOUSEHOLD"
S5B_HAVE = f"{BLS_WITH_VEHICLE_PCT}% HAVE ONE OR MORE"
S5B_PURCH = "MANY BOUGHT NO VEHICLE THAT YEAR"
S5B_AXIS_MAX = 14_000
assert abs(sum(v for _n, v in S5B_PARTS) - ce["transport"]) <= 2 and sum(v for _n, v in S5B_PARTS) == 13_490   # BLS rounding ($2)
assert S5B_PART_FIG == ["$5,023", "$2,503", "$4,765", "$1,199"] and S5B_VEH == "1.9 VEHICLES PER HOUSEHOLD"       # 64 "1.9"
assert abs(ce["other_veh"] - (ce["insurance"] + ce["maint"] + ce["rent_lease_lic"] + ce["finance"])) <= 1
assert "many with no purchase that year" in " ".join(CARE.split()) and "At least one vehicle owned or leased" in _DOC

# ---------------------------------------------------------------- 5C (line 65): one new car (AAA) beside a household (BLS): DIFFERENT
# MEASURES, never one sum; the point is the size (AAA's full cost of ONE new car vs all a household spent on transport in 2025)
S5C_HEAD = "ONE CAR · ONE HOUSEHOLD"
S5C_ROWS = [("AAA 2026 · NEW CAR", AAA_TOTAL, AAA_ASSUME, "FULL COST, PER YEAR"),
            ("BLS 2025 · HOUSEHOLD", ce["transport"], "ALL ITS VEHICLES, FUEL, INSURANCE, FARES", "CASH SPENT, PER YEAR")]
S5C_FIG = [usd(v) for _n, v, _a, _b in S5C_ROWS]
S5C_RATIO = f"≈ {aaa_vs_household_transport * 100:.0f}%"
S5C_RATIO_SUB = f"{usd(AAA_TOTAL)} ÷ {usd(ce['transport'])} · {COMPUTED}"
S5C_AAA_LINES = A_COST_SRC_LINES
S5C_BLS_LINES = ("BLS · 2025", "CONSUMER", "EXPENDITURES", dmy(BLS_CE_RELEASED))
S5C_DIFF = A_NOTSUM                                                        # "TWO DIFFERENT MEASURES · NOT A SUM" (1A's words)
S5C_AXIS_MAX = 14_000
assert S5C_FIG == ["$12,863", "$13,492"] and S5C_RATIO == "≈ 95%" and 0.9 < aaa_vs_household_transport < 1.0   # 65 "about as much"
assert S5C_DIFF == "TWO DIFFERENT MEASURES · NOT A SUM" and all(len(s) <= 12 for s in S5C_BLS_LINES + S5C_AAA_LINES)

# ---------------------------------------------------------------- 5D (lines 66-67): used vs new, ILLUSTRATION: every assumption on a receipt
S5D_HEAD = "USED OR NEW · ILLUSTRATION"
S5D_TAG_NEW = ("NEW · AAA 2026", f"AVERAGE MSRP {usd(AAA_MSRP)}")
S5D_TAG_USED = ("3 YEARS OLD", "SAME CAR TYPE")          # rule 5: line 67 says "the same type of car"
S5D_RECEIPTS = [
    ("USED: 3 YEARS OLD", f"{round(KBB_LEFT[USED_AGE] * 100)}% OF NEW LEFT (KBB)", f"× {usd(AAA_MSRP)} AAA MSRP",
     f"= {usd(round(USED_PRICE))} · {COMPUTED}"),
    ("VALUE, YEARS 6-8:", "KBB'S YEAR-5 PACE", "CONTINUED · ASSUMED"),
    (f"USED LOAN: {q3['used_rate']:.2f}%", "EXPERIAN · Q3 2026", "5 YEARS · 15% DOWN"),
    ("INSURANCE, FUEL,", "LICENSE + TAXES:", "SAME · ASSUMED"),
    ("REPAIRS: AAA'S", "NEW-CAR FIGURE", "× 1, 1.5, 2 · ASSUMED"),
    ("BOTH: 5 YEARS,", f"{AAA_MILES:,} MILES", "NEW = AAA 2026"),
]
assert S5D_RECEIPTS[0][1:] == ("61% OF NEW LEFT (KBB)", "× $39,376 AAA MSRP", "= $24,019 · COMPUTED") and USED_AGE == 3   # 67 "three"
assert round(USED_PRICE) == 24_019 and abs(USED_PRICE - 0.61 * AAA_MSRP) < 1e-6
assert S5D_RECEIPTS[2][0] == "USED LOAN: 11.16%" and abs(USED_LOAN - 0.85 * USED_PRICE) < 1e-9          # AAA's 5 years, 15% down
assert abs(_pace - KBB_LEFT[5] / KBB_LEFT[4]) < 1e-12 and S5D_RECEIPTS[5][1] == "75,000 MILES"           # 67 "five ... 75,000"
assert all(len(s) <= 21 for r in S5D_RECEIPTS for s in r)                                               # a receipt line at w 930

# ---------------------------------------------------------------- 5E (lines 68-70): the stacked 5-year tapes, the repair block grows
# per-5-year axis ($0-$70,000, said on screen) in II's six colours and F.PART_ORDER (depreciation charcoal, named since III).
S5E_HEAD = "5-YEAR TOTALS"
S5E_UNIT = "1 TAPE SEGMENT = $5,000 · OVER 5 YEARS"
S5E_SEG = 5_000.0
S5E_AXIS_MAX = 70_000
S5E_MULTS = (1.0, 1.5, 2.0)
S5E_NEW = {k: AAA_PARTS[k] * AAA_YEARS for k in PART_ORDER}                # AAA's parts x 5 (the tape; the figure is AAA's total x 5)
S5E_USED = {m: {"Insurance": W["ins"] * AAA_YEARS, "Fuel": W["fuel_c"] / 100 * AAA_MILES, "Maintenance, repair, tires": MAINT_NEW_5Y * m,
                "Finance charges": USED_FIN_5Y, "Licence, registration, taxes": W["lrt"] * AAA_YEARS, "Depreciation": USED_DEP_5Y}
            for m in S5E_MULTS}
S5E_NEW_FIG = usd(AAA_5Y)
S5E_USED_FIG = {m: usd(round(USED_5Y[m])) for m in S5E_MULTS}
S5E_DEP_FIG = (usd(AAA_DEP_5Y), usd(round(USED_DEP_5Y)))
S5E_INT_FIG = (usd(NEW_FIN_5Y), usd(round(USED_FIN_5Y)))
S5E_DEP_DIFF = f"DEPRECIATION −{usd(round(DEP_SAVING))}"
S5E_INT_DIFF = f"INTEREST +{usd(round(FIN_EXTRA))} · {COMPUTED}"
S5E_DIFF = S5E_DEP_DIFF + " · " + S5E_INT_DIFF
S5E_BOTH = f"BOTH: {AAA_YEARS} YEARS · {AAA_MILES:,} MILES · NEW = AAA 2026"
S5E_GAP = {1.0: f"GAP {usd(round(USED_GAP[1.0]))} · {COMPUTED}", 1.5: f"REPAIRS × 1.5 · GAP {usd(round(USED_GAP[1.5]))} ≈ HALF",
           2.0: f"REPAIRS × 2 · LEVEL ({usd(round(USED_GAP[2.0]))})"}
S5E_REP = {1.5: "× 1.5", 2.0: "× 2"}
S5E_NEW_LABEL = "NEW · AAA 2026"
S5E_USED_LABEL = f"3 YEARS OLD · {ILLUSTRATION}"
S5E_ASSUMED = "REPAIRS × 1, 1.5, 2 · OTHER ASSUMPTIONS AT LEFT"
S5E_C = (LOOPS[2][1] + " " + LOOPS[2][2], "CHEAPER HERE, BY LESS THAN IT LOOKS", f"IT DEPENDS ON REPAIRS · {ILLUSTRATION}")   # answer C
S5E_KEY = [PART_LABEL[k] for k in PART_ORDER]
assert S5E_NEW_FIG == "$64,315" and S5E_USED_FIG == {1.0: "$55,401", 1.5: "$59,800", 2.0: "$64,199"}      # 68, 69, (70: no word)
assert all(abs(sum(S5E_USED[m].values()) - USED_5Y[m]) < 1e-6 for m in S5E_MULTS)                           # the tape = the figure
assert abs(sum(S5E_NEW.values()) - AAA_5Y) <= 2.5                  # AAA's parts x 5 = $64,317.50 (AAA's cents); the figure = AAA's total x 5
assert S5E_DEP_FIG == ("$22,110", "$12,798") and S5E_INT_FIG == ("$5,920", "$6,316")
assert S5E_DIFF == "DEPRECIATION −$9,312 · INTEREST +$396 · COMPUTED" and round(DEP_SAVING, -2) == 9_300   # 69 "about $9,300 ... $396"
assert round(DEP_SAVING) == 22_110 - 12_798 and round(FIN_EXTRA) == 6_316 - 5_920
assert S5E_GAP == {1.0: "GAP $8,914 · COMPUTED", 1.5: "REPAIRS × 1.5 · GAP $4,515 ≈ HALF", 2.0: "REPAIRS × 2 · LEVEL ($116)"}   # 70
assert 0.45 < USED_GAP[1.5] / USED_GAP[1.0] < 0.55 and 0 < USED_GAP[2.0] <= 120                             # "halves"; "gone" (never 0)
assert S5E_C[0] == "USED: REALLY CHEAPER?" and max(USED_5Y.values()) < S5E_AXIS_MAX and AAA_5Y < S5E_AXIS_MAX
assert round(USED_GAP[1.0]) == round(AAA_5Y) - round(USED_5Y[1.0]) and round(USED_GAP[1.5]) == 64_315 - 59_800

# ---------------------------------------------------------------- 5F (line 71): the hand-off to VI
S5F_NEXT = "NEXT: VI · WHAT YOU CAN TAKE"
assert S5F_NEXT.endswith(CHAPTERS[6][1])

# ---------------------------------------------------------------- the U panels of IV and V (the payoff written as a chapter closes)
PAYOFF_OVERRIDE.update({
    4: ("CLOSED · IV · THE LOAN · SAME-RATE ILLUSTRATION", f"84 VS 48 MONTHS: {usd(S4D_DROP)} LESS A MONTH",
        f"ANSWER B: {usd(S4D_EXTRA)} MORE INTEREST"),
    5: ("CLOSED · V · THE BUDGET · USED OR NEW", f"ONE NEW CAR {S5C_RATIO} OF A HOUSEHOLD'S TRANSPORT",
        "ANSWER C: CHEAPER, BY LESS THAN IT LOOKS"),
})
assert PAYOFF_OVERRIDE[4][2] == "ANSWER B: $4,673 MORE INTEREST" and PAYOFF_OVERRIDE[5][1] == "ONE NEW CAR ≈ 95% OF A HOUSEHOLD'S TRANSPORT"
assert set(PAYOFF_OVERRIDE) == {3, 4, 5}
# <<< STAGE-3 BLOCK END


# ======================================================================== (later stages: add your blocks ABOVE this line)
if __name__ == "__main__":
    print("L045_car_true_cost facts: every assert passed.")
    print(f"hook: {A_PAY_FIG} vs {A_COST_FIG} ({A_RATIO}) · {A_ASSUME} · {A_THIRD} · {UNIT}")
    print(f"entry: " + " / ".join(f"{l} {usd(v)}" for l, v, _s in C_ROWS) + f" · {C_UP} · real: " + " / ".join(usd(r) for _l, _n, r in D_ROWS))
    for n, c in CHAPTERS.items():
        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))
