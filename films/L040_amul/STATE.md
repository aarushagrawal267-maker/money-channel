# L040_amul: build state (read this first, then LAYOUT.md)

STATE: STAGE 1 DONE (31 Dec 2026 UTC). Stage 1 built the facts (MODEL BLOCK verbatim + FILM BLOCK, every assert passes), the
script (lint 0 warnings), the voice (Chatterbox; built, checked with small.en and medium.en, lines 2, 32, 34, 59, 71, 95 re-voiced, FROZEN),
meta.json, the look and LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py) and chapter I to the full standard, with
self-review (probe sheets, strips, a 720p draft, checks). Chapters II-VI and the finale are placeholders (the film builds and
probes end to end). Nothing is uploaded, scheduled, committed or pushed.

Long cinematic film, 1920x1080, **7:37.9 (457.908 s)**, 95 lines, **1,374 spoken words** (by `split()` of `spoken`), 6 takes (= the 6
chapters; lines 94-95, the finale, are inside take 6). **"How Did Amul Start? 250 Litres a Day to 3.1 Crore Litres"** (56
characters: the analytics' question form first ("How did Amul start?" is the searched phrase), the curiosity gap the hook and
chapter V pay off, the unit clear (litres on both sides; "3.1 crore" alone would read as rupees); never "Business Model" (the
098 Short owns that phrase); `title_alternates` in meta.json). Airs **Fri 5 Feb 2027, 23:30 IST** (= 2027-02-05T18:00:00Z). A
NEW topic, pillar **business**, currency INR (lakh / crore), India first. Facts ONLY from the verified research of 31 Dec 2026
(`pipeline/specs/L040_amul_research.py`, `..._sources.md`): no new research. Related films: 098_amul (the Short, 23 Dec 2026:
the door into this film; its FY2025-26 figures return only briefly in chapter V; its jug and can drawings, its "about a third
elsewhere" bar and its lesson line are NOT reused), L038 (CARE habits copied: many hands, roles and dates, dated "today"
figures, labelled measures), L035 / L032 (tone: product and mechanism first, no hero). Built in 4 stages: stage 1 (this)
facts, script, voice, metadata, photos, layout, scaffold and chapter I; stage 2 chapters II-III; stage 3 IV-V; stage 4 VI,
the finale, continuity, sound, the full render, thumbnail and pipeline files.

## CARE RULES (every stage, every frame; from the research file's CARE / LEFT_OUT sections and the brief)

- **NO POLITICS.** No minister, party, Chief Minister, President or Prime Minister named, shown, praised or blamed; "the
  government" (of Bombay State, of India) with dates. The independence-era leaders who advised the farmers and called the
  Samarkha meeting are OUT ("farmers' leaders called a meeting at Samarkha on 4 January 1946", line 14). Who laid the 1954
  stone, who opened the plant, the 1964 visit that led to NDDB: OUT ("in 1964 the government decided to copy the model
  nationally; NDDB was set up in 1965", lines 52-53). No ceremony or visit photos. Party control of boards, the Nandini row,
  the 2025 federation launch, GST: OUT.
- **People by role and dates.** Tribhuvandas Patel: founding chairman (1903-1994), role only (1E). Verghese Kurien: "an
  engineer who became the union's general manager" (posted to the government creamery at Anand, 13 May 1949; manager from
  April 1950, then general manager to July 1973; NDDB chairman 1965-1998; GCMMF chairman 1973-2006; 26 Nov 1921 - 9 Sep 2012).
  H. M. Dalaya: dairy technologist (1921-2004). Living people (Jayen Mehta, Ashokbhai Chaudhary, Sudha Narayanan) by role and
  their own published words only. **No portraits of anyone** (rights uncertain); no AI images of Kurien, Patel, Dalaya or the
  strike: name chits only.
- **NO HERO WORSHIP, no honorifics** ("Father of the White Revolution", "Milkman of India", "visionary", "legend": OUT; the
  UNI 2006 headline's honorific is never quoted). Many hands (line 6: farmers, milk testers, engineers, donors and lenders,
  buffaloes; later: Dalaya's team, UNICEF, New Zealand, FAO, the EEC/WFP, the World Bank, NDDB's people, timing). Kurien's own
  line is the antidote: "They can hire me, they can fire me." (line 47). Never "one man built Amul".
- **FOLKLORE OUT:** the powder-on-the-forehead story, who named Operation Flood, Manthan's "two rupees each", Amul girl
  stories, "longest-running ad campaign".
- **Exact wording:** "about 250 litres" (never 247); "two village societies when it began pasteurising in June 1948" (never
  "two societies at registration": line 20 says "from just those two village societies" about June 1948); GCMMF's founding
  turnover Rs 121 crore with its source (GCMMF's 2023 statement; never "49 crore", never the "36.5% CAGR"); "first in the
  world" only as "Amul says" (line 34) or "experts abroad had said buffalo milk could not be spray-dried".
- **THE DATE RULE (strict): every "today" figure carries its date and source ON SCREEN** (`F.SRC_FY26` "FY2025-26 · GCMMF · 5
  APR 2026" for sales ₹73,450 crore, the Amul brand over ₹1 lakh crore, 3.6 million / 36 lakh farmers, 31 million litres a
  day, 18 unions; `F.SRC_BAHS` "BAHS 2026 · RELEASED 26 NOV 2026" for 253.81 million tonnes and 492 g a day; `F.SRC_80` "GCMMF
  STATEMENT · 11 NOV 2026" for the 80% share; `F.SRC_WEB` "AMUL.COM · READ 31 DEC 2026" for the undated 18,600 societies).
  Never the dated 31 million and the undated 35 million in one line (35 million is not used at all). Prices keep their dates
  (Taaza ₹62, Gold ₹80 from 12 Nov 2026; ₹895 per kg fat from 1 Dec 2026). A dollar figure only as "over $10 billion".
- **ATTRIBUTE THE RUPEE SHARE every time:** "GCMMF says 80% of what consumers pay goes back to farmers (11 Nov 2026)" - its
  own figure, not an audit (line 75 says so); no "elsewhere one-third" bar; never multiply turnover by 80%; no per-farmer
  income, no revenue per litre, no profit figure (none was found).
- **DIFFERENT MEASURES, labelled, never joined in one line:** litres (co-operative) vs tonnes (national); availability (g/day =
  production / population) vs consumption ("availability, not what each person drinks"; 1970's 107 g and 1994's 193 g are
  "consumption" in the sources); GCMMF's own sales vs the Amul brand's (GCMMF + member unions); FAO 22% (2022) vs DAHD 25%
  (2025-26). Money is nominal unless labelled COMPUTED (CPI-adjusted, World Bank); prefer the real "about 15 times" over the
  nominal 607x.
- **HONEST LIMITS are part of the story (chapter VI)**, each attributed and dated, factual tone, no "scandal" framing: outside
  money at both key moments; a sheltered market (Narayanan, 2019); copies struggled where state governments interfered or
  local politics and caste intruded (World Bank 1998; Narayanan 2019); the burden on women (Narayanan); the 2015 "behave like
  multinationals" charge (observers she cites); the March 2006 board fight (only: a board majority moved against him; he
  resigned on 20 Mar 2006; never the "orchestrated" claim); the Dec 2026 squeeze (fat price +2.3% vs a 70 kg feed bag +11.6%,
  one district union, one month, "as reported"); Kurien's 1987 caution.
- **NO INVESTMENT ANGLE:** Amul / GCMMF is a co-operative and not listed; no share, no "if you had invested". On screen: "For
  education only." (`F.EDUCATION`; with `F.NOT_LISTED` in V, VI and the closing rows).
- **LOGO AND MASCOT:** no Amul logo as artwork; the mascot and Amul's ads are never reproduced, redrawn or imitated (no
  butter-paper livery, no red-and-white brand colours, no girl). `assets/photos/amul_butter_pack.jpg` and
  `assets/photos/amul_billboard.jpg` are NOT used. The name AMUL may be painted in lime (2E) as a word, never as the logo. A plant
  photo with signage in the background is acceptable with credit (none in stage 1). Drawn cans, sacks, crates and tins are
  generic (`F.DRAWN`).
