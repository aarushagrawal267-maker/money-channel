# L022_compounding: the master board plan

"Compound Interest Explained: Same $96K, 2.4x the Money". 16:9 long film, 1920x1080, 80 lines, 6 takes = 6 build
chapters + a finale (lines 79-80). Remake of `L002_compounding`; every number lives in `facts.py` (the old spec's
constants, fv()/path() and asserts, copied). Coordinates below are the ones `scene.py` computes (`ctx.*`); do not
re-derive them. Line times: `beats.md` / `ctx.L(i)`; the chapter table with times is in `STATE.md`.

## One look, one world, one accent

- **Look: SNOW** (a custom look built on the engine's light `studio` finish, cooled: `scene.LOOK`), photos graded
  `natural`. Why: the long films before this were `night` (L018: navy + gold, a route map), `charcoal` (L019: black,
  Costco red, a floor plan), `blueprint` (L020: white lines on blue, green, a running track) and `paper` (L021: an
  accountant's ledger, black and red ink). This one is a bright cold WHITE world with blue shadows, navy ink and ONE
  warm accent. None of the recent Short looks (slate + gold, ledgers, certificates, darkroom, metal, LED wall, kraft,
  walnut desk, concrete, gym floor, dashboard) is a snowfield.
- **The world: THE LONG HILL.** A snowfield seen from straight above (`items.Snow`: tileable grain with sparkle and
  faint wind ripples, big soft blue drifts). ONE snowball rolls down it along a switchback TRACK (`items.Run`): one
  stretch (band) per chapter, then a hairpin bend into the next. The track is a rolled groove laid as the ball passes;
  the ball grows by the same factor every metre of the run (r = 70 -> 430 world px, exponential in distance), so the
  track widens all the way down: compounding, drawn. Title (top left): THE LONG HILL · YOUR MONEY IS THE SNOWBALL ·
  THE HILL IS TIME · AN ILLUSTRATION.
- **The metaphor**: your money is the snowball; the four levers are the amount (the snow you start with and add), the
  rate (how well the snow sticks), time (the length of the hill) and the leaks (the melt). Say it in pictures, not in
  the voice (the script never mentions snow).
- **Second motif, the film's unit: ONE SNOW BLOCK = $1,000** (`items.Blocks`): white blocks with a navy edge = your
  own deposits, ORANGE blocks = growth, a dashed ICE outline = melted away (fees, inflation). The hook's two piles
  (96 white each; 494 vs 203 in all) set the grammar; use blocks wherever a total splits into "put in" vs "growth"
  vs "lost" (ch2's 108 -> 351, ch4's 36 saved vs 391 lost and Maya's 260 of 494, ch5's 58 melted and the 145 that
  stay "real", ch6's 36 vs 108 extra blocks).
- **Accent: ORANGE** `ctx.ORANGE = (226, 96, 20)` (fills `ORANGE_FILL`) = growth (money made by money), the key
  figure of a line, the pen marks (rings, underlines, arrows), warnings. **NAVY INK** `ctx.INK = (20, 36, 60)` =
  everything plain: type, deposits, plain bars, axes. **SLATE** `ctx.MUTE` = small labels, notes, sources. **ICE**
  `ctx.ICE` = dashed skeletons, empty slots, melted parts. No green, no red, no gold. A LOSS is not red here: it is
  MELT (dashed ice outline / ice hatching), which keeps the one accent.
- **Trail signs** (`items.Sign`): navy panels lying on the snow with white type and an orange number disc (or an
  orange edge stripe). They mark the zones at the ends of every band (see below) and can be used small inside
  stations (ch1 D's four levers). **The disc is the LEVER number** (ch1 D: 1 AMOUNT, 2 RATE, 3 TIME, 4 LEAKS), never
  the chapter number: chapter 2's sign carries 1, chapter 3's 2, chapter 4's 3, chapter 5's 4; chapters 1 and 6 are not
  a lever and carry the orange edge stripe instead (`scene.LEVER`, `ctx.LEVER`; stage 2 fix).
- **Type**: `cond` = Bebas Neue (CAPS ONLY; no "→", no "✓": use `Arrow` items; "÷ × ≈ − – · …" are there),
  `serif` = Liberation Serif (`fonts/serif.ttf`, OFL) if a document slip is ever needed. `items.Words` sets one line
  in several colours ("WHY 2.4× THE MONEY?" with 2.4× orange).
- **No map, no documents** (no recreated filings: the facts are computed examples plus one sourced figure).

## Geometry (world px; a frame at zoom z shows 3840/z x 2160/z)

- **Station** = one beat or a few beats: a box **3600 x 1600** (`ctx.SW`, `ctx.SH`). `ctx.frame(t, x, y)` frames one
  at zoom 0.899 with the block between 6 % and 72 % of the height (frame from `y - 937` to `y + 1466`; the 74 %
  caption line at `y + 841`): keep all type between `y - 780` and `y + 780` (headers at `y - 620`, notes at
  `y + 760`). Keep content inside `x ± 1780` (the turn holds frame up to about 1800 px from a station centre).
- **Band** = one chapter: **6 stations in a row**, pitch **4600** (`ctx.PX`) at x = 0, 4600, 9200, 13800, 18400,
  23000 (`ctx.col_x(c)`); band pitch **3000** (`ctx.BP`): chapter n's stations are at **y = (n - 1) * 3000**
  (`ctx.band_y(n)`). **Reading direction alternates** (`ctx.DIR`): chapters 1, 3, 5 are read RIGHT -> LEFT, chapters
  2, 4, 6 LEFT -> RIGHT, like the ball. `ctx.st(ch, k)` = station k in VISITING order (k = 0 is where the chapter
  starts: x = 23000 for 1, 3, 5; x = 0 for 2, 4, 6). Content inside a station still reads left -> right.
- **Track**: 1400 above each band's centre line (`ctx.TRACK_DY`), from x = -6700 (`ctx.XHL`) to 29700 (`ctx.XHR`);
  hairpins of radius 1500 (`ctx.BEND_R`) round x = -6700 (left bends: after chapters 1, 3, 5) and x = 29700 (right
  bends: after 2, 4). The ball starts at x = 30800, y = -1400 (top right) and stops above chapter 6's payoff sign
  (x = 28500, y = 13600). In station holds the track is just above the frame (it shows in the turns and wide shots).
  `ctx.run` (the `Run`: `pos(s)`, `s_at(t)`, `r_at(s)`, `s_of_point(x, y)`), `ctx.run_marks[ch]` (s values at the
  turn).
- **Zones** (the bends' signs, 3400 x 1300, `items.Sign`): left zone centre x = -4600 (`ctx.XZL`), right zone x =
  27600 (`ctx.XZR`), at the band's y. `ctx.signs[ch]` = the chapter's number + title sign where it STARTS (on the board
  from the start); `ctx.payoffs[ch]` = its payoff sign where it ENDS (planted at `E(last) + 0.1`, text from
  `facts.PAYOFF`): `ctx.zone_x(ch, "start" | "finish")`.
- `ctx.BOARD` = (-8700, -4800, 31600, 16200): everything drawn. `ctx.P_END` = (31550, 15000): the end screen's fixed
  point, right of every drawn thing.

| Ch | Read | Sign where it starts (number, kicker, title) | Lines | Band y | Payoff sign where it ends (facts.PAYOFF) |
|---|---|---|---|---|---|
| 1 | R -> L | (stripe) · WHAT COMPOUNDING IS · THE SNOWBALL (right) | 1-18 | 0 | INTEREST ON INTEREST · $76K VS $31K (left) |
| 2 | L -> R | disc 1 · LEVER 1 OF 4 · THE AMOUNT (left) | 19-28 | 3000 | THE AMOUNT · 2× IN = 2× OUT (right) |
| 3 | R -> L | disc 2 · LEVER 2 OF 4 · THE RATE (right) | 29-39 | 6000 | THE RATE · +2 POINTS = +$160K (left) |
| 4 | L -> R | disc 3 · LEVER 3 OF 4 · TIME (left) | 40-52 | 9000 | TIME · 10 YEARS LATE = −$391K (right) |
| 5 | R -> L | disc 4 · LEVER 4 OF 4 · THE LEAKS (right) | 53-66 | 12000 | THE LEAKS · 1% FEE = −$58K (left) |
| 6 | L -> R | (stripe) · THE TEST · WHICH LEVER WINS? (left) | 67-78 | 15000 | WHICH LEVER WINS · TIME (right) |
| Finale | | the whole hill | 79-80 | | |

```
 y -4800  THE LONG HILL ...                                                                         ball starts o-
 y -1400   ____________________________________________________________________________________________________/
 band 1   [payoff 1] (   F  <-  E  <-  D  <-  C  <-  B  <-  A   )  [1 THE SNOWBALL]
          (bend)______________________________________________________________________________________________
 band 2   [2 LEVER 1 ] (   A  ->  B  ->  C  ->  D  ->  E  ->  F   )  [payoff 2]                         (bend)
          ____________________________________________________________________________________________/
 band 3   [payoff 3] (   F  <-  ...                         <-  A   )  [3 LEVER 2 ]
 ...       (the track widens all the way down: the ball grows)
 band 6   [6 THE TEST] (   A  ->  ...                        ->  F   )  [payoff 6]  o  (the ball stops)   . P_END
    x: -8700   -6700(XHL) -4600(XZL) -2300 0 ... 23000  25300  27600(XZR) 29700(XHR) 31550
```

## The camera path and the turns

Inside a band the camera tracks sideways from station to station (pitch 4600, a short whip of about 0.9 s). Between
chapters `scene.py` owns the camera (the TURN, in the 2.0 s pause after every chapter's last line):
`E(last) + 0.1` the payoff sign plants (drop + thump); `E + 0.5 .. E + 0.80` the camera holds it at zoom 0.62-0.635
(the sign at 45 % of the height, the track and the rolling ball at the top of the frame, the aim leaning 330-360 px
toward the bend so the last station stays out of frame); then the camera swoops round the bend with the ball (a key at
the bend's outer side, zoom 0.40; 0.75 s since stage 2, was 0.6 s and read as a jolt); `L(next) - 0.45 .. L(next) -
0.02` it holds the next chapter's lever disc + title sign (zoom 0.56-0.575). The chapter's first key then lands on its station A at `L(first) + 0.45 .. 0.55`. Chapter
keys stay inside `[L(first) - 0.3, E(last) + 0.4]`; the last key at `E(last) + 0.1`. Every chapter should END with
something pointing toward its finish zone (an orange `Arrow` out of station F, as ch1 F does: LEFT for 1, 3, 5, RIGHT
for 2, 4): the turn picks it up.

## What each chapter puts on its band (hero items; adjust freely, keep the facts)

Station k in VISITING order; lines are suggestions that fit the voice (see `beats.md` for each line's `hero` /
`typed`). Every figure from `ctx.F` with its assumption on screen (ASSUMED 7% A YEAR · AN EXAMPLE, or the source);
facts land with `ctx.Land` (never a rolling number). Bars on ONE scale within a station.

- **Ch 1 THE SNOWBALL (built, see `chapters/ch01.py`)**: A 1-3 the hook (frame 0: the question + the two piles of
  blocks, $203K / $494K); B 4-5 the two plans as deposit strips of the same area on one age ruler; C 6-7 balance by
  age, two curves, 2.4×, Maya's head start; D 8-9 a snowball rolls in (COMPOUND INTEREST) + four small signs AMOUNT /
  RATE / TIME / LEAKS + the orange "?" tag (which one is the most underestimated: answered in ch4 A); E 10-14 $10,000
  at 7 %, year 1 $700, year 2 $749 = $700 + the $49 sliver (ringed), arrow "interest on interest"; F 15-18 thirty
  columns, +$4,980 in year 30, SIMPLE $31,000 (dashed line), COMPOUND $76,123, an orange arrow out LEFT.
- **Ch 2 LEVER 1: THE AMOUNT (built in stage 2, see `chapters/ch02.py`)**: A 19 THE WHOLE IDEA IN ONE LINE: FINAL
  BALANCE ≈ AMOUNT × (1 + RATE − LEAKS)^TIME waits in ice, each lever lights on its word with its number disc 1-4 under
  it, LEAKS = FEES, TAXES AND INFLATION; B 20-21 small sign 1 · THE AMOUNT, P01 + tag EVERY MONTH, THE BASE CASE card
  $300 A MONTH / 30 YEARS / 7% A YEAR ASSUMED; C 22-24 the pile 27 x 13 blocks (skeleton waits): 108 white ($108,000
  YOUR MONEY IN), 243 orange ($351K AFTER 30 YEARS), 69% GROWTH, · 31%; D 25-26 monthly amount vs value after 30 years:
  an orange straight line from zero through the column tops, $300 $351K, 2× IN / 2× OUT with the $600 column ($702K),
  $100 $117K, $500 $585K; E 27 two deposit strips over 30 years: SAME $300 (flat, -> $351K from $108K in) vs RAISED 3%
  A YEAR (steps up yearly, -> $481K from $171K in); F 28 LEVER 1 IN SHORT: START WITH WHAT YOU CAN, a snowball rolls
  along a groove gathering little piles of white blocks (grows as it goes), orange arrow out RIGHT.
- **Ch 3 LEVER 2: THE RATE (built in stage 2, see `chapters/ch03.py`)**: A 29 small sign 2 · THE RATE; FIXED: padlocks
  + $300 A MONTH, 30 YEARS; THE RATE as a groove with ticks 3% 5% 7% 9% and a snowball knob that rolls 3% -> 9% on
  "change only the rate"; B 30-32 four columns of blocks (18 a row), the same 108 white at each foot (SAME $108K IN),
  growth pops per word: $174K $245K $351K $511K; +2 POINTS, the 160 blocks above the 7% line turn deep orange: +$160K,
  +46% VS 7%; C 33-34 (right half first, close-up) STEADIER vs BUMPIER made-up paths (ILLUSTRATION, NOT REAL DATA), A BIG
  DROP ringed on "swings"; pull back: P03 NYSE, 2008, S&P 500, a bar whose right 36.55% melts: −36.55% (source lines);
  D 35-36 +50%, THEN −50%: $10,000 -> $15,000 -> $7,500 (the lost part a dashed ice outline), AVERAGE RETURN (+50% −
  50%) ÷ 2 = 0%, a dashed line at $10,000; E 37-38 THIN ICE: an orange warning triangle, HIGH RETURNS, NO RISK?, three
  warning cards GUARANTEED / ACT NOW / NEVER DOWN, stamp SCAM SIGNS; F 39 LEVER 2 IN SHORT: two signs A BETTER RATE · +2
  POINTS (stamp POWERFUL) and AN UNREAL RATE · HIGH RETURNS, NO RISK (stamp A TRAP), orange arrow out LEFT.
- **Ch 4 LEVER 3: TIME** (band 4, L -> R). A 40: LEVER 3; the orange "?" tag of ch1 D lands on TIME (the payoff of the
  tease). B 41-43: 72 ÷ RATE = YEARS TO DOUBLE; three rows of doubling marks on one 40-year ruler: 3%: 24 YEARS, 7%:
  ~10, 9%: 8 (`F.DOUBLE_72`). C 44-46: $10,000 once at 25 -> $20K / $39K / $76K / $150K at 35 / 45 / 55 / 65 (snowballs
  or bars on one scale); growth per decade +$9.7K +$19.0K +$37.4K | +$73.6K vs the first three combined $66K. D
  47-48: $300 a month until 65, start at 25 / 35 / 45 -> $741K / $351K / $152K (deposits $144K / $108K / $72K,
  `F.START_IN`). E 49-50: waiting ten years: 36 white blocks saved vs the $741K pile with $391K melted: −$391K. F
  51-52: Maya's pile from the hook again; the 260 blocks grown from her first ten years ($24,000) lit: 53%; a row of
  snowballs doubling; an orange arrow out RIGHT.
- **Ch 5 LEVER 4: THE LEAKS** (band 5, R -> L). A 53-55: LEVER 4; FEES · INFLATION · TAXES; 1% / YEAR; a snowball
  that melts a little each lap (ILLUSTRATION). B 56-58: four bars NO FEE $351K, 0.1% $344K, 1% $292K, 2% $245K (the
  melted parts dashed; note: a 2% fee on 7% = the 5% result). C 59: 351 blocks, 58 melt: −$58K, 17% (about one
  sixth). D 60-62: what $100 buys at 3% inflation: $100 -> $41 over 30 years (`F.buys`); 72 ÷ 3 = 24; the 351 pile
  keeps 145 solid blocks IN TODAY'S DOLLARS; NOMINAL / REAL. E 63-64: taxes: three sheltered piles (a snow wall round
  each): US: 401(K), IRA · UK: ISA, PENSION · CANADA: TFSA, RRSP · RULES VARY BY COUNTRY (no figures). F 65-66: 7% −1%
  FEE −3% INFLATION ≈ 2.9% REAL (a waterfall); an orange arrow out LEFT.
- **Ch 6 WHICH LEVER WINS (built in stage 4, see `chapters/ch06.py` and STATE.md "Done (stage 4)"; the plan below was
  followed with these changes: B's rows are bars on one scale with the values in a column, C shows EXTRA PUT IN 36 vs 108
  blocks, E is line 76 only (the hook's piles), F is three cards for lines 77-78; the end frame is at zoom 0.35 with P_END at
  59 % across)** (band 6, L -> R). A 67: BASE CASE $351K. B 68-71: beside it, on one scale, in the order
  spoken: +2 POINTS $511K, DOUBLE THE AMOUNT $702K, 10 YEARS EARLIER $741K (tallest), A 1% FEE $292K (`F.LEVER_TEST`
  is in ascending order: re-order to the spoken order). C 72-73: time vs effort: +36 white blocks vs +108 white
  blocks (`F.EXTRA_IN`), $741K > $702K. D 74-75: the four small signs again with their verbs: AMOUNT: RAISE IT ·
  LEAKS: SHRINK THEM · RATE: RISK + LUCK · TIME: the only one whose track fades behind it. E 76-77: Maya's and Sam's
  piles (callback); P02 (a coin dropping into a piggy bank): PAYDAY -> AUTO-TRANSFER, RAISE IT WITH EACH RAISE. F 78:
  COSTS · REAL TERMS; the ball arrives at the bottom right. **Chapter 6 ends at `E(78) + 0.1` with the camera ON its
  payoff sign at the right zone, zoom about 0.38, `ctx.P_END` at 60 % across** (the last 16 s start here: see below).
- **Finale (lines 79-80, `chapters/finale.py`, built in stage 4)**: one zoom about P_END (at 59 % across) to the whole hill
  (3 %-59 % across, 19 %-70 % down); the six payoff signs re-set big (`ReSign`) so the zig-zag reads; the four numbers drop
  in above the hill on "Four numbers"; TIME ringed on line 80. See STATE.md "Done (stage 4)".

## The composed final pull-back (the end screen needs the right 40 % calm for the last 16 s)

`meta.json` `tail` puts the start of the last 16 s at about `E(78) + 0.3` (see `meta.json` `end_screen`). From then
to the end NOTHING may appear in the right 40 % of the frame. Method (L021's lesson): end chapter 6 with the camera on
the payoff sign at the right zone, with `ctx.P_END` (x = 31550, right of every drawn thing: the right bends reach
31450) at 60 % across; then zoom out ABOUT P_END (P_END stays at 60 % across): everything stays left of it at every
zoom. Final zoom about 0.054: the whole hill (`ctx.BOARD`, 40300 x 21000) from 3 % to 60 % across, about 13 %-65 %
down. `film.fade_out` = 0.6.
- What reads from that far (1 world px = 0.027 screen px at 1080p): only type of 1100+ world px. THE LONG HILL (1150)
  reads; the signs' type (390-470) does not: re-set the six payoff signs bigger in the finale (scale them about their
  centres with a `Grow`-like wrapper, as L021 re-set its money column) or lay a big label over each bend, so the zig-zag
  reads top to bottom: INTEREST ON INTEREST · 2× IN = 2× OUT · +$160K · −$391K · −$58K · TIME. The widening track and
  the big ball at the bottom right are the picture. End label (lines 79-80 `typed`): size it as a share of the final
  frame; rule 4: do not type "time is the one you can never get back" word for word.
- `scene._placeholder_finale` already does the zoom about P_END (contact sheets show the right 40 % plain snow).

## Photos (all in `photos.json`, credited; graded `natural`)

| id | file | shows | licence | planned use |
|---|---|---|---|---|
| P01 | piggy_bank_coins | a hand dropping a coin into an orange piggy bank (the old video's hook photo) | CC BY 2.0, Images_of_Money | ch2 B ("a little every month") |
| P02 | piggy_bank_coin_drop | a coin dropping into a piggy bank | CC BY 2.0, Alan Cleaver | ch6 E (automate it) |
| P03 | nyse_facade_flag | the New York Stock Exchange's facade | CC BY 2.0, goetzihh | ch3 C (2008) |

Openverse answered 429 to every search on 20 Dec (no snowball photo); the three come from `assets/photos/`. No photo of
a person is used. The hill, the track, the snowball, the signs and the blocks are an illustration drawn in code
(`photos.json` recreations R0). Photos lie flat on the snow: `Print(key, x, y, w, pin=False, border=0.03, rot=±1.5)`.
