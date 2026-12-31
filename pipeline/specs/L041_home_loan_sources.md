# L041_home_loan: sources

Research for the long film "how a home loan in India works and what changes its cost". Done on 31 Dec 2026 (UTC). The fact base, with the computed numbers and asserts, is in `pipeline/specs/L041_home_loan_research.py`. Tags match that file.

Key: READ means opened and read today. SECOND means seen only second-hand, so it must not go on screen as fact. COMPUTED means calculated in the .py file.

## Primary sources (READ)

### RBI rules

- **[RBI-EBLR-2019]** Reserve Bank of India, circular RBI/2019-20/53, "External Benchmark Based Lending", 4 Sep 2019. https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11677
  - New floating-rate retail loans from banks (housing, auto, etc.) must be linked to an external benchmark from 1 Oct 2019.
  - The allowed benchmarks are the repo rate, the 3-month and 6-month T-bill yields (FBIL), or another FBIL benchmark.
  - Spread rule: the credit risk premium changes only on a substantial change in the borrower's credit; other spread parts can change once in three years.
  - Exact: "The interest rate under external benchmark shall be reset at least once in three months."
- **[RBI-IRA-AMEND-2025]** RBI, "Reserve Bank of India (Interest Rate on Advances) (Amendment Directions), 2025", 29 Sep 2025, in force 1 Oct 2025. https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12902
  - Banks may now cut the other parts of the spread earlier than three years.
  - The fixed-rate switch at reset changed from "shall provide the option" to "may, at its option, provide a choice".
- **[RBI-IRA-2025]** RBI, "Reserve Bank of India (Commercial Banks – Interest Rates on Advances) Directions, 2025", 28 Nov 2025. https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13149
  - This consolidated rulebook repeals the 2019 circular for commercial banks.
  - Para 25: the external-benchmark rule. Para 33: the spread rule. Para 38: the three-month reset. Para 6(3): banks may lend at fixed or floating rates. Para 6(7): interest is charged at monthly rests.
- **[RBI-SDRP-2023-08]** RBI, "Statement on Developmental and Regulatory Policies", 10 Aug 2023, item 3. https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=56174
  - Exact quote: "several instances of unreasonable elongation of tenor of floating rate loans by lenders without proper consent and communication to the borrowers".
- **[RBI-PC-2023-08]** RBI, "Edited Transcript of the Reserve Bank of India's Monetary Policy Press Conference: August 10, 2023", dated 14 Aug 2023. https://www.rbi.org.in/Scripts/BS_SpeechesView.aspx?Id=1378
  - Exact: "We will not define it." The RBI left the tenure limit to each bank's board.
  - Exact: "the age factor".
  - Exact: "unduly long elongation which sometimes may going forward camouflage the underlying stress in a particular loan".
  - The officials are not named in the film.
- **[RBI-RESET-2023]** RBI circular RBI/2023-24/55, "Reset of Floating Interest Rate on Equated Monthly Instalments (EMI) based Personal Loans", 18 Aug 2023. The page is "Updated as on October 1, 2025". https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12529
  - Lenders must check repayment capacity with "adequate headroom" at sanction.
  - They must tell the borrower about EMI or tenure changes at sanction and immediately when they happen.
  - The borrower chooses a higher EMI, a longer tenure or a mix, and may prepay at any time.
  - Switching charges must be disclosed. Negative amortisation is not allowed.
  - Lenders must send a quarterly statement.
  - The fixed-rate switch is at the lender's option from 1 Oct 2025.
  - All loans had to be covered by 31 Dec 2023. The circular covers banks, co-operative banks, NBFCs and HFCs.
- **[RBI-RBC-2025]** RBI, "Reserve Bank of India (Commercial Banks – Responsible Business Conduct) Directions, 2025", 28 Nov 2025, updated as on 1 Oct 2026. https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13140
  - Para 348: the Key Facts Statement, required from 1 Oct 2024. It must include the APR and the full repayment schedule, with a line for "Total Interest Amount".
  - Paras 349-350: the reset rules for banks, applying from 1 Jan 2024.
  - Para 352: no pre-payment charges on existing floating-rate loans to individuals sanctioned before 31 Dec 2025.
  - Para 353: the rules for loans sanctioned or renewed from 1 Jan 2026.
