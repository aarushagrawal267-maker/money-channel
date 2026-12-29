r"""L033_nokia: every number the film shows or says (stage 1, 29 Dec 2026). READ THIS BEFORE ANY CHAPTER.

"Why Nokia Lost: One Year of Phone Profit Beat the Sale Price". Long film, 16:9, 6 chapters + a finale, airs Wed 20 Jan
2027, 23:30 IST. A NEW topic (planned as L012_nokia, never made), pillar case_study, currency EUR (Nokia reports in
euros). NO NEW RESEARCH: every fact, figure, date and quote comes from pipeline/specs/L033_nokia_research.py and
pipeline/specs/L033_nokia_sources.md (built by the researcher on 29 Dec 2026).

Layout of this file:
  1. this docstring: the film's care rules and honesty notes, then the research file's docstring VERBATIM (its sources,
     tag by tag)
  2. THE MODEL BLOCK: lines 205-733 of pipeline/specs/L033_nokia_research.py copied VERBATIM (constants with their
     source comments, NET_SALES, OP_PROFIT, DS, SHARE_NOKIA_EST, UNITS_M, MEMO, DEAL, MS, FY25, the derived values,
     TRUE_SCALE, every assert, TITLE_IDEA / TITLE_60 / TITLE_ALTERNATES, LATEST, TIME_SENSITIVE, LEFT_OUT, CARE, STORY,
     PHOTOS). Checked equal line by line by stage 1 (assemble_facts33.py). LATER STAGES NEVER EDIT IT.
  3. THE FILM BLOCK (stage 1): formatters, dated source labels, the unit (ONE LOG), every on-screen string of chapter 1,
     the voice's figures for chapters 2-6 (asserted now, so later stages only lay them out), CHAPTERS (the J boards),
     PAYOFF (the U boards), DISCLAIMER, LEGEND.
  4. Later stages ADD their own blocks at the END (above the `__main__` line; never inside 2 or 3).
`python3 films/L033_nokia/facts.py` re-runs every assert and prints a summary.

CARE RULES (the research file's CARE section and the stage-1 brief; every stage, every frame)
- THE FALL HAS EXPLANATIONS, EACH WITH ITS OWNER: (a) the CEO's memo to staff (Feb 2011): exact words only, as published
  by Engadget (8 Feb 2011), shown as a labelled RECREATION (MEMO below; "Never trim inside a sentence without '...'");
  (b) the 2016 study (Vuori & Huy, Administrative Science Quarterly, 76 interviews): "a study of Nokia found ...",
  informant quotes ANONYMOUS ("one Nokia manager told the researchers ..."), the researchers' rejection of "complacent /
  didn't see it coming / technically inferior" is THEIR argument; (c) the numbers (20-F, Gartner) are facts. No single
  cause is fact. Use the memo's own hindsight sentence (line 99-100).
- LIVING PEOPLE (Ollila b. 1950, Kallasvuo b. 1953, Elop, Siilasmaa, Hotard, Nuovo): roles, dates and their own
  published words only. No blame on a named person, no "Trojan horse", no pay, no private life, no mockery. The study's
  anonymous characterisations of "the CEO" / "the chairman" are NOT used. Photos of living people NEVER carry a number
  or a red / accent mark over the face (stephen_elop.jpg is 2015, as a Microsoft EVP: label it so).
- INDIA: warm and factual, no nostalgia overclaims: Wharton (Aug 2007) "58%" with its date; the 1100 as Guinness puts it
  ("biggest-selling mobile phone", "more than 250 million units", "The Penny"); the Chennai (Sriperumbudur) plant's
  opening (production 2 Jan 2006) and the suspension of phone production (1 Nov 2014) after Microsoft ended its orders,
  with assets frozen in a tax dispute: stated plainly, no blame, no politics, no amounts. Today: 18,300 employees in India
  (2025 average) and a Nokia factory in Chennai making base stations (20-F 2025; the largest production site Nokia owns
  by floor area). NEVER claim it is the same building as the phone plant.
- MICROSOFT / APPLE: Microsoft bought the PHONE BUSINESS (Devices & Services, EUR 3.79B) plus a 10-year patent licence
  (EUR 1.65B), NOT Nokia. Microsoft's $7.6B impairment (Jul 2015) and its job cuts are MICROSOFT'S OWN FIGURES
  (attributed). No gloating. Apple: "among Nokia's patent licensees" (20-F 2025) and the 14 Jun 2011 settlement
  (one-time payment + ongoing royalties, AMOUNTS CONFIDENTIAL). Never "Apple pays Nokia billions".
- MONEY: no advice to buy, sell or hold Nokia, Microsoft, Apple or any security. Share-price falls are history, with
  dates. On screen: PAST_RESULTS and NOT_ADVICE. Market value today only with "about" and its date (aggregator), or not
  at all.
- TONE: Nokia is not a joke: no laughing, no "dinosaur", no mockery of the fall. It built the GSM world and still runs
  much of it.

HONESTY NOTES (the brief, 29 Dec 2026; keep them in every chapter)
- "FOUR IN TEN" / 40% is ALL phones in Q4 2007 (Nokia's own estimate, 6-K of 24 Jan 2008); "ABOUT HALF" is SMARTPHONES in
  2007 (20-F 2007, Nokia's estimate). NEVER "one in two phones".
- MARKET VALUES at the 2000 high and at the end of 2007 / 2012 are DERIVED (20-F share counts x prices): the voice says
  "about", the screen says CALCULATED FROM NOKIA'S ANNUAL REPORTS (CALC_MV). Today's market value (EUR 43.76B, 28 Dec
  2026) is an aggregator figure (SECOND): only with "about" and its date, or left out (stage 1 leaves it out).
- THE COMPARISON 2007 PROFIT VS 2013 PRICE spans six years: always say / show both years.
- MYTHS (LEFT_OUT): Nokia had touch screens (the 7710 with pen and touch screen, announced 2 Nov 2004) but its first
  mass touch phone (5800, Oct 2008) came "one and a half years late" (INSEAD); the researchers argue Nokia DID see the
  iPhone coming (attributed); Nokia began as a WOOD PULP MILL, not a rubber-boot maker; Nokia did not invent Snake (it
  shipped its version on the 6110 in 1997); "We didn't do anything wrong, but somehow, we lost" has NO primary source:
  never used, anywhere.
- ALL EURO FIGURES ARE NOMINAL (euros of each year, no inflation adjustment anywhere; NOMINAL on screen wherever two years'
  euros are compared). US$ or Rs only where the research gives a conversion (ECB, 28 Dec 2026, only for 2025-26
  figures) or where the figure is Microsoft's own (in $). Historic euros are never converted at 2026 rates.
- Quotes only exactly as MEMO / Q_ constants give them, attributed on screen with source and date. A quote the narrator
  reads is shown on a printed RECREATION page (items.DocPage), never ALSO typed as a caption (show a phrase one way).
- NO DRAWN COPIES: company names in plain type only; no company logo drawn as artwork; drawn phones are GENERIC shapes
  ("candybar" / "touchscreen") never a real model's exact design or menu screens; real models appear only as credited
  photos. No recreation of the Snake game. No politics.
- DISCLAIMER on screen (legend plate, the lessons, the finale): FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT
  AFFILIATED WITH NOKIA, HMD, MICROSOFT OR APPLE.

======================================== THE RESEARCH FILE'S DOCSTRING (VERBATIM) ====================================
Research for long film L033_nokia (7-9 min, airs Wed 20 Jan 2027, 23:30 IST). Fact base only: no script.

Planned as L012_nokia ("The Rise and Fall of Nokia", pillar case_study, never written). The script and film agents must
use these figures and must not go beyond them. Researched 2026-12-29 (UTC).

Related films (this long film must go deeper, not repeat them): Short 035_nokia_fall (40% of phones end-2007 -> Gartner
14% mid-2013 -> EUR 5.44B sale -> Microsoft's $7.6B write-off; lesson "ask what could replace your best product"),
Short 147_nokia_still_19_billion (EUR 19.9B sales in 2025 without phones, pulp -> rubber boots -> cables -> phones ->
networks, "3.7 times the deal", lesson "judge the business, not the logo"), Short 095_kodak ("invented it, then lost to
it": DO NOT reuse that framing), long L021_apple_1997 (Apple's side). The long film's own ground: HOW the fall happened
inside (software, ecosystem, fear and short-term targets, as attributed below), INDIA (the 1100, Chennai), and WHY the
company survived (it had sold its past once before, kept networks + patents, bought Bell Labs, and is now paid by Apple).

Units: EUR million unless noted; Nokia's year ends 31 Dec. B = 1e9. Euros are NOMINAL euros of their year: no inflation
adjustment anywhere. Conversions to $ / Rs use ONE dated rate (ECB, 28 Dec 2026) and only for 2025-26 figures; never
convert 2000s euros at 2026 rates on screen.
READ    = the page / filing was opened today (29 Dec 2026 UTC) and the figure read there. Nokia 20-F annual reports
          (SEC EDGAR, HTML) were downloaded and searched in full text; the passages quoted below were read in context.
READ*   = read through a page-reading tool that returns short verbatim quotes (sites that refuse curl): treat the quoted
          words as exact, everything else as a summary.
SECOND  = seen only second-hand: a search-result snippet, a repost of a Gartner table, an aggregator.
DERIVED = computed here from READ figures (arithmetic below, asserted).
Refused automated reading today: gartner.com (403), news.microsoft.com (403 to curl; READ* via the tool), globenewswire
(403), telecoms.com (403), api.openverse.org (429), the Commons API (429; Commons file pages READ* via the tool).

Sources (tag, date, what was taken):
  [NOK-20F14] Nokia Annual Report on Form 20-F 2014, filed 19 Mar 2015 (sec.gov .../000119312515098475/d861743d20f.htm).
          READ. "Nokia's history dates back to 1865, when mining engineer Fredrik Idestam set up his first wood pulp mill
          at the Tammerkoski Rapids in Southwestern Finland. A few years later he opened a second mill on the banks of the
          Nokianvirta river, inspiring him to name the company Nokia Ab in 1871."; 1967 merger of Nokia AB, Finnish Rubber
          Works ("rubber boots, tires and other rubber products founded in 1898") and Finnish Cable Works ("telephone and
          power cables founded in 1912"); "The new Nokia Corporation had five businesses: rubber, cable, forestry,
          electronics and power generation."; electronics department at the Cable Works in 1960; 1982 "the world's first
          car phone for the Nordic Mobile Telephone analog standard"; "On July 1, 1991 the first GSM call was made with a
          Nokia phone over the Nokia-built network of a Finnish operator called Radiolinja"; "In the early 1990s, Nokia
          made a strategic decision to focus on telecommunications as its core business"; "paper, personal computers,
          rubber, footwear, chemicals, power plant, cable, aluminum and television businesses—were divested between 1989
          and 1996. By 1998, Nokia was the world leader in mobile phones, a position it held for more than a decade.";
          NSN formed 2007; Gate5 2006, NAVTEQ 2008; 2011 Windows Phone; NSN buyout: Siemens' 50% for "EUR 1.7 billion",
          announced 1 Jul 2013, closed 7 Aug 2013; Microsoft deal announced 3 Sep 2013, completed 25 Apr 2014, "total
          purchase price is EUR 5 440 million" = EUR 3 790M (D&S business) + EUR 1 650M (10-year patent licence and
          option); "Nokia emerged with three businesses - Nokia Networks, HERE and Nokia Technologies"; section title
          "150 years of reinvention".
  [NOK-20F01] 20-F 2001, filed 21 May 2002. READ. Jorma Ollila, b. 1950: "President and CEO ... 1992-1999, President of
          Nokia Mobile Phones 1990-1992", Chairman and CEO from 1999; market share "from the level of 19% in 1997",
          "around 32% in 2000 to an estimated share of about 37% in 2001"; Motorola "approximately 15% in 2001"; "Nokia sold
          140 million mobile phones" (2001); share splits 2:1 Apr 1998, 2:1 Apr 1999, 4:1 Apr 2000; Helsinki price high
          2000 EUR 64.88 (Q2 2000), split-adjusted 1997 high 5.47; average basic shares 2000: 4,673 million; net sales
          1997-2001 EUR 8,849 / 13,326 / 19,772 / 30,376 / 31,191M; operating profit 1,422 / 2,489 / 3,908 / 5,776 / 3,362M.
  [NOK-20F03] 20-F 2003, filed 6 Feb 2004. READ. 2002: 152 million phones, 38%; 2003: 179.3 million, "slightly above
          38%", market about 471 million.
  [NOK-20F04] 20-F 2004, filed 8 Mar 2005. READ. 2004: 207.7 million, 32% of 643 million (vs 38% in 2003); "products such
          as the Nokia 7710 which has full Internet browsing capability and smartphone functionality".
  [NOK-20F05] 20-F 2005, filed 2 Mar 2006. READ. 2005: 265 million, 33% of 795 million.
  [NOK-20F06] 20-F 2006, filed 12 Mar 2007. READ. 2006: 347 million, 36% of 978 million; leadership "a position the
          company has held since 1998"; Olli-Pekka Kallasvuo (b. 1953) President and CEO from 1 Jun 2006.
  [NOK-20F07] 20-F 2007, filed 20 Mar 2008. READ. "Our total mobile device volume for 2007 was 437 million units";
          market 1.14 billion; "our estimated full-year global market share was 38%"; "converged devices (smartphones), our
          estimated market share was approximately 50% in 2007"; entry-level (<EUR 50) share "over 50%"; top-five makers
          82% of the market; "In 2007, we announced plans to expand the S60 user interface to support touch screen
          functionality"; close 28 Dec 2007 EUR 26.52; 3,982,811,957 shares issued incl. 136,862,005 held by the Group.
  [NOK-6K-Q407] Nokia Q4/FY2007 results, Form 6-K, 24 Jan 2008. READ. "estimated device market share of 40%, up from 39%
          in Q3 2007 and up from 36% in" Q4 2006.
  [NOK-20F08] 20-F 2008, filed 5 Mar 2009. READ. "We shipped a total of 468 million mobile devices in 2008"; market 1.21
          billion; share 39% "a position Nokia has held since 1998"; net sales 2004-2008 EUR 29,371 / 34,191 / 41,121 /
          51,058 / 50,710M, operating profit 4,326 / 4,639 / 5,488 / 7,985 / 4,966M (group, incl. Nokia Siemens Networks
          from 1 Apr 2007); Devices & Services 2007 net sales EUR 37,705M, operating profit EUR 7,584M (20.1% margin); 2008
          EUR 35,099M / 5,816M; Helsinki price: 2007 high EUR 28.60 (Q4); 2008 low 9.95; 125,829 employees end-2008.
  [NOK-20F09] 20-F 2009. READ. 2009 volumes 432 million; share 38% (2009 definition) or 34% (revised 2010 definition, not
          comparable with 2008); converged devices 67.8 million (2009) vs 60.6 million (2008).
  [NOK-20F10] 20-F 2010, filed 11 Mar 2011. READ. Industry 1.43 billion units; Nokia share 32% (2010) vs 34% (2009,
          revised definition); Kallasvuo CEO "until September 20, 2010", Stephen Elop "as from September 21, 2010".
  [NOK-20F11] 20-F 2011, filed 8 Mar 2012. READ. Share 26% (2011, Nokia estimate) vs 32% (2010), "decline primarily
          driven by market share losses in the smartphones segment"; volumes 417.1 million (2011), 452.9 million (2010);
          Smart Devices 103.6M (2010) -> 77.3M (2011), Mobile Phones 349.2M -> 339.8M; 130,050 employees end-2011; Apple:
          14 Jun 2011 settlement of all patent litigation, "a one-time payment payable by Apple and on-going royalties to
          be paid by Apple to Nokia for the term of the agreement".
  [NOK-20F12] 20-F 2012, filed 7 Mar 2013. READ. "According to Strategy Analytics, Nokia's mobile device volume market
          share was 21% in 2012, compared to 27% in 2011"; volumes 335.6 million; Smart Devices 35.1M (-55%), Mobile Phones
          300M; net sales 2008-2012 EUR 50,710 / 40,984 / 42,446 / 38,659 / 30,176M; operating profit 4,966 / 1,197 / 2,070
          / (1,073) / (2,303)M; D&S operating profit EUR 3,540M (2010), 884M (2011), loss 1,100M (2012); April 2011 plan to
          cut about 4,000 jobs by end-2012; June 2012 actions "expected to lead to a total reduction of up to 10 000
          positions globally by the end of 2013", incl. closing the Salo factory; "approximately EUR 50 billion in research
          and development" over two decades, ~10,000 patent families; Helsinki price 2012: high 4.46, low 1.33 (Q3); close
          28 Dec 2012 EUR 2.93; 3,744,956,052 shares incl. 33,971,118 held by the Group; Ollila Chairman until 3 May 2012,
          Risto Siilasmaa Chairman from 3 May 2012.
  [NOK-20F13] 20-F 2013, filed 30 Apr 2014. READ. Mobile Phones "shipped more than 200 million mobile devices" in 2013;
          Elop resigned from the Board 3 Sep 2013, Siilasmaa interim CEO from 3 Sep 2013 (to 30 Apr 2014).
  [NOK-20F15] 20-F 2015, filed 1 Apr 2016. READ. Alcatel Lucent: announced 15 Apr 2015, "all-share transaction valued at
          EUR 15.6 billion on a fully diluted basis", EUR 0.55 new Nokia share per ALU share, control 4-5 Jan 2016, settled
          7 Jan 2016; "more than 40 000 research scientists and engineers"; Bell Labs; HERE sold to Audi, BMW and Daimler
          "valued at EUR 2.8 billion", announced 3 Aug 2015, closed 4 Dec 2015.
  [NOK-20F25] 20-F 2025, filed 5 Mar 2026. READ. Net sales EUR 19,889M (2024: 19,220); by customer: telecom providers
          15,313, AI & Cloud + Mission Critical Enterprise & Defense 3,085, licensees 1,501, other (10); "Average number of
          employees in 2025 ~78 000" (78,005), regional split incl. India 18 300, Europe 33 000, North America 10 000;
          India net sales EUR 1,534M (2024: 1,373; 2023: 2,842); own factory "Chennai: Base Stations, Radio Controllers and
          Transmission Systems, Fixed Networks" 15 500 m2, the largest owned production site listed (Oulu 11 500, Allentown
          2 400, Sunnyvale 2 300 m2); "26 000+ patent families"; "8 000+ patent
          families declared as essential to 5G standards"; "more than 250 licensees across all our programs, including
          companies like Apple, Samsung, Lenovo, and Mercedes-Benz"; HMD: 2016 exclusive 10-year licence for Nokia-branded
          phones and tablets; Aug 2023 amended to expire by March 2026; Oct 2025 "extend the license period for the
          Nokia-branded feature phones until March 2029 for limited countries"; Nokia holds a stake in HMD since 2020;
          NVIDIA: 166,389,351 new shares at USD 6.01 (USD 1,000M) in 2025; 5,742,239,696 shares issued, 159,705,525 held
          by the Group (31 Dec 2025).
  [NOK-Q4-2025] "Nokia Corporation Financial Report for Q4 2025 and full year 2025", 29 Jan 2026 (nokia.com newsroom).
          READ. Reported net sales FY2025 EUR 19,889M (+3%), Q4 6,125M; reported operating profit FY 885M; comparable
          operating profit FY 2,024M; President and CEO Justin Hotard.
  [NOK-Q3-2026] "Nokia Corporation Interim Report for Q3 2026", 22 Oct 2026 08:00 EEST (nokia.com newsroom). READ. Net
          sales EUR 5,154M (Q3'25: 4,700) +10% reported, +9% constant currency; Q1-Q3 14,402M (+7%); comparable operating
          profit 605M (+35%), margin 11.7%; reported operating profit 196M; AI & Cloud net sales +123%, "EUR 1.5 billion in
          new orders"; full-year 2026 comparable operating profit outlook EUR 2.1-2.6 billion unchanged; dividend EUR 0.03.
  [NOK-WEB] nokia.com/we-are-nokia (read 29 Dec 2026). READ. "160 years in business"; "150+ countries served"; "4.4bn+
          mobile subscriptions supported by Nokia networks"; "26,000+ patent families"; "10 Nobel Prizes"; timeline: "1991
          GSM call: The world's first Global System for Mobile Communications (GSM) call is made using Nokia equipment.";
          "1947 Transistor: We invent the transistor" (Bell Labs, now Nokia Bell Labs).
  [NOK-SALE14] Nokia release, 25 Apr 2014. READ. Completed the sale; "Nokia's manufacturing facilities in Chennai in India
          and Masan in the Republic of Korea not transferring to Microsoft"; expected final price "slightly higher than the
          earlier-announced transaction price of EUR 5.44 billion".
  [NOK-6K-2011] Nokia stock exchange release, 11 Feb 2011 9.30 CET (Form 6-K). READ. "Nokia would adopt Windows Phone as its
          principal smartphone strategy"; Elop at the London news conference: "It's now a three-horse race."; "non-binding
          term sheet".
  [NOK-SNAKE] Nokia Conversations blog (archived on blogs.windows.com/devices): 20 Jan 2009 and 2 Feb 2012. READ. "Snake
          first appeared on a Nokia device in 1997 on the Nokia 6110"; adapted by Taneli Armanto; "on over 400 million
          mobile phones" (2012; "an estimated 350 million devices" in 2009); its history "dates back to early-day computers".
  [MS-2013] Microsoft release, 3 Sep 2013 (news.microsoft.com). READ*. "Microsoft will pay EUR 3.79 billion to purchase
          substantially all of Nokia's Devices & Services business"; "EUR 1.65 billion to license Nokia's patents"; "for a
          total transaction price of EUR 5.44 billion in cash"; "approximately 32,000 people are expected to transfer".
  [MS-10K14] Microsoft Form 10-K FY2014, filed 31 Jul 2014. READ. "total purchase price of $9.5 billion, including cash
          acquired of $1.5 billion"; cash $7.1B + Nokia's repurchase of convertible notes $2.1B; "greater than the $7.2
          billion disclosed previously".
  [MS-2014] Microsoft release, 17 Jul 2014 (8-K ex. 99.1). READ. "elimination of up to 18,000 positions over the next year.
          Of the total, about 12,500 professional and factory positions" relate to the Nokia Devices and Services business.
  [MS-2015] Microsoft release, 8 Jul 2015 (8-K ex. 99.1). READ. "reduction of up to 7,800 positions, primarily in the phone
          business"; "impairment charge of approximately $7.6 billion related to assets associated with the acquisition of
          the Nokia Devices and Services (NDS) business"; restructuring charge "$750 million to $850 million".
  [APPLE-07] Apple newsroom, "Apple Reinvents the Phone with iPhone", 9 Jan 2007. READ. US availability "June 2007".
  [TMO-08] T-Mobile newsroom, "T-Mobile Unveils the T-Mobile G1 - the First Phone Powered by Android", 22/23 Sep 2008.
          READ. In US stores "beginning Oct. 22".
  [ENG-MEMO] Engadget (Chris Ziegler), 8 Feb 2011, "Nokia CEO Stephen Elop rallies troops in brutally honest 'burning
          platform' memo? (update: it's real!)". READ (full memo printed). Update: "We've now heard from multiple trusted
          sources that this memo is indeed real, and was posted to an internal Nokia employee system." Quotes in MEMO below.
  [VH-ASQ16] Timo O. Vuori (Aalto) & Quy N. Huy (INSEAD), "Distributed Attention and Shared Emotions in the Innovation
          Process: How Nokia Lost the Smartphone Battle", Administrative Science Quarterly 61(1): 9-51, 2016 (online 2015),
          DOI 10.1177/0001839215606951. READ (full PDF). 76 interviews, Nov 2012 - Feb 2014; abstract on shared fear and
          "temporal myopia"; "cognitive inertia ... cannot be seen as a plausible or sufficient explanation for Nokia's
          failure"; informant: "We knew [the iPhone] was coming out about a year in advance."; informant: "[We sold] the
          classic smartphones with old-fashioned keyboards in such goddamn huge numbers that some people questioned why we
          should even make touch-screen phones"; Table 1 shares, all phones (smartphones): 2007 38% (49%), 2008 36% (41%),
          2009 36% (39%), 2010 29% (34%); "By the end of 2007, half of all smartphones sold in the world were Nokias, while
          Apple's iPhone had a mere 5 percent" (Gartner, 2009); Nokia's "first touch-phone, 5800 (Oct.)" 2008; N8 (2010)
          "first high-end, touch-only phone to match iPhone".
  [INSEAD-15] INSEAD Knowledge, Huy & Vuori, "Who Killed Nokia? Nokia Did", 22 Sep 2015. READ*. Rejects "that Nokia was
          technically inferior to Apple", "that the company was complacent" and "that its leaders didn't see the disruptive
          iPhone coming": "We argue that it was none of the above."; "top managers were afraid of the external environment
          and not meeting their quarterly targets"; "afraid to publicly acknowledge the inferiority of Symbian"; 5800 about
          "one and a half years late".
  [GWR] Guinness World Records, "Biggest-selling mobile phone" (read 29 Dec 2026). READ. Nokia 1100, "launched in 2003 and
          known by its developers simply as 'The Penny', has shipped more than 250 million units"; "particularly in India".
  [KW-07] Knowledge@Wharton, 23 Aug 2007, "How Did Nokia Succeed in the Indian Mobile Market...". READ. India "has some 170
          million subscribers"; Nokia "commands a 58% market share for mobile phones"; GSM "as high as 70%"; started in India
          after the 1994 opening (Nokia India's head on "the landscape in 1995"); Chennai plant total production "has crossed
          25 million handsets"; "The Nokia 1100, the first made-for-India phone"; a torch in the phone.
  [PTI-06] PTI via Business Standard, 11 Mar 2006. READ. Sriperumbudur plant inaugurated by Finland's Prime Minister; "the
          10th globally"; production "on January 2, 2006"; "completed in a record period of 23 weeks"; Nokia "started its
          mobile operations in India in 1995". [CD-06] Converge Digest, 9 Mar 2006. READ. "currently employs 1100 people".
  [AFP-14] AFP via phys.org, 7 Oct 2014. READ. Halting production; "employs 7,000 workers"; tax dispute; Microsoft ending the
          contract on 1 Nov. [REG-14] The Register, 7 Oct 2014. READ. Nokia statement: "suspend handset production at the
          Sriperumbudur facility from 1st November"; "estimated 6,600 workers" (April 2014); "around 13 million devices per
          month" (The Register's figure, unsourced: not for screen). [PCW-14] PCWorld/IDG, 7 Oct 2014. READ. Assets "frozen
          by Indian federal authorities in a dispute over taxes".
  [RCR-04] RCR Wireless, 2 Nov 2004. READ. Nokia 7710 "with pen input includes a wide touch screen with 65,536 colors".
  [CJR-12] Columbia Journalism Review (The Audit), 20 Jul 2012, on the WSJ page-one story of 19 Jul 2012. READ. WSJ quoted:
          "More than seven years before Apple Inc. rolled out the iPhone, the Nokia team showed a phone with a color touch
          screen set above a single button."; late-1990s secret tablet "with a wireless connection and touch screen"; Frank
          Nuovo: "We had it completely nailed."; CJR: Nokia "valued at more than $300 billion in 2000 has shed 98 percent of
          its value and is worth just $7 billion today". The WSJ original is paywalled: SECOND for anything beyond CJR.
  [CW-11] Computerworld, 9 Feb 2011 (Gartner 2010). READ. Symbian 37.6% of smartphones (2010) vs 46.9% (2009); Nokia 461
          million phones, 28.9% of all phones (2010). [ENG-11] Engadget, 10 Feb 2011 (Gartner). READ. Symbian 32.6% in Q4
          2010; "Android to overtake Nokia's Symbian unit sales during the fourth quarter of 2010".
  [TC-10] TechCrunch, 23 Feb 2010 (Gartner table). READ. Smartphone OS 2009 (2008): Symbian 46.9% (52.4%), RIM 19.9%
          (16.6%), iPhone OS 14.4% (8.2%), Android 3.9%.
  [CW-09] Computerworld / eWeek, Mar 2009 (Gartner). READ. Nokia's smartphone share 40.8% in Q4 2008 vs 50.9% in Q4 2007;
          Symbian 47.1% vs 62.3%.
  [GART-SECOND] Gartner tables seen only in reposts/snippets: Nokia smartphones 2007 49.4%, 2008 43.7% (Mar 2009);
          Symbian 11.7% Q4 2011 (Feb 2012), 1.2% Q4 2012 (Feb 2013); all phones 2012 19.1% (333.9M), 2013 13.9% (250.8M)
          (Feb 2014); Q2 2013 14.0% (Aug 2013, via 035). SECOND.
  [ETLA-02] ETLA Discussion Paper 811, Ali-Yrkko & Hermans, "Nokia in the Finnish Innovation System", 19 Jun 2002. READ.
          Nokia's share of Finnish exports "close to one fourth"; 2001 share of GDP 2.8%; 2000 "contribution ... to GDP
          growth, was 1.7 percentage points, when the total GDP growth was 5.6 percent"; "almost one third of the total GDP
          growth in 2000"; ~one third of all Finnish R&D (2001); ~24,000 employees in Finland.
  [ETLA-10] ETLA B244, Ali-Yrkko (ed.), "Nokia and Finland in a Sea of Change", 2010. READ. "In 1995, Nokia's share of the
          Finnish GDP was only 1 percent, but five years later, in 2000, the share had quadrupled to as much as 4 percent";
          2008: 36.9% of all Finnish R&D, 9% of corporate taxes. (Method differs from ETLA-02: 2.8% vs 2.9-3.8% for 2001.)
  [ECB] ECB euro reference rates, 28 Dec 2026. READ. EUR 1 = USD 1.0677 = INR 99.8255.
  [SA-MCAP] stockanalysis.com (data: S&P Global Market Intelligence), read 29 Dec 2026. SECOND. Nokia market cap EUR 43.76B
          on 28 Dec 2026 (Helsinki close EUR 7.728); EUR 31.17B on 30 Dec 2025.
  [BT-12] BusinessTech (South Africa), Jul 2012. SECOND. Share price "peaked at EUR 65 in June 2000", market value then over
          EUR 300 billion; about EUR 5.7 billion in early July 2012.
  [AA-23] Android Authority, Sep 2023: HMD to sell phones under its own name alongside Nokia. SECOND. [HEISE-25] heise, 2025:
          Nokia not seeking a new smartphone licensee. SECOND.
  [WIKI] Pointer only, never on screen: founding day 12 May 1865; billionth Nokia phone = a 1100 sold in Nigeria, 2005
          (AFP via Developing Telecoms, SECOND). [COMMONS] Wikimedia Commons file pages (see PHOTOS).
"""

