r"""L038_maruti_800: THE FACT BASE of the film (read STATE.md first). Every figure, date and quote on screen or in the voice
comes from here. Built in stage 1 (31 Dec 2026) by tools/long_film/L038/assemble_facts38.py:

  1. this header (the care rules in short),
  2. the research file's docstring, VERBATIM (every source tag, what was READ / READ* / SECOND),
  3. THE MODEL BLOCK: pipeline/specs/L038_maruti_800_research.py lines 234-693 copied VERBATIM (constants, source
     comments, derived values, every assert, TRUE_SCALE, TITLE_IDEA / TITLE_ALTERNATES, TIME_SENSITIVE, LEFT_OUT, CARE,
     STORY, PHOTOS). LATER STAGES NEVER EDIT IT.
  4. the stage-1 FILM BLOCK: formatters, dated source labels, honesty labels, the unit, every on-screen string of
     chapter 1, the voice's figures for chapters II-VI (asserted now, so later stages only lay them out), the J plates,
     the U plates, the legend.
  5. later stages append their own blocks at the END (above the "later stages" line), never inside 3 or 4, and never
     re-run the assembler. Scan for names already bound before adding one.

CARE (from the research file's CARE section and the brief; follow it exactly):
  - NO INVESTMENT ADVICE: never buy / hold / sell, no price target, no "if you had invested". The market value is shown
    ONCE, dated (MCAP_S + SRC_MCAP), with PAST_RESULTS and NOT_ADVICE on screen; the bad with the good (Q2 profit -26.9%).
  - NO POLITICS: "the government" with dates; no minister, party or Prime Minister named or shown; no ceremony photos;
    "the 1991 economic reforms"; "car making was delicensed in 1993"; "a GST cut on 22 Sep 2025" (no credit to anyone).
  - LIVING PEOPLE (R. C. Bhargava, Toshihiro Suzuki, Hisashi Takeuchi, C. V. Raman, Puneet Dhawan, Hormazd Sorabjee):
    roles, dates and their own published words only; "Bhargava recalls" for his memories; no praise adjectives.
  - THE DEAD: Osamu Suzuki (death date SECOND: not used) and Harpal Singh, a private person: name, "an Indian Airlines
    employee", "won the chance in a lucky draw", "paid about Rs 47,500"; nothing more; no photo of him or his family.
  - NO HERO WORSHIP: many hands (the government company and its managers, Suzuki's engineers, suppliers, dealers,
    workers, buyers, timing). COMPETITORS factually (Ambassador, Premier Padmini); never 148's numbers or lesson line.
  - THE PRICE: "about Rs 47,500" (the first buyer's price, Autocar); other reports Rs 48,000-50,000; city / ex-showroom
    basis undocumented. "About 29 lakh" 800s (company: "over 29 lakh"), never 2.87 million. All Rs figures NOMINAL.
  - DIFFERENT MEASURES (market share; localisation): label every dot; never join them into one trend line. The 1980s
    localisation percentages and 1982 rival prices are SECOND: left out.
  - DATES THAT WON'T GO STALE: "today" = FY2025-26 (year to March 2026) as the main numbers; Q2 FY2026-27 only with
    QUARTER TO SEP 2026; the market value only AS OF 29 DEC 2026 · COMPUTED FROM THE NSE CLOSE. Never "latest" / "now worth".
  - Maruti, Suzuki, Hindustan Motors, Premier in PLAIN TYPE only; no logo drawn as artwork; drawn cars are GENERIC small-car
    silhouettes (items.draw_car), never the real 800's design; real cars only in credited photos.

======================================== THE RESEARCH FILE'S DOCSTRING (VERBATIM) ====================================
Research for long film L038_maruti_800 (7-9 min, airs Mon 1 Feb 2027, 23:30 IST). Fact base only: no script.

New topic: how the Maruti 800 put India on wheels. A government company (Maruti Udyog Ltd, 1981) partnered with Suzuki (1982);
the first car went to its buyer on 14 Dec 1983 for about Rs 47,500; bookings ran far ahead of what the plant could make; it won
on a modern small design, low running cost, reliability and service, and it seeded a local supplier industry; Suzuki's stake
climbed 26% -> 40% -> 50% -> 54.2% (control, 2002) and the government left in 2007; the 800 stopped on 18 Jan 2014 after more
than 2.9 million were made; Maruti Suzuki today (FY2025-26 and Q2 FY2026-27). The script and film agents must use these figures
and must not go beyond them. Researched 2026-12-30 (UTC). For education only. Not investment advice.

Related films (go deeper, do not repeat):
  148_ambassador_brand_80_crore (Short: Rs 80 crore for the name in 2017, peak "about 24,000 a year", 2,214 in FY2014, "a protected
          market is not a moat"). This film may name the Ambassador and the Padmini as the two cars of the time, but must NOT reuse
          148's numbers (24,000 / 2,214 / Rs 80 crore) or its lesson line, and never mocks either car.
  088_tata_nano (Short: Rs 1 lakh, 2.03 lakh paid bookings in 2009, Singur -> Sanand, "price gets attention, positioning decides who
          buys"). At most one line of contrast ("a later 'people's car' also drew huge bookings and still failed - see the Nano
          film"), without repeating its numbers.
  L036_scam_1992 mentions Maruti Udyog only as the victim in a 1992-era court case. Do NOT connect that case to this film.
  L035_infosys (tone model: lead with the product and the twist; many hands, no hero; dated figures; honest limits).
Analytics [ANALYTICS] (docs/analytics/2026-12-30.md): YouTube search = 35% of views (up from 9%); searchable question-style titles
get found; India company stories pull views; long films need links from Shorts.

Units: Rs; 1 lakh = 1e5, 1 crore = 1e7, 1 lakh crore = 1e12. Indian fiscal years run April-March ("FY2025-26" = Apr 2025 - Mar
2026). Money is NOMINAL rupees of its year unless a line says COMPUTED (inflation-adjusted with the index named).
READ     = opened today and read there (company pages and PDFs, Economic Survey PDFs, World Bank / FRED / Yahoo data APIs read
           directly; news pages fetched and read in full text).
READ*    = read through a page-reading tool that returns short verbatim quotes or summaries (Dawn, CarWale, Commons file pages).
SECOND   = seen only second-hand: a search-result snippet or a page that refused automated reading. Never on screen as fact
           without its label; better left out.
COMPUTED = arithmetic here from READ figures (asserted below).
Refused or unreachable today: business-standard.com (403 - every BS article below is SECOND, headline or snippet only),
economictimes (403), nseindia.com (403), BSE APIs (403), eparlib.nic.in / eparlib.sansad.in (Lok Sabha records: host blocked by
this session's network), rsdebate.nic.in (Rajya Sabha records: redirect / bot page), archive.pib.gov.in (no connection),
theprint.in (403), valueresearchonline.com (403), team-bhp.com (403), deccanherald.com (403), evoindia.com (429),
indiatoday.in (search tool refuses the domain; its 1983 archive was NOT read), api.openverse.org (429 all day), Commons API (429
after two calls; file pages then read through the page tool), globalsuzuki.com 2024 news index (403).

Sources (tag, date, what was taken):
  [MSIL-PR-2008] Maruti Suzuki press release "Maruti Suzuki completes 25 years", 13 Dec 2008 (marutisuzuki.com press-releases/2008/
          december). READ. "On 14th December, 1983, first Maruti 800, India's iconic car rolled-off the assembly line at company's
          Gurgaon plant." The then Prime Minister "handed over keys for this car to the first Maruti customer" (WHO handed the keys is
          LEFT OUT - politics). "The Indian car industry, which was represented by two companies then, was at a volume of 40,000 cars
          annually." "around 75 lakh (7.5 million) cars" produced and sold since 1983; "Of this, the Maruti 800 alone has contributed
          2.7 million units since inception in December 1983." "market share of over 54% amongst passenger cars." "a strong base of
          around 225 vendors and many of them are listed on stock exchanges." "In 1990's when the economy was liberalized and foreign
          investment allowed into India, the auto component companies, set up and nurtured by Maruti Suzuki, became the foundation
          for global car companies as well." MD Shinzo Nakanishi: the government "had entrusted the company a responsibility of
          building low cost, fuel efficient cars for the people of India". 12 models, 600+ sales outlets, 7,100+ employees.
  [MSIL-PR-2024] Maruti Suzuki press release "Maruti Suzuki achieves 3 crore cumulative production milestone", 3 Apr 2024. READ.
          "over 3 crore units", "40 years and 4 months, since start of production in December 1983"; "The iconic M800 ... played a
          significant role in this milestone with over 29 lakh units." "The Company commenced exports in 1987".
  [MSIL-FIVA-2026] Maruti Suzuki press release "From Indian People's Car to Global Icon: Maruti 800 Wins FIVA World Vehicle
          Heritage Award", 16 Nov 2026. READ. "the first and only Indian car to receive" the FIVA World Vehicle Heritage Award; one of
          "21 historic and culturally significant vehicles from across the world". R.C. Bhargava (Chairman): "The car proved that India
          could manufacture high-quality engineering products, something which was questioned by many at that time." "The first Maruti
          800 was exported to Europe in 1987." Toshihiro Suzuki (President, SMC): "Suzuki Motor Corporation entered the Indian market
          in 1982 through a joint venture with the Government of India, and Maruti 800 was the first car to be manufactured in
          December 1983. At that time, Suzuki had no idea how big the Indian market would become." "Over the next 30 years, more than
          2.9 million Maruti 800 cars were made." Exports from 1987 "starting with Hungary, France and of course to Belgium"; today
          "more than 400,000 cars a year to over 120 countries". (His "We started manufacturing 40,000 cars a year" conflicts with
          Bhargava's first-year target of 20,000 [ACP-BHARGAVA-2023]: NOT used.)
  [MSIL-FY26] Press release "Maruti Suzuki announces Financial Results for FY2025-26", New Delhi, 28 Apr 2026 (PDF). READ. Total sales
          2,422,713 (domestic 1,974,939, exports 447,774); FY2024-25: 2,234,266 (1,901,681 / 332,585); net sales INR 1,743,695 million
          (+20.2%); net profit INR 144,454 million (FY25: 142,976 million); Q4: 676,209 units, net sales INR 500,787 million; "Top
          exporter for the 5th consecutive year, contributing 49% of total passenger vehicle exports from India."; dividend INR 140 per
          share; "about 190,000 pending customer orders at year end"; growth "owing to the GST reduction" (a tax change: state it only
          as "a GST cut in Sept 2025", no credit to anyone).
  [MSIL-SALES-MAR26] Press release "Maruti Suzuki sales in March 2026 and FY 2025-26", 1 Apr 2026. READ. FY26 domestic sales
          1,861,704 units (own brand) and exports 447,774. (The results release's 1,974,939 "domestic" also counts sales to other
          carmakers: 113,235 COMPUTED.)
  [MSIL-PROD-FY26] Press release "Maruti Suzuki records an all-time high production of over 23.4 lakh units in FY 2025-26", Apr 2026
          (23 Apr 2026 per the site listing). READ. "highest-ever annual production volume of 23.4 lakh units"; four plants
          (Gurugram, Manesar, Kharkhoda, Hansalpur) "installed annual capacity of 24 lakh units"; fifth plant site at Khoraj, Sanand.
  [MSIL-Q2FY27] Press release "Maruti Suzuki India Limited Financial Results Q2 and H1 FY 2026-27", New Delhi, 27 Oct 2026. READ.
          Q2 (Jul-Sep 2026): "highest-ever quarterly total sales volume of 696,654 units", +26.5%; "The Company's domestic market share
          increased by 2.2 percentage points to 40.8%."; exports 108,119 (Q2 FY26: 110,487); net sales INR 506,155 million (Q2 FY26:
          401,358 million); EBIT INR 28,037 million (33,820); net profit INR 24,149 million (33,028), "owing to mark-to-market losses
          on invested surplus"; pending bookings "about 200,000 units"; H1: 1,379,378 units (domestic 1,146,523, exports 232,855), net
          sales INR 1,005,746 million, net profit INR 57,670 million. The board approved an "Osamu Suzuki Centre of Excellence".
  [MSIL-AR2026] Maruti Suzuki India Ltd, Annual Integrated Report 2025-26 (45th annual report, 257 pages; PDF downloaded and searched
          in full text), company-reports/2025-2026/MSIL_IR_2025-26_HR_updated.pdf. READ. "Maruti Suzuki India Limited was established in
          1981. A joint venture agreement was signed between the Government of India and Suzuki Motor Corporation (SMC), Japan in 1982.
          The Company became a subsidiary of SMC in 2002." "As of 31st March 2026, SMC holds 58.53% of its equity stake." "In FY
          2025-26, the Company's retail market share was about 40%." Timeline "Our Journey Since 1982": 1982-1990 "First car, M800,
          rolled out in 1983", "Set up local component manufacturing ecosystem", "First lot of 500 cars exported to Hungary"; 1991-2000
          "Suzuki Motor Corporation increased its stake in the Company to 50%", "Accelerated efforts to increase the local component
          manufacturing ecosystem"; 2001-2010 "Suzuki Motor Corporation increased its stake to 54.2%", "Listing on the NSE and the
          BSE"; 2023-2026 "cumulative sales exceeded 30 million units", "Cumulative export sales exceeded 3 million units". Shares:
          314,402,574 equity shares of Rs 5 (31 Mar 2026 and 2025). Suppliers: "450+ Tier-I suppliers"; BRSR "Percentage of input
          material (inputs to total inputs by value) sourced from suppliers ... Directly from within India" 91.06% (FY26) and 94.36%
          (FY25), lower "largely on account of EVs". Associates (Maruti's holding): Bharat Seats 14.81% (CIN ...DL1986PLC...), Jay
          Bharat Maruti 29.28% (CIN ...1987...), SKH Metals 37.03% (CIN ...HR1986PLC...), Krishna Maruti 15.79%, Machino Plastics
          15.35%, Mark Exhaust Systems 44.37% (CIN ...1993...), Caparo Maruti 25%, Bellsonica 30%.
  [SMC-HIST] Suzuki Motor Corporation, corporate History pages (globalsuzuki.com/corporate/history/1980.html ... 2010.html). READ.
          1982 Apr "Suzuki and the Indian national company Maruti Udyog Ltd. sign a basic agreement on joint production of Suzuki
          cars."; 1982 Oct "Suzuki signs a car production and distribution contract with the Indian national company Maruti Udyog
          Ltd."; 1983 Dec "Production of Suzuki cars begins at Maruti Udyog Ltd."; 1994 "Aggregate car production at Maruti Udyog Ltd.
          reaches 1 million units."; 1997 Sep arbitration "over the Indian government's appointment of a senior executive"; 1998 Jun
          dispute settled; 2002 May "Suzuki gains a majority stake"; 2005 Apr 5 million units; 2007 renamed Maruti Suzuki; 2010 Mar
          "annual producution exceeds 1 million units"; 2011 Mar 10 million units produced.
  [SMC-2002] Suzuki Global News, "Suzuki Gains Majority Stake in Maruti Udyog Limited, India", 16 May 2002. READ. Revised JV agreement
          signed 15 May 2002; rights issue "4 billion Indian Rupees" at "Rs.3,280" a share, Suzuki to subscribe "1.22 million shares";
          "Suzuki's stake in Maruti will increase from 50 percent to 54.2 percent."; "pay Rs.10 billion ... to the government as a
          control premium."
  [ES-2002-03] Government of India, Economic Survey 2002-03, ch. 7, Table 7.23 "Disinvestment proceeds during 2002-03" (Source:
          Ministry of Disinvestment). READ (PDF, indiabudget.gov.in). Maruti Udyog Ltd "4.2*" percent, Rs "1,000" crore; "* 4.2 percent
          reduction from 49.74 through rights offer renunciation and Control premium."
  [ES-2003-04] Economic Survey 2003-04, ch. 7, Table 7.22 "Disinvestment proceeds during 2003-04". READ (PDF). Maruti Udyog Ltd, "Offer
          for sale", 27.5% of equity, Rs 993.34 crore; text: "The overwhelming response from institutional and retail investors
          witnessed in July, 2003 in the case of Maruti Udyog Ltd."
  [ACP-BHARGAVA-2023] Hormazd Sorabjee, interview with R.C. Bhargava (Chairman, Maruti Suzuki), Autocar Professional, 15 Dec 2023,
          "'We could only produce 20,000 Maruti 800s in the first year, but got 1,20,000 bookings:' RC Bhargava". READ. Intro: first car
          to "Indian Airlines employee Harpal Singh - after he paid a measly Rs 47,500". Bhargava: "We started our negotiations with Suzuki
          in April 1982"; "We had no choice but to get it done by October 2, 1982."; Suzuki "said the total cost of the project must be
          limited to USD200 million, and that they would only take 25 percent equity"; "the government had directed us to get 40
          percent foreign equity"; "Suzuki agreed to increase to 40 percent, but over a period of five years, starting with an initial
          26 percent stake."; recalling Suzuki's words: "You don't get customers to book cars they have never seen or are even in
          production"; "So when we got 1,20,000 bookings [within the first year], they were shocked!" (the bracket is the magazine's);
          "Our target was to make 20,000 cars in the first year, 40,000 in the next."; "Despite such long waiting lists, we couldn't
          raise the capacity at Maruti till 1992-93 because it needed foreign exchange."; components today: "They export more than
          USD20 billion worth of components at present."
  [ACP-BHARGAVA-2022] Sorabjee, "India at 75: RC Bhargava on how Maruti came to be and what it is today", Autocar Professional, 14 Aug
          2022. READ. "an ambitious goal to make 1,00,000 cars a year was set, especially at a time when the market was stagnant at
          around 35,000-40,000 cars."; "While we started off as CKD assembly, we adopted a phased manufacturing programme under which we
          had to reduce the level of global content in the car by about 93 percent within five years."; market survey: "The data showed
          that more than 90 percent of the time, a car had four or less people in it"; "Low cost of ownership, and convenience in terms
          of access to dealers, were some of the key differentiators." (said of Maruti's edge when foreign rivals arrived in the 1990s); "Maruti reached all-India sales only after about 5-6 years of
          inception, when we were doing more than 1,00,000 cars a year."; MASS service stations for 800 owners outside cities; exports
          "back in 1987-88"; "It's not that the Indian market changed because of Maruti; Maruti succeeded in growing because it actually
          met the real needs of the market." (Typeset with a curly apostrophe on the page.) His remarks on the 1990s dispute and on
          political figures: LEFT OUT.
  [ACP-800-2022] "INDIA @75: How the 800 reshaped mobility", Autocar Professional, 15 Aug 2022. READ. Delhi-based Indian Airlines
          employee Harpal Singh; "Suzuki's 796cc, three-cylinder petrol engine"; "The early-stage Maruti 800 came in the form of
          completely-knocked-down kits from Japan, with local assembly at Gurgaon, before the production was entirely transferred to
          India to cater to the growing volumes."; firsts listed: floor-mounted gear lever, front-wheel drive, bucket seats, injection-
          moulded dashboard, front disc brakes; "reliability and frugality"; "low cost of maintenance".
  [ACI-SORABJEE-2013] Hormazd Sorabjee, "The car that put India on wheels", Autocar India, 14 Dec 2013. READ (opinion column). "On
          December 14, 1983, Harpal Singh, after paying the princely sum of Rs 47,500, was handed over the keys to the first Maruti";
          the 800 "was responsible for doubling total car sales in India within the first two years" (his claim, no data); buyers paid
          "a pay premium of twice the official sticker price" (sic); "Easy approvals and several tax concessions which favoured Maruti
          cars certainly did help in the early years" (his view - use only attributed, in the honest-limits beat).
  [ACI-30Y-2013] Staff, "30 years of Maruti", Autocar India, 14 Dec 2013. READ. "In 1982, Suzuki bought 26 percent equity into the
          company for around USD 20.8 million."; "In 1983, the original Maruti 800 was priced at Rs 48,000 but customers were willing to
          pay more than Rs 1 lakh".
  [ACI-2018] Soham Thakur, "35 years of the iconic Maruti 800", Autocar India, 14 Dec 2018. READ. Harpal Singh "had paid a handsome sum
          of Rs 47,500"; "796cc engine"; "in 1997, 8 out of every 10 vehicles sold in India was a Maruti" (loose: no measure given). It
          misprints the last car as "January 18, 2013" - the year is 2014 ([PTI-JA-2014], [PTI-2023]).
  [ACI-2009] Staff, "Tata Nano vs Maruti 800", Autocar India, 16 Dec 2009. READ. "The M800's 796cc engine develops 39bhp"; "In 1983
          there were queues outside Indian Oil petrol pumps where the 800s were first displayed"; "The M800 cost Rs 48,000 when it was
          launched. And the price of petrol was about Rs 6.20 per litre."
  [ACI-SORABJEE-2023] Sorabjee, "Maruti 800 @ 40", Autocar India, 14 Dec 2023 (same text as "The Incredible Maruti Story", Autocar
          Professional, 30 Dec 2023, "first published in Autocar Professional's December 15, 2023 issue"). READ (personal column). JV
          "signed ... on October 2, 1982"; factory, suppliers and dealers set up "in a record 14 months"; "people were willing to pay
          twice the official Rs 50,000 price to jump the queue"; "Maruti could only make 20,000 units of the 800 per year" (conflicts
          with Bhargava's 20,000 then 40,000 - NOT used); SS80 weight "616kg"; first-gen car "had mainly Japanese parts".
  [ACI-2010] Staff, "800 to drive out of 13 major cities", Autocar India, 13 Feb 2010. READ. "Maruti has decided not to upgrade its
          entry level 800 model to meet the upcoming BS IV norms which come into effect in 13 cities from April this year." "In recent
          years, the 800 has lost popularity due to rising buyer aspirations and its more sophisticated sibling, the Alto".
  [ACI-GST-2025] Dhruv Dhaka, "Maruti Suzuki prices after GST cuts: the Swift gets a lakh cheaper", Autocar India, 22 Sep 2025. READ.
          New GST from 22 Sep 2025; Alto K10 STD 1L MT ex-showroom Rs 4.23 lakh -> Rs 3.70 lakh (dealer price list). The exact
          Rs 3,69,900 is SECOND (snippet of Maruti's own price page).
  [ACP-2007] "Suzuki's passage to India" (URL .../feature/suzuki-passage-india-3157), Autocar Professional, 4 Sep 2007. READ.
          "Initially, Suzuki had a 26 percent stake which was up to 40 percent which was done in 1987. By 1992, it was an equal
          partner."; residual 10.27% sold in May 2007 "for a consideration of Rs 2360 crore"; AGM of 6 Sep 2007 to rename the company
          Maruti Suzuki India.
  [REUTERS-2006] Reuters (Tokyo), "Maruti Udyog a godsend for Suzuki and India", via OneIndia, 21 Dec 2006. READ. "A letter of intent
          was signed in April 1982."; "a final joint venture pact was signed at a Delhi hotel on Oct. 2, 1982"; Suzuki's "equity stake
          was initially only 26 percent"; the 100,000-a-year target; "Maruti's production reached 100,000 cars within a few years".
  [UNI-2007] UNI, "Government exits from Maruti, sells 10.27 per cent stake", via OneIndia, 10 May 2007. READ. 10.27% sold "for Rs 2,360
          crore to financial institutions led by" LIC; "an average price of Rs 797 a share" (quoted from a minister - his name is NOT
          used); 2.96 crore shares offered; 32 institutions allotted; "sold 25 per cent of its share to the public in 2003 at Rs 125 a
          share. Later in two tranches, it sold the remaining 18.27 per cent shares to financial institutions."
  [WARDS-2007] Ward's (WardsAuto), "Indian Government Exits Maruti", May 2007. READ. "29,679,709 shares" to "32 financial
          institutions for Rs23.7 billion"; average "Rs796"; "A further sell-off by the state in 2006 brought Rs15.8 billion"; state
          earned "a total Rs59.4 billion" over five years. (Its "listed at Rs132 ... five years ago" is WRONG - see [YF-NSE]: not used.)
  [WARDS-2001] Ward's (WardsAuto), "Stayin' Alive" (May 2001 per the search listing; no date on the archived page). READ. "Three years
          ago, Maruti Udyog Ltd. - a 50/50 joint venture between Japan's Suzuki Motor Corp. and the Indian government - owned 83% of
          the passenger car market."; "Then last year, Maruti's market share plummeted to 56.8%"; Maruti "began production in 1984,
          breaking the decades-old duopoly of Premier Automobiles Ltd. and Hindustan Motors Ltd."; "Maruti posted its first-ever loss in
          the recently ended fiscal year". (WardsAuto's "1984" vs Dec 1983 elsewhere: use Dec 1983.)
  [BT-2006] "Privatisation as the propellor", Business Today, 30 Nov 2006. READ. IPO floor price "Rs 115"; "When the issue finally
          opened in June it is oversubscribed 10.68 times. At the final offer price of Rs 125, share is listed at Rs 165-a gain of 32%
          in 15 days." (Its political commentary and named minister: LEFT OUT.)
  [BT-2025] Business Today, 7 Mar 2025. READ. "The stock first traded on July 09, 2003 and closed the day at Rs 164". (The rest of the
          piece is a "100x" return story: LEFT OUT.)
  [PTI-2023] PTI, "Forty years on, memories of M800 linger as the car that altered personal mobility in India", via The Hans India,
          14 Dec 2023. READ. First customer unit displayed at the brand centre of Maruti Suzuki's headquarters; Harpal Singh "won the
          chance to become the first owner of M800 through a lucky draw in 1983"; M800 cumulative production: 1 lakh in 1986-87, 5 lakh
          in 1992-93, 10 lakh by 1996-97, 15 lakh in 1999-2000, 20 lakh in 2002-03, 25 lakh in 2005-06; "From January 18, 2014 the
          company stopped production of the M800 completely. By then, the M800 clocked a cumulative production of 29.2 lakh units.";
          "The model sold a total of 26.8 lakh units in the domestic market and exported 2.4 lakh units"; sales stopped in 13 cities
          from April 2010; challenged "the duopoly of Hindustan Motor's Ambassador car and Premier Padmini".
  [PTI-JA-2014] just-auto, "India: Maruti Suzuki ends production of the Maruti 800", 10 Feb 2014 (reports PTI). READ. C.V. Raman,
          executive director: "Now on the 18th of January we have stopped the M-800 production completely."; spares "8 to 10 years";
          the engine could not meet tighter emission standards "without considerable investment in re-engineering" (just-auto's words).
  [AFP-DAWN-2014] AFP, "Maruti halts Indian car that drove road revolution", Dawn, 9 Feb 2014. READ*. Company: 2.9 million sold since
          1983; phase-out decided in 2010; meeting stricter emission standards "would be too costly"; Puneet Dhawan (DGM): "It was the car
          which drove the motorisation of India." "But people wanted a more modern car and sales were slowing."; launch price given as
          "50,000 rupees" (rounded).
  [DRIVESPARK-2014] Drivespark, "Maruti 800 Production Ends", updated 18 Feb 2014. READ. "The very last Maruti 800 rolled out of the
          company's Gurgaon, Haryana manufacturing facility on January 18, 2014. This 'Firebrick Red' 800 went to a dealership in
          Shillong."  [CARWALE-2014] Ninad Ambre, CarWale, 14 Feb 2014. READ*. Last car to an owner "in Shillong"; BS IV from April 2010
          stopped sales "in 13 cities".
  [WB] World Bank, World Development Indicators API (last updated 16 Dec 2026). READ (JSON). India: GNI per capita, current rupees
          (NY.GNP.PCAP.CN) 1983 = 3,039.58, 2025 = 232,986.41; official exchange rate (PA.NUS.FCRF) 1983 = 10.0989, 2025 = 87.1584 Rs/$;
          CPI 2010=100 (FP.CPI.TOTL) 1983 = 13.2937, 2025 = 233.0631. (India's national accounts run April-March; the World Bank's
          "1983" is used as the year of the launch - label "World Bank, 1983".)
  [FRED-CPI] US BLS CPI-U NSA (FRED CPIAUCNS), read 30 Dec 2026. READ (CSV). Annual averages 1983 = 99.6, 2024 = 313.689.
  [YF-NSE] Yahoo Finance chart API, MARUTI.NS (exchange "NSE"), read 30 Dec 2026. READ (data API; NSE's own site refused). Close Tue
          29 Dec 2026 = Rs 12,963.0 (the last full session before research; 30 Dec was still trading); first day 9 Jul 2003: open
          164.90, close 164.30. USD/INR (INR=X) close 29 Dec 2026 = 93.4999 - a market rate, NOT the RBI/FBIL reference rate (FBIL's
          site is script-only; SECOND snippets put the FBIL rate at 92.37 on 18 Dec 2026).
  [COMMONS] Wikimedia Commons category and file pages, 30 Dec 2026. READ (API, first two calls) / READ* (page tool). See PHOTOS.
  SECOND only (not for screen without a label; most are better left out):
  [BS-2003-IPO] Business Standard headline "Maruti dream run closes, oversubscribed 10 times" (20 Jun 2003) and Business Today column
          (20 Jul 2003) "oversubscribed ... 13 times": search snippets. Use [BT-2006]'s 10.68 times, or "about 10 times".
  [BS-2014] Business Standard "Maruti 800 rides into history" (8 Feb 2014) and "Maruti Suzuki India stops production of iconic Maruti
          800" (PTI, 7 Feb 2014): 403; snippets only (2.7 million cumulative sales).
  [LS-RS-RECORDS] Parliament answers seen only as search snippets (hosts blocked): Delhi showroom prices Ambassador Rs 73,525.20 and
          Premier Rs 69,604.26 (Lok Sabha, 21 Jul 1982); indigenous content expected "95% by 1988-89" (Mar 1985); cumulative
          indigenisation of the Maruti car 82.86% "on c.i.f. basis in November, 1987" (Rajya Sabha answer, 29 Aug 1988, also "363
          companies or units" supplying parts); car 86.23% (1989); 1992-93 weighted target "Maruti-800 92.50%" (Lok Sabha, 25 Mar 1992);
          deposit for a Maruti 800 raised to Rs 1,00,000 (24 Apr 1990). Members disputed the claims ("foreign exchange outgo per car
          ... 55 per cent", 1989).
  [BOOKING-SNIPPETS] DriveSpark (2024) / Greater Kashmir: bookings opened 9 Apr 1983 with a Rs 10,000 advance; "1.35 lakh" orders by
          8 Jun 1983. Not confirmed by any READ source - use Bhargava's 1,20,000 within the first year instead.
  [WIKI] Wikipedia: incorporation "24 February 1981"; 800 production "2.87 million", "2.66 million" sold in India; ~3-year waits.
          Not used (company and PTI figures above are used instead).
  [EVO-INDIA] Evo India: an Ambassador or Padmini "around Rs 80,000" in 1983 (429; snippet). Not used.
  [SMC-2024-12] Suzuki notice (globalsuzuki.com/globalnews/2024/1227.html, 403) and AP/CBS (27 Dec 2024): Osamu Suzuki died 25 Dec
          2024, aged 94. SECOND (search summaries), consistent across outlets.
  [HARPAL-2010] Several car sites: Harpal Singh died in 2010. SECOND; not needed - do not use.
"""

