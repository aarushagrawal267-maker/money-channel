"""Research for long film L046_credit_score (7-9 min, airs Fri 19 Feb 2027, 23:30 IST = 18:00 UTC = 1 PM US Eastern). Pillar
money_math. Fact base only: no script.

New topic (as a long film): how a US credit score actually works, in plain maths and real, dated data. Core story in one line: the SAME
$300,000, 30-year fixed mortgage costs $2,095.59 a month at a FICO Score of 780-850 (7.49%) and $2,253.80 at 620-639 (8.25%) - $158 a
month, $56,956 more interest over the loan (rates shown by FICO's consumer site myFICO, loan savings calculator, "Rates as of
12/31/2026", read 1 Jan 2027; payments COMPUTED with the calculator's own formula). A score is a prediction computed from a credit
report (Equifax, Experian, TransUnion each keep one): credit risk scores estimate the odds of falling 90+ days behind within about two
years (VantageScore's own definition; Experian's). FICO's general weights: payment history 35%, amounts owed 30%, length of history 15%,
new credit 10%, credit mix 10% - "The importance of these categories may vary from one person to another." (myFICO, updated Oct 2026).
The average US FICO Score was 714 in April 2026 (FICO, released 25 Aug 2026), down from a peak of 718 (2023) and up from a low of 686
(Oct 2009). On a car: the same average new loan ($43,898, Experian Q3 2026) over 60 months costs $5,050 interest at Experian's super-
prime average rate (4.37%) and $16,965 at subprime (13.69%) - $11,915 more (COMPUTED; tiers are VantageScore 4.0 bands). The script and
film agents must use these figures and must not go beyond them. Researched 1 Jan 2027 (UTC). For education only. Not financial advice.

DATE RULE (brief): every "today" figure carries its period, release date and source. myFICO's rates by score band come from a daily/
weekly survey ("Rates as of 12/31/2026" when read on 1 Jan 2027): they WILL move before airing - re-read on build day and on the day
the description is finalised, recompute with mortgage_gap() below, and change every figure that depends on them together (incl. the
title). FICO publishes its national average twice a year (Spring '26 edition 24 Mar 2026; Fall '26 edition 25 Aug 2026): the Spring '27
edition is likely in late March 2027 - after airing, but check. Experian's Q4 2026 auto-finance report is due around early March 2027
(after airing; Q3 2026 came 3 Dec 2026). Freddie Mac's PMMS is weekly (Thursdays). FHFA's credit-score rules are still changing (FICO
10T not yet eligible for delivery as of its page updated 2 Oct 2026). See TIME_SENSITIVE for wording.

Related films (go deeper, do not repeat their figures as new):
  037_credit_score / 080_credit_score (Shorts, "Credit Score Factors: What Actually Moves Your FICO"; 080 = the film remake of 037, no
          new research): myFICO "What's in my FICO Scores?" checked 22 Nov 2026 - payment history 35, amounts owed 30, length of history
          15, new credit 10, credit mix 10 ("importance can vary by person"); "over a third" (35%); "almost two-thirds" = 35 + 30 = 65%;
          EXAMPLE $300 used of a $1,000 limit = 30% ("Lower is better"); "Checking your own score does not lower it"; "do not open many
          cards at once" (myFICO "only apply for and open new credit accounts as needed"). Sources: myFICO whats-in-your-credit-score,
          amount-of-debt, credit-checks-and-inquiries (all checked 22 Nov 2026). Thumbnail "35%" / "One habit. Guess which". THIS FILM
          re-read the same weights today (page "Updated October 2026", unchanged) and may show them as "the five parts our Short
          covered", going deeper (what each part measures, VantageScore's different weights, the caveat). The $300/$1,000 example is NOT
          reused; utilisation is shown with real data instead (Experian's averages by band, myFICO's 850 profile). 080 is the natural door
          into this film (owner action, Studio "Related video" -> L046 once public).
  014_minimum_payment_trap_us / 096_minimum_payment_trap (Shorts, "Credit Card Minimum Payment Trap: $5,000 Takes 16 Years"): $5,000 at
          an assumed 22% APR, minimum = 1% + interest ($35 floor): ~16 years, >$7,500 interest; $300 a month: 21 months, ~$1,000. NOT used.
          (013_minimum_due_trap is the Rs version.)
  L025_credit_cards_business (long, how card issuers make money): CFPB card-market report (30 Dec 2025, 2024 data) - deep subprime hold
          ~14% of card accounts but 40% of late fees; superprime + prime plus 59% of accounts, 7.8% of late fees; rewards redeemed by tier
          (superprime $18.5B ... below-prime $2.9B); Fed card rate 22.36% (Q3 2026, preliminary). NOT repeated: this film does not show
          card pricing, fees or rewards by tier.
  L029_debt_payoff (long, avalanche vs snowball; NY Fed Q3 2026 household debt $19.1T, card balances $1.29T): NOT repeated; this film
          gives no payoff method and no debt totals.
  021_bnpl / 081_bnpl (Shorts, how BNPL makes money: CFPB merchant fee 3.08% in 2021): this film mentions BNPL only as a dated
          credit-reporting / scoring change.
Analytics [ANALYTICS] (docs/analytics/2026-12-30.md): YouTube search = 35% of views (up from 9%); money-math answers people search for
hold viewers best; searchable question-style titles; long films get almost no impressions on their own and need links from Shorts.

Units: US dollars, nominal. APR = annual percentage rate; loan maths uses r = APR / 12 and the standard amortising payment A = P r / (1 -
(1 + r)^-n) - the same formula myFICO's calculator script uses (READ: calMonthlyPayment in myf_interest_rate.js). "pp" = percentage
point. ASCII is used for quote marks and dashes (an em dash in a source is written " - "); the registered-trademark signs are dropped.
READ     = opened today (1 Jan 2027) and read there in full text (myFICO pages and its rates feed api.myfico.com/v5/interest_rates (JSON);
           Experian PDF (charts read as rendered slide images 3, 33, 45, 46) and Experian web pages; VantageScore pages and PDF;
           consumerfinance.gov pages; fhfa.gov pages; law.cornell.edu FCRA text; freddiemac.com PMMS page; the bureaus' own joint
           releases on experianplc.com and newsroom.transunion.com; FICO's Business Wire releases as syndicated word-for-word on
           markets.financialcontent.com, because fico.com, investors.fico.com and businesswire.com refuse this machine).
READ*    = read through a page-reading tool that returns quotes/summaries (fico.com blog posts; consumer.ftc.gov and ftc.gov pages;
           Wikimedia Commons file pages), because those sites refuse or garble direct downloads from this machine.
SECOND   = seen only second-hand: a news report or a search-result snippet. Never on screen as fact without its label; better left out.
COMPUTED = arithmetic here from READ figures (asserted below). ILLUSTRATION = an ASSUMED figure chosen here to show the arithmetic
           (never a forecast, never a promise, never anyone's real loan).
Refused or unreachable today: fico.com newsroom and latest-thinking pages (bot wall; the page tool returned empty pages),
investors.fico.com and businesswire.com (403) - FICO's releases were read in their Business Wire text syndicated on
markets.financialcontent.com; the FICO Score Credit Insights report itself (fico.com, empty) was NOT read, so its charts (e.g. a full
FICO distribution by band or averages by age) are not used; ftc.gov / consumer.ftc.gov direct (404 to a plain client; read through the
page tool); api.openverse.org (429, throttled for ~14 hours); streetinsider.com, banking.nh.gov (403); barchart.com (empty).

Sources (tag, date, what was taken):
  [MYFICO-FACTORS] myFICO (FICO's consumer site), "What's in your credit score?" (www.myfico.com/credit-education/whats-in-your-credit-
          score), "Updated October 2026", "Reviewed by FICO Experts". READ. Exact: "FICO Scores are calculated using many different
          pieces of credit data in your credit report. This data is grouped into five categories: payment history (35%), amounts owed
          (30%), length of credit history (15%), new credit (10%), and credit mix (10%)."; "The percentages above reflect how important
          each of the categories is in determining how your FICO Scores are calculated. The importance of these categories may vary from
          one person to another."; "Because your report and scores are always evolving, it's not possible to measure the exact impact of
          a single factor on your FICO Score without looking at your entire report."; "Your FICO Score is calculated only from the
          information in your credit report (with the exception of your UltraFICO Score, which considers consumer-permissioned banking
          account data)."; "Your FICO Score does not factor in the following personal information: Your race, color, religion, national
          origin, sex, or marital status / Your age / Where you live / Child or family support obligations"; "FICO Scores also don't
          factor in the following financial information: Your salary, occupation, title, employer, date employed, or employment history
          / Any interest rate being charged on a particular credit card or other account / The type of credit you are requesting";
          "However, lenders might assess some of these financial factors when making their own lending decisions."; payment history:
          "Research shows that your track record of payment tends to be the strongest predictor of the likelihood that you'll pay all
          debts as agreed, which is why it makes up 35% of your score."; 'A few late payments are not an automatic "score-killer." An
          overall good credit history can outweigh one or two instances of late credit card payments.'; length: "In general, having a
          longer credit history is positive for your FICO Scores, but it's not required for a good credit score."; length counts "the
          age of your oldest account, the age of your newest account, and an average age of all your accounts"; mix: "It's not
          necessary to have one of each. Since credit mix is only 10% of your FICO Score, it most likely won't be a key factor in
          determining whether or not you obtain credit from lenders."; new credit: "FICO Scores only consider inquiries from the last
          12 months, although inquiries remain on your credit report for two years."
  [MYFICO-WHAT] myFICO, "What is a FICO Score and why is it important?" (www.myfico.com/credit-education/what-is-a-fico-score; undated,
          read 1 Jan 2027). READ. "A FICO Score is a three-digit number, ranging from 300 to 850, developed by the Fair Isaac Corporation
          (FICO). It is calculated using your credit report data."; "You can think of a FICO Score as a summary of your credit report.";
          "A good FICO Score is generally considered to be 670 or above. Scores of 740 and above are considered very good, and scores of
          800 or higher are exceptional."; table: Below 580 Poor / 580 to 669 Fair / 670 to 739 Good ("near or slightly above the average
          of U.S. consumers") / 740 to 799 Very Good / 800 and above Exceptional; "Thirty five years ago, FICO debuted FICO Scores"
          (versions page: "lenders first started using FICO Scores in 1989"); "Before the first FICO Score, there were many different
          scores, all with different ways of being calculated (some even including gender and political affiliation)."; FICO's claim
          "used by 90% of top lenders" (marketing claim - attribute or leave out).
  [MYFICO-VERSIONS] myFICO, "FICO Scores Versions" (www.myfico.com/credit-education/credit-scores/fico-score-versions; undated). READ.
          "...in addition to the most widely used version, FICO Score 8."; table: widely used FICO Score 9 / 8; auto FICO Auto Score 9, 8
          and 2 (Experian), 5 (Equifax), 4 (TransUnion); cards FICO Bankcard Score 9, 8, 2/3 (Experian), 5, 4; mortgages "FICO Score 5
          (Equifax), FICO Score 4 (TransUnion), or FICO Score 2 (Experian)"; newest FICO Score 10, 10T, Auto 10, Bankcard 10; "Base FICO
          Scores, such as FICO Score 8, are designed to predict the likelihood of not paying as agreed in the future on any credit
          obligation, whether it's a mortgage, credit card, student loan or other credit product."; "The industry-specific versions range
          from 250-900 (compared to 300-850 for base FICO Scores) and higher scores continue to equate to lower risk."; "It is up to each
          lender to determine which credit score they will use"; FICO 10T: "the 'trended data' considers a longer historical time frame
          (the previous 24 months or longer) of the balance and/or credit limit"; FICO 9: "Any third-party collections (including medical)
          that have been paid off no longer have a negative impact." and "Rental history, when it's reported, factors into the score."
  [MYFICO-AMOUNTS] myFICO, "What is Amounts Owed?" (.../credit-scores/amount-of-debt; undated). READ. "Amounts owed on accounts determines
          30% of a FICO Score"; "the amount of debt you have is not as significant to your credit score as your credit utilization";
          "In some cases, a low credit utilization ratio will have a more positive impact on your FICO Scores than not using any of your
          available credit at all."; "So even if you pay your credit card balances in full each month, your account balance won't
          necessarily show on your credit report as $0." (the reported balance is "typically the balance from your latest monthly
          statement").
  [MYFICO-UTIL-BLOG] myFICO blog, "Credit Utilization Ratio: How It Affects Scores" (.../blog/accounts-credit-utilization-ratio;
          datePublished 24 Jun 2024, dateModified 2 Nov 2026). READ. "A low utilization rate might be better for your FICO Score than 0%
          utilization."; "You don't have to carry a balance to have credit utilization because card issuers generally report your account
          information before your bill is due."; "Some people recommend keeping individual account and overall utilization rates under
          30%. But the 30% point doesn't determine who has good or bad credit. A lower utilization rate could be even better - for
          example, people with 850 FICO Scores have an average overall utilization rate around 4.1%."; "This is why closing a paid-off
          credit card might increase your utilization rate - the available credit on the card will no longer be included in your total
          available credit."; "the FICO Score generally excludes HELOCs from credit utilization calculations".
  [MYFICO-850] myFICO blog, "Profile of a 'Perfect' 850 FICO Score" (datePublished 1 Nov 2023, modified 2 Nov 2026; data April 2023).
          READ. 850 scorers: "average revolving utilization ratio was low - just 4.1%"; average $13,000 non-mortgage balances; average age
          of oldest account 30 years; "about 10%" had a hard inquiry in the past 12 months, "about 25%" opened a new account in the past
          year; "about 1.7% of people who meet the minimum requirements for a FICO Score had an 850" (April 2023).
  [MYFICO-800] myFICO blog, "The Traits of the 800 FICO Credit Score Holder" (8 Mar 2017). READ. '"exceptional" credit score holders use
          about 7% of their available credit'; "closing old, inactive credit accounts can lower your score". OLD (2017) - context only.
  [MYFICO-INQ] myFICO, "Does checking your credit score lower it?" (.../credit-reports/credit-checks-and-inquiries), "Updated December
          2026". READ. "Checking your own credit score does not lower it."; "This is considered a soft inquiry and has no impact on your
          FICO Scores."; "Only hard inquiries, such as actively applying for credit, can temporarily affect your score, typically by less
          than five points."; "For most people, one additional credit inquiry will take less than five points off their FICO Scores.";
          "Inquiries can have a greater impact if you have few accounts or a short credit history."; "Statistically, people with six
          inquiries or more on their credit reports can be up to eight times more likely to declare bankruptcy than people with no
          inquiries on their reports."; "Hard inquiries can stay on your report for up to two years, but they only affect FICO Scores for
          one year."; rate shopping: "For FICO Scores calculated from older versions, this shopping period is any 14-day span. For FICO
          Scores calculated from the newest version, the shopping period is any 45-day span. Each lender chooses which version of the
          FICO scoring formula it wants the credit bureau to use to calculate your FICO Scores."; "FICO Scores also ignore inquiries made
          in the 30 days prior to scoring" (mortgage, auto, student loans); "Even repeated self-checking is still a soft inquiry, so
          there's no penalty for checking often."
  [MYFICO-PAYMENT] myFICO, "What is Payment History?" (undated). READ. "Bankruptcies will stay on your credit report for 7-10 years,
          depending on the type"; "Third party collection accounts stay on the credit report for seven years from the original
          delinquency date"; "The older a credit problem, the less it counts toward your credit score."; "older items and items with small
          amounts will count less than recent items or those with larger amounts."
  [MYFICO-LSC] myFICO "Loan Savings Calculator" (www.myfico.com/credit-education/calculators/loan-savings-calculator/) and the rates
          feed its page script loads (https://api.myfico.com/v5/interest_rates, JSON, fetched 1 Jan 2027 12:18 UTC; script
          /credit-education-static/js/myfico/myf_interest_rate.js read). READ. Every loan type's footer: "Rates are not guaranteed and
          subject to change. Source: Curinos LLC, data is obtained from proprietary survey data and/or public sources ... Rates as of
          12/31/2026." 30-Year Fixed ("Rates based on an 80% Loan-to-Value Ratio for a single family, owner-occupied property"; the
          page's default loan amount $300,000, the feed names the product "30-Year-Fixed-Depository-$350,000"): MYFICO_30Y below. Auto
          ("Rates based on 100% Loan-to-Value Ratio"; default amount $25,000): MYFICO_AUTO below. The page's own sentence: "A FICO Score
          of [top band] over a FICO Score of [bottom band] would: Save [x] per month / Save [y] for the lifetime of the loan" - the script
          takes the highest and lowest bands shown, rounds the payment to whole dollars, and computes lifetime interest from the payment
          to the cent (replicated in myfico_display() below). Scores below 620 (mortgage) / 640 (auto) are not shown.
  [FICO-AVG-2024-03] FICO blog, Can Arkali, "Average U.S. FICO Score at 717 as More Consumers Face Financial Headwinds", 6 Mar 2024
          (www.fico.com/blogs/average-u-s-fico-score-717-more-consumers-face-financial-headwinds). READ*. Figure 1 "Average FICO Score 8",
          October 2005 to October 2023 (FICO_AVG below); "as of October 2023, the national average FICO Score now stands at 717";
          average credit utilization 35% (Oct 2023), 34% (Apr 2023), 33% (Apr 2020), 34% (Oct 2019).
  [FICO-AVG-2023-10] FICO blog, Can Arkali, "Average U.S. FICO Score at 718", 30 Oct 2023. READ*. "Now in 2023, the U.S. average FICO
          Score as of April stands at 718."; first pandemic year 708 -> 716.
  [FICO-AVG-2024-10] FICO blog, Can Arkali, "Average U.S. FICO Score stays at 717 ...", 9 Oct 2024. READ*. "The national average FICO
          Score dropped by one point from April 2023 to April 2024." (718 -> 717); "As of April 2024, the average credit card utilization
          grew to 35%."
  [FICO-AVG-2025-04] FICO press release "Average U.S. FICO Score Drops to 715", April 16, 2025, 08:00 EDT (Business Wire 20250416797336;
          read on markets.financialcontent.com). READ. "the national average U.S. FICO Score stands at 715. This marks a decline of one
          point from January 2025 and a two-point drop from April 2024, partly driven by the resumption of federal student loan
          delinquency reporting"; 90+ day delinquency in the past six months 7.4% (Jan 2025) -> 8.3% (Feb 2025). FICO blog, Tommy Lee, same
          day (www.fico.com/blogs/student-loan-delinquencies-lower-average-fico-score-715), READ*: "As of February, the national average
          FICO Score stands at 715."; average credit card utilization 36.1% (Feb 2025), "higher than the pre-pandemic benchmark of 35.0% in
          January 2020".
  [FICO-CI-2025-09] FICO release "FICO Releases Inaugural FICO Score Credit Insights Report ...", September 16, 2025 (Business Wire,
          syndicated). READ. "National Average FICO Score at 715 : The average score dipped two points from 2024 (although remained stable
          since FICO's last update)"; "The middle score range (600-749) shrank from 38.1% of the population in 2021 to 33.8% in 2025";
          Gen Z (18-29) "down three points year-over-year"; bankcard "utilization climbing to 35.5%".
  [FICO-CI-2026-03] FICO release "FICO Score Credit Insights Report: Average FICO Score Dips to 714", March 24, 2026, 08:00 EDT (Business
          Wire 20260324459421, syndicated). READ. "the average U.S. FICO Score declined to 714, continuing a gradual downward trend since
          2023, even though a record 48.1% of consumers now have FICO Scores of 750 or higher."; "falling 2 points in the last year";
          "48.1% of U.S. consumers now have FICO Scores of 750 or higher, up from 43.3% in 2019."; Harris Poll for FICO (Feb 2-4, 2026,
          2,059 adults): "Two-thirds (67%) either incorrectly believe income directly affects credit scores or acknowledge they are unsure".
  [FICO-CI-2026-08] FICO release "FICO Score Credit Insights Report: Average FICO Score Holds Steady at 714 as Consumers Show
          Resilience", August 25, 2026, 08:00 EDT (Business Wire 20260825819428, syndicated). READ. "the average U.S. FICO Score held
          steady at 714, unchanged since October 2025 but down one point from a year ago"; "The national average FICO Score was flat from
          October 2025 to April 2026, down one point year-over-year."; "Gen Z and Millennials have posted the largest FICO Score gains
          since before the pandemic - up 17 and 10 points, respectively"; survey (The Harris Poll for FICO, July 20-22, 2026, 2,078 US
          adults, +/- 2.7 pp): "more than 1 in 4 (27%) believe checking your credit score lowers it, and nearly two-thirds (65%) either
          incorrectly believe income factors into a credit score or are unsure."; "72% of Americans check their score multiple times a
          year or more often"; quote (Jenelle Dito, vice president of consumer empowerment programs and partnerships at FICO): "Simple
          actions such as paying on time and keeping balances low are two of the most powerful things anyone can do to strengthen their
          FICO Score."
  [FICO-BNPL-2025] FICO release "FICO Unveils Groundbreaking Credit Scores That Incorporate Buy Now, Pay Later Data", June 23, 2025,
          08:00 EDT (Business Wire 20250623623014, syndicated). READ. "FICO Score 10 BNPL and FICO Score 10 T BNPL, the first credit scores
          from a leading credit scoring provider to incorporate Buy Now, Pay Later (BNPL) data"; "will initially each be offered side-by-
          side with existing versions of the FICO Score"; "expected to be available in the Fall of 2025" (availability/adoption NOT
          confirmed today).
  [VS-GUIDE-2025] VantageScore, "The Complete Guide to Your VantageScore 4.0 Credit Score" (vantagescore.com/consumers/blog/the-complete-
          guide-to-your-vantagescore), "Published: June 26, 2025". READ. VantageScore 3.0 weights: payment history 40%, depth of credit
          21%, credit utilization 20%, balances 11%, recent credit 5%, available credit 3%; "The VantageScore 4.0 model has made a few
          changes to this formula, emphasizing payment history and new credit a little more and balances and depth of credit a little
          less." 4.0: payment history 41%, depth of credit 20%, credit utilization 20%, recent credit 11%, balances 6%, available credit
          2%; late payments "stay on your credit report for seven years, but their effect diminishes over time"; "VantageScore 4.0
          considers your credit utilization ratio for up to two years prior" (3.0: the previous month).
  [VS-FAQ] VantageScore, "Consumer FAQs" (vantagescore.com/consumers/consumer-faqs; undated, read 1 Jan 2027). READ. "Since 2006,
          VantageScore has developed four model versions numbered 1.0 to 4.0. Each model was developed with the goal of more accurately
          classifying consumers by their likelihood of default over the subsequent next 24 months. Defaults occur when a consumer is 90
          days late on a credit agreement."; "Scores usually range from 300 to 850"; "The largest NCRAs in the U.S. are Equifax,
          Experian, and TransUnion. Each credit bureau collects information on 250+ million consumers."; "VantageScore is not a credit
          bureau"; "If you miss a payment, lenders and credit card issuers will likely report it to credit bureaus after 30 days. The Fair
          Credit Reporting Act allows late payments to stay on credit files for up to seven years."; "Credit inquiries within a 14-day
          period are counted as a single inquiry."; "VantageScore 3.0 and 4.0 credit-scoring models exclude medical debt."
  [EXPERIAN-RISK-2012] Experian Insights blog, "Everything you wanted to know about credit risk scores but were afraid to ask" (part 1),
          datePublished 15 Aug 2012. READ. "A credit risk score predicts the probability that a consumer will become 90 days past due or
          greater on any given account over the next 24 months. A three digit risk score relates to probability; or in some circles,
          probability of default." (Its worked examples use an old 501-990 VantageScore scale: NOT used.)
  [EXPERIAN-AVG-2026] Experian, "What Is the Average Credit Score in the US?", by Chris Horymski, Mar 30, 2026 (www.experian.com/blogs/
          ask-experian/what-is-the-average-credit-score-in-the-u-s/). READ. Experian data, September of each year: average FICO Score 713
          in 2025 ("a two-point decline from 2024"; Experian's own data - differs from FICO's national series); percentage of consumers by
          FICO Score range 2024 / 2025 (EXP_DIST); average FICO Score by generation (EXP_GEN; "ages as of 2025"); average credit card
          utilization 29% in 2023, 2024, 2025; average utilization by FICO Score range, Sept 2025 (EXP_UTIL_BY_BAND); Experian's text:
          "consumers with the best scores tend to keep credit card utilization under 10%". Experian's own rule-of-thumb lines ("keeping your
          balances below 30% ... can help protect your score") are not used as fact.
  [EXPERIAN-Q3-2026] Experian, "State of the Automotive Finance Market Q3 2026" (www.experian.com/content/dam/noindex/na/us/automotive/
          finance-trends/2026/experian-safm-q3-2026.pdf, 68 slides, PDF created 30 Nov 2026). READ (slides rendered and read). Slide 3
          "Risk Tiers" (VantageScore 4.0): Super prime 781-850, Prime 661-780, Nonprime 601-660, Subprime 501-600, Deep subprime 300-500.
          Slide 46 "Average loan rate", Q3 2026 (EXP_RATE); YOY change (EXP_RATE_YOY) - note: the slide's title says used rates "decrease
          across all risk segments" but its own chart shows +0.11 / +0.08 / +0.01 for the three lower used tiers: quote the numbers, not
          the title. Slide 45 average monthly payment by tier (EXP_PAY_BY_TIER). Slide 33: average new loan $43,898 at 6.36% over 69.26
          months, $773 a month; used $28,358 at 11.16%, 68.02 months, $551 (same figures L045 read).
  [EXPERIAN-PR-2026-12-03] Experian press release "Car Segment Gains Ground in New Vehicle Financing in Q3 2026, According to Experian
          Automotive", December 3, 2026 (Business Wire 20261203739697; date from its URL and search listing - SECOND for the date, the
          same release L045 READ).
  [CFPB-SCORE] CFPB, "What is a credit score?" (www.consumerfinance.gov/ask-cfpb/what-is-a-credit-score-en-315/), last reviewed Sep 02,
          2026. READ. "A credit score is a prediction of your credit behavior, such as how likely you are to pay a loan back on time, based
          on information from your credit reports."; "Companies use a mathematical formula - called a scoring model - to create your credit
          score from the information in your credit report."; 'You do not have just "one" credit score. Each credit score depends on the
          data used to calculate it, and it may differ depending on the scoring model (which itself may depend on the type of loan product
          the score will be used for), the source of the data used, and even the day when it was calculated.'; "Most credit scores range
          from 300-850."; scores are also used "for tenant screening and insurance".
  [CFPB-REPORT] CFPB, "What is a credit report?" (.../what-is-a-credit-report-en-309/), last reviewed Oct 29, 2026. READ. "A credit report
          is a statement that has information about your credit activity and current credit situation such as loan paying history and the
          status of your credit accounts."; "Most people have more than one credit report."; "Creditors are not required to report to
          every credit reporting company."
  [CFPB-NEGATIVE] CFPB, "How long does information stay on my credit report?" (.../how-long-does-negative-information-remain-on-my-credit-
          report-en-323/), last reviewed Sep 02, 2026. READ. "Credit reporting companies can generally report negative information about
          your credit account payment history for up to seven years, and may report positive information for longer."; "A credit
          reporting company generally can report most negative information for seven years."; "Bankruptcies can stay on your report for
          up to ten years."; lawsuits/judgments: seven years or the statute of limitations, whichever is longer; limits do not apply for a
          job paying more than $75,000 a year or more than $150,000 of credit or life insurance; "However, no one has the right to remove
          negative information, such as late payments, from a credit report if it is accurate. You can only get your credit report fixed
          if it contains errors, and you can do that on your own at no cost."
  [CFPB-GOOD] CFPB, "How do I get and keep a good credit score?" (.../how-do-i-get-and-keep-a-good-credit-score-en-318/), last reviewed
          Oct 29, 2026. READ. "Many experts recommend using less than 30 percent of your total credit limit. Consumers with the highest
          credit scores often use less than 10 percent. You don't need to carry a balance on credit cards to get a good score. In fact, you
          don't need outstanding debt at all. Paying off the balance in full each month helps get you the best scores and keeps your
          interest costs as low as possible."; "Most credit scores consider repayment history as the number one factor"; "If you apply for
          a lot of credit over a short period of time, it may appear to lenders that you are dealing with financial setbacks."
  [CFPB-PAYOFF] CFPB, "Will paying off my credit card balance every month improve my credit score?" (...-en-1293/), last reviewed Jan 29,
          2024. READ. "However, credit scores are calculated at different times, so if your score is calculated on a day you have a high
          balance, this could affect your score even if you pay off the balance in full the next day."
  [CFPB-DISPUTE] CFPB, "How do I dispute an error on my credit report?" (...-en-314/), last reviewed Sep 02, 2026. READ. "You have the
          right to dispute errors on your credit report. Fixing an error generally means contacting both the credit reporting company and
          the company that provided the information."; "Furnishers generally must investigate and respond to your dispute within 30 days
          of when they receive the dispute." (The bureaus' contact lines on that page are NOT for screen.)
  [FCRA] Fair Credit Reporting Act, 15 U.S.C. 1681c(a) and (c), 1681i(a)(1) (www.law.cornell.edu/uscode/text/15/1681c and /1681i).
          READ. 1681c(a)(1): "Cases under title 11 or under the Bankruptcy Act that, from the date of entry of the order for relief or the
          date of adjudication, as the case may be, antedate the report by more than 10 years."; (a)(4): "Accounts placed for collection
          or charged to profit and loss which antedate the report by more than seven years."; (a)(5): "Any other adverse item of
          information, other than records of convictions of crimes which antedates the report by more than seven years."; (c): the 7-year
          period for a collection / charge-off starts "upon the expiration of the 180-day period beginning on the date of the commencement
          of the delinquency"; 1681i(a)(1)(A): a reinvestigation "before the end of the 30-day period beginning on the date on which the
          agency receives the notice of the dispute", extendable "for not more than 15 additional days" if the consumer sends relevant
          information. (Title 11 = all bankruptcy chapters; the law sets 10 years as the outer limit. myFICO: "7-10 years, depending on
          the type" - the bureaus' own practice for Chapter 13 is not READ here.)
  [NCRA-MED-2022-03] Equifax, Experian and TransUnion joint release "Equifax, Experian, and TransUnion Support U.S. Consumers With Changes
          to Medical Collection Debt Reporting", ATLANTA / COSTA MESA / CHICAGO, March 18, 2022 (www.experianplc.com/media/latest-news/
          2022/...). READ. "These joint measures will remove nearly 70% of medical collection debt tradelines from consumer credit
          reports"; "Effective July 1, 2022, paid medical collection debt will no longer be included on consumer credit reports. In
          addition, the time period before unpaid medical collection debt would appear on a consumer's report will be increased from 6
          months to one year"; "In the first half of 2023, Equifax, Experian and TransUnion will also no longer include medical collection
          debt under at least $500 on credit reports."
  [NCRA-MED-2022-07] Joint release "First Changes to Reporting of Medical Collection Debt Roll Out July 1, 2022" (experianplc.com). READ.
          "Effective July 1, 2022, all medical collection debt that has been paid by the consumer in full will no longer be included on
          U.S. consumer credit reports." (release date not printed in the text read; the date in the title is the effective date).
  [NCRA-MED-2023-04] Joint release "Equifax, Experian and TransUnion Remove Medical Collections Debt Under $500 From U.S. Credit Reports",
          APRIL 11, 2023 (newsroom.transunion.com/...). READ. "medical collection debt with an initial reported balance of under $500 has
          been removed from U.S. consumer credit reports. With this change, now nearly 70 percent of the total medical collection debt
          tradelines reported to the Nationwide Credit Reporting Agencies (NCRAs) are removed from consumer credit files."
  [CFPB-MED-BLOG] CFPB blog (archived) "Have medical debt? Anything already paid or under $500 should no longer be on your credit report"
          (May 8, 2023). READ. "This last step went into effect on April 11, 2023"; "in 2021, 43 million people had allegedly unpaid
          medical bills on their credit reports"; "this doesn't include credit card collections, even if you used your credit card to pay
          for a medical expense under $500."
  [CFPB-MED-RULE] CFPB newsroom (archived) "CFPB Finalizes Rule to Remove Medical Bills from Credit Reports", JAN 07, 2025, with the
          CFPB's own notice (read today): "On July 11, 2025, the U.S. District Court of the Eastern District of Texas vacated the Consumer
          Financial Protection Bureau's rule, Prohibition on Creditors and Consumer Reporting Agencies Concerning Medical Information
          (Regulation V), upon the joint request of the Bureau and the plaintiffs in Cornerstone Credit Union League v. CFPB. The court
          agreed with the Bureau and the plaintiffs that the rule exceeded the Bureau's statutory authority and was contrary to the Fair
          Credit Reporting Act (FCRA) ..." READ. (NPR, 15 Jul 2025, SECOND context: "More than a dozen states have introduced laws" on
          medical debt and credit - not researched, OUT.)
  [NCRA-WEEKLY-2023] Joint release "Equifax, Experian and TransUnion Support US Consumers With Ongoing Availability of Free Weekly Credit
          Reports", ATLANTA and COSTA MESA, Calif. and CHICAGO - September 18, 2023 (experianplc.com). READ. "This free service was first
          introduced at the onset of the COVID-19 pandemic ... It has been permanently extended by the NCRAs"; "Consumers can access their
          free credit reports each week from each of the three credit reporting agencies at www.AnnualCreditReport.com."
  [FTC-FREE] FTC Consumer Advice, "Free Credit Reports" (consumer.ftc.gov/articles/free-credit-reports; page shows "June 2026"). READ*.
          "All three nationwide credit bureaus have permanently extended a program that lets you check your credit report from each once
          a week for free"; "Only one website - AnnualCreditReport.com - is authorized to fill orders" (quotes as returned by the page
          tool - verify wording on build day before a RECREATION card).
  [FTC-ERRORS-2013] FTC press release "In FTC Study, Five Percent of Consumers Had Errors on Their Credit Reports That Could Result in
          Less Favorable Terms for Loans", February 11, 2013 (www.ftc.gov/news-events/news/press-releases/2013/02/ftc-study-five-percent-
          consumers-had-errors-their-credit-reports-could-result-less-favorable-terms); report: "Section 319 of the Fair and Accurate
          Credit Transactions Act of 2003: Fifth Interim Federal Trade Commission Report to Congress Concerning the Accuracy of Information
          in Credit Reports". READ*. 1,001 participants, 2,968 credit reports; "one in five consumers had an error on at least one of their
          three credit reports"; "five percent of consumers had errors on one of their three major credit reports" that could lead to
          less favourable terms; "Slightly more than one in 10 consumers saw a change in their credit score"; "One in five consumers had
          an error that was corrected by a credit reporting agency (CRA) after it was disputed". (A 2015 follow-up report exists; not read.)
  [FHFA-CS] FHFA, "Credit Scores" policy page (www.fhfa.gov/policy/credit-scores), "Last updated: October 2, 2026". READ. Timeline
          (FHFA_TIMELINE below): Oct 24, 2022 validation and approval of FICO 10T and VantageScore 4.0; Jan 16, 2025 implementation date
          moved "to a date to be determined"; July 8, 2025 interim policy - lenders may use "either the VantageScore 4.0 credit score model
          or the Classic FICO model"; April 22, 2026 implementation of VantageScore 4.0 "Through a limited rollout"; July 1, 2026 historical
          FICO 10T data published; September 9, 2026 VantageScore 4.0 opened to "all approved lenders"; September 30, 2026 upfront fees
          aligned across Classic FICO and VantageScore 4.0; "FICO 10T is not currently eligible for delivery"; "Classic FICO is expected to
          be retired at a future date, but no retirement date has been announced."; "Lenders will be required to use the same credit score
          model (Classic FICO or VantageScore 4.0) for all borrowers on a given loan."
  [FHFA-2026-04-22] FHFA news release "Homebuying Advances Into New Era of Credit Score Competition", 04/22/2026. READ. Facts only: FHA
          "will permit the use of VantageScore 4.0 and FICO 10T"; Fannie Mae and Freddie Mac "updating their selling guides with the new
          scores and immediately accepting Vantage-scored loans from approved lenders". The release's officials' names, political quotes
          and claims are OUT.
  [PMMS-2026-12-31] Freddie Mac, Primary Mortgage Market Survey (www.freddiemac.com/pmms), read 1 Jan 2027. READ. "The 30-year fixed-rate
          mortgage averaged 7.25% as of December 31, 2026, up from last week when it averaged 7.21%. A year ago at this time, the 30-year
          FRM averaged 6.15%." (Cross-check only: a national average, not a rate by score.)
  [CFPB-BNPL-2022] CFPB blog (archived) "Buy now, pay later and credit reporting", JUN 15, 2022. READ. "Until recently, few BNPL lenders
          furnished information about consumers to the nationwide consumer reporting companies"; "each of the three largest NCRCs ... has
          described its plans to accept BNPL payment data. However, the NCRCs plans vary".
  [EFX-BNPL-2022] Equifax newsroom, "Buy Now, Pay Later credit reporting" (www.equifax.com/newsroom/all-news/-/story/-buy-now-pay-later-
          credit-reporting/; dated May 9, 2022 in a search listing - date SECOND). READ (text). BNPL providers could report "pay-in-four"
          loans "beginning on February 28, 2022"; "BNPL installment tradelines will be suppressed from the calculation of existing models
          such as FICO and VantageScore."
  [SHORTS] pipeline/specs/037_credit_score.py, 037_credit_score.json, 080_credit_score.json, films/080_credit_score/script.json
          fact_notes, 014_minimum_payment_trap_us.json, 096_minimum_payment_trap.json, L025_credit_cards_business.json and films/L025
          .../facts.py, L029_debt_payoff.json, 021_bnpl.json, 081_bnpl.json (read today): the figures listed above.
  SECOND only (not for screen; most left out):
  [FICO-AGE-SECOND] A search summary of coverage (Bloomberg Law, Sept 2025) of FICO's inaugural report: Gen Z (18-29) average 676, "39
          points lower than the national average". Not in the FICO release text read -> OUT (Experian's READ generation table is used).
  [FHA-ML-SECOND] Third-party summaries: FHA lenders may use FICO 10T / VantageScore 4.0 for case numbers from 1 Jan 2027 (HUD
          Mortgagee Letter 2026-11). Not read at HUD -> OUT (FHFA's READ release says only "will permit").
  [CFPB-MED-SIZE-SECOND] News reports of the CFPB's estimate of medical debt the rule would have removed ($49 billion, 15 million
          people). Not on the CFPB page read -> OUT.
"""

