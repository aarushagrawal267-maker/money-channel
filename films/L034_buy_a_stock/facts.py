r"""L034_buy_a_stock: every number the film shows or says (stage 1, 29 Dec 2026). READ THIS BEFORE ANY CHAPTER.

"What Happens When You Buy a Share in India? Who Holds It?". Long film, 16:9, 6 chapters + a finale, airs Fri 22 Jan
2027, 23:30 IST. A NEW topic (planned as L008_stock_market, "What Actually Happens When You Buy a Stock", never made),
pillar markets, currency INR (lakh / crore). NO NEW RESEARCH: every fact, figure, date and quote comes from
pipeline/specs/L034_buy_a_stock_research.py and pipeline/specs/L034_buy_a_stock_sources.md (built 29 Dec 2026).

Layout of this file:
  1. this docstring: the film's care rules and honesty notes, then the research file's docstring VERBATIM (its sources,
     tag by tag)
  2. THE MODEL BLOCK: lines 233-679 of pipeline/specs/L034_buy_a_stock_research.py copied VERBATIM (constants with their
     source comments, SESSION, NSE_NOV26, T1_TIMELINE, SETTLEMENT_INDIA, NSDL, DEMAT_ACCOUNTS_M, the contract-note
     function and NOTE_A / NOTE_B, CGT, BSE, the quotes, KARVY, REFORMS, NSE_IPF, ECB, the derived values, TRUE_SCALE,
     every assert, TITLE_IDEA / TITLE_ALTERNATES, LATEST, TIME_SENSITIVE, LEFT_OUT, CARE, STORY, PHOTOS). Checked equal
     line by line by stage 1 (assemble_facts34.py). LATER STAGES NEVER EDIT IT.
  3. THE FILM BLOCK (stage 1): formatters, dated source labels, the unit (ONE TIER), every on-screen string of chapter 1,
     the voice's figures for chapters 2-6 (asserted now, so later stages only lay them out), CHAPTERS (the J boards),
     PAYOFF (the U boards), DISCLAIMER, LEGEND.
  4. Later stages ADD their own blocks at the END (above the `__main__` line; never inside 2 or 3). Before adding one,
     scan for names already bound (L033's stage 3 silently re-bound a stage-1 name).
`python3 films/L034_buy_a_stock/facts.py` re-runs every assert and prints a summary.

CARE RULES (the research file's CARE section and the stage-1 brief; every stage, every frame)
- BROKERS AND APPS: none named, shown or implied better or worse; no logos, no branded app screens (drawn phones and apps
  are GENERIC, no real app's design); never "cheapest", "best", "avoid". Zero brokerage is not zero cost; a fee is not a
  scandal. The two tariffs are SCENARIO A (zero delivery brokerage) and SCENARIO B (Rs 20 or 0.1% per order, whichever is
  lower, min Rs 5), "AS PUBLISHED BY LARGE BROKERS" (read 29 Dec 2026); the brokers are named only in the sources file.
- NSE, BSE, NSE Clearing, ICCL / BSE Clearing, NSDL, CDSL and SEBI in PLAIN TYPE only: no logo drawn as artwork. Credited
  photos that show signage (the BSE tower) are fine. A share is drawn as a GENERIC entry / block / tier, never a real
  company's certificate or ticker.
- KARVY only as SEBI found and ordered, attributed and dated, in SEBI's words ("misuse", "unauthorisedly transferred",
  "undisclosed account"; "per NSE's interim report"); no promoter name; no mockery; no "fraud" as a label. Then what
  changed (margin pledge Aug 2020, funds upstreamed Jul 2023, UPI block Jan 2024, direct payout to your demat 11 Nov
  2024, as REFORMS dates them) and what still matters (check your CAS). Never imply brokers in general misuse money.
- NO ADVICE: no security, broker or app recommended; no "buy now"; no return promised. The Rs 10,000 trade and the "four
  round trips a month" are ARITHMETIC ILLUSTRATIONS. Capital-gains tax in ONE dated line (as announced 23 Jul 2024,
  unchanged in Budget 2026), no tax advice. On screen: FOR EDUCATION ONLY · NOT FINANCIAL ADVICE.
- SETTLEMENT SAFETY IS NOT INVESTMENT SAFETY: said plainly where the clearing corporation / guarantee fund (lines 43-45)
  and the IPF (lines 97-98) appear. The IPF covers claims against a defaulting broker, not market losses.
- OWNERSHIP WORDING exactly: "you are the beneficial owner; the depository holds the shares in your demat account, in
  your name" (SEBI FAQ). Never "the company knows your name" or "the broker never touches your shares". "Since November
  2024, bought shares are paid out directly to your demat account."
- NUMBERS WITH DATES: every count (demat accounts, investors, trades, SGF) carries its date on screen. ACCOUNTS ARE NOT
  PEOPLE (24.65 crore demat accounts vs 14 crore unique NSE investors).
- No politics: no ministers, parties or credit to governments; budgets only as "UNION BUDGET, 23 JUL 2024".

HONESTY NOTES
- Every rate and rule carries its effective date: STT 0.1% each side on delivery (unchanged from 1 Apr 2026); NSE
  transaction charge Rs 306.99 + 0.01 IPFT = Rs 307 per crore each side (from 1 Mar 2026); SEBI Rs 10 per crore; stamp
  duty 0.015% on the BUY only (from 1 Jul 2020); GST 18% on brokerage + exchange + SEBI charges; the DP charge on a SELL.
  The contract note is labelled AN EXAMPLE · RATES AS OF 29 DEC 2026.
- "India among the first" on T+1: NEVER "first". Bloomberg (24 Jan 2023): "the second market after China". The US moved
  to T+1 on 28 May 2024, about 16 months after India (27 Jan 2023).
- The 2000 figure is "ABOUT 7-14 DAYS" in CALENDAR days (account-period settlement, NSE's ISMR 2000); T+n counts business
  days: label the first bar so. Paper transfers took "much longer than the two months stipulated in the statutes".
- The matching step has NO published speed: never "microseconds"; the order count per day is not used (trades only).
- All Rs multiples are NOMINAL. US$ only at the ECB cross of 28 Dec 2026 and only for 2026 figures (not used in stage 1).
- BSE's banyan tree "in the mid-1800s" only "as BSE tells it"; BOLT 14 Mar 1995. Open outcry (before NSE's 1994 screens)
  in NSE's own words (ISMR 2000). A New York floor photo only as "A TRADING FLOOR, NEW YORK", never as India.
- Chronology lint: make_beats reads any 4-digit 1000-2099 number in a line's `text` as a year and warns when a later take
  steps back. Years that would step back are on screen only (e.g. NSDL 1996, CDSL 1999, demat-only 2019, Karvy 2019,
  the reforms 2020-2024); the voice says "just before the pandemic", "last November", "that year".

======================================== THE RESEARCH FILE'S DOCSTRING (VERBATIM) ====================================
Research for long film L034_buy_a_stock (7-9 min, airs Fri 22 Jan 2027, 23:30 IST). Fact base only: no script.

Planned as L008_stock_market ("What Actually Happens When You Buy a Stock", never written). The journey of ONE share
purchase in India, from the tap in a broker app to the share in your demat account the next business day. The script
and film agents must use these figures and must not go beyond them. Researched 2026-12-29 (UTC). For education only.

Related films (this long film must go deeper, not repeat them): Short 100_buying_a_share (US, remake of 016: "your money
almost never goes to the company", app = broker -> exchange or market maker, US T+1 since 28 May 2024, "a tiny slice"
via Apple's share count) - DO NOT reuse its Apple slice or its US-centred path; Short 091_zerodha ("Rs 0 brokerage is not
Rs 0 cost", DP charge, STT) - here the costs are a full, sourced contract note, no broker named; Short 151_sensex (index
history), 097_market_cap, 113_stock_splits, 164_bessembinder (returns are concentrated), long L020_index_funds (costs
compound). The long film's own ground: the PLUMBING in India (exchange order book, clearing corporation, depository),
THEN vs NOW (paper, open outcry, 7-14 day settlement -> T+1), WHO HOLDS your share, the WHOLE bill, and the safety net
and its limits (Karvy 2019 and the reforms that followed).

Units: Rs; 1 lakh = 1e5, 1 crore = 1e7, 1 lakh crore = 1e12. "T+n" = n business days after the trade day (holidays and
weekends excluded). Rates and rules change: each carries its effective date; all were checked 29 Dec 2026 (UTC).
READ    = the page / PDF was opened today and the figure read there (SEBI, NSE, NSE Clearing, NSDL, SEC, ECB pages and
          circular PDFs were downloaded and searched in full text).
READ*   = read through a page-reading tool that returns short verbatim quotes (Wikimedia Commons file pages).
SECOND  = seen only second-hand: a search-result snippet, an aggregator, or a summary of a document not opened.
DERIVED = computed here from READ figures (arithmetic below, asserted).
Refused automated reading today: cdslindia.com (403 / Cloudflare), nsdl.co.in and icclindia.com (no connection),
bseindia.com (JavaScript shell only), reuters.com (401), api.openverse.org (429), eparlib.nic.in (no file).
nseindia.com pages answered through a 301 redirect to www.nseindia.in (NSE's own redirect); NSE PDFs on
nsearchives.nseindia.com were read directly.

Sources (tag, date, what was taken):
  [SEBI-T1-2021] SEBI circular SEBI/HO/MRD2/DCAP/P/CIR/2021/628, "Introduction of T+1 rolling settlement on an optional
          basis", 7 Sep 2021. READ (PDF). Exchanges may offer T+1 "on any of the scrips, after giving an advance notice
          of at least one month"; in force "with effect from January 01, 2022"; para 1: SEBI "shortened the settlement
          cycle from T+3 rolling settlement to T+2 w.e.f. April 01, 2003" (circular of 6 Feb 2003).
  [SEBI-T0-2024] SEBI circular SEBI/HO/MRD/MRD-PoD-3/P/CIR/2024/20, 21 Mar 2024, "Introduction of Beta version of T+0
          rolling settlement cycle on optional basis...". READ (PDF). T+1 "fully implemented w.e.f. January 27, 2023";
          beta "for a limited set of 25 scrips and with a limited number of brokers"; T+0 session "09:15 AM to 1:30 PM";
          in force "with effect from March 28, 2024"; also "India's depository ecosystem has visibility of individual
          client level holdings in digital form".
  [SEBI-T0-2024b] SEBI circular SEBI/HO/MRD/MRD-PoD-3/P/CIR/2024/172, 10 Dec 2024. READ (PDF). Optional T+0 extended to
          "top 500 scrips in terms of market capitalization as on December 31, 2024", bottom 100 first, "next bottom 100
          companies every month"; "All stock brokers are allowed to participate"; applicable from 31 Jan 2025 (QSB,
          custodian and block-window parts from 1 May 2025).
  [NSE-T0] NSE page "T+0 Settlement Cycle" (updated 22 Dec 2026). READ. "Introduction of Beta version of T+0 rolling
          settlement cycle on optional basis in addition to the existing T+1 settlement cycle in Equity Cash Markets
          w.e.f. March 28, 2024."
  [SEBI-RS-2001] SEBI letter IES/42365/2001, 20 Dec 2001, "Rolling Settlement w.e.f December 31, 2001". READ.
          "Compulsory Rolling Settlement on T+5 basis has been introduced for 414 scrips since July 02, 2001 on all
          exchanges"; remaining scrips moved "from the weekly settlement" ("account period settlement") to T+5 rolling
          from "Monday, December 31, 2001".
  [SEBI-T3-2002] SEBI circular, 30 Jan 2002. READ. "shorten the rolling settlement cycle from the present T+5 to T+3. The
          compulsory rolling settlement on T+3 basis would commence from April 01, 2002."
  [BS-T1-EXPL] Business Standard (BS Web Team), "Stock market settlement cycles: India's shift from T+2 to T+1
          explained", 1 Aug 2023. READ. NSE, BSE and MSE announced (Nov 2021) phasing "beginning on February 25, 2022"
          with "the bottom 100 stocks"; then "the next bottom 500 stocks" on the last Friday of each month "till January
          2023"; "On January 27, 2023 India's domestic equity market shifted to the T+1 settlement cycle."
  [BS-T1-2023] Bloomberg (Dhwani Pandya) via Business Standard, "India bluechips to shift to world's fastest settlement
          cycle T+1 this week", 24 Jan 2023. READ. "making the South Asian nation the second market after China to
          switch to the so-called T+1 system"; "Starting Jan. 27 ... together comprising 80% of the country's equity
          market".
  [SEC-2024] SEC press release 2024-62, 21 May 2024. READ. US conversion to T+1 "will take place on May 28, 2024"; T+3
          adopted "in 1993", replacing settlement "within five business days"; T+2 in 2017. Gensler: "For everyday
          investors who sell their stock on a Monday, shortening the settlement cycle will allow them to get their money
          on Tuesday."
  [NSE-TS] NSE page "Trading System" (Equities, updated 28 Feb 2024). READ. "NSE operates on the 'National Exchange for
          Automated Trading' (NEAT+) system, a fully automated screen based trading system, which adopts the principle
          of an order driven market."; "Orders are first numbered and time-stamped on receipt and then immediately
          processed for potential match."; "Price priority means that if two orders are entered into the system, the
          order having the best price gets the higher priority. Time priority means if two orders having the same price
          are entered, the order that is entered first gets the higher priority."; "The best buy order is matched with
          the best sell order."; "Limit Price/Order - An order that allows the price to be specified while entering the
          order into the system. Market Price/Order - An order to buy or sell securities at the best price obtainable at
          the time of entering the order."; "For shares that are traded in the compulsory dematerialised mode the market
          lot of these shares is one."
  [NSE-PREOPEN] NSE page "Pre-Open Session" (updated 4 Sep 2026). READ. "The pre-open session shall be for a period of
          15 minutes i.e. from 9:00 am to 9:15 am": order entry 9:00-9:10 (market orders only to 9:05; random close in the
          last 2 minutes), matching 9:10-9:12, buffer 9:12-9:15. [SEBI-CAS-2026] SEBI circular
          HO/47/11/11(3)2025-MRD-POD2/I/2765/2026, 16 Jan 2026. READ (PDF). Closing Auction Session (CAS) in the cash
          segment "from August 03, 2026"; the new pre-open framework "from September 07, 2026".
  [NSE-CAS] NSE page "Closing Auction Session (CAS)". READ. Phase 1 only for stocks with derivatives; CAS "from 3:30 pm
          to 3:40 pm"; "Continuous Trading for Non-CAS Securities: Session timings are 9:15 am to 3:30 pm."
          [NSE-TIMINGS] NSE "Market Timings" page. READ. "Normal / Odd lot market Open 09:15 hrs", "Close 15:30 hrs".
  [NSE-ABOUT] NSE page "About NSE" (updated 1 Sep 2026). READ. "NSE was the first exchange in India to implement
          electronic or screen-based trading which began its operations in 1994".
  [ISMR-2000] NSE, "Indian Securities Market - A Review" (ISMR) 2000, ch. 2 "National Stock Exchange" and ch. 6
          "Secondary Market - Clearing and Settlement" (nsearchives PDFs). READ. Ch. 2: "Before NSE was set up, the trading
          on stock exchanges in India used to take place through open outcry without use of information technology for
          immediate matching or recording of trades."; "The trading system is an anonymous order driven system."; "operates
          on a strict price time priority"; paper era: "the process of transfer took much longer than the two months
          stipulated in the statutes, and a large proportion of transactions ended up as bad delivery due to faulty
          compliance of paper work. Theft, forgery, mutilation of certificates and other irregularities were rampant.";
          NSCCL "has adopted novation in clearing and settlement and stands as counter party for all trades. In case one of
          the parties to trade goes under the water, NSCCL steps in to assume all its liabilities and completes the
          settlement."; NSE set up NSDL in 1996. Ch. 6: account-period trades "are not settled immediately but only after a
          period of about 7 to 14 days from the date of transaction"; NSE's 1999-2000 bad-delivery ratio "0.23%"
          (Sept 2000: "0.02%"); demat "80.1% of total delivery based settlement in 1999-2000 and 99.1% in September 2000";
          NSE's account-period table runs to "Day 22" for the pay-out of rectified bad deliveries.
  [NSE-MP-DEC26] NSE Economic Policy & Research, "Market Pulse" Vol. 8 Issue 12, December 2026 (created 21 Dec 2026;
          data to Nov 2026). READ (351-page PDF). NSE cash market (CM) average daily turnover Nov 2026 Rs 1,27,562 crore
          ("Rs 1.3 lakh crore", "five-month high", +22% YoY); Nov 2026 monthly CM turnover "Rs 25.5 lakh crore";
          "the number of trades executed in the CM segment declined 5.0% MoM to 81.43 crore during November" (trades =
          (buy trades + sell trades)/2); average trade size Rs 31,330; ADT FY26 Rs 1,05,517 crore, FY27TD (Apr-Nov 2026)
          Rs 1,25,354 crore; turnover shares Nov 2026: individuals 30.1%, proprietary 32.5%, foreign 15.8%, DIIs 14.0%.
  [NCL-ABOUT] NSE Clearing Ltd, "About Us" (updated 21 Oct 2026). READ. "Established in 1996 as the first clearing
          corporation in India to provide settlement guarantee."; "Core Settlement Guarantee Fund of over INR 12000 crores
          (USD 1.4 billion)"; "clearing an average of 10 crores (100 million) transactions daily with peak reaching up to
          30 crores (300 million) per day"; "was the first clearing corporation to accelerate cash equities settlement
          under T+1 settlement cycle"; formerly National Securities Clearing Corporation Ltd (NSCCL); CIN U67120MH1995...
          (incorporated 1995).
  [NCL-SGF-NOV26] NSE Clearing, "Contribution to Core SGF" for November 2026 (PDF). READ. Total Rs 13,728.11 crore, of
          which capital market segment Rs 601.76 crore.
  [NCL-CM] NSE Clearing, "Equities - Clearing & Settlement" (updated 10 Mar 2026). READ. "A multilateral netting
          procedure"; obligations "on provisional basis by 09:00 PM on T day and on Final basis by 09:00 AM on T + 1 day";
          "Currently all settlements are conducted on T+1 basis"; sellers' securities due "on the pay-in day by 10.30
          a.m."; "the payout is released by NCL directly to the demat accounts of clients by 3.30 p.m."; SEBI circular of
          "June 5, 2024" mandated payout "credited directly to the client account. This is to protect clients' securities
          and to ensure that the stock brokers segregate securities of the client or clients so that they are not
          vulnerable to misuse."; go-live circular CMPT64925 (6 Nov 2024: "Go live 11-Nov-2024"); payout deadline moved to
          3:30 pm "from existing 1:30 pm" (SEBI, 10 Oct 2024); UPI block: SEBI circular of "June 23, 2023" ("blocked funds
          in investor's bank account, instead of transferring them upfront to the trading member"); "NSE Clearing Ltd has
          introduced the said facility from January 1, 2024."; T+0 trades "executed on trading day till 1:30 pm".
  [SEBI-CC] SEBI, "List of Clearing Corporations" (read 29 Dec 2026). READ. "BSE Clearing Limited. (Formerly known as
          Indian Clearing Corporation Limited)"; "NSE Clearing Limited".
  [NSDL-STORY] NSDL, "Our Story" (nsdl.com, last updated 29 Dec 2026). READ. "Established in August 1996"; "the
          paper-based settlement of trades caused substantial problems like bad delivery and delayed transfer of title";
          "The enactment of the Depositories Act in August 1996 paved the way"; "NSDL commenced its operations in November
          1996 and became India's first and leading depository"; "NSDL coined the word 'demat'".
  [NSDL-STATS] NSDL, "NSDL at a Glance (November 30, 2026)". READ. Client accounts active 4,80,93,972; added in the month
          5,05,090; "Average number of accounts opened per day since November 1996" 6,274; demat holders in "99.40% of all
          PIN codes"; demat custody value Rs 583.54 lakh crore (US$ 6,304 billion); Nov 2026 NSE equity settlement (single
          side) Rs 9,45,532 crore.
  [NSDL-CAS] NSDL, "Know Your CAS". READ. "NSDL CAS is a single statement of all your investments in the securities
          market."; "Since it comes from the depository directly, CAS reflects true status of your investments."; monthly
          if there was a transaction, half-yearly (Sept/March) otherwise.
  [NSDL-CHARGES] NSDL, "Charges". READ. "While NSDL doesn't directly charge investors, it levies uniform charges on its
          DPs, who then establish their own fee structures for their clients."
  [SEBI-FAQ-DEP] SEBI, "Frequently Asked Questions on Depository System" (updated to 21 Dec 2012). READ (PDF). Registered
          vs beneficial owner: "When physical shares are converted into electronic form, the depository becomes
          'Registered owner' in the books of the company"; "the depository holds the securities in a fiduciary capacity on
          behalf of the investors ... Hence, the actual investor is the 'Beneficial Owner' (BO)"; benefits: "Elimination of
          risks associated with physical certificates such as bad delivery, fake securities, delays, thefts etc."; "No odd
          lot problem, even one share can be traded".
  [SEBI-DEMAT-2018] SEBI PR 49/2018, 3 Dec 2018, and PR of 27 Mar 2019 ("Transfer of securities held in physical mode -
          clarification"). READ. Transfers "shall not be processed unless the securities are held in dematerialized form";
          in force "from April 1, 2019"; "does not prohibit the investor from holding the shares in physical form".
  [SEBI-RTA-CHARTER] SEBI circular SEBI/HO/MIRSD/MIRSD_RTAMB/P/CIR/2021/670, 26 Nov 2021, Investor Charter for RTAs.
          READ (PDF). "Rights of investors: Receive all the benefits/ material information declared by the Company.
          Actively participate in the AGM / EGM of the company & E-voting events so as to be a part of the decision
          making of the Company's business resolutions."
  [BS-DEMAT-NOV26] Business Standard (Kairavi Lukka), "Demat additions in Nov slowest in 6 months despite strong mkt
          rally", 7 Dec 2026. READ. "The total number of demat accounts in India has now reached 246.52 million as of
          November 30."; additions 2.57 million in Nov (3.36 million in Oct).
  [BS-DEMAT-100M] Business Standard (Samie Modak), "New milestone: Demat accounts surpass 100 million for the first
          time", 5 Sep 2022. READ. 100.5 million in Aug 2022; "India's demat account tally was 40.9 million in March 2020
          just before the outbreak of Covid-19".
  [BS-DEMAT-FY22] Business Standard (Sundar Sethuraman), 15 Apr 2022. READ. 89.7 million at FY22 end (CDSL 63M, NSDL
          26.7M).
  [BS-DEMAT-15CR] Business Standard (Sunainaa Chadha), 18 Apr 2024. READ. "151 million as of March 2024".
  [BS-DEMAT-200M] Business Standard (Sundar Sethuraman), 13 Aug 2025. READ. "202.1 million at the end of" July 2025;
          "this figure does not equate to unique investors ... The count of unique investors is estimated at 120 million."
  [NSE-PR-FEB26] NSE press release, 12 Feb 2026, "Investor accounts at NSE cross 25 crore (250 million)". READ (PDF).
          Unique registered investors 12.7 crore on 31 Jan 2026, "having crossed the 12-crore mark on September 22nd,
          2025"; "NSE's Investor Protection Fund (IPF) has grown by 18.5% YoY to Rs 2,791 crore as of December 31st, 2025."
  [BT-14CR] Business Today (Basudha Das), "From 4 crore to 14 crore investors...", 19 Dec 2026. READ. "The National Stock
          Exchange (NSE) crossed 14 crore unique registered investors on December 17, 2026, compared with just four crore in
          March 2021."; "it took NSE over 25 years to reach four crore investors".
  [NSE-STT-2026] NSE circular NSE/FATAX/73524 (Circular Ref. 02/2026), 31 Mar 2026. READ (PDF). After the Finance Act
          2026 (assent 30 Mar 2026), from 1 Apr 2026: delivery purchase of an equity share "0.1 per cent ... (No Change)"
          payable by purchaser; delivery sale "0.1 per cent (No Change)" payable by seller; only option/futures rates rose.
  [NSE-TXN-2026] NSE circular NSE/FA/73061, 27 Feb 2026, "Revision in Transaction Charges". READ (PDF). Cash market, from
          1 Mar 2026: transaction charges "Rs. 306.99 each side" + NSE IPFT contribution "Rs. 0.01 each side" = "Rs. 307 each
          side" per crore of traded value (before: Rs 297 + Rs 10 = Rs 307).
  [NSE-LEVIES] NSE page "SEBI Turnover Fees, STT and Other levies" (updated 17 Apr 2026). READ. SEBI turnover fee "0.0001
          per cent ... (Rs.10 per crore)"; stamp duty on "Transfer of Security other than debenture on delivery basis
          0.015% Buyer"; "The Finance Act, 2019 (No. 7 of 2019) has introduced amendment in The Indian Stamp Act, 1899 ...
          with effect from July 1, 2020, being the notified date, stamp duty is levied and collected by Clearing
          Corporations"; GST on stock brokers' services "18.00%".
  [BROKER-TARIFFS] Published tariff pages of three large Indian brokers, read 29 Dec 2026 (named only in the sources
          file, NEVER on screen). READ. Delivery brokerage: Rs 0 at one; "Rs 20 or 0.1% per executed order whichever is
          lower, minimum Rs 5" at two. DP charge per scrip sold: Rs 15.34 incl. GST (Rs 3.5 CDSL + Rs 9.5 broker + Rs 2.34
          GST) at one; Rs 3.5 depository + Rs 16.5 broker + GST (= Rs 23.60) at two. CDSL fee Rs 3.5 (Rs 3.25 for women
          first holders). NSE transaction charge shown as 0.00307% by all three; GST 18% on brokerage + transaction + SEBI
          charges.
  [BUDGET-2024] Union Budget 2024-25 speech, 23 Jul 2024 (indiabudget.gov.in PDF). READ. "Short term gains on certain
          financial assets shall henceforth attract a tax rate of 20 per cent"; long-term gains "12.5 per cent";
          exemption raised "from Rs 1 lakh to Rs 1.25 lakh per year"; listed assets held "more than a year" are long-term.
  [BS-BUDGET26] Business Standard (Rahul Goreja), 1 Feb 2026. READ. Budget 2026 "saw no changes to long-term capital gains
          (LTCG) tax rates"; listed equity "LTCG taxed at 12.5 per cent without indexation after 12 months; gains up to
          Rs 1.25 lakh exempt".
  [SEBI-KARVY-2019] SEBI order WTM/AB/SEBI/MIRSD/HO/36/2019 (Ananta Barua, WTM), 29 Nov 2019, on the ex parte ad interim
          order of 22 Nov 2019 against Karvy Stock Broking Ltd (KSBL). READ (PDF). Interim directions: KSBL "prohibited from
          taking new clients"; depositories "not to act upon any instruction given by KSBL in pursuance of power of
          attorney"; per NSE's interim report, in an undisclosed demat account "the securities worth Rs. 2300 crore
          (approx.) of more than 95,000 clients, were unauthorizedly transferred into this account by KSBL, by misusing the
          PoA given by its clients. The securities of fully paid clients were also pledged by KSBL to generate funds for its
          own/group entities use."; "Forensic audit ... is in progress"; SEBI circular of 20 Jun 2019 had required client
          securities pledged by brokers to be unpledged by 30 Sep 2019.
  [PTI-KARVY-2019] PTI via Deccan Herald, "Karvy: 90% investors get back securities on Sebi action", 2 Dec 2019. READ.
          "Of these, 95,000 clients, nearly 83,000 of them have got back their securities"; "nearly 90 per cent".
  [BS-KARVY-2023] Business Standard (Khushboo Tiwari), 28 Apr 2023. READ. SEBI's final order barred KSBL and its promoter
          "from accessing the securities market for seven years for diverting client funds worth Rs 1,443 crore"; "penalty
          of Rs 21 crore for misusing power of attorney (PoA) granted by the clients"; terminals suspended Dec 2019.
  [SEBI-PLEDGE-2020] SEBI circular SEBI/HO/MIRSD/DOP/CIR/P/2020/28, 25 Feb 2020, and SEBI/HO/MIRSD/DOP/CIR/P/2020/143,
          29 Jul 2020. READ (PDFs). Aim: "mitigates the risk of misappropriation or misuse of client's securities"; client
          collateral "only by way of 'margin pledge', created in the Depository system"; "title transfer collateral
          arrangements ... shall be prohibited"; implemented "with effect from August 01, 2020", title-transfer allowed
          "only upto August 31, 2020".
  [SEBI-UPSTREAM-2023] SEBI circular SEBI/HO/MIRSD/MIRSD-PoD-1/P/CIR/2023/84, 8 Jun 2023, and implementation circular
          30 Jun 2023. READ (PDFs). "no clients' funds shall be retained by SBs/ CMs on End of Day (EoD) basis"; funds
          upstreamed to clearing corporations as "cash, lien on FDR ... or pledge of units of Mutual Fund Overnight Schemes";
          in force "from July 01, 2023" (some clauses from 1 Sep 2023).
  [BS-QSB-2024] Business Standard (Khushboo Tiwari), 11 Nov 2024. READ. SEBI directed qualified stock brokers (QSBs) "to
          offer either the facility of trading supported by block amount in the cash segment or the 3-in-1 trading account
          facility"; "The block mechanism for the secondary market has been optional since January 2024"; "The new mandate
          for QSBs will take effect from February 1, 2025."
  [NSE-IPF-2024] NSE press release, 13 Aug 2024. READ (PDF). IPF limit raised "from the current amount of Rs. 25 Lakh to
          Rs. 35 Lakh per investor per claim", for claims against members "declared defaulter or ... expelled".
  [BS-BSE150] Business Standard (Sachin P Mampatta), "150 years from the Banyan Tree: The story of BSE...", updated 18 Jul
          2025. READ. Informal beginnings "traced back to the 1850s. A group of around 20-22 stockbrokers began meeting and
          trading under a banyan tree"; "In 1875, a little more than two dozen brokers formed an association by
          contributing Rs 1 each" - The Native Share and Stock Brokers' Association; timeline "Jul 9, 1875"; "Mar 14, 1995:
          Launches on-line trading (BOLT) system"; "Apr 1, 2003: Introduces T+2 settlement"; tower construction began 1973.
          [BS-BSE140] Business Standard (Sachin P Mampatta), "140 years of BSE: Banyan Tree to BOLT", 9 Jul 2015. READ.
          Same 1875 founding and "Mar 14, 1995: BSE on-line trading (BOLT) system introduced"; "Mar 22, 1999: CDSL set up";
          its body text says "banyan tree in the 1840s" and BOLT "in 1997" (internal inconsistency: see LEFT_OUT).
  [ECB] ECB euro reference rates, 28 Dec 2026. READ. EUR 1 = USD 1.0677 = INR 99.8255 (USD/INR cross DERIVED below).
  [COMMONS] Wikimedia Commons file and category pages, read 29 Dec 2026. READ* (see PHOTOS).
  [SECOND] CDSL: founded 1999 (CDSL's own overview, search snippet), incorporated 12 Dec 1997, depository business from
          15 Jul 1999 (aggregators); NSE trading accounts "28 crore" (Dec 2026, news snippets); CAS timing revised to
          3:30-3:40 pm from 7 Dec 2026 (broker explainers; NSE's page READ shows 3:30-3:40 now); BSDA demat accounts: no
          AMC up to Rs 4 lakh holdings, Rs 100 for Rs 4-10 lakh (SEBI circular 28 Jun 2024, via taxguru/search snippets);
          DDPI (SEBI circular 4 Apr 2022) replacing broad powers of attorney - implementation date unclear.
"""