# ===================================================================================================================
# ===================== THE MODEL BLOCK: pipeline/specs/L033_nokia_research.py lines 205-733, VERBATIM =================
# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================
# ===================================================================================================================
B, M = 1e9, 1e6

# ================================================================ 1. paper, rubber, cables (1865-1991)
FOUNDED = 1865                       # [NOK-20F14] Idestam's first wood pulp mill, Tammerkoski Rapids (Tampere)
FOUNDER = "Fredrik Idestam, mining engineer"
NAMED_NOKIA_AB = 1871                # [NOK-20F14] after a second mill on the Nokianvirta river
MERGER = 1967                        # [NOK-20F14] Nokia AB + Finnish Rubber Works + Finnish Cable Works
RUBBER_WORKS_FOUNDED, CABLE_WORKS_FOUNDED = 1898, 1912
BUSINESSES_1967 = ("rubber", "cable", "forestry", "electronics", "power generation")      # [NOK-20F14] "five businesses"
ELECTRONICS_DEPT = 1960              # [NOK-20F14] at the Cable Works (radio transmission equipment)
NMT_CAR_PHONE = 1982                 # [NOK-20F14] "world's first car phone for the Nordic Mobile Telephone analog standard"
FIRST_GSM_CALL = "1 Jul 1991"        # [NOK-20F14] Nokia phone, Nokia-built network, operator Radiolinja; [NOK-WEB] "1991"
DIVESTED_1989_1996 = ("paper", "personal computers", "rubber", "footwear", "chemicals", "power plant", "cable",
                      "aluminum", "television")                          # [NOK-20F14]
YEARS_IN_BUSINESS_NOKIA_SAYS = 160   # [NOK-WEB] "160 years in business" (2025 = 160th year)

# ================================================================ 2. the bet (1992-2000)
OLLILA_CEO = (1992, 2006)            # [NOK-20F01] President & CEO from 1992; [NOK-20F06] CEO until 1 Jun 2006
OLLILA_CHAIR = (1999, "3 May 2012")  # [NOK-20F01] Chairman since 1999; [NOK-20F12] until 3 May 2012
KALLASVUO_CEO = ("1 Jun 2006", "20 Sep 2010")       # [NOK-20F06] [NOK-20F10]
ELOP_CEO = ("21 Sep 2010", "3 Sep 2013")            # [NOK-20F10]; left for Microsoft at the deal [NOK-20F13] [NOK-SALE14]
SIILASMAA = dict(chair_from="3 May 2012", interim_ceo=("3 Sep 2013", "30 Apr 2014"))     # [NOK-20F12] [NOK-20F13]
WORLD_NO1_FROM = 1998                # [NOK-20F06] [NOK-20F07] [NOK-20F08] "a position Nokia has held since 1998"
INDIA_ENTRY = 1995                   # [PTI-06] "started its mobile operations in India in 1995"; [KW-07]

# Group net sales and operating profit, EUR million (incl. networks; NSN consolidated from 1 Apr 2007)
NET_SALES = {1997: 8_849, 1998: 13_326, 1999: 19_772, 2000: 30_376, 2001: 31_191,           # [NOK-20F01]
             2004: 29_371, 2005: 34_191, 2006: 41_121, 2007: 51_058, 2008: 50_710,           # [NOK-20F08]
             2009: 40_984, 2010: 42_446, 2011: 38_659, 2012: 30_176,                         # [NOK-20F12]
             2024: 19_220, 2025: 19_889}                                                     # [NOK-20F25] [NOK-Q4-2025]
OP_PROFIT = {1997: 1_422, 1998: 2_489, 1999: 3_908, 2000: 5_776, 2001: 3_362,
             2004: 4_326, 2005: 4_639, 2006: 5_488, 2007: 7_985, 2008: 4_966,
             2009: 1_197, 2010: 2_070, 2011: -1_073, 2012: -2_303, 2025: 885}               # 2025 = reported
# Devices & Services (the phone business alone), EUR million
DS = {2006: dict(op=4_865), 2007: dict(sales=37_705, op=7_584, margin=0.201), 2008: dict(sales=35_099, op=5_816),
      2010: dict(op=3_540), 2011: dict(op=884), 2012: dict(op=-1_100)}                      # [NOK-20F08] [NOK-20F12]

# Finland (ETLA; Nokia's own data + Statistics Finland)
FINLAND = dict(gdp_share_1995=0.01, gdp_share_2000=0.04,                 # [ETLA-10]
               gdp_growth_2000=0.056, nokia_contrib_2000_pp=1.7,         # [ETLA-02] -> "almost one third" of 2000 growth
               exports_share_2002="close to one fourth",                 # [ETLA-02] (direct exports)
               rd_share_2001="close to one third", rd_share_2008=0.369,  # [ETLA-02] [ETLA-10]
               finnish_staff_2002=24_000)                                # [ETLA-02] ~1.1% of the Finnish workforce

# ================================================================ 3. the peak (2003-2008)
# Nokia's OWN estimate of its share of ALL mobile phones (definitions changed; 2011-12 per Strategy Analytics)
SHARE_NOKIA_EST = {1997: 19, 2000: 32, 2001: 37, 2002: 38, 2003: 38, 2004: 32, 2005: 33, 2006: 36, 2007: 38,
                   2008: 39, 2009: 34, 2010: 32, 2011: 26, 2012: 21}
SHARE_NOTES = {2000: "'around 32%'", 2001: "'about 37%'", 2003: "'slightly above 38%'",
               2009: "34% on the 2010 definition (38% on the old one, comparable with 2008's 39%)",
               2010: "revised definition", 2011: "Nokia estimate (Strategy Analytics: 27%)",
               2012: "Strategy Analytics, quoted in Nokia's 20-F"}
SHARE_Q4_2007 = 40                   # [NOK-6K-Q407] the peak quarter (Nokia estimate)
MOTOROLA_SHARE_2001 = 15             # [NOK-20F01] "approximately 15% in 2001" (Nokia ~37%): No. 2 had well under half
SHARE_2011_SA = 27                   # [NOK-20F12]
SHARE_GARTNER = {2010: 28.9, 2012: 19.1, 2013: 13.9}   # 2010 [CW-11] READ; 2012-13 [GART-SECOND] SECOND
SHARE_GARTNER_Q2_2013 = 14.0         # 035 / [GART-SECOND]
# Smartphones
SMART_SHARE_NOKIA_EST_2007 = 50      # [NOK-20F07] "approximately 50%"; [VH-ASQ16] "half of all smartphones"
SMART_SHARE_GARTNER_Q4 = {"Q4 2007": 50.9, "Q4 2008": 40.8}             # [CW-09]
SMART_SHARE_VH = {2007: 49, 2008: 41, 2009: 39, 2010: 34}                # [VH-ASQ16] Table 1 (mixed sources, Gartner et al.)
IPHONE_SMART_SHARE_END_2007 = 5      # [VH-ASQ16] citing Gartner 2009
SYMBIAN_SHARE = {2008: 52.4, 2009: 46.9, 2010: 37.6}                     # [TC-10] [CW-11] Gartner, smartphones sold
SYMBIAN_Q4 = {"Q4 2010": 32.6, "Q4 2011": 11.7, "Q4 2012": 1.2}          # [ENG-11] READ; 2011-12 SECOND
IPHONE_OS_SHARE = {2008: 8.2, 2009: 14.4}                                # [TC-10]
# Units (millions of phones shipped by Nokia)
UNITS_M = {2001: 140, 2002: 152, 2003: 179.3, 2004: 207.7, 2005: 265, 2006: 347, 2007: 437, 2008: 468,
           2009: 432, 2010: 452.9, 2011: 417.1, 2012: 335.6}            # 20-Fs 2001-2012
INDUSTRY_UNITS_B = {2003: 0.471, 2004: 0.643, 2005: 0.795, 2006: 0.978, 2007: 1.14, 2008: 1.21, 2010: 1.43}
UNITS_2013_GARTNER_M = 250.8         # [GART-SECOND] sales to end users (different measure)
SMART_DEVICES_M = {2008: 60.6, 2009: 67.8, 2010: 103.6, 2011: 77.3, 2012: 35.1}   # [NOK-20F09] [NOK-20F11] [NOK-20F12]
EMPLOYEES_END = {2008: 125_829, 2011: 130_050}   # incl. Nokia Siemens Networks (73,686 of 2011's)

# The 1100 and India
N1100 = dict(launched=2003, units_m=250, nickname="The Penny")           # [GWR] "more than 250 million units"
INDIA_2007 = dict(subscribers_m=170, nokia_share=0.58, gsm_share=0.70, chennai_units_m=25)   # [KW-07] Aug 2007
CHENNAI = dict(production_start="2 Jan 2006", inaugurated="11 Mar 2006", nth_factory=10, build_weeks=23,
               staff_at_opening=1_100, staff_2013_14=(6_600, 7_000), not_sold_to_ms="25 Apr 2014",
               suspended="1 Nov 2014")                                   # [PTI-06] [CD-06] [NOK-SALE14] [REG-14] [AFP-14]
SNAKE = dict(first_phone="Nokia 6110", year=1997, phones_m_2012=400)     # [NOK-SNAKE] "over 400 million" (2012)

# Share price (Helsinki, EUR, split-adjusted as reported) and shares
PRICE = {"2000 high (Q2)": 64.88, "2007 high (Q4)": 28.60, "28 Dec 2007 close": 26.52,
         "2012 low (Q3)": 1.33, "28 Dec 2012 close": 2.93, "31 Dec 2013 close": 5.82,
         "28 Dec 2026 close": 7.728}         # 20-F 2001/2008/2007/2012/2013; last: [SA-MCAP] SECOND
SHARES_AVG_2000 = 4_673e6                    # [NOK-20F01] average basic shares, 2000
SHARES_2007 = 3_982_811_957 - 136_862_005    # [NOK-20F07] issued minus held by the Group (31 Dec 2007)
SHARES_2012 = 3_744_956_052 - 33_971_118     # [NOK-20F12]
SHARES_2025 = 5_742_239_696 - 159_705_525    # [NOK-20F25]
MCAP_LATEST = (43.76 * B, "28 Dec 2026", "[SA-MCAP] SECOND (S&P Global data)")
MCAP_CJR_2000_USD, MCAP_CJR_JUL2012_USD = 300 * B, 7 * B   # [CJR-12] "more than $300 billion" / "just $7 billion"

