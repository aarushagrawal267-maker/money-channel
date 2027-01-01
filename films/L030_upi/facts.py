"""L030_upi: every number the film shows or says (stage 1, 27 Dec 2026). READ THIS BEFORE ANY CHAPTER.

"How India's UPI Works: 800 Million Payments a Day". Long film, 16:9, 6 chapters + a finale, airs Wed 13 Jan 2027,
23:30 IST. A NEW topic (planned as L007_upi, never made). NO NEW RESEARCH: every fact, figure, date and quote comes from
pipeline/specs/L030_upi_research.py and pipeline/specs/L030_upi_sources.md (built by the researcher on 27 Dec 2026).

Layout of this file:
  1. this docstring: the film's honesty notes, then the research file's docstring VERBATIM (its sources, tag by tag)
  2. THE MODEL BLOCK: lines 185-598 of pipeline/specs/L030_upi_research.py copied VERBATIM (constants with their source
     comments, MONTHLY, ANNUAL, the derived values, every assert, TITLE_IDEA, TIME_SENSITIVE, LEFT_OUT, STORY). Checked with
     diff by stage 1. LATER STAGES NEVER EDIT IT.
  3. THE FILM BLOCK (stage 1): the time-sensitive STATUS constants (the only lines a coordinator may update), formatters,
     every on-screen string of chapter 1, the voice's figures for chapters 2-6 (asserted now, so later stages only lay
     them out), the source labels, CHAPTERS (J signs), PAYOFF (U signs), DISCLAIMER, LEGEND.
  4. Later stages ADD their own blocks at the END (never inside 2 or 3).
`python3 films/L030_upi/facts.py` re-runs every assert and prints a summary.

HONESTY NOTES (the brief, 27 Dec 2026; keep them in every chapter)
- SECOND figures (seen in press reports of NPCI data, not on NPCI's own page: Oct and Nov 2026, the app shares, the fraud
  reply, the incentive payouts, the 2016 months...) are said "as reported" / "about", or shown with REPORTED in small type.
  The 2016 monthly figures are approximate: "about", never decimals.
- The average is not the peak: "about 9,500 payments a second, on average". There is NO peak figure.
- The 46% / 49% world real-time shares are ACI WORLDWIDE's (2022, 2023): attribute them to ACI, not the IMF.
- The ₹20,000 crore running cost is an INDUSTRY ESTIMATE cited by NPCI (its MDR FAQ, 15 Sep 2026): say so.
- Fraud figures come from a government (Ministry of Finance) written reply in the Lok Sabha, 21 Dec 2026, as reported:
  keep them calm and in proportion (about ₹4 per ₹1 lakh paid), no scare framing.
- TWO FACTS CAN CHANGE BEFORE 13 JAN 2027. The voice says only what stays true; the CURRENT STATUS is ON SCREEN ONLY, from
  FEE_STATUS / CAP_STATUS / STATUS_AS_OF below. The owner's coordinator re-checks them before the final render and upload.
  * the 0.4% shop fee on UPI payments above ₹2,000 (cap ₹300; small shops exempt; shops pay, customers don't): announced
    15 Sep 2026, put on hold 13 Oct 2026. Never say it is coming or not coming.
  * the 30% cap on any one app's share: first announced Nov 2020; deadline 31 Dec 2022, extended to 31 Dec 2024, then to
    31 Dec 2026 (sources.md [NPCI-CAP], Inc42 31 Dec 2024: "original deadline 31 Dec 2022, then 31 Dec 2024"), so "pushed
    back more than once" is supported; a further extension was being weighed (Inc42 1 Dec, FPJ 10 Dec 2026).
- NO POLITICS: demonetisation (8 Nov 2016) is a dated fact with RBI's figure (nearly 86% of the value of notes in
  circulation) and the IMF's documented effect on non-cash payments. No praise or blame; no politician named or shown.
- NO ENDORSEMENTS: apps (PhonePe, Google Pay, Paytm) and banks named in plain type only; no app, UPI, NPCI, RuPay, BHIM or
  bank logo drawn. Credited real photos showing QR stickers or signage are fine. Recreations (a QR sticker, a phone
  screen, a directory card) are labelled RECREATION / EXAMPLE; generic screens only.
- "For education only. Not financial advice." "Not affiliated with NPCI or any app or bank."
- Money stays in ₹ (no exchange-rate source was opened): lakh = 100,000; crore = 10 million; lakh crore = trillion.

================================================================ THE RESEARCH FILE'S DOCSTRING (verbatim)
Research for long film L030_upi (7-9 min, airs Wed 13 Jan 2027, 23:30 IST). Fact base only: no script.

Planned as L007_upi ("How India Built a Free Payment System Used 20 Billion Times a Month", never written).
The script and film agents must use these figures and must not go beyond them. Researched 2026-12-27 (UTC).

Units: 1 lakh = 1e5, 1 crore = 1e7, 1 lakh crore = 1e12 (= ₹1 trillion). Volumes are counts of transactions.
READ   = the page / PDF was opened today and the figure read there.
SECOND = seen only second-hand: a news report quoting the source, a search-result snippet, or a third-party copy.
npci.org.in, pib.gov.in, business-standard.com and the ACI investor site refuse automated fetches (403 / JS shell),
so every NPCI monthly figure from Oct 2026 and Nov 2026 is SECOND (NPCI data as reported). The RBI Bulletin's
"Payment System Indicators" table (READ) carries UPI by month up to Sep 2026 and is used wherever it exists.

Sources (tag, date, what was taken):
  [PIB26] PIB Research, "UPI: Transforming India's Payment Landscape" (24 Aug 2026), static.pib.gov.in PDF. READ.
          pilot "in April 2016 with 21 member banks"; "In August 2016, it was rolled out to the public"; BHIM app
          "launched in December 2016"; "UPI crossed the milestone of one billion transactions in a month in October
          2019"; "crossed 5 billion monthly transactions in March 2022"; "UPI accounted for ~70% of India's digital
          payment transactions during FY 2023-24"; FY 2016-17 -> FY 2025-26 annual volume "2 crore" -> "over 24,162
          crore" ("~12,000-fold"), value "₹0.07 lakh crore to ~₹314 lakh crore" ("more than 4,000-fold"); July 2026:
          "741 live banks", "2,365.8 crore transactions", "₹29.87 lakh crore"; "Uses two-factor authentication and
          end-to-end encryption"; 2025: "Aadhaar-based Face Authentication simplified UPI PIN onboarding"; "UPI is live
          in 11 foreign countries for UPI Acceptance and/or Cross Border Remittances" (Bhutan, Nepal, Singapore, UAE,
          France, Sri Lanka, Mauritius, Qatar + Cambodia Jun 2026, Greece Jun 2026 remittances, Maldives 30 Jul 2026).
          It also says "As of 2024, UPI accounted for ~49% of global real-time payment transaction volume ...
          highlighted by the IMF" (the IMF note does not state 49%; the figure is ACI's for 2023, see [ACI24]).
  [PIB25] PIB / Ministry of Finance backgrounder "₹1,500 Cr Incentive Scheme for Low-Value BHIM-UPI Transactions"
          (24 Mar 2025), static.pib.gov.in PDF. READ. ₹1,500 crore for FY 2024-25 (1 Apr 2024 - 31 Mar 2025);
          0.15% incentive on P2M up to ₹2,000 to small merchants; "As per RBI, MDR of up to 0.90% ... for debit
          cards"; "As per NPCI, MDR of up to 0.30% is applicable for UPI P2M" (the pre-2020 cap); "Since January 2020
          ... MDR has been made zero for RuPay Debit Card and BHIM-UPI transactions through amendments in Section 10A
          of the Payments and Settlement Systems Act, 2007 and Section 269SU of the Income-tax Act, 1961"; incentive
          "paid by the Government to the Acquiring Bank ... then shared among ... Issuer Bank ..., Payment Service
          Provider Bank ... and App Providers"; 80% paid unconditionally, 10% only if technical declines < 0.75%,
          10% only if uptime > 99.5%; features "Single Click 2FA", "Virtual Addresses", "QR Code Payments", "One
          mobile app to access multiple bank accounts"; "UPI is now operational in seven countries" (Mar 2025).
  [PIB25T] PIB Cabinet release, 19 Mar 2025 (PRID 2112874), payout table (an image in the PDF). SECOND (search
          snippet; Deccan Herald has the same): payouts FY 2021-22 ₹1,389 cr, FY 2022-23 ₹2,210 cr, FY 2023-24
          ₹3,631 cr (BHIM-UPI 957 / 1,802 / 3,268; RuPay 432 / 408 / 363). Budgeted outlays per a Lok Sabha reply:
          ₹1,300 / ₹2,600 / ₹3,500 cr (SECOND).
  [RBI-PSI] RBI Bulletin, "Payment System Indicators" (Table 45; Table 43 before 2026). READ, provisional data.
          Volume in lakh, value in ₹ crore. Ids 24640 (25 Nov 2026: Sep 2025, Aug 2026, Sep 2026), 24569 (23 Oct
          2026: Aug 2025, Jul 2026, Aug 2026), 24427 (25 Aug 2026: Jun 2025, May 2026, Jun 2026, FY 2025-26),
          24355 (22 Jul 2026: May 2025, Apr 2026, May 2026), 23306 (19 Mar 2025: Jan 2024, Dec 2024, Jan 2025,
          FY 2023-24), 22978 (21 Oct 2024: Aug 2023, Jul 2024, Aug 2024), 21840 (22 May 2023: Mar 2022, Feb 2023,
          Mar 2023, FY 2022-23), 20307 (17 May 2021: Mar 2020, Feb 2021, Mar 2021, FY 2020-21), 18981 (14 May
          2020: Feb 2020, Mar 2020; UPI rows start Nov 2019), 16714 (10 Jan 2017: no UPI row; PoS terminals,
          IMPS, debit-card use at ATMs vs PoS in 2015-16). Also UPI QR (static codes only) and PoS counts.
          URL pattern https://www.rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=<id>
  [RBI-ATM16] RBI, "ATM & Card Statistics for March 2016". READ. PoS terminals 1,385,342 online + 326 offline;
          debit cards 661,824,092; credit cards 24,505,219.
  [RBI-CP16] RBI, "Concept Paper on Card Acceptance Infrastructure" (8 Mar 2016). READ. "POS machines had
          increased to 1,245,447" (end-Dec 2015); debit-card use at ATMs "nearly 90%" of debit-card transactions;
          card transactions "per inhabitant in India is 6.7" vs China 14.4, Korea 260.8.
  [RBI-AR17] RBI Annual Report 2016-17, ch. VIII and IX (30 Aug 2017). READ. "withdrawal of legal tender character
          of nearly 86 per cent of value of notes in circulation on November 8, 2016"; "NPCI was given approval to go
          live for UPI during the year"; the less-cash push "received an impetus" after the SBN withdrawal.
  [RBI-PP19] RBI, "Policy Paper on Authorisation of New Retail Payment Systems" (21 Jan 2019). READ. "NPCI, a 'Not
          for Profit' company, was set up in December 2008 ... as an umbrella organisation for retail payment systems
          in India ... with the guidance and support of the Reserve Bank and the Indian Banks' Association (IBA)";
          129 banks were UPI participants (Annex II).
  [RBI-PSR25] RBI, "Payment System Report" (Dec 2025, H2 2025). READ. UPI 85.5% of transaction volume and 9.5% of
          value in H2 2025; CY 2021 -> CY 2025: 3,873 -> 22,828 crore transactions, ₹72 -> ₹300 lakh crore, average
          ticket ₹1,848 -> ₹1,313; UPI-PayNow linkage since Feb 2023; UPI QR payments in Bhutan, France, Mauritius,
          Nepal, Qatar, Singapore, Sri Lanka, UAE.
  [RBI-PSR26] RBI, "Payment Systems Report" for H1 2026 (released 30 Nov 2026), via News On AIR (30 Nov 2026).
          SECOND. UPI 86.7% of payment volume, 9.6% of value; 13,300 crore transactions, ₹172.6 lakh crore in
          Jan-Jun 2026; average ₹1,297 (2026).
  [RBI-NEFT] RBI circular RBI/2019-20/111 (6 Dec 2019): NEFT available 24x7 from 16 Dec 2019 (before that, batches
          in banking hours). SECOND (search snippet of the RBI page).
  [NPCI-M] NPCI monthly UPI data, Oct 2026 and Nov 2026, as reported by Business Today ("UPI in November: about
          9,500 payments every second", 1 Dec 2026) and Inc42 (1 Dec 2026). SECOND (both READ): Nov 2026 24.72 bn
          transactions, ₹31.13 lakh crore, 824 mn a day, ₹1,03,764 crore a day, +21% volume and +18% value YoY;
          Oct 2026 25.47 bn, ₹31.53 lakh crore, 822 mn a day, ₹1,01,707 crore a day (record month); Nov 2025
          ₹26.32 lakh crore. Business Today's own arithmetic: "roughly 9,500 every second", average ₹1,259.
  [NPCI-APP] NPCI app-wise UPI data for Nov 2026, as reported by Inc42 ("Navi Gains UPI Market Share In
          November", 15 Dec 2026). SECOND: volume shares PhonePe 45.30%, Google Pay 31.68%, Paytm 7.90%, Navi 5.50%,
          super.money ~1.6%, BHIM 1.08%; Inc42 (1 Dec 2026): PhonePe + Google Pay "over 77%" in Oct 2026, vs 85.1%
          in Oct 2024.
  [NPCI-MS] NPCI milestone months, SECOND: Oct 2019 1.15 bn / ₹1.91 lakh crore vs Sep 2019 0.96 bn (NPCI press
          release 1 Nov 2019, via search snippet; Inc42 gives Sep 2019 as 955.02 mn); Jul 2023 9.96 bn (press); Aug
          2023 first month above 10 bn (Business Today 31 Aug 2023 et al.); Jul 2025 19.47 bn (YourStory); Aug 2025
          "crosses 20 billion monthly transactions for first time" 20.01 bn / ₹24.85 lakh crore (Business Today
          1 Sep 2025); Oct 2025 20.70 bn / ₹27.28 lakh crore; Dec 2025 21.63 bn / ₹27.97 lakh crore (Business
          Standard snippet); Mar 2026 2,264 crore (22.64 bn; News On AIR 1 May 2026) / ₹29.53 lakh crore (Business Standard snippet).
  [EARLY] The first months, all SECOND and approximate: debut month "a modest 90,000 transactions" (Business Today,
          24 Aug 2026, on the Ministry of Finance's 10-year figures); Nov 2016 about 3 lakh transactions, about ₹90
          crore; Dec 2016 about 20 lakh (2 million), about ₹700 crore; Jan 2017 about 42 lakh, about ₹1,660 crore
          (press reports of Jan-Feb 2017 citing NPCI / RBI data, via search snippets; outlets differ, and early data
          were provisional). News On AIR (1 May 2026) instead says "just 373 transactions in its first month"
          (probably the Apr 2016 pilot): conflicting, not used.
  [AIR-10Y] News On AIR, "UPI emerges as world's largest real-time payments platform" (1 May 2026). READ. Launch
          date "April 11, 2016"; "UPI today accounts for 85% of India's digital payment volume"; "86% of merchant
          transactions below 500 rupees"; "around 66 crore transactions per day"; "Monthly volumes crossed the 2,000
          crore mark for the first time in August 2025"; "peaking at 2,264 crore transactions in March 2026".
  [NPCI16] NPCI, 25 Aug 2016: UPI live for customers of 21 banks; banks needed "1,000 pilot customers, 5,000
          transactions" and ~80% success rate to go live; RBI Governor announced the soft launch in April (Business
          Today / PTI, 25 Aug 2016). READ (secondary report of the NPCI statement).
  [MoF26] Ministry of Finance on 10 years of UPI (24 Aug 2026), via Free Press Journal and Business Today (both 24 Aug
          2026). SECOND: FY 2016-17 1.78 crore transactions -> FY 2025-26 24,162 crore; banks live 21 at launch, 44 in
          FY 2016-17, 703 by FY 2025-26; "About 86% of FY 2026 P2M transactions and 59% of P2P transactions were below
          Rs 500"; P2M 63% of volume, P2P 71% of value; record month Jul 2026 2,366 crore.
  [MIB21] Ministry of I&B brochure "Rise of a New Era in Digital Payments" (c. 2021), static.pib.gov.in/
          WriteReadData/userfiles/UPI.pdf. READ (table only): UPI FY 2016-17 179 lakh transactions, ₹6,947 crore;
          FY 2017-18 9,152 lakh / ₹1,09,832 cr; FY 2018-19 53,534 lakh / ₹8,76,970 cr; FY 2019-20 1,25,186 lakh /
          ₹21,31,730 cr; FY 2020-21 2,23,307 lakh / ₹41,03,653 cr.
  [AIR-USERS] News On AIR (21 Jul 2026): Minister of State for Finance, written Lok Sabha reply: "nearly 55.49 crore
          users have onboarded on UPI as of June this year". READ (public broadcaster report of the reply).
  [LS-FRAUD] Ministry of Finance, written reply in the Lok Sabha, 21 Dec 2026, as reported by Free Press Journal and
          Inc42 (21 Dec 2026). SECOND (both READ): UPI fraud cases / amount: FY23 2.38 lakh / ₹217.67 cr; FY24 13.42
          lakh / ₹1,086.97 cr; FY25 12.64 lakh / ₹980.92 cr; FY26 17.25 lakh / ₹1,300.43 cr; FY27 Apr-Nov 2026 19.45
          lakh / ₹1,701.29 cr. Safeguards listed: device binding, PIN-based two-factor authentication, daily limits,
          NPCI's AI/ML fraud monitoring for banks.
  [NPCI-MDR] NPCI, "FAQs: Merchant Discount Rate (MDR) on Select UPI (P2M) Transactions" (15 Sep 2026). READ via a
          third-party copy of the PDF (flattrade.in); also in the old spec 017_upi_free.py. Q2 P2M up to ₹2,000 is
          "more than 95% of the total volume of UPI (P2M) transactions"; Q3 0.4% on P2M above ₹2,000, capped at ₹300
          from ₹75,000; Q4 debit-card MDR "capped up to 0.90%"; Q5 from 15 Oct 2026; Q10 "Industry estimates
          indicate that maintaining UPI payment operations, server bandwidth, fraud prevention systems, and bank
          technical support costs around ~₹20,000 crore annually"; Q15/Q16 consumers and P2P stay free; Q24 small
          merchants (P2PM, up to ₹1 lakh a month) keep zero MDR; Q33 flat ₹5 for railways, telecom, insurance, fuel.
          Deferral: NPCI, 13 Oct 2026: "immediately post Diwali on a date to be notified separately" (DT Next, 13 Oct
          2026, READ). Still no date: Indian Startup News (14 Nov 2026), Inc42 (1 Dec 2026), Free Press Journal
          (10 Dec 2026), all READ.
  [NPCI-CAP] 30% volume cap on third-party apps: announced Nov 2020; NPCI on 31 Dec 2024: "the timeline for
          compliance of existing TPAPs who are exceeding the volume cap, is extended by two years", i.e. to 31 Dec
          2026 (Business Today and Inc42, 31 Dec 2024, READ). Status: Inc42 (1 Dec 2026, citing Business Standard)
          and Free Press Journal (10 Dec 2026, citing Moneycontrol): NPCI is considering a shorter further extension;
          no decision announced. SECOND.
  [NPCI-PPI] NPCI circular of 24 Mar 2023: from 1 Apr 2023 an interchange of up to 1.1% on UPI merchant payments
          above ₹2,000 made from prepaid wallets (PPIs), 0.5%-1.1% by merchant category; "no charge" to customers;
          wallet issuers pay 15 bps to the remitter bank on loads above ₹2,000 (Business Today, 29 Mar 2023, READ).
  [BUD26] Union Budget 2026-27 (1 Feb 2026), via Inc42 (1 Feb 2026, READ): incentive scheme for RuPay debit and
          low-value BHIM-UPI P2M: ₹2,000 cr for FY27; FY26 BE ₹437 cr, RE ₹2,196 cr. PCI's chairman said the
          industry "was expecting an incentive of above INR 10,000 Cr".
  [SCF26] Standing Committee on Finance (report tabled 12 Aug 2026), via KNN India and Outlook Business (13 Aug
          2026, READ): "estimated industry operational cost of Rs 20,700 crore"; the incentive "covers only around
          11 per cent of the industry's actual costs" (KNN). Outlook Business: the estimate is "₹1.38 per
          transaction" x "around 15,000 crore person-to-merchant transactions" in the previous year; UPI P2M
          "previously carried an MDR of up to 0.30%" before it was abolished from January 2020. SECOND.
  [PCI26] Payments Council of India statement on X (7 Aug 2026), via Onmanorama (8 Aug 2026, READ): "UPI has
          remained free for consumers since its launch in 2016"; costs of technology, cybersecurity, compliance,
          fraud prevention and support are borne by banks and payment service providers (no amount given).
  [ACI23] ACI Worldwide / GlobalData press release for "Prime Time for Real-Time 2023" (28-29 Mar 2023), syndicated
          verbatim by CXOToday (READ): "India accounted for 46% of all global real-time transactions in 2022";
          "89.5B transactions in 2022"; "195.0B real-time payments (RTP) transactions were recorded globally in 2022";
          Brazil 29.2B (15%), China 17.6B, Thailand 16.4B, South Korea 8B.
  [ACI24] ACI Worldwide "2024 Prime Time for Real-Time" executive-summary infographic (aciworldwide.com PDF, READ):
          India 129.3B real-time transactions in 2023; global 266.2B; "84% of all India's electronic transactions are
          real-time". Press release (29-30 Apr 2024, Business Wire via DutchNews, READ): "49% of all real-time
          transactions worldwide were made in India", Brazil 14%, Thailand 8%, China 7%, South Korea 3%.
          No 2025 edition (2024 data) was found.
  [IMF25] IMF Fintech Note 2025/004, "Growing Retail Digital Payments: The Value of Interoperability" (25 Jun 2025;
          Copestake, Kirti, Martinez Peria). READ (imf.org text): "UPI now processes more than 18 billion transactions
          per month (UPI volume as of March 2025)"; "more than 600 banks and more than 200 apps"; "End users execute
          free push (pay) and pull (receive) transactions identified by a unique virtual ID"; "Fintech firms can
          provide user-facing apps while funds remain in users' bank accounts"; built over IMPS; "The November 2016
          demonetization shock sharply increased demand for non-cash payment forms" and sampled users increasingly
          chose interoperable UPI; "The cost of mobile data fell by roughly 96 percent during the mid-2010s";
          "India now makes faster payments than any other country" (citing ACI 2023).
  [IMFFD] IMF Finance & Development, "India's Frictionless Payments" (3 Sep 2025; same authors). READ. "the largest
          real-time payment system in the world by volume, processing more than 19 billion transactions every month";
          "The 2016 banknote demonetization pushed many users to try digital payments"; "over 95 percent of UPI
          transactions are initiated using only three apps"; enablers include "affordable mobile internet".
  [IMF23] IMF Working Paper WP/23/78, "Stacking up the Benefits: Lessons from India's Digital Journey" (31 Mar 2023).
          READ. "Entry of a new network operator in 2016 lowered the cost of mobile data by 90 percent"; Box 2:
          "Reliance Jio's launch was enabled by the adoption of eKYC"; India Stack = identity (Aadhaar), payments
          (UPI, APB, AePS) and data (DigiLocker, Account Aggregator) layers; "UPI accounts for 68 percent of all
          payment transactions by volume" (at the paper's date).
  [RIL16] Reliance Industries media release (2 Sep 2016), ril.com PDF. READ. Jio services "from 5 September 2016"
          in all 22 service areas (also the source of the Jio Short, films/139_jio_100m_170_days).
  [MAS23] MAS media release "Launch of Real-Time Payments between Singapore and India" (21 Feb 2023). READ. PayNow-
          UPI linkage launched by MAS and RBI; "world's first real-time payment systems linkage to use a scalable
          cloud-based infrastructure"; DBS customers up to SGD 200 a transaction, SGD 500 a day at launch.
  [KT26] Khaleej Times (21 Sep 2026), citing an NPCI International presentation: "UPI merchant-payment capabilities
          are now live across 11 countries"; RuPay card acceptance listed for UAE, Mauritius, Nepal, Singapore,
          Maldives, Bhutan. SECOND.
  [OUT25] Outages: News On AIR (12 Apr 2025, READ): NPCI said UPI "transactions are being declined partially due to
          some intermittent technical issues"; Greater Kashmir (12 Apr 2025, READ) quotes NPCI's X post "NPCI is
          currently facing intermittent technical issues, leading to partial UPI transaction declines" and counts it
          the third disruption in under a fortnight (26 Mar, 2 Apr, 12 Apr 2025). NPCI published no root cause that
          we found. From 1 Aug 2025 NPCI capped balance checks at 50 a day per app, among other API limits, to cut
          peak load (several outlets, SECOND).
  [CBDT] CBDT Circular 32/2019 and Notification 105/2019 (30 Dec 2019): RuPay debit card, BHIM-UPI and BHIM-UPI QR
          as prescribed modes; no MDR on them from 1 Jan 2020 (taxguru summary, SECOND; [PIB25] confirms, READ).
"""

