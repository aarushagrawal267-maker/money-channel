# L027_mcdonalds: the master board plan

"How McDonald's Really Makes Money". 16:9 long film, 1920x1080, 116 lines, 6 takes = 6 build chapters + a finale
(lines 115-116, inside take 6). Remake of `L016_mcdonalds`; every number lives in `facts.py` (the old spec's constants,
derived values and asserts, copied verbatim as the MODEL BLOCK, plus film-only checks). Coordinates below are the ones
`scene.py` computes (`ctx.*`); do not re-derive them. Line times: `beats.md` / `ctx.L(i)`; the chapter table with times
is in `STATE.md`.

## One look, one world, one accent

- **Look: THE SITE MODEL** (custom: `scene.LOOK`, the engine's `studio` finish turned into one daylight lamp over a model
  in a dark studio: grade (0.99, 1.0, 1.02), grain 0.018, glow 0.07, vignette 0.58, dim = cool near-black (20, 22, 26);
  the board is `items.SiteModel`; the engine's tiled board is removed). Photos graded **`natural`**. Why: the long films
  before this were night (L018), charcoal (L019), a blueprint running track (L020), a paper ledger (L021), a snowfield
  (L022), a 35mm film strip (L023), a copper penny (L024), a green circuit board (L025) and a patchwork quilt (L026); the
  recent Shorts include a surveyor's plat drawn in ink (112: flat drafting linen, red / blue ink) and a city at night
  from above (125: neon). This is neither: a PHYSICAL architect's model in daylight (basswood, grey card, cork, flock,
  lichen, foam board, acrylic), seen from above, with materials instead of ink.
- **The world: ONE architect's site model of an imaginary town**, seen from straight above on a dark worktable
  (`items.table_tex`), lit by one daylight lamp (the spotlight; the town round the lit lot falls into cool shadow): a
  basswood base (`ply_tex`, the grain along x), a highway along the top (two carriageways, a flocked median, tiny cars),
  grey-card roads with kerbs and white dashed centre lines, and the town between and round the lots (`SiteModel.
  _make_fillers`, deterministic): generic restaurant parcels (a white flat-roof building with rooftop units, a drive-thru
  lane with arrows, parking stalls, tiny cars, lichen trees, a plain round grey pole sign: **no logo, no red / yellow
  trade dress**), cross streets, flocked parks with paths, cork office parcels with basswood buildings, gravel lots;
  low hedges and trees behind each row; flocked lawns round the plates. A title block (the legend) sits bottom-left of
  the model: HOW MCDONALD'S REALLY MAKES MONEY · A SITE MODEL / ONE BLOCK = $1 BILLION · FIGURES: MCDONALD'S 10-K FOR
  2025 UNLESS STATED / DRAWN FOR THIS VIDEO · NOT AFFILIATED WITH MCDONALD'S · NOT INVESTMENT ADVICE.
- **The metaphor**: a burger company that is really a landlord. The film walks a town of restaurant lots; every station
  is a LOT; the route is ONE ROAD through the whole model. Behind the camera the road's **fibre-optic centre studs glow
  TEAL** (the travelled route is lit: `SiteModel.lit_s(t)` samples the camera path; round a corner the light runs on at
  up to 16,000 px a second), and **a small white model van with a teal stripe leads the camera** while it glides. At the
  end the whole route is lit: the land McDonald's holds, seen from above.
- **Stations = LOTS**: white foam-board site plates (3800 x 1760; content box 3600 x 1600) raised on the model (a drop
  shadow, a cut edge, a faint dash-dot pencil setback line inset 70, four steel pins, a small LOT 1A tag bottom-left).
  Dark graphite type on them (`INK`); notes `MUTE`; pencil skeletons and unlit things `GHOST` / `DIMTXT`.
- **Accent: TEAL ACRYLIC** `TEAL = (0, 166, 156)` (type on foam `TEAL_DEEP = (0, 112, 106)`, highlights `TEAL_HI`) =
  rent, the land McDonald's holds, the key figure of a line, rings, property lines, arrows, the lit route. Nothing else
  is coloured but the MATERIALS of the money (below) and the photos.
