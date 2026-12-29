r"""L035_infosys: every number the film shows or says (stage 1, 29 Dec 2026). READ THIS BEFORE ANY CHAPTER.

"How Infosys Started With ₹10,000, and Who Got Rich". Long film, 16:9, 6 chapters + a finale, airs Mon 25 Jan 2027,
23:30 IST. A NEW topic, pillar founder, currency INR (lakh / crore), India audience first. NO NEW RESEARCH: every fact,
figure, date and quote comes from pipeline/specs/L035_infosys_research.py and pipeline/specs/L035_infosys_sources.md
(built 29 Dec 2026).

Layout of this file:
  1. this docstring: the film's care rules and honesty notes, then the research file's docstring VERBATIM (its sources,
     tag by tag)
  2. THE MODEL BLOCK: lines 181-677 of pipeline/specs/L035_infosys_research.py copied VERBATIM (the dated conversions,
     the start, the IPO and the share events with ipo_lot_today(), the model, sharing and disclosure, the hard moments,
     today, the derived values, TRUE_SCALE, every assert, TITLE_IDEA / TITLE_ALTERNATES, LATEST, TIME_SENSITIVE,
     LEFT_OUT, CARE, STORY, PHOTOS). Checked equal line by line by stage 1 (assemble_facts35.py). LATER STAGES NEVER
     EDIT IT.
  3. THE FILM BLOCK (stage 1): formatters (grp / inr: Indian grouping), dated source labels, the unit (ONE DOT = ONE
     PERSON), every on-screen string of chapter 1, the voice's figures for chapters 2-6 (asserted now, so later stages
     only lay them out), LESSONS / LIMITS (drafts), CHAPTERS (the J boards), PAYOFF (the U boards), LEGEND.
  4. Later stages ADD their own blocks at the END (above the `__main__` line; never inside 2 or 3). Before adding one,
     scan for names already bound (L033's stage 3 silently re-bound a stage-1 name).
`python3 films/L035_infosys/facts.py` re-runs every assert and prints a summary.

CARE RULES (the research file's CARE section and the stage-1 brief; every stage, every frame)
- LIVING PEOPLE (the seven founders, Sudha Murty, every executive): Infosys roles, dates and their OWN published words
  only, attributed and dated. No praise adjectives ("visionary", "legend", "father of Indian IT"); nothing about
  character, wealth or family beyond the record (Sudha Murty appears only through her own 2024 account of the Rs 10,000;
  "her husband" is in that account). No portraits needed: the founders are seven identical paper figures and their
  names; if a later stage uses a credited photo of a living person, never with a number or a mark over the face.
- POLITICS: NONE. Later public roles of anyone named are not mentioned (only their Infosys roles). 1991 is "the 1991
  economic reforms" / "the liberalisation that began then": no ministers, parties or governments credited. No
  government photos.
- THE Rs 10,000: "Sudha Murty gave Rs 10,000 from the Rs 10,250 she had (her account, 2024)", from her savings; never "a
  loan", never "a gift", never that the Rs 10,000 itself became the company (it paid for a start: line 16). Infosys's
  own page's "US$250" conflicts and is dropped (LEFT_OUT). The $1,100 is COMPUTED at FRED's July 1981 rate.
- THE 1993 IPO: Business Today (9 Jan 2011) says it "almost bombed" and "scraped through after ... Morgan Stanley picked
  up 13 per cent"; Forbes India (2 Feb 2015, Nemish Shah's account) says it was undersubscribed and Enam had to convince
  investors. Each account is attributed to its source on screen and in the voice; never merged into one claim. The
  issue size is Infosys's own "$4.4 million" (1999 prospectus); the Rs figure (≈ Rs 13.2 crore) is COMPUTED at FRED's
  Feb 1993 rate and labelled so. The Rs 145 opening price is second-hand: not used.
- THE 100 IPO SHARES -> ≈ Rs 11.2 CRORE line is COMPUTED, price only (no dividends, taxes or costs), uses a second-hand
  1994 bonus (Infosys FAQ, corroborated by BT 2011), and is SURVIVORSHIP: pair it, in the same station, with the fall
  from $100 billion (24 Aug 2021) to ≈ $47 billion (28 Dec 2026) and the ≈ 35% fall of 2026, with "MOST COMPANIES THAT
  LISTED THAT YEAR DID NOT DO THIS" and PAST RETURNS DO NOT PREDICT FUTURE RETURNS on screen.
- NO ADVICE, NO ENDORSEMENT: no advice to buy, sell or hold Infosys or any security; never "should have bought", no
  price target, no view on the shares today. FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT AFFILIATED WITH INFOSYS on
  screen (the legend plate carries it; chapter VI and the finale must show it). Infosys, Nasdaq, NYSE, Morgan Stanley,
  Business Today, Forbes India in PLAIN TYPE only; no logo drawn as artwork; credited photos showing signage are fine.
- THE 2017 DISPUTE: LEFT OUT (the film never claims Infosys was flawless; the 2021 -> 2026 fall carries "big companies
  stumble too"). If a later stage adds it: one plain dated sentence from Infosys's notices (18 and 24 Aug 2017), no names
  of who blamed whom, no pay figures, no commentary.
- GOVERNANCE WORDING: "one of the first Indian companies to report under US accounting rules (from fiscal 1995)",
  "quarterly audited results from fiscal 1998": never "the first", "the most ethical", "clean".
- NASDAQ WORDING exactly as the 20-F: "the first India-registered company to be listed on a stock exchange in the United
  States" (line 69 speaks it; never "the first Indian company on Nasdaq").
- NO HERO WORSHIP: many hands (seven founders, the employees, bankers, clients, the reforms, timing). The founders'
  choice to stay out of the stock plans is told as a fact from the annual report, not as sainthood.
- UNITS: Rs with lakh / crore first; US$ only where the research gives the figure or a conversion (with its rate and
  date). "Employees" (3,28,594) vs "IT professionals" (about 480 in FY1994) are different measures: label them. Offers
  are not hires.

HONESTY NOTES (dates that will not go stale before air, 25 Jan 2027)
- "TODAY" figures are always dated: the main ones are the full year to March 2026 (FY2025-26: revenue Rs 1,78,650 crore
  / $20,158M, profit Rs 29,474 crore, 3,28,594 employees); the quarter to Sep 2026 only with QUARTER TO SEP 2026; the
  market value only with AS OF 28 DEC 2026 · COMPUTED FROM THE NSE CLOSE AND THE SHARE COUNT. Never "latest", "now worth"
  or "today's market value" without the date, in the voice or on screen. Q3 FY2026-27 will probably be out before air:
  the film still dates every figure, so nothing goes stale.
- All Rs multiples are NOMINAL: label NOT ADJUSTED FOR INFLATION where a multiple or a then/now pair is shown.
- 1A's counter (WHILE YOU WATCH) steps in whole Rs 10,000 at the FY2025-26 average rate (watch_rs): never an
  in-between value, labelled AT THE FY2025-26 AVERAGE.
- Chronology lint: make_beats reads any 4-digit 1000-2099 number in a line's `text` as a year and warns when a later take
  steps back. After take 1 the years in `text` are 1983, 1987, 1990, 1991 | 1993, 1993 | 1994 | 1994, 1995, 1998, 1999,
  2000, 2001, 2004 | 2021, 2026, 2026. Years that would step back are ON SCREEN ONLY (FY1998 / FY1999 / FY2004 in IV;
  the 1993 IPO and 1999 campus in VI); a typed label never puts a year in `text`.

======================================== THE RESEARCH FILE'S DOCSTRING (VERBATIM) ====================================
Research for long film L035_infosys (7-9 min, airs Mon 25 Jan 2027, 23:30 IST). Fact base only: no script.

New topic: how Infosys was built, from seven founders and ₹10,000 in 1981 to one of India's largest companies; the ideas
that powered it (the offshore / Global Delivery Model, stock options for employees, disclosure beyond the rules, the 1999
US listing), the hard years, and what an ordinary person can and cannot copy. The script and film agents must use these
figures and must not go beyond them. Researched 2026-12-29 (UTC). For education only. Not investment advice.

Related films (go deeper, do not repeat): Short 107_narayana_murthy (remake of 054: "₹10,000 from the ₹10,250 she had",
"I took a little bit of risk", IPO "scraped through" with Morgan Stanley's 13%, Nasdaq 1999, "wrongly idealistic", the
70-hour remark, $20.2B FY26 revenue, an etched-glass desk look). This long film does NOT reuse the 70-hour remark or the
"wrongly idealistic" quote, and it must not look like 107's desk. Long L032_dhirubhai (founder story: avoid its framing
- "table and chair", equity cult - and its wall look). L034_buy_a_stock (how a share purchase works: do not explain
demat/T+1 here). 151_sensex (index history). Tone models: 098_amul, 088_tata_nano (lead with the product and the twist;
India company stories pull the most views - docs/analytics/2026-12-24.md).

Units: 1 lakh = 1e5, 1 crore = 1e7, 1 lakh crore = 1e12 (= ₹1 trillion). ₹ and $ are NOMINAL money of their year: no
inflation adjustment anywhere (none was sourced). Infosys's fiscal year ends 31 March ("FY2026" = Apr 2025-Mar 2026).
READ    = opened today and read there. SEC EDGAR filings (1999 prospectus, 20-Fs 1999-2026, 6-K press releases, fact
          sheet, call transcript, 2017 stock-exchange notices) were downloaded and searched in full text; the 2017 notice
          and some exhibits are page images and were read as images.
READ*   = read through a page-reading tool that returns short verbatim quotes or summaries (news pages, Commons pages).
SECOND  = seen only second-hand: a search-result snippet, or a page that refused automated reading.
COMPUTED= arithmetic here from READ figures (shown below, asserted).
Refused automated reading today: infosys.com (403, Akamai - also via the page tool), business-standard.com (403),
deccanherald.com (403), api.openverse.org (429). Infosys's own pages are therefore SECOND; Infosys's SEC filings are READ.

Sources (tag, date, what was taken):
  [INF-F1-1999] Infosys Technologies Ltd, final prospectus (424B4), Nasdaq ADS offering, 11 Mar 1999 (SEC). READ.
          1,800,000 ADSs at "$34.00" per ADS (each ADS = one-half of one equity share); approved for Nasdaq National
          Market "under the symbol 'INFY'"; underwriters led by NationsBanc Montgomery Securities. "The Company was
          incorporated in 1981 by seven founders ... Six of these original founders have remained with the Company";
          "organized under the laws of India in July 1981 as Infosys Consultants Private Limited". "In 1993, the Company
          raised approximately $4.4 million in gross aggregate proceeds from the sale of the Company's Equity Shares in its
          initial public offering"; "In 1994, the Company raised an additional $7.7 million through private placements of
          its Equity Shares with foreign institutional investors". Revenues (US GAAP, $ thousands): FY1994 9,534; FY1995
          18,105; FY1996 26,607; FY1997 39,586; FY1998 68,330 (FY1994-95 unaudited, restated from Indian GAAP). "From
          fiscal 1994 through fiscal 1998, revenues increased from $9.5 million to $68.3 million, the number of the
          Company's IT professionals worldwide increased from approximately 480 to approximately 2,200". FY1998: "82.3% of
          its revenues from North America". "one of the first public Indian companies to adopt U.S. GAAP reporting in
          fiscal 1995 and quarterly audited Indian financial statements in fiscal 1998"; Asiamoney "Best Managed Company"
          (two years), ICAI Silver Shield (three years). "In 1994, the Company established the ESOP, one of the first
          employee stock option plans in India"; purchase price "Rs.100" per share, "substantially below the market
          price", "five-year vesting"; "Founders of the Company are not eligible to participate in the ESOP". Y2K:
          "Year 2000 conversion projects represented 23.3% and 21.4%" of revenues (FY1998; 9 months to Dec 1998).
          HQ: "a 160,000 square foot building located on approximately five acres ... in Electronics City. The Company
          acquired the land from the State of Karnataka in 1993". Pre-offering holdings (10 Mar 1999): Murthy 7.9%,
          Raghavan 5.5%, Nilekani 5.4%, Gopalakrishnan 5.0%, Dinesh 3.7%, Shibulal 3.4% (incl. family); all directors and
          officers 31.7%. BSE close 10 Mar 1999: Rs 3,160 per share.
  [INF-20F-1999] Infosys 20-F for FY1999, filed 17 May 1999, incl. the Indian Annual Report 1998-99. READ. Letter to
          shareholders: "On March 11, 1999, Infosys became the first India-registered company to be listed on a stock
          exchange in the United States." Directors' report: "Infosys became the first Indian-registered company to be
          listed on a stock exchange in the United States when it listed its American Depositary Shares (ADS) on the
          NASDAQ on March 11, 1999"; "US$ 70.38 million (Rs. 296.86 crore) was realized through the issue of 2.07 million
          ADSs. The ADSs have quoted above the issue price since the listing day." FY1999 revenue $120,955,226 of which
          North America $99,203,989 (82.0%); Indian GAAP total revenue Rs 512.74 crore, net profit Rs 135.26 crore;
          "approximately 3,770 employees" (31 Mar 1999). ADS on Nasdaq, March 1999: high $50.00, low $37.375. IPO "was in
          February 1993 on the Bangalore Stock Exchange". Share capital note: 1:1 bonus in FY1999 (Rs 16.02 crore
          capitalised). Exchange-rate table: FY1994 average Rs 31.52 per $.
  [INF-AR2000] Infosys 20-F for FY2000 (filed 3 May 2000) with Exhibit 13.1, Annual Report 1999-2000. READ. Letter to
          the shareholders signed by Nandan M. Nilekani and N. R. Narayana Murthy, Bangalore, 11 Apr 2000: "Our stock
          offer plan, driven by a desire to share wealth with our highly driven workforce, was and continues to be a huge
          success - we have around 270 dollar-equivalent millionaires in our workforce today and our attrition rate, at
          9.2% for fiscal 2000, is among the lowest in the industry."; "approximately 184,000 job applicants in fiscal
          2000, and, from them, hired approximately 2,050"; "consistent increase in revenues and net income from operations
          28 quarters in a row, since we went public in India in 1993"; "This approach - perfected over the years through
          our Global Delivery Model". Murthy's note "Adieu, NSR" (11 Apr 2000): N. S. Raghavan "was employee Number One";
          "Thus, Infosys was born with NSR's house in Matunga as its registered office."; NSR was "the first ever chauffeur
          of an Infosys vehicle - a rented Vespa scooter - ferrying me ... across the streets of Bangalore during 1983!".
          20-F: FY2000 revenue $203,443,754 (North America $158,723,649); "approximately 5,390 employees" (31 Mar 2000);
          "Year 2000 conversion projects represented 6.3% and 19.8% of the company's total revenue for fiscal 2000 and
          fiscal 1999"; 1:1 stock dividends "in fiscal 1998" and "in fiscal 1999".
  [INF-AR2001] Infosys Annual Report 2000-01 (Exhibit 13.1 to the 20-F filed 4 May 2001). READ. "taking the total
          strength to 9,831"; "The total number of existing employees offered stock options under 1994, 1998 and 1999 plans
          is 9,767."; 1994 plan warrants "(as adjusted for the 1:1 bonus issue in October 1997 and March 1999 and 2-for-1
          stock split in February 2000)"; "The executive directors who are also founders of the company have voluntarily
          excluded themselves from the 1994 Stock Offer Plan, the 1998 Stock Option Plan and the 1999 Stock Option Plan."
  [INF-20F-2004] Infosys 20-F for FY2004, filed 7 May 2004. READ. "Our revenues were $1,062.6 million in fiscal 2004,
          representing an increase of $308.8 million, or 41.0% over revenues of $753.8 million for fiscal 2003";
          "Our revenues grew from $121.0 million in fiscal 1999 to $1,062.6 million in fiscal 2004, representing a compound
          annual growth rate of 54.4%"; "a one-time incentive payment to employees on the company achieving one billion
          dollars in revenues"; "approximately 25,700 employees" (31 Mar 2004); North America 71.2% of FY2004 revenue;
          "Using our Global Delivery Model, we divide projects into components that we execute simultaneously at the
          client site and at our development centers in India and around the world."; "Approximately 68.1% of the total
          billed person months during fiscal 2004 was performed at our global development centers in India"; "provision
          for a one-time incentive of approximately $23.0 million on the company achieving one billion dollars in revenues"
          (charged across delivery, sales and admin staff costs).
  [INF-20F-2007] / [INF-20F-2016] / [INF-20F-2019] Infosys 20-Fs for FY2007, FY2016, FY2019. READ. Bonus issues: "3:1
          ... July 2004" and "1:1 ... July 2006" (record date 14 Jul 2006); 1:1 allotted in the quarter to 31 Dec 2014
          (record date 3 Dec 2014); 1:1 "June 17, 2015"; 1:1 "September 2018" (record date 5 Sep 2018).
  [INF-20F] Infosys 20-F for FY2026, filed 15 Jun 2026. READ. "We were incorporated on July 2, 1981, in Pune,
          Maharashtra, India, as Infosys Consultants Private Limited"; renamed Infosys Technologies Private Limited (Apr
          1992), Infosys Technologies Limited (Jun 1992), Infosys Limited (Jun 2011); "We made an initial public offering of
          equity shares in India in February 1993 and were listed on stock exchanges in India in June 1993"; "Our ADSs
          began trading on the NASDAQ on March 11, 1999"; "Following our voluntary delisting from the NASDAQ Global Select
          Market on December 11, 2012, we began trading of our ADSs on the NYSE on December 12, 2012". FY2026: revenues
          $20,158 million; "56.1%, 32.1%, 8.9% and 2.9%" from North America, Europe, Rest of World, India; "328,594
          employees, of which 310,887 were professionals" (31 Mar 2026); 323,578 at 31 Mar 2025; outstanding shares
          4,055,591,723 (31 Mar 2026); "5,884,480 employment applications, interviewed 450,901 applicants and extended offers
          of employment to 87,286"; "Infosys Electronics City consists of approximately 4.7 million square feet of land and
          6.5 million square feet of operational facilities"; "We have also benefited from the liberalization and
          deregulation of the Indian economy by the successive Indian governments since 1991."
  [INF-FY26] Infosys press releases on Q4 and FY2025-26 (IFRS USD; Ind-AS ₹ statement), 23 Apr 2026 (6-K). READ.
          "Revenue crosses $20 billion mark"; FY26 revenue $20,158 million (+4.6% reported, +3.1% constant currency); net
          profit (after non-controlling interests) $3,313 million; Ind-AS: revenue from operations ₹1,78,650 crore (FY25
          ₹1,62,990 crore); profit for the period ₹29,474 crore (owners ₹29,440 crore); CFO: "over 37,500 crore returned to
          shareholders for FY 26" (dividends + buyback).
  [INF-Q2FY27] Infosys Q2 FY2026-27 releases, 23 Oct 2026 (6-Ks of 23 and 28 Oct 2026: IFRS USD and Ind-AS releases, fact
          sheet, earnings-call transcript). READ. Quarter to 30 Sep 2026: revenue $5,145 million (+1.5% YoY, +1.2% QoQ in
          constant currency; +1.3% reported YoY); ₹49,244 crore (Q2 FY26 ₹44,490 crore); profit for the period ₹7,838 crore
          (owners ₹7,823 crore); net profit $817 million; H1 revenue $10,227 million; FY27 guidance cut to 1%-2%; fact
          sheet "Total employees 332,542" (30 Jun 2026: 328,062); North America 54.6% of Q2 revenue; call: "Net headcount
          increased by about 4,400 employees."
  [INF-2017] Infosys notices to stock exchanges, furnished on 6-K, 18 Aug 2017 and 24 Aug 2017. READ (24 Aug: page image).
          18 Aug 2017: the Board "Accepted the resignation of Dr. Vishal Sikka as the Managing Director and Chief Executive
          Officer of the Company with immediate effect" and appointed U B Pravin Rao interim MD and CEO. 24 Aug 2017:
          "Appointed Mr. Nandan Nilekani as a non-executive, non-independent director and as the Chairman of the Board".
  [CNBC-2017] CNBC, "Infosys names former chief Nilekani as chairman, defusing feud with founders", 24 Aug 2017. READ*.
          The dispute between founders and the board centred on the CEO's pay rise, the $200 million Panaya acquisition
          and a former finance chief's severance (paraphrase); Nilekani was CEO "during his 2002-2007 tenure".
  [BT-SUDHA-2024] Business Today Desk, "'Only investment I have done is Rs 10,000': Sudha Murty says took a 'little bit of
          risk' on Narayana Murthy", 15 Mar 2024 (India Today Conclave). READ*. "Infosys started with a loan of Rs 10,000
          that Sudha Murty gave her husband Narayana Murthy in 1981."; "Murty gave Rs 10,000 to her husband from the Rs
          10,250 she had."; her words: "I took a little bit of risk." and "I assumed I will write off whether he succeeds
          or not". Headline quote: "Only investment I have done is Rs 10,000".
          [BS-SUDHA-2024] Business Standard, "Took risk when I gave Narayana Rs 10,000 to start Infosys: Sudha Murty",
          15 Mar 2024. SECOND (headline only; page refused).
  [CW-2006] Computerworld (John Ribeiro), "Infosys at 25 faces new challenges", 1 Aug 2006. READ*. "Its founders started
          the company in 1981 with a $1,000 investment"; Murthy: "We collected advances from our customers, and that is how
          we managed"; 1980s office in "a residence that was converted into an office in Jayanagar" (Bangalore); FY2006
          revenue "$2.15 billion".
  [KW-2001] Knowledge at Wharton, "Infosys' Murthy: Sharing a 'Simple Yet Powerful Vision'", 23 May 2001 (his Wharton MBA
          commencement talk, "Reflections of an Entrepreneur", 20 May 2001). READ*. Murthy: "It took us a year to obtain a
          telephone connection, two years to get a license to import a computer" (the sentence goes on: 15 days to get
          foreign currency for travel - PARAPHRASE); "Thus, the first ten years of our marathon seemed interminable and
          frustrating."; "Although we managed to keep our heads above water, we were floundering."; "The lifeboat that
          rescued Infosys arrived in 1991 with the advent of Indian economic reforms" (sentence continues; excerpt only).
  [FI-1990-2009] Forbes India (Mitu Jayashankar), "What will Infy do after they are gone?", 5 Jun 2009. READ*. "in 1990,
          when all the other founders wanted to sell out to an external investor for $1 million," Murthy "offered to buy
          them out even though he didn't have the money in his hand." (Forbes India's account, not his quoted words.)
  [BT-IPO-2011] Business Today, "1993: An IPO that flew; and how" (Year 1993 round-up), print 9 Jan 2011. READ*. "The Rs 95
          per share issue (Rs 10 plus a premium of Rs 85) almost bombed."; "Investors clearly perceived the premium too high
          for an obscure company."; "The IPO scraped through after investment banker Morgan Stanley picked up 13 per cent of
          the company's equity"; "If you had bought 100 shares in the IPO by shelling out Rs 9,500, it would be valued at a
          little over Rs 4 crore today."
  [FI-ENAM-2015] Forbes India (Pravin Palande, Samar Srivastava), "Why management quality should matter for investors",
          2 Feb 2015. READ*. "it was Enam that took Infosys public in 1993."; "the issue was undersubscribed and his team and
          he had to convince a lot of people to invest in the company." (Nemish Shah's account.)
  [BT-ESOP-2024] Business Today (Saurabh Sharma), 14 Feb 2024. READ*. Reports (apparently from India Today, Nov 1999; the
          article does not tie the figures to a date): "Of the 4,782 employees ... 1,667 held ESOP"; "412" crorepatis; "97
          of them ... dollar millionaires". Used only as a secondary cross-check.
  [BT-100B-2021] Business Today, "Infosys crosses market cap of $100 billion as stock hits all time high", 24 Aug 2021.
          READ*. "$100 billion (Rs 7,43,657.67 crore)"; record "Rs 1,755.6"; "the fourth Indian firm to cross the $100
          billion market cap mark" (after TCS, Reliance Industries, HDFC Bank).
  [BT-TOP10-2026] Business Today (Amit Mudgill), 13 Feb 2026. READ*. Market cap "Rs 5,37,852.61 crore"; "Infosys Ltd
          shares exited the list of the 10 most valuable companies on Dalal Street"; fall from Rs 1,689.80 (16 Jan 2026)
          to a low of Rs 1,281.55.
  [NSE-BHAV] NSE capital-market bhavcopy (UDiFF) files for 24 and 28 Dec 2026 (nsearchives.nseindia.com). READ. INFY (EQ)
          close: ₹1,083.50 (24 Dec 2026); ₹1,093.30 (28 Dec 2026, latest full session before research).
  [BS-QUOTE-DEC26] Business Standard Infosys quote page, 24 Dec 2026. SECOND (search snippet): close Rs 1,082 (BSE), market
          capitalisation "Rs 4,39,138 crore".
  [ECB] ECB euro reference rates. READ. 28 Dec 2026: EUR 1 = USD 1.0677 = INR 99.8255; 24 Dec 2026: USD 1.0695, INR
          99.3505 (USD/INR crosses DERIVED below).
  [FRED] Federal Reserve Bank of St. Louis, series EXINUS (Indian rupees to one US dollar, monthly, Board of Governors).
          READ. Jul 1981 8.9065; Feb 1993 30.0421.
  [INF-FAQ] Infosys "Investor FAQs" (infosys.com). SECOND (search snippets; site refused): a fiscal-year table of
          bonus issues - 1:1 in 1994, 1997 (as summarised; the filings date that bonus Oct 1997 = FY1998), 1999; 2-for-1
          split 2000; 3:1 2005; 1:1 2007, 2015, 2016, 2019 (each matching a READ filing except 1994). The 1994 bonus falls
          in FY1994 (Apr 1993-Mar 1994), after the June 1993 listing. IPO "February 1993", listed "June 1993", issue price
          Rs 95, trading opened at Rs 145.
  [INF-HIST] Infosys "History" and "Overview" pages. SECOND (search snippets): 1981 first client Data Basics Corporation
          (New York); 1983 headquarters moved to Bangalore; "started by seven engineers in 1981 with an initial capital of
          US$250" (see LEFT_OUT: conflicts with ₹10,000).
  [COMMONS] Wikimedia Commons category and file pages, read 29 Dec 2026. READ* (see PHOTOS).
  [SECOND-OTHER] Deccan Herald (Jun 2018, 25 years of listing): FY1992 revenue "Rs 8.66 crore"; Business Standard (14 Apr
          2004): FY1994 sales Rs 28.89 crore, net profit Rs 8.09 crore; Business Standard (7 Sep 2011): Murthy prevented a
          1990 sale "for a mere $1 million"; Forbes India snippet: "$250 that he borrowed from his wife"; founders list
          including Ashok Arora (left 1989) from Wikipedia-derived and broker pages; Business Standard interview (24 Jul
          2026) on the Controller of Capital Issues. None is used as a fact on screen without its label.
"""

