r"""L040_amul facts: HOW DID AMUL START? 250 LITRES A DAY TO 3.1 CRORE LITRES (16:9 long film, 1920x1080; airs Fri 5 Feb 2027,
23:30 IST). Pillar: business. Currency INR (lakh / crore). India audience first; global viewers welcome.

THIS FILE = (1) the research file's docstring VERBATIM (every source tag: [AMULDAIRY-HIST], [GCMMF-FY26], [NDDB-OF] ...), then
(2) THE MODEL BLOCK: pipeline/specs/L040_amul_research.py lines 263-807 copied VERBATIM (constants, source comments, derived
values, TRUE_SCALE, every assert, TITLE_IDEA / TITLE_ALTERNATES, TIME_SENSITIVE, LEFT_OUT, CARE, STORY, PHOTOS). LATER STAGES
NEVER CHANGE IT. Then (3) the stage-1 FILM BLOCK: every on-screen string and spoken figure of the film, computed from the MODEL
BLOCK and asserted (no new research). Later stages add their own blocks at the END (above the "later stages" line) with
insert_block40_sN.py, and never re-run assemble_facts40.py. `python3 films/L040_amul/facts.py` re-runs every assert.

CARE (short form; the full text is the MODEL BLOCK's CARE / LEFT_OUT): NO POLITICS (no minister, party, CM, President or PM; "the
government" of Bombay / of India with dates; the leaders who called the Samarkha meeting, who laid the 1954 stone, who opened the
plant, the 1964 visit: OUT). Tribhuvandas Patel = founding chairman (role only). Verghese Kurien = "an engineer who became the
union's general manager" (roles and dates). H. M. Dalaya = dairy technologist. Living people by role and their own published words.
NO HERO WORSHIP, no honorifics; many hands. FOLKLORE OUT. "about 250 litres" (never 247); "two village societies when it began
pasteurising in June 1948"; GCMMF's founding turnover Rs 121 crore with its source; "first in the world" only as "Amul says".
THE DATE RULE: every "today" figure carries its date and source ON SCREEN (SRC_FY26, SRC_BAHS, SRC_80, SRC_WEB). THE RUPEE SHARE
always attributed ("GCMMF says ... 11 Nov 2026"; its own figure, not an audit). DIFFERENT MEASURES labelled, never joined: litres
vs tonnes; availability vs consumption; GCMMF's own sales vs the Amul brand's; FAO 22% vs DAHD 25%. Money nominal unless COMPUTED.
NO INVESTMENT ANGLE ("For education only"; a co-operative, not listed). No Amul logo, mascot or ads; no portraits; drawn cans
generic. A RECREATION card quotes only words in this file.

======================================== THE RESEARCH FILE'S DOCSTRING (VERBATIM) ====================================
Research for long film L040_amul (7-9 min, airs Fri 5 Feb 2027, 23:30 IST). Fact base only: no script. Pillar: business.

New topic: the history and business model of Amul, India's milk co-operative, explained plainly. Kaira (Kheda) district farmers
around Anand sold milk through contractors to a private dairy (Polson) that supplied the Bombay Milk Scheme (1945); after a
farmers' meeting at Samarkha (4 Jan 1946) and a 15-day milk strike, the Kaira District Co-operative Milk Producers' Union was
registered on 14 Dec 1946; it began pasteurising in June 1948 with two village societies and about 250 litres a day. Winter
buffalo milk (2.5x the summer yield) swamped the city market, so a Rs 50 lakh plant making powder and butter from buffalo milk
opened on 31 Oct 1955 (H. M. Dalaya's spray-drying of buffalo milk); the brand Amul followed. The three-tier "Anand pattern"
(village society -> district union -> state federation; GCMMF, 1973, six unions) was copied nationally by NDDB (1965) through
Operation Flood (1970-1996), financed first by selling donated EEC milk powder and butter oil, later also by World Bank loans.
India's milk rose from 21.2 million tonnes (1968-69) to 253.81 million tonnes (2025-26). Amul today (FY2025-26, released 5 Apr
2026): GCMMF sales Rs 73,450 crore, Amul brand over Rs 1 lakh crore, 3.6 million farmers, 31 million litres a day, 18 unions.
The script and film agents must use these figures and must not go beyond them. Researched 2026-12-31 (UTC). For education only.
Not investment advice (Amul/GCMMF is a co-operative, not a listed company: there is no share to buy).

Related films (go deeper, do not repeat):
  098_amul (Short, aired 23 Dec 2026, "Amul Business Model: Do Farmers Get ₹80 of ₹100?", remake of 049_amul). It used: Amul
          says farmers get about Rs 80-85 of every Rs 100 (Jayen Mehta, Rural Voice, 25 Jun 2022) vs "about a third" elsewhere;
          3.6 million farmers; village co-operatives collect, 18 district unions process, one federation sells; Amul brand
          turnover topped Rs 1 lakh crore in FY2025-26 (from Rs 90,000 crore); GCMMF's own sales Rs 73,450 crore; 31 million
          litres a day; ~$10.7 billion at Rs 93.44/$ (18 Nov 2026); lesson "a thin margin on huge volume can build a giant";
          drawn jugs (80 vs 33) and 36 milk cans (1 can = 100,000 farmers). NO NEWER full-year figures exist (FY2026-27 results
          are due about April 2027, after airing), so the long film re-uses the FY2025-26 facts only briefly, in chapter 5, and
          spends its time on what the Short did not have: the 1946-1955 story, the mechanism, Operation Flood, the scale over
          decades, and the limits. Do NOT reuse the Short's jug and can drawings, its "about a third elsewhere" bar, or its lesson
          line word for word. Its rupee-share claim is updated here to GCMMF's own dated 11 Nov 2026 statement ("80%").
  L038_maruti_800 (another India institution's history): copy its CARE habits (many hands, roles and dates, dated "today"
          figures, labelled measures). L035_infosys and L032_dhirubhai: tone models (product and mechanism first, no hero).
Analytics [ANALYTICS] (docs/analytics/2026-12-30.md): YouTube search = 35% of views (up from 9%); searchable question-style titles
get found; India company stories pull views; the Amul Short drew 23 views in the week; long films get almost no impressions on
their own - set the 098_amul Short's "Related video" to this film once it is public (owner action, Studio only).

Units: Rs; 1 lakh = 1e5, 1 crore = 1e7, 1 lakh crore = 1e12. Indian fiscal years run April-March ("FY2025-26" = Apr 2025 - Mar
2026). Milk: litres (co-operative figures) vs tonnes (national statistics); 1 litre of milk weighs about 1.03 kg (used only for
the one COMPUTED share-of-India line, labelled approximate). Money is NOMINAL rupees of its year unless a line says COMPUTED
(adjusted with India's CPI from the World Bank).
READ     = opened today (31 Dec 2026) and read there in full text (Amul Dairy / amul.com pages, NDDB pages, PIB pages and PDF,
           DD News, DeshGujarat, Dairy Industries International, UNI/OneIndia, The India Forum, The Tribune, World Bank documents
           and data API, FAO page).
READ*    = read through a page-reading tool that returns short quotes/summaries (Wikimedia Commons file pages).
SECOND   = seen only second-hand: a search-result snippet, or a page that refused automated reading. Never on screen as fact
           without its label; better left out.
COMPUTED = arithmetic here from READ figures (asserted below).
Refused or unreachable today: business-standard.com (403: every BS article is SECOND), amul.com/files/pdf press releases (403),
the old amul.com /m/... pages including the AGM chairman's speeches (404 since the site was rebuilt), web.archive.org (connection
reset), dahd.gov.in BAHS PDFs (404 after the site moved; BAHS figures were read via DD News, PIB and NDDB instead), oecd.org (403:
OECD-FAO Outlook not read), ieg.worldbankgroup.org (bot page: the World Bank precis was read from documents.worldbank.org instead),
FAOSTAT API (401), api.openverse.org (403/429 all day), Wikimedia Commons API (429 after one call; category pages read slowly as
HTML, file pages through the page tool). Kurien's memoir "I Too Had a Dream" (2005) was NOT read; only a 2005 review quoting it.

Sources (tag, date, what was taken):
  [AMULDAIRY-HIST] Kaira District Co-operative Milk Producers' Union (Amul Dairy), "History" page, amuldairy.com/history.php, undated.
          READ. Farmers' income from buffaloes "undependable"; milk marketing "controlled by contractors and middlemen"; "the
          Government of Bombay started the Bombay Milk Scheme in 1945. Milk had to be transported 427 kilometers, from Anand to
          Bombay"; the government's agreement with "Polsons Limited"; "No one had taken the trouble to fix the price of milk to be
          paid to the producers."; meeting "in Samarkha village on January 4, 1946" (called by a political leader - name LEFT OUT);
          "The farmers called a 'milk strike'. It lasted 15 days. Not a drop of milk was sold to the milk merchants."; the Bombay
          milk commissioner "accepted the farmers' demand"; "It was formally registered on December 14, 1946."; "The Union began
          pasteurizing milk in June 1948, for the Bombay Milk Scheme - just a handful of farmers in two village co-operative
          societies producing about 250 liters a day."; "By the end of 1948, 432 farmers had joined village societies, and the
          quantity of milk handled by the Union had increased to 5000 liters a day."; winter "when buffaloes yielded an average of
          2.5 times their summer yield"; "by 1953, the farmer-members had no regular market for the extra milk produced in winter";
          help from "UNICEF and assistance from the Government of New Zealand under the Colombo Plan. Technical aid was provided by
          F.A.O."; "A Rs.50 - lakh factory to process milk powder and butter"; foundation stone 15 Nov 1954; "completed by October
          31, 1955" (who laid the stone and who opened it: LEFT OUT - politics); "the products were made processing buffalo milk
          for the first time in the world" (AMUL'S claim - attribute); "The word 'Amul' is derived from Sanskrit word 'Amulya'
          which means 'priceless'"; cheese and baby food from buffalo milk "in the subsequent years" (no year); 1964 cattle feed
          plant; "1965 The National Dairy Development Board (NDDB) was established at Anand".
  [AMULDAIRY-FAQ] Amul Dairy, plant-visit page with FAQ, amuldairy.com/dairyvisit.php. READ. "It was registered on 14th December 1946
          under Section 10 of Bombay Act VII of 1925."; processing capacity "30 lakh litre per day"; "Approx 1225 DCS & 200 Plus BMCs
          with 6.34 lakhs members ... of Gujarat Region only"; a new village society must show it can procure "minimum 350 litres of
          milk daily". (Its counts differ from [AMULDAIRY-OVERVIEW]: different dates/scope - use the overview, labelled.)
  [AMULDAIRY-OVERVIEW] Amul Dairy, "Overview", amuldairy.com/overview.php. READ. Producer members 7,27,846; village DCS 1,260; milk
          handling capacity 8.4 million litres/day; milk collection (daily average) 4.84 million litres; sales turnover Rs million
          2004-05 6,000 ... 2024-25 140,988, 2025-26 151,135 (US$ 1,619 million); "There are, in all, 18 District Co-operative Milk
          Producers' Unions federated to Gujarat Co-operative Milk Marketing Federation Limited". (Undated except the turnover rows.)
  [AMULDAIRY-PEOPLE] Amul Dairy leadership pages: dr_kurien.php, t_k_patel.php, hm_dalaya.php. READ. Kurien: Michigan State University
          master's (mechanical engineering, dairy engineering minor) 1948; "He arrived in Anand on Friday, the 13th May 1949" to a
          Government Creamery to serve his bond; stayed at Tribhuvandas Patel's request; "Executive Head of Kaira Union in 1950,
          Founder Chairman of National Dairy Development Board from 1965 to 1998, the Gujarat Co-operative Milk Marketing Federation
          Ltd, from 1973 to 2006 and the Institute of Rural Management from 1979 to 2006"; OF "investment of Rs. 1700 crores spread
          across 25 years". Tribhuvandas K Patel "1903-1994", "Founder Chairman"; "established Kaira District Co-operative Milk
          Producers' Union Limited on 14th December 1946"; insisted each village co-operative be "open to all milk producers in the
          village regardless of caste, creed or community" and on "'one man one vote'". H. M. Dalaya "1921-2004"; buffalo milk
          "considered unsuitable for spray-drying due to its high fat content"; "the world's first buffalo milk spray-dryer" (Amul's
          claim), "installed at Amul Dairy in 1955, enabled Amul to accept milk year-round, stabilize prices, and expand markets";
          later infant milk food and cheese from buffalo milk. (The pages' praise words are NOT used.)
  [AMULDAIRY-BUTTERGIRL] Amul Dairy page reproducing (edited) Mini Varma, The Asian Age, 3 Mar 1996. READ. The Amul girl campaign
          began in 1966 when Sylvester daCunha's agency ASP took the Amul butter account. (Words only - the mascot is never drawn.)
  [AMUL-WEB] amul.com "Our Legacy" / "Our Co-operative" pages (text in the site's script bundle), read 31 Dec 2026, undated. READ.
          "the Kaira District Co-operative Milk Producers Union Ltd. in 1946 which is now popularly known as the Amul Dairy";
          "3.6 million Producer members"; "18,600 Village Dairy Co-operatives"; "35 million litres/ day Milk procured"; "10,000 MTs/
          day Cattle feed manufactured"; "80% of every rupee spent by consumers goes back to dairy farmers"; "100% Digital
          transactions made to 3.6 million dairy farmers". (Its "3.6 million women farmers" line contradicts the total - NOT used.)
  [NDDB-MOVEMENT] NDDB, "Cooperative Dairying Movement", nddb.coop/farmer/dairying/movement. READ. Bombay municipal milk scheme
          "in November, 1945", milk from Kaira "at a distance of about 400 Km"; it "purchased a fixed quantum of milk from Polson
          Limited, a private enterprise at Anand"; "In 1946, the government of Bombay State took over" (the Bombay Milk Scheme) and
          "awarded a monopoly right for procuring milk in Kaira District to Polson"; "AMUL (Anand Milk Union Limited)"; "The AMUL
          cooperative movement began with organisation of two village level dairy cooperatives in June 1946. With five dairy
          cooperatives as its members, AMUL got registered in December 1946." (Conflicts with [AMULDAIRY-HIST] on societies - see
          CARE.) Anand pattern features: year-round market, elected governance, professional management, equitable profit sharing.
  [NDDB-PATTERN] NDDB, "The Anand Pattern", nddb.coop/about/genesis/pattern. READ. "Any producer can become a DCS member by buying a
          share and committing to sell milk only to the society. Each DCS has a milk collection centre where members take milk every
          day. Each member's milk is tested for quality with payments based on the percentage of fat and SNF. At the end of each
          year, a portion of the DCS profits is used to pay each member a patronage bonus based on the quantity of milk poured."; the
          union "is owned by dairy cooperative societies", buys all their milk, processes and markets it, provides feed, veterinary
          care and AI; the state federation markets the member unions' milk and products; "professionals are accountable to leaders
          elected by producers".
  [NDDB-OF] NDDB, "Operation Flood", nddb.coop/about/genesis/flood. READ. "Launched in 1970"; "A National Milk Grid links milk
          producers throughout India with consumers in over 700 towns and cities"; "Phase I (1970-1980) was financed by the sale of
          skimmed milk powder and butter oil gifted by the European Union then EEC through the World Food Programme"; linked "18 of
          India's premier milksheds" with Delhi, Mumbai, Kolkata and Chennai; "Phase II (1981-85) increased the milksheds from 18 to
          136; 290 urban markets"; "By the end of 1985, a self-sustaining system of 43,000 village cooperatives covering 4.25
          million milk producers"; "Domestic milk powder production increased from 22,000 tons in the pre-project year to 140,000
          tons by 1989"; "Phase III (1985-1996)" added "30,000 new dairy cooperatives to the 42,000 existing"; "Milksheds peaked to
          173 in 1988-89".
  [NDDB-GENESIS] NDDB, "Genesis", nddb.coop/about/genesis. READ. OF "a programme extending over 26 years" that "used World Bank loan";
          third phase completed 1996; "As of March 2019, India's 1,90,500 village dairy cooperatives affiliated to 245 milk unions &
          marketing dairies and 22 federations & apex bodies procured on an average 508 Lakh kg of milk every day. 16.9 million
          farmers are currently members".  [NDDB-CONST] NDDB constitution page: first a registered society; NDDB Act 1987, in force
          12 Oct 1987, "institution of national importance". READ.
  [NDDB-STATS] NDDB statistics, "Milk production and per capita availability of milk in India" (source: Basic Animal Husbandry
          Statistics, DAHD), nddb.coop/information/stats/milkprodindia. READ. Million tonnes / g per day: 1991-92 55.6/178; 1995-96
          66.2/195; 2000-01 80.6/217; 2010-11 121.8/281; 2014-15 146.3/322; 2020-21 210.0/427; 2022-23 230.6/459; 2023-24 239.3/471.
  [PIB-2022] PIB feature "Milk Production in India: The Journey of India's Dairy Sector", 7 Sep 2022 (pib.gov.in/FeaturesDeatils.aspx?
          NoteId=151137). READ. Milk growth 1.64% a year in the first decade after independence, 1.15% in the 1960s; "In 1950-51, per
          capita consumption of milk in the country was only 124 grams per day. By 1970, this figure had dropped to 107 grams per
          day"; NDDB "created in 1965"; OF phases I (1970-1980), II (1981-1985), III (1985-1996) "led to a total of 73,000"; "Milk
          production in 1950-51 stood at merely 17 Million Tonnes (MT). In 1968-69, prior to the launch of Operation Flood, milk
          production was only 21.2 MT which increased to 30.4 MT by 1979-80 and 51.4 MT by 1989-90."; 210 MT in 2020-21; "It also
          ended India's dependence on imported milk solids." (Its naming of a former Prime Minister: LEFT OUT.)
  [PIB-2024] PIB, "National Milk Day: Celebrating India's White Revolution", 25 Nov 2024 (PRID=2077029). READ. Kurien "Born on November
          26, 1921, in Kozhikode, Kerala"; "World's largest producer of milk since 1998 and at present contributing 25 percent";
          2022-23 230.58 MT, 459 g/day.
  [PIB-2025] PIB backgrounder "National Milk Day: Honouring the White Revolution", 25 Nov 2025 (static.pib.gov.in .../doc20251125706201
          .pdf). READ. India "had a milk shortage and was dependent on imports during the 1950s and 1960s"; Amul "network of 3.6
          million farmer members, 18,000 village societies, and 18 district unions, it collects nearly 30 million litres of milk
          every day"; 2024-25 turnover "surpassed Rs.90,000 crore"; women "more than 65 percent" of producers; national: "22 milk
          federations, 241 district unions, 28 marketing dairies, and 25 Milk Producer Organisations". (Its "124 grams to 471 grams"
          for 2014-15 -> 2023-24 is a misprint: NDDB/BAHS give 322 g in 2014-15 - NOT used.)
  [DAHD-YER-2026] DD News, "India's Milk Production Reaches 253.81 Million Tonnes, Retains World's Top Position", 16 Dec 2026 (DAHD
          year-end review 2026). READ. "India's milk production reached 253.81 million tonnes in 2025-26"; "India accounts for 25 per
          cent of global milk production"; "+73.5 per cent over the past 12 years, rising from 146.31 million tonnes in 2014-15";
          "Per capita milk availability stood at 492 grams per day in 2025-26, compared with the global average of 333 grams."
  [DD-BAHS-2026] DD News, "India Produces 253.81 Million Tonnes of Milk in 2025-26: BAHS Report", 26 Nov 2026. READ. BAHS 2026 released
          on National Milk Day; based on the Integrated Sample Survey 1 Mar 2025 - 28 Feb 2026. (Ministers' remarks: LEFT OUT.)
  [PE-2026] The Policy Edge, "India's Milk Output Reaches 253.81 Million Tonnes in 2025-26 as Annual Growth Slows to 2.4%", 16 Dec
          2026. READ. "up 2.4% from 247.87 million tonnes in 2024-25"; growth "slowed from 3.58% in 2024-25 to 2.40%", lower in each
          of the past four years; BAHS 2026 records a 19.3% fall in area under fodder crops, 7.80 -> 6.30 million hectares (2019-20
          to 2024-25).
  [FAO-GATEWAY] FAO, Gateway to dairy production and products, "Milk production" (fao.org/dairy-production-products/production/
          milk-production/en), undated page. READ. "world milk production has increased by more than 77 percent, from 524 million
          tonnes in 1992 to 930 million tonnes in 2022. India is the world's largest milk producer, with 22 percent of global
          production, followed by the United States of America, Pakistan, China and Brazil."
  [GCMMF-FY26] GCMMF statement, Anand, 5 Apr 2026, as published by DeshGujarat (5 Apr 2026, deshgujarat.com/2026/04/05/...) and Dairy
          Industries International (7 Apr 2026). READ. "the Amul brand turnover crossed the ₹1 Lakh Crore mark for the financial
          year 2025-26. The total un-duplicated revenue of the Amul brand has increased by 11% over a base of Rs. 90,000 crores in
          2024-25."; GCMMF "registered a sales turnover of ₹73,450 Crore, marking 11.4% increase over Rs 65,911 Crore"; "more than
          1,200 product packs"; "3.6 million farmers"; "across 50+ countries"; "It collects 31 million Liters of milk every day and
          distributes annually over 24 billion packs"; (DII) "The federation, along with its 18 member district cooperatives";
          chairman Ashokbhai Chaudhary: "the tireless hard work of our 3.6 million dairy farmers". ("largest FMCG organization in
          India" and "world's largest farmer-owned dairy cooperative" are GCMMF's own claims - attribute if used.)
  [GCMMF-AGM50] GCMMF 50th AGM statement, 28 Sep 2024, via DeshGujarat (28 Sep 2024) and Indian Cooperative (30 Sep 2024). READ.
          FY2023-24 turnover "Rs. 59,545 Crores (USD 7 Billion)" (+8%; PTI also reported Rs 59,445 crore); "group turnover of Brand
          Amul reached Rs. 80,000 crores (USD 10 billion) in 2023-24 from Rs 72,000 Crores (USD 9 billion) in 2022-23"; "36 lakhs
          farmers across 18,600 villages of Gujarat and 18 member Unions procure 300 Lakhs litres of milk per day". (Thanks to
          named politicians: LEFT OUT.)
  [GCMMF-AGM49] GCMMF 49th AGM statement, 19 Aug 2023, via DeshGujarat. READ. "Founded in 1973 with just six Member Unions and a
          turnover of Rs. 121 crores, today, GCMMF has 18 Member Unions within Gujarat, collecting more than 3 crore litres of milk
          per day and achieving a group turnover of Rs. 72,000 crores"; "a brand truly owned by 36 lakh dairy farmers"; "present in
          50+ countries". (The six founders' names: LEFT OUT - several later held political office; say "six district unions".)
  [GCMMF-AGM48] GCMMF 48th AGM statement, 19 Jul 2022, via DeshGujarat. READ. Group turnover Rs 61,000 crore in 2021-22; "Over the last
          12 years, our milk procurement has increased by a phenomenal 190%" and the procurement price "increased by 143%" (GCMMF's
          own claims).
  [GCMMF-AGM41] GCMMF 41st AGM, 14 May 2015, via DeshGujarat. READ. Turnover Rs 8,005 crore (2009-10) -> Rs 20,733 crore (2014-15);
          group (Amul brand, un-duplicated) Rs 29,000 crore; procurement +65% and procurement price +75% in five years (GCMMF).
  [GCMMF-PRICE-NOV26] DeshGujarat, "Amul Hikes Milk Prices by Up to ₹4 Per Litre", 11 Nov 2026. READ. From 12 Nov 2026 Amul Taaza
          (3% fat) +Rs 2 to Rs 62 a litre ("3.3%"), Amul Gold (6% fat) +Rs 4 to Rs 80 ("5.5%"; COMPUTED 4/76 = 5.3%); cause given:
          costs of green and dry fodder, cattle feed ingredients (oilcake, maize, molasses), packaging film and fuel, and "deficient
          and erratic rainfall"; member unions raised farmer prices "by 4% to 5% over the past year"; "Under the Amul cooperative
          structure, 80% of the revenue generated from consumers is returned to its 3.6 million (36 lakh) milk producers."; first
          hike since May 2026.
  [DG-FAT-DEC26] DeshGujarat, "Amul hikes pay for milk producers by Rs. 20 per Kg fat", 2 Dec 2026. READ. Amul Dairy (Kaira union) from
          1 Dec 2026: Rs 875 -> Rs 895 per kg of fat; cattle feed 70 kg bag Rs 1,720 -> Rs 1,920, 50 kg bag Rs 1,245 -> Rs 1,390
          (whose feed is not stated - say "cattle feed prices, as reported").
  [KURIEN-WB-2004] Verghese Kurien, "India's Milk Revolution - Investing in Rural Producer Organizations", case study for the World
          Bank conference "Scaling Up Poverty Reduction", Shanghai, May 2004 (documents1.worldbank.org ... 308270IN0Milk...pdf). READ
          (24-page PDF). KURIEN'S OWN PUBLISHED WORDS. Polson "a private dairy at Anand established in 1929"; "The milk producers went
          on strike, refusing to supply milk to Polsons."; Kurien posted to the government creamery at Anand in May 1949; "At that
          time, only two village milk cooperatives were involved"; "The Kaira Union began with a clear goal, to ensure that its
          producer members received the highest possible share of the consumers' rupee."; "The focus was on production by the
          masses, not mass production."; "Decisions are taken on the basis of one member exercising one vote."; GCMMF "established in
          1973 to jointly market"; GCMMF 2002-03 turnover "over Rs.2700 crores"; OF Phase III with "US$360 million from the World
          Bank"; Table 2 (OF): Phase I July 1970 - March 1981, Rs 116.5 crore, 13.3 thousand DCS, 17.5 lakh members, 2.56 million kg/
          day; Phase II Oct 1979 - Mar 1985, Rs 277.2 crore, 34.5 thousand, 36.3 lakh, 5.78; Phase III Apr 1985 - Mar 1996, Rs
          1,303.1 crore, 72.5 thousand, 92.63 lakh, 10.99; per capita "107 grams per day in 1970"; India 21.2 million MT in 1968.
          Section 5 ("All quotes in Section 5 are by Dr. V Kurien"): "In order to create an Anand (milk production system) it is
          important to first find a Bombay (milk demand system)."; "The SNF surplus was created by the powder plant and was a source
          of powerful competitive advantage vis-à-vis the traditional competitors."; "External resource support is required for
          priming the pump and must be used to enable and enhance domestic production rather than to promote disabling dependence."
          Also his 1964 explanation, as he gives it: "Sir, this is a dairy owned by farmers. It is managed by an elected board of
          farmers. They, in their wisdom, have appointed me as a professional manager, to manage it for them even as I remain
          subordinate to them. I am not sent by the government; I am an employee of this co-operative. They can hire me, they can
          fire me." (said to a visiting head of government - the listener is NOT named); and Kurien in 1987 (quoted in Verhagen 1990,
          as reproduced here): "Operation Flood is not an all purpose poverty removal program." (The document's own figures have
          slips: "Rs. 850 million" annual milk value; total OF investment "Rs. 15.87 billion" vs its table's Rs 1,696.8 crore - NOT
          used; use "about Rs 1,700 crore".)
  [WB-OED-1998] World Bank Operations Evaluation Department, Precis 168, "India's Dairy Revolution", Summer 1998 (documents.worldbank.org
          /curated/en/643881468750024505). READ. Bank funded "five dairy development projects" from March 1974; OF and policy changes
          raised dairy growth "from 0.7 percent annually to 4.27 percent" (its Figure 1: 0.7% for 1951-69, 4.7% for 1971-94 - the
          precis is inconsistent; say "from under 1% a year to over 4%"); "OF was not a Bank project; it was created and led by Dr.
          Vergese Kurien, and endorsed by the government."; "Profits from food aid sold at commercial prices were used to strengthen
          the cooperative dairy industry."; 60% of beneficiaries "small- or marginal farmers, or landless"; per capita consumption
          "from 107 grams/head in 1970 to 193 grams/head in 1994"; 6,000 women's dairy co-operative societies; Problems: "Not all
          these principles are observed in all states. Where state governments interfere in managerial appointments, staffing
          levels or through price controls" subsidies are sometimes paid; "excess processing capacity in the corporate sector".
  [TIF-2019] Sudha Narayanan (economist), "After the Flood: Indian dairy and the legacy of the White Revolution", The India Forum, 2 Dec
          2019. READ. The Anand effort was "nurtured in a context where Indian dairy was sheltered from global competition"; buffalo-
          milk powder "at that time regarded as impossible", it let Amul "smoothen supplies that are seasonal to service demand that
          is not"; Kurien directed EC food aid "to urban centres" and used "the proceeds of such sale to build milk-processing
          capacity"; critics: the model did not succeed in some other contexts ("attributed variously to political interference,
          cultural differences, caste issues"), OF "increased the burden on women", households sell milk rather than drink it, and
          consumption grew less than availability; "Several observers have pointed out" that co-operatives such as Amul "'behave like
          multinationals'"; in 2015 Amul sold milk in Andhra Pradesh "Rs.4/litre (close to 10%) cheaper", which "eventually" pushed
          rivals to cut farmer prices; field studies of farmers leaving dairy where "fodder prices and milk prices for producers that
          do not grow as fast" squeezed margins; Amul's processing capacity "36 million LPD" (2019).
  [UNI-2006] UNI via OneIndia, "'Milkman of India' Dr Kurien quits as GCMMF chairman", Anand, 20 Mar 2006, and "GCMMF board accepts Dr
          Kurien's resignation", 24 Mar 2006. READ. He resigned on 20 Mar 2006 "the post he was holding since inception of the
          cooperative giant in 1973", after "a recent decision of majority of the board members to pass a no-confidence motion
          against him"; his words: "I am deeply anguished and pained by the recent move of the GCMMF board against me."; the board
          accepted on 24 Mar 2006; "all the 12 district dairy cooperative producers' union chairmen, who constitute the GCMMF board";
          "the Rs 3,600 crore cooperative body" (his words, 20 Mar). (His remarks about "people at a very high level": LEFT OUT.
          The 24 Mar report's "Rs 36000 crores" is a misprint for Rs 3,600 crore - NOT used.)
  [DG-KURIEN-2012] DeshGujarat, "Father of White Revolution Dr. Verghese Kurien passes away", 9 Sep 2012. READ. Died "at around 1.50 am
          on Sunday", 9 Sep 2012, aged 90, at a hospital in Nadiad. (Condolences by politicians: LEFT OUT.)
  [TRIB-2005] P. K. Vasudeva, review of "I Too Had a Dream" (Roli Books, 2005), The Sunday Tribune, 18 Dec 2005. READ. "From April 1950
          to July 1973, he was Manager and then the General Manager" of the Kaira union. Memoir lines as the review gives them (the
          archived page shows no quotation marks - confirm wording before use): I have often claimed that I have had one good idea in
          my life; true development is the development of women and men. / I remained in this small, sleepy town of Anand for over 50
          years as an employee of farmers.
  [WB-API] World Bank WDI API (last updated 16 Dec 2026). READ (JSON). India CPI 2010=100 (FP.CPI.TOTL): 1970 4.5981, 1973 5.8997, 2025
          233.0631; population (SP.POP.TOTL) 1970 545,864,268, 2025 1,463,865,525; official rate (PA.NUS.FCRF) 2025 = 87.1584 Rs/$
          (calendar-year average).
  [COMMONS] Wikimedia Commons category pages (HTML) and file pages (page tool), 31 Dec 2026. READ / READ*. See PHOTOS.
  SECOND only (not for screen without a label; most are better left out):
  [AGM50-SPEECH] amul.com "Chairman Speech - 50th Annual General Body Meeting" (now 404; search snippet only): "Starting the journey with
          just 6 MUs and a turnover of 49 Crores"; "Milk procurement increased from 6 Lacs Liters Per Day (LLPD) in 1973 to 300 LLPD
          in 2023 with a CAGR of 36.5%" (the CAGR is arithmetically wrong: 6 -> 300 over 50 years is 8.1% a year); "farmer producers
          from 4 lacs in 1973 to 36 lacs in 2023". The Rs 49 crore conflicts with [GCMMF-AGM49]'s READ Rs 121 crore: use Rs 121 crore.
  [AGM46-SNIPPET] 46th AGM (18 Jul 2020), snippet: "210 lakh litres of milk from 3.6 million farmers across 18,600 villages";
          procurement "90.93 lakh litre per day in 2009-10 to 215.96" in 2019-20.
  [AMUL-247] Old amul.com "About Us" (snippet): began with "two village dairy co-operative societies and 247 litres of milk". Use the
          READ "about 250 litres" [AMULDAIRY-HIST].
  [BS-2014] Business Standard, "40 years ago and now utterly self-sufficient", 3 Sep 2014 (403; snippet): GCMMF marketed the products of
          six district unions; the Kaira union had used the Amul name "since 1955" and transferred it to GCMMF.
  [BAHS-2025] BAHS 2025 (released 26 Nov 2025): 2024-25 per capita 485 g/day (brochure snippet). The 247.87 MT is READ via [PE-2026].
  [TKP-DATES] Tribhuvandas Patel: died 3 Jun 1994; "voluntarily retired" as chairman in the early 1970s (Wikipedia snippets). Only
          "1903-1994" and "founding chairman" are READ [AMULDAIRY-PEOPLE].
  [OUTLOOK-COL] Outlook column (snippet): Kurien rubbed the first buffalo-milk powder on Dalaya's forehead. Anecdote - LEFT OUT.
  [ASSAM-CANS] Assam dairy department page (snippet): village collection centres hold milk in 40-litre cans. Not used for numbers.
"""

