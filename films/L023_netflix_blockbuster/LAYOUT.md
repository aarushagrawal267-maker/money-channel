# L023_netflix_blockbuster: the master board plan

"Netflix vs Blockbuster: Why Blockbuster Really Failed". 16:9 long film, 1920x1080, 110 lines, 6 takes = 6 build
chapters (REELS) + a finale (lines 109-110, inside take 6). Remake of `L010_netflix_blockbuster`; every number lives in
`facts.py` (the old spec's constants and asserts, copied verbatim, plus film-only checks). Coordinates below are the
ones `scene.py` computes (`ctx.*`); do not re-derive them. Line times: `beats.md` / `ctx.L(i)`; the chapter table with
times is in `STATE.md`.

## One look, one world, one accent

- **Look: THE CUTTING ROOM** (custom: `scene.LOOK`, the engine's `charcoal` finish softened: grain 0.024, glow 0.14,
  vignette 0.42; the board itself is `items.CuttingRoom`). Photos graded **`bw`**. Why: the long films before this
  were night (L018), charcoal concrete (L019), a blueprint running track (L020), a paper ledger (L021) and a snowfield
  (L022); none of the Short looks (teal counter, cinder track, marble counter, pantry wall, 80s desk, cedar beehive,
  cutting mat, indigo tiles, slate + gold, ledgers, certificate, darkroom, plum metal, LED wall, kraft, walnut,
  concrete pipes, gym floor, dashboard) is film on a light table.
- **The world: ONE 35mm film strip lying on an editor's light table, seen from straight above.** The strip is laid in
  a switchback: six runs (bands), one per chapter = one REEL, joined by LOOPS of film at alternate ends. Each run has
  six FRAMES (windows 3800 x 1760, `items.WIN_W/WIN_H`) between black edges with perforations that glow with the
  table's light. A station = one frame of film, so a whip between stations is the film advancing a frame. The frames
  are a dark black-and-white print: projector-white type (`INK`), warm grey notes (`MUTE`), bw photos.
- **The metaphor**: the story is footage on the editor's table. The 2000 meeting has TWO TAKES (per the founders' books
  / per Antioco): clapper slates labelled TAKE 1 and TAKE 2 (ch1 D introduces them, ch3 D-F tells both, ch4 D calls
  TAKE 2 back for his merger-talks claim). Never present one take as fact.
