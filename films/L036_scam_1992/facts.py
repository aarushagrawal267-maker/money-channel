r"""L036_scam_1992: every number the film shows or says (stage 1, 29 Dec 2026). READ THIS BEFORE ANY CHAPTER.

"1992 Scam Explained: How ₹3,500 Crore Slipped Out of Banks". Long film, 16:9, 6 chapters + a finale, airs Wed 27 Jan
2027, 23:30 IST. A NEW topic, pillar markets, currency INR (lakh / crore), India audience first. NO NEW RESEARCH: every
fact, figure, date and quote comes from pipeline/specs/L036_scam_1992_research.py and
pipeline/specs/L036_scam_1992_sources.md (built 29 Dec 2026). The JPC report was NOT read: none of its findings is used.

Layout of this file:
  1. this docstring: the film's care rules, then the research file's docstring VERBATIM (its sources, tag by tag)
  2. THE MODEL BLOCK: lines 237-740 of pipeline/specs/L036_scam_1992_research.py copied VERBATIM (conversions, the two
     markets, the mechanism, the amounts, the Sensex, the dated timeline, the changes, the derived values, TRUE_SCALE,
     every assert, TITLE_IDEA / TITLE_ALTERNATES, TIME_SENSITIVE, LEFT_OUT, CARE, STORY, PHOTOS). Checked equal line by
     line by stage 1 (assemble_facts36.py). LATER STAGES NEVER EDIT IT.
  3. THE FILM BLOCK (stage 1): formatters (grp / inr / cr: Indian grouping), dated source labels, the unit (ONE BUCKET =
     ₹100 CRORE), every on-screen string of chapter 1, the voice's figures for chapters 2-6 (asserted now, so later
     stages only lay them out), CHAPTERS (the chapter plates), PAYOFF (the payoff plates), LEGEND.
  4. Later stages ADD their own blocks at the END (above the `__main__` line; never inside 2 or 3). Before adding one,
     scan for names already bound.
`python3 films/L036_scam_1992/facts.py` re-runs every assert and prints a summary.

CARE RULES (the research file's CARE section and the stage-1 brief; every stage, every frame)
- OFFICIAL FINDINGS IN THEIR OWN WORDS, attributed and dated ("the RBI's Janakiraman Committee found, in 1992-93, ...").
  The committee's numbers are "PROBLEM EXPOSURE" (money paid out with nothing, or worthless paper, held in return):
  NEVER "losses", "loot", "stolen", "profit". Quotes only exactly as this file gives them.
- COURT OUTCOMES ONLY. Harshad Mehta (died 31 Dec 2001) is named ONCE in the voice (line 84) with documented facts only:
  the Special Court convicted him in Sept 1999 in the Maruti Udyog funds case (about ₹39 crore); he died while his appeal
  was pending; on 14 Jan 2003 the Supreme Court, 2-1, confirmed that conviction. No adjectives ("mastermind", "Big Bull",
  "kingpin", "genius"), no motives, lifestyle, wealth, health or family; never in the title, thumbnail or the
  description's first line; no photo of him or anyone. The committee's "one broker" (line 54) stays unnamed.
- NO LIVING INDIVIDUAL NAMED: brokers, bankers, officials, journalists, committee members, relatives, the IIM Ahmedabad
  researchers ("two researchers at IIM Ahmedabad"). Institutions only, as the reports named them, with the date: SBI,
  the National Housing Bank; the small issuing bank is "one small co-operative bank" (the report names it; the film
  need not); "four foreign banks" as the report's aggregate. Never imply anything about any bank today.
- NO DRAMATISATION: nothing from the 2020 series, any film or book. Recreated pages quote only the committee's / RBI's
  real sentences (this file) and are labelled RECREATION; the bank receipt is a GENERIC form labelled ILLUSTRATION (no
  bank name, number or signature); the 23 Apr 1992 report is a dated plain card "A TIMES OF INDIA REPORT · 23 APR 1992"
  (no headline, no masthead).
- NO POLITICS beyond the dates of laws, committees and reports. No party, minister or politician.
- NO MOCKERY. Ordinary investors who lost money did nothing wrong (line 71 says it).
- THE CRASH, HONESTLY: never "the scam money caused the fall". The index fell about 47% (monthly averages, Apr 1992 ->
  Jul 1993) and BSE market value about 42% (end-Mar 1992 -> end-Mar 1993); the exposure was about 1% of market value;
  IIM Ahmedabad's 1992 view (panic over 'tainted' shares under the Special Court ordinance) is attributed, not settled.
- WHAT CHANGED: only the RBI's June 1992 rules ("following the initial recommendations of the Janakiraman Committee"),
  the Special Court Act (Aug 1992) and the committee's recommendations (central depository) follow from the scam; NSE
  screens, DvP (Jul 1995), clearing (1996), depositories (1996), the end of carry-forward (2 Jul 2001) and T+1 (2023)
  are "in the years after". SEBI's statutory powers (30 Jan / 4 Apr 1992) came BEFORE the 23 Apr 1992 report.
- NO ADVICE: on screen FOR EDUCATION ONLY · NOT FINANCIAL ADVICE; PAST RESULTS DO NOT PREDICT FUTURE RETURNS. RBI, SEBI,
  BSE, NSE, SBI, NHB in plain type only; no logo drawn; building photos captioned TODAY or with their year, never 1992.
- UNITS: ₹ with crore / lakh crore first; "about $1.2 billion at the time" second. All ₹ figures NOMINAL. The Sensex
  CLOSES are the committee's (956.11, 4,467.32); the LINE is RBI's MONTHLY AVERAGES: label which is which.

======================================== THE RESEARCH FILE'S DOCSTRING (VERBATIM) ====================================
Research for long film L036_scam_1992 (7-9 min, airs Wed 27 Jan 2027, 23:30 IST). Fact base only: no script.

New topic: India's 1992 securities scam explained as a MONEY MECHANISM, not a crime drama: how money that sat in banks'
government-securities books (and in public-sector companies' surplus funds parked with banks) was diverted to stockbrokers
through ready-forward (repo) deals, broker-routed settlement and bank receipts (BRs) that had nothing behind them; the
Sensex boom of 1991-92 and the fall after a shortfall at the State Bank of India was reported on 23 April 1992; what the
RBI's Janakiraman Committee and the courts found; and what changed in the plumbing afterwards. The script and film agents
must use these figures and must not go beyond them. Researched 2026-12-29 (UTC). For education only. Not investment advice.

Related films (go deeper, do not repeat): L034_buy_a_stock (today's plumbing: NSE order book 1994, BSE BOLT 1995, clearing
corporation, NSDL 1996, paper-era "theft, forgery, mutilation" quote, 7-14 day settlement -> T+1, CAS; it explicitly left
the 1992 scam OUT) - this film LINKS to it for "how it works now" and does not re-explain demat, T+1 or the contract note.
151_sensex_100_to_80000 (index history, base 100, 80,000 in 2024) - do not repeat its long-run arithmetic.
171_investment_scams_8_6_billion (US investment-fraud losses, FBI IC3 2025) - different subject; do not borrow its framing.

Units: 1 lakh = 1e5, 1 crore = 1e7, 1 lakh crore = 1e12. All rupee figures are NOMINAL money of 1991-93 (no inflation
adjustment anywhere: none was sourced). Indian fiscal years run April-March ("1991-92" = Apr 1991-Mar 1992).
READ     = opened today and read there (PDFs downloaded and searched in full text; web pages read as text).
READ*    = read through a page-reading tool that returns short verbatim quotes or summaries (news pages, Commons pages, FRED).
SECOND   = seen only second-hand: a search-result snippet, or a page that refused automated reading. Never on screen as fact
           without its label.
COMPUTED = arithmetic here from READ figures (asserted below).
VIA-L034 = read today (29 Dec 2026) by the L034 researcher and recorded in pipeline/specs/L034_buy_a_stock_research.py.
Refused or unreachable today: rbidocs.rbi.org.in and website.rbi.org.in (bot check / captcha: RBI's own PDF copies of the
committee reports and press releases), eparlib.sansad.in and eparlib.nic.in (no connection: the JPC report itself),
main.sci.gov.in (no connection), business-standard.com and economictimes.indiatimes.com (403), api.bseindia.com (403),
indiacode.nic.in (JavaScript shell). www.rbi.org.in HTML pages, sebi.gov.in, nsearchives.nseindia.com, indiankanoon.org,
iima.ac.in and the1991project.com were READ.

Sources (tag, date, what was taken):
  [JC] Reserve Bank of India, "Reports of the Committee to Enquire into Securities Transactions of Banks and Financial
          Institutions (Janakiraman Committee, appointed by the Reserve Bank of India)", Bombay, April 1993: all six reports
          in one RBI volume (RBI catalogue no. CR58, 305 pages). READ in full text from the copy hosted by The 1991 Project
          (PDF metadata: title as above, "CR58; 1993 Janakiraman Committee report"); RBI's own copy (rbidocs CR58) refused
          automated reading. Sub-tags:
    [JC-1] First Interim Report, signed Bombay 31 May 1992. "the Governor, RBI set up a Committee on 30 April 1992";
          "On 23 April 1992, a news item in the Times of India made mention of a shortfall in Government securities held
          by the SBI."; RBI had been enquiring "into the securities transactions of some of the banks since January 1992";
          SBI was asked "on 2 April 1992" for its investment statement and could give only January 1992's. "There has been
          a systematic diversion of funds from the banking system to the individual accounts of certain brokers" (OCR
          reads "Cunds"); three devices: purchases where "the counter-party is ostensibly another bank but in reality the
          proceeds have been directly or indirectly credited to brokers' accounts", ready-forward deals that "provided funds
          to brokers at rates which presumably were lower than the ruling 'vyaj-badla' rates in the stock market", and
          direct financing of brokers. "The major device by which the transference of funds to brokers' accounts has been
          achieved has been through the issue of BRs which were not supported by underlying securities". Ready forward
          deals "are purely financing transactions though they take the form of purchase and sale of investments". SBI's
          securities transactions grew "from about Rs.1000 crores in April 1991 to about Rs.8700 crores in March 1992".
          Metropolitan Co-operative Bank: "an urban co-operative bank with less than Rs.10 crores of assets". Public Debt
          Office records "are not computerised". Recommendation: "A 'ready-forward' transaction in substance could also be a
          mere lending of funds for the period of the contract in the guise of a purchase/sale of investments." (OCR
          "purchase! sale"); restrict bank-to-bank ready forwards to Government securities; the PDO "needs to be immediately
          computerised". Annexure: in a ready forward "a bank buys/sells a SLR security ready with the undertaking to sell
          back/buy back the same security on the specified future date (normally a fortnight and rolled over from fortnight
          to fortnight) at a mutually agreed pre-determined rate".
    [JC-2] Second Interim Report, July 1992. "In short, the total size of the problem exposure in securities transactions":
          Rs 1,967.84 crore (investments "for which they do not hold any securities, SGL transfer forms or BRs") + Rs
          1,470.12 crore (exposure against BRs/SGL forms of Bank of Karad Ltd and Metropolitan Co-operative Bank Ltd) + Rs
          104.83 crore (shortfall in securities held by Andhra Bank Financial Services Ltd) = "Rs.3,542.79 crores"; less
          Rs 350.00 crore of securities reportedly seized by Standard Chartered Bank from a broker = "Total problem exposure
          Rs.3,192.79 crores". "The preliminary finding that there has been a systematic diversion of funds from the banking
          system to the individual accounts of certain brokers has been confirmed by the further scrutiny." Statistics, 1
          Apr 1991 - 23 May 1992 (incomplete data): 57,980 transactions, Rs 9,06,192 crore face value; ready forward 55.78%,
          outright 5.26%; "a very large proportion of such transactions (67.68 per cent) were entered into by only four
          foreign banks", whose deposit base was "3 per cent in 1990/91" of the system; "About 61.35 per cent of the
          transactions (face value) was entered into through brokers"; 12,266 transactions (21.16% by number, 30.36% by
          value) where the named counterparty's books did not confirm the deal. Banks charged brokers "a fee, normally 0.01
          per cent of the face value" for issuing SGL forms against brokers' SGL forms.
    [JC-3] Third Interim Report, August 1992: "A Joint Parliamentary Committee (JPC) has been appointed on 7 August 1992";
          RBI "has introduced a computerised system for the processing of SGL transactions in the PDO" (Bombay, Central
          Government loans first).
    [JC-6] Sixth & Final Report, signed Bombay 29 April 1993. 180 banks examined (75 scheduled commercial banks, 10 bank
          subsidiaries, 81 urban co-operative banks, NHB, 13 NBFCs); detailed findings on 32. Environment: "The sensitive
          index of the Bombay Stock Exchange had risen from 956.11 on 25 January 1991 to 4467.32 on 22 April 1992 and the
          average 'badla rates' at which stock brokers borrowed funds had during that period ranged from 7.8 per cent to
          59.1 per cent."; CRR "25 per cent of the incremental deposits" and SLR "38.5 per cent of the deposits", so "63.5
          per cent of the deposits earned either no interest or interest which was considerably lower than the market
          rates"; PSUs raised "Rs.20,700 crores by the issue of bonds between 1 April 1986 and 31 March 1992". "Thus the
          stage was set for an era of irregular dealings in money disguised as securities transactions." "triple
          coincidence of wants" (PSUs wanting returns, 'bulls' needing funds "never mind the high badla rates", bankers
          needing high yields). Ready forward: "there is a present purchase or a present sale of a security tied with a
          forward sale or a forward purchase of the same security with the same counterparty. The purpose behind the
          transaction is not to buy or sell the security but to temporarily create finance by selling the security which
          finance is repaid when the sale is reversed in the second leg of the transaction." BR: "a document which
          acknowledges receipt of funds for the sale of a security and which confirms that the issuer has undertaken to
          deliver the specified securities to the purchaser and pending such delivery is holding the securities in trust
          for the purchaser" (OCR "cunfirms"); IBA rules of 6 May 1991 ("Normally no BR should be issued where SGL facility
          is available"; "BRs must be exchanged with actual scrips ... within 90 days") "were observed only in their
          breach". "The indiscriminate use of BRs without security backing created a kind of paper money which circulated
          from bank to bank like a stage army of soldiers and provided an opportunity to brokers to avail of funds of
          increasingly larger amounts." "In effect a huge 'teeming and lading' operation had developed ... Thus, like a game
          of musical chairs, this 'hole' in the overall investment portfolio of banks was transferred from bank to bank and
          was detected only when the music stopped." Trigger: RBI enquiries from January 1992 "in April 1992 revealed a
          short-fall of Rs.649 crores in the investment portfolio of SBI"; repaid 13-24 April 1992 with Rs 574.76 crore of
          Grindlays payment orders + Rs 47.76 crore banker's cheque + Rs 0.20 crore interest; that Grindlays account "was in
          fact funded to the extent of Rs.489.75 crores by seven cheques drawn by the NHB". SBI's Government-securities
          transactions 1 Apr 1991 - 31 Mar 1992: "Rs. 48,562 crores and of these, transactions of an aggregate value of
          Rs.17,300 crores (i.e. 35.6 per cent) were booked through" one broker. "the gross problem exposure of banks can
          be placed at Rs.4,024.45 crores" = 2,262.57 (no securities/SGL/BR held: NHB 1,271.20; State Bank of Saurashtra
          174.93; SBI Capital Markets 121.36; Standard Chartered 506.61; Canbank Financial Services 188.47) + 1,473.47
          (against Bank of Karad / Metropolitan Co-op BRs or SGL forms: Canbank Financial Services 438.66; Canbank Mutual
          Fund 102.97; Standard Chartered 931.84) + 288.41 (other: Standard Chartered 43.69; Canbank Financial Services
          39.60; Andhra Bank Financial Services, forged/fabricated securities 205.12); it "does not include the
          depreciation/loss" on unreversed ready forwards. Statistics 1 Apr 1991 - 23 May 1992: 87,271 transactions, face
          value Rs 12,85,549 crore; ready forward 44.12%, outright 5.38%, others 50.50% (ready forward "actually much more");
          Government securities 47.27%, PSU bonds 38.46%, Units 12.21%; "three banks alone accounted for 43.78 per cent of
          the transactions". Brokers' accounts at six banks: "over Rs.433 crores has been used for the purchase of shares,
          debentures, Units of Mutual Funds and approximately Rs.408 crores has been used to fund losses of banks in
          securities transactions". Why not detected: compliance treated like "a motorist's compliance with parking
          regulations. It was easier to park in a 'no parking' zone and pay the fine than to have the inconvenience of
          searching for a parking space."; managements "turned a Nelson's eye"; RBI "had no inkling that banks' funds were
          being diverted by brokers for their stock market operations in the guise of securities transactions"; PDO records
          "manually maintained". Recommendations: "until adequate safeguards are devised, all ready forward transactions be
          barred"; "There must be a central depository for all securities in which a bank normally deals" (a central
          depository recommended by the Nadkarni Committee "has been accepted and is in the process of implementation");
          brokers to be "approved" by "an independent authority like RBI, Securities and Exchange Board of India (SEBI) or a
          similar body"; written confirmation of every inter-bank contract; BRs valid 30 days "Like cheques". "In August 1992,
          a Joint Parliamentary Committee (JPC) with very wide powers was also appointed."
  [RBI-REPO-1999] RBI, "Summary of Instructions Issued by Reserve Bank of India on Repos" (Annexure VI), RBI Old Committee
          Reports page dated 6 Aug 1999 (www.rbi.org.in/Scripts/PublicationReportDetails.aspx?ID=43). READ. "In June 1992,
          following the initial recommendations of the Janakiraman Committee ... Banks were prohibited with effect from 22nd
          June 1992, and until further instructions, from undertaking inter-bank Ready Forward deals in dated Government and
          Approved/Trustee Securities. ... inter-bank Ready Forward transactions might thereafter be undertaken only in
          Treasury Bills (of all maturities) All double Ready Forward deals in Government securities, including Treasury
          Bills, were strictly prohibited." June 1992 investment instructions: "All transactions in Government securities for
          which SGL facility was available should be put through SGL Accounts only"; "The purchasing banks should issue the
          cheques only after receipt of the SGL transfer forms from the selling banks"; SGL forms "signed by two authorised
          officials"; "a record of Bank Receipts (BRs) issued/received should be maintained"; functional separation of
          trading, settlement and accounting; broker's role "restricted to that of bringing the two parties to the deal
          together"; Dec 1992: 5% limit of a bank's yearly transactions per broker; Dec 1992: reconcile holdings as on 31
          Dec 1992, auditor-certified. 1 Jun 1994 notification: Ready Forward contracts allowed again for banks in Treasury
          Bills and RBI-approved dated securities, "provided all such Ready Forward transactions were put through SGL Account
          with the Reserve Bank of India" (four securities approved Aug 1994; Mumbai-only via SGL from Mar 1995). Nov 1994:
          "inter-bank securities transactions should be undertaken directly between banks and no bank should engage the
          services of any broker in such transactions", but banks could deal "through members of the National Stock Exchange
          (NSE), wherein the transactions were transparent".
  [RBI-DVP-2000] RBI circular IDMC.No.1163/10.26.55/2000-2001, "Special Fund facility for Security Settlement", 23 Sep 2000.
          READ. "The Delivery versus Payment (DVP) system established by RBI at Mumbai since July 1995 has been working
          generally satisfactorily."
  [RBI-GSEC-2002] RBI IDMC.PDRS No.5039/03.64.00/2001-02, "Transaction in Government Securities", 20 May 2002. READ. "99% of
          the trading in government securities takes place through SGL accounts with RBI for which the Delivery versus
          Payment (DVP) system ensures simultaneous transfer of securities against funds."
  [RBI-HBS-2004] RBI, Handbook of Statistics on Indian Economy 2004, Table 100 "Annual Averages of Share Price Indices and
          Market Capitalisation" (31 Aug 2004; source BSE, RBI). READ. Sensex annual averages: 1990-91 1,049.53; 1991-92
          1,879.51; 1992-93 2,895.67; 1993-94 2,898.69. BSE market capitalisation (end-March from 1988-89), Rs crore:
          1990-91 90,836; 1991-92 3,23,363; 1992-93 1,88,146; 1993-94 3,68,071.
  [RBI-HBS-2005] RBI, Handbook of Statistics 2005, Table 189 "Monthly and Annual Averages of BSE Sensitive Index" (13 Sep
          2005). READ. Monthly averages of daily closes (values in SENSEX_MONTHLY_AVG below).
  [IIMA-1992] Samir K. Barua and Jayanth R. Varma, "Securities Scam: Genesis, Mechanics and Impact", IIM Ahmedabad working
          paper (file dated 1 Sep 1992), iima.ac.in. READ. "a diversion of funds to the tune of over Rs. 3500 crores from the
          banking system to various stockbrokers in a series of transactions (primarily in Government securities) during
          the period April 1991 to May 1992"; "(well over $ 1 billion)"; "In April 1992, the first press report appeared
          indicating that there was a shortfall in the Government Securities held by the State Bank of India."; government
          securities market "Rs. 3000 - 4000 crores (over $ 1 billion) a day" vs stock market "Rs. 50 - 200 crores";
          intermediaries "About a dozen brokers approved by the Reserve Bank of India" vs "About 500 brokers in the Bombay
          Stock Exchange"; cost of finance "18-20%" (formal money market) vs "35-40%" (badla); "Crudely put, the bank lends
          against government securities just as a pawnbroker lends against jewellery."; the RF "is what in other countries
          is known as repo"; banks had to hold "38.5% (now being reduced to 30%)" of DTL in SLR securities; the RF "had to
          become an unsecured loan to a broker" via three steps (broker-routed settlement; crediting account-payee cheques
          drawn in a bank's favour to the broker's account; dispensing with the security); "In short, the BR is something
          like an IOU (I owe you securities!), and the use of the BR makes the RF an unsecured loan in fact."; fake BRs
          "accounted for a little more than half of the total amount"; "The Janakiraman Committee put the total exposure of
          the banking system at Rs. 3542 crores."; impact: "The index fell from 4500 to 2500 representing a paper loss of
          Rs. 1.0 lac crores."; their VIEW: "On a market capitalization of Rs. 2.5 lac crores, scam finance of Rs. 3,500
          crores could not have had such a drastic impact" - they blamed panic over "tainted" shares under the Special Court
          ordinance (attribute as their 1992 view). Its Sensex wording ("around 1000 in February 1991 to a peak of 4500 in
          March 1992") is approximate - the film uses [JC-6]'s exact closes.
  [SEBI-ACT-1992] Securities and Exchange Board of India Act, 1992, No. 15 of 1992, "[4th April, 1992.]", text on
          sebi.gov.in (/acts/act15ac.html). READ. "It shall be deemed to have come into force on the 30th day of January,
          1992."; existing Board constituted by Government resolution "dated the 12th day of April, 1988"; s.35: "The
          Securities and Exchange Board of India Ordinance, 1992 ( Ord . 5 of 1992), is hereby repealed."; footnote: Chapters
          VIA (Penalties and Adjudication) and VIB "inserted by Act 9 of 1995 , S. 9 ( w.e.f . 25-1-1995)" (Securities Laws
          (Amendment) Act, 1995); Depositories Act, 1996 insertions "w.e.f. 20-9-1995".
  [SEBI-ABOUT] SEBI, "About SEBI". READ. "constituted as a non-statutory body on April 12, 1988"; "established as a
          statutory body in the year 1992 and the provisions of the Securities and Exchange Board of India Act, 1992 (15 of
          1992) came into force on January 30, 1992."
  [SEBI-BROKERS-1992] SEBI, "SEBI (Stock-Brokers and Sub-Brokers) Regulations, 1992", regulation page dated Oct 23, 1992
          (sebi.gov.in). READ (date and title only).
  [SEBI-2001] SEBI circular SMDRP/Policy/CIR-33/2001, "Deferral Products in the Rolling settlement and Introduction of
          Uniform Settlement Cycle", 21 Jun 2001. READ. "All deferral products namely ALBM/BLESS/MCFS/CNS shall cease to be
          available"; "No new deferred positions shall be permitted from July 2, 2001 onwards."; rolling settlement for 414
          scrips from 2 Jul 2001, all others from 2 Jan 2002.
  [SPC-ACT-1992] The Special Court (Trial of Offences Relating to Transactions in Securities) Act, 1992, Act 27 of 1992,
          "[18th August, 1992]" (Indian Kanoon copy, which notes the original gazette was not verified). READ. "It shall be
          deemed to have come into force on the 6th day of June, 1992."; a Custodian may notify any person involved in an
          offence relating to securities transactions "after the 1st day of April, 1991 and on and before the 6th June,
          1992", whose property then "shall stand attached".
  [SC-POPLI-2003] Supreme Court of India, Ram Narain Popli v. Central Bureau of Investigation, Criminal Appeals 1097, 1117,
          1141 and 1150 of 1999 and 521 of 2000, judgment of 14 Jan 2003 (Shah, Agrawal, Pasayat JJ), 2003 (3) SCC 641; text
          READ on indiankanoon.org/doc/1611623 (sci.gov.in copy unreachable). Special Court, Bombay, judgment "dated
          27th/28th September, 1999" convicted A-1, A-3, A-4 and A-5 "Harshad Shantilal Mehta" (conspiracy "to divert the
          surplus funds of MUL" [Maruti Udyog Ltd] to his account, "dishonest appropriation of the amount of
          Rs.38,97,20,000"; A-5 also under s.403 IPC for misappropriating four bankers' cheques totalling Rs 38,97,20,000).
          "pending hearing and disposal of these appeals A-5 expired on 31.12.2001. Normally, appeal would have abated
          against him." - his wife's petition let it be "heard on merits". Shah J would have acquitted all; the majority
          (Pasayat J, with Agrawal J): "The convictions of accused 1, 3 and 5 are in order and are maintained." ORDER: "The
          order of conviction awarded by the Special Court in respect of A1, A3 and A5 is confirmed."; A-4 acquitted. The
          case (Special Case No. 6/1994) "was one of the 32 cases filed by the Central Bureau of Investigation" under the
          Special Court Act. The judgment does NOT state A-5's sentence.
  [TRIB-2018] The Tribune, "1992 SBI fraud: 8 bank officials, Harshad Mehta's brother acquitted", 6 Nov 2018. READ*. "The
          case against prime accused Harshad Mehta was 'abated' after he died in 2001." (a Rs 105 crore SBI case).
  [AFP-DAWN-2002] AFP via Dawn, "Mehta dies in police custody", dateline Mumbai 31 Dec, published 1 Jan 2002. READ*. "died
          on Monday of a heart attack while in police custody"; held "in a jail in Thane, neighbouring Mumbai".
  [ISMR-2000] NSE, "Indian Securities Market - A Review" 2000, ch. 1, 2 and 6 (nsearchives PDFs). READ. Nifty (back-
          calculated): "In the very first year of liberalisation, i.e. 1991-92, it recorded a growth of 267%, followed by
          sharp decline of 47% in the next year as certain irregularities in securities transactions were noticed." NSE
          milestones (Table 2-2): "November 1992 Incorporation"; "April 1993 Recognition as a stock exchange"; "June 1994 WDM
          segment goes live"; "November 1994 CM segment goes live through VSAT"; "April 1995 Establishment of NSCCL, the
          first Clearing Corporation"; "April 1996 Commencement of clearing and settlement by NSCCL"; "November 1996 Setting
          up of NSDL, first depository in India, co-promoted by NSE"; "December 1996 Commencement of trading/settlement in
          dematerialised securities". Debt: "Only trading mechanism available in the debt market was the telephone market
          before June 1994". Reforms: "repeal of the Capital Issues (Control) Act, 1947 in May 1992"; Depositories Act, 1996
          "to obviate" paper problems; "Badla is absent on the largest market, the NSE, but persists on the BSE" (status
          2000). Ch. 2: "Before NSE was set up, the trading on stock exchanges in India used to take place through open
          outcry" (L034 already used this line - do not reuse).
  [NSDL-STORY] VIA-L034: NSDL "Established in August 1996"; "The enactment of the Depositories Act in August 1996 paved
          the way"; "NSDL commenced its operations in November 1996".
  [BS-BSE150] VIA-L034: Business Standard, 18 Jul 2025: "Mar 14, 1995: Launches on-line trading (BOLT) system".
  [L034-T1] VIA-L034: T+1 "fully implemented w.e.f. January 27, 2023" (SEBI circular, 21 Mar 2024); demat-only transfers
          from 1 Apr 2019; CAS "reflects true status of your investments" (NSDL).
  [FRED] Federal Reserve Bank of St. Louis, EXINUS (Indian rupees to one US dollar, monthly; Board of Governors). READ*.
          Apr 1992 28.8962; Jul 1992 28.5639 (dual-rate period from March 1992: label conversions "about").
  [BT-2011] Business Today, "1992: The Securities Scam" (Year 1992 round-up), print 9 Jan 2011. READ*. "The BSE Sensex rose
          from around 2,000 points in January 1992 to 4,467 points in April that year."; "The Sensex tanked to 2,529 points
          in August, wiping out over Rs 100,000 crore in market capitalisation."; "The SEBI Act was enacted in the
          aftermath" (WRONG on timing: the Act predates the scam's discovery - see LEFT_OUT); FIIs "entered the Indian stock
          market in September 1992".
  [BS-CRASH-2025] Business Standard, "From Harshad Mehta to Covid-19 to 2025: India's worst stock market crashes ever", 7
          Apr 2025. SECOND (search snippet; page 403): "on April 28, 1992, the index fell 12.77 per cent or 570.42 points to
          3,896.89". Arithmetic: 3,896.89 + 570.42 = 4,467.31 = the 22 Apr 1992 peak close (to 0.01) - consistent.
  [JPC-1993] Lok Sabha Secretariat, Report of the Joint Committee to Enquire into Irregularities in Securities and Banking
          Transactions (2 volumes), "presented to Lok Sabha on 21st December, 1993 and laid on the table of Rajya Sabha on
          21st December, 1993". SECOND (cover text seen only in a search snippet; eparlib unreachable). Its findings were
          NOT read: none may be quoted or paraphrased.
  [COMMONS] Wikimedia Commons category and file pages, read 29 Dec 2026. READ* (see PHOTOS).
"""

