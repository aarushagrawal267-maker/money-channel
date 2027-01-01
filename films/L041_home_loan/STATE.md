# L041_home_loan: build state (read this first, then LAYOUT.md)

STATE: FINISHED (stage 4, 1 Jan 2027 UTC). Stage 4 built chapter VI (ONE RISE, TWO PRICES · TAX · HABITS, lines 76-92; pays open
question C in 6B) and the finale (lines 93-94: the turn onto U6, ONE lift-off to the whole stairwell, 1A's two bars with the three
levers between them, the closing rows, the end screen), did the continuity pass, made the sound (effects of the stairwell at night)
and a code-made score ("a stairwell at night": flugelhorn-like line, electric-bass-like pulse, hollow guitar-like swells, a clock
tick; D major, 76 bpm; B minor for IV), mixed it (−15.0 LUFS, −1.9 dBTP; 0 of 1,413 words under 8 dB), rendered the film at
1080p in 30 chunks (**`out/final.mp4`, 457.97 s, 13,739 frames**), burned the captions (**`out/final_captions.mp4`**), reviewed the
render (sheets in `out/review_*.jpg`, `out/landcheck_ch06.jpg`; the end screen measured: only the dark in the right 40 %), chose
the thumbnail (1A's hook at 21.3 s) and produced the upload files with `tools/film_spec.py` (`pipeline/specs/L041_home_loan.json`,
`output/L041_home_loan.mp4`, `output/L041_home_loan_thumb.png`, `output/L041_home_loan_chapters.txt`). facts.py md5
**6104d6971e846e8e50b7f2087fa649f2** (a STAGE-4 BLOCK; everything outside it is stage 3's). Nothing is uploaded, scheduled,
committed or pushed. See "Done (stage 4)". The owner's steps are in "Remaining checklist".

STAGE 3 (1 Jan 2027 UTC) built chapters IV (THE TENURE-CREEP TRAP, lines 52-65; pays open question B)
and V (PAYING EARLY, lines 66-75) to the standard of I-III: `chapters/ch04.py`, `chapters/ch05.py`, a STAGE-3 BLOCK at the end of
facts.py (every assert passes; md5 **ef4c13ad35cb7d6aeeda1398d5801cd2**), 7 new items at the END of items.py, hero / typed of lines 52-75
(make_beats 0 warnings), the RBI's 10 Aug 2023 sentence (R4), its 1 Oct 2025 wording change (R4B) and the 7 May 2014 pre-payment
sentence (R5) on RECREATION cards, U4 / U5 chalked early (U5 overridden), and chapter I's U1 board retimed the same way. See "Done
(stage 3)".

STAGE 2 (1 Jan 2027 UTC) built chapters II (THE TENURE TRADE, lines 27-38) and III (WHO MOVES YOUR RATE, lines 39-51):
`chapters/ch02.py`, `chapters/ch03.py`, a STAGE-2 BLOCK in facts.py, items at the end of items.py, hero / typed of lines 27-51, P01
and P02 placed with their credit lines, R3 on a RECREATION card. See "Done (stage 2)" and "What stage 3 must know (from stage 2)".

STAGE 1 (31 Dec 2026 UTC) built the facts (MODEL BLOCK verbatim + FILM BLOCK, every assert passes), the
script (lint 0 warnings), the voice (Chatterbox; built, checked with small.en and medium.en, lines 59, 84, 85, 94 re-voiced, FROZEN), meta.json,
the photos (P01 the RBI building, CC BY 4.0; P02 housing under construction, CC0 1.0), the look and
LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py) and chapter I (with the hook) to the full standard, with self-review
(probe sheets, strips, a 720p draft, checks).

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

## Done (stage 4, 1 Jan 2027 UTC): chapter VI, the finale, continuity, sound and score, the full render and review, thumbnail, upload files