# ================================================================ 4. the fall (2007-2012)
IPHONE_ANNOUNCED, IPHONE_US_SALE = "9 Jan 2007", "June 2007"            # [APPLE-07]
ANDROID_G1 = dict(unveiled="23 Sep 2008", on_sale_us="22 Oct 2008")     # [TMO-08]
NOKIA_7710_ANNOUNCED = "2 Nov 2004"  # [RCR-04] touch screen + pen; [NOK-20F04] names the 7710
NOKIA_5800 = "Oct 2008"              # [VH-ASQ16] "first touch-phone"; [INSEAD-15] "one and a half years late"
NOKIA_N8 = "2010"                    # [VH-ASQ16] first high-end touch-only phone to match the iPhone
S60_TOUCH_PLAN = 2007                # [NOK-20F07] touch support for S60 announced in 2007 (the iPhone's year)
MEMO_PUBLISHED = "8 Feb 2011"        # [ENG-MEMO]
MS_PARTNERSHIP = "11 Feb 2011"       # [NOK-6K-2011]
MEMO = {   # exact words, Engadget's full text (8 Feb 2011). Narrator attributes: "Nokia's CEO, in a memo to staff, Feb 2011"
    "platform": "Nokia, our platform is burning.",
    "standing": 'We too, are standing on a "burning platform," and we must decide how we are going to change our '
                'behaviour.',
    "iphone": "The first iPhone shipped in 2007, and we still don't have a product that is close to their experience.",
    "android": "Android came on the scene just over 2 years ago, and this week they took our leadership position in "
               "smartphone volumes. Unbelievable.",
    "fell_behind": "We fell behind, we missed big trends, and we lost time.",
    "hindsight": "At that time, we thought we were making the right decisions; but, with the benefit of hindsight, we now "
                 "find ourselves years behind.",
    "ecosystems": "The battle of devices has now become a war of ecosystems",
    "gasoline": "We poured gasoline on our own burning platform.",
    "symbian": "At the midrange, we have Symbian. It has proven to be non-competitive in leading markets like North "
               "America.",
    "meego": "We thought MeeGo would be a platform for winning high-end smartphones. However, at this rate, by the end of "
             "2011, we might have only one MeeGo product in the market.",
    "shenzhen": "In 2008, MediaTek supplied complete reference designs for phone chipsets, which enabled manufacturers in "
                "the Shenzhen region of China to produce phones at an unbelievable pace.",
}
Q_THREE_HORSE = "It's now a three-horse race."                          # Elop, London, 11 Feb 2011 [NOK-6K-2011]
Q_VH_KNEW = "We knew [the iPhone] was coming out about a year in advance."   # anonymous manager [VH-ASQ16]
Q_VH_KEYBOARDS = ("[We sold] the classic smartphones with old-fashioned keyboards in such goddamn huge numbers that some "
                  "people questioned why we should even make touch-screen phones")   # anonymous manager [VH-ASQ16]
Q_INSEAD_NONE = "We argue that it was none of the above."               # Huy & Vuori [INSEAD-15]
Q_INSEAD_TARGETS = "top managers were afraid of the external environment and not meeting their quarterly targets"
Q_WSJ_NAILED = "We had it completely nailed."                           # Frank Nuovo, ex-chief designer, WSJ via [CJR-12]
JOB_CUTS_NOKIA = {"Apr 2011": 4_000, "Jun 2012": 10_000}                # [NOK-20F12] ("about", "up to")
SALO_CLOSED = 2012                   # [NOK-20F12] Finnish phone factory

# ================================================================ 5. the sale (2013-2015)
NSN_BUYOUT = dict(price=1_700, announced="1 Jul 2013", closed="7 Aug 2013")          # [NOK-20F14]
DEAL = dict(announced="3 Sep 2013", closed="25 Apr 2014", business=3_790, licence=1_650, total=5_440,
            staff_to_ms=32_000)      # [MS-2013] [NOK-20F14] [NOK-SALE14]
MS = dict(total_purchase_usd=9.5 * B, cash_acquired_usd=1.5 * B, cash_paid_usd=7.1 * B, notes_usd=2.1 * B,
          announced_usd=7.2 * B,                                                         # [MS-10K14]
          cuts_2014=18_000, cuts_2014_nokia=12_500,                                       # [MS-2014] 17 Jul 2014
          impairment_usd=7.6 * B, cuts_2015=7_800)                                        # [MS-2015] 8 Jul 2015

# ================================================================ 6. the survival (2014-2026)
ALU = dict(announced="15 Apr 2015", value=15_600, ratio=0.55, settled="7 Jan 2016", researchers=40_000)   # [NOK-20F15]
HERE_SALE = dict(value=2_800, announced="3 Aug 2015", closed="4 Dec 2015", buyers=("Audi", "BMW", "Daimler"))
BELL_LABS = dict(transistor=1947, nobel_prizes=10)                     # [NOK-WEB] (via Alcatel-Lucent, 2016)
APPLE_SETTLEMENT = "14 Jun 2011"     # [NOK-20F11] one-time payment + ongoing royalties (amounts confidential)
LICENSEES = dict(count_min=250, named=("Apple", "Samsung", "Lenovo", "Mercedes-Benz"))   # [NOK-20F25]
PATENT_FAMILIES = dict(y2012=10_000, y2025=26_000, five_g_essential=8_000)            # [NOK-20F12] [NOK-20F25]
GSM_TODAY_SUBS = 4.4 * B             # [NOK-WEB] "4.4bn+ mobile subscriptions supported by Nokia networks"
FY25 = dict(released="29 Jan 2026", net_sales=19_889, prev=19_220, op_reported=885, op_comparable=2_024,
            telecom=15_313, ai_enterprise=3_085, licensees=1_501, other=-10,
            employees_avg=78_005, employees_india=18_300, india_sales=1_534,
            chennai_m2=15_500, oulu_m2=11_500, allentown_m2=2_400, sunnyvale_m2=2_300)    # [NOK-Q4-2025] [NOK-20F25]
Q3_26 = dict(released="22 Oct 2026", net_sales=5_154, prev=4_700, growth_cc=0.09, ytd=14_402, ytd_prev=13_443,
             op_comparable=605, op_comparable_prev=448, op_reported=196, margin_comparable=0.117,
             ai_cloud_growth=1.23, outlook=(2_100, 2_600), ceo="Justin Hotard")         # [NOK-Q3-2026]
HMD = dict(licence_from=2016, exclusive_to="March 2026", feature_phones_to="March 2029 (limited countries)",
           nokia_stake_since=2020)   # [NOK-20F25]
NVIDIA = dict(shares=166_389_351, price_usd=6.01, total_usd=1.0 * B)    # [NOK-20F25] (2025)
ECB = dict(date="28 Dec 2026", usd=1.0677, inr=99.8255)                 # [ECB]
CRORE, LAKH_CRORE = 1e7, 1e12

# ================================================================ derived values (computed, then asserted)
years_founded_to_merger = MERGER - FOUNDED                                 # 102
years_merger_to_no1 = WORLD_NO1_FROM - MERGER                              # 31
share_mult_1997_2007 = SHARE_NOKIA_EST[2007] / SHARE_NOKIA_EST[1997]        # 19% -> 38% = 2x
sales_mult_1997_2007 = NET_SALES[2007] / NET_SALES[1997]                    # x5.8
phones_per_day_2008 = UNITS_M[2008] * M / 366                               # 2008 was a leap year
phones_per_sec_2008 = phones_per_day_2008 / 86_400
phones_per_day_2007 = UNITS_M[2007] * M / 365
units_share_check_2007 = UNITS_M[2007] / (INDUSTRY_UNITS_B[2007] * 1000)    # 437 / 1,140 = 38.3%
units_share_check_2008 = UNITS_M[2008] / (INDUSTRY_UNITS_B[2008] * 1000)    # 468 / 1,210 = 38.7%
n1100_vs_india_subs = N1100["units_m"] / INDIA_2007["subscribers_m"]        # 250M 1100s vs 170M Indian subscribers (2007)
n1100_vs_2008_units = N1100["units_m"] / UNITS_M[2008]                      # = 53% of Nokia's best year
ds_profit_vs_deal = DS[2007]["op"] / DEAL["total"]                          # one year's phone profit vs whole deal
ds_profit_vs_business = DS[2007]["op"] / DEAL["business"]
ds_sales_2007_vs_group_2025 = DS[2007]["sales"] / NET_SALES[2025]          # phone unit 2007 vs all of Nokia 2025
group_2025_vs_2007 = NET_SALES[2025] / NET_SALES[2007]
mcap_2000_high = PRICE["2000 high (Q2)"] * SHARES_AVG_2000                  # ≈ EUR 303B (intraday high x avg shares)
mcap_2007 = PRICE["28 Dec 2007 close"] * SHARES_2007                       # ≈ EUR 102B
mcap_2012 = PRICE["28 Dec 2012 close"] * SHARES_2012                       # ≈ EUR 10.9B
mcap_2012_low = PRICE["2012 low (Q3)"] * SHARES_2012                       # ≈ EUR 4.9B (at the lowest quote)
mcap_fall_2007_2012 = 1 - mcap_2012 / mcap_2007                            # ≈ 89%
price_fall_peak2007_low2012 = 1 - PRICE["2012 low (Q3)"] / PRICE["2007 high (Q4)"]   # ≈ 95%
price_fall_2000_low2012 = 1 - PRICE["2012 low (Q3)"] / PRICE["2000 high (Q2)"]       # ≈ 98% (CJR: "98 percent")
deal_vs_mcap_2007 = DEAL["total"] * M / mcap_2007                          # ≈ 5.3%
deal_vs_mcap_2000 = DEAL["total"] * M / mcap_2000_high                     # ≈ 1.8%
mcap_2007_vs_deal = mcap_2007 / (DEAL["total"] * M)                        # ≈ 19x
mcap_latest_vs_2007 = MCAP_LATEST[0] / mcap_2007                           # ≈ 43%
mcap_latest_check = PRICE["28 Dec 2026 close"] * SHARES_2025              # vs aggregator's 43.76B (shares changed in 2026)
smart_fall_2010_2012 = 1 - SMART_DEVICES_M[2012] / SMART_DEVICES_M[2010]   # ≈ 66%
symbian_drop_2008_2010 = SYMBIAN_SHARE[2008] - SYMBIAN_SHARE[2010]         # 14.8 points in two years
years_iphone_to_memo = 2011 - 2007
years_iphone_to_sale = 2013 - 2007                                         # the "6 years" (Sep 2013 announcement)
impairment_vs_purchase = MS["impairment_usd"] / MS["total_purchase_usd"]   # ≈ 80% of Microsoft's own total
impairment_vs_announced = MS["impairment_usd"] / MS["announced_usd"]       # > 100% of the announced $7.2B
ms_jobs_total = MS["cuts_2014_nokia"] + MS["cuts_2015"]                    # 20,300 (2015 cuts "primarily" phones)
nokia_jobs_total = JOB_CUTS_NOKIA["Apr 2011"] + JOB_CUTS_NOKIA["Jun 2012"] # 14,000 announced (about / up to)
alu_vs_deal = ALU["value"] / DEAL["total"]                                 # Nokia bought ALU for ~2.9x the phone deal
fy25_growth = NET_SALES[2025] / NET_SALES[2024] - 1                        # +3.5% ("3%")
q3_growth = Q3_26["net_sales"] / Q3_26["prev"] - 1                         # +9.7% reported ("10%")
q3_op_growth = Q3_26["op_comparable"] / Q3_26["op_comparable_prev"] - 1    # +35%
india_staff_share = FY25["employees_india"] / 78_000                       # ≈ 23.5%: "nearly 1 in 4"
india_sales_share = FY25["india_sales"] / NET_SALES[2025]                  # ≈ 7.7%
licensee_share = FY25["licensees"] / NET_SALES[2025]                       # ≈ 7.5%
network_share = (FY25["telecom"] + FY25["ai_enterprise"]) / NET_SALES[2025]   # ≈ 92.5%
fy25_usd = NET_SALES[2025] * M * ECB["usd"]                                # ≈ $21.2B (ECB 28 Dec 2026)
fy25_inr = NET_SALES[2025] * M * ECB["inr"]                                # ≈ Rs 1.99 lakh crore
q3_inr = Q3_26["net_sales"] * M * ECB["inr"]
mcap_latest_usd = MCAP_LATEST[0] * ECB["usd"]
mcap_latest_inr = MCAP_LATEST[0] * ECB["inr"]
deal_inr_today_rate = DEAL["total"] * M * ECB["inr"]                       # NOT for screen (2013 euros at a 2026 rate)
nvidia_per_share_check = NVIDIA["total_usd"] / NVIDIA["shares"]
years_since_founding_2026 = 2026 - FOUNDED                                 # 161

# true-scale pictures for the designer (exact values; ratio says whether one linear frame works)
TRUE_SCALE = {
    "HOOK: phone unit's operating profit in ONE year (2007) vs Microsoft's whole price (2013)": dict(
        a=("D&S operating profit 2007", DS[2007]["op"]), b=("Microsoft deal total 2013", DEAL["total"]),
        b_split=(("business", DEAL["business"]), ("patent licence", DEAL["licence"])), ratio=ds_profit_vs_deal,
        linear_ok=True, note="two bars, EUR million, same axis; the deal bar split 3,790 + 1,650"),
    "Market share, all phones, Nokia's own estimates 1997-2012 (line)": dict(points=SHARE_NOKIA_EST, notes=SHARE_NOTES,
        peak_quarter=("Q4 2007", SHARE_Q4_2007), linear_ok=True,
        note="mark the definition change at 2009/2010 with a dashed join; 2013 only as Gartner 13.9% (other method)"),
    "Smartphone OS share, Symbian (Gartner)": dict(points=SYMBIAN_SHARE, quarters=SYMBIAN_Q4, linear_ok=True),
    "Nokia smartphones shipped (millions)": dict(points=SMART_DEVICES_M, linear_ok=True),
    "Phones shipped per year (millions) 2001-2012": dict(points=UNITS_M, linear_ok=True,
        note="2008 peak 468M = ~1.28M a day = ~15 a second"),
    "Market value: year-end 2007 (~EUR 102B) vs year-end 2012 (~EUR 10.9B) vs the deal (EUR 5.44B)": dict(
        a=mcap_2007, b=mcap_2012, c=DEAL["total"] * M, ratio=mcap_2007_vs_deal, linear_ok=True,
        note="DERIVED from Nokia's 20-F close prices x shares; label 'about'"),
    "Market value at the 2000 high (~EUR 300B, derived) vs the deal": dict(a=mcap_2000_high, b=DEAL["total"] * M,
        ratio=1 / deal_vs_mcap_2000, linear_ok=False, note="56x: use a square-area or grid, or skip"),
    "The 1100: 250M phones vs India's 170M mobile subscribers (Aug 2007)": dict(a=INDIA_2007["subscribers_m"],
        b=N1100["units_m"], ratio=n1100_vs_india_subs, linear_ok=True, note="worldwide 1100s vs Indian subscribers"),
    "Nokia 2025 sales by customer (EUR million)": dict(parts=dict(telecom=FY25["telecom"],
        ai_enterprise=FY25["ai_enterprise"], licensees=FY25["licensees"]), linear_ok=True,
        note="147 already drew this as cables: use a different picture or skip"),
    "People: ~78,000 employees (2025), 18,300 in India": dict(a=78_000, b=FY25["employees_india"],
        ratio=india_staff_share, linear_ok=True, note="a 78-dot grid, 18 lit (each dot = 1,000)"),
}

# ================================================================ asserts: sources agree with each other
assert sum((FY25["telecom"], FY25["ai_enterprise"], FY25["licensees"], FY25["other"])) == NET_SALES[2025]
assert DEAL["business"] + DEAL["licence"] == DEAL["total"]
assert 0 < MS["total_purchase_usd"] - (MS["cash_paid_usd"] + MS["notes_usd"]) < 0.35 * B   # "consisted primarily of" 7.1 + 2.1
assert 0.38 < units_share_check_2007 < 0.39 and 0.38 < units_share_check_2008 < 0.39       # 20-F shares match their units
assert SHARE_NOKIA_EST[2008] == max(SHARE_NOKIA_EST.values()) and SHARE_Q4_2007 == 40
assert abs(DS[2007]["op"] / DS[2007]["sales"] - DS[2007]["margin"]) < 0.001
assert DS[2007]["op"] / DS[2006]["op"] - 1 > 0.55                                          # "+56%" in 2007
assert 4_660e6 < SHARES_AVG_2000 < 4_710e6
assert abs(nvidia_per_share_check - NVIDIA["price_usd"]) < 0.01
assert price_fall_2000_low2012 > 0.97                                     # matches CJR's "98 percent" (2000 -> Jul 2012)
assert abs(mcap_latest_check / MCAP_LATEST[0] - 1) < 0.03                 # 7.728 x end-2025 shares ≈ 43.1B vs 43.76B
assert FINLAND["nokia_contrib_2000_pp"] / (FINLAND["gdp_growth_2000"] * 100) > 0.30        # "almost one third"
assert SYMBIAN_SHARE[2008] > SYMBIAN_SHARE[2009] > SYMBIAN_SHARE[2010] > SYMBIAN_Q4["Q4 2010"]
assert SMART_SHARE_GARTNER_Q4["Q4 2007"] > 50 > SMART_SHARE_GARTNER_Q4["Q4 2008"]
assert FIRST_GSM_CALL.endswith("1991") and OLLILA_CEO[0] == 1992 and WORLD_NO1_FROM == 1998

# ================================================================ asserts: what a narrator may say (fixes the rounding)
assert years_founded_to_merger == 102 and years_since_founding_2026 == 161      # "over a century of pulp, rubber, cables"
assert share_mult_1997_2007 == 2.0                                        # "from 19% to 38%: doubled in ten years"
assert SHARE_Q4_2007 / 100 == 4 / 10                                      # "four in every ten phones" (end of 2007)
assert SHARE_NOKIA_EST[1997] == 19 and SHARE_NOKIA_EST[2000] == 32 and SHARE_NOKIA_EST[2008] == 39 and SHARE_NOKIA_EST[2012] == 21
assert round(NET_SALES[1997] / 1000, 1) == 8.8 and round(NET_SALES[2000] / 1000, 1) == 30.4   # "8.8 -> 30.4 billion euros"
assert SHARE_NOKIA_EST[2001] / MOTOROLA_SHARE_2001 > 2.4                 # 2001: Nokia ~37% vs Motorola ~15%
assert SMART_SHARE_NOKIA_EST_2007 == 50                                   # "about half of all smartphones" (2007)
assert UNITS_M[2007] == 437 and UNITS_M[2008] == 468                      # "437 million" / "468 million phones"
assert 1.27e6 < phones_per_day_2008 < 1.29e6 and 14.5 < phones_per_sec_2008 < 15.0   # "about 15 phones every second"
assert 1.19e6 < phones_per_day_2007 < 1.21e6                              # 2007: "about 1.2 million a day"
assert N1100["units_m"] == 250 and 1.4 < n1100_vs_india_subs < 1.5        # "more than 250 million"; ~1.5x India's subs
assert round(DS[2007]["op"] / 1000, 1) == 7.6                             # "7.6 billion euros of operating profit"
assert round(DEAL["total"] / 1000, 2) == 5.44 and round(DEAL["business"] / 1000, 2) == 3.79
assert 1.39 < ds_profit_vs_deal < 1.40 and 2.0 < ds_profit_vs_business < 2.01   # one year's profit > the whole price
assert round(DS[2007]["sales"] / 1000, 1) == 37.7 and 1.89 < ds_sales_2007_vs_group_2025 < 1.90
assert 300e9 < mcap_2000_high < 305e9                                     # "about 300 billion euros" (derived)
assert 101.5e9 < mcap_2007 < 102.5e9                                      # "about 100 billion euros" (end of 2007)
assert 10.8e9 < mcap_2012 < 10.9e9                                        # "under 11 billion euros" (end of 2012)
assert 4.9e9 < mcap_2012_low < 5.0e9 < DEAL["total"] * M                  # at its lowest, < the later deal (derived)
assert 0.89 < mcap_fall_2007_2012 < 0.90                                  # "about 90 percent"
assert 0.95 < price_fall_peak2007_low2012 < 0.96                          # share price "down 95%" (high 2007 -> low 2012)
assert 0.05 < deal_vs_mcap_2007 < 0.055 and 18 < mcap_2007_vs_deal < 19   # deal ≈ 1/19 of end-2007 value
assert 0.017 < deal_vs_mcap_2000 < 0.019
assert 0.65 < smart_fall_2010_2012 < 0.67                                 # smartphones shipped "down two-thirds"
assert round(symbian_drop_2008_2010, 1) == 14.8
assert years_iphone_to_memo == 4 and years_iphone_to_sale == 6           # "four years" / "six years"
assert round(MS["impairment_usd"] / B, 1) == 7.6 and 0.79 < impairment_vs_purchase < 0.81
assert impairment_vs_announced > 1                                        # bigger than the $7.2B announced price
assert MS["cuts_2014_nokia"] == 12_500 and MS["cuts_2015"] == 7_800 and DEAL["staff_to_ms"] == 32_000
assert nokia_jobs_total == 14_000                                         # "about 4,000, then up to 10,000"
assert round(ALU["value"] / 1000, 1) == 15.6 and 2.8 < alu_vs_deal < 2.9
assert round(NET_SALES[2025] / 1000, 1) == 19.9 and round(fy25_growth * 100) == 3
assert round(Q3_26["net_sales"] / 1000, 2) == 5.15 and round(q3_growth * 100) == 10 and round(q3_op_growth * 100) == 35
assert 0.23 < india_staff_share < 0.24                                    # "nearly one in four Nokia employees"
assert round(india_sales_share * 100, 1) == 7.7 and round(licensee_share * 100, 1) == 7.5
assert 21.2e9 < fy25_usd < 21.3e9 and 1.98 * LAKH_CRORE < fy25_inr < 1.99 * LAKH_CRORE   # "$21.2B ≈ Rs 1.99 lakh crore"
assert 46.7e9 < mcap_latest_usd < 46.8e9 and 4.36 * LAKH_CRORE < mcap_latest_inr < 4.37 * LAKH_CRORE
assert 0.42 < mcap_latest_vs_2007 < 0.44                                  # today ≈ 43% of end-2007 value (nominal)
assert LICENSEES["count_min"] == 250 and "Apple" in LICENSEES["named"]
assert FY25["chennai_m2"] > max(FY25["oulu_m2"], FY25["allentown_m2"], FY25["sunnyvale_m2"])   # Chennai: biggest own site