# ===================================================================================================================
# ========= THE MODEL BLOCK: pipeline/specs/L038_maruti_800_research.py lines 234-693, VERBATIM ===========
# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================
# ===================================================================================================================
from datetime import date

LAKH, CRORE, LAKH_CRORE = 1e5, 1e7, 1e12
M = 1e6

# ================================================================ 1. the start (1981-1983)
MUL_FOUNDED_YEAR = 1981                       # "established in 1981" [MSIL-AR2026]; CIN L34103DL1981PLC011375. Exact day: SECOND [WIKI]
JV = dict(talks_began="April 1982",           # [ACP-BHARGAVA-2023]; SMC: Apr 1982 "basic agreement" [SMC-HIST]; LOI Apr 1982 [REUTERS-2006]
          signed=date(1982, 10, 2),           # [REUTERS-2006] [ACI-SORABJEE-2023]; Bhargava "by October 2, 1982"; SMC: "Oct" 1982 [SMC-HIST]
          suzuki_initial_pct=26.0,            # [ACP-BHARGAVA-2023] [REUTERS-2006] [ACI-30Y-2013] [ACP-2007]
          option_to_pct=40.0, option_years=5, # "increase to 40 percent, but over a period of five years" [ACP-BHARGAVA-2023]
          govt_wanted_foreign_pct=40.0,       # "the government had directed us to get 40 percent foreign equity" [ACP-BHARGAVA-2023]
          suzuki_cost_cap_usd=200 * M,        # "limited to USD200 million" (Suzuki's condition, Bhargava's words) [ACP-BHARGAVA-2023]
          suzuki_26pct_cost_usd=20.8 * M)     # "for around USD 20.8 million" [ACI-30Y-2013] (single trade-press source; optional)
TARGET_CARS_A_YEAR = 100_000                  # "an ambitious goal to make 1,00,000 cars a year" [ACP-BHARGAVA-2022] [REUTERS-2006]
INDUSTRY_1983 = 40_000                        # "two companies ... a volume of 40,000 cars annually" [MSIL-PR-2008]
INDUSTRY_1981_RANGE = (35_000, 40_000)        # "stagnant at around 35,000-40,000 cars" [ACP-BHARGAVA-2022]
INCUMBENTS = ("Hindustan Motors (Ambassador)", "Premier Automobiles (Padmini)")   # "duopoly" [PTI-2023] [WARDS-2001]
SURVEY_SHARE_4_OR_FEWER = 0.90                # "more than 90 percent of the time, a car had four or less people in it" [ACP-BHARGAVA-2022]
FIRST_DELIVERY = date(1983, 12, 14)           # [MSIL-PR-2008] [ACI-SORABJEE-2013] [ACP-BHARGAVA-2023] [PTI-2023]
FIRST_PLANT = "Gurgaon (now Gurugram), Haryana"   # [MSIL-PR-2008] [ACP-800-2022]
FIRST_BUYER = dict(name="Harpal Singh", job="Indian Airlines employee", city="Delhi",   # [ACP-800-2022] [ACP-BHARGAVA-2023] [ACI-SORABJEE-2023]
                   how="won the chance in a lucky draw",                               # [PTI-2023]
                   paid=47_500,                                                        # [ACI-SORABJEE-2013] [ACI-2018] [ACP-BHARGAVA-2023]
                   car_today="restored, on display at Maruti Suzuki's headquarters")   # [PTI-2023]
PRICE_1983 = 47_500                           # what the first buyer paid (Autocar x3). City / ex-showroom basis NOT documented.
PRICE_1983_OTHER_REPORTS = {48_000: "[ACI-30Y-2013] [ACI-2009]", 50_000: "[ACI-SORABJEE-2023] [AFP-DAWN-2014] (rounded)"}
ENGINE = dict(cc=796, cylinders=3, bhp=39, weight_kg_ss80=616)   # cc/cyl [ACP-800-2022] [ACI-2009]; 39 bhp [ACI-2009]; 616 kg [ACI-SORABJEE-2023]
FIRSTS = ["front-wheel drive", "front disc brakes", "floor-mounted gear lever", "bucket seats", "moulded plastic dashboard"]  # [ACP-800-2022]
EARLY_KITS = "CKD kits from Japan assembled at Gurgaon, then production moved to India"   # [ACP-800-2022]
PETROL_1983_PER_L = 6.20                      # "about Rs 6.20 per litre" [ACI-2009]

# ================================================================ 2. the queue
BOOKINGS_FIRST_YEAR = 120_000                 # "1,20,000 bookings [within the first year]" [ACP-BHARGAVA-2023]
PLAN = {1: 20_000, 2: 40_000}                 # "20,000 cars in the first year, 40,000 in the next" [ACP-BHARGAVA-2023]
CAPACITY_RAISED = "1992-93"                   # "couldn't raise the capacity ... till 1992-93 because it needed foreign exchange" [ACP-BHARGAVA-2023]
PREMIUM_REPORTS = ["customers were willing to pay more than Rs 1 lakh (Autocar India staff, 14 Dec 2013)",
                   "people were willing to pay twice the official Rs 50,000 price to jump the queue (Sorabjee, 2023)"]  # trade-press claims
FIRST_EXPORT = dict(year=1987, first_lot=500, to="Hungary")       # [MSIL-AR2026] [MSIL-PR-2024] [MSIL-FIVA-2026]

# ================================================================ 3. production and the end of the 800
M800_CUMULATIVE = {        # cumulative Maruti 800 production [PTI-2023] (company milestones as reported by PTI, 14 Dec 2023)
    "1986-87": 1 * LAKH, "1992-93": 5 * LAKH, "1996-97": 10 * LAKH, "1999-2000": 15 * LAKH,
    "2002-03": 20 * LAKH, "2005-06": 25 * LAKH, "Dec 2008": 27 * LAKH, "Jan 2014 (final)": 29.2 * LAKH,
}   # "Dec 2008": 2.7 million [MSIL-PR-2008]
M800_TOTAL = 29.2 * LAKH                      # [PTI-2023]; company wording: "over 29 lakh" [MSIL-PR-2024], "more than 2.9 million" [MSIL-FIVA-2026]
M800_SPLIT = dict(domestic=26.8 * LAKH, exported=2.4 * LAKH)     # [PTI-2023]
M800_STOP_13_CITIES = "April 2010 (BS IV norms; not upgraded)"   # [ACI-2010] [PTI-2023] [CARWALE-2014]
M800_LAST = date(2014, 1, 18)                 # [PTI-JA-2014] [PTI-2023] [DRIVESPARK-2014]
M800_LAST_CAR = "Firebrick Red, to a dealership in Shillong"     # [DRIVESPARK-2014] (Shillong also [CARWALE-2014])
RAMAN_Q = "Now on the 18th of January we have stopped the M-800 production completely."   # C.V. Raman, ED, via PTI [PTI-JA-2014], Feb 2014
DHAWAN_Q = "It was the car which drove the motorisation of India."   # Puneet Dhawan, DGM, to AFP [AFP-DAWN-2014] (READ*)
FIVA_2026 = dict(date=date(2026, 11, 16), awardees=21, first_indian=True)   # [MSIL-FIVA-2026]
MARUTI_CUMULATIVE_PRODUCTION = {   # all models
    "1994": 1 * M, "2005 (Apr)": 5 * M, "2011 (Mar)": 10 * M, "2024 (Apr)": 30 * M,     # [SMC-HIST]; 3 crore [MSIL-PR-2024]
}

# ================================================================ 4. control and money
SUZUKI_STAKE = {           # Suzuki Motor Corporation's share of Maruti, % (the stake ladder)
    1982: 26.0,            # [ACP-BHARGAVA-2023] [REUTERS-2006] [ACP-2007]
    1987: 40.0,            # [ACP-2007] ("done in 1987"); consistent with the five-year option [ACP-BHARGAVA-2023]
    1992: 50.0,            # [ACP-2007] ("By 1992, it was an equal partner"); [MSIL-AR2026] 1991-2000 column
    2002: 54.2,            # [SMC-2002] [MSIL-AR2026]; majority/control: [SMC-HIST] May 2002
    2026: 58.53,           # as of 31 Mar 2026 [MSIL-AR2026]
}
RIGHTS_2002 = dict(total_rs=4e9, price_rs=3_280, suzuki_shares=1.22 * M, control_premium_rs=10e9,
                   signed=date(2002, 5, 15))                       # [SMC-2002]
GOVT_STAKE_BEFORE_2002 = 49.74                                     # [ES-2002-03] footnote
GOVT_2002_03 = dict(pct_reduction=4.2, rs_crore=1_000)             # [ES-2002-03]
IPO_2003 = dict(floor_rs=115, price_rs=125, oversubscribed=10.68, opened="June 2003",   # [BT-2006]
                listed=date(2003, 7, 9), first_close_rs=164.30,                          # [YF-NSE] (Rs 164 [BT-2025]; "Rs 165" [BT-2006])
                govt_pct_sold=27.5, govt_rs_crore=993.34)                                # [ES-2003-04] (news reports say "25 per cent" [UNI-2007])
GOVT_2006 = dict(pct=8.0, rs_crore=1_580)     # pct COMPUTED: 18.27 - 10.27 [UNI-2007]; Rs 15.8 billion [WARDS-2007] (READ, single source)
GOVT_EXIT_2007 = dict(date=date(2007, 5, 10), pct=10.27, shares=29_679_709, avg_price_rs=797, rs_crore=2_360, buyers=32)  # [UNI-2007] [WARDS-2007]
RENAMED = (2007, "Maruti Suzuki India Limited")                    # [SMC-HIST] [ACP-2007]
SUBSIDIARY_SINCE = 2002                                            # "became a subsidiary of SMC in 2002" [MSIL-AR2026]
DISPUTE_1997_98 = "Suzuki went to international arbitration in Sep 1997 over the appointment of a senior executive; settled Jun 1998"  # [SMC-HIST]

# ================================================================ 5. market share (different measures - always label)
MARKET_SHARE = {           # Maruti's share, % (measure in the key)
    "about 1998, passenger cars ('three years ago' in a May 2001 article)": 83.0,   # [WARDS-2001]
    "2000, passenger cars": 56.8,                                                  # [WARDS-2001]
    "Dec 2008, passenger cars ('over 54%')": 54.0,                                 # [MSIL-PR-2008] (a floor: 'over')
    "FY2025-26, retail ('about 40%')": 40.0,                                       # [MSIL-AR2026]
    "Q2 FY2026-27 (Jul-Sep 2026), domestic": 40.8,                                 # [MSIL-Q2FY27]
}
Q2FY26_SHARE = 40.8 - 2.2                     # "increased by 2.2 percentage points to 40.8%" [MSIL-Q2FY27]

