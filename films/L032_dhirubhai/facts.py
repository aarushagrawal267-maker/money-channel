"""L032_dhirubhai: every number the film shows or says (stage 1, 28 Dec 2026). READ THIS BEFORE ANY CHAPTER.

"How Dhirubhai Ambani Built Reliance From a Table and a Chair". Long film, 16:9, 6 chapters + a finale, airs Mon 18 Jan
2027, 23:30 IST. A NEW topic (planned as L013_dhirubhai, never made), pillar founder, currency INR (lakh / crore). NO NEW
RESEARCH: every fact, figure, date and quote comes from pipeline/specs/L032_dhirubhai_research.py and
pipeline/specs/L032_dhirubhai_sources.md (built by the researcher on 28 Dec 2026).

Layout of this file:
  1. this docstring: the film's care rules and honesty notes, then the research file's docstring VERBATIM (its sources,
     tag by tag)
  2. THE MODEL BLOCK: lines 181-614 of pipeline/specs/L032_dhirubhai_research.py copied VERBATIM (constants with their
     source comments, SHAREHOLDERS, DEBENTURE_CONVERSIONS, CHAIN, FY26, Q2FY27, JPL_IPO, MCAP, IPO_1000_VALUE, the derived
     values, TRUE_SCALE, every assert, TITLE_IDEA, LATEST, TIME_SENSITIVE, LEFT_OUT, CARE, STORY, PHOTOS). Checked equal
     line by line by stage 1. LATER STAGES NEVER EDIT IT.
  3. THE FILM BLOCK (stage 1): formatters (Indian digit grouping), dated source labels, the unit (ONE SWATCH), every
     on-screen string of chapter 1, the voice's figures for chapters 2-6 (asserted now, so later stages only lay them
     out), CHAPTERS (the J tickets), PAYOFF (the U tickets), DISCLAIMER, LEGEND.
  4. Later stages ADD their own blocks at the END (never inside 2 or 3).
`python3 films/L032_dhirubhai/facts.py` re-runs every assert and prints a summary.

CARE RULES (the research file's CARE section and the stage-1 brief; every stage, every frame)
- THE LICENCE-ERA CRITICISM: ONE plain, attributed sentence, in chapter V only (line 60: Reuters' obituary, July 2002,
  reported "accusations" that his success owed as much to "manipulation of government policy" as to shrewd business
  decisions), then his own reply (line 61: "Controversy is the price to be paid for success.", quoted by Reuters / VOA,
  July 2002). The narrator says "he dismissed the criticism"; never "Reliance denied", "he admitted", "corrupt",
  "bribed" or "manipulated" in the narrator's own voice. Name no rivals, journalists, officials or politicians; list no
  specific allegation; never use VOA's "often corrupt administration" sentence. Never in the title, the thumbnail, the
  hook or the description's first line. No politics beyond the 1991 delicensing fact (line 42).
- THE FAMILY SPLIT: one dated fact only (June 2005: their mother, Kokilaben, announced the settlement; Mukesh kept
  Reliance Industries; Anil took the telecom, power and finance companies: Reliance Infocomm, Reliance Energy,
  Reliance Capital). No "feud", "war", "bitter", no later disputes, no net worths, homes, health or private lives of
  living people. Mukesh Ambani's words only as quoted in Reliance's releases (the "equity cult" line, 30 Oct 2026).
- HIS DEATH: "died on 6 July 2002, aged 69, after a stroke" (line 59) is enough; past tense for him throughout; no
  eulogy, no hospital, no sentimental cue.
- TONE: no hero worship. Reliance's superlatives are quoted AS RELIANCE'S ("Reliance calls ...", "Reliance says ...").
  The narrator never says "the greatest". "India's largest private sector conglomerate" is Reliance's own description
  (line 6 says so); "India's largest company" is never asserted.

HONESTY NOTES (the brief, 28 Dec 2026; keep them in every chapter)
- Quotes only exactly as the Q_ constants give them, attributed with the year and source on screen. Many "Dhirubhai
  quotes" online are unsourced: only the research file's are used. A quote the narrator reads is shown on a printed
  SPEECH PAGE (items.SpeechPage, a RECREATION quoting only the published words, listed in photos.json recreations),
  never typed as a caption as well (show a phrase one way).
- THE RETURN YEAR is "1957 or 1958" (Reliance's pages say 1957; his own "forty two years ago" in Dec 2000, Reliance's
  2000-01 bio, VOA and DA-IICT say 1958): the voice says "the late 1950s" (line 1) or no year; the screen shows
  RETURN_S ("1957 OR 1958 · ACCOUNTS DIFFER"); never one year as fact.
- NO ₹15,000 starting capital, NO office size (350 / 500 sq ft), NO Masjid Bunder, NO single AGM crowd number
  (LEFT_OUT explains each). The open-ground meetings: numberless in the voice; on screen only both accounts, attributed.
- ALL ₹ ARE NOMINAL (no inflation adjustment anywhere): never imply real growth; NOMINAL ("NOT ADJUSTED FOR INFLATION ·
  RUPEES OF EACH YEAR") is shown wherever a multiple is shown (1B's 16,800 swatches; VI's 1.8 lakh times).
- The ₹1,000-in-1977 result is RELIANCE'S OWN CALCULATION (31 Mar 2025, incl. Jio Financial Services shares): attribute
  it, with the date, and show PAST_RESULTS with it. Reliance's "IRR 25.74%" is NOT used.
- Jamnagar superlatives are Reliance's: "Reliance calls it the largest single-site refinery in the world".
- The Jio Platforms IPO: the voice says "about thirty thousand crore rupees"; the screen may show JPL_GROSS_S (₹30,188
  CRORE, Reliance / 30 Oct 2026) with its source and date (some outlets: ₹30,213 crore before the employee discount).
- Market value: the dated figure ₹18.25 lakh crore (2 Dec 2026, Business Today) with "AS OF" on screen.
- US$ only where the research gives a conversion with its rate and date: Reliance's own ($124.0 billion for FY26, its
  rate ≈ ₹94.8/$), or ₹93.01/$ (24 Dec 2026, PTI) for others. 1977 figures stay in ₹ (no 1977 rate was sourced).
- NO INVESTMENT ADVICE, NO ENDORSEMENTS: Reliance, Vimal, Jio, Jio Platforms, Jio Financial Services, Reliance Fresh,
  Campa, Shell named in plain type only; no company logo drawn as artwork (credited real photos showing signage are
  fine). The voice says (line 77) that past results don't predict future returns and nothing here is a recommendation;
  on screen PAST_RESULTS and DISCLAIMER ("FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT AFFILIATED WITH RELIANCE
  INDUSTRIES").

THE RESEARCH FILE'S DOCSTRING, VERBATIM:
Research for long film L032_dhirubhai (7-9 min, airs Mon 18 Jan 2027, 23:30 IST). Fact base only: no script.

Planned as L013_dhirubhai ("How Dhirubhai Ambani built Reliance", pillar founder, never written). The script and film
agents must use these figures and must not go beyond them. Researched 2026-12-28 (UTC), which is also the 94th
anniversary of his birth (28 Dec 1932).

Related films (this long film must go deeper, not repeat them): Short 084_dhirubhai (from 038's base: Aden at 17,
Mumbai, the 1977 IPO, the Reuters line and his reply), Short 139_jio_100m_170_days (Jio's launch, 2016-17) and the
planned Short campa_cola_comeback (24 Jan 2027). Jio and Campa appear here only as "what came after", in one line each.

Units: 1 lakh = 1e5, 1 crore = 1e7, 1 lakh crore = 1e12 (= ₹1 trillion). ₹ are NOMINAL rupees of their year: no
inflation adjustment is made anywhere (none was sourced). "Rs." in quotes is kept as written.
READ    = the page / PDF was opened today and the figure read there. Reliance PDFs were downloaded and read in full
          (scanned speeches were read page by page as images).
SECOND  = seen only second-hand: a search-result snippet, a summary by a page-reading tool, a news report quoting
          the source, or a data aggregator.
DERIVED = computed here from READ figures (arithmetic below, asserted).
business-standard.com, deccanherald.com, magzter.com, the Jio Institute archive (503) and openverse (429) refused
automated fetches today, so their figures are SECOND.

Sources (tag, date, what was taken):
  [RIL-HIST] Reliance Industries, "Our History", ril.com/about/our-history (read 28 Dec 2026). READ. "1957 Dhirubhai
          Ambani returns to India and starts a yarn trading business in Mumbai. He dreams of establishing India's
          largest company."; "In 1977, Reliance Textile Industries' IPO creates history by ushering the equity cult in
          India. The issue is oversubscribed seven times"; "1980-82 Reliance sets up its first petrochemicals and
          polyester filament yarn plant in Patalganga in record time."; "1991 Reliance commissions the Hazira plant,
          laying the foundation to become one of the world's largest integrated producers of polyester."; "2000
          Reliance commissions the world's largest grassroots refinery in a record time of 36 months: The Jamnagar
          petrochemicals and integrated refinery complex."; 2002 KG-D6 gas discovery; 2002 entry into InfoComm; 2004
          Fortune Global 500; 2006 retail; 2016 Jio; "2020 Reliance becomes the first Indian company to cross US$ 200
          billion in market capitalisation."
  [RIL-FOUNDER] ril.com/about/founder-chairman (read 28 Dec 2026). READ. "Dhirubhai Ambani (28 December 1932 - 6 July
          2002)"; "probably the first Indian businessman to recognise the strategic significance of investors";
          corporate philosophy "Think Big. Think Differently. Think Fast. Think Ahead. Aim for the Best." (undated);
          Padma Vibhushan 2016 (posthumous); list of his shareholder-meeting speeches 1997-2002 (PDFs below).
  [RIL-BIO] Biographical note printed with his speeches on ril.com (civic address, Dec 2000; ET award, Aug 2001). READ.
          "born in Chorwad, a village in Saurashtra, Gujarat"; "When he was 17, he went to Aden (now part of Yemen) and
          worked for A. Besse & Co. Ltd., the sole selling distributor of Shell products. He returned to Mumbai in 1958
          and started his first company, Reliance Commercial Corporation, a commodity trading and export house. In
          1966, as a first step in Reliance's highly successful strategy of backward integration, he started the
          textile mill in Naroda, Ahmedabad. In 1975, a technical team from the World Bank certified that the RIL
          textile plant was "excellent by developed country standards." In 1977, the company went public."; married to
          Kokilaben; sons Mukesh (then Vice-Chairman & MD) and Anil (then MD), daughters Dipti Salgaocar, Nina Kothari.
  [DHA-CIVIC] Dhirubhai H. Ambani, acceptance speech, Civic Address and Civic Reception, Brihanmumbai Mahanagarpalika,
          16 Dec 2000 (ril.com PDF, scanned; read as images). READ. "But I was re-born in Mumbai. Like lakhs of people
          who come to this city every year, I came here forty two years ago. I began a new life modestly from
          Bhuleshwar in Jaihind Estate."; "I started my business career in Mumbai with a table and a chair. At
          Rs.150/- per month. My address was care of a telephone number."; "my exciting days in the commodity market at
          Bhat Bazar"; "my years in the yarn market at Tamba Kantha. There I learnt about the textile trade."; "When I
          needed money for setting up an industry, I went to Bombay Stock Exchange. Here I learnt the process of
          generating wealth and creating assets."; "Here, I developed the basic philosophy of my life. To win people's
          trust and to share wealth. The large Reliance family today consists of lakhs of shareholders. But, the
          process began in a small way."
  [DHA-WHARTON] Acceptance speech, Wharton School Dean's Medal, June 1998 (ril.com PDF, scanned; month from [RIL-BIO]).
          READ. "It has created wealth for over 5 million Indian families. I call this the Reliance process."; "Our
          dreams have to be bigger. Our ambitions higher. Our commitment deeper. And our efforts greater. This is my
          dream for Reliance. In fact, it is my dream for India."; "But if one Dhirubhai can do so much, just think what
          a thousand Dhirubhais, can do for this country."; "Here is the son of a school teacher from a remote Indian
          village receiving this Medal."; Jamnagar site: "over eighty thousand members of this family are battling"
          cyclone damage.
  [DHA-ET01] Acceptance speech, The Economic Times Award for Corporate Excellence (Lifetime Achievement), citation
          dated 10 Aug 2001 (ril.com PDF). READ. "I accept the award as the son of a village school teacher from
          Gujarat."; "For those who dare to dream, there is a whole world to win."; "I have trusted people and they have
          put their trust in me."
  [DHA-AGM99] Chairman's Statement, 25th AGM, 24 Jun 1999 (ril.com PDF, scanned). READ. "Phase-wise commissioning of
          Reliance Petroleum's (RPL) 27 million tonne grassroots refinery is currently under way."; "Commissioning of
          the refinery marks the completion of Reliance's presence across the entire vertical integration chain - from
          oil & gas to textiles. The Reliance group's sole major feedstock will be crude oil."; "about 18,000 skilled"
          people; "In the past 20 years, Reliance has built and acquired 6 lakh tones of polyester capacity."
  [DHA-AGM00] Chairman's Statement, 26th AGM, 13 Jun 2000. READ. "We have completed our Rs. 25,000 crore (US $ 6
          billion) integrated Jamnagar complex, well within our budgeted costs, and in a record period of less than 36
          months."; "the world's largest grassroot refinery project, with capacity of 27 million tonnes per annum, and
          accounting for over 25% of the country's total refining capacity"; Jamnagar made RIL "self-sufficient in its
          major feedstocks, namely, naphtha and paraxylene"; "I attribute this success to the continued support of our
          22 lakh strong family of Reliance shareholders."; group wealth "shared with more than 50 lakh retail and
          institutional investors"; RIL sales FY2000 Rs 20,301 crore; "nearly 3% of India's GDP".
  [DHA-AGM01] Chairman's Statement, 27th AGM, 15 Jun 2001. READ. "One out of every four investors in the Indian equity
          markets is a Reliance shareholder."; the reform decade "characterised by: the delicensing of industry,
          leading to the entry of new players"; Jamnagar "in a record time frame of 3 years"; Hazira "more than 100
          different plants"; textiles restructuring around "the Vimal brand".
  [DHA-EGM02] Chairman's Statement, Equity Shareholders Meeting (RPL merger), 8 Apr 2002, his last. READ. "In my youth,
          I had left India, to work as a sales attendant at the retail outlet of a multinational energy company in
          Aden."; "It was in the year 1977 that we made our first public offering, raising a small Rs. 2.82 crores, from
          58,000 investors."; "Sales have grown by over 400 times from Rs. 67 crores to Rs. 28,008 crores"; net profit
          Rs 3 crore -> Rs 2,646 crore; net worth Rs 10 crore -> Rs 14,765 crore; total assets Rs 33 crore -> Rs 29,875
          crore; market cap "nearly Rs. 32,000 crores ... more than 3,000 times its market capitalisation of Rs. 10
          crores in 1977"; merged company: "Over 35 lakh shareholders".
  [RIL-EXPO] ril.com/news-media/events/dubai-expo (Reliance's Expo videos, described in text; read 28 Dec 2026). READ.
          "His journey began in a 500 sq. ft. office Yarn Trading & Export House, 1957."; "1966-1967 - Set up textile
          unit in Naroda, started the legendary textile brand "Only Vimal""; IPO "oversubscribed 7 times"; "An
          investment of ₹1,000 in RIL IPO in 1977 is worth ₹56,88,750 ($66,472*) today, (including Jio Financial
          Services), and IRR of 25.74%. *1$=₹85.5814 (RBI Reference Rate for March 31, 2025)"; "From a turnover of ₹70
          crores ($80 million*) to ₹1,071,174 crores ($125.3 billion*) in FY2024-25, 15,201 times growth in 48 years.";
          market cap "As of March 31, 2024 ... ₹20,14,011 crores ($241.4 billion*)" and "As of March 31, 2025 ...
          ₹17,25,378 crores ($201.9 billion*)"; Hazira "Commissioned in 1991"; "Between 1996 - 97, completed the $2.5
          billion Hazira Complex, becoming the world's largest producer of polyester."
  [RIL-TEXT] ril.com textiles page (read 28 Dec 2026). READ. "From its plant at Naroda, Reliance spearheaded the
          manufacturing and marketing of the most iconic brand in the history of textiles in India: 'Vimal'."; Vimal
          "is also the first major retail chain in the country" (Reliance's own claim).
  [RIL-PETCHEM] ril.com petrochemicals page. READ. "Our journey ... began with textiles."; "And so, we launched the
          legendary clothing and apparel brand "Only Vimal"."; "Then from textiles, we kickstarted our backward
          integration journey by expanding to petrochemicals and then to refining and marketing."
  [RIL-REFINE] ril.com refining & marketing page. READ. "Our Jamnagar refinery is the largest and most complex
          single-site refinery in the world with 1.4 million barrels per day (MMBPD) crude processing capacity and a
          complexity index of 21.1"; "The Jamnagar refinery complex was commissioned in a record 30 months" (conflicts
          with "36 months" in [RIL-HIST] and [DHA-AGM00]).
  [RIL-POLY] ril.com polyesters page. READ. polyester fibre and yarn "capacity of 2.5 million tonnes per annum".
  [RIL-CAP] Reliance, "Build-up of Equity Share Capital" (ril.com PDF; shares to 16 Apr 2026). READ. Every allotment
          since 1975, including debenture-series conversions 1980-1988; bonus issues 1980-81 3:5, 1983-84 6:10,
          1997-98 1:1, 2009-10 1:1, 2017-18 1:1, 2024-25 1:1; 44,21,289 holders on 31 Mar 2026 ("After PAN
          consolidation"); 13,53,25,38,722 shares on 16 Apr 2026.
  [RIL-SHP] Shareholding pattern filings, 31 Mar 2026 and 30 Sep 2026 (ril.com PDFs). READ. Total shareholders
          44,21,289 (31 Mar 2026) and 50,72,457 (30 Sep 2026); shares 1353,25,38,722 (30 Sep 2026); promoter group 50.44%.
  [RIL-FY26] RIL media release, results for FY2025-26, 24 Apr 2026. READ. Gross revenue ₹1,175,919 crore ($124.0
          billion), +9.8%; EBITDA ₹207,911 crore ($21.9 billion); PAT and share of associates ₹95,754 crore ($10.1
          billion); Jio "over 524 million" subscribers; stores 20,160; 387 million registered customers.
  [RIL-Q2FY27] RIL media release, quarter to 30 Sep 2026, dated 30 Oct 2026. READ. Gross revenue ₹362,268 crore ($37.8
          billion), +27.8%; EBITDA ₹62,409 crore ($6.5 billion), +23.9%; PAT ₹29,550 crore ($3.1 billion), +33.8%;
          Jio "over 542 million"; stores 19,947; outstanding debt ₹384,952 crore, net debt ₹117,140 crore; Jio
          Platforms listed 28 Oct 2026 (fresh issue of 27,00,00,000 shares at ₹1,119; gross proceeds ₹30,188 crore);
          Mukesh D. Ambani: "With over 22x subscription"; "I am proud to witness the rejuvenation of "the equity cult"
          originally pioneered by our founder-chairman during the 1977 Reliance IPO."
  [RIL-AGM49] Chairman's statement and transcript, 49th AGM, 19 Jun 2026. READ. "When Dhirubhai Ambani took Reliance
          public in 1977, he made an unspoken promise to the Indians."; first Reliance Fresh store "In November 2006"
          in Hyderabad; "It was built by a man who did not inherit a silver spoon - Dhirubhai Ambani."
  [DAIICT] Dhirubhai Ambani Institute of ICT (founded by Reliance), "short biography" PDF, undated. READ, but
          AFFILIATED with Reliance. "In 1949, at the age of 17, he went to Aden"; "returned to India in 1958"; "In 1986,
          the Reliance AGM held in Cross Maidan, Mumbai, was attended by as many as 30,000 stockholders"; Patalganga
          "initially manufactured polyester filament yarn and polyester staple fibre"; Jamnagar "annual capacity of 27
          million tonnes"; "commissioned the Jamnagar facility in 1999"; died "July 6, 2002".
  [REU02] Reuters obituary, "Reliance founder Ambani dies at 69", Mumbai 7 Jul, in Dawn 8 Jul 2002 (dawn.com/news/
          46596). READ via a page-reading tool (verbatim lines requested): died Saturday night at Breach Candy Hospital,
          aged 69, 12 days after a second stroke; "A stroke in 1986 left the barrel-chested, plain-speaking Ambani
          partially paralysed."; "But Reliance's remarkable growth also prompted accusations that Ambani's success owed
          as much to manipulation of government policy as to shrewd business decisions."; "Controversy is the price to
          be paid for success." (NB: 038/084 printed "manipulating government policy"; the exact words are
          "manipulation of government policy".)
  [VOA02] Voice of America, 7 Jul 2002 (voanews.com/a/a-13-a-2002-07-07-8-indian/392504.html). READ. Died at 69 "nearly
          two weeks after he suffered his second stroke"; "He returned to Mumbai in 1958 to set up a tiny trading
          business with about $300."; "Until he came on the scene, industry was funded largely by financial
          insitutions, who lent money only to a tiny clique of elite business families." (sic); "an army of 3.5 million shareholders"; "His critics accused him of manipulating
          India's often corrupt administration to influence government policy in favor of the industries he owned, and
          ruthlessly eliminating competition. In his life, Mr Ambani dismissed the criticism as the "price to be paid
          for success.""
  [REU05] Reuters, "India's Reliance splits", in Al Jazeera, 18 Jun 2005. READ via page-reading tool. Mukesh runs
          Reliance Industries (petrochemicals, oil and gas, refining, textiles) and Indian Petrochemicals Corp; Anil is
          responsible for Reliance Energy, Reliance Capital and Reliance Infocomm. [UPI05] UPI, 18 Jun 2005: Kokilaben
          Ambani: "I have today amicably resolved the issues between my two sons, Mukesh and Anil" (partial quote).
  [BT26] Business Today (Aseem Thapliyal), 2 Dec 2026. READ via page-reading tool. "RIL stock ended 1.53% lower at Rs
          1349. Market cap of the firm fell to Rs 18.25 lakh crore today."; closed at Rs 1163.55 on 30 Oct 2026 and Rs
          1385.20 on 27 Nov 2026; "still down 15% this year".
  [BT26b] Business Today, 22 Oct 2026. READ via page-reading tool. 1977 IPO "raised approximately ₹2.8 crore and
          attracted around 58,000 shareholders" (agrees with [DHA-EGM02]).
  [PTI26] PTI via The Week, 24 Dec 2026: rupee "close at 93.01 against the US dollar". SECOND (snippet); the same story
          was READ for L031. Deccan Herald / FPJ: 93.00 provisional.
  [EQM26] Equitymaster quote page: NSE close ₹1,235.00 on 23 Dec 2026, market cap ~₹16.7 lakh crore. SECOND.
  [VEN26] Ventura Securities, 10 Dec 2026: "Reliance closed 3.29% lower at ₹1,277.75". SECOND (broker note).
  [BS12] Business Standard, 7 Jun 2012: "issued 2.8 million equity shares of Rs 10 each in its first equity sale to the
          public investors in November 1977" (via 038); oversubscribed 7.19 times; ₹1,000 in the IPO "now worth Rs
          7.78 lakh" (2012). SECOND (site refuses fetches). [IT24] India Today, 30 Dec 2024, "The Emperor of
          Equities": "offering 2.8 million equity shares of Rs 10". SECOND (snippet).
  [MCD] Hamish McDonald (Polyester Prince, 1998; Mahabharata in Polyester, 2010), via secondary pages: AGM of 20 May 1985
          at Bombay's Cooperage football ground, about 12,000 shareholders; FT reportedly called it "the world's largest
          company AGM". SECOND. Conflicts with [DAIICT] (1986, Cross Maidan, 30,000).
  [OPEN26] Open magazine, AB Ravi, "When Corporate India Goes to War" (last updated 6 Sep 2026). READ via page-reading
          tool: the Reliance-Bombay Dyeing (Nusli Wadia) feud "peaking between 1985 and 1988"; The Indian Express (owner
          Ramnath Goenka) "ran a series of investigative stories against Reliance". A column, not a finding; no Reliance
          statement quoted. [OUT95] Outlook, "A History of Controversies", 18 Dec 1995: lists allegations, reports no
          inquiry outcome and no Reliance reply. [CARAVAN] The Caravan (via snippet): "In 1986, the Indian Express had
          published a series of articles alleging ..." SECOND. Context only; see CARE.
  [FG500] Business Standard / Deccan Herald, 29-30 Jul 2025: Reliance 88th on the Fortune Global 500 (2025 list), the
          highest-ranked Indian company. SECOND. [HURUN26] Business Today, 24 Jun 2026: Hurun India 500 - Reliance
          India's most valuable company for the fifth year. SECOND.
  [JIO-139] Callback only, films/139_jio_100m_170_days/facts.py (RIL releases READ there on 26 Dec 2026): Jio services
          started 5 Sep 2016; 100 million customers in 170 days (21 Feb 2017).
  [CAMPA] Callback only, pipeline/topics/new_shorts_2027-01.json: Campa gross sales "more than ₹4,700 crore in FY26"
          (Business Today, 25 Apr 2026, from RIL's Q4 FY26 presentation). SECOND here.
  [WIKI] Wikipedia (pointer only, never a source on screen): "350 sq ft" office citing an older ril.com page "The
          Reliance Story"; Jamnagar "commissioned" 14 Jul 1999. [COMMONS] file pages (photo licences, see PHOTOS).
"""