# ===================================================================================================================
# ============== THE MODEL BLOCK: pipeline/specs/L040_amul_research.py lines 263-807, VERBATIM ===============
# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================
# ===================================================================================================================
from datetime import date

LAKH, CRORE, LAKH_CRORE = 1e5, 1e7, 1e12
M = 1e6

# ================================================================ 1. the start (1945-1948)
BOMBAY_MILK_SCHEME_START = 1945                # [AMULDAIRY-HIST]; NDDB: municipal scheme Nov 1945, state took over 1946 [NDDB-MOVEMENT]
ANAND_TO_BOMBAY_KM = 427                       # [AMULDAIRY-HIST]; "about 400 Km" [NDDB-MOVEMENT]
POLSON_FOUNDED = 1929                          # "a private dairy at Anand established in 1929" [KURIEN-WB-2004]
SAMARKHA_MEETING = date(1946, 1, 4)            # farmers' meeting [AMULDAIRY-HIST] [KURIEN-WB-2004] (who called it: LEFT OUT)
STRIKE_DAYS = 15                               # "It lasted 15 days." [AMULDAIRY-HIST]; strike also [KURIEN-WB-2004]
REGISTERED = date(1946, 12, 14)                # [AMULDAIRY-HIST] [AMULDAIRY-FAQ] [AMULDAIRY-PEOPLE]; "December 1946" [NDDB-MOVEMENT]
REGISTERED_UNDER = "Section 10 of Bombay Act VII of 1925"          # [AMULDAIRY-FAQ]
START = dict(pasteurising_from="June 1948", societies=2, litres_a_day=250,       # "two village co-operative societies producing
             farmers="a handful",                                                  #  about 250 liters a day" [AMULDAIRY-HIST]
             farmers_end_1948=432, litres_end_1948=5_000)                          # "By the end of 1948" [AMULDAIRY-HIST]
START_CONFLICTS = {"NDDB": "two societies organised June 1946; five member societies at registration, Dec 1946 [NDDB-MOVEMENT]",
                   "Kurien 2004": "only two village milk cooperatives when he began helping in 1949 [KURIEN-WB-2004]",
                   "old amul.com": "247 litres (SECOND [AMUL-247])"}

# ================================================================ 2. the people (roles and dates only)
PEOPLE = {
    "Tribhuvandas K. Patel": dict(born=1903, died=1994, role="founding chairman of the Kaira union (from 1946)"),        # [AMULDAIRY-PEOPLE]
    "Verghese Kurien": dict(born=date(1921, 11, 26),                                                                   # [PIB-2024]
                            arrived_anand=date(1949, 5, 13),                                                          # [AMULDAIRY-PEOPLE]
                            roles=["dairy engineer at the government creamery, Anand (May 1949)",                     # [KURIEN-WB-2004]
                                   "manager, then general manager, Kaira union (Apr 1950 - Jul 1973)",                # [TRIB-2005]
                                   "chairman, NDDB (1965-1998)", "chairman, GCMMF (1973-2006)",                       # [AMULDAIRY-PEOPLE] [UNI-2006]
                                   "chairman, IRMA (1979-2006)"],
                            died=date(2012, 9, 9), age_at_death=90),                                                  # [DG-KURIEN-2012]
    "H. M. (Harichand Megha) Dalaya": dict(born=1921, died=2004,                                                      # [AMULDAIRY-PEOPLE]
                            role="dairy technologist; spray-drying of buffalo milk, plant installed at Anand in 1955"),
}
# Living people (roles + their own published words only): Jayen Mehta (managing director, GCMMF), Ashokbhai Chaudhary (chairman, GCMMF
# since 2025 - DII names him chairman in Apr 2026), Sudha Narayanan (economist, author of [TIF-2019]).
QUOTES = {   # exact text; (who, date, where). Use as written; shorten only with an ellipsis.
    "first_find_a_bombay": ("In order to create an Anand (milk production system) it is important to first find a Bombay (milk demand "
                            "system).", "Verghese Kurien", "May 2004", "[KURIEN-WB-2004]"),
    "snf_surplus": ("The SNF surplus was created by the powder plant and was a source of powerful competitive advantage vis-à-vis the "
                    "traditional competitors.", "Verghese Kurien", "May 2004", "[KURIEN-WB-2004]"),
    "consumers_rupee": ("The Kaira Union began with a clear goal, to ensure that its producer members received the highest possible "
                        "share of the consumers' rupee.", "Verghese Kurien", "May 2004", "[KURIEN-WB-2004]"),
    "masses": ("The focus was on production by the masses, not mass production.", "Verghese Kurien", "May 2004", "[KURIEN-WB-2004]"),
    "hire_fire": ("They can hire me, they can fire me.", "Verghese Kurien, recalling what he said in 1964", "May 2004", "[KURIEN-WB-2004]"),
    "pump_priming": ("External resource support is required for priming the pump and must be used to enable and enhance domestic "
                     "production rather than to promote disabling dependence.", "Verghese Kurien", "May 2004", "[KURIEN-WB-2004]"),
    "not_poverty_program": ("Operation Flood is not an all purpose poverty removal program.", "Verghese Kurien, 1987",
                            "quoted in his May 2004 case study", "[KURIEN-WB-2004]"),
    "one_good_idea": ("I have often claimed that I have had one good idea in my life; true development is the development of women and "
                      "men.", "Verghese Kurien, I Too Had a Dream (2005)", "as quoted by The Tribune, 18 Dec 2005 (confirm wording)",
                      "[TRIB-2005]"),
    "anguished_2006": ("I am deeply anguished and pained by the recent move of the GCMMF board against me.", "Verghese Kurien",
                       "20 Mar 2006", "[UNI-2006]"),
    "gcmmf_80pct_2026": ("Under the Amul cooperative structure, 80% of the revenue generated from consumers is returned to its 3.6 million "
                         "(36 lakh) milk producers.", "GCMMF statement as reported by DeshGujarat", "11 Nov 2026", "[GCMMF-PRICE-NOV26]"),
}

# ================================================================ 3. the technology turn (1949-1955)
WINTER_YIELD_MULTIPLE = 2.5                    # buffaloes' winter yield vs summer [AMULDAIRY-HIST]
SURPLUS_CRISIS_YEAR = 1953                     # "no regular market for the extra milk produced in winter" [AMULDAIRY-HIST]
PLANT_1955 = dict(cost_rs=50 * LAKH,           # "A Rs.50 - lakh factory to process milk powder and butter" [AMULDAIRY-HIST]
                  foundation_stone=date(1954, 11, 15), completed=date(1955, 10, 31),   # [AMULDAIRY-HIST] (dignitaries: LEFT OUT)
                  help=("UNICEF", "Government of New Zealand (Colombo Plan)", "FAO technical aid"),   # [AMULDAIRY-HIST]
                  what_changed="milk accepted year-round, prices steadier, new markets (powder and butter keep)")   # [AMULDAIRY-PEOPLE]
