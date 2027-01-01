r"""L041_home_loan facts: HOME LOAN EMI EXPLAINED: WHY ₹50 LAKH COSTS ₹1.04 CRORE (16:9 long film, 1920x1080; airs Mon 8 Feb
2027, 23:30 IST). Pillar: financing_traps. Currency INR (lakh / crore). India audience first; global viewers welcome.

THIS FILE = (1) the research file's docstring VERBATIM (every source tag: [RBI-EBLR-2019], [RBI-MPC], [SBI-EBLR-HIST], [ITA-2025]
...), then (2) THE MODEL BLOCK: pipeline/specs/L041_home_loan_research.py lines 253-843 copied VERBATIM (the rules, REPO, SBI_EBLR,
SBI_CARD, scale, TAX, the worked example emi() / schedule() / BASE / YEARLY / GRID / STEPS / RISE / SHOCK_* / PP_*, derived values,
TRUE_SCALE, every assert, TITLE_IDEA / TITLE_ALTERNATES, TIME_SENSITIVE, LEFT_OUT, CARE, STORY, PHOTOS). LATER STAGES NEVER CHANGE
IT. Then (3) the stage-1 FILM BLOCK: every on-screen string and spoken figure of the film, computed from the MODEL BLOCK and
asserted (no new research). Later stages add their own blocks at the END (above the "later stages" line) with insert_block41_sN.py,
and never re-run assemble_facts41.py. `python3 films/L041_home_loan/facts.py` re-runs every assert.

CARE (short form; the full text is the MODEL BLOCK's CARE / LEFT_OUT): NO ADVICE FOR ANY PERSON (habits and questions, never
"prepay", "choose fixed / floating", "pick a shorter tenure", "pick this regime", "switch banks"; EDUCATION line through the money
sections). NO LENDER RECOMMENDED (SBI only as the source of dated published rates; no logo, no branch, no "cheapest", no bank table).
ILLUSTRATION / COMPUTED labels on every loan figure with the assumptions (ASSUME); the 2022-23 case says ASSUME_SHOCK. THE DATE RULE:
every "today" figure carries its date and source ON SCREEN (SRC_REPO, SRC_SBI, SRC_CREDIT, SRC_TAX); the VOICE never says "today /
now / currently / this year" about a rate or a tax rule (the RBI decides on Fri 5 Feb 2027, three days before airing; the Budget
may propose tax changes). RULES WITH THEIR DATES AND LIMITS (EBLR: commercial banks, new floating-rate retail loans from 1 Oct 2019,
reset at least every three months; reset rules 18 Aug 2023, all loans by 31 Dec 2023; fixed-rate switch at the lender's option
since 1 Oct 2025; pre-payment: floating-rate loans to individuals, non-business; never "free" without "floating-rate"). QUOTES
EXACT, attributed and dated ("THE RBI · 10 AUG 2023"); RBI officials not named; a RECREATION card quotes only words in this file.
TAX as the law now names it (section 22, formerly 24(b); section 123 with Schedule XV, formerly 80C; section 202, the default
regime); facts only; no rupee tax savings for the example. NO FEAR-MONGERING, NO HYPE (rates also fall: 2025 -1.25 points). NO
POLITICS (no minister, governor, MPC member or party).

======================================== THE RESEARCH FILE'S DOCSTRING (VERBATIM) ====================================
Research for long film L041_home_loan (7-9 min, airs Mon 8 Feb 2027, 23:30 IST). Pillar financing_traps. Fact base only:
no script.

New topic: how a home loan in India really works, explained plainly, and what changes its total cost. The EMI formula (reducing
balance) and why early EMIs are mostly interest, worked on one labelled ILLUSTRATION (Rs 50 lakh, 20 years, 8.5%: a round rate
inside SBI's published home-loan card range of 8.00%-9.30% from 15 Dec 2026); floating rates and the RBI's external-benchmark
rule (EBLR, 1 Oct 2019); the repo path 2025-2026 (cuts of 1.25 points in 2025, hikes of 0.75 point in Oct-Dec 2026) and how a
repo move reaches an EMI or a tenure; the "tenure creep" trap and the RBI's Aug 2023 reset rules (with the 1 Oct 2025 change:
the switch-to-fixed choice is now at the LENDER's option); prepayment (no charges on floating-rate loans to individuals since
2012/2014, re-made in the 2 Jul 2025 Directions for loans from 1 Jan 2026) and what one part-prepayment does; the tax angle as
dated facts (Income-tax Act, 2025 in force from 1 Apr 2026: section 22 = old 24(b), section 123 = old 80C, section 202 = the
default new regime); scale (bank housing loans Rs 34.92 lakh crore on 30 Sep 2026). The script and film agents must use these
figures and must not go beyond them. Researched 2026-12-31 (UTC). For education only. Not financial advice.

DATE RULE (brief): every "today" figure carries its date and source. Latest repo rate: 6.00% from 4 Dec 2026 (RBI MPC). The next
MPC meeting is 3-5 Feb 2027 (RBI, 4 Dec 2026): its decision is due Fri 5 Feb 2027, THREE DAYS BEFORE AIRING. Say "as of
December 2026" for the repo rate, SBI's EBLR (8.65%, from 15 Dec 2026) and SBI's card rates (8.00%-9.30%, w.e.f. 15 Dec 2026).
See TIME_SENSITIVE (also: the Union Budget for 2027-28, customarily presented on 1 Feb, could propose tax changes).

Related films (go deeper, do not repeat):
  117_mortgage_prepay (Short, US): $400,000, 30 years, 7.28% (Freddie Mac PMMS, 19 Nov 2026), $2,737 a month, about $585,000 of
          interest ("more than you borrowed"), ONE EXTRA PAYMENT A YEAR -> paid off in 23 years 9 months, about 6 years early,
          about $143,000 saved ($442,000 interest), about $63,000 of extra payments. Thumbnail photo single_family_home_brick.jpg.
          This film must NOT reuse the "13 payments a year" device or any $ figure: its prepayment example is ONE lump sum in Rs,
          and its rules are Indian (RBI). The natural door into this film ("Related video" on 117 -> L041 once public).
  110_no_cost_emi (Short, India): SBI Card's own example Rs 35,000 over 6 EMIs at 14% -> Rs 1,386 interest, Rs 1,386 (3.96%)
          upfront discount, EMI Rs 5,833; 18% GST on the interest part (Rs 249.48, HDFC Bank); processing Rs 99-699 + GST. It
          explains a consumer EMI. This film explains the HOME-LOAN EMI formula - do not repeat 110's figures or GST point.
  102_car_loan_cost (Short, US): $35,000 car at 7% APR, 72 vs 48 months: $597 vs $838 a month, $7,963 vs $5,230 interest, $2,734
          more; the 20/4/10 rule. Same idea as this film's "longer tenure, smaller EMI, more interest" - but in $ and for a car.
          Here the tenure comparison is 20/25/30 years in Rs; do not quote 102's numbers.
  L026_rent_vs_buy (long, US): rent vs buy (NAR, Zillow, Freddie Mac 7.28%). OWNING VS RENTING IS NOT THIS FILM'S QUESTION: one
          line at most, then link L026. Do not reuse its US price, rent or rate.
  L029_debt_payoff (long, US): avalanche vs snowball, card debt. Not needed beyond the idea "interest is charged on the balance".
  L037_retirement_number: the tenure-into-retirement risk can point to it; no figures shared.
  L039_rupee_vs_dollar used REPO_2026 = {7 Oct 2026: 5.50, 4 Dec 2026: 6.00}; both are RE-VERIFIED below from the MPC resolutions.
Analytics [ANALYTICS] (docs/analytics/2026-12-30.md): YouTube search = 35% of views (up from 9%); searchable question-style titles
and money-math answers get found and held; India topics pull views; long films get almost no impressions on their own and need
links from Shorts (117 / 110 / 102 are the doors).

Units: Rs; 1 lakh = 1e5, 1 crore = 1e7, 1 lakh crore = 1e12. "Percentage point" (pp) = a change in a rate (8.50% -> 8.75% is
+0.25 pp = 25 basis points). EMI = equated monthly instalment. Months counted from the first EMI.
READ     = opened today (31 Dec 2026) and read there (RBI web pages: circulars, directions, MPC resolutions, press releases,
           Bulletin table, press-conference transcript; SBI web pages and SBI's card-rate image, viewed; NHB PDF; Budget 2023-24 PDFs
           on indiabudget.gov.in; the Income-tax Act, 2025 text in the gazette copy and in ICAI's amended edition; Commons file pages).
READ*    = read through a page-reading tool that returns quotes/summaries (none needed for a figure used here).
SECOND   = seen only second-hand: a search-result snippet, a news summary or a page that refused automated reading. Never on
           screen as fact without its label; better left out.
COMPUTED = arithmetic here from READ figures or from the labelled ILLUSTRATION (asserted below).
ILLUSTRATION = an assumption chosen here to show the arithmetic (the loan, the rate, the prepayment, the timing of a rate rise).
           Never a quote, a forecast or anyone's actual loan.
Refused or unreachable today: rbidocs.rbi.org.in (captcha page: the Sectoral Deployment statements xlsx and the sector-wise WALR
tables were NOT read; the RBI Bulletin's HTML Table 15 was read instead), incometaxindia.gov.in (403: the Act, the department's
press release of the 1 Apr 2026 commencement and its section pages were NOT opened there; the Act was read in the gazette copy
and ICAI's edition), egazette.gov.in (no connection), HDFC Bank's rate page (404: no second bank's rates), api.openverse.org (429
all day: photo leads from Commons file pages, read slowly), Wikimedia Commons category pages (429 after two requests).

Sources (tag, date, what was taken):
  [RBI-EBLR-2019] RBI circular RBI/2019-20/53, DBR.DIR.BC.No.14/13.03.00/2019-20, "External Benchmark Based Lending", 4 Sep 2019,
          to scheduled commercial banks (excluding RRBs), small finance banks, local area banks
          (rbi.org.in/Scripts/NotificationUser.aspx?Id=11677). READ. Why: "The ISG observed that internal benchmarks such as the
          Base rate/MCLR have not delivered effective transmission of monetary policy." Rule: "it has now been decided to link
          all new floating rate personal or retail loans (housing, auto, etc.) and floating rate loans to Micro and Small
          Enterprises extended by banks with effect from October 01, 2019 to external benchmarks." Benchmarks: "Reserve Bank of
          India policy repo rate"; "Government of India 3-Months Treasury Bill yield published by the Financial Benchmarks India
          Private Ltd (FBIL)"; the 6-month T-bill yield (FBIL); "Any other benchmark market interest rate published by the FBIL."
          Spread: "Banks are free to decide the spread over the external benchmark. However, credit risk premium may undergo
          change only when borrower's credit assessment undergoes a substantial change, as agreed upon in the loan contract.
          Further, other components of spread including operating cost could be altered once in three years." Reset (exact):
          "The interest rate under external benchmark shall be reset at least once in three months." Old MCLR/base-rate loans
          "shall continue till repayment or renewal"; borrowers eligible to prepay without charges may switch to the external
          benchmark "without any charges/fees, except reasonable administrative/ legal costs". One benchmark per loan category.
  [RBI-IRA-AMEND-2025] RBI/2025-26/83, DOR.CRE.REC.51/13.03.00/2025-26, "Reserve Bank of India (Interest Rate on Advances)
          (Amendment Directions), 2025", 29 Sep 2025, in force 1 Oct 2025 (NotificationUser.aspx?Id=12902). READ. (A) new
          proviso: "Provided that, the other spread components may be reduced by banks for a loan category earlier than three
          years for customer retention, on justifiable grounds, in a non-discriminatory manner, and in terms of the bank's
          policy." (B) in the 2023 reset circular, "shall ... provide the option" became "may, at its option, provide a choice"
          to switch to a fixed rate. (C) FAQ 3(b) now reads "Switch to fixed interest rate for the remaining portion of the loan,
          where such an option is provided by the RE"; FAQs 4 and 5 deleted.
  [RBI-IRA-2025] "Reserve Bank of India (Commercial Banks - Interest Rates on Advances) Directions, 2025", RBI/DOR/2025-26/161,
          28 Nov 2025, effective on issue (BS_ViewMasDirections.aspx?id=13149). READ. The consolidated rulebook that REPEALED the
          2019 circular and older instructions for commercial banks (para 46). Para 25: "All floating rate personal or retail
          loans (housing, auto, etc.), and floating rate loans extended by banks to Micro, Small and Medium Enterprises (MSME)
          shall be benchmarked to an External Benchmark Rate." Para 33 = the 2019 spread rule + the 2025 proviso. Para 38 (exact):
          "The interest rate under external benchmark shall be reset at least once in three months." Para 6(3): "A bank shall
          have the freedom to offer all categories of advances on fixed or floating interest rates." Para 6(7): "Interest shall be
          charged on all advances at monthly rests." Para 45(4)(v): fixed-rate loans of tenor above three years are exempt from
          the benchmark rules. (Commercial banks only; HFCs/NBFCs are not under the EBLR rule.)
  [RBI-SDRP-2023-08] RBI, "Statement on Developmental and Regulatory Policies", 10 Aug 2023 (BS_PressReleaseDisplay.aspx?
          prid=56174), item 3 "Responsible Conduct in Lending: Greater transparency in Interest Rate Reset of Equated Monthly
          Instalments (EMI) based Floating Interest Loans". READ. Exact: "The supervisory reviews undertaken by the Reserve Bank
          and the feedback and references from members of public have revealed several instances of unreasonable elongation of
          tenor of floating rate loans by lenders without proper consent and communication to the borrowers."
  [RBI-PC-2023-08] RBI, "Edited Transcript of the Reserve Bank of India's Monetary Policy Press Conference: August 10, 2023",
          dated 14 Aug 2023 (BS_SpeechesView.aspx?Id=1378). READ. A reporter asked how RBI defines "unreasonable elongation";
          the RBI's answers (exact): "It is up to the Board to decide what is a reasonable tenure and increasing that beyond a
          particular period would be deemed as unreasonable. It is left to the individual institution to define it. We will not
          define it." and "this is something which banks will have to assess taking into account the payment capacity of the
          borrower and how long his payment capacity is lasting, the age factor. It will vary from individual to individual, the
          age factor, and the payment capacity also it is necessary to avoid unduly long elongation which sometimes may going
          forward camouflage the underlying stress in a particular loan. Therefore, the extension of tenure has to be for a
          reasonable period." (Speakers are RBI officials - name them as "the RBI", per CARE. The words "beyond retirement age"
          are press paraphrase, SECOND: the RBI said "the age factor".)
  [RBI-RESET-2023] RBI/2023-24/55, DOR.MCS.REC.32/01.01.003/2023-24, "Reset of Floating Interest Rate on Equated Monthly
          Instalments (EMI) based Personal Loans", 18 Aug 2023, page "Updated as on October 1, 2025", to SCBs, RRBs, UCBs,
          StCBs/DCCBs and NBFCs "(including Housing Finance Companies)" (NotificationUser.aspx?Id=12529). READ. Exact: "At the time
          of sanction of EMI based floating rate personal loans, REs are required to take into account the repayment capacity of
          borrowers to ensure that adequate headroom/ margin is available for elongation of tenor and/ or increase in EMI"; "in
          the wake of rising interest rates, several consumer grievances related to elongation of loan tenor and/or increase in
          EMI amount, without proper communication with and/or consent of the borrowers have been received." Requirements (exact
          where quoted): (i) at sanction, "clearly communicate to the borrowers about the possible impact of change in benchmark
          interest rate on the loan leading to changes in EMI and/or tenor or both"; any increase "shall be communicated to the
          borrower immediately"; (ii) fixed-rate switch: since 1 Oct 2025 "may, at its option, provide a choice" (was "shall
          provide the option"); (iii) "The borrowers shall also be given the choice to opt for (i) enhancement in EMI or
          elongation of tenor or for a combination of both options; and, (ii) to prepay, either in part or in full, at any point
          during the tenor of the loan."; (iv) switching charges disclosed in the sanction letter; (v) "REs shall ensure that the
          elongation of tenor in case of floating rate loan does not result in negative amortisation."; (vi) a quarterly
          statement with "the principal and interest recovered till date, EMI amount, number of EMIs left and annualized rate of
          interest / Annual Percentage Rate (APR) for the entire tenor of the loan". Deadline: "extended to the existing as well
          as new loans suitably by December 31, 2023". For banks these now sit in [RBI-RBC-2025] paras 349-350.
  [RBI-RBC-2025] "Reserve Bank of India (Commercial Banks - Responsible Business Conduct) Directions, 2025", RBI/2025-26/170,
          DOR.MCS.REC.No.89/01-01-032/2025-26, 28 Nov 2025, "Updated as on October 1, 2026" (BS_ViewMasDirections.aspx?id=13140).
          READ. Para 348: Key Facts Statement for "all new retail and MSME term loans sanctioned on or after October 1, 2024";
          validity "at least three working days"; "The KFS shall also include a computation sheet of Annual Percentage Rate (APR),
          and the amortisation schedule of the loan over the loan tenor"; the KFS template has a line "Total Interest Amount to be
          charged during the entire tenor of the loan". Para 349: reset rules "applicable to the existing as well as new personal
          loans with effect from January 1, 2024"; (2) "a bank may, at its option, provide a choice to the borrowers to switch
          over to a fixed rate"; Note: on a class-wide reset "say home loan" the bank shall offer "(i) Either enhancement in EMI
          or elongation of number of EMIs, keeping the EMI unchanged or a combination of both options; (ii) Switch to fixed
          interest rate for the remaining portion of the loan, where such an option is provided by the bank; and (iii) To prepay,
          either in part or in full, at any point during the residual tenor of the loan."; (5) no negative amortisation; (6) the
          quarterly statement. Para 352 (exact): "In case of existing floating rate term loans sanctioned before December 31,
          2025 for purposes other than business to individual borrowers with or without co-obligant(s), a bank shall not charge
          pre-payment charges." Para 353(1) (loans sanctioned or renewed on or after 1 Jan 2026): "For all floating rate loans
          granted for purposes other than business to individuals, with or without co-obligant(s), a bank shall not levy
          pre-payment charges"; 353(3) "irrespective of the source of funds used for pre-payment of loans, either in part or in
          full, and without any minimum lock-in period"; 353(4) dual/special-rate loans: depends on "whether the loan is on
          floating rate at the time of pre-payment"; 353(5) other cases (e.g. fixed-rate loans): "as per the approved policy of
          the bank", and for term loans "based on the amount being prepaid".
  [RBI-PREPAY-2012] RBI/2011-12/589, DBOD.No.Dir.BC.107/13.03.00/2011-12, "Home Loans-Levy of fore-closure charges/pre-payment
          penalty", 5 Jun 2012 (NotificationUser.aspx?Id=7258). READ. Exact: "banks will not be permitted to charge foreclosure
          charges/pre-payment penalties on home loans on floating interest rate basis, with immediate effect." Why: the Damodaran
          committee found foreclosure charges "are seen as a restrictive practice deterring the borrowers from switching over to
          cheaper available source" (the committee chairman's name is in RBI's text; the film need not say it).
  [RBI-PREPAY-2014] RBI/2013-14/582, DBOD.Dir.BC.No.110/13.03.00/2013-14, 7 May 2014 (Id=8868). READ. Exact: "banks will not be
          permitted to charge foreclosure charges/ pre-payment penalties on all floating rate term loans sanctioned to individual
          borrowers, with immediate effect." [RBI-PREPAY-2019] RBI/2019-20/29, 2 Aug 2019 (Id=11646). READ. Clarified: "on any
          floating rate term loan sanctioned, for purposes other than business, to individual borrowers with or without
          co-obligant(s)."
  [RBI-PREPAY-2025] RBI/2025-26/64, DoR.MCS.REC.38/01.01.001/2025-26, "Reserve Bank of India (Pre-payment Charges on Loans)
          Directions, 2025", 2 Jul 2025 (Id=12878). READ. "shall be applicable to all loans and advances sanctioned or renewed on or
          after January 1, 2026"; applies to "all commercial banks (excluding payments banks), co-operative banks, NBFCs and All
          India Financial Institutions"; 5(i) "For all loans granted for purposes other than business to individuals, with or
          without co-obligant(s), an RE shall not levy pre-payment charges"; repeals (Annex) the 2012, 2014 and 2019 circulars and
          the HFC Master Direction's para 85.7, from the effective date. The new part is BUSINESS loans to individuals and MSEs
          (not this film's subject).
  [RBI-CF-2025] "Reserve Bank of India (Commercial Banks - Credit Facilities) Directions, 2025", updated as on 1 Oct 2026
          (BS_ViewMasDirections.aspx?id=13156). READ. Para 111 table "Individual Housing Loans": "Up to Rs 30 lakh": LTV <= 80
          (risk weight 35) or > 80 and <= 90 (50); "Above Rs 30 lakh & up to Rs 75 lakh": <= 80 (35); "Above Rs 75 lakh": <= 75
          (50). Para 113: banks "shall not include stamp duty, registration and other documentation charges in the cost of the
          housing property it finances" (exemption: homes costing up to Rs 10 lakh).
  [RBI-MPC] RBI MPC resolutions (BS_PressReleaseDisplay.aspx?prid=...), READ (para 2 of each): 4 May 2022 (53652) "Increase
          the policy repo rate ... by 40 basis points to 4.40 per cent"; 8 Feb 2023 (55178) "by 25 basis points to 6.50 per cent";
          7 Feb 2025 (59692) "by 25 basis points to 6.25 per cent"; 9 Apr 2025 (60176) "by 25 basis points to 6.00 per cent"; 6 Jun
          2025 (60604) "by 50 basis points (bps) to 5.50 per cent"; 6 Aug 2025 (60957) "maintain the policy repo rate at 5.50 per
          cent"; 1 Oct 2025 (61332) "unchanged at 5.50 per cent"; 5 Dec 2025 (61749) "reduce the policy repo rate ... to 5.25 per
          cent"; 6 Feb 2026 (62169), 8 Apr 2026 (62514), 5 Jun 2026 (62863), 5 Aug 2026 (63287): "unchanged at 5.25 per cent"; 7
          Oct 2026 (63742): "voted unanimously to increase the policy repo rate ... by 25 bps to 5.50 per cent" and stance changed
          to "calibrated tightening" ("rate cuts are off the table in the near term"); 4 Dec 2026 (64116, 64th meeting): "increase
          the policy repo rate ... by 50 bps to 6.00 per cent" (5-1 vote; one member wanted 25 bps); "Headline CPI inflation
          increased from 5.5 per cent in September to 6.1 per cent in October, exceeding the upper tolerance level for the first
          time in two years"; "The quantum and duration of the tightening cycle is unknown at this juncture and will depend on
          incoming data."; "The next meeting of the MPC is scheduled for February 3 to 5, 2027." (Members' names: not used.)
  [SBI-EBLR-2026] SBI, "External Benchmark based Lending Rate" page (sbi.bank.in/web/interest-rates/external-benchmark-based-
          lending-rate), "Last Updated On : Monday, 14-12-2026". READ. "External Benchmark based Lending Rate (EBLR) = External
          Benchmark Rate (EBR) + Credit Risk Premium (CRP)"; "EBLR/RLLR effective from 15 th December 2026": EBLR existing
          "8.15+CRP+BSP", revised "8.65+CRP+BSP"; RLLR 7.75+CRP -> 8.25+CRP.
  [SBI-EBLR-HIST] SBI, "EBLR-Historical Data" (sbi.bank.in/web/interest-rates/eblr-historical-data), last updated 15-12-2026.
          READ. Effective date -> EBLR: 01.10.2019 8.05+CRP; 01.01.2020 7.80; 01.04.2020 7.05; 01.07.2020 6.65; 01.06.2022 7.05;
          15.06.2022 7.55; 15.08.2022 8.05+CRP+BSP; 01.10.2022 8.55; 15.12.2022 8.90; 15.02.2023 9.15; 15.02.2025 8.90; 15.04.2025
          8.65; 15.06.2025 8.15; 15.12.2025 7.90; 15.10.2026 8.15 (the 15.12.2026 revision to 8.65 is on [SBI-EBLR-2026]).
  [SBI-RATES-2026] SBI, "Home Loans Interest Rates (Current)" page (sbi.bank.in/web/interest-rates/interest-rates/loan-schemes-
          interest-rates/home-loans-interest-rates-current), "Last Updated On : Tuesday, 15-12-2026"; the rate card is an image
          ("CRAD RATE 15122026.jpg"), downloaded to scratch and VIEWED (READ). Title "HOME & HOME RELATED LOAN INTEREST RATE*":
          Home Loan (TL) "8.00% to 9.30%"; Home Loan Maxgain (OD) 8.50%-9.80%; Top Up Loan 8.50%-11.25%; Top Up (OD) 9.00%-11.75%;
          Loan Against Property (P-LAP) 9.70%-11.25%; Reverse Mortgage 11.05%; YONO Insta Home Top up 8.85%; "All Home Loans are
          linked to External bechmark Rate(EBLR) Prevailing EBLR=8.65%" (sic); "Additional premium of 10bps for non salaried
          customers with CIBIL score of less than 825 on Home Loans and Home Top up Loans"; "Interest rate are based on CIBIL
          Score"; "w.e.f. 15.12.2026". The page's summary widget still showed "8.00%* p.a. onwards w.e.f. 15.10.2026" (the low end
          did not move when the EBLR rose on 15 Dec 2026).
  [RBI-BUL-T15] RBI Bulletin, Current Statistics, Table 15 "Deployment of Gross Bank Credit by Major Sectors", dated 25 Nov 2026
          (BS_ViewBulletin.aspx?Id=24606). READ. Rs crore, outstanding on 31 Mar 2026 / 19 Sep 2025 / 31 Aug 2026 / 30 Sep 2026,
          growth FY-so-far / y-o-y: Bank credit 2,13,61,435 / 1,92,61,332 / 2,23,87,567 / 2,29,94,658, +7.6% / +19.4%; Personal
          loans 69,77,377 / 63,34,523 / 73,17,337 / 74,27,342, +6.4% / +17.3%; HOUSING 33,55,731 / 31,32,883 / 34,54,862 /
          34,91,702, +4.1% / +11.5%; Vehicle loans 8,12,206 (30 Sep 2026, +15.5%); priority-sector housing (memo) 10,40,143
          (+6.7%). Notes: "Data are provisional"; bank credit rows from the Section-42 return (all SCBs), sectoral rows from the SIBC
          return of select banks "accounting for about 95 per cent of total non-food credit" - so shares across the two are
          approximate.
  [RBI-SIBC-2026-11] RBI press release 2026-2027/1820, "Sectoral Deployment of Bank Credit - November 2026", 31 Dec 2026
          (prid=64297). READ (text only; the statements xlsx is on rbidocs, refused). Non-food bank credit +20.1% y-o-y on 30 Nov
          2026 (11.4% a year earlier); personal loans +15.9% (12.6%); "Segments such as 'housing' and 'vehicle loans' sustained
          steady double-digit expansion". (No housing rupee figure in the text: Sep 2026 is the latest READ amount.)
  [NHB-TP-2025] National Housing Bank, "Report on Trend & Progress of Housing in India 2025" (PDF uploaded Feb 2026,
          nhb.org.in/wp-content/uploads/2026/02/NHB-TP-Report-2024-25-english.pdf, 88 pages). READ. Table 1.1 (source RBI): SCB
          housing loans 31 Mar 2021 Rs 15,02,945 crore in 1,06,96,540 accounts -> 31 Mar 2025 Rs 30,41,975 crore in 1,58,89,775
          accounts ("have doubled"). Graph 1.3 (source NHB), individual housing loans of banks + HFCs, Rs crore: Mar-23 28,26,090;
          Mar-24 32,27,936; Mar-25 36,07,534 (PSBs 15,91,377; private banks 12,97,730; HFCs 6,72,170; RRBs 46,257); Sep-25
          37,18,404 (+9.5% y-o-y). "The outstanding individual housing loan to GDP ratio increased from 8.0 percent in FY 2014-15 to
          11.2 percent in FY 2024-25." Table 1.4 (SCBs by loan size, Mar 2025): Rs 25-50 lakh band 31.64% of the amount; Rs 50 lakh-
          1 crore 22.53%; Rs 10-25 lakh 22.71%. No average TICKET size is published there (see COMPUTED average balance).
  [ITA-2025] The Income-tax Act, 2025 (No. 30 of 2025), assented 21 Aug 2025. READ in (a) a copy of the Gazette of India
          Extraordinary issue ("New Delhi, the 21st August, 2025", "No. 30 of 2025"), PDF hosted at datocms-assets.com, and (b)
          ICAI Direct Taxes Committee, "Income Tax Act, 2025 (as amended by the Finance Act, 2026) Including Tabular Mapping of
          Sections vis-a-vis Income-tax Act, 1961", April 2026 (P4164 Revised), PDF hosted at assets.studycafe.in. Section 1(3):
          "it shall come into force on the 1st April, 2026." ICAI foreword: "The Income-tax Act, 2025 comes into force on 1st
          April, 2026"; Income-tax Rules, 2026 "notified on 20th March, 2026". Section 21(6)-(7): annual value nil if the owner
          occupies the house "for his own residence", for "two of such houses". Section 22(1)(b): deduction of "the amount of any
          interest payable on such capital" (borrowed to acquire/construct/repair); 22(1)(c): pre-construction interest "in five
          equal instalments"; 22(2): for self-occupied property the deduction "shall not exceed (a) Rs 200000" if acquired or
          constructed "within five years from the end of tax year in which capital was borrowed" with the lender's certificate,
          "(b) Rs 30000 in any other case"; 22(5): aggregate for such properties "shall not exceed Rs 200000". Section 123: "a
          deduction of the whole of the amount paid or deposited in the tax year, being the aggregate of the sums enumerated in
          Schedule XV, as does not exceed Rs 150000"; Schedule XV item (r): "payment made for purchase or construction of a
          residential house property", including "repayment of the amount borrowed by the assessee from ... any bank" (para
          3(iii)). Section 202 "New tax regime for individuals, Hindu undivided family and others": applies "unless the person
          exercises the option"; total income computed "without any exemption or deduction under ... (v) section 22(1)(b), in
          respect of properties referred to in section 21(6)" and "(xii) Chapter VIII other than the provisions of sections
          124(1) and 124(2), or 125(2) or 146" (so no section 123), and without set-off of "any loss under the head "Income from
          house property" with any other head of income". ICAI mapping table: 2025 s.22 <- 1961 s.24 (and 25); s.123 (read with
          Schedule XV) <- 80C, 80CCC, 80CCE; s.202 <- 115BAC.
  [FB-2023-MEMO] Ministry of Finance, Memorandum explaining the provisions in the Finance Bill, 2023 (indiabudget.gov.in/
          budget2023-24/doc/memo.pdf). READ. "With effect from assessment year 2024-25, it is proposed that the following rates
          provided under the proposed sub-section (1A) of section 115BAC of the Act shall be the rates applicable"; "Thus, rates
          given in sub-section (1A) of section 115BAC of the Act are the default rates." [BUDGET-2023] Budget speech 2023-24, 1 Feb
          2023, Annexure to Part B (indiabudget.gov.in/budget2023-24/doc/budget_speech.pdf). READ: "The new tax regime for
          Individual and HUF, introduced by the Finance Act 2020, is now proposed to be the default regime."; "can opt to be taxed
          under the old regime". (AY 2024-25 = FY 2023-24. The speaker is not named - no politics.)
  [COMMONS] Wikimedia Commons file pages, read 31 Dec 2026 (HTML, slowly). READ. See PHOTOS.
  SECOND only (not for screen without a label; most are better left out):
  [SECOND-MINT-2023] Mint headline "Home loan tenures jump to over 50 years on rate hikes" (2023, seen only as a magzter listing
          title in a search result). Consistent with the COMPUTED 2022-23 ILLUSTRATION (about 50 years), not read.
  [SECOND-PSB-TENOR] Moneylife (2023) "PSBs extend home loan tenor up to 30 years as rate hikes bite hard" and search summaries
          of "up to the age of 70" caps: not read. Do not quote any bank's tenure or age cap.
  [SECOND-JUL-2026] Housing credit "Rs 34.28 lakh crore" (+11.3%) for 31 Jul 2026 (indianbankingnews.com summary). Superseded by
          the READ Rs 34,91,702 crore for 30 Sep 2026 [RBI-BUL-T15].
  [SECOND-1961] The 1961 Act's own wording of s.24(b) (Rs 2 lakh) and 80C (Rs 1.5 lakh) was not opened today: the limits are
          READ in the 2025 Act and the section mapping in ICAI's table. Say "formerly section 24(b) / 80C" only.
  [SECOND-WALR] RBI's sector-wise weighted average lending rate on fresh HOUSING loans (Tables 8-9 of its monthly release) -
          the xlsx is on rbidocs (refused). Not used. (Overall WALR on fresh rupee loans: 8.61% in Aug 2026, READ in prid=63702 -
          all loan types, not housing; not needed.)
"""