# ===================================================================================================================
# ===================== THE MODEL BLOCK: pipeline/specs/L032_dhirubhai_research.py lines 181-614, VERBATIM ===============
# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================
# ===================================================================================================================
import math

CRORE, LAKH = 1e7, 1e5
LAKH_CRORE = 1e12
B = 1e9

# ================================================================ 1. the start
BORN, BIRTHPLACE = "28 Dec 1932", "Chorwad, Saurashtra, Gujarat"         # [RIL-FOUNDER] [RIL-BIO]
DIED, AGE_AT_DEATH = "6 Jul 2002", 69                                     # [RIL-FOUNDER] [REU02] [VOA02] [DAIICT]
ADEN_AGE = 17                                                             # [RIL-BIO] "When he was 17"; [VOA02]
ADEN_EMPLOYER = "A. Besse & Co. Ltd., the sole selling distributor of Shell products"     # [RIL-BIO]
ADEN_YEAR_DAIICT = 1949            # [DAIICT] "In 1949, at the age of 17" - he turned 17 only on 28 Dec 1949: say "at 17"
Q_ADEN = ("In my youth, I had left India, to work as a sales attendant at the retail outlet of a multinational energy "
          "company in Aden.")                                             # [DHA-EGM02] 8 Apr 2002 (his own words)
Q_DREAM_ENERGY = ("At that time, far away from my native shores in Gujarat, I had a dream of coming back to my country, "
                  "and creating India's own global energy giant.")        # [DHA-EGM02]
# The return: THE ACCOUNTS CONFLICT - even inside Reliance's own material. Show "1957 or 1958", or no year.
RETURN_YEAR = {1957: "[RIL-HIST] [RIL-EXPO] (Reliance's current pages)",
               1958: "[RIL-BIO] (Reliance-printed bio, 2000-01); [DHA-CIVIC] 'forty two years ago' on 16 Dec 2000; "
                     "[VOA02]; [DAIICT]"}
CIVIC_SPEECH_YEAR, CIVIC_YEARS_AGO = 2000, 42                             # [DHA-CIVIC]
FIRST_COMPANY = "Reliance Commercial Corporation"                         # [RIL-BIO] "a commodity trading and export house"
TRADED = ("yarn", "spices")     # yarn: [RIL-HIST] [DHA-CIVIC]; spices: [DAIICT] + 038/084 (VOA/Reuters/Britannica)
RENT_PER_MONTH = 150                                                      # [DHA-CIVIC] "At Rs.150/- per month"
Q_TABLE_CHAIR = ("I started my business career in Mumbai with a table and a chair. At Rs.150/- per month. My address was "
                 "care of a telephone number.")                           # [DHA-CIVIC] 16 Dec 2000
Q_REBORN = "But I was re-born in Mumbai."                                 # [DHA-CIVIC]
Q_BHAT_BAZAR = ("I can never forget my exciting days in the commodity market at Bhat Bazar. It sharpened my business "
                "instincts. I cannot forget my years in the yarn market at Tamba Kantha. There I learnt about the "
                "textile trade.")                                         # [DHA-CIVIC]
OFFICE_SQFT = {"Reliance today": (500, "[RIL-EXPO] '500 sq. ft. office'"),
               "often told": (350, "[WIKI] citing an older ril.com page - SECOND")}   # conflict: show no size
START_CAPITAL_FOLKLORE = 15_000      # "₹15,000" - in no Reliance page or reputable outlet found: DROP (see LEFT_OUT)
START_CAPITAL_VOA_USD = 300          # [VOA02] "about $300" - a different figure again: DROP

# ================================================================ 2. trader -> maker
NARODA_YEAR = 1966                   # [RIL-BIO] [DAIICT]; [RIL-EXPO] "1966-1967"
NARODA_PLACE = "Naroda, Ahmedabad (Gujarat)"
WORLD_BANK_YEAR = 1975
Q_WORLD_BANK = "excellent by developed country standards."                # [RIL-BIO] (DAIICT adds "even": use RIL's)
VIMAL = "Vimal / 'Only Vimal'"       # [RIL-TEXT] [RIL-PETCHEM] [RIL-EXPO]; Vimal named "first major retail chain in the
                                     # country" by Reliance [RIL-TEXT]: attribute it ("Reliance calls it ...") or skip
Q_BSE = ("When I needed money for setting up an industry, I went to Bombay Stock Exchange. Here I learnt the process of "
         "generating wealth and creating assets.")                        # [DHA-CIVIC]

# ================================================================ 3. the equity cult
IPO_YEAR, IPO_MONTH = 1977, "November"          # month: [BS12] SECOND (084 showed "NOV 1977")
IPO_RAISED = 2.82 * CRORE                       # [DHA-EGM02] "a small Rs. 2.82 crores"; [IT24]/[BT26b] round to ₹2.8 crore
IPO_INVESTORS = 58_000                          # [DHA-EGM02] "from 58,000 investors"; [BT26b] "around 58,000"
IPO_SHARES, FACE_VALUE = 2.8e6, 10              # [BS12] [IT24] SECOND: "2.8 million equity shares of Rs 10"
OVERSUBSCRIBED = 7                              # [RIL-HIST] [RIL-EXPO] "seven times" ([BS12] 7.19, SECOND)
MCAP_1977 = 10 * CRORE                          # [DHA-EGM02] "market capitalisation of Rs. 10 crores in 1977"
AT_1977 = dict(sales_dha=67 * CRORE, sales_ril=70 * CRORE, net_profit=3 * CRORE, net_worth=10 * CRORE,
               total_assets=33 * CRORE)        # [DHA-EGM02] (sales "Rs. 67 crores"); [RIL-EXPO] ("₹70 crores")
Q_IPO = ("It was in the year 1977 that we made our first public offering, raising a small Rs. 2.82 crores, from 58,000 "
         "investors.")                          # [DHA-EGM02] 8 Apr 2002
Q_TRUST = ("Here, I developed the basic philosophy of my life. To win people's trust and to share wealth.")   # [DHA-CIVIC]
Q_ONE_IN_FOUR = "One out of every four investors in the Indian equity markets is a Reliance shareholder."    # [DHA-AGM01]
Q_EQUITY_CULT_RIL = "ushering the equity cult in India"                   # [RIL-HIST] (Reliance's phrase)

# Shareholders (Reliance Industries itself unless noted)
SHAREHOLDERS = {
    "1977":        (58_000,    "[DHA-EGM02] investors in the 1977 issue"),
    "Jun 2000":    (22_00_000, "[DHA-AGM00] '22 lakh strong family of Reliance shareholders'"),
    "Apr 2002":    (35_00_000, "[DHA-EGM02] 'Over 35 lakh' for RIL after the RPL merger; [VOA02] '3.5 million'"),
    "31 Mar 2026": (44_21_289, "[RIL-SHP] [RIL-CAP] unique holders after PAN consolidation"),
    "30 Sep 2026": (50_72_457, "[RIL-SHP] latest filing"),
}
GROUP_INVESTORS_2000 = 50 * LAKH     # [DHA-AGM00] whole group, retail + institutional, "in India and abroad" (not RIL alone)
WHARTON_FAMILIES_1998 = 5e6          # [DHA-WHARTON] "over 5 million Indian families" (his claim, group-wide)
# The open-air AGMs: accounts conflict on year, ground and crowd. No number on screen unless attributed.
AGM_ACCOUNTS = {"20 May 1985, Cooperage football ground": (12_000, "[MCD] SECOND (FT: 'world's largest company AGM')"),
                "1986, Cross Maidan": (30_000, "[DAIICT] affiliated with Reliance")}

# Convertible debentures, in Reliance's own share ledger [RIL-CAP]: shares allotted on conversion, 1980-1988
DEBENTURE_CONVERSIONS = {          # (date, shares)
    "Series I (Dec 1980)": 8_40_575, "Series II (Dec 1981)": 8_42_529, "Series I ph. II (Dec 1981)": 27_168,
    "Series III (Aug 1982)": 19_20_000, "Series IV (Sep 1983)": 64_00_000, "Series I (Oct 1984)": 97_66_783,
    "Series II (Dec 1984)": 2_16_571, "Series E (Apr 1985)": 53_33_333, "Series III (Jul 1985)": 52_835,
    "Series IV (Dec 1985)": 42_871, "Series G (Aug 1987)": 6_60_30_100, "Series G (Feb 1988)": 29_35_380,
}
SHARES_MAY_1977 = 59_50_000 + 1_100   # [RIL-CAP] Reliance Textile Industries holders (9 May 1977) + subscribers (1975)
BONUS_ISSUES = [("1980-81", 3, 5), ("1983-84", 6, 10), ("1997-98", 1, 1), ("2009-10", 1, 1), ("2017-18", 1, 1),
                ("2024-25", 1, 1)]   # [RIL-CAP] ratio = new shares : held shares

