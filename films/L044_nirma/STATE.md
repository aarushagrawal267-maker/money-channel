# L044_nirma: build state (read this first, then LAYOUT.md)

STATE: STAGE 1 DONE (1 Jan 2027 UTC). Stage 1 built the facts (MODEL BLOCK verbatim + FILM BLOCK, every assert passes), the
script (lint 0 warnings), the voice (Chatterbox; built, checked with small.en and medium.en; see "The voice"; FROZEN), meta.json,
photos.json (no photograph; R1-R3 in chapter I), the look and LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py) and chapter I
(with the hook) to the full standard, with self-review (probe sheet, strips, a 720p draft, checks). Chapters II-VI and the finale
are placeholders (the film builds and probes end to end). Nothing is uploaded, scheduled, committed or pushed.

Long cinematic film, 1920x1080, **7:32.6 (452.580 s)**, 94 lines, **1,332 spoken words** (`split()` of `spoken`), 6 takes (= the 6
chapters; lines 92-94, the finale, are inside take 6). **"Nirma Success Story: From a Bicycle to Soda Ash and Cement"** (58
characters; the research's TITLE_IDEA). Chosen because search is now 35% of the channel's views (docs/analytics/2026-12-30.md) and
"Nirma success story" is the searchable phrase first; the curiosity gap (why would a detergent maker end up with soda ash and
cement?) is paid by IV-V and the FY2025-26 payoff; true as stated (the bicycle is Business Today's telling, attributed in line 24;
soda ash from 1997, Porbandar 2005, California 2007; cement from 2014). It does not start with "Nirma vs Surf", does not say "took
on a giant", is not L040's "How Did X Start? A to B", and carries no ₹ price. `title_alternates` in meta.json keep the research's
four. Airs **Mon 15 Feb 2027, 23:30 IST** (= 2027-02-15T18:00:00Z). A NEW topic, pillar **case_study**, currency INR (lakh /
crore), India first. Facts ONLY from the verified research of 31 Dec 2026 (`pipeline/specs/L044_nirma_research.py`,
`..._sources.md`): no new research. Related films (no repeats): **163_nirma_vs_surf** (the Short, 14 Jan 2027, the door into this
film): its 3-coins-vs-13-coins drawing, its "took on a giant" line and its lesson line ("below every premium price is a huge
market") are NOT used; the 1969 price is restated ONCE (the hook), with BOTH source figures (₹3 / ₹3.50) and the real-terms twist;
**L040_amul**: no "Gujarat model", no co-operative pride, no zoom-out-to-pools hook; **L038_maruti_800**: its CARE habits copied (many
hands, roles and dates, dated "today" figures, labelled measures). Built in 4 stages: stage 1 (this) facts, script, voice, metadata,
photos, layout, scaffold and chapter I; stage 2 chapters II-III; stage 3 IV-V; stage 4 VI, the finale, continuity, sound, the full
render, thumbnail and pipeline files.

## CARE RULES (every stage, every frame; from the research file's CARE / LEFT_OUT sections and the brief; STRICT)

- **LEFT OUT ENTIRELY**: the family tragedy and the "named after his daughter" line: not a word, image or hint; the brand name's
  origin is not discussed. The jingle: only the title phrase "Washing powder Nirma", as a dated fact (first aired in the late 1970s,
  afaqs 15 Dec 2025; line 29 says it): no other lyric, no melody, no ad recreation, no actress.
- **NO LOGO, PACK OR MASCOT AS ARTWORK**: the Nirma packet and its girl, the Surf / Wheel / HUL / Nuvoco logos and packs are never
  reproduced, redrawn or imitated. Drawn packs are `items.Pack` only: a plain clear plastic pouch, a plain white carton, a plain
  white pouch, a plain kraft bag, each with a typed manila tag (Jaldi Bold) and nothing else: no yellow-blue-white livery, no frocked
  girl, no swirl, no wheel or chakra device. Brand names appear only as plain typed words in labels (e.g. a tag reading WHEEL in
  III, never a pack design). The film's one accent is rose: keep any pack white / kraft / clear.
- **NO HERO WORSHIP**: many hands (the workers who mixed and packed by hand, shopkeepers, the plant builders (line 54 "its engineers"),
  the ad agency (line 29), the US workforce, Hindustan Lever's own Wheel teams (line 41 "Lever's teams")), timing and rules. Never "one
  man beat a giant", "rags to riches", "legend", "visionary", "Dr.", "self-made billionaire". Living people: roles and their own
  published words only; Karsanbhai Patel's 1997 Outlook quote ("I had backward integration in mind from day one.") is the ONLY quote of
  his (line 51); never drawn as a likeness; his age is never stated. His sons only by role if at all.
- **THE PRICE IS "BY SOURCE"**: ₹3 (Nirma's own site; Outlook 2017) and ₹3.50 (Outlook 1997; Business Today): both on screen with
  their sources (1A). ₹13 is "the cheapest brand" (Nirma's site; Outlook 1997); Surf is named as the leader (line 14) without its own
  price. The voice states the 1969 price ONCE (lines 1-3); line 91 says only "the price of that first kilo".
- **PROCESS WORDING** (II, lines 30-32, side by side): "in 1978, India's standard added a separate grade for dry-mixed powder" (BIS)
  and "in 1981, the Gujarat High Court accepted that powder made without powered machinery was exempt from excise duty" (the case of
  Nirma Chemical Works and others, 1981 E.L.T. 617, cited by the Supreme Court on 17 Sep 1991). Never "Nirma invented / used dry
  mixing" as fact. The excise case is a court-upheld exemption, never evasion; no duty-saved figure. The "workers mixed soda ash by
  hand" detail is SECOND: never.
- **WHEEL'S YEAR**: "in the 1980s" (HUL's own words; line 38). Never a specific year.
- **CAUSATION IS ATTRIBUTED**: every "cheaper because ..." line cites its source (Nirma's words, line 26; Prahalad & Hart, line 27;
  Outlook's pouches, line 28; the court case, line 31). No invented cost breakdown (III's "cost structure" blocks are labelled, not
  measured).
- **HONEST LIMITS** (VI, lines 76-86), factual tone, no "fall" or "scandal": the giant copied the model and caught up (38% each, c.
  2001); the 2026 report on unorganised competitors; the US write-down ₹533 crore (FY2025-26), SVM's FY26 turnover ₹2,371 crore and loss
  ₹211 crore, the ₹346 crore provision (Jul-Sep 2026), causes in the company's words; IISc (Mar 2017) on phosphates, general, NOT about
  Nirma's formula; the demerger approved 15 Apr 2026 and withdrawn 25 Aug 2026 ("change in business priorities"). Mahuva is NOT used.
- **NO POLITICS**: "the government" with dates; no office, party, campaign or minister; no state incentives.
- **NO INVESTMENT ANGLE**: no share prices, IPO or delisting prices, market cap, promoter percentages, "if you had invested", ratings,
  dividends, net worth. Listing (BSE 4 Apr 1994, line 49) and delisting (28 Mar 2012, line 63), Nuvoco's listing (23 Aug 2021, line 67)
  are DATES only. Alivus's 74.87% is an ownership stake (screen only, optional), not share talk.
- **"FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"**: fixed in the frame (top right, `ctx.disclaimer`, `F.EDUCATION`) from L(14) to the
  finale's start (`ctx.t_final`); keep station content out of the top 7 %; it is OFF for the end screen (stage 4: closing rows in the
  world, left of 54 %), and in the description.
- **COMPUTED labels** on every real-terms price (1B), share of price (1A: 23-27%) or revenue (V), ratio (≈ 2×, ≈ ¼) and conversion
  (₹9,400 crore at the 2016 average rate).
- **THE DATE RULE (strict): every "today" figure carries its date and source ON SCREEN** (facts.py): `F.SRC_AR26` ("NIRMA LTD ·
  FY2025-26 · ANNUAL REPORT, 28 MAY 2026"), `F.SRC_H1` ("APR-SEP 2026 · RESULTS OF 5 NOV 2026"), and `F.CONSO` ("CONSOLIDATED · THE
  GROUP, INCL. US AND PHARMA") or `F.STANDALONE` ("STANDALONE · THE INDIA COMPANY") EVERY time; `F.SRC_NUVOCO` ("NUVOCO · FY2025-26
  (REPORTED 12 OCT 2026)"); `F.SRC_HUL` ("HUL · FY2025-26 · 30 APR 2026"); `F.SRC_WHEEL` ("WHEEL 1 KG MRP · AS REPORTED 10 NOV 2026");
  `F.SRC_WEB` ("NIRMA.CO.IN · READ 31 DEC 2026": the website's undated capacities, "over INR 7100 Cr", "8000+ employees": "the company
  says"); `F.SRC_CPI` ("COMPUTED · WORLD BANK CPI FOR INDIA, 1969 → 2025"); `F.SRC_FX` ("COMPUTED · 2016 AVERAGE RATE").
  **TIME_SENSITIVE (the voice is frozen and dates itself)**: Nirma's Oct-Dec 2026 results may come out about 11 Feb 2027, days before
  airing: the voice dates every results figure ("in the year to March 2026", "annual report of 28 May 2026", "In July to September
  2026", "as of the November 2026 results"); the demerger "In April 2026 ... proposed ... In August 2026, it withdrew it"; Nuvoco "27
  million tonnes a year of cement capacity in the year to March 2026"; the ₹93 kilo "reported ... in November 2026" (lines 7, 92). The
  voice never says today / now / currently / this year / latest about a figure, price, capacity or rule (make_script44.py checks).
- **PHOTOS**: no identifiable private person as the subject, no Nirma / Surf / Wheel / HUL / Nuvoco packs or logos as the subject, no
  ads, no portraits of living people; the Dhobi Ghat photo (if ever used) is labelled "MUMBAI, 1965", never Ahmedabad.

## Honesty rules (screen)

- **Facts land at once** (the `Land` rule): ch01's `land()` (no roll; `q_from=` shows "?" for each digit until the word; 1A shows
  "₹?" beside both troughs from frame 0), labels with a figure hidden until their word (`txt(..., t_in=word time)`), `TinPlate(qmark=
  True)` shows "?" for digits until lit; `Inlay(ghost=True)` only for labels WITHOUT figures. Figures never roll; pictures move
  (troughs fill and pour, pouches tip, quarters tick in, a tower draws itself, a paddle turns).
- **A chart never invents values between known points.** Market share is THREE dated cards at most (different measures; never a
  line); capacities are separate panels (different units; never one axis); revenue series only where the research gives each year
  (NIRMA_LTD_SALES_RS_CRORE: FY18-FY20, FY25, FY26 only: a labelled gap between FY20 and FY25).
- **Rule 5 (show a phrase one way)**: no on-screen string repeats 3+ consecutive spoken words of the line being spoken (`rule444.py`
  reads spoken words, digits dropped; `make_beats.py` checks typed phrases of 3+ words, digits kept, as substrings of `text`). Quotes
  on RECREATION cards (`RecCard.quote`) are the accepted exception. Planned short labels in I: "CHEAPEST BRAND · 1969" (voice "the
  cheapest brand"); "CHEAP — AND STILL IN BUSINESS?" (voice "stay in business"); "≈ ¼ · 23–27%" (voice "a quarter of the price");
  "THE SAME KILOS · AT 2025 PRICES" (text "in 2025 rupees"); "≈ 2× · REAL TERMS" (voice "in real terms"); "NOT THE SAME PRODUCT OR
  PACK" (voice "different products and"); the loop plates "PRICE OR COST?", "THE GIANT'S REPLY?", "SODA ASH IN CALIFORNIA?",
  "CHEAP: DID IT LAST?"; "SURF LAUNCHED" (voice "launched Surf in"); "PREMIUM BRANDS ONLY" (voice "only a premium segment"); "SOAP
  PRICES · CONTROLLED INFORMALLY" (voice "informal price control on soap"). Watch in later lines: "door to door" (1), "the way to
  work" (24), "money-back guarantee" (25), "indigenous process, packaging and low-profiled marketing" (26: a quote card), "a
  separate grade" (30), "without powered machinery" / "exempt from excise duty" (31), "a legal exemption" (32), "many hands" (33),
  "the long-time market leader" (35: card), "in typical multinational fashion" (36: card), "rivers and public water" (39), "the cost
  structure" (41), "rebuilt its costs" (42), "thirty-eight percent each" (44: type "38% EACH"), "two dated snapshots" (45), "backward
  integration" (51-52: card / type "OWNING THE INPUTS"), "salt and limestone" (56: type "SALT + LIMESTONE → SODA ASH"), "including its
  competitors" (58: card), "a thirty-mile railway" (62: type "30-MILE RAILWAY"), "the enterprise value" (66: type "EV"), "the whole
  group's revenue" (71: type CONSOLIDATED), "the ingredient had overtaken" (73-74), "unorganised players" (77: card), "a change in
  business priorities" (86: card), the four observations (88-91).
- **Chronology lint** (make_beats reads any 4-digit 1000-2099 number in `text` as a year; take 1 is exempt): after take 1 the years in
  `text` only move forward: II 1978 (30), 1981 (31) ("late 1970s" is not read as a year); III none (the 1997 / c.2001 shares are dated
  ON SCREEN; voice "by the late 1990s", "a few years later"); IV 1987, 1990 (48), 1994 (49), 1997 (50, 54), 2005 (57); V 2007 (61), 2012
  (63), 2014 (64), 2016 (65), 2021 (67), 2024 (68), 2026 (69-71); VI 2026 only (77, 79, 81, 83, 85). NIRMA PRIVATE LIMITED · 25 FEB
  1980 and IISc · MARCH 2017 are ON SCREEN only (the voice skips them for the lint). The voice is frozen anyway.
- Honesty labels in facts.py: `F.EDUCATION`, `F.COMPUTED`, `F.RECREATION`, `F.CONSO`, `F.STANDALONE`. Recreations go in photos.json
  `recreations` (R1-R3 in chapter I).

## The look (details in LAYOUT.md)

**THE SALT WORKS AT NOON.** A Gujarat salt works and soda-ash yard from straight above at hot noon: six long drained crystalliser
pans of white salt crust (the crust cracked into polygon plates; one pan row per chapter; rows go DOWN; odd rows run right, even rows
left), raked clay bunds; grey-green brine canals between the rows under the captions; at each row's end a plank footbridge over the
canal beside a diesel brine pump on a brick plinth (the turn crosses it); white salt heaps with short noon shadows, wooden rakes,
bamboo baskets, plain steel drums, a wheelbarrow, a tarpaulin-covered heap between the stations; heat shimmer drifting across
(`NoonLight`); white enamel tin boards (J: the chapter; the numeral turns rose) at each row's start and (U: the payoff, painted on)
at its end. **THE UNITS: 1 POUCH = 1 KILO** (1A, from frame 0) and **1 PAN = ₹100 CRORE OF SALES A YEAR** (`F.UNIT_PAN`, for V and
VI). Prices are teak troughs filled with white powder on ONE linear axis per chart. **ONE accent: BRINE ROSE** (196, 38, 96). Type:
Cambay Bold (fig / head), Jaldi (cond / condb / label / labelm / hand), Sahitya (serif: RECREATION cards), Biryani Black (display:
numerals, the painted question). A LIGHT look: dark ink on white salt; `film.fade_out = 0`; `Veil` (redraws the board), never
`Shade`. New for the channel (checked against `films/*/STATE.md` and `pipeline/briefs/looks_used.txt`: no salt pan, brine or
soda-ash world before; Short 163's sunny rooftop with cloth lines and coins is not echoed).

## Done (stage 1, 1 Jan 2027 UTC)

- `facts.py`: a header (the film, CARE short form), the research file's docstring VERBATIM (every source tag), then **lines
  272-814 of the research file copied VERBATIM between the ==== markers: THE MODEL BLOCK** (every constant: SURF_LAUNCH, IS4955,
  CHEAPEST_BRAND_RS_PER_KG, LAUNCH_PRICE_BY_SOURCE, FOUNDER, DOOR_TO_DOOR, JINGLE, MECHANISM_*, COURT_1981, QUOTES, WHEEL, MARKET_SHARE,
  PLANTS, CAPACITY, NIRMA_LTD_SALES_RS_CRORE, SVM, CEMENT, ALIVUS, DEMERGER_2026, FY26, H1_FY27, WEBSITE_TODAY, HUL_FY26, PEOPLE,
  CPI_INDIA, RS_PER_USD, POPULATION; every derived value (cpi_x, launch_low/high_2025, cheapest_2025, then_vs_wheel_*, lafarge_rs_crore,
  sd_share, soda_share, chem_share, soda_vs_sd, us_hits, hul_vs_nirma, cement_x ...), TRUE_SCALE, every assert, SHORT_163_USED,
  TITLE_IDEA / TITLE_ALTERNATES, TIME_SENSITIVE, LEFT_OUT, CARE, STORY, PHOTOS; checked equal line by line by
  `assemble_facts44.py`). Below it the stage-1 **FILM BLOCK** (all asserted): formatters `grp()` (Indian grouping), `rs()`, `cr()`,
  `pct()`, `dmy()`, `my()`; `_DOC`, `_SRC_TEXT`; `AIR_DATE`; the honesty labels (`EDUCATION`, `COMPUTED`, `RECREATION`, `CONSO`,
  `STANDALONE`); the dated labels (`SRC_AR26`, `SRC_H1`, `SRC_NUVOCO`, `SRC_HUL`, `SRC_WHEEL`, `SRC_WEB`, `SRC_CPI`, `SRC_FX`); THE UNITS
  (`UNIT`, `UNIT_SUB`, `UNIT_PAN`, `PAN_CR`); `CHAPTERS` (the J boards), `PAYOFF` (the U boards: drafts; a later stage overrides one with
  `PAYOFF_OVERRIDE.update({n: (...)})` in its own block), `LEGEND`, `LOOPS` (1C's plates); every on-screen string of chapter I (`A_*`,
  `B_*` incl. `B_PLATE`, `C_*`, `D_*` incl. the RECREATION line `D_REC`, `E_*` incl. `E_REC`, `F_*` incl. `F_REC` / `F_REC_SHOWN`); and an
  assert for every figure and rounding the VOICE says in all 94 lines (line numbers in the comments). `python3
  films/L044_nirma/facts.py` re-runs every assert. **md5 of facts.py after stage 1: 0b9488d335009fe872d51f2bd96fbdd3** (stage 2's protected base). Later
  stages add their blocks at the END of facts.py, above the "later stages" line (`insert_block44_sN.py`), and never re-run the
  assembler.
- `script.json`: 94 lines in 6 takes, `text` / `spoken` / `hero` / `typed` / `gap_after`, and 8 `fact_notes` (no new research, the
  title, the hook's computation, chapter I, the plan of II-VI with every source, the DATE RULE, LEFT OUT, the pronunciation test).
  Lint: **0 warnings**; `beats.md` timed. Written by `make_script44.py` (text / spoken / gap; do NOT re-run), hero / typed and
  fact_notes by `heroes44.py` (lines 1-22 = what chapter I builds; 23-94 = stage 1's PLAN marked "PLAN": refine them with your own
  heroes44_sN.py, asserting against `script_voiced.json`).
  **Story** (time only moves forward after take 1; each chapter ends on a hand-off): HOOK (1-13: 1969, a home-made powder sold door to
  door in Ahmedabad for about ₹3 a kilo, "₹3.50 in some accounts"; the cheapest brand ₹13; "roughly a quarter of the price"; "How do
  you sell that cheap, and stay in business?"; adjusted with the World Bank's CPI for India, ₹160 to ₹186 in 2025 rupees vs a
  mass-market kilo reported at ₹93 in November 2026: "nearly twice as much", "different products, and fifty-seven years apart";
  **OPEN LOOP A** "The price was not the trick. The cost was." (-> II), **B** "The giant it faced had every advantage. Its answer came
  from the challenger's own playbook." (-> III), **C** "Then a washing-powder maker ended up with a soda ash works in a California
  desert. Why?" (-> IV-V), **D** "And did cheap win in the end?" (-> VI); "First, the market it walked into.") · I A PREMIUM-ONLY
  MARKET (14-22: Surf 1959 (HUL); Nirma's own history: "only a premium segment", very few players, multinationals; the 1968 standard
  for spray-dried powder from large-scale makers (BIS); big plants, tall spray towers; soap price control 1968-1974 (HUL); Darden: "a
  previously ignored market segment"; "In 1969, a chemistry graduate in a Gujarat government job began mixing his own.") · II CHEAP
  BY DESIGN (23-34) · III THE GIANT'S ANSWER (35-47) · IV MAKING THE INGREDIENTS (48-60) · V TWO COUNTRIES AND CEMENT (61-75) · VI WHAT
  CHEAP COSTS (76-91) · FINALE (92-94: "Fifty-seven years after that first kilo, a mass-market kilo was reported at ₹93." / "And soda
  ash, the powder's own ingredient, outsold the powder." / "Cheap was never only a price. It was a cost, kept low."). The stations
  of II-VI are planned in LAYOUT.md.
  Cut from the researcher's STORY (not voiced): Mahuva (optional), HUL's FY26 turnover vs Nirma's (screen only if wanted), the
  company's "over INR 7100 Cr" / "8000+ employees" (screen only), LAB 125,000 t/yr (screen only), Nuvoco's FY26 income ₹11,362 crore and
  the 35 MMTPA target (screen only), H1 FY27 revenue ₹4,281.98 crore (screen only), NIRMA PRIVATE LIMITED · 25 FEB 1980 (screen only,
  for the chronology), the population ratio.
- **Voice: Chatterbox** (see "The voice": built, checked, FROZEN).
- `meta.json`: title (58 characters), `title_alternates` (the research's four), description **2,454 bytes before photo credits
  and chapters** (summary with search phrases and the price BY SOURCE; notes: the real-terms twist COMPUTED, FY2025-26 consolidated vs
  standalone with the report date, the US charges and the demerger dated, market shares as dated snapshots, Wheel "in the 1980s",
  Nuvoco dated, the website's undated figures, what else is computed; short sources with dates; "For education only. Not financial
  advice."; 5 hashtags); as `pipeline/upload.py` `build_body` builds it with 15 chapters: **3,269 bytes**. Tags (15),
  localizations es / pt / hi / id / de / fr (titles 46-56 characters; Hindi in Devanagari with Nirma / Hindustan Lever / Wheel in
  Latin), `sources` (28, with URLs), `disclaimer`, `care`, a thumbnail block (the real thumbnail is the hook frame: `thumb_t`
  14.3 s = 1A at the end of line 5, the camera holding (both troughs filled, the quarters, the painted question); stage 4 decides on the render and LOOKS at
  the png), `pillar` **case_study**, `currency`, `airs`, YouTube chapters as `{"title", "line"}` (15, the first at line 1, every one
  at least 11 s: see make_meta44.py's output), `end_screen` {start 436.580, end 452.580, after_line 91}, `lead` 0.4, `tail` 3.318 (set by
  `set_tail44.py`: the end screen is the last 16 s from L(92) - 0.4; lines 92-94 are spoken over the end-screen composition).
  Generator: `make_meta44.py` (re-run after any timing change).
- `photos.json` + `assets/`: **no photograph** (the film is drawn). The best lead (Searles_mineral_facility_Trona.jpg, Mds08011, CC BY
  4.0) was tried once through the Commons API ("You are making too many requests") and once through `tools/fetch_photo.py search`
  (Openverse: no answer): not pursued (the brief: "don't burn time on it"). `recreations`: **R1** (1D) Nirma's website line, **R2** (1E)
  the IS 4955 foreword, **R3** (1F) the Darden abstract (real words; asserted in facts.py). `credits.md`: a draft.
- `LAYOUT.md`: the world, the accent, the units, the type, the geometry, sizes, the turns, the open loops, the stations per chapter
  (chapter I as built, II-VI planned), the finale and the end screen.
- `scene.py` (the scaffold, made from L043's: the look (studio-based, LIGHT), the board (`items.SaltWorksBoard`), the noon light
  (`NoonLight`: a warm wash and drifting heat shimmer), the caption mask (`BoardBand`, top 0.80), the U-board payoffs (`PayoffBoard`,
  painted on from E(last) - 0.20, a flash at E + 1.00; `F.PAYOFF_OVERRIDE` honoured), the J numerals (`NumeralLit`, rose), the turns
  (over the canal with the footbridge and the pump at zoom 0.46), placeholders, the placeholder finale with the end-screen
  composition, and the frame-fixed `ctx.disclaimer` = `F.EDUCATION` from L(14) to the finale's start), `items.py` (this film's items;
  the docstring lists them), `probe_ch.py` (contact sheet per chapter; `L044_PROJECT=<dir>` probes a scratch copy), `fonts/`
  (LICENSES.txt), `credits.md` (draft).
- **Chapter I complete**: `chapters/ch01.py`, lines 1-22. See below.

### What chapter I contains (`chapters/ch01.py`, row 1, running RIGHT, stations 1A..1F at x = 0 ... 27,000)

- **1A (lines 1-5), frame 0, moving**: ONE KILO · 1969 and 1 POUCH = 1 KILO · EVERY PRICE HERE IS FOR ONE KILO (frame 0); two teak
  troughs on ONE linear price axis ₹0-14 a kilo (830 px, base y + 330, axis x - 1,340; troughs at x - 950 / x + 250, 300 wide); "₹?"
  beside both from frame 0. From T0 = -1.6 a plain clear pouch (tag HOME-MADE) pours white powder into the left trough (a falling
  stream, the pouch tipped) while the camera pushes in (zoom 0.93 -> 0.968 on the troughs); line 1 "three": **₹3** lands (NIRMA'S OWN
  SITE / OUTLOOK, 2017, an ink tick at ₹3); line 2 "half": the fill tops up to ₹3.50, **₹3.50** lands in rose (OUTLOOK, 1997 / BUSINESS
  TODAY; a rose tick; the ₹3 tick stays: the price BY SOURCE); line 3 "thirteen": a plain white carton (tag BRANDED) pours the right
  trough to ₹13, **₹13** lands (CHEAPEST BRAND · 1969 / NIRMA'S SITE · OUTLOOK, 1997); line 4 "quarter": the camera widens to the
  whole station (0.9105); the ₹13 column ruled into quarters (dashed rose, the first filled pale rose), a rose dash at ₹3.25 across the
  short trough, **≈ ¼** / ₹3–₹3.50 = 23–27% OF ₹13 · COMPUTED; line 5: CHEAP — AND STILL painted in rose from the line's start and IN BUSINESS? on "cheap"
  (Biryani Black; a tin stencil lifts away); the camera holds the whole question about 1.5 s and leaves at E(5) + 0.05. `ctx.hook` holds x, y, XL, XR, base, ppu, trL, trR for the finale.
- **1B (lines 6-9)**: THE SAME KILOS · AT 2025 PRICES; ONE linear axis ₹0-700 (830 px); the 1969 pouch's trough (x - 1,100) fills to
  ₹160 on "sixty" (**₹160** / FROM ₹3) and ₹186 on "eighty-six" (**₹186** / FROM ₹3.50), the 1969 carton's (x - 250) to ≈ ₹690 on
  "adjusted" (**≈ ₹690** / FROM ₹13; shown, not spoken), a plain white pouch (NOV 2026) fills a third (x + 650) to ₹93 on
  "ninety-three", rose (**₹93** / A MASS-MARKET KILO / WHEEL 1 KG MRP / AS REPORTED 10 NOV 2026); line 8 "twice": two dashed rose
  copies of the ₹93 column stack up along the ₹186 column (they match: 2 × 93 = 186, asserted), **≈ 2×** / REAL TERMS / COMPUTED; the
  tin plate (x + 1,350, y - 300): PRICES × 53.3 SINCE 1969 / WORLD BANK CPI, INDIA / 1969 → 2025 · COMPUTED (on "adjusted"), ₹186 ÷
  ₹93 = 2.0 / ₹160 ÷ ₹93 = 1.7 (on "twice"), NOT THE SAME PRODUCT / OR PACK · CPI TO 2025 (on "different"); "?" for every digit
  before.
- **1C (lines 10-14)**: FOUR OPEN QUESTIONS; four tin plates (x - 1,380 / - 460 / + 460 / + 1,380), pale from arrival and lit on their
  lines with a flash (`ctx.loops`): A PRICE / OR COST? / ANSWER: CHAPTER II; B THE GIANT'S / REPLY? / ANSWER: CHAPTER III; C SODA ASH IN /
  CALIFORNIA? / ANSWER: IV AND V; D CHEAP: / DID IT LAST? / ANSWER: CHAPTER VI; line 14 "market": NEXT: THE MARKET, 1959 – 1969 + arrow.
- **1D (lines 15-17)**: THE MARKET BEFORE 1969; a painted year line 1959-1969 (y - 250; a tick a year; 1959 / 1964 / 1969); 1959 marked
  rose on "fifty-nine" with SURF LAUNCHED / HUL CHRONOLOGY; a rose band along the decade on "premium" and PREMIUM BRANDS ONLY; Nirma's
  words on a RECREATION card (R1, Sahitya 84, 2,880 wide) marked on "premium" and "multinationals"; a plain white carton (PREMIUM),
  generic.
- **1E (lines 18-20)**: THE FIRST STANDARD · 1968; the IS 4955 foreword on a RECREATION card (R2), its "spray dried ... large scale
  sector" lines marked on "spray"; a GENERIC spray tower painted on a tin sheet (x + 1,180) draws itself on "spray" (line 19): droplets
  fall, powder runs out onto a heap, hot-air arrows; HOT SLURRY IN / HOT AIR / POWDER OUT; SPRAY TOWER / GENERIC DIAGRAM; LARGE-SCALE
  PLANTS (rose) on "plants"; the tin plate SOAP PRICES · CONTROLLED INFORMALLY / 1968 – 1974 (rose) / HUL CHRONOLOGY lit on
  "sixty-eight" ("????" before).
- **1F (lines 21-22)**: A SEGMENT LEFT OUT; the Darden abstract on a RECREATION card (R3: "… primarily because Nirma is being
  distributed and sold to this previously ignored market segment."), marked on "ignored"; a GENERIC steel mixing pan (x + 980): the
  wooden paddle turns and the powder heap rises on "mixing" (line 22), a stack of empty plain pouches beside it; 1969 · AHMEDABAD / A
  MIXING PAN · GENERIC; NEXT: II · CHEAP BY DESIGN and the arrow out RIGHT (from E(22) - 0.9); the station sinks back (Veil 0.30) at
  E(22) + 0.1. Last key E(22) - 0.15.
- Then scene.py's turn: U1's payoff is painted on from E(22) - 0.20 (CLOSED · I · THE MARKET / PREMIUM ONLY · BIG PLANTS · ₹13 A
  KILO / A SEGMENT LEFT OUT, the last line rose and underlined), the camera lands on it (E + 0.55), holds, glides over the canal (the
  footbridge and the pump) to J2 (II · CHEAP BY DESIGN · 1969 – 1981 · PROCESS · POUCH · SELLING · RULES), whose numeral turns rose at
  L(23) - 0.30; chapter 2 lands on 2A (a placeholder until stage 2).

### Checked (stage 1; final code, final timing, words.json)

- `out/contact_ch01.jpg` (frame 0, 2.5 s and 11.5 s, and a still per line at its landed moment) and `out/strips_ch01.jpg` (the hook
  0-6 s; the pull-out 10.5-13 s; every move: 1A->1B, 1B->1C, 1C->1D, 1D->1E, 1E->1F (8 frames each) and 1F->U1->the canal->J2->2A (8
  frames)): no empty frame (salt heaps, drums, baskets and rakes pass by; every station arrives laid out: axes, empty troughs, "₹?"
  figures, pale plates, a faint pencil outline of the spray tower before it is inked); the turn shows U1's payoff painted on, the
  footbridge and the pump over the canal and J2's numeral turning rose. 1080p stills of 1A at frame 0, 1A after line 5, 1B after line 8,
  1E and 1F (`scratchpad/L044/still_0.jpg`, `hd1.jpg`, `hd2.jpg`, `s1f.jpg`): the crust reads as cracked white salt, the bunds as raked
  clay, the canal as brine, the troughs as teak with white powder; the clear pouch, the plain carton and the plain white pouch read as
  plain packs (typed manila tags only; nothing like any brand's pack); the spray tower and the mixing pan read at 1080p; type sharp.
- The 720p draft with the voice **`out/draft_ch01.mp4`** (0-97 s, 3 workers) and frames pulled from it at the landing moments
  (`out/draft_ch01_frames.jpg`): every figure lands on its word, "?" before, the value at once, never a value in between (₹3 on "three", ₹3.50 on "half", ₹13 on "thirteen", ≈ ¼ on "quarter", ≈ ₹690 on "adjusted", ₹160 on "sixty", ₹186 on "eighty-six", ₹93 on "ninety-three", ≈ 2× on "twice", 1968 – 1974 on "sixty-eight"); the hook moves from frame 0 (the pour and its stream, the tipped pouch, the push-in, the heat shimmer); the painted question holds about 1.5 s; the plates light line by line; the tower inks itself on "spray" and its droplets fall; the paddle turns on "mixing"; U1's payoff and J2's numeral in the turn. 2,910 frames on 3 workers in about 5 min (re-rendered after the question fix).
- `checks44.py films/L044_nirma 0 96 0.25`: **0 findings** (no text closer than 5 % to a side or 7 % to the top in a hold, nothing
  readable under the 74 % line, no text under 20 px caps at 1080p, no overlaps). `clear44.py films/L044_nirma 0 96 0.25` (24 px):
  **0 findings** (text vs text across groups, text vs troughs, text vs the axis spines). `rule444.py films/L044_nirma 1 22`: **clean**
  but for the accepted RECREATION quotes (R1 in line 17, R3 in line 21). `make_beats.py`: **0 warnings** (94 beats, timed). `facts.py`:
  every assert passes. The voice files' md5 match `voice_hash.txt`. The whole film builds and probes end to end (placeholders for
  II-VI; the placeholder finale parks the whole salt works 6-54 % across from L(92) - 0.45).
- Fixed after the passes: every painted label was centre-aligned by default (kit Txt): `paint_()` now defaults to left (the
  headings were cut at the left edge); 1B re-laid out twice (a label sat over another trough's empty upper part: clear44 BAR; the
  caveat plate overlapped the third trough); the pack tags overflowed their manila slips (tags now size to their text); pack tags and
  plate rows under 20 px caps (checks44 SMALL: 66 -> 78, rows 74 -> 76-84); the card footers were wider than the cards (shortened);
  1E's HOT SLURRY IN label sat above the sheet (the pipe moved inside); the Darden card's header repeated "Darden School case series"
  (rule 5: now DARDEN · HLL AND PROJECT STING · 3 SEP 2004); 1E's tower sheet was blank for line 18 (now a faint pencil outline until
  "spray"); the painted question held only 0.7 s in the first draft (it now paints from L(5) and the camera leaves at
  E(5) + 0.05: draft re-rendered); frame 0 had an empty right half ("₹?" beside both troughs from frame 0 and a closer, moving framing); 1D and 1F had empty
  bands (bigger year line and card); the clay bunds read as wood (re-textured as raked earth); the salt crust read as paper
  (stronger polygon ridges and plate tones). md5 after stage 1: scene.py 50332534c7e2a560cfd9efe55986a6ef, items.py 8aaeda09912db0770eed55a294466251, chapters/ch01.py
  69a79cd8c08285dff81070947da91c81, facts.py 0b9488d335009fe872d51f2bd96fbdd3.

### Unsure (stage 1)

- **The title** is the research's TITLE_IDEA ("Nirma Success Story: From a Bicycle to Soda Ash and Cement"); "Nirma History: Why a
  Detergent Maker Now Sells Soda Ash" names the payoff more directly but starts with a weaker search phrase. Both are in meta.json.
- **Line 2 was re-worded before the freeze**: "three rupees fifty paise" was heard "3 rupees, 50 pays" (small) and "50 pes" (medium),
  so `spoken` became "Some accounts say three and a half rupees." (the research CARE's own alternative wording; `text` and the screen
  keep ₹3.50). The film's number style is otherwise "... rupees", "... crore rupees" throughout.
- **Kept although a model slipped** (the other model heard it right, or it is a spelling / format / name): 21, 29, 35, 63, 70, 89
  "NERMA" (medium's spelling of Nirma; lines 43 / 58 hear "Nirma"), 23 / 51 "Kursambhai" / "Curson by" (the name, said KUR-sun-bhai as
  the research asks), 44 medium "Prahalad and Haark" (small: Hart), 45 medium "the GOP had closed" (small: gap), 64 "Nimble" (Nimbol),
  69 "Nuvoko", 55 "Kalatalov", 75 medium "Cheep" (a homophone; both heard "cheap" in the splice test), 81 medium "346 Quarry rupees"
  (small: crore), 30 both "India Standard ... besides spray dried" (the possessive is light; the meaning holds), 58 both "the plant
  supplied" (for "plants"), 18 medium "spray-dry powder".
- **Word balance**: 289 / 362 / 398 / 283 words for stages 1-4 (the guide: about 300 / 380 / 380 / 300); stage 3 carries the most
  (IV-V hold the payoff).
- **No photograph**: the Commons API refused ("too many requests") and Openverse did not answer; the Searles Valley lead stays a lead
  (photos.json `not_used`). The film works drawn.
- **1B's ≈ ₹690 is shown, not spoken** (it lands on "adjusted" with its trough; the voice says only ₹160 to ₹186); the Land rule is kept
  ("?" until its word).
- **The hook's pour starts 1.6 s before frame 0** and the camera moves from frame 0 (zoom 0.93 -> 0.968 on the troughs, then out to the
  whole station at "quarter"); stage 4 may judge its pace on the full render.
- The J1 board (chapter I's title) sits in the left end bay and is never on screen in chapter I (the film opens on 1A, as in
  L040-L043); stage 4 may show it in the whole-world view. `pipeline/briefs/looks_used.txt` was NOT edited (read-only).

## The voice (Chatterbox; built, checked, FROZEN)

- **Chatterbox** (`films/_kit/voice.json`: exaggeration 0.5, cfg 0.5, temperature 0.7), lead 0.4 s, tail **3.318 s** (`meta.json`;
  set by `set_tail44.py` so the end screen is exactly the last 16.0 s from L(92) - 0.4 = 436.580 s: the finale's three lines last
  12.3 s), one take per chapter (each line voiced on its own, seed 1000 x id + attempt, joined with 0.65 s pauses), chapter pauses
  **2.8 s** (`gap_after` of lines 22, 34, 47, 60, 75), line 91's `gap_after` **3.0 s** (the finale's lift-off), breathing gaps
  0.30-0.60 s. Total **452.580 s (7:32.6)**.
- Spellings in `spoken` (keep them in any splice): numbers in words, Indian style ("three rupees a kilo", "three and a half rupees",
  "thirteen rupees", "one hundred and sixty to one hundred and eighty-six rupees, in the rupees of twenty twenty-five", "ninety-three
  rupees", "twelve thousand and five crore rupees", "seven thousand and ninety-one crore rupees", "two thousand five hundred and twenty
  crore rupees", "one thousand, eight hundred and forty-six crore rupees", "five hundred and thirty-three crore rupees", "nine thousand
  four hundred crore rupees", "seven lakh tonnes", "two point three million tonnes", "nineteen sixty-nine", "two thousand seven",
  "twenty twelve", "the twenty-eighth of May, twenty twenty-six"); **"Kursunbhai"** for Karsanbhai (the name test: heard "Kursumbhai";
  `text` keeps Karsanbhai); **"L-A-B"** (letters; heard "LAB"; "L-A-B, linear alkyl benzene" once, line 53); "soda ash, or sodium
  carbonate" once (53); "sting" for STING (37); INSEAD, Poornima, Trikampura, Saurashtra, Alivus are never said (screen only).
- How it was built (all logged): the pronunciation test first (`name_test44.py`, `names.txt`, log `tools/long_film/L044/
  names_test.log`; small.en + medium.en, beam 5, word times; 8 phrases): Karsanbhai ("Carson Bai") vs Kursunbhai ("Kursumbhai":
  chosen), L-A-B ("LAB"), Alindra, Kalatalav ("Kalatalov"), Porbandar, Nimbol ("Nimble", accepted), Nuvoco ("Nuvoko"), Searles, Trona,
  Prahalad (at a sentence start heard "Rahalad": line 36 was written so the name is not its first word), Hindustan Lever, Darden,
  excise, enterprise value, backward integration, Lafarge: all heard right. Then the voice: `chatterbox44.py` (log
  `audio/chatterbox.log`; 94 lines in about 51 min, 2 below 0.85 on small.en: 2 and 40 (40 = "decentralized" spelling)), then
  `KEEP_TAKES=1 tools/film_build.sh films/L044_nirma voice` (split, narration, fonts, assets; 1 flagged: 75, slow), `set_tail44.py`,
  the build again, `word_times.py`. Then **medium.en, beam 5, on ALL 94 lines** (`medium_check44.py`, `audio/voice_check_medium.json`,
  log `scratchpad/L044/medium.log`; soundfile -> numpy).
- **Fixed after the checks** (`splice44.py`, one line at a time, `REQUIRE=` a word both models must hear; lines in different takes, so
  one re-split after the chain `splice_chain44.sh`): **2** "three rupees fifty paise" (both "50 pays / 50 pes") -> `spoken` "Some
  accounts say three and a half rupees." (REQUIRE="half|3.5": small writes 3.5; medium "three and a half rupees"); **26** "How was it
  so cheap?" (both "How is it") -> re-voiced (both "was"); **60** "soda ash" (both "soad / sowed ash") -> re-voiced (both "soda
  ash"); **75** "So did cheap win?" (medium "sheep"; split flagged it slow) -> re-voiced (both "cheap"); **79** "five hundred and
  thirty-three crore rupees" (both lost "crore": "Rs. 533", "533.4 rupees") -> re-voiced (both "533 crore rupees"). The re-voiced
  lines and their neighbours (1-3, 25-27, 59-61, 74-76, 78-80) were re-checked with medium and merged; `audio/voice_check.json`
  (small.en) has the splices merged. The first take of T1 is in `scratchpad/L044/takes_v1/` (the others were overwritten in place by
  the splices; their old audio is not needed).
- **Accepted** (small.en mean 0.977, medium.en mean 0.964, 63 of 94 lines at 0.97 or more on medium): see "Unsure (stage 1)"; the
  rest are number formats (1960s and 70s, 2,520 crore), "tons" for tonnes, "decentralized", "low-profile", "U.S.".
- **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice` (except with
  `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move. (`hero` / `typed` may be edited;
  then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L044_nirma`.) md5 of the frozen
  files: `tools/long_film/L044/voice_hash.txt` (check: `cd films/L044_nirma && md5sum -c ../../tools/long_film/L044/voice_hash.txt`);
  a copy of the frozen script: `tools/long_film/L044/script_frozen.json` (voice fields) and `script_voiced.json` (as voiced, with
  heroes).
- `audio/voice_check.json` (small.en, all 94, the re-voiced lines merged by splice44.py) and `audio/voice_check_medium.json`
  (medium.en, all 94, the re-voiced lines and their neighbours re-checked and merged) are complete; `audio/words.json` is written.
  **Commit** `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and
  `fonts/` with the film (the owner's job).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I A premium-only market (with the hook) | `chapters/ch01.py` | 1-22 | 0.40 | 93.26 | 92.9 s | 289 | row 1 (y 0), right | BUILT (stage 1) |
| 2 II Cheap by design | `chapters/ch02.py` | 23-34 | 96.06 | 156.48 | 60.4 s | 190 | row 2 (y 3,000), left | placeholder (stage 2) |
| 3 III The giant's answer | `chapters/ch03.py` | 35-47 | 159.28 | 216.96 | 57.7 s | 172 | row 3 (y 6,000), right | placeholder (stage 2) |
| 4 IV Making the ingredients | `chapters/ch04.py` | 48-60 | 219.76 | 276.90 | 57.1 s | 177 | row 4 (y 9,000), left | placeholder (stage 3) |
| 5 V Two countries and cement | `chapters/ch05.py` | 61-75 | 279.70 | 352.41 | 72.7 s | 221 | row 5 (y 12,000), right | placeholder (stage 3) |
| 6 VI What cheap costs | `chapters/ch06.py` | 76-91 | 355.21 | 433.98 | 78.8 s | 247 | row 6 (y 15,000), left | placeholder (stage 4) |
| Finale | `chapters/finale.py` | 92-94 | 436.98 | 449.26 | 12.3 s + 3.32 s tail (end 452.58) | 36 | U6, then the lift-off to the whole station | placeholder (stage 4) |

Total 452.580 s (7:32.6), 1332 spoken words (1332 by split()), 94 lines; end screen 436.580-452.580
lines 1-22: 289 words, 92.9 s
lines 23-47: 362 words, 120.9 s
lines 48-75: 398 words, 132.6 s
lines 76-94: 283 words, 94.1 s

Word balance per stage: stage 1 (lines 1-22) 289 words / 92.9 s; stage 2 (23-47) 362 / 120.9 s; stage 3 (48-75) 398 / 132.6 s; stage 4 (76-94) 283 / 94.1 s + the sound, render and pipeline work (the brief's guide: about 300 / 380 / 380 / 300). Pauses between chapters: 2.80 s (the turn); line 91's gap 3.0 s (the finale's lift-off). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`.

## What stages 2-4 must know

- **The voice is final** (see "The voice"). Timing: `ctx.L(i)` / `ctx.E(i)` / `ctx.W(i, word)` (words.json; a case-insensitive
  SUBSTRING of the SPOKEN text: check the word is not inside an earlier word of its line: e.g. "two" inside "twenty-two" /
  "thirty-two", "one" inside "twenty-one", "four" inside "fourteen" / "forty" / "twenty-four", "six" inside "sixty" / "twenty-six",
  "seven" inside "seventy" / "twenty-seven", "eight" inside "eighteen" / "eighty", "nine" inside "nineteen" / "ninety" (every year in
  the 1900s says "nineteen"!), "ten" inside "often", "cost" inside "costs", "plant" inside "plants", "price" inside "prices", "cheap"
  inside "cheaper", "soda" (twice in 62, 93), "Nirma" inside "Nirma's"; use `nth=` for a repeat; `python3 words44.py PROJECT A B` lists
  every word with its heard time). The turn lands on chapter n's J board at L(first) - 0.45; the chapter's first key is due at
  L(first) + 0.35 .. 0.55 on station A (even chapters: x = 27,000, travelling LEFT).
- **Rows go DOWN** (y = (ch - 1) x 3,000). Even chapters travel LEFT (station A at x = 27,000; arrows out point left).
- **The canal is the bottom of the frame** (the pan's floor ends at y + 960): nothing readable below y + 759 (the 74 % line at the hold
  zoom 0.9105); content x ± 1,830, y - 800 .. y + 780 (top 7 %); **keep camera centres within ± 30-40 of the station and the zoom at
  Z = 0.9105 (+ at most 0.006)** in holds (move the light with `light=` instead); a closer framing is fine when every text in it is
  wholly inside its readable box or wholly outside the frame (1A's opening at 0.93-0.968 is centred x - 450 .. x - 210 and the camera
  widens before the right-hand labels come).
- **No station may arrive half-empty or show a blank plate**: lay every station out on arrival (objects, axes, empty troughs, ghost
  labels without figures, pale plates with "?" digits) and light things on their words. **A label that carries a figure is never
  readable before its word** (`txt(..., t_in=word)`, ch01's `land(..., q_from=)`, `TinPlate(qmark=True)`).
- **Units**: 1 POUCH = 1 KILO (prices, one linear axis per chart, troughs from 0); 1 PAN = ₹100 CRORE OF SALES A YEAR (`F.UNIT_PAN`,
  `F.PAN_CR`) for V's FY2025-26 grid (71 pans standalone; soda ash 25.2, soaps and detergents 18.5, LAB 11.3, caustic soda 6.9, salt
  4.9, other 4.1) and VI's US bill (₹533 crore = 5.3 pans, ₹346 crore = 3.5 pans): say the unit on screen where it is first used;
  draw a new `PanGrid` item at the END of items.py. Market share: three dated cards at most, never a line; capacities: separate
  panels, never one axis.
- **Build stations from physical objects that move and change** (troughs that fill and pour, pouches that tip, tin plates painted on
  line by line, stencils sprayed, a tower that draws itself, a paddle that turns, heaps that grow, pans that fill or drain); cards
  only for labels and sources.
- **Callbacks set up in chapter I**: (a) **1C's four plates** (`ctx.loops`, A B C D): answer **A in II** (2F), **B in III** (3F), **C in
  IV-V** (5F), **D in VI** (6D), each with a NEW small `TinPlate` carrying the question and a rose tick (draw a `TickMark`-like item at
  the END of items.py: see L043's `TickMark`); stage 4 may tick 1C's four in the whole-world view. (b) **1A's troughs and packs**
  (`ctx.hook`: x, y, XL, XR, base, ppu, trL, trR): II's pack station (2C) can bring the plain pouch and carton back; the finale brings
  the two kilos back BIG with the ₹93 kilo (1B) and the soda ash heap (V). (c) **1E's spray tower**: II's process station (2D) puts a
  dry-mix pan beside it (1978 grade) with the 1981 case. (d) **1F's mixing pan**: II's "many hands" (2E). (e) The world itself: IV's
  Kalatalav (soda ash + salt works, 1997) is this salt works: light its pans.
- **CARE per chapter**: II (every "cheaper because" with its source; the 1978 grade and the 1981 case side by side; a court-upheld
  exemption; the jingle's title phrase only; no likeness of the founder; "as Business Today tells it" on the bicycle and packets);
  III (Wheel "in the 1980s", no pack; STING's expansion never; the two share cards dated and labelled, different measures; HUL's
  167 million as HUL's undated claim); IV (the 1997 quote on a RECREATION card; website capacities "the company says", dated READ 31 DEC
  2026; LAB 75,000 t/yr 1997 is SECOND: leave out or label); V (terms not disclosed; the ₹9,400 crore COMPUTED at the 2016 average rate;
  listings as dates; CONSOLIDATED / STANDALONE on every FY26 figure with SRC_AR26; shares of revenue COMPUTED); VI (honest limits,
  factual tone; the company's words on a RECREATION card; IISc general; "not advice"; `F.EDUCATION` in the world for the end screen).
- **Sizes** that read (world px at the hold zoom 0.9105; 1 world px ≈ 0.455 px at 1080p): headings (Cambay head) 104; hero figures
  (fig) 120-150; labels (head) 80-96; notes (Jaldi condb) **74-80** (72.4 is the 20 px floor; checks44 flags under); cards (Sahitya)
  76-84, headers and footers 74; pack tags 78. Measure long labels with `tw44.py` (Cambay and Biryani are WIDE). `TinPlate` shrinks a
  row to fit its width (watch SMALL).
- **Photos**: none placed. If a later stage fetches the Searles lead (or another PHOTOS lead), LOOK at it, place it with
  `engine.Print("P01", x, y, w, rot, t_in, pin=False, sfx=False)` on a tin sheet with a credit line (74+: "PHOTO: MDS08011 · CC BY 4.0 ·
  TRONA, CALIFORNIA"), add it to photos.json and credits.md, and copy the pair to the repo's `assets/photos/` under the spec name.
- **Sound** (stage 4): items cue their own sounds (`Trough` "pour" (with a dur), `TinPlate` / `Rule(sfx=True)` / `Bracket` /
  `PayoffBoard` / `NumeralLit` "paint", `Stencil` "spray", `SprayTower` "paint" + "hiss", `MixingPan` "scrape", `Copies` "tick",
  `Flash` "stamp", `RecCard` "pencil", `Ping` "pop"): synthesise them for THE SALT WORKS AT NOON (powder poured into a wooden trough,
  a tin plate set down, a brush of paint, a stencil spray, a steel paddle in powder, the diesel pump's slow thump at each turn, brine
  lapping, a far crow or kite once, wind over the pans); no cash register, no siren, no crowd chatter, no ticker beeps.
- **The end screen**: `meta.json` `end_screen` {start = L(92) - 0.4, end = the film's last second (16 s)}; the placeholder finale parks
  the whole salt works 6-54 % across from L(92) - 0.45 (the right 40 % is the dry earth beyond). Keep any frame-fixed overlay
  (`ctx.disclaimer`, off from `ctx.t_final`) and every closing text left of about 54 % then; the finale's key figures at about **56 px
  cap height** at 1080p (₹3 / ₹3.50, ₹13, ₹93, ₹2,520 CR, ₹1,846 CR), troughs and heaps large enough to read on a phone.

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the chapter
is a placeholder (the camera visits its six stations over a TO BUILD line), so the film always builds. Copy the shape of
`chapters/ch01.py` (one block per station, A ... F, each ending with its camera keys (`hold()`)). `ctx.Land(...)` RETURNS a Num;
wrap it in `add(...)` (ch01's local `land()` does both, with `q_from=` for the "?").

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) - 0.3, E(last) + 0.4]`. Items may appear up to 0.8 s before
   `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there.** First key at `L(first) + 0.35 ..
   0.55`, last key at `E(last) - 0.15`. Chapter 6 ends on its last station at `E(91) - 0.15`; the finale owns everything after.
2. **Own stations only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1830`, `y - 800 .. y + 759`.
   Do not draw on the J / U boards. End the chapter with a rose `Arrow` out of station F in `ctx.along(n)` and a
   `Veil(ctx.board, ..., strength=0.30)`.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived arithmetic is
   fine when facts.py asserts it: add the assert in a NEW block at the END of facts.py, above the "later stages" line, with
   insert_block44_sN.py; scan for names already bound first). **A fact lands at once**; never a rolling number.
4. **Honesty labels and CARE rules** above. Recreations go in `photos.json` `recreations` (R4 ...).
5. **Show a phrase one way** (`rule444.py PROJECT first last`; `make_beats.py`).
6. **One accent: BRINE ROSE** (`ACC` marks, lit numerals, key figures; `ACC_DK` type on cream paper; `ACC_LT` a fill). `INK` type,
   `MUTE` notes, `GHOST` unlit; white powder / teak / kraft are materials, not meanings.
7. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New reusable
   items go at the END of `items.py` (add a line to its docstring); chapter I must draw exactly as before.

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`) |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once (font fig by default; returns the Num: add it) |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.ulabel(ch)` its U board, `ctx.jlabel(ch)` its J board, `ctx.along(ch)` the direction, `ctx.row_y(ch)`, `ctx.wood_y(ch)` (the middle of the canal) |
| `ctx.frame(t, x, y, w=3660, h=1580, zoom=None, rot=0, strength=0.18, radius=None, light=None)` | camera + light key framing a block (its centre 42 % down); returns the zoom; ch01 holds at zoom 0.9105 |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down |
| `ctx.head(text, x, y, t, size=110)`, `ctx.note(text, x, y, t, size=80)` | a heading painted on the salt (`Inlay`; pass align="left"); a small note (condb) |
| `ctx.loops`, `ctx.hook` | 1C's four `TinPlate`s (A, B, C, D); 1A's troughs and geometry (x, y, XL, XR, base, ppu, trL, trR) |
| `ctx.F`, `ctx.INK`, `ctx.MUTE`, `ctx.FINK`, `ctx.FMUTE`, `ctx.ACC`, `ctx.ACC_DK`, `ctx.ACC_LT`, `ctx.ON_ACC`, `ctx.GHOST`, `ctx.CARD` | facts and colours (more in items.py: SALT, CLAY, BRINE, TEAK, KRAFT, POWDER, TIN ...) |
| `ctx.board`, `ctx.band`, `ctx.disclaimer`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.SaltWorksBoard`; `Veil(ctx.board, x0, y0, x1, y1, t, strength=)`), the caption mask, the frame-fixed honesty line, the payoffs (`PayoffBoard`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(91) + 0.1`) |

Items (items.py docstring): `SaltWorksBoard`, `NoonLight`, `salt_tex`, `clay_tex`, `brine_tex`, `teak_tex`, `powder_tex`, `tin_tex`,
`draw_heap`, `draw_pack`, `Trough` (`top_y(v)`, `value(t)`; fill keys; `src=` the pour's source; `lit=`; `inner=`), `Pack` (kind,
tag, tilt / fill keys, lit, `drop_in`), `Copies` (`fill_first`), `PowderHeap`, `TinPlate` (lines lit on times, marks, auto-fit,
`qmark`, `row_y()`), `SprayTower` (`geom()`), `MixingPan`, `Stencil`, `PayoffBoard`, `NumeralLit`, `Inlay`, `LitTxt`, `Tag`, `RecCard`
(`need_h`, `.quote`), `Rule`, `Arrow`, `Bracket`, `Ring`, `Ping`, `wrap_words`, `BoardBand`, `Veil`, `Flash`, `type_fade`, `Disclaimer`.

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L044_nirma/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L044_nirma/probe_ch.py 2 --extra 120.5,130    # add in-between moments
python3 films/L044_nirma/probe_ch.py 0 --times 103,104.5 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L044_nirma/probe_ch.py 7                      # the finale (lines 92-94 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L044_nirma --t0 T0 --t1 T1 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
T=/tmp/claude-0/s/304593061043/scratchpad/L044/tools
python3 $T/checks44.py films/L044_nirma T0 T1 0.25      # layout checks (EDGE / LOW / SMALL / OVER)
python3 $T/clear44.py films/L044_nirma T0 T1 0.25       # clearance (NEAR / BAR / LINE at 24 px)
python3 $T/rule444.py films/L044_nirma FIRST LAST       # rule 5
python3 $T/strips.py films/L044_nirma OUT.jpg t0:t1:6 ...
python3 $T/frames.py out/draft_ch02.mp4 OUT.jpg t1,t2,... 5 "labels|..."
python3 $T/still44.py films/L044_nirma OUT.jpg t [x0,y0,x1,y1];  python3 $T/hdsheet44.py films/L044_nirma OUT.jpg t1,t2,... [cols]
```
A probe sheet takes about 10-30 s; checks44 / clear44 over a 110 s chapter under a minute (no rendering). render.py leaves
`out/chunks/`: delete it; keep 8 GB free (the disk had about 13 GB free on 1 Jan 2027). `L044_PROJECT=<dir>` makes probe_ch.py probe a
scratch copy (`make_est44.py` builds one with symlinks and an estimated timing).

## Helper scripts

Scratch: `/tmp/claude-0/s/304593061043/scratchpad/L044/tools/`; durable copy with a README: `tools/long_film/L044/` (copy it back to
the scratchpad if the scratchpad is gone: `*.py` / `*.sh` -> `scratchpad/L044/tools`, `facts/` -> `scratchpad/L044/facts`,
`names.txt` / `names_test.log` / `script_voiced.json` / `script_frozen.json` / `voice_hash.txt` -> `scratchpad/L044/`). Stage 1 wrote:
`make_script44.py` (text / spoken / gap: do NOT re-run), `heroes44.py` (hero / typed / fact_notes; asserts the voice fields against
`script_voiced.json`), `assemble_facts44.py` (built facts.py: do NOT re-run once a later block exists), `make_meta44.py` (meta.json +
the description measured as upload.py builds it), `set_tail44.py`, `chtable44.py`, `make_est44.py`, `name_test44.py` (+ `names.txt`,
`names_test.log`), `chatterbox44.py`, `splice44.py` + `splice_chain44.sh` (re-voice ONE line; ALWAYS pass `REQUIRE=<word>`; re-split
between two splices in one take), `medium_check44.py`, `freeze44.sh` (voice_hash.txt + the frozen script copies), `checks44.py` +
`checks_lib.py` (L044 cap heights), `clear44.py` (Trough counted as a bar), `rule444.py` (RecCard quotes reported as accepted),
`words44.py`, `tw44.py`, `still44.py`, `hdsheet44.py`, `strips.py`, `frames.py`; `insert_block44_s2.py` (a TEMPLATE for stage 2: set
`STAGE1_MD5` to facts.py's stage-1 md5 above, write `facts/stage2_block.py`).

## Known quirks and traps

- Fonts: `fig` / `head` Cambay Bold (caps 0.688; ₹ × · – ÷ ≈ ½ ¼; NO →: draw `items.Arrow`), `cond` / `condb` / `label` / `labelm` /
  `hand` Jaldi Regular / Bold (caps 0.607: **74 is the safe floor** at the hold zoom; ₹ × · – → ÷ ≈ ½ ¼), `serif` / `serifb` Sahitya
  (caps 0.637; ₹ × ¼ ½; NO →), `display` Biryani Black (caps 0.758; ₹ – — ¼ ½; NO × and NO →). F.SRC_CPI's "→" is drawn in condb
  (Jaldi has it); never put "→" in head / fig / serif / display text (PAYOFF[3]'s "→" is drawn by PayoffBoard in condb).
- The look is LIGHT (dark ink on white salt, rose marks): `Txt` shadows are off (kit style "studio", overridden in scene.py);
  `Veil` redraws the board; `film.fade_out = 0`. The spotlight dims with a warm grey-brown (LOOK dim (112, 98, 84)); keep focus
  `strength` about 0.10-0.18 (more turns the salt muddy).
- `kit.Txt` / `Inlay` default to CENTRE alignment: pass `align="left"` for left-anchored labels (ch01's `paint_()` defaults to left).
- `TinPlate(x, y, w, h, t_in, lines=[(text, size, font, rgb, lit_t)])`: rows are PALE from t_in and lit at lit_t (no blank plate);
  each row shrinks to fit `w - 2 x pad` (can fall under the floor: checks44 flags SMALL); `marks=[(i, t)]` underline in rose;
  `qmark=True` hides digits as "?" until lit.
- `Trough(x, base_y, w, ppu, top_units, t_in, fill=[(t, v)], src=(x, y))`: a falling powder stream shows from `src` while the fill
  rises; the trough's full length spans the axis (`inner=` can shorten it, but a short trough reads as a smaller scale: avoid).
  `clear44.py` counts a Trough's whole box as a bar: a label over another trough's empty upper part is flagged (1B was re-laid out
  for that).
- `Pack`'s tag sizes itself to its text; keep tags to one short word or two (tags at 78 world px).
- `checks44` counts a `Txt` as visible from its `t_in`; items with `texts_for_check` from `t_in + 0.6`. It reads texts from
  `texts_for_check` (TinPlate, Pack tags, Stencil, PayoffBoard, RecCard, Tag).
- `SaltWorksBoard` caches a far view below zoom 0.09. The canals (with the footbridge and the pump) are drawn by the board (`_canal`).
- A render worker re-loads scene.py, the chapters, items.py and facts.py for every chunk: never leave a half-written file in the
  film folder while a render runs; never change the timing while a render runs.
- make_beats' chronology lint reads ANY 4-digit 1000-2099 number in `text` as a year. Its rule-5 check is a SUBSTRING test of typed
  phrases (3+ words, split at "+ · , ;") against the caption text, digits included.
- `nohup setsid CMD &` prints "Done" at once (setsid forks): check with `pgrep -fa`.
- Chatterbox voiced the 94 lines in about 51 min with 4 threads while probes ran; an L043 `film_spec.py` / ffmpeg job of
  another stage shared the CPUs for the first minutes. Whisper medium on all 94 line clips about 20 min.
- `tools/film_build.sh ... voice` without `KEEP_TAKES=1` would re-voice everything (the voice would change): never run it.
- Wikimedia's API answered "too many requests" and Openverse did not answer (1 Jan 2027): the film is drawn.

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the voice (built,
      checked with small.en and medium.en, FROZEN), meta.json, photos.json (no photo; R1-R3) + credits.md (draft), LAYOUT.md, the
      scaffold (scene.py, items.py, probe_ch.py), chapter I built, probed, checked (checks44, clear44, rule444, make_beats),
      stripped, 720p draft with its frames sheet; helper scripts in `tools/long_film/L044/`.
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and
      `fonts/` with the film (the owner's job: this stage does not commit or push).
- [ ] `pipeline/briefs/looks_used.txt`: add THE SALT WORKS AT NOON (L044) (pipeline is read-only for film stages: the owner's job).
- [ ] Stage 2: chapters II-III (`ch02.py`, `ch03.py`; lines 23-47); answers A (2F) and B (3F); STAGE-2 BLOCK; heroes 23-47.
- [ ] Stage 3: chapters IV-V (`ch04.py`, `ch05.py`; lines 48-75); answer C (5F); the pan grid; STAGE-3 BLOCK; heroes 48-75.
- [ ] Stage 4: chapter VI (`ch06.py`; lines 76-91), the finale (`finale.py`; lines 92-94), continuity, sound and score, the full render
      and captions, the thumbnail, the pipeline files, credits.md final.
- [ ] The owner: re-check Nirma's results page before upload (Q3 FY27 results may land about 11 Feb 2027: the voice and screen are dated
      "FY2025-26, annual report of 28 May 2026" and "as of the November 2026 results", so nothing is wrong, only older; if a new US
      charge, sale or restructuring appears, add a dated note to the description); re-check a dated report of Wheel's 1 kg MRP (₹93,
      reported 10 Nov 2026) and Nuvoco's capacity. After this film is public, set Short 163's "Related video" to it (Studio only).