# ===================================================================================================================
# =========== THE MODEL BLOCK: pipeline/specs/L041_home_loan_research.py lines 253-843, VERBATIM ===========
# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================
# ===================================================================================================================
import math
from datetime import date

LAKH, CRORE, LAKH_CRORE = 1e5, 1e7, 1e12

# ================================================================ 1. the rules (dated)
EBLR_RULE = dict(circular="RBI/2019-20/53", dated=date(2019, 9, 4), effective=date(2019, 10, 1),
                 covers="all new floating rate personal or retail loans (housing, auto, etc.) [and MSE loans] by banks",
                 benchmarks=("RBI policy repo rate", "3-month T-bill yield (FBIL)", "6-month T-bill yield (FBIL)",
                             "any other FBIL benchmark"),
                 reset_quote="The interest rate under external benchmark shall be reset at least once in three months.",
                 reset_max_months=3,
                 spread="credit risk premium changes only on a substantial change in the borrower's credit assessment; other "
                        "components once in three years (from 1 Oct 2025 they may be REDUCED earlier)",
                 consolidated=date(2025, 11, 28))                       # [RBI-EBLR-2019] [RBI-IRA-AMEND-2025] [RBI-IRA-2025]
RESET_RULE = dict(announced=date(2023, 8, 10), circular=date(2023, 8, 18), deadline=date(2023, 12, 31),
                  in_bank_directions_from=date(2024, 1, 1),
                  fixed_switch_changed=date(2025, 10, 1),               # "shall ... the option" -> "may, at its option ... a choice"
                  borrower_choices=("raise the EMI", "lengthen the tenure (keep the EMI)", "a mix of both",
                                    "prepay in part or in full at any time"),
                  no_negative_amortisation=True, quarterly_statement=True,
                  covers="EMI-based floating-rate personal loans (home loans included) at banks, co-op banks, NBFCs and HFCs")
                                                                        # [RBI-SDRP-2023-08] [RBI-RESET-2023] [RBI-RBC-2025]
PREPAY_RULE = [  # (date, who, what, source) - all READ
    (date(2012, 6, 5), "scheduled commercial banks", "no foreclosure charges / pre-payment penalties on FLOATING-rate HOME loans",
     "[RBI-PREPAY-2012]"),
    (date(2014, 5, 7), "scheduled commercial banks", "extended to ALL floating-rate term loans to individual borrowers",
     "[RBI-PREPAY-2014]"),
    (date(2019, 8, 2), "banks", "clarified: loans 'for purposes other than business', with or without co-obligants",
     "[RBI-PREPAY-2019]"),
    (date(2025, 7, 2), "banks, co-op banks, NBFCs (incl. HFCs), AIFIs", "Directions for loans sanctioned/renewed from 1 Jan 2026: "
     "no pre-payment charges on floating-rate loans to individuals (non-business); any source of funds; no lock-in",
     "[RBI-PREPAY-2025]"),
]
PREPAY_NEW_RULE_FROM = date(2026, 1, 1)                                  # [RBI-PREPAY-2025] [RBI-RBC-2025] para 353
KFS_FROM = date(2024, 10, 1)                                             # KFS with APR + amortisation schedule [RBI-RBC-2025] para 348
KFS_VALIDITY_WORKING_DAYS = 3
LTV_CAPS = [  # (loan size band, max LTV %) for individual housing loans at commercial banks [RBI-CF-2025] para 111
    ("up to Rs 30 lakh", 90), ("above Rs 30 lakh and up to Rs 75 lakh", 80), ("above Rs 75 lakh", 75)]
RBI_QUOTES = {
    "2023 statement": ("The supervisory reviews undertaken by the Reserve Bank and the feedback and references from members of "
                       "public have revealed several instances of unreasonable elongation of tenor of floating rate loans by "
                       "lenders without proper consent and communication to the borrowers."),          # [RBI-SDRP-2023-08], 10 Aug 2023
    "headroom": ("REs are required to take into account the repayment capacity of borrowers to ensure that adequate headroom/ "
                 "margin is available for elongation of tenor and/ or increase in EMI"),             # [RBI-RESET-2023], 18 Aug 2023
    "grievances": ("several consumer grievances related to elongation of loan tenor and/or increase in EMI amount, without "
                   "proper communication with and/or consent of the borrowers have been received."),  # [RBI-RESET-2023]
    "camouflage": ("it is necessary to avoid unduly long elongation which sometimes may going forward camouflage the underlying "
                   "stress in a particular loan. Therefore, the extension of tenure has to be for a reasonable period."),  # [RBI-PC-2023-08]
    "age": "taking into account the payment capacity of the borrower and how long his payment capacity is lasting, the age factor.",
    "no cap": "It is left to the individual institution to define it. We will not define it.",       # [RBI-PC-2023-08]
    "negative amortisation": ("REs shall ensure that the elongation of tenor in case of floating rate loan does not result in "
                              "negative amortisation."),                                             # [RBI-RESET-2023]
    "prepay 2014": ("banks will not be permitted to charge foreclosure charges/ pre-payment penalties on all floating rate term "
                    "loans sanctioned to individual borrowers, with immediate effect."),             # [RBI-PREPAY-2014], 7 May 2014
    "prepay 2026": ("For all floating rate loans granted for purposes other than business to individuals, with or without "
                    "co-obligant(s), a bank shall not levy pre-payment charges"),                    # [RBI-RBC-2025] para 353(1)
    "MPC Dec 2026": ("The quantum and duration of the tightening cycle is unknown at this juncture and will depend on incoming "
                     "data."),                                                                         # [RBI-MPC], 4 Dec 2026
}

# ================================================================ 2. the rate cycle (RBI repo, SBI EBLR)
REPO = {  # policy repo rate % from the decision date [RBI-MPC] (date: rate). 4.00 before 4 May 2022 = 4.40 - 0.40 (COMPUTED)
    date(2022, 5, 4): 4.40, date(2023, 2, 8): 6.50,
    date(2025, 2, 7): 6.25, date(2025, 4, 9): 6.00, date(2025, 6, 6): 5.50, date(2025, 8, 6): 5.50, date(2025, 10, 1): 5.50,
    date(2025, 12, 5): 5.25,
    date(2026, 2, 6): 5.25, date(2026, 4, 8): 5.25, date(2026, 6, 5): 5.25, date(2026, 8, 5): 5.25,
    date(2026, 10, 7): 5.50, date(2026, 12, 4): 6.00,
}
REPO_BEFORE_MAY_2022 = REPO[date(2022, 5, 4)] - 0.40                     # 4.00 (COMPUTED from "by 40 basis points to 4.40")
REPO_LATEST = (date(2026, 12, 4), 6.00)
NEXT_MPC = (date(2027, 2, 3), date(2027, 2, 5))                          # [RBI-MPC] 4 Dec 2026
AIR_DATE = date(2027, 2, 8)
SBI_EBLR = {  # effective date: EBLR before CRP/BSP, % [SBI-EBLR-HIST] [SBI-EBLR-2026]
    date(2019, 10, 1): 8.05, date(2020, 1, 1): 7.80, date(2020, 4, 1): 7.05, date(2020, 7, 1): 6.65, date(2022, 6, 1): 7.05,
    date(2022, 6, 15): 7.55, date(2022, 8, 15): 8.05, date(2022, 10, 1): 8.55, date(2022, 12, 15): 8.90, date(2023, 2, 15): 9.15,
    date(2025, 2, 15): 8.90, date(2025, 4, 15): 8.65, date(2025, 6, 15): 8.15, date(2025, 12, 15): 7.90,
    date(2026, 10, 15): 8.15, date(2026, 12, 15): 8.65,
}
SBI_EBR_MARGIN = 2.65                     # SBI's EBR = repo + 2.65 (COMPUTED from every READ pair below; SBI does not state it)
SBI_CARD = dict(product="Home Loan (TL)", low=8.00, high=9.30, eblr=8.65, wef=date(2026, 12, 15),
                note="rates based on CIBIL score; +0.10 for non-salaried with CIBIL below 825")     # [SBI-RATES-2026]
SBI_CARD_LOW_OCT_2026 = (date(2026, 10, 15), 8.00)                       # widget "8.00%* p.a. onwards w.e.f. 15.10.2026" [SBI-RATES-2026]
REPO_TO_SBI = [  # (repo decision, SBI EBLR effective) - how fast a repo move reached SBI's benchmark (COMPUTED days)
    (date(2023, 2, 8), date(2023, 2, 15)), (date(2025, 2, 7), date(2025, 2, 15)), (date(2025, 4, 9), date(2025, 4, 15)),
    (date(2025, 6, 6), date(2025, 6, 15)), (date(2025, 12, 5), date(2025, 12, 15)), (date(2026, 10, 7), date(2026, 10, 15)),
    (date(2026, 12, 4), date(2026, 12, 15)),
]

# ================================================================ 3. scale (dated)
BANK_HOUSING = {date(2025, 9, 19): 31_32_883, date(2026, 3, 31): 33_55_731, date(2026, 8, 31): 34_54_862,
                date(2026, 9, 30): 34_91_702}                            # Rs crore, "4.2 Housing" [RBI-BUL-T15]
BANK_HOUSING_YOY_SEP_2026 = 11.5                                         # % [RBI-BUL-T15]
BANK_CREDIT_SEP_2026 = 2_29_94_658                                       # Rs crore, 30 Sep 2026 [RBI-BUL-T15]
BANK_CREDIT_YOY_SEP_2026 = 19.4
PERSONAL_LOANS_SEP_2026 = 74_27_342
PSL_HOUSING_SEP_2026 = 10_40_143
NOV_2026_TEXT = dict(non_food_yoy=20.1, personal_yoy=15.9, housing="sustained steady double-digit expansion")  # [RBI-SIBC-2026-11]
NHB_SCB = dict(mar21_crore=15_02_945, mar21_accounts=1_06_96_540, mar25_crore=30_41_975, mar25_accounts=1_58_89_775)  # [NHB-TP-2025] T1.1
NHB_IHL = {"Mar-23": 28_26_090, "Mar-24": 32_27_936, "Mar-25": 36_07_534, "Sep-25": 37_18_404}   # Rs crore, banks + HFCs [NHB-TP-2025]
NHB_IHL_MAR25_SPLIT = dict(psb=15_91_377, pvb=12_97_730, hfc=6_72_170, rrb=46_257)
NHB_IHL_GDP = {"FY2014-15": 8.0, "FY2024-25": 11.2}                      # % [NHB-TP-2025]
NHB_SCB_SIZE_SHARE_MAR25 = {"Rs 10-25 lakh": 22.71, "Rs 25-50 lakh": 31.64, "Rs 50 lakh-1 crore": 22.53}  # % of amount [NHB-TP-2025] T1.4

# ================================================================ 4. tax (facts only, dated) [ITA-2025] [FB-2023-MEMO]
TAX = dict(
    act="Income-tax Act, 2025 (No. 30 of 2025)", assent=date(2025, 8, 21), in_force=date(2026, 4, 1),
    interest_section="section 22(1)(b), cap in 22(2)/(5) (formerly section 24(b) of the 1961 Act)",
    interest_cap_self_occupied=200_000, interest_cap_other=30_000, construction_within_years=5,
    principal_section="section 123 read with Schedule XV (formerly section 80C)", principal_cap_shared=150_000,
    new_regime_section="section 202 (formerly section 115BAC)", new_regime_default_from="FY 2023-24 (AY 2024-25)",
    new_regime_excludes="22(1)(b) interest for self-occupied homes; Chapter VIII deductions incl. section 123; set-off of "
                        "house-property loss",
)

# ================================================================ 5. the worked example (ILLUSTRATION, computed here)
P = 50 * LAKH                 # ILLUSTRATION: Rs 50 lakh borrowed (the brief's round figure)
RATE = 0.085                  # ILLUSTRATION: 8.5% a year, floating - a round rate inside SBI's 8.00%-9.30% card range (15 Dec 2026)
YEARS = 20                    # ILLUSTRATION
N = YEARS * 12
PREPAY_AMT, PREPAY_AFTER = 5 * LAKH, 60       # ILLUSTRATION: one Rs 5 lakh part-prepayment right after the 60th EMI (end of year 5)
RISE_AFTER = 12                               # ILLUSTRATION: a rate change takes effect from the 13th EMI
SHOCK_START, SHOCK_RISE = 0.0675, 0.025       # ILLUSTRATION: a 2022-style start (SBI EBLR then 6.65% + CRP) and the 2022-23 rise
                                              # (+2.50 points: repo 4.00 -> 6.50; SBI EBLR 6.65 -> 9.15)


def emi(principal, annual_rate, n_months):
    """Standard reducing-balance EMI: P * r * (1+r)^n / ((1+r)^n - 1), r = annual rate / 12."""
    r = annual_rate / 12
    return principal * r * (1 + r) ** n_months / ((1 + r) ** n_months - 1)


def months_to_repay(balance, annual_rate, payment):
    """Months (fractional: the last EMI is partial) to clear `balance` with a fixed `payment`; inf if it never clears."""
    r = annual_rate / 12
    if payment <= balance * r:
        return math.inf                       # the EMI does not even cover the interest: negative amortisation
    return -math.log(1 - balance * r / payment) / math.log(1 + r)


def schedule(principal, annual_rate, payment, start_month=1, months=None):
    """Month-by-month rows (month, interest, principal, balance after) until cleared or `months` rows."""
    rows, bal, m, r = [], principal, start_month - 1, annual_rate / 12
    while bal > 0.005 and (months is None or len(rows) < months):
        m += 1
        i = bal * r
        p = min(payment - i, bal)
        bal -= p
        rows.append((m, i, p, bal))
    return rows


def interest_total(rows):
    return sum(r[1] for r in rows)