# ===================================================================================================================
# ============ THE MODEL BLOCK: pipeline/specs/L034_buy_a_stock_research.py lines 233-679, VERBATIM ===============
# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================
# ===================================================================================================================
from datetime import date

LAKH, CRORE, LAKH_CRORE = 1e5, 1e7, 1e12
M = 1e6

# ================================================================ 1. the tap and the order book (today)
SESSION = dict(pre_open=("9:00", "9:15"), pre_open_entry=("9:00", "9:10"), pre_open_match=("9:10", "9:12"),
               normal=("9:15", "15:30"), closing_auction_fo_stocks=("15:30", "15:40"))   # IST [NSE-PREOPEN] [NSE-CAS]
PRE_OPEN_NEW_FRAMEWORK_FROM = "7 Sep 2026"      # [SEBI-CAS-2026]
CAS_FROM = "3 Aug 2026"                         # [SEBI-CAS-2026]; current 3:30-3:40 window [NSE-CAS]; revision date SECOND
NSE_TRADING_SYSTEM = "NEAT+ (fully automated, screen based, order driven)"          # [NSE-TS]
MATCHING_RULE = "price-time priority: best price first; at the same price, the earlier order first"  # [NSE-TS] [ISMR-2000]
MARKET_LOT_DEMAT = 1                            # [NSE-TS] "the market lot of these shares is one"
ORDER_TYPES = {"limit": "you set the price", "market": "best price obtainable at the time of entering the order"}  # [NSE-TS]
NSE_SCREEN_TRADING_FROM = 1994                  # [NSE-ABOUT]
CONTINUOUS_SECONDS = (15 * 60 + 30 - (9 * 60 + 15)) * 60   # 9:15 -> 15:30 = 22,500 s

# NSE cash market, November 2026 [NSE-MP-DEC26]
NSE_NOV26 = dict(adt_crore=1_27_562, month_turnover_lakh_crore=25.5, trades_crore=81.43, avg_trade_rs=31_330,
                 adt_fy26_crore=1_05_517, adt_fy27td_crore=1_25_354, adt_nov25_crore=1_04_576,
                 share_individuals=0.301, share_prop=0.325, share_foreign=0.158, share_dii=0.140)
NSE_CLEARING_TXNS_PER_DAY = dict(average=10 * CRORE, peak=30 * CRORE)   # all segments [NCL-ABOUT]

# ================================================================ 2. the clearing corporation and settlement
CLEARING_CORPS = {"NSE": "NSE Clearing Ltd (formerly NSCCL; incorporated 1995, 'established in 1996')",
                  "BSE": "BSE Clearing Ltd (formerly Indian Clearing Corporation Ltd)"}   # [NCL-ABOUT] [SEBI-CC]
NOVATION = "the clearing corporation 'stands as counter party for all trades'"           # [ISMR-2000]
CORE_SGF_NOV26_CRORE = 13_728.11              # NSE Clearing, all segments [NCL-SGF-NOV26]
CORE_SGF_CM_NOV26_CRORE = 601.76              # capital market segment share [NCL-SGF-NOV26]
T1_TIMELINE = [  # what happens to one delivery trade (NSE) [NCL-CM]; all times IST
    ("T, during market hours", "order matched on the exchange (price-time priority)"),
    ("T, by 9:00 pm", "provisional obligations sent to brokers"),
    ("T+1, by 9:00 am", "final obligations"),
    ("T+1, by 10:30 am", "sellers' shares must be in the settlement pool (securities pay-in)"),
    ("T+1, by 3:30 pm", "shares paid out directly into the buyer's demat account (since Nov 2024)"),
]
DIRECT_PAYOUT = dict(sebi_circular="5 Jun 2024", nse_go_live="11 Nov 2024", payout_deadline="3:30 pm (was 1:30 pm)")

# Settlement cycle in India, by date (business days after the trade unless noted)
SETTLEMENT_INDIA = [  # (from, cycle, days_for_bar, source)
    ("to 2001 (weekly 'account period')", "about 7 to 14 days from the date of transaction", 14, "[ISMR-2000] [SEBI-RS-2001]"),
    ("2 Jul 2001 (414 scrips); 31 Dec 2001 (all)", "T+5", 5, "[SEBI-RS-2001]"),
    ("1 Apr 2002", "T+3", 3, "[SEBI-T3-2002]"),
    ("1 Apr 2003", "T+2", 2, "[SEBI-T1-2021] [BS-BSE150]"),
    ("25 Feb 2022 -> 27 Jan 2023 (phased)", "T+1", 1, "[BS-T1-EXPL] [SEBI-T0-2024]"),
]
SETTLEMENT_DAYS_BY_YEAR = {2000: 14, 2002: 3, 2003: 2, 2023: 1}   # bar heights; 2000 = upper end of '7 to 14' CALENDAR days
T1_OPTIONAL_ALLOWED = "1 Jan 2022"            # [SEBI-T1-2021] (circular 7 Sep 2021)
T1_FIRST_PHASE = "25 Feb 2022"                # bottom 100 stocks [BS-T1-EXPL]
T1_COMPLETE = date(2023, 1, 27)               # [SEBI-T0-2024] "fully implemented w.e.f. January 27, 2023"
T1_LAST_BATCH_SHARE = 0.80                    # "80% of the country's equity market" moved on 27 Jan 2023 [BS-T1-2023]
T0 = dict(beta_from="28 Mar 2024", beta_scrips=25, session="9:15 am - 1:30 pm",
          top500_from="31 Jan 2025", top500_basis="market cap as on 31 Dec 2024")   # [SEBI-T0-2024] [SEBI-T0-2024b]
PAPER_TRANSFER_STATUTE_MONTHS = 2             # transfers "took much longer than the two months stipulated" [ISMR-2000]
BAD_DELIVERY_NSE = {"1999-2000": 0.0023, "Sep 2000": 0.0002}     # ratio to net deliveries [ISMR-2000]
DEMAT_SHARE_OF_DELIVERY_NSE = {"1999-2000": 0.801, "Sep 2000": 0.991}   # [ISMR-2000]
US_SETTLEMENT = {"before 1993": "within five business days", 1993: "T+3", 2017: "T+2", "28 May 2024": "T+1"}  # [SEC-2024]
US_T1 = date(2024, 5, 28)
CHINA_NOTE = "Bloomberg: India 'the second market after China' to switch to T+1 (Jan 2023)"   # [BS-T1-2023]

# ================================================================ 3. the depository and what you own
NSDL = dict(established="Aug 1996", operations_from="Nov 1996", depositories_act="Aug 1996",
            accounts_30nov26=4_80_93_972, added_nov26=5_05_090, per_day_since_1996=6_274,
            pin_code_coverage=0.994, custody_lakh_crore=583.54)    # [NSDL-STORY] [NSDL-STATS]