# ================================================================ 4. backward integration (the engine)
CHAIN = [   # (year shown, place, what it made / did, source)
    ("1957/58", "Mumbai", "trades yarn (and spices): Reliance Commercial Corporation", "[RIL-HIST] [RIL-BIO]"),
    ("1966", "Naroda, Ahmedabad", "textile mill: makes fabric - the Vimal brand", "[RIL-BIO] [RIL-TEXT]"),
    ("1982", "Patalganga, Maharashtra", "makes polyester filament yarn (first petrochemicals plant)", "[RIL-HIST] '1980-82'"),
    ("1991", "Hazira, Gujarat", "makes petrochemicals: the next link back", "[RIL-HIST] [RIL-EXPO] [DAIICT]"),
    ("1999-2000", "Jamnagar, Gujarat", "refines crude oil: 27 million tonnes a year", "[DHA-AGM99] [DHA-AGM00] [RIL-HIST]"),
]
Q_CHAIN_PAYOFF = ("Commissioning of the refinery marks the completion of Reliance's presence across the entire vertical "
                  "integration chain - from oil & gas to textiles. The Reliance group's sole major feedstock will be "
                  "crude oil.")                                           # [DHA-AGM99] 24 Jun 1999 (THE payoff line)
PATALGANGA_PFY_TPA = 10_000          # SECOND (1980 licence record / Reliance Polyester page via snippets): not on screen
HAZIRA_COMPLEX_USD = 2.5 * B         # [RIL-EXPO] "$2.5 billion Hazira Complex" completed 1996-97
JAMNAGAR_2000 = dict(capacity_mtpa=27, cost=25_000 * CRORE, cost_usd=6 * B, months="less than 36",
                     share_of_india=0.25)  # [DHA-AGM00] ("over 25%" of India's refining capacity)
Q_JAMNAGAR = ("We have completed our Rs. 25,000 crore (US $ 6 billion) integrated Jamnagar complex, well within our "
              "budgeted costs, and in a record period of less than 36 months.")      # [DHA-AGM00] 13 Jun 2000
JAMNAGAR_BUILD_MONTHS = {"[DHA-AGM00] [RIL-HIST]": 36, "[RIL-REFINE]": 30}  # conflict: say "in under three years"
JAMNAGAR_TODAY = dict(mbpd=1.4, complexity=21.1)  # [RIL-REFINE] "largest and most complex single-site refinery"
POLYESTER_TPA_TODAY = 2.5e6                       # [RIL-POLY]
BPD_PER_MTPA_ROUGH = 20_000          # ASSUMPTION (industry rule of thumb, NOT sourced): only to sanity-check a picture
Q_DELICENSING = "the delicensing of industry, leading to the entry of new players"     # [DHA-AGM01] on 1991-2001

# ================================================================ 5. controversy, death, the split (see CARE)
Q_REUTERS_2002 = ("But Reliance's remarkable growth also prompted accusations that Ambani's success owed as much to "
                  "manipulation of government policy as to shrewd business decisions.")    # [REU02] 8 Jul 2002
Q_CONTROVERSY = "Controversy is the price to be paid for success."        # his words, quoted by [REU02]
Q_VOA_FUNDING = ("Until he came on the scene, industry was funded largely by financial insitutions, who lent money "
                 "only to a tiny clique of elite business families.")     # [VOA02] sic "insitutions" (VOA's framing)
Q_VOA_DISMISSED = 'In his life, Mr Ambani dismissed the criticism as the "price to be paid for success."'  # [VOA02]
STROKE_YEAR = 1986                   # [REU02] "left ... partially paralysed"
SPLIT = dict(date="18 Jun 2005", announced_by="their mother, Kokilaben Ambani",
             mukesh=["Reliance Industries", "Indian Petrochemicals Corp (IPCL)"],
             anil=["Reliance Infocomm", "Reliance Energy", "Reliance Capital"])     # [REU05] [UPI05]
Q_KOKILABEN = "I have today amicably resolved the issues between my two sons, Mukesh and Anil"        # [UPI05] (partial)

# ================================================================ 6. Reliance today (the payoff)
FY26 = dict(released="24 Apr 2026", gross_revenue=1_175_919 * CRORE, gross_revenue_usd=124.0 * B,
            ebitda=207_911 * CRORE, ebitda_usd=21.9 * B, pat=95_754 * CRORE, pat_usd=10.1 * B,
            jio_subs_m=524, stores=20_160, retail_customers_m=387)           # [RIL-FY26] (PAT incl. associates & JVs)
FY25_GROSS_REVENUE = 1_071_174 * CRORE                                    # [RIL-FY26] [RIL-EXPO]
RIL_EXPO_MULT_FY25 = 15_201                                               # [RIL-EXPO] "15,201 times growth in 48 years"
Q2FY27 = dict(released="30 Oct 2026", quarter_end="30 Sep 2026", gross_revenue=362_268 * CRORE,
              gross_revenue_usd=37.8 * B, growth=0.278, ebitda=62_409 * CRORE, ebitda_usd=6.5 * B,
              pat=29_550 * CRORE, pat_usd=3.1 * B, pat_growth=0.338, jio_subs_m=542, stores=19_947,
              debt=384_952 * CRORE, net_debt=117_140 * CRORE, cash=267_812 * CRORE)   # [RIL-Q2FY27]
JPL_IPO = dict(listed="28 Oct 2026", shares=27_00_00_000, price=1_119, gross=30_188 * CRORE, subscription="over 22x")
Q_MUKESH_2026 = ("I am proud to witness the rejuvenation of \u201cthe equity cult\u201d originally pioneered by our "
                 "founder-chairman during the 1977 Reliance IPO.")         # [RIL-Q2FY27] 30 Oct 2026
SHARES_SEP2026 = 1353_25_38_722                                           # [RIL-SHP]
MCAP = {   # (₹, source)
    "31 Mar 2024": (20_14_011 * CRORE, "[RIL-EXPO] ($241.4B)"),
    "31 Mar 2025": (17_25_378 * CRORE, "[RIL-EXPO] ($201.9B)"),
    "2 Dec 2026":  (18.25 * LAKH_CRORE, "[BT26] close Rs 1,349 - the latest reputable dated figure"),
    "23 Dec 2026": (16.7 * LAKH_CRORE, "[EQM26] SECOND (close ₹1,235)"),
}
PRICE = {"30 Oct 2026": 1_163.55, "27 Nov 2026": 1_385.20, "2 Dec 2026": 1_349.0,     # [BT26]
         "10 Dec 2026": 1_277.75, "23 Dec 2026": 1_235.0}                            # [VEN26] [EQM26] SECOND
YTD_2026_AT_2DEC = -0.15                                                  # [BT26] "still down 15% this year"
IPO_1000_VALUE = dict(value=56_88_750, usd=66_472, rate=85.5814, as_of="31 Mar 2025", irr=0.2574,
                      incl="Jio Financial Services shares")               # [RIL-EXPO] Reliance's own calculation
IPO_1000_OLDER = {"2012": (7_78_000, "[BS12] SECOND"), "2017": (16_50_000, "AGM, via news reports, SECOND")}
USD_INR = (93.01, "24 Dec 2026", "[PTI26]")                               # same rate as L031
JIO_LAUNCH = "5 Sep 2016"                                                 # [JIO-139] [RIL-HIST] "2016"
FIRST_RETAIL_STORE = "Nov 2006, Hyderabad (Reliance Fresh)"               # [RIL-AGM49]
CAMPA_FY26_GROSS = 4_700 * CRORE                                          # [CAMPA] SECOND, "more than"

# ================================================================ derived values (computed, then asserted)
ipo_shares_from_raise = IPO_RAISED / FACE_VALUE                           # 28.2 lakh shares at ₹10 (par)
ipo_avg_per_investor = IPO_RAISED / IPO_INVESTORS                         # ≈ ₹486 each, on average
ipo_bids = IPO_RAISED * OVERSUBSCRIBED                                    # ≈ ₹19.7 crore of demand (show "≈7x")
ipo_age = IPO_YEAR - 1932 - 1                                             # Nov 1977, before his 28 Dec birthday = 44
mcap_mult = MCAP["2 Dec 2026"][0] / MCAP_1977                             # ₹10 crore -> ₹18.25 lakh crore
mcap_usd_latest = MCAP["2 Dec 2026"][0] / USD_INR[0]                      # ≈ $196 billion
mcap_check_bt = PRICE["2 Dec 2026"] * SHARES_SEP2026                      # price x shares vs BT's ₹18.25 lakh crore
mcap_check_eqm = PRICE["23 Dec 2026"] * SHARES_SEP2026
rev_mult_ril = FY26["gross_revenue"] / AT_1977["sales_ril"]               # ₹70 crore base (Reliance today)
rev_mult_dha = FY26["gross_revenue"] / AT_1977["sales_dha"]               # ₹67 crore base (Dhirubhai, 2002)
ril_expo_base = FY25_GROSS_REVENUE / RIL_EXPO_MULT_FY25                   # implied exact base ≈ ₹70.47 crore
rev_mult_exact = FY26["gross_revenue"] / ril_expo_base
shareholder_mult = SHAREHOLDERS["30 Sep 2026"][0] / IPO_INVESTORS         # 58,000 -> 50,72,457
jpl_vs_1977 = JPL_IPO["gross"] / IPO_RAISED                               # ₹2.82 crore (1977) vs ₹30,188 crore (2026)
jpl_gross_check = JPL_IPO["shares"] * JPL_IPO["price"]                    # before the employee discount
ipo_share_value_2025 = IPO_1000_VALUE["value"] / 100                      # one ₹10 share -> ₹56,887.50 (Reliance, 2025)
ipo_share_mult = ipo_share_value_2025 / FACE_VALUE
rate_fy26 = FY26["gross_revenue"] / FY26["gross_revenue_usd"]             # RIL's own conversion ≈ ₹94.8/$
rate_q2 = Q2FY27["gross_revenue"] / Q2FY27["gross_revenue_usd"]           # ≈ ₹95.8/$
bonus_factor = math.prod((held + new) / held for _, new, held in BONUS_ISSUES)   # 1.6 x 1.6 x 2^4 = 40.96
# consistency check of Reliance's ₹1,000 -> ₹56,88,750: 100 IPO shares -> 4,096 after bonuses, at the 31 Mar 2025 price
price_31mar2025 = MCAP["31 Mar 2025"][0] / (1353_24_72_634 - 99_736)      # shares before the Apr 2025 ESOS allotment
ril_part_2025 = 100 * bonus_factor * price_31mar2025                      # ≈ ₹52.2 lakh; the rest = JFS shares (not sourced)
years_ipo_to_2025 = (2025 + 3 / 12) - (1977 + 10.5 / 12)                  # mid-Nov 1977 -> 31 Mar 2025 ≈ 47.4 years
cagr_ipo_simple = (IPO_1000_VALUE["value"] / 1_000) ** (1 / years_ipo_to_2025) - 1   # ≈ 20%: NOT Reliance's 25.74% IRR
deb_shares = sum(DEBENTURE_CONVERSIONS.values())                          # shares created by conversions 1980-1988
deb_vs_1977 = deb_shares / SHARES_MAY_1977
jamnagar_2000_bpd_rough = JAMNAGAR_2000["capacity_mtpa"] * BPD_PER_MTPA_ROUGH        # ≈ 540,000 b/d (rough)
jamnagar_growth_rough = JAMNAGAR_TODAY["mbpd"] * 1e6 / jamnagar_2000_bpd_rough       # ≈ 2.6x (rough, not on screen)
years_return_to_ipo = (IPO_YEAR - 1958, IPO_YEAR - 1957)                  # 19 or 20 years
years_trader_to_refiner = (1999 - 1958, 2000 - 1957)                      # about four decades either way

# true-scale pictures for the designer (exact values; ratio says whether one linear frame works)
TRUE_SCALE = {
    "Market value: 1977 vs 2 Dec 2026": dict(a=MCAP_1977, b=MCAP["2 Dec 2026"][0], ratio=mcap_mult, linear_ok=False),
    "Yearly sales: 1977 (₹70 crore, Reliance) vs FY2025-26 (₹11,75,919 crore)": dict(
        a=AT_1977["sales_ril"], b=FY26["gross_revenue"], ratio=rev_mult_ril, linear_ok=False,
        grid="1 dot = ₹70 crore -> ~16,800 dots (e.g. 130 x 130 grid): the 1977 year is ONE dot"),
    "Shareholders: 58,000 (1977) -> 50,72,457 (30 Sep 2026)": dict(
        points={k: v[0] for k, v in SHAREHOLDERS.items()}, ratio=shareholder_mult, linear_ok=True),
    "Share issues: 1977 IPO ₹2.82 crore vs Jio Platforms IPO ₹30,188 crore (Oct 2026)": dict(
        a=IPO_RAISED, b=JPL_IPO["gross"], ratio=jpl_vs_1977, linear_ok=False, grid="~104 x 103 grid of 1977 issues"),
    "One ₹10 IPO share -> ₹56,887.50 (31 Mar 2025, Reliance's calc incl. JFS)": dict(
        a=FACE_VALUE, b=ipo_share_value_2025, ratio=ipo_share_mult, linear_ok=False),
    "Average 1977 investor: about ₹486": dict(value=ipo_avg_per_investor, linear_ok=True),
    "The chain (no money axis: a left-to-right ladder of years and products)": dict(steps=CHAIN, linear_ok=True),
    "Shares from debenture conversions 1980-88 vs all shares of May 1977": dict(
        a=SHARES_MAY_1977, b=deb_shares, ratio=deb_vs_1977, linear_ok=True),
}

# ================================================================ asserts: sources agree with each other
assert abs(ipo_shares_from_raise - 28.2 * LAKH) < 1 and abs(ipo_shares_from_raise / IPO_SHARES - 1) < 0.01   # 2.82M ≈ 2.8M
assert CIVIC_SPEECH_YEAR - CIVIC_YEARS_AGO == 1958                        # his own count points to 1958
assert set(RETURN_YEAR) == {1957, 1958}                                   # report both; never pick one silently
assert 2002 - 1932 - 1 == AGE_AT_DEATH                                    # 6 Jul 2002 is before his 28 Dec birthday
assert abs(mcap_check_bt / (18.25 * LAKH_CRORE) - 1) < 0.002              # 1,349 x 1,353.25 crore shares = ₹18.26 lakh cr
assert abs(mcap_check_eqm / (16.7 * LAKH_CRORE) - 1) < 0.002              # 1,235 x shares = ₹16.71 lakh crore
assert abs(jpl_gross_check / JPL_IPO["gross"] - 1) < 0.01                 # 27 crore x ₹1,119 = ₹30,213 cr (₹30,188 after discount)
assert 70.4 * CRORE < ril_expo_base < 70.5 * CRORE                        # "₹70 crores" is a rounded ₹70.47 crore
assert abs(bonus_factor - 40.96) < 1e-9
assert 1_274 < price_31mar2025 < 1_276                                    # implied close 31 Mar 2025 ≈ ₹1,275
assert 52 * LAKH < ril_part_2025 < 52.5 * LAKH < IPO_1000_VALUE["value"]  # RIL shares ≈ ₹52.2 lakh + JFS ≈ ₹4.7 lakh
assert 0.19 < cagr_ipo_simple < 0.21 < IPO_1000_VALUE["irr"]              # simple growth ≈ 20%/yr vs Reliance's "IRR 25.74%"
assert abs(IPO_1000_VALUE["value"] / IPO_1000_VALUE["usd"] - IPO_1000_VALUE["rate"]) < 0.01   # Reliance's own $ maths
assert abs(rate_fy26 - 94.83) < 0.01 and abs(rate_q2 - 95.84) < 0.01      # RIL's $ figures imply these ₹/$ rates
assert SHAREHOLDERS["30 Sep 2026"][0] > SHAREHOLDERS["31 Mar 2026"][0] > SHAREHOLDERS["Apr 2002"][0]
assert JAMNAGAR_BUILD_MONTHS["[RIL-REFINE]"] < 36                         # Reliance pages disagree (30 vs 36 months)

# ================================================================ asserts: what a narrator may say (fixes the rounding)
assert round(IPO_RAISED / CRORE, 2) == 2.82                               # "two point eight two crore rupees"
assert IPO_INVESTORS == 58_000                                            # "fifty-eight thousand investors"
assert 485 < ipo_avg_per_investor < 487                                   # "under five hundred rupees each, on average"
assert ipo_age == 44                                                      # "at forty-four"
assert 19.7 * CRORE < ipo_bids < 19.8 * CRORE                             # show "≈7×", not a bids figure
assert abs(mcap_mult - 182_500) < 1e-6                                             # "about 1.8 lakh times" (₹10 cr -> ₹18.25 lakh cr)
assert 195 * B < mcap_usd_latest < 200 * B                                # "nearly $200 billion" (₹93.01/$, 24 Dec 2026)
assert 16_700 < rev_mult_ril < 16_900 and 16_600 < rev_mult_exact < 16_800 and 17_500 < rev_mult_dha < 17_600
assert min(rev_mult_ril, rev_mult_dha, rev_mult_exact) > 16_000           # "more than 16,000 times" holds on every base
assert 11.75 * LAKH_CRORE < FY26["gross_revenue"] < 11.76 * LAKH_CRORE    # "₹11.76 lakh crore" ($124.0B)
assert round(FY26["gross_revenue_usd"] / B) == 124
assert round(Q2FY27["gross_revenue"] / LAKH_CRORE, 2) == 3.62             # "₹3.62 lakh crore in one quarter"
assert round(Q2FY27["growth"] * 100, 1) == 27.8 and round(Q2FY27["pat_growth"] * 100, 1) == 33.8
assert 87 < shareholder_mult < 88                                         # "about 87 times as many shareholders"
assert SHAREHOLDERS["30 Sep 2026"][0] > 50 * LAKH                         # "over 50 lakh shareholders" (Sep 2026)
assert 10_700 < jpl_vs_1977 < 10_710                                      # Jio's 2026 IPO ≈ 10,700 times the 1977 issue
assert abs(ipo_share_value_2025 - 56_887.5) < 1e-6 and 5_688 < ipo_share_mult < 5_689   # ₹10 -> ₹56,887.50
assert round(IPO_1000_VALUE["value"] / LAKH, 1) == 56.9                   # "₹1,000 -> about ₹56.9 lakh" (31 Mar 2025)
assert JAMNAGAR_2000["capacity_mtpa"] == 27 and JAMNAGAR_TODAY["mbpd"] == 1.4
assert 2.5 < jamnagar_growth_rough < 2.7                                  # rough only: do NOT say a multiple on screen
assert 9_00_00_000 < deb_shares < 9_60_00_000 and 15 < deb_vs_1977 < 16   # ≈9.5 crore shares = 16x the 1977 base
assert years_return_to_ipo == (19, 20) and min(years_trader_to_refiner) >= 41   # "about four decades"
assert Q2FY27["jio_subs_m"] > 540 and Q2FY27["stores"] < 20_000 < FY26["stores"]  # Sep 2026: "over 540 million"; "about 20,000 stores"