# ===================================================================================================================
# ============ THE MODEL BLOCK: pipeline/specs/L036_scam_1992_research.py lines 237-740, VERBATIM ============
# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================
# ===================================================================================================================
from datetime import date

LAKH, CRORE, LAKH_CRORE = 1e5, 1e7, 1e12
B = 1e9

# ================================================================ dated conversions (only for "about $" lines)
INR_PER_USD = {"Apr 1992": 28.8962, "Jul 1992": 28.5639}                 # [FRED] EXINUS monthly averages

# ================================================================ 1. the two markets and the money motive
GSEC_MARKET_PER_DAY_CRORE = (3_000, 4_000)     # government securities market trading volume a day [IIMA-1992]
STOCK_MARKET_PER_DAY_CRORE = (50, 200)         # stock market trading volume a day [IIMA-1992]
GSEC_BROKERS, BSE_BROKERS = "about a dozen (RBI-approved)", "about 500"  # [IIMA-1992]
COST_FORMAL_PCT = (18, 20)                     # bank money market, % a year [IIMA-1992]
COST_BADLA_PCT = (35, 40)                      # stock-market 'badla' finance, % a year [IIMA-1992]
BADLA_RANGE_PCT = (7.8, 59.1)                  # average badla rates, 25 Jan 1991 - 22 Apr 1992 [JC-6]
SLR_PCT, CRR_INCREMENTAL_PCT = 38.5, 25.0      # [JC-6] (CRR on incremental deposits)
LOW_OR_NO_INTEREST_PCT = 63.5                  # "63.5 per cent of the deposits earned either no interest or ..." [JC-6]
PSU_BONDS_1986_92_CRORE = 20_700               # PSUs' bond issues, 1 Apr 1986 - 31 Mar 1992 [JC-6]
RF_PLAIN = ("a ready forward (repo) = sell a security today and agree to buy it back later at a fixed higher price: "
            "in substance a short loan (normally a fortnight, rolled over) against the security")   # [JC-1] annexure [JC-6] [IIMA-1992]
RF_JC_WORDS = ("The purpose behind the transaction is not to buy or sell the security but to temporarily create finance "
               "by selling the security which finance is repaid when the sale is reversed in the second leg of the "
               "transaction.")                                                                        # [JC-6] 29 Apr 1993
RF_PAWNBROKER = "the bank lends against government securities just as a pawnbroker lends against jewellery"  # [IIMA-1992]
BR_JC_WORDS = ("a document which acknowledges receipt of funds for the sale of a security and which confirms that the "
               "issuer has undertaken to deliver the specified securities to the purchaser and pending such delivery is "
               "holding the securities in trust for the purchaser")                                   # [JC-6]
BR_IOU = "In short, the BR is something like an IOU (I owe you securities!)"                         # [IIMA-1992]
SGL_PLAIN = ("SGL = Subsidiary General Ledger: RBI's Public Debt Office kept banks' government securities as book "
             "entries; an SGL transfer form moved them, like a cheque for securities")               # [IIMA-1992] [JC-6]

# ================================================================ 2. the mechanism, in the reports' words
STAGE_SET = "Thus the stage was set for an era of irregular dealings in money disguised as securities transactions."  # [JC-6]
PAPER_MONEY = ("The indiscriminate use of BRs without security backing created a kind of paper money which circulated "
               "from bank to bank like a stage army of soldiers and provided an opportunity to brokers to avail of "
               "funds of increasingly larger amounts.")                                              # [JC-6]
MUSICAL_CHAIRS = ("like a game of musical chairs, this 'hole' in the overall investment portfolio of banks was "
                  "transferred from bank to bank and was detected only when the music stopped.")     # [JC-6]
DIVERSION = "There has been a systematic diversion of funds from the banking system to the individual accounts of certain brokers"  # [JC-1] 31 May 1992
RF_GUISE = ("A \"ready-forward\" transaction in substance could also be a mere lending of funds for the period of the "
            "contract in the guise of a purchase/sale of investments.")                              # [JC-1]