# ===================================================================================================================
# ============ THE MODEL BLOCK: pipeline/specs/L035_infosys_research.py lines 181-677, VERBATIM ==================
# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================
# ===================================================================================================================
from datetime import date

LAKH, CRORE, LAKH_CRORE = 1e5, 1e7, 1e12
M, B = 1e6, 1e9

# ================================================================ dated conversions
ECB_28DEC26 = dict(date="28 Dec 2026", usd=1.0677, inr=99.8255)          # [ECB]
ECB_24DEC26 = dict(date="24 Dec 2026", usd=1.0695, inr=99.3505)          # [ECB]
USD_INR = ECB_28DEC26["inr"] / ECB_28DEC26["usd"]                        # ≈ 93.50 (use for Dec 2026 ₹ figures)
USD_INR_24DEC = ECB_24DEC26["inr"] / ECB_24DEC26["usd"]                  # ≈ 92.89
INR_PER_USD_JUL1981 = 8.9065                                             # [FRED] EXINUS, July 1981 average
INR_PER_USD_FEB1993 = 30.0421                                            # [FRED] EXINUS, Feb 1993 average (dual-rate era)

# ================================================================ 1. the start (1981-1990)
FOUNDED = date(1981, 7, 2)                     # incorporated in Pune [INF-20F]
FIRST_NAME = "Infosys Consultants Private Limited"                      # [INF-20F] [INF-F1-1999]
NAME_CHANGES = {"Apr 1992": "Infosys Technologies Private Limited", "Jun 1992": "Infosys Technologies Limited",
                "Jun 2011": "Infosys Limited"}                          # [INF-20F]
FOUNDERS_N = 7                                 # "seven founders" [INF-F1-1999]
FOUNDERS_STILL_THERE_1999 = 6                  # "Six of these original founders have remained" [INF-F1-1999]
FOUNDERS = [  # name, role as printed in the 1999 prospectus (positions in 1999) [INF-F1-1999]; Arora SECOND
    ("N. R. Narayana Murthy", "Chairman and CEO (also Managing Director until Feb 1999)"),
    ("Nandan M. Nilekani", "co-founder; director since 1981; in the US 1981-87 on marketing; MD, President and COO from Feb 1999"),
    ("N. S. Raghavan", "co-founder; director since 1981; Head - Human Resources and Education (employee No. 1, per Murthy 2000)"),
    ("S. Gopalakrishnan", "co-founder; director since 1981; Head - Client Delivery and Technology"),
    ("K. Dinesh", "co-founder; managed US projects 1981-90; Head - Quality, Productivity and MIS"),
    ("S. D. Shibulal", "co-founder; US projects 1981-91; sabbatical 1991-96 (Sun Microsystems); business-unit head from 1997"),
    ("Ashok Arora", "co-founder (SECOND: named in Wikipedia-derived lists; left in 1989 per the same; not in the 1999 filing)"),
]
SEED_RS = 10_000                               # [BT-SUDHA-2024] Sudha Murty's own account, 15 Mar 2024
SUDHA_HAD_RS = 10_250                          # [BT-SUDHA-2024]
SUDHA_QUOTES = ("I took a little bit of risk.", "I assumed I will write off whether he succeeds or not")  # 15 Mar 2024
SEED_USD_1981 = SEED_RS / INR_PER_USD_JUL1981  # ≈ $1,123 (COMPUTED, FRED Jul 1981) - matches Computerworld's "$1,000"
CW_START_USD = 1_000                           # "started the company in 1981 with a $1,000 investment" [CW-2006]
INFY_SITE_START_USD = 250                      # "initial capital of US$250" [INF-HIST] SECOND - conflicts, see LEFT_OUT
FIRST_OFFICE_NOTE = ("registered office at N. S. Raghavan's house in Matunga (Murthy, AR 2000); incorporated in Pune "
                     "(20-F); by 1983 in Bangalore (Murthy, AR 2000; Infosys history SECOND)")
WAIT_TELEPHONE_YEARS = 1                       # [KW-2001] "a year to obtain a telephone connection"
WAIT_COMPUTER_LICENCE_YEARS = 2                # [KW-2001] "two years to get a license to import a computer"
WAIT_FOREX_DAYS = 15                           # [KW-2001] paraphrase of the same sentence's end
MURTHY_TEN_YEARS = ("Thus, the first ten years of our marathon seemed interminable and frustrating.",
                    "Although we managed to keep our heads above water, we were floundering.")   # [KW-2001] 20 May 2001
MURTHY_LIFEBOAT_EXCERPT = "The lifeboat that rescued Infosys arrived in 1991 with the advent of Indian economic reforms"  # [KW-2001]
MURTHY_ADVANCES = "We collected advances from our customers, and that is how we managed"   # [CW-2006] 1 Aug 2006
NEAR_SALE = dict(year=1990, offer_usd=1 * M, who="an external investor",
                 account="Forbes India, 5 Jun 2009: the other founders wanted to sell; Murthy offered to buy them out "
                         "'even though he didn't have the money in his hand'")   # [FI-1990-2009]; BS 2011 SECOND agrees

# ================================================================ 2. the 1993 IPO and the money
IPO_MONTH = "Feb 1993"                         # [INF-20F]
LISTED_MONTH = "Jun 1993"                      # [INF-20F]
IPO_PRICE_RS = 95                              # "Rs 10 plus a premium of Rs 85" [BT-IPO-2011]; Infosys FAQ SECOND
IPO_PAR_RS, IPO_PREMIUM_RS = 10, 85            # [BT-IPO-2011]
LISTING_OPEN_RS = 145                          # [INF-FAQ] SECOND
IPO_GROSS_USD = 4.4 * M                        # "approximately $4.4 million in gross aggregate proceeds" [INF-F1-1999]
IPO_GROSS_RS = IPO_GROSS_USD * INR_PER_USD_FEB1993     # ≈ ₹13.2 crore (COMPUTED, approximate, FRED Feb 1993)
PLACEMENT_1994_USD = 7.7 * M                   # private placement with FIIs [INF-F1-1999]
MORGAN_STANLEY_PCT = 13                        # "picked up 13 per cent of the company's equity" [BT-IPO-2011]
IPO_RECEPTION = ("BT 2011: 'almost bombed' and 'scraped through' after Morgan Stanley picked up 13%; Forbes India 2015 "
                 "(Nemish Shah): 'undersubscribed', Enam 'took Infosys public' and had to convince investors")
IPO_LOT_SHARES = 100
IPO_LOT_COST_RS = IPO_LOT_SHARES * IPO_PRICE_RS                          # ₹9,500
BT_2011_VALUE_RS = 4 * CRORE                   # "a little over Rs 4 crore today" (Jan 2011) [BT-IPO-2011]
# Every bonus / split since the IPO, as factors on the share count. All READ in SEC filings except 1994 (SECOND, FAQ).
SHARE_EVENTS = [
    ("FY1994", "1:1 bonus", 2, "[INF-FAQ] SECOND (FY1994 = Apr 1993-Mar 1994; corroborated by BT 2011, see check)"),
    ("Oct 1997", "1:1 bonus", 2, "[INF-AR2001] [INF-AR2000]"),
    ("Mar 1999", "1:1 bonus", 2, "[INF-20F-1999] [INF-AR2001]"),
    ("Feb 2000", "2-for-1 split (par Rs 10 -> Rs 5)", 2, "[INF-AR2001]"),
    ("Jul 2004", "3:1 bonus", 4, "[INF-20F-2007]"),
    ("Jul 2006", "1:1 bonus", 2, "[INF-20F-2007]"),
    ("Dec 2014", "1:1 bonus", 2, "[INF-20F-2016]"),
    ("Jun 2015", "1:1 bonus", 2, "[INF-20F-2016]"),
    ("Sep 2018", "1:1 bonus", 2, "[INF-20F-2019]"),
]
NSE_CLOSE = {"24 Dec 2026": 1_083.50, "28 Dec 2026": 1_093.30}          # [NSE-BHAV]


def ipo_lot_today(price):
    """COMPUTED: 100 IPO shares carried through every bonus/split, valued at `price`. Price only: no dividends, no
    buyback tenders, no taxes or costs. Steps returned for the fact notes."""
    n, steps = IPO_LOT_SHARES, []
    for when, what, factor, src in SHARE_EVENTS:
        n *= factor
        steps.append((when, what, n))
    return n, n * price, steps


IPO_LOT_SHARES_NOW, IPO_LOT_VALUE_NOW, IPO_LOT_STEPS = ipo_lot_today(NSE_CLOSE["28 Dec 2026"])
SHARES_BY_JAN2011 = IPO_LOT_SHARES * 2 * 2 * 2 * 2 * 4 * 2                 # after the 2006 bonus: 12,800
BT_2011_IMPLIED_PRICE = BT_2011_VALUE_RS / SHARES_BY_JAN2011              # ₹3,125: "a little over Rs 4 crore" needs > this
IPO_LOT_MULTIPLE = IPO_LOT_VALUE_NOW / IPO_LOT_COST_RS                   # ≈ 11,785x (price only)
IPO_YEARS = (date(2026, 12, 28) - date(1993, 2, 10)).days / 365.25         # Feb 1993 issue (day approximate) -> 28 Dec 2026
IPO_LOT_CAGR = IPO_LOT_MULTIPLE ** (1 / IPO_YEARS) - 1                     # ≈ 32%/yr price-only (survivor! see CARE)

# ================================================================ 3. the model (Global Delivery Model), the US listing
GDM_IN_ITS_WORDS = ("Using our Global Delivery Model, we divide projects into components that we execute simultaneously "
                    "at the client site and at our development centers in India and around the world.")  # [INF-20F-2004]
GDM_PLAIN = "most of the work done by engineers in India for clients abroad, a smaller part at the client's own site"
OFFSHORE_SHARE_FY2004 = 0.681                  # billed person-months in Indian centres, FY2004 [INF-20F-2004]
REVENUE_USD_M = {  # Infosys's US GAAP / IFRS revenue, $ million, by fiscal year (FY = year to 31 March)
    1994: 9.534, 1995: 18.105, 1996: 26.607, 1997: 39.586, 1998: 68.330,   # [INF-F1-1999] (FY94-95 unaudited)
    1999: 120.955, 2000: 203.444,                                          # [INF-20F-1999] [INF-AR2000]
    2003: 753.8, 2004: 1_062.6,                                            # [INF-20F-2004]
    2006: 2_150.0,                                                         # [CW-2006] ("$2.15 billion")
    2025: 19_277, 2026: 20_158,                                            # [INF-20F] [INF-FY26]
}
REVENUE_RS_CRORE = {1999: 512.74, 2025: 1_62_990, 2026: 1_78_650}         # Indian GAAP FY99 [INF-20F-1999]; Ind-AS [INF-FY26]
NET_PROFIT = {"FY1999 Rs crore": 135.26, "FY2026 Rs crore": 29_474, "FY2026 owners Rs crore": 29_440,
              "FY2026 $M": 3_313}                                          # [INF-20F-1999] [INF-FY26]
EMPLOYEES = {  # headcount at 31 March unless noted
    "FY1994": 480,            # "approximately 480" IT professionals (not all staff) [INF-F1-1999]
    "FY1998": 2_605, "FY1999": 3_770, "FY2000": 5_390,                     # [INF-20F-1999] [INF-AR2000]
    "FY2001": 9_831,                                                       # [INF-AR2001]
    "FY2004": 25_700,                                                      # "approximately" [INF-20F-2004]
    "FY2025": 323_578, "FY2026": 328_594,                                  # [INF-20F]
    "30 Sep 2026": 332_542,                                                # [INF-Q2FY27] fact sheet
}
NORTH_AMERICA_SHARE = {"FY1998": 0.823, "FY1999": 0.820, "FY2000": 158_723_649 / 203_443_754, "FY2004": 0.712,
                       "FY2026": 0.561, "Q2 FY2027": 0.546}               # [INF-F1-1999] [INF-20F-1999] [INF-AR2000] [INF-20F-2004] [INF-20F] [INF-Q2FY27]