BRAND_NAME = dict(name="Amul", sanskrit="Amulya = priceless", acronym="Anand Milk Union Limited",   # [AMULDAIRY-HIST] [NDDB-MOVEMENT]
                  introduced="with the 1955 products (Amul Dairy text; '1955' itself SECOND [BS-2014])")
FIRST_IN_WORLD_CLAIM = "Amul says its 1955 plant was the first to make these products from buffalo milk"   # attribute [AMULDAIRY-HIST]

# ================================================================ 4. the Anand pattern and GCMMF
TIERS = ("village dairy co-operative society: members buy a share, pour milk daily, paid on fat % and SNF %, year-end patronage bonus",
         "district union: owned by the societies; buys all their milk, processes it, gives feed, vet care, AI",
         "state federation (GCMMF in Gujarat): markets all the unions' milk and products under one brand")   # [NDDB-PATTERN]
GCMMF_FOUNDED = 1973                            # [KURIEN-WB-2004] [GCMMF-AGM49] [UNI-2006] (exact day not found)
GCMMF_UNIONS = {1973: 6, 2006: 12, 2023: 18, 2026: 18}   # [GCMMF-AGM49]; Mar 2006 board of "all the 12" [UNI-2006]; [GCMMF-FY26]/DII
GCMMF_TURNOVER_RS_CRORE = {     # GCMMF's own sales, nominal Rs crore (fiscal year)
    "1973 (founding)": 121,     # [GCMMF-AGM49] READ (the 50th AGM speech's "49 Crores" is SECOND - not used)
    "2002-03": 2_700,           # "over Rs.2700 crores" [KURIEN-WB-2004] (a floor)
    "2005-06": 3_600,           # "the Rs 3,600 crore cooperative body" (Kurien, 20 Mar 2006) [UNI-2006]
    "2009-10": 8_005,           # [GCMMF-AGM41]
    "2014-15": 20_733,          # [GCMMF-AGM41]
    "2023-24": 59_545,          # [GCMMF-AGM50] (PTI: 59,445)
    "2024-25": 65_911,          # [GCMMF-FY26]
    "2025-26": 73_450,          # [GCMMF-FY26]
}
AMUL_BRAND_RS_CRORE = {         # un-duplicated sales of everything sold under the Amul brand (GCMMF + member unions), nominal
    "2014-15": 29_000,          # [GCMMF-AGM41]
    "2021-22": 61_000,          # [GCMMF-AGM48]
    "2022-23": 72_000,          # [GCMMF-AGM49] [GCMMF-AGM50]
    "2023-24": 80_000,          # [GCMMF-AGM50]
    "2024-25": 90_000,          # [GCMMF-FY26]
    "2025-26": 100_000,         # "crossed the ₹1 Lakh Crore mark" [GCMMF-FY26] - a floor: say "over"
}
MILK_A_DAY_LITRES = {           # milk handled per day (co-operative's own figures; scope changes - label each point)
    "Jun 1948 (Kaira union)": 250,                 # [AMULDAIRY-HIST] ("about 250")
    "end 1948 (Kaira union)": 5_000,               # [AMULDAIRY-HIST]
    "Aug 2023 (GCMMF)": 30 * M,                    # "more than 3 crore litres" [GCMMF-AGM49] (a floor)
    "Sep 2024 (GCMMF)": 300 * LAKH,                # [GCMMF-AGM50]
    "FY2025-26 (GCMMF, 5 Apr 2026)": 31 * M,       # [GCMMF-FY26]
}
MILK_A_DAY_SECOND = {"1973 (GCMMF)": 6 * LAKH, "2009-10": 90.93 * LAKH, "2019-20": 215.96 * LAKH}   # [AGM50-SPEECH] [AGM46-SNIPPET]
MEMBERS = {"end 1948 (Kaira union)": 432, "2024 (GCMMF)": 36 * LAKH, "2026 (GCMMF)": 3.6 * M}   # [AMULDAIRY-HIST] [GCMMF-AGM50] [GCMMF-FY26]
MEMBERS_1973_SECOND = 4 * LAKH                  # [AGM50-SPEECH]

# ================================================================ 5. Operation Flood (1970-1996) and India's milk
NDDB_FOUNDED = 1965                             # [PIB-2022] [AMULDAIRY-HIST] [KURIEN-WB-2004]; statutory body from 12 Oct 1987 [NDDB-CONST]
OF = dict(launched=1970, ended=1996, years=26,  # [NDDB-OF] [NDDB-GENESIS] ("extending over 26 years")
          phase1="1970-1980 (Kurien's table: Jul 1970 - Mar 1981)", phase2="1981-1985", phase3="1985-1996",   # [NDDB-OF] [PIB-2022]
          phase1_funding="sale in India of skimmed milk powder and butter oil gifted by the EEC through the World Food Programme",
          milksheds={"Phase I": 18, "Phase II": 136, "peak 1988-89": 173},                # [NDDB-OF]
          urban_markets_phase2=290, towns_now=700,                                          # [NDDB-OF]
          coops_end_1985=43_000, producers_end_1985=4.25 * M,                               # [NDDB-OF] [PIB-2022]
          coops_added_phase3=30_000, coops_before_phase3=42_000, coops_1996=73_000,         # [NDDB-OF] [PIB-2022]
          milk_powder_t={"pre-project": 22_000, "1989": 140_000},                           # [NDDB-OF] [KURIEN-WB-2004]
          world_bank_phase3_usd=360 * M, world_bank_projects_from="March 1974 (five projects)")   # [KURIEN-WB-2004] [WB-OED-1998]
OF_TABLE = {   # Kurien's Table 2 [KURIEN-WB-2004] (sources there: Dairy India 1997, NDDB progress reports 1996)
    "Phase I":   dict(invest_rs_crore=116.5, dcs_thousand=13.3, members_lakh=17.5, procurement_mkgpd=2.56),
    "Phase II":  dict(invest_rs_crore=277.2, dcs_thousand=34.5, members_lakh=36.3, procurement_mkgpd=5.78),
    "Phase III": dict(invest_rs_crore=1_303.1, dcs_thousand=72.5, members_lakh=92.63, procurement_mkgpd=10.99),
}
OF_GROWTH_PCT = {"1951-69": 0.7, "1971-94": 4.7}   # World Bank OED [WB-OED-1998] (its text says 4.27: say "over 4%")
NATIONAL_COOPS_MAR_2019 = dict(village_coops=190_500, unions=245, federations=22, farmers=16.9 * M, kg_per_day=508 * LAKH)  # [NDDB-GENESIS]
INDIA_MILK_MT = {              # million tonnes, fiscal years
    "1950-51": 17.0,           # [PIB-2022]
    "1968-69": 21.2,           # [PIB-2022] [KURIEN-WB-2004] (the year before Operation Flood)
    "1979-80": 30.4,           # [PIB-2022]
    "1989-90": 51.4,           # [PIB-2022]
    "1995-96": 66.2,           # [NDDB-STATS] (Operation Flood ended 1996)
    "2000-01": 80.6,           # [NDDB-STATS]
    "2010-11": 121.8,          # [NDDB-STATS]
    "2014-15": 146.3,          # [NDDB-STATS] ("146.31" [DAHD-YER-2026])
    "2020-21": 210.0,          # [NDDB-STATS] [PIB-2022]
    "2023-24": 239.3,          # [NDDB-STATS] [PIB-2025]
    "2024-25": 247.87,         # BAHS 2025 via [PE-2026]
    "2025-26": 253.81,         # BAHS 2026 [DD-BAHS-2026] [DAHD-YER-2026] [PE-2026]
}
PER_CAPITA_G_DAY = {           # grams of milk per person per day (availability; 1970 and 1994 are "consumption" in the sources)
    "1950-51": 124,            # [PIB-2022]
    "1970": 107,               # [PIB-2022] [KURIEN-WB-2004] [WB-OED-1998]
    "1995-96": 195,            # [NDDB-STATS]
    "2014-15": 322,            # [NDDB-STATS]
    "2023-24": 471,            # [NDDB-STATS]
    "2025-26": 492,            # [DAHD-YER-2026]
}
WORLD_AVG_G_DAY_2026 = 333                      # "the global average of 333 grams" [DAHD-YER-2026]
LARGEST_PRODUCER_SINCE = 1998                   # [PIB-2024]
SHARE_OF_WORLD = {"FAO, 2022 data": 22, "DAHD, 2025-26": 25}    # [FAO-GATEWAY] [DAHD-YER-2026] - different sources/years: label
WORLD_MILK_MT = {1992: 524, 2022: 930}          # [FAO-GATEWAY]
GROWTH_PCT = {"2024-25": 3.58, "2025-26": 2.40}  # [PE-2026] (slowing four years running)
FODDER_AREA_MHA = {"2019-20": 7.80, "2024-25": 6.30}   # BAHS 2026 via [PE-2026]
POPULATION = {1970: 545_864_268, 2025: 1_463_865_525}  # [WB-API]
CPI_INDIA = {1970: 4.59809549976314, 1973: 5.89972382756987, 2025: 233.063138328863}   # 2010 = 100 [WB-API]
RS_PER_USD_2025 = 87.1584483507393             # calendar-2025 official average [WB-API]

# ================================================================ 6. Amul today (dated)
FY26 = dict(released=date(2026, 4, 5), gcmmf_rs=73_450 * CRORE, gcmmf_prev_rs=65_911 * CRORE, gcmmf_growth_pct=11.4,
            brand_floor_rs=1 * LAKH_CRORE, brand_prev_rs=90_000 * CRORE, brand_growth_pct=11,
            farmers=3.6 * M, litres_a_day=31 * M, unions=18, packs_a_year=24e9, product_packs=1_200, countries="50+")   # [GCMMF-FY26]
VILLAGES = {"Sep 2024 (GCMMF AGM)": 18_600, "amul.com, read 31 Dec 2026": 18_600, "PIB, Nov 2025": 18_000}   # [GCMMF-AGM50] [AMUL-WEB] [PIB-2025]
AMUL_WEB = dict(read=date(2026, 12, 31), litres_a_day=35 * M, societies=18_600, members=3.6 * M, feed_t_a_day=10_000,
                farmer_share_pct=80)                                                            # [AMUL-WEB] (undated page)
FARMER_SHARE = {   # ALWAYS "Amul says" / "GCMMF says": no independent audit was found
    "Jun 2022, Jayen Mehta (used by the 098 Short)": (80, 85),
    "11 Nov 2026, GCMMF statement": (80, 80),                                                   # [GCMMF-PRICE-NOV26]
    "amul.com, read 31 Dec 2026": (80, 80),                                                     # [AMUL-WEB]
}
CONSUMER_PRICE_NOV26 = dict(effective=date(2026, 11, 12), taaza_rs=62, taaza_up=2, gold_rs=80, gold_up=4,
                            farmer_price_up_past_year_pct=(4, 5))                               # [GCMMF-PRICE-NOV26]
KAIRA_FAT_PRICE_DEC26 = dict(effective=date(2026, 12, 1), before_rs_per_kg_fat=875, after_rs_per_kg_fat=895,
                             feed_70kg=(1_720, 1_920), feed_50kg=(1_245, 1_390))                 # [DG-FAT-DEC26]
KAIRA_TODAY = dict(members=727_846, village_dcs=1_260, litres_a_day=4.84 * M, capacity_litres=8.4 * M,
                   turnover_fy26_rs=151_135 * M, turnover_fy26_usd=1_619 * M)                    # [AMULDAIRY-OVERVIEW]
GOVERNANCE_2006 = dict(resigned=date(2006, 3, 20), accepted=date(2006, 3, 24), board_size=12,
                       trigger="a no-confidence move by a majority of the board (the district union chairmen)")   # [UNI-2006]
AMUL_GIRL_ADS_SINCE = 1966                      # [AMULDAIRY-BUTTERGIRL] (words only; never draw the mascot)

# ================================================================ derived values (COMPUTED)
hook_ratio = FY26["litres_a_day"] / START["litres_a_day"]                    # 124,000x
OLYMPIC_POOL_L = 2.5 * M                                                    # 50 m x 25 m x 2 m (minimum depth) = 2,500 m3
pools_a_day = FY26["litres_a_day"] / OLYMPIC_POOL_L                          # 12.4 pools a day
start_share_of_pool = START["litres_a_day"] / OLYMPIC_POOL_L                 # 1/10,000 of a pool
growth_1948 = START["litres_end_1948"] / START["litres_a_day"]               # 20x within months
kaira_vs_1948 = KAIRA_TODAY["litres_a_day"] / START["litres_a_day"]          # the original union alone: 19,360x
kaira_members_vs_1948 = KAIRA_TODAY["members"] / START["farmers_end_1948"]   # ~1,685x
years_strike_to_plant = (PLANT_1955["completed"] - REGISTERED).days / 365.25 # ~8.9 years
litres_per_member = FY26["litres_a_day"] / FY26["farmers"]                   # 8.6 litres a day (average per member)
farmers_per_society = FY26["farmers"] / VILLAGES["Sep 2024 (GCMMF AGM)"]     # ~194
litres_per_society = FY26["litres_a_day"] / VILLAGES["Sep 2024 (GCMMF AGM)"] # ~1,667 litres a day
unions_growth = GCMMF_UNIONS[2026] / GCMMF_UNIONS[1973]                      # 3x
turnover_nominal_x = GCMMF_TURNOVER_RS_CRORE["2025-26"] / GCMMF_TURNOVER_RS_CRORE["1973 (founding)"]   # 607x
cpi_1973_2025 = CPI_INDIA[2025] / CPI_INDIA[1973]                            # 39.5x
turnover_1973_in_2025_rs_crore = GCMMF_TURNOVER_RS_CRORE["1973 (founding)"] * cpi_1973_2025   # ~Rs 4,780 crore (2025 rupees)
turnover_real_x = turnover_nominal_x / cpi_1973_2025                         # ~15x in real terms
turnover_cagr_2010_2026 = (GCMMF_TURNOVER_RS_CRORE["2025-26"] / GCMMF_TURNOVER_RS_CRORE["2009-10"]) ** (1 / 16) - 1   # 14.9%/yr nominal
brand_vs_gcmmf = FY26["brand_floor_rs"] / FY26["gcmmf_rs"]                    # brand >= 1.36x the federation's own sales
brand_usd_2025avg = FY26["brand_floor_rs"] / RS_PER_USD_2025                 # ~$11.5 billion (2025 average rate)
brand_usd_at_97 = FY26["brand_floor_rs"] / 97                                # still > $10 billion at the weakest 2026 rupee
india_x_since_1968 = INDIA_MILK_MT["2025-26"] / INDIA_MILK_MT["1968-69"]     # ~12x
india_x_since_1950 = INDIA_MILK_MT["2025-26"] / INDIA_MILK_MT["1950-51"]     # ~15x
of_era_x = INDIA_MILK_MT["1995-96"] / INDIA_MILK_MT["1968-69"]               # ~3.1x during Operation Flood
days_now_for_1968_output = INDIA_MILK_MT["1968-69"] / INDIA_MILK_MT["2025-26"] * 365   # ~30 days
per_capita_x = PER_CAPITA_G_DAY["2025-26"] / PER_CAPITA_G_DAY["1970"]        # 4.6x
population_x = POPULATION[2025] / POPULATION[1970]                           # 2.7x
gcmmf_share_of_india = FY26["litres_a_day"] * 365 * 1.03 / (INDIA_MILK_MT["2025-26"] * 1e9)   # ~4.6% (approximate)
of_invest_rs_crore = sum(p["invest_rs_crore"] for p in OF_TABLE.values())    # 1,696.8 -> "about Rs 1,700 crore"
fat_price_up = KAIRA_FAT_PRICE_DEC26["after_rs_per_kg_fat"] / KAIRA_FAT_PRICE_DEC26["before_rs_per_kg_fat"] - 1   # +2.3%
feed_up = KAIRA_FAT_PRICE_DEC26["feed_70kg"][1] / KAIRA_FAT_PRICE_DEC26["feed_70kg"][0] - 1                       # +11.6%
gold_up_pct = CONSUMER_PRICE_NOV26["gold_up"] / (CONSUMER_PRICE_NOV26["gold_rs"] - CONSUMER_PRICE_NOV26["gold_up"])   # 5.3% (GCMMF said 5.5%)
taaza_up_pct = CONSUMER_PRICE_NOV26["taaza_up"] / (CONSUMER_PRICE_NOV26["taaza_rs"] - CONSUMER_PRICE_NOV26["taaza_up"])  # 3.3%
fodder_area_change = FODDER_AREA_MHA["2024-25"] / FODDER_AREA_MHA["2019-20"] - 1    # -19.2% (source says 19.3%)
years_since_registration = 2026 - REGISTERED.year                            # 80 years in Dec 2026
world_growth_1992_2022 = WORLD_MILK_MT[2022] / WORLD_MILK_MT[1992] - 1        # +77%

# ================================================================ true-scale pictures for the designer
TRUE_SCALE = {
    "HOOK: one day's milk, 1948 vs now": dict(a=START["litres_a_day"], b=FY26["litres_a_day"], ratio=hook_ratio, linear_ok=False,
        note="250 litres a day (June 1948, two village societies) vs 31 million litres a day (GCMMF, FY2025-26, released 5 Apr 2026): "
             "124,000 times. A linear bar would make 1948 invisible. Use a pool: an Olympic pool (50 x 25 x 2 m = 2.5 million litres) "
             "- today's day fills 12.4 pools; 1948's day fills one ten-thousandth of ONE pool (a thin film you cannot see). Or a "
             "zoom-out: a single small can-shaped block labelled 250 L, then pull back through 10x steps until 12 pools appear. Tags: "
             "'June 1948 · Kaira union' / 'FY2025-26 · GCMMF · 18 unions'. Say 'about 250 litres' (Amul Dairy)."),
    "India's milk over the decades": dict(series=INDIA_MILK_MT, linear_ok=True,
        note="Bars in million tonnes on a 0-260 axis, spaced by real years (uneven gaps): 17 (1950-51), 21.2 (1968-69, before OF), "
             "30.4 (1979-80), 51.4 (1989-90), 66.2 (1995-96, OF ends), 121.8 (2010-11), 210 (2020-21), 253.81 (2025-26). Shade "
             "1970-1996 'Operation Flood'. Tag: 'India now makes all of 1968-69's milk in about 30 days' (COMPUTED)."),
    "Milk per person per day": dict(series=PER_CAPITA_G_DAY, linear_ok=True,
        note="Glasses filled to scale: 124 g (1950-51) -> 107 g (1970, the low) -> 195 g (1995-96) -> 492 g (2025-26), with a dashed "
             "line at the world average 333 g (DAHD, Dec 2026). 492/107 = 4.6x while population grew 2.7x (World Bank). Label "
             "'availability, not what each person drinks' (see CARE)."),
    "The pyramid with real counts": dict(farmers=FY26["farmers"], societies=VILLAGES["Sep 2024 (GCMMF AGM)"], unions=FY26["unions"],
        federation=1, linear_ok=False,
        note="Four tiers: 3.6 million farmers -> about 18,600 village societies -> 18 district unions -> 1 federation (GCMMF) -> one "
             "brand. Areas cannot be to scale (3.6 million vs 1); print the numbers big and add the ratio: 'about 194 farmers and "
             "1,700 litres a day per society, on average' (COMPUTED). Milk flows down to the shop, money flows back up."),
    "The rupee split, as Amul states it": dict(share=80, linear_ok=True,
        note="One bar of 100 with 80 in the farmers' colour, labelled 'GCMMF says 80% of consumer revenue goes back to farmers (11 Nov "
             "2026)'. No 'elsewhere' bar (the Short did that, and there is no dated independent comparison). Never imply an audit."),
    "GCMMF: six unions to eighteen": dict(unions=GCMMF_UNIONS, linear_ok=True,
        note="Dots on a district map outline of Gujarat are NOT sourced per union: show a simple count ladder 6 (1973) -> 12 (2006) -> "
             "18 (2023-26) instead."),
    "Turnover, nominal vs real": dict(nominal_x=turnover_nominal_x, real_x=turnover_real_x, linear_ok=True,
        note="Do NOT draw Rs 121 crore vs Rs 73,450 crore as raw bars without saying 'nominal'. Better: two bars in 2025 rupees - about "
             "Rs 4,780 crore (1973, CPI-adjusted, World Bank) vs Rs 73,450 crore (FY2025-26): about 15x in real terms (COMPUTED; the "
             "1973 figure is GCMMF's founding-year turnover from its 2023 statement)."),
    "Operation Flood's spread": dict(table=OF_TABLE, linear_ok=True,
        note="Three bars of village societies: 13,300 (end of Phase I), 34,500 (Phase II), 72,500 (Phase III, 1996) and members 17.5 "
             "-> 36.3 -> 92.6 lakh (Kurien's 2004 table). Milksheds 18 -> 136 -> 173 (peak). Money: about Rs 1,700 crore over 26 years."),
    "Amul's slice of India's milk": dict(share=gcmmf_share_of_india, linear_ok=True,
        note="A grid of 20 milk drops with ONE lit: GCMMF's 31 million litres a day is roughly 1 litre in 20 (about 5%) of India's milk "
             "(COMPUTED, approximate: litres x 365 x 1.03 kg vs 253.81 million tonnes, same fiscal year). Shows how much milk is "
             "still outside the co-operative system."),
    "Costs vs farm price, Dec 2026": dict(price_up=fat_price_up, feed_up=feed_up, linear_ok=True,
        note="Two short bars: Amul Dairy's price per kg of fat +2.3% (Rs 875 -> 895, 1 Dec 2026) vs a 70 kg cattle-feed bag +11.6% "
             "(Rs 1,720 -> 1,920, as reported by DeshGujarat). One district union, one month: not a national trend."),
}