from datetime import date

AIR_DATE = date(2027, 2, 19)
RESEARCHED = date(2027, 1, 1)


def payment(principal, apr, months):
    """Standard amortising loan: A = P r / (1 - (1 + r)^-n), r = APR / 12 (myFICO's calMonthlyPayment uses the same formula)."""
    r = apr / 12
    return principal * r / (1 - (1 + r) ** -months)


def total_interest(principal, apr, months):
    return payment(principal, apr, months) * months - principal


def myfico_display(principal, apr, months):
    """What myFICO's page shows: payment rounded to whole dollars; interest = round(payment to the cent x n - P)."""
    a = payment(principal, apr, months)
    return round(a), round(round(a, 2) * months - principal)


# ================================================================ 1. what a score is [MYFICO-*] [VS-*] [CFPB-*] [EXPERIAN-RISK-2012]
BASE_RANGE = (300, 850)                                            # base FICO Scores; most VantageScore / "most credit scores" (CFPB)
INDUSTRY_RANGE = (250, 900)                                        # FICO Auto / Bankcard Scores
MYFICO_RATINGS = {"Poor": (300, 579), "Fair": (580, 669), "Good": (670, 739), "Very good": (740, 799), "Exceptional": (800, 850)}
FICO_FIRST_USED = 1989                                             # "lenders first started using FICO Scores in 1989" [MYFICO-VERSIONS]
PREDICTION_WINDOW = dict(days_late=90, months=24)                  # VantageScore's stated default definition; Experian's general one
BUREAUS = ("Equifax", "Experian", "TransUnion")                    # "Each credit bureau collects information on 250+ million consumers"
BUREAU_FILES_MIN_MILLION = 250
FICO_VERSIONS = {   # what myFICO's versions page lists (record only what it says)
    "Most widely used": "FICO Score 8",
    "Also widely used": "FICO Score 9",
    "Mortgage (Classic FICO)": "FICO Score 2 (Experian), 5 (Equifax), 4 (TransUnion)",
    "Auto lending": "FICO Auto Score 2/5/4, 8, 9 (range 250-900)",
    "Credit cards": "FICO Bankcard Score 2/3, 4, 5, 8, 9 (range 250-900)",
    "Newest": "FICO Score 10, 10T, Auto 10, Bankcard 10 (10T uses 24+ months of balance/limit history)",
    "Newest with BNPL data": "FICO Score 10 BNPL and 10 T BNPL (announced 23 Jun 2025; 'expected ... Fall of 2025')",
}
RATE_SHOP_WINDOW_DAYS = {"older FICO versions": 14, "newest FICO version": 45, "VantageScore": 14}
FICO_IGNORE_RECENT_SHOPPING_DAYS = 30