# ================================================================ title (FILM_BRIEF: <= 60 chars, searchable phrase first)
TITLE_IDEA = "How Dhirubhai Ambani Built Reliance From a Table and a Chair"   # his words [DHA-CIVIC]
TITLE_ALTERNATES = ["Dhirubhai Ambani: One Table, One Chair, 50 Lakh Shareholders",   # [DHA-CIVIC] + [RIL-SHP] Sep 2026
                    "How Dhirubhai Ambani Turned a Yarn Desk Into Reliance",
                    "Dhirubhai Ambani: The Yarn Trader Who Built Reliance"]
assert all(len(t) <= 60 for t in [TITLE_IDEA] + TITLE_ALTERNATES)
assert TITLE_IDEA != "Dhirubhai Ambani: From a Job in Yemen to Reliance"  # must differ from Short 084's title

LATEST = dict(year="FY2025-26 (release 24 Apr 2026): gross revenue ₹11,75,919 crore ($124.0B)",
              quarter="Q2 FY2026-27 (release 30 Oct 2026, quarter to 30 Sep 2026): ₹3,62,268 crore ($37.8B)",
              shareholders="50,72,457 holders on 30 Sep 2026 (shareholding filing)",
              market_value="₹18.25 lakh crore on 2 Dec 2026 (Business Today); ≈ $196B at ₹93.01/$ (24 Dec 2026)")

TIME_SENSITIVE = {
    "market value": "Moves daily: ₹18.25 lakh crore (2 Dec 2026, BT) vs ~₹16.7 lakh crore (23 Dec, aggregator). Re-check "
                    "on the voice day; say 'about ₹17-18 lakh crore' only with the date on screen, or use FY26 revenue "
                    "(fixed) as the hero number instead.",
    "Q3 FY27": "Reliance's Q3 FY2026-27 results are due around mid/late January 2027, possibly before the 18 Jan airing. "
               "If they are out on the voice day, use them only after reading the release; otherwise say 'Q2 FY2026-27'.",
    "shareholders": "50,72,457 is at 30 Sep 2026; the 31 Dec 2026 filing arrives in January.",
    "rupee": "₹93.01/$ (24 Dec 2026). Reliance's own $ figures use its own rates (≈₹94.8 FY26, ≈₹95.8 Q2): quote them as "
             "Reliance states them; convert other ₹ figures at ₹93.01 with the date.",
}

LEFT_OUT = """
- "₹15,000 starting capital": found only in case studies, slide decks and a 2025 india.com piece; no Reliance page,
  speech or reputable outlet gives it, and VOA (2002) says "about $300" instead. DROPPED. His own words are better and
  primary: "a table and a chair. At Rs.150/- per month" (16 Dec 2000).
- "350 sq ft at Masjid Bunder (Narsinatha Street)": Wikipedia cites an older ril.com page; Reliance's current Expo page
  says "500 sq. ft." No size on screen. Masjid Bunder itself is only "as often told" (not in any page READ today);
  Dhirubhai named Bhuleshwar/Jaihind Estate (where he lived), Bhat Bazar and Tamba Kantha (markets). Use those or none.
- Return year: 1957 (Reliance's current pages) vs 1958 (Reliance's own 2000-01 bio, his "forty two years ago", VOA,
  DA-IICT). Not resolved: show "1957 or 1958" / "the late 1950s", or no year.
- Aden details beyond "at 17, Shell distributor A. Besse & Co., sales attendant / clerk": petrol-pump vs clerk
  accounts vary (038's care); the 1949 date conflicts with his age; Short 084 already told it. One line only.
- Vimal specifics: launch year (1966 / 1975 / 1978 by different pages), "101 showrooms opened in one day", wholesaler
  boycott stories, the 1987 ads, Mudra creating "Only Vimal": none confirmed in a primary or reputable source READ
  today. Keep only: Naroda mill 1966, the Vimal brand / "Only Vimal" (Reliance), World Bank 1975 quote (Reliance bio),
  and, attributed, "Reliance calls Vimal the first major retail chain in the country".
- AGM crowds: 20 May 1985 Cooperage ground ~12,000 (McDonald/FT, second-hand) vs 1986 Cross Maidan 30,000 (DA-IICT,
  Reliance-affiliated). Conflicting: say "meetings so big they moved to open grounds, with thousands of shareholders"
  or show both attributed. No single number as fact.
- Shareholders in the mid-1980s: claims range from 1 million to 4 million (unsourced pages). Left out; the ladder uses
  1977, 2000, 2002, Mar 2026 and Sep 2026 only.
- Money raised by convertible debentures: Business Standard (2015, via snippet) "record subscription of Rs 400 crore ...
  in a single issue in 1985"; a 1982 issue "Rs 500 million"; a 1988 Lok Sabha answer on a Reliance Petrochemicals FCD of
  Rs 576 crore. All SECOND. Only Reliance's own share ledger is used (shares created on conversion), not ₹ amounts.
- Dhirubhai's "43% / 44% a year since 1977" (2001, 2002 speeches): inconsistent with Reliance's later figures (₹1,000 ->
  ₹7.78 lakh in 2012; ₹56.9 lakh in 2025, a simple ~20% a year); the method is not stated. Not used. Reliance's "IRR of
  25.74%" (Expo page) is also not used: it does not match the simple growth of its own two numbers.
- The ₹10 share's value today: only Reliance's own figure (₹1,000 -> ₹56,88,750 at 31 Mar 2025, incl. JFS shares) is
  given. No updated 2026 value is computed here (would need a share price and the JFS price on one date). The bonus
  factor 40.96 and the ₹52.2 lakh RIL-only part are a CONSISTENCY CHECK, not for screen.
- 1977 US$ conversions: no 1977 exchange rate was sourced; 1977 figures stay in ₹.
- Inflation: all ₹ are nominal. No CPI series was opened, so no "in today's money". The script must not imply the
  16,000x / 1.8 lakh x multiples are real (inflation-adjusted) growth.
- Patalganga capacity (10,000 tpa), PTA at Patalganga, Hazira's product list, the KG-D6 gas story and its Dec 2026
  settlement (₹16,371 crore to the Government, "no admission of liability"): off the spine or second-hand. Left out.
- Specific allegations of the 1980s (equipment imports, licences, a forged letter, a 1989 criminal case involving a
  Reliance executive, the Indian Express series in detail, V.P. Singh's 1985 import change, Parliament debates):
  partisan, contested, and in no court or regulator finding we READ. Left out entirely (see CARE).
- Later family disputes, Anil Ambani's later companies, debts or cases; the brothers' wealth; the Ambani residences:
  left out (living persons; not the story).
- Fortune Global 500 rank (88th, 2025 list) and Hurun "most valuable company" (Jun 2026): SECOND; usable only as
  "Reliance has been ranked India's most valuable company (Hurun, 2026)" if the writer re-confirms. "India's largest
  company" is NOT asserted as fact here: Reliance's own words are "India's largest private sector conglomerate".
- Jio Platforms' listing-day market value and 79.8 lakh shareholders (news24, SECOND): left out.
- Photos: none downloaded (brief). See PHOTOS for leads and for files that must NOT be used.
"""

CARE = """
CONTROVERSY (licence era). Recommendation: ONE plain, attributed sentence, then his own reply. Nothing more.
- May say (exact, attributed, dated): "When he died in 2002, Reuters reported accusations that his success owed as much
  to manipulation of government policy as to shrewd business decisions. His own answer: 'Controversy is the price to be
  paid for success.'" [REU02]; or the paraphrase "Critics accused him of bending government policy in his favour; he
  dismissed it as the price of success" with "Reuters / VOA, July 2002" on screen. Context may come from his own words:
  before 1991 Indian industry needed government licences ("the delicensing of industry" came with the reforms, [DHA-AGM01]).
- Reliance's position: no formal Reliance denial was found in a reputable source; the documented response is his own
  dismissal ([REU02], [VOA02]). Say "he dismissed the criticism", never "he admitted" and never "Reliance denied".
- FILM_BRIEF rule: allegations are not facts. No court or regulator finding about Dhirubhai was found in our sources:
  never present an accusation as proven, never say "corrupt", "bribed", "manipulated" in the narrator's own voice.
- Do NOT name rivals, journalists or officials (Nusli Wadia, Bombay Dyeing, Ramnath Goenka, S. Gurumurthy, any
  politician) and do not list specific allegations. Do not use VOA's "often corrupt administration" sentence (it
  characterises the government, not him). No politics beyond the 1991 delicensing fact.
- Never in the title, thumbnail, description's first line or any hook. Short 084 already carried this beat: the long
  film keeps it to one moment, in chapter 5.
FAMILY SPLIT.
- May say one dated fact: "In June 2005, their mother, Kokilaben, announced a settlement: Mukesh kept Reliance
  Industries; Anil took the telecom, power and finance companies (Reliance Infocomm, Reliance Energy, Reliance
  Capital)." [REU05] [UPI05]. Her quoted words only as in [UPI05].
- Never: "feud", "war", "bitter", who was right, later disputes, Anil's later businesses or troubles, anyone's net
  worth, health, homes or private life. Kokilaben, Mukesh and Anil are named only for the 2005 fact; Mukesh's words
  only as quoted from Reliance releases (the "equity cult" line).
DEATH AND HEALTH. "He died on 6 July 2002, aged 69, after a stroke" is enough ([REU02]: second stroke; a 1986 stroke had
  left him partially paralysed - optional, one clause). No hospital scenes, no speculation.
TONE. No hero worship (FILM_BRIEF): Reliance's own superlatives ("legendary", "visionary", "world record") are its
  claims; quote them as Reliance's or drop them. Superlatives about Jamnagar are Reliance's: say "Reliance calls it the
  largest single-site refinery in the world". The narrator never says "the greatest".
MONEY. No advice to buy, sell or hold Reliance or any security. The ₹1,000-in-1977 figure is Reliance's own, with its
  date (31 Mar 2025) and "past results do not predict future returns" on screen. "For education only. Not financial
  advice." in the description.
"""

STORY = """
Six chapters + hook, ~1,300-1,600 words, facts only from this file. Past tense for Dhirubhai (died 2002).

HOOK (<= 45 s). Frame 0, true scale: a tiny desk card "A TABLE. A CHAIR. ₹150 A MONTH." (his words, 2000) beside the
FY2025-26 revenue "₹11,75,919 CRORE" (≈ $124 billion, Reliance, 24 Apr 2026). Or the dot grid: one dot = Reliance's
1977 sales (₹70 crore); the camera pulls back to ~16,800 dots = one year today. Promise: how a yarn trader built India's
what Reliance calls India's largest private sector conglomerate, the one idea that powered it, and what an ordinary person can honestly copy - and what they
can't. OPEN LOOP A: "By the end, this yarn trader's company needed just one major raw material. Which one?" (pays off
in ch. 4: crude oil). OPEN LOOP B: "And he did it with money from people who had never owned a share." (ch. 3)

1. THE DESK (1949-1966). At 17 to Aden: a job with A. Besse & Co., the Shell distributor; his words, "a sales
   attendant at the retail outlet of a multinational energy company in Aden" (2002). Back in Mumbai in 1957 or 1958
   (the accounts differ - show both). Reliance Commercial Corporation: commodity trading, yarn and spices. The table,
   the chair, ₹150 a month, "My address was care of a telephone number." Bhat Bazar, the yarn market at Tamba Kantha:
   "There I learnt about the textile trade." Turn: a trader earns a margin on someone else's product. Loop: "So he
   decided to make the cloth himself."

2. TRADER BECOMES MAKER (1966-1977). 1966: the Naroda mill near Ahmedabad - Reliance's own word for it: "a first step"
   of backward integration (bio). The Vimal brand, "Only Vimal"; the World Bank team in 1975: "excellent by developed
   country standards." A mill needs capital, and banks lent mostly to established families (VOA's framing - attribute
   it). His words: "When I needed money for setting up an industry, I went to Bombay Stock Exchange." Loop B opens.

3. THE EQUITY CULT (1977-1990). November 1977, aged 44: ₹2.82 crore from 58,000 investors (his 2002 words) - about ₹486
   each on average; ~2.8 million shares of ₹10; oversubscribed seven times (Reliance). Company value then: ₹10 crore.
   Then the habit: convertible debentures - Reliance's own share ledger shows conversions creating ~9.5 crore new
   shares in 1980-88, ~16 times all the shares of 1977 (draw it). Meetings so big they moved to open grounds (accounts
   differ on the year and crowd - attribute or keep numberless). His philosophy, in his words: "To win people's trust
   and to share wealth." Shareholder ladder: 58,000 (1977) -> 22 lakh (2000) -> over 35 lakh (2002). Re-hook: "But a
   cloth company that depends on someone else's yarn is still at their mercy. So he kept going - backwards."

4. THE CHAIN (1982-2000) - the engine. A true-scale left-to-right ladder: yarn trading (1957/58) -> fabric, Naroda
   (1966) -> polyester yarn, Patalganga (1982) -> petrochemicals, Hazira (1991) -> crude oil refining,
   Jamnagar (1999-2000): 27 million tonnes a year, Rs 25,000 crore, "less than 36 months" (his 2000 words; say "under
   three years" - Reliance's pages also say 30 months). PAYOFF of loop A, his own words of 24 June 1999: "The Reliance
   group's sole major feedstock will be crude oil." The trader who once bought yarn now needed just one major raw material: crude oil. Today
   Reliance says Jamnagar is the largest single-site refinery in the world, 1.4 million barrels a day.

5. THE OTHER SIDE, AND THE HANDOVER (1986-2005). The licence era: before 1991 the government decided who could build
   what (his own 2001 words on "delicensing"). One attributed sentence: Reuters, at his death, reported accusations that
   his success owed as much to manipulation of government policy as to business decisions; his answer, "Controversy is
   the price to be paid for success." (CARE: nothing more.) A 1986 stroke; died 6 July 2002, aged 69, leaving a company
   with over 35 lakh shareholders. June 2005: their mother Kokilaben announced the split - Mukesh, Reliance Industries;
   Anil, telecom, power and finance. One line, no commentary.

6. WHAT CAME AFTER - AND WHAT YOU CAN (AND CAN'T) COPY. Payoff numbers: FY2025-26 ₹11,75,919 crore revenue ($124.0B);
   Q2 FY2026-27 ₹3,62,268 crore in one quarter (+27.8%); 50,72,457 shareholders (30 Sep 2026) - about 87 times the
   1977 crowd; market value ₹18.25 lakh crore (2 Dec 2026), 1.8 lakh times the ₹10 crore of 1977 (nominal). What came
   after, one line each: retail from 2006 (~20,000 stores), Jio from 5 Sep 2016 (over 540 million users), Campa (Short
   on 24 Jan). Callback: 28 Oct 2026, Jio Platforms listed after raising ₹30,188 crore - about 10,700 times the 1977
   issue - and Mukesh Ambani called it "the rejuvenation of 'the equity cult'". Reliance's own maths: ₹1,000 in the
   1977 issue = ₹56.9 lakh by 31 Mar 2025 (with Jio Financial shares). On screen: past results do not predict future
   returns; for education only; no security is recommended.
   COPYABLE: know the whole chain your work sits in (the margin moves to whoever controls the next link); earn small
   backers' trust and share the upside ("To win people's trust and to share wealth"); think in scale, then build it.
   NOT COPYABLE / HONEST LIMITS: a licence-era economy and the political questions it raised; decades of new shares and
   convertible debt (a lot of other people's money - today's gross debt is ₹3.85 lakh crore); family control; and
   survivorship bias - we tell this story because it worked; most traders of 1958 never became Reliance. End on the
   desk card again, now tiny at the left edge of the 16,800-dot grid; last line flows from his own: "if one Dhirubhai
   can do so much, just think what a thousand Dhirubhais, can do" (Wharton, June 1998) - quoted, not endorsed.
"""