# ===================================================================================================================
# ======================= THE MODEL BLOCK: pipeline/specs/L030_upi_research.py lines 185-598, VERBATIM ========================
# ======================= (do not edit; later stages add their own blocks after the FILM BLOCK) ====================
# ===================================================================================================================
import math

LAKH, CRORE = 1e5, 1e7
LAKH_CRORE = LAKH * CRORE                      # ₹1 lakh crore = ₹1 trillion
BN, MN = 1e9, 1e6
assert LAKH_CRORE == 1e12

# ---------------------------------------------------------------- 1. origin
NPCI_SET_UP = "December 2008"                   # [RBI-PP19] 'Not for Profit' company, guidance of RBI + IBA
NPCI_STATUS = "not-for-profit company (Section 8, Companies Act 2013; earlier Section 25 of the 1956 Act)"  # NPCI site, SECOND
NPCI_PROMOTERS = 10                             # ten promoter banks at the start, SECOND (NPCI site via snippet)
NPCI_SHAREHOLDERS_2016 = 56                     # "broad-based to 56 member banks" in 2016, SECOND
PILOT_DATE = "11 Apr 2016"                      # [NPCI16] soft launch by the RBI Governor; [PIB26] "April 2016"
PILOT_BANKS = 21                                # [PIB26]
PUBLIC_LAUNCH = "25 Aug 2016"                   # [NPCI16]; [PIB26] "In August 2016"
LAUNCH_BANKS = 21                               # [NPCI16]
BHIM_LAUNCH = "Dec 2016"                        # [PIB26]
DEMONETISATION = "8 Nov 2016"                   # [RBI-AR17], [IMF25]
SBN_SHARE = 0.86                                # [RBI-AR17] "nearly 86 per cent of value of notes in circulation"
JIO_START = "5 Sep 2016"                        # [RIL16]
DATA_COST_FALL_2016 = 0.90                      # [IMF23] "new network operator in 2016 lowered the cost of mobile data by 90 percent"
ZERO_MDR_FROM = "1 Jan 2020"                    # [PIB25], [CBDT]
OLD_UPI_MDR_CAP = 0.0030                        # [PIB25] "As per NPCI, MDR of up to 0.30% ... UPI P2M"
DEBIT_MDR_CAP = 0.0090                          # [PIB25], [NPCI-MDR] Q4
NEFT_24X7_FROM = "16 Dec 2019"                  # [RBI-NEFT]

# before UPI [RBI-ATM16] [RBI-PSI 16714] [RBI-CP16]
POS_MAR2016 = 1_385_342 + 326                   # PoS terminals, March 2016 (online + offline)
POS_NOV2016 = 1_589_263                         # [RBI-PSI 16714]
DEBIT_CARDS_MAR2016 = 661_824_092
CREDIT_CARDS_MAR2016 = 24_505_219
DEBIT_ATM_FY16, DEBIT_POS_FY16 = 8_073.39 * MN, 1_173.61 * MN    # debit-card transactions 2015-16
IMPS_FY16 = 220.81 * MN                         # IMPS transactions in all of 2015-16
CARD_TXNS_PER_PERSON = 6.7                      # [RBI-CP16]
assert POS_MAR2016 == 1_385_668                 # the RBI Bulletin's 2015-16 figure

# ---------------------------------------------------------------- 3. the curve: monthly volume and value
def rbi(vol_lakh, val_cr, src):
    return dict(vol=vol_lakh * LAKH, val=val_cr * CRORE, src=src, hand="READ")


def rep(vol, val, src, approx=False):
    return dict(vol=vol, val=val, src=src, hand="SECOND", approx=approx)


MONTHLY = {   # "YYYY-MM": vol = transactions, val = ₹
    "2016-08": rep(0.09 * MN, None, "[EARLY] debut month 'a modest 90,000' (BT 24 Aug 2026)", approx=True),
    "2016-11": rep(3 * LAKH, 90 * CRORE, "[EARLY] ~3 lakh, ~₹90 cr", approx=True),
    "2016-12": rep(20 * LAKH, 700 * CRORE, "[EARLY] ~20 lakh, ~₹700 cr", approx=True),
    "2017-01": rep(42 * LAKH, 1_660 * CRORE, "[EARLY] ~42 lakh, ~₹1,660 cr", approx=True),
    "2019-09": rep(955.02 * MN, 1_61_456.56 * CRORE, "[NPCI-MS] Inc42 via snippet"),
    "2019-10": rep(1.15 * BN, 1.91 * LAKH_CRORE, "[NPCI-MS] NPCI PR 1 Nov 2019"),
    "2020-02": rbi(13_256.93, 2_22_517, "[RBI-PSI 18981]"),
    "2020-03": rbi(12_468.45, 2_06_462, "[RBI-PSI 20307]"),
    "2021-02": rbi(22_928.94, 4_25_063, "[RBI-PSI 20307]"),
    "2021-03": rbi(27_316.85, 5_04_886, "[RBI-PSI 20307]"),
    "2022-03": rbi(54_056.51, 9_60_582, "[RBI-PSI 21840]"),
    "2023-02": rbi(75_347.57, 12_35_847, "[RBI-PSI 21840]"),
    "2023-03": rbi(86_516.34, 14_04_951, "[RBI-PSI 21840]"),
    "2023-07": rep(9.96 * BN, 15.34 * LAKH_CRORE, "[NPCI-MS] press"),
    "2023-08": rbi(1_05_860.16, 15_76_537, "[RBI-PSI 22978]"),
    "2024-01": rbi(1_22_030.18, 18_41_084, "[RBI-PSI 23306]"),
    "2024-07": rbi(1_44_355.54, 20_64_292, "[RBI-PSI 22978]"),
    "2024-08": rbi(1_49_630.47, 20_60_736, "[RBI-PSI 22978]"),
    "2024-12": rbi(1_67_300.09, 23_24_700, "[RBI-PSI 23306]"),
    "2025-01": rbi(1_69_960.01, 23_48_037, "[RBI-PSI 23306]"),
    "2025-05": rbi(1_86_774.60, 25_14_297, "[RBI-PSI 24355]"),
    "2025-06": rbi(1_83_950.06, 24_03_931, "[RBI-PSI 24427]"),
    "2025-07": rep(19.47 * BN, None, "[NPCI-MS] YourStory"),
    "2025-08": rbi(2_00_083.10, 24_85_473, "[RBI-PSI 24569]"),
    "2025-09": rbi(1_96_334.33, 24_89_737, "[RBI-PSI 24640]"),
    "2025-10": rep(20.70 * BN, 27.28 * LAKH_CRORE, "[NPCI-MS]"),
    "2025-11": rep(20.47 * BN, 26.32 * LAKH_CRORE, "[NPCI-M] value READ in BT; volume via snippets"),
    "2025-12": rep(21.63 * BN, 27.97 * LAKH_CRORE, "[NPCI-MS] Business Standard snippet"),
    "2026-03": rep(22.64 * BN, 29.53 * LAKH_CRORE, "[NPCI-MS] volume News On AIR 1 May 2026; value BS snippet"),
    "2026-04": rbi(2_23_467.97, 29_02_988, "[RBI-PSI 24355]"),
    "2026-05": rbi(2_32_019.28, 29_90_424, "[RBI-PSI 24427]"),
    "2026-06": rbi(2_27_160.66, 28_92_139, "[RBI-PSI 24427]"),
    "2026-07": rbi(2_36_583.53, 29_87_880, "[RBI-PSI 24569]"),
    "2026-08": rbi(2_45_089.58, 29_82_356, "[RBI-PSI 24640]"),
    "2026-09": rbi(2_40_683.80, 29_37_397, "[RBI-PSI 24640]"),
    "2026-10": rep(25.47 * BN, 31.53 * LAKH_CRORE, "[NPCI-M] BT + Inc42, 1 Dec 2026"),
    "2026-11": rep(24.72 * BN, 31.13 * LAKH_CRORE, "[NPCI-M] BT + Inc42, 1 Dec 2026"),
}
LATEST = "2026-11"          # latest month of data (NPCI, released 1 Dec 2026). Dec 2026 data come out ~1 Jan 2027.
LATEST_RBI = "2026-09"      # latest month in the RBI Bulletin (25 Nov 2026)
DAYS = {"2026-10": 31, "2026-11": 30, "2026-09": 30}
DAILY_REPORTED = {"2026-10": (822 * MN, 1_01_707 * CRORE), "2026-11": (824 * MN, 1_03_764 * CRORE)}   # [NPCI-M]