Y2K_SHARE = {"FY1998": 0.233, "FY1999": 0.198, "FY2000": 0.063}           # Year 2000 conversion work [INF-F1-1999] [INF-AR2000]
NASDAQ = dict(date=date(1999, 3, 11), price_usd=34.00, ads_offered=1_800_000, ads_issued=2_070_000,
              raised_usd=70.38 * M, raised_rs_crore=296.86, ads_per_share="2 ADS = 1 share (then)",
              mar1999_low=37.375, mar1999_high=50.00, symbol="INFY")    # [INF-F1-1999] [INF-20F-1999]
FIRST_US_LISTING_WORDS = "the first India-registered company to be listed on a stock exchange in the United States"  # [INF-20F-1999]
NYSE_FROM = date(2012, 12, 12)                 # after voluntary Nasdaq delisting on 11 Dec 2012 [INF-20F]
BILLION_BONUS = "a one-time incentive payment to employees on the company achieving one billion dollars in revenues"  # FY2004 [INF-20F-2004]
BILLION_BONUS_USD = 23.0 * M                   # "provision for a one-time incentive of approximately $23.0 million" [INF-20F-2004]

# ================================================================ 4. sharing ownership, disclosure
ESOP_1994 = dict(adopted="Sep 1994", price_rs=100, vesting_years=5, founders_eligible=False,
                 words="one of the first employee stock option plans in India")   # [INF-F1-1999] [INF-AR2001]
FOUNDERS_EXCLUDED_WORDS = ("The executive directors who are also founders of the company have voluntarily excluded "
                           "themselves from the 1994 Stock Offer Plan, the 1998 Stock Option Plan and the 1999 Stock "
                           "Option Plan.")                                 # [INF-AR2001]
DOLLAR_MILLIONAIRES_APR2000 = 270              # "around 270 dollar-equivalent millionaires in our workforce" [INF-AR2000]
SHARE_WEALTH_QUOTE = ("Our stock offer plan, driven by a desire to share wealth with our highly driven workforce, was and "
                      "continues to be a huge success")                     # Nilekani & Murthy, 11 Apr 2000 [INF-AR2000]
ATTRITION_FY2000 = 0.092                       # [INF-AR2000]
EMPLOYEES_OFFERED_OPTIONS_MAR2001 = 9_767      # [INF-AR2001]
INDIA_TODAY_1999_VIA_BT = dict(employees=4_782, esop_holders=1_667, crorepatis=412, dollar_millionaires=97)  # [BT-ESOP-2024] secondary
US_GAAP_FROM = "fiscal 1995"                   # "one of the first public Indian companies" [INF-F1-1999]
QUARTERLY_AUDITED_FROM = "fiscal 1998"         # [INF-F1-1999]
QUARTERS_OF_GROWTH_TO_2000 = 28                # "28 quarters in a row, since we went public in India in 1993" [INF-AR2000]
APPLICANTS = {"FY2000": 184_000, "FY2026": 5_884_480}                     # [INF-AR2000] [INF-20F]
HIRED_FY2000, OFFERS_FY2026 = 2_050, 87_286    # hires vs OFFERS (not the same measure) [INF-AR2000] [INF-20F]

# ================================================================ 5. hard moments (dated, named sources only)
DISPUTE_2017 = dict(ceo_resigned=date(2017, 8, 18), nilekani_chairman=date(2017, 8, 24))   # [INF-2017]
DISPUTE_2017_SENTENCE = ("In August 2017, after public disagreements between some founders and the board, the chief "
                         "executive resigned and co-founder Nandan Nilekani returned as non-executive chairman.")  # [INF-2017] [CNBC-2017]
MCAP_100B_2021 = dict(date=date(2021, 8, 24), usd=100 * B, rs_crore=7_43_657.67, rank_100b=4)   # [BT-100B-2021]
MCAP_FEB2026 = dict(date=date(2026, 2, 13), rs_crore=5_37_852.61, out_of_top10=True)           # [BT-TOP10-2026]
PRICE_16JAN2026 = 1_689.80                     # [BT-TOP10-2026]

# ================================================================ 6. Infosys today (the payoff)
FY26 = dict(released=date(2026, 4, 23), rev_usd_m=20_158, rev_rs_crore=1_78_650, profit_rs_crore=29_474,
            profit_usd_m=3_313, growth_cc=0.031, growth_reported=0.046, employees=328_594, returned_rs_crore=37_500)  # [INF-FY26] [INF-20F]
Q2FY27 = dict(released=date(2026, 10, 23), quarter_end=date(2026, 9, 30), rev_usd_m=5_145, rev_rs_crore=49_244,
              rev_rs_crore_yago=44_490, profit_rs_crore=7_838, profit_usd_m=817, growth_cc_yoy=0.015,
              employees=332_542, guidance="1%-2% (cc) for FY27")        # [INF-Q2FY27]
SHARES_OUT_MAR2026 = 4_055_591_723             # [INF-20F]
MCAP_28DEC26_RS = SHARES_OUT_MAR2026 * NSE_CLOSE["28 Dec 2026"]           # COMPUTED ≈ ₹4.43 lakh crore
MCAP_28DEC26_USD = MCAP_28DEC26_RS / USD_INR                              # ≈ $47.4 billion (ECB cross 28 Dec 2026)
MCAP_BS_24DEC26_RS = 4_39_138 * CRORE          # [BS-QUOTE-DEC26] SECOND, cross-check
CAMPUS = dict(hq_1999_sqft=160_000, hq_1999_acres=5, land_bought=1993,
              ecity_2026_land_sqft=4.7 * M, ecity_2026_built_sqft=6.5 * M)   # [INF-F1-1999] [INF-20F]
SQFT_PER_ACRE = 43_560

# ================================================================ derived values (computed, then asserted)
fy26_rev_rs = FY26["rev_rs_crore"] * CRORE
rev_per_second = fy26_rev_rs / (365 * 24 * 3600)                          # ≈ ₹56,650 every second (FY26 average)
seconds_per_seed = SEED_RS / rev_per_second                               # ≈ 0.18 s
rev_vs_seed = fy26_rev_rs / SEED_RS                                       # 17.865 crore times (1.7865e8)
seed_mm_to_rev_km = rev_vs_seed * 1e-3 / 1e3                              # 1 mm -> 178.65 km
employees_per_founder = FY26["employees"] / FOUNDERS_N                   # 46,942
employees_per_founder_sep26 = Q2FY27["employees"] / FOUNDERS_N           # 47,506
seed_share_of_savings = SEED_RS / SUDHA_HAD_RS                            # 97.6%
rev_mult_94_26 = REVENUE_USD_M[2026] / REVENUE_USD_M[1994]               # ≈ 2,114x in dollars (nominal)
rev_mult_99_04 = REVENUE_USD_M[2004] / REVENUE_USD_M[1999]               # ≈ 8.8x in five years
mcap_vs_ipo_usd = MCAP_28DEC26_USD / IPO_GROSS_USD                        # ≈ 10,800x (nominal, mixed eras: label)
rev26_vs_ipo_usd = REVENUE_USD_M[2026] * M / IPO_GROSS_USD               # ≈ 4,581x
mcap_drop_from_2021_rs = 1 - MCAP_28DEC26_RS / (MCAP_100B_2021["rs_crore"] * CRORE)   # ≈ 40% in rupees
mcap_drop_from_2021_usd = 1 - MCAP_28DEC26_USD / MCAP_100B_2021["usd"]               # ≈ 53% in dollars
price_drop_2026 = 1 - NSE_CLOSE["28 Dec 2026"] / PRICE_16JAN2026         # ≈ 35% since 16 Jan 2026
options_offered_share = EMPLOYEES_OFFERED_OPTIONS_MAR2001 / EMPLOYEES["FY2001"]       # 99.3%
applicants_mult = APPLICANTS["FY2026"] / APPLICANTS["FY2000"]            # ≈ 32x
campus_built_mult = CAMPUS["ecity_2026_built_sqft"] / CAMPUS["hq_1999_sqft"]          # ≈ 40.6x
campus_land_acres_2026 = CAMPUS["ecity_2026_land_sqft"] / SQFT_PER_ACRE               # ≈ 108 acres
fy26_margin = FY26["profit_rs_crore"] / FY26["rev_rs_crore"]             # ≈ 16.5% net
q2_rs_growth = Q2FY27["rev_rs_crore"] / Q2FY27["rev_rs_crore_yago"] - 1  # ≈ +10.7% in rupees (vs +1.5% cc)
ipo_price_usd_1993 = IPO_PRICE_RS / INR_PER_USD_FEB1993                  # ≈ $3.16 a share
years_to_ipo = 1993 - 1981                                                # 12
years_to_billion = 2004 - 1981                                            # 23 (FY2004 = year to Mar 2004)

# ================================================================ true-scale pictures for the designer
TRUE_SCALE = {
    "HOOK: ₹10,000 then vs FY2026 revenue (time picture)": dict(
        a=SEED_RS, b=fy26_rev_rs, ratio=rev_vs_seed, seconds=seconds_per_seed, linear_ok=False,
        note="Not drawable as bars (1 : 178,650,000). Use TIME: a stopwatch - in FY2025-26 Infosys took in ₹10,000 of "
             "revenue on average every 0.18 s (₹56,650 a second). Or a length: if ₹10,000 is 1 mm, the year's revenue is "
             "178.65 km. Nominal rupees, not inflation-adjusted: say so on screen."),
    "7 founders vs 3,28,594 employees": dict(a=FOUNDERS_N, b=FY26["employees"], per_founder=employees_per_founder,
        linear_ok=True, note="dot field: 7 bright dots, then 328,594 tiny dots (e.g. 640 x 514 = 328,960 one-pixel cells, "
                             "leave 366 empty); or 46,942 dots behind each founder. Sep 2026 figure 332,542 if dated."),
    "Revenue, $ million (FY1994 -> FY2026), nominal": dict(points=REVENUE_USD_M, linear_ok=False,
        note="9.5 -> 20,158 = 2,114x: a linear axis hides the 1990s. Two panels: FY1994-FY2004 linear (9.5 -> 1,062.6, the "
             "$1B crossing), then a zoom-out where FY2004's bar becomes a sliver of FY2026's; or a log axis labelled 'log'."),
    "IPO money vs value today": dict(a=IPO_GROSS_USD, b=MCAP_28DEC26_USD, ratio=mcap_vs_ipo_usd, linear_ok=False,
        note="$4.4M raised (1993) vs ≈$47.4B market value (28 Dec 2026): 1 : ~10,800. Show as area squares (side ratio ≈ 104) "
             "or a 1 px dot vs a 104 x 104 px square. Nominal dollars; market value is not money the company has."),
    "₹9,500 IPO lot -> 1,02,400 shares": dict(steps=IPO_LOT_STEPS, value=IPO_LOT_VALUE_NOW, linear_ok=False,
        note="a share-count staircase (100 -> 200 -> 400 -> 800 -> 1,600 -> 6,400 -> 12,800 -> 25,600 -> 51,200 -> 1,02,400), "
             "each step labelled with its year; value ≈ ₹11.2 crore at ₹1,093.30 (NSE close 28 Dec 2026), price only, "
             "COMPUTED; the 1994 step is from Infosys's FAQ (second-hand) and is corroborated by BT 2011."),
    "Who got options: 9,767 of 9,831 employees (Mar 2001)": dict(a=EMPLOYEES_OFFERED_OPTIONS_MAR2001,
        b=EMPLOYEES["FY2001"], share=options_offered_share, linear_ok=True,
        note="a 100-square grid, 99 lit; the six founders shown OUTSIDE the grid (they excluded themselves)."),
    "North America share of revenue": dict(points=NORTH_AMERICA_SHARE, linear_ok=True,
        note="82% (FY1999) -> 56% (FY2026) -> 55% (Q2 FY27): still the biggest market, less dominant."),
    "Y2K: big, then gone": dict(points=Y2K_SHARE, linear_ok=True, note="23.3% -> 19.8% -> 6.3% of revenue (FY98-FY2000)."),
    "Campus: 1999 HQ vs Electronics City 2026": dict(a=CAMPUS["hq_1999_sqft"], b=CAMPUS["ecity_2026_built_sqft"],
        ratio=campus_built_mult, linear_ok=True, note="built space 160,000 -> 6.5 million sq ft (≈41x); land ≈5 acres -> ≈108."),
    "Market value: $100B (Aug 2021) vs ≈$47B (Dec 2026)": dict(a=MCAP_100B_2021["usd"], b=MCAP_28DEC26_USD,
        linear_ok=True, note="the balance beat: big companies fall too (rupees: ₹7.44 -> ₹4.43 lakh crore, -40%)."),
}

# ================================================================ asserts: sources agree with each other
assert FOUNDED == date(1981, 7, 2) and FOUNDERS_N == len(FOUNDERS) == 7 and FOUNDERS_STILL_THERE_1999 == 6
assert IPO_PAR_RS + IPO_PREMIUM_RS == IPO_PRICE_RS == 95
assert IPO_LOT_COST_RS == 9_500
assert abs(REVENUE_USD_M[2026] / REVENUE_USD_M[2025] - 1 - FY26["growth_reported"]) < 0.001   # 4.6% reported growth
assert round(NASDAQ["raised_usd"] / NASDAQ["ads_issued"], 2) == NASDAQ["price_usd"]            # 2.07M ADS x $34 = $70.38M
assert NASDAQ["mar1999_low"] > NASDAQ["price_usd"]                       # "quoted above the issue price since the listing day"
assert abs((REVENUE_USD_M[2004] / REVENUE_USD_M[1999]) ** (1 / 5) - 1 - 0.544) < 0.005   # Infosys's own 54.4% CAGR
assert abs(REVENUE_USD_M[2004] / REVENUE_USD_M[2003] - 1 - 0.410) < 0.001                # "41.0%"
assert 0.77 < NORTH_AMERICA_SHARE["FY2000"] < 0.79
assert list(Y2K_SHARE.values()) == sorted(Y2K_SHARE.values(), reverse=True)
assert SHARES_BY_JAN2011 == 12_800 and BT_2011_IMPLIED_PRICE == 3_125     # BT's "a little over Rs 4 crore" needs >₹3,125
assert abs(MCAP_28DEC26_RS / MCAP_BS_24DEC26_RS - 1) < 0.02               # our computed m-cap vs Business Standard's
assert abs(MCAP_BS_24DEC26_RS / 1_082 / CRORE - SHARES_OUT_MAR2026 / CRORE) < 1           # BS implies ≈405.9 crore shares
assert EMPLOYEES["30 Sep 2026"] - 328_062 == 4_480                        # fact sheet; call said "about 4,400"
assert Q2FY27["released"] < date(2026, 12, 29) < date(2027, 1, 25)

# ================================================================ asserts: what a narrator may say (fixes the rounding)
assert SEED_RS == 10_000 and SUDHA_HAD_RS == 10_250 and round(seed_share_of_savings, 3) == 0.976
assert 1_100 < SEED_USD_1981 < 1_150                                     # "about $1,100 at the 1981 exchange rate"
assert round(rev_per_second) == 56_650                                   # "about ₹56,650 every second" (FY26 average)
assert 0.17 < seconds_per_seed < 0.18                                    # "₹10,000 in under a fifth of a second"
assert rev_vs_seed == 178_650_000 and round(seed_mm_to_rev_km, 2) == 178.65
assert employees_per_founder == 46_942                                   # "nearly 47,000 employees for every founder"
assert round(FY26["employees"] / LAKH, 2) == 3.29 and round(Q2FY27["employees"] / LAKH, 2) == 3.33
assert round(FY26["rev_rs_crore"] / LAKH, 2) == 1.79                     # "₹1.79 lakh crore" (FY26 revenue)
assert round(FY26["rev_usd_m"] / 1e3, 1) == 20.2                         # "$20.2 billion"
assert round(FY26["profit_rs_crore"] / 1e3, 1) == 29.5                   # "about ₹29,500 crore profit"
assert round(fy26_margin, 3) == 0.165
assert BILLION_BONUS_USD == 23e6                                         # "about $23 million" (one-time, FY2004)
assert round(Q2FY27["rev_rs_crore"] / 1e3, 1) == 49.2 and round(q2_rs_growth, 3) == 0.107
assert round(MCAP_28DEC26_RS / LAKH_CRORE, 2) == 4.43                    # "about ₹4.4 lakh crore" (28 Dec 2026)
assert round(MCAP_28DEC26_USD / B, 1) == 47.4 and round(USD_INR, 2) == 93.50
assert round(IPO_GROSS_RS / CRORE, 1) == 13.2                            # "about ₹13 crore" (COMPUTED, label it)
assert round(ipo_price_usd_1993, 2) == 3.16
assert 10_700 < mcap_vs_ipo_usd < 10_900 and round(rev26_vs_ipo_usd) == 4_581
assert IPO_LOT_SHARES_NOW == 102_400                                     # "1,02,400 shares"
assert round(IPO_LOT_VALUE_NOW / CRORE, 1) == 11.2                       # "about ₹11.2 crore" (price only, 28 Dec 2026)
assert 11_700 < IPO_LOT_MULTIPLE < 11_900 and 0.31 < IPO_LOT_CAGR < 0.33
assert round(rev_mult_94_26) == 2_114 and round(rev_mult_99_04, 1) == 8.8
assert REVENUE_USD_M[2004] > 1_000 > REVENUE_USD_M[2003]                 # crossed $1 billion in FY2004
assert DOLLAR_MILLIONAIRES_APR2000 == 270                                # "around 270" (their word: "around")
assert round(options_offered_share, 3) == 0.993                          # "99 of every 100 employees"
assert round(applicants_mult) == 32 and APPLICANTS["FY2000"] == 184_000
assert round(campus_built_mult, 1) == 40.6 and round(campus_land_acres_2026) == 108
assert years_to_ipo == 12 and years_to_billion == 23
assert round(mcap_drop_from_2021_rs, 2) == 0.40 and round(mcap_drop_from_2021_usd, 2) == 0.53
assert round(price_drop_2026, 2) == 0.35
assert WAIT_TELEPHONE_YEARS == 1 and WAIT_COMPUTER_LICENCE_YEARS == 2
assert NEAR_SALE["offer_usd"] == 1e6 and NEAR_SALE["year"] == 1990

# ================================================================ title (<= 60 chars, searchable phrase first)
TITLE_IDEA = "How Infosys Was Built From ₹10,000, and Who Got Rich"            # pays off: ~270 staff millionaires by 2000
TITLE_ALTERNATES = ["Infosys: ₹10,000 in 1981, 270 Staff Millionaires by 2000",  # [BT-SUDHA-2024] + [INF-AR2000]
                    "How Infosys Was Built From ₹10,000 by Sharing Ownership",
                    "How Infosys Was Built From ₹10,000 (It Nearly Sold for $1M)"]  # $1M: one reputable source only
