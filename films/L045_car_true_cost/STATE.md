# L045_car_true_cost: build state (read this first, then LAYOUT.md)

STATE: STAGE 3 DONE (2 Jan 2027 UTC): chapters IV and V (lines 48-71) built to the standard of I-III (`chapters/ch04.py`,
`ch05.py`), the STAGE-3 BLOCK of facts.py (every assert passes), heroes 48-71 (make_beats 0 warnings), five new items at the END
of items.py (chapters I-III pixel-identical), answer B in 4D and answer C in 5E, U4 / U5 payoffs overridden; checks45 / clear45 0
findings over 231-359 s, rule445 clean over lines 1-71; contact sheets, strips and 720p drafts with frames sheets (see "Done (stage
3)" and "What stage 4 must know (from stage 3)"). Stage 2's summary follows. Nothing is uploaded, scheduled, committed or pushed.

STAGE 2 DONE (2 Jan 2027 UTC): chapters II and III (lines 24-47) built to chapter I's standard (`chapters/ch02.py`,
`ch03.py`), the STAGE-2 BLOCK of facts.py (every assert passes), heroes 24-47 (make_beats 0 warnings), new items at the END of
items.py (chapter I pixel-identical), answer A in 3A, U3's payoff overridden; checks45 / clear45 0 findings over 97-235 s, rule445
clean over lines 1-47; contact sheets, strips and 720p drafts with frames sheets (see "Done (stage 2)" and "What stage 3 must know
(from stage 2)"). Stage 1's summary follows. Nothing is uploaded, scheduled, committed or pushed.

STAGE 1 DONE (2 Jan 2027 UTC): the facts (MODEL BLOCK verbatim + FILM BLOCK, every assert passes), the script (lint 0
warnings), the voice (Chatterbox; built, checked with small.en and medium.en; lines 37 and 79 re-voiced; see "The voice"; FROZEN),
meta.json, photos.json (no photograph), the look and LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py) and chapter I (with
the hook) to the full standard, with self-review (probe sheet, strips, a 720p draft with a frames sheet, checks45 / clear45 / rule445
clean). Chapters IV-VI and the finale are placeholders (the film builds and probes end to end).

Long cinematic film, 1920x1080, **7:38.3 (458.285 s)**, 92 lines, **1,355 spoken words** (`split()` of `spoken`), 6 takes (= the 6 chapters; lines
90-92, the finale, are inside take 6). **"How Much Does a New Car Really Cost? $1,072 a Month"** (51 characters; the research's
TITLE_IDEA): the searched question first (search = 35% of views, docs/analytics/2026-12-30.md), the curiosity gap (what is inside
$1,072, and why it is not the $773 people shop by) paid by chapters II-III; true as stated ($1,072 = AAA's $1,071.92 a month, Your
Driving Costs 2026, 15 Sep 2026: a new car, 5 years, 75,000 miles; dated with its assumptions in the description). Not one of the
Shorts' titles (068/111, 031/102, 152). `title_alternates` in meta.json keep the research's four. Airs **Wed 17 Feb 2027, 23:30
IST** (= 2027-02-17T18:00:00Z, 1 PM US Eastern). A NEW topic, pillar **financing_traps**, currency USD (nominal unless labelled),
US audience first (the voice says once, line 11, that every figure is US data). Facts ONLY from the verified research of 1 Jan
2027 (`pipeline/specs/L045_car_true_cost_research.py`, `..._sources.md`): no new research. Related films (no repeats): Shorts
**111** (car depreciation), **102** (car loan), **152** (negative equity) are the doors into this film: their drawings and lessons
are not reused; their figures may be referred to only as the research allows ("the Short's figure"); Edmunds (SECOND) is not voiced.
**L041_home_loan**: same amortisation formula, no figures shared, no stairwell look. **L038_maruti_800**: no overlap, no assembly hall.
Built in 4 stages: stage 1 (this) facts, script, voice, metadata, photos, layout, scaffold and chapter I; stage 2 chapters II-III;
stage 3 IV-V; stage 4 VI, the finale, continuity, sound, the full render, thumbnail and pipeline files.

## CARE RULES (every stage, every frame; from the research file's CARE / LEFT_OUT sections and the brief; STRICT)

- **NO ADVICE AS INSTRUCTIONS**: no "buy used", "don't lease", "take 48 months", "put 20% down", "get pre-approved", "refinance",
  "keep your car longer". Chapter VI offers QUESTIONS (lines 84-89 are questions in the voice). "For education only. Not financial
  advice." on screen at the end (`F.EDUCATION`, in the world for the end screen) and in the description; `ctx.disclaimer` shows it
  fixed in the frame from L(12) to the finale's start.
- **NO BRANDS, MODELS, DEALERS, LENDERS, INSURERS OR APPS**: category averages only (small sedan, SUV, pickup; EV / gas / hybrid as
  AAA's own categories). Sources are named only as sources (AAA, Kelley Blue Book / Cox Automotive, Experian, the Fed, BLS, EIA,
  Census, iSeeCars). No maker's logo, badge, grille or dealer sign drawn or shown; drawn cars are `items.CarTop` (generic, no badge,
  no grille, no plate). iSeeCars' model rankings, KBB's brand remarks, Cox's make tables: OUT.
- **NO SHAMING**: nobody's car, loan, payment or choice is mocked. Pickups carry work; EVs cut fuel bills; a long loan can be the
  only way to afford a needed car. Say what the numbers cost, never what people "should have" done.
- **NO POLITICS**: no tariffs, fuel-economy rules, EV tax credits, interest-rate policy, no president, party, official or agency
  head. If a price moved, give dates and figures only, no cause.
- **AVERAGES WITH THEIR ASSUMPTIONS**: whenever AAA's $12,863 / $1,072 is on screen, show `F.AAA_ASSUME` ("NEW CAR · 5 YEARS · 75,000
  MILES") with it. Show AAA's own range ($9,259 small sedan .. $16,449 half-ton pickup; $10,992 at 10,000 miles, $14,799 at 20,000).
- **TWO DIFFERENT BASKETS**: AAA's sales-weighted MSRP ($39,376) is not KBB's transaction price ($51,091): never in one sum; never
  "AAA assumes a $51,000 car".
- **PAYMENT vs COST ARE NEVER ADDED** (1A shows them side by side on one tape measure, "TWO DIFFERENT MEASURES · NOT A SUM"; the
  bracket shows the DIFFERENCE, 1.39×). The optional "$1,311 cash a month" is NOT used (it would need its COMPUTED label).