- **The money's materials (one code for the whole film)**: TEAL ACRYLIC = rent (the accent); BASSWOOD (`WOOD`, type
  `WOOD_INK`) = royalties and the franchisees' side (franchised restaurants, their staff, their own sites); WHITE FOAM =
  sales at the restaurants McDonald's runs itself (and its own staff); GREY CARD = other revenue; PLAIN FOAM = sales at
  all restaurants (systemwide); `dim` = greyed, faded = not this.
- **The unit: ONE BLOCK = $1 BILLION** (`items.BlockTower`, `BlockField`, `draw_block`): model massing blocks in
  cabinet view (depth up-right: `DEPTH = (0.34, -0.30)`), stacked into towers or laid out as a city of blocks; a stack
  may end on a fraction (10.44: the top block is a 0.44 slab; 139.37: the last block in a row is 0.37 wide). Amounts
  that are compared stand on ONE scale (one block = one size per lot). Built in ch1: A (10.4 teal rent vs 6.0 basswood
  royalties), F (139.4 foam blocks, 26.9 lit = revenue). Planned: ch2 A the 26.9 sorted by material, ch2 F rent 10.4 vs
  own sales 9.7, ch3 the margins as stacks losing blocks, ch4 D property at cost, ch6 C the rent skyline 2019-2025.
- **Other units**: ONE MODEL = 1% OF THE RESTAURANTS (`ShopGrid`, ch1 C: 95.5 basswood + 4.5 white); ONE FIGURE = 100,000
  PEOPLE (`FigureRow`, ch1 D: 20 + 1.5 scale figures); planned for ch5: **ONE PARKING SPACE = $10,000 OF SALES** (the
  example restaurant's lot of 400 spaces = $4M: 16 royalty + 40 rent + 16 advertising + 328 left, `F.EX_SPACES`).
- **Type**: `cond` = Bebas Neue (CAPS ONLY; it HAS "≈ − – · ¢ × ÷ $ %"; NO "✓ →": use `items.Check`, `Arrow`), `serif` =
  Liberation Serif (the paper recreations). Photos sit on white mounts (`Mount`) with masking tape (`Tape`), `Print(border
  =0, pin=False)`, each with a PHOTO: ... (ILLUSTRATIVE) note.
- **No brand logos drawn as artwork**: "McDonald's" appears only as plain type; the restaurant models are generic (white
  roofs, grey pole discs). The photos show real signage (credited CC BY / CC0 photos only).

## Geometry (world px; a frame at zoom z shows 3840/z x 2160/z; lot 1A = (0, 0))

- Rows: chapter n at `y = (n - 1) * 2700`. Columns: `x = c * 5400`, c = 0..5. **Odd chapters travel RIGHT** along their
  row (A at column 0), **even chapters LEFT** (A at column 5): `ctx.st(ch, k)`. Neighbouring lots are 5400 apart along a
  row (1600 px of town between them, where the van shows) and 2700 apart between rows: at the lot zoom (0.899) no
  neighbour is in frame.
- **The road** runs `ROAD_DY = 1230` below each row's centre (400 wide; a pavement strip from +890 to +1030 under the
  lots): at the lot zoom it sits at 82-98 % of the frame height, under the burned captions (the caption mask redraws the
  plain board there, so only the road, its lit studs and the van show). It turns `CORNER_DX = 2300` beyond the plate
  columns (rounded corners, radius 420): `scene.road_points()` = off the highway at x = -7,700, down to row 1, along row
  1 to x = 34,700, down to row 2, back to x = -7,700, ... row 6 ends past U6 and runs down to the model's bottom edge.
- `ctx.frame(t, x, y)` frames a lot at zoom 0.899 with its content box between 6 % and 72 % of the height: the frame
  runs from `y - 937` to `y + 1466`; the 74 % caption line is at `y + 841`. Keep type between `y - 780` and `y + 780`
  (headers at `y - 620`, notes at `y + 640 .. 760`), content inside `x ± 1780`.