assert all(len(t) <= 60 for t in [TITLE_IDEA] + TITLE_ALTERNATES)
assert all(t.startswith(("How Infosys", "Infosys")) for t in [TITLE_IDEA] + TITLE_ALTERNATES)

LATEST = dict(
    fy26="FY2025-26 (released 23 Apr 2026): revenue $20,158M / ₹1,78,650 crore; profit ₹29,474 crore ($3,313M); "
         "328,594 employees (31 Mar 2026)",
    q2fy27="Q2 FY2026-27 (released 23 Oct 2026): revenue $5,145M / ₹49,244 crore; profit ₹7,838 crore ($817M); "
           "332,542 employees (30 Sep 2026); FY27 guidance 1%-2% cc",
    mcap="≈ ₹4.43 lakh crore ≈ $47.4B on 28 Dec 2026 (4,055,591,723 shares x NSE close ₹1,093.30; ECB ₹93.50/$); "
         "Business Standard showed ₹4,39,138 crore on 24 Dec 2026 (second-hand)",
)

TIME_SENSITIVE = {
    "Q3 FY27": "Infosys's Q3 FY2026-27 results usually come in mid-January - very likely BEFORE the 25 Jan 2027 air date "
               "(date not announced in anything read today). On the voice day, check Infosys's 6-K / press release; if out, "
               "either update the 'today' figures with their release date or keep Q2 labelled 'as of 30 Sep 2026'.",
    "market value": "Price-based: re-read the NSE close on build day (bhavcopy) and recompute with the latest share count; "
                    "keep the date on screen. The rank among Indian companies is NOT stated (last reputable: exited the "
                    "top 10 on 13 Feb 2026, BT).",
    "rates": "₹93.50/$ is the ECB cross of 28 Dec 2026: use it only for Dec 2026 ₹ figures. Infosys's own $ figures need "
             "no conversion. 1981 and 1993 conversions use FRED monthly averages and are labelled 'at the time'.",
}

LEFT_OUT = """
- "US$250" starting capital (Infosys overview page, Forbes India snippet; seen only second-hand). It conflicts with
  ₹10,000: at July 1981's ₹8.91/$ (FRED), ₹10,000 ≈ $1,123, which matches Computerworld's "$1,000 investment" (2006), not
  $250. The film uses ₹10,000 in Sudha Murty's own account (BT, 15 Mar 2024) and never says "$250". If a dollar figure is
  needed: "about $1,100 at the time" (COMPUTED), never as Infosys's own number.
- "Loan" vs "investment": BT's text calls the ₹10,000 a loan; Sudha Murty's quoted words call it her "only investment" and
  a risk she was ready to "write off". Say "the ₹10,000 came from Sudha Murty's savings", not "loan", not "gift".
- Folklore about the ₹10,000 (hidden in a tin, gold pledged, money "hidden from him"): blogs only - dropped.
- Where Infosys began: the 20-F says incorporated in Pune; Murthy (AR 2000) says its registered office was N. S.
  Raghavan's house in Matunga (Mumbai); Computerworld puts the 1980s office in a converted residence in Jayanagar,
  Bangalore. Say "registered in Pune in July 1981" and "in Bangalore by 1983"; do not stage a specific house.
- The founders' sale talk is dated 1990 (Forbes India 2009; Business Standard 2011 snippet) - no reputable "1989"
  account found. Head-counts ("five of six", "six of seven") and Murthy's exact words at that meeting: blogs only - out.
- 1993 IPO: who rescued it differs. BT (2011): Morgan Stanley "picked up 13 per cent"; Forbes India (2015, Nemish Shah):
  Enam took Infosys public and had to convince investors. "Morgan Stanley Asset Management", "price stabilise", "bailed
  out", "underwriters devolved" - not in any reputable source read today. Say "the issue was undersubscribed and scraped
  through after Morgan Stanley picked up 13% (Business Today, 2011)". The ₹ size of the IPO was not found in any reputable
  source; Infosys's own SEC filings give "$4.4 million" (≈ ₹13.2 crore COMPUTED at FRED's Feb 1993 rate - label it).
  "Rs 90 crore raised" (Forbes India snippet) contradicts Infosys's filing - dropped. The ₹145 opening price is from
  Infosys's FAQ, second-hand: words only, labelled.
- FY1993 revenue: not found in any reputable source. Second-hand: FY1992 ₹8.66 crore (Deccan Herald 2018), FY1994 ₹28.89
  crore (Business Standard 2004). The film uses FY1994 = $9.5 million (Infosys's 1999 prospectus, restated, unaudited).
- The 1994 bonus (1:1) comes from Infosys's investor FAQ seen only in a search snippet. It is consistent with BT 2011's
  "a little over Rs 4 crore" for 100 IPO shares (needs 12,800 shares by 2011). Kept, flagged. Aggregator figures (₹13.8
  crore in 2023, ₹18.36 crore in 2024, ₹14.56 crore) and the 17,064-share count: not reputable - out.
- ESOP crorepati counts: India Today's Nov 1999 figures (412 crorepatis, 97 dollar millionaires among 4,782 staff) are
  seen only through BT 2024, which does not date them firmly. Infosys's own "around 270 dollar-equivalent millionaires"
  (11 Apr 2000) is the film's number. "Over 2,000 employees" made millionaires (Forbes India snippet) - unclear date and
  definition - out. Wharton's line "the first Indian company to offer employee stock options" is the article's own claim;
  Infosys itself says "one of the first" - use "one of the first".
- "First Indian company on Nasdaq": Infosys's own words are "the first India-registered company to be listed on a stock
  exchange in the United States" (AR 1999). Use that wording (it is wider than Nasdaq). Day-one ADS gain figures: not
  found in a reputable source; the filings show March 1999 low $37.375 vs the $34 offer - "it never dipped below its offer
  price that month".
- Data Basics Corporation as first client (1981) and the 1983 move to Bangalore: Infosys's history page, second-hand;
  Murthy's 2000 note confirms Bangalore in 1983. Optional, words only.
- Controller of Capital Issues and IPO pricing before 1992: Business Standard interview (24 Jul 2026) seen only as a
  snippet; years differ between sources (1991 vs 1992) - out.
- Murthy's 70-hour remark, "wrongly idealistic", his views on politics or on family members in public office, the 2014
  and later founder share sales, the Infosys-Finacle/Panaya details, the DOJ H-1B investigation (20-F, unresolved) and the
  Oct 2026 US labour-certification statement: out (not about how Infosys was built; unresolved matters; living people).
- Market-cap rank today: no reputable dated source after 13 Feb 2026 ("exited the top 10", BT). Not said. Aggregator
  quote pages (Angel One, Dhan, Kotak Neo, companiesmarketcap): out.
- Inflation-adjusted ₹10,000: no sourced deflator read today - out. All money is nominal.
- Vishal Sikka's own reasons ("drumbeat of distractions"), the board's statement blaming a founder, and any founder's
  reply: out. If used at all, ONE plain sentence (CARE).
"""

CARE = """
LIVING PEOPLE. N. R. Narayana Murthy, Nandan Nilekani, S. Gopalakrishnan, S. D. Shibulal, K. Dinesh, N. S. Raghavan, Ashok
  Arora, Sudha Murty and every executive named: Infosys roles, dates and their OWN published words only (quotes above, with
  dates). No adjectives of praise ("visionary", "legend", "father of Indian IT"), no claims about character, wealth or
  family beyond the record. Founders' 1999 stakes may be shown only as the prospectus printed them (incl. family).
POLITICS: NONE. Some people named here later held public office (e.g. Nilekani was founding chairman of UIDAI, per the
  2026 20-F): mention only their Infosys roles and, for Sudha Murty, only her own 2024 account of the ₹10,000. 1991 is "the 1991 economic reforms / liberalisation" - no ministers, parties or
  governments credited. No government photos (GODL-licensed, ministers in frame).
THE ₹10,000. "Sudha Murty gave ₹10,000 from the ₹10,250 she had (her account, 2024)". It was the seed money, not the cause
  of success: the film must not imply ₹10,000 "became" ₹1.79 lakh crore by itself. Nominal money, said on screen.
THE IPO NUMBERS. The ₹9,500 -> ≈₹11.2 crore line is COMPUTED, price only, excludes dividends, taxes and costs, uses a
  second-hand 1994 bonus, and is survivorship: say "one of the few that did this; most 1993 IPOs did not". Pair it with
  the 2021 -> 2026 fall (from $100B to ≈$47B) so no viewer reads a promise. On screen: "Past returns do not predict future
  returns. For education only. Not investment advice." Never "should have bought", never a price target, never a view on
  Infosys shares today.
THE 2017 DISPUTE. Recommendation: one plain dated sentence at most (DISPUTE_2017_SENTENCE), sourced to Infosys's own
  notices (18 and 24 Aug 2017) and CNBC (24 Aug 2017). No names of who blamed whom, no pay or severance figures, no
  commentary. It belongs to the governance beat as "governance was tested", then move on. Leaving it out is acceptable
  if the governance chapter does not claim Infosys was flawless.
GOVERNANCE WORDING. "One of the first Indian companies to report under US accounting rules (from fiscal 1995)", "quarterly
  audited results from fiscal 1998" - Infosys's own words. Never "the first", never "the most ethical", never "clean".
NO HERO WORSHIP. Many hands: seven founders, the employees (270 dollar millionaires by 2000), bankers, clients, reforms,
  timing. The founders' choice to exclude themselves from the stock options is told as a fact from the annual report, not
  as sainthood.
PHOTOS. Right building, right person, dated; no Infosys logo as artwork; CC BY-SA photos keep their licence and credit;
  the repo's infosys_pyramid_bangalore.jpg is titled only "pyramid" on Flickr - confirm the Flickr page places it at
  Infosys Electronics City before labelling it so (Infosys Mysore also has a pyramid). No AI images of real people or
  places; drawn documents quote only real words and are listed as recreations.
UNITS. ₹ with lakh/crore first; US$ in brackets with the source rate and date. "Employees" (328,594) vs "IT professionals"
  (480 in FY1994) are different measures - label the 1994 figure "about 480 IT professionals". Offers (87,286) are not
  hires.
"""

STORY = """
Hook + six chapters, ~1,300-1,600 words, facts only from this file. Spine: an idea that sounds simple - do the work in
India, sell it to the world, and share the company with the people who build it - and the twelve hard years before it
looked like anything.

HOOK (<= 45 s). Frame 0, a true-scale contrast as TIME: a stopwatch. "In 1981, Infosys began with ₹10,000 from Sudha
Murty's savings. In 2025-26, Infosys took in ₹10,000 of revenue every 0.18 seconds." (₹1,78,650 crore a year, ≈ $20.2B;
nominal.) Then the second contrast: 7 founders -> 3,28,594 employees. Promise: how a company with no telephone line and no
computer licence got here, what it did that others did not, and what you can and cannot copy. OPEN LOOP A: "Nine years
in, the founders nearly sold the whole thing. For how much?" (pays ch. 1 end). OPEN LOOP B: "Its share sale almost bombed
- so what happened to someone who bought 100 shares?" (pays ch. 2 / ch. 5). OPEN LOOP C: "And by 2000, about 270 of its
employees were dollar millionaires. The founders had made sure they themselves were not in that plan." (pays ch. 4).

1. THE START (1981-1990). 2 July 1981: Infosys Consultants Private Limited, registered in Pune; seven founders (names on
   screen, no portraits needed). The ₹10,000 from the ₹10,250 Sudha Murty had - "I took a little bit of risk" (2024).
   The licence years, in Murthy's words (Wharton, 2001): a year for a telephone, two years for a licence to import a
   computer; "we collected advances from our customers" (2006); "the first ten years ... interminable and frustrating ...
   we were floundering". PAY LOOP A: 1990, an outside offer of $1 million; the others wanted to sell; Murthy offered to
   buy them out without the money (Forbes India, 2009). They stayed. Loop: "Then, in 1991, the rules changed."

2. THE DOOR OPENS (1991-1993). The 1991 reforms - "the lifeboat that rescued Infosys" (Murthy, 2001), no politics. Feb
   1993: the IPO at ₹95 (₹10 + ₹85 premium) - "almost bombed", investors thought the premium "too high for an obscure
   company"; undersubscribed; scraped through after Morgan Stanley picked up 13% (BT 2011; Forbes India 2015 adds that the
   banker had to convince investors). It raised about $4.4 million (≈ ₹13 crore at the time). Listed June 1993. Plant LOOP
   B's answer for later. Loop: "With the money came land: five acres in Electronics City."

3. THE MODEL (1993-2004). The Global Delivery Model in plain words, then Infosys's own sentence (2004): split the project;
   most of it done in India (68% of billed months in FY2004), some at the client's site. Revenue bars: $9.5M (FY1994) ->
   $121M (FY1999) -> $1,062.6M (FY2004: past $1 billion, 23 years after the start - and employees shared a one-time
   incentive of about $23 million for it, 20-F 2004). Most of it from North America (82% in FY1999). Y2K, honestly: 23% of revenue in FY1998, 6% by FY2000 -
   it helped, then faded. 11 Mar 1999: Nasdaq, $34 per ADS, "the first India-registered company to be listed on a stock
   exchange in the United States"; $70.38M raised; it never traded below its offer price that month. (NYSE since 12 Dec
   2012.) Loop: "But the biggest idea was not about clients. It was about who owned the company."

4. SHARING OWNERSHIP AND OPENING THE BOOKS - pays LOOP C. 1994: one of India's first employee stock option plans: shares at
   ₹100, well below market, five-year vesting; the founders "voluntarily excluded themselves" (AR 2001). By 11 Apr 2000:
   "around 270 dollar-equivalent millionaires in our workforce" (Nilekani and Murthy's letter); attrition 9.2%; by March
   2001, 9,767 of its 9,831 employees had been offered options (grid: 99 of 100 lit). Disclosure beyond the rules: US
   accounting reports from fiscal 1995, quarterly audited results from fiscal 1998 - "one of the first". 184,000 people
   applied in FY2000 for 2,050 places. Loop: "Then it got very big - and the hard part changed."

5. SCALE, AND STUMBLES. Campus: one 160,000 sq ft building on five acres (1999) -> 6.5 million sq ft on ~108 acres (2026).
   5.9 million job applications in FY2026. Governance tested: optional ONE sentence on August 2017 (CARE). Market value:
   $100 billion on 24 Aug 2021 (the 4th Indian firm to get there) -> about ₹4.4 lakh crore (≈ $47B) on 28 Dec 2026, out
   of the top 10 by Feb 2026. PAY LOOP B: 100 IPO shares (₹9,500) became 1,02,400 shares through bonuses and a split;
   at ₹1,093.30 (28 Dec 2026) ≈ ₹11.2 crore, price only, COMPUTED - and in the same breath: most 1993 IPOs did not do
   this, and this share fell about 35% between 16 Jan and 28 Dec 2026. Loop: "So what can anyone actually take from this?"

6. TODAY, AND WHAT YOU CAN (AND CAN'T) COPY. Today: FY2025-26 revenue $20,158M / ₹1,78,650 crore, profit ₹29,474 crore,
   3,28,594 employees; latest quarter (Jul-Sep 2026): $5,145M, 3,32,542 employees, growth guidance cut to 1-2%. LESSONS
   (usable): (1) share ownership with the people who build the value; (2) patience - twelve years to the IPO, twenty-three
   to $1 billion; (3) open books build trust - and trust is capital; (4) sell a skill to a bigger market. LIMITS (honest):
   timing - 1991 reforms, Y2K, the internet boom; survivorship - most 1981 start-ups did not become Infosys; a seven-person
   founding team of engineers; and big companies stumble too. "Past returns do not predict future returns. Not investment
   advice." END: pull back to the stopwatch and the seven dots, now inside 3,28,594.
"""

PHOTOS = """
Freely licensed leads only (CC BY, CC BY-SA, CC0, public domain). Nothing was downloaded. Openverse answered 429 today:
run tools/fetch_photo.py searches on build day ("Infosys Bangalore", "Infosys Mysore", "Electronics City Bangalore").
tools/fetch_photo.py accepts only CC BY / CC0 / PDM: the CC BY-SA files below need the film agent's care (credit + same
licence for the photo) or a non-SA alternative. Commons pages read 29 Dec 2026 (READ*).
ALREADY IN THE REPO (credited, reusable):
- assets/photos/infosys_pyramid_bangalore.jpg - "pyramid", rajagopal_rajeev, CC BY 2.0,
  https://www.flickr.com/photos/25185529@N00/8497356502 - glass pyramid over a pool (used in 054/107). CHECK the Flickr
  page says Infosys Electronics City before captioning (see CARE).
- assets/photos/nasdaq_marketsite_wall.jpg - "Nasdaq Take 4", bfishadow, CC BY 2.0,
  https://www.flickr.com/photos/61368956@N00/3099537747 (a later photo, not 1999; 107 used it - prefer a crop/new framing).
- assets/photos/nyse_facade_flag.jpg (goetzihh, CC BY 2.0, https://www.flickr.com/photos/23780205@N06/2889345376) and
  nyse_facade_wall_street.jpg (wwward0, CC BY 2.0, https://www.flickr.com/photos/15802578@N00/50341589118) - for the 2012
  NYSE move.
- assets/photos/bse_building_mumbai.jpg, dalal_street_mumbai.jpg (Niyantha, CC BY 2.0) - for the 1993 listing (later photos).
INFOSYS ELECTRONICS CITY, BENGALURU (Category:Infosys_Bangalore, 51 files):
- https://commons.wikimedia.org/wiki/File:Infosys_Corporate_Block_(4910658547).jpg - Ashwin Kumar (Flickr ashwinkumar,
  https://www.flickr.com/photos/ashwinkumar/4910658547/), CC BY-SA 2.0, 15 Aug 2010, 3264x1840.
- https://commons.wikimedia.org/wiki/File:Infosys_@_Night_(4649946447).jpg - Ashwin Kumar, CC BY-SA 2.0, 26 May 2010,
  2592x1728 (geotagged at Electronics City; phone photo - check sharpness).
- https://commons.wikimedia.org/wiki/File:InfosysHQFrontView.jpg - Sundar (en.wikipedia), CC BY-SA 3.0 / GFDL, 2 Apr 2005,
  1024x768, "Entrance to Infosys' office in Bengaluru" (HQ, Electronics City).
- https://commons.wikimedia.org/wiki/File:Infosys_Bangalore_-04.jpg - Ashlyak (ml.wikipedia), CC BY-SA 3.0 (multi-licence),
  2080x1544, uploaded 6 Apr 2011 (EXIF date 2004 unreliable).
- More in https://commons.wikimedia.org/wiki/Category:Infosys_Bangalore (e.g. "Infosys Convention Center (4837700023).jpg",
  "Infy Pyramid 40.jpg", the "Infosys (49106...).jpg" Flickr set by Ashwin Kumar) and Category:Infosys_Bangalore_pyramid
  (8 files) - read each file page for licence before use.
INFOSYS MYSORE (training campus; label as Mysuru, not Bengaluru):
- https://commons.wikimedia.org/wiki/File:Infosys_Mysore_Campus.jpg - L'Astorina, CC BY 4.0, 25 Jul 2016, 4160x3120,
  "Library Building at Infosys campus in Mysore" (CC BY: simplest licence of the set).
- https://commons.wikimedia.org/wiki/File:GEC-2_(4910634829).jpg - Ashwin Kumar, CC BY-SA 2.0, 14 Aug 2010, 3264x1840,
  "Infosys Global Education Center - 2, Mysore".
N. R. NARAYANA MURTHY (Category:N._R._Narayana_Murthy, 19 files; most others are government photos - avoid):
- https://commons.wikimedia.org/wiki/File:31._ISC-Symposium-N.R._Narayana_Murthy-HSGN_028-01586.jpg - Universitätsarchiv
  St.Gallen (HSGN 028/01586), CC BY-SA 4.0, 2001, 1400x2100 portrait - closest to the film's era.
- https://commons.wikimedia.org/wiki/File:Narayana_Murthy_CIF.JPG - Ps482207, CC BY-SA 4.0, 2014 (award gala, Toronto),
  5184x3456 - award context: crop to the person, no award text implying endorsement.
- https://commons.wikimedia.org/wiki/File:Nagavara_Ramarao_Narayana_Murthy.jpg - Rupeshsarkar, CC BY-SA 4.0, 13 Apr 2015,
  1600x1200 (in front of a cinema in Ahmedabad: check posters in the background).
NANDAN NILEKANI (Category:Nandan_Nilekani, 10 files; government/UIDAI photos - avoid):
- https://commons.wikimedia.org/wiki/File:Nandan_M._Nilekani.jpg - World Economic Forum (photo E.T. Studhalter, Flickr
  https://www.flickr.com/photos/15237218@N00/374705745), CC BY-SA 2.0 (VRT ticket), 25 Jan 2007, 533x800 (small; metadata
  says "No resale, no archive" - flag to the owner; use small or skip).
- "Maria Bartiromo @ World Economic Forum Annual Meeting Davos 2008.jpg" (same category; WEF, likely CC BY-SA 2.0 - read the
  page; another person in frame - crop or skip).
1980s / 1990s COMPUTING (generic, never captioned as Infosys's own machine):
- https://commons.wikimedia.org/wiki/File:IBM_PC_5150.jpg - Boffy b, CC BY-SA 3.0 (also GFDL), 962x708 - "a personal
  computer of 1981" (an American PC: label it so). No free photo of an Indian 1980s office or of Infosys's first computer
  was found today; search on build day ("India office 1980s computer", "telephone exchange India 1980s").
DO NOT USE: Infosys logos as artwork; government photos of Murthy/Nilekani with ministers (GODL-India licence, politics);
"Russian President during a visit to the Infosys company.jpg" and "Gov. Malloy Announces Infosys..." (politicians);
press/agency photos (rights not free); any AI image of real people, the campus, or 1981.
"""
# ===================================================================================================================
# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================
# ===================================================================================================================