# ================================================================ asserts: sources agree with each other
assert REGISTERED.weekday() == 5 and SAMARKHA_MEETING.weekday() == 4                 # Sat 14 Dec 1946; Fri 4 Jan 1946
assert PEOPLE["Verghese Kurien"]["arrived_anand"].weekday() == 4                      # "Friday, the 13th May 1949" [AMULDAIRY-PEOPLE]
assert PEOPLE["Verghese Kurien"]["died"].weekday() == 6                               # "on Sunday" 9 Sep 2012 [DG-KURIEN-2012]
assert 2012 - 1921 - 1 == PEOPLE["Verghese Kurien"]["age_at_death"]                  # born 26 Nov 1921 -> 90 on 9 Sep 2012
assert PLANT_1955["foundation_stone"] < PLANT_1955["completed"] and PLANT_1955["completed"].weekday() == 0
assert POLSON_FOUNDED < BOMBAY_MILK_SCHEME_START < REGISTERED.year < GCMMF_FOUNDED
assert NDDB_FOUNDED < OF["launched"] < OF["ended"] and OF["ended"] - OF["launched"] == OF["years"]
assert OF["coops_before_phase3"] + OF["coops_added_phase3"] == 72_000 and OF["coops_1996"] >= 72_000   # 42,000 + 30,000 -> "73,000"
assert abs(OF_TABLE["Phase III"]["dcs_thousand"] * 1000 - OF["coops_1996"]) <= 500              # table 72,500 vs "73,000"
assert OF["milksheds"]["Phase I"] < OF["milksheds"]["Phase II"] < OF["milksheds"]["peak 1988-89"]
assert list(INDIA_MILK_MT.values()) == sorted(INDIA_MILK_MT.values())                     # production only rises in this series
assert round(INDIA_MILK_MT["2025-26"] / INDIA_MILK_MT["2024-25"] - 1, 3) == 0.024           # "up 2.4%" [PE-2026]
assert round((INDIA_MILK_MT["2025-26"] / 146.31 - 1) * 100, 1) == 73.5                        # "+73.5 per cent" since 2014-15 [DAHD-YER-2026]
assert list(GCMMF_TURNOVER_RS_CRORE.values()) == sorted(GCMMF_TURNOVER_RS_CRORE.values())
assert list(AMUL_BRAND_RS_CRORE.values()) == sorted(AMUL_BRAND_RS_CRORE.values())
assert round(FY26["gcmmf_rs"] / FY26["gcmmf_prev_rs"] - 1, 3) == 0.114                       # "11.4% increase"
assert round(FY26["brand_floor_rs"] / FY26["brand_prev_rs"] - 1, 2) == 0.11                   # "increased by 11%"
assert all(GCMMF_TURNOVER_RS_CRORE[y] < AMUL_BRAND_RS_CRORE[y] for y in ("2014-15", "2023-24", "2024-25", "2025-26"))  # brand > federation
assert MILK_A_DAY_LITRES["Sep 2024 (GCMMF)"] < MILK_A_DAY_LITRES["FY2025-26 (GCMMF, 5 Apr 2026)"] < AMUL_WEB["litres_a_day"]
assert MEMBERS["2024 (GCMMF)"] == MEMBERS["2026 (GCMMF)"] == FY26["farmers"] == AMUL_WEB["members"]
assert GCMMF_UNIONS[2026] == FY26["unions"] == 18 and GCMMF_UNIONS[1973] == 6
assert KAIRA_TODAY["litres_a_day"] <= KAIRA_TODAY["capacity_litres"]
assert round(KAIRA_TODAY["turnover_fy26_rs"] / CRORE, 1) == 15_113.5                          # the original union alone, FY2025-26
assert round(of_invest_rs_crore, 1) == 1_696.8 and round(of_invest_rs_crore, -2) == 1_700     # matches Amul Dairy's "Rs 1700 crores"
assert round(taaza_up_pct * 100, 1) == 3.3 and round(gold_up_pct * 100, 1) == 5.3            # GCMMF's "5.5%" for Gold does not compute
assert round(-fodder_area_change * 100, 1) == 19.2                                           # source: 19.3% (unrounded hectares)

# ================================================================ asserts: what a narrator may say (fixes the rounding)
assert hook_ratio == 124_000                                         # "about a hundred and twenty-four thousand times"
assert round(pools_a_day, 1) == 12.4 and start_share_of_pool == 1e-4  # "twelve Olympic pools a day"; 1948 = "a ten-thousandth of one"
assert growth_1948 == 20                                             # "twenty times in six months" (Jun -> Dec 1948)
assert kaira_vs_1948 == 19_360 and round(kaira_members_vs_1948) == 1_685
assert round(years_strike_to_plant) == 9                             # registration to powder plant: "nine years"
assert round(litres_per_member, 1) == 8.6                            # "about eight and a half litres per member a day, on average"
assert round(farmers_per_society) == 194 and round(litres_per_society, -2) == 1_700
assert unions_growth == 3                                            # "six unions became eighteen"
assert round(turnover_nominal_x) == 607                              # nominal only - prefer the real figure
assert round(cpi_1973_2025, 1) == 39.5 and round(turnover_1973_in_2025_rs_crore, -1) == 4_780
assert round(turnover_real_x) == 15                                  # "about fifteen times, after inflation"
assert round(turnover_cagr_2010_2026 * 100, 1) == 14.9               # "about 15% a year since 2009-10 (nominal)"
assert round(brand_vs_gcmmf, 2) == 1.36
assert round(brand_usd_2025avg / 1e9, 1) == 11.5 and brand_usd_at_97 > 10e9   # "over ten billion dollars" at any 2025-26 rate
assert round(india_x_since_1968) == 12 and round(india_x_since_1950) == 15    # "twelve times since 1968-69"
assert round(of_era_x, 1) == 3.1                                     # "tripled during Operation Flood"
assert round(days_now_for_1968_output) == 30                         # "about a month"
assert round(per_capita_x, 1) == 4.6 and round(population_x, 1) == 2.7
assert 0.04 < gcmmf_share_of_india < 0.055 and round(gcmmf_share_of_india * 100) == 5   # "about one litre in twenty"
assert round(fat_price_up * 100, 1) == 2.3 and round(feed_up * 100, 1) == 11.6
assert years_since_registration == 80                                # "eighty years" (Dec 2026); 80 at airing too (Feb 2027)
assert round(world_growth_1992_2022 * 100) == 77                     # FAO "more than 77 percent"
assert FY26["litres_a_day"] / 1e7 == 3.1                             # "3.1 crore litres a day" (Indian units)
assert FY26["farmers"] / LAKH == 36                                  # "36 lakh farmers"

# ================================================================ the Short's figures (do not simply repeat)
SHORT_098_USED = dict(farmer_share=(80, 85), elsewhere="about a third", farmers=3.6 * M, unions=18, brand="over Rs 1 lakh crore",
                      gcmmf_rs_crore=73_450, litres_a_day=31 * M, usd="$10.7B at Rs 93.44 (18 Nov 2026)",
                      lesson="a thin margin on huge volume can build a giant")
assert SHORT_098_USED["litres_a_day"] == FY26["litres_a_day"] and SHORT_098_USED["gcmmf_rs_crore"] * CRORE == FY26["gcmmf_rs"]

# ================================================================ title (<= 60 chars, the searchable phrase first)
TITLE_IDEA = "Amul History: From 250 Litres a Day to 3.1 Crore"   # pays off in the hook and ch. 5; differs from the Short's title
TITLE_ALTERNATES = ["How Did Amul Start? 250 Litres a Day to 3.1 Crore",       # question form (analytics: question titles get found)
                    "Amul History: How a Milk Co-operative Took On the Giants",  # the brief's working title ("giants" is vague)
                    "Amul History: The Milk Strike That Built a Co-operative",   # story-led; strike pays off in ch. 1
                    "How Amul Works: The Farmer-Owned Model Behind India's Milk"]  # mechanism-led; overlaps the Short's search phrase
assert all(len(t) <= 60 for t in [TITLE_IDEA] + TITLE_ALTERNATES)
assert all("Amul" in t for t in [TITLE_IDEA] + TITLE_ALTERNATES)
assert "Business Model" not in TITLE_IDEA                            # keep apart from the 098 Short's "Amul Business Model: ..."

TIME_SENSITIVE = {
    "GCMMF results": "FY2025-26 (released 5 Apr 2026) is the latest full year. FY2026-27 results normally come around April-July 2027, "
                     "after airing - but re-check on build day for any newer GCMMF statement (AGM, results) and keep the 5 Apr 2026 date "
                     "on screen.",
    "Litres a day / societies": "31 million litres a day is the dated GCMMF figure (5 Apr 2026); amul.com shows 35 million and 18,600 "
                                "societies on an undated page (read 31 Dec 2026). Milk flow is seasonal (winter flush): always say "
                                "'about' and give the date.",
    "Farmer share": "'80%' is GCMMF's own statement (11 Nov 2026) and amul.com (read 31 Dec 2026). Attribute every time.",
    "Prices": "Consumer prices (Taaza Rs 62, Gold Rs 80 from 12 Nov 2026) and Amul Dairy's farm price (Rs 895 per kg fat from 1 Dec "
              "2026) can change before 5 Feb 2027: keep the dates or re-check.",
    "National milk": "253.81 million tonnes and 492 g/day are BAHS 2026 (released 26 Nov 2026) - stable until Nov 2027.",
    "Share of world": "FAO's 22% (2022 data) and DAHD's 25% (2025-26) are different measures/years: name the source with each.",
    "Dollar figure": "Any US$ conversion depends on the day's rate; the 2025 average (Rs 87.16) gives about $11.5 billion for the brand. "
                     "Prefer 'over $10 billion' (true at any rate seen in 2025-26).",
}

LEFT_OUT = """
POLITICS (owner rule: no politics; say "the government" with dates):
- The independence-movement leaders who advised the Kaira farmers in 1942-46 and called the Samarkha meeting (Amul Dairy, NDDB, PIB
  and Kurien's 2004 paper all name them; one later became Deputy Prime Minister, another Prime Minister): OUT. Say "farmers' leaders
  called a meeting at Samarkha on 4 January 1946"; Tribhuvandas Patel may be named as the union's founding chairman (role only; his
  freedom-movement imprisonment and later political office are OUT).
- Who laid the 1954 foundation stone and who opened the plant on 31 Oct 1955 (a President and a Prime Minister), the 1964 visit of
  a Prime Minister that led to NDDB, and the Prime Minister often linked to Operation Flood's scale-up: OUT. Say "in 1964 the
  government decided to copy the model nationally; NDDB was set up in 1965".
- Every minister, chief minister and party in the 2022-2026 GCMMF / NDDB releases, National Milk Day speeches and condolences;
  party control of Amul Dairy's board (2023-2025 reports), the 2023 Amul-vs-Nandini row in Karnataka, the July 2025 launch of a new
  multi-state dairy federation by a Union minister, and the GST cuts of Sept 2025: OUT.
- Kurien's March 2006 claim that the board's move was "orchestrated" by people "at a very high level": OUT (insinuation about named
  or unnamed politicians). Keep only the dated facts: a majority of the board moved against him; he resigned on 20 Mar 2006.
- The 2023 change of GCMMF managing director: no documented reason in a READ source - OUT.
FOLKLORE, HERO FRAMING AND WEAK NUMBERS:
- "Father of the White Revolution", "Milkman of India", "visionary", "legend", "doyen": honorifics - OUT (CARE: no praise words).
  PIB and Amul use them; the film says "Verghese Kurien, an engineer who became the union's general manager".
- Kurien rubbing the first powder on Dalaya's forehead (Outlook column), Kurien choosing the name "Operation Flood" ("it is said",
  The India Forum), the 1976 film Manthan "funded by farmers' two rupees each" (not checked in a READ source), Amul girl stories,
  "the longest-running ad campaign" (Asian Age 1996 claim): OUT.
- "247 litres" (old amul.com, SECOND) vs "about 250 litres" (Amul Dairy, READ): use "about 250". "Two societies" (Amul Dairy, Kurien)
  vs "five member societies at registration" (NDDB): use "two village societies when it began pasteurising in June 1948"; never
  say "two societies at registration".
- GCMMF's founding turnover: "Rs 121 crore" (2023 statement, READ) vs "49 crores" (50th AGM speech, SECOND): use Rs 121 crore with
  its source. The speech's "CAGR of 36.5%" is wrong arithmetic: never repeat it.
- "6 lakh litres a day and 4 lakh farmers in 1973" (speech snippet): SECOND - optional only with a label; better left out.
- PIB 2025's "124 grams to 471 grams" for 2014-15 -> 2023-24: a misprint (2014-15 was 322 g). Kurien 2004's "Rs. 850 million"
  annual milk value and "Rs. 15.87 billion" OF total: slips (the table sums to Rs 1,696.8 crore). UNI's "Rs 36000 crores" (2006):
  misprint for Rs 3,600 crore. Jayen Mehta's "14% growth to Rs 75,000 crore" (afaqs, Apr 2026): the numbers do not agree - OUT.
- amul.com's "3.6 million women farmers" (same as all members): inconsistent - OUT. PIB's "more than 65 percent ... women" (Nov 2025)
  may be used, attributed, if needed.
- "First in the world" (buffalo-milk powder, 1955): Amul's own claim - attribute ("Amul says") or say "experts abroad had said
  buffalo milk could not be spray-dried" (The India Forum / Amul Dairy).
- "Largest FMCG organisation in India", "world's largest farmer-owned dairy co-operative", "No. 1 co-operative in the world (ICA)",
  "world's strongest food brand (Brand Finance)": GCMMF's own or third-party rankings - attribute or leave out; no superlatives in
  the narrator's voice.
- Per-farmer income: NOT computed. Rs 1 lakh crore / 3.6 million = Rs 2.78 lakh is brand REVENUE per member, not income; and the
  80% share applies to consumer prices, not to turnover. Never multiply turnover by 80%.
- Revenue per litre (GCMMF sales / litres): mixes products and milk - OUT.
- Exports: "50+ countries" only (GCMMF). No export value was found in a READ source.
- "Farmers pour milk twice a day / are paid twice a day": NOT found in a READ source (NDDB says members take milk to the society
  "every day" and are paid on fat and SNF). Say "every day"; payment frequency is not stated - leave it out.
- No GCMMF profit or surplus figure was found in a READ source: turnover only.
- Per-farmer milk income from Rs 895/kg fat: NOT converted to Rs per litre (depends on fat and SNF; cow vs buffalo).
- Shanti George's 1985 book and the Doornbos critiques of Operation Flood (dependence on aid, benefits to better-off farmers): not
  read today - only The India Forum (2019) and the World Bank (1998) critiques are used.
- The 2024 ghee-adulteration allegations involving several dairies (Amul denied supplying): OUT (unrelated to the story; legal).
"""

CARE = """
NO POLITICS. No minister, party, Chief Minister, President or Prime Minister named, praised or blamed; "the government" (of Bombay
  State, of India) with dates. No photos of ceremonies or visits by politicians (most archive photos of Anand show them).
LIVING PEOPLE by role and their own published words only: Jayen Mehta (managing director, GCMMF), Ashokbhai Chaudhary (chairman,
  GCMMF), Sudha Narayanan (economist, The India Forum, 2019). No adjectives of praise.
THE DEAD by role and documented facts: Tribhuvandas Patel (founding chairman, 1903-1994), Verghese Kurien (engineer; manager then
  general manager of the Kaira union Apr 1950 - Jul 1973; NDDB chairman 1965-1998; GCMMF chairman 1973-2006; born 26 Nov 1921,
  died 9 Sep 2012), H. M. Dalaya (dairy technologist; 1921-2004; buffalo-milk spray drying, 1955). Kurien's quotes come from his own
  May 2004 World Bank case study (exact text in QUOTES); the memoir lines only "as quoted by The Tribune (2005)".
NO HERO WORSHIP. Many hands: the farmers who struck for 15 days, the village society secretaries and milk testers, the union's staff
  and engineers, Dalaya's team, the donors and lenders (UNICEF, New Zealand, FAO, the EEC/WFP, the World Bank), NDDB's people, and
  timing (a protected market, a growing city demand). Kurien's own line is the antidote: "They can hire me, they can fire me."
  Not "one man built Amul".
HONEST LIMITS ARE PART OF THE STORY (chapter 6), each attributed and dated: outside money (1955 plant, Operation Flood); a market
  sheltered from global competition (Narayanan, 2019); the model did not take root everywhere - state interference in some states
  (World Bank, 1998), political interference, caste and cultural factors (Narayanan); the extra work falls largely on women
  (Narayanan); availability rose faster than consumption for poorer households (Narayanan); observers' charge that big co-ops can
  "behave like multinationals" in other states' markets (Narayanan, 2015 example); a governance fight (board vs Kurien, Mar 2006);
  costs vs prices (Dec 2026: fat price +2.3% vs feed bag +11.6%; fodder area down 19% in five years); Kurien's own caution
  "Operation Flood is not an all purpose poverty removal program." (1987). Factual tone; no "scandal" framing.
DATES ON EVERY "TODAY" FIGURE: "FY2025-26, GCMMF, 5 April 2026"; "BAHS 2026, released 26 November 2026"; "GCMMF statement, 11
  November 2026"; "amul.com, read 31 December 2026". Never mix the 31 million (dated) and 35 million (undated website) in one line.
ATTRIBUTE THE RUPEE SHARE: "GCMMF says 80% of what consumers pay goes back to farmers (Nov 2026)". It is the co-operative's own
  figure, not an audit; no "elsewhere one-third" comparison (no dated independent source).
DIFFERENT MEASURES: litres (co-operative) vs tonnes (national); availability (g/day, production / population) vs consumption (what
  people drink); GCMMF's own sales vs the Amul brand's un-duplicated sales (federation + unions); FAO 22% (2022) vs DAHD 25%
  (2025-26). Label each; never join them into one line.
NO INVESTMENT ADVICE. Amul/GCMMF is a farmer-owned co-operative and is not listed: there is no share, no stock angle, no "if you had
  invested". Turnover figures are sales, not profits (no profit figure was found in a READ source). "For education only."
LOGO AND MASCOT. No Amul logo as artwork. The "Amul girl" mascot and Amul's ads (billboards, "Utterly Butterly" campaign since 1966)
  are copyrighted artwork: never reproduced, never redrawn, no lookalike; describe in words only if needed, with its source
  (Asian Age, 1996, via Amul Dairy). The repo's assets/photos/amul_butter_pack.jpg shows the mascot and logo and
  assets/photos/amul_billboard.jpg is an Amul ad: do NOT use either in this film. A plant or building photo with signage in the
  background is acceptable with credit (as in L038). A drawn document (RECREATION) may quote only words in this file.
VOICE. "Amul" (UH-mool; check the Chatterbox take), "Kaira" (KAY-ra; also Kheda), "Anand" (AA-nund), "Samarkha" (suh-MUR-kha),
  "Kurien" (KOO-ree-en), "Dalaya" (duh-LAA-ya), "Tribhuvandas" (tri-BHOO-vun-daas), "GCMMF" spelled out once ("the Gujarat
  Co-operative Milk Marketing Federation") then "the federation"; "two hundred and fifty litres", "three point one crore litres",
  "two hundred and fifty-three point eight one million tonnes", "seventy-three thousand four hundred and fifty crore rupees".
"""

