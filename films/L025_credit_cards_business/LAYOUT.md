# L025_credit_cards_business: the master board plan

"How Credit Card Companies Really Make Money". 16:9 long film, 1920x1080, 109 lines, 6 takes = 6 build chapters + a
finale (lines 108-109, inside take 6). Remake of `L004_credit_cards_business`; every number lives in `facts.py` (the old
spec's constants and asserts, copied verbatim, plus film-only checks). Coordinates below are the ones `scene.py` computes
(`ctx.*`); do not re-derive them. Line times: `beats.md` / `ctx.L(i)`; the chapter table with times is in `STATE.md`.

## One look, one world, one accent

- **Look: THE PAYMENT CIRCUIT** (custom: `scene.LOOK`, the engine's `charcoal` finish over a dark bench mat: grain 0.02,
  glow 0.20, vignette 0.38; the board itself is `items.Circuit`; the engine's tiled board is removed). Photos graded
  **`natural`**. Why: the long films before this were night (L018), charcoal (L019), a blueprint running track (L020), a
  paper ledger (L021), a snowfield (L022), a 35mm film strip on a light table (L023) and a giant copper penny on velvet
  (L024); no Short has a circuit board (teal counter, cinder track, marble counter, pantry, 80s desk, beehive, cutting
  mat, indigo tiles, car lot, plat, leaded glass, time clocks, pegboard, baker's bench, drywall, cloakroom, timber yard,
  slate, ledgers, certificate, darkroom, plum metal, LED wall, kraft, walnut, concrete, gym floor, dashboard).
- **The world: ONE giant printed circuit board seen from straight above**, lying on a dark bench mat: green solder mask,
  copper traces under it (single routes and parallel groups with 45-degree bends), tinned and tented vias, small parts
  (resistors, capacitors, SOIC / QFN chips) with white silkscreen outlines and labels, gold test points, mounting holes in
  the corners, gold edge fingers along the bottom edge, a silkscreen legend (HOW CREDIT CARD COMPANIES REALLY MAKE MONEY ·
  ONE PAD = $1 BILLION · DRAWN FOR THIS VIDEO, NOT A REAL BOARD). The texture is one 4096 px image for 8192 world px that
  wraps (`items.pcb_tex()`), tiled with `drawImageRect`.
- **The metaphor**: a card payment IS a circuit: five parts on one board (you, your bank, the network, the store, the
  store's bank) wired by traces; the network "runs the rails". The money's path through the whole film is the **BUS**: a
  bundle of five traces that runs as a meander down column 1, up column 2, ... through every station. **The bus lights up
  SIGNAL BLUE behind the camera** (`Circuit.lit_s(t)`: the camera's progress along the bus, sampled from the camera path;
  nothing to key by hand) and a bright pulse rides with the camera on every glide. At the end the whole meander glows: the
  journey of one tap.
- **Stations = ZONES**: calm dark copper pours under the mask (3800 x 1760; content box 3600 x 1600), a white silkscreen
  outline with heavy corner marks, two gold fiducials just outside two corners, and a gold connector (five pads) where the
  bus enters (top) and leaves (bottom); its pads glow blue once the signal has passed.
- **Accent: SIGNAL BLUE** `ACCENT = (74, 198, 255)` (fills `ACCENT_FILL`, type on paper `ACCENT_DEEP`) = a lit status LED:
  the money's path, the key figure of a line, rings, marks, arrows, what a line reveals. Plain type is silkscreen white
  `INK`; notes `MUTE` (pale green-grey); dashed skeletons and unlit parts `GHOST`. Gold is the board's own metal (pads,
  fingers, the card chip) and the unit; no other colour (photos keep their own).
- **Second motif, the film's unit: ONE GOLD PAD = $1 BILLION** (`items.PadGrid`, `draw_pad`): gold SMD pads. Styles:
  'gold', 'lit' (blue: the key pads), 'dim', 'ghost' (a dashed slot waiting), 'hollow' (dashed blue: money that went
  ELSEWHERE, e.g. rewards paid out of swipe fees). A range may end on a fraction (31.3 pads: the 32nd is 0.3 gold).
  Ch1 A: $160B = 160 pads (20 x 8), +$31.3B fees = 31.3 pads. Planned: ch3 Visa $45.9B -> $23.5B profit; ch4 $160B
  again, $105B -> $160B; ch4 fees 17.0 / 8.7 / 5.6; ch5 rewards 47.5 of 191.3, Capital One 9.0 of 13.9 (hollow), tiers
  18.5 / 16.6 / 5.0 / 2.9, $15B; ch6 Capital One 28.2 -> 3.3. Trillions ($1.29T, $3.6T, $15.3T) are type, not pads.
  Small money (the $100 tap, the $2.20 fee) is a gold bar (`MoneyBar`) or gold beads on a trace (`Wire(gold=n)`).
- **Parts**: the five parties are IC chips (`PartChip`: dark package, tin pins, the name etched white, a pin-1 LED that
  glows blue when the chip is lit); messages run along traces as blue beads, money as gold pads (`Wire`).
- **Type**: `cond` = Bebas Neue (CAPS ONLY; it HAS "≠ ≈ − – · ¢ × ÷ $ %"; NO "✓ →": use `items.Check`, `Arrow`), `serif`
  = Liberation Serif (the 10-K excerpt keeps lowercase). Paper (`Slip`, `Excerpt`) is off-white with dark ink.
- **No real logos or card designs**: cards are generic (`PayCard`: chip, contactless mark, dots, no number, no brand).
  Visa and Capital One are named only as the sources of their own filed figures. Photos are the only place a brand
  appears (P03 Visa HQ, P06 a Costco sign).

## Geometry (world px; a frame at zoom z shows 3840/z x 2160/z; station 1A = (0, 0))

- Columns: chapter n at `x = (n - 1) * 5200`. Rows: `y = r * 2700`, r = 0..5. **Odd chapters travel DOWN** their column
  (A at row 0), **even chapters UP** (A at row 5): `ctx.st(ch, k)`. Neighbouring zones are 2700 apart vertically (940 px
  of board between them, where the bus runs) and 5200 apart horizontally (1400 px): at the station zoom (0.899) no
  neighbour is in frame.
- `ctx.frame(t, x, y)` frames a station at zoom 0.899 with its content box between 6 % and 72 % of the height: the frame
  runs from `y - 937` to `y + 1466`; the 74 % caption line is at `y + 841`. Keep type between `y - 780` and `y + 780`
  (headers at `y - 620`, notes at `y + 640 .. 760`), content inside `x ± 1780`. Below the zone (under the burned captions)
  the frame shows the bus and its connector.
- **Turn rows**: `Y_TOP = -2700`, `Y_BOT = 16,200`. Chapter n's **U chip** (`ctx.uchip(n)`, 3400 x 1300 with pins) sits at
  the END of its column (bottom for odd n, top for even n); chapter n's **J section header** (`ctx.jsec(n)`) at the START
  of its column (J1 above 1A). The bus: J1 -> down col 1 -> U1 -> J2 -> up col 2 -> U2 -> J3 -> ... -> U6 (top of col 6).
- `ctx.BOARD` = (-4,700, -5,950, 30,700, 19,450) (35,400 x 25,400: margins of 2,800 / 2,600 px so the turn holds never
  see the board's edge, its corner mounting holes, the edge fingers or the legend). The end screen: `ctx.Z_END` 0.0535,
  the board's centre at `ctx.END_AT` = (30.5 %, 39 %) of the frame (camera centre `ctx.CAM_END`): the board spans about
  6-55 % across and 7-71 % down; the right 40 % is plain bench mat.

| Ch | Column (x) | Direction | Lines | J header (facts.CHAPTERS) | U chip payoff (facts.PAYOFF) |
|---|---|---|---|---|---|
| 1 | 0 | down (rows 0 -> 5) | 1-20 | I · ONE TAP · FIVE PARTIES (lit from frame 0, above 1A) | I · ONE TAP / NETWORK: THE RAILS / YOUR BANK: THE LOAN |
| 2 | 5,200 | up | 21-37 | II · THE SWIPE FEE · RATES OF OCT 24, 2026 | $2.20 OF EVERY $100 / PAID BY THE STORE, IN YOUR PRICES |
| 3 | 10,400 | down | 38-50 | III · THE NETWORK'S SLICE · VISA · FISCAL 2026 | ≈ 30¢ PER $100 / 51¢ PROFIT PER $1 |
| 4 | 15,600 | up | 51-72 | IV · INTEREST AND FEES · 2021–2026 | 22.36% · Q3 2026 / $160B + $31.3B IN 2024 |
| 5 | 20,800 | down | 73-90 | V · WHO PAYS FOR REWARDS · 2024 DATA | PAID BY MANY / COLLECTED BY THE FEW |
| 6 | 26,000 | up | 91-107 | VI · THE BOTTOM LINE · 2024 | PAY IN FULL / BE THE CHEAPEST CUSTOMER |
| Finale | the whole board | | 108-109 | | |

(Payoffs and titles live in `facts.py`; a later stage may reword them in its own block, keeping every figure asserted.)

## The camera path and the turns

Inside a chapter the camera follows the bus from zone to zone (2700 px, vertical: down in odd chapters, up in even ones;
a glide of 0.8-1.0 s). Arrive on a station about 0.45 s after its first line starts (`frame(L(i) + 0.45, ...)`), hold
with small drifts (zoom x 1.01-1.05, 10-40 px, roll -0.2..+0.1, the light walking to each line's hero), leave about 0.1 s
before its last line ends. Half-zone close-ups (`frame(..., zoom=1.2-1.4)`) only when half the zone would be empty.
Between chapters `scene.py` owns the camera (the TURN, in the 2.0 s pause after every chapter's last line): the chapter's
LAST key is at `E(last) - 0.15`; the payoff is etched into its U chip at `E(last) + 0.30` (`ChipMark` + `Etch`: a scan
line, a flash, a stamp sound, a small shake); the camera holds the chip `E + 0.55 .. E + 0.85` (zoom 0.62-0.63, the chip
about 42 % down, leaning 5-7 % toward the J header), follows the bus along the turn row to the next J header and holds it
`L(next) - 0.45 .. L(next) - 0.10` (zoom 0.60-0.61, leaning toward station A) while its LED and numeral light (`SectionLit`
at `L(next) - 0.30`); the chapter's FIRST key then lands on its station A at `L(first) + 0.55`. Chapter keys stay inside
`[L(first) - 0.3, E(last) + 0.4]`. Every chapter ENDS with a blue `Arrow` out of station F along the bus (`ctx.along(ch)`:
(0, 1) down in odd chapters, (0, -1) up in even ones).

## What each chapter puts on its stations (hero items; adjust freely, keep the facts)

Station k in VISITING order. `script.json` `hero` / `typed` say what each line shows (lines 21-109 carry stage 1's plan).
Every figure from `ctx.F` with its date and source on screen; facts land with `ctx.Land` (never a rolling number) or as
static text. Do not type what the voice says word for word (3+ words; years too).

- **Ch 1 I · ONE TAP (built, see `chapters/ch01.py`)**: A 1-2 the hook (frame 0: WHO REALLY / PAYS?, ONE PAD = $1 BILLION,
  $160B INTEREST · CHARGED, 2024 over 160 gold pads; 31.3 dashed slots fill gold on "thirty-one": +$31.3B FEES · 2024); B
  3-5 a generic card + a statement slip (PAID ON TIME, PAID IN FULL stamp, PURCHASE INTEREST $0.00), gold pads back into
  the card: + REWARDS, a blue ?, the card's chip pings on "tap"; C 6-10 P01 (a tap), $100 · AN EXAMPLE PURCHASE, the five
  parties as chips in the four-party loop lit on their words (CARDHOLDER, THE ISSUER, E.G. VISA, MASTERCARD, THE MERCHANT,
  THE ACQUIRER), 5; D 11-13 NETWORK ≠ YOUR BANK, THE RAILS (five lit traces with pulses), THE LOAN (gold pads to a card),
  THE BILL (a statement); E 14-16 P03 + the 10-K excerpt (R1) marked from "issue", YOUR BANK with CARDS · CREDIT · RATES ·
  FEES ticked; F 17-20 the loop: 1 · REQUEST (a blue signal YOU -> STORE -> STORE'S BANK -> NETWORK -> YOUR BANK),
  2 · APPROVED (LED), 3 · THE $100 COMES BACK (gold pads the other way), three − ? cuts, the one your bank keeps ringed,
  the arrow out down the bus.
- **Ch 2 II · THE SWIPE FEE (BUILT in stage 2: what it shows is in `chapters/ch02.py`'s docstring and STATE.md; the plan
  as written)**: A 21-22 INTERCHANGE · SWIPE FEE; the flow STORE -> STORE'S BANK -> (network) ->
  YOUR BANK as chips (callback of 1F) with the 10-K's own words "Generally, IRFs are paid by acquirers to issuers."
  (`F.Q_IRF`, a typeset excerpt: add recreation R2); B 23-24 the $100 as a `MoneyBar`, $2.20 cut off in blue on "two
  dollars", 2.10% + 10¢, PREMIUM REWARDS · VISA · `F.D_VIRF` (P02, the terminal, as the store's side); C 25-26 four generic
  cards plain -> top tier (`PayCard` tiers) with their fees $1.61 / $1.75 / $2.20 / $2.40 as bars on one scale (labels:
  the old video's BASIC / REWARDS / PREMIUM / TOP TIER; Visa's product names `F.TIER_NAMES` in a note); D 27-28 by store,
  premium card: SUPERMARKET $1.70 (P07) · RETAIL $2.20 · TRAVEL $2.50 · RESTAURANT $2.60; E 29-31 follow the $100: −$2.20
  to YOUR BANK (gold beads), $97.80 to the store, BEFORE ITS OWN PROCESSING FEES; F 32-37 $3.6T bought on cards (2024,
  CFPB), ≈ 2% × $3.6T = TENS OF BILLIONS (`F.CUT2_S`; do not show $72B as a reported figure), a price tag with the fee
  inside it, YOU never see it, cash payers too (a cash icon), arrow out UP.
- **Ch 3 III · THE NETWORK'S SLICE (BUILT in stage 2: see `chapters/ch03.py`'s docstring and STATE.md; the plan as
  written)**: A 38-39 the NETWORK chip, $15.3T PAID ON VISA CARDS · `F.D_VISA` (P03
  again or not); B 40-42 $45.9B as 45.9 pads, ≈ 30¢ PER $100 (`F.V_PER100_S`) as a sliver of a $100 bar; C 43-45 23.5 of
  the 45.9 pads lit blue: $23.5B NET INCOME, 51¢ per $1 vs COSTCO 3¢ (P06; `F.SRC_COSTCO`); D 46-48 NO LOANS -> NO CREDIT
  LOSSES (an empty vault slot), the risk and the rewards sit with YOUR BANK; E 49 $18.3B CLIENT INCENTIVES (to banks and
  partners); F 50 the signal heads for YOUR BANK, ?, arrow out down.
- **Ch 4 IV · INTEREST AND FEES (BUILT in stage 3: what it shows is in `chapters/ch04.py`'s docstring and STATE.md; the plan
  as written; built: P05 in C, the rate as an etched trace, 4D's right half the hook's 160 grid, 4E's fees as three stacks,
  4F two 100 % bars joined by copper pours)** (22 lines on six stations): A 51-52 P08 (a planner with due dates), 21+ DAYS
  (`F.SRC_CARD`), pay it all: $0 interest; B 53-55 ≈ 50% OF ACCOUNTS CARRY A BALANCE, ≈ 15% PAY ONLY THE MINIMUM, HIGHEST
  SINCE AT LEAST 2015 (2024 data, general purpose cards); C 56-60 P05 (NY Fed) $1.29T · Q3 2026 (+$22B from Q2:
  `F.QOQ_S`, on screen only), then P04 (the Fed) 22.36% · Q3 2026 PRELIMINARY · G.19 and the rate line 2021-2026 from
  `F.APR_HIST` (16.45% -> 22.15% in 2023 -> 22.36%) with every year on screen (the voice says "five years earlier",
  "within two years"); D 61-64 AN EXAMPLE: $5,000 × 22.36% = $1,118 A YEAR, ≈ $3 A DAY, then the 160 pads of 1A again
  (callback): $105B (2022) -> $160B (2024) +52% vs CARDHOLDERS +9.5%; E 65-67 the 31.3 fee pads split 17.0 LATE / 8.7
  ANNUAL / 5.6 OTHER; F 68-72 late fees by credit score: LOWEST SCORES 14% of accounts -> 40% of late fees; BEST SCORES
  59% -> 7.8%; "who benefits": the arrow out up.
- **Ch 5 V · WHO PAYS FOR REWARDS (BUILT in stage 3: see `chapters/ch05.py`'s docstring and STATE.md; the plan as written;
  built: B as STORES -> 13.9 pads -> REWARDS chips, E as a checkout diagram + zero-line bars, F with P04 and a struck ROBIN
  HOOD ghost arrow)**: A 73-75 $47.5B REWARDS (47.5 pads) next to the 191.3 pads of interest +
  fees: ≈ 25%; B 76-78 Capital One (2024, consolidated): $13.9B of swipe fees, 9.0 pads go hollow and leave as REWARDS
  (65%), $4.9B kept; C 79-81 the loop (rewards -> more spending -> swipe fees -> bigger balances -> interest + fees ->
  richer rewards) as five chips on a ring with a bead that keeps turning; D 82-84 rewards redeemed by tier (pads):
  SUPERPRIME $18.5B · PRIME PLUS $16.6B · PRIME $5.0B · BELOW PRIME $2.9B, TOP TWO 82%; E 85-87 the checkout: ONE PRICE
  however you pay, CASH HOUSEHOLD −$149 / CARD HOUSEHOLD +$1,133 A YEAR (BOSTON FED, 2010 STUDY); F 88-90 $15B A YEAR from
  poorer to richer areas (FEDS 2023-007 · THE AUTHORS' VIEWS), arrow out down.
- **Ch 6 VI · THE BOTTOM LINE (BUILT in stage 4: see `chapters/ch06.py`'s docstring and STATE.md; the plan as written; built:
  A as a YOUR BANK chip with its lid off (items.DecapChip) and the 28.2 pads inside, the source line TABLE 8, CREDIT CARD BUSINESS
  RESULTS · 2024 COLUMN (not 5B's consolidated Note 18); B a waterfall of five pad columns sharing one pile; C adds a CARD LOANS
  bar with 5.88 % cut off; E four $240 bars under the $1,118 bar; F four LED rows with what each habit saves)**: A 91-93 Capital One card business 2024: 28.2 pads, $22.1B (78%) from interest;
  B 94-96 the waterfall in pads: −$10.3B CREDIT LOSSES, −$13.6B COSTS, −$1.0B TAX, $3.3B LEFT; C 97-98 12¢ vs VISA 51¢,
  THE DIFFERENCE: RISK, 5.88% WRITTEN OFF; D 99-101 AN EXAMPLE CARD, NOT A PRODUCT: $1,000 A MONTH, 2% BACK, PAID IN FULL:
  +$240, $0 INTEREST; E 102-103 CARRY $5,000 AT 22.36%: $1,118 vs $240: −$878 A YEAR; F 104-107 the four habits as four
  LEDs that light: PAY THE FULL BALANCE · AUTOPAY · ANNUAL FEE < PERKS YOU USE · PAY DOWN FIRST; the arrow out up to U6.

## The finale and the end screen (BUILT in stage 4)

Built in `chapters/finale.py`: U6 etched at E(107) + 0.30, the lift-off, a gold train along the bus under line 108, chapter IV's
interest and fee stations lit on 'late' / 'carry', 6F + U6 lit on 'least', PAY IN FULL · BE THE CHEAPEST CUSTOMER under the board
after the last word (see STATE.md). The plan as written:

Line 107's `gap_after` is **3.2 s**. From `E(107)` the camera follows the bus up onto U6, etched at `E(107) + 0.30` (move
`ctx.marks[6]` there as L024's finale did), holds it, then lifts off in ONE zoom about a fixed point to the WHOLE BOARD
at `ctx.Z_END` 0.0535, its centre at 30.5 % across / 39 % down (it spans about 6-55 % across, 7-71 % down), reached at
`L(108) - 0.45`. The end screen is the last 16 s, from `L(108) - 0.4` (`meta.json` `end_screen`): **from then on nothing
enters the right 40 % of the frame** (plain bench mat: YouTube's end-screen elements go there). Ideas: the whole meander
glowing (it already is: the camera has travelled it all), a last gold pulse running the bus from J1 to U6 under line 108,
every U chip's LED lit; line 109 lands on the board. A slow push-in to the last frame (the board's right edge stays left
of 57 %), `film.fade_out` 0.6. The placeholder in `scene.py` does the lift-off and the hold already.

## Photos (`photos.json`; credits go in the description automatically; unused photos drop out)

| Id | What | Creator · licence | Planned use |
|---|---|---|---|
| P01 | A hand taps a card on a handheld terminal (no brand legible) | rawpixel.com (photographer not named) · CC0 | ch1 C (used) |
| P02 | A card terminal on a store counter | JeepersMedia · CC BY 2.0 | ch2 B (used) |
| P03 | Visa's headquarters, San Francisco | sarahstierch · CC0 | ch1 E (used; not reused in ch3) |
| P04 | The Federal Reserve's Eccles Building | Ken_Mayer · CC BY 2.0 | ch5 F (used: the FEDS paper's $15B) |
| P05 | The cornerstone of the Federal Reserve Bank of New York | epicharmus · CC BY 2.0 | ch4 C (used: $1.29T) |
| P06 | A Costco warehouse sign | ccPixs.com · CC BY 2.0 | ch3 C (used: 3¢) |
| P07 | A supermarket aisle with price signs | rutlo · CC BY 2.0 | ch2 D (used: the rate table) |
| P08 | A planner page with bills' due dates | trenttsd · CC BY 2.0 | ch4 A (used: the due date) |

Recreations (`photos.json` `recreations`): R0 (the board), R0b (the pads), R0c (generic cards, party chips, statement
slips: illustrations), R1 (the Visa 10-K excerpt, ch1 E), R2 (the IRF excerpt, ch2 A), R3 (stage 2's drawn explainers:
fee meters, the silkscreen rate table, the price tag, the loupe, $1 share bars, empty footprints), R4 (stage 3's: the delay
line, LED matrices, the etched rate trace, the $5,000 bar, pad stacks, 100 % bars with copper pours, the rewards loop,
zero-line bars, the poorer -> richer flow), R5 (stage 4's: the lidless bank chip, the pad waterfall, the card-loans bar, the
example card's month LEDs, the four $240 bars, the habit LEDs, the finale's lit zones and gold train).