- **Plate columns**: `X_LEFT = -5400`, `X_RIGHT = 32,400`. Chapter n's **U plate** (`ctx.ulabel(n)`, 3400 x 1500 black
  acrylic, four steel standoffs, a teal inset line; its payoff LASER-ENGRAVED at the chapter's end) sits at the END of its
  row; chapter n+1's **J plate** (`ctx.jlabel(n + 1)`: numeral, title, dates, engraved) sits right UNDER it, at the
  START of the next row (2700 lower). Left column: J1, U2, J3, U4, J5, U6; right column: U1, J2, U3, J4, U5, J6.
- `ctx.BOARD` = (-10,500, -4,200, 37,500, 17,330) (48,000 x 21,530). The end screen: `ctx.Z_END` 0.0384, the model's
  centre at `ctx.END_AT` = (30.5 %, 37 %) of the frame (camera centre `ctx.CAM_END`): the model spans about 6.5-54.5 %
  across and 18-56 % down; the right 40 % is the plain dark worktable.

| Ch | Row (y) | Direction | Lines | J plate (facts.CHAPTERS) | U plate payoff (facts.PAYOFF) |
|---|---|---|---|---|---|
| 1 | 0 | right (x 0 -> 27,000) | 1-21 | I · WHO RUNS THE RESTAURANTS · END OF 2025 · MCDONALD'S 10-K (lit from frame 0, left of 1A) | I · WHO RUNS IT / 45,356 RESTAURANTS · ≈ 95% FRANCHISED / MCDONALD'S REVENUE: 19¢ OF EACH $1 SPENT |
| 2 | 2,700 | left | 22-34 | II · WHERE THE MONEY COMES FROM · 2025 REVENUE | II · WHERE IT COMES FROM / RENT $10.4B · ROYALTIES $6.0B / RENT > SALES OF ITS OWN RESTAURANTS |
| 3 | 5,400 | right | 35-51 | III · WHAT IT KEEPS · RESTAURANT MARGINS · 2025 | III · WHAT IT KEEPS / 15% VS 84% MARGIN / ≈ 90% OF THE MARGIN FROM FRANCHISEES |
| 4 | 8,100 | left | 52-69 | IV · THE LANDLORD UNDER THE ARCHES · LAND AND BUILDINGS · END OF 2025 | IV · THE LANDLORD / 56% OF THE LAND · 80% OF THE BUILDINGS / IT KEEPS THE SITE AFTER 20 YEARS |
| 5 | 10,800 | right | 70-90 | V · ONE RESTAURANT'S CHECKS · AN ILLUSTRATIVE EXAMPLE | V · ONE RESTAURANT / $560K A YEAR · $1,534 A DAY / PAID ON SALES, NOT PROFIT |
| 6 | 13,500 | left | 91-114 | VI · WHEN SALES FALL · AND THREE LESSONS | VI · STEADY, NOT SAFE / RENT −9% WHEN SALES FELL 14% / ONLY AS STRONG AS ITS TENANTS |
| Finale | the whole model | | 115-116 | | |

(Payoffs and titles live in `facts.py`; a later stage may reword them in its own block, keeping every figure asserted.
Rule-5 trap: a payoff must not repeat 3+ words of a line spoken while it is visible; U5's "PAID ON SALES, NOT PROFIT"
appears after line 90, line 89 says "sales, not profit": it is engraved in the pause after the chapter, which is fine,
but check it with `rule4.py`; U6 is engraved at `ctx.t_final` (stage 4 decides).)

## The camera path and the turns

