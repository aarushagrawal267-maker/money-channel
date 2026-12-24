# L026_rent_vs_buy: the master board plan

"Rent vs Buy a Home: The Full Math Nobody Shows You". 16:9 long film, 1920x1080, 108 lines, 6 takes = 6 build chapters +
a finale (lines 107-108, inside take 6). Remake of `L009_rent_vs_buy`; every number lives in `facts.py` (the old spec's
constants, model and asserts, copied verbatim, plus film-only checks). Coordinates below are the ones `scene.py` computes
(`ctx.*`); do not re-derive them. Line times: `beats.md` / `ctx.L(i)`; the chapter table with times is in `STATE.md`.

## One look, one world, one accent

- **Look: THE QUILT UNDER THE LAMP** (custom: `scene.LOOK`, the engine's `paper` finish turned into a warm lamp in a dark
  room: grade (1.03, 1.0, 0.95), grain 0.022, glow 0.10, vignette 0.62, dim = warm near-black (34, 24, 16); the board is
  `items.Quilt`; the engine's tiled board is removed). Photos graded **`natural`**. Why: the long films before this were
  night (L018), charcoal (L019), a blueprint running track (L020), a paper ledger (L021), a snowfield (L022), a 35mm film
  strip on a light table (L023), a giant copper penny (L024) and a green circuit board (L025); no Short is a quilt or any
  fabric (teal counter, cinder track, marble counter, pantry, 80s desk, beehive, cutting mat, indigo tiles, car lot, plat,
  leaded glass, time clocks, pegboard, baker's bench, drywall, cloakroom, timber yard, office facade, scoreboard, railway,
  organ loft, stockroom, neon map, slate, ledgers, certificate, darkroom, plum metal, LED wall, kraft, walnut, concrete,
  gym floor, dashboard).
- **The world: ONE heirloom patchwork quilt seen from straight above**, lying on dark oak floorboards, lit by one warm
  lamp (the spotlight; the patchwork around the lit block falls into warm shadow): indigo, chambray, oatmeal, terracotta
  and dusty ochre cotton patches (solids, calico prints, ticking stripes, gingham, polka dots, half-square triangles,
  four-patches), seams, the batting's puff and hand-quilting stitches; an indigo binding round the edge and a sewn-in
  maker's label (the legend: RENT VS BUY · THE FULL MATH / ONE BUTTON = $1,000 · AN EXAMPLE WITH STATED ASSUMPTIONS, NOT
  ADVICE · DRAWN FOR THIS VIDEO). The texture is one 4096 px image for 8192 world px that wraps (`items.quilt_tex()`,
  16 x 16 patches of 512 world px), tiled with `drawImageRect`.