# annual (financial years Apr-Mar)
ANNUAL = {
    "FY17": dict(vol=179 * LAKH, val=6_947 * CRORE, src="[MIB21] (MoF: 1.78 crore; PIB26: '2 crore', '₹0.07 lakh crore')"),
    "FY18": dict(vol=9_152 * LAKH, val=1_09_832 * CRORE, src="[MIB21]"),
    "FY19": dict(vol=53_534 * LAKH, val=8_76_970 * CRORE, src="[MIB21]"),
    "FY20": dict(vol=1_25_186 * LAKH, val=21_31_730 * CRORE, src="[MIB21]"),
    "FY21": dict(vol=2_23_306.64 * LAKH, val=41_03_658 * CRORE, src="[RBI-PSI 20307] ([MIB21] 2,23,307 / 41,03,653)"),
    "FY23": dict(vol=8_37_143.73 * LAKH, val=1_39_14_932 * CRORE, src="[RBI-PSI 21840]"),
    "FY24": dict(vol=13_11_294.68 * LAKH, val=1_99_95_086 * CRORE, src="[RBI-PSI 23306]"),
    "FY26": dict(vol=24_16_168.86 * LAKH, val=3_14_23_250 * CRORE, src="[RBI-PSI 24427]"),
}
CY = {2021: (3_873 * CRORE, 72 * LAKH_CRORE, 1_848), 2025: (22_828 * CRORE, 300 * LAKH_CRORE, 1_313)}   # [RBI-PSR25]
TOTAL_DIGITAL = {"FY26": 28_17_448.36 * LAKH, "2026-09": 2_75_343.24 * LAKH, "2026-08": 2_81_373.84 * LAKH,
                 "2025-09": 2_29_834.03 * LAKH}                           # [RBI-PSI] volume of all digital payments
TOTAL_DIGITAL_VAL_FY26 = 32_51_03_565 * CRORE                            # [RBI-PSI 24427]
TOTAL_PAYMENTS_2026_09 = 2_75_768.14 * LAKH
PSR_SHARE_H2_2025, PSR_SHARE_H1_2026 = 0.855, 0.867                      # [RBI-PSR25] READ, [RBI-PSR26] SECOND
PSR_VALUE_SHARE_H2_2025, PSR_VALUE_SHARE_H1_2026 = 0.095, 0.096
PSR_AVG_2026 = 1_297                                                     # [RBI-PSR26]

# ---------------------------------------------------------------- 7. everyday scale
UPI_QR = {"2021-03": 925.22 * LAKH, "2022-03": 1_727.34 * LAKH, "2023-03": 2_563.77 * LAKH,
          "2024-12": 6_334.39 * LAKH, "2026-03": 7_612.17 * LAKH, "2026-09": 8_855.05 * LAKH}   # [RBI-PSI] static codes
POS_SEP2026 = 104.19 * LAKH                                              # [RBI-PSI 24640]
BANKS = {"launch 2016": 21, "FY17": 44, "FY26": 703, "Jul 2026": 741}    # [NPCI16] [MoF26] [PIB26]
USERS_JUN2026 = 55.49 * CRORE                                            # [AIR-USERS] "onboarded", not unique/active
P2M_UNDER_500, P2P_UNDER_500 = 0.86, 0.59                                # [MoF26] FY26
P2M_UP_TO_2000 = 0.95                                                    # [NPCI-MDR] Q2 "more than 95%"
P2M_VOL_SHARE_FY26, P2P_VAL_SHARE_FY26 = 0.63, 0.71                      # [MoF26]
IMF_APPS, IMF_BANKS = 200, 600                                           # [IMF25] "more than", Mar 2025

# ---------------------------------------------------------------- 4/8. apps, cap, money
APP_SHARE_NOV26 = {"PhonePe": 0.4530, "Google Pay": 0.3168, "Paytm": 0.0790, "Navi": 0.0550}   # [NPCI-APP]
TOP2_OCT2024 = 0.851                                                     # [NPCI-APP] via Inc42
CAP = 0.30
CAP_ANNOUNCED, CAP_DEADLINE = "Nov 2020", "31 Dec 2026"                  # [NPCI-CAP]; status "as of 10 Dec 2026"
INCENTIVE_PAID = {"FY22": 1_389 * CRORE, "FY23": 2_210 * CRORE, "FY24": 3_631 * CRORE}           # [PIB25T]
INCENTIVE_PAID_UPI = {"FY22": 957 * CRORE, "FY23": 1_802 * CRORE, "FY24": 3_268 * CRORE}
INCENTIVE_PAID_RUPAY = {"FY22": 432 * CRORE, "FY23": 408 * CRORE, "FY24": 363 * CRORE}
INCENTIVE_OUTLAY = {"FY25": 1_500 * CRORE, "FY26 BE": 437 * CRORE, "FY26 RE": 2_196 * CRORE, "FY27 BE": 2_000 * CRORE}
INCENTIVE_RATE = 0.0015                                                  # [PIB25] 0.15% on P2M up to ₹2,000, small merchants
COST_NPCI_FAQ = 20_000 * CRORE                                           # [NPCI-MDR] Q10 industry estimate, a year
COST_SCF = 20_700 * CRORE                                                # [SCF26]
COST_PER_TXN_SCF, P2M_TXNS_SCF = 1.38, 15_000 * CRORE                    # [SCF26] via Outlook Business
PCI_HOPED_INCENTIVE = 10_000 * CRORE                                     # [BUD26] "above"
NEW_MDR, NEW_MDR_FLOOR, NEW_MDR_CAP, FLAT_FEE = 0.004, 2_000, 300, 5    # [NPCI-MDR]; deferred 13 Oct 2026, no date
SMALL_MERCHANT_MONTHLY = 1 * LAKH                                        # [NPCI-MDR] Q24 P2PM zero MDR up to ₹1 lakh/month
PPI_INTERCHANGE_MAX, PPI_FLOOR = 0.011, 2_000                            # [NPCI-PPI] from 1 Apr 2023

# ---------------------------------------------------------------- 6. global
ACI = {2022: dict(india=89.5 * BN, world=195.0 * BN, share=0.46, report="Prime Time for Real-Time 2023 (Mar 2023)"),
       2023: dict(india=129.3 * BN, world=266.2 * BN, share=0.49, report="Prime Time for Real-Time 2024 (Apr 2024)")}
ACI_INDIA_RT_SHARE_OF_E_PAYMENTS = {2022: 0.81, 2023: 0.84}              # [ACI23] [ACI24]
COUNTRIES_LIVE = 11                                                      # [PIB26] (24 Aug 2026), [NPCI-MDR] Q13, [KT26]
COUNTRIES = ["Bhutan", "Nepal", "Singapore", "UAE", "France", "Sri Lanka", "Mauritius", "Qatar", "Cambodia",
             "Greece", "Maldives"]
PAYNOW_LINK = "21 Feb 2023"                                              # [MAS23]

# ---------------------------------------------------------------- 8. risks
FRAUD = {"FY23": (2.38 * LAKH, 217.67 * CRORE), "FY24": (13.42 * LAKH, 1_086.97 * CRORE),
         "FY25": (12.64 * LAKH, 980.92 * CRORE), "FY26": (17.25 * LAKH, 1_300.43 * CRORE),
         "FY27 Apr-Nov": (19.45 * LAKH, 1_701.29 * CRORE)}               # [LS-FRAUD]
OUTAGES_2025 = ["26 Mar 2025", "2 Apr 2025", "12 Apr 2025"]              # [OUT25]
BALANCE_CHECKS_PER_DAY = 50                                              # [OUT25] per app, from 1 Aug 2025 (SECOND)

# ================================================================ derived values (computed, then asserted)
M = MONTHLY
vol = lambda k: M[k]["vol"]
val = lambda k: M[k]["val"]
avg_ticket = {k: v["val"] / v["vol"] for k, v in M.items() if v["val"]}
per_day_nov = vol("2026-11") / DAYS["2026-11"]
per_sec_nov = per_day_nov / 86_400
per_min_nov = per_day_nov / 1_440
per_hour_nov = per_day_nov / 24
per_sec_oct = vol("2026-10") / (DAYS["2026-10"] * 86_400)
val_per_day_nov = val("2026-11") / DAYS["2026-11"]
yoy_vol_nov = vol("2026-11") / vol("2025-11") - 1
yoy_val_nov = val("2026-11") / val("2025-11") - 1
mom_vol_nov = vol("2026-11") / vol("2026-10") - 1

fy_mult_vol = ANNUAL["FY26"]["vol"] / ANNUAL["FY17"]["vol"]
fy_mult_vol_mof = ANNUAL["FY26"]["vol"] / (1.78 * CRORE)             # Ministry of Finance base (1.78 crore)
fy_mult_val = ANNUAL["FY26"]["val"] / ANNUAL["FY17"]["val"]
cagr_vol = fy_mult_vol ** (1 / 9) - 1                                # FY17 -> FY26 = 9 years
cagr_val = fy_mult_val ** (1 / 9) - 1
avg_fy17 = ANNUAL["FY17"]["val"] / ANNUAL["FY17"]["vol"]
avg_fy26 = ANNUAL["FY26"]["val"] / ANNUAL["FY26"]["vol"]
mult_mar20_nov26 = vol("2026-11") / vol("2020-03")
mult_dec16_nov26 = vol("2026-11") / vol("2016-12")                   # approximate base (SECOND)
double_23_25 = vol("2025-08") / vol("2023-08")


def months_between(a, b):
    (ya, ma), (yb, mb) = map(int, a.split("-")), map(int, b.split("-"))
    return (yb - ya) * 12 + (mb - ma)


m_launch_to_1bn = months_between("2016-08", "2019-10")
m_1bn_to_10bn = months_between("2019-10", "2023-08")
m_10bn_to_20bn = months_between("2023-08", "2025-08")

share_digital_sep26 = vol("2026-09") / TOTAL_DIGITAL["2026-09"]
share_digital_fy26 = ANNUAL["FY26"]["vol"] / TOTAL_DIGITAL["FY26"]
share_value_fy26 = ANNUAL["FY26"]["val"] / TOTAL_DIGITAL_VAL_FY26
share_total_sep26 = vol("2026-09") / TOTAL_PAYMENTS_2026_09
qr_vs_pos2016 = UPI_QR["2026-09"] / POS_MAR2016
qr_vs_pos2026 = UPI_QR["2026-09"] / POS_SEP2026
imps_year_in_upi_hours = IMPS_FY16 / per_hour_nov
debit_atm_share_fy16 = DEBIT_ATM_FY16 / (DEBIT_ATM_FY16 + DEBIT_POS_FY16)
txns_per_user_jun26 = vol("2026-06") / USERS_JUN2026
top2_nov26 = APP_SHARE_NOV26["PhonePe"] + APP_SHARE_NOV26["Google Pay"]
top3_nov26 = top2_nov26 + APP_SHARE_NOV26["Paytm"]
incentive_paid_3y = sum(INCENTIVE_PAID.values())
incentive_cover_fy27 = INCENTIVE_OUTLAY["FY27 BE"] / COST_SCF
incentive_cover_fy27_npci = INCENTIVE_OUTLAY["FY27 BE"] / COST_NPCI_FAQ
cost_per_day_npci = COST_NPCI_FAQ / 365
fraud_cases_per_mn_fy26 = FRAUD["FY26"][0] / ANNUAL["FY26"]["vol"] * MN
fraud_rs_per_lakh_fy26 = FRAUD["FY26"][1] / ANNUAL["FY26"]["val"] * LAKH
fraud_case_growth_fy26 = FRAUD["FY26"][0] / FRAUD["FY25"][0] - 1
aci_share_calc = {y: d["india"] / d["world"] for y, d in ACI.items()}
def mdr(amount):
    """The announced (deferred) fee on one shop payment: nothing up to ₹2,000, then 0.4%, capped at ₹300."""
    return 0 if amount <= NEW_MDR_FLOOR else min(amount * NEW_MDR, NEW_MDR_CAP)


mdr_example = {amt: mdr(amt) for amt in (2_000, 3_000, 5_000, 50_000, 75_000, 1_00_000)}

# ================================================================ asserts: sources agree with each other
assert abs(vol("2026-09") / (24.07 * BN) - 1) < 0.001 and abs(val("2026-09") / (29.37 * LAKH_CRORE) - 1) < 0.001  # NPCI-reported Sep 2026
assert abs(vol("2026-07") / (2_365.8 * CRORE) - 1) < 0.0002 and abs(val("2026-07") / (29.87 * LAKH_CRORE) - 1) < 0.001  # [PIB26]
assert abs(vol("2025-08") / (20.01 * BN) - 1) < 0.001 and abs(val("2025-08") / (24.85 * LAKH_CRORE) - 1) < 0.001  # BT 1 Sep 2025
assert abs(vol("2026-08") / (2_451 * CRORE) - 1) < 0.001                     # [NPCI-MDR] Q14 "2,451 crore"
assert abs(vol("2023-08") / (10.58 * BN) - 1) < 0.001                         # press: 10.58 bn
assert abs(ANNUAL["FY21"]["vol"] / (2_23_307 * LAKH) - 1) < 1e-5            # RBI vs [MIB21]
assert abs(per_day_nov / DAILY_REPORTED["2026-11"][0] - 1) < 0.001           # 24.72 bn / 30 = 824 mn  (NPCI: 824 mn)
assert abs(vol("2026-10") / 31 / DAILY_REPORTED["2026-10"][0] - 1) < 0.001  # 821.6 mn (NPCI: 822 mn)
assert abs(val_per_day_nov / DAILY_REPORTED["2026-11"][1] - 1) < 0.0002     # ₹1,03,767 cr vs reported ₹1,03,764 cr
assert abs(ANNUAL["FY26"]["vol"] / (24_162 * CRORE) - 1) < 0.0001            # MoF "24,162 crore"
assert abs(ANNUAL["FY26"]["val"] / (314 * LAKH_CRORE) - 1) < 0.001           # MoF / PIB "~₹314 lakh crore"

# ================================================================ asserts: milestones (first month over each mark)
assert vol("2019-09") < 1 * BN <= vol("2019-10")             # "one billion a month, first in October 2019"
assert vol("2022-03") > 5 * BN                               # [PIB26] "crossed 5 billion ... in March 2022"
assert vol("2023-07") < 10 * BN <= vol("2023-08")            # "ten billion, first in August 2023"
assert vol("2025-07") < 20 * BN <= vol("2025-08")            # "twenty billion, first in August 2025"
assert vol("2025-09") < 20 * BN                              # (September 2025 dipped back below: say "first passed")
assert max(v["vol"] for v in M.values()) == vol("2026-10")   # Oct 2026 is the record month in this table
assert (m_launch_to_1bn, m_1bn_to_10bn, m_10bn_to_20bn) == (38, 46, 24)   # "about three years", "under four", "two"
assert 1.88 < double_23_25 < 1.90                            # "nearly doubled in two years" (10.6 -> 20.0 bn)

