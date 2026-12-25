# L029_debt_payoff: build state (read this first, then LAYOUT.md)

Long cinematic film, 1920x1080, **8:09.0 (488.98 s)**, 98 lines, 1,407 spoken words, 6 takes. "How to Pay Off Debt Fast:
Avalanche vs Snowball, Real Math". Airs **Mon 11 Jan 2027, 23:30 IST**. Remake of the deleted long video `L017_debt_payoff`
(owner order: OLD RESEARCH ONLY; no new research). Related Shorts (their looks are NOT reused; the long film goes deeper,
one full household month by month): `122_avalanche_snowball` (goods railway at dawn, airs Thu 31 Dec), `096_minimum_payment_trap`
(aired 22 Dec), `114_payday_loans` (time-clock wall), `102_car_loan_cost`; the long `L025_credit_cards_business` (green circuit
board: how card companies earn) is neither repeated in look nor in content. Built in 4 stages by separate agents.
**STATE: STAGE 3 DONE (25 Dec 2026).** Stage 1: facts, script, the voice (**FINAL, frozen**), metadata, photos, layout, the
scaffold and chapter 1 (built, probed, stripped, 720p draft with its frames). Stage 2: chapters 2 and 3 (`chapters/ch02.py`,
`ch03.py`), facts.py's stage-2 block, nine new items, hero / typed of lines 17-46. Stage 3: chapters 4 and 5
(`chapters/ch04.py`, `ch05.py`: built, probed, stripped incl. the turns 3->4, 4->5, 5->6, 720p drafts with their frames),
facts.py's stage-3 block, thirteen new items (+ two optional `Faucet` arguments), hero / typed of lines 47-76, photos.json
recreations R2-R5 (see "Done (stage 3)" below). Next: **stage 4 = chapter 6, the finale, continuity, sound, the full render,
the thumbnail and the pipeline files.** Nothing is uploaded, scheduled, committed or pushed.
Still to do by the owner: commit the voice (`audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`,
`audio/words.json`, `audio/voice_check*.json`) and `fonts/` (Chatterbox is not deterministic across machines).

Models for structure: `films/L028_nike/`, `films/L027_mcdonalds/`, `films/L026_rent_vs_buy/` (the same 4-stage plan, the same
`ctx` pattern, turns and end-screen method; L026 is the closest in kind: a personal-finance how-to with an example
household). This film must NOT look like them: it is **THE PUMP ROOM: a 1930s waterworks control wall seen face-on under
one lamp: riveted sheets of EAU-DE-NIL enamelled steel in a dark steel frame on a dark plaster wall, generic brass plumbing
between the work (pipe runs, gate-valve wheels, pressure gauges, a water meter, sight glasses, stop-cocks, junction boxes,
number plates); the stations are cream enamel INSTRUMENT PANELS in brass bezels, one ROW of six per chapter (odd rows left
-> right, even rows right -> left); the path is ONE MAIN PIPE of glass between brass couplings under every row, FILLING
with flowing VERMILION behind the camera, a brass float leading; navy vitreous-enamel SIGNS at the row ends (the payoff
under a brass cover plate that drops away; the next numeral repainted vermilion); ONE accent, VERMILION (the plan's
payment, the aimed extra, the key figure)**. The money: **DEBT INK (deep indigo) in glass TANKS** = what is owed, interest
**DRIPS** in from a brass tap above each tank (drip speed = the rate), the payment leaves through the **drain valve** (a
**vermilion lever** = where the extra is aimed), an **EMPTY tank** = a debt paid off. The unit: **ONE MARK etched on the
glass = $1,000** (one diameter, one ppm per panel: one scale; 1C: $1 TRILLION, said there). Time on one scale: glass
**TimePipes** (1A: 30 vs 259 months) and a **ChartRecorder**. See LAYOUT.md.

## Done (stage 1, 25 Dec 2026)