- **A drawn document (RECREATION) may quote only words in the research file** (`RecCard`; `F.RECREATION`; listed in
  photos.json `recreations`).

## Honesty rules (screen)

- **Facts land at once**: `ctx.Land(...)` (no roll; `spin_from=` shows "?" until the word), a lit `Chit` (subs hidden until
  `lit_t`; a chit whose subs carry figures APPEARS on its word, so no blank card shows), a `Paint(lit_t=...)` (hidden until its
  word; `ghost=True` only for labels WITHOUT figures), a `LitTxt`. Cans ARRIVE can by can (`CanGrid` keys), but the figure
  beside a grid is a separate Land: no typed number ever passes through a wrong value. A label that carries a figure is never
  readable before its word (the frame-0 hook figures are the one exception: they ARE the hook). Never draw empty can slots for
  a count that lands later (they would show the count early).
- **Rule 5 (show a phrase one way)**: never type 3+ consecutive words the narrator says in that line (`rule440.py`; and
  `make_beats.py` for typed phrases of 3+ words that appear in the caption text). Accepted exceptions (chapter I): the frame-0
  question HOW DID 250 LITRES A DAY / BECOME 3.1 CRORE? (it is the hook; line 2 says "... litres a day"); the quotes on
  RECREATION cards (lines 13, 16). Rule 5 bit in stage 1 (re-worded: the loop chits TOO MUCH MILK? -> SURPLUS MILK; BY
  BOMBAY'S MILK COMMISSIONER -> BY THE MILK COMMISSIONER; GOVERNMENT OF BOMBAY -> dropped; CONTRACTORS AND MIDDLEMEN -> two
  chits CONTRACTOR / MIDDLEMAN; 3.1 CRORE L -> 3.1 CRORE + LITRES EVERY DAY; END OF 1948 -> DEC 1948). Watch: "village
  societies" (2 words are fine), "one member, one vote" (line 43), "they can hire me" (a quote card only), "first find a
  Bombay", "operation flood", "sheltered from global competition", "the burden on women", "behave like multinationals",
  "whoever owns the route", "a big claim deserves", "two village societies" (line 94).
- **Chronology lint** (make_beats reads any 4-digit 1000-2099 number in `text` as a year; take 1 is exempt): after take 1,
  years in `text` only move forward: take 2 1949, 1950, 1953, 1955; take 3 1964; take 4 1964, 1965, 1968 (1968-69), 1970,
  1973, 1996, 1998, 2025 (2025-26); take 5 2025, 2026; take 6 2026 only. Chapter VI's back-references (Narayanan 2019, the
  World Bank 1998, 20 Mar 2006, Kurien 1987) are in words; their dates are ON SCREEN only. The voice is frozen anyway.