# ================================================================ 6. localisation and the supplier industry
LOCALISATION = [   # (when, what, value %, status) - DIFFERENT MEASURES; never join them into one line chart without labels
    ("Dec 1983", "first cars: CKD kits from Japan assembled at Gurgaon", None, "READ [ACP-800-2022]"),
    ("1983-88", "phased manufacturing programme: cut 'global content ... by about 93 percent within five years' (Bhargava's words)",
     93, "READ [ACP-BHARGAVA-2022] - wording ambiguous; quote, don't chart"),
    ("Nov 1987", "Maruti car, cumulative indigenisation, c.i.f. basis (govt answer in Parliament, 29 Aug 1988)", 82.86, "SECOND [LS-RS-RECORDS]"),
    ("1989", "Maruti car indigenisation (govt answer in Parliament)", 86.23, "SECOND [LS-RS-RECORDS]"),
    ("1992-93 target", "Maruti 800 weighted average indigenisation target", 92.5, "SECOND [LS-RS-RECORDS]"),
    ("FY2024-25", "input material by value bought directly from within India (all models)", 94.36, "READ [MSIL-AR2026]"),
    ("FY2025-26", "input material by value bought directly from within India (all models; lower 'largely on account of EVs')", 91.06, "READ [MSIL-AR2026]"),
]
VENDORS = {"Dec 2008": "around 225 vendors", "FY2025-26": "450+ Tier-I suppliers"}   # [MSIL-PR-2008] [MSIL-AR2026]
SUPPLIER_ASSOCIATES = {    # suppliers set up in the 1980s in which Maruti still holds equity (31 Mar 2026) [MSIL-AR2026]; year from the CIN
    "Bharat Seats": dict(incorporated=1986, maruti_pct=14.81),
    "SKH Metals": dict(incorporated=1986, maruti_pct=37.03),
    "Jay Bharat Maruti": dict(incorporated=1987, maruti_pct=29.28),
}   # Krishna Maruti (15.79%): its CIN shows 1991 - other sites say 1986: year not used. Sona (steering): no READ source - not used.
COMPONENT_EXPORTS_USD = 20e9                   # "more than USD20 billion" a year (Bhargava, Dec 2023, the whole Indian component industry) [ACP-BHARGAVA-2023]

# ================================================================ 7. Maruti Suzuki today
FY26 = dict(released=date(2026, 4, 28), total_units=2_422_713, domestic_units=1_974_939, exports=447_774,
            domestic_own_brand=1_861_704,                                     # [MSIL-SALES-MAR26]
            net_sales_rs=1_743_695 * M, net_sales_growth_pct=20.2, net_profit_rs=144_454 * M,
            production_units_lakh=23.4, capacity_lakh=24, share_of_india_pv_exports_pct=49,
            dividend_rs=140, pending_orders=190_000)                          # [MSIL-FY26] [MSIL-PROD-FY26]
FY25 = dict(total_units=2_234_266, domestic_units=1_901_681, exports=332_585, net_profit_rs=142_976 * M)   # [MSIL-FY26]
Q2FY27 = dict(released=date(2026, 10, 27), period="Jul-Sep 2026", total_units=696_654, growth_pct=26.5, exports=108_119,
              exports_prev=110_487, domestic_share_pct=40.8, net_sales_rs=506_155 * M, net_sales_prev_rs=401_358 * M,
              net_profit_rs=24_149 * M, net_profit_prev_rs=33_028 * M, ebit_rs=28_037 * M, ebit_prev_rs=33_820 * M,
              pending_bookings=200_000)                                       # [MSIL-Q2FY27]
H1FY27 = dict(total_units=1_379_378, domestic=1_146_523, exports=232_855, net_sales_rs=1_005_746 * M, net_profit_rs=57_670 * M)  # [MSIL-Q2FY27]
SHARES_OUTSTANDING = 314_402_574               # [MSIL-AR2026], 31 Mar 2026 (no change reported since)
NSE_CLOSE = dict(date=date(2026, 12, 29), rs=12_963.0)    # [YF-NSE]
USDINR = dict(date=date(2026, 12, 29), rate=93.4999, kind="market close (Yahoo Finance), not RBI/FBIL reference")   # [YF-NSE]
ALTO_K10_2025 = dict(date=date(2025, 9, 22), rs=3.70 * LAKH, exact_rs_second=369_900)   # [ACI-GST-2025]; exact figure SECOND

# ================================================================ 8. scale anchors (official data)
GNI_PC = {1983: 3_039.58, 2025: 232_986.41}    # Rs per person per year, current prices [WB]
RS_PER_USD = {1983: 10.0989, 2025: 87.1584}    # official average [WB]
CPI_INDIA = {1983: 13.2937, 2025: 233.0631}    # 2010 = 100 [WB]
CPI_US = {1983: 99.6, 2024: 313.689}           # CPI-U annual averages [FRED-CPI]

# ================================================================ derived values (COMPUTED)
price_years_income_1983 = PRICE_1983 / GNI_PC[1983]                  # 15.6 years of average income per person
gni_pc_month_1983 = GNI_PC[1983] / 12                                # Rs 253 a month
alto_years_income_2025 = ALTO_K10_2025["rs"] / GNI_PC[2025]          # 1.59
cpi_mult_india = CPI_INDIA[2025] / CPI_INDIA[1983]                   # x17.53
price_1983_in_2025_rs = PRICE_1983 * cpi_mult_india                  # about Rs 8.33 lakh (2025 rupees)
price_1983_usd = PRICE_1983 / RS_PER_USD[1983]                       # about $4,700 (1983 dollars)
price_1983_usd_in_2024 = price_1983_usd * CPI_US[2024] / CPI_US[1983]   # about $14,800 (2024 dollars, US CPI)
price_in_petrol_litres = PRICE_1983 / PETROL_1983_PER_L               # about 7,700 litres
bookings_vs_plan = BOOKINGS_FIRST_YEAR / PLAN[1]                     # 6x
fy26_per_day = FY26["total_units"] / 365                             # 6,638 a day
days_for_1983_industry = INDUSTRY_1983 / fy26_per_day                # about 6 days
fy26_vs_industry_1983 = FY26["total_units"] / INDUSTRY_1983          # 60.6x
fy26_prod_vs_first_year_plan = FY26["production_units_lakh"] * LAKH / PLAN[1]   # 117x
m800_life_in_fy26_years = M800_TOTAL / FY26["total_units"]           # 1.2 years of today's sales
exports_vs_first_lot = FY26["exports"] / FIRST_EXPORT["first_lot"]   # 896x (rounded down: "about 900 times")
m800_share_of_maruti_3cr = M800_TOTAL / MARUTI_CUMULATIVE_PRODUCTION["2024 (Apr)"]   # about 1 in 10 Marutis ever built
fy26_oem_sales = FY26["domestic_units"] - FY26["domestic_own_brand"]  # 113,235 sold to other carmakers
fy26_export_growth = FY26["exports"] / FY25["exports"] - 1           # +34.6%
fy26_profit_growth = FY26["net_profit_rs"] / FY25["net_profit_rs"] - 1   # +1.0%
q2_domestic = Q2FY27["total_units"] - Q2FY27["exports"]              # 588,535 (includes sales to other carmakers)
q2_sales_growth = Q2FY27["net_sales_rs"] / Q2FY27["net_sales_prev_rs"] - 1      # +26.1%
q2_profit_change = Q2FY27["net_profit_rs"] / Q2FY27["net_profit_prev_rs"] - 1   # -26.9%
mcap_rs = NSE_CLOSE["rs"] * SHARES_OUTSTANDING                       # Rs 4.08 lakh crore
mcap_usd = mcap_rs / USDINR["rate"]                                  # $43.6 billion
fy26_sales_usd = FY26["net_sales_rs"] / RS_PER_USD[2025]             # $20.0 billion (calendar-2025 average rate)
rights_2002_check = RIGHTS_2002["price_rs"] * RIGHTS_2002["suzuki_shares"]      # Rs 400 crore
govt_after_rights = GOVT_STAKE_BEFORE_2002 - GOVT_2002_03["pct_reduction"]      # 45.54%
govt_exit_check = GOVT_EXIT_2007["shares"] * GOVT_EXIT_2007["avg_price_rs"]      # Rs 2,365 crore vs "Rs 2,360 crore"
govt_total_rs_crore = GOVT_2002_03["rs_crore"] + IPO_2003["govt_rs_crore"] + GOVT_2006["rs_crore"] + GOVT_EXIT_2007["rs_crore"]  # 5,933
ipo_first_day_gain = IPO_2003["first_close_rs"] / IPO_2003["price_rs"] - 1      # +31%
m800_years = (M800_LAST - FIRST_DELIVERY).days / 365.25              # 30.1 years
stake_steps = sorted(SUZUKI_STAKE.items())

# ================================================================ true-scale pictures for the designer
TRUE_SCALE = {
    "HOOK: the whole 1983 industry vs one company today": dict(a=INDUSTRY_1983, b=FY26["total_units"], ratio=fy26_vs_industry_1983,
        days=days_for_1983_industry, linear_ok=True,
        note="One block = 40,000 cars = India's ENTIRE car output in a year around 1983 (two makers; Maruti Suzuki's own 2008 words). "
             "Beside it, Maruti Suzuki's FY2025-26 sales: 24,22,713 = 60.6 blocks (draw 60 full blocks and a 0.6 sliver, same size). "
             "Tag: 'Today: about 6 days of Maruti sales'. Labels: '1983 · whole industry' / 'FY2025-26 · one company'."),
    "Price vs income, then and now": dict(then=price_years_income_1983, now=alto_years_income_2025, linear_ok=True,
        note="Bars in YEARS of average income per person (World Bank GNI per capita, current rupees). 1983: Rs 47,500 / Rs 3,040 = "
             "15.6 years (Rs 253 a month). Sept 2025: cheapest Maruti, Alto K10 from Rs 3.70 lakh ex-showroom / Rs 2,32,986 = 1.6 "
             "years. Bar heights 15.6 vs 1.6 (a 10:1 ratio). Caption: 'average per person, not a household; buyers in 1983 were the "
             "better-off; different cars and taxes'. COMPUTED."),
    "The queue: bookings vs plan": dict(bookings=BOOKINGS_FIRST_YEAR, plan_y1=PLAN[1], plan_y2=PLAN[2], ratio=bookings_vs_plan,
        linear_ok=True, note="120 small car icons (1 icon = 1,000 bookings) vs 20 icons lit for year-one output (20,000) and 40 for "
             "year two (40,000). Bhargava, Dec 2023. Add 'capacity not raised until 1992-93 (needed foreign exchange)'."),
    "Stake ladder": dict(steps=stake_steps, linear_ok=True,
        note="Five rungs on a 0-100% axis with a 50% line: 26% (Oct 1982), 40% (1987), 50% (1992), 54.2% (May 2002: majority), "
             "58.53% (31 Mar 2026). Do not start the axis at 20%. Side notes: 2003 IPO at Rs 125; government exit 10 May 2007."),
    "800 production, cumulative": dict(series=M800_CUMULATIVE, linear_ok=True,
        note="Step line in lakh units: 1 (1986-87), 5 (1992-93), 10 (1996-97), 15 (1999-2000), 20 (2002-03), 25 (2005-06), 27 (Dec "
             "2008), 29.2 (Jan 2014). The x-axis is uneven in time: space the points by real dates. End label: '29.2 lakh made · 26.8 "
             "lakh sold in India · 2.4 lakh exported' (PTI, Dec 2023)."),
    "Market share": dict(series=MARKET_SHARE, linear_ok=True,
        note="Five dots, NOT a continuous line (measures differ): ~83% (about 1998, cars), 56.8% (2000), over 54% (Dec 2008), about 40% "
             "(FY2025-26, retail), 40.8% (Q2 FY2026-27, domestic). Axis 0-100%."),
    "Supplier industry": dict(vendors=VENDORS, inputs_india=(94.36, 91.06), linear_ok=True,
        note="Then: kits from Japan (no % sourced for 1983). Now: 91.06 of every 100 rupees of inputs bought directly from suppliers "
             "in India (FY2025-26; 94.36 in FY2024-25). Draw a 100-coin tray with 91 lit. Suppliers: about 225 (2008) -> 450+ Tier-I "
             "(FY2026). The 1980s Parliament figures (82.86% in 1987 etc.) are SECOND: leave out, or show only with that label."),
    "Exports: first lot vs last year": dict(first=FIRST_EXPORT["first_lot"], fy26=FY26["exports"], ratio=exports_vs_first_lot,
        linear_ok=False, note="500 cars to Hungary (1987) vs 4,47,774 (FY2025-26) = about 900x: a linear bar would make 500 invisible; "
             "use a dot grid (1 dot = 500 cars: 1 dot vs 896 dots) or say it in words."),
}

# ================================================================ asserts: sources agree with each other
assert FIRST_DELIVERY.weekday() == 2 and M800_LAST.weekday() == 5          # Wed 14 Dec 1983; Sat 18 Jan 2014
assert JV["signed"] == date(1982, 10, 2) and JV["signed"].weekday() == 5
assert SUZUKI_STAKE[1982] == JV["suzuki_initial_pct"] and SUZUKI_STAKE[1987] == JV["option_to_pct"]
assert SUZUKI_STAKE[1987] - SUZUKI_STAKE[1982] == 14 and 1987 - 1982 == JV["option_years"]   # 26 -> 40 over five years
assert [v for _, v in stake_steps] == sorted(v for _, v in stake_steps)                      # the ladder only climbs
assert SUZUKI_STAKE[2002] > 50 > SUZUKI_STAKE[1987]                                          # majority only from 2002
assert abs(rights_2002_check - RIGHTS_2002["total_rs"]) / RIGHTS_2002["total_rs"] < 0.001     # 1.22M x Rs 3,280 = Rs 400 crore
assert RIGHTS_2002["control_premium_rs"] == GOVT_2002_03["rs_crore"] * CRORE                  # Rs 10 billion = Rs 1,000 crore
assert round(govt_after_rights, 2) == 45.54 and round(SUZUKI_STAKE[2002] + govt_after_rights, 2) == 99.74   # others 0.26%
assert abs(govt_exit_check / CRORE - GOVT_EXIT_2007["rs_crore"]) / GOVT_EXIT_2007["rs_crore"] < 0.005       # Rs 2,365 vs 2,360 crore
assert round(18.27 - GOVT_EXIT_2007["pct"], 2) == GOVT_2006["pct"]                            # the 2006 tranche: 8%
assert abs(govt_total_rs_crore * CRORE - 59.4e9) / 59.4e9 < 0.005                            # matches Ward's Rs 59.4 billion
assert M800_SPLIT["domestic"] + M800_SPLIT["exported"] == M800_TOTAL                          # 26.8 + 2.4 = 29.2 lakh
assert list(M800_CUMULATIVE.values()) == sorted(M800_CUMULATIVE.values())                     # milestones only rise
assert M800_TOTAL > 29 * LAKH and M800_TOTAL / M > 2.9                                        # "over 29 lakh" / "more than 2.9 million"
assert FY26["domestic_units"] + FY26["exports"] == FY26["total_units"]
assert FY25["domestic_units"] + FY25["exports"] == FY25["total_units"]
assert H1FY27["domestic"] + H1FY27["exports"] == H1FY27["total_units"]
assert round(Q2FY26_SHARE, 1) == 38.6
assert FY26["production_units_lakh"] <= FY26["capacity_lakh"]                                 # 23.4 of 24 lakh
assert IPO_2003["floor_rs"] < IPO_2003["price_rs"] < IPO_2003["first_close_rs"]
assert IPO_2003["listed"].weekday() == 2 and NSE_CLOSE["date"].weekday() == 1                 # Wed 9 Jul 2003; Tue 29 Dec 2026
assert MARKET_SHARE["about 1998, passenger cars ('three years ago' in a May 2001 article)"] > MARKET_SHARE["2000, passenger cars"]
assert INDUSTRY_1981_RANGE[1] == INDUSTRY_1983 and TARGET_CARS_A_YEAR / INDUSTRY_1983 == 2.5   # target = 2.5x the whole market
assert PRICE_1983 in (47_500,) and min(PRICE_1983_OTHER_REPORTS) - PRICE_1983 == 500           # reports differ by Rs 500-2,500

# ================================================================ asserts: what a narrator may say (fixes the rounding)
assert round(price_years_income_1983, 1) == 15.6 and round(gni_pc_month_1983) == 253       # "about 15 and a half years of income"
assert round(alto_years_income_2025, 1) == 1.6                                             # "about a year and a half"
assert round(cpi_mult_india, 2) == 17.53 and round(price_1983_in_2025_rs / LAKH, 2) == 8.33   # "about Rs 8.3 lakh in 2025 rupees"
assert round(price_1983_usd) == 4_703 and round(price_1983_usd_in_2024, -2) == 14_800      # "about $4,700 then; about $14,800 in 2024 dollars"
assert round(price_in_petrol_litres, -2) == 7_700                                          # "about 7,700 litres of petrol"
assert bookings_vs_plan == 6                                                               # "six times what it planned to make"
assert round(fy26_per_day) == 6_638 and round(days_for_1983_industry) == 6                # "about six days"
assert round(fy26_vs_industry_1983, 1) == 60.6                                             # "about 60 times"
assert round(fy26_prod_vs_first_year_plan) == 117                                          # "more than a hundred times"
assert round(m800_life_in_fy26_years, 1) == 1.2 and 14 < m800_life_in_fy26_years * 12 < 15   # "about 1.2 years (14-15 months) of today's sales"
assert int(exports_vs_first_lot) == 895 and round(exports_vs_first_lot, -2) == 900         # "about 900 times"
assert round(m800_share_of_maruti_3cr * 100) == 10                                         # "about one in ten Marutis ever made"
assert fy26_oem_sales == 113_235
assert round(fy26_export_growth * 100, 1) == 34.6 and round(fy26_profit_growth * 100, 1) == 1.0
assert q2_domestic == 588_535
assert round(q2_sales_growth * 100, 1) == 26.1 and round(q2_profit_change * 100, 1) == -26.9
assert round(FY26["net_sales_rs"] / LAKH_CRORE, 2) == 1.74 and round(FY26["net_profit_rs"] / CRORE) == 14_445   # Rs 1.74 lakh crore; Rs 14,445 crore
assert round(Q2FY27["net_sales_rs"] / CRORE, 1) == 50_615.5 and round(Q2FY27["net_profit_rs"] / CRORE, 1) == 2_414.9
assert round(mcap_rs / LAKH_CRORE, 2) == 4.08 and round(mcap_usd / 1e9, 1) == 43.6         # "about Rs 4.08 lakh crore (about $43.6 billion)"
assert round(fy26_sales_usd / 1e9, 1) == 20.0                                              # "about $20 billion (at 2025's average rate)"
assert round(ipo_first_day_gain * 100) == 31                                               # Rs 125 -> Rs 164.30 (BT's '32%' used Rs 165)
assert round(m800_years) == 30                                                             # "thirty years"
assert round((FIRST_DELIVERY - JV["signed"]).days / 30.44) == 14                           # JV to first car: about 14 months

# ================================================================ title (<= 60 chars, the searchable phrase first)
TITLE_IDEA = "Maruti 800 History: How a ₹47,500 Car Put India on Wheels"   # pays off: price, queue, suppliers, reliability, timing
TITLE_ALTERNATES = ["How Did the Maruti 800 Put India on Wheels?",            # safest: no disputed price, question form
                    "Maruti 800: How a ₹47,500 Car Put India on Wheels",       # the brief's working title
                    "Maruti 800: 1.2 Lakh Bookings for 20,000 Cars a Year"]    # Bhargava's numbers; pays off in ch. 2
assert all(len(t) <= 60 for t in [TITLE_IDEA] + TITLE_ALTERNATES)
assert all("Maruti 800" in t for t in [TITLE_IDEA] + TITLE_ALTERNATES)

TIME_SENSITIVE = {
    "Q3 FY2026-27": "Maruti's Oct-Dec 2026 results are due in late January 2027, possibly before airing (1 Feb 2027). If they are out "
                    "on build day, either add them with their date or keep 'Q2 FY2026-27 (Jul-Sep 2026), released 27 Oct 2026' on screen.",
    "Market value": "Rs 4.08 lakh crore is COMPUTED from the 29 Dec 2026 NSE close (Rs 12,963) x 314,402,574 shares: always say 'on 29 "
                    "December 2026'. The US$ figure uses a market rate (93.50), not RBI's reference rate.",
    "Alto K10 price": "Rs 3.70 lakh is the 22 Sep 2025 dealer list price (Autocar India); prices may have changed by Feb 2027 - keep the "
                      "date, or re-check on build day.",
}