# ---- the base loan: Rs 50 lakh, 20 years, 8.5%
E = emi(P, RATE, N)                                                      # Rs 43,391.16
BASE = schedule(P, RATE, E)
TOTAL_PAID = E * N                                                       # Rs 1.0414 crore
TOTAL_INTEREST = TOTAL_PAID - P                                          # Rs 54.14 lakh
PAID_TO_BORROWED = TOTAL_PAID / P                                        # 2.08x
FIRST_EMI_INTEREST, FIRST_EMI_PRINCIPAL = BASE[0][1], BASE[0][2]         # Rs 35,417 + Rs 7,974
FIRST_EMI_INTEREST_SHARE = FIRST_EMI_INTEREST / E                        # 81.6%
YEAR1_INTEREST = sum(r[1] for r in BASE[:12])                            # Rs 4.21 lakh
YEAR1_PRINCIPAL = sum(r[2] for r in BASE[:12])                           # Rs 99,511
YEAR1_INTEREST_SHARE = YEAR1_INTEREST / (12 * E)                         # 80.9%
CROSSOVER_MONTH = next(m for m, i, p, b in BASE if p > i)                # 143: first EMI with more principal than interest
CROSSOVER_YEAR = (CROSSOVER_MONTH - 1) // 12 + 1                         # year 12
YEARLY = [dict(year=y, interest=sum(r[1] for r in BASE[(y - 1) * 12:y * 12]),
               principal=sum(r[2] for r in BASE[(y - 1) * 12:y * 12]),
               balance_end=BASE[y * 12 - 1][3]) for y in range(1, YEARS + 1)]
PAID_AFTER = {y: E * 12 * y for y in (1, 5, 10, 15)}
OWED_AFTER = {y: BASE[y * 12 - 1][3] for y in (1, 5, 10, 15)}
HALF_REPAID_MONTH = next(m for m, i, p, b in BASE if b <= P / 2)         # month 166: half the principal repaid only in year 14

# ---- tenure and rate grid (all ILLUSTRATIONS)
GRID = {(rate, yrs): dict(emi=emi(P, rate, yrs * 12), total=emi(P, rate, yrs * 12) * yrs * 12,
                          interest=emi(P, rate, yrs * 12) * yrs * 12 - P)
        for rate in (0.08, 0.085, 0.09) for yrs in (20, 25, 30)}
EMI_PER_LAKH = E / (P / LAKH)                                            # Rs 867.82 per lakh at 8.5% / 20 years

# ---- one rate step, from the first EMI (simple "per step" view): EMI route vs tenure route
STEPS = {}
for d in (-0.005, -0.0025, 0.0025, 0.005):
    e2 = emi(P, RATE + d, N)
    n2 = months_to_repay(P, RATE + d, E)
    STEPS[d] = dict(emi=e2, emi_change=e2 - E, months=n2, months_change=n2 - N,
                    interest_emi_route=e2 * N - P, interest_tenure_route=E * n2 - P)

# ---- the 2026 cycle on the example: +0.25 / +0.50 / +0.75 (= 7 Oct + 4 Dec 2026) from the 13th EMI
BAL_12 = BASE[RISE_AFTER - 1][3]                                         # Rs 49.00 lakh owed after 12 EMIs
RISE = {}
for d in (0.0025, 0.005, 0.0075):
    rem = months_to_repay(BAL_12, RATE + d, E)                           # keep the EMI -> more months
    e_new = emi(BAL_12, RATE + d, N - RISE_AFTER)                        # keep the end date -> higher EMI
    RISE[d] = dict(keep_emi_months_total=RISE_AFTER + rem, extra_months=rem - (N - RISE_AFTER),
                   emis_total=RISE_AFTER + math.ceil(rem), extra_emis=math.ceil(rem) - (N - RISE_AFTER),
                   interest_keep_emi=RISE_AFTER * E + E * rem - P,
                   new_emi=e_new, emi_up=e_new - E, interest_keep_tenure=RISE_AFTER * E + e_new * (N - RISE_AFTER) - P)
TENURE_CREEP_COST_075 = RISE[0.0075]["interest_keep_emi"] - TOTAL_INTEREST     # +Rs 16.6 lakh of interest if the EMI is kept
EMI_RISE_COST_075 = RISE[0.0075]["interest_keep_tenure"] - TOTAL_INTEREST      # +Rs 5.3 lakh if the EMI is raised instead

# ---- the 2022-23 shock (ILLUSTRATION): 6.75% for 12 EMIs, then +2.50 points (9.25%), EMI kept
E_SHOCK = emi(P, SHOCK_START, N)                                         # Rs 38,018
SHOCK_BASE = schedule(P, SHOCK_START, E_SHOCK)
SHOCK_BASE_INTEREST = interest_total(SHOCK_BASE)                         # Rs 41.24 lakh if the rate had stayed
SHOCK_BAL_12 = SHOCK_BASE[11][3]                                         # Rs 48.78 lakh
SHOCK_RATE_AFTER = SHOCK_START + SHOCK_RISE                              # 9.25%
SHOCK_INTEREST_MONTH13 = SHOCK_BAL_12 * SHOCK_RATE_AFTER / 12            # Rs 37,598 of a Rs 38,018 EMI is interest
SHOCK_REM = months_to_repay(SHOCK_BAL_12, SHOCK_RATE_AFTER, E_SHOCK)     # 586.6 more months
SHOCK_TOTAL_MONTHS = 12 + math.ceil(SHOCK_REM)                           # 599 EMIs = 49 years 11 months
SHOCK_INTEREST_KEEP_EMI = 12 * E_SHOCK + E_SHOCK * SHOCK_REM - P         # Rs 1.78 crore
SHOCK_NEW_EMI = emi(SHOCK_BAL_12, SHOCK_RATE_AFTER, N - 12)              # Rs 45,498 to keep the 20-year end date
SHOCK_EMI_UP_PCT = SHOCK_NEW_EMI / E_SHOCK - 1                           # +19.7%
SHOCK_BREAKEVEN_RATE = E_SHOCK / SHOCK_BAL_12 * 12                       # 9.35%: above this the old EMI no longer covers interest

# ---- one part-prepayment (ILLUSTRATION): Rs 5 lakh right after the 60th EMI
BAL_60 = BASE[PREPAY_AFTER - 1][3]                                       # Rs 44.06 lakh
BAL_60_AFTER = BAL_60 - PREPAY_AMT
PP_REM = months_to_repay(BAL_60_AFTER, RATE, E)                          # keep the EMI: 143.8 more months
PP_EMIS_TOTAL = PREPAY_AFTER + math.ceil(PP_REM)                         # 204 EMIs instead of 240
PP_MONTHS_SAVED = N - PP_EMIS_TOTAL                                      # 36 EMIs = 3 years earlier
PP_INTEREST_KEEP_EMI = PREPAY_AFTER * E + PREPAY_AMT + E * PP_REM - P
PP_SAVED_KEEP_EMI = TOTAL_INTEREST - PP_INTEREST_KEEP_EMI                # Rs 10.7 lakh
PP_NEW_EMI = emi(BAL_60_AFTER, RATE, N - PREPAY_AFTER)                   # keep the end date: EMI falls to Rs 38,467
PP_INTEREST_KEEP_TENURE = PREPAY_AFTER * E + PREPAY_AMT + PP_NEW_EMI * (N - PREPAY_AFTER) - P
PP_SAVED_KEEP_TENURE = TOTAL_INTEREST - PP_INTEREST_KEEP_TENURE          # Rs 3.9 lakh

# ---- other COMPUTED facts
LTV_FOR_50L = 80                                                         # % - Rs 50 lakh is in the Rs 30-75 lakh band [RBI-CF-2025]
MIN_HOME_VALUE_50L = P / (LTV_FOR_50L / 100)                             # Rs 62.5 lakh
MIN_OWN_MONEY_50L = MIN_HOME_VALUE_50L - P                               # Rs 12.5 lakh (stamp duty and registration on top)
HOUSING_SHARE_OF_BANK_CREDIT = BANK_HOUSING[date(2026, 9, 30)] / BANK_CREDIT_SEP_2026   # ~15.2% (different returns: "about 15%")
HOUSING_SHARE_OF_PERSONAL = BANK_HOUSING[date(2026, 9, 30)] / PERSONAL_LOANS_SEP_2026  # 47%
NHB_AVG_BALANCE_MAR25 = NHB_SCB["mar25_crore"] * CRORE / NHB_SCB["mar25_accounts"]      # Rs 19.1 lakh average OUTSTANDING per account
NHB_SCB_GROWTH_X = NHB_SCB["mar25_crore"] / NHB_SCB["mar21_crore"]                      # x2.02 in four years
YEAR1_INTEREST_VS_CAP = YEAR1_INTEREST / TAX["interest_cap_self_occupied"]               # year-1 interest is 2.1x the Rs 2 lakh cap
REPO_CUTS_2025 = REPO[date(2023, 2, 8)] - REPO[date(2025, 12, 5)]                        # 1.25 points (6.50 -> 5.25, all in 2025)
REPO_HIKES_2026 = REPO[date(2026, 12, 4)] - REPO[date(2026, 8, 5)]                       # 0.75 point (5.25 -> 6.00)
REPO_RISE_2022_23 = REPO[date(2023, 2, 8)] - REPO_BEFORE_MAY_2022                        # 2.50 points
SBI_EBLR_RISE_2022_23 = SBI_EBLR[date(2023, 2, 15)] - SBI_EBLR[date(2020, 7, 1)]          # 2.50 points
DAYS_MPC_BEFORE_AIR = (AIR_DATE - NEXT_MPC[1]).days                                      # 3

# ================================================================ true-scale pictures for the designer
TRUE_SCALE = {
    "HOOK: borrowed vs repaid": dict(borrowed=P, repaid=TOTAL_PAID, interest=TOTAL_INTEREST, linear_ok=True,
        note="Two bars on one scale: Rs 50 lakh borrowed vs Rs 1.04 crore repaid (240 EMIs of Rs 43,391). The repaid bar = the "
             "same Rs 50 lakh block + a Rs 54.1 lakh interest block on top (2.08x). Label: ILLUSTRATION - Rs 50 lakh, 20 years, "
             "8.5% floating, rate unchanged for 20 years; COMPUTED."),
    "Where each EMI goes, year by year": dict(rows=[(r["year"], round(r["interest"]), round(r["principal"])) for r in YEARLY],
        crossover_month=CROSSOVER_MONTH, linear_ok=True,
        note="20 stacked bars, each the same height (12 EMIs = Rs 5.21 lakh a year): interest (top colour) shrinks, principal "
             "grows. Year 1: Rs 4.21 lakh interest vs Rs 1.00 lakh principal; year 20: Rs 0.23 lakh vs Rs 4.97 lakh. A marker "
             "at EMI 143 (year 12): the first EMI in which principal is bigger than interest. Optional ribbon: the first EMI "
             "itself, Rs 35,417 interest + Rs 7,974 principal (82% / 18%)."),
    "Paid vs still owed": dict(paid=PAID_AFTER, owed=OWED_AFTER, linear_ok=True,
        note="Two meters side by side at year 5 and year 10. Year 5: paid Rs 26.0 lakh, still owe Rs 44.1 lakh (only Rs 5.9 lakh "
             "of the loan repaid). Year 10: paid Rs 52.1 lakh - more than the whole loan - and still owe Rs 35.0 lakh. Half the "
             "principal is cleared only at EMI 166 (year 14). Same ILLUSTRATION."),
    "20 vs 25 vs 30 years": dict(grid={y: (round(GRID[(RATE, y)]["emi"]), round(GRID[(RATE, y)]["interest"])) for y in (20, 25, 30)},
        linear_ok=True,
        note="Three columns, same Rs scale. EMI: Rs 43,391 / Rs 40,261 / Rs 38,446 (30 years saves Rs 4,945 a month vs 20). "
             "Interest: Rs 54.1 lakh / Rs 70.8 lakh / Rs 88.4 lakh. Total repaid: Rs 1.04 / 1.21 / 1.38 crore. Draw the EMIs as "
             "short bars and the interest as tall bars on a shared axis so the contrast is honest."),
    "Repo and SBI's EBLR, 2022-2026": dict(repo=REPO, eblr=SBI_EBLR, linear_ok=True,
        note="Two step lines on one % axis starting at 0 (or a clearly broken axis, labelled): RBI repo 4.00 (to May 2022) -> 6.50 "
             "(8 Feb 2023) -> 6.25 / 6.00 / 5.50 / 5.25 (2025) -> 5.50 (7 Oct 2026) -> 6.00 (4 Dec 2026); SBI's EBLR always 2.65 "
             "points above, moving 6-11 days later (e.g. 4 Dec -> 15 Dec 2026). SBI's card range 8.00%-9.30% (15 Dec 2026) as a "
             "band at the right edge. Dates on every step."),
    "Rate up 0.75: two ways to pay": dict(rise=RISE[0.0075], linear_ok=True,
        note="Same loan, rate 8.5% -> 9.25% from EMI 13 (the size of the two 2026 hikes; ILLUSTRATION). Left: keep the EMI -> 39 "
             "more EMIs (279 instead of 240, last one partial; 3 years 3 months longer), interest Rs 70.7 lakh (+Rs 16.6 lakh). "
             "Right: raise the EMI by Rs 2,321 to Rs 45,712 -> same end date, interest Rs 59.4 lakh (+Rs 5.3 lakh). Calendar strip "
             "for the left, a taller EMI bar for the right."),
    "Tenure creep, 2022-23 scale": dict(months=SHOCK_TOTAL_MONTHS, interest=SHOCK_INTEREST_KEEP_EMI, linear_ok=True,
        note="A timeline bar: a 20-year loan at 6.75% (EMI Rs 38,018) whose rate rises 2.5 points after one year (the 2022-23 "
             "rise in the repo and in SBI's EBLR), EMI unchanged -> it stretches to 599 EMIs, about 50 years, and interest goes "
             "from Rs 41.2 lakh to about Rs 1.78 crore. Keeping the end date instead needs Rs 45,498 a month (+20%). At 9.35% the "
             "old EMI would not even cover the interest (negative amortisation - which the RBI's 2023 rules forbid). "
             "ILLUSTRATION, arithmetic only: lenders cap tenures by policy and age; the RBI left the cap to each bank's board."),
    "One Rs 5 lakh prepayment": dict(saved_keep_emi=PP_SAVED_KEEP_EMI, saved_keep_tenure=PP_SAVED_KEEP_TENURE, linear_ok=True,
        note="After EMI 60 (balance Rs 44.1 lakh) pay Rs 5 lakh extra (ILLUSTRATION). Keep the EMI: the loan ends after 204 EMIs, "
             "3 years earlier, saving about Rs 10.7 lakh of interest. Keep the end date: the EMI falls by Rs 4,924 to Rs 38,467, "
             "saving about Rs 3.9 lakh. Two balance curves over the 20-year timeline vs the original. No pre-payment charge on a "
             "floating-rate home loan to an individual (RBI rules since 2012/2014; Directions for loans from 1 Jan 2026)."),
    "Housing loans in India's bank credit": dict(housing=BANK_HOUSING[date(2026, 9, 30)], total=BANK_CREDIT_SEP_2026,
        share=HOUSING_SHARE_OF_BANK_CREDIT, linear_ok=True,
        note="A square of 100 cells = all bank credit, Rs 229.9 lakh crore (30 Sep 2026); about 15 cells = housing loans, Rs 34.92 "
             "lakh crore (+11.5% in a year vs +19.4% for all bank credit - housing growing slower than credit overall). Source: "
             "RBI Bulletin, 25 Nov 2026; the two figures come from different RBI returns, so say 'about 15%'."),
    "The down payment (RBI's LTV cap)": dict(home=MIN_HOME_VALUE_50L, loan=P, own=MIN_OWN_MONEY_50L, linear_ok=True,
        note="A Rs 62.5 lakh home = Rs 50 lakh loan (80%, the RBI cap for loans of Rs 30-75 lakh) + at least Rs 12.5 lakh of the "
             "buyer's own money; stamp duty and registration come on top and cannot be counted in the home's cost (RBI). COMPUTED."),
}

# ================================================================ asserts: sources agree with each other
assert EBLR_RULE["effective"] > EBLR_RULE["dated"] and EBLR_RULE["reset_max_months"] == 3
assert RESET_RULE["announced"] < RESET_RULE["circular"] < RESET_RULE["deadline"] < RESET_RULE["in_bank_directions_from"]
assert RESET_RULE["fixed_switch_changed"] == date(2025, 10, 1)                       # [RBI-IRA-AMEND-2025] in force 1 Oct 2025
assert [d for d, *_ in PREPAY_RULE] == sorted(d for d, *_ in PREPAY_RULE)
assert REPO_BEFORE_MAY_2022 == 4.00 and REPO_RISE_2022_23 == 2.50 == SBI_EBLR_RISE_2022_23   # repo and SBI EBLR both +2.50
for _repo_day, _sbi_day in REPO_TO_SBI:                                                  # SBI's EBLR = repo + 2.65 at every READ change
    _repo_now = REPO[max(d for d in REPO if d <= _repo_day)]
    assert abs(SBI_EBLR[_sbi_day] - _repo_now - SBI_EBR_MARGIN) < 1e-9, (_repo_day, _sbi_day)
    assert 6 <= (_sbi_day - _repo_day).days <= 11                                         # "6-11 days later"
assert abs(SBI_EBLR[date(2020, 7, 1)] - REPO_BEFORE_MAY_2022 - SBI_EBR_MARGIN) < 1e-9          # 6.65 = 4.00 + 2.65
assert abs(SBI_EBLR[date(2022, 6, 1)] - REPO[date(2022, 5, 4)] - SBI_EBR_MARGIN) < 1e-9          # 7.05 = 4.40 + 2.65
assert SBI_CARD["eblr"] == SBI_EBLR[date(2026, 12, 15)] == REPO_LATEST[1] + SBI_EBR_MARGIN       # "Prevailing EBLR=8.65%"
assert SBI_CARD["low"] < RATE * 100 < SBI_CARD["high"]                                           # 8.5% sits inside SBI's card range
assert REPO_CUTS_2025 == 1.25 and REPO_HIKES_2026 == 0.75
assert REPO[date(2026, 10, 7)] - REPO[date(2026, 8, 5)] == 0.25 and REPO[date(2026, 12, 4)] - REPO[date(2026, 10, 7)] == 0.50
assert NEXT_MPC[1] < AIR_DATE and DAYS_MPC_BEFORE_AIR == 3 and NEXT_MPC[1].weekday() == 4        # Fri 5 Feb 2027, 3 days before airing
assert AIR_DATE.weekday() == 0                                                                    # Monday 8 Feb 2027
assert round((BANK_HOUSING[date(2026, 9, 30)] / BANK_HOUSING[date(2025, 9, 19)] - 1) * 100, 1) == BANK_HOUSING_YOY_SEP_2026
assert round((BANK_HOUSING[date(2026, 9, 30)] / BANK_HOUSING[date(2026, 3, 31)] - 1) * 100, 1) == 4.1   # FY so far, as printed
assert sum(NHB_IHL_MAR25_SPLIT.values()) == NHB_IHL["Mar-25"]                                     # NHB graph adds up
assert round(NHB_SCB_GROWTH_X, 2) == 2.02                                                         # "have doubled"
assert TAX["in_force"] == date(2026, 4, 1) and TAX["interest_cap_self_occupied"] == 200_000 and TAX["principal_cap_shared"] == 150_000
assert LTV_CAPS[1][1] == LTV_FOR_50L                                                              # Rs 50 lakh -> the 80% band

# ================================================================ asserts: what a narrator may say (fixes the rounding)
assert abs(emi(1 * LAKH, 0.085, 240) * 50 - E) < 1e-6                                     # EMI scales with the loan
assert len(BASE) == N and abs(interest_total(BASE) - TOTAL_INTEREST) < 0.01              # schedule matches the formula
assert round(E) == 43_391                                                                 # "an EMI of Rs 43,391"
assert round(TOTAL_PAID / CRORE, 2) == 1.04 and TOTAL_PAID > 1 * CRORE                    # "about Rs 1.04 crore" / "more than Rs 1 crore"
assert round(TOTAL_INTEREST / LAKH, 1) == 54.1 and TOTAL_INTEREST > P                     # "Rs 54.1 lakh of interest - more than the loan"
assert round(PAID_TO_BORROWED, 2) == 2.08                                                 # "about 2.1 times"
assert round(FIRST_EMI_INTEREST) == 35_417 and round(FIRST_EMI_PRINCIPAL) == 7_974        # first EMI split
assert round(FIRST_EMI_INTEREST_SHARE * 100) == 82                                        # "about 82% of the first EMI is interest"
assert round(YEAR1_INTEREST / LAKH, 2) == 4.21 and round(YEAR1_PRINCIPAL) == 99_511      # year 1: Rs 4.21 lakh vs about Rs 1 lakh
assert round(YEAR1_INTEREST_SHARE * 100) == 81                                            # "about 4 rupees in 5 of year one"
assert all(BASE[k][1] / E > 0.80 for k in range(12)) and BASE[12][1] / E < 0.80              # "over 80%" holds for the first 12 EMIs only
assert CROSSOVER_MONTH == 143 and CROSSOVER_YEAR == 12                                    # "EMI 143, in year 12"
assert BASE[CROSSOVER_MONTH - 2][2] < BASE[CROSSOVER_MONTH - 2][1]                        # EMI 142 is still interest-heavier
assert round(PAID_AFTER[5] / LAKH, 1) == 26.0 and round(OWED_AFTER[5] / LAKH, 1) == 44.1  # year 5
assert round((P - OWED_AFTER[5]) / LAKH, 1) == 5.9                                        # only Rs 5.9 lakh repaid in 5 years
assert round(PAID_AFTER[10] / LAKH, 1) == 52.1 and round(OWED_AFTER[10] / LAKH, 1) == 35.0 and PAID_AFTER[10] > P   # year 10
assert HALF_REPAID_MONTH == 166 and (HALF_REPAID_MONTH - 1) // 12 + 1 == 14              # half the loan cleared in year 14
assert round(YEARLY[0]["interest"]) == 421_182 and round(YEARLY[-1]["interest"]) == 23_202
assert round(EMI_PER_LAKH, 2) == 867.82
assert [round(GRID[(RATE, y)]["emi"]) for y in (20, 25, 30)] == [43_391, 40_261, 38_446]
assert [round(GRID[(RATE, y)]["interest"] / LAKH, 1) for y in (20, 25, 30)] == [54.1, 70.8, 88.4]
assert [round(GRID[(RATE, y)]["total"] / CRORE, 2) for y in (20, 25, 30)] == [1.04, 1.21, 1.38]
assert round(GRID[(RATE, 20)]["emi"] - GRID[(RATE, 30)]["emi"]) == 4_945                 # 30 years: Rs 4,945 a month less
assert round((GRID[(RATE, 30)]["interest"] - GRID[(RATE, 20)]["interest"]) / LAKH, 1) == 34.3   # ... for Rs 34.3 lakh more interest
assert [round(GRID[(r, 20)]["emi"]) for r in (0.08, 0.09)] == [41_822, 44_986]           # one half-point step down / up
assert [round(GRID[(r, 20)]["interest"] / LAKH, 1) for r in (0.08, 0.09)] == [50.4, 58.0]
assert round(GRID[(0.08, 20)]["total"] / CRORE, 2) == 1.00 and GRID[(0.08, 20)]["total"] > 1 * CRORE   # even at 8%: just over Rs 1 crore
assert round(STEPS[0.0025]["emi_change"]) == 794 and round(STEPS[0.005]["emi_change"]) == 1_595   # per step, from EMI 1
assert round(STEPS[-0.0025]["emi_change"]) == -788 and round(STEPS[-0.005]["emi_change"]) == -1_569
assert round(STEPS[0.0025]["months_change"], 1) == 12.4 and round(STEPS[0.005]["months_change"], 1) == 27.2   # "about 1 year / over 2 years"
assert round(STEPS[-0.005]["months_change"], 1) == -20.0
assert round(BAL_12 / LAKH, 2) == 49.00
assert RISE[0.0025]["extra_emis"] == 11 and RISE[0.005]["extra_emis"] == 24 and RISE[0.0075]["extra_emis"] == 39
assert round(RISE[0.0025]["emi_up"]) == 768 and round(RISE[0.005]["emi_up"]) == 1_541 and round(RISE[0.0075]["emi_up"]) == 2_321
assert round(RISE[0.0075]["new_emi"]) == 45_712 and RISE[0.0075]["emis_total"] == 279
assert round(RISE[0.0075]["interest_keep_emi"] / LAKH, 1) == 70.7 and round(RISE[0.0075]["interest_keep_tenure"] / LAKH, 1) == 59.4
assert round(TENURE_CREEP_COST_075 / LAKH, 1) == 16.6 and round(EMI_RISE_COST_075 / LAKH, 1) == 5.3
assert TENURE_CREEP_COST_075 > 3 * EMI_RISE_COST_075                                       # keeping the EMI costs over 3x more interest
assert round(E_SHOCK) == 38_018 and round(SHOCK_BAL_12 / LAKH, 2) == 48.78
assert round(SHOCK_INTEREST_MONTH13) == 37_598                                             # Rs 37,598 of the Rs 38,018 EMI is interest
assert SHOCK_TOTAL_MONTHS == 599 and divmod(SHOCK_TOTAL_MONTHS, 12) == (49, 11)            # "about 50 years" (49 years 11 months)
assert round(SHOCK_INTEREST_KEEP_EMI / CRORE, 2) == 1.78 and round(SHOCK_BASE_INTEREST / LAKH, 1) == 41.2
assert round(SHOCK_NEW_EMI) == 45_498 and round(SHOCK_EMI_UP_PCT * 100) == 20             # or +Rs 7,480 a month (+20%)
assert round(SHOCK_NEW_EMI - E_SHOCK) == 7_480
assert round(SHOCK_BREAKEVEN_RATE * 100, 2) == 9.35 and months_to_repay(SHOCK_BAL_12, 0.094, E_SHOCK) == math.inf
assert round(BAL_60 / LAKH, 2) == 44.06
assert PP_EMIS_TOTAL == 204 and PP_MONTHS_SAVED == 36                                      # "3 years earlier"
assert round(PP_SAVED_KEEP_EMI / LAKH, 1) == 10.7                                          # "saves about Rs 10.7 lakh"
assert round(PP_NEW_EMI) == 38_467 and round(E - PP_NEW_EMI) == 4_924
assert round(PP_SAVED_KEEP_TENURE / LAKH, 1) == 3.9                                        # "about Rs 3.9 lakh"
assert PP_SAVED_KEEP_EMI > 2.5 * PP_SAVED_KEEP_TENURE
assert MIN_HOME_VALUE_50L == 62.5 * LAKH and MIN_OWN_MONEY_50L == 12.5 * LAKH
assert round(HOUSING_SHARE_OF_BANK_CREDIT * 100, 1) == 15.2 and round(HOUSING_SHARE_OF_PERSONAL * 100) == 47
assert round(BANK_HOUSING[date(2026, 9, 30)] * CRORE / LAKH_CRORE, 2) == 34.92             # "Rs 34.92 lakh crore"
assert round(BANK_CREDIT_SEP_2026 * CRORE / LAKH_CRORE, 1) == 229.9
assert round(NHB_AVG_BALANCE_MAR25 / LAKH, 1) == 19.1                                      # average balance, NOT ticket size
assert round(NHB_SCB["mar25_accounts"] / CRORE, 2) == 1.59                                   # "about 1.6 crore bank home-loan accounts"
assert round(NHB_IHL["Sep-25"] * CRORE / LAKH_CRORE, 2) == 37.18
assert round(YEAR1_INTEREST_VS_CAP, 1) == 2.1                                              # year-1 interest about twice the cap
assert YEAR1_PRINCIPAL < TAX["principal_cap_shared"]