- Honesty labels in facts.py: `F.RECREATION` ("RECREATION · REAL WORDS"), `F.COMPUTED`, `F.NOMINAL` ("ALL ₹ FIGURES NOMINAL
  UNLESS MARKED COMPUTED"), `F.EDUCATION`, `F.NOT_LISTED`, `F.DRAWN`, `F.ILLUSTRATION`, `F.NOT_TO_SCALE`,
  `F.TRUE_SCALE_NOTE`. Recreations go in photos.json `recreations` (R1, R2 in chapter I; add R3 ...).

## The look (details in LAYOUT.md)

**THE OTLA AT DAWN.** A Gujarati village milk society's collection yard seen from straight above at first light: six long
raised otla platforms of hand-smoothed lipan clay (warm brown, the hand's swirls, hairline cracks) with lime-washed borders,
one per chapter (rows go DOWN; odd rows run right, even rows left); dark cart tracks with wheel ruts between them (under the
burned captions); generic aluminium cans drying upside down, a brass lota and tumbler on an indigo cloth, a coil of jute rope
and a wooden hand-cart between the stations; an indigo-painted tin signboard (J: numeral, title, sub; the numeral repainted
neel as its chapter starts) and a black slate (U: the payoff chalked as the chapter ends) at each row's end; a low dawn sun
from the upper left throws long shadows to the right; neem-leaf shadows drift over the clay. **THE UNIT: ONE CAN = 250 LITRES**
(the whole June 1948 day) and **ONE POOL = 10,000 CANS** (an Olympic pool, 50 × 25 × 2 m = 25 lakh litres); the hook is true
scale (area at a pool's 2 m depth). Physical objects that move and change (cans that arrive in waves, sealed cans for the open
questions, a milk route whose flow stops, day chits that flip, rubber stamps, spilt milk, hand prints); cream receipt chits
(held down by a pebble) for labels and sources only; lime paint on the clay for headings and figures; RECREATION cards in Rasa
for real words. **ONE accent: NEEL** (the light indigo-blue of a lime-and-indigo wall wash). Type: Baloo Bhai 2 (fig / head),
Hind Vadodara (cond / condb / label), Rasa (serif): the Gujarati members of their families. New for the channel (checked
against `films/*/STATE.md` and `pipeline/briefs/looks_used.txt`).

## Done (stage 1, 31 Dec 2026)

- `facts.py`: a header (layout, CARE short form), the research file's docstring VERBATIM (every source tag), then **lines
  263-807 of the research file copied VERBATIM between the ==== markers: THE MODEL BLOCK** (START, PEOPLE, QUOTES, PLANT_1955,
  BRAND_NAME, TIERS, GCMMF_*, MILK_A_DAY_LITRES, OF, OF_TABLE, INDIA_MILK_MT, PER_CAPITA_G_DAY, FY26, VILLAGES, AMUL_WEB,
  FARMER_SHARE, prices, KAIRA_TODAY, GOVERNANCE_2006, every derived value, TRUE_SCALE, every assert, SHORT_098_USED,
  TITLE_IDEA / TITLE_ALTERNATES, TIME_SENSITIVE, LEFT_OUT, CARE, STORY, PHOTOS; checked equal line by line by
  `assemble_facts40.py`). Below it the stage-1 **FILM BLOCK** (all asserted): formatters `grp()` (Indian grouping: 1,24,000),
  `dmy()` (with weekdays: FRI 4 JAN 1946, SAT 14 DEC 1946, MON 31 OCT 1955); `_DOC` (the docstring with line breaks closed, for
  quote asserts); honesty labels; the dated "today" labels (`SRC_FY26`, `SRC_BAHS`, `SRC_80`, `SRC_WEB`) and source labels
  (`SRC_HIST`, `SRC_KURIEN04`, `SRC_PIB22`, `SRC_DAHD`, `SRC_WB98`, `SRC_TIF19`, `SRC_FAT`, `SRC_UNI06`, `SRC_CPI`); THE UNIT
  (`CAN_L` 250, `POOL_CANS` 10,000, `CANS_TODAY` 1,24,000, `POOLS_TODAY` 12.4, `CANS_END_1948` 20, `CAN_M2` 0.125 m2,
  `UNIT_CAN`, `UNIT_POOL`, `TRUE_SCALE_NOTE`); every on-screen string of chapter I (`HOOK_Q`, `A_*`, `B_*`, `LOOPS`, `C_*` incl.
  the R1 quote, `D_*` incl. the R2 quote, `E_*`, `F_*`); the voice's figures for II-VI and the finale asserted now (`S2_*` ..
  `S6_*`: 2.5x, ₹50 lakh, MON 31 OCT 1955, the tiers, 36 lakh / 18,600 / 18 / 1, 194 and 1,700 per society, 1965, 21.2 MT, 107 g,
  18 milksheds, 73,000, ₹1,700 crore, 1998, 253.81 MT, 12x, 30 days, 492 / 333 g, GCMMF 1973 / 6 unions / ₹121 crore, ₹73,450
  crore, 11.4%, over ₹1 lakh crore, over $10 billion, 15x real, 80% (11 Nov 2026), about 1 in 20, +2.3% / +11.6%, 20 MAR
  2006, 80 years, the four lessons, `END_ROWS`, `SF_1948`, `SF_TODAY`); `CHAPTERS` (the J boards) and `PAYOFF` (the U slates:
  drafts; a later stage may override one with `PAYOFF_OVERRIDE` in its own block); `LEGEND`. `python3 films/L040_amul/facts.py`
  re-runs every assert. **md5 of facts.py after stage 1: ca571d1be331a0dd8242925006a0116a** (stage 2's protected base). Later stages add their blocks at
  the END of facts.py, above the "later stages" line, and never re-run the assembler.
- `script.json`: 95 lines in 6 takes, `text` / `spoken` / `hero` / `typed` / `gap_after`, and 14 `fact_notes` (no new research,
  CARE, a source note per line group with the arithmetic, chronology, the pronunciation test). Lint: **0 warnings**; `beats.md`
  timed. Written by `make_script40.py` (text / spoken / gap; do NOT re-run), hero / typed and fact_notes by `heroes40.py` (lines
  1-23 = what chapter I builds; 24-95 = stage 1's PLAN marked "PLAN": refine them with your own heroes40_sN.py, asserting
  against `script_voiced.json`).
  **Story** (time only moves forward after take 1; each chapter ends on a hand-off):
  HOOK (1-9: June 1948, a handful of farmers in two village societies, about 250 litres a day; the year to March 2026, the
  federation behind Amul about 3.1 crore litres a day; about 1,24,000 times; more than twelve Olympic pools a day; "So how did
  a farmers' strike become this?"; not one hero: many hands; **OPEN LOOP A** "Why did too much milk nearly sink it?" (-> II);
  **B** "Why do farmers own a brand that sells over a lakh crore rupees a year? Does the money reach them?" (-> III, V); **C**
  "And if it worked here, why didn't it work everywhere?" (-> VI)) · I THE MIDDLEMAN PROBLEM (10-23: 1945 the Bombay milk
  scheme; milk from Kaira, around Anand, 427 km; Polson, contractors and middlemen; nobody fixed the farmers' price; 4 Jan 1946
  Samarkha; the demand and the milk strike; fifteen days, not a drop sold; the commissioner accepted; 14 Dec 1946 the union
  registered; founding chairman Tribhuvandas Patel; June 1948 pasteurising for Bombay from those two societies; end of 1948
  432 farmers and 5,000 litres; twenty times in about six months; "And more milk was about to become a problem.") · II THE
  WINTER FLOOD (24-38: Kurien posted to the government creamery, May 1949; manager from 1950, later general manager; the
  buffalo; winter 2.5x; by 1953 nowhere steady to sell; milk spoils, powder and butter keep; buffalo milk thought unsuitable
  for spray-drying; Dalaya and his team; UNICEF, New Zealand (Colombo Plan), FAO; a ₹50 lakh plant completed 31 Oct 1955;
  Amul says the first; milk all year, steadier prices; the name Amul from 'amulya'; the SNF-surplus line; "Its real strength
  was not the dryer.") · III THE ANAND PATTERN (39-51: who owned what; the share, the daily can; tested and paid on fat and
  solids other than fat; the year-end bonus; open to all, one member one vote; the union; the federation; professionals
  answerable to elected boards; "they can hire me, they can fire me"; "first find a Bombay"; 36 lakh farmers, about 18,600
  societies, 18 unions, one federation; about 194 farmers and 1,700 litres a society; "Then the whole country copied it.") ·
  IV OPERATION FLOOD (52-68: 1964 the government decided; NDDB 1965 at Anand; 21.2 MT in 1968-69; 107 g by 1970; Operation
  Flood from 1970; EEC-gifted powder and butter oil sold in India; dairies in 18 milksheds for the four metros; prime the pump;
  1973 GCMMF; World Bank loans; about 73,000 co-operatives and about ₹1,700 crore by 1996; growth under 1% -> over 4%; largest
  producer by 1998; 253.81 MT in 2025-26, about twelve times; a year of the old output in about a month; 492 g vs 333 g;
  "So what did the Gujarat federation become?") · V AMUL TODAY (69-77: FY2025-26 released 5 Apr 2026; ₹73,450 crore, +11.4%;
  the brand over ₹1 lakh crore, over $10 billion; 36 lakh farmers, 18 unions, 3.1 crore litres a day; about fifteen times
  1973 after inflation; GCMMF's 80% (Nov 2026), its own figure; about one litre in twenty; "So why did it work, and where does
  it fall short?") · VI WHY IT WORKED, AND ITS LIMITS (78-93: the farmers owned the route; technology, one seller, managers
  answerable; outside money at both moments; sheltered from global competition; copies did not succeed everywhere; the burden
  on women; "behave like multinationals"; the board moved against Kurien, he resigned; Dec 2026 +2.3% vs +11.6%; Kurien's
  1987 caution; four plain lessons) · FINALE (94-95: "It began with two village societies, and about 250 litres a day." /
  "Eighty years on: about 18,600 village societies, and 3.1 crore litres a day, by many hands.").
  Cut from the researcher's STORY (not voiced): the Kaira union's own 4.84 million litres a day today and 7,27,846 members
  (KAIRA_TODAY: a stage may show it on screen, dated "AMUL DAIRY · READ 31 DEC 2026"); 50+ countries; 24 billion packs; the
  2.3 million / 22% vs 25% world shares; fodder area -19%; consumer prices (Taaza ₹62 / Gold ₹80); 6 -> 12 -> 18 unions in the
  voice (screen only: 4D); the 2004 "production by the masses" line; the memoir lines (unconfirmed wording).
- **Voice: Chatterbox** (see "The voice": built, checked, FROZEN).
- `meta.json`: title (56 characters), `title_alternates`, description **2,711 bytes before photo credits and chapters**
  (summary with search phrases; notes: the dated "today" figures, the 80% as GCMMF's own statement, the different measures,
  "All ₹ figures nominal unless marked computed" and what is computed, "Amul says" for first in the world, drawn objects;
  short sources with dates; "For education only. Amul is a co-operative, not a listed company."; 5 hashtags); as
  `pipeline/upload.py` `build_body` builds it with the 17 chapters (no photos): **3,478 bytes**. Tags (16), localizations
  es / pt / hi / id / de / fr (titles 51-59 characters; Hindi in Devanagari with Amul in Latin script), `sources` (15, with
  URLs), `disclaimer`, `care`, `photos` (none: why, and the leads), a thumbnail block (the real thumbnail is the hook frame:
  `thumb_t` 21.1 s = 1A with ×1,24,000 and 12.4 OLYMPIC POOLS landed; stage 4 decides on the render and LOOKS at the png),
  `pillar` **business**, `currency`, `airs`, YouTube chapters as `{"title", "line"}` (17, the first at line 1, the shortest
  11 s), `end_screen` {start 441.908, end 457.908, after line 93}, `lead` 0.4, `tail` 5.051 (set by `set_tail40.py`).
  Generator: `make_meta40.py` (re-run after any timing change).
- `photos.json` + `assets/`: **no photos** (Wikimedia answered 429 to every file; Openverse throttled for 22 h): the leads (the
  Amul plant at Anand CC BY-SA 3.0; the 1951 Delhi Milk Supply Scheme photos PD-India; buffaloes near Mehsana CC BY-SA 4.0; a rail
  milk wagon CC BY-SA 4.0; a village milk collection point CC BY-SA 4.0) are kept under `photo_leads_not_fetched` with labels;
  `recreations` R1 (1C) and R2 (1D). `credits.md` is a draft.
- `LAYOUT.md`: the world, the accent, the unit, the type, the geometry, the turns, the stations per chapter (a plan for II-VI
  with the open loops and callbacks), the finale and the end screen.
- `scene.py` (the scaffold, made from L039's: the look (wall-based, dark-ish, warm), the board (`items.OtlaBoard`), the dawn
  light (`DawnLight`), the caption mask (`BoardBand`, top 0.80), the U-slate payoffs (`PayoffSlate` + `Flash`;
  `F.PAYOFF_OVERRIDE` honoured), the J numerals (`NumeralLit`), the turns (down across the cart track at zoom 0.46),
  placeholders, the placeholder finale with the end-screen composition, a hidden frame-fixed `ctx.disclaimer`), `items.py`
  (this film's items; the docstring lists them), `probe_ch.py` (contact sheet per chapter; `L040_PROJECT=<dir>` probes a
  scratch copy), `fonts/` (LICENSES.txt), `credits.md` (draft).
- **Chapter I complete**: `chapters/ch01.py`, lines 1-23. See below.

### What chapter I contains (`chapters/ch01.py`, row 1, running RIGHT, stations 1A..1F at x = 0 ... 27,000)

- **1A (lines 1-5), frame 0** (zoom 0.899 drifting to 0.915): HOW DID / 250 LITRES A DAY / BECOME 3.1 CRORE? (Baloo head 150,
  the last line neel); JUNE 1948 · ≈ 250 L (fig 160) · A DAY · 2 VILLAGE SOCIETIES · KAIRA UNION · AMUL DAIRY · HISTORY PAGE;
  FY2025-26 pale with ?.? CRORE (spins until "three"); ONE big generic can in the `CanZoom` window (x - 150 .. x + 1,830) and
  the unit chit 1 CAN = 250 LITRES / THE WHOLE DAY OF JUNE 1948. Everything is on screen at t = 0. Line 2: from L(2) + 0.45 the
  window pulls back at TRUE SCALE (area at a pool's 2 m depth) through ×10 CANS, ×100 CANS, ×1,000 CANS (dashed outlines and
  one readout chit at the window's top left), the 10,000 cans of pool 1, the pool itself (stone coping, milk with a sheen,
  neel-and-white lane-rope floats, starting blocks), then all 12.4 pools (the 0.4 pool part-filled, the rest an empty tiled
  basin), ending at W(2, "three") + 0.25 when **3.1 CRORE** (neel, FY2025-26 · GCMMF · 5 APR 2026, LITRES EVERY DAY · 18 UNIONS)
  lands; TRUE SCALE · AREA AT A POOL'S 2 M DEPTH during the pull-back. Line 3 "lakh": **×1,24,000** (fig 190, neel) with (1.24
  LAKH TIMES). Line 4 "twelve": **12.4 OLYMPIC POOLS** and the pools' milk glows neel; 1 POOL = 10,000 CANS · OLYMPIC POOL · 50 ×
  25 × 2 M · 25 LAKH LITRES. Line 5 "strike": the 1948 can, a true-size neel speck on pool 1, is ringed with an arrow: THE 1948
  DAY / 1/10,000 OF ONE POOL; the question underlined.
- **1B (lines 6-9)**: NOT ONE HERO · MANY HANDS (ghost until "hero"); 26 lime hand prints pressed one by one from "took";
  a can, a fat-test bottle, a spanner, an aid crate and a buffalo light (with a ping) on "farmers", "testers", "engineers",
  "donors", "buffaloes" (no labels: rule 5). Right: three **sealed cans** (wire seal, lead seal, tags A B C; `ctx.loops`),
  each with its question chit appearing and lighting on its word: A SURPLUS MILK / WHY IT NEARLY SANK THE UNION / OPENED IN II
  ("sink"); B OWNERSHIP / WHOSE BRAND IS IT? / WHERE DO THE RUPEES GO? / OPENED IN III AND V ("brand") with AMUL BRAND: OVER
  ₹1 LAKH CRORE · FY2025-26 · GCMMF · 5 APR 2026; C LIMITS / WHERE THE COPIES STRUGGLED / OPENED IN VI ("everywhere").
- **1C (lines 10-13)** BOMBAY'S MILK · 1945 (on "Bombay"; BOMBAY MILK SCHEME · AMUL DAIRY · HISTORY PAGE): a schematic map on
  the clay: ANAND pin (KAIRA DISTRICT (KHEDA); lit on "Anand") and BOMBAY (NOW MUMBAI); the milk route draws on, milk drops
  flowing; **427 KM** on "four" (NOT TO SCALE). The chain: five village cans -> CONTRACTOR (on "contractors") -> MIDDLEMAN (on
  "middlemen") -> Anand; the POLSON chit (PRIVATE DAIRY · SINCE 1929) on "Polson". Line 13 "fixed": PRICE TO THE FARMER /
  **NOT FIXED**; R1, Amul Dairy's own line on a RECREATION card ("No one had taken the trouble to fix the price of milk to be
  paid to the producers."), its middle line marked.
- **1D (lines 14-16)**: the SAMARKHA VILLAGE pin with FRI 4 JAN 1946 (lit on "Samarkha"); the meeting: 16 lime hand prints
  pressed in a ring around a lime circle (from "Samarkha"; gone 0.8 s before "fifteen"); THE DEMAND / THEIR OWN
  CO-OPERATIVE (appears and lights on "demanded"); villages' cans -> the milk route -> a can at POLSON: the drops flow until
  "strike", then freeze and fade as a bamboo pole drops across the route; MILK STRIKE (neel); ?? DAYS waits from "strike".
  Line 16: 15 numbered day chits appear on "fifteen" (never before: the count is a figure) and flip to their dark side (a neel
  stroke) in a wave; **15 DAYS** lands; R2 on a RECREATION card ("The farmers called a
  'milk strike'. It lasted 15 days. Not a drop of milk was sold to the milk merchants."), lines 3-4 marked on "drop" /
  "merchants".
- **1E (lines 17-19)**: the chit THEIR DEMAND / A CO-OPERATIVE OF THEIR OWN is stamped **ACCEPTED** on "accepted" (BY THE MILK
  COMMISSIONER · AMUL DAIRY · HISTORY PAGE); THE KAIRA UNION lights on "registered", its chit REGISTERED / SAT 14 DEC 1946 /
  UNDER BOMBAY ACT VII OF 1925 appears and a second stamp REGISTERED presses on; line 19: TRIBHUVANDAS PATEL / FOUNDING
  CHAIRMAN · 1903–1994 (ROLE AND DATES ONLY); three cans wait bottom right.
- **1F (lines 20-23)**: JUNE 1948 (on "June"); ONE can (the unit) ringed, fed by two SOCIETY tin signs (dashed lines) on
  "village": ≈ 250 L A DAY / 2 VILLAGE SOCIETIES; DEC 1948 (on "end"): 20 cans arrive in a wave on "five" with **5,000 L A
  DAY** (and 20 CANS · AMUL DAIRY · HISTORY PAGE) and **432 FARMERS** on "four"; line 22 "Twenty": **×20** (neel) / IN ABOUT 6
  MONTHS; line 23: one more can and milk spills over it onto the clay; NEXT: II · TOO MUCH MILK on "problem" and the neel arrow
  out RIGHT; the station sinks back (Veil 0.30) at E(23) + 0.1. Last key E(23) - 0.15.
- Then scene.py's turn: the payoff is chalked onto U1 at E(23) + 0.30 (CLOSED I · THE MIDDLEMAN PROBLEM / A STRIKE, A UNION,
  ×20 BY DEC 1948 / FARMERS SELL TO THEIR OWN UNION, the last line neel), held, the camera glides down across the cart track to
  J2 (II · THE WINTER FLOOD · 1949–1955 · THE POWDER PLANT), whose numeral is repainted neel at L(24) - 0.30; chapter 2 lands on
  2A (a placeholder until stage 2).

### Checked (stage 1; final code, final timing, words.json)

- `out/contact_ch01.jpg` (frame 0 and a still per line at its landed moment, plus the turn at 99.0 s); `out/strips_ch01.jpg`
  (every move: 1A->1B, 1B->1C, 1C->1D, 1D->1E, 1E->1F (6 frames each), 1F->U1->cart track->J2->2A (8 frames) and the hook's
  pull-back inside 1A (8 frames): no empty frame - the rope coil, the drying cans and the hand-cart pass by; the turn shows the
  chalked payoff, the track and J2 with its numeral repainted); the 720p draft with the voice **`out/draft_ch01.mp4`** (0-100.5
  s, 397 s on 3 workers; 219 MB) and frames pulled from it at every hit word (`out/draft_ch01_frames.jpg`: every figure lands on
  its word; "?" before, never a value in between; the draft predates one tweak: 1D's meeting ring now fades 0.45 s earlier,
  before the day chits appear); `out/landcheck_ch01.jpg` (1080p crops just before / at / after 3.1 CRORE,
  ×1,24,000, 15 DAYS, 5,000 L A DAY, ×20: "?" -> the value, nothing between).
- `checks40.py films/L040_amul 0 100.5 0.25`: **0 findings** (no text closer than 5 % to a side or 7 % to the top in a hold,
  nothing readable under the 74 % line, no text under 20 px caps at 1080p, no overlaps). `make_beats.py`: **0 warnings**.
  `rule440.py films/L040_amul 1 23`: only the accepted exceptions (line 2 vs the frame-0 question's "250 LITRES A DAY"; line 16
  vs the R2 quote card). `facts.py`: every assert passes. The voice files' md5 match `voice_hash.txt`. The whole film builds and
  probes end to end (placeholders for II-VI; the placeholder finale parks the whole yard 6-54 % across from 441.9 s).
- Fixed after the passes: the pools first read as ruled notebook pages (now a stone coping, a milk sheen, neel-and-white
  lane-rope floats, starting blocks, an empty tiled basin for the 0.4 pool); the step labels sat on the milk (one readout chit
  at the window's top left now); the speck label collided with ×1,24,000 (the grid shrunk to 0.84 and lowered 60 px; the label
  above the grid); the frame-0 can was small (s0 1,350 -> 1,950 px/m); RecCards too short (the footer over the last line:
  `RecCard.need_h`) and their type 17 px (Rasa 64 -> 76); 1C's Kaira label ran under the chits and the chain chits were 14-15 px
  (re-laid: the chain as a column on the left, chits 640 wide, POLSON / PRICE chits 1,350 wide, KAIRA DISTRICT (KHEDA));
  1B's brand note ran off the right edge and its B chit sub was 17 px (two short subs); 1D's day chits showed the count 15
  before "fifteen" (they appear on the word now) and lines 14-15 were half empty (a ring of hand prints = the meeting, gone
  before the days are counted); 1E's ACCEPTED stamp covered the demand text (moved right) and its chits were blank before
  their words (they appear on their words); 1F's village-society signs were unreadable (bigger, "SOCIETY") and its grid
  collided with them (the 20 cans moved right of the one can); the clay was too orange (desaturated) and the indigo boards too
  bright (darkened); rule-5 and lint re-wordings (see Honesty rules).

### Unsure (stage 1)

- **No photos.** Wikimedia and Openverse refused this machine all day (429; Openverse "expected available in 80,710 s"). The
  world is drawn; the leads are in photos.json. A later stage may try once (the Amul plant at Anand would suit 2E or 5A, the
  buffaloes 2B); do not burn time on it.
- **Line 95 (the closing line)**: medium.en heard "3.1 crore litres of milk a day" exactly on the take audio, but "3.1ql of Nulka
  Day" on the split clip, and small.en "core leaders of Nokude". Whisper does not know "crore" well; the words are there, but
  stage 4 should listen once in the mix (with 2, 19, 34, 71).
- **"Amul" is spoken "Amool" in lines 34 and 71** (the respelling both models hear as Amul); elsewhere the plain spelling (one
  model sometimes writes AMOL / AMEL). Captions read "Amul" everywhere (`text`).
- **The hook's true-scale square of milk**: one can = 250 litres is a drawn unit (not a real can size; real cans are smaller):
  `F.UNIT_CAN_SUB` says "THE WHOLE DAY OF JUNE 1948" and the hook says TRUE SCALE · AREA AT A POOL'S 2 M DEPTH. At 360p the
  1,000-can block draws as a plain fill for a few frames (the cans are under 2.2 px); at 720p / 1080p they are discs.
- **Line 2's spoken words repeat the frame-0 question** ("litres a day"): accepted as the hook exception (as L039's line 4).
- **1C's POLSON and PRICE chits are laid out with their titles from arrival** (their subs light on "Polson" / "fixed"): titled,
  not blank, but they wait about 8 s.