# ================================================================ title (owner brief: < 70 chars, searchable phrase first)
TITLE_IDEA = "Why Nokia Lost: Its Phones Made More in a Year Than They Sold For"   # 2007 D&S profit > 2013 price
TITLE_60 = "Why Nokia Lost: One Year of Phone Profit Beat the Sale Price"       # if FILM_BRIEF's 60-char cap rules
TITLE_ALTERNATES = ["Why Nokia Lost the Smartphone War, and Why It Never Died",
                    "Why Nokia Lost: The Phone Giant That Saw the iPhone Coming",
                    "Nokia: From 4 in 10 Phones to Selling Out in 6 Years"]
assert all(len(t) < 70 for t in [TITLE_IDEA, TITLE_60] + TITLE_ALTERNATES) and len(TITLE_60) <= 60
assert all(t.startswith(("Why Nokia", "Nokia")) for t in [TITLE_IDEA, TITLE_60] + TITLE_ALTERNATES)
for _t in [TITLE_IDEA, TITLE_60] + TITLE_ALTERNATES:
    assert "rise and fall" not in _t.lower() and "is nokia dead" not in _t.lower() and "19.9" not in _t

LATEST = dict(year="FY2025 (release 29 Jan 2026): net sales EUR 19,889M (+3%); comparable op. profit EUR 2,024M",
              quarter="Q3 2026 (release 22 Oct 2026): net sales EUR 5,154M (+10% reported, +9% cc); comparable op. "
                      "profit EUR 605M (+35%)",
              people="~78,000 average employees in 2025, 18,300 of them in India (20-F 2025)",
              market_value="~EUR 43.8B on 28 Dec 2026 (aggregator, S&P Global data) ≈ $46.7B at the ECB rate of that day")

TIME_SENSITIVE = {
    "market value": "EUR 43.76B on 28 Dec 2026 is an aggregator figure (SECOND). Re-check on the voice day and show the "
                    "date, or drop it: the film's payoff does not need it.",
    "Q4 2026": "Nokia's Q4/FY2026 report is expected late January 2027 (FY2025's came 29 Jan 2026), probably AFTER the 20 "
               "Jan airing. If it is out on the voice day, use it only after reading the release; else say 'Q3 2026'.",
    "HMD": "HMD's exclusive licence ran to March 2026; feature phones extended to March 2029 for limited countries (20-F "
           "2025, filed Mar 2026). Say only that; anything newer must be re-checked.",
    "rates": "ECB 28 Dec 2026: EUR 1 = $1.0677 = Rs 99.8255. Convert only 2025-26 figures, with the date on screen.",
}

LEFT_OUT = """
- "We didn't do anything wrong, but somehow, we lost" (attributed online to Elop or Ollila, '2013'): no transcript,
  video or reputable outlet found; only blogs. UNVERIFIED: dropped. Do not use it anywhere, not even as "reportedly".
- MYTH "Nokia ignored touchscreens": REJECTED as too simple. Nokia announced the 7710 with a touch screen and pen on
  2 Nov 2004 [RCR-04]; WSJ (via CJR) reported touch-screen phone and tablet prototypes years before the iPhone; the
  ASQ study's informants say the CEO pushed touch screens a year before the iPhone launched [VH-ASQ16]. What holds:
  its first mass touch phone (5800, Oct 2008) came "one and a half years late" [INSEAD-15] and its first high-end
  touch-only phone to match the iPhone came in 2010 (N8) [VH-ASQ16]. Say: "Nokia had touch screens. It was late with a
  touch phone people preferred."
- MYTH "Nokia didn't see the iPhone coming / was complacent": NOT SUPPORTED as the main cause by the ASQ study (76
  interviews): "We argue that it was none of the above" [INSEAD-15]; an informant: "We knew [the iPhone] was coming out
  about a year in advance" [VH-ASQ16]. Attribute the counter-view to the study; never state either side as plain fact.
- MYTH "Nokia sold 1 in 2 phones": PARTLY. Half of SMARTPHONES (2007: ~50% Nokia's estimate; Gartner Q4 2007 50.9%).
  Of ALL phones: 38% (2007), 40% (Q4 2007), 39% (2008). Say "four in ten phones, and half of all smartphones".
- MYTH "Microsoft bought Nokia": NO. It bought the Devices & Services business (EUR 3.79B) and a 10-year patent licence
  (EUR 1.65B); Nokia kept the company, its networks and its patents. Microsoft's own accounts: $9.5B total incl. $1.5B
  cash acquired [MS-10K14]. 035 already used the $7.6B write-off as its hero: here it is one line.
- MYTH "Nokia began as a rubber-boot company": NO. Wood pulp mill (1865); rubber boots came from Finnish Rubber Works,
  merged in 1967.
- MYTH "Nokia is dead / went bankrupt": NO. FY2025 net sales EUR 19.9B; Q3 2026 +10%.
- MYTH "Nokia invented Snake": NO. Nokia's own blog says the game's history "dates back to early-day computers"; Nokia's
  version (Taneli Armanto) shipped on the 6110 in 1997.
- MYTH "Android killed Nokia overnight": NO. Symbian still led smartphones in 2010 (37.6%, Gartner); Android passed
  Symbian in Q4 2010; the memo (Feb 2011) says Android "this week ... took our leadership position in smartphone volumes".
- "Elop was a Microsoft Trojan horse", "the memo caused an Osborne effect", "the Windows Phone choice was the single
  cause": opinions and conspiracy claims with no court, regulator or company finding. LEFT OUT (see CARE).
- The ASQ study's descriptions of "the chairman" as temperamental / shouting, and "the CEO" downplaying Apple and Google
  in public: anonymous-informant characterisations or second-hand press quotes about identifiable living people. LEFT
  OUT (see CARE); the study's FINDINGS (shared fear, short-term targets, temporal myopia) are used, attributed.
- Nokia 1100 "best-selling phone ever": kept, but as Guinness words ("biggest-selling mobile phone", "more than 250
  million units"). Some sites say the 1110 sold ~248-250M: SECOND, not used. The 1100's "radio" (KW-07 lists one):
  doubtful, not used; the torch is fine. The "billionth Nokia phone was a 1100 sold in Nigeria (2005)": SECOND (AFP via
  Developing Telecoms, Wikipedia) - optional only as "Nokia said...", better left out.
- Founding day 12 May 1865: Wikipedia only (147 also dropped it). Show the year only.
- Who made the first GSM call (Finland's then Prime Minister): not in a source READ today; and keep politicians out.
  Say "the first GSM call, 1 July 1991, on a Nokia phone and a Nokia-built network" [NOK-20F14].
- Nokia's market value at the 2000 peak: no primary figure. EUR ~303B is DERIVED (quarter-high quote x average 2000
  shares); BusinessTech (SECOND) says ">EUR 300 billion"; CJR says "more than $300 billion" (the derived $ figure is ~$289B
  from the ADS high). Use "about 300 billion euros" with "at its 2000 high", or prefer the cleaner end-2007 figure.
- India market share: sources disagree (58% Wharton Aug 2007; 62.5%, 70%, 75% elsewhere, different measures). Only
  Wharton's "58% ... as high as 70% in GSM" (2007) is usable, attributed and dated.
- Chennai: "13 million devices a month" (The Register, no source given) and lifetime-output claims: not used. The
  tax dispute's amounts and rights and wrongs: left out entirely (a tax case, not a finding about wrongdoing; no
  politics). Workforce at closure: 6,600 (Register) vs 7,000 (AFP, PCWorld): say "thousands" or show both.
- The 2004 share dip (38% -> 32%): real in Nokia's own figures, but no cause was sourced (clamshell stories are folklore
  here). Show the point; say nothing about why.
- Gartner tables for 2011-2013 (Symbian Q4 2011 11.7%, 2012 19.1%, 2013 13.9%): reposts only (SECOND). The film's line
  uses Nokia's own 20-F estimates to 2012; Gartner only as a dated end point if needed.
- WSJ's "drop test" anecdote (iPhone failing Nokia's drop test) and "teardown reports": WSJ via CJR (SECOND); colourful
  but mocking in tone. Left out.
- Group figures before 2007 exclude Nokia Siemens Networks; from Apr 2007 they include it. Use Devices & Services figures
  (2007: EUR 37.7B sales, EUR 7.6B operating profit) when talking about phones.
- HMD details beyond the 20-F (own-brand phones from 2023-24 [AA-23]; "no new smartphone licensee" [HEISE-25]): SECOND.
- Inflation: euros are nominal; no "in today's money" anywhere. Historic euros are never converted at 2026 rates.
- Elop's later career, pay or severance; Microsoft's Lumia story after 2015; Nokia's 2026 restructuring headcount;
  NVIDIA's stake as a 'buy signal': out of scope or advice-like. Left out.
- Photos: none downloaded (brief). Openverse and the Commons API answered 429; Commons file pages were read one by one.
"""

CARE = """
ATTRIBUTING THE FALL. No single cause is fact. Say "explanations", each with its owner:
- Nokia's own CEO, in writing (Feb 2011): software and ecosystems ("a war of ecosystems"), Symbian "non-competitive",
  MeeGo late, speed ("We fell behind, we missed big trends, and we lost time.") [ENG-MEMO]. Quote exactly, with "memo to
  Nokia staff, February 2011 (published by Engadget)". Never trim inside a sentence without "...".
- A 2016 academic study (Vuori & Huy, Administrative Science Quarterly; 76 interviews): shared fear between top and middle
  managers, pressure for short-term products, bad news not travelling up - "temporal myopia". Say "a study of Nokia
  found...", never "Nokia's managers were cowards". Informant quotes are anonymous: "one Nokia manager told the
  researchers...".
- The numbers themselves (Nokia 20-F, Gartner): smartphone volumes and Symbian share falling. These are facts.
- The researchers' own rejection of "complacent / didn't see it coming / technically inferior" is THEIR argument: "the
  researchers argue it was none of these".
- The memo also contains its own hindsight warning - use it: "At that time, we thought we were making the right
  decisions; but, with the benefit of hindsight, we now find ourselves years behind."
LIVING PEOPLE (Ollila b. 1950, Kallasvuo b. 1953, Elop, Siilasmaa, Hotard, Nuovo): roles and dates only, plus their own
  published words (Elop's memo and "It's now a three-horse race."; Nuovo's "We had it completely nailed." via WSJ/CJR).
  No blame on a named person, no "Trojan horse", no pay, no private life, no mockery. Kallasvuo is named only as CEO
  2006-2010 if at all; the study's anonymous characterisations of "the CEO" / "the chairman" are NOT used. Photos of
  living people: never with a number or a red mark over the face.
MEMO. It was an internal memo, leaked and confirmed real by Engadget's sources. Show it as a recreation (PaperDoc) with
  only the exact words above, labelled "memo text as published by Engadget, 8 Feb 2011" and listed in recreations.
INDIA. Warm, factual, no nostalgia overclaims: Wharton (2007) "58%" with its date; the 1100 as Guinness puts it; the
  Chennai plant's opening (2006) and the suspension of phone production (1 Nov 2014) after Microsoft ended its orders,
  with assets frozen in a tax dispute - stated plainly, no blame, no politics. Today's facts: 18,300 employees in India
  and a Nokia factory in Chennai making base stations (20-F 2025). Do NOT claim it is the same building as the phone plant.
MICROSOFT / APPLE. No gloating at Microsoft ("got burned" was 035's line; here just the numbers). Apple: "Apple is among
  Nokia's patent licensees" (20-F 2025) and the 2011 settlement (one-time payment + royalties, amounts confidential).
  Never "Apple pays Nokia billions": the amounts are not public.
MONEY. No advice to buy, sell or hold Nokia, Microsoft, Apple or any security. Share-price falls are history, with dates;
  on screen: "Past results don't predict future returns. For education only." Market value today only with its date.
TONE. Nokia is not a joke: no laughing-emoji energy, no "dinosaur". It built the GSM world and still runs much of it.
"""

STORY = """
Hook + six chapters, ~1,300-1,600 words, facts only from this file. Past tense for the phone years.

HOOK (<= 45 s). Frame 0, true scale: two bars on one axis. LEFT, tall: "EUR 7.6 BILLION - operating profit of Nokia's
phone business in ONE year (2007)". RIGHT, shorter: "EUR 5.44 BILLION - what Microsoft paid for the whole phone business
+ a patent licence (2013)". The phone unit once earned more in a single year than it was later sold for. Then the human
scale: the Nokia 1100, "known by its developers simply as 'The Penny'" (Guinness) - more than 250 million sold. Promise:
how a paper mill became the world's biggest phone maker, how it lost the smartphone era in about six years, and why the
company didn't die. OPEN LOOP A: "Its managers saw the iPhone coming. So why couldn't they stop it?" (pays off ch. 4).
OPEN LOOP B: "And today, the company that beat Nokia's phones pays Nokia." (pays off ch. 6: Apple is a licensee).

1. PULP, BOOTS AND CABLES (1865-1991). 1865: Fredrik Idestam's wood pulp mill at the Tammerkoski Rapids; a second mill
   on the Nokianvirta river gives the name, Nokia Ab, 1871. 1967: merger with Finnish Rubber Works (boots, tyres) and
   Finnish Cable Works (telephone and power cables): five businesses - rubber, cable, forestry, electronics, power.
   1960 an electronics department; 1982 the first NMT car phone; then 1 July 1991: the first GSM call, on a Nokia phone
   over a Nokia-built network. PLANT the GSM call: it is the thread that saves Nokia in ch. 6. Loop: "Then Nokia did
   something most giants never dare: it sold almost everything it was."

2. THE FIRST REINVENTION (1992-2000). Jorma Ollila, CEO from 1992. Between 1989 and 1996 Nokia sold paper, PCs, rubber,
   footwear, chemicals, cables, aluminium, TVs (list them as stamps falling off a board). Share of phones: 19% (1997) ->
   about 32% (2000); world No. 1 from 1998. Sales EUR 8.8B (1997) -> EUR 30.4B (2000). Finland (ETLA): 1% of GDP in 1995
   -> about 4% in 2000; almost a third of Finland's 2000 growth; "close to one fourth" of exports (ETLA, 2002). India:
   Nokia arrives in
   1995. Re-hook: "This was the move it would have to make again - fifteen years later, with far less choice."

3. FOUR IN TEN (2003-2008) - the peak, India first. The 1100 (2003): Guinness - more than 250 million, "particularly in
   India"; Wharton (2007) called it the first made-for-India phone, with a torch; Snake (6110, 1997). In Aug 2007
   Nokia had 58% of India's phone market (Wharton). 2 Jan 2006: the Sriperumbudur plant near Chennai starts production,
   built in 23 weeks; 25 million handsets by Aug 2007. World: 437M phones in 2007, 40% of all phones in Q4 2007, about
   half of all smartphones; 468M in 2008 - about 15 every second (draw a counter). Phone unit 2007: EUR 37.7B sales, EUR
   7.6B operating profit (20.1% margin). Market value at end-2007 about EUR 100B (derived). Re-hook: "On 9 January 2007,
   in San Francisco, a phone with no keyboard was announced." (dates only, no gushing).

4. THE FALL (2007-2012) - pays off loop A. Dates: iPhone announced 9 Jan 2007; first Android phone in US stores 22 Oct
   2008. Myth check on screen: "Nokia had no touch screen" - false: the 7710 (2004), prototypes years earlier; but the
   5800 came about a year and a half late. The numbers: Symbian 52.4% of smartphones (2008) -> 37.6% (2010); Nokia's
   smartphones shipped 103.6M (2010) -> 35.1M (2012); share of all phones 39% -> 21%. Why, in their words: the CEO's memo
   (Feb 2011) - "The battle of devices has now become a war of ecosystems"; "We fell behind, we missed big trends, and we
   lost time." The study (2016): managers "knew [the iPhone] was coming out about a year in advance", yet fear and
   quarterly targets pushed short-term phones over a new operating system; old keyboard phones still sold "in such
   goddamn huge numbers" (bleep or cut "goddamn" - keep "..." if cut). 11 Feb 2011: Windows Phone. Cost: about 4,000 jobs
   (2011), up to 10,000 more (2012), the Salo factory closed; the phone unit went from EUR 7.6B profit (2007) to a EUR 1.1B
   loss (2012); share price down 95% from its 2007 high to its 2012 low. Loop: "By 2013, the only question was who would
   buy it."

5. THE SALE (2013-2015). First, a quiet move: Aug 2013, Nokia buys out Siemens' half of the networks business for EUR
   1.7B. Then 3 Sep 2013: Microsoft - EUR 3.79B for the phone business + EUR 1.65B for a patent licence; about 32,000
   people move over; closed 25 Apr 2014. Chennai was left out of the deal; phone production there stopped from 1 Nov 2014
   when Microsoft ended its orders. Microsoft then cut about 12,500 of the ex-Nokia jobs (2014) and in July 2015 took a
   $7.6B impairment and cut up to 7,800 more - one line each, no gloating (035 told this). Re-hook: "Nokia had sold
   the thing it was famous for. What was left?"

6. WHAT WAS LEFT - AND WHAT YOU CAN LEARN. Pay off the GSM thread: the networks business that made the first GSM call.
   Nokia doubled down: Alcatel-Lucent for EUR 15.6B (2016), bringing Bell Labs - where the transistor was invented in
   1947 (Nokia today counts 10 Nobel Prizes). Sold HERE maps for EUR 2.8B. Kept 26,000+ patent families; more than 250
   licensees, "including companies like Apple" - LOOP B PAID (settlement 14 Jun 2011: a one-time payment + royalties).
   Today, briefly (147 did the big number): FY2025 EUR 19.9B; Q3 2026 +10% to EUR 5.15B; networks supporting 4.4 billion+
   mobile subscriptions; about 78,000 people - 18,300 in India, nearly 1 in 4 - and a Nokia factory in Chennai that now
   makes base stations (the biggest production site Nokia owns, by floor area, per its 2025 20-F). Phones with the Nokia name: HMD's licence since 2016. The twist lands: Nokia survived because it
   had done this before - in the 1990s it sold its past to buy its future; in 2013 it did it again.
   LESSONS (usable, balanced): (1) a leader's numbers can hide a shift in what customers value - keyboards still sold
   "in huge numbers" while the market moved; (2) hardware wins a product cycle, software and ecosystems win a decade
   (his words: "a war of ecosystems"); (3) fear and quarterly targets can stop bad news travelling up - in any company,
   or any family business; (4) a company is not its most famous product; (5) for investors: market share is not a moat -
   Nokia's share price peaked in late 2007, the quarter it sold 4 in 10 phones, and fell 95% by its 2012 low. HONEST LIMITS: hindsight (the memo's
   own line: "At that time, we thought we were making the right decisions"), survivorship bias (we tell the stories that
   fail loudly), many of Nokia's choices were reasonable then. On screen: past results don't predict future returns;
   for education only; no security is recommended. End on the two hook bars again, then the 1100 - "The Penny" - small at
   the edge of a board that now holds networks, patents and Bell Labs.
"""