# ================================================================ title (<= 60 chars, the searchable phrase first)
TITLE_IDEA = "Home Loan EMI Explained: Why ₹50 Lakh Costs ₹1.04 Crore"     # true for the labelled example: 240 x Rs 43,391
TITLE_ALTERNATES = [
    "Home Loan EMI: Paid ₹52 Lakh, Still Owe ₹35 Lakh. Why?",     # year 10 of the same example - the strongest curiosity gap
    "How Home Loans Work: ₹50 Lakh Borrowed, ₹1.04 Crore Repaid",
    "Home Loan Interest: Why Early EMIs Are Over 80% Interest",   # each of the first 12 EMIs is over 80% interest (EMI 1: 82%)
]
assert all(len(t) <= 60 for t in [TITLE_IDEA] + TITLE_ALTERNATES), [len(t) for t in [TITLE_IDEA] + TITLE_ALTERNATES]
assert all(t.startswith(("Home Loan EMI", "Home Loan Interest", "How Home Loans Work")) for t in [TITLE_IDEA] + TITLE_ALTERNATES)
assert TITLE_IDEA != "One Extra Mortgage Payment a Year: $143K Saved?"                    # differs from the Short (117)
# The brief's working title said "Nearly ₹1 Crore": FALSE for any rate in SBI's card range - the example costs MORE than Rs 1 crore.

TIME_SENSITIVE = {
    "repo rate": "6.00% from 4 Dec 2026 (RBI MPC). The MPC meets 3-5 Feb 2027 and announces on Fri 5 Feb 2027, three days before "
                 "airing (Mon 8 Feb). Say 'as of December 2026' on screen and in the description. On build day after 5 Feb, read "
                 "the Feb 2027 resolution: if the rate changed, update the repo AND the date together, or keep December 2026 "
                 "and add nothing. The 2025-2026 path itself does not change.",
    "SBI EBLR and card rates": "EBLR 8.65% (15 Dec 2026) and Home Loan (TL) 8.00%-9.30% (w.e.f. 15 Dec 2026). SBI moved its EBLR 6-11 "
                               "days after each repo change - after a 5 Feb decision, that would be around mid-February, after "
                               "airing - but card rates can change at any time. Keep 'SBI, 15 Dec 2026' next to every SBI figure.",
    "the illustration": "8.5% is an ILLUSTRATION chosen inside the 15 Dec 2026 card range. Its arithmetic never goes out of date; "
                        "only the sentence linking it to 'today's' rates is dated.",
    "bank housing credit": "Rs 34.92 lakh crore is 30 Sep 2026 (RBI Bulletin, 25 Nov 2026). Newer months exist (Oct, Nov 2026) but "
                           "their amounts sit in RBI xlsx files that refused automated reading today. Keep 'September 2026'.",
    "tax": "Income-tax Act, 2025 in force from 1 Apr 2026 (as amended by the Finance Act, 2026). The Union Budget for 2027-28 is "
           "customarily presented on 1 Feb (date not confirmed here): it could PROPOSE changes to sections 22, 123 or 202 for "
           "the tax year from 1 Apr 2027. Check the Finance Bill 2027 on build day; say 'for the tax year 2026-27' on screen.",
    "RBI directions": "The consolidated Directions are living documents ('updated as on 1 Oct 2026'): paragraph numbers can change; "
                      "the substance quoted here is dated.",
}

LEFT_OUT = """
MYTHS AND WRONG FRAMINGS (say the opposite, with the source):
- "Rs 50 lakh costs nearly Rs 1 crore" (the brief's working title): at 8.5% over 20 years it costs about Rs 1.04 crore - MORE than
  Rs 1 crore; even at 8% it is just over Rs 1 crore (COMPUTED). Use "more than Rs 1 crore" / "Rs 1.04 crore".
- "Your bank must let you switch to a fixed rate at reset": TRUE from 1 Jan 2024 to 30 Sep 2025; since 1 Oct 2025 the RBI wording is
  "may, at its option, provide a choice" - it is the lender's option. Say "where the lender offers it".
- "The RBI caps how long a bank may stretch your tenure / bans extensions past retirement": FALSE. The RBI said "We will not define
  it" (10 Aug 2023); boards decide; what IS banned is negative amortisation, and the borrower must be told and given choices.
- "The EBLR rule covers every home loan": it covers floating-rate retail loans of COMMERCIAL BANKS (new loans from 1 Oct 2019; older
  MCLR/base-rate loans continue till repayment or renewal). HFC and NBFC loans use the lender's own benchmark; the reset and
  pre-payment rules DO cover HFCs/NBFCs.
- "A repo cut lowers every EMI the next day": the bank's benchmark moves (SBI: 6-11 days later), and an individual loan resets on
  its contract's reset dates - "at least once in three months" under the external benchmark. Do not promise a date.
- "Prepayment is always free": free on FLOATING-rate loans to individuals for non-business purposes. Fixed-rate loans: "as per the
  approved policy of the bank" (RBI). Never say "free" without "floating-rate".
OUT FOR LACK OF A PRIMARY SOURCE (or noise):
- Any bank's or HFC's maximum tenure or age limit (e.g. "30 years / age 70" for public-sector banks - SECOND), and the "over 50 years"
  tenures in a 2023 Mint headline (SECOND): the film shows the COMPUTED ILLUSTRATION instead, labelled.
- EMI-to-income ratios (FOIR) of any bank: none read today. The only documented guidance used is the RBI's: lenders must leave
  "adequate headroom/ margin" for a higher EMI or longer tenure at sanction (18 Aug 2023).
- An average home-loan TICKET size: not published in the sources read. NHB/RBI data give Rs 19.1 lakh as the average OUTSTANDING
  balance per bank housing account (Mar 2025, COMPUTED) - an average balance, not a loan size; use only with that label, or not at all.
- RBI's housing-specific WALR (sector-wise lending rate) and the Oct-Nov 2026 housing amounts: xlsx refused. Not used.
- HDFC Bank / ICICI Bank / other lenders' rates: not read (page refused). One bank's dated card is enough; it is data, not a
  recommendation. No "best home loan rates" list.
- Tax savings in rupees for the example (depend on regime, slab, co-ownership, property status): out. The film may say only that
  the example's year-one interest (Rs 4.21 lakh) is about twice the Rs 2 lakh cap on self-occupied homes in the old regime, and that
  the default new regime allows neither. No regime comparison, no "which is better".
- Pradhan Mantri Awas Yojana / interest subsidies, home-loan insurance bundling, balance-transfer offers, processing-fee waivers,
  "top-up" loans, Maxgain/overdraft products: product-level; out (SBI's other card lines are recorded above only as data).
- Property prices, housing indices, real-estate forecasts, "is now a good time to buy", rent-vs-buy maths (L026): out.
- Repo forecasts for Feb 2027 and beyond, economists' expectations: out ("will depend on incoming data", RBI).
- Politics: governors, ministers and MPC members by name; the Budget speaker; credit or blame for rates or inflation - OUT. Say "the
  RBI" and "the government" with dates. The El Nino / conflict context of the 2026 hikes appears only as the RBI described it
  (inflation above 6% in October 2026), if at all.
"""

CARE = """
NO ADVICE FOR ANY PERSON. The film explains how the EMI works and what changes the cost; it never tells the viewer what to do.
  Never as instructions: "prepay", "choose fixed", "choose floating", "pick a shorter tenure", "pick this regime", "switch banks".
  Instead, habits and questions to ask: "ask what happens to your EMI and tenure when rates move"; "read the Key Facts Statement -
  it shows the APR, the total interest and the full schedule (required since 1 Oct 2024)"; "the quarterly statement must show EMIs
  left"; "ask whether the lender offers a fixed-rate switch and at what charge"; "ask how a part-prepayment will be applied - lower
  EMI or shorter tenure". On screen through the money sections: "For education only. Not financial advice."
NO LENDER RECOMMENDED OR NAMED AS BETTER OR WORSE. SBI (State Bank of India) is named only as the source of dated published rates
  ("SBI's card rates, 15 Dec 2026") - never "cheapest", never a logo or branch photo, no comparison table of banks.
ILLUSTRATION AND COMPUTED LABELS. Every loan figure says ILLUSTRATION on screen with its assumptions: "Rs 50 lakh, 20 years, 8.5%
  floating, rate unchanged unless stated; principal and interest only - no fees, insurance or taxes". Every derived number says
  COMPUTED. The 2022-23 tenure-creep case says "ILLUSTRATION - arithmetic only; lenders cap tenure by policy". Never imply the
  numbers are anyone's real loan.
EVERY "TODAY" FIGURE DATED: repo 6.00% "as of December 2026 (RBI, 4 Dec 2026)"; SBI "15 Dec 2026"; bank housing credit "30 Sep
  2026"; tax "Income-tax Act, 2025, in force 1 Apr 2026". The next MPC decision (5 Feb 2027) lands before airing - see TIME_SENSITIVE.
RULES WITH THEIR DATES AND THEIR LIMITS. EBLR: banks, new floating-rate retail loans from 1 Oct 2019, reset at least every three
  months. Reset rules: 18 Aug 2023, for all loans by 31 Dec 2023; fixed-rate switch at the lender's option since 1 Oct 2025.
  Pre-payment: floating-rate loans to individuals (non-business) - banks since 5 Jun 2012 (home loans) / 7 May 2014 (all such loans);
  the 2 Jul 2025 Directions cover loans sanctioned or renewed from 1 Jan 2026 at banks, co-op banks, NBFCs/HFCs.
QUOTES EXACT, attributed and dated ("the RBI, 10 Aug 2023"), or paraphrased and marked. RBI officials are not named.
TAX: name the sections the way the law now does - "section 22 of the Income-tax Act, 2025 (formerly section 24(b))" and "section 123
  with Schedule XV (formerly 80C)"; the new regime is "section 202, the default regime (formerly 115BAC; default since FY 2023-24)".
  Limits: Rs 2 lakh a year on home-loan interest for self-occupied homes (Rs 30,000 if the conditions are not met); principal repayment
  counts within the shared Rs 1.5 lakh of section 123; the default new regime allows neither for a self-occupied home. Facts only.
NO FEAR-MONGERING, NO HYPE. Long loans are not "a scam" and floating rates also FALL (2025: -1.25 points). The trap is not knowing
  which way the bank absorbs a change. No red sirens on rate hikes; no "banks are cheating you" - the RBI's own words are enough.
NO POLITICS. No minister, governor, MPC member or party; no credit or blame for rates, inflation or housing.
PEOPLE IN PHOTOS: no identifiable private person as the subject (construction workers only small/backs or not at all); no bank
  logos as artwork; no developer branding (the Commons "Trident Apartments" file names a developer - not used).
VOICE: "E-M-I", "E-B-L-R", "repo", "lakh", "crore"; numbers as words in `spoken` ("forty-three thousand three hundred ninety-one",
  "one point zero four crore", "eight point five percent"); "eight point five" not "eight and a half" (matches the screen).
"""

STORY = """
Hook + six chapters, ~1,300-1,600 words, facts only from this file. Spine: an EMI looks like a fixed price, but it is a slow race
between interest and principal that the borrower is losing for the first twelve years - and when rates move, the bank can change
either the size of that race (EMI) or its length (tenure). Knowing which, and what the rules let you ask for, is the whole game.

HOOK (<= 45 s). Frame 0, true scale: two bars, Rs 50 lakh BORROWED and Rs 1.04 crore REPAID (ILLUSTRATION: 20 years at 8.5%).
Question in huge type: WHERE DOES THE OTHER RS 54 LAKH GO? Then the twist: after ten years of EMIs - Rs 52 lakh paid, more than the
whole loan - you still owe Rs 35 lakh. Promise: how an EMI is really built, what the RBI's rules say when rates rise, and the one
choice that quietly costs the most.
OPEN LOOP A: "Why do ten years of payments clear barely a third of the loan?" (pays ch. 1)
OPEN LOOP B: "When rates rose in 2022, some loans stretched toward 50 years. How?" (pays ch. 3-4)
OPEN LOOP C: "By the end: one decision at every rate change that can cost three times more." (pays ch. 4 and 6)

1. HOW AN EMI IS BUILT - pays LOOP A. The formula in plain words (each month: interest = balance x 8.5% / 12; the rest of the EMI
   cuts the balance). EMI 1: Rs 35,417 interest, Rs 7,974 principal (82% interest). Year 1: Rs 4.21 lakh interest, about Rs 1 lakh
   principal. The stacked bars: interest shrinks, principal grows; EMI 143 (year 12) is the first where principal wins. Half the
   loan is cleared only at EMI 166 (year 14). Loop: "So why not just take 30 years and a smaller EMI?"

2. THE TENURE TRADE. Same loan: 20 / 25 / 30 years -> EMI Rs 43,391 / 40,261 / 38,446 but interest Rs 54.1 / 70.8 / 88.4 lakh.
   Rs 4,945 a month less costs Rs 34.3 lakh more. One half-point step in rate: 8% -> EMI Rs 41,822; 9% -> Rs 44,986. Context, dated:
   SBI's home-loan card range 8.00%-9.30% (15 Dec 2026). RBI's cap on borrowing: loans of Rs 30-75 lakh at most 80% of the home's
   value -> a Rs 62.5 lakh home needs at least Rs 12.5 lakh of your own, plus stamp duty. Loop: "And the rate on most of these loans
   doesn't stay put. Who moves it?"

3. WHO MOVES YOUR RATE. The RBI's repo rate; since 1 Oct 2019 banks must link new floating-rate retail loans to an external benchmark
   (most to the repo) and reset at least once in three months; the spread is set at sanction. The cycle on screen: 6.50% (2023) ->
   four cuts in 2025 (7 Feb, 9 Apr, 6 Jun, 5 Dec) to 5.25% (-1.25 points) -> 5.50% (7 Oct 2026) -> 6.00% (4 Dec 2026); SBI's EBLR 2.65 points above,
   moving 6-11 days later (8.65% from 15 Dec 2026). What one step does to the example: +0.25 -> about Rs 800 a month more OR about a
   year longer; +0.50 -> about Rs 1,600 OR over two years longer. Floating also falls: -0.50 -> Rs 1,569 less or 20 months shorter.
   Loop: "Most borrowers never choose between those two. The bank does - quietly."

4. THE TENURE-CREEP TRAP - pays LOOP B and LOOP C. 2022-23: the repo rose 2.5 points (4.00% -> 6.50%), SBI's EBLR the same 2.5.
   ILLUSTRATION: a 20-year loan at 6.75% (EMI Rs 38,018); after one year the rate is 9.25%; Rs 37,598 of each EMI is now interest; keep
   the EMI and the loan runs 599 EMIs - about 50 years - with about Rs 1.78 crore of interest instead of Rs 41.2 lakh; at 9.35% it
   would never end. The RBI, 10 Aug 2023: "several instances of unreasonable elongation of tenor ... without proper consent and
   communication"; at the press conference: avoid "unduly long elongation which sometimes may ... camouflage the underlying stress".
   The rules (18 Aug 2023, all loans by 31 Dec 2023): be told at sanction and at every increase; choose EMI, tenure or a mix;
   prepay any time; no negative amortisation; a quarterly statement with EMIs left; a fixed-rate switch - since 1 Oct 2025 only where
   the lender offers it. Today's version on the example: 2026's +0.75 -> keep the EMI = 39 more EMIs and +Rs 16.6 lakh interest;
   raise it by Rs 2,321 = same end date and +Rs 5.3 lakh. Same rate rise, three times the cost. Loop: "Can you run the race the
   other way?"

5. PREPAYMENT: THE RACE IN REVERSE. Since 2012 (home loans) and 2014 (all floating-rate loans to individuals) banks may not charge
   for prepaying (co-op banks and HFCs had their own versions); the 2 Jul 2025 Directions put banks, co-op banks, NBFCs and HFCs
   under one rule for loans sanctioned or renewed from 1 Jan 2026 - any source of money, no lock-in. Fixed-rate loans: the lender's policy. ILLUSTRATION: Rs 5 lakh after year 5 -> keep the EMI: done 3 years earlier, about
   Rs 10.7 lakh less interest; keep the end date: EMI Rs 4,924 lower, about Rs 3.9 lakh saved. (Not a recommendation: money has other
   uses - emergency fund, costlier debts - say it as a trade-off, not an instruction.) Loop: "And what does the tax law give back?"

6. TAX, SCALE, AND WHAT YOU CAN HONESTLY TAKE. Tax as dated facts: Income-tax Act, 2025 (from 1 Apr 2026) - section 22 (formerly
   24(b)): up to Rs 2 lakh a year of interest on a self-occupied home, old regime only; the example's year-1 interest is Rs 4.21 lakh;
   principal inside section 123's shared Rs 1.5 lakh (formerly 80C); the default new regime (section 202) allows neither for a
   self-occupied home. No regime advice. Scale: bank home loans Rs 34.92 lakh crore (30 Sep 2026), about 15% of all bank credit, +11.5%
   in a year. Owning vs renting is another question (link L026). USABLE (habits, not orders): (1) read the KFS - the total interest is
   printed there; (2) know your loan's benchmark, spread and reset dates; (3) when a rate changes, ask in writing whether your EMI or
   your tenure moved - and what each costs; (4) check the quarterly statement's "EMIs left"; (5) before prepaying, ask how it will be
   applied. LIMITS: illustration only; fees, insurance and taxes ignored; rates change; this is general education.
   END: pull back to the two bars - Rs 50 lakh and Rs 1.04 crore - with the three levers between them: rate, tenure, prepayment.
"""