Files stage 4 added or changed (git untouched; the owner commits): `chapters/ch06.py`, `chapters/finale.py` (new; the finale holds
`_sound`, the film's whole cue list, built when `render.py --cues` asks for it), `render_final.py`, `make_sfx.py`, `make_score.py`,
`mix_final.py`, `burn_captions_end.py` (new; L040's methods, this film's sounds, score and settings), `sfx_cues.json` /
`sfx_cues_final.json`, `audio/score.wav`, `audio/sfx.wav` (24-bit), `audio/mix_music.wav` (the ducked score stem), `audio/mix.m4a`
(all derived; rebuilt by the commands below; `mix_final.py` writes `audio/duck_key.wav` and deletes it after the mix), `facts.py`
(a **STAGE-4 BLOCK** above the "later stages" line, written by `insert_block41_s4.py`: everything outside it is byte-identical to
stage 3's facts.py, md5 ef4c13ad...; **md5 after stage 4: 6104d6971e846e8e50b7f2087fa649f2**; every assert passes), `items.py` (a
stage-4 section at the END, listed in its docstring: `GrowStair`, `CellSquare`, `KfsForm`, `CapNiche`, `HInlayBar`, `GranitePlate`,
`AnswerFile`, `LeverIcon`; nothing above it changed), `script.json` (hero / typed of lines 76-94 by `heroes41_s4.py`; id / text /
spoken / gap_after of all 94 lines asserted unchanged), `beats.md` (0 warnings), `photos.json` (recreation R6), `credits.md`
(rewritten from the film), `meta.json` (the description's dated line re-worded; `thumb_t` 21.3 kept and its note), `LAYOUT.md` (VI
and the finale as built), this file. **The voice files are unchanged** (md5 of `audio/takes/*.wav`, `narration.m4a`,
`timing.json`, `words.json` equal to `tools/long_film/L041/voice_hash.txt`). scene.py (md5 d9f2032c...) and chapters 1-5
untouched. Chapter 6 and the finale were built in a scratch copy (`scratchpad/L041/s4/dev/L041_home_loan`; audio / assets / fonts
symlinked) while chapters 1-5 rendered.

### What chapter 6 contains (`chapters/ch06.py`, VI · ONE RISE, TWO PRICES · TAX · HABITS, lines 76-92; row 6, y 15,000, LEFT)
- **6A (76-77) THE REPO AND SBI'S EBLR, 2025–26** (lit on "Rates"; SBI'S EBLR MOVED 6–11 DAYS AFTER EACH REPO CHANGE, 2023–26 ·
  COMPUTED; REPO: RBI MPC RESOLUTIONS · SBI'S EBLR: SBI · EBLR HISTORY): two `StepLine`s on a % axis from 0 (0-10 %, Jan 2025 - Dec
  2026, the years faint): the repo from 6.50% (since 8 Feb 2023) steps down at 7 FEB, 9 APR, 6 JUN, 5 DEC (drawn across "fell ...
  twenty-five", each date with its step; the four dates light green on "four"); −1.25 POINTS / 6.50% TO 5.25% · 4 CUTS bracketed
  on "one"; the rises at 7 OCT ("two") and 4 DEC ("rises"); **6.00% / AS OF DEC 2026 / RBI · 4 DEC 2026 on the second "six"**
  (underlined on "December"); SBI's EBLR (brass) follows every move 0.18 s later (its own dated levels); SBI HOME LOAN (TL) CARD
  8.00%–9.30% (a dashed band at the right edge, 15 Dec 2026, the example's 8.5% ticked inside it), SBI'S EBLR 8.65%, SBI · 15 DEC
  2026 after "six". Steps jump, never roll; no "today", "now" or "current".
- **6B (78-81) THE 2026 RISE, ON OUR LOAN** (ghost until "Put"; ILLUSTRATION · ₹50 LAKH · 20 YEARS · 8.5% FLOATING · COMPUTED; +75
  BP on "seventy-five", FROM EMI 13 · 8.5% TO 9.25% on "thirteenth"): two 240-tread stairs (`GrowStair`, one tread scale, a dashed
  brass line at EMI 240): EMI KEPT: every tread from EMI 13 turns redder on "thirteenth" (the keep-the-EMI shares at 9.25%), 39
  treads are laid after the last on "thirty-nine" (two-tone, edged green, the last part-sized: **+39 EMIs**, 279 IN ALL · THE LAST
  ONE PART-SIZED); EMI RAISED: the same 240 treads, each from EMI 13 wider to scale on "two thousand" (SAME 240 EMIs · SAME END on
  "same"); the unit tread (THE EMI, TO SCALE) widens by a green part: **+₹2,321** / ₹43,391 TO ₹45,712 · FROM EMI 13; EXTRA
  INTEREST · ONE SCALE · ₹ LAKH as horizontal red-oxide bars (`HInlayBar`, 70 px a lakh): **+₹16.6 LAKH** on "sixteen", **+₹5.3
  LAKH** on "five"; line 81: two more ₹5.3 lakh bars slide in end to end on "More" and three still fall short of the ₹16.6 lakh
  bar (a green dashed line at its end): **MORE THAN 3×** / 3 × ₹5.3 LAKH < ₹16.6 LAKH on "three"; **ANSWER C**: a NEW tied file C
  (`AnswerFile`, 1B's question) is untied on "three times", its cover lifts away and its page reads KEEPING THE EMI COST / OVER 3×
  AS MUCH; ringed; C · ANSWERED. The camera holds 6B to E(81) + 0.25 (line 81 is short), then the move to 6C (0.85 s).
- **6C (82-86) TAX, AS DATED FACTS** (ghost until "tax"; LIMITS ONLY · NO RUPEE SAVINGS · NOT TAX ADVICE): three granite plates (ACT
  NO. 30 OF 2025 on "Act", IN FORCE 1 APR 2026 on "April", TAX YEAR 2026–27 on "year"); **F.SRC_TAX** (INCOME-TAX ACT, 2025 · IN
  FORCE 1 APR 2026 · TAX YEAR 2026-27) from the end of line 82 (line 82 says the Act's name: typed with it, it would repeat 3+
  spoken words); SECTION 22 (FORMERLY 24(b)) on "Section" / "formerly"; a brass-framed niche (`CapNiche`, 140 px a lakh) of
  **₹2 LAKH** on the second "two" (A YEAR, AT MOST / ON HOME-LOAN INTEREST / SELF-OCCUPIED PROPERTY; ₹30,000 IF THE CONDITIONS /
  ARE NOT MET); line 84: the year-1 interest column rises beside it, **₹4.21 LAKH** on "four", the cap drawn across it (dashed), two
  niches' height stacked beside it: **≈ 2.1×** THE CAP · COMPUTED on "twice"; line 85: SECTION 123 + SCHEDULE XV · FORMERLY 80C; a
  **₹1.5 LAKH** niche on "one point five" (A YEAR, AT MOST / SHARED WITH ALL / SCHEDULE XV ITEMS), the year-1 principal (₹99,511,
  chapter I's figure, white chips) rising inside it on "Principal"; line 86: OLD REGIME · BY OPTION under both sections on
  "old-regime"; SECTION 202 on "section" (DEFAULT REGIME · FORMERLY 115BAC / DEFAULT SINCE FY 2023-24): two dashed empty niches
  struck green, **NEITHER** / FOR SELF-OCCUPIED PROPERTY on "neither".
- **6D (87) HOUSING IN BANK CREDIT** (ghost until "scale"; RBI BULLETIN · 25 NOV 2026 · TABLE 15): a 10 × 10 square of terrazzo
  cells (`CellSquare`) = GROSS BANK CREDIT · 100 CELLS / ₹229.9 LAKH CRORE / 1 CELL ≈ ₹2.3 LAKH CRORE; 15 cells wash green on
  "thirty-four" as **₹34.92** LAKH CRORE (HOUSING LOANS · BANKS; 30 SEP 2026 · RBI BULLETIN) lands; +11.5% IN A YEAR · TO 30 SEP
  2026 on "September"; the 15 cells framed and **ABOUT 15 CELLS** / TWO RBI RETURNS: APPROXIMATE on "fifteen". (The figure and its
  unit are two type items: "₹34.92 LAKH CRORE" typed as one would repeat 3 caption words, make_beats' lint.)
- **6E (88-89) FIVE HABITS** (ghost until "habits"; F.EDUCATION and F.NO_LENDER printed in the world at the bottom right from the
  station's arrival, 418 s): **1 · READ THE KFS** on "Read": R6, a generic drawn KFS (`KfsForm`: KFS · A GENERIC FORM · NO BANK;
  grey rows; the template's own words "Annual Percentage Rate (APR)" and "Total Interest Amount to be charged during the entire
  tenor of the loan", marked on "prints"; the example's **₹54.1 LAKH** lands in its box on "total"; RECREATION; ILLUSTRATION: THE
  EXAMPLE'S FIGURE · NO LOGO / KFS: NEW RETAIL TERM LOANS FROM 1 OCT 2024 · RBI); **2 · KNOW THE TERMS** on "Know": a BENCHMARK tread
  (E.G. THE REPO RATE) edged on "benchmark", a SPREAD piece dropped onto it on "spread" (SET AT SANCTION), the month ring lighting 3
  of 12 on "reset" (RESET DATES / EBLR: 3 MONTHS AT MOST).
- **6F (90-92)**: **3 · A QUESTION, IN WRITING** on "ask": a slip IN WRITING / EMI UP, OR MORE EMIs? / COST OF EACH? on "writing";
  III / V's two levers as pictures: a tread widening (WIDER TREAD? on "E M I"), a stair with a flight added (MORE TREADS? on
  "tenure"); **4 · CHECK THE STATEMENT** on "Check": IV's generic quarterly statement (the RBI's list, NUMBER OF EMIs LEFT marked on
  "instalments"); **5 · PREPAYING: APPLIED HOW?** on "paying": V's ₹5 LAKH block lit on "applied", two arrows: SMALLER EMI? (a
  tread narrows) on "smaller", SHORTER LOAN? (treads lift out) on "shorter"; the green arrow out LEFT on "loan"; Veil at E(92) +
  0.1. Every habit re-worded (rule 5): never "ask in writing", "before paying early", "the total interest", "habits, not advice".

### The finale (`chapters/finale.py`)
- U6 keeps stage 1's payoff (CLOSED · VI · ONE RISE, TWO PRICES / KEEP THE EMI OR RAISE IT / ASK WHICH ONE MOVED), chalked early and
  fast as U1-U5 (from E(92) - 0.20 over 0.40 s; its flash as the camera lands); the camera glides from 6F to U6 (E + 0.45), holds
  to E + 1.30 (the whole board reads about a second), then **ONE lift-off** (16 keys, log zoom, smoothstep, about a fixed point,
  1.25 s) to the whole stairwell at `ctx.Z_END`, centred at `ctx.END_AT` (6.5-53.5 % across; the landings 22-53 % down). Every
  station's small type fades from t_go + 0.25 (Txt / Num get a t_out; other items through `items.type_fade`; U6's at t_go + 0.7):
  1A's hook question fades with it (rule441: line 93 is clean); the veils lift (the six landings read evenly, the J numerals stay);
  the legend card (it sat over U6) is left out. The frame-fixed disclaimer ends at the finale's start (asserted gone before the
  end screen).
- Line 93: 1A's two bars return above the stairwell, horizontal, on one scale (`HInlayBar`, 28 px caps figures): the white bar
  grows from "Fifty", **₹50 LAKH** / BORROWED land on "borrowed"; the ₹50 lakh + red-oxide interest bar grows from "One", **₹1.04
  CRORE** (green) / REPAID land on "paid"; 1A itself ringed green in the world on "Fifty". Line 94: between the two bars the three
  levers (`LeverIcon` + type, laid out dim from the landing, 22 px caps): **RATE** (a rate that steps) on "rate", **TENURE** (a
  flight with one more tread) on "tenure", **PAYING EARLY** (treads lifted out) on "paid"; 1B's three tied files open in the world
  (silent). From E(93) + 0.2 the closing rows under the stairwell at 63.2 / 66.5 / 69.7 / 72.9 %: FOR EDUCATION ONLY · NOT
  FINANCIAL ADVICE (26 px caps) / NO LENDER IS RECOMMENDED / THE LOAN IS AN ILLUSTRATION / RATES AND TAX RULES CHANGE (24 px caps;
  `F.END_ROWS`, the third row on two lines). Everything ends left of 54 % (asserted at the landing and the end zoom). A slow 1.2 %
  push-in to the end; fade-out 0.6 s.

### Sound
- Effects (`finale._sound` re-voices the items' own cues by item class (`VOICE`) and adds placed cues; `make_sfx.py` synthesises
  THE STAIRWELL AT NIGHT and writes `audio/sfx.wav` (24-bit PCM) and `sfx_cues_final.json`): **171 cues** after the word guard (31
  turned down, 16 left out): night 46 (the stairwell at night under the whole film from the end of line 1: a low room bed 60-400
  Hz, a ceiling fan turning far away (a 150-700 Hz swish at the blades' 3.3 Hz), the faint hum of a tube light; in some segments a
  door latch far off or a train far away, **only in the pauses between words**; 12 s segments every 10 s), air 36 (camera
  glides; the lift-off), chips 20 (marble chips poured into an inlay: treads filling, bars growing), treads 17 (treads set, a soft
  brass tap on each nosing), paper 11 (a slip laid and pressed flat), brass 8 (a rate line's step, a strip, a ring segment), steps 6
  (soft chappal steps on terrazzo down the flight at each turn and from 6F to U6), chalk 6 (the U payoffs on the notice board), key
  5 (a key turning as each J numeral lights), tile 5, latch 4 (5B's doorways), untie 3 / cover 3 (the tied files A, B, C opened),
  tin 1 (the steel dabba). The hook (line 1) is the voice alone; restraint as L036-L040 (one of a kind per gap, 0.12 s between hits,
  no small tick on a line's first word, a run of treads / chips / tiles never runs into a line's first word, IV's 50-year stair of
  lines 55-58 sparser and softer); hits nudged into the gaps between words; soft touches under words turned down; no marker stroke
  under a word; no cash-register ding, no siren or alarm on the rate rises, no lift bell, no sting.
- Score (`make_score.py`, made in code): **"a stairwell at night": a soft flugelhorn-like line (additive brass harmonics with a
  formant near 900 Hz, a breathy noise, a scoop into each note, a late vibrato, under 2 kHz), a round electric-bass-like pulse on the
  downbeats, soft hollow guitar-like chord swells (plucked partials with a volume swell, no attack) and a quiet clock-like woodblock
  tick (one a beat: one EMI a month), in D major at 76 bpm**: I clear and measured (D - A/C# - Bm7 - Gmaj7, the tick), II (Gmaj7 -
  D/F# - Em7 - A7sus4; the flugelhorn from line 33), III steady (D - Bm7 - G - A, two swells a bar, the tick), **IV turns to B minor
  with a slower pulse** (Bm - G - Em7 - F#sus4, the bass on 1 only, softer swells, no tick; lines 55-58 held LEVEL: the flugelhorn
  alone, no new chord, the pre-duck held; `mix_final.py`'s steady duck key), V relieved (D - G/D - A/C# - D), VI calm and practical
  (Gmaj7 - A - F#m7 - Bm7; the flugelhorn for the habits); turns: a guitar swell under each payoff and the next chapter's root on the
  bass; the finale: Gmaj7 under the lift-off, Em9 on "Fifty", A7sus4 on "One", Gmaj7 on "Between", **Dmaj9 on "early"** (448.93 s):
  a slow swell up the chord, a low D, the flugelhorn's A, 4 dB lower after the voice, faded with the picture. Low-passed at 3.2
  kHz (energy above 4 kHz 2.5e-7 of the total); 8 dB pre-duck, −20 dB above 650 Hz under every word, soft words −12 dB, no new chord
  in the 0.45 s before a line. Not L025-L040's instruments, keys or tempi (the brief's example followed).
- Mix (`mix_final.py`: the skill's mix_soundtrack.py imported unedited, limiter at 0.72, the steady duck key over lines 55-58;
  `--music audio/score.wav --music-db -6 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4`) ->
  **−15.0 LUFS integrated, true peak −1.9 dBTP, LRA 2.6**. Per word (`word_mask35.py`, voice vs score + effects in 1-4 kHz, read
  through ffmpeg): **0 of 1,413 words under 8 dB**, 13 under 10 dB; the ducked score alone never comes within 26 dB of a word.
- Whisper medium.en (beam 5; soundfile -> numpy) on the final mix, line by line (`mix_check35.py`,
  `scratchpad/L041/s4/mix_check.json`): mean 0.926 (the scorer counts "E M I" / "EMI", number formats and "installments" as
  misses), 53 of 94 lines at 0.97 or more; **every line hears the same in the mix as in the bare voice except 5 and 52**: 5 "the
  other 54 Lac" (the bare voice "$54,000,000": Whisper's lakh blind spot, not masking) and 52 "and EMI" for "an EMI" (no cue under
  "an"; every word keeps 8+ dB: decoding noise). The lines STATE asked for, on the final mix: **56** "1.78 core rupees" (= the bare
  voice: Whisper's crore blind spot; the captions read "₹1.78 crore"), **85** "Section 123's shared 1.5 lakh, formerly Section 80C"
  (exact), **87** "34.92 lakh rupees" (medium drops "crore", = the bare voice, as stage 1 found; the captions read "₹34.92 lakh
  crore"), **94** "every rupee paid early" (exact). No word is masked by the effects or the score.

### Continuity pass
- On the render (`out/review_sheet24.jpg`, `out/review_stations.jpg`, `out/review_six.jpg`, `out/review_turns.jpg`,
  `out/review_end.jpg`, `out/landcheck_ch06.jpg`): the three open questions are answered the same way (a NEW tied file, untied on
  the answer, ringed, the answer under it or on its page: A in 1F, B in 4C, C in 6B), 3F's tied C hands over to 6B, 1B's three stay
  tied until they open in the whole-world view; 1F's stair returns in 6B (retinted, 39 added; wider), 3B's benchmark / spread and
  month ring in 6E, 3F / 5F's wider tread / more treads in 6F, 4E's quarterly statement in 6F, 5C's ₹5 lakh block in 6F, 1A's two
  bars in the finale; the step lines keep 3C's style (from 0, dated levels, jumps drawn at once); every U payoff and J numeral reads
  (U1-U6 fully chalked while the camera rests; J2-J6 lit). Chapters 1-5 needed no change. U2 and U4 keep stage 1's drafts, U3 / U5
  the overrides, U6 stage 1's draft.
- The cut: `camcmp39.py` (camera and focus identical for frames 9,900-10,514 with the placeholder chapter 6 and the real one) and
  `pixcmp39.py` (frames 300, 5,000, 10,400, 10,514 pixel-identical), so chapters 1-5 were rendered while chapter 6 was built.

### Render and review
- `render_final.py` (detached with `nohup setsid`): 30 chunks of ~450-460 frames, a fixed cut at frame 10,515 (350.5 s, the 5 -> 6
  turn's mid-point), 1920x1080, crf 18. Chapters 1-5's 23 chunks in 2,338 s on 3 workers (while chapter 6 was built); the 7 chunks
  of chapter 6 and the finale in 636 s; after the review two of them (c023, c025) re-rendered (290 s on 2 workers); joined
  losslessly and muxed with `audio/mix.m4a` -> **`out/final.mp4`: 13,739 frames, 457.97 s (7:38.0), 1920x1080, 30 fps, 1.27 GB**.
- Reviewed on the render: 24 evenly spaced frames, the stations the brief named (1A, 1B, 1D, 1F, 2A, 2B, 2D, 3C, 3D, 4A, 4B, 4C, 4D,
  5A, 5C, 5D), 6A-6F at two moments each, every turn (U1-U5, J2-J6, U6, the lift-off, the landing), the landings of VI and the
  finale (−1.25 POINTS, 6.00%, +75 BP, +39 EMIs, +₹16.6 LAKH, +₹2,321, +₹5.3 LAKH, MORE THAN 3×, ₹2 LAKH, ₹4.21 LAKH, ≈ 2.1×, ₹1.5
  LAKH, ₹34.92, ABOUT 15 CELLS, ₹54.1 LAKH, ₹50 LAKH, ₹1.04 CRORE: "?" or nothing before the word, the figure at once, nothing
  between) and the end window (12 frames 442.0-457.7 s). **End screen measured** (`endcheck35.py`, the right 40 %, full height,
  every 0.5 s from 441.973 s on `out/final.mp4`): only the dark: the largest local edge 5.8 luminance levels (grain; type gives
  100+), mean luminance 7.3.
- Found and fixed on the render (c023, c025 re-rendered): **6.00% landed on "twenty-six"** (W(77, "six") is a substring match:
  1.3 s early) and **₹2 LAKH on "twenty-two"** (W(83, "two")): both now `nth=1`, checked on the re-render (358.08 s "?.??%",
  358.24 s 6.00%; 390.38 s "₹? LAKH", 390.54 s ₹2 LAKH). Found and fixed during the build (dev probes and 1080p stills, before the
  render): 6A's line names drawn over their lines (moved to 2026, where both lines are flat), the axis label against the EBLR line,
  the card label past the 5 % margin (the chart narrowed); 6B's "?" figures floating beside empty bars (the bar figures now appear
  on their words), the C answer landing as the camera left (the answer now opens on "three times" and the camera holds 6B 0.4 s
  longer), the file's cover lifting over the tread's labels (`AnswerFile`: the cover fades out, the answer is written on its page),
  the file's question at 19.4 px caps (64), C · ANSWERED under its ring; 6C's labels overlapping (FORMERLY 24(b) vs YEAR-1
  INTEREST; ₹2 LAKH under the cap line; ≈ 2.1× THE CAP · COMPUTED into SECTION 202; the principal's label under SCHEDULE XV ITEMS;
  the struck niches over their text): a smaller scale and a new layout; 6E's honesty lines doubling the frame's own line at the top
  right (moved to the bottom right), the KFS rows at 19.8 px caps (64), the term labels crowded; 6F's SHORTER LOAN? past the margin;
  the finale's levers not fitting (22 px caps, the row starting a little before the bars), the closing third row at 19.8 px (split
  on two lines); make_beats: "₹34.92 LAKH CRORE" typed as one string (figure and unit split); rule441: F.SRC_TAX during line 82
  (shown from its end).
- Captions: `burn_captions_end.py` (the skill's highlighter style, imported unedited; end-screen chunks centred under the stairwell
  at 30 % and kept left of 58 %; a figure never split from its unit (₹4.21 / lakh, lakh / crore); names never split: Key Facts
  Statement, Income-tax Act, section 22 / 123's / 202 / 80C, basis points, tax year, self-occupied home, bank credit, quarterly
  statement, EMIs left, 30 September) -> **`out/final_captions.mp4`** (1.10 GB, 13,739 frames, 689 s on 3 workers; the burner's parts in `out/burn` deleted); `out/captions.srt` (218 cues;
  text from script.json: EMI, EBLR, RBI, SBI, NBFCs, Key Facts Statement, Income-tax Act, 24(b), 80C, section 123 / 202, ₹43,391,
  ₹1.04 crore, ₹16.6 lakh, ₹5.3 lakh, ₹2,321, ₹34.92 lakh crore, 8.5%, 75 basis points, whatever Whisper hears; line 91's text
  says "EMIs left" where the voice says "instalments", as the frozen script has it). `tools/noise_scan.py out/final_captions.mp4`:
  **0 / 1831** (and 0 / 1831 on `output/L041_home_loan.mp4`). Reviewed: `out/review_captions.jpg` (EMI, lakh / crore, ₹34.92
  lakh crore, Key Facts Statement spelled right; the end-screen chunks centred under the stairwell, left of 58 %).

### Thumbnail and pipeline
- Compared at 540 px wide (`scratchpad/L041/s4/thumb/cmp540.png`): (a) 1A's hook at 20.8 and **21.3 s** (everything landed and
  still: WHY DOES ₹50 LAKH / COST ₹1.04 CRORE?, the ₹50 LAKH and ₹1.04 CRORE bars on one scale, the red-oxide ₹54.1 LAKH INTEREST
  block, ₹54.1 LAKH > ₹50 LAKH, the ₹43,391 tread; no "?", the ILLUSTRATION · COMPUTED line readable); (b) 1B's PAID ₹52.1 LAKH vs
  STILL OWED ₹35.0 LAKH (29.2 s: the figures small, the tied files dominate) and 1D's 82% INTEREST (68.5 s: clear but not the
  title's promise). `tools/film_thumb.py` takes a long film's frame as is (time only: no tighter framing). **Chosen: (a) at
  `thumb_t` 21.3 s**: the title's own question in big type and the contrast it promises (₹50 lakh vs ₹1.04 crore, the interest
  block bigger than the loan); no person, no logo, no bank name.
- `python3 tools/film_spec.py films/L041_home_loan` -> `pipeline/specs/L041_home_loan.json`, `output/L041_home_loan.mp4`
  (re-encoded crf 21 from the captioned master: 632 MB, 13,739 frames; noise_scan 0 / 1831), `output/L041_home_loan_thumb.png`
  (1324 x 745, 1.64 MB < 2 MB; looked at, at 540 px: no "?", nothing mid-move), `output/L041_home_loan_chapters.txt`: **17
  chapters, the first at 0:00, the shortest 12 s**: 0:00 Why ₹50 lakh costs ₹1.04 crore · 0:30 Three questions · 0:43 Inside one
  EMI · 0:55 EMI 1, EMI 2 and year one · 1:21 240 EMIs: when principal wins · 1:44 The tenure trade: 20, 25 or 30 years · 2:23 The
  RBI's cap on borrowing · 2:46 Who moves your rate: repo and EBLR · 3:20 What one rate step does · 3:46 The tenure-creep trap ·
  4:23 The RBI's 2023 reset rules · 4:57 Paying early: the rules · 5:18 One ₹5 lakh part-prepayment · 5:51 2025-26: one rise, two
  prices · 6:19 Tax: sections 22, 123 and 202 · 6:50 Scale, then habits (not advice) · 7:22 Back to ₹50 lakh and ₹1.04 crore
  (meta.json's titles unchanged: plain and searchable).
- meta.json's description: the dated line re-worded so it stays true on and after the air date ("Rates and tax rules change: the
  repo rate shown is as of December 2026 and the tax rules are for the tax year 2026-27."; the channel adds a dated update line
  after the 5 Feb decision); every other item kept (the ILLUSTRATION and its assumptions, the computed-figures note, the dated
  figures with their sources, SBI as data only, short sources with dates, "For education only. Not financial advice. No lender is
  recommended.", the hashtags). Measured as `pipeline/upload.py` `build_body(spec, chapters=<chapters.txt>, privacy="private",
  publish_at="2027-02-08T18:00:00Z")` builds it (run from `pipeline/`; `scratchpad/L041/s4/description_final.txt`; P02's scene
  pointed at the film's credit pair for the measurement, see "Unsure (stage 4)"): **3,537 bytes** (under the 4,700 asked; limit
  5,000), both photo credits at full level; the localized ones 3,842-4,202 bytes (hi the longest).
- Disk: the 720p drafts `out/draft_ch0*.mp4` deleted at the start; the render chunks deleted once `out/final.mp4` and
  `out/final_captions.mp4` existed and were reviewed (`out/final_chunks.json` keeps the plan; `render_final.py` re-renders all 30
  to join again). Kept: `out/final.mp4`, `out/final_captions.mp4`, `out/captions.srt` and the small review files
  (`out/contact_ch06.jpg`, `out/contact_ch07.jpg`, `out/review_*.jpg`, `out/landcheck_ch06.jpg`). No job left running.

### Unsure (stage 4)
- **The upload's photo credits**: `tools/film_spec.py` writes the spec's photo scenes as `assets/photos/<asset>.jpg`; the repo's
  `assets/photos/` holds `rbi_mumbai_hq_2024.json` (P01) but NOT `housing_unit_construction.json` (P02's credit pair sits beside the
  photo in the film: `films/L041_home_loan/assets/photos/P02_housing_unit_construction.{jpg,json}`). `pipeline/upload.py` would
  stop ("Photo ... has no credit file") until the owner copies that pair to `assets/photos/housing_unit_construction.{jpg,json}`
  (stage 1 left it to the owner; this stage touched nothing outside the film folder, `output/` and the spec). The description was
  measured with a temporary spec whose P02 scene points at the film's copy (the same credit text).
- **6A's SBI lines are screen-only** (the voice of lines 76-77 names no bank): SBI'S EBLR 8.65% and the card range appear with their
  date after "six"; the EBLR steps follow the repo's 0.18 s later (a picture of "6-11 days later", labelled COMPUTED, 2023-26 only).
- **6B's wider treads** (EMI raised, to scale: 52 -> 55 px) are barely visible on the stair; the unit tread (+₹2,321 green) carries
  it. The keep-the-EMI stair's last tread is drawn at 0.26 of a tread (the 279th EMI's true part).
- **6C**: "₹30,000 IF THE CONDITIONS ARE NOT MET" is the brief's wording (the Act: ₹30,000 "in any other case", i.e. when the home is
  not bought or built within five years of the end of the tax year of borrowing, with the lender's certificate). The year-1
  principal (₹99,511) is chapter I's figure, shown inside the shared ₹1.5 lakh niche (true to scale) with no rupee saving implied.
- **The finale's callback is above the stairwell** (horizontal bars, not 1A's vertical ones: the band above the world is short);
  1A itself is ringed in the world on "Fifty". The levers' icons are small (32 px); their words carry them.
- Whisper on line 52 heard "and EMI" in the mix and "an EMI" in the bare voice (no cue under the word, 8+ dB margin): left as is.
- U2 and U4 keep stage 1's payoff drafts; U6 keeps stage 1's draft ("KEEP THE EMI OR RAISE IT / ASK WHICH ONE MOVED").

## Done (stage 3, 1 Jan 2027 UTC)

- `chapters/ch04.py` and `chapters/ch05.py` (below); hero / typed of lines 52-75 (`heroes41_s3.py`, the typed strings built from
  facts.py; make_beats **0 warnings**; id / text / spoken / gap_after of all 94 lines asserted unchanged against
  `script_voiced.json`; fact_notes untouched; only `hero` / `typed` of lines 52-75 changed; the frozen voice files' md5s re-checked
  OK against `tools/long_film/L041/voice_hash.txt`; narration.m4a md5 19445c690a22781f507c03c2e68db6b8).
- **facts.py: a STAGE-3 BLOCK** (`insert_block41_s3.py` + `facts/stage3_block.py`, between `# >>> STAGE-3 BLOCK BEGIN` / `# <<<
  STAGE-3 BLOCK END`, above the "later stages" line; the script asserts everything outside the block, the STAGE-2 block included,
  equals stage 2's md5 b131cadb...). **md5 of facts.py after stage 3: ef4c13ad35cb7d6aeeda1398d5801cd2** (= stage 4's protected base). The block
  holds every on-screen string of IV-V, computed and asserted: `SHOCK_PCT_A` / `SHOCK_PCT_B` (6.75% / 9.25%), `S4_RISE` (+2.5
  POINTS; asserted = the 2022-23 repo and SBI EBLR rise), `SHOCK_SHARES` (the 599 EMIs' interest shares: 6.75% for 12 EMIs, then
  9.25% with the EMI kept), `S4A_*` (₹38,018; EMI 1 ₹28,125 + ₹9,893; EMI 13 ₹37,598, ₹420 OFF THE LOAN (= ₹38,018 − ₹37,598 as
  shown), 98.9% INTEREST · COMPUTED; the back-pointer to III), `S4B_*` (rows of 10 flights; YEAR 20 · THE PLANNED END; 599 EMIs;
  49 YEARS 11 MONTHS; TO KEEP THE 20-YEAR END DATE: EMI ₹45,498 (+20%) · COMPUTED; ₹41.2 LAKH vs ₹1.78 CRORE; ABOVE 9.35%;
  NEGATIVE AMORTISATION: THE RBI'S 2023 RULES FORBID IT; `S4B_SHOCK` = F.ASSUME_SHOCK on two lines), `S4C_*` (the 10 Aug 2023
  sentence in 7 lines, each `_q()`-checked, joined = `RBI_QUOTES["2023 statement"]`; THE RBI · 10 AUG 2023; STATEMENT ON
  DEVELOPMENTAL AND REGULATORY POLICIES · ITEM 3), `ANSWER_B`, `S4D_*` (CIRCULAR 18 AUG 2023 · EXISTING AND NEW LOANS BY 31 DEC
  2023; the rules re-worded), `S4E_*` (the quarterly statement's contents in the RBI's words; "shall provide the option" / "may, at
  its option, provide a choice", `_q()`-checked; SINCE 1 OCT 2025: AT THE LENDER'S OPTION), `S4F_*`, `S5A_*` (the three dated slips
  from PREPAY_RULE; the 7 May 2014 sentence in 4 lines = `RBI_QUOTES["prepay 2014"]`), `S5B_*` (2 JUL 2025; FROM 1 JAN 2026; the four
  lenders; the rule; source of funds, lock-in, fixed rate), `PP_SHARES_KEEP_EMI` / `PP_SHARES_KEEP_END` (the treads' new interest
  shares after the ₹5 lakh), `S5C_*` (AFTER EMI 60; ₹44.06 LAKH OWED; ₹5 LAKH; −36 EMIs; LAST EMI: NO. 204 · IN YEAR 17; −₹10.7
  LAKH; `S5C_INT1` ₹43.4 lakh asserted, not shown), `BAL_ORIG` / `BAL_KEEP_EMI` / `BAL_KEEP_END` (the three balance curves, month by
  month; always below the original after EMI 60), `S5D_*` (−₹4,924; ₹43,391 TO ₹38,467 · FROM EMI 61; −₹3.9 LAKH; axis ticks from
  0), `S5E_*`, `S5F_*`, and **`PAYOFF_OVERRIDE`** = {3: (stage 2's), 5: (CLOSED · V · PAYING EARLY / NO CHARGE: FLOATING-RATE,
  INDIVIDUAL, NON-BUSINESS / A SHORTER LOAN, OR A SMALLER EMI)} (U4 keeps stage 1's draft). No number typed by hand in the chapters
  (axis ticks, row labels and dates come from the block).
- `items.py`: new items at the END (the docstring lists them): `StairRow` (FlightRow + `dim` / `ghost_t` / `walk` / `retint` / `lift`
  / `narrow`), `OverTread` (a tread all interest whose interest spills past its end; `stop_t` a green stop bar), `BalanceChart`,
  `Doorway`, `FormCard` (rows may be `(text, False)`: a second line without a bar), `Dabba`, `ChipBlock`. Earlier items unchanged.
- `chapters/ch01.py`: three lines appended at the end of `build()` retime U1 as ch02-ch05 retime their boards (`ctx.marks[1].t_in =
  E(26) - 0.20`, `.dur = 0.40`, `.tack.t_in = E(26) + 0.55`). Nothing else in chapter I changed (checked: 1080p / 720p stills at
  101.6-102.9 s: the board is fully chalked from 102.1 s and reads until the camera leaves at 102.63 s).
- `photos.json` `recreations`: R4, R4B, R5 added; `credits.md` updated.
- Helper scripts: `insert_block41_s3.py`, `heroes41_s3.py`, `facts/stage3_block.py` (scratchpad and `tools/long_film/L041/`, README
  updated).

### What chapter 4 contains (`chapters/ch04.py`, IV · THE TENURE-CREEP TRAP, row 4, y 9,000, running LEFT, 4A at x 27,000 ... 4F at 0)

- **4A (52-54) THE 2022–23 RISE, ON ONE LOAN** (ghost until "illustration"; `F.ASSUME_SHOCK` under it from arrival; ₹50 LAKH · 20
  YEARS lands on "years"): left, the rate as steps on a % axis FROM 0 (0/5/10%, EMIs 1-24, YEAR 1 / YEAR 2): 6.75% for EMIs 1-12 on
  "six"; +2.5 POINTS bracketed on "two" and THE SAME RISE AS THE REPO AND SBI'S EBLR, 2022–23 (CHAPTER III) on "same" (a pointer
  back, not a re-drawn repo path); the jump to 9.25% FROM EMI 13 on "nine" (drawn at once). Right, two treads the same width (the
  EMI, kept; ₹38,018 on "thirty-eight", "?" before): EMI 1 · 6.75% fills two-tone (₹28,125 interest + ₹9,893); EMI 13 · 9.25% fills
  almost all red-oxide on "thirty-seven" (₹37,598 on it; ₹420 OFF THE LOAN on "next" with a green tick at the white sliver; 98.9%
  INTEREST · COMPUTED on "interest"); 1 TREAD = 1 EMI · 12 TREADS = 1 YEAR · TREAD WIDTH = THE EMI, TO SCALE.
- **4B (55-58) SAME EMI · THE STAIR KEEPS GOING** (chapter IV's revealing move): the stair as rows of 10 flights (Y1–10 ... Y41–50),
  true two-tone shares of the 599 EMIs; the camera arrives pushed in (zoom 1.35) on the first 20 years, laid, with the brass dashed
  YEAR 20 · THE PLANNED END and 30 years of empty slots below; on "runs" rows 3-5 are laid one after another, each darker (further
  down the well), as the camera pulls back to the whole station; 599 EMIs on "ninety-nine", 49 YEARS 11 MONTHS on "fifty" (the voice
  says "about fifty years"), TO KEEP THE 20-YEAR END DATE: EMI ₹45,498 (+20%) · COMPUTED at the line's end. Line 56: INTEREST · ONE
  SCALE · ₹ LAKH (1 lakh = 5 px): two red-oxide columns rise just before their words: ₹1.78 CRORE (9.25% · EMI KEPT) on "one", ₹41.2
  LAKH (IF 6.75% STAYED) on "forty-one". Line 57: ABOVE 9.35% on "nine"; a tread fills ALL red-oxide and its interest spills past
  its end as a dashed red-oxide overflow with an arrowhead on "cover" (INTEREST > EMI · IT NEVER ENDS); NEGATIVE AMORTISATION: THE
  RBI'S 2023 RULES FORBID IT on "interest". Line 58: the 30 extra years turn to pale dashed outlines on "arithmetic" and the
  ILLUSTRATION · ARITHMETIC ONLY / LENDERS CAP TENURE BY POLICY label (F.ASSUME_SHOCK, top right since arrival) gets a green bar.
- **4C (59-60) WHAT THE RBI FOUND**: R4, the RBI's sentence of 10 Aug 2023 on a RECREATION card (header THE RBI · 10 AUG 2023, 7
  lines of Tiro 74, no emblem, no letterhead, no official named; STATEMENT ON DEVELOPMENTAL AND REGULATORY POLICIES · ITEM 3 under
  it), marked on "several", "elongation", "Without", "consent"; right, **answer B**: a NEW `TiedFile(..., "B", LOOPS["B"], lit_t=tC,
  open_t=W(60, "consent"))` (1B's question on its slip: THE STRETCH / 20 YEARS INTO 50? / OPENED IN IV) is untied on "consent" and
  ringed green; B · ANSWERED, THE EMI WAS KEPT, / SO THE TENURE STRETCHED on "borrowers". 1B's three files stay tied.
- **4D (61-62) THE RBI'S 2023 RESET RULES** (ghost until "rules"): CIRCULAR 18 AUG 2023 · EXISTING AND NEW LOANS BY 31 DEC 2023 on
  "end"; EMI-BASED FLOATING-RATE LOANS · BANKS, CO-OP BANKS, NBFCs, HFCs; two slips laid out pale, lit one by one: AT SANCTION /
  HOW A RATE CHANGE CAN MOVE / THE EMI, THE TENURE, OR BOTH on "sanction"; ANY INCREASE / TOLD TO THE BORROWER / IMMEDIATELY on
  "increase"; AT A RESET, THE BORROWER CHOOSES (on "choose"): four tread pictures lit on their words: A BIGGER EMI (a tread widens,
  "higher"), MORE EMIs (a flight added, "longer"), SOME OF EACH (a little of both, "mix"), PREPAY, PART OR FULL, ANY TIME (18 treads
  lift out, "prepay"). All re-worded (rule 5).
- **4E (63-64)**: left, 4B's all-red tread returns with its overflow; a green stop bar drops on "amortisation" and cuts it off
  (NEVER A GROWING BALANCE / A LONGER LOAN MAY NOT LEAVE / THE EMI BELOW THE INTEREST, lit then); middle, a generic drawn
  quarterly statement (EVERY QUARTER, IN WRITING; rows in the RBI's words: PRINCIPAL AND INTEREST RECOVERED TILL DATE, EMI AMOUNT,
  NUMBER OF EMIs LEFT (marked green on "instalments"), ANNUALIZED RATE OF INTEREST / ANNUAL PERCENTAGE RATE (APR); grey bars where
  values go; WHAT IT MUST SHOW · RBI · 18 AUG 2023 and ILLUSTRATION · A GENERIC FORM, NO REAL LOAN); right, FIXED-RATE SWITCH? (on
  "switch"): R4B, RBI · FROM 1 OCT 2025 on a RECREATION card: "shall provide the option" struck through on "Since", "may, at its
  option, / provide a choice" marked on "only"; SINCE 1 OCT 2025: / AT THE LENDER'S OPTION (never "your bank must").
- **4F (65) FEWER TREADS?**: the example's 240 treads (THE EXAMPLE · 240 TREADS · 8.5%); on "race" the last 36 rise out and a green
  arrow points back along the stair (the question V answers); NEXT: V · PAYING EARLY on "other" and the green arrow out LEFT on
  "way"; Veil at E(65) + 0.1; U4 chalked early (stage 1's draft: CLOSED · IV · THE TENURE-CREEP TRAP / A KEPT EMI CAN STRETCH THE
  LOAN / SINCE 2023: BE TOLD, AND CHOOSE). Then scene.py's turn to J5.

### What chapter 5 contains (`chapters/ch05.py`, V · PAYING EARLY, row 5, y 12,000, running RIGHT, 5A at x 0 ... 5F at 27,000)

- **5A (66-67) PRE-PAYMENT CHARGES · THE RULES, DATED** (ghost until "rules"): a brass rail with three dated slips laid out pale and
  lit on their words: 5 JUN 2012 · BANKS / NO PRE-PAYMENT PENALTY / ON HOME LOANS AT A / FLOATING INTEREST RATE on "barred"; 7 MAY
  2014 · BANKS / ALL FLOATING-RATE / TERM LOANS TO / INDIVIDUAL BORROWERS on "later"; 2 AUG 2019 · CLARIFIED / PURPOSES OTHER / THAN
  BUSINESS, WITH OR / WITHOUT CO-OBLIGANTS on "business" (a green dot on the rail at each); R5, the 7 May 2014 sentence on a
  RECREATION card (RBI · CIRCULAR · 7 MAY 2014), marked on "every" and "individuals"; a small stair whose last 18 treads lift out on
  "prepaying" (FLOATING RATE, / PAID EARLY: / NO PENALTY). The voice says no year: the dates are on screen only.
- **5B (68-69) 2 JUL 2025 · THE RBI'S PRE-PAYMENT DIRECTIONS** (ghost until "Directions"; LOANS SANCTIONED OR RENEWED FROM 1 JAN 2026
  lit on "loans"; NOT PAYMENTS BANKS · NBFCs INCL. HFCs): four flats' doorways on the landing (granite threshold, coir mat, a cream
  nameplate) lit on their words: COMMERCIAL BANKS ("banks"), CO-OP BANKS ("co-operative"), NBFCs ("N B F"), HFCs ("housing"); one
  green brass strip joins all four on "one" (THE SAME RULE · ALL FOUR); the rule on a slip on "rule": FLOATING RATE · INDIVIDUALS ·
  NON-BUSINESS / NO PRE-PAYMENT CHARGE; line 69: WHATEVER THE SOURCE OF FUNDS ("source"), NO MINIMUM LOCK-IN ("lock"), FIXED RATE: /
  AS PER THE LENDER'S APPROVED POLICY ("Fixed").
- **5C (70-72) THE RACE IN REVERSE** (chapter V's revealing move; ILLUSTRATION · ₹50 LAKH · 20 YEARS · 8.5% FLOATING · COMPUTED):
  1F's stair returns (240 treads, 20 flights, true shares); the camera arrives pushed in (zoom 1.35) on EMI 60: the first 60
  treads washed green and a green line after flight 5 on "sixtieth" (AFTER EMI 60), ₹44.06 LAKH OWED on "forty-four" ("?" before);
  a ₹5 LAKH block of white chips slides up on "paid" (EXTRA · IN ONE PAYMENT), a green arrow into the stair, and every later tread
  turns less red (its interest share drops at once: `retint` with `PP_SHARES_KEEP_EMI`); on "ends" the camera pulls back as the last
  36 treads (flights 18-20) rise out and fade, dashed outlines staying (−36 EMIs on "thirty-six"); a green line after flight 17 and
  LAST EMI: NO. 204 · IN YEAR 17 on "three" (the voice: "three years sooner"); SAME EMI · ₹43,391 lit on "Keep". Line 72: TOTAL
  INTEREST · ONE SCALE · ₹ LAKH (chapter I's 1 lakh = 11 px): the ₹54.1 LAKH · WITHOUT IT red-oxide column shrinks on "ten", a dashed
  outline of its old height and a green bracket stay, −₹10.7 LAKH / OF INTEREST · COMPUTED on "ten".
- **5D (73) SAME END DATE · A SMALLER EMI** (ghost until "end"): a smaller 240-tread stair (the keep-the-end-date shares, EMI 60
  marked, ₹5 LAKH PAID IN AFTER EMI 60): every tread after EMI 60 narrows on "drops" (dashed slivers: TREAD WIDTH = THE EMI); the
  unit tread (₹43,391, to scale) narrows on "drops", its label swaps to ₹38,467 on "four" with −₹4,924 and ₹43,391 TO ₹38,467 · FROM
  EMI 61; three balance curves on OWED · ₹ LAKH · FROM 0 (EMI 60 / 204 / 240): ORIGINAL (dashed), SAME EMI · −₹10.7 LAKH (brass, from
  arrival: 5C's result), SAME END DATE (green, drawn on "end"); the ₹5 lakh drop at EMI 60 is a vertical drawn at once; −₹3.9 LAKH /
  OF INTEREST · COMPUTED on "three".
- **5E (74) A TRADE-OFF · NOT ADVICE** (ILLUSTRATION · THE SAME ₹5 LAKH): the ₹5 LAKH block and three green arrows to three places, each
  lit on its word: PAY DOWN THE LOAN? (treads lifting out, "Spare"), EMERGENCY FUND? (a steel dabba, "emergency"), COSTLIER DEBT? (a
  block of red-oxide chips, "costlier"). Never an instruction.
- **5F (75) THE NEXT CHOICE** (ghost until "Another"): CHOICE 1 · PAY EARLY (a stair with treads lifted out); CHOICE 2 · AT EVERY RATE
  MOVE: II's floating tread (two-tone, EMI 1) rocks from "moves", green arrows to WIDER TREAD? and MORE TREADS?; NEXT: VI · ONE RISE,
  TWO PRICES on "moves" and the green arrow out RIGHT; Veil at E(75) + 0.1; U5 chalked early (the override above). Then scene.py's
  turn to J6 and chapter 6's placeholder.

### Checked (stage 3; final code, final timing, words.json)

- `out/contact_ch04.jpg` and `out/contact_ch05.jpg` (a still per line plus extras at the 4B / 5C push-ins and pull-backs and the U4 /
  U5 boards); `out/strips_ch04.jpg` (III -> U3 -> J4 -> 4A, every station move, the 4B reveal, IV -> U4 -> J5 -> 5A) and
  `out/strips_ch05.jpg` (every move, the 5C reveal, V -> U5 -> J6 -> the VI placeholder): the joins are clean; mid-whip frames show
  the bucket, the tulsi pot, the shoe rack or the doormats. `out/contact_custom.jpg`: U1-U5 at the turns (each fully chalked while
  the camera rests). 1080p landing crops (scratchpad/L041/land_ch04.jpg, land_ch05.jpg, land_5d.jpg) before / at / after ₹38,018,
  9.25%, ₹37,598, 599 EMIs, ₹1.78 CRORE, ABOVE 9.35%, ₹44.06 LAKH, ₹5 LAKH, −36 EMIs, −₹10.7 LAKH, −₹4,924 / ₹38,467, −₹3.9 LAKH: "?"
  (or nothing) before the word, the figure at once, no in-between value, no label beside a wrong figure (5D's tread label swaps with
  the width). 1080p stills of 4B (262.2 s) and 5D (339.8 s). The 720p drafts with the voice **`out/draft_ch04.mp4`** (223.6-297.4 s)
  and **`out/draft_ch05.mp4`** (294.6-351.6 s), frames pulled at 56 hit words (`out/draft_ch04_frames.jpg`,
  `out/draft_ch05_frames.jpg`): every figure lands on its word.
- `checks41.py films/L041_home_loan 0 351.5 0.25`: **0 findings** (chapters I-III unchanged too). `rule441.py films/L041_home_loan
  1 75`: only line 43's, 59's and 60's quotes on their RECREATION cards (the accepted exception). `make_beats.py`: **0 warnings**.
  `facts.py`: every assert passes. Voice md5s OK. `scene.py` unchanged (md5 d9f2032c...); ch02 / ch03 unchanged.
- Fixed after the passes: 4A's EMI label sat under the ASSUME line (moved beside the figure); 4B's red tread and ABOVE ?.??% showed in
  the push-in (they arrive after line 56); 4B's row labels touched the flights (the stair moved right); 4C's lower right was empty for
  line 59 (the file lower, the answer under it); 4D's scope line touched AT A RESET ... (the choices moved right and down, larger
  pictures); 4E's slip sub shrank to 17.5 px (re-worded, wider), its card header and footer overflowed (a shorter header, a wider
  card), the form's last row ran past the card (split into two rows) and its stop bar dropped mid-whip (now on "amortisation"); 5A's
  slip subs shrank to 16-19 px (three shorter lines each); 5C's ₹5 LAKH block passed over its sub as it slid in (the sub after), its
  interest column labels were cut by the push-in frame (they arrive after the pull-back), its heading sat at the 7 % line in the
  push-in (re-aimed); 5C's labels crowded on the right (the interest column moved to the middle); 5D's EMI 204 / EMI 240 ticks
  collided (aligned apart) and its tread kept ₹43,391 after narrowing (the label swaps to ₹38,467 on "four"); the EMI 13 tread fill
  was slow (₹37,598 sat on grey for 0.3 s: faster now). The first ch04 draft predated the 4E stop-bar fix; the draft was re-rendered
  after it and its frame sheet re-pulled (the stop bar on "amortisation" checked at 284.5 s).

### Unsure (stage 3)

- **Line 58 and F.ASSUME_SHOCK**: the CARE rule puts "ILLUSTRATION · ARITHMETIC ONLY · LENDERS CAP TENURE BY POLICY" on screen with
  the 2022-23 figures, and line 58's voice says nearly the same ("It is arithmetic only: lenders cap tenures by their own policy").
  4A shows the label on one line (line 58 is not spoken there); 4B shows it on two lines (ILLUSTRATION · ARITHMETIC ONLY / LENDERS CAP
  TENURE BY POLICY) from arrival, so rule441 finds no 3-word run ("tenure" vs "tenures"), and line 58's picture is the 30 extra years
  turning to dashed outlines. It is still the one place where the honesty label echoes the voice; stage 4 may keep it (the label is
  required) or reword the label's second line in its own block.
- **"Down the well"**: 4B shows the 50 years as five rows of flights going down the station, each darker (further down); the rows
  stop just above the railing, they do not cross it into the real well (that would put type under the caption band). It reads as a
  stair that keeps going down; a literal run past the railing was not built.
- **5D's stair narrowing** is small (88 -> 78 px a tread); the big unit tread carries it. 4F's 1.6-s line gives its station about a
  second of hold (the camera arrives 0.35 s after L(65)).
- **SBI named in IV** only as dated data in 4A's pointer back to III (THE SAME RISE AS THE REPO AND SBI'S EBLR, 2022–23 (CHAPTER III)).
- **The 2 Jul 2025 Directions' scope** on screen: COMMERCIAL BANKS, CO-OP BANKS, NBFCs, HFCs (NOT PAYMENTS BANKS · NBFCs INCL. HFCs);
  all-India financial institutions (also covered, per the research) are not named (the voice lists four). The rule slip says
  FLOATING RATE · INDIVIDUALS · NON-BUSINESS (PREPAY_RULE[3]); the research's quote of para 5(i) does not say "floating": the film
  follows PREPAY_RULE and the brief (fixed rate: the lender's policy).
- The 4E statement is a generic drawn form (ILLUSTRATION · A GENERIC FORM, NO REAL LOAN), listing the RBI's required contents in its
  words; not listed as a recreation (it reproduces no document).
- Both 720p drafts and their frame sheets show the final code (chapter 4's was re-rendered after the 4E fix).

## What stage 4 must know (from stage 3)

- **facts.py**: stage 3's protected base md5 is **ef4c13ad35cb7d6aeeda1398d5801cd2**. Add a STAGE-4 BLOCK the same way (`insert_block41_s4.py`:
  copy `insert_block41_s3.py`, set that md5, rename the markers to STAGE-4; the protected text is everything outside the STAGE-4
  markers, the STAGE-2 and STAGE-3 blocks included). Names already bound by stage 3 (scan before adding): `SHOCK_PCT_A`,
  `SHOCK_PCT_B`, `S4_RISE`, `SHOCK_SHARES`, `S4A_*` ... `S4F_*`, `S5A_*` ... `S5F_*`, `ANSWER_B`, `PP_SHARES_KEEP_EMI`,
  `PP_SHARES_KEEP_END`, `BAL_ORIG`, `BAL_KEEP_EMI`, `BAL_KEEP_END`, `_bal`, and **`PAYOFF_OVERRIDE`** (= {3: ..., 5: ...}): to override
  U4 or U6 keep both, e.g. `PAYOFF_OVERRIDE = {**PAYOFF_OVERRIDE, 6: (...)}` (integer keys: not `dict(..., **{6: ...})`).
- **Callbacks state**: A answered (1F), **B answered (4C: a NEW tied file B, untied on "consent")**; **C is still open**: 3F's new file
  C (still tied) handed it to IV; VI answers it (6B: keep the EMI +₹16.6 lakh vs raise it +₹5.3 lakh; a NEW `TiedFile(..., "C", [],
  open_t=...)`). 1B's three files stay tied (stage 4 may open them in the whole-world view). 1F's stair returned in 3D / 3E (added /
  cut treads), 4F (36 lifted as a question) and 5C (the ₹5 lakh: walked, re-tinted, 36 lifted out): VI's "keep the EMI: +39 treads"
  can use `StairRow(..., add=(t, 39))` (or `FlightRow`) and "raise it ₹2,321" a `KeyTread` with `ref=` (the green added part). 2F's
  floating tread returned in 5F. 4B's all-red tread (`OverTread`) and the 50-year rows are IV's; the ₹5 lakh `ChipBlock` is V's.
  The finale's three levers (rate, tenure, paying early) can reuse a rate step, a flight and a lifted run of treads.
- **Items to reuse** (stage 3): `StairRow` (`walk`, `retint`, `lift`, `narrow`, `dim`, `ghost_t`), `OverTread`, `BalanceChart` (VI could
  draw the keep-EMI vs raise-EMI balances), `Doorway`, `FormCard` (VI's KFS form R6 could be a `FormCard` with the template line in a
  row, or a `RecCard`), `Dabba`, `ChipBlock`. ch04 / ch05 keep the local helpers `land()` (with `q_from=` and `t_out=`), `vbracket()`,
  `hold()`, `lit()`, `txt()`.
- **Rows**: row 6 (y 15,000) travels LEFT from x 27,000; J6 shows VI · ONE RISE, TWO PRICES · TAX · SCALE · HABITS; 5F hands off with
  NEXT: VI · ONE RISE, TWO PRICES and the green arrow out RIGHT. The voice of VI starts in 2025 ("Rates fell in 2025").
- **Boards**: ch01-ch05 each retime their own U board at the end of `build()` (`ctx.marks[n].t_in = E(last) - 0.20`, `.dur = 0.40`,
  `.tack.t_in = E(last) + 0.55`), so every board is fully chalked as the camera lands (E + 0.5) and reads about a second. **U1 is
  fixed** (stage 3). Stage 4: do the same for U6 if the finale keeps the scene.py timing (or move the timing into scene.py for all
  six; then delete the per-chapter lines). The chalk's pencil cue now starts 0.2 s before each chapter's last line ends: the mix may
  shift it.
- **Patterns kept in stage 3**: figures land with `land(..., q_from=)` ("?" before), slips without spoken figures laid out pale
  (`SlipPale`), headings ghost until their word; labels that would be cut by a push-in frame arrive after the pull-back (4B, 5C);
  pictures (treads filling, narrowing, lifting; columns rising or shrinking; curves drawing) move, figures never roll; every loan
  figure sits with ILLUSTRATION / COMPUTED and its assumptions (F.ASSUME_SHOCK in IV, F.ASSUME_A in V).

## Done (stage 2, 1 Jan 2027 UTC)

- `chapters/ch02.py` and `chapters/ch03.py` (below); hero / typed of lines 27-51 (`heroes41_s2.py`, the typed strings built from
  facts.py; make_beats **0 warnings**; id / text / spoken / gap_after of all 94 lines asserted unchanged against
  `script_voiced.json`; fact_notes untouched; the frozen voice files' md5s re-checked OK against `tools/long_film/L041/voice_hash.txt`).
- **facts.py: a STAGE-2 BLOCK** (`insert_block41_s2.py` + `facts/stage2_block.py`, between `# >>> STAGE-2 BLOCK BEGIN` / `# <<<
  STAGE-2 BLOCK END`, above the "later stages" line; the MODEL and FILM BLOCKS untouched: the script asserts everything outside the
  block equals stage 1's md5 2fb8a897...). **md5 of facts.py after stage 2: b131cadb269feacdd4b06b1c4388877c** (= stage 3's
  protected base). The block holds every on-screen string of II-III, computed and asserted: `PCT` (8.5%), `LTV_LIMITS` (30, 75 read
  from LTV_CAPS), `UNIT_SHORT`, `TO_SCALE`, `_q` (a RECREATION line must stand word for word in the research docstring), `_sgn`
  (+₹794 / −₹1,569, U+2212); II: `TENURES`, `TEN_EMI`, `TEN_SHARES` (each tenure's per-EMI interest shares from `schedule()`),
  `S2A_*` (ONE LOAN · THREE TENURES; 240 / 300 / 360 EMIs), `S2B_*` (the interest columns; ₹4,945 A MONTH LESS; +₹34.3 LAKH / MORE
  INTEREST), `RATES_2C`, `S2C_*` (8% / 8.5% / 9%; 240 EMIs × ₹41,822 = ₹1.004 CRORE; MORE THAN ₹1 CRORE; `S2C_CARD` = SBI · HOME
  LOAN (TL) CARD RATES · 15 DEC 2026 / 8.00%–9.30%), `TILES` / `TILE_PCT` (20 tiles, 5% each), `S2D_*` (the three bands 90 / 80 / 75%
  = 18 / 16 / 15 tiles; RBI · CREDIT FACILITIES DIRECTIONS · UPDATED 1 OCT 2026), `S2E_*` (HOME ≥ ₹62.5 LAKH; LOAN · 80% ₹50 LAKH;
  OWN MONEY · 20% ≥ ₹12.5 LAKH; STAMP DUTY + REGISTRATION / PAID ON TOP · NOT IN THE HOME'S COST (RBI); ₹50 LAKH ÷ 80% = ₹62.5 LAKH ·
  COMPUTED; P02's credit), `S2F_*`; III: `S3A_*` (FROM 1 OCT 2019; THE EXTERNAL BENCHMARK RULE; its limits; P01's credit), `S3B_*`
  (the four benchmarks; YOUR RATE = BENCHMARK + SPREAD; the card's four lines = `EBLR_RULE["reset_quote"]`; RESET: 3 MONTHS AT MOST),
  `REPO_A` / `REPO_B` / `D_REPO_A` / `D_REPO_B`, `EBLR_2022` (SBI's EBLR levels 1 Jul 2020 .. 15 Feb 2023), `CHART_3C`, `S3C_*`
  (labels, ticks from 0, +2.5 POINTS, 9 MONTHS, 2.65 ABOVE THE REPO · COMPUTED; asserts SBI's first 2022 move came 28 days after the
  repo's), `REPO_MAY22` / `S3C_REPO_STEP` (4.40% · 4 MAY 2022), `S3C_NOT_SHOWN` (RISES IN BETWEEN NOT SHOWN; asserts no READ repo
  date between 4 May 2022 and 8 Feb 2023), `S3C_RISE_SUB` (4.00% TO 6.50%), `S3D_*` / `S3E_*` (the one-step figures from `STEPS`), `S3F_*`, and **`PAYOFF_OVERRIDE`** = {3: (CLOSED · III · WHO MOVES
  YOUR RATE / YOUR RATE = BENCHMARK + SPREAD / RESET AT LEAST EVERY 3 MONTHS)} (U2 keeps stage 1's draft). No number typed by hand in
  the chapters (axis ticks and dates come from the block too).
- `items.py`: new items at the END (the docstring lists them): `KeyTread` (a tread whose width is an EMI to scale, keys; `ref=` shows
  the reference width: a dashed sliver when it narrows, a green added part when it widens), `TreadPiece` (a sliver that lifts out and
  slides; `label=`), `FlightRow` (a stair as a row of flights with empty slots from arrival, treads that narrow, `add=` treads at
  the end with a partial last one, `cut=` treads lifted out), `TileGrid` (a home's value as terrazzo tiles; `fills`, `frame_t`,
  `own_t`, `extra` dashed tiles beside or below the frame), `StepLine` (a rate as steps: each level appears at its time, the jump is
  drawn at once, never a slope; `join=False` leaves a gap), `MonthRingN` (1C's ring with n segments lit in turn), `WobbleTread` (the
  unit tread rocking), `SlipPale` (a Slip whose subs are laid out pale and light on the word). Stage-1 items unchanged.
- `photos.json`: P01 and P02 marked used (where, size, credit line); `recreations`: R3. `credits.md`: P01, P02, R3 updated.
- Helper scripts: `insert_block41_s2.py`, `heroes41_s2.py`, `facts/stage2_block.py` (scratchpad and `tools/long_film/L041/`, README
  updated).

### What chapter 2 contains (`chapters/ch02.py`, II · THE TENURE TRADE, row 2, y 3,000, running LEFT, 2A at x 27,000 ... 2F at 0)

- **2A (27-28) ONE LOAN · THREE TENURES** (ghost until "Same"; ILLUSTRATION · ₹50 LAKH · 8.5% · RATE UNCHANGED · COMPUTED lit on
  "percent"): three rows, each the unit tread (blank, WIDTH = the EMI at ₹43,391 = 1,100 px, "₹??,???" on it; "?? YEARS" above) and a
  stair laid as a row of flights in 30 empty flight slots (recesses with their tread joints: the station arrives laid out); the
  stairs (two-tone at each tenure's true shares, `TEN_SHARES`) are set on "twenty" / "twenty-five" / "thirty" with 240 / 300 / 360 EMIs
  and the year labels; line 28: ₹43,391 on "forty-three"; on "forty" (nth 1) the 25-year tread NARROWS to scale as ₹40,261 lands (a
  dashed sliver = what it no longer pays), on "thirty-eight" the 30-year tread as ₹38,446 lands (each edged green for 1.6 s; the
  stairs' treads narrow with them); 1 TREAD = 1 EMI · 12 TREADS = 1 YEAR · TREAD WIDTH = THE EMI, TO SCALE.
- **2B (29-30) INTEREST OVER THE WHOLE LOAN** (ILLUSTRATION · ₹50 LAKH · 8.5% · COMPUTED; ONE SCALE · ₹ LAKH): three red-oxide
  columns on chapter I's scale (1 lakh = 11 px) rise just before their words and ₹54.1 / ₹70.8 / ₹88.4 LAKH land on "fifty-four",
  "seventy", "eighty-eight"; right: THE EMI · 30 VS 20 YEARS, two treads at ₹1 = 0.03 px ("?" note ₹?,???). **Line 30 = chapter II's
  revealing move**: the camera pushes in (zoom 1.6) on the treads; the 30-year tread narrows on "saves", ₹4,945 lands on "four" and
  the sliver lifts out and slides down beside A MONTH LESS; on "costs" the camera pulls back to the station: a dashed brass line at
  the 20-year column's top, the 30-year column's block above it bracketed green and +₹34.3 LAKH / MORE INTEREST · 30 VS 20 YEARS on
  "thirty-four" (a sliver a month vs a tall block: two labelled scales, ₹ a month on treads, ₹ lakh on columns).
- **2C (31-33) 20 YEARS · THREE RATES** (ILLUSTRATION · ₹50 LAKH · 20 YEARS · TREAD WIDTH = THE EMI, TO SCALE): three treads at ₹1 =
  0.06 px; 8.5% / ₹43,391 from arrival (both said before); 8% on "eight", its tread narrows on "forty-one" as ₹41,822 lands; 9% on
  "nine", its tread widens (green part) on "forty-four" as ₹44,986 lands; a dashed brass line at the 8.5% width; the slip SBI ·
  HOME LOAN (TL) CARD RATES · 15 DEC 2026 / 8.00%–9.30% · ALL THREE RATES HERE ARE WITHIN IT (dated data only); line 33: the 8% tread
  edged green on "eight", 240 EMIs × ₹41,822 = ₹1.004 CRORE and MORE THAN ₹1 CRORE · AT 8% · COMPUTED on "one" (crore) (never
  "nearly"; the caption says "just over").
- **2D (34-35) THE RBI'S CAP · LOAN-TO-VALUE** (ghost until "caps"; MAX LOAN = HOME VALUE × CAP lit on "value"): three floors of 20
  grey terrazzo tiles (1 TILE = 5% OF ITS VALUE · WHITE = THE LOAN · GREY = OWN MONEY); the bands fill on their words: UP TO ₹30 LAKH
  90% (18 white) on "thirty", ABOVE ₹75 LAKH 75% (15) on "seventy-five", OVER ₹30 LAKH / AND ≤ ₹75 LAKH 80% (16, green) on "eighty",
  framed green with a ping; RBI · CREDIT FACILITIES DIRECTIONS · UPDATED 1 OCT 2026 / INDIVIDUAL HOUSING LOANS · COMMERCIAL BANKS.
- **2E (36-37) the home behind a ₹50 lakh loan**: P02 (PHOTO: SINDUGAB · CC0 1.0 · 2024 / HOUSING UNDER CONSTRUCTION, INDIA beside
  it); a floor of 20 tiles (4 × 5): 16 white on "fifty" (LOAN · 80% / ₹50 LAKH, bracketed), HOME ≥ ₹62.5 LAKH on "sixty-two" ("?"
  before) and the frame lights green, the bottom row edged green on "twelve" (OWN MONEY · 20% / ≥ ₹12.5 LAKH); on "stamp" two dashed
  tiles below the frame: STAMP DUTY + REGISTRATION / PAID ON TOP · NOT IN THE HOME'S COST (RBI); ₹50 LAKH ÷ 80% = ₹62.5 LAKH · COMPUTED
  and the dated source.
- **2F (38) FLOATING RATE** (ghost until "floating"): the unit tread (two-tone, EMI 1, edged green) starts to rock on "stay" (it does
  not stay put) and keeps rocking; green arrows up and down, UP · OR DOWN; 8.5% · ILLUSTRATION, the unit and F.ASSUME_A; NEXT: III ·
  WHO MOVES YOUR RATE on "who" and the green arrow out LEFT; Veil at E(38) + 0.1. Then scene.py's turn (U2: stage 1's draft; J3).

### What chapter 3 contains (`chapters/ch03.py`, III · WHO MOVES YOUR RATE, row 3, y 6,000, running RIGHT, 3A at x 0 ... 3F at 27,000)

- **3A (39-40) THE RBI SETS THE REPO RATE** (ghost until "repo"): P01 large on the left (PHOTO: DESIBOY101 · CC BY 4.0 · SEP 2024 /
  THE RBI, MUMBAI beside it; no emblem dominates); FROM 1 OCT 2019 on "first"; the slip THE EXTERNAL BENCHMARK RULE laid out pale
  (`SlipPale`: no blank card) lights on "banks": COMMERCIAL BANKS · FLOATING-RATE RETAIL LOANS / (HOUSING, AUTO …) · NEW LOANS FROM
  THAT DATE / RBI · CIRCULAR · 4 SEP 2019; a green link arrow from the building to the rule on "link"; its limits small (ghost until
  "external"): OLDER MCLR / BASE-RATE LOANS: TILL REPAID OR RENEWED / HFCs AND NBFCs USE THEIR OWN BENCHMARKS.
- **3B (41-43) THE RULE'S BENCHMARKS**: four slips (REPO RATE · RBI lit and marked green on "repo"; 3-MONTH / 6-MONTH T-BILL YIELD ·
  FBIL and ANY OTHER FBIL BENCHMARK on "benchmarks"); YOUR RATE = BENCHMARK + SPREAD (ghost until "adds"); a BENCHMARK tread and a
  SPREAD piece that drops onto it on "spread", bracketed YOUR RATE; SPREAD: SET AT SANCTION · RBI RULES LIMIT CHANGES on
  "sanctioned"; **R3** on a RECREATION card (RBI · CIRCULAR · 4 SEP 2019; laid out from arrival; no emblem, no letterhead), marked on
  "reset" and "three"; 1C's month ring returns (`MonthRingN`) and lights 3 of 12 segments on "three": RESET: 3 MONTHS AT MOST.
- **3C (44-46) THE REPO AND SBI'S EBLR, 2022–23** (chapter III's revealing move): a % axis FROM 0 (0-10%, dashed grid), MAR 2022 ..
  MAR 2023; the camera arrives pushed in (zoom 1.5) on the repo's 4% line (REPO ?.??% / BEFORE 4 MAY 2022; the heading, the date ticks,
  the sources and the gap note appear as the camera pulls back); REPO 4.00% on "four", 0.3 s later the dated step to 4.40% on 4 May
  2022 (a jump and a dot: 4.40% · 4 MAY 2022; a label only, not a spoken figure); on "six" the 6.50% level appears (a dot and REPO
  6.50% / FROM 8 FEB 2023) and the camera pulls back to the whole chart: **no line is drawn between 4 May 2022 and 8 Feb 2023**, a gap
  labelled RISES IN BETWEEN NOT SHOWN (the research READ no repo step in between; nothing is inferred from SBI's EBLR); line 45: the
  two measures are drawn apart from the rate path: a brace at the right edge between the 4.00 and 6.50 levels (+2.5 POINTS / 4.00%
  TO 6.50%) on "two", and the 4 May 2022 - 8 Feb 2023 span as a bracket UNDER the axis (9 MONTHS) on "nine"; line 46: SBI's EBLR (brass) climbs in its seven dated levels 6.65 -> 7.05 (1 Jun 2022) -> 7.55 ->
  8.05 -> 8.55 -> 8.90 -> 9.15 (15 Feb 2023) from "S B I" to "rose" (each jump drawn at once); SBI'S EBLR 6.65% (SINCE 1 JUL 2020 above it),
  9.15% · 15 FEB 2023, +2.5 · THE SAME RISE on "same", the 2.65 gap between 4.00 and 6.65 bracketed at the left (2.65 ABOVE THE REPO
  · COMPUTED); REPO: RBI MPC
  RESOLUTIONS · SBI'S EBLR: SBI · EBLR HISTORY. No "within days" claim anywhere.
- **3D (47-48) ONE STEP · ON THE EXAMPLE** (ILLUSTRATION · ₹50 LAKH · 20 YEARS · 8.5% · THE STEP FROM EMI 1 · COMPUTED): +25 BP
  on "Twenty-five"; LEVER 1 · A WIDER TREAD (THE EMI): the unit tread ₹43,391 at ₹1 = 0.07 px widens by a green sliver on "eight"
  (+₹794 / A MONTH; the voice says "about ₹800"); OR (on "or") LEVER 2 · MORE TREADS (THE TENURE): 1F's stair (240 two-tone treads, 20
  flights) gets 12.4 more treads on "year" (a flight + a partial tread, green): +12.4 MONTHS.
- **3E (49-50) A BIGGER STEP · AND A CUT** (TREAD WIDTH = THE EMI, TO SCALE, ₹1 = 0.034 px): +50 BP on "Fifty": the tread widens on
  "one" (+₹1,595 A MONTH), OR the stair grows by 27.2 treads on "two" (+27.2 MONTHS); THE OTHER WAY: A CUT (lit on "Rates"): −50 BP on
  "down", the tread narrows on "one" (−₹1,569, a dashed sliver), OR 20 treads lift out of the stair on "twenty" (dashed outlines
  stay): −20 MONTHS ("rates fall too" is part of the honest picture).
- **3F (51) WHICH LEVER MOVES?**: a wider tread (WIDER TREAD = BIGGER EMI, on "bigger") and a stair with two more flights (MORE
  TREADS = LONGER LOAN, on "longer"; ILLUSTRATION); WHO CHOOSES? on "who" (no answer: loop C); a NEW `TiedFile` C, still tied (its
  question ONE CHOICE / OVER 3× THE COST? / OPENED IN VI clipped on at "rises"); NEXT: IV · THE TENURE-CREEP TRAP on "decides" and the
  green arrow out RIGHT; Veil at E(51) + 0.1. Then scene.py's turn (U3: the override, chalked; J4 -> chapter 4's placeholder).

### Checked (stage 2; final code, final timing, words.json)

- `out/contact_ch02.jpg` and `out/contact_ch03.jpg` (a still per line plus extras at the 2A arrival, the 2B push-in / pull-back, the
  3C push-in / pull-back and both turns); `out/strips_ch02.jpg` (1F -> U1 -> flight -> J2 -> 2A, every station move, the 2B push,
  2F -> U2 -> J3 -> 3A) and `out/strips_ch03.jpg` (every move, the 3C arrival and pull-back, 3F -> U3 -> J4 -> 4A placeholder): the
  joins are clean; mid-whip frames show the bucket, the tulsi pot, the shoe rack or the doormats. 1080p sheets at doubtful moments
  (scratchpad/L041/hd_ch02*.jpg, hd_ch03*.jpg) and `out/landcheck_ch02_03.jpg` (before / at / after ₹40,261, +₹34.3 LAKH, HOME ≥
  ₹62.5 LAKH, 9.15% · 15 FEB 2023, −₹1,569): "?" (or nothing) before the word, the figure at once, no in-between value, no date beside
  a wrong figure; every ILLUSTRATION / COMPUTED / source / date label present where its figure shows; both photos read (the RBI
  building; housing blocks), credits beside them. The 720p drafts with the voice **`out/draft_ch02.mp4`** (101.3-166.9 s, 234 s on 3
  workers) and **`out/draft_ch03.mp4`** (166.0-226.6 s, 211 s), frames pulled at 44 hit words (`out/draft_ch02_frames.jpg`,
  `out/draft_ch03_frames.jpg`): every figure lands on its word.
- `checks41.py films/L041_home_loan 0 226.5 0.25`: **0 findings** (chapter I unchanged too). `rule441.py films/L041_home_loan 1 51`:
  only line 43's quote on its RECREATION card (the accepted exception). `make_beats.py`: **0 warnings**. After the review fixes:
  checks41 100-227 s **0 findings**, rule441 1-51 the same, contact sheets re-made, 1080p stills of 3C at lines 44-46 and of U2 / U3.
  The 720p drafts and their frame sheets PREDATE the review fixes (3C's repo gap, the boards' timing); the probe sheets show the final
  code. `facts.py`: every assert
  passes. Voice md5s OK. `scene.py`, `chapters/ch01.py` unchanged (md5 as stage 1).
- Fixed after the passes: 2A arrived half-empty (the stair slots were invisible dark dashes: now recesses with tread joints); 2B's
  "?" figures floated over empty columns (removed; the columns now top out ~0.1 s after their words); the 2B push-in would have cut
  the ₹34.3 label (it lands as the camera pulls back); 2C's lower half was empty for 10 s (the dated SBI card slip) and MORE THAN ₹1
  CRORE collided with its sub; 2D's grids were small (tile 160); 2E's grid enlarged; 2F's lower half spread; 3A's rule slip showed a
  blank card before "banks" (`SlipPale`) and its limits note ran past the margin (shortened); 3B's SPREAD label was 19.5 px (68);
  the 3C push-in frame was empty and its axis note sat in the top 7 % (zoom 1.5 on the 4% line, ticks shown from arrival, the rest
  after the pull-back); 3C's EBLR labels crowded the 2.65 note (moved); 3E's OR touched the tread; 3F's labels crossed the stair.
  Rule 5 / wording: "MAX LOAN = THE HOME'S VALUE × THE CAP" -> MAX LOAN = HOME VALUE × CAP (line 34 says "the home's value"), "₹34.3
  LAKH MORE" -> +₹34.3 LAKH / MORE INTEREST, "TO ₹75 LAKH" -> AND ≤ ₹75 LAKH (make_beats: caption substrings), STAMP DUTY AND ... ON TOP
  -> STAMP DUTY + REGISTRATION / PAID ON TOP, "JUST OVER ₹1 CRORE" never typed (MORE THAN ₹1 CRORE), "NEW FLOATING-RATE ..." ->
  FLOATING-RATE RETAIL LOANS ... NEW LOANS, "POLICY REPO RATE" -> THE RBI SETS THE REPO RATE, "RATES FALL TOO" -> THE OTHER WAY: A CUT.

### Unsure (stage 2)

- **3C's repo line has a gap** (coordinator's review, 1 Jan 2027): the research READ only 4 May 2022 (4.40%) and 8 Feb 2023 (6.50%)
  for 2022-23 (the "4.00" before is COMPUTED). The screen draws 4.00% up to 4 May 2022, the dated step to 4.40% (a dot), NO line
  until 8 Feb 2023 (RISES IN BETWEEN NOT SHOWN), then 6.50%; +2.5 POINTS is a brace at the right edge and 9 MONTHS a bracket under
  the axis, so neither reads as a rate path. SBI's EBLR line shows all its READ steps. Deriving the repo's middle steps from SBI's
  EBLR − 2.65 would be new (unread) figures: not done.
- **The U boards at the turns** (coordinator's review): scene.py chalks a payoff at E + 0.30 over 0.55 s a line, so its last line ends
  at E + 1.15, after the camera starts to leave the board (E + 1.10): in a still the chalk looked cut. ch02 / ch03 retime their own
  boards at the end of build(): `ctx.marks[n].t_in = E(last) - 0.20`, `.dur = 0.40`, `.tack.t_in = E(last) + 0.55`, so U2 and U3 are
  fully written as the camera lands and read about a second (checked at 1080p: 164.65-165.6 s, 224.65-225.35 s; text 24-76 % across).
  Stages 3-4 should do the same for U4-U6; U1 (chapter I, stage 1) still chalks late (its last line ends as the camera leaves):
  stage 4 may retime it (or move the timing into scene.py for all six). The chalk's pencil cue now starts 0.2 s before line 38 / 51
  ends: stage 4's mix may want to shift it.
- **Tread scales differ by station** (2A ₹1 = 0.0254 px, 2B 0.03, 2C 0.06, 3D 0.07, 3E / 3F 0.034): each station compares on its own
  labelled scale (TREAD WIDTH = THE EMI, TO SCALE); 2B's two scales (₹ a month on the treads, ₹ lakh on the columns) are labelled
  separately. 2A's stairs narrow with their EMIs too but the change (64 -> 56.7 px) is small; the big treads carry it.
- **2B's push-in** lands ₹4,945 about 0.15 s before the camera settles, and +₹34.3 LAKH lands during the pull-back (0.3 s before it
  settles): both are fully on screen once the camera rests.
- **"+₹794 A MONTH" vs the voice's "about ₹800"** (and +₹1,595 vs "about ₹1,600"; +12.4 months vs "about a year"; +27.2 vs "over two
  years"): the screen shows the exact COMPUTED figures from `STEPS` (the FILM BLOCK asserts the roundings the voice uses).
- **2F's wobble** is a picture of "floating", not a rate path. 3F's extra two flights and its wider tread are an ILLUSTRATION (labelled)
  of the two levers, not figures.
- **U2 keeps stage 1's PAYOFF draft** ("30 YRS: ₹34.3 LAKH MORE INTEREST"); U3 is overridden (above). Stage 4 may reword either.
- `out/contact_custom.jpg` (stage 1's scratch probe) was removed by stage 2's cleanup; `probe_ch.py 0 --times ...` rebuilds it.
- `meta.json` was not touched (no timing change); its chapter list already names II and III.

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
| 2 II The tenure trade | `chapters/ch02.py` | 27-38 | 104.33 | 164.14 | 59.8 s | 196 | row 2 (y 3,000), left | BUILT (stage 2) |
| 3 III Who moves your rate | `chapters/ch03.py` | 39-51 | 166.94 | 223.81 | 56.9 s | 184 | row 3 (y 6,000), right | BUILT (stage 2) |
| 4 IV The tenure-creep trap | `chapters/ch04.py` | 52-65 | 226.61 | 294.68 | 68.1 s | 206 | row 4 (y 9,000), left | BUILT (stage 3) |
| 5 V Paying early | `chapters/ch05.py` | 66-75 | 297.48 | 348.76 | 51.3 s | 147 | row 5 (y 12,000), right | BUILT (stage 3) |
| 6 VI One rise, two prices · tax · habits | `chapters/ch06.py` | 76-92 | 351.56 | 439.37 | 87.8 s | 275 | row 6 (y 15,000), left | BUILT (stage 4) |
| Finale | `chapters/finale.py` | 93-94 | 442.37 | 449.44 | 7.1 s + 8.54 s tail (end 457.97) | 22 | U6, then the lift-off to the whole stairwell | BUILT (stage 4) |

Total 457.973 s (7:38.0), 1,357 spoken words (spelled acronyms counted once; 1,415 by `split()`), 94 lines; end screen
441.973-457.973. Word balance per stage: stage 1 (lines 1-26) 327 words / 101.1 s; stage 2 (27-51) 380 / 119.5 s; stage 3 (52-75)
353 / 122.2 s; stage 4 (76-94) 297 / 97.9 s + the sound, render and pipeline work (the brief's guide: about 300 / 380 / 380 / 300).
Pauses between chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`.

## What stage 3 must know (from stage 2)

- **facts.py**: stage 2's protected base md5 is **b131cadb269feacdd4b06b1c4388877c**. Add a STAGE-3 BLOCK the same way
  (`insert_block41_s3.py`: copy `insert_block41_s2.py`, set that md5, rename the markers to STAGE-3; the protected text is everything
  outside the STAGE-3 markers, the STAGE-2 block included, so leave it alone). Names already bound by stage 2 (scan before adding):
  `_q`, `_sgn`, `PCT`, `LTV_LIMITS`, `_lo`, `_hi`, `UNIT_SHORT`, `TO_SCALE`, `TENURES`, `TEN_EMI`, `TEN_SHARES`, `RATES_2C`, `TILES`,
  `TILE_PCT`, `REPO_A`, `REPO_B`, `D_REPO_A`, `D_REPO_B`, `EBLR_2022`, `CHART_3C`, `S2A_*` ... `S2F_*`, `S3A_*` ... `S3F_*` (e.g.
  `S3E_A_MONTH`, `S3E_CUT`, `S3C_SAME`, `S3C_XTICKS`, `S3C_YTICKS`) and **`PAYOFF_OVERRIDE`** (= {3: ...}): to override U4 / U5 keep
  U3's entry, e.g. `PAYOFF_OVERRIDE = dict(PAYOFF_OVERRIDE, **{4: (...)})`.
- **Callbacks state**: A answered (1F). **B is for IV** (4C: a NEW `TiedFile(x, y, w, h, t_in, "B", [], open_t=...)` after 4B's
  50-year stair; 1B's three stay tied). **C**: 3F shows a NEW tied file C, still tied (question lit, OPENED IN VI) as the hand-off
  into IV: C is still answered in VI (6B). 1F's stair returned in 3D / 3E as `FlightRow(..., F.SHARES, ...)` with `add=` (treads
  added at the end, a partial last one) and `cut=` (treads lifted out): IV's 599-tread stair and V's 36 lifted treads can use the same
  item (it draws flat treads when small; `end_x(n)` gives the right edge of the flight holding tread n). 1C's month ring returned in
  3B (`MonthRingN`).
- **Items to reuse**: `KeyTread` (EMI widths to scale; `ref=` for the dashed / green difference: VI's "raise it ₹2,321"), `TreadPiece`,
  `FlightRow` (`slots=` so a stair arrives laid out), `TileGrid`, `StepLine` (VI's 2025-2026 repo path and SBI's EBLR: from 0, levels
  at their dates), `WobbleTread`, `SlipPale`, `MonthRingN`. ch02 / ch03's local helpers (`land()` with `q_from=` for "?", `vbracket()`,
  `hold()`) are worth copying.
- **Rows**: row 4 (y 9,000) travels LEFT from x 27,000; J4 shows IV · THE TENURE-CREEP TRAP · 2022–23 · THE RBI'S 2023 RULES; 3F
  hands off with NEXT: IV · THE TENURE-CREEP TRAP and the green arrow out RIGHT. 3C already showed the 2022-23 repo rise (4.00% ->
  6.50%, +2.5 points in 9 months) and SBI's EBLR +2.5 (6.65 -> 9.15): IV's illustration (6.75% -> 9.25%, `F.ASSUME_SHOCK`) can point
  back to it rather than re-draw it.
- **Patterns kept in stage 2**: no station arrives half-empty (slots, pale slips, ghost headings, "?" on figures); a label with a
  spoken figure is hidden or shows "?" until its word; push-ins keep every visible text inside the margins and above their own 74 %
  line (texts that would be cut appear after the pull-back; checks41 skips moving frames, so check the pushed-in hold yourself);
  notes on the terrazzo in a brighter cream (226, 220, 206) at 64-70 px, not FMUTE.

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
Stage 2 wrote (scratchpad and `tools/long_film/L041/`): `insert_block41_s2.py` (+ `facts/stage2_block.py`), `heroes41_s2.py`.
Stage 3: copy them as `insert_block41_s3.py` (protected base **b131cadb269feacdd4b06b1c4388877c**) and `heroes41_s3.py`.
Stage 3 wrote (scratchpad and `tools/long_film/L041/`): `insert_block41_s3.py` (+ `facts/stage3_block.py`), `heroes41_s3.py`.
Stage 4: copy them as `insert_block41_s4.py` (protected base **ef4c13ad35cb7d6aeeda1398d5801cd2**) and `heroes41_s4.py`.
Stage 4 wrote (scratchpad and `tools/long_film/L041/`, README updated): `insert_block41_s4.py` (+ `facts/stage4_block.py`; an
optional facts.py path; atomic write), `heroes41_s4.py`, `times41.py`, `hdsheet41.py`, `review41.py`, `landvid41.py`; copied and
adapted from L039 / L040: `camcmp39.py`, `pixcmp39.py`, `mix_check35.py`, `endcheck35.py`. In the film folder: `render_final.py`,
`make_sfx.py`, `make_score.py`, `mix_final.py`, `burn_captions_end.py`.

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

- (stage 2) kit `Num`'s "?" placeholders breathe between the mute colour and the ACCENT (green): that is the kit's design (chapter I
  shows the same); at 320-px thumbnails "?.??" can look like "7.77": judge at 1080p.
- (stage 2) `W(i, "forty")` finds "forty" inside "forty-three" first: use `nth=`; `W(48, "or", 1)` (the first "or" is in "more").
- (stage 2) A render worker re-loads the chapters, items.py and facts.py per chunk: no edits in the film folder while a draft renders.
- (stage 3) `W(68, "N B F")` finds the spelled NBFCs (a bare "N" would hit "Newer"); `W(68, "new")` would hit "Newer": 5B lights its
  date line on "loans". `W(63, "negative")` falls 0.3 s before the camera lands on 4E: its stop bar falls on "amortisation".
- (stage 3) `Num` / `Land` take `t_out=` (a label that must go when its picture changes: 5D's ₹43,391 fades before the tread narrows).
- (stage 3) `FormCard` rows wider than the card run past its edge: split a long row as `(text, False)` + `(rest, True)`.
- (stage 4) `W(i, word)` is a SUBSTRING match: `W(77, "six")` found "twenty-six" (6.00% landed 1.3 s early) and `W(83, "two")`
  "twenty-two"; both are `nth=1` now. Check every number word against the years and compounds of its line.
- (stage 4) `make_beats.py` flags a figure typed with its unit when the caption says the same 3 words ("₹34.92 LAKH CRORE"):
  the figure and its unit are two type items. rule441 flags a source line that repeats the line's words (F.SRC_TAX during line
  82): show it after the line.
- (stage 4) `StairRow` does not draw `add=` (only `FlightRow` does): `GrowStair` adds it with two-tone shares.
- (stage 4) `tools/film_build.sh ... final` would rebuild the cues with the stock sfx and mix: never run it; the sound is
  `render.py --cues` (finale._sound) -> `make_score.py` -> `make_sfx.py` -> `mix_final.py ... --stems`.

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the voice (built,
      checked with small.en and medium.en, lines 59, 84, 85, 94 re-voiced, FROZEN), meta.json, photos.json (P01, P02; not placed yet) + credits.md
      (draft), LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py), chapter I built, probed, checked (checks41, rule441),
      stripped, 720p draft with its frames sheet; helper scripts in `tools/long_film/L041/`.
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and
      `fonts/` with the film (the owner's job: this stage does not commit or push).
- [x] Stage 2: chapters II-III (`ch02.py`, `ch03.py`; lines 27-51): built, probed, stripped, checked (checks41, rule441,
      make_beats), 720p drafts with frame sheets; facts STAGE-2 BLOCK; P01, P02, R3 placed.
- [x] Stage 3: chapters IV-V (`ch04.py`, `ch05.py`; lines 52-75): built, probed, stripped, checked (checks41, rule441,
      make_beats), 720p drafts with frame sheets; facts STAGE-3 BLOCK; B answered in IV (4C); R4, R4B, R5 placed; U1 retimed.
- [x] Stage 4: chapter VI (`ch06.py`, lines 76-92; C answered in 6B) and the finale (`chapters/finale.py`, 93-94), continuity,
      sound (effects + code-made score, mixed), the full 1080p render (reviewed, two chunks re-rendered), captions, thumbnail
      (1A at 21.3 s), pipeline files (`tools/film_spec.py`).
- [ ] The owner: listen once, commit, upload / schedule (Mon 8 Feb 2027, 23:30 IST = 2027-02-08T18:00:00Z); on build day after 5
      Feb 2027 read the RBI's Feb 2027 resolution and the Finance Bill 2027 (TIME_SENSITIVE: the screen's dated labels stay true as
      dated; the description says rates and tax rules change); set the 117_mortgage_prepay Short's "Related video" to this film once
      public (Studio only); add THE STAIRWELL AT NIGHT to `pipeline/briefs/looks_used.txt` (pipeline is read-only for film stages):
      "THE STAIRWELL AT NIGHT: a housing-society stairwell from above at night, charcoal terrazzo landings with brass divider strips,
      brass-nosed terrazzo treads (1 tread = 1 EMI, two-tone red-oxide interest / white principal), granite floor plates, a green
      notice board, chappals, rangoli, tulsi pot, society green (L041)".
- [ ] The owner, before upload: copy P02's credit pair `films/L041_home_loan/assets/photos/P02_housing_unit_construction.{jpg,json}`
      to `assets/photos/housing_unit_construction.{jpg,json}` (pipeline/upload.py reads photo credits there; see "Unsure (stage 4)");
      commit the stage-4 files (`chapters/ch06.py`, `chapters/finale.py`, facts.py, items.py, script.json, beats.md, photos.json,
      credits.md, meta.json, LAYOUT.md, STATE.md, the five stage-4 scripts, `sfx_cues*.json`); `out/` stays ignored (renders are
      rebuilt from code + audio: `render_final.py`, then `burn_captions_end.py`).