METAMORPHOSIS_STEPS = [                                                                              # [IIMA-1992], paraphrase
    "settlement routed through the broker instead of bank-to-bank",
    "a cheque made out to a bank credited to the broker's own account",
    "the security dropped: no delivery, or a bank receipt (BR) with nothing behind it, or (rarely) forged paper",
]
FAKE_BR_SHARE_WORDS = "a little more than half of the total amount of the scam"                     # [IIMA-1992]
FOUR_FOREIGN_BANKS = dict(share_of_deals=0.6768, deposit_share_1990_91=0.03)                         # [JC-2]
THROUGH_BROKERS_SHARE = 0.6135                 # face value of deals through brokers [JC-2]
UNCONFIRMED_DEALS = dict(n=12_266, share_n=0.2116, share_value=0.3036)                               # [JC-2]
MCB_ASSETS_BELOW_CRORE = 10                    # Metropolitan Co-op Bank: "less than Rs.10 crores of assets" [JC-1]
MCB_BR_HELD_BY_ONE_BANK_CRORE = 575.90         # BRs/SGL forms of MCB held by Standard Chartered [JC-2]
BOK_MCB_BR_EXPOSURE_CRORE = 1_470.12           # all exposure against Bank of Karad / Metropolitan Co-op paper [JC-2]
TXNS = dict(period=("1 Apr 1991", "23 May 1992"), n=87_271, face_value_crore=12_85_549,
            rf=0.4412, outright=0.0538, others=0.5050, gsec=0.4727, psu_bonds=0.3846, units=0.1221)  # by face value [JC-6]
TXN_DAYS = (date(1992, 5, 23) - date(1991, 4, 1)).days + 1                                         # 419 calendar days
SBI_GSEC_FY92_CRORE, SBI_VIA_ONE_BROKER_CRORE = 48_562, 17_300                                      # [JC-6] (broker: deceased; see CARE)
SBI_VOLUME_CRORE = {"Apr 1991": 1_000, "Mar 1992": 8_700}                                           # monthly, "about" [JC-1]
FUNDS_TRACED = dict(shares_units_crore=433, bank_losses_crore=408, note="analysis of brokers' accounts at six banks only")  # [JC-6]

# ================================================================ 3. the amount: which figure measures what
AMOUNTS_CRORE = {
    "JC-2 total problem exposure (Jul 1992)": 3_542.79,        # 1,967.84 + 1,470.12 + 104.83 [JC-2]; "over Rs. 3500 crores" [IIMA-1992]
    "JC-2 net of Rs 350 crore seized securities (Jul 1992)": 3_192.79,                               # [JC-2]
    "JC-6 gross problem exposure (29 Apr 1993)": 4_024.45,     # 2,262.57 + 1,473.47 + 288.41 [JC-6]
}
JC2_PARTS = (1_967.84, 1_470.12, 104.83)
JC6_PARTS = {"no securities, SGL forms or BRs held": (1_271.20, 174.93, 121.36, 506.61, 188.47),
             "against BOK/MCB paper with no backing": (438.66, 102.97, 931.84),
             "other": (43.69, 39.60, 205.12)}
AMOUNT_MEANS = ("bank money paid out with nothing (or worthless paper) held in return - the banks' 'problem exposure', "
                "money at risk; NOT the profit of anyone, NOT the fall in share prices, NOT the whole volume of deals")

# ================================================================ 4. the Sensex, boom and fall
SENSEX_CLOSE = {                               # daily closes
    date(1991, 1, 25): 956.11,                 # [JC-6]
    date(1992, 4, 22): 4_467.32,               # the peak close [JC-6] (a Wednesday)
    date(1992, 4, 28): 3_896.89,               # SECOND [BS-CRASH-2025]: -570.42 points, -12.77%
}
FALL_28APR = dict(points=570.42, pct=12.77, source="SECOND [BS-CRASH-2025]")
SENSEX_MONTHLY_AVG = {                         # monthly averages of daily closes [RBI-HBS-2005] Table 189
    "Jan 1991": 996.45, "Mar 1991": 1_180.70,
    "Apr 1991": 1_255.25, "Jul 1991": 1_440.72, "Oct 1991": 1_789.05, "Jan 1992": 2_073.60, "Feb 1992": 2_464.74,
    "Mar 1992": 3_487.19, "Apr 1992": 4_131.01, "May 1992": 3_366.55, "Jun 1992": 3_088.59, "Jul 1992": 2_797.27,
    "Aug 1992": 2_829.96, "Sep 1992": 3_243.19, "Oct 1992": 3_075.28, "Nov 1992": 2_618.20, "Dec 1992": 2_535.64,
    "Jan 1993": 2_532.86, "Feb 1993": 2_708.72, "Mar 1993": 2_398.27, "Apr 1993": 2_205.37, "May 1993": 2_248.01,
    "Jun 1993": 2_281.95, "Jul 1993": 2_190.34, "Aug 1993": 2_556.16, "Sep 1993": 2_708.39, "Dec 1993": 3_301.85,
}
SENSEX_ANNUAL_AVG = {"1990-91": 1_049.53, "1991-92": 1_879.51, "1992-93": 2_895.67, "1993-94": 2_898.69}  # [RBI-HBS-2004]
BSE_MCAP_END_MARCH_CRORE = {1991: 90_836, 1992: 3_23_363, 1993: 1_88_146, 1994: 3_68_071}            # [RBI-HBS-2004]
NIFTY_BACKCALC = {"1991-92": +2.67, "1992-93": -0.47}  # NSE's own words, back-calculated index [ISMR-2000]

# ================================================================ 5. inquiries, laws, courts (dated)
TIMELINE = [  # (date, event, source) - only documented dates; causal words only where the source says so
    (date(1988, 4, 12), "SEBI set up as a non-statutory body (Government resolution)", "[SEBI-ABOUT] [SEBI-ACT-1992]"),
    (date(1991, 7, 26), "RBI letter cautions banks on BRs and broker business (RBI guidelines of July 1991)", "[JC-1] [JC-6]"),
    (date(1992, 1, 30), "SEBI Ordinance; the SEBI Act is deemed in force from this date", "[SEBI-ACT-1992] [SEBI-ABOUT]"),
    (date(1992, 4, 2), "RBI asks SBI for its investment statement (SBI can give only January's)", "[JC-1]"),
    (date(1992, 4, 4), "SEBI Act, 1992 (No. 15 of 1992) - BEFORE the scam was reported", "[SEBI-ACT-1992]"),
    (date(1992, 4, 22), "Sensex peak close 4,467.32", "[JC-6]"),
    (date(1992, 4, 23), "Times of India news item on a shortfall in Government securities held by SBI", "[JC-1]"),
    (date(1992, 4, 28), "Sensex -12.77% (-570.42) to 3,896.89", "SECOND [BS-CRASH-2025]"),
    (date(1992, 4, 30), "RBI Governor sets up the Janakiraman Committee", "[JC-1] [JC-6]"),
    (date(1992, 5, 31), "Committee's first report signed (preliminary findings, recommendations)", "[JC-1]"),
    (date(1992, 6, 6), "Special Court Act deemed in force (ordinance date)", "[SPC-ACT-1992]"),
    (date(1992, 6, 22), "RBI bans inter-bank ready forwards in dated securities, 'following the initial recommendations of the Janakiraman Committee'", "[RBI-REPO-1999]"),
    (date(1992, 8, 7), "Joint Parliamentary Committee appointed", "[JC-3]"),
    (date(1992, 8, 18), "Special Court (Trial of Offences Relating to Transactions in Securities) Act, 1992 (Act 27)", "[SPC-ACT-1992]"),
    (date(1992, 10, 23), "SEBI (Stock-Brokers and Sub-Brokers) Regulations, 1992", "[SEBI-BROKERS-1992]"),
    (date(1993, 4, 29), "Janakiraman Committee's final report: gross problem exposure Rs 4,024.45 crore", "[JC-6]"),
    (date(1993, 12, 21), "JPC report presented to Parliament", "SECOND [JPC-1993]"),
    (date(1999, 9, 28), "Special Court convicts Harshad Mehta in the Maruti Udyog funds case (judgment of 27/28 Sep 1999)", "[SC-POPLI-2003]"),
    (date(2001, 12, 31), "Harshad Mehta dies (in custody, Thane)", "[SC-POPLI-2003] [AFP-DAWN-2002]"),
    (date(2003, 1, 14), "Supreme Court, by majority (2:1), confirms that conviction", "[SC-POPLI-2003]"),
]
MARUTI_CHEQUES_RS = (10_11_50_000, 10_83_75_000, 7_62_45_000, 10_39_50_000)                         # [SC-POPLI-2003]
MARUTI_TOTAL_RS = 38_97_20_000                                                                       # [SC-POPLI-2003]
CBI_SPECIAL_COURT_CASES = 32                   # "one of the 32 cases filed by the CBI" under the Special Court Act [SC-POPLI-2003]
SC_BENCH_SPLIT = (2, 1)                        # majority Pasayat J + Agrawal J; Shah J would have acquitted [SC-POPLI-2003]
BANKS_EXAMINED, DETAILED_FINDINGS = 180, 32    # [JC-6]
SBI_SHORTFALL_CRORE = 649                      # [JC-6]
SBI_REPAID_CRORE = (574.76, 47.76, 0.20)       # 13-24 Apr 1992 [JC-6]
NHB_FUNDED_CRORE = 489.75                      # of the 574.76, from seven NHB cheques [JC-6]

# ================================================================ 6. what changed (dated; "explicit" = a source ties it to the scam)
CHANGES = [
    ("Jun 1992 (22 Jun for the RF ban)", "RBI: no inter-bank ready forwards in dated securities; all G-sec deals through SGL "
     "accounts; buyer pays only after receiving the SGL form; two signatures; record of every BR; broker only brings "
     "parties together", "EXPLICIT: 'following the initial recommendations of the Janakiraman Committee' [RBI-REPO-1999]"),
    ("Aug 1992", "Special Court Act (deemed from 6 Jun 1992) for offences in securities deals 1 Apr 1991 - 6 Jun 1992",
     "EXPLICIT by its own coverage window [SPC-ACT-1992]; government's response per [IIMA-1992]"),
    ("1992 (Aug report)", "RBI computerises SGL processing at its Bombay Public Debt Office", "EXPLICIT: after the committee's "
     "recommendation [JC-3]"),
    ("Apr 1993", "the committee calls for 'a central depository for all securities in which a bank normally deals'",
     "EXPLICIT recommendation [JC-6] (NOT proof that NSDL came from it)"),
    ("1 Jun 1994", "repo allowed again for banks, only in T-bills / approved dated G-secs and only through SGL accounts at RBI",
     "in the years after [RBI-REPO-1999]"),
    ("Nov 1994", "inter-bank securities deals directly between banks, no broker; or through NSE members 'wherein the "
     "transactions were transparent'", "in the years after [RBI-REPO-1999]"),
    ("Jul 1995", "RBI's Delivery versus Payment (DvP) in Mumbai: securities and money move together", "in the years after "
     "[RBI-DVP-2000]; '99%' of G-sec trading via SGL with DvP by May 2002 [RBI-GSEC-2002]"),
    ("Nov 1992 / Jun 1994 / Nov 1994", "NSE incorporated / debt market (WDM) live / equity (CM) screen trading live",
     "in the years after [ISMR-2000] - no source read ties NSE's creation to the scam"),
    ("25 Jan 1995", "SEBI Act amended: penalties and adjudication chapters, appellate tribunal", "in the years after [SEBI-ACT-1992]"),
    ("14 Mar 1995", "BSE's BOLT screen trading", "in the years after [BS-BSE150] VIA-L034"),
    ("Apr 1996", "NSCCL starts clearing and settlement (counterparty guarantee)", "in the years after [ISMR-2000]"),
    ("Aug / Nov / Dec 1996", "Depositories Act; NSDL operations; demat trading begins", "in the years after [NSDL-STORY] [ISMR-2000]"),
    ("2 Jul 2001", "no new deferred (carry-forward, 'badla'-type) positions; rolling settlement spreads", "in the years after [SEBI-2001]"),
    ("27 Jan 2023", "T+1 settlement complete", "today's system [L034-T1] - link to L034, do not re-explain"),
]

# ================================================================ derived values (computed, then asserted)
peak = SENSEX_CLOSE[date(1992, 4, 22)]
start = SENSEX_CLOSE[date(1991, 1, 25)]
rise_mult = peak / start                                                    # 4.67x
rise_pct = rise_mult - 1                                                    # +367%
rise_days = (date(1992, 4, 22) - date(1991, 1, 25)).days                    # 453 days
rise_months = rise_days / 30.44                                             # ≈ 14.9 months
implied_prev_close = SENSEX_CLOSE[date(1992, 4, 28)] + FALL_28APR["points"]  # 4,467.31 (= peak close to 0.01)
fall_28apr_pct = FALL_28APR["points"] / implied_prev_close                  # 12.77%
mavg = SENSEX_MONTHLY_AVG
mavg_rise = mavg["Apr 1992"] / mavg["Jan 1991"]                             # 4.15x (monthly averages)
_keys = list(mavg)                                                          # insertion order = calendar order
low_month = min(_keys[_keys.index("Apr 1992"):], key=lambda k: mavg[k])     # lowest monthly average AFTER the peak month
mavg_fall = 1 - mavg[low_month] / mavg["Apr 1992"]                          # -47% Apr 1992 avg -> Jul 1993 avg
peak_close_to_low_avg = 1 - mavg[low_month] / peak                          # ≈ -51% (close vs monthly average: label!)
mar92_to_mar93 = mavg["Mar 1993"] / mavg["Mar 1992"] - 1                    # -31%
mcap = BSE_MCAP_END_MARCH_CRORE
mcap_rise = mcap[1992] / mcap[1991]                                         # 3.56x in a year
mcap_fall = 1 - mcap[1993] / mcap[1992]                                     # -41.8%
mcap_lost_crore = mcap[1992] - mcap[1993]                                   # ₹1,35,217 crore
exposure = AMOUNTS_CRORE["JC-2 total problem exposure (Jul 1992)"]
gross = AMOUNTS_CRORE["JC-6 gross problem exposure (29 Apr 1993)"]
exposure_share_mcap = exposure / mcap[1992]                                 # ≈ 1.1% of BSE market value (Mar 1992)
mcap_loss_vs_exposure = mcap_lost_crore / exposure                          # ≈ 38x
exposure_usd = exposure * CRORE / INR_PER_USD["Jul 1992"]                   # ≈ $1.24 billion (dual-rate era: "about")
gross_vs_jc2 = gross / exposure - 1                                         # +13.6%
exposure_share_txns = exposure / TXNS["face_value_crore"]                   # 0.28% of the deals' face value
txn_per_day_crore = TXNS["face_value_crore"] / TXN_DAYS                     # ≈ ₹3,068 crore a calendar day
gsec_vs_stock_volume = (GSEC_MARKET_PER_DAY_CRORE[0] / STOCK_MARKET_PER_DAY_CRORE[1],
                        GSEC_MARKET_PER_DAY_CRORE[1] / STOCK_MARKET_PER_DAY_CRORE[0])   # 15x to 80x
badla_vs_formal = (COST_BADLA_PCT[0] / COST_FORMAL_PCT[1], COST_BADLA_PCT[1] / COST_FORMAL_PCT[0])   # 1.75x to 2.2x
foreign_overweight = FOUR_FOREIGN_BANKS["share_of_deals"] / FOUR_FOREIGN_BANKS["deposit_share_1990_91"]  # ≈ 22.6x
mcb_br_vs_assets = MCB_BR_HELD_BY_ONE_BANK_CRORE / MCB_ASSETS_BELOW_CRORE  # > 57x its whole balance sheet
sbi_one_broker_share = SBI_VIA_ONE_BROKER_CRORE / SBI_GSEC_FY92_CRORE      # 35.6%
sbi_volume_mult = SBI_VOLUME_CRORE["Mar 1992"] / SBI_VOLUME_CRORE["Apr 1991"]   # 8.7x in a year
sbi_repaid = sum(SBI_REPAID_CRORE)                                          # 622.72
nhb_share_of_repayment = NHB_FUNDED_CRORE / SBI_REPAID_CRORE[0]             # 85% of the Grindlays payment orders
days_report_to_committee = (date(1992, 4, 30) - date(1992, 4, 23)).days     # 7
days_report_to_rf_ban = (date(1992, 6, 22) - date(1992, 4, 23)).days        # 60
sebi_act_before_report_days = (date(1992, 4, 23) - date(1992, 4, 4)).days   # 19
death_to_sc_days = (date(2003, 1, 14) - date(2001, 12, 31)).days            # 379
nse_inc_to_cm_years = 1994 - 1992                                           # 2
years_scam_to_t1 = 2023 - 1992                                              # 31