LEFT_OUT = """
POLITICS (owner rule: no politics):
- Who founded the idea, who handed over the first keys, why 14 December was chosen, and every politician linked to Maruti's origin
  (the 1970s company, its nationalisation, the founding decisions): OUT. Company facts only: "a government company, Maruti Udyog,
  was set up in 1981"; "the first buyer received the keys on 14 December 1983". The 2008 Maruti release, Autocar India and Autocar
  Professional all name the then Prime Minister and her son - do not repeat it, and do not show photos of the ceremony.
- Bhargava's and Ward's remarks that the 1990s dispute was driven by "political considerations"; ministers quoted on the 2003 IPO and
  the 2007 exit; Business Today's 2006 praise of one government and criticism of another: OUT. Say "the government" with dates.
- "Was it sold too cheaply?" comparisons (government's ~Rs 5,933 crore of proceeds vs today's market value): OUT - it is a political
  judgement and reads as a stock pitch. The proceeds may be stated as dated facts in the control chapter.
- The GST cut of 22 Sep 2025: state it as a tax change with its date, no credit to anyone (Maruti's own release thanks "the current
  government's policy environment" - do not repeat).
- L036 link: Maruti Udyog appears in L036 only as the victim in a 1990s court case. No mention here.
FOLKLORE AND WEAK NUMBERS:
- "Rs 47,500 ex-showroom Delhi": the city/ex-showroom basis is NOT documented. Say "about Rs 47,500 - what the first buyer paid
  (Autocar India)". Other reports: Rs 48,000 (Autocar India 2009, 2013) and Rs 50,000 (rounded; AFP 2014, Sorabjee 2023).
- "Rs 52,500 on-road", "Rs 10,000 booking deposit", "bookings opened 9 April 1983", "1.35 lakh bookings by 8 June 1983",
  "three-year waiting lists": snippets or Wikipedia only. Use Bhargava's "1,20,000 bookings [within the first year]".
- "2.87 million made / 2.66 million sold in India" (Wikipedia): replaced by PTI's 29.2 lakh / 26.8 lakh / 2.4 lakh and the
  company's "over 29 lakh" / "more than 2.9 million". "2.5 million" (CarWale) and "2.7 million" (2008 figure) are older or lower.
- Mileage: no 1983 fuel-economy figure for the 800, the Ambassador or the Padmini was found in a READ source (Rushlane's "25.95
  kmpl" is unsourced). Say "fuel-efficient" only as the company's goal ("low cost, fuel efficient cars", Maruti, 2008).
- Ambassador / Padmini prices in 1983-84: only a 1982 Parliament answer (Rs 73,525.20 / Rs 69,604.26, SECOND) and Evo India's
  "around Rs 80,000" (SECOND). Not for screen. And 148's "24,000 a year" is not repeated.
- Localisation percentages from the 1980s (82.86% in Nov 1987, 86.23% in 1989, 92.5% target for 1992-93, "95% by 1988-89"): seen
  only as search snippets of Parliament answers; members disputed them at the time. Use Bhargava's own words and the FY2026
  91.06% (different measure), or show the snippets with a SECOND label.
- "The 800 doubled India's car sales within two years" and "buyers paid twice the price": a columnist's claims (Sorabjee); usable
  only as attributed opinion ("Autocar India's editor wrote..."), not as data.
- "In 1997, 8 out of 10 vehicles sold were Marutis" (Autocar 2018): no measure given; use Ward's 83% (cars, about 1998) instead.
- Suzuki's "We started manufacturing 40,000 cars a year" (2026) vs Bhargava's 20,000-then-40,000 plan; Sorabjee's "only 20,000 a
  year": conflicting, so only Bhargava's plan is used, as a plan.
- Ward's "listed at Rs132" (2007): contradicted by the trading record (first close Rs 164.30). Autocar's "January 18, 2013": a
  misprint for 2014. Ward's "began production in 1984": production began in December 1983.
- Government stake path after 2002 (45.54% -> 18.27%?): the Economic Survey's 27.5% and the news reports' 25% / 18.27% do not add up
  (0.23-point gap). Do not draw the government's stake; draw Suzuki's ladder only.
- IPO returns ("Rs 1 lakh became Rs 1 crore", "100x"): OUT - survivorship and a stock pitch. The IPO is told only as the
  government selling shares to the public in June 2003 at Rs 125, about 10 times oversubscribed.
- Osamu Suzuki's personal stories (offices without air-conditioning, uniforms, canteen), "the man who took a gamble", "visionary",
  "legend": OUT (hero framing). He may be named as Suzuki's head who signed the 1982 venture and who died in Dec 2024 (SECOND).
- Harpal Singh's later life, death, family and house: OUT (private person; only the documented first-sale facts are used).
- The 1997-98 dispute: optional one neutral line ("a dispute over who would run the company went to arbitration in 1997 and was
  settled in 1998", SMC history). No names, no blame.
- The 2012 Manesar plant violence, labour cases, recalls, CCI fines, and Maruti's 2001 first loss: outside this film's spine; not
  researched beyond the one Ward's line (first loss, FY2000-01) - leave out.
"""

CARE = """
NO INVESTMENT ADVICE. The film tells a company's history and today's dated results. It never says or implies that anyone should buy,
  hold or sell Maruti Suzuki (or any) shares; no price targets; no "if you had invested". The market value is shown once, dated
  ("about Rs 4.08 lakh crore on 29 December 2026, computed from the NSE closing price"), with "Past results do not predict future
  returns. For education only. Not investment advice." on screen. Show the bad with the good: Q2 FY2026-27 profit fell 26.9%.
NO POLITICS. "The government" with dates; no minister, party, or Prime Minister named or shown; no ceremony photos (they show
  politicians). The 1991 reforms are "the 1991 economic reforms"; the 1993 delicensing is "car making was delicensed in 1993"
  (Bhargava's words). The GST cut is "a GST cut on 22 Sep 2025".
LIVING PEOPLE. R.C. Bhargava (chairman; with Maruti since 1981), Toshihiro Suzuki (SMC president), Hisashi Takeuchi (MD & CEO), C.V.
  Raman (executive director in 2014), Puneet Dhawan (DGM in 2014), Hormazd Sorabjee (journalist): roles, dates and their own
  published words only (quotes above, with dates). No adjectives of praise. Bhargava's recollection of what Suzuki told him is
  his memory - say "Bhargava recalls".
THE DEAD. Osamu Suzuki (died 25 Dec 2024, SECOND - confirm before saying it) and Harpal Singh: facts only. Harpal Singh is a private
  person: name, "an Indian Airlines employee", "won the chance in a lucky draw", "paid about Rs 47,500" - nothing more; no photo of
  him or his family; the restored car at Maruti's HQ may be mentioned (PTI, 2023).
NO HERO WORSHIP. Many hands: a government company and its managers, Suzuki's engineers, hundreds of suppliers, dealers and service
  workshops, workers, buyers, and timing (rising incomes, the 1991 reforms). Not "one man's gamble", not "single-handedly". Quote
  Bhargava's own modesty line: "Maruti succeeded in growing because it actually met the real needs of the market."
COMPETITORS FACTUALLY. The Ambassador and the Padmini were the two established cars ("the duopoly", PTI). No mockery ("dinosaurs",
  "diabolical", "antiquated" are columnists' words - do not use them). Say what the 800 added (front-wheel drive, disc brakes, a
  small light body), not what the others "lacked". Never reuse 148's numbers or lesson line.
THE PRICE. "About Rs 47,500 - what the first buyer paid (Autocar India); reports range up to Rs 50,000." The 15.6-years-of-income
  figure is COMPUTED (World Bank, per person, not per household): say "the average Indian's income for about 15 years", and add
  that early buyers were the better-off (true for any car then). The Rs 8.3 lakh figure is "in 2025 rupees, using consumer prices
  (World Bank)", not "what it would cost today".
DIFFERENT MEASURES. Market share (cars vs passenger vehicles vs retail vs domestic) and localisation (c.i.f. indigenisation vs share
  of inputs bought in India) change measure across years: label every dot; never connect them as one trend line.
PROTECTED MARKET. The film must say plainly that the 800 was born in a protected market with a government owner, tax concessions
  were reported (Sorabjee, 2013: "Easy approvals and several tax concessions which favoured Maruti cars certainly did help in the
  early years" - attributed opinion), and that competition came only in the 1990s, when its share fell (83% -> 56.8%, Ward's).
PHOTOS. A car photo showing a badge is fine with credit; no logo as artwork; CC BY-SA photos keep their licence and credit (the
  repo tool fetches CC BY / CC0 / PD only). No AI images of real cars, people or events. A drawn document quotes only words in
  this file and is labelled RECREATION.
VOICE. "eight hundred", "forty-seven thousand five hundred rupees", "one lakh twenty thousand", "twenty-nine point two lakh",
  "four point zero eight lakh crore"; "Maruti" (mah-ROO-tee) - check the voice; "Padmini" (PUD-mi-nee); "Gurgaon" (GUR-gaon).
"""

STORY = """
Hook + six chapters, ~1,300-1,600 words, facts only from this file. Spine: a small car sized to what Indians needed, built with a
partner's know-how and a local supply chain, met a market that had been frozen for decades - and the company outgrew the car.

HOOK (<= 45 s). Frame 0, true scale: one block = 40,000 cars - India's ENTIRE car output in a year around 1983 (two makers).
Beside it, 60 and a half blocks: what ONE company, Maruti Suzuki, sold in FY2025-26 (24,22,713). Tag: "Today: about 6 days of
sales." Question in huge type: HOW DID ONE SMALL CAR DO THIS? Then the car: the Maruti 800, about Rs 47,500, first delivered on
14 December 1983. Promise: the partner, the queue, the suppliers, the end of the car in 2014, and what an ordinary person can
honestly take from it.
OPEN LOOP A: "In its first year it drew 1,20,000 bookings for a plan of 20,000 cars. Why?" (pays ch. 2-3)
OPEN LOOP B: "And how did a government company end up controlled by its Japanese partner?" (pays ch. 4)
OPEN LOOP C: "Why the car itself had to die - and what that teaches." (pays ch. 5-6)

1. A MARKET FROZEN AT 40,000 (1981-1983). Two makers, about 35,000-40,000 cars a year (Bhargava; Maruti 2008). A government company,
   Maruti Udyog, set up in 1981 with a target of 1,00,000 cars a year - two and a half times the whole market. It needed foreign
   know-how: talks with Suzuki from April 1982, agreement signed 2 October 1982; Suzuki took 26%, with a path to 40% in five years
   (Bhargava). The product was sized to the need: in Maruti's survey, more than 90% of the time a car carried four or fewer people
   (Bhargava). A 796 cc, three-cylinder, 39 bhp small car with front-wheel drive and disc brakes. About 14 months after the
   agreement, on 14 December 1983, the first buyer - Harpal Singh, an Indian Airlines employee who won a lucky draw - received the
   keys; he paid about Rs 47,500. True scale: that was about 15.6 years of the average Indian's income (World Bank, COMPUTED);
   today's cheapest Maruti is about 1.6 years. Loop: "So who could afford it - and why did so many try?"

2. THE QUEUE (1983-1992) - pays LOOP A. Bhargava recalls Suzuki telling him "You don't get customers to book cars they have never
   seen" - then
   1,20,000 bookings came in the first year, six times the 20,000-car plan (40,000 the year after). The plant could not grow until
   1992-93: expansion needed foreign exchange (Bhargava). Trade press reported buyers paying premiums to skip the queue (attributed).
   The count still climbed: 1 lakh 800s by 1986-87, 5 lakh by 1992-93 (PTI). In 1987 the first lot - 500 cars - went to Hungary.
   Loop: "But demand alone doesn't build an industry. Where did the parts come from?"

3. WHY IT WON, AND WHAT IT SEEDED. Not price alone: a modern small design, low running and service cost (Bhargava, on Maruti's edge
   when rivals came in the 1990s: "Low cost of ownership, and convenience in terms of access to dealers"), and service stations for
   800 owners outside the cities. The first cars
   were kits from Japan assembled at Gurgaon; a phased programme pushed parts makers to set up in India (Bhargava's "within five
   years"). Suppliers born in those years are still Maruti partners: Bharat Seats (1986), SKH Metals (1986), Jay Bharat Maruti
   (1987) - Maruti still owns 14.81%, 37.03%, 29.28%. About 225 vendors by 2008; 450+ Tier-I suppliers now; 91 of every 100 rupees
   of inputs are bought from suppliers in India (FY2025-26). When the economy opened in the 1990s, those component makers "became the
   foundation for global car companies as well" (Maruti, 2008). At its peak Maruti had about 83% of car sales (about 1998, Ward's).
   Loop: "Then the rivals came - and so did a fight over who would control Maruti."

4. CONTROL AND MONEY (1987-2007) - pays LOOP B. The stake ladder: 26% (1982) -> 40% (1987) -> 50% (1992, equal partners) -> 54.2%
   (May 2002: Suzuki subscribed the government's share of a Rs 400 crore rights issue and paid a Rs 1,000 crore control premium) ->
   58.53% today. June 2003: the government sold 27.5% to the public at Rs 125 a share (about 10 times oversubscribed; Rs 993 crore);
   May 2007: it sold its last 10.27% for Rs 2,360 crore and left; the company became Maruti Suzuki India (2007). Meanwhile competition
   arrived: share fell to 56.8% in 2000 (Ward's). (Optional neutral line: a 1997 dispute over appointing the managing director went
   to arbitration and was settled in 1998.) Loop: "And the little car that started it all? Its time was running out."

5. THE END OF THE 800 (2010-2014) - pays LOOP C (part 1). Buyers wanted more ("rising buyer aspirations", the Alto - Autocar 2010).
   Maruti chose not to upgrade the 800 for the BS IV emission rules: from April 2010 it left 13 big cities. On 18 January 2014 the last
   one - Firebrick Red, bound for Shillong - left Gurgaon. "Now on the 18th of January we have stopped the M-800 production
   completely." (C.V. Raman, Feb 2014). Total: 29.2 lakh made (26.8 lakh sold in India, 2.4 lakh exported) - about 1.2 years
   (14 to 15 months) of today's Maruti sales, and about one in ten of the 3 crore cars Maruti had built by 2024. In November 2026 it became the first
   Indian car to win FIVA's World Vehicle Heritage Award. Loop: "So what is left of the 800 today?"

6. MARUTI SUZUKI TODAY, AND WHAT YOU CAN HONESTLY TAKE - pays LOOP C. FY2025-26 (released 28 Apr 2026): 24,22,713 cars, Rs 1.74 lakh
   crore of net sales, Rs 14,445 crore net profit, 4,47,774 exports (49% of India's passenger-vehicle exports). Q2 FY2026-27 (Jul-Sep
   2026, released 27 Oct 2026): a record 6,96,654 cars and 40.8% of the domestic market - but net profit fell 26.9% (mark-to-market
   losses and commodity costs). Market value about Rs 4.08 lakh crore on 29 Dec 2026 (COMPUTED). USABLE: (1) size the product to
   what people can afford and maintain; (2) borrow know-how you lack - partner; (3) build the supply chain around you; (4) running
   cost and reliability matter as much as the sticker. HONEST LIMITS: a protected market and a government owner in the 1980s,
   reported tax help, timing (rising incomes, 1991), and survivorship - many protected projects failed (the Nano film, in one line,
   without its numbers). Past results do not predict future returns; this is not advice about any share. END: pull back to the
   hook - one block of 40,000 beside sixty - now labelled "1983: the whole industry" and "now: six days".
"""

PHOTOS = """
Freely licensed leads only (CC BY, CC BY-SA, CC0, public domain). Nothing downloaded. Openverse answered 429 all day; the Commons
API answered twice, then 429 - remaining file pages were read through the page tool (READ*). tools/fetch_photo.py takes only CC BY /
CC0 / PD; CC BY-SA files need the film agent's care (credit + same licence for the photo) or a CC BY alternative. LOOK at every file
before use: no identifiable private person as the subject, no number plate in close-up as the hero.
ALREADY IN THE REPO: no Maruti 800, Ambassador, Padmini or Gurgaon photo exists in assets/photos/. Possibly useful:
- assets/photos/tata_nano_street.jpg - "Tata Nano", MikeSense80, CC BY 2.0, https://www.flickr.com/photos/46705492@N03/4290414489
  (only for the optional one-line Nano contrast; 088 already used it).
- assets/photos/car_showroom_interior.jpg - mercedes818, CC BY 2.0 (a generic showroom; NOT India - avoid as "Maruti").
MARUTI 800 (exterior):
- BEST (CC BY): https://commons.wikimedia.org/wiki/File:First_gen_Maruti_800.jpg - "First generation Maruti 800 DX", Aashim Tyagi
  (Flickr "Bangalore_Street 8", https://www.flickr.com/photos/aashimtyagi/4789783450/), cropped by Mr.choppers; CC BY 2.0; taken 25
  Jun 2010; 2070x1660. Same photo, tighter crop: File:Maruti_800_first.jpg (984x523). People in frame: not stated - look first.
- The original 1983 shape (SS80): https://commons.wikimedia.org/wiki/File:Gedee_Car_Museum-Indian_Cars_Section-Maruti_Udyog_Ltd-Maruti_SS_80-WUS-05413.jpg
  - Rainer Halama, CC BY-SA 4.0, 4806x3204 (museum exhibit, Coimbatore; the "1983" in its metadata is the model year, not the photo date).
- https://commons.wikimedia.org/wiki/File:Maruti_800_1980s_model_Goa_2013-05.jpg - Polytope4d, CC BY-SA 3.0, 19 May 2013, 1407x1407.
- https://commons.wikimedia.org/wiki/File:A_Feb_1987_Facelift_Model_of_Maruti_Suzuki_800_in_India.jpg - Simrandeep CHAMAK, CC BY-SA
  4.0, 22 Aug 2009, 3648x2736 (the 1986-87 second shape; its caption's technical claims are the uploader's, not a source).
- https://commons.wikimedia.org/wiki/File:Maruti_Suzuki_800.jpg - Navas Puthanazhi, CC BY-SA 4.0, 13 Feb 2023, 8000x6000 (Kerala).
- https://commons.wikimedia.org/wiki/File:MHV_Maruti_Suzuki_800_01.jpg - MartinHansV, public domain, 2006, only 640x454 (small).
- https://commons.wikimedia.org/wiki/File:To_Munsiyari_on_a_Maruti,_Uttarakhand.jpg - Flickr user 73109955@N00, CC BY 2.0, 5 Jan
  2006, 1024x768 (mountain road; check the model shown is an 800).
AMBASSADOR AND PADMINI (side by side, India, 1994):
- BEST: https://commons.wikimedia.org/wiki/File:Hindustan_Ambassador_(Morris_Oxford)_%26_Premier_Padmini_(Fiat_1100_-_103)_(16463607441).jpg
  - Andrew Bone (Flickr https://www.flickr.com/photos/andreboeni/16463607441/), CC BY 2.0, "Spotted in Goa, India, October 1994",
  1792x2432 (portrait). Both incumbents in one frame - ideal for "the duopoly", shown respectfully.
- https://commons.wikimedia.org/wiki/File:Premier_Padmini_(Fiat_1100)_in_Goa_India,_October_1994_(16874618681).jpg - Andrew Bone
  (https://www.flickr.com/photos/andreboeni/16874618681/), CC BY 2.0, Oct 1994, 2592x1728.
- Same photographer, same trip (licence NOT verified - read the page first): "Hindustan Ambassador Wagon in Goa India, October 1994
  (16874611051).jpg"; "Premier Fiat 1100 103 & Hindustan Ambassador ... (16971941398).jpg"; "Premier Padmini (Fiat 1100) & Maruti
  Minibus (both built in India) (16952338817).jpg" (a Maruti van beside a Padmini - check).
INDIAN STREETS WITH CARS, 1990s:
- https://commons.wikimedia.org/wiki/File:1996_-229-19_New_Delhi_(2233418389).jpg - Dan Lundberg (Flickr
  https://www.flickr.com/photos/9508280@N07/2233418389/), CC BY-SA 2.0, a 1996 photo scanned in 2008 ("Foggy New Delhi with a
  government building trying to peek through"; an Ambassador in frame). 1692x986.
- Andrew Bone's Goa, October 1994 photos above double as 1990s street scenes.
GURGAON PLANT: no freely licensed photo found (Commons Category:Maruti_Suzuki holds logos, dealerships and photos of politicians -
  do not use those). Draw the plant as a simple labelled outline ("Gurgaon, 1983"), or use no plant image.
DRAW, DON'T PHOTOGRAPH: the 40,000-vs-24.2-lakh blocks, the income bars (15.6 vs 1.6 years), the 120-vs-20 booking icons, the stake
  ladder, the 800 production step line, the market-share dots, the 100-coin supplier tray, the 500-vs-4,47,774 export dots, a map
  pin for Gurgaon and one for Shillong (the last car's route). A RECREATION card may quote only words in this file (e.g. Raman's
  line, Bhargava's lines, the 2008 release's "40,000 cars annually"), labelled RECREATION; no Maruti logo as artwork.
DO NOT USE: photos of the 1983 key ceremony (politicians), photos of Harpal Singh or his family, AI images, dealership signage as a
  hero, stock photos implying endorsement.
"""
# ===================================================================================================================
# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================
# ===================================================================================================================

