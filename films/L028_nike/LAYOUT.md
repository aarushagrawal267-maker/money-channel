# L028_nike: the master board plan

"How Phil Knight Built Nike, and Nearly Ran Out of Cash". 16:9 long film, 1920x1080, 93 lines, 6 takes = 6 build
chapters + a finale (lines 92-93, inside take 6). Remake of `L015_nike`; every number lives in `facts.py` (the old spec's
constants, derived values and asserts, copied verbatim as the MODEL BLOCK, plus film-only checks). Coordinates below are
the ones `scene.py` computes (`ctx.*`); do not re-derive them. Line times: `beats.md` / `ctx.L(i)`; the chapter table
with times is in `STATE.md`.

## One look, one world, one accent

- **Look: THE PATTERN BENCH** (custom: `scene.LOOK`, the engine's `studio` finish turned into one warm lamp over a
  shoemaker's bench: grade (1.025, 1.0, 0.965), grain 0.02, glow 0.06, vignette 0.6, dim = warm near-black (26, 17, 12);
  the board is `items.BenchBoard`; the engine's tiled board is removed). Photos graded **`natural`**. Why: the long films
  before this were night (L018), charcoal (L019), a blueprint running track (L020), a paper ledger (L021), a snowfield
  (L022), a 35mm film strip on a light table (L023), a copper penny (L024), a green circuit board (L025), a patchwork
  quilt under a lamp (L026) and an architect's site model town (L027); the recent Shorts include a cinder track (104,
  Phil Knight's $50 loan: not reused), a baker's bench (116), a timber yard (119), a pegboard (115), a toy stockroom (124).
  This is none of them: LEATHER, MANILA PATTERN BOARD and RUBBER, the materials of making a shoe, seen from above, with a
  stitched seam as the path.
- **The world: ONE shoemaker's pattern-cutting bench**, seen from straight above under one warm lamp (the spotlight;
  the hide round the lit card falls into warm shadow): a dark walnut bench top (`items.walnut_tex`) and on it ONE big
  vegetable-tanned HIDE (`hide_tex`; its natural irregular outline with leg lobes, a darker thin edge, a soft tonal
  fall-off) with the tools of the trade lying between the work (`BenchBoard._make_fillers`, deterministic): beech shoe
  lasts, an awl, a round knife, a spool of blue waxed thread, a pricking iron, brass tacks, leather offcuts, a rubber sole
  sheet with square studs (black or gum), a cobbler's hammer, a rotary punch. A legend card lies across the hide's
  bottom-left edge: HOW PHIL KNIGHT BUILT NIKE · A PATTERN BENCH / ONE STUD = $1,000 · $1 MILLION · $1 BILLION, AS MARKED ·
  DOLLARS NOT ADJUSTED FOR INFLATION / DRAWN FOR THIS VIDEO · NOT AFFILIATED WITH NIKE · NOT INVESTMENT ADVICE.
- **The metaphor**: a business made one stitch at a time. Every station is a manila PATTERN CARD; the route is ONE SEAM
  pricked through the hide (a creased groove with slanted holes every 84 px). Behind the camera it is **stitched in BLUE
  waxed thread** (a saddle stitch: `BenchBoard.lit_s(t)` samples the camera path; round a corner the stitching runs on at
  up to 16,000 px a second) and **a steel harness needle leads it** while the camera glides, the thread trailing from its
  eye. At the end the whole seam is stitched: the route of the story, seen from above on the hide.
- **Stations = PATTERN CARDS**: stiff manila pattern board (3800 x 1760; content box 3600 x 1600) laid on the hide (a
  drop shadow, rounded corners, six V pattern notches cut in the edges, a brass eyelet top-left, a pencil grain line and
  PATTERN 1A bottom-left). Dark brown ink on them (`INK`); notes `MUTE`; pencil skeletons and unlit things `GHOST` /
  `DIMTXT`.
- **Accent: BLUE** (Blue Ribbon blue) `BLUE = (36, 96, 212)` (type on manila `BLUE_DEEP = (22, 64, 162)`, highlights
  `BLUE_HI`) = CASH, the key figure of a line, rings, marks, arrows, tags, the stitched seam, the J numerals. Nothing else
  is coloured but the MATERIALS of the money (below), the leather and the photos.