- `facts.py`: a header (the remake statement, the HONESTY NOTES, the old spec's docstring verbatim: every source comment
  [NYF] [G19] [GM] [KT] [EXP] [CFPB] [APR] [REGZ] [FTC] [NFCC] and its example / assumption note), then **lines 38-193 of
  `pipeline/specs/L017_debt_payoff.py` copied VERBATIM between the two `====` markers: THE MODEL BLOCK** (imports, the
  sourced constants, the example household `DEBTS`, `BUDGET`, `card_min`, **`simulate` exactly as written**, `AVAL` /
  `SNOW`, the runs `A` / `SN` / `MO` / `FX` / `BT`, `GAP_CUM`, every derived value and assert, its summary prints, its `K` /
  `D` formatters; checked with `diff`); then its LOOPS (a record of the old chapter endings), SOURCES and DESCRIPTION,
  verbatim (its scene-list asserts are not applicable and are named as such). Below them the film-only stage-1 block (all
  asserted): `USD()` / `ABOUT()` / `PCTS()` / `N()` formatters (**`PCTS`, not `PCT`: the model's `PCT = 0.01` is the card
  minimum's 1% and `simulate` reads it; never shadow a model name**); the example as the board shows it (`NAMES`, `SHORT`,
  `BAL0`, `RATE_S`, `BAL0_S`, `MINS1_S`, `TOTAL_S`, `MIN_TOTAL_S` ≈ $728, `EXTRA1_S` ≈ $272, `BUDGET_S`, `EXAMPLE`, `ASSUME`,
  `MIN_RULE`); the unit (`MARK` = $1,000, `MARK_T` = $1 trillion, `UNIT`, `UNIT_T`, `MARKS0` 9 / 1.5 / 4.5 / 10); **`bal(sim,
  k, m)` and `total(sim, m)`: the month-by-month balances for tanks and charts (a fractional m interpolates between month
  ends: a picture; facts land at whole months)**, asserted against `total[]`; dated source labels (`SRC_NYF` ... `SRC_NFCC`,
  `P_NOTE`, `RECREATION`, `LINKED`, `NOT_ADVICE`, `NO_RECO`, `TERMS`); every on-screen string of ch1 (`HOOK_BIG` $25,000,
  `PLAN_MONTHS_S` 30 MONTHS, `MO_MONTHS_S` 259 MONTHS, `MO_YEARS_S` 21+ YEARS, `PLAN_LABEL`, `MO_LABEL`, `FIRST_S_S` /
  `FIRST_A_S` MONTH 5 / MONTH 21, `GAP_FIRST_S` 16 MONTHS, `AVAL_RULE` / `SNOW_RULE`, `HH_S` $19.1 TRILLION, `CARD_S` $1.29
  TRILLION, `HH_QOQ_S` +$334 BILLION, `CARD_QOQ_S` +$22 BILLION, `HH_PCT_S` +1.8%, `HH_MARKS` / `CARD_MARKS`, `APR_S`,
  `APR_XLAB`, `MONTHLY_S` ≈ 1.86% A MONTH, `TAP_BAL_S` $5,000, `TAP_INT_S` ≈ $93, `DIV_S`, `TAP_SPEED`); ch2-6: the voice's
  figures, asserted now so later stages only lay them out (`AVG_NOTE`, `PL_S` 11.9%, `CAR_S` 7.54%, `CARD_A_INT1` $180 /
  `CARD_A_ONE1` $90, `MIN_SUM_S`, `FIX_PAY_S`, `PAID_A` [21, 23, 25, 30], `PAID_S` [26, 5, 14, 31], `A_INT_S` ≈ $4,470,
  `SN_INT_S` ≈ $5,055, `SAVE_S` ≈ $587, `MORE_S` ≈ 13% MORE, `A_INT_MARKS` / `SN_INT_MARKS`, `GAP_CUM_END`, `GAP_FLAT_FROM`,
  `GM_N_S` ≈ 6,000 PEOPLE, `GM_QUOTE` (the paper's own words), `BT_FEE_S` 3%–5%, `FEE_S` $270, `BT_COST_S` ≈ $2,570,
  `BT_LEFT_S` ≈ $1,100, `LONE_S` ALMOST $8,000, `CONS_S` $10,500, `CONS_PMT_S` ≈ $494, `DOUBLE_S` ×1.88, `MO_INT_S` ≈
  $19,600, `PAID_MO_S` ≈ $44,600, `Y5_BAL_S` ≈ $4,900, `Y5_MIN_S` ≈ $148, `FX_MONTHS_S` 47 MONTHS, `FX_SHARE` 0.43,
  `MO_INT_MARKS`, `PAID_MO_MARKS`, `DMP_S` 48+ MONTHS); `CHAPTERS` (the J signs), `PAYOFF` (the U signs), `DISCLAIMER`,
  `LEGEND`. `python3 films/L029_debt_payoff/facts.py` re-runs every assert (all pass; it prints the old spec's summary lines).
- `script.json`: 98 lines in 6 takes (= the 6 chapters; lines 97-98 are the finale, inside take 6), `text` / `spoken` /
  `hero` / `typed` / `gap_after`, and 23 `fact_notes` (the remake statement, the old spec's docstring source by source,
  verbatim, the honesty notes, the FTC cautions, the hard rules, the arithmetic, the dating, what changed from the old
  video, the pronunciation test). Lint: 0 warnings; `beats.md` is timed (8:09.0 (488.98 s)). Generated by
  `scratchpad/L029/make_script.py` + `notes.json` + `gaps.py` (scratch; do NOT regenerate text: the voice is frozen); hero /
  typed of lines 1-16 rewritten to what chapter 1 builds by `scratchpad/L029/tools/heroes_s1.py` (it asserts text / spoken
  / gap_after unchanged); lines 17-98 carry stage 1's plan (LAYOUT.md).
  Story (only forward after the hook): THE HOOK (line 1-6: $25,000 of debt, in four accounts; paid off in 30 months, or in
  more than 21 years; same family, same debts, the difference is the plan; two famous plans race to empty them, the
  avalanche and the snowball; one saves more money, the other crosses off its first debt 16 months sooner; so which one
  wins? the math has an answer, research on who actually finishes adds a twist) · I WHY DEBT COSTS SO MUCH (7-16: why does
  debt grow so fast? $19.1T, cards $1.29T, +$334B and +$22B in three months [NYF]; card rate 22.36% Q3 2026 vs 16.45% in
  2021 [G19]; ≈ 1.86% a month, ≈ $93 on $5,000 in month one; every debt as a tank with interest dripping in; several debts,
  different rates; "So where do you even start? With a list.") · II ONE HOUSEHOLD, FOUR DEBTS (17-28: step one, the list;
  the example: Card A $9,000 at 24%, Card B $1,500 at 18%, a personal loan at 12%, a car loan at 7.5%; the minimum formula,
  the loans' $160 / $260; $25,000 and ≈ $728 of minimums; the fixed $1,000; ≈ $272 extra; "that's exactly where the two
  methods split") · III THE RACE (29-46: the two rules; minimums always, payments roll on; the avalanche 21 / 23 / 25 / 30;
  20 months with nothing crossed off; the snowball 5 / 14 / 26 / 31; the cost line; final score ≈ $4,470 vs ≈ $5,055, ≈ $587
  and a month; ≈ 13% more; first win 16 months sooner; "Researchers have actually tested it.") · IV WHAT RESEARCH SAYS
  (47-58: Gal & McShane 2012, ≈ 6,000 people, closing accounts predicted finishing; Kettle, Trudel and colleagues 2016,
  focusing on one account boosted motivation, most for the smallest balances; LINKED, not proof; the math still favours the
  avalanche; the fair rule; the best method is the one you finish; "Both can help. Both have traps.") · V LOWER THE RATE?
  (59-76: balance transfers, 3%–5% fees [EXP]; the example 0% / 15 months / 3% = $270; ≈ $4,470 -> ≈ $2,570, two months
  sooner, ≈ $1,100 left; the trap: minimum only -> almost $8,000 back at 24%; new purchases [CFPB]; consolidation 11.9% vs
  22.36%, ≈ $494 a month on $10,500 over two years, if you qualify; compare the APR [APR]; the catch; the FTC's home
  warning; "the most common debt plan of all, and the most expensive") · VI THE MINIMUM TRAP, AND YOUR PLAN (77-96: 259
  months, 21+ years; the minimum shrinks: year 5 ≈ $4,900 owed, minimum ≈ $148; ≈ $19,600 interest, ≈ $44,600 in all; keep
  the first month's $728: 47 months, less than half the interest; the minimum payment warning [REGZ]; nonprofit credit
  counseling, the NFCC, a debt management plan, unsecured debts, 48+ months [FTC]; fees, settlement cautions; the plan in
  four steps) · FINALE (97-98: "Same $25,000. Avalanche or snowball: about 30 months. Minimums only: more than 21 years. The
  method matters less than the plan. And the plan only works if you start.").
  The SPINE: same family, same debts, the difference is the plan (1A's two pipes: 30 vs 259 months), set up in the hook,
  raced in III, weighed in IV, its danger in VI, back in the finale. The tease (1B: the race paused at month 5; tags THE
  RACE · CHAPTER III and WHAT RESEARCH SAYS · CHAPTER IV) **must be paid off**: III shows the full race month by month (the
  avalanche wins on the math: ≈ $587 and a month), IV the twist (small wins LINKED to finishing; the best method is the one
  you finish), the finale says both beat minimums by years.
  Cut from the old video: the "Chapter n." lines, every "we / our", the subscribe line, the old promise line, the 5.0%
  delinquency figure (not spoken), "Which brings us to" (-> "Which leads to"). Merged: the old chapters 6 (the minimum trap)
  and 7 (getting help, and your plan) into VI. Re-worded (pronunciation test): the APR line ("the interest rate plus the
  fees"; Chatterbox once read "the loan's fees" as "the loan speeds").
- Voice: **Chatterbox** (`films/_kit/voice.json`), lead 0.4 s, tail **5.422 s** (`meta.json`; set by
  `scratchpad/L029/tools/set_tail.py` so the end screen is exactly the last 16.0 s from `L(97) − 0.4` = 472.979 s), one take
  per chapter, chapter pauses **2.8 s** (`gap_after` of lines 16, 28, 46, 58, 76: the turn), line 96's `gap_after` **3.6 s**
  (the finale's lift-off), breathing gaps 0.72-1.12 s on every other line (`scratchpad/L029/gaps.py`: the first build ran
  7:59 with 0.6-1.0 s gaps; every non-turn gap then got +0.12 s; the gaps are assembly only). `audio/takes/*.wav` (COMMIT
  them: Chatterbox is not deterministic across machines; a line's seed is 1000 x id), `audio/narration.m4a`,
  `audio/timing.json`, `audio/words.json` (measured word times, newer than timing.json), `audio/voice_check.json` (all 98
  lines, small.en: takes 2, 4, 5, 6 from the first build, takes 1 and 3 from the re-voice, merged) and
  `audio/voice_check_medium.json` (Whisper **medium.en, beam 5**: lines 1-16 and 29-46 (the re-voiced takes) and every line
  under 0.97 that was not number formatting). Speech 388.7 s + pauses, lead and tail; total **488.98 s (8:09.0)**.
  Pronunciation test before the build (Chatterbox + small.en and medium.en, `scratchpad/L029/tools/name_test.py`, phrases
  `scratchpad/L029/names.txt`, log `scratchpad/L029/name_test.log`, clips `scratchpad/L029/names/`): "avalanche",
  "snowball", "Kellogg", "Gal and McShane" (heard "Gall" / "Blakely": the same sounds), "Kettle, Trudel", "Experian",
  "Regulation Z", "the New York Fed", "credit counseling", "consolidation", "C-F-P-B" and "CFPB", "A-P-R" and "APR", "F-T-C"
  and "FTC" all heard right (`spoken` spells A-P-R and F-T-C with hyphens, as the brief asks; captions show APR / FTC);
  "the loan's fees" was once heard "the loan speeds" -> the APR line says "the interest rate plus the fees"; "backed" was
  once heard "batched" (a seed; the built line 75 is heard right).
  First build: small.en found 14 lines under 0.97; re-heard with medium.en, beam 5: three really misheard: line 9 "and card
  balances twenty-two billion" (both models: "card balance is $22 billion", which changes the meaning) -> "Card balances rose
  twenty-two billion."; line 14 "Picture every debt..." (medium.en: "Exure") -> "Think of every debt as a tank..."; line 40
  "While Card A waits" (small.en "Carday", medium.en "Cartier") -> "While the big card waits" (Card A was introduced as "a
  big card", line 20). Takes 1 and 3 re-voiced (`--only T01_why_debt_costs,T03_the_race`; the other 32 lines of those takes
  have the same text and seeds), re-split (`KEEP_TAKES=1`), the voice check merged. Final: small.en 86 of 98 lines ≥ 0.97
  (min 0.86); the 12 below are number formatting (22, 60, 96 "Four:" -> "4."), the spelled acronyms (72 A-P-R, 75 / 88 / 91
  F-T-C: heard APR / FTC), name spellings (47 Gall / Blakely), homophones (48 "the balances" / "the balance is", 55 "the
  snowball's" / "this snowball's"), or heard right by medium.en (6 "math", 61 "Card A's"); line 30 "sends it" is "sent it" in
  medium.en only (small.en heard "sends"): kept. Nothing is misheard. `split_takes` flags 0 lines. **THE VOICE IS FINAL. Do
  not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice` (except with `KEEP_TAKES=1`, which
  only re-splits the same takes):** every time in every chapter would move. (`hero` / `typed` may be edited; then run only
  `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L029_debt_payoff`.) md5 of the frozen files:
  `scratchpad/L029/voice_hash.txt`. Logs: `audio/chatterbox.log` (the first build, all 98 lines; a copy in `scratchpad/L029/chatterbox_v1.log`),
  `scratchpad/L029/revoice.log` (the re-voice of takes 1 and 3), `scratchpad/L029/medium.log`, `medium2.log`; the first
  takes are in `scratchpad/L029/takes_v1/`, the first build's voice check in `scratchpad/L029/voice_check_full1.json`.
- `meta.json`: title **How to Pay Off Debt Fast: Avalanche vs Snowball, Real Math** (58 characters, the old spec's; no
  clearly better one: it is the question people type), description **2,161 bytes before credits and chapters**
  (summary with search phrases, the example's terms, the honesty notes, the recreations line, 9 sources with dates (full URLs
  for the New York Fed, the G.19, the FTC and the NFCC), "For education only. Not financial advice. We don't recommend any
  lender, card or company.", 5 hashtags); as `pipeline/upload.py` `build_body` builds it with ALL 10 registered photos
  credited and the 17 chapters: **4,673 bytes** (limit 5,000; unused photos drop out at stage 4 and free room: do not
  lengthen it). Tags and localizations (es, pt, hi, id, de, fr; titles 46-57 characters) = the old spec's; `sources` (the old
  spec's 10), `disclaimer`, the old thumbnail block (its text and photo, P02's card fan; the real thumbnail is the hook
  frame, `thumb_t` 10.8 (proposed: both pipes filled, the frame still; stage 4 decides; checked only in probes)),
  `pillar` **financing_traps** (L017 has no pillar in `pipeline/remake_queue.json`; its badge is SMART FINANCING and the
  related Short 122 is financing_traps), `remake_of`, `airs`, YouTube chapters as `{"title", "line"}`: $25,000: 30 months or 21 years? (1) · Why debt costs so much (7) · The card rate: 22.36% (10) · Step one: list your debts (17) · The example household: four debts (20) · A fixed $1,000 a month (25) · Avalanche vs snowball: the rules (29) · The avalanche, month by month (33) · The snowball, month by month (38) · Final score: $587 and a month (41) · What research says (47) · Pick the one you'll finish (54) · Balance transfers and the 0% trap (59) · Consolidation loans (68) · The minimum payment trap (77) · Credit counseling and red flags (86) · Your 4-step plan (93) (0:00, 0:27, 0:44, 1:18, 1:32, 1:59, 2:24, 2:40, 3:02, 3:17, 3:46, 4:22, 4:44, 5:30, 6:15, 7:02, 7:33: the shortest is 14 s, Step one; the marker of 'The example household' sits on line 20, not 19, because L(19) − L(17) is 9.997 s); if a later stage changes nothing in the voice these times hold;
  `end_screen` {start 472.979, end 488.979, after line 96} (16.0 s; lines 97-98 are spoken under it). Scratch generator:
  `scratchpad/L029/tools/make_meta.py` (it also measures the description as upload.py builds it).
- `photos.json` + `assets/`: 10 credited photos from `assets/photos/` (CC BY 2.0 unless noted; none downloaded:
  Openverse and Wikimedia answer 429 here), graded `natural`: P01 the New York Fed's cornerstone (epicharmus), P02 a fan of
  credit cards (frankieleon), P03 a planner page with bills (trenttsd), P04 a coin into a piggy bank (Alan Cleaver), P05 a
  card terminal (JeepersMedia), P06 a card held to a terminal (rawpixel.com, **CC0**), P07 online shopping on a phone
  (Robbert Noordzij), P08 CHECK CREDIT REPORT tiles (cafecredit), P09 two people over papers (Rawpixel Ltd), P10 a family in
  silhouette at sunset (Weekend Wayfarers). Used so far: P01, P02. Planned (LAYOUT.md): P03 2A, P05 5A, P06 5D, P07 5F, P09
  6G; optional P04, P08, P10. Unused photos drop out of the credits: stage 4 removes them from photos.json. Recreations: R0
  (the pump room and everything drawn), R0b (the units and explainers), R1 (the blank DEBT LIST form). `credits.md` (draft:
  all 10 photos, R0-R1, fonts; stage 4 rewrites it).
- `LAYOUT.md`: look, world, metaphor, accent, the money's materials, the unit, time on one scale, geometry (rows, the main
  pipe, sign columns), the camera path and the turn, a panel plan for chapters 2-6 (the race side by side month by month in
  III; the minimum trap's 259 months on 1A's time scale in VI), the finale and end screen, the photo table.
- `scene.py` (scaffold: the look, the board, the caption mask, the U sign payoffs (`LabelMark` + `Flash`) and the J numerals
  (`LabelLit`), the turns, placeholders, the placeholder finale with the end-screen composition), `items.py` (this film's
  items; the docstring lists them), `probe_ch.py` (contact sheet per chapter; `L029_PROJECT=<dir>` probes a scratch copy),
  `fonts/` (Bebas Neue cond, Homemade Apple hand, Liberation Serif, Liberation Mono; LICENSES.txt).
- **Chapter 1 complete**: `chapters/ch01.py`, lines 1-16. See below.

### What chapter 1 contains (`chapters/ch01.py`, row 1, travelled RIGHT, panels 1A..1F at x = 0 ... 27,000; read its docstring)

- A (lines 1-3), **frame 0**: $25,000 (300, ink) / OWED ON FOUR DEBTS / ONE HOUSEHOLD · OUR EXAMPLE (top left) over the
  example's four glass tanks of debt ink on ONE scale (ppm 56: Card A 9 marks, Card B 1.5, the loan 4.5, the car 10), their
  taps dripping (speed in proportion to the rate), names and balances laid out dim; right DEBT-FREE IN: two empty glass
  pipes on ONE time scale (259 months = 1,580 px; ONE TICK = ONE YEAR), 30 MONTHS (270, vermilion) beside the short one and
  21+ YEARS (270, debt ink) under the long one; notes ONE MARK = $1,000 · RATES FIXED / NO NEW SPENDING · NOT FINANCIAL
  ADVICE. All on screen at t = 0 (`fade_in` 0), the camera nearly still at zoom 0.95. On "four" the tanks' names and balances
  light; on "thirty" the short pipe fills vermilion (0.45 s); on "twenty-one" the long one fills with debt ink (1.7 s: it
  takes longer) and 259 MONTHS lights; on "debts" a dashed vermilion loop round the four tanks; on "plan" A FIXED $1,000 A
  MONTH and MINIMUM PAYMENTS ONLY light. (`thumb_t` 10.8 proposed: everything lit, the frame still.)
- B (4-6) THE RACE, PAUSED: header AN EXAMPLE HOUSEHOLD · OUR SIMULATION · BOTH PAY $1,000 A MONTH · ONE MARK = $1,000; two
  rigs (ppm 46), AVALANCHE / HIGHEST RATE FIRST and SNOWBALL / SMALLEST BALANCE FIRST, four tanks each on a brass manifold, a
  MONTH dial (odometer, 000) between them. On "avalanche" its name lights and Card A's lever turns vermilion; on "snowball"
  the same for Card B; on "race" the dial runs and both rigs drain from the REAL balances (`F.bal(F.A / F.SN, k, clock(t))`)
  until month 5 lands on "first debt", where the snowball's Card B runs dry (its glass rings clean once), FIRST EMPTY: MONTH
  5 lights and the dial stops at 005; PAYS LESS INTEREST lights under the avalanche on "saves"; on "sixteen" a dashed ring
  round the avalanche's Card A (still more than half full) and FIRST EMPTY: MONTH 21; a vermilion ? between the rigs on
  "wins"; the vermilion tags THE RACE · CHAPTER III ("math") and WHAT RESEARCH SAYS · CHAPTER IV ("twist"). **Chapter III must
  finish this race and chapter IV pay off the twist.**
- C (7-9) THE BIG PICTURE: P01 (the New York Fed's cornerstone) in a brass bezel, PHOTO: THE FEDERAL RESERVE BANK OF NEW
  YORK; a tall tank (ONE MARK = $1 TRILLION) of 19.1 marks; $19.1 TRILLION (220, ink) / US HOUSEHOLD DEBT · Q3 2026 on
  "nineteen"; the cards' 1.29 marks fill vermilion at the tank's foot and CARDS: $1.29 TRILLION (150, vermilion) on "Credit";
  plates +$334 BILLION IN THREE MONTHS (+1.8%) ("three hundred") and +$22 BILLION ON CARDS, SAME QUARTER ("twenty-two");
  SOURCE: FEDERAL RESERVE BANK OF NEW YORK / HOUSEHOLD DEBT AND CREDIT · Q3 2026 · NOV 10, 2026.
- D (10-11) THE CARD RATE · CARD ACCOUNTS PAYING INTEREST: P02 (a fan of credit cards) in a bezel; a chart recorder (graph
  paper behind glass in a steel case, a pen on a carriage) draws the G.19 rates 2021 ... Q3 2026 from "expensive" to
  "twenty-two" (16.45, 17.91, 22.15, 22.89, 22.32, 22.36); 22.36% (200, vermilion) lands on "twenty-two"; 16.45% with a
  vermilion ring on the first point on "sixteen"; SOURCE: FEDERAL RESERVE G.19 · COMMERCIAL BANKS · NOV 6, 2026 / 2026: THIRD
  QUARTER, PRELIMINARY.
- E (12-14) ONE CARD, AT THE AVERAGE RATE: a big brass tap over a $5,000 tank (five marks, ppm 150: $5,000 ON A CARD / ONE
  MARK = $1,000); 22.36% ÷ 12 and ≈ 1.86% A MONTH (210, vermilion) on "one point" (THE YEAR'S RATE, SPREAD OVER 12 MONTHS);
  on "ninety" one drop forms and falls and lands as a thin vermilion band on top of the ink (the month's interest, to scale),
  ≈ $93 (300, vermilion) / INTEREST IN MONTH ONE, ON $5,000; the enamel plate EVERY MONTH, THE TAP DRIPS AGAIN on "tank"; the
  tap drips on from "dripping"; note AT THE G.19 AVERAGE CARD RATE · Q3 2026, PRELIMINARY · ROUNDED.
- F (15-16) SEVERAL DEBTS · AN EXAMPLE HOUSEHOLD · OUR SIMULATION: the four tanks again (ppm 60), their taps start dripping
  at four speeds on "different" (24% fastest, 7.5% slowest); enamel rate plates 24% / 18% / 12% / 7.5% light on "several" /
  "different"; FOUR RATES, FOUR SPEEDS OF DRIP; a clipboard with a blank sheet waits on the right from the panel's arrival;
  a vermilion ? on "start"; on "list" the DEBT LIST form prints on (a RECREATION: DEBT · BALANCE · RATE · MINIMUM, empty
  rows) and its three columns light vermilion in turn; RECREATION: AN EXAMPLE FORM; the vermilion arrow out right along the
  main pipe. Last key `E(16) − 0.15`.
- Then scene.py's turn: U1 revealed at E(16) + 0.30 (the brass cover plate jiggles and drops away: I · WHY DEBT COSTS SO MUCH
  / CARD RATE 22.36% · Q3 2026 / ≈ 1.86% ADDED EVERY MONTH, the accent line in vermilion), held, the camera follows the pipe
  round the corner down to J2 (II · ONE HOUSEHOLD, FOUR DEBTS · STEP ONE: THE LIST · AN EXAMPLE), whose numeral is repainted
  vermilion at L(17) − 0.30; chapter 2 (placeholder) lands on 2A.
- Checked (final code, final timing): `out/contact_ch01.jpg` (frame 0 and a still per line), `out/strips_ch01.jpg` (A->B,
  B->C, C->D, D->E, E->F: 8 frames each; F->U1->J2->2A: 12 frames: every glide shows the enamel wall and its plumbing between
  two panels (a gate-valve wheel, a sight glass, a water meter, gauges, a junction box) with the float leading and the
  vermilion flow filling the main pipe behind, motion-blurred; no empty frame), the 720p draft with voice
  `out/draft_ch01.mp4` (0-83 s) and frames pulled from it at the hit words (`out/draft_ch01_frames.jpg`).
  `scratchpad/L029/tools/checks.py films/L029_debt_payoff 0 79 0.2` finds nothing closer than 5 % to a side or 7 % to the top
  in a hold, nothing readable under the 74 % line, no text under 20 px caps at 1080p and no overlapping texts (it does not
  see ListForm / MonthDial / Tag texts: those were checked by eye in the stills); `rule4.py ... 1 17` finds nothing. Frame 0
  and the thumbnail candidate (10.8 s) were looked at full size at 1080p (`scratchpad/L029/hd_0.00.jpg`, `hd_10.70.jpg`).
  Fixed after the passes: the tanks' balance + rate labels were shrunk below the floor (now the balance only; rates show
  in 1F); 1B's claim plates shrank to 18.8 px (wider plates), its tank names sat on the manifold (moved down), the dashed
  ring cut the valve (smaller), the month dial drew no leading zeros (a bug in its drums); 1C/1E/1A phrases that repeated
  three spoken words (PAID OFF IN, SAVES MORE MONEY, END OF SEPTEMBER, THE FIRST MONTH, NEW YORK FED) re-worded; 1D's 22.36%
  sat on the chart's case (moved under the trace) and a long pen arm crossed the empty chart (now a pen carriage); 1F's
  right half was empty during line 15 (the clipboard now waits blank) and its column heads ran together; the empty main
  pipe was invisible against the wall (a darker glass rim, a highlight, a shadow edge); the U sign lost its corner bolts
  under LabelMark (the repainted area shrunk); ONE TICK = ONE YEAR crowded MINIMUM PAYMENTS ONLY (moved above the long
  pipe); the first draft showed 1F's form printing and its arrow only as the camera left (the form now prints on "With",
  the columns light on "list", the arrow follows at once) and the "plan" labels still lighting at the thumbnail moment (now
  lit 0.1 s before the word). The draft was rendered again with the final code.

### What stages 2-4 must know
- Keys: first `L(first) + 0.45 .. 0.55`, last `E(last) − 0.15`; arrive on a panel about 0.45 s after its first line starts,
  leave it about 0.1 s before its last line ends; the glide between two panels is 5,400 px (about 1.0 s, motion blur; the
  brass float leads the vermilion flow); holds drift zoom × 1.0 -> 1.034 and 10-35 px, the lamp (`light=`) walking to each
  line's hero, `strength` 0.28.
- **Even chapters travel LEFT** (panel A at x = 27,000, the arrow out points left); odd ones right. The J sign sits 5,400 px
  from panel A: panel A is not in the J hold, so it may be laid out at `L(first) − 0.6`.
- **No panel may arrive half-empty**: ch1 lays every panel out on arrival (full or empty tanks, dim `LitTxt`, pale `Plate`s,
  `Land(spin_from=...)` ? figures, a blank clipboard) and lights things on their words.
- Lines are quick (Chatterbox reads about 3.5 words a second): most panels have 7-14 s.
- **One scale per comparison; the materials code the money** (debt ink = owed, vermilion = the plan's payment / the aimed
  extra / the key figure, brass = plumbing, an empty tank = paid off); facts land at once (`ctx.Land`), never roll; tank
  levels driven by `F.bal(sim, k, clock(t))` are pictures of the model (fine to move: they are the real balances). **State
  the unit on every panel that shows tanks** (`F.UNIT`; `F.UNIT_T` for trillions). Keep ONE ppm for tanks compared side by
  side (1A 56, 1B 46, 1F 60; 1E's single tank 150, said ONE MARK = $1,000 beside it).
- **Example labelling**: every panel with the household's numbers says `F.EXAMPLE` (AN EXAMPLE HOUSEHOLD · OUR SIMULATION)
  somewhere on it; offers say `F.TERMS`; research says `F.LINKED`.
- `Tank(x, base, w, ppm, cap, level, t_in, drip=, tap=, open=, aim_t=, dry_t=, unit=)`: `level` may be a function of t
  (`lambda t: F.bal(F.A, k, clock(t))`), `open` too (the lever: 0 closed, 1 open), `aim_t` paints the lever vermilion,
  `dry_t` rings the glass once when it runs dry; `drip` = drops a second (or a function). The tap rises about `0.95 w` above
  the glass and the valve hangs `0.62 w` below the base: leave room (label baselines at `base + 1.0 w` or lower). `TankBand(tank,
  lo, hi, t_in)` paints a $ band inside a tank (1C's cards, 1E's month of interest). `Manifold` joins valves. `MonthDial(x,
  y, h, t_in, clock)` is a clock (it shows the true month at every moment). `TimePipe(x0, x1, y, d, t_in, t_fill, dur, rgb,
  tick)` fills left -> right. `ChartRecorder(x, y, w, h, values, t_in, t_draw, dur, y_min, y_max)` draws through the
  points in order; `.pt(i)` gives a point. `Plate(x, y, w, h, t_in, lit_t, text, style='brass'|'enamel'|'verm')`.
  `ListForm` (1F's clipboard: `form_t`, `lit`). `Bezel` + `Print(border=0.0, pin=False, sfx=False)` + `Glint` for photos
  (`photo()` in ch01.py).
- Callbacks set up in ch1: **1B's paused race and its tags THE RACE · CHAPTER III / WHAT RESEARCH SAYS · CHAPTER IV** ->
  ch3 (finish the race: MONTH 5 vs MONTH 21, 16 months) and ch4 (the twist); **1A's two time pipes (30 vs 259 months, one
  tick = one year)** -> ch6 A/B (the trap on the same time scale) and the finale; **1F's DEBT LIST clipboard** -> ch2 A (its
  columns light on "balance" / "rate" / "minimum"); **1E's dripping tap** -> ch4 F ("shrink the interest rate itself") and
  ch5 (the 0% offer stops the drip for 15 months, then 24% again); **1D's chart recorder** -> ch3 F (the snowball's extra
  interest, `F.GAP_CUM`) and ch6 (the trap's balance over 259 months).
- Sizes that read in 16:9 (world px at the panel zoom 0.899): hook 300; hero numbers 200-300; labels 92-110; headers 110;
  notes 84 (the floor: ≈ 26 px caps at 1080p); plates 110-130 high with 76-88 type; tags 84; tank widths 180-430; pipes 96;
  arrows 18; rings 10-14.
- Photos: `Bezel` (brass, four bolts) + `Print(border=0.0, pin=False, sfx=False)` + `Glint`, a PHOTO: ... note under it.
  No logo drawn; cards generic. Recreations go in `photos.json` (stage 2: none new unless drawn; stage 3: the offer letter;
  stage 4: the statement with the warning box).
- The PumpBoard is drawn LIVE when the camera is close (every zoom where the cached image would blur) and from one cached
  image far away (the finale, wide pull-backs); the main pipe's flow is drawn live close up (vermilion liquid, moving
  streaks, the float) and as a vermilion line far away. `lit_s` follows the camera.
- Sound (stage 4): the items cue their own sounds (`LabelMark` / `Flash` stamp = the cover plate dropping, `LabelLit` pop,
  `Plate` pop, `TankBand` pop, `TimePipe` slide, `ListForm` slide + pencil, `ChartRecorder` pencil, `Ping` pop). Good fits
  for this world: drips (a soft plink per drop on the hero tank), a valve's squeak and clunk on the vermilion lever, water
  running in pipes under glides, a brass clank for the cover plates, the odometer's tick, a pen's scratch on chart paper.
- The end screen: `meta.json` `end_screen` {start 472.979, end 488.979, after line 96}; the placeholder finale already
  parks the whole wall about 7.5-54 % across, 19-55 % down (the right 40 % is the dark plaster).
- `meta.json` description: 4,673 bytes as `build_body` builds it with ALL 10 photos and the 17 chapters (limit 5,000):
  do not lengthen it; unused photos drop out and free room.
- Render speed: the 720p draft of 0-83 s (2,490 frames) with 3 workers took 484 s (1.7-2.3 frames/s a worker:
  glides with motion blur are the slow part); at 1080p expect about 2.2x the pixels, so budget roughly 1.5 h for the full
  render (14,670 frames) in two sequential parts (L027 / L028's method). Probe sheets of 20 stills take about 15-25 s.
- Openverse / Wikimedia answer 429 here: reuse `assets/photos/` (the 10 in photos.json).

### Unsure (stage 1)
- The look: a pump-room control wall (eau-de-nil enamel, brass plumbing, glass tanks, a glass main pipe) is new for the
  channel; conceptually it shares the "rows of stations + a path that lights behind the camera + signs at the row ends"
  structure with L025-L028 (the scaffold the stages rely on), but no material, colour or object repeats. The "debt as a
  tank, interest dripping in" picture is our illustration (the script says "Think of every debt as a tank"). Worth a look by
  the owner (frame 0 / the thumbnail: $25,000 over the four tanks, 30 MONTHS vs 21+ YEARS on one time scale).
- 1B shows the race running from the real balances only to month 5 (where it pauses) as a tease; III must show it in full.
  The "drip speed = the rate" in 1A / 1B / 1F is a picture (no figure is read from it).
- 1C: ONE MARK = $1 TRILLION is a different unit on the same kind of tank; the panel says so.
- 1E: the vermilion band of the month's interest on the $5,000 tank is to scale (0.093 of a mark): thin on purpose.
- Pace: Chatterbox reads quickly (about 3.6 words a second); the breathing gaps were widened once (+0.12 s) to reach 8:09.
  Ch1 has 16 lines in 75.8 s, ch5 and ch6 are the longest chapters (87.8 s and 94.5 s; ch6 also holds help + the plan:
  LAYOUT suggests folding two panels).
- Line 30 "sends it" (medium.en "sent it"), line 48 "the balances" (both models "the balance is") and line 55 "the
  snowball's" ("this snowball's") were kept as homophones (meaning unchanged).
- `pillar` "financing_traps": `pipeline/remake_queue.json` has no pillar for L017; its badge is SMART FINANCING and the
  related Short 122 is financing_traps.
- The FTC line 89 says "It covers unsecured debts, and can take forty-eight months or more" ([FTC]: a debt management plan
  covers unsecured debts only; "can take 48 months or more"): exact.
- The old spec's "about eleven hundred dollars" for the card at the promo's end: the screen may say ≈ $1,100 (`BT_LEFT_S`)
  or $1,105 (`USD(BT_LEFT)`); both are asserted.

## Done (stage 2, 25 Dec 2026)

- `facts.py`: a stage-2 block at the END (lines 1-487, the MODEL BLOCK and stage 1's block, are byte-identical: `git diff`
  shows additions only; every rounding asserted; no model name shadowed). Helpers `pay(sim, k, m)` (what debt k received in
  month m: last balance + interest − this balance; asserted to sum to $1,000 every full month of A and SN) and
  `mins_due(sim, m)` (the minimums due in month m, as `simulate` works them out). 2A `LIST_COLS`; 2B-2C `RATES` (24 / 18 /
  12 / 7.5), `AVG_RATES` (22.36 card, 11.9 personal loan, 7.54 car), `AVG_CARD_S`, `ABOVE_AVG_PTS` +1.64 POINTS, `PL_AVG_S`,
  `CAR_AVG_S`, `LOAN_AVG_NOTE`; 2D `FLOOR_S` $35, `CARD_A_INT1_S` $180, `CARD_A_ONE1_S` $90, `CARD_A_MIN1_S` $270,
  `CARD_A_INT_EQ` $9,000 × 24% ÷ 12, `CARD_A_ONE_EQ` 1% × $9,000, `CARD_A_SUM_EQ`, `CARD_B_MIN1_S` $37.50; 2E `MINS_DUE_A`
  (the avalanche run's minimums due, months 1-30: $727.50 falling to $260), `MIN_TOTAL_2S` $727.50, `EXTRA1_2S` $272.50,
  `EXTRA_EQ` $1,000 − $727.50 = $272.50, `DIAL_MAX` / `DIAL_STEP` (the pump's dial, $0-$1,200); 2F `FLOW_PX` 0.30 (world px of
  liquid width per $ a month: ONE width scale), `PAY1`; 3A `AVAL_POS` / `SNOW_POS` (the order badges); 3B `ROLL_M0` / `ROLL_M1`
  (months 4 / 6), `ROLL_B_S` ≈ $318 (Card B's month-4 payment), `ROLL_L0_S` $160 -> `ROLL_L1_S` ≈ $483 (the loan's month-6
  payment, after Card B's roll), `ROLL_X_S` ×3.0; 3C / 3E `PAID_A_S` / `PAID_S_S` (MONTH 21 ... / MONTH 26 ...); 3D
  `CROSSED_A` (debts at $0 after each month: 0 for months 0-20, 1 at 21), `NONE_MONTHS_S` 20 MONTHS, `A_M20_LEFT_S` $145 (Card A
  after month 20); 3E `GAP_TICKS` / `GAP_TICK_S` ($0-$600); 3F `A_MONTHS_S` / `SN_MONTHS_S`, `MONTH_MORE_S` AND 1 MONTH,
  `INT_CAP` 5,500 (the interest cylinders), `FIRST_EMPTY_S` (1B's plates). `python3 films/L029_debt_payoff/facts.py`: every
  assert passes.
- `items.py` (docstring updated): optional arguments on old items, defaults unchanged (chapter 1 renders as before):
  `Plate(pre=)`, `ListForm(col_size=, title_size=, fill=)`, `ChartRecorder(dots=, u_fn=)`, `TimePipe(frac=)`. New:
  `RateGauge`, `RateRail`, `EngravedPlate`, `BigValve`, `Pump`, `FlowPipe`, `Fitting`, `Badge`, `MonthCells` (see the
  docstring).
- `chapters/ch02.py`, `chapters/ch03.py` (each docstring lists its panels and hits).
- `script.json`: `hero` / `typed` of lines 17-46 rewritten to what is built (`scratchpad/L029/s2/heroes_s2.py`: it asserts
  text / spoken / gap_after / id / fact_notes and every other line unchanged; `git diff` shows only hero / typed lines);
  `beats.md` re-made with `make_beats.py` (0 warnings, 8:09.0). The voice files are untouched (md5 of `audio/takes/*.wav`,
  `timing.json`, `words.json`, `narration.m4a` checked against the pre-stage copy: `scratchpad/L029/s2/voice_md5_before.txt`).
- `photos.json` / `credits.md` / `meta.json`: unchanged (P03 was already registered; nothing new drawn that looks like a
  document except 1F's DEBT LIST form, R1, which 2A reuses).

### What chapter 2 contains (`chapters/ch02.py`, row 2, travelled LEFT: 2A at x = 27,000 ... 2F at x = 0)
- A (17-18) STEP 1 · THE LIST: P03 (a planner page with bills and pay days) in a brass bezel, PHOTO: ... and RECREATION: THE
  FORM, AN EXAMPLE notes; a vermilion STEP 1 plate on "one"; 1F's DEBT LIST clipboard comes back bigger, printed: BALANCE /
  RATE / MINIMUM light on their words; on "All of them" its four rows fill with grey pencil strokes (rows, no words); a
  vermilion tick on "place".
- B (19-21) THE TWO CARDS: EXAMPLE HOUSEHOLD · OUR SIMULATION on "example" (not F.EXAMPLE here: "an example household" is
  spoken in line 19); the enamel plate NUMBERS: OURS · RATES: NEAR REAL AVERAGES on "realistic"; two empty tanks (ppm 66, no
  taps) fill: Card A to 9 marks / $9,000 on "nine", Card B to 1.5 / $1,500 on "fifteen"; a big RATE GAUGE (CARD RATES · %
  A YEAR, 0-30) whose needles A / B swing to 24% on "twenty-four" and 18% on "eighteen"; the national average marked in
  vermilion on the dial on "national": NATIONAL AVERAGE 22.36% · +1.64 POINTS (CARD A); notes ONE MARK = $1,000 ·
  NATIONAL AVERAGE: FEDERAL RESERVE G.19, Q3 2026 (P) · CARD ACCOUNTS PAYING INTEREST · COMMERCIAL BANKS.
- C (22) THE LOANS: one horizontal RATE RAIL 0-25% (THIS HOUSEHOLD: the cards' pointers grey from arrival, the loans'
  pointers drop in on "twelve" / "seven" with 12% / 7.5%; the Fed's averages tick under it in vermilion on "average", 11.9%
  / 7.54%, THE FED'S AVERAGES · Q3 2026 (P)); the two loan tanks (same ppm as 2B) fill on "personal" / "car", $4,500 /
  $10,000; notes 24-MONTH PERSONAL LOAN · 60-MONTH NEW CAR LOAN · Q3 2026 (P) and SOURCE: FEDERAL RESERVE G.19 · COMMERCIAL
  BANKS · NOV 6, 2026.
- D (23-24) THE MINIMUMS, MONTH 1: Card A's drain valve CLOSE UP (CARD A · $9,000 painted on its glass); the engraved brass
  plate CARD MINIMUM / INTEREST + 1% OF BALANCE / NEVER UNDER $35 / OUR ASSUMPTION (vermilion) on "formula"; $9,000 × 24% ÷
  12 = $180 on "interest", 1% × $9,000 = $90 on "one percent", a vermilion ring round NEVER UNDER $35 on "thirty-five", $180
  + $90 = $270 (vermilion, MONTH 1) after "dollars" and the valve's lever opens, a grey stream runs; right: the loans' two
  valves open on "fixed" (PERSONAL LOAN · FIXED / CAR LOAN · FIXED), $160 / $260 EACH MONTH land on their words.
- E (25-26) THE PUMP: the four tanks (ppm 46) on one manifold into a brass PUMP (flywheel turning) under a big dial ($ A
  MONTH, $0-$1,200); $25,000 OWED IN ALL on "twenty-five"; the dark needle to ≈ $728 (MINIMUMS DUE, IN MONTH 1 · DARK
  NEEDLE) on "seven hundred"; THEY PAY $1,000 and the vermilion needle on "one thousand"; on "every month" a vermilion lock
  pin goes through the bezel (LOCKED · EVERY MONTH); on "minimums fall" the dark needle sinks through the avalanche run's
  minimums due (THE DARK NEEDLE SINKS / MONTHS 1–28, SIMULATED) while the locked needle stays.
- F (27-28) MONTH 1 · WHERE THE $1,000 GOES · WIDTH = DOLLARS, ONE SCALE: four grey flows (CARD A · $270, CARD B · $37.50,
  LOAN · $160, CAR · $260; $270 + $37.50 + $160 + $260 = $727.50) and the vermilion EXTRA join a brass header into the
  $1,000 A MONTH, TO THE PUMP (all flowing right, toward 2E's pump); the extra fills, $1,000 − $727.50 = $272.50 and ≈ $272
  EXTRA · MONTH 1 on "two hundred"; its pipe ends in a T: a vermilion ? on "question"; on "split" the two arms fill
  vermilion out of the T, AVALANCHE / SNOWBALL; the arrow out LEFT. Last key `E(28) − 0.15`. Then U2 ($25,000 · MINIMUMS ≈
  $728 / $1,000 FIXED: ≈ $272 EXTRA), J3.

### What chapter 3 contains (`chapters/ch03.py`, row 3, travelled RIGHT: 3A at x = 0 ... 3F at x = 27,000)
- A (29-30) THE TWO RULES: two rigs side by side (ppm 44, full, month 0), AVALANCHE / SNOWBALL (lit on their names); AIM:
  HIGHEST RATE on "highest" (Card A's lever vermilion, a dashed ring, its 24% vermilion; the rates under the tanks) and AIM:
  SMALLEST BALANCE on "smallest" (Card B's lever, $1,500 vermilion; the balances under the tanks); round enamel badges on the
  glass give each rig's order (1-4; the first vermilion), lit on "first"; VS; notes (the number on each tank = the order).
- B (31-32) THE ROLL · THE SNOWBALL'S FIRST, MONTHS 3–9: four tanks draining from the real snowball balances on a month
  dial (held at 5 between "gone" and "rolls"); every payment is a flow out of its valve into a brass header to the pump
  (width = dollars, one scale); on "every minimum" the valves open and the flows run (grey minimums, Card B vermilion:
  ≈ $318), RULE 1: ALL MINIMUMS PAID; on "gone" Card B runs dry (month 5, as 1B showed: the glass rings, MONTH 5, its lever
  closes and its flow stops); on "rolls" a vermilion arrow runs along the header to the loan, whose lever turns vermilion
  and whose flow widens from $160 to ≈ $483, RULE 2: A FREED PAYMENT MOVES ON; on "speed" THE LOAN'S PAYMENT ×3.0 and the
  loan drains faster (months 6-9). Note: THE AVALANCHE ROLLS THE SAME WAY.
- C (33-35) THE AVALANCHE: one rig (ppm 62, taps dripping while a balance is left) runs months 0 -> 30 on a big dial,
  keyed so 21 / 23 / 25 / 30 land on their words; EXTRA AIMED AT: CARD A · 24% and its lever on "Card A"; at each dry moment
  the glass rings, MONTH 21 / 23 / 25 / 30 lands on its plate (MONTH ?? before) and a vermilion arrow runs along the
  manifold to the next aimed tank, whose lever turns vermilion.
- D (36-37) 20 MONTHS, NOTHING CROSSED OFF: twenty small cells (months 1-20; in each, the avalanche's four balances after
  that month as little glass columns on one scale) fill in a sweep from "Notice"; a START cell (month 0); 20 MONTHS
  (vermilion) on "twenty"; MONTH 20: CARD A STILL OWES $145 and a ring on that column on "single"; CROSSED OFF: 0 on
  "crossed"; the 21st cell (Card A empty, a vermilion tick, 21) shows with a ring on "going".
- E (38-40) THE SNOWBALL: the same kind of rig (ppm 50, no taps) runs 0 -> 31 (5 / 14 / 26 / 31 on their words, plates,
  roll arrows); EXTRA AIMED AT: CARD B · $1,500; then a chart recorder: INTEREST PAID SO FAR: SNOWBALL MINUS AVALANCHE on
  "cost", UNTIL MONTH 26: CARD A UNPAID, AT 24% on "waits"; the pen draws `F.GAP_CUM` month by month ($0 / $200 / $400 on a
  $0-$600 grid) from "While", reaching month 26 on "growing" and flattening on "stops" (a ring at month 26, 26 in vermilion).
  ≈ $587 is NOT shown here (it is spoken in line 43).
- F (41-46) FINAL SCORE: two interest cylinders on one scale (ppm 150, ONE MARK = $1,000): AVALANCHE / 30 MONTHS on
  "thirty", it fills to 4.47 marks and ≈ $4,470 lands on "four"; SNOWBALL / 31 MONTHS on "thirty-one", 5.06 marks, ≈ $5,055
  on "five"; a dashed vermilion level line, the snowball's extra 0.59 marks turn vermilion and ≈ $587 (THE AVALANCHE'S
  SAVING) on "five hundred", AND 1 MONTH on "a month"; MATH WINNER: AVALANCHE on "wins"; ≈ 13% MORE (INTEREST, SNOWBALL VS
  AVALANCHE) on "thirteen"; FIRST TANK EMPTY · MONTHS, ONE SCALE: two glass time pipes (0-31) fill to MONTH 5 (vermilion,
  snowball) and MONTH 21 (debt ink, avalanche) on "win", a vermilion bracket and 16 MONTHS on "sixteen" (1B's tease paid
  off); a vermilion ? on "matter"; the tag WHAT RESEARCH SAYS · CHAPTER IV on "Researchers" (1B's tag); the arrow out RIGHT.
  Last key `E(46) − 0.15`. Then U3 (AVALANCHE: ≈ $587 LESS INTEREST / SNOWBALL: FIRST WIN 16 MONTHS SOONER), J4.

### Checked (stage 2, final code)
- `out/contact_ch02.jpg` (a still per line + 2A's arrival and 2F's split) and `out/contact_ch03.jpg` (a still per line + the
  roll, a mid-run avalanche, the 3D sweep, the chart mid-draw); `out/strips_ch02.jpg` (the turn 1->2 in 12 frames, A->B, the
  2B hold, C->D, D->E, E->F, the turn 2->3 in 12) and `out/strips_ch03.jpg` (B->C of ch2, A->B ... E->F of ch3, the turn
  3->4 in 12 to the ch4 placeholder): every glide shows the enamel wall and its plumbing between panels with the float
  leading and the vermilion flow filling behind, every panel arrives laid out (dim labels, ?-figures, empty tanks, blank
  plates), the joins J2 -> 2A, J3 -> 3A and U3 -> J4 are clean.
- 1080p stills looked at full size (`scratchpad/L029/s2/hd/hd_*.jpg`): 2A, 2B, 2C, 2D, 2E, 2F, 3A, 3B, 3C, 3D, 3E, 3F.
- 720p drafts with voice: `out/draft_ch02.mp4` (75-146 s: 1F's last line, U1, J2, chapter 2, U2, J3, 3A) and
  `out/draft_ch03.mp4` (140-229 s: 2F, U2, J3, chapter 3, U3, J4, the ch4 placeholder); frames at the hit words:
  `out/draft_ch02_frames.jpg`, `out/draft_ch03_frames.jpg`.
- `scratchpad/L029/tools/checks.py films/L029_debt_payoff 76 226 0.2`: 0 findings (it also sees the new items' texts:
  `texts_for_check` on RateGauge, RateRail, EngravedPlate, BigValve, Pump, Badge, MonthCells); `rule4.py ... 1 46`: nothing.
  `make_beats.py`: 0 warnings. Texts it cannot see: ListForm heads (92 world px, ≈ 29 px caps), MonthDial digits (big) and
  its small MONTH label (as in 1B), Tag (84).
- Rule-5 traps avoided while writing: "an example household" (19: the 2B header drops "AN"), "of the balance" / "balance, at
  least" / "a common formula" / "the month's interest" (23: the formula plate says INTEREST + 1% OF BALANCE · NEVER UNDER
  $35), "$260 a month" (24: EACH MONTH), "smallest balance first" (30: AIM: SMALLEST BALANCE), "all the extra" / "the extra
  goes" (33), "the snowball's extra interest" (40: INTEREST PAID SO FAR: SNOWBALL MINUS AVALANCHE), "on the math alone" (44:
  MATH WINNER), "extra in month" (27: ≈ $272 EXTRA · MONTH 1).
- Fixed after the passes: 2B's names sat on the note line (notes moved under the gauge); 2D was three crowded columns with
  the valve over the header (re-laid: a bigger valve, the formula plate and the worked month in the middle, bigger fixed
  valves right; the ring round NEVER UNDER $35 drew under the plate: z raised); 2C's FED'S AVERAGES label sat on 11.9%; 2E's
  right column ran off the panel (the pump moved left) and its sink note was 15 px caps (re-worded, 84); 2F's header touched
  the 7 % line; 2F's arms filled toward the T after the camera left (now out of the T, from just before "split"); the big
  pipes to the pump ran onto the bezel (shortened); 3A's two note lines overlapped and its badges were 19.6 px caps
  (bigger); 3B's flows looked like bottles (square-cut glass), its labels sat beside the flows over the next one (now under
  the header), the $160 / ≈ $483 overlap while fading, the roll arrow under the header (now along it) and THE LOAN'S PAYMENT
  ran into TO THE PUMP; 3C / 3E's roll arrows crossed the tank names (now along the manifold); 3E's $600 label sat in the
  chart's case and two chart labels overlapped the trace (now titles above the chart, the month-26 mark on the axis); 3F's
  source note was 16 px caps (two lines); "VERMILION LEVER = WHERE THE EXTRA GOES" repeated line 33 (re-worded).

### What stages 3-4 must know (from stage 2)
- Same key pattern as ch1 (first key `L(first) + 0.45`, last `E(last) − 0.15`, glides about 1.0-1.5 s; holds drift zoom ×
  1.0 -> 1.03 and 10-28 px, the lamp walking; even chapters drift −x). Panel A of a chapter is laid out at `L(first) − 0.6`.
- **Chapter IV must open on 3F's open question** ("Does that matter? Researchers have actually tested it."): 3F ends on a
  vermilion ? and the tag WHAT RESEARCH SAYS · CHAPTER IV (1B's tag, `kit.Tag(..., rgb=VERM, text_rgb=white)`, 84): bring
  it back on 4A. 4C's "the avalanche still ≈ $587 cheaper" can reuse 3F's two interest cylinders: `Tank(x, base, 300, 150.0,
  F.INT_CAP, F.A["interest"] / F.SN["interest"], t, valve=False, tap=False)` + `TankBand(tank_S, F.A["interest"],
  F.SN["interest"], t, rgb=VERM)`.
- **Callbacks available**: 2E's PUMP with its locked dial (`Pump(x, y, r, t_in, mins(t), pays(t), lock_t=)`) -> 6E ("keep
  the first month's $728 fixed": lock the dial at `F.MIN_TOTAL`; the dark needle = `F.mins_due(F.MO, m)` sinking is the
  trap: add a series in facts for MO / FX if needed); 2F's width-scaled flows (`FlowPipe`, `F.FLOW_PX` = 0.30 px per $ a
  month) -> 5F / 6C if payments are compared; 2D's close-up valve + engraved plate (`BigValve`, `EngravedPlate`) -> 5B's
  offer terms or 6I's four numbered valves; 3B's roll -> 6I's ROLL IT ON; 2B's rate gauge (`RateGauge`) -> 5E (11.9% vs
  22.36%) or 4F's "turn the rate down"; 2C's rate rail (`RateRail`) -> 5E; 3D's month cells (`MonthCells`) -> 6A/6B if the
  trap needs months; 3E's chart recorder (`ChartRecorder(dots=False, u_fn=)` for a long monthly series).
- Panel types used in ch2-3 (vary them in ch4-6): a photo + a returning clipboard (2A); two tanks + a big rate gauge (2B);
  a rate rail + two tanks (2C); a close-up valve + engraved formula + worked arithmetic + two small valves (2D); four tanks
  on a manifold into a pump with a locked dial (2E); width-scaled flows + a T-junction (2F); two rigs with order badges (3A);
  a roll on width-scaled flows + a dial (3B); one rig running with plates + a big dial (3C); 20 small-multiple cells (3D); a
  rig + a chart recorder (3E); two interest cylinders + a verdict plate + two time pipes with a bracket (3F).
- Sounds the new items cue (stage 4): `RateGauge` tick (each needle), `RateRail` tick (each marker), `EngravedPlate` pop,
  `BigValve` click (aim) / pop, `Pump` click + a soft stamp (the lock pin), `FlowPipe` slide (fill), `Badge` (silent: many),
  `MonthCells` tick per cell (twenty in 0.85 s: thin them or mute with sfx=False if it chatters). Good fits: a valve squeak
  on 2D's lever and 3C/3E's vermilion lever moves, water in pipes under 2F / 3B, a soft clunk at each dry tank (3C / 3E).
- `ctx.W` words met: W(23, "dollars") (the $270), W(27, "two hundred"), W(33, "Card A"), W(41, "four") ("four thousand"),
  W(42, "five") ("five thousand"), W(43, "five") ("five hundred"), W(43, "a month"), W(45, "win").
- Render speed (720p, 3 workers): ch2's 71 s (2,130 frames) in 387 s, ch3's 89 s (2,670 frames) in 471 s (1.8-2.3
  frames/s a worker); probe sheets of 12-31 stills take 5-25 s; `checks.py` over 226 s takes about 30 s.

### Unsure (stage 2)
- 2B: NUMBERS: OURS · RATES: NEAR REAL AVERAGES rests on Card A vs the national card average and the loans vs the Fed's
  loan averages (asserted); Card B's 18% has no reference average in the old research (none is claimed for it).
- 2E: the dark needle's sink is the avalanche run's minimums due, months 1-28 (`F.MINS_DUE_A`), said on the panel; the
  tanks beside it stay full (the household at the start).
- 3B: the roll is shown with the snowball's first roll (months 3-9; Card B gone at month 5 as in 1B), not the avalanche's
  (its first roll, month 21, is 3C's payoff); ≈ $318 / ≈ $483 / ×3.0 are the model's payments (`F.pay`), asserted.
- 3C / 3E: the month dials run at uneven speeds (keyed to the spoken months: 0 -> 21 in 4.9 s, 21 -> 23 in 2.7 s ...); each
  shows the true simulated month at every moment.
- 3D: a cell column never shows less than 6 world px of ink while its balance is above $0 (month 20's Card A, $145, would be
  3 px): a drawing convention so "not crossed off" stays visible; the $145 is said in type.
- 3E: the chart's top grid line is $600 (unlabelled; $0 / $200 / $400 labelled); the trace still rises a little after month 26
  (≈ $572 -> ≈ $587, the car's last months): "then it stops" is shown as a flattening, as the stage-1 assert describes.

## Done (stage 3, 25 Dec 2026)

- `facts.py`: a stage-3 block at the END (everything above it, the MODEL BLOCK and the stage-1 and stage-2 blocks, is
  byte-identical: `diff` against the pre-stage copy shows additions only; every rounding asserted; no model name shadowed).
  4A `SRC_GM_K` (KELLOGG SCHOOL OF MANAGEMENT SUMMARY · AUG 7, 2012), `GM_HL` (the two highlighted spans of `GM_QUOTE`),
  `GM_FIG` / `GM_FIGS` / `GM_FIG_S` (ONE FIGURE = 100 PEOPLE, 60 figures); 4B `SRC_KT_H`; 4C `STUDY_KIND` (FIELD DATA +
  LAB STUDIES); 4C-4D `SAVE_MORE_S` / `SAVE_LESS_S` (≈ $587 MORE / LESS); 4E `ZERO_S` ($0); 5B `BT_TERMS` (0% INTRO RATE,
  15 MONTHS · 3% TRANSFER FEE · 24% AFTER: NOT "0% FOR 15 MONTHS", which is the voice's own words in line 61), `FEE_EQ`
  (3% × $9,000 = $270), `BT_BAL0` / `BT_BAL0_S` ($9,270), `BT_PLUS_S` (+ $270), `BT_PROMO_S` (15 MONTHS AT 0%); 5C `BT_INT`
  (≈ $2,303), `BT_SAVE` / `BT_SAVE_S` (≈ $1,900: the old spec's "about one thousand nine hundred less"), `BT_MONTHS_S` (28
  MONTHS), `SOONER_S` (2 MONTHS SOONER), `BT_A_HIST` (Card A under the offer, months 0-15, the model's BT run),
  `BT_END_S` (MONTH 15: THE 0% ENDS); 5D `LONE_HIST` (the model's own minimum-only loop month by month, ends at `lone`
  ≈ $7,973), `LONE_MIN1`, `BACK_S` (BACK TO 24%), `MIN_ONLY_S`, `CFPB_BUY_Q` (“MAY GET DINGED WITH REGULAR INTEREST CHARGES
  RIGHT AWAY”: [CFPB]'s own words), `CFPB_PAYOFF` (PAY OFF PROMOTIONAL BALANCES BEFORE THE PROMOTION ENDS); 5E `CONS_N` (24,
  re-asserted against `CONS_PMT`), `CONS_TERMS_S` ($10,500 · 24 MONTHS · 11.9%), `CONS_MARKS` (10.5), `RATE_CMP` (11.9 vs
  22.36, `DOUBLE_S` re-asserted); 5F `APR_EQ` (APR = RATE + FEES), `FTC_HOME_Q` (“YOU COULD LOSE YOUR HOME”: [FTC]'s own
  words), `CARDS_ZERO_S` (CARDS KEPT AT $0). `python3 films/L029_debt_payoff/facts.py`: every assert passes.
- `items.py` (docstring updated): `Faucet(on=, wheel=)` (optional; defaults unchanged, 1E renders as before: `on(t0)`
  decides whether a drop due at t0 forms, `wheel(t)` turns the handle). New: `Excerpt`, `People`, `Chain`, `TwoWayValve`,
  `FinishFlag`, `TurnArrow`, `Warn`, `HandWheel`, `PipeRun`, `CardBlank`, `OfferLetter`, `PromoTimer`, `HomeGauge` (see the
  docstring) and a helper `_house`.
- `chapters/ch04.py`, `chapters/ch05.py` (each docstring lists its panels and hits).
- `script.json`: `hero` / `typed` of lines 47-76 rewritten to what is built (`scratchpad/L029/s3/heroes_s3.py`: it asserts
  text / spoken / gap_after / id / fact_notes and every other line unchanged; a diff against the pre-stage copy shows
  only hero / typed of 47-76); `beats.md` re-made with `make_beats.py` (0 warnings, 8:09.0). The voice files are untouched
  (md5 of `audio/takes/*.wav`, `timing.json`, `words.json`, `narration.m4a` checked against
  `scratchpad/L029/s3/voice_md5_before.txt`).
- `photos.json`: recreations R2 (4A's typed card with the paper's words, RECREATION), R3 (5B's example offer letter,
  RECREATION, no lender), R4 (5A's two generic cards), R5 (the chapter IV-V explainers: the figures, the rigs, the chain,
  the three-way valve, the finish flag, the timer, the roll into one loan tank, the gauge with a house). The photo list is
  unchanged. Photos now used: P01, P02, P03, P05 (5A), P06 (5D), P07 (5F). P04 (piggy bank) is NOT used (stage 4 may use
  it or drop it). Recreations do not enter the YouTube description (`pipeline/upload.py` credits photos only).

### What chapter 4 contains (`chapters/ch04.py`, row 4, travelled LEFT: 4A at x = 27,000 ... 4F at x = 0)
- A (47-48) GAL & MCSHANE · 2012: the tag WHAT RESEARCH SAYS · CHAPTER IV (3F's tag, back, from arrival) top left; GAL &
  MCSHANE (170) on "Gal", 2012 · KELLOGG SCHOOL OF MANAGEMENT on "Kellogg"; ≈ 6,000 PEOPLE (210, vermilion) lands on "six"
  and sixty small figures (15 x 4) ink in a sweep (ONE FIGURE = 100 PEOPLE); ENROLLED IN DEBT SETTLEMENT on "debt"; right:
  `Excerpt`: the paper's own words (`F.GM_QUOTE`, with curly quotes, wrapped in six typewriter lines) on a card behind
  glass in a brass frame, label plate THE PAPER'S OWN WORDS; the vermilion highlighter sweeps “closing debt accounts” on
  "Closing" and “predicted successful debt elimination” on "predicted"; notes SOURCE: GAL & MCSHANE · JOURNAL OF MARKETING
  RESEARCH · 2012 · KELLOGG ... SUMMARY · AUG 7, 2012 / RECREATION: THE CARD, WITH THE QUOTE AS PUBLISHED · FIELD DATA: LINKED
  TO, NOT PROOF.
- B (49-51) KETTLE, TRUDEL, BLANCHARD & HÄUBL · 2016 on "Kettle"; two rigs of the example's four tanks (ppm 38, an
  ILLUSTRATION, said): ONE ACCOUNT AT A TIME (lit on "one"): on "Focusing" Card B's valve opens wide (vermilion lever) and one
  thick vermilion flow runs into a brass header; SPREAD ACROSS ALL FOUR (on "spreading"): four valves half-open, four thin
  flows (one width scale) and the plate THE SAME MONEY, SPLIT FOUR WAYS; MORE MOTIVATION (plate) under the focused rig on
  "boosted"; on "smallest" a dashed ring round its smallest tank and MOST OF ALL: THE SMALLEST TANK (vermilion).
- C (52-53) TWO CAVEATS (vermilion badges 1 / 2 on "Two" / "caveats"): 1 · WHAT THE STUDIES SHOW on "These": the plates
  SMALL WINS and FINISHING joined by a brass `Chain` on "link" (LINKED); the vermilion plate LINKED TO, NOT PROOF on "prove"
  and FIELD DATA + LAB STUDIES: A LINK, NOT THE CAUSE; 2 · THE MATH STAYS THE SAME on "math": 3F's two interest cylinders
  return (ppm 120, ≈ $4,470 / ≈ $5,055 static: a callback), a dashed level line, the snowball's extra turns vermilion and
  ≈ $587 (LESS FOR THE AVALANCHE) lands on "costs"; notes INTEREST PAID IN ALL · AN EXAMPLE HOUSEHOLD · OUR SIMULATION · ONE
  MARK = $1,000 / CHAPTER III'S RESULT, UNCHANGED · LINKED TO, NOT PROOF.
- D (54-55) WHICH WAY FOR YOU? (on "rule"): THE EXTRA, EACH MONTH rises (vermilion) into a brass `TwoWayValve`; IF YOU'LL
  STAY ON TRACK on "stick"; on "avalanche" its vermilion lever swings left and that arm fills: AVALANCHE · LEAST INTEREST ·
  ≈ $587 LESS; IF A QUICK FIRST WIN HELPS on "early"; on "snowball's" the lever swings right, the left arm empties and the
  right fills: SNOWBALL · FIRST WIN 16 MONTHS SOONER · ≈ $587 MORE (on "cost").
- E (56) the line as a PICTURE (nothing typed of it): the example's four tanks (ppm 64) drain through one manifold into a
  pipe (AVALANCHE / OR / SNOWBALL lit on "method"), the vermilion flow runs right to a chequered `FinishFlag` that springs up
  on "finish", the last tank rings dry and $0 OWED (230, vermilion) lands; PICTURED: EVERY TANK EMPTY. A short beat: the
  camera holds 272.37-273.92 (line 56 is 1.7 s; its 1.12 s gap is used).
- F (57-58) 1E's tap returns (`Faucet`, dripping fast) over Card A's tank (CARD A · $9,000, 24% A YEAR on "rate", THE DRIP =
  THE RATE); on "shrink" a vermilion `TurnArrow` round its wheel (the wheel turns) and a vermilion ?; on the tap's brass supply
  pipe two gate valves (`HandWheel`) light vermilion with their plates on "balance" / "consolidation": BALANCE TRANSFER /
  CONSOLIDATION LOAN; THE PITCH: A LOWER RATE on "pitch"; a vermilion tick under each on "help", a `Warn` triangle on "traps";
  the tag LOWER THE RATE? · CHAPTER V; the vermilion arrow out LEFT. Last key `E(58) − 0.15`. Then U4 (SMALL WINS: LINKED TO,
  NOT PROOF / PICK THE ONE YOU'LL FINISH), J5.

### What chapter 5 contains (`chapters/ch05.py`, row 5, travelled RIGHT: 5A at x = 0 ... 5F at x = 27,000)
- A (59-60) BALANCE TRANSFER (on "balance"): P05 (card terminal) in a bezel, PHOTO: A CARD TERMINAL AT A SHOP COUNTER; two
  `CardBlank`s (OLD CARD navy, NEW CARD cream; no logo): on "moves" debt ink runs through a glass pipe from the old to the new
  card; HIGH RATE on "card", LOW OR 0% · FOR A WHILE (vermilion) on "low"; on "fees" a brass FEE plate on the pipe lights with a
  ping; 3%–5% (250, vermilion) lands on "three", TYPICAL TRANSFER FEE, OF WHAT YOU MOVE, SOURCE: EXPERIAN · SEP 28, 2026; note
  CARDS DRAWN GENERIC: NO REAL CARD OR LENDER · FOR EDUCATION ONLY · NOT FINANCIAL ADVICE.
- B (61-62) the example offer: `OfferLetter` in a brass bulldog clip (TRANSFER OFFER; terms highlighted: 0% INTRO RATE, 15
  MONTHS on "zero", 3% TRANSFER FEE on "three", 24% AFTER after "fee"); right: Card A's tank (ppm 82) under the tap: CARD A
  on "Card", $9,000 on "nine"; the drip STOPS on "zero" (`Faucet(on=)`, a turn arrow on the wheel), 15 MONTHS AT 0% (vermilion
  plate) on "fifteen"; 3% × $9,000 = $270 on "fee"; + $270 (210, vermilion) lands on "two hundred" and is poured in (a vermilion
  stream, then a $270 band on top of the ink); NEW BALANCE $9,270 on "balance"; notes RECREATION: THE OFFER LETTER (AN
  EXAMPLE), NO REAL LENDER · ONE MARK = $1,000 / AN EXAMPLE · YOUR TERMS WILL DIFFER · WE DON'T RECOMMEND ANY LENDER, CARD OR
  COMPANY.
- C (63-64) SAME PLAN, WITH THE 0% OFFER: one floor, one scale (ppm 112): interest + fee cylinders NO OFFER (fills, ≈ $4,470
  on "four") and 0% OFFER (≈ $2,570 on "two"; its $270 FEE a vermilion band at the bottom), ≈ $1,900 LESS (not spoken: lands
  0.45 s after ≈ $2,570); DEBT-FREE IN 28 MONTHS on "Debt-free", 2 MONTHS SOONER on "two"; right: Card A's tank under the offer
  (cap 9,500: the tallest glass, its top about 6 % below the frame top) drains months 0 -> 15 on a `MonthDial` (vermilion
  lever, no drip: 0%), ≈ $1,100 (STILL ON CARD A) lands on "eleven" beside the ink, MONTH 15: THE 0% ENDS on "promo"; notes
  F.TERMS + the offer's terms / AN EXAMPLE HOUSEHOLD · OUR SIMULATION · THE SAME $1,000 A MONTH · ONE MARK = $1,000.
- D (65-67) THE TRAP: the same tank ($9,270, ppm 62) under the tap, with a `PromoTimer` (0-15 months) beside it: MINIMUM
  ONLY on "minimum", the timer runs 0 -> 15 to "later" while the ink barely falls (`F.LONE_HIST`), ALMOST $8,000 (STILL OWED
  AT MONTH 15) on "eight"; on "back" the tap opens (turn arrow) and drips fast; BACK TO 24% on "twenty-four"; right: P06
  (CC0), PHOTO: A CARD HELD TO A TERMINAL, NEW PURCHASES: on "new" and the CFPB's own words (two lines, vermilion) on
  "charged"; notes MINIMUM: 1% OF BALANCE, AT LEAST $35 (OUR ASSUMPTION) / CFPB: PAY OFF PROMOTIONAL BALANCES BEFORE THE
  PROMOTION ENDS / CFPB · UPDATED JUN 25, 2026 / AN EXAMPLE · YOUR TERMS WILL DIFFER.
- E (68-71) CONSOLIDATION LOAN (on "consolidation"): Card A's and Card B's tanks (ppm 52, taps dripping) roll into one loan
  tank on "rolls" (their ink runs through a brass header into it: 10.5 marks; 1 s, a picture); ONE FIXED PAYMENT and the
  loan's vermilion lever on "fixed"; right: two glass rate bars on one scale (0-25%, `TimePipe(frac=)`): 24-MONTH PERSONAL
  LOAN · FED AVERAGE fills vermilion, 11.9% on "eleven"; CARD ACCOUNTS CHARGED INTEREST · G.19 fills debt ink, 22.36% on
  "twenty-two"; a vermilion bracket and ×1.88 on "double"; $10,500 · 24 MONTHS · 11.9% on "ten"; ≈ $494 A MONTH (180,
  vermilion) on "four"; notes AN EXAMPLE · YOUR TERMS WILL DIFFER · WE DON'T RECOMMEND ANY LENDER, CARD OR COMPANY /
  AVERAGES: FEDERAL RESERVE G.19 · ... · Q3 2026 (P) · ONE MARK = $1,000. (5E holds 4 lines, 21 s; 5F 5 lines, 20 s: LAYOUT's
  5F was 71-76.)
- F (72-76) the engraved plate COMPARE THIS / APR = RATE + FEES on "A-P-R" (CFPB · ASK CFPB #733); P07 (shopping on a
  phone) under it; the loan tank and the two card tanks, empty: CARDS KEPT AT $0 and two vermilion ticks on "zero"; on "Run"
  the ticks go and the card tanks fill again (an illustration, said), their taps dripping; YOU OWE BOTH on "owe"; right: a
  `HomeGauge` (a house in its vermilion zone): the needle swings in on "backed", HOME-EQUITY LOAN, FTC: “YOU COULD / LOSE
  YOUR HOME” on "warns" (FTC · HOW TO GET OUT OF DEBT · DEC 2025); the tag THE MINIMUM TRAP · CHAPTER VI on "common"; the
  vermilion arrow out RIGHT on "most". Last key `E(76) − 0.15`. Then U5 (0% OFFER: ≈ $2,570 INSTEAD OF ≈ $4,470 / ONLY WITH
  THE CARDS KEPT AT $0), J6.

### Checked (stage 3, final code)
- `out/contact_ch04.jpg` (a still per line + J4 hold, 4A mid-glide, 4B ring, 4C before ≈ $587, 4E arrival and finish, the
  turn) and `out/contact_ch05.jpg` (a still per line + 5B before the fee, 5C mid-drain, 5D mid-timer, 5E roll, 5F refill,
  the last frame); `out/strips_ch04.jpg` (the turn 3->4 in 12 frames, A->B ... E->F, the turn 4->5 in 12) and
  `out/strips_ch05.jpg` (the turn 4->5, A->B ... E->F, the turn 5->6 in 12 to the ch6 placeholder): every glide shows the
  enamel wall and its plumbing with the float leading and the vermilion flow behind; every panel arrives laid out (dim
  labels, ?-figures, empty or full tanks, pale plates); the joins U3 -> J4 -> 4A, U4 -> J5 -> 5A and U5 -> J6 -> 6A are clean.
- 1080p stills looked at full size (`scratchpad/L029/s3/hd/hd_*.jpg`, `hd2_*.jpg`): every panel 4A-5F.
- 720p drafts with voice: `out/draft_ch04.mp4` (219-287 s: 3F, U3, J4, chapter 4, U4, J5, 5A) and `out/draft_ch05.mp4`
  (280-378.5 s: 4F, U4, J5, chapter 5, U5, J6, the ch6 placeholder); frames at the hit words: `out/draft_ch04_frames.jpg`,
  `out/draft_ch05_frames.jpg`.
- `scratchpad/L029/tools/checks.py films/L029_debt_payoff 224 375 0.2`: 0 findings (the new items give `texts_for_check`:
  Excerpt, CardBlank, OfferLetter, PromoTimer, HomeGauge); `rule4.py ... 1 76`: nothing; `make_beats.py`: 0 warnings.
- Rule-5 traps avoided while writing: "in a debt settlement program" (47: ENROLLED IN DEBT SETTLEMENT), "a fair rule" (54:
  WHICH WAY FOR YOU?), "no matter what" / "need early wins" (54-55: IF YOU'LL STAY ON TRACK / IF A QUICK FIRST WIN HELPS),
  "the avalanche still" (53: LESS FOR THE AVALANCHE), "for a set time" (59: FOR A WHILE), "of the amount" (60: OF WHAT YOU
  MOVE), "an example offer" (61: THE OFFER LETTER (AN EXAMPLE)), "0% for 15 months" (61: 0% INTRO RATE, 15 MONTHS),
  "the promo ends" (64: MONTH 15: THE 0% ENDS), "card accounts paying interest" (70: CARD ACCOUNTS CHARGED INTEREST),
  "if you qualify" (71: not typed), "the interest rate plus the fees" (72: APR = RATE + FEES), "not just the rate" (72),
  "home at risk" (75: the FTC's own words “YOU COULD LOSE YOUR HOME”).
- Fixed after the passes: 4A's figure grid sat on its label (15 x 4 now); 4B's rig labels touched the tank names, its
  "smallest" plate sat under the wrong rig and the ring cut CARD B's label (re-laid; the plate is now type under the focused
  rig); 4D's inlet crossed the note; 4E had an empty middle (bigger tanks, AVALANCHE / OR / SNOWBALL in the middle); 4F
  sat too high (its header touched the frame top), its tank base touched the note line and its tag wiped in as the camera
  left; 5B's promo plate covered CARD A; 5C's header ran through the tall tank and $270 FEE sat on 2 MONTHS SOONER; 5D's
  header lay under the tap, its photo note on NEW PURCHASES and its tank valve on the note line; 5E's card labels ran
  together, ONE FIXED PAYMENT sat on the note and the rate labels touched 22.36%; 5F's APR source hid under the photo
  bezel; small type (THE SAME MONEY..., OLD / NEW CARD, 19 px caps) enlarged; the timer's numbers touched its ticks.

### What stage 4 must know (from stage 3)
- **Chapter VI must open on 5F's tag THE MINIMUM TRAP · CHAPTER VI** (vermilion `kit.Tag`, 84; 4A brought 3F's tag back the
  same way: `tag(...)` top left from `t_lay`). 5F ends with the vermilion arrow out RIGHT (row 5) into U5 / J6.
- Callbacks available: 5D's minimum-only tank (`F.LONE_HIST`) and `PromoTimer` (a clock in months) -> 6A-6C (the minimum
  trap: a timer / dial running 259 months on 1A's scale, or `MonthDial`); 4F / 5B / 5D's tap (`Faucet(on=, wheel=)`: stop or
  restart the drip, turn the wheel) -> 6C / 6E; `HandWheel` (lit_t paints the wheel vermilion) -> 6I's four numbered valves
  along one pipe ("One" ... "Four"); `TwoWayValve` -> 6I step 3 (AIM THE EXTRA: avalanche or snowball); `FinishFlag` -> the
  end of 6I's pipe or the finale ("the plan only works if you start"); `Warn` -> 6H's red flags (FTC); `OfferLetter`'s style
  (grey bars, typed lines) -> 6F's card statement RECREATION with the minimum-payment warning box (the box's words are not
  quoted: write a small `StatementSheet` or add a box option); `CardBlank` -> 6F; `Excerpt` -> any quoted source; `People` ->
  6G (counselors) only if a figure needs it; 2E's `Pump` with the locked dial -> 6E (STATE stage 2).
- Sounds the new items cue (stage 4): `Excerpt` marker (each highlight), `People` ticks (the sweep), `Chain` slide,
  `TwoWayValve` click (each swing), `FinishFlag` pop, `Warn` pop, `HandWheel` click (lit_t), `OfferLetter` marker (each
  term), `PromoTimer` click (end_t), `HomeGauge` tick (swing_t); `TurnArrow`, `CardBlank`, `PipeRun` silent. Good fits: a
  valve-wheel squeak on 4F "shrink", 5B "zero" (the drip stops: the plinks stop) and 5D "back" (the plinks return, faster),
  a timer's ticking through 5D's 15 months (319.4-322.45) and a ding at 15, a pour on 5B's + $270, water running in pipes
  under 5E's roll (331.9-332.9), a flag snap / small bell at 4E's "finish", a clunk at 4D's lever swings.
- Render speed (720p, 3 workers): ch4's 68 s (2,040 frames) in 401 s; ch5's 98.5 s (2,955 frames) in 500 s (1.7-2.3
  frames/s a worker, as before); probe sheets of 17-30 stills take 10-25 s; `checks.py` over 151 s takes a few seconds.
- `ctx.W` words met: W(47, "twenty twelve"), W(48, "Closing"), W(53, "costs"), W(55, "snowball's"), W(56, "finish"),
  W(61, "zero"), W(62, "two") ("two hundred"), W(63, "four") / W(63, "two"), W(64, "eleven"), W(66, "eight"), W(70,
  "twenty-two"), W(71, "four"), W(72, "A-P-R").
- `make_beats.py` lints `typed` against the line's `text` (digits included): a typed term like 0% FOR 15 MONTHS is
  flagged even on a drawn document; `rule4.py` compares words only (digits dropped).

### Unsure (stage 3)
- 4A: the quote is the paper's sentence as the Kellogg summary (Aug 7, 2012) quotes it (the old spec's [GM]); the plate
  says THE PAPER'S OWN WORDS and the note names the summary. ONE FIGURE = 100 PEOPLE (60 figures) pictures "about 6,000".
- 4B: the two rigs use the example's four tanks as an ILLUSTRATION of [KT]'s finding (said on the panel); MORE MOTIVATION
  and MOST OF ALL: THE SMALLEST TANK paraphrase [KT] as the old spec states it ("increases motivation ... most when it goes
  to the smallest balances").
- 4E: the four tanks drain in about 1 s (a picture of finishing; PICTURED: EVERY TANK EMPTY); $0 OWED is `F.ZERO_S`.
- 5B: the offer's first term reads 0% INTRO RATE, 15 MONTHS (not the voice's "0% for 15 months"); "intro rate" is a generic
  word for such offers, part of our example.
- 5C: ≈ $1,900 LESS is shown though not spoken (the old spec's "about one thousand nine hundred less", asserted); the tall
  Card A tank's top glass (an object, not type) sits about 6 % below the frame top.
- 5D: the timer runs 15 months in 3.1 s; the drip restarts on "back" (2.1 s after the timer reaches 15 on "later") so it lands
  with "back at 24%"; the timer's hand covers its "15" at the end. MINIMUM ONLY uses the model's own loop (1%, $35 floor).
- 5E: the roll is a 1 s picture; the loan's slower drip (11.9%) is a picture. 5F: the cards refill to their old $9,000 /
  $1,500 (an illustration, said); 5F carries no F.TERMS (no offer on it: the APR point is general, the home caution the FTC's).
- P04 (piggy bank) is unused: stage 4 removes it from photos.json (or uses it) so it drops out of the credits.

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I Why debt costs so much | `chapters/ch01.py` | 1-16 | 0.40 | 76.19 | 75.8 s | 216 | row 1 (y 0), right | BUILT (stage 1) |
| 2 II One household, four debts | `chapters/ch02.py` | 17-28 | 78.99 | 141.26 | 62.3 s | 193 | row 2 (y 2,700), left | BUILT (stage 2) |
| 3 III The race | `chapters/ch03.py` | 29-46 | 144.06 | 223.91 | 79.8 s | 228 | row 3 (y 5,400), right | BUILT (stage 2) |
| 4 IV What research says | `chapters/ch04.py` | 47-58 | 226.71 | 281.90 | 55.2 s | 174 | row 4 (y 8,100), left | BUILT (stage 3) |
| 5 V Lower the rate? | `chapters/ch05.py` | 59-76 | 284.70 | 372.45 | 87.8 s | 281 | row 5 (y 10,800), right | BUILT (stage 3) |
| 6 VI The minimum trap, and your plan | `chapters/ch06.py` | 77-96 | 375.25 | 469.78 | 94.5 s | 284 | row 6 (y 13,500), left | placeholder (stage 4) |
| Finale | `chapters/finale.py` | 97-98 | 473.38 | 483.56 | 10.2 s + 5.42 s tail (end 488.98) | 31 | U6, then the lift-off to the whole wall | placeholder (stage 4) |

Words: 1,407 spoken. Pauses between chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`.
**End screen**: the last 16 s are 472.979-488.979 (`meta.json` `end_screen`), from `L(97) − 0.4`; line 96 ends at 469.78
and its 3.6 s gap is the lift-off. Stage loads: stage 2 = 421 words (142.1 s of lines), stage 3 = 455 words (143.0 s),
stage 4 = 284 + 31 words (94.5 s + the finale) plus sound, render, thumbnail and pipeline files.

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six panels over a TO BUILD line), so the film always builds. Copy the
shape of `chapters/ch01.py` (one block per panel, A ... F, each ending with its camera keys).

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) − 0.3, E(last) + 0.4]`. Items may appear up to
   0.8 s before `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there** (the U sign
   revealed at `E + 0.30`, held `E + 0.55 .. E + 1.10`, the J sign held `L − 0.45 .. L − 0.10`, its numeral repainted
   vermilion at `L − 0.30`). Put a chapter's LAST key at **`E(last) − 0.15`** and its FIRST key at **`L(first) + 0.45 ..
   0.55`**. Chapter 6 ends on its last panel at `E(96) − 0.15`; the finale owns everything after.
2. **Own panels only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1780` and `y ± 780`
   of a panel's centre (type at least 7 % below the frame's top, everything else 5 % inside, nothing readable below the
   74 % line = `y + 841` at the panel zoom). Do not draw on the signs (scene.py owns them). End the chapter with a vermilion
   `Arrow` out of panel F along `ctx.along(n)`. Panels are upright: never rotate a whole panel; small `rot` on photos and
   paper is fine.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when `facts.py` asserts it: add the assert in a new block at the END of facts.py, never inside the
   verbatim MODEL BLOCK or stage 1's block). **A fact lands at once: `ctx.Land(x, y, size, value, t, fmt=lambda v:
   F.SOME_S, spin_from=...)`** or is static text; never a rolling number. Tank levels from `F.bal()` are pictures of the
   model (fine to move); a `MonthDial` is a clock.
4. **Dating, as the old spec**: NEW YORK FED · Q3 2026 (end of September 2026; released Nov 10, 2026); FEDERAL RESERVE G.19
   (Nov 6, 2026; commercial banks; 2026 = Q3, PRELIMINARY: card accounts assessed interest, the 24-month personal loan 11.9%,
   the 60-month new car loan 7.54%); GAL & MCSHANE · JOURNAL OF MARKETING RESEARCH · 2012 (Kellogg, Aug 7, 2012); KETTLE,
   TRUDEL, BLANCHARD & HÄUBL · JOURNAL OF CONSUMER RESEARCH · 2016 (HBR, Dec 27, 2016); EXPERIAN · SEP 28, 2026; CFPB ·
   UPDATED JUN 25, 2026 (0% offers) and ASK CFPB #733 (APR); REGULATION Z · 12 CFR 1026.7(B)(12); FTC · HOW TO GET OUT OF
   DEBT · DEC 2025; NFCC.ORG. The example household says AN EXAMPLE HOUSEHOLD · OUR SIMULATION; the card minimum says OUR
   ASSUMPTION; the transfer and the consolidation say AN EXAMPLE · YOUR TERMS WILL DIFFER; the research says LINKED TO, NOT
   PROOF; every drawn document says RECREATION. FTC cautions exactly as [FTC]. "For education only, not financial advice."
   "We don't recommend any lender, card or company."
5. **Show a phrase one way**: do not type on screen, word for word, what the narrator says (3+ consecutive words). Check
   with `scratchpad/L029/tools/rule4.py PROJECT first last` (and `make_beats.py` for `typed`).
6. **One accent: VERMILION** (`VERM` fills / rings / arrows / levers / tags, `VERM_DEEP` type) = the plan's payment, the
   aimed extra, the key figure of a line. `INK` for everything plain; `MUTE` for notes; `GHOST` / `DIMTXT` for unlit
   labels; `DEBT` / `DEBT_INK` for what is owed. Brass is plumbing. No other colour.
7. **No panel may arrive half-empty**; no empty slot that reads as a missing image. Lay a panel out on arrival and light
   things on their words.
8. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New
   reusable items go in `items.py` (add a line to its docstring). No lender / card / company recommended; no logo drawn.

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`; a case-insensitive SUBSTRING of the spoken text: use `nth` or a longer piece, e.g. W(9, "twenty-two") not "two") |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once |
| `ctx.st(ch, k)` | centre of panel k (0..5) in visiting order; `ctx.ulabel(ch)` its U sign, `ctx.jlabel(ch)` its J sign, `ctx.along(ch)` the pipe's direction ((1, 0) odd, (-1, 0) even), `ctx.seam_y(ch)` the main pipe's y |
| `ctx.frame(t, x, y, w=3600, h=1600, zoom=None, rot=0, strength=0.3, radius=None, light=None)` | camera + lamp key that frames a block in the safe box (6 %-72 % of the height); returns the zoom; `ctx.fit(w, h)` = 0.899 for a panel |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down (half-panel close-ups) |
| `ctx.head(text, x, y, t, size=110)`, `ctx.note(text, x, y, t, size=84)` | panel header (MUTE, tracked; `y − 640`) and source line (84 is the floor; `y + 640 .. 750`) |
| `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.ACCENT` (VERM), `ctx.ACCENT_DEEP`, `ctx.GHOST` | colours (`DEBT`, `DEBT_INK`, `BRASS`, `DIMTXT`, `CREAM` ... from items) |
| `ctx.F` | `facts.py` |
| `ctx.board`, `ctx.band`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.PumpBoard`; `Veil(ctx.board, ...)` sinks an old cluster back into its panel; `board.lit_s(t)`, `board.point(s)`), the caption mask, the revealed payoffs (`items.LabelMark`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(96) + 0.1`) |

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L029_debt_payoff/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L029_debt_payoff/probe_ch.py 2 --extra 101.5,104    # add in-between moments
python3 films/L029_debt_payoff/probe_ch.py 0 --times 95.2,96.0 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L029_debt_payoff/probe_ch.py 7                      # the finale (lines 97-98 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L029_debt_payoff --t0 75 --t1 160 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
```
Scratch tools (stage 1; they may be gone with the machine): `/tmp/claude-0/s/304593061043/scratchpad/L029/tools/`:
`checks.py PROJECT T0 T1 [step] [maxspeed]` (every text at the camera's holds: EDGE 5 % / 7 %, LOW under 74 %, SMALL under
20 px caps at 1080p, OVER overlaps; it sees Txt / LitTxt / Num / Plate / LabelMark texts, not ListForm / MonthDial / Tag),
`rule4.py PROJECT first last` (+ `checks_lib.py`), `strips.py PROJECT OUT t0:t1[:n] ...`, `stills.py PROJECT OUTPREFIX
t,t,... [size]`, `frames.py VIDEO OUT t,t,... [cols] [labels]`, `medium_check.py` (Whisper medium.en, beam 5), `name_test.py`
(pronunciation tests), `make_meta.py` (writes meta.json and measures the description as `pipeline/upload.py` builds it),
`set_tail.py`, `heroes_s1.py`, `make_est.py` (a scratch copy with an estimated timing). `scratchpad/L029/make_script.py` +
`notes.json` + `gaps.py` wrote script.json (do NOT re-run for text: the voice is frozen).

## Known quirks and traps

- `cond` = Bebas Neue: CAPS ONLY; it HAS "≈ − – · ¢ × ÷ $ %"; NO "✓" or "→" (boxes): `items.Check`, `Arrow`. `mono` = Liberation
  Mono (mixed case is fine there), `hand` = Homemade Apple.
- skia's `Image.toarray()` is BGRA by default; textures here are built from numpy with `kRGBA_8888_ColorType`.
- skia-python `Path` has no `makeOffset`: translate the canvas instead. `_tile` clips to its rect.
- `Land` / `Num(spin_from=...)` shows ? figures from `spin_from` until the word: a panel can be laid out on arrival.
- `LitTxt`'s dim colour (`DIMTXT`) reads as laid out; a tease that must be INVISIBLE before its word should be a plain
  `Txt` with `t_in` on the word.
- facts.py: **never define `PCT` (or any model name) in a later block**: `simulate` / `card_min` read the module globals.
- `Tank` with a callable `level` evaluates it every frame: keep the function cheap (`F.bal` is a list lookup).
- `LabelMark` repaints the U sign's middle (inset 225) and animates the cover plate itself; the board's cached image still
  holds the cover, so a U sign is never drawn without its LabelMark (scene.py adds all six).
- The PumpBoard's sheet seams, rivets and fittings are part of the cached board: far away (zoom < ~0.35 at 1080p) the
  board is one cached image, close up live vectors (`PumpBoard.base`). `lit_s` follows the camera: a wide pull-back centred
  on another row would fill the pipe ahead; keep pull-backs centred on the chapter's own row.
- Kit `Txt` takes no `sfx=`. `kit.Tag(text, x, y, size, t_in, rgb=VERM, text_rgb=(255,255,255))`: (x, y) = TOP centre.
  A Tag wipes in over 0.4 s: light it at least 0.5 s before the camera leaves (4F's first try was still wiping).
- (stage 3) Items that draw their own type must give `texts_for_check` or `checks.py` / `rule4.py` cannot see them
  (stage 3's do). A Plate shrinks its text to fit `w − 110`: a long plate text in a narrow plate falls under the floor
  (checks.py flags SMALL). `Faucet(on=)` also shows the next drop forming (a 0.45 s lead); without `on` it is as before.
- (stage 3) `make_beats.py` compares `typed` phrases of 3+ words with the line's `text` (digits included), `rule4.py`
  compares spoken words (digits dropped): run both.

## Remaining checklist

- [x] Stage 1: facts, script (lint clean), the voice (built, checked with medium.en, FROZEN), meta.json, photos.json +
      assets, LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py), chapter 1 built, probed, stripped, 720p draft with
      its frames (25 Dec 2026).
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json`
      and `fonts/` with the film as soon as possible (the owner's job: this stage does not commit or push).
- [x] Stage 2: chapters 2 and 3 (`chapters/ch02.py`, `ch03.py`), probed, stripped (incl. the turns 1->2, 2->3, 3->4), 720p
      drafts with their frames; hero / typed of lines 17-46; STATE.md updated (25 Dec 2026).
- [x] Stage 3: chapters 4 and 5 (`chapters/ch04.py`, `ch05.py`), probed, stripped (incl. the turns 3->4, 4->5, 5->6), 720p
      drafts with their frames; hero / typed of lines 47-76; photos.json (recreations R2-R5: the research card, the offer
      letter, the generic cards, the explainers); STATE.md updated (25 Dec 2026).
- [ ] Stage 4: chapter 6 (`chapters/ch06.py`), `chapters/finale.py`, continuity and sound passes (effects with a word guard,
      a score), full 1080p render and review, captions (end-screen captions under the wall), `credits.md`, `meta.json`
      (`thumb_t`), unused photos out of `photos.json`, `tools/film_spec.py`.