FICO_FACTORS = {"Payment history": 35, "Amounts owed": 30, "Length of credit history": 15, "New credit": 10, "Credit mix": 10}
VS4_FACTORS = {"Payment history": 41, "Depth of credit": 20, "Credit utilization": 20, "Recent credit": 11, "Balances": 6,
               "Available credit": 2}
VS3_FACTORS = {"Payment history": 40, "Depth of credit": 21, "Credit utilization": 20, "Balances": 11, "Recent credit": 5,
               "Available credit": 3}
FICO_NOT_COUNTED = ["race, color, religion, national origin, sex, marital status", "age", "where you live",
                    "child or family support obligations", "salary, occupation, title, employer, employment history",
                    "interest rate on an account", "type of credit requested"]          # [MYFICO-FACTORS]

QUOTES = {   # exact words (ASCII dashes); use on RECREATION cards only with source + date on the card
    "myFICO_weights": ("This data is grouped into five categories: payment history (35%), amounts owed (30%), length of credit history "
                       "(15%), new credit (10%), and credit mix (10%).", "myFICO, What's in your credit score? (updated Oct 2026)"),
    "myFICO_caveat": ("The importance of these categories may vary from one person to another.", "myFICO (updated Oct 2026)"),
    "myFICO_no_formula": ("Because your report and scores are always evolving, it's not possible to measure the exact impact of a single "
                          "factor on your FICO Score without looking at your entire report.", "myFICO (updated Oct 2026)"),
    "myFICO_base": ("Base FICO Scores, such as FICO Score 8, are designed to predict the likelihood of not paying as agreed in the future "
                    "on any credit obligation, whether it's a mortgage, credit card, student loan or other credit product.",
                    "myFICO, FICO Score Versions (read 1 Jan 2027)"),
    "VantageScore_default": ("Each model was developed with the goal of more accurately classifying consumers by their likelihood of "
                             "default over the subsequent next 24 months. Defaults occur when a consumer is 90 days late on a credit "
                             "agreement.", "VantageScore, Consumer FAQs (read 1 Jan 2027)"),
    "CFPB_prediction": ("A credit score is a prediction of your credit behavior, such as how likely you are to pay a loan back on time, "
                        "based on information from your credit reports.", "CFPB, last reviewed 2 Sep 2026"),
    "CFPB_not_one": ('You do not have just "one" credit score.', "CFPB, last reviewed 2 Sep 2026"),
    "myFICO_payment": ("Research shows that your track record of payment tends to be the strongest predictor of the likelihood that "
                       "you'll pay all debts as agreed, which is why it makes up 35% of your score.", "myFICO (updated Oct 2026)"),
    "myFICO_score_killer": ('A few late payments are not an automatic "score-killer."', "myFICO (updated Oct 2026)"),
    "myFICO_low_vs_zero": ("A low utilization rate might be better for your FICO Score than 0% utilization.",
                           "myFICO blog (modified 2 Nov 2026)"),
    "myFICO_no_balance": ("You don't have to carry a balance to have credit utilization because card issuers generally report your "
                          "account information before your bill is due.", "myFICO blog (modified 2 Nov 2026)"),
    "myFICO_30_rule": ("But the 30% point doesn't determine who has good or bad credit.", "myFICO blog (modified 2 Nov 2026)"),
    "myFICO_close_card": ("This is why closing a paid-off credit card might increase your utilization rate - the available credit on the "
                          "card will no longer be included in your total available credit.", "myFICO blog (modified 2 Nov 2026)"),
    "myFICO_check": ("Checking your own credit score does not lower it.", "myFICO (updated Dec 2026)"),
    "myFICO_hard": ("For most people, one additional credit inquiry will take less than five points off their FICO Scores.",
                    "myFICO (updated Dec 2026)"),
    "myFICO_inquiry_time": ("Hard inquiries can stay on your report for up to two years, but they only affect FICO Scores for one year.",
                            "myFICO (updated Dec 2026)"),
    "CFPB_no_balance": ("You don't need to carry a balance on credit cards to get a good score. In fact, you don't need outstanding debt "
                        "at all.", "CFPB, last reviewed 29 Oct 2026"),
    "CFPB_10_percent": ("Consumers with the highest credit scores often use less than 10 percent.", "CFPB, last reviewed 29 Oct 2026"),
    "CFPB_seven": ("A credit reporting company generally can report most negative information for seven years.",
                   "CFPB, last reviewed 2 Sep 2026"),
    "CFPB_ten": ("Bankruptcies can stay on your report for up to ten years.", "CFPB, last reviewed 2 Sep 2026"),
    "CFPB_no_removal": ("However, no one has the right to remove negative information, such as late payments, from a credit report if it "
                        "is accurate.", "CFPB, last reviewed 2 Sep 2026"),
    "NCRA_weekly": ("It has been permanently extended by the NCRAs to empower consumers to more regularly review their credit history and "
                    "better understand their financial data.", "Equifax, Experian, TransUnion joint release, 18 Sep 2023"),
    "FICO_survey_27": ("more than 1 in 4 (27%) believe checking your credit score lowers it", "FICO release, 25 Aug 2026 (Harris Poll)"),
}