- The map in 1C is schematic (NOT TO SCALE): Anand and Bombay only; no district outline (none was sourced).
- `pipeline/briefs/looks_used.txt` was NOT edited (pipeline is read-only): see the checklist line for the owner.

## The voice (Chatterbox; built, checked, lines 2, 32, 34, 59, 71, 95 re-voiced, FROZEN)

- **Chatterbox** (`films/_kit/voice.json`: exaggeration 0.5, cfg 0.5, temperature 0.7), lead 0.4 s, tail **5.051 s**
  (`meta.json`; set by `set_tail40.py` so the end screen is exactly the last 16.0 s from L(94) - 0.4 = 441.908 s), one take
  per chapter (each line voiced on its own, seed 1000 x id + attempt, joined with 0.65 s pauses), chapter pauses **2.8 s**
  (`gap_after` of lines 23, 38, 51, 68, 77), line 93's `gap_after` **3.0 s** (the finale's lift-off), breathing gaps
  0.35-0.8 s. Total **457.908 s (7:37.9)**.
- How it was built (all logged): the pronunciation test first (`name_test40.py`, `names.txt` / `names2.txt` / `names3.txt`,
  logs `scratchpad/L040/names/name_test*.log`; small.en + medium.en, beam 5): Amul, Anand, Polson, Tribhuvandas Patel,
  pasteurising, UNICEF, Colombo Plan, F A O, milksheds, lakh, crore rupees, solids other than fat heard right; "Samarkha" heard
  "Samarka" (accepted); "Kaira" heard "Kyra" (medium) / "Cairo" (small) (accepted: KAI-ra; "Kayra" was worse); "Kurien" heard
  "Kurian" (medium) / "Korean" (small) (accepted; "Koorien" garbled); **"Dalaya" heard "DeLea" by both -> spoken "Duh-laa-ya"**
  (heard "de la Aya" / "Dulaalaya": duh-LAA-ya). Then `tools/film_build.sh films/L040_amul voice` voiced all 95 lines in one run
  (15:53-16:48 UTC, 55 min: lines with names were retried up to 4 times; `audio/chatterbox.log`, build log
  `scratchpad/L040/voice_build.log`; split_takes flagged 0 lines). Then **medium.en, beam 5, on ALL 95 lines**
  (`audio/voice_check_medium.json`, `scratchpad/L040/medium.log`; Whisper loaded from soundfile as a numpy array).
