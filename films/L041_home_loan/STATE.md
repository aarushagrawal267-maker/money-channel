# L041_home_loan: build state (read this first, then LAYOUT.md)

STATE: STAGE 1 DONE (31 Dec 2026 UTC). Stage 1 built the facts (MODEL BLOCK verbatim + FILM BLOCK, every assert passes), the
script (lint 0 warnings), the voice (Chatterbox; built, checked with small.en and medium.en, lines 59, 84, 85, 94 re-voiced, FROZEN), meta.json,
the photos (P01 the RBI building, CC BY 4.0; P02 housing under construction, CC0 1.0; neither placed yet), the look and
LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py) and chapter I (with the hook) to the full standard, with self-review
(probe sheets, strips, a 720p draft, checks). Chapters II-VI and the finale are placeholders (the film builds and probes end
to end). Nothing is uploaded, scheduled, committed or pushed.

Long cinematic film, 1920x1080, **7:38.0 (457.973 s)**, 94 lines, **1,357 spoken words** (spelled-out acronyms
such as "E M I" counted as one word; 1,415 by `split()` of `spoken`), 6 takes (= the 6 chapters; lines 93-94, the
finale, are inside take 6). **"Home Loan EMI Explained: Why ₹50 Lakh Costs ₹1.04 Crore"** (55 characters; the research's
TITLE_IDEA: the searched phrase "Home Loan EMI Explained" first, the curiosity gap the hook asks on screen at frame 0 (WHY DOES
₹50 LAKH / COST ₹1.04 CRORE?) and chapter I pays; true for the labelled example (240 × ₹43,391 = ₹1.0414 crore, MORE than ₹1
crore: never "nearly"); `title_alternates` in meta.json keep the research's three). Airs **Mon 8 Feb 2027, 23:30 IST** (=
2027-02-08T18:00:00Z). A NEW topic, pillar **financing_traps**, currency INR (lakh / crore), India first. Facts ONLY from the
verified research of 31 Dec 2026 (`pipeline/specs/L041_home_loan_research.py`, `..._sources.md`): no new research. Related
films: 117_mortgage_prepay (the US Short; the door into this film: never its "13 payments a year" device or a $ figure),
110_no_cost_emi and 102_car_loan_cost (their figures and the GST point are not used), L026_rent_vs_buy (owning vs renting is NOT this film's question: the voice has no line on it; VI may add one small screen
note linking L026 if wanted),
L039_rupee_vs_dollar (its 2026 repo steps are this film's own data, re-verified in the research). Built in 4 stages: stage 1
(this) facts, script, voice, metadata, photos, layout, scaffold and chapter I; stage 2 chapters II-III; stage 3 IV-V; stage 4
VI, the finale, continuity, sound, the full render, thumbnail and pipeline files.

## CARE RULES (every stage, every frame; from the research file's CARE / LEFT_OUT sections and the brief)

- **NO ADVICE FOR ANY PERSON.** The film explains; it never tells anyone what to do. Never as instructions: "prepay", "choose
  fixed / floating", "pick a shorter tenure", "pick this regime", "switch banks". Habits and questions instead (VI: read the
  KFS; know the benchmark, spread and reset dates; ask in writing whether the EMI or the tenure moved and what each costs;
  check the quarterly statement's EMIs left; ask how a prepayment will be applied). On screen through the money sections:
  `F.EDUCATION` ("FOR EDUCATION ONLY · NOT FINANCIAL ADVICE") is FIXED IN THE FRAME (top right, 23 px caps, `ctx.disclaimer`,
  scene.py) from L(3) to the finale's start (`ctx.t_final`), so every money section carries it; keep station content out of the
  top 7 % (it always is); it is OFF for the end screen (stage 4 puts closing rows in the world, left of 54 %).
- **NO LENDER RECOMMENDED.** SBI only as the source of dated published rates ("SBI · 15 DEC 2026": EBLR 8.65%, Home Loan (TL)
  card 8.00%-9.30%; its EBLR history); never "cheapest", never a logo, branch photo or bank colours, no bank comparison table.
  `F.NO_LENDER` ("NO LENDER IS RECOMMENDED") goes with `F.EDUCATION` in VI and the finale.
- **ILLUSTRATION and COMPUTED labels on every loan figure**, with the assumptions: `F.ASSUME` ("₹50 LAKH · 20 YEARS · 8.5%
  FLOATING · RATE UNCHANGED UNLESS STATED · PRINCIPAL AND INTEREST ONLY"; `F.ASSUME_A` / `F.ASSUME_B` when space is short).
  The 2022-23 tenure-creep case says `F.ASSUME_SHOCK` ("ILLUSTRATION · ARITHMETIC ONLY · LENDERS CAP TENURE BY POLICY").
  Never imply the numbers are anyone's real loan. 8.5% is "a round rate inside SBI's card range" (`F.RATE_NOTE`).
- **THE DATE RULE (strict): every "today" figure carries its date and source ON SCREEN**: repo 6.00% `F.SRC_REPO` ("AS OF DEC
  2026 · RBI · 4 DEC 2026"); SBI's EBLR 8.65% and card range 8.00%-9.30% `F.SRC_SBI` ("SBI · 15 DEC 2026"); bank housing credit
  ₹34.92 lakh crore `F.SRC_CREDIT` ("30 SEP 2026 · RBI BULLETIN"); tax `F.SRC_TAX` ("INCOME-TAX ACT, 2025 · IN FORCE 1 APR 2026 ·
  TAX YEAR 2026-27"). TIME_SENSITIVE: the RBI's next decision is Fri 5 Feb 2027 (three days before airing) and the Union Budget
  (customarily 1 Feb) could propose tax changes, so **the voice never says "today / now / currently / this year" about a rate
  or a tax rule** (checked: it says "as of December 2026" (line 77) and "for the tax year 2026-27" (line 82)). The voice is
  frozen. The 2025-2026 path itself does not change.
- **RULES WITH THEIR DATES AND THEIR LIMITS.** EBLR: COMMERCIAL BANKS, NEW floating-rate retail loans from 1 OCT 2019, reset AT
  LEAST ONCE IN THREE MONTHS (older MCLR / base-rate loans continue; HFCs / NBFCs use their own benchmarks; the reset and
  pre-payment rules DO cover them). Reset rules: announced 10 AUG 2023, circular 18 AUG 2023, all loans by 31 DEC 2023; the
  fixed-rate switch is at the LENDER'S OPTION since 1 OCT 2025 ("where the lender offers it"). Pre-payment: no charges on
  FLOATING-rate loans to INDIVIDUALS for non-business purposes: banks since 5 JUN 2012 (home loans) / 7 MAY 2014 (all such term
  loans), clarified 2 AUG 2019; the 2 JUL 2025 Directions cover loans sanctioned or renewed from 1 JAN 2026 at banks, co-op
  banks, NBFCs incl. HFCs (any source of money, no lock-in); fixed-rate loans: the lender's policy. Never "free" without
  "floating-rate". The RBI does NOT cap tenure ("We will not define it", 10 Aug 2023): what is banned is negative amortisation.
  LTV (RBI Credit Facilities Directions, updated 1 Oct 2026): up to ₹30 lakh 90%; above ₹30 lakh to ₹75 lakh 80%; above ₹75
  lakh 75%; stamp duty and registration not counted in the home's cost.
- **QUOTES EXACT, attributed and dated** ("THE RBI · 10 AUG 2023"); RBI officials are never named (the press-conference
  speakers are "the RBI"). A drawn document (RECREATION, `RecCard`) quotes only words in the research file; no RBI emblem, no
  letterhead. "Beyond retirement age" is press paraphrase (SECOND): never quoted; the RBI said "the age factor".
- **TAX as dated facts**, the sections named as the law now does: SECTION 22 (FORMERLY 24(b)): up to ₹2,00,000 a year of interest
  on a self-occupied home (₹30,000 if the conditions are not met); SECTION 123 WITH SCHEDULE XV (FORMERLY 80C): principal inside a
  shared ₹1,50,000; SECTION 202, THE DEFAULT REGIME (FORMERLY 115BAC; default since FY 2023-24): neither, for a self-occupied home.
  The example's year-1 interest (₹4.21 lakh) is about 2.1× the cap: the only tax figure for the example. No rupee tax savings, no
  regime comparison, no "which is better".
- **NO FEAR-MONGERING, NO HYPE.** Floating rates also fall (2025: −1.25 points; line 50: −50 bp = ₹1,569 less or 20 months
  sooner). No sirens, no red alarms (red-oxide is a terrazzo chip colour that means interest, nothing else), no "banks are cheating
  you": the RBI's own words are enough. The trap is not knowing which way the bank absorbs a change.
- **NO POLITICS.** No minister, governor, MPC member or party; no credit or blame for rates, inflation or housing; the Budget
  speaker is not named. "The RBI", "the government", with dates.
- **PEOPLE / PHOTOS:** no identifiable private person as the subject; no bank or developer logo as artwork; no US houses, no
  house keys on dollar notes; drawn objects are generic.

## Honesty rules (screen)

- **Facts land at once**: `ctx.Land(...)` / ch01's `land()` (no roll; `q_from=` shows "?" for each digit until the word), a lit
  `Slip` (subs hidden until `lit_t`), an `Inlay(lit_t=...)` (hidden until its word; `ghost=True` only for labels WITHOUT
  figures), a `LitTxt` for lines without figures. Bars and columns may move (`InlayBar` keys) but their figure is a separate
  Land: no typed number ever passes through a wrong value. A label that carries a figure is never readable before its word
  (frame 0's ₹50 LAKH and ₹1.04 CRORE are the one exception: they ARE the hook). A tied file's question slip is clipped on at
  its word (no blank slip before).
- **Rule 5 (show a phrase one way)**: never type 3+ consecutive words the narrator says in that line (`rule441.py`; and
  `make_beats.py` for typed phrases of 3+ words that appear in the caption text). Stage 1 re-worded: 1D's note (THE BALANCE
  DIPS ... -> INTEREST FOLLOWS THE BALANCE, MONTH BY MONTH); planned around: "the whole loan" (1B: ₹50 LAKH LINE), "half the loan"
  (1F: 50% REPAID), "more than the loan" (1A: ₹54.1 LAKH > ₹50 LAKH), "a 20-year loan" (file B: 20 YEARS INTO 50?). Watch in
  later lines: "reset at least once in three months" (RECREATION only), "unreasonable elongation of tenor" (RECREATION only),
  "without proper consent and communication", "at the lender's option", "key facts statement", "a self-occupied home", "the
  default regime", "the total interest", "the same end date".
- **Chronology lint** (make_beats reads any 4-digit 1000-2099 number in `text` as a year; take 1 is exempt): after take 1, years in
  `text` only move forward: take 3 2019, 2022, 2023; take 4 2023, 2025; take 5 none (the voice says "for years" and "newer
  Directions": the dates 2012, 2014, 2019, 2025, 2026 are ON SCREEN only); take 6 2025, 2026. The voice is frozen anyway.
- Honesty labels in facts.py: `F.ILLUSTRATION`, `F.COMPUTED`, `F.EDUCATION`, `F.NO_LENDER`, `F.RECREATION`, `F.ASSUME*`,
  `F.ASSUME_SHOCK`, `F.NO_FEES`, `F.SCALE_NOTE`, `F.RATE_NOTE`. Recreations go in photos.json `recreations` (none in chapter I:
  R3 ... planned in LAYOUT.md).

## The look (details in LAYOUT.md)

**THE STAIRWELL AT NIGHT.** A housing society's stairwell seen from straight above at night: six long landings of dark charcoal
terrazzo with brass divider strips (one per chapter = one floor; rows go DOWN; odd rows run right, even rows left); the
whitewashed wall with the flats' doorways (black granite thresholds, coir mats, blue chappals, a rangoli) along each landing's
top; a black iron railing with a teak handrail and the dark stairwell below it (under the burned captions); a flight of twelve
brass-nosed terrazzo treads down to the next landing at each row's end (the turn walks down it); a steel bucket, a tulsi pot, a
newspaper and a shoe rack between the stations; a black granite floor plate with brass letters (J: the chapter; the numeral
lights green) and the society's green notice board (U: the payoff chalked) at each row's end; a warm bulb's pool of light over
each station. **THE UNIT: ONE TREAD = ONE EMI** (₹43,391); 12 treads = a flight = a year; 240 treads = 20 flights = the loan.
Each tread's inlay is two-tone and true to scale: **red-oxide = interest, white = the loan repaid**. Compared rupee amounts on
ONE scale (chapter I: 1 lakh = 11 world px). **ONE accent: SOCIETY GREEN** (122, 228, 180). Type: Poppins (fig / head), Sarala
(cond / condb / label), Tiro Devanagari Hindi (serif, RECREATION cards): Latin + Devanagari families. New for the channel
(checked against `films/*/STATE.md` and `pipeline/briefs/looks_used.txt`).

## Done (stage 1, 31 Dec 2026)

- `facts.py`: a header (layout, CARE short form), the research file's docstring VERBATIM (every source tag), then **lines
  253-843 of the research file copied VERBATIM between the ==== markers: THE MODEL BLOCK** (EBLR_RULE, RESET_RULE, PREPAY_RULE,
  LTV_CAPS, RBI_QUOTES, REPO, SBI_EBLR, SBI_CARD, REPO_TO_SBI, BANK_HOUSING / NHB scale, TAX, the worked example `emi()`,
  `months_to_repay()`, `schedule()`, BASE, YEARLY, GRID, STEPS, RISE, SHOCK_*, PP_*, every derived value, TRUE_SCALE, every assert,
  TITLE_IDEA / TITLE_ALTERNATES, TIME_SENSITIVE, LEFT_OUT, CARE, STORY, PHOTOS; checked equal line by line by
  `assemble_facts41.py`). Below it the stage-1 **FILM BLOCK** (all asserted): formatters `grp()` (Indian grouping: 50,00,000),
  `rs()`, `lakh()`, `crore()`, `dmy()`; `_DOC`; the honesty labels (`ILLUSTRATION`, `COMPUTED`, `EDUCATION`, `NO_LENDER`,
  `RECREATION`, `ASSUME`, `ASSUME_A`, `ASSUME_B`, `ASSUME_SHOCK`, `NO_FEES`, `SCALE_NOTE`, `RATE_NOTE`); the dated labels (`SRC_REPO`,
  `SRC_SBI`, `SRC_CREDIT`, `SRC_TAX`, `SRC_MPC`, `SRC_SBI_HIST`); THE UNIT (`TREADS` 240, `FLIGHT` 12, `UNIT_TREAD`,
  `UNIT_TREAD_SUB`, `UNIT_COLOURS`, `SHARES` = each EMI's interest share); every on-screen string of chapter I (`HOOK_Q`, `A_*`,
  `B_*`, `LOOPS`, `C_*`, `D_*`, `E_*`, `F_*`, `ANSWER_A`); the voice's figures for II-VI and the finale asserted now (`S2_*`, `S3_*`,
  `STEPS` roundings "about ₹800 / a year", "about ₹1,600 / over two years", "₹1,569 / 20 months", `S4`, `S5`, `S6`, four cuts in
  2025, two rises in 2026, 9 months from May 2022 to Feb 2023); `CHAPTERS` (the J plates) and `PAYOFF` (the U boards: drafts; a
  later stage may override one with `PAYOFF_OVERRIDE` in its own block); `LEGEND`. `python3 films/L041_home_loan/facts.py` re-runs
  every assert. **md5 of facts.py after stage 1: 2fb8a8973b032eacdceade6b2658128d** (stage 2's protected base). Later stages add
  their blocks at the END of facts.py, above the "later stages" line, and never re-run the assembler.
- `script.json`: 94 lines in 6 takes, `text` / `spoken` / `hero` / `typed` / `gap_after`, and 12 `fact_notes` (no new research,
  the example's arithmetic, a note per chapter, the DATE RULE, CARE, chronology, the pronunciation test). Lint: **0 warnings**;
  `beats.md` timed. Written by `make_script41.py` (text / spoken / gap; do NOT re-run), hero / typed and fact_notes by
  `heroes41.py` (lines 1-26 = what chapter I builds; 27-94 = stage 1's PLAN marked "PLAN": refine them with your own
  heroes41_sN.py, asserting against `script_voiced.json`).
  **Story** (time only moves forward after take 1; each chapter ends on a hand-off): HOOK (1-11: ₹50 lakh borrowed, ₹1.04 crore
  paid back; one illustration, 20 years at 8.5%, rate never changing; 240 instalments of ₹43,391; where does the other ₹54 lakh
  go? into interest, more than the loan; ten years in ₹52 lakh paid and ₹35 lakh still owed; **OPEN LOOP A** "Why do ten years of
  payments clear less than a third of the loan?" (-> I), **B** "When rates rose in 2022, how could a 20-year loan stretch towards
  50 years?" (-> IV), **C** "And when rates rise, which one choice can cost more than three times as much?" (-> VI)) · I HOW AN
  EMI IS BUILT (12-26: interest first on what is still owed; 8.5% / 12 a month; the rest pays down the loan; month one ₹35,417 +
  ₹7,974, about 82% interest; the balance dips; year one ₹4.21 lakh vs about ₹1 lakh; each of the first 12 over 80%; EMI 143 in
  year 12; EMI 166 in year 14; so less than a third in ten years (A answered); "So why not take 30 years, and a smaller EMI?") ·
  II THE TENURE TRADE (27-38: 20 / 25 / 30 years, EMIs and interest, ₹4,945 a month less vs ₹34.3 lakh more; 8% / 9%; even at 8%
  just over ₹1 crore; the RBI's 80% cap for ₹30-75 lakh loans: a ₹62.5 lakh home, ₹12.5 lakh own money + stamp duty; "who moves
  it?") · III WHO MOVES YOUR RATE (39-51: the repo; the 1 Oct 2019 external-benchmark rule; the repo as a benchmark; the spread;
  reset at least once in three months; May 2022 - Feb 2023 4% -> 6.5%, 2.5 points in nine months; SBI's EBLR the same 2.5; one step:
  +25 bp ≈ ₹800 or ≈ a year; +50 bp ≈ ₹1,600 or over two years; −50 bp ₹1,569 less or 20 months sooner; "who decides which?") ·
  IV THE TENURE-CREEP TRAP (52-65: the 2022-23 illustration 6.75% -> 9.25%: ₹37,598 of the next EMI is interest; 599 months, about
  50 years; ₹1.78 crore vs ₹41.2 lakh; above 9.35% never ends; arithmetic only, lenders cap tenures; the RBI, Aug 2023, its words;
  the 2023 rules; the fixed-rate switch only where the lender offers it since Oct 2025; "can the race run the other way?") · V
  PAYING EARLY (66-75: no charge for floating-rate home loans, then all floating-rate loans to individuals (non-business), the newer
  Directions (no year said); ₹5 lakh after EMI 60: 36 instalments early, ≈ ₹10.7 lakh less; or EMI −₹4,924, ≈ ₹3.9 lakh; a trade-off;
  "another choice comes every time the rate moves") · VI ONE RISE, TWO PRICES · TAX · HABITS (76-92: 2025's four cuts −1.25;
  2026's two rises to 6% as of Dec 2026; +75 bp from EMI 13: keep the EMI +39 instalments, +₹16.6 lakh; raise it ₹2,321, +₹5.3
  lakh: more than three times (C answered); tax for 2026-27: section 22 (24(b)) ₹2 lakh, year-1 interest twice the cap, section 123
  (80C) ₹1.5 lakh, the default section 202 neither; bank home loans ₹34.92 lakh crore, about 15% of bank credit; five habits, not
  advice) · FINALE (93-94: "₹50 lakh borrowed. ₹1.04 crore paid back." / "Between the two: the rate, the tenure, and every rupee
  paid early.").
  Cut from the researcher's STORY (not voiced): NHB figures (banks + HFCs ₹37.18 lakh crore, 11.2% of GDP, 1.6 crore accounts, the
  average balance); the KFS's three-day validity; the 2025 spread proviso; the T-bill benchmarks (screen only, III may show them);
  rent vs buy (L026: no line); the half-repaid year-14 detail is in (line 24).
- **Voice: Chatterbox** (see "The voice": built, checked, FROZEN).
- `meta.json`: title (55 characters), `title_alternates` (the research's three), description **2,182 bytes before photo credits
  and chapters** (summary with search phrases; notes: the ILLUSTRATION and its assumptions; what is computed; the dated figures
  (repo as of December 2026, SBI 15 Dec 2026, bank credit 30 Sep 2026, tax year 2026-27) and that rates and tax rules change; SBI as
  data only; short sources with dates; "For education only. Not financial advice. No lender is recommended."; 5 hashtags); as
  `pipeline/upload.py` `build_body` builds it with the 2 photo credits and 17 chapters: **3,436 bytes**. Tags (16), localizations
  es / pt / hi / id / de / fr (titles 54-59 characters; Hindi in Devanagari), `sources` (16, with URLs), `disclaimer`, `care`, a
  thumbnail block (the real thumbnail is the hook frame: `thumb_t` 21.3 s = 1A with the red-oxide interest block and ₹54.1 LAKH
  landed; stage 4 decides on the render and LOOKS at the png), `pillar` **financing_traps**, `currency`, `airs`, YouTube chapters as
  `{"title", "line"}` (17, the first at line 1, the shortest 12 s), `end_screen` {start 441.973, end 457.973, after line 92}, `lead`
  0.4, `tail` 8.537 (set by `set_tail41.py`). Generator: `make_meta41.py` (re-run after any timing change). NOTE for stage 4: P02's
  credit json sits BESIDE the photo in the film's assets (`assets/photos/P02_housing_unit_construction.json`), not in the repo's
  `assets/photos/`; make_meta41 measures it there; `tools/film_spec.py` / `pipeline/upload.py` look in `assets/photos/<asset>.json`:
  point the scene file at the film path (as make_meta41 does) or have the owner copy the pair into `assets/photos/`.
- `photos.json` + `assets/`: **P01** `P01_rbi_mumbai_hq_2024.jpg` (DesiBoy101, CC BY 4.0, Commons; looked at: the building, small
  signage, no emblem dominates, no person as subject) and **P02** `P02_housing_unit_construction.jpg` (Sindugab, CC0 1.0, 10 Jun 2024,
  Commons; licence read via the Commons API on 31 Dec 2026; looked at: housing blocks under construction behind a road median, no
  person, no legible branding) with its credit json beside it. Neither is placed in chapter I (PLAN: P02 in 2D, P01 in 3A). Leads
  looked at but not used (the Mumbai towers, the Gandipet site, the Kolkata complex) under `photo_leads_not_fetched`. `recreations`:
  none yet. `credits.md` is a draft.
- `LAYOUT.md`: the world, the accent, the unit, the type, the geometry, the turns, the stations per chapter (a plan for II-VI with
  the open loops and callbacks), the finale and the end screen.
- `scene.py` (the scaffold, made from L040's: the look (charcoal-based, dark), the board (`items.StairwellBoard`), the night light
  (`NightLight`), the caption mask (`BoardBand`, top 0.80), the U-board payoffs (`PayoffBoard` + `Flash`; `F.PAYOFF_OVERRIDE`
  honoured), the J numerals (`NumeralLit`), the turns (down the flight at zoom 0.46), placeholders, the placeholder finale with the
  end-screen composition, and the frame-fixed `ctx.disclaimer` = `F.EDUCATION` from L(3) to the finale's start), `items.py` (this
  film's items; the docstring lists them), `probe_ch.py` (contact sheet per chapter; `L041_PROJECT=<dir>` probes a scratch copy),
  `fonts/` (LICENSES.txt), `credits.md` (draft).
- **Chapter I complete**: `chapters/ch01.py`, lines 1-26. See below.

### What chapter I contains (`chapters/ch01.py`, row 1, running RIGHT, stations 1A..1F at x = 0 ... 27,000)

- **1A (lines 1-6), frame 0** (the camera centred on the hook at x - 330, drifting right to the station centre by line 5): WHY DOES
  ₹50 LAKH / COST ₹1.04 CRORE? (Poppins head 128, the second line green); two bars inlaid on ONE scale (1 lakh = 11 px; ONE SCALE ·
  ₹ LAKH above): BORROWED ₹50 LAKH (white chips) and REPAID ₹1.04 CRORE (THE LOAN in white + a grey block on top), both figures on
  screen at t = 0; ILLUSTRATION · COMPUTED laid out pale. Line 3 "illustration": the assumptions light (₹50 LAKH · 20 YEARS · 8.5%
  FLOATING / RATE UNCHANGED UNLESS STATED / PRINCIPAL AND INTEREST ONLY; hidden before: they carry figures). The unit tread (blank,
  "₹??,???" on it from frame 0): line 4 "two hundred": the repaid bar's 240 nosings rise (every 12th brass = a year); "forty-three":
  ₹43,391 lands on the tread, edged green, and the slip 1 TREAD = 1 EMI = ₹43,391 / 12 TREADS = 1 YEAR / 240 TREADS = 20 YEARS.
  Line 5 "fifty-four": the grey block bracketed green, ₹54.1 LAKH lands; line 6 "interest": the block turns red-oxide, INTEREST
  (green); "more": a dashed brass outline of the loan's height beside it, ₹54.1 LAKH > ₹50 LAKH.
- **1B (lines 7-11)**: AFTER 10 YEARS · 120 EMIs (lit on "Ten"; 1 LINE = 1 EMI PAID · ILLUSTRATION); PAID SO FAR fills tread by tread
  (120 nosings) to ₹52.1 LAKH on "fifty-two"; STILL OWED drains from ₹50 to ₹35.0 LAKH (green) on "thirty-five", the drained part a
  dashed outline; the ₹50 LAKH LINE dashed across both on "whole". Right: three files tied with cotton tape (A, B, C), each question
  slip clipped on at its line: A 10 YEARS PAID, / UNDER A THIRD CLEARED? / OPENED IN I; B THE STRETCH / 20 YEARS INTO 50? / OPENED IN
  IV; C ONE CHOICE / OVER 3× THE COST? / OPENED IN VI (`ctx.loops`).
- **1C (lines 12-15)**: ONE EMI = ₹43,391; one big blank tread (edged green on "single"); STILL OWED (a white column) lights on
  "owed"; INTEREST FIRST bracket on "interest"; INTEREST = BALANCE × 8.5% ÷ 12 (line 14) and 8.5% ÷ 12 = 0.708% A MONTH on
  "twelfth" with a ring of 12 month segments, the first lit green (÷ 12; INTEREST AT MONTHLY RESTS · RBI DIRECTIONS 2025); line 15:
  the tread fills red-oxide from the left to its true 81.6% on "left", the rest turns white on "loan" (THE REST REPAYS THE LOAN).
- **1D (lines 16-19)**: EMI 1 and EMI 2 as two treads of a flight; ₹50,00,000 OWED on "fifty"; ₹35,417 on the red part on
  "thirty-five"; ₹7,974 (ink on white) on "seven"; 82% INTEREST (green, fig 150) on "eighty" with a green ring round the red part;
  line 19: EMI 2's tread lays in below, ₹49,92,026 OWED on "balance", ₹35,360 and ₹8,031 on "less"; ₹50,00,000 − ₹7,974 =
  ₹49,92,026 / INTEREST FOLLOWS THE BALANCE, MONTH BY MONTH.
- **1E (lines 20-21)**: YEAR 1 · 12 EMIs; a flight of 12 two-tone treads laid in a wave; INTEREST ₹4.21 LAKH on "four", OFF THE LOAN
  ₹99,511 on "one lakh"; line 21: a green 80% LINE draws down the flight on "eighty" (every red part passes it) and ALL 12 ABOVE 80%
  INTEREST.
- **1F (lines 22-26)**: THE WHOLE LOAN · 240 TREADS; 20 flights laid one by one over line 22 (floor plates Y1..Y20; the red recedes
  flight by flight); line 23: EMI 143 (flight 12, tread 11) ringed green, EMI 143 · YEAR 12: PRINCIPAL WINS above the stair; line 24:
  EMI 166 (flight 14, tread 10) ringed cream, EMI 166 · YEAR 14: 50% REPAID below; line 25 "ten years": flights 1-10 washed green
  (walked), bracket, 10 YEARS: ₹15.0 LAKH OF ₹50 LAKH; "third": 30% · UNDER A THIRD and a NEW tied file A opens (tape off, cover up,
  a green tick; A · ANSWERED; `ctx.answer_A`); line 26 "thirty": 30 YEARS? (green), NEXT: II · THE TENURE TRADE and the green arrow
  out RIGHT; the station sinks back (Veil 0.30) at E(26) + 0.1. Last key E(26) - 0.15.
- Then scene.py's turn: the payoff is chalked onto U1 at E(26) + 0.30 (CLOSED · I · HOW AN EMI IS BUILT / INTEREST COMES OFF THE
  BALANCE FIRST / EARLY EMIs ARE MOSTLY INTEREST, the last line green), held, the camera glides down the flight to J2 (II · THE
  TENURE TRADE · 20 · 25 · 30 YEARS · THE RBI'S CAP), whose numeral lights green at L(27) - 0.30; chapter 2 lands on 2A (a
  placeholder until stage 2).

### Checked (stage 1; final code, final timing, words.json)

- `out/contact_ch01.jpg` (frame 0 and a still per line at its landed moment, plus 54.7 s, 72.2 s and the turn at 102.9 and 103.9 s); `out/strips_ch01.jpg`
  (every move: 1A->1B, 1B->1C, 1C->1D, 1D->1E, 1E->1F (6 frames each) and 1F->U1->flight->J2->2A (8 frames): no empty frame (the
  shoe rack, the bucket, the tulsi pot and the doormats pass by); the turn shows the chalked payoff, the flight and J2); a 1080p
  still of frame 0 (`scratchpad/L041/still_0.jpg`); the 720p draft with the voice **`out/draft_ch01.mp4`** (0-106 s, 340 s on 3 workers, 183 MB) and
  frames pulled from it at 24 hit words (`out/draft_ch01_frames.jpg`: every figure lands on its word; "?" before, never a value in
  between; the draft predates one tweak: 1C's white fill now starts on "pays" and 1D's EMI-2 figures land on "interest", so both
  are pinned about a second before the camera moves; the probe sheet shows the final code); `out/landcheck_ch01.jpg` (1080p crops
  just before / at / after ₹54.1 LAKH, 82% INTEREST and ₹4.21 LAKH: "?" -> the value, nothing between).
- `checks41.py films/L041_home_loan 0 102 0.25`: **0 findings** (no text closer than 5 % to a side or 7 % to the top in a hold,
  nothing readable under the 74 % line, no text under 20 px caps at 1080p, no overlaps). `rule441.py films/L041_home_loan 1 26`:
  **clean** (no exceptions needed). `make_beats.py`: **0 warnings**. `facts.py`: every assert passes. The voice files' md5 match
  `voice_hash.txt`. The whole film builds and probes end to end (placeholders for II-VI; the placeholder finale parks the whole
  stairwell 6-54 % across from 441.97 s).
- Fixed after the passes: the terrazzo first read as speckled granite (fewer, softer chips); the tied files' tape ran across
  their question text (a vertical tape now) and their slips showed blank before their words (clipped on at the word now); 1A's
  grey "unknown" block read as white (darker grey); the assumptions' figures were faintly readable before line 3 (hidden until
  "illustration"); frame 0's content sat left of centre (the camera starts at x - 330 and drifts); 1A's scale note and 1B's note
  sat under the 74 % line and the unit slip's sub was 17 px (moved / split); 1D's note repeated "the balance dips" (rule 5); the
  stair's floor plates were 19 px (64 now).

### Unsure (stage 1)

- **"crore" and "lakh"**: Whisper writes "lac / lack / Lake / core" in places (lines 5, 36, 56, 72, 78, 87); the other model hears
  them right in every case except none (87: medium drops "crore" in "thirty-four point nine two lakh crore rupees", small hears it).
  Stage 4 should listen once to lines 56, 85 and 87 in the mix. Line 84's "Lake" (both models) was re-voiced.
- **Line 85 ("formerly section eighty C")**: small.en hears "Section ADC" in every seed, medium.en "Section 80C"; accepted on
  medium.en (CHOOSE=medium). The caption reads "80C".
- **Line 91** was flagged by split_takes (22.7 letters a second: its `text` says "EMIs" where the voice says "instalments"); medium
  hears the whole line; accepted.
- **The hook's true scale**: the bars are true to their rupee values; the tread "ribs" on the repaid bar are 240 equal steps of the
  bar's height (₹43,391 each: the repaid total), which is honest; the unit tread drawn beside it is not to that scale (labelled as
  the unit).
- The J1 plate (chapter I's title) sits in the left end bay and is never on screen in chapter I (the film opens on 1A, as in L040);
  stage 4 may show it in the whole-world view.
- Photos: neither P01 nor P02 is on screen yet; their PLAN places are in LAYOUT.md.
- `pipeline/briefs/looks_used.txt` was NOT edited (pipeline is read-only): see the checklist line for the owner.

## The voice (Chatterbox; built, checked, lines 59, 84, 85, 94 re-voiced, FROZEN)

- **Chatterbox** (`films/_kit/voice.json`: exaggeration 0.5, cfg 0.5, temperature 0.7), lead 0.4 s, tail **8.537 s** (`meta.json`; set
  by `set_tail41.py` so the end screen is exactly the last 16.0 s from L(93) - 0.4 = 441.973 s), one take per chapter (each line voiced
  on its own, seed 1000 x id + attempt, joined with 0.65 s pauses), chapter pauses **2.8 s** (`gap_after` of lines 26, 38, 51, 65, 75),
  line 92's `gap_after` **3.0 s** (the finale's lift-off), breathing gaps 0.35-0.9 s. Total **457.973 s (7:38.0)**.
- Spellings in `spoken` (keep them in any splice): "E M I" (spelled; Whisper writes "EMI"), "R B I", "S B I's", "E B L R", "N B F Cs";
  "repo", "lakh", "crore", "basis points", "amortisation", "tenor", "Key Facts Statement", "Income-tax Act" read as plain words; numbers
  in words, Indian style ("forty-three thousand, three hundred and ninety-one rupees", "one point zero four crore rupees", "fifty lakh
  rupees", "eight point five percent", "twenty-five basis points", "two point five points"); "section one twenty-three", "formerly
  twenty-four B", "formerly section eighty C". "MCLR", "KFS", "HFC" are not said. "EMIs" (plural) is said "instalments".
- How it was built (all logged): the pronunciation test first (`name_test41.py`, `names.txt`, log `scratchpad/L041/names/name_test1.log`;
  small.en + medium.en, beam 5; 14 of 20 phrases run, then stopped to start the voice): "E M I" and "EMI", "E-M-I", "S B I's E B L R",
  "the R B I", "repo rate", "lakh", "crore", "amortisation", "basis points", "N B F Cs", "Income-tax Act ... twenty twenty-six to
  twenty-seven" heard right (Key Facts Statement: small exact, medium "key fact statement"; "in force" heard "enforced": the same
  sounds). Then the voice: `tools/chatterbox_film.py` retried every acronym line 4 times (its check splits "E M I" into three words), so
  it was stopped after line 16 and the whole voice was built with **`chatterbox41.py`** (a copy whose check joins spelled acronyms; same
  model, seeds and settings; log `audio/chatterbox.log`), then `KEEP_TAKES=1 tools/film_build.sh films/L041_home_loan voice` (split,
  narration, fonts, assets; split_takes flagged line 91 only). Then **medium.en, beam 5, on ALL 94 lines** (`audio/voice_check_medium.json`,
  `scratchpad/L041/medium.log`; Whisper loaded from soundfile as a numpy array).
- **Fixed after the checks** (`splice41.py`, one line at a time, `REQUIRE=` a word both models must hear; chain
  `splice_chain41.sh`, logs `scratchpad/L041/splice_chain1.log`, `splice85*.log`; the first takes are in `scratchpad/L041/takes_v1/`):
  **94** (the closing line) "every rupee paid early" heard "every Ruby" by both -> re-voiced (attempt 0: both "rupee"); **84** "four
  point two one lakh" heard "Lake" by both -> re-voiced (attempt 1: both "lakh"); **59** "elongation of tenor" heard "Tanner" by both
  -> re-voiced (attempt 0: both "tenor"); **85** "formerly eighty C" heard "ADC" by both in 4 seeds -> re-worded "formerly section
  eighty C" (text "formerly section 80C") and chosen by medium.en (`CHOOSE=medium`: medium "Section 80C" 0.96; small still "ADC").
  Then `KEEP_TAKES=1 ... voice`, `set_tail41.py`, `KEEP_TAKES=1 ... voice`, `word_times.py`, medium.en on 59, 84, 85, 94 again (merged).
- **Accepted** (the remaining differences; small.en mean 0.977, medium.en mean 0.979): spellings "installments" / "amortization" (4, 21,
  63, 71, 79, 91); number formats ("1-12th", "50-lakh", "62.5-lakh"); "lac / lack" for lakh (5, 36, 72, 78: the other model hears
  "lakh"); "core" for crore (56, medium; small "crore"); 87 medium drops "crore" (small hears "lakh crore rupees"); one-model slips
  (small: 20 "rubies", 42 "has" for adds, 46 "EBOR", 62 "Barwars", 74 "Spear"; medium heard every one right); 85 (small "ADC").
  **Stage 4 should listen once to lines 56, 85, 87 and 94 in the mix.**
- **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice` (except with
  `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move. (`hero` / `typed` may be edited; then
  run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L041_home_loan`.) md5 of the frozen files:
  `tools/long_film/L041/voice_hash.txt` (check: `cd films/L041_home_loan && md5sum -c ../../tools/long_film/L041/voice_hash.txt`); a
  copy of the frozen script: `tools/long_film/L041/script_frozen.json` (voice fields) and `script_voiced.json` (as voiced, with heroes).
- `audio/voice_check.json` (small.en, all 94, the re-voiced lines merged) and `audio/voice_check_medium.json` (medium.en, all 94, the
  re-voiced lines re-checked and merged) are complete; `audio/words.json` is written. **Commit** `audio/takes/*.wav`,
  `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and `fonts/` with the film (the owner's job).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I How an EMI is built (with the hook) | `chapters/ch01.py` | 1-26 | 0.40 | 101.53 | 101.1 s | 327 | row 1 (y 0), right | BUILT (stage 1) |
| 2 II The tenure trade | `chapters/ch02.py` | 27-38 | 104.33 | 164.14 | 59.8 s | 196 | row 2 (y 3,000), left | placeholder (stage 2) |
| 3 III Who moves your rate | `chapters/ch03.py` | 39-51 | 166.94 | 223.81 | 56.9 s | 184 | row 3 (y 6,000), right | placeholder (stage 2) |
| 4 IV The tenure-creep trap | `chapters/ch04.py` | 52-65 | 226.61 | 294.68 | 68.1 s | 206 | row 4 (y 9,000), left | placeholder (stage 3) |
| 5 V Paying early | `chapters/ch05.py` | 66-75 | 297.48 | 348.76 | 51.3 s | 147 | row 5 (y 12,000), right | placeholder (stage 3) |
| 6 VI One rise, two prices · tax · habits | `chapters/ch06.py` | 76-92 | 351.56 | 439.37 | 87.8 s | 275 | row 6 (y 15,000), left | placeholder (stage 4) |
| Finale | `chapters/finale.py` | 93-94 | 442.37 | 449.44 | 7.1 s + 8.54 s tail (end 457.97) | 22 | U6, then the lift-off to the whole stairwell | placeholder (stage 4) |

Total 457.973 s (7:38.0), 1,357 spoken words (spelled acronyms counted once; 1,415 by `split()`), 94 lines; end screen
441.973-457.973. Word balance per stage: stage 1 (lines 1-26) 327 words / 101.1 s; stage 2 (27-51) 380 / 119.5 s; stage 3 (52-75)
353 / 122.2 s; stage 4 (76-94) 297 / 97.9 s + the sound, render and pipeline work (the brief's guide: about 300 / 380 / 380 / 300).
Pauses between chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`.

## What stages 2-4 must know

- **The voice is final** (see "The voice"). Timing: `ctx.L(i)` / `ctx.E(i)` / `ctx.W(i, word)` (words.json; a case-insensitive
  SUBSTRING of the SPOKEN text: check the word is not inside an earlier word, e.g. "one" in "twenty-one", "four" in "forty-four",
  "seven" in "seventy", "ten" in "often"; use `nth=` for a repeat). Spelled acronyms are spoken "E M I", "R B I", "S B I",
  "E B L R", "N B F Cs": ask `W(i, "E M I")` or a neighbouring word. The turn lands on chapter n's J plate at L(first) - 0.45;
  the chapter's first key is due at L(first) + 0.35 .. 0.55 on station A (even chapters: x = 27,000, travelling LEFT).
- **Rows go DOWN** (y = (ch - 1) x 3,000). Even chapters travel LEFT (station A at x = 27,000; arrows out point left).
- **The stairwell is the bottom of the frame** (the landing ends at y + 960; the railing at y + 918): nothing readable below
  y + 759 (the 74 % line at the hold zoom 0.9105); content x ± 1,830, y - 800 .. y + 780 (top 7 %); keep camera centres within
  about ± 40 of the station (move the light with `light=` instead).
- **No station may arrive half-empty or show a blank card**: lay every station out on arrival (objects, ghost Inlay labels without
  figures, tied files) and light things on their words. **A label that carries a figure is never readable before its word**
  (`Slip` subs, `Inlay(lit_t=)` without ghost, `ctx.Land(..., spin_from=)`). A slip whose subs carry figures appears on its word
  (`t_in = lit_t - 0.3`).
- **One unit, one scale**: ONE TREAD = ONE EMI (`F.UNIT_TREAD`, `draw_tread`, `Tread`, `Flight`, `Stair`; `F.SHARES[m-1]` is EMI
  m's interest share). Say the unit on every station that counts EMIs. Compared amounts on one labelled rupee scale (`InlayBar`;
  `F.SCALE_NOTE`); repo / EBLR step lines from 0 or a labelled broken axis; steps never show an in-between value. Green = the key
  figure / the mark; red-oxide = interest, white = the loan repaid; nothing else is coloured for meaning.
- **Build stations from physical objects that move and change** (treads laid and filled, flights walked and extended down the
  well for tenure creep (IV), a run of treads lifted out for the prepayment (V), treads that narrow when the EMI falls, files untied
  at answers, columns that drain or fill); slips only for labels and sources.
- **Callbacks set up in chapter I**: (a) **1B's tied files** (`ctx.loops`, A B C): A answered in **1F** (`ctx.answer_A`, a NEW
  file opened), **B in IV** (4C, the RBI's 2023 words, after 4B's 50-year stair), **C in VI** (6B: keep the EMI +₹16.6 lakh vs raise
  it +₹5.3 lakh: more than three times), each with a NEW `items.TiedFile(x, y, w, h, t_in, "B", [], open_t=t_answer)` (1B's three stay
  tied; stage 4 may open them in the whole-world view). (b) **1F's stair** (`Stair`, `F.SHARES`): IV extends it (599 treads for the
  2022-23 illustration; ₹37,598 of ₹38,018 = a nearly all-red tread), V lifts 36 treads out (₹5 lakh after EMI 60), VI adds 39
  treads (keep the EMI) or widens the treads by ₹2,321 (raise it). (c) **1A's two bars** (`InlayBar`, ₹50 LAKH vs ₹1.04 CRORE):
  the finale returns to them with the three levers between them (rate, tenure, paying early). (d) **1C's month ring and rule**:
  III's "reset at least once in three months" can light 3 of the 12 segments.
- **CARE per chapter**: II (no years in its text; LTV with its dated source; "just over ₹1 crore", never "nearly"; P02 credit
  beside it if used); III (the EBLR rule's limits: commercial banks, new floating-rate loans; SBI only as dated data; the 2022 steps:
  SBI's lag is NOT "within days" for May 2022 (28 days): the 6-11 day lag is computed only for 2023-2026); IV (`F.ASSUME_SHOCK`;
  the RBI's words on a RECREATION card dated 10 AUG 2023; no officials named; the switch "where the lender offers it"); V (dates
  on screen only; "floating-rate" with every "no charge"; a trade-off, not advice); VI (`F.SRC_REPO`, `F.SRC_SBI`, `F.SRC_TAX`,
  `F.SRC_CREDIT`; "about 15%" (different returns); no regime advice; `F.EDUCATION` + `F.NO_LENDER`).
- **Sizes** that read (world px at the hold zoom 0.9105; 1 world px ≈ 0.455 px at 1080p): headings (Poppins head) 96-130; hero
  figures (fig) 96-150; labels (Sarala condb) 70-84; notes 64-70 (Sarala ≥ 64 = 20 px caps; checks41 flags under); RecCard size ≥
  66 (Tiro caps 0.70); slip subs ≥ 66 (a slip shrinks a long line to fit: make it wider or split the line).
- **Photos**: P01 `assets/photos/P01_rbi_mumbai_hq_2024.jpg` (DesiBoy101, CC BY 4.0; no emblem dominates; PLAN 3A) and P02
  `assets/photos/P02_housing_unit_construction.jpg` (Sindugab, CC0 1.0; credit json beside it; PLAN 2D). Place with
  `engine.Print("P01", x, y, w, rot, t_in, pin=False, sfx=False)` and a credit line beside it (64-70, e.g. "PHOTO: DESIBOY101 ·
  CC BY 4.0 · 2024"); mark "used" in photos.json and update credits.md. Never a person as the subject; no logo as the hero.
- **Sound** (stage 4): items cue their own sounds (`Stair` / `Flight` "tick" (treads set), `Tread` "slide" (the inlay fills),
  `TiedFile` "pop" (question) / "snip" + "slide" (opened), `Slip` / `Ping` / `NumeralLit` / `MonthRing` "pop", `PayoffBoard`
  "pencil" (chalk), `Flash` "stamp", `Bracket` "pencil"). Good fits for this world: a stairwell at night (a far pressure cooker
  whistle is a cliché: avoid; a ceiling fan, a door latch, chappals on stone, a tube light's hum, a far train), chips poured, a
  brass strip tapped, chalk on a board; no cash-register ding, no siren.
- **The end screen**: `meta.json` `end_screen` {start = L(93) - 0.4, end = start + 16.0}; the placeholder finale already parks
  the whole stairwell 6-54 % across, above the captions (the right 40 % is the dark beyond). Keep any frame-fixed overlay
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
   Do not draw on the J plates / U boards. End the chapter with a green `Arrow` out of station F in `ctx.along(n)` and a
   `Veil(ctx.board, ..., strength=0.30)`.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived arithmetic is
   fine when facts.py asserts it: add the assert in a NEW block at the END of facts.py, above the "later stages" line, with
   insert_block41_sN.py; scan for names already bound first). **A fact lands at once**; never a rolling number.
4. **Honesty labels and CARE rules** above. Recreations go in `photos.json` `recreations` (R3 ...).
5. **Show a phrase one way** (`rule441.py PROJECT first last`; `make_beats.py`).
6. **One accent: SOCIETY GREEN** (`ACC` type and marks on the floor, `ACC_LT` fills, `ACC_DK` type on slips / paper). `FINK` cream
   type, `FMUTE` notes, `GHOST` unlit, `INK` / `MUTE` on slips; `INT` / `PRIN` only for interest / principal.
7. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New reusable
   items go at the END of `items.py` (add a line to its docstring).

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`) |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once (font fig by default; returns the Num: add it) |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.ulabel(ch)` its U board, `ctx.jlabel(ch)` its J plate, `ctx.along(ch)` the direction, `ctx.row_y(ch)`, `ctx.wood_y(ch)` (the middle of the well) |
| `ctx.frame(t, x, y, w=3660, h=1580, zoom=None, rot=0, strength=0.22, radius=None, light=None)` | camera + light key framing a block (its centre 42 % down); returns the zoom; ch01 uses zoom 0.9105 |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down |
| `ctx.head(text, x, y, t, size=118)`, `ctx.note(text, x, y, t, size=80)` | a heading inlaid in the terrazzo (`Inlay`); a small note (condb) |
| `ctx.loops`, `ctx.answer_A` | 1B's three `TiedFile`s (A, B, C); 1F's opened file A |
| `ctx.F`, `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.FINK`, `ctx.FMUTE`, `ctx.ACC`, `ctx.ACC_DK`, `ctx.ACC_LT`, `ctx.GHOST`, `ctx.CARD`, `ctx.BRASS`, `ctx.INT`, `ctx.PRIN` | facts and colours (more in items.py) |
| `ctx.board`, `ctx.band`, `ctx.disclaimer`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.StairwellBoard`; `Veil(ctx.board, x0, y0, x1, y1, t, strength=)`), the caption mask, the hidden honesty line, the payoffs (`PayoffBoard`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(92) + 0.1`) |

Items (items.py docstring): `StairwellBoard`, `NightLight`, `terr_tex`, `tread_tex`, `int_tex`, `prin_tex`, `granite_tex`,
`board_tex`, `well_tex`, `brush_tex`, `draw_tread`, `Tread` (`split_x`, `rect`), `Flight` (`tread_rect`), `Stair` (`tread_rect`,
`flight_rect`, `walk=`), `InlayBar` (`top`, `heights`), `TiedFile` (`open_t`), `MonthRing`, `draw_slip`, `Slip`, `Inlay`, `LitTxt`,
`RecCard` (`need_h`), `Disclaimer`; from L040 / L039 / L038: `Rule`, `Arrow`, `Bracket`, `Ring`, `Ping`, `wrap_words`, `BoardBand`,
`Veil`, `Flash`, `PayoffBoard`, `NumeralLit`, `type_fade`.

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L041_home_loan/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L041_home_loan/probe_ch.py 2 --extra 120.5,130    # add in-between moments
python3 films/L041_home_loan/probe_ch.py 0 --times 101,102.5 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L041_home_loan/probe_ch.py 7                      # the finale (lines 93-94 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L041_home_loan --t0 T0 --t1 T1 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
python3 /tmp/claude-0/s/304593061043/scratchpad/L041/tools/checks41.py films/L041_home_loan T0 T1 0.25   # layout checks
python3 /tmp/claude-0/s/304593061043/scratchpad/L041/tools/rule441.py films/L041_home_loan FIRST LAST   # rule 5
python3 /tmp/claude-0/s/304593061043/scratchpad/L041/tools/strips.py films/L041_home_loan OUT.jpg t0:t1:6 ...
python3 /tmp/claude-0/s/304593061043/scratchpad/L041/tools/frames.py out/draft_ch02.mp4 OUT.jpg t1,t2,... 5 "labels|..."
python3 /tmp/claude-0/s/304593061043/scratchpad/L041/tools/landcheck35.py films/L041_home_loan OUT.jpg t:x0,y0,x1,y1 ...
```
A probe sheet takes about 20-60 s; checks41 over a 100 s chapter a few seconds (no rendering). render.py leaves `out/chunks/`:
delete it; keep 8 GB free (the disk had about 11 GB free on 31 Dec 2026). `L041_PROJECT=<dir>` makes probe_ch.py probe a scratch
copy (`make_est41.py` builds one with symlinks and an estimated timing).

## Helper scripts

Scratch: `/tmp/claude-0/s/304593061043/scratchpad/L041/tools/`; durable copy with a README: `tools/long_film/L041/` (copy it back to
the scratchpad if the scratchpad is gone: `*.py` / `*.sh` -> `scratchpad/L041/tools`, `facts/` -> `scratchpad/L041/facts`,
`names.txt` / `script_voiced.json` / `script_frozen.json` / `voice_hash.txt` -> `scratchpad/L041/`). Stage 1 wrote: `make_script41.py`
(text / spoken / gap: do NOT re-run), `heroes41.py` (hero / typed / fact_notes; asserts the voice fields against `script_voiced.json`),
`assemble_facts41.py` (built facts.py: do NOT re-run once a later block exists), `make_meta41.py` (meta.json + the description measured as
upload.py builds it), `set_tail41.py`, `chtable41.py`, `make_est41.py` (+ `make_hybrid41.sh`), `name_test41.py` (+ `names.txt`),
`chatterbox41.py` (the acronym-aware voice build), `freeze41.sh` (voice_hash.txt + the frozen script copies), `checks41.py` +
`checks_lib.py` (L041 cap heights), `rule441.py`, `splice41.py` (re-voice ONE line and splice it in; ALWAYS pass `REQUIRE=<word>`;
`REQUIRE="a|b"` accepts either; `CHOOSE=medium`), `splice_chain41.sh`, `medium_check41.py`, `sheet41.py`, `still41.py` (`PROJECT OUT.jpg
t [crop]`), `strips.py`, `frames.py`; generic copies from L035-L040: `line_retest35.py`, `merge_vc.py`, `word_mask35.py`, `landcheck35.py`,
`times35.py`, `endcheck35.py`. Later stages: copy L040's `insert_block40_s2.py` as `insert_block41_sN.py` with the previous stage's
facts.py md5 as the protected base (stage 1: **2fb8a8973b032eacdceade6b2658128d**), and `heroes41.py` as `heroes41_sN.py`.

## Known quirks and traps

- Fonts: `fig` / `head` Poppins Bold / SemiBold (caps 0.705 / 0.701; ₹ ≈ × · – ½; NO → ⅓: write "TO", use `items.Arrow`),
  `cond` / `condb` / `label` Sarala Regular / Bold (caps 0.709; ₹ ≈ × · – → ½; about 0.60 em a capital: measure long lines with
  `kit.text_width`, e.g. "EMI 143 · YEAR 12: PRINCIPAL WINS" at 80 = 1,396 px), `serif` Tiro Devanagari Hindi (caps 0.70; NO ≈ →).
- The look is dark (cream type on charcoal terrazzo): `Txt` shadows are off (kit style "charcoal", overridden in scene.py);
  `Veil` redraws the terrazzo (not a dark shade). `NightLight` darkens the whole view by 0.20 and adds warm pools (screen blend)
  at every station, J plate and U board.
- `Slip(x, y, ...)`: (x, y) is the slip's LEFT-CENTRE; a strip of tape sits on its top edge. A slip's height must hold title x 0.70 +
  subs x 1.30 + margins; a long sub shrinks to fit the width (checks41 then flags SMALL): widen it or split the line.
- `checks41` counts an `Inlay` with `lit_t` (and no ghost) as visible from its `t_in`: give a label whose place is shared earlier
  `t_in = lit_t - 0.3`. It also counts a `TiedFile`'s question lines from `t_in + 0.6` (they are hidden until `lit_t`).
- `InlayBar` segments are stacked from the base upward; `kind='ghost'` draws a dashed brass outline; `to=(t, kind)` cross-fades the
  chips (1A's grey block turns red-oxide); the figure beside a bar is NOT part of the item: add a Land.
- `Stair(x0, y0, shares, lay, fw, th, pitch)`: `lay` is one time per flight; its floor plates are inside the item (size
  `label_size`); `walk=(t0, t1, n)` washes the first n treads green.
- `StairwellBoard` caches a far view below zoom 0.09. The flights between rows are drawn by the board (`_flight`).
- A render worker re-loads scene.py, the chapters, items.py and facts.py for every chunk: never leave a half-written file in the
  film folder while a render runs.
- make_beats' chronology lint reads ANY 4-digit 1000-2099 number in `text` as a year ("2026-27" is read as 2026). Its rule-5 check is
  a SUBSTRING test of typed phrases (3+ words) against the caption text.
- `nohup setsid CMD &` prints "Done" at once (setsid forks): check with `pgrep -fa`.
- **tools/chatterbox_film.py hears "E M I" as a mismatch** ("EMI" is one token for Whisper): every acronym line was retried 4 times.
  Stage 1 voiced with a copy that joins spelled-out acronyms (`tools/long_film/L041/chatterbox41.py`, run directly, then
  `KEEP_TAKES=1 tools/film_build.sh films/L041_home_loan voice`); `splice41.py` and `medium_check41.py` carry the same fix.
- Wikimedia's Special:FilePath answered on 31 Dec 2026 (two files downloaded); the Commons API answered once, then not.

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the voice (built,
      checked with small.en and medium.en, lines 59, 84, 85, 94 re-voiced, FROZEN), meta.json, photos.json (P01, P02; not placed yet) + credits.md
      (draft), LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py), chapter I built, probed, checked (checks41, rule441),
      stripped, 720p draft with its frames sheet; helper scripts in `tools/long_film/L041/`.
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and
      `fonts/` with the film (the owner's job: this stage does not commit or push).
- [ ] Stage 2: chapters II-III (`ch02.py`, `ch03.py`; lines 27-51).
- [ ] Stage 3: chapters IV-V (`ch04.py`, `ch05.py`; lines 52-75); B answered in IV.
- [ ] Stage 4: chapter VI (`ch06.py`, lines 76-92; C answered in 6B) and the finale (`chapters/finale.py`, 93-94), continuity,
      sound, the full render, captions, thumbnail, pipeline files.
- [ ] The owner: listen once, commit, upload / schedule (Mon 8 Feb 2027, 23:30 IST = 2027-02-08T18:00:00Z); on build day after 5
      Feb 2027 read the RBI's Feb 2027 resolution and the Finance Bill 2027 (TIME_SENSITIVE: the screen's dated labels stay true as
      dated; the description says rates and tax rules change); set the 117_mortgage_prepay Short's "Related video" to this film once
      public (Studio only); add THE STAIRWELL AT NIGHT to `pipeline/briefs/looks_used.txt` (pipeline is read-only for film stages):
      "THE STAIRWELL AT NIGHT: a housing-society stairwell from above at night, charcoal terrazzo landings with brass divider strips,
      brass-nosed terrazzo treads (1 tread = 1 EMI, two-tone red-oxide interest / white principal), granite floor plates, a green
      notice board, chappals, rangoli, tulsi pot, society green (L041)".