# =====================================================================================================================
# ============ THE FILM BLOCK (stage 1, 29 Dec 2026): every on-screen and spoken number, computed and asserted ===========
# ============ (later stages: never edit this block; add yours below it, above the `__main__` line) ==================
# =====================================================================================================================
import math as _math


def grp(n):
    """Indian digit grouping: 328594 -> '3,28,594'; 102400 -> '1,02,400'; 9500 -> '9,500'"""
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
    """₹ with Indian grouping: inr(10000) -> '₹10,000'"""
    return "₹" + grp(n)


def usd(n):
    """US$ with Western grouping: usd(1100) -> '$1,100'"""
    return "$" + f"{int(round(n)):,}"


assert grp(328594) == "3,28,594" and grp(102400) == "1,02,400" and grp(9500) == "9,500" and grp(178650) == "1,78,650"
assert inr(10250) == "₹10,250" and usd(1100) == "$1,100" and grp(37500) == "37,500" and grp(5884480) == "58,84,480"

# ------------------------------------------------------------------ dated labels (source lines on screen; short forms)
NOMINAL = "NOMINAL ₹ · NOT ADJUSTED FOR INFLATION"
NOMINAL_ALL = "ALL ₹ FIGURES NOMINAL"
COMPUTED = "COMPUTED"
RECREATION = "RECREATION · ONLY THE PUBLISHED WORDS"
ILLUSTRATION = "ILLUSTRATION"
NOT_ADVICE = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
NOT_AFFILIATED = "NOT AFFILIATED WITH INFOSYS"
DISCLAIMER = NOT_ADVICE + " · " + NOT_AFFILIATED
PAST_RETURNS = "PAST RETURNS DO NOT PREDICT FUTURE RETURNS"
SRC_SUDHA = "SUDHA MURTY'S OWN ACCOUNT · BUSINESS TODAY · 15 MAR 2024"
SRC_SUDHA_SHORT = "HER ACCOUNT · BUSINESS TODAY · 15 MAR 2024"
SRC_FY26 = "INFOSYS RESULTS FOR FY2025-26 · 23 APR 2026"
SRC_20F = "INFOSYS 20-F · FILED 15 JUN 2026"
SRC_20F_EMP = "EMPLOYEES AT 31 MAR 2026 · INFOSYS 20-F"
SRC_KW = "N. R. NARAYANA MURTHY · WHARTON TALK · 20 MAY 2001"
SRC_CW = "N. R. NARAYANA MURTHY · COMPUTERWORLD · 1 AUG 2006"
SRC_AR2000 = "MURTHY'S NOTE 'ADIEU, NSR' · ANNUAL REPORT · 11 APR 2000"
SRC_F1 = "INFOSYS PROSPECTUS (NASDAQ) · 11 MAR 1999"
SRC_FI09 = "FORBES INDIA'S ACCOUNT · 5 JUN 2009"
SRC_BT11 = "BUSINESS TODAY · 9 JAN 2011"
SRC_FI15 = "FORBES INDIA (NEMISH SHAH'S ACCOUNT) · 2 FEB 2015"
SRC_FRED81 = "AT ₹8.91 PER $ · JUL 1981 AVERAGE · FRED · COMPUTED"
SRC_FRED93 = "AT ₹30.04 PER $ · FEB 1993 AVERAGE · FRED · COMPUTED"
SRC_MCAP = "AS OF 28 DEC 2026 · COMPUTED FROM THE NSE CLOSE AND THE SHARE COUNT"
SRC_Q2 = "QUARTER TO SEP 2026 · INFOSYS · 23 OCT 2026"
FY26_LABEL = "FY2025-26 · YEAR TO 31 MAR 2026"

# ------------------------------------------------------------------ the unit
UNIT_DOT = "ONE DOT = ONE PERSON"
DOT_GROUPS = FOUNDERS_N                                          # 1B: one block per founder (TRUE_SCALE: "46,942 dots behind each founder")
DOT_N = FY26["employees"]                                        # 3,28,594 dots in all
DOT_G_N = DOT_N // DOT_GROUPS                                    # 46,942 a block
DOT_G_COLS, DOT_G_ROWS = 91, 516                                 # a block: 91 x 516 cells, the last row cut short
DOT_G_EMPTY = DOT_G_COLS * DOT_G_ROWS - DOT_G_N                  # 14 cells left empty per block
assert DOT_G_N * DOT_GROUPS == DOT_N and DOT_G_N == employees_per_founder == 46_942
assert DOT_G_EMPTY == 14 and DOT_G_COLS * (DOT_G_ROWS - 1) < DOT_G_N
DOT_HEADS = "ONE CORAL DOT ABOVE EACH BLOCK = A FOUNDER"

# ------------------------------------------------------------------ 1A: THE HOOK (frame 0): ₹10,000 then vs every 0.18 s
SEED_S = inr(SEED_RS)                                            # ₹10,000
HOOK_YEAR = str(FOUNDED.year)                                    # 1981
HOOK_L_SUB = "SUDHA MURTY · HER SAVINGS"                # (rule 5: not the spoken 'from Sudha Murty's savings')
SECS_S = f"{seconds_per_seed:.2f} s"                             # 0.18 s
assert SECS_S == "0.18 s" and seconds_per_seed < 0.2             # the voice: "in under a fifth of a second"
PER_SEC_S = inr(round(rev_per_second, -1))                       # ₹56,650 a second (FY26 average)
assert PER_SEC_S == "₹56,650"
FY26_REV_CR_S = inr(FY26["rev_rs_crore"]) + " CRORE"             # ₹1,78,650 CRORE
assert FY26_REV_CR_S == "₹1,78,650 CRORE"
HOOK_R_HEAD = "FY2025-26"
HOOK_R_SUB = "₹10,000 OF REVENUE, ON AVERAGE, EVERY"
HOOK_R_NOTE = f"{FY26_REV_CR_S} IN THE YEAR = {PER_SEC_S} A SECOND"
WATCH_LABEL = "WHILE YOU WATCH · AT THE FY2025-26 AVERAGE"


def watch_rs(t):
    """1A's counter: whole ₹10,000 steps taken in at the FY2025-26 average rate in t seconds (never an in-between value:
    every value shown is n x ₹10,000, n = floor(t / 0.1765))"""
    n = int(max(0.0, t) / seconds_per_seed)
    return n * SEED_RS


assert watch_rs(1.0) == 50_000 and watch_rs(10.0) == 5_60_000 and watch_rs(0.1) == 0

# ------------------------------------------------------------------ 1B: seven founders vs 3,28,594 employees (one scale)
FOUNDERS_S = str(FOUNDERS_N)                                     # 7
EMP26_S = grp(FY26["employees"])                                 # 3,28,594
assert EMP26_S == "3,28,594" and FY26["employees"] == EMPLOYEES["FY2026"]
PER_FOUNDER_S = "≈ " + grp(employees_per_founder) + " FOR EVERY FOUNDER"   # ≈ 46,942
assert employees_per_founder == 46_942

# ------------------------------------------------------------------ 1C: the question (a phone line took a year), copyable?
PHONE_WAIT_S = f"{WAIT_TELEPHONE_YEARS} YEAR"                    # 1 YEAR
PHONE_HEAD = "A TELEPHONE CONNECTION"
COPY_CARDS = ("YOU CAN COPY", "YOU CAN'T COPY")                # flaps, opened in chapter VI

# ------------------------------------------------------------------ 1D: the three open questions (answered later)
LOOP_A = ("A", "1990 · AN OFFER TO SELL", "PRICE: $ ?", "OPENS AT STOP II")          # line 6; answered lines 29-33
LOOP_B = ("B", "1993 · THE PUBLIC ISSUE", "100 SHARES → ₹ ?", "OPENS AT STOP VI")     # line 7; answered lines 85-89
LOOP_C = ("C", "BY APRIL 2000", "DOLLAR MILLIONAIRES", "OPENS AT STOP V")             # lines 8-9; answered lines 71-75
assert NEAR_SALE["year"] - FOUNDED.year == 9                    # "nine years in"
assert IPO_LOT_SHARES == 100                                    # "a hundred shares"
MILLIONAIRES_S = "≈ " + str(DOLLAR_MILLIONAIRES_APR2000)        # ≈ 270 ("about 270"; their word: "around")
FOUNDERS_OUT_S = "FOUNDERS: OUTSIDE THE PLAN"                   # 1999 prospectus: "not eligible"; AR 2001: excluded themselves
ROUTE = [("I", "THE START"), ("II", "THE WAIT"), ("III", "THE ISSUE"), ("IV", "THE MODEL"), ("V", "THE SHARE"),
         ("VI", "TODAY")]

# ------------------------------------------------------------------ 1E: registered 2 Jul 1981, Pune; the seven founders
REG_DAY = "2 JUL"
REG_YEAR = str(FOUNDED.year)
REG_PLACE = "PUNE"
REG_NAME = "INFOSYS CONSULTANTS PVT. LTD."                       # FIRST_NAME, abbreviated (the voice says it in full)
assert FIRST_NAME == "Infosys Consultants Private Limited" and FOUNDED == date(1981, 7, 2)
SRC_REG = "INFOSYS 20-F · INCORPORATED 2 JULY 1981, PUNE"
NAMES = ["N. R. NARAYANA MURTHY", "NANDAN M. NILEKANI", "N. S. RAGHAVAN", "S. GOPALAKRISHNAN", "K. DINESH",
         "S. D. SHIBULAL", "ASHOK ARORA"]                        # FOUNDERS order; Arora SECOND (later lists)
assert [n.split(".")[-1].split()[-1] for n in NAMES[:6]] == [f[0].split()[-1].upper() for f in FOUNDERS[:6]]
NAMES_NOTE = "SIX NAMES AS IN THE 1999 PROSPECTUS · ASHOK ARORA AS IN LATER LISTS"

# ------------------------------------------------------------------ 1F: ₹10,250 -> ₹10,000 (40 of 41 squares of ₹250)
HAD_S = inr(SUDHA_HAD_RS)                                       # ₹10,250
GAVE_S = inr(SEED_RS)                                           # ₹10,000
SQUARE_RS = 250                                                 # one square of the strip = ₹250
SQ_N, SQ_GAVE = SUDHA_HAD_RS // SQUARE_RS, SEED_RS // SQUARE_RS
assert SQ_N * SQUARE_RS == SUDHA_HAD_RS and SQ_GAVE * SQUARE_RS == SEED_RS and (SQ_N, SQ_GAVE) == (41, 40)
LEFT_S = inr(SUDHA_HAD_RS - SEED_RS)                            # ₹250 (arithmetic)
SHARE_S = f"{seed_share_of_savings:.1%}"                        # 97.6%
assert SHARE_S == "97.6%"
UNIT_SQ = "ONE SQUARE = ₹250"
QUOTE_SRC = "SUDHA MURTY · INDIA TODAY CONCLAVE · 15 MAR 2024 (BUSINESS TODAY)"
WRITE_OFF_S = "READY TO WRITE IT OFF · HER WORDS, 2024"         # paraphrase of "I assumed I will write off ..."
USD81 = round(SEED_USD_1981, -2)                                # $1,100 ("about eleven hundred dollars at the time")
assert USD81 == 1_100 and abs(SEED_USD_1981 - 1_123) < 1
USD81_S = "≈ " + usd(USD81)
NEXT_I = "NEXT: II · THE WAIT"

# ------------------------------------------------------------------ the voice's figures for chapters II-VI (asserted now;
# later stages lay them out and add their own on-screen strings in their blocks)
assert 1983 - FOUNDED.year == 2                                  # line 18 "By 1983 ... Bengaluru" (Murthy, AR 2000)
assert (1990 - 1981, 1991 - 1981) == (9, 10)                     # line 22 Dinesh / Shibulal "for about a decade"
assert (WAIT_TELEPHONE_YEARS, WAIT_COMPUTER_LICENCE_YEARS, WAIT_FOREX_DAYS) == (1, 2, 15)   # lines 24-26
assert NEAR_SALE["offer_usd"] == 1_000_000                       # line 30 "one million dollars"
ISSUE_S = inr(IPO_PRICE_RS)                                      # ₹95 (line 38)
PAR_S, PREM_S = inr(IPO_PAR_RS), inr(IPO_PREMIUM_RS)             # ₹10 + ₹85 (line 39)
PRICE_X_PAR = IPO_PRICE_RS / IPO_PAR_RS                          # 9.5 times face value
ISSUE_USD = round(ipo_price_usd_1993)                            # "about three dollars a share" (line 40)
assert ISSUE_USD == 3 and abs(ipo_price_usd_1993 - 3.16) < 0.01 and PRICE_X_PAR == 9.5
MS_PCT_S = f"{MORGAN_STANLEY_PCT}%"                              # 13% (line 43, BT 2011)
IPO_USD_S = "$4.4 MILLION"                                       # line 45
assert IPO_GROSS_USD == 4.4e6
IPO_RS_S = f"≈ ₹{IPO_GROSS_RS / CRORE:.1f} CRORE"                # ≈ ₹13.2 CRORE ("around thirteen crore", COMPUTED)
assert IPO_RS_S == "≈ ₹13.2 CRORE" and round(IPO_GROSS_RS / CRORE) == 13
LOT_COST_S = inr(IPO_LOT_COST_RS)                                # ₹9,500 (line 47)
LAND_ACRES = CAMPUS["hq_1999_acres"]                             # about five acres (line 48), bought 1993
assert LAND_ACRES == 5 and CAMPUS["land_bought"] == 1993
OFFSHORE_S = f"{OFFSHORE_SHARE_FY2004:.0%}"                      # 68% ("about two thirds", line 53; FY2004 on screen)
assert abs(OFFSHORE_SHARE_FY2004 - 2 / 3) < 0.02
NA99_S = f"{NORTH_AMERICA_SHARE['FY1999']:.0%}"                  # 82% (line 54)
assert NA99_S == "82%"
REV94_S, REV98_S, REV99_S = "$9.5M", "$68M", "$121M"             # lines 55-58 (FY1994 unaudited, restated)
assert (round(REVENUE_USD_M[1994], 1), round(REVENUE_USD_M[1998]), round(REVENUE_USD_M[1999])) == (9.5, 68, 121)
assert (EMPLOYEES["FY1994"], 2_200) == (480, 2_200)              # line 57 "about 480 to about 2,200" IT professionals
Y2K_PEAK_S, Y2K_FY00_S = f"{Y2K_SHARE['FY1998']:.1%}", f"{Y2K_SHARE['FY2000']:.1%}"   # 23.3% -> 6.3% (lines 60-61)
assert round(Y2K_SHARE["FY1998"] * 4, 1) == 0.9 and round(Y2K_SHARE["FY2000"] * 100) == 6   # "nearly a quarter", "about 6%"
ESOP_PRICE_S = inr(ESOP_1994["price_rs"])                         # ₹100, five-year vesting (line 64)
assert ESOP_1994["vesting_years"] == 5 and not ESOP_1994["founders_eligible"]
NASDAQ_PRICE_S = f"${NASDAQ['price_usd']:.0f}"                   # $34 per ADS (line 70)
NASDAQ_RAISED_S = "≈ $70 MILLION"                                # $70.38M (line 70)
assert round(NASDAQ["raised_usd"] / 1e6) == 70 and NASDAQ["mar1999_low"] > NASDAQ["price_usd"]
ATTRITION_S = f"{ATTRITION_FY2000:.1%}"                          # 9.2% (line 73)
assert ATTRITION_S == "9.2%"
OPTIONS_S = f"{grp(EMPLOYEES_OFFERED_OPTIONS_MAR2001)} OF {grp(EMPLOYEES['FY2001'])}"   # 9,767 OF 9,831 (line 74)
assert round(options_offered_share * 100) == 99                  # "ninety-nine of every hundred"
assert REVENUE_USD_M[2004] > 1_000 and years_to_billion == 23    # line 76
BONUS_S = "≈ $23 MILLION"                                        # line 77 (one-time incentive, FY2004)
assert 2026 - 2004 > 20                                          # line 78 "more than twenty years on"
MCAP21_S = "$100 BILLION"                                        # line 79 (24 Aug 2021, BT; the 4th Indian firm)
assert MCAP_100B_2021["rank_100b"] == 4
FY26_REV_LK_S = f"≈ ₹{FY26['rev_rs_crore'] / LAKH:.2f} LAKH CRORE"   # ≈ ₹1.79 LAKH CRORE ("nearly 1.8", line 80)
assert FY26_REV_LK_S == "≈ ₹1.79 LAKH CRORE" and round(FY26["rev_rs_crore"] / LAKH, 1) == 1.8
FY26_USD_S = f"${FY26['rev_usd_m'] / 1e3:.1f} BILLION"           # $20.2 BILLION
PROFIT_S = "≈ ₹29,500 CRORE"                                     # line 81 (₹29,474 crore)
assert round(FY26["profit_rs_crore"], -2) == 29_500
GUIDE_S = "1%–2%"                                                # line 82 (FY27 guidance, cc; released 23 Oct 2026)
assert Q2FY27["guidance"].startswith("1%-2%")
MCAP26_S = f"≈ ₹{MCAP_28DEC26_RS / LAKH_CRORE:.2f} LAKH CRORE"    # ≈ ₹4.43 LAKH CRORE ("about 4.4", line 83)
MCAP26_USD_S = f"≈ ${MCAP_28DEC26_USD / B:.1f} BILLION"          # ≈ $47.4 BILLION (ECB ₹93.50/$)
assert MCAP26_S == "≈ ₹4.43 LAKH CRORE" and MCAP_28DEC26_USD / MCAP_100B_2021["usd"] < 0.5   # "less than half that peak"
LOT_SHARES_S = grp(IPO_LOT_SHARES_NOW)                            # 1,02,400 (line 86)
LOT_VALUE_S = f"≈ ₹{IPO_LOT_VALUE_NOW / CRORE:.1f} CRORE"         # ≈ ₹11.2 CRORE (line 87, price only, COMPUTED)
assert LOT_SHARES_S == "1,02,400" and LOT_VALUE_S == "≈ ₹11.2 CRORE" and 2 ** 10 == IPO_LOT_SHARES_NOW // IPO_LOT_SHARES
DROP26_S = f"≈ {price_drop_2026:.0%}"                             # ≈ 35% (16 Jan -> 28 Dec 2026, line 89)
assert DROP26_S == "≈ 35%"
assert (years_to_ipo, years_to_billion) == (12, 23)              # line 92
LESSONS = ["SHARE OWNERSHIP WITH THE PEOPLE WHO BUILD THE VALUE", "PATIENCE: 12 YEARS TO THE ISSUE, 23 TO $1 BILLION",
           "OPEN BOOKS BUILD TRUST", "SELL A SKILL TO A BIGGER MARKET"]       # stage 4 re-words any that repeat 3+ spoken words
