# L030_upi: sources

Research for the long film L030_upi (airs Wed 13 Jan 2027, 23:30 IST). Checked 27 Dec 2026 (UTC).
Figures and asserts live in `pipeline/specs/L030_upi_research.py`. The tags below match its docstring.

**READ** means the page or PDF was opened on 27 Dec 2026 and the figure was read there. **SECOND** means the figure
was seen only second-hand: in a news report quoting the source, in a search-result snippet, or in a third-party copy.
npci.org.in, pib.gov.in, business-standard.com and investor.aciworldwide.com refused automated fetches (403, or a
JavaScript shell with no data). So NPCI's own monthly-statistics and app-wise pages were never read directly.

## Primary documents (READ)

- **[PIB26]** PIB Research, "UPI: Transforming India's Payment Landscape", 24 Aug 2026.
  https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/aug/doc2026824968201.pdf
  Taken: pilot in Apr 2016 with 21 member banks; public rollout Aug 2016; BHIM Dec 2016; 1 billion a month first in
  Oct 2019; 5 billion a month in Mar 2022; ~70% of digital payments in FY 2023-24; FY17 to FY26 volume "2 crore" to
  "over 24,162 crore", value ₹0.07 to ~₹314 lakh crore; Jul 2026: 741 live banks, 2,365.8 crore transactions,
  ₹29.87 lakh crore; two-factor authentication; Aadhaar face authentication for UPI PIN (2025); live in 11 foreign
  countries. Its "~49% ... highlighted by the IMF" attribution is not in the IMF note (see LEFT_OUT).
- **[PIB25]** PIB / Ministry of Finance, "₹1,500 Cr Incentive Scheme for Low-Value BHIM-UPI Transactions",
  24 Mar 2025. https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/mar/doc2025324525401.pdf
  Taken: ₹1,500 crore for FY 2024-25; 0.15% on small-merchant P2M up to ₹2,000; debit-card MDR up to 0.90% (RBI);
  UPI P2M MDR up to 0.30% (NPCI); zero MDR on RuPay debit and BHIM-UPI since Jan 2020 (PSS Act s.10A, IT Act s.269SU);
  how the incentive is paid and shared; the 80/10/10 payout rules (declines < 0.75%, uptime > 99.5%); feature list
  (single-click 2FA, virtual addresses, QR codes, one app for many bank accounts).
