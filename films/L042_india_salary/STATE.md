# L042_india_salary: build state (read this first, then LAYOUT.md)

STATE: FINISHED (stage 4 done, 1 Jan 2027 UTC). Stage 4 built chapter VI (QUESTIONS TO ASK, lines 80-92: `chapters/ch06.py`) and
the finale (`chapters/finale.py`, lines 93-95, with the film's cue list), the sound (`make_sfx.py`: THE PLATFORMS AT 7:40's effects;
`make_score.py`: a code-made score; `mix_final.py`), the full 1080p render (`render_final.py`: `out/final.mp4`, 7:41.8) with burned
captions (`burn_captions_end.py`: `out/final_captions.mp4`, `out/captions.srt`), the review, the thumbnail (`thumb_t` 18.0) and the
upload files (`tools/film_spec.py`). See "Done (stage 4)". Nothing is uploaded, scheduled, committed or pushed (the owner's job:
see "Remaining checklist").
Stage 3 built chapters IV (WHAT MOVES EARNINGS, lines 55-67) and V (THE TAX MIRROR,
lines 68-79): `chapters/ch04.py`, `chapters/ch05.py`, a STAGE-3 BLOCK in facts.py (with `PAYOFF_OVERRIDE[5]`), new items at the
end of items.py, hero / typed of lines 55-79, one RECREATION card (R4, the department's caveat), with self-review (contact sheets,
strips, 1080p stills and landing crops, 720p drafts with frame sheets, checks42 0 findings over 0-380 s, rule442 clean but for
the four quotes, make_beats 0 warnings). See "Done (stage 3)" and "What stage 4 must know (from stage 3)".
Stage 2 built chapters II (AVERAGE VS TYPICAL, lines 26-40) and III (NOMINAL VS REAL,
lines 41-54): `chapters/ch02.py`, `chapters/ch03.py`, a STAGE-2 BLOCK in facts.py, new items at the end of items.py, hero /
typed of lines 26-54, three RECREATION cards (R1-R3), answers B (2F) and C (3F), with self-review (probe sheets, strips, 720p
drafts with frame sheets, checks42 0 findings over 0-252 s, rule442 clean but for the three quotes). See "Done (stage 2)" and
"What stage 3 must know (from stage 2)".
Stage 1 built the facts (MODEL BLOCK verbatim + FILM BLOCK, every assert passes), the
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

## Done (stage 4, 1 Jan 2027 UTC): chapter VI, the finale, continuity, sound and score, the full render and review, thumbnail, upload files

Files stage 4 added or changed (git untouched; the owner commits): `chapters/ch06.py`, `chapters/finale.py` (new; the finale holds
`_sound`, the film's whole cue list, built when `render.py --cues` asks for it), `render_final.py`, `make_sfx.py`, `make_score.py`,
`mix_final.py`, `burn_captions_end.py` (new; L041's methods, this film's sounds, score and settings), `sfx_cues.json` /
`sfx_cues_final.json`, `audio/score.wav`, `audio/sfx.wav` (24-bit), `audio/mix_music.wav` (the ducked score stem), `audio/mix.m4a`
(all derived; rebuilt by the commands below; `mix_final.py` writes `audio/duck_key.wav` and deletes it after the mix), `facts.py`
(a **STAGE-4 BLOCK** above the "later stages" line, written by `insert_block42_s4.py`: everything outside it is byte-identical to
stage 3's facts.py, md5 46b80578...; **md5 after stage 4: 4370a5044891455d52983f4c5b1b1a5c**; every assert passes), `items.py` (a
stage-4 section at the END, listed in its docstring: `RackTicket`, `HabitBoard`, `Newspaper`, `TickLine`; nothing above it changed;
md5 c4dffdb6...), `script.json` (hero / typed of lines 80-95 by `heroes42_s4.py`; id / text / spoken / gap_after of all 95 lines
asserted unchanged; only hero / typed of 80-95 differ from the copy taken before), `beats.md` (0 warnings), `photos.json` (P01
marked USED), `credits.md` (rewritten from the film), `meta.json` (the description's first sentence dated: "the official figure for
January-December 2025 is ₹22,699 a month"; "can mislead" for "misleads"; `thumb_t` 18.0 kept), `LAYOUT.md` (VI and the finale as
built), this file. **The voice files are unchanged** (md5 of `audio/takes/*.wav`, `narration.m4a`, `timing.json`, `words.json`
equal to `tools/long_film/L042/voice_hash.txt`; narration.m4a 0ae5044d...). scene.py (e4ba34db...) and chapters 1-5 untouched.
Chapter 6 and the finale were built in a scratch copy (`scratchpad/L042/s4/dev/L042_india_salary`; audio / assets / fonts
symlinked) while chapters 1-5 rendered.

### What chapter 6 contains (`chapters/ch06.py`, VI · QUESTIONS TO ASK, lines 80-92; row 6, y 15,000, LEFT, 6A at x 27,000 ... 6F at 0)
- **The spine**: 5F's teak rack (five numbered slots, a '?' in each) stands at the right of every question station (6A-6D, x + 830
  .. x + 1,830) and fills one card ticket at a time (`RackTicket`: its number in a printed box, the question in Karma), sliding in on
  the question's ordinal word ("First", "Second", "Third", "Fourth", "Fifth"), edged yellow while asked: 1 WHOSE? / 2 WHICH MEASURE?
  / 3 AVERAGE OR MEDIAN? / 4 WHOSE NUMBERS? / 5 WHICH YEAR?. The habits are a blue enamel board (`HabitBoard`, the platform boards'
  style) at the right of 6E-6F: 3 HABITS / 1 COMPARING LIKE WITH LIKE / 2 WEIGHING THE PAPERWORK / 3 TRACKING PAY AGAINST PRICES
  (gerunds: habits, never orders; none is a phrase the voice says), each lit on its word ("Comparing", "Counting", "checking").
- **6A (80-82) 5 QUESTIONS · 3 HABITS** (lit on "five") with NOT ADVICE (yellow, on "advice"); 1 FIGURE = 1 IN 100 WORKERS; 1C's three
  lanes come back empty ("??" counts) and fill on their words: 24 blue on "Salaried", 56 terracotta on "self-employed" (the last 16
  paler, as 1C), 20 green on "casual", each with its share label and count; **P01** (a market in India, CC BY 2.0) beside the
  self-employed lane as that world, a terracotta rule under it, A MARKET IN INDIA / PHOTO: SHANKAR S. · CC BY 2.0 beside it; line 82:
  the salaried lane boxed on "salaried", 23.6% OF WORKERS on "four" and THE SALARIED 24 ONLY; `F.C_NOTE` source.
- **6B (83) EACH WORLD, ITS OWN UNIT**: 1D's month page, 30-day strip and cash tin, day sheet fill in their world's colour on
  "month's", "thirty", "single", each with its unit (₹ / MONTH, ₹ GROSS / 30 DAYS, ₹ / DAY WORKED) and chapter I's average (₹22,699,
  ₹14,861, ₹453, lit with its object); "≠" between them; 3 UNITS · NEVER ADDED · NEVER ONE SCALE (yellow); AVERAGE · D_SRC.
- **6C (84) 2D's queue** (100 ADULTS · LOWEST TO HIGHEST INCOME; two rows of 50 pale adults): no. 90 ringed, THE AVERAGE: ONLY NEAR
  NO. 90 and the AVERAGE bar with ≈ ₹2.35 LAKH on the first "average"; no. 50 ringed, NO. 50 · THE MEDIAN and the MEDIAN bar with ≈
  ₹1.05 LAKH on "median" ("?" before); two copies of the median bar along the average bar and **MORE THAN 2×** on "twice" (₹2,34,551 ÷
  ₹1,05,413 = 2.2× · COMPUTED); `F.WIL_TAG` (RESEARCH ESTIMATE · INCOME PER ADULT · NOT SALARY · 2022-23 · PUBLISHED MAR 2024) lit on
  "adult"; the axis note and S2D_SRC.
- **6D (85-86) THREE SOURCES**: three manila labels lit on "official", "research", "tax" (OFFICIAL SURVEY · PLFS 2025 · HOUSEHOLDS /
  SELF-REPORTED · JAN-DEC 2025; RESEARCH ESTIMATE · WORLD INEQUALITY LAB / INCOME PER ADULT · 2022-23; TAX RETURNS · INCOME TAX DEPT
  / FILERS ONLY · AY 2021-22), the platform mirror (4F / 5E's) showing a generic return with a glint on "tax"; MOST NEVER FILE on
  "never"; DIFFERENT PEOPLE, / DIFFERENT MEASURES, / DIFFERENT YEARS as line 85 ends. Line 86: 3B's two lines small (PAY VS PRICES ·
  INDEX, 2022 = 100; pay blue, prices white, 2025 dashed and hatched), the years lit on "year", AS PAID +11.1% on "before", the 2024
  point ringed and AFTER PRICES: REAL +0.2% on "after" (2022-24 · COMPUTED · 2025: NEW DESIGN); S3B_SRC.
- **6E (87-89) SAME JOB · SAME PLACE** (habit 1, the heading lit on "same"): IV's two ratios as small bar pairs (PLACE ≈ 1.5×, JOB ≈
  4.1×; RATIOS COMPUTED · PLFS 2025 · JAN-DEC 2025); a generic folded newspaper (`Newspaper`, ILLUSTRATION: grey bars, no text)
  struck yellow on "not", ONE HEADLINE AVERAGE / MIXES BOTH on "headline". Habit 2: PAY = ₹ + PAPERWORK on "paperwork"; SHARE WITHOUT ·
  NON-FARM SALARIED EMPLOYEES · 2025; 4D's three 100-cell squares named on their words (CONTRACT on "written", PAID LEAVE on "paid",
  SOCIAL SECURITY on "pension", with PF/PENSION · HEALTH), the last two painting in with their shares (47.3%, 51.7%, as 4D); line
  89: the contract square boxed and painted in, **58.2%** on its yellow block on "half" ("?" before), NON-FARM SALARIED EMPLOYEES ·
  2025; NO WRITTEN CONTRACT painted as line 89 ends (the line says it); S4D_SRC.
- **6F (90-92) PAY VS PRICES, YEARLY** (lit on "once"; the board's habit 3 on "checking"): 3C's three bars (2022 · AS PAID ₹19,316;
  2022 PAY · AT 2025 PRICES, its price part hatched on "consumer", ₹21,889 on its yellow block on "index"; 2025 · AS PAID ₹22,699, its
  price part hatched and its real part yellow: PRICES / REAL); line 91: the 2022-pay-at-2025-prices guide drawn down on "raise", A
  SMALLER RAISE · ILLUSTRATION · NO REAL VALUE as a darker bar that stops short of it, the gap hatched yellow and SHORT OF THIS LINE:
  REAL PAY FALLS on "fall" (line 91 re-worded); line 92: `F.EDUCATION` painted in the world on "learning", HOW THE SURVEY COUNTS with
  HOUSEHOLDS' OWN ANSWERS / A SAMPLE, NOT A COUNT / DATED: JAN-DEC 2025 ticked on "self-reported", "sampled", "dated" (line 92
  re-worded); the yellow arrow out LEFT on "dated"; Veil at E(92) + 0.1.