- **[RBI-PREPAY-2012]** RBI circular DBOD.No.Dir.BC.107/13.03.00/2011-12, "Home Loans-Levy of fore-closure charges/pre-payment penalty", 5 Jun 2012. https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=7258
  - Banks may not charge for prepaying floating-rate home loans, "with immediate effect".
- **[RBI-PREPAY-2014]** RBI circular DBOD.Dir.BC.No.110/13.03.00/2013-14, 7 May 2014. https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=8868
  - The ban extends to all floating-rate term loans to individual borrowers.
- **[RBI-PREPAY-2019]** RBI circular DBR.Dir.BC.No.08/13.03.00/2019-20, 2 Aug 2019. https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11646
  - Clarifies the ban covers loans "for purposes other than business", with or without co-obligants.
- **[RBI-PREPAY-2025]** RBI, "Reserve Bank of India (Pre-payment Charges on Loans) Directions, 2025", 2 Jul 2025. https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12878
  - Applies to loans sanctioned or renewed on or after 1 Jan 2026, at banks, co-operative banks, NBFCs and AIFIs.
  - No pre-payment charges on floating-rate loans to individuals for non-business purposes, whatever the source of the money and with no lock-in.
  - Repeals the 2012, 2014 and 2019 circulars and the HFC rule.
- **[RBI-CF-2025]** RBI, "Reserve Bank of India (Commercial Banks – Credit Facilities) Directions, 2025", updated as on 1 Oct 2026. https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13156
  - Para 111, loan-to-value caps for individual housing loans: 90% up to ₹30 lakh, 80% above ₹30 lakh up to ₹75 lakh, 75% above ₹75 lakh.
  - Para 113: stamp duty and registration are not counted in the home's cost.

### Repo rate decisions

- **[RBI-MPC]** RBI, Monetary Policy Committee resolutions. Each is at https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid= followed by the number in brackets.

| Date | Decision | prid |
|---|---|---|
| 4 May 2022 | raised to 4.40% (so it was 4.00% before) | 53652 |
| 8 Feb 2023 | raised to 6.50% | 55178 |
| 7 Feb 2025 | cut to 6.25% | 59692 |
| 9 Apr 2025 | cut to 6.00% | 60176 |
| 6 Jun 2025 | cut to 5.50% | 60604 |
| 6 Aug 2025 | held at 5.50% | 60957 |
| 1 Oct 2025 | held at 5.50% | 61332 |
| 5 Dec 2025 | cut to 5.25% | 61749 |
| 6 Feb 2026 | held at 5.25% | 62169 |
| 8 Apr 2026 | held at 5.25% | 62514 |
| 5 Jun 2026 | held at 5.25% | 62863 |
| 5 Aug 2026 | held at 5.25% | 63287 |
| 7 Oct 2026 | raised by 0.25 point to 5.50%; stance changed to "calibrated tightening" | 63742 |
| 4 Dec 2026 | raised by 0.50 point to 6.00% | 64116 |

  - The 4 Dec 2026 resolution also says inflation was 6.1% in October 2026 and that "The next meeting of the MPC is scheduled for February 3 to 5, 2027".

### SBI rates (dated data, not a recommendation)

- **[SBI-EBLR-2026]** State Bank of India, "External Benchmark based Lending Rate" page, last updated 14 Dec 2026. https://sbi.bank.in/web/interest-rates/external-benchmark-based-lending-rate
  - EBLR "8.15+CRP+BSP" changes to "8.65+CRP+BSP", effective 15 Dec 2026.
- **[SBI-EBLR-HIST]** SBI, "EBLR-Historical Data", last updated 15 Dec 2026. https://sbi.bank.in/web/interest-rates/eblr-historical-data
  - Every EBLR change from 1 Oct 2019 to 15 Oct 2026.
  - The EBLR is always the repo rate plus 2.65 (COMPUTED; SBI does not state this).
  - It moved 6 to 11 days after each repo decision (COMPUTED).
