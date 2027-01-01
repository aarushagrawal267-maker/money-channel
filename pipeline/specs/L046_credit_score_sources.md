# L046_credit_score - sources (researched 1 Jan 2027, UTC)

Fact base: `pipeline/specs/L046_credit_score_research.py`. Run it to print every key number; all asserts pass.

- READ = opened and read in full today.
- READ* = read through a page tool that returns quotes and summaries. This was used for fico.com blog posts, ftc.gov /
  consumer.ftc.gov and Wikimedia Commons, because those sites refuse or garble direct downloads from this machine.
- FICO's press releases: fico.com, investors.fico.com and businesswire.com all refused this machine. So the releases were read
  word-for-word in their Business Wire text, as syndicated on markets.financialcontent.com (marked READ, syndicated).
- SECOND = seen only second-hand, in a news report or a search snippet.
- COMPUTED figures are in the `.py` file with their asserts.

**Key finding:** take the same $300,000, 30-year fixed mortgage at two FICO Score bands:

| FICO Score | Rate | Monthly payment | Interest over 30 years |
|---|---|---|---|
| 780-850 | 7.49% | $2,095.59 | $454,412 |
| 620-639 | 8.25% | $2,253.80 | $511,368 |

The difference is **$158 a month and $56,956 over the loan**. The rates are the ones myFICO's loan savings calculator showed on
1 Jan 2027 ("Rates as of 12/31/2026", Curinos survey). The payments are COMPUTED with the calculator's own formula. These rates move
weekly, so re-check them before airing.

On a car, the same average new loan ($43,898, Experian Q3 2026) over 60 months costs:

| Experian tier | Rate | Interest |
|---|---|---|
| Super prime | 4.37% | $5,050 |
| Subprime | 13.69% | $16,965 |

That is $11,915 more at subprime (COMPUTED). Experian's tiers are VantageScore 4.0 bands, not FICO Scores.

FICO's general factor weights are 35 / 30 / 15 / 10 / 10 (myFICO, updated Oct 2026). The importance of each part "may vary from one
person to another". The average US FICO Score was 714 in April 2026 (FICO, released 25 Aug 2026). The peak was 718 in 2023 and the
low was 686 in October 2009.

## Primary and reputable sources (READ)

1. **myFICO, "What's in your credit score?" (updated October 2026).**
   https://www.myfico.com/credit-education/whats-in-your-credit-score
   - The five weights, quoted exactly, and the caveat that importance varies by person.
   - "it's not possible to measure the exact impact of a single factor ..."
   - A FICO Score is calculated from the credit report only. It does not use race, sex, age, where you live, salary, job or the
     type of credit requested.
   - Payment history is "the strongest predictor". A few late payments are not an automatic "score-killer".
   - Length of history counts the oldest, the newest and the average account age. Credit mix "most likely won't be a key factor".
   - Inquiries count for 12 months and stay on the report for 2 years.
2. **myFICO, "What is a FICO Score and why is it important?" (undated).**
   https://www.myfico.com/credit-education/what-is-a-fico-score
   - Scores run from 300 to 850.
   - "Good" is 670 or above, "very good" 740 or above, "exceptional" 800 or above, with the five-band table.
   - FICO Scores were first used in 1989.
3. **myFICO, "FICO Scores Versions" (undated).**
   https://www.myfico.com/credit-education/credit-scores/fico-score-versions
   - FICO 8 is the most widely used version. Mortgages use FICO 2 (Experian), 5 (Equifax) and 4 (TransUnion).
   - There are auto and bankcard versions, which run from 250 to 900. The newest are FICO 10 and 10T, which use 24+ months of trended data.
   - Base scores are "designed to predict the likelihood of not paying as agreed ...".
   - Each lender chooses the score it uses.
4. **myFICO, "What is Amounts Owed?" (undated).**
   https://www.myfico.com/credit-education/credit-scores/amount-of-debt
   - Amounts owed is 30% of the score. Utilisation matters more than the size of the debt.
   - A low ratio can score better than zero.
   - The reported balance is usually the statement balance.
5. **myFICO blog, "Credit Utilization Ratio: How It Affects Scores" (published 24 Jun 2024, modified 2 Nov 2026).**
   https://www.myfico.com/credit-education/blog/accounts-credit-utilization-ratio
   - "You don't have to carry a balance ...".
   - "the 30% point doesn't determine who has good or bad credit".
   - People with 850 scores have utilisation of about 4.1%.
   - Closing a paid-off card can raise utilisation.