# ================================================================ true-scale pictures for the designer
TRUE_SCALE = {
    "HOOK: the Sensex line, 25 Jan 1991 -> 22 Apr 1992 -> 1993": dict(
        closes=SENSEX_CLOSE, monthly=SENSEX_MONTHLY_AVG, linear_ok=True,
        note="Draw the RBI monthly averages (Jan 1991 996 -> Apr 1992 4,131 -> Jul 1993 2,190) as the line, and pin the two "
             "exact closes from the committee: 956.11 (25 Jan 1991) and 4,467.32 (22 Apr 1992). 4.7x in about 15 months. "
             "Mark 23 Apr 1992 (Times of India item) one day after the peak. The 28 Apr 1992 one-day fall (-12.77%) is "
             "SECOND: label 'as reported' or leave it off the chart. Never draw a daily path between points (none read)."),
    "Two markets side by side (1992)": dict(a=GSEC_MARKET_PER_DAY_CRORE, b=STOCK_MARKET_PER_DAY_CRORE,
        ratio=gsec_vs_stock_volume, linear_ok=True,
        note="Government-securities market Rs 3,000-4,000 crore a day vs stock market Rs 50-200 crore a day (IIMA, 1992): "
             "a big pipe next to a thin one. Cross-check: the banks' reported deals average about Rs 3,068 crore a calendar "
             "day over Apr 1991-May 1992 (COMPUTED from the committee's Rs 12,85,549 crore)."),
    "The price of money: 18-20% vs 35-40%": dict(a=COST_FORMAL_PCT, b=COST_BADLA_PCT, linear_ok=True,
        note="Two bars: bank money vs stock-market badla money (IIMA, 1992) - about double. The committee's badla range "
             "7.8%-59.1% (Jan 1991-Apr 1992) as a whisker. This gap is the motive in one picture."),
    "A ready forward vs the scam version (flow)": dict(steps_normal=["Bank A sells G-secs to Bank B for cash",
        "SGL form moves the securities in RBI's ledger", "later Bank A buys them back at a fixed, slightly higher price"],
        steps_scam=METAMORPHOSIS_STEPS, linear_ok=True,
        note="Left: bank-to-bank, securities in RBI's book. Right: the cheque detours through a broker's account and the "
             "securities are replaced by a BR ('an IOU'). Use Node/Flow; label every arrow with the report's words."),
    "Paper money: Rs 576 crore of receipts from a bank with under Rs 10 crore": dict(
        a=MCB_ASSETS_BELOW_CRORE, b=MCB_BR_HELD_BY_ONE_BANK_CRORE, ratio=mcb_br_vs_assets, linear_ok=True,
        note="A tiny square (the co-operative bank's whole balance sheet, < Rs 10 crore) beside a wall of receipts 57+ times "
             "bigger held by one large bank (JC-1, JC-2). Name the institutions only as the report did (CARE)."),
    "Four banks, 3% of deposits, 68% of the deals": dict(a=0.03, b=0.6768, ratio=foreign_overweight, linear_ok=True,
        note="100-square grids: 3 lit vs 68 lit (JC-2, 1992). No bank names on screen (CARE)."),
    "Musical chairs: SBI's hole filled from NHB's money": dict(shortfall=SBI_SHORTFALL_CRORE, repaid=sbi_repaid,
        nhb=NHB_FUNDED_CRORE, linear_ok=True,
        note="Rs 649 crore missing at SBI -> 'repaid' 13-24 Apr 1992 with Rs 622.72 crore, of which Rs 489.75 crore came from "
             "seven NHB cheques (JC-6). One hole closed by opening another: the committee's 'musical chairs'."),
    "The amount vs the market (honest scale)": dict(a=exposure, b=mcap[1992], c=mcap_lost_crore,
        share=exposure_share_mcap, multiple=mcap_loss_vs_exposure, linear_ok=False,
        note="Rs 3,542.79 crore is about 1.1% of BSE market value at end-March 1992 (Rs 3,23,363 crore) - COMPUTED. Market "
             "value then fell Rs 1,35,217 crore by end-March 1993 (-42%): about 38 times the exposure. Draw as area squares. "
             "Say WHY this matters: the crash was not just 'the scam money leaving' - IIMA (1992) argued panic over 'tainted' "
             "shares under the Special Court ordinance did more. Attribute; do not settle the debate."),
    "Then vs now: the plumbing": dict(then=["BR on paper", "cheques via brokers", "manual RBI ledger", "account period"],
        now=["G-secs in RBI's SGL with DvP (1995)", "screens (NSE 1994, BOLT 1995)", "clearing corporation (1996)",
             "depository / demat (1996)", "T+1 (2023)"], linear_ok=True,
        note="Then/now split screen; for 'now' show only the labels and hand off to L034 ('how a share purchase works today')."),
}

# ================================================================ asserts: sources agree with each other
assert abs(sum(JC2_PARTS) - AMOUNTS_CRORE["JC-2 total problem exposure (Jul 1992)"]) < 0.005
assert abs(AMOUNTS_CRORE["JC-2 total problem exposure (Jul 1992)"] - 350.00 - AMOUNTS_CRORE["JC-2 net of Rs 350 crore seized securities (Jul 1992)"]) < 0.005
assert abs(sum(sum(v) for v in JC6_PARTS.values()) - gross) < 0.005
assert [round(sum(v), 2) for v in JC6_PARTS.values()] == [2262.57, 1473.47, 288.41]
assert abs(TXNS["rf"] + TXNS["outright"] + TXNS["others"] - 1) < 1e-9
assert abs(TXNS["gsec"] + TXNS["psu_bonds"] + TXNS["units"] + 0.0206 - 1) < 1e-9          # + 'others' 2.06%
assert SLR_PCT + CRR_INCREMENTAL_PCT == LOW_OR_NO_INTEREST_PCT
assert round(sbi_one_broker_share, 3) == 0.356                                           # the committee's "35.6 per cent"
assert abs(sbi_repaid - 622.72) < 0.005
assert sum(MARUTI_CHEQUES_RS) == MARUTI_TOTAL_RS                                         # four cheques = Rs 38,97,20,000
assert abs(implied_prev_close - peak) <= 0.011                                           # 28 Apr fall measured from the peak close
assert round(fall_28apr_pct * 100, 2) == FALL_28APR["pct"]                               # 570.42 / 4,467.31 = 12.77%
assert 3_000 <= txn_per_day_crore <= 4_000                                               # matches IIMA's "Rs 3000-4000 crores a day"
assert low_month == "Jul 1993" and mavg["Apr 1993"] > mavg["Jul 1993"]                    # lowest monthly average after the peak
assert max(mavg, key=mavg.get) == "Apr 1992"
assert SENSEX_ANNUAL_AVG["1992-93"] > SENSEX_ANNUAL_AVG["1991-92"]                        # the FY average still rose: label carefully
assert date(1992, 4, 4) < date(1992, 4, 23) and date(1992, 1, 30) < date(1992, 4, 23)     # SEBI's statutory powers PREDATE the report
assert date(1992, 4, 22) < date(1992, 4, 23) < date(1992, 4, 30)                          # peak, then the news item, then the committee
assert TIMELINE == sorted(TIMELINE, key=lambda x: x[0])

# ================================================================ asserts: what a narrator may say (fixes the rounding)
assert start == 956.11 and peak == 4_467.32                                              # "from 956 to 4,467"
assert round(rise_mult, 2) == 4.67 and round(rise_pct * 100) == 367                     # "almost five times" / "up 367%"
assert rise_days == 453 and 14.8 < rise_months < 15.0                                    # "in about fifteen months"
assert round(mavg_rise, 1) == 4.1                                                        # monthly averages: "more than four times"
assert round(mavg_fall * 100) == 47                                                      # "the monthly average fell about 47% by July 1993"
assert 0.50 < peak_close_to_low_avg < 0.52                                               # "about half" (peak close vs Jul 1993 average)
assert round(mar92_to_mar93 * 100) == -31
assert round(mcap_rise, 2) == 3.56                                                       # BSE market value x3.56, Mar 1991 -> Mar 1992
assert round(mcap_fall * 100, 1) == 41.8 and mcap_lost_crore == 1_35_217                 # "-42%, about ₹1.35 lakh crore"
assert round(mcap_lost_crore / LAKH, 2) == 1.35
assert round(exposure) == 3_543 and exposure > 3_500                                     # "over ₹3,500 crore"
assert round(gross) == 4_024 and round(gross_vs_jc2 * 100, 1) == 13.6                    # "about ₹4,024 crore by April 1993"
assert round(exposure_share_mcap * 100, 1) == 1.1                                        # "about 1% of the market's value"
assert round(mcap_loss_vs_exposure) == 38                                                # "about 38 times"
assert round(exposure_usd / B, 2) == 1.24                                                # "about $1.2 billion at the time"
assert round(exposure_share_txns * 100, 2) == 0.28
assert TXNS["n"] == 87_271 and TXNS["face_value_crore"] == 12_85_549                     # "87,271 deals, ₹12.86 lakh crore face value"
assert round(TXNS["face_value_crore"] / LAKH, 2) == 12.86
assert round(txn_per_day_crore) == 3_068                                                 # "about ₹3,000 crore a day"
assert gsec_vs_stock_volume == (15.0, 80.0)                                              # "15 to 80 times the stock market"
assert round(badla_vs_formal[0], 2) == 1.75 and round(badla_vs_formal[1], 1) == 2.2      # "about double"
assert round(foreign_overweight) == 23                                                   # 3% of deposits, 68% of deals
assert mcb_br_vs_assets > 57                                                             # "more than 57 times its assets"
assert round(sbi_volume_mult, 1) == 8.7                                                  # SBI's monthly volume ~1,000 -> ~8,700 crore
assert round(nhb_share_of_repayment * 100) == 85
assert days_report_to_committee == 7 and days_report_to_rf_ban == 60
assert sebi_act_before_report_days == 19                                                 # "nineteen days before the report"
assert death_to_sc_days == 379 and SC_BENCH_SPLIT == (2, 1)
assert round(MARUTI_TOTAL_RS / CRORE, 2) == 38.97                                         # "about ₹39 crore of Maruti Udyog's money"
assert BANKS_EXAMINED == 180 and DETAILED_FINDINGS == 32
assert nse_inc_to_cm_years == 2 and years_scam_to_t1 == 31

# ================================================================ title (<= 60 chars, searchable phrase first, no person's name)
TITLE_IDEA = "1992 Scam Explained: How ₹3,500 Crore Slipped Out of Banks"   # pays off: RF + broker-routed cheques + BRs
TITLE_ALTERNATES = ["1992 Scam Explained: Fake Bank Receipts and a 4.7x Sensex",  # [JC-6] closes, 4.67x
                    "1992 Scam Explained: How Bank Money Flooded the Sensex",     # the brief's working idea, shortened
                    "1992 Securities Scam Explained: The Paper That Moved Crores"]  # "a kind of paper money" [JC-6]
assert all(len(t) <= 60 for t in [TITLE_IDEA] + TITLE_ALTERNATES)
assert all(t.startswith(("1992 Scam Explained", "1992 Securities Scam Explained")) for t in [TITLE_IDEA] + TITLE_ALTERNATES)
assert all("Mehta" not in t for t in [TITLE_IDEA] + TITLE_ALTERNATES)

TIME_SENSITIVE = {
    "none of substance": "Every figure here is historical (1991-2003) and fixed. If the script mentions today's system, "
                         "take it from L034's file with its dates (T+1 since 27 Jan 2023, demat-only transfers from 1 Apr 2019).",
    "rates": "Dollar conversions use FRED's 1992 monthly averages in a dual-rate year: always 'about $1.2 billion at the time'.",
}

LEFT_OUT = """
- JPC FINDINGS. The Joint Parliamentary Committee's report (presented 21 Dec 1993 per the Lok Sabha listing - SECOND) could
  not be opened (eparlib.sansad.in unreachable). Nothing from it is quoted or paraphrased; only its appointment (7 Aug 1992,
  [JC-3]) and the presentation date (SECOND, label it) may be said. Pre-release press claims about it and any political
  conclusions: out.
- OTHER AMOUNTS. "Rs 4,000 crore", "Rs 5,000 crore", "Rs 24,000 crore" (explainer sites), "Rs 1,000 crore deployed" (Business
  Today 2011) and "Rs 1,723 crore of assets" (custodian litigation): different or unclear measures, not used. The film uses
  Rs 3,542.79 crore (committee, Jul 1992; 'over Rs 3,500 crore' in IIMA 1992) and Rs 4,024.45 crore (committee's gross figure,
  Apr 1993), each with what it measures. The first report's own total (OCR reads "Rs.3018.63 crores" but its two tables add
  to 3,078.6) is ambiguous in the scan - not used.
- SENSEX LOWS FROM SECONDARY SOURCES. "2,529 in August 1992" (Business Today 2011), "about 2,595 in early August" (Hindustan
  Times via search), "1,980 in April 1993" (one regional site) - daily lows not confirmed from BSE or RBI. The film uses RBI's
  monthly averages (lowest after the peak: 2,190.34 in July 1993). The 28 Apr 1992 one-day fall (-12.77%, 3,896.89) is
  SECOND (Business Standard 2025, search snippet) but its arithmetic matches the committee's peak close; use only with
  "as reported". Whether the BSE traded on 23-27 April 1992 (a brokers' strike is mentioned in Parliament) was not
  confirmed: do not narrate those days.
- "SEBI WAS CREATED / GOT POWERS BECAUSE OF THE SCAM": FALSE on dates. The ordinance (30 Jan 1992) and the Act (4 Apr 1992)
  came BEFORE the 23 Apr 1992 report. Business Today's "The SEBI Act was enacted in the aftermath" is wrong on timing.
  What came after: broker regulations (23 Oct 1992), the 1995 amendment (penalties, tribunal; 25 Jan 1995) - stated as "in
  the years after", not as caused by the scam (no source read says so).
- NSE / NSDL "BORN FROM THE SCAM": no source read today ties NSE's creation (incorporated Nov 1992) or NSDL (1996) to the
  scam. Say "in the years after". The committee itself DID call for "a central depository" (Apr 1993) - that may be said as
  its recommendation. DvP (Jul 1995): RBI documents give no cause; "in the years after".
- BADLA'S BAN AND RETURN (SEBI ban effective Mar 1994, revised carry-forward Oct 1995 - search snippets and SEBI circular
  titles only): too tangled and SECOND; the film says only that deferred/carry-forward positions ended from 2 Jul 2001 (SEBI
  circular, READ) and that NSE had no badla by 2000 (ISMR, READ).
- PEOPLE. Every living person is out: the journalist who wrote the 23 Apr 1992 Times of India item (her name is widely
  reported but is not needed; rule: no living individual named), all other brokers and firms named in the committee's
  tables, bank officers named in the reports, Harshad Mehta's family members, committee members by name (say "the RBI's
  Janakiraman Committee"). Harshad Mehta (deceased) appears only through documented court outcomes and the committee's
  attributed findings.
- HIS SENTENCE. The length of Harshad Mehta's 1999 sentence is not in the Supreme Court judgment, and no reputable report of
  it was opened today ("five years" appears only on low-quality pages) - not stated. "Convicted of four of 27 cases" and
  "most cases pending when he died" (Wikipedia-derived): not confirmed - not stated. Confirmed: one conviction (Special
  Court, Sep 1999; confirmed 2:1 by the Supreme Court, 14 Jan 2003, after his death) and that a case against him "was
  'abated' after he died in 2001" (Tribune 2018, one SBI case) - say "other cases ended with his death" only in that sense.
- DRAMATISED DETAILS. The 2020 streaming series and the 1992-era books/films: no scene, line, motive, lifestyle detail,
  car, house, phone call, bribe allegation or "Big Bull" nickname is used. Nothing from them unless an official source
  above confirms it (none is needed).
- POLITICS. Allegations involving politicians (including a 1993 bribe claim), ministers' resignations, party positions on the
  JPC, the IMF context, and "the government's knee-jerk response" (IIMA's phrase) beyond one attributed sentence: out.
- RUMOURS IN THE IIMA PAPER: hawala routes, India Development Bonds, bribes and kickbacks - labelled "rumoured" or
  speculative by the authors themselves: out. Its claim that Harshad Mehta could clear his dues: out.
- PSU SHARE BUNDLES, Fairgrowth, Bank of America "Off the Books" deals, PMS details, 'tainted shares' lists: real findings
  but side plots; out unless one line is needed.
- NIFTY 1991-92 "+267%": NSE's own review of a back-calculated index (Nifty launched Apr 1996). Optional, words only, with
  "as NSE's 2000 review put it"; the film's index is the Sensex.
- Inflation-adjusted values and "today's rupees": no sourced deflator - out. All money is nominal.
- Photos of any person, newspaper mastheads (Times of India), bank logos, a recreated "news clipping" of the 23 Apr 1992
  item (its text was not read): out.
"""

