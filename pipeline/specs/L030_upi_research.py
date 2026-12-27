"""Research for long film L030_upi (7-9 min, airs Wed 13 Jan 2027, 23:30 IST). Fact base only: no script.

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

if __name__ == "__main__":
    lc = lambda x: f"₹{x / LAKH_CRORE:,.2f} lakh crore" if x >= LAKH_CRORE else f"₹{x / CRORE:,.0f} crore"
    print("L030_upi research — latest month", LATEST, "(NPCI via press); latest RBI month", LATEST_RBI)
    for k in ("2016-12", "2019-10", "2022-03", "2023-08", "2025-08", "2026-09", "2026-10", "2026-11"):
        v = M[k]
        print(f"  {k}: {v['vol'] / BN:8.4f} bn" + (f"  {lc(v['val'])}" if v["val"] else "") +
              f"  [{v['hand']}{' ~approx' if v.get('approx') else ''}] {v['src']}")
    print(f"Nov 2026: {per_day_nov / MN:.0f} mn/day, {per_sec_nov:,.0f}/s, {per_min_nov / LAKH:.2f} lakh/min, "
          f"avg ₹{avg_ticket['2026-11']:,.0f}, YoY vol {yoy_vol_nov:+.1%} val {yoy_val_nov:+.1%}, MoM {mom_vol_nov:+.1%}")
    print(f"FY17 -> FY26: x{fy_mult_vol:,.0f} volume (MoF base x{fy_mult_vol_mof:,.0f}), x{fy_mult_val:,.0f} value; "
          f"CAGR {cagr_vol:.0%} / {cagr_val:.0%}; avg ₹{avg_fy17:,.0f} -> ₹{avg_fy26:,.0f}")
    print(f"Milestones: launch->1bn {m_launch_to_1bn} mo, 1->10bn {m_1bn_to_10bn} mo, 10->20bn {m_10bn_to_20bn} mo; "
          f"Mar 2020 -> Nov 2026 x{mult_mar20_nov26:.1f}")
    print(f"Share of digital payments by count: Sep 2026 {share_digital_sep26:.1%}, FY26 {share_digital_fy26:.1%} "
          f"(value {share_value_fy26:.1%}); RBI PSR H1 2026 {PSR_SHARE_H1_2026:.1%}")
    print(f"UPI QR {UPI_QR['2026-09'] / CRORE:.1f} crore vs PoS {POS_MAR2016 / LAKH:.1f} lakh (2016) = x{qr_vs_pos2016:.0f}; "
          f"IMPS FY16 = {imps_year_in_upi_hours:.1f} h of UPI now; debit at ATMs {debit_atm_share_fy16:.1%} (FY16)")
    print(f"Banks {BANKS}; users {USERS_JUN2026 / CRORE:.2f} crore (Jun 2026) -> {txns_per_user_jun26:.1f} payments/user/month")
    print(f"Apps Nov 2026: top2 {top2_nov26:.1%}, top3 {top3_nov26:.1%}; cap {CAP:.0%} due {CAP_DEADLINE}")
    print(f"Incentives paid FY22-24 ₹{incentive_paid_3y / CRORE:,.0f} cr; FY27 BE covers {incentive_cover_fy27:.1%} of "
          f"₹20,700 cr ({incentive_cover_fy27_npci:.0%} of ₹20,000 cr); cost ≈ ₹{cost_per_day_npci / CRORE:.0f} cr/day")
    print(f"Fraud FY26: {fraud_cases_per_mn_fy26:.1f} cases per mn payments, ₹{fraud_rs_per_lakh_fy26:.2f} per ₹1 lakh; "
          f"cases {fraud_case_growth_fy26:+.0%} vs FY25")
    print(f"ACI: India {aci_share_calc[2022]:.1%} of world real-time (2022), {aci_share_calc[2023]:.1%} (2023); "
          f"{COUNTRIES_LIVE} countries; MDR examples {mdr_example}")
    print(f"Title idea: {TITLE_IDEA!r} ({len(TITLE_IDEA)} chars)")