6. **myFICO blog, "Profile of a 'Perfect' 850 FICO Score" (1 Nov 2023, modified 2 Nov 2026; April 2023 data).**
   https://www.myfico.com/credit-education/blog/profile-850-fico-score
   - Utilisation 4.1%; the oldest account is 30 years old on average.
   - 1.7% of people with a FICO Score had an 850.
7. **myFICO blog, "The Traits of the 800 FICO Credit Score Holder" (8 Mar 2017).**
   https://www.myfico.com/credit-education/blog/traits-of-the-800-fico-credit-score-holder
   - The old "about 7%" utilisation figure, used as context only.
8. **myFICO, "Does checking your credit score lower it?" (updated December 2026).**
   https://www.myfico.com/credit-education/credit-reports/credit-checks-and-inquiries
   - Checking your own score is a soft inquiry with no impact.
   - A hard inquiry usually takes less than five points. It counts for 1 year and stays on the report up to 2.
   - Rate-shopping windows are 14 days (older versions) and 45 days (newest). Inquiries in the 30 days before scoring are ignored.
   - The statistic on 6+ inquiries and bankruptcy.
9. **myFICO, "What is Payment History?" (undated).**
   https://www.myfico.com/credit-education/credit-scores/payment-history
   - Bankruptcies stay "7-10 years, depending on the type" and collections stay 7 years.
   - Older and smaller items count less.
10. **myFICO Loan Savings Calculator, and the rates feed its page loads (read 1 Jan 2027, 12:18 UTC).**
    https://www.myfico.com/credit-education/calculators/loan-savings-calculator/ and https://api.myfico.com/v5/interest_rates
    - 30-year fixed rates by FICO band (80% LTV, default loan $300,000): 7.49 / 7.57 / 7.63 / 7.76 / 7.88 / 8.00 / 8.04 / 8.11 / 8.25%.
      The bands run from 780-850 down to 620-639.
    - 60-month new and used auto rates by band (default loan $25,000).
    - Footer: "Source: Curinos LLC ... Rates as of 12/31/2026."
    - The page's script (myf_interest_rate.js) was read for its payment formula.
11. **FICO press release, "Average U.S. FICO Score Drops to 715", 16 Apr 2025 (READ, syndicated).**
    https://markets.financialcontent.com/wss/article/bizwire-2025-4-16-average-us-fico-score-drops-to-715
    (source: businesswire.com/news/home/20250416797336)
    - 715: one point below January 2025 and two points below April 2024.
12. **FICO press release, inaugural FICO Score Credit Insights report, 16 Sep 2025 (READ, syndicated).**
    https://markets.financialcontent.com/wss/article/bizwire-2025-9-16-fico-releases-inaugural-fico-score-credit-insights-report-highlighting-major-shifts-in-consumer-credit
    - The average was 715.
    - The middle range (600-749) fell from 38.1% (2021) to 33.8% (2025). Bankcard utilisation was 35.5%.
13. **FICO press release, Spring '26 Credit Insights, "Average FICO Score Dips to 714", 24 Mar 2026 (READ, syndicated).**
    https://markets.financialcontent.com/wss/article/bizwire-2026-3-24-fico-score-credit-insights-report-average-fico-score-dips-to-714
    (source: businesswire.com/news/home/20260324459421)
    - The average was 714. 48.1% of consumers score 750+, up from 43.3% in 2019.
    - Survey: 67% are wrong or unsure about income.
14. **FICO press release, Fall '26 Credit Insights, "Average FICO Score Holds Steady at 714 ...", 25 Aug 2026 (READ, syndicated).**
    https://markets.financialcontent.com/wss/article/bizwire-2026-8-25-fico-score-credit-insights-report-average-fico-score-holds-steady-at-714-as-consumers-show-resilience
    (source: businesswire.com/news/home/20260825819428)
    - 714, flat from October 2025 to April 2026 and down 1 point year on year.
    - Gen Z is up 17 points and Millennials up 10 since before the pandemic.
    - Harris Poll for FICO (20-22 Jul 2026, 2,078 adults): 27% believe checking lowers a score; 65% are wrong or unsure about income.
    - A FICO vice-president's quote on paying on time and keeping balances low.
15. **FICO press release, "FICO Unveils ... Credit Scores That Incorporate Buy Now, Pay Later Data", 23 Jun 2025 (READ, syndicated).**
    https://markets.financialcontent.com/wss/article/bizwire-2025-6-23-fico-unveils-groundbreaking-credit-scores-that-incorporate-buy-now-pay-later-data
    - FICO Score 10 BNPL and 10 T BNPL, "expected to be available in the Fall of 2025".