CDSL_FOUNDED = 1999                           # [BS-BSE140] "Mar 22, 1999: CDSL set up"; CDSL's own "1999" SECOND
DEMAT_ONLY_TRANSFERS_FROM = "1 Apr 2019"      # [SEBI-DEMAT-2018]; holding paper still allowed
BENEFICIAL_OWNER = ("the depository is the registered owner in the company's books, holding 'in a fiduciary capacity'; "
                    "you are the 'Beneficial Owner' with all the benefits")                    # [SEBI-FAQ-DEP]
OWNER_RIGHTS = ("receive all the benefits declared by the company (dividends, bonus, splits)",
                "take part and vote in the AGM / EGM and e-voting")                           # [SEBI-RTA-CHARTER]
# Demat accounts in India (NSDL + CDSL), millions of ACCOUNTS (not people)
DEMAT_ACCOUNTS_M = {"Mar 2020": 40.9, "Mar 2022": 89.7, "Aug 2022": 100.5, "Mar 2024": 151.0,
                    "Jul 2025": 202.1, "Nov 2026": 246.52}
DEMAT_SOURCES = {"Mar 2020": "[BS-DEMAT-100M]", "Mar 2022": "[BS-DEMAT-FY22]", "Aug 2022": "[BS-DEMAT-100M]",
                 "Mar 2024": "[BS-DEMAT-15CR]", "Jul 2025": "[BS-DEMAT-200M]", "Nov 2026": "[BS-DEMAT-NOV26]"}
DEMAT_ACCOUNTS_DEC_1996 = 0                   # NSDL began operations in Nov 1996 [NSDL-STORY]
# Unique registered investors at NSE (PEOPLE by PAN), crore
NSE_UNIQUE_INVESTORS_CRORE = {"Mar 2021": 4, "22 Sep 2025": 12, "31 Jan 2026": 12.7, "Apr 2026": 13, "17 Dec 2026": 14}
NSE_YEARS_TO_4_CRORE = 25                     # "over 25 years" [BT-14CR]

# ================================================================ 4. the contract note (one Rs 10,000 delivery buy, sold later at Rs 10,000)
TRADE_VALUE = 10_000
STT_DELIVERY = 0.001                          # 0.1% buy AND 0.1% sell, unchanged from 1 Apr 2026 [NSE-STT-2026]
NSE_TXN_PER_CRORE = 306.99                    # each side, from 1 Mar 2026 [NSE-TXN-2026]
NSE_IPFT_PER_CRORE = 0.01                     # each side [NSE-TXN-2026]
SEBI_FEE_PER_CRORE = 10                       # [NSE-LEVIES]
STAMP_DELIVERY_BUY = 0.00015                  # 0.015% buyer only, from 1 Jul 2020 [NSE-LEVIES]
GST = 0.18                                    # on brokerage + exchange + SEBI charges (and on DP charges) [NSE-LEVIES] [BROKER-TARIFFS]
STAMP_DUTY_FROM = "1 Jul 2020"
DP_FEE_DEPOSITORY = 3.5                       # CDSL per debit (Rs 3.25 for women first holders) [BROKER-TARIFFS]
SCENARIOS = {   # brokers NEVER named on screen; both observed on large brokers' tariffs, 29 Dec 2026 [BROKER-TARIFFS]
    "A: zero delivery brokerage": dict(brokerage=lambda v: 0.0, dp_incl_gst=15.34),
    "B: Rs 20 or 0.1% (min Rs 5) per order": dict(brokerage=lambda v: max(5.0, min(20.0, 0.001 * v)),
                                                  dp_incl_gst=round((3.5 + 16.5) * 1.18, 2)),
}


def contract_note(value, brokerage_fn, dp_incl_gst):
    """Line items for one delivery buy and one delivery sell of `value` rupees on NSE (no rounding)."""
    out = {}
    for side in ("buy", "sell"):
        b = brokerage_fn(value)
        txn = (NSE_TXN_PER_CRORE + NSE_IPFT_PER_CRORE) / CRORE * value
        sebi = SEBI_FEE_PER_CRORE / CRORE * value
        lines = dict(brokerage=b, stt=STT_DELIVERY * value, exchange=txn, sebi=sebi,
                     stamp=STAMP_DELIVERY_BUY * value if side == "buy" else 0.0,
                     gst=GST * (b + txn + sebi),
                     dp=dp_incl_gst if side == "sell" else 0.0)
        lines["total"] = sum(lines.values())
        out[side] = lines
    out["round_trip"] = out["buy"]["total"] + out["sell"]["total"]
    return out


NOTE = {k: contract_note(TRADE_VALUE, s["brokerage"], s["dp_incl_gst"]) for k, s in SCENARIOS.items()}
NOTE_A, NOTE_B = NOTE["A: zero delivery brokerage"], NOTE["B: Rs 20 or 0.1% (min Rs 5) per order"]

# Capital gains on listed equity (context only, one line) [BUDGET-2024] [BS-BUDGET26]
CGT = dict(stcg=0.20, stcg_before=0.15, ltcg=0.125, ltcg_before=0.10, exemption=1.25 * LAKH, exemption_before=1 * LAKH,
           long_term_after_months=12, announced="23 Jul 2024", unchanged_in="Budget 2026 (1 Feb 2026)")

# ================================================================ 5. then: BSE, open outcry, paper
BSE = dict(banyan_tree="1850s (BS 2025; BS 2015 body text says 1840s)", brokers_under_tree="around 20-22",
           association="The Native Share and Stock Brokers' Association", founded=date(1875, 7, 9),
           founders_fee_rs=1, bolt=date(1995, 3, 14), tower_construction_began=1973)   # [BS-BSE150] [BS-BSE140]
OPEN_OUTCRY_QUOTE = ("Before NSE was set up, the trading on stock exchanges in India used to take place through open outcry "
                     "without use of information technology for immediate matching or recording of trades.")  # [ISMR-2000]
PAPER_QUOTE = ("Theft, forgery, mutilation of certificates and other irregularities were rampant.")            # [ISMR-2000]
NSDL_PAPER_QUOTE = "the paper-based settlement of trades caused substantial problems like bad delivery and delayed transfer of title"  # [NSDL-STORY]

# ================================================================ 6. protections and their limits
KARVY = dict(interim_order=date(2019, 11, 22), order_on_representations=date(2019, 11, 29),
             securities_crore=2_300, clients=95_000, got_back=83_000,        # [SEBI-KARVY-2019] [PTI-KARVY-2019]
             final_order=date(2023, 4, 28), ban_years=7, penalty_crore=21, diverted_crore=1_443)   # [BS-KARVY-2023]
REFORMS = [  # dated, as SEBI / NSE Clearing put them
    ("20 Jun 2019", "brokers must unpledge client securities by 30 Sep 2019 (SEBI circular cited in the Karvy order)"),
    ("1 Aug 2020 (title transfer ended 31 Aug 2020)", "collateral only as a 'margin pledge' inside your own demat account"),
    ("1 Jul 2023", "no client money may stay with brokers overnight: upstreamed to clearing corporations"),
    ("1 Jan 2024", "UPI block: money stays blocked in your bank account until settlement (optional)"),
    ("11 Nov 2024", "bought shares paid out directly to the client's demat account, not via the broker's pool"),
    ("1 Feb 2025", "large brokers (QSBs) must offer the UPI-block or 3-in-1 facility"),
]
NSE_IPF = dict(limit_per_claim=35 * LAKH, limit_before=25 * LAKH, from_date="13 Aug 2024",
               corpus_crore=2_791, corpus_date="31 Dec 2025")             # [NSE-IPF-2024] [NSE-PR-FEB26]

# ================================================================ dated conversion (only for 2026 figures)
ECB = dict(date="28 Dec 2026", usd=1.0677, inr=99.8255)                    # [ECB]
USD_INR = ECB["inr"] / ECB["usd"]                                          # cross rate ≈ 93.50

# ================================================================ derived values (computed, then asserted)
CRORE_ACCOUNTS = DEMAT_ACCOUNTS_M["Nov 2026"] * M / CRORE                  # 24.65 crore
demat_mult_2020_2026 = DEMAT_ACCOUNTS_M["Nov 2026"] / DEMAT_ACCOUNTS_M["Mar 2020"]      # ≈ 6.0x
cdsl_accounts_nov26 = DEMAT_ACCOUNTS_M["Nov 2026"] * M - NSDL["accounts_30nov26"]        # ≈ 198.4M (mixed sources)
cdsl_share_nov26 = cdsl_accounts_nov26 / (DEMAT_ACCOUNTS_M["Nov 2026"] * M)              # ≈ 80%
accounts_per_investor = (DEMAT_ACCOUNTS_M["Nov 2026"] * M / CRORE) / NSE_UNIQUE_INVESTORS_CRORE["17 Dec 2026"]  # ≈ 1.76
investor_mult_2021_2026 = NSE_UNIQUE_INVESTORS_CRORE["17 Dec 2026"] / NSE_UNIQUE_INVESTORS_CRORE["Mar 2021"]   # 3.5x
nov26_trading_days = NSE_NOV26["month_turnover_lakh_crore"] * LAKH_CRORE / (NSE_NOV26["adt_crore"] * CRORE)   # ≈ 20
trades_per_day = NSE_NOV26["trades_crore"] * CRORE / round(nov26_trading_days)          # ≈ 4.07 crore
trades_per_second = trades_per_day / CONTINUOUS_SECONDS                                  # ≈ 1,800 (average, 9:15-15:30)
ats_check = NSE_NOV26["month_turnover_lakh_crore"] * LAKH_CRORE / (NSE_NOV26["trades_crore"] * CRORE)  # ≈ Rs 31,300
adt_usd = NSE_NOV26["adt_crore"] * CRORE / USD_INR                         # ≈ $13.6B a day (ECB cross, 28 Dec 2026)
adt_yoy = NSE_NOV26["adt_crore"] / NSE_NOV26["adt_nov25_crore"] - 1      # +22%
order_vs_avg_trade = TRADE_VALUE / NSE_NOV26["avg_trade_rs"]               # our order ≈ a third of an average trade
t1_ahead_of_us_days = (US_T1 - T1_COMPLETE).days                           # 487 days ≈ 16 months
t1_years_since_t2 = 2023 - 2003                                            # 20 years on T+2
settle_then_now = SETTLEMENT_INDIA[0][2] / SETTLEMENT_INDIA[-1][2]         # 14 -> 1 (calendar vs business: label!)
years_bse = 2026 - BSE["founded"].year                                     # 151
years_bolt_to_t1 = T1_COMPLETE.year - BSE["bolt"].year                     # 28
a_buy, a_sell, a_rt = NOTE_A["buy"]["total"], NOTE_A["sell"]["total"], NOTE_A["round_trip"]
b_buy, b_sell, b_rt = NOTE_B["buy"]["total"], NOTE_B["sell"]["total"], NOTE_B["round_trip"]
a_rt_pct, b_rt_pct = a_rt / TRADE_VALUE, b_rt / TRADE_VALUE                # ≈ 0.38% / 0.69%
stt_round_trip = NOTE_A["buy"]["stt"] + NOTE_A["sell"]["stt"]             # Rs 20
stt_share_a = stt_round_trip / a_rt                                        # ≈ 53% of scenario A's bill
dp_share_a = NOTE_A["sell"]["dp"] / a_rt                                   # ≈ 41%
exchange_plus_sebi_rt = 2 * (NOTE_A["buy"]["exchange"] + NOTE_A["buy"]["sebi"])   # ≈ Rs 0.63 round trip
breakeven_rise_a = a_rt_pct                                                # price must rise ≈ 0.38% just to cover costs
dp_pct_on_1000_sale = NOTE_A["sell"]["dp"] / 1_000                         # flat DP fee on a Rs 1,000 sale ≈ 1.5%
FREQ_ROUND_TRIPS_PER_YEAR = 48                                             # ASSUMPTION: 4 round trips a month (illustration)
freq_cost_a = FREQ_ROUND_TRIPS_PER_YEAR * a_rt                             # ≈ Rs 1,804 a year on the same Rs 10,000
freq_cost_share = freq_cost_a / TRADE_VALUE                                # ≈ 18%
ltcg_example_gain = 2 * LAKH                                               # ILLUSTRATION ONLY: Rs 2 lakh long-term gain in a year
ltcg_example_tax = (ltcg_example_gain - CGT["exemption"]) * CGT["ltcg"]    # Rs 9,375 (before any cess/surcharge)
sgf_vs_cm = CORE_SGF_CM_NOV26_CRORE / CORE_SGF_NOV26_CRORE                 # CM segment ≈ 4.4% of Core SGF
karvy_got_back_share = KARVY["got_back"] / KARVY["clients"]                # ≈ 87% ("nearly 90 per cent")
ipf_raise = NSE_IPF["limit_per_claim"] / NSE_IPF["limit_before"] - 1      # +40%

# true-scale pictures for the designer (exact values; ratio says whether one linear frame works)
TRUE_SCALE = {
    "HOOK: settlement then vs now (shrinking timeline)": dict(
        points=[(s[0], s[1], s[2]) for s in SETTLEMENT_INDIA], linear_ok=True,
        note="bars of 14 / 5 / 3 / 2 / 1; LABEL the first bar 'about 7-14 days (2000)' - calendar days, the rest business "
             "days; optional ghost bar 'paper transfer: often more than 2 months' (no number on it)"),
    "The order's path (one map, times)": dict(
        steps=["app (your SEBI-registered broker)", "NSE order book (price-time priority)",
               "NSE Clearing (counterparty to both sides)", "depository (NSDL / CDSL)", "your demat account"],
        times=T1_TIMELINE, linear_ok=True, note="the matching step has NO published time: show it as 'matched', not ms"),
    "Contract note: Rs 10,000 vs the round-trip bill (scenario A)": dict(
        a=TRADE_VALUE, b=a_rt, ratio=a_rt / TRADE_VALUE, linear_ok=False,
        note="0.38%: on a 1,000 px bar the bill is ~4 px - draw the full bar, then ZOOM into a 'magnified' strip where the "
             "Rs 37.59 splits into STT 20.00, DP 15.34, stamp 1.50, exchange+SEBI 0.63, GST 0.11"),
    "Same bill, line by line (scenario A vs B)": dict(a=NOTE_A, b=NOTE_B, linear_ok=True,
        note="two stacked bars, Rs: A 37.59 vs B 69.45; the STT block (Rs 20) is identical in both"),
    "Demat accounts, millions (accounts, not people)": dict(points=DEMAT_ACCOUNTS_M, start=("Nov 1996", 0),
        linear_ok=True, note="40.9 (Mar 2020) -> 246.52 (Nov 2026) = 6x; add NSE's 14 crore unique investors as a second, "
                             "lighter bar so viewers see accounts > people"),
    "NSE investors: 4 crore took 25+ years; the next 10 crore took ~6": dict(points=NSE_UNIQUE_INVESTORS_CRORE,
        linear_ok=True, note="Mar 2021 -> 17 Dec 2026"),
    "One trading day at NSE (Nov 2026 average)": dict(trades_per_day=trades_per_day, adt_rs=NSE_NOV26["adt_crore"] * CRORE,
        linear_ok=True, note="~4 crore trades and ~Rs 1.28 lakh crore a day; ~1,800 trades a second on average"),
}

# ================================================================ asserts: sources agree with each other
assert abs(nov26_trading_days - 20) < 0.05                                 # 25.5 lakh crore / 1,27,562 crore = 20 days
assert abs(ats_check / NSE_NOV26["avg_trade_rs"] - 1) < 0.01             # turnover / trades matches NSE's average trade size
assert abs(sum(v for k, v in NOTE_A["buy"].items() if k != "total") - a_buy) < 1e-9
assert NOTE_A["buy"]["stt"] == NOTE_A["sell"]["stt"] == 10.0 and NOTE_A["sell"]["stamp"] == 0
assert NSE_TXN_PER_CRORE + NSE_IPFT_PER_CRORE == 307                      # [NSE-TXN-2026] total outflow unchanged
assert abs((NSE_TXN_PER_CRORE + NSE_IPFT_PER_CRORE) / CRORE - 0.0000307) < 1e-12   # = 0.00307% shown by brokers
assert SCENARIOS["B: Rs 20 or 0.1% (min Rs 5) per order"]["brokerage"](TRADE_VALUE) == 10.0   # 0.1% of 10,000 < Rs 20
assert SCENARIOS["B: Rs 20 or 0.1% (min Rs 5) per order"]["dp_incl_gst"] == 23.60
assert abs(15.34 - (3.5 + 9.5) * 1.18) < 0.001                            # broker A's DP fee incl. GST checks out
assert T1_COMPLETE == date(2023, 1, 27) and US_T1 == date(2024, 5, 28)
assert DEMAT_ACCOUNTS_M["Aug 2022"] > 100 > DEMAT_ACCOUNTS_M["Mar 2022"]
assert list(DEMAT_ACCOUNTS_M.values()) == sorted(DEMAT_ACCOUNTS_M.values())
assert 0.79 < cdsl_share_nov26 < 0.81                                     # consistent with CDSL ≈ 80% of accounts
assert [s[2] for s in SETTLEMENT_INDIA] == [14, 5, 3, 2, 1]
assert KARVY["got_back"] < KARVY["clients"] and KARVY["final_order"].year - KARVY["interim_order"].year == 4