- **The metaphor**: a home is built up over years like a quilt; two households on ONE street (the same quilt) over 30
  years; the months and years are patches and stitches. The path through the whole film is **ONE MARIGOLD THREAD**: a
  faint chalk line (a quilter's marking) ahead of the camera, **sewn in marigold running stitches behind it**, with a
  silver needle leading it while the camera glides (`Quilt.lit_s(t)`: the camera's progress along the path, sampled from
  the camera path; nothing to key by hand). At the end the whole quilt is sewn: the journey of thirty years.
- **Stations = MUSLIN BLOCKS**: plain cream muslin blocks pieced into the quilt (3800 x 1760; content box 3600 x 1600), a
  faint quilted crosshatch, an inset stitch line, four cornerstones (terracotta / indigo). Dark ink type on them.
- **Accent: MARIGOLD** `ACCENT = (232, 156, 24)` (type on muslin `ACCENT_DEEP = (180, 104, 0)`, highlights `ACCENT_HI`) =
  the thread: the key figure of a line, rings (thread loops), marks, arrows, stitch runs, what a line reveals. Plain type
  is `INK` (dark navy-charcoal); notes `MUTE` (warm grey-brown); chalk skeletons and unlit things `GHOST`.
- **The two households have their own fabric**: **THE RENTER = INDIGO** `(44, 70, 132)`, **THE BUYER = TERRACOTTA**
  `(176, 80, 50)`. Money that is gone for good is grey cotton `GONE`. No other colour (photos keep their own).
- **Second motif, the film's unit: ONE BUTTON = $1,000** (`items.ButtonGrid`, `draw_button`): sewing buttons with a cross
  of thread. Styles: 'renter' (indigo), 'buyer' (terracotta), 'horn' (neutral cash), 'lit' (marigold), 'dim', 'missing'
  (an empty pressed ring with four thread holes and a cut thread end = MONEY GONE), 'ghost' (a chalk ring waiting). A
  range may end on a fraction (97.04: the 98th button is cut to a sliver). Ch1 F: $97,037 = 97 buttons (84.4 terracotta +
  12.7 missing for the buyer; 97 indigo for the renter). Planned: ch3 interest 24.5 missing vs principal 3.2 terracotta,
  the lost return 5.8 missing; ch4 the fees 13 + 29 = 42 missing; ch5 the leads (43, 41, 126); ch6 F the 43 of question 1.
  Monthly amounts ($2,309, $316 ...) are **fabric strips** on one honest scale (`items.Strip`), years are **stitches**
  (`items.StitchRun`: one stitch = one year, or one payment).
- **Houses**: the two households are classic quilt HOUSE BLOCKS (`items.House`: roof, chimney, wall in the household's
  fabric with a small print, windows that glow marigold when lit, a door; the buyer's has a brass key).
- **Type**: `cond` = Bebas Neue (CAPS ONLY; it HAS "≈ − – · ¢ × ÷ $ %"; NO "✓ →": use `items.Check`, `Arrow`), `serif`
  = Liberation Serif. Paper patches (`Patch`) are off-white with a stitched border.
- **No brand logos**: Zillow, Freddie Mac, NAR, ATTOM, NerdWallet, Redfin, Clever, the IRS are named in plain type only.
  The FOR SALE sign photo (P05) is cropped so no agency name shows.

## Geometry (world px; a frame at zoom z shows 3840/z x 2160/z; station 1A = (0, 0))

- Rows: chapter n at `y = (n - 1) * 2700`. Columns: `x = c * 5400`, c = 0..5. **Odd chapters travel RIGHT** along their
  row (A at column 0), **even chapters LEFT** (A at column 5): `ctx.st(ch, k)`. Neighbouring blocks are 5400 apart along
  a row (1600 px of patchwork between them, where the thread shows) and 2700 apart between rows (940 px): at the station
  zoom (0.899) no neighbour is in frame.
- `ctx.frame(t, x, y)` frames a station at zoom 0.899 with its content box between 6 % and 72 % of the height: the frame
  runs from `y - 937` to `y + 1466`; the 74 % caption line is at `y + 841`. Keep type between `y - 780` and `y + 780`
  (headers at `y - 620`, notes at `y + 640 .. 760`), content inside `x ± 1780`. Below the block (under the burned
  captions) the frame shows the patchwork.
- **Label columns**: `X_LEFT = -5400`, `X_RIGHT = 32,400`. Chapter n's **U label** (`ctx.ulabel(n)`, 3400 x 1500 linen
  with a double stitched border, its payoff embroidered at the chapter's end) sits at the END of its row; chapter n+1's
  **J label** (`ctx.jlabel(n + 1)`: numeral, title, dates) sits right UNDER it, at the START of the next row (2700 lower).
  Left column: J1, U2, J3, U4, J5, U6; right column: U1, J2, U3, J4, U5, J6. The thread: J1 -> along row 1 -> U1 -> down
  to J2 -> along row 2 (leftward) -> U2 -> down to J3 -> ... -> U6.
- `ctx.BOARD` = (-9,900, -3,480, 36,900, 16,980) (46,800 x 20,460: margins of 2,800 / 2,600 px so the turn holds never
  see the quilt's edge). The end screen: `ctx.Z_END` 0.0394, the quilt's centre at `ctx.END_AT` = (30.5 %, 37 %) of the
  frame (camera centre `ctx.CAM_END`): the quilt spans about 6.5-54.5 % across and 18-56 % down; the right 40 % is plain
  floorboards.

| Ch | Row (y) | Direction | Lines | J label (facts.CHAPTERS) | U label payoff (facts.PAYOFF) |
|---|---|---|---|---|---|
| 1 | 0 | right (x 0 -> 27,000) | 1-20 | I · TWO HOMES, ONE STREET · OCT 2026 PRICES · NOV 19, 2026 RATE (lit from frame 0, left of 1A) | I · DAY ONE / THE BUYER PAYS $97K / THE RENTER INVESTS $97K |
| 2 | 2,700 | left | 21-35 | II · THE MONTHLY BILL · YEAR ONE | II · EVERY MONTH / $3,191 VS $2,243 / +$948 A MONTH TO OWN |
| 3 | 5,400 | right | 36-53 | III · GONE OR KEPT · YEAR ONE | III · GONE FOR GOOD, A MONTH / $2,351 VS $2,243 / IF PRICES RISE 3% A YEAR |
| 4 | 8,100 | left | 54-71 | IV · IN AND OUT · THE FEES · THE RULES | IV · THE FEES / FEES COME FIRST / $42K IF SOLD IN YEAR 5 |
| 5 | 10,800 | right | 72-85 | V · THIRTY YEARS · THE RACE, YEAR BY YEAR | V · THIRTY YEARS / LINES CROSS ≈ YEAR 20 / ONLY IF THE RENTER INVESTS |
| 6 | 13,500 | left | 86-106 | VI · CHANGE ONE NUMBER · AND FIVE QUESTIONS | VI · IT DEPENDS / PRICE ÷ RENT · HOW LONG YOU STAY / AND INVESTING THE GAP |
| Finale | the whole quilt | | 107-108 | | |

(Payoffs and titles live in `facts.py`; a later stage may reword them in its own block, keeping every figure asserted.
Rule 5 trap: U6's payoff must not repeat line 108 "Run your own numbers" while it is spoken.)

## The camera path and the turns

Inside a chapter the camera follows the thread from block to block (5400 px, horizontal: right in odd chapters, left in
even ones; a glide of about 1.0 s; the needle leads, the stitches appear behind). Arrive on a station about 0.45 s after
its first line starts (`frame(L(i) + 0.45, ...)`), hold with small drifts (zoom x 1.01-1.04, 10-40 px, roll -0.2..+0.1,
the lamp walking to each line's hero), leave about 0.1 s before its last line ends. Half-block close-ups
(`frame(..., zoom=1.2-1.4)`) only when half the block would be empty. Between chapters `scene.py` owns the camera (the
TURN, in the 2.4 s pause after every chapter's last line): the chapter's LAST key is at `E(last) - 0.15`; the payoff is
embroidered into its U label at `E(last) + 0.30` (`LabelMark` + `Tack`: a needle runs across in 0.3 s, the words appear behind it,
a soft stamp, a small shake); the camera holds the label `E + 0.55 .. E + 1.10` (zoom 0.62-0.63, the label about 40 %
down, leaning 4-6 % down the thread toward the J label), follows the thread DOWN to the next J label and holds it
`L(next) - 0.45 .. L(next) - 0.10` (zoom 0.60-0.61, no lean: station A is 5,400 px away) while its numeral is re-stitched
in marigold and a knot is tied (`LabelLit` at `L(next) - 0.30`); the chapter's FIRST key then lands on its station A at
`L(first) + 0.45 .. 0.55`. Chapter keys stay inside `[L(first) - 0.3, E(last) + 0.4]`. Every chapter ENDS with a
marigold `Arrow` out of station F along the thread (`ctx.along(ch)`: (1, 0) right in odd chapters, (-1, 0) left in even).

## What each chapter puts on its stations (hero items; adjust freely, keep the facts)

Station k in VISITING order. `script.json` `hero` / `typed` say what each line shows (lines 21-108 carry stage 1's plan).
Every figure from `ctx.F` with its date and source on screen; facts land with `ctx.Land` (never a rolling number) or as
static text. Do not type what the voice says word for word (3+ words; years too). Vary the station types (stage 1 used:
a hook with year stitches, two house blocks on a street, photo + figures, a price strip split in two + rate strips, a tape
measure, two button grids).

- **Ch 1 I · TWO HOMES, ONE STREET (BUILT in stage 1, see `chapters/ch01.py`)**: A 1-5 the hook (frame 0: 5 YEARS / OR
  20?, two terracotta house blocks with $421,900 MEDIAN PRICE · OCT 2026 and $322,992 12 × A YEAR'S RENT, each over a run of
  chalked year stitches on one scale; 20 sewn on "twenty", 5 on "five"; a thread loop round the prices + THE BIGGEST NUMBER ·
  CHAPTER VI on "biggest"; the sources row on "sourced"); B 6-7 THE RENTER (indigo) and THE BUYER (terracotta) house blocks on
  one street strip, RENTS / BUYS (+ the key), the 30-year ruler, NET WORTH IN YEAR 30 ?; C 8-11 P01 + $421,900 (NAR, OCT 2026,
  HALF SOLD FOR MORE, HALF FOR LESS) and $2,243 A MONTH (Zillow, +3.2%), two small houses joined by ≈; D 12-15 THE PRICE as a
  strip: 20% DOWN $84,380 (terracotta) + THE LOAN $337,520 30-YEAR FIXED; 7.28% Freddie Mac Nov 19, 2026 and the NOV 2025
  6.26% strip; E 16-17 P03 + a 0-6 % tape measure: 2 %-5 % USUALLY (Redfin), the 3% pin (ASSUMPTION), $12,657; F 18-20 two
  button grids: the buyer's 97 (84.4 terracotta + 12.7 missing) and the renter's 97 (indigo, INVESTED · 6% A YEAR, ASSUMED),
  $84,380 + $12,657 = $97,037, EACH MONTH?, the arrow out right.
- **Ch 2 II · THE MONTHLY BILL (row 2, leftward; lines 21-35; BUILT in stage 2: see `chapters/ch02.py` and STATE.md, which
  differ in detail from this plan: E is 31-33, F is 34-35)**: build the owner's monthly bill as a **strip-pieced bar**
  (a quilt strip set: four fabric strips sewn into one, lengths on ONE scale: $2,309 / $316 / $214 / $352 = $3,191) against the
  renter's single indigo strip $2,243. A 21-23: the mortgage strip (terracotta) $2,309 A MONTH lands, PRINCIPAL + INTEREST,
  FIXED · 360 PAYMENTS (a 30 x 12 grid of tiny stitches), NO PMI (20% DOWN) · NO MORTGAGE-INTEREST DEDUCTION · ASSUMPTIONS; B
  24-26: three chalk strips wait (TAX · INSURANCE · REPAIRS); 0.9% of value a year (ATTOM, 2025 analysis, Apr 9, 2026) ->
  +$316; C 27-28: P04 (snowy houses) + $2,564 YEARLY (NerdWallet, early 2026) ÷ 12 -> +$214; D 29-30: REPAIRS 1% OF VALUE,
  YEARLY (a rule of thumb, not data) -> +$352; E 31-32: the four strips sewn into one bar $3,191 next to the renter's $2,243
  (one scale); F 33-35: the gap +$948 a month in marigold, × 12 = $11,376 a year (`F.GAP_Y_S`), and on "isn't a cost" the
  principal part of the payment glints (month 1: interest vs principal from `F.AMORT[0]`, assert it in a stage-2 block);
  arrow out LEFT.
- **Ch 3 III · GONE OR KEPT (row 3, rightward; lines 36-53; BUILT in stage 2: see `chapters/ch03.py` and STATE.md: A is 36-39,
  B 40-41, C 42-43, D 44-45, E 46-49, F 50-53)**: A 36: one payment as a patch split by a seam: INTEREST
  (grey: gone) | PRINCIPAL (terracotta: kept) (`F.AMORT[0]`); B 37-40: YEAR ONE as 12 month-patches, each split, $27,712 paid,
  $24,465 interest (grey), $3,248 principal ≈ 12%; then 30 year-patches with the split moving year by year (sums of
  `F.AMORT`), YEAR 21 marked where principal overtakes interest (`F.CROSS_YEAR_S`); C 41-43: 3.2 terracotta buttons sewn
  into the buyer's house (EQUITY · KEPT); GONE: interest, tax, insurance, repairs as four grey strips with their year-one
  totals (assert them), UNRECOVERABLE; D 44-45: day one's 97 buttons (1F's callback) × 6% -> 5.8 missing: LOST RETURN $5,822
  (ASSUMPTION); E 46-47: GONE A MONTH $3,406 (grey) vs RENT $2,243 (indigo, gone too); F 48-53: the house's value strip grows
  +3% ($12,657 a year, $1,055 a month, ASSUMPTION) next to ACTUAL +0.4% (NAR, all homes, OCT 2025 -> OCT 2026); $3,406 −
  $1,055 = $2,351 vs $2,243 (two near-equal strips): CLOSE; then two doors IN / OUT with "?"; arrow out RIGHT. (Line 48-53 is
  6 lines: split F's beats with a half-block close-up, or move 48 into E.)
- **Ch 4 IV · IN AND OUT (row 4, leftward; lines 54-71; BUILT in stage 3: see `chapters/ch04.py` and STATE.md, which differ
  in detail from this plan: A is two PATCH DOORS (the home as 100 patches, the fees cut out), D adds the equity wedge and
  rent bars, F the home's profit against the IRS limits)**: A 54-56: IN 3% ($12,657) vs OUT 6% as two strips on one scale;
  Clever's 5.46% agent fees (2026 edition) inside the 6% (ASSUMPTION: agents + other costs); B 57-58: P05 (the FOR SALE sign)
  + YEAR 5 value $489K (+3% a year: five stitches) -> 6% = $29K (29 missing buttons); C 59-60: $13K + $29K = $42K (a grid of
  42 missing buttons): TO WIN BACK; D 61-63: how the buyer catches up: PRICES RISE · LOAN SHRINKS sew buttons back; the rent
  strip grows +3% a year while the $2,309 strip stays fixed (30 small year strips); FEES FIRST · SLOWLY; E 64-66: THE RULES (a
  sampler of rules laid out dark, each lit on its line): whoever spends less invests the difference at 6%; everything +3% a
  year; NOT A FORECAST; F 67-71: cashing out: 15% on the renter's gains (IRS TOPIC 409); 6% to sell; the married couple's
  $500,000 exclusion (TOPIC 701): the home-gain line under the $500,000 limit until YEAR 29, the single $250,000 limit passed
  in YEAR 19 -> break-even YEAR 22 (`F.Y_SINGLE_S`, `F.BE_SINGLE_S`); arrow out LEFT on "race".
- **Ch 5 V · THIRTY YEARS (row 5, rightward; lines 72-85; BUILT in stage 3: see `chapters/ch05.py` and STATE.md: the race is
  ONE chart sewn across the row, year j at x = 720 j (year 0 at 5A, year 30 at 5E), the renter's thread kept LEVEL and the
  buyer's at the true gap (6 world px = $1,000); A also shows day one as two button grids, F two pockets)**: the payoff chapter. Suggested: **the race as ONE long chart
  across the whole row** (years along x: each block about 6 years, the two net-worth threads (indigo renter, terracotta
  buyer, from `F.NW`) sewn year by year as the camera travels, the gaps between blocks bridged by the threads stitched over
  the patchwork); or one chart per block. A 72-74: NET WORTH IF BOTH CASHED OUT · THIS FILM'S MODEL; YEAR 0: renter $97K,
  buyer $59K (the house sold at once); B 75-76: YEAR 5 renter +$43K, YEAR 10 +$41K (a marigold bracket = the gap); C 77-78:
  the gap shrinks (rent rising, the payment fixed, more principal, value growing); D 79-80: ≈ YEAR 20 the threads cross (a
  marigold cross-stitch X); YEAR 20: rent $3,933 > owning $3,855 a month (`F.ROWS[20]`, assert the rounding); E 81-82: YEAR 30:
  BUYER +$126K, $1.03M vs $908K (pays off 1B's NET WORTH IN YEAR 30 ?); F 83-85: ONLY IF INVESTED (the renter's buttons
  unpicked as an illustration, labelled), FORCED SAVING (the principal); "?"; arrow out RIGHT.
- **Ch 6 VI · CHANGE ONE NUMBER (row 6, leftward; lines 86-106; BUILT in stage 4: see `chapters/ch06.py` and STATE.md: A is 86-87,
  B 88-90, C 91-94 (Zillow's national estimate, this model at its value and the cities on ONE tape of years with pins), D
  95-98 (three sewing-machine dials, the range 3 -> 30+, two houses at its ends), E 99-104 (the five questions as one sampler),
  F 105-106 (P07 / P06 with two houses: what the math leaves out); the plan below differs in detail)**: A 86-87: PRICE ÷ (RENT × 12): $421,900 ÷ $26,916 = 15.7,
  shown as the price strip measured in 15.7 "year of rent" patches; B 88-90: the same rent, the price changes: rows 10× / 12× /
  14× / 15.7× (THIS EXAMPLE) / 18× with their break-even stitch runs (3 / 5 / 10 / ≈ 20 / NOT WITHIN 30): frame 0's picture
  again (callback); C 91-93: ZILLOW · JUN 4, 2026: US ≈ 6 YEARS (ITS ASSUMPTIONS ARE NOT GIVEN), ZHVI $364,812 (OCT 2026, INCL.
  CONDOS) -> THIS MODEL ≈ 9 YEARS; D 94: COLUMBUS, OH 4.1 · SAN DIEGO 23.3 · SAN FRANCISCO, SAN JOSE, NEW ORLEANS: NEVER (within
  30) as stitch runs on one scale; E 95-98: the other dials (RATE 6% -> 9; PRICES +4% -> 10; +2% -> 30; RETURNS 5% -> 14; 7% ->
  RENTER AHEAD 30+: `F.DIALS`), the range 3 -> 30+, P06 (an apartment building) under "anyone who says..." (do not type the
  quote); F 99-106: FIVE QUESTIONS as a sampler with five rows laid out dark, each lit on its line (`F.CHECKS`; question 1 with
  −$43K IN YEAR 5), then the two house blocks again: OWNING · STABILITY · CONTROL / RENTING · FLEXIBILITY · NO ROOF BILLS;
  arrow out LEFT to U6. (F has 8 lines: use half-block close-ups, or move the questions' first two into E.)

## The finale and the end screen (BUILT in stage 4: `chapters/finale.py`; see STATE.md "Done (stage 4)")

Line 106's `gap_after` is **3.2 s**. From `E(106)` the camera follows the thread onto U6 (left column, y = 13,500),
embroidered at `E(106) + 0.30` (move `ctx.marks[6]` there as L024 / L025's finales did), holds it, then lifts off in ONE
zoom about a fixed point to the WHOLE QUILT at `ctx.Z_END` 0.0394, its centre at 30.5 % across / 37 % down (it spans about
6.5-54.5 % across, 18-56 % down), reached at `L(107) - 0.45`. The end screen is the last 16 s, from `L(107) - 0.4`
(`meta.json` `end_screen`): **from then on nothing enters the right 40 % of the frame** (plain floorboards: YouTube's
end-screen elements go there). Ideas: the whole thread sewn (it already is: the camera has travelled it all); the two house
blocks of 1B lit; a last needle run along the whole thread under line 107; after the last word a closing line under the quilt
(about 28 px caps; e.g. AN EXAMPLE, NOT ADVICE · YOUR CITY, YOUR STAY, YOUR NUMBERS; rule 5: not "run your own numbers"). A slow
push-in to the last frame (the quilt's right edge stays left of 56 %), `film.fade_out` 0.6. The placeholder in `scene.py`
does the lift-off and the hold already.

## Photos (`photos.json`; credits go in the description automatically; unused photos drop out)

| Id | What | Creator · licence | Planned use |
|---|---|---|---|
| P01 | A brick single-family house (illustrative) | LincolnSquareInsider · CC BY 2.0 | ch1 C (used) |
| P02 | A street of single-family homes, Cedar Park, Texas | rutlo · CC BY 2.0 | ch2 E or ch5 (the street) |
| P03 | House keys on dollar bills | Images_of_Money · CC BY 2.0 | ch1 E (used) |
| P04 | Single-family homes in snow, Hartford, Vermont | NNECAPA · CC BY 2.0 | ch2 C (insurance; used) |
| P05 | A FOR SALE sign (cropped: no agency name) | Diana Parkhouse · CC BY 2.0 | ch4 B (selling in year 5; used) |
| P06 | A brick apartment building | Jason Pratt · CC BY 2.0 | ch6 F (renting: flexibility; used) |
| P07 | Row houses, Logan Circle, Washington DC | Elvert Barnes · CC BY 2.0 | ch6 F (owning: stability, control; used) |
| P08 | US $100 bills | Ervins Strauhmanis · CC BY 2.0 | ch3 D (the lost return; used) |

All eight come from `assets/photos/` (earlier videos; credit files checked). Openverse searches (Columbus / San Diego
skylines) timed out on 429s in stage 1: the cities are type. Recreations (`photos.json` `recreations`): R0 (the quilt and
its blocks, labels, thread), R0b (the buttons), R0c (house blocks, fabric strips, stitch runs, the tape measure). No
document is recreated; R1 (stage 2: chapters II-III), R2 (stage 3: chapters IV-V) and R3 (stage 4: chapter VI and the
finale) list the drawn explainers. P02 (the Texas street) is not used: it drops out of the credits.