# =====================================================================================================================
# ============================== THE FILM BLOCK (stage 1, 31 Dec 2026): what the film shows and says ==================
# =====================================================================================================================
# Every on-screen string of chapter 1 and the voice's figures for chapters II-VI, computed from the MODEL BLOCK above and
# asserted (the rounding the narrator says). Later stages: add your own block BELOW this one (above the last line).


def grp(n):
    """Indian digit grouping: 2422713 -> '24,22,713'"""
    s = str(int(round(n)))
    neg = s.startswith("-")
    s = s.lstrip("-")
    if len(s) <= 3:
        return ("-" if neg else "") + s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:]); head = head[:-2]
    if head:
        parts.insert(0, head)
    return ("-" if neg else "") + ",".join(parts + [tail])


def inr(n):
    return "₹" + grp(n)


def lakh_s(x, nd=0):
    return ("₹{:." + str(nd) + "f} LAKH").format(x / LAKH)


def crore_s(x, nd=0):
    return "₹" + grp(round(x / CRORE)) + " CRORE" if nd == 0 else ("₹{:." + str(nd) + "f} CRORE").format(x / CRORE)


def lakh_crore_s(x, nd=2):
    return ("₹{:." + str(nd) + "f} LAKH CRORE").format(x / LAKH_CRORE)


assert grp(2_422_713) == "24,22,713" and grp(120_000) == "1,20,000" and grp(100_000) == "1,00,000" and grp(999) == "999"
assert inr(PRICE_1983) == "₹47,500" and grp(FY26["exports"]) == "4,47,774" and grp(Q2FY27["total_units"]) == "6,96,654"

# ------------------------------------------------------------------------- honesty labels (on screen)
RECREATION = "RECREATION"
COMPUTED = "COMPUTED"
NOMINAL = "ALL ₹ FIGURES NOMINAL"
NOT_ADVICE = "FOR EDUCATION ONLY · NOT INVESTMENT ADVICE"
PAST_RESULTS = "PAST RESULTS DO NOT PREDICT FUTURE RETURNS"
NOT_AFFILIATED = "NOT AFFILIATED WITH MARUTI SUZUKI OR SUZUKI"
DISCLAIMER = "For education only. Not financial advice. Not affiliated with Maruti Suzuki or Suzuki."
CARE_PAST = "Past results do not predict future returns. For education only. Not investment advice."   # CARE, verbatim
DRAWN_CAR = "DRAWN CARS ARE GENERIC SHAPES, NOT THE REAL DESIGN"

# ------------------------------------------------------------------------- dated source labels (short, for job cards)
SRC_PR2008 = "MARUTI SUZUKI · PRESS RELEASE · 13 DEC 2008"
SRC_FY26 = "MARUTI SUZUKI · FY2025-26 RESULTS · 28 APR 2026"
SRC_AR26 = "MARUTI SUZUKI · ANNUAL REPORT 2025-26"
SRC_Q2 = "QUARTER TO SEP 2026 · RESULTS 27 OCT 2026"
SRC_MCAP = "AS OF 29 DEC 2026 · COMPUTED FROM THE NSE CLOSE"
SRC_BHAR22 = "BHARGAVA · AUTOCAR PROFESSIONAL · 14 AUG 2022"
SRC_BHAR23 = "BHARGAVA · AUTOCAR PROFESSIONAL · 15 DEC 2023"
SRC_ACP07 = "AUTOCAR PROFESSIONAL · 4 SEP 2007"
SRC_ACP800 = "AUTOCAR PROFESSIONAL · 15 AUG 2022"
SRC_PTI23 = "PTI · 14 DEC 2023"
SRC_WB = "WORLD BANK · GNI PER PERSON, 1983 AND 2025"
SRC_PRICE = "AUTOCAR INDIA · 2013, 2018 · AUTOCAR PROFESSIONAL · 2023"
SRC_ALTO = "ALTO K10 FROM ₹3.70 LAKH · EX-SHOWROOM · 22 SEP 2025"
SRC_FIVA = "MARUTI SUZUKI · 16 NOV 2026"
FY26_LABEL = "FY2025-26 (YEAR TO MARCH 2026)"
Q2_LABEL = "QUARTER TO SEP 2026"
WEEKDAY = ("MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN")


def day_s(d):
    """'WED 14 DEC 1983'"""
    return f"{WEEKDAY[d.weekday()]} {d.day} {d.strftime('%b').upper()} {d.year}"


assert day_s(FIRST_DELIVERY) == "WED 14 DEC 1983" and day_s(JV["signed"]) == "SAT 2 OCT 1982" and day_s(M800_LAST) == "SAT 18 JAN 2014"

# ------------------------------------------------------------------------- THE UNIT (said on every station that counts cars)
TOKEN_CARS = 1_000                       # one car shape = 1,000 cars
TRAY_TOKENS = 40                         # one tray = 40 shapes = 40,000 cars = India's whole car output around 1983
TRAY_CARS = TOKEN_CARS * TRAY_TOKENS
assert TRAY_CARS == INDUSTRY_1983
UNIT_TOKEN = "ONE CAR SHAPE = 1,000 CARS"
UNIT_TRAY = "ONE TRAY = 40 SHAPES = 40,000 CARS"
UNIT_S = UNIT_TOKEN + " · " + UNIT_TRAY
TRAYS_FY26 = FY26["total_units"] / TRAY_CARS                        # 60.57 trays
TOKENS_FY26 = round(FY26["total_units"] / TOKEN_CARS)               # 2,423 shapes
TRAYS_FY26_FULL = int(TRAYS_FY26)                                   # 60 full trays
TRAY_LAST_TOKENS = TOKENS_FY26 - TRAYS_FY26_FULL * TRAY_TOKENS      # 23 shapes in the 61st tray (0.6 of a tray)
assert round(TRAYS_FY26, 1) == 60.6 and TOKENS_FY26 == 2_423 and TRAYS_FY26_FULL == 60 and TRAY_LAST_TOKENS == 23
assert abs(TRAY_LAST_TOKENS / TRAY_TOKENS - 0.6) < 0.05

# ------------------------------------------------------------------------- chapter 1 (lines 1-22): every on-screen string
# 1A (lines 1-4): the hook, at true scale (frame 0)
HOOK_Q = ("HOW DID ONE SMALL CAR", "PUT INDIA ON WHEELS?")          # line 4 speaks it (the accepted hook exception)
A_L_HEAD = "AROUND 1983"
A_L_SUB = "ALL OF INDIA · TWO MAKERS"
A_L_FIG = "≈ " + grp(INDUSTRY_1983)                                 # ≈ 40,000
A_L_NOTE = ("A YEAR · THE WHOLE INDUSTRY", SRC_PR2008)
A_R_HEAD = "FY2025-26 · MARUTI SUZUKI ALONE"
A_R_FIG = grp(FY26["total_units"])                                  # 24,22,713
A_R_SUB = f"SOLD · = {TRAYS_FY26:.1f} TRAYS"                        # = 60.6 TRAYS
A_R_NOTE = SRC_FY26
A_DAYS_FIG = f"≈ {days_for_1983_industry:.0f} DAYS"                 # ≈ 6 DAYS
A_DAYS_SUB = f"OF FY2025-26 SALES · ≈ {grp(fy26_per_day)} A DAY"    # ≈ 6,638 A DAY
A_TIMES = f"≈ {fy26_vs_industry_1983:.1f}×"                         # ≈ 60.6×
assert A_L_FIG == "≈ 40,000" and A_R_FIG == "24,22,713" and A_R_SUB == "SOLD · = 60.6 TRAYS" and A_DAYS_FIG == "≈ 6 DAYS"
assert A_DAYS_SUB == "OF FY2025-26 SALES · ≈ 6,638 A DAY" and A_TIMES == "≈ 60.6×" and fy26_vs_industry_1983 > 60

# 1B (lines 5-6): the car, the first delivery, the price
B_HEAD = "THE CAR · MARUTI 800"
B_KEY = ("FIRST DELIVERY", day_s(FIRST_DELIVERY), "GURGAON PLANT")
B_PRICE = "≈ " + inr(PRICE_1983)                                     # ≈ ₹47,500
B_PRICE_SUB = "WHAT THE FIRST BUYER PAID (AUTOCAR)"
B_OTHER = "OTHER REPORTS: ₹48,000–50,000"
B_OTHER_NOTE = "CITY AND EX-SHOWROOM BASIS NOT DOCUMENTED"
assert sorted(PRICE_1983_OTHER_REPORTS) == [48_000, 50_000] and B_PRICE == "≈ ₹47,500"

# 1C (lines 7-9): three open questions, three cars under dust covers (stages 2-4 pull a NEW cover off to answer)
LOOPS = [("QUESTION A", f"{grp(BOOKINGS_FIRST_YEAR)} BOOKED", f"{grp(PLAN[1])} PLANNED · WHY?", "ANSWERED IN III"),
         ("QUESTION B", "STATE-OWNED, THEN", "SUZUKI-CONTROLLED: HOW?", "ANSWERED IN V"),
         ("QUESTION C", "WHY STOP MAKING IT,", "AS THE COMPANY GREW?", "ANSWERED IN VI")]
C_HEAD = "THREE OPEN QUESTIONS"
assert bookings_vs_plan == 6

# 1D (lines 10-12): two makers, a market that did not grow
D_HEAD = "1981 · TWO MAKERS"
D_MAKERS = ("HINDUSTAN MOTORS · AMBASSADOR", "PREMIER · PADMINI")
D_TRAY_HEAD = "THE WHOLE MARKET, IN A YEAR"
D_TRAY_FIG = f"{grp(INDUSTRY_1981_RANGE[0])}–{grp(INDUSTRY_1981_RANGE[1])}"   # 35,000–40,000
D_QUOTE = "“STAGNANT AT AROUND 35,000–40,000 CARS”"
D_QUOTE_SRC = SRC_BHAR22
D_PHOTO_NOTE = "A LATER PHOTO: GOA, OCTOBER 1994"
assert D_TRAY_FIG == "35,000–40,000"

# 1E (lines 13-15): the government company and its goal
E_HEAD = "1981 · MARUTI UDYOG"
E_SUB = "SET UP BY THE GOVERNMENT"
E_SRC = SRC_AR26
E_GOAL = "GOAL: " + grp(TARGET_CARS_A_YEAR) + " A YEAR"            # GOAL: 1,00,000 A YEAR
E_TIMES = f"= {TARGET_CARS_A_YEAR / INDUSTRY_1983:g} TRAYS"          # = 2.5 TRAYS
E_TIMES_SUB = "2½ × ALL SALES THEN"
E_MARKET = "THE MARKET: 1 TRAY"
assert TARGET_CARS_A_YEAR / INDUSTRY_1983 == 2.5 and E_GOAL == "GOAL: 1,00,000 A YEAR" and E_TIMES == "= 2.5 TRAYS"

# 1F (lines 16-22): the partner (the share rack is chapter V's stake ladder too)
F_HEAD = "THE PARTNER · SUZUKI OF JAPAN"
F_RACK = "FOREIGN PARTNER'S SHARE OF MARUTI"
F_WANT = f"GOVERNMENT'S AIM: {JV['govt_wanted_foreign_pct']:.0f}% FOREIGN"     # 40%
F_ASK = "SUZUKI'S OFFER: 25%"
F_START = f"{JV['suzuki_initial_pct']:.0f}%"                                    # 26%
F_START_SUB = "AT THE START"
F_OPTION = f"TO {JV['option_to_pct']:.0f}% WITHIN {JV['option_years']} YEARS"   # TO 40% WITHIN 5 YEARS
F_TALKS = "TALKS BEGAN · APRIL 1982"
F_WHO = ("BHARGAVA RECALLS", "MARUTI SINCE 1981 · CHAIRMAN TODAY")
F_TERMS = ("SUZUKI'S CONDITIONS", f"PROJECT CAP: ${JV['suzuki_cost_cap_usd'] / M:.0f} MILLION", "SUZUKI'S STAKE: 25%")
F_SIGNED = ("SIGNED", day_s(JV["signed"]))
F_SRC = SRC_BHAR23
F_NEXT = "NEXT: II · THE CAR"
assert F_START == "26%" and F_OPTION == "TO 40% WITHIN 5 YEARS" and F_TERMS[1] == "PROJECT CAP: $200 MILLION"
assert SUZUKI_STAKE[1982] == 26.0 and JV["suzuki_initial_pct"] == 26.0

# ------------------------------------------------------------------------- the voice's figures for chapters II-VI (asserted now)
# II · THE CAR (lines 23-33)
SURVEY_S = "MORE THAN 90%"                                             # "more than nine times in ten"
SURVEY_SUB = "OF THE TIME: 4 OR FEWER ON BOARD"
ENGINE_S = f"{ENGINE['cc']} cc · {ENGINE['cylinders']} CYLINDERS · {ENGINE['bhp']} BHP"
FIRSTS_S = ("FRONT-WHEEL DRIVE", "FRONT DISC BRAKES")
MONTHS_TO_FIRST = round((FIRST_DELIVERY - JV["signed"]).days / 30.44)            # 14
INCOME_YEARS_S = f"≈ {price_years_income_1983:.1f} YEARS"                        # ≈ 15.6 YEARS ("fifteen and a half")
INCOME_MONTH_S = f"₹{gni_pc_month_1983:.0f} A MONTH"                             # ₹253 A MONTH (average per person, 1983)
ALTO_YEARS_S = f"≈ {alto_years_income_2025:.1f} YEARS"                           # ≈ 1.6 YEARS ("a year and a half")
ALTO_S = lakh_s(ALTO_K10_2025["rs"], 2)                                          # ₹3.70 LAKH
PRICE_USD_S = f"≈ ${round(price_1983_usd, -2):,.0f}"                             # ≈ $4,700 (1983 dollars)
PRICE_2025_S = f"≈ {lakh_s(price_1983_in_2025_rs, 1)} IN 2025 RUPEES"            # ≈ ₹8.3 LAKH (World Bank CPI): screen only
assert MONTHS_TO_FIRST == 14 and INCOME_YEARS_S == "≈ 15.6 YEARS" and 15.25 < price_years_income_1983 < 15.75
assert ALTO_YEARS_S == "≈ 1.6 YEARS" and 1.45 < alto_years_income_2025 < 1.65 and ALTO_S == "₹3.70 LAKH"
assert ENGINE_S == "796 cc · 3 CYLINDERS · 39 BHP" and PRICE_USD_S == "≈ $4,700" and PRICE_2025_S == "≈ ₹8.3 LAKH IN 2025 RUPEES"

# III · THE QUEUE (lines 34-47)
BOOK_S = grp(BOOKINGS_FIRST_YEAR)                                                # 1,20,000
PLAN_S = (grp(PLAN[1]), grp(PLAN[2]))                                            # 20,000 / 40,000
BOOK_X = f"{bookings_vs_plan:.0f}×"                                              # 6×
BOOK_TOKENS, PLAN_TOKENS = BOOKINGS_FIRST_YEAR // TOKEN_CARS, PLAN[1] // TOKEN_CARS   # 120 shapes vs 20
CAPACITY_S = "CAPACITY NOT RAISED UNTIL " + CAPACITY_RAISED.replace("-", "–")    # 1992–93
PREMIUM_S = "“MORE THAN RS 1 LAKH” · AUTOCAR INDIA, 14 DEC 2013"                  # attributed (willing to pay)
YEAR_LAKH_S = "MORE THAN " + grp(TARGET_CARS_A_YEAR) + " A YEAR"                 # Bhargava: after about 5-6 years
EXPORT_S = (str(FIRST_EXPORT["year"]), str(FIRST_EXPORT["first_lot"]), FIRST_EXPORT["to"].upper())
M800_MILESTONES = [(k, v / LAKH) for k, v in M800_CUMULATIVE.items()]           # (label, lakh), screen only
assert BOOK_TOKENS == 120 and PLAN_TOKENS == 20 and BOOK_X == "6×" and CAPACITY_S.endswith("1992–93")

# IV · THE SUPPLIERS (lines 48-59)
VENDORS_2008_S = "≈ 225 VENDORS · DEC 2008"
SUPPLIERS_S = "450+ TIER-I SUPPLIERS · FY2025-26"
INPUTS_S = f"{LOCALISATION[-1][2]:.2f}%"                                         # 91.06%
INPUTS_PREV_S = f"{LOCALISATION[-2][2]:.2f}%"                                    # 94.36% (FY2024-25)
INPUTS_COINS = round(LOCALISATION[-1][2])                                        # 91 of 100 coins lit
ASSOC_S = [(n, d["incorporated"], f"{d['maruti_pct']:.2f}%") for n, d in SUPPLIER_ASSOCIATES.items()]
COMP_EXPORTS_S = f"MORE THAN ${COMPONENT_EXPORTS_USD / 1e9:.0f} BILLION A YEAR"  # Bhargava, Dec 2023 (whole industry)
SHARE_98_S = "≈ 83%"                                                             # Ward's: about 1998, cars
assert INPUTS_S == "91.06%" and INPUTS_PREV_S == "94.36%" and INPUTS_COINS == 91 and COMP_EXPORTS_S.endswith("$20 BILLION A YEAR")

# V · CONTROL (lines 60-74)
STAKE_S = [(y, f"{v:g}%") for y, v in stake_steps]                               # 26% 40% 50% 54.2% 58.53%
SHARE_2000_S = "56.8%"
RIGHTS_S = crore_s(rights_2002_check)                                            # ₹400 CRORE rights issue
PREMIUM_CTRL_S = crore_s(RIGHTS_2002["control_premium_rs"])                      # ₹1,000 CRORE
IPO_S = ("JUNE 2003", "₹" + str(IPO_2003["price_rs"]), f"{IPO_2003['oversubscribed']:.2f}×", f"{IPO_2003['govt_pct_sold']}%",
         "₹" + f"{IPO_2003['govt_rs_crore']:,.2f}" + " CRORE")
EXIT_S = (day_s(GOVT_EXIT_2007["date"]), f"{GOVT_EXIT_2007['pct']}%", crore_s(GOVT_EXIT_2007["rs_crore"] * CRORE))
STAKE_NOW_S = (f"{SUZUKI_STAKE[2026]}%", "31 MAR 2026")
CONTROL_YEARS = 2002 - JV["signed"].year                                         # "over twenty years"
assert [s for _, s in STAKE_S] == ["26%", "40%", "50%", "54.2%", "58.53%"] and RIGHTS_S == "₹400 CRORE"
assert PREMIUM_CTRL_S == "₹1,000 CRORE" and IPO_S[2] == "10.68×" and round(IPO_2003["oversubscribed"]) == 11 and CONTROL_YEARS == 20
assert EXIT_S[1] == "10.27%" and EXIT_S[2] == "₹2,360 CRORE"

# VI · THE END OF THE CAR, AND THE LESSON (lines 75-96)
M800_TOTAL_S = f"{M800_TOTAL / LAKH:.1f} LAKH"                                   # 29.2 LAKH made ("some twenty-nine lakh")
M800_SPLIT_S = (f"{M800_SPLIT['domestic'] / LAKH:.1f} LAKH", f"{M800_SPLIT['exported'] / LAKH:.1f} LAKH")
M800_MONTHS = m800_life_in_fy26_years * 12                                       # 14.5 months ("less than fifteen months")
M800_TOKENS = round(M800_TOTAL / TOKEN_CARS)                                     # 2,920 shapes
FY26_SALES_S = lakh_crore_s(FY26["net_sales_rs"])                                # ₹1.74 LAKH CRORE
FY26_PROFIT_S = crore_s(FY26["net_profit_rs"])                                   # ₹14,445 CRORE
Q2_UNITS_S = grp(Q2FY27["total_units"])                                          # 6,96,654 (a record)
Q2_PROFIT_S = f"{q2_profit_change * 100:.1f}%"                                   # -26.9%
MCAP_S = "≈ " + lakh_crore_s(mcap_rs)                                            # ≈ ₹4.08 LAKH CRORE
EXPORTS_FY26_S = grp(FY26["exports"])
assert M800_TOTAL_S == "29.2 LAKH" and 14 < M800_MONTHS < 15 and M800_TOKENS == 2_920 and FY26_SALES_S == "₹1.74 LAKH CRORE"
assert FY26_PROFIT_S == "₹14,445 CRORE" and Q2_PROFIT_S == "-26.9%" and MCAP_S == "≈ ₹4.08 LAKH CRORE" and Q2_UNITS_S == "6,96,654"
assert M800_TOTAL / LAKH > 29 and round(m800_years) == 30                        # "some twenty-nine lakh", "about thirty years"
LESSONS = ("SIZE IT TO THE NEED", "BORROW KNOW-HOW", "BUILD THE CHAIN AROUND YOU", "RUNNING COST COUNTS")   # drafts (stage 4)
LIMITS = ("A PROTECTED MARKET", "A GOVERNMENT OWNER", "REPORTED TAX HELP", "TIMING", "SURVIVORSHIP")      # drafts (stage 4)