PHOTOS = """
Freely licensed leads only (CC BY, CC BY-SA, CC0, public domain). Nothing downloaded for the film (the SBI rate-card image was viewed
in scratch only, as a SOURCE - never show it: it is SBI's material). No identifiable private person as the subject; no bank logos;
no developer branding. Openverse answered 429 all day, so new leads are Commons file pages read slowly (31 Dec 2026, READ); the
images themselves were NOT viewed - the film agent must look at each before use. tools/fetch_photo.py accepts only CC BY / CC0 /
PDM; a CC BY-SA file needs the film agent's care (credit + same licence) or a non-SA alternative. Most of this film should be drawn
(bars, timelines, curves, the EMI split).
ALREADY IN THE REPO (credited, reusable):
- assets/photos/rbi_mumbai_hq_2024.jpg - "Reserve Bank of India, Mumbai HQ in September 2024", DesiBoy101, CC BY 4.0,
  https://commons.wikimedia.org/wiki/File:Reserve_Bank_of_India,_Mumbai_HQ_in_September_2024.jpg (the RBI building; check that no
  logo/emblem dominates the crop).
- assets/photos/house_keys_on_money.jpg - "House keys on Money", Images_of_Money, CC BY 2.0,
  https://www.flickr.com/photos/59937401@N07/5856943775 (generic; the notes are US dollars - crop or avoid for an India film; L026
  used it).
- assets/photos/india_vegetable_market.jpg - shankar s., CC BY 2.0 (only if an inflation aside is needed; check faces).
- assets/photos/apartment_building_brick.jpg (Jason Pratt, CC BY 2.0) and single_family_home_brick.jpg / houses_dc_logan_circle.jpg
  are US buildings already used by 117 and L026 - do NOT use them as "Indian housing".
- assets/photos/construction_worker_welding.jpg (runneralan2004, CC BY 2.0) - a US office-building worker: not Indian housing; skip.
NEW LEADS (Wikimedia Commons file pages, READ 31 Dec 2026):
- Residential complex under construction, Kolkata:
  https://commons.wikimedia.org/wiki/File:Forum_Atmosphere_-_Residential_Complex_Under_Construction_-_Kolkata_2014-05-02_4601.JPG
  - Biswarup Ganguly, 2 May 2014, dual-licensed GFDL 1.2+ / CC BY 3.0 Unported ("You may select the license of your choice") -> use
  CC BY 3.0. Portrait orientation (preview 500 x 753). The file name carries a project name: crop/caption as "a residential complex
  under construction, Kolkata, 2014" with no brand on screen.
- Construction site near Gandipet (Hyderabad area): https://commons.wikimedia.org/wiki/File:ConstructionSite_Gandipet.jpg -
  AkhilKamuni, own work, 10 Jun 2024, CC0 1.0 (preview 960 x 960; may be small - check resolution).
- Housing unit construction: https://commons.wikimedia.org/wiki/File:Housing_unit_construction.jpg - Sindugab, own work, 10 Jun 2024,
  CC0 1.0 (check what it shows and its size).
- Residential tower, Mumbai: https://commons.wikimedia.org/wiki/File:A_skyscraper_in_Mumbai_from_railway_station.jpg - Nicolas
  Vigier, 8 Apr 2016, from Flickr (https://www.flickr.com/photos/boklm/26216979312/), CC0 1.0, "A residential skyscraper in Mumbai".
  (A luxury tower: use as "city housing" only, never as a typical home.)
- Scaffolding on a building under construction: https://commons.wikimedia.org/wiki/File:Scaffolding_for_a_building_under_construction.jpg
  - Commons user ravichandra (name shown in Telugu script), 5 Jan 2022, CC BY-SA 4.0 (check for workers' faces).
- Seen but NOT used: "Trident_Apartments_by_Namishree_Infra_Back_View.jpg" (CC BY-SA 4.0, RohithReddy1234, 22 May 2024) - the
  description promotes a named developer's project; avoid. Category "Construction in India" lists more files (not opened):
  "Women_construction_workers_from_Jhansi_and_Sagar.jpg" (people as subject - avoid), "Constructing_World.jpg", "My_homeee.jpg".
- Not found today (Commons category pages hit 429): a plain residential street / housing society in an Indian city. If needed, search
  Openverse when it answers ("housing society India", "apartment blocks Pune", "residential street Bengaluru"), CC BY/CC0 only.
DRAW, DON'T PHOTOGRAPH: borrowed-vs-repaid bars, the yearly interest/principal stack with the EMI-143 marker, paid-vs-owed meters,
  the 20/25/30 grid, repo and EBLR step lines, the keep-EMI vs raise-EMI split, the 50-year tenure bar, the two prepayment curves,
  the 100-cell bank-credit square, the LTV block (home = loan + own money). RBI documents may appear as labelled recreations
  (PaperDoc) quoting only sentences in this file (the 4 Sep 2019 reset sentence; the 10 Aug 2023 "unreasonable elongation" sentence;
  the 18 Aug 2023 choices and "negative amortisation" lines; the 7 May 2014 pre-payment sentence), listed in photos.json
  "recreations"; no RBI emblem, no letterhead scan. A KFS can be shown as a generic drawn form with the line "Total Interest Amount
  to be charged during the entire tenor of the loan" (RBI template wording) and the example's own numbers, labelled ILLUSTRATION.
DO NOT USE: bank branch or ATM photos with logos, bank ads, a real person's loan statement, the SBI rate-card image itself, AI
  images of people, stock photos implying a product or lender.
"""
# ===================================================================================================================
# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================
# ===================================================================================================================

# ======================================================================================================================
# ================================ THE FILM BLOCK (stage 1, 31 Dec 2026): everything the film shows or says ===========
# Built ONLY from the MODEL BLOCK above (no new research). Every string that carries a figure is computed and asserted
# here; chapters read them as F.NAME. Later stages add their own blocks below this one (above the "later stages" line).
# ======================================================================================================================

_DOC = " ".join(__doc__.split())          # the docstring with its line breaks closed up (quotes span lines)


def grp(n):
    """Indian digit grouping: 4339116 -> '43,39,116'; 43391 -> '43,391'"""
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


def rs(n):
    """'₹43,391' (Indian grouping)"""
    return "₹" + grp(n)


def lakh(n, d=1):
    """'₹54.1 LAKH' from rupees"""
    return f"₹{n / LAKH:.{d}f} LAKH"


def crore(n, d=2):
    """'₹1.04 CRORE' from rupees"""
    return f"₹{n / CRORE:.{d}f} CRORE"


_MON = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
_DAY = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]


def dmy(d, day=False):
    """'4 DEC 2026' (day=True: 'FRI 4 DEC 2026')"""
    s = f"{d.day} {_MON[d.month - 1]} {d.year}"
    return (_DAY[d.weekday()] + " " + s) if day else s


assert grp(4_339_116) == "43,39,116" and grp(43_391) == "43,391" and grp(5_000_000) == "50,00,000" and grp(250) == "250"
assert rs(E) == "₹43,391" and lakh(TOTAL_INTEREST) == "₹54.1 LAKH" and crore(TOTAL_PAID) == "₹1.04 CRORE"
assert dmy(REPO_LATEST[0]) == "4 DEC 2026" and dmy(NEXT_MPC[1], True) == "FRI 5 FEB 2027" and dmy(AIR_DATE, True) == "MON 8 FEB 2027"

# ---------------------------------------------------------------- honesty labels (on screen)
ILLUSTRATION = "ILLUSTRATION"
COMPUTED = "COMPUTED"
EDUCATION = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
NO_LENDER = "NO LENDER IS RECOMMENDED"
RECREATION = "RECREATION · REAL WORDS"
ASSUME = "₹50 LAKH · 20 YEARS · 8.5% FLOATING · RATE UNCHANGED UNLESS STATED · PRINCIPAL AND INTEREST ONLY"
ASSUME_A = "₹50 LAKH · 20 YEARS · 8.5% FLOATING"                 # the short form (two lines when space is short)
ASSUME_B = "RATE UNCHANGED UNLESS STATED · PRINCIPAL AND INTEREST ONLY"
ASSUME_SHOCK = "ILLUSTRATION · ARITHMETIC ONLY · LENDERS CAP TENURE BY POLICY"
NO_FEES = "NO FEES, INSURANCE OR TAXES INCLUDED"
assert ASSUME == ASSUME_A + " · " + ASSUME_B
assert P == 50 * LAKH and YEARS == 20 and RATE == 0.085

# ---------------------------------------------------------------- the dated "today" labels (THE DATE RULE)
SRC_REPO = "AS OF DEC 2026 · RBI · 4 DEC 2026"                  # repo 6.00% (next decision 5 Feb 2027, before airing)
SRC_SBI = "SBI · 15 DEC 2026"                                   # SBI EBLR 8.65%, card 8.00%-9.30%
SRC_CREDIT = "30 SEP 2026 · RBI BULLETIN"                       # bank housing credit Rs 34.92 lakh crore (Bulletin 25 Nov 2026)
SRC_TAX = "INCOME-TAX ACT, 2025 · IN FORCE 1 APR 2026 · TAX YEAR 2026-27"
SRC_MPC = "RBI MPC RESOLUTIONS"
SRC_SBI_HIST = "SBI · EBLR HISTORY"
assert REPO_LATEST == (date(2026, 12, 4), 6.00) and SBI_CARD["wef"] == date(2026, 12, 15) == max(SBI_EBLR)
assert TAX["in_force"] == date(2026, 4, 1) and max(BANK_HOUSING) == date(2026, 9, 30)
RATE_NOTE = (f"8.5%: A ROUND RATE INSIDE SBI'S HOME-LOAN CARD RANGE, {SBI_CARD['low']:.2f}%–{SBI_CARD['high']:.2f}% · " + SRC_SBI)
assert RATE_NOTE == "8.5%: A ROUND RATE INSIDE SBI'S HOME-LOAN CARD RANGE, 8.00%–9.30% · SBI · 15 DEC 2026"

# ---------------------------------------------------------------- THE UNIT: ONE TREAD = ONE EMI
TREADS = N                                                       # 240 treads = 240 EMIs = 20 flights of 12
FLIGHT = 12                                                      # one flight = one year
UNIT_TREAD = f"1 TREAD = 1 EMI = {rs(E)}"
UNIT_TREAD_SUB = f"{FLIGHT} TREADS = 1 YEAR · {TREADS} TREADS = {YEARS} YEARS"
UNIT_COLOURS = "RED-OXIDE CHIPS = INTEREST · WHITE CHIPS = THE LOAN REPAID"
assert TREADS == 240 and TREADS == FLIGHT * YEARS and UNIT_TREAD == "1 TREAD = 1 EMI = ₹43,391"
assert abs(E * TREADS - TOTAL_PAID) < 1e-6
# the rupee scale for every compared amount (borrowed vs repaid; paid vs owed): one scale through the film
SCALE_NOTE = "ONE SCALE · ₹ LAKH"

# ---------------------------------------------------------------- chapter I: the hook (lines 1-8)
HOOK_Q = ("WHY DOES ₹50 LAKH", "COST ₹1.04 CRORE?")
assert HOOK_Q[1] == f"COST {crore(TOTAL_PAID)}?"
A_BORROWED = dict(head="BORROWED", fig=lakh(P, 0))                                   # ₹50 LAKH
A_REPAID = dict(head="REPAID", fig=crore(TOTAL_PAID))                                # ₹1.04 CRORE
A_LOAN_PART = "THE LOAN"                                                             # the white part of the repaid bar
A_INT_PART = dict(head="INTEREST", fig=lakh(TOTAL_INTEREST))                         # ₹54.1 LAKH
A_TIMES = f"{PAID_TO_BORROWED:.2f}×"                                                 # 2.08×
A_EMIS = f"{TREADS} × {rs(E)}"                                                       # 240 × ₹43,391
A_GT = f"{lakh(TOTAL_INTEREST)} > {lakh(P, 0)}"                                      # ₹54.1 LAKH > ₹50 LAKH (line 6)
assert A_BORROWED["fig"] == "₹50 LAKH" and A_REPAID["fig"] == "₹1.04 CRORE" and A_INT_PART["fig"] == "₹54.1 LAKH"
assert A_TIMES == "2.08×" and A_EMIS == "240 × ₹43,391" and TOTAL_INTEREST > P
assert round(TOTAL_INTEREST / LAKH) == 54                    # voice line 5: "the other fifty-four lakh"
assert lakh(P, 0) == "₹50 LAKH" and abs(P + TOTAL_INTEREST - TOTAL_PAID) < 1e-6
# line 7-8: ten years in
B_YEARS = 10
B_PAID = PAID_AFTER[B_YEARS]                                  # Rs 52.07 lakh
B_OWED = OWED_AFTER[B_YEARS]                                  # Rs 34.96 lakh
B_REPAID = P - B_OWED                                         # Rs 15.04 lakh of the loan repaid
B_SHARE = B_REPAID / P                                        # 30.1%
B_HEAD = f"AFTER {B_YEARS} YEARS · {B_YEARS * 12} EMIs"
B_PAID_LBL, B_PAID_FIG = "PAID SO FAR", lakh(B_PAID)          # ₹52.1 LAKH
B_OWED_LBL, B_OWED_FIG = "STILL OWED", lakh(B_OWED)           # ₹35.0 LAKH
B_REPAID_LBL = f"{lakh(B_REPAID)} OF THE LOAN REPAID"         # ₹15.0 LAKH OF THE LOAN REPAID
B_SHARE_LBL = f"{B_SHARE:.0%} · UNDER A THIRD"                # 30% · UNDER A THIRD
assert round(B_PAID / LAKH) == 52 and B_PAID > P                                     # voice: "fifty-two lakh", "more than the whole loan"
assert round(B_OWED / LAKH) == 35 and B_OWED_FIG == "₹35.0 LAKH" and B_PAID_FIG == "₹52.1 LAKH"
assert B_REPAID_LBL == "₹15.0 LAKH OF THE LOAN REPAID" and B_SHARE < 1 / 3 and B_SHARE_LBL == "30% · UNDER A THIRD"
# lines 9-11: the open questions (tied files A B C; stages open a NEW file at each answer)
LOOPS = {
    "A": ("10 YEARS PAID,", "UNDER A THIRD CLEARED?", "OPENED IN I"),
    "B": ("THE STRETCH", "20 YEARS INTO 50?", "OPENED IN IV"),
    "C": ("ONE CHOICE", "OVER 3× THE COST?", "OPENED IN VI"),
}
assert TENURE_CREEP_COST_075 > 3 * EMI_RISE_COST_075 and SHOCK_TOTAL_MONTHS // 12 == 49 and B_SHARE < 1 / 3

# ---------------------------------------------------------------- chapter I: inside one EMI (lines 12-19)
MONTH_RATE = RATE / 12                                        # 0.7083% a month
C_HEAD = f"ONE EMI = {rs(E)}"
C_OWED = "STILL OWED"
C_RULE = "INTEREST = BALANCE × 8.5% ÷ 12"
C_MONTH = f"8.5% ÷ 12 = {MONTH_RATE * 100:.3f}% A MONTH"      # 0.708% A MONTH
C_FIRST = "INTEREST FIRST"
C_REST = "THE REST REPAYS THE LOAN"
C_MONTHLY_RESTS = "INTEREST AT MONTHLY RESTS · RBI DIRECTIONS 2025"
assert C_MONTH == "8.5% ÷ 12 = 0.708% A MONTH" and C_HEAD == "ONE EMI = ₹43,391"
assert "Interest shall be charged on all advances at monthly rests." in _DOC
D_EMI = [dict(n=m, owed=b + p, interest=i, principal=p, after=b) for (m, i, p, b) in BASE[:2]]
D1, D2 = D_EMI
D1_OWED, D1_INT, D1_PRIN = rs(D1["owed"]), rs(D1["interest"]), rs(D1["principal"])   # ₹50,00,000 ₹35,417 ₹7,974
D2_OWED, D2_INT, D2_PRIN = rs(D2["owed"]), rs(D2["interest"]), rs(D2["principal"])   # ₹49,92,026 ₹35,360 ₹8,031
D1_SHARE = f"{FIRST_EMI_INTEREST_SHARE:.0%} INTEREST"                                 # 82% INTEREST
assert (D1_OWED, D1_INT, D1_PRIN) == ("₹50,00,000", "₹35,417", "₹7,974") and D1_SHARE == "82% INTEREST"
assert (D2_OWED, D2_INT, D2_PRIN) == ("₹49,92,026", "₹35,360", "₹8,031")
assert abs(D1["interest"] + D1["principal"] - E) < 1e-6 and abs(D2["interest"] + D2["principal"] - E) < 1e-6
assert D2["interest"] < D1["interest"] and D2["principal"] > D1["principal"]            # line 19: "a little less"
D_EMI1, D_EMI2 = "EMI 1", "EMI 2"
D_INT_LBL, D_PRIN_LBL = "INTEREST", "OFF THE LOAN"

# ---------------------------------------------------------------- chapter I: year one, the stair (lines 20-26)
E_HEAD = "YEAR 1 · 12 EMIs"
E_INT = lakh(YEAR1_INTEREST, 2)                                # ₹4.21 LAKH
E_PRIN = rs(YEAR1_PRINCIPAL)                                   # ₹99,511
E_80 = "80% LINE"
E_ALL80 = "ALL 12 ABOVE 80% INTEREST"
assert E_INT == "₹4.21 LAKH" and E_PRIN == "₹99,511" and round(YEAR1_PRINCIPAL / LAKH) == 1     # "only about one lakh"
assert all(BASE[k][1] / E > 0.80 for k in range(12))
SHARES = [r[1] / E for r in BASE]                              # each EMI's interest share (the red-oxide part of its tread)
F_HEAD = "THE WHOLE LOAN · 240 TREADS"
F_YEAR = [f"Y{y}" for y in range(1, YEARS + 1)]
F_CROSS = f"EMI {CROSSOVER_MONTH} · YEAR {CROSSOVER_YEAR}"      # EMI 143 · YEAR 12
F_CROSS_SUB = "PRINCIPAL > INTEREST AT LAST"
F_HALF = f"EMI {HALF_REPAID_MONTH} · YEAR {(HALF_REPAID_MONTH - 1) // 12 + 1}"   # EMI 166 · YEAR 14
F_HALF_SUB = "HALF THE LOAN REPAID"
F_TEN = f"10 YEARS · {lakh(B_REPAID)} OF {lakh(P, 0)}"        # 10 YEARS · ₹15.0 LAKH OF ₹50 LAKH
F_TEN_SUB = f"{B_SHARE:.0%} OF THE LOAN · UNDER A THIRD"
F_NEXT = "NEXT: II · THE TENURE TRADE"
F_30 = "30 YEARS?"
assert F_CROSS == "EMI 143 · YEAR 12" and F_HALF == "EMI 166 · YEAR 14" and F_TEN == "10 YEARS · ₹15.0 LAKH OF ₹50 LAKH"
assert SHARES[CROSSOVER_MONTH - 1] < 0.5 < SHARES[CROSSOVER_MONTH - 2]
assert (CROSSOVER_MONTH - 1) % 12 == 10                         # EMI 143 = flight 12, tread 11
assert (HALF_REPAID_MONTH - 1) % 12 == 9                        # EMI 166 = flight 14, tread 10
ANSWER_A = ("A · ANSWERED", "INTEREST IS CHARGED ON", "WHAT IS STILL OWED")

# ---------------------------------------------------------------- the voice's figures for II-VI and the finale (asserted now;
# the voice is frozen after stage 1). Lines 27-94 say exactly these, rounded as asserted.
S2_EMIS = [round(GRID[(RATE, y)]["emi"]) for y in (20, 25, 30)]                       # 43,391 / 40,261 / 38,446
S2_INT = [round(GRID[(RATE, y)]["interest"] / LAKH, 1) for y in (20, 25, 30)]         # 54.1 / 70.8 / 88.4
S2_SAVE, S2_MORE = round(GRID[(RATE, 20)]["emi"] - GRID[(RATE, 30)]["emi"]), round((GRID[(RATE, 30)]["interest"] - GRID[(RATE, 20)]["interest"]) / LAKH, 1)
S2_TOTAL30 = round(GRID[(RATE, 30)]["total"] / CRORE, 2)
S2_8, S2_9 = round(GRID[(0.08, 20)]["emi"]), round(GRID[(0.09, 20)]["emi"])
assert S2_EMIS == [43_391, 40_261, 38_446] and S2_INT == [54.1, 70.8, 88.4] and (S2_SAVE, S2_MORE) == (4_945, 34.3)
assert S2_TOTAL30 == 1.38 and (S2_8, S2_9) == (41_822, 44_986) and GRID[(0.08, 20)]["total"] > CRORE
assert LTV_CAPS[1] == ("above Rs 30 lakh and up to Rs 75 lakh", 80) and (MIN_HOME_VALUE_50L, MIN_OWN_MONEY_50L) == (62.5 * LAKH, 12.5 * LAKH)
S3_RISE = REPO_RISE_2022_23                                                            # 2.5 points, 4.00 -> 6.50
S3_MONTHS = (date(2023, 2, 8).year - date(2022, 5, 4).year) * 12 + (2 - 5)             # May 2022 -> Feb 2023 = 9 months
assert S3_RISE == 2.5 and S3_MONTHS == 9 and SBI_EBLR_RISE_2022_23 == 2.5 and REPO_BEFORE_MAY_2022 == 4.00
assert EBLR_RULE["effective"] == date(2019, 10, 1) and EBLR_RULE["reset_max_months"] == 3
assert round(STEPS[0.0025]["emi_change"], -2) == 800 and 11.5 < STEPS[0.0025]["months_change"] < 13   # "about 800", "about a year"
assert round(STEPS[0.005]["emi_change"], -2) == 1_600 and STEPS[0.005]["months_change"] > 24          # "about 1,600", "over two years"
assert round(STEPS[-0.005]["emi_change"]) == -1_569 and round(STEPS[-0.005]["months_change"]) == -20    # "1,569 less", "20 months"
S4 = dict(emi=round(E_SHOCK), rate=SHOCK_RATE_AFTER, int13=round(SHOCK_INTEREST_MONTH13), months=SHOCK_TOTAL_MONTHS,
          interest=round(SHOCK_INTEREST_KEEP_EMI / CRORE, 2), base=round(SHOCK_BASE_INTEREST / LAKH, 1),
          breakeven=round(SHOCK_BREAKEVEN_RATE * 100, 2))
assert S4 == dict(emi=38_018, rate=SHOCK_START + 0.025, int13=37_598, months=599, interest=1.78, base=41.2, breakeven=9.35)
assert round(SHOCK_RATE_AFTER * 100, 2) == 9.25 and round(SHOCK_START * 100, 2) == 6.75
assert RESET_RULE["deadline"] == date(2023, 12, 31) and RESET_RULE["fixed_switch_changed"] == date(2025, 10, 1)
assert "several instances of unreasonable elongation of tenor" in RBI_QUOTES["2023 statement"]
assert "without proper consent and communication to the borrowers" in RBI_QUOTES["2023 statement"]
S5 = dict(bal=round(BAL_60 / LAKH, 2), emis=PP_EMIS_TOTAL, fewer=PP_MONTHS_SAVED, saved=round(PP_SAVED_KEEP_EMI / LAKH, 1),
          emi_down=round(E - PP_NEW_EMI), saved2=round(PP_SAVED_KEEP_TENURE / LAKH, 1))
assert S5 == dict(bal=44.06, emis=204, fewer=36, saved=10.7, emi_down=4_924, saved2=3.9) and PREPAY_AMT == 5 * LAKH
assert PREPAY_RULE[0][0] == date(2012, 6, 5) and PREPAY_RULE[1][0] == date(2014, 5, 7) and PREPAY_NEW_RULE_FROM == date(2026, 1, 1)
S6 = dict(cuts=REPO_CUTS_2025, hikes=REPO_HIKES_2026, repo=REPO_LATEST[1], extra=RISE[0.0075]["extra_emis"],
          more_keep=round(TENURE_CREEP_COST_075 / LAKH, 1), up=round(RISE[0.0075]["emi_up"]), more_raise=round(EMI_RISE_COST_075 / LAKH, 1),
          cap=TAX["interest_cap_self_occupied"], y1=round(YEAR1_INTEREST / LAKH, 2), cap123=TAX["principal_cap_shared"],
          credit=round(BANK_HOUSING[date(2026, 9, 30)] * CRORE / LAKH_CRORE, 2), share=round(HOUSING_SHARE_OF_BANK_CREDIT * 100))
assert S6 == dict(cuts=1.25, hikes=0.75, repo=6.00, extra=39, more_keep=16.6, up=2_321, more_raise=5.3, cap=200_000, y1=4.21,
                  cap123=150_000, credit=34.92, share=15)
assert len([d for d in REPO if d.year == 2025 and REPO[d] < REPO[max(k for k in REPO if k < d)]]) == 4   # four cuts in 2025
assert len([d for d in REPO if d.year == 2026 and REPO[d] > REPO[max(k for k in REPO if k < d)]]) == 2   # two rises in 2026
assert round(YEAR1_INTEREST_VS_CAP, 1) == 2.1 and KFS_FROM == date(2024, 10, 1)