- **Fixed after the checks** (`splice40.py`, one line at a time, `REQUIRE=` a word both models must hear; KEEP_TAKES=1 re-splits
  between lines of one take; chains `splice_chain*.sh`, logs `scratchpad/L040/splice_chain*.log`; the first takes are in
  `scratchpad/L040/takes_v1/`): **2** "three point one crore litres" heard "core liters" (small) / "QL" (medium): re-voiced
  (attempt 1: "3.1 crore liters" by both; medium writes Amul as "AMOL"); **32** "fifty lakh rupee plant" heard "ruby" by both:
  re-voiced (both "50 lakh rupee plant"); **34** "Amul says" heard "Amel / Amal says" by both in every seed -> spoken **"Amool"**
  (names3: "Amool" / "Uh-mool" heard "Amul" by both) -> both "Amul says" (on the split clip medium hears "A mole says": the
  same sounds); **59** "Kurien's rule" heard "Kudian's" by both -> small "Korean's", medium "Kurian's" (as lines 24, 37, 47);
  **71** "the Amul brand" heard "Amel brand" by both -> spoken **"Amool"** -> both "Amul brand ... one lakh crore rupees";
  **95** "three point one crore litres a day" heard "core leaders" / "Qa" by both -> **re-worded "... 3.1 crore litres of
  milk a day ..."** (text and spoken; line 72's wording, which medium hears exactly) and chosen by medium.en (`CHOOSE=medium`:
  medium 1.00 on the take audio; small "core leaders of Nokude"; on the split clip medium hears "3.1ql of Nulka Day"). Then
  `set_tail40.py`, `KEEP_TAKES=1 ... voice`, `word_times.py`, medium.en on 2, 32, 34, 59, 71, 95 again (merged).