# ------------------------------------------------------------------------- the J plates (chapter titles), U plates (payoffs), legend
CHAPTERS = {1: ("I", "A FROZEN MARKET", "1981–1982 · TWO MAKERS, ONE NEW PLAN"),
            2: ("II", "THE CAR", "1982–1983 · SIZED TO THE NEED"),
            3: ("III", "THE QUEUE", "1983–1992 · SIX TIMES THE PLAN"),
            4: ("IV", "THE SUPPLIERS", "FROM KITS TO A LOCAL CHAIN"),
            5: ("V", "CONTROL", "1987–2007 · FROM 26% TO A MAJORITY"),
            6: ("VI", "THE END OF THE CAR", "2010–2026 · AND THE LESSON")}
PAYOFF = {1: ("STOP I · A FROZEN MARKET", "≈ 40,000 CARS A YEAR, TWO MAKERS", "A NEW COMPANY, A PARTNER"),
          2: ("STOP II · THE CAR", "SMALL, LIGHT, ≈ ₹47,500", "BUILT FOR FOUR OR FEWER"),
          3: ("STOP III · THE QUEUE", "1,20,000 BOOKED · 20,000 PLANNED", "SIX TIMES THE PLAN"),
          4: ("STOP IV · THE SUPPLIERS", "91 OF EVERY ₹100 OF INPUTS: BOUGHT IN INDIA", "FY2025-26"),
          5: ("STOP V · CONTROL", "26% · 40% · 50% · 54.2% · 58.53%", "THE GOVERNMENT LEFT IN 2007"),
          6: ("STOP VI · THE LESSON", "THE NEED · A PARTNER · LOCAL SUPPLIERS", "AND HONEST LIMITS")}
LEGEND = ("MARUTI 800 HISTORY", UNIT_S, NOT_ADVICE + " · " + NOT_AFFILIATED)
assert all(len(v[0]) <= 4 for v in CHAPTERS.values()) and set(CHAPTERS) == set(PAYOFF) == set(range(1, 7))


# >>> STAGE-2 BLOCK BEGIN (insert_block38_s2.py)
# =====================================================================================================================
# ============================== THE STAGE-2 BLOCK (31 Dec 2026): chapters II-III (lines 23-47) ========================
# =====================================================================================================================
# Every on-screen string of chapters II and III that is not in the FILM BLOCK, computed from the MODEL BLOCK and the
# FILM BLOCK above and asserted. Quotes are checked word for word against the research file's docstring (__doc__, with its
# line breaks folded); every source label's date too. Nothing here changes a figure the voice says.
_DOC = " ".join(__doc__.split())


def _in_doc(*phrases):
    return all(" ".join(p.split()) in _DOC for p in phrases)


# ------------------------------------------------------------------------- dated source labels (stage 2)
SRC_ACI09 = "AUTOCAR INDIA · 16 DEC 2009"                 # [ACI-2009]: 796cc, 39bhp
SRC_ACI13 = "AUTOCAR INDIA · 14 DEC 2013"                 # [ACI-30Y-2013]: "willing to pay more than Rs 1 lakh"
SRC_ACIGST = "AUTOCAR INDIA · 22 SEP 2025"                # [ACI-GST-2025]: the Alto K10 dealer price list
SRC_WARDS = "WARD'S · 2001"                          # [WARDS-2001]: "decades-old duopoly" (May 2001 per the listing)
assert _in_doc("Autocar India, 16 Dec 2009", "Autocar India, 14 Dec 2013", "Autocar India, 22 Sep 2025", "May 2001")
assert _in_doc("Autocar Professional, 15 Aug 2022", "Autocar Professional, 15 Dec 2023", "Autocar Professional, 14 Aug",
               "via The Hans India, 14 Dec 2023", "16 Nov 2026")
assert SRC_ACP800 == "AUTOCAR PROFESSIONAL · 15 AUG 2022" and SRC_PTI23 == "PTI · 14 DEC 2023" and SRC_FIVA.endswith("16 NOV 2026")

# ------------------------------------------------------------------------- II · THE CAR (lines 23-33)
# 2A the survey: four seats (four or fewer on board); the car sized to the need (an illustration: no sizes)
S2_SURVEY_HEAD = "THE MARKET SURVEY"
S2_SEATS = 4
S2_SURVEY_ON = "4 OR FEWER ON BOARD"
S2_SURVEY_TIME = "OF THE TIME"
S2_SIZED = "SIZED TO THE NEED"
S2_SIZED_SUB = ("SMALL · LIGHT", "LOWER RUNNING COST")
S2_SIZED_NOTE = "ILLUSTRATION · A LARGER CAR, DASHED"
assert SURVEY_SHARE_4_OR_FEWER == 0.90 and SURVEY_S == "MORE THAN 90%" and S2_SEATS == 4
assert _in_doc("more than 90 percent of the time, a car had four or less people in it")
# 2B the engine and the firsts
S2_ENGINE_HEAD = "SUZUKI'S ENGINE"
S2_CC = f"{ENGINE['cc']} CC"                                                     # 796 CC
S2_CYL = f"{ENGINE['cylinders']} CYLINDERS"                                      # 3 CYLINDERS
S2_BHP = f"≈ {ENGINE['bhp']} BHP"                                                # ≈ 39 BHP ("about thirty-nine")
S2_CRATE = (f"{ENGINE['cc']} CC", f"{ENGINE['cylinders']} CYL", f"{ENGINE['bhp']} BHP")   # stencilled on the crate
S2_DRIVE = ("DRIVE", "TO THE FRONT WHEELS")                                      # front-wheel drive [ACP-800-2022]
S2_BRAKES = ("BRAKES", "DISCS AT THE FRONT")                                     # front disc brakes [ACP-800-2022]
S2_FIRSTS_SRC = ("ON AUTOCAR PROFESSIONAL'S LIST OF FIRSTS", SRC_ACP800)
assert S2_CC == "796 CC" and S2_CYL == "3 CYLINDERS" and S2_BHP == "≈ 39 BHP" and ENGINE_S == "796 cc · 3 CYLINDERS · 39 BHP"
assert FIRSTS[:2] == ["front-wheel drive", "front disc brakes"] and _in_doc("796cc, three-cylinder", "develops 39bhp")
# 2C fourteen months, Gurgaon, the first buyer, the restored car
_m0 = (JV["signed"].year, JV["signed"].month)
_m1 = (FIRST_DELIVERY.year, FIRST_DELIVERY.month)
S2_MONTHS = []                                                                   # the date strip: OCT 1982 ... DEC 1983
_y, _m = _m0
while (_y, _m) <= _m1:
    S2_MONTHS.append((date(_y, _m, 1).strftime("%b").upper(), _y))
    _y, _m = (_y + 1, 1) if _m == 12 else (_y, _m + 1)
S2_MONTHS_S = f"≈ {MONTHS_TO_FIRST} MONTHS"                                      # ≈ 14 MONTHS
S2_STRIP_HEAD = "FROM AGREEMENT TO FIRST CAR"
S2_STRIP_A = ("SIGNED", day_s(JV["signed"]))                                     # SAT 2 OCT 1982
S2_STRIP_B = ("FIRST CAR", day_s(FIRST_DELIVERY))                                # WED 14 DEC 1983
S2_SPAN = (f"{JV['signed'].day} {JV['signed'].strftime('%b').upper()} {JV['signed'].year} – "
           f"{FIRST_DELIVERY.day} {FIRST_DELIVERY.strftime('%b').upper()} {FIRST_DELIVERY.year} · {COMPUTED}")
S2_PLANT = ("GURGAON", "HARYANA · TODAY: GURUGRAM")
S2_BUYER = ("THE FIRST BUYER", FIRST_BUYER["name"].upper(), "INDIAN AIRLINES STAFF", "LUCKY-DRAW WINNER",
            "PAID " + B_PRICE)                                                   # name, job, lucky draw, price: nothing more
S2_TODAY = ("FIRST CAR, TODAY", "RESTORED", "DISPLAYED AT THE COMPANY'S HEADQUARTERS", SRC_PTI23)
assert S2_SPAN == "2 OCT 1982 – 14 DEC 1983 · COMPUTED"
assert len(S2_MONTHS) == 15 and S2_MONTHS[0] == ("OCT", 1982) and S2_MONTHS[-1] == ("DEC", 1983)
assert len(S2_MONTHS) - 1 == MONTHS_TO_FIRST and S2_MONTHS_S == "≈ 14 MONTHS"   # 14 month-steps; 14.4 months (COMPUTED)
assert 14.0 < (FIRST_DELIVERY - JV["signed"]).days / 30.44 < 14.5
assert FIRST_PLANT.startswith("Gurgaon (now Gurugram)") and FIRST_BUYER["job"] == "Indian Airlines employee"
assert FIRST_BUYER["how"] == "won the chance in a lucky draw" and FIRST_BUYER["paid"] == PRICE_1983 == 47_500
assert FIRST_BUYER["car_today"].startswith("restored, on display") and S2_BUYER[4] == "PAID ≈ ₹47,500"
# 2D / 2E the price in years of average income per person (World Bank GNI per person, current rupees; COMPUTED)
S2_INCOME_HEAD = "THE PRICE IN YEARS OF INCOME"
S2_CAL_UNIT = "1 CALENDAR = 1 YEAR'S AVERAGE INCOME PER PERSON"
S2_GNI83_S = "₹" + grp(round(GNI_PC[1983], -1))                                 # ₹3,040 a year (1983)
S2_GNI25_S = "₹" + grp(GNI_PC[2025])                                             # ₹2,32,986 a year (2025)
S2_INCOME_SUM = f"{B_PRICE[2:]} ÷ {S2_GNI83_S} A YEAR"                           # ₹47,500 ÷ ₹3,040 A YEAR
S2_ALTO_SUM = f"{ALTO_S} ÷ {S2_GNI25_S} A YEAR"                                  # ₹3.70 LAKH ÷ ₹2,32,986 A YEAR
S2_READ = ("HOW TO READ IT", "EARLY BUYERS: BETTER-OFF", "AVERAGE PER PERSON, NOT A HOUSEHOLD")
S2_CAL_N = (price_years_income_1983, alto_years_income_2025)                     # 15.63 and 1.59 calendars
S2_YEAR83 = str(FIRST_DELIVERY.year)                                             # "1983" on the price tag
S2_ROW83 = f"{FIRST_DELIVERY.year} · {B_PRICE}"                                  # 1983 · ≈ ₹47,500
S2_ROW25 = f"{ALTO_K10_2025['date'].year} · ALTO K10"                            # 2025 · ALTO K10
S2_ALTO_SRC = SRC_ACIGST + " · DEALER PRICE LIST"
S2_ENGINE_SRC = ("CC, CYLINDERS: " + SRC_ACP800, "BHP: " + SRC_ACI09)
S2_ALTO_HEAD = "THE CHEAPEST MARUTI"
S2_ALTO_TAG = ("ALTO K10", "FROM " + ALTO_S, "EX-SHOWROOM", "22 SEP 2025")
S2_SAME_SCALE = "SAME SCALE · 1 CALENDAR = 1 YEAR OF INCOME PER PERSON"
S2_CARS_DIFFER = "DIFFERENT CARS, DIFFERENT TAXES"
assert S2_GNI83_S == "₹3,040" and S2_GNI25_S == "₹2,32,986" and S2_INCOME_SUM == "₹47,500 ÷ ₹3,040 A YEAR"
assert S2_ALTO_SUM == "₹3.70 LAKH ÷ ₹2,32,986 A YEAR" and SRC_ALTO == "ALTO K10 FROM ₹3.70 LAKH · EX-SHOWROOM · 22 SEP 2025"
assert round(S2_CAL_N[0], 1) == 15.6 and round(S2_CAL_N[1], 1) == 1.6 and INCOME_YEARS_S == "≈ 15.6 YEARS"
assert S2_ROW83 == "1983 · ≈ ₹47,500" and S2_ROW25 == "2025 · ALTO K10" and S2_YEAR83 == "1983" and GNI_PC[2025] and GNI_PC[1983]
assert ALTO_YEARS_S == "≈ 1.6 YEARS" and ALTO_K10_2025["date"] == date(2025, 9, 22)
# 2F the test: a car nobody had seen (a covered car), an empty queue lane
S2_TEST = ("THE TEST", "WOULD BUYERS BOOK", "AN UNSEEN CAR?")
S2_LANE = "BOOKINGS"
S2_NEXT = "NEXT: III · THE QUEUE"