PHOTOS = """
Freely licensed leads only (CC BY, CC BY-SA, CC0, public domain). Nothing was downloaded (brief). Openverse answered
429 to every query today (also used by another agent): run these searches with tools/fetch_photo.py on build day.
ALREADY IN THE REPO (credited, reusable):
- assets/photos/dhirubhai_ambani_nail_art.jpg - portrait made of iron nails by artist Wajid Khan (an artwork, not a
  photo), CC0, https://www.flickr.com/photos/137030147@N03/23781704982 (used in Short 084; say "artwork").
- assets/photos/bse_building_mumbai.jpg - Bombay Stock Exchange tower (modern), Niyantha, CC BY 2.0,
  https://www.flickr.com/photos/10038095@N02/2134853158
- assets/photos/dalal_street_mumbai.jpg - Dalal Street sign (modern), Niyantha, CC BY 2.0,
  https://www.flickr.com/photos/10038095@N02/2134072765
SEARCH ON BUILD DAY (Openverse via tools/fetch_photo.py): "Jamnagar refinery", "Reliance Jamnagar", "Reliance
Industries Mumbai", "Maker Chambers Nariman Point", "Naroda Ahmedabad", "Hazira", "Masjid Bunder", "Bhuleshwar
Mumbai", "Mumbai 1970s", "Bombay 1960s street", "polyester yarn", "textile mill India", "oil refinery India night".
Check every hit's licence page; right place, nothing implying endorsement; no logos as artwork.
DO NOT USE:
- Commons "File:Dhirubhai_Ambani_2002_stamp_of_India.jpg": India Post, licensed GODL-India (not CC/PD; outside our
  rule) and only 237x312 px.
- Commons "File:Jamnagar_Refinery.jpg": claimed CC BY-SA 4.0 but taken from a Forbes India article; the uploader has
  nominated it for deletion for lacking a proper licence. Disputed: do not use.
- The Padma Vibhushan investiture photo (PIB/Rashtrapati Bhavan, GODL; shows Kokilaben, not him); Getty/Bloomberg
  refinery photos (commercial); Reliance's own website photos and the Jio Institute archive images (rights not stated).
- No AI images of Dhirubhai or real events (FILM_BRIEF). Speech pages may be typeset as recreations quoting the exact
  words above, labelled as such.
"""
# ===================================================================================================================
# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================
# ===================================================================================================================

# ======================================================================== THE FILM BLOCK (stage 1, 28 Dec 2026)
# Every on-screen and spoken figure, computed from the MODEL BLOCK and asserted. Later stages add blocks BELOW this one.
# (Teko, the `cond` font, has ₹ ≈ − – · ×; it has NO arrow glyph: write "TO" or draw items.Arrow.)

# ---------------------------------------------------------------- 1. formatters (Indian digit grouping)
def ind(n):
    """Indian digit grouping of a whole number: 1175919 -> '11,75,919'; 5072457 -> '50,72,457'."""
    s = str(int(round(n)))
    neg = s.startswith("-")
    s = s.lstrip("-")
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        s = ",".join(parts + [tail])
    return ("-" if neg else "") + s


def rs(v):
    """₹1,000 / ₹56,88,750 (v in rupees)"""
    return "₹" + ind(v)


def cr(v, d=0):
    """₹11,75,919 CRORE (v in rupees); d decimals in crore"""
    x = v / CRORE
    return ("₹" + ind(x) if d == 0 else f"₹{x:,.{d}f}") + " CRORE"


def lkcr(v, d=2):
    """₹18.25 LAKH CRORE (v in rupees)"""
    return f"₹{v / LAKH_CRORE:.{d}f} LAKH CRORE"


def lakh(v, d=1):
    """₹56.9 LAKH (v in rupees)"""
    return f"₹{v / LAKH:.{d}f} LAKH"


def usd_b(v, d=1):
    return f"${v / B:,.{d}f} BILLION"


assert ind(1_175_919) == "11,75,919" and ind(5_072_457) == "50,72,457" and ind(1_000) == "1,000" and ind(150) == "150"
assert ind(56_88_750) == "56,88,750" and ind(1353_25_38_722) == "13,53,25,38,722"
assert cr(FY26["gross_revenue"]) == "₹11,75,919 CRORE"

# ---------------------------------------------------------------- 2. dated source labels (short, for the screen)
SRC_CIVIC = "HIS SPEECH, CIVIC ADDRESS, MUMBAI · 16 DEC 2000"
SRC_WHARTON = "HIS SPEECH, WHARTON · JUNE 1998"
SRC_ET01 = "HIS SPEECH, ECONOMIC TIMES AWARD · AUG 2001"
SRC_AGM99 = "HIS CHAIRMAN'S STATEMENT, 25TH AGM · 24 JUN 1999"
SRC_AGM00 = "HIS CHAIRMAN'S STATEMENT, 26TH AGM · 13 JUN 2000"
SRC_AGM01 = "HIS CHAIRMAN'S STATEMENT, 27TH AGM · 15 JUN 2001"
SRC_EGM02 = "HIS CHAIRMAN'S STATEMENT · 8 APR 2002 (HIS LAST)"
SRC_BIO = "RELIANCE'S BIOGRAPHICAL NOTE, PRINTED WITH HIS SPEECHES · 2000-01"
SRC_HIST = "RELIANCE, 'OUR HISTORY' · RIL.COM (READ 28 DEC 2026)"
SRC_EXPO = "RELIANCE, DUBAI EXPO PAGE · FIGURES TO 31 MAR 2025"
SRC_FY26 = "RELIANCE RESULTS RELEASE · 24 APR 2026"
SRC_Q2FY27 = "RELIANCE RESULTS RELEASE · 30 OCT 2026"
SRC_SHP = "RELIANCE SHAREHOLDING FILING · 30 SEP 2026"
SRC_CAP = "RELIANCE, BUILD-UP OF EQUITY SHARE CAPITAL"
SRC_REFINE = "RELIANCE, REFINING PAGE · RIL.COM"
SRC_TEXT = "RELIANCE, TEXTILES PAGE · RIL.COM"
SRC_REU02 = "REUTERS OBITUARY · 8 JUL 2002"
SRC_VOA02 = "VOICE OF AMERICA · 7 JUL 2002"
SRC_REU05 = "REUTERS · UPI · 18 JUN 2005"
SRC_BT26 = "BUSINESS TODAY · 2 DEC 2026"
SRC_RATE = "₹93.01 PER $ · PTI, 24 DEC 2026"
RECREATION = "RECREATION · ONLY HIS PUBLISHED WORDS"
RECREATION_S = "RECREATION · HIS WORDS ONLY"             # the short footer for narrow pages
COMPUTED = "COMPUTED"
NOMINAL = "NOT ADJUSTED FOR INFLATION · RUPEES OF EACH YEAR"
NOT_ADVICE = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
NOT_AFFILIATED = "NOT AFFILIATED WITH RELIANCE INDUSTRIES"
DISCLAIMER = NOT_ADVICE + " · " + NOT_AFFILIATED
PAST_RESULTS = "PAST RESULTS DO NOT PREDICT FUTURE RETURNS · NOTHING HERE IS A RECOMMENDATION"
RETURN_S = "1957 OR 1958 · ACCOUNTS DIFFER"
assert set(RETURN_YEAR) == {1957, 1958}

# ---------------------------------------------------------------- 3. the unit: ONE SWATCH (a small square of cloth, pinked edges)
# Say the unit wherever swatches count; swatches compared side by side share one size and pitch (one scale).
UNIT_SALES = "ONE SWATCH = ₹70 CRORE OF SALES (ALL OF 1977)"           # 1B: 1977's sales vs FY2025-26 revenue
SW_FY26 = rev_mult_ril                                                  # 16,799 swatches (₹70 crore base, Reliance's)
SW_FY26_N = int(round(SW_FY26))
assert SW_FY26_N == 16_799 and 16_000 < SW_FY26 < 16_900                # "more than sixteen thousand swatches"
SW_GRID = (130, 130)                                                    # 130 x 130 = 16,900 places; 16,799 filled
assert SW_GRID[0] * SW_GRID[1] >= SW_FY26_N > (SW_GRID[0] - 1) * SW_GRID[1]
UNIT_HOLDERS = "ONE FIGURE = 58,000 SHAREHOLDERS"                       # planned (III, VI): 1977 -> Sep 2026 on one scale
HOLDER_UNITS = {k: v[0] / IPO_INVESTORS for k, v in SHAREHOLDERS.items()}   # 1, 37.9, 60.3, 76.2, 87.5
assert abs(HOLDER_UNITS["30 Sep 2026"] - 87.46) < 0.01 and abs(HOLDER_UNITS["Jun 2000"] - 37.93) < 0.01
UNIT_ISSUE = "ONE SWATCH = ₹2.82 CRORE (THE WHOLE 1977 ISSUE)"         # planned (VI): the 1977 issue vs Jio Platforms
SW_JPL = jpl_vs_1977                                                    # 10,705 swatches (about 104 x 103)
assert 10_700 < SW_JPL < 10_710

# ---------------------------------------------------------------- 4. chapter 1 (lines 1-18): every on-screen string
# 1A the hook (frame 0): the desk and the company
DESK_S = f"₹{RENT_PER_MONTH}"                                           # "₹150"
assert DESK_S == "₹150"
Q_DESK_LINES = ("I started my business career in Mumbai with a table and a chair.", "At Rs.150/- per month.",
                "My address was care of a telephone number.")
assert " ".join(Q_DESK_LINES) == Q_TABLE_CHAIR
REV_S = ind(FY26["gross_revenue"] / CRORE)                              # "11,75,919"
REV_CR_S = cr(FY26["gross_revenue"])                                    # "₹11,75,919 CRORE"
REV_USD_S = f"≈ {usd_b(FY26['gross_revenue_usd'])} (RELIANCE'S CONVERSION)"   # "≈ $124.0 BILLION"
assert REV_CR_S == "₹11,75,919 CRORE" and REV_USD_S.startswith("≈ $124.0 BILLION")
assert 11.5 * LAKH_CRORE < FY26["gross_revenue"] < 12 * LAKH_CRORE      # "nearly twelve lakh crore rupees"
REV_NOTE = "GROSS REVENUE · FY2025-26 (APR 2025 - MAR 2026)"
# 1B the swatch field (true scale, nominal)
SALES_1977_S = "≈ ₹70 CRORE"                                            # Reliance's "₹70 crores" (exact base ≈ ₹70.47 cr)
SALES_1977_NOTE = "RELIANCE'S FIGURE · HE SAID ₹67 CRORE (8 APR 2002)"
assert AT_1977["sales_ril"] == 70 * CRORE and AT_1977["sales_dha"] == 67 * CRORE
SW_FY26_S = f"{ind(SW_FY26_N)} SWATCHES"                                # "16,799 SWATCHES"
assert SW_FY26_S == "16,799 SWATCHES"
SW_CALC = f"{REV_CR_S} ÷ ₹70 CRORE ≈ {ind(SW_FY26_N)} · {COMPUTED}"
# 1C the promise and the open loop (one raw material: crude oil, paid off in IV, line 49)
LOOP_S = ("BY THE END", "ONE MAJOR", "RAW MATERIAL", "?", "ANSWERED IN CHAPTER IV")
CONGLOMERATE_SRC = "RELIANCE'S OWN DESCRIPTION OF ITSELF"
# 1D the start: born, Aden, back in Mumbai
BORN_S = "BORN 28 DEC 1932"
CHORWAD_S = "CHORWAD, GUJARAT"
TEACHER_S = "FATHER: SCHOOL TEACHER"                                    # his words (Wharton 1998; ET award 2001)
ADEN_S = "ADEN · AT 17"
ADEN_JOB_S = ("A. BESSE & CO.", "SHELL'S SOLE DISTRIBUTOR")
assert "A. Besse & Co." in ADEN_EMPLOYER and "Shell" in ADEN_EMPLOYER and ADEN_AGE == 17
MUMBAI_S = "MUMBAI"
BHULESHWAR_S = "BHULESHWAR, JAIHIND ESTATE"
# 1E the trading house and the markets
RCC_S = FIRST_COMPANY.upper()                                           # "RELIANCE COMMERCIAL CORPORATION"
TRADED_S = ("YARN", "SPICES")
assert TRADED == ("yarn", "spices")
MARKETS_S = (("BHAT BAZAR", "THE COMMODITY MARKET"), ("TAMBA KANTHA", "THE YARN MARKET"))
Q_MARKETS_LINES = ("I can never forget my exciting days in the commodity market at Bhat Bazar.",
                   "It sharpened my business instincts.", "I cannot forget my years in the yarn market at Tamba Kantha.",
                   "There I learnt about the textile trade.")
assert " ".join(Q_MARKETS_LINES) == Q_BHAT_BAZAR
# 1F the turn: trader -> maker (a diagram; no figures)
CHAIN_ROLES = ("MAKER", "TRADER", "BUYER")

# ---------------------------------------------------------------- 5. chapters 2-6: every figure the voice says (asserted now)
# II (lines 19-29)
NARODA_S = f"{NARODA_YEAR} · NARODA, AHMEDABAD"                         # "1966 · NARODA, AHMEDABAD"
Q_FIRST_STEP = "as a first step in Reliance's highly successful strategy of backward integration"   # [RIL-BIO]
WORLD_BANK_S = f"{WORLD_BANK_YEAR} · WORLD BANK TECHNICAL TEAM"
assert Q_WORLD_BANK == "excellent by developed country standards."
VIMAL_CLAIM_SRC = SRC_TEXT + " (RELIANCE'S CLAIM)"
Q_BSE_LINES = ("When I needed money for setting up an industry, I went to Bombay Stock Exchange.",
               "Here I learnt the process of generating wealth and creating assets.")
assert " ".join(Q_BSE_LINES) == Q_BSE
# III (lines 30-40)
IPO_RAISED_S = cr(IPO_RAISED, 2)                                        # "₹2.82 CRORE"
assert IPO_RAISED_S == "₹2.82 CRORE"
IPO_INVESTORS_S = ind(IPO_INVESTORS)                                    # "58,000"
AVG_S = f"≈ ₹{ipo_avg_per_investor:.0f} EACH, ON AVERAGE · {COMPUTED}"  # "≈ ₹486"
assert AVG_S.startswith("≈ ₹486") and ipo_avg_per_investor < 500        # "under five hundred rupees each"
OVERSUB_S = f"OVERSUBSCRIBED {OVERSUBSCRIBED}×"
AGE_IPO_S = f"AGED {ipo_age}"
MCAP_1977_S = cr(MCAP_1977)                                             # "₹10 CRORE"
assert MCAP_1977_S == "₹10 CRORE"
DEB_SHARES_S = f"{ind(deb_shares)} NEW SHARES"                          # "9,44,08,145 NEW SHARES"
assert deb_shares > 9 * CRORE                                           # "more than nine crore new shares"
DEB_MULT_S = f"≈ {deb_vs_1977:.0f}× ALL SHARES OF MAY 1977 · {COMPUTED}"
assert 15.5 < deb_vs_1977 < 16                                          # "nearly sixteen times"
AGM_S = ("20 MAY 1985, COOPERAGE GROUND: ABOUT 12,000 (H. MCDONALD, REPORTED)",
         "1986, CROSS MAIDAN: 30,000 (DA-IICT, A RELIANCE-FOUNDED INSTITUTE)")   # both, attributed; the voice: numberless
# IV (lines 41-54)
CHAIN_S = [("1957/58", "YARN TRADING", "MUMBAI"), ("1966", "CLOTH", "NARODA"), ("1982", "POLYESTER YARN", "PATALGANGA"),
           ("1991", "PETROCHEMICALS", "HAZIRA"), ("1999-2000", "CRUDE OIL REFINING", "JAMNAGAR")]
