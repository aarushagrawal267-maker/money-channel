# L043_sip_explained: build state (read this first, then LAYOUT.md)

STATE: FINISHED (stage 4 done, 1 Jan 2027 UTC). Stage 4 built chapter VI (STAYING POWER, lines 78-93: `chapters/ch06.py`) and the
finale (`chapters/finale.py`, lines 94-96, with the film's cue list), the sound (`make_sfx.py`: THE GODOWN AT DUSK's effects;
`make_score.py`: a code-made score; `mix_final.py`), the full 1080p render (`render_final.py`: `out/final.mp4`, 7:53.6) with burned
captions (`burn_captions_end.py`: `out/final_captions.mp4`, `out/captions.srt`), the review, the thumbnail (`thumb_t` 21.0) and the
upload files (`tools/film_spec.py`). See "Done (stage 4)". Nothing is uploaded, scheduled, committed or pushed (the owner's job: see
"Remaining checklist").

STAGE 3 DONE (1 Jan 2027 UTC). Stage 3 built chapters IV (REAL HISTORY, lines 54-66) and V (COSTS AND TAX, lines
67-77) to the standard of I-III: `chapters/ch04.py`, `chapters/ch05.py`, a STAGE-3 BLOCK in facts.py (md5 after stage 3: see
"Checked (stage 3)" = stage 4's protected base), new items at the END of items.py (chapters I-III pixel-identical), hero / typed of
lines 54-77, answer A (4D) and answer C (5C), contact sheets, strips, 720p drafts, checks. P01 is NOT placed (4A has no room: see
"Unsure (stage 3)"). See "Done (stage 3)" and "What stage 4 must know (from stage 3)".

STAGE 2 DONE (1 Jan 2027 UTC). Stage 2 built chapters II (AVERAGING, HONESTLY, lines 25-40) and III (THE MATHS OF TIME,
lines 41-53) to chapter I's standard: `chapters/ch02.py`, `chapters/ch03.py`, a STAGE-2 BLOCK in facts.py (md5 after stage 2:
f956ce2e3c23d9861b8bfa6b5c6c2164 = stage 3's protected base), new items at the end of items.py (chapter I pixel-identical), hero /
typed of lines 25-53, R2 (FINRA) and R3 (AMFI's calculator disclaimer) in photos.json / credits.md, answer B (2C), probe sheets,
strips, 720p drafts, checks. See "Done (stage 2)" and "What stage 3 must know (from stage 2)".

STAGE 1 DONE (1 Jan 2027 UTC). Stage 1 built the facts (MODEL BLOCK verbatim + FILM BLOCK, every assert passes), the
script (lint 0 warnings), the voice (Chatterbox; built, checked with small.en and medium.en; see "The voice"; FROZEN), meta.json,
photos.json (P01 planned for IV; R1 in 1C), the look and LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py) and chapter I
(with the hook) to the full standard, with self-review (probe sheet, strips, a 720p draft, checks). Chapters II-VI and the finale
are placeholders (the film builds and probes end to end). Nothing is uploaded, scheduled, committed or pushed.

Long cinematic film, 1920x1080, **7:53.6 (473.590 s)**, 96 lines, **1,459 spoken words** (`split()` of `spoken`), 6 takes (= the 6
chapters; lines 94-96, the finale, are inside take 6). **"How Does SIP Work? ₹10,000 a Month: ₹15 Lakh or ₹41 Lakh"** (56
characters). Chosen over the research's TITLE_IDEA ("SIP Explained: Same ₹10,000 a Month, ₹15 Lakh or ₹41 Lakh") because the
channel's analytics (docs/analytics/2026-12-30.md: search 35% of views; question-style titles found and held; "keep the
searchable question first") favour the question form, and it keeps "a month" (the alternate "How Does SIP Work? Same ₹10,000,
₹15 Lakh or ₹41 Lakh" drops it). True as stated: past ten-year index windows (Oct 2000 - Sep 2010: ₹40.8 lakh; Apr 2010 - Mar
2020: ₹15.2 lakh, asserted to round to 41 and 15); the curiosity gap (why 15 or 41?) is paid by the hook and by IV ("the dates
decided"). Frame 0 and the thumbnail carry PAST · 10 YEARS · INDEX, NOT A FUND (the slate at 1A); the description gives both date
ranges. `title_alternates` in meta.json keep TITLE_IDEA and the research's four. Airs **Fri 12 Feb 2027, 23:30 IST**
(= 2027-02-12T18:00:00Z). A NEW topic, pillar **money_math**, currency INR (lakh / crore), India first. Facts ONLY from the verified
research of 31 Dec 2026 (`pipeline/specs/L043_sip_explained_research.py`, `..._sources.md`): no new research. Related films (no
repeats): 177_step_up_sip_10_percent (its ₹99 lakh / ₹1.97 crore, 12% and end-of-month convention are NOT used: this film uses
AMFI's start-of-month method, 10% and a 5% step-up), 053_crash_and_sip (its 100 -> 50 -> 100 prices and S&P figures are NOT used:
this film's averaging uses ₹10 / 12 / 15 / 20 / 25 and real Indian index crashes), L022_compounding and L020_index_funds (no $
figure, no active-vs-index verdict). Built in 4 stages: stage 1 (this) facts, script, voice, metadata, photos, layout, scaffold and
chapter I; stage 2 chapters II-III; stage 3 IV-V; stage 4 VI, the finale, continuity, sound, the full render, thumbnail and
pipeline files.

## CARE RULES (every stage, every frame; from the research file's CARE / LEFT_OUT sections and the brief)

- **NO ADVICE AS INSTRUCTIONS.** Never "start a SIP", "choose direct", "switch", "stop", "don't stop", "pick an index fund". No
  fund, AMC, app, platform, broker, bank or distributor named, shown or recommended; no logos (the exchange photo is a place, not a
  brand). The closing (VI) offers habits (gerunds: "Knowing ...", "Reading ...", "Asking ...", "Deciding ...", "Checking ...")
  and questions only; the voice says "So, not advice". On screen: `F.EDUCATION` ("FOR EDUCATION ONLY · NOT FINANCIAL ADVICE") is
  FIXED IN THE FRAME (top right, `ctx.disclaimer`) from L(6) to the finale's start (`ctx.t_final`); keep station content out of
  the top 7 %; it is OFF for the end screen (stage 4: closing rows in the world, left of 54 %).
- **NO PROMISE OR FORECAST.** Every assumed rate stamped `F.ILLUS` ("ILLUSTRATION · ASSUMED 10% A YEAR · NOT A FORECAST · AMFI
  CALCULATOR METHOD"); AMFI's disclaimer ("Mutual Funds do not have a fixed rate of return and it is not possible to predict the
  rate of return.") may appear on a RECREATION card (III, line 52 quotes its first part aloud). Real windows carry `F.PAST`
  ("PAST · INDEX, NOT A FUND · BEFORE COSTS AND TAX · COMPUTED") and `F.SRC_TRI` on every frame they are on screen (the hook's
  slate carries the same words). A fund's own return is after its expense ratio; an investor's also after tax.
- **AVERAGING, HONESTLY** (II). What it does (more units when cheap; average cost ₹14.71 at or below the average price ₹16.40,
  COMPUTED) and what it does not do (the reversed prices end at ₹34,000 for ₹50,000); the lump sum did better in about 7 of 10 past
  12-month windows WITH THE MONEY ALREADY IN HAND (waiting cash earning nothing; about 61% if it earned 6%); FINRA's words (19 May
  2026) and its flip side: money invested as it is earned (a salary) is not a choice against a lump sum.
- **STOPPING IS NOT SELLING** (VI, lines 83-84): stopping ends new purchases; the units stay; a loss or gain is locked in only
  when units are sold. Never blur the two.
- **NO SHAMING.** People stop SIPs for many reasons (line 82); AMFI's "discontinued" count includes SIPs that completed their
  tenure and those with three failed instalments (line 81); FY 2020-21 as data, no cause guessed (line 79 says only "in the year
  the index jumped 72.5%"); no "smart vs dumb investor"; no city or group singled out (SEBI Table 69's city split is OUT).
- **THE GAP STUDIES** together (lines 85-86): Morningstar's US 1.2 points (decade to Dec 2025) with the FAJ study's 0.10 (12 May
  2026, same US data); both labelled US and dated; "The size is disputed."
- **COSTS** (V): the BER slabs are MAXIMUMS; brokerage (up to 0.06% of trade value), transaction costs and levies come ON TOP;
  "the cost caps were cut in April 2026" (line 76), never "costs fell by X"; the direct-vs-regular gap is SEBI's FY 2021-22 data,
  "about one point" (0.87-1.12 in total TER), `F.SRC_DVR`; no judgement of distributors (a distributor's service has value to some).
- **NOMINAL VS REAL.** Every XIRR is nominal; the worst decade's 4.6% did not keep up with prices (CPI about 5.9% a year, Apr
  2011 - Mar 2020, COMPUTED, `F.SRC_CPI`). Real XIRR only for Jan 2016 - Dec 2025 (9.5%) if shown.
- **COMPUTED labels** on every window, ratio, average, per-account and per-day figure (2.7×, ₹3,200 per account, 8.2×, ₹14.71,
  7 in 10, ₹29,768, ₹9.7 lakh ...); the conventions on screen once (`F.CONV`, the hook's slate: "₹10,000 ON THE FIRST TRADING DAY OF
  EACH MONTH · VALUED AT THE LAST CLOSE · XIRR").
- **NO POLITICS.** "The government", "SEBI", "AMFI", "the Income Tax Department" with dates; no minister, chairperson or party;
  no cause given for market falls (no "geopolitics", no "pandemic caused").
- **THE DATE RULE (strict): every "today" figure carries its date and source ON SCREEN**: `F.SRC_AMFI` ("AMFI · NOVEMBER 2026 ·
  RELEASED 10 DEC 2026"), `F.SRC_TRI` ("NIFTY 50 TRI · NSE INDICES · TO 31 DEC 2026") + `F.PAST` on every real-window frame,
  `F.SRC_REGS` ("SEBI (MUTUAL FUNDS) REGULATIONS, 2026 · IN FORCE 1 APR 2026"), `F.SRC_DVR` ("SEBI DATA · FY 2021-22 · PUBLISHED MAY
  2023"), `F.SRC_TAX` ("TAX LAW IN FORCE DEC 2026 · RATES SINCE 23 JUL 2024 · BEFORE SURCHARGE AND CESS"), `F.ILLUS` on every
  illustration; also `F.SRC_MC`, `F.SRC_AMFI_PAGE`, `F.SRC_MFSH`, `F.SRC_FINRA`, `F.SRC_MSTAR`, `F.SRC_FAJ`, `F.SRC_CPI`.
  **TIME_SENSITIVE (the voice is frozen and dates itself):** AMFI's December 2026 data lands about 8-12 Jan 2027 and January 2027
  data about 9-11 Feb 2027 (one to three days before airing), so the voice says "In November 2026, by AMFI data released on 10
  December 2026, SIPs brought in ₹31,965 crore" (line 22); the Union Budget 2027-28 (about 1 Feb 2027) may change the capital-gains
  lines, so the voice says "Tax is dated too: rates in place since 23 July 2024, under the tax law in force in December 2026"
  (line 74), the two rules (line 75) and "a Union Budget can change the tax" (line 76): a two-line, self-contained passage a dated
  description note can cover; "The latest decade, to December 2026" (line 78). The voice never says today / now / currently /
  this year / this month about a figure or rule (checked by make_script43.py).
- **PHOTOS:** no identifiable private person as the subject, no fund / AMC logo, no politician or official, no ad; the BSE tower is
  never captioned as the source of the Nifty 50; `stock_screens_tokyo_chart.jpg` is never used.

## Honesty rules (screen)

- **Facts land at once** (the `Land` rule): `ctx.Land(...)` / ch01's `land()` (no roll; `q_from=` shows "?" for each digit until
  the word), labels with a figure hidden until their word (`Inlay(lit_t=)` without ghost; `txt(..., t_in=word time)`); `ghost=True`
  only for labels WITHOUT figures. Figures never roll; pictures move (bins fill, heaps grow, sacks drop, bars roll up, chalk lines
  snap). A chart never invents values between known points: draw paths only from the research's embedded monthly values
  (`TRI_FIRST` / `TRI_LAST` / `TRI_DAYS`, `S2008_PATH`, `UNITS_2008`, `SIP_MONTHLY`, `SIP_ACCOUNTS`); where a value is missing,
  show a labelled gap.
- **Rule 5 (show a phrase one way)**: no on-screen string repeats 3+ consecutive words of the line being spoken (`rule443.py`
  reads spoken words, digits dropped; `make_beats.py` checks typed phrases of 3+ words, digits kept, as substrings of `text`).
  Quotes on RECREATION cards (`RecCard.quote`) are the accepted exception. Planned short labels where the voice says the full
  phrase: "HOW DOES SIP WORK?" (voice "how a systematic investment plan ... really works": never type SYSTEMATIC INVESTMENT PLAN
  in line 7); "NAV" only (never type NET ASSET VALUE in line 14); "CLOSING NAV OF THE DAY" (voice "that day's closing N-A-V");
  "AMC" (voice "An asset management company": never type ASSET MANAGEMENT COMPANY in line 20); "9.99 CRORE SIP ACCOUNTS" (text
  "9.99 crore accounts"); "₹12 LAKH PUT IN, BOTH" (never "PUT IN ₹12 LAKH": voice "put in twelve lakh"). Watch in later lines:
  "rupee cost averaging" (29: never type RUPEE-COST AVERAGING then), "the same average cost" (31), "investing all at once"
  (37), "lower returns" (38, FINRA's card is a quote), "as it is earned" (39), "a steady ten percent" (41), "three times the
  years, eleven times the money" (44: type "3× THE YEARS · 11× THE MONEY"), "growth earns growth" (45), "a fixed rate of return"
  (52, card quote), "lost money" (55, 65), "the dates decided" (56), "the last month did it" (63), "base expense ratio" (67),
  "no distributor commission" (70), "regular plans of equity funds" (71), "the tax law in force" (74), "cost caps were cut"
  (76), "the latest decade" (78), "discontinued or completed" (80), "stopping is not selling" (83: type "STOP ≠ SALE"), "bad
  timing" (85), "habits and questions" (87), "units, not returns" (88), the finale's "one decade never described".
- **Chronology lint** (make_beats reads any 4-digit 1000-2099 number in `text` as a year; take 1 is exempt): after take 1 the years
  in `text` only move forward: II and III none; IV 1999 (54), 2000 (57), 2008 (58), 2010 + 2020 (60), 2020 (61), 2021 (64); V 2021
  (71, "2021-22"), 2024 then 2026 (74), 2026 (76); VI 2026 (78, 80, 86). The 2008 unit path (II), the real 20-year path (V, 73)
  and FY 2020-21 (VI, 79) are dated ON SCREEN only. The voice is frozen anyway.
- Honesty labels in facts.py: `F.EDUCATION`, `F.COMPUTED`, `F.RECREATION`, `F.PAST`, `F.CONV`, `F.ILLUS`, `F.ILLUS_NAV`.
  Recreations go in photos.json `recreations` (R1 in chapter I: AMFI's definition).

## The look (details in LAYOUT.md)

**THE GODOWN AT DUSK.** A wholesale grain godown's floor from straight above at dusk: six long aisles of dark basalt flagstones
dusted with spilled wheat (one per chapter; rows go DOWN; odd rows run right, even rows left); the stack bays of plain jute
sacks on timber dunnage between them, under the burned captions; a cross-aisle with an iron platform weighing scale at each row's
end (the turn crosses it); hurricane lanterns hanging low over each station (warm, flickering pools on the cool dusk floor); an
open sack with a scoop, iron scale weights and a broom, a folded tarpaulin, a steel trunk, a wooden grain measure between the
stations; teak-framed slate boards (J: the chapter; the numeral lights vermilion) at each row's start and tally slates (U: the
payoff chalked on line by line) at its end. **THE UNIT: 1 SACK = ONE MONTH'S ₹10,000** (stencilled in 1C), **the grain in it =
the units it buys**; money PUT IN is jute (one band a year in a bin), the GAIN is wheat gold. **ONE accent: VERMILION** (238, 84,
48): red chalk / stencil red. Type: Kadwa Bold (fig / head), Yantramanav (cond / condm / condb / label), Vesper Libre (serif:
RECREATION cards), Dekko (hand: chalked prices). New for the channel (checked against `films/*/STATE.md` and
`pipeline/briefs/looks_used.txt`: no godown, mandi, grain or sack world before; 163's jute sack was one prop).

## Done (stage 4, 1 Jan 2027 UTC): chapter VI, the finale, continuity, sound and score, the full render and review, thumbnail, upload files

Files stage 4 added or changed (git untouched; the owner commits): `chapters/ch06.py`, `chapters/finale.py` (new; the finale holds
`_sound`, the film's whole cue list, built when `render.py --cues` asks for it), `render_final.py`, `make_sfx.py`, `make_score.py`,
`mix_final.py`, `burn_captions_end.py` (new; L042's methods, this film's sounds, score and settings), `sfx_cues.json` /
`sfx_cues_final.json`, `audio/score.wav`, `audio/sfx.wav` (24-bit), `audio/mix_music.wav` (the ducked score stem), `audio/mix.m4a`
(all derived; rebuilt by the commands below), `facts.py` (a **STAGE-4 BLOCK** above the "later stages" line, written by
`insert_block43_s4.py`: everything outside it is byte-identical to stage 3's facts.py, md5 796fa0fe...; **md5 after stage 4: b2f894d751179f40d5225aa18217c90b** (after the review fixes); every assert passes), `items.py` (a stage-4 section at the END, listed in its docstring:
`Scaled`, `CarryOut`, `BoxMark`; nothing above it changed; md5 4e16536c...), `script.json` (hero / typed of lines 78-96 by
`heroes43_s4.py`; id / text / spoken / gap_after of all 96 lines asserted unchanged; compared with stage 3's script.json only lines
78-96 differ; fact_notes untouched), `beats.md` (0 warnings), `photos.json` (P01 moved to `not_used`; the `photos` list is empty;
R4 added), `credits.md` (rewritten from the film), `meta.json` (by `make_meta43.py`: chapters merged and re-titled, the description
dated; `thumb_t` 21.0 kept), `LAYOUT.md` (VI and the finale as built), this file. **The voice files are unchanged** (md5 of
`audio/takes/*.wav`, `narration.m4a`, `timing.json`, `words.json` equal to `tools/long_film/L043/voice_hash.txt`; narration.m4a
a3eae4e7...). scene.py (89c4476d...) and chapters 1-5 untouched. Chapter 6 and the finale were built in a scratch copy
(`scratchpad/L043/s4/dev/L043_sip_explained`; audio / assets / fonts symlinked) while chapters 1-5 rendered.

### What chapter 6 contains (`chapters/ch06.py`, VI · STAYING POWER, lines 78-93; row 6, y 15,000, LEFT, 6A at x 27,000 ... 6F at 0)
- **6A (78-79) THE MOST RECENT TEN YEARS** (PAST + SRC_TRI top right): JAN 2017 – DEC 2026 lit on "December"; the decade's bin (30 px
  per lakh from ₹0): jute to ₹12 lakh as the voice names the decade (the red chalk line, ₹12 LAKH IN), wheat to **₹22.1 LAKH** (VALUED
  31 DEC 2026 / COMPUTED) and **XIRR 11.8% A YEAR** on "eleven" ("?" before); beside it the index's month-end closes Jan 2017 - Dec
  2026 plus the four dated days (14 Jan / 23 Mar 2020, 2 Jan / 30 Mar 2026) chalked point by point from 0 (years 2017 .. 2026), the
  two lows dotted and ringed on "falls" and dated under the bin: **−38% · 14 JAN – 23 MAR 2020**, **−15% · 2 JAN – 30 MAR 2026**
  (HIGH TO LOW, BY DAY · COMPUTED; no cause). Line 79: SIP MONEY IN EACH FINANCIAL YEAR: ten jute bars FY 2016-17 .. FY 2025-26 on
  one scale from the floor (43,921 and 3,49,589 printed at the ends; ₹ CRORE · TEN FULL YEARS · ONE SCALE / AMFI · SIP PAGE · READ 31
  DEC 2026), rolled up on "table"; FY 2020-21 boxed vermilion on "fell", **FY 2020-21: −4.0%** on "once" (THE ONLY YEAR BELOW / THE
  ONE BEFORE · COMPUTED); **INDEX +72.5%** on "seventy-two" (31 MAR 2020 – 31 MAR 2021 / NIFTY 50 TRI · COMPUTED). No cause for either.
- **6B (80-82) NEW SIPS · SIPS ENDED** (EACH MONTH, APR – NOV 2026 · LAKH ACCOUNTS): eight pairs of chalk bars on one scale from 0
  (7 px per lakh; no colour for the gap), rolled up on "October"; OCT lit and the October pair boxed vermilion; **ENDED: 59.12 LAKH**
  on "fifty-nine", **NEW SIPS: 50.68 LAKH** on "fifty" (nth=1: "fifty" is inside "fifty-nine"); a vermilion arrow under SEP and **SEP
  2026: INDEX −6.0%** on "September" (NIFTY 50 TRI · 31 AUG 2026 – 30 SEP 2026 · COMPUTED: the fall the voice dates, from the
  month-end closes; no cause); LEFT BAR: NEW SIPS REGISTERED / RIGHT BAR: DISCONTINUED OR TENURE COMPLETED. Line 81: **R4**, AMFI's
  column and footnote on a RECREATION card (header AMFI · SIP TABLE · FOOTNOTE; Vesper 68, wrapped by `wrap_words`), the "3
  consecutive instalments" line marked on "three", the "tenure completed" line on "includes". Line 82: **NO REASONS RECORDED** on
  "reasons" (THE TABLE COUNTS STOPS, NOT WHY); AMFI · SIP PAGE · READ 31 DEC 2026. Nobody is blamed; no reason is given.
- **6C (83-84) STOP ≠ SALE** (the ≠ and SALE lit on "selling"): the saver's stack (2 rows of 7 sacks; 5F's vermilion "?" on its
  last sack until "stay"); on "stopping" a vermilion chalk line snaps and STOPPED: / NO NEW SACKS lights over three empty chalked
  slots a row beyond it; **THE STACK STAYS** / EVERY UNIT STILL HELD on "stay" (the stack rimmed vermilion); line 84: on "only" the
  four left sacks are carried out of the stack (`CarryOut`: dashed outlines stay where they stood), A SALE: SACKS GO OUT, and **THE
  RESULT IS FIXED ONLY AT A SALE** on "locked"; 1 SACK = ONE MONTH'S ₹10,000.
- **6D (85-86) THE TIMING GAP · TWO US STUDIES** (INVESTORS' RETURN VS THEIR FUNDS' RETURN on "timing"): two rate bars on one scale
  from 0 (1,500 px per point; ticks 0.0 .. 1.5; PERCENTAGE POINTS PER YEAR · ONE SCALE FROM 0): MORNINGSTAR · MIND THE GAP 2026 / US
  FUNDS · DECADE TO DEC 2025 lit on "Morningstar", **≈ 1.2 POINTS** on "two" (PER YEAR · INVESTORS 8.7%, FUNDS 9.9%); FAJ STUDY · 12
  MAY 2026 / SAME US DATA, RE-MEASURED on "study", **0.10 POINT** on "zero" (PER YEAR, BY ITS COUNT); **DISPUTED** stencilled vermilion
  from "size" (clean on "disputed"). Both US; never India data; "Financial Analysts Journal" is never typed (line 86 says it).
- **6E (87-92) NOT ADVICE** stencilled on "advice", HABITS, AS QUESTIONS on "habits"; five portrait clerk's slates laid out pale (no
  figures), each lit on its line's first word with a vermilion tick while the light walks along them: 1 KNOWING / A SACK BUYS / UNITS,
  NOT / A RETURN; 2 READING / WHAT RATE / WAS ASSUMED?; 3 ASKING / WHAT COST / EACH YEAR? / WHAT TAX?; 4 DECIDING / BEFORE A FALL: /
  WHAT WOULD / IT MEAN?; 5 CHECKING / STOP OR SALE? / UNITS KEPT / OR SOLD? (gerunds and questions; no slate types three words of any
  line 87-92: rule443 clean).
- **6F (93)**: AND OF EVERY FIGURE:; **WHICH DATES?** stencilled from "number" (clean on "which", pinned 1.2 s before the turn); 1A's
  two windows on manila sack tags (OCT 2000 – SEP 2010 / APR 2010 – MAR 2020) lit on "which"; **F.EDUCATION** chalked in the world
  (FOR EDUCATION ONLY · NOT FINANCIAL ADVICE) with 1 SACK = ONE MONTH'S ₹10,000; the vermilion arrow out LEFT; Veil at E(93) + 0.1.

### The finale (`chapters/finale.py`)
- U6's payoff is the STAGE-4 override (CLOSED · VI · STAYING POWER / STOP ≠ SALE · THE UNITS STAY / HABITS, NOT ORDERS · WHICH
  DATES?: stage 1's typed line 83's and 87's words), chalked from E(93) - 1.0 while off frame, so it is whole as the camera lands
  (E + 0.50) and reads for about a second (held to E + 1.35), then **ONE lift-off** (16 keys, log zoom, smoothstep, about a fixed
  point, 1.2 s) to the whole godown at `ctx.Z_END`, centred at `ctx.END_AT` (6.5-53.5 % across, 19.5-56 % down). Every station's
  small type fades from t_go + 0.25 (Txt / Num get a t_out; other items through `items.type_fade`; U6's at t_go + 0.7); the veils lift;
  the board's legend card (over U6) is left out. The frame-fixed disclaimer ends at the finale's start (asserted gone before the end
  screen).
- **The end framing and the tally slate** (revised after the coordinator's review): the lift-off lands on a framing of its own (the
  godown 604 × 265 px at 1080p, x 308-912, y 410-675, centred under the slate; `ctx.Z_END`'s 902-px godown left no room for big
  values); a tally slate above it (x 100-1,120 px, y 60-405; `Scaled(Slate)`) carries **1A's two bins, BIG** (`Scaled(GrainBin +
  ChalkLine)`: 60 px wide, the ₹40.8 lakh bin 252 px tall, one linear scale) at the two ends of **4A's 211-grain histogram**
  (`Scaled(GrainTokens)` with `F.S7_TOKENS` = S4A_TOKENS: 20 one-point columns 4% .. 23%, 6 grains a row, about 8 px each): the worst
  window's single grain at the left end under the ₹15.2 lakh bin, the best's at the right end under the ₹40.8 lakh bin. Each figure
  sits at its bin's top: **₹40.8 LAKH** (56 px caps, right, high) with OCT 2000 – SEP 2010 under it, **₹15.2 LAKH** (56 px caps,
  left, lower) with APR 2010 – MAR 2020 above it (24 px caps). Line 94: the jute rises in both to ₹12 lakh (the red chalk line) by
  the second "same", the wheat to ₹40.8 lakh on "forty" and ₹15.2 lakh on "fifteen"; the figures land then ("?" before). The bottom
  row under the grains: **211** (36 px caps, vermilion, on "eleven") WINDOWS · **PAST · INDEX, NOT A FUND** (for both bins). Line 95:
  the 211 grains drop in start order from "two" to just after "eleven". Line 96: no new figure. 1B's three slates ticked vermilion
  in the world (silent). From E(94) + 0.2 the closing rows, centred under the godown at 66.3 / 69.6 / 72.9 %: FOR EDUCATION ONLY ·
  NOT FINANCIAL ADVICE (25 px caps) / EVERY FIGURE DATED AND SOURCED / PAST RESULTS, NOT A PROMISE (24 px caps). Everything ends
  left of 58.5 % (asserted at the landing and the end zoom; the slate's right edge 1,126 px with its frame); gaps of 24 px between
  the slate's labels asserted. A slow 1.2 % push-in to the end; fade-out 0.6 s. The end captions are centred under the godown (31.8 %).

### Sound
- Effects (`finale._sound` re-voices the items' own cues by item class (`VOICE`) and adds placed cues; `make_sfx.py` synthesises THE
  GODOWN AT DUSK and writes `audio/sfx.wav` (24-bit PCM) and `sfx_cues_final.json`): **226 cues** (243 built, 17 left out below
  0.012 by the word guard at **10 dB**): godown 47 (the godown at dusk under the whole film from the end of line 1: a low room tone
  40-300 Hz, a faint draught 150-800 Hz, now and then a lantern's creak only in the pauses; 12 s segments every 10 s), chalk 62 (chalk
  on slate: slates lit, ticks, payoffs, brackets, stencils), pour 34 (grain poured into bins), air 32 (camera glides; the lift-off),
  sack 14 (a jute sack set down on dunnage), scoop 12 (heaps), paper 8 (cards, tags), scale 5 (the platform scale's iron beam settling
  and poise sliding at each turn), snap 4 (the red chalk line), tick 3 (small iron weights), creak 2 (a hurricane lantern, in two
  turns), knock 1 (timber blocks), lock 1 (the padlock, once, in the pause before line 19), **bird 1** (a far evening bird, once,
  in line 93's gap as the camera lifts off). The hook (line 1) is the voice alone; no hits in the end screen; one of a kind per gap;
  0.12 s between hits; no hit on a line's first word; hits nudged into the gaps between words; no cash register, coins, siren, voices
  or crowd.
- Score (`make_score.py`, made in code): **"a godown at dusk": slow harp-like arpeggios (Karplus-Strong with a long decay, a soft
  finger, a wooden soundboard, under 2.8 kHz), a breathy low-whistle-like melody for the still moments (a sine with faint partials
  and breath noise, under 2 kHz), a bowed double-bass-like pedal under each chapter turn (on the next chapter's root), and a soft low
  hand-drum thump on beat 1 like a sack set down, in A major at 74 bpm**: I curious and warm (A - E/G# - F#m7 - Dmaj7, the arpeggio up
  and back, the thump), II (D - A/C# - Bm7 - E7sus4), III thoughtful (F#m7 - Dmaj7 - A - E, half the notes, the whistle, a softer
  thump), **IV turns to F-sharp minor with fewer notes** (F#m - D - Bm7 - C#sus4: three notes a bar, no thump, the whistle low, same
  level), V steady (A - D/A - E/G# - A), VI calm and practical (Dmaj7 - E - C#m7 - F#m7; the whistle for the habits from line 87); the
  finale: Dmaj7 under the lift-off (held 8 dB down: no swell), Bm9 on "forty", E7sus4 on "eleven", **Amaj9 on "all"** (468.15 s): a slow
  harp roll, a low A, the whistle's C#, 4 dB lower after the voice, faded with the picture. Low-passed at 3 kHz (energy above 4 kHz
  1.6e-8 of the total); 8 dB pre-duck, −20 dB above 650 Hz under every word, soft words −12 dB, no new attack in the 0.45 s before a
  line. Not L025-L042's instruments, keys or tempi.
- Mix (`mix_final.py`: the skill's mix_soundtrack.py imported unedited, limiter at 0.78; `--music audio/score.wav --music-db -6
  --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4 --stems`) -> **−15.0 LUFS integrated, true
  peak −2.0 dBTP, LRA 2.2**; the ducked score stem −38.1 LUFS (felt, not followed); the track fades to silence over the last 3 s.
  Per word (`word_mask35.py`, voice vs score + effects in 1-4 kHz): **0 of 1,457 words under 10 dB** (the closest 10.2 dB, line 70's
  first word).
- Whisper medium.en (beam 5; soundfile -> numpy) on the final mix, line by line (`mix_check35.py`,
  `scratchpad/L043/s4/mix_check.json`): mean 0.973 (the scorer counts number formats, "ANFI" for AMFI, "U.S." and "enforced" as misses), 75 of 96 lines at 0.97 or more; **every line hears the same in the mix as in the bare voice except 19, 21 and 77**, one consonant each: 19 "holds his property" (the voice's own slip: medium heard it in the bare voice in stage 1), 21 "keeps the asset safe", 77 "The mats and the costs"; no effect sits under those words and every word keeps 10+ dB over score + effects (the score is low-passed at 3 kHz, so it cannot cover "th" or a final "s"). The lines stage 1 asked for, on the final mix: **18** "Under SEBI's rules, enforced since April 2026" (= the bare voice, accepted in stage 1; the captions read "in force"), **22** "ANFI data released on the 10th of December, 2026" (= the bare voice; the captions read "AMFI"), **66** "But these are index figures. A real fund takes its costs first." (exact). No word is masked by the effects or the score.

### Continuity pass
- The three open questions stay answered the same way (NEW slates ticked in 2C, 4D and 5C; 1B's three ticked in the whole-world view);
  5F's "?" sack is picked up in 6C (the saver's stack); 1C's unit (1 SACK = ONE MONTH'S ₹10,000) returns in 6C and 6F; 1F's November
  bars return as VI's yearly bars (6A); 4A's grains and 1A's two bins return in the finale; 1A's two windows return on 6F's tags.
  Every U payoff and J numeral reads on the render (U1-U6 whole as the camera lands; J2-J6 lit). U1-U5 keep stage 1's drafts, U6
  the STAGE-4 override.
- **Fixed in the continuity pass (render)**: U1-U5's third line was still being chalked until E + 0.95 (0.15 s before each glide
  left): the finale now starts U1-U5 at E(last) - 0.70 (the slate is off frame then), so each payoff is whole as the camera lands
  (E + 0.55); the five turn chunks (c007, c012, c016, c021, c025) were re-rendered and checked on the render (`scratchpad/L043/s4/
  turns2.jpg`). 6D's DISPUTED was still being sprayed as the camera left (now from "size": clean 0.8 s before the move) and 6F's WHICH
  DATES? was clean only 0.4 s (now from "number": clean 1.2 s before the turn; the tags lit on "which"); c029 / c030 re-rendered.
- **Fixed after the coordinator's review** (two re-render passes by `rechunk43.py`: c026, c027, c028, c030, c031 re-rendered and
  spliced into out/final.mp4 without touching the rest): **6A** the line chart's axis label ran into the FY bar chart (its end sat on
  the FY baseline above FY 2016-17), 43,921 sat over the second bar's top and near the chart's 2026 tick, and NIFTY 50 TRI ·
  COMPUTED touched the FY 2022-23 bar: the axis label is now INDEX · MONTH-END CLOSES, the FY chart moved right (pitch 124), the
  callouts moved up 70 world px, 43,921 stands right-aligned over its bar, the decade bin rose 40 px clear of the fall rows (all 24+
  px at 1080p, asserted in ch06.py); 6B's two October rows 25 px further apart. **The finale**: the values were 30 px caps (about 40
  px tall): now 56 px caps (about 75 px tall) with bins of 252 / 94 px, on a taller slate over a smaller godown (above). The new
  **`clear43.py`** check (text vs text across groups, text vs bars, text vs long chart lines; 24 px) catches the 6A clashes that
  checks43 missed and reports **0 findings over 381-474 s** now.
- **Fixed after the coordinator's second review** (clear43 over 0-381 s; chunks c015, c016, c020, c021 re-rendered by
  `rechunk43.py`): **4F** 1 OF 271 BELOW 0% sat on the "2015" tick label: the block (the figure and its two lines) moved under the
  year labels, 24+ px clear (asserted), and the ring round the one bar below 0% was lifted clear of "2015"; **3E** "₹0" sat 4 px from
  20 YEARS · 10%: the axis helper's new `zero_dy` lifts 3E's "₹0" 10 world px and the label moved 16 world px down (now about 16 px
  apart); the note under it moved with it. chapters/ch03.py (e0c595d0153927119fbaaabd6cfb470b) and ch04.py (e8d71a58a52d566c04f51404458fc2ff) changed only there; facts.py untouched. The
  other clear43 findings in 0-381 s are labels set beside their own bins (deliberate) and pre-existing near-misses (23 px).
- The cut: `camcmp43.py` (camera and focus identical for frames 0-11,488 between the stage-3 placeholder build, kept in
  `scratchpad/L043/s4/ph/`, and the real one) and `pixcmp43.py` (frames at 0, 21, 88, 205, 262, 340, 381.2, 382.9 s pixel-identical),
  so chapters 1-5 were rendered while chapter 6 was built.

### Render and review
- `render_final.py` (detached with `nohup setsid`): 32 chunks of ~440-460 frames, a fixed cut at frame 11,489 (382.97 s, the 5 -> 6
  turn's mid-point), 1920x1080, crf 18. Chapters 1-5's 26 chunks in 2,566 s on 3 workers (while chapter 6 was built); the 6 chunks
  of chapter 6 and the finale in 618 s; the two fix passes (c029-c030: 296 s; c007 / c012 / c016 / c021 / c025: 811 s); joined
  losslessly and muxed with `audio/mix.m4a` -> **`out/final.mp4`: 14,208 frames, 473.6 s (7:53.6), 1920x1080, 30 fps, 1.46 GB**.
- Reviewed on the render (seek-based frames): `out/review_sheet24.jpg` (24 evenly spaced frames), `out/review_stations.jpg` (1A at
  frame 0 and landed, 1B, 1C, 1E, 2B, 2C, 2E, 3B, 3D, 4A, 4C, 4D, 4E, 5A, 5C, 5D, 6A-6F, U6), `out/review_turns.jpg` (U1-U5, J2-J6,
  U6, the lift-off, the landing), `out/review_end.jpg` (the end window, captions burned), `out/review_captions.jpg`. **End screen
  measured** (`endcheck35.py`, the right 40 %, full height, every 0.5 s from 457.59 s): only the dark: the largest local edge 5.4 luminance levels on both `out/final.mp4` and `out/final_captions.mp4` (after the review fixes) (grain; type gives 100+), mean luminance 11-12; the end captions stay left of 58 %. checks43 over 381-474 s: **0
  findings** (and clear43: 0); rule443 1-96: only the accepted RECREATION quotes (12, 13, 52); make_beats: 0 warnings; facts.py: every assert passes;
  voice md5s OK.
- Captions: `burn_captions_end.py` (the skill's highlighter style, imported unedited; end-screen chunks centred under the godown at
  30 % and kept left of 58 %; a figure never split from its unit; names never split: Financial Analysts Journal, consumer price index,
  Nifty 50 (TRI), Union Budget) -> **`out/final_captions.mp4`** (1.28 GB, 14,208 frames, 715-896 s on 3 workers; burned again after each fix pass, the burner's parts deleted; end-screen captions centred under the godown at 31.8 %); `out/captions.srt` (223 cues; the text is script.json's: AMFI,
  SEBI, NAV, SIP / SIPs, "in force" (18), "in trust" (19), "a real fund" (66), "one point more" (73), ₹ with lakh / crore, FY 2020-21,
  2026; whatever Whisper hears). `tools/noise_scan.py out/final_captions.mp4`: **0 / 1894**.

- md5 after stage 4 (final, after the review fixes): facts.py b2f894d751179f40d5225aa18217c90b, items.py 4e16536cc2ffc4f6ed6f4cb66942b88c, script.json eb4a6093ad7b2024cb0b53bef4444525, chapters/ch06.py 11a4336e84d5200a034443d95306930a, chapters/finale.py d805281435264ebf84f0d77b343977ab; scene.py 89c4476d333301e4f5d0334eb3e14627 and chapters 1-5 unchanged; narration.m4a a3eae4e78ed413e344c456e0940da02b (unchanged).

### Thumbnail and pipeline
- Compared at 540 px wide (`scratchpad/L043/s4/thumbcmp.jpg`): (a) 1A at **21.0 s** (everything landed and still: both bins, ₹40.8
  LAKH / ₹15.2 LAKH with their XIRRs, the red chalk line ₹12 LAKH PUT IN, BOTH, 2.7× with COMPUTED · 40.8 ÷ 15.2, the slate PAST ·
  10 YEARS · INDEX, NOT A FUND with its dated source and conventions; before the frame-fixed disclaimer fades in) and (b) the
  finale's whole-world view at 466.5 s (the slate's figures about 9 px caps at phone size; two thirds of the frame dark). `tools/
  film_thumb.py` takes a long film's frame as is (no tighter framing). **Chosen: (a) at `thumb_t` 21.0**: the title's contrast in big
  type (₹40.8 LAKH vs ₹15.2 LAKH, the same ₹12 lakh in), the PAST · INDEX, NOT A FUND label readable; no person, no logo.
- `python3 tools/film_spec.py films/L043_sip_explained` -> `pipeline/specs/L043_sip_explained.json` (96 spoken scenes, **no photo scene**: photos.json's `photos` list is empty, so `pipeline/upload.py` adds no photo credit and needs no `assets/photos/*.json`; the recreations line is in the description), `output/L043_sip_explained.mp4` (re-encoded crf 21 from the captioned master: 738 MB, 14,208 frames, 473.6 s), `output/L043_sip_explained_thumb.png` (1324 × 745, 1.77 MB < 2 MB; looked at, at 540 px: no "?", nothing mid-move), `output/L043_sip_explained_chapters.txt`: **17 chapters, the first at 0:00, the shortest 11 s**: 0:00 SIP explained: ₹15 lakh or ₹41 lakh · 0:30 Three open questions · 0:45 What an SIP is: units, NAV, 3 pm cut-off (merged: it was 10 s) · 1:16 Where the money sits: the trust · 1:32 SIP money in India, Nov 2026 · 1:52 Rupee-cost averaging, honestly · 2:34 The real 2008 unit path · 2:45 Lump sum vs SIP · 3:10 The maths of time: 10, 20, 30 years · 3:34 Starting later, and a 5% step-up · 4:10 All 211 ten-year windows · 4:29 2008, and the March 2020 end · 5:17 Expense ratios: direct vs regular · 5:56 Tax on equity fund gains · 6:24 The latest decade, SIP stops, and stopping vs selling · 7:14 Habits and questions, not advice · 7:37 Recap: ₹40.8 lakh vs ₹15.2 lakh, and 211 windows. meta.json's description: a VI note added (the latest decade 11.8%, AMFI's October 2026 count with its definition, the two US studies disagreeing), the caps "in force since 1 Apr 2026", tax "rates since 23 Jul 2024, the law as it stood in Dec 2026 ... a Union Budget can change it", Morningstar and the FAJ dated and marked US data; every required item kept; no "now", "today", "current" or "this year" (asserted in make_meta43.py). Measured as `pipeline/upload.py` `build_body(spec, chapters=<chapters.txt>, privacy="private", publish_at="2027-02-12T18:00:00Z")` builds it (run from `pipeline/`; `desc_measure43.py`): **4,115 bytes** (the localized ones 1,015-4,558).
- Disk: the 720p drafts `out/draft_ch0*.mp4` deleted at the start; the render chunks deleted once `out/final.mp4` and
  `out/final_captions.mp4` existed and were reviewed (`out/final_chunks.json` keeps the plan; `render_final.py` re-renders all 32 to
  join again); the burner's parts deleted. Kept: `out/final.mp4`, `out/final_captions.mp4`, `out/captions.srt` and the small review
  files. No job left running.

### Unsure (stage 4)
- **The finale's end framing is its own** (the coordinator's review asked for values 1.6-2× bigger): the godown is 67 % of
  `ctx.Z_END`'s size (604 px wide, centred under the slate at 31.8 %) so the slate above it can hold 56-px-caps figures; the six
  aisles still read as rows; the right 40 % stays plain.
- **PAST · INDEX, NOT A FUND** stands once under both bins (centred on the slate) rather than under each; each bin has its own dates.
- **6A's ₹22.1 lakh** (the decade's value on 31 Dec 2026) and the two fall figures (−38%: 14 Jan - 23 Mar 2020; −15%: 2 Jan - 30 Mar
  2026) and **6B's SEP 2026: INDEX −6.0%** and 6D's 8.7% / 9.9% are screen-only figures, all from the research (LATEST10, fall_2020,
  fall_2026, tri_sep_2026, Morningstar's exact sentence), asserted in the STAGE-4 BLOCK; the falls are labelled HIGH TO LOW, BY DAY ·
  COMPUTED, September's change COMPUTED from month-end closes. No cause is given for any of them.
- **The score is quiet** (the ducked stem −38.1 LUFS in a −15 LUFS mix): chosen so every word keeps 10 dB over score + effects.
- **P01 is not used** (no station had room; the film is drawn): photos.json keeps it under `not_used`; no credit is owed.

## Done (stage 3, 1 Jan 2027 UTC)

- `chapters/ch04.py` and `chapters/ch05.py` (below); hero / typed of lines 54-77 (`heroes43_s3.py`, the typed strings built from
  facts.py; make_beats **0 warnings**; id / text / spoken / gap_after of all 96 lines asserted unchanged against
  `script_voiced.json`; fact_notes untouched; the frozen voice files' md5s re-checked OK against `tools/long_film/L043/voice_hash.txt`).
- **facts.py: a STAGE-3 BLOCK** (`insert_block43_s3.py` + `facts/stage3_block.py`, between `# >>> STAGE-3 BLOCK BEGIN` / `# <<<
  STAGE-3 BLOCK END`, above the "later stages" line; everything outside it asserted byte-identical to stage 2's facts.py, md5
  f956ce2e...). It holds every on-screen string of IV-V, computed and asserted: `PAST_A` / `PAST_B` (F.PAST in two lines), `MINUS`,
  `_split2`, `_lvl`, `_pct_s`, `_band`; IV: `S4A_*` (the 211 tokens = HIST10 window by window, the dates of the 5 under 8%, the best
  window), `S4B_*` (the month-end closes Jan 2000 - Sep 2010, the 9 pale points before the window, the two end labels), `S4C_*`
  (S2008_PATH, the index's −59.5% with its dates, ₹1 LAKH PUT IN / ≈ ₹62,000, +31% / ₹2.4 LAKH IN → ₹3.15 LAKH, TEN YEARS · XIRR
  12.7%), `S4D_*` (the month-end closes Apr 2010 - Mar 2020 plus the two crash days, −38%, **`S4D_W119` = sip_window(2010, 4, 119)**:
  the worst window's saver valued on 28 Feb 2020 = ₹19.7 LAKH · XIRR 9.8% (COMPUTED, screen only), CPI ≈ 5.9% with SRC_CPI, the
  answer-A slate), `S4E_*` (S2020_PLUS12), `S4F_*` (the 271 five-year XIRRs in start order, the one below 0%); V: `S5A_*` (the
  2026 BER slabs beside the 2018 TER slabs, the "next ₹40,000 crore" ramp computed from the rule (−0.05 per ₹5,000 crore, asserted to
  meet the balance caps 0.95 / 1.05), MAXIMUMS, the extras on top, the exit-load cap), `S5B_*` (the 8 fund-size bands of SEBI's FY
  2021-22 table, the gaps = gaps_total, ≈ 0.9–1.1 POINTS A YEAR, SEBI's note, the distributor line), `S5C_*` (cost_hi / cost_lo,
  REAL20_DRAG1 / 2, LATEST20, ₹9.7 LAKH, ≈ 12% OF THE POT, the answer-C slate), `S5D_*` (the tax slate, SRC_TAX in two lines, A UNION
  BUDGET CAN CHANGE THE TAX, the ₹3 lakh ILLUSTRATION), `S5E_*` (the old / new caps, CAPS CUT · 1 APR 2026, the struck / chalked notes
  with the 18 May 2023 paper date), `S5F_*`. No figure typed by hand in the chapters. PAYOFF_OVERRIDE still empty (U4 / U5 use stage
  1's drafts: they read well in the turns).
- `items.py`: new items at the END only (docstring lists them): `GrainTokens`, `ChalkPath`, `MonthBins`, `StripBars`, `CapSteps`,
  `PairBars`, `Leak`, `Dot`, `CutSteps`, `FlatBar`. **Chapters I-III draw exactly as before**: frames at 0, 8, 18, 57, 85, 100, 124,
  150, 175, 206, 240, 246 s rendered with stage 2's items.py + ch01-03 (a scratch copy) and with stage 3's are pixel-identical (max
  difference 0; `pixcmp43.py`; the check is sensitive: 260 s differs by 197).
- P01 NOT placed (see "Unsure (stage 3)"); photos.json "used" and credits.md updated to say so. No new recreation.

### What chapter 4 contains (`chapters/ch04.py`, IV · REAL HISTORY, row 4, y 9,000, running LEFT, 4A at x 27,000 ... 4F at 0)

PAST (two lines, the first vermilion) and NIFTY 50 TRI · NSE INDICES · TO 31 DEC 2026 on every frame (top right; top left in 4C,
under the heading in 4E). No cause is given for any fall.
- **4A (54-56) ALL TEN-YEAR WINDOWS**: 211 wheat grains drop into a unit histogram in start order from L(54) + 0.4 (1-point bins of
  XIRR on an axis from 0% to 24%, 140 px per bin, three grains a row, one grain = one window: the tokens ARE HIST10); **211** on
  "eleven" ("???" before); line 55: a vermilion chalk line at 0%, NONE LOST / NO WINDOW BELOW 0% on "lost"; a dashed line at
  13.5% (the middle of the 13% bin), **MEDIAN 13.5%** on "thirteen"; line 56: the 5 grains under 8% turn vermilion on "five", a
  dashed vermilion 8% line and **5 UNDER 8%** on "eight"; a slate (laid out with "?" digits): 4 OF THE 5 END MAR–JUN 2020 and the
  four windows on "percent" .. "dates", THE 5TH: MAR 2006 – FEB 2016 on "which" (the dates decided, shown, not typed); the best grain
  (23.2%, 1A's first saver) ringed as the camera leaves.
- **4B (57) THE BEST OF 211**: the index's month-end closes Jan 2000 - Sep 2010 on a linear axis from 0 (x by date): the 9 points
  before the window pale (BEFORE IT: A FALL on "after"), the window chalked point by point (a dot per point) from "October" (its first
  point is the first instalment, 3 OCT 2000: 1,374, TRI_FIRST) to "boom" (30 SEP 2010: 7,555), a faint lit band; a slate: OCT 2000 –
  SEP 2010 / **XIRR 23.2% A YEAR** on "twenty-three" / ₹12 LAKH IN / ₹40.8 LAKH (1A's callback).
- **4C (58-59) STARTED JAN 2008 · 24 MONTH-ENDS** (S2008_PATH; ₹ axis from ₹0, 700 px = ₹3.4 lakh): 24 narrow bins (`MonthBins`:
  jute = put in, hatched = the part lost, wheat = above it; each trough grows with its fill) fill Jan-Oct 2008 from "January" to
  "sixty-two", Nov 2008 - Dec 2009 from "ten" to "years"; THE INDEX, 8 JAN → 27 OCT 2008 / −59.5% PEAK TO LOW · COMPUTED on "peak";
  ₹1 LAKH PUT IN on "one", **≈ ₹62,000** on "sixty-two" (the Oct 2008 bin ringed), AFTER 10 INSTALMENTS · 31 OCT 2008 on "ten";
  **chapter IV's revealing move**: the camera arrives shifted 620 px LEFT onto 2008 (2009 is empty troughs at the frame's right) and
  glides into the station on "After two years" while 2009 fills; **+31%** on "thirty-one" (the Dec 2009 bin ringed; 31 DEC 2009 · 24
  INSTALMENTS / ₹2.4 LAKH IN → ₹3.15 LAKH); TEN YEARS · JAN 2008 – DEC 2017 / **XIRR 12.7% A YEAR** on "twelve".
- **4D (60-63) THE WORST OF 211** (APR 2010 – MAR 2020 on "April"): the index's month-end closes Apr 2010 - Dec 2019 chalked from
  "April" to "crash"; the crash chalked vermilion from "fourteenth" (31 Dec 2019 → 14 Jan → 31 Jan → 28 Feb → 23 Mar → 31 Mar 2020:
  month-ends plus the two TRI_DAYS); 14 JAN 2020 / 17,349 above the peak, 23 MAR 2020 / 10,710 below the low, **−38%** on
  "thirty-eight" with a down arrow; THE SAVER'S POT (a bin, 34 px per lakh, jute ₹11.9 → 12 lakh, the red chalk line PUT IN: ₹12 LAKH)
  fills as the path is chalked to its **28 FEB 2020 · 119 SACKS: ₹19.7 LAKH · XIRR 9.8%** (COMPUTED: VALUE = UNITS × THAT DAY'S
  CLOSE) and collapses on "fell" .. "thirty-eight" to **31 MAR 2020 · 120 SACKS: ₹15.2 LAKH · XIRR 4.6%** (a dashed mark stays where
  it was); line 62: two bars on one scale from 0: THE SAVER / NOMINAL: XIRR 4.6% A YEAR on "four", PRICES / ALL-INDIA: CPI ≈ 5.9% A
  YEAR on "five", MOSPI CPI (2012 = 100) · APR 2011 – MAR 2020 / COMPUTED; they give way at L(63) to **ANSWER A**: a NEW slate (A ·
  ANSWERED / THE LATER START: A MISTAKE? / NO: SAME ₹10,000 · SAME INDEX with a vermilion tick on "nothing" / MARCH 2020: ₹19.7 →
  ₹15.2 LAKH on "last" / THE DATES DECIDED), a flash.
- **4E (64) 12 MORE SACKS** (APR 2010 – MAR 2021 · 132 MONTHS; APR 2020 – MAR 2021): twelve sacks drop into their slots APR .. MAR
  on "Twelve", an arrow to the pot (same 34 px per lakh); the pot starts at 31 MAR 2020: ₹15.2 LAKH (dashed mark), jute to ₹13.2
  lakh as the sacks go in, the red chalk line and PUT IN: ₹13.2 LAKH on "thirteen", wheat to **₹27.8 LAKH** on "twenty-seven" (31 MAR
  2021, XIRR 12.9% A YEAR).
- **4F (65-66) ALL FIVE-YEAR WINDOWS** (271 OF THEM · ONE BAR PER START MONTH · JUL 1999 – JAN 2022): 271 thin wheat bars (each a
  WIN[5] XIRR, 16.6 px per point, the zero line in vermilion chalk) roll up in a sweep from L(65) - 0.2; the one below 0% lit
  vermilion and **1 OF 271 BELOW 0%** on "one", ringed on "lose"; APR 2015 – MAR 2020 · −2.8% A YEAR on "ending"; ₹6 LAKH IN → ₹5.58
  LAKH on "money"; line 66: BEFORE COSTS AND TAX (the PAST line) underlined vermilion on "costs"; NEXT: V · COSTS AND TAX on "index",
  the arrow out LEFT; Veil at E(66) + 0.1. Then scene.py's turn (U4 = stage 1's draft: 211 WINDOWS · NONE LOST · 5 UNDER 8% / THE
  DATES DECIDED; J5).

### What chapter 5 contains (`chapters/ch05.py`, V · COSTS AND TAX, row 5, y 12,000, running RIGHT, 5A at x 0 ... 5F at 27,000)

- **5A (67-69) THE COST CAPS · EQUITY FUNDS / THESE ARE MAXIMUMS** (lit on "caps"); SEBI (MUTUAL FUNDS) REGULATIONS, 2026 / IN FORCE
  1 APR 2026 top right; BER = BASE EXPENSE RATIO / % OF DAILY NET ASSETS A YEAR from L(68) (never while line 67 says it); a staircase
  (`CapSteps`, 380 px per 1% from 0): timber blocks to the 2026 caps rise one by one from "charge" to "ratio", the 2018 caps as dashed
  outlines (DASHED: THE 2018 CAPS (TER) / NOT QUITE THE SAME MEASURE / TIMBER: THE 2026 CAPS (BER)); **2.10%** on "two", FIRST ₹500 on
  "first", the middle caps and slabs on "steps", **0.95%** on "zero", ABOVE ₹50,000 on "fifty"; the ramp (8 sub-steps, computed
  from the rule) under a bracket: NEXT ₹40,000: / −0.05 PER ₹5,000 / 1.35% → 1.00%; SLABS IN ₹ CRORE OF A SCHEME'S ASSETS · WIDTHS NOT
  TO SCALE; line 69: vermilion '+' marks on every block on "top" (costs on top: not a quantity) and a slate lit on the words: ON TOP
  OF THE CAP: / + BROKERAGE, UP TO 0.06% / OF TRADE VALUE / + TRANSACTION COSTS / + STATUTORY LEVIES; EXIT LOAD: / **AT MOST 3% OF
  NAV** on "three".
- **5B (70-71) DIRECT VS REGULAR** (OPEN-ENDED EQUITY SCHEMES · TOTAL TER / WEIGHTED AVERAGES BY FUND SIZE; SEBI DATA · FY 2021-22 ·
  PUBLISHED MAY 2023): SEBI's table as 8 pairs of chalk bars (280 px per 1% from 0; FUND SIZE IN ₹ CRORE); the direct (left) bars roll
  up on "Direct" (DIRECT PLANS: lit, NO COMMISSION on "distributor"), the regular (right) bars on "regular"; on "about" the part of
  each regular bar above its direct bar turns vermilion and its gap (+0.96 .. +0.87) appears; **≈ 0.9–1.1 / POINTS A YEAR** on "one";
  SEBI: THE BASE-COST GAP / = DISTRIBUTION COMMISSION (SEBI's own note); A DISTRIBUTOR'S SERVICE / HAS VALUE TO SOME (the research's
  CARE); no judgement, no advice.
- **5C (72-73) THE ONE-POINT GAP** (ILLUSTRATION · ASSUMED 10% AND 9% A YEAR / NOT A FORECAST · AMFI CALCULATOR METHOD / 20 YEARS OF
  ₹10,000 A MONTH): two bins (8.5 px per lakh, one scale for all four): jute to ₹24 lakh on "twenty", **₹76.6 LAKH** on
  "seventy-six", **₹67.3 LAKH** on "sixty-seven", ₹9.3 LAKH APART · COMPUTED; the real pair laid out empty; **chapter V's revealing
  move**: on "real" the illustration fades and the camera pushes in (zoom 0.98, centre x + 495) onto the REAL INDEX PATH · JAN 2007 –
  DEC 2026 (PAST + SRC_TRI appear with it): two bins pour to UNTOUCHED: ₹89.5 LAKH (a dashed line stays) and LEAK (`Leak`: a thin
  vermilion stream, COST TAKEN EACH YEAR) down to **₹78.3 LAKH** (1% A YEAR) and **₹68.6 LAKH** (2% A YEAR); a dashed line at ₹78.3
  lakh and a vermilion bracket in the 2% bin's emptied space; **ANSWER C**: a NEW slate (C · ANSWERED / A COST THAT COMPOUNDS / 1 POINT
  A YEAR, 20 YEARS with a vermilion tick on "cost" / **≈ ₹9.7 LAKH** on "nine" / LESS, REAL INDEX PATH / ≈ 12% OF THE POT), a flash.
- **5D (74-75) THE TAX SLATE**: a big slate chalked line by line: TAX ON GAINS · EQUITY-ORIENTED FUNDS / 65%+ IN LISTED INDIAN SHARES /
  RATES SINCE 23 JUL 2024 on "twenty-third" / THE LAW AS IT STOOD IN DEC 2026 on "December" / **≤ 12 MONTHS: 20%** on "twenty" /
  **LONGER: 12.5%** on "twelve" (2nd) / ABOVE ₹1.25 LAKH OF GAINS A YEAR on "above" / **A UNION BUDGET CAN CHANGE THE TAX** (from
  "December" + 0.5: on screen through line 75, where the voice does not say it); SRC_TAX in two lines under it from E(74) (never while
  line 74 says "the tax law in force"); an ILLUSTRATION slate: ₹3 LAKH LONG-TERM GAIN / IN ONE YEAR / ABOVE ₹1.25 LAKH: / ₹1.75 LAKH ×
  12.5% / **= ₹21,875** / BEFORE SURCHARGE AND CESS (lit from "Held" / "one").
- **5E (76) RULES CHANGE**: the staircase again (`CutSteps`): blocks at the 2018 caps (their values above them) are sawn down on "cut"
  (a vermilion cut line; the top pieces slide off; the old values struck), the 2026 values chalked on "April"; **CAPS CUT · 1 APR
  2026** on "April"; NEXT ₹40,000 CR: −0.05 STEPS, AS BEFORE / STRUCK: THE 2018 TER CAPS, AS LISTED BY SEBI, 18 MAY 2023 / CHALKED: THE
  2026 BER CAPS · IN FORCE 1 APR 2026; a slate THE TAX, DATED (≤ 12 MONTHS: 20% / LONGER: 12.5% / ABOVE ₹1.25 LAKH OF GAINS A YEAR /
  ANY UNION BUDGET MAY REWRITE IT on "Union") with SRC_TAX in three lines under it.
- **5F (77) COUNTED SO FAR**: the camera arrives early (L + 0.05); a slate: THE MATHS / THE COSTS / THE TAX ticked vermilion on
  "maths" / "costs" / "out"; AND THE SAVER? on "investor"; a sack drops on "hardest" and a vermilion "?" is chalked on it on
  "investor" (1 SACK = ONE MONTH'S ₹10,000 under it); NEXT: VI · STAYING POWER and the arrow out RIGHT; Veil at E(77) + 0.1. Then
  scene.py's turn (U5 = stage 1's draft: ONE POINT ≈ ₹9.7 LAKH IN 20 YEARS / CAPS CUT · TAX CAN CHANGE; J6 and the VI placeholder).

### Checked (stage 3; final code, final timing, words.json)

- `out/contact_ch04.jpg` and `out/contact_ch05.jpg` (a still per line + extras: the grains dropping, the path chalking, the glide,
  the ramp, the push-in); `out/strips_ch04.jpg` (III → U3 → J4 → 4A, every station move, the 4C glide, 4F → U4 → J5 → 5A) and
  `out/strips_ch05.jpg` (the staircase rising, every move, the 5C push-in and leak, 5F → U5 → J6 → 6A placeholder): the joins are
  clean; whips show the props. 1080p sheets at doubtful moments (`scratchpad/L043/hd_v1.jpg`, `hd_v2.jpg`: 5A, 5B, 5C, 5D, 5E, 5F):
  type sharp, the blocks read as timber, the grains as grains, the hatched bands as empty.
- The 720p drafts with the voice **`out/draft_ch04.mp4`** (246.5-317.0 s, 2,115 frames, 327 s on 3 workers) and
  **`out/draft_ch05.mp4`** (314.5-385.0 s, 2,115 frames, about 5 min), frames pulled before / after 13 + 16 landing words (`out/draft_ch04_frames.jpg`,
  `out/draft_ch05_frames.jpg`): "?" (or nothing) before each word, the figure at once, never an in-between value; PAST / SRC_TRI /
  ILLUSTRATION / COMPUTED / MAXIMUMS / SRC_REGS / SRC_DVR / SRC_TAX present where their figures show.
- Every plotted point is a research value: 4A's grains = HIST10 (asserted bin by bin); 4B / 4D = TRI_LAST month-end closes (+
  TRI_FIRST 3 Oct 2000; + TRI_DAYS 14 Jan / 23 Mar 2020), date-ordered (asserted), a dot on each; 4C = S2008_PATH; 4F = WIN[5];
  5B = DIRECT_VS_REGULAR_FY22 totals; the bins from GRID / cost_hi / cost_lo / LATEST20 / REAL20_DRAG1/2 / S4D_W119 / S2020_PLUS12.
  Every bar and bin on one linear scale from 0 (4A's x axis from 0%; 5A's step widths are categorical, labelled WIDTHS NOT TO SCALE).
- `checks43.py films/L043_sip_explained 247 384 0.25`: **0 findings**. `rule443.py films/L043_sip_explained 1 77`: clean but for the
  accepted RECREATION quotes (R1 in 12-13; R3 in 52). `make_beats.py`: **0 warnings**. `facts.py`: every assert passes. Voice md5s
  OK. `scene.py`, `chapters/ch01.py`-`ch03.py` unchanged; chapters I-III pixel-identical (above).
- md5 after stage 3: **facts.py 796fa0fe558768346d32253505a72fe7** (stage 4's protected base), items.py
  08d0ed6e4a6ef9f6db533d4bc0af4c84, chapters/ch04.py c2aa2fff0bda7592bc3e301ff3934ce7, chapters/ch05.py
  bba1e2da802ca6e6f02865d4d2577eea, script.json 4f02d89b3d22b87d910a361e013b113a (hero / typed of 54-77 only); scene.py 89c4476d...,
  ch01 b9f97f97..., ch02 ffd1a3d9..., ch03 dcac3b9d... (unchanged); narration.m4a a3eae4e78ed413e344c456e0940da02b (unchanged).
- Fixed after the passes: 4C's bins had full-height frames (labels sat on dark stripes: the troughs now grow with their fill); 4C's →
  was a box in Yantramanav (Kadwa now); the 10-year slate shrank its line (now chalk on the floor); 4D's peak label touched the source
  line (moved left of the peak), the CPI labels showed for 10 s without bars (now from line 62), the pot's head sat on the CPI value;
  4E's pot top collided with the source lines (PAST moved left); typed "23.2% A YEAR" / "12.7% A YEAR" / "4.6% A YEAR" repeated the
  captions (make_beats): now XIRR … as in 1A; 5B's legend did not say which bar is which (LEFT BAR / RIGHT BAR); 5B's panel was too
  narrow for SEBI's note; SEBI's note said "the gap" but is about BASE expense (now THE BASE-COST GAP); 5C's labels ran into each other,
  the glide left half the frame empty (now a push-in, the illustration fades), "LESS ON THE REAL PATH" repeated line 73 (rule443);
  answer C's lines shrank under 20 px (reworded, wider slate); the leak label sat in the 5 % margin (two lines); 5E's source ran into the
  ramp note (three lines under the slate); 5A's ramp label floated (a bracket); the steps' widths now say NOT TO SCALE; **the draft
  showed ≈ 0.9–1.1 POINTS A YEAR landing 3.5 s early**: W(71, "one") matched "one" inside "twenty-one" (now `nth=1`, 342.64 s; the
  draft re-rendered and re-checked); W(75, "Held") matched "held up to" (now `nth=1`); 4C's arrow crossed the date line (removed:
  the line ends right above the ringed bin; 4C's draft re-rendered).

### Unsure (stage 3)

- **P01 is not placed.** 4A is full (the histogram spans the station; the count, NONE LOST and 5 UNDER 8% on the left; the median label
  in the middle; the end-date slate right; PAST top right); the only gap cannot hold a legible print plus its 72-px credit line
  (about 1,750 px wide). Stage 4 may place it (e.g. VI or the finale's whole-world view) with its credit line, never as the source of
  the Nifty 50, or drop it from photos.json / credits.md.
- **Rule 5 vs the brief's "A UNION BUDGET CAN CHANGE THE TAX" in 5E**: line 76 says those exact words while 5E is on screen, so the
  sentence stands on 5D's tax slate (visible through line 75, where it is not spoken) and 5E carries ANY UNION BUDGET MAY REWRITE IT.
  Likewise SRC_TAX ("TAX LAW IN FORCE …") appears from the END of line 74 (line 74 says "the tax law in force"); during line 74 the slate
  dates the rules as RATES SINCE 23 JUL 2024 / THE LAW AS IT STOOD IN DEC 2026. The voice says the rest.
- **S4D_W119 (₹19.7 lakh, XIRR 9.8% on 28 Feb 2020)** is a new screen-only figure: the worst window's saver valued one month before
  the end with the model's own `sip_window(2010, 4, 119)` (119 instalments, ₹11.9 lakh in), labelled COMPUTED. It shows "the last
  month did it" in one picture (the pot collapses ₹19.7 → ₹15.2 lakh). The index path's Feb → Mar 2020 drop says the same.
- **4B's path** uses month-end closes plus the window's first instalment (3 Oct 2000, TRI_FIRST): the axis note says MONTH-END
  CLOSES · A POINT A MONTH; the start point is labelled with its own date. **4D's path** adds the two crash days (labelled).
- **5A's ramp** (the "next ₹40,000 crore" slab) is drawn as 8 sub-steps computed from SEBI's rule (0.05 lower per ₹5,000 crore or
  part), asserted to meet the balance caps (0.95 / 1.05); only its first and last values are printed (1.35% → 1.00%). Old TER vs new
  BER are not the same measure: labelled (NOT QUITE THE SAME MEASURE); the voice says "the cost caps were cut", never "costs fell".
- **U4 / U5** keep stage 1's PAYOFF drafts; stage 4 may reword.
- The 4C glide starts with the camera 620 px left of the station (the frame's left edge shows the floor and a prop, not type): it
  reads as a reveal in the strips; stage 4 may judge it on the full render.

## Done (stage 2, 1 Jan 2027 UTC)

- `chapters/ch02.py` and `chapters/ch03.py` (below); hero / typed of lines 25-53 (`heroes43_s2.py`, the typed strings built from
  facts.py; make_beats **0 warnings**; id / text / spoken / gap_after of all 96 lines asserted unchanged against
  `script_voiced.json`; fact_notes untouched; the frozen voice files' md5s re-checked OK against `tools/long_film/L043/voice_hash.txt`).
- **facts.py: a STAGE-2 BLOCK** (`insert_block43_s2.py` + `facts/stage2_block.py`, between `# >>> STAGE-2 BLOCK BEGIN` / `# <<<
  STAGE-2 BLOCK END`, above the "later stages" line; the MODEL and FILM BLOCKS untouched: the script asserts everything outside the
  block equals stage 1's md5 f13bb4c7...). **md5 of facts.py after stage 2: f956ce2e3c23d9861b8bfa6b5c6c2164** (= stage 3's protected base). The block
  holds every on-screen string of II-III, computed and asserted: `_q2` (a RECREATION line must stand word for word in the research
  docstring), `_units_s` (1,000 / ≈ 833), `ILLUS_A` / `ILLUS_B` (F.ILLUS in two lines); II: `S2A_*` (the five prices, the counts,
  5 SACKS = ₹50,000, 3,400 UNITS, the ₹ ruler's ticks, AVERAGE COST ₹14.71 / AVERAGE PRICE ₹16.40 with their sums, LOW PRICE ·
  MORE GRAIN), `S2B_*` (PRICES REVERSED · ₹25 → ₹10, STILL 3,400 UNITS, AVERAGE COST ₹14.71 · UNCHANGED, WORTH ₹34,000, PUT IN:
  ₹50,000, SHORT BY ₹16,000, IF SOLD AT ₹10, the bin's ticks), `BIN2_TOP`, `S2C_*` (the two bins ₹85,000 / ₹34,000, VALUE = 3,400
  UNITS × LAST PRICE · COMPUTED, the answer-B slate), `S2D_*` (the heading, INDEX LEVEL RESCALED TO ₹10 ON 1 JAN 2008 · MECHANICS,
  NOT A FUND NAV, PAST, SRC_TRI, the 24 heaps = `UNITS_2008`, 1 JAN 2008 · ₹10.00 / 1,000 UNITS, 1 DEC 2008 · ₹4.41 / ≈ 2,270 UNITS,
  11 MONTHS LATER asserted from the dates), **`LUMP_LIST` / `LUMP_LIST6`** (the model's own `lump_vs_sip_12m` formula window by
  window: [((start year, month), lump sum ahead?)], asserted to give (319, 223) and (319, 195)), `S2E_*` (223 OF 319, ≈ 7 IN 10 ·
  COMPUTED, the condition, IF IT EARNED 6% A YEAR: 195 OF 319 · ≈ 61% · COMPUTED), `S2F_*` (the FINRA card: two exact quotes with
  ellipses, header FINRA (US REGULATOR) · 19 MAY 2026; PAY ARRIVES MONTH BY MONTH / NO LUMP SUM IN HAND / NOT A CHOICE AGAINST ONE;
  NEXT: III · THE MATHS OF TIME); III: `S3_PPL` (9.5 world px per ₹1 lakh: ONE scale for every bin of III), `S3A_*` (the formula
  lines, 120 SACKS · 10 YEARS, ₹20.7 LAKH, ₹12 LAKH PUT IN), `S3B_*` (the three bins, ticks ₹50 LAKH .. ₹2 CRORE, 3× THE YEARS / 11×
  THE MONEY with ₹2.28 CRORE ÷ ₹20.7 LAKH · COMPUTED, YEARS 21–30 ADD +₹1.51 CRORE / VS ₹76.6 LAKH IN YEARS 1–20 · COMPUTED), `S3C_*`
  (AGE 30–60 / 35–60 / 40–60, ₹2.28 CRORE / ₹1.34 CRORE / ₹76.6 LAKH, ₹29,768 A MONTH asserted to reach `late[30]`), `S3D_*` (the 20
  yearly monthly sums, YEAR 20: ₹25,270 A MONTH, FLAT ₹10,000 ₹24 LAKH IN ₹76.6 LAKH, +5% A YEAR ₹39.7 LAKH IN ₹1.08 CRORE), `S3E_*`
  (the 8% / 12% levels, drawn only, labels "8%" / "12%"; AMFI's calculator disclaimer, two exact quotes), `S3F_*` (NEXT: IV · REAL
  HISTORY). `PAYOFF` for U2 / U3 keeps stage 1's drafts (no override). No figure typed by hand in the chapters.
- `items.py`: new items at the END and three small opt-in extensions of stage-1 items (the docstring lists them): `GrainBin(below=True)`
  (the value below the money put in: jute stops at the value, the gone part is an empty hatched band), `GrainHeap(spot=)`,
  `Slate(qmark=True)` ("?" for each digit on a pale line), `Turned`, `PriceColumn`, `TallyGrid`, `TickMark`, `SizedSacks`, `Plate`.
  **Chapter I draws exactly as before**: frames at 0, 2.5, 8, 14.5, 18, 24, 40, 57, 71.5, 85, 100 s rendered with stage 1's items.py +
  ch01.py (a scratch copy) and with stage 2's are pixel-identical (max difference 0; the check is sensitive: 124 s differs).
- Helper scripts: `insert_block43_s2.py` (STAGE1_MD5 set), `heroes43_s2.py`, `hdsheet43.py` (1080p frames on a sheet),
  `facts/stage2_block.py` (scratchpad and `tools/long_film/L043/`, README updated).

### What chapter 2 contains (`chapters/ch02.py`, II · AVERAGING, HONESTLY, row 2, y 3,000, running LEFT, 2A at x 27,000 ... 2F at 0)

- **2A (25-29) FIVE MONTHS · FIVE PRICES** (ILLUSTRATION · MADE-UP PRICES on every frame of 2A-2C; SAME ₹10,000): five price slates
  (`PriceColumn`, "₹?" until each price is said on "ten" (nth 1) / "twelve" / "fifteen" / "twenty" / "twenty-five"), five SAME ₹10,000
  sacks drop in on "thousand", chalked pour spots (all the same size) under them; line 26: each sack tips and pours (a grain stream)
  into a heap whose AREA is true to its units (R0 185 px for 1,000): 1,000 on "thousand", ≈ 833 / ≈ 667 / 500 as their heaps pour,
  400 on "four" ("?" counts from L(26)); line 27: a bracket, 5 SACKS = ₹50,000 on "fifty", 3,400 UNITS on "three"; right: a ₹ ruler
  (₹ PER UNIT, ₹0-25, 36 px per ₹1) with the five prices as rungs (chalked as said), ghost labels AVERAGE PRICE / AVERAGE COST from
  arrival ("₹??.??" from L(28)); line 28: the red chalk line and **₹14.71** (AVERAGE COST, ₹50,000 ÷ 3,400 UNITS, COMPUTED) on
  "fourteen", the white dashed line and **₹16.40** (AVERAGE PRICE, (10 + 12 + 15 + 20 + 25) ÷ 5, COMPUTED) on "sixteen"; line 29:
  the ₹10 / ₹12 heaps ringed vermilion and their slates underlined on "more" / "cheap", LOW PRICE · MORE GRAIN (the method's name
  is never typed); HEAP AREA = UNITS, TO SCALE.
- **2B (30-32) PRICES REVERSED · ₹25 → ₹10**: the same five columns (slate, heap, count) in 2A's order under fixed MONTH 1-5 labels;
  on "backwards" the outer pair, then the inner pair, swap: each heap drains, its slate glides along an arc DOWN through the emptied
  places (the right-mover deeper, so no two slates meet; the count hides while moving), the heap re-forms at its new month
  (`PriceColumn(reform=True)`); a bin (₹0-60,000 on 0.011 px per ₹1, the same scale as 2C) fills with five bands of jute (the five
  sacks' ₹50,000) from 139.7 s; STILL 3,400 UNITS on "three", AVERAGE COST ₹14.71 · UNCHANGED on "cost"; line 32: the ₹10 slate
  ringed on "ten", on "worth" the top of the jute drains into a hatched empty band (`GrainBin(below=True)`), **WORTH ₹34,000** on
  "thirty-four" (3,400 UNITS × ₹10 · COMPUTED under the bin), the red chalk line at **PUT IN: ₹50,000** on "fifty", SHORT BY ₹16,000
  / IF SOLD AT ₹10. (Never "₹50,000 PUT IN": line 32's words.)
- **2C (33) SAME UNITS · SAME COST · TWO RESULTS**: two bins on 2B's scale, full on arrival: ₹10 → ₹25 (jute ₹50,000 + wheat to
  **₹85,000**, screen-only, computed) and ₹25 → ₹10 (jute ₹34,000 + the hatched band), the red chalk line PUT IN: ₹50,000 across
  both, VALUE = 3,400 UNITS × LAST PRICE · COMPUTED; **ANSWER B**: a NEW slate (B · ANSWERED / AVERAGING: WHAT IT REALLY DOES / IT
  SETS THE AVERAGE COST with a vermilion `TickMark` on "costs" / NOT THE RESULT on "result" / THE LAST PRICE DECIDES THAT), a flash.
- **2D (34-35) 24 MONTHS · JAN 2008 – DEC 2009** (INDEX LEVEL RESCALED TO ₹10 ON 1 JAN 2008 / MECHANICS, NOT A FUND NAV / PAST · … /
  NIFTY 50 TRI · … TO 31 DEC 2026 top left on every frame): **chapter II's revealing move**: the camera arrives pushed in (zoom 1.25,
  centre x - 620, y - 188: the tags, the 2008 row's start and its callout in frame), holds; the Jan 2008 heap pours on "first", **1,000
  UNITS** on "thousand" (1 JAN 2008 · ₹10.00 from "ten"); on "Eleven" the camera pulls back to the station (1.35 s) while Feb-Nov 2008
  pour one by one; 11 MONTHS LATER and an arrow; the Dec 2008 heap pours and is ringed, **≈ 2,270 UNITS** on "two" (1 DEC 2008 ·
  ₹4.41); the 2009 heaps follow. Two rows of 12 heaps (pitch 270, area true to units, 84 px radius = 1,000 units), every heap a
  `UNITS_2008` value, chalked spots until each pours; month letters; HEAP AREA = UNITS BOUGHT · ₹10,000 EACH MONTH. No line is drawn
  between months (no in-between values).
- **2E (36-37) LUMP SUM OR 12 MONTHLY SACKS?** (₹1.2 LAKH AT ONCE, OR ₹10,000 A MONTH FOR 12 MONTHS / FIRST TRADING DAYS · BOTH
  VALUED AT MONTH 12'S LAST CLOSE; PAST + SRC_TRI on every frame): all 319 windows as chalk tally marks in a calendar (`TallyGrid`:
  28 rows = start years 1999-2026, 12 columns = start months; `LUMP_LIST`), pale from arrival; from "hand" a sweep in date order turns
  the 223 lump-sum windows vermilion and the 96 others chalk white; **223 OF 319** ("???" from line 36) and ≈ 7 IN 10 · COMPUTED on
  "seven"; the condition lit on "hand": ONLY IF ALL ₹1.2 LAKH IS READY ON DAY 1 / AND THE WAITING CASH EARNS NOTHING; IF IT EARNED 6%
  A YEAR: 195 OF 319 · ≈ 61% · COMPUTED on "past"; a legend.
- **2F (38-40) FINRA · AND A SALARY**: FINRA's words on a RECREATION card (R2; header FINRA (US REGULATOR) · 19 MAY 2026; footer
  RECREATION · REAL WORDS · FINRA.ORG; "… spreading out your investments gradually has lower risk but often produces lower returns
  than lump sum investing …" marked on "lower"; "… doesn't apply when your funds are coming from a defined contribution plan since
  you're investing the money as you earn it …" marked on "earned" / "apply"); right: PAY ARRIVES MONTH BY MONTH (ghost, lit on
  "earned"), twelve sacks drop into their slots JAN-DEC on "salary" (1C's twelve), NO LUMP SUM IN HAND on "comparison", NOT A CHOICE
  AGAINST ONE on "apply"; line 40: NEXT: III · THE MATHS OF TIME and the arrow out LEFT on "itself"; Veil at E(40) + 0.1. Then
  scene.py's turn (U2 = stage 1's draft payoff; J3).

### What chapter 3 contains (`chapters/ch03.py`, III · THE MATHS OF TIME, row 3, y 6,000, running RIGHT, 3A at x 0 ... 3F at 27,000)

Every frame: F.ILLUS (two lines under each heading; four lines right-aligned in 3B). Every bin on ONE linear scale from ₹0 (9.5 world
px per ₹1 lakh); jute = money put in (a band = one year's ₹1.2 lakh), wheat = growth.
- **3A (41-42) THE CALCULATOR'S METHOD**: a slate (FV = P × ((1 + i)^n - 1) ÷ i × (1 + i) on "calculator"; P = THE SUM PAID EACH
  MONTH / i = YEARLY RATE ÷ 12 / n = NUMBER OF MONTHS / PAID AT THE START OF EACH MONTH on "method"; no figures, so pale from arrival);
  AMFI · MUTUAL FUNDS SAHI HAI · SIP CALCULATOR · READ 31 DEC 2026; 120 chalked sack slots fill a year a row from "Ten" (120 SACKS · 10
  YEARS); the 10-year bin: jute to **₹12 LAKH PUT IN** on "twelve", wheat to **₹20.7 LAKH** on "twenty" (true scale: a small bin).
- **3B (43-45) 10 · 20 · 30 YEARS**: three bins (axis ₹50 LAKH .. ₹2 CRORE; the ₹1.5 / ₹2 CRORE labels appear as the camera climbs,
  on dark `Plate`s where they lie on the stack bay's sacks); the 10-year bin full; the 20-year fills on "Twenty", **₹76.6 LAKH** on
  "seventy-six"; on "Thirty" the 30-year bin fills, RUNS OFF THE TOP (its top at y - 1,715, over the stack bay) and **the camera climbs
  it** (chapter III's revealing move: 204.96 -> 206.03, to centre y - 1,040) and holds there for lines 44-45: **₹2.28 CRORE** on "two"
  on a small slate beside the bin's top (with an arrow); one slate (lines pale with "?" digits until their words, `qmark`): 3× THE
  YEARS on "Three", 11× THE MONEY on "eleven", ₹2.28 CRORE ÷ ₹20.7 LAKH / COMPUTED; line 45: a dashed line at the 20-year level on
  "first", a vermilion bracket on the 30-year bin from ₹76.6 lakh to its top, YEARS 21–30 ADD **+₹1.51 CRORE** on "more", VS ₹76.6 LAKH
  / IN YEARS 1–20 · COMPUTED on "twenty". The legend (JUTE = MONEY PUT IN / WHEAT = GROWTH / ONE SCALE · FROM ₹0) right of the bins.
- **3C (46-48) START LATER · ALL STOP AT 60**: three bins lying along the aisle (`Turned(GrainBin, 90°)`, the same 9.5 px per lakh,
  growing RIGHT from x - 1,300; empty boxes until their words): AGE 30–60 fills on "thirty", **₹2.28 CRORE** on "two"; AGE 35–60 on
  "thirty-five", **₹1.34 CRORE** on "one"; AGE 40–60 on "forty", **₹76.6 LAKH** on "seventy-six" (₹36 / ₹30 / ₹24 LAKH IN); line 48: a
  dashed outline stretches the 40-60 bin to the 30-60 bin's length (TO REACH ₹2.28 CRORE AT 60 inside it) and **₹29,768 A MONTH** on
  "thirty" / FROM 40 · COMPUTED (the voice: "nearly thirty thousand").
- **3D (49-50) A RAISE EVERY YEAR**: twenty sacks, one a year, each 5% bigger in AREA (`SizedSacks`), drop into chalked slots from
  "five" (YEAR 1: ₹10,000 A MONTH; YEAR 20: ₹25,270 A MONTH; the first and last rimmed); ONE SACK PER YEAR · AREA = THAT YEAR'S
  MONTHLY SUM; two bins: FLAT ₹10,000 (₹24 LAKH IN, ₹76.6 LAKH, full) and +5% A YEAR (lit on "five"): jute to **₹39.7 LAKH IN** on
  "thirty-nine", wheat to **₹1.08 CRORE** on "one"; BOTH 20 YEARS.
- **3E (51-52) OTHER RATES, OTHER NUMBERS**: the 20-year bin at 10% (₹76.6 LAKH) with FAINT dashed marks at the 8% and 12% levels on
  "eight" / "twelve" (labels "8%" / "12%" only; no rupee figure for either: 12%'s ₹99.9 lakh is never a number on screen); FAINT
  MARKS: 8% AND 12%, ALSO ASSUMED; AMFI's calculator disclaimer on a RECREATION card (R3: "Mutual Funds do not have a fixed rate of
  return and it is not possible to predict the rate of return." and "Please note that these calculators are for illustrations only
  and do not represent actual returns."), marked on "fixed".
- **3F (53) THE SAME 10%, EVERY YEAR?**: ten equal heaps (ASSUMED: EVERY YEAR ALIKE); the camera arrives early (L + 0.05) so the
  vermilion strike lands on "nobody"; REAL YEARS: UP, DOWN, UNEVEN and NEXT: IV · REAL HISTORY on "real", the arrow out RIGHT; Veil at
  E(53) + 0.1. Then scene.py's turn (U3 = stage 1's draft: 3× THE YEARS · 11× THE MONEY / ILLUSTRATION · NOT A FORECAST; J4).

### Checked (stage 2; final code, final timing, words.json)

- `out/contact_ch02.jpg` (a still per line + extras: the 2B swap, the 2D push-in) and `out/contact_ch03.jpg` (a still per line +
  extras: mid-climb and the top of 3B); `out/strips_ch02.jpg` (1F -> U1 -> the scale -> J2 -> 2A, every station move, the 2D
  pull-back, 2F -> U2 -> J3 -> 3A) and `out/strips_ch03.jpg` (every move, the 3B climb, 3F -> U3 -> J4 -> 4A placeholder): the joins
  are clean; whips show the props (the open sack, the scale weights, the trunk). 1080p sheets at doubtful moments
  (`scratchpad/L043/hd_a.jpg`: the drain and WORTH ₹34,000, PUT IN, the two bins of 2C, the lit calendar, the top of the climb): the
  heaps read as wheat heaps and the sacks as sacks at 1080p; the hatched band reads as empty; every note legible.
- The 720p drafts with the voice **`out/draft_ch02.mp4`** (109.4-190.6 s, 2,436 frames, about 5 min on 3 workers) and
  **`out/draft_ch03.mp4`** (190.0-251.0 s, 1,830 frames, about 5 min), frames pulled at 28 + 28 landing moments
  (`out/draft_ch02_frames.jpg`, `out/draft_ch03_frames.jpg`): "?" (or nothing) before each word, the figure at once, never an
  in-between value; every ILLUSTRATION / PAST / SRC_TRI / RESCALED / COMPUTED / RECREATION label present where its figure shows.
- `checks43.py films/L043_sip_explained 0 252 0.25`: **0 findings**. `rule443.py films/L043_sip_explained 1 53`: clean but for the
  accepted RECREATION quotes (R1 in 12-13; R3 in 52). `make_beats.py`: **0 warnings**. `facts.py`: every assert passes. Voice md5s
  OK. `scene.py` and `chapters/ch01.py` unchanged (md5 as stage 1); chapter I pixel-identical (above).
- md5 after stage 2: facts.py f956ce2e3c23d9861b8bfa6b5c6c2164, items.py c294e82d5f7a04d0db4c46d33e678d0e, chapters/ch02.py
  ffd1a3d97b3085942dece76f45159b49, chapters/ch03.py dcac3b9dc3cbb323b9060e748dc0291e; scene.py 89c4476d..., ch01.py b9f97f97...
  (unchanged); narration.m4a a3eae4e78ed413e344c456e0940da02b (unchanged).
- Fixed after the passes: 2A's heap area was empty during line 25 (chalked pour spots) and its ruler column empty for 15 s (ghost
  AVERAGE labels; the "?" figures from L(28) only, so no red "?" breathes for 9 s); the price subs ran off the right edge (the sums
  as two lines; the ruler moved left); LOW PRICE · MORE GRAIN crossed the 5 % margin; 2B's columns piled up mid-swap (now the heaps
  drain and re-form while the slates glide on separate arcs, pairs in turn); 2B's grid lines crossed the bin (drawn behind it); 2B's
  bin sat black and empty for 5 s (fills after the swap); 2C's two COMPUTED subs collided (one VALUE = … · COMPUTED note); 2C's slate
  line was 17.9 px caps (wider slate, condensed type); 2D's heading touched the 7 % line in the push-in (re-aimed) and the 2008 row was
  half empty in the close frame (chalked spots); 2E's marks were too faint (bigger, brighter); 3A's slate line at 19.9 px (wider
  slate); 3B's labels at the top sat on busy sacks (one slate, the value on its own slate, plates under the tick labels), the heading
  block met the 30-year bin (four-line stamp) and the ₹1.5 CRORE label sat in the top 7 % before the climb (appears on "Thirty"); 3E's
  bin covered the stamp (lowered); 3F's strike happened mid-whip (the camera arrives early); 2C pinned 0.3 s longer.

### Unsure (stage 2)

- **Rule 5 vs the brief's wording of the lump-sum condition**: the brief's "WITH THE MONEY ALREADY IN HAND" repeats 6 words of line
  37, which is spoken while the count is on screen; the screen carries the same condition reworded: ONLY IF ALL ₹1.2 LAKH IS READY ON
  DAY 1 / AND THE WAITING CASH EARNS NOTHING (the voice itself says "with the money already in hand"). Likewise line 29's plan "MORE
  UNITS WHEN CHEAP" -> LOW PRICE · MORE GRAIN; "₹50,000 PUT IN" -> PUT IN: ₹50,000; "+5% EVERY YEAR" -> A RAISE EVERY YEAR / +5% A YEAR.
- **2A's heaps are true in AREA** (radius ∝ √units: 1,000 -> 185 px, 400 -> 117 px), labelled HEAP AREA = UNITS, TO SCALE (and 2D's,
  3D's sacks likewise); a reader may judge size by diameter. The counts are printed under every heap.
- **2B's swap** moves the slates across the middle column (₹15) for about 0.4 s each pair (the moving counts hide; the ₹15 count is
  briefly crossed). Accepted as motion.
- **3A's 10-year bin is small** (true to the chapter's one scale: ₹20.7 lakh = 196 px); the 120 sacks carry the station visually.
- **3B's 30-year bin lies across the stack bay** (its top 565 px beyond the aisle's kerb, over the sacks) so the camera can climb it
  without reaching chapter II's aisle; the labels up there sit on slates / plates.
- **The ₹16,000 (SHORT BY)** is a difference of two shown figures, not labelled COMPUTED on its own line (the bin's sub carries
  3,400 UNITS × ₹10 · COMPUTED). ₹85,000 (2C) is screen-only (3,400 × ₹25), shown from arrival, with the COMPUTED note.
- **U2 and U3 keep stage 1's PAYOFF drafts** (U2: AVERAGE COST BELOW AVERAGE PRICE / NO PROMISE OF A PROFIT; U3: 3× THE YEARS · 11×
  THE MONEY / ILLUSTRATION · NOT A FORECAST); they read well in the turns. Stage 4 may reword.
- `meta.json` not touched (no timing change); its chapter list already names II's and III's YouTube chapters.

## Done (stage 1, 1 Jan 2027 UTC)

- `facts.py`: a header (the film, CARE short form), the research file's docstring VERBATIM (every source tag), then **lines
  215-1063 of the research file copied VERBATIM between the ==== markers: THE MODEL BLOCK** (TRI_RAW / TRI_FIRST / TRI_LAST /
  TRI_DAYS, FACTSHEET_2026_12, add_months / xirr / sip_window / all_windows / median, WIN / W10 / BEST10 / WORST10 / MEDIAN10 / STATS /
  WORST / BEST / HIST10, the crash paths (CRASH_2008 / 2020, S2008_10M / 24M / 10Y / PATH, S2020_LOWDAY / PLUS12, LATEST10 / 20),
  UNITS_2008, LUMP_12M (+ CASH6), the factsheet checks, CPI, real_xirr / REAL_DECADE, SIP_MONTHLY / SIP_FY_TOTAL / SIP_ACCOUNTS,
  the SEBI tables, BER_EQUITY_2026 / TER_EQUITY_2018 / blended_cap, DIRECT_VS_REGULAR_FY22, TAX_EQUITY_MF, fv / fv_step / RATES /
  GRID / MAIN / late / catch_up / STEP5, the cost gaps, NAVS_UP / NAVS_DOWN / rca, every derived value, TRUE_SCALE, every assert,
  TITLE_IDEA / TITLE_ALTERNATES, TIME_SENSITIVE, LEFT_OUT, CARE, STORY, PHOTOS; checked equal line by line by
  `assemble_facts43.py`). Below it the stage-1 **FILM BLOCK** (all asserted): formatters `grp()` (Indian grouping), `rs()`,
  `lakh_s()`, `crore_s()`, `pct()`, `dmy()`, `my()`; `_DOC`, `_SRC_TEXT`; `AIR_DATE`; the honesty labels (`EDUCATION`, `COMPUTED`,
  `RECREATION`, `PAST`, `CONV`, `ILLUS`, `ILLUS_NAV`); the dated labels (`SRC_AMFI`, `SRC_TRI`, `SRC_REGS`, `SRC_DVR`, `SRC_TAX`,
  `SRC_MC`, `SRC_AMFI_PAGE`, `SRC_MFSH`, `SRC_FINRA`, `SRC_MSTAR`, `SRC_FAJ`, `SRC_CPI`); THE UNIT (`UNIT`, `UNIT_SUB`); `CHAPTERS`
  (the J boards), `PAYOFF` (the U slates: drafts; a later stage overrides one with `PAYOFF_OVERRIDE.update({n: (...)})` in its own
  block), `LEGEND`, `LOOPS` (1B's slates); every on-screen string of chapter I (`A_*`, `B_*`, `C_*` incl. the RECREATION lines
  `C_REC`, `D_*`, `E_*`, `F_*` incl. `F_BARS`); and an assert for every figure and rounding the VOICE says in all 96 lines (grouped
  by chapter, line numbers in the comments: "almost three times", "about 2,270", "eleven months later", "about 7 of 10", "nearly
  ₹30,000", "more than the first twenty", "about ₹62,000", "31%", "38%", "above ₹50,000 crore", "about one point", "just once",
  ...). `python3 films/L043_sip_explained/facts.py` re-runs every assert. **md5 of facts.py after stage 1: f13bb4c793823b2672b11ab9b9b5129d** (stage 2's
  protected base). Later stages add their blocks at the END of facts.py, above the "later stages" line (`insert_block43_sN.py`),
  and never re-run the assembler.
- `script.json`: 96 lines in 6 takes, `text` / `spoken` / `hero` / `typed` / `gap_after`, and 11 `fact_notes` (no new research,
  the title windows, one note per chapter with every computation, the DATE RULE, CARE and chronology, the pronunciation test).
  Lint: **0 warnings**; `beats.md` timed. Written by `make_script43.py` (text / spoken / gap; do NOT re-run), hero / typed and
  fact_notes by `heroes43.py` (lines 1-24 = what chapter I builds; 25-96 = stage 1's PLAN marked "PLAN": refine them with your own
  heroes43_sN.py, asserting against `script_voiced.json`).
  **Story** (time only moves forward after take 1; each chapter ends on a hand-off): HOOK (1-11: ₹10,000 a month into the Nifty
  50 for exactly ten years; one saver from October 2000 -> about ₹40.8 lakh, another from April 2010 -> about ₹15.2 lakh; both put
  in ₹12 lakh; "almost three times the money"; past index results, not any fund, before fees or tax; "systematic investment plan,
  or S-I-P"; **OPEN LOOP A** "what did the second saver do wrong? Nothing. The answer is in the dates." (-> IV), **B** "S-I-Ps are
  said to average out the market. They do, but not the way most people think." (-> II), **C** "one cost compounds just as surely
  as the returns" (-> V); "First, the machine itself.") · I THE MACHINE (12-24: AMFI's definition; ₹500 minimum; units at the
  day's N-A-V; net assets ÷ units outstanding, daily, SEBI's rules; the 3 pm cut-off; more units on a cheap day; a trust under
  SEBI's rules in force since April 2026: trustee, AMC, custodian; November 2026 by AMFI data released 10 Dec 2026: ₹31,965 crore,
  9.99 crore accounts, about ₹3,200 each; "what happens to all those units when prices swing?") · II AVERAGING, HONESTLY (25-40)
  · III THE MATHS OF TIME (41-53) · IV REAL HISTORY (54-66) · V COSTS AND TAX (67-77) · VI STAYING POWER (78-93) · FINALE (94-96:
  "The same ₹10,000 a month, the same index: ₹40.8 lakh, or ₹15.2 lakh." / "Behind them stand 211 ten-year runs, each with its
  own dates." / "One decade never described all of them."). The stations of II-VI are planned in LAYOUT.md.
  Cut from the researcher's STORY (not voiced): the real-decade deflation (Jan 2016 - Dec 2025, 14.5% nominal = 9.5% real: screen
  only if wanted), SIP AUM ₹19.47 lakh crore / 21.9% of ₹88.89 lakh crore (screen only), the folio-size table (76% at ₹3,000 or
  less: screen only), the exit-load "generally 1-2%", the 15- and 20-year windows (screen only), the ₹3 lakh tax example
  (₹21,875, screen only as ILLUSTRATION), the 8% / 12% grid values (no hero number). The chapter ORDER is the brief's; years in
  the voice are arranged so the chronology lint passes (see "Honesty rules").
- **Voice: Chatterbox** (see "The voice": built, checked, FROZEN).
- `meta.json`: title (56 characters), `title_alternates` (TITLE_IDEA + the research's four), description **2,699 bytes before photo
  credits and chapters** (summary with search phrases and BOTH date ranges, "past index results, not a fund, before costs and
  tax"; notes: the computed windows and conventions, the illustrations (assumed rates), what else is computed, the dated figures
  (AMFI Nov 2026 released 10 Dec 2026; SEBI regulations in force 1 Apr 2026; SEBI FY 2021-22 data; tax law in force Dec 2026, rates
  since 23 Jul 2024; a Union Budget can change tax rules); short sources with dates; "For education only. Not financial advice.";
  5 hashtags); as `pipeline/upload.py` `build_body` builds it with the photo credit and 18 chapters: **3,736 bytes**. Tags (16),
  localizations es / pt / hi / id / de / fr (titles 53-58 characters; Hindi in Devanagari), `sources` (18, with URLs),
  `disclaimer`, `care`, a thumbnail block (the real thumbnail is the hook frame: `thumb_t` 21.0 s = 1A just after line 5, before the frame-fixed disclaimer fades in (both bins
  risen, the red chalk line, 2.7×, the slate PAST · 10 YEARS · INDEX, NOT A FUND); stage 4 decides on the render and LOOKS at the
  png), `pillar` **money_math**, `currency`, `airs`, YouTube chapters as `{"title", "line"}` (18, the first at line 1, the shortest
  10 s: "What an SIP is" 0:44-0:54; stage 4 may merge it), `end_screen` {start 457.590, end 473.590, after_line 93}, `lead` 0.4,
  `tail` 4.507 (set by `set_tail43.py`: the end screen is the last 16 s from L(94) - 0.4; lines 94-96 last 11.1 s and are all
  spoken over the end-screen composition). Generator: `make_meta43.py` (re-run after any timing change).
- `photos.json` + `assets/`: **P01** `P01_dalal_street_mumbai.jpg` (Niyantha, CC BY 2.0, Flickr via Openverse; already credited in
  the repo as `assets/photos/dalal_street_mumbai.{jpg,json}` (the spec name), the credit json also beside the film's copy; looked
  at: a street of stone office buildings, distant pedestrians from behind, a bank's blue sign at the top-left edge: crop
  0.24,0.04,1.0,0.96 cuts the sign and the nearest walkers; label "DALAL STREET, MUMBAI"; never the source of the Nifty 50). NOT
  placed in chapter I (PLAN: 4A). The research's new Commons lead (the NSE building, PD, 2006) was tried through
  `tools/fetch_photo.py search` once: Openverse throttled (no answer in 150 s); not pursued (the film is drawn). The BSE tower photo
  is not used. `recreations`: **R1** (1C): AMFI's SIP definition (real words). `credits.md`: a draft.
- `LAYOUT.md`: the world, the accent, the unit, the type, the geometry, sizes, the turns, the open loops, the stations per chapter
  (chapter I as built, II-VI planned), the finale and the end screen.
- `scene.py` (the scaffold, made from L042's: the look (charcoal-based, dark), the board (`items.GodownBoard`), the dusk light
  (`DuskLight`, lanterns flicker), the caption mask (`BoardBand`, top 0.80), the U-slate payoffs (`PayoffSlate`, chalked on from
  E(last) - 0.20, a flash at E + 1.00; `F.PAYOFF_OVERRIDE` honoured), the J numerals (`NumeralLit`, vermilion), the turns (over the
  cross-aisle with the weighing scale at zoom 0.46), placeholders, the placeholder finale with the end-screen composition, and
  the frame-fixed `ctx.disclaimer` = `F.EDUCATION` from L(6) to the finale's start), `items.py` (this film's items; the docstring
  lists them), `probe_ch.py` (contact sheet per chapter; `L043_PROJECT=<dir>` probes a scratch copy), `fonts/` (LICENSES.txt),
  `credits.md` (draft).
- **Chapter I complete**: `chapters/ch01.py`, lines 1-24. See below.

### What chapter I contains (`chapters/ch01.py`, row 1, running RIGHT, stations 1A..1F at x = 0 ... 27,000)

- **1A (lines 1-7), frame 0, moving**: two long wooden grain bins on ONE linear ₹ scale (₹0-45 lakh chalked, `PPU` 24 world px per
  lakh, base y + 480; bins centred x - 1,250 / x - 600, 380 wide; axis at x - 1,490), OCT 2000 – SEP 2010 / APR 2010 – MAR 2020 under
  them; the slate (x + 880, y - 390, 1,900 x 760): PAST · 10 YEARS · INDEX, NOT A FUND / NIFTY 50 TRI · NSE INDICES · TO 31 DEC 2026 /
  BEFORE COSTS AND TAX · COMPUTED / ₹10,000 ON THE FIRST TRADING DAY OF EACH MONTH / VALUED AT THE LAST CLOSE · XIRR, all on screen at
  t = 0. From before frame 0 (T0 = -2.6) the jute (money put in, a band a year, a falling stream of sacking) rises in both bins to
  ₹12 lakh as line 1 ends, while the camera eases in (zoom 0.895 -> 0.915); line 2 "forty": the left bin's wheat pours up to ₹40.8
  lakh (1.1 s, a falling grain stream), **₹40.8 LAKH** lands ("?" from L(2)) with XIRR 23.2% A YEAR; line 3 "fifteen": the right bin
  to **₹15.2 LAKH** (XIRR 4.6% A YEAR); line 4 "twelve": the red chalk line snaps across both at ₹12 lakh (a puff of chalk dust) and
  **₹12 LAKH PUT IN, BOTH**; line 5 "three": 2.7 dashed copies of the short bin stacked along the tall one, **2.7×** ("?" before) /
  COMPUTED · 40.8 ÷ 15.2; line 6: the slate's first and third lines underlined vermilion on "past" and "fees"; line 7 "S-I-P": HOW
  DOES SIP WORK? stencilled (a tin plate lifts away). `ctx.hook` holds the bins (binL, binR), x, y, XL, XR, base, ppu for the finale.
- **1B (lines 8-11)**: THREE OPEN QUESTIONS; three clerk's slates (x - 1,220 / x / x + 1,220), printed pale from arrival and lit on
  their lines with a flash (`ctx.loops`): A THE LATER START: / A MISTAKE? / ANSWER: CHAPTER IV; B AVERAGING: / WHAT IT REALLY DOES /
  ANSWER: CHAPTER II; C A COST THAT / COMPOUNDS / ANSWER: CHAPTER V; line 11 "machine": NEXT: THE MACHINE + arrow.
- **1C (lines 12-13)**: WHAT AN SIP IS; AMFI's definition on a RECREATION card (R1; Vesper Libre 76; "a fixed amount" marked on
  "fixed", "say once a month" on "once"); twelve chalked slots JAN ... DEC that fill with sacks one by one from "once" (0.13 s apart);
  then **1 SACK = ONE MONTH'S ₹10,000** stencilled (THE UNIT) / THE GRAIN IN IT = THE UNITS IT BUYS; MINIMUM ₹500 A MONTH · ₹250 UNDER
  CHHOTI SIP on "five".
- **1D (lines 14-17)**: NAV · THE PRICE OF ONE UNIT; the formula slate (NAV = on L(14) + 0.5; NET ASSETS on "net"; ÷ UNITS
  OUTSTANDING on "divided"; WORKED OUT DAILY · REG. 43 and SEBI MF REGULATIONS, 2026 on "every"); the clerk's clock at 3:00 (its hands
  spin in from L(16), the cut-off sector fills vermilion on "three"), MONEY IN BY 3:00 PM / CLOSING NAV OF THE DAY / EQUITY SCHEMES ·
  SEBI MASTER / CIRCULAR · 20 MAR 2026; two SAME ₹10,000 sacks, a big wheat heap grows on "cheap" (CHEAP DAY / MORE UNITS) and a small
  one on "dear" (DEAR DAY / FEWER UNITS), no figures.
- **1E (lines 18-21)**: THE TRUST (lit on "trust") / SEBI (MUTUAL FUNDS) REGULATIONS, 2026 · IN FORCE 1 APR 2026; the sealed godown
  (`TrustPlan`, x + 180, y + 130, 1,400 x 940; twelve sacks inside, warm once lit); the padlock on the door turns vermilion on
  "trustee" (TRUSTEE COMPANY / HOLDS IT IN TRUST · REG. 2(1)(BBB), an arrow to the lock), unit-holder tokens on "holders" (UNIT
  HOLDERS / OWN THE UNITS), the register on "asset" (AMC / MANAGES THE SCHEME / REG. 12), the strongbox and key on "custodian"
  (CUSTODIAN / SAFEKEEPING OF ASSETS / REG. 13).
- **1F (lines 22-24)**: SIP MONEY, EVERY NOVEMBER; eleven jute bars 2016 ... 2026 on one scale (1,120 px = ₹31,965 crore), the past
  ten roll up from L(22) + 0.2, the 2026 bar on "thirty-one" (rimmed vermilion); **₹31,965 CRORE** ("?" from L(22)) / AMFI · NOVEMBER
  2026 · RELEASED 10 DEC 2026 / 8.2× IN TEN YEARS · COMPUTED; **9.99 CRORE SIP ACCOUNTS** on "nine" / CONTRIBUTING · NOVEMBER 2026;
  **≈ ₹3,200 PER ACCOUNT** on "three" / A MONTH · COMPUTED · ACCOUNTS, NOT PEOPLE; line 24: NEXT: II · AVERAGING, HONESTLY and the
  arrow out RIGHT; the station sinks back (Veil 0.30) at E(24) + 0.1. Last key E(24) - 0.15.
- Then scene.py's turn: U1's payoff is chalked on from E(24) - 0.20 (CLOSED · I · THE MACHINE / FIXED SUM · FIXED DATE · THAT DAY'S
  NAV / UNITS, HELD IN A TRUST, the last line vermilion and underlined), the camera lands on it (E + 0.55), holds, glides over the
  cross-aisle (the weighing scale) to J2 (II · AVERAGING, HONESTLY · AVERAGE COST · REVERSED PRICES · LUMP SUM), whose numeral lights
  vermilion at L(25) - 0.30; chapter 2 lands on 2A (a placeholder until stage 2).

### Checked (stage 1; final code, final timing, words.json)

- `out/contact_ch01.jpg` (frame 0, 2.5 s and 14.5 s, and a still per line at its landed moment) and `out/strips_ch01.jpg` (the hook
  0-6 s, and every move: 1A->1B, 1B->1C, 1C->1D, 1D->1E, 1E->1F (6 frames each) and 1F->U1->the cross-aisle->J2->2A (8 frames)): no
  empty frame (the props, the lanterns and the stack bays pass by); the turn shows the payoff chalked on U1, the weighing scale in
  the cross-aisle and J2's numeral lit. A 1080p still of the hook (`scratchpad/L043/still_18.jpg`): the bins read as wooden bins of
  sacking and wheat, the basalt as stone flags, the slate as slate, the sacks under the captions as sacks; type sharp.
- The 720p draft with the voice **`out/draft_ch01.mp4`** (0-114.5 s, 3,435 frames on 3 workers, about 7 min) and frames pulled
  from it at 24 landing moments (`out/draft_ch01_frames.jpg`): every figure lands on its word, "?" before, the value at once, never a
  value in between (₹40.8 LAKH on "forty", ₹15.2 LAKH on "fifteen", ₹12 LAKH PUT IN, BOTH on "twelve", 2.7× on "three", ₹31,965 CRORE
  on "thirty-one", 9.99 CRORE SIP ACCOUNTS on "nine", ≈ ₹3,200 PER ACCOUNT on "three"); the bins move from frame 0 (the jute and its
  falling stream rise from before frame 0, the camera eases in); the sacks drop into their slots on "once"; the heaps grow on
  "cheap" / "dear"; the padlock, register and strongbox light on their words; U1's payoff and J2's numeral in the turn.
- `checks43.py films/L043_sip_explained 0 113 0.25`: **0 findings** (no text closer than 5 % to a side or 7 % to the top in a
  hold, nothing readable under the 74 % line, no text under 20 px caps at 1080p, no overlaps). `rule443.py films/L043_sip_explained
  1 24`: **clean** but for the accepted RECREATION quote (R1, lines 12-13). `make_beats.py`: **0 warnings** (96 beats, timed).
  `facts.py`: every assert passes. The voice files' md5 match `voice_hash.txt`. The whole film builds and probes end to end
  (placeholders for II-VI; the placeholder finale parks the whole godown 6-54 % across from L(94) - 0.45: `out/contact_custom.jpg`).
- Fixed after the passes: the hook's camera offsets pushed the scale labels and the slate into the 5 % margins (26 EDGE flags:
  every hold now within ± 30 of its station at zoom 0.9105; the axis moved right 40; frame 0 at zoom 0.895 so 72-px notes keep 20
  px caps); the frame-0 slate's conventions line was auto-shrunk to 19.8 px caps (the slate widened to 1,900); RecCard footers
  66 -> 72; 1D's "SEBI MF REGULATIONS, 2026 · REG. 43" shrank (split into two lines); 1E's right labels and 1F's right column ran
  past x + 1,830 (moved in; the bars re-pitched 180); "9.99 CRORE ACCOUNTS" collided with the caption text (make_beats: now "9.99
  CRORE SIP ACCOUNTS"); 1B's slates were mostly empty (larger type); NEXT arrows crossed their labels (placed after the measured
  text); the frame-0 bins looked static (the jute now starts rising 2.6 s before frame 0 with a falling stream of sacking, and a
  grain stream while the wheat pours); the wheat texture read as sand at 1080p (grains drawn larger); the dusk too flat (stronger
  lamp pools, a flicker); the dear-day heap landed 0.3 s before the whip (pinned: it grows earlier and 1D's last key is E(17) +
  0.15). md5 after stage 1: scene.py 89c4476d333301e4f5d0334eb3e14627, items.py 052b2faf06cf094eef83e2facc2ebc24, chapters/ch01.py b9f97f97c43b9ed2c31c285d030bb8d1, facts.py
  f13bb4c793823b2672b11ab9b9b5129d.

### Unsure (stage 1)

- **The title** is the question form ("How Does SIP Work? ₹10,000 a Month: ₹15 Lakh or ₹41 Lakh"), not the research's TITLE_IDEA
  ("SIP Explained: ..."): analytics favour the searchable question first. Both are in meta.json (`title_alternates`).
- **The hook's push-in is gentle** (zoom 0.895 -> 0.915 over line 1): a deeper push would cut the slate or the scale (the 5 %
  margins) or drop the 72-px notes under 20 px caps at frame 0; the motion from frame 0 is the two bins filling with their falling
  streams, then the surges on "forty" / "fifteen" and the chalk line on "twelve". Stage 4 may judge it on the render.
- **Line 18 "in force since April 2026"** is heard "enforced since" by both Whisper models (same meaning; the captions read "in
  force"); accepted, not re-voiced. **"AMFI"** is written "ANFI" by Whisper (lines 12, 22; the narrator says "am-fee").
- **Word balance**: 336 / 430 / 428 / 265 words for stages 1-4 (the guide: about 300 / 380 / 380 / 300); stage 4 carries the fewest
  words (it also carries the sound, the render and the pipeline work).
- **GrainBin cannot show a value BELOW the money put in** (it keeps total >= put): II's reversed-price result (₹34,000 for ₹50,000)
  needs a small extension (e.g. a `loss=` key that drains the jute below the red line, or two bins).
- **The YouTube chapter "What an SIP is" is exactly 10 s** (0:44-0:54); stage 4 may merge it with the next ("What an SIP is · NAV
  and the 3 pm cut-off") when it re-runs make_meta43.py.
- **P01 is not on screen yet** (PLAN: 4A). The NSE-building lead (Commons, PD) was not fetched (Openverse throttled); the film is
  drawn. `pipeline/briefs/looks_used.txt` was NOT edited (pipeline is read-only): see the checklist.
- **1F shows ten past November values only as bar heights** (no figures; context; ₹3,884 crore for Nov 2016 is in facts.py if a
  later stage wants it with the 8.2×).
- The J1 board (chapter I's title) sits in the left end bay and is never on screen in chapter I (the film opens on 1A, as in
  L040-L042); stage 4 may show it in the whole-world view.

## The voice (Chatterbox; built, checked, lines 3, 57, 63, 67 re-voiced, FROZEN)

- **Chatterbox** (`films/_kit/voice.json`: exaggeration 0.5, cfg 0.5, temperature 0.7), lead 0.4 s, tail **4.507 s** (`meta.json`;
  set by `set_tail43.py` so the end screen is exactly the last 16.0 s from L(94) - 0.4 = 457.590 s: the finale's three lines last
  11.1 s), one take per chapter (each line voiced on its own, seed 1000 x id + attempt, joined with 0.65 s pauses), chapter pauses
  **2.8 s** (`gap_after` of lines 24, 40, 53, 66, 77), line 93's `gap_after` **3.0 s** (the finale's lift-off), breathing gaps
  0.35-0.7 s. Total **473.590 s (7:53.6)**.
- Spellings in `spoken` (keep them in any splice): numbers in words, Indian style ("ten thousand rupees a month", "forty point eight
  lakh rupees", "thirty-one thousand, nine hundred and sixty-five crore rupees", "nine point nine nine crore", "fourteen point
  seven one rupees", "two point two eight crore", "thirteen point five percent a year", "twenty twenty-one to twenty-two", "July
  nineteen ninety-nine", "October two thousand", "January two thousand eight", "the twenty-third of July twenty twenty-four");
  "systematic investment plan" once (line 7), then **"S-I-P" / "S-I-Ps"** (letters; Whisper writes SIP); **"N-A-V"** (letters; "the
  net asset value" said once, line 14); **"SEBI"** and **"AMFI"** as written ("the mutual-fund industry body, AMFI" once, line 12;
  "the industry body's calculator" in III); "Nifty fifty"; "rupee cost averaging" (no hyphen in `spoken`; `text` keeps
  "rupee-cost"); "three in the afternoon" (text "3 pm"); "A US regulator's investor guide" (FINRA is never said); XIRR is never said
  ("a year"); no dollar figure.
- How it was built (all logged): the pronunciation test first (`name_test43.py`, `names.txt`, log `tools/long_film/L043/
  names_test.log`; small.en + medium.en, beam 5, word times; 16 phrases): "S-I-P", "S. I. P.", "S I P" and "ess eye pee" all heard
  "SIP" with 0.56-0.68 s tokens (letters, not the word "sip"): "S-I-P" chosen; "N-A-V" heard "NAV" (0.50 s, letters; "N. A. V." was
  clipped to 0.32 s); "SEBI" heard "SEBI" ("see-bee" heard "CB": not used); "AMFI" heard "AMFI"; lakh / crore, custodian, trustee,
  expense ratio, exit load, capital gains heard right; "rupee-cost" heard "root-be-cost" by medium (the spoken text drops the
  hyphen; line 29 then heard right by both models); "cess" heard "SES" (screen only); FINRA heard "FINRES" / "FINRAZ" (never said).
  Then the voice: `chatterbox43.py` (log `audio/chatterbox.log`; 96 lines in about 35 min, **0 below 0.85**, small.en mean 0.985),
  then `KEEP_TAKES=1 tools/film_build.sh films/L043_sip_explained voice` (split, narration, fonts, assets; **0 flagged**),
  `set_tail43.py`, the build again, `word_times.py`. Then **medium.en, beam 5, on ALL 96 lines** (`medium_check43.py`,
  `audio/voice_check_medium.json`, log `scratchpad/L043/medium.log`; soundfile -> numpy).
- **Fixed after the checks** (`splice_chain43.sh` -> `splice43.py`, one line at a time with a re-split between, `REQUIRE=` a word both
  models must hear; every first attempt heard 1.00 / 1.00): **3** "about fifteen point two lakh" (medium "15.2 laughs" / "laps" in all
  four windows of `line_retest35.py`; small right) -> `spoken` "... fifteen point two lakh rupees." (as line 2) and re-voiced
  (REQUIRE=lakh: both "15.2 lakh rupees"); **57** "and rode a boom" (both models "wrote a boom") -> re-voiced (both "rode"); **63** "The
  last month did it" (both "the last monk") -> re-voiced (both "month"); **67** "SEBI caps ..." at a line's start (both "SC Buy" /
  "SCBuy") -> re-voiced (both "SEBI"). The re-voiced lines and their neighbours (2-4, 56-58, 62-64, 66-68) were re-checked with
  medium and merged; `audio/voice_check.json` (small.en) has the splices merged. The first takes are in `scratchpad/L043/takes_v1/`.
- **Accepted** (the remaining differences; small.en mean 0.988, medium.en mean 0.986, 83 of 96 lines at 0.97 or more): number
  formats (12 more / 14th / 2021-22 / "Tax is dated 2" for "too", 61, 64, 74), spellings ("installment", "U.S.", "ANFI" for AMFI in
  12 and 22, "NAV,"), **18** "enforced since April 2026" for "in force since" (both models; the meaning is the same and the
  captions read "in force"), **19** medium "holds his property" / small "property and trust" (each model slips on a different word;
  `line_retest35.py` hears "holds its property in trust" in all four windows), 34 / 54 / 58 / 81 (formats only).
- **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice` (except with
  `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move. (`hero` / `typed` may be edited;
  then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L043_sip_explained`.) md5 of the frozen
  files: `tools/long_film/L043/voice_hash.txt` (check: `cd films/L043_sip_explained && md5sum -c ../../tools/long_film/L043/voice_hash.txt`);
  a copy of the frozen script: `tools/long_film/L043/script_frozen.json` (voice fields) and `script_voiced.json` (as voiced, with
  heroes).
- `audio/voice_check.json` (small.en, all 96, the re-voiced lines merged by splice43.py) and `audio/voice_check_medium.json`
  (medium.en, all 96, the re-voiced lines and their neighbours re-checked and merged) are complete; `audio/words.json` is written.
  **Commit** `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and
  `fonts/` with the film (the owner's job).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I The machine (with the hook) | `chapters/ch01.py` | 1-24 | 0.40 | 109.71 | 109.3 s | 336 | row 1 (y 0), right | BUILT (stage 1) |
| 2 II Averaging, honestly | `chapters/ch02.py` | 25-40 | 112.51 | 187.82 | 75.3 s | 243 | row 2 (y 3,000), left | BUILT (stage 2) |
| 3 III The maths of time | `chapters/ch03.py` | 41-53 | 190.62 | 247.44 | 56.8 s | 187 | row 3 (y 6,000), right | BUILT (stage 2) |
| 4 IV Real history | `chapters/ch04.py` | 54-66 | 250.24 | 314.82 | 64.6 s | 217 | row 4 (y 9,000), left | BUILT (stage 3) |
| 5 V Costs and tax | `chapters/ch05.py` | 67-77 | 317.62 | 381.25 | 63.6 s | 211 | row 5 (y 12,000), right | BUILT (stage 3) |
| 6 VI Staying power | `chapters/ch06.py` | 78-93 | 384.05 | 454.99 | 70.9 s | 226 | row 6 (y 15,000), left | BUILT (stage 4) |
| Finale | `chapters/finale.py` | 94-96 | 457.99 | 469.08 | 11.1 s + 4.51 s tail (end 473.59) | 39 | U6, then the lift-off to the whole godown | BUILT (stage 4) |

Total 473.590 s (7:53.6), 1459 spoken words (1459 by split()), 96 lines; end screen 457.590-473.590
lines 1-24: 336 words, 109.3 s
lines 25-53: 430 words, 134.9 s
lines 54-77: 428 words, 131.0 s
lines 78-96: 265 words, 85.0 s

Word balance per stage: stage 1 (lines 1-24) 336 words / 109.3 s; stage 2 (25-53) 430 / 134.9 s; stage 3 (54-77) 428 / 131.0 s;
stage 4 (78-96) 265 / 85.0 s + the sound, render and pipeline work (the brief's guide: about 300 / 380 / 380 / 300). Pauses between
chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`.

## What stages 2-4 must know

- **The voice is final** (see "The voice"). Timing: `ctx.L(i)` / `ctx.E(i)` / `ctx.W(i, word)` (words.json; a case-insensitive
  SUBSTRING of the SPOKEN text: check the word is not inside an earlier word of its line: e.g. "two" inside "twenty-two", "one"
  inside "twenty-one" / "thirty-one", "four" inside "fourteen" / "forty", "ten" inside "often" / "fifteen", "eight" inside
  "eighteen", "six" inside "sixty", "five" inside "twenty-five" (line 25: ask "twenty-five" for the last price), "day" inside
  "days", "cost" inside "costs", "unit" inside "units", "fund" inside "funds", "S-I-P" inside "S-I-Ps"; use `nth=` for a repeat;
  `python3 words43.py PROJECT A B` lists every word with its heard time). The turn lands on chapter n's J board at L(first) - 0.45;
  the chapter's first key is due at L(first) + 0.35 .. 0.55 on station A (even chapters: x = 27,000, travelling LEFT).
- **Rows go DOWN** (y = (ch - 1) x 3,000). Even chapters travel LEFT (station A at x = 27,000; arrows out point left).
- **The stack bay is the bottom of the frame** (the aisle's kerb from y + 900, its edge at y + 960): nothing readable below y + 759
  (the 74 % line at the hold zoom 0.9105); content x ± 1,830, y - 800 .. y + 780 (top 7 %); **keep camera centres within ± 30-40
  of the station and the zoom at Z = 0.9105 (+ at most 0.006)** (move the light with `light=` instead): any wider offset pushes
  the station's outer labels into the 5 % margin (checks43 flags EDGE; stage 1 fixed 26 of them this way).
- **No station may arrive half-empty or show a blank card**: lay every station out on arrival (objects, chalked slots, ghost
  labels without figures, pale slates, "?" figures) and light things on their words. **A label that carries a figure is never
  readable before its word** (`txt(..., t_in=word)`, `ctx.Land(..., spin_from=)` / ch01's `land(..., q_from=)`).
- **One unit**: 1 SACK = ONE MONTH'S ₹10,000; the grain = the units (`draw_sack`, `SackRow`, `GrainHeap`, `GrainBin`). Money PUT IN
  is jute (`GrainBin` put keys, `JuteBar`), the GAIN wheat (`GrainBin` total keys); amounts of one kind on ONE linear ₹ scale (bins
  and bars from 0); the red chalk line (`ChalkLine`) marks money put in. Vermilion = the key figure / the mark; gold `GRAIN` =
  XIRR / growth notes; nothing else is coloured for meaning.
- **Build stations from physical objects that move and change** (bins that fill and pour, sacks that drop into chalked slots,
  heaps that grow, slates lit line by line, chalk lines that snap, stencils sprayed, the clock's sector, the padlock turning
  vermilion, jute bars rolling up); labels only for sources. Charts only from the embedded data (no invented in-between values;
  a labelled gap where a value is missing).
- **Callbacks set up in chapter I**: (a) **1B's slates** (`ctx.loops`, A B C): answer **B in II** (2C), **A in IV** (4D or 4F), **C
  in V** (5C), each with a NEW small `items.Slate` carrying the question and a vermilion tick (or a `Ring` / `Rule` tick) on the
  answering line; stage 4 may tick 1B's three in the whole-world view. (b) **1A's bins** (`ctx.hook`: binL, binR, base, ppu, XL,
  XR): the finale brings the two bins back (big) with the 211-window histogram behind them; IV's histogram can mark the two
  windows (23.2% and 4.6%). (c) **1C's twelve sacks / the unit**: II's five monthly sacks and 2D's 24 monthly heaps; III's yearly
  step-up sacks; VI's "stop" (sacks stop arriving, the stack stays). (d) **1D's cheap / dear heaps**: II's five heaps at five
  prices. (e) **1F's November bars**: VI's yearly SIP money bars (FY 2020-21's dip). (f) the 1E trust: V (costs are taken inside
  the trust: the BER is a share of the scheme's assets).
- **CARE per chapter**: II (ILLUSTRATION · MADE-UP PRICES on the averaging; PAST + SRC_TRI on 2D and 2E; the lump-sum count
  with its condition "waiting cash earning nothing"; FINRA's words on a RECREATION card with its date, and the salary flip side);
  III (`F.ILLUS` on every frame; AMFI's method; 8% / 12% only as faint marks, never a hero number for 12%'s ₹99.9 lakh; AMFI's
  disclaimer RECREATION card); IV (PAST + SRC_TRI on every window frame; CONV is already on 1A's slate; the 4.6% vs CPI ≈ 5.9%
  COMPUTED with SRC_CPI; no cause for the crashes; P01 with its credit line if used); V (BER slabs labelled MAXIMUMS, extras on
  top; SRC_REGS; the direct-vs-regular table dated with SRC_DVR, "about one point", no judgement; the one-point gap ILLUS and the
  real path PAST; the tax slate with SRC_TAX and "before surcharge and cess"; "A UNION BUDGET CAN CHANGE THE TAX"); VI (no cause
  for FY 2020-21; AMFI's footnote as a RECREATION card; STOP ≠ SALE; the two gap studies side by side, US, dated, DISPUTED;
  habits and questions as gerunds / questions, never orders; `F.EDUCATION` in the world for the end screen).
- **Sizes** that read (world px at the hold zoom 0.9105; 1 world px ≈ 0.455 px at 1080p): headings (Kadwa head) 100-110; hero
  figures (fig) 110-190; labels (Kadwa head) 74-84; notes (Yantramanav condb) **72** (70.4 is the 20 px floor; checks43 flags
  under); cards (Vesper) 76, footers 72; Dekko (hand) ≥ 80. At a wider zoom scale up (1A's frame 0 is 0.895: 72 still reads).
  `Slate` shrinks a line to fit its width (watch the SMALL flag: widen the slate or split the line).
- **Photos**: P01 `assets/photos/P01_dalal_street_mumbai.jpg` (Niyantha, CC BY 2.0; crop 0.24,0.04,1.0,0.96; PLAN 4A). Place with
  `engine.Print("P01", x, y, w, rot, t_in, pin=False, sfx=False)` on a slate or the floor, with a credit line beside it (72: "PHOTO:
  NIYANTHA · CC BY 2.0 · DALAL STREET, MUMBAI"); mark "used" in photos.json and update credits.md. Never captioned as the source of
  the Nifty 50; no logo as the hero.
- **Sound** (stage 4): items cue their own sounds (`SackRow` "thud" / "tick", `GrainBin` and `GrainHeap` "pour" (with a dur),
  `ChalkLine` "snap", `Slate` / `PayoffSlate` / `NumeralLit` / `Rule(sfx=True)` / `Bracket` "chalk", `Stencil` "spray", `ClockDial`
  "tick", `TrustPlan` "thud" / "lock" / "paper", `Copies` "tick", `Flash` "stamp", `RecCard` "pencil", `Slip` / `Ping` "pop"):
  synthesise them for THE GODOWN AT DUSK (grain pouring, a sack dropped on dunnage, chalk on slate, a mason's line snapped, a
  stencil spray, a padlock, the lantern's hiss, a far temple bell or dusk birds once, the weighing scale's iron clank at each
  turn); no cash register, no siren, no crowd chatter, no stock-ticker beeps.
- **The end screen**: `meta.json` `end_screen` {start = L(94) - 0.4 = **457.590**, end = **473.590** (the film's last 16 s)}; the
  placeholder finale parks the whole godown 6-54 % across from L(94) - 0.45 (the right 40 % is the dark beyond). Keep any
  frame-fixed overlay (`ctx.disclaimer`, off from `ctx.t_final`) and every closing text left of about 54 % then; key figures at 20
  px caps or more (the two bins' values, the histogram's labels).

## What stage 3 must know (from stage 2)

- **Protected base**: facts.py md5 after stage 2 = **f956ce2e3c23d9861b8bfa6b5c6c2164**. Copy `insert_block43_s2.py` as
  `insert_block43_s3.py` with `STAGE1_MD5` -> that md5 and markers `# >>> STAGE-3 BLOCK BEGIN` / `# <<< STAGE-3 BLOCK END` (the
  stage-2 block then counts as part of the protected base; the script must strip only ITS OWN block). Names already bound by stage 2
  (scan before adding): `_q2`, `_units_s`, `_lump_list`, `ILLUS_A`, `ILLUS_B`, `BIN2_TOP`, `LUMP_LIST`, `LUMP_LIST6`, `S3_PPL`, and
  every `S2A_*` .. `S2F_*`, `S3A_*` .. `S3F_*` (no `S4*` / `S5*` yet). `PAYOFF_OVERRIDE` is still empty (U2 / U3 use stage 1's drafts).
- `heroes43_s2.py` is the pattern for `heroes43_s3.py` (lines 54-77); run make_beats after it (0 warnings now).
- **Items for IV-V** (items.py, all opt-in; chapter I unchanged): `GrainHeap(spot=)` and `TallyGrid` (IV's 211-window histogram or the
  five-year windows could reuse the chalk-mark calendar; `TallyGrid(cells=[((row, col), flag)], sweep=(t0, t1))`), `GrainBin(below=
  True)` (a value below the money put in: IV's "₹1 lakh -> about ₹62,000 after ten instalments" (4C) and the five-year lost window
  (4F) can show the hatched loss band; the red `ChalkLine` at the money put in), `Turned` (bins lying along the aisle),
  `Slate(qmark=True)` (pale lines show "?" digits until lit: a laid-out slate with no figure readable early), `Plate` (a dark scrap
  under a note that lies on the stack bay's sacks), `TickMark` (answer A in IV, C in V: a NEW small slate with a vermilion tick, as
  2C did), `SizedSacks`, `PriceColumn`.
- **Layout lessons**: keep type inside x ± 1,830 (Kadwa is WIDE: measure every long label with `tw43.py`; a 72-px condb line of 60
  characters is ~2,100 px); two-line source stamps are fine (split F constants at " · " and assert the join); a station whose right
  half is empty for a whole line needs ghost labels or chalked spots; anything above the aisle's kerb (y - 1,150 of its row) lies on
  the stack bay's sacks and needs a slate or `Plate`; a push-in is fine when every text in the close frame is either wholly inside
  its readable box or wholly outside the frame (texts that would straddle the edge appear after the pull-back). checks43 only looks
  at holds: moving columns / swaps still need a look in a strip.
- **Timing lessons**: a figure that lands during a whip is missed: arrive early (3F arrives at L + 0.05 so the strike lands on
  "nobody"). The turn's U slates: U2 / U3 are fully chalked as the camera lands (scene.py already starts them at E - 0.20).
- **Scratch copies**: `scene.py` resolves `__file__`, so a scratch copy with a SYMLINKED scene.py loads the real film; copy
  scene.py (and put a `_kit` symlink beside the copy's folder: scene.py imports `parents[0]/_kit`).
- **Chapter IV starts at L(54) = 250.24** on 4A (x 27,000, y 9,000, travelling LEFT); III's last key is E(53) - 0.15 = 247.29 on 3F
  (x 27,000, y 6,000); scene.py's turn (U3 -> J4) is unchanged.

## What stage 4 must know (from stage 3)

- **Protected base**: facts.py md5 after stage 3 = **796fa0fe558768346d32253505a72fe7** (the STAGE-3 BLOCK counts as part of it). Copy
  `insert_block43_s3.py` as `insert_block43_s4.py` with `BASE_MD5` -> that md5 and markers `# >>> STAGE-4 BLOCK BEGIN` / `# <<< STAGE-4
  BLOCK END` (it strips only its own block). Names already bound by stage 3 (scan before adding): `PAST_A`, `PAST_B`, `MINUS`, `_split2`,
  `_lvl`, `_pct_s`, `_band`, `_low10`, `_low20`, `_ramp_new`, `_ramp_old`, every `S4A_*` .. `S4F_*`, `S5A_*` .. `S5F_*` (incl. `S4D_W119`,
  `S5C_LEAK`, `S5E_TAX_HEAD`). No `S6*` yet. `PAYOFF_OVERRIDE` is still empty.
- `heroes43_s3.py` is the pattern for `heroes43_s4.py` (lines 78-96); run make_beats after it (0 warnings now).
- **Items for VI and the finale** (all at the END of items.py, opt-in): `GrainTokens` (the finale's 211-window histogram behind 1A's
  bins: reuse `F.S4A_TOKENS`, lit / ring as needed), `StripBars` (a row of values from a zero line: VI's yearly SIP money or the
  new vs discontinued pairs), `ChalkPath` (any dated path from embedded values), `MonthBins` (value vs put in per month), `FlatBar`
  (a rate bar), `Leak`, `Dot`, `CapSteps` / `CutSteps`, `PairBars` (VI's new vs discontinued-or-completed pairs, Apr-Nov 2026).
- **Callbacks left for stage 4**: 1B's three slates are answered (B in 2C, A in 4D, C in 5C, each on a NEW slate with a vermilion
  tick); stage 4 may tick 1B's three in the whole-world view. 4A's grain histogram (x 27,000, y 9,000) is in the world for the
  finale's pull-back. 5F ends on a sack marked "?" (the saver): VI can pick it up (sacks stop arriving, the stack stays).
- **Turn into VI**: 5F's last key is E(77) - 0.15 = 381.10 on 5F (x 27,000, y 12,000); scene.py's turn (U5 -> J6) is unchanged; J6's
  numeral lights at L(78) - 0.30; chapter VI starts at L(78) = 384.05 on 6A (x 27,000, y 15,000, travelling LEFT).
- **Layout / timing lessons from IV-V**: a chart's frames or bins drawn at full height make every label over them sit on dark stripes
  (grow them with the data); a camera shift that hides part of a station works when the hidden side holds only pictures and its type
  appears after the move (4C), and a push-in works when the type it would cut fades first (5C); a label a voice line says word for word
  can stand on a neighbouring line's station (5D's budget sentence); `Slate(qmark=True)` turns every digit into "?" (dates too) until
  lit; Kadwa (head / fig) has → but Yantramanav (condb) does not; make_beats flags a typed "23.2% A YEAR" when the caption says "23.2%
  a year" (prefix XIRR, as 1A does).
- **Drafts**: `out/draft_ch04.mp4` (246.5-317.0 s), `out/draft_ch05.mp4` (314.5-385.0 s); earlier drafts of I-III are kept.

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the chapter
is a placeholder (the camera visits its six stations over a TO BUILD line), so the film always builds. Copy the shape of
`chapters/ch01.py` (one block per station, A ... F, each ending with its camera keys (`hold()`)). `ctx.Land(...)` RETURNS a Num;
wrap it in `add(...)` (ch01's local `land()` does both, with `q_from=` for the "?").

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) - 0.3, E(last) + 0.4]`. Items may appear up to 0.8 s before
   `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there.** First key at `L(first) + 0.35 ..
   0.55`, last key at `E(last) - 0.15`. Chapter 6 ends on its last station at `E(93) - 0.15`; the finale owns everything after.
2. **Own stations only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1830`, `y - 800 .. y + 759`.
   Do not draw on the J boards / U slates. End the chapter with a vermilion `Arrow` out of station F in `ctx.along(n)` and a
   `Veil(ctx.board, ..., strength=0.30)`.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived arithmetic is
   fine when facts.py asserts it: add the assert in a NEW block at the END of facts.py, above the "later stages" line, with
   insert_block43_sN.py; scan for names already bound first). **A fact lands at once**; never a rolling number.
4. **Honesty labels and CARE rules** above. Recreations go in `photos.json` `recreations` (R2 ...).
5. **Show a phrase one way** (`rule443.py PROJECT first last`; `make_beats.py`).
6. **One accent: VERMILION** (`ACC` marks, lit numerals, key figures; `ACC_DK` type on cream paper). `FINK` chalk type, `FMUTE`
   notes, `GHOST` unlit; `GRAIN` gold only for growth / XIRR notes; `JUTE` / wheat for money in / gain.
7. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New reusable
   items go at the END of `items.py` (add a line to its docstring).

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`) |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once (font fig by default; returns the Num: add it) |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.ulabel(ch)` its U slate, `ctx.jlabel(ch)` its J board, `ctx.along(ch)` the direction, `ctx.row_y(ch)`, `ctx.wood_y(ch)` (the middle of the stack bay) |
| `ctx.frame(t, x, y, w=3660, h=1580, zoom=None, rot=0, strength=0.22, radius=None, light=None)` | camera + light key framing a block (its centre 42 % down); returns the zoom; ch01 uses zoom 0.9105 |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down |
| `ctx.head(text, x, y, t, size=118)`, `ctx.note(text, x, y, t, size=80)` | a heading chalked on the floor (`Inlay`); a small note (condb) |
| `ctx.loops`, `ctx.hook` | 1B's three `Slate`s (A, B, C); 1A's bins and geometry (binL, binR, x, y, XL, XR, base, ppu) |
| `ctx.F`, `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.FINK`, `ctx.FMUTE`, `ctx.ACC`, `ctx.ACC_DK`, `ctx.ACC_LT`, `ctx.ON_ACC`, `ctx.GHOST`, `ctx.CARD`, `ctx.GRAIN`, `ctx.JUTE` | facts and colours (more in items.py) |
| `ctx.board`, `ctx.band`, `ctx.disclaimer`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.GodownBoard`; `Veil(ctx.board, x0, y0, x1, y1, t, strength=)`), the caption mask, the frame-fixed honesty line, the payoffs (`PayoffSlate`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(93) + 0.1`) |

Items (items.py docstring): `GodownBoard`, `DuskLight`, `basalt_tex`, `jute_tex`, `grain_tex`, `wood_tex`, `slate_tex`, `draw_sack`,
`SackRow` (`xy(i)`, `slots=True`), `GrainBin` (`top_y(v)`; put / total keys; `bands`), `ChalkLine`, `Slate` (lines lit on times,
marks, auto-fit, `row_y()`), `Copies`, `GrainHeap` (`radius(t)`), `PriceChalk`, `ClockDial`, `TrustPlan` (`spots()`), `JuteBar`
(`top()`), `Stencil`, `PayoffSlate`, `NumeralLit`; from L042: `Slip` (a manila sack tag), `Inlay`, `LitTxt`, `RecCard` (`need_h`,
`.quote`), `Rule`, `Arrow`, `Bracket` (`vertical=True`), `Ring`, `Ping`, `wrap_words`, `BoardBand`, `Veil`, `Flash`, `type_fade`,
`Disclaimer`; stage 2: `GrainBin(below=True)`, `GrainHeap(spot=)`, `Slate(qmark=True)`, `Turned`, `PriceColumn`, `TallyGrid`,
`TickMark`, `SizedSacks`, `Plate`.

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L043_sip_explained/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L043_sip_explained/probe_ch.py 2 --extra 120.5,130    # add in-between moments
python3 films/L043_sip_explained/probe_ch.py 0 --times 103,104.5 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L043_sip_explained/probe_ch.py 7                      # the finale (lines 94-96 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L043_sip_explained --t0 T0 --t1 T1 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
python3 /tmp/claude-0/s/304593061043/scratchpad/L043/tools/checks43.py films/L043_sip_explained T0 T1 0.25   # layout checks
python3 /tmp/claude-0/s/304593061043/scratchpad/L043/tools/rule443.py films/L043_sip_explained FIRST LAST   # rule 5
python3 /tmp/claude-0/s/304593061043/scratchpad/L043/tools/strips.py films/L043_sip_explained OUT.jpg t0:t1:6 ...
python3 /tmp/claude-0/s/304593061043/scratchpad/L043/tools/frames.py out/draft_ch02.mp4 OUT.jpg t1,t2,... 5 "labels|..."
python3 /tmp/claude-0/s/304593061043/scratchpad/L043/tools/landcheck35.py films/L043_sip_explained OUT.jpg t:x0,y0,x1,y1 ...
python3 /tmp/claude-0/s/304593061043/scratchpad/L043/tools/still43.py films/L043_sip_explained OUT.jpg t [x0,y0,x1,y1]
```
A probe sheet takes about 20-60 s; checks43 over a 110 s chapter about a minute (no rendering). render.py leaves `out/chunks/`:
delete it; keep 8 GB free (the disk had about 15 GB free on 1 Jan 2027). `L043_PROJECT=<dir>` makes probe_ch.py probe a scratch
copy (`make_est43.py` builds one with symlinks and an estimated timing).

## Helper scripts

Scratch: `/tmp/claude-0/s/304593061043/scratchpad/L043/tools/`; durable copy with a README: `tools/long_film/L043/` (copy it back to
the scratchpad if the scratchpad is gone: `*.py` / `*.sh` -> `scratchpad/L043/tools`, `facts/` -> `scratchpad/L043/facts`,
`names.txt` / `script_voiced.json` / `script_frozen.json` / `voice_hash.txt` -> `scratchpad/L043/`). Stage 1 wrote: `make_script43.py`
(text / spoken / gap: do NOT re-run), `heroes43.py` (hero / typed / fact_notes; asserts the voice fields against
`script_voiced.json`), `assemble_facts43.py` (built facts.py: do NOT re-run once a later block exists), `make_meta43.py` (meta.json +
the description measured as upload.py builds it), `set_tail43.py`, `chtable43.py`, `make_est43.py`, `name_test43.py` (+ `names.txt`),
`chatterbox43.py`, `splice43.py` + `splice_chain43.sh` (re-voice ONE line; ALWAYS pass `REQUIRE=<word>`; re-split between two splices
in one take), `medium_check43.py`, `freeze43.sh` (voice_hash.txt + the frozen script copies), `checks43.py` + `checks_lib.py` (L043 cap
heights), `rule443.py` (RecCard quotes reported as accepted), `words43.py`, `tw43.py`, `still43.py`, `sheet43.py`, `strips.py`,
`frames.py`, `times43.py`; generic copies: `line_retest35.py`, `merge_vc.py`, `landcheck35.py`, `endcheck35.py`;
`insert_block43_s2.py` (a TEMPLATE for stage 2: set `STAGE1_MD5` to facts.py's stage-1 md5 above, write `facts/stage2_block.py`).
Stage 2 added: `insert_block43_s2.py` (STAGE1_MD5 = f13bb4c7..., inserts `facts/stage2_block.py`), `heroes43_s2.py` (hero / typed of
lines 25-53; asserts the voice fields), `hdsheet43.py` (1080p frames downsized on one sheet: `python3 hdsheet43.py PROJECT OUT.jpg
t1,t2,... [cols]`), `facts/stage2_block.py`.
Stage 3 added: `insert_block43_s3.py` (BASE_MD5 = f956ce2e..., inserts `facts/stage3_block.py`), `heroes43_s3.py` (hero / typed of
lines 54-77; asserts the voice fields), `pixcmp43.py` (chapters I-III pixel check: `python3 pixcmp43.py REF_PROJECT NEW_PROJECT
t1,t2,...`; REF = a scratch copy with the previous items.py and ch01-03, symlinked audio / fonts / assets / script.json, a `_kit` symlink
beside it), `facts/stage3_block.py`.
Later stages: copy it as `insert_block43_sN.py` with the previous stage's facts.py md5 as the protected base, and `heroes43.py` as
`heroes43_sN.py`.
Stage 4 added (scratchpad and `tools/long_film/L043/`, README updated): `insert_block43_s4.py` (BASE_MD5 = 796fa0fe..., inserts
`facts/stage4_block.py`; an optional argument names another facts.py), `heroes43_s4.py` (hero / typed of lines 78-96; asserts the voice
fields; an optional argument names the film folder), `camcmp43.py` (camera identical before a cut), `word_mask35.py` (per-word masking
of the mix stems), `mix_check35.py` (Whisper medium.en on the final mix), `clear43.py` (clearance between separate groups: text vs text, text vs bars, text vs long chart lines; `python3 clear43.py PROJECT T0 T1 [step] [px]`), `rechunk43.py` (re-render named chunks and splice them into out/final.mp4), `desc_measure43.py` (the description as upload.py builds it,
run from pipeline/), `make_meta43.py` (updated: merged chapter, dated description), `facts/stage4_block.py`. In the film folder:
`render_final.py`, `make_score.py`, `make_sfx.py`, `mix_final.py`, `burn_captions_end.py`.

## Known quirks and traps

- Fonts: `fig` / `head` Kadwa Bold (caps 0.705; wide: measure with `tw43.py`; ₹ × · – → ÷ ≈ ½), `cond` / `condm` / `condb` /
  `label` / `labelm` Yantramanav Regular / Medium / Bold (caps 0.625: **72 is the 20 px floor** at the hold zoom; ₹ × · – ÷ ≈ ½; NO
  →: draw `items.Arrow`), `serif` / `serifb` Vesper Libre (caps 0.676; NO →), `hand` Dekko (caps 0.556; ≥ 80).
- The look is dark (chalk-white type on basalt, vermilion marks): `Txt` shadows are off (kit style "charcoal", overridden in
  scene.py); `Veil` redraws the floor (not a dark shade). `DuskLight` cools the view by 0.22 and adds warm flickering lamp pools
  (screen blend) over every station, J board and U slate.
- `Slate(x, y, w, h, t_in, lines=[(text, size, font, rgb, lit_t)])`: lines are PALE from t_in and lit at lit_t (no blank slate);
  each line shrinks to fit `w - 2 x pad` (can fall under 72: checks43 flags SMALL); `marks=[(i, t)]` underline in vermilion.
- `GrainBin(x, base_y, w, ppu, top_units, t_in, put=[(t, v)], total=[(t, v)], bands=...)`: total >= put always; a falling stream
  shows while put or total rises; `top_y(v)` for labels. A value BELOW the money put in (II's ₹34,000 for ₹50,000) needs total <
  put: draw it as a second bin or extend the item (it clamps total to put).
- `SackRow(x0, y0, pitch, cols, rows, t_in, times=[...], slots=True)`: empty chalked slots (with ghost labels) until each sack lands.
- `Stencil` draws vermilion type with one bridge bar across it (a stencil's tie); `PayoffSlate` types its three lines on at 0.35 s
  steps from t_in.
- `checks43` counts a `Txt` as visible from its `t_in`; items with `texts_for_check` from `t_in + 0.6`. It reads texts from
  `texts_for_check` (Slate, SackRow labels, PriceChalk, Stencil, PayoffSlate, Slip, RecCard).
- `GodownBoard` caches a far view below zoom 0.09. The cross-aisles (with the weighing scale) are drawn by the board (`_bay`).
- A render worker re-loads scene.py, the chapters, items.py and facts.py for every chunk: never leave a half-written file in the
  film folder while a render runs; never change the timing while a render runs (stage 1 stopped a draft for the re-voiced lines).
- make_beats' chronology lint reads ANY 4-digit 1000-2099 number in `text` as a year ("2021-22" is read as 2021). Its rule-5 check
  is a SUBSTRING test of typed phrases (3+ words, split at "+ · , ;") against the caption text, digits included ("9.99 CRORE
  ACCOUNTS" collided with "9.99 crore accounts"; rule443 drops digits and would not see it).
- `nohup setsid CMD &` prints "Done" at once (setsid forks): check with `pgrep -fa`.
- Chatterbox voiced 96 lines in about 35 min (08:29-09:04 UTC) with 4 threads while probes ran; Whisper medium on all 96 line clips
  about 20 min.
- `tools/film_build.sh ... voice` without `KEEP_TAKES=1` would re-voice everything (the voice would change): never run it.

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the voice (built,
      checked with small.en and medium.en, re-voiced lines spliced, FROZEN), meta.json, photos.json (P01 planned; R1) + credits.md
      (draft), LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py), chapter I built, probed, checked (checks43, rule443,
      make_beats), stripped, 720p draft with its frames sheet; helper scripts in `tools/long_film/L043/`.
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and
      `fonts/` with the film (the owner's job: this stage does not commit or push).
- [ ] `pipeline/briefs/looks_used.txt`: add THE GODOWN AT DUSK (L043) (pipeline is read-only for film stages: the owner's job).
- [x] Stage 2: chapters II-III (`ch02.py`, `ch03.py`; lines 25-53); answer B (2C); STAGE-2 BLOCK; items; heroes 25-53; R2, R3;
      probe sheets, strips, 720p drafts with frame sheets; checks43 0-252 s 0 findings; rule443 1-53 clean (quotes accepted).
- [x] Stage 3: chapters IV-V (`ch04.py`, `ch05.py`; lines 54-77); answers A (4D) and C (5C); STAGE-3 BLOCK; items; heroes 54-77;
      contact sheets, strips, 720p drafts with frame sheets; checks43 247-384 s 0 findings; rule443 1-77 clean (quotes accepted);
      P01 NOT placed (no room at 4A; stage 4 may place it or drop its credit entry).
- [x] Stage 4 (note from stage 2): every YouTube chapter at least 11 s: "What an SIP is" merged with the NAV chapter ("What an SIP is:
      units, NAV, 3 pm cut-off") in `make_meta43.py`, re-run; 17 chapters, the shortest 11 s, the first at 0:00.
- [x] Stage 4: chapter VI (`ch06.py`; lines 78-93), the finale (`finale.py`; lines 94-96), continuity, sound and score, the full
      render and captions, the thumbnail (`thumb_t` 21.0), the pipeline files (`tools/film_spec.py`), credits.md final.
- [ ] The owner: re-check AMFI's page before upload (AMFI's December 2026 / January 2027 data land about 8-12 Jan and 9-11 Feb 2027:
      the voice and screen are dated "November 2026 · released 10 Dec 2026", so nothing is wrong, only older) and the Union Budget
      2027-28's capital-gains lines (about 1 Feb 2027: if the rates change, add a dated note to the description; the tax passage is
      lines 74-76, dated "rates since 23 Jul 2024, the law as it stood in Dec 2026").
- [ ] The owner: commit the film (code, `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`,
      `audio/voice_check*.json`, `fonts/`), `tools/long_film/L043/`, and add THE GODOWN AT DUSK (L043) to
      `pipeline/briefs/looks_used.txt` (pipeline is read-only for film stages). `pipeline/specs/L043_sip_explained.json` and
      `output/L043_sip_explained*` were written by `tools/film_spec.py`.
