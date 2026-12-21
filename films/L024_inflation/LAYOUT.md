# L024_inflation: the master board plan

"Inflation Explained: Why Your Money Quietly Shrinks". 16:9 long film, 1920x1080, 119 lines, 6 takes = 6 build chapters + a
finale (lines 118-119, inside take 6). Remake of `L006_inflation`; every number lives in `facts.py` (the old spec's
constants and asserts, copied verbatim, plus film-only checks). Coordinates below are the ones `scene.py` computes
(`ctx.*`); do not re-derive them. Line times: `beats.md` / `ctx.L(i)`; the chapter table with times is in `STATE.md`.

## One look, one world, one accent

- **Look: THE PENNY** (custom: `scene.LOOK`, the engine's `charcoal` finish with a navy background: grain 0.022, glow 0.16,
  vignette 0.40; the board itself is `items.Coin`). Photos graded **`natural`**. Why: the long films before this were night
  (L018), charcoal (L019), a blueprint running track (L020), a paper ledger in black and red ink (L021), a snowfield with a
  snowball and an orange accent (L022) and a 35mm film strip on a light table with a cerise accent (L023); the Shorts' looks
  (teal counter, cinder track, marble counter, pantry, 80s desk, cedar beehive, cutting mat, indigo tiles, used-car lot,
  surveyor's plat, leaded glass, slate + gold, ledgers, certificate, darkroom, plum metal, LED wall, kraft, walnut,
  concrete, gym floor, dashboard) and the old inflation Short 087 (a paper desk, a stylised note cut into slices,
  vermilion) have no metal coin, no spiral and no verdigris.