16. **VantageScore, "The Complete Guide to Your VantageScore 4.0 Credit Score" (published 26 Jun 2025).**
    https://vantagescore.com/consumers/blog/the-complete-guide-to-your-vantagescore
    - 4.0 weights: 41 / 20 / 20 / 11 / 6 / 2. 3.0 weights: 40 / 21 / 20 / 11 / 5 / 3.
    - 4.0 looks back up to two years at utilisation.
17. **VantageScore, "Consumer FAQs" (undated).**
    https://vantagescore.com/consumers/consumer-faqs
    - "likelihood of default over the subsequent next 24 months. Defaults occur when a consumer is 90 days late".
    - Scores run from 300 to 850. Each of the three bureaus holds 250+ million files.
    - Late payments are usually reported after 30 days and stay up to 7 years (FCRA).
    - Inquiries within 14 days count as one. VantageScore 3.0 and 4.0 exclude medical debt.
18. **Experian Insights blog, "Everything you wanted to know about credit risk scores ..." (15 Aug 2012).**
    https://www.experian.com/blogs/insights/everything-you-wanted-to-know-about-credit-risk-scores-but-were-afraid-to-ask-part-1-of-3/
    - "A credit risk score predicts the probability that a consumer will become 90 days past due or greater on any given account over
      the next 24 months."
19. **Experian, "What Is the Average Credit Score in the US?", Chris Horymski (30 Mar 2026; Experian data from Sept 2025).**
    https://www.experian.com/blogs/ask-experian/what-is-the-average-credit-score-in-the-u-s/
    - Experian's own average was 713.
    - Share of consumers by FICO range in 2024 and 2025 (2025: 14.7 / 14.9 / 20.1 / 27.5 / 22.8%).
    - Average by generation (678 / 689 / 709 / 747 / 760).
    - Average utilisation was 29%. By range: 79 / 61 / 39 / 15 / 7%.
20. **Experian, "State of the Automotive Finance Market Q3 2026" (PDF created 30 Nov 2026; released 3 Dec 2026).**
    https://www.experian.com/content/dam/noindex/na/us/automotive/finance-trends/2026/experian-safm-q3-2026.pdf
    - Slide 3: risk tiers (VantageScore 4.0).
    - Slide 46: average rates by tier. New: 16.31 / 13.69 / 9.87 / 6.20 / 4.37%. Used: 21.54 / 19.04 / 13.95 / 8.85 / 6.36%. Also the
      year-on-year changes.
    - Slide 45: average payments by tier (new: $795 / $816 / $825 / $777 / $750).
    - Slide 33: the average new loan was $43,898 at 6.36% over 69.26 months; used was $28,358 at 11.16%.
21. **CFPB, "What is a credit score?" (last reviewed 2 Sep 2026).**
    https://www.consumerfinance.gov/ask-cfpb/what-is-a-credit-score-en-315/
    - The definition ("a prediction of your credit behavior").
    - 'You do not have just "one" credit score'. Most scores run 300-850.
22. **CFPB, "What is a credit report?" (last reviewed 29 Oct 2026).**
    https://www.consumerfinance.gov/ask-cfpb/what-is-a-credit-report-en-309/
    - The definition. Most people have more than one report, and creditors need not report to every bureau.
23. **CFPB, "How long does information stay on my credit report?" (last reviewed 2 Sep 2026).**
    https://www.consumerfinance.gov/ask-cfpb/how-long-does-negative-information-remain-on-my-credit-report-en-323/
    - 7 years for most negative information and up to 10 for bankruptcies.
    - The exceptions for $75,000 jobs and $150,000 of credit.
    - "no one has the right to remove negative information ... if it is accurate".
24. **CFPB, "How do I get and keep a good credit score?" (last reviewed 29 Oct 2026).**
    https://www.consumerfinance.gov/ask-cfpb/how-do-i-get-and-keep-a-good-credit-score-en-318/
    - "You don't need to carry a balance ...".
    - The highest scorers often use less than 10 percent.
25. **CFPB, "Will paying off my credit card balance every month improve my credit score?" (last reviewed 29 Jan 2024).**
    https://www.consumerfinance.gov/ask-cfpb/will-paying-off-my-credit-card-balance-every-month-improve-my-score-en-1293/
    - Scores are calculated at different times.
26. **CFPB, "How do I dispute an error on my credit report?" (last reviewed 2 Sep 2026).**
    https://www.consumerfinance.gov/ask-cfpb/how-do-i-dispute-an-error-on-my-credit-report-en-314/
    - The right to dispute, with both the bureau and the furnisher. Furnishers generally have 30 days.