# ================================================================ asserts: what a narrator may say (fixes the rounding)
assert SESSION["pre_open"] == ("9:00", "9:15") and SESSION["normal"] == ("9:15", "15:30")   # "nine fifteen to three thirty"
assert CONTINUOUS_SECONDS == 22_500
assert round(NSE_NOV26["adt_crore"] / 1e5, 2) == 1.28                    # "about 1.28 lakh crore rupees a day" (Nov 2026)
assert 4.0e7 < trades_per_day < 4.1e7                                     # "about four crore trades a day"
assert 1_790 < trades_per_second < 1_820                                  # "about 1,800 trades every second, on average"
assert round(adt_usd / 1e9, 1) == 13.6                                    # "about $13.6 billion a day" (ECB cross 28 Dec 2026)
assert round(adt_yoy * 100) == 22
assert 0.31 < order_vs_avg_trade < 0.33                                   # "about a third of the average trade"
assert round(CRORE_ACCOUNTS, 2) == 24.65                                  # "24.65 crore demat accounts" / "almost 25 crore"
assert round(demat_mult_2020_2026) == 6 and demat_mult_2020_2026 > 6      # "six times since March 2020"
assert investor_mult_2021_2026 == 3.5                                     # NSE investors 4 crore -> 14 crore
assert 1.7 < accounts_per_investor < 1.8                                  # accounts outnumber investors (mixed sources: words only)
assert t1_ahead_of_us_days == 487 and 15 < t1_ahead_of_us_days / 30.44 < 16.1   # "about 16 months before the US"
assert t1_years_since_t2 == 20                                            # "twenty years on T+2"
assert years_bse == 151 and BSE["founded"] == date(1875, 7, 9)            # "founded in 1875"
assert years_bolt_to_t1 == 28
assert round(a_buy, 2) == 11.87 and round(a_sell, 2) == 25.71 and round(a_rt, 2) == 37.59   # scenario A
assert round(b_buy, 2) == 23.67 and round(b_sell, 2) == 45.77 and round(b_rt, 2) == 69.45   # scenario B
assert 0.0037 < a_rt_pct < 0.0038 and 0.0069 < b_rt_pct < 0.0070          # "under 0.4%" / "about 0.7%"
assert stt_round_trip == 20.0 and 0.53 < stt_share_a < 0.54               # "Rs 20 of it is one tax: STT" / "more than half"
assert 0.40 < dp_share_a < 0.41
assert round(exchange_plus_sebi_rt, 2) == 0.63                            # "the exchange and SEBI together: 63 paise"
assert round(NOTE_A["buy"]["stamp"], 2) == 1.50                           # "Rs 1.50 stamp duty, on the buy only"
assert round(NOTE_A["buy"]["gst"] + NOTE_A["sell"]["gst"], 2) == 0.11       # "GST: 11 paise" (zero-brokerage case)
assert round(dp_pct_on_1000_sale * 100, 1) == 1.5                         # flat DP fee = 1.5% of a Rs 1,000 sale
assert 1_800 < freq_cost_a < 1_810 and round(freq_cost_share * 100) == 18 # "four round trips a month: about Rs 1,800 a year"
assert ltcg_example_tax == 9_375                                          # illustration only, never a recommendation
assert round(CORE_SGF_NOV26_CRORE) == 13_728 and CORE_SGF_NOV26_CRORE > 12_000   # "over 13,700 crore" (Nov 2026)
assert NSE_IPF["limit_per_claim"] == 35 * LAKH and round(ipf_raise * 100) == 40
assert KARVY["securities_crore"] == 2_300 and KARVY["clients"] == 95_000  # "about 2,300 crore, more than 95,000 clients"
assert 0.85 < karvy_got_back_share < 0.9                                  # "nearly 83,000 of them" / "nearly 90%" (PTI)
assert CGT["stcg"] == 0.20 and CGT["ltcg"] == 0.125 and CGT["exemption"] == 125_000

# ================================================================ title (owner brief: <= 60 chars, searchable phrase first)
TITLE_IDEA = "What Happens When You Buy a Share in India? Who Holds It?"
TITLE_ALTERNATES = ["What Happens When You Buy a Share in India: Tap to Demat",
                    "Buying a Share in India: Who Holds It, and What It Costs",
                    "What Happens When You Buy a Share in India? 14 Days to 1"]
assert all(len(t) <= 60 for t in [TITLE_IDEA] + TITLE_ALTERNATES)
assert all(("Buy a Share in India" in t) or t.startswith("Buying a Share in India") for t in [TITLE_IDEA] + TITLE_ALTERNATES)

LATEST = dict(demat="246.52 million demat accounts on 30 Nov 2026 (Business Standard, 7 Dec 2026); NSDL alone 4,80,93,972",
              investors="NSE: 14 crore unique registered investors on 17 Dec 2026 (Business Today, 19 Dec 2026)",
              nse="NSE cash market Nov 2026: ADT Rs 1,27,562 crore; 81.43 crore trades in the month (Market Pulse, Dec 2026)",
              sgf="NSE Clearing Core SGF Rs 13,728.11 crore (Nov 2026)",
              charges="STT 0.1% each side (unchanged 1 Apr 2026); NSE Rs 307/crore each side (1 Mar 2026); stamp 0.015% buy")

TIME_SENSITIVE = {
    "charges": "NSE transaction charge Rs 306.99 + IPFT 0.01 per crore from 1 Mar 2026; BSE revises its cash charges from 1 "
               "Jan 2027 (not used here). Re-check NSE's latest FA circular on the voice day.",
    "demat": "Dec 2026 demat totals (due early Jan 2027) may be out before the voice day; if used, read the source and keep "
             "the date on screen.",
    "closing auction": "CAS times changed in 2026 (3:15-3:35 from 3 Aug; 3:30-3:40 now per NSE's page). The film needs only "
                       "'9:15 to 3:30'; mention the auction in one line at most.",
    "T+0": "Optional T+0 exists (top 500 scrips, phased from 31 Jan 2025) but its usage is not sourced here: say 'optional', "
           "never 'popular' or 'widely used'.",
    "rates": "USD/INR 93.50 is the ECB cross rate of 28 Dec 2026; convert only 2026 figures, with the date on screen.",
}

LEFT_OUT = """
- Matching speed ("microseconds", "milliseconds") and NSE's daily ORDER count: no NSE-published figure found today (NSE's
  live 'No. of Orders' widget is not a citable dated figure). BSE's 2015 claim ("half a million orders in a second", BS
  2015) is old and second-hand. Show the match as instant-looking but say no number.
- "India was the FIRST major market on T+1": NOT SAID. Bloomberg (Jan 2023): "the second market after China"; China's
  regime is partly different (aggregator notes). Say "one of the first, ahead of the US by about 16 months", or quote
  Bloomberg with its date.
- Demat accounts in 2012 ("crossed 20 million", BS 30 May 2012): the article's own split (NSDL 10.21M + CDSL "nearly 8
  million") does not add up to 20M. Dropped from the chart.
- NSDL's "Number of certificates eliminated (Approx.) (in Crore) 13,233": unit/meaning unclear; not used.
- Demat accounts vs investors: 24.65 crore ACCOUNTS (depositories) vs 14 crore unique investors (NSE, by PAN). Never call
  accounts "investors" or "Indians who own shares".
- CDSL's exact start dates (incorporated 12 Dec 1997; operations 15 Jul 1999): aggregators only. Say "1999".
- BSE: banyan-tree decade differs (BS 2025: "1850s"; BS 2015 body: "1840s") - say "in the mid-1800s, under a banyan
  tree, BSE says its brokers began" only with "as BSE tells it"; BOLT: both BS timelines say 14 Mar 1995, the 2015 body
  text says 1997 - use 1995. The Rs 1 subscriptions, Petit's 25 shares and later chairmen: colourful, not needed.
- 1992 securities scam, badla, named brokers or speculators of any era: out (people + allegations; not needed).
- Karvy: the promoter's name, the group companies' business and the lenders' dispute (SAT) are left out; only SEBI's
  interim findings (2019, prima facie, "per NSE's interim report") and the final order (2023, as reported by BS).
- DDPI (SEBI circular 4 Apr 2022, replaced broad powers of attorney): implementation date not confirmed today. Optional
  one-word mention at most.
- Full-service brokers' percentage brokerage and SEBI's brokerage ceiling: not verified today. The film shows only the
  two observed tariffs (Rs 0; Rs 20 or 0.1%) and says "brokerage varies; check yours".
- Annual maintenance charges (AMC) and BSDA slabs: SECOND (SEBI circular 28 Jun 2024 via taxguru). Optional, words only.
- T+0 usage statistics, closing-auction disputes, F&O (STT on futures/options rose 1 Apr 2026): out of scope.
- NSE Clearing's SGF in 2000 ("over Rs. 2,339 crore", ISMR 2000) vs Core SGF 2026 (Rs 13,728 crore): different fund
  rules - no then/now comparison.
- The NSE press release's political sentence (credit to a political leader) and any government credit: out (no politics).
- Any company used as "what one share is": none chosen. If the script needs a slice, it must use a shares-outstanding
  figure from a filing read on build day, labelled with its date (100_buying_a_share already used Apple).
- Holiday-specific examples (e.g. a trade before 26 Jan 2027): NSE's 2027 holiday list not read. Use "Monday -> Tuesday,
  if neither is a holiday".
"""

CARE = """
BROKERS AND APPS. None named, shown, or implied as better or worse (no logos, no app screenshots with brands). Tariffs are
  "Scenario A / B, as published by large brokers on 29 Dec 2026". Never "cheapest", "best", "avoid". Zero brokerage is not
  zero cost; a fee is not a scandal.
REGULATORS' FINDINGS. Karvy only as SEBI found or ordered, attributed and dated: "In November 2019, SEBI's interim order
  said Karvy Stock Broking had moved about Rs 2,300 crore of securities of more than 95,000 clients into an undisclosed
  account, misusing powers of attorney (per NSE's interim report)." Then: "In April 2023, SEBI's final order barred the
  broker and its promoter for seven years and fined them Rs 21 crore (Business Standard)." No promoter name, no mockery,
  no new allegations, no "fraud" as a label beyond SEBI's words ("misuse", "unauthorisedly transferred").
NO FEAR-MONGERING. The Karvy chapter ends on what changed (pledge system 2020, funds upstreamed 2023, direct payout 2024,
  UPI block) and on what still matters (check your CAS). Do not imply that brokers in general misuse money.
NO ADVICE. No security, broker or app recommended; no "buy now"; no return promised. On screen: "For education only. Not
  investment advice." The Rs 10,000 trade and the "4 round trips a month" are arithmetic illustrations, not strategies.
  Capital-gains tax: one dated line, no tax advice ("rates as announced 23 Jul 2024; check your own situation").
SETTLEMENT SAFETY IS NOT INVESTMENT SAFETY. Say it plainly: the clearing corporation guarantees that the trade settles; it
  does not protect the price. The IPF (Rs 35 lakh per claim) covers claims against a defaulting broker, not market losses.
WORDING OF OWNERSHIP. "You are the beneficial owner; the depository holds the shares in your demat account, in your name"
  (SEBI FAQ). Do not say "the company knows your name" or "the broker never touches your shares" (brokers' pool accounts
  still exist for some cases, per NSE Clearing). Say "since November 2024, bought shares are paid out directly to your
  demat account".
NUMBERS WITH DATES. Every count (demat, investors, trades, SGF) carries its date on screen. Accounts are not people.
POLITICS. None: no ministers, no parties, no credit to governments; budgets only as "Union Budget, 23 Jul 2024".
"""

STORY = """
Hook + six chapters, ~1,300-1,600 words, facts only from this file. One Rs 10,000 order, followed from tap to demat.

HOOK (<= 45 s). Frame 0, true scale: a long bar "ABOUT 7-14 DAYS (2000)" beside a stub "T+1 (TODAY)". In 2000, NSE's own
review said a trade here settled "about 7 to 14 days" after it was made, and "in many cases" a paper transfer "took much
longer than the two months stipulated in the statutes"; today the shares land in your demat account the next business day, by 3:30 pm. Then the
second contrast: one tap - and at least four institutions touch the trade (broker, exchange, clearing corporation,
depository). Promise: follow one Rs 10,000 order through all of them, see every rupee of the bill, and find out who
actually holds your share. OPEN LOOP A: "Your app shows the share. But is it holding it?" (pays ch. 4). OPEN LOOP B:
"There is a bill of about Rs 38 hidden in this trade - more than half of it is one tax." (pays ch. 5). OPEN LOOP C: "And
in 2019, one broker moved its clients' shares into its own account. What stops that now?" (pays ch. 6).

1. THE TAP (9:00-9:15 am). Your app = a SEBI-registered stockbroker. Two order types in plain words: limit (you set the
   price) vs market (best price available now) - NSE's own definitions. Pre-open 9:00-9:15 (orders collected, one opening
   price found), normal market 9:15 am-3:30 pm. Then (1994): NSE brings screen trading; before it, "open outcry" in a
   trading hall (ISMR 2000 quote). Loop: "Your order is now one line in a very long book."

2. THE BOOK (the exchange). NSE's NEAT+ book: every order "time-stamped on receipt"; best price first, then earliest
   first; the buyer and seller never learn each other's names (anonymous). Scale, Nov 2026: about 4 crore trades a day,
   about Rs 1.28 lakh crore changing hands a day (~$13.6B), ~1,800 trades a second on average; our Rs 10,000 is about a
   third of an average trade. Then: BSE's story as BSE tells it - brokers under a banyan tree, an association in 1875,
   screens (BOLT) on 14 Mar 1995. Loop: "Matched. But you have not paid, and the seller has not delivered."

3. THE MIDDLE (the clearing corporation, T to T+1). NSE Clearing becomes the buyer to every seller and the seller to
   every buyer ("stands as counter party for all trades", NSE 2000) - so a broker's failure does not break your trade. A
   Core Settlement Guarantee Fund of Rs 13,728 crore (Nov 2026). The overnight clock: obligations by 9 pm, final by 9 am,
   sellers' shares in by 10:30 am, payout to your demat by 3:30 pm. The shrinking timeline: account period (7-14 days) ->
   T+5 (2001) -> T+3 (2002) -> T+2 (2003) -> T+1 (27 Jan 2023), about 16 months before the US (28 May 2024); optional
   same-day T+0 since 28 Mar 2024. Loop: "So where, exactly, does the share go at 3:30?"

4. THE VAULT (the depository) - pays LOOP A. NSDL (operations from Nov 1996; it "coined the word 'demat'") and CDSL
   (1999). Paper's problems in the regulators' words: bad delivery, fake securities, theft, forgery; transfers only in
   demat since 1 Apr 2019. The answer: the depository holds the share in a fiduciary capacity; YOU are the beneficial
   owner; the app is a window. What one share gives you: a slice of the company, its declared benefits (dividends), a vote
   at the AGM (SEBI's investor charter). Check it yourself: the depository's CAS "reflects true status of your
   investments". Scale: 4.09 crore demat accounts (Mar 2020) -> 24.65 crore (30 Nov 2026), six times; NSE's unique
   investors 4 crore (Mar 2021) -> 14 crore (17 Dec 2026) - accounts are not people. Loop: "Now the bill."

5. THE BILL (the contract note) - pays LOOP B. Rs 10,000 bought, later sold at Rs 10,000, zero-brokerage scenario: STT
   Rs 10 + Rs 10, stamp duty Rs 1.50 (buy only), exchange + SEBI 63 paise, GST 11 paise, DP charge Rs 15.34 on the sell:
   about Rs 37.59, under 0.4%; STT alone is more than half. With Rs 20-or-0.1% brokerage: about Rs 69.45 (~0.7%). True-
   scale bar: Rs 10,000 vs a 4-pixel sliver, then a magnifier. Why it matters: the DP fee is flat (1.5% of a Rs 1,000
   sale); four round trips a month on the same Rs 10,000 would cost ~Rs 1,800 a year (illustration). Taxes, one line:
   STCG 20%, LTCG 12.5% above Rs 1.25 lakh a year (as announced 23 Jul 2024, unchanged in Budget 2026). Loop: "The system
   is cheap and fast. Is it safe?"

6. THE NET, AND ITS HOLES - pays LOOP C. Karvy (as SEBI found, Nov 2019): about Rs 2,300 crore of securities of more than
   95,000 clients moved to an undisclosed account by misusing powers of attorney; by 2 Dec 2019 nearly 83,000 of them had
   their shares back (PTI); final order 2023: seven-year ban, Rs 21 crore penalty. What changed: margin pledges inside your
   own account (Aug-Sep 2020), no client money with brokers overnight (Jul 2023), UPI block (Jan 2024), payout straight to
   your demat (Nov 2024), NSE's IPF up to Rs 35 lakh per claim against a defaulting broker. THE LIMIT: none of this
   protects the price - the system guarantees settlement, not your return.
   LESSONS (usable, balanced): (1) read your contract note; (2) costs and taxes add up when you trade often; (3) check your
   holdings at the depository (CAS), not only in the app; (4) limit vs market orders - know which you placed; (5)
   settlement safety is not investment safety; past returns don't predict future ones. End: pull back to the whole map -
   app, book, clearing, vault, your account - and the two timeline bars again: 7-14 days then, one business day now.
"""

PHOTOS = """
Freely licensed leads only (CC BY, CC BY-SA, CC0, public domain). Nothing was downloaded (brief). tools/fetch_photo.py
accepts only CC BY / CC0 / PDM: CC BY-SA files need the film agent's care (credit + same licence for the photo itself) or
a non-SA alternative. Openverse answered 429 today: run tools/fetch_photo.py searches on build day.
ALREADY IN THE REPO (credited, reusable):
- assets/photos/bse_building_mumbai.jpg - "Bombay Stock Exchange", Niyantha, CC BY 2.0,
  https://www.flickr.com/photos/10038095@N02/2134853158
- assets/photos/dalal_street_mumbai.jpg - "Dalal Street", Niyantha, CC BY 2.0, https://www.flickr.com/photos/10038095@N02/2134072765
- Generic (no brand visible? CHECK): social_apps_phone_screen.jpg (homegets.com, CC BY 2.0), stock_screens_tokyo_board.jpg
  (Dick Thomas Johnson, CC BY 2.0 - Tokyo, label it so or skip), nyse_trading_floor_gotfryd.jpg (Library of Congress, CC0 -
  a US floor: only as "a trading floor, New York", never as India), sec_headquarters_washington.jpg (PD; US comparison).
COMMONS LEADS (file pages read 29 Dec 2026):
- BSE tower: https://commons.wikimedia.org/wiki/File:Bombay_stock_exchange_market.jpg - Jishnu12684, CC0 1.0, 22 Jun 2025,
  3072x4080 ("View of bombay stock exchange") - CC0: usable with fetch_photo's rules; check it is the exterior.
- BSE tower: https://commons.wikimedia.org/wiki/File:Phiroze_Jeejeebhoy_Towers_(Bombay_Stock_Exchange).jpg - Appaiah
  (Flickr 90025943@N00, https://www.flickr.com/photos/90025943@N00/1165797117), CC BY-SA 2.0, 14 Aug 2007, 1024x768.
- BSE tower: https://commons.wikimedia.org/wiki/File:BSE_(13050422343).jpg - Ashwin Kumar (Flickr ashwinkumar), CC BY-SA
  2.0, 15 Feb 2014, 3063x4625 (tall: good for a vertical cut).
- BSE tower: https://commons.wikimedia.org/wiki/File:BSE_building_at_Dalal_Street.JPG - uploader "BSEINDIA", CC BY-SA 3.0,
  10 Jan 2013, 4752x3168 (an exchange-made upload: fine as a building photo; nothing implying endorsement).
- BSE tower: https://commons.wikimedia.org/wiki/File:Bombay_Stock_Exchange,_2015_1.jpg - Karthikndr, CC BY-SA 3.0, 2015
  (date flagged as possibly wrong), 1836x3264.
- More in https://commons.wikimedia.org/wiki/Category:Phiroze_Jeejeebhoy_Towers (29 files; NOT the 2016 India Post stamp:
  GODL, outside our licences; NOT "NDTV Profit's Screen at BSE.jpg": a broadcaster's brand).
- NSE, Exchange Plaza, BKC: https://commons.wikimedia.org/wiki/File:National_Stock_Exchange,_Mumbai.jpg - en:User:Hemalsid,
  released into the PUBLIC DOMAIN, uploaded 28 Mar 2007, 800x600 (small). Alt:
  https://commons.wikimedia.org/wiki/File:National_Stock_Exchange_of_India_1.jpg - zadeus (Flickr
  https://www.flickr.com/photos/zadeus/42975845/), CC BY-SA 2.0, 2005, 1024x768. AVOID File:NSE_Building.jpg (author
  "Indiatvnews", taken from a news site: licence doubtful). Category:National_Stock_Exchange_of_India has 25 files.
- Old Indian share certificate: https://commons.wikimedia.org/wiki/File:Best_share_certificate.jpg - BOMBMAN (Flickr
  https://www.flickr.com/photos/99622129@N00/303609258), CC BY 2.0, photo 22 Nov 2006, 640x472 (small) - "SHARE
  CERTIFICATE of the Bombay Electric Supply and Tramways company" (certificate's own date unknown: label "an old share
  certificate", no year). CC BY: usable with fetch_photo's rules.
- Old Indian share certificate (rights NOT a CC licence): University of Idaho Library, "Hume Pipe and Concrete Construct
  Co (India), Limited", 25 Nov 1919, https://www.lib.uidaho.edu/digital/stockcerts/items/stockcerts1348.html - rights
  "NoC-US" ("Material has likely passed into public domain"; no copyright in the US): outside fetch_photo's list -
  owner decision; otherwise draw a generic certificate as a labelled recreation with no real company name.
- Trading floors before 1995 (BSE ring, open outcry): NO free photo found today (Commons search answered "too busy").
  Search on build day: "Bombay Stock Exchange trading floor 1990", "BSE trading ring", "open outcry India". Do NOT put a
  US/Tokyo floor in as India.
DO NOT USE: logos of NSE, BSE, NSDL, CDSL, SEBI or any broker as artwork; app screenshots with brand names; press photos of
exchanges (rights not free); any AI image of real places, people or events.
"""
# ===================================================================================================================
# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================
# ===================================================================================================================