- **Accepted** (the remaining differences; small.en mean 0.951, medium.en mean 0.945): number formats ("1,24,000",
  "On 4 January 1946", "₹73,450" (70, medium drops "crore"; small hears it), "21.2 million tons"); "liters" / "tons" spellings;
  "farmer's / farmers" apostrophes (5, 17); "Kyra / Khyra / Kyrie" for Kaira (11, 18); "Samarka" (14); "Tripu Vanda's /
  Dripuvandas" for Tribhuvandas (19: the syllables are there; the name test heard it exact); "Dula Alayah / Dulaalaya" (31: the
  respelling's sounds); "Kurian / Korean" (24, 37, 47, 59, 85, 88); "AMOL / AMEL" in one model for Amul (2, 36, 69); "lakh core
  / lack core" (8) and "36 loch / lock farmers" (49: "laakh"); one-model slips: 9 "if it were TIR" (medium; small exact), 11
  "The mill came" (medium), 40 "pours nook" (medium), 42 "Milkport" (milk poured), 64 "note producer" (medium), 72
  "correlators" (small; medium exact); both: 58 "and 18 milksheds" (for "in"), 79 "the union sold as one" (for "the unions":
  the captions read "unions"). **Stage 4 should listen once to lines 2, 19, 34, 71 and 95 in the mix** (95 is the closing line).