assert [c[0] for c in CHAIN] == [c[0] for c in CHAIN_S]
JAMNAGAR_CAP_S = f"{JAMNAGAR_2000['capacity_mtpa']} MILLION TONNES A YEAR"
JAMNAGAR_COST_S = cr(JAMNAGAR_2000["cost"])                             # "₹25,000 CRORE"
assert JAMNAGAR_COST_S == "₹25,000 CRORE" and JAMNAGAR_2000["months"] == "less than 36"   # "in under three years"
JAMNAGAR_SHARE_S = "OVER 25% OF INDIA'S REFINING CAPACITY"
assert JAMNAGAR_2000["share_of_india"] == 0.25                         # "over a quarter"
Q_FEEDSTOCK = "The Reliance group's sole major feedstock will be crude oil."
assert Q_FEEDSTOCK in Q_CHAIN_PAYOFF
HOLDERS_2000_S = "22 LAKH"
assert SHAREHOLDERS["Jun 2000"][0] == 22 * LAKH
POLY_1997_SRC = SRC_EXPO + " (RELIANCE'S CLAIM)"
# V (lines 55-63)
SALES_GROWTH_S = "OVER 400×: ₹67 CRORE TO ₹28,008 CRORE"                # his words, 8 Apr 2002
assert 28_008 / 67 > 400
HOLDERS_2002_S = "OVER 35 LAKH"
assert SHAREHOLDERS["Apr 2002"][0] == 35 * LAKH
DIED_S = ("6 JULY 2002", "AGED 69")
assert DIED == "6 Jul 2002" and AGE_AT_DEATH == 69
SPLIT_S = ("JUNE 2005", "MUKESH: RELIANCE INDUSTRIES, IPCL", "ANIL: RELIANCE INFOCOMM, RELIANCE ENERGY, RELIANCE CAPITAL")
assert SPLIT["date"] == "18 Jun 2005" and "Kokilaben" in SPLIT["announced_by"]
# VI (lines 64-83)
FRESH_S = "NOV 2006 · FIRST RELIANCE FRESH STORE, HYDERABAD"
JIO_S = f"OVER {Q2FY27['jio_subs_m']} MILLION SUBSCRIBERS · 30 SEP 2026"    # the voice: "over five hundred and forty million"
assert Q2FY27["jio_subs_m"] > 540
STORES_S = f"{ind(Q2FY27['stores'])} STORES · 30 SEP 2026"
JAMNAGAR_TODAY_S = f"{JAMNAGAR_TODAY['mbpd']} MILLION BARRELS A DAY"
IPO_1000_S = (rs(1_000), rs(IPO_1000_VALUE["value"]))                   # ("₹1,000", "₹56,88,750")
assert IPO_1000_S == ("₹1,000", "₹56,88,750") and round(IPO_1000_VALUE["value"] / LAKH, 1) == 56.9
IPO_1000_NOTE = "RELIANCE'S OWN CALCULATION · 31 MAR 2025 · INCL. JIO FINANCIAL SERVICES SHARES"
HOLDERS_NOW_S = ind(SHAREHOLDERS["30 Sep 2026"][0])                     # "50,72,457"
HOLDERS_MULT_S = f"≈ {shareholder_mult:.0f}× THE 58,000 OF 1977 · {COMPUTED}"   # "≈ 87×"
assert HOLDERS_NOW_S == "50,72,457" and HOLDERS_MULT_S.startswith("≈ 87×")
JPL_GROSS_S = cr(JPL_IPO["gross"])                                      # "₹30,188 CRORE" (the voice: about thirty thousand)
assert JPL_GROSS_S == "₹30,188 CRORE" and 29_000 * CRORE < JPL_IPO["gross"] < 31_000 * CRORE
JPL_MULT_S = f"≈ {ind(round(jpl_vs_1977, -2))}× THE 1977 ISSUE · {COMPUTED}"     # "≈ 10,700×"
assert JPL_MULT_S.startswith("≈ 10,700×")
Q_EQUITY_CULT_2026 = Q_MUKESH_2026
MCAP_S = lkcr(MCAP["2 Dec 2026"][0])                                    # "₹18.25 LAKH CRORE" (the voice: about eighteen)
MCAP_NOTE = "MARKET VALUE · AS OF 2 DEC 2026 · " + SRC_BT26
MCAP_USD_S = f"≈ ${mcap_usd_latest / B:.0f} BILLION AT {SRC_RATE}"      # "≈ $196 BILLION"
assert MCAP_S == "₹18.25 LAKH CRORE" and MCAP_USD_S.startswith("≈ $196 BILLION")
MCAP_MULT_S = f"≈ 1.8 LAKH × THE ₹10 CRORE OF 1977 · {NOMINAL}"
assert 1.8 <= mcap_mult / LAKH < 1.85                                   # 1,82,500 x: "about 1.8 lakh times"
DEBT_S = lkcr(Q2FY27["debt"])                                           # "₹3.85 LAKH CRORE" gross debt, 30 Sep 2026
assert DEBT_S == "₹3.85 LAKH CRORE"
PROMOTER_S = "PROMOTER GROUP 50.44% · " + SRC_SHP                       # "about half the shares"
assert 0.45 < 0.5044 < 0.55
Q_DREAM_PART = "I had a dream of coming back to my country, and creating India's own global energy giant."
assert Q_DREAM_PART in Q_DREAM_ENERGY

# ---------------------------------------------------------------- 6. the tickets: J (chapter start) and U (payoff)
CHAPTERS = {   # n: (numeral, title, sub)  - the J tickets and 1C's IN THIS FILM
    1: ("I", "THE DESK", "THE LATE 1950s-1966 · MUMBAI"),
    2: ("II", "TRADER BECOMES MAKER", "1966-1977 · THE MILL AND THE BRAND"),
    3: ("III", "THE EQUITY CULT", "1977-THE 1980s · SMALL SHAREHOLDERS"),
    4: ("IV", "THE CHAIN", "1982-2001 · BACKWARDS TO CRUDE OIL"),
    5: ("V", "THE OTHER SIDE", "2002-2005 · CRITICS AND THE HANDOVER"),
    6: ("VI", "WHAT TO COPY", "AFTER 2005 · AND WHAT NOT TO"),
}
PAYOFF = {     # n: (kicker, line, accent line) - brushed onto the U ticket as chapter n ends (later stages refine 2-6)
    1: ("I · THE DESK", "A TABLE, A CHAIR, ₹150 A MONTH: A TRADER IN YARN", "NEXT: MAKE WHAT HE USED TO BUY"),
    2: ("II · TRADER BECOMES MAKER", "1966: THE NARODA MILL · THE VIMAL BRAND", "1977: TO THE STOCK EXCHANGE"),
    3: ("III · THE EQUITY CULT", "₹2.82 CRORE FROM 58,000 INVESTORS", "THEN DEBENTURES: 9 CRORE+ NEW SHARES"),
    4: ("IV · THE CHAIN", "YARN · CLOTH · POLYESTER · PETROCHEMICALS · CRUDE", "ONE MAJOR RAW MATERIAL: CRUDE OIL"),
    5: ("V · THE OTHER SIDE", "DIED 6 JULY 2002, AGED 69", "JUNE 2005: THE GROUP DIVIDED"),
    6: ("VI · WHAT TO COPY", "KNOW THE CHAIN · EARN TRUST · THINK IN SCALE", "NOT COPYABLE: THE LICENCE ERA · DEBT · FAMILY CONTROL"),
}
LEGEND = "THE THAAN · ONE BOLT, FROM YARN TO CRUDE · ONE SWATCH = ONE STATED UNIT · " + DISCLAIMER


# ======================================================================== THE STAGE 2 BLOCK (28 Dec 2026): chapters II-III
# Every on-screen string of chapters 2 and 3, computed from the blocks above and asserted. No new research: phrases that
# live only in the research file's docstring (copied verbatim into this file's docstring) are asserted against it.
import re as _re
_DOC = _re.sub(r"\s+", " ", __doc__)

# ---------------------------------------------------------------- 0. the line 6 fix (stage 2, job A)
# Line 6 now says "what Reliance calls India's largest private sector COMPANY": Reliance's own wording in its press-
# release boilerplate and factsheet (its annual report says "enterprise"). "Conglomerate" (the research's LEFT_OUT /
# STORY and stage 1's notes above: the header's TONE rule and CONGLOMERATE_SRC) had no dated Reliance page behind it, so
# line 6 was re-voiced alone (stage 2). The voice still only attributes it; it is never typed. The stage-1 notes above
# that say "conglomerate" are superseded by this one (the MODEL BLOCK and stage 1's asserts are left as they are).
LINE6_PHRASE = "India's largest private sector company"
COMPANY_SRC = "RELIANCE'S OWN DESCRIPTION OF ITSELF (PRESS RELEASES, FACTSHEET)"

# ---------------------------------------------------------------- 1. chapter II (lines 19-29)
# 2A the mill, the chain, backward integration
NARODA_YEAR_S = str(NARODA_YEAR)                                        # "1966" (lands on "nineteen sixty-six")
NARODA_NAME_S = "NARODA"
NARODA_NEAR_S = "NEAR AHMEDABAD, GUJARAT"                               # rule 4: never "NARODA, NEAR AHMEDABAD" in one string
assert NARODA_YEAR_S == "1966" and NARODA_S == NARODA_YEAR_S + " · " + NARODA_NAME_S + ", AHMEDABAD"
assert "Naroda" in NARODA_PLACE and "Gujarat" in NARODA_PLACE and "Naroda mill near Ahmedabad" in STORY
MILL_HEAD_S = "HIS FIRST MILL"
# THE CHAIN strip (items.ChainStrip): the first ticket's year is the return year exactly as RETURN_S gives it (never one
# year): "1957 OR 1958" with ACCOUNTS DIFFER as the ticket's fourth line. Size for every stage: 3560 x 480, gap 100.
CHAIN_S2 = [("1957 OR 1958", "YARN TRADING", "MUMBAI", "ACCOUNTS DIFFER")] + [tuple(c) for c in CHAIN_S[1:]]
assert CHAIN_S2[0][0] + " · " + CHAIN_S2[0][3] == RETURN_S and CHAIN_S2[1:] == [tuple(c) for c in CHAIN_S[1:]]
assert [c[1] for c in CHAIN_S2] == [c[1] for c in CHAIN_S]
CHAIN_HEAD_S = "THE CHAIN"
CHAIN_W, CHAIN_H, CHAIN_GAP = 3560, 480, 100
BIO_HEAD_S = "RELIANCE'S BIOGRAPHICAL NOTE · 2000-01"                  # SRC_BIO, short (printed with his speeches)
BIO_FOOT_S = "RECREATION · RELIANCE'S WORDS ONLY"
assert SRC_BIO.startswith("RELIANCE'S BIOGRAPHICAL NOTE") and SRC_BIO.endswith("2000-01")
assert Q_FIRST_STEP in _DOC and Q_WORLD_BANK in _DOC                    # [RIL-BIO], word for word
BACKWARD_HEAD_S = "BACKWARD INTEGRATION"
TWO_STEP_S = ("BOUGHT", "MADE")                                         # line 21 as a picture (an explanation, no figure)
# 2B the brand
VIMAL_S, ONLY_VIMAL_S = "VIMAL", "ONLY VIMAL"
assert "Vimal" in VIMAL and "'Only Vimal'" in VIMAL
BOLT_TICKET_NOTE = "ILLUSTRATION · THE BRAND NAME IN PLAIN TYPE, NO LOGO"
VIMAL_CLAIM_LINES = ("FIRST MAJOR", "RETAIL CHAIN", "IN THE COUNTRY")    # rule 4: three strings, never one
assert ("is also the " + " ".join(VIMAL_CLAIM_LINES).lower()) in _DOC    # [RIL-TEXT], Reliance's own claim
CLAIM_TAG_S = "RELIANCE'S CLAIM"
assert VIMAL_CLAIM_SRC.endswith("(RELIANCE'S CLAIM)")
# 2C the World Bank team
WB_YEAR_S, WB_TEAM_S = str(WORLD_BANK_YEAR), "WORLD BANK TECHNICAL TEAM"
assert WORLD_BANK_S == WB_YEAR_S + " · " + WB_TEAM_S and WB_YEAR_S == "1975"
ACCOUNT_TAG_S = "RELIANCE'S ACCOUNT"                                     # rule 4: line 24 says "by Reliance's account"
WB_CERT_S = "CERTIFIED THE RIL TEXTILE PLANT"                          # [RIL-BIO]: "certified that the RIL textile plant was"
assert "certified that the RIL textile plant was" in _DOC
# 2D the money question; VOA's sentence on lenders (VOA's spelling kept: "insitutions", sic)
MONEY_HEAD_S = "THE MONEY QUESTION"
MONEY_Q_S = ("HOW MUCH?", "FROM WHOM?")                                 # a picture: the plate shows "₹ ?" (no figure)
MONEY_PLATE_S = "₹ ?"
assert "insitutions" in Q_VOA_FUNDING and Q_VOA_FUNDING in _DOC
VOA_LINES_HEAD = "VOA · 7 JUL 2002"                                     # the clipping's dateline (rule 4: line 26 says
VOA_FOOT_S = "RECREATION · VOICE OF AMERICA'S WORDS (SIC)"              # "Voice of America"); the full name in its footer
assert SRC_VOA02 == "VOICE OF AMERICA · " + VOA_LINES_HEAD.split(" · ")[1]
# 2E the stock exchange: P02 + the Civic Address page (same speech as 1A / 1E)
CIVIC_HEAD_S = "CIVIC ADDRESS · 16 DEC 2000"                            # 1A / 1E's page header
BSE_PHOTO_S = "THE BSE TOWER TODAY"
P02_CREDIT_S = "PHOTO: NIYANTHA · CC BY 2.0"
# 2F to the public
PUBLIC_YEAR_S = str(IPO_YEAR)                                           # "1977"
PUBLIC_S = "TO THE PUBLIC"
PUBLIC_SUB_S = "A PUBLIC ISSUE OF SHARES"
PUBLIC_NOTE_S = "1977: RELIANCE'S BIOGRAPHICAL NOTE · A PLAIN CARD, NOT A CERTIFICATE OR PROSPECTUS"
assert PUBLIC_YEAR_S == "1977" and "In 1977, the company went public." in _DOC

# ---------------------------------------------------------------- 2. chapter III (lines 30-40)
# 3A the first issue, in his words (8 Apr 2002)
EGM_HEAD_S = "TO SHAREHOLDERS · 8 APR 2002"                             # SRC_EGM02 (not "his last": that is chapter V)
INVESTORS_S = "INVESTORS"
IPO_RAISED_FULL_S = rs(IPO_RAISED)                                      # "₹2,82,00,000"
assert IPO_RAISED_FULL_S == "₹2,82,00,000" and IPO_RAISED_S == "₹2.82 CRORE" and IPO_INVESTORS_S == "58,000"
AVG_EACH_S = f"≈ ₹{ipo_avg_per_investor:.0f} EACH"                      # "≈ ₹486 EACH" (rule 4: not ", ON AVERAGE" with it)
AVG_NOTE_S = f"AN AVERAGE · {COMPUTED}"
assert AVG_EACH_S == "≈ ₹486 EACH" and AVG_S.startswith(AVG_EACH_S) and ipo_avg_per_investor < 500   # "under ₹500"
CHALK_SUM_S = (f"{IPO_RAISED_FULL_S} ÷ {IPO_INVESTORS_S}", f"≈ ₹{ipo_avg_per_investor:.0f}")   # tailor's chalk on the cloth
assert abs(2_82_00_000 / 58_000 - 486.2) < 0.05
# 3B oversubscribed 7×, aged 44, valued ₹10 crore; Reliance's "equity cult"
OVERSUB_UNIT_S = "ONE SWATCH = ALL THE SHARES ON OFFER"
OVERSUB_N = OVERSUBSCRIBED
assert OVERSUB_N == 7 and OVERSUB_S == "OVERSUBSCRIBED 7×"
OVERSUB_LABELS = ("OFFERED", "ASKED FOR: ≈ 7×")
OVERSUB_NOTE_S = "ILLUSTRATION OF THE MULTIPLE · NO BIDS FIGURE"
OVERSUB_SRC_S = "RELIANCE, 'OUR HISTORY'"
assert "The issue is oversubscribed seven times" in _DOC
AGE_IPO_S2 = ("AGED", str(ipo_age))
AGE_LABEL_S = "HIS AGE · " + COMPUTED                                    # Nov 1977 - born 28 Dec 1932 (before his birthday)
assert " ".join(AGE_IPO_S2) == AGE_IPO_S
MCAP_1977_LABEL = "COMPANY VALUE · 1977"
MCAP_1977_SRC = "HIS WORDS · 8 APR 2002"
assert "market capitalisation of Rs. 10 crores in 1977" in _DOC
HIST_HEAD_S = "RELIANCE · 'OUR HISTORY' · RIL.COM"
HIST_FOOT_S = "RECREATION · RELIANCE'S WORDS ONLY"
HIST_TAG_S = "RELIANCE'S HISTORY"
assert Q_EQUITY_CULT_RIL in _DOC
# 3C convertible debentures; the conversions on one scale: ONE SWATCH = 10 LAKH SHARES
DEB_HEAD_S = "CONVERTIBLE DEBENTURE"
DEB_DEF_S = "= A LOAN THAT LATER TURNS INTO SHARES"
DEB_SLIP_S = ("A LOAN", "SHARES")                                       # the slip's two faces (ILLUSTRATION, plain card)
DEB_SLIP_NOTE = "ILLUSTRATION · A PLAIN SLIP, NOT A REAL DEBENTURE"
UNIT_SHARES = "ONE SWATCH = 10 LAKH SHARES"
SHARE_UNIT = 10 * LAKH
SW_SH_1977 = SHARES_MAY_1977 / SHARE_UNIT                               # 5.95 swatches
SW_SH_DEB = deb_shares / SHARE_UNIT                                     # 94.41 swatches
assert abs(SW_SH_1977 - 5.9511) < 1e-6 and abs(SW_SH_DEB - 94.408145) < 1e-6
assert round(SW_SH_1977) == 6 and round(SW_SH_DEB) == 94
SH_1977_LABEL, SH_1977_S, SH_1977_SW = "MAY 1977", f"{ind(SHARES_MAY_1977)} SHARES", f"≈ {round(SW_SH_1977)} SWATCHES"
assert SH_1977_S == "59,51,100 SHARES"
DEB_YEARS_S = "1980-88"
_deb_years = sorted(int(_re.search(r"(19\d\d)", k).group(1)) for k in DEBENTURE_CONVERSIONS)
assert (_deb_years[0], _deb_years[-1]) == (1980, 1988)
SH_DEB_LABEL, SH_DEB_S, SH_DEB_SW = "CONVERSIONS, " + DEB_YEARS_S, DEB_SHARES_S, f"≈ {round(SW_SH_DEB)} SWATCHES"
assert SH_DEB_S == "9,44,08,145 NEW SHARES"
DEB_MULT_BIG = f"≈ {deb_vs_1977:.0f}×"                                  # "≈ 16×" (the voice: "nearly sixteen times")
DEB_MULT_NOTE = f"A SHARE COUNT, NOT RUPEES · {COMPUTED}"
assert DEB_MULT_BIG == "≈ 16×" and 15.5 < deb_vs_1977 < 16 and abs(SW_SH_DEB / SW_SH_1977 - deb_vs_1977) < 1e-9
DEB_SRC_S = SRC_CAP                                                     # "RELIANCE, BUILD-UP OF EQUITY SHARE CAPITAL"
# 3D the open-ground meetings: numberless picture; both accounts in small type, attributed (no journalist named: CARE)
AGM_HEAD_S = "THE 1980s · MEETINGS ON OPEN GROUND"
AGM_PIC_NOTE = "ILLUSTRATION · NOT A HEADCOUNT"
AGM_S2 = ("20 MAY 1985, COOPERAGE GROUND: ABOUT 12,000 (A BIOGRAPHER'S BOOK, AS REPORTED)",
          "1986, CROSS MAIDAN: 30,000 (DA-IICT, A RELIANCE-FOUNDED INSTITUTE)")