- **The world: ONE giant copper coin lying on navy velvet, seen from straight above.** A SPIRAL GROOVE (a reeded channel) is
  cut into its face from the rim at 12 o'clock to the centre. The film travels the groove INWARD and CLOCKWISE: every
  turn is smaller than the last, so the journey itself shrinks (money that quietly shrinks). Along the groove sit the
  STATIONS: dark mirror-polished fields sunk into the copper (they reflect the dark room: cool blue-black, `FIELD`), with
  a bright copper lip. Between two chapters the groove passes a HALLMARK plate (the chapter's payoff, struck into it) and a
  raised copper MEDALLION (the next chapter's numeral, title and years: CHAPTER II · A CENTURY OF PRICES · 1913–2022).
  The coin's legend runs round its rim (INFLATION EXPLAINED ✦ WHY YOUR MONEY QUIETLY SHRINKS ✦ ONE BILL = $100 ✦ DRAWN
  FOR THIS VIDEO, NOT A REAL COIN); the centre is a raised boss (the finale). The copper is turned (fine concentric lathe
  lines, broad bands) and lit by one key light (two bright and two dark lobes round the centre). Verdigris patina crusts
  the copper, denser toward the centre: the inner turns (the later chapters) are older, so the coin ages as the film goes.
  Stage 2 (21 Dec): the key light's REFLECTION is a bright radial band across the lathe lines (the turned-metal "bowtie")
  that sits a little behind the view's centre in a hold and lags the camera in a glide, so it slides across the frame on
  every move (`Coin._light`, `_spec`); the lathe lines are crisp and regular (one cut + one lit line about every 4 screen
  px; the lit ones flare only inside the band); the groove's outer wall is a bright bevel that flares in the band; the
  fields' lips are bevelled (bright top-left, dark bottom-right) with the same glint. Same render cost as stage 1.
- **The metaphor**: the penny is the smallest money there is (and the channel's name); the spiral is time; inflation is the
  patina: nobody takes the coin, time just eats what it can do.
- **Accent: VERDIGRIS** `ACCENT = (96, 212, 178)` (fills `ACCENT_FILL`, type on cream paper `ACCENT_DEEP`) = the green that
  time leaves on copper: the key figure of a line, rings, brackets, arrows, the struck accent line of each hallmark, and
  WHAT INFLATION TAKES (the hollow bills, the lost part of a bar, −$360). Plain figures are cream `INK`; notes `MUTE`;
  dashed skeletons `GHOST`. No other colour (photos keep their own colour; the copper and velvet are the board).
- **Second motif, the film's unit: ONE BILL = $100** (`items.Units`, `draw_unit`): cream generic bills (a border and an
  oval; no real design). Buying power that is gone is a HOLLOW bill (dashed verdigris edge, faint fill): the bill is still
  there, it just buys nothing ("nobody took a single bill"). Counts in `facts.py`: N_BILLS 100, KEPT_BILLS 96.4,
  LOST_BILLS 3.6. A range of a paint may end or start on a fraction (96.4): the 97th bill is cut. Kind 'cent' (a small
  copper coin) is there for ch2's 1913 dollar (100 cents -> about 3 left: `F.CENTS_KEPT` 3.1).
- **Type**: `cond` = Bebas Neue (CAPS ONLY; NO "→" "✓" "◀" glyphs: they print as boxes; use `Arrow`, "–", "TO"; "÷ × ≈ −
  – · ¢ ¼ ½ ¾ ✦" are there), `serif` = Liberation Serif (excerpts, quote slips keep lowercase). Paper slips (`Excerpt`,
  `QuoteSlip`, `NameCard`) are cream with dark ink (`PAPER_INK`); type on the fields is `INK`; type on a medallion is
  `MEDAL_INK`.
- **No map.** **No real logos or currency designs**: the coin, bills, envelope, tags and icons are generic drawings; real
  photos are the only place a brand appears (P02's gas-sign photo is cropped to its price panel). Description says so.

## Geometry (world px; a frame at zoom z shows 3840/z x 2160/z; the coin's centre is (0, 0))

- **The groove** (`items.Spiral`, `ctx.spiral`): r = R0 − 732·φ, φ clockwise from 12 o'clock (x = r·sin φ, y = −r·cos φ),
  R0 = 18,749, radial pitch 4,600, 2.66 turns. A SLOT every 4,600 px of arc (`items.SLOT`), 47 slots: ch1 stations = slots
  0-5, ch1's hallmark = 6; chapter n ≥ 2: medallion = slot 8n−9, stations 8n−8 .. 8n−3, hallmark 8n−2. The last slot (ch6's
  hallmark) is at r = 6,500; the groove then runs on into the centre boss (r < 3,600).
- **Station** = a mirror field 3800 x 1760 (`items.WIN_W/WIN_H`), UPRIGHT (never rotated), centred on its slot: content box
  **3600 x 1600** (`ctx.SW`, `ctx.SH`). `ctx.st(ch, k)` = its centre, k = 0..5 in visiting order. `ctx.frame(t, x, y)`
  frames it at zoom 0.899 with the box between 6 % and 72 % of the height (frame from `y − 937` to `y + 1466`; the 74 %
  caption line at `y + 841`): keep type between `y − 780` and `y + 780` (headers at `y − 620`, notes at `y + 640 .. 760`),
  content inside `x ± 1780`. In a hold the field's top lip is at about 3 % of the frame, its bottom at 76 %, and below it
  the copper and the groove (under the burned captions' dark band).
- Neighbouring stations are 4,600 apart along the groove and the turns 4,600 apart radially: at the station zoom no
  neighbour is in frame (checked for all 47 slots: no two fields closer than 300 px). Moves between stations follow the
  groove's curve: along the top of the coin they run left -> right, on the right side downward, along the bottom right
  -> left, on the left side upward. `ctx.along(ch, k)` = the groove's direction at a station (for the arrow out of F).
- **Signs on the groove**: hallmark plate `ctx.plate(ch)` (3400 x 1300, dark, sunk) after each chapter's F; medallion
  `ctx.medal(ch)` (3400 x 1300 oval, raised bright copper, text in the board itself) before chapters 2-6's A.
- `ctx.BOARD` = (−24,000, −24,000, 24,000, 24,000): the coin (radius 23,400; rim band from 21,200; legend on r = 21,950).
  The end screen: `ctx.Z_END` 0.0345, the coin's centre at `ctx.END_AT` = (30 %, 42 %) of the frame (camera centre
  `ctx.CAM_END`): the coin spans 9-51 % across and 4-80 % down; `ctx.P_END` = the point 60 % across.

| Ch | Slots (medallion · stations · hallmark) | Where on the coin | Lines | Medallion (facts.CHAPTERS) | Hallmark (facts.PAYOFF) |
|---|---|---|---|---|---|
| 1 | — · 0-5 · 6 | top, 12 -> 3 o'clock, r ≈ 18,700-17,600 | 1-22 | (none: frame 0 is the hook) | I · THE QUIET LOSS / THE DRAWER, ONE YEAR / −$360 · NO BILL TAKEN |
| 2 | 7 · 8-13 · 14 | right side down and along the bottom | 23-37 | II · A CENTURY OF PRICES · 1913–2022 | A 1913 DOLLAR / ≈ 3¢ OF BUYING POWER |
| 3 | 15 · 16-21 · 22 | bottom-left, up the left side | 38-55 | III · WHAT CAUSES IT · 2022–2026 | DEMAND · SUPPLY · CREDIT / + EXPECTATIONS |
| 4 | 23 · 24-29 · 30 | top again (one turn in), r ≈ 14,000-12,200 | 56-74 | IV · THE FED'S BRAKE · 2012–2026 | GOAL 2% / RATES 3¾–4% · NOV 25, 2026 |
| 5 | 31 · 32-37 · 38 | right side down, bottom, r ≈ 12,000-9,800 | 75-94 | V · WHO WINS, WHO LOSES · SEPT–NOV 2026 | REAL RETURN / ≈ RATE − INFLATION |
| 6 | 39 · 40-45 · 46 | the inner turn, top -> right -> bottom-left, r ≈ 9,400-6,500 | 95-117 | VI · WHAT YOU CAN DO · FOUR MOVES | KEEP PACE / MEASURE IT AGAINST PRICES (stage 4) |
| Finale | the centre boss, then the whole coin | | 118-119 | | |

## The camera path and the turns

Inside a chapter the camera follows the groove from field to field (4,600 px; a glide of about 0.9 s). Arrive on a
station about 0.45 s after its first line starts (`frame(L(i) + 0.45, ...)`), hold with small drifts (zoom × 1.01-1.05,
10-40 px, roll −0.25..+0.25, the light walking to each line's hero), leave about 0.1 s before its last line ends. Half-field
close-ups (`ctx.cam` or `frame(..., zoom=1.2-1.35)`) when the rest of the field is still empty (ch1 C lines 6-7, ch1 F line
18): at zoom 1.2 the field's copper lip shows at one side; that is the world, fine.
Between chapters `scene.py` owns the camera (the TURN, in the 2.0 s pause after every chapter's last line): the chapter's
LAST key is at `E(last) − 0.15`; the hallmark is struck at `E(last) + 0.30` (stamp sound, flash, small shake); the camera
holds the plate `E + 0.55 .. E + 0.85` (zoom 0.62-0.63, the plate about 42 % down, leaning 5-7 % toward the medallion),
follows the groove to the medallion and holds it `L(next) − 0.45 .. L(next) − 0.10` (zoom 0.60-0.61, leaning 3-5 % toward
the next station A) while it is struck (`items.Strike_` at
`L(next) − 0.30`); the chapter's FIRST key then lands on its station A at `L(first) + 0.55`. Chapter keys stay inside
`[L(first) − 0.3, E(last) + 0.4]`. Every chapter ENDS with a verdigris `Arrow` out of station F along the groove
(`ctx.along(ch, 5)`): the turn picks it up.

## What each chapter puts on its stations (hero items; adjust freely, keep the facts)

Station k in VISITING order. `script.json` `hero` / `typed` say what each line shows (lines 23-119 still carry stage 1's
plan). Every figure from `ctx.F` with its date and source on screen; facts land with `ctx.Land` (never a rolling number)
or as static text. Do not type what the voice says word for word (3+ words; years too).

- **Ch 1 I · THE QUIET LOSS (built, see `chapters/ch01.py`)**: A 1-2 the hook (frame 0: WHO TOOK / $360?, the drawer of 100
  bills with 3.6 hollow, −$360 BUYING POWER GONE; "single": the frame round all 100, ALL 100 STILL THERE); B 3-5 ON PAPER
  $10,000 vs WHAT IT BUYS ≈ $9,640 (one scale, the 3.6 % hatched: −$360), US PRICES +3.7%; C 6-10 INFLATION, the dashed
  envelope NO BILL, the $1 bill whose right part goes hollow ($1 NOW BUYS ≈ 96¢), the tease WHO WINS? · CHAPTER V, the price
  tags (MOST GO UP, an illustration); D 11-14 P01, BLS, ≈ 80,000 PRICES EVERY MONTH, 200+ CATEGORIES, six icons -> = CPI;
  E 15-17 the basket bar: SHELTER 36% · FOOD 14% · ENERGY 6% · EVERYTHING ELSE 44%; F 18-22 THE INDEX 324.8 -> 336.9 = +3.7%
  (AS CHECKED NOV 25, 2026), OCT 2026: NO 12-MONTH FIGURE + the BLS notice excerpt, ?, arrow out.
- **Ch 2 II · A CENTURY OF PRICES (built in stage 2, see `chapters/ch02.py`)**: A 23-24 a century timeline (close on the 1913
  end: 1913 on "go back", a $1 bill; the price line of $1 of 1913 goods draws on as the camera pulls back, ≈ $32.50, 112
  YEARS); B 25-27 the 1913 dollar as 100 copper cents (≈ 3.2% PER YEAR; all but 3.1 go hollow on "three cents": ≈ 3¢;
  −97%); C 28-29 THE GOAL 2% struck into a copper medallion, its dashed line across the 2015-2020 bars, 5 OF 6 YEARS: 2.1% OR
  LESS; D 30-31 the 2021 / 2022 bars jump through the goal line (4.7%, 8.0%); E 32-33 index plates 271.7 -> 296.3 and +9.1%
  struck into a plate, LARGEST 12-MONTH RISE SINCE NOV 1981, 40+ YEARS; F 34-37 PAY / PRICES / REAL PAY as paper price tags
  that rise 5.1 / 9.0 and sink 3.6 from the June 2021 level, ? beside PRICES, arrow out.
- **Ch 3 III · WHAT CAUSES IT (built in stage 2, see `chapters/ch03.py`)**: A 38-39 three copper medallions struck 1 · 2 · 3
  (basket, oil drop, bank) on "three engines", DEMAND / SUPPLY SHOCKS / MONEY & CREDIT on their words; B 40-42 demand (an
  illustration: buyers, a pile of bills, five crates, tags lift, bills stream toward the goods); C 43-45 P02 (PHOTO, MAY
  2011; ITS PRICE IS NOT A 2022 FIGURE), an oil drop rippling through truck / crate / basket, ENERGY +42% · GASOLINE +60%;
  D 46-48 Sept 2026 bars over the dashed June 2022 bars (ENERGY +20.4%, GASOLINE +34.2%, ALL ITEMS +3.7%, CORE (EX. FOOD,
  ENERGY) +2.6%); E 49-51 an illustration (CHEAP LOANS, bills flowing, SPENDING outruns OUTPUT) beside the FOMC excerpt
  (R2), which waits dim and lights on "Fed" (stage 3: the station now holds centred), marked from "primarily"; F 52-55 the loop (three medallions: EXPECTATIONS, WAGES UP, PRICES UP; a bead keeps
  turning), ?, arrow out.
- **Ch 4 IV · THE FED'S BRAKE (built in stage 3, see `chapters/ch04.py`)**: A 56-58 P03 the Eccles Building; a target whose
  bullseye takes 2% on "two"; CPI (chapter I) and PCE plates (PCE lights on its word), REAFFIRMED JAN 27, 2026 tagged at the
  end of a ruler from ADOPTED JAN 24, 2012; B 59-63 WHY AIM FOR 2%: 0%?, three sunk plates struck and lit in turn
  (MEASUREMENT BIAS, DEFLATION, SPACE FOR RATE CUTS, each with a small drawing), SOME ECONOMISTS DISAGREE, the St. Louis
  Fed's post; C 64-66 the key rate's target range at four dated decisions (columns with the quarter-point range on top, ?
  skeletons; MAR 2022 0–¼% -> JUL 2023 5¼–5½% -> SEPT 2024 4¾–5% -> DEC 2025 3½–3¾%; selected decisions only); D 67-68 a
  magnified ruler: the SEPT 2026 range slides up a quarter point out of DEC 2025's, +¼ POINT, 3¾–4%, AS OF NOV 25, 2026,
  HELD OCT 28, 2026, the FOMC's "Inflation remains elevated." (R3); E 69-71 the brake as three lit plates (RATES UP,
  SPENDING DOWN, INFLATION EASES with a gauge), LAG and a rear-view mirror (an illustration); F 72-74 DOUBLING TIME: 2% to
  ≈ 35 YEARS, 3.7% to ≈ 19 YEARS (simple math, not a forecast), a bill turning half hollow at each bar's end, three people
  who move apart on "same", arrow out.
- **Ch 5 V · WHO WINS, WHO LOSES (built in stage 3, see `chapters/ch05.py`)**: A 75-77 a hollow seal LOSE, CASH SAVERS;
  CASH 0% / SAVINGS 0.39% (FDIC, NOV 16, 2026) / PRICES +3.7% as columns, the gaps under the prices level hatched: BEHIND
  PRICES; B 78-81 P04 + a solid seal WIN (pays off ch1's WHO WINS?); the $2,000 payment as 20 bills, YEAR 10 ≈ $1,490 and
  YEAR 20 ≈ $1,100 with the rest hollow (AN EXAMPLE, ASSUMED: 3% INFLATION); C 82-84 a beam balance LENDER / FIXED-RATE
  BORROWER that tips the borrower's way as bills slide along the beam, the lender's bills turning partly hollow (DOLLARS
  THAT BUY LESS), two conditions; D 85-87 P05 + a cream seal IT DEPENDS; PAY +3.0% / PRICES +3.7% / REAL PAY −0.7% as paper
  tags from the Sept 2025 level (ch2 F's callback); E 88-89 the scoreboard (three rows: LOSE / WIN / IT DEPENDS); F 90-94 the
  formula lit term by term, ≈ RATE − INFLATION, chapter I's drawer: −$360 vs −$370 struck, PRICES +3.74%, $10,000 ÷ 1.0374
  ≈ $9,640, arrow out.
- **Ch 6 VI · WHAT YOU CAN DO (built in stage 4, see `chapters/ch06.py`)**: A 95-98 three drawers of 100 bills (CASH · 0%,
  AVERAGE SAVINGS · 0.39%, EXAMPLE RATE · 3.5%), laid out dim, lit on "three homes", each column on its line: 3.6 / 3.23 / 0.23
  bills hollow, −$360 / −$323 / −$23 (the last ringed on "only"), PRICES +3.74% as the yardstick; B 99-100 TWENTY YEARS (an
  example, not a forecast; ASSUMED: 3% INFLATION): two piles of 100 bills with year rails: the cash pile's bills go hollow
  year by year to ≈ $5,500, the 3.5% pile grows to 110 bills, ≈ $11,000; C 101-104 THE FOUR MOVES (four copper discs struck
  on "Four"), EDUCATION, NOT ADVICE, then move 1 (the lower half under a veil until "First"): P06, SAFE / QUICK ACCESS /
  EARNS SOMETHING, the FDIC's US AVERAGE 0.39% vs three generic banks with ?% tags (an illustration), COMPARE RATES; D 105-107
  move 2 · TIPS: P07, three columns (AT THE START, IF PRICES RISE + CPI with interest coins, IF PRICES FALL) and the floor
  AT MATURITY: THE GREATER OF THE TWO (an illustration); E 108-112 move 2 · I BONDS: a close-up on the rate (one bar:
  1.40% FIXED + the INFLATION PART; 5.51%, NOV 2026 – APR 2027), the pull-back to TRADE-OFFS ($10,000 · 12 MONTHS ·
  −3 MONTHS), a seal KEEPS PACE; F 113-117 move 3 · LONG-TERM MONEY (an illustrative line vs KEEPING PACE WITH PRICES, DROPS
  CAN LAST YEARS, NO GUARANTEE) and move 4 · YOUR RAISE VS PRICES (paper tags: RAISE +3%, PRICES +3.7%, REAL PAY −0.7%, the
  right half under a veil until "Fourth"); the arrow out on "disguise". Last key `E(117) − 0.15`.

## The finale and the end screen (built in stage 4, see `chapters/finale.py`)

Line 117's `gap_after` is **3.2 s**. From `E(117)` the camera follows the groove onto hallmark plate VI, struck at
`E(117) + 0.30` (KEEP PACE / MEASURE IT AGAINST PRICES; `finale.py` moves the strike from `ctx.t_final` so it falls as in
every turn), holds it `E + 0.55 .. E + 0.85` (zoom 0.62-0.63), then lifts off in ONE zoom about a fixed point (log zoom,
smoothstep, 16 keys) to the WHOLE COIN at `ctx.Z_END` 0.0345, its centre at 30 % across / 42 % down (it spans 9-51 % across,
4-80 % down), reached at `L(118) − 0.45`. The end screen is the last 16 s, from `L(118) − 0.4` (`meta.json` `end_screen`):
**from then on nothing enters the right 40 % of the frame** (plain navy velvet: YouTube's end-screen elements go there).
Line 118: a dashed verdigris ring draws round the whole coin on "never" (it is all still there); line 119: on "takes" a
wedge of the coin's face (3.6 %: the drawer's year, `F.FINALE_SHARE`) turns hollow like the bills; just after "do" −$360 is
struck into the centre boss (`items.BossMark`, the film's one boom). Then a slow 1.5 % push-in about the coin's centre to
the last frame (its right edge stays left of 56 %; the ring left of 60 %), `film.fade_out` 0.6.

## Photos (`photos.json`; all CC BY 2.0, graded natural; credits go in the description automatically)

| Id | What | Creator | Planned use |
|---|---|---|---|
| P01 | A supermarket aisle with price signs (the basket) | rutlo | ch1 D (used) |
| P02 | A gas station price sign, photo of May 5, 2011 (stage 2 cropped it to the regular-gasoline price panel: no brand panel; labelled PHOTO, MAY 2011) | Tate Nations | ch3 C (used) |
| P03 | The Federal Reserve's Eccles Building | pedrik | ch4 A (used) |
| P04 | House keys on dollar bills | Images_of_Money | ch5 B (used) |
| P05 | A construction worker (unnamed; label as an illustrative photo) | runneralan2004 | ch5 D (used; AN ILLUSTRATIVE PHOTO) |
| P06 | A piggy bank and coins | Images_of_Money | ch6 C (used; PHOTO: A PIGGY BANK) |
| P07 | The US Treasury Building | Supermac1961 | ch6 D (used) |
| P08 | US $100 bills (a photo) | Ervins Strauhmanis | not used (removed from photos.json in stage 4) |
| P09 | A shopping basket of groceries in an aisle | qmnonic | not used (removed from photos.json in stage 4) |
| P10 | An apartment building (shelter) | Jason Pratt | not used (removed from photos.json in stage 4) |

Photos a chapter does not use drop out of the credits. Recreations: R0 (the coin and the world), R0b (bills), R0c
(envelope, price tags, icons, medallions, cents), R1 (the BLS notice excerpt), R2 (ch3 E's FOMC statement excerpt), R3 (ch4 D's FOMC Sept 16, 2026 slip), R4 (ch6's drawings and the finale).