Inside a chapter the camera follows the road from lot to lot (5400 px, horizontal: right in odd chapters, left in even
ones; a glide of about 1.0 s; the van leads, the studs light behind). Arrive on a lot about 0.45 s after its first line
starts (`frame(L(i) + 0.45, ...)`), hold with small drifts (zoom x 1.01-1.04, 10-40 px, roll -0.2..+0.1, the lamp
walking to each line's hero), leave about 0.1 s before its last line ends. Half-lot close-ups (`frame(..., zoom=1.2-1.4)`)
only when half the lot would be empty. Between chapters `scene.py` owns the camera (the TURN, in the 2.4 s pause after
every chapter's last line): the chapter's LAST key is at `E(last) - 0.15`; the payoff is laser-engraved into its U plate
at `E(last) + 0.30` (`LabelMark` + `Flash`: a laser point runs across in 0.3 s, the words appear behind it with a glowing
edge, a soft stamp, a small shake); the camera holds the plate `E + 0.55 .. E + 1.10` (zoom 0.62-0.63, the plate about 40
% down, leaning 4-6 % toward the J plate), follows the road DOWN to the next J plate and holds it `L(next) - 0.45 ..
L(next) - 0.10` (zoom 0.60-0.61, no lean: lot A is 5,400 px away) while its numeral lights teal and its LED glows
(`LabelLit` at `L(next) - 0.30`); the chapter's FIRST key then lands on its lot A at `L(first) + 0.45 .. 0.55`. Chapter
keys stay inside `[L(first) - 0.3, E(last) + 0.4]`. Every chapter ENDS with a teal `Arrow` out of lot F along the road
(`ctx.along(ch)`: (1, 0) right in odd chapters, (-1, 0) left in even). During each turn the lit route runs round the
corner road (in frame at the U hold: the corner road is 2300 px beyond the plate).

## What each chapter puts on its lots (hero items; adjust freely, keep the facts)

Lot k in VISITING order. `script.json` `hero` / `typed` say what each line shows (lines 22-116 carry stage 1's plan).
Every figure from `ctx.F` with its date and source on screen; facts land with `ctx.Land` (never a rolling number) or as
static text. Do not type what the voice says word for word (3+ words). Vary the lot types (stage 1 used: a hook with two
block towers, a photo + a paper recreation + a ticket, a grid of 100 restaurant models, a photo + scale figures, three
site plates with parcels on one scale + a photo, a field of 139 blocks).

- **Ch 1 I · WHO RUNS THE RESTAURANTS (BUILT in stage 1, see `chapters/ch01.py`)**: A 1-3 the hook (frame 0: $10.4
  BILLION / IN RENT, COLLECTED BY MCDONALD'S IN 2025, BURGER COMPANY · OR LANDLORD? laid out dim; the RENT tower of 10.4
  teal blocks next to six pencil outlines for ROYALTIES; on "royalties" six basswood blocks drop in, $6.0B lands, a teal
  level + bracket: + $4.4B; the question lights on "burger" / "landlord"); B 4-6 P01 + the 10-K revenue table
  (RECREATION) highlighted row by row, the photo's lot outlined teal on "ground" (THE SITE · CHAPTER IV), the teal ticket ≈
  $1,500 A DAY · ONE EXAMPLE RESTAURANT · CHAPTER V on "fifteen"; C 7-9 100 restaurant models: 45,356, ≈ 95% FRANCHISED
  (basswood), 2,039 RUN BY MCDONALD'S (white, teal ring); D 10-12 P02 + scale figures: 2,000,000+ vs 150,000+; E 13-17
  THREE KINDS OF FRANCHISE: site plates (teal = McDonald's land, basswood = own site) and parcels on one scale (22,570 /
  9,675 / 11,072) + P03 (Tokyo); ALL THREE: A % OF SALES TO MCDONALD'S; F 18-21 139.4 foam blocks ($139.4B ALL SALES),
  26.9 lit ($26.9B MCDONALD'S REVENUE), 19¢ OF EACH $1 SPENT, ?, the arrow out right.
- **Ch 2 II · WHERE THE MONEY COMES FROM (row 2, leftward; lines 22-34; stage 2)**: A 22-24: 1F's 26.9 lit blocks
  again, sorted by material into piles on one scale: FEES FROM FRANCHISEES $16.5B · 62% (teal + basswood + a sliver),
  OWN RESTAURANTS' SALES $9.7B · 36% (white foam); B 25-26: OTHER $0.6B (grey card: TECHNOLOGY FEES, BRAND LICENSING);
  43,317 restaurants it doesn't run -> fees, 2,039 it does -> sales (a ShopGrid callback of 1C, two piles); C 27-29: the
  16.5 fee blocks split: RENT $10.4B (teal), ROYALTIES $6.0B (basswood, A % OF EVERY SALE: do not type the voice's
  words); D 30: INITIAL FEES $88M = 0.088 of a block (a sliver under a teal magnifier ring); E 31-32: 63% OF THE FEES,
  39% OF ALL REVENUE (10 of 26.9 blocks lit: nearly 4 in 10); F 33-34: rent's tower 10.4 vs a white tower 9.7 (SALES AT
  THE 2,039 IT RUNS), one scale; REVENUE ≠ PROFIT; ? and the arrow out LEFT.
- **Ch 3 III · WHAT IT KEEPS (row 3, rightward; lines 35-51; stage 2)**: A 35-37: its own restaurants: 9.7 white
  blocks; FOOD & PAPER −$3.0B and STAFF −$2.9B taken off the stack (blocks lifted away, their pencil outlines left); B
  38-40: OCCUPANCY & OTHER −$2.4B, LEFT $1.4B, 14.7% (≈ 15¢ ON THE DOLLAR); C 41-43: P04 (a burger) + three pressures
  (PRICE WAR · WAGES · BEEF) on the thin slab; US COMPANY-OPERATED MARGINS $417M -> $360M, −14% (2024 -> 2025, "ongoing
  inflationary cost pressures"); D 44-46: the franchise side: 16.5 fee blocks, OCCUPANCY −$2.6B (LEASES, DEPRECIATION),
  no kitchen costs (struck icons); E 47-48: LEFT $13.9B = 84%; 15% vs 84% side by side on one scale (same arches, very
  different math: do not type it); F 49-51: 62% OF REVENUE vs ≈ 90% OF RESTAURANT MARGIN (two stacked bars), MARGIN_NOTE;
  ? and the arrow out RIGHT.
- **Ch 4 IV · THE LANDLORD UNDER THE ARCHES (row 4, leftward; lines 52-69; BUILT in stage 3: see `chapters/ch04.py` and STATE.md; the plan as it was:)**: A 52-54: a big model of ONE
  restaurant lot (building, parking, drive-thru, the corner) whose land is outlined teal (OWNED OR LEASED BY MCDONALD'S),
  a teal arrow RENT from the franchisee's restaurant to the land; P05 (a restaurant building) or P01 again; B 55-57:
  HARRY SONNEBORN · FIRST PRESIDENT (type only, no photo); the quote on a card, `F.HS_QUOTE`, with `F.SRC_HS` in full
  under it (WIDELY ATTRIBUTED · NO PRIMARY RECORD FOUND); THE FILINGS ->; C 58-60: 56% OF THE LAND (10 x 10 land parcels,
  56 teal), 80% OF THE BUILDINGS (100 building models, 80 white), IN THE MARKETS IT RUNS DIRECTLY (consolidated);
  RESTAURANT LEASES ≈ 20 YEARS; D 61-63: PROPERTY AT COST: LAND $8.2B (teal flat tiles), BUILDINGS ON OWNED LAND $22.2B,
  ON LEASED LAND $15.5B (white blocks), EQUIPMENT $3.0B (grey), one scale (= $49.3B with other $0.5B); E 64-65: NET
  $28.2B of TOTAL ASSETS $59.5B = 47% (59.5 blocks, 28.2 lit); F 66-69: a 20-year franchise as 20 road segments, YEAR 0
  -> YEAR 20, then three branches: SAME OWNER · A NEW ONE · CLOSED; the site stays teal; ? and the arrow out LEFT.
- **Ch 5 V · ONE RESTAURANT'S CHECKS (row 5, rightward; lines 70-90; BUILT in stage 3: see `chapters/ch05.py` and STATE.md; the plan as it was:)**: A 70-72: AN ILLUSTRATIVE EXAMPLE: P06
  (a meal) + $4M OF SALES A YEAR + US FRANCHISED AVERAGE ≈ $3.99M; the restaurant's model lot with **400 parking spaces
  (ONE SPACE = $10,000 OF SALES)** laid out; B 73-76: a franchise term sheet, RECREATION (`PaperTable`): ROYALTY 4% (5% IF
  NEW, SINCE JAN 1, 2024), ADVERTISING AT LEAST 4%, INITIAL FEE $45,000, RENT: A % OF SALES, VARIES BY SITE, TERM 20
  YEARS (`F.SRC_FDD`, `F.SRC_RD`); C 77-80: the estimate: $7.37B ÷ $51.9B = 14.2% (US, 2025), − 4% ROYALTY ≈ 10% RENT
  (ESTIMATE, `F.RENT_EST_NOTE`), cross-check ≈ 11% (rent ÷ conventional franchisees' sales $93.8B); D 81-84: the 400
  spaces painted: 16 basswood = ROYALTY $160K, 40 teal = RENT $400K, 16 grey = ADS $160K (FUNDS MARKETING), 328 = LEFT
  $3.28M; E 85-86: $560K A YEAR · $46,667 A MONTH · $1,534 A DAY: 1B's teal ticket returns and is punched (the tease paid
  off); F 87-90: what the franchisee pays from the $3.28M (FOOD · CREW · UTILITIES · EQUIPMENT · TAXES · INSURANCE ·
  UPKEEP · LOANS as small model icons), % OF SALES · NOT OF PROFIT (do not type line 89's words); ? and the arrow out
  RIGHT.
- **Ch 6 VI · WHEN SALES FALL (row 6, leftward; lines 91-114; BUILT in stage 4: see `chapters/ch06.py` and STATE.md "Done (stage 4)": A 91-95 2020 VS 2019 as five rows of blocks (sales, rent, both margins, occupancy), B 96-98 the rent skyline and the floor, C 99-102 the risk factor page + the value-menu timeline (both sides), D 103-105 one sale, two sides (P07, an illustrative column, the CEO), E 106-109 three lessons + lesson one (two discs), F 110-114 lessons two and three as two half-lot close-ups; the plan as it was:)**: A 91-93: 2020 VS 2019 (`F.CO_SALES` /
  `F.RENTS`): two bars on one scale shrink: OWN-RESTAURANT SALES −14%, RENT −9% (all franchise fees −8% as a note);
  B 94-95: margins: own restaurants $1.66B -> $1.16B (−30%) vs franchised $9.46B -> $8.52B (−10%) as block stacks;
  franchised occupancy $2.20B -> $2.21B (barely moved); C 96-98: the rent skyline 2019-2025 (seven teal towers: 7.5,
  6.8, 8.4, 9.0, 9.8, 10.0, 10.4) with a pencil FLOOR line: MINIMUM RENT ≈ $3B A YEAR (2026 $3.0B, 2027 $2.9B), $31.5B
  IN ALL (existing conventional franchise deals); D 99-102: the risk factor on a paper card (`F.RISK_QUOTE`, the 10-K's
  own words) + a timeline: $5 MEAL DEAL (JUN 2024; the franchisee group's warning, CNBC MAY 21, 2024) -> EXTRA VALUE MEALS
  15%+ OFF (FROM SEP 8, 2025; FORTUNE) -> MCDONALD'S COVERS HALF (SEP-DEC 2025; Q3 CALL) -> SMALLER SUPPORT, Q1 2026,
  THEN ENDS; E 103-106: P07 (menu boards): PAID ON SALES vs OWNERS LIVE ON PROFIT as a balance (the discount lifts
  sales, squeezes margin), THE CEO: LOWER-INCOME VISITS DOWN NEARLY DOUBLE DIGITS (Q3 2025); THREE LESSONS (106); F
  107-114: three plates 1 JUDGE BY WHAT YOU KEEP (36% vs ≈ 9%) · 2 BUDGET ON YOUR FLOOR (the lowest month) · 3 ADD UP
  EVERY % (4% + ≈ 10% + 4% = 18%); use half-lot close-ups (8 lines); arrow out LEFT to U6.

## The finale and the end screen (BUILT in stage 4: `chapters/finale.py`; U6 engraved at E(114) + 0.30, one lift-off zoom to `ctx.Z_END`, lot type faded as the camera lifts off, 1A glows on "burger", a teal light runs the route on "both", 5E glows on "sales", 1A pulses on "rent", the closing line in two rows after the last word; the plan as it was:)

Line 114's `gap_after` is **3.2 s**. From `E(114)` the camera follows the road onto U6 (left column, y = 13,500),
engraved at `E(114) + 0.30` (move `ctx.marks[6]` there as L024-L026's finales did), holds it, then lifts off in ONE
zoom about a fixed point to the WHOLE MODEL at `ctx.Z_END` 0.0384, its centre at 30.5 % across / 37 % down (it spans
about 6.5-54.5 % across, 18-56 % down), reached at `L(115) - 0.45`. The end screen is the last 16 s, from `L(115) - 0.4`
(`meta.json` `end_screen`): **from then on nothing enters the right 40 % of the frame** (the plain dark worktable:
YouTube's end-screen elements go there). Far away the model is drawn from one cached image and the lit route as a teal
line (`SiteModel._route(far=True)`). Ideas: a glow running the whole lit route under line 115 ("both"); lot 1A (the rent
tower) and 5E (the $1,534 a day) glowing; after the last word a closing line under the model (about 28 px caps): THE
BURGERS MAKE THE SALES; THE LAND COLLECTS THE RENT is TOO close to line 116 (rule 5): rather FOR EDUCATION ONLY · NOT
INVESTMENT ADVICE · NOT AFFILIATED WITH MCDONALD'S (`F.NOT_ADVICE`). A slow push-in to the last frame (the model's right
edge stays left of 56 %), `film.fade_out` 0.6. The placeholder in `scene.py` does the lift-off and the hold already.

## Photos (`photos.json`; credits go in the description automatically; unused photos drop out)

| Id | What | Creator · licence | Planned use |
|---|---|---|---|
| P01 | A McDonald's on its lot, parking lot and pole sign | Random Retail · CC BY 2.0 | ch1 B (used); ch4 A |
| P02 | Customers at a McDonald's counter, Miles City, MT | dave_mcmt · CC BY 2.0 | ch1 D (used) |
| P03 | A McDonald's in Tokyo | Goat Tree Designs · CC BY 2.0 | ch1 E (used) |
| P04 | A burger in its box | pointnshoot · CC BY 2.0 | ch3 C (used) |
| P05 | A McDonald's restaurant building, Miles City, MT | dave_mcmt · CC BY 2.0 | ch4 A (used: beside the site model) |
| P06 | A burger, fries and a drink | herval · CC BY 2.0 | ch5 A (used: the example restaurant's food) |
| P07 | Drive-thru menu boards at night | dankeck · CC0 | ch6 D (used: one sale, two sides) |
| P08 | A McDonald's sign, Meriden, CT | JeepersMedia · CC BY 2.0 | not used (removed from photos.json in stage 4) |
| P09 | A McDonald's drive-thru | Clotee Pridgen Allochuku · CC BY 2.0 | not used (removed from photos.json in stage 4) |

All nine come from `assets/photos/` (earlier videos; credit files checked: CC BY 2.0 / CC0). None fetched (Openverse and
Wikimedia answer 429 here). No photo shows a worker as a victim or villain. Recreations (`photos.json` `recreations`):
R0 (the site model and everything in it), R0b (the units and the drawn explainers), R1 (the 10-K revenue table, ch1 B),
R1b (the 10-K lines of its own restaurants, ch3 B), R2 (the franchise term sheet, ch5 B: stage 3); stage 4 adds the
risk-factor page as R3 (ch6 C, a RECREATION).