# ------------------------------------------------------------------------- III · THE QUEUE (lines 34-47)
S3_WARN_Q = "You don't get customers to book cars they have never seen or are even in production"   # Suzuki, as Bhargava recalls
S3_WARN_HEAD = "SUZUKI'S WORDS, AS BHARGAVA RECALLS THEM"
S3_SHOCK_Q = "they were shocked!"                                                # Bhargava recalls (Suzuki)
S3_TOSHI_Q = "At that time, Suzuki had no idea how big the Indian market would become."
S3_TOSHI_HEAD = "TOSHIHIRO SUZUKI · PRESIDENT"
S3_TOSHI_SRC = "MARUTI SUZUKI RELEASE · " + SRC_FIVA[-11:]                         # · 16 NOV 2026
S3_WARN_HEAD2 = "SUZUKI, AS BHARGAVA RECALLS"
S3_QSRC23 = SRC_BHAR23[11:]                                                       # AUTOCAR PROFESSIONAL · 15 DEC 2023
S3_ACP_HEAD = "IN AUTOCAR PROFESSIONAL'S WORDS"
S3_FOREX_Q = "we couldn't raise the capacity at Maruti till 1992-93 because it needed foreign exchange."
S3_PREMIUM_Q = "customers were willing to pay more than Rs 1 lakh"              # Autocar India staff, 14 Dec 2013
S3_ACP_Q = ("reliability and frugality", "low cost of maintenance")              # Autocar Professional, 15 Aug 2022
S3_WARDS_Q = "decades-old duopoly"                                               # Ward's, 2001
assert _in_doc(S3_WARN_Q, S3_SHOCK_Q, S3_TOSHI_Q, S3_FOREX_Q, S3_PREMIUM_Q, *S3_ACP_Q, S3_WARDS_Q)
assert S3_TOSHI_SRC == "MARUTI SUZUKI RELEASE · 16 NOV 2026" and S3_QSRC23 == "AUTOCAR PROFESSIONAL · 15 DEC 2023"
assert _in_doc("Toshihiro Suzuki (President, SMC)") and PREMIUM_REPORTS[0].startswith("customers were willing to pay more than Rs 1 lakh")
# 3A / 3B the bookings and the plan, in shapes and trays (one shape = 1,000 bookings / cars)
S3_BOOK_HEAD = "BOOKINGS, YEAR ONE"
S3_BOOK_UNIT = "ONE SHAPE = 1,000 BOOKINGS"
S3_BOOK_TRAYS = BOOKINGS_FIRST_YEAR / TRAY_CARS                                  # 3 trays of 40 shapes
S3_PLAN_TRAYS = (PLAN[1] / TRAY_CARS, PLAN[2] / TRAY_CARS)                       # 0.5 tray (20 shapes), 1 tray (40)
S3_PLAN_HEAD = "BOOKINGS AND THE PLAN"
S3_PLAN_LAB = "THE PLAN"
S3_UNIT = "ONE SHAPE = 1,000 · ONE TRAY = 40 SHAPES = 40,000"
S3_UNIT_TRAY = "ONE TRAY = " + grp(TRAY_CARS) + " CARS"
S3_UNIT_BC = "ONE SHAPE = 1,000 BOOKINGS OR CARS"                         # ONE TRAY = 40,000 CARS
S3_MARKET = f"{MUL_FOUNDED_YEAR} MARKET: 1 TRAY"                                  # 1E's market tray (the goal was set in 1981)
S3_PLAN_ROWS = (("YEAR ONE", PLAN_S[0]), ("YEAR TWO", PLAN_S[1]))
S3_BOOKED = BOOK_S + " BOOKED"
S3_X_NOTE = "BOOKINGS ÷ YEAR-ONE PLAN · COMPUTED"
S3_HALVES = int(BOOKINGS_FIRST_YEAR // PLAN[1])                                  # the 3 booked trays hold 6 year-one plans
assert S3_UNIT_BC == "ONE SHAPE = " + grp(TOKEN_CARS) + " BOOKINGS OR CARS" and S3_UNIT_TRAY == "ONE TRAY = 40,000 CARS" and S3_MARKET == "1981 MARKET: 1 TRAY"
assert S3_BOOK_TRAYS == 3 and S3_PLAN_TRAYS == (0.5, 1.0) and S3_HALVES == 6 == bookings_vs_plan and BOOK_X == "6×"
assert BOOK_TOKENS == 120 and PLAN_TOKENS == 20 and PLAN_S == ("20,000", "40,000") and S3_BOOKED == "1,20,000 BOOKED"
# 3C question A answered
S3_ANSWER = ("QUESTION A", "ANSWER: TWO MAKERS, FOR DECADES", "“DECADES-OLD DUOPOLY” · " + SRC_WARDS)
S3_TWO = ("TWO MAKERS", "FOR DECADES")
assert INCUMBENTS == ("Hindustan Motors (Ambassador)", "Premier Automobiles (Padmini)")
# 3D the first goal met (1E's 2.5 dashed trays fill)
S3_GOAL_TRAYS = TARGET_CARS_A_YEAR / TRAY_CARS                                   # 2.5
S3_GOAL_MET = YEAR_LAKH_S                                                        # MORE THAN 1,00,000 A YEAR
S3_GOAL_WHEN = "AFTER ABOUT 5–6 YEARS"                                           # Bhargava: "after about 5-6 years of inception"
S3_RUN_HEAD = "WHAT BUYERS GOT"
assert S3_GOAL_TRAYS == 2.5 and S3_GOAL_MET == "MORE THAN 1,00,000 A YEAR" and E_GOAL == "GOAL: 1,00,000 A YEAR"
assert _in_doc("Maruti reached all-India sales only after about 5-6 years of inception, when we were doing more than 1,00,000 cars a year.")
# 3E the waiting lists, the barrier, the premium (attributed)
S3_WAIT_HEAD = "THE WAITING LISTS"
S3_BARRIER = "FOREIGN EXCHANGE"
S3_QUEUE_NOTE = "ILLUSTRATION · NOT TO SCALE"
assert CAPACITY_S == "CAPACITY NOT RAISED UNTIL 1992–93" and CAPACITY_RAISED == "1992-93" and "1992-93" in S3_FOREX_Q
# 3F the first exports; the 800 count climbing (PTI's milestones)
S3_EXPORT = ("FIRST EXPORTS", str(FIRST_EXPORT["year"]), f"{FIRST_EXPORT['first_lot']} CARS", FIRST_EXPORT["to"].upper())
S3_MILE_HEAD = "MARUTI 800s MADE, IN ALL"
S3_MILES = [(k, M800_CUMULATIVE[k] / TRAY_CARS, f"{M800_CUMULATIVE[k] / LAKH:g} LAKH · BY {k}") for k in ("1986-87", "1992-93")]
S3_NEXT = "NEXT: IV · THE SUPPLIERS"
assert S3_EXPORT == ("FIRST EXPORTS", "1987", "500 CARS", "HUNGARY") and FIRST_EXPORT["first_lot"] / TOKEN_CARS == 0.5
assert [m[1] for m in S3_MILES] == [2.5, 12.5] and [m[2] for m in S3_MILES] == ["1 LAKH · BY 1986-87", "5 LAKH · BY 1992-93"]
assert M800_MILESTONES[0] == ("1986-87", 1.0) and M800_MILESTONES[1] == ("1992-93", 5.0)
# <<< STAGE-2 BLOCK END


# >>> STAGE-3 BLOCK BEGIN (insert_block38_s3.py)
# =====================================================================================================================
# ============================== THE STAGE-3 BLOCK (31 Dec 2026): chapters IV-V (lines 48-74) =========================
# =====================================================================================================================
# Every on-screen string of chapters IV and V that is not in the FILM BLOCK or the STAGE-2 BLOCK, computed from the MODEL
# BLOCK and the blocks above and asserted. Quotes and quoted phrases are checked word for word against the research file's
# docstring (_in_doc, defined in the STAGE-2 BLOCK); every source label's date too. No new research; nothing here changes a
# figure the voice says. CARE: Bhargava's 93 percent only as his words (2022) on a typed RECREATION card; the 1980s
# localisation percentages (SECOND) are left out; supplier stakes AS OF 31 MAR 2026; the $20 billion is the WHOLE component
# industry's; the market-share dots are passenger CARS per Ward's, never joined to later measures; no names or blame in the
# 1997 dispute; the government renounced the 2002 rights issue; the IPO without any return figure; "the government" only.

# ------------------------------------------------------------------------- dated source labels (stage 3)
SRC_WARDS01 = "WARD'S · MAY 2001"                          # [WARDS-2001] (May 2001 per the search listing)
SRC_SMC02 = "SUZUKI GLOBAL NEWS · 16 MAY 2002"             # [SMC-2002]
SRC_SMCHIST = "SUZUKI · CORPORATE HISTORY"                 # [SMC-HIST] (1997 arbitration, 1998 settled, 2002 majority, 2007 renamed)
SRC_ES0203 = "ECONOMIC SURVEY 2002-03"                     # [ES-2002-03] rights offer renunciation
SRC_ES0304 = "ECONOMIC SURVEY 2003-04"                     # [ES-2003-04] offer for sale, 27.5% of equity
SRC_BT06 = "BUSINESS TODAY · 30 NOV 2006"                  # [BT-2006] Rs 125, 10.68 times
SRC_UNI07 = "UNI · 10 MAY 2007"                            # [UNI-2007] two tranches, the last 10.27%, Rs 2,360 crore
SRC_WARDS07 = "WARD'S · MAY 2007"                          # [WARDS-2007] 32 financial institutions
assert _in_doc("May 2001", "16 May 2002", "Economic Survey 2002-03", "Economic Survey 2003-04", "Business Today, 30 Nov 2006",
               "via OneIndia, 10 May 2007", "\"Indian Government Exits Maruti\", May 2007", "Suzuki Motor Corporation, corporate History")
assert SRC_ACP07 == "AUTOCAR PROFESSIONAL · 4 SEP 2007" and _in_doc("Autocar Professional, 4 Sep 2007")
assert SRC_PR2008 == "MARUTI SUZUKI · PRESS RELEASE · 13 DEC 2008" and _in_doc("13 Dec 2008")

# ------------------------------------------------------------------------- IV · THE SUPPLIERS (lines 48-59)
# 4A kits from Japan assembled at Gurgaon (Autocar Professional, 2022); Bhargava's phased plan in his own words (2022)
S4_KITS_HEAD = "ASSEMBLED FROM KITS"
S4_KIT_ROWS = ("CKD KIT", "FROM: JAPAN", "TO: GURGAON")                          # crate stencils (plain type)
S4_KIT_NOTE = ("CKD = COMPLETELY KNOCKED-DOWN", "DEC 1983 ONWARD · " + SRC_ACP800)
S4_PHASED_Q = ("we adopted a phased manufacturing programme under which we had to reduce the level of global content in "
               "the car by about 93 percent within five years.")                # Bhargava, 14 Aug 2022: HIS words, not a measure
S4_PHASED_HEAD = "R. C. BHARGAVA"
S4_PHASED_SRC = SRC_BHAR22[11:]                                                  # AUTOCAR PROFESSIONAL · 14 AUG 2022
S4_PHASED_NOTE = "HIS WORDS · NOT A MEASURED SHARE"                 # quoted, never charted
S4_PLAN_YEARS = 5                                                                # "within five years" (his words)
S4_PLAN_SLATS = tuple(f"YEAR {k}" for k in range(1, S4_PLAN_YEARS + 1))
S4_PLAN_PERIOD = "PLAN PERIOD · " + LOCALISATION[1][0].replace("-", "–")        # PLAN PERIOD · 1983–88
assert EARLY_KITS.startswith("CKD kits from Japan assembled at Gurgaon") and LOCALISATION[0][0] == "Dec 1983"
assert _in_doc("completely-knocked-down kits from Japan, with local assembly at Gurgaon", S4_PHASED_Q,
               "While we started off as CKD assembly, " + S4_PHASED_Q)
assert LOCALISATION[1][2] == 93 and "quote, don't chart" in LOCALISATION[1][3]
assert all("SECOND" in row[3] for row in LOCALISATION[2:5])                      # the 1980s percentages: left out
# 4B the parts makers: set up and nurtured by Maruti (2008); three of them still part-owned (31 Mar 2026)
S4_MAKERS_HEAD = "THE PARTS MAKERS"
S4_NURTURE = ("IN MARUTI SUZUKI'S WORDS", "“SET UP AND NURTURED BY MARUTI SUZUKI”", SRC_PR2008)
S4_ASSOC = [(n.upper(), f"INCORPORATED {y}", s) for (n, y, s) in ASSOC_S]        # names in plain type, no logos
S4_STAKE_HEAD = ("MARUTI'S STAKE", "AS OF 31 MAR 2026")
S4_STAKE_NOTE = (S4_STAKE_HEAD[1], SRC_AR26[16:], "YEAR: FROM THE CIN")   # AS OF 31 MAR 2026 / ANNUAL REPORT 2025-26
S4_LANE_NOTE = ("ILLUSTRATION", "PARTS ON FEEDER LANES")
assert _in_doc("the auto component companies, set up and nurtured by Maruti Suzuki, became the foundation")
assert S4_ASSOC == [("BHARAT SEATS", "INCORPORATED 1986", "14.81%"), ("SKH METALS", "INCORPORATED 1986", "37.03%"),
                    ("JAY BHARAT MARUTI", "INCORPORATED 1987", "29.28%")]
assert _in_doc("As of 31st March 2026", "Bharat Seats 14.81%", "SKH Metals 37.03%", "Jay Bharat Maruti 29.28%")
# 4C the supplier base on one scale: about 225 vendors (Dec 2008) and 450+ Tier-I (direct) suppliers (FY2025-26)
S4_BASE_HEAD = "THE SUPPLIER BASE"
S4_V08 = (VENDORS_2008_S.split(" · ")[0].replace(" VENDORS", ""), "VENDORS · DEC 2008")       # ≈ 225 / VENDORS · DEC 2008
S4_V08_YEARS = f"{2008 - FIRST_DELIVERY.year} YEARS IN · " + SRC_PR2008                        # 25 YEARS IN
S4_LISTED = "MANY: LISTED COMPANIES"
S4_V26 = (SUPPLIERS_S.split(" ")[0], "TIER-I (DIRECT) SUPPLIERS", "FY2025-26 · " + SRC_AR26)   # 450+
S4_V26_YEAR = SUPPLIERS_S.split(" · ")[1]                                         # FY2025-26
S4_CARD08 = ("DEC 2008 · " + S4_V08_YEARS.split(" · ")[0], S4_LISTED, SRC_PR2008[:-14])     # ... · MARUTI SUZUKI · PRESS RELEASE
S4_V08_SRC = "MARUTI SUZUKI · " + SRC_PR2008[-11:]                                 # MARUTI SUZUKI · 13 DEC 2008 (by the 225)
S4_CARD26 = ("SOURCE · " + S4_V26_YEAR, SRC_AR26[16:])                             # ANNUAL REPORT 2025-26
S4_PEGS = (225, 450)                                                             # pegs on one board: 1 peg = 1 supplier
S4_PEG_UNIT = ("1 PEG = 1 SUPPLIER", "SAME SCALE ON BOTH BOARDS")
S4_PEG_NOTE = "COUNTS AS EACH SOURCE GIVES THEM"
assert VENDORS == {"Dec 2008": "around 225 vendors", "FY2025-26": "450+ Tier-I suppliers"}
assert S4_V08 == ("≈ 225", "VENDORS · DEC 2008") and S4_V26[0] == "450+" and S4_V08_YEARS.startswith("25 YEARS IN")
assert S4_CARD08 == ("DEC 2008 · 25 YEARS IN", "MANY: LISTED COMPANIES", "MARUTI SUZUKI · PRESS RELEASE")
assert S4_V08_SRC == "MARUTI SUZUKI · 13 DEC 2008"
assert S4_CARD26 == ("SOURCE · FY2025-26", "ANNUAL REPORT 2025-26") and S4_V26_YEAR == "FY2025-26"
assert S4_STAKE_NOTE[:2] == ("AS OF 31 MAR 2026", "ANNUAL REPORT 2025-26") and S4_PLAN_PERIOD == "PLAN PERIOD · 1983–88"
assert _in_doc("a strong base of around 225 vendors and many of them are listed on stock exchanges", "\"450+ Tier-I suppliers\"")
assert S4_PEGS[0] == int(VENDORS["Dec 2008"].split()[1]) and S4_PEGS[1] == int(VENDORS["FY2025-26"].split("+")[0])
# 4D 91 of every 100 coins lit (91.06%, FY2025-26; 94.36% in FY2024-25); the 2008 claim attributed to Maruti
S4_COIN_HEAD = "BOUGHT IN INDIA"
S4_COINS = (100, INPUTS_COINS)                                                   # 100 coins, 91 lit
S4_COIN_UNIT = "1 COIN = ₹1 OF EVERY ₹100 OF INPUTS"
S4_INPUTS_SUB = ("OF INPUTS BY VALUE, SOURCED", "DIRECTLY FROM WITHIN INDIA")
S4_INPUTS_SRC = "FY2025-26 · " + SRC_AR26[16:]                                  # FY2025-26 · ANNUAL REPORT 2025-26
S4_PREV = "FY2024-25: " + INPUTS_PREV_S                                          # FY2024-25: 94.36%
S4_EV = ("LOWER IN FY2025-26:", "“LARGELY ON ACCOUNT OF EVs”", SRC_AR26)
S4_FOUND = ("MARUTI SUZUKI, ON THE 1990s", "“…BECAME THE FOUNDATION FOR", "GLOBAL CAR COMPANIES AS WELL.”", SRC_PR2008[16:])
S4_FOUND_DIAG = ("INDIA'S PARTS MAKERS", "MARUTI", "OTHER CARMAKERS", "ILLUSTRATION · GENERIC SHAPES")
assert S4_COINS == (100, 91) and INPUTS_S == "91.06%" and S4_PREV == "FY2024-25: 94.36%"
assert _in_doc("Directly from within India\" 91.06% (FY26) and 94.36%", "(FY25), lower \"largely on account of EVs\"")
assert _in_doc("became the foundation for global car companies as well.", "foreign investment allowed into India")
# 4E component exports (the WHOLE industry, Bhargava, Dec 2023); service stations beyond the cities (2022)
S4_EXP_HEAD = "COMPONENT EXPORTS"
S4_EXP_FIG = f"OVER ${COMPONENT_EXPORTS_USD / 1e9:.0f} BILLION"                  # "more than USD20 billion" (re-worded: rule 5)
S4_EXP_PER = "EACH YEAR · IN COMPONENT EXPORTS"
S4_EXP_SUB = ("INDIA'S WHOLE COMPONENT INDUSTRY", "NOT MARUTI ALONE")
S4_EXP_SRC = SRC_BHAR23                                                          # BHARGAVA · AUTOCAR PROFESSIONAL · 15 DEC 2023
S4_BOX_ROWS = ("AUTO COMPONENTS", "EXPORT")                                      # stencils on the container
S4_SERVICE = ("SERVICE STATIONS", "BEYOND THE CITIES", "FOR 800 OWNERS", SRC_BHAR22[11:])   # the 2022 interview
S4_SERVICE_NOTE = "ILLUSTRATION · NOT A MAP"
S4_LEGEND = ("LARGE CITY", "SERVICE STATION")
assert COMP_EXPORTS_S == "MORE THAN $20 BILLION A YEAR" and COMPONENT_EXPORTS_USD == 20e9
assert S4_EXP_FIG == "OVER $20 BILLION" and COMP_EXPORTS_S[len("MORE THAN "):].startswith(S4_EXP_FIG[5:])
assert _in_doc("components today: \"They export more than USD20 billion worth of components at present.\"")
assert _in_doc("MASS service stations for 800 owners outside cities")
# 4F the market share then, a labelled dot (Ward's: passenger cars, about 1998); rivals; question B returns
S4_SHARE_HEAD = "MARKET SHARE · PASSENGER CARS"
S4_SHARE_DOT = (SHARE_98_S, "ABOUT 1998", "“THREE YEARS AGO”", SRC_WARDS01)    # Ward's, May 2001: "Three years ago ..."
S4_SHARE_NOTE = "ONE DOT = ONE SOURCE, ONE MEASURE"
S4_RIVALS = ("NEW RIVALS", "GENERIC SHAPES")
S4_NEXT = "NEXT: V · CONTROL"
assert MARKET_SHARE["about 1998, passenger cars ('three years ago' in a May 2001 article)"] == 83.0 and SHARE_98_S == "≈ 83%"
assert _in_doc("Three years ago, Maruti Udyog Ltd.", "owned 83% of the passenger car market")
assert "within five years" in S4_PHASED_Q and len(S4_PLAN_SLATS) == 5 and S4_FOUND[3] == "PRESS RELEASE · 13 DEC 2008"
assert S4_SERVICE[3] == "AUTOCAR PROFESSIONAL · 14 AUG 2022" and S4_INPUTS_SRC == "FY2025-26 · ANNUAL REPORT 2025-26"

# ------------------------------------------------------------------------- V · CONTROL (lines 60-74)
# the stake ladder on 1F's rack (same scale: 100% = 1,850 world px); every step lands with its own year
S5_STEPS = [(26.0, "1982"), (40.0, "1987"), (50.0, "1992"), (54.2, "MAY 2002"), (58.53, "31 MAR 2026")]
S5_FMT = {26.0: "26%", 40.0: "40%", 50.0: "50%", 54.2: "54.2%", 58.53: "58.53%"}
S5_MARK = {26.0: "1982", 40.0: "1987", 50.0: "1992", 54.2: "2002", 58.53: "2026"}
S5_RACK_HEAD = "SUZUKI'S STAKE"
S5_RACK_TITLE = "SUZUKI'S SHARE OF MARUTI · THE RACK FROM CHAPTER I"
S5_RACK_SRC = ("1982: " + SRC_BHAR23, "1987, 1992: " + SRC_ACP07)
S5_EQUAL = ("EQUAL PARTNERS", "“A 50/50 JOINT VENTURE”", SRC_WARDS01)
S5_GHOST = "AGREED 1982: " + F_OPTION                                            # AGREED 1982: TO 40% WITHIN 5 YEARS
assert [(v, S5_FMT[v]) for v, _ in S5_STEPS] == [(v, s) for (_, s), (v, _) in zip(STAKE_S, S5_STEPS)]
assert [v for v, _ in S5_STEPS] == [SUZUKI_STAKE[y] for y in (1982, 1987, 1992, 2002, 2026)]
assert [y for y, _ in STAKE_S] == [1982, 1987, 1992, 2002, 2026] and S5_STEPS[3][1] == "MAY 2002" and RIGHTS_2002["signed"].month == 5
assert S5_STEPS[4][1] == STAKE_NOW_S[1] == "31 MAR 2026" and STAKE_NOW_S[0] == "58.53%"
assert _in_doc("a 50/50 joint venture between Japan's Suzuki Motor Corp. and the Indian government", "By 1992, it was an equal partner.")
assert JV["option_to_pct"] == SUZUKI_STAKE[1987] and S5_GHOST == "AGREED 1982: TO 40% WITHIN 5 YEARS"
# 5B the 1997 dispute (no names, no blame) and the market-share dots (Ward's: passenger cars), Bhargava's words on the edge
S5_DISPUTE_HEAD = "A DISPUTE, THEN RIVALS"
S5_ENVELOPE = ("ARBITRATION", "SEP 1997", "OVER AN APPOINTMENT")
S5_SETTLED = ("SETTLED", "JUN 1998")
S5_DISPUTE_SRC = SRC_SMCHIST
S5_SHARE_DOTS = ((83.0, SHARE_98_S, "≈ 1998"), (56.8, SHARE_2000_S, "2000"))
S5_SHARE_NOTE = ("PASSENGER CARS · " + SRC_WARDS01, "DOTS, NOT A TREND LINE")
S5_EDGE_Q = ("Low cost of ownership, and convenience in terms of access to dealers, were some of the key differentiators.")
S5_EDGE_HEAD = "R. C. BHARGAVA"
S5_EDGE_SRC = SRC_BHAR22[11:]
assert "Sep 1997" in DISPUTE_1997_98 and "Jun 1998" in DISPUTE_1997_98 and "senior executive" in DISPUTE_1997_98
assert _in_doc("1997 Sep arbitration", "1998 Jun dispute settled", "Maruti's market share plummeted to 56.8%", S5_EDGE_Q)
assert MARKET_SHARE["2000, passenger cars"] == 56.8 and SHARE_2000_S == "56.8%"
# 5C May 2002: the rights issue the government renounced; Suzuki to 54.2% (a majority); the control premium
S5_MAJ_HEAD = "CONTROL"
S5_RIGHTS = ("RIGHTS ISSUE · MAY 2002", RIGHTS_S, "THE GOVERNMENT RENOUNCED ITS RIGHTS")
S5_RIGHTS_SRC = ("₹400 CRORE, PREMIUM: " + SRC_SMC02, "RENOUNCED: " + SRC_ES0203)
S5_542_SRC = (S5_FMT[54.2] + ": " + SRC_SMC02[:-14], SRC_SMC02[-11:])          # 54.2%: SUZUKI GLOBAL NEWS / 16 MAY 2002
S5_CONTROL = "MAJORITY: OVER 50%"
S5_PREMIUM = ("CONTROL PREMIUM", PREMIUM_CTRL_S, "PAID TO THE GOVERNMENT")
assert RIGHTS_S == "₹400 CRORE" and RIGHTS_2002["total_rs"] == 4e9 and abs(rights_2002_check - RIGHTS_2002["total_rs"]) < 0.01e9
assert PREMIUM_CTRL_S == "₹1,000 CRORE" and RIGHTS_2002["control_premium_rs"] == 1_000 * CRORE
assert _in_doc("Suzuki's stake in Maruti will increase from 50 percent to 54.2 percent.", "rights offer renunciation and Control premium",
               "to the government as a control premium", "2002 May \"Suzuki gains a majority stake\"")
# 5D June 2003: the public offer (a RECREATION certificate: real words only), oversubscribed; later two tranches
S5_IPO_HEAD = "THE PUBLIC OFFER"
S5_CERT = ("MARUTI UDYOG LIMITED", "OFFER FOR SALE", IPO_S[0], "FINAL OFFER PRICE", IPO_S[1] + " A SHARE")
S5_CERT_NOTE = (RECREATION + " · WORDS FROM THE SOURCES", IPO_S[3] + " OF THE EQUITY · " + SRC_ES0304, "PRICE, DEMAND: " + SRC_BT06)
S5_OVER = ("OVERSUBSCRIBED", IPO_S[2])                                           # 10.68×
S5_TRAY = ("THE GOVERNMENT'S SHARES", "NOT TO SCALE")
S5_TRANCHES = ("TWO TRANCHES", "BOUGHT BY FINANCIAL INSTITUTIONS · " + SRC_UNI07)
S5_PUBLIC = "THE PUBLIC"
S5_BUNDLES = (IPO_S[0][-4:], str(GOVT_EXIT_2007["date"].year - 1), "LAST")      # 2003, 2006, the last (its date lands on its word)
S5_TRAY_HEAD = S5_TRAY[0] + " · " + S5_TRAY[1]
assert IPO_S[:4] == ("JUNE 2003", "₹125", "10.68×", "27.5%") and IPO_2003["opened"] == "June 2003" and IPO_2003["price_rs"] == 125
assert _in_doc("Maruti Udyog Ltd, \"Offer for sale\", 27.5% of equity", "final offer price of Rs 125", "oversubscribed 10.68 times")
assert _in_doc("Later in two tranches, it sold the remaining 18.27 per cent shares to financial institutions.")
assert GOVT_2006["rs_crore"] == 1_580 and GOVT_EXIT_2007["date"].year == 2007                  # the two tranches: 2006, May 2007
# 5E 10 May 2007: the last 10.27% (₹2,360 crore, to financial institutions); the government exits; the new name
S5_EXIT_HEAD = "THE LAST SHARES"
S5_EXIT = (EXIT_S[0], EXIT_S[1], EXIT_S[2], f"TO {GOVT_EXIT_2007['buyers']} FINANCIAL INSTITUTIONS")
S5_EXIT_SRC = SRC_UNI07 + " · " + SRC_WARDS07
S5_OWNERS = ("THE JOINT-VENTURE PARTNERS", "SUZUKI", "THE GOVERNMENT", "GOVERNMENT EXITS")
S5_PLATE_OLD = ("MARUTI UDYOG", "LIMITED")
S5_PLATE_NEW = ("MARUTI SUZUKI", "INDIA LIMITED")                               # a two-line plate (the name; plain type)
S5_RENAMED = ("RENAMED · " + str(RENAMED[0]), SRC_SMCHIST, SRC_ACP07)
assert EXIT_S == ("THU 10 MAY 2007", "10.27%", "₹2,360 CRORE") and GOVT_EXIT_2007["buyers"] == 32
assert _in_doc("Government exits from Maruti, sells 10.27 per cent stake", "\"29,679,709 shares\" to \"32 financial")
assert RENAMED == (2007, "Maruti Suzuki India Limited") and " ".join(S5_PLATE_NEW).upper() == RENAMED[1].upper()
assert _in_doc("2007 renamed Maruti Suzuki", "rename the company Maruti Suzuki India")
# 5F 58.53% (31 Mar 2026); question B answered; about twenty years from the agreement to control
S5_NOW = (STAKE_NOW_S[0], STAKE_NOW_S[1], STAKE_NOW_S[1] + ": " + SRC_AR26)
S5_LADDER_HEAD = "THE STAKE LADDER · " + S5_STEPS[0][1] + "–" + S5_STEPS[-1][1][-4:]   # 1982–2026
S5_YEARS = f"≈ {CONTROL_YEARS} YEARS · OCT 1982 – MAY 2002 · {COMPUTED}"
S5_ANSWER = ("QUESTION B", "ANSWER: IN AGREED STEPS", " · ".join(S5_FMT[v] for v, _ in S5_STEPS[:4]))
S5_NEXT = "NEXT: VI · THE END OF THE CAR"
assert S5_YEARS == "≈ 20 YEARS · OCT 1982 – MAY 2002 · COMPUTED" and JV["signed"].month == 10
assert 19.5 < (RIGHTS_2002["signed"] - JV["signed"]).days / 365.25 < 20.0 and CONTROL_YEARS == 20
assert S5_ANSWER[2] == "26% · 40% · 50% · 54.2%" and _in_doc("As of 31st March 2026, SMC holds 58.53% of its equity stake.")
assert S5_BUNDLES == ("2003", "2006", "LAST") and S5_LADDER_HEAD == "THE STAKE LADDER · 1982–2026"
assert S5_RIGHTS[1] == "₹400 CRORE" and S5_PREMIUM[1] == "₹1,000 CRORE" and S5_EQUAL[2] == "WARD'S · MAY 2001"
assert S5_542_SRC == ("54.2%: SUZUKI GLOBAL NEWS", "16 MAY 2002")
# <<< STAGE-3 BLOCK END


# >>> STAGE-4 BLOCK BEGIN (insert_block38_s4.py)
# =====================================================================================================================
# ============================== THE STAGE-4 BLOCK (31 Dec 2026): chapter VI and the finale (lines 75-96) =============
# =====================================================================================================================
# Every on-screen string of chapter VI and the finale that is not in the blocks above, computed from the MODEL BLOCK and the
# blocks above and asserted. Quotes and quoted phrases are checked word for word against the research file's docstring
# (_in_doc, defined in the STAGE-2 BLOCK); every source label's date too. No new research; nothing here changes a figure the
# voice says. CARE: living people (C. V. Raman, Puneet Dhawan, Hormazd Sorabjee, R. C. Bhargava) by role and date with their
# own published words only; the market value ONCE, dated, computed, with the disclaimers in the world; the Q2 profit fall
# beside the record; Sorabjee's tax line attributed as his view; the later "people's car" without a name or numbers; the
# rule-5 re-wordings of stage 1's drafts (LESSONS[2], the limits, PAST_RESULTS in the world) are noted where they are made.

# ------------------------------------------------------------------------- dated source labels (stage 4)
SRC_ACI10 = "AUTOCAR INDIA · 13 FEB 2010"                  # [ACI-2010]: not upgraded for BS IV, 13 cities, aspirations, the Alto
SRC_JA14 = "JUST-AUTO (REPORTING PTI) · 10 FEB 2014"       # [PTI-JA-2014]: Raman's words; "considerable investment in re-engineering"
SRC_AFP14 = "TO AFP · DAWN · 9 FEB 2014"                   # [AFP-DAWN-2014]: Puneet Dhawan's words
SRC_DS14 = "DRIVESPARK · 18 FEB 2014"                      # [DRIVESPARK-2014]: 'Firebrick Red', a dealership in Shillong
SRC_SOR13 = "H. SORABJEE · AUTOCAR INDIA · 14 DEC 2013"    # [ACI-SORABJEE-2013]: the tax concessions (his view)
SRC_RES_Q2 = "RESULTS · 27 OCT 2026"                       # [MSIL-Q2FY27]
SRC_NSE = "PRICE: YAHOO FINANCE (NSE DATA) · SHARES: ANNUAL REPORT 2025-26"   # [YF-NSE] [MSIL-AR2026]
assert _in_doc("Autocar India, 13 Feb 2010", "\"India: Maruti Suzuki ends production of the Maruti 800\", 10 Feb 2014 (reports PTI)",
               "AFP, \"Maruti halts Indian car that drove road revolution\", Dawn, 9 Feb 2014", "updated 18 Feb 2014",
               "\"The car that put India on wheels\", Autocar India, 14 Dec 2013", "New Delhi, 27 Oct 2026",
               "Yahoo Finance chart API, MARUTI.NS (exchange \"NSE\")")
assert SRC_PTI23 == "PTI · 14 DEC 2023" and SRC_BHAR22 == "BHARGAVA · AUTOCAR PROFESSIONAL · 14 AUG 2022"

# ------------------------------------------------------------------------- VI · THE END OF THE CAR, AND THE LESSON (lines 75-94)
# 6A (75-76) 2010: rising aspirations and the Alto (Autocar India's words, typed: RECREATION); not upgraded for BS IV, 13 cities
S6A_HEAD = "2010 · LOSING POPULARITY"
S6A_Q = ("In recent years, the 800 has lost popularity due to rising buyer aspirations and its more sophisticated sibling, "
         "the Alto")                                                             # Autocar India staff, 13 Feb 2010 (exact)
S6A_Q_HEAD = "AUTOCAR INDIA STAFF"
S6A_CARS = ("MARUTI 800", "ALTO · ITS SIBLING")                                  # generic shapes (DRAWN_CAR)
S6A_BUYERS = "BUYERS"
S6A_TAG = ("THE 800", "NOT UPGRADED", "FOR BS IV NORMS")                       # rule 5: not "tighter emission rules" (line 76)
S6A_NORMS = "BS IV EMISSION NORMS · APRIL 2010 ONWARD"
S6A_CITIES = ("13 BIG CITIES", "800 SALES STOPPED THERE")
S6A_TILES = "ILLUSTRATION · 1 TILE = 1 CITY · NOT A MAP"
S6A_SRC = ("NOT UPGRADED: " + SRC_ACI10, "13 CITIES FROM APRIL 2010: " + SRC_PTI23)
S6A_CITY_N = 13
assert _in_doc(S6A_Q, "Maruti has decided not to upgrade its entry level 800 model to meet the upcoming BS IV norms which come "
               "into effect in 13 cities from April this year.", "sales stopped in 13 cities from April 2010", "800 to drive out of 13 major cities")
assert "April 2010" in M800_STOP_13_CITIES and "BS IV" in M800_STOP_13_CITIES and "not upgraded" in M800_STOP_13_CITIES

# 6B (77-79) the last 800 (18 Jan 2014, Firebrick Red, to a dealership in Shillong); Raman's words (RECREATION); the whole run
# on 1A's scale (2,920 shapes = 73 trays) beside one year of FY2025-26 sales (60.6 trays): less than 15 months, COMPUTED
S6B_HEAD = "THE WHOLE RUN · 1983–2014"
S6B_TAG = ("THE LAST 800", day_s(M800_LAST), "GURGAON PLANT", "‘FIREBRICK RED’", "TO SHILLONG", "PTI 2023 · DRIVESPARK 2014")
S6B_TAG_SRC = ("DATE: " + SRC_PTI23 + " · " + SRC_JA14, "COLOUR, SHILLONG: " + SRC_DS14)
S6B_RAMAN_HEAD = "C. V. RAMAN · EXECUTIVE DIRECTOR"
S6B_RAMAN_SRC = SRC_JA14[:9] + " (PTI) · " + SRC_JA14[-11:]                   # JUST-AUTO (PTI) · 10 FEB 2014
S6B_MADE = (M800_TOTAL_S, "MARUTI 800s MADE, IN ALL", f"IN ≈ {m800_years:.0f} YEARS · DEC 1983 – JAN 2014 · {COMPUTED}")
S6B_TRAYS = M800_TOKENS // TRAY_TOKENS                                          # 73 trays (2,920 shapes)
S6B_TRAYS_S = f"= {S6B_TRAYS} TRAYS"
S6B_SPLIT = (f"{M800_SPLIT_S[0]} SOLD IN INDIA", f"≈ {M800_SPLIT_S[1]} EXPORTED")   # 26.8 LAKH / ≈ 2.4 LAKH
S6B_YEAR = ("FY2025-26 · ONE YEAR'S SALES", A_R_FIG, f"= {TRAYS_FY26:.1f} TRAYS")
S6B_MONTHS = "= LESS THAN 15 MONTHS OF FY2025-26 SALES"
S6B_MONTHS_SUB = f"{M800_TOTAL_S} ÷ {A_R_FIG} A YEAR ≈ {M800_MONTHS:.1f} MONTHS · {COMPUTED}"
S6B_MONTHS_ROWS = ("= LESS THAN 15 MONTHS", f"OF FY2025-26 SALES · ≈ {M800_MONTHS:.1f} MONTHS · {COMPUTED}")   # two rows on screen
S6B_UNIT = UNIT_TOKEN + " · ONE TRAY = " + grp(TRAY_CARS) + " CARS"
S6B_SPAN = "DEC 1983 – JAN 2014"
S6B_SRCS = ("29.2, 26.8, 2.4 LAKH: " + SRC_PTI23, SRC_FY26)
assert S6B_RAMAN_SRC == "JUST-AUTO (PTI) · 10 FEB 2014" and S6B_TAG[5] == "PTI 2023 · DRIVESPARK 2014"
assert S6B_TAG[1] == "SAT 18 JAN 2014" and M800_LAST == date(2014, 1, 18) and M800_LAST_CAR.startswith("Firebrick Red")
assert _in_doc(RAMAN_Q, "C.V. Raman, executive director", "This 'Firebrick Red' 800 went to a dealership in Shillong.",
               "By then, the M800 clocked a cumulative production of 29.2 lakh units.",
               "The model sold a total of 26.8 lakh units in the domestic market and exported 2.4 lakh units")
assert S6B_TRAYS == 73 and S6B_TRAYS * TRAY_TOKENS == M800_TOKENS == 2_920 and S6B_SPLIT == ("26.8 LAKH SOLD IN INDIA", "≈ 2.4 LAKH EXPORTED")
assert S6B_MADE[2] == "IN ≈ 30 YEARS · DEC 1983 – JAN 2014 · COMPUTED" and S6B_YEAR[2] == "= 60.6 TRAYS"
assert S6B_MONTHS_ROWS[0] + " " + S6B_MONTHS_ROWS[1][:18] == S6B_MONTHS and S6B_UNIT == "ONE CAR SHAPE = 1,000 CARS · ONE TRAY = 40,000 CARS"
assert FIRST_DELIVERY.year == 1983 and FIRST_DELIVERY.month == 12 and M800_LAST.year == 2014 and M800_LAST.month == 1
assert M800_MONTHS < 15 and S6B_MONTHS_SUB == "29.2 LAKH ÷ 24,22,713 A YEAR ≈ 14.5 MONTHS · COMPUTED"

# 6C (80-81) why stop: Dhawan's words to AFP (2014) and just-auto's words (2014) on typed cards; question C answered
S6C_HEAD = "WHY STOP MAKING IT?"                                                 # 1C's question C, in its own words
S6C_DHAWAN_Q = "But people wanted a more modern car and sales were slowing."
S6C_DHAWAN_HEAD = "PUNEET DHAWAN · DGM (2014)"
S6C_JA_Q = "without considerable investment in re-engineering"
S6C_JA_HEAD = "JUST-AUTO, ON THE ENGINE AND THE NORMS"
S6C_ANSWER = ("QUESTION C", "ANSWER: THE COMPANY OUTGREW IT", "BUYERS · NEW NORMS · COST")   # rule 5: not line 81's words
assert _in_doc("Puneet Dhawan (DGM)", S6C_DHAWAN_Q, "\"" + S6C_JA_Q + "\" (just-auto's words)",
               "the engine could not meet tighter emission standards")
assert LOOPS[2][1].startswith("WHY STOP MAKING IT") and LOOPS[2][0] == S6C_ANSWER[0]

# 6D (82-84) Maruti Suzuki, dated: FY2025-26 (60.6 trays again), net sales, profit; the quarter to Sep 2026: a record, and the
# profit fall with the company's own reason
S6D_HEAD = "MARUTI SUZUKI NOW · DATED"
S6D_FY = ("FY2025-26 · APR 2025 – MAR 2026", A_R_FIG, f"CARS SOLD · = {TRAYS_FY26:.1f} TRAYS", SRC_FY26)
S6D_SALES = ("FY2025-26 · NET SALES", "≈ " + FY26_SALES_S)
S6D_PROFIT = ("FY2025-26 · NET PROFIT", "≈ " + FY26_PROFIT_S)
Q2_TRAYS = Q2FY27["total_units"] / TRAY_CARS                                     # 17.4 trays
S6D_Q2 = (Q2_LABEL, Q2_UNITS_S, "A RECORD", f"CARS SOLD · = {Q2_TRAYS:.1f} TRAYS", SRC_RES_Q2)
S6D_BARS = ("NET PROFIT · JUL–SEP QUARTER", "2025", "2026", "BAR LENGTH = NET PROFIT · ONE SCALE")
S6D_BAR_RATIO = Q2FY27["net_profit_rs"] / Q2FY27["net_profit_prev_rs"]          # 0.731
S6D_FALL = Q2_PROFIT_S.replace("-", "−")                                          # −26.9%
S6D_WHY = ("THE COMPANY'S REASON:", "“OWING TO MARK-TO-MARKET LOSSES ON INVESTED SURPLUS”")
S6D_WHY_ROWS = (S6D_WHY[0] + " " + S6D_WHY[1].split(" LOSSES ")[0], "LOSSES " + S6D_WHY[1].split(" LOSSES ")[1])   # two rows
S6D_BARS_TITLE = S6D_BARS[0] + " · ONE SCALE"
assert S6D_FY[1] == "24,22,713" and S6D_SALES[1] == "≈ ₹1.74 LAKH CRORE" and S6D_PROFIT[1] == "≈ ₹14,445 CRORE"
assert S6D_Q2[1] == "6,96,654" and round(Q2_TRAYS, 1) == 17.4 and S6D_Q2[3] == "CARS SOLD · = 17.4 TRAYS"
assert abs(S6D_BAR_RATIO - (1 + q2_profit_change)) < 1e-12 and round(1 - S6D_BAR_RATIO, 3) == 0.269 and S6D_FALL == "−26.9%"
assert _in_doc("highest-ever quarterly total sales volume of 696,654 units", "owing to mark-to-market losses on invested surplus")
assert S6D_WHY_ROWS == ("THE COMPANY'S REASON: “OWING TO MARK-TO-MARKET", "LOSSES ON INVESTED SURPLUS”")
assert Q2FY27["period"] == "Jul-Sep 2026" and Q2FY27["released"] == date(2026, 10, 27)

# 6E (85-86) the market value ONCE, dated and computed; the disclaimers painted in the world. PAST_RESULTS (the CARE wording)
# would type line 86 word for word: the world shows the same warning re-worded (the closing rows use it too)
S6E_HEAD = "ONE DAY'S MARKET VALUE"
S6E_FIG = MCAP_S                                                                  # ≈ ₹4.08 LAKH CRORE
S6E_DATED = SRC_MCAP                                                              # AS OF 29 DEC 2026 · COMPUTED FROM THE NSE CLOSE
S6E_CALC = (f"NSE CLOSE, {day_s(NSE_CLOSE['date'])}: {inr(NSE_CLOSE['rs'])} A SHARE",
            f"× {grp(SHARES_OUTSTANDING)} SHARES (31 MAR 2026)")
S6_PAST = "PAST RESULTS DON'T GUARANTEE FUTURE RETURNS"
S6E_WORLD = (NOT_ADVICE, S6_PAST)
assert S6E_CALC == ("NSE CLOSE, TUE 29 DEC 2026: ₹12,963 A SHARE", "× 31,44,02,574 SHARES (31 MAR 2026)")
assert mcap_rs == NSE_CLOSE["rs"] * SHARES_OUTSTANDING and S6E_FIG == "≈ ₹4.08 LAKH CRORE"
assert _in_doc("Close Tue 29 Dec 2026 = Rs 12,963.0", "Shares: 314,402,574 equity shares of Rs 5 (31 Mar 2026 and 2025)")

# 6F (87-94) four general lessons (stage 1's drafts; LESSONS[2] re-worded: it typed line 90's "chain around you"); Bhargava's line
# is spoken, not typed (his source only); the limits (re-worded: "a protected market" / "a government owner" / "reported tax
# help" would type line 93); Sorabjee's tax line attributed as his view; survivorship: a later "people's car", no name, no numbers
S6F_HEAD = "WHAT TO TAKE AWAY"
S6F_SUB = "GENERAL LESSONS · NOT ADVICE"
S6F_LESSONS = (LESSONS[0], LESSONS[1], "BUILD LOCAL SUPPLIERS", LESSONS[3])
S6F_LESSON_TITLE = tuple(f"LESSON {k} OF 4" for k in range(1, 5))
S6F_BHARGAVA = SRC_BHAR22
S6F_LIMITS_HEAD = "THE LIMITS"
S6F_LIMITS = ("PROTECTED MARKET", "GOVERNMENT OWNER", "TAX CONCESSIONS, REPORTED", "TIMING")
S6F_TAX_NOTE = ("“SEVERAL TAX CONCESSIONS WHICH FAVOURED MARUTI CARS”", SRC_SOR13 + " · HIS VIEW")
S6F_TAX_ROWS = ("“SEVERAL TAX CONCESSIONS", "WHICH FAVOURED MARUTI CARS”", "H. SORABJEE · HIS VIEW", "AUTOCAR INDIA · 14 DEC 2013")
S6F_SURV = ("SURVIVORSHIP", "ANOTHER “PEOPLE'S CAR”, LATER:", "BIG BOOKINGS, THEN IT FAILED")
assert _in_doc("Maruti succeeded in growing because it actually met the real needs of the market.",
               "several tax concessions which favoured Maruti cars", "also drew huge bookings and still failed")
assert " ".join(S6F_TAX_ROWS[:2]) == S6F_TAX_NOTE[0] and S6F_TAX_ROWS[3] == SRC_SOR13[14:]
assert LIMITS[:4] == ("A PROTECTED MARKET", "A GOVERNMENT OWNER", "REPORTED TAX HELP", "TIMING") and LIMITS[4] == "SURVIVORSHIP"
assert [s.split()[-1] for s in S6F_LIMITS[:2]] == ["MARKET", "OWNER"] and S6F_LESSONS[3] == "RUNNING COST COUNTS"

# ------------------------------------------------------------------------- the finale (lines 95-96) and the end screen
FIN_1983 = "1983 · ALL OF INDIA"                                                  # rule 5: not line 95's "the whole country"
FIN_DAYS = A_DAYS_FIG                                                             # ≈ 6 DAYS
END_ROWS = (NOT_ADVICE, S6_PAST)                                                  # the closing rows under the hall
assert FIN_DAYS == "≈ 6 DAYS" and A_L_SUB.startswith("ALL OF INDIA") and END_ROWS[0] == "FOR EDUCATION ONLY · NOT INVESTMENT ADVICE"
# <<< STAGE-4 BLOCK END


# ======================================================================== (later stages: add your blocks ABOVE this line)
if __name__ == "__main__":
    print("L038_maruti_800 facts: every assert passed.")
    print(f"hook: {A_L_FIG} (1983) vs {A_R_FIG} ({A_R_SUB}); {A_DAYS_FIG} {A_DAYS_SUB}; {UNIT_S}")
    print(f"1B {B_PRICE} / {B_OTHER}; 1E {E_GOAL} {E_TIMES}; 1F {F_START} {F_OPTION} {F_TERMS[1]} {F_SIGNED[1]}")
    print(f"II {INCOME_YEARS_S} vs {ALTO_YEARS_S}; III {BOOK_S} vs {PLAN_S} = {BOOK_X}; IV {INPUTS_S}; V {STAKE_S}")
    print(f"VI {M800_TOTAL_S} ({M800_MONTHS:.1f} months of FY26), {FY26_SALES_S}, {FY26_PROFIT_S}, Q2 {Q2_PROFIT_S}, {MCAP_S}")
    for n, c in CHAPTERS.items():
        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))