- **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice` (except
  with `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move. (`hero` / `typed` may
  be edited; then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L040_amul`.)
  md5 of the frozen files: `tools/long_film/L040/voice_hash.txt`; a copy of the frozen script.json:
  `tools/long_film/L040/script_frozen.json`.
- `audio/voice_check.json` (small.en, all 95, the re-voiced lines merged) and `audio/voice_check_medium.json` (medium.en, all
  95, the re-voiced lines re-checked and merged) are complete; `audio/words.json` is written. **Commit** `audio/takes/*.wav`,
  `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and `fonts/` with the film (the
  owner's job).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I The middleman problem (with the hook) | `chapters/ch01.py` | 1-23 | 0.40 | 96.76 | 96.4 s | 309 | row 1 (y 0), right | BUILT (stage 1) |
| 2 II The winter flood | `chapters/ch02.py` | 24-38 | 99.56 | 165.84 | 66.3 s | 214 | row 2 (y 3,000), left | placeholder (stage 2) |
| 3 III The Anand pattern | `chapters/ch03.py` | 39-51 | 168.65 | 229.65 | 61.0 s | 193 | row 3 (y 6,000), right | placeholder (stage 2) |
| 4 IV Operation Flood | `chapters/ch04.py` | 52-68 | 232.45 | 312.92 | 80.5 s | 251 | row 4 (y 9,000), left | placeholder (stage 3) |
| 5 V Amul today | `chapters/ch05.py` | 69-77 | 315.71 | 361.04 | 45.3 s | 141 | row 5 (y 12,000), right | placeholder (stage 3) |
| 6 VI Why it worked, and its limits | `chapters/ch06.py` | 78-93 | 363.84 | 439.31 | 75.5 s | 228 | row 6 (y 15,000), left | placeholder (stage 4) |
| Finale | `chapters/finale.py` | 94-95 | 442.31 | 452.86 | 10.5 s + 5.05 s tail (end 457.91) | 38 | U6, then the lift-off to the whole yard | placeholder (stage 4) |

Total 457.908 s (7:37.9), 1,374 spoken words, 95 lines; end screen 441.908-457.908.
Word balance per stage: stage 1 (lines 1-23) 309 words / 96.4 s; stage 2 (24-51) 407 / 130.1 s; stage 3 (52-77) 392 / 128.6 s;
stage 4 (78-95) 266 / 89.0 s + the sound, render and pipeline work (the brief's guide: about 300 / 380 / 380 / 300). Pauses
between chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`.

## What stages 2-4 must know

- **The voice is final** (see "The voice"). Timing: `ctx.L(i)` / `ctx.E(i)` / `ctx.W(i, word)` (words.json; a case-insensitive
  SUBSTRING of the SPOKEN text: check the word is not inside an earlier word, e.g. "one" in "nineteen forty-one", "four" in
  "fourteenth"; "Dalaya" is spoken "Duh-laa-ya"; use `nth=` for a repeat). The turn lands on chapter n's J board at L(first) -
  0.45; the chapter's first key is due at L(first) + 0.35 .. 0.55 on station A (even chapters: x = 27,000, travelling LEFT).
- **Rows go DOWN** (y = (ch - 1) x 3,000). Even chapters travel LEFT (station A at x = 27,000; arrows out point left).
- **The cart track is the bottom of the frame** (the clay ends at y + 960): nothing readable below y + 759 (the 74 % line at the
  hold zoom 0.9105); content x ± 1,830, y - 800 .. y + 780 (top 7 %); keep camera centres within about ± 40 of the station
  (move the light with `light=` instead).
- **No station may arrive half-empty or show a blank card**: lay every station out on arrival (objects, ghost Paint labels
  without figures, sealed cans) and light things on their words. **A label that carries a figure is never readable before
  its word** (`Chit` subs, `Paint(lit_t=)` without ghost, `ctx.Land(..., spin_from=)`). A chit whose subs carry figures
  appears on its word (`t_in = lit_t - 0.3`), so no blank chit shows. Never draw empty can slots for a count that lands
  later.
- **One unit, one scale**: ONE CAN = 250 LITRES (`F.UNIT_CAN`, `CanGrid`, `draw_can`) and ONE POOL = 10,000 CANS (`F.UNIT_POOL`,
  `CanZoom._pool` draws one pool; reuse it for 5B's 12.4 pools and 5D). Say the unit on every station that counts milk. National
  milk is in TONNES (bars, `F.SRC_BAHS`), never cans, except the one COMPUTED share line (5D, approximate). Neel = the key
  figure / the mark; nothing else is coloured for meaning.
- **Build stations from physical objects that move and change** (cans arriving, sealed cans opened, routes that flow and
  stop, sacks and drums that are sold, crates that open, a dryer that swallows the winter pile, glasses that fill to scale, a
  pyramid of real counts, a bar of 100 with 80 lit); chits only for labels and sources.
- **Callbacks set up in chapter I**: (a) **1B's sealed cans** (`ctx.loops`, A B C): answer A in **2F**, B in **3D** (part 1) and
  **5C** (part 2), C in **6C**, each with a NEW `items.SealedCan(x, y, 150, t_in, "A", lit_t=t, open_t=t_answer)` whose wire is
  cut and lid slid off on the answer, ringed; 1B's three stay sealed (stage 4 may open them in the whole-yard view). (b) **1A's
  one can and 12.4 pools** (`CanZoom`; the speck): 5B ("3.1 crore litres a day" = 12.4 pools again) and the finale (the one can
  beside the pools, "1948: two villages" / "today: about 18,600"). (c) **1C's chain** (villages -> contractor -> middleman ->
  Polson): 6A redraws it without the middlemen. (d) **1F's spill** (too much milk): 2B's winter pile overflows the same way.
  (e) **1D's stopped route**: 4C's milk routes to the four metros flow.
- **CARE per chapter**: II (Kurien by role and dates, no honorific; Dalaya by role; "Amul says" for first in the world; no
  ceremony; the name AMUL as a word, never the logo); III (NDDB's and Kurien's words; real counts dated; areas NOT to scale,
  said so; averages COMPUTED); IV (nobody named for 1964; EEC/WFP gift labelled; tonnes not litres; availability vs
  consumption; World Bank's words "under 1% ... over 4%"); V (every figure with `F.SRC_FY26`; two sales measures, two labels;
  the 80% attributed, `F.SRC_80`, "not an audit"; COMPUTED 15x and 1-in-20; no profit, no per-farmer income, no Short
  drawings); VI (each limit attributed and dated; 2006: only the dated facts; Dec 2026: one union, one month, as reported;
  `F.EDUCATION` + `F.NOT_LISTED` in the world; lessons general, not advice).
- **Sizes** that read (world px at the hold zoom 0.9105; 1 world px ≈ 0.455 px at 1080p): headings (Baloo head) 110-150; hero
  figures (fig) 130-260; labels (condb) 70-96; notes 66-72 (Hind ≥ 66 = 20 px caps; checks40 flags under); RecCard size 76
  (Rasa caps 0.58: 76 = 20 px); chit subs ≥ 70 (a chit shrinks a long line to fit: make it wider or split the line).
- **Photos**: none (see `photos.json` `photo_leads_not_fetched`). If a later stage gets one, place it with
  `engine.Print("P01", x, y, w, rot, t_in, pin=False, sfx=False)` and a credit line beside it (66-72, e.g. "PHOTO: NOTNARAYAN ·
  CC BY-SA 3.0 · 2009"), add it to photos.json and credits.md. Never a person as the subject; no logo as the hero.
- **Sound** (stage 4): items cue their own sounds (`CanGrid` "ticks" (cans set down), `SealedCan` "pop" / "snip" + "slide",
  `Chit` / `Pin` / `Ping` / `NumeralLit` "pop", `RubberStamp` "stamp" (+ a small shake), `MilkRoute` / `Spill` "slide",
  `Barrier` "impact", `DayChits` / `HandPrints` "tick", `RecCard` "pencil", `PayoffSlate` "pencil" (chalk), `Flash` "stamp").
  Good fits for this world: a village at first light (birds, a far cow bell, a cycle bell, a hand pump), cans set down on
  clay, chalk on a slate, a rubber stamp, paper chits; no cash-register ding, no siren.
- **The end screen**: `meta.json` `end_screen` {start = L(94) - 0.4, end = start + 16.0}; the placeholder finale already parks
  the whole yard 6-54 % across, above the captions (the right 40 % is the dark earth). Keep any frame-fixed overlay
  (`ctx.disclaimer`, hidden so far) and every closing text left of about 54 % then.

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six stations over a TO BUILD line), so the film always builds. Copy the shape
of `chapters/ch01.py` (one block per station, A ... F, each ending with its camera keys (`hold()`)). `ctx.Land(...)` RETURNS
a Num; wrap it in `add(...)`.

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) - 0.3, E(last) + 0.4]`. Items may appear up to 0.8 s
   before `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there.** First key at
   `L(first) + 0.35 .. 0.55`, last key at `E(last) - 0.15`. Chapter 6 ends on its last station at `E(93) - 0.15`; the finale
   owns everything after.
2. **Own stations only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1830`, `y - 800 ..
   y + 780`. Do not draw on the J boards / U slates. End the chapter with a neel `Arrow` out of station F in `ctx.along(n)`
   and a `Veil(ctx.board, ..., strength=0.30)`.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when facts.py asserts it: add the assert in a NEW block at the END of facts.py, above the "later stages"
   line, with insert_block40_sN.py; scan for names already bound first). **A fact lands at once**; never a rolling number.
4. **Honesty labels and CARE rules** above. Recreations go in `photos.json` `recreations` (R3 ...).
5. **Show a phrase one way** (`rule440.py PROJECT first last`; `make_beats.py`).
6. **One accent: NEEL** (`ACC` type and marks on the clay, `ACC_LT` fills, `ACC_DK` type on chits / paper). `FINK` lime-white
   type, `FMUTE` notes, `GHOST` unlit, `INK` / `MUTE` on chits.
7. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New
   reusable items go at the END of `items.py` (add a line to its docstring).

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`) |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once (font fig by default; returns the Num: add it) |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.ulabel(ch)` its U slate, `ctx.jlabel(ch)` its J board, `ctx.along(ch)` the direction, `ctx.row_y(ch)`, `ctx.wood_y(ch)` (the cart track) |
| `ctx.frame(t, x, y, w=3660, h=1580, zoom=None, rot=0, strength=0.22, radius=None, light=None)` | camera + light key framing a block (its centre 42 % down); returns the zoom; ch01 uses zoom 0.9105 |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down |
| `ctx.head(text, x, y, t, size=118)`, `ctx.note(text, x, y, t, size=80)` | a heading lime-painted on the clay (`Paint`); a small note (condb) |
| `ctx.loops` | 1B's three `SealedCan`s (A, B, C) |
| `ctx.F`, `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.FINK`, `ctx.FMUTE`, `ctx.ACC`, `ctx.ACC_DK`, `ctx.ACC_LT`, `ctx.GHOST`, `ctx.CARD`, `ctx.BRASS` | facts and colours (more in items.py) |
| `ctx.board`, `ctx.band`, `ctx.disclaimer`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.OtlaBoard`; `Veil(ctx.board, x0, y0, x1, y1, t, strength=)`), the caption mask, the hidden honesty line, the payoffs (`PayoffSlate`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(93) + 0.1`) |

Items (items.py docstring): `OtlaBoard`, `DawnLight`, `clay_tex`, `track_tex`, `slate_tex`, `tin_tex`, `brush_tex`,
`leaf_tex`, `draw_can`, `CanGrid` (keys, `xy(i)`), `CanZoom` (`s_at`, `to_world`, `speck_xy`, `pool_rect`, `grid_rect`,
`_pool`), `SealedCan` (`open_t`), `draw_chit`, `Chit`, `Paint`, `LitTxt`, `RecCard` (`need_h`), `HandPrints`, `Buffalo`,
`TestBottle`, `Spanner`, `AidCrate`, `MilkRoute` (`stop_t`, `go_t`, `at(d)`), `Pin`, `Barrier`, `DayChits`, `RubberStamp`,
`Spill`, `TinSign`, `Disclaimer`; from L039 / L038: `Rule`, `Arrow`, `Bracket`, `Ring`, `Ping`, `wrap_words`, `BoardBand`,
`Veil`, `Flash`, `PayoffSlate`, `NumeralLit`, `type_fade`. (ch01.py also has a tiny local `_Can`: one can with `lit_t`.)

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L040_amul/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L040_amul/probe_ch.py 2 --extra 120.5,130    # add in-between moments
python3 films/L040_amul/probe_ch.py 0 --times 101,102.5 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L040_amul/probe_ch.py 7                      # the finale (lines 94-95 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L040_amul --t0 T0 --t1 T1 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
python3 /tmp/claude-0/s/304593061043/scratchpad/L040/tools/checks40.py films/L040_amul T0 T1 0.25   # layout checks
python3 /tmp/claude-0/s/304593061043/scratchpad/L040/tools/rule440.py films/L040_amul FIRST LAST   # rule 5
python3 /tmp/claude-0/s/304593061043/scratchpad/L040/tools/strips.py films/L040_amul OUT.jpg t0:t1:6 ...
python3 /tmp/claude-0/s/304593061043/scratchpad/L040/tools/sheet40.py films/L040_amul OUT.jpg t1,t2,... 2   # 1080p sheet
python3 /tmp/claude-0/s/304593061043/scratchpad/L040/tools/frames.py out/draft_ch02.mp4 OUT.jpg t1,t2,... 5 "labels|..."
python3 /tmp/claude-0/s/304593061043/scratchpad/L040/tools/landcheck35.py films/L040_amul OUT.jpg t:x0,y0,x1,y1 ...
```
A probe sheet takes about 20-60 s; checks40 over a 100 s chapter a few seconds (no rendering). render.py leaves `out/chunks/`:
delete it; keep 8 GB free. `L040_PROJECT=<dir>` makes probe_ch.py probe a scratch copy (`make_est40.py` builds one with
symlinks and an estimated timing).

## Helper scripts

Scratch: `/tmp/claude-0/s/304593061043/scratchpad/L040/tools/`; durable copy with a README: `tools/long_film/L040/` (copy it back
to the scratchpad if the scratchpad is gone: `*.py` -> `scratchpad/L040/tools`, `facts/` -> `scratchpad/L040/facts`,
`names*.txt` / `script_voiced.json` / `script_frozen.json` / `voice_hash.txt` -> `scratchpad/L040/`). Stage 1 wrote:
`make_script40.py` (text / spoken / gap: do NOT re-run), `heroes40.py` (hero / typed / fact_notes; asserts the voice fields
against `script_voiced.json`), `assemble_facts40.py` (built facts.py: do NOT re-run once a later block exists),
`make_meta40.py` (meta.json + the description measured as upload.py builds it), `set_tail40.py`, `chtable40.py`,
`make_est40.py`, `name_test40.py` (+ `names.txt`, `names2.txt`), `conv_scene.py` (+ `scene_doc.txt`), `checks40.py` +
`checks_lib.py` (L040 cap heights), `rule440.py`, `splice40.py` (re-voice ONE line and splice it in; ALWAYS pass
`REQUIRE=<word>`; `REQUIRE="a|b"` accepts either), `medium_check.py`, `sheet40.py`, `still40.py`, `strips.py`, `frames.py`,
`measure_desc40.py`; generic copies from L035-L039: `line_retest35.py`, `merge_vc.py`, `word_mask35.py`, `landcheck35.py`,
`times35.py`, `endcheck35.py`. Later stages: copy L039's `insert_block39_s2.py` as `insert_block40_sN.py` with the previous
stage's facts.py md5 as the protected base, and `heroes40.py` as `heroes40_sN.py`.

## Known quirks and traps

- Fonts: `fig` / `head` Baloo Bhai 2 (caps 0.61 / 0.63; ₹ ≈ × · – → ½ ⅓), `cond` / `condb` / `label` Hind Vadodara (caps
  0.67; ₹ ≈ × · – ½; NO → ⅓: write "TO"; about 0.63 em a capital: measure with `kit.text_width`), `serif` Rasa (caps 0.58: use
  76+ for 20 px caps). Arrows: `items.Arrow`.
- The look is dark-ish (lime-white type on warm brown clay): `Txt` shadows are off (kit style "wall", overridden in
  scene.py); `Veil` redraws the clay (not a dark shade).
- `Chit(x, y, ...)`: (x, y) is the chit's LEFT-CENTRE; a pebble sits on its top edge. A chit's height must hold title x 0.70 +
  subs x 1.30 + margins; a long sub shrinks to fit the width (checks40 then flags SMALL): widen it or shorten it.
- `checks40` counts a `Paint` with `lit_t` (and no ghost) as visible from its `t_in`: give a label whose place is shared
  earlier `t_in = lit_t - 0.3` (1A's ×1,24,000 and 12.4 OLYMPIC POOLS).
- `CanZoom` draws its own internal camera (keys of world px per metre, log-eased); the 10,000 cans of pool 1 are drawn one by
  one only while each is ≥ 2.2 px on screen, then as a fill; the step readout chit sits at the window's top left.
- `RecCard.need_h(n, size)` gives the card height for n lines (header + footer); a card shorter than that lets the footer
  overlap the last line.
- `CanGrid`: keys [(t, n)]: the first key is the count shown from that time; later keys add cans in a wave (`wave` s). The figure
  beside a grid is NOT part of the item: add a `ctx.Land`.
- `OtlaBoard` caches a far view below zoom 0.09.
- A render worker re-loads scene.py, the chapters, items.py and facts.py for every chunk: never leave a half-written file in
  the film folder while a render runs.
- make_beats' chronology lint reads ANY 4-digit 1000-2099 number in `text` as a year ("FY2025-26" is not read; "2025-26" is
  read as 2025). Its rule-5 check is a SUBSTRING test of typed phrases (3+ words) against the caption text: "3.1 CRORE L" was
  flagged inside "3.1 crore litres".
- `nohup setsid CMD &` prints "Done" at once (setsid forks): check with `pgrep -fa`.
- Wikimedia (upload.wikimedia.org) and Openverse refused this machine on 31 Dec 2026 (429): do not burn time on them.
- The Chatterbox build took 55 min for 95 lines (lines with names were retried up to 4 times): run the voicing alone.

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the voice
      (built, checked with small.en and medium.en, lines 2, 32, 34, 59, 71, 95 re-voiced, FROZEN), meta.json, photos.json (no photos: leads kept) +
      credits.md (draft), LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py), chapter I built, probed, checked (checks40
      0 findings, rule440 only the accepted exceptions), stripped, 720p draft with its frames sheet; helper scripts in
      `tools/long_film/L040/`.
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and
      `fonts/` with the film (the owner's job: this stage does not commit or push).
- [ ] Stage 2: chapters II-III (`ch02.py`, `ch03.py`; lines 24-51); OPEN QUESTION A answered (2F), B part 1 (3D).
- [ ] Stage 3: chapters IV-V (`ch04.py`, `ch05.py`; lines 52-77); B part 2 (5C).
- [ ] Stage 4: chapter VI (`ch06.py`, lines 78-93; C in 6C) and the finale (`chapters/finale.py`, 94-95), continuity, sound,
      the full render, thumbnail, pipeline files.
- [ ] The owner: listen once, commit, upload / schedule (Fri 5 Feb 2027, 23:30 IST = 2027-02-05T18:00:00Z); set the 098_amul
      Short's "Related video" to this film once public (Studio only); add THE OTLA AT DAWN to `pipeline/briefs/looks_used.txt`
      (pipeline is read-only for film stages): "THE OTLA AT DAWN: a Gujarati village milk society's yard from above at first
      light, lipan clay platforms with lime borders, cart tracks, generic aluminium cans (1 can = 250 L; 1 pool = 10,000 cans),
      indigo tin boards, slates, neem shadows, neel (L040)".