# ================================================================ asserts: what a narrator may say
assert 24.7 * BN <= vol("2026-11") < 25 * BN                 # Nov 2026: "nearly twenty-five billion payments"
assert vol("2026-10") > 25 * BN                              # Oct 2026: "over twenty-five billion" (record)
assert 31.1 * LAKH_CRORE < val("2026-11") < 31.2 * LAKH_CRORE   # "over ₹31 lakh crore" (= ₹31 trillion) in November
assert 820 * MN < per_day_nov < 830 * MN                     # "about 824 million a day" / "over 800 million a day"
assert 9_500 < per_sec_nov < 9_550                           # "about 9,500 payments every second" (average)
assert 5.7 * LAKH < per_min_nov < 5.75 * LAKH                # "about 5.7 lakh a minute"
assert 34 * MN < per_hour_nov < 34.5 * MN                    # "34 million an hour"
assert 1.03 * LAKH_CRORE < val_per_day_nov < 1.04 * LAKH_CRORE  # "over ₹1 lakh crore a day"
assert 1_255 < avg_ticket["2026-11"] < 1_265                 # "about ₹1,260 per payment" (Nov 2026)
assert round(avg_ticket["2026-11"], -1) == 1_260
assert 0.20 < yoy_vol_nov < 0.21 and 0.18 < yoy_val_nov < 0.19   # "up about 21% (volume) and 18% (value) in a year"
assert -0.03 < mom_vol_nov < -0.028                          # Nov vs Oct: -2.9% (a shorter month)
assert 13_000 < fy_mult_vol < 14_000 and 13_000 < fy_mult_vol_mof < 14_000   # "about thirteen thousand times" (FY17 -> FY26)
assert 4_500 < fy_mult_val < 4_550                           # "more than four thousand times" in value
assert 1.86 < cagr_vol < 1.89 and 1.54 < cagr_val < 1.56     # volume ~188%/yr (MoF: 188%), value ~155%/yr (MoF: 155%)
assert 3_850 < avg_fy17 < 3_900 and 1_295 < avg_fy26 < 1_305 # average payment ₹3,881 (FY17) -> ₹1,300 (FY26)
assert 19.5 < mult_mar20_nov26 < 20.0                        # "twenty times March 2020" (1.25 bn -> 24.7 bn)
assert 12_000 < mult_dec16_nov26 < 12_500                    # Dec 2016 base is approximate (SECOND): avoid on screen
assert 0.873 < share_digital_sep26 < 0.875                   # "about 87% of all digital payments" / "nearly nine in ten" (Sep 2026, by count)
assert 0.857 < share_digital_fy26 < 0.858                    # FY26: "about 86%" (use "nearly nine in ten" only with Sep 2026 / H1 2026)
assert 0.096 < share_value_fy26 < 0.097                      # "but under a tenth of the money moved" (RTGS dominates value)
assert 0.87 < share_total_sep26 < 0.875
assert 630 < qr_vs_pos2016 < 645                             # 88.6 crore UPI QR codes vs 13.9 lakh card machines in 2016
assert 84 < qr_vs_pos2026 < 86                               # ... and 85x today's 1.04 crore card machines
assert round(POS_MAR2016 / LAKH, 1) == 13.9 and round(UPI_QR["2026-09"] / CRORE, 1) == 88.6
assert 6 < imps_year_in_upi_hours < 7                        # all of 2015-16's IMPS = about six and a half hours of UPI now
assert 0.87 < debit_atm_share_fy16 < 0.875                   # "nearly 9 in 10 debit-card uses were cash withdrawals"
assert 40 < txns_per_user_jun26 < 42                         # ~41 payments per onboarded user in June 2026 (~1.4 a day)
assert 0.769 < top2_nov26 < 0.771 and 0.848 < top3_nov26 < 0.85   # "about 77%" two apps; "nearly 85%" three apps
assert APP_SHARE_NOV26["PhonePe"] > CAP and APP_SHARE_NOV26["Google Pay"] > CAP   # both above the 30% cap
assert incentive_paid_3y == 7_230 * CRORE                    # ₹7,230 crore paid in FY22-FY24
assert all(INCENTIVE_PAID_UPI[k] + INCENTIVE_PAID_RUPAY[k] == INCENTIVE_PAID[k] for k in INCENTIVE_PAID)
assert 0.096 < incentive_cover_fy27 < 0.097 and abs(incentive_cover_fy27_npci - 0.1) < 1e-12   # "about a tenth of the cost"
assert abs(COST_PER_TXN_SCF * P2M_TXNS_SCF - COST_SCF) < 1                     # ₹1.38 x 15,000 crore = ₹20,700 crore
assert 54 * CRORE < cost_per_day_npci < 55 * CRORE           # ~₹55 crore a day (from the ~₹20,000 cr estimate)
assert 7.0 < fraud_cases_per_mn_fy26 < 7.2                   # ~7 reported fraud cases per million payments (FY26)
assert 4.1 < fraud_rs_per_lakh_fy26 < 4.2                    # ~₹4 lost to fraud per ₹1 lakh paid (FY26)
assert 0.36 < fraud_case_growth_fy26 < 0.37                  # cases +36% FY25 -> FY26
assert FRAUD["FY27 Apr-Nov"][0] > FRAUD["FY26"][0] and FRAUD["FY27 Apr-Nov"][1] > FRAUD["FY26"][1]   # 8 months > all FY26
assert abs(aci_share_calc[2022] - 0.46) < 0.005 and abs(aci_share_calc[2023] - 0.49) < 0.005   # 45.9%, 48.6%
assert ACI[2023]["india"] > ACI[2023]["world"] * 0.45        # "almost half the world's real-time payments (2023)"
assert mdr_example[2_000] == 0 and mdr_example[3_000] == 12 and mdr_example[50_000] == 200   # [NPCI-MDR] Q35 examples
assert mdr_example[5_000] == 20                              # ₹20 on a ₹5,000 shop payment, paid by the shop
assert mdr_example[75_000] == 300 and mdr_example[1_00_000] == 300                         # cap from ₹75,000
assert abs(DEBIT_MDR_CAP * 1_000 - 9) < 1e-9 and abs(OLD_UPI_MDR_CAP * 1_000 - 3) < 1e-9   # ₹9 / ₹3 on ₹1,000
assert 55 * CRORE < USERS_JUN2026 < 55.5 * CRORE             # "over 55 crore (about 555 million) users signed up" (Jun 2026)
assert BANKS["Jul 2026"] == 741 and BANKS["launch 2016"] == 21  # "from 21 banks to 741"
assert P2M_UNDER_500 == 0.86 and P2M_UP_TO_2000 == 0.95      # "86% of shop payments under ₹500"; "over 95% up to ₹2,000"
assert 1_300 * CRORE < FRAUD["FY26"][1] < 1_301 * CRORE and FRAUD["FY26"][0] == 17.25 * LAKH   # "₹1,300 crore, 17.25 lakh cases"
assert round(SBN_SHARE * 100) == 86                          # "nearly 86% of the cash, by value"
assert round(POS_NOV2016 / LAKH, 1) == 15.9                  # card machines in the demonetisation month: ~15.9 lakh
assert len(COUNTRIES) == COUNTRIES_LIVE
assert BANKS["Jul 2026"] / BANKS["launch 2016"] > 35         # 21 -> 741 banks: "about 35 times"

# ================================================================ title idea (FILM_BRIEF: <= 60 chars, search phrase first)
TITLE_IDEA = "How India's UPI Works: 800 Million Payments a Day"
TITLE_ALTERNATES = ["How UPI Works: India's Free Payment System, Explained",
                    "How India Built UPI: 800 Million Payments a Day, Free to Use",
                    "How UPI Took Over India: 800 Million Payments a Day"]
assert len(TITLE_IDEA) <= 60 and all(len(t) <= 60 for t in TITLE_ALTERNATES)
assert per_day_nov > 800 * MN                                # the title's "800 million a day" is under Nov 2026's 824 mn

TIME_SENSITIVE = {
    "monthly volume": "Nov 2026 is the latest month (NPCI, 1 Dec 2026). Dec 2026 data arrive ~1 Jan 2027: either keep "
                      "'November 2026' on screen or re-check and add December before the voice is frozen.",
    "MDR 0.4%": "Announced 15 Sep 2026, deferred 13 Oct 2026, no start date as of 10 Dec 2026. Say 'announced, then put "
                "on hold' with the date; re-check before voicing.",
    "30% cap": "Deadline 31 Dec 2026 (NPCI, 31 Dec 2024). As of 10 Dec 2026 a shorter extension was being weighed (press). "
               "NPCI may announce before the 13 Jan 2027 airing: re-check on 1-2 Jan 2027.",
    "countries": "11 (PIB, 24 Aug 2026; NPCI FAQ, 15 Sep 2026). Uzbekistan agreement (30 Aug 2026) not confirmed live.",
    "fraud FY27": "Apr-Nov 2026 only (Lok Sabha reply, 21 Dec 2026).",
}

LEFT_OUT = """
- Peak transactions per second: no official NPCI peak-TPS figure was found. Use the computed AVERAGE (about 9,500 a
  second in Nov 2026) and say "on average". Single-day records: 707 mn (2 Aug 2025) and 754 mn (18 Oct 2025) are
  reported, but 2026 averages are higher (824 mn a day in Nov 2026) and no confirmed 2026 record day was found
  (a reported 800 mn day in Mar 2026 and a Diwali 2026 figure rest on single reports). Left out.
- Exact NPCI figures for Aug-Dec 2016: npci.org.in blocked; reports differ (Dec 2016 "1.4 million till 25 Dec",
  "2 million", "20 lakh"; ₹480-707 crore). Only the rounded "about 2 million in December 2016" is kept, flagged
  SECOND; never show decimals for 2016 months. News On AIR's "373 transactions in its first month" conflicts with
  the Ministry's "90,000 in its debut month": both left off screen unless the script says "about 90,000, as
  reported" with the date.
- "UPI = 49% of global real-time payments, per the IMF": PIB (24 Aug 2026) attributes ~49% to the IMF's June 2025
  note, but the note states no such share (it cites ACI). Attribute 46% (2022) and 49% (2023) to ACI Worldwide only.
  No ACI 2025 edition (2024 data) was found, so 49% is "in 2023", not "today".
- Per-person figure for all Indians: no population source was opened, so only "per onboarded user" (55.49 crore,
  June 2026) is computed. 55.49 crore is "onboarded", not unique or monthly-active users: say "users signed up".
- NPCI's legal form (Section 8) and the 56-bank shareholding of 2016: seen only in snippets of NPCI's own (blocked)
  pages. Safe wording from RBI: "a not-for-profit company set up in December 2008 by banks, with the guidance of the
  RBI and the Indian Banks' Association". Ownership splits and the "government company" debate are left out.
- Politics: party statements on the MDR ("UPI tax" claims and replies), who backed what in the Standing Committee,
  and the Aug 2026 bill amending the Payment and Settlement Systems Act (passed by the Lok Sabha per one report; its
  later status not verified). Demonetisation is described only by its documented effect on payments (RBI, IMF),
  with no judgement of the policy. Prime ministers at launches are not named.
- The 1.1% PPI interchange is only for wallet-funded merchant payments over ₹2,000 (not bank-account UPI). Category
  rates (0.5%-1.1%) and the 15 bps loading fee are kept for the description only.
- App finances (PhonePe DRHP, Paytm results, Google's strategy) and app logos: covered by Short 103; no app is
  recommended. App shares before Nov 2026 are left out (outlets use different bases: all-UPI vs listed apps).
- The IMF F&D line "over 95 percent ... three apps" (2025) and NPCI's Nov 2026 top-three ~85% use different bases;
  do not put them side by side.
- Fraud trend causes: the FY23 -> FY24 jump (2.38 -> 13.42 lakh cases) may reflect reporting changes; no source says
  why, so no cause is given. RBI's Nov 2026 draft ("Stop Switch") is a proposal, left out.
- 2025 outage root causes: NPCI published none that we found; press guesses (bank servers, "check transaction"
  API traffic) are left out. The 2026 disruptions (Feb, Apr 2026) are reported without NPCI statements: left out.
- Malaysia (PayNet agreement, Feb 2026), Uzbekistan (agreement, Aug 2026), Peru and Namibia (UPI-like systems built
  with NIPL help): agreements or projects, not live UPI. Left out of the country count.
- The ₹20,700 crore cost's split (₹1.38 x 15,000 crore P2M) and the Committee's "11% / 14%" lines came from
  different reports (Mar and Aug 2026) and do not reconcile exactly (2,000 / 20,700 = 9.7%). Use "about a tenth"
  and the NPCI FAQ's "around ₹20,000 crore a year, industry estimates".
- Dollar conversions: no exchange-rate source opened; amounts stay in ₹ (lakh crore = trillion for global viewers).
- The "UPI Vyapaar Saksham Scheme" (NPCI circular 11 Nov 2026, funded from 5% of MDR shares): starts only with the
  MDR, which has no date. Left out.
- Wikipedia's yearly UPI table: not a primary source, not used.
"""

STORY = """
Six chapters + hook, ~1,300-1,600 words. Facts only from this file. Look/visual notes are suggestions.

HOOK (<= 50 s). Open on the number: "About 9,500 payments every second" (average, Nov 2026, NPCI). Cut to the
contrast that the whole film pays off: India had 13.9 lakh card machines in March 2016 [RBI]; it now has 88.6 crore
UPI QR codes [RBI, Sep 2026]. Promise: how a not-for-profit set up by banks built a free system that now carries
nearly nine in ten digital payments, why it exploded, who pays for it, and where it can crack.
Open loop A (tease): "And by the end, the one number that shows free may not stay free for everyone."
  Payoff in ch. 5: ~₹20,000 crore a year to run vs a ₹2,000 crore incentive, and the 0.4% fee announced then
  put on hold.

1. A CASH COUNTRY (before 2016). Debit cards were mostly ATM cards: 87% of debit-card transactions in 2015-16
   were at ATMs [RBI]. 6.7 card transactions per person vs 14.4 in China [RBI concept paper, Mar 2016]. NEFT moved in batches
   in banking hours (24x7 only from Dec 2019) [RBI]. The fix came from a
   bank club: NPCI, a not-for-profit set up in Dec 2008 with RBI and IBA guidance [RBI]. In all of 2015-16, IMPS
   handled 220.81 million transfers; today UPI does that in about six and a half hours.
   Open loop: "So the banks built a new pipe. Why did almost nobody use it at first?"

2. THE IDEA: ONE ADDRESS FOR EVERY BANK. VPA (a UPI ID), any app with any bank (interoperable), money never leaves
   your bank account, a two-factor PIN, scan a QR code [PIB 2025, IMF 2025]. Built on IMPS rails [IMF]. Part of the
   "India Stack": ID (Aadhaar), payments, data layers [IMF 2023]; Aadhaar face authentication now helps set a UPI
   PIN [PIB 2026]. Pilot 11 Apr 2016; public on 25 Aug 2016 with 21 banks [NPCI/PIB]. First month: about 90,000
   payments (reported). Open loop: "Then, on the night of 8 November 2016, the cash went away."

3. THE SHOCK AND THE SPARK. 8 Nov 2016: notes worth nearly 86% of the cash in circulation stopped being legal
   tender [RBI]. The IMF: the shock "sharply increased demand for non-cash payment forms", and users increasingly
   chose interoperable UPI. UPI went from about 3 lakh payments in Nov 2016 to about 20 lakh in Dec 2016 (reported,
   approximate). BHIM app, Dec 2016 [PIB]. The same autumn: Jio switched on (5 Sep 2016) [RIL]; the IMF says a new
   operator's 2016 entry cut mobile data costs by 90%. Then the rule that made it free for shops: zero MDR on UPI
   and RuPay debit from 1 Jan 2020 (it had been up to 0.30%; debit cards up to 0.90%) [PIB].
   Open loop: "Free to pay, free to accept, by law. So how fast can a free thing grow?"

4. THE CURVE. 1 billion a month in Oct 2019 (38 months after launch); 5 billion in Mar 2022; 10 billion in Aug
   2023 (46 months later); 20 billion in Aug 2025 (24 months later); a record 25.47 billion in Oct 2026; 24.72
   billion and ₹31.13 lakh crore in Nov 2026 [RBI/NPCI]. FY17 -> FY26: about 13,000 times the volume. Banks: 21 ->
   741 [PIB]. Payments got smaller as they got more common: average ₹3,881 (FY17) -> about ₹1,260 (Nov 2026); 86%
   of shop payments under ₹500 (FY26) [MoF]. UPI is ~87% of digital payments by count but under a tenth by value
   (RTGS carries the big money) [RBI]. Abroad: 46% (2022) and 49% (2023) of the world's real-time payments [ACI];
   PayNow link with Singapore, 21 Feb 2023 [MAS]; live in 11 countries [PIB].
   Re-hook: "Billions of payments a month, and nobody pays a fee. So who pays the bill?"

5. WHO PAYS FOR FREE (brief; Short 103 covered it). Running it: "around ₹20,000 crore annually" (industry estimates,
   NPCI FAQ). Government incentive payouts: ₹1,389 cr (FY22) -> ₹3,631 cr (FY24); ₹2,000 cr budgeted for FY27,
   about a tenth of the cost. Apps earn elsewhere (Short 103). Wallet payments over ₹2,000 carry up to 1.1%
   interchange since Apr 2023 (customers pay nothing). On 15 Sep 2026 NPCI announced a 0.4% fee on shop payments
   above ₹2,000 (cap ₹300), paid by the shop; on 13 Oct 2026 it was put off until after Diwali, and no date had been
   set as of December 2026. Payments up to ₹2,000 (over 95% of shop payments) stay free. Pays off open loop A.
   Open loop: "But money isn't the only crack."

6. CRACKS, AND THREE LESSONS. Concentration: two apps hold about 77% (Nov 2026); a 30% cap has been postponed
   since 2020, now due 31 Dec 2026 (check status). Outages: three disruptions in under two weeks in Mar-Apr 2025;
   NPCI cited "intermittent technical issues". Fraud: 17.25 lakh cases, ₹1,300 crore in FY26, rising; small next to
   the flow (about ₹4 per ₹1 lakh paid) but real for each victim [Lok Sabha reply]. Growth is slowing: +21% a year
   in Nov 2026. Lessons: (1) free is never costless: ask who pays and how (ties to the Jio Short); (2) small payments
   add up (₹1,260 average, billions of times) - track your UPI spending like a card bill; (3) instant cuts both ways:
   UPI payments are fast and hard to reverse, so check the name before you enter your PIN, and never enter a PIN to
   receive money. End on a pull-back to the 9,500-a-second counter.
"""