PHOTOS = """
Freely licensed leads only (CC BY, CC BY-SA, CC0, public domain). Nothing was downloaded (brief). Note: the channel's
tools/fetch_photo.py accepts only CC BY / CC0 / PDM; CC BY-SA files need the film agent's care (credit + same licence for
the photo itself) or a non-SA alternative. Openverse answered 429 today: run tools/fetch_photo.py searches on build day.
ALREADY IN THE REPO (credited, CC BY 2.0, reusable):
- assets/photos/nokia_classic_phones.jpg - "Old Nokia Phones", Abdulla Al Muhairi, https://www.flickr.com/photos/57866029@N00/26660354065
- assets/photos/nokia_lumia_microsoft.jpg - "Nokia Phone" (Lumia), Matty Ring, https://www.flickr.com/photos/20711542@N02/13744797544
- assets/photos/stephen_elop.jpg - Elop with a Lumia 640 XL (2015, as Microsoft EVP), Maurizio Pesce (pestoverde),
  https://www.flickr.com/photos/30364433@N05/16950101379
- assets/photos/steve_jobs_iphone_keynote.jpg - Tom Coates, CC BY 2.0, https://www.flickr.com/photos/12037949715@N01/2197013436
- assets/photos/iphone_5_back.jpg - Sean MacEntee, CC BY 2.0
COMMONS LEADS (file pages read 29 Dec 2026):
- Nokia 1100: https://commons.wikimedia.org/wiki/File:Nokia_1100_20140624.jpg - Namlong618, CC BY-SA 4.0, 24 Jun 2014
  (1500x3000). Also File:Nokia1100.jpg - MacUsr, CC BY-SA 3.0 / GFDL (small, 375x765).
- Nokia N95: https://commons.wikimedia.org/wiki/File:Nokia_N95.jpg - Luca Conti, CC BY 2.0, 20 Mar 2007 (Flickr
  https://www.flickr.com/photos/48889088479@N01/428383600/) - CC BY: usable with fetch_photo's rules.
- Snake on a Nokia 3310: https://commons.wikimedia.org/wiki/File:Matopeli.jpg - Toteemipaalu (Wikidata says Zuissii:
  attribution inconsistent - credit both or skip), CC BY-SA 4.0, 5 Jul 2017 ("Nokia 3310 playing Snake II").
- Nokia 3310: File:Nokia_3310_Blue_R7309170_(retouch).jpg - Rainer Knaepper (smial), Free Art License / GFDL: NOT in our
  licence list - do not use; look for a CC BY 3310 on Openverse instead.
- Stephen Elop as Nokia CEO: https://commons.wikimedia.org/wiki/File:Stephen_Elop,_CEO_of_Nokia_(15059663688).jpg -
  Maurizio Pesce, CC BY 2.0, 24 Feb 2014 (Flickr https://www.flickr.com/photos/pestoverde/15059663688/).
- Jorma Ollila: https://commons.wikimedia.org/wiki/File:Jorma_Ollila_2013.jpg - Soppakanuuna, CC BY-SA 3.0 / GFDL, 25 Oct
  2013 (Helsinki Book Fair). Alt: File:MSC_2013_seco49_fromJohnnyM_20130201_0453_small_Kopie.jpg - Michael Kuhlmann /
  Munich Security Conference, CC BY 3.0 DE, 1 Feb 2013 (a panel; Ollila as Shell chairman - crop carefully, others are
  politicians: avoid showing them).
- Former Nokia House HQ, Keilaniemi, Espoo (now another company's campus): File:Nokia_headquarters_(1).jpg - Sektori, CC BY-SA
  3.0, 31 Aug 2013 (lobby). Category:Microsoft_Talo has more exteriors. Label as "Nokia's head office until 2014" only
  if re-checked; safer "Nokia headquarters, Espoo, 2013".
- Nokia town: File:Nokianvirta_1.jpg - kallerna, CC BY-SA 4.0, 2 Oct 2021 ("River Nokianvirta and Tehdassaari island").
  File:Nokiaa_1930-luvun_lopulla.jpg - V.O. (Veikko) Kanninen / Tampere-seura, PD-Finland50, late 1930s: Nokia Oy and
  Finnish Rubber Works factories (a true period photo for ch. 1).
- Tammerkoski 1865 site: File:MECHELIN(1894)_p057_Tammerfors_Rapids.jpg - illustration from "Finland in the Nineteenth
  Century" (1894), British Library, Public Domain Mark.
- Chennai / Sriperumbudur factory: no free photo found. Do not substitute another factory as if it were Chennai.
SEARCH ON BUILD DAY (Openverse): "Nokia 1100", "Nokia 3310", "Nokia 6110 snake", "Nokia 5800", "Nokia N8", "Nokia 7710",
"Nokia Espoo", "Nokia Bell Labs Murray Hill", "Tampere Tammerkoski", "Chennai Sriperumbudur".
DO NOT USE: logos as artwork; Nokia/Microsoft/Apple press photos (rights not free); any AI image of real people or
events; the Free Art License 3310 file.
"""
# ===================================================================================================================
# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================
# ===================================================================================================================

# ======================================================================== THE FILM BLOCK (stage 1, 29 Dec 2026)
# Every on-screen and spoken figure, computed from the MODEL BLOCK and asserted. Later stages add blocks BELOW this one.
# (cond = Fira Sans Condensed SemiBold: has € ≈ · × → − –; sten = Big Shoulders Stencil; fig = Fira Sans Extra Cond.)
import datetime as _dt


# ---------------------------------------------------------------- 1. formatters
def eur_b(v_m, d=2):
    """EUR million -> '€7.58 BILLION'"""
    return f"€{v_m / 1000:,.{d}f} BILLION"


def eur_bs(v_m, d=2):
    """EUR million -> '€7.58B' (short)"""
    return f"€{v_m / 1000:,.{d}f}B"


def eur_m(v_m):
    """EUR million -> '€1,534 MILLION'"""
    return f"€{v_m:,.0f} MILLION"


def usd_b(v, d=1):
    """US$ (units) -> '$7.6 BILLION'"""
    return f"${v / B:,.{d}f} BILLION"


def num(n):
    return f"{n:,.0f}"


def _d(s):
    """'9 Jan 2007' -> date"""
    return _dt.datetime.strptime(s, "%d %b %Y").date()


assert eur_b(DS[2007]["op"]) == "€7.58 BILLION" and eur_b(DEAL["total"]) == "€5.44 BILLION"
assert eur_b(DEAL["business"]) == "€3.79 BILLION" and eur_b(DEAL["licence"]) == "€1.65 BILLION"

# ---------------------------------------------------------------- 2. dated source labels (short, for the screen)
SRC_20F01 = "NOKIA ANNUAL REPORT (20-F) 2001"
SRC_20F07 = "NOKIA ANNUAL REPORT (20-F) 2007"
SRC_20F08 = "NOKIA ANNUAL REPORT (20-F) 2008"
SRC_20F12 = "NOKIA ANNUAL REPORT (20-F) 2012"
SRC_20F14 = "NOKIA ANNUAL REPORT (20-F) 2014"
SRC_20F25 = "NOKIA ANNUAL REPORT (20-F) 2025"
SRC_6K_Q407 = "NOKIA Q4 2007 RESULTS · 24 JAN 2008"
SRC_MS13 = "MICROSOFT RELEASE · 3 SEP 2013"
SRC_MS15 = "MICROSOFT RELEASE · 8 JUL 2015"
SRC_ENG = "MEMO TEXT AS PUBLISHED BY ENGADGET · 8 FEB 2011"
SRC_VH = "VUORI & HUY · ADMINISTRATIVE SCIENCE QUARTERLY · 2016"
SRC_INSEAD = "HUY & VUORI · INSEAD KNOWLEDGE · 22 SEP 2015"
SRC_GWR = "GUINNESS WORLD RECORDS"
SRC_KW = "KNOWLEDGE@WHARTON · 23 AUG 2007"
SRC_PTI06 = "PTI · 11 MAR 2006"
SRC_ETLA = "ETLA (FINNISH ECONOMIC RESEARCH) · 2002, 2010"
SRC_GARTNER = "GARTNER (VIA COMPUTERWORLD, TECHCRUNCH)"
SRC_ECB = "ECB RATE · 28 DEC 2026"
RECREATION = "RECREATION · ONLY THE PUBLISHED WORDS"
CALC_MV = "CALCULATED FROM NOKIA'S ANNUAL REPORTS (SHARES × PRICE)"
COMPUTED = "COMPUTED"
NOMINAL = "EUROS OF EACH YEAR · NOT ADJUSTED FOR INFLATION"
NOKIA_EST = "NOKIA'S OWN ESTIMATE"
NOT_ADVICE = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
NOT_AFFILIATED = "NOT AFFILIATED WITH NOKIA, HMD, MICROSOFT OR APPLE"
DISCLAIMER = NOT_ADVICE + " · " + NOT_AFFILIATED
PAST_RESULTS = "PAST RESULTS DO NOT PREDICT FUTURE RETURNS · NOTHING HERE IS A RECOMMENDATION"

# ---------------------------------------------------------------- 3. the unit: ONE LOG (a cut pine log floating on the river)
# Say the unit wherever logs count; logs compared side by side share one size and pitch (one scale). Logs come in BUNDLES
# of 10 (bound with two rope lashings) so they can be counted. 1A: ONE LOG = EUR 100 MILLION.
LOG_EUR_M = 100                                                         # one log = EUR 100 million (1A)
UNIT_LOG = "ONE LOG = €100 MILLION"
BUNDLE_S = "ONE BUNDLE OF 10 LOGS = €1 BILLION"
LOGS_PROFIT = DS[2007]["op"] / LOG_EUR_M                                # 75.84 logs
LOGS_PRICE = DEAL["total"] / LOG_EUR_M                                  # 54.4 logs
LOGS_BUSINESS, LOGS_LICENCE = DEAL["business"] / LOG_EUR_M, DEAL["licence"] / LOG_EUR_M   # 37.9 + 16.5
assert abs(LOGS_PROFIT - 75.84) < 1e-9 and abs(LOGS_PRICE - 54.4) < 1e-9 and abs(LOGS_BUSINESS + LOGS_LICENCE - LOGS_PRICE) < 1e-9
assert LOGS_PROFIT > LOGS_PRICE                                         # "one year of profit was more than the whole price"

# ---------------------------------------------------------------- 4. chapter 1 (lines 1-21): every on-screen string
# 1A the hook (frame 0): one year's phone profit (2007) vs the whole price (2013), on one scale
PROFIT_YEAR_S = "2007 · ONE YEAR"
PROFIT_WHAT_S = "THE PHONE UNIT · OPERATING PROFIT"
PROFIT_S = eur_b(DS[2007]["op"])                                        # "€7.58 BILLION"
PROFIT_SRC = "DEVICES & SERVICES · " + SRC_20F08
PRICE_YEAR_S = "2013 · THE SALE PRICE"
PRICE_WHAT_S = "MICROSOFT"
PRICE_S = eur_b(DEAL["total"])                                          # "€5.44 BILLION"
PRICE_PARTS_S = (eur_bs(DEAL["business"]) + " PHONE BUSINESS", "+ " + eur_bs(DEAL["licence"]) + " PATENT LICENCE")
PRICE_SRC = SRC_MS13
assert PROFIT_S == "€7.58 BILLION" and PRICE_S == "€5.44 BILLION"
assert round(DS[2007]["op"] / 1000, 2) == 7.58                          # "seven point five eight billion euros"
assert round(DEAL["total"] / 1000, 2) == 5.44                           # "five point four four billion euros"
assert DEAL["announced"].endswith("2013") and 2013 - 2007 == 6          # "six years later"
FOUR_S = "4 IN 10"
FOUR_NOTE = "PHONES SOLD WORLDWIDE · Q4 2007 · " + NOKIA_EST
assert SHARE_Q4_2007 == 40                                              # "four in every ten phones" (end of 2007)
HOOK_MULT_S = f"≈ {ds_profit_vs_deal:.1f}×"                             # 1.39 -> "≈ 1.4×"
assert HOOK_MULT_S == "≈ 1.4×"
# 1B the question and the two open loops
Q_VH_KNEW_PAGE = Q_VH_KNEW                                              # "We knew [the iPhone] was coming out about a year in advance."
LOOP_A_S = ("OPEN QUESTION A", "IF THEY SAW IT COMING, WHY COULDN'T THEY STOP IT?", "ANSWERED IN CHAPTER IV")
LOOP_B_S = ("OPEN QUESTION B", "WHY DOES APPLE PAY NOKIA TODAY?", "ANSWERED IN CHAPTER VI")
STUDY_HEAD_S = "HOW NOKIA LOST THE SMARTPHONE BATTLE"                   # the study's own subtitle
STUDY_NOTE_S = "76 INTERVIEWS · INFORMANTS ANONYMOUS"
assert "76 interviews" in __doc__ and STUDY_HEAD_S.lower() in __doc__.lower()
# 1D the start: the rapids, the mill, the name
MILL_YEAR_S = f"{FOUNDED}"
MILL_PLACE_S = "TAMMERKOSKI RAPIDS · FINLAND"
FOUNDER_S = ("FREDRIK IDESTAM", "MINING ENGINEER")
assert FOUNDER == "Fredrik Idestam, mining engineer"
MILL_WHAT_S = "A WOOD PULP MILL"
NAME_YEAR_S = f"{NAMED_NOKIA_AB}"
NAME_S = "NOKIA AB"
RIVER_S = "NOKIANVIRTA RIVER"
HIST_SRC = SRC_20F14 + " · '150 YEARS OF REINVENTION'"
# 1E the merger and the five businesses
MERGER_S = f"{MERGER}"
RUBBER_S = ("FINNISH RUBBER WORKS", f"FOUNDED {RUBBER_WORKS_FOUNDED} · BOOTS, TYRES")
CABLE_S = ("FINNISH CABLE WORKS", f"FOUNDED {CABLE_WORKS_FOUNDED} · TELEPHONE AND POWER CABLES")
NOKIA_AB_S = ("NOKIA AB", f"FOUNDED {FOUNDED} · PULP, FORESTRY")
FIVE_S = tuple(b.upper() for b in BUSINESSES_1967)                      # RUBBER, CABLE, FORESTRY, ELECTRONICS, POWER GENERATION
assert len(FIVE_S) == 5 and FIVE_S[-1] == "POWER GENERATION"
ELEC_S = f"ELECTRONICS DEPARTMENT · CABLE WORKS · {ELECTRONICS_DEPT}"
# 1F the car phone, the first GSM call, the turn
NMT_S = (f"{NMT_CAR_PHONE}", "CAR PHONE", "NMT · THE NORDIC ANALOG STANDARD", "A WORLD FIRST")
GSM_DATE_S = "1 JUL 1991"
GSM_S = ("FIRST CALL ON GSM", "NOKIA PHONE", "NOKIA-BUILT NETWORK", "OPERATOR: RADIOLINJA, FINLAND")
assert FIRST_GSM_CALL == "1 Jul 1991"
GSM_TAG_S = "REMEMBER THIS NETWORK · CHAPTER VI"
NEXT1_S = "NEXT: THE GREAT SELL-OFF"

# ---------------------------------------------------------------- 5. chapters 2-6: every figure the voice says (asserted now)
# II (lines 22-31)
OLLILA_S = ("JORMA OLLILA", "CEO FROM 1992 · RAN NOKIA MOBILE PHONES 1990-92")
assert OLLILA_CEO[0] == 1992
SOLD_S = ("PAPER", "PERSONAL COMPUTERS", "RUBBER", "FOOTWEAR", "CHEMICALS", "POWER PLANT", "CABLE", "ALUMINIUM", "TELEVISION")
assert len(SOLD_S) == len(DIVESTED_1989_1996) == 9                       # the 20-F's list (aluminum -> aluminium)
SOLD_YEARS_S = "DIVESTED 1989-1996"
SHARE_1997_S, SHARE_2000_S = f"{SHARE_NOKIA_EST[1997]}%", f"≈ {SHARE_NOKIA_EST[2000]}%"   # "nineteen percent", "about thirty-two"
NO1_S = f"{WORLD_NO1_FROM} · WORLD LEADER IN MOBILE PHONES"
SALES_1997_S, SALES_2000_S = eur_b(NET_SALES[1997], 1), eur_b(NET_SALES[2000], 1)          # €8.8 / €30.4 BILLION
assert SALES_1997_S == "€8.8 BILLION" and SALES_2000_S == "€30.4 BILLION"
assert NET_SALES[2000] / NET_SALES[1997] > 3                             # "more than tripled" (x3.43)
FIN_GDP_S = (f"{FINLAND['gdp_share_1995']:.0%}", f"{FINLAND['gdp_share_2000']:.0%}")      # 1% -> 4%: "quadrupled"
assert FINLAND["gdp_share_2000"] / FINLAND["gdp_share_1995"] == 4
# III (lines 32-44)
N1100_S = ("NOKIA 1100", f"LAUNCHED {N1100['launched']}")
assert N1100["launched"] == 2003
Q_KW_1100 = "The Nokia 1100, the first made-for-India phone"                # [KW-07] (docstring)
assert Q_KW_1100 in __doc__ and "known by its developers simply as 'The Penny'" in __doc__ and "more than 250 million units" in __doc__
GWR_S = ("BIGGEST-SELLING MOBILE PHONE", "MORE THAN 250 MILLION UNITS")
PENNY_S = "'THE PENNY'"
CHENNAI_S = ("SRIPERUMBUDUR, NEAR CHENNAI", "PRODUCTION FROM 2 JAN 2006", "BUILT IN 23 WEEKS")
assert CHENNAI["production_start"] == "2 Jan 2006" and CHENNAI["build_weeks"] == 23
INDIA_SHARE_S = f"{INDIA_2007['nokia_share']:.0%}"                      # "58%"
assert INDIA_SHARE_S == "58%"
CHENNAI_UNITS_S = f"{INDIA_2007['chennai_units_m']} MILLION+ HANDSETS"   # "more than 25 million"
UNITS_2007_S = f"{UNITS_M[2007]} MILLION"
PER_DAY_2007_S = f"≈ {phones_per_day_2007 / M:.1f} MILLION A DAY"        # "about 1.2 million a day"
assert PER_DAY_2007_S == "≈ 1.2 MILLION A DAY"
SMART_2007_S = f"≈ {SMART_SHARE_NOKIA_EST_2007}% OF SMARTPHONES"          # "about half"
DS_SALES_2007_S = eur_b(DS[2007]["sales"], 1)                            # "€37.7 BILLION"
assert DS_SALES_2007_S == "€37.7 BILLION" and 0.19 < DS[2007]["margin"] < 0.21   # "about one euro in every five"
MV_2007_S = f"≈ €{mcap_2007 / B:.0f} BILLION"                            # "about a hundred billion euros" (≈ €102B)
assert MV_2007_S == "≈ €102 BILLION" and 95e9 < mcap_2007 < 105e9
IPHONE_S = ("9 JAN 2007", "SAN FRANCISCO", "APPLE ANNOUNCES THE IPHONE")
assert IPHONE_ANNOUNCED == "9 Jan 2007"
# IV (lines 45-65)
UNITS_2008_S = f"{UNITS_M[2008]} MILLION"
PER_SEC_2008_S = f"≈ {phones_per_sec_2008:.0f} EVERY SECOND"             # "about fifteen every second"
assert PER_SEC_2008_S == "≈ 15 EVERY SECOND" and UNITS_M[2008] == max(UNITS_M.values())   # "more phones than ever"
G1_S = ("22 OCT 2008", "FIRST ANDROID PHONE ON SALE IN THE US")
assert ANDROID_G1["on_sale_us"] == "22 Oct 2008"
TOUCH_7710_S = ("NOKIA 7710", "ANNOUNCED 2 NOV 2004", "TOUCH SCREEN + PEN")
assert (_d(IPHONE_ANNOUNCED) - _d(NOKIA_7710_ANNOUNCED)).days > 2 * 365  # "more than two years before the iPhone"
TOUCH_5800_S = ("NOKIA 5800", "OCT 2008", "'ONE AND A HALF YEARS LATE' · INSEAD")
SYMBIAN_S = (f"{SYMBIAN_SHARE[2008]:.0f}%", f"{SYMBIAN_SHARE[2010]:.0f}%")   # "fifty-two" / "thirty-eight" percent
assert SYMBIAN_S == ("52%", "38%")
STUDY_N = 76
JOBS_S = ("≈ 4,000 · APR 2011", "UP TO 10,000 · JUN 2012")
assert JOB_CUTS_NOKIA == {"Apr 2011": 4_000, "Jun 2012": 10_000}
SHARE_2012_S = f"{SHARE_NOKIA_EST[2012]}%"                              # "twenty-one percent" (Strategy Analytics)
SMART_FALL_S = f"{SMART_DEVICES_M[2010]:g}M TO {SMART_DEVICES_M[2012]:g}M"   # "fallen by two-thirds in two years"
DS_LOSS_2012_S = "−" + eur_b(-DS[2012]["op"], 1)                        # "−€1.1 BILLION"
assert DS_LOSS_2012_S == "−€1.1 BILLION"
PRICE_FALL_S = f"−{price_fall_peak2007_low2012:.0%}"                    # "−95%" (Q4 2007 high -> Q3 2012 low)
assert PRICE_FALL_S == "−95%"
assert _dt.date(2012, 9, 30) < _dt.date(2007, 10, 1).replace(year=2007 + 5)   # Q4 2007 high -> Q3 2012 low: under 5 years:
                                                                        # "in under five years"