LIMITS = ["TIMING: THE 1991 REFORMS, Y2K, THE INTERNET BOOM", "SURVIVORSHIP: MOST START-UPS NEVER GET HERE",
          "NOMINAL ₹: NOT ADJUSTED FOR INFLATION", PAST_RETURNS]

# ------------------------------------------------------------------ the J boards (numeral, title, sub) and the U payoffs
CHAPTERS = {1: ("I", "THE START", "1981 · SEVEN FOUNDERS · ₹10,000"),
            2: ("II", "THE WAIT", "1981–1990 · A YEAR FOR A PHONE"),
            3: ("III", "THE ISSUE", "1991–1993 · ₹95 A SHARE"),
            4: ("IV", "THE MODEL", "WORK IN INDIA, FOR THE WORLD"),
            5: ("V", "THE SHARE", "1994–2004 · OPTIONS FOR NEARLY ALL"),
            6: ("VI", "TODAY", "WHAT YOU CAN, AND CAN'T, COPY")}
PAYOFF = {1: ("STOP I · THE START", "SEVEN FOUNDERS · ₹10,000 OF HER ₹10,250", "THEN, THE WAITING"),
          2: ("STOP II · THE WAIT", "PHONE: 1 YEAR · COMPUTER LICENCE: 2 YEARS", "OFFERED $1 MILLION, THEY STAYED"),
          3: ("STOP III · THE ISSUE", "₹95 A SHARE · IT SCRAPED THROUGH", "100 SHARES = ₹9,500"),
          4: ("STOP IV · THE MODEL", "SPLIT THE WORK · MOST OF IT IN INDIA", "FOR CLIENTS ABROAD"),
          5: ("STOP V · THE SHARE", "OPTIONS FOR 99 OF EVERY 100 · FOUNDERS OUT", "≈ 270 STAFF MILLIONAIRES"),
          6: ("STOP VI · TODAY", "SHARE IT · BE PATIENT · OPEN THE BOOKS", "THE TIMING CAN'T BE COPIED")}
LEGEND = ("THE FOLD-OUT · HOW INFOSYS WAS BUILT", UNIT_DOT + " · CORAL = THE KEY FIGURE",
          NOMINAL_ALL + " · " + NOT_ADVICE, NOT_AFFILIATED + " · NO LOGOS, PLAIN TYPE ONLY")
assert all(len(v) == 3 for v in CHAPTERS.values()) and all(len(v) == 3 for v in PAYOFF.values())


# =====================================================================================================================
# ============ THE STAGE-2 BLOCK (29 Dec 2026): chapters II-III's on-screen strings, computed and asserted =============
# ============ (the MODEL BLOCK and stage 1's FILM BLOCK above are untouched; later stages add theirs below this one) ===
# =====================================================================================================================
_DOC = " ".join((__doc__ or "").split())          # the research docstring (whitespace-normalised) for quote checks


def _in_doc(s):
    return " ".join(s.split()) in _DOC


# ------------------------------------------------------------------ 2A: Pune -> Bengaluru by 1983; NSR employee No. 1; the scooter
BLR_YEAR = 1983                                                   # line 18 (Murthy, AR 2000)
BLR_YEAR_S = str(BLR_YEAR)
assert "by 1983 in Bangalore" in FIRST_OFFICE_NOTE and BLR_YEAR - FOUNDED.year == 2
assert _in_doc("across the streets of Bangalore during 1983!")
MAP_FROM_S, MAP_TO_S, MAP_TO_OLD_S = REG_PLACE, "BENGALURU", "(BANGALORE)"   # rule 5: never 'Bengaluru, then Bangalore'
MAP_FROM_SUB_S = REG_YEAR + " · REGISTERED"                       # 1981 (ch1)
MAP_TO_SUB_S = "BY " + BLR_YEAR_S                                 # BY 1983
SRC_NSR_S = "MURTHY'S NOTE 'ADIEU, NSR' · ANNUAL REPORT · 11 APR 2000"
assert SRC_NSR_S == SRC_AR2000
NSR_NO = 1                                                        # "was employee Number One" (Murthy, AR 2000)
assert "employee No. 1" in FOUNDERS[2][1] and _in_doc('N. S. Raghavan "was employee Number One"')
NSR_TAG_HEAD = "ILLUSTRATION"
NSR_TAG_NO = "EMPLOYEE NO."
NSR_TAG_NAME = "RAGHAVAN, N. S."                                  # surname first (a staff card), rule 5
SCOOTER_TAG = "rented"                                            # pencilled hire tag (Caveat)
SCOOTER_S = "A VESPA SCOOTER, RENTED"                             # his words re-ordered (rule 5: not 'a rented Vespa')
SCOOTER_SUB_S = "THE FIRST INFOSYS VEHICLE · " + BLR_YEAR_S
SCOOTER_NOTE_S = "GENERIC CUT-OUT · NO MAKER'S DESIGN"
CHAUFFEUR_S = "its chauffeur"                                     # pencil, from the tag to the seat
assert _in_doc("the first ever chauffeur of an Infosys vehicle - a rented Vespa scooter")

# ------------------------------------------------------------------ 2B: three founders in the US (1999 prospectus); advances
US_HEAD_S = "UNITED STATES"
US_ROWS = [("NILEKANI, NANDAN", "MARKETING", 1981, 1987), ("DINESH, K.", "PROJECTS", 1981, 1990),
           ("SHIBULAL, S. D.", "PROJECTS", 1981, 1991)]           # each founder's US years and role (FOUNDERS, 1999 prospectus)
assert "in the US 1981-87 on marketing" in FOUNDERS[1][1]
assert "managed US projects 1981-90" in FOUNDERS[4][1] and "US projects 1981-91" in FOUNDERS[5][1]
US_AXIS = (1981, 1991)                                            # the year ruler (one tick a year)
assert all(US_AXIS[0] <= a < b <= US_AXIS[1] for (_, _, a, b) in US_ROWS)
US_END_S = [f"TO {b}" for (_, _, a, b) in US_ROWS]                # TO 1987 / TO 1990 / TO 1991
US_DECADE_S = "≈ A DECADE"                                        # line 22 "for about a decade" (9 and 10 years)
assert [b - a for (_, _, a, b) in US_ROWS][1:] == [9, 10]
US_SRC_S = "US YEARS AND ROLES · " + SRC_F1
UNIT_YEAR = "ONE TICK = ONE YEAR"
ADV_SLIP_HEAD = "RECEIPT"
ADV_SLIP_BIG = "ADVANCE"
ADV_SLIP_SUB = "PAID BEFORE THE WORK"                             # what an advance is (illustration)
ADV_SLIP_FOOT = "ILLUSTRATION"
ADV_QUOTE = MURTHY_ADVANCES                                       # his words (Computerworld, 1 Aug 2006): not spoken verbatim
ADV_SRC_S = SRC_CW
assert _in_doc('Murthy: "' + ADV_QUOTE + '"') or _in_doc(ADV_QUOTE)

# ------------------------------------------------------------------ 2C: the licence years on ONE scale (months)
DAYS_PER_MONTH = 365.25 / 12
WAITS = [("PHONE LINE", WAIT_TELEPHONE_YEARS * 12, "≈ 1 YEAR"),
         ("COMPUTER IMPORT LICENCE", WAIT_COMPUTER_LICENCE_YEARS * 12, "≈ 2 YEARS"),
         ("FOREX FOR A TRIP", WAIT_FOREX_DAYS / DAYS_PER_MONTH, "≈ 15 DAYS")]       # months on one scale
assert [w[1] for w in WAITS][:2] == [12, 24] and abs(WAITS[2][1] - 0.493) < 0.001
assert WAITS[0][2] == "≈ " + PHONE_WAIT_S and WAITS[2][2] == f"≈ {WAIT_FOREX_DAYS} DAYS"
UNIT_TAB = "ONE TAB = ONE MONTH"
WAIT_HEAD_S = "AT HOME, THE 1980s"
PARA_S = "PARAPHRASE"
WAIT_SRC_S = SRC_KW                                               # "a year ... two years" his words; 15 days paraphrase

# ------------------------------------------------------------------ 2D: "interminable and frustrating", "floundering" (KW 2001)
TEN_HEAD = "REFLECTIONS OF AN ENTREPRENEUR · WHARTON · 20 MAY 2001"
TEN_FOOT = "RECREATION · ONLY HIS PUBLISHED WORDS (KNOWLEDGE AT WHARTON)"
assert all(_in_doc(s) for s in MURTHY_TEN_YEARS) and _in_doc("23 May 2001") and _in_doc("20 May 2001")
TEN_YEARS = list(range(FOUNDED.year, FOUNDED.year + 10))          # 1981 .. 1990: his "first ten years"
TEN_TABS = ["'" + str(y)[2:] for y in TEN_YEARS]                  # '81 .. '90
assert len(TEN_YEARS) == 10 and TEN_YEARS[-1] == 1990
TEN_LABEL_S = "1981–1990 · TEN YEARS"

# ------------------------------------------------------------------ 2E: 1990, an outside offer of $1 million (Forbes India's account)
OFFER_YEAR_S = str(NEAR_SALE["year"])                             # 1990
OFFER_WHO_S = NEAR_SALE["who"].upper()                            # AN EXTERNAL INVESTOR (Forbes India's word)
assert OFFER_WHO_S == "AN EXTERNAL INVESTOR"
OFFER_S = "$" + f"{NEAR_SALE['offer_usd'] / M:.0f}" + " MILLION"  # $1 MILLION
assert OFFER_S == "$1 MILLION"
OFFER_CARD_S = "AN OFFER FOR THE COMPANY"
FLAP_A = ("A", "1990 · AN OFFER TO SELL THE COMPANY", "PRICE: $ ?", "OPEN QUESTION A · ANSWERED")   # 1D's flap A again
FI09_ROWS = ["OTHER FOUNDERS: SELL", "MURTHY: A BUY-OUT OFFER", "NO MONEY IN HAND"]
assert "wanted to sell" in NEAR_SALE["account"] and "buy them out" in NEAR_SALE["account"]
assert "didn't have the money in his hand" in NEAR_SALE["account"]
FI09_NOTE = "THE MAGAZINE'S ACCOUNT, NOT A QUOTE"
NOT_SOLD_S = "NOT SOLD"

# ------------------------------------------------------------------ 2F: a year on (1991)
CAL_FROM, CAL_TO = NEAR_SALE["year"], NEAR_SALE["year"] + 1       # 1990 -> 1991 (line 34 "a year later")
assert CAL_TO == 1991
YEAR_ON_S = "ONE YEAR ON"                                          # rule 5: not 'a year later'
NEXT_2 = "NEXT: III · THE ISSUE"

# ------------------------------------------------------------------ 3A: 1991, the reforms; the lifeboat; the 20-F on liberalisation
REFORM_YEAR_S = str(CAL_TO)                                       # 1991
REFORM_S = "THE ECONOMIC REFORMS"                                 # no politics: no ministers, parties or governments
assert MURTHY_LIFEBOAT_EXCERPT.endswith("Indian economic reforms") and _in_doc(MURTHY_LIFEBOAT_EXCERPT)
LIFE_HEAD = TEN_HEAD
LIFE_FOOT = "RECREATION · EXCERPT"
LIB_FULL = ("We have also benefited from the liberalization and deregulation of the Indian economy by the successive "
            "Indian governments since 1991.")                     # [INF-20F] FY2026, filed 15 Jun 2026
assert _in_doc(LIB_FULL)
LIB_EXCERPT = "We have also benefited from the liberalization and deregulation of the Indian economy ... since 1991."
assert LIB_EXCERPT.split(" ... ")[0] in LIB_FULL and LIB_FULL.endswith(LIB_EXCERPT.split(" ... ")[1])
LIB_HEAD = SRC_20F                                                # INFOSYS 20-F · FILED 15 JUN 2026
LIB_FOOT = "RECREATION · EXCERPT"

# ------------------------------------------------------------------ 3B: Feb 1993, ₹95 = ₹10 + ₹85; ≈ $3.16
ISSUE_MONTH_S = IPO_MONTH.upper()                                 # FEB 1993
assert ISSUE_MONTH_S == "FEB 1993"
ISSUE_USD_S = f"≈ ${ipo_price_usd_1993:.2f}"                     # ≈ $3.16 ("about three dollars")
assert ISSUE_USD_S == "≈ $3.16" and round(ipo_price_usd_1993) == ISSUE_USD
BAND_RS = IPO_PAR_RS                                              # one dashed band = ₹10 (the face value)
BANDS_PAR, BANDS_PREM = IPO_PAR_RS / BAND_RS, IPO_PREMIUM_RS / BAND_RS   # 1 and 8.5 bands
assert (BANDS_PAR, BANDS_PREM) == (1.0, 8.5) and BANDS_PAR + BANDS_PREM == PRICE_X_PAR
UNIT_BAND = "ONE BAND = " + inr(BAND_RS)
PAR_LABEL_S, PREM_LABEL_S = PAR_S + " FACE VALUE", PREM_S + " PREMIUM"
FORM_HEAD = "SHARE APPLICATION FORM"
FORM_SUB = "PUBLIC ISSUE"
FORM_FIELDS = ["DATE", "NO. OF EQUITY SHARES", "PRICE PER SHARE (₹)", "SIGNATURE"]
FORM_DATE = IPO_MONTH                                             # filled in by hand: Feb 1993 (on "February")
FORM_PRICE = str(IPO_PRICE_RS)                                    # filled in by hand: 95
FORM_FOOT = "GENERIC RECREATION · AN EXAMPLE"                   # no real form copied
ISSUE_SRC_S = "ISSUE: INFOSYS 20-F · ₹10 + ₹85: " + SRC_BT11
ISSUE_SRC_A, ISSUE_SRC_B = "FEB 1993 ISSUE · INFOSYS 20-F", SRC_BT11
FRED93_A, FRED93_B = "AT ₹30.04 PER $ · FEB 1993", "AVERAGE · FRED · COMPUTED"
assert SRC_FRED93 == FRED93_A + " AVERAGE · FRED · COMPUTED" and f"₹{INR_PER_USD_FEB1993:.2f}" == "₹30.04"
assert IPO_PAR_RS + IPO_PREMIUM_RS == IPO_PRICE_RS

# ------------------------------------------------------------------ 3C: two accounts, never merged
BT_HEADLINE = "1993: An IPO that flew; and how"
BT_WORDS = ("The Rs 95 per share issue (Rs 10 plus a premium of Rs 85) almost bombed.",
            "Investors clearly perceived the premium too high for an obscure company.",
            "The IPO scraped through after investment banker Morgan Stanley picked up 13 per cent of the company's equity")
assert _in_doc(BT_HEADLINE) and all(_in_doc(s) for s in BT_WORDS)
BT_HEAD = SRC_BT11                                                # BUSINESS TODAY · 9 JAN 2011
BT_FOOT = "RECREATION"
MS_LABEL_S = "MORGAN STANLEY · " + MS_PCT_S                       # 13% (BT 2011)
MS_SUB_S = "OF THE EQUITY · BUSINESS TODAY'S ACCOUNT"
UNIT_DISC = "ONE DISC = ALL THE EQUITY"
assert "13 per cent of the company's equity" in BT_WORDS[2] and MORGAN_STANLEY_PCT == 13
FI15_HEAD = "FORBES INDIA · 2 FEB 2015"
FI15_SUB = "NEMISH SHAH'S ACCOUNT"
FI15_ROWS = ["UNDERSUBSCRIBED", "INVESTORS HAD TO BE CONVINCED", "THE BANK: ENAM"]   # rule 5: re-worded
assert _in_doc("the issue was undersubscribed and his team and he had to convince a lot of people to invest")
assert _in_doc("it was Enam that took Infosys public in 1993.")
assert SRC_FI15 == "FORBES INDIA (NEMISH SHAH'S ACCOUNT) · 2 FEB 2015"
TWO_ACCOUNTS_S = "TWO ACCOUNTS · KEPT APART"
ACCOUNT_TAGS = ("ACCOUNT 1", "ACCOUNT 2")

# ------------------------------------------------------------------ 3D: $4.4 million ≈ ₹13.2 crore; listed Jun 1993; 100 shares = ₹9,500
LISTED_S = "LISTED · " + LISTED_MONTH.upper()                     # LISTED · JUN 1993
assert LISTED_S == "LISTED · JUN 1993"
RAISED_HEAD_S = "RAISED IN THE ISSUE"
LOT_HEAD_S = f"{IPO_LOT_SHARES} SHARES ="                         # 100 SHARES = (then ₹9,500 lands)
assert IPO_LOT_SHARES * IPO_PRICE_RS == IPO_LOT_COST_RS and LOT_COST_S == "₹9,500"
LOT_SUB_S = f"{IPO_LOT_SHARES} × {ISSUE_S} · AT THE ISSUE PRICE"
CERT_S = "SHARE CERTIFICATE"
CERT_SUB_S = f"EXAMPLE · {PAR_S} SHARES"                     # generic: no company's design
FLAP_B = ("B", "1993 · THE FIRST PUBLIC ISSUE", "100 SHARES: ₹ ?", "OPENS AT STOP VI")            # 1D's flap B, still shut
BUNDLE_NOTE_S = "THIS BUNDLE RETURNS AT STOP VI"                  # rule 5: not 'keep them in mind'