# ======================================================================== THE FILM BLOCK (stage 1, 29 Dec 2026)
# Every on-screen and spoken figure, computed from the MODEL BLOCK and asserted. Later stages add blocks BELOW this one.
# (cond = Rajdhani SemiBold, fig = Rajdhani Bold: both have ₹ ≈ · − – but NO →; paint = Yatra One; mono = JetBrains Mono)


# ---------------------------------------------------------------- 1. formatters (Indian grouping)
def inr(v, d=0):
    """rupees -> '₹1,27,562' (Indian digit grouping: lakh, crore)"""
    neg = v < 0
    s = f"{abs(v):.{d}f}"
    whole, _, frac = s.partition(".")
    if len(whole) > 3:
        head, tail = whole[:-3], whole[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:]); head = head[:-2]
        if head:
            parts.insert(0, head)
        whole = ",".join(parts + [tail])
    return ("−" if neg else "") + "₹" + whole + ("." + frac if frac else "")


def grp(v):
    """a count in Indian grouping, no symbol: 95,000 / 4,80,93,972"""
    return inr(v)[1:]


assert inr(127562) == "₹1,27,562" and inr(10_000) == "₹10,000" and inr(37.59, 2) == "₹37.59" and grp(48093972) == "4,80,93,972"

# ---------------------------------------------------------------- 2. dated source labels (short, for the screen)
SRC_ISMR = "NSE · INDIAN SECURITIES MARKET: A REVIEW · 2000"
SRC_NCL_CM = "NSE CLEARING · EQUITIES CLEARING & SETTLEMENT · 10 MAR 2026"
SRC_NSE_TS = "NSE · TRADING SYSTEM PAGE · UPDATED 28 FEB 2024"
SRC_NSE_PRE = "NSE · PRE-OPEN WEB PAGE · UPDATED 4 SEP 2026"
SRC_NSE_ABOUT = "NSE · ABOUT NSE · UPDATED 1 SEP 2026"
SRC_SEBI_T0 = "SEBI CIRCULAR · 21 MAR 2024"
SRC_MP = "NSE MARKET PULSE · DEC 2026 (NOV 2026 DATA)"
SRC_SGF = "NSE CLEARING · CORE SGF · NOV 2026"
SRC_SEC = "SEC · 21 MAY 2024"
SRC_BBG = "BLOOMBERG VIA BUSINESS STANDARD · 24 JAN 2023"
SRC_NSDL = "NSDL · OUR STORY · NSDL AT A GLANCE (30 NOV 2026)"
SRC_SEBI_FAQ = "SEBI · FAQ ON THE DEPOSITORY SYSTEM"
SRC_RTA = "SEBI · INVESTOR CHARTER (RTAs) · 26 NOV 2021"
SRC_DEMAT = "BUSINESS STANDARD · 5 SEP 2022; 7 DEC 2026"
SRC_BT = "BUSINESS TODAY · 19 DEC 2026"
SRC_RATES = "AN EXAMPLE · RATES AS OF 29 DEC 2026"
SRC_LEVIES = "NSE CIRCULARS 27 FEB & 31 MAR 2026 · NSE LEVIES PAGE"
SRC_TARIFFS = "SCENARIOS AS PUBLISHED BY LARGE BROKERS · 29 DEC 2026"
SRC_BUDGET = "UNION BUDGET · 23 JUL 2024 · UNCHANGED IN BUDGET 2026"
SRC_KARVY = "SEBI ORDER · 29 NOV 2019 (INTERIM ORDER OF 22 NOV 2019)"
SRC_PTI = "PTI · 2 DEC 2019"
SRC_BS_KARVY = "BUSINESS STANDARD · 28 APR 2023"
SRC_IPF = "NSE · 13 AUG 2024"
SRC_BSE = "BUSINESS STANDARD · 'BSE AT 150' · 2025"
RECREATION = "RECREATION · ONLY THE PUBLISHED WORDS"
EXAMPLE = "EXAMPLE"
ILLUSTRATION = "ARITHMETIC ILLUSTRATION · NOT A STRATEGY"
COMPUTED = "COMPUTED"
NOMINAL = "ALL ₹ FIGURES NOMINAL"
NOT_ADVICE = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
NOT_AFFILIATED = "NOT AFFILIATED WITH NSE, BSE, SEBI OR ANY BROKER"
DISCLAIMER = NOT_ADVICE + " · " + NOT_AFFILIATED
PAST_RETURNS = "PAST RETURNS DO NOT PREDICT FUTURE RETURNS · NOTHING HERE IS A RECOMMENDATION"
GENERIC_APP = "A GENERIC APP · NO REAL BROKER"

# ---------------------------------------------------------------- 3. the unit: ONE TIER (one steel tiffin tier, lying flat)
# Stacks of tiers compare amounts on ONE scale, side by side; the unit is said on every stack.
# Hook / III: ONE TIER = ONE DAY (the 2000 bar: 7 solid + 7 pale tiers = "about 7 to 14" CALENDAR days; T+n = business days).
# IV: ONE TIER = ONE CRORE DEMAT ACCOUNTS (4.09 vs 24.65 tiers; the last tier cut to its fraction).
UNIT_DAY = "ONE TIER = ONE DAY"
UNIT_CRORE = "ONE TIER = 1 CRORE ACCOUNTS"
THEN_LO, THEN_HI = 7, SETTLEMENT_INDIA[0][2]                            # "about 7 to 14 days" (ISMR 2000, calendar days)
NOW_DAYS = SETTLEMENT_INDIA[-1][2]                                      # T+1
assert (THEN_LO, THEN_HI, NOW_DAYS) == (7, 14, 1) and "7 to 14" in SETTLEMENT_INDIA[0][1]
TIERS_DEMAT = (DEMAT_ACCOUNTS_M["Mar 2020"] * M / CRORE, CRORE_ACCOUNTS)  # 4.09 / 24.65 tiers
assert round(TIERS_DEMAT[0], 2) == 4.09 and round(TIERS_DEMAT[1], 2) == 24.65

# ---------------------------------------------------------------- 4. chapter I (the hook and the tap): every on-screen string
THEN_S = "ABOUT 7–14 DAYS"                                              # line 1
THEN_SUB = "2000 · CALENDAR DAYS · ACCOUNT-PERIOD SETTLEMENT"
NOW_S = "T+1"                                                           # line 2
NOW_SUB = "TODAY · ONE BUSINESS DAY"
PAYOUT_S = "IN YOUR DEMAT ACCOUNT BY 3:30 PM"
PAYOUT_SRC = "NSE CLEARING · PAYOUT DIRECT TO CLIENTS SINCE 11 NOV 2024"
assert T1_TIMELINE[-1][0] == "T+1, by 3:30 pm" and DIRECT_PAYOUT["nse_go_live"] == "11 Nov 2024"
INSTITUTIONS = ("BROKER", "EXCHANGE", "CLEARING CORPORATION", "DEPOSITORY")      # lines 4-5 ("at least four")
INST_SUB = ("YOUR APP", "NSE", "NSE CLEARING", "NSDL / CDSL")
assert len(TRUE_SCALE["The order's path (one map, times)"]["steps"]) == 5        # 4 institutions + your account
ORDER_S = inr(TRADE_VALUE)                                              # ₹10,000 (line 6, 14)
ORDER_TAG = "ONE ORDER · " + ORDER_S
LOOP_A = ("A", "THE APP SHOWS IT.", "DOES THE APP HOLD IT?", "ANSWERED AT STOP IV")
BILL_S = "≈ " + inr(round(a_rt))                                        # ≈ ₹38 (round trip, scenario A)
assert round(a_rt) == 38 and stt_share_a > 0.5
LOOP_B = ("B", "ZERO BROKERAGE, YET " + BILL_S, "MORE THAN HALF: ONE TAX", "ANSWERED AT STOP V")
LOOP_C = ("C", "2019 · A SEBI ORDER: CLIENTS'", "SHARES MOVED. WHAT STOPS IT NOW?", "ANSWERED AT STOP VI")
assert KARVY["interim_order"].year == 2019
LOOP_B_NOTE = "BUY ₹10,000, SELL LATER AT ₹10,000 · SCENARIO A · " + SRC_RATES
MONDAY_S = "MONDAY · BEFORE 9:00 AM"                                    # line 13 (LEFT_OUT: Monday -> Tuesday, no holiday)
BROKER_S = "YOUR STOCKBROKER"                                           # line 15
BROKER_SUB = "REGISTERED WITH SEBI"
LOT_S = "1 SHARE"                                                       # line 16
LOT_SUB = "MARKET LOT IN DEMAT · " + SRC_NSE_TS
assert MARKET_LOT_DEMAT == 1
LIMIT_S, LIMIT_SUB = "LIMIT", "YOU NAME THE PRICE"                      # line 17 (NSE: "allows the price to be specified")
MARKET_S, MARKET_SUB = "MARKET", "BEST PRICE ON OFFER, NOW"            # line 18 (NSE: "best price obtainable at the time")
assert ORDER_TYPES["limit"] == "you set the price"
PRE_OPEN_S = "PRE-OPEN 9:00–9:15"
PRE_OPEN_PARTS = ("ORDERS IN 9:00–9:10", "MATCH 9:10–9:12", "BUFFER 9:12–9:15")
assert SESSION["pre_open_entry"] == ("9:00", "9:10") and SESSION["pre_open_match"] == ("9:10", "9:12")
NORMAL_S = "NORMAL MARKET 9:15–3:30"
assert SESSION["normal"] == ("9:15", "15:30")
TO_EXCHANGE_S = "TO THE EXCHANGE: NSE"
SCREEN_1994_S = "1994"                                                  # line 23
SCREEN_1994_SUB = "NSE BEGINS SCREEN TRADING"
assert NSE_SCREEN_TRADING_FROM == 1994
OUTCRY_HEAD = "BEFORE SCREENS: OPEN OUTCRY"
OUTCRY_QUOTE = OPEN_OUTCRY_QUOTE                                        # shown on a RECREATION page (ISMR 2000)

# ---------------------------------------------------------------- 5. the voice's figures for chapters II-VI (asserted now)
# II THE BOOK
TRADES_DAY_S = "≈ 4 CRORE"                                              # line 32 "about four crore trades a day"
assert 4.0e7 < trades_per_day < 4.1e7
ADT_S = "≈ ₹1.28 LAKH CRORE"                                            # line 33
assert round(NSE_NOV26["adt_crore"] / 1e5, 2) == 1.28
PER_SEC_S = "≈ 1,800"                                                   # line 34 (9:15-3:30 average)
assert 1_790 < trades_per_second < 1_820
AVG_TRADE_S = inr(NSE_NOV26["avg_trade_rs"])                            # ₹31,330
THIRD_S = "≈ 1/3"                                                       # line 35
assert 0.31 < order_vs_avg_trade < 0.33
BSE_1875_S, BSE_1875_SUB = "1875", "9 JUL 1875 · BROKERS' ASSOCIATION"  # line 37
BOLT_S = "14 MAR 1995 · BSE ON-LINE TRADING (BOLT)"                     # line 38
assert BSE["founded"].year == 1875 and BSE["bolt"].year == 1995
# III THE MIDDLE
SGF_S = "OVER ₹13,700 CRORE"                                            # line 43 (Core SGF, Nov 2026)
assert 13_700 < CORE_SGF_NOV26_CRORE < 13_800
CLOCK = [("MON 9:00 PM", "PROVISIONAL OBLIGATIONS"), ("TUE 9:00 AM", "FINAL OBLIGATIONS"),
         ("TUE 10:30 AM", "SELLER'S SHARES IN"), ("TUE 3:30 PM", "PAID OUT TO YOUR DEMAT")]   # lines 47-50
assert [x[0] for x in T1_TIMELINE[1:]] == ["T, by 9:00 pm", "T+1, by 9:00 am", "T+1, by 10:30 am", "T+1, by 3:30 pm"]
CYCLES = [("ABOUT 7–14 DAYS", "2000", 14), ("T+5", "2001", 5), ("T+3", "2002", 3), ("T+2", "2003", 2), ("T+1", "27 JAN 2023", 1)]
assert [c[2] for c in CYCLES] == [s[2] for s in SETTLEMENT_INDIA]
T2_YEARS_S = "20 YEARS ON T+2"                                          # line 53
assert t1_years_since_t2 == 20
US_T1_S = "US: T+1 ON 28 MAY 2024"                                      # line 55
US_LAG_S = "≈ 16 MONTHS LATER"
assert t1_ahead_of_us_days == 487 and 15.5 < t1_ahead_of_us_days / 30.44 < 16.1
BBG_S = "'THE SECOND MARKET AFTER CHINA' · " + SRC_BBG                  # screen only (never "first")
T0_S = "OPTIONAL T+0 SINCE 28 MAR 2024"                                 # screen only, optional
# IV THE VAULT
NSDL_S, CDSL_S = "NSDL · NOV 1996", "CDSL · 1999"                       # line 57 (CDSL: "1999" only)
assert NSDL["operations_from"] == "Nov 1996" and CDSL_FOUNDED == 1999
DEMAT_ONLY_S = "TRANSFERS ONLY IN DEMAT · SINCE 1 APR 2019"            # line 62
DEMAT_2020_S, DEMAT_2026_S = "4.09 CRORE", "24.65 CRORE"                # lines 69-70
DEMAT_2020_SUB, DEMAT_2026_SUB = "MAR 2020", "30 NOV 2026"
MULT_S = "≈ 6×"
assert round(demat_mult_2020_2026) == 6
INVESTORS_S, INVESTORS_SUB = "14 CRORE", "UNIQUE NSE INVESTORS · 17 DEC 2026"   # line 71
assert NSE_UNIQUE_INVESTORS_CRORE["17 Dec 2026"] == 14
OWNER_S = "BENEFICIAL OWNER: YOU"                                       # line 65
# V THE BILL (scenario A unless marked)
NOTE_ROWS = [("STT · BUY", NOTE_A["buy"]["stt"]), ("STT · SELL", NOTE_A["sell"]["stt"]),
             ("STAMP DUTY · BUY ONLY", NOTE_A["buy"]["stamp"]),
             ("EXCHANGE + SEBI", exchange_plus_sebi_rt), ("GST", NOTE_A["buy"]["gst"] + NOTE_A["sell"]["gst"]),
             ("DP CHARGE · SELL", NOTE_A["sell"]["dp"])]
assert abs(sum(v for _, v in NOTE_ROWS) - a_rt) < 1e-9
NOTE_ROWS_S = [(k, inr(v, 2)) for k, v in NOTE_ROWS]
assert [v for _, v in NOTE_ROWS_S] == ["₹10.00", "₹10.00", "₹1.50", "₹0.63", "₹0.11", "₹15.34"]
BILL_A_S, BILL_A_PCT = inr(a_rt, 2), "UNDER 0.4%"                       # ₹37.59 (line 78 "about ₹38")
BILL_B_S, BILL_B_PCT = inr(b_rt, 2), "≈ 0.7%"                           # ₹69.45 (line 80 "about ₹69")
assert BILL_A_S == "₹37.59" and BILL_B_S == "₹69.45" and round(b_rt) == 69
STT_S = "₹20 = STT"                                                     # line 79
DP_FLAT_S = "1.5% OF A ₹1,000 SALE"                                     # line 82
FREQ_S = "≈ " + inr(1800) + " A YEAR"                                   # line 83 (48 round trips: ₹1,804)
assert round(freq_cost_a, -2) == 1800
CGT_S = ("20% WITHIN A YEAR", "12.5% AFTER, ON GAINS ABOVE ₹1.25 LAKH A YEAR")    # line 84
# VI THE GUARD RAILS
KARVY_S = ("≈ ₹2,300 CRORE", "95,000+ CLIENTS", "NEARLY 83,000 GOT THEIRS BACK BY 2 DEC 2019")   # lines 87-90
FINAL_S = ("28 APR 2023", "7-YEAR BAN", "₹21 CRORE PENALTY")            # line 91 (in April 2023)
REFORMS_S = [("1 AUG 2020", "MARGIN = A PLEDGE IN YOUR OWN DEMAT"), ("1 JUL 2023", "NO CLIENT MONEY WITH BROKERS OVERNIGHT"),
             ("1 JAN 2024", "UPI BLOCK: MONEY STAYS IN YOUR BANK"), ("11 NOV 2024", "SHARES PAID OUT TO YOUR DEMAT")]
assert [r[0] for r in REFORMS][1:5] == ["1 Aug 2020 (title transfer ended 31 Aug 2020)", "1 Jul 2023", "1 Jan 2024", "11 Nov 2024"]
IPF_S = "UP TO ₹35 LAKH PER CLAIM"                                      # line 97
assert NSE_IPF["limit_per_claim"] == 35 * LAKH
LESSONS = ("READ YOUR CONTRACT NOTE", "COSTS ADD UP WHEN YOU TRADE OFTEN", "CHECK YOUR CAS, NOT ONLY THE APP",
           "LIMIT OR MARKET: KNOW WHICH", "SETTLEMENT SAFETY ≠ INVESTMENT SAFETY")

# ---------------------------------------------------------------- 6. the J boards (numeral, title, sub) and the U boards (payoff)
CHAPTERS = {1: ("I", "THE TAP", "YOUR APP · YOUR BROKER"), 2: ("II", "THE BOOK", "THE EXCHANGE MATCHES"),
            3: ("III", "THE MIDDLE", "CLEARING · OVERNIGHT"), 4: ("IV", "THE VAULT", "THE DEPOSITORY"),
            5: ("V", "THE BILL", "THE CONTRACT NOTE"), 6: ("VI", "THE GUARD RAILS", "AND THEIR LIMITS")}