27. **Fair Credit Reporting Act, 15 U.S.C. 1681c and 1681i (Cornell LII).**
    https://www.law.cornell.edu/uscode/text/15/1681c and https://www.law.cornell.edu/uscode/text/15/1681i
    - Bankruptcy cases can be reported for up to 10 years. Collections and other adverse items for 7 years, with the 180-day start rule.
    - A disputed item must be reinvestigated within 30 days, with up to 15 more.
28. **Equifax, Experian and TransUnion, joint release on medical collection debt, 18 Mar 2022.**
    https://www.experianplc.com/media/latest-news/2022/equifax-experian-and-transunion-support-us-consumers-with-changes-to-medical-collection-debt-reporting/
    - Paid medical collections off from 1 Jul 2022, and a wait of 1 year instead of 6 months.
    - Under-$500 medical collections off in the first half of 2023. Nearly 70% of tradelines affected.
29. **Joint release, "First Changes to Reporting of Medical Collection Debt Roll Out July 1, 2022".**
    https://www.experianplc.com/media/latest-news/2022/first-changes-to-reporting-of-medical-collection-debt-roll-out-july-1-2022/
    - Effective 1 Jul 2022.
30. **Joint release, "Equifax, Experian and TransUnion Remove Medical Collections Debt Under $500 ...", 11 Apr 2023.**
    https://newsroom.transunion.com/equifax-experian-and-transunion-remove-medical-collections-debt-under-500-from-us-credit-reports/
    - The under-$500 items were removed. Nearly 70% of medical collection tradelines are now gone.
31. **CFPB blog (archived), "Have medical debt? Anything already paid or under $500 should no longer be on your credit report" (8 May 2023).**
    https://www.consumerfinance.gov/archive/blog/medical-debt-anything-already-paid-or-under-500-should-no-longer-be-on-your-credit-report/
    - The change took effect on 11 Apr 2023. 43 million people had medical bills on their reports in 2021.
    - Credit-card-paid medical bills are not covered.
32. **CFPB newsroom (archived), "CFPB Finalizes Rule to Remove Medical Bills from Credit Reports" (7 Jan 2025), with the CFPB's notice.**
    https://www.consumerfinance.gov/about-us/newsroom/cfpb-finalizes-rule-to-remove-medical-bills-from-credit-reports/
    - The US District Court for the Eastern District of Texas vacated the rule on 11 Jul 2025, at the joint request of the Bureau and
      the plaintiffs.
33. **Equifax, Experian and TransUnion, joint release on free weekly credit reports, 18 Sep 2023.**
    https://www.experianplc.com/media/latest-news/2023/equifax-experian-and-transunion-support-us-consumers-with-ongoing-availability-of-free-weekly-credit-reports/
    - Weekly free reports at AnnualCreditReport.com were made permanent.
34. **FHFA, "Credit Scores" policy page (last updated 2 Oct 2026).**
    https://www.fhfa.gov/policy/credit-scores
    - The dated timeline: 24 Oct 2022, 16 Jan 2025, 8 Jul 2025, 22 Apr 2026, 1 Jul 2026, 9 Sep 2026 and 30 Sep 2026.
    - "FICO 10T is not currently eligible for delivery". No date has been set to retire Classic FICO.
35. **FHFA news release, "Homebuying Advances Into New Era of Credit Score Competition" (22 Apr 2026).**
    https://www.fhfa.gov/news/news-release/homebuying-advances-into-new-era-of-credit-score-competition
    - Facts only: FHA will permit VantageScore 4.0 and FICO 10T, and the Enterprises accept VantageScore-scored loans.
    - Officials' names and political quotes are left out.
36. **Freddie Mac, Primary Mortgage Market Survey (read 1 Jan 2027).**
    https://www.freddiemac.com/pmms
    - The 30-year fixed averaged 7.25% as of 31 Dec 2026, against 6.15% a year earlier. Used as a cross-check only.
37. **CFPB blog (archived), "Buy now, pay later and credit reporting" (15 Jun 2022).**
    https://www.consumerfinance.gov/about-us/blog/by-now-pay-later-and-credit-reporting/
    - The bureaus' BNPL plans vary.
38. **Equifax newsroom, "Buy Now, Pay Later credit reporting"** (the date, 9 May 2022, comes only from a search listing).
    https://www.equifax.com/newsroom/all-news/-/story/-buy-now-pay-later-credit-reporting/
    - BNPL reporting began 28 Feb 2022. These loans are suppressed from existing FICO and VantageScore models.