# ------------------------------------------------------------------ 3E: about five acres in Electronics City, 1993
LAND_S = f"≈ {LAND_ACRES} ACRES"                                  # ≈ 5 ACRES
assert LAND_S == "≈ 5 ACRES" and _in_doc("approximately five acres ... in Electronics City")
LAND_PLACE_S = "ELECTRONICS CITY"
LAND_CITY_S = "BENGALURU · ACQUIRED " + str(CAMPUS["land_bought"])   # BENGALURU · ACQUIRED 1993
LAND_CITY_A, LAND_CITY_B = "BENGALURU", "ACQUIRED " + str(CAMPUS["land_bought"])
LAND_SRC_S = "LAND ACQUIRED 1993 · " + SRC_F1
assert _in_doc("acquired the land from the State of Karnataka in 1993")
NEXT_3 = "NEXT: IV · THE MODEL"
assert NEXT_2.endswith(" · ".join(ROUTE[2])) and NEXT_3.endswith(" · ".join(ROUTE[3]))



# =====================================================================================================================
# ============ THE STAGE-3 BLOCK (29 Dec 2026): chapters IV-V's on-screen strings, computed and asserted ===============
# ============ (the MODEL BLOCK and the stage-1 / stage-2 blocks above are untouched; stage 4 adds its block below) =====
# =====================================================================================================================
# dated sources (short forms for the screen)
SRC_20F99 = "INFOSYS 20-F · FY1999 · FILED 17 MAY 1999"                  # [INF-20F-1999]
SRC_20F00 = "INFOSYS 20-F · FY2000 · FILED 3 MAY 2000"                   # [INF-AR2000]
SRC_AR01 = "ANNUAL REPORT 2000-01 · FILED 4 MAY 2001"                    # [INF-AR2001]
SRC_20F04 = "INFOSYS 20-F · FY2004 · FILED 7 MAY 2004"                   # [INF-20F-2004]
assert _in_doc("filed 17 May 1999") and _in_doc("filed 3 May 2000") and _in_doc("filed 4 May 2001") and _in_doc("filed 7 May 2004")
TAG_1994, TAG_1999, TAG_2000, TAG_2001, TAG_2004 = "1994", "1999", "2000", "2001", "2004"   # THE CHAIN's year tags (spoken years)
assert ESOP_1994["adopted"].endswith(TAG_1994) and NASDAQ["date"].year == int(TAG_1999) and years_to_billion + 1981 == int(TAG_2004)

# ------------------------------------------------------------------ 4A: the Global Delivery Model (Infosys's term, 20-F 2004)
GDM_TERM_S = "INFOSYS'S TERM"
GDM_PHRASE = "Global Delivery Model"
GDM_HEAD = SRC_20F04
GDM_FOOT = "RECREATION · ONLY THE PUBLISHED WORDS"
assert GDM_PHRASE in GDM_IN_ITS_WORDS and _in_doc(GDM_IN_ITS_WORDS)
GDM_HI = ["Global Delivery Model", "divide projects into components", "simultaneously", "at the client site", "in India"]
assert all(h in GDM_IN_ITS_WORDS for h in GDM_HI)
PROJ_S = "A PROJECT"
PROJ_SUB_S = "ILLUSTRATION · NOT TO SCALE"
PROJ_PARTS = 8                                                    # the card is cut into 8 parts (a picture)
PROJ_SITE, PROJ_INDIA = 2, 6                                      # "some" at the client's site, "most" in India (a picture)
assert PROJ_SITE + PROJ_INDIA == PROJ_PARTS and PROJ_INDIA > PROJ_SITE
SITE_S = "CLIENT SITE"                                            # rule 5: not "the client's own site"
SITE_SUB_S = "WITH THE CUSTOMER"
INDIA_S = "INDIA"
INDIA_SUB_S = "DEVELOPMENT CENTERS"                               # Infosys's own words ("development centers in India")
assert "development centers in India" in GDM_IN_ITS_WORDS

# ------------------------------------------------------------------ 4B: ≈ 68% of billed person-months in India (FY2004); 82% NA (FY1999)
OFF_HEAD_S = "THE WORK · FY2004"
OFF_FIG_S = "≈ " + OFFSHORE_S                                     # ≈ 68% ("about two thirds")
OFF_EXACT_S = f"{OFFSHORE_SHARE_FY2004:.1%}"                      # 68.1%
OFF_L1_S = "OF BILLED PERSON-MONTHS"
OFF_L2_S = "AT ITS CENTRES IN INDIA"
OFF_SRC_S = OFF_EXACT_S + " · " + SRC_20F04
assert OFF_EXACT_S == "68.1%" and _in_doc("Approximately 68.1% of the total billed person months during fiscal 2004")
NA_HEAD_S = "THE CLIENTS · FY1999"
NA_FIG_S = NA99_S                                                 # 82% (82.0%)
NA_L1_S = "OF REVENUE:"
NA_L2_S = "NORTH AMERICA"
NA_SRC_S = SRC_20F99
assert abs(99_203_989 / 120_955_226 - NORTH_AMERICA_SHARE["FY1999"]) < 0.0005 and _in_doc("North America $99,203,989 (82.0%)")
UNIT_DISC4 = "EACH DISC = 100%"

# ------------------------------------------------------------------ 4C: revenue on ONE scale (FY1994 -> FY1998 -> FY1999); people as dots
REV_HEAD_S = "REVENUE · US$ · ONE SCALE"
REV_BARS = [("FY1994", REVENUE_USD_M[1994], REV94_S), ("FY1998", REVENUE_USD_M[1998], REV98_S),
            ("FY1999", REVENUE_USD_M[1999], REV99_S)]             # $9.5M (unaudited, restated) / $68M / $121M
REV94_NOTE_S = "UNAUDITED, RESTATED"                              # the prospectus: FY1994-95 unaudited, restated from Indian GAAP
assert _in_doc("FY1994-95 unaudited, restated from Indian GAAP")
REV_SRC_A, REV_SRC_B = "FY1994, FY1998: " + SRC_F1, "FY1999: " + SRC_20F99
PPL_HEAD_S = "IT PROFESSIONALS"
PPL_NOTE_S = "NOT ALL STAFF"                                      # care: "IT professionals", not employees
PPL_94, PPL_98 = EMPLOYEES["FY1994"], 2_200                       # "from approximately 480 to approximately 2,200"
assert _in_doc("the number of the Company's IT professionals worldwide increased from approximately 480 to approximately 2,200")
PPL_94_S, PPL_98_S = "≈ " + grp(PPL_94), "≈ " + grp(PPL_98)       # ≈ 480, ≈ 2,200
PPL_FY = ("FY1994", "FY1998")
PPL_PITCH = 14.0                                                  # the dot pitch of 4C and 5D (one scale for the staff dots)
PPL_GRID = {PPL_94: (24, 20), PPL_98: (50, 44)}                   # cols x rows, every cell a person
assert all(c * r == n for n, (c, r) in PPL_GRID.items())
PPL_MULT_S = f"≈ {PPL_98 / PPL_94:.1f}×"                          # ≈ 4.6× (COMPUTED, shown small)
assert round(PPL_98 / PPL_94, 1) == 4.6

# ------------------------------------------------------------------ 4D: Y2K: old systems fixed before 2000
Y2K_S = "Y2K"
Y2K_TIMING_S = "PART OF IT: TIMING"                               # rule 5: not "some of it was timing"
Y2K_FIX_S = "FIXING OLD SYSTEMS BEFORE 2000"
Y2K_TERM_S = "'YEAR 2000 CONVERSION PROJECTS'"
Y2K_TERM_SRC_S = "AS INFOSYS'S FILINGS NAME THE WORK"
assert _in_doc("Year 2000 conversion projects represented 23.3%")
Y2K_CAL = (1999, 2000)
PUNCH_NOTE_S = "A GENERIC PUNCHED CARD · ILLUSTRATION"

# ------------------------------------------------------------------ 4E: Y2K's share of revenue: 23.3% (FY1998) -> 6.3% (FY2000)
Y2K_BAR_HEAD_S = "Y2K WORK · SHARE OF EACH YEAR'S REVENUE"
Y2K_ROWS = [("FY1998", Y2K_SHARE["FY1998"], Y2K_PEAK_S, SRC_F1), ("FY2000", Y2K_SHARE["FY2000"], Y2K_FY00_S, SRC_20F00)]
assert Y2K_PEAK_S == "23.3%" and Y2K_FY00_S == "6.3%" and _in_doc("represented 6.3% and 19.8% of the company's total revenue")
UNIT_Y2K = "EACH BAR = THAT YEAR'S REVENUE"
QUARTER_MARK = 0.25                                               # a pencil tick at ¼ ("nearly a quarter")
assert Y2K_SHARE["FY1998"] < QUARTER_MARK
FADE_S = "helped, then faded"                                     # pencil (rule 5: not "it helped, then it faded")

# ------------------------------------------------------------------ 4F: who owned it?
OWN_Q_S = "WHO OWNED IT?"                                         # rule 5: not "who owned the company"
OWN_DISC_S = "THE COMPANY"
OWN_DISC_SUB_S = "ALL ITS SHARES · A PICTURE"
NEXT_4 = "NEXT: V · THE SHARE"
assert NEXT_4.endswith(" · ".join(ROUTE[4]))

# ------------------------------------------------------------------ 5A: 1994, the stock option plan; ₹100; five-year vesting; founders not eligible
ESOP_YEAR_S = TAG_1994
ESOP_SENT = "In 1994, the Company established the ESOP, one of the first employee stock option plans in India"
ESOP_PHRASE = ESOP_1994["words"]                                  # "one of the first employee stock option plans in India"
assert _in_doc(ESOP_SENT) and ESOP_SENT.endswith(ESOP_PHRASE)
ESOP_HEAD = SRC_F1
ESOP_FOOT = "RECREATION · ONLY THE PUBLISHED WORDS"
OPT_TITLE_S = "STOCK OPTION"                                      # rule 5: not "employee stock option"
OPT_SUB_S = "FOR EMPLOYEES · " + ESOP_1994["adopted"].upper()     # FOR EMPLOYEES · SEP 1994
OPT_PRICE_LBL_S = "PRICE PER SHARE"
OPT_PRICE_S = ESOP_PRICE_S                                        # ₹100
OPT_BELOW_S = "SUBSTANTIALLY BELOW MARKET"                        # the prospectus: "substantially below the market price"
assert _in_doc('"substantially below the market price"') and _in_doc('purchase price "Rs.100" per share')
OPT_VEST_TABS = [f"YEAR {k}" for k in range(1, ESOP_1994["vesting_years"] + 1)]   # five tabs
OPT_VEST_S = f"{['ZERO', 'ONE', 'TWO', 'THREE', 'FOUR', 'FIVE'][ESOP_1994['vesting_years']]}-YEAR VESTING"   # FIVE-YEAR VESTING
assert len(OPT_VEST_TABS) == 5 and OPT_VEST_S == "FIVE-YEAR VESTING" and _in_doc('"five-year vesting"')
OPT_FOOT_S = "GENERIC · AN EXAMPLE"
FOUNDERS_NE_S = "FOUNDERS NOT ELIGIBLE"
FOUNDERS_NE_SRC_S = "1999 PROSPECTUS · " + SRC_F1.split(" · ")[1]  # 1999 PROSPECTUS · 11 MAR 1999
assert _in_doc('"Founders of the Company are not eligible to participate in the ESOP"') and not ESOP_1994["founders_eligible"]

# ------------------------------------------------------------------ 5B: US GAAP from fiscal 1995; quarterly audited results from fiscal 1998
GAAP_HEAD_S = "HOW IT REPORTED"
GAAP_STAMP_S = "US GAAP"
GAAP_FROM_S = "FROM FY" + US_GAAP_FROM.split()[-1]                    # FROM FY1995 (rule 5: not "from fiscal 1995")
QTR_FROM_S = "QUARTERLY AUDITS · FROM FY" + QUARTERLY_AUDITED_FROM.split()[-1]   # ... FROM FY1998
QTR_TABS = ["Q1", "Q2", "Q3", "Q4"]
GAAP_SENT = ("one of the first public Indian companies to adopt U.S. GAAP reporting in fiscal 1995 and quarterly audited "
             "Indian financial statements in fiscal 1998")        # the 1999 prospectus (an excerpt: "one of the first")
assert _in_doc(GAAP_SENT) and GAAP_SENT.startswith("one of the first")
GAAP_HI = ["one of the first public Indian companies", "U.S. GAAP reporting in fiscal 1995",
           "quarterly audited Indian financial statements in fiscal 1998"]
assert all(h in GAAP_SENT for h in GAAP_HI) and (GAAP_FROM_S, QTR_FROM_S[-11:]) == ("FROM FY1995", "FROM FY1998")
GAAP_PAGE_HEAD = "PROSPECTUS · 11 MAR 1999"                              # SRC_F1, short enough for the page
GAAP_PAGE_FOOT = "RECREATION · EXCERPT"
LEDGER_NOTE_S = "A LEDGER · ILLUSTRATION"

# ------------------------------------------------------------------ 5C: Nasdaq, 11 Mar 1999: $34 per ADS; $70.38M; March low $37.375
NAS_HEAD_S = "LISTED IN THE US"
NAS_DATE_S = NASDAQ["date"].strftime("%d %b %Y").upper().lstrip("0")       # 11 MAR 1999
assert NAS_DATE_S == "11 MAR 1999"
NAS_NAME_S = "NASDAQ"
NAS_PRICE_S = NASDAQ_PRICE_S + " PER ADS"                         # $34 PER ADS
NAS_ADS_S = "2 ADS = 1 SHARE (THEN)"
assert NASDAQ["ads_per_share"].startswith("2 ADS = 1 share") and _in_doc("each ADS = one-half of one equity share")
NAS_LETTER = ("On March 11, 1999, Infosys became the first India-registered company to be listed on a stock exchange in "
              "the United States.")                               # the FY1999 20-F's letter to shareholders
assert _in_doc(NAS_LETTER) and FIRST_US_LISTING_WORDS in NAS_LETTER
NAS_PAGE_HEAD = "LETTER TO SHAREHOLDERS · " + SRC_20F99
NAS_PAGE_FOOT = "RECREATION · ONLY THE PUBLISHED WORDS"
NAS_RAISED_S = f"${NASDAQ['raised_usd'] / M:.2f}M"                # $70.38M
NAS_RAISED_SUB_S = f"RAISED · {NASDAQ['ads_issued'] / M:.2f}M ADS"   # RAISED · 2.07M ADS
assert NAS_RAISED_S == "$70.38M" and NAS_RAISED_SUB_S == "RAISED · 2.07M ADS" and _in_doc("US$ 70.38 million")
RNG_HEAD_S = "MARCH 1999 · ADS PRICE"
RNG_AXIS = (30, 52)                                               # the ruler, US$ (labels every 5)
RNG_OFFER_S = "OFFER " + NASDAQ_PRICE_S                           # OFFER $34
RNG_LOW_S = f"LOW ${NASDAQ['mar1999_low']:.3f}"                   # LOW $37.375
RNG_HIGH_S = f"HIGH ${NASDAQ['mar1999_high']:.2f}"                # HIGH $50.00
RNG_ABOVE_S = "ABOVE THE " + NASDAQ_PRICE_S + " OFFER"
assert RNG_LOW_S == "LOW $37.375" and RNG_AXIS[0] < NASDAQ["price_usd"] < NASDAQ["mar1999_low"] < NASDAQ["mar1999_high"] < RNG_AXIS[1]
assert _in_doc("ADS on Nasdaq, March 1999: high $50.00, low $37.375")
P02_LABEL_S = "NASDAQ MARKETSITE, NEW YORK · A LATER PHOTO"
P02_CREDIT_S = "PHOTO: BFISHADOW · CC BY 2.0"

# ------------------------------------------------------------------ 5D: OPEN QUESTION C answered: ≈ 270 dollar millionaires; "a huge success"; 9.2%
FLAP_C = ("C", "APRIL 2000 · THE STAFF", MILLIONAIRES_S + " DOLLAR MILLIONAIRES", "OPEN QUESTION C · ANSWERED")   # 1D's flap C again
FLAP_C_UNDER_S = "THE STOCK OFFER PLAN"                           # their letter: "Our stock offer plan ... a huge success"
assert SHARE_WEALTH_QUOTE.startswith("Our stock offer plan")
MIL_N = DOLLAR_MILLIONAIRES_APR2000                               # ≈ 270 coral dots
MIL_STAFF = EMPLOYEES["FY2000"]                                   # ≈ 5,390 dots (31 Mar 2000)
MIL_GRID = (98, 55)                                               # cols x rows at PPL_PITCH, every cell a person
assert MIL_GRID[0] * MIL_GRID[1] == MIL_STAFF
MIL_FIG_S = MILLIONAIRES_S                                        # ≈ 270
MIL_L1_S = "IN CORAL: DOLLAR-EQUIVALENT MILLIONAIRES"             # their words: "dollar-equivalent millionaires"
MIL_L2_S = "OF ≈ " + grp(MIL_STAFF) + " EMPLOYEES · 31 MAR 2000"   # OF ≈ 5,390 EMPLOYEES
MIL_PCT_S = f"≈ {MIL_N / MIL_STAFF:.0%} · COMPUTED"               # ≈ 5%
assert round(MIL_N / MIL_STAFF, 2) == 0.05
LET_HEAD = "LETTER TO THE SHAREHOLDERS · 11 APR 2000"
LET_FOOT = "RECREATION · " + SRC_20F00
LET_A = SHARE_WEALTH_QUOTE                                        # "... a huge success" (no figure in it)
LET_B = "we have around 270 dollar-equivalent millionaires in our workforce today"   # prints in on "270"
assert _in_doc(LET_A + " - " + LET_B)
LET_A_EX = ("Our stock offer plan", "was and continues to be a huge success")   # shown as an EXCERPT: "...A1 ... A2 - B ..."
assert LET_A.startswith(LET_A_EX[0]) and LET_A.endswith(LET_A_EX[1])
LET_FOOT_EX = "RECREATION · EXCERPT · 20-F · 3 MAY 2000"                  # (fits the page: SRC_20F00 shortened)
ATT_FIG_S = ATTRITION_S                                           # 9.2%
ATT_L1_S = "ATTRITION · FY2000"                                   # their word ("our attrition rate")
ATT_SRC_S = "THE SAME LETTER · 11 APR 2000"
assert _in_doc("our attrition rate, at 9.2% for fiscal 2000")