PRICE_PTS_S = (f"€{PRICE['2007 high (Q4)']:.2f} · Q4 2007 HIGH", f"€{PRICE['2012 low (Q3)']:.2f} · Q3 2012 LOW")
MV_2012_S = f"≈ €{mcap_2012 / B:.1f} BILLION"                          # end 2012, DERIVED (screen only: CALC_MV)
assert MV_2012_S == "≈ €10.9 BILLION"
UNITS_SERIES = {y: UNITS_M[y] for y in range(2001, 2013)}             # phones shipped a year (millions), 2001-2012
assert max(UNITS_SERIES, key=UNITS_SERIES.get) == 2008 and len(UNITS_SERIES) == 12
# V (lines 66-76)
NSN_S = (eur_b(NSN_BUYOUT["price"], 1), "SIEMENS' HALF OF NOKIA SIEMENS NETWORKS", "CLOSED 7 AUG 2013")
assert NSN_BUYOUT["price"] == 1_700 and NSN_BUYOUT["closed"] == "7 Aug 2013"
STAFF_TO_MS_S = f"≈ {DEAL['staff_to_ms']:,} PEOPLE"
CLOSED_S = "CLOSED 25 APR 2014"
CHENNAI_STOP_S = "PHONE PRODUCTION SUSPENDED FROM 1 NOV 2014"
assert CHENNAI["suspended"] == "1 Nov 2014"
MS_CUTS_S = (f"≈ {MS['cuts_2014_nokia']:,} JOBS · JUL 2014", f"UP TO {MS['cuts_2015']:,} JOBS · JUL 2015")
MS_IMPAIR_S = usd_b(MS["impairment_usd"])                               # "$7.6 BILLION" (Microsoft's own figure)
assert MS_IMPAIR_S == "$7.6 BILLION"
# VI (lines 77-100)
ALU_S = (eur_b(ALU["value"], 1), "ALCATEL-LUCENT · ALL SHARES", "ANNOUNCED 15 APR 2015")
assert ALU_S[0] == "€15.6 BILLION"
BELL_S = ("BELL LABS", f"THE TRANSISTOR · {BELL_LABS['transistor']}", f"{BELL_LABS['nobel_prizes']} NOBEL PRIZES · NOKIA SAYS")
HMD_S = ("HMD", f"LICENSED THE NOKIA NAME FOR PHONES FROM {HMD['licence_from']}")
PATENTS_S = f"{PATENT_FAMILIES['y2025']:,}+ PATENT FAMILIES"
LICENSEES_S = f"{LICENSEES['count_min']}+ LICENSEES · INCLUDING APPLE"
APPLE_SETTLE_S = "SETTLEMENT 14 JUN 2011: ONE-TIME PAYMENT + ONGOING ROYALTIES · AMOUNTS NOT PUBLIC"
FY25_S = eur_b(NET_SALES[2025], 1)                                      # "€19.9 BILLION"
assert FY25_S == "€19.9 BILLION"
SUBS_S = "4.4 BILLION+ MOBILE SUBSCRIPTIONS ON NOKIA NETWORKS · NOKIA SAYS"
assert GSM_TODAY_SUBS == 4.4 * B
STAFF_S = (f"≈ {78_000:,}", f"{FY25['employees_india']:,} IN INDIA")
assert 0.23 < india_staff_share < 0.25                                  # "nearly one in four"
CHENNAI_NOW_S = ("CHENNAI", "BASE STATIONS, RADIO CONTROLLERS, TRANSMISSION", f"{FY25['chennai_m2']:,} m² · LARGEST SITE NOKIA OWNS")
assert FY25["chennai_m2"] == 15_500
LESSONS = ("A LEADER'S NUMBERS CAN HIDE A SHIFT", "SOFTWARE AND ECOSYSTEMS", "FEAR BENDS DECISIONS",
           "A COMPANY IS NOT ITS PRODUCT", "MARKET SHARE IS NOT A MOAT")
LIMITS = ("HINDSIGHT", "SURVIVORSHIP BIAS", "MANY CHOICES LOOKED REASONABLE THEN")
Q_HINDSIGHT = MEMO["hindsight"]

# ---------------------------------------------------------------- 6. the boards: J (chapter start) and U (payoff)
CHAPTERS = {   # n: (numeral, title, sub)  - the J boards and 1C's IN THIS FILM
    1: ("I", "THE MILL ON THE RAPIDS", "1865-1991 · PULP, RUBBER, CABLES"),
    2: ("II", "SELL THE PAST", "1992-2000 · ONE BUSINESS: TELECOMS"),
    3: ("III", "FOUR IN TEN", "2003-2007 · INDIA FIRST"),
    4: ("IV", "THE FALL", "2008-2012 · SOFTWARE, FEAR, TIME"),
    5: ("V", "THE SALE", "2013-2015 · THE PHONES GO"),
    6: ("VI", "WHAT WAS LEFT", "2015-TODAY · AND WHAT TO TAKE FROM IT"),
}
PAYOFF = {     # n: (kicker, line, accent line) - stencilled onto the U board as chapter n ends (later stages refine 2-6)
    1: ("I · THE MILL ON THE RAPIDS", "PULP · RUBBER · CABLE · ELECTRONICS · POWER", "1991: THE FIRST GSM CALL, ON NOKIA KIT"),
    2: ("II · SELL THE PAST", "SOLD: PAPER, PCs, RUBBER, TVs · KEPT: TELECOMS", "1998: WORLD NO. 1 IN MOBILE PHONES"),
    3: ("III · FOUR IN TEN", "437 MILLION PHONES · 58% OF INDIA'S MARKET", "2007 PHONE PROFIT: €7.58 BILLION"),
    4: ("IV · THE FALL", "SYMBIAN 52% TO 38% · ALL PHONES 39% TO 21%", "2012: THE PHONE BUSINESS LOST €1.1 BILLION"),
    5: ("V · THE SALE", "€3.79B BUSINESS + €1.65B LICENCE = €5.44B", "KEPT: NETWORKS AND PATENTS"),
    6: ("VI · WHAT WAS LEFT", "NETWORKS · BELL LABS · 26,000+ PATENT FAMILIES", "A COMPANY IS NOT ITS MOST FAMOUS PRODUCT"),
}
assert SHARE_NOKIA_EST[2008] == 39 and SHARE_NOKIA_EST[2012] == 21
LEGEND = "THE RIVER · ONE RIVER, SIX REACHES · ONE LOG = ONE STATED UNIT · " + DISCLAIMER


# ======================================================================== THE STAGE-2 BLOCK (chapters II-III, 29 Dec 2026)
# Every on-screen string of chapters 2 and 3, from the MODEL BLOCK and stage 1's FILM BLOCK, asserted. No new research.
# Rule 5 (show a phrase one way) shaped several wordings: see the comments. Quoted phrases are asserted against the
# research docstring (copied verbatim into this file's docstring).
_DOC1 = " ".join(__doc__.split())


def _in_doc(phrase):
    return " ".join(phrase.split()) in _DOC1


# ---------------------------------------------------------------- II, 2A: the decision and the new chief executive
EARLY_S = "EARLY 1990s"                                                  # "In the early 1990s, Nokia made a strategic ..."
assert _in_doc("In the early 1990s, Nokia made a strategic decision to focus on telecommunications as its core business")
CORE_PLANK_S = "TELECOMS"
CORE_S = "THE CORE BUSINESS"                                             # (line 22 says "its core business")
DECISION_SRC = SRC_20F14 + " · 'A STRATEGIC DECISION'"
assert _in_doc("a strategic decision")
OLLILA_NAME_S = OLLILA_S[0]                                              # "JORMA OLLILA" (a plain name plank)
OLLILA_BEFORE_S = "PRESIDENT, NOKIA MOBILE PHONES · 1990-92"             # [NOK-20F01] (never the voice's "mobile phone unit")
assert _in_doc("President of Nokia Mobile Phones 1990-1992")
OLLILA_CEO_S = f"CEO FROM {OLLILA_CEO[0]}"                               # lands on "nineteen ninety-two"
assert OLLILA_CEO_S == "CEO FROM 1992" and OLLILA_CEO_S in OLLILA_S[1]
OLLILA_SRC = SRC_20F01
# ---------------------------------------------------------------- II, 2B: the sell-off (1E's planks return, nine of them)
SOLD_ROWS = (("PAPER", "PERSONAL COMPUTERS", "RUBBER"), ("CHEMICALS", "POWER PLANT", "FOOTWEAR"),
             ("CABLE", "ALUMINIUM", "TELEVISION"))                       # rows on the raft (RUBBER, FOOTWEAR leave last)
assert sorted(sum(SOLD_ROWS, ())) == sorted(SOLD_S) and len(SOLD_S) == 9
SOLD_SPRAY_S = "SOLD"
KEPT_SPRAY_S = "KEPT"
SOLD_HEAD_S = "THE SELL-OFF"
SOLD_YEARS_S2 = "DIVESTED 1989-1996"                                      # lands on "nineteen ninety-six"
assert SOLD_YEARS_S2 == SOLD_YEARS_S and _in_doc("were divested between 1989 and 1996")
SOLD_SRC = SRC_20F14 + " · NINE BUSINESSES"
# ---------------------------------------------------------------- II, 2C: 19% (1997), world leader (1998)
SHARE97_YEAR_S = "1997"
SHARE97_S = SHARE_1997_S                                                 # "19%"
SHARE_LABEL_S = "OF ALL MOBILE PHONES SOLD"                              # (line 27: "of the world's mobile phones")
SHARE_SRC_01 = NOKIA_EST + " · " + SRC_20F01
assert _in_doc("from the level of 19% in 1997") and SHARE_NOKIA_EST[1997] == 19
LIT_1997 = SHARE_NOKIA_EST[1997] / 10                                    # 1.9 of ten phones lit (the last one 90 %)
NO1_YEAR_S = f"{WORLD_NO1_FROM}"                                         # "1998"
NO1_SPRAY_S = "NO. 1"
NO1_LABEL_S = "WORLD LEADER · MOBILE PHONES"                             # (never "world leader in mobile phones": line 28)
NO1_QUOTE_S = "'A POSITION NOKIA HAS HELD SINCE 1998'"
NO1_SRC = SRC_20F08
assert _in_doc("a position Nokia has held since 1998") and _in_doc("By 1998, Nokia was the world leader in mobile phones")
# ---------------------------------------------------------------- II, 2D: ≈ 32% (2000) and net sales on one scale
SHARE00_YEAR_S = "2000"
SHARE00_S = SHARE_2000_S                                                 # "≈ 32%"
assert _in_doc("around 32% in 2000") and SHARE_NOKIA_EST[2000] == 32
LIT_2000 = SHARE_NOKIA_EST[2000] / 10                                    # 3.2 of ten phones lit
SHARE_RECAP_S = f"{SHARE97_YEAR_S}: {SHARE97_S}"                         # the row lit to 1.9 on arrival (said in line 27)
SALES_LOG_EUR_M = 1_000                                                  # ONE LOG = €1 BILLION (this station only)
UNIT_LOG_B = "ONE LOG = €1 BILLION"
LOGS_SALES_1997 = NET_SALES[1997] / SALES_LOG_EUR_M                      # 8.849 logs
LOGS_SALES_2000 = NET_SALES[2000] / SALES_LOG_EUR_M                      # 30.376 logs
assert abs(LOGS_SALES_1997 - 8.849) < 1e-9 and abs(LOGS_SALES_2000 - 30.376) < 1e-9
SALES_HEAD_S = "NET SALES · NOKIA GROUP"
SALES_1997_SS, SALES_2000_SS = eur_bs(NET_SALES[1997], 1), eur_bs(NET_SALES[2000], 1)   # "€8.8B" / "€30.4B"
assert SALES_1997_SS == "€8.8B" and SALES_2000_SS == "€30.4B"
sales_mult_1997_2000 = NET_SALES[2000] / NET_SALES[1997]                 # 3.43
SALES_MULT_S = "MORE THAN 3×"                                            # lands on "tripled"
assert 3.0 < sales_mult_1997_2000 < 3.5
SALES_NOTE_S = UNIT_LOG_B + " · " + COMPUTED + " · " + NOMINAL
SALES_SRC = SRC_20F01
# ---------------------------------------------------------------- II, 2E: Finland: 100 log ends = the whole economy
FIN_HEAD_S = "FINLAND"
FIN_LABEL_S = "NOKIA'S PART OF GDP"                                      # (line 30: "Nokia's share of the whole economy")
FIN_1995_S = f"1995: {FIN_GDP_S[0]}"                                     # "1995: 1%"
FIN_2000_S = f"≈ {FIN_GDP_S[1]}"                                         # "≈ 4%" (lands on "four"; ETLA: "as much as 4 percent")
FIN_2000_YEAR_S = "2000"
assert FIN_2000_S == "≈ 4%" and FIN_1995_S == "1995: 1%"
assert _in_doc("In 1995, Nokia's share of the Finnish GDP was only 1 percent, but five years later, in 2000, the share had "
               "quadrupled to as much as 4 percent")
FIN_ENDS = 100                                                           # 100 log ends = all of Finland's GDP
FIN_LIT_1995, FIN_LIT_2000 = round(FINLAND["gdp_share_1995"] * FIN_ENDS), round(FINLAND["gdp_share_2000"] * FIN_ENDS)
assert (FIN_LIT_1995, FIN_LIT_2000) == (1, 4)
FIN_UNIT_S = "100 LOG ENDS = FINLAND'S WHOLE GDP · ONE = 1%"
SRC_ETLA10 = "ETLA (FINNISH ECONOMIC RESEARCH) · 2010"
# ---------------------------------------------------------------- II, 2F: the past paid for the future (a plant for line 87)
PAST_S, FUTURE_S = "THE PAST", "THE FUTURE"
PAST_SUB_S = "9 BUSINESSES · 1989-1996"
assert len(SOLD_S) == 9
FUTURE_SUB_S = "TELECOMS"
TALLY_S = "TIMES IT SOLD ITS PAST"                                       # a tally of two: one cut now, one outline (VI, line 87)
# ---------------------------------------------------------------- III, 3A: the simple phone, India, Guinness, The Penny
N1100_YEAR_S = f"{N1100['launched']}"                                    # "2003" (lands on "two thousand three")
N1100_NAME_S = N1100_S[0]                                                # "NOKIA 1100" (on screen only, never in the voice)
N1100_SUB_S = N1100_S[1]                                                 # "LAUNCHED 2003" (the torch is a picture)
KW_HEAD_S = SRC_KW                                                       # "KNOWLEDGE@WHARTON · 23 AUG 2007"
KW_TITLE_S = "How Did Nokia Succeed in the Indian Mobile Market \u2026"   # the article's title as the research gives it
assert _in_doc("How Did Nokia Succeed in the Indian Mobile Market")
KW_FOOT_S = "RECREATION · PUBLISHED WORDS ONLY"                         # (RECREATION, shorter: fits the page)
assert KW_FOOT_S.split(" · ")[0] == RECREATION.split(" · ")[0]
GWR_TAG_S = "THE GUINNESS RECORD"                                        # (never the voice's 3 words "Guinness World Records")
GWR_T1_S, GWR_T2_S = "BIGGEST-SELLING", "MOBILE PHONE"                   # the record's title, on two lines
assert _in_doc('"Biggest-selling mobile phone"')
GWR_MORE_S = "MORE THAN"
GWR_UNITS_S = "MILLION UNITS SHIPPED"
assert _in_doc("has shipped more than 250 million units") and N1100["units_m"] == 250
GWR_SRC_S = "GUINNESS'S OWN FIGURE · READ 29 DEC 2026"
PENNY_SUB_S = "WHAT ITS DEVELOPERS CALLED IT"
assert _in_doc("known by its developers simply as 'The Penny'") and PENNY_S == "'THE PENNY'"
# ---------------------------------------------------------------- III, 3B: Sriperumbudur, from 2 Jan 2006, built in 23 weeks
CHENNAI_KICK_S = "PRODUCTION FROM"
CHENNAI_DATE_S = CHENNAI["production_start"].upper()                     # "2 JAN 2006"
assert CHENNAI_DATE_S == "2 JAN 2006" and _in_doc('production "on January 2, 2006"')
CHENNAI_PLACE_S = ("SRIPERUMBUDUR", "NEAR CHENNAI · INDIA")
CHENNAI_NTH_S = f"NOKIA'S {CHENNAI['nth_factory']}TH FACTORY WORLDWIDE"   # PTI: "the 10th globally"
assert _in_doc('"the 10th globally"') and CHENNAI["nth_factory"] == 10
WEEKS = CHENNAI["build_weeks"]                                           # 23 week blocks
WEEKS_PRE_S, WEEKS_POST_S = "BUILT IN", "WEEKS"
WEEKS_QUOTE_S = "'A RECORD PERIOD OF 23 WEEKS'"
assert _in_doc("completed in a record period of 23 weeks") and WEEKS == 23
WEEKS_UNIT_S = "ONE BLOCK = ONE WEEK OF BUILDING"
CHENNAI_SRC = SRC_PTI06
# ---------------------------------------------------------------- III, 3C: India 58% (Aug 2007); the plant's 25 million handsets
INDIA_HEAD_S = "INDIA · 2007"
INDIA_LABEL_S = "SHARE OF INDIA'S PHONE MARKET"                          # (line 38: "India's mobile phone market")
assert _in_doc("commands a 58% market share for mobile phones")
LIT_INDIA = INDIA_2007["nokia_share"] * 10                               # 5.8 of ten phones lit
INDIA_SRC = "KNOWLEDGE@WHARTON · AUG 2007"
PLANT_HEAD_S = "CHENNAI PLANT"                                         # (line 39: "the Chennai plant")
PLANT_N = INDIA_2007["chennai_units_m"]                                  # 25 crates (ONE CRATE = 1 MILLION HANDSETS)
PLANT_FIG_S = f"{PLANT_N} MILLION+"
PLANT_LABEL_S = "HANDSETS MADE · BY AUG 2007"
PLANT_UNIT_S = "ONE CRATE = 1 MILLION HANDSETS"
assert _in_doc('"has crossed 25 million handsets"') and PLANT_N == 25 and PLANT_FIG_S in CHENNAI_UNITS_S
# ---------------------------------------------------------------- III, 3D: 2007 worldwide
UNITS07_YEAR_S = "2007 · WORLDWIDE"
UNITS07_N = UNITS_M[2007]                                                # 437
UNITS07_LABEL_S = "MILLION PHONES SHIPPED"
PER_DAY07_FIG_S = f"≈ {phones_per_day_2007 / M:.1f} MILLION"             # "≈ 1.2 MILLION" (lands on "one point two")
PER_DAY07_LABEL_S = "PHONES PER DAY · COMPUTED (÷ 365)"                  # (never "million a day": line 40)
assert PER_DAY07_FIG_S == "≈ 1.2 MILLION" and PER_DAY_2007_S.startswith(PER_DAY07_FIG_S)
UNITS07_SRC = SRC_20F07
SMART07_FIG_S = f"≈ {SMART_SHARE_NOKIA_EST_2007}%"                       # "≈ 50%" (lands on "half")
SMART07_LABEL_S = "OF SMARTPHONES · 2007"                                # SMARTPHONES only (never "one in two phones")
SMART07_SRC = NOKIA_EST + " · " + SRC_20F07
assert SMART07_FIG_S + " " + SMART07_LABEL_S.split(" · ")[0] == SMART_2007_S
LIT_SMART = SMART_SHARE_NOKIA_EST_2007 / 10                              # 5 of ten smartphones lit
SHARE_LINE_PTS = [(y, SHARE_NOKIA_EST[y]) for y in (1997, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007)]
SHARE_LINE_GAP = (1997, 2000)                                            # no estimate for 1998-99 in the research: dashed
SHARE_PEAK = ("Q4 2007", SHARE_Q4_2007)                                  # 40 %: "four in ten" (the chapter's title)
SHARE_LINE_HEAD_S = "SHARE OF ALL PHONES · NOKIA'S ESTIMATES"
SHARE_PEAK_S = f"{SHARE_Q4_2007}% · Q4 2007"                             # "40% · Q4 2007"
SHARE_LINE_SRC = "NOKIA 20-Fs 2001-07 · Q4 2007 RESULTS"
assert SHARE_Q4_2007 == 40 and max(v for _, v in SHARE_LINE_PTS) < SHARE_Q4_2007
# ---------------------------------------------------------------- III, 3E: one euro in five; ≈ €102 billion (end 2007)
LOGS_DS_SALES = DS[2007]["sales"] / LOG_EUR_M                            # 377.05 logs (ONE LOG = €100 MILLION, as 1A)
DS_ROWS = [LOGS_PROFIT] * 4 + [LOGS_DS_SALES - 4 * LOGS_PROFIT]          # five rows the length of the profit boom
assert abs(sum(DS_ROWS) - LOGS_DS_SALES) < 1e-9 and 73 < DS_ROWS[-1] < LOGS_PROFIT
assert 4.9 < LOGS_DS_SALES / LOGS_PROFIT < 5.0                           # "about one euro in every five"
DS07_HEAD_S = "2007 · THE PHONE UNIT"
DS07_PROFIT_S = eur_bs(DS[2007]["op"]) + " PROFIT"                       # "€7.58B PROFIT"
DS07_SALES_S = eur_bs(DS[2007]["sales"], 1)                              # "€37.7B" (lands on "thirty-seven point seven")
DS07_SALES_LABEL_S = "OF SALES"
assert DS07_PROFIT_S == "€7.58B PROFIT" and DS07_SALES_S == "€37.7B"
ONE_IN_FIVE_S = "≈ 1 EURO IN 5"
ONE_IN_FIVE_NOTE_S = f"{DS[2007]['margin'] * 100:.1f}% · " + COMPUTED
assert ONE_IN_FIVE_NOTE_S.startswith("20.1%")
DS07_SRC = "DEVICES & SERVICES · NOKIA 20-F 2008"
MV07_HEAD_S = "MARKET VALUE · END 2007"
MV07_S = MV_2007_S                                                       # "≈ €102 BILLION" (the voice: "about a hundred")
MV07_SUB_S = "ALL SHARES × THE PRICE, 28 DEC 2007"
assert PRICE["28 Dec 2007 close"] == 26.52
# ---------------------------------------------------------------- III, 3F: 9 Jan 2007
IPHONE_DATE_S, IPHONE_PLACE_S, IPHONE_WHAT_S = IPHONE_S                  # three strings (never "San Francisco, Apple")
P02_LABEL_S = ("STEVE JOBS TALKS ABOUT THE IPHONE", "PHOTO: TOM COATES · CC BY 2.0")
SHAPES_S = ("KEYPAD", "TOUCH SCREEN", "GENERIC DRAWINGS · NO REAL MODEL")
IPHONE_SRC = "APPLE NEWSROOM · 9 JAN 2007"
assert IPHONE_ANNOUNCED == "9 Jan 2007"