- **The money's materials (one code for the whole film)**: BLACK RUBBER = sales / revenue; BLUE (the accent) = cash and
  the key figure; GUM RUBBER (honey, `GUM`, type `GUM_INK`) = money owed, tied up or borrowed (stores' unpaid bills,
  inventory, bank loans); a PUNCHED HOLE (manila showing through a blue-rimmed square) = cash that is not there; PENCIL
  (`ghost`) = laid out, not yet true; `dim` = faded, not this.
- **The unit: ONE STUD** (`items.StudSheet`, `draw_stud`): one square stud of a rubber sole sheet (Bowerman's waffle
  idea, drawn generic: no shoe, no trade dress). Its value is set by era and ALWAYS stated on the card: **ONE STUD =
  $1,000** (1964-65 sales, the $500 stakes, the illustrative cash example of chapter IV, the ~$400,000 settlement = 400
  studs if shown), **ONE STUD = $1 MILLION** (1972-1984: 1.96 / 5 / 14 / 28.7 / 457.7 studs; profit 1.5 -> 25.9; the
  $2.2M loss as holes), **ONE STUD = $1 BILLION** (fiscal 2017-2026: 46.4 studs of sales, Jordan Brand 7.0, profit 5.7 ->
  3.1, inventory 7.5 + receivables 5.9 = 13.4 gum studs, wholesale 27.5 vs Direct 17.7). Amounts that are compared stand
  on ONE scale (one stud = one size per card). A sheet may end on a fraction (46.4: the last stud cut). The unit grows a
  thousandfold twice: the scale jump is itself the story of growth (say so on screen when it changes: chapter III
  introduces $1 MILLION, chapter VI $1 BILLION; frame 0 already shows $1 BILLION).
- **The cash gap (chapter IV, its physical picture)**: a pattern-maker's rule marked in MONTHS runs across the card; at
  month 0 ten BLUE studs leave the sheet to a FACTORY tag (paid up front); months later fifteen come back from a STORES
  tag (the price), five more than left: PROFIT. Year two: an order of twenty studs is laid out in pencil; the fifteen
  blue studs fill fifteen of them and the other five are PUNCHED THROUGH: SHORT $5,000 while STILL PROFITABLE. Knight's
  account (4D-4E): GUM studs (BORROWED) fill the holes; in 1975 the bank pulls its gum studs out again; Nissho Iwai's tag
  (planted in 2B) fills them. Chapter V: selling shares adds BLUE studs with no return arrow (never paid back). Lesson one
  (6F) brings back the punched sheet.