### The finale (`chapters/finale.py`)
- U6's payoff is the STAGE-4 override (CLOSED · VI · QUESTIONS TO ASK / WHOSE? WHICH MEASURE? WHICH YEAR? / 5 QUESTIONS · 3 HABITS ·
  NOT ADVICE: stage 1's accent plate said line 95's words early), slid in early and fast as U1-U5 (from E(92) - 0.20 over 0.40 s; its
  flash as the camera lands); the camera glides from 6F to U6 (E + 0.45), holds to E + 1.30 (the whole board reads about a second),
  then **ONE lift-off** (16 keys, log zoom, smoothstep, about a fixed point, 1.25 s) to the whole station at `ctx.Z_END`, centred at
  `ctx.END_AT` (6.5-53.5 % across; the platforms 22-55 % down). Every station's small type fades from t_go + 0.25 (Txt / Num get a
  t_out; other items through `items.type_fade`; U6's at t_go + 0.7); the veils lift (the six platforms read evenly); the board's
  legend card (it sat over U6) is left out. The frame-fixed disclaimer ends at the finale's start (asserted gone before the end screen).
- **Chapter I's hundred** comes back above the station (10 × 10 at 11.6 px a square, top left, pale), with AVERAGES · PLFS 2025 ·
  JAN-DEC 2025 (20.6 px caps) and three rows count · figure · unit (23 px caps, each in its world's colour, "?" until its word):
  line 93: the first 24 fill blue on "Twenty-two" and **24 · ₹22,699** lands, **/ MONTH** on "month"; 1A is ringed in the world on
  "true" and 1B's three open-question tickets are punched (silent); a yellow bracket beside the 24 on "four". Line 94: the next 56
  fill terracotta, **56 · ₹14,861** on "fourteen", **GROSS / 30 DAYS** on "gross"; the last 20 fill green, **20 · ₹453** on "four
  hundred", **/ DAY WORKED** on "day". Line 95: a wave over the hundred on "hundred", the three rows underlined yellow on "three",
  **NO SUM · NO SINGLE FIGURE** under the station on "never" (no sum and no single figure are shown; not words of the line). From
  E(93) + 0.2 the closing rows under the station at 63.0 / 66.1 / 69.2 / 72.3 %: FOR EDUCATION ONLY (26 px caps) / NOT FINANCIAL OR
  CAREER ADVICE / EVERY FIGURE DATED AND SOURCED / TAX RULES CHANGE (24 px caps; `F.END_ROWS`, the first row on two lines).
  Everything ends left of 54 % (asserted at the landing and the end zoom). A slow 1.2 % push-in to the end; fade-out 0.6 s.

### Sound
- Effects (`finale._sound` re-voices the items' own cues by item class (`VOICE`) and adds placed cues; `make_sfx.py` synthesises
  THE PLATFORMS AT 7:40 and writes `audio/sfx.wav` (24-bit PCM) and `sfx_cues_final.json`): **155 cues** (188 built, 33 left out
  below 0.012; the guard turned none down: every word already kept 8 dB): platform 46 (the platform at 7:40 under the whole film from
  the end of line 1: an open-air bed 60-400 Hz, the overhead wires' faint hum; in some segments a train passing far off, the rails
  ticking, **only in the pauses between words**; 12 s segments every 10 s), air 38 (camera glides; the lift-off), roller 19 (a paint
  roller: yellow blocks, painted bars), paper 12 (slips, day sheets, pages), dabs 7 (a stencil brush: figures, lanes, cells), tin 7
  (the tin plates sliding into the U indicator boards, 4B's mini board), steps 6 (footsteps on the footbridge's steel plate at each
  turn and from 6F to U6), bell 5 (a small station bell as each J numeral lights), tick 4, thump 4 (rubber stamps), clip 3 (the
  ticket clipper: answers A, B, C), tap 2, brush 1, **horn 1** (a far train horn, once, soft and low-passed, in line 92's 3 s gap as the
  camera lifts off over the whole station). The hook (line 1) is the voice alone; restraint as L036-L041 (one of a kind per gap, 0.12 s
  between hits, no small tick on a line's first word (so chapter VI's ticket slides, on the ordinal words, are silent), the gender
  lines 58-61 sparser and softer); hits nudged into the gaps between words; no cash register, no siren, no announcement voice, no
  crowd chatter, no sting.