# ---------------------------------------------------------------- the J plates (chapter numeral, title, sub) and the U boards
CHAPTERS = {
    1: ("I", "HOW AN EMI IS BUILT", "INTEREST FIRST · THEN THE LOAN"),
    2: ("II", "THE TENURE TRADE", "20 · 25 · 30 YEARS · THE RBI'S CAP"),
    3: ("III", "WHO MOVES YOUR RATE", "THE REPO · THE BENCHMARK · THE RESET"),
    4: ("IV", "THE TENURE-CREEP TRAP", "2022–23 · THE RBI'S 2023 RULES"),
    5: ("V", "PAYING EARLY", "THE RACE IN REVERSE"),
    6: ("VI", "ONE RISE, TWO PRICES", "TAX · SCALE · HABITS"),
}
PAYOFF = {   # (kicker, line, accent line): chalked on the U board as the chapter ends (drafts: a later stage may override one
             # with PAYOFF_OVERRIDE in its own block)
    1: ("CLOSED · I · HOW AN EMI IS BUILT", "INTEREST COMES OFF THE BALANCE FIRST", "EARLY EMIs ARE MOSTLY INTEREST"),
    2: ("CLOSED · II · THE TENURE TRADE", "A SMALLER EMI BUYS A LONGER LOAN", f"30 YRS: ₹{S2_MORE} LAKH MORE INTEREST"),
    3: ("CLOSED · III · WHO MOVES YOUR RATE", "THE REPO, THEN THE BENCHMARK, THEN YOUR RATE", "RESET AT LEAST EVERY 3 MONTHS"),
    4: ("CLOSED · IV · THE TENURE-CREEP TRAP", "A KEPT EMI CAN STRETCH THE LOAN", "SINCE 2023: BE TOLD, AND CHOOSE"),
    5: ("CLOSED · V · PAYING EARLY", "NO CHARGE ON FLOATING-RATE LOANS TO INDIVIDUALS", "KEEP THE EMI: 3 YEARS SOONER"),
    6: ("CLOSED · VI · ONE RISE, TWO PRICES", "KEEP THE EMI OR RAISE IT", "ASK WHICH ONE MOVED"),
}
LEGEND = ("1 TREAD = 1 EMI · RED-OXIDE = INTEREST · WHITE = THE LOAN REPAID", "ILLUSTRATION · " + ASSUME_A, EDUCATION)


# >>> STAGE-2 BLOCK BEGIN (insert_block41_s2.py)
# ======================================================================================================================
# ================================ THE STAGE-2 BLOCK (31 Dec 2026): chapters II and III, lines 27-51 =====================
# Built ONLY from the MODEL BLOCK and the FILM BLOCK above (no new research). Every on-screen string of II-III that carries
# a figure is computed here and asserted. Chapter II's figures are the ILLUSTRATION (₹50 LAKH · 8.5% unless stated) and
# COMPUTED; chapter III's rule dates come from EBLR_RULE, its rates from REPO / SBI_EBLR (dated), its one-step figures from
# STEPS (COMPUTED from EMI 1). No years in chapter II's voice; dated sources on screen.
# ======================================================================================================================


def _q(s):
    """a quoted line typed on a RECREATION card: it must stand word for word in the research docstring"""
    core = " ".join(s.replace("“", "").replace("”", "").replace("…", "").split())
    assert core in _DOC, core
    return s


def _sgn(n, unit=""):
    """'+₹794' / '−₹1,569' (U+2212) from a rupee change"""
    return ("+" if n >= 0 else "−") + "₹" + grp(abs(n)) + unit


PCT = f"{RATE * 100:.1f}%"                                                     # 8.5% (the example's rate)
LTV_LIMITS = tuple(int(v_) for v_ in __import__("re").findall(r"Rs (\d+) lakh", " ".join(b for (b, _c) in LTV_CAPS)))[1:3]
UNIT_SHORT = f"1 TREAD = 1 EMI · {FLIGHT} TREADS = 1 YEAR"                       # the unit, without the example's figure
TO_SCALE = "TREAD WIDTH = THE EMI, TO SCALE"
assert UNIT_SHORT == "1 TREAD = 1 EMI · 12 TREADS = 1 YEAR" and PCT == "8.5%" and LTV_LIMITS == (30, 75)

# ---------------------------------------------------------------- 2A (27-28): one loan, three tenures (stairs side by side)
TENURES = (20, 25, 30)
S2A_HEAD = "ONE LOAN · THREE TENURES"                                           # no figure (ghost until "Same")
S2A_NOTE = f"{ILLUSTRATION} · {lakh(P, 0)} · {PCT} · RATE UNCHANGED · {COMPUTED}"   # lit on "percent" (line 27 says both)
S2A_YEARS = [f"{y} YEARS" for y in TENURES]
S2A_EMI = [rs(GRID[(RATE, y)]["emi"]) for y in TENURES]                         # ₹43,391 / ₹40,261 / ₹38,446
S2A_COUNT = [f"{y * FLIGHT} EMIs" for y in TENURES]                             # 240 / 300 / 360 treads
TEN_EMI = {y: GRID[(RATE, y)]["emi"] for y in TENURES}
TEN_SHARES = {y: [r_[1] / TEN_EMI[y] for r_ in schedule(P, RATE, TEN_EMI[y])] for y in TENURES}   # each tread's red part
assert S2A_EMI == ["₹43,391", "₹40,261", "₹38,446"] and S2A_COUNT == ["240 EMIs", "300 EMIs", "360 EMIs"]
assert [round(TEN_EMI[y]) for y in TENURES] == S2_EMIS and all(len(TEN_SHARES[y]) == y * 12 for y in TENURES)
assert TEN_SHARES[20] == SHARES and TEN_SHARES[30][0] > TEN_SHARES[25][0] > TEN_SHARES[20][0]   # same first interest, smaller EMI
assert abs(TEN_SHARES[30][0] * TEN_EMI[30] - FIRST_EMI_INTEREST) < 1e-6                     # EMI 1's interest is ₹35,417 in all three

# ---------------------------------------------------------------- 2B (29-30): the interest as tall columns on ONE scale
S2B_HEAD = "INTEREST OVER THE WHOLE LOAN"
S2B_INT = [lakh(GRID[(RATE, y)]["interest"]) for y in TENURES]                  # ₹54.1 / ₹70.8 / ₹88.4 LAKH
S2B_NOTE = f"{ILLUSTRATION} · {lakh(P, 0)} · {PCT} · {COMPUTED}"
S2B_LESS = rs(S2_SAVE)                                                          # ₹4,945 (a month less)
S2B_LESS_SUB = "A MONTH LESS"
S2B_LESS_NOTE = "THE EMI · 30 VS 20 YEARS"
S2B_MORE = f"+₹{S2_MORE} LAKH"                                                  # +₹34.3 LAKH (interest)
S2B_MORE_SUB = "MORE INTEREST · 30 VS 20 YEARS"
assert S2B_INT == ["₹54.1 LAKH", "₹70.8 LAKH", "₹88.4 LAKH"] and S2B_LESS == "₹4,945" and S2B_MORE == "+₹34.3 LAKH"
assert round(TEN_EMI[20] - TEN_EMI[30]) == S2_SAVE and S2_MORE == round((GRID[(RATE, 30)]["interest"] - GRID[(RATE, 20)]["interest"]) / LAKH, 1)

# ---------------------------------------------------------------- 2C (31-33): the rate grid at 20 years
RATES_2C = (0.08, 0.085, 0.09)
S2C_HEAD = "20 YEARS · THREE RATES"                                             # "20 years" said in line 27
S2C_RATES = [f"{r_ * 100:g}%" for r_ in RATES_2C]                               # 8% / 8.5% / 9%
S2C_EMI = [rs(GRID[(r_, 20)]["emi"]) for r_ in RATES_2C]                        # ₹41,822 / ₹43,391 / ₹44,986
S2C_TOTAL = f"{TREADS} EMIs × {S2C_EMI[0]} = {crore(GRID[(0.08, 20)]['total'], 3)}"   # 240 EMIs × ₹41,822 = ₹1.004 CRORE
S2C_OVER = "MORE THAN ₹1 CRORE"                                                 # "just over ₹1 crore" (never "nearly")
S2C_OVER_SUB = f"AT {S2C_RATES[0]} · {COMPUTED}"
S2C_NOTE = f"{ILLUSTRATION} · {lakh(P, 0)} · 20 YEARS · {TO_SCALE}"
S2C_CARD = (f"SBI · HOME LOAN (TL) CARD RATES · {dmy(SBI_CARD['wef'])}",         # dated data (SBI only as data)
            f"{SBI_CARD['low']:.2f}%–{SBI_CARD['high']:.2f}% · ALL THREE RATES HERE ARE WITHIN IT", NO_LENDER)
assert S2C_CARD[0] == "SBI · HOME LOAN (TL) CARD RATES · 15 DEC 2026" and SBI_CARD["product"] == "Home Loan (TL)"
assert SBI_CARD["low"] <= min(RATES_2C) * 100 and max(RATES_2C) * 100 <= SBI_CARD["high"]
assert S2C_RATES == ["8%", "8.5%", "9%"] and S2C_EMI == ["₹41,822", "₹43,391", "₹44,986"] and S2C_TOTAL == "240 EMIs × ₹41,822 = ₹1.004 CRORE"
assert round(240 * round(GRID[(0.08, 20)]["emi"]) / CRORE, 3) == 1.004 and GRID[(0.08, 20)]["total"] > CRORE