CARE = """
OFFICIAL FINDINGS, IN THEIR OWN WORDS. Every finding is attributed and dated: "the RBI's Janakiraman Committee found, in
  1992-93, ..." Quote only the exact sentences in this file; otherwise paraphrase and say so. The committee called its numbers
  "problem exposure" - never call them "losses", "loot" or "stolen".
COURT OUTCOMES ONLY. Harshad Mehta (died 31 Dec 2001) may be named only with documented facts: the Special Court convicted
  him in Sept 1999 in a case about Maruti Udyog's funds (about Rs 39 crore); he died while his appeal was pending; on 14 Jan
  2003 the Supreme Court, by a 2-1 majority, confirmed that conviction (one judge would have acquitted). The committee's
  findings that name him are its findings, attributed ("the committee traced..."), never the narrator's verdict. No
  adjectives ("mastermind", "Big Bull", "kingpin", "genius"), no motives, lifestyle, wealth, health or family. Never in the
  title, thumbnail or description's first line. The film is about the mechanism; his name should appear at most two or three
  times.
NO LIVING INDIVIDUAL NAMED - brokers, bankers, officials, journalists, committee members, relatives. Institutions only.
INSTITUTIONS ONLY AS THE REPORTS NAMED THEM, with the date: e.g. "the committee found the State Bank of India's books did not
  match RBI's ledger (April 1992)"; "receipts issued by two small banks - since put into liquidation, the committee noted -
  had nothing behind them". Recommendation: name only SBI, the National Housing Bank, and the two small issuing banks (Bank
  of Karad, Metropolitan Co-operative Bank) if names are needed; keep foreign banks as "four foreign banks" (the report's
  own aggregate). Never imply anything about any bank today.
NO DRAMATISATION AS FACT. Nothing from the 2020 series or any film or book unless an official source above confirms it.
  Recreated documents (PaperDoc) quote only the committee's or RBI's real sentences and are listed as recreations; no fake
  receipts with real bank names, no fake newspaper.
NO POLITICS beyond documented dates of laws, committees and reports. No party, minister or politician named.
NO MOCKERY of anyone - not of the banks' staff, investors, regulators or the deceased. Ordinary investors who lost money did
  nothing wrong: say so plainly.
THE CRASH, HONESTLY. Do not say the scam money "caused" the whole fall. Say: the Sensex fell by about half (monthly averages)
  and market value by about 42% in a year; the committee's exposure was about 1% of market value; IIMA's 1992 paper argued
  panic over 'tainted' shares under the Special Court ordinance mattered more (attributed view). NSE's 2000 review linked the
  fall to "certain irregularities in securities transactions" - quote it as NSE's words.
"WHAT CHANGED". Only the RBI's June 1992 instructions (RBI: "following the initial recommendations of the Janakiraman
  Committee"), the Special Court Act and the committee's own recommendations are tied to the scam by sources. Everything
  else (NSE screens, DvP, depositories, the end of carry-forward, T+1) is "in the years after" - never "because of". SEBI's
  statutory powers came BEFORE the scam was reported: say so, it is a good surprise.
NO ADVICE. No security, bank or broker recommended or warned against; no "buy the dip", no "markets always recover". On
  screen: "For education only. Not investment advice. Past results do not predict future returns." The reforms reduced
  risks; they did not remove them (the L034 film's Karvy case, 2019, is the proof - link, don't retell).
UNITS AND DATES. ₹ with crore/lakh crore first, "about $1.2 billion at the time" second. Every number keeps its date. The
  Sensex closes are the committee's; the line is RBI's monthly averages - label which is which.
"""

STORY = """
Hook + six chapters, ~1,300-1,600 words, facts only from this file. Spine: the scam was a plumbing failure - money that was
supposed to sit still in banks' government-bond books leaked into the stock market through paper that promised securities
nobody held - and the fix was plumbing too.

HOOK (<= 45 s). Frame 0, true scale: the Sensex line. 956 on 25 January 1991 -> 4,467 on 22 April 1992: almost five times
in about fifteen months (the RBI committee's own figures). The next day, 23 April 1992, a Times of India item reported a
shortfall in government securities at the State Bank of India. By July 1993 the index's monthly average was about 47% below
April 1992's (RBI), and BSE's market value had fallen about 42% between March 1992 and March 1993.
Promise: where the money came from, the one piece of paper that made it possible, and what changed so it is much harder now.
OPEN LOOP A: "The money did not come from investors. It came from a market most people never see - and it moved 15 to 80
times more money a day than the stock market." (pays ch. 1). OPEN LOOP B: "An RBI committee later called one piece of paper
'a kind of paper money'. What was it?" (pays ch. 2). OPEN LOOP C: "And the surprise: India's market regulator already had its
legal powers before any of this came out. So what actually fixed it?" (pays ch. 6).

1. TWO MARKETS (1991-92). Banks had to keep 38.5% of deposits in government securities (SLR) and 25% of new deposits as cash
   with RBI (CRR) - 63.5% earning little. Government-securities market: Rs 3,000-4,000 crore a day, about a dozen RBI-approved
   brokers, money at 18-20%. Stock market: Rs 50-200 crore a day, ~500 brokers, borrowing through 'badla' at 35-40% (the
   committee's range: 7.8%-59.1%). Public-sector companies had surplus cash parked with banks (PSU bonds Rs 20,700 crore
   raised 1986-92). The gap in the price of money is the motive. The ready forward (repo) in plain words: a pawnbroker's loan
   against government securities (IIMA). Loop: "To cross from one market to the other, that loan had to change shape."

2. THE METAMORPHOSIS - pays LOOP B. Three steps (IIMA, 1992; matched by the committee): settlement routed through the broker;
   a cheque made out to a bank credited to the broker's own account; the security dropped - replaced by a bank receipt, "an
   IOU (I owe you securities!)". The committee: BRs without backing became "a kind of paper money which circulated from bank
   to bank like a stage army of soldiers". True scale: a co-operative bank with under Rs 10 crore of assets had receipts held
   by one big bank for Rs 576 crore. Four foreign banks with 3% of deposits did 68% of the deals. 87,271 deals, Rs 12.86 lakh
   crore face value in 14 months. "Thus the stage was set for an era of irregular dealings in money disguised as securities
   transactions." Loop: "And all that cheap money was looking for one place to go."

3. THE BOOM (1991 - April 1992). The Sensex line in full; BSE market value Rs 90,836 crore (Mar 1991) -> Rs 3,23,363 crore
   (Mar 1992), 3.56 times. Everyone holding shares felt richer - including people who knew nothing about receipts.
   (Optional: committee - of the funds it could trace in six banks' broker accounts, over Rs 433 crore went into shares and
   units.) Loop: "Then RBI asked one bank a simple question."

4. THE MUSIC STOPS (Jan-Apr 1992). RBI had been asking questions since January 1992; on 2 April it asked SBI for its
   holdings - SBI could give only January's. Its books did not match RBI's ledger: Rs 649 crore short. It was 'repaid' 13-24
   April - Rs 489.75 crore of it from cheques of another bank, the National Housing Bank (committee). One hole filled by
   digging another: "like a game of musical chairs ... detected only when the music stopped." 23 April: the Times of India
   item. 30 April: the RBI committee. The fall: monthly average 4,131 (Apr 1992) -> 2,190 (Jul 1993), about 47%; BSE market
   value -42% by March 1993 (Rs 1.35 lakh crore). Honest scale: the committee's Rs 3,543 crore was about 1% of the market's
   value; IIMA argued panic over 'tainted' shares hit harder (attributed). Loop: "So who found what?"

5. WHAT THE INQUIRIES AND COURTS FOUND. The committee's numbers: Rs 3,542.79 crore (July 1992), Rs 4,024.45 crore gross (April
   1993) - money paid out with nothing real held in return. Why nobody caught it: RBI's ledger was kept by hand; rules were
   treated like "parking regulations" - "easier to park in a 'no parking' zone and pay the fine"; RBI "had no inkling" funds
   were going to the stock market. A Joint Parliamentary Committee (Aug 1992; report Dec 1993) and a Special Court law (Aug
   1992, for deals from 1 Apr 1991 to 6 Jun 1992; 32 CBI cases). Courts, documented only: the Special Court convicted
   Harshad Mehta in Sept 1999 in a case about Maruti Udyog's funds (about Rs 39 crore); he died on 31 Dec 2001 with his
   appeal pending; on 14 Jan 2003 the Supreme Court, 2-1, confirmed the conviction. Loop: "Punishment came slowly. The
   plumbing changed faster."

6. THE PLUMBING CHANGED - pays LOOP C - THEN WHAT YOU CAN LEARN. SEBI's statutory powers date from 30 Jan 1992 - before the
   report. What followed: June 1992, RBI (following the committee): no bank-to-bank ready forwards in dated securities, every
   G-sec deal through RBI's SGL ledger, pay only after receiving the transfer, a record of every BR; RBI computerises its
   ledger; Apr 1993 the committee calls for "a central depository". In the years after: repo back only inside RBI's ledger
   (1994); bank deals without brokers or through NSE (Nov 1994); securities and money moving together - DvP (July 1995); NSE
   screens (Nov 1994), BOLT (1995), a clearing corporation (1996), depositories and demat (1996), the end of carry-forward
   positions (2 Jul 2001), T+1 (2023) - "how a share purchase works today" is in our film on buying a share (L034).
   LESSONS (usable): (1) a market rising on borrowed or diverted money can fall fast - ask where the money is coming from;
   (2) paper is only as good as what stands behind it: settlement, custody and records matter more than tips; (3) prices rose
   for everyone and fell for everyone, including people who did nothing wrong; (4) check that what you own is really held in
   your name - the depository's statement (CAS, see L034). LIMITS (honest): hindsight makes it look obvious; the reforms
   reduced risk, they did not remove it; past results do not predict future returns. END: pull back to the Sensex line and the
   two pictures side by side - a receipt on paper then, a ledger entry that moves only against payment now.
"""

PHOTOS = """
Freely licensed leads only (CC BY, CC BY-SA, CC0, public domain). Nothing was downloaded. No photo of any individual. No
logos (RBI, SEBI, BSE, NSE, banks, Times of India) as artwork. tools/fetch_photo.py accepts only CC BY / CC0 / PDM: CC BY-SA
files need the film agent's care (credit + same licence for the photo itself) or a non-SA alternative. Commons pages read 29
Dec 2026 (READ*). No free photo from 1991-93 of the BSE, a trading ring or an Indian bank's securities desk was found: every
building photo below is LATER - caption it "today" or with its year, never as 1992.
ALREADY IN THE REPO (credited, reusable):
- assets/photos/bse_building_mumbai.jpg - "Bombay Stock Exchange", Niyantha, CC BY 2.0,
  https://www.flickr.com/photos/10038095@N02/2134853158 (a later photo of the BSE tower).
- assets/photos/dalal_street_mumbai.jpg - "Dalal Street", Niyantha, CC BY 2.0, https://www.flickr.com/photos/10038095@N02/2134072765
- (Do NOT use nyse_*, chicago_stock_exchange_board.jpg or stock_screens_tokyo_* as India.)
RBI BUILDING, MUMBAI (Category:Reserve_Bank_of_India,_Mumbai, 18 files):
- https://commons.wikimedia.org/wiki/File:Mumbai,_reserve_bank_of_india_01.jpg - Sailko, CC BY 3.0, 1 Nov 2019, 3752x2808
  (CC BY: simplest licence; "Mumbai, reserve bank of india 02.jpg" is the same set - read its page).
- https://commons.wikimedia.org/wiki/File:Tower_and_building_of_Reserve_Bank_of_India,_Mumbai_01.jpg - Pinakpani, CC BY-SA
  4.0, 12 Jun 2018, 3096x4128 (tall; 02-04 in the same category).
- https://commons.wikimedia.org/wiki/File:RBI-Tower.jpg - Nichalp, CC BY-SA 2.5 / CC BY-SA 3.0 / GFDL, 7 Aug 2005, 506x683
  (small; oldest of the set).
- Others to check on build day: "RBI-Entrance.jpg", "Reserve Bank of India, Mumbai HQ in September 2024.jpg", "Side angle
  view of RBI, Mumbai.jpg" (read each page; avoid "BOMBAY MINT Post Card.jpg" - a postcard, rights unclear).
DALAL STREET (Category:Dalal_Street, 6 files):
- https://commons.wikimedia.org/wiki/File:Dalal_Street_sign.jpg - Nick Gray (Flickr 35034365374@N01), CC BY-SA 2.0, 16 Aug
  2007, 1600x1200 (street sign with the tower behind).
- https://commons.wikimedia.org/wiki/File:Dalal_street.JPG - uploader Rungtaaadi (no machine-readable author), CC BY-SA 3.0 /
  2.5 / 2.0 / 1.0 or GFDL (multi-licence), 8 May 2007, 2816x2112.
BSE TOWER (leads from L034's research, Commons pages read 29 Dec 2026):
- https://commons.wikimedia.org/wiki/File:Bombay_stock_exchange_market.jpg - Jishnu12684, CC0 1.0, 22 Jun 2025, 3072x4080.
- https://commons.wikimedia.org/wiki/File:Phiroze_Jeejeebhoy_Towers_(Bombay_Stock_Exchange).jpg - Appaiah (Flickr
  90025943@N00), CC BY-SA 2.0, 14 Aug 2007, 1024x768.
- https://commons.wikimedia.org/wiki/File:BSE_(13050422343).jpg - Ashwin Kumar, CC BY-SA 2.0, 15 Feb 2014, 3063x4625.
OLD SHARE CERTIFICATE (paper era; not 1992-specific):
- https://commons.wikimedia.org/wiki/File:Best_share_certificate.jpg - BOMBMAN (Flickr
  https://www.flickr.com/photos/99622129@N00/303609258), CC BY 2.0, photo 22 Nov 2006, 640x472 (small) - certificate of the
  Bombay Electric Supply and Tramways company; label "an old Indian share certificate", no year.
DOCUMENTS: the Janakiraman Committee report pages (RBI, 1992-93) - licence for reproduction not confirmed; draw them as
  labelled recreations (PaperDoc) quoting only the sentences in this file, and list them in photos.json "recreations".
  A bank receipt: draw a GENERIC blank form labelled "illustration", with no real bank's name, number or signature.
DO NOT USE: any photo of Harshad Mehta, his family, brokers, bankers, journalists or officials; stills from the 2020 series
  or any film; press/agency photos; newspaper front pages; AI images of real people, places or 1992 events.
"""
# ===================================================================================================================
# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================
# ===================================================================================================================

# =====================================================================================================================
# ============ THE FILM BLOCK (stage 1, 29 Dec 2026): every on-screen and spoken number, computed and asserted ===========
# ============ (later stages: never edit this block; add yours below it, above the `__main__` line) ==================
# =====================================================================================================================


def grp(n):
    """Indian digit grouping: 323363 -> '3,23,363'; 90836 -> '90,836'; 4467 -> '4,467'"""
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


def inr(n):
    """₹ with Indian grouping: inr(3000) -> '₹3,000'"""
    return "₹" + grp(n)


def cr(n):
    """₹ crore: cr(649) -> '₹649 CRORE'"""
    return inr(n) + " CRORE"


assert grp(323363) == "3,23,363" and grp(90836) == "90,836" and grp(4467) == "4,467" and grp(135217) == "1,35,217"
assert grp(1285549) == "12,85,549" and inr(3000) == "₹3,000" and cr(649) == "₹649 CRORE"

# ------------------------------------------------------------------ dated labels (source lines on screen; short forms)
NOMINAL_ALL = "ALL ₹ FIGURES NOMINAL"
COMPUTED = "COMPUTED"
RECREATION = "RECREATION · ONLY THE PUBLISHED WORDS"
ILLUSTRATION = "ILLUSTRATION"
NOT_ADVICE = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
PAST_RESULTS = "PAST RESULTS DO NOT PREDICT FUTURE RETURNS"
DISCLAIMER = NOT_ADVICE
SRC_JC1 = "RBI JANAKIRAMAN COMMITTEE · FIRST REPORT · 31 MAY 1992"
SRC_JC2 = "RBI JANAKIRAMAN COMMITTEE · SECOND REPORT · JUL 1992"
SRC_JC6 = "RBI JANAKIRAMAN COMMITTEE · FINAL REPORT · 29 APR 1993"
SRC_JC = "RBI JANAKIRAMAN COMMITTEE · 1992–93"
SRC_IIMA = "IIM AHMEDABAD WORKING PAPER · 1 SEP 1992"
SRC_HBS05 = "MONTHLY AVERAGES · RBI HANDBOOK OF STATISTICS 2005"
SRC_HBS04 = "BSE MARKET VALUE, END-MARCH · RBI HANDBOOK 2004"
SRC_REPO99 = "RBI SUMMARY OF REPO INSTRUCTIONS · 6 AUG 1999"
SRC_SC03 = "SUPREME COURT OF INDIA · 14 JAN 2003"
SRC_SEBI = "SEBI ACT, 1992 (NO. 15) · SEBI.GOV.IN"
SRC_ISMR = "NSE · INDIAN SECURITIES MARKET REVIEW 2000"
TOI_CARD = "A TIMES OF INDIA REPORT · 23 APR 1992"             # the brief's dated plain card (no headline, no masthead)

# ------------------------------------------------------------------ the unit: ONE BUCKET = ₹100 CRORE (money as water)
UNIT_RS_CRORE = 100
UNIT_S = "ONE BUCKET = ₹100 CRORE"


def buckets(crore):
    """amount in buckets of ₹100 crore (fractions drawn as a part-filled bucket)"""
    return crore / UNIT_RS_CRORE


assert buckets(GSEC_MARKET_PER_DAY_CRORE[0]) == 30 and buckets(GSEC_MARKET_PER_DAY_CRORE[1]) == 40
assert buckets(STOCK_MARKET_PER_DAY_CRORE[0]) == 0.5 and buckets(STOCK_MARKET_PER_DAY_CRORE[1]) == 2
assert round(buckets(exposure), 2) == 35.43 and round(buckets(mcap[1992])) == 3_234          # (for stages 3-4: ≈ 1%)
assert round(buckets(SBI_SHORTFALL_CRORE), 2) == 6.49 and round(buckets(NHB_FUNDED_CRORE), 2) == 4.90