- Score (`make_score.py`, made in code): **"a platform in the morning": a soft nylon-string-like figure (Karplus-Strong strings, a
  soft thumb, a warm body, under 2.5 kHz) in a two-beat rail rhythm (ta-ta on beats 1 and 3, like wheels over the rail joints), a
  warm sarangi-like bowed line (formants near 650 / 1,300 Hz, a glide into each note, a late vibrato, under 2.2 kHz) for the still
  moments, a soft muted-piano-like chord on each bar's first beat and a very quiet felt-hammer tick pair on beat 4 like rail joints, in
  E major at 88 bpm**: I and II bright and curious (E - B/D# - C#m7 - Amaj7; A - E/G# - F#m7 - B7sus4; the full figure, the tick), III
  thoughtful (C#m7 - Amaj7 - E - B, the figure halved, the sarangi, no tick), **IV turns to C-sharp minor with fewer notes** (C#m - A -
  F#m7 - G#sus4: the low string on 1 only, a softer piano, no tick; the gender lines 58-61 held LEVEL: the sarangi alone, no new chord,
  the pre-duck held; `mix_final.py`'s steady duck key), V steady (E - A/E - B/D# - E, the tick back), VI calm and practical (Amaj7 - B -
  G#m7 - C#m7; the sarangi for the habits from line 87); turns: a muted-piano chord under each payoff and the next chapter's root on
  the low string as its numeral lights; the finale: Amaj7 under the lift-off (held 8 dB down: no swell), F#m9 on "Twenty-two", B7sus4
  on "fourteen", Amaj7 on "hundred", **Emaj9 on "all"** (456.03 s, the last word): a slow strum up the chord, a low E and the sarangi's
  G#, 4 dB lower after the voice, faded with the picture. Low-passed at 3.2 kHz (energy above 4 kHz 1.1e-7 of the total); 8 dB
  pre-duck, −20 dB above 650 Hz under every word, soft words −12 dB, no new chord in the 0.45 s before a line. Not L025-L041's
  instruments, keys or tempi (the brief's example followed).
- Mix (`mix_final.py`: the skill's mix_soundtrack.py imported unedited, limiter at 0.78, the steady duck key over lines 58-61;
  `--music audio/score.wav --music-db -6 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4`) ->
  **−15.0 LUFS integrated, true peak −2.7 dBTP, LRA 2.7**. Per word (`word_mask35.py`, voice vs score + effects in 1-4 kHz, read
  through ffmpeg): **0 of 1,364 words under 8 dB, 0 under 10 dB** (the closest 18.0 dB, line 27's first word); the ducked score
  alone: 0 under 10 dB. `tools/noise_scan.py out/final_captions.mp4`: **0 / 1847**.
- Whisper medium.en (beam 5; soundfile -> numpy) on the final mix, line by line (`mix_check35.py`,
  `scratchpad/L042/s4/mix_check.json`): mean 0.981 (the scorer counts number formats, "labor" and "core" as misses), 77 of 95 lines
  at 0.97 or more; **every line hears the same in the mix as in the bare voice except 38 and 55**: 38 "The top 10th of adults" (the
  bare voice "tenth": a number format, not masking; every word keeps 10+ dB) and 55 (the mix hears it better than the voice). The
  lines stage 1 asked for, on the final mix: **21** "Days worked very, so a day's wage is not a month's pay" (= the bare voice: the
  narrator's "vary"; the captions read "vary"), **53** "So did pay beat prices? Barely until 2025" (exact). "core" for crore in 10,
  69, 74 (= the bare voice: Whisper's blind spot; the captions read "crore"). No word is masked by the effects or the score.

### Continuity pass
- On the render (`out/review_sheet24.jpg`, `out/review_stations.jpg`, `out/review_six.jpg`, `out/review_turns.jpg`,
  `out/review_end.jpg`, `out/review_captions.jpg`, `out/strips_ch06.jpg`, `out/contact_ch06.jpg`, `out/contact_ch07.jpg`): the three
  open questions stay answered the same way (NEW tickets punched in 1F, 2F, 3F; 1B's three punched in the whole-world view); 5F's
  rack hands over to VI and fills; 1C's lanes return in 6A, 1D's objects in 6B, 2D's queue in 6C, 3B's lines in 6D, IV's ratios in
  6E, 4D's squares in 6E, 3C's bars in 6F, 4F / 5E's mirror in 6D, 1A's hundred in the finale; every U payoff and J numeral reads
  (U1-U6 in while the camera rests; J2-J6 lit). Chapters 1-5 needed no change. U2 and U5 keep their overrides, U1 / U3 / U4 stage 1's
  drafts, U6 the STAGE-4 override.
- The cut: `camcmp42.py` (camera and focus identical for frames 0-11,334 between the stage-3 placeholder build, rebuilt in
  `scratchpad/L042/s4/ph/`, and the real one) and `pixcmp42.py` (frames 300, 5,000, 9,000, 11,000, 11,300, 11,334 pixel-identical), so
  chapters 1-5 were rendered while chapter 6 was built.

### Render and review
- `render_final.py` (detached with `nohup setsid`): 31 chunks of ~420-455 frames, a fixed cut at frame 11,335 (377.83 s, the 5 -> 6
  turn's mid-point), 1920x1080, crf 18. Chapters 1-5's 24 chunks in 1,970 s on 3 workers (while chapter 6 was built); c024 and the 6
  chunks of chapter 6 and the finale in 594 s; joined losslessly and muxed with `audio/mix.m4a` -> **`out/final.mp4`: 13,855 frames,
  461.83 s (7:41.8), 1920x1080, 30 fps, 1.20 GB**.
- Reviewed on the render: 24 evenly spaced frames, the stations the brief named (1A at frame 0 and with the 24 lit, 1C, 1D, 1E, 2B,
  2D, 2E, 3B, 3C, 3D, 4A, 4C, 4D, 4E, 5B, 5C, 5D), 6A-6F at two moments each, every turn (U1-U5, J2-J6, U6, the lift-off, the landing),
  the captions and the end window (12 frames 445.8-461.7 s). **End screen measured** (`endcheck35.py`, the right 40 %, full height,
  every 0.5 s from 445.828 s on `out/final.mp4`): only the dark: the largest local edge 5.8 luminance levels (grain; type gives 100+),
  mean luminance 16.0. checks42 over 376-462 s: **0 findings** (and 0 over 0-380 s); rule442 1-95: only the four RECREATION quotes
  (30, 37, 52, 72); make_beats: 0 warnings.
- Found and fixed on the render (c030 re-rendered, 109 s): **/ DAY WORKED lit on "days"** of line 94 ("thirty days", 449.29 s) before ₹453 landed (W(94, "day") is a substring match): now `nth=1`, checked on the re-render (449.72 s "?? ₹???" with no unit, 449.88 s 20 · ₹453, 450.84 s / DAY WORKED). Every other W() word of VI and the finale checked against earlier words of its line.
- Found and fixed during the build (dev probes and 1080p stills, before the render): 6A's photo too small and the lower half empty
  (lanes lower, the photo larger, the credit under it); 6B's objects small and the lower half empty (larger objects, chapter I's
  averages under their units); 6C's "NO. 100" under the average tag and MORE THAN 2×'s working under the rack (moved); 6D's chart
  heading over its lines and the labels crowding the note (the chart re-laid, the note on three lines), the slips' third lines
  running off the slips (taller slips); 6E's squares' names on the source line and an arrow across two squares (squares smaller and
  higher; the contract square boxed instead); 6F's labels colliding with the survey lines and SHORT OF THIS LINE crossing the
  right column (re-laid); the legend card showing at 6F's left edge (left out, as L041); the "?" in a rack slot overlapping its sliding
  ticket (gone before the ticket arrives); Kanit labels at 19.4 px caps (70); the finale's header under 7 % / 20 px caps (lowered,
  20.6 px); F.EDUCATION too wide for one closing row at 26 px caps (two rows); U6's accent plate typed line 95's words early (override).
- Captions: `burn_captions_end.py` (the skill's highlighter style, imported unedited; end-screen chunks centred under the station at
  30 % and kept left of 58 %; a figure never split from its unit; names never split: Periodic Labour Force Survey, International
  Labour Organization, World Inequality Lab's, consumer price index, Code on Wages, gross total income, Labour Codes, statistics
  ministry's, 21 November, tax years) -> **`out/final_captions.mp4`** (1.06 GB, 13,855 frames, 653 s on 3 workers, burned again after the c030 fix; the
  burner's parts in `out/burn` deleted); `out/captions.srt` (275 cues; the text is script.json's: ₹ with lakh / crore (6.37 crore, 61.6 crore), "Labour",
  "vary" (line 21), "pay beat prices" (line 53), 2025-26 / 2026-27, whatever Whisper hears).

### Thumbnail and pipeline
- Compared at 540 px wide (`scratchpad/L042/s4/thumbcmp.jpg`): (a) 1A's hook at **18.0 s** (everything landed and still: the yellow
  ₹22,699 / A MONTH block, AVERAGE SALARY · REGULAR WAGE/SALARIED EMPLOYEES and its dated source, the 10 × 10 grid with 24 figures lit
  blue, 23.6% OF WORKERS; before the block slides and before the '?' marks appear) and (b) 2D's MEDIAN ≈ ₹1.05 LAKH vs AVERAGE ≈ ₹2.35
  LAKH (155.6 s: the figures small at phone size, and WIL's income per adult is not the title's promise). `tools/film_thumb.py` takes a
  long film's frame as is (time only). **Chosen: (a) at `thumb_t` 18.0 s**: the title's number in big type on the yellow block and the
  contrast it promises (24 of 100 figures lit: who earns it); no person, no logo.
- `python3 tools/film_spec.py films/L042_india_salary` -> `pipeline/specs/L042_india_salary.json`, `output/L042_india_salary.mp4`
  (re-encoded crf 21 from the captioned master: 603 MB, 13,855 frames; noise_scan 0 / 1847), `output/L042_india_salary_thumb.png`
  (1440 × 810, 1.88 MB < 2 MB; looked at, at 540 px: no "?", nothing mid-move), `output/L042_india_salary_chapters.txt`: **16
  chapters, the first at 0:00, the shortest 13 s**: 0:00 Average salary in India: ₹22,699 a month · 0:20 Three questions · 0:33 61.6
  crore workers, three worlds · 1:00 Three units that never add up · 1:30 Cities vs villages · 1:46 Average vs typical: pay by job ·
  2:11 Median vs average: the middle adult · 2:36 The top 10% and the bottom half · 2:58 Pay vs prices, 2022 to 2025 · 3:43 Six years
  on: the older survey · 4:12 What moves earnings: place, job, gender · 4:50 Paperwork and the Labour Codes · 5:25 The tax mirror: who
  files returns · 5:55 The ₹12 lakh nil-tax line · 6:18 Five questions to ask of any average salary · 7:20 Recap: ₹22,699, ₹14,861
  and ₹453 (the last two re-titled in meta.json to be plain and searchable; stage 1's were "Five questions, three habits" and "One
  number never described them all").
- meta.json's description: the first sentence dated ("the official figure for January-December 2025 is ₹22,699 a month") and
  "misleads" softened to "can mislead"; every other item kept (the three measures, average vs median with WIL as a research
  estimate, the computed-figures note, the dated figures (PLFS released 27 Mar 2026; WIL 2022-23; ITR AY 2021-22 / AY 2023-24; the
  nil-tax limit "under the rules for the tax years 2025-26 and 2026-27"; "Tax rules change: a Union Budget can change them"), short
  sources with dates, "For education only. Not financial or career advice.", the hashtags); no "now", "today", "current" or "this
  year" (asserted). Measured as `pipeline/upload.py` `build_body(spec, chapters=<chapters.txt>, privacy="private",
  publish_at="2027-02-10T18:00:00Z")` builds it (run from `pipeline/`; `scratchpad/L042/s4/description_final.txt`): **3,734 bytes**
  (under the 4,700 asked; limit 5,000), the photo credit at full level (the spec's photo `assets/photos/india_vegetable_market.jpg` and
  its `.json` exist in the repo: no gap), the recreations line added by film_spec; the localized ones 4,075-4,485 bytes (hi the longest).
- Disk: the 720p drafts `out/draft_ch0*.mp4` deleted at the start; the render chunks deleted once `out/final.mp4` and
  `out/final_captions.mp4` existed and were reviewed (`out/final_chunks.json` keeps the plan; `render_final.py` re-renders all 31 to
  join again); the burner's parts deleted. Kept: `out/final.mp4`, `out/final_captions.mp4`, `out/captions.srt` and the small review
  files (`out/contact_ch06.jpg`, `out/contact_ch07.jpg`, `out/strips_ch06.jpg`, `out/review_*.jpg`, `out/landcheck_ch06.jpg`). No job
  left running.

### Unsure (stage 4)
- **The finale's hundred is small** (11.6 px squares at 1080p: the band above the whole station is about 150 px tall); it reads as a
  waffle of three colours; the three rows carry the figures at 23 px caps. 1A itself is ringed in the world.
- **6B and 6F show recap figures** (chapter I's three averages; 3C's ₹19,316 / ₹21,889 / ₹22,699) that the lines do not speak: they
  light with their objects (6B) or stand from arrival (6F) as recaps, with their units, sources and COMPUTED labels; ₹21,889 lands on
  "index" ("?" before). 6E's 47.3% / 51.7% are 4D's figures, lit as their squares paint in.
- **"A SMALLER RAISE"** in 6F is an ILLUSTRATION with no real value (a bar that stops short of the 2022-pay-at-2025-prices guide).
- **"HOUSEHOLDS' OWN ANSWERS · A SAMPLE, NOT A COUNT · DATED: JAN-DEC 2025"** re-words line 92's "self-reported, sampled, and dated"
  (the survey is a household sample survey; its sampling note is R1).
- **The true peak is −2.7 dBTP** (the brief: about −1.5 to −2.5): raising the pre-loudnorm limiter (0.72 -> 0.78) did not move it; the
  loudness is −15.0 LUFS as asked.
- **The effects are sparse** (155 cues; chapter VI's ticket slides fall on the lines' first words and are silent by the rule).

## Done (stage 3, 1 Jan 2027 UTC)

- `chapters/ch04.py` and `chapters/ch05.py` (below); hero / typed of lines 55-79 (`heroes42_s3.py`, the typed strings built from
  facts.py; labels lit only after a line because that line says their words are listed under the next line; make_beats **0
  warnings**; id / text / spoken / gap_after of all 95 lines asserted unchanged against `script_voiced.json`; only `hero` / `typed`
  of lines 55-79 changed (checked against a copy taken before); fact_notes untouched; the frozen voice files' md5s re-checked OK
  against `tools/long_film/L042/voice_hash.txt`; narration.m4a md5 0ae5044d74671331f4e839a49e5bbf68).
- **facts.py: a STAGE-3 BLOCK** (`insert_block42_s3.py` + `facts/stage3_block.py`, between `# >>> STAGE-3 BLOCK BEGIN` / `# <<<
  STAGE-3 BLOCK END`, above the "later stages" line; the script asserts everything outside the block, the STAGE-2 block included,
  equals stage 2's md5 1b722ab8...). **md5 of facts.py after stage 3: 46b805789efdd6f29bbed718e555d4ed** (= stage 4's protected base). The block
  holds every on-screen string of IV-V, computed and asserted: `_x` (≈ 1.5×), `SRC_S11`; `S4A_*` (rows ₹26,247 / ₹17,841, 1F's
  grid labels 48 / 14 IN 100 WORKERS SALARIED, ≈ 1.5× with ₹26,247 ÷ ₹17,841 = 1.47 · COMPUTED, ticks), `S4B_*` (reuses S2B_ROWS
  / S2B_RATIO ≈ 4.1×), `S4C_*` (₹18,353 / ₹24,217, ≈ ₹76 PER ₹100 with ₹18,353 ÷ ₹24,217 = 0.76 · COMPUTED, GROUP AVERAGES, DIFFERENT
  JOBS, PLACES, HOURS, NOT “EQUAL WORK, LESS PAY”, hours 42.9 / 50.8 HOURS, `S4C_CELLS` 52, +7.9 HOURS, PER HOUR ≈ ₹90 PER ₹100 with
  EARNINGS ÷ HOURS, EACH GROUP · COMPUTED / ROUGH: PAY AND HOURS ARE SEPARATE QUESTIONS; asserted = `per_hour_ratio_regular`, "roughly
  ten percent"), `HRS`, `C25`, `S4D_*` (58.2% / 47.3% / 51.7%, the social-security note, Statement 10 source), `S4E_*` (IN FORCE 21
  NOV 2025, the letter label and ILLUSTRATION note, THE FLOOR WAGE · BASED ON MINIMUM LIVING STANDARDS · A METHOD, NOT AN AMOUNT
  (asserted: `CODE_ON_WAGES["floor_wage_amount"] is None`, the PRS / PIB words in _DOC), SRC_RULES, SRC_CODES, THE EARLIER FLOOR ₹176
  / A DAY with SRC_NFLMW, the plates 21 NOV 2025 / 8 MAY 2026 / MAR 2021), `S4F_*`, `S5A_*`, `S5B_*` (3.36 / 6.37 CRORE, ≈ +90% with
  6.37 ÷ 3.36 CRORE = 1.90 · COMPUTED, 3.47 CRORE, ₹5 LAKH OR LESS A YEAR, 54.5% OF THESE RETURNS · COMPUTED, the measure, the card
  header and `S5B_CARD` = the department's sentence, `_card()`-checked), `S5C_*` (≈ ₹7 LAKH / A YEAR, FILERS ONLY, AN AVERAGE, NOT A
  MEDIAN, the scale ₹0 .. ₹1 CRORE (asserted over 14× the average), OVER / 2.16 LAKH, SRC_CRORE, AY 2023-24: NOT COMBINED WITH AY
  2021-22), `S5D_*` (₹22,699 vs ₹1,00,000 a month, ₹12 LAKH / A YEAR, ₹12 LAKH ÷ 12 = ₹1,00,000 A MONTH, ≈ 4.4× with ₹1,00,000 ÷
  ₹22,699 · COMPUTED, NIL-TAX LIMIT, `S5D_DATE` NEW REGIME · TAX YEARS 2025-26 AND 2026-27 (asserted inside SRC_TAX), SALARIED
  TAXPAYERS: ₹12.75 LAKH WITH THE STANDARD DEDUCTION, TAX LINE: UNION BUDGET 2025-26, 1 FEB 2025), `S5E_*`, `S5F_*`, and
  **`PAYOFF_OVERRIDE.update({5: ...})`** = (CLOSED · V · THE TAX MIRROR / RETURNS MIRROR THE FILERS / NIL-TAX LIMIT ≈ 4.4× SALARIED
  EARNINGS · COMPUTED): stage 1's accent plate compared "₹12 LAKH" (a year) with "THE AVERAGE SALARY" (a month) without units or
  concepts. U4 keeps stage 1's draft. No number typed by hand in the chapters (the only literal strings there are the rack's slot
  numbers 1-5, "₹0", "?" and "≠").
- `items.py`: new items at the END (listed in the module docstring under "Written for L042 (stage 3)"): `draw_person` / `PersonFig`
  (a station-sign person; `skirt=True` the usual sign for women; same colour and size for both), `ClockFace` (a station clock whose
  hands sweep), `CellSquare` (a 100-cell square, fractional fill, painting in row by row), `draw_form` / `ReturnForm` (a generic form,
  ILLUSTRATION: grey rows, one row boxed), `LetterOut` (an envelope; a generic letter slides out), `PlatformMirror` (the convex
  platform mirror: a reflection fades in, a glint sweeps; kind 'form' or 'slips'), `BookingWindow` (a teak booking window with an
  enamel sign), `SlipStack` (returns edge to edge as a bar; a tinted part), `DatePlate` (a steel plate, its date painted on its
  word). The stage-1/2 items are unchanged.
- `photos.json` `recreations`: R4 (the department's caveat, PIB / Ministry of Finance ITR release of 26 Oct 2023); `credits.md`
  updated.
- Helper scripts: `insert_block42_s3.py`, `facts/stage3_block.py`, `heroes42_s3.py` (scratchpad and `tools/long_film/L042/`, README
  updated).

### What chapter 4 contains (`chapters/ch04.py`, IV · WHAT MOVES EARNINGS, row 4, y 9,000, running LEFT, 4A at x 27,000 ... 4F at 0)

- **4A (55-56) CITIES VS VILLAGES** (REGULAR WAGE/SALARIED · AVERAGE ₹ / MONTH · 2025 · ONE SCALE FROM ₹0): 1F's two grids come back
  (pitch 55; cities 48 lit on "cities", villages 14 on "villages"; GRIDS: CHAPTER I · USUAL STATUS · ROUNDED); two blue bars on one
  scale (lanes laid out, "?" blocks): ₹26,247 on "twenty-six", ₹17,841 on "seventeen"; line 56: one yellow copy of the villages bar
  along the cities bar + a dashed remainder, ≈ 1.5× on "half" (₹26,247 ÷ ₹17,841 = 1.47 · COMPUTED); PLFS 2025 · STATEMENT 11 source.
- **4B (57) JOB GROUPS · CHAPTER II**: 2B's nine bars roll back on small (names; the two ends named larger with their values); four
  yellow copies of the lowest bar along the highest on "spanned"; ≈ 4.1× on "four" (₹50,408 ÷ ₹12,270 · COMPUTED); TABLE 51 source.
- **4C (58-61) WOMEN AND MEN · SALARIED AVERAGES** (₹ / MONTH · ONE SCALE FROM ₹0 · PLFS 2025 · STATEMENT 11 · 2025). **Chapter IV's
  revealing move**: the camera arrives CLOSE (zoom 1.20) on the earnings: a woman and a man painted as station-sign figures (same
  blue, same size), ₹18,353 on "eighteen", ₹24,217 on "twenty-four"; line 59: the men's bar beyond the women's hatched, a dashed
  guide, ≈ ₹76 PER ₹100 on "seventy-six" (₹18,353 ÷ ₹24,217 = 0.76 · COMPUTED), GROUP AVERAGES on "group", three small pictures (job
  bars, a 3 x 3 of figures, a clock) on "jobs", "places", "hours"; DIFFERENT JOBS, PLACES, HOURS painted as line 59 ends. Line 60: the
  camera pulls back to reveal HOURS ACTUALLY WORKED A WEEK (laid out off frame: two station clocks and two rows of 52 hour cells): the
  clocks' hands sweep as the cells fill to 42.9 and 50.8 HOURS; a dashed guide, a bracket and +7.9 HOURS on "eight"; PER HOUR ≈ ₹90
  PER ₹100 on "ten" (EARNINGS ÷ HOURS, EACH GROUP · COMPUTED / ROUGH: PAY AND HOURS ARE SEPARATE QUESTIONS; 1 CELL = 1 HOUR · PLFS 2025 ·
  STATEMENT 14). Line 61: NOT “EQUAL WORK, LESS PAY” (yellow) on "not".
- **4D (62-63) PAPERWORK · NON-FARM SALARIED EMPLOYEES** (1 CELL = 1% OF EMPLOYEES · 2025): three 100-cell squares paint in row by
  row: NO WRITTEN CONTRACT 58.2% on "fifty-eight", NO PAID LEAVE 47.3% on "forty-seven", NO SOCIAL SECURITY 51.7% on "fifty-one"
  (names ghost until their line; NO SOCIAL SECURITY: NONE OF PF/PENSION, GRATUITY, HEALTH/MATERNITY with the last); PLFS 2025 ·
  STATEMENT 10 source. No 2024 figure is shown (the optional ghost was left out).
- **4E (64-66) THE LABOUR CODES**: a manila envelope; a generic appointment letter (grey rows, a signature line; ILLUSTRATION · A
  GENERIC LETTER · NO REAL TEXT) slides out on "appointment", EVERY WORKER: AN APPOINTMENT LETTER on "letters"; three steel date
  plates (empty until their word): 21 NOV 2025 on "twenty-first" (LABOUR CODES IN FORCE / APPOINTMENT LETTERS · A FLOOR WAGE), 8 MAY
  2026 on "later" (THE FLOOR WAGE / BASED ON MINIMUM LIVING STANDARDS / A METHOD, NOT AN AMOUNT; FLOOR-WAGE METHOD · RULES OF 8 MAY 2026
  at the foot), MAR 2021 on "old" (THE EARLIER FLOOR, ₹176 / A DAY on "seventy-six", NON-STATUTORY · AS STATED MARCH 2021, NON-STATUTORY
  boxed on "advisory"); CODE ON WAGES · IN FORCE 21 NOV 2025 painted after line 65 (which says "Code on Wages"). No amount, no
  minister, no praise.
- **4F (67)**: WHAT MOVES EARNINGS · SALARIED, 2025 in four lines (PLACE: CITIES ≈ 1.5× VILLAGES / JOB: TOP GROUP ≈ 4.1× LOWEST /
  GENDER: ≈ ₹76 PER ₹100 · GROUP AVERAGES / PAPERWORK: 58.2% NO WRITTEN CONTRACT; RATIOS COMPUTED · PLFS 2025); the platform's convex
  mirror shows a generic tax return (TAX RETURNS · ILLUSTRATION) with a glint on "mirror"; NEXT: V · THE TAX MIRROR and the yellow
  arrow out LEFT; Veil at E(67) + 0.1. Then scene.py's turn (U4: stage 1's draft; J5).

### What chapter 5 contains (`chapters/ch05.py`, V · THE TAX MIRROR, row 5, y 12,000, running RIGHT, 5A at x 0 ... 5F at 27,000)

- **5A (68) WHO FILES A RETURN?**: 100 painted workers, pale (100 WORKERS · 1 FIGURE = 1 IN 100 WORKERS); MOST NEVER FILE on "never";
  RETURNS ARE COUNTED AS RETURNS, NOT WORKERS / DIFFERENT COUNTS, DIFFERENT YEARS · NO SHARE COMPUTED; an EMPTY queue lane marked TAX
  RETURNS and an arrow to the next station (no figure walks: no share of workers is implied).
- **5B (69-72) INDIVIDUAL TAX RETURNS** (INCOME TAX DEPT · AY 2021-22 · RELEASED OCT 2023): a teak booking window (RETURNS); returns as
  slip stacks on one scale: AY 2021-22 rolls out, 6.37 CRORE on "six point"; line 70: AY 2013-14 rolls out (3.36 CRORE), ≈ +90% on
  "ninety" (6.37 ÷ 3.36 CRORE = 1.90 · COMPUTED); line 71: the first 3.47 crore of the slips tint yellow on "half" with a bracket, 3.47
  CRORE on "three point", ₹5 LAKH OR LESS A YEAR and MORE THAN ₹5 LAKH on "five", 54.5% OF THESE RETURNS · COMPUTED; GROSS TOTAL INCOME
  DECLARED / ONE RETURN ≠ ONE WORKER after line 71; line 72: R4 (INCOME TAX DEPT · ITR DATA · 26 OCT 2023; the department's sentence,
  RECREATION · REAL WORDS) laid out from arrival, its lines marked on "taxable" and "filing".
- **5C (73-74) AVERAGE GROSS TOTAL INCOME** (INDIVIDUAL RETURNS · AY 2021-22 · RELEASED OCT 2023). **Chapter V's revealing move**: the
  camera arrives CLOSE (zoom 1.20) on a generic return (A RETURN · ILLUSTRATION · NO REAL TEXT): its total row boxed on "declared", ≈ ₹7
  LAKH / A YEAR on "seven" (AN AVERAGE, NOT A MEDIAN), FILERS ONLY stamped (violet, on the cream form) and ONLY PEOPLE WHO FILED on
  "filers"; on "At the very top" it pulls back to a tall rupee scale from ₹0 (₹ DECLARED A YEAR · ONE SCALE FROM ₹0): the average as a
  short blue bar at the foot (a dashed connector from the block), the scale draws up to a yellow line at ₹1 CRORE (label on "crore"),
  THE TOP / OVER / 2.16 LAKH on "two point" / PEOPLE DECLARING / MORE THAN ₹1 CRORE A YEAR; INCOME TAX DEPT · AY 2023-24 · TO 31 DEC 2023
  and AY 2023-24: NOT COMBINED WITH AY 2021-22.
- **5D (75-77) EARNINGS VS TAXABLE INCOME** (₹ A MONTH · ONE SCALE FROM ₹0 · DIFFERENT CONCEPTS): SALARIED AVERAGE · EARNINGS, 2025
  ₹22,699 (blue bar, PLFS 2025 source) from arrival; a yellow line painted across the whole platform on "line" (the light follows it),
  NIL-TAX LIMIT; NEW REGIME · TAX YEARS 2025-26 AND 2026-27 painted as line 75 ends; line 76: ₹12 LAKH / A YEAR on "twelve", NIL-TAX
  LIMIT · TAXABLE INCOME, SALARIED TAXPAYERS: ₹12.75 LAKH WITH THE STANDARD DEDUCTION; line 77: the limit's white bar rolls out to the
  line, ₹1,00,000 / A MONTH on "one" (beside the line), ₹12 LAKH ÷ 12 = ₹1,00,000 A MONTH; four yellow copies of the ₹22,699 bar along
  it + remainder and ≈ 4.4× on "four" (₹1,00,000 ÷ ₹22,699 · COMPUTED); TAX LINE: UNION BUDGET 2025-26, 1 FEB 2025. No "now / today /
  current" anywhere.
- **5E (78) A MIRROR OF THE FILERS**: the platform mirror (as 4F) shows a stack of returns (glint on "mirrors"; IN THE MIRROR: RETURNS);
  the 100 workers, pale (100 WORKERS · 3 WORLDS · 3 UNITS); ≠ lit and MOST OF THE 100 ARE NOT IN IT on "not".
- **5F (79) FROM FIGURES TO QUESTIONS**: RETURNS: FILERS ONLY / THE TOP: OVER 2.16 LAKH · AY 2023-24 / TAX LINE ≈ 4.4× · COMPUTED; a teak
  ticket rack with five EMPTY numbered slots, a '?' in each lit on "honestly" (5 QUESTIONS · 3 HABITS · NOT ADVICE); NEXT: VI ·
  QUESTIONS TO ASK and the yellow arrow out RIGHT; Veil at E(79) + 0.1. Then scene.py's turn (U5: the override; J6 -> VI placeholder).

### Checked (stage 3; final code, final timing, words.json)

- `out/contact_ch04.jpg` / `out/contact_ch05.jpg` (a still per line plus extras at the 4C push-in and pull-back, the 4D arrival, the
  5A arrival, the 5C push-in and pull-back); `out/strips_ch04.jpg` (III -> U3 -> J4 -> 4A, every station move, the 4C pull-back, IV ->
  U4 -> J5 -> 5A) and `out/strips_ch05.jpg` (every move, the 5C pull-back, the 5D line, V -> U5 -> J6 -> the VI placeholder): the joins
  are clean; mid-move frames show the benches, handcart, newspaper bundles, fire buckets and the water cooler. 1080p stills of 4A, 4B,
  4C (fullest), 4D, 4E, 4F, 5B, 5C, 5D, 5E, 5F, and 1080p landing crops before / at / after ₹26,247, ₹17,841, ≈ 1.5×, ≈ 4.1×, ≈ ₹76 PER
  ₹100, +7.9 HOURS, ≈ ₹90 PER ₹100, 58.2% / 47.3% / 51.7%, 21 NOV 2025, ₹176, 6.37 CRORE, ≈ +90%, 3.47 CRORE, ≈ ₹7 LAKH, 2.16 LAKH, ₹1
  CRORE, ₹12 LAKH, ₹1,00,000, ≈ 4.4× (scratch files, deleted): "?" (or nothing) before the word, the figure at once, never an
  in-between value; dates appear with their plates; every COMPUTED / ILLUSTRATION / RECREATION / source / date label is present
  where its figure shows. The 720p drafts with the voice **`out/draft_ch04.mp4`** (249.0-325.6 s, 271 s on 3 workers) and
  **`out/draft_ch05.mp4`** (322.0-379.6 s; re-made after the U5 override), frames pulled at the hit words (`out/draft_ch04_frames.jpg`,
  `out/draft_ch05_frames.jpg`).
- `checks42.py films/L042_india_salary 0 380 0.25`: **0 findings** (chapters I-III unchanged too). `rule442.py films/L042_india_salary
  1 79`: only the RECREATION quotes (lines 30, 37, 52, 72: the accepted exception). `make_beats.py`: **0 warnings**. `facts.py`: every
  assert passes. Voice md5s OK. `scene.py`, `chapters/ch01.py` .. `ch03.py` unchanged (md5 as stage 2). All camera keys of IV-V in
  increasing time order (checked on `film.cam_keys`).
  md5 after stage 3: facts.py 46b805789efdd6f29bbed718e555d4ed, items.py 6e959331509671594cd0ded1259fd47a, chapters/ch04.py 757ce7713e166a1f1ba7c7f28ecc0be8, chapters/ch05.py 1b745c39209e8db4b945cc6a176f6d06.
- Fixed after the passes: 4A's grid labels ran into the row names (spaced), its grids were too small to read as people (pitch 50 ->
  55), the axis ran under the ratio's working (shortened), the top right was empty (longer bars); 4C's bottom labels overlapped
  (DIFFERENT JOBS ... under the per-hour block; re-laid out), the hours note ran off the right and hit the 4C code, the push-in put the
  heading at the 7 % line (re-aimed); 4D's source ran off the right (shortened) and the social-security note read as the paid-leave
  one (moved to the foot); 4E's letter note ran into the first plate (moved under the envelope), the rules source showed before line
  65 (lit on "later"), a sub ran past the 5 % margin (shortened); 5B's labels ran under the card (rows moved up), ₹5 LAKH OR LESS and
  MORE THAN ₹5 LAKH showed before "five lakh" (lit on "five"); 5C's FILERS ONLY stamp was yellow on cream (violet), the scale's
  labels collided with the sources and the ≈ ₹7 LAKH mark was 19.4 px caps (re-laid out, 70), its top label ran past the margin (scale
  moved left); 5D's planned close-up could not happen (the voice says "line" 0.34 s into line 75: keys would have run backwards; now
  the whole station with the light following the paint), its date label touched the row label, the ₹1,00,000 inside the bar was crossed
  by the tiles (a block beside the line now) and the tick label sat under the yellow line; 5E's ≠ was too small; bottom-right sources
  at y + 706 overlapped the painted station codes (moved left of them).

### Unsure (stage 3)

- **The women's pictogram** is the standard station-sign figure with a flared tunic (the same colour, size and pose as the men's);
  it reads at phone size; no other difference is drawn.
- **Per hour ≈ ₹90 PER ₹100**: women's and men's averages each divided by their group's average weekly hours (Statement 14); labelled
  COMPUTED and ROUGH (the pay and hours questions differ; hours are weekly, pay is the preceding calendar month).
- **4B** shows all nine names small (the two ends larger) in a 3-s station; **4F / 5F** are 2.6-s stations (recaps of figures that
  already landed, with their COMPUTED labels).
- **5A's lane** is deliberately empty (no figure walks to the window: returns and workers are different counts and years).
- **5C's scale** puts the AY 2021-22 average (≈ ₹7 lakh) and the ₹1 crore threshold on one rupee scale (a threshold has no year); the
  2.16 lakh count (AY 2023-24) is a label above the line, not a bar, and says NOT COMBINED WITH AY 2021-22.
- **5D's ₹12.75 lakh note** (salaried, standard deduction) is screen-only (the research's PIB quote); the voice's "more than four
  times" stays true with it.
- **5F's rack** hands five EMPTY slots to chapter VI (numbers and '?', no question text): stage 4 may fill them in VI (the wording of
  the five questions is VI's) or leave the rack as it is.
- **U5 is overridden** (above); U4 keeps stage 1's draft (PLACE · JOB · HOURS · PAPERWORK / THE CODES: A LETTER, A FLOOR).
- The J5 board's sub (stage 1, FILM BLOCK) shows "THE ₹12 LAKH LINE" before line 76 says it; left as it is (the FILM BLOCK is protected).
- The drafts' sound is the voice only (stage 4 builds the effects; the new items cue "tick" / "slide" / "pencil" / "pop").

## What stage 4 must know (from stage 3)

- **facts.py**: stage 3's protected base md5 is **46b805789efdd6f29bbed718e555d4ed**. Add a STAGE-4 BLOCK the same way (`insert_block42_s4.py`: copy
  `insert_block42_s3.py`, set that md5, rename the markers to STAGE-4; it must assert everything outside its own markers, the
  STAGE-2 and STAGE-3 blocks included, is unchanged). Names bound by stage 3 (scan before adding): `_x`, `SRC_S11`, `HRS`, `C25`,
  `S4A_*` .. `S4F_*`, `S5A_*` .. `S5F_*`, `_limit_m`, `_top`, and **`PAYOFF_OVERRIDE`** (= {2: ..., 5: ...}; extend it with
  `PAYOFF_OVERRIDE.update({6: ...})`).
- **Callbacks left for VI**: 4D's three squares (`CellSquare`, 58.2 / 47.3 / 51.7) for "counting the paperwork as pay" and "more than
  half without a written contract"; 4A's place bars for "the same kind of work and place"; 4C's station-sign figures (`PersonFig`)
  if needed; 5F's rack with five EMPTY numbered slots (ticket rack at (27,000 + 820, 12,000 - 190), 1,700 x 880; VI is on row 6);
  the platform mirror (`PlatformMirror`) for "whose numbers?" (tax returns = filers); 1C's lanes and 1D's objects as stage 2 said.
- **Items to reuse** (stage 3): `PersonFig`, `ClockFace`, `CellSquare`, `ReturnForm` / `draw_form`, `LetterOut`, `PlatformMirror`,
  `BookingWindow`, `SlipStack`, `DatePlate`. ch04 / ch05 keep the local helpers `hold()`, `txt()`, `inlay()`, `land()`, `block()`
  (a yellow block laid out with "?" from q_from).
- **Patterns kept in stage 3**: a label whose words a line says is painted as that line ends (DIFFERENT JOBS, PLACES, HOURS; CODE ON
  WAGES; GROSS TOTAL INCOME DECLARED; the tax years); a key figure and its unit are two items ("₹176" / "A DAY", "≈ ₹7 LAKH" / "A
  YEAR", "OVER" / "2.16 LAKH") so no typed phrase repeats the caption; bottom-right lines at y + 706 stay left of x + 1,740 (the station
  code); a push-in needs at least ~1 s before its word (5D's "line" came 0.34 s into its line: no push there).
- **Rows**: row 6 (y 15,000) travels LEFT from x 27,000; J6 shows VI · QUESTIONS TO ASK · FIVE QUESTIONS · THREE HABITS · NOT ADVICE;
  5F hands off with NEXT: VI · QUESTIONS TO ASK and the yellow arrow out RIGHT.

## Done (stage 2, 1 Jan 2027 UTC)

- `chapters/ch02.py` and `chapters/ch03.py` (below); hero / typed of lines 26-54 (`heroes42_s2.py`, the typed strings built from
  facts.py; make_beats **0 warnings**; id / text / spoken / gap_after of all 95 lines asserted unchanged against
  `script_voiced.json`; fact_notes untouched; the frozen voice files' md5s re-checked OK against `tools/long_film/L042/voice_hash.txt`).
- **facts.py: a STAGE-2 BLOCK** (`insert_block42_s2.py` + `facts/stage2_block.py`, between `# >>> STAGE-2 BLOCK BEGIN` / `# <<<
  STAGE-2 BLOCK END`, above the "later stages" line; the MODEL and FILM BLOCKS untouched: the script asserts everything outside the
  block equals stage 1's md5 b2a71f91...). **md5 of facts.py after stage 2: 1b722ab80abd88ccde8396a7f49f82e6** (= stage 3's protected base). The block
  holds every on-screen string of II-III, computed and asserted: helpers `_q` / `_card` (a RECREATION card's lines, joined, stand
  word for word in the research docstring), `_sgn` (+1.7% / −4.1%, U+2212), `_idx`; `OCC`, `WIL_TAG` (RESEARCH ESTIMATE · INCOME PER
  ADULT · NOT SALARY · 2022-23 · PUBLISHED MAR 2024: on every frame a WIL figure shows); II: `S2A_*` (the ILLUSTRATION's made-up bar
  heights `S2A_BARS` / `S2A_GROW`, asserted: 8 OF 10 NOW UNDER IT), `S2B_*` (`S2B_ROWS` short NCO names + Table 51 values sorted,
  `S2B_LINE`, `S2B_TICKS`, `S2B_RATIO` ≈ 4.1× + its inputs · COMPUTED, `S2B_TILES` 4, `S2B_BELOW` 5 OF 9, `S2B_CARD` = MoSPI's note,
  `S2B_STAMP`), `S2C_*` (the board's plates, the made-up nine `S2C_BARS`, `S2C_SLIP` = RESEARCH + 2022-23 · PUBLISHED MAR 2024,
  `S2C_LAB`, `S2C_YEAR` PER ADULT (20+) · PRE-TAX / NATIONAL INCOME, `S2C_STAMP` NOT SALARY), `S2D_*` (the queue's labels, median at
  no. 50, average ONLY NEAR NO. 90, `S2D_BARS` ≈ ₹1.05 / ≈ ₹2.35 LAKH, `S2D_TICKS`, MORE THAN 2× + ₹2,34,551 ÷ ₹1,05,413 = 2.2× ·
  COMPUTED), `S2E_*` (the WIL sentence as two card lines, the three groups 50 / 40 / 10 with 15% / 27.3% / 57.7%, `S2E_WIR`,
  `S2E_PER_HEAD` 19× (not placed)), `S2F_*`, `ANSWER_B`; III: `YEARS`, `PAY`, `PAY_IDX`, `CPI_IDX` (the index points, asserted
  100 / 105.7 / 111.1 / 117.5 and 100 / 105.7 / 110.9 / 113.3), `SRC_PAY`, `S3A_*`, `S3B_*` (ticks 100-120, the 2022-24 and 2025
  changes, REAL +0.2% / REAL +3.5% IN 2025 with their inputs · COMPUTED, the loupe, `S3B_OCT` (Oct 2025 vs Oct 2024 = 0.25%,
  re-computed from CPI_COMBINED and asserted), `S3B_NOTCOMP` NOT STRICTLY COMPARABLE), `S3C_*` (₹19,316 / ₹21,889 / ₹22,699, the CPI
  calculation · COMPUTED), `S3D_*` (`S3D_PANELS`: each world's rural / urban real change with its 2017 / 2023 nominal inputs, the
  verdicts, `S3D_CPI`), `S3E_*` (the IHD-ILO sentence as two card lines, the years 2012-2025, the three spans), `S3F_*`, `ANSWER_C`;
  and **`PAYOFF_OVERRIDE`** = {2: (CLOSED · II · AVERAGE VS TYPICAL / AVERAGE ≠ TYPICAL / THE TOP LIFTS THE AVERAGE)} (stage 1's
  accent plate repeated line 39 word for word). U3 keeps stage 1's draft. No number typed by hand in the chapters.
- `items.py`: new items at the END (listed in the module docstring under "Written for L042 (stage 2)"): `AvgDemo`
  (2A: painted earners with bars and a dashed average line computed from the bars' current heights), `PBar` (a painted bar or
  column rolled on: horizontal / vertical, up or down; a hatched `ext` part; an `inner` label lit on its word; a `lane` laid out on
  arrival, `lane_out` fades it; `pulse`, `tint`), `TileMarks` (a ratio as copies of the shorter bar laid along the longer), `BoxMark`,
  `VBracket`, `Dot`, `Hatch` (a hatched zone; `pulse_t` flares it), `MiniBoard` (a small indicator board: plates slide in; an EMPTY
  slot marked), `CellBar` (100 cells, fractional groups), `FanBand` (who holds what), `Loupe` (a magnifier that re-draws segments
  magnified, widths kept), `LitTxt2` (ghost -> white -> yellow). The stage-1 items are unchanged.
- `photos.json` `recreations`: R1 (MoSPI's Table 51 note), R2 (WIL's sentence), R3 (the IHD-ILO sentence); `credits.md` updated.
- Helper scripts: `insert_block42_s2.py`, `facts/stage2_block.py`, `heroes42_s2.py`, `words42.py`, `tw42.py` (scratchpad and
  `tools/long_film/L042/`, README updated).

### What chapter 2 contains (`chapters/ch02.py`, II · AVERAGE VS TYPICAL, row 2, y 3,000, running LEFT, 2A at x 27,000 ... 2F at 0)

- **2A (26) HOW AN AVERAGE WORKS** (ILLUSTRATION · 10 MADE-UP EARNERS · NO REAL VALUES): ten blue painted earners, a cream bar above
  each. **Chapter II's revealing move**: the camera arrives CLOSE (zoom 1.15) on the first eight; the bars brighten in turn on "adds";
  the dashed yellow THE AVERAGE line draws on "divides" at the mean of the bars; on "big" the two right bars grow tall (out of the
  close frame) and the line rises with them (computed from their heights as they grow) while the camera pulls back to the station and
  reveals them; TOTAL ÷ 10; 8 OF 10 NOW UNDER IT on "pull".
- **2B (27-30) AVERAGE PAY BY JOB GROUP** (₹ / MONTH · GROUP AVERAGES, NOT HEAD COUNTS; ONE SCALE FROM ₹0; PLFS 2025 · TABLE 51 ·
  REGULAR WAGE/SALARIED · JAN-DEC 2025 · RELEASED 27 MAR 2026): nine blue bars (managers at the top), empty lanes laid out on arrival
  (they fade once all are drawn), the yellow dashed AVERAGE, ALL SALARIED · ₹22,699 line from arrival; the bars roll on from
  "twelve" (₹12,270, elementary occupations) up to "fifty" (₹50,408, managers), the values inside the bars (outside where they would
  cross the line). Line 28: ELEMENTARY OCCUPATIONS / MANAGERS turn yellow and are boxed on their words; four yellow copies of the
  lowest bar laid along the highest (+ a dashed remainder) and ≈ 4.1× lands on its yellow block on "four" (₹50,408 ÷ ₹12,270 ·
  COMPUTED; "≈ ?.?×" before). Line 29: the five bars under the line pulse, a bracket, 5 OF 9 on "Five", UNDER THE LINE on "below".
  R1 (MoSPI's note, PLFS 2025 · TABLE 51, RECREATION · REAL WORDS) sits on the right from arrival; line 30: SELF-REPORTED stamped
  on it on "self-reported"; its lines marked on "high" and "fluctuations".
- **2C (31-33) AVERAGE OR MEDIAN?**: a small black indicator board (PLFS 2025 · THE SURVEY'S EARNINGS TABLES): the AVERAGE plate
  slides in (PUBLISHED, yellow) on "averages"; the MEDIAN slot stays empty (NOT PUBLISHED), its outline flashes yellow on "medians";
  nine made-up earners in order, the middle one ringed on "middle" (MEDIAN = MIDDLE OF THE LINE · ILLUSTRATION); THE SURVEY REPORTS
  AVERAGES ONLY: NO MEDIAN. Right: a manila slip RESEARCH ESTIMATE (from arrival) whose subs NOT AN OFFICIAL STATISTIC / 2022-23 ·
  PUBLISHED MAR 2024 light on "research"; WORLD INEQUALITY LAB painted as line 32 ends (the voice says the name: rule 5). Line 33:
  1D's month page (SALARY · ₹ / MONTH) ≠ a grey dial with its own unit (1 YEAR; needle swings on "income"; PER ADULT (20+) · PRE-TAX
  / NATIONAL INCOME: line 33's words are not typed) and NOT SALARY stamped across the dial on "not".
- **2D (34-36) 100 ADULTS · LOWEST TO HIGHEST INCOME** (WIL_TAG under the heading; WORLD INEQUALITY LAB · 2022-23 · PUBLISHED MAR
  2024 · TABLE 2 at the foot): two rows of 50 painted adults (pale paint: not a world), NO. 1 / NO. 51 / NO. 100; no. 90 ringed and
  THE AVERAGE: ONLY NEAR NO. 90 on "average" (the WIL sentence); bars on one scale from ₹0 (₹ A YEAR, PER ADULT): the AVERAGE bar and
  ≈ ₹2.35 LAKH on "two point"; no. 50 ringed (NO. 50 · THE MEDIAN) on "middle", the MEDIAN bar and ≈ ₹1.05 LAKH on "one point"
  ("?" on both yellow blocks before); line 36: two yellow copies of the median bar along the average bar and MORE THAN 2× on
  "twice" (₹2,34,551 ÷ ₹1,05,413 = 2.2× · COMPUTED).
- **2E (37-38)**: R2 (WIL · WORKING PAPER · MAR 2024; the whole sentence; the second line marked on "nearly"); two 100-cell bars
  ADULTS / NATIONAL INCOME (1 CELL = 1% · 2022-23 · WIR 2026 · TOP 10%: 58% IN 2024; WIL_TAG): the top 10 cells light yellow on
  "top", 57.7 income cells fill yellow and 57.7% lands on "fifty-seven", a yellow band joins them; the middle 40 / 27.3 (grey) on
  "national"; the bottom 50 / 15 (pale) on "bottom", 15% on "fifteen".
- **2F (39-40) ANSWER B**: 2B's nine bars small (5 OF 9 UNDER THE ₹22,699 AVERAGE · PLFS 2025 · TABLE 51), the five under the line
  re-tint and pulse on "typical", the four above pulse and a yellow arrow rises on the line on "lift"; a NEW ticket B (THE SALARIED /
  TYPICAL, OR LIFTED?) punched on "not", B · ANSWERED / AVERAGE ≠ TYPICAL; ticket C printed pale, lit on "prices" (the hand-off);
  NEXT: III · NOMINAL VS REAL and the yellow arrow out LEFT; Veil at E(40) + 0.1. Then scene.py's turn (U2: the override; J3).

### What chapter 3 contains (`chapters/ch03.py`, III · NOMINAL VS REAL, row 3, y 6,000, running RIGHT, 3A at x 0 ... 3F at 27,000)

- **3A (41-42) REGULAR WAGE/SALARIED · AVERAGE ₹ / MONTH**: 1D's month page (PRECEDING CALENDAR MONTH); three blue columns on one
  scale from ₹0 (ticks ₹0 / ₹10,000 / ₹20,000), laid out as lanes with "?" yellow blocks; 2022 rises and ₹19,316 lands on
  "nineteen"; 2023 (₹20,408, not spoken) rises as line 42 starts; 2024 and ₹21,455 on "twenty-one"; = 100 / 105.7 / 111.1 under the
  years (INDEX, 2022 = 100 · COMPUTED); on "eleven" a dashed line at 2022's height, a bracket and +11.1% (2022 TO 2024 · COMPUTED);
  2022-2024: SAME SURVEY DESIGN; PLFS ANNUAL REPORT 2025 · STATEMENT 11 · RELEASED 27 MAR 2026.
- **3B (43-47) PAY VS PRICES · INDEX, 2022 = 100, COMPUTED** (heading centred; PAY: PLFS 2025 · STATEMENT 11 · PRICES: MOSPI CPI ·
  2012 = 100 · CALENDAR-YEAR AVERAGES): straight segments between the yearly points ONLY, a dot at each; pay blue (wide), prices
  white (thin, on top): PAY +11.1% from arrival; the price line draws over "consumer price index", PRICES +10.9% / CPI, YEAR
  AVERAGE on "ten". **Chapter III's revealing move**: line 44 the camera pushes in on 2024 (zoom 1.45; nothing cut at the edges) and a
  steel loupe (× 6 MAGNIFIED) shows the hair's gap between 111.1 and 110.9; REAL +0.2% on "zero" (PAY +11.1% VS PRICES +10.9% /
  2022-24 · COMPUTED). Line 45: the camera pulls back; the 2025 column hatched (2025 · NEW SURVEY DESIGN) from "twenty twenty-five";
  the 2025 segments draw DASHED: +5.8% on "five point", +2.2% on "two point" (PAY 117.5 / PRICES 113.3 at their ends); the manila slip
  OCT 2025 / PRICES +0.25% ON OCT 2024 / THE LOWEST IN THIS PERIOD on "quarter". Line 46: REAL +3.5% IN 2025 on a yellow block in the
  2025 column on "three" (+5.8% PAY VS +2.2% PRICES · COMPUTED). Line 47: the hatch flares on "design"; NOT STRICTLY COMPARABLE
  stamped (yellow) on "comparable" (MoSPI's "may not be strictly comparable" is not typed during line 47: rule 5).
- **3C (48) 2022'S PAY AT 2025 PRICES** (₹ / MONTH · ONE SCALE FROM ₹0 · MOSPI CPI ...): three bars: 2022 · AS PAID ₹19,316; 2022 PAY
  · AT 2025 PRICES: the same bar, its price part hatched on "worth", ₹21,889 on its yellow block on "twenty-one" ("?" before) with
  ₹19,316 × 195.08 ÷ 172.15 (CPI 2025 ÷ CPI 2022) · COMPUTED; 2025 · AS PAID ₹22,699 (2025: NEW DESIGN · NOT STRICTLY COMPARABLE);
  dashed guides at 19,316 and 21,889; on "most" the 2025 bar's price part is hatched (PRICES) and its real part lit yellow (REAL).
- **3D (49-51) SIX YEARS ON · AFTER PRICES** (JUL-SEP 2017 VS JUL-SEP 2023 · RURAL AND URBAN SEPARATELY · OLD DESIGN; PLFS 2017-18 AND
  2023-24 · JUL-SEP QUARTERS · OLD DESIGN · REAL CHANGE COMPUTED; EACH PAIR DEFLATED BY MOSPI CPI (2012 = 100), RURAL OR URBAN, JUL-SEP
  AVERAGES): three panels with their own measures (₹ / MONTH, ₹ GROSS / 30 DAYS, ₹ / DAY WORKED), the same % scale, "?" values
  laid out; salaried bars (+0.4% rural, +1.7% urban: slivers) on "salaried", ROUGHLY FLAT on "roughly"; self-employed bars fall
  (−1.7%, −4.1%) on "self", SLIGHTLY DOWN on "slipped"; casual bars rise (+22.4%, +21.7%) on "twenty-two", UP ≈ 22% · LOW BASE and the
  low base (2017 ₹232 / 2023 ₹387, 2017 ₹294 / 2023 ₹497) boxed on "low". Each bar's 2017 / 2023 nominal pair under it.
- **3E (52)**: R3 (IHD AND ILO · INDIA EMPLOYMENT REPORT 2024 · MAR 2024; the whole sentence, the second line marked on "real");
  THREE LOOKS AT THE YEARS: a rail 2012-2025 with the report's 2012-22 (yellow, on "report"), the older survey's two quarters (dots)
  and the PLFS calendar years 2022-2025 (2025: new design).
- **3F (53-54) ANSWER C**: 3B's chart small (2025 hatched, dashed): the 2024 near-touch ringed on "Barely", the 2025 parting on
  "twenty-five"; a NEW ticket C (YEARLY RAISES / REAL, AFTER PRICES?) punched on "Barely", C · ANSWERED, 2022-24: REAL +0.2% · 2025:
  +3.5% on "until" (COMPUTED · 2025: NEW DESIGN under the chart); NEXT: IV · WHAT MOVES EARNINGS and the yellow arrow out RIGHT;
  Veil at E(54) + 0.1. Then scene.py's turn (U3: stage 1's draft; J4 -> chapter 4's placeholder).

### Checked (stage 2; final code, final timing, words.json)

- `out/contact_ch02.jpg` / `out/contact_ch03.jpg` (a still per line plus extras at the 2A arrival and reveal, 2B's tiles, the 3B
  push-in, loupe and pull-back, 3B's 2025, both turns); `out/strips_ch02.jpg` (1F -> U1 -> footbridge -> J2 -> 2A, the 2A reveal, every
  station move, 2F -> U2 -> J3 -> 3A) and `out/strips_ch03.jpg` (every move, the 3B push and pull, 3F -> U3 -> J4 -> 4A placeholder):
  the joins are clean; mid-move frames show the bench, the handcart, the water cooler or the newspaper bundles. 1080p stills of 2B,
  2C, 2D, 2E at their fullest and close-ups of 2C's measures and 2D's queue were looked at (scratch files, deleted). The 720p drafts with the voice
  **`out/draft_ch02.mp4`** (103.0-178.6 s, 234 s on 3 workers, re-made on the final code) and **`out/draft_ch03.mp4`**
  (175.0-252.6 s, 249 s; the final ch03 code), with frames pulled at the hit words
  (`out/draft_ch02_frames.jpg`, `out/draft_ch03_frames.jpg`): every figure is "?" (or absent) before its word and whole on it, never an
  in-between value; bars and columns grow as pictures; every chart point is a research value (the index points and the CPI are the
  research's, asserted); no line is drawn between years (straight segments between yearly points only; 2025 dashed and hatched);
  every COMPUTED / ILLUSTRATION / RESEARCH ESTIMATE / source / date label is present where its figure shows.
- `checks42.py films/L042_india_salary 0 252 0.25`: **0 findings** (chapter I unchanged too). `rule442.py films/L042_india_salary 1
  54`: only the three RECREATION quotes (lines 30, 37, 52: the accepted exception). `make_beats.py`: **0 warnings**. `facts.py`:
  every assert passes. Voice md5s OK. `scene.py` and `chapters/ch01.py` unchanged (md5 as stage 1).
  md5 after stage 2: facts.py 1b722ab80abd88ccde8396a7f49f82e6, items.py 5fed2d4c1d35b6bc4e4c30b4511adf2a, chapters/ch02.py
  aa6aebe563d5bd6d02c3b1ce6d8c2e76, chapters/ch03.py 4885e4e081d457973a7acb0c603acb54 (scene.py e4ba34db..., ch01.py 8788424b...).
- Fixed after the passes: every Inlay in the first draft was centred (kit Txt's default), cutting the headings at the left edge
  (the chapters' `inlay()` now defaults to align left); 2B's values crossed the ₹22,699 line (outside the bars for technicians and
  clerical; the managers' value outside so the tiles can lie along its bar), the lanes cluttered 5 OF 9 (they fade once drawn), the
  card's header ran past the card (shorter header, wider card), the right column was empty for 12 s (R1 on arrival), the two named
  ends were drawn twice (one `LitTxt2`: ghost -> white -> yellow); 2C's two bottom lines overlapped; 2D's adults were too small to
  read as people (painted larger, no squares, a queue line at their feet) and its sub ran past the right margin; 3A's caption hit the
  ticks; 3B's REAL label and the loupe's label collided and the push-in cut the sub at the left (REAL moved left, the push centred
  further right), the OCT slip overlapped REAL (moved under it), the connector crossed the lines (removed), the violet stamp did not
  read on cement (yellow); 3C's rows crowded; 3D's panel titles were ghosts during line 49 (lit on arrival) and its area labels were
  19.4 px caps (70); 3E's last span label ran off the right (right-aligned); 3F's chart was small (larger) and its NEXT label crossed
  the right margin. Rule 5: UP ≈ 22% · A LOW BASE -> UP ≈ 22% · LOW BASE ("from a low base"); WORLD INEQUALITY LAB painted after line 32;
  line 33's "income per adult, before tax" not typed there; U2's accent plate overridden.

### Unsure (stage 2)

- **The 2A and 2C illustrations** use made-up heights (in facts.py, labelled ILLUSTRATION on screen, no rupee values). 2C's nine
  earners are "a line" for what a median is; 2D is the real (WIL) queue.
- **2D's queue**: the 100 adults carry no individual incomes (the research has only the median, the p90 threshold, the group
  averages): only no. 50 (the median) and "near no. 90" (WIL's own sentence) are marked; nothing else about the queue is a value.
- **2B's short names**: TECHNICIANS, ASSOCIATE PROF. (Technicians and associate professionals), PLANT, MACHINE OPERATORS, SKILLED
  FARM, FOREST, FISHERY (Skilled agricultural, forestry, fishery), SERVICE AND SALES, CLERICAL SUPPORT: shortened to fit the label
  column at 70 px (`S2B_SHORT`).
- **3B's push-in** lands REAL +0.2% while the camera rests at zoom 1.45; the chart's year labels and sources are out of frame then
  (by design: nothing is cut at the edges; checks42 clean). The loupe is a picture of the 0.19-point gap (× 6), labelled.
- **The 2025 pay and price segments** are dashed and the column hatched from their first frame (line 45), before line 47 says why;
  NOT STRICTLY COMPARABLE is stamped on line 47 (the words MAY NOT BE are not typed while line 47 is spoken).
- **3D's % bars share one scale across the three panels** (real % change is unitless); the rupee measures stay in their own panels
  and are never on one axis.
- **U2** is overridden (above); **U3** keeps stage 1's draft (2022–24: PAY +11.1% · PRICES +10.9% / REAL GAIN ABOUT 0.2% · COMPUTED).
- `S2E_PER_HEAD` (19×, COMPUTED) is defined but not placed (2E had no room for a fourth note line).
- The drafts' sound is the voice only (stage 4 builds the effects; the new items cue "tick" / "slide" / "pencil" / "pop" / "stamp").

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
  chapters as `{"title", "line"}` (16, the first at line 1, the shortest 13 s), `end_screen` {start 445.828, end 461.828,
  after_line 93} (stage 2 corrected this text to meta.json's values), `lead` 0.4, `tail` 5.364 (set by `set_tail42.py`: the finale's three lines last 15.8 s, so the end screen is the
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
| 2 II Average vs typical | `chapters/ch02.py` | 26-40 | 106.49 | 175.40 | 68.9 s | 217 | row 2 (y 3,000), left | BUILT (stage 2) |
| 3 III Nominal vs real | `chapters/ch03.py` | 41-54 | 178.20 | 249.20 | 71.0 s | 217 | row 3 (y 6,000), right | BUILT (stage 2) |
| 4 IV What moves earnings | `chapters/ch04.py` | 55-67 | 252.00 | 322.27 | 70.3 s | 209 | row 4 (y 9,000), left | BUILT (stage 3) |
| 5 V The tax mirror | `chapters/ch05.py` | 68-79 | 325.07 | 376.11 | 51.0 s | 177 | row 5 (y 12,000), right | BUILT (stage 3) |
| 6 VI Questions to ask | `chapters/ch06.py` | 80-92 | 378.91 | 437.68 | 58.8 s | 178 | row 6 (y 15,000), left | BUILT (stage 4) |
| Finale | `chapters/finale.py` | 93-95 | 440.68 | 456.46 | 15.8 s + 5.36 s tail (end 461.83) | 54 | U6, then the lift-off to the whole station | BUILT (stage 4) |

Total 461.828 s (7:41.8), 1364 spoken words (1364 by split()), 95 lines; end screen 445.828-461.828
lines 1-25: 312 words, 103.3 s
lines 26-54: 434 words, 142.7 s
lines 55-79: 386 words, 124.1 s
lines 80-95: 232 words, 77.6 s

Total **461.828 s (7:41.8)**, **1,364 spoken words**, 95 lines; end screen 445.828-461.828 (the last 16 s, from L(94) - 0.4). Word
balance per stage: stage 1 (lines 1-25) 312 words / 103.3 s; stage 2 (26-54) 434 / 142.7 s; stage 3 (55-79) 386 / 124.1 s; stage 4
(80-95) 232 / 77.6 s + the sound, render and pipeline work (the brief's guide: about 300 / 380 / 380 / 300). Pauses between chapters:
2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`.

## What stage 3 must know (from stage 2)

- **facts.py**: stage 2's protected base md5 is **1b722ab80abd88ccde8396a7f49f82e6**. Add a STAGE-3 BLOCK the same way (`insert_block42_s3.py`, a copy of
  `insert_block42_s2.py` with that md5 and the STAGE-3 markers; it must assert everything outside its own markers, the STAGE-2 block
  included, is unchanged). Names already bound by stage 2 (scan before adding): `_q`, `_card`, `_sgn`, `_idx`, `OCC`, `WIL_TAG`,
  `YEARS`, `PAY`, `PAY_IDX`, `CPI_IDX`, `SRC_PAY`, every `S2A_*` .. `S2F_*` and `S3A_*` .. `S3F_*`, `ANSWER_B`, `ANSWER_C`,
  `PAYOFF_OVERRIDE` (extend it with `PAYOFF_OVERRIDE.update({4: ...})` in your block rather than rebinding it, or rebind it with key 2
  kept).
- **Callbacks stage 3 can use**: 4A's place station may echo 1F's grids (stage 1) and use `PBar` for URBAN ₹26,247 vs RURAL ₹17,841
  on one scale; 4B ("the group averages spanned about four times") may bring back 2B's bars small (2F already draws them small:
  copy its loop, `SF`, rows from `F.S2B_ROWS`) with `TileMarks` for the ≈ 4×; 4D's three 100-cell squares can be `CellBar`s (or
  10 x 10 grids); `Hatch` + F.NOT_COMPARABLE for the 2024 ghost outlines (2024 -> 2025 is not like-for-like); `MiniBoard` for a
  small board of plates; `Dot` / `Rule` for any yearly line (straight segments between known points only).
- **Patterns kept in stage 2**: the chapters' `inlay()` helper defaults to align LEFT (kit Txt's default is centre: that was the
  first draft's biggest bug); no station arrives half-empty (lanes, "?" blocks, ghost labels, pale slips, cards on arrival); a
  label with a figure is hidden until its word; `land()` for every figure; yellow blocks laid out with "?" before the word; a
  RECREATION card is laid out from arrival and marked on the words (`hi=`); rule 5 is checked with `rule442.py` AND make_beats (a
  typed phrase of 3+ words split at "+ · , ;" must not be a substring of the line's caption); a name the voice says (e.g. "World
  Inequality Lab's") is painted only after that line ends.
- **Camera**: chapter II's reveal is the 2A pull-back, chapter III's the 3B push-in (zoom 1.45) with the loupe. A push-in must frame a
  region where no text crosses the frame edges (centre the heading, keep sources out of frame) and nothing readable sits below 74 %:
  checks42 measures it.
- **Sizes**: Kanit labels need 70 (68 gives 19.9 px caps at zoom 0.9105); Amiko notes 64; Karma cards 70-84; notes on the cement in
  NOTE (222, 220, 210), a little brighter than FMUTE. Stamps on cement read in yellow (violet only on cream cards / dials).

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
- **The end screen**: `meta.json` `end_screen` {start = L(94) - 0.4 = **445.828**, end = start + 16.0 = **461.828** (the film's last
  16 s; L(94) = 446.228); corrected by stage 2 from a stale 444.301-460.301}; the placeholder finale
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
Stage 2 wrote (scratchpad and `tools/long_film/L042/`): `insert_block42_s2.py` (used: + `facts/stage2_block.py`), `heroes42_s2.py`
(hero / typed of lines 26-54), `words42.py` (every spoken word of lines A..B with its heard time: pick W() words),
`tw42.py` (text widths with the film's fonts).
Stage 3 wrote (scratchpad and `tools/long_film/L042/`): `insert_block42_s3.py` (used: + `facts/stage3_block.py`), `heroes42_s3.py`
(hero / typed of lines 55-79).
Later stages: copy it as `insert_block42_sN.py` with the previous stage's facts.py md5 as the protected base, and `heroes42.py` as
`heroes42_sN.py`.
Stage 4 wrote (scratchpad and `tools/long_film/L042/`): `insert_block42_s4.py` (used: + `facts/stage4_block.py`), `heroes42_s4.py`
(hero / typed of lines 80-95), `camcmp42.py` / `pixcmp42.py` (the cut check), `review42.py` (review sheets from the render);
copied from L041: `mix_check35.py`, `word_mask35.py` (and `landvid41.py`, `endcheck35.py`). The film folder holds stage 4's
`render_final.py`, `make_sfx.py`, `make_score.py`, `mix_final.py`, `burn_captions_end.py`.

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
- [x] Stage 2: chapters II-III (`ch02.py`, `ch03.py`; lines 26-54): built, probed, stripped, checked (checks42, rule442,
      make_beats), 720p drafts with frame sheets; facts STAGE-2 BLOCK; answers B (2F) and C (3F); R1-R3 recreations.
- [x] Stage 3: chapters IV-V (`ch04.py`, `ch05.py`; lines 55-79): built, probed, stripped, checked (checks42, rule442,
      make_beats), 720p drafts with frame sheets; facts STAGE-3 BLOCK (U5 override); R4 recreation.
- [x] Stage 4: chapter VI (`ch06.py`, lines 80-92, P01 placed) and the finale (`chapters/finale.py`, 93-95), continuity, sound
      (effects + a code-made score, mixed to -15 LUFS), the full render (`out/final.mp4`), captions (`out/final_captions.mp4`,
      `out/captions.srt`), review, thumbnail (`thumb_t` 18.0), pipeline files (`tools/film_spec.py`: spec, output mp4, thumb, chapters).
- [ ] The owner: listen once, commit, upload / schedule (Wed 10 Feb 2027, 23:30 IST = 2027-02-10T18:00:00Z); after the Union Budget
      2027-28 (about 1 Feb 2027) read the Finance Bill for the new-regime nil-tax limit and re-check mospi.gov.in for a newer PLFS annual
      report and the Labour Ministry for a notified floor-wage amount (TIME_SENSITIVE: the screen's dated labels stay true as dated; the
      description says tax rules change); set the 090_real_hourly_wage and 149_degree_earnings_774 Shorts' "Related video" to this film
      once public (Studio only); add THE PLATFORMS AT 7:40 to `pipeline/briefs/looks_used.txt` (pipeline is read-only for film stages):
      "THE PLATFORMS AT 7:40: a suburban railway station from above in low morning sun, grey cement island platforms with white edge
      lines and mustard tactile strips, tracks under the captions, a footbridge turn, painted figure pictograms (1 figure = 1 in 100
      workers) in blue / terracotta / green, black-on-yellow painted figure blocks, card tickets punched as answers, a blue enamel platform
      board and a black train-indicator board with tin plates, signal yellow (L042)".