# ---------------------------------------------------------------- 2D (34-35): the RBI's cap (loan-to-value), three bands as tiles
TILES = 20                                                                      # one tile = 5% of the home's value
TILE_PCT = 100 // TILES
S2D_HEAD = "THE RBI'S CAP · LOAN-TO-VALUE"
S2D_SUB = "MAX LOAN = HOME VALUE × CAP"
S2D_TILE = f"1 TILE = {TILE_PCT}% OF ITS VALUE · WHITE = THE LOAN · GREY = OWN MONEY"
_lo, _hi = LTV_LIMITS
S2D_BANDS = [(f"UP TO ₹{_lo} LAKH", ""), (f"OVER ₹{_lo} LAKH", f"AND ≤ ₹{_hi} LAKH"), (f"ABOVE ₹{_hi} LAKH", "")]   # loan size
S2D_CAPS = [f"{cap}%" for (_band, cap) in LTV_CAPS]                             # 90% / 80% / 75%
S2D_TILES = [cap // TILE_PCT for (_band, cap) in LTV_CAPS]                      # 18 / 16 / 15 white tiles
S2D_SRC = "RBI · CREDIT FACILITIES DIRECTIONS · UPDATED 1 OCT 2026"
S2D_SRC2 = "INDIVIDUAL HOUSING LOANS · COMMERCIAL BANKS"
assert S2D_CAPS == ["90%", "80%", "75%"] and S2D_TILES == [18, 16, 15] and all(c_ % TILE_PCT == 0 for (_b, c_) in LTV_CAPS)
assert [b for (b, _c) in LTV_CAPS] == ["up to Rs 30 lakh", "above Rs 30 lakh and up to Rs 75 lakh", "above Rs 75 lakh"]
assert "updated as on 1 Oct 2026" in _DOC and "Individual Housing Loans" in _DOC

# ---------------------------------------------------------------- 2E (36-37): the home behind a ₹50 lakh loan
S2E_HOME = f"HOME ≥ {lakh(MIN_HOME_VALUE_50L)}"                                 # HOME ≥ ₹62.5 LAKH
S2E_LOAN = (f"LOAN · {LTV_FOR_50L}%", lakh(P, 0))                               # ₹50 LAKH = 16 tiles
S2E_OWN = (f"OWN MONEY · {100 - LTV_FOR_50L}%", f"≥ {lakh(MIN_OWN_MONEY_50L)}")  # ≥ ₹12.5 LAKH = 4 tiles
S2E_CALC = f"{lakh(P, 0)} ÷ {LTV_FOR_50L}% = {lakh(MIN_HOME_VALUE_50L)} · {COMPUTED}"
S2E_STAMP = "STAMP DUTY + REGISTRATION"
S2E_STAMP2 = "PAID ON TOP · NOT IN THE HOME'S COST (RBI)"
S2E_PHOTO = ("PHOTO: SINDUGAB · CC0 1.0 · 2024", "HOUSING UNDER CONSTRUCTION, INDIA")
assert S2E_HOME == "HOME ≥ ₹62.5 LAKH" and S2E_LOAN[1] == "₹50 LAKH" and S2E_OWN[1] == "≥ ₹12.5 LAKH"
assert P / MIN_HOME_VALUE_50L == LTV_FOR_50L / 100 and (TILES * LTV_FOR_50L // 100, TILES - TILES * LTV_FOR_50L // 100) == (16, 4)
assert "shall not include stamp duty, registration and other documentation charges in the cost of the housing property" in _DOC

# ---------------------------------------------------------------- 2F (38): a floating tread; the hand-off
S2F_HEAD = "FLOATING RATE"
S2F_RATE = PCT
S2F_UPDOWN = "UP · OR DOWN"
S2F_NEXT = "NEXT: III · " + CHAPTERS[3][1]                                      # NEXT: III · WHO MOVES YOUR RATE
assert S2F_NEXT == "NEXT: III · WHO MOVES YOUR RATE"

# ---------------------------------------------------------------- 3A (39-40): the RBI; the external benchmark rule
S3A_HEAD = "THE RBI SETS THE REPO RATE"
S3A_PHOTO = ("PHOTO: DESIBOY101 · CC BY 4.0 · SEP 2024", "THE RBI, MUMBAI")
S3A_FROM = "FROM " + dmy(EBLR_RULE["effective"])                                # FROM 1 OCT 2019
S3A_RULE = ("THE EXTERNAL BENCHMARK RULE", "COMMERCIAL BANKS · FLOATING-RATE RETAIL LOANS",
            "(HOUSING, AUTO …) · NEW LOANS FROM THAT DATE", "RBI · CIRCULAR · " + dmy(EBLR_RULE["dated"]))
S3A_LIMITS = ("OLDER MCLR / BASE-RATE LOANS: TILL REPAID OR RENEWED",
              "HFCs AND NBFCs USE THEIR OWN BENCHMARKS")
assert S3A_FROM == "FROM 1 OCT 2019" and S3A_RULE[3] == "RBI · CIRCULAR · 4 SEP 2019"
assert "floating rate personal or retail loans (housing, auto, etc.)" in _DOC and '"shall continue till repayment or renewal"' in _DOC
assert "HFCs/NBFCs are not under the EBLR rule" in _DOC

# ---------------------------------------------------------------- 3B (41-43): the benchmarks; your rate; the reset
S3B_HEAD = "THE RULE'S BENCHMARKS"
S3B_BENCH = ("REPO RATE · RBI", "3-MONTH T-BILL YIELD · FBIL", "6-MONTH T-BILL YIELD · FBIL", "ANY OTHER FBIL BENCHMARK")
S3B_FORMULA = "YOUR RATE = BENCHMARK + SPREAD"
S3B_PARTS = ("BENCHMARK", "SPREAD", "YOUR RATE")
S3B_SPREAD = "SPREAD: SET AT SANCTION · RBI RULES LIMIT CHANGES"
S3B_CARD_HEAD = "RBI · CIRCULAR · " + dmy(EBLR_RULE["dated"])
S3B_CARD = [_q(s) for s in ("The interest rate under", "external benchmark shall", "be reset at least once", "in three months.")]
S3B_RING = f"RESET: {EBLR_RULE['reset_max_months']} MONTHS AT MOST"
assert " ".join(S3B_CARD) == EBLR_RULE["reset_quote"] and S3B_RING == "RESET: 3 MONTHS AT MOST"
assert len(EBLR_RULE["benchmarks"]) == len(S3B_BENCH) == 4 and "3-month" in EBLR_RULE["benchmarks"][1]
assert "Banks are free to decide the spread over the external benchmark" in _DOC

# ---------------------------------------------------------------- 3C (44-46): the step lines (from 0): repo and SBI's EBLR
REPO_A, REPO_B = REPO_BEFORE_MAY_2022, REPO[date(2023, 2, 8)]                   # 4.00 (COMPUTED) -> 6.50
D_REPO_A, D_REPO_B = date(2022, 5, 4), date(2023, 2, 8)
EBLR_2022 = [(date(2020, 7, 1), SBI_EBLR[date(2020, 7, 1)])] + sorted((d_, v_) for d_, v_ in SBI_EBLR.items()
                                                                     if date(2022, 1, 1) <= d_ <= date(2023, 2, 15))
CHART_3C = (date(2022, 3, 1), date(2023, 3, 31))                                # the chart's time axis
S3C_HEAD = "THE REPO AND SBI'S EBLR, 2022–23"
S3C_AXIS = "% A YEAR · FROM 0"
S3C_REPO_A = (f"REPO {REPO_A:.2f}%", "BEFORE " + dmy(D_REPO_A))                 # REPO 4.00% · BEFORE 4 MAY 2022
S3C_REPO_B = (f"REPO {REPO_B:.2f}%", "FROM " + dmy(D_REPO_B))                   # REPO 6.50% · FROM 8 FEB 2023
S3C_RISE = f"+{S3_RISE} POINTS"                                                  # +2.5 POINTS
S3C_MONTHS = f"{S3_MONTHS} MONTHS"                                               # 9 MONTHS
S3C_EBLR_A = (f"SBI'S EBLR {EBLR_2022[0][1]:.2f}%", "SINCE " + dmy(EBLR_2022[0][0]))   # 6.65% since 1 Jul 2020
S3C_EBLR_1 = dmy(EBLR_2022[1][0])                                               # 1 JUN 2022 (its first rise)
S3C_EBLR_B = f"{EBLR_2022[-1][1]:.2f}% · " + dmy(EBLR_2022[-1][0])              # 9.15% · 15 FEB 2023
S3C_EBLR_RISE = f"+{SBI_EBLR_RISE_2022_23}"                                      # +2.5
S3C_GAP = f"{SBI_EBR_MARGIN:.2f} ABOVE THE REPO · {COMPUTED}"                    # 2.65 ABOVE THE REPO · COMPUTED
S3C_SRC = (SRC_MPC, SRC_SBI_HIST)
REPO_MAY22 = REPO[D_REPO_A]                                                     # 4.40 from 4 May 2022 (READ)
S3C_REPO_STEP = f"{REPO_MAY22:.2f}% · {dmy(D_REPO_A)}"                          # 4.40% · 4 MAY 2022 (a dated step label)
S3C_NOT_SHOWN = "RISES IN BETWEEN NOT SHOWN"                                    # the research holds no other 2022 repo steps
S3C_RISE_SUB = f"{REPO_A:.2f}% TO {REPO_B:.2f}%"                                 # 4.00% TO 6.50% (the +2.5 brace)
assert S3C_REPO_STEP == "4.40% · 4 MAY 2022" and S3C_RISE_SUB == "4.00% TO 6.50%" and REPO_A < REPO_MAY22 < REPO_B
assert not any(D_REPO_A < d_ < D_REPO_B for d_ in REPO)                          # nothing READ between: draw no line there
S3C_XTICKS = [(d_, f"{_MON[d_.month - 1]} {d_.year}") for d_ in (CHART_3C[0], date(2023, 1, 1), CHART_3C[1])]
S3C_YTICKS = [(v_, f"{v_}%") for v_ in range(0, 11, 2)]                         # the % axis from 0 (not a broken axis)
assert [s_ for _d, s_ in S3C_XTICKS] == ["MAR 2022", "JAN 2023", "MAR 2023"] and S3C_YTICKS[-1] == (10, "10%")
assert max(v_ for _d, v_ in EBLR_2022) < S3C_YTICKS[-1][0] and S3C_YTICKS[0][0] == 0
assert [v_ for _d, v_ in EBLR_2022] == [6.65, 7.05, 7.55, 8.05, 8.55, 8.90, 9.15] and S3C_EBLR_1 == "1 JUN 2022"
assert S3C_REPO_A == ("REPO 4.00%", "BEFORE 4 MAY 2022") and S3C_REPO_B == ("REPO 6.50%", "FROM 8 FEB 2023")
assert S3C_RISE == "+2.5 POINTS" and S3C_MONTHS == "9 MONTHS" and S3C_EBLR_B == "9.15% · 15 FEB 2023" and S3C_EBLR_RISE == "+2.5"
assert abs(EBLR_2022[0][1] - REPO_A - SBI_EBR_MARGIN) < 1e-9 and abs(EBLR_2022[-1][1] - REPO_B - SBI_EBR_MARGIN) < 1e-9
assert (EBLR_2022[1][0] - D_REPO_A).days == 28                                   # NOT "within days" in 2022: shown as dates only
assert CHART_3C[0] < D_REPO_A < D_REPO_B < CHART_3C[1] and EBLR_2022[-1][0] < CHART_3C[1]
assert date(2022, 3, 1) > EBLR_2022[0][0] and not any(date(2020, 7, 1) < d_ < date(2022, 6, 1) for d_ in SBI_EBLR)

# ---------------------------------------------------------------- 3D (47-48): one step (+25 bp) on the example: two levers
S3D_HEAD = "ONE STEP · ON THE EXAMPLE"
S3D_NOTE = f"{ILLUSTRATION} · {lakh(P, 0)} · 20 YEARS · 8.5% · THE STEP FROM EMI 1 · {COMPUTED}"
S3D_BP = f"+{round(0.0025 * 1e4)} BP"                                           # +25 BP
S3D_L1 = "LEVER 1 · A WIDER TREAD (THE EMI)"
S3D_L2 = "LEVER 2 · MORE TREADS (THE TENURE)"
S3D_EMI = _sgn(STEPS[0.0025]["emi_change"])                                     # +₹794 (said "about ₹800")
S3D_MON = f"+{STEPS[0.0025]['months_change']:.1f} MONTHS"                       # +12.4 MONTHS (said "about a year")
S3D_OR = "OR"
assert S3D_BP == "+25 BP" and S3D_EMI == "+₹794" and S3D_MON == "+12.4 MONTHS"

# ---------------------------------------------------------------- 3E (49-50): a bigger step, and a cut
S3E_HEAD = "A BIGGER STEP · AND A CUT"
S3E_NOTE = f"{ILLUSTRATION} · FROM EMI 1 · {COMPUTED} · {TO_SCALE}"
S3E_ROWS = [(f"+{round(0.005 * 1e4)} BP", _sgn(STEPS[0.005]["emi_change"]), f"+{STEPS[0.005]['months_change']:.1f} MONTHS"),
            (f"−{round(0.005 * 1e4)} BP", _sgn(STEPS[-0.005]["emi_change"]), f"−{abs(round(STEPS[-0.005]['months_change']))} MONTHS")]
S3E_A_MONTH = "A MONTH"
S3E_CUT = "THE OTHER WAY: A CUT"
S3C_SAME = "THE SAME RISE"
assert S3E_ROWS == [("+50 BP", "+₹1,595", "+27.2 MONTHS"), ("−50 BP", "−₹1,569", "−20 MONTHS")]
assert round(STEPS[-0.005]["months_change"], 1) == -20.0                         # −19.98: "20 months sooner"

# ---------------------------------------------------------------- 3F (51): who chooses? (loop C stays tied); the hand-off
S3F_HEAD = "WHICH LEVER MOVES?"
S3F_EMI = "WIDER TREAD = BIGGER EMI"
S3F_TEN = "MORE TREADS = LONGER LOAN"
S3F_Q = "WHO CHOOSES?"
S3F_NEXT = "NEXT: IV · " + CHAPTERS[4][1]                                       # NEXT: IV · THE TENURE-CREEP TRAP
assert S3F_NEXT == "NEXT: IV · THE TENURE-CREEP TRAP"

# ---------------------------------------------------------------- U3: the payoff chalked after line 51 (stage 2's wording)
PAYOFF_OVERRIDE = {3: ("CLOSED · III · WHO MOVES YOUR RATE", S3B_FORMULA, "RESET AT LEAST EVERY 3 MONTHS")}
assert EBLR_RULE["reset_max_months"] == 3
# <<< STAGE-2 BLOCK END


# >>> STAGE-3 BLOCK BEGIN (insert_block41_s3.py)
# ======================================================================================================================
# ================================ THE STAGE-3 BLOCK (1 Jan 2027 UTC): chapters IV and V, lines 52-75 ===================
# Built ONLY from the MODEL BLOCK, the FILM BLOCK and the STAGE-2 BLOCK above (no new research). Every on-screen string of
# IV-V that carries a figure is computed here and asserted. IV's loan is the 2022-23 ILLUSTRATION (SHOCK_*: 6.75% for 12
# EMIs, then +2.5 points, EMI kept; ASSUME_SHOCK on screen); V's figures are the example (₹50 LAKH · 20 YEARS · 8.5%) with
# the ₹5 lakh part-prepayment after EMI 60 (PP_*). Rule dates from RESET_RULE / PREPAY_RULE; quotes only through _q().
# The voice of V says no year: its dates are on screen only. Strings are worded so none repeats 3+ consecutive words of a
# line spoken while it is on screen (rule441), except the quotes on RECREATION cards.
# ======================================================================================================================

# ---------------------------------------------------------------- IV: the 2022-23 ILLUSTRATION, shared
assert SHOCK_BAL_12 == SHOCK_BASE[RISE_AFTER - 1][3]                           # the rise comes after 12 EMIs (as RISE_AFTER)
SHOCK_PCT_A = f"{SHOCK_START * 100:.2f}%"                                       # 6.75%
SHOCK_PCT_B = f"{SHOCK_RATE_AFTER * 100:.2f}%"                                  # 9.25%
S4_RISE = f"+{SHOCK_RISE * 100:g} POINTS"                                       # +2.5 POINTS
SHOCK_SHARES = ([r_[1] / E_SHOCK for r_ in SHOCK_BASE[:RISE_AFTER]]              # each of the 599 EMIs' interest share
                + [r_[1] / E_SHOCK for r_ in schedule(SHOCK_BAL_12, SHOCK_RATE_AFTER, E_SHOCK, start_month=RISE_AFTER + 1)])
assert (SHOCK_PCT_A, SHOCK_PCT_B, S4_RISE) == ("6.75%", "9.25%", "+2.5 POINTS")
assert SHOCK_RISE * 100 == REPO_RISE_2022_23 == SBI_EBLR_RISE_2022_23           # the same +2.5 as chapter III's 2022-23
assert len(SHOCK_SHARES) == SHOCK_TOTAL_MONTHS == 599 and abs(SHOCK_SHARES[RISE_AFTER] - SHOCK_INTEREST_MONTH13 / E_SHOCK) < 1e-12
assert SHOCK_SHARES[RISE_AFTER] > 0.98 and max(SHOCK_SHARES[:RISE_AFTER]) < 0.75

# ---------------------------------------------------------------- 4A (52-54): the rate steps up; EMI 13 is almost all interest
S4A_HEAD = "THE 2022–23 RISE, ON ONE LOAN"                                      # no figure (ghost until "illustration")
S4A_TERMS = f"{lakh(P, 0)} · {YEARS} YEARS"                                     # lands on "years" (line 52)
S4A_AXIS = "RATE · % A YEAR · FROM 0"
S4A_YTICKS = [(v_, f"{v_}%") for v_ in range(0, 11, 5)]                         # 0% 5% 10% (from 0)
S4A_XTICKS = ("YEAR 1", "YEAR 2")                                              # axis labels (EMIs 1-12, 13-24)
S4A_FROM = f"FROM EMI {RISE_AFTER + 1}"                                         # FROM EMI 13
S4A_BACK = ("THE SAME RISE AS THE REPO AND", "SBI'S EBLR, 2022–23 (CHAPTER III)")
S4A_EMI = rs(E_SHOCK)                                                          # ₹38,018 (lands on "thirty-eight")
S4A_EMI_LBL = "THE EMI"
S4A_T1 = f"EMI 1 · {SHOCK_PCT_A}"                                               # EMI 1 · 6.75%
S4A_T13 = f"EMI {RISE_AFTER + 1} · {SHOCK_PCT_B}"                               # EMI 13 · 9.25%
S4A_T1_INT, S4A_T1_PRIN = rs(SHOCK_BASE[0][1]), rs(SHOCK_BASE[0][2])            # ₹28,125 + ₹9,893
S4A_INT13 = rs(SHOCK_INTEREST_MONTH13)                                          # ₹37,598 (lands on "thirty-seven")
S4A_PRIN13 = f"{rs(round(E_SHOCK) - round(SHOCK_INTEREST_MONTH13))} OFF THE LOAN"   # ₹420 OFF THE LOAN (= ₹38,018 − ₹37,598)
S4A_SHARE13 = f"{SHOCK_INTEREST_MONTH13 / E_SHOCK:.1%} INTEREST · {COMPUTED}"   # 98.9% INTEREST · COMPUTED
S4A_UNIT = f"{UNIT_SHORT} · {TO_SCALE}"
assert (S4A_EMI, S4A_INT13, S4A_T1_INT, S4A_T1_PRIN) == ("₹38,018", "₹37,598", "₹28,125", "₹9,893")
assert S4A_PRIN13 == "₹420 OFF THE LOAN" and abs(E_SHOCK - SHOCK_INTEREST_MONTH13 - 420) < 1
assert S4A_SHARE13.startswith("98.9%") and (S4A_T1, S4A_T13, S4A_FROM) == ("EMI 1 · 6.75%", "EMI 13 · 9.25%", "FROM EMI 13")
assert abs(SHOCK_BASE[0][1] + SHOCK_BASE[0][2] - E_SHOCK) < 1e-6 and S4A_TERMS == "₹50 LAKH · 20 YEARS"

# ---------------------------------------------------------------- 4B (55-58): the stair keeps going; the interest; never ends
S4B_HEAD = "SAME EMI · THE STAIR KEEPS GOING"
S4B_PER_ROW = 10                                                                # 10 flights (years) a row, 5 rows = 50 years
S4B_NROWS = -(-SHOCK_TOTAL_MONTHS // (FLIGHT * S4B_PER_ROW))                    # 5 rows
S4B_ROWS = [f"Y{k_ * S4B_PER_ROW + 1}–{(k_ + 1) * S4B_PER_ROW}" for k_ in range(S4B_NROWS)]   # Y1–10 ... Y41–50 (row labels)
S4B_PLAN = f"YEAR {YEARS} · THE PLANNED END"
S4B_EMIS = f"{SHOCK_TOTAL_MONTHS} EMIs"                                         # 599 EMIs (lands on "ninety-nine")
S4B_YM = "{} YEARS {} MONTHS".format(*divmod(SHOCK_TOTAL_MONTHS, FLIGHT))      # 49 YEARS 11 MONTHS (said "about fifty years")
S4B_KEEP_END = (f"TO KEEP THE {YEARS}-YEAR END DATE:", f"EMI {rs(SHOCK_NEW_EMI)} ({SHOCK_EMI_UP_PCT:+.0%}) · {COMPUTED}")
S4B_INT_HEAD = "INTEREST · " + SCALE_NOTE
S4B_INT = (lakh(SHOCK_BASE_INTEREST), crore(SHOCK_INTEREST_KEEP_EMI))          # ₹41.2 LAKH vs ₹1.78 CRORE
S4B_INT_LBL = (f"IF {SHOCK_PCT_A} STAYED", f"{SHOCK_PCT_B} · EMI KEPT")
S4B_BRK = f"ABOVE {SHOCK_BREAKEVEN_RATE * 100:.2f}%"                            # ABOVE 9.35% (lands on "nine", line 57)
S4B_RED = "INTEREST > EMI · IT NEVER ENDS"
S4B_NEGAM = ("NEGATIVE AMORTISATION:", "THE RBI'S 2023 RULES FORBID IT")
S4B_SHOCK = (" · ".join(ASSUME_SHOCK.split(" · ")[:2]), ASSUME_SHOCK.split(" · ")[2])   # F.ASSUME_SHOCK on two lines
assert S4B_NROWS == 5 and S4B_ROWS[0] == "Y1–10" and S4B_ROWS[-1] == "Y41–50" and SHOCK_TOTAL_MONTHS > (S4B_NROWS - 1) * 120
assert (S4B_EMIS, S4B_YM) == ("599 EMIs", "49 YEARS 11 MONTHS") and S4B_INT == ("₹41.2 LAKH", "₹1.78 CRORE")
assert S4B_KEEP_END[1] == "EMI ₹45,498 (+20%) · COMPUTED" and S4B_BRK == "ABOVE 9.35%"
assert months_to_repay(SHOCK_BAL_12, SHOCK_BREAKEVEN_RATE + 1e-6, E_SHOCK) == math.inf and RESET_RULE["no_negative_amortisation"]
assert " · ".join(S4B_SHOCK) == ASSUME_SHOCK and S4B_SHOCK == ("ILLUSTRATION · ARITHMETIC ONLY", "LENDERS CAP TENURE BY POLICY")
assert S4B_INT_LBL == ("IF 6.75% STAYED", "9.25% · EMI KEPT")

# ---------------------------------------------------------------- 4C (59-60): the RBI's words (RECREATION); answer B
S4C_HEAD = "THE RBI · " + dmy(RESET_RULE["announced"])                          # THE RBI · 10 AUG 2023
S4C_CARD = [_q(s_) for s_ in ("The supervisory reviews undertaken by the Reserve", "Bank and the feedback and references from",
                              "members of public have revealed", "several instances of unreasonable",
                              "elongation of tenor of floating rate loans", "by lenders without proper consent and",
                              "communication to the borrowers.")]
S4C_SRC = "STATEMENT ON DEVELOPMENTAL AND REGULATORY POLICIES · ITEM 3"
S4C_TITLE = "WHAT THE RBI FOUND"
ANSWER_B = ("B · ANSWERED", "THE EMI WAS KEPT,", "SO THE TENURE STRETCHED")
assert " ".join(S4C_CARD) == RBI_QUOTES["2023 statement"] and S4C_HEAD == "THE RBI · 10 AUG 2023"
assert "Statement on Developmental and Regulatory Policies" in _DOC and 'item 3 "Responsible Conduct in Lending' in _DOC

# ---------------------------------------------------------------- 4D (61-62): the 2023 rules, lit one by one (re-worded)
S4D_HEAD = "THE RBI'S 2023 RESET RULES"
S4D_DATE = f"CIRCULAR {dmy(RESET_RULE['circular'])} · EXISTING AND NEW LOANS BY {dmy(RESET_RULE['deadline'])}"
S4D_SCOPE = "EMI-BASED FLOATING-RATE LOANS · BANKS, CO-OP BANKS, NBFCs, HFCs"
S4D_R1 = ("AT SANCTION", "HOW A RATE CHANGE CAN MOVE", "THE EMI, THE TENURE, OR BOTH")
S4D_R2 = ("ANY INCREASE", "TOLD TO THE BORROWER", "IMMEDIATELY")
S4D_R3 = "AT A RESET, THE BORROWER CHOOSES"
S4D_OPTS = ("A BIGGER EMI", "MORE EMIs", "SOME OF EACH", "PREPAY, PART OR FULL, ANY TIME")
assert S4D_DATE == "CIRCULAR 18 AUG 2023 · EXISTING AND NEW LOANS BY 31 DEC 2023"
assert "extended to the existing as well as new loans suitably by December 31, 2023" in _DOC
assert "EMI and/or tenor or both" in _DOC and "shall be communicated to the borrower immediately" in _DOC
assert len(S4D_OPTS) == len(RESET_RULE["borrower_choices"]) == 4 and "co-op banks, NBFCs and HFCs" in RESET_RULE["covers"]

# ---------------------------------------------------------------- 4E (63-64): no growing balance; the quarterly statement; the switch
S4E_NEGAM = ("NEVER A GROWING BALANCE", "A LONGER LOAN MAY NOT LEAVE", "THE EMI BELOW THE INTEREST")
S4E_STMT_HEAD = "EVERY QUARTER, IN WRITING"
S4E_STMT = ("PRINCIPAL AND INTEREST RECOVERED TILL DATE", "EMI AMOUNT", "NUMBER OF EMIs LEFT",
            "ANNUALIZED RATE OF INTEREST / ANNUAL PERCENTAGE RATE (APR)")                  # the RBI's list (18 Aug 2023)
S4E_STMT_ROWS = [("PRINCIPAL AND INTEREST", "RECOVERED TILL DATE"), ("EMI AMOUNT",), ("NUMBER OF EMIs LEFT",),
                 ("ANNUALIZED RATE OF INTEREST /", "ANNUAL PERCENTAGE RATE (APR)")]      # as the form lays them out
S4E_STMT_NOTE = f"WHAT IT MUST SHOW · RBI · {dmy(RESET_RULE['circular'])}"
S4E_SW_HEAD = "FIXED-RATE SWITCH?"
S4E_SW_CARD_HEAD = f"RBI · FROM {dmy(RESET_RULE['fixed_switch_changed'])}"
S4E_SW_OLD = _q("“shall provide the option”")
S4E_SW_NEW = _q("“may, at its option, provide a choice”")
S4E_SW_NEW2 = [_q("“may, at its option,"), _q("provide a choice”")]                 # the new wording on two lines
S4E_FORM_NOTE = "A GENERIC FORM, NO REAL LOAN"
S4E_SW_NOTE = f"SINCE {dmy(RESET_RULE['fixed_switch_changed'])}: AT THE LENDER'S OPTION"
S4E_SW_NOTE2 = tuple(s_ + ":" if k_ == 0 else s_ for k_, s_ in enumerate(S4E_SW_NOTE.split(": ")))
assert " ".join(S4E_SW_NEW2) == S4E_SW_NEW and S4E_SW_NOTE2 == ("SINCE 1 OCT 2025:", "AT THE LENDER'S OPTION")
assert "the principal and interest recovered till date, EMI amount, number of EMIs left and annualized rate of interest" in _DOC
assert [" ".join(r_) for r_ in S4E_STMT_ROWS] == list(S4E_STMT)
assert "annualized rate of interest / Annual Percentage Rate (APR)" in _DOC
assert "does not result in negative amortisation" in _DOC and S4E_SW_NOTE == "SINCE 1 OCT 2025: AT THE LENDER'S OPTION"
assert S4E_SW_CARD_HEAD == "RBI · FROM 1 OCT 2025" and "in force 1 Oct 2025" in _DOC

# ---------------------------------------------------------------- 4F (65): fewer treads? the hand-off
S4F_Q = "FEWER TREADS?"
S4F_NOTE = f"THE EXAMPLE · {TREADS} TREADS · {PCT}"
S4F_NEXT = "NEXT: V · " + CHAPTERS[5][1]                                        # NEXT: V · PAYING EARLY
assert S4F_NEXT == "NEXT: V · PAYING EARLY" and S4F_NOTE == "THE EXAMPLE · 240 TREADS · 8.5%"

# ---------------------------------------------------------------- 5A (66-67): the pre-payment rules as a dated run of slips
S5A_HEAD = "PRE-PAYMENT CHARGES · THE RULES, DATED"
S5A_SLIPS = [(f"{dmy(PREPAY_RULE[0][0])} · BANKS", "NO PRE-PAYMENT PENALTY", "ON HOME LOANS AT A", "FLOATING INTEREST RATE"),
             (f"{dmy(PREPAY_RULE[1][0])} · BANKS", "ALL FLOATING-RATE", "TERM LOANS TO", "INDIVIDUAL BORROWERS"),
             (f"{dmy(PREPAY_RULE[2][0])} · CLARIFIED", "PURPOSES OTHER", "THAN BUSINESS, WITH OR", "WITHOUT CO-OBLIGANTS")]
S5A_CARD_HEAD = "RBI · CIRCULAR · " + dmy(PREPAY_RULE[1][0])
S5A_ICON = ("FLOATING RATE,", "PAID EARLY:", "NO PENALTY")                           # the small stair whose treads lift out
S5A_CARD = [_q(s_) for s_ in ("banks will not be permitted to charge foreclosure", "charges/ pre-payment penalties on all floating",
                              "rate term loans sanctioned to individual", "borrowers, with immediate effect.")]
assert [s_[0] for s_ in S5A_SLIPS] == ["5 JUN 2012 · BANKS", "7 MAY 2014 · BANKS", "2 AUG 2019 · CLARIFIED"]
assert " ".join(S5A_CARD) == RBI_QUOTES["prepay 2014"] and S5A_CARD_HEAD == "RBI · CIRCULAR · 7 MAY 2014"
assert "home loans on floating interest rate basis" in _DOC and "with or without co-obligant(s)" in _DOC
assert "for purposes other than business" in _DOC

# ---------------------------------------------------------------- 5B (68-69): the 2 Jul 2025 Directions and their scope
S5B_HEAD = f"{dmy(PREPAY_RULE[3][0])} · THE RBI'S PRE-PAYMENT DIRECTIONS"      # 2 JUL 2025
S5B_FROM = f"LOANS SANCTIONED OR RENEWED FROM {dmy(PREPAY_NEW_RULE_FROM)}"      # FROM 1 JAN 2026
S5B_DOORS = ("COMMERCIAL BANKS", "CO-OP BANKS", "NBFCs", "HFCs")
S5B_DOORS_NOTE = "NOT PAYMENTS BANKS · NBFCs INCL. HFCs"
S5B_SAME = "THE SAME RULE · ALL FOUR"
S5B_RULE = ("FLOATING RATE · INDIVIDUALS · NON-BUSINESS", "NO PRE-PAYMENT CHARGE")
S5B_SRC = ("WHATEVER THE SOURCE OF FUNDS", "NO MINIMUM LOCK-IN")
S5B_FIXED = "FIXED RATE: AS PER THE LENDER'S APPROVED POLICY"
S5B_FIXED2 = (S5B_FIXED.split(": ")[0] + ":", S5B_FIXED.split(": ")[1])
assert S5B_HEAD == "2 JUL 2025 · THE RBI'S PRE-PAYMENT DIRECTIONS" and S5B_FROM.endswith("FROM 1 JAN 2026")
assert "commercial banks (excluding payments banks), co-operative banks, NBFCs" in _DOC and "NBFCs (incl. HFCs)" in PREPAY_RULE[3][1]
assert "irrespective of the source of funds" in _DOC and "without any minimum lock-in period" in _DOC
assert "as per the approved policy of the bank" in _DOC and "floating-rate loans to individuals (non-business)" in PREPAY_RULE[3][2]

# ---------------------------------------------------------------- 5C (70-72): the race in reverse: ₹5 lakh after EMI 60, keep the EMI
PP_SHARES_KEEP_EMI = SHARES[:PREPAY_AFTER] + [r_[1] / E for r_ in schedule(BAL_60_AFTER, RATE, E, start_month=PREPAY_AFTER + 1)]
S5C_HEAD = CHAPTERS[5][2]                                                      # THE RACE IN REVERSE
S5C_NOTE = f"{ILLUSTRATION} · {ASSUME_A} · {COMPUTED}"
S5C_AT = f"AFTER EMI {PREPAY_AFTER}"                                            # AFTER EMI 60 (lands on "sixtieth")
S5C_OWED = f"{lakh(BAL_60, 2)} OWED"                                            # ₹44.06 LAKH OWED (lands on "forty-four")
S5C_PAID = lakh(PREPAY_AMT, 0)                                                  # ₹5 LAKH (lands on "five")
S5C_PAID_SUB = "EXTRA · IN ONE PAYMENT"
S5C_SAME = f"SAME EMI · {rs(E)}"
S5C_FEWER = f"−{PP_MONTHS_SAVED} EMIs"                                          # −36 EMIs (lands on "thirty-six")
S5C_END = f"LAST EMI: NO. {PP_EMIS_TOTAL} · IN YEAR {PP_EMIS_TOTAL // FLIGHT}"  # LAST EMI: NO. 204 · IN YEAR 17
S5C_INT_HEAD = "TOTAL INTEREST · " + SCALE_NOTE
S5C_INT0 = (lakh(TOTAL_INTEREST), "WITHOUT IT")                                # ₹54.1 LAKH (line 5's figure)
S5C_SAVE = ("−" + lakh(PP_SAVED_KEEP_EMI), f"OF INTEREST · {COMPUTED}")         # −₹10.7 LAKH (lands on "ten")
S5C_INT1 = lakh(PP_INTEREST_KEEP_EMI)                                           # ₹43.4 LAKH (COMPUTED, not spoken)
assert len(PP_SHARES_KEEP_EMI) == PP_EMIS_TOTAL == 204 and PP_EMIS_TOTAL % FLIGHT == 0 and PP_MONTHS_SAVED == 3 * FLIGHT
assert PP_SHARES_KEEP_EMI[PREPAY_AFTER] < SHARES[PREPAY_AFTER]                  # less interest from EMI 61 on
assert (S5C_AT, S5C_OWED, S5C_PAID, S5C_FEWER) == ("AFTER EMI 60", "₹44.06 LAKH OWED", "₹5 LAKH", "−36 EMIs")
assert S5C_END == "LAST EMI: NO. 204 · IN YEAR 17" and S5C_SAVE[0] == "−₹10.7 LAKH" and S5C_INT1 == "₹43.4 LAKH"
assert abs(TOTAL_INTEREST - PP_SAVED_KEEP_EMI - PP_INTEREST_KEEP_EMI) < 1e-6 and S5C_HEAD == "THE RACE IN REVERSE"

# ---------------------------------------------------------------- 5D (73): keep the end date: every tread narrows; the curves
PP_SHARES_KEEP_END = SHARES[:PREPAY_AFTER] + [r_[1] / PP_NEW_EMI for r_ in schedule(BAL_60_AFTER, RATE, PP_NEW_EMI,
                                                                                     start_month=PREPAY_AFTER + 1)]
S5D_HEAD = "SAME END DATE · A SMALLER EMI"
S5D_EMI_DOWN = _sgn(PP_NEW_EMI - E)                                             # −₹4,924 (lands on "four")
S5D_EMI_NEW = f"{rs(E)} TO {rs(PP_NEW_EMI)} · FROM EMI {PREPAY_AFTER + 1}"      # ₹43,391 TO ₹38,467 · FROM EMI 61
S5D_SAVE = ("−" + lakh(PP_SAVED_KEEP_TENURE), f"OF INTEREST · {COMPUTED}")      # −₹3.9 LAKH (lands on "three")


def _bal(rows_after):
    """the balance owed after each EMI (month 0 = ₹50 lakh): the example to EMI 60, the ₹5 lakh paid in, then rows_after"""
    out = [(0, P)] + [(r_[0], r_[3]) for r_ in BASE[:PREPAY_AFTER]]
    return out + [(PREPAY_AFTER, BAL_60_AFTER)] + [(r_[0], r_[3]) for r_ in rows_after]


BAL_ORIG = [(0, P)] + [(r_[0], r_[3]) for r_ in BASE]
BAL_KEEP_EMI = _bal(schedule(BAL_60_AFTER, RATE, E, start_month=PREPAY_AFTER + 1))
BAL_KEEP_END = _bal(schedule(BAL_60_AFTER, RATE, PP_NEW_EMI, start_month=PREPAY_AFTER + 1))
S5D_CHART = ("OWED · ₹ LAKH · FROM 0", [(0, "0"), (P / 2, f"{P / 2 / LAKH:g}"), (P, f"{P / LAKH:g}")],
             [(PREPAY_AFTER, f"EMI {PREPAY_AFTER}"), (PP_EMIS_TOTAL, f"EMI {PP_EMIS_TOTAL}"), (N, f"EMI {N}")])
S5D_LEGEND = ("ORIGINAL", f"SAME EMI · {S5C_SAVE[0]}", "SAME END DATE")             # the curves' key (5C's figure)
S5D_MARK = f"{S5C_PAID} PAID IN AFTER EMI {PREPAY_AFTER}"
assert S5D_LEGEND[1] == "SAME EMI · −₹10.7 LAKH" and S5D_MARK == "₹5 LAKH PAID IN AFTER EMI 60"
assert [s_ for _v, s_ in S5D_CHART[1]] == ["0", "25", "50"] and len(PP_SHARES_KEEP_END) == N and S5D_EMI_DOWN == "−₹4,924" and S5D_SAVE[0] == "−₹3.9 LAKH"
assert S5D_EMI_NEW == "₹43,391 TO ₹38,467 · FROM EMI 61" and round(E) - round(PP_NEW_EMI) == 4_924
assert BAL_KEEP_EMI[-1][0] == PP_EMIS_TOTAL and BAL_KEEP_END[-1][0] == N and BAL_ORIG[-1][0] == N
assert all(abs(b_) < 0.01 for (_m, b_) in (BAL_ORIG[-1], BAL_KEEP_EMI[-1], BAL_KEEP_END[-1]))
assert BAL_KEEP_EMI[PREPAY_AFTER + 1] == (PREPAY_AFTER, BAL_60_AFTER) and abs(BAL_60 - PREPAY_AMT - BAL_60_AFTER) < 1e-6
assert all(m1 == m2 and b2 < b1 for (m1, b1), (m2, b2) in zip(BAL_ORIG[PREPAY_AFTER + 1:-1], BAL_KEEP_END[PREPAY_AFTER + 2:-1]))   # always below the original

# ---------------------------------------------------------------- 5E (74): a trade-off, not advice
S5E_HEAD = "A TRADE-OFF · NOT ADVICE"
S5E_OPTS = ("PAY DOWN THE LOAN?", "EMERGENCY FUND?", "COSTLIER DEBT?")
S5E_NOTE = f"{ILLUSTRATION} · THE SAME {S5C_PAID}"
assert S5E_NOTE == "ILLUSTRATION · THE SAME ₹5 LAKH"

# ---------------------------------------------------------------- 5F (75): the next choice; the hand-off
S5F_HEAD = "THE NEXT CHOICE"
S5F_ONE = "CHOICE 1 · PAY EARLY"
S5F_TWO = "CHOICE 2 · AT EVERY RATE MOVE"
S5F_LEVERS = ("WIDER TREAD?", "MORE TREADS?")
S5F_NEXT = "NEXT: VI · " + CHAPTERS[6][1]                                       # NEXT: VI · ONE RISE, TWO PRICES
assert S5F_NEXT == "NEXT: VI · ONE RISE, TWO PRICES"

# ---------------------------------------------------------------- U5: the payoff chalked after line 75 (U4 keeps stage 1's draft)
PAYOFF_OVERRIDE = {**PAYOFF_OVERRIDE, 5: ("CLOSED · V · PAYING EARLY", "NO CHARGE: FLOATING-RATE, INDIVIDUAL, NON-BUSINESS",
                                          "A SHORTER LOAN, OR A SMALLER EMI")}
assert 3 in PAYOFF_OVERRIDE and 4 not in PAYOFF_OVERRIDE
# <<< STAGE-3 BLOCK END


# >>> STAGE-4 BLOCK BEGIN (insert_block41_s4.py)
# ======================================================================================================================
# ================================ THE STAGE-4 BLOCK (1 Jan 2027 UTC): chapter VI (lines 76-92) and the finale (93-94) ===
# Built ONLY from the MODEL BLOCK, the FILM BLOCK and the STAGE-2 / STAGE-3 BLOCKS above (no new research). Every on-screen
# string of VI and the finale that carries a figure is computed here and asserted. 6A's rates come from REPO / SBI_EBLR /
# SBI_CARD (dated: SRC_REPO, SRC_SBI); 6B's figures are the example with +0.75 point from EMI 13 (RISE[0.0075], ILLUSTRATION,
# COMPUTED); 6C's limits from TAX (SRC_TAX; no rupee savings, no regime advice); 6D's from BANK_HOUSING / BANK_CREDIT_SEP_2026
# (SRC_CREDIT; "about 15%": different RBI returns); 6E's KFS line through _q() (the RBI template's own words). Strings are
# worded so none repeats 3+ consecutive words of a line spoken while it is on screen (rule441), except quotes on RECREATION
# cards; none says "today", "now" or "current".
# ======================================================================================================================

# ---------------------------------------------------------------- 6A (76-77): the repo, 2025-26, and SBI's EBLR (step lines)
S6A_HEAD = "THE REPO AND SBI'S EBLR, 2025–26"
S6A_RANGE = (date(2025, 1, 1), date(2026, 12, 31))                             # the chart's time axis
S6A_REPO0 = (date(2023, 2, 8), REPO[date(2023, 2, 8)])                          # 6.50% since 8 Feb 2023 (chapter III's last step)
S6A_EBLR0 = (date(2023, 2, 15), SBI_EBLR[date(2023, 2, 15)])                    # 9.15% since 15 Feb 2023
S6A_REPO = [(d_, REPO[d_]) for d_ in sorted(REPO) if S6A_RANGE[0] <= d_ <= S6A_RANGE[1]
            and REPO[d_] != REPO[max(k_ for k_ in REPO if k_ < d_)]]           # the six moves: 4 cuts in 2025, 2 rises in 2026
S6A_EBLR = [(d_, v_) for d_, v_ in sorted(SBI_EBLR.items()) if S6A_RANGE[0] <= d_ <= S6A_RANGE[1]]
S6A_CUTS = [p_ for p_ in S6A_REPO if p_[0].year == 2025]
S6A_RISES = [p_ for p_ in S6A_REPO if p_[0].year == 2026]
S6A_TICKS = [f"{d_.day} {_MON[d_.month - 1]}" for d_, _v in S6A_REPO]           # 7 FEB ... 4 DEC (the move dates)
S6A_YEARS = ("2025", "2026")
S6A_AXIS = "% A YEAR · FROM 0"
S6A_YTICKS = [(v_, f"{v_}%") for v_ in range(0, 11, 2)]
S6A_NAMES = ("REPO · RBI", "SBI'S EBLR")
S6A_CUT = f"−{REPO_CUTS_2025:.2f} POINTS"                                        # −1.25 POINTS (lands on "one")
S6A_CUT_SUB = f"{S6A_REPO0[1]:.2f}% TO {S6A_CUTS[-1][1]:.2f}% · 4 CUTS"          # 6.50% TO 5.25% · 4 CUTS
S6A_END = f"{REPO_LATEST[1]:.2f}%"                                               # 6.00% (lands on "six")
S6A_END_SRC = tuple(SRC_REPO.split(" · ", 1))                                    # AS OF DEC 2026 / RBI · 4 DEC 2026
S6A_EBLR_END = f"SBI'S EBLR {SBI_CARD['eblr']:.2f}%"                             # SBI'S EBLR 8.65% (screen only, dated)
S6A_CARD = ("SBI HOME LOAN (TL) CARD", f"{SBI_CARD['low']:.2f}%–{SBI_CARD['high']:.2f}%")
S6A_SBI_SRC = SRC_SBI
S6A_EXAMPLE = f"OUR EXAMPLE: {PCT}"                                              # 8.5% sits inside the card range
_lags = [(b_ - a_).days for a_, b_ in REPO_TO_SBI]
S6A_LAG = (f"SBI'S EBLR MOVED {min(_lags)}–{max(_lags)} DAYS AFTER EACH REPO CHANGE, "
           f"{REPO_TO_SBI[0][0].year}–{REPO_TO_SBI[-1][0].year % 100} · {COMPUTED}")
S6A_SRC = "REPO: " + SRC_MPC + " · SBI'S EBLR: " + SRC_SBI_HIST
assert [d_ for d_, _v in S6A_CUTS] == [date(2025, 2, 7), date(2025, 4, 9), date(2025, 6, 6), date(2025, 12, 5)]
assert [v_ for _d, v_ in S6A_CUTS] == [6.25, 6.00, 5.50, 5.25] and len(S6A_RISES) == 2
assert S6A_RISES == [(date(2026, 10, 7), 5.50), (date(2026, 12, 4), 6.00)] and S6A_RISES[-1] == REPO_LATEST
assert S6A_TICKS == ["7 FEB", "9 APR", "6 JUN", "5 DEC", "7 OCT", "4 DEC"]
assert S6A_CUT == "−1.25 POINTS" and S6A_CUT_SUB == "6.50% TO 5.25% · 4 CUTS" and S6A_END == "6.00%"
assert S6A_END_SRC == ("AS OF DEC 2026", "RBI · 4 DEC 2026") and S6A_EBLR_END == "SBI'S EBLR 8.65%"
assert [v_ for _d, v_ in S6A_EBLR] == [8.90, 8.65, 8.15, 7.90, 8.15, 8.65] and S6A_EBLR[-1][0] == SBI_CARD["wef"]
assert all(abs(eb_[1] - rp_[1] - SBI_EBR_MARGIN) < 1e-9 for eb_, rp_ in zip(S6A_EBLR, S6A_REPO))   # each EBLR move follows one repo move
assert all(6 <= (eb_[0] - rp_[0]).days <= 11 for eb_, rp_ in zip(S6A_EBLR, S6A_REPO))
assert S6A_LAG == "SBI'S EBLR MOVED 6–11 DAYS AFTER EACH REPO CHANGE, 2023–26 · COMPUTED"
assert S6A_CARD[1] == "8.00%–9.30%" and SBI_CARD["low"] < RATE * 100 < SBI_CARD["high"] and S6A_EXAMPLE == "OUR EXAMPLE: 8.5%"
assert S6A_REPO0 == (date(2023, 2, 8), 6.50) and S6A_EBLR0 == (date(2023, 2, 15), 9.15)
assert not any(S6A_REPO0[0] < d_ < S6A_RANGE[0] and REPO[d_] != 6.50 for d_ in REPO)         # 6.50% held until 7 Feb 2025
assert not any(S6A_EBLR0[0] < d_ < S6A_RANGE[0] for d_ in SBI_EBLR)
assert max(v_ for _d, v_ in S6A_EBLR + [S6A_EBLR0]) < S6A_YTICKS[-1][0] and SBI_CARD["high"] < S6A_YTICKS[-1][0]

# ---------------------------------------------------------------- 6B (78-81): one rise, two prices (+0.75 from EMI 13), answer C
_R6 = RISE[0.0075]
_KEEP_ROWS = schedule(BAL_12, RATE + 0.0075, E, start_month=RISE_AFTER + 1)        # keep the EMI: 267 more rows (the last partial)
_RAISE_ROWS = schedule(BAL_12, RATE + 0.0075, _R6["new_emi"], start_month=RISE_AFTER + 1)
S6B_KEEP_SHARES = SHARES[:RISE_AFTER] + [r_[1] / (r_[1] + r_[2]) if k_ == len(_KEEP_ROWS) - 1 else r_[1] / E
                                          for k_, r_ in enumerate(_KEEP_ROWS)]     # each tread's interest share (279)
S6B_LAST_FRAC = (_KEEP_ROWS[-1][1] + _KEEP_ROWS[-1][2]) / E                        # the last EMI is part-sized (0.26 of a tread)
S6B_RAISE_SHARES = SHARES[:RISE_AFTER] + [r_[1] / _R6["new_emi"] for r_ in _RAISE_ROWS]   # 240 treads, each from 13 wider
S6B_HEAD = "THE 2026 RISE, ON OUR LOAN"
S6B_BP = f"+{round(REPO_HIKES_2026 * 100)} BP"                                   # +75 BP (lands on "seventy-five")
S6B_FROM = f"FROM EMI {RISE_AFTER + 1} · {PCT} TO {(RATE + REPO_HIKES_2026 / 100) * 100:.2f}%"   # FROM EMI 13 · 8.5% TO 9.25%
S6B_NOTE = S5C_NOTE                                                              # ILLUSTRATION · ₹50 LAKH · 20 YEARS · 8.5% FLOATING · COMPUTED
S6B_L1 = "EMI KEPT"                                                             # row 1: the stair grows
S6B_L2 = "EMI RAISED"                                                            # row 2: the same 240 treads, each wider
S6B_MORE = f"+{_R6['extra_emis']} EMIs"                                          # +39 EMIs (lands on "thirty-nine")
S6B_MORE_SUB = f"{_R6['emis_total']} IN ALL · THE LAST ONE PART-SIZED"
S6B_INT_HEAD = "EXTRA INTEREST · " + SCALE_NOTE
S6B_INT_KEEP = "+" + lakh(TENURE_CREEP_COST_075)                                 # +₹16.6 LAKH (lands on "sixteen")
S6B_INT_RAISE = "+" + lakh(EMI_RISE_COST_075)                                    # +₹5.3 LAKH (lands on "five")
S6B_INT_SUB = f"OF INTEREST · {COMPUTED}"
S6B_UP = _sgn(_R6["emi_up"])                                                     # +₹2,321 (lands on "two thousand")
S6B_UP_SUB = f"{rs(E)} TO {rs(_R6['new_emi'])} · FROM EMI {RISE_AFTER + 1}"      # ₹43,391 TO ₹45,712 · FROM EMI 13
S6B_SAME = f"SAME {TREADS} EMIs · SAME END"
S6B_EMI_LBL = "THE EMI, TO SCALE"
S6B_X3 = "MORE THAN 3×"
S6B_X3_SUB = f"3 × {lakh(EMI_RISE_COST_075)} < {lakh(TENURE_CREEP_COST_075)}"      # 3 × ₹5.3 LAKH < ₹16.6 LAKH
ANSWER_C = ("C · ANSWERED", "KEEPING THE EMI COST", "OVER 3× AS MUCH")
assert len(S6B_KEEP_SHARES) == _R6["emis_total"] == 279 and len(S6B_RAISE_SHARES) == TREADS
assert _R6["extra_emis"] == 39 and 0 < S6B_LAST_FRAC < 1 and abs(_R6["keep_emi_months_total"] - (278 + S6B_LAST_FRAC)) < 0.002
assert all(s_ > b_ for s_, b_ in zip(S6B_KEEP_SHARES[RISE_AFTER:TREADS], SHARES[RISE_AFTER:]))   # every later tread redder
assert (S6B_BP, S6B_FROM, S6B_MORE, S6B_INT_KEEP, S6B_INT_RAISE, S6B_UP) == ("+75 BP", "FROM EMI 13 · 8.5% TO 9.25%", "+39 EMIs",
                                                                           "+₹16.6 LAKH", "+₹5.3 LAKH", "+₹2,321")
assert S6B_UP_SUB == "₹43,391 TO ₹45,712 · FROM EMI 13" and S6B_MORE_SUB.startswith("279 IN ALL") and S6B_L1 == "EMI KEPT"
assert 3 * round(EMI_RISE_COST_075 / LAKH, 1) < round(TENURE_CREEP_COST_075 / LAKH, 1) and TENURE_CREEP_COST_075 > 3 * EMI_RISE_COST_075
assert S6B_X3_SUB == "3 × ₹5.3 LAKH < ₹16.6 LAKH" and abs(REPO_HIKES_2026 - 0.75) < 1e-12
assert abs(_RAISE_ROWS[-1][3]) < 0.01 and _RAISE_ROWS[-1][0] == TREADS                  # raising the EMI keeps the end date

# ---------------------------------------------------------------- 6C (82-86): tax as dated facts (the sections as the law now names them)
S6C_HEAD = "TAX, AS DATED FACTS"
S6C_NOTE = "LIMITS ONLY · NO RUPEE SAVINGS · NOT TAX ADVICE"
S6C_LAW = ("ACT NO. " + TAX["act"].split("No. ")[1].rstrip(")").upper(),          # ACT NO. 30 OF 2025
           "IN FORCE " + dmy(TAX["in_force"]), "TAX YEAR 2026–27")
S6C_SRC = SRC_TAX                                                               # shown from the end of line 82 (line 82 says the name)
S6C_A = ("SECTION 22", "FORMERLY 24(b)")
S6C_A_CAP = lakh(TAX["interest_cap_self_occupied"], 0)                          # ₹2 LAKH (lands on "two")
S6C_A_SUB = ("A YEAR, AT MOST · HOME-LOAN INTEREST", "SELF-OCCUPIED PROPERTY")
S6C_A_LOW = f"{rs(TAX['interest_cap_other'])} IF THE CONDITIONS ARE NOT MET"     # ₹30,000 ...
S6C_Y1 = ("YEAR-1 INTEREST", E_INT)                                              # ₹4.21 LAKH (lands on "four")
S6C_X2 = f"≈ {YEAR1_INTEREST_VS_CAP:.1f}× THE CAP"                               # ≈ 2.1× THE CAP (lands on "twice")
S6C_X2_SUB = f"THE EXAMPLE · {COMPUTED}"
S6C_B = ("SECTION 123 + SCHEDULE XV", "FORMERLY 80C")
S6C_B_CAP = lakh(TAX["principal_cap_shared"], 1)                                 # ₹1.5 LAKH (lands on "one point five")
S6C_B_SUB = ("A YEAR, AT MOST · SHARED WITH", "ALL SCHEDULE XV ITEMS")
S6C_B_PRIN = ("YEAR-1 PRINCIPAL", E_PRIN)                                        # ₹99,511 (chapter I's figure)
S6C_OLD = "ONLY IN THE OLD REGIME · BY OPTION"
S6C_NEW = ("SECTION 202 (DEFAULT REGIME)", "FORMERLY 115BAC · DEFAULT SINCE FY 2023-24")
S6C_NEITHER = ("NEITHER", "FOR SELF-OCCUPIED PROPERTY")
assert S6C_LAW == ("ACT NO. 30 OF 2025", "IN FORCE 1 APR 2026", "TAX YEAR 2026–27") and "No. 30 of 2025" in TAX["act"]
assert (S6C_A_CAP, S6C_B_CAP, S6C_Y1[1], S6C_B_PRIN[1]) == ("₹2 LAKH", "₹1.5 LAKH", "₹4.21 LAKH", "₹99,511")
assert S6C_A_LOW == "₹30,000 IF THE CONDITIONS ARE NOT MET" and S6C_X2 == "≈ 2.1× THE CAP"
assert "formerly section 24(b)" in TAX["interest_section"] and "formerly section 80C" in TAX["principal_section"]
assert "section 202 (formerly section 115BAC)" == TAX["new_regime_section"] and TAX["new_regime_default_from"].startswith("FY 2023-24")
assert "section 22(1)(b)" in _DOC and "Schedule XV" in _DOC and "unless the person exercises the option" in _DOC
assert YEAR1_PRINCIPAL < TAX["principal_cap_shared"] < TAX["interest_cap_self_occupied"] < YEAR1_INTEREST

# ---------------------------------------------------------------- 6D (87): for scale: a square of 100 cells = all bank credit
S6D_HEAD = "HOUSING IN BANK CREDIT"
S6D_CELLS = round(HOUSING_SHARE_OF_BANK_CREDIT * 100)                           # 15 cells of 100
S6D_ALL = ("GROSS BANK CREDIT · 100 CELLS", f"₹{BANK_CREDIT_SEP_2026 * CRORE / LAKH_CRORE:.1f} LAKH CRORE")
S6D_CELL = f"1 CELL ≈ ₹{BANK_CREDIT_SEP_2026 * CRORE / LAKH_CRORE / 100:.1f} LAKH CRORE"
S6D_HOUSING = ("HOUSING LOANS · BANKS", f"₹{BANK_HOUSING[date(2026, 9, 30)] * CRORE / LAKH_CRORE:.2f} LAKH CRORE")
S6D_SHARE = ("ABOUT 15 CELLS", "TWO RBI RETURNS: APPROXIMATE")
S6D_GROWTH = f"+{BANK_HOUSING_YOY_SEP_2026}% IN A YEAR · TO 30 SEP 2026"
S6D_SRC = SRC_CREDIT
S6D_SRC2 = "RBI BULLETIN · 25 NOV 2026 · TABLE 15"
assert S6D_CELLS == 15 and S6D_ALL[1] == "₹229.9 LAKH CRORE" and S6D_HOUSING[1] == "₹34.92 LAKH CRORE"
assert S6D_CELL == "1 CELL ≈ ₹2.3 LAKH CRORE" and S6D_GROWTH == "+11.5% IN A YEAR · TO 30 SEP 2026"
assert "so shares across the two are" in _DOC and "Table 15" in _DOC and "dated 25 Nov 2026" in _DOC and S6["share"] == S6D_CELLS

# ---------------------------------------------------------------- 6E / 6F (88-92): five habits, not instructions (re-worded)
S6E_HEAD = "FIVE HABITS"
S6E_HONEST = (EDUCATION, NO_LENDER)
S6E_H1 = "1 · READ THE KFS"
S6E_KFS_TITLE = "KFS"
S6E_KFS_SUB = "A GENERIC FORM · NO BANK"
S6E_KFS_ROWS = [_q("Annual Percentage Rate (APR)"), _q("Total Interest Amount to be charged"), _q("during the entire tenor of the loan")]
S6E_KFS_VALUE = lakh(TOTAL_INTEREST)                                             # ₹54.1 LAKH (the example; lands on "total")
S6E_KFS_NOTE = ("RECREATION · REAL WORDS: THE RBI'S KFS TEMPLATE", f"{ILLUSTRATION}: THE EXAMPLE'S FIGURE · NO LOGO")
S6E_KFS_RULE = f"KFS: NEW RETAIL TERM LOANS FROM {dmy(KFS_FROM)} · RBI"
S6E_H2 = "2 · KNOW THE TERMS"
S6E_TERMS = (("BENCHMARK", "E.G. THE REPO RATE"), ("SPREAD", "SET AT SANCTION"), ("RESET DATES", "EBLR: 3 MONTHS AT MOST"))
S6F_H3 = "3 · A QUESTION, IN WRITING"
S6F_Q = ("IN WRITING", ("EMI UP, OR MORE EMIs?", "COST OF EACH?"))
S6F_H4 = "4 · CHECK THE STATEMENT"
S6F_H5 = "5 · PREPAYING: APPLIED HOW?"
S6F_OPTS = ("SMALLER EMI?", "SHORTER LOAN?")
assert " ".join(S6E_KFS_ROWS[1:]) == "Total Interest Amount to be charged during the entire tenor of the loan"
assert S6E_KFS_VALUE == "₹54.1 LAKH" and S6E_KFS_RULE == "KFS: NEW RETAIL TERM LOANS FROM 1 OCT 2024 · RBI"
assert "all new retail and MSME term loans sanctioned on or after October 1, 2024" in _DOC
assert EBLR_RULE["reset_max_months"] == 3 and S6E_TERMS[2][1] == "EBLR: 3 MONTHS AT MOST"

# ---------------------------------------------------------------- the finale (93-94): 1A's two bars, the three levers; closing rows
S7_BORROWED = (A_BORROWED["head"], A_BORROWED["fig"])                            # BORROWED · ₹50 LAKH (lands on "borrowed")
S7_REPAID = (A_REPAID["head"], A_REPAID["fig"])                                  # REPAID · ₹1.04 CRORE (lands on "paid")
S7_LEVERS = ("RATE", "TENURE", "PAYING EARLY")                                  # lit on "rate", "tenure", "rupee"
S7_NOTE = f"{ILLUSTRATION} · {YEARS} YEARS · {PCT} · {COMPUTED}"
END_ROWS = (EDUCATION, NO_LENDER, "THE LOAN IS AN ILLUSTRATION · RATES AND TAX RULES CHANGE")
assert S7_BORROWED == ("BORROWED", "₹50 LAKH") and S7_REPAID == ("REPAID", "₹1.04 CRORE")
assert END_ROWS[0] == "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE" and S7_NOTE == "ILLUSTRATION · 20 YEARS · 8.5% · COMPUTED"
# <<< STAGE-4 BLOCK END


# ======================================================================== (later stages: add your blocks ABOVE this line)
if __name__ == "__main__":
    print("L041_home_loan facts: every assert passed.")
    print(f"hook: {A_BORROWED} vs {A_REPAID} = {A_TIMES}; interest {A_INT_PART['fig']}; 10 yrs paid {B_PAID_FIG}, owed {B_OWED_FIG}")
    print(f"unit: {UNIT_TREAD} ({UNIT_TREAD_SUB}); EMI 1 {D1_INT}+{D1_PRIN}; EMI 2 {D2_INT}+{D2_PRIN}; {F_CROSS}; {F_HALF}")
    for n, c in CHAPTERS.items():
        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))
