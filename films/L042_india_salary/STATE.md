# L042_india_salary: build state (read this first, then LAYOUT.md)

STATE: STAGE 1 DONE (1 Jan 2027 UTC). Stage 1 built the facts (MODEL BLOCK verbatim + FILM BLOCK, every assert passes), the
script (lint 0 warnings), the voice (Chatterbox; built, checked with small.en and medium.en, lines 21, 27, 43, 50, 53, 54 re-voiced, FROZEN), meta.json,
the photo (P01 a market in India, CC BY 2.0; planned for VI), the look and LAYOUT.md, the scaffold (scene.py, items.py,
probe_ch.py) and chapter I (with the hook) to the full standard, with self-review (probe sheet, strips, a 720p draft, checks).
Nothing is uploaded, scheduled, committed or pushed.

Long cinematic film, 1920x1080, **7:41.8 (461.828 s)**, 95 lines, **1,364 spoken words** (`split()` of `spoken`), 6 takes (= the 6
chapters; lines 93-95, the finale, are inside take 6). **"Average Salary in India: ₹22,699 a Month. Who Earns It?"** (55
characters; the research's TITLE_IDEA: the searched phrase "Average Salary in India" first, the number answer in the title
(analytics: search is 35% of views; question-style money titles and India topics get found); the curiosity gap "Who earns
it?" is paid at once by the hook (fewer than one in four workers has a regular wage or salaried job: 23.6%) and again by II
(even among the salaried, an average is lifted by a few); true as stated (₹22,699 is PLFS 2025's average monthly earnings of
regular wage/salaried employees); `title_alternates` in meta.json keep the research's four). Airs **Wed 10 Feb 2027, 23:30 IST**
(= 2027-02-10T18:00:00Z). A NEW topic, pillar **earn_more**, currency INR (lakh / crore), India first. Facts ONLY from the
verified research of 31 Dec 2026 (`pipeline/specs/L042_india_salary_research.py`, `..._sources.md`): no new research. Related
films (no repeats): 090_real_hourly_wage, 136_salary_negotiation_66, 149_degree_earnings_774, 108_side_income (Shorts, mostly
US: no $ figure, no "real hourly wage" device, no negotiation advice, no degree-premium figure here); L037_retirement_number
(used PLFS 2023-24's 53.4%: this film uses 51.7%, PLFS 2025, with its year). Built in 4 stages: stage 1 (this) facts, script,
voice, metadata, photos, layout, scaffold and chapter I; stage 2 chapters II-III; stage 3 IV-V; stage 4 VI, the finale,
continuity, sound, the full render, thumbnail and pipeline files.

## CARE RULES (every stage, every frame; from the research file's CARE / LEFT_OUT sections and the brief)

- **NO ADVICE AS INSTRUCTIONS.** Never "switch jobs", "learn X", "negotiate", "move to a city"; no employer, course, college,
  app, job portal or platform named. VI offers questions and habits only (the voice says "Not advice", and the habits are
  gerunds: "comparing ...", "counting ...", "checking ..."). On screen: `F.EDUCATION` ("FOR EDUCATION ONLY · NOT FINANCIAL OR
  CAREER ADVICE") is FIXED IN THE FRAME (top right, `ctx.disclaimer`, scene.py) from L(3) to the finale's start
  (`ctx.t_final`); keep station content out of the top 7 %; it is OFF for the end screen (stage 4: closing rows in the world,
  left of 54 %).
- **NO POLITICS.** "The government", "the statistics ministry", "the Income Tax Department", with dates; no minister, party,
  credit or blame; PIB praise lines ("policies", "reforms", the 64.33 crore employment line) are never quoted; the WIL paper's
  "Billionaire Raj" framing and proposals are out (its figures are used as numbers only).
- **NO SHAMING.** Of low earners, casual or unpaid family workers, women, any state, caste, religion or occupation. Gaps are
  data with source and year. No "poor Indians" framing; no state rankings (state tables are out). People are painted
  pictograms, never caricatures.
- **EVERY MEASURE LABELLED, NEVER MIXED IN ONE LINE.** Three units, three panels: salaried = wage/salary for the PRECEDING
  CALENDAR MONTH (`F.MEASURE["sal"]` "₹ / MONTH"); self-employed = GROSS earnings in the LAST 30 DAYS ("₹ GROSS / 30 DAYS", zero
  or not-reported excluded); casual = earnings PER DAY WORKED ("₹ / DAY WORKED", works other than public works, the REVISED
  table: ₹453 / men 489 / women 324; never the first-edition 455 / 315). Never added, averaged, converted or put on one axis
  (1E says so on screen). Worker shares = usual status (PLFS annual); quarterly bulletin shares (CWS) are a different measure:
  better not shown. WIL = pre-tax income per ADULT per YEAR, a research estimate, NOT salary (`F.RESEARCH`, `F.NOT_SALARY`).
  ITR = returns filed; most workers never file. Average vs median said every time (MoSPI publishes NO median; the only READ
  median is WIL's). Nominal unless "in 2025 prices" (COMPUTED with MoSPI's CPI, 2012 = 100, calendar averages).
- **COMPARABILITY.** MoSPI: the 2025 estimates "may not be strictly comparable" with earlier results (new design): any 2024 ->
  2025 change carries `F.NOT_COMPARABLE`; the clean like-for-like span is 2022 -> 2024. 2017-18 figures exist only separately
  for rural and urban (no combined column).
- **THE GENDER GAP, HONESTLY** (IV): a gap between group averages across different jobs, places and hours, NOT "equal work, less
  pay" (the voice says "So it does not show unequal pay for the same work"); hours: men in salaried jobs reported 7.9 more hours a
  week (50.8 vs 42.9); per hour roughly 90 per 100 (COMPUTED, rough: different questions). Self-employment's 36 per 100 includes
  much small, part-time own-account work (screen only if shown).
- **COMPUTED labels** on every derived figure (real growth, ratios, workers per figure, 62 lakh, ₹2,72,388 a year if shown, 4.4×,
  19×, 2.2×, 1.47×, 4.1×, 76 per 100, 21,889 in 2025 prices).
- **DATA QUALITY, SAID ONCE** (line 30: self-reported; "may be subject to high sampling fluctuations"). WID's transparency index
  4/20 may appear on screen with its source (optional).
- **THE DATE RULE (strict): every "today" figure carries its date and source ON SCREEN**: `F.SRC_PLFS` ("PLFS 2025 · JAN-DEC 2025
  · RELEASED 27 MAR 2026"; casual wages also `F.SRC_PLFS_REV` / "REVISED TABLE, 29 MAY 2026"), `F.SRC_WIL` ("WORLD INEQUALITY LAB ·
  2022-23 · PUBLISHED MAR 2024"), `F.SRC_WIR`, `F.SRC_ITR` ("INCOME TAX DEPT · AY 2021-22 · RELEASED OCT 2023"), `F.SRC_CRORE`
  ("INCOME TAX DEPT · AY 2023-24 · TO 31 DEC 2023"), `F.SRC_TAX` ("TAX YEARS 2025-26 AND 2026-27 · NEW REGIME"), `F.SRC_CODES`
  ("CODE ON WAGES · IN FORCE 21 NOV 2025"), `F.SRC_RULES` ("FLOOR-WAGE METHOD · RULES OF 8 MAY 2026"), `F.SRC_NFLMW` ("NON-STATUTORY ·
  AS STATED MARCH 2021"), `F.SRC_CPI`, `F.SRC_ILO`, `F.SRC_OLD`. TIME_SENSITIVE: the Union Budget 2027-28 is due about 1 Feb 2027
  (nine days before airing) and may change the ₹12 lakh limit; a floor-wage amount may be notified; so **the voice never says
  "today / now / currently / this year" about a tax rule or an earnings figure** (checked: it says "the latest annual Periodic
  Labour Force Survey: January to December 2025, released in March 2026" (line 2) and "under the rules for the tax years 2025-26
  and 2026-27" (line 75); never "July 2024 to June 2025"; the floor wage: "the Code on Wages also requires a national floor wage;
  later rules set the method for fixing it" (line 65)). The voice is frozen.
- **PHOTOS:** no identifiable private person as the subject, no child at work, no politician, no logo, no ad; office_workers_desks
  (Vilnius) and construction_worker_welding are never presented as India; infosys_pyramid_bangalore is avoided.

## Honesty rules (screen)

- **Facts land at once** (the `Land` rule): `ctx.Land(...)` / ch01's `land()` (no roll; `q_from=` shows "?" for each digit
  until the word), a lit `Inlay(lit_t=...)` (hidden until its word; `ghost=True` only for labels WITHOUT figures), `PaintBlock` +
  Land for key figures (the yellow block rolls on just before, the figure shows "?" until its word). Figures never roll; pictures
  (figures filling, lanes filling, dials swinging, blocks sliding) move. Frame 0's ₹22,699 / A MONTH is the one exception: it IS
  the hook (the voice says it in line 1). Tickets print their questions pale from arrival (no figures in them) and light on their
  line (no blank card).
- **Rule 5 (show a phrase one way)**: no on-screen string repeats 3+ consecutive words of the line being spoken (`rule442.py`;
  `make_beats.py` checks typed phrases of 3+ words against the caption text). Quotes on RECREATION cards are the accepted
  exception. Planned short labels where the voice says the full phrase: "PLFS 2025 · JAN-DEC 2025" (voice "January to December
  2025"); "23.6% OF WORKERS" (voice "fewer than one in four"); "OWN ACCOUNT, EMPLOYERS" (voice "work on their own account or employ
  others"); "PRECEDING CALENDAR MONTH" (voice "the last calendar month's pay"); "EACH DAY WORKED" and "₹ / DAY WORKED" (voice "per
  day worked" in line 19 and "a day worked" in line 94: never type "PER DAY WORKED" or "A DAY WORKED"); "NO SUM · NO AVERAGE · NO
  SHARED SCALE" (voice "added, averaged, or put on one scale"); tickets "TYPICAL, OR LIFTED?" / "REAL, AFTER PRICES?" (voice "is the
  average typical?" / "did it beat prices?"). Watch in later lines: "may be subject to high sampling fluctuations" (RECREATION
  only), "the earner in the middle", "income per adult, before tax", "one would have to be at nearly the 90th percentile"
  (RECREATION only), "real wages of regular workers either remained stagnant or declined" (RECREATION only), "may not be strictly
  comparable" (line 47: show `F.NOT_COMPARABLE` after the line, or reword the screen label in a later block), "no written job
  contract", "not eligible for paid leave", "appointment letters", "national floor wage", "gross total income", "the taxable limit",
  "the new regime", "the salaried average", "the same kind of work", "the consumer price index", "a fall in real terms".
- **Chronology lint** (make_beats reads any 4-digit 1000-2099 number in `text` as a year; take 1 is exempt): after take 1 the years
  in `text` only move forward: II 2022 (line 32); III 2022, 2024, 2025, 2025 (lines 41-48, 53); IV 2025 (62, 64); V 2025, 2026
  (75); VI none. The ITR years, the rules of 8 May 2026 and the six-year quarters are ON SCREEN only. The voice is frozen anyway.
- Honesty labels in facts.py: `F.EDUCATION`, `F.COMPUTED`, `F.ILLUSTRATION`, `F.RECREATION`, `F.SELF_REPORTED`, `F.ROUNDED`,
  `F.NOT_COMPARABLE`, `F.RESEARCH`, `F.NOT_SALARY`, `F.SAMPLING` (MoSPI's words, RECREATION only). Recreations go in photos.json
  `recreations` (none in chapter I).

## The look (details in LAYOUT.md)

**THE PLATFORMS AT 7:40.** A suburban railway station from straight above in low morning sun: six long island platforms of
weathered grey cement tiles (one per chapter; rows go DOWN; odd rows run right, even rows left), each edged by a coping band, a
white edge line and a mustard tactile strip; the track between them (ballast, concrete sleepers, bright rails) under the burned
captions; a steel footbridge across the track at each row's end (the turn walks over it); painted markings carry the data
(boarding squares with simple standing figures, queue lanes, white paint type, key figures in black on yellow painted blocks);
a bench, a water cooler, a parcel handcart, newspaper bundles, red fire buckets and the canopy's pillars (long cool shadows)
between the stations; a blue enamel platform board (J: the chapter; the numeral lights yellow) at each row's start and a black
train-indicator board (U: the payoff slides in as tin plates) at its end. **THE UNIT: ONE FIGURE = 1 IN 100 WORKERS** (≈ 62 lakh
people, COMPUTED); figures painted in their world's colour: **SALARIED blue, SELF-EMPLOYED terracotta (unpaid helpers paler),
CASUAL green**. **ONE accent: SIGNAL YELLOW** (250, 206, 40). Type: Kanit (fig / head), Amiko (cond / condb / label), Karma
(serif: tickets, RECREATION cards). New for the channel (checked against `films/*/STATE.md` and `pipeline/briefs/looks_used.txt`).

## Done (stage 1, 1 Jan 2027 UTC)

- `facts.py`: a header (layout, CARE short form), the research file's docstring VERBATIM (every source tag), then **lines
  185-653 of the research file copied VERBATIM between the ==== markers: THE MODEL BLOCK** (SURVEY_2025, REGULAR_MONTHLY,
  SELF_EMPLOYED_30D, CASUAL_DAILY (revised), CASUAL_FIRST_EDITION (superseded: never shown), SHARES_USUAL, SHARES_JULY_JUNE,
  SHARES_CWS_Q3_2026, SELF_EMPLOYED_SPLIT_2025, WORKERS_2025_CRORE, HOURS_PER_WEEK_2025, OCCUPATION_REGULAR_2025, CONDITIONS,
  CONDITIONS_2025_BY_SEX, INFORMAL_ENTERPRISE_SHARE_2025, ILO_INFORMAL, WIL_2022_23, WIR_2026, ILO_OBS_2025_SECOND (SECOND: not
  for screen), ITR, CRORE_PLUS_FILERS, ZERO_TAX_LIMIT, ITR_AY2627_SECOND, CPI_COMBINED / URBAN / RURAL, QUARTER_JUL_SEP,
  NFLMW_RS_PER_DAY, CODE_ON_WAGES, every derived value, TRUE_SCALE, every assert, TITLE_IDEA / TITLE_ALTERNATES, TIME_SENSITIVE,
  LEFT_OUT, CARE, STORY, PHOTOS; checked equal line by line by `assemble_facts42.py`). Below it the stage-1 **FILM BLOCK** (all
  asserted): formatters `grp()` (Indian grouping: 2,34,551), `rs()`, `lakh()`, `crore()`, `pct()`, `dmy()`; `_DOC`; `AIR_DATE`;
  the honesty labels (`EDUCATION`, `COMPUTED`, `ILLUSTRATION`, `RECREATION`, `SELF_REPORTED`, `ROUNDED`, `NOT_COMPARABLE`,
  `RESEARCH`, `NOT_SALARY`, `SAMPLING`); the dated labels (`SRC_PLFS`, `SRC_PLFS_REV`, `SRC_WIL`, `SRC_WIR`, `SRC_ITR`, `SRC_CRORE`,
  `SRC_TAX`, `SRC_CODES`, `SRC_RULES`, `SRC_NFLMW`, `SRC_CPI`, `SRC_ILO`, `SRC_OLD`); THE UNIT (`PER100` 56 / 24 / 20, `SE_OWN` 40,
  `SE_HELP` 16, `PER_FIGURE_LAKH` 61.6, `UNIT`, `UNIT_SUB`, `UNIT_SUBS`); the three worlds (`WORLDS`, `MEASURE`, `MEASURE_SUB`, `FIG`
  ₹22,699 / ₹14,861 / ₹453); every on-screen string of chapter I (`HOOK_*`, `A_*`, `LOOPS`, `B_*`, `C_*`, `D_*` incl. `D_SUBS`,
  `E_*`, `F_*`, `ANSWER_A`); the voice's figures for II-VI and the finale asserted now (`S2_OCC_LO/HI`, `S3`, and asserts for every
  rounding the voice says: "about four times", "five of the nine", "two point three five lakh", "one point zero five lakh", "more
  than twice", "eleven point one", "ten point nine", "zero point two", "five point eight", "two point two", "a quarter of one
  percent", "three point five", "twenty-one thousand, eight hundred and eighty-nine", "roughly flat", "slipped a little", "about
  twenty-two percent", "one and a half times", "seventy-six for every hundred", "about eight more hours", "roughly ten percent",
  "ninety percent more", "more than half", "about seven lakh", "over two point one six lakh", "more than four times"); `CHAPTERS`
  (the J boards) and `PAYOFF` (the U boards: drafts; a later stage may override one with `PAYOFF_OVERRIDE` in its own block);
  `LEGEND`. `python3 films/L042_india_salary/facts.py` re-runs every assert. **md5 of facts.py after stage 1: b2a71f91f3f0ab5a50c795572decc122**
  (stage 2's protected base). Later stages add their blocks at the END of facts.py, above the "later stages" line, and never
  re-run the assembler.
- `script.json`: 95 lines in 6 takes, `text` / `spoken` / `hero` / `typed` / `gap_after`, and 11 `fact_notes` (no new research,
  the computations, a note per chapter, the DATE RULE, CARE, chronology, the pronunciation test). Lint: **0 warnings**; `beats.md`
  timed. Written by `make_script42.py` (text / spoken / gap; do NOT re-run), hero / typed and fact_notes by `heroes42.py` (lines 1-25
  = what chapter I builds; 26-95 = stage 1's PLAN marked "PLAN": refine them with your own heroes42_sN.py, asserting against
  `script_voiced.json`).
  **Story** (time only moves forward after take 1; each chapter ends on a hand-off): HOOK (1-8: India's official average salary,
  ₹22,699 a month; the latest annual PLFS, Jan-Dec 2025, released Mar 2026; a hundred workers; fewer than one in four has a regular
  wage or salaried job; that average is theirs alone; **OPEN QUESTION A** "what do the other three in four earn, and why can't they
  share one chart?" (-> I), **B** "Even among the salaried, is the average typical?" (-> II), **C** "pay rose every year. But did it
  beat prices?" (-> III)) · I THREE WORLDS OF WORK (9-25: 61.6 crore workers, about 616 million; each figure about 62 lakh; 56 self-
  employed (16 unpaid helpers), 20 casual, 24 salaried; each world its own measure: ₹22,699 last calendar month, ₹14,861 gross last
  30 days, ₹453 per day worked; never added, averaged or on one scale; days worked vary; cities 48 / villages 14 in 100 salaried;
  A answered; "how typical is its average?") · II AVERAGE VS TYPICAL (26-40: how an average works; job groups ₹12,270 to ₹50,408,
  about four times; 5 of 9 below; self-reported, sampling fluctuations; no medians published; WIL 2022-23, income per adult before
  tax, not salary: average ₹2.35 lakh, median ₹1.05 lakh, more than twice; the 90th-percentile quote; top tenth 57.7%, bottom half
  15%; B answered; "did it beat prices?") · III NOMINAL VS REAL (41-54: ₹19,316 (2022) -> ₹21,455 (2024), +11.1%; prices +10.9%;
  +0.2% real; 2025: +5.8% vs +2.2%, inflation down to 0.25% in October; real +3.5%; new design, may not be strictly comparable;
  ₹19,316 = ₹21,889 in 2025 prices; the older survey six years apart: salaried roughly flat, self-employed slipped, casual +22% from
  a low base; the ILO/IHD quote; C answered "barely, until 2025"; "what does move one person's pay?") · IV WHAT MOVES EARNINGS
  (55-67: cities ₹26,247 vs villages ₹17,841, one and a half times; job about four times; women ₹18,353 vs men ₹24,217, ₹76 per ₹100,
  group averages across jobs, places and hours; about eight more hours; per hour roughly 10%; not unequal pay for the same work;
  paperwork 2025: 58.2% no written contract, 47.3% no paid leave, 51.7% no social security; the Labour Codes from 21 Nov 2025:
  appointment letters, a national floor wage, later rules set the method; the old ₹176 floor was advisory; "one more mirror") · V
  THE TAX MIRROR (68-79: most never file; one breakdown a few years old: 6.37 crore returns, +90% in eight years, 3.47 crore up to ₹5
  lakh, the department's caveat, average about ₹7 lakh (filers only); over 2.16 lakh above ₹1 crore in a later year; the rules for
  the tax years 2025-26 and 2026-27: no income tax up to ₹12 lakh in the new regime = ₹1 lakh a month, more than four times the
  salaried average; tax data mirrors the filers; "what can one person take from this?") · VI QUESTIONS TO ASK (80-92: not advice;
  five questions (whose? which measure? average or median? whose numbers? which year, before or after prices?); three habits
  (comparing within the same kind of work and place; counting the paperwork as pay; checking pay against the CPI once a year); more
  than half without a written contract; a raise below prices is a fall in real terms; the data are self-reported, sampled, dated)
  · FINALE (93-95: "₹22,699 a month is a true number, for fewer than one in four." / "Beside it stand ₹14,861 gross in thirty days,
  and ₹453 a day worked." / "A hundred workers, three worlds of work, and one number never described them all.").
  Cut from the researcher's STORY (not voiced): the 73.1% informal-enterprise share, the ILO's 82% / 90% informality, WID's 4/20
  transparency index, the top 1% (22.6%) and 19× (screen only if wanted), ₹12.75 lakh for salaried taxpayers, the 7.28 crore /
  8.18 crore ITR counts, the social-security change 53.9% -> 51.7% (screen only, with the comparability caution), the self-employed
  gender ratio (36 per 100; screen only). The chapter ORDER differs from the researcher's (tax moved to V after "what moves
  earnings") so that the years in the voice only move forward (chronology lint) and the two open questions B and C are paid in
  stage 2.
- **Voice: Chatterbox** (see "The voice": built, checked, FROZEN).
- `meta.json`: title (55 characters), `title_alternates` (the research's four), description **2,567 bytes before photo
  credits and chapters** (summary with search phrases; notes: the three measures, average vs median (WIL as a research estimate),
  what is computed, the dated figures (PLFS released 27 Mar 2026; WIL 2022-23; ITR AY 2021-22; the tax rules for the tax years
  2025-26 and 2026-27) and that tax rules change; short sources with dates; "For education only. Not financial or career advice.";
  5 hashtags); as `pipeline/upload.py` `build_body` builds it with the photo credit and 16 chapters: **3,595 bytes**. Tags
  (16), localizations es / pt / hi / id / de / fr (titles 52-57 characters; Hindi in Devanagari), `sources` (16, with URLs),
  `disclaimer`, `care`, a thumbnail block (the real thumbnail is the hook frame: `thumb_t` 18.0 s = 1A with 24 figures lit and
  23.6% OF WORKERS landed; stage 4 decides on the render and LOOKS at the png), `pillar` **earn_more**, `currency`, `airs`, YouTube
  chapters as `{"title", "line"}` (16, the first at line 1, the shortest 13 s), `end_screen` {start 444.301, end 460.301,
  after line 93}, `lead` 0.4, `tail` 5.364 (set by `set_tail42.py`: the finale's three lines last 15.8 s, so the end screen is the
  last 16 s from L(94) - 0.4; the whole station is parked from L(93) - 0.45). Generator: `make_meta42.py` (re-run after any timing
  change).
- `photos.json` + `assets/`: **P01** `P01_india_vegetable_market.jpg` (shankar s., CC BY 2.0, Flickr via Openverse; already credited
  in the repo as `assets/photos/india_vegetable_market.{jpg,json}` (the spec name), the credit json also beside the film's copy;
  looked at: a lane of produce stalls, people small or from behind, a shop sign at the top right; crop 0.17,0.14,0.80,1.0 keeps the
  lane and the produce and cuts the two nearest people and the sign; label "A MARKET IN INDIA", no place claim). NOT placed in
  chapter I (PLAN: VI's "whose?" question, as the self-employed world; LAYOUT.md). No other photo: the rest of the film is drawn
  (the PHOTOS leads on Commons were not fetched: Wikimedia/Openverse throttle this machine and the drawn stations carry the
  story). `recreations`: none yet. `credits.md` is a draft.
- `LAYOUT.md`: the world, the accent, the unit, the type, the geometry, the turns, the stations per chapter (a plan for II-VI with
  the open loops and callbacks), the finale and the end screen.
- `scene.py` (the scaffold, made from L041's: the look (charcoal-based, mid-dark), the board (`items.PlatformBoard`), the morning
  light (`MorningLight`), the caption mask (`BoardBand`, top 0.80), the U-board payoffs (`IndicatorPlates` + `Flash`, slid in from
  E(last) - 0.20, the flash as the camera lands; `F.PAYOFF_OVERRIDE` honoured), the J numerals (`NumeralLit`), the turns (over the
  footbridge at zoom 0.46), placeholders, the placeholder finale with the end-screen composition, and the frame-fixed
  `ctx.disclaimer` = `F.EDUCATION` from L(3) to the finale's start), `items.py` (this film's items; the docstring lists them),
  `probe_ch.py` (contact sheet per chapter; `L042_PROJECT=<dir>` probes a scratch copy), `fonts/` (LICENSES.txt), `credits.md`
  (draft).
- **Chapter I complete**: `chapters/ch01.py`, lines 1-25. See below.

### What chapter I contains (`chapters/ch01.py`, row 1, running RIGHT, stations 1A..1F at x = 0 ... 27,000)

- **1A (lines 1-5), frame 0** (reworked after the coordinator's review: the hook moves on every line). Frame 0 is CLOSE on the
  yellow station-board block **₹22,699 / A MONTH** (`SignBlock`, Kanit 330; camera zoom 1.20) with AVERAGE SALARY / REGULAR
  WAGE/SALARIED EMPLOYEES / `F.SRC_PLFS` under it, all on screen at t = 0; the grid's empty boarding squares show at the left edge.
  Line 1: a slow push in on the sign (zoom 1.26) and a flash on the block on "twenty-two". Line 2: the camera eases down (zoom 1.05)
  as the survey lands on "Periodic": a card ticket slides up into place (₹ in its box; HOUSEHOLD SURVEY · SELF-REPORTED / PLFS ·
  ANNUAL REPORT 2025, `F.A_TICKET`), the source line is underlined yellow on "January" and RELEASED 27 MAR 2026 (`F.A_STAMP`, violet
  ink) is stamped on the ticket on "March" (a small jolt). Line 3: on "picture" the camera pulls back to the whole station (zoom 0.87)
  as the ticket leaves, and on "hundred" the hundred figures PAINT IN with a fast ripple (filled in pale paint, `UNLIT_FILL`: they
  read at phone and thumbnail size; no counter) with 100 WORKERS · 1 FIGURE EACH. Line 4 "four": 24 figures fill blue in a wave (the
  first 24 squares; blue against the pale figures) and **23.6% OF WORKERS** lands ("?" from L(4)) with 24 OF 100 FIGURES · ROUNDED ·
  USUAL STATUS; line 5 "theirs": the block slides and shrinks to sit beside rows 1-3 (the 24) with a yellow bracket and THE SALARIED
  24 ONLY, and every pale figure shows a dark "?". (1B's small grid and 1F's grids use the same filled paint.)
- **1B (lines 6-9)**: OPEN QUESTIONS; left, the hook's hundred small (24 lit, "?" on the rest: 24 OF 100 · THE REST: ?); right, a teak
  ticket rack with three card tickets printed pale and lit on their lines (`ctx.loops`): A NOT SALARIED / WHAT DO THEY EARN? / ANSWER:
  CHAPTER I; B THE SALARIED / TYPICAL, OR LIFTED? / ANSWER: CHAPTER II; C YEARLY RAISES / REAL, AFTER PRICES? / ANSWER: CHAPTER III; line 9
  "worlds": NEXT: WHO WORKS, AND HOW + a yellow arrow.
- **1C (lines 10-15)**: **61.6 CRORE** on a yellow block ("sixty-one"), WORKERS · AGED 15+ · USUAL STATUS · 2025 AVERAGE, ≈ 616 MILLION
  ("six hundred"); the unit label (manila) 1 FIGURE = 1 IN 100 WORKERS / ≈ 62 LAKH PEOPLE EACH / 61.6 CRORE ÷ 100 · COMPUTED
  ("sixty-two"); three queue lanes laid out empty with "??" counts, filled true to scale on their words: SELF-EMPLOYED · 56.2% (56
  terracotta figures, "fifty-six"; 56 IN 100), the last 16 paler on "sixteen" with a bracket (OWN ACCOUNT, EMPLOYERS · 40.5% / UNPAID
  FAMILY HELPERS · 15.6%); CASUAL LABOUR · 20.2% (20 green, "Twenty"); REGULAR WAGE/SALARIED · 23.6% (24 blue, "twenty-four"); the source
  with ROUNDED TO WHOLE FIGURES.
- **1D (lines 16-19)**: EACH WORLD, ITS OWN UNIT; three panels (world names ghosted, lit on their words): a calendar MONTH page (fills
  blue on "calendar"; ₹ / MONTH; **₹22,699** on a yellow block on "twenty-two"; PRECEDING CALENDAR MONTH / REGULAR WAGE/SALARY), a 30-DAY
  strip (fills terracotta on "thirty") above a steel cash tin (₹ GROSS / 30 DAYS; **₹14,861** on "fourteen"; GROSS · LAST 30 DAYS /
  ZERO OR NOT REPORTED LEFT OUT), one DAY sheet (fills green on "day worked"; ₹ / DAY WORKED; **₹453** on "four hundred"; EACH DAY WORKED
  / OTHER THAN PUBLIC WORKS / REVISED TABLE, 29 MAY 2026); AVERAGE · `F.SRC_PLFS`.
- **1E (lines 20-22)**: three scale dials with their own units on their faces (1 MONTH · 30 DAYS · 1 DAY), needles swinging on
  "month", "thirty", "single", each with its measure below; "+" signs between them; line 21 "Days": ₹453 × ? DAYS = NOT KNOWN; line 22:
  the "+" signs struck yellow on "added", NO SUM / NO AVERAGE / NO SHARED SCALE lit on "added", "averaged", "scale"; THREE SEPARATE
  TABLES · NEVER ADDED · STATEMENTS 11, 12, 13.
- **1F (lines 23-25)**: CITIES (URBAN) and VILLAGES (RURAL): two 10 x 10 grids (pitch 88), 48 and 14 figures lit blue on "forty-eight" /
  "fourteen", 48 IN 100 / 47.6% SALARIED and 14 IN 100 / 14.1% SALARIED ("?" before); the source (usual status, rounded); right, a NEW
  ticket A (its question printed) is punched on "measures" (a bite, a hole, a yellow tick; `ctx.answer_A`), A · ANSWERED / 3 WORLDS · 3
  UNITS; line 25: NEXT: II · AVERAGE VS TYPICAL and the yellow arrow out RIGHT; the station sinks back (Veil 0.30) at E(25) + 0.1. Last
  key E(25) - 0.15.
- Then scene.py's turn: U1's plates slide in from E(25) - 0.20 (CLOSED · I · THREE WORLDS OF WORK / 3 WORLDS · 3 UNITS / MONTH · 30 DAYS ·
  DAY: NEVER ONE SCALE, the last plate yellow), the flash as the camera lands (E + 0.55), held, the camera glides over the footbridge to
  J2 (II · AVERAGE VS TYPICAL · JOB GROUPS · THE MIDDLE ADULT · THE TOP TENTH), whose numeral lights yellow at L(26) - 0.30; chapter 2
  lands on 2A (a placeholder until stage 2).

### Checked (stage 1; final code, final timing, words.json)

- After the coordinator's review of the hook (it was nearly static for 16 s and the outline figures were faint at small size):
  `out/contact_hook.jpg` (a still every 2 s over 0-20 s, plus 6, 7, 10.6, 12.8, 13.4 and 15.3 s) and frames every 2 s over 0-20 s from
  the re-made draft (`out/draft_hook_frames.jpg`): a new event or camera move at least every ~2-3 s (push in, flash, ease down,
  ticket, underline, stamp, pull back, ripple, 24 blue, the slide); a 1080p still of the ticket and stamp (`scratchpad/L042/
  still_t11.jpg`). checks42 0-106 s: 0 findings (after `Ticket.texts_for_check` learned to follow the ticket's slide); rule442 1-25:
  clean; make_beats: 0 warnings.
- `out/contact_ch01.jpg` (frame 0 and a still per line at its landed moment, plus 7.0, 10.6, 13.4 and 18.9 s (the hook's ticket,
  stamp, ripple and slide), 104.2 and 105.5 s (the turn)); `out/strips_ch01.jpg` (the hook's push-in (0-6 s), the ease down to the ticket (5.6-7 s), the pull-back and ripple (12.1-14.2 s) and every move: 1A->1B, 1B->1C, 1C->1D, 1D->1E,
  1E->1F (6 frames each) and 1F->U1->footbridge->J2->2A (8 frames): no empty frame (the newspaper bundles, the bench, the handcart and
  the water cooler pass by); the turn shows the indicator plates, the footbridge over the track and J2); 1080p stills of frame 0
  (`scratchpad/L042/still_0.jpg`: the figures read as people, the ₹22,699 block dominates, the track under the caption band) and of
  the lit grid (`still_a.jpg`); the 720p draft with the voice **`out/draft_ch01.mp4`** (0-107.4 s, 282 s on 3 workers, 176 MB; re-made after the hook rework) and frames pulled from it at 32
  landing moments (`out/draft_ch01_frames.jpg`: every figure lands on its word: "?" before, the value at once, never a value in
  between: 23.6% OF WORKERS, 61.6 CRORE, 62 LAKH, 56 / 20 / 24, ₹22,699 / ₹14,861 / ₹453, 48 IN 100 / 14 IN 100, the punch on
  "measures"); 1080p crops of the yellow blocks before / at their words (`scratchpad/L042/land_yellow.jpg`).
- `checks42.py films/L042_india_salary 0 108 0.25`: **0 findings** (no text closer than 5 % to a side or 7 % to the top in a hold,
  nothing readable under the 74 % line, no text under 20 px caps at 1080p, no overlaps). `rule442.py films/L042_india_salary 1 25`:
  **clean** (no exceptions needed). `make_beats.py`: **0 warnings**. `facts.py`: every assert passes. The voice files' md5 match
  `voice_hash.txt`. The whole film builds and probes end to end (placeholders for II-VI; the placeholder finale parks the whole
  station 6-54 % across from L(93) - 0.45).
- Fixed after the passes: the pictograms first read as little robots (a narrowing torso, angled arms, a thicker outline now); 1B's
  left third was empty for 12 s (the hook's hundred, small, with 24 OF 100 · THE REST: ?); the tickets B and C were blank cards before
  their lines (printed pale now, lit on their line); 1C's labels collided (OWN-ACCOUNT ... vs UNPAID ...: shortened) and its unit label's
  sub shrank to 15 px (two subs now); 1D's calendar headers were 15-19 px caps (72 world px now) and its two source lines overlapped
  (one line; the revised-table note is the casual panel's third sub); 1F's shares ran into the next grid (moved under each count) and
  the ticket's tick covered its question (the ticket wider, the punch at its right end); the hook's station codes sat on the tactile
  strip (bottom right of each zone now); frame 0's source line was 19.8 px caps at the wider push-in zoom (70 now); the "?" on the
  yellow blocks breathed toward the yellow accent and vanished (they breathe between two dark inks now, `accent=Q_ON_ACC`), and
  61.6 CRORE's "?" showed on the bare platform before its block rolled on (every yellow block is laid out on arrival now); the unit
  label showed blank for 0.3 s (it appears with its words). The draft, its frames sheet, the probe sheet and the strips were all
  re-made on the FINAL code and timing (after the re-voiced lines). md5 after stage 1: scene.py e4ba34db57371cf564d5905686a15d08,
  items.py 0eacfa6853be9b3dba5f0b0bea35d9c3, chapters/ch01.py 8788424b3b6c38350b09545f7e88cf1e, facts.py
  b2a71f91f3f0ab5a50c795572decc122.

### Unsure (stage 1)

- **"Days worked vary" (line 21)**: both Whisper models hear "Days worked very" in the re-voiced take (the narrator's "vary"); the
  caption says "vary" and the meaning carries; accepted. Stage 4 should listen once in the mix.
- **"pay beat prices" (line 53)**: re-voiced; on the clip small.en hears "pay beat prices", medium.en hears it without padding and
  "Paybee prices" with 0.5 s of padding (probability 0.32). Accepted; stage 4 should listen once.
- **"crore"** is written "core" by Whisper in lines 10, 69, 74 (both models; L041 saw the same); the voice says "crore". Accepted.
- **The thumbnail**: `thumb_t` 18.0 s (24 lit, 23.6% OF WORKERS landed, the big ₹22,699 block before it slides); stage 4 confirms on
  the render.
- **The hook's grid lights the FIRST 24 squares** (a waffle, rows 1-2 and four of row 3), not scattered figures: it reads as a share
  and lets the block sit beside exactly those 24. 24 of 100 is the rounded 23.6% (labelled ROUNDED).
- **The chapter order** differs from the researcher's STORY (the tax mirror is V, after "what moves earnings"), so the years in the
  voice only move forward after take 1; the ITR years (AY 2021-22, AY 2023-24) and the rules of 8 May 2026 are on screen only (the voice
  says "a few years old", "in a later year", "later rules").
- **Word balance**: 312 / 434 / 386 / 232 words for stages 1-4 (the brief's guide: about 300 / 380 / 380 / 300). Stage 2 carries the
  most words; stage 4 the fewest (it also carries the sound, the render and the pipeline work).
- **P01 is not on screen yet** (PLAN: 6A). The research's Commons leads were not fetched (throttling; the film is drawn).
- `pipeline/briefs/looks_used.txt` was NOT edited (pipeline is read-only): see the checklist line for the owner.
- The J1 board (chapter I's title) sits in the left end bay and is never on screen in chapter I (the film opens on 1A, as in L040 /
  L041); stage 4 may show it in the whole-world view.

## The voice (Chatterbox; built, checked, lines 21, 27, 43, 50, 53, 54 re-voiced, FROZEN)

- **Chatterbox** (`films/_kit/voice.json`: exaggeration 0.5, cfg 0.5, temperature 0.7), lead 0.4 s, tail **5.364 s** (`meta.json`;
  set by `set_tail42.py` so the end screen is exactly the last 16.0 s from L(94) - 0.4 = 445.828 s: the finale's three lines last
  15.8 s), one take per chapter (each line voiced on its own, seed 1000 x id + attempt, joined with 0.65 s pauses), chapter pauses
  **2.8 s** (`gap_after` of lines 25, 40, 54, 67, 79), line 92's `gap_after` **3.0 s** (the finale's lift-off), breathing gaps
  0.25-0.9 s. Total **461.828 s (7:41.8)**.
- Spellings in `spoken` (keep them in any splice): numbers in words, Indian style ("twenty-two thousand, six hundred and ninety-nine
  rupees", "sixty-one point six crore", "sixty-two lakh", "two point three five lakh rupees", "one point zero five lakh", "fifty-seven
  point seven percent", "a quarter of one percent", "a hundred and seventy-six rupees a day", "twenty twenty-five to twenty-six"); "the
  Periodic Labour Force Survey" (line 2 only), then "the survey"; "the statistics ministry"; "the World Inequality Lab"; "the
  International Labour Organization"; "the consumer price index"; "income-tax return(s)"; "gross total income"; "the Code on Wages";
  "the four Labour Codes, which took effect on ..." (NOT "in force": heard "in four"). PLFS, MoSPI, ITR, CPI, NCO, CWS, "assessment
  year" and "ps+ss" are not said.
- How it was built (all logged): the pronunciation test first (`name_test42.py`, `names.txt`, log `scratchpad/L042/names_test.log`;
  small.en + medium.en, beam 5; 16 phrases): Periodic Labour Force Survey, lakh, crore ("core" in Whisper's spelling), casual labour,
  self-employed, sampling fluctuations, statistics ministry, medians, World Inequality Lab, ninetieth percentile, consumer price
  index, International Labour Organization, Code on Wages, gross total income, tax years heard right; "in force" heard "in four" (line
  64 re-worded: "which took effect on"); "Through 2025" heard "To 2025" (line 10 re-worded: "On average in 2025"). Then the voice:
  `chatterbox42.py` (log `audio/chatterbox.log`; 95 lines in 33 min, 0 below 0.85), then `KEEP_TAKES=1 tools/film_build.sh
  films/L042_india_salary voice` (split, narration, fonts, assets; 0 flagged), `set_tail42.py`, the build again, `word_times.py`.
  Then **medium.en, beam 5, on ALL 95 lines** (`audio/voice_check_medium.json`, `scratchpad/L042/medium.log`; Whisper on soundfile
  numpy arrays).
- **Fixed after the checks** (`splice42.py`, one line at a time, `REQUIRE=` a word both models must hear): **21** "Days worked vary"
  (small "worked very", medium "worth vary") -> re-voiced (REQUIRE=worked; both now hear "worked"; "vary" still "very", accepted);
  **27** "Split the salaried by job" (both "salary") -> re-voiced (second seed set: both "salaried"); **43** "But prices" (both "The
  prices") -> re-voiced (both "But"); **50** "salaried pay" (both "salary pay") -> re-voiced (both "salaried"); **53** "pay beat prices"
  (both "pay B" / "Paybee") -> re-voiced (see Unsure); **54** "barely moves" (both "fairly") -> re-voiced (both "barely"). A TRAP, found
  and fixed: the first chain (`splice_chain42.sh`) spliced 43, 50, 53 and 54 into take 3 without re-splitting between them, so 43's
  longer new clip (+1.0 s) made the positions of 50, 53 and 54 stale and corrupted the take around lines 49-54; take 3 was restored
  from `scratchpad/L042/takes_v1/` and re-spliced one line at a time with a re-split before each (`splice_chain42b.sh`). **Always
  re-split between two splices in the same take.** The first takes are in `scratchpad/L042/takes_v1/` (T1, T2, T3).
- **Accepted** (the remaining differences; small.en mean 0.982, medium.en mean 0.978): spellings "labor" / "laborers" (2, 14, 19, 52,
  64), "Labs" for Lab's (32), "researcher's" (37); number formats (2025-26, 20 in 100, "a part" for apart in 28); "core" for crore (10,
  69, 74); one-model slips (medium: 14 "labor pay for the days", 45 "price is only", 55 "First, Place"; small: 58 "than gender"). Lines
  21 and 53: see Unsure.
- **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice` (except with
  `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move. (`hero` / `typed` may be edited; then
  run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L042_india_salary`.) md5 of the frozen files:
  `tools/long_film/L042/voice_hash.txt` (check: `cd films/L042_india_salary && md5sum -c ../../tools/long_film/L042/voice_hash.txt`); a
  copy of the frozen script: `tools/long_film/L042/script_frozen.json` (voice fields) and `script_voiced.json` (as voiced, with heroes).
- `audio/voice_check.json` (small.en, all 95, the re-voiced lines merged by splice42.py) and `audio/voice_check_medium.json` (medium.en,
  all 95, the re-voiced lines and their neighbours re-checked and merged) are complete; `audio/words.json` is written. **Commit**
  `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and `fonts/` with the
  film (the owner's job).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I Three worlds of work (with the hook) | `chapters/ch01.py` | 1-25 | 0.40 | 103.69 | 103.3 s | 312 | row 1 (y 0), right | BUILT (stage 1) |
| 2 II Average vs typical | `chapters/ch02.py` | 26-40 | 106.49 | 175.40 | 68.9 s | 217 | row 2 (y 3,000), left | placeholder (stage 2) |
| 3 III Nominal vs real | `chapters/ch03.py` | 41-54 | 178.20 | 249.20 | 71.0 s | 217 | row 3 (y 6,000), right | placeholder (stage 2) |
| 4 IV What moves earnings | `chapters/ch04.py` | 55-67 | 252.00 | 322.27 | 70.3 s | 209 | row 4 (y 9,000), left | placeholder (stage 3) |
| 5 V The tax mirror | `chapters/ch05.py` | 68-79 | 325.07 | 376.11 | 51.0 s | 177 | row 5 (y 12,000), right | placeholder (stage 3) |
| 6 VI Questions to ask | `chapters/ch06.py` | 80-92 | 378.91 | 437.68 | 58.8 s | 178 | row 6 (y 15,000), left | placeholder (stage 4) |
| Finale | `chapters/finale.py` | 93-95 | 440.68 | 456.46 | 15.8 s + 5.36 s tail (end 461.83) | 54 | U6, then the lift-off to the whole station | placeholder (stage 4) |

Total 461.828 s (7:41.8), 1364 spoken words (1364 by split()), 95 lines; end screen 445.828-461.828
lines 1-25: 312 words, 103.3 s
lines 26-54: 434 words, 142.7 s
lines 55-79: 386 words, 124.1 s
lines 80-95: 232 words, 77.6 s

Total **461.828 s (7:41.8)**, **1,364 spoken words**, 95 lines; end screen 445.828-461.828 (the last 16 s, from L(94) - 0.4). Word
balance per stage: stage 1 (lines 1-25) 312 words / 103.3 s; stage 2 (26-54) 434 / 142.7 s; stage 3 (55-79) 386 / 124.1 s; stage 4
(80-95) 232 / 77.6 s + the sound, render and pipeline work (the brief's guide: about 300 / 380 / 380 / 300). Pauses between chapters:
2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`.

## What stages 2-4 must know

- **The voice is final** (see "The voice"). Timing: `ctx.L(i)` / `ctx.E(i)` / `ctx.W(i, word)` (words.json; a case-insensitive
  SUBSTRING of the SPOKEN text: check the word is not inside an earlier word of its line: e.g. "six" inside "sixty-one" (line 10 ->
  ask "six hundred"), "four" inside "fourteen" / "forty-seven", "two" inside "twenty-two", "one" inside "twenty-one" / "sixty-one",
  "ten" inside "often" / "sixteen", "eight" inside "eighteen" / "eighty", "five" inside "twenty-five"; use `nth=` for a repeat). The
  turn lands on chapter n's J board at L(first) - 0.45; the chapter's first key is due at L(first) + 0.35 .. 0.55 on station A (even
  chapters: x = 27,000, travelling LEFT).
- **Rows go DOWN** (y = (ch - 1) x 3,000). Even chapters travel LEFT (station A at x = 27,000; arrows out point left).
- **The track is the bottom of the frame** (the platform's edge band from y + 770, its edge at y + 960): nothing readable below y +
  759 (the 74 % line at the hold zoom 0.9105); content x ± 1,830, y - 800 .. y + 780 (top 7 %); keep camera centres within about ± 40
  of the station (move the light with `light=` instead).
- **No station may arrive half-empty or show a blank card**: lay every station out on arrival (objects, empty lanes, ghost labels
  without figures, pale printed tickets, "?" counts) and light things on their words. **A label that carries a figure is never
  readable before its word** (`Inlay(lit_t=)` without ghost, `ctx.Land(..., spin_from=)` / ch01's `land(..., q_from=)`).
- **One unit**: ONE FIGURE = 1 IN 100 WORKERS (`F.UNIT`, `F.UNIT_SUBS`; `draw_figure`, `FigureGrid`, `FigureLane`, `MiniGrid`). Say the
  unit on every station that counts people. **Three worlds, three measures, never on one scale**: reuse 1D's objects (`MonthPage`,
  `DayStrip`, `CashTin`, `DaySheet`) and 1E's `Dial` when a station names a measure. Amounts of the SAME measure compared on ONE
  labelled rupee scale (bars from 0); lines between known yearly points only (III); a gap where data is missing; never a rolling
  number. Blue / terracotta / green = the three worlds, yellow = the key figure / the mark; nothing else is coloured for meaning.
- **Build stations from physical objects that move and change** (figures that light, walk into lanes or re-tint; yellow blocks that
  roll on or slide; tickets punched; calendar pages filling; dials swinging; bars painted on); labels only for sources.
- **Callbacks set up in chapter I**: (a) **1B's tickets** (`ctx.loops`, A B C): A answered in **1F** (`ctx.answer_A`, a NEW ticket
  punched), **B in II** (2F), **C in III** (3F), each with a NEW `items.Ticket(x, y, w, h, t_in, "B", list(F.LOOPS["B"][:2]),
  punch_t=t_answer)` (1B's three stay unpunched; stage 4 may punch them in the whole-world view). (b) **1A's grid** (`FigureGrid`): the
  finale lights all 100 in their colours with their units. (c) **1C's lanes**: VI's "whose?" question. (d) **1D's objects / 1E's dials**:
  VI's "which measure?". (e) **1F's grids**: IV's place station.
- **CARE per chapter**: II (WIL labelled RESEARCH ESTIMATE · NOT SALARY · PUBLISHED MAR 2024 on every frame it shows; "average vs
  median" said; the sampling note once, as MoSPI's words; bars = group averages, not counts); III (lines only between the known yearly
  points; 2025 marked NOT STRICTLY COMPARABLE; every real figure COMPUTED with its inputs; the six-year view rural and urban separately,
  one quarter each ("roughly flat"); the ILO/IHD quote exact and dated); IV (the gender gap honestly: group averages, hours context,
  per-hour COMPUTED rough; no shaming; Labour Codes with dates, no minister, no praise; no floor-wage amount; ₹176 with
  SRC_NFLMW); V (ITR years on screen only: the voice says "a few years old" and "a later year"; no share of workers computed; the nil-tax
  line dated, COMPUTED 4.4×, "earnings vs taxable income" labelled); VI (questions and habits, never orders; `F.EDUCATION` in the world;
  P01 with its credit line).
- **Sizes** that read (world px at the hold zoom 0.9105; 1 world px ≈ 0.455 px at 1080p): headings (Kanit head) 96-110; hero figures
  (fig) 110-190; labels (Amiko condb) 70-84; notes 64-70 (Amiko ≥ 64 = 20 px caps; checks42 flags under); Kanit ≥ 68; Karma (tickets,
  RecCard) ≥ 66. At a wider zoom (frame 0 is 0.86) scale up (the source line at 1A is 70).
- **Photos**: P01 `assets/photos/P01_india_vegetable_market.jpg` (shankar s., CC BY 2.0; crop 0.17,0.14,0.80,1.0; PLAN 6A). Place with
  `engine.Print("P01", x, y, w, rot, t_in, pin=False, sfx=False)` and a credit line beside it (64-70: "PHOTO: SHANKAR S. · CC BY 2.0 · A
  MARKET IN INDIA"); mark "used" in photos.json and update credits.md. Never a person as the subject; no logo as the hero.
- **Sound** (stage 4): items cue their own sounds (`FigureGrid` "tick" (first fill) and "pop" (the wave), `FigureLane` "tick", `SignBlock`
  / `PaintBlock` / `MonthPage` "slide", `DayStrip` / `Dial` "tick", `DaySheet` / `Ticket` (lit) "pop", `Ticket` (punched) "stamp",
  `StrikeMark` / `Bracket` "pencil", `IndicatorPlates` "slide", `Flash` "stamp", `NumeralLit` "pop"). Good fits for this world: a
  platform at 7:40 (a far train horn once, rails ticking, a station bell, a ticket clipper's clack, footsteps on the footbridge's steel
  plate, a tin plate sliding into the indicator board); no cash register, no siren, no announcement voice with words.
- **The end screen**: `meta.json` `end_screen` {start = L(94) - 0.4 = 444.301, end = start + 16.0 = 460.301}; the placeholder finale
  parks the whole station 6-54 % across from L(93) - 0.45 (the right 40 % is the dark beyond). Keep any frame-fixed overlay
  (`ctx.disclaimer`, off from `ctx.t_final`) and every closing text left of about 54 % then.

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the chapter
is a placeholder (the camera visits its six stations over a TO BUILD line), so the film always builds. Copy the shape of
`chapters/ch01.py` (one block per station, A ... F, each ending with its camera keys (`hold()`)). `ctx.Land(...)` RETURNS a Num;
wrap it in `add(...)` (ch01's local `land()` does both, with `q_from=` for the "?").

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) - 0.3, E(last) + 0.4]`. Items may appear up to 0.8 s before
   `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there.** First key at `L(first) + 0.35 ..
   0.55`, last key at `E(last) - 0.15`. Chapter 6 ends on its last station at `E(92) - 0.15`; the finale owns everything after.
2. **Own stations only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1830`, `y - 800 .. y + 780`.
   Do not draw on the J boards / U boards. End the chapter with a yellow `Arrow` out of station F in `ctx.along(n)` and a
   `Veil(ctx.board, ..., strength=0.30)`.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived arithmetic is
   fine when facts.py asserts it: add the assert in a NEW block at the END of facts.py, above the "later stages" line, with
   insert_block42_sN.py; scan for names already bound first). **A fact lands at once**; never a rolling number.
4. **Honesty labels and CARE rules** above. Recreations go in `photos.json` `recreations` (R1 ...).
5. **Show a phrase one way** (`rule442.py PROJECT first last`; `make_beats.py`).
6. **One accent: SIGNAL YELLOW** (`ACC` marks and lit numerals; `ACC_LT` yellow blocks with `ON_ACC` black type; `ACC_DK` type on
   cream paper). `FINK` white paint type, `FMUTE` notes, `GHOST` unlit; `SAL` / `SE` / `CAS` only for the three worlds.
7. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New reusable
   items go at the END of `items.py` (add a line to its docstring).

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`) |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once (font fig by default; returns the Num: add it) |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.ulabel(ch)` its U board, `ctx.jlabel(ch)` its J board, `ctx.along(ch)` the direction, `ctx.row_y(ch)`, `ctx.wood_y(ch)` (the middle of the track) |
| `ctx.frame(t, x, y, w=3660, h=1580, zoom=None, rot=0, strength=0.22, radius=None, light=None)` | camera + light key framing a block (its centre 42 % down); returns the zoom; ch01 uses zoom 0.9105 |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down |
| `ctx.head(text, x, y, t, size=118)`, `ctx.note(text, x, y, t, size=80)` | a heading painted on the platform (`Inlay`); a small note (condb) |
| `ctx.loops`, `ctx.answer_A` | 1B's three `Ticket`s (A, B, C); 1F's punched ticket A |
| `ctx.F`, `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.FINK`, `ctx.FMUTE`, `ctx.ACC`, `ctx.ACC_DK`, `ctx.ACC_LT`, `ctx.ON_ACC`, `ctx.GHOST`, `ctx.CARD`, `ctx.SAL`, `ctx.SE`, `ctx.CAS` | facts and colours (more in items.py) |
| `ctx.board`, `ctx.band`, `ctx.disclaimer`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.PlatformBoard`; `Veil(ctx.board, x0, y0, x1, y1, t, strength=)`), the caption mask, the frame-fixed honesty line, the payoffs (`IndicatorPlates`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(92) + 0.1`) |

Items (items.py docstring): `PlatformBoard`, `MorningLight`, `plat_tex`, `ballast_tex`, `tactile_tex`, `chequer_tex`, `draw_figure`,
`FigureGrid` (`cell_xy`), `FigureLane` (`end_x`, `tint=(k, rgb, t)`), `SignBlock` (`keys=[(t, x, y, s)]`), `PaintBlock`, `Ticket`
(`punch_t`, `slide`), `TicketRack` (`slot_y`), `MonthPage`, `DayStrip`, `DaySheet`, `CashTin`, `Dial`, `StrikeMark`, `MiniGrid`,
`IndicatorPlates`; from L041 / L040: `Slip` (manila), `SlipPale`, `Inlay`, `LitTxt`, `RecCard` (`need_h`), `Rule`, `Arrow`, `Bracket`,
`Ring`, `Ping`, `wrap_words`, `BoardBand`, `Veil`, `Flash`, `NumeralLit`, `type_fade`, `Disclaimer`.

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L042_india_salary/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L042_india_salary/probe_ch.py 2 --extra 120.5,130    # add in-between moments
python3 films/L042_india_salary/probe_ch.py 0 --times 103,104.5 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L042_india_salary/probe_ch.py 7                      # the finale (lines 93-95 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L042_india_salary --t0 T0 --t1 T1 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
python3 /tmp/claude-0/s/304593061043/scratchpad/L042/tools/checks42.py films/L042_india_salary T0 T1 0.25   # layout checks
python3 /tmp/claude-0/s/304593061043/scratchpad/L042/tools/rule442.py films/L042_india_salary FIRST LAST   # rule 5
python3 /tmp/claude-0/s/304593061043/scratchpad/L042/tools/strips.py films/L042_india_salary OUT.jpg t0:t1:6 ...
python3 /tmp/claude-0/s/304593061043/scratchpad/L042/tools/frames.py out/draft_ch02.mp4 OUT.jpg t1,t2,... 5 "labels|..."
python3 /tmp/claude-0/s/304593061043/scratchpad/L042/tools/landcheck35.py films/L042_india_salary OUT.jpg t:x0,y0,x1,y1 ...
python3 /tmp/claude-0/s/304593061043/scratchpad/L042/tools/still42.py films/L042_india_salary OUT.jpg t [x0,y0,x1,y1]
```
A probe sheet takes about 20-60 s; checks42 over a 100 s chapter a few seconds (no rendering). render.py leaves `out/chunks/`:
delete it; keep 8 GB free (the disk had about 12 GB free on 1 Jan 2027). `L042_PROJECT=<dir>` makes probe_ch.py probe a scratch
copy (`make_est42.py` builds one with symlinks and an estimated timing).

## Helper scripts

Scratch: `/tmp/claude-0/s/304593061043/scratchpad/L042/tools/`; durable copy with a README: `tools/long_film/L042/` (copy it back to
the scratchpad if the scratchpad is gone: `*.py` / `*.sh` -> `scratchpad/L042/tools`, `facts/` -> `scratchpad/L042/facts`,
`names.txt` / `script_voiced.json` / `script_frozen.json` / `voice_hash.txt` -> `scratchpad/L042/`). Stage 1 wrote: `make_script42.py`
(text / spoken / gap: do NOT re-run), `heroes42.py` (hero / typed / fact_notes; asserts the voice fields against `script_voiced.json`),
`assemble_facts42.py` (built facts.py: do NOT re-run once a later block exists), `make_meta42.py` (meta.json + the description measured
as upload.py builds it), `set_tail42.py`, `chtable42.py`, `make_est42.py`, `name_test42.py` (+ `names.txt`), `chatterbox42.py`,
`freeze42.sh` (voice_hash.txt + the frozen script copies), `checks42.py` + `checks_lib.py` (L042 cap heights), `rule442.py`,
`splice42.py` (re-voice ONE line; ALWAYS pass `REQUIRE=<word>`), `medium_check42.py`, `sheet42.py`, `still42.py`, `hdsheet42.py`,
`strips.py`, `frames.py`, `times42.py`; generic copies: `line_retest35.py`, `merge_vc.py`, `landcheck35.py`, `endcheck35.py`;
`insert_block42_s2.py` (a TEMPLATE for stage 2: set `STAGE1_MD5` to facts.py's stage-1 md5 above, write `facts/stage2_block.py`).
Later stages: copy it as `insert_block42_sN.py` with the previous stage's facts.py md5 as the protected base, and `heroes42.py` as
`heroes42_sN.py`.

## Known quirks and traps

- Fonts: `fig` / `head` Kanit Bold / SemiBold (caps 0.644: larger sizes than Poppins for the same cap height; ₹ ≈ × · – → ½ ≠),
  `cond` / `condb` / `label` Amiko Regular / Bold (caps 0.696; ₹ ≈ × · – ½ ≠; NO →: draw `items.Arrow`; about 0.62 em a capital:
  measure long lines with `kit.text_width`), `serif` / `serifb` Karma (caps 0.677; NO →).
- The look is mid-dark (white paint type on grey cement, black type on yellow blocks): `Txt` shadows are off (kit style "charcoal",
  overridden in scene.py); `Veil` redraws the platform (not a dark shade). `MorningLight` cools the view by 0.10 and adds warm sun
  pools (screen blend) over every station, J board and U board, and the pillars' shadows between stations.
- `Slip(x, y, ...)`: (x, y) is the label's LEFT-CENTRE; a string hole at its left. A long sub shrinks to fit the width (checks42 then
  flags SMALL): widen it or split the line (1C's unit label has two subs for that reason).
- `Ticket` prints its lines pale from `t_in` (no blank card) and lights them at `lit_t`; put no figure in a ticket that is spoken later.
  `punch_t` draws the bite, the hole and the yellow tick at the ticket's right end (keep the question text short enough: it ends
  before w/2 - 260).
- `FigureGrid` cells are row-major from the top-left; `cells[i] = dict(rgb=..., lit_t=..., dur=...)`; `q_t` puts a "?" on every
  UNLIT figure; the pulse wave runs along rows + columns. `FigureLane` figures fill left to right in `rows` rows; `end_x()` is the
  right end of the last column.
- `SignBlock` keys are `(t, x, y, scale)`, eased; its lines are drawn from its top (size x 1.22 each): keep its h about 1.2 x the
  sum of the sizes + padding.
- `checks42` counts an `Inlay` with `lit_t` (and no ghost) as visible from its `t_in`: give a label whose place is shared earlier
  `t_in = lit_t - 0.3`. It reads texts from `texts_for_check` (SignBlock, Ticket, MonthPage, DayStrip, DaySheet, Dial,
  IndicatorPlates, Slip).
- `PlatformBoard` caches a far view below zoom 0.09. The footbridges between rows are drawn by the board (`_bridge`).
- A render worker re-loads scene.py, the chapters, items.py and facts.py for every chunk: never leave a half-written file in the
  film folder while a render runs.
- make_beats' chronology lint reads ANY 4-digit 1000-2099 number in `text` as a year ("2025-26" is read as 2025). Its rule-5 check is
  a SUBSTRING test of typed phrases (3+ words) against the caption text.
- `nohup setsid CMD &` prints "Done" at once (setsid forks): check with `pgrep -fa`.
- Chatterbox voiced 95 lines in 33 min (03:17-03:50 UTC) with 4 threads; Whisper medium on all 95 line clips took about 25 min (with a
  render running beside it).
- `tools/film_build.sh ... voice` without `KEEP_TAKES=1` would re-voice everything (the voice would change): never run it.

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the voice (built,
      checked with small.en and medium.en, lines 21, 27, 43, 50, 53, 54 re-voiced, FROZEN), meta.json, photos.json (P01; not placed yet) + credits.md (draft),
      LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py), chapter I built, probed, checked (checks42, rule442), stripped, 720p
      draft with its frames sheet; helper scripts in `tools/long_film/L042/`.
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and
      `fonts/` with the film (the owner's job: this stage does not commit or push).
- [ ] Stage 2: chapters II-III (`ch02.py`, `ch03.py`; lines 26-54); answers B (2F) and C (3F).
- [ ] Stage 3: chapters IV-V (`ch04.py`, `ch05.py`; lines 55-79).
- [ ] Stage 4: chapter VI (`ch06.py`, lines 80-92, P01 placed) and the finale (`chapters/finale.py`, 93-95), continuity, sound,
      the full render, captions, thumbnail, pipeline files (`tools/film_spec.py`).
- [ ] The owner: listen once, commit, upload / schedule (Wed 10 Feb 2027, 23:30 IST = 2027-02-10T18:00:00Z); after the Union Budget
      2027-28 (about 1 Feb 2027) read the Finance Bill for the new-regime nil-tax limit and re-check mospi.gov.in for a newer PLFS annual
      report and the Labour Ministry for a notified floor-wage amount (TIME_SENSITIVE: the screen's dated labels stay true as dated; the
      description says tax rules change); set the 090_real_hourly_wage and 149_degree_earnings_774 Shorts' "Related video" to this film
      once public (Studio only); add THE PLATFORMS AT 7:40 to `pipeline/briefs/looks_used.txt` (pipeline is read-only for film stages):
      "THE PLATFORMS AT 7:40: a suburban railway station from above in low morning sun, grey cement island platforms with white edge
      lines and mustard tactile strips, tracks under the captions, a footbridge turn, painted figure pictograms (1 figure = 1 in 100
      workers) in blue / terracotta / green, black-on-yellow painted figure blocks, card tickets punched as answers, a blue enamel platform
      board and a black train-indicator board with tin plates, signal yellow (L042)".