# ================================================================ 2. the national picture [FICO-*] [EXPERIAN-AVG-2026]
FICO_AVG = {   # national average FICO Score (FICO Score 8 series in FICO's 2024 table), by data month
    "Oct 2005": 688, "Oct 2006": 690, "Oct 2007": 689, "Apr 2008": 690, "Oct 2008": 689, "Apr 2009": 687, "Oct 2009": 686,
    "Apr 2010": 687, "Oct 2010": 687, "Apr 2011": 688, "Oct 2011": 689, "Apr 2012": 690, "Oct 2012": 689, "Apr 2013": 691,
    "Oct 2013": 690, "Apr 2014": 692, "Oct 2014": 694, "Apr 2015": 695, "Oct 2015": 696, "Apr 2016": 699, "Oct 2016": 699,
    "Apr 2017": 700, "Oct 2017": 701, "Apr 2018": 704, "Oct 2018": 705, "Apr 2019": 706, "Oct 2019": 706, "Apr 2020": 708,
    "Oct 2020": 713, "Apr 2021": 716, "Oct 2021": 716, "Apr 2022": 716, "Oct 2022": 716, "Apr 2023": 718, "Jul 2023": 718,
    "Oct 2023": 717,                                              # [FICO-AVG-2024-03] Figure 1 (READ*)
    "Apr 2024": 717,                                              # [FICO-AVG-2024-10] one point below Apr 2023 (READ*)
    "Feb 2025": 715,                                              # [FICO-AVG-2025-04] (READ; blog READ*)
    "Apr 2025": 715,                                              # [FICO-CI-2026-08] April 2026 is "down one point year-over-year"
    "Oct 2025": 714,                                              # [FICO-CI-2026-03] / [FICO-CI-2026-08] "unchanged since October 2025"
    "Apr 2026": 714,                                              # [FICO-CI-2026-08] latest at research date
}
FICO_AVG_RELEASES = {"Oct 2023": date(2024, 3, 6), "Apr 2024": date(2024, 10, 9), "Feb 2025": date(2025, 4, 16),
                     "Oct 2025": date(2026, 3, 24), "Apr 2026": date(2026, 8, 25)}
FICO_LATEST_PERIOD, FICO_LATEST = "Apr 2026", FICO_AVG["Apr 2026"]
FICO_LATEST_RELEASED = FICO_AVG_RELEASES["Apr 2026"]
FICO_750_PLUS = {"2019": 43.3, "Spring 2026 edition": 48.1}      # % of consumers with FICO Scores of 750+ [FICO-CI-2026-03]
FICO_MIDDLE_600_749 = {2021: 38.1, 2025: 33.8}                    # % in the middle range [FICO-CI-2025-09]
FICO_GAINS_SINCE_PRE_PANDEMIC = {"Gen Z": 17, "Millennials": 10}  # points [FICO-CI-2026-08]
FICO_UTIL = {"Oct 2019": 34, "Apr 2020": 33, "Apr 2023": 34, "Oct 2023": 35, "Apr 2024": 35, "Feb 2025": 36.1}   # FICO's measure, %
FICO_BANKCARD_UTIL_2025 = 35.5                                    # [FICO-CI-2025-09]
FICO_SURVEY_2026_08 = dict(checking_lowers=27, income_wrong_or_unsure=65, check_several_times_a_year=72, n=2_078,
                           field="July 20-22, 2026", moe_pp=2.7)  # The Harris Poll for FICO
FICO_SURVEY_2026_03 = dict(income_wrong_or_unsure=67, n=2_059, field="Feb 2-4, 2026", moe_pp=2.7)

EXP_AVG_2025 = 713                                                # Experian data, Sept 2025 (NOT FICO's national series)
EXP_BANDS = ("Poor (300-579)", "Fair (580-669)", "Good (670-739)", "Very good (740-799)", "Exceptional (800-850)")
EXP_DIST = {2024: dict(zip(EXP_BANDS, (13.2, 15.5, 21.0, 27.8, 22.5))),   # % of consumers, Experian data, September
            2025: dict(zip(EXP_BANDS, (14.7, 14.9, 20.1, 27.5, 22.8)))}
EXP_GEN = {   # average FICO Score by generation, Experian data (Sept), ages as of 2025: (2024, 2025)
    "Generation Z (18-28)": (681, 678), "Millennials (29-44)": (691, 689), "Generation X (45-60)": (709, 709),
    "Baby boomers (61-79)": (746, 747), "Silent Generation (80+)": (760, 760)}
EXP_UTIL_AVG = {2023: 29, 2024: 29, 2025: 29}                     # Experian's average credit card utilization, %
EXP_UTIL_BY_BAND = dict(zip(EXP_BANDS, (79, 61, 39, 15, 7)))      # Sept 2025, %
MYFICO_850 = dict(utilization=4.1, oldest_account_years=30, share_with_850=1.7, data="April 2023", non_mortgage_balance=13_000)

# ================================================================ 3. the money [MYFICO-LSC] [EXPERIAN-Q3-2026] [PMMS-2026-12-31]
MYFICO_RATES_AS_OF = date(2026, 12, 31)                           # "Rates as of 12/31/2026" (Curinos survey), read 1 Jan 2027
MYFICO_30Y = {(780, 850): 7.49, (760, 779): 7.57, (740, 759): 7.63, (720, 739): 7.76, (700, 719): 7.88, (680, 699): 8.00,
              (660, 679): 8.04, (640, 659): 8.11, (620, 639): 8.25}          # %, 30-year fixed, 80% LTV, owner-occupied