# ------------------------------------------------------------------ 1A: THE HOOK (frame 0): the Sensex line, true scale
CLOSE_A_S, CLOSE_B_S = grp(start), grp(peak)                     # "956", "4,467" (closes, the committee's)
assert (CLOSE_A_S, CLOSE_B_S) == ("956", "4,467")
CLOSE_A_D, CLOSE_B_D = "CLOSE · 25 JAN 1991", "CLOSE · 22 APR 1992"
RISE_S = f"× {rise_mult:.2f}"                                    # "× 4.67" (the voice: "almost five times higher")
assert RISE_S == "× 4.67" and 4.5 < rise_mult < 5
DAYS_S = f"IN {rise_days} DAYS"                                  # "IN 453 DAYS" (the voice: "in about fifteen months")
assert DAYS_S == "IN 453 DAYS" and round(rise_months) == 15
HOOK_Q = "WHERE DID THE MONEY COME FROM?"
HOOK_KICK = "THE SENSEX, 1991–93"
LINE_NOTE = "LINE: MONTHLY AVERAGES (RBI) · TAGS: DAILY CLOSES (RBI COMMITTEE)"
MCAP_FALL_S = f"−{round(mcap_fall * 100)}%"                      # "−42%" (the voice: "about forty-two percent")
assert MCAP_FALL_S == "−42%"
MCAP_FALL_SUB = "BSE MARKET VALUE · END-MAR 1992 TO END-MAR 1993"
TOI_SUB = "A SHORTFALL AT SBI"                                    # rule 5: not the spoken "a shortfall in government securities"
# the tube's points: RBI monthly averages, in calendar order (only the months the file gives; the line joins them)
_MON = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}


def month_index(key):
    """'Apr 1992' -> months since Jan 1991 (Jan 1991 = 0)"""
    m, y = key.split()
    return (int(y) - 1991) * 12 + _MON[m] - 1


TUBE_PTS = [(month_index(k), v) for k, v in SENSEX_MONTHLY_AVG.items() if month_index(k) <= month_index("Jul 1993")]
TUBE_PEAK_I = month_index("Apr 1992")                            # 15
TUBE_MAR93_I = month_index("Mar 1993")                           # 26
TUBE_END_I = month_index("Jul 1993")                             # 30
assert TUBE_PTS[0] == (0, 996.45) and TUBE_PTS[-1] == (30, 2_190.34) and (15, 4_131.01) in TUBE_PTS
assert [p[0] for p in TUBE_PTS] == sorted(p[0] for p in TUBE_PTS)

# ------------------------------------------------------------------ 1B: three open questions (capped pipes)
LOOP_A = ("A · THE OTHER MARKET", "DAILY: 15–80× SHARE TRADING", "ANSWERED AT STOP 1D")
LOOP_B = ("B · WHICH DOCUMENT?", "THE COMMITTEE'S OWN PHRASE", "ANSWERED AT STOP II")
LOOP_C = ("C · SEBI'S LEGAL POWERS", "IN FORCE FROM 30 JAN 1992", "SO WHAT FIXED IT? · STOP VI")
assert gsec_vs_stock_volume == (15.0, 80.0) and sebi_act_before_report_days == 19

# ------------------------------------------------------------------ 1C: a bank's tank (1991): where deposits had to sit
SLR_S, CRR_S, LOW_S = f"{SLR_PCT}%", f"{CRR_INCREMENTAL_PCT:.0f}%", f"{LOW_OR_NO_INTEREST_PCT}%"
assert (SLR_S, CRR_S, LOW_S) == ("38.5%", "25%", "63.5%")
SLR_LAB, CRR_LAB = ("GOVERNMENT SECURITIES", "OF ALL DEPOSITS"), ("CASH AT THE RBI", "OF NEW DEPOSITS")
SLR_CODE, CRR_CODE = "SLR", "CRR"
LOW_LAB = "LITTLE OR NO RETURN · THE COMMITTEE'S SUM"
REST_LAB = "THE REST"
TANK_HEAD = "A BANK'S DEPOSITS · 1991"
PSU_S = cr(PSU_BONDS_1986_92_CRORE)                              # "₹20,700 CRORE"
assert PSU_S == "₹20,700 CRORE"
PSU_SUB = ("PSU BONDS ISSUED", "APR 1986 – MAR 1992")
WANT_S = "WANTED: A HIGHER RETURN"

# ------------------------------------------------------------------ 1D: two markets, one scale (width = ₹ a day)
GSEC_HEAD, STOCK_HEAD = "GOVERNMENT SECURITIES", "SHARES"
GSEC_DAY_S = f"₹{grp(GSEC_MARKET_PER_DAY_CRORE[0])}–{grp(GSEC_MARKET_PER_DAY_CRORE[1])} CRORE / DAY"   # ₹3,000–4,000
STOCK_DAY_S = f"₹{STOCK_MARKET_PER_DAY_CRORE[0]}–{STOCK_MARKET_PER_DAY_CRORE[1]} CRORE / DAY"          # ₹50–200
assert GSEC_DAY_S == "₹3,000–4,000 CRORE / DAY" and STOCK_DAY_S == "₹50–200 CRORE / DAY"
GSEC_BROKERS_S, STOCK_BROKERS_S = "≈ 12 RBI-APPROVED BROKERS", "≈ 500 BSE BROKERS"
COST_A_S = f"{COST_FORMAL_PCT[0]}–{COST_FORMAL_PCT[1]}%"          # "18–20%"
COST_B_S = f"{COST_BADLA_PCT[0]}–{COST_BADLA_PCT[1]}%"            # "35–40%"
assert (COST_A_S, COST_B_S) == ("18–20%", "35–40%")
COST_A_LAB, COST_B_LAB = "MONEY · A YEAR", "BADLA"
DOUBLE_S = "≈ 2×"                                                # 1.75× to 2.2× (the voice: "about double")
assert 1.7 < badla_vs_formal[0] < 2 < badla_vs_formal[1] < 2.3
BADLA_RANGE_S = f"THE COMMITTEE'S RANGE, JAN 1991 – APR 1992: {BADLA_RANGE_PCT[0]}–{BADLA_RANGE_PCT[1]}%"
WIDTH_NOTE = "WIDTH = MONEY TRADED A DAY · ONE SCALE"

# ------------------------------------------------------------------ 1E: the ready forward, a pawnbroker's loan
RF_HEAD = "READY FORWARD (REPO)"
RF_BOX = "GOVT SECURITIES"
RF_DAYS = 14                                                     # "normally a fortnight" (JC-1 annexure)
RF_DAYS_S = "≈ 14 DAYS, THEN BOUGHT BACK"
RF_PRICE_S = "AT A FIXED, AGREED PRICE"
RF_NOTE = "A PAWNBROKER'S LOAN · " + SRC_IIMA

# ------------------------------------------------------------------ 1F: the stage was set (the committee's sentence)
assert STAGE_SET.startswith("Thus the stage was set for an era of irregular dealings")
NEXT_II = "NEXT: II · THE PAPER"

# ------------------------------------------------------------------ the voice's figures for chapters 2-6 (asserted now)
FOURTEEN_MONTHS = TXN_DAYS / 30.44                               # "In about fourteen months" (cut from the voice; kept)
assert 13.5 < FOURTEEN_MONTHS < 14.0
FAKE_BR_S = "A LITTLE MORE THAN HALF"                            # IIMA's words (line 35)
MCB_S, MCB_BR_S = "< ₹10 CRORE", cr(round(MCB_BR_HELD_BY_ONE_BANK_CRORE))   # "₹576 CRORE"
assert MCB_BR_S == "₹576 CRORE" and mcb_br_vs_assets > 57
FOREIGN_DEP_S, FOREIGN_DEALS_S = "3%", f"{FOUR_FOREIGN_BANKS['share_of_deals'] * 100:.0f}%"   # "68%" ("about two-thirds")
assert FOREIGN_DEALS_S == "68%" and abs(FOUR_FOREIGN_BANKS["share_of_deals"] - 2 / 3) < 0.015
MCAP91_S, MCAP92_S = cr(mcap[1991]), cr(mcap[1992])              # ₹90,836 / ₹3,23,363 CRORE (lines 45, 49)
assert (MCAP91_S, MCAP92_S) == ("₹90,836 CRORE", "₹3,23,363 CRORE") and 3.5 <= mcap_rise < 3.6
AVG_JAN92_S, AVG_MAR92_S, AVG_APR92_S = grp(mavg["Jan 1992"]), grp(mavg["Mar 1992"]), grp(mavg["Apr 1992"])
assert (AVG_JAN92_S, AVG_MAR92_S, AVG_APR92_S) == ("2,074", "3,487", "4,131") and mavg["Jan 1992"] > 2000
TRACED_S = "OVER " + cr(FUNDS_TRACED["shares_units_crore"])     # "OVER ₹433 CRORE" (line 52)
SBI_X_S = f"≈ {sbi_volume_mult:.1f}×"                            # "≈ 8.7×" ("nearly ninefold", line 53)
assert SBI_X_S == "≈ 8.7×" and 8.5 < sbi_volume_mult < 9
ONE_BROKER_S = f"{sbi_one_broker_share * 100:.1f}%"              # "35.6%" ("more than a third", line 54)
assert ONE_BROKER_S == "35.6%" and sbi_one_broker_share > 1 / 3
SHORT_S = cr(SBI_SHORTFALL_CRORE)                                # "₹649 CRORE" (line 59)
REPAID_S = f"₹{sbi_repaid:.2f} CRORE"                            # "₹622.72 CRORE" (line 60: "about ₹623 crore")
assert REPAID_S == "₹622.72 CRORE" and round(sbi_repaid) == 623
NHB_S = f"₹{NHB_FUNDED_CRORE:.2f} CRORE"                         # "₹489.75 CRORE" (line 61: "nearly ₹490 crore")
assert NHB_S == "₹489.75 CRORE" and 489 < NHB_FUNDED_CRORE < 490
REPAY_DAYS = (date(1992, 4, 24) - date(1992, 4, 13)).days + 1    # 12 days ("within two weeks")
assert REPAY_DAYS == 12
FALL_AVG_S = f"−{round(mavg_fall * 100)}%"                       # "−47%" (line 67), Apr 1992 avg -> Jul 1993 avg
assert FALL_AVG_S == "−47%" and month_index("Jul 1993") - month_index("Apr 1992") == 15   # "the next fifteen months"
EXPO_OVER_S = "OVER ₹3,500 CRORE"                                # line 68
EXPO_PCT_S = f"≈ {exposure_share_mcap * 100:.0f}%"               # "≈ 1%" of BSE market value, end-Mar 1992
assert EXPO_PCT_S == "≈ 1%"
EXPO_S = f"₹{grp(int(exposure))}.{round((exposure % 1) * 100):02d} CRORE"   # "₹3,542.79 CRORE" (line 74)
assert EXPO_S == "₹3,542.79 CRORE"
EXPO_USD_S = f"≈ ${exposure_usd / B:.1f} BILLION"                # "≈ $1.2 BILLION" (line 77) at ₹28.56 / $ (Jul 1992)
assert EXPO_USD_S == "≈ $1.2 BILLION"
SRC_FRED92 = "AT ₹28.56 PER $ · JUL 1992 AVERAGE · FRED · COMPUTED · DUAL-RATE YEAR"
GROSS_S = f"₹{grp(int(gross))}.{round((gross % 1) * 100):02d} CRORE"       # "₹4,024.45 CRORE" (screen only, ch5)
assert GROSS_S == "₹4,024.45 CRORE"
CBI_CASES_S = str(CBI_SPECIAL_COURT_CASES)                       # "32" (line 79)
MARUTI_S = f"≈ ₹{MARUTI_TOTAL_RS / CRORE:.0f} CRORE"             # "≈ ₹39 CRORE" (line 84)
assert MARUTI_S == "≈ ₹39 CRORE"
COURT_ROWS = ("SEP 1999 · SPECIAL COURT: CONVICTED (MARUTI UDYOG FUNDS)", "31 DEC 2001 · DIED, APPEAL PENDING",
              "14 JAN 2003 · SUPREME COURT, 2–1: CONVICTION CONFIRMED")
SC_SPLIT_S = f"{SC_BENCH_SPLIT[0]}–{SC_BENCH_SPLIT[1]}"
assert SC_SPLIT_S == "2–1"
SEBI_DAYS_S = f"{sebi_act_before_report_days} DAYS BEFORE"       # line 89
RF_BAN_DAYS_S = f"{days_report_to_rf_ban} DAYS AFTER"            # line 91 ("within two months")
assert days_report_to_rf_ban <= 61
CHANGES_AFTER = (("NOV 1994", "NSE SCREEN TRADING"), ("JUL 1995", "RBI DELIVERY VERSUS PAYMENT"),
                 ("1996", "CLEARING CORPORATION · DEPOSITORIES · DEMAT"), ("2 JUL 2001", "NO NEW CARRY-FORWARD POSITIONS"))
LESSONS = ("ASK WHERE THE MONEY COMES FROM", "PAPER IS ONLY AS GOOD AS WHAT STANDS BEHIND IT",
           "CHECK WHAT IS HELD IN YOUR NAME (CAS)")        # drafts: stage 4 re-words any that repeat 3+ spoken words
LIMITS = ("HINDSIGHT MAKES IT LOOK OBVIOUS", "REFORMS REDUCE RISK; THEY DO NOT REMOVE IT", PAST_RESULTS)

# ------------------------------------------------------------------ the chapter plates (J) and the payoffs (U)
CHAPTERS = {
    1: ("I", "TWO MARKETS", "1991–92 · WHERE THE MONEY SAT"),
    2: ("II", "THE PAPER", "THE BANK RECEIPT"),
    3: ("III", "THE BOOM", "1991 – APR 1992"),
    4: ("IV", "THE BREAK", "APR 1992 – 1993"),
    5: ("V", "WHAT WAS FOUND", "REPORTS AND COURTS, 1992–2003"),
    6: ("VI", "WHAT CHANGED", "AND WHAT TO TAKE FROM IT"),
}
PAYOFF = {          # drafts: a later stage may replace one in its own block as PAYOFF_OVERRIDE = {n: (...)} (scene.py reads it)
    1: ("STOP I · TWO MARKETS", "BANK MONEY 18–20% · BADLA 35–40%", "THE STAGE WAS SET"),
    2: ("STOP II · THE PAPER", "RECEIPTS FOR SECURITIES NOBODY HELD", "A KIND OF PAPER MONEY"),
    3: ("STOP III · THE BOOM", "MARKET VALUE ₹90,836 TO ₹3,23,363 CRORE", "× 3.56 IN A YEAR"),
    4: ("STOP IV · THE BREAK", "₹649 CRORE SHORT · THE MUSIC STOPPED", "−47% IN FIFTEEN MONTHS"),
    5: ("STOP V · WHAT WAS FOUND", "PROBLEM EXPOSURE ₹3,542.79 CRORE · JUL 1992", "PUNISHMENT CAME SLOWLY"),
    6: ("STOP VI · WHAT CHANGED", "SECURITIES AND MONEY MOVE TOGETHER", "ASK WHERE THE MONEY COMES FROM"),
}
LEGEND = ("1992 SCAM EXPLAINED", UNIT_S + " · " + NOMINAL_ALL, "SOURCES: RBI COMMITTEE 1992–93 · IIM AHMEDABAD 1992 · RBI · SEBI · NSE",
          NOT_ADVICE)


# =====================================================================================================================
# ============ THE STAGE-2 BLOCK (29 Dec 2026): chapters II-III (lines 28-55); every new on-screen figure, asserted ======
# ============ (the MODEL BLOCK and stage 1's FILM BLOCK above are untouched; stages 3-4 add theirs below this one) =====
# =====================================================================================================================
import math as _math                                             # (stage 2)
_DOC1 = " ".join(__doc__.split())                                # the research docstring, whitespace-normalised