# ===================================================================================================================
# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================
# ===================================================================================================================

# ======================================================================== THE FILM BLOCK (stage 1, 27 Dec 2026)
# Every on-screen and spoken figure, computed from the MODEL BLOCK and asserted. Later stages add blocks BELOW this one.

# ---------------------------------------------------------------- 0. TIME-SENSITIVE STATUS: ON SCREEN ONLY (re-check!)
# The ONLY lines a coordinator may change after stage 1. Re-check both before the final render and before upload.
FEE_STATUS = "ON HOLD"             # the 0.4% fee on shop payments above ₹2,000: announced 15 Sep 2026 [NPCI-MDR], put on
                                   # hold 13 Oct 2026 (DT Next); still no date: Indian Startup News 14 Nov, Inc42 1 Dec, FPJ 10 Dec 2026
                                   # re-checked 1 Jan 2027: still on hold, no new date (Finance Ministry reply in the Rajya Sabha,
                                   # 22 Dec 2026, as reported by IBTimes India / CIOL / Angel One)
CAP_STATUS = "EXTENDED TO 31 DEC 2027 · ANNOUNCED 31 DEC 2026"   # [NPCI-CAP] NPCI circular of 31 Dec 2026 as reported by IANS
                                   # (ianslive.in, millenniumpost.in, 31 Dec 2026): third postponement, to 31 Dec 2027 (SECOND)
STATUS_AS_OF = "1 JAN 2027"        # the day both statuses were last checked (was 27 DEC 2026, the research date)
FEE_STATUS_S = f"STATUS: {FEE_STATUS}  ·  AS OF {STATUS_AS_OF}"
CAP_STATUS_S = f"STATUS: {CAP_STATUS}  ·  AS OF {STATUS_AS_OF}"
CAP_DEADLINES = ["31 Dec 2022", "31 Dec 2024", "31 Dec 2026"]   # sources.md [NPCI-CAP]: Inc42 31 Dec 2024 ("original
                                   # deadline 31 Dec 2022, then 31 Dec 2024"), Business Today 31 Dec 2024 (to Dec 2026)
assert len(CAP_DEADLINES) - 1 >= 2                     # "its deadline has been pushed back more than once"
assert CAP_DEADLINES[-1] == CAP_DEADLINE

# ---------------------------------------------------------------- 1. formatters (Indian grouping for ₹; caps for Teko)


def IN(n):
    """Indian digit grouping: 103764 -> '1,03,764'; 20000 -> '20,000'."""
    s = f"{int(round(n))}"
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:])
        head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts + [tail])


def CR(x, d=0):
    """an amount in crore: CR(88.6e7, 1) -> '88.6 CRORE'"""
    return f"{x / CRORE:,.{d}f} CRORE"


def LK(x, d=0):
    """an amount in lakh: LK(13.9e5, 1) -> '13.9 LAKH'"""
    return f"{x / LAKH:,.{d}f} LAKH"


def RS_CR(x, d=0):
    """rupees in crore: RS_CR(2e11) -> '₹20,000 CRORE'"""
    return "₹" + IN(x / CRORE) + " CRORE" if d == 0 else f"₹{x / CRORE:,.{d}f} CRORE"


def RS_LC(x, d=2):
    """rupees in lakh crore: RS_LC(31.13e12) -> '₹31.13 LAKH CRORE'"""
    return f"₹{x / LAKH_CRORE:,.{d}f} LAKH CRORE"


def PCTS(x, d=0):
    """a share as a percentage string (PCTS, not PCT: never shadow a model name)"""
    return f"{x * 100:.{d}f}%"


assert IN(103764) == "1,03,764" and IN(20000) == "20,000" and IN(3631) == "3,631" and IN(985) == "985"
assert RS_CR(COST_NPCI_FAQ) == "₹20,000 CRORE" and LK(POS_MAR2016, 1) == "13.9 LAKH" and CR(UPI_QR["2026-09"], 1) == "88.6 CRORE"

# ---------------------------------------------------------------- 2. the unit (one lamp) and the board's legend
LAMP_QR = 1 * LAKH                 # 1B: ONE LAMP = 1 LAKH (card machines vs QR codes, one scale)
LAMP_MONTH = 10 * CRORE            # IV: ONE LAMP = 10 CRORE PAYMENTS IN A MONTH (the curve, real monthly values)
LAMP_RS = 100 * CRORE              # V: ONE LAMP = ₹100 CRORE (the cost vs the incentive, one scale)
UNIT_QR, UNIT_MONTH, UNIT_RS = "ONE LAMP = 1 LAKH", "ONE LAMP = 10 CRORE PAYMENTS A MONTH", "ONE LAMP = ₹100 CRORE"
POS_LAMPS = POS_MAR2016 / LAMP_QR                      # 13.86 lamps (13 full + one 0.86 lit)
QR_LAMPS = UPI_QR["2026-09"] / LAMP_QR                 # 8,855.05 lamps
QR_GRID = (115, 77)                                    # 115 x 77 = 8,855 lamps (the 0.05 lamp is not drawn)
assert QR_GRID[0] * QR_GRID[1] == int(QR_LAMPS) == 8855 and 13 < POS_LAMPS < 14
COST_LAMPS, SUPPORT_LAMPS = COST_NPCI_FAQ / LAMP_RS, INCENTIVE_OUTLAY["FY27 BE"] / LAMP_RS   # 200 vs 20
assert (COST_LAMPS, SUPPORT_LAMPS) == (200, 20)
CURVE_LAMPS = {k: v["vol"] / LAMP_MONTH for k, v in MONTHLY.items()}  # e.g. 2026-10: 254.7 lamps; 2016-12: 0.02 lamp
assert 254 < CURVE_LAMPS["2026-10"] < 255 and CURVE_LAMPS["2016-12"] < 0.03

# ---------------------------------------------------------------- 3. source labels (short, dated) for the screen
REPORTED = "REPORTED"
SRC_NOV = "NPCI DATA FOR NOV 2026, AS REPORTED · BUSINESS TODAY, INC42 · 1 DEC 2026"
SRC_RBI_SEP = "RBI BULLETIN · PAYMENT SYSTEM INDICATORS · SEP 2026 (PUB. 25 NOV 2026)"
SRC_RBI_ATM16 = "RBI · ATM & CARD STATISTICS · MARCH 2016"
SRC_RBI_JAN17 = "RBI BULLETIN · 10 JAN 2017 · YEAR 2015-16"
SRC_RBI_CP16 = "RBI · CONCEPT PAPER ON CARD ACCEPTANCE · 8 MAR 2016"
SRC_RBI_NEFT = "RBI CIRCULAR · 6 DEC 2019: NEFT 24X7 FROM 16 DEC 2019"
SRC_RBI_PP19 = "RBI · POLICY PAPER · 21 JAN 2019"
SRC_PCI = "PAYMENTS COUNCIL OF INDIA · 7 AUG 2026 · NPCI MDR FAQ · 15 SEP 2026"
SRC_PIB26 = "PIB RESEARCH · 24 AUG 2026"
SRC_PIB25 = "PIB / MINISTRY OF FINANCE · 24 MAR 2025"
SRC_IMF25 = "IMF FINTECH NOTE 2025/004 · 25 JUN 2025"
SRC_IMF23 = "IMF WORKING PAPER 23/78 · 31 MAR 2023"
SRC_RBI_AR17 = "RBI ANNUAL REPORT 2016-17 · 30 AUG 2017"
SRC_ACI = "ACI WORLDWIDE · PRIME TIME FOR REAL-TIME 2023 AND 2024"
SRC_MDR = "NPCI · MDR FAQ · 15 SEP 2026"
SRC_FRAUD = "MINISTRY OF FINANCE · LOK SABHA WRITTEN REPLY · 21 DEC 2026, AS REPORTED"
RECREATION = "RECREATION"
NOT_ADVICE = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
NOT_AFFILIATED = "NOT AFFILIATED WITH NPCI OR ANY APP OR BANK"
DISCLAIMER = NOT_ADVICE + " · " + NOT_AFFILIATED

# ---------------------------------------------------------------- 4. chapter 1 (lines 1-17): every on-screen string
# 1A the hook (lines 1-3)
PER_SEC_R = round(per_sec_nov, -2)
assert PER_SEC_R == 9_500                             # "about nine thousand five hundred payments a second" (9,537)
PER_SEC_S = "9,500"
PER_SEC_SUB = "PAYMENTS A SECOND"
PER_SEC_NOTE = "ON AVERAGE · NOVEMBER 2026"           # the average, not a peak (no peak figure exists)
METER_RATE = per_sec_nov                               # the meter: payments at Nov 2026's AVERAGE rate since frame 0
METER_LABEL = "SINCE THIS FILM BEGAN, AT THAT AVERAGE"  # a clock (rate x elapsed time), never a fact that rolls
SHARE_DIG = share_digital_sep26                        # 87.4% of all digital payments by count, Sep 2026 (RBI)
assert 0.85 < SHARE_DIG < 0.90                         # "nearly nine in ten"
SHARE_S = PCTS(SHARE_DIG)                              # "87%"
assert SHARE_S == "87%"
SHARE_LAMPS = round(SHARE_DIG * 100)                  # 87 of 100 lamps
SHARE_SUB = "OF DIGITAL PAYMENTS, BY COUNT"
SHARE_NOTE = "UPI VS ALL DIGITAL PAYMENTS · RBI · SEPTEMBER 2026"
FREE_S = "₹0"                                          # [PCI26] "free for consumers since its launch in 2016"; [NPCI-MDR] Q15/Q16
FREE_SUB = "FEE FOR CONSUMERS"
# 1B card machines vs QR codes, ONE LAMP = 1 LAKH (lines 4-6)
POS_S = LK(POS_MAR2016, 1)                             # "13.9 LAKH"
POS_LABEL = "CARD MACHINES · MARCH 2016"
QR_S = CR(UPI_QR["2026-09"], 1)                        # "88.6 CRORE"
QR_LABEL = "QR CODES FOR UPI · SEPTEMBER 2026"
QR_NOTE = "STATIC QR CODES ONLY, AS THE RBI COUNTS THEM"
RATIO = qr_vs_pos2016                                  # 639.05
assert RATIO > 600                                     # "more than six hundred for every card machine of 2016"
RATIO_S = f"×{RATIO:.0f}"                              # "×639"
assert RATIO_S == "×639"
# 1C the promise and the open loop (lines 7-9)
TEN_YEARS = 2026 - 2016
assert TEN_YEARS == 10                                 # "in ten years" (public launch Aug 2016 -> Dec 2026)
BILL_TEASE = "THE BILL · CHAPTER V"
# 1D a cash country (lines 10-12)
ATM_SHARE = debit_atm_share_fy16                       # 87.3% of debit-card uses were ATM withdrawals, 2015-16
assert 0.85 < ATM_SHARE < 0.90                         # "nearly nine in ten debit card uses were cash withdrawals"
ATM_S, POSUSE_S = PCTS(ATM_SHARE), PCTS(1 - ATM_SHARE)  # "87%", "13%"
assert (ATM_S, POSUSE_S) == ("87%", "13%")
ATM_N_S = f"{DEBIT_ATM_FY16 / CRORE:,.0f} CRORE"       # 807 crore withdrawals (8,073.39 mn)
POSUSE_N_S = f"{DEBIT_POS_FY16 / CRORE:,.0f} CRORE"    # 117 crore card payments at shops (1,173.61 mn)
assert (ATM_N_S, POSUSE_N_S) == ("807 CRORE", "117 CRORE")
CARD_IN_S, CARD_CN_S = f"{CARD_TXNS_PER_PERSON:.1f}", "14.4"   # [RBI-CP16] per inhabitant: India 6.7, China 14.4
CARD_CN = 14.4                                         # [RBI-CP16] (in the research docstring; not a model constant)
# 1E slow and fast pipes (lines 13-15)
NEFT_NOTE = "BEFORE 16 DEC 2019"                       # [RBI-NEFT] NEFT moved in batches in banking hours until then
IMPS_CR = IMPS_FY16 / CRORE                            # 22.08 crore transfers in 2015-16
assert round(IMPS_CR) == 22                            # "about twenty-two crore transfers in that whole year"
IMPS_S = f"{IMPS_CR:.0f} CRORE"                        # "22 CRORE"
IMPS_HOURS = imps_year_in_upi_hours                    # 6.43 h at Nov 2026's average rate
assert 6.25 < IMPS_HOURS < 6.75                        # "about six and a half hours"
IMPS_HOURS_S = f"≈ {IMPS_HOURS:.1f} HOURS"             # "≈ 6.4 HOURS"
assert IMPS_HOURS_S == "≈ 6.4 HOURS"
# 1F NPCI and the trickle (lines 16-17)
NPCI_S = "NPCI"
NPCI_SUB = "NON-PROFIT · SINCE DEC 2008"               # [RBI-PP19] 'Not for Profit' company set up in December 2008
NPCI_NOTE = "SET UP BY BANKS, GUIDED BY THE RBI AND THE IBA"   # [RBI-PP19]: banks, the RBI and the Indian Banks' Association
assert NPCI_SET_UP == "December 2008"

# ---------------------------------------------------------------- 5. the voice's figures, chapters 2-6 (asserted now)
# II one address (lines 18-33)
VPA_EXAMPLE = "name@bank"                              # a generic example address (no real ID)
PILOT_S, PUBLIC_S = "11 APR 2016", "25 AUG 2016"
assert PILOT_DATE == "11 Apr 2016" and PUBLIC_LAUNCH == "25 Aug 2016" and PILOT_BANKS == LAUNCH_BANKS == 21
FIRST_MONTH = MONTHLY["2016-08"]["vol"]               # about 90,000 (reported, approximate)
assert FIRST_MONTH == 90_000 and MONTHLY["2016-08"]["approx"]
FIRST_MONTH_S = "≈ 90,000"
JIO_DAYS = (_dt0 := __import__("datetime")).date(2016, 9, 5) - _dt0.date(2016, 8, 25)
assert JIO_DAYS.days == 11 and JIO_START == "5 Sep 2016"   # "Eleven days after the launch, on 5 September, Jio switched on"
# III the shock and the spark (lines 34-48)
SBN_S = "≈ 86%"                                        # "nearly eighty-six percent" (RBI AR 2016-17)
POS_NOV16_S = LK(POS_NOV2016, 1)                       # "15.9 LAKH" card machines in Nov 2016
assert POS_NOV16_S == "15.9 LAKH"
EARLY_S = {"2016-11": "≈ 3 LAKH", "2016-12": "≈ 20 LAKH", "2017-01": "≈ 42 LAKH"}   # reported, approximate: no decimals
assert all(MONTHLY[k]["approx"] for k in EARLY_S) and MONTHLY["2017-01"]["vol"] == 42 * LAKH
DATA_FALL_S = PCTS(DATA_COST_FALL_2016)                # "90%" [IMF23]
OLD_MDR_S, DEBIT_MDR_S = PCTS(OLD_UPI_MDR_CAP, 1), PCTS(DEBIT_MDR_CAP, 1)   # "0.3%", "0.9%"
assert (OLD_MDR_S, DEBIT_MDR_S, DATA_FALL_S) == ("0.3%", "0.9%", "90%")
# IV the curve (lines 49-66)
MILESTONES = [("1 BILLION", "OCT 2019", "2019-10"), ("5 BILLION", "MAR 2022", "2022-03"),
              ("10 BILLION", "AUG 2023", "2023-08"), ("20 BILLION", "AUG 2025", "2025-08")]