AGM_DIFFER_S = "THE ACCOUNTS DIFFER ON THE YEAR AND THE CROWD"
assert AGM_ACCOUNTS["20 May 1985, Cooperage football ground"][0] == 12_000 and "12,000" in AGM_S2[0]
assert AGM_ACCOUNTS["1986, Cross Maidan"][0] == 30_000 and AGM_S2[1] == AGM_S[1]
assert "MCDONALD" not in " ".join(AGM_S2)                               # CARE: no journalist named on screen
# 3E trust and wealth: the Civic Address page; P03
Q_TRUST_LINES = ("Here, I developed the basic philosophy of my life.", "To win people's trust and to share wealth.")
assert " ".join(Q_TRUST_LINES) == Q_TRUST
DALAL_PHOTO_S = "DALAL STREET TODAY"
P03_CREDIT_S = "PHOTO: NIYANTHA · CC BY 2.0"
# 3F the chain again: link 3 still bought in
CHAIN_BOUGHT_S = "BOUGHT FROM OTHERS"
CHAIN_HIM_S = "HE MAKES THIS"
CHAIN_NEXT_S = "NEXT: MAKE THE YARN TOO"                                # IV, line 41: polyester filament yarn, 1982
assert CHAIN_S2[2][1] == "POLYESTER YARN" and CHAIN_S2[2][0] == "1982"

# ---------------------------------------------------------------- 3. payoffs (U2, U3): stage 1's, kept
assert PAYOFF[2][1] == "1966: THE NARODA MILL · THE VIMAL BRAND" and PAYOFF[3][1] == IPO_RAISED_S + " FROM 58,000 INVESTORS"
assert deb_shares > 9 * CRORE                                           # U3: "THEN DEBENTURES: 9 CRORE+ NEW SHARES"


# ======================================================================== THE STAGE 3 BLOCK (28 Dec 2026): chapters IV-V
# Every on-screen string of chapters 4 and 5, computed from the blocks above and asserted (the MODEL BLOCK, stage 1's FILM
# BLOCK and the stage-2 block are untouched). No new research: the few quotes added here live in the research file's
# docstring (copied verbatim into this file's docstring) and are asserted against it word for word. Rule 4 (never type 3+
# consecutive words the narrator says while they show) forced the splits noted beside the strings.

# ---------------------------------------------------------------- 1. chapter IV (lines 41-54)
# 4A Patalganga, 1982: polyester filament yarn (THE CHAIN, link 3); polyester <- petrochemicals
PAT_HEAD_S = "LINK 3 · YARN: MADE, NOT BOUGHT"                           # callback to 3F's BOUGHT FROM OTHERS
PAT_YEAR_S, PAT_NAME_S, PAT_STATE_S = CHAIN[2][0], "PATALGANGA", "MAHARASHTRA"
assert PAT_YEAR_S == "1982" == CHAIN_S2[2][0] and CHAIN[2][1] == "Patalganga, Maharashtra" and CHAIN_S2[2][2] == PAT_NAME_S
PAT_SRC_S = "RELIANCE: SET UP 1980-82"                                 # [RIL-HIST] "1980-82 Reliance sets up ..."
assert "1980-82 Reliance sets up its first petrochemicals and polyester filament yarn plant in Patalganga" in _DOC
POLY_LABELS = ("POLYESTER", "FILAMENT YARN")                            # rule 4: line 41 says "polyester filament yarn"
assert " ".join(POLY_LABELS).lower() == "polyester filament yarn" and "polyester filament yarn" in CHAIN[2][2]
MADE_FROM_S = "MADE FROM"                                                # line 42 as a picture: POLYESTER <- PETROCHEMICALS
PETCHEM_S = CHAIN_S2[3][1]
assert PETCHEM_S == "PETROCHEMICALS"
PAT_NEXT_S = "NEXT: MAKE THEM TOO"                                       # rule 4: never "THE NEXT LINK BACK"
# 4B Hazira, 1991 (link 4) on a stamped steel plate; delicensing (his 2001 words: the ONLY politics); 1996-97 (Reliance's claim)
HAZ_LINK_S, HAZ_YEAR_S, HAZ_NAME_S, HAZ_STATE_S = "LINK 4", CHAIN[3][0], "HAZIRA", "GUJARAT"
assert HAZ_YEAR_S == "1991" == CHAIN_S2[3][0] and CHAIN[3][1] == "Hazira, Gujarat" and CHAIN_S2[3][2] == HAZ_NAME_S
HAZ_PROD_S = PETCHEM_S                                                   # what Hazira made: the next link back
HAZ_SRC_S = "RELIANCE: COMMISSIONED 1991"
assert "1991 Reliance commissions the Hazira plant" in _DOC and "Commissioned in 1991" in _DOC
AGM01_HEAD_S = "27TH AGM · 15 JUN 2001"                                  # SRC_AGM01, short (a page header)
assert SRC_AGM01.endswith(AGM01_HEAD_S)
assert Q_DELICENSING in _DOC                                             # [DHA-AGM01], word for word
DELIC_TAG_S = "ALSO 1991"                                                # rule 4: line 44 says "That same year"
POLY97_YEAR_S = "1996-97"                                                # the voice: "By 1997"; Reliance: "Between 1996 - 97"
POLY97_CLAIM = ("WORLD'S LARGEST", "PRODUCER OF", "POLYESTER")           # rule 4: three strings, never one
assert ("becoming the " + " ".join(POLY97_CLAIM).lower() + ".") in _DOC and "Between 1996 - 97, completed" in _DOC
HAZ_COMPLEX_S = usd_b(HAZIRA_COMPLEX_USD) + " HAZIRA COMPLEX COMPLETED"  # "$2.5 BILLION HAZIRA COMPLEX COMPLETED"
assert HAZ_COMPLEX_S == "$2.5 BILLION HAZIRA COMPLEX COMPLETED" and "completed the $2.5 billion Hazira Complex" in _DOC
POLY97_SRC_S = "RELIANCE, DUBAI EXPO PAGE"
assert SRC_EXPO.startswith(POLY97_SRC_S) and POLY_1997_SRC.endswith("(RELIANCE'S CLAIM)")
POLY97_NOTE_S = usd_b(HAZIRA_COMPLEX_USD) + " HAZIRA COMPLEX · " + POLY97_SRC_S   # one note line (fits the station)
assert POLY97_NOTE_S == "$2.5 BILLION HAZIRA COMPLEX · RELIANCE, DUBAI EXPO PAGE"
# 4C one link left; Jamnagar, 27 million tonnes a year (a gauge on the pipe: the needle is a picture, 27 lands at once)
ONE_LEFT_S = "ONE LINK LEFT"                                             # rule 4: line 46 says "One link was left"
JAM_NAME_S, JAM_STATE_S = "JAMNAGAR", "GUJARAT"
assert CHAIN[4][1] == "Jamnagar, Gujarat" and CHAIN_S2[4][2] == JAM_NAME_S
JAM_27_S, JAM_UNIT_S = str(JAMNAGAR_2000["capacity_mtpa"]), "MILLION TONNES A YEAR"
assert JAM_27_S + " " + JAM_UNIT_S == JAMNAGAR_CAP_S and JAM_27_S == "27"
JAM_WHAT_S = ("A REFINERY", "RELIANCE PETROLEUM")                        # [DHA-AGM99] "Reliance Petroleum's (RPL) 27 million tonne
assert "Reliance Petroleum's (RPL) 27 million tonne grassroots refinery" in _DOC     # grassroots refinery"; plain type
JAM_SRC_S = "HIS STATEMENTS · JUN 1999, JUN 2000"                      # the capacity, in both
assert "capacity of 27 million tonnes per annum" in _DOC
GAUGE_NOTE_S = "THE GAUGE: AN ILLUSTRATION"
# 4D his 24 Jun 1999 page; the OPEN QUESTION of 1C paid off: CRUDE OIL (line 49)
AGM99_HEAD_S = "25TH AGM · 24 JUN 1999"
assert SRC_AGM99.endswith(AGM99_HEAD_S) and Q_CHAIN_PAYOFF in _DOC
Q_CHAIN_LINES = ("Commissioning of the refinery marks the completion of Reliance's presence across the entire vertical "
                 "integration chain - from oil & gas to textiles.", Q_FEEDSTOCK)
assert " ".join(Q_CHAIN_LINES) == Q_CHAIN_PAYOFF
LOOP_LABELS_S = ("OPEN QUESTION", "THE ONE RAW MATERIAL", "ANSWERED IN CHAPTER IV")   # 1C's labels, the same strings
assert LOOP_S[-1] == LOOP_LABELS_S[2]
ANSWER_TAG_S = "ANSWERED"
ANSWER_S = "CRUDE OIL"
assert Q_FEEDSTOCK.endswith("crude oil.") and CHAIN_S2[4][1].startswith(ANSWER_S)
ANSWER_SRC_S = "HIS STATEMENT · 24 JUN 1999"
# 4E Jamnagar complete (his 13 Jun 2000 page): ₹25,000 crore, less than 36 months (his words), over 25% (his claim); the
# chain complete, each link lit on its word (line 52)
AGM00_HEAD_S = "26TH AGM · 13 JUN 2000"
assert SRC_AGM00.endswith(AGM00_HEAD_S) and Q_JAMNAGAR in _DOC
JAM_DONE_HEAD_S = "JAMNAGAR · 2000"
JAM_COST_NUM_S, JAM_COST_UNIT_S = JAMNAGAR_COST_S.split(" ")              # "₹25,000", "CRORE"
assert JAM_COST_NUM_S == "₹25,000" and "Rs. 25,000 crore" in Q_JAMNAGAR
MONTHS_S = "LESS THAN 36 MONTHS"                                         # his words; the voice: "under three years"
assert MONTHS_S.lower() in Q_JAMNAGAR.lower() and JAMNAGAR_2000["months"] == "less than 36" and 36 / 12 == 3
MONTHS_NOTE_S = "HIS WORDS"
Q_SHARE_2000 = "accounting for over 25% of the country's total refining capacity"        # [DHA-AGM00] 13 Jun 2000
assert Q_SHARE_2000 in _DOC
SHARE_BIG_S, SHARE_REST_S = "OVER 25%", "OF THE COUNTRY'S TOTAL REFINING CAPACITY"       # his exact words, in caps
assert "accounting for " + (SHARE_BIG_S + " " + SHARE_REST_S).lower() == Q_SHARE_2000.lower()
assert JAMNAGAR_2000["share_of_india"] == 0.25                           # the voice: "over a quarter"
SHARE_TAG_S = "HIS CLAIM · 13 JUN 2000"
# 4F the shareholder ladder: ONE FIGURE = 58,000 SHAREHOLDERS (the 1977 investors); his 2000 phrase; his 2001 claim
Q_22LAKH = ("I attribute this success to the continued support of our 22 lakh strong family of Reliance shareholders.")
assert Q_22LAKH in _DOC and "22 lakh strong family of Reliance shareholders" in SHAREHOLDERS["Jun 2000"][1]
FIG_1977, FIG_2000, FIG_2002 = HOLDER_UNITS["1977"], HOLDER_UNITS["Jun 2000"], HOLDER_UNITS["Apr 2002"]
assert FIG_1977 == 1.0 and abs(FIG_2000 - 37.93) < 0.01 and abs(FIG_2002 - 60.34) < 0.01
RUNG_1977 = ("1977", IPO_INVESTORS_S)                                    # ("1977", "58,000")
RUNG_2000 = ("JUN 2000", HOLDERS_2000_S)                                 # ("JUN 2000", "22 LAKH")
RUNG_2002 = ("APR 2002", HOLDERS_2002_S)                                 # ("APR 2002", "OVER 35 LAKH")
FIG_2000_S = f"≈ {FIG_2000:.1f} FIGURES · {ind(SHAREHOLDERS['Jun 2000'][0])} ÷ {IPO_INVESTORS_S} · {COMPUTED}"
FIG_2002_S = f"≈ {FIG_2002:.1f} FIGURES · {ind(SHAREHOLDERS['Apr 2002'][0])} ÷ {IPO_INVESTORS_S} · {COMPUTED}"
assert FIG_2000_S.startswith("≈ 37.9 FIGURES · 22,00,000 ÷ 58,000") and FIG_2002_S.startswith("≈ 60.3 FIGURES · 35,00,000")
RUNG_GEOM = dict(s=66, px=72, py=78, rows=2)                             # one size and pitch for every rung (IV, V; VI may follow)
ONE_IN_FOUR_S = "1 IN 4"
ONE_IN_FOUR_TAG_S = "HIS CLAIM · 15 JUN 2001"
ONE_IN_FOUR_NOTE_S = "ILLUSTRATION OF HIS CLAIM"
assert Q_ONE_IN_FOUR.startswith("One out of every four investors") and Q_ONE_IN_FOUR in _DOC
# U4 refined (stage 3): stage 1's line ("YARN · CLOTH · POLYESTER · PETROCHEMICALS · CRUDE") shrank to 17 px caps on the
# ticket at the turn's zoom (0.62); a shorter line of the same meaning reads at 20 px+
assert PAYOFF[4][2] == "ONE MAJOR RAW MATERIAL: CRUDE OIL" and len(CHAIN_S2) == 5
PAYOFF[4] = ("IV · THE CHAIN", "FIVE LINKS: FROM YARN BACK TO CRUDE", "ONE MAJOR RAW MATERIAL: CRUDE OIL")

# ---------------------------------------------------------------- 2. chapter V (lines 55-63): CARE lines 58-62
# 5A April 2002, his last statement (the 8 Apr 2002 page, as 3A): over 400× (his words, nominal); the ladder to 60.3 figures
LAST_HEAD_S = "APRIL 2002 · HIS LAST STATEMENT"                          # rule 4: never "HIS LAST SHAREHOLDERS' MEETING"
assert SRC_EGM02.endswith("(HIS LAST)")
Q_SALES_2002 = "Sales have grown by over 400 times from Rs. 67 crores to Rs. 28,008 crores"   # [DHA-EGM02] 8 Apr 2002
assert Q_SALES_2002 in _DOC
SALES_MULT_S, SALES_RANGE_S = SALES_GROWTH_S.split(": ")                 # "OVER 400×", "₹67 CRORE TO ₹28,008 CRORE"
assert SALES_MULT_S == "OVER 400×" and SALES_RANGE_S == "₹67 CRORE TO ₹28,008 CRORE" and 28_008 / 67 > 400
assert AT_1977["sales_dha"] == 67 * CRORE
SALES_SRC_S = "HIS WORDS · 8 APR 2002"
MERGER_NOTE_S = "AFTER THE MERGER WITH RELIANCE PETROLEUM"               # [DHA-EGM02] the RPL merger meeting
assert "after the RPL merger" in SHAREHOLDERS["Apr 2002"][1] and 'merged company: "Over 35 lakh shareholders"' in _DOC
# 5B the Aden dream (the same statement); 1D's map echoed small
Q_DREAM_LINES = ("At that time, far away from my native shores in Gujarat,", Q_DREAM_PART)
assert " ".join(Q_DREAM_LINES) == Q_DREAM_ENERGY
MAP_NOTE_S = "SCHEMATIC MAP · AS IN CHAPTER I"
# 5C his death (CARE: plain type only; no pink, no movement, no portrait, no candle, no dimming, no sound effect)
DIED_CARD_S = ("DIED", DIED_S[0], DIED_S[1], "RELIANCE · REUTERS · VOA, JULY 2002")
assert DIED_CARD_S[1:3] == ("6 JULY 2002", "AGED 69") and DIED == "6 Jul 2002" and AGE_AT_DEATH == 69
# 5D the criticism: ONE attributed sentence (Reuters' obituary) and his reply (CARE: nothing else; no names; plain)
REU_HEAD_S = "REUTERS · 8 JUL 2002"
REU_FOOT_S = "RECREATION · REUTERS' WORDS ONLY"
assert SRC_REU02.endswith("8 JUL 2002") and Q_REUTERS_2002 in _DOC
REPLY_HEAD_S = "HIS REPLY"                                               # rule 4: line 60 says "dismissed the criticism"
REPLY_DATE_S = "REUTERS / VOA · JUL 2002"
REPLY_FOOT_S = "RECREATION · HIS WORDS, AS QUOTED"
assert Q_CONTROVERSY in _DOC and "price to be paid for success" in Q_VOA_DISMISSED
# 5E the June 2005 settlement (CARE: one dated fact; two plain columns; no arrows, no pink, nothing after 2005)
SPLIT_YEAR_S = SPLIT_S[0]                                                # "JUNE 2005"
SPLIT_HEAD_S = "THE SETTLEMENT"
SPLIT_BY_S = ("ANNOUNCED BY THEIR MOTHER", "KOKILABEN AMBANI")           # rule 4: two strings (line 61's words)
assert SPLIT_BY_S[1].title() in SPLIT["announced_by"] and SPLIT["date"].endswith("Jun 2005")
SPLIT_COLS = (("MUKESH", ("RELIANCE INDUSTRIES", "IPCL")),
              ("ANIL", ("RELIANCE INFOCOMM", "RELIANCE ENERGY", "RELIANCE CAPITAL")))