STORY = """
Hook + six chapters, ~1,300-1,600 words, facts only from this file. Spine: farmers who owned nothing but buffaloes took control of the
whole chain - collection, processing and, crucially, the market and the brand - and a technology fix for their winter milk turned a
district protest into a national system. Then the honest bill: who helped pay, where it did not work, and what it costs farmers now.

HOOK (<= 45 s). Frame 0, true scale: a single small block labelled "June 1948 · about 250 litres a day · two village societies".
Pull back... and back... until twelve Olympic pools of milk fill the frame: "FY2025-26 · 31 million litres a day" (GCMMF, 5 Apr
2026) - 124,000 times. Question in huge type: HOW DID A FARMERS' STRIKE BECOME THIS? Promise: the strike, the powder that saved the
winter milk, the three-tier machine, the national copy (Operation Flood), Amul today with dates, and its honest limits.
OPEN LOOP A: "In 1953 the farmers had too much milk and nowhere to sell it. The fix came from a buffalo." (pays ch. 2)
OPEN LOOP B: "Why do farmers own a brand that sells more than a lakh crore rupees a year - and does the money reach them?" (ch. 3, 5)
OPEN LOOP C: "And why didn't it work everywhere?" (pays ch. 6)

1. THE MIDDLEMAN PROBLEM (1945-1948). Bombay starts a milk scheme in 1945; the milk comes 427 km from Anand through a private dairy,
   Polson (founded 1929), and its contractors; "No one had taken the trouble to fix the price of milk to be paid to the producers"
   (Amul Dairy). Farmers meet at Samarkha on 4 January 1946 and demand their own co-operative; refused, they strike - 15 days, "Not a
   drop of milk was sold to the milk merchants." The demand is accepted; the Kaira District Co-operative Milk Producers' Union is
   registered on 14 December 1946, founding chairman Tribhuvandas Patel. June 1948: a handful of farmers, two village societies,
   about 250 litres a day; by December 1948, 432 farmers and 5,000 litres (20x). Loop: "Growth brought a problem nobody expected."

2. THE WINTER FLOOD AND THE POWDER (1949-1955) - pays LOOP A. A young engineer posted to the government creamery, Verghese Kurien,
   arrives on 13 May 1949 and stays to help set up the union's equipment (manager from April 1950). Buffaloes give about 2.5 times
   more milk in winter; Bombay cannot take it; by 1953 farmers again sell surplus cheaply. Buffalo milk was thought unsuitable for
   spray-drying (high fat). H. M. Dalaya's team made it work; a Rs 50 lakh plant for powder and butter - help from UNICEF, New
   Zealand (Colombo Plan), FAO technicians - opened on 31 October 1955 (Amul says: the first to do this with buffalo milk). Milk could
   now be taken year-round. The products got a name: Amul, from Sanskrit "amulya", priceless. Kurien (2004): "The SNF surplus was
   created by the powder plant and was a source of powerful competitive advantage vis-à-vis the traditional competitors." Loop: "One
   district had a machine that worked. Its real secret was not the dryer."

3. THE ANAND PATTERN (the mechanism) - pays LOOP B (part 1). Draw the pyramid: a member buys a share, pours milk at the village
   society every day, it is tested for fat and SNF and paid on that, with a year-end bonus on volume (NDDB). Societies own
   the district union (processing, feed, vets, AI); unions own the state federation, which markets one brand. In 1973 six Gujarat
   unions formed GCMMF (turnover Rs 121 crore) so they would stop competing with each other; 12 unions by 2006, 18 today. Who runs it:
   professionals hired by elected farmers - "They can hire me, they can fire me." (Kurien, recalling 1964). The key idea in his
   words: "first find a Bombay" - own the market, not just the cows. Today's counts: 3.6 million farmers -> about 18,600 village
   societies -> 18 unions -> 1 federation (about 194 farmers and 1,700 litres a day per society). Loop: "Then the country copied it."

4. OPERATION FLOOD (1965-1996). NDDB set up at Anand in 1965. India in 1968-69: 21.2 million tonnes of milk; milk per person fell to
   107 grams a day by 1970. The trick: milk powder and butter oil donated by the EEC were sold in the big cities and the money built
   co-operative dairies in the milksheds (NDDB; Kurien: "priming the pump ... rather than to promote disabling dependence"). Phase I
   linked 18 milksheds to Delhi, Bombay, Calcutta and Madras; by 1985, 43,000 village co-operatives and 4.25 million producers; by
   1996 about 73,000; about Rs 1,700 crore over 26 years, with World Bank loans from 1974. The World Bank (1998): milk growth
   rose from under 1% a year to over 4%. India became the largest producer in 1998 (PIB). Payoff picture: production bars to 253.81
   million tonnes (2025-26) - India now makes all of 1968-69's milk in about a month; glasses 107 g -> 492 g a day. Loop: "And the
   original union - what is it now?"

5. AMUL TODAY (dated) - pays LOOP B (part 2). FY2025-26 (GCMMF, 5 Apr 2026): federation sales Rs 73,450 crore (+11.4%); everything
   sold under the Amul brand, over Rs 1 lakh crore (+11%); 3.6 million farmers; 31 million litres a day; 18 unions; 50+ countries.
   In real terms GCMMF's sales are about 15 times its 1973 level (COMPUTED). The original Kaira union alone now collects about 4.84
   million litres a day from 7.28 lakh members (Amul Dairy). Where the money goes, as Amul says it: "80% of the revenue generated
   from consumers is returned" to farmers (GCMMF, 11 Nov 2026) - its own figure, not an audit. Scale check: all that is still only
   about 1 litre in 20 of India's milk (COMPUTED). Loop: "So why did it work - and where does it fall short?"

6. WHY IT WORKED, ITS LIMITS, AND WHAT YOU CAN HONESTLY TAKE - pays LOOP C. Worked: farmers own the market and the brand, not just
   the milk; a technology fitted to local (buffalo) milk; one brand instead of competing unions; thin margins on huge volume; hired
   professionals answerable to elected farmers. Limits (attributed, dated): outside money at both key moments (1955 plant; EEC aid
   and World Bank loans); a market sheltered from global competition (Narayanan, 2019); where state governments interfered or local
   politics and caste intruded, copies struggled (World Bank 1998; Narayanan 2019); extra work for women; observers' charge that big
   co-ops can undercut others (2015 example); a board fight that ended Kurien's chairmanship (March 2006); and today's squeeze - in
   December 2026 Amul Dairy raised its price per kg of fat by 2.3% as a cattle-feed bag rose 11.6% (as reported). Kurien's own
   caution: "Operation Flood is not an all purpose poverty removal program." USABLE, no advice: (1) whoever owns the route to the
   customer keeps most of the value; (2) small producers gain bargaining power by pooling; (3) a fix for a real bottleneck (winter
   milk) can matter more than a slogan; (4) a big claim deserves its source and date. For education only. END: pull back to the hook
   - the 250-litre block beside twelve pools - now labelled "1948: two villages" and "today: 18,600 villages".
"""