- **[SBI-RATES-2026]** SBI, "Home Loans Interest Rates (Current)", last updated 15 Dec 2026. https://sbi.bank.in/web/interest-rates/interest-rates/loan-schemes-interest-rates/home-loans-interest-rates-current
  - The rate card is an image, "CRAD RATE 15122026.jpg". It was viewed but must not be shown in the film.
  - Home Loan (term loan): 8.00% to 9.30%, effective 15 Dec 2026, with "Prevailing EBLR=8.65%".
  - Rates are based on CIBIL score. Non-salaried borrowers with CIBIL below 825 pay 0.10 point more.

### Housing credit

- **[RBI-BUL-T15]** RBI Bulletin, Current Statistics Table 15, "Deployment of Gross Bank Credit by Major Sectors", dated 25 Nov 2026. https://www.rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=24606
  - Housing loans on 30 Sep 2026: ₹34,91,702 crore, up 11.5% in a year (₹33,55,731 crore on 31 Mar 2026; ₹31,32,883 crore on 19 Sep 2025).
  - All bank credit: ₹2,29,94,658 crore, up 19.4%. Personal loans: ₹74,27,342 crore.
- **[RBI-SIBC-2026-11]** RBI press release 2026-2027/1820, "Sectoral Deployment of Bank Credit – November 2026", 31 Dec 2026. https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=64297
  - Only the text was read: housing "sustained steady double-digit expansion".
  - Non-food credit grew 20.1% and personal loans 15.9%.
- **[NHB-TP-2025]** National Housing Bank, "Report on Trend & Progress of Housing in India 2025", PDF uploaded Feb 2026. https://www.nhb.org.in/wp-content/uploads/2026/02/NHB-TP-Report-2024-25-english.pdf
  - Banks' housing loans: ₹15,02,945 crore in Mar 2021 and ₹30,41,975 crore in Mar 2025, across 1,58,89,775 accounts.
  - Individual housing loans from banks and HFCs: ₹37,18,404 crore in Sep 2025 (₹36,07,534 crore in Mar 2025).
  - Individual housing loans were 11.2% of GDP in FY2024-25.
  - The report also splits loans by size.

### Tax

- **[ITA-2025]** The Income-tax Act, 2025 (No. 30 of 2025), assented 21 Aug 2025. Read in two copies:
  - The Gazette of India Extraordinary copy, 21 Aug 2025, hosted by a third party: https://www.datocms-assets.com/40521/1757303176-income-tax-act-2025.pdf
  - ICAI Direct Taxes Committee, "Income Tax Act, 2025 (as amended by the Finance Act, 2026) Including Tabular Mapping of Sections vis-a-vis Income-tax Act, 1961", April 2026: https://assets.studycafe.in/uploads/2026/04/Income-Tax-Act-2025.pdf
  - Section 1(3): the Act is in force from 1 Apr 2026.
  - Section 21(6)-(7): self-occupied homes.
  - Section 22(1)(b), (2) and (5): home-loan interest deduction, capped at ₹2,00,000 for self-occupied homes (₹30,000 in other cases).
  - Section 123 with Schedule XV: up to ₹1,50,000 in total, which can include principal repaid on a home loan.
  - Section 202: the new regime, which is the default. It allows neither the 22(1)(b) deduction for a self-occupied home nor section 123.
  - ICAI's mapping table: section 22 replaces 1961 section 24; section 123 replaces 80C; section 202 replaces 115BAC.
- **[FB-2023-MEMO]** Ministry of Finance, Memorandum explaining the provisions in the Finance Bill, 2023. https://www.indiabudget.gov.in/budget2023-24/doc/memo.pdf
  - Section 115BAC(1A) rates are "the default rates" from assessment year 2024-25 (that is, FY 2023-24).
- **[BUDGET-2023]** Union Budget 2023-24 speech, 1 Feb 2023, Annexure to Part B. https://www.indiabudget.gov.in/budget2023-24/doc/budget_speech.pdf
  - "The new tax regime for Individual and HUF, introduced by the Finance Act 2020, is now proposed to be the default regime."
  - The speaker is not named in the film.