assert m_launch_to_1bn == 38                           # "about three years in" (from Aug 2016)
RECORD_S = "25.47 BILLION"                             # Oct 2026 (reported): "over twenty-five billion"
NOV_VOL_S, NOV_VAL_S = "24.72 BILLION", RS_LC(val("2026-11"))   # "₹31.13 LAKH CRORE"
assert NOV_VAL_S == "₹31.13 LAKH CRORE" and per_day_nov > 800 * MN   # "more than eight hundred million a day"
PER_DAY_S = f"≈ {per_day_nov / MN:.0f} MILLION A DAY"  # "≈ 824 MILLION A DAY"
FY_MULT_S, FY_VAL_MULT_S = "OVER 13,000×", "OVER 4,000×"   # (not the spoken "more than")
assert fy_mult_vol > 13_000 and fy_mult_val > 4_000
USERS_S = CR(USERS_JUN2026, 2)                         # "55.49 CRORE" users signed up (onboarded), June 2026
assert round(USERS_JUN2026 / CRORE) == 55 and round(txns_per_user_jun26) in (40, 41)   # "about forty payments a month each"
AVG_FY17_S, AVG_NOV_S = f"≈ ₹{round(avg_fy17, -2):,.0f}", f"≈ ₹{round(avg_ticket['2026-11'], -1):,.0f}"
assert (AVG_FY17_S, AVG_NOV_S) == ("≈ ₹3,900", "≈ ₹1,260")
UNDER500_S, VALUE_SHARE_S = PCTS(P2M_UNDER_500), PCTS(share_value_fy26, 1)   # "86%", "9.7%" ("under a tenth")
assert share_value_fy26 < 0.10
ACI_S = {2022: "46%", 2023: "49%"}                     # ACI Worldwide (NOT the IMF)
# V who pays (lines 67-81)
COST_S = RS_CR(COST_NPCI_FAQ)                          # "₹20,000 CRORE" a year: industry estimate, cited by NPCI
COST_DAY_S = f"≈ ₹{cost_per_day_npci / CRORE:.0f} CRORE A DAY"   # "≈ ₹55 CRORE A DAY"
assert COST_DAY_S == "≈ ₹55 CRORE A DAY"
PAID_S = {k: RS_CR(v) for k, v in INCENTIVE_PAID.items()}       # ₹1,389 / ₹2,210 / ₹3,631 crore (reported)
assert round(INCENTIVE_PAID["FY22"] / CRORE, -2) == 1_400 and round(INCENTIVE_PAID["FY24"] / CRORE, -2) == 3_600
assert INCENTIVE_PAID["FY24"] / INCENTIVE_PAID["FY22"] > 2   # "Reported payouts more than doubled in two years" (x2.61, FY22 -> FY24)
UPTIME_SHARE, UPTIME_MIN = 0.10, 0.995                 # [PIB25] FY 2024-25 scheme: 10% paid only if uptime > 99.5%
SUPPORT_S = RS_CR(INCENTIVE_OUTLAY["FY27 BE"])         # "₹2,000 CRORE" budgeted for 2026-27 [BUD26]
assert SUPPORT_S == "₹2,000 CRORE" and abs(incentive_cover_fy27_npci - 0.1) < 1e-12   # "about a tenth of the cost"
PPI_S = PCTS(PPI_INTERCHANGE_MAX, 1)                   # "1.1%" on wallet (PPI) shop payments above ₹2,000, from 1 Apr 2023
MDR_S, MDR_CAP_S = PCTS(NEW_MDR, 1), f"₹{NEW_MDR_CAP}"  # "0.4%", "₹300" (the announced plan)
assert (MDR_S, MDR_CAP_S) == ("0.4%", "₹300") and mdr(5_000) == 20
# VI cracks (lines 82-99)
TOP2_S = PCTS(top2_nov26)                              # "77%" (PhonePe 45.30% + Google Pay 31.68%), reported
assert TOP2_S == "77%"
OUTAGE_DAYS = 17                                       # 26 Mar -> 12 Apr 2025
import datetime as _dt                                 # noqa: E402
assert (_dt.date(2025, 4, 12) - _dt.date(2025, 3, 26)).days == OUTAGE_DAYS < 21   # "three disruptions in under three weeks"
FRAUD_CASES_S, FRAUD_RS_S = LK(FRAUD["FY26"][0], 2), RS_CR(FRAUD["FY26"][1])   # "17.25 LAKH", "₹1,300 CRORE"
assert (FRAUD_CASES_S, FRAUD_RS_S) == ("17.25 LAKH", "₹1,300 CRORE")
FRAUD_PER_LAKH_S = f"≈ ₹{fraud_rs_per_lakh_fy26:.0f} PER ₹1 LAKH PAID"   # "≈ ₹4 PER ₹1 LAKH PAID"
assert round(fraud_rs_per_lakh_fy26) == 4
YOY_S = f"+{yoy_vol_nov * 100:.0f}%"                   # "+21%" Nov 2026 vs Nov 2025 ("up about twenty-one percent")
assert YOY_S == "+21%"

# ---------------------------------------------------------------- 6. the signs: CHAPTERS (J: numeral, title, sub) and PAYOFF (U)
CHAPTERS = {
    1: ("I", "A CASH COUNTRY", "BEFORE 2016"),
    2: ("II", "ONE ADDRESS FOR EVERY BANK", "2016: THE IDEA"),
    3: ("III", "THE SHOCK AND THE SPARK", "NOV 2016 – JAN 2020"),
    4: ("IV", "THE CURVE", "2019 – 2026"),
    5: ("V", "WHO PAYS FOR FREE", "THE BILL"),
    6: ("VI", "WHERE IT CAN CRACK", "AND THREE LESSONS"),
}
PAYOFF = {   # kicker, line, accent line (the accent line in green): revealed when the chapter ends (the drop falls)
    1: ("I · A CASH COUNTRY", f"2015-16: {ATM_S} OF DEBIT-CARD USES WERE AT ATMS",
        f"ALL THAT YEAR'S IMPS {IMPS_HOURS_S} OF UPI TODAY"),
    2: ("II · ONE ADDRESS FOR EVERY BANK", "ANY APP, ANY BANK, ONE ADDRESS", f"LIVE {PUBLIC_S} · {LAUNCH_BANKS} BANKS"),
    3: ("III · THE SHOCK AND THE SPARK", f"8 NOV 2016: {SBN_S} OF THE CASH WITHDRAWN", "ZERO SHOP FEE BY LAW FROM JAN 2020"),
    4: ("IV · THE CURVE", f"NOV 2026: {NOV_VOL_S} PAYMENTS", f"{FY_MULT_S} IN NINE YEARS"),
    5: ("V · WHO PAYS FOR FREE", f"TO RUN: ≈ {COST_S} A YEAR (INDUSTRY ESTIMATE)", f"SUPPORT: {SUPPORT_S}, ABOUT A TENTH"),
    6: ("VI · WHERE IT CAN CRACK", f"TWO APPS {TOP2_S} · FRAUD {FRAUD_PER_LAKH_S.replace(' PAID', '')}",
        "CHECK THE NAME BEFORE THE PIN"),
}
LEGEND = ("THE EXCHANGE\n"
          "ONE LAMP = ONE UNIT, SAID ON EVERY PANEL  ·  GREEN = A PAYMENT THAT WENT THROUGH\n"
          "APPS AND BANKS IN PLAIN TYPE ONLY  ·  NO LOGOS DRAWN  ·  " + NOT_AFFILIATED + "\n"
          + NOT_ADVICE)

# ======================================================================== STAGE 2 BLOCK (chapters II-III, 27 Dec 2026)
# Every new on-screen string of chapters 2-3, computed from the blocks above and asserted. Quotes are checked word for
# word against the research file's docstring (copied verbatim into this module's docstring).
_DOC_WORDS = " ".join(__doc__.split())


def QUOTED(s):
    """a phrase the research file quotes (or states) word for word: asserted, then returned"""
    assert " ".join(s.split()) in _DOC_WORDS, s
    return s


# 2A the address (lines 18-19)
VPA_NAME, VPA_BANK = VPA_EXAMPLE.split("@")[0], "@" + VPA_EXAMPLE.split("@")[1]
assert VPA_NAME + VPA_BANK == VPA_EXAMPLE == "name@bank"
IMF_VID = QUOTED("a unique virtual ID")                       # [IMF25] "... identified by a unique virtual ID"
# 2B push / pull, interoperability (lines 20-22)
IMF_PUSHPULL = QUOTED("push (pay) and pull (receive)")        # [IMF25] "free push (pay) and pull (receive) transactions"
IMF_TITLE = QUOTED("Growing Retail Digital Payments: The Value of Interoperability")   # [IMF25] the note's title
# 2C the money stays in the bank; one app, several accounts; two factors (lines 23-25)
IMF_FUNDS = QUOTED("funds remain in users' bank accounts")    # [IMF25]
PIB_MULTI = QUOTED("One mobile app to access multiple bank accounts")   # [PIB25] features
PIB_2FA = QUOTED("two-factor authentication")                 # [PIB26] "Uses two-factor authentication ..."
# 2D QR, IMPS, India Stack, face check (lines 26-29)
PIB_QR = QUOTED("QR Code Payments")                           # [PIB25] features
assert "built over IMPS" in _DOC_WORDS                        # [IMF25] (the research's summary of the note)
STACK = [("IDENTITY", "AADHAAR"), ("PAYMENTS", "UPI"), ("DATA", "DIGILOCKER")]   # [IMF23] identity (Aadhaar), payments
assert "identity (Aadhaar), payments (UPI, APB, AePS) and data (DigiLocker, Account Aggregator)" in _DOC_WORDS   # (UPI ...), data (DigiLocker ...)
FACE_AUTH = QUOTED("Aadhaar-based Face Authentication simplified UPI PIN onboarding")   # [PIB26], 2025
FACE_YEAR = "2025"
assert "2025: \"Aadhaar-based Face Authentication" in _DOC_WORDS
# 2E the launch (lines 30-32)
PILOT_STRIP, PUBLIC_STRIP = f"PILOT · {PILOT_S}", f"PUBLIC · {PUBLIC_S}"
BANKS_S = f"{PILOT_BANKS}"                                    # "21" (one jack = one bank)
LAMP_FIRST = 10_000                                           # 2E: ONE LAMP = 10,000 PAYMENTS
FIRST_LAMPS = FIRST_MONTH / LAMP_FIRST
assert FIRST_LAMPS == 9                                       # ≈ 90,000 = 9 lamps
FIRST_SECS = FIRST_MONTH / per_sec_nov                        # 9.4 s of UPI at Nov 2026's average rate
assert 9 <= FIRST_SECS < 10
FIRST_SECS_S = f"≈ {FIRST_SECS:.0f} SECONDS OF UPI TODAY"     # "≈ 9 SECONDS OF UPI TODAY" (approximate base)
assert FIRST_SECS_S == "≈ 9 SECONDS OF UPI TODAY"
# 2F 11 days, data cost, 8 Nov (lines 33-35)
JIO_DAYS_S = f"{JIO_DAYS.days} DAYS"                          # "11 DAYS" (25 Aug -> 5 Sep 2016)
CAL_DAYS = [f"{d}" for d in range(25, 32)] + [f"{d}" for d in range(1, 6)]    # 25 ... 31 AUG, 1 ... 5 SEP 2016
assert len(CAL_DAYS) - 1 == JIO_DAYS.days == 11
DATA_BEFORE, DATA_AFTER = 10, 10 * (1 - DATA_COST_FALL_2016)  # ONE LAMP = a tenth of the earlier cost: 10 -> 1
assert abs(DATA_AFTER - 1) < 1e-9
DATA_FALL_NEG_S = "−" + DATA_FALL_S                           # "−90%"
DEMON_S = "8 NOV 2016"
assert DEMONETISATION == "8 Nov 2016"
# 3A the shock (lines 36-37)
SBN_LAMPS = round(SBN_SHARE * 100)                            # 86 of 100 lamps go dark
assert SBN_LAMPS == 86 and SBN_S == "≈ 86%"
# 3B card machines that month, on 1B's scale (line 38)
POS_NOV16_LAMPS = POS_NOV2016 / LAMP_QR                       # 15.89 lamps at ONE LAMP = 1 LAKH
assert 15.8 < POS_NOV16_LAMPS < 15.9
# 3C the IMF's words (lines 39-40): typed cards = RECREATIONS of the note's own words
IMF_SHOCK_Q = QUOTED("The November 2016 demonetization shock sharply increased demand for non-cash payment forms")
IMF_CHOSE = "sampled users increasingly chose interoperable UPI"   # the research's SUMMARY (not a quote): plain type only
assert IMF_CHOSE in _DOC_WORDS
# 3D the jump (lines 41-43), ONE LAMP = 1 LAKH, reported, approximate
EARLY_KEYS = ["2016-11", "2016-12", "2017-01"]
EARLY_LAMPS = [MONTHLY[k]["vol"] / LAMP_QR for k in EARLY_KEYS]
assert EARLY_LAMPS == [3, 20, 42]
EARLY_COL = (3, 14)                                           # each column 3 lamps wide, 14 high: room for 42
assert EARLY_COL[0] * EARLY_COL[1] == max(EARLY_LAMPS)
EARLY_DATES = ["NOV 2016", "DEC 2016", "JAN 2017"]
BHIM_S = f"BHIM APP · LAUNCHED {BHIM_LAUNCH.upper()}"         # "BHIM APP · LAUNCHED DEC 2016" [PIB26]
assert BHIM_S == "BHIM APP · LAUNCHED DEC 2016"
# 3F the rule (lines 45-48)
ZERO_FROM_S = f"FROM {ZERO_MDR_FROM.upper()}"                 # "FROM 1 JAN 2020"
assert ZERO_FROM_S == "FROM 1 JAN 2020"
OLD_UPI_PLATE, OLD_DEBIT_PLATE = f"UPI  ≤ {OLD_MDR_S}", f"DEBIT CARDS  ≤ {DEBIT_MDR_S}"   # the caps before 2020
assert "MDR has been made zero for RuPay Debit Card and BHIM-UPI transactions" in _DOC_WORDS   # [PIB25]
LAW_S = "PAYMENT AND SETTLEMENT SYSTEMS ACT S.10A · INCOME-TAX ACT S.269SU"
assert "Section 10A of the Payments and Settlement Systems Act, 2007 and Section 269SU of the Income-tax Act, 1961" in _DOC_WORDS
assert 'debit-card MDR "capped up to 0.90%"' in _DOC_WORDS    # [NPCI-MDR] Q4 (2026): other debit cards keep the cap

# ======================================================================== STAGE 3 BLOCK (chapters IV-V, 27 Dec 2026)
# Every new on-screen string and lamp count of chapters 4-5, computed from the blocks above and asserted. Nothing above
# this line is changed (MODEL BLOCK, FILM BLOCK, STAGE 2 BLOCK and the STATUS constants untouched).
_MON = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]


def MON_S(k):
    """'2019-10' -> 'OCT 2019'"""
    y, m = k.split("-")
    return f"{_MON[int(m) - 1]} {y}"


# 4A the curve (lines 49-54): one lamp column for every month in MONTHLY, x by date (months since the debut month)
CURVE_KEYS = sorted(MONTHLY)                                  # the 37 months with a figure (Aug 2016 ... Nov 2026)
CURVE_X0 = "2016-08"                                          # the debut month = slot 0
CURVE_SLOT = {k: months_between(CURVE_X0, k) for k in CURVE_KEYS}
CURVE_NSLOT = CURVE_SLOT[LATEST] + 1                          # 124 month slots, Aug 2016 -> Nov 2026
assert len(CURVE_KEYS) == 37 and CURVE_KEYS[0] == CURVE_X0 and CURVE_KEYS[-1] == LATEST == "2026-11" and CURVE_NSLOT == 124
CURVE_W = 2                                                   # each column is 2 lamps wide (one lamp = 10 crore a month)
CURVE_ROWS = math.ceil(max(CURVE_LAMPS.values()) / CURVE_W)   # 128 rows for Oct 2026's 254.7 lamps
assert CURVE_ROWS == 128
CURVE_REPORTED = [k for k in CURVE_KEYS if MONTHLY[k]["hand"] == "SECOND"]   # marked "as reported" under the axis
assert all(MONTHLY[k]["hand"] in ("READ", "SECOND") for k in CURVE_KEYS)
CURVE_TINY = [k for k in CURVE_KEYS if CURVE_LAMPS[k] < 1]    # the 2016-17 months: under one lamp each (approximate)
assert CURVE_TINY == ["2016-08", "2016-11", "2016-12", "2017-01"] and all(MONTHLY[k]["approx"] for k in CURVE_TINY)
MILE_TAGS = []                                               # (tag, month key, threshold in lamps)
for _lab, _date, _k in MILESTONES:
    _n = int(_lab.split()[0])
    assert _date == MON_S(_k) and vol(_k) >= _n * BN              # the month passed the mark
    MILE_TAGS.append((f"{_n} BN  ·  {_date}", _k, _n * BN / LAMP_MONTH))