PHOTOS = """
Freely licensed leads only (CC BY, CC BY-SA, CC0, public domain). Nothing downloaded. Openverse (the repo tool's source) answered
403/429 all day; the Commons API answered once then 429 - category pages were read slowly as HTML and file pages through the page
tool (READ*). tools/fetch_photo.py takes only CC BY / CC0 / PD: CC BY-SA files need the film agent's care (credit + same licence for
the photo, noted in credits.md) or a CC BY alternative found via fetch_photo.py when Openverse answers (suggested queries: "Anand
Gujarat dairy", "milk collection India village", "buffalo Gujarat", "milk cans India", "milk tanker India"). LOOK at every file
before use: no identifiable private person as the subject; no politicians; no Amul logo as the hero.
DO NOT USE (already in the repo): assets/photos/amul_butter_pack.jpg (shows the Amul girl mascot and logo) and
  assets/photos/amul_billboard.jpg (an Amul ad) - see CARE. No other dairy, Anand or buffalo photo exists in assets/photos/
  (checked: 176 credited photos). assets/photos/india_vegetable_market.jpg is generic India, not dairy - avoid as "Anand".
AMUL DAIRY, ANAND (exterior):
- BEST: https://commons.wikimedia.org/wiki/File:Amul_Plant_at_Anand.jpg - Notnarayan, CC BY-SA 3.0, uploaded 23 Oct 2009, 5214x2329
  (wide panorama; "Amul Plant at Anand featuring the High capacity Milk Silos"). Categories include Operation Flood. Check for logo/
  people; crop to silos.
- https://commons.wikimedia.org/wiki/File:Amul_factory.jpg - Balajijagadesh, CC BY-SA 3.0, 10 Feb 2010, 2048x1536 ("Entrance of AMUL
  factory, Anand"; the gate likely carries the logo - use small, background only, or skip).
1950s MILK SCHEMES (period context; it is DELHI's scheme, not Bombay's - label honestly "a city milk scheme, 1951"):
- https://commons.wikimedia.org/wiki/File:Delhi_Milk_Supply_Scheme_Milk_cans_arriving_by_train_daily_1951.jpg - Photo Division,
  Government of India (photo no. 21920), PUBLIC DOMAIN in India (copyright expired), July 1951, 814x618 (small: use as a framed
  print, not full-bleed). Siblings in Category:Milk_cans_in_India: "...Milk_cans_loading_in_a_truck_1951.jpg", "...Milk_pouring_
  into_cans_1951.jpg", "...Milk_can_sealed_1951.jpg", "...A_Milk_Supply_Van_on_its_round_1951.jpg" (same series; read each page's
  licence first). The page notes a missing US public-domain tag - acceptable for this channel's use as with other PD archive
  photos, but record it in credits.md.
MILK COLLECTION AT A VILLAGE SOCIETY:
- https://commons.wikimedia.org/wiki/File:Milk_collection_point_in_Tummikapalli,_Kothavalasa.jpg - Saiphani02, CC BY-SA 4.0, 5 Jun
  2024, 2981x2267 (Andhra Pradesh, NOT Gujarat/Amul: label "a village milk collection point"). People visible: not stated - look.
- Commons Category:Dairy_farming_in_India also lists "India_-_Woman_dairy_entrepreneur_(3975844335).jpg" (a Flickr transfer; a
  person is the subject - avoid as a hero).
BUFFALOES (Gujarat):
- https://commons.wikimedia.org/wiki/File:Water_buffalo_with_suckling_calf,_near_Mehsana,_Gujarat,_India.jpg - Yann Forget, CC BY-SA
  4.0 (also 3.0/2.5/2.0/1.0 and GFDL), Sep 2014, 3456x2304. Mehsana is another GCMMF district, not Kaira: label "buffaloes,
  Gujarat". Same photographer, Category:Water_buffaloes_in_Gujarat: "Water_buffalo_bull,_near_Mehsana,_Gujarat,_India.jpg" (x4),
  "Water_buffalo_calf,_near_Mehsana,...jpg"; also "Maldhari_grazing_buffaloes_AJTJ.jpg" and "A_man_herds_buffaloes.jpg" (licences
  not read - check).
MILK TANKER (the National Milk Grid moved milk by rail and road):
- https://commons.wikimedia.org/wiki/File:A_Railway_Milk_wagon_at_Renigunta_Junction.jpg - Adityamadhav83, CC BY-SA 4.0, 7 Feb 2019,
  3441x2544 (a rail milk tank wagon, Andhra Pradesh; Commons files it under Operation Flood). No road-tanker photo with a verified
  licence was found - search fetch_photo.py "milk tanker India".
PEOPLE (avoid as heroes): Commons has "2_The-Amul-trinity_Kurien_Shri-TK-Patel_HM_Dalaya.jpg" (CC BY-SA 4.0 claimed by an uploader
  for the Dalaya family; provenance uncertain; 442x663) and 1980 photos of Dalaya with a royal visitor - do not use (uncertain
  rights; visitor photos). No AI images of Kurien, Patel, Dalaya or of the 1946 strike.
DRAW, DON'T PHOTOGRAPH: the 250-litre block vs twelve pools (hook), the strike calendar (15 days), the winter-vs-summer milk curve
  (2.5x), the powder plant as a simple labelled diagram, the four-tier pyramid with counts, the 6 -> 12 -> 18 union ladder, the OF
  map (four metros, milksheds 18 -> 136 -> 173), the India production bars and per-capita glasses, the 1-in-20 milk-drop grid, the
  80-of-100 bar labelled as GCMMF's claim, the +2.3% vs +11.6% cost bars. Map pins: Anand, Samarkha (near Anand), Bombay (427 km).
  A RECREATION card may quote only words in this file (e.g. "Not a drop of milk was sold to the milk merchants." - Amul Dairy's
  history; Kurien's 2004 lines), labelled RECREATION; no Amul logo, no mascot.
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
    """Indian digit grouping: 124000 -> '1,24,000'; 727846 -> '7,27,846'"""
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


_MON = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
_DAY = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]


def dmy(d, day=False):
    """'4 JAN 1946' (day=True: 'FRI 4 JAN 1946')"""
    s = f"{d.day} {_MON[d.month - 1]} {d.year}"
    return (_DAY[d.weekday()] + " " + s) if day else s


assert grp(124_000) == "1,24,000" and grp(727_846) == "7,27,846" and grp(18_600) == "18,600" and grp(250) == "250"
assert dmy(SAMARKHA_MEETING, True) == "FRI 4 JAN 1946" and dmy(REGISTERED, True) == "SAT 14 DEC 1946"
assert dmy(PLANT_1955["completed"], True) == "MON 31 OCT 1955"

# ---------------------------------------------------------------- honesty labels (on screen)
RECREATION = "RECREATION · REAL WORDS"
COMPUTED = "COMPUTED"
NOMINAL = "ALL ₹ FIGURES NOMINAL UNLESS MARKED COMPUTED"
EDUCATION = "FOR EDUCATION ONLY"
NOT_LISTED = "AMUL IS A CO-OPERATIVE, NOT A LISTED COMPANY"
DRAWN = "DRAWN CANS ARE GENERIC · NO BRAND"
ILLUSTRATION = "ILLUSTRATION"
NOT_TO_SCALE = "NOT TO SCALE"

# ---------------------------------------------------------------- the dated "today" labels (THE DATE RULE)
SRC_FY26 = "FY2025-26 · GCMMF · 5 APR 2026"                     # sales 73,450 cr; brand > 1 lakh cr; 3.6M farmers; 31M L/day; 18 unions
SRC_BAHS = "BAHS 2026 · RELEASED 26 NOV 2026"                  # 253.81 MT; 492 g/day
SRC_80 = "GCMMF STATEMENT · 11 NOV 2026"                       # the 80% share (its own figure)
SRC_WEB = "AMUL.COM · READ 31 DEC 2026"                        # undated website figures (18,600 societies)
SRC_HIST = "AMUL DAIRY · HISTORY PAGE"                         # [AMULDAIRY-HIST] (undated page, read 31 Dec 2026)
SRC_NDDB = "NDDB"
SRC_KURIEN04 = "V. KURIEN · WORLD BANK CASE STUDY · MAY 2004"
SRC_PIB22 = "PIB · 7 SEP 2022"
SRC_DAHD = "DAHD YEAR-END REVIEW · DD NEWS · 16 DEC 2026"
SRC_WB98 = "WORLD BANK OED · 1998"
SRC_TIF19 = "S. NARAYANAN · THE INDIA FORUM · 2 DEC 2019"
SRC_FAT = "AS REPORTED · DESHGUJARAT · 2 DEC 2026"
SRC_UNI06 = "UNI · 20 MAR 2006"
SRC_CPI = "COMPUTED · CPI, WORLD BANK"
assert FY26["released"] == date(2026, 4, 5) and AMUL_WEB["read"] == date(2026, 12, 31)
assert CONSUMER_PRICE_NOV26["effective"] == date(2026, 11, 12)          # the statement itself: 11 Nov 2026 [GCMMF-PRICE-NOV26]
assert "11 Nov 2026" in QUOTES["gcmmf_80pct_2026"][2]

# ---------------------------------------------------------------- THE UNIT: ONE CAN = 250 LITRES; ONE POOL = 10,000 CANS
CAN_L = START["litres_a_day"]                                   # one drawn can = the whole June 1948 day (about 250 litres)
POOL_CANS = int(OLYMPIC_POOL_L / CAN_L)                         # 10,000 cans fill one Olympic pool (50 x 25 x 2 m)
CANS_TODAY = FY26["litres_a_day"] / CAN_L                       # 1,24,000 cans a day (FY2025-26)
POOLS_TODAY = FY26["litres_a_day"] / OLYMPIC_POOL_L             # 12.4 pools a day
CANS_END_1948 = START["litres_end_1948"] / CAN_L                # 20 cans (end of 1948)
CAN_M2 = OLYMPIC_POOL_L / 1000 / 2.0 / POOL_CANS                # at a pool's 2 m depth, one can's 250 litres cover 0.125 m2
CAN_SIDE_M = CAN_M2 ** 0.5                                      # a square 0.354 m on a side (the hook's true-scale tile)
assert CAN_L == 250 and POOL_CANS == 10_000 and CANS_TODAY == hook_ratio == 124_000 and round(POOLS_TODAY, 1) == 12.4
assert CANS_END_1948 == 20 == growth_1948 and abs(CAN_M2 - 0.125) < 1e-9 and round(CAN_SIDE_M, 3) == 0.354
assert abs(50 * 25 * 2 * 1000 - OLYMPIC_POOL_L) < 1e-6                 # 50 m x 25 m x 2 m = 2,500,000 litres
UNIT_CAN = "1 CAN = 250 LITRES"
UNIT_CAN_SUB = "THE WHOLE DAY OF JUNE 1948"
UNIT_POOL = "1 POOL = 10,000 CANS"
UNIT_POOL_SUB = "OLYMPIC POOL · 50 × 25 × 2 M · 25 LAKH LITRES"
TRUE_SCALE_NOTE = "TRUE SCALE · AREA AT A POOL'S 2 M DEPTH"
assert OLYMPIC_POOL_L / LAKH == 25

# ---------------------------------------------------------------- 1A: the hook (frame 0)
HOOK_Q = ("HOW DID 250 LITRES A DAY", "BECOME 3.1 CRORE?")
A_1948 = dict(head="JUNE 1948", fig="≈ 250 L", note1="A DAY · 2 VILLAGE SOCIETIES", note2="KAIRA UNION · " + SRC_HIST)
A_NOW = dict(head="FY2025-26", fig="3.1 CRORE", note1="LITRES EVERY DAY · 18 UNIONS", note2=SRC_FY26)
A_STEPS = [(10, "×10"), (100, "×100"), (1_000, "×1,000"), (10_000, "×10,000 = 1 POOL")]
A_TIMES = "×" + grp(hook_ratio)                                  # ×1,24,000
A_TIMES_SUB = "(1.24 LAKH TIMES)"
A_POOLS = f"{POOLS_TODAY:.1f} OLYMPIC POOLS"                     # 12.4 OLYMPIC POOLS
A_POOLS_SUB = "OF MILK · EVERY DAY"
A_SPECK = "THE 1948 DAY"
assert A_TIMES == "×1,24,000" and A_POOLS == "12.4 OLYMPIC POOLS" and hook_ratio / LAKH == 1.24
assert FY26["litres_a_day"] / CRORE == 3.1 and FY26["unions"] == 18

# ---------------------------------------------------------------- 1B: many hands; the three sealed cans (open questions)
B_HANDS = "NOT ONE HERO · MANY HANDS"
B_WHO = ["FARMERS", "MILK TESTERS", "ENGINEERS", "DONORS", "BUFFALOES"]
LOOPS = {   # (tag, title, sub, where answered): worded so no 3 spoken words repeat (rule 5; lines 7, 8, 9)
    "A": ("A", "SURPLUS MILK", "WHY IT NEARLY SANK THE UNION", "OPENED IN II"),
    "B": ("B", "OWNERSHIP", "WHOSE BRAND IS IT?", "WHERE DO THE RUPEES GO?", "OPENED IN III AND V"),
    "C": ("C", "LIMITS", "WHERE THE COPIES STRUGGLED", "OPENED IN VI"),
}
B_BRAND = ("AMUL BRAND: OVER ₹1 LAKH CRORE", SRC_FY26)
assert FY26["brand_floor_rs"] == 1 * LAKH_CRORE

# ---------------------------------------------------------------- 1C: Bombay's milk (1945)
C_HEAD = "BOMBAY'S MILK · 1945"
C_SCHEME = ("BOMBAY MILK SCHEME", "STARTED 1945 · GOVERNMENT OF BOMBAY")
C_ANAND = "ANAND"
C_KAIRA = "KAIRA DISTRICT (KHEDA)"
C_BOMBAY = "BOMBAY (NOW MUMBAI)"
C_KM = f"{ANAND_TO_BOMBAY_KM} KM"
C_POLSON = ("POLSON", f"PRIVATE DAIRY · SINCE {POLSON_FOUNDED}")
C_MIDDLE = "CONTRACTORS AND MIDDLEMEN"
C_PRICE = ("PRICE TO THE FARMER", "NOT FIXED")
C_QUOTE = "No one had taken the trouble to fix the price of milk to be paid to the producers."
C_QUOTE_SRC = "AMUL DAIRY · HISTORY PAGE"
assert C_QUOTE in _DOC and ANAND_TO_BOMBAY_KM == 427 and POLSON_FOUNDED == 1929 and BOMBAY_MILK_SCHEME_START == 1945

# ---------------------------------------------------------------- 1D: Samarkha and the strike
D_MEET = ("SAMARKHA VILLAGE", dmy(SAMARKHA_MEETING, True))       # FRI 4 JAN 1946
D_DEMAND = ("THE DEMAND", "THEIR OWN CO-OPERATIVE")
D_DAYS = f"{STRIKE_DAYS} DAYS"
D_STRIKE = "MILK STRIKE"
D_QUOTE = "The farmers called a 'milk strike'. It lasted 15 days. Not a drop of milk was sold to the milk merchants."
assert D_QUOTE in _DOC
assert STRIKE_DAYS == 15

# ---------------------------------------------------------------- 1E: accepted; registered; the founding chairman
E_ACCEPT = ("DEMAND ACCEPTED", "BY BOMBAY'S MILK COMMISSIONER")
E_REG = ("REGISTERED", dmy(REGISTERED, True))                    # SAT 14 DEC 1946
E_UNDER = "UNDER BOMBAY ACT VII OF 1925"
E_UNION = "THE KAIRA UNION"
E_CHAIR = ("TRIBHUVANDAS PATEL", "FOUNDING CHAIRMAN · 1903–1994")
assert REGISTERED_UNDER == "Section 10 of Bombay Act VII of 1925"
assert PEOPLE["Tribhuvandas K. Patel"]["born"] == 1903 and PEOPLE["Tribhuvandas K. Patel"]["died"] == 1994

# ---------------------------------------------------------------- 1F: June 1948 -> end of 1948 (cans on the unit)
F_JUNE = ("JUNE 1948", "≈ 250 L A DAY", "2 VILLAGE SOCIETIES")
F_DEC = ("DEC 1948", f"{START['litres_end_1948']:,} L A DAY", f"{START['farmers_end_1948']} FARMERS")
F_TIMES = f"×{growth_1948:.0f}"
F_TIMES_SUB = "IN ABOUT 6 MONTHS"
F_CANS = f"{CANS_END_1948:.0f} CANS"
F_NEXT = "NEXT: II · TOO MUCH MILK"
assert F_DEC[1] == "5,000 L A DAY" and F_DEC[2] == "432 FARMERS" and F_TIMES == "×20" and F_CANS == "20 CANS"

# ---------------------------------------------------------------- the J plaques (chapters) and U plaques (payoffs: drafts)
CHAPTERS = {
    1: ("I", "THE MIDDLEMAN PROBLEM", "1945–1948 · KAIRA DISTRICT"),
    2: ("II", "THE WINTER FLOOD", "1949–1955 · THE POWDER PLANT"),
    3: ("III", "THE ANAND PATTERN", "WHO OWNS WHAT"),
    4: ("IV", "OPERATION FLOOD", "1964–1996 · THE NATIONAL COPY"),
    5: ("V", "AMUL TODAY", "FY2025-26 · EVERY FIGURE DATED"),
    6: ("VI", "WHY IT WORKED", "AND WHERE IT FALLS SHORT"),
}
PAYOFF = {   # (kicker, line, accent line): drafts; a later stage may override one with PAYOFF_OVERRIDE in its own block
    1: ("CLOSED I · THE MIDDLEMAN PROBLEM", "A STRIKE, A UNION, ×20 BY DEC 1948", "FARMERS SELL TO THEIR OWN UNION"),
    2: ("CLOSED II · THE WINTER FLOOD", "WINTER MILK TURNED INTO POWDER", "ANSWER A: A DRYER FOR BUFFALO MILK"),
    3: ("CLOSED III · THE ANAND PATTERN", "SOCIETY · UNION · FEDERATION", "FARMERS OWN EVERY STEP"),
    4: ("CLOSED IV · OPERATION FLOOD", "21.2 TO 253.81 MILLION TONNES", "GIFTED POWDER BUILT DAIRIES"),
    5: ("CLOSED V · AMUL TODAY", "ITS OWN FIGURES, EACH DATED", "ABOUT 1 LITRE IN 20 OF INDIA'S MILK"),
    6: ("CLOSED VI · WHY IT WORKED", "OWN THE ROUTE TO THE CUSTOMER", "CHECK EVERY CLAIM'S SOURCE AND DATE"),
}
LEGEND = ("THE OTLA · L040", UNIT_CAN + " · " + UNIT_POOL, NOMINAL)
assert all(len(v[1]) <= 22 for v in CHAPTERS.values())

# ---------------------------------------------------------------- figures the voice says in II-VI (asserted now; stages 2-4 show them)
S2_WINTER = WINTER_YIELD_MULTIPLE                               # "about two and a half times"
S2_PLANT_LAKH = PLANT_1955["cost_rs"] / LAKH                    # "fifty lakh rupee plant"
S2_DONE = dmy(PLANT_1955["completed"], True)                    # MON 31 OCT 1955
S2_HELP = ("UNICEF", "NEW ZEALAND · COLOMBO PLAN", "FAO · TECHNICAL AID")
S2_NAME = ("AMUL", "FROM SANSKRIT 'AMULYA' = PRICELESS")
S2_QUOTE = QUOTES["snf_surplus"][0]
S2_KURIEN = ("VERGHESE KURIEN", "ENGINEER · ANAND FROM 13 MAY 1949", "MANAGER FROM APR 1950, LATER GENERAL MANAGER")
S2_DALAYA = ("H. M. DALAYA", "DAIRY TECHNOLOGIST · 1921–2004")
assert S2_WINTER == 2.5 and S2_PLANT_LAKH == 50 and SURPLUS_CRISIS_YEAR == 1953
assert PEOPLE["Verghese Kurien"]["arrived_anand"] == date(1949, 5, 13)
assert PEOPLE["H. M. (Harichand Megha) Dalaya"]["born"] == 1921 and PEOPLE["H. M. (Harichand Megha) Dalaya"]["died"] == 2004
S3_TIERS = ("VILLAGE SOCIETY", "DISTRICT UNION", "STATE FEDERATION")
S3_COUNTS = dict(farmers=FY26["farmers"], societies=VILLAGES["amul.com, read 31 Dec 2026"], unions=FY26["unions"], federation=1)
S3_PER_SOC = (round(farmers_per_society), round(litres_per_society, -2))      # 194 farmers, 1,700 litres a day (COMPUTED)
S3_QUOTES = (QUOTES["hire_fire"][0], QUOTES["first_find_a_bombay"][0])
assert S3_COUNTS["farmers"] / LAKH == 36 and S3_COUNTS["societies"] == 18_600 and S3_PER_SOC == (194, 1_700)
S4_NDDB = NDDB_FOUNDED
S4_1968 = INDIA_MILK_MT["1968-69"]
S4_1970_G = PER_CAPITA_G_DAY["1970"]
S4_MILKSHEDS = OF["milksheds"]["Phase I"]
S4_COOPS_1996 = OF["coops_1996"]
S4_COST_CR = round(of_invest_rs_crore, -2)
S4_GROWTH = ("UNDER 1% A YEAR", "OVER 4% A YEAR")
S4_NOW = INDIA_MILK_MT["2025-26"]
S4_X = round(india_x_since_1968)
S4_DAYS = round(days_now_for_1968_output)
S4_G = (PER_CAPITA_G_DAY["2025-26"], WORLD_AVG_G_DAY_2026)
S4_GCMMF = (GCMMF_FOUNDED, GCMMF_UNIONS[1973], GCMMF_TURNOVER_RS_CRORE["1973 (founding)"])
assert (S4_NDDB, S4_1968, S4_1970_G, S4_MILKSHEDS, S4_COOPS_1996, S4_COST_CR) == (1965, 21.2, 107, 18, 73_000, 1_700)
assert OF_GROWTH_PCT["1951-69"] < 1 < 4 < OF_GROWTH_PCT["1971-94"] and LARGEST_PRODUCER_SINCE == 1998
assert (S4_NOW, S4_X, S4_DAYS, S4_G, S4_GCMMF) == (253.81, 12, 30, (492, 333), (1973, 6, 121))
S5_SALES_CR = FY26["gcmmf_rs"] / CRORE
S5_GROWTH = FY26["gcmmf_growth_pct"]
S5_BRAND = "OVER ₹1 LAKH CRORE"
S5_USD = "OVER $10 BILLION"
S5_REAL_X = round(turnover_real_x)
S5_SHARE = FARMER_SHARE["11 Nov 2026, GCMMF statement"][0]
S5_ONE_IN = round(1 / gcmmf_share_of_india)
assert S5_SALES_CR == 73_450 and S5_GROWTH == 11.4 and S5_REAL_X == 15 and S5_SHARE == 80 and brand_usd_at_97 > 10e9
assert 20 <= 1 / gcmmf_share_of_india <= 23 and S5_ONE_IN in (21, 22)        # "about one litre in every twenty" (approximate)
S6_FAT = (round(fat_price_up * 100, 1), round(feed_up * 100, 1))                # +2.3% vs +11.6% (one union, one month)
S6_QUOTE = QUOTES["not_poverty_program"][0]
S6_RESIGNED = dmy(GOVERNANCE_2006["resigned"])                                  # 20 MAR 2006
S6_YEARS = years_since_registration
S6_LESSONS = ("WHOEVER OWNS THE ROUTE TO THE CUSTOMER KEEPS MOST OF THE VALUE",
              "POOLING GIVES SMALL PRODUCERS BARGAINING POWER",
              "FIXING A REAL BOTTLENECK BEATS A SLOGAN",
              "A BIG CLAIM DESERVES ITS SOURCE AND DATE")
assert S6_FAT == (2.3, 11.6) and S6_RESIGNED == "20 MAR 2006" and S6_YEARS == 80
assert S6_QUOTE == "Operation Flood is not an all purpose poverty removal program."
END_ROWS = (EDUCATION + " · " + NOT_LISTED, NOMINAL)
SF_1948 = ("1948", "2 VILLAGE SOCIETIES")
SF_TODAY = ("TODAY", "≈ 18,600 VILLAGE SOCIETIES · " + SRC_WEB)
assert VILLAGES["amul.com, read 31 Dec 2026"] == 18_600


# >>> STAGE-2 BLOCK BEGIN (insert_block40_s2.py)
# ======================================================================================================================
# ================================ STAGE-2 BLOCK (31 Dec 2026): chapters II and III (lines 24-51) ======================
# Every on-screen string of chapters II-III, built only from the MODEL BLOCK and stage 1's FILM BLOCK (no new research,
# no figure typed by hand). Worded for rule 5 (no 3 consecutive words of the line spoken while a text shows; quotes on
# RECREATION cards excepted). Inserted by insert_block40_s2.py; everything outside it is stage 1's facts.py (md5 asserted).
# ======================================================================================================================
SRC_PEOPLE = "AMUL DAIRY · LEADERSHIP PAGES"                    # [AMULDAIRY-PEOPLE] (Kurien, Patel, Dalaya pages; read 31 Dec 2026)
SRC_PATTERN = "NDDB · THE ANAND PATTERN"                       # [NDDB-PATTERN] (read 31 Dec 2026)
ROLE_ONLY = "ROLE AND DATES ONLY"
_KUR = PEOPLE["Verghese Kurien"]
_DAL = PEOPLE["H. M. (Harichand Megha) Dalaya"]
assert "Government Creamery" in _DOC and "unsuitable for spray-drying" in _DOC and "patronage bonus" in _DOC


def _frag(s):
    """a quoted fragment typed on a card, its marks stripped: it must stand word for word in the research docstring"""
    core = " ".join(s.replace("“", "").replace("”", "").replace("…", "").split())
    assert core in _DOC or core in " ".join(v[0] for v in QUOTES.values()), core
    return s


# ---------------------------------------------------------------- 2A: the engineer arrives (lines 24-25)
S2A_HEAD = "A GOVERNMENT CREAMERY · ANAND"                    # "to a Government Creamery" [AMULDAIRY-PEOPLE]; not "the ... creamery" (line 24)
S2A_DRAWN = ILLUSTRATION + " · A GENERIC CREAMERY"
S2A_KURIEN = (S2_KURIEN[0], S2_KURIEN[1])                      # VERGHESE KURIEN / ENGINEER · ANAND FROM 13 MAY 1949
S2A_ROLE = ("THE KAIRA UNION",) + tuple(S2_KURIEN[2].split(", "))   # MANAGER FROM APR 1950 / LATER GENERAL MANAGER
S2A_NOTE = ROLE_ONLY + " · AMUL DAIRY"                         # (Amul Dairy's leadership pages)
S2A_SIGN = "KAIRA UNION"
assert S2A_ROLE[1:] == ("MANAGER FROM APR 1950", "LATER GENERAL MANAGER") and "Apr 1950" in _KUR["roles"][1]
assert "13 MAY 1949" in S2A_KURIEN[1] and dmy(_KUR["arrived_anand"]) == "13 MAY 1949" and "engineer" in _KUR["roles"][0]

# ---------------------------------------------------------------- 2B: the buffalo; winter vs summer (lines 26-28)
S2B_HEAD = "THE BUFFALO"
S2B_SUMMER, S2B_WINTER = "SUMMER", "WINTER"
S2B_ROWS = (4, 10)                                              # a summer row of 4 cans, a winter pile of 2.5 rows (the RATIO only)
S2B_X = f"×{S2_WINTER:g}"                                       # ×2.5
S2B_X_SUB = "WINTER YIELD VS SUMMER"
S2B_RATIO = "ROWS SHOW THE RATIO, NOT LITRES"
S2B_1953 = f"BY {SURPLUS_CRISIS_YEAR}"
S2B_NOMKT = ("NO REGULAR MARKET", "FOR THE WINTER SURPLUS")      # "no regular market for the extra milk produced in winter"
assert S2B_ROWS[1] / S2B_ROWS[0] == S2_WINTER == 2.5 and S2B_X == "×2.5" and S2B_1953 == "BY 1953"
assert "no regular market for the extra milk produced in winter" in _DOC

# ---------------------------------------------------------------- 2C: milk spoils; buffalo milk thought unsuitable; Dalaya (29-31)
S2C_SPOILS, S2C_KEEPS = "SPOILS", "KEEPS"
S2C_POWDER, S2C_BUTTER = "POWDER", "BUTTER"
S2C_Q = [_frag("“…considered unsuitable"), _frag("for spray-drying due to"), _frag("its high fat content…”")]
S2C_Q_SRC = "AMUL DAIRY · H. M. DALAYA PAGE"
S2C_FAT = "BUFFALO MILK"
S2C_DALAYA = S2_DALAYA                                          # H. M. DALAYA / DAIRY TECHNOLOGIST · 1921–2004
S2C_NOTE = S2A_NOTE
S2C_DRYER = dict(title="SPRAY-DRYER", milk="MILK IN", air="HOT AIR", out="POWDER OUT", note=ILLUSTRATION + " · GENERIC")
_frag(" ".join(s.replace("“", "").replace("”", "").replace("…", "") for s in S2C_Q))
assert S2C_DALAYA == ("H. M. DALAYA", "DAIRY TECHNOLOGIST · 1921–2004") and (_DAL["born"], _DAL["died"]) == (1921, 2004)

# ---------------------------------------------------------------- 2D: help from outside; the ₹50 lakh plant; 31 Oct 1955 (32-34)
S2D_HEAD = "OUTSIDE HELP"
S2D_HELP = (("UNICEF", ""), ("NEW ZEALAND", "COLOMBO PLAN"), ("FAO", "TECHNICAL AID"))
S2D_LAKH = f"₹{S2_PLANT_LAKH:.0f} LAKH"                          # ₹50 LAKH ("A Rs.50 - lakh factory")
S2D_LAKH_Q = "₹?? LAKH"
S2D_LAKH_SUB = "POWDER + BUTTER PLANT"                          # not "powder and butter" (line 33)
S2D_PLAN = ILLUSTRATION + " · NOT THE REAL PLAN"
S2D_DONE = S2_DONE                                              # MON 31 OCT 1955
S2D_STAMP = "COMPLETED"
S2D_READY = "THE PLANT"
S2D_SAYS = ("AMUL SAYS", "A WORLD FIRST", "FOR BUFFALO-MILK PRODUCTS", "ITS OWN CLAIM · " + SRC_HIST)
assert PLANT_1955["help"] == ("UNICEF", "Government of New Zealand (Colombo Plan)", "FAO technical aid")
assert S2D_LAKH == "₹50 LAKH" and S2D_DONE == "MON 31 OCT 1955" and PLANT_1955["cost_rs"] == 50 * LAKH
assert "for the first time in the world" in _DOC and FIRST_IN_WORLD_CLAIM.startswith("Amul says")

# ---------------------------------------------------------------- 2E: the winter pile goes into the dryer; the name (35-36)
S2E_PILE = "THE WINTER SURPLUS"
S2E_YEAR = ("MILK ACCEPTED", "YEAR-ROUND")                       # "accept milk year-round" [AMULDAIRY-PEOPLE]; not "milk all year" (line 35)
S2E_PRICES = ("PRICES", "STEADIER")                             # PLANT_1955 what_changed
S2E_SRC = SRC_PEOPLE
S2E_NAME = BRAND_NAME["name"].upper()                           # AMUL (painted as a word: never the logo)
S2E_NAME_SUB = "'AMULYA' (SANSKRIT) = PRICELESS"                 # not "Sanskrit amulya, priceless" (line 36)
S2E_NAME_SRC = SRC_HIST
assert "accept milk year-round" in _DOC and "prices steadier" in PLANT_1955["what_changed"]
assert S2E_NAME == "AMUL" and BRAND_NAME["sanskrit"] == "Amulya = priceless" and "'Amulya'" in _DOC

# ---------------------------------------------------------------- 2F: the SNF line; answer A (37-38)
S2F_Q = [_frag("“The SNF surplus was created by the"), _frag("powder plant and was a source of"),
         _frag("powerful competitive advantage"), _frag("vis-à-vis the traditional competitors.”")]
S2F_Q_SRC = SRC_KURIEN04
S2F_SNF = "SNF = SOLIDS-NOT-FAT"
S2F_ANS = ("A · SURPLUS MILK", "DRIED INTO POWDER", "ANSWERED IN II")
S2F_NEXT = "NEXT: III · THE ANAND PATTERN"
assert " ".join(s.strip("“”") for s in S2F_Q) == QUOTES["snf_surplus"][0] and QUOTES["snf_surplus"][2] == "May 2004"

# ---------------------------------------------------------------- 3A: the village society; a share; the daily can (39-40)
S3A_HEAD = "TIER 1 · A VILLAGE SOCIETY"                         # not "the village society" (line 40)
S3A_SIGN = "SOCIETY"
S3A_BOOK = ("MEMBER'S", "PASSBOOK")
S3A_PAGE = ("MEMBER", "1 SHARE", "PAID")
S3A_RULE = ("MEMBERSHIP", "BUY 1 SHARE", "SELL MILK ONLY TO THE SOCIETY")
S3A_DAILY = "DAILY"
S3A_SRC = SRC_PATTERN
assert "buying a share and committing to sell milk only to the society" in _DOC and "every day" in _DOC

# ---------------------------------------------------------------- 3B: tested and paid; the bonus; open to all, one vote (41-43)
S3B_HEAD = "PAY · BONUS · VOTE"
S3B_SLIP = ("PAYMENT SLIP", "PAID ON FAT % + SNF %", "SNF = SOLIDS-NOT-FAT")
S3B_BONUS = ("YEAR-END BONUS", "SHARED BY LITRES POURED")         # "patronage bonus based on the quantity of milk poured"
S3B_MEMBERS = (3, 2, 1)                                         # an ILLUSTRATION: three members' cans (and bonus coins in proportion)
S3B_ILLUS = ILLUSTRATION + " · 3 MEMBERS"
S3B_OPEN = ("OPEN TO ALL", "REGARDLESS OF CASTE,", "CREED OR COMMUNITY")
S3B_VOTE = ("ONE VOTE EACH", "WHATEVER THEY POUR")               # not "one member, one vote" (line 43)
assert "payments based on the percentage of fat and SNF" in _DOC and "quantity of milk poured" in _DOC
assert "regardless of caste, creed or community" in _DOC and "one man one vote" in _DOC

# ---------------------------------------------------------------- 3C: union and federation; milk out, money back (44-45)
S3C_SOC = "SOCIETIES"
S3C_UNION = ("DISTRICT UNION", "OWNED BY THE SOCIETIES", "PROCESSING · FEED", "VET CARE · BREEDING")
S3C_FED = ("STATE FEDERATION", "OWNED BY THE UNIONS", "ONE BRAND")
S3C_MILK, S3C_MONEY = "MILK", "MONEY"
S3C_SRC = SRC_PATTERN
assert "owned by dairy cooperative societies" in _DOC and "provides feed, veterinary care and AI" in _DOC
assert "under one brand" in TIERS[2]

# ---------------------------------------------------------------- 3D: who runs it; Kurien's words; answer B part 1 (46-48)
S3D_HEAD = "WHO HIRES WHOM"
S3D_FARMERS = "MEMBERS"
S3D_BOARD = ("THE BOARD", "ELECTED BY MEMBERS")
S3D_PROS = ("PROFESSIONALS", "HIRED BY THE BOARD")
S3D_ACC = ("ACCOUNTABLE TO ELECTED LEADERS", SRC_PATTERN)         # "professionals are accountable to leaders elected by producers"
S3D_Q1 = [_frag("“They can hire me,"), _frag("they can fire me.”")]
S3D_Q1_HDR = "V. KURIEN · RECALLING 1964"
S3D_Q2 = [_frag("“In order to create an Anand"), _frag("(milk production system) it is"),
          _frag("important to first find a Bombay"), _frag("(milk demand system).”")]
S3D_Q2_HDR = "V. KURIEN · MAY 2004"
S3D_SRC = SRC_KURIEN04
S3D_ANS = ("B · PART 1 OF 2", "OWNERS: THE FARMERS", "WHERE THE RUPEES GO: SEE V")
assert " ".join(s.strip("“”") for s in S3D_Q1) == QUOTES["hire_fire"][0] and "1964" in QUOTES["hire_fire"][1]
assert " ".join(s.strip("“”") for s in S3D_Q2) == QUOTES["first_find_a_bombay"][0]
assert "professionals are accountable to leaders elected by producers" in _DOC

# ---------------------------------------------------------------- 3E: the pyramid with real counts; the average society (49-50)
S3E_HEAD = "FOUR TIERS · TODAY"
S3E_NTS = "AREAS " + NOT_TO_SCALE
S3E_TIERS = (   # (figure on the tier, words beside it, dated source)
    (f"{S3_COUNTS['farmers'] / LAKH:.0f} LAKH", "FARMERS", SRC_FY26),
    (f"≈ {grp(S3_COUNTS['societies'])}", "VILLAGE SOCIETIES", SRC_WEB),
    (f"{S3_COUNTS['unions']}", "DISTRICT UNIONS", SRC_FY26),
    (f"{S3_COUNTS['federation']}", "FEDERATION · GCMMF", "ONE BRAND"),
)
S3E_AVG = "THE AVERAGE SOCIETY"
S3E_FARMERS = f"≈ {S3_PER_SOC[0]} FARMERS"
S3E_LITRES = f"≈ {grp(S3_PER_SOC[1])} L A DAY"
S3E_CANS_N = S3_PER_SOC[1] / CAN_L                              # 6.8 cans on the unit
S3E_CANS = f"= {S3E_CANS_N:.1f} CANS · " + UNIT_CAN
S3E_AVG_NOTE = (f"AVERAGES · {COMPUTED}", f"36 LAKH ÷ {grp(VILLAGES['Sep 2024 (GCMMF AGM)'])} · 3.1 CRORE L ÷ "
                f"{grp(VILLAGES['Sep 2024 (GCMMF AGM)'])}")
assert [t[0] for t in S3E_TIERS] == ["36 LAKH", "≈ 18,600", "18", "1"]
assert S3E_FARMERS == "≈ 194 FARMERS" and S3E_LITRES == "≈ 1,700 L A DAY" and abs(S3E_CANS_N - 6.8) < 1e-9
assert FY26["farmers"] / LAKH == 36 and FY26["litres_a_day"] / CRORE == 3.1 and VILLAGES["Sep 2024 (GCMMF AGM)"] == 18_600

# ---------------------------------------------------------------- 3F: the copies; hand-off (51)
S3F_MODEL = "THE ANAND PATTERN"
S3F_COPIES = ILLUSTRATION + " · COPIES"
S3F_NEXT = "NEXT: IV · OPERATION FLOOD"
assert NDDB_FOUNDED == 1965
# <<< STAGE-2 BLOCK END


# >>> STAGE-3 BLOCK BEGIN (insert_block40_s3.py)
# ======================================================================================================================
# ================================ STAGE-3 BLOCK (31 Dec 2026): chapters IV and V (lines 52-77) ========================
# Every on-screen string of chapters IV-V, built only from the MODEL BLOCK, stage 1's FILM BLOCK and the STAGE-2 BLOCK (no
# new research, no figure typed by hand). Worded for rule 5 (no 3 consecutive words of the line spoken while a text shows;
# quotes on RECREATION cards excepted). Inserted by insert_block40_s3.py; everything outside it is stage 2's facts.py (md5
# asserted).
# ======================================================================================================================
_LO = " ".join(LEFT_OUT.split())
SRC_NDDB_OF = "NDDB · OPERATION FLOOD"                           # [NDDB-OF] (read 31 Dec 2026)
SRC_GCMMF23 = "GCMMF STATEMENT · 19 AUG 2023"                   # [GCMMF-AGM49] (six unions and Rs 121 crore in 1973)
SRC_PIB24 = "PIB · 25 NOV 2024"                                 # [PIB-2024] (largest producer since 1998)
SRC_KTABLE = "V. KURIEN · MAY 2004 · TABLE 2"                   # Kurien's Operation Flood table [KURIEN-WB-2004]
assert "GCMMF 49th AGM statement, 19 Aug 2023" in _DOC and "turnover of Rs. 121 crores" in _DOC
assert "25 Nov 2024" in _DOC and "World's largest producer of milk since 1998" in _DOC
GLASS_FULL_G = 500                  # a DRAWING scale (not a fact): one drawn glass holds 500 g; 4B and 4F use the same glass
KG_PER_L = 1.03                     # the MODEL BLOCK's own conversion in gcmmf_share_of_india (litres x 1.03 kg)
assert abs(FY26["litres_a_day"] * 365 * KG_PER_L / (INDIA_MILK_MT["2025-26"] * 1e9) - gcmmf_share_of_india) < 1e-12
assert max(PER_CAPITA_G_DAY.values()) < GLASS_FULL_G


def _dash(s):
    return s.replace("-", "–")


# ---------------------------------------------------------------- 4A: 1964, the decision (nobody named); NDDB 1965, Anand (52-53)
S4A_HEAD = "A NATIONAL COPY"                                    # not "copy the model nationally" (line 52)
S4A_YEAR = int(CHAPTERS[4][2][:4])                              # 1964 (the J4 board's first year)
S4A_1964 = f"{S4A_YEAR}"
S4A_DECIDE = ("THE DECISION", "COPY IT ACROSS INDIA")           # "the government decided to copy the model nationally"; nobody named
S4A_DECIDE_SRC = SRC_KURIEN04                                    # his account of 1964 (the listener is NOT named)
S4A_MODEL = S3F_MODEL                                            # THE ANAND PATTERN (3F's stamp)
S4A_COPIES = S3F_COPIES                                          # ILLUSTRATION · COPIES
S4A_NDDB = "NDDB"
S4A_1965 = f"{S4_NDDB}"
S4A_NDDB_SUB = "FOUNDED AT ANAND"                               # not "set up at Anand" (line 53)
S4A_NDDB_SRC = SRC_HIST + " · " + SRC_PIB22
assert S4A_YEAR == 1964 and "in 1964 the government decided to copy the model nationally; NDDB was set up in 1965" in _LO
assert "1965 The National Dairy Development Board (NDDB) was established at Anand" in _DOC and S4A_1965 == "1965"

# ---------------------------------------------------------------- 4B: India's milk in MILLION TONNES; glasses 124 g -> 107 g (54-55)
S4B_HEAD = "INDIA'S MILK"                                       # not "short of milk" (line 54)
S4B_UNIT = "MILLION TONNES A YEAR"
S4B_AXIS = (0, 260, 50)                                          # one axis from 0 for every bar (4B and 4E)
S4B_YEARS = (1950, 2027, 10)                                     # bars spaced by real years (fiscal year starts + 0.75)
CHART = [   # (fiscal year, x position in years, million tonnes, its source) - the bars of 4B / 4E, every value from INDIA_MILK_MT
    ("1950-51", 1950.75, INDIA_MILK_MT["1950-51"], SRC_PIB22),
    ("1968-69", 1968.75, INDIA_MILK_MT["1968-69"], SRC_PIB22),
    ("1979-80", 1979.75, INDIA_MILK_MT["1979-80"], SRC_PIB22),
    ("1989-90", 1989.75, INDIA_MILK_MT["1989-90"], SRC_PIB22),
    ("1995-96", 1995.75, INDIA_MILK_MT["1995-96"], SRC_NDDB),
    ("2010-11", 2010.75, INDIA_MILK_MT["2010-11"], SRC_NDDB),
    ("2020-21", 2020.75, INDIA_MILK_MT["2020-21"], SRC_NDDB),
    ("2025-26", 2025.75, INDIA_MILK_MT["2025-26"], SRC_BAHS),
]
CHART_LBL = [f"{v:g}" for (_y, _x, v, _s) in CHART]              # 17 · 21.2 · 30.4 · 51.4 · 66.2 · 121.8 · 210 · 253.81
S4B_1968 = (CHART_LBL[1], "1968-69 · " + SRC_PIB22)              # 21.2 (lands on "twenty-one")
S4B_GLASS = (("1950-51", PER_CAPITA_G_DAY["1950-51"]), ("1970", PER_CAPITA_G_DAY["1970"]))
S4B_G_LBL = tuple(f"{g} G" for (_y, g) in S4B_GLASS)             # 124 G · 107 G
S4B_G_HEAD = "CONSUMPTION, PER PERSON"                          # "per capita consumption" [PIB-2022]; not "milk per person" (line 55)
S4B_G_SUB = "G A DAY · " + SRC_PIB22
S4B_G_SCALE = f"1 GLASS = {GLASS_FULL_G} G · TO SCALE"
assert [y for (y, *_r) in CHART] == ["1950-51", "1968-69", "1979-80", "1989-90", "1995-96", "2010-11", "2020-21", "2025-26"]
assert CHART_LBL == ["17", "21.2", "30.4", "51.4", "66.2", "121.8", "210", "253.81"] and S4B_AXIS[1] > INDIA_MILK_MT["2025-26"]
assert S4B_G_LBL == ("124 G", "107 G") and "per capita consumption of milk in the country was only 124 grams per day" in _DOC
assert "By 1970, this figure had dropped to 107 grams per day" in _DOC

# ---------------------------------------------------------------- 4C: the gift, sold in the cities; 18 milksheds; the pump (56-59)
S4C_HEAD = "OPERATION FLOOD"
S4C_PHASE = "PHASE I · " + _dash(OF["phase1"][:9]) + " · PAID FOR BY A GIFT"      # PHASE I · 1970–1980 · PAID FOR BY A GIFT
S4C_GIFT = ("THE GIFT", "SKIMMED MILK POWDER · BUTTER OIL", "FROM THE EEC, THROUGH THE WFP")   # not "gifted by the" (line 57)
S4C_GIFT_SRC = SRC_NDDB_OF
S4C_SOLD = ("SOLD IN THE CITIES", "THE PROCEEDS BUILT DAIRIES")  # [TIF-2019] "to urban centres"; WB OED "food aid sold"
S4C_SOLD_SRC = SRC_TIF19
S4C_SHEDS = f"{S4_MILKSHEDS} MILKSHEDS"                         # 18 MILKSHEDS (lands on "eighteen")
S4C_SHEDS_SUB = "TIED TO THE 4 BIG CITIES · " + SRC_NDDB_OF       # not "linked to the four metro cities" (line 58)
S4C_METROS = ("DELHI", "MUMBAI", "KOLKATA", "CHENNAI")
S4C_MAP_NOTE = "SCHEMATIC · " + NOT_TO_SCALE + " · PLACES ILLUSTRATIVE"
S4C_Q = [_frag("“External resource support is required for"), _frag("priming the pump and must be used to enable"),
         _frag("and enhance domestic production rather than"), _frag("to promote disabling dependence.”")]
S4C_Q_HDR = "V. KURIEN · MAY 2004"
S4C_Q_SRC = SRC_KURIEN04
assert OF["phase1_funding"].endswith("skimmed milk powder and butter oil gifted by the EEC through the World Food Programme")
assert S4C_PHASE.startswith("PHASE I · 1970–1980") and "Delhi, Mumbai, Kolkata and Chennai" in _DOC and S4C_SHEDS == "18 MILKSHEDS"
assert '"to urban centres"' in _DOC and "the proceeds of such sale to build milk-processing capacity" in _DOC
assert " ".join(s.strip("“”") for s in S4C_Q) == QUOTES["pump_priming"][0]

# ---------------------------------------------------------------- 4D: GCMMF 1973; the union ladder; World Bank; societies; cost (60-62)
S4D_1973 = f"{S4_GCMMF[0]}"
S4D_UNION = "UNION"
S4D_LADDER = [   # (count label, year, source): the label and its year change at the same moment
    (f"{GCMMF_UNIONS[1973]} UNIONS", "1973", SRC_GCMMF23),
    (f"{GCMMF_UNIONS[2006]} UNIONS", "2006", SRC_UNI06),
    (f"{GCMMF_UNIONS[2026]} UNIONS", _dash("2023-26"), SRC_FY26),
]
S4D_LADDER_N = (GCMMF_UNIONS[1973], GCMMF_UNIONS[2006], GCMMF_UNIONS[2026])
S4D_FED = ("GCMMF", "TO MARKET JOINTLY")                         # "established in 1973 to jointly market" [KURIEN-WB-2004]
S4D_121 = f"₹{S4_GCMMF[2]} CRORE"                                # ₹121 CRORE (never ₹49 crore)
S4D_121_SUB = "FIRST-YEAR TURNOVER"
S4D_121_SRC = SRC_GCMMF23
S4D_WB = ("THE WORLD BANK", "LOANS FROM MAR 1974 · 5 PROJECTS", "$360 MILLION IN PHASE III")   # not "World Bank loans" (line 61)
S4D_WB_SRC = SRC_WB98 + " · " + SRC_KURIEN04.replace(" · WORLD BANK CASE STUDY", "")
S4D_SOC_HEAD = "VILLAGE SOCIETIES IN THE SCHEME"
S4D_SOC = [(grp(OF_TABLE[p]["dcs_thousand"] * 1000), d) for p, d in (("Phase I", "MAR 1981"), ("Phase II", "MAR 1985"),
                                                                       ("Phase III", "MAR 1996"))]
S4D_SOC_N = tuple(OF_TABLE[p]["dcs_thousand"] for p in ("Phase I", "Phase II", "Phase III"))
S4D_SOC_SRC = SRC_KTABLE
S4D_73K = f"≈ {grp(S4_COOPS_1996)}"                              # ≈ 73,000 (lands on "seventy-three")
S4D_73K_SUB = "BY 1996 · " + SRC_PIB22
S4D_COST = f"≈ ₹{grp(S4_COST_CR)} CRORE"                         # ≈ ₹1,700 CRORE (lands on "seventeen")
S4D_COST_SUB = "3 PHASES · " + _dash(f"{OF['launched']}-{OF['ended']}") + " · NOMINAL"
S4D_COST_SRC = SRC_KTABLE + " · AMUL DAIRY"
assert S4D_1973 == "1973" and S4D_121 == "₹121 CRORE" and [s[0] for s in S4D_LADDER] == ["6 UNIONS", "12 UNIONS", "18 UNIONS"]
assert OF["world_bank_projects_from"] == "March 1974 (five projects)" and OF["world_bank_phase3_usd"] == 360 * M
assert "five dairy development projects" in _DOC and "US$360 million from the World Bank" in _DOC
assert "to jointly market" in _DOC
assert S4D_SOC == [("13,300", "MAR 1981"), ("34,500", "MAR 1985"), ("72,500", "MAR 1996")]
assert "July 1970 - March 1981" in _DOC and "Oct 1979 - Mar 1985" in _DOC and "Apr 1985 - Mar 1996" in _DOC
assert S4D_73K == "≈ 73,000" and S4D_COST == "≈ ₹1,700 CRORE" and S4D_COST_SUB == "3 PHASES · 1970–1996 · NOMINAL"

# ---------------------------------------------------------------- 4E: growth; largest since 1998; 253.81 MT; ×12; ≈ 30 days (63-66)
S4E_HEAD = S4B_HEAD
S4E_GROWTH = ((S4_GROWTH[0], _dash("1951-69")), (S4_GROWTH[1], _dash("1971-94")))   # UNDER 1% A YEAR (1951–69) -> OVER 4% (1971–94)
S4E_GROWTH_SRC = SRC_WB98
S4E_OF = "OPERATION FLOOD · " + _dash(f"{OF['launched']}-{OF['ended']}")
S4E_1998 = ("LARGEST PRODUCER", f"SINCE {LARGEST_PRODUCER_SINCE}", SRC_PIB24)   # not "largest milk producer" (line 64)
S4E_NOW = (CHART_LBL[-1], "MILLION TONNES", "2025-26", SRC_BAHS)  # 253.81 (lands on "two hundred")
S4E_X = (f"×{S4_X}", "SINCE 1968-69 · " + COMPUTED)               # ×12 (lands on "twelve")
S4E_DAYS = (f"≈ {S4_DAYS} DAYS", "FOR ALL OF 1968-69's MILK, NOW", COMPUTED + f" · {S4_1968:g} ÷ {S4_NOW:g} × 365")
S4E_SRC = "BARS: " + SRC_PIB22 + " · " + SRC_NDDB + " · BAHS 2026"
assert OF_GROWTH_PCT["1951-69"] < 1 and OF_GROWTH_PCT["1971-94"] > 4 and S4E_GROWTH[0][1] == "1951–69"
assert S4E_OF == "OPERATION FLOOD · 1970–1996" and S4E_1998[1] == "SINCE 1998" and S4E_NOW[0] == "253.81"
assert S4E_X[0] == "×12" and S4E_DAYS[0] == "≈ 30 DAYS" and round(S4_1968 / S4_NOW * 365) == 30

# ---------------------------------------------------------------- 4F: availability vs the world; hand-off (67-68)
S4F_AV = ("AVAILABILITY", "NOT WHAT EACH PERSON DRINKS", "= PRODUCTION ÷ POPULATION")
S4F_G = ((f"{S4_G[0]} G A DAY", "INDIA · 2025-26", SRC_BAHS), (f"{S4_G[1]} G", "WORLD AVERAGE", SRC_DAHD))
S4F_SCALE = S4B_G_SCALE
S4F_NEXT = "NEXT: V · AMUL TODAY"                                 # not "what did the Gujarat federation become" (line 68)
assert S4F_G[0][0] == "492 G A DAY" and S4F_G[1][0] == "333 G" and "Per capita milk availability stood at 492 grams" in _DOC
assert "global average of 333 grams" in _DOC

# ---------------------------------------------------------------- 5A: the dated year; two measures, two ledgers (69-71)
S5A_HEAD = "ITS OWN BOOKS"                                         # not "by its own latest" (line 69)
S5A_FY = "FY2025-26"
S5A_REL = "RELEASED " + dmy(FY26["released"]) + " · GCMMF"        # RELEASED 5 APR 2026 · GCMMF
S5A_L1 = ("GCMMF'S OWN SALES", "THE FEDERATION ALONE")           # not "the federation's own sales" (line 70)
S5A_L1_FIG = f"₹{grp(S5_SALES_CR)} CRORE"                         # ₹73,450 CRORE (lands on "seventy-three")
S5A_L1_UP = f"+{S5_GROWTH:g}%"                                    # +11.4% (lands on "eleven")
S5A_L1_PREV = f"ON ₹{grp(FY26['gcmmf_prev_rs'] / CRORE)} CRORE · FY2024-25"
S5A_L2 = ("AMUL BRAND", "GCMMF + MEMBER UNIONS")                  # un-duplicated, everything under the brand
S5A_L2_FIG = S5_BRAND                                             # OVER ₹1 LAKH CRORE (lands on "over")
S5A_L2_USD = S5_USD                                               # OVER $10 BILLION (lands on the second "Over")
S5A_SRC = SRC_FY26
S5A_TWO = ("TWO MEASURES", "NEVER ADDED TOGETHER")
assert S5A_REL == "RELEASED 5 APR 2026 · GCMMF" and S5A_L1_FIG == "₹73,450 CRORE" and S5A_L1_UP == "+11.4%"
assert S5A_L1_PREV == "ON ₹65,911 CRORE · FY2024-25" and S5A_L2_FIG == "OVER ₹1 LAKH CRORE" and S5A_L2_USD == "OVER $10 BILLION"

# ---------------------------------------------------------------- 5B: 36 lakh farmers, 18 unions, 3.1 crore litres = 12.4 pools (72)
S5B_FARMERS = (f"{FY26['farmers'] / LAKH:.0f} LAKH", "FARMERS")
S5B_UNIONS = (f"{FY26['unions']}", "UNIONS")
S5B_LITRES = f"{FY26['litres_a_day'] / CRORE:g} CRORE L A DAY"    # 3.1 CRORE L A DAY (lands on "three")
S5B_POOLS = f"= {POOLS_TODAY:.1f} POOLS"                         # = 12.4 POOLS (lands on "litres")
S5B_SRC = SRC_FY26
S5B_UNIT = (UNIT_POOL, UNIT_POOL_SUB)
S5B_SPECK = ("THE 1948 DAY", "ONE CAN")
assert (S5B_FARMERS[0], S5B_UNIONS[0], S5B_LITRES, S5B_POOLS) == ("36 LAKH", "18", "3.1 CRORE L A DAY", "= 12.4 POOLS")

# ---------------------------------------------------------------- 5C: about fifteen times the first year, after inflation (73)
S5C_HEAD = "IN REAL TERMS"                                        # not "after inflation" as a heading (line 73)
S5C_COIN_CR = round(turnover_1973_in_2025_rs_crore, -1)          # one coin = GCMMF's 1973 turnover in 2025 rupees (≈ ₹4,780 crore)
S5C_COINS = round(turnover_real_x, 1)                            # 15.4 coins for FY2025-26 (15 and a part)
S5C_1973 = ("1973 · FIRST YEAR", f"₹{S4_GCMMF[2]} CRORE THEN", f"≈ ₹{grp(S5C_COIN_CR)} CRORE IN 2025 RUPEES")
S5C_NOW = ("FY2025-26", S5A_L1_FIG, SRC_FY26)
S5C_COIN = f"1 COIN = ≈ ₹{grp(S5C_COIN_CR)} CRORE (2025 ₹)"
S5C_X = (f"≈ {S5_REAL_X}×", "AFTER INFLATION", SRC_CPI)          # ≈ 15× (lands on "fifteen")
assert S5C_COIN_CR == 4_780 and S5C_COINS == 15.4 and S5C_X[0] == "≈ 15×" and SRC_CPI == "COMPUTED · CPI, WORLD BANK"

# ---------------------------------------------------------------- 5D: where the rupees go, as GCMMF says it; answer B, part 2 (74-75)
S5D_HEAD = "WHERE THE RUPEES GO"                                  # not "where does the money go" (line 74)
S5D_BAR = "100 SQUARES = ₹100 PAID BY CONSUMERS"
S5D_80 = f"{S5_SHARE}%"                                          # 80% (lands on "eighty")
S5D_80_SUB = "TO FARMERS, GCMMF SAYS"
S5D_80_SRC = SRC_80
S5D_OWN = ("GCMMF'S OWN FIGURE", "NOT AN AUDIT")                  # two lines (line 75 says "its own figure, not an independent audit")
S5D_Q = [_frag("“Under the Amul cooperative structure,"), _frag("80% of the revenue generated from"),
         _frag("consumers is returned to its 3.6 million"), _frag("(36 lakh) milk producers.”")]
S5D_Q_HDR = "GCMMF · 11 NOV 2026 · VIA DESHGUJARAT"
S5D_ANS = ("B · PART 2 OF 2", "THE RUPEES: 80% TO FARMERS", "BY GCMMF'S OWN ACCOUNT")   # not "back to farmers" (line 74)
assert " ".join(s.strip("“”") for s in S5D_Q) == QUOTES["gcmmf_80pct_2026"][0] and QUOTES["gcmmf_80pct_2026"][2] == "11 Nov 2026"
assert S5D_80 == "80%" and FARMER_SHARE["11 Nov 2026, GCMMF statement"] == (80, 80)

# ---------------------------------------------------------------- 5E: about one litre in twenty of India's milk (76)
_PCT = round(gcmmf_share_of_india * 100)                         # 5 (%)
S5E_ONE_IN = 100 // _PCT                                          # 20
S5E_HEAD = "INDIA'S MILK"
S5E_YEAR = "2025-26 · " + SRC_BAHS
S5E_ALL = (f"{S4_NOW:g} MILLION TONNES", SRC_BAHS)
S5E_GCMMF = ("GCMMF: " + S5B_LITRES, SRC_FY26)
S5E_ONE = f"≈ 1 LITRE IN {S5E_ONE_IN}"                           # ≈ 1 LITRE IN 20 (lands on "one")
S5E_ONE_SUB = "OF ALL MILK MADE IN INDIA"                        # not "of India's milk" (line 76)
S5E_NOTE = (COMPUTED + " · APPROXIMATE", f"3.1 CRORE L × 365 × {KG_PER_L:g} KG ÷ {S4_NOW:g} MILLION TONNES")
S5E_DROP = f"EACH DROP = 1/{S5E_ONE_IN} OF THE TOTAL"
assert _PCT == 5 and S5E_ONE == "≈ 1 LITRE IN 20" and S5E_NOTE[1] == "3.1 CRORE L × 365 × 1.03 KG ÷ 253.81 MILLION TONNES"

# ---------------------------------------------------------------- 5F: hand-off (77)
S5F_C = LOOPS["C"]                                                # C · LIMITS · WHERE THE COPIES STRUGGLED · OPENED IN VI (still sealed)
S5F_NEXT = "NEXT: VI · WHY IT WORKED"                             # not "why did it work" (line 77)

# ---------------------------------------------------------------- U5's payoff: the computed share keeps its label
PAYOFF_OVERRIDE = {5: (PAYOFF[5][0], PAYOFF[5][1], f"≈ 1 LITRE IN {S5E_ONE_IN} OF INDIA'S MILK · {COMPUTED}")}
assert PAYOFF_OVERRIDE[5][2] == "≈ 1 LITRE IN 20 OF INDIA'S MILK · COMPUTED"
# <<< STAGE-3 BLOCK END


# >>> STAGE-4 BLOCK BEGIN (insert_block40_s4.py)
# ======================================================================================================================
# ================================ STAGE-4 BLOCK (31 Dec 2026): chapter VI (lines 78-93) and the finale (94-95) ========
# Every on-screen string of chapter VI and the finale, built only from the MODEL BLOCK, stage 1's FILM BLOCK and the
# STAGE-2 / STAGE-3 BLOCKS (no new research, no figure typed by hand). Worded for rule 5 (no 3 consecutive words of the
# line spoken while a text shows; quotes on RECREATION cards excepted). Honest limits: each attributed and dated, factual.
# Inserted by insert_block40_s4.py; everything outside it is stage 3's facts.py (md5 asserted).
# ======================================================================================================================
_CARE = " ".join(CARE.split())
_STORY = " ".join(STORY.split())
_K = PEOPLE["Verghese Kurien"]

# ---------------------------------------------------------------- 6A: why it worked (78-79): 1C's chain without the middlemen
S6A_HEAD = "WHY IT WORKED"                                       # (J6's own title; line 78 says "It worked because")
S6A_OLD = ("1945 · 1C", "VILLAGES", "CONTRACTOR", "MIDDLEMAN", C_POLSON[0])    # 1C's chain, recalled
S6A_OLD_NOTE = "PRIVATE BUYERS IN BETWEEN"
S6A_NEW = "THE FARMERS' OWN ROUTE"                               # not "the whole route to the customer" (line 78)
S6A_STEPS = ("SOCIETY", "UNION DAIRY", "BRAND", "MARKET")        # the steps (single words or two: rule 5)
S6A_OWNED = "EVERY STEP OWNED BY THE FARMERS"                   # not "the farmers owned" (line 78)
S6A_OWNED_SRC = SRC_PATTERN
S6A_WHY = (("THE DRYER", "FOR BUFFALO MILK · 1955"),
           ("ONE SELLER", "UNIONS MARKET JOINTLY"),
           ("AN ELECTED BOARD", "IT HIRES THE MANAGERS"))           # not "the unions sold as one" / "managers answered" (79)
assert "established in 1973 to jointly market" in _DOC and "professionals are accountable to leaders elected by producers" in _DOC

# ---------------------------------------------------------------- 6B: outside money at both moments; a sheltered market (80-81)
S6B_HEAD = "OUTSIDE MONEY · TWICE"                               # not "outside money helped" (line 80)
S6B_1955 = ("1955 · " + S2D_LAKH_SUB, "UNICEF · NEW ZEALAND · FAO")          # not "the powder plant" (line 80)        # 2D's three crates (S2D_HELP)
S6B_OF = ("1970–1996 · OPERATION FLOOD", "EEC GIFT VIA THE WFP · WORLD BANK LOANS")   # 4C's sacks and drums; 4D's loans
S6B_SRC = SRC_HIST + " · " + SRC_NDDB_OF + " · " + SRC_WB98
S6B_WALL = ("A PROTECTED MARKET", "INDIAN DAIRY · ILLUSTRATION")    # the yard's wall: an ILLUSTRATION of her point
S6B_Q = [_frag("“…nurtured in a context where"), _frag("Indian dairy was sheltered"), _frag("from global competition…”")]
S6B_Q_HDR = "S. NARAYANAN · ECONOMIST · THE INDIA FORUM · 2 DEC 2019"
S6B_ROLE = ("SUDHA NARAYANAN", "ECONOMIST · HER OWN PUBLISHED WORDS")
assert S2D_HELP[0][0] == "UNICEF" and S2D_HELP[1][0] == "NEW ZEALAND" and S2D_HELP[2][0] == "FAO"
assert "(a protected market, a growing city demand)" in _CARE and "Sudha Narayanan (economist)" in _DOC and "2 Dec 2019" in _DOC and "World Bank loans" in _DOC
assert OF["launched"] == 1970 and OF["ended"] == 1996

# ---------------------------------------------------------------- 6C: copies did not succeed everywhere; ANSWER C (82-84)
S6C_HEAD = "NOT EVERYWHERE"                                      # not "did not succeed everywhere" (line 82)
S6C_COPIES = ILLUSTRATION + " · COPIES"
S6C_WB = (SRC_WB98, "STATE INTERFERENCE", "IN APPOINTMENTS, STAFFING, PRICES")   # "Where state governments interfere in
S6C_CRIT = ("CRITICS · AS S. NARAYANAN REPORTS · 2019", "POLITICS · CULTURE · CASTE")   # "managerial appointments, staffing
S6C_WOMEN = ("EXTRA WORK", "LARGELY ON WOMEN")                   # (CARE's words) not "the burden on women" (line 83)
_Q2 = _frag("“…'behave like multinationals'…”")                    # (the research's straight quotes; typeset curly)
S6C_Q = [_frag("“…increased the burden on women…”"), _Q2.replace("'", "‘", 1).replace("'", "’", 1)]
S6C_Q_HDR = SRC_TIF19
S6C_Q2_HDR = "CITED BY S. NARAYANAN · 2 DEC 2019"                 # not "observers she cites" (line 84)
S6C_Q_NOTE = ("LINE 1: HER WORDS", "LINE 2: OBSERVERS SHE CITES · IN OTHER STATES")
S6C_ANS = ("C · ANSWERED", "STATE INTERFERENCE,", "LOCAL POLITICS, CASTE")
assert "Where state governments interfere in managerial appointments, staffing levels or through price controls" in _DOC
assert "attributed variously to political interference, cultural differences, caste issues" in _DOC
assert "the extra work falls largely on women (Narayanan)" in _CARE
assert "OF \"increased the burden on women\"" in _DOC and "\"'behave like multinationals'\"" in _DOC
assert "\"Several observers have pointed out\"" in _DOC
assert LOOPS["C"][0] == "C" and "where state governments interfered or local politics and caste intruded" in _STORY

# ---------------------------------------------------------------- 6D: the March 2006 board; the December 2026 squeeze (85-87)
S6D_HEAD = "THE BOARD · 2006"
S6D_BOARD = ("GCMMF BOARD", f"{GOVERNANCE_2006['board_size']} UNION CHAIRMEN", "NO-CONFIDENCE MOVE BY MOST OF THEM")
S6D_CHAIR = ("V. KURIEN", "GCMMF CHAIRMAN · 1973–2006", ROLE_ONLY)
S6D_STAMP = ("RESIGNED", S6_RESIGNED)                            # RESIGNED · 20 MAR 2006
S6D_SRC = SRC_UNI06 + " · ACCEPTED " + dmy(GOVERNANCE_2006["accepted"])      # UNI · 20 MAR 2006 · ACCEPTED 24 MAR 2006
S6D_COST_HEAD = "COSTS · DEC 2026"
_FP = KAIRA_FAT_PRICE_DEC26
S6D_FAT = ("FAT PRICE · PER KG", f"₹{_FP['before_rs_per_kg_fat']} TO ₹{_FP['after_rs_per_kg_fat']}", f"+{S6_FAT[0]}%")
S6D_FEED = ("FEED · 70 KG BAG", f"₹{grp(_FP['feed_70kg'][0])} TO ₹{grp(_FP['feed_70kg'][1])}", f"+{S6_FAT[1]}%")
S6D_FAT_Q = ("+?.?%", "+??.?%")
S6D_AXIS = ("RISE IN ONE MONTH", (0, 4, 8, 12))
S6D_ONE = ("AMUL DAIRY (KAIRA UNION) · FROM " + dmy(_FP["effective"]), "ONE UNION, ONE MONTH")
S6D_SRC2 = SRC_FAT                                               # AS REPORTED · DESHGUJARAT · 2 DEC 2026
assert S6D_FAT[1:] == ("₹875 TO ₹895", "+2.3%") and S6D_FEED[1:] == ("₹1,720 TO ₹1,920", "+11.6%")   # (Hind has no →)
assert abs(_FP["after_rs_per_kg_fat"] / _FP["before_rs_per_kg_fat"] - 1 - S6_FAT[0] / 100) < 0.0005
assert abs(_FP["feed_70kg"][1] / _FP["feed_70kg"][0] - 1 - S6_FAT[1] / 100) < 0.0005
assert "chairman, GCMMF (1973-2006)" in _K["roles"] and GOVERNANCE_2006["accepted"] == date(2006, 3, 24)
assert "all the 12 district dairy cooperative producers' union chairmen, who constitute the GCMMF board" in _DOC
assert "a recent decision of majority of the board members to pass a no-confidence motion" in _DOC

# ---------------------------------------------------------------- 6E: Kurien's own caution, 1987 (88)
S6E_Q = [_frag("“Operation Flood is not an all"), _frag("purpose poverty removal program.”")]
S6E_Q_HDR = "V. KURIEN · 1987 · QUOTED IN HIS MAY 2004 CASE STUDY"
S6E_CHIT = ("HIS OWN CAUTION", "V. KURIEN · NDDB CHAIRMAN 1965–1998", ROLE_ONLY)
assert " ".join(s.strip("“”") for s in S6E_Q) == S6_QUOTE and "chairman, NDDB (1965-1998)" in _K["roles"]
assert QUOTES["not_poverty_program"][1:3] == ("Verghese Kurien, 1987", "quoted in his May 2004 case study")

# ---------------------------------------------------------------- 6F: four plain lessons, as objects (89-93)
S6F_HEAD = "FOUR LESSONS"
S6F_GENERAL = "GENERAL LESSONS · NOT ADVICE"
S6F_LESSONS = ("OWN THE ROUTE", "POOL TO BARGAIN", "FIX THE BOTTLENECK", "CHECK SOURCE AND DATE")   # not the spoken lines (90-93)
S6F_SUBS = ("FARM TO CUSTOMER", "MANY CANS, ONE SELLER", "LIKE THE 1955 DRYER", "EVERY FIGURE DATED")
S6F_HONEST = (EDUCATION, NOT_LISTED)
assert len(S6F_LESSONS) == len(S6_LESSONS) == 4

# ---------------------------------------------------------------- U6's payoff (chalked after line 93; held 0.5 s)
PAYOFF_OVERRIDE = {**PAYOFF_OVERRIDE, 6: (PAYOFF[6][0], "OWNERSHIP · A DRYER · ONE SELLER", "AND ITS LIMITS, EACH DATED")}
assert PAYOFF_OVERRIDE[5][2] == "≈ 1 LITRE IN 20 OF INDIA'S MILK · COMPUTED"

# ---------------------------------------------------------------- the finale (94-95): 1A's one can and 12.4 pools glow again
SF_94 = SF_1948[0] + " · " + SF_1948[1]                         # 1948 · 2 VILLAGE SOCIETIES (lands on "two")
SF_94_SUB = "ONE CAN · ≈ 250 L A DAY · " + SRC_HIST
SF_95A = SF_TODAY[0] + " · ≈ " + grp(VILLAGES["amul.com, read 31 Dec 2026"]) + " VILLAGE SOCIETIES"   # TODAY · ≈ 18,600 VILLAGE SOCIETIES
SF_95A_SRC = SRC_WEB
SF_95B = S5B_LITRES                                               # 3.1 CRORE L A DAY (lands on "three")
SF_95B_SUB = f"= {POOLS_TODAY:.1f} POOLS · " + SRC_FY26
assert SF_TODAY[1] == SF_95A.split(" · ", 1)[1] + " · " + SF_95A_SRC and SF_95B == "3.1 CRORE L A DAY"
assert END_ROWS == ("FOR EDUCATION ONLY · AMUL IS A CO-OPERATIVE, NOT A LISTED COMPANY", "ALL ₹ FIGURES NOMINAL UNLESS MARKED COMPUTED")
# <<< STAGE-4 BLOCK END


# ======================================================================== (later stages: add your blocks ABOVE this line)
if __name__ == "__main__":
    print("L040_amul facts: every assert passed.")
    print(f"hook: {A_1948['fig']} ({A_1948['head']}) vs {A_NOW['fig']} ({A_NOW['head']}) = {A_TIMES} = {A_POOLS}; {SRC_FY26}")
    print(f"unit: {UNIT_CAN} ({UNIT_CAN_SUB}); {UNIT_POOL} ({UNIT_POOL_SUB}); end 1948 {F_CANS} {F_TIMES}")
    for n, c in CHAPTERS.items():
        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))