assert SPLIT_COLS[0][0] + ": " + ", ".join(SPLIT_COLS[0][1]) == SPLIT_S[1]
assert SPLIT_COLS[1][0] + ": " + ", ".join(SPLIT_COLS[1][1]) == SPLIT_S[2]
assert [c_.upper() for c_ in SPLIT["anil"]] == list(SPLIT_COLS[1][1]) and SPLIT["mukesh"][0].upper() == SPLIT_COLS[0][1][0]
SPLIT_NOTES = {"IPCL": "INDIAN PETROCHEMICALS CORP", "RELIANCE INFOCOMM": "TELECOM", "RELIANCE ENERGY": "POWER",
               "RELIANCE CAPITAL": "FINANCE"}
assert "(IPCL)" in SPLIT["mukesh"][1] and "telecom, power and finance companies" in CARE
SPLIT_SRC_S = SRC_REU05                                                  # "REUTERS · UPI · 18 JUN 2005"
# 5F 1A's desk returns small: what did it turn into? (a picture: a '?' ticket; the arrow out right)
DESK_HEAD_S = "THE DESK · MUMBAI, LATE 1950s"                            # 1A's header, the same words
DESK_MONTH_S = DESK_S + " A MONTH"                                       # "₹150 A MONTH"
NEXT_TICKET_S = CHAPTERS[6][2].split(" · ")[0]                           # "AFTER 2005"
assert DESK_MONTH_S == "₹150 A MONTH" and NEXT_TICKET_S == "AFTER 2005"
# U5 refined (stage 3): neutral, the ladder's result (no death date stamped with a flash, no criticism, no split)
PAYOFF[5] = ("V · THE OTHER SIDE", f"{IPO_INVESTORS_S} TO {HOLDERS_2002_S} SHAREHOLDERS",
             "1977-2002 · NEXT: WHAT IT TURNED INTO")
assert PAYOFF[5][1] == "58,000 TO OVER 35 LAKH SHAREHOLDERS"
assert not any(w_ in " ".join(PAYOFF[5]).upper() for w_ in ("DIED", "SPLIT", "DIVIDED", "REUTERS", "CRITIC", "FEUD"))


# ======================================================================== THE STAGE 4 BLOCK (28 Dec 2026): chapter VI, finale
# Every on-screen string of chapter 6 and the finale, computed from the blocks above and asserted (the MODEL BLOCK, stage
# 1's FILM BLOCK and the stage-2 / stage-3 blocks are untouched). No new research: phrases that live only in the research
# file's docstring (copied verbatim into this file's docstring) are asserted against it. Rule 4 (never type 3+ consecutive
# words the narrator says while they show) forced the splits and re-wordings noted beside the strings.

# ---------------------------------------------------------------- 1. chapter VI (lines 64-81)
# 6A after 2005 (5F's "?" ticket answered): three markings stencilled on the pipe, each sprayed on its word
AFTER_HEAD_S = NEXT_TICKET_S                                             # "AFTER 2005" (5F's ticket, chapter VI's sub)
assert AFTER_HEAD_S == "AFTER 2005"
FRESH_YEAR_S = "NOV 2006"
FRESH_NAME_S = "RELIANCE FRESH"                                          # rule 4: line 64 says "first Reliance Fresh store"
FRESH_SUB_S = "ITS FIRST STORE · HYDERABAD"
assert FRESH_S.startswith(FRESH_YEAR_S) and "FIRST RELIANCE FRESH STORE, HYDERABAD" in FRESH_S
assert FIRST_RETAIL_STORE == "Nov 2006, Hyderabad (Reliance Fresh)" and 'first Reliance Fresh store "In November 2006"' in _DOC
FRESH_SRC_S = "RELIANCE AGM · 19 JUN 2026"                               # [RIL-AGM49] (the 49th AGM)
JIO_YEAR_S, JIO_NAME_S = JIO_LAUNCH[-4:], "JIO"                          # "2016", plain type (no logo)
assert JIO_YEAR_S == "2016"
JIO_NUM_S, JIO_OVER_S = f"{Q2FY27['jio_subs_m']} MILLION", "OVER"        # the voice: "over five hundred and forty million"
JIO_NOTE_S = "SUBSCRIBERS · 30 SEP 2026"
assert JIO_S == f"OVER {JIO_NUM_S} SUBSCRIBERS · 30 SEP 2026" and 'Jio "over 542 million"' in _DOC
JIO_SRC_S = SRC_Q2FY27.replace(" RELEASE", "")                          # "RELIANCE RESULTS · 30 OCT 2026" (fits the column)
assert JIO_SRC_S == "RELIANCE RESULTS · 30 OCT 2026"
JAM_TODAY_HEAD_S = "JAMNAGAR TODAY"
JAM_TODAY_NUM_S = f"{JAMNAGAR_TODAY['mbpd']}"                            # "1.4"
JAM_TODAY_UNIT_S = "MILLION BARRELS PER DAY"                             # Reliance's own words; rule 4: line 66 says "a day"
assert JAM_TODAY_NUM_S == "1.4" and "with 1.4 million barrels per day (MMBPD)" in _DOC
JAM_CLAIM_TAG_S = "RELIANCE'S CLAIM"
JAM_CLAIM_S = ("WORLD'S LARGEST", "SINGLE-SITE", "REFINERY")              # rule 4: three strings (line 66's words)
assert "the largest and most complex single-site refinery in the world" in _DOC
JAM_CLAIM_SRC_S = SRC_REFINE                                             # "RELIANCE, REFINING PAGE · RIL.COM"
# 6B Reliance's own maths: ₹1,000 in the 1977 issue -> ₹56,88,750 (31 Mar 2025), in a merchant's account book (an
# ILLUSTRATION: the figures are Reliance's); past results (re-worded: rule 4, line 68 says the stock sentence)
LEDGER_HEAD_S = "RELIANCE'S OWN CALCULATION"                             # rule 4: line 67 says "Reliance's own maths"
LEDGER_ROWS = (("1977", "IN THE 1977 ISSUE", IPO_1000_S[0]),
               ("31 MAR 2025", "WORTH (INCL. JFS)", IPO_1000_S[1]))
assert IPO_1000_S == ("₹1,000", "₹56,88,750") and IPO_1000_VALUE["as_of"] == "31 Mar 2025"
LEDGER_FOOT_S = "ILLUSTRATION · AN ACCOUNT BOOK · THE FIGURES ARE RELIANCE'S"
IPO_NOTE_ROWS = ("RELIANCE'S OWN CALCULATION", "31 MAR 2025", "INCL. JIO FINANCIAL SERVICES SHARES",
                 "RELIANCE, DUBAI EXPO PAGE")
assert " · ".join(IPO_NOTE_ROWS[:3]) == IPO_1000_NOTE and SRC_EXPO.startswith(IPO_NOTE_ROWS[3])
assert "(including Jio Financial Services)" in _DOC and IPO_1000_VALUE["incl"] == "Jio Financial Services shares"
NOMINAL_ROWS = tuple(NOMINAL.split(" · "))                               # ("NOT ADJUSTED FOR INFLATION", "RUPEES OF EACH YEAR")
assert " · ".join(NOMINAL_ROWS) == NOMINAL and len(NOMINAL_ROWS) == 2
PAST_ROWS = ("PAST RESULTS ARE NO PROMISE OF FUTURE ONES", "NOT A RECOMMENDATION · " + NOT_ADVICE)
assert PAST_RESULTS.startswith("PAST RESULTS") and PAST_ROWS[1].endswith("FOR EDUCATION ONLY · NOT FINANCIAL ADVICE")
# 6C the ladder completed (ONE FIGURE = 58,000; the same figure size and pitch as 4F / 5A, laid in RUNG_GEOM's 2 rows with
# the labels above the rungs: 87.5 figures = 44 columns)
FIG_2026 = HOLDER_UNITS["30 Sep 2026"]
assert abs(FIG_2026 - 87.46) < 0.01 and FIG_2026 / FIG_1977 == shareholder_mult
RUNG_2026 = ("SEP 2026", HOLDERS_NOW_S)                                  # ("SEP 2026", "50,72,457")
FIG_2026_S = f"≈ {FIG_2026:.1f} FIGURES · {HOLDERS_NOW_S} ÷ {IPO_INVESTORS_S} · {COMPUTED}"
assert FIG_2026_S.startswith("≈ 87.5 FIGURES · 50,72,457 ÷ 58,000")
assert int(math.ceil(FIG_2026 / RUNG_GEOM["rows"])) == 44 and 44 * RUNG_GEOM["px"] < CHAIN_W
HOLDERS_MULT_BIG = f"≈ {shareholder_mult:.0f}×"                          # "≈ 87×" (the voice: "about eighty-seven times")
HOLDERS_MULT_SUB = f"THE {IPO_INVESTORS_S} OF 1977 · {COMPUTED}"
assert HOLDERS_MULT_S == f"{HOLDERS_MULT_BIG} {HOLDERS_MULT_SUB}"
LADDER_HEAD_S = "THE SHAREHOLDER LADDER"
# 6C' ISSUE VS ISSUE on the bare counter below row 6 (as 1B's field lies above row 1): ONE SWATCH = THE WHOLE 1977 ISSUE
SW_JPL_N = int(round(SW_JPL))                                            # 10,705 swatches
JPL_GRID = (104, 103)                                                    # 104 columns; the top row is short (a notch)
assert SW_JPL_N == 10_705 and JPL_GRID[0] * JPL_GRID[1] >= SW_JPL_N > JPL_GRID[0] * (JPL_GRID[1] - 1)
ISSUE_HEAD_S = "ISSUE VS ISSUE · ONE SCALE"
JPL_NAME_S, JPL_LISTED_S = "JIO PLATFORMS", "LISTED 28 OCT 2026"         # rule 4: line 70 says "Jio Platforms listed"
assert JPL_IPO["listed"] == "28 Oct 2026"
JPL_SRC_S = "RELIANCE · 30 OCT 2026"
JPL_SW_S = f"≈ {ind(round(SW_JPL, -2))} SWATCHES"                        # "≈ 10,700 SWATCHES"
JPL_CALC_S = f"= {JPL_GROSS_S} ÷ {IPO_RAISED_S} · {COMPUTED}"            # "= ₹30,188 CRORE ÷ ₹2.82 CRORE · COMPUTED"
assert JPL_SW_S == "≈ 10,700 SWATCHES" and JPL_MULT_S.startswith("≈ 10,700×")
ISSUE77_S = ("1977", "THE WHOLE ISSUE", "= ONE SWATCH")
# 6C'' Reliance's release of 30 Oct 2026, Mukesh Ambani's words as it quotes them (a RECREATION: the release's words only)
REL_HEAD_S = "RELIANCE RELEASE · 30 OCT 2026"
REL_FOOT_S = "RECREATION · THE RELEASE'S WORDS ONLY"
REL_WHO_S = "MUKESH AMBANI · AS QUOTED IN IT"
assert Q_EQUITY_CULT_2026 == Q_MUKESH_2026 and "the equity cult" in Q_EQUITY_CULT_2026
# 6D the market value on a log scale (a brass measuring rod: every mark x10; never a linear bar)
MCAP_HEAD_S = "MARKET VALUE"
MCAP_DATE_S = "AS OF 2 DEC 2026 · BUSINESS TODAY"
assert MCAP_NOTE == "MARKET VALUE · " + MCAP_DATE_S.split(" · ")[0] + " · " + SRC_BT26
MCAP_MULT_BIG = "≈ 1.8 LAKH ×"
MCAP_MULT_SUB = "THE ₹10 CRORE OF 1977"
assert MCAP_MULT_S.startswith(MCAP_MULT_BIG + " " + MCAP_MULT_SUB) and MCAP_1977_S == "₹10 CRORE"
ROD_TICKS = []                                                           # ₹10 crore x 10^k, k = 0..5
for k_ in range(6):
    v_ = MCAP_1977 * 10 ** k_
    lbl_ = f"₹{ind(v_ / CRORE)} CR" if v_ < LAKH_CRORE else f"₹{v_ / LAKH_CRORE:.0f} LAKH CR"
    ROD_TICKS.append((k_, lbl_))
assert [s_ for _, s_ in ROD_TICKS] == ["₹10 CR", "₹100 CR", "₹1,000 CR", "₹10,000 CR", "₹1 LAKH CR", "₹10 LAKH CR"]
ROD_END = math.log10(mcap_mult)                                          # 5.26 marks of x10 from 1977 to 2 Dec 2026
assert 5.26 < ROD_END < 5.27 and abs(10 ** ROD_END - 1_82_500) < 1e-6
ROD_HEAD_S = "A LOG SCALE · EACH MARK = ×10"
ROD_ENDS_S = ("1977", "2 DEC 2026")
# 6E what to copy: three tickets (rule 4: no ticket repeats 3+ spoken words of lines 74-77)
COPY_HEAD_S = CHAPTERS[6][1]                                             # "WHAT TO COPY"
LESSONS = (("1", "KNOW YOUR CHAIN", "CHAPTERS II AND IV"),
           ("2", "EARN TRUST, SHARE GAINS", "CHAPTER III"),
           ("3", "SCALE, LINK BY LINK", "CHAPTER IV"))
BEGAN_S, SOURCE_S = "HE BEGAN HERE", "THE SOURCE"                        # line 75: began in the middle -> toward the source
assert CHAIN_S2[0][1] == "YARN TRADING" and CHAIN_S2[4][1].startswith("CRUDE OIL")
# 6F what can't be copied (rule 4: never "WHAT YOU CAN'T COPY")
CANT_HEAD_S = "NOT COPYABLE"
LIMITS = ("THE LICENCE ERA", "BORROWED MONEY", "FAMILY CONTROL", "SURVIVORSHIP BIAS")
LICENCE_SUB_S = ("BEFORE 1991", "SEE CHAPTER IV")                        # line 44: licences scrapped from 1991 (the only politics)
DEBT_SUB_S = ("GROSS DEBT", "30 SEP 2026")
assert 'outstanding debt ₹384,952 crore' in _DOC and DEBT_S == "₹3.85 LAKH CRORE"
PROM_NUM_S = PROMOTER_S.split(" ")[2]                                    # "50.44%"
PROM_SUB_S = ("PROMOTER GROUP", "30 SEP 2026")
assert PROM_NUM_S == "50.44%" and "promoter group 50.44%" in _DOC
CANT_SRC_S = ("SOURCES: " + SRC_Q2FY27.replace(" RELEASE · ", ", ") + " (DEBT) · " + SRC_SHP.replace("RELIANCE ", "")
              .replace(" · ", ", "))
assert CANT_SRC_S == "SOURCES: RELIANCE RESULTS, 30 OCT 2026 (DEBT) · SHAREHOLDING FILING, 30 SEP 2026"
SURV_NOTE_S = "ILLUSTRATION"
SURV_LBL_S = ("ONE TOLD", "MANY UNTOLD")                                 # rule 4: line 81 says "this story is told"
# ---------------------------------------------------------------- 2. the finale (lines 82-83) and U6
# U6 refined: stage 1's lines read under 20 px caps on the ticket at the turn's zoom (as U4's did); shorter, same meaning
PAYOFF[6] = ("VI · WHAT TO COPY", "COPY: KNOW THE CHAIN, EARN TRUST", "NOT: THE LICENCE ERA, DEBT, CONTROL")
assert all(len(s_) <= 36 for s_ in PAYOFF[6][1:])
END_PLATE_S = DESK_S                                                     # "₹150" + the table-and-chair pictogram (1A's desk
assert END_PLATE_S == "₹150"                                             # card, line 82; "A MONTH" is the voice's: rule 4)
CLOSE_ROWS = (NOT_ADVICE, NOT_AFFILIATED)                                # the closing rows under the counter
assert " · ".join(CLOSE_ROWS) == DISCLAIMER


# ======================================================================== (later stages: add your blocks ABOVE this line)
if __name__ == "__main__":
    print("L032_dhirubhai facts: every assert passed.")
    print(f"hook: desk {DESK_S} a month (his words, {SRC_CIVIC}); FY2025-26 {REV_CR_S} {REV_USD_S}")
    print(f"1B: 1977 sales {SALES_1977_S} = one swatch; FY2025-26 = {SW_FY26_S} ({SW_FY26:,.1f}); grid {SW_GRID}")
    print(f"III: {IPO_RAISED_S} from {IPO_INVESTORS_S} investors, {AVG_S}; {OVERSUB_S}; {AGE_IPO_S}; worth {MCAP_1977_S}; "
          f"debentures {DEB_SHARES_S} {DEB_MULT_S}")
    print(f"IV: Jamnagar {JAMNAGAR_CAP_S}, {JAMNAGAR_COST_S}; VI: holders {HOLDERS_NOW_S} {HOLDERS_MULT_S}; JPL {JPL_GROSS_S} "
          f"{JPL_MULT_S}; market value {MCAP_S} ({MCAP_USD_S}); {MCAP_MULT_S}; debt {DEBT_S}")
    for n, c in CHAPTERS.items():
        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))