# ------------------------------------------------------------------ 5E: 9,767 of 9,831 offered options (Mar 2001); founders on the board out by choice
OPT5_HEAD_S = "OPTIONS OFFERED · MAR 2001"
OPT5_FIG_S = OPTIONS_S                                            # 9,767 OF 9,831
OPT5_L1_S = "EMPLOYEES · ≈ " + f"{options_offered_share:.1%}" + " · COMPUTED"   # ≈ 99.3%
assert OPT5_L1_S == "EMPLOYEES · ≈ 99.3% · COMPUTED"
OPT5_SRC_S = SRC_AR01
assert _in_doc("The total number of existing employees offered stock options under 1994, 1998 and 1999 plans is 9,767")
UNIT_SQ5 = "ONE SQUARE = 1% OF EMPLOYEES"
GRID5_LIT = round(options_offered_share * 100)                    # 99 of 100 squares lit
assert GRID5_LIT == 99
BRD_N = FOUNDERS_STILL_THERE_1999                                 # six figures (the research's TRUE_SCALE note; see STATE)
BRD_S = "FOUNDERS ON THE BOARD"
BRD_Q_S = "\u2018VOLUNTARILY EXCLUDED THEMSELVES\u2019"           # their words (AR 2001)
BRD_SRC_S = "FROM THE 1994, 1998 AND 1999 PLANS"
BRD_SRC2_S = "ANNUAL REPORT 2001"
assert "voluntarily excluded themselves" in FOUNDERS_EXCLUDED_WORDS and all(
    f"{y} Stock" in FOUNDERS_EXCLUDED_WORDS for y in (1994, 1998, 1999))

# ------------------------------------------------------------------ 5F: FY2004 $1,062.6M: past $1 billion; 23 years; ≈ $23 million one-time incentive
BIL_HEAD_S = "REVENUE · US$ · ONE SCALE"
BIL_BARS = [("FY1999", REVENUE_USD_M[1999], f"${REVENUE_USD_M[1999]:.1f}M"), ("FY2004", REVENUE_USD_M[2004],
            f"${REVENUE_USD_M[2004]:,.1f}M")]                     # $121.0M -> $1,062.6M (the 20-F 2004's own pair)
assert [b[2] for b in BIL_BARS] == ["$121.0M", "$1,062.6M"] and _in_doc("from $121.0 million in fiscal 1999 to $1,062.6 million in fiscal 2004")
BIL_LINE = 1_000.0                                                # the printed $1 BILLION line ($ million)
BIL_LINE_S = "$1 BILLION"
BIL_PAST_S = "PAST $1 BILLION"
assert REVENUE_USD_M[2004] > BIL_LINE > REVENUE_USD_M[2003]
YRS_N = years_to_billion                                          # 23
YRS_TABS = ["'" + str(y)[2:] for y in range(1981, 1981 + YRS_N)]  # '81 .. '03: one tab = one year (to Mar 2004)
YRS_S = f"{YRS_N} YEARS"
YRS_NOTE_S = "JUL 1981 TO MAR 2004 · COMPUTED"
UNIT_TAB5 = "ONE TAB = ONE YEAR"
assert len(YRS_TABS) == 23 and YRS_TABS[-1] == "'03" and YRS_S == "23 YEARS"
BON_SENT = BILLION_BONUS                                          # "a one-time incentive payment to employees on the company ..."
BON_HEAD = SRC_20F04
BON_FOOT = "RECREATION · ONLY THE PUBLISHED WORDS"
BON_FIG_S = BONUS_S                                               # ≈ $23 MILLION
BON_L1_S = "PROVIDED FOR IT · FY2004"                             # "provision for a one-time incentive of approximately $23.0 million"
assert _in_doc(BON_SENT) and _in_doc("provision for a one-time incentive of approximately $23.0 million")
NEXT_5 = "NEXT: VI · TODAY"
assert NEXT_5.endswith(" · ".join(ROUTE[5]))

# =====================================================================================================================
# ============ THE STAGE-4 BLOCK (29 Dec 2026): the 5E fix, chapter VI and the finale's on-screen strings, asserted ======
# ============ (the MODEL BLOCK and the stage-1 / stage-2 / stage-3 blocks above are untouched) ========================
# =====================================================================================================================

# ------------------------------------------------------------------ 5E (the fix): the Annual Report 2001 sentence as a
# short RECREATION slip outside the grid (it names no count, so no headcount is drawn: the six figures are gone)
BRD_SLIP = "The executive directors who are also founders of the company have voluntarily excluded themselves"
assert FOUNDERS_EXCLUDED_WORDS.startswith(BRD_SLIP + " from the 1994 Stock Offer Plan")
BRD_SLIP_TEXT = "\u201c" + BRD_SLIP + " \u2026\u201d"           # its exact words, "..." where cut
BRD_SLIP_HI = "voluntarily excluded themselves"                    # lit on "their own choice"
assert BRD_SLIP_HI in BRD_SLIP
BRD_SLIP_HEAD = BRD_SRC2_S                                         # ANNUAL REPORT 2001
BRD_SLIP_FOOT = "RECREATION · EXCERPT"

# ------------------------------------------------------------------ chapter VI's chain tags (spoken years: 2021 in line 79,
# 2026 in line 80)
TAG_2021, TAG_2026 = "2021", "2026"
assert MCAP_100B_2021["date"].year == 2021 and FY26["released"].year == 2026

# ------------------------------------------------------------------ 6A: $100 billion (24 Aug 2021, the 4th Indian company);
# FY2025-26 revenue ₹1,78,650 crore / $20,158M; profit ₹29,474 crore; P01
MV21_HEAD_S = "MARKET VALUE · 24 AUG 2021"
MV21_FIG_S = MCAP21_S                                              # $100 BILLION
MV21_RANK_S = "THE 4TH INDIAN COMPANY"                             # BT: "the fourth Indian firm to cross the $100 billion"
MV21_SRC_S = "BUSINESS TODAY · 24 AUG 2021"
assert MCAP_100B_2021["usd"] == 100 * B and MCAP_100B_2021["rank_100b"] == 4 and MCAP_100B_2021["date"] == date(2021, 8, 24)
assert _in_doc("the fourth Indian firm to cross the $100") and _in_doc("24 Aug 2021")
RANK_FLAGS = [str(i) for i in range(1, MCAP_100B_2021["rank_100b"] + 1)]       # four paper pennants, the 4th coral
FY26_HEAD_S = FY26_LABEL                                           # FY2025-26 · YEAR TO 31 MAR 2026
FY26_REV_LBL_S = "REVENUE"
FY26_REV_S = FY26_REV_CR_S                                         # ₹1,78,650 CRORE
FY26_USD_EXACT_S = f"${FY26['rev_usd_m']:,}M"                      # $20,158M
assert FY26_USD_EXACT_S == "$20,158M" and FY26_REV_S == "₹1,78,650 CRORE"
assert round(FY26["rev_usd_m"] / 1e3, 1) == 20.2                   # the voice: "about $20.2 billion"
FY26_PROFIT_LBL_S = "PROFIT"
FY26_PROFIT_S = inr(FY26["profit_rs_crore"]) + " CRORE"            # ₹29,474 CRORE (the voice: "about 29,500")
assert FY26_PROFIT_S == "₹29,474 CRORE" and _in_doc("profit for the period ₹29,474 crore")
FY26_SLIP_FRAC = fy26_margin                                       # the coral slip: profit as a share of the revenue strip
assert 0.16 < FY26_SLIP_FRAC < 0.17
FY26_STRIP_S = "THE STRIP = REVENUE · THE CORAL SLIP = PROFIT"
P01_LABEL_S = "INFOSYS, BENGALURU · 2013"                          # photos.json: the Flickr page names no campus
P01_CREDIT_S = "PHOTO: RAJEEV RAJAGOPALAN · CC BY 2.0"

# ------------------------------------------------------------------ 6B: growth slowed (FY2025-26 +3.1% cc; FY2026-27 forecast
# 1%-2% cc, 23 Oct 2026); market value ≈ ₹4.43 lakh crore (28 Dec 2026, computed); $100B vs ≈ $47.4B as areas
GROW_HEAD_S = "REVENUE GROWTH · CONSTANT CURRENCY"
GROW_FY26_S = f"FY2025-26: {FY26['growth_cc']:.1%}"                # FY2025-26: 3.1%
GROW_FY26_SRC_S = "INFOSYS · 23 APR 2026"
assert GROW_FY26_S == "FY2025-26: 3.1%" and _in_doc("+3.1% constant currency")
GROW_AXIS = [0, 1, 2, 3, 4]                                        # % (the printed scale)
GROW_LO, GROW_HI = 1.0, 2.0
assert Q2FY27["guidance"].startswith(f"{GROW_LO:.0f}%-{GROW_HI:.0f}%") and _in_doc("FY27 guidance cut to 1%-2%")
GUIDE_LBL_S = "GUIDANCE FOR FY2026-27"
GUIDE_SRC_S = "FORECAST OF 23 OCT 2026 · INFOSYS"                  # always dated (a newer forecast may exist by air)
assert Q2FY27["released"] == date(2026, 10, 23)
MV26_HEAD_S = "MARKET VALUE · AS OF 28 DEC 2026"
MV26_SRC_A, MV26_SRC_B = "COMPUTED FROM THE NSE CLOSE", "AND THE SHARE COUNT"
assert SRC_MCAP == "AS OF 28 DEC 2026 · " + MV26_SRC_A + " " + MV26_SRC_B
SQ_HEAD_S = "IN US$ · ONE SCALE: AREA = VALUE"
SQ21_FIG_S, SQ21_SUB_S = "$100B", "24 AUG 2021"
SQ26_FIG_S, SQ26_SUB_S = f"≈ ${MCAP_28DEC26_USD / B:.1f}B", "28 DEC 2026"   # ≈ $47.4B
assert SQ26_FIG_S == "≈ $47.4B"
SQ_SIDE = _math.sqrt(MCAP_28DEC26_USD / MCAP_100B_2021["usd"])     # side of the 2026 square, the 2021 square's = 1
assert SQ_SIDE < _math.sqrt(0.5)                                   # "less than half" (in area)
SQ_RATE_S = f"AT ₹{USD_INR:.2f} PER $ · ECB · COMPUTED"            # AT ₹93.50 PER $
assert SQ_RATE_S == "AT ₹93.50 PER $ · ECB · COMPUTED"

# ------------------------------------------------------------------ 6C: OPEN QUESTION B answered: 100 -> 1,02,400 shares ->
# ≈ ₹11.2 crore (computed, price only, nominal, at the 28 Dec 2026 close), with every caveat in the same station
FLAP_B6 = ("B", FLAP_B[1], FLAP_B[2], "OPEN QUESTION B · ANSWERED")  # 1D's / 3D's flap B, opened
FLAP_B6_UNDER_S = LOT_VALUE_S                                      # ≈ ₹11.2 CRORE (under the flap, on "eleven")
STAIR_STEPS = [("FY94*" if _ev[0] == "FY1994" else "'" + _ev[0][-2:], _ev[2]) for _ev in SHARE_EVENTS]   # one step per
#   bonus / split: (its year, its factor on the share count)
assert [l_ for l_, f in STAIR_STEPS] == ["FY94*", "'97", "'99", "'00", "'04", "'06", "'14", "'15", "'18"]
assert [f for l_, f in STAIR_STEPS] == [2, 2, 2, 2, 4, 2, 2, 2, 2] and _math.prod(f for l_, f in STAIR_STEPS) == 1024
STAIR_BASE_S = str(IPO_LOT_SHARES)                                 # 100
STAIR_TOP_S = LOT_SHARES_S + " SHARES"                             # 1,02,400 SHARES
STAIR_HEAD_S = "100 SHARES OF FEB 1993, THEN"
STAIR_NOTE_A = "EACH STEP: A BONUS OR THE SPLIT · ×2 ('04: ×4)"
STAIR_NOTE_B = "*FY1994 BONUS: SECOND-HAND · INFOSYS FAQ"
assert SHARE_EVENTS[0][0] == "FY1994" and "SECOND" in SHARE_EVENTS[0][3] and SHARE_EVENTS[4][2] == 4
assert sum(1 for e in SHARE_EVENTS if "split" in e[1]) == 1 and SHARE_EVENTS[3][0] == "Feb 2000"
LOT_CAV_A = "PRICE ONLY · COMPUTED · NOMINAL ₹"
LOT_CAV_B = f"AT THE 28 DEC 2026 CLOSE: ₹{NSE_CLOSE['28 Dec 2026']:,.2f}"     # ₹1,093.30
LOT_CAV_C = "NO DIVIDENDS, TAXES OR COSTS"
assert LOT_CAV_B.endswith("₹1,093.30") and round(IPO_LOT_SHARES_NOW * NSE_CLOSE["28 Dec 2026"] / CRORE, 1) == 11.2
SURV_A = "A SURVIVOR: ONE OF THE FEW"                              # the research's CARE wording ("one of the few that did
SURV_B = "MOST 1993 ISSUES DID NOT"                                #  this; most 1993 IPOs did not"), re-worded (rule 5)
assert "one of the few that did this; most 1993 IPOs did not" in " ".join(CARE.split())
DROP_FIG_S = DROP26_S + " FALL"                                    # ≈ 35% FALL
DROP_SUB_S = "16 JAN → 28 DEC 2026 · NSE CLOSES"
DROP_SRC_S = f"₹{PRICE_16JAN2026:,.2f} → ₹{NSE_CLOSE['28 Dec 2026']:,.2f} · COMPUTED"   # ₹1,689.80 → ₹1,093.30
assert DROP_SRC_S == "₹1,689.80 → ₹1,093.30 · COMPUTED" and round(price_drop_2026, 2) == 0.35
FALL21_S = f"MARKET VALUE: $100B (AUG 2021) → {SQ26_FIG_S} (28 DEC 2026)"
PAST6_S = "PAST RETURNS ≠ FUTURE RETURNS"

# ------------------------------------------------------------------ 6D: the YOU CAN COPY flap opens; four lessons (stage 1's
# LESSONS repeat 3+ spoken words of lines 91-94: re-worded here), each beside a small copy of the object that taught it
COPY_FOOT_S = "OPENED AT STOP VI"
LESSON_HEAD_S = "FOUR LESSONS"
LESSONS6 = [("OWNERSHIP,", "SHARED"), ("PATIENCE", ""), ("OPEN BOOKS", ""), ("A SKILL,", "SOLD ABROAD")]
L1_SUB = ("STAFF OPTIONS FROM 1994", "OFFERED TO 99 OF 100 · 2001")
assert ESOP_1994["adopted"].endswith("1994") and GRID5_LIT == 99
L2_ROWS = [(years_to_ipo, f"{years_to_ipo} YEARS", "TO THE 1993 ISSUE"), (years_to_billion, f"{years_to_billion} YEARS",
           "TO $1 BILLION · FY2004")]
assert [r[1] for r in L2_ROWS] == ["12 YEARS", "23 YEARS"]
L2_UNIT_S = "ONE TAB = ONE YEAR"
L3_SUB = ("US GAAP · FROM FY1995", "QUARTERLY AUDITS · FY1998")
assert US_GAAP_FROM == "fiscal 1995" and QUARTERLY_AUDITED_FROM == "fiscal 1998"
L4_SUB = (f"{NA99_S} OF REVENUE FROM", "NORTH AMERICA · FY1999")    # 82% (4B)
L4_FRAC = NORTH_AMERICA_SHARE["FY1999"]

# ------------------------------------------------------------------ 6E-6F: the YOU CAN'T COPY flap; the limits (stage 1's
# LIMITS re-worded); line 97's caveat re-worded (rule 5) and the disclaimer
LIMIT_HEAD_S = "THE LIMITS"
TIMING_S = "TIMING"
TIMING_ITEMS = ["THE 1991 REFORMS", "Y2K", "INTERNET BOOM"]        # (no politics; 'the internet boom' is spoken: 2 words)
SURV6_S = "SURVIVORSHIP"
SURV6_SUB = "FEW GET THIS FAR"
SURV6_NOTE = ILLUSTRATION + " · NOT A COUNT"
PAST_NEW_S = "THE PAST IS NO FORECAST"
NOT_REC_S = "NOT A RECOMMENDATION"
PAST_CARD_A, PAST_CARD_B = "1981–2026", "PRINTED"
FUTURE_CARD_S = "?"
CLOSE_ROWS = (NOT_ADVICE, NOT_AFFILIATED)                          # = DISCLAIMER on two rows
assert " · ".join(CLOSE_ROWS) == DISCLAIMER

# ------------------------------------------------------------------ the finale (under the whole fold-out)
END_SEED_S = f"{HOOK_YEAR} · {SEED_S} · HER SAVINGS · HER ACCOUNT, 2024"   # line 98 lights 1A again (not its words)
END_STAFF_S = f"{MILLIONAIRES_S} STAFF DOLLAR MILLIONAIRES · APR 2000"     # line 99: 5D's coral dots glint
assert END_SEED_S == "1981 · ₹10,000 · HER SAVINGS · HER ACCOUNT, 2024"

# ======================================================================== (later stages: add your blocks ABOVE this line)
if __name__ == "__main__":
    print("L035_infosys facts: every assert passed.")
    print(f"hook: {HOOK_YEAR} {SEED_S} {HOOK_L_SUB} | {HOOK_R_HEAD} {HOOK_R_SUB} {SECS_S} ({HOOK_R_NOTE}); watch 10 s = {inr(watch_rs(10))}")
    print(f"1B: {FOUNDERS_S} vs {EMP26_S} ({PER_FOUNDER_S}); dots {DOT_GROUPS} blocks of {DOT_G_COLS}x{DOT_G_ROWS}, {DOT_G_EMPTY} empty each")
    print(f"1F: {HAD_S} -> {GAVE_S} ({SHARE_S}, {SQ_GAVE} of {SQ_N} squares of ₹{SQUARE_RS}; {LEFT_S} left); {USD81_S} ({SRC_FRED81})")
    print(f"III: {ISSUE_S} = {PAR_S} + {PREM_S}; ≈ ${ISSUE_USD}; {MS_PCT_S}; {IPO_USD_S} {IPO_RS_S}; lot {LOT_COST_S}")
    print(f"IV: {OFFSHORE_S} in India; NA {NA99_S}; {REV94_S} -> {REV98_S} -> {REV99_S}; Y2K {Y2K_PEAK_S} -> {Y2K_FY00_S}")
    print(f"V: ESOP {ESOP_PRICE_S}; Nasdaq {NASDAQ_PRICE_S} {NASDAQ_RAISED_S}; {MILLIONAIRES_S}; attrition {ATTRITION_S}; {OPTIONS_S}; bonus {BONUS_S}")
    print(f"VI: {MCAP21_S} (2021) | {FY26_REV_LK_S} {FY26_USD_S} | {PROFIT_S} | {GUIDE_S} | {MCAP26_S} {MCAP26_USD_S} | {LOT_SHARES_S} -> {LOT_VALUE_S} | {DROP26_S}")
    for n, c in CHAPTERS.items():
        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))
    print(f"stage 2: II {BLR_YEAR_S} {MAP_TO_S}; NO. {NSR_NO}; US {US_ROWS}; waits {[(w[0], round(w[1], 3)) for w in WAITS]}; {OFFER_S} {NOT_SOLD_S}")
    print(f"stage 2: III {ISSUE_MONTH_S} {ISSUE_S} = {PAR_LABEL_S} + {PREM_LABEL_S}; {ISSUE_USD_S}; {MS_LABEL_S}; {IPO_USD_S} {IPO_RS_S}; {LISTED_S}; {LOT_HEAD_S} {LOT_COST_S}; {LAND_S}")