# ---------------------------------------------------------------- 2A: the loan changes shape (IIMA's three steps)
assert len(METAMORPHOSIS_STEPS) == 3                             # "three steps" (line 29)
S2_STEPS = ("VIA A BROKER", "CHEQUE TO THE BROKER", "NO SECURITY DELIVERED")   # rule 5: not the voice's words
S2_STEP_HEAD = "A READY FORWARD, RE-ROUTED"
S2_CHEQUE_PAY = "PAY: BANK A"                                    # an ILLUSTRATION (no bank, no amount, no signature)
# ---------------------------------------------------------------- 2B: the bank receipt (BR)
assert BR_IOU.endswith("(I owe you securities!)")
S2_IOU_Q = "“I OWE YOU SECURITIES!”"                             # IIMA's own words (BR_IOU), attributed on the tag
S2_IOU_SUB = ("THE BR, IN IIM AHMEDABAD'S WORDS", SRC_IIMA)
assert "a little more than half" in FAKE_BR_SHARE_WORDS
S2_HALF_S = "> ½"                                                # IIMA's "a little more than half": no number
S2_HALF_LAB = ("FAKE RECEIPTS: NOTHING BEHIND THEM", "IIM AHMEDABAD'S ESTIMATE · 1 SEP 1992")
S2_TOTAL_LAB = "THE TOTAL AMOUNT"                               # IIMA: "a little more than half of the total amount" 
S2_BR_SLIPS, S2_BR_EMPTY = 16, 9                                 # a picture of "a little more than half": 9 of 16 slips
assert 0.5 < S2_BR_EMPTY / S2_BR_SLIPS < 0.6
# ---------------------------------------------------------------- 2C: "a kind of paper money", the stage army
assert "a kind of paper money" in PAPER_MONEY and "stage army of soldiers" in PAPER_MONEY
S2_B_TAG = ("OPEN QUESTION B · ANSWERED", "THE BANK RECEIPT")
# ---------------------------------------------------------------- 2D: one small bank's paper, one scale (ONE BUCKET = ₹100 CRORE)
S2_MCB_B = buckets(MCB_ASSETS_BELOW_CRORE)                       # 0.1 bucket: the co-op bank's whole balance sheet (under)
S2_MCB_BR_B = buckets(MCB_BR_HELD_BY_ONE_BANK_CRORE)              # 5.759 buckets
assert S2_MCB_B == 0.1 and round(S2_MCB_BR_B, 2) == 5.76
S2_MCB_X_S = f"> {int(mcb_br_vs_assets)}×"                       # "> 57×" (575.90 / 10 = 57.59, assets UNDER ₹10 crore)
assert S2_MCB_X_S == "> 57×" and mcb_br_vs_assets > 57
S2_MCB_EXACT_S = f"₹{MCB_BR_HELD_BY_ONE_BANK_CRORE:.2f} CRORE"   # "₹575.90 CRORE" (the second report's figure)
assert S2_MCB_EXACT_S == "₹575.90 CRORE" and MCB_BR_S == "₹576 CRORE"
S2_MCB_SRC = "RBI COMMITTEE · ASSETS: 31 MAY 1992 · ₹575.90 CRORE: JUL 1992"
# ---------------------------------------------------------------- 2E: four foreign banks (the report's aggregate), 100-square grids
S2_DEP_CELLS = round(FOUR_FOREIGN_BANKS["deposit_share_1990_91"] * 100)       # 3
S2_DEAL_CELLS = round(FOUR_FOREIGN_BANKS["share_of_deals"] * 100)            # 68
assert (S2_DEP_CELLS, S2_DEAL_CELLS) == (3, 68)
S2_DEP_S, S2_DEAL_S = "≈ " + FOREIGN_DEP_S, "≈ " + FOREIGN_DEALS_S             # "≈ 3%", "≈ 68%" (the voice: "about")
S2_DEALS_NOTE = "67.68% OF THE DEALS EXAMINED · 1 APR 1991 – 23 MAY 1992"      # (JC-2: "such transactions", incomplete data)
assert f"{FOUR_FOREIGN_BANKS['share_of_deals'] * 100:.2f}" == "67.68"
NEXT_III = "NEXT: III · THE BOOM"
# ---------------------------------------------------------------- 3A / 3C: BSE market value as bucket fields (one scale)
S3_MCAP91_B, S3_MCAP92_B = buckets(mcap[1991]), buckets(mcap[1992])          # 908.36, 3,233.63
S3_MCAP91_B_S = f"≈ {grp(S3_MCAP91_B)} BUCKETS"                  # "≈ 908 BUCKETS"
S3_MCAP92_B_S = f"≈ {grp(S3_MCAP92_B)} BUCKETS"                  # "≈ 3,234 BUCKETS"
assert (S3_MCAP91_B_S, S3_MCAP92_B_S) == ("≈ 908 BUCKETS", "≈ 3,234 BUCKETS")
S3_MCAP_X_S = f"× {mcap_rise:.2f}"                               # "× 3.56" (the voice: "about three and a half times")
assert S3_MCAP_X_S == "× 3.56" and 3.5 <= mcap_rise < 3.6
S3_FIELD_COLS = 42                                               # 3C's fields: 42 columns, one scale (3,234 = 42 x 77)
assert _math.ceil(S3_MCAP92_B / S3_FIELD_COLS) == 77 and _math.ceil(S3_MCAP91_B / S3_FIELD_COLS) == 22
# ---------------------------------------------------------------- 3B: 1A's tube again (RBI monthly averages), tags on their words
S3_MAR91_I, S3_JAN92_I, S3_MAR92_I = month_index("Mar 1991"), month_index("Jan 1992"), month_index("Mar 1992")
assert (S3_MAR91_I, S3_JAN92_I, S3_MAR92_I, TUBE_PEAK_I) == (2, 12, 14, 15)
S3_AVG_TAGS = ((S3_JAN92_I, mavg["Jan 1992"], AVG_JAN92_S, "JAN 1992 · MONTHLY AVG"),
               (S3_MAR92_I, mavg["Mar 1992"], AVG_MAR92_S, "MAR 1992 · MONTHLY AVG"),
               (TUBE_PEAK_I, mavg["Apr 1992"], AVG_APR92_S, "APR 1992 · MONTHLY AVG"))
assert all((i, v) in TUBE_PTS for (i, v, _s, _d) in S3_AVG_TAGS)
# ---------------------------------------------------------------- 3D: what the committee traced (brokers' accounts at six banks)
S3_TRACED_B = buckets(FUNDS_TRACED["shares_units_crore"])        # 4.33 buckets ("over")
assert S3_TRACED_B == 4.33 and TRACED_S == "OVER ₹433 CRORE"
S3_TRACED_S = "> " + cr(FUNDS_TRACED["shares_units_crore"])     # "> ₹433 CRORE" (rule 5: the voice says "over ₹433 crore")
assert S3_TRACED_S == "> ₹433 CRORE"
S3_TRACED_WORDS = "over Rs.433 crores has been used for the purchase of shares, debentures, Units of Mutual Funds"   # [JC-6]
assert S3_TRACED_WORDS in _DOC1                                  # verbatim in the research docstring (an EXCERPT on screen)
S3_ACCOUNTS = 6                                                  # "analysis of brokers' accounts at six banks only"
assert "six banks" in FUNDS_TRACED["note"]
# ---------------------------------------------------------------- 3E: SBI's monthly deals (JC-1, "about") and one broker's share (JC-6)
S3_SBI_APR91_S = "≈ " + cr(SBI_VOLUME_CRORE["Apr 1991"])          # "≈ ₹1,000 CRORE"
S3_SBI_MAR92_S = "≈ " + cr(SBI_VOLUME_CRORE["Mar 1992"])          # "≈ ₹8,700 CRORE"
assert (S3_SBI_APR91_S, S3_SBI_MAR92_S) == ("≈ ₹1,000 CRORE", "≈ ₹8,700 CRORE")
S3_SBI_PART_S = f"₹{grp(SBI_VIA_ONE_BROKER_CRORE)} OF ₹{grp(SBI_GSEC_FY92_CRORE)} CRORE"   # "₹17,300 OF ₹48,562 CRORE"
assert S3_SBI_PART_S == "₹17,300 OF ₹48,562 CRORE" and ONE_BROKER_S == "35.6%"
# ---------------------------------------------------------------- 3F: the RBI's question (2 Apr 1992, JC-1)
S3_ASK_D = "2 APR 1992"
assert any(d == date(1992, 4, 2) and "investment statement" in e for (d, e, _s) in TIMELINE)
NEXT_IV = "NEXT: IV · THE BREAK"


# =====================================================================================================================
# ============ THE STAGE-3 BLOCK (30 Dec 2026): chapters IV-V (lines 56-87); every new on-screen string, asserted =======
# ============ (the MODEL BLOCK, stage 1's FILM BLOCK and the STAGE-2 BLOCK above are untouched; stage 4 adds below) ====
# =====================================================================================================================
def _f2(v):
    """₹ with Indian grouping and two decimals: _f2(1967.84) -> '₹1,967.84'"""
    return f"₹{grp(int(v))}.{round((v % 1) * 100):02d}"


assert _f2(1_967.84) == "₹1,967.84" and _f2(104.83) == "₹104.83" and _f2(exposure) + " CRORE" == EXPO_S
# ---------------------------------------------------------------- 4A: the RBI's question (JC-1, 31 May 1992)
S4_HEAD_A = "SBI'S BOOKS · APRIL 1992"
S4_ENQ_S = "RBI ENQUIRIES SINCE JAN 1992"                       # [JC-1] "since January 1992" (rule 5: not the voice's words)
assert "since January 1992" in _DOC1
S4_ASK_S = S3_ASK_D + " · THE REQUEST TO SBI"                    # "2 APR 1992 · THE REQUEST TO SBI"
S4_ONLY_S = "ONLY JANUARY'S STATEMENT"
assert "could give only January 1992" in _DOC1
S4_MONTHS = ("JAN 1992", "FEB 1992", "MAR 1992")                  # a picture: statement slots; only January's is given
S4_MONTH_STRIP = ("JAN", "FEB", "MAR", "APR")                     # 4A's painted month strip (1992)
S4_SRC_A = SRC_JC1.replace("RBI JANAKIRAMAN COMMITTEE", "RBI COMMITTEE")   # "RBI COMMITTEE · FIRST REPORT · 31 MAY 1992"
# ---------------------------------------------------------------- 4B: SBI's hole, the money paid back, NHB's cheques (JC-6)
S4_SHORT_B = buckets(SBI_SHORTFALL_CRORE)                         # 6.49 buckets (dashed: the hole)
S4_REPAID_B = buckets(sbi_repaid)                                 # 6.2272 buckets poured back
S4_NHB_B = buckets(NHB_FUNDED_CRORE)                              # 4.8975 buckets traced to NHB
assert (round(S4_SHORT_B, 2), round(S4_REPAID_B, 2), round(S4_NHB_B, 2)) == (6.49, 6.23, 4.90)
assert S4_NHB_B < S4_REPAID_B < S4_SHORT_B
S4_SHORT_S = SHORT_S + " SHORT"                                   # "₹649 CRORE SHORT"
S4_REPAID_S = f"≈ ₹{round(sbi_repaid)} CRORE PAID BACK"           # "≈ ₹623 CRORE PAID BACK" (the voice: "about ₹623 crore")
S4_REPAID_SUB = REPAID_S + " · 13–24 APR 1992"                    # "₹622.72 CRORE · 13–24 APR 1992"
assert S4_REPAID_S == "≈ ₹623 CRORE PAID BACK" and "13-24 April 1992" in _DOC1 and REPAY_DAYS == 12
S4_NHB_S = NHB_S                                                  # "₹489.75 CRORE"
S4_CHEQUES = 7
assert "seven cheques drawn by the NHB" in _DOC1
S4_NHB_SUB = "TRACED TO SEVEN NHB CHEQUES"                        # rule 5: not "seven cheques drawn by"
S4_NHB_SRC = "THE COMMITTEE'S FINDING · 29 APR 1993"
S4_HEAD_B = "SBI'S HOLE · APRIL 1992"
# ---------------------------------------------------------------- 4C: musical chairs (the committee's image, JC-6)
assert MUSICAL_CHAIRS.startswith("like a game of musical chairs") and MUSICAL_CHAIRS.endswith("when the music stopped.")
S4_CHAIRS_QUOTE = "“... " + MUSICAL_CHAIRS + "”"                  # on a RECREATION page (an excerpt)
S4_CHAIRS_TAG = "MUSICAL CHAIRS · THE COMMITTEE'S IMAGE"
S4_CHAIRS_NOTE = "EACH TANK = A BANK · NO REAL BANK"
S4_CAUGHT_S = "CAUGHT HERE"
# ---------------------------------------------------------------- 4D: the report (23 Apr 1992), the committee a week later (JC-1)
S4_DAYS = tuple(range(23, 31))                                    # 23 .. 30 APR 1992
assert days_report_to_committee == 7 and S4_DAYS[-1] - S4_DAYS[0] == days_report_to_committee
S4_WEEK_S = f"{days_report_to_committee} DAYS"                   # "7 DAYS"
S4_COMMITTEE_S = ("RBI COMMITTEE SET UP", "30 APR 1992", "THE JANAKIRAMAN COMMITTEE")
assert any(d == date(1992, 4, 30) and "Janakiraman Committee" in e for (d, e, _s) in TIMELINE)
S4_TOI = (TOI_CARD.split(" · ")[0], TOI_CARD.split(" · ")[1], TOI_SUB)   # the same plain dated card as 1A
# ---------------------------------------------------------------- 4E: the fall, honestly (RBI monthly averages, Apr 1992 -> Jul 1993)
S4_FALL_S = "≈ " + FALL_AVG_S                                     # "≈ −47%"
S4_FALL_SUB = ("SENSEX MONTHLY AVERAGE", "APR 1992 TO JUL 1993 · RBI")
S4_AVG_JUL93_S = grp(mavg["Jul 1993"])                            # "2,190"
assert S4_FALL_S == "≈ −47%" and S4_AVG_JUL93_S == "2,190" and low_month == "Jul 1993"
S4_AVG_TAGS = ((TUBE_PEAK_I, mavg["Apr 1992"], AVG_APR92_S, "APR 1992 · MONTHLY AVG"),
               (TUBE_END_I, mavg["Jul 1993"], S4_AVG_JUL93_S, "JUL 1993 · MONTHLY AVG"))
assert all((i, v) in TUBE_PTS for (i, v, _s, _d) in S4_AVG_TAGS)
# ---------------------------------------------------------------- 4F: the honest scale (≈ 1%), IIMA's view attributed, line 71
S4_EXPO_B = buckets(exposure)                                     # 35.43 buckets, beside ≈ 3,234 (one scale)
S4_EXPO_B_S = f"≈ {round(S4_EXPO_B)} BUCKETS"                    # "≈ 35 BUCKETS"
S4_EXPO_GT_S = "> " + inr(3_500) + " CRORE"                       # "> ₹3,500 CRORE" (the voice: "over ₹3,500 crore")
assert S4_EXPO_B_S == "≈ 35 BUCKETS" and exposure > 3_500 and S4_EXPO_GT_S == "> ₹3,500 CRORE"
S4_PCT_NOTE = f"{_f2(exposure)} ÷ {inr(mcap[1992])} CRORE · {COMPUTED}"   # "₹3,542.79 ÷ ₹3,23,363 CRORE · COMPUTED"
assert EXPO_PCT_S == "≈ 1%" and 0.5 <= exposure_share_mcap * 100 < 1.5
S4_EXPO_LAB = ("PROBLEM EXPOSURE", "RBI COMMITTEE · JUL 1992")
S4_MCAP_LAB = ("BSE MARKET VALUE", "END-MAR 1992 · " + S3_MCAP92_B_S)
S4_PCT_LAB = "OF BSE MARKET VALUE, END-MAR 1992"
S4_IIMA_TAG = ("THEIR VIEW", "IIM AHMEDABAD WORKING PAPER", "1 SEP 1992")
S4_TAINTED_S = "“TAINTED” SHARES"                                 # IIMA's word, in quotes
assert '"tainted"' in _DOC1 and any(d == date(1992, 6, 6) for (d, _e, _s) in TIMELINE)
S4_TAINTED_SUB = ("PANIC, IN THEIR VIEW", "ORDINANCE OF 6 JUN 1992")   # the Special Court ordinance (the Act's deemed date)
S4_KIND_S = "ORDINARY INVESTORS: NOT AT FAULT"                    # line 71, plainly (rule 5: not "investors who lost")
NEXT_V = "NEXT: V · " + CHAPTERS[5][1]                            # "NEXT: V · WHAT WAS FOUND"
# ---------------------------------------------------------------- 5A: the first report's sentence (31 May 1992)
S5_DIV_QUOTE = "“" + DIVERSION + " ...”"                          # DIVERSION verbatim; an excerpt on a RECREATION page
S5_DIV_FOOT = "RECREATION · EXCERPT · FIRST REPORT · 31 MAY 1992"
S5_DIV_LABS = ("BANK MONEY", "BROKERS' ACCOUNTS")
# ---------------------------------------------------------------- 5B: problem exposure, Jul 1992 (JC-2): its three parts; what it is not
S5_PARTS = ((_f2(JC2_PARTS[0]), "NO SECURITIES, SGL FORMS OR BRs HELD"),
            (_f2(JC2_PARTS[1]), "AGAINST PAPER OF TWO SMALL BANKS"),
            (_f2(JC2_PARTS[2]), "A SHORTFALL AT ONE BANK SUBSIDIARY"))