MYFICO_AUTO = {   # %, 100% LTV; the page's default amount $25,000
    "60-month new":  {(780, 850): 6.33, (760, 779): 6.37, (740, 759): 6.48, (720, 739): 6.47, (700, 719): 6.89, (680, 699): 7.57,
                      (660, 679): 8.37, (640, 659): 9.37},
    "60-month used": {(780, 850): 6.55, (760, 779): 6.60, (740, 759): 6.72, (720, 739): 6.72, (700, 719): 7.19, (680, 699): 7.98,
                      (660, 679): 8.81, (640, 659): 9.77},
}
MYFICO_DEFAULT_MORTGAGE, MYFICO_DEFAULT_AUTO = 300_000, 25_000
PMMS_30Y_2026_12_31, PMMS_30Y_YEAR_AGO = 7.25, 6.15              # Freddie Mac national average (cross-check only)

MORTGAGE_LOAN, MORTGAGE_MONTHS = MYFICO_DEFAULT_MORTGAGE, 360     # the source's own default loan
TOP, BOTTOM, AVG_BAND = (780, 850), (620, 639), (700, 719)        # FICO's national average (714) falls in 700-719


def mortgage_row(band, principal=MORTGAGE_LOAN):
    apr = MYFICO_30Y[band] / 100
    return dict(rate=MYFICO_30Y[band], payment=payment(principal, apr, MORTGAGE_MONTHS),
                interest=total_interest(principal, apr, MORTGAGE_MONTHS))


def mortgage_gap(high=TOP, low=BOTTOM, principal=MORTGAGE_LOAN):
    """Re-run on build day with the fresh rates: (monthly gap, lifetime interest gap), COMPUTED."""
    h, lo = mortgage_row(high, principal), mortgage_row(low, principal)
    return lo["payment"] - h["payment"], lo["interest"] - h["interest"]


MORTGAGE = {b: mortgage_row(b) for b in MYFICO_30Y}
GAP_MONTHLY, GAP_LIFETIME = mortgage_gap()                        # $158.21 a month, $56,955.66 over 30 years
AVG_GAP_MONTHLY, AVG_GAP_LIFETIME = mortgage_gap(TOP, AVG_BAND)   # $80.66, $29,037.52
MYFICO_SHOWN = {b: myfico_display(MORTGAGE_LOAN, r / 100, MORTGAGE_MONTHS) for b, r in MYFICO_30Y.items()}
MYFICO_SAVE_PER_MONTH = MYFICO_SHOWN[BOTTOM][0] - MYFICO_SHOWN[TOP][0]            # $158 (the page's own "Save per month")
MYFICO_SAVE_LIFETIME = MYFICO_SHOWN[BOTTOM][1] - MYFICO_SHOWN[TOP][1]             # $56,956
MORTGAGE_RATE_GAP_PP = MYFICO_30Y[BOTTOM] - MYFICO_30Y[TOP]                       # 0.76 pp
GAP_350K = mortgage_gap(principal=350_000)                                        # the feed's product basis, for reference
AUTO_NEW_MYFICO = {b: dict(payment=payment(MYFICO_DEFAULT_AUTO, r / 100, 60), interest=total_interest(MYFICO_DEFAULT_AUTO, r / 100, 60))
                   for b, r in MYFICO_AUTO["60-month new"].items()}

EXP_TIERS = {"Super prime": (781, 850), "Prime": (661, 780), "Near prime": (601, 660), "Subprime": (501, 600),
             "Deep subprime": (300, 500)}                          # VantageScore 4.0 bands (slide 3 calls near prime "Nonprime")
EXP_RATE = {"new":  {"Deep subprime": 16.31, "Subprime": 13.69, "Near prime": 9.87, "Prime": 6.20, "Super prime": 4.37},
            "used": {"Deep subprime": 21.54, "Subprime": 19.04, "Near prime": 13.95, "Prime": 8.85, "Super prime": 6.36}}
EXP_RATE_YOY = {"new":  {"Deep subprime": 0.49, "Subprime": 0.28, "Near prime": 0.08, "Prime": -0.04, "Super prime": -0.06},
                "used": {"Deep subprime": 0.11, "Subprime": 0.08, "Near prime": 0.01, "Prime": -0.03, "Super prime": -0.02}}
EXP_PAY_BY_TIER = {"new":  {"Deep subprime": 795, "Subprime": 816, "Near prime": 825, "Prime": 777, "Super prime": 750},
                   "used": {"Deep subprime": 579, "Subprime": 575, "Near prime": 565, "Prime": 537, "Super prime": 544}}
EXP_AVG_LOAN = dict(new=43_898, new_rate=6.36, new_term=69.26, new_pay=773, used=28_358, used_rate=11.16, used_term=68.02, used_pay=551)
EXPERIAN_RELEASED = date(2026, 12, 3)
CAR_MONTHS = 60                                                   # ILLUSTRATION term (same for every tier)
CAR_NEW = {t: dict(rate=r, payment=payment(EXP_AVG_LOAN["new"], r / 100, CAR_MONTHS),
                   interest=total_interest(EXP_AVG_LOAN["new"], r / 100, CAR_MONTHS)) for t, r in EXP_RATE["new"].items()}
CAR_USED = {t: dict(rate=r, payment=payment(EXP_AVG_LOAN["used"], r / 100, CAR_MONTHS),
                    interest=total_interest(EXP_AVG_LOAN["used"], r / 100, CAR_MONTHS)) for t, r in EXP_RATE["used"].items()}
CAR_GAP_SUB = (CAR_NEW["Subprime"]["payment"] - CAR_NEW["Super prime"]["payment"],
               CAR_NEW["Subprime"]["interest"] - CAR_NEW["Super prime"]["interest"])          # $198.59 / $11,915.37
CAR_GAP_DEEP = (CAR_NEW["Deep subprime"]["payment"] - CAR_NEW["Super prime"]["payment"],
                CAR_NEW["Deep subprime"]["interest"] - CAR_NEW["Super prime"]["interest"])    # $258.96 / $15,537.56
CAR_GAP_USED_DEEP = CAR_USED["Deep subprime"]["interest"] - CAR_USED["Super prime"]["interest"]  # $13,369.15
NEW_RATE_RATIO = EXP_RATE["new"]["Deep subprime"] / EXP_RATE["new"]["Super prime"]          # 3.73x

# ================================================================ 4. the rules [FCRA] [CFPB-*] [MYFICO-*] [NCRA-*] [FHFA-*] [FICO-BNPL-2025]
TIME_LIMITS_YEARS = {   # how long items can stay on a report / count
    "Hard inquiry counts in FICO Scores": 1, "Hard inquiry stays on the report": 2,
    "Late payments (most negative information)": 7, "Collections / charge-offs (clock starts 180 days after the delinquency)": 7,
    "Bankruptcy (any title 11 case, the legal maximum)": 10,
}
LATE_REPORTED_AFTER_DAYS = 30                                     # "will likely report it ... after 30 days" [VS-FAQ]
DISPUTE_DAYS, DISPUTE_EXTENSION_DAYS = 30, 15                     # FCRA 1681i(a)(1)
REPORT_LIMIT_EXCEPTIONS = dict(job_salary_over=75_000, credit_or_life_insurance_over=150_000)
MEDICAL_TIMELINE = [
    (date(2022, 3, 18), "The three bureaus announce medical-collection changes (nearly 70% of medical collection tradelines to go)"),
    (date(2022, 7, 1), "Paid medical collections removed; unpaid ones wait one year (was 6 months) before appearing"),
    (date(2023, 4, 11), "Medical collections with an initial balance under $500 removed (nearly 70% of tradelines now removed)"),
    (date(2025, 1, 7), "CFPB finalises a rule to remove medical bills from credit reports"),
    (date(2025, 7, 11), "US District Court, Eastern District of Texas, vacates that rule (joint request of the CFPB and the plaintiffs)"),
]
FHFA_TIMELINE = [
    (date(2022, 10, 24), "FHFA validates and approves FICO 10T and VantageScore 4.0 for Fannie Mae and Freddie Mac"),
    (date(2025, 1, 16), "Implementation date moved from Q4 2025 to a date to be determined"),
    (date(2025, 7, 8), "Interim policy: lenders may use VantageScore 4.0 or Classic FICO"),
    (date(2026, 4, 22), "VantageScore 4.0 implemented through a limited rollout; selling guides add VantageScore 4.0 and FICO 10T"),
    (date(2026, 7, 1), "First historical FICO 10T data published by the Enterprises"),
    (date(2026, 9, 9), "VantageScore 4.0 opened to all approved lenders"),
    (date(2026, 9, 30), "Upfront fees aligned across Classic FICO and VantageScore 4.0"),
]
FHFA_PAGE_UPDATED = date(2026, 10, 2)                             # "FICO 10T is not currently eligible for delivery"
BNPL_TIMELINE = [(date(2022, 2, 28), "Equifax: BNPL providers may report pay-in-four loans (kept out of existing FICO/VantageScore)"),
                 (date(2022, 6, 15), "CFPB: the three bureaus' BNPL plans vary"),
                 (date(2025, 6, 23), "FICO announces FICO Score 10 BNPL and 10 T BNPL ('expected ... Fall of 2025')")]
WEEKLY_REPORTS_PERMANENT = date(2023, 9, 18)
FTC_2013 = dict(released=date(2013, 2, 11), participants=1_001, reports=2_968, any_error="one in five", material_error_pct=5,
                score_changed="slightly more than one in 10", corrected_after_dispute="one in five")

# ================================================================ 5. what the Shorts already used [SHORTS] (do not present as new)
SHORT_037_080 = dict(weights=dict(FICO_FACTORS), checked=date(2026, 11, 22), top_two=65, example_used=300, example_limit=1_000,
                     example_util=0.30, title="Credit Score Factors: What Actually Moves Your FICO")
SHORT_014_096 = dict(balance=5_000, apr_assumed=22, years="about 16", interest="over $7,500")
L025_CFPB_2024 = dict(deep_subprime_accounts=14, deep_subprime_late_fees=40, top_tiers_accounts=59, top_tiers_late_fees=7.8)