# ======================================================================== THE STAGE-3 BLOCK (chapters IV-V, 29 Dec 2026)
# Every on-screen string of chapters 4 and 5, from the MODEL BLOCK, stage 1's FILM BLOCK and the stage-2 block, asserted.
# No new research. Rule 5 (show a phrase one way) shaped many wordings: see the comments. Quotes are checked against the
# research docstring with _in_doc(). CARE: the fall's explanations keep their owners (the memo = the CEO's published
# words; the study = the researchers' findings and argument; informants anonymous); Elop: role, date, memo words only;
# Microsoft's figures are Microsoft's, in US$, never converted; Chennai: plain, no amounts, no blame, no headcount.
import math as _math

# ---------------------------------------------------------------- IV, 4A: 2008, the most phones ever; the first Android phone
YEAR08_S = "2008"                                                        # lands on "two thousand eight"
UNITS08_N = UNITS_M[2008]                                                # 468 (lands on "four hundred")
UNITS08_LABEL_S = "MILLION PHONES SHIPPED"                               # (as 3D; never "more phones than ever")
UNITS08_MOST_S = "THE MOST IN ANY YEAR"
assert UNITS08_N == 468 and UNITS08_N == max(UNITS_SERIES.values()) and UNITS_2008_S == "468 MILLION"
PER_SEC08_S = PER_SEC_2008_S                                             # "≈ 15 EVERY SECOND" (lands on "fifteen")
PER_SEC08_NOTE_S = "COMPUTED · ÷ 366 DAYS ÷ 86,400 SECONDS"              # 2008 was a leap year
CONVEYOR_RATE = phones_per_sec_2008                                      # 14.8 phones a second: the belt runs at this rate
assert 14.5 < CONVEYOR_RATE < 15.0
CONVEYOR_S = "THE BELT RUNS AT THE 2008 RATE · GENERIC DRAWING"
UNITS08_SRC = SRC_20F08
G1_DATE_S = G1_S[0]                                                      # "22 OCT 2008" (lands on "October")
G1_QUOTE_S = "'THE FIRST PHONE POWERED BY ANDROID'"                      # T-Mobile's own headline (never "first Android phone")
assert _in_doc("the First Phone Powered by Android") and ANDROID_G1["on_sale_us"] == "22 Oct 2008"
G1_WHAT_S = "T-MOBILE G1 · IN US STORES"                                 # (never "on sale in the US": line 46)
G1_SRC = "T-MOBILE NEWSROOM · SEP 2008"
MONTHS_HEAD_S = "2007-2008, MONTH BY MONTH"
IPHONE_MARK_S = "IPHONE ANNOUNCED"                                       # 9 Jan 2007 (3F)
ANDROID_MARK_S = "ANDROID ARRIVES"                                       # (never "first Android phone": line 46)
assert IPHONE_ANNOUNCED.endswith("Jan 2007")
# ---------------------------------------------------------------- IV, 4B: the touch-screen myth, checked
MYTH_HEAD_S = "THE MYTH"
MYTH_L1_S, MYTH_L2_S = "'NOKIA IGNORED", "TOUCH SCREENS'"                # the claim being checked, on two lines of a plank
TOO_SIMPLE_S = "TOO SIMPLE"                                              # sprayed on "too simple"
T7710_NAME_S, T7710_DATE_S, T7710_WHAT_S = TOUCH_7710_S                  # "NOKIA 7710" · "ANNOUNCED 2 NOV 2004" · "TOUCH SCREEN + PEN"
T7710_SRC = "RCR WIRELESS · 2 NOV 2004"
assert _in_doc("with pen input includes a wide touch screen")
_m_7710 = (_d(IPHONE_ANNOUNCED).year - _d(NOKIA_7710_ANNOUNCED).year) * 12 + (_d(IPHONE_ANNOUNCED).month - _d(NOKIA_7710_ANNOUNCED).month)
MONTHS_7710_S = f"{_m_7710} MONTHS EARLIER"                              # 2 Nov 2004 -> 9 Jan 2007 (and 7 days)
assert _m_7710 == 26 and _d(IPHONE_ANNOUNCED).day > _d(NOKIA_7710_ANNOUNCED).day and MONTHS_7710_S == "26 MONTHS EARLIER"
T5800_NAME_S, T5800_DATE_S = TOUCH_5800_S[0], TOUCH_5800_S[1]           # "NOKIA 5800" · "OCT 2008" (lands on "October")
T5800_STUDY_S = "'FIRST TOUCH-PHONE' · THE STUDY"                        # Vuori & Huy's words
assert _in_doc("first touch-phone, 5800 (Oct.)") and NOKIA_5800 == "Oct 2008"
T5800_LATE_S = "≈ 1½ YEARS LATE"                                         # lands on "year and a half" (INSEAD's "one and a half
T5800_WHO_S = "THE RESEARCHERS · INSEAD 2015"                            #  years late": rule 5 -> not quoted word for word)
assert _in_doc('"one and a half years late"')
SHAPES4_S = "GENERIC DRAWINGS, NOT THE REAL PHONES"
TL_YEARS = (2004, 2005, 2006, 2007, 2008, 2009)                          # the small timeline under the myth
TL_IPHONE_S = "IPHONE"                                                   # 9 Jan 2007
# ---------------------------------------------------------------- IV, 4C: Symbian, 52% -> 38% of smartphones sold (Gartner)
SYM_NAME_S = "SYMBIAN"
SYM_SUB_S = "SOFTWARE ON NOKIA'S SMARTPHONES"                            # (never "its smartphone software")
SYM_HEAD_S = "SHARE OF ALL SMARTPHONES SOLD"                             # (line 50: "of the smartphones sold")
SYM_PTS = [(y, SYMBIAN_SHARE[y]) for y in (2008, 2009, 2010)]            # 52.4, 46.9, 37.6 (Gartner, smartphones sold)
SYM_VALS_S = {y: f"{v:.0f}%" for y, v in SYM_PTS}
assert SYM_VALS_S == {2008: "52%", 2009: "47%", 2010: "38%"} and (SYM_VALS_S[2008], SYM_VALS_S[2010]) == SYMBIAN_S
SYM_DROP_S = f"≈ {symbian_drop_2008_2010:.0f} POINTS LOWER · COMPUTED"   # 14.8 points in two years
assert SYM_DROP_S == "≈ 15 POINTS LOWER · COMPUTED"
SYM_SRC = "GARTNER · VIA TECHCRUNCH (23 FEB 2010) AND COMPUTERWORLD (9 FEB 2011)"
SYM_GAUGE_S = "EACH POST: 0 TO 100% OF SMARTPHONES SOLD"
# ---------------------------------------------------------------- IV, 4D: the memo (Feb 2011), exact words as Engadget printed them
MEMO_DATE_S = "FEB 2011"                                                 # lands on "February" (the memo; published 8 Feb 2011)
MEMO_HEAD_S = "NOKIA · CEO'S MEMO TO STAFF"                              # (never "wrote to staff": line 51)
MEMO_FOOT_S = "RECREATION · ONLY THE MEMO'S OWN WORDS"
MEMO_SRC_S = SRC_ENG                                                     # "MEMO TEXT AS PUBLISHED BY ENGADGET · 8 FEB 2011"
MEMO_LABEL_S = "RECREATION · " + MEMO_SRC_S
assert MEMO_LABEL_S == "RECREATION · MEMO TEXT AS PUBLISHED BY ENGADGET · 8 FEB 2011" and MEMO_PUBLISHED == "8 Feb 2011"
assert not MEMO["ecosystems"].endswith(".")                              # the sentence goes on in the memo: shown with "..."
MEMO_ECO_LINES = ("The battle of devices has now become a", "war of ecosystems ...")
assert " ".join(MEMO_ECO_LINES) == MEMO["ecosystems"] + " ..."
MEMO_FELL_LINES = ("We fell behind, we missed big trends,", "and we lost time.")
assert " ".join(MEMO_FELL_LINES) == MEMO["fell_behind"]
ELOP_NAME_S = "STEPHEN ELOP"
ELOP_ROLE_S = "NOKIA CEO FROM 21 SEP 2010"                               # [NOK-20F10]: role and date only
assert _in_doc("Stephen Elop \"as from September 21, 2010\"")
P03_LABEL_S = ("PHOTO: 2015, AS A MICROSOFT EXECUTIVE", "PESTOVERDE (MAURIZIO PESCE) · CC BY 2.0")
ELOP_SRC = "NOKIA ANNUAL REPORT (20-F) 2010"
# ---------------------------------------------------------------- IV, 4E: the study (Vuori & Huy, ASQ 2016) and OPEN QUESTION A
STUDY_PAGE_HEAD_S = "VUORI & HUY · 2016"
STUDY_PAGE_HEAD2_S = "ADMINISTRATIVE SCIENCE QUARTERLY"
STUDY_PAGE_FOOT_S = "RECREATION · 76 INTERVIEWS · ANONYMOUS"
assert STUDY_N == 76 and "76 interviews" in __doc__ and _in_doc("Administrative Science Quarterly 61(1): 9-51, 2016")
STUDY_TITLE_S = "\u2026 How Nokia Lost the Smartphone Battle"           # the subtitle (as 1B shows it)
assert _in_doc("Process: How Nokia Lost the Smartphone Battle")
Q_KEYS_PAGE = Q_VH_KEYBOARDS.replace("goddamn ", "... ")                 # exact; "goddamn" cut with "..." (CARE)
assert Q_KEYS_PAGE == ("[We sold] the classic smartphones with old-fashioned keyboards in such ... huge numbers that some "
                       "people questioned why we should even make touch-screen phones")
Q_KEYS_WHO_S = "ONE MANAGER · ANONYMOUS"
FIND_HEAD_S = "THE RESEARCHERS' FINDINGS"
FIND_SRC_S = "VUORI & HUY, ASQ 2016 · HUY & VUORI, INSEAD 2015"
FIND_S = (("SHARED FEAR", "THE STUDY'S WORDS"),
          ("QUARTERLY TARGETS", "FEAR OF MISSING THEM"),                 # (never "missing quarterly targets": line 55)
          ("SHORT-TERM FOCUS", "'TEMPORAL MYOPIA' · THE STUDY"),          # (never "short-term products": line 56)
          ("BAD NEWS STAYED DOWN", ""))                                   # (never "did not travel up": line 56)
assert _in_doc("shared fear") and _in_doc('"temporal myopia"') and _in_doc("not meeting their quarterly targets")
assert _in_doc("afraid to publicly acknowledge the inferiority of Symbian")
LOOP_A_ANS_S = ("OPEN QUESTION A · ANSWERED", "IF THEY SAW IT COMING, WHY COULDN'T THEY STOP IT?")
assert LOOP_A_ANS_S[1] == LOOP_A_S[1]
ARGUE_HEAD_S = "THE RESEARCHERS' ARGUMENT:"
ARGUE_S = ("NOT BLINDNESS", "NOT COMPLACENCY", "NOT INFERIOR TECHNOLOGY")   # (line 58 says "not weaker technology")
assert _in_doc("that its leaders didn't see the disruptive") and _in_doc("that the company was complacent")
assert _in_doc("that Nokia was technically inferior to Apple")
ARGUE_QUOTE_S = "'" + Q_INSEAD_NONE.upper() + "' · HUY & VUORI, INSEAD 2015"
assert Q_INSEAD_NONE == "We argue that it was none of the above."
# ---------------------------------------------------------------- IV, 4F: 2011-2012 in six panels
WP_DATE_S = MS_PARTNERSHIP.upper()                                       # "11 FEB 2011" (lands on "February")
WP_S = "WINDOWS PHONE"
WP_SUB_S = "MICROSOFT'S SOFTWARE"                                        # (never "Microsoft's Windows Phone")
WP_QUOTE_S = "'ITS PRINCIPAL SMARTPHONE STRATEGY'"
assert WP_DATE_S == "11 FEB 2011" and _in_doc("Nokia would adopt Windows Phone as its principal smartphone strategy")
WP_SRC = "NOKIA RELEASE · 11 FEB 2011"                                  # (Form 6-K)
JOBS_HEAD_S = "JOB CUTS ANNOUNCED"
JOBS_A_N, JOBS_B_N = JOB_CUTS_NOKIA["Apr 2011"] // 1000, JOB_CUTS_NOKIA["Jun 2012"] // 1000      # 4 and 10 figures
JOBS_A_S, JOBS_B_S = JOBS_S[0].split(" · "), JOBS_S[1].split(" · ")      # ("≈ 4,000", "APR 2011"), ("UP TO 10,000", "JUN 2012")
assert (JOBS_A_N, JOBS_B_N) == (4, 10) and JOBS_A_S == ["≈ 4,000", "APR 2011"] and JOBS_B_S == ["UP TO 10,000", "JUN 2012"]
JOBS_UNIT_S = "ONE FIGURE = 1,000 JOBS"
JOBS_SRC = SRC_20F12
ALLPH_HEAD_S = "PHONES SOLD · NOKIA'S PART"                              # (never "share of all phones": line 61)
LIT_2008 = SHARE_NOKIA_EST[2008] / 10                                    # 3.9 of ten phones lit (as 1A / 2C / 3C)
LIT_2012 = SHARE_NOKIA_EST[2012] / 10                                    # 2.1
assert (LIT_2008, LIT_2012) == (3.9, 2.1)
ALLPH_2008_S = f"2008: {SHARE_NOKIA_EST[2008]}%"                         # "2008: 39%" (laid out lit: the start point)
ALLPH_2012_S = SHARE_2012_S                                              # "21%" (lands on "twenty-one")
ALLPH_2012_YEAR_S = "2012"
ALLPH_SRC_S = ("2008: NOKIA'S OWN ESTIMATE", "2012: STRATEGY ANALYTICS, IN NOKIA'S 20-F")
assert _in_doc("According to Strategy Analytics, Nokia's mobile device volume market share was 21% in 2012")
SMART_HEAD_S = "SMARTPHONES SHIPPED"                                     # Nokia's (line 62: "smartphone shipments")
SMART_2010_S = f"2010 · {SMART_DEVICES_M[2010]:g} MILLION"
SMART_2012_S = f"2012 · {SMART_DEVICES_M[2012]:g} MILLION"
SMART_FALL_PCT_S = f"−{smart_fall_2010_2012:.0%}"                        # "−66%" (lands on "two-thirds")
assert SMART_FALL_PCT_S == "−66%" and SMART_FALL_S == "103.6M TO 35.1M"
SMART_NOTE_S = COMPUTED + " · 2010 TO 2012"
SMART_SRC = "NOKIA 20-F 2011, 2012"
DSL_HEAD_S = "PHONE UNIT · OPERATING PROFIT"                             # (never "the phone business": line 63)
DSL_YEARS = (2007, 2008, 2010, 2011, 2012)                               # the research has no 2009 figure for the unit
DSL_LOGS = {y: DS[y]["op"] / LOG_EUR_M for y in DSL_YEARS}               # 75.84, 58.16, 35.4, 8.84, -11 (ONE LOG = €100M)
assert DSL_LOGS[2012] == -11 and abs(DSL_LOGS[2007] - LOGS_PROFIT) < 1e-9 and 2009 not in DS
DSL_2007_S = eur_bs(DS[2007]["op"])                                      # "€7.58B"
DSL_2012_S = "−" + eur_bs(-DS[2012]["op"], 1)                            # "−€1.1B" (lands on "one point one")
assert DSL_2012_S == "−€1.1B" and DS_LOSS_2012_S.startswith("−€1.1")
DSL_NOTE_S = UNIT_LOG + " · NO 2009 FIGURE IN THIS SOURCE"
DSL_SRC = "DEVICES & SERVICES · 20-F 2008, 2012 · " + NOMINAL
PRICE_HEAD_S = "SHARE PRICE · HELSINKI"                                  # (never "Nokia's share price": line 64)
PRICE_HI, PRICE_LO = PRICE["2007 high (Q4)"], PRICE["2012 low (Q3)"]
PRICE_HI_S, PRICE_LO_S = PRICE_PTS_S                                     # "€28.60 · Q4 2007 HIGH", "€1.33 · Q3 2012 LOW"
PRICE_FALL4_S = PRICE_FALL_S                                             # "−95%" (lands on "ninety-five")
PRICE_NOTE_S = "PAST PRICES · NOT A FORECAST"
PRICE_SRC = "NOKIA 20-F 2008, 2012"
assert PRICE_HI_S == "€28.60 · Q4 2007 HIGH" and PRICE_LO_S == "€1.33 · Q3 2012 LOW"
# ---------------------------------------------------------------- V, 5A: Siemens' half of the networks joint venture (Aug 2013)
NSN_DATE_S = "AUG 2013"                                                  # lands on "August" (closed 7 Aug 2013)
NSN_HEAD_S = "NOKIA SIEMENS NETWORKS"                                    # the joint business (split from "Siemens' half")
NSN_HALF_S = ("NOKIA · 50%", "SIEMENS · 50%")
assert _in_doc("Siemens' 50%")
NSN_BOUGHT_S = "BOUGHT"
NSN_PRICE_S = NSN_S[0]                                                   # "€1.7 BILLION" (lands on "one point seven")
NSN_FOR_S = "FOR SIEMENS' 50% · " + NSN_S[2]                             # "... · CLOSED 7 AUG 2013"
NSN_NOW_S = "NETWORKS · 100% NOKIA"
NSN_KEPT_S = "KEPT"
NSN_KEPT_SUB_S = "SEE CHAPTER VI"
NSN_SRC = SRC_20F14 + " · ANNOUNCED 1 JUL 2013"
assert NSN_BUYOUT["announced"] == "1 Jul 2013" and NSN_PRICE_S == "€1.7 BILLION"
# ---------------------------------------------------------------- V, 5B: Microsoft (3 Sep 2013): the price, the same logs as 1A
DEAL_DATE_S = DEAL["announced"].upper()                                  # "3 SEP 2013" (lands on "September")
DEAL_WHAT_S = "MICROSOFT AGREES TO BUY"                                  # (never "sell its phone business to Microsoft")
DEAL_SUB_S = "THE PHONE BUSINESS + A PATENT LICENCE"
DEAL_BUS_S = eur_bs(DEAL["business"]) + " · BUSINESS"                    # "€3.79B · BUSINESS"
DEAL_LIC_S = eur_bs(DEAL["licence"]) + " · PATENT LICENCE"               # "€1.65B · PATENT LICENCE"
DEAL_LIC_YRS_S = "10 YEARS"                                              # (never "ten-year patent licence": line 68)
DEAL_TOTAL_S = "= " + eur_b(DEAL["total"])                               # "= €5.44 BILLION"
assert DEAL_TOTAL_S == "= €5.44 BILLION" and _in_doc("EUR 1.65 billion to license Nokia's patents")
DEAL_UNIT_S = UNIT_LOG + " · THE SAME LOGS AS CHAPTER I"
STAFF_N = DEAL["staff_to_ms"] // 1000                                    # 32 figures (ONE FIGURE = 1,000 PEOPLE)
STAFF_FIG_S = STAFF_TO_MS_S                                              # "≈ 32,000 PEOPLE" (lands on "thirty-two")
STAFF_SUB_S = "EXPECTED TO TRANSFER"                                     # Microsoft's word (never "expected to move")
STAFF_UNIT_S = "ONE FIGURE = 1,000 PEOPLE"
assert STAFF_N == 32 and STAFF_FIG_S == "≈ 32,000 PEOPLE" and _in_doc("approximately 32,000 people are expected to transfer")
DEAL_SRC = SRC_MS13
# ---------------------------------------------------------------- V, 5C: the phones sold, networks and patents kept (line 70)
SOLD5_HEAD_S, KEPT5_HEAD_S = "SOLD", "KEPT"
SOLD5_PLANK_S = "THE PHONES"
SOLD5_SUB_S = "TO MICROSOFT · NOT THE COMPANY"
KEPT5_PLANKS_S = ("NETWORKS", "PATENTS")
P04_LABEL_S = ("A NOKIA LUMIA ON A MICROSOFT DESK", "PHOTO: MATTY RING · CC BY 2.0")
SPLIT_SRC = SRC_20F14 + " · " + SRC_MS13
# ---------------------------------------------------------------- V, 5D: Chennai (plain and factual; no amounts, no blame)
CHN_HEAD_S = "CHENNAI PLANT · SRIPERUMBUDUR"
CHN_CLOSED_S = CLOSED_S                                                  # "CLOSED 25 APR 2014" (lands on "April")
CHN_CLOSED_WHAT_S = "MICROSOFT DEAL"
CHN_OUT_S = "CHENNAI · NOT IN THE DEAL"                                  # lit on "Chennai"
assert DEAL["closed"] == "25 Apr 2014" and _in_doc("Nokia's manufacturing facilities in Chennai in India")
CHN_STOP_S = "PHONE PRODUCTION SUSPENDED"                                # (never "suspended phone production": line 72)
CHN_STOP_DATE_S = "FROM 1 NOV 2014"                                      # lands on "first of November"
assert CHENNAI_STOP_S == CHN_STOP_S + " " + CHN_STOP_DATE_S and CHENNAI["suspended"] == "1 Nov 2014"
CHN_ORDERS_S = "MICROSOFT'S ORDERS HAD ENDED"                            # (never "ended its orders")
CHN_TAX_S = "TAX DISPUTE"
CHN_FROZEN_S = "ASSETS FROZEN"
assert _in_doc('Assets "frozen') and _in_doc("in a dispute over taxes")
CHN_JOBS_S = "THOUSANDS OF JOBS"                                         # no number: 6,600 vs 7,000 (two counts)
assert CHENNAI["staff_2013_14"] == (6_600, 7_000)
CHN_START_S = "2 JAN 2006 · PRODUCTION STARTS"                           # 3B's date, recalled
CHN_RECAP_S = "25 MILLION+ HANDSETS BY AUG 2007 · CHAPTER III"
CHN_SRC_A = "NOKIA RELEASE · 25 APR 2014"
CHN_SRC_B = "AFP · THE REGISTER · PCWORLD · 7 OCT 2014"
# ---------------------------------------------------------------- V, 5E: Microsoft's own figures (US$, as Microsoft reported them)
MSF_HEAD_S = "MICROSOFT'S FIGURES · US$, AS IT REPORTED THEM"
MSF_2014_DATE_S = "17 JUL 2014"
MSF_2014_S = f"≈ {MS['cuts_2014_nokia']:,} JOBS"                         # "≈ 12,500 JOBS" (lands on "twelve thousand")
MSF_2014_SUB_S = ("TIED TO NOKIA DEVICES & SERVICES", f"OF UP TO {MS['cuts_2014']:,} CUTS")
assert MSF_2014_S == "≈ 12,500 JOBS" and MS_CUTS_S[0].startswith(MSF_2014_S) and _in_doc("about 12,500 professional and factory positions")
MSF_2015_DATE_S = "8 JUL 2015"
MSF_2015_S = MS_IMPAIR_S                                                 # "$7.6 BILLION" (lands on "seven point six")
MSF_2015_WHAT_S = "IMPAIRMENT ('WRITE-DOWN')"
MSF_2015_JOBS_S = f"UP TO {MS['cuts_2015']:,} MORE JOBS"                 # lands on "seven thousand eight hundred"
MSF_2015_JOBS_SUB_S = "'PRIMARILY' PHONES · NOT CONVERTED TO €"
assert MSF_2015_JOBS_S == "UP TO 7,800 MORE JOBS" and _in_doc("reduction of up to 7,800 positions, primarily in the phone")
MSF_SRC_S = ("MICROSOFT RELEASE (8-K) · 17 JUL 2014", "MICROSOFT RELEASE (8-K) · 8 JUL 2015")
MSF_UNIT_S = "ONE FIGURE = 1,000 JOBS"
MSF_N = (MS["cuts_2014_nokia"] / 1000, MS["cuts_2015"] / 1000)           # 12.5 and 7.8 figures (the last cut to its part)
assert MSF_N == (12.5, 7.8)
# ---------------------------------------------------------------- V, 5F: what remained (laid out pale: chapter VI lights it)
LEFT_HEAD_S = "LEFT AFTER THE SALE"                                      # (never "what was left": line 76)
LEFT_PLANKS_S = ("NOKIA NETWORKS", "HERE", "NOKIA TECHNOLOGIES")          # the 20-F 2014's three businesses
assert _in_doc("Nokia emerged with three businesses - Nokia Networks, HERE and Nokia Technologies")
LEFT_GONE_S = "THE PHONES · SOLD"
LEFT_SRC = SRC_20F14 + " · 'THREE BUSINESSES'"
assert _in_doc("three businesses")