39. **Repo files (the related films).** `pipeline/specs/037_credit_score.py` / `.json`, `080_credit_score.json`,
    `films/080_credit_score/script.json`, `014_minimum_payment_trap_us.json`, `096_minimum_payment_trap.json`,
    `L025_credit_cards_business.json`, `films/L025_credit_cards_business/facts.py`, `L029_debt_payoff.json`, `021_bnpl.json`,
    `081_bnpl.json`.
    - The figures these films already used; see the docstring.

## Read through a page tool (READ*)

40. **FICO blog, Can Arkali, "Average U.S. FICO Score at 717 as More Consumers Face Financial Headwinds" (6 Mar 2024).**
    https://www.fico.com/blogs/average-u-s-fico-score-717-more-consumers-face-financial-headwinds
    - The Figure 1 table of the average FICO Score 8, October 2005 to October 2023.
    - Average utilisation: 35% (Oct 2023), 34% (Apr 2023), 33% (Apr 2020) and 34% (Oct 2019).
41. **FICO blog, "Average U.S. FICO Score at 718" (30 Oct 2023).**
    https://www.fico.com/blogs/average-u-s-fico-score-718
    - 718 as of April 2023, and 708 to 716 in the first year of the pandemic.
42. **FICO blog, "Average U.S. FICO Score stays at 717 ..." (9 Oct 2024).**
    https://www.fico.com/blogs/average-u-s-fico-score-stays-717-even-consumers-are-faced-economic-uncertainty
    - Down one point from April 2023 to April 2024. Card utilisation was 35% in April 2024.
43. **FICO blog, Tommy Lee, "Student Loan Delinquencies Lower the Average FICO Score to 715" (16 Apr 2025).**
    https://www.fico.com/blogs/student-loan-delinquencies-lower-average-fico-score-715
    - "As of February, the national average FICO Score stands at 715". Utilisation was 36.1%.
44. **FTC Consumer Advice, "Free Credit Reports" (page shows June 2026).**
    https://consumer.ftc.gov/articles/free-credit-reports
    - The weekly program was permanently extended. AnnualCreditReport.com is the only authorised site.
45. **FTC press release, "In FTC Study, Five Percent of Consumers Had Errors on Their Credit Reports ..." (11 Feb 2013).**
    https://www.ftc.gov/news-events/news/press-releases/2013/02/ftc-study-five-percent-consumers-had-errors-their-credit-reports-could-result-less-favorable-terms
    - 1,001 participants and 2,968 reports.
    - 1 in 5 had an error on at least one report, and 5% had errors that could mean worse terms.
    - Slightly more than 1 in 10 saw their score change, and 1 in 5 had an error corrected after a dispute.
46. **Wikimedia Commons file pages (photo leads):**
    - Federal_Trade_Commission_Building.jpg: Carol M. Highsmith, public domain.
    - CFPB_-_Consumer_Financial_Protection_Bureau_in_Washington_D.C..jpg: Tony Webster, tagged CC BY 2.0, but its metadata
      conflicts.
    - Stack_of_Envelopes_by_Martin_Vorel.jpeg: public-domain dedication.
    - LaCuCa_card_reader_-_payment_terminal_at_supermarket_register.jpg: Syced, CC0.

## Seen only second-hand (SECOND; not for screen)

- Experian's press release date for the Q3 2026 report (3 Dec 2026) comes from its Business Wire URL and a search listing. The L045
  researcher read the release itself.
- A FICO figure of 676 for the Gen Z (18-29) average, with "39 points lower than the national average". This came from a search
  summary of Bloomberg Law coverage and was not in the FICO release text read. **Left out.**
- FHA lenders may use FICO 10T / VantageScore 4.0 for case numbers from 1 Jan 2027 (HUD Mortgagee Letter 2026-11). This came from
  third-party summaries. **Left out.**
- The CFPB's estimate of medical debt its rule would have removed ($49 billion, 15 million people), from news reports. **Left out.**
- NPR (15 Jul 2025) reported on the ruling and said "More than a dozen states have introduced laws". State laws were not researched.
  **Left out.**
- The 9 May 2022 date of the Equifax BNPL article.

## Could not be read today

- The FICO Score Credit Insights report itself on fico.com returned an empty page. Its charts were not read, so no full FICO-own
  distribution by band and no FICO-own averages by age. Experian's figures are used instead, labelled as Experian data.
- FICO's current public pages read today do not state the "90 days late within 24 months" target in FICO's own words. That wording
  comes from VantageScore (its FAQ) and Experian (its 2012 explainer). FICO's own wording is "designed to predict the likelihood of not
  paying as agreed".
- The bureaus' own pages on how long Chapter 13 bankruptcy stays on a report. The law allows up to 10 years for any bankruptcy case,
  and myFICO says "7-10 years, depending on the type".