# ================================================================ true-scale pictures for the designer
TRUE_SCALE = {
    "HOOK: one mortgage, two scores": dict(
        loan=MORTGAGE_LOAN, rates=(MYFICO_30Y[TOP], MYFICO_30Y[BOTTOM]),
        monthly=(round(MORTGAGE[TOP]["payment"], 2), round(MORTGAGE[BOTTOM]["payment"], 2)),
        interest=(round(MORTGAGE[TOP]["interest"]), round(MORTGAGE[BOTTOM]["interest"])), gap=round(GAP_LIFETIME), linear_ok=True,
        note="Two bars on ONE linear axis from $0: total interest over 30 years on the same $300,000 loan - $454,412 at FICO 780-850 "
             "(7.49%) and $511,368 at 620-639 (8.25%); the $56,956 difference glows as the top of the second bar (it is 12.5% longer, "
             "not double). Optional: stack the $300,000 principal under each bar (totals $754,412 vs $811,368). Monthly: $2,096 vs "
             "$2,254 ($158). Tag: 'rates shown by myFICO, 1 Jan 2027 (data as of 31 Dec 2026) - same loan, same house'."),
    "The rate staircase (myFICO, 30-year fixed)": dict(rates={f"{a}-{b}": r for (a, b), r in MYFICO_30Y.items()},
                                                        monthly={f"{a}-{b}": round(v["payment"]) for (a, b), v in MORTGAGE.items()},
                                                        linear_ok=True,
        note="Nine steps from 620-639 (8.25%) to 780-850 (7.49%). On an axis from 0% the steps look small (0.76 pp end to end) - say so "
             "- then switch the same nine bars to monthly payment ($2,254 -> $2,096) and lifetime interest. Mark 700-719 (7.88%): FICO's "
             "national average, 714, sits there; vs the top band it is $80.66 a month, $29,038 over the loan. Freddie Mac's national "
             "average that week: 7.25% (a different measure - a thin reference line at most)."),
    "The five FICO factors": dict(parts=FICO_FACTORS, vantagescore_4=VS4_FACTORS, linear_ok=True,
        note="A 100-cell square or one bar split 35 / 30 / 15 / 10 / 10 (true proportions). Under it, myFICO's caveat as typed text. "
             "Optional second bar: VantageScore 4.0's own six weights 41 / 20 / 20 / 11 / 6 / 2 (published 26 Jun 2025) - shows that "
             "another maker weighs things differently. Never draw the weights as a formula with a result."),
    "The average score over time": dict(points=FICO_AVG, linear_ok=False,
        note="Draw FIRST on the full 300-850 scale (the score's own range): the line is almost flat, 686-718 - that is the honest "
             "picture. Then a zoomed inset labelled 'axis starts at 680' to show the path: 688 (Oct 2005) -> low 686 (Oct 2009) -> 706 "
             "(Apr 2019) -> 716 (Apr 2021) -> peak 718 (Apr 2023) -> 714 (Apr 2026). Dots only at the months FICO published; no smoothing "
             "between Feb 2025 / Apr 2025 / Oct 2025 beyond the points listed."),
    "How scores are spread (Experian data)": dict(dist=EXP_DIST, linear_ok=True,
        note="Five bars (or a 100% stacked bar) from 0%, Sept 2025: Poor 14.7, Fair 14.9, Good 20.1, Very good 27.5, Exceptional 22.8 "
             "(2024 ghost: 13.2 / 15.5 / 21.0 / 27.8 / 22.5). Label 'Experian data, Sept 2025' - its own average is 713, not FICO's 714. "
             "FICO's own K-shape line as text: 48.1% at 750+ (up from 43.3% in 2019); middle 600-749 down from 38.1% (2021) to 33.8% "
             "(2025). Do not add FICO and Experian shares together (different cut-offs and data)."),
    "The car loan by tier (Experian, Q3 2026)": dict(rates=EXP_RATE["new"], interest={t: round(v["interest"]) for t, v in CAR_NEW.items()},
                                                     linear_ok=True,
        note="Five bars from 0%: new-car loan rates 4.37 / 6.20 / 9.87 / 13.69 / 16.31% (deep subprime 3.7x super prime). Then the "
             "SAME average new loan ($43,898) over 60 months (ILLUSTRATION term): interest $5,050 / $7,268 / $11,896 / $16,965 / $20,587; "
             "payment $816 / $853 / $930 / $1,014 / $1,075. Label: 'tiers are VantageScore 4.0 bands'. Twist card: Experian's REAL average "
             "payments by tier are close together ($750 super prime ... $816 subprime) because borrowers in each tier borrow different "
             "amounts for different terms - averages hide that."),
    "Utilisation by score band (Experian)": dict(util=EXP_UTIL_BY_BAND, linear_ok=True,
        note="Five bars from 0%, Sept 2025: Poor 79%, Fair 61%, Good 39%, Very good 15%, Exceptional 7%; Experian's overall average 29%. "
             "Side tag: myFICO's profile of 850 scorers (April 2023 data): average utilisation around 4.1%. A correlation, not a recipe: "
             "say 'people with high scores tend to...'."),
    "How long things stay (time line, years)": dict(limits=TIME_LIMITS_YEARS, linear_ok=True,
        note="One axis 0-10 years, true scale: hard inquiry counts 1 year (stays 2); late payments / most negative items 7; collections "
             "7 (the clock starts 180 days after the missed payment that led to it); bankruptcy up to 10 (the law's maximum for any "
             "bankruptcy case; myFICO says 7-10 depending on type). The older an item, the less it counts (myFICO)."),
    "Average score by generation (Experian)": dict(gen=EXP_GEN, linear_ok=False,
        note="Five bars on the 300-850 scale (label it): 678 / 689 / 709 / 747 / 760 (Sept 2025). Caption: 'FICO Scores do not use age' "
             "(myFICO) - older groups tend to have longer histories (Experian's own explanation, attributed)."),
    "Recent changes (time line)": dict(medical=MEDICAL_TIMELINE, fhfa=FHFA_TIMELINE, bnpl=BNPL_TIMELINE, linear_ok=True,
        note="A dated line 2022 -> 2026: 18 Mar 2022 announced; 1 Jul 2022 paid medical collections off; 11 Apr 2023 under-$500 off; 7 Jan "
             "2025 CFPB rule; 11 Jul 2025 vacated by a federal court; 18 Sep 2023 weekly free reports made permanent; 24 Oct 2022 FHFA "
             "approves FICO 10T + VantageScore 4.0; 8 Jul 2025 lender choice; 9 Sep 2026 VantageScore 4.0 for all approved lenders; 23 "
             "Jun 2025 FICO BNPL scores announced. Dates and facts only."),
}

# ================================================================ asserts: data agree with their sources and each other
assert sum(FICO_FACTORS.values()) == 100 and sum(VS4_FACTORS.values()) == 100 and sum(VS3_FACTORS.values()) == 100
assert VS4_FACTORS["Payment history"] - VS3_FACTORS["Payment history"] == 1 and VS4_FACTORS["Recent credit"] > VS3_FACTORS["Recent credit"]
assert VS4_FACTORS["Balances"] < VS3_FACTORS["Balances"] and VS4_FACTORS["Depth of credit"] < VS3_FACTORS["Depth of credit"]  # the guide's words
assert all(a < b for a, b in MYFICO_RATINGS.values()) and MYFICO_RATINGS["Good"][0] == 670 and MYFICO_RATINGS["Exceptional"][0] == 800
assert min(FICO_AVG.values()) == FICO_AVG["Oct 2009"] == 686 and max(FICO_AVG.values()) == 718
assert [k for k, v in FICO_AVG.items() if v == 718] == ["Apr 2023", "Jul 2023"]
assert FICO_AVG["Apr 2023"] - FICO_AVG["Apr 2024"] == 1                          # "dropped by one point from April 2023 to April 2024"
assert FICO_AVG["Apr 2024"] - FICO_AVG["Feb 2025"] == 2                          # "a two-point drop from April 2024"
assert FICO_AVG["Apr 2025"] - FICO_AVG["Apr 2026"] == 1 and FICO_AVG["Oct 2025"] == FICO_AVG["Apr 2026"] == 714
assert FICO_AVG["Apr 2021"] - FICO_AVG["Apr 2020"] == 8                          # "from 708 to 716 during the first year of the pandemic"
for y in EXP_DIST:
    assert abs(sum(EXP_DIST[y].values()) - 100) < 0.05, y
assert [EXP_GEN[g][1] - EXP_GEN[g][0] for g in EXP_GEN] == [-3, -2, 0, 1, 0]      # Experian's "Change" column
assert list(EXP_UTIL_BY_BAND.values()) == sorted(EXP_UTIL_BY_BAND.values(), reverse=True)
assert all(MYFICO_30Y[a] <= MYFICO_30Y[b] for a, b in zip(list(MYFICO_30Y)[:-1], list(MYFICO_30Y)[1:]))   # mortgage: monotone
# (auto bands are survey averages and can cross: 740-759 new 6.48% > 720-739 6.47% - never claim strict order for autos)
assert MYFICO_AUTO["60-month new"][(740, 759)] > MYFICO_AUTO["60-month new"][(720, 739)]
assert list(EXP_RATE["new"].values()) == sorted(EXP_RATE["new"].values(), reverse=True)
assert list(EXP_RATE["used"].values()) == sorted(EXP_RATE["used"].values(), reverse=True)
assert all(EXP_RATE["used"][t] > EXP_RATE["new"][t] for t in EXP_TIERS)
assert EXP_TIERS["Super prime"] == (781, 850) and EXP_TIERS["Deep subprime"] == (300, 500)
assert EXP_RATE["new"]["Prime"] < EXP_AVG_LOAN["new_rate"] < EXP_RATE["new"]["Near prime"]   # the overall average sits between tiers
for (a, b), row in MORTGAGE.items():                                           # page-style rounding agrees with exact maths
    assert abs(MYFICO_SHOWN[(a, b)][0] - row["payment"]) <= 0.5 and abs(MYFICO_SHOWN[(a, b)][1] - row["interest"]) <= 2   # cents x 360
assert PMMS_30Y_2026_12_31 < MYFICO_30Y[TOP]                                    # survey bands sit above the national average that week
assert AIR_DATE > MYFICO_RATES_AS_OF > FICO_LATEST_RELEASED > date(2026, 1, 1)

# ================================================================ asserts: what a narrator may say (fixes the rounding)
# --- hook: the mortgage
assert round(MORTGAGE[TOP]["payment"], 2) == 2_095.59 and round(MORTGAGE[BOTTOM]["payment"], 2) == 2_253.80
assert round(MORTGAGE[TOP]["interest"]) == 454_412 and round(MORTGAGE[BOTTOM]["interest"]) == 511_368
assert round(GAP_MONTHLY, 2) == 158.21 and round(GAP_LIFETIME) == 56_956                # "about fifty-seven thousand dollars"
assert round(GAP_LIFETIME, -3) == 57_000 and GAP_LIFETIME < 57_000                       # "almost $57,000" is also true
assert MYFICO_SAVE_PER_MONTH == 158 and MYFICO_SAVE_LIFETIME == 56_956                   # what myFICO's own page shows
assert MYFICO_SHOWN[TOP] == (2_096, 454_412) and MYFICO_SHOWN[BOTTOM] == (2_254, 511_368)
assert round(MORTGAGE_RATE_GAP_PP, 2) == 0.76                                           # "less than one percentage point"
assert round(MORTGAGE[BOTTOM]["interest"] / MORTGAGE[TOP]["interest"] - 1, 3) == 0.125   # "about an eighth (12.5%) more interest" - not double
assert round(AVG_GAP_MONTHLY, 2) == 80.66 and round(AVG_GAP_LIFETIME) == 29_038          # average band (700-719) vs top band
assert round(MORTGAGE[AVG_BAND]["payment"]) == 2_176
assert [round(GAP_350K[0]), round(GAP_350K[1])] == [185, 66_448]                        # if the $350,000 basis were used instead
# --- the car (Experian Q3 2026 rates, average new loan, 60 months = ILLUSTRATION term)
assert {t: round(v["payment"]) for t, v in CAR_NEW.items()} == {"Deep subprime": 1_075, "Subprime": 1_014, "Near prime": 930,
                                                                 "Prime": 853, "Super prime": 816}
assert {t: round(v["interest"]) for t, v in CAR_NEW.items()} == {"Deep subprime": 20_587, "Subprime": 16_965, "Near prime": 11_896,
                                                                  "Prime": 7_268, "Super prime": 5_050}
assert round(CAR_GAP_SUB[0], 2) == 198.59 and round(CAR_GAP_SUB[1]) == 11_915               # "about twelve thousand dollars more"
assert round(CAR_GAP_DEEP[0], 2) == 258.96 and round(CAR_GAP_DEEP[1]) == 15_538
assert round(CAR_USED["Super prime"]["interest"]) == 4_822 and round(CAR_USED["Deep subprime"]["interest"]) == 18_191
assert round(CAR_GAP_USED_DEEP) == 13_369
assert round(NEW_RATE_RATIO, 2) == 3.73                                                     # "almost four times the rate"
assert round(CAR_NEW["Subprime"]["interest"] / CAR_NEW["Super prime"]["interest"], 2) == 3.36
assert EXP_PAY_BY_TIER["new"]["Subprime"] - EXP_PAY_BY_TIER["new"]["Super prime"] == 66      # real averages: only $66 apart
assert round(AUTO_NEW_MYFICO[(640, 659)]["interest"] - AUTO_NEW_MYFICO[(780, 850)]["interest"]) == 2_178   # myFICO $25k new car
# --- the national picture
assert FICO_LATEST == 714 and FICO_AVG["Oct 2005"] == 688 and FICO_AVG["Apr 2019"] == 706 and FICO_AVG["Apr 2021"] == 716
assert FICO_AVG["Apr 2023"] - FICO_LATEST == 4 and FICO_LATEST - FICO_AVG["Oct 2009"] == 28    # "four points below the peak"
assert MYFICO_RATINGS["Good"][0] <= FICO_LATEST <= MYFICO_RATINGS["Good"][1] and AVG_BAND[0] <= FICO_LATEST <= AVG_BAND[1]
assert round(FICO_750_PLUS["Spring 2026 edition"] - FICO_750_PLUS["2019"], 1) == 4.8
assert round(FICO_MIDDLE_600_749[2021] - FICO_MIDDLE_600_749[2025], 1) == 4.3
assert round(EXP_DIST[2025]["Very good (740-799)"] + EXP_DIST[2025]["Exceptional (800-850)"], 1) == 50.3   # "about half" (Experian)
assert round(sum(v for k, v in EXP_DIST[2025].items() if not k.startswith(("Poor", "Fair"))), 1) == 70.4    # Experian: "70%" good+
assert EXP_DIST[2025]["Poor (300-579)"] == 14.7                                                           # "about one in seven"
assert EXP_GEN["Silent Generation (80+)"][1] - EXP_GEN["Generation Z (18-28)"][1] == 82
assert FICO_SURVEY_2026_08["checking_lowers"] == 27                                                       # "more than one in four"
# --- rules
assert TIME_LIMITS_YEARS["Bankruptcy (any title 11 case, the legal maximum)"] == 10 and DISPUTE_DAYS + DISPUTE_EXTENSION_DAYS == 45
assert RATE_SHOP_WINDOW_DAYS["newest FICO version"] == 45 and RATE_SHOP_WINDOW_DAYS["older FICO versions"] == 14
assert (AIR_DATE - WEEKLY_REPORTS_PERMANENT).days > 3 * 365                                              # permanent for 3+ years
assert [d for d, _ in MEDICAL_TIMELINE] == sorted(d for d, _ in MEDICAL_TIMELINE)
assert [d for d, _ in FHFA_TIMELINE] == sorted(d for d, _ in FHFA_TIMELINE)
# --- the Shorts' own maths, re-checked (not new facts)
assert SHORT_037_080["top_two"] == FICO_FACTORS["Payment history"] + FICO_FACTORS["Amounts owed"]
assert SHORT_037_080["example_used"] / SHORT_037_080["example_limit"] == SHORT_037_080["example_util"]