# ======================================================================== THE STAGE-4 BLOCK (chapter VI, the finale, 29 Dec 2026)
# Every on-screen string stage 4 adds, from the MODEL BLOCK and the earlier blocks (untouched), asserted. No new research.
# Rule 5 (show a phrase one way) shaped the wordings (comments). CARE: Apple, Microsoft, HMD, Alcatel-Lucent, Bell Labs in
# plain type; Apple's terms not public; Chennai's factory never claimed to be the old phone plant; the lessons general.

# ---------------------------------------------------------------- continuity: 4F's smartphone planks, shorter labels (540 px)
SMART_2010_SH = f"2010 · {SMART_DEVICES_M[2010]:g}M"                     # "2010 · 103.6M" (was "... MILLION": the 2012 label
SMART_2012_SH = f"2012 · {SMART_DEVICES_M[2012]:g}M"                     #  ran through its dashed loop; now bigger and inside)
assert (SMART_2010_SH, SMART_2012_SH) == ("2010 · 103.6M", "2012 · 35.1M") and SMART_FALL_S == "103.6M TO 35.1M"
FOOT4F_S = "NOKIA 20-F 2008, 2011, 2012"                                 # the 2012 share's source is in its own panel


# ---------------------------------------------------------------- VI, 6A: 1F's network returns: what Nokia kept (line 77)
NET6_DATE_S = GSM_DATE_S                                                 # "1 JUL 1991" (lands on "first")
NET6_WHAT_S = GSM_S[0]                                                   # "FIRST CALL ON GSM" (never "first GSM call": line 77)
NET6_SUB_S = GSM_S[1] + " · " + GSM_S[2]                                 # "NOKIA PHONE · NOKIA-BUILT NETWORK"
NET6_REF_S = "THE NETWORK OF CHAPTER I · 20-F 2014"
KEPT6_S = "KEPT"                                                         # sprayed on "kept" (5A's KEPT, again)
LEFT6_HEAD_S = LEFT_HEAD_S + " · 2014"                                   # 5F's three planks, brought back
HERE6_SOLD_S = "SOLD " + HERE_SALE["closed"].upper()                     # "SOLD 4 DEC 2015" (20-F 2015)
HERE6_SRC_S = "TO AUDI, BMW AND DAIMLER · NOKIA 20-F 2015"
assert HERE6_SOLD_S == "SOLD 4 DEC 2015" and HERE_SALE["buyers"] == ("Audi", "BMW", "Daimler") and LEFT_PLANKS_S[1] == "HERE"
assert _in_doc("HERE sold to Audi, BMW and Daimler")
# ---------------------------------------------------------------- VI, 6B: Alcatel-Lucent (shares), Bell Labs, HMD (lines 78-80)
ALU_DATE_S = ALU["announced"].upper()                                    # "15 APR 2015" (lands on "twenty fifteen")
ALU_NAME_S = "ALCATEL-LUCENT"
ALU_FIG_S = ALU_S[0]                                                     # "€15.6 BILLION" (lands on "fifteen point six")
ALU_HOW_S = "ALL-SHARE DEAL"                                             # (never "in shares": line 78)
ALU_DONE_S = "COMPLETED JAN 2016 · 20-F 2015"
assert ALU_FIG_S == "€15.6 BILLION" and ALU_DATE_S == "15 APR 2015" and ALU["settled"].endswith("Jan 2016")
assert _in_doc("all-share transaction valued at") and _in_doc("EUR 15.6 billion on a fully diluted basis")
ALU_CERT_S = "ILLUSTRATION"                       # the certificates are generic
BELL_NAME_S = BELL_S[0]                                                  # "BELL LABS"
BELL_WHAT_S = "THE TRANSISTOR"                                           # lit on "transistor"
BELL_YEAR_S = f"{BELL_LABS['transistor']}"                               # "1947" (lands on "transistor": screen only)
BELL_NOBEL_S = BELL_S[2]                                                 # "10 NOBEL PRIZES · NOKIA SAYS" (attributed)
BELL_VIA_S = "VIA ALCATEL-LUCENT, 2016"
BELL_SYM_S = "ITS SYMBOL"
BELL_SRC_S = "NOKIA.COM · READ 29 DEC 2026"
assert BELL_YEAR_S == "1947" and BELL_NOBEL_S == "10 NOBEL PRIZES · NOKIA SAYS" and "\"10 Nobel Prizes\"" in __doc__
assert _in_doc("1947 Transistor: We invent the transistor") and _in_doc("(Bell Labs, now Nokia Bell Labs)")
HMD_YEAR_S = f"FROM {HMD['licence_from']}"                               # "FROM 2016" (lands on "twenty sixteen")
HMD_NAME_S = HMD_S[0]                                                    # "HMD" (plain type; lit on "HMD")
HMD_WHAT_S = "NOKIA-BRANDED PHONES"                                      # (never "phones with the Nokia name": line 80)
HMD_HOW_S = "UNDER LICENCE"
HMD_TAG_S = "NOKIA"                                                      # the name on a paper tag (the name lent)
HMD_TERMS_S = "EXCLUSIVE TO MAR 2026"
HMD_SRC_S = "NOKIA 20-F 2025"
HMD_GEN_S = "GENERIC DRAWING"
assert HMD_YEAR_S == "FROM 2016" and HMD["exclusive_to"] == "March 2026" and HMD_TERMS_S.endswith("MAR 2026")
# ---------------------------------------------------------------- VI, 6C: patents, licensees, OPEN QUESTION B (lines 81-83)
PAT_HEAD_S = LEFT_PLANKS_S[2] + " · PATENTS"                             # "NOKIA TECHNOLOGIES · PATENTS" (5F's third plank)
PAT_N = PATENT_FAMILIES["y2025"] // 1000                                 # 26 marked logs (ONE MARKED LOG = 1,000 FAMILIES)
PAT_FIG_S = f"{PATENT_FAMILIES['y2025']:,}+"                             # "26,000+" (lands on "twenty-six")
PAT_LABEL_S = "PATENT FAMILIES"
PAT_UNIT_S = "ONE MARKED LOG = 1,000 FAMILIES"                          # (never "1,000 patent families": line 81)
PAT_SRC_S = "NOKIA 20-F 2025"
assert PAT_N == 26 and PAT_FIG_S == "26,000+" and PATENTS_S == PAT_FIG_S + " " + PAT_LABEL_S and _in_doc('"26 000+ patent families"')
LIC_N = LICENSEES["count_min"]                                           # 250 tags (ONE TAG = ONE LICENSEE)
LIC_FIG_S = f"{LIC_N}+"                                                  # "250+" (lands on "two hundred")
LIC_LABEL_S = "LICENSEES"
LIC_UNIT_S = "ONE TAG = ONE LICENSEE"
LIC_APPLE_S = "APPLE"                                                    # plain type, no logo (lit on "Apple")
LIC_SRC_S = "NOKIA 20-F 2025 · ALL PROGRAMS"
assert LIC_N == 250 and LICENSEES_S.startswith(LIC_FIG_S + " " + LIC_LABEL_S) and "Apple" in LICENSEES["named"]
assert _in_doc("more than 250 licensees across all our programs")
LOOP_B_ANS_S = ("OPEN QUESTION B · ANSWERED", LOOP_B_S[1])               # ring B returns (as 4E's ring A)
APPLE_ANS_S = "APPLE: A LICENSEE OF NOKIA'S PATENTS"                     # (never "pays Nokia": line 83)
SETTLE_S = ("SETTLEMENT 14 JUN 2011: ONE-TIME PAYMENT + ONGOING ROYALTIES", "AMOUNTS NOT PUBLIC · NOKIA 20-F 2011")
assert " · ".join((SETTLE_S[0], SETTLE_S[1].split(" · ")[0])) == APPLE_SETTLE_S and APPLE_SETTLEMENT == "14 Jun 2011"
# ---------------------------------------------------------------- VI, 6D: Nokia today (lines 84-86)
FY_YEAR_S = "2025"                                                       # lands on "twenty twenty-five"
FY_HEAD_S = "NET SALES · ONE LOG = €1 BILLION"
LOGS_DS07_SALES = DS[2007]["sales"] / 1000                               # 37.7 logs: the 2007 phone unit's sales (3E)
LOGS_FY25 = NET_SALES[2025] / 1000                                       # 19.9 logs: all of Nokia, 2025
FY07_ROW_S, FY25_ROW_S = "2007 · THE PHONE UNIT ALONE", "2025 · ALL OF NOKIA"
FY07_S = eur_bs(DS[2007]["sales"], 1)                                    # "€37.7B" (laid out: chapter III's figure)
FY25_FIG_S = FY25_S                                                      # "€19.9 BILLION" (lands on "nineteen point nine")
FY_NOTE_S = NOMINAL + " · NOKIA 20-F 2008, 2025"
assert FY07_S == "€37.7B" and FY25_FIG_S == "€19.9 BILLION" and round(LOGS_DS07_SALES, 1) == 37.7 and round(LOGS_FY25, 1) == 19.9
assert LOGS_FY25 < LOGS_DS07_SALES and 1.89 < ds_sales_2007_vs_group_2025 < 1.90
SUBS_FIG_S = "4.4 BILLION+"                                              # lands on "four point four" (Nokia's own figure)
SUBS_LABEL_S = "SUBSCRIPTIONS ON NOKIA NETWORKS"                         # (never "billion mobile subscriptions": line 84)
SUBS_SRC_S = "NOKIA SAYS · NOKIA.COM, 2026"
assert GSM_TODAY_SUBS == 4.4e9 and SUBS_S.startswith(SUBS_FIG_S + " MOBILE " + SUBS_LABEL_S)
STAFF6_HEAD_S = "PEOPLE · 2025 AVERAGE"
STAFF6_N, INDIA6_N = 78, FY25["employees_india"] / 1000                  # 78 figures, 18.3 lit (ONE FIGURE = 1,000 PEOPLE)
STAFF6_FIG_S = STAFF_S[0]                                                # "≈ 78,000" (lands on "seventy-eight")
INDIA6_FIG_S = STAFF_S[1]                                                # "18,300 IN INDIA" (lands on "Eighteen")
ONE_IN_4_S = "≈ 1 IN 4 · " + COMPUTED                                    # lands on "one in four" (18,300 ÷ 78,000 = 23.5%)
STAFF6_UNIT_S = "ONE FIGURE = 1,000 PEOPLE"
STAFF6_SRC_S = "NOKIA 20-F 2025"
assert (STAFF6_FIG_S, INDIA6_FIG_S) == ("≈ 78,000", "18,300 IN INDIA") and INDIA6_N == 18.3 and abs(FY25["employees_avg"] - 78_000) < 100
assert abs(india_staff_share - 0.25) < abs(india_staff_share - 0.20) and india_staff_share < 0.25   # "nearly one in four"
CHN6_HEAD_S = "NOKIA FACTORY · 2025"
CHN6_NAME_S = CHENNAI_NOW_S[0]                                           # "CHENNAI" (lit on "Chennai")
CHN6_WHAT_S = CHENNAI_NOW_S[1]                                           # "BASE STATIONS, RADIO CONTROLLERS, TRANSMISSION"
CHN6_SIZE_S = CHENNAI_NOW_S[2]                                           # "15,500 m² · LARGEST SITE NOKIA OWNS"
CHN6_SRC_S = "NOKIA 20-F 2025 · BY FLOOR AREA"
CHN6_GEN_S = "GENERIC DRAWING"
assert _in_doc("Chennai: Base Stations, Radio Controllers and") and FY25["chennai_m2"] == 15_500
# ---------------------------------------------------------------- VI, 6E: twice; what to take from it (lines 87-94)
TWICE_HEAD_S = "THE SELL-OFFS"                                           # 2F's head (its tally stick gets the second notch)
TWICE_1_S = ("1ST", "1989-1996", "9 BUSINESSES")                         # 2B
TWICE_2_S = ("2ND", f"{_d(DEAL['announced']).year}-{_d(DEAL['closed']).year}", "THE PHONES")   # 5B / 5C
assert TWICE_1_S[1] == SOLD_YEARS_S.split()[-1] and len(DIVESTED_1989_1996) == 9 and TWICE_2_S[1] == "2013-2014"
LESSON_HEAD_S = "WHAT TO TAKE FROM IT"                                   # (never "take from this": line 88)
LESSONS6 = (("1", "STRONG NUMBERS CAN MASK CHANGE", "CHAPTER III: €7.58B PROFIT IN 2007"),
            ("2", "PLATFORMS OUTLAST DEVICES", "CHAPTER IV: SYMBIAN 52% TO 38%"),
            ("3", "FEAR KEEPS BAD NEWS DOWN", "CHAPTER IV: THE STUDY'S FINDING"),
            ("4", "A FIRM IS MORE THAN ITS HIT", "CHAPTER VI: NETWORKS, PATENTS, BELL LABS"),
            ("5", "A BIG SHARE IS NO SHIELD", "FOR INVESTORS · SEE CHAPTERS III-IV"))
# (each re-worded so no plank repeats 3 spoken words of lines 89-93; the planks of stage 1's LESSONS did)
assert PROFIT_S.startswith("€7.58") and SYMBIAN_S == ("52%", "38%")
INVEST_S = "FOR INVESTORS"
LESSON_NOTE_S = NOT_ADVICE                                               # FOR EDUCATION ONLY · NOT FINANCIAL ADVICE
PRICE6_HEAD_S = PRICE_HEAD_S                                             # "SHARE PRICE · HELSINKI" (4F's bars, small)
FOUR6_S = (FOUR_S, "PHONES · Q4 2007")                                   # "4 IN 10" (1A's row)
# ---------------------------------------------------------------- VI, 6F: the limits (lines 95-98)
HIND_HEAD_S = LIMITS[0]                                                  # "HINDSIGHT" (lit on "hindsight")
HIND_SUB_S = LIMITS[2]                                                   # "MANY CHOICES LOOKED REASONABLE THEN"
SURV_HEAD_S = LIMITS[1]                                                  # "SURVIVORSHIP BIAS" (lit on "survivorship")
SURV_ONE_S, SURV_MANY_S, SURV_ILL_S = "ONE STORY TOLD", "MANY NEVER TOLD", "ILLUSTRATION"
PAST6_S = ("PAST RESULTS · NO PREDICTION", "NOT A RECOMMENDATION")
PRICE6_SPAN_S = PRICE_HI_S.split(" · ")[1] + " → " + PRICE_LO_S.split(" · ")[1]   # "Q4 2007 HIGH → Q3 2012 LOW"
assert PRICE6_SPAN_S == "Q4 2007 HIGH → Q3 2012 LOW"       # F.PAST_RESULTS re-worded (line 98 says its words)
assert Q_HINDSIGHT.startswith("At that time,") and Q_HINDSIGHT.endswith("years behind.")
# ---------------------------------------------------------------- the U6 payoff (stage 1's, kept) and the finale
END_PROFIT_S = "2007 PROFIT · " + eur_bs(DS[2007]["op"])                 # "2007 PROFIT · €7.58B" (line 99 has no year: these do)
END_PRICE_S = "2013 PRICE · " + eur_bs(DEAL["total"])                    # "2013 PRICE · €5.44B"
assert END_PROFIT_S.endswith("€7.58B") and END_PRICE_S.endswith("€5.44B") and LOGS_PROFIT > LOGS_PRICE
CLOSE_ROWS = (NOT_ADVICE, NOT_AFFILIATED)                                # F.DISCLAIMER on two rows (not words of line 100)
assert " · ".join(CLOSE_ROWS) == DISCLAIMER


# ======================================================================== (later stages: add your blocks ABOVE this line)
if __name__ == "__main__":
    print("L033_nokia facts: every assert passed.")
    print(f"hook: 2007 phone profit {PROFIT_S} = {LOGS_PROFIT:.2f} logs vs 2013 price {PRICE_S} = {LOGS_PRICE:.1f} logs "
          f"({LOGS_BUSINESS:.1f} + {LOGS_LICENCE:.1f}); {HOOK_MULT_S}; {FOUR_S} {FOUR_NOTE}")
    print(f"II: {SHARE_1997_S} (1997) -> {SHARE_2000_S} (2000); sales {SALES_1997_S} -> {SALES_2000_S}; Finland GDP {FIN_GDP_S}")
    print(f"III: {N1100_S} {GWR_S} {PENNY_S}; {CHENNAI_S}; India {INDIA_SHARE_S}; {UNITS_2007_S} {PER_DAY_2007_S}; {SMART_2007_S}; "
          f"{DS_SALES_2007_S}; market value {MV_2007_S}")
    print(f"IV: {UNITS_2008_S} {PER_SEC_2008_S}; Symbian {SYMBIAN_S}; share 2012 {SHARE_2012_S}; smartphones {SMART_FALL_S}; "
          f"D&S 2012 {DS_LOSS_2012_S}; price {PRICE_FALL_S} {PRICE_PTS_S}")
    print(f"V: {NSN_S}; {STAFF_TO_MS_S}; {CLOSED_S}; {CHENNAI_STOP_S}; Microsoft {MS_CUTS_S} {MS_IMPAIR_S}")
    print(f"VI: {ALU_S}; {BELL_S}; {HMD_S}; {PATENTS_S}; {LICENSEES_S}; FY2025 {FY25_S}; {STAFF_S}; {CHENNAI_NOW_S}")
    for n, c in CHAPTERS.items():
        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))