PAYOFF = {1: ("I · THE TAP", "YOUR APP = A SEBI-REGISTERED BROKER", "ORDER SENT TO THE EXCHANGE"),
          2: ("II · THE BOOK", "BEST PRICE FIRST, THEN THE EARLIEST", "MATCHED · ANONYMOUS"),
          3: ("III · THE MIDDLE", "SETTLEMENT GUARANTEED, BY T+1", "NOT THE PRICE"),
          4: ("IV · THE VAULT", "THE DEPOSITORY HOLDS IT, IN YOUR NAME", "YOU: THE BENEFICIAL OWNER"),
          5: ("V · THE BILL", BILL_S + " ON " + ORDER_S + " · ZERO BROKERAGE", "₹20 OF IT IS STT"),
          6: ("VI · THE GUARD RAILS", "SAFER PLUMBING, STEP BY STEP", "NO GUARD RAIL FOR THE PRICE")}
LEGEND = ("ONE ORDER · ₹10,000 · FROM TAP TO DEMAT", NOT_ADVICE, NOT_AFFILIATED)



# ======================================================================== THE STAGE-2 BLOCK (chapters II-III, 29 Dec 2026)
# Every on-screen string of chapters 2-3 that stage 1's FILM BLOCK does not already hold, each computed from the MODEL
# BLOCK (or stage 1's block) and asserted. Rule 5 (show a phrase one way) shaped several strings: see the comments.
from datetime import timedelta as _td


def _norm(s):
    return " ".join(s.split())


# ---------------------------------------------------------------- II · 2A / 2B the order book (GENERIC EXAMPLE slips)
NEAT_S = "NSE · NEAT+"                                                   # [NSE-TS]
assert "NEAT+" in NSE_TRADING_SYSTEM
STAMP_RULE_S = "EVERY ORDER TIME-STAMPED ON RECEIPT"                     # NSE: "first numbered and time-stamped on receipt"
EXAMPLE_ORDERS_S = "EXAMPLE ORDERS · NO REAL COMPANY"
BOOK_HEAD_S = "THE ORDER BOOK"
# The example: our ₹10,000 limit buy = 100 shares at a limit of ₹100.00 (arithmetic only; generic prices, no company).
EX_QTY, EX_LIMIT = 100, 100.0
assert EX_QTY * EX_LIMIT == TRADE_VALUE
# slips in ARRIVAL order: (side, price, number, time stamp, yours?)
SLIPS = [("SELL", 100.20, "#0411", "09:15", False), ("BUY", 99.80, "#0412", "09:15", False),
         ("BUY", 100.00, "#0417", "09:16", True), ("SELL", 100.00, "#0419", "09:16", False),
         ("BUY", 99.90, "#0420", "09:16", False), ("SELL", 100.10, "#0421", "09:17", False),
         ("BUY", 100.00, "#0423", "09:17", False), ("SELL", 100.30, "#0426", "09:17", False)]
SLIP_PRICE_S = {p: inr(p, 2) for (_, p, _, _, _) in SLIPS}
assert [s[2] for s in SLIPS] == sorted(s[2] for s in SLIPS)               # numbered in order of receipt
assert [s[3] for s in SLIPS] == sorted(s[3] for s in SLIPS)               # time-stamped in order of receipt
BUYS = [s for s in SLIPS if s[0] == "BUY"]
SELLS = [s for s in SLIPS if s[0] == "SELL"]
BUYS_SORTED = sorted(BUYS, key=lambda s: (-s[1], s[2]))                  # price-time priority [NSE-TS]: best (highest) first
SELLS_SORTED = sorted(SELLS, key=lambda s: (s[1], s[2]))                 # best (lowest) first, then the earlier
assert BUYS_SORTED[0][4] and BUYS_SORTED[0][1] == EX_LIMIT                # the best buy is ours (the earlier ₹100.00)
assert BUYS_SORTED[0][1] == BUYS_SORTED[1][1] and BUYS_SORTED[0][2] < BUYS_SORTED[1][2]   # same price: the earlier first
assert SELLS_SORTED[0][1] <= BUYS_SORTED[0][1]                            # the best buy meets the best sell: matched
MATCH_PRICE_S = inr(SELLS_SORTED[0][1], 2)                                # ₹100.00
assert MATCH_PRICE_S == "₹100.00"
RULE1_S, RULE2_S = "BEST PRICE FIRST", "SAME PRICE? EARLIEST STAMP FIRST"   # rule 5: the voice says "the best price goes",
RULE1_SUB = "BUY: HIGHEST · SELL: LOWEST"                                     # "at the same price, the earlier order"
RULE2_SUB = "'THE ORDER THAT IS ENTERED FIRST' · NSE"
assert "the order that is entered first gets the higher priority" in _norm(__doc__)      # [NSE-TS]
PRIORITY_S = "NSE · PRICE-TIME PRIORITY"
BEST_BUY_S, BEST_SELL_S = "BEST BUY", "BEST SELL"
MATCHED_S = "MATCHED"
YOURS_S = "YOURS"
assert "price-time priority" in MATCHING_RULE
# ---------------------------------------------------------------- II · 2C a low limit waits; anonymous
LOW_LIMIT = 98.50                                                         # example: a limit below every resting sell
NEXT_SELL = SELLS_SORTED[1][1]                                            # the best sell left after the match (₹100.10)
assert LOW_LIMIT < NEXT_SELL and NEXT_SELL == 100.10
LOW_LIMIT_S, NEXT_SELL_S = inr(LOW_LIMIT, 2), inr(NEXT_SELL, 2)
LIMIT_TAG_S = "LIMIT"                                                     # 1E's LIMIT, again
WAIT_HEAD_S = "BELOW THE LOWEST SELL"
WAITS_S = "IT WAITS"
LOWEST_SELL_S = "LOWEST SELL NOW"
ANON_S = "ANONYMOUS"
ANON_SUB_S = "NEITHER SIDE SEES THE OTHER'S NAME"                         # rule 5: not "each other's names"
ANON_SRC_S = "'AN ANONYMOUS ORDER DRIVEN SYSTEM' · NSE, 2000"
assert "an anonymous order driven system" in _norm(__doc__).lower()                  # [ISMR-2000], in this file's docstring
assert "numbered and time-stamped on receipt" in _norm(__doc__)                         # [NSE-TS]
# ---------------------------------------------------------------- II · 2D one day at NSE (Nov 2026 averages)
DAY_HEAD_S = "ONE DAY AT NSE · NOV 2026"
DAY_SUB_S = "CASH MARKET · DAILY AVERAGES"
TRADES_LBL_S, ADT_LBL_S = "TRADES", "TURNOVER"                            # rule 5: never "trades a day" (spoken)
GRID_N = int(round(trades_per_second, -2))                                # 1,800 dots = one second at the average pace
GRID_COLS, GRID_ROWS = 60, 30
assert GRID_N == 1800 == GRID_COLS * GRID_ROWS and PER_SEC_S == "≈ " + grp(GRID_N)
PER_SEC_LBL_S = "≈ 1,800 A SECOND"
assert PER_SEC_LBL_S.startswith(PER_SEC_S)
PER_SEC_NOTE_S = "AVERAGE, 9:15–3:30 · COMPUTED · 1 DOT = 1 TRADE"
assert CONTINUOUS_SECONDS == (15 * 60 + 30 - (9 * 60 + 15)) * 60
GRID_HEAD_S = "ONE SECOND"
AVG_LBL_S, OURS_LBL_S = "AVERAGE TRADE", "OUR ORDER"
THIRD_FRAC = order_vs_avg_trade                                           # 0.319: the bar lengths
THIRD_NOTE_S = "COMPUTED · " + ORDER_S + " ÷ " + AVG_TRADE_S
assert THIRD_NOTE_S == "COMPUTED · ₹10,000 ÷ ₹31,330" and abs(THIRD_FRAC - 1 / 3) < 0.02
# ---------------------------------------------------------------- II · 2E BSE, as BSE tells it
BSE_HEAD_S = "AS TOLD BY BSE"                                         # make_beats: not "As BSE tells its" (the caption)
BSE_MID_S = "MID-1800s"                                                   # BS: 1850s (2025) / 1840s (2015): "mid-1800s" only
BSE_TREE_S, BSE_TREE_SUB = "BANYAN TREE", "WHERE BROKERS MET"             # rule 5: not "under a banyan"
BSE_1875_DAY, BSE_1875_ASSOC = BSE_1875_SUB.split(" · ")                  # "9 JUL 1875", "BROKERS' ASSOCIATION"
assert BSE_1875_DAY == "9 JUL 1875" and BSE["founded"] == date(1875, 7, 9)
BSE_1995_S = "1995"
BOLT_DAY_S = "14 MAR 1995"
BOLT_SUB_S = "BOLT · BSE'S ON-LINE SYSTEM"                               # rule 5: not "on-line trading" (spoken)
assert BSE["bolt"] == date(1995, 3, 14) and BOLT_S.startswith(BOLT_DAY_S)
BSE_SRC_S = "BUSINESS STANDARD · 9 JUL 2015 & 18 JUL 2025"
P01_LBL_S = "BSE TOWER, DALAL STREET, MUMBAI"
P01_CREDIT_S = "PHOTO: NIYANTHA · CC BY 2.0"
# ---------------------------------------------------------------- II · 2F matched, not settled
ORDER_HEAD_S = "YOUR ORDER · " + ORDER_S
PAID_S, DELIVERED_S = "PAID?", "DELIVERED?"
# ---------------------------------------------------------------- III · 3A novation
BUYER_S, SELLER_S = "BUYER", "SELLER"
NCL_S = "NSE CLEARING"
NCL_SUB_S = "THE CLEARING CORPORATION"
NOV_LEFT_S, NOV_RIGHT_S = "SELLS TO ALL BUYERS", "BUYS FROM ALL SELLERS"  # rule 5: not "to every buyer"
FAIL_S = "IF A SIDE FAILS: THE TRADE STILL SETTLES"                       # rule 5: not "completes the settlement"
NOV_QUOTE_S = "'STANDS AS COUNTER PARTY FOR ALL TRADES'"
assert NOV_QUOTE_S.strip("'").lower() in NOVATION.lower()
NOV_SRC_S = "NSE REVIEW 2000 · ON NSCCL, NOW NSE CLEARING"
assert "formerly NSCCL" in CLEARING_CORPS["NSE"]
# ---------------------------------------------------------------- III · 3B the guarantee fund; not the price
SGF_NAME_S = "CORE SETTLEMENT GUARANTEE FUND"
SGF_OVER_S, SGF_FIG_S = SGF_S.split(" ", 1)                               # "OVER", "₹13,700 CRORE"
assert SGF_OVER_S == "OVER" and SGF_FIG_S == "₹13,700 CRORE" and CORE_SGF_NOV26_CRORE > 13_700
SGF_NOTE_S = "NSE CLEARING · ALL SEGMENTS · NOV 2026"
SAFETY_S = LESSONS[4]                                                     # "SETTLEMENT SAFETY ≠ INVESTMENT SAFETY"
assert SAFETY_S == "SETTLEMENT SAFETY ≠ INVESTMENT SAFETY"
NOT_COVERED_S = "NOT COVERED"
PRICE_NOTE_S = "ILLUSTRATION · NO REAL COMPANY"                         # the falling line is a shape, not data
PRICE_PTS = [(0.00, 0.30), (0.12, 0.26), (0.24, 0.32), (0.36, 0.22), (0.48, 0.28), (0.58, 0.24),
             (0.68, 0.46), (0.78, 0.58), (0.88, 0.72), (1.00, 0.80)]     # a shape only: no axis values, no data
PRICE_FALL_FROM = 5
# ---------------------------------------------------------------- III · 3C the overnight clock (T -> T+1) [NCL-CM]
CLOCK_START_MIN = 15 * 60 + 30                                            # MON 3:30 PM: the normal market closes
assert SESSION["normal"][1] == "15:30"
CLOCK_MIN = [21 * 60, 24 * 60 + 9 * 60, 24 * 60 + 10 * 60 + 30, 24 * 60 + 15 * 60 + 30]   # minutes from MON 0:00
assert [x[0] for x in CLOCK] == ["MON 9:00 PM", "TUE 9:00 AM", "TUE 10:30 AM", "TUE 3:30 PM"]
assert CLOCK_MIN == [21 * 60, 33 * 60, 34 * 60 + 30, 39 * 60 + 30]
CLOCK_ROWS = [(CLOCK[0][0], CLOCK[0][1], ""), (CLOCK[1][0], CLOCK[1][1], ""), (CLOCK[2][0], CLOCK[2][1], ""),
              (CLOCK[3][0], "PAID INTO YOUR DEMAT", "DIRECT FROM NSE CLEARING · SINCE 11 NOV 2024")]   # rule 5: not "to your demat"