# ================================================================ title (<= 60 chars, the searchable question first)
TITLE_IDEA = "How Does a Credit Score Work? The $57,000 Difference"
# $57,000 = $56,956 (COMPUTED): same $300,000 30-year fixed, FICO 780-850 at 7.49% vs 620-639 at 8.25%, rates shown by myFICO on 1 Jan
# 2027 ("Rates as of 12/31/2026"). RE-CHECK on build day and on upload day with mortgage_gap(): if the gap is no longer ~$57,000,
# change the number everywhere, or use the no-number alternate. The description must date it and name both bands and the loan.
TITLE_ALTERNATES = [
    "What Is a Good Credit Score? The $57,000 Difference",        # the other big search question; same caveat
    "How Does a Credit Score Work? $11,915 on One Car Loan",      # Experian Q3 2026 (stable until ~early March 2027, after airing)
    "How Does a Credit Score Work? What Really Moves Your FICO",  # no number: the safe fallback if rates move
    "How Much Is a Good Credit Score Worth? $57,000",             # the money question; same caveat
]
assert all(len(t) <= 60 for t in [TITLE_IDEA] + TITLE_ALTERNATES)
assert round(GAP_LIFETIME, -3) == 57_000 and round(CAR_GAP_SUB[1]) == 11_915                  # every title figure is in this file
assert TITLE_IDEA != SHORT_037_080["title"] and all(t != SHORT_037_080["title"] for t in TITLE_ALTERNATES)

TIME_SENSITIVE = {
    "myFICO rates by score band": "Curinos survey shown by myFICO, 'Rates as of 12/31/2026', read 1 Jan 2027 (api.myfico.com/v5/"
                                  "interest_rates). These move daily/weekly. Re-read on build day and on upload day; recompute with "
                                  "mortgage_gap(); if the hook/title figure changes, change it everywhere together. Wording: 'Rates shown "
                                  "by FICO's consumer site, myFICO, on 1 January 2027: 7.49% for a FICO Score of 780 or more, 8.25% for "
                                  "620 to 639.' Never 'today's rate'. The $56,956 is the page's own 'lifetime' saving on its default "
                                  "$300,000 loan - say 'on a $300,000, 30-year fixed loan'.",
    "Average FICO Score": "714 in April 2026 (FICO's Fall '26 Credit Insights, released 25 Aug 2026; also 714 in Oct 2025). FICO publishes "
                          "twice a year (24 Mar 2026; 25 Aug 2026): the Spring '27 edition is likely late March 2027, after airing - but "
                          "check Business Wire / FICO's newsroom on build day. Wording: 'In April 2026, the average US FICO Score was 714, "
                          "by FICO's figures released 25 August 2026.'",
    "Experian auto rates by tier": "Q3 2026 (released 3 Dec 2026). Q4 2026 due around early March 2027 - after airing; check experian.com/"
                                   "automotive on build day. Wording: 'in the third quarter of 2026, by Experian's figures released 3 "
                                   "December 2026'. Tiers are VantageScore 4.0 bands - say so on screen.",
    "Experian averages (distribution, generations, utilisation, 713)": "Experian data from September 2025, article dated 30 Mar 2026. "
                                   "Experian may publish 2026 data in early 2027, possibly before airing - check the same URL. Wording: "
                                   "'Experian data, September 2025'.",
    "Freddie Mac PMMS": "7.25% as of 31 Dec 2026 (weekly, Thursdays). Cross-check only; if shown, date it.",
    "FHFA score rules": "As of FHFA's page updated 2 Oct 2026: lenders may choose Classic FICO or VantageScore 4.0 (all approved lenders "
                        "since 9 Sep 2026); FICO 10T approved but 'not currently eligible for delivery'; no Classic FICO retirement date. "
                        "This can change at any time - re-read fhfa.gov/policy/credit-scores on build day.",
    "CFPB medical-debt rule": "Finalised 7 Jan 2025; vacated 11 Jul 2025 (US District Court, Eastern District of Texas). No later federal "
                              "change found today; re-check the CFPB page on build day. State laws: not researched - say nothing.",
    "FICO BNPL scores": "Announced 23 Jun 2025, 'expected to be available in the Fall of 2025'. Availability and lender use NOT confirmed "
                        "today - say only 'FICO announced in June 2025'.",
    "myFICO / CFPB page wording": "myFICO pages updated Oct / Dec 2026; CFPB pages last reviewed Sep-Oct 2026. Before any RECREATION card, "
                                  "re-open the page and check the quote is still word-for-word; show 'read <date>' on the card.",
    "FICO survey myths": "Harris Poll for FICO, 20-22 Jul 2026 (27% think checking lowers a score). Fixed with its date.",
    "Free weekly reports": "Permanent since 18 Sep 2023 (joint release). Stable.",
}

LEFT_OUT = """
POLITICS: no president, party, official, agency head or judge by name; no administration labels. FHFA's 22 Apr 2026 release (officials'
  names, political quotes and claims about costs), the CFPB's Jan 2025 director quote, news coverage framing the medical-debt ruling
  ("Biden-era", "Trump's ...") and student-loan policy (the SAVE plan, collections resumption politics) - OUT. The medical-debt rule is
  stated as dates and the court's outcome only ("finalised 7 Jan 2025; vacated by a federal court in Texas on 11 Jul 2025"). "The
  Credit Score Competition Act" may be named only as the 2018 law FHFA cites, no signer.
PRODUCTS, RANKINGS, NAMES: "best cards to build credit", secured-card or credit-builder-loan suggestions (myFICO and the CFPB both
  mention them - OUT as instructions), myFICO's paid plans and "free plan" pitches, UltraFICO, any bureau product (score boosters, locks,
  monitoring), the calculator's data firm (Curinos) on screen, credit-repair companies, apps, lenders and card issuers (L025's bank and
  network names stay in L025). FICO's "used by 90% of top lenders" is a marketing claim - OUT (or strictly attributed). The bureaus and
  FICO / VantageScore are named only as the makers and keepers of reports and scores, and as sources.
UNSOURCED OR WEAK CLAIMS: "keep utilisation under 30%" as a rule (myFICO: "the 30% point doesn't determine who has good or bad credit";
  say "a commonly repeated figure"); "a hard inquiry costs X points" beyond FICO's "less than five points for most people"; "closing a
  card always hurts"; "carrying a balance builds credit" (a myth - only refuted, in the CFPB's and myFICO's words); score gains promised
  from any action; "you need to be in debt to have a score"; odds of default per score (the only public example read used an old
  501-990 scale - OUT); myFICO's 2017 "7% utilisation" (old; the 2023 850-profile 4.1% and Experian's 2025 bands replace it);
  FICO's Gen Z average 676 (SECOND); the FHA 1 Jan 2027 start date (SECOND); the CFPB rule's "$49 billion" (SECOND).
FORECASTS: TransUnion's "2027 Consumer Credit Forecast" headline seen on its newsroom, any expected average score, expected rates, when
  FICO 10T will be used - OUT.
SHAMING RISKS: delinquency rates by score band, subprime growth, "Gen Z's credit crisis" framing, the 6+ inquiries / bankruptcy
  statistic as a scare line (kept in the file; if used at all, exact words and no person shown), state-by-state rankings - OUT.
DETAIL THAT ADDS NOISE: the full list of FICO versions beyond what myFICO prints; VantageScore 4plus / 5.0; HELOC / HELOAN / jumbo / ARM
  rate tables (in the feed, not used); tri-merge vs bi-merge reporting; lease data; Experian's refinance and lender-share slides;
  state averages; FICO's payment-hierarchy and delinquency findings.
GLOBAL: no other country's credit bureaus or scores (e.g. India's) were researched - none may be added. Say once: "These are US rules
  and US scores; other countries use different systems."
OVERLAP: the 037/080 Short's $300-of-$1,000 example and "65% = almost two-thirds" line; L025's late fees and rewards by tier; L029's
  payoff maths; the minimum-payment Short's $5,000 example - not repeated as new.
"""

CARE = """
NO ADVICE AS INSTRUCTIONS. No "do this to raise your score", "open a card", "never close a card", "pay on the statement date", "use X%".
  The closing offers habits and questions drawn from the sources (pay on time; watch balances against limits; check your reports -
  AnnualCreditReport.com may be named as the official free source; dispute errors - you can do it yourself at no cost, CFPB). "For
  education only. Not financial advice." on screen at the end and in the description.
NO PRODUCT, LENDER, BUREAU PRODUCT, APP OR CREDIT-REPAIR COMPANY named, shown or recommended. Equifax, Experian and TransUnion appear
  only as the three nationwide bureaus and as sources; FICO / myFICO and VantageScore only as score makers and sources. No logos as
  heroes; no card-network logos; no screenshots of sign-up pages.
NO SHAMING. Nobody's score, debt, age group or borrowing is mocked or judged. Lower scores often follow hardship (illness, job loss -
  the bureaus' own words on medical debt: "generally not taken on voluntarily"). Say what a band costs, never what people "should" do.
  Medical debt: facts and dates only.
A SCORE IS NOT WEALTH OR CHARACTER. myFICO: income, job, age and where you live are not in a FICO Score. Someone with no borrowing can
  be wealthy and have a thin file; a high score says nothing about savings.
AVERAGES ARE AVERAGES. 714 is a national average (FICO, April 2026); Experian's 713 is a different dataset - never mix them in one
  chart. The distribution and generation figures are Experian's. Utilisation by band is a correlation ("people with high scores tend
  to..."), not a recipe.
MANY SCORES; LENDERS PICK. "You do not have just 'one' credit score" (CFPB). Mortgages used Classic FICO (2/4/5); cars and cards often
  use industry scores (250-900); since Sep 2026 Fannie/Freddie lenders may use VantageScore 4.0. The weights are FICO's general guide,
  not a formula a viewer can run ("it's not possible to measure the exact impact of a single factor" - myFICO).
TWO SOURCES, TWO SCALES. myFICO's mortgage bands are FICO Scores; Experian's car tiers are VantageScore 4.0 bands (super prime
  781-850 ...). Never put a FICO Score on Experian's tier chart or vice versa.
COMPUTED AND ILLUSTRATION LABELS. Mortgage payments/interest: COMPUTED with the calculator's own formula on its default $300,000, no
  taxes, insurance, fees or points; the calculator covers only 620+. Car: COMPUTED on Experian's average new loan with a 60-month
  ILLUSTRATION term at each tier's average rate; real borrowers in each tier borrow different amounts for different terms (Experian's
  real average payments by tier are close: $750 to $825). Say "the same loan at two rates", never "a subprime borrower pays $X".
DATES ON EVERY "TODAY" FIGURE. "myFICO, rates as of 31 Dec 2026, read 1 Jan 2027"; "FICO, April 2026 data, released 25 Aug 2026";
  "Experian, Q3 2026, released 3 Dec 2026"; "Experian data, Sept 2025"; "FHFA, page updated 2 Oct 2026". See TIME_SENSITIVE.
QUOTES exact, attributed with date, on RECREATION cards (typed text, no logos); otherwise paraphrase and say "in FICO's words" only for
  exact quotes.
NO POLITICS. See LEFT_OUT.
VOICE. "FICO" = "FYE-koh" (the old Kokoro respelling was "Fyco"; Chatterbox may not need it - check the transcript); "VantageScore" as
  one word; "Experian" (ex-PEER-ee-un), "Equifax", "TransUnion"; "CFPB" -> "the Consumer Financial Protection Bureau"; "FTC" -> "the
  Federal Trade Commission"; "FHFA" -> "the Federal Housing Finance Agency"; "FCRA" -> "the Fair Credit Reporting Act"; "BNPL" -> "buy
  now, pay later"; "APR" -> "interest rate"; "Fannie Mae and Freddie Mac"; "AnnualCreditReport.com" -> "annual credit report dot com";
  numbers as words in `spoken`; "US" not "U.S.".
US FIRST, GLOBAL VIEWERS. Dollars and US law throughout; say once that other countries differ. No conversions.
"""