- **Accent: CERISE** `ACCENT = (236, 58, 118)` (fills `ACCENT_FILL`, type on white paper `ACCENT_DEEP`) = the editor's
  grease pencil: the key figure of a line, rings, strikes, arrows, stamps, and the LATE FEE (the fee customers hated).
  No other colour: no brand blue / yellow / red anywhere (the bw grade also greys the photos' logos and signs). A loss
  is cerise too (e.g. LOST $57.4M), a plain figure is INK.
- **Second motif, the film's unit: ONE TOKEN = $100M** (`items.Tokens`): Blockbuster's tokens are rental CASES
  (portrait, with a spine and a label), Netflix's are DISCS (with a hole). Shapes, not colours, tell the companies
  apart. A fractional token is drawn cut (a disc as a pie sector: $50M = half a disc; Netflix's 2000 revenue = 0.36 of
  a disc; a case as a stub). Counts are in `facts.py`: NF25_TOK 452, BB04_TOK 60.5, BB00_TOK 49.6, NF00_TOK 0.36,
  OFFER_TOK 0.5, LATE00_TOK 7.9, LATE99_TOK 1.8, FEES05_TOK 4-4.5, DISH_TOK 3.2, Q3_TOK 129. Use the same cell (40,
  gap 7) when two piles are compared. `Tokens(counts=[(t, n, dur), ...])` can fill AND rewind a pile (ch1 C).
- **Signs at the zones**: where a reel starts, a CLAPPER SLATE (`items.Slate`: REEL n / title / years; its sticks clap
  shut at `L(first) - 0.30` with a click, during the turn's hold); where a reel ends, the editor's TAPE NOTE
  (`items.TapeNote`, white tape on the black leader, grease-pencil rows: END OF REEL n · EDITOR'S NOTE / the payoff
  line / the payoff in cerise; `facts.PAYOFF`), stuck on at `E(last) + 0.1`.
- **Type**: `cond` = Bebas Neue (CAPS ONLY; no "→" / "✓": use `Arrow`; "÷ × ≈ − – · … ◀" - draw ◀◀ with `Rewind`),
  `serif` = Liberation Serif (name cards, quote slips, excerpts keep lowercase). Paper slips (`NameCard`, `QuoteSlip`,
  `Excerpt`) are white with dark ink (`PAPER_INK`); type on the dark frames is `INK`; type on the light table (wide
  shots) is `TABLE_INK`.
- **No map.** Dallas, Bend, Perth are labels, not places to travel between.
- **No real logos or brand artwork drawn**: the cases, discs, envelopes, screens and slates are generic drawings; real
  photos (bw) are the only place a brand name appears. Description says so.

## Geometry (world px; a frame at zoom z shows 3840/z x 2160/z)

- **Station** = one frame of film: content box **3600 x 1600** (`ctx.SW`, `ctx.SH`) inside a window 3800 x 1760.
  `ctx.frame(t, x, y)` frames it at zoom 0.899 with the box between 6 % and 72 % of the height (frame from `y - 937` to
  `y + 1466`; the 74 % caption line at `y + 841`): keep type between `y - 780` and `y + 780` (headers at `y - 620`, notes
  at `y + 740 .. 760`), content inside `x ± 1780`. In a hold the window's top rim is at about 3 % of the frame, its
  bottom at 76 %, the perforations at 79-87 % (under the burned captions' dark band) and the light table below.
- **Reel (band)** = one chapter: **6 frames in a row**, pitch **4600** (`ctx.PX`) at x = 0, 4600, 9200, 13800, 18400,
  23000 (`ctx.col_x(c)`); band pitch **3000** (`ctx.BP`): chapter n's frames are at **y = (n - 1) * 3000**
  (`ctx.band_y(n)`). The film is 2520 wide (`items.STRIP_W`): the table shows in a 480 px gap between runs.
  **Reading direction alternates** (`ctx.DIR`): reels 1, 3, 5 are visited RIGHT -> LEFT, reels 2, 4, 6 LEFT -> RIGHT.
  `ctx.st(ch, k)` = station k in VISITING order (k = 0 is where the reel starts: x = 23000 for 1, 3, 5; x = 0 for 2, 4,
  6). Content inside a frame still reads left -> right.
- **Leaders and loops**: left of x = -2300 (`ctx.XL`) and right of x = 25300 (`ctx.XR`) the film is plain black leader.
  Zone signs (3400 x 1300) at x = -4600 (`ctx.XZL`) and 27600 (`ctx.XZR`). The film loops round x = -6700 (`ctx.XHL`;
  after reels 1, 3, 5) and x = 29700 (`ctx.XHR`; after 2, 4) with a centre-line radius 1500 (`ctx.LOOP_R`); a loop's
  outer edge reaches x = -9460 / 32460. The film's HEAD is at the top right (x = 30500, reel 1) and its TAIL at the
  bottom right (x = 30500, reel 6). The table's title WHY BLOCKBUSTER REALLY FAILED (1150, `TABLE_INK`) + ONE FILM, SIX
  REELS · ONE CASE OR DISC = $100M · DRAWN FOR THIS VIDEO (300) sits above reel 1 at the top left (`ctx.head_items`).
- `ctx.BOARD` = (-10460, -4760, 32860, 16660): everything drawn. `ctx.P_END` = (32710, 15000): the end screen's fixed
  point, right of every drawn thing.

| Ch | Visited | Slate where it starts (kicker, title, years) | Lines | Band y | Tape note where it ends (facts.PAYOFF) |
|---|---|---|---|---|---|
| 1 | R -> L | REEL 1 · THE $50M NO · 2000 · AND HOW IT STARTED (right) | 1-16 | 0 | THE $50M NO · THE MISTAKE CAME LATER (left) |
| 2 | L -> R | REEL 2 · THE LATE FEE · 1998–1999 (left) | 17-29 | 3000 | LATE FEES · 16.1% OF REVENUE (right) |
| 3 | R -> L | REEL 3 · THE MEETING · DALLAS · 2000 (right) | 30-47 | 6000 | TWO VERSIONS · ONE ANSWER: NO (left) |
| 4 | L -> R | REEL 4 · THE FIGHT BACK · 2004–2007 (left) | 48-65 | 9000 | THE FIGHT BACK · $400M–$450M GIVEN UP (right) |
| 5 | R -> L | REEL 5 · THE BLINK · 2007–2019 (right) | 66-86 | 12000 | THE MISTAKE · IT BLINKED (left; stage 4: was THE REAL MISTAKE · IT PULLED BACK = lines 85-86 word for word) |
| 6 | L -> R | REEL 6 · THE LESSONS · TODAY (left) | 87-108 | 15000 | THE $50M ASKING PRICE · ≈ EVERY 9.7 HOURS (right; the accent row pencils on on line 109's "ten hours") |
| Finale | | the whole film on the table | 109-110 | | |

```
 y -4760  WHY BLOCKBUSTER REALLY FAILED                                                      (the film's HEAD) ->
 reel 1  (loop  [tape 1]  [F] <- [E] <- [D] <- [C] <- [B] <- [A]  [SLATE 1] ======= HEAD   y 0
          \__   [SLATE 2] [A] -> [B] -> [C] -> [D] -> [E] -> [F]  [tape 2]  __                   y 3000
 reel 3        [tape 3]  [F] <- ...                          <- [A]  [SLATE 3]   loop)          y 6000
 ...                                                                                            ...
 reel 6        [SLATE 6] [A] -> ...                         -> [F]  [tape 6] ======= TAIL       y 15000   . P_END
    x: -10460  -6700(XHL) -4600(XZL) -2300 0 ... 23000  25300  27600(XZR) 29700(XHR) 32460 32710
```

## The camera path and the turns

Inside a reel the camera tracks sideways from frame to frame (pitch 4600, a whip of about 0.9 s: the film advancing).
Between chapters `scene.py` owns the camera (the TURN, in the 2.0 s pause after every chapter's last line):
`E(last) + 0.1` the tape note is stuck on (slide + pencil); `E + 0.5 .. E + 0.80` the camera holds it at zoom 0.62-0.635
(aim leaning 330-360 px toward the loop, so the loop shows and the last frame stays out of shot); the camera swoops
round the loop (zoom 0.40); `L(next) - 0.45 .. L(next) - 0.02` it holds the next reel's slate (zoom 0.56-0.575) while
its sticks clap shut at `L(next) - 0.30`. The chapter's first key then lands on its station A at `L(first) + 0.45 ..
0.55`. Chapter keys stay inside `[L(first) - 0.3, E(last) + 0.4]`; the last key at `E(last) - 0.15`, the first at
`L(first) + 0.55`, and the slate is held only to `L(next) - 0.10` (stage 2: eased the moves into and out of the turn,
which were the fastest in the film). Every chapter ENDS
with a cerise `Arrow` out of station F toward its tail (LEFT for 1, 3, 5; RIGHT for 2, 4): the turn picks it up.

## What each chapter puts on its reel (hero items; adjust freely, keep the facts)

Station k in VISITING order. `script.json` `hero` / `typed` say what each line shows. Every figure from `ctx.F` with
its date and source on screen; facts land with `ctx.Land` (never a rolling number) or as static text. Two companies on
one chart: tokens (cases vs discs) or INK vs MUTE with labels, the hero figure in cerise.

- **Ch 1 THE $50M NO (built, see `chapters/ch01.py`)**: A 1-2 the hook (frame 0: the question, $50M as half a disc,
  BY THEIR ACCOUNT, the NO stamp); B 3-4 P03 + CHAPTER 11, P01 Bend (ringed); C 5-7 tokens 452 discs vs 60.5 cases,
  7.5×, then the REWIND to 2000 (0.36 disc vs 49.6 cases); D 8-11 the $50M NO, TAKE 1 / TAKE 2 slates, struck: NOT THE
  MISTAKE, a case with a LATE sticker; E 12-14 ◀◀ 1997, P04 Hastings + P09 Randolph (later photos), THE LEGEND (APOLLO 13 case, $40 LATE
  FEE tag), "a convenient fiction" + DISPUTED; F 15-16 the idea card, P05 APRIL 1998, arrow out LEFT.
- **Ch 2 THE LATE FEE (built in stage 2: see STATE.md "What chapter 2 contains"; the plan below was the starting point:
  P05 was not reused, the loop has three legs, F's sticker reads ZERO LATE FEES)** (reel 2, L -> R, lines 17-29). A 17-19: P02 (a store) + a loop HOME -> STORE -> HOME (drawn,
  three night ticks), the return leg late: a cerise LATE sticker (ch1 D's case) + FEE. B 20-22: BLOCKBUSTER REVENUE ·
  JAN–MAR 1999 as cases (≈ $1.11B = 11.1 cases: `F.Q99_REV`), 1.8 turn cerise on "sixteen": 16.1%, $179.4M · 3 MONTHS
  (`F.LATE99_S`; SRC `F.SRC_10Q`). C 23-24: an `Excerpt` of the 2006 10-K with `F.Q_COMPLAINT` underlined / highlighted
  in cerise on "most prevalent" (a recreation: add to photos.json). D 25-26: SEPT 1999 · THE SUBSCRIPTION (a card),
  $19.95 / MONTH, three discs out at a time (`F.PRICE_S`, `F.TITLES_OUT`). E 27-28: the S-1 excerpt with
  `F.Q_SUBSCRIPTION` (three cerise ticks, not typed words); the loop KEEP IT -> MAIL IT BACK -> NEXT ONE ARRIVES ->
  PAID MONTHLY (L021's `LoopArrow` is worth copying). F 29: the LATE sticker peels off the case and turns into the
  selling point (NO LATE FEES); arrow out RIGHT. Photos: P02, P05.
- **Ch 3 THE MEETING (built in stage 2: see STATE.md "What chapter 3 contains"; Hastings' line is a card in reported
  speech, not a quote slip)** (reel 3, R -> L, 30-47). A 30-32: BLOCKBUSTER · 2000: 49.6 cases ($4.96B), 7,677 STORES; 16% of
  the pile turns cerise (7.9 cases ≈ $794M, ESTIMATE: `F.ESTIMATE`, `F.SRC_WP`). B 33-34: NETFLIX · 2000: 0.36 of a disc
  ($35.9M), 0 STORES; LOST $57.4M (a dashed disc outline of 0.57). C 35-37: a slate SCENE: DALLAS · 2000; a quote slip
  of Hastings' words "Blockbuster is a thousand times our size" (NO RULES RULES, 2020; recreation) and, on one scale, the
  two 2000 piles: 138× (`F.X_SIZE`). D 38-42: TAKE 1 slate claps (PER THE FOUNDERS' BOOKS, `F.SRC_BOOKS`); the deal
  drawn: BLOCKBUSTER BUYS NETFLIX, NETFLIX: ONLINE, BLOCKBUSTER: STORES, $50M (half a disc); a `NameCard` John Antioco ·
  BLOCKBUSTER CEO (no photo of him exists here); NO stamp on line 42. E 43-45: TAKE 2 slate claps (PER JOHN ANTIOCO,
  `F.SRC_ANTIOCO`); PARTNERSHIP PITCH and a quote slip "off-the-cuff offer" (`F.Q_OFF_CUFF`); LATER. F 46-47: LOST
  $57.4M beside $50M (fair to Blockbuster); both slates side by side, one PASSED stamp across both; arrow out LEFT.
- **Ch 4 THE FIGHT BACK** (reel 4, L -> R, 48-65). A 48-50: 2004 · THE PEAK: 9,094 STORES (US + 24 OTHER COUNTRIES),
  84,300 EMPLOYEES, $6.05B = 60.5 cases. B 51-55: a timeline 2004 ... 2007 (`F.DATES_04`): AUG 2004 ONLINE; JAN 1, 2005
  LATE FEES DROPPED (4,500+ US COMPANY STORES); $400M–$450M = 4 to 4.5 cerise cases slide off the pile (ITS OWN ESTIMATE,
  `F.SRC_B04`): GIVEN UP. C 56-57: NOV 2006 · TOTAL ACCESS: a loop RENT ONLINE -> RETURN TO A STORE -> FREE IN-STORE
  RENTAL. D 58-61: 2.2M vs 6.3M online subscribers (end 2006), then ch1 D's TAKE 2 slate again: HIS ACCOUNT · MERGER
  TALKS, EARLY 2007. E 62-63: JAN 2007 · WATCH NOW (a drawn generic screen with a play triangle), ~1,000 vs 70,000+ on
  one scale. F 64-65: the ~1,000 bar ringed; SMALL · WORSE · CHEAP tags; arrow out RIGHT.
- **Ch 5 THE BLINK** (reel 5, R -> L, 66-86). A 66-69: name cards John Antioco / Carl Icahn (board clash: his account,
  HBR 2011), JUL 2, 2007 · NEW CEO JIM KEYES; ch4 C's Total Access loop with two cerise marks: SWAPS LIMITED, PRICES UP
  (DEC 27, 2007). B 70-71: revenue 2005-2009, two lines (`F.BB_REV_0509`, `F.NF_REV_0509`): $5.55B -> $4.06B,
  $682M -> $1.67B. C 72-74: 2009: −$558.2M as 5.6 cerise dashed cases vs +$115.9M as 1.2 discs; an `Excerpt` of the 2009
  10-K: `F.Q_GOING_CONCERN`. D 75-76: STORES, YEAR END columns 2004-2009 (`F.BB_STORES`): 9,094 -> 6,520. E 77-79: P03
  again (or P08); SEPT 23, 2010 · CHAPTER 11 · ~$1B DEBT · ~3,000 US STORES · NETFLIX 15M+; APRIL 2011 · DISH · $320M
  (3.2 cases). F 80-86: 2014 company stores closed, MARCH 2019 PERTH, P01 Bend again (ch1 B's photo: THE LAST ONE);
  then three steps on one strip: SAW IT -> BUILT IT (the Total Access loop) -> PULLED BACK (a cerise arrow turning
  back); ring PULLED BACK on "real mistake"; arrow out LEFT. Rule 3: do not type "the real mistake" (spoken).
- **Ch 6 THE LESSONS (built in stage 4: see STATE.md "What chapter 6 contains"; the stations were re-balanced: A 87-90, B 91-94, C 95-97
  lesson 1, D 98-100 lesson 2, E 101-103 lesson 3, F 104-108; the plan below was the starting point)** (reel 6, L -> R, 87-108). A 87-89: P06 (the 1998-2023 envelope) · SEPT 29, 2023 · 25 YEARS OF
  DISCS BY MAIL. B 90: 325M+ (Q4 2025 letter). C 91-94: JUL–SEPT 2026 waterfall (`F.Q3_PARTS`: $12.9B -> $4.5B), 34.6%,
  then 129 discs vs 60.5 cases: 2.1×. D 95-100: three small slates LESSON 1 / 2 / 3; LESSON 1 PAIN = OPPORTUNITY (ch1
  D's LATE case); LESSON 2: the 16% slice again. E 101-103: LESSON 3: 292K -> 12.3M (42×), ~1,000 titles. F 104-108: a
  generic bill (ILLUSTRATION) whose hassle fees get ringed; ASK: WHICH PROFITS NEED NO RIVAL?; P07 (a TV with a streaming
  app): THE SAME RULES. **Chapter 6 ends at `E(108) + 0.1` with the camera ON its tape note at the right zone, zoom about
  0.38, `ctx.P_END` at about 60 % across** (the last 16 s start near here: see below).
- **Finale (lines 109-110, `chapters/finale.py`; built in stage 4: the end-hold is at zoom 0.30 (at 0.38 the note was cut by the frame's
  left edge); half a disc on the leader, the math on a second tape on the table, the six notes re-set as `ReTape`s)**: $45.2B ÷ 8,760 HOURS ≈ $5.2M AN HOUR · $50M ≈ EVERY 9.7 HOURS (`F.
  PER_HOUR_S`, `F.HOURS_S`; half a disc again), then one zoom about P_END to the whole film on the table (left 3-60 %);
  re-set the six tape notes bigger (L022's `ReSign` / `Grow` idea) so the reel-by-reel story reads top to bottom: THE
  MISTAKE CAME LATER · 16.1% OF REVENUE · ONE ANSWER: NO · $400M–$450M GIVEN UP · IT PULLED BACK · ≈ EVERY 9.7 HOURS.
  Rule 3: do not type "the no is the famous part" / "pulling back was the costly one".

## The composed final pull-back (the end screen needs the right 40 % calm for the last 16 s)

`meta.json` `end_screen` gives the last 16 s. From its start to the end NOTHING may appear in the right 40 % of the
frame. Method (L021/L022): end chapter 6 with the camera on reel 6's tape note at the right zone with `ctx.P_END` (x =
32710, right of every drawn thing: the right loops reach 32460) at 60 % across; then zoom out ABOUT P_END (P_END stays
at 60 % across): everything stays left of it at every zoom. Final zoom about 0.05: the whole board (`ctx.BOARD`, 43300
x 21400) from 3 % to 60 % across. `film.fade_out` = 0.6. `scene._placeholder_finale` already does this (probe it).
What reads from that far (1 world px ≈ 0.025 screen px at 1080p): only type of 1100+ world px. The slates' and tapes'
type (about 300-400) does not: the finale must re-set the tape notes bigger.

## Photos (all in `photos.json`, credited, graded `bw`)

| id | file | shows | licence | planned use |
|---|---|---|---|---|
| P01 | blockbuster_last_store_bend | the last Blockbuster store, Bend, Oregon (photo Aug 2021) | CC BY 2.0, davidwilson1949 | ch1 B (used), ch5 F |
| P02 | blockbuster_store_uk | a Blockbuster Video Express store, Shirley, UK | CC BY 2.0, ell brown | ch2 A (used) |
| P03 | blockbuster_store_closing | a Blockbuster store with a STORE CLOSING banner | CC BY 2.0, yapsnaps | ch1 B (used), ch5 E; old thumbnail photo |
| P04 | reed_hastings_2010 | Reed Hastings (a later photo) | CC BY 2.0, jdlasica | ch1 E (used, labelled LATER PHOTOS) |
| P05 | netflix_dvd_mailer | a Netflix DVD on its mailer sleeve | CC BY 2.0, JoePhoto | ch1 F (used); not in ch2 (drawn mailers instead) |
| P06 | netflix_last_dvd_envelope | envelope art marking Netflix DVDs 1998-2023 | CC BY 2.0, Ron Cogswell | ch6 A |
| P07 | netflix_tv_streaming | a TV showing Netflix, a hand with a remote | CC0, freestocks.org | ch6 F |
| P08 | blockbuster_store_night | one of the few remaining stores, Fairbanks, Alaska, Feb 2018 | CC BY 2.0, willbuckner | ch5 F |
| P09 | marc_randolph_stage | Marc Randolph speaking at Campus Party Mexico (a later photo; cropped to him in photos.json) | CC BY 2.0, campuspartymexico | ch1 E (used) |

Openverse search timed out on 20 Dec; P01-P08 come from `assets/photos/`; P09 was fetched with `tools/fetch_photo.py get` from
an Openverse id an earlier search had found (CC BY 2.0). No photo of John Antioco, Carl Icahn or Jim Keyes exists here: use `NameCard`s. The
board, the slates, tape notes, cases, discs and every drawn document are recreation R0 in `photos.json`; add a line
for each typeset excerpt or quote slip a chapter adds. Photos lie flat in the frame: `Print(key, x, y, w, rot=±1.2,
border=0.0, pin=False)`.