assert [p[0] for p in S5_PARTS] == ["₹1,967.84", "₹1,470.12", "₹104.83"] and abs(sum(JC2_PARTS) - exposure) < 0.005
S5_EXPO_LAB = ("PROBLEM EXPOSURE · JUL 1992", "RBI COMMITTEE · SECOND REPORT")
S5_GROSS_NOTE = "GROSS, FINAL REPORT · 29 APR 1993: " + GROSS_S  # "... ₹4,024.45 CRORE" (screen only)
S5_EXPO_B = S4_EXPO_B                                             # the same 35.43 buckets as 4F
S5_BAY = "THE BANKS"
S5_OUT_S, S5_BACK_S = "PAID OUT", "IN RETURN: EMPTY"
S5_NOT_HEAD = "IT IS NOT"
S5_NOT = ("A PROFIT", "THE FALL IN PRICES")                       # rule 5: line 76 says "anyone's profit", "the drop in share prices"
assert "NOT the profit of anyone, NOT the fall in share prices" in AMOUNT_MEANS
S5_USD_S = EXPO_USD_S                                             # "≈ $1.2 BILLION"
S5_USD_SUB = ("AT ₹28.56 PER $ · JUL 1992 AVERAGE", "FRED · COMPUTED · DUAL-RATE YEAR")
assert f"{INR_PER_USD['Jul 1992']:.2f}" == "28.56" and SRC_FRED92.startswith(S5_USD_SUB[0].split(" · ")[0])
# ---------------------------------------------------------------- 5C: the Special Court Act (18 Aug 1992) and 32 CBI cases
S5_ACT_HEAD = "SPECIAL COURT ACT, 1992 (ACT 27)"
S5_ACT_D = "DATED 18 AUG 1992"
S5_ACT_FORCE = "IN FORCE FROM 6 JUN 1992"
S5_WINDOW = "OFFENCES COVERED: 1 APR 1991 – 6 JUN 1992"
assert any(d == date(1992, 8, 18) and "Act 27" in e for (d, e, _s) in TIMELINE)
assert "after the 1st day of April, 1991 and on and before the 6th June, 1992" in _DOC1
S5_WIN_M = (month_index("Apr 1991"), month_index("Jun 1992") + 5 / 30, month_index("Aug 1992") + 17 / 31)   # 3, 17.17, 19.55
S5_CASES = CBI_SPECIAL_COURT_CASES                                # 32
S5_CASES_LAB = "CBI CASES UNDER THE ACT"
S5_CASES_SRC = "SOURCE: " + SRC_SC03                              # "one of the 32 cases filed by the CBI"
assert S5_CASES == 32 and "one of the 32 cases filed by the Central Bureau of Investigation" in _DOC1
# ---------------------------------------------------------------- 5D: why nobody caught it (JC-6, 29 Apr 1993), the committee's words
S5_HEAD_D = "THE FINAL REPORT · 29 APR 1993"
S5_LEDGER_HEAD = "THE LEDGER · RBI PUBLIC DEBT OFFICE"         # rule 5: not "the RBI's ledger"
S5_MANUAL = "“MANUALLY MAINTAINED” · THE COMMITTEE'S WORDS"
assert 'PDO records "manually maintained"' in _DOC1
S5_PARKING_WORDS = ("a motorist's compliance with parking regulations. It was easier to park in a 'no parking' zone and "
                    "pay the fine than to have the inconvenience of searching for a parking space.")
assert S5_PARKING_WORDS in _DOC1
S5_NOPARK = "NO PARKING"
S5_IMAGE_LAB = "THE COMMITTEE'S IMAGE · 29 APR 1993"
S5_FINE = "FINE"
S5_INKLING = "“NO INKLING”"                                       # the committee's words (RBI "had no inkling ...")
assert "had no inkling that banks' funds were being diverted" in _DOC1
S5_INKLING_SUB = ("THE RBI, IN THE COMMITTEE'S WORDS", "FINAL REPORT · 29 APR 1993")
# ---------------------------------------------------------------- 5E: COURT OUTCOMES ONLY (SC-POPLI-2003; F.COURT_ROWS re-laid on cards)
S5_COURT_HEAD = "THE COURTS · HARSHAD MEHTA"                      # his name: on screen ONCE, plain type
S5_COURT_CARDS = (("SEP 1999", "SPECIAL COURT, BOMBAY: CONVICTED", MARUTI_S + " · MARUTI UDYOG FUNDS"),
                  ("31 DEC 2001", "DIED, APPEAL PENDING", ""),
                  ("14 JAN 2003", "SUPREME COURT, " + SC_SPLIT_S + ":", "CONVICTION CONFIRMED"))
assert S5_COURT_CARDS[0][0] in COURT_ROWS[0] and "CONVICTED" in COURT_ROWS[0] and "MARUTI UDYOG" in COURT_ROWS[0]
assert S5_COURT_CARDS[1][0] + " · " + S5_COURT_CARDS[1][1] == COURT_ROWS[1]
assert S5_COURT_CARDS[2][0] + " · " + S5_COURT_CARDS[2][1] + " " + S5_COURT_CARDS[2][2] == COURT_ROWS[2]
assert "Special Court, Bombay" in _DOC1 and MARUTI_S == "≈ ₹39 CRORE"
S5_COURT_DATES = (date(1999, 9, 28), date(2001, 12, 31), date(2003, 1, 14))   # the timeline strip (to scale)
assert all(any(d == dd for (dd, _e, _s) in TIMELINE) for d in S5_COURT_DATES)
S5_COURT_YEARS = (1999, 2000, 2001, 2002, 2003)
S5_COURT_SRC = "AS RECORDED IN THE SUPREME COURT'S JUDGMENT · 14 JAN 2003"
# ---------------------------------------------------------------- 5F: slow and fast (line 87, worded so it does not type the line)
S5_SLOW, S5_FAST = "SLOW", "FAST"
S5_CAL_YEARS = (1992, 2003)                                       # the courts: the scam's year to the Supreme Court's ruling
S5_SLOW_NOTE = f"THE COURTS · {S5_CAL_YEARS[0]} TO {S5_CAL_YEARS[1]}"
S5_FAST_NOTE = "THE PLUMBING · FROM JUN 1992"
assert any(d == date(1992, 6, 22) for (d, _e, _s) in TIMELINE) and S5_CAL_YEARS[1] == S5_COURT_DATES[2].year
NEXT_VI = "NEXT: VI · " + CHAPTERS[6][1]                          # "NEXT: VI · WHAT CHANGED"
# ---------------------------------------------------------------- the payoffs of IV and V (stage 3 re-words stage 1's drafts)
PAYOFF_OVERRIDE = {
    4: ("STOP IV · THE BREAK", "₹649 CRORE SHORT AT SBI · APR 1992", "SENSEX MONTHLY AVG ≈ −47%"),
    5: ("STOP V · WHAT WAS FOUND", "PROBLEM EXPOSURE ₹3,542.79 CRORE · JUL 1992", "THE PLUMBING CHANGED FASTER"),
}   # stage 4: ADD key 6 to this dict (PAYOFF_OVERRIDE[6] = ...) rather than rebinding it
assert PAYOFF_OVERRIDE[5][1].endswith(EXPO_S + " · JUL 1992") and SHORT_S in PAYOFF_OVERRIDE[4][1]

# =====================================================================================================================
# ============ THE STAGE-4 BLOCK (30 Dec 2026): chapter VI (lines 88-107) and the finale (108-109), asserted ============
# ============ (the MODEL BLOCK, stage 1's FILM BLOCK and the STAGE-2 / STAGE-3 BLOCKS above are untouched) ==========
# =====================================================================================================================
# Rule 5 (show a phrase one way): every string below was checked against its own line's spoken words (no 3 in a row):
# e.g. NOT "in dated securities" / "following the committee's" (91), "after the transfer form" (93), "a central
# depository" (95), "delivery versus payment" / "securities and money" (97), "what stands behind it" (102), "your name.
# Your" (104), "past results do not predict future returns" (107).
# ---------------------------------------------------------------- 6A: OPEN QUESTION C answered (SEBI-ACT-1992, SEBI-ABOUT)
S6_HEAD_A = "OPEN QUESTION C · SEBI'S POWERS"
S6_C_TAG = ("C · ANSWERED", "IN FORCE BEFORE THE NEWS")
S6_ACT_S = "SEBI ACT, 1992 (NO. 15)"
S6_ACT_D = "DATED 4 APR 1992"
S6_ACT_FORCE = LOOP_C[1]                                          # "IN FORCE FROM 30 JAN 1992" (1B's tag, now answered)
assert S6_ACT_FORCE == "IN FORCE FROM 30 JAN 1992"
assert "[4th April, 1992.]" in _DOC1 and "deemed to have come into force on the 30th day of January, 1992" in _DOC1
assert any(d == date(1992, 4, 4) and "SEBI Act" in e for (d, e, _s) in TIMELINE)
assert any(d == date(1992, 1, 30) and "SEBI" in e for (d, e, _s) in TIMELINE)
S6_DAYS = sebi_act_before_report_days                             # 19 (4 Apr -> 23 Apr 1992)
S6_DAYS_S = f"{S6_DAYS} DAYS BEFORE THE 23 APR REPORT"            # rule 5: line 89 says "days before that newspaper report"
S6_DAYS_SUB = "4 APR TO 23 APR 1992 · " + COMPUTED
assert S6_DAYS == 19 and (date(1992, 4, 23) - date(1992, 4, 4)).days == S6_DAYS
S6_STRIP_M = ("JAN", "FEB", "MAR", "APR")                         # 6A's painted strip: 1 Jan - 30 Apr 1992
S6_MARK_FORCE = "30 JAN · IN FORCE"
S6_MARK_ACT = "4 APR · DATED"
S6_MARK_TOI = "23 APR · THE REPORT"                              # 1A's dated card (A TIMES OF INDIA REPORT · 23 APR 1992)
S6_SRC_A = SRC_SEBI                                               # "SEBI ACT, 1992 (NO. 15) · SEBI.GOV.IN"
# ---------------------------------------------------------------- 6B: the banks' side, from June 1992 (RBI-REPO-1999, JC-3, JC-6)
S6_HEAD_B = "NEW VALVES · FROM JUN 1992"
S6_RF_PIPE = "READY FORWARD · BANK TO BANK"
S6_RF_TAG = ("NO BANK-TO-BANK READY FORWARDS", "IN DATED GOVT SECURITIES", "FROM 22 JUN 1992 · RBI",
             "PER THE COMMITTEE'S ADVICE")                         # "following the initial recommendations of the ..."
assert "following the initial recommendations of the Janakiraman Committee" in _DOC1
assert "Banks were prohibited with effect from 22nd June 1992" in _DOC1
assert any(d == date(1992, 6, 22) and "ready forwards" in e for (d, e, _s) in TIMELINE) and days_report_to_rf_ban == 60
S6_SHUT = "SHUT"
S6_SGL = ("EVERY G-SEC DEAL VIA SGL", "SUBSIDIARY GENERAL LEDGER · RBI")
assert "should be put through SGL Accounts only" in _DOC1 and SGL_PLAIN.startswith("SGL = Subsidiary General Ledger")
S6_FORM = "SGL FORM"                                              # a generic transfer form (ILLUSTRATION)
S6_PAY = "PAYMENT ONLY ON RECEIPT OF THE SGL FORM"               # rule 5: not "only after the transfer form"
assert "should issue the cheques only after receipt of the SGL transfer forms from the selling banks" in _DOC1
S6_BROKER = "BROKER'S ROLE: BRINGING THE PARTIES TOGETHER"        # RBI: "restricted to that of bringing the two parties ..."
assert "restricted to that of bringing the two parties to the deal together" in _DOC1
S6_BROKER_BOX = "BROKER"
S6_COMP = ("SGL PROCESSING COMPUTERISED", "RBI COMMITTEE · THIRD REPORT · AUG 1992")
assert "has introduced a computerised system for the processing of SGL transactions in the PDO" in _DOC1
assert any(w_ == "1992 (Aug report)" and "computerises SGL" in e for (w_, e, _s) in CHANGES)
S6_DEPO = ("CENTRAL DEPOSITORY", "RECOMMENDED · RBI COMMITTEE · 29 APR 1993")
assert "There must be a central depository for all securities in which a bank normally deals" in _DOC1
S6_SRC_B = SRC_REPO99                                             # "RBI SUMMARY OF REPO INSTRUCTIONS · 6 AUG 1999"
# ---------------------------------------------------------------- 6C: IN THE YEARS AFTER (never "because of"): ISMR-2000, RBI-DVP-2000, NSDL, SEBI-2001
S6_HEAD_C = "IN THE YEARS AFTER"                                  # the CARE label; painted after line 96 says it (rule 5)
S6_NOT_TIED = "THE SOURCES DO NOT TIE THESE TO THE SCAM"
S6_NSE = ("NSE · SCREEN TRADING", "NOV 1994")
assert "November 1994 CM segment goes live through VSAT" in _DOC1
S6_DVP = ("DvP", "RBI, MUMBAI · JUL 1995", "SECURITIES FOR MONEY, AT ONCE")   # rule 5: not "delivery versus payment"
assert "The Delivery versus Payment (DVP) system established by RBI at Mumbai since July 1995" in _DOC1
S6_CLEAR = ("CLEARING CORPORATION", "NSCCL · APR 1996")
assert "April 1996 Commencement of clearing and settlement by NSCCL" in _DOC1
S6_DEMAT = ("DEPOSITORIES · DEMAT", "NSDL · NOV 1996", "DEMAT TRADING · DEC 1996")
assert "NSDL commenced its operations in November 1996" in _DOC1
assert "December 1996 Commencement of trading/settlement in dematerialised securities" in _DOC1
S6_CF = ("NO NEW CARRY-FORWARD POSITIONS", "SEBI · FROM 2 JUL 2001")
assert "No new deferred positions shall be permitted from July 2, 2001 onwards." in _DOC1
S6_FILM = ("SEE ALSO", "WHAT HAPPENS WHEN YOU BUY A SHARE IN INDIA?")  # the channel's film L034 (its title)
assert all(any(k in w_ for (w_, _e, _s) in CHANGES) for k in ("Nov 1994", "Jul 1995", "Apr 1996", "2 Jul 2001"))
# ---------------------------------------------------------------- 6D: three lessons (the research's STORY, re-worded for rule 5)
S6_HEAD_D = "THREE LESSONS"
S6_LESSONS = (("1", "TRACE THE MONEY", "A BORROWED BOOM CAN REVERSE"),
              ("2", "CHECK THE BACKING", "RECORDS > TIPS"),
              ("3", "CHECK YOUR CAS", "IT LISTS WHAT YOU HOLD"))
_STORY1 = " ".join(STORY.split())
assert "ask where the money is coming from" in _STORY1 and "only as good as what stands behind it" in _STORY1
assert "depository's statement (CAS" in _STORY1
S6_SRC_Q = ("BORROWED?", "DIVERTED?")                             # lesson 1: the source tanks, as questions
S6_BACKED = ("BACKED", "NOTHING BEHIND")                          # lesson 2: two receipts lifted
S6_CAS_FORM = ("STATEMENT (CAS)", ("NAME:", "HOLDINGS:", "AS OF:"), ILLUSTRATION)
assert "CAS" in _DOC1
# ---------------------------------------------------------------- 6E-6F: the limits (LIMITS re-worded), no advice
S6_HEAD_E = "THE LIMITS"
S6_HIND = ("HINDSIGHT", "SEEN IN APR 1992: TO HERE", "THE REST: KNOWN ONLY LATER")
S6_RISK = ("RISK REDUCED,", "NOT REMOVED")
S6_PAST = "PAST RESULTS ≠ FUTURE RETURNS"                         # F.PAST_RESULTS, re-worded (rule 5: line 107 says it)
assert PAST_RESULTS.startswith("PAST RESULTS") and PAST_RESULTS.endswith("FUTURE RETURNS")
S6_SOFAR = ("SO FAR", "AHEAD: NOT KNOWN")
S6_NOT_ADVICE = NOT_ADVICE                                        # on screen while line 107 plays
# ---------------------------------------------------------------- the payoff of VI (U6) and the finale
PAYOFF_OVERRIDE[6] = ("STOP VI · WHAT CHANGED", "BANK-TO-BANK READY FORWARDS BARRED · JUN 1992", "RISK REDUCED, NOT REMOVED")
END_FIGS = (CLOSE_A_S, CLOSE_B_S)                                 # line 108: "956", "4,467" (the committee's closes)
END_FIG_SUB = "SENSEX CLOSES · 25 JAN 1991 · 22 APR 1992"
END_ROWS = (NOT_ADVICE, NOMINAL_ALL)                              # the closing rows under the world (not words of line 109)
END_NUMERALS = tuple(CHAPTERS[n][0] for n in range(1, 7))         # I .. VI beside the six roofs in the far view
assert END_FIGS == ("956", "4,467") and END_NUMERALS == ("I", "II", "III", "IV", "V", "VI")

# ======================================================================== (later stages: add your blocks ABOVE this line)
if __name__ == "__main__":
    print("L036_scam_1992 facts: every assert passed.")
    print(f"hook: {CLOSE_A_S} ({CLOSE_A_D}) -> {CLOSE_B_S} ({CLOSE_B_D}) {RISE_S} {DAYS_S}; market value {MCAP_FALL_S} ({MCAP_FALL_SUB})")
    print(f"tube: {TUBE_PTS}")
    print(f"1C: SLR {SLR_S} + CRR {CRR_S} = {LOW_S}; {PSU_S} {PSU_SUB}")
    print(f"1D: {GSEC_DAY_S} vs {STOCK_DAY_S}; {COST_A_S} vs {COST_B_S} ({DOUBLE_S}); {BADLA_RANGE_S}")
    print(f"II: {MCB_S} vs {MCB_BR_S}; {FOREIGN_DEP_S} vs {FOREIGN_DEALS_S} | III: {MCAP91_S} -> {MCAP92_S}; avgs {AVG_JAN92_S} {AVG_MAR92_S} {AVG_APR92_S}; {TRACED_S}; SBI {SBI_X_S}, {ONE_BROKER_S}")
    print(f"IV: {SHORT_S}; {REPAID_S}; {NHB_S}; {FALL_AVG_S}; {EXPO_OVER_S} {EXPO_PCT_S} | V: {EXPO_S} {EXPO_USD_S} {GROSS_S}; {CBI_CASES_S} cases; {MARUTI_S}; {COURT_ROWS}")
    for n, c in CHAPTERS.items():
        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))