- **Type**: `cond` = Bebas Neue (CAPS ONLY; it HAS "≈ − – · ¢ × ÷ $ %"; NO "✓ →": use `items.Check`, `Arrow`), `serif`
  = Liberation Serif, `mono` = Liberation Mono (the typewriter of the recreated term paper), `hand` = Homemade Apple (the
  invoice's amount). Photos sit on white borders (`Mount`) pinned with four brass tacks (`Tacks`), `Print(border=0,
  pin=False)`, each with a PHOTO: ... note (modern reissues say A MODERN REISSUE SHOWN).
- **No brand logos drawn as artwork**: never the Swoosh, the Nike wordmark in its logo type, the Jumpman, the Onitsuka
  Tiger stripes or any shoe's trade dress. "Nike" is plain type only. Drawn shoes are generic (`draw_shoe`: one outline,
  a sole line, lace marks; `PairRow` soles). Real logos appear only inside the credited photos (P01 the Swoosh sign, P03
  the Tiger stripes, P06 the Air Jordan 1, P07 / P08 store and campus signs). Recreated documents (the invoice, the term
  paper, a patent drawing, a 10-K page) never show the Swoosh and say RECREATION.

## Geometry (world px; a frame at zoom z shows 3840/z x 2160/z; card 1A = (0, 0))

- Rows: chapter n at `y = (n - 1) * 2700`. Columns: `x = c * 5400`, c = 0..5. **Odd chapters travel RIGHT** along their
  row (A at column 0), **even chapters LEFT** (A at column 5): `ctx.st(ch, k)`. Neighbouring cards are 5400 apart along a
  row (1600 px of hide and tools between them, where the needle shows) and 2700 apart between rows: at the card zoom
  (0.899) no neighbour is in frame.
- **The seam** runs `SEAM_DY = 1230` below each row's centre: at the card zoom it sits at about 90 % of the frame height,
  under the burned captions (the caption mask redraws the plain board there, so only the hide, the seam, its stitches
  and the needle show). It turns `CORNER_DX = 2300` beyond the tag columns (rounded corners, radius 520):
  `scene.seam_points()` = in from the hide's top-left at x = -7,700, down to row 1, along row 1 to x = 34,700, down to row
  2, back to x = -7,700, ... row 6 ends past U6 and runs down toward the hide's bottom edge.
- `ctx.frame(t, x, y)` frames a card at zoom 0.899 with its content box between 6 % and 72 % of the height: the frame
  runs from `y - 937` to `y + 1466`; the 74 % caption line is at `y + 841`. Keep type between `y - 780` and `y + 780`
  (headers at `y - 620`, notes at `y + 640 .. 760`), content inside `x ± 1780`.
- **Tag columns**: `X_LEFT = -5400`, `X_RIGHT = 32,400`. Chapter n's **U tag** (`ctx.ulabel(n)`, 3400 x 1500 dark
  chestnut leather, a cream saddle stitch inset 80, a brass eyelet at its right end; its payoff STAMPED at the chapter's
  end in cream foil, the accent line in blue foil) sits at the END of its row; chapter n+1's **J tag** (`ctx.jlabel(n +
  1)`: numeral, title, dates in cream foil) sits right UNDER it, at the START of the next row (2700 lower). Left column:
  J1, U2, J3, U4, J5, U6; right column: U1, J2, U3, J4, U5, J6.
- `ctx.BOARD` = (-10,700, -4,390, 37,700, 17,530) (48,400 x 21,920). The end screen: `ctx.Z_END` ≈ 0.0381, the hide's
  centre at `ctx.END_AT` = (30.5 %, 37 %) of the frame (camera centre `ctx.CAM_END`): the bench work spans about 6.5-54.5 %
  across and 17-57 % down; the right 40 % is the plain dark walnut bench.

| Ch | Row (y) | Direction | Lines | J tag (facts.CHAPTERS) | U tag payoff (facts.PAYOFF) |
|---|---|---|---|---|---|
| 1 | 0 | right (x 0 -> 27,000) | 1-18 | I · THE SHOE DOG · 1962–1965 (lit from frame 0, left of 1A) | I · THE SHOE DOG / 1964: $8,000 · 1965: $20,000 / ONE SUPPLIER FOR EVERY SHOE |
| 2 | 2,700 | left | 19-29 | II · THE BREAKUP, AND A $35 LOGO · 1971 | II · THE BREAKUP / A 51% OFFER · OWN FACTORIES / A $35 LOGO · A $16.95 BOOT |
| 3 | 5,400 | right | 30-41 | III · THE WAFFLE IRON · 1971–1975 | III · THE WAFFLE IRON / 1972: $2.0M · 1974: $5M / A SOLE NOBODY ELSE HAD |
| 4 | 8,100 | left | 42-54 | IV · GROWING BROKE · THE CASH GAP · 1972–1977 | IV · GROWING BROKE / PROFITABLE, AND STILL SHORT / THE BIGGER THE ORDER, THE BIGGER THE GAP |
| 5 | 10,800 | right | 55-69 | V · GOING PUBLIC, AND THE JORDAN BET · 1980–1985 | V · THE JORDAN BET / DEC 2, 1980 · 2,000,000 SHARES / SIGNED OCT 1984 · ON SALE APR 1985 |
| 6 | 13,500 | left | 70-91 | VI · NIKE TODAY, AND THREE LESSONS · FISCAL 2017–2026 | VI · THE LESSONS / GROWTH EATS CASH · A BRAND IS EARNED / NEVER ONE SOURCE |
| Finale | the whole hide | | 92-93 | | |

(Payoffs and titles live in `facts.py`; a later stage may reword them in its own block, keeping every figure asserted.
Rule-5 trap: a payoff must not repeat 3+ words of a line spoken while it is visible (the U tag is stamped in the pause
after the chapter's last line, which is fine; check with `rule4.py`). U6 is stamped at `ctx.t_final` (stage 4 decides).)

## The camera path and the turns

Inside a chapter the camera follows the seam from card to card (5400 px, horizontal: right in odd chapters, left in even
ones; a glide of about 1.0 s; the needle leads, the stitches close up behind). Arrive on a card about 0.45 s after its
first line starts (`frame(L(i) + 0.45, ...)`), hold with small drifts (zoom x 1.01-1.036, 10-40 px, roll -0.14..+0.1,
the lamp walking to each line's hero), leave about 0.1 s before its last line ends. Half-card close-ups (`frame(...,
zoom=1.2-1.4)`) only when half the card would be empty. Between chapters `scene.py` owns the camera (the TURN, in the
2.8 s pause after every chapter's last line): the chapter's LAST key is at `E(last) - 0.15`; the payoff is STAMPED into
its U tag at `E(last) + 0.30` (`LabelMark` + `Flash`: a brass die's shadow closes onto the tag in 0.25 s, strikes (a warm
flash, a blue ring, a small shake), lifts away and leaves the words in cream foil, the accent line in blue foil); the
camera holds the tag `E + 0.55 .. E + 1.10` (zoom 0.62-0.63, the tag about 40 % down, leaning 4-6 % toward the J tag),
follows the seam DOWN round the corner to the next J tag and holds it `L(next) - 0.45 .. L(next) - 0.10` (zoom 0.60-0.61,
no lean: card A is 5,400 px away) while its numeral is foil-stamped blue (`LabelLit` at `L(next) - 0.30`); the chapter's
FIRST key then lands on its card A at `L(first) + 0.45 .. 0.55`. Chapter keys stay inside `[L(first) - 0.3, E(last) +
0.4]`. Every chapter ENDS with a blue `Arrow` out of card F along the seam (`ctx.along(ch)`: (1, 0) right in odd
chapters, (-1, 0) left in even). During each turn the stitching runs round the corner (in frame at the U hold: the corner
is 2300 px beyond the tag) with the needle leading.

## What each chapter puts on its cards (hero items; adjust freely, keep the facts)

Card k in VISITING order. `script.json` `hero` / `typed` say what each line shows (lines 19-93 carry stage 1's plan).
Every figure from `ctx.F` with its date and source on screen; facts land with `ctx.Land` (never a rolling number) or as
static text. Do not type what the voice says word for word (3+ words). Vary the card types (stage 1 used: a hook with a
number and a 46.4-stud sheet; two sheets on one scale + a cash strip punched + chips + a tag; a recreated typed page +
an icon analogy; photo + ribbon + names + two half studs joining; photo + pair icons + an 8-stud sheet; a 20-stud sheet
+ chips + threads to one tag).

- **Ch 1 I · THE SHOE DOG (BUILT in stage 1, see `chapters/ch01.py`)**: A 1-3 the hook (frame 0: $46.4 BILLION / NIKE'S
  SALES · FISCAL 2026, 46.4 black studs at ONE STUD = $1 BILLION; 1964: $8,000 as a speck in a blue ring (too small to see
  at this scale) lit on "started", FROM A CAR TRUNK · KNIGHT'S ACCOUNT, SHOE DOG on "trunk"; the invoice (RECREATION) and
  $35 on "thirty-five"); B 4-7 THE GROWTH TRAP: 1972 1.96 studs vs FISCAL 1981 457.7 studs (ONE STUD = $1 MILLION) set
  down on "doubled", ≈ +83% A YEAR; CASH (eight blue studs) punched on "short"; chips 1971 THE ONLY SUPPLIER: AN OFFER FOR
  51% / 1975 THE BANK DROPS IT · KNIGHT'S ACCOUNT; ? on "broke"; the tag THE GROWTH TRAP · CHAPTER IV on "trap" (chapter
  IV must pay it off); C 8-9 the term paper (RECREATION), the question highlighted line by line, PHIL KNIGHT · STANFORD ·
  C. 1962, the analogy rows (SPORTS SHOES ?, CAMERAS); D 10-13 P03 (a modern reissue) + ONITSUKA TIGER · JAPAN, SALES
  RIGHTS: THE WESTERN U.S., the blue ribbon + BLUE RIBBON / SPORTS, BILL BOWERMAN, JAN 25, 1964 · PORTLAND, OREGON, $500 +
  $500 = ONE STUD ($1,000); E 14-15 P02 (a 1962 Valiant, not Knight's car) + KNIGHT'S ACCOUNT · SHOE DOG + a ring on the
  trunk; 1,300 PAIRS (13 pair icons, ONE ICON = 100 PAIRS), 8 studs = $8,000, ≈ $6 A PAIR; F 16-18 20 studs = $20,000, ×2.5
  IN A YEAR, SIDE BUSINESS, DAY JOB: TEACHING ACCOUNTING · PORTLAND STATE, blue threads from all 20 studs to ONE tag
  (ONITSUKA · JAPAN), 100% OF ITS SHOES · ONE SUPPLIER, taut on "problem", ?, the arrow out right.
- **Ch 2 II · THE BREAKUP, AND A $35 LOGO (row 2, leftward; lines 19-29; stage 2)**: A 19-20: 1971 · THE OFFER: a sheet
  of 100 studs = the company (100%), 51 of them outlined blue and lifted toward an ONITSUKA chip on "fifty-one" (AS
  REPORTED BY KGW · FROM THE LAWSUIT'S RECORDS); 1F's threads come back and are CUT (a round knife's cut) on "ending";
  new threads run to OWN FACTORIES chips on "factories" (callback of 1F: one source -> several); B 21-22: NISSHO IWAI ·
  TRADING HOUSE, JAPAN · FINANCING FROM 1971 (a chip that ch4 E brings back) and orders stamped FINANCED; "the new shoes
  needed a brand" = a blank leather tag waiting (no logo); C 23-25: CAROLYN DAVIDSON · DESIGN STUDENT, PORTLAND STATE
  (type only); the invoice again (1A's RECREATION, bigger) with $35 on "thirty-five"; the verdict as the voice reads it
  (do not type it: P01, the Swoosh store sign, with KNIGHT, 1971 · NIKE'S ACCOUNT); D 26: NIKE in plain type stamped on
  the tag, GODDESS OF VICTORY (GREEK); E 27-28: a generic boot pattern (no trade dress), MEXICO · 1971 · NIKE'S ARCHIVE,
  a price tag $16.95 on "sixteen"; F 29: the name, the logo invoice and the boot gathered; a blue ? on "nobody"; the arrow
  out LEFT. Stage 2 may use P10 (an Onitsuka Tiger shoe) for the supplier.
- **Ch 3 III · THE WAFFLE IRON (row 3, rightward; lines 30-41; stage 2)**: A 30: P04 (Hayward Field, Eugene) + BILL
  BOWERMAN · TRACK COACH, UNIVERSITY OF OREGON; B 31-32: a generic waffle iron from above, open, urethane poured on
  "poured", 1971 · NIKE'S OWN HISTORY; the iron snaps shut, A WEDDING PRESENT · RUINED (a stamp); C 33-34: the rubber
  sheet peeled away: square studs (the film's unit motif shown being born: from here on ONE STUD = $1 MILLION, said on
  the card), MOON SHOE · 1972 U.S. OLYMPIC TRIALS · EUGENE; D 35-36: sales as stud sheets on ONE scale (ONE STUD = $1
  MILLION): 1972 = 1.96 studs on "two" ($2.0M); the patent drawing (a RECREATION: a studded sole, no shoe) US 3,793,750
  · FILED AUG 30, 1972 · GRANTED FEB 26, 1974; E 37-38: KNIGHT SUES ONITSUKA · 1973 -> TRIAL, APR 1974 · 10 DAYS, a stamp
  FOR KNIGHT on "sided"; ≈ $400,000 · REPORTED BY KGW on "four hundred" (the voice says "a Portland news outlet"); F 39-41:
  1974 = 5 studs ($5M) beside 1972's 1.96; WAFFLE TRAINER · 1975 · NIKE'S FIRST BLOCKBUSTER (attributed); a blue ? over an
  empty cash slot on "money"; the arrow out RIGHT. (Stage 2 decides whether 3C or 3D carries the 1972 bar.)
- **Ch 4 IV · GROWING BROKE (row 4, leftward; lines 42-54; stage 3)**: A 42-43: THE CASH GAP (see "The cash gap" above):
  the month rule, FACTORY and STORES chips, blue studs out at month 0, back months later; a bigger order widens the gap
  (pays off 1B's tag THE GROWTH TRAP · CHAPTER IV: bring the tag back); B 44-45: AN ILLUSTRATIVE EXAMPLE · NOT NIKE'S
  NUMBERS: COST $10 · PRICE $15; YEAR 1: 10 blue studs out, 15 back, +5 (ONE STUD = $1,000); C 46-47: YEAR 2: 20 laid out
  in pencil, the 15 fill, 5 PUNCHED: SHORT $5,000 · STILL PROFITABLE on "short"; D 48-49: KNIGHT'S ACCOUNT · SHOE DOG; P05
  (shoeboxes: stock paid for before it sells); ≈ +83% A YEAR again; gum studs (BORROWED) fill the holes; E 50-51: 1975 ·
  THE BANK DROPS IT (a stamp) · KNIGHT'S ACCOUNT, the gum studs pulled out; NISSHO IWAI (2B's chip) fills them: BANK DEBT
  CLEARED; F 52-54: 3D/3F's bars continued: 1976 14 studs, 1977 28.7 (ONE STUD = $1 MILLION); BORROWED = PAID BACK (gum
  with a return arrow); on "piece" a piece of the sheet is cut out with a blue line; the arrow out LEFT.
- **Ch 5 V · GOING PUBLIC, AND THE JORDAN BET (row 5, rightward; lines 55-69; stage 3)**: A 55-56: DEC 2, 1980 · 2,000,000
  SHARES (IDCH; the date per the Motley Fool; no price per share: left out); 4F's cut piece = shares sold: blue studs with
  NO return arrow; B 57-59: CLASS A · CLASS B (two leather chips); 457.7 studs (ONE STUD = $1 MILLION) beside 1977's 28.7,
  ×16 on "sixteen" (AP, OCT 2, 1981); PROFIT $1.5M -> $25.9M; C 60-61: #1 IN U.S. ATHLETIC SHOES · 1980 · AP (type, no
  logos); 1983 · A RING AND SHARES · REPORTED (CNBC, SEP 5, 2018), callback of 1A/2C's $35 invoice (no share count, no
  ring drawn as a Swoosh); D 62-63: FISCAL 1984 · PROFIT ≈ −30%, −$2.2M · SEP–NOV 1984 punched as holes, ≈ 400 LAYOFFS; E
  64-66: OCT 1984 · SIGNED (THE WIDELY DOCUMENTED DATE; ONE HISTORY SAYS 1985), P06 (an Air Jordan 1, A MODERN REISSUE
  SHOWN) + APR 1985 · ON SALE (no contract value, no first-year sales); F 67-69: MYTH CHECK: THE AD SAID "BANNED" vs
  HISTORIANS: MOST LIKELY THE AIR SHIP · COMPLEX, 2017; a blue ?; the arrow out RIGHT.
- **Ch 6 VI · NIKE TODAY, AND THREE LESSONS (BUILT in stage 4, see `chapters/ch06.py`; row 6, leftward)**: the plan's
  stations were re-cut so the twelve lesson lines get two cards: A 70-72 (P07 + JUNE 2017 · 'CONSUMER DIRECT OFFENSE', the
  10-K's words; NIKE DIRECT · ITS OWN SHOPS + ITS APP; three strips of 25 studs, each = 100% of that year's NIKE Brand revenue,
  ONE STUD = 4%: FISCAL 2017 28%, 2024 44%, 2026 39% with 2024's level left in pencil); B 73-74 (a RECREATED 10-K page, R4,
  with the filing's own strategy sentence highlighted; FISCAL 2026 VS 2025 at ONE STUD = $1 BILLION · AS ON CARD 1A:
  WHOLESALE $27.5B +6%, NIKE DIRECT $17.7B −6%, the change in pencil); C 75-77 (1A's 46.4-stud sheet again: $46.4B, REVENUE ·
  YEAR ENDED MAY 31, 2026; PROFIT FY2024 5.7 vs FY2026 3.1 blue studs, −45% IN TWO YEARS; 5E's swing tag THE BET, 1984 /
  JORDAN BRAND, 7.0 of the 46.4 studs lit blue, $7.0B, ≈ 15% OF ALL SALES); D 78-79 (P08 + PHIL KNIGHT · 'OUR CHAIRMAN
  EMERITUS'; 5B's CLASS A / CLASS B chips; CLASS A STOCK = 100% as a leather strip with 79% sewn in blue: ≈ 79% · SWOOSH, LLC
  · FORMED BY KNIGHT · JUN 30, 2026; four seats, three lit: 3/4 OF THE SEATS · ELECTED BY CLASS A); E 80-83 (THREE LESSONS,
  three leather lesson tags 1 · CASH FIRST / 2 · A NAME IS EARNED / 3 · NEVER ONE SOURCE; card 4C again, punched; TIED UP ·
  MAY 31, 2026: INVENTORY $7.5B + OWED BY STORES $5.9B as gum studs = $13.4B; CASH, THEN GROWTH; SIDE BUSINESS / HOUSEHOLD);
  F 84-91 (half-card close-ups: right half lesson two, the $35 invoice + the plain ring, 1971 → 2026 · 55 YEARS, YOUR
  REPUTATION, a stitch row; left half lesson three, 1F's threads to ONITSUKA cut by the round knife, YOUR INCOME and a second
  thread to SOURCE NO. 2; then the whole card: HINDSIGHT stamped, SIMILAR BETS SANK OTHERS, the people as chips, NO LONE
  GENIUS, A TEAM; the arrow out LEFT). FOR EDUCATION ONLY · NOT INVESTMENT ADVICE on E and on both halves of F.

## The finale and the end screen

- `meta.json` `end_screen`: the last 16.0 s, from `L(92) − 0.4` to the end (`tail` set so that it is exactly 16.0 s;
  stage 1 sets it from the final timing). Line 91's `gap_after` (3.6 s) is the lift-off.
- From `ctx.t_final` the camera lifts off U6 and pulls back to the whole hide at `ctx.Z_END`, its centre at `ctx.END_AT`
  (30.5 %, 37 %): the bench work spans 6.5-54.5 % across and 17-57 % down; **the right 40 % of the frame (above and
  below) stays the plain dark walnut bench for the whole last 16 s** (YouTube's end-screen elements go there). Lines
  92-93 are spoken over it; their captions should be centred under the hide (L027's `burn_captions_end.py` method).
- BUILT in stage 4 (`chapters/finale.py`): U6 is stamped as the camera arrives (E(91) + 0.70; chapter 6 holds 6F until
  E(91) + 0.2 because A TEAM lands on the line's last word), held, then ONE lift-off zoom to `ctx.Z_END` with the hide's
  centre at `ctx.END_AT`; every card's small type fades as it begins (the chips and tags keep their leather, only their type
  fades); on "fast" 1A glows (`CardGlow`); on "pays" a blue light runs the whole seam end to end (`SeamRun`) and leaves it
  stitched; on "gap" 4A (THE CASH GAP) glows; on "trap" 1B's tag THE GROWTH TRAP glows and 1A pulses; after the last word the
  closing line (FOR EDUCATION ONLY · NOT INVESTMENT ADVICE / NOT AFFILIATED WITH NIKE, about 28 px caps) at 64.5 % and 70 %
  of the height, left of 56 %. Captions of lines 92-93 centred under the hide (`burn_captions_end.py`).

## Photos (all CC BY 2.0, `photos.json`; graded natural)

| ID | File | What | Credit | Planned use |
|---|---|---|---|---|
| P01 | nike_swoosh_store_sign | A Swoosh sign over a Nike store | hyku | ch2 C/D (the logo, only in a photo) |
| P02 | plymouth_valiant_1962 | A 1962 Plymouth Valiant (not Knight's car), cropped to the car | Hugo-90 | ch1 E (BUILT) |
| P03 | onitsuka_tiger_mexico66 | Onitsuka Tiger shoes, a modern reissue | Kazuhiro Keino | ch1 D (BUILT) |
| P04 | hayward_field_eugene | Hayward Field, Eugene | firepile | ch3 A |
| P05 | nike_stockroom_shoeboxes | A stockroom of shoeboxes | hyku | ch4 D |
| P06 | air_jordan_1_sneaker | An Air Jordan 1, a modern reissue | Mak Ting Him | ch5 E |
| P07 | nike_store_canada | A Nike store, Canada | bargainmoose | ch6 A |
| P08 | nike_world_campus_sign | The Nike World Campus street sign | jumpyjodes | ch6 E |

P09 (a building on Nike's campus) and P10 (an Onitsuka Tiger shoe) were never used: stage 4 removed them from
`photos.json` (their assets stay in `assets/photos/`). Recreations: R0 (the bench and everything drawn), R0b (the units
and explainers), R1 (the invoice), R2 (the term paper, 1C), R3 (the patent drawing, 3D), R4 (the 10-K page, 6B).