assert [m[0] for m in MILE_TAGS] == ["1 BN  ·  OCT 2019", "5 BN  ·  MAR 2022", "10 BN  ·  AUG 2023", "20 BN  ·  AUG 2025"]
MONTHS_IN_S = f"{m_launch_to_1bn} MONTHS IN"                  # "38 MONTHS IN" ("about three years in")
assert MONTHS_IN_S == "38 MONTHS IN"
DOUBLE_S = f"×{double_23_25:.2f}"                             # "×1.89" (Aug 2023 -> Aug 2025: "nearly double, in two years")
assert DOUBLE_S == "×1.89" and m_10bn_to_20bn == 24
ACI_PLATE = {y: f"{y}  ·  ACI WORLDWIDE  ·  INDIA {ACI_S[y]}" for y in (2022, 2023)}
assert all(ACI_S[y] == PCTS(ACI[y]["share"]) for y in ACI)   # 46% (2022), 49% (2023): ACI, not the IMF
PAYNOW_S = f"PAYNOW LINK  ·  {PAYNOW_LINK.upper()}"            # "PAYNOW LINK · 21 FEB 2023" [MAS23]
assert PAYNOW_S == "PAYNOW LINK  ·  21 FEB 2023"
# 4B the record and November (lines 55-57), on 4A's scale
REC_LAMPS, NOV_LAMPS = CURVE_LAMPS["2026-10"], CURVE_LAMPS["2026-11"]   # 254.7 and 247.2 lamps
BAR_ROWS = 5                                                  # the traffic board's bars: 5 lamps high, filled column by column
BAR_COLS = math.ceil(REC_LAMPS / BAR_ROWS)                    # 51 columns
assert BAR_COLS == 51 and REC_LAMPS > NOV_LAMPS and RECORD_S == f"{vol('2026-10') / BN:.2f} BILLION" == "25.47 BILLION"
assert NOV_VOL_S == f"{vol('2026-11') / BN:.2f} BILLION"
OCT_S, NOV_S = MON_S("2026-10"), MON_S("2026-11")             # "OCT 2026", "NOV 2026"
# 4C ten years in one field (lines 58-61): ONE LAMP = 1 CRORE PAYMENTS (a year)
LAMP_FY = 1 * CRORE
UNIT_FY = "ONE LAMP = 1 CRORE PAYMENTS"
FY17_LAMPS, FY26_LAMPS = ANNUAL["FY17"]["vol"] / LAMP_FY, ANNUAL["FY26"]["vol"] / LAMP_FY   # 1.79 vs 24,161.7
FY_GRID = (172, 141)                                          # 172 x 141 = 24,252 slots; 24,162 drawn (a partial last row)
FY26_N = round(FY26_LAMPS)
assert abs(FY17_LAMPS - 1.79) < 1e-9 and FY26_N == 24_162 and FY_GRID[0] * (FY_GRID[1] - 1) < FY26_N <= FY_GRID[0] * FY_GRID[1]
FY17_S, FY26_S = f"{FY17_LAMPS:.2f} CRORE", f"{IN(FY26_LAMPS)} CRORE"   # "1.79 CRORE", "24,162 CRORE"
assert (FY17_S, FY26_S) == ("1.79 CRORE", "24,162 CRORE") and FY26_LAMPS / FY17_LAMPS > 13_000
FY17_VAL_S, FY26_VAL_S = RS_CR(ANNUAL["FY17"]["val"]), f"₹{ANNUAL['FY26']['val'] / LAKH_CRORE:.0f} LAKH CRORE"
assert (FY17_VAL_S, FY26_VAL_S) == ("₹6,947 CRORE", "₹314 LAKH CRORE")
SRC_FY = "FY 2016-17: MINISTRY OF I&B (2021) · FY 2025-26: RBI BULLETIN, AUG 2026"
BANKS_A, BANKS_B = BANKS["launch 2016"], BANKS["Jul 2026"]   # 21 -> 741 banks live
BANK_GRID = (39, 19)
assert BANK_GRID[0] * BANK_GRID[1] == BANKS_B == 741
PER_USER = txns_per_user_jun26                               # 40.9 payments a month per user signed up (June 2026)
PER_USER_S = "OVER 40"                                       # the voice: "about forty" (40.9: over 40, never 41+ said)
assert 40 < PER_USER < 41
# 4D smaller payments (lines 62-64): ONE LAMP = ₹100 (the average payment)
LAMP_AVG = 100
AVG17_LAMPS, AVGNOV_LAMPS = avg_fy17 / LAMP_AVG, avg_ticket["2026-11"] / LAMP_AVG   # 38.8 vs 12.6 lamps
assert 38 < AVG17_LAMPS < 39 and 12.5 < AVGNOV_LAMPS < 12.7
UNDER500_LAMPS = round(P2M_UNDER_500 * 100)                   # 86 of 100 lamps
assert UNDER500_LAMPS == 86 and UNDER500_S == "86%"
# 4E by count vs by value, the SAME period (FY 2025-26), both RBI (line 65)
COUNT_FY26 = share_digital_fy26                               # 85.76% of all digital payments by count
COUNT_FY26_S = PCTS(COUNT_FY26, 1)                            # "85.8%" (one decimal, like 9.7%)
assert COUNT_FY26_S == "85.8%" and VALUE_SHARE_S == PCTS(share_value_fy26, 1) == "9.7%"
REST_VALUE_S = PCTS(1 - share_value_fy26, 1)                  # "90.3%" of the value moved on other rails
assert REST_VALUE_S == "90.3%"
SRC_RBI_FY26 = "RBI BULLETIN · PAYMENT SYSTEM INDICATORS · FY 2025-26 (PUB. 25 AUG 2026)"
assert "RTGS carries the big money" in STORY                  # the research: RTGS carries most of the value
# 4F eleven countries (lines 66-67)
COUNTRIES_S = f"{COUNTRIES_LIVE} COUNTRIES"                   # "11 COUNTRIES" [PIB26] (24 Aug 2026)
COUNTRY_NAMES = [c.upper() for c in COUNTRIES]
assert COUNTRIES_S == "11 COUNTRIES" and len(COUNTRY_NAMES) == 11
# 5A the running cost (lines 68-70): ONE LAMP = ₹100 CRORE, ten trays of 20
TRAY = 20                                                     # lamps per tray (one tray = ₹2,000 crore)
N_TRAYS = int(COST_LAMPS // TRAY)
assert N_TRAYS * TRAY == COST_LAMPS == 200 and TRAY == SUPPORT_LAMPS     # 10 trays; the 2026-27 budget = one tray
COST_EST = "INDUSTRY ESTIMATE, CITED IN NPCI'S FAQ"               # (not the voice's "cited by NPCI": rule 5)
assert "Industry estimates indicate" in _DOC_WORDS and "~₹20,000 crore annually" in _DOC_WORDS   # [NPCI-MDR] Q10
assert COST_DAY_S == f"≈ ₹{COST_NPCI_FAQ / 365 / CRORE:.0f} CRORE A DAY"
# 5B the incentive (lines 71-73), on the same ₹100-crore scale
PAID_KEYS = ["FY22", "FY23", "FY24"]
PAID_LAMPS = [INCENTIVE_PAID[k] / LAMP_RS for k in PAID_KEYS]   # 13.89, 22.10, 36.31 lamps
PAID_YEARS = ["2021-22", "2022-23", "2023-24"]
assert [round(x, 2) for x in PAID_LAMPS] == [13.89, 22.1, 36.31]
PAID_MULT_S = f"×{INCENTIVE_PAID['FY24'] / INCENTIVE_PAID['FY22']:.1f}"   # "×2.6" (FY22 -> FY24: "more than doubled")
assert PAID_MULT_S == "×2.6"
SRC_PAID = "PIB CABINET RELEASE · 19 MAR 2025, AS REPORTED"
SPLIT = [(0.80, "PAID IN ANY CASE"), (0.10, "IF TECHNICAL DECLINES < 0.75%"), (UPTIME_SHARE, f"IF UPTIME > {UPTIME_MIN:.1%}")]
assert abs(sum(s for s, _ in SPLIT) - 1) < 1e-12 and SPLIT[2][1] == "IF UPTIME > 99.5%"
assert "80% paid unconditionally, 10% only if technical declines < 0.75%, 10% only if uptime > 99.5%" in _DOC_WORDS
SPLIT_YEAR = "THE 2024-25 SCHEME"
assert "₹1,500 crore for FY 2024-25" in _DOC_WORDS
# 5C the bill, paid off (lines 74-75)
REST_LAMPS = COST_LAMPS - SUPPORT_LAMPS                       # 180 lamps (nine trays)
assert REST_LAMPS == 180 and SUPPORT_LAMPS / COST_LAMPS == 0.1
BILL_PLATE = f"{COST_S}  A YEAR"                              # 1C's plate "₹ ?  CRORE A YEAR", filled in
assert BILL_PLATE == "₹20,000 CRORE  A YEAR"
SRC_BUD = "UNION BUDGET 2026-27 · 1 FEB 2026"
SRC_PCI_REST = "WHO CARRIES THE REST: PAYMENTS COUNCIL OF INDIA · 7 AUG 2026"
# 5D wallets (lines 76-77)
PPI_LINE = f"≤ {PPI_S}"                                        # "≤ 1.1%" (up to; "up to 1.1%" is spoken)
PPI_ABOVE_S = f"WALLET (PPI) PAYMENTS TO SHOPS ABOVE ₹{IN(PPI_FLOOR)}"
assert PPI_LINE == "≤ 1.1%" and PPI_FLOOR == 2_000 and '"no charge" to customers' in _DOC_WORDS
PPI_SINCE = "SINCE 1 APR 2023"
SRC_PPI = "NPCI CIRCULAR · 24 MAR 2023, AS REPORTED"
assert "NPCI circular of 24 Mar 2023: from 1 Apr 2023" in _DOC_WORDS
# 5E the plan announced in September 2026 (lines 78-80). The STATUS comes ONLY from FEE_STATUS_S (screen only)
PLAN_HEAD = "THE PLAN ANNOUNCED 15 SEP 2026"
PLAN_ROWS = [f"{MDR_S} ABOVE ₹{IN(NEW_MDR_FLOOR)}", f"CAP {MDR_CAP_S}",
             f"SMALL SHOPS (UP TO ₹{IN(SMALL_MERCHANT_MONTHLY)} A MONTH): EXEMPT", "THE SHOP PAYS, NOT THE CUSTOMER"]
assert PLAN_ROWS[:2] == ["0.4% ABOVE ₹2,000", "CAP ₹300"] and SMALL_MERCHANT_MONTHLY == 1 * LAKH
EX_AMT, EX_FEE = 5_000, mdr(5_000)
EX_S, EX_FEE_S = f"₹{IN(EX_AMT)}", f"₹{EX_FEE:.0f}"           # "₹5,000" -> "₹20"
assert (EX_S, EX_FEE_S) == ("₹5,000", "₹20")
assert "Deferral: NPCI, 13 Oct 2026" in _DOC_WORDS
FEE_STATUS_LINES = FEE_STATUS_S.split("  ·  ")                # ["STATUS: ON HOLD", "AS OF 27 DEC 2026"] (built, never typed)
assert FEE_STATUS_LINES == [f"STATUS: {FEE_STATUS}", f"AS OF {STATUS_AS_OF}"]
# 5F up to ₹2,000 (lines 81-82)
UPTO2000_LAMPS = round(P2M_UP_TO_2000 * 100)                  # 95 of 100 lamps ("more than 95%")
UPTO2000_S = "OVER " + PCTS(P2M_UP_TO_2000)                   # "OVER 95%"
assert UPTO2000_LAMPS == 95 and UPTO2000_S == "OVER 95%"

# on-screen strings of chapter 4 (rule 5: none repeats 3+ consecutive words of a line spoken while it shows)
UNIT_MONTH_IN = "ONE LAMP = 10 CRORE PAYMENTS IN A MONTH"     # (UNIT_MONTH's words; "payments a month" is spoken in 49)
assert UNIT_MONTH_IN.replace(" IN A ", " A ") == UNIT_MONTH and LAMP_MONTH == 10 * CRORE
UNIT_MONTH_L1, UNIT_MONTH_L2 = "ONE LAMP = 10 CRORE", "PAYMENTS IN A MONTH"   # 4A: the unit on two lines
assert UNIT_MONTH_L1 + " " + UNIT_MONTH_L2 == UNIT_MONTH_IN
ACI_PLATE2 = {y: f"ACI {y}: INDIA {ACI_S[y]}" for y in (2022, 2023)}   # "ACI 2022: INDIA 46%"
ACI_NOTE1, ACI_NOTE2 = "ACI WORLDWIDE: INDIA'S SHARE", "OF GLOBAL REAL-TIME VOLUME"
ACI_SRC_S = "ACI: MAR 2023 · APR 2024"                       # [ACI23] [ACI24]: the 2023 and 2024 editions
assert ACI[2022]["report"].endswith("(Mar 2023)") and ACI[2023]["report"].endswith("(Apr 2024)")
SRC_PAYNOW_S = "PAYNOW: SINGAPORE · MAS"
REPORTED_KEY_S = "AS REPORTED · THE REST: RBI"
GAP_S = "NO MONTHLY FIGURE"                                          # 4A: the months without a figure in the research
DOUBLE_SPAN_S = f"IN {m_10bn_to_20bn} MONTHS"                 # "IN 24 MONTHS" (Aug 2023 -> Aug 2025)
assert DOUBLE_SPAN_S == "IN 24 MONTHS"
METER_LABEL4 = "SINCE THIS FILM BEGAN"                         # 1A's meter (a clock at the average rate)
PER_DAY_NOTE = f"{NOV_VOL_S} ÷ {DAYS['2026-11']} DAYS · NOV 2026"   # "24.72 BILLION ÷ 30 DAYS"
assert round(vol("2026-11") / DAYS["2026-11"] / MN) == 824
FIELD26_S = f"FY 2025-26: {FY26_S}"                          # the whole field
USERS_STRIP = f"{USERS_S} USERS SIGNED UP · JUN 2026"
PER_USER_STRIP = f"{PER_USER_S} PAYMENTS PER USER, PER MONTH"
SRC_FY_USERS = "YEARS: MINISTRY OF I&B (2021), RBI BULLETIN (AUG 2026) · USERS: LOK SABHA REPLY, AS REPORTED, 21 JUL 2026"
BANKS_NOTE = "ONE JACK = ONE BANK (PIB, AUG 2026)"                      # [PIB26] "741 live banks" (Jul 2026)
UNIT_AVG = f"ONE LAMP = ₹{LAMP_AVG}  ·  ONE SCALE"
AVG_NOTE = "VALUE ÷ NUMBER OF PAYMENTS · FY 2016-17: MINISTRY OF I&B · NOV 2026: NPCI DATA, AS REPORTED"
UNDER500_LINE = f"UNDER ₹{500}"
assert P2M_UNDER_500 == 0.86                                  # [MoF26] "About 86% of FY 2026 P2M transactions ... below Rs 500"
UNDER500_NOTE1, UNDER500_NOTE2 = "ONE LAMP = 1% · FY 2025-26", "MINISTRY OF FINANCE, AS REPORTED"
SHARE_HEAD = "UPI'S SHARE OF ALL DIGITAL PAYMENTS  ·  FY 2025-26"
REST_VALUE_LINE = f"THE OTHER {REST_VALUE_S} OF THE VALUE"
SRC_RBI_FY26S = "RBI BULLETIN · FY 2025-26 DATA"
ABROAD_NOTE = "LIVE FOR UPI ACCEPTANCE AND/OR REMITTANCES"
assert "UPI is live in 11 foreign countries for UPI Acceptance and/or Cross Border Remittances" in _DOC_WORDS

# on-screen strings of chapter 5 (rule 5 checked with rule4.py)
UNIT_RS_SAME = UNIT_RS + "  ·  THE SAME SCALE"
PAID_NUM_S = ["₹" + IN(INCENTIVE_PAID[k] / CRORE) for k in PAID_KEYS]   # "₹1,389", "₹2,210", "₹3,631" (crore)
assert PAID_NUM_S == ["₹1,389", "₹2,210", "₹3,631"] and [PAID_S[k] for k in PAID_KEYS] == [x + " CRORE" for x in PAID_NUM_S]
PAID_HEAD = "INCENTIVE PAID, ₹ CRORE A YEAR  ·  " + REPORTED
PAID_NOTE = "UPI AND RUPAY DEBIT TOGETHER"
SPLIT_S = [f"{PCTS(sh)}  ·  {lab}" for sh, lab in SPLIT]       # "80%  ·  PAID IN ANY CASE", ...
SPLIT_LAMPS = [round(sh * 10) for sh, _ in SPLIT]             # 8, 1, 1 lamps (ONE LAMP = 10% OF THE SCHEME)
assert SPLIT_LAMPS == [8, 1, 1] and sum(SPLIT_LAMPS) == 10
TRAY_NOTE = f"{COST_LAMPS:.0f} LAMPS  ·  {N_TRAYS} TRAYS OF {TRAY}"     # "200 LAMPS · 10 TRAYS OF 20"
TENTH_S = f"1/{int(COST_LAMPS / SUPPORT_LAMPS)}"               # "1/10"
assert TENTH_S == "1/10"
REST_S = f"THE OTHER {REST_LAMPS:.0f} LAMPS:"                 # "THE OTHER 180 LAMPS:"
WHO_REST_S = "BANKS  ·  PAYMENT COMPANIES"                    # [PCI26] costs "borne by banks and payment service providers"
assert "borne by banks and payment service providers" in _DOC_WORDS
SUPPORT_SUB = "FOR 2026-27  ·  UNION BUDGET"
PPI_HEAD = "WALLETS  ·  A CHARGE THAT ALREADY EXISTS"
PPI_LINK_S = f"ABOVE ₹{IN(PPI_FLOOR)}"
NO_CHARGE_S = '"NO CHARGE" TO CUSTOMERS · ' + SRC_PPI       # [NPCI-PPI] "no charge" to customers (quoted)
PLAN_CARD_ROWS = ["THE SHOP PAYS, NOT THE CUSTOMER", f"{MDR_S} OVER ₹{IN(NEW_MDR_FLOOR)}", f"CAP {MDR_CAP_S}",
                  "SMALL SHOPS: EXEMPT"]
SMALL_NOTE = f"SMALL SHOPS: UP TO ₹{SMALL_MERCHANT_MONTHLY / LAKH:.0f} LAKH A MONTH (FAQ Q24)"   # [NPCI-MDR] Q24
EX_NOTE = f"THE SHOP'S FEE ON A {EX_S} PAYMENT"
assert mdr(EX_AMT) == NEW_MDR * EX_AMT == 20                  # 0.4% of ₹5,000 (under the ₹300 cap)
ANNOUNCED_S, DEFERRED_S = "ANNOUNCED  ·  15 SEP 2026", "DEFERRED  ·  13 OCT 2026"
UPTO_LINE1, UPTO_LINE2 = "OF PAYMENTS TO SHOPS", f"ARE ₹{IN(PPI_FLOOR)} OR LESS"
SCOPE_S = f"ABOVE ₹{IN(NEW_MDR_FLOOR)}: THE PLAN'S SCOPE"

# ======================================================================== STAGE 4 BLOCK (chapter VI, the finale, 27 Dec 2026)
# Every new on-screen string and lamp count of chapter 6 and the finale (and the two chapter-4 fixes), computed from the
# blocks above and asserted. Nothing above this line is changed (MODEL, FILM, STAGE 2, STAGE 3 blocks, STATUS constants).

# 4A (fix): the axis has its own marks, keyed at the axis: a small triangle under a month whose figure is AS REPORTED
# (press reports of NPCI data); the months without any figure are a dashed stretch of the axis, labelled in its break
AXIS_KEY_S = "FIGURE AS REPORTED  ·  UNMARKED MONTHS: RBI"
assert CURVE_REPORTED and all(MONTHLY[k]["hand"] == "SECOND" for k in CURVE_REPORTED)
GAP_FROM, GAP_TO = "2017-01", "2019-09"                       # the big gap: no figure between these two months
assert GAP_FROM in CURVE_KEYS and GAP_TO in CURVE_KEYS and CURVE_KEYS.index(GAP_TO) == CURVE_KEYS.index(GAP_FROM) + 1
# 4E (fix): the screen claims only what the voice says ("The biggest sums still move through RTGS"): no RTGS figure
REST_VALUE_LINE2 = f"THE OTHER {REST_VALUE_S}: OTHER SYSTEMS"  # "THE OTHER 90.3%: OTHER SYSTEMS" (not all RTGS)
RTGS_SUB = "FOR LARGE TRANSFERS"
assert REST_VALUE_LINE2 == "THE OTHER 90.3%: OTHER SYSTEMS"

# 6A outages (lines 83-85): a calendar strip 26 Mar -> 12 Apr 2025, three fault days [OUT25]
_d0 = _dt.date(2025, 3, 26)
OUT_DATES = [_d0 + _dt.timedelta(days=k) for k in range(OUTAGE_DAYS + 1)]     # 18 tiles: 26 Mar ... 12 Apr 2025
OUT_LABELS = [str(d.day) for d in OUT_DATES]
OUT_FAULT_K = [k for k, d in enumerate(OUT_DATES) if f"{d.day} {d.strftime('%b')} {d.year}" in OUTAGES_2025]
assert OUT_FAULT_K == [0, 7, 17] and len(OUT_LABELS) == 18 and OUT_LABELS[0] == "26" and OUT_LABELS[-1] == "12"
OUT_MONTHS = [(0, "MAR 2025"), (OUT_LABELS.index("1"), "APR 2025")]
OUT_DAYS_S = f"{OUTAGE_DAYS} DAYS"                             # "17 DAYS" ("in under three weeks")
OUT_COUNT_S = f"{len(OUTAGES_2025)} DISRUPTIONS"              # "3 DISRUPTIONS"
assert (OUT_DAYS_S, OUT_COUNT_S) == ("17 DAYS", "3 DISRUPTIONS")
OUT_KEY_S = "A DARK LAMP: A DAY UPI WAS DISRUPTED"
OUT_HEAD = "1 OF 3  ·  OUTAGES"
NPCI_PLATE_S = "NPCI  ·  12 APR 2025"                         # its statement is SPOKEN (line 84): not typed
SRC_OUT = "AS REPORTED: NEWS ON AIR · GREATER KASHMIR · 12 APR 2025"
assert OUTAGES_2025[-1] == "12 Apr 2025"
SHARE_LINE6 = "OF DIGITAL PAYMENTS, BY COUNT"                 # 1A's 87% returns (SHARE_S, RBI, Sep 2026)
assert SHARE_LINE6 == SHARE_SUB and SHARE_LAMPS == 87

# 6B fraud, in proportion (lines 86-90) [LS-FRAUD]: calm, no red; ONE LAMP = ₹1,000 (100 lamps = ₹1 lakh paid)
FRAUD_HEAD = "2 OF 3  ·  FRAUD  ·  FY 2025-26"
FRAUD_CASES_L = "CASES"
FRAUD_RS_L = "AMOUNT INVOLVED"
LAMP_FRAUD = 1_000                                           # ₹ per lamp on the rail
RAIL_N = int(LAKH / LAMP_FRAUD)                               # 100 lamps = ₹1 lakh paid
UNIT_FRAUD = "ONE LAMP = ₹1,000"
RAIL_NOTE = f"{RAIL_N} LAMPS = ₹1 LAKH OF UPI PAYMENTS"
FRAUD_SLIVER = fraud_rs_per_lakh_fy26 / LAMP_FRAUD            # the ₹4 as a share of ONE lamp: 0.0041 (0.4 %)
SLIVER_S = f"THE ₹{fraud_rs_per_lakh_fy26:.0f}: {FRAUD_SLIVER * 100:.1f}% OF ONE LAMP"   # "THE ₹4: 0.4% OF ONE LAMP"
assert RAIL_N == 100 and SLIVER_S == "THE ₹4: 0.4% OF ONE LAMP" and 0.003 < FRAUD_SLIVER < 0.005
FRAUD_DERIV_S = f"= {FRAUD_RS_S} ÷ {FY26_VAL_S} PAID"   # "= ₹1,300 CRORE ÷ ₹314 LAKH CRORE PAID" (FY 2025-26 in the header)
assert abs(FRAUD["FY26"][1] / ANNUAL["FY26"]["val"] * LAKH - fraud_rs_per_lakh_fy26) < 1e-9
SRC_FRAUD_1, SRC_FRAUD_2 = "MINISTRY OF FINANCE · LOK SABHA WRITTEN REPLY", "21 DEC 2026 · AS REPORTED: FREE PRESS JOURNAL, INC42"
assert SRC_FRAUD.startswith(SRC_FRAUD_1) and "21 DEC 2026" in SRC_FRAUD
SAFEGUARDS = ["DEVICE BINDING", "PIN  ·  TWO FACTORS", "DAILY LIMITS", "NPCI  ·  FRAUD MONITORING"]   # [LS-FRAUD]
assert "device binding, PIN-based two-factor authentication, daily limits" in _DOC_WORDS and "fraud monitoring" in _DOC_WORDS
SRC_SAFE = "SAFEGUARDS: AS LISTED IN THE SAME REPLY"

# 6C concentration (lines 91-94) [NPCI-APP] [NPCI-CAP]: plain type, no logo, no app colour; ONE LAMP = 1% of UPI payments
CONC_HEAD = "3 OF 3  ·  CONCENTRATION"
UNIT_APP = "ONE LAMP = 1% OF UPI PAYMENTS · NOV 2026"
APP_NAMES = ["PhonePe", "Google Pay"]                         # plain type, as written
APP_LAMPS = [round(APP_SHARE_NOV26[n] * 100) for n in APP_NAMES]       # 45, 32
OTHER_LAMPS = 100 - sum(APP_LAMPS)                            # 23 (all the other apps)
assert APP_LAMPS == [45, 32] and OTHER_LAMPS == 23 and round((1 - APP_SHARE_NOV26["PhonePe"] - APP_SHARE_NOV26["Google Pay"]) * 100) == 23
APP_SHARE_S = [f"≈ {n}%" for n in APP_LAMPS] + [f"≈ {OTHER_LAMPS}%"]     # "≈ 45%", "≈ 32%", "≈ 23%"
assert sum(APP_LAMPS) == round(top2_nov26 * 100) and TOP2_S == "77%"
TOP2_LINE = f"{TOP2_S} TOGETHER"                              # "77% TOGETHER"
OTHERS_L = "ALL OTHER APPS"
CAP_LINE = f"{CAP:.0%} CAP PER APP"                            # "30% CAP PER APP" (not the voice's "on any one app")
CAP_LAMPS = round(CAP * 100)                                 # 30 lamps
assert CAP_LINE == "30% CAP PER APP" and CAP_LAMPS == 30 and APP_LAMPS[0] > CAP_LAMPS and APP_LAMPS[1] > CAP_LAMPS
CAP_ANN_S = f"ANNOUNCED {CAP_ANNOUNCED.upper()}"               # "ANNOUNCED NOV 2020"
CAP_DEADLINES_S = [d.upper() for d in CAP_DEADLINES]          # "31 DEC 2022", "31 DEC 2024", "31 DEC 2026"
assert CAP_ANN_S == "ANNOUNCED NOV 2020" and CAP_DEADLINES_S[-1] == "31 DEC 2026"
CAP_DL_HEAD = "THE COMPLIANCE DEADLINE"
SRC_APP_1, SRC_APP_2 = "NPCI APP DATA FOR NOV 2026 · REPORTED", "INC42 · 15 DEC 2026 · PLAIN TYPE, NO LOGOS"
SRC_CAP_1, SRC_CAP_2 = "CAP AND DEADLINES:", "BUSINESS TODAY, INC42 · 31 DEC 2024"


def STATUS_ROWS(status_s):
    """a STATUS string ('STATUS: ...  ·  AS OF ...') as plate rows: the status's own ' · ' parts on rows of their
    own, the AS OF date last. Built from the constant, so a changed status needs no other edit."""
    head, _, asof = status_s.rpartition("  ·  ")
    return [r.strip() for r in head.split(" · ") if r.strip()] + [asof]


CAP_STATUS_LINES = STATUS_ROWS(CAP_STATUS_S)  # ["STATUS: DEADLINE 31 DEC 2026", "A FURTHER EXTENSION BEING WEIGHED", "AS OF ..."]
assert CAP_STATUS_LINES[0].startswith("STATUS: ") and CAP_STATUS_LINES[-1] == f"AS OF {STATUS_AS_OF}"
assert " · ".join(CAP_STATUS_LINES[:-1]) == f"STATUS: {CAP_STATUS}"

# 6D growth (line 95), on 4A's scale (ONE LAMP = 10 CRORE PAYMENTS IN A MONTH)
YOY_A, YOY_B = "2025-11", "2026-11"
YOY_LAMPS = [CURVE_LAMPS[YOY_A], CURVE_LAMPS[YOY_B]]          # 204.7 vs 247.2 lamps
YOY_VOL_S = [f"{vol(YOY_A) / BN:.2f} BN", f"{vol(YOY_B) / BN:.2f} BN"]   # "20.47 BN", "24.72 BN"
YOY_MON_S = [MON_S(YOY_A), MON_S(YOY_B)]                      # "NOV 2025", "NOV 2026"
assert YOY_VOL_S == ["20.47 BN", "24.72 BN"] and YOY_S == f"+{(YOY_LAMPS[1] / YOY_LAMPS[0] - 1) * 100:.0f}%"
YOY_EXTRA = YOY_LAMPS[1] - YOY_LAMPS[0]                       # 42.5 lamps more
YOY_SPAN_S = "IN 12 MONTHS"
YOY_HEAD = "GROWTH  ·  THE SAME MONTH, A YEAR APART"
YOY_SRC = "NOV 2025 AND NOV 2026: NPCI DATA, AS REPORTED · INC42 · 1 DEC 2026"
CURVE_MINI_S = "THE CURVE, AUG 2016 – NOV 2026"

# 6E three lessons (lines 96-98): short labels, NOT the voice's words; general and usable; for education only
LESSONS = ["WHO PAYS?", AVG_NOV_S.replace("≈ ", "") + " A TIME", "NAME FIRST"]     # "₹1,260 A TIME" (Nov 2026 average)
assert LESSONS == ["WHO PAYS?", "₹1,260 A TIME", "NAME FIRST"]
LESSON_SUBS = [("≈ " + COST_S + " A YEAR", "TO RUN · INDUSTRY ESTIMATE"),
               ("AVERAGE PAYMENT · NOV 2026", PER_USER_S + " A MONTH, PER USER"),
               ("FAST, AND HARD TO REVERSE", "HOW: ON THE PHONE, NEXT")]
assert LESSON_SUBS[1][1] == "OVER 40 A MONTH, PER USER"                  # 4C's figure (June 2026)
assert "fast and hard to reverse" in " ".join(STORY.split()) and PER_USER_STRIP == "OVER 40 PAYMENTS PER USER, PER MONTH"
LESSON_HEAD = "THREE LESSONS"

# 6F the phone (lines 99-100): a GENERIC phone (RECREATION: no app, no logo, no real name)
PHONE_PAY, PHONE_GET = "PAYING", "RECEIVING"
NAME_ROW = "TO: NAME?"
NAME_TAG, PIN_TAG = "1  ·  NAME FIRST", "2  ·  THEN THE PIN"
NOPIN_S = "RECEIVING: NO PIN"
GET_ROW = "FROM: A NAME"
PHONE_NOTE = RECREATION + " · A GENERIC PHONE · NO APP, NO REAL NAME"

# the finale (lines 101-102) and the end screen
METER_LABEL_END = "SINCE THIS FILM BEGAN, AT THAT RATE"     # 1A's call meter, labelled as on 1A
END_METER = METER_RATE * 470.198                              # about 4.5 million at the last frame (a clock)
assert 4.4e6 < END_METER < 4.6e6
CLOSE_1, CLOSE_2 = NOT_ADVICE, NOT_AFFILIATED                 # F.DISCLAIMER on two rows under the board
assert CLOSE_1 + " · " + CLOSE_2 == DISCLAIMER

if __name__ == "__main__":
    print("L030_upi facts: every assert passed (model block + film block)")
    print(f"  hook {PER_SEC_S}/s ({per_sec_nov:,.0f}); share {SHARE_S}; QR {QR_S} vs PoS {POS_S} = {RATIO_S}")
    print(f"  1D ATM {ATM_S} / shop {POSUSE_S}; cards per person {CARD_IN_S} vs {CARD_CN_S}; IMPS {IMPS_S} = {IMPS_HOURS_S}")
    print(f"  IV Nov {NOV_VOL_S} {NOV_VAL_S} {PER_DAY_S}; x{fy_mult_vol:,.0f} vol, x{fy_mult_val:,.0f} val; "
          f"avg {AVG_FY17_S} -> {AVG_NOV_S}; users {USERS_S}")
    print(f"  V cost {COST_S} ({COST_DAY_S}); paid {PAID_S}; support {SUPPORT_S}; fee {MDR_S} cap {MDR_CAP_S}: {FEE_STATUS_S}")
    print(f"  VI top2 {TOP2_S}; cap {CAP:.0%}: {CAP_STATUS_S}; fraud {FRAUD_CASES_S} {FRAUD_RS_S} {FRAUD_PER_LAKH_S}; {YOY_S}")
    print(f"  stage 4: 6A {OUT_COUNT_S} in {OUT_DAYS_S}; 6B {FRAUD_CASES_S} {FRAUD_RS_S} {SLIVER_S}; 6C {APP_SHARE_S} {TOP2_LINE} {CAP_LINE}; {CAP_STATUS_LINES}; 6D {YOY_VOL_S} {YOY_S}; meter at the end {END_METER:,.0f}")