STORY = """
Hook + six chapters, ~1,300-1,600 words, facts only from this file. Spine: a three-digit number, computed from a file you may never
have read, quietly sets the price of the biggest loans of your life - here is what it predicts, how it is built, what it costs in
dollars, what changed, and what it is not.

HOOK (<= 40 s). Frame 0: one house, one $300,000 30-year mortgage, two bars on one axis from $0: total interest $454,412 (FICO 780-850,
7.49%) vs $511,368 (620-639, 8.25%) - rates shown by myFICO, 1 Jan 2027. The gap lights up: $56,956 - $158 a month for 30 years - "for
the same house". Promise: what that number really predicts, the five parts it is built from, what it costs on a car, the rules that
protect you, and the myths - checked against FICO, the CFPB and the law.
OPEN LOOP A: "The number is not about you. It is a bet about one thing - and it is not whether you are rich." (pays ch. 1)
OPEN LOOP B: "More than one in four Americans believe one harmless thing lowers their score." (pays ch. 6: checking your own score)
OPEN LOOP C: "And there is not one score. There are dozens - and the lender picks." (pays ch. 1 / ch. 5)

1. WHAT THE NUMBER IS (pays A, C). A prediction, not a grade: the CFPB's definition; credit risk scores estimate the odds of falling 90
   days behind within 24 months (VantageScore's own words; Experian's); 300-850 (industry scores 250-900). Built from a credit REPORT -
   the score is not the report; Equifax, Experian and TransUnion each keep one, and lenders don't have to report to all three. Many
   versions: FICO 8 most used, Classic FICO 2/4/5 for mortgages, auto and card scores, FICO 10/10T; VantageScore too - "You do not have
   just 'one' credit score." What is NOT in it: income, job, age, where you live. Loop: "So what goes into it?"

2. HOW IT IS BUILT. The five FICO parts at true scale - 35 / 30 / 15 / 10 / 10 (the 080 Short's figures, now opened up): what each
   measures in FICO's words (payment record "the strongest predictor"; amounts owed = utilisation, not debt size; oldest, newest and
   average account age; mix "most likely won't be a key factor"; new credit = recent applications). The caveat: importance varies by
   person; no formula to run. VantageScore 4.0 weighs it differently (41 / 20 / 20 / 11 / 6 / 2). Loop: "So how does America score?"

3. THE NATIONAL PICTURE. 714, April 2026 (FICO, 25 Aug 2026) - "Good" on FICO's own scale. On the full 300-850 axis the line barely
   moves: 688 (2005), low 686 (Oct 2009), peak 718 (2023), 714 now. Under the flat average, a split: 48.1% at 750+ (43.3% in 2019),
   the middle shrinking (38.1% -> 33.8%). Experian's spread (Sept 2025): about half at 740+, 14.7% below 580. By generation 678 to 760 -
   age is not in the score; time is. Loop: "And what does the gap cost in real money?"

4. WHAT IT COSTS. The mortgage staircase (nine myFICO bands, 8.25% -> 7.49%): under one point of rate, $158 a month, $56,956 over the
   loan; the national average (700-719) vs the top: $29,038. The car (Experian, Q3 2026, VantageScore tiers): new-car rates 4.37% to
   16.31%; the SAME $43,898 loan over 60 months: $5,050 vs $16,965 interest at super prime vs subprime ($11,915 more). Honest twist:
   Experian's REAL average payments are only $66 apart (super prime $750, subprime $816) - people in each tier borrow different
   amounts for different terms; averages hide it. Loop: "So what
   actually moves the number?"

5. HOW THE PARTS BEHAVE - AND THE RULES. On-time record: a late payment is usually reported after 30 days and can stay 7 years; "a few
   late payments are not an automatic score-killer"; older items count less. Utilisation: Experian's bands (7% for 800+ vs 79% for
   poor), myFICO's 850 profile 4.1%; low can beat zero; closing a paid-off card can raise utilisation. Inquiries: checking your own is
   soft and never counts; a hard one usually costs under five points, counts 12 months, stays 24; rate shopping is grouped (14 / 45
   days). Time line: 7 years for most negatives, up to 10 for bankruptcy (FCRA). What changed: paid medical collections off (1 Jul 2022),
   under-$500 off (11 Apr 2023); a CFPB rule to remove the rest (7 Jan 2025) vacated by a federal court (11 Jul 2025); mortgages: FHFA
   lets lenders choose VantageScore 4.0 (all approved lenders since 9 Sep 2026), FICO 10T approved but not yet used; FICO's BNPL scores
   announced (23 Jun 2025). Loop: "So what are the myths - and what are your rights?"

6. MYTHS, RIGHTS, LIMITS (pays B). 27% think checking lowers a score (FICO survey, Jul 2026) - myFICO: it does not. "You don't need to
   carry a balance ... In fact, you don't need outstanding debt at all" (CFPB). Income is not in it (65% wrong or unsure). Your rights:
   free reports from each bureau every week at AnnualCreditReport.com (permanent since 18 Sep 2023); the FTC's study (2013): one in five
   had an error on at least one report, 5% had errors that could cost them; dispute it yourself - the bureau must reinvestigate within
   30 days (FCRA); no one can remove accurate negative information (CFPB). Limits: averages hide ranges; many scores; the weights are a
   guide; a score is not wealth or worth. Habits and questions (not instructions): pay on time; watch balances against limits; read your
   reports; ask which score a lender uses. For education only. END: pull back to the hook's two mortgage bars, now labelled with the
   five parts that moved them.
"""

PHOTOS = """
Freely licensed leads only (CC BY, CC BY-SA, CC0, public domain). Nothing downloaded for this file. Openverse refused this machine
(429, throttled ~14 hours) - the Commons file pages below were read through the page tool (READ*). tools/fetch_photo.py takes only CC
BY / CC0 / PD. LOOK at every file before use: no identifiable private person as the subject, no card-network or bank logo as the
hero, no readable account numbers, no ads, no protest signs.
ALREADY IN THE REPO (assets/photos/, 178 credited photos; looked at today):
- bill_due_dates_planner.jpg - "Know Your Credit Report and What It Means (126/365)", trenttsd, CC BY 2.0
  (flickr.com/photos/84335369@N00/7048273247). A planner with "Pay Day", "Rent", "Cable due" written in - payment history (ch. 5).
  Used by 037/080: fine to reuse, vary the crop.
- check_credit_report_tiles.jpg - "Check Credit Report", cafecredit, CC BY 2.0 (flickr.com/photos/143215168@N08/27324040861). Letter
  tiles spelling CHECK CREDIT REPORT on green - rights chapter (ch. 6). No brand in the image (the uploader's account name suggests a
  credit website - credit the photo only, never link or name it beyond the licence credit).
- credit_card_tap_terminal_hand.jpg - "Credit card payment, shopping", rawpixel.com (photographer not named), CC0
  (rawpixel.com/image/8809237). Hands and a card terminal, no face - "a card terminal without a brand" (check the card face: blur any
  network mark).
- house_keys_on_money.jpg - "House keys on Money", Images_of_Money, CC BY 2.0 (flickr.com/photos/59937401@N07/5856943775) - the
  mortgage hook / ch. 4.
- suburban_houses_texas.jpg - "New suburban housing near Cedar Park, Texas", rutlo, CC BY 2.0 (flickr.com/photos/26809429@N02/
  3607041961) - "same house" in the hook; no people.
- dollar_bills_100s.jpg - "Money", Ervins Strauhmanis, CC BY 2.0 (flickr.com/photos/76523360@N03/9544834557) - optional texture for
  the $56,956.
- AVOID as heroes: credit_cards_fanned.jpg (frankieleon, CC BY 2.0: Visa / Mastercard logos fill the frame - at most a heavy blurred
  crop), credit_cards_visa_mc_amex.jpg (network logos), card_network_logos_sign.jpg (logos), card_payment_terminal.jpg (title names a
  retailer; check the screen), payday_loans_storefront.jpg (a lender type; reads as shaming).
NEW LEADS (Commons file pages, licences read):
- https://commons.wikimedia.org/wiki/File:Federal_Trade_Commission_Building.jpg - Carol M. Highsmith, 6 Nov 2005, PUBLIC DOMAIN (Carol
  M. Highsmith Archive, Library of Congress, "no known copyright restrictions"; LC-DIG-pplot-13734-01526), 6,031 x 4,791. The FTC
  building (Apex Building, 600 Pennsylvania Ave NW) - for the FTC error study / free-report rules. Best official-building lead.
- https://commons.wikimedia.org/wiki/File:CFPB_-_Consumer_Financial_Protection_Bureau_in_Washington_D.C..jpg - Tony Webster, 15 Jun
  2024, tagged CC BY 2.0 (Flickr flickr.com/photos/diversey/54269422603, FlickreviewR passed) BUT its metadata also says "All Rights
  Reserved": CONFLICTING - use only after re-checking the Flickr licence; building only (other CFPB files on Commons are from Feb 2025
  protests - AVOID, political).
- https://commons.wikimedia.org/wiki/File:Stack_of_Envelopes_by_Martin_Vorel.jpeg - Martin Vorel (libreshot.com), public-domain
  dedication (licence reviewed 25 Jul 2020), 3,500 x 2,625: a stack of blank envelopes on dark grey - "mailed bills from far away"
  stand-in (blank, no addresses - check).
- https://commons.wikimedia.org/wiki/File:LaCuCa_card_reader_-_payment_terminal_at_supermarket_register.jpg - Syced, 24 Jan 2024, CC0,
  4,080 x 3,072. A terminal at a Tokyo register (not US; Japanese text may show) - second choice behind the repo's CC0 terminal.
DRAW, DON'T PHOTOGRAPH (most of this film): the two mortgage bars and the $56,956 gap; the rate staircase; the five-part split (and
  VantageScore's six); the 300-850 gauge with FICO's five ratings; the average-score line (full scale + zoomed inset, labelled); the
  Experian distribution and utilisation bars; the car-tier bars; the 0-10-year time line; the dated change line; a generic "credit
  report" drawing whose rows are labelled only with categories (no names, numbers or bureau logos), marked as a drawing; RECREATION
  cards quoting only words in QUOTES with source and date.
"""

if __name__ == "__main__":
    print(f"L046 research - researched {RESEARCHED}, airs {AIR_DATE}. For education only.")
    print(f"HOOK (myFICO, rates as of {MYFICO_RATES_AS_OF}): ${MORTGAGE_LOAN:,} 30-yr fixed: {MYFICO_30Y[TOP]}% (780-850) "
          f"${MORTGAGE[TOP]['payment']:,.2f}/mo, interest ${MORTGAGE[TOP]['interest']:,.0f} vs {MYFICO_30Y[BOTTOM]}% (620-639) "
          f"${MORTGAGE[BOTTOM]['payment']:,.2f}/mo, interest ${MORTGAGE[BOTTOM]['interest']:,.0f} -> ${GAP_MONTHLY:,.2f}/mo, "
          f"${GAP_LIFETIME:,.0f} (page shows ${MYFICO_SAVE_PER_MONTH} / ${MYFICO_SAVE_LIFETIME:,})")
    for (a, b), row in MORTGAGE.items():
        print(f"    {a}-{b}: {row['rate']:.2f}%  ${row['payment']:,.2f}/mo  interest ${row['interest']:,.0f}")
    print(f"  average band 700-719 vs top: ${AVG_GAP_MONTHLY:,.2f}/mo, ${AVG_GAP_LIFETIME:,.0f}; PMMS 31 Dec 2026 {PMMS_30Y_2026_12_31}%")
    print(f"FICO factors {FICO_FACTORS} (myFICO, updated Oct 2026); VantageScore 4.0 {VS4_FACTORS} (26 Jun 2025)")
    print(f"Average FICO: {FICO_LATEST} ({FICO_LATEST_PERIOD}, released {FICO_LATEST_RELEASED}); Oct 2005 {FICO_AVG['Oct 2005']}, low "
          f"{FICO_AVG['Oct 2009']} (Oct 2009), Apr 2019 {FICO_AVG['Apr 2019']}, Apr 2021 {FICO_AVG['Apr 2021']}, peak 718 (Apr/Jul 2023), "
          f"Feb 2025 {FICO_AVG['Feb 2025']}; 750+ {FICO_750_PLUS}")
    print("Experian Sept 2025 distribution: " + ", ".join(f"{k} {v}%" for k, v in EXP_DIST[2025].items())
          + f"; avg {EXP_AVG_2025}; utilisation by band {list(EXP_UTIL_BY_BAND.values())}")
    print("  by generation 2025: " + ", ".join(f"{k} {v[1]}" for k, v in EXP_GEN.items()))
    print(f"Car (Experian Q3 2026, rel. {EXPERIAN_RELEASED}; VantageScore 4.0 tiers), ${EXP_AVG_LOAN['new']:,} over {CAR_MONTHS} months:")
    for t, v in CAR_NEW.items():
        print(f"    {t:13s} {v['rate']:5.2f}%  ${v['payment']:,.2f}/mo  interest ${v['interest']:,.0f}   (real avg payment "
              f"${EXP_PAY_BY_TIER['new'][t]})")
    print(f"  subprime vs super prime: +${CAR_GAP_SUB[0]:,.2f}/mo, +${CAR_GAP_SUB[1]:,.0f}; deep subprime +${CAR_GAP_DEEP[1]:,.0f}; "
          f"used deep vs super +${CAR_GAP_USED_DEEP:,.0f}")
    print(f"Rules: {TIME_LIMITS_YEARS}; dispute {DISPUTE_DAYS} (+{DISPUTE_EXTENSION_DAYS}) days; weekly free reports permanent "
          f"{WEEKLY_REPORTS_PERMANENT}")
    for d, what in MEDICAL_TIMELINE + FHFA_TIMELINE + BNPL_TIMELINE:
        print(f"    {d}  {what}")
    print(f"FTC 2013: {FTC_2013}; FICO survey Jul 2026: {FICO_SURVEY_2026_08['checking_lowers']}% think checking lowers a score")
    print(f"Title idea: {TITLE_IDEA!r} ({len(TITLE_IDEA)} chars); alternates " + "; ".join(f"{t!r} ({len(t)})" for t in TITLE_ALTERNATES))