- **[RBI-PSI]** RBI Bulletin, "Payment System Indicators" (Table 45; Table 43 before 2026). The data are provisional.
  Pages read: Id 24640 (25 Nov 2026), 24569 (23 Oct 2026), 24427 (25 Aug 2026), 24355 (22 Jul 2026), 23306
  (19 Mar 2025), 22978 (21 Oct 2024), 21840 (22 May 2023), 20307 (17 May 2021), 18981 (14 May 2020), 16714
  (10 Jan 2017). URL pattern: https://www.rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=24640
  Taken: monthly UPI volume (lakh) and value (₹ crore) for Feb-Mar 2020, Feb-Mar 2021, Mar 2022, Feb-Mar 2023,
  Aug 2023, Jan/Jul/Aug/Dec 2024, Jan/May/Jun/Aug/Sep 2025, Apr-Sep 2026; FY totals for FY21, FY23, FY24 and FY26;
  total digital payments (for UPI's share); UPI QR codes (static only); PoS terminals. The Jan 2017 table has no UPI
  row, but gives PoS terminals (13,85,668 in 2015-16; 15,89,263 in Nov 2016), IMPS 2015-16 (220.81 mn) and debit-card
  use at ATMs vs PoS (8,073.39 mn vs 1,173.61 mn).
- **[RBI-ATM16]** RBI, "ATM & Card Statistics for March 2016". https://rbi.org.in/Scripts/ATMView.aspx?atmid=61
  Taken: PoS terminals 1,385,342 online + 326 offline; 66.18 crore debit cards; 2.45 crore credit cards.
- **[RBI-CP16]** RBI, "Concept Paper on Card Acceptance Infrastructure", 8 Mar 2016.
  https://rbi.org.in/scripts/PublicationReportDetails.aspx?ID=840
  Taken: 1,245,447 PoS machines (end-Dec 2015); ATMs account for nearly 90% of debit-card use; 6.7 card transactions
  per person in India vs 14.4 in China.
- **[RBI-AR17]** RBI Annual Report 2016-17, ch. VIII "Currency Management" and ch. IX "Payment and Settlement
  Systems", 30 Aug 2017. https://rbi.org.in/Scripts/AnnualReportPublications.aspx?Id=1208 and ...?Id=1209
  Taken: "nearly 86 per cent of value of notes in circulation on November 8, 2016" withdrawn; NPCI approved to go
  live with UPI that year; the less-cash push "received an impetus".
- **[RBI-PP19]** RBI, "Policy Paper on Authorisation of New Retail Payment Systems", 21 Jan 2019.
  https://rbi.org.in/scripts/PublicationReportDetails.aspx?ID=918
  Taken: NPCI is a "Not for Profit" company set up in Dec 2008 as an umbrella body for retail payments, with the
  guidance and support of the RBI and the Indian Banks' Association; 129 banks on UPI (Annex II).
- **[RBI-PSR25]** RBI, "Payment System Report", Dec 2025 (H2 2025).
  https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=23813
  Taken: UPI 85.5% of volume and 9.5% of value in H2 2025; CY2021 to CY2025: 3,873 to 22,828 crore transactions, ₹72
  to ₹300 lakh crore, average ₹1,848 to ₹1,313; PayNow link since Feb 2023; list of countries with UPI QR.
- **[NPCI-MDR]** NPCI, "Merchant Discount Rate (MDR) on Select UPI (P2M) Transactions: FAQs", 15 Sep 2026, read in
  a third-party copy of the PDF:
  https://flattrade.in/kosh/wp-content/uploads/2026/09/FAQs-Merchant-Discount-Rate-MDR-on-Select-UPI-P2M-Transactions_0-1.pdf
  Taken: Q2 (P2M up to ₹2,000 is more than 95% of P2M volume); Q3 (0.4% above ₹2,000, capped at ₹300 from ₹75,000);
  Q4 (debit-card MDR capped at 0.90%); Q5 (start 15 Oct 2026); Q10 (industry estimates of about ₹20,000 crore a year
  to maintain UPI); Q13 (11 countries); Q14 (Aug 2026: 2,451 crore transactions, ₹29.9 lakh crore); Q15/Q16 (free
  for consumers and P2P); Q24 (P2PM small merchants, up to ₹1 lakh a month, keep zero MDR); Q33 (flat ₹5 for railways,
  telecom, insurance and fuel); Q35 (₹12 on ₹3,000; ₹200 on ₹50,000; ₹300 cap).
- **[MIB21]** Ministry of Information & Broadcasting brochure, "Rise of a New Era in Digital Payments" (c. 2021).
  https://static.pib.gov.in/WriteReadData/userfiles/UPI.pdf
  Taken from the table only: UPI volume and value for FY17 to FY21 (FY17: 179 lakh, ₹6,947 crore). The brochure's
  promotional text was not used.
- **[IMF25]** IMF Fintech Note 2025/004, "Growing Retail Digital Payments: The Value of Interoperability",
  25 Jun 2025 (Copestake, Kirti, Martinez Peria).
  https://www.imf.org/en/publications/fintech-notes/issues/2025/06/25/growing-retail-digital-payments-the-value-of-interoperability-567814
  (text read at https://www.imf.org/-/media/files/publications/ftn063/2025/english/ftnea2025004.pdf.md)
  Taken: more than 18 billion a month (Mar 2025); more than 600 banks and 200 apps; free push/pull payments
  identified by a unique virtual ID; money stays in bank accounts; built on IMPS; the demonetisation shock raised
  demand for non-cash payments, and users chose interoperable UPI; mobile data cost fell about 96% in the mid-2010s;
  "India now makes faster payments than any other country" (citing ACI 2023).
- **[IMFFD]** IMF Finance & Development, "India's Frictionless Payments", 3 Sep 2025.
  https://www.imf.org/en/publications/fandd/issues/2025/09/indias-frictionless-payments-maria-peria
  Taken: "largest real-time payment system in the world by volume", more than 19 billion a month; demonetisation
  pushed users to try digital payments; over 95% of UPI transactions start in three apps; "affordable mobile internet"
  as an enabler.
- **[IMF23]** IMF Working Paper WP/23/78, "Stacking up the Benefits: Lessons from India's Digital Journey",
  31 Mar 2023.
  https://www.imf.org/en/publications/wp/issues/2023/03/31/stacking-up-the-benefits-lessons-from-indias-digital-journey-531692
  (text read at https://www.imf.org/-/media/files/publications/wp/2023/english/wpiea2023078-print-pdf.pdf.md)
  Taken: a new operator's entry in 2016 cut mobile data costs by 90%; "Reliance Jio's launch was enabled by the
  adoption of eKYC"; the three India Stack layers; UPI was 68% of payment transactions by volume (at that date).
- **[ACI24]** ACI Worldwide, "2024 Prime Time for Real-Time", executive-summary infographic (Apr 2024).
  https://www.aciworldwide.com/wp-content/uploads/2024/04/Prime-Time-2024-Executive-Summary-Infographic.pdf
  Taken: India 129.3B real-time transactions in 2023; global 266.2B; 84% of India's electronic transactions are
  real-time. The press release (29-30 Apr 2024, Business Wire, syndicated verbatim by DutchNews) adds: "49% of all
  real-time transactions worldwide were made in India".
  https://www.dutchnews.nl/businesswire/global-real-time-payments-growth-sustainable-as-new-use-cases-push-transactions-to-record-highs-aci-worldwide-report/
- **[ACI23]** ACI Worldwide press release for "Prime Time for Real-Time 2023", 28-29 Mar 2023, syndicated verbatim by
  CXOToday.
  https://cxotoday.com/press-release/worlds-major-economies-playing-catch-up-as-widespread-adoption-drives-global-real-time-payments-growth-aci-worldwide-report/
  Taken: India 46% of global real-time transactions in 2022; India 89.5B; global 195.0B; Brazil 29.2B (15%).
- **[MAS23]** Monetary Authority of Singapore, "Launch of Real-Time Payments between Singapore and India",
  21 Feb 2023. https://www.mas.gov.sg/news/media-releases/2023/launch-of-real-time-payments-between-singapore-and-india
  Taken: PayNow-UPI linkage launched by MAS and RBI on 21 Feb 2023; the first such linkage on cloud infrastructure;
  limits at launch (SGD 200 per transaction, SGD 500 a day for selected DBS customers).
- **[RIL16]** Reliance Industries media release, 2 Sep 2016.
  https://www.ril.com/sites/default/files/2023-01/Media-Release-JIO-02092016.pdf
  Taken: Jio services start 5 Sep 2016 in all 22 service areas.

## Government statements reported by the public broadcaster (READ as reports)

- **[AIR-10Y]** News On AIR, "UPI emerges as world's largest real-time payments platform", 1 May 2026.
  https://newsonair.gov.in/upi-emerges-as-worlds-largest-real-time-payments-platform/
  Taken: launch 11 Apr 2016; 85% of India's digital payment volume; 86% of merchant transactions below ₹500; about
  66 crore transactions a day; 2,000 crore a month first in Aug 2025; 2,264 crore in Mar 2026. Its "373 transactions
  in its first month" conflicts with other reports and is not used.
- **[AIR-USERS]** News On AIR, 21 Jul 2026: written Lok Sabha reply by the Minister of State for Finance, "nearly
  55.49 crore users have onboarded on UPI as of June this year".
  https://newsonair.gov.in/government-says-nearly-55-49-crore-users-onboarded-on-upi-as-of-june/
- **[RBI-PSR26]** News On AIR, 30 Nov 2026, on the RBI Payment Systems Report for H1 2026 (SECOND: the RBI report
  itself was not opened). https://newsonair.gov.in/upi-continues-to-dominate-indias-digital-payment-ecosystem-rbi/
  Taken: UPI 86.7% of volume and 9.6% of value; 13,300 crore transactions worth ₹172.6 lakh crore in Jan-Jun 2026;
  average ₹1,297.
- **[OUT25]** News On AIR, 12 Apr 2025: NPCI said UPI transactions were "being declined partially due to some
  intermittent technical issues".
  https://www.newsonair.gov.in/upi-transactions-are-being-declined-partially-due-to-some-intermittent-technical-issues-says-npci
  Greater Kashmir, 12 Apr 2025: NPCI's X post ("intermittent technical issues, leading to partial UPI transaction
  declines"); the third disruption after 26 Mar and 2 Apr 2025.
  https://www.greaterkashmir.com/business/upi-faces-3rd-outage-in-less-than-a-fortnight-transactions-impacted/

## News reports used for NPCI, ministry and industry figures (READ as reports, so figures are SECOND)

- **[NPCI-M]** Business Today, "UPI in November: about 9,500 payments every second and a record 824 million a day",
  1 Dec 2026.
  https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01
  Inc42, "UPI Transactions Fall 2.9% MoM To 24.72 Bn In November", 1 Dec 2026.
  https://inc42.com/buzz/upi-transactions-fall-2-9-mom-to-24-72-bn-in-november/
  Taken: Nov 2026 24.72 bn, ₹31.13 lakh crore, 824 mn and ₹1,03,764 crore a day, up 21% and 18% on Nov 2025
  (₹26.32 lakh crore); Oct 2026 25.47 bn, ₹31.53 lakh crore, 822 mn a day.
- **[NPCI-APP]** Inc42, "Navi Gains UPI Market Share In November, Google Pay And Paytm Slip", 15 Dec 2026.
  https://inc42.com/buzz/navi-gains-upi-market-share-in-november-google-pay-and-paytm-slip/
  Taken: Nov 2026 volume shares: PhonePe 45.30%, Google Pay 31.68%, Paytm 7.90%, Navi 5.50%. Inc42, 1 Dec 2026
  (below): PhonePe and Google Pay together over 77% in Oct 2026, vs 85.1% in Oct 2024.
- **[NPCI16]** Business Today / PTI, "Unified Payments Interface goes live for 21 banks", 25 Aug 2016.
  https://www.businesstoday.in/technology/launch/story/unified-payments-interface-goes-live-for-21-banks-146194-2016-08-25
  Taken: UPI live for customers of 21 banks; the go-live thresholds; a soft launch by the RBI Governor in April.
- **[MoF26]** Free Press Journal, "UPI Transaction Volume Rises Nearly 13,000-Fold In A Decade To Over 24,162 Crore:
  Govt", 24 Aug 2026.
  https://www.freepressjournal.in/business/upi-transaction-volume-rises-nearly-13000-fold-in-a-decade-to-over-24162-crore-govt
  Business Today, "10 years of UPI", 24 Aug 2026.
  https://www.businesstoday.in/india/story/10-years-of-upi-transaction-value-surges-4000-fold-to-reach-rs314-lakh-crore-550975-2026-08-24
  Taken: FY17 1.78 crore to FY26 24,162 crore; banks 21, 44 (FY17) and 703 (FY26); 86% of P2M and 59% of P2P
  transactions below ₹500 (FY26); P2M 63% of volume, P2P 71% of value; "90,000 transactions in its debut month";
  volume CAGR 188%, value CAGR 155%.
- **[LS-FRAUD]** Free Press Journal, "UPI Fraud Hits Alarming Levels In FY27 ...", 21 Dec 2026.
  https://freepressjournal.in/business/upi-fraud-hits-alarming-levels-in-fy27-1945-lakh-cases-involving-over-1700-crore-reported
  Inc42, "UPI Frauds Cross FY26 Tally In Eight Months Of FY27", 21 Dec 2026.
  https://inc42.com/buzz/upi-frauds-cross-fy26-tally-in-eight-months-of-fy27/
  Taken: Ministry of Finance written reply in the Lok Sabha (21 Dec 2026): fraud cases and amounts for FY23-FY26 and
  Apr-Nov 2026; the safeguards listed.
- **[NPCI-MDR] status** Business Today, 15 Sep 2026 (0.4% from 15 Oct):
  https://www.businesstoday.in/personal-finance/story/upi-mdr-of-0-4-on-transactions-above-rs2000-from-october-15-what-you-need-to-know-555709-2026-09-15
  SCC Online, 16 Sep 2026 (the FAQ explained):
  https://www.scconline.com/blog/post/2026/09/16/npci-released-upi-mdr-faqs-explained/
  DT Next, 13 Oct 2026 (deferred "immediately post Diwali on a date to be notified separately"):
  https://www.dtnext.in/news/business/merchant-discount-rate-on-upi-transactions-deferred-no-new-date-announced
  Indian Startup News, 14 Nov 2026 (still on hold):
  https://indianstartupnews.com/news/mdr-on-upi-is-still-on-hold-but-npci-has-already-decided-how-part-of-it-will-be-spent-12806682
- **[NPCI-CAP]** Business Today, 31 Dec 2024 (deadline extended to 31 Dec 2026; cap first announced Nov 2020):
  https://www.businesstoday.in/tech-today/news/story/npci-extends-30-upi-market-share-cap-deadline-on-3rd-party-apps-to-december-2026-459171-2024-12-31
  Inc42, 31 Dec 2024 (NPCI circular wording; original deadline 31 Dec 2022, then 31 Dec 2024):
  https://inc42.com/buzz/npci-extends-deadline-for-30-market-cap-on-upi-apps-till-2026
  Inc42, 1 Dec 2026 (NPCI weighing a further delay; MDR timing uncertain; citing Business Standard):
  https://inc42.com/buzz/npci-likely-to-defer-upi-market-cap-deadline-amid-mdr-uncertainty-report/
  Free Press Journal, 10 Dec 2026 (a shorter extension considered; citing Moneycontrol):
  https://freepressjournal.in/business/npci-likely-to-extend-30-upi-market-share-cap-deadline-again
- **[NPCI-PPI]** Business Today, 29 Mar 2023: interchange of 0.5%-1.1% on wallet (PPI) merchant payments above
  ₹2,000 from 1 Apr 2023; customers not charged; a 15 bps wallet-loading charge.
  https://www.businesstoday.in/industry/banks/story/upi-payments-which-transactions-will-attract-npcis-11-interchange-fee-check-details-here-375271-2023-03-29
- **[BUD26]** Inc42, "Budget 2026: Centre Allocates INR 2K Cr Incentives For RuPay, UPI Transactions", 1 Feb 2026.
  https://inc42.com/?p=547197
  Taken: ₹2,000 crore for FY27; FY26 BE ₹437 crore, RE ₹2,196 crore; PCI's chairman expected "above INR 10,000 Cr".
- **[SCF26]** KNN India, 13 Aug 2026 (Standing Committee on Finance: "estimated industry operational cost of
  Rs 20,700 crore"; the incentive covers "around 11 per cent").
  https://knnindia.co.in/news/newsdetails/sectors/financefintech/govt-mulls-mdr-on-high-value-upi-transactions-tiered-incentives-for-upi-self-sustainability-finmin-tells-panel
  Outlook Business, 13 Aug 2026 (₹1.38 per transaction x ~15,000 crore P2M transactions; P2M previously carried up to
  0.30% MDR). https://www.outlookbusiness.com/economy-and-policy/20700-crore-upi-cost-vs-2000-crore-budget-govt-rethinks-payment-model
- **[PCI26]** Onmanorama, 8 Aug 2026: Payments Council of India statement (free for consumers since 2016; costs borne
  by banks and payment service providers).
  https://www.onmanorama.com/news/business/2026/08/08/upi-payments-to-remain-free-for-consumers-small-merchants-payments-council.html
- **[KT26]** Khaleej Times, 21 Sep 2026: an NPCI International presentation says UPI merchant payments are live in 11
  countries; RuPay acceptance in UAE, Mauritius, Nepal, Singapore, Maldives and Bhutan.
  https://khaleejtimes.com/uae/uae-among-countries-linked-to-indias-upi-and-rupay-network-as-digital-payments-expand-globally
- **[NPCI-MS]** Milestone months, from reports:
  Business Today, 31 Aug 2023 (10 bn first in Aug 2023):
  https://www.businesstoday.in/latest/economy/story/incredible-milestone-upi-transactions-cross-10-billion-mark-in-august-396448-2023-08-31
  Business Today, 1 Sep 2025 (20 bn first in Aug 2025; 20.01 bn, ₹24.85 lakh crore):
  https://www.businesstoday.in/latest/economy/story/upi-crosses-20-billion-monthly-transactions-for-first-time-in-august-value-hits-rs2485-lakh-crore-491955-2025-09-01

## Seen only in search-result snippets (not opened)

- NPCI press release, "UPI crosses 1 billion transactions in October 2019" (1 Nov 2019): 1.15 bn, ₹1.91 lakh crore,
  vs Sep 2019 0.96 bn / ₹1.61 lakh crore. Inc42: Sep 2019 955.02 mn, ₹1,61,456.56 crore.
  https://www.npci.org.in/PDF/npci/press-releases/2019/UPI%20crosses%201%20billion%20transactions%20in%20October%202019.pdf
  (blocked); https://inc42.com/buzz/upi-gets-its-festive-boost-with-1-15-bn-transactions-in-october
- Jul 2023: 9.96 bn, ₹15.34 lakh crore. Jul 2025: 19.47 bn (YourStory,
  https://yourstory.com/2025/08/upi-transactions-hit-record-high-of-1947b-in-july-npci). Oct 2025: 20.70 bn,
  ₹27.28 lakh crore (Entrackr, https://entrackr.com/news/upi-hits-all-time-high-of-207-bn-transactions-in-october-10612233).
  Nov 2025: 20.47 bn (Entrackr, https://entrackr.com/news/upi-processes-2047-bn-transactions-in-november-10827220).
  Dec 2025: 21.63 bn, ₹27.97 lakh crore (Business Standard,
  https://www.business-standard.com/industry/news/upi-ends-2025-strong-note-record-transactions-december-126010100687_1.html).
  Mar 2026: ₹29.53 lakh crore (Business Standard, 1 Apr 2026).
- Early months (approximate, reports of Jan-Feb 2017 citing NPCI / RBI data; outlets differ): Nov 2016 about 3 lakh
  transactions (~₹90 crore); Dec 2016 about 20 lakh (~₹700 crore); Jan 2017 about 42 lakh (~₹1,660 crore). From The
  Quint, BloombergQuint (24 Jan 2017), Medianama and Outlook Business ("Popularity of UPI soars"). First month (Aug
  2016) "less than 100,000 ... ~₹3 crore" (Business Standard, 2016).
- PIB Cabinet release, 19 Mar 2025 (PRID 2112874): incentive payouts FY22 ₹1,389 crore, FY23 ₹2,210 crore, FY24
  ₹3,631 crore (BHIM-UPI 957 / 1,802 / 3,268; RuPay 432 / 408 / 363). https://pib.gov.in/PressReleasePage.aspx?PRID=2112874
  (blocked; the same table is an image in [PIB25]). A Lok Sabha reply gives budgeted outlays of ₹1,300 / ₹2,600 /
  ₹3,500 crore for the same years.
- NPCI "About us" (blocked): incorporated Dec 2008; not-for-profit under Section 8 of the Companies Act 2013 (earlier
  Section 25 of the 1956 Act); ten promoter banks; shareholding "broad-based to 56 member banks" in 2016.
  https://www.npci.org.in/who-we-are/about-us
- RBI circular RBI/2019-20/111, 6 Dec 2019: NEFT 24x7 from 16 Dec 2019, with 48 half-hourly batches.
  https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11750
- CBDT Circular 32/2019 and Notification 105/2019 (30 Dec 2019): RuPay debit card, BHIM-UPI and BHIM-UPI QR are
  prescribed modes; no MDR from 1 Jan 2020 (taxguru summary,
  https://taxguru.in/income-tax/mandatory-e-payment-facilities-turnover-exceeds-50-crores.html; [PIB25] confirms).
- NPCI API limits from 1 Aug 2025 (50 balance checks a day per app, and more), from several outlets, e.g.
  https://www.onmanorama.com/news/business/2025/08/02/new-upi-rules-august-2025-daily-balance-check-auto-pay-limits.html
- Single-day records: 707 mn (2 Aug 2025, News On AIR 5 Aug 2025) and 754.37 mn (18 Oct 2025, Business Today 1 Nov
  2025). Not used (see LEFT_OUT).

## Figures seen only second-hand (summary)

- All NPCI monthly figures not in the RBI Bulletin: Aug-Dec 2016, Jan 2017, Sep-Oct 2019, Jul 2023, Jul and Oct-Dec
  2025, Mar 2026, **Oct 2026 and Nov 2026** (the latest month). RBI's Sep 2026 figure (READ) matches the NPCI-reported
  24.07 bn / ₹29.37 lakh crore within 0.1%.
- NPCI app-wise market shares (Nov 2026) and the 30% cap's status after 31 Dec 2024.
- The MDR deferral and its status (no date as of 10 Dec 2026).
- The PPI interchange circular (24 Mar 2023).
- Incentive payouts FY22-FY24 and the FY26-FY27 budget lines.
- The ₹20,700 crore cost estimate (Standing Committee) and its ₹1.38-per-transaction split.
- Fraud figures (Lok Sabha reply of 21 Dec 2026, via FPJ and Inc42).
- The H1 2026 RBI Payment Systems Report figures (via News On AIR).
- The Ministry of Finance's 10-year figures (86% of P2M under ₹500, 44 banks in FY17, 703 in FY26, "90,000 in the
  debut month").
- NPCI's legal form and 2016 shareholding.
- The 2025 outage dates other than 12 Apr 2025, and NPCI's API limits.