### Photos

- **[COMMONS]** Wikimedia Commons file pages, read 31 Dec 2026. The images themselves were not viewed.
  - Biswarup Ganguly, Kolkata residential complex under construction, 2 May 2014, CC BY 3.0 (also GFDL). https://commons.wikimedia.org/wiki/File:Forum_Atmosphere_-_Residential_Complex_Under_Construction_-_Kolkata_2014-05-02_4601.JPG
  - AkhilKamuni, construction site near Gandipet, 10 Jun 2024, CC0. https://commons.wikimedia.org/wiki/File:ConstructionSite_Gandipet.jpg
  - Sindugab, housing unit construction, 10 Jun 2024, CC0. https://commons.wikimedia.org/wiki/File:Housing_unit_construction.jpg
  - Nicolas Vigier, residential skyscraper in Mumbai, 8 Apr 2016, CC0. https://commons.wikimedia.org/wiki/File:A_skyscraper_in_Mumbai_from_railway_station.jpg
  - Commons user ravichandra, scaffolding on a building under construction, 5 Jan 2022, CC BY-SA 4.0. https://commons.wikimedia.org/wiki/File:Scaffolding_for_a_building_under_construction.jpg
  - Already in the repo: `assets/photos/rbi_mumbai_hq_2024.jpg` (DesiBoy101, CC BY 4.0).

## Seen only second-hand (SECOND): not for the screen

- The Mint headline "Home loan tenures jump to over 50 years on rate hikes" (2023). Seen only as a listing title in search results.
- Moneylife (2023) and search summaries on public-sector banks stretching tenures "up to 30 years" or "up to the age of 70". Not read, so no bank's tenure or age cap is used.
- Housing credit of "₹34.28 lakh crore" on 31 Jul 2026, from an indianbankingnews.com summary. Replaced by the READ figure for 30 Sep 2026.
- The text of the Income-tax Act, 1961 (24(b) ₹2 lakh; 80C ₹1.5 lakh). Not opened. The limits were read in the 2025 Act, and the old section numbers only in ICAI's mapping table.
- The phrase "beyond retirement age" for the RBI's 2023 concern. It is press paraphrase; the RBI's own words are "the age factor".
- RBI's lending rate for fresh housing loans alone (sector-wise WALR), and housing amounts for Oct and Nov 2026. These are in xlsx files on rbidocs.rbi.org.in, which showed a captcha. Not used.
- The 2027-28 Union Budget date ("customarily 1 February"). Not confirmed.

## Not reachable today

- rbidocs.rbi.org.in (captcha)
- incometaxindia.gov.in (403: the department's Act pages and its press release on the 1 Apr 2026 start date)
- egazette.gov.in (no connection)
- HDFC Bank's home-loan rate page (404)
- api.openverse.org (429)
- Wikimedia Commons category pages (429 after two requests)

## Figures the related Shorts already used (do not repeat)

- **117_mortgage_prepay (US):** $400,000 over 30 years at 7.28% (Freddie Mac, 19 Nov 2026), $2,737 a month and about $585,000 of interest. One extra payment a year pays the loan off in 23 years 9 months, about 6 years early, saving about $143,000 ($442,000 of interest) for about $63,000 of extra payments.
- **110_no_cost_emi:** SBI Card's ₹35,000 purchase over 6 EMIs at 14%: ₹1,386 of interest, a ₹1,386 (3.96%) discount and an EMI of ₹5,833. GST of 18% on the interest is ₹249.48 (HDFC Bank). Processing fee ₹99-699 + GST.
- **102_car_loan_cost (US):** a $35,000 car at 7%, 72 vs 48 months: $597 vs $838 a month and $7,963 vs $5,230 of interest, a $2,734 difference. Also the 20/4/10 rule.
- **L026_rent_vs_buy (US):** NAR median $421,900, Zillow rent $2,243 and 7.28%. Owning vs renting is left to L026.