- **DEPRECIATION HONESTLY**: a real cost paid when the car is sold, traded or written off, not a monthly bill. Show the spread (KBB's
  table, iSeeCars 41.8%, AAA's $22,110), never one number as "the" truth. Never "10% off the lot".
- **LOAN MATHS**: the same rate for every term is an ILLUSTRATION (line 53 says so). The formula once. If $761 (the payment on the
  average loan) appears, say the average payment ($773) need not equal it.
- **USED vs NEW** is an ILLUSTRATION with every assumption on screen and in the description; its honest result (halved at 1.5× repairs,
  gone at 2×). Never "used always saves $X".
- **OPPORTUNITY COST** (VI, lines 77-79): ASSUMED 0% / 4%, stamped `F.NOT_ADVICE_SET_ASIDE` ("ILLUSTRATION · NOT A FORECAST · NOT
  ADVICE"), the 0% line visible. Line 79 was RE-WORDED before the freeze to "That's arithmetic, not a promise." so the stamp can stay
  on screen while it is spoken (rule 5).
- **RULES OF THUMB**: "20/4/10" = "a commonly cited rule of thumb", versions differ; the income check (~$116,000) is an ILLUSTRATION
  against the MEAN household pre-tax income ($110,847, BLS 2025).
- **A CAR CAN EARN ITS COST** (69.8% drove alone, 3.8% public transit; Census ACS 2025). Never "cars are a waste".
- **BLS vs AAA**: explained (line 64) before compared (line 65).
- **NOMINAL vs REAL**: dollars are of their date unless labelled "IN NOV 2026 DOLLARS" / `F.SRC_CPI` ("COMPUTED · CPI-U, NOV 2026
  DOLLARS"), as in 1D. **No other countries, no conversions.**
- **THE DATE RULE (strict)**: every "today" figure carries its date and source ON SCREEN: `F.SRC_KBB` ("KBB · NOV 2026 · AS FIRST
  PUBLISHED 9 DEC 2026"), `SRC_KBB_19`, `SRC_KBB_21`, `SRC_EXP` ("EXPERIAN · Q3 2026 · RELEASED 3 DEC 2026"), `SRC_AAA` ("AAA · YOUR
  DRIVING COSTS 2026 · 15 SEP 2026"), `SRC_BLS` ("BLS · 2025 · RELEASED 29 OCT 2026"), `SRC_EIA` ("EIA · NOV 2026"), `SRC_ACS`
  ("CENSUS ACS · 2025"), `SRC_COX`, `SRC_CPI`; ILLUSTRATION labels with assumptions (loan table, value lines, used vs new, set-aside).
- **TIME_SENSITIVE (the voice is frozen and dates itself)**: KBB's price is DATED and ROUNDED in the voice (line 13: "In November
  2026, the average new vehicle sold for about fifty-one thousand dollars, by Kelley Blue Book's figures"; lines 14-15 "about
  thirty-nine / forty-seven thousand"); the screen carries the exact $51,091 / $38,948 / $47,077 "AS FIRST PUBLISHED". Cox's used
  listing price likewise (line 22: "about twenty-seven thousand", screen $26,955, AS FIRST PUBLISHED 11 DEC 2026). Experian: line 2
  "in the third quarter of 2026, according to Experian"; line 48 "In the same third quarter". Gasoline: line 27 "In November" (the
  screen: EIA · NOV 2026 · $3.82); AAA "priced" fuel at $4.15 (line 26; never "a 12-month average"). BLS and Census: "In 2025". The
  voice never says today / now / currently / this year / latest / right now about a figure (make_script45.py checks).

## Honesty rules (screen)

- **Facts land at once** (the `Land` rule): ch01's `land()` (no roll; `q_from=` shows "?" for each digit until the word). Labels that
  carry a figure appear at their word (`MaskLabel(lit_t=)`, `txt(t_in=word)`). Figures never roll; pictures move (tapes unroll from
  their rolls, the tape measure is pulled out, the orange tape is peeled back, striped inflation tape is added, a car rolls in).
- **A chart never invents values between known points.** KBB prices are THREE dated points (Dec 2019, Dec 2021, Nov 2026) as three
  separate tapes, never a line. Loan balance and value lines (IV) are ILLUSTRATIONS computed in facts.py (`VALUE_VS_BALANCE`,
  `CUSHION`) at year marks, labelled so.
- **One scale per comparison**: the monthly tape measure ($0-$1,100, 2.0 world px per dollar) in 1A and 1E; the price tape measure
  ($0-$60,000 over 2,000 px) in 1C, 1D, 1F. TRUE_SCALE in the research lists the others (II's six parts, IV's payment and interest,
  V's budget shares and the used-vs-new pair).
- **Rule 5 (show a phrase one way)**: no on-screen string repeats 3+ consecutive spoken words of the line being spoken
  (`rule445.py`; RecCard quotes are the accepted exception); `make_beats.py` checks typed phrases. Planned short labels in I:
  "MONTHLY LOAN PAYMENT" (voice "new-car loan payment"), "ALL-IN COST · NEW CAR" (voice "the full cost of owning and running"),
  "TWO DIFFERENT MEASURES · NOT A SUM" (voice "They measure different things ... never added together"), "≈ 1/3 · NO BILL" (voice
  "never arrives as a bill"), "KBB" (voice "Kelley Blue Book"), "KBB AVERAGE TRANSACTION PRICE" (voice "the average new vehicle"),
  "THEN A RECORD" (voice "a record at the time"), "AVERAGE ASKING PRICE · USED" (voice "used listing price"), "NEXT: I · PRICES,
  2019 – 2026" (voice "the price of getting in"). Watch in later lines: "the block with no bill" (37), "no single true number" (46),
  "one rate for every term" (53), "a smaller payment / a bigger total" (58), "second only to housing" (63), "every assumption on
  screen" (66), "not a promise" (79), "a commonly cited" (80), "questions worth asking" (83), the six questions (84-89), "in six
  parts" (91), "never sent a bill" (92); dates said word for word ("third quarter of 2026": type "Q3 2026").
- **Chronology lint**: after take 1 the only 4-digit years in `text` are 2025 (lines 62, 75): keep it so (II says "In November",
  IV "the same third quarter"). The voice is frozen anyway.

## The look (details in LAYOUT.md)

**THE GARAGE FLOOR AT FOUR.** An American two-car garage's sealed concrete floor from straight above at four in the afternoon, the
door open: warm slanted sun patches over the stations (`items.SunLight`), cool shade between, dust drifting; saw-cut joints; a
galvanised trench drain between worn yellow lines under the captions; a round floor drain and a coiled hose at each row's end (the
turn); tires, a drip pan, a fuel can, a floor jack, a creeper, a cord, a broom, boxes, oil stains between the stations; flattened
cardboard panels (J: numeral, title, sub; the numeral sprayed SAFETY ORANGE as the chapter starts; U: the payoff in marker).
**THE UNIT: 1 TAPE SEGMENT = $100 A MONTH** (`F.UNIT`): monthly figures are strips of vinyl floor-marking tape unrolled from their
rolls, printed with a joint every $100, on a steel tape measure printed in dollars (ONE linear axis from $0). AAA's six parts = six
tape colours (`items.PART_RGB`); depreciation = a dashed empty block until III. Labels: marker on masking tape; sources: thermal
receipts; headings: stencil spray; questions: manila work-order tags. **ONE accent: SAFETY ORANGE** (236, 90, 14). Type: Staatliches
(fig), Stick No Bills ExtraBold (head / display), Hanken Grotesk (cond / condb / condx / label / labelm), Sometype Mono (mono /
monob), Mansalva (hand), Old Standard TT (serif / serifb). A LIGHT look: `film.fade_out = 0`; `Veil`, never `Shade`. New for the
channel (checked against films/*/STATE.md and pipeline/briefs/looks_used.txt: no daylight garage floor; not 148's garage-bulb
taxis, 115's pegboard, 111's used-car lot at night, 102's dashboard, 152's pool, L038's assembly hall, L041's stairwell).

## Done (stage 1, 2 Jan 2027 UTC)

- `facts.py`: a header (the film, CARE short form), the research file's docstring VERBATIM (every source tag), then **lines
  214-897 of the research file copied VERBATIM between the ==== markers: THE MODEL BLOCK** (every constant: AAA_*, AAA_CATS,
  AAA_POWERTRAIN, AAA_PARTS, ATP, USED_LISTING, CPI_U, EXP_Q3, EXP_PAYMENT_Q3, EXP_PAY_DIST, EXP_TERMS, G19, the SECOND-hand Edmunds
  dicts, payment() / balance_after() / interest_in_months() / fv_monthly(), LOAN_GRID, VALUE_VS_BALANCE, CUSHION, KBB_LEFT, ISEECARS,
  SHORT_068_111, the used-vs-new ILLUSTRATION (USED_5Y, USED_GAP ...), SET_ASIDE, the 20/4/10 check, BLS_CE, EIA, COMMUTE_2025, the
  hook values, TRUE_SCALE, every assert, TITLE_IDEA / TITLE_ALTERNATES, TIME_SENSITIVE, LEFT_OUT, CARE, STORY, PHOTOS; checked equal
  line by line by `assemble_facts45.py`). Below it the stage-1 **FILM BLOCK** (all asserted): formatters `usd()`, `pct()`, `dmy()`;
  `_DOC`, `_SRC_TEXT`; the honesty labels (`EDUCATION`, `COMPUTED`, `ILLUSTRATION`, `RECREATION`, `US_ONLY`, `NOT_ADVICE_SET_ASIDE`,
  `AAA_ASSUME`); the dated labels (`SRC_KBB`, `SRC_KBB_19`, `SRC_KBB_21`, `SRC_EXP`, `SRC_AAA`, `SRC_BLS`, `SRC_EIA`, `SRC_ACS`,
  `SRC_COX`, `SRC_CPI`, `SRC_DEP_KBB`, `SRC_ISC`); THE UNITS (`UNIT`, `SEG`, `UNIT_PRICE`); the parts (`PART_ORDER`, `PART_LABEL`,
  `DEP_FROM`); `CHAPTERS` (the J panels), `PAYOFF` (the U panels: drafts; a later stage overrides one with
  `PAYOFF_OVERRIDE.update({n: (...)})` in its own block), `LEGEND`, `LOOPS` (1B's tags); every on-screen string of chapter I (`A_*`,
  `B_*`, `C_*`, `D_*`, `E_*`, `F_*`, the receipt lines `*_SRC_LINES`, the tick labels `A_TICK`, `PRICE_TICK`); and an assert for
  every figure and rounding the VOICE says in all 92 lines (line numbers in the comments). `python3 films/L045_car_true_cost/facts.py`
  re-runs every assert. **md5 of facts.py after stage 1: see "Checked (stage 1)"** (stage 2's protected base). Later stages add their
  blocks at the END of facts.py, above the "later stages" line (`insert_block45_sN.py`), and never re-run the assembler.
- `script.json`: 92 lines in 6 takes, `text` / `spoken` / `hero` / `typed` / `gap_after`, and 8 `fact_notes` (no new research, the
  title, the hook's computation, chapter I, the plan of II-VI with every figure, the DATE RULE, LEFT OUT, the pronunciation test).
  Lint: **0 warnings**; `beats.md` timed. Written by `make_script45.py` (text / spoken / gap; do NOT re-run), hero / typed and
  fact_notes by `heroes45.py` (lines 1-23 = what chapter I builds; 24-92 = stage 1's PLAN marked "PLAN": refine them with your own
  heroes45_sN.py, asserting against `script_voiced.json`).
  **Story** (the spine: the number people shop by, the $773 payment, is not the number they pay, AAA's $1,072; its biggest part
  never arrives as a bill): HOOK (1-11: $773 (Experian, Q3 2026) / $1,072 (AAA 2026, a new car, 5 years, 75,000 miles) / "They
  measure different things, so they're never added together" / "almost forty percent more" / "about a third of it never arrives as
  a bill. No due date, no reminder." (OPEN LOOP A) / "Stretching a loan makes the payment smaller. What does it make bigger?" (B) /
  "And is a used car really cheaper? The math is closer than most people think." (C) / "Every figure here is US data, with its date
  and its source.") · I THE PRICE OF ENTRY (12-23: KBB Nov 2026 about $51,000, Dec 2019 about $39,000, Dec 2021 about $47,000; +31%
  in dollars, prices in general +31% too; in Nov 2026 dollars the 2019 car about $51,000 as well; level with 2019, 10% below the 2021
  peak; "What changed is how it's paid": Experian's payment $553 (Q3 2019) -> up about 40%; used listing about $27,000 (Cox, Nov 2026);
  "So what does a car cost once it's in the driveway?") · II THE WHOLE BILL (24-37) · III THE COST WITH NO BILL (38-47) · IV THE
  LOAN (48-61) · V THE BUDGET AND THE USED-CAR QUESTION (62-71) · VI HONEST LIMITS AND WHAT YOU CAN TAKE (72-89: limits, KBB monthly,
  a car can earn its cost, the set-aside illustration (moved here from V to balance the stages), 20/4/10, six questions) · FINALE
  (90-92: "The payment people shop by was $773 a month." / "The full cost was $1,072, in six parts." / "And the biggest part never
  sent a bill."). Cut from the researcher's STORY (not voiced): the MSRP $53,167, the "$1,311 cash a month" (COMPUTED, mixing
  sources), Edmunds (SECOND), the first-payment interest $232.66 (screen-only if wanted in IV), per-$100 set-aside sums (screen-only
  if wanted in VI).
- **Voice: Chatterbox** (see "The voice": built, checked, FROZEN).
- `meta.json`: title (51 characters), `title_alternates` (the research's four), description **2,727 bytes before photo credits and
  chapters** (the two hook measures with sources and dates and "two different measures"; AAA's assumptions and range; the KBB and
  Cox prices dated "as first published"; the ILLUSTRATION assumptions (loan table, used vs new, set-aside rates, 20/4/10 vs the mean
  income); what is computed; short sources with dates; "US figures only. For education only. Not financial advice."; 5 hashtags);
  as `pipeline/upload.py` `build_body` builds it with 15 chapters: **3,546 bytes**. Tags (15), localizations es / pt / hi / id / de /
  fr (titles 46-59 characters; Hindi in Devanagari), `sources` (16, with URLs), `disclaimer`, `care`, a thumbnail block (the real
  thumbnail is the hook frame: `thumb_t` 21.7 s = 1A after line 5: both tapes landed and NEW CAR · 5 YEARS · 75,000 MILES; stage 4
  decides on the render and LOOKS at the png), `pillar` **financing_traps**, `currency`, `airs`, YouTube chapters as `{"title",
  "line"}` (15, the first at line 1, every one at least 14 s), `end_screen` {start 442.507, end 458.507, after_line 89}, `lead` 0.4,
  `tail` 6.919 (set by `set_tail45.py`: the end screen is the last 16 s from L(90) - 0.4; lines 90-92 are spoken over the end-screen
  composition). Generator: `make_meta45.py` (re-run after any timing change).
- `photos.json` + `assets/`: **no photograph** (the film is drawn). The repo's car_showroom_interior.jpg was LOOKED AT and rejected
  (branded models and a dealer as the subject); Trafficjam.jpg (US Census Bureau, PD) and Unleaded_gasoline_pump.jpg (CC BY-SA 3.0)
  are listed as leads in `not_used` (not fetched). `recreations`: none in chapter I. `credits.md`: a draft. `fonts/LICENSES.txt`.
- `LAYOUT.md`: the world, the units and materials, the type, the geometry, the open loops, the stations per chapter (chapter I as
  built, II-VI planned), the turns, the finale and the end screen.
- `scene.py` (the scaffold, from L044's: the look (studio-based, LIGHT), the board (`items.GarageBoard`), the sunlight
  (`items.SunLight`), the caption mask (`BoardBand`, top 0.80), the U-panel payoffs (`PayoffBoard`, written from E(last) - 1.60; a
  flash at E + 1.00; `F.PAYOFF_OVERRIDE` honoured), the J numerals (`NumeralLit`, sprayed orange), the turns (over the trench drain
  past the floor drain and the hose at zoom 0.46), placeholders, the placeholder finale with the end-screen composition, the
  frame-fixed `ctx.disclaimer` = `F.EDUCATION` from L(12) to the finale's start), `items.py` (this film's items; the docstring lists
  them), `probe_ch.py` (contact sheet per chapter; `L045_PROJECT=<dir>` probes a scratch copy), `fonts/` (LICENSES.txt), `credits.md`.
- **Chapter I complete**: `chapters/ch01.py`, lines 1-23 (its docstring lists every station). See below.

### What chapter I contains (`chapters/ch01.py`, row 1, running RIGHT, stations 1A..1F at x = 0 ... 27,000)

- **1A (lines 1-8), frame 0, moving**: PER MONTH (stencil) and 1 TAPE SEGMENT = $100 A MONTH (masking tape) from frame 0; a steel
  tape measure (the ONE linear axis, $0-$1,100 a month, 2.0 world px per dollar, $0 at x - 1,400, blade at y + 290) is being pulled
  out (ext 260 -> 1,100 by 1.4 s); two rolls of floor tape are ALREADY unrolling at frame 0: the white one (MONTHLY LOAN PAYMENT, y -
  380) lands at **$773** on "seven" (2.53 s; "$???" before; the Experian receipt EXPERIAN / Q3 2026 / RELEASED / 3 DEC 2026 from frame
  0); the orange one (ALL-IN COST · NEW CAR, y - 40) keeps rolling, passes the white one in line 3 and lands at **$1,072** on
  "thousand" (14.40 s; "$?,???" before; the AAA receipt AAA / YOUR DRIVING / COSTS 2026 / 15 SEP 2026); line 5: NEW CAR · 5 YEARS ·
  75,000 MILES lands on "seventy" (masking tape under the orange tape); line 6: TWO DIFFERENT MEASURES · NOT A SUM sprayed in orange on
  "different"; line 7: a dashed orange line drops from the end of the white tape to the orange one, a bracket spans $773-$1,072, **≈
  1.39 ×** ($1,072 ÷ $773 · COMPUTED) on "forty"; line 8: the last third of the orange tape ($703.46-$1,071.92 = depreciation, 34.4%)
  is PEELED AWAY on "third" (its curled end lifting), leaving a dashed empty block: ≈ 1/3 · NO BILL and 34% OF THE COST · WHAT IS
  IT?. Camera: frame 0 at zoom 0.925 centred on the station (x, y - 250), drifting in to 0.945 by line 4; the whole station at 0.9105
  from line 5; the light moves to the ratio (line 7) and the peeled block (line 8). `thumb_t` 21.7 s (after line 5).
- **1B (lines 9-12)**: THREE QUESTIONS; three manila work-order tags (x - 1,760 / - 530 / + 700, y - 560, 1,130 × 860), pale until lit:
  A THE COST / WITH NO BILL? / ANSWER: CHAPTER III (lit as the camera lands, L(9) - 0.25), B SMALLER PAYMENT, / BIGGER WHAT? / ANSWER:
  CHAPTER IV ("bigger"), C USED: / REALLY CHEAPER? / ANSWER: CHAPTER V ("cheaper"); line 11: US DATA ONLY · EVERY FIGURE DATED · EVERY
  SOURCE SHOWN (stencil); line 12: NEXT: I · PRICES, 2019 – 2026 and an orange arrow out. `ctx.loops` = the tags' (x, y, letter).
- **1C (lines 13-16)**: THE PRICE OF ENTRY; the price tape measure ($0-$60K over 2,000 px from x - 1,400, blade at y + 300); three
  slate tapes (y - 470 / - 220 / + 30), THREE dated points only: NOV 2026 **$51,091** on "fifty" (line 13, the bottom row first, in
  orange type), DEC 2019 **$38,948** on "thirty", DEC 2021 **$47,077** on "forty" (THEN A RECORD); the KBB receipt (KBB / AS FIRST
  PUBLISHED / DEC 2019: 3 JAN 2020 / DEC 2021: 11 JAN 2022 / NOV 2026: 9 DEC 2026, bottom right); KBB AVERAGE TRANSACTION PRICE · NEW ·
  BEFORE INCENTIVES, TAXES, FEES (footnote); line 16: dashed orange lines where 2019 and 2026 end, a bracket, **+31% IN DOLLARS ·
  COMPUTED** on "thirty".
- **1D (lines 17-19)**: IN NOV 2026 DOLLARS; the same three tapes on the same scale (solid = dollars of the day); line 17: ALL PRICES
  +31% · CPI-U, DEC 2019 → NOV 2026 (masking tape) on "thirty"; line 18: striped orange tape extends the 2019 tape to **$50,932** on
  "fifty"; line 19: a dashed orange line at $51,091 through the three rows, ABOUT LEVEL · +0.3% on "level"; the 2021 tape extended to
  **$56,742** and ≈ 10% BELOW THE 2021 PEAK · -10.0% on "peak"; the CPI-U receipt (the index levels); SOLID = DOLLARS OF THE DAY ·
  STRIPED = INFLATION ADDED; COMPUTED · CPI-U, NOV 2026 DOLLARS.
- **1E (lines 20-21)**: THE MONTHLY PAYMENT; the monthly tape measure again (same scale as 1A); two white tapes: Q3 2019 **$553** on
  "five", Q3 2026 **$773** on "six"; a dashed line and a bracket; **+40% · COMPUTED · NOMINAL** on "forty"; the Experian receipt.
- **1F (lines 22-23)**: A USED CAR; the price tape measure; NEW as a dashed empty outline (NEW · $51,091 · KBB, NOV 2026), USED
  unrolled to **$26,955** on "seven" (AVERAGE ASKING PRICE · USED; A LISTING IS AN ASKING PRICE, NOT A SALE PRICE; the Cox receipt
  COX AUTOMOTIVE / NOV 2026 · USED / AS FIRST PUBLISHED / 11 DEC 2026); line 23: a generic car (`CarTop`, slate blue, no badge, no
  grille, no plate) rolls in from the left on "driveway"; NEXT: II · THE WHOLE BILL and the arrow out RIGHT (from E(23) - 0.9); the
  station sinks back (Veil 0.30) at E(23) + 0.1. Last key E(23) - 0.15.
- Then scene.py's turn: U1's payoff written from E(23) - 1.60 (CLOSED · I · THE PRICE OF ENTRY / $51,091 · ABOUT LEVEL WITH 2019,
  REAL TERMS / THE PAYMENT ROSE ABOUT 40%, the last line orange and underlined), the camera lands on it (E + 0.55), holds, glides over
  the trench drain past the floor drain and the hose to J2 (II · THE WHOLE BILL · AAA 2026 · SIX PARTS), whose numeral is sprayed
  orange at L(24) - 0.30; chapter 2 lands on 2A (a placeholder until stage 2).

### Checked (stage 1; final code, final timing, words.json)

- `out/contact_ch01.jpg` (frame 0, 2.9 s, 14.8 s, 29.3 s and a still per line at its landed moment) and `out/strips_ch01.jpg` (the hook
  0-6 s and 7.5-16 s; every move: 1A->1B, 1B->1C, 1C->1D, 1D->1E, 1E->1F (8 frames each) and 1F->U1->the trench drain->J2->2A (8
  frames)): no empty frame mid-move (tires, a drip pan, a fuel can, a broom, boxes pass by); every station arrives laid out (the tape
  measure, the labels, the rolls at $0, "$???" placeholders, pale tags); the turn shows U1's payoff whole, the floor drain and the hose,
  J2 and its numeral. 1080p stills (scratchpad/L045/hd_0.jpg, hd_sheet.jpg): the floor reads as light sealed concrete with the trench
  drain and yellow lines below; the tapes read as floor tape on rolls, the tape measure as a tape measure, receipts as thermal slips,
  tags as manila tags; the car reads as a generic car from above (no badge, no grille, no plate); type sharp.
- The 720p draft with the voice **`out/draft_ch01.mp4`** (0-101 s, 3 workers) and frames pulled from it at the landing moments
  (`out/draft_ch01_frames.jpg`): every figure lands on its word, "?" before, the value at once, never a value in between ($773 on
  "seven", $1,072 on "thousand", 1.39× on "forty", the peel on "third", $51,091 / $38,948 / $47,077 on their words, +31%, $50,932,
  $56,742, $553, $773, +40%, $26,955); the hook moves from frame 0 (two tapes unrolling, the tape measure pulled out, the push-in, the
  dust in the light).
- `checks45.py films/L045_car_true_cost 0 101 0.25`: **0 findings** (no text closer than 5 % to a side or 7 % to the top in a hold,
  nothing readable under the 74 % line, no text under 20 px caps at 1080p, no overlaps). `clear45.py films/L045_car_true_cost 0 101
  0.25` (24 px): **0 findings** (text vs text across groups, text vs tapes / the tape measure / the car, text vs long lines).
  `rule445.py films/L045_car_true_cost 1 23`: **clean**. `make_beats.py`: **0 warnings** (92 beats, timed). `facts.py`: every assert
  passes. The voice files' md5 match `voice_hash.txt`. The whole film builds and probes end to end (placeholders for II-VI; the
  placeholder finale parks the whole floor 6-54 % across from L(90) - 0.45).
- Fixed after the passes: the receipts shrank their lines under 20 px (lines now at most 13 / 21 characters; receipts 590-960 wide);
  the price-tape case and the sub line collided (the tape measure now lies UNDER the rows, the sub is a footnote); the last tick's
  label overhung the blade (a 190 px tail); '$1,072' too close to the AAA receipt (figures 160, receipts at x + 1,240); the 1D CPI label
  covered its heading (moved under the chart); '+31%' overlapped the KBB receipt (moved left); the tags' strings crossed the next tag
  (they now trail down); a blank masking-tape strip waited for its words (strips now appear with them); the hand-off label "NEXT: I ·
  THE PRICE OF ENTRY" repeated "the price of" (rule 5: now PRICES, 2019 – 2026); the tape roll lifted away over the landed figure (the
  roll now sits on the tape's end); frame 0 had an empty right half (both tapes now unroll from frame 0; the receipt is there from frame
  0). md5 after stage 1: facts.py 50d86aaf75aa1d96bfeb4790f894951e (stage 2's protected base), items.py 000f5fc36fc57fc8b2227b2945bba6a5,
  scene.py a834805a629b5f40097a0c1186306a92, chapters/ch01.py 525f4d8bbb9d51143134b00e494638f2.

### Unsure (stage 1)

- **The title** is the research's TITLE_IDEA; "True Cost of Owning a Car: $1,072 a Month, Not $773" puts the hook in the title but
  "Not $773" could read as if the payment were wrong (they are different measures): not chosen. Both are in meta.json.
- **Line 53** ("An illustration: real rates vary.") is heard "And / In illustration" by both models (the article is light); accepted
  (the screen carries ILLUSTRATION). **Line 79** was re-worded before the freeze ("That's arithmetic, not a promise.") so the
  set-aside stamp can carry the brief's "NOT A FORECAST" (rule 5). **Line 37** re-voiced ("saving" was heard "sating" by both).
- **The end screen**: lines 90-92 last only 8.7 s, so the tail is 6.9 s (set_tail45.py); stage 4 may prefer music over the tail.
- **No photograph**: the repo's showroom photo shows branded models and a dealer (rejected); the Commons leads were not fetched (the
  brief: don't burn time on 429s). The film works drawn.
- **1A's lower third is empty for lines 1-5** (the hook's tapes sit in the upper two thirds while the camera pushes in; lines 6-8 fill
  it). Stage 4 may judge it on the full render.
- The J1 panel (chapter I's title) sits in the left end bay and is never on screen in chapter I (the film opens on 1A, as in
  L040-L044); stage 4 may show it in the whole-world view. `pipeline/briefs/looks_used.txt` was NOT edited (read-only): add THE
  GARAGE FLOOR AT FOUR (L045) there (the owner's job).
- The Edmunds figures (SECOND) and the Short 152's negative-equity figures are not voiced; IV says only that "any shortfall can roll
  into the next loan" (the research's STORY). Stage 3 may show the 152 Short's dated figure on screen only with its label ("Edmunds,
  Q3 2026, as reported by CBT News, 22 Oct 2026").

## Done (stage 2, 2 Jan 2027 UTC): chapters II and III

- **THE UNIT OF CHAPTER II**: the voice says YEARLY dollars (lines 25-34), so II has its own axis: a second steel tape measure
  printed PER YEAR, floor tape jointed every $1,000 (`F.S2_UNIT` "1 TAPE SEGMENT = $1,000 A YEAR", on 2A, 2B, 2C, 3A). Monthly and
  yearly never share an axis; the one monthly figure in II is a note (2C: `F.S2_MONTH` "= $1,071.92 A MONTH × 12 · COMPUTED", the
  tie to 1A). Axes: 2A-2B $0-$3,000 (0.7 px/$), 2C and 3A $0-$13,000 (0.2 px/$), 2D-2E $0-$17,000 (0.12 px/$, "$2K" labels,
  `F.K_TICK`), 2F $0-$14,000 (0.15 px/$); III: percent tape measures (`F.PCT_TICK`): 3B-3C 0-100% of the new price (20 px/%),
  3D and 3E 0-70% lost (40 px/%).
- `facts.py` **STAGE-2 BLOCK** (`insert_block45_s2.py`, source `tools/long_film/L045/facts/stage2_block.py`): every on-screen
  string of II-III that carries a figure, computed and asserted (`S2_*`, `S2A_*` .. `S2F_*`, `S3A_*` .. `S3F_*`, `YEAR_TICK`,
  `K_TICK`, `PCT_TICK`, `_CAT_NAME`, `ev_fuel_saving` ($1,502.50, COMPUTED), `kbb_lost_5y` (55%, KBB's table; its text "about
  55%")); AAA's rounding asserted (the rounded parts make $12,864, the exact ones $12,863.50, AAA's total $12,863; maintenance
  $1,759.50 = 11.73¢ × 15,000, `round()` = $1,760: the screen shows AAA's own total, never a sum of rounded parts); every source
  phrase used on screen asserted in the research docstring (AAA's insurance profile, finance "5-year loan, with 15% down", license
  and fees, "1/2-ton pickups", "seven vehicle categories and 34 top-selling models", AAA's "cannot be directly compared to the
  average ownership total", AAA's depreciation definition (purchase price − trade-in value), KBB's page "undated; read 1 Jan 2027",
  "about 55%", iSeeCars' 950,000 cars and inflation-adjusted MSRPs). `PAYOFF_OVERRIDE[3]` = ("CLOSED · III · THE COST WITH NO
  BILL", "ANSWER A: DEPRECIATION · $4,422 A YEAR", "A RANGE, NOT ONE NUMBER"); U2 keeps stage 1's draft ($12,863 A YEAR · NEW CAR ·
  5 YEARS · 75,000 MILES / ONE BLOCK HAS NO BILL). No AAA_2025, no Short 068/111 $14,311, no model names, no brands.
- `script.json`: hero / typed of lines 24-47 rewritten by `heroes45_s2.py` (asserts id / text / spoken / gap_after of all 92 lines
  against `script_voiced.json`); `make_beats.py`: **0 warnings**. Voice files unchanged (`md5sum -c voice_hash.txt` OK).
- `items.py` (END; docstring updated): `FuelCan` (generic red jerry can, no brand), `TireStack`, `PlateTag` (BLANK plate-sized
  tag, no letters / numbers / state, a blank teal sticker), `Spike` (receipt spike; `base=False` = just the nail over spiked
  receipts), `GlowBox` (orange box that pulses once), `SmallTag` (manila tag on a string, optional letter ring, lines lit at times,
  `string_to=` ties it to a mirror), `Marker` (an upright strip of tape on an axis), `PeelTape` (a strip of tape peeled off from the
  right until nothing is left). Fixed during the stage: `TireStack` restored its layer twice (a missing restore blanked frames).
- **Chapter I is pixel-identical** (`pixdump45.py` / `pixcmp45.py` at 0, 2.9, 14.8, 29.3, 35.6, 52.1, 66.5, 77.5, 88.1, 94.8, 97.6
  s against a stage-1 copy: max diff 0 at every time). scene.py and ch01.py untouched.

### What chapter II contains (`chapters/ch02.py`, row 2, running LEFT, stations 2A..2F at x = 27,000 ... 0; its docstring lists all)

- **2A (24-27) PER YEAR**: the yearly tape measure is pulled out on line 24, PER YEAR sprayed on "year", the unit strip on "by
  year"; two rolls wait at $0 ($?,??? placeholders): INSURANCE (blue) lands $2,098 on "two" with AAA's profile in two notes (FULL
  COVERAGE · DRIVER UNDER 65 · 6+ YEARS DRIVING / NO ACCIDENTS · SUBURB OR CITY, on "full"); FUEL (yellow) $2,598 on "two" (17.32¢ A
  MILE × 15,000 MILES · COMPUTED); a generic red fuel can; two dated receipts side by side, laid out on arrival with their first
  line: AAA · 15 SEP 2026 / PRICED AT $4.15/GAL ("four") and EIA · NOV 2026 / REGULAR $3.82/GAL ("three"); the AAA receipt top
  right.
- **2B (28-30) THREE MORE PARTS** (same axis): MAINTENANCE + TIRES $1,760 ("one"; 11.73¢ A MILE × 15,000 = $1,759.50 ≈ $1,760 ·
  COMPUTED; a tire stack drops on "tires"), LOAN INTEREST $1,184 ("one"; 5-YEAR LOAN · 15% DOWN · NATIONAL AVERAGE RATE), LICENSE +
  TAXES $802 ("eight"; TAXES + FEES AT PURCHASE · YEARLY LICENSE FEES; a blank plate tag drops on "License"); the AAA receipt.
- **2C (31-32) THE WHOLE BILL · PER YEAR** (II's revealing move: it arrives pushed in at zoom 1.28 on the bill and pulls back to the
  whole station on "Altogether"; the heading, the unit strip, the colour key and the tape measure (pulled out during the pull-back)
  appear with the pull-back so nothing straddles the close frame): the five parts end to end in `F.PART_ORDER` (II's colours and
  order); the hook's ORANGE tape lies over them and is PEELED OFF as the camera lands (`PeelTape`: the cost re-laid in six colours);
  on "block" one more block is drawn on as a DASHED, UNNAMED outline ("?"), $4,422 on "four"; five bills on a spike (the AAA receipt
  on top) and an EMPTY spike, ringed orange with NO BILL on "no". Line 32: AAA'S TOTAL $12,863 at the end of the tape on "twelve",
  NEW CAR · 5 YEARS · 75,000 MILES, $35 / DAY ("thirty-five"; AAA printed $35.24), 86¢ / MILE ("eighty-six"), the ÷ 12 note, a colour
  key (INSURANCE, FUEL, MAINTENANCE + TIRES, LOAN INTEREST, LICENSE + TAXES, ? · NO BILL).
- **2D (33) BY TYPE OF CAR · PER YEAR**: eight rows true to scale from $0: AAA's seven categories in grey vinyl, smallest first
  (SMALL SEDAN $9,259 on "nine", the middle five as their tapes unroll, 1/2-TON PICKUP $16,449 on "sixteen"; AAA's own name; rule 5:
  "half-ton pickup" is spoken) and AAA's AVERAGE $12,863 in ORANGE in its place; NEW CAR · 5 YEARS · 75,000 MILES; the AAA receipt.
- **2E (34) BY MILEAGE · PER YEAR** (2D's axis): 10,000 MI/YR $10,992 ("ten"), 15,000 MI/YR $12,863 (orange; AAA'S BASE · NEW CAR
  · 5 YEARS · 75,000 MILES), 20,000 MI/YR $14,799 ("fourteen"); AAA's cost a mile under each ($1.10 / 86¢ / 74¢, the fact sheet);
  NEW CAR · 5 YEARS · MILES AS SHOWN; a generic car rolls along the bottom from "ten" to past "fourteen".
- **2F (35-37) MEDIUM SEDANS ONLY** (AAA: NOT COMPARABLE WITH THE $12,863 AVERAGE; NEW CAR · 5 YEARS · 75,000 MILES): three generic
  cars roll in on "Electric" / "gas" / "hybrid"; three stacked tapes in the six colours, FUEL FIRST (so line 35 compares fuel from
  $0) and the dashed block last, unroll to fuel: FUEL $712.50 ("seven"; AAA printed $712.50, the voice "about $713"), FUEL $2,215
  ("two"), FUEL $1,436 (0.85 s after; not spoken); line 36 on to the totals $13,662 ("thirteen"), $10,582 ("ten"), $10,204 ("ten",
  nth=1); line 37: the three fuel tapes boxed on "saving" with ELECTRIC FUEL: $1,502.50 LESS A YEAR · COMPUTED, then the three
  dashed blocks glow orange on "biggest" with $6,786 / $3,330 / $3,739 inside (still unnamed; no cause, no tax credit, no resale
  talk); NEXT: III · THE MISSING BILL (rule 5: not "the block with no bill") and the arrow out LEFT; Veil at E(37) + 0.1. Last key
  E(37) - 0.15.

### What chapter III contains (`chapters/ch03.py`, row 3, running RIGHT, stations 3A..3F at x = 0 ... 27,000)

- **3A (38-41) THE SIXTH PART · PER YEAR**: 2C's bill again (AAA'S TOTAL $12,863, NEW CAR · 5 YEARS · 75,000 MILES); the dashed
  block fills charcoal from "depreciation" + 0.2 s (the camera lands mid-sweep) and DEPRECIATION is written on it; **ANSWER A**: a
  new small manila tag A · THE COST WITH NO BILL? · DEPRECIATION (lit at "depreciation" + 0.6) with an orange `TickMark`; AAA's
  definition NEW PRICE − TRADE-IN VALUE AFTER 5 YEARS · AAA on "gap". Line 39: $4,422 pings on "four"; the block laid five times
  under itself (true to scale) and $22,110 on "twenty-two" (nth=1: the first is inside "four hundred twenty-two") with OVER 5 YEARS
  / $4,422 × 5. Line 40: 34% written on the block on "third", boxed orange; ≈ 1/3 · BIGGEST OF THE SIX on "largest". Line 41: a
  generic car (no badge, no plate) and a manila trade-in tag tied to its mirror: PAID AT THE END: ("paid") / SOLD · TRADED · ("sold")
  / WRITTEN OFF ("written").
- **3B (42-43) KBB · VALUE LEFT**: six separate rows (never a curve): NEW 100%; each year's slate value tape unrolls over a dashed
  outline of the new price: 84% ("eighty-four"), 72% ("Seventy-two"), 61% ("sixty-one"), 52% (year 4: no word carries it; lands
  0.42 s after "three", before "forty-five"), 45% ("forty-five"); the figures written on the tapes; % OF THE NEW PRICE · AVERAGE TABLE
  · YEAR MARKS ONLY; the receipt KBB / CAR DEPRECIATION / PAGE · UNDATED / READ 1 JAN 2027.
- **3C (44) A SECOND MEASURE** (iSeeCars, same axis): NEW PRICE* 100% and 5 YEARS OLD, whose last 41.8% is PEELED away on
  "forty-one" (41.8% LOST, hidden until its word); KBB's year-5 mark as a dashed orange line on "differ" (KBB TABLE, 5 YEARS: 45%
  LEFT); ASKING PRICES OF 5-YEAR-OLD CARS / VS THEIR NEW PRICE (*INFLATION-ADJUSTED); a generic car with a manila tag ASKING PRICE
  (the tag appears with its words on "asking"); the receipt ISEECARS / MARCH 2026 / ASKING PRICES / 950,000+ CARS.
- **3D (45) ISEECARS · BY MODEL** (no model names; 0-70% lost): LOWEST 9.6% ("nine"), AVERAGE 41.8%, HIGHEST 63.1%
  ("sixty-three") in charcoal tape; a bracket and BY MODEL: 9.6% TO 63.1%; % LOST AFTER 5 YEARS · MODEL NAMES LEFT OUT.
- **3E (46) DIFFERENT MEASURES** (III's revealing move): it arrives pushed in (zoom 1.30) and pulls back during "no single true
  number" (227.02-227.85 s); the whole view is still from 227.85 to 230.00 (2.15 s; review fix), then the camera moves to 3F. Three
  upright tape markers on one axis: 41.8% ISEECARS (ASKING PRICES · MAR 2026), 55% KBB (TABLE, YEAR 5 · READ 1 JAN 2027), AAA ≈ 56% ($22,110 ÷ ITS OWN /
  $39,376 AVERAGE MSRP / COMPUTED · 15 SEP 2026: AAA's basket, never KBB's $51,091); on "range" a hatched band unrolls from 9.6% to
  63.1% (MODELS: 9.6–63.1%), EACH MEASURES SOMETHING DIFFERENT; the heading and the axis label appear with the pull-back. None is
  crowned.
- **3F (47) PER MONTH** (the hand-off: the camera arrives at 230.50 and holds to 231.01; NEXT: IV · THE LOAN is on from 229.85 and
  stays readable into the turn, under the 0.30 Veil): 1A's white $773 MONTHLY LOAN PAYMENT tape on the monthly tape measure
  ($0-$900, 2.0 px/$ as in 1A) with EXPERIAN · Q3 2026 · RELEASED 3 DEC 2026, 1B's tag B lit (SMALLER PAYMENT, BIGGER WHAT? ANSWER:
  CHAPTER IV), the generic car; NEXT: IV · THE LOAN and the arrow out RIGHT; Veil at E(47) + 0.1. Last key E(47) - 0.15 = 231.01.
- Then scene.py's turn: U3 (the override above), over the trench drain, J4 (IV · THE LOAN).
- **The J3 panel** (III · THE COST WITH NO BILL) no longer names the block before line 38: its sub is ONE BLOCK · THREE MEASURES
  (`F.CHAPTERS_OVERRIDE[3]` in the STAGE-2 BLOCK, asserted free of "DEPRECIATION"; stage 1's `F.CHAPTERS` untouched; scene.py reads
  the override in one line, as it reads `PAYOFF_OVERRIDE`).

### Checked (stage 2; final code)

- `out/contact_ch02.jpg` (a still per line + 101.2, 133.95 (the peel), 135.3, 138.6 (the pull-back), 148.5, 160.0, 183.4) and
  `out/contact_ch03.jpg` (a still per line + 189.3, 196.5, 204.5, 213.2, 219.6, 226.9 (pushed in), 228.4 (the pull-back)); strips of
  every move of II and the I→II and II→III turns (scratchpad/L045/strips_a.jpg): clean joins, no empty frame mid-move; 1080p sheets
  (scratchpad/L045/hd_ii.jpg, hd_iii.jpg, hd_3c.jpg): the fuel can, the tire stack, the blank plate tag, the spikes, the cars and the
  tags read as what they are at phone size; no brand, badge, plate number or logo; receipts carry source and date; type sharp.
- 720p drafts with the voice: **`out/draft_ch02.mp4`** (97.8-188.6 s, incl. both turns) and **`out/draft_ch03.mp4`** (185.6-234.2 s),
  frames at every landing (`out/draft_ch02_frames.jpg`, 42 frames before / after; `out/draft_ch03_frames.jpg`, 34): "?" before,
  the value at once, never a value in between; every figure on its word.
- `checks45.py films/L045_car_true_cost 97 235 0.25`: **0 findings**; `clear45.py ... 97 235 0.25` (24 px): **0 findings**;
  `rule445.py ... 1 47`: **clean**; `make_beats.py`: **0 warnings**; `facts.py`: every assert passes; voice md5s OK.
- Fixed after the passes: a `TireStack` layer left open blanked every later frame (restore added); 2B's notes sat 7-9 px under their
  tapes (rows re-spaced: labels at row - 100, notes at row + 158, pitch 350); 2F's FUEL figure 12 px over the gas tape (raised);
  3E's KBB note reached the pushed frame's 5 % edge (shortened to TABLE, YEAR 5 · READ 1 JAN 2027); 3D's bracket ran into its
  receipt (the axis widened to 0-70 %, the receipt moved bottom right, three lines); 2C's close frame would have cut the "$2,000"
  tick label and the heading (the tape measure is pulled out and the heading / key appear with the pull-back; the empty spike moved
  up above the close frame's 74 % line); 3C's "??.?% LOST" placeholder sat on the slate tape before the peel (now hidden until the
  word); the ASKING PRICE and trade-in tags were blank before their words (they now appear with them); the hatched band's roll
  lifted away as a grey box (roll off).
- md5 after stage 2: **facts.py 9cd9bc5cca33e28ab22c9ffac96d329a** (stage 3's protected base), items.py
  5b3b0c9bce006f1562ee98036b39de2f, scene.py 8bfd70d2606d0c547540fda8e830493a (one reader line for `F.CHAPTERS_OVERRIDE`, review fix), chapters/ch01.py
  525f4d8bbb9d51143134b00e494638f2 (unchanged), chapters/ch02.py 4d5667872ff796d9f92c6c6dfb9985c5, chapters/ch03.py
  1a6acde3c07cff388f0a66ee21b8c355, script.json fab9d6e6e7d8b1afd535749c28e85417, audio/narration.m4a fa199fba0777c48cd7f9a3046c1c49d4
  (unchanged).

### Review fixes (stage 2, after the coordinator's review)

- J3's sub no longer names depreciation before line 38 (`F.CHAPTERS_OVERRIDE`, see above); 3E's whole view holds 2.15 s (pull-back
  227.02-227.85, still to 230.00). Re-checked: chapter I pixel-identical (11 times, max diff 0); `checks45` / `clear45` over 224-236
  s: 0 findings; `rule445` 38-47: clean; facts.py: every assert passes; strips of the II→III turn and of 3E → 3F → the turn
  (scratchpad/L045/strips_b.jpg); `out/contact_ch03.jpg` re-made (+ 188.2 (J3), 228.0, 229.9); `out/draft_ch03.mp4` and
  `out/draft_ch03_frames.jpg` re-rendered. `insert_block45_s3.py`'s `STAGE2_MD5` updated to the new facts.py md5.

### Unsure (stage 2)

- **2F's order is fuel first** (then insurance, maintenance, interest, license + taxes, the block last), not `F.PART_ORDER`, so the
  three fuel tapes start at $0 and compare true to scale on line 35. Everywhere else (2C, 3A) the order is `F.PART_ORDER`.
- **3F holds about 0.5 s** at rest (230.50-231.01; line 47 is 1.0 s) after a 0.5 s move from 3E; NEXT: IV is on screen from the
  arrival into the turn. 3E's whole view now holds 2.15 s (review fix), which shortened the 3E -> 3F move.
- **2A's heading** is sprayed on "year" (2.4 s after the camera lands); the station is laid out before it (rolls, labels,
  placeholders, receipts, the can). **2A's right middle** is a little bare (the can sits lower right).
- **$712.50** is shown (AAA printed it); the voice says "about seven hundred thirteen". **KBB 55%** on 3E is KBB's table (100% −
  45%) with its date (READ 1 JAN 2027); KBB's text says "about 55%" and its FAQ "about 60%" (not shown).
- (Fixed in review: the J3 panel's sub no longer reads DEPRECIATION during the II→III turn.)

## Done (stage 3, 2 Jan 2027 UTC): chapters IV and V

- `facts.py` **STAGE-3 BLOCK** (`insert_block45_s3.py`, source `tools/long_film/L045/facts/stage3_block.py`; the MODEL, FILM and
  STAGE-2 BLOCKS untouched: the inserter asserts everything outside the block is stage 2's md5 9cd9bc5c...): every on-screen string
  of IV-V that carries a figure, computed and asserted (`S4A_*` .. `S4F_*`, `S5A_*` .. `S5F_*`, `_r`, `_other`). Among the asserts:
  the formula strip IS `payment()` for all four terms; the term shares are Experian's five buckets (73+ = 29.0 / 31.1 / 35.5%);
  19.08% is EXP_PAY_DIST["Loan"]["$1,000+"] (slide 39's Loan row; Edmunds never used); $389 = $1,038 − $649 and $4,673 = $10,609 −
  $5,936 from LOAN_GRID; the cushions +$4,161 / +$3,510 / +$3,729 / +$5,352 / +$8,404 (= CUSHION m84) and the 48-month loan paid off
  by year 4; ALL OTHER 16.3 = 100 − the five BLS shares; BLS's four transportation parts sum to $13,490 (BLS rounding, $2 under
  $13,492); ≈ 95% = $12,863 ÷ $13,492; the used price $24,019 = 61% × $39,376; every assumption receipt line ≤ 21 characters; the
  used tape's six parts = USED_5Y at × 1 / 1.5 / 2 exactly; AAA's parts × 5 = $64,317.50 vs AAA's $64,315 (the figure shown is AAA's
  total × 5); −$9,312 = $22,110 − $12,798 (voice "about $9,300"), +$396 = $6,316 − $5,920; gaps $8,914 / $4,515 (≈ half) / $116
  (LEVEL ($116), never zero). `PAYOFF_OVERRIDE.update` 4 and 5 (U4: CLOSED · IV · THE LOAN · SAME-RATE ILLUSTRATION / 84 VS 48
  MONTHS: $389 LESS A MONTH / ANSWER B: $4,673 MORE INTEREST; U5: CLOSED · V · THE BUDGET · USED OR NEW / ONE NEW CAR ≈ 95% OF A
  HOUSEHOLD'S TRANSPORT / ANSWER C: CHEAPER, BY LESS THAN IT LOOKS). No `CHAPTERS_OVERRIDE` needed (J4 / J5 name nothing early).
- `script.json`: hero / typed of lines 48-71 rewritten by `heroes45_s3.py` (asserts id / text / spoken / gap_after of all 92 lines
  against `script_voiced.json`); `make_beats.py`: **0 warnings** (BLS's monthly figure is typed "≈ $1,124 / MONTH": "124 A MONTH"
  was a substring of the caption). Voice files unchanged (`md5sum -c voice_hash.txt` OK).
- `items.py` (END; docstring updated): `TileGrid` (10 × 10 floor-tape tiles, 1 tile = 1 %, chalk squares painted in by category in
  reading order; a category ending part-way through a tile fills only that share; `hi_t` rings a category), `SteelRule` (a steel
  rule printed in dollars, no case: a SECOND, different axis), `StackTape` (stacked tape whose parts' lengths are keyed over time: a
  growing block pushes the later ones along; `part_x(i, t)`), `FormulaStrip` (marker on masking tape with a raised exponent run),
  `DashBlock` (a dashed orange block with a label and no figure, movable). `clear45.py` now counts TileGrid, SteelRule, StackTape and
  DashBlock as bars (both copies).
- **Chapters I-III are pixel-identical** (`pixdump45.py` at 20 times 0-230.9 s before any stage-3 change, again after: max diff 0 at
  every time). scene.py, ch01-ch03 untouched.

### What chapter IV contains (`chapters/ch04.py`, row 4, running LEFT, stations 4A..4F at x = 27,000 ... 0; its docstring lists all)

- **4A (48-49) THE AVERAGE LOAN**: a long thermal loan slip (EXPERIAN · Q3 2026 / NEW VEHICLES · AVERAGES / RELEASED 3 DEC 2026):
  AMOUNT **$43,898** on "forty-three" (orange), RATE · APR **6.36%** on "six", TERM **69.3 MONTHS** on "sixty-nine" ("?" before);
  the formula ONCE in marker on two masking-tape strips: PAYMENT = / P × r ÷ (1 − (1 + r)^−n) with "P = THE AMOUNT BORROWED" and
  "r = APR ÷ 12 · n = MONTHS" (THE STANDARD LOAN FORMULA); a generic car. $761 is NOT shown (so no "average payment" caveat needed).
- **4B (50-51) LOAN TERMS · NEW VEHICLES**: three dated 100% stacked tapes (Q3 2024 / 2025 / 2026; dashed 100% outlines laid out
  first) on a percent tape measure (0-100% over 1,800 px), Experian's buckets 1–48 / 49–60 / 61–72 / 73–84 / 85+ months (greys,
  the two longest orange); Q3 2026 lands **35.5%** on "thirty-five"; the column header 73+ MONTHS on "longer"; Q3 2024 **29.0%** on
  "twenty-nine"; Q3 2025 31.1% (no word) 0.45 s later; key, note (% OF NEW-VEHICLE LOANS BY TERM · Q3 OF EACH YEAR · EACH ROW =
  100%), Experian receipt.
- **4C (52) PAYMENT SIZE · NEW LOANS**: a 10 × 10 TileGrid, 80.92 tiles of white payment tape and 19.08 chalk tiles painted orange
  in a sweep on "one in five" (19 full + 8% of the 20th); **19.1%** on "five", ≈ 1 IN 5; EXPERIAN · Q3 2026 · NEW-VEHICLE LOAN
  PAYMENTS OF $1,000+ on "thousand" (rule 5: not "new-car loan payments"); 1 SQUARE = 1% OF PAYMENTS · LOANS ONLY, NOT LEASES.
- **4D (53-58) THE GRID** (ILLUSTRATION stencil on "illustration", SAME 6.36% RATE, EVERY TERM on "rate", ACTUAL RATES DIFFER on
  "vary", NO FEES OR TAXES FINANCED at the top): PER MONTH on the monthly tape measure (1A's 2.0 px/$, white tape, 1 TAPE SEGMENT =
  $100 A MONTH) with the four payment figures in one column; TOTAL INTEREST · WHOLE LOAN (stencil) on a steel rule ($0-$12K,
  0.12 px/$, violet tape jointed every $1,000). Each new row's payment tape first copies the row above, then SHRINKS to its own;
  its interest tape runs to the row above's length, pauses, then GROWS on: 48 MO **$1,038** ("one") / **$5,936** ("five"); 60 MO
  $856 / $7,464 (no word, at E(54) + 0.08); 72 MO **$735** ("seven", 2nd) / **$9,022** ("nine"); 84 MO **$649** ("six") / **$10,609**
  ("ten"). Line 56: a dashed line at $1,038 down past row 84, a bracket $649-$1,038 and **−$389 A MONTH · COMPUTED** on "three";
  line 57: a dashed line at $5,936 and the 84-month excess boxed on "four"; **ANSWER B**: tag B (laid out from the arrival with its
  question SMALLER PAYMENT, BIGGER WHAT?) lights INTEREST: +$4,673 / 84 VS 48 MONTHS · ILLUSTRATION at "four" + 0.15 with an orange
  tick 0.35 s later (held ~3.8 s); line 58: the 84-month payment boxed on "smaller", the 84-month interest on "bigger".
- **4E (59) VALUE VS LOAN BALANCE** (ILLUSTRATION · COMPUTED; YEAR MARKS ONLY; AVERAGE PRICE AND LOAN; KBB AVERAGE DEPRECIATION; NO
  TAXES OR FEES FINANCED; +$ = VALUE − OWED (84 MO); receipt KBB PRICE, NOV 2026 / PUB. 9 DEC 2026 / EXPERIAN Q3 2026 LOAN): five
  separate year rows on a dollar tape measure ($0-$50K, 0.027 px/$, lying low at y + 620 so its tip stays under the caption mask
  when pushed in): VALUE (slate) unrolls on "loses", OWED · 84-MONTH LOAN (white) on "long", OWED · 48-MONTH LOAN (thin white; none
  in years 4-5) after; the cushions boxed on "little" and written on "owed", each with its year on masking tape beside it (YR 1
  +$4,161 / YR 2 +$3,510 / YR 3 +$3,729 / YR 4 +$5,352 / YR 5 +$8,404; "YR 4 +$?,???" from the arrival). **IV's revealing move**: on
  "a little above" the camera pushes in (zoom 1.45, centre x + 200) on the cushions and the notes; the left YEAR labels go wholly out
  of frame, the YR labels, ILLUSTRATION · COMPUTED and the KBB / Experian receipt stay wholly in.
- **4F (60-61) SOLD OR TRADED EARLY?** (no figure: IF THE CAR FETCHES LESS THAN IS STILL OWED / A POSSIBILITY, NOT AN AVERAGE · NOT
  TO SCALE): STILL OWED (white) longer than WHAT THE CAR FETCHES (slate); the car rolls away on "trade"; a dashed orange SHORTFALL?
  block appears on "shortfall" and rolls down onto the start of a NEXT LOAN tape on "roll", which unrolls after it on "next" as a
  second car rolls in; NEXT: V · THE BUDGET · USED OR NEW and the arrow out LEFT; Veil at E(61) + 0.1. Last key E(61) − 0.15.
- Then scene.py's turn: U4 (the override), the trench drain, J5.

### What chapter V contains (`chapters/ch05.py`, row 5, running RIGHT, stations 5A..5F at x = 0 ... 27,000; its docstring lists all)

- **5A (62-63) EVERY $100 SPENT · 2025**: a 10 × 10 TileGrid (1 SQUARE = 1% OF SPENDING) painted in reading order by category:
  transportation (orange) on "transportation", the others after "spending"; the key with BLS's shares (HOUSING 33.9% /
  TRANSPORTATION **16.5%** on "sixteen" / FOOD 13.0% / PERSONAL INSURANCE + PENSIONS 12.4% / HEALTHCARE 7.9% / ALL OTHER · COMPUTED
  16.3%); **$13,492** A YEAR · TRANSPORTATION on "thirteen"; **≈ $1,124 / MONTH** ($13,492 ÷ 12 · COMPUTED) on "one"; **#2 AFTER
  HOUSING** on "second" and the housing tiles ringed orange on "housing"; the BLS receipt (CONSUMER EXPENDITURE SURVEY · 2025 / ALL
  HOUSEHOLDS (CONSUMER UNITS) / RELEASED 29 OCT 2026). Tiles counted on a 1080p still: 33.9 / 16.5 / 13.0 / 12.4 / 7.9 / 16.3.
- **5B (64) WHAT THE AVERAGE COVERS** (explained before compared): BLS 2025 · A HOUSEHOLD'S TRANSPORTATION $13,492 on a yearly tape
  measure ($0-$14K, 0.12 px/$) in BLS's four parts (VEHICLE PURCHASES $5,023 · GASOLINE + OTHER FUELS $2,503 · OTHER VEHICLE EXPENSES
  $4,765 (INSURANCE, REPAIRS, LEASES, LICENSES, FINANCE) · PUBLIC + OTHER TRANSPORTATION $1,199; BLS'S PARTS AS PUBLISHED (ROUNDED));
  ALL HOUSEHOLDS (CONSUMER UNITS) · NEW AND OLD VEHICLES on "every"; a newer car rolls in on "new", an older one on "old"; **1.9
  VEHICLES** PER HOUSEHOLD on "one"; 89% HAVE ONE OR MORE; the BLS receipt.
- **5C (65) ONE CAR · ONE HOUSEHOLD** (1 TAPE SEGMENT = $1,000 A YEAR; $0-$14K, 0.18 px/$): AAA 2026 · NEW CAR **$12,863** (orange,
  the hook's colour; NEW CAR · 5 YEARS · 75,000 MILES; FULL COST, PER YEAR) unrolls and lands on "Triple", beside BLS 2025 ·
  HOUSEHOLD $13,492 (ALL ITS VEHICLES, FUEL, INSURANCE, FARES · CASH SPENT, PER YEAR); a dashed line at $12,863; **≈ 95%** ($12,863 ÷
  $13,492 · COMPUTED) on "about"; TWO DIFFERENT MEASURES · NOT A SUM (1A's words, orange stencil) on "average"; AAA and BLS receipts.
- **5D (66-67) USED OR NEW · ILLUSTRATION**: **V's revealing move**: the camera arrives pushed in (zoom 1.68) on the two generic cars
  (NEW · AAA 2026 / AVERAGE MSRP $39,376 on a tag tied to its mirror) and pulls back on "illustration" as six thermal receipts are
  laid down, one assumption each: USED: 3 YEARS OLD / 61% OF NEW LEFT (KBB) / × $39,376 AAA MSRP / = $24,019 · COMPUTED · VALUE, YEARS
  6-8: KBB'S YEAR-5 PACE CONTINUED · ASSUMED · USED LOAN: 11.16% / EXPERIAN · Q3 2026 / 5 YEARS · 15% DOWN · INSURANCE, FUEL, LICENSE
  + TAXES: SAME · ASSUMED · REPAIRS: AAA'S NEW-CAR FIGURE × 1, 1.5, 2 · ASSUMED · BOTH: 5 YEARS, 75,000 MILES / NEW = AAA 2026; the
  heading appears with the pull-back; a receipt spike with two bills still on it. Line 67: the used car's tag 3 YEARS OLD / SAME CAR
  TYPE on "three" (its receipt boxed), the 5-years receipt boxed on "five".
- **5E (68-71) 5-YEAR TOTALS** (1 TAPE SEGMENT = $5,000 · OVER 5 YEARS; a steel rule $0-$70K, 0.04 px/$): two StackTapes from $0 in
  II's six colours and `F.PART_ORDER` (depreciation charcoal) beside the two cars (NEW · AAA 2026; 3 YEARS OLD · ILLUSTRATION), a
  colour key below: NEW **$64,315** on "sixty-four" ($22,110 and $5,920 written on its depreciation and interest blocks); USED
  **$55,401** on "fifty-five" ($12,798, $6,316); **DEPRECIATION −$9,312** on "nine" (both depreciation blocks boxed), **INTEREST
  +$396 · COMPUTED** on "three" (2nd; both interest blocks boxed); GAP $8,914 · COMPUTED (bracket + note) 1.2 s later. Line 70: the
  used repair block GROWS from "fifty" (REPAIRS × 1.5 over it; $59,800 lands 0.6 s later; REPAIRS × 1.5 · GAP $4,515 ≈ HALF on
  "halves") and again from "double" (REPAIRS × 2; $64,199 on "gone"; REPAIRS × 2 · LEVEL ($116)): the tapes end level. Replaced
  figures fade out before the tape moves and the new ones land after it stops (no in-between value). Notes: BOTH: 5 YEARS · 75,000
  MILES · NEW = AAA 2026; REPAIRS × 1, 1.5, 2 · OTHER ASSUMPTIONS AT LEFT. **ANSWER C**: tag C (laid out with its question USED:
  REALLY CHEAPER?) lights CHEAPER HERE, BY LESS THAN IT LOOKS / IT DEPENDS ON REPAIRS · ILLUSTRATION at "gone" + 0.05 with an orange
  tick 0.2 s later; 5E holds to L(71) + 1.10 (the tag ~1.9 s, the tick ~1.7 s).
- **5F (71) THE THREE QUESTIONS**: 1B's three WorkTags, each ticked (A in III, B in IV, C in V); NEXT: VI · WHAT YOU CAN TAKE and the
  arrow out RIGHT; the camera arrives at L(71) + 1.58 and holds to E(71) − 0.15 (~0.7 s); Veil at E(71) + 0.1.
- Then scene.py's turn: U5 (the override), the trench drain, J6 and the VI placeholder.

### Checked (stage 3; final code, final timing, words.json)

- `out/contact_ch04.jpg` (a still per line + 234.6, 257.2, 264.95 (the 60-month row), 280.5 (answer B), 284.6 (4E laid out),
  288.6 (pushed in), 291.6, 292.9) and `out/contact_ch05.jpg` (a still per line + 299.4, 313.6, 319.2, 325.5 / 326.9 (5D pushed
  in), 327.4 (pull-back), 328.2, 335.2, 343.9, 350.7, 351.6, 353.3, 354.6 (answer C), 355.5); strips of every move of IV and V and
  of the III→IV, IV→V and V→VI turns (`scratchpad/L045/s3/strips_turns.jpg`): U3 / U4 / U5 whole as the camera lands, J4 / J5 / J6
  sprayed, no empty frame mid-move (props pass). 1080p stills (`scratchpad/L045/s3/hd_*.jpg`): 4A (the formula strip and its
  exponent read), 4D (the grid, tag B), 4B, 4E pushed, 5A (tiles counted), 5B, 5C, 5D (six receipts), 5E; type sharp; no brand,
  badge, plate or logo; every receipt carries its source and date.
- `checks45.py films/L045_car_true_cost 231 359 0.25`: **0 findings**; `clear45.py ... 231 359 0.25` (24 px; now with the stage-3
  bars): **0 findings**; `rule445.py ... 1 71`: **clean**; `make_beats.py`: **0 warnings**; `facts.py`: every assert passes; voice
  md5s OK; chapters I-III pixel-identical.
- The 720p drafts with the voice: **`out/draft_ch04.mp4`** (230.5-299.5 s, incl. the III→IV and IV→V turns; re-rendered after the
  last fix) and **`out/draft_ch05.mp4`** (296.0-359.5 s, incl. the V→VI turn), frames before / after every landing
  (`out/draft_ch04_frames.jpg`, 48 frames; `out/draft_ch05_frames.jpg`, 36; times from `landings45_s3.py`): "?" before, the value at
  once, never a value in between; every figure on its word; the 5E totals fade out before the tape moves and land after it stops.
- **Fixed after the passes**: 4B's receipt collided with the key and the note (moved; key spacing tightened; widened: a SMALL line),
  the 73+ bracket sat over the still-empty 2024 row (now the figures' column header), two rows were blank during line 50 (dashed
  100% outlines laid out first), Q3 2025's unspoken 31.1% landed 0.15 s before the move (now 0.45 s after 29.0%); 4D's TOTAL
  INTEREST heading was hidden by the tape measure's case (moved right of it), the steel rule's $ labels crowded ($2K ...), tag B's
  tick crossed its question, the shrinking payment tapes ran over their own "?" placeholders (the payment figures now sit in one
  column after the longest tape; −$389 under row 84 with a bracket), NO FEES OR TAXES FINANCED ran into the unit strip; 4E's notes
  were too wide for the pushed frame and the ILLUSTRATION / COMPUTED labels fell outside it (a narrower $0-$50K axis, the column
  now stays in the pushed frame while the year labels go wholly out), its rows arrived without placeholders ("+$?,???" now); the
  formula's exponent box overlapped its run (checks45 OVER: wider run gap); 5A's long category name ran into the next figure
  (NEAR: figure column moved), "124 A MONTH" (make_beats: now "≈ $1,124 / MONTH"); 5B's sub-line and figures crowded the rows and
  the NEW label (figures inline, rows re-spaced, smaller cars), 89% OWN OR LEASE AT LEAST ONE reached the right edge (now 89% HAVE
  ONE OR MORE); 5C's AAA label lay under the tape roll, its notes ran together; 5D's tags touched the receipts (cars and tags moved
  left; a tag line under 20 px: wider), no revealing move in V (5D now arrives pushed in and pulls back on "illustration"); 5E's
  REPAIRS × 1.5 sat on the steel rule (now over the repair block), × 1.5 / × 2 overlapped while cross-fading, answer C's tick landed
  in the notes (now after the question), no ILLUSTRATION / ASSUMED label in 5E before line 70 (3 YEARS OLD · ILLUSTRATION and
  REPAIRS × 1, 1.5, 2 · OTHER ASSUMPTIONS AT LEFT added), replaced figures faded while the tape moved under them (they now fade out
  0.6 s before), the used label sat 1-8 px from a car, the rule's last label overhung; answer C's hold lengthened to ~1.9 s. Rule 5:
  "THE SAME TYPE OF CAR" (line 67) is now SAME CAR TYPE; "new-car loan payments" (52) is NEW-VEHICLE LOAN PAYMENTS.
- md5 after stage 3: **facts.py 5df1a2b7327bcb21f7be824b7c1f3809** (stage 4's protected base), items.py
  5f369208727fe0f6a6417288880c1d15, chapters/ch04.py d553b391e87707a2a94d7046d5498239 (after the review fix), chapters/ch05.py
  f2b8e1cd232d6ed8efb721f1d3ae135c, script.json 5daffe84d0dd914b503bbd404dd27575, beats.md ead081589eb883867873f0e76dd58778;
  unchanged: scene.py 8bfd70d2606d0c547540fda8e830493a, ch01.py 525f4d8bbb9d51143134b00e494638f2, ch02.py
  4d5667872ff796d9f92c6c6dfb9985c5, ch03.py 1a6acde3c07cff388f0a66ee21b8c355, audio/narration.m4a fa199fba0777c48cd7f9a3046c1c49d4.

### Review fixes (stage 3, after the coordinator's review)

- **4E**: in the push-in the left YEAR 1-5 labels are out of frame, so each cushion now carries its year on masking tape (YR 1 ·
  +$4,161 ... YR 5; "YR 4 +$?,???" before "owed"), wholly inside the frame in the wide view, during the push and at rest (the
  axis narrowed to 0.027 px/$ and the notes column moved to x + 420 so row 1 clears it; the push-in re-centred at x + 200, zoom
  1.45, so ILLUSTRATION · COMPUTED and the receipt stay in). The small grey rectangle in the pushed frame (about x 1,075, y 855 at
  288.6 s) was the tip hook of 4E's tape measure showing through the caption mask's soft edge: the tape measure now lies at y + 620
  and its tip stays under the mask. Re-checked: checks45 / clear45 231-359 s 0 findings, rule445 1-71 clean, chapters I-III and V
  pixel-identical (32 frames: 20 in I-III, 12 in V; max diff 0), facts.py unchanged (5df1a2b7...); `out/contact_ch04.jpg` and
  `out/draft_ch04.mp4` / `out/draft_ch04_frames.jpg` re-made; still `scratchpad/L045/s3/hd_288.6.jpg`.

### Unsure (stage 3)

- **4D is dense** (eight rows, two axes, the illustration notes and tag B): it reads on 1080p stills; at phone size the 64-66 world
  px notes are at the floor. The payment figures stand in one column after the longest tape (a table) rather than at each tape's end.
- **4E's push-in is mild** (zoom 1.45, not a dramatic close-up) so that the ILLUSTRATION / COMPUTED notes and the sources stay in the
  pushed frame with the cushions; it holds ~1.6 s before the move to 4F.
- **4F's shortfall is a schematic** with no axis (NOT TO SCALE · A POSSIBILITY, NOT AN AVERAGE): the lengths are arbitrary by design;
  no Edmunds / Short 152 figure is shown.
- **The used-vs-new assumptions live on 5D's six receipts**; 5E (5400 px to the right) carries ILLUSTRATION, REPAIRS × 1, 1.5, 2 ·
  OTHER ASSUMPTIONS AT LEFT and BOTH: 5 YEARS · 75,000 MILES · NEW = AAA 2026. The new car's tape is AAA's parts × 5 ($64,317.50),
  labelled with AAA's total × 5 ($64,315) (AAA's own rounding, as in II).
- **BLS's four transportation parts** sum to $13,490, $2 under BLS's $13,492 (BLS rounding), labelled BLS'S PARTS AS PUBLISHED
  (ROUNDED). HOUSEHOLDS (CONSUMER UNITS) appears twice (5A's receipt, 5B's line).
- **Tags B and C are laid out from their station's arrival** with only the question lit (two thirds of the tag waits for the answer).
- **5F holds ~0.7 s** (the camera arrives at L(71) + 1.58 after answer C's 1.9 s hold) with 1B's three tags ticked; stage 4 may tick
  them again in the whole-world view.

## What stage 3 must know (from stage 2)

- **Protected base**: facts.py md5 after stage 2 = **9cd9bc5cca33e28ab22c9ffac96d329a**. `insert_block45_s3.py` is READY (scratchpad
  and `tools/long_film/L045/`): `STAGE2_MD5` set, markers `# >>> STAGE-3 BLOCK BEGIN (insert_block45_s3.py)` / `# <<< STAGE-3 BLOCK
  END`, reads `facts/stage3_block.py` (dry-tested on a copy, idempotent). Names already bound by stage 2 (scan before adding):
  `S2_*`, `S2A_*` .. `S2F_*`, `S3A_*` .. `S3F_*`, `YEAR_TICK`, `K_TICK`, `PCT_TICK`, `_CAT_NAME`, `ev_fuel_saving`, `kbb_lost_5y`,
  `CHAPTERS_OVERRIDE` (holds 3: J3's sub; a later stage adds to it with `.update`); `PAYOFF_OVERRIDE` holds 3 (U3); U4 / U5 are
  stage 1's drafts. `heroes45_s2.py` is the pattern for `heroes45_s3.py` (lines 48-71;
  `n == 24`); run make_beats after.
- **Chapter IV starts at L(48) = 233.97** on 4A (x 27,000, y 9,000, travelling LEFT); III's last key is E(47) - 0.15 = 231.01 on
  3F (x 27,000, y 6,000). 3F hands over with 1A's white $773 payment tape on the monthly tape measure and 1B's tag B lit: answer B
  in IV (a new small tag or masking strip + an orange `TickMark`, as 3A's `SmallTag(letter="A")` + `TickMark`).
- **IV's loan grid**: payments on the MONTHLY axis (2.0 px/$, `F.A_TICK`, the white `PAY_TAPE`, 1 TAPE SEGMENT = $100 A MONTH) and
  the interest totals on their OWN axis, said on screen (a total over the loan is neither monthly nor yearly: e.g. "TOTAL INTEREST ·
  WHOLE LOAN" on its own tape measure). If $761 (the payment on the average loan) appears, say the average payment ($773) need not
  equal it.
- **V's used vs new** (5-year totals $64,315 / $55,401 / $59,800 / $64,199) can reuse II's yearly language (`F.S2_UNIT`, the six
  `PART_RGB` colours in `F.PART_ORDER`, depreciation charcoal now that III named it) on its own per-5-year axis ($0-$70,000; the
  price tape measure stops at $60,000); 3A already laid depreciation × 5 = $22,110 true to scale at 0.2 px/$. Items ready: `PeelTape`
  (peel a tape off), `GlowBox` (box the part that differs), `SmallTag` (answers, tags on cars), `Marker`, `Spike`, `PlateTag`,
  `TireStack`, `FuelCan`, `CarTop`.
- **For stage 4**: the finale's $1,072 tape in six colours must reuse II's colours (`items.PART_RGB`) and order (`F.PART_ORDER`,
  depreciation last from `F.DEP_FROM` on the monthly axis) exactly: the finale is MONTHLY ($1,072 = `F.PART_MONTHLY`), so label the
  parts per month (2C's bill is the same bill per year: $12,863 = $1,071.92 × 12). Depreciation is NAMED and charcoal from 3A on
  (the dashed "?" block belongs to I-II only). 2C's `PeelTape` shows how the hook's orange tape comes off.
- **Layout lessons from II-III**: text under a tape needs about 40 world px (at 0.9105) to pass clear45's bar rule; a close frame
  (push-in) must keep every tick label of a tape measure wholly in or out (pull the tape measure out with the pull-back, or let items
  appear with it); the close frame's own 74 % line applies while it rests; a blank tag or card must not wait for its words (give it
  `t_in` = its first line's time - 0.2); `Tape(..., roll=False)` for bands that draw on (the roll lifts away as a grey box).
- **W() traps met in II-III**: "twenty-two" in line 39 (first inside "four hundred twenty-two": nth=1); "ten" in line 36 (nth=1 for
  the hybrid); "two" in line 35 is the gas figure; "half-ton pickup" / "miles a year" are spoken (rule 5: 1/2-TON PICKUP, MI/YR);
  "gas priced at" (line 26: the receipt says PRICED AT $4.15/GAL).

## What stage 4 must know (from stage 3)

- **Protected base**: facts.py md5 after stage 3 = **5df1a2b7327bcb21f7be824b7c1f3809**. `insert_block45_s4.py` is READY (scratchpad
  and `tools/long_film/L045/`): `STAGE3_MD5` set, markers `# >>> STAGE-4 BLOCK BEGIN (insert_block45_s4.py)` / `# <<< STAGE-4 BLOCK
  END`, reads `facts/stage4_block.py` (dry-tested on a copy, idempotent). Names bound by stage 3 (scan before adding): `S4A_*` ..
  `S4F_*`, `S5A_*` .. `S5F_*`, `_r`, `_other`; `PAYOFF_OVERRIDE` holds 3, 4, 5 (U6 is stage 1's draft: add yours with `.update`);
  `CHAPTERS_OVERRIDE` holds 3. `heroes45_s3.py` is the pattern for `heroes45_s4.py` (lines 72-92; `n == 21`); run make_beats after.
- **Chapter VI starts at L(72) = 358.82** on 6A (x 27,000, y 15,000, travelling LEFT); V's last key is E(71) − 0.15 = 355.87 on 5F
  (x 27,000, y 12,000) with 1B's three tags ticked and NEXT: VI · WHAT YOU CAN TAKE. The U5 panel reads CLOSED · V · THE BUDGET ·
  USED OR NEW / ONE NEW CAR ≈ 95% OF A HOUSEHOLD'S TRANSPORT / ANSWER C: CHEAPER, BY LESS THAN IT LOOKS.
- **Links for VI**: the set-aside illustration (77-79) starts from 5E's gap: $8,914 over 5 years = `USED_GAP_MONTHLY[1.0]` ≈ $149 a
  month (the research's numbers); 5E showed GAP $8,914 · COMPUTED, then $4,515 and $116 as repairs rise (so say "the base case").
  20/4/10 (80-82) can reuse 4A's loan slip look and the formula's letters (the formula is shown ONCE, in 4A: do not write it again).
- **Items ready** (stage 3, END of items.py; `clear45.py` counts them as bars): `TileGrid` (a 100-tile grid: VI's commute shares
  69.8 / 3.8 could use it), `SteelRule` (a second, different axis with no case), `StackTape` (stacked tape with keyed part lengths:
  the finale's six-colour monthly tape could be one; `part_x(i, t)` gives a part's ends), `FormulaStrip`, `DashBlock` (a movable
  dashed block with a label). Sounds they cue: TileGrid "tape" per category, SteelRule "slide", StackTape "tape" on growth, DashBlock
  "marker" + "tape" when it moves.
- **For the finale** (stage 2's notes stand): the $1,072 tape in six colours reuses II's `items.PART_RGB` and `F.PART_ORDER`, MONTHLY
  (`F.PART_MONTHLY`), depreciation charcoal and NAMED (the dashed "?" block belongs to I-II only). V used the same six colours on a
  per-5-year axis (5E); never mix that axis with the monthly one.
- **W() traps met in IV-V**: "seven" inside "seventy-two" (55: nth=1); "three" in 69 (first = "three hundred less": +$396 is nth=1);
  "nine" in 69 (first = "nine thousand"; "ninety-six" comes later); "one" in 63 (first = "one thousand, one hundred") and 64 ("one
  point nine"); "six" in 49 (= "six point three six") and 56 (= "six hundred forty-nine"); "five" in 52 ("one in five"); "new" / "old"
  in 64; "Triple" (65, the AAA name). Line 53 is heard "And / In illustration" (accepted in stage 1): the stamp lands on W(53,
  "illustration").
- **Layout lessons from IV-V**: a push-in must keep every text wholly in or out (4E keeps its notes inside, its labels outside); a
  tape that shrinks from a longer length runs over anything at its final end (put such figures in a column); tags that wait for an
  answer should show their question; replaced figures: fade out (0.6 s) before the tape moves, land again after it stops.

## The voice (Chatterbox; built, checked, FROZEN)

- **Chatterbox** (`films/_kit/voice.json`: exaggeration 0.5, cfg 0.5, temperature 0.7), lead 0.4 s, tail **6.918 s** (`meta.json`; set
  by `set_tail45.py` so the end screen is exactly the last 16.0 s from L(90) - 0.4 = 442.285 s), one take per chapter (each line
  voiced on its own, seed 1000 × id + attempt, joined with 0.65 s pauses), chapter pauses **2.8 s** (`gap_after` of lines 23, 37, 47,
  61, 71), line 89's `gap_after` **3.0 s** (the finale's lift-off), breathing gaps 0.30-0.55 s. Total **458.285 s (7:38.3)**.
- Spellings in `spoken` (keep them in any splice): numbers in words, US style ("seven hundred seventy-three dollars", "one thousand
  seventy-two dollars", "twelve thousand, eight hundred sixty-three dollars", "six point three six percent", "four dollars and fifteen
  cents", "twenty nineteen", "twenty twenty-six"); **"Triple A"** for AAA (heard "AAA"); **"Eye-See-Cars"** for iSeeCars (line 44;
  heard "iSeeCars" / "I see cars"); **"twenty slash four slash ten"** for 20/4/10 (line 80; heard "20-4-10"); "US"; the EIA and BLS
  said in full; APR and MSRP never said.
- How it was built (all logged): the pronunciation test first (`name_test45.py`, `names.txt`, log `names_test.log`; small.en +
  medium.en, beam 5): Triple A, Experian, Kelley Blue Book, Edmunds, depreciation, amortization, sixty-nine months, per mile, the long
  loan sentence: right; iSeeCars -> Eye-See-Cars; "twenty, four, ten" -> "twenty slash four slash ten". Then the voice:
  `chatterbox45.py` (log `audio/chatterbox.log`; 92 lines in about 66 min, 10:19-11:25 UTC, 0 below 0.85 on small.en), then `KEEP_TAKES=1
  tools/film_build.sh films/L045_car_true_cost voice` (split, narration, fonts, assets; 0 flagged), `set_tail45.py`, the build again,
  `word_times.py`. Then **medium.en, beam 5, on ALL 92 lines** (`medium_check45.py`, `audio/voice_check_medium.json`, log
  `scratchpad/L045/medium.log`; soundfile -> numpy).
- **Fixed** (`splice45.py`, one line at a time, `REQUIRE=` a word both models must hear): **79** re-worded (rule 5 with the set-aside
  stamp) -> "That's arithmetic, not a promise. Most of that pile is the money itself." (REQUIRE=promise; both 1.00); **37** "The fuel
  saving was real" (both heard "sating") -> re-voiced (REQUIRE=saving; medium 1.00, small 0.97); lines 36-38 re-checked with medium and
  merged; `audio/voice_check.json` (small.en) has the splices merged. The pre-splice takes are in `scratchpad/L045/takes_v1/`.
- **Accepted** (small.en mean 0.995, medium.en mean 0.996, 87 of 92 lines at 0.97 or more on medium; the other model heard each right
  unless noted): 9 medium "Stretching alone" (small right), 10 / 23 small "the used car" / "the car" (medium right), 19 small "level
  was" (medium right), 24 "AAA study" (the possessive is light), 41 medium "never arises a bill" (small right), 42 small "leads" (medium
  "leaves"), 44 small "I see cars but" (medium "I see cars put": the name), 53 both "And / In illustration" (see Unsure), 62 "U.S.", 75
  medium "drove a loan" (small "alone").
- **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice` (except with
  `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move. (`hero` / `typed` may be edited;
  then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L045_car_true_cost`.) md5 of the frozen
  files: `tools/long_film/L045/voice_hash.txt` (check: `cd films/L045_car_true_cost && md5sum -c ../../tools/long_film/L045/voice_hash.txt`);
  a copy of the frozen script: `tools/long_film/L045/script_frozen.json` (voice fields) and `script_voiced.json` (as voiced, with heroes).
- `audio/voice_check.json` (small.en, all 92, the re-voiced lines merged) and `audio/voice_check_medium.json` (medium.en, all 92,
  re-checked lines merged) are complete; `audio/words.json` is written. **Commit** `audio/takes/*.wav`, `audio/narration.m4a`,
  `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and `fonts/` with the film (the owner's job).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I The price of entry (with the hook) | `chapters/ch01.py` | 1-23 | 0.40 | 97.79 | 97.4 s | 314 | row 1 (y 0), right | BUILT (stage 1) |
| 2 II The whole bill | `chapters/ch02.py` | 24-37 | 100.59 | 185.65 | 85.1 s | 256 | row 2 (y 3,000), left | BUILT (stage 2) |
| 3 III The cost with no bill | `chapters/ch03.py` | 38-47 | 188.45 | 231.16 | 42.7 s | 139 | row 3 (y 6,000), right | BUILT (stage 2) |
| 4 IV The loan | `chapters/ch04.py` | 48-61 | 233.97 | 296.14 | 62.2 s | 193 | row 4 (y 9,000), left | BUILT (stage 3) |
| 5 V The budget · used or new | `chapters/ch05.py` | 62-71 | 298.94 | 356.02 | 57.1 s | 168 | row 5 (y 12,000), right | BUILT (stage 3) |
| 6 VI What you can take | `chapters/ch06.py` | 72-89 | 358.82 | 439.69 | 80.9 s | 254 | row 6 (y 15,000), left | placeholder (stage 4) |
| Finale | `chapters/finale.py` | 90-92 | 442.69 | 451.37 | 8.7 s + 6.92 s tail (end 458.29) | 31 | U6, then the lift-off to the whole floor | placeholder (stage 4) |

Total 458.285 s (7:38.3), 1,355 spoken words, 92 lines; end screen 442.285-458.285. Word balance per stage: stage 1 (lines 1-23) 314
words / 97.4 s; stage 2 (24-47) 395 / 130.6 s; stage 3 (48-71) 361 / 122.1 s; stage 4 (72-92) 285 / 92.5 s + the sound, render and
pipeline work (the brief's guide: about 300 / 380 / 380 / 300). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`.

## What stages 2-4 must know

- **The voice is final** (see "The voice"). Timing: `ctx.L(i)` / `ctx.E(i)` / `ctx.W(i, word)` (words.json; a case-insensitive
  SUBSTRING of the SPOKEN text: check the word is not inside an earlier word of its line: "two" inside "twenty-two", "one" inside
  "twenty-one" / "thirty-one", "four" inside "fourteen" / "forty" / "twenty-four", "six" inside "sixty" / "twenty-six", "seven"
  inside "seventy" / "twenty-seven", "eight" inside "eighteen" / "eighty", "nine" inside "nineteen" / "ninety" (every year 2019 is
  "twenty nineteen"!), "ten" inside "often", "cost" inside "costs", "car" inside "cars", "price" inside "prices", "pay" inside
  "payment", "year" inside "years"; use `nth=` for a repeat; `python3 words45.py PROJECT A B` lists every word with its heard time).
  The turn lands on chapter n's J panel at L(first) - 0.45; the chapter's first key is due at L(first) + 0.35 .. 0.55 on station A
  (even chapters: x = 27,000, travelling LEFT).
- **Rows go DOWN** (y = (ch - 1) × 3,000). Even chapters travel LEFT (station A at x = 27,000; arrows out point left).
- **The caption band is the bottom of the frame**: nothing readable below y + 759 (the 74 % line at the hold zoom 0.9105); content
  x ± 1,830, y - 800 .. y + 759; keep camera centres within ± 30-40 of the station and the zoom at Z = 0.9105 (+ at most 0.010)
  in holds (move the light with `light=` instead); a closer framing is fine when every text in it is wholly inside the readable box
  or wholly outside the frame.
- **No station may arrive half-empty or show a blank card**: lay every station out on arrival (the tape measure, the labels, the
  rolls at $0, "$???" placeholders, pale tags) and light things on their words. **A label that carries a figure is never readable
  before its word** (`land(q_from=)`, `MaskLabel(lit_t=)`, `txt(t_in=word)`). A masking-tape strip appears WITH its words (no blank
  strip: `MaskLabel(t_in=lit_t - 0.15, lit_t=lit_t)`).
- **Units**: monthly figures = floor tape on the monthly tape measure (2.0 world px per dollar; `F.UNIT`, `F.SEG`); the car's price
  = slate tape on the price tape measure (2,000 px for $60,000). Yearly figures (II per year, IV interest totals, V budget) need
  their own axis, said on screen; never one chart mixing monthly and yearly.
- **Build stations from physical objects that move and change** (rolls of tape unrolling, tape peeled back, striped tape added, a tape
  measure pulled out, receipts dropped, tags lit, a car rolling in, a fuel can, a tire stack, a drip pan); cards only for labels and
  sources.
- **Callbacks set up in chapter I**: (a) **1B's three tags** (`ctx.loops` = (x, y, letter)): answer **A in III**, **B in IV**, **C in
  V**, each with a `TickMark` (and stage 4 may tick all three in the whole-world view). (b) **1A's tapes** (`ctx.hook` is NOT set in
  stage 1: the numbers are X0 = x - 1,400, PPU = 2.0, YP = y - 380, YC = y - 40, YB = y + 290, TH = 160 at 1A = (0, 0)): II re-lays
  the $1,072 tape in the six colours in the SAME order (`F.PART_ORDER`, depreciation last from `F.DEP_FROM` = $703.46); III fills
  the dashed block charcoal; the finale brings both tapes back BIG. (c) **1C-1D's price tapes**: V's used-vs-new can reuse the
  price tape measure; (d) **1F's generic car** (`items.CarTop`) can roll again (IV: "sell or trade it early"; V: the 3-year-old car).
- **CARE per chapter**: II (AAA's parts with their definitions; `F.AAA_ASSUME` with every $12,863 / $1,072; fuel "priced at $4.15",
  EIA $3.82 dated NOV 2026; the category range; EV / gas / hybrid only WITHIN medium sedans, "not comparable with the overall
  average"; no shaming of pickups or EVs); III (the spread of measures; "paid when it is sold, traded or written off"; iSeeCars
  without model names; the Short's $14,311 only as "the Short's figure"); IV (ILLUSTRATION on the grid; the formula once; Experian
  dated Q3 2026; value vs balance labelled; no lender types); V (BLS explained before compared; used vs new ILLUSTRATION with every
  assumption on a receipt); VI (AAA's sentence on a RECREATION card; Census dated; set-aside stamp + 0% line; 20/4/10 attributed,
  mean not median; questions not rules; `F.EDUCATION` in the world for the end screen).
- **Sizes** that read (world px at the hold zoom 0.9105; 1 world px ≈ 0.455 px at 1080p): stencil headings 120; hero figures (fig)
  150-170; marker labels 66-76; notes (condb) 66 (64 is the 20 px floor; checks45 flags under); receipts (mono) 68-70 (68 floor;
  ~40.8 px a character at 70: w 590 holds 12-13 characters, w 940 holds 21); tag questions (condx) 104. `Receipt` and `WorkTag`
  shrink a row to fit their width (watch SMALL).
- **Photos**: none placed in stage 1 (see photos.json). Any photo: only from the research's PHOTOS leads (CC BY / CC BY-SA with the
  same licence noted / CC0 / PD), LOOK at it (no brand, badge, dealer, readable plate, identifiable private person, old price),
  place it with `engine.Print(key, x, y, w, rot, t_in, pin=False, sfx=False)` with a credit line (66+), add it to photos.json and
  credits.md, copy the pair to the repo's `assets/photos/`, then `prep_assets.py --project films/L045_car_true_cost`.
- **Sound** (stage 4): items cue their own sounds (`Tape` "tape" (with a dur), `TapeMeasure` "slide", `Stencil` / `NumeralLit`
  "spray", `Receipt` / `WorkTag` "paper", `PayoffBoard` / `Rule(sfx=True)` / `Bracket` / `TickMark` "marker", `CarTop` "roll",
  `Flash` "stamp", `Ping` "pop", `RecCard` "pencil"): synthesise them for THE GARAGE FLOOR AT FOUR (vinyl tape peeling off a roll, a
  steel tape measure sliding out and snapping back, a spray can's hiss, thermal paper, a marker squeak, tyres rolling on concrete, a
  far lawnmower or birds outside the open door once, a garage's room tone); no cash register, no engine revs, no horn, no ticker beeps.
- **The end screen**: `meta.json` `end_screen` {start = L(90) - 0.4, end = the film's last second (16 s)}; the placeholder finale parks
  the whole floor 6-54 % across from L(90) - 0.45 (the right 40 % is the floor's edge and beyond). Keep any frame-fixed overlay
  (`ctx.disclaimer`, off from `ctx.t_final`) and every closing text left of about 54 % then; the finale's key figures at about **56 px
  cap height** at 1080p ($773, $1,072, DEPRECIATION).

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the chapter
is a placeholder (the camera visits its six stations over a TO BUILD line), so the film always builds. Copy the shape of
`chapters/ch01.py` (one block per station, A ... F, each ending with its camera keys (`hold()`)). `ctx.Land(...)` RETURNS a Num;
wrap it in `add(...)` (ch01's local `land()` does both, with `q_from=` for the "?").

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) - 0.3, E(last) + 0.4]`. Items may appear up to 0.8 s before
   `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there.** First key at `L(first) + 0.35 ..
   0.55`, last key at `E(last) - 0.15`. Chapter 6 ends on its last station at `E(89) - 0.15`; the finale owns everything after.
2. **Own stations only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1830`, `y - 800 .. y + 759`.
   Do not draw on the J / U panels. End the chapter with an orange `Arrow` out of station F in `ctx.along(n)` and a
   `Veil(ctx.board, ..., strength=0.30)`.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived arithmetic is
   fine when facts.py asserts it: add the assert in a NEW block at the END of facts.py, above the "later stages" line, with
   insert_block45_sN.py; scan for names already bound first). **A fact lands at once**; never a rolling number.
4. **Honesty labels and CARE rules** above. Recreations go in `photos.json` `recreations` (R1 ...).
5. **Show a phrase one way** (`rule445.py PROJECT first last`; `make_beats.py`).
6. **One accent: SAFETY ORANGE** (`ACC` marks and fills, `ACC_DK` type on concrete or paper). `INK` type, `MUTE` notes, `GHOST`
   unlit; the six part colours (`items.PART_RGB`) are tape materials with meanings fixed for the film.
7. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New reusable
   items go at the END of `items.py` (add a line to its docstring); chapter I must draw exactly as before.

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`) |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once (font fig by default; returns the Num: add it) |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.ulabel(ch)` its U panel, `ctx.jlabel(ch)` its J panel, `ctx.along(ch)` the direction, `ctx.row_y(ch)`, `ctx.wood_y(ch)` (the trench drain) |
| `ctx.frame(t, x, y, w=3660, h=1580, zoom=None, rot=0, strength=0.18, radius=None, light=None)` | camera + light key framing a block (its centre 42 % down); returns the zoom; ch01 holds at zoom 0.9105 |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down (pass `at=0.42, ax=0.5` to match `frame`) |
| `ctx.head(text, x, y, t, size=120)`, `ctx.note(text, x, y, t, size=66)` | a stencil heading (`Stencil`, left-aligned); a small note (condb) |
| `ctx.loops` | 1B's three WorkTags as (x, y, letter) for A, B, C |
| `ctx.F`, `ctx.INK`, `ctx.MUTE`, `ctx.ACC`, `ctx.ACC_DK`, `ctx.ACC_LT`, `ctx.ON_ACC`, `ctx.GHOST`, `ctx.PART_RGB` | facts and colours (more in items.py: CONC, KRAFT, MASK, PAPER, BLADE, PAY_TAPE, STEEL, RUBBER ...) |
| `ctx.board`, `ctx.band`, `ctx.disclaimer`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.GarageBoard`; `Veil(ctx.board, x0, y0, x1, y1, t, strength=)`), the caption mask, the frame-fixed honesty line, the payoffs (`PayoffBoard`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(89) + 0.1`) |

Items (items.py docstring): `GarageBoard`, `SunLight`, `concrete_tex`, `kraft_tex`, `draw_tires`, `draw_drip_pan`, `draw_fuel_can`,
`draw_jack`, `draw_broom`, `draw_box`, `draw_cord`, `draw_creeper`, `draw_stain`, `TapeMeasure` (`x_at(v)`, `ext=[(t, v)]`, `tail`),
`Tape` (`x_at(v)`, `value(t)`, `bar_rect(t)`; parts with `style` solid / ghost (+ `t_solid`) / hatch and `t_lift` (peel away);
`seg`; `roll`), `MaskLabel` (`lit_t`), `Receipt`, `Stencil`, `WorkTag`, `CarTop` (`path=[(t, x, y, angle)]`), `PayoffBoard`,
`NumeralLit`, `Inlay`, `LitTxt`, `RecCard` (`need_h`, `.quote`), `Rule`, `Arrow`, `Bracket`, `Ring`, `Ping`, `TickMark`,
`wrap_words`, `BoardBand`, `Veil`, `Flash`, `type_fade`, `Disclaimer`; stage 2: `FuelCan`, `TireStack`, `PlateTag`, `Spike`, `GlowBox`, `SmallTag`, `Marker`, `PeelTape`; stage 3:
`TileGrid`, `SteelRule`, `StackTape` (`part_x`), `FormulaStrip`, `DashBlock`.

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L045_car_true_cost/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L045_car_true_cost/probe_ch.py 2 --extra 120.5,130    # add in-between moments
python3 films/L045_car_true_cost/probe_ch.py 0 --times 103,104.5 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L045_car_true_cost/probe_ch.py 7                      # the finale (lines 90-92 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L045_car_true_cost --t0 T0 --t1 T1 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
T=/tmp/claude-0/s/304593061043/scratchpad/L045/tools
python3 $T/checks45.py films/L045_car_true_cost T0 T1 0.25      # layout checks (EDGE / LOW / SMALL / OVER)
python3 $T/clear45.py films/L045_car_true_cost T0 T1 0.25       # clearance (NEAR / BAR / LINE at 24 px)
python3 $T/rule445.py films/L045_car_true_cost FIRST LAST       # rule 5
python3 $T/strips.py films/L045_car_true_cost OUT.jpg t0:t1:6 ...
python3 $T/frames.py out/draft_ch02.mp4 OUT.jpg t1,t2,... 5 "labels|..."
python3 $T/still45.py films/L045_car_true_cost OUT.jpg t [x0,y0,x1,y1];  python3 $T/hdsheet45.py films/L045_car_true_cost OUT.jpg t1,t2,... [cols]
```
A probe sheet takes about 20-40 s; checks45 / clear45 over a 130 s chapter about a minute (no rendering). render.py leaves
`out/chunks/`: delete it; keep 8 GB free (the disk had about 12 GB free on 2 Jan 2027). `L045_PROJECT=<dir>` makes probe_ch.py probe a
scratch copy (`make_est45.py` builds one with symlinks and an estimated timing).

## Known quirks and traps

- Fonts: `fig` Staatliches (caps 0.696; ≈ × ÷ ¢; NO →), `head` / `display` Stick No Bills ExtraBold (caps 0.700; NO →), `cond` /
  `condb` / `condx` / `label` / `labelm` Hanken Grotesk Medium / SemiBold / ExtraBold (caps 0.697: **64 is the 20 px floor**; has →
  ≈ ÷ ×), `mono` / `monob` Sometype Mono (caps 0.650: **68 floor**), `hand` Mansalva (caps 0.702; WIDE), `serif` / `serifb` Old
  Standard TT (caps 0.712). The name tables of the instanced files still say "Regular" / "ExtraLight": cosmetic (the outlines are the
  chosen weights).
- The look is LIGHT (dark ink on light concrete, orange marks): `Txt` shadows are off (kit style "studio", overridden in scene.py);
  `Veil` redraws the floor; `film.fade_out = 0`. The spotlight dims with a warm grey (LOOK dim (96, 90, 84)); keep focus `strength`
  about 0.10-0.18.
- `kit.Txt` defaults to CENTRE alignment: ch01's `txt()` defaults to left; `MaskLabel` / `Stencil` take `align=`.
- `Tape(x0, y, h, ppu, parts, t_in, unroll=[(t, v)], seg=100)`: the roll shows only while a key segment rises (fades in 0.3 s
  before, lifts away 0.6 s after); eased between keys (a long first segment = a slow start, fast middle, slow landing). `t_lift` on
  a part peels it from the right (a dashed empty block stays). `clear45.py` counts its unrolled length as a bar.
- `TapeMeasure`: the case is LEFT of $0 (x0 - 450 .. x0 - 70, 380 tall): keep row labels and headings clear of it; the blade runs
  `tail` = 190 px past the last value (so the last tick's label lies on the blade).
- `Receipt(x, y, w, t_in, lines=[(text, size, rgb, t)])`: (x, y) = top-left; height = 72 + n × size × 1.28 + 30 at pad 36.
- `checks45` counts a `Txt` as visible from its `t_in`; items with `texts_for_check` from `t_in + 0.6`.
- `GarageBoard` caches a far view below zoom 0.09. The trench drains, floor drains and hoses are drawn by the board (`_drain`, `_turn`).
- A render worker re-loads scene.py, the chapters, items.py and facts.py for every chunk: never leave a half-written file in the
  film folder while a render runs; never change the timing while a render runs.
- make_beats' chronology lint reads ANY 4-digit 1000-2099 number in `text` as a year. Its rule-5 check is a SUBSTRING test of typed
  phrases (3+ words, split at "+ · , ;") against the caption text, digits included ("$35 A DAY" collided with "about $35 a day":
  type "$35 / DAY").
- `nohup setsid CMD &` prints "Done" at once (setsid forks): check with `pgrep -fa`.
- `tools/film_build.sh ... voice` without `KEEP_TAKES=1` would re-voice everything (the voice would change): never run it.
- Chatterbox voiced the 92 lines in about 70 min with 4 threads while probes ran (10:19-11:30 UTC); Wikimedia / Openverse were not
  tried (the film is drawn).

## Helper scripts

Scratch: `/tmp/claude-0/s/304593061043/scratchpad/L045/tools/`; durable copy with a README: `tools/long_film/L045/` (copy it back to
the scratchpad if the scratchpad is gone: `*.py` / `*.sh` -> `scratchpad/L045/tools`, `facts/` -> `scratchpad/L045/facts`,
`names.txt` / `names_test.log` / `script_voiced.json` / `script_frozen.json` / `voice_hash.txt` -> `scratchpad/L045/`). Stage 1 wrote:
`make_script45.py` (text / spoken / gap: do NOT re-run), `heroes45.py` (hero / typed / fact_notes; asserts the voice fields against
`script_voiced.json`), `assemble_facts45.py` (built facts.py: do NOT re-run once a later block exists), `make_meta45.py` (meta.json +
the description measured as upload.py builds it), `set_tail45.py`, `chtable45.py`, `make_est45.py`, `name_test45.py` (+ `names.txt`,
`names_test.log`), `chatterbox45.py`, `splice45.py` (re-voice ONE line; ALWAYS pass `REQUIRE=<word>`; re-split between two splices in
one take), `medium_check45.py`, `freeze45.sh` (voice_hash.txt + the frozen script copies), `checks45.py` + `checks_lib.py` (L045 cap
heights), `clear45.py` (Tape, TapeMeasure, CarTop counted as bars), `rule445.py`, `words45.py`, `tw45.py`, `still45.py`, `hdsheet45.py`,
`strips.py`, `frames.py`; `insert_block45_s2.py` (READY for stage 2: `STAGE1_MD5` = 50d86aaf75aa1d96bfeb4790f894951e; write
`facts/stage2_block.py`, markers `# >>> STAGE-2 BLOCK BEGIN` / `# <<< STAGE-2 BLOCK END`). L044's pixdump / pixcmp (the chapter I
pixel-identical check), ucheck, camdump and the stage-4 sound helpers are in `tools/long_film/L044/` (adapt "44" -> "45").
Stage 2 wrote (scratchpad and `tools/long_film/L045/`, listed in its README): `facts/stage2_block.py` (the STAGE-2 BLOCK's source),
`heroes45_s2.py` (hero / typed 24-47), `pixdump45.py` / `pixcmp45.py` (the chapter I pixel check against a stage-1 copy:
scratchpad/L045/pix_base + scratchpad/L045/_kit -> films/_kit), `insert_block45_s3.py` (READY for stage 3: `STAGE2_MD5` =
9cd9bc5cca33e28ab22c9ffac96d329a).
Stage 3 wrote (scratchpad and `tools/long_film/L045/`, listed in its README): `facts/stage3_block.py` (the STAGE-3 BLOCK's source),
`heroes45_s3.py` (hero / typed 48-71), `landings45_s3.py` (before / after times of every IV-V landing for frames.py),
`insert_block45_s4.py` (READY for stage 4: `STAGE3_MD5` = 5df1a2b7327bcb21f7be824b7c1f3809); it changed `clear45.py` (TileGrid,
SteelRule, StackTape and DashBlock count as bars). Its chapter I-III pixel check dumped frames of the film before any change and
after (`pixdump45.py` / `pixcmp45.py`; scratchpad/L045/s3/pix_before, pix_after).

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the voice (built,
      checked with small.en and medium.en, lines 37 and 79 re-voiced, FROZEN), meta.json, photos.json (no photo) + credits.md (draft),
      LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py), chapter I built, probed, checked (checks45, clear45, rule445,
      make_beats), stripped, 720p draft with its frames sheet; helper scripts in `tools/long_film/L045/`.
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and
      `fonts/` with the film (the owner's job: this stage does not commit or push).
- [ ] `pipeline/briefs/looks_used.txt`: add THE GARAGE FLOOR AT FOUR (L045) (pipeline is read-only for film stages: the owner's job).
- [x] Stage 2: chapters II-III (`ch02.py`, `ch03.py`; lines 24-47); answer A (3A); STAGE-2 BLOCK; heroes 24-47; chapter I
      pixel-identical; checks45 / clear45 0 findings (97-235 s), rule445 clean (1-47); drafts and contact sheets.
- [x] Stage 3: chapters IV-V (`ch04.py`, `ch05.py`; lines 48-71); answers B (4D) and C (5E); STAGE-3 BLOCK; heroes 48-71; chapters
      I-III pixel-identical; checks45 / clear45 0 findings (231-359), rule445 clean (1-71); drafts and contact sheets.
- [ ] Stage 4: chapter VI (`ch06.py`; lines 72-89), the finale (`finale.py`; lines 90-92), continuity, sound and score, the full render
      and captions, the thumbnail, the pipeline files, credits.md final.
- [ ] The owner: before upload re-check Kelley Blue Book's average transaction price (December 2026 data about 12 Jan 2027, January
      2027 data about 10-12 Feb 2027) and Cox's used listing price: the voice says "In November 2026 ... about $51,000" and "about
      $27,000" and the screen "AS FIRST PUBLISHED", so nothing becomes wrong, only older; Experian Q4 2026 comes after airing. After this
      film is public, set Shorts 111, 102 and 152's "Related video" to it (Studio only).