assert DIRECT_PAYOUT["nse_go_live"] == "11 Nov 2024" and "directly" in T1_TIMELINE[-1][1]
DAY_MON_S, DAY_TUE_S = "MONDAY", "TUESDAY"
NCL_SRC_S = "NSE CLEARING · SETTLEMENT PAGE · " + SRC_NCL_CM.rsplit(" · ", 1)[1]    # "... · 10 MAR 2026"
assert NCL_SRC_S == "NSE CLEARING · SETTLEMENT PAGE · 10 MAR 2026"
# ---------------------------------------------------------------- III · 3D T+1 as a picture
T1_DAY1_S, T1_DAY1_SUB = "MON", "TRADE DAY"
T1_DAY2_S, T1_DAY2_SUB = "TUE", "+1 BUSINESS DAY"                         # rule 5: not "the trade day" (spoken)
T1_PAY_S, T1_PAY_SUB = "TUE 3:30 PM", "SHARES IN YOUR DEMAT"
assert T1_PAY_S == CLOCK[3][0]
HOLIDAY_S = "IF NEITHER IS A HOLIDAY"
# ---------------------------------------------------------------- III · 3E the shrinking cycle on 1A's scale (ONE TIER = ONE DAY)
CYCLE_HEAD_S = "INDIA'S SETTLEMENT CYCLE"
CYCLE_2000_S, CYCLE_2000_SUB = CYCLES[0][1], "CALENDAR DAYS"            # as 1A: account-period settlement, ISMR 2000
CYCLE_STEPS = CYCLES[1:]                                                  # T+5 2001, T+3 2002, T+2 2003, T+1 27 JAN 2023
CYCLE_UNIT_SUB = "BUSINESS DAYS AFTER THE TRADE"
assert [c[2] for c in CYCLE_STEPS] == [5, 3, 2, 1] and CYCLES[0][0] == THEN_S
T2_YEARS_NOTE = "COMPUTED · 2003–2023"
T2_SPAN = (2003, T1_COMPLETE.year)
assert T2_SPAN[1] - T2_SPAN[0] == t1_years_since_t2 == 20
PHASED_S = "PHASED IN FROM " + T1_FIRST_PHASE.upper()                     # "PHASED IN FROM 25 FEB 2022" [BS-T1-EXPL]
assert PHASED_S == "PHASED IN FROM 25 FEB 2022"
AXIS_YEARS = (2000, 2001, 2002, 2003, 2023)                               # the year axis (true scale in years)
assert set(AXIS_YEARS) >= set(SETTLEMENT_DAYS_BY_YEAR)
CYCLE_SRC_S = "NSE REVIEW 2000 · SEBI · BUSINESS STANDARD"               # [ISMR-2000] [SEBI-RS-2001] [SEBI-T3-2002] [BS-T1-EXPL] [SEBI-T0-2024]
# ---------------------------------------------------------------- III · 3F the US, about 16 months later
IN_T1_S, IN_T1_DATE = "INDIA · T+1", "27 JAN 2023"
US_T1_LBL, US_T1_DATE = "US · T+1", "28 MAY 2024"
assert US_T1_S == "US: T+1 ON " + US_T1_DATE and CYCLES[-1][1] == IN_T1_DATE
TAPE_DAYS = t1_ahead_of_us_days                                           # 487
US_LAG_NOTE = "COMPUTED · " + str(TAPE_DAYS) + " DAYS · " + SRC_SEC
assert US_LAG_NOTE == "COMPUTED · 487 DAYS · SEC · 21 MAY 2024"
TAPE_TICKS = []                                                           # day offsets of each month's 1st after 27 Jan 2023
_d = date(2023, 2, 1)
while _d <= US_T1:
    TAPE_TICKS.append((_d - T1_COMPLETE).days)
    _d = date(_d.year + (_d.month // 12), _d.month % 12 + 1, 1)
assert len(TAPE_TICKS) == 16 and TAPE_TICKS[-1] == (date(2024, 5, 1) - T1_COMPLETE).days
TAPE_MARKS = [((date(2024, 1, 1) - T1_COMPLETE).days, "1 JAN 2024")]
BBG_Q_S, BBG_SRC_S = BBG_S.split(" · ", 1)                                # the quote; "BLOOMBERG VIA BUSINESS STANDARD · 24 JAN 2023"
assert BBG_Q_S == "'THE SECOND MARKET AFTER CHINA'" and BBG_SRC_S == SRC_BBG
WHERE_S = "WHERE DOES IT GO AT 3:30?"
US_HEAD_S = "T+1 · INDIA, THEN THE US"                                     # rule 5: not "does your share go"


# ======================================================================== THE STAGE-3 BLOCK (chapters IV-V, 29 Dec 2026)
# Every on-screen string of chapters 4-5 that the earlier blocks do not already hold, each computed from the MODEL BLOCK
# (or the stage-1 / stage-2 blocks) and asserted. Names are new (no earlier name is re-bound: checked by a scan when this
# block was added). Rule 5 (show a phrase one way) shaped several strings: see the comments; the brief's suggested
# wordings that repeat 3+ spoken words were re-worded (e.g. "MORE THAN HALF", "ONLY IN DEMAT", "SMALL ON ONE TRADE").
_D3 = _norm(__doc__)


def _pct(v, d):
    """a rate as on screen: 0.001 -> '0.1%', 0.00015 -> '0.015%', 0.18 -> '18%'"""
    s = f"{v * 100:.{d}f}".rstrip("0").rstrip(".")
    return s + "%"


# ---------------------------------------------------------------- IV · 4A two depositories; NSDL coined "demat"
DEP_CARD_S, DEP_CARD_SUB = INSTITUTIONS[3], INST_SUB[3]                  # 1B's card 4 again: DEPOSITORY · NSDL / CDSL
NSDL_NAME, NSDL_DATE = NSDL_S.split(" · ")                              # "NSDL", "NOV 1996" (operations began)
CDSL_NAME, CDSL_DATE = CDSL_S.split(" · ")                              # "CDSL", "1999"
assert (NSDL_NAME, NSDL_DATE, CDSL_NAME, CDSL_DATE) == ("NSDL", "NOV 1996", "CDSL", "1999")
assert "NSDL commenced its operations in November 1996" in _D3 and "Mar 22, 1999: CDSL set up" in _D3
NSDL_OPS_S = "SINCE " + NSDL_DATE                                       # plate subs (hidden until the name is spoken)
CDSL_SET_S = "SET UP " + CDSL_DATE
DEMAT_WORD_S = "DEMAT"
COINED_S = "COINED BY NSDL"                                             # rule 5: never "says it coined the word"
COINED_TAG_S = "AS TOLD BY NSDL"                                        # NSDL's own claim (as 2E: AS TOLD BY BSE)
assert "NSDL coined the word 'demat'" in _D3
DEMATZ_S = "SHARES IN ELECTRONIC FORM"                                  # SEBI FAQ: "converted into electronic form"
assert "physical shares are converted into electronic form" in _D3
DEP_SRC_NSDL_S = "NSDL · OUR STORY · UPDATED 29 DEC 2026"
DEP_SRC_CDSL_S = "CDSL · BUSINESS STANDARD · 9 JUL 2015"
assert "last updated 29 Dec 2026" in _D3 and "140 years of BSE: Banyan Tree to BOLT\", 9 Jul 2015" in _D3
VAULT_NOTE_S = "TWO DEPOSITORIES · DRAWN AS LOCKERS"
# ---------------------------------------------------------------- IV · 4B paper certificates, bad delivery, NSE's words, demat only
CERT_TITLE_S = "SHARE CERTIFICATE"
CERT_NOTE_S = "ILLUSTRATION · NO REAL COMPANY OR DESIGN"
STATUTE_LBL_S = "LIMIT IN THE STATUTES"                                 # rule 5: never "the two months the rules allowed"
STATUTE_S = str(PAPER_TRANSFER_STATUTE_MONTHS) + " MONTHS"              # "2 MONTHS"
assert STATUTE_S == "2 MONTHS" and "took much longer than the two months stipulated in the statutes" in _D3
TRANSFER_LBL_S = "A PAPER TRANSFER"
TRANSFER_SRC_S = "NSE MARKET REVIEW · 2000"
BAD_DELIVERY_S = "BAD DELIVERY"
assert "ended up as bad delivery" in _D3
PAGE4_HEAD_S = "NSE MARKET REVIEW · 2000"                               # the brief's label for the RECREATION page
PAGE4_QUOTE = PAPER_QUOTE                                               # read by the voice on line 61 (the allowed exception)
assert PAGE4_QUOTE in _D3 and PAGE4_QUOTE == "Theft, forgery, mutilation of certificates and other irregularities were rampant."
DEMAT_ONLY_T_S = "TRANSFERS: DEMAT ONLY"                                # rule 5: not "only in demat" (spoken)
DEMAT_ONLY_D_S = "SINCE " + DEMAT_ONLY_TRANSFERS_FROM.upper() + " · SEBI"   # "SINCE 1 APR 2019 · SEBI"
assert DEMAT_ONLY_S == "TRANSFERS ONLY IN DEMAT · " + DEMAT_ONLY_D_S.rsplit(" · ", 1)[0] and "from April 1, 2019" in _D3
HOLD_PAPER_S = "HOLDING PAPER IS STILL ALLOWED"
assert "does not prohibit the investor from holding the shares in physical form" in _D3
# ---------------------------------------------------------------- IV · 4C who holds it: the depository, in your name; you own it
WHO_S = "WHO HOLDS IT?"                                                 # rule 5: not "who holds your share"
LOOP_A_HEAD_S = "OPEN QUESTION A"
LOOP_A_Q_S = LOOP_A[2]                                                  # "DOES THE APP HOLD IT?" (1C)
ANSWERED_S = "ANSWERED"
DEP_CAB_S = "THE DEPOSITORY · " + INST_SUB[3]                           # "THE DEPOSITORY · NSDL / CDSL" (the cabinet's label)
NAME_CARD_S = "YOUR NAME"                                               # the compartment's name card (rule 5: never "in your name")
ACCT_S = "DEMAT A/C"                                                    # the compartment's code plate
REG_OWNER_S = "REGISTERED OWNER: THE DEPOSITORY"
REG_SUB1_S, REG_SUB2_S = "IN THE COMPANY'S BOOKS", "'IN A FIDUCIARY CAPACITY'"
assert "registered owner in the company's books" in BENEFICIAL_OWNER and "'in a fiduciary capacity'" in BENEFICIAL_OWNER
assert "'Beneficial Owner'" in BENEFICIAL_OWNER and OWNER_S == "BENEFICIAL OWNER: YOU"
APP_SHOWS_S, DEP_HOLDS_S = "YOUR APP SHOWS IT", "THE DEPOSITORY HOLDS IT"   # appear on "window" (line 65), never during 64
APP_SCREEN_S = "HOLDINGS"
DIV_S, DIV_SUB_S = "DIVIDENDS", "WHEN DECLARED"
VOTE_S, VOTE_SUB_S = "A VOTE", "AGM / EGM · E-VOTING"
assert "dividends" in OWNER_RIGHTS[0] and "declared" in OWNER_RIGHTS[0] and "AGM / EGM and e-voting" in OWNER_RIGHTS[1]
assert "Receive all the benefits/ material information declared by the Company" in _D3 and "E-voting" in _D3
# ---------------------------------------------------------------- IV · 4D the CAS (a GENERIC statement: RECREATION / EXAMPLE)
ENV_TO_S, ENV_SENDER_S = "TO: YOUR NAME", "SENDER: NSDL / CDSL"         # rule 5: never "from the depository"
CAS_S = "CAS"
CAS_PAGE_HEAD_S = "CAS · NSDL / CDSL"
CAS_ROWS = ["HOLDER · YOUR NAME", "PAN · XXXXXXXXXX", "DEMAT A/C · XXXX XXXX XXXX XXXX", None, "HOLDINGS", None,
            "EXAMPLE SHARE · QTY " + str(EX_QTY), None]                  # no real person, PAN, account or company
CAS_HOLD_ROW = 6                                                       # highlighted on "really hold"
assert CAS_ROWS[CAS_HOLD_ROW].endswith(" 100") and EX_QTY * EX_LIMIT == TRADE_VALUE
CAS_FOOT_S = "RECREATION / EXAMPLE · NO REAL PERSON"
CAS_SENT_S = "SENT BY NSDL / CDSL"                                      # rule 5: never "from the depository directly"
CAS_QUOTE_S = "'REFLECTS TRUE STATUS OF YOUR INVESTMENTS'"
CAS_SRC_S = "NSDL · KNOW YOUR CAS"
assert CAS_QUOTE_S.strip("'").lower() in "since it comes from the depository directly, cas reflects true status of your investments."
assert "Since it comes from the depository directly, CAS reflects true status of your investments." in _D3
CAS_FREQ_S = "MONTHLY IF THERE WAS A TRANSACTION · ELSE HALF-YEARLY"
assert "monthly if there was a transaction, half-yearly" in _D3
# ---------------------------------------------------------------- IV · 4E accounts on ONE TIER = 1 CRORE ACCOUNTS; people paler
DEMAT_HEAD_S = "DEMAT ACCOUNTS · NSDL + CDSL"
DEMAT_SRC_S = SRC_DEMAT                                                 # "BUSINESS STANDARD · 5 SEP 2022; 7 DEC 2026"
assert "40.9 million in March 2020" in _D3 and "246.52 million as of" in _D3
ACCOUNTS_LBL_S = "ACCOUNTS"
TIERS_PEOPLE = NSE_UNIQUE_INVESTORS_CRORE["17 Dec 2026"]                # 14 pale tiers
UNIT_PEOPLE_S = "PALE TIER = 1 CRORE PEOPLE"
NEQ_S = "ACCOUNTS ≠ PEOPLE"
MULT_NOTE_S = "COMPUTED · " + DEMAT_2026_S.split()[0] + " ÷ " + DEMAT_2020_S.split()[0]   # "COMPUTED · 24.65 ÷ 4.09"
assert MULT_NOTE_S == "COMPUTED · 24.65 ÷ 4.09" and round(TIERS_DEMAT[1] / TIERS_DEMAT[0]) == 6
PEOPLE_SRC_S = SRC_BT                                                   # "BUSINESS TODAY · 19 DEC 2026"
assert "crossed 14 crore unique registered investors on December 17, 2026" in _D3 and TIERS_PEOPLE == 14
assert TIERS_PEOPLE < TIERS_DEMAT[1]                                    # accounts outnumber people
# ---------------------------------------------------------------- IV · 4F the bill is next
NEXT_BILL_S = "NEXT STOP: THE BILL"                                     # rule 5: not "now, the bill"; as 1F's NEXT STOP: THE BOOK
LOOP_B_CARD = (LOOP_B[0], LOOP_B[1], "OVER HALF IS A SINGLE TAX", LOOP_B[3])   # 1C's card B as chapter 1 shows it
assert LOOP_B_CARD[1] == "ZERO BROKERAGE, YET ≈ ₹38" and stt_share_a > 0.5
# ---------------------------------------------------------------- V · 5A the contract note (SCENARIO A, line by line)
NOTE_HEAD_S = "CONTRACT NOTE"
EXAMPLE_TAG_S = "AN EXAMPLE"
NOTE_META1_S = "RATES AS OF 29 DEC 2026 · NO BROKER NAMED"
NOTE_META2_S = "SCENARIO A · ZERO DELIVERY BROKERAGE"
assert SRC_RATES == "AN EXAMPLE · " + NOTE_META1_S.split(" · ")[0]
STT_RATE_S = _pct(STT_DELIVERY, 3)                                      # "0.1%"
STAMP_RATE_S = _pct(STAMP_DELIVERY_BUY, 4)                              # "0.015%"
GST_RATE_S = _pct(GST, 2)                                               # "18%"
assert (STT_RATE_S, STAMP_RATE_S, GST_RATE_S) == ("0.1%", "0.015%", "18%")
NSE_TXN_S = inr(NSE_TXN_PER_CRORE + NSE_IPFT_PER_CRORE)                 # "₹307" per crore, each side (from 1 Mar 2026)
SEBI_FEE_S = inr(SEBI_FEE_PER_CRORE)                                    # "₹10" per crore
assert NSE_TXN_S == "₹307" and SEBI_FEE_S == "₹10"
TRADE_ROW_S = f"{EX_QTY} × {inr(EX_LIMIT, 2)}"                          # "100 × ₹100.00"
TRADE_AMT_S = inr(TRADE_VALUE, 2)                                       # "₹10,000.00"
assert TRADE_ROW_S == "100 × ₹100.00" and TRADE_AMT_S == "₹10,000.00"
# (label, rate · effective date, amount): the six charge rows are stage 1's NOTE_ROWS_S, in order
NOTE_TABLE = [("BUY · " + TRADE_ROW_S, "TRADE VALUE", TRADE_AMT_S),
              ("SELL · " + TRADE_ROW_S, "SAME PRICE", TRADE_AMT_S),
              ("BROKERAGE", "SCENARIO A · AS PUBLISHED BY LARGE BROKERS", inr(NOTE_A["buy"]["brokerage"] + NOTE_A["sell"]["brokerage"], 2)),
              ("STT · BUY", STT_RATE_S + " ON DELIVERY · UNCHANGED FROM 1 APR 2026", NOTE_ROWS_S[0][1]),
              ("STT · SELL", STT_RATE_S + " ON DELIVERY · EACH SIDE", NOTE_ROWS_S[1][1]),
              ("STAMP DUTY · BUY ONLY", STAMP_RATE_S + " · FROM " + STAMP_DUTY_FROM.upper(), NOTE_ROWS_S[2][1]),
              ("EXCHANGE + SEBI", "NSE " + NSE_TXN_S + "/CR FROM 1 MAR 2026 + SEBI " + SEBI_FEE_S + "/CR · EACH SIDE", NOTE_ROWS_S[3][1]),
              ("GST", GST_RATE_S + " ON EXCHANGE + SEBI CHARGES", NOTE_ROWS_S[4][1]),
              ("DP CHARGE · SELL", "PER SCRIP SOLD · INCL. GST · SCENARIO A", NOTE_ROWS_S[5][1])]
assert NOTE_TABLE[2][2] == "₹0.00" and [r[2] for r in NOTE_TABLE[3:]] == ["₹10.00", "₹10.00", "₹1.50", "₹0.63", "₹0.11", "₹15.34"]
assert "0.1 per cent" in _D3 and "(No Change)" in _D3 and "with effect from July 1, 2020" in _D3 and "Rs. 307 each" in _D3
assert "Rs 15.34 incl. GST" in _D3 and abs(NOTE_A["sell"]["dp"] - 15.34) < 1e-9
NOTE_CR_S = "CR = CRORE"
# ---------------------------------------------------------------- V · 5B the total as a true-scale sliver; ₹20 of it is STT
OPEN_B_HEAD_S = "OPEN QUESTION B"
TOTAL_LBL_S = "TOTAL · SCENARIO A"
TOTAL_PCT_NOTE_S = "COMPUTED · " + BILL_A_S + " ÷ " + ORDER_S          # "COMPUTED · ₹37.59 ÷ ₹10,000"
assert TOTAL_PCT_NOTE_S == "COMPUTED · ₹37.59 ÷ ₹10,000" and a_rt / TRADE_VALUE < 0.004
TRADE_BAR_S = "THE TRADE · " + ORDER_S                                  # the ₹10,000 bar
TRUE_SCALE_S = "TRUE SCALE"
SLIVER_FRAC = a_rt / TRADE_VALUE                                        # 0.00376 of the bar
MAG_S = "MAGNIFIED"
MAG_BLOCKS = [("STT", stt_round_trip), ("DP", NOTE_A["sell"]["dp"]),
              ("SMALL", NOTE_A["buy"]["stamp"] + exchange_plus_sebi_rt + NOTE_A["buy"]["gst"] + NOTE_A["sell"]["gst"])]
assert abs(sum(v for _, v in MAG_BLOCKS) - a_rt) < 1e-9
MAG_STT_S, MAG_DP_S = "STT " + inr(stt_round_trip, 2), "DP " + inr(NOTE_A["sell"]["dp"], 2)    # "STT ₹20.00", "DP ₹15.34"
MAG_SMALL_S = "STAMP " + NOTE_ROWS_S[2][1][1:] + " · EXCH. + SEBI " + NOTE_ROWS_S[3][1][1:] + " · GST " + NOTE_ROWS_S[4][1][1:]
assert MAG_SMALL_S == "STAMP 1.50 · EXCH. + SEBI 0.63 · GST 0.11"
OVER_HALF_S = "OVER HALF · ≈ " + str(round(stt_share_a * 100)) + "% · COMPUTED"   # rule 5: not "more than half" (spoken)
assert OVER_HALF_S == "OVER HALF · ≈ 53% · COMPUTED" and STT_S == "₹20 = STT"
# ---------------------------------------------------------------- V · 5C scenario B on one scale; the STT block identical
TARIFF_HEAD_S = "ONE ROUND TRIP · TWO TARIFFS"                          # rule 5: not "the same round trip"
SCEN_A_LBL_S = "SCENARIO A · ZERO DELIVERY BROKERAGE"
SCEN_B_LBL_S = "SCENARIO B · BROKERAGE " + inr(20) + " OR " + _pct(0.001, 3) + " PER ORDER, THE LOWER · MIN " + inr(5)
assert SCENARIOS["B: Rs 20 or 0.1% (min Rs 5) per order"]["brokerage"](1_000_000) == 20.0
assert SCENARIOS["B: Rs 20 or 0.1% (min Rs 5) per order"]["brokerage"](1_000) == 5.0 and "whichever is" in _D3
assert SCEN_B_LBL_S == "SCENARIO B · BROKERAGE ₹20 OR 0.1% PER ORDER, THE LOWER · MIN ₹5" and SCEN_A_LBL_S == NOTE_META2_S
B_TOTAL_S = "≈ " + inr(round(b_rt))                                     # "≈ ₹69" (line 80)
B_EXACT_S = "(" + BILL_B_S + " · " + BILL_B_PCT + ")"                   # "(₹69.45 · ≈ 0.7%)"
A_EXACT_S = BILL_A_S + " · " + BILL_A_PCT                               # "₹37.59 · UNDER 0.4%"
assert B_TOTAL_S == "≈ ₹69" and B_EXACT_S == "(₹69.45 · ≈ 0.7%)"
_a_small = a_rt - stt_round_trip - NOTE_A["sell"]["dp"]
_b_brok = NOTE_B["buy"]["brokerage"] + NOTE_B["sell"]["brokerage"]
_b_small = b_rt - stt_round_trip - _b_brok - NOTE_B["sell"]["dp"]
BAR_A = [("STT", stt_round_trip), ("SMALL", _a_small), ("DP", NOTE_A["sell"]["dp"])]
BAR_B = [("STT", NOTE_B["buy"]["stt"] + NOTE_B["sell"]["stt"]), ("BROKERAGE", _b_brok), ("SMALL", _b_small), ("DP", NOTE_B["sell"]["dp"])]
assert abs(sum(v for _, v in BAR_A) - a_rt) < 1e-9 and abs(sum(v for _, v in BAR_B) - b_rt) < 1e-9
assert BAR_B[0][1] == BAR_A[0][1] == 20.0 and _b_brok == 20.0 and NOTE_B["sell"]["dp"] == 23.60
BAR_LBL = {"STT": "STT " + inr(20), "BROKERAGE": "BROKERAGE " + inr(_b_brok), "DP_A": "DP " + inr(NOTE_A["sell"]["dp"], 2),
           "DP_B": "DP " + inr(NOTE_B["sell"]["dp"], 2)}
assert BAR_LBL == {"STT": "STT ₹20", "BROKERAGE": "BROKERAGE ₹20", "DP_A": "DP ₹15.34", "DP_B": "DP ₹23.60"}
SMALL_KEY_S = "PALE: STAMP, EXCHANGE + SEBI, GST"
ONE_SCALE_S = "BOTH BARS ON ONE SCALE"
STT_BOTH_S = "THE SAME ₹20 OF STT IN BOTH"
SMALL_S = "SMALL · FOR ONE ROUND TRIP"                                  # rule 5: not "on one trade, that is small"
# ---------------------------------------------------------------- V · 5D the DP charge is flat
DP_HEAD_S = "DP CHARGE: FLAT · " + inr(NOTE_A["sell"]["dp"], 2) + " PER SCRIP SOLD"   # rule 5: not "the DP charge is flat"
SALE_10K_S, SALE_1K_S = "SALE · " + inr(TRADE_VALUE), "SALE · " + inr(1_000)
DP_10K_PCT_S = "≈ " + f"{NOTE_A['sell']['dp'] / TRADE_VALUE * 100:.2f}" + "%"   # "≈ 0.15%"
DP_1K_PCT_S = "≈ " + f"{dp_pct_on_1000_sale * 100:.1f}" + "%"            # "≈ 1.5%" (line 82)
assert DP_10K_PCT_S == "≈ 0.15%" and DP_1K_PCT_S == "≈ 1.5%" and DP_FLAT_S.startswith(DP_1K_PCT_S[2:])
DP_SAME_S = "THE SAME " + inr(NOTE_A["sell"]["dp"], 2)
DP_10K_NOTE_S = inr(NOTE_A["sell"]["dp"], 2) + " ÷ " + inr(TRADE_VALUE)       # "₹15.34 ÷ ₹10,000"
DP_1K_NOTE_S = inr(NOTE_A["sell"]["dp"], 2) + " ÷ " + inr(1_000)              # "₹15.34 ÷ ₹1,000"
assert (DP_10K_NOTE_S, DP_1K_NOTE_S) == ("₹15.34 ÷ ₹10,000", "₹15.34 ÷ ₹1,000")
GRID_UNIT_S = "1 SQUARE = 1% OF THE SALE"
DP_CELLS = (NOTE_A["sell"]["dp"] / TRADE_VALUE * 100, dp_pct_on_1000_sale * 100)   # 0.1534 and 1.534 squares
assert abs(DP_CELLS[1] - 1.534) < 1e-9 and abs(DP_CELLS[0] - 0.1534) < 1e-9
# ---------------------------------------------------------------- V · 5E four round trips a month: ≈ ₹1,800 a year (illustration)
CAL_HEAD_S = "A YEAR OF ROUND TRIPS · ILLUSTRATION"                     # rule 5: never "four round trips a month"
CAL_MONTHS = ("JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC")
PER_MONTH = 4
assert PER_MONTH * len(CAL_MONTHS) == FREQ_ROUND_TRIPS_PER_YEAR == 48
PER_MONTH_S = str(PER_MONTH) + " A MONTH"
TRIPS_YEAR_S = "× 12 = " + str(FREQ_ROUND_TRIPS_PER_YEAR) + " ROUND TRIPS"
FREQ_NOTE_S = "COMPUTED · " + str(FREQ_ROUND_TRIPS_PER_YEAR) + " × " + BILL_A_S + " = " + inr(round(freq_cost_a))
assert FREQ_NOTE_S == "COMPUTED · 48 × ₹37.59 = ₹1,804" and FREQ_S == "≈ ₹1,800 A YEAR"
SAME_10K_S = "SAME " + ORDER_S + " EACH TIME · SCENARIO A"
FREQ_FIG_S, FREQ_UNIT_S = FREQ_S[:-len(" A YEAR")], "A YEAR"            # "≈ ₹1,800" / "A YEAR" (two lines)
assert FREQ_FIG_S + " " + FREQ_UNIT_S == FREQ_S and FREQ_FIG_S == "≈ ₹1,800"
# ---------------------------------------------------------------- V · 5F capital-gains tax, one dated line; fast, cheap, safe?
CGT_HEAD_S = "CAPITAL-GAINS TAX · LISTED SHARES"
ST_LBL_S, LT_LBL_S = "SHORT-TERM · HELD UP TO 12 MONTHS", "LONG-TERM · HELD OVER 12 MONTHS"   # rule 5: not "within a year"
ST_RATE_S, LT_RATE_S = _pct(CGT["stcg"], 1), _pct(CGT["ltcg"], 1)        # "20%", "12.5%"
assert (ST_RATE_S, LT_RATE_S) == ("20%", "12.5%") and CGT["long_term_after_months"] == 12
assert 'listed assets held "more than a year" are long-term' in _D3
EXEMPT_S = "FIRST " + inr(CGT["exemption"] / LAKH, 2).rstrip("0") + " LAKH OF LONG-TERM GAINS A YEAR: EXEMPT"
assert EXEMPT_S == "FIRST ₹1.25 LAKH OF LONG-TERM GAINS A YEAR: EXEMPT" and "gains up to Rs 1.25 lakh exempt" in _D3
EXEMPT1_S, EXEMPT2_S = "FIRST " + EXEMPT_S.split(" OF ")[0][6:] + " A YEAR", "OF LONG-TERM GAINS: EXEMPT"
assert (EXEMPT1_S, EXEMPT2_S) == ("FIRST ₹1.25 LAKH A YEAR", "OF LONG-TERM GAINS: EXEMPT")
CGT_DATE_S = "RATES AS ANNOUNCED " + CGT["announced"].upper() + " · NOT TAX ADVICE"   # the one dated line (line 84)
assert CGT_DATE_S == "RATES AS ANNOUNCED 23 JUL 2024 · NOT TAX ADVICE"
CGT_SRC_S = "UNION BUDGET · UNCHANGED IN BUDGET 2026"
assert SRC_BUDGET == "UNION BUDGET · " + CGT["announced"].upper() + " · UNCHANGED IN BUDGET 2026"
MONTHS_RULER = 24                                                       # the holding-period ruler: 0..24 months, true scale
FAST_S, CHEAP_S, SAFE_S = "FAST", "CHEAP", "SAFE?"


# ======================================================================== THE STAGE-4 BLOCK (chapter VI and the finale, 29 Dec 2026)
# Every on-screen string of chapter 6 and the finale that the earlier blocks do not already hold, each computed from the
# MODEL BLOCK (or the stage-1 to stage-3 blocks) and asserted; quotes and claims are checked against the research
# docstring (_D3). Names are new (a scan found no earlier name re-bound). Rule 5 (show a phrase one way) re-worded the
# brief's suggestions that repeat 3+ spoken words: "MISUSE OF POWERS OF ATTORNEY" -> MISUSE OF CLIENTS' POA, "HAD THEIR
# SECURITIES BACK" -> GOT THEIRS BACK (stage 1's KARVY_S), "MARGIN = A PLEDGE IN YOUR OWN DEMAT" -> MARGIN: A PLEDGE, NOT A
# TRANSFER, "SHARES PAID OUT DIRECTLY TO YOUR DEMAT" -> PAYOUT DIRECT TO THE CLIENT'S DEMAT, "NSE INVESTOR PROTECTION FUND"
# -> NSE · IPF, "UP TO ₹35 LAKH PER CLAIM" -> ₹35 LAKH + LIMIT PER CLAIM, "IF A BROKER DEFAULTS" -> FOR CLAIMS AGAINST A
# DEFAULTED BROKER, the lessons as short titles. CARE: Karvy only in SEBI's words, attributed and dated; no promoter name;
# the reforms as dated rules; the IPF's limits plainly.


def _day(d):
    """a date as on screen: date(2019, 11, 22) -> '22 NOV 2019'"""
    return f"{d.day} {d.strftime('%b').upper()} {d.year}"


# ---------------------------------------------------------------- VI · 6A 1C's question C returns; SEBI's interim order
LOOP_C_CARD = (LOOP_C[0], "2019 · SEBI ORDER: A BROKER MOVED", "CLIENTS' SHARES. WHAT STOPS IT NOW?", LOOP_C[3])  # as 1C shows it
assert LOOP_C_CARD[1].startswith(str(KARVY["interim_order"].year)) and LOOP_C[3] == "ANSWERED AT STOP VI"
K_INTERIM_S, K_ORDER_S = _day(KARVY["interim_order"]), _day(KARVY["order_on_representations"])
assert (K_INTERIM_S, K_ORDER_S) == ("22 NOV 2019", "29 NOV 2019") and SRC_KARVY == f"SEBI ORDER · {K_ORDER_S} (INTERIM ORDER OF {K_INTERIM_S})"
K_HEAD_S = "SEBI · INTERIM ORDER · " + K_INTERIM_S                      # never "SEBI'S INTERIM ORDER" (line 87 says it)
K_PAGE_HEAD_S = "SEBI · ORDER · " + K_ORDER_S                           # the page: the order of 29 Nov 2019 (it quotes NSE)
K_PAGE_FOOT_S = "RECREATION · ONLY THE ORDER'S OWN WORDS"
K_QUOTE = ("the securities worth Rs. 2300 crore (approx.) of more than 95,000 clients, were unauthorizedly transferred "
           "into this account by KSBL, by misusing the PoA given by its clients.")              # [SEBI-KARVY-2019] verbatim
assert '"' + K_QUOTE[:-1] in _D3 and "by misusing the PoA given by its clients." in _D3
K_ACCOUNT_S = "'THIS ACCOUNT': UNDISCLOSED DEMAT ACCOUNT"              # a tag on the page (the research: "in an undisclosed
assert "in an undisclosed demat account" in _D3                         #  demat account"); rule 5: never "an undisclosed account"
K_AMOUNT_S = KARVY_S[0]                                                 # "≈ ₹2,300 CRORE" (lands on "two thousand")
assert K_AMOUNT_S == "≈ " + inr(KARVY["securities_crore"]) + " CRORE" and "Rs. 2300 crore (approx.)" in K_QUOTE
K_AMOUNT_SUB = "OF SECURITIES · APPROX."
K_CLIENTS_S = KARVY_S[1]                                                # "95,000+ CLIENTS" (lands on "ninety-five")
assert K_CLIENTS_S == grp(KARVY["clients"]) + "+ CLIENTS" and "of more than 95,000 clients" in K_QUOTE
K_POA_S = "MISUSE OF CLIENTS' POA"                                      # rule 5: never "powers of attorney" (line 89)
K_POA_SUB = ("PER NSE'S INTERIM REPORT", "CITED IN THE ORDER")          # two rows (rule 5: never "NSE'S INTERIM REPORT" alone)
assert "per NSE's interim report" in _D3 and "misusing the PoA" in K_QUOTE
# ---------------------------------------------------------------- VI · 6B nearly 83,000 got theirs back (PTI); the final order
K_BACK_DAY, K_BACK_MON = "2", "DEC 2019"                                # a desk-calendar leaf: the PTI report's date
assert KARVY_S[2].endswith(K_BACK_DAY + " " + K_BACK_MON) and SRC_PTI == "PTI · " + K_BACK_DAY + " " + K_BACK_MON
K_BACK_FIG_S = "NEARLY " + grp(KARVY["got_back"])                       # "NEARLY 83,000" (lands on "eighty-three")
K_BACK_SUB_S = "GOT THEIRS BACK"                                        # rule 5: never "had their securities back"
assert KARVY_S[2] == K_BACK_FIG_S + " " + K_BACK_SUB_S + " BY " + K_BACK_DAY + " " + K_BACK_MON
assert "nearly 83,000 of them have got back their securities" in _D3
K_OF_S = "OF " + K_CLIENTS_S                                            # "OF 95,000+ CLIENTS": the bar's outline
K_BAR = (KARVY["got_back"], KARVY["clients"])                           # one scale: 83,000 of 95,000 (a picture, no % typed)
assert K_BAR[0] < K_BAR[1] and 0.87 < karvy_got_back_share < 0.88
K_FIN_DAY, K_FIN_MON = str(KARVY["final_order"].day), _day(KARVY["final_order"]).split(" ", 1)[1]   # "28", "APR 2023"
assert FINAL_S[0] == K_FIN_DAY + " " + K_FIN_MON == "28 APR 2023"
K_FINAL_HEAD_S = "SEBI · FINAL ORDER"                                   # rule 5: never "SEBI'S FINAL ORDER"
K_BAN_S = FINAL_S[1]                                                    # "7-YEAR BAN" (lands on "seven years")
assert K_BAN_S == f"{KARVY['ban_years']}-YEAR BAN"
K_BAN_SUB = "FROM THE SECURITIES MARKET · BROKER AND PROMOTER"
assert "from accessing the securities market for seven years" in _D3 and "barred KSBL and its promoter" in _D3
K_PEN_S = FINAL_S[2]                                                    # "₹21 CRORE PENALTY" (lands on "twenty-one")
assert K_PEN_S == inr(KARVY["penalty_crore"]) + " CRORE PENALTY"
K_PEN_SUB = "FOR MISUSE OF CLIENTS' POA"
assert "penalty of Rs 21 crore for misusing power of attorney (PoA) granted by the clients" in _D3
K_FIN_SRC_S = SRC_BS_KARVY                                              # "BUSINESS STANDARD · 28 APR 2023"
K6B_HEAD_S = "AFTER THE ORDERS · TWO DATES"
# ---------------------------------------------------------------- VI · 6C ring C answered; four dated rules (guard rails)
C_HEAD_S = "SINCE 2019 · FOUR DATED RULES"                              # the voice: "The rules have changed since."
OPEN_C_HEAD_S = "OPEN QUESTION C"
LOOP_C_Q_S = "WHAT STOPS IT NOW?"
assert LOOP_C[2].endswith(LOOP_C_Q_S) and LOOP_C_CARD[2].endswith(LOOP_C_Q_S)
RAILS = [(REFORMS_S[0][0], "MARGIN: A PLEDGE, NOT A TRANSFER", "COLLATERAL ONLY AS A 'MARGIN PLEDGE' · SEBI"),
         (REFORMS_S[1][0], REFORMS_S[1][1], "UPSTREAMED TO THE CLEARING CORPORATION · SEBI"),
         (REFORMS_S[2][0], REFORMS_S[2][1], "OPTIONAL · BLOCKED UNTIL SETTLEMENT"),
         (REFORMS_S[3][0], "PAYOUT DIRECT TO THE CLIENT'S DEMAT", "NOT VIA THE BROKER'S POOL · NSE CLEARING")]
assert [r[0] for r in RAILS] == ["1 AUG 2020", "1 JUL 2023", "1 JAN 2024", "11 NOV 2024"]
assert [r[0].split(" (")[0].upper() for r in REFORMS[1:5]] == [r[0] for r in RAILS]
assert "only by way of 'margin pledge', created in the Depository system" in _D3 and "upstreamed to clearing corporations" in _D3
assert "The block mechanism for the secondary market has been optional since January 2024" in _D3
assert "not via the broker's pool" in REFORMS[4][1] and "title transfer collateral" in _D3
C_SRC_S = "SEBI CIRCULARS 29 JUL 2020 & 8 JUN 2023 · BUSINESS STANDARD · 11 NOV 2024 · NSE CLEARING"
assert "29 Jul 2020" in _D3 and "8 Jun 2023" in _D3 and "Business Standard (Khushboo Tiwari), 11 Nov 2024" in _D3
# ---------------------------------------------------------------- VI · 6D the IPF and its limits
IPF_HEAD_S = "NSE · IPF"                                                # rule 5: the voice says the fund's full name
IPF_FOR_S = "FOR CLAIMS AGAINST A DEFAULTED BROKER"                     # rule 5: never "if a broker defaults"
assert 'claims against members "declared defaulter or ... expelled"' in _D3
IPF_FIG_S = inr(NSE_IPF["limit_per_claim"] / LAKH) + " LAKH"           # "₹35 LAKH" (lands on "thirty-five")
assert IPF_FIG_S == "₹35 LAKH" and IPF_S == "UP TO " + IPF_FIG_S + " PER CLAIM"
IPF_PER_S = "LIMIT PER CLAIM"                                           # rule 5: never "up to ₹35 lakh per claim"
IPF_SUB_S = "PER INVESTOR · RAISED FROM " + inr(NSE_IPF["limit_before"] / LAKH) + " LAKH"
assert IPF_SUB_S == "PER INVESTOR · RAISED FROM ₹25 LAKH" and "Rs. 35 Lakh per investor per claim" in _D3
IPF_SRC_S = SRC_IPF                                                     # "NSE · 13 AUG 2024"
assert SRC_IPF.endswith(NSE_IPF["from_date"].upper())
IPF_CLAIM_S, IPF_CLAIM_SUB = "A CLAIM", "BROKER DECLARED A DEFAULTER"   # the slip that drops into the net
NOTML_S = "NOT MARKET LOSSES"                                           # (line 98: "covers market losses")
NOTML_SUB_S = "NOT THE IPF · NOT THE CORE SGF"                          # "neither fund": 3B's fund and this one
# ---------------------------------------------------------------- VI · 6E / 6F five lessons, each with a callback object
LESSON_HEAD_S = "FIVE LESSONS"
LESSON_PART_S = ("1–3 OF 5", "4–5 OF 5")
LESSONS6 = [("1", "READ IT", "EVERY CHARGE AND ITS DATE"),         # 5A's contract note
            ("2", "COSTS ADD UP", "TAXES TOO · " + FREQ_S),               # 5E's year planner (≈ ₹1,800 A YEAR)
            ("3", "CHECK YOUR CAS", "NOT ONLY THE APP"),                  # 4D's CAS page
            ("4", "LIMIT OR MARKET?", "KNOW WHICH, BEFORE THE TAP"),      # 1E's two cards
            ("5", "PAST RETURNS ≠ FUTURE RETURNS", "NOT A RECOMMENDATION")]   # a price card: the past drawn, the future open
assert LESSONS6[2][1] + ", " + LESSONS6[2][2] == LESSONS[2] and LESSONS6[3][1][:-1] + ": KNOW WHICH" == LESSONS[3]
assert PAST_RETURNS == "PAST RETURNS DO NOT PREDICT FUTURE RETURNS · NOTHING HERE IS A RECOMMENDATION"
L1_NOTE_S = "CHAPTER V · " + EXAMPLE_TAG_S                              # "CHAPTER V · AN EXAMPLE"
L1_TOTAL_S = "TOTAL · " + BILL_A_S                                     # the mini contract note's last row: "TOTAL · ₹37.59"
L2_NOTE_S = str(FREQ_ROUND_TRIPS_PER_YEAR) + " ROUND TRIPS · ILLUSTRATION"   # "48 ROUND TRIPS · ILLUSTRATION" (5E's planner)
L3_FOOT_S = "RECREATION · EXAMPLE"                                    # the mini CAS page's footer
L3_ROWS = [CAS_ROWS[0], None, CAS_ROWS[4], CAS_ROWS[6]]                 # HOLDER · YOUR NAME / - / HOLDINGS / EXAMPLE SHARE · QTY 100
assert L3_ROWS[3] == "EXAMPLE SHARE · QTY 100"
L5_NOTE_S = "ILLUSTRATION · NO REAL DATA"
L5_NOW_S = "TODAY"
# ---------------------------------------------------------------- the finale: 1A's two rows again, the route to the locker
END_THEN_S = "2000 · " + THEN_S                                         # "2000 · ABOUT 7–14 DAYS" (the voice has no year)
END_NOW_S = "TODAY · " + NOW_S                                          # "TODAY · T+1"
END_OWNER_S = OWNER_S                                                   # "BENEFICIAL OWNER: YOU" at 4C's locker (line 106)
CLOSE_ROWS = (NOT_ADVICE, NOT_AFFILIATED)                               # = F.DISCLAIMER on two rows under the floor
assert " · ".join(CLOSE_ROWS) == DISCLAIMER


# ======================================================================== (later stages: add your blocks ABOVE this line)
if __name__ == "__main__":
    print("L034_buy_a_stock facts: every assert passed.")
    print(f"hook: {THEN_S} ({THEN_SUB}) vs {NOW_S} ({NOW_SUB}); {PAYOUT_S}; {ORDER_TAG}; loops: {LOOP_A[2]} | {LOOP_B[1]} | {LOOP_C[2]}")
    print(f"II: {TRADES_DAY_S} trades/day, {ADT_S}/day, {PER_SEC_S}/s, avg trade {AVG_TRADE_S} ({THIRD_S}); BSE {BSE_1875_SUB}; {BOLT_S}")
    print(f"III: SGF {SGF_S}; clock {CLOCK}; cycles {[c[:2] for c in CYCLES]}; {US_T1_S} ({US_LAG_S})")
    print(f"IV: {NSDL_S}, {CDSL_S}; {DEMAT_ONLY_S}; demat {DEMAT_2020_S} ({DEMAT_2020_SUB}) -> {DEMAT_2026_S} ({DEMAT_2026_SUB}) {MULT_S}; {INVESTORS_S} {INVESTORS_SUB}")
    print(f"V: {NOTE_ROWS_S} = {BILL_A_S} ({BILL_A_PCT}); B {BILL_B_S} ({BILL_B_PCT}); {STT_S}; {DP_FLAT_S}; {FREQ_S}; {CGT_S}")
    print(f"VI: Karvy {KARVY_S}; final {FINAL_S}; reforms {REFORMS_S}; IPF {IPF_S}")
    for n, c in CHAPTERS.items():
        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))
