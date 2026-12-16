# L019_costco: the master board plan

"How Costco Makes Money (It's Not the Groceries)". 16:9 long film, 1920x1080, 6:27.9 (387.85 s), 85 lines, 9 takes,
6 build chapters + a finale. Remake of `L001_costco`; every number lives in `facts.py` (the old spec's constants and
asserts, copied). Coordinates below are the ones `scene.py` computes; do not re-derive them.

## One look, one accent

- **Look: `charcoal`** (neutral black, reads as a concrete warehouse floor), photos graded `natural`. Why: the first
  long film (L018 airlines) was `night`: navy + gold, a route map. This one must look different at a glance: black
  and white with one red. A Costco is bare concrete, steel racking and white price signs, so the board is concrete
  and everything that matters is **white paper lying on it**: receipts, price signs, membership cards, cartons.
- **Accent: RED** `ctx.RED = (232, 38, 62)` (Costco red, a touch brighter so thin type reads on black) = **the
  membership**: the card's band, fees, the fee share of profit, renewals, and the pen (rings, strikes). `scene.py`
  makes red the kit accent (`S.accent`), so `Num` question marks, `hook()`, `Donut` default to it.
  **WHITE** `ctx.WHITE` (= `S.ink`) = products, sales, plain values. **GREY** `S.mute` = labels, costs, "the rest";
  solid greys `(196,194,190)` / `(150,150,156)` / `(104,104,110)` for neutral bars. Dark type only ON white paper
  or on a light bar (`items.PAPER_INK`, `shadow=False`). **No gold, no green, no blue** (they are L018's and the old
  renderer's colours). Something good for the viewer in chapter 6 is WHITE with a red ring, not green.
- **The idea: one trip through the warehouse.** The board is a warehouse floor plan seen from above. The camera is
  the shopping cart: in at the ENTRANCE (where the card is checked: the hook), down aisle 1, round the rack end,
  up aisle 2 ... six aisles, out at the checkout and the EXIT. The last shot is the whole floor plan with the
  cart's path drawn through it in red.
- **Recurring object: the membership card** (`items.MemberCard`, a generic drawing, no logo). It is the answer in
  chapter 1, the product in chapter 4, the question in chapters 5 / 6, and it pings at the entrance in the finale.
- **Paper, not charts.** Prefer the film's own objects over kit charts: `Receipt` (sums), `PriceTag` (any price or
  fee), `Boxes` (amounts as cartons on a pallet, on one honest scale), `MemberCard`, `Cart`, `Slip` (quotes, dated
  notes), then `Block` / `Rule` / `Arrow` for bars and lenses. Use `Donut`, `Bars`, `HBars`, `SplitBar`, `Versus`
  sparingly (chapter 1 already has one ring and one bar-with-lens).
- **No GeoMap.** The story does not travel; the 939 warehouses are dots in a field, not pins on a map.

## Geometry (world px; a frame at zoom z shows 3840/z x 2160/z)

- **Station** = one beat or a few beats: a box **3600 x 1600** (`ctx.SW`, `ctx.SH`). `ctx.frame(t, x, y)` frames one
  at zoom 0.90 with the block between 6 % and 72 % of the frame height.
- **Aisle** = one chapter: **6 stations in a column**, pitch **2700** (`ctx.PY`), aisle pitch **6000** (`ctx.AX`).
  Aisle n is centred on `x = (n - 1) * 6000`. Station rows are at `y = 0, 2700, 5400, 8100, 10800, 13500`.
  `ctx.st(ch, k)` = centre of station k **in visiting order** (k = 0 is where the cart enters): odd aisles (1, 3, 5)
  run DOWN (k = 0 at y = 0), even aisles (2, 4, 6) run UP (k = 0 at y = 13500). `ctx.down(ch)` tells which.
  `ctx.rect(ch)` = `(ax - 1900, -900, ax + 1900, 14400)`.
- **Racks** (pale outlines of pallets, `items.FloorPlan`): 1100 wide, centred between the aisles (x = 3000, 9000 ...),
  from y = -900 to 14400; single racks along the two side walls. At station zoom (0.90, frame 4267 wide) they are
  just outside the frame; they show in close-ups that look sideways, in every whip and in wide shots. Painted
  chevrons on the floor between stations point the way the cart goes (none under chapter 1's hook).
- **End floors**: 2300 deep (`ctx.END`) above the top row and below the bottom row: open floor for the U-turns.
  The **sign** of aisle n lies there, at the end the cart enters from (`ctx.sign_xy(n)`; top for 1, 3, 5, bottom for
  2, 4, 6): a red numeral 2050 high, a red `AISLE n` tag, the chapter title in two lines of 700.
- **Wall** `ctx.wall` = (-3500, -3500, 33500, 17000), door gaps above aisle 1 (ENTRANCE) and aisle 6 (EXIT).
  **Whole board** `ctx.board` = (-3500, -4600, 33500, 17000) = 37000 x 21600. A frame with the board on 60 % of its
  width is zoom about **0.062**.

| Ch | Sign title | Lines | Time | Aisle x | Direction | Enters at (k = 0) | Leaves from (k = 5) |
|---|---|---|---|---|---|---|---|
| 1 | THE TWO-CENT STORE | 1-17 | 0:00.4-1:11.7 | 0 | down | (0, 0), frame 0 | (0, 13500) |
| 2 | A FEE TO GET IN | 18-27 | 1:13.0-1:54.9 | 6000 | up | (6000, 13500) | (6000, 0) |
| 3 | PRICES ON PURPOSE | 28-38 | 1:56.2-2:47.9 | 12000 | down | (12000, 0) | (12000, 13500) |
| 4 | THE MEMBERSHIP MACHINE | 39-53 | 2:49.2-3:58.1 | 18000 | up | (18000, 13500) | (18000, 0) |
| 5 | THE FLYWHEEL | 54-69 | 3:59.4-5:06.8 | 24000 | down | (24000, 0) | (24000, 13500) |
| 6 | IS THE CARD WORTH IT? | 70-83 | 5:08.1-6:14.9 | 30000 | up | (30000, 13500) | (30000, 0), the checkout |
| Finale | (whole floor plan) | 84-85 | 6:15.6-6:27.9 | | | | |

```
        ENTRANCE                                                                  EXIT
 y -3500 +--      --------------------------------------------------------------      --+
         | 1 THE TWO-   .           3 PRICES ON    .           5 THE          .         |   signs of 1, 3, 5
 y  -900 | [k0] |rack| [k5] |rack| [k0] |rack| [k5] |rack| [k0] |rack| [k5 = checkout]  |
         | [k1] |    | [k4] |    | [k1] |    | [k4] |    | [k1] |    | [k4]             |
         | [k2] |    | [k3] |    | [k2] |    | [k3] |    | [k2] |    | [k3]             |
         | [k3] | v  | [k2] | ^  | [k3] | v  | [k2] | ^  | [k3] | v  | [k2]  ^          |
         | [k4] |    | [k1] |    | [k4] |    | [k1] |    | [k4] |    | [k1]             |
 y 14400 | [k5] |____| [k0] |    | [k5] |____| [k0] |    | [k5] |____| [k0]             |
         |      .  2 A FEE TO    .      .  4 THE MEMBER-  .      .  6 IS THE CARD       |   signs of 2, 4, 6
 y 17000 +------------------------------------------------------------------------------+
     x: -3500   0   3000   6000   9000  12000        18000        24000        30000   33500
```

## The camera's path

Inside an aisle the cart rolls station to station: every move is 2700 px along the aisle, a 1.0-1.2 s whip that
starts about 0.3 s before the line ends and lands about 0.5 s after the next line starts. A chapter does not need
all six stations (two beats can share one; a station can be re-dressed in place with `t_out`, as chapter 1's last
station is), but it MUST start on k = 0 and end on k = 5, because **`scene.py` owns the U-turn**: in the 1.3 s pause
between two chapters it adds one wide key (zoom 0.56) over the next aisle's sign, so the cart rounds the rack end
and the chapter title is read as a title card on the way. Chapter writers add no key for it.

## Heroes per chapter

**Chapter 1 (built, `chapters/ch01.py`)**
- A k0, lines 1-3: `hook(fmt="long")`: `Print` P01 (the storefront sign), the question, `ABOUT 2¢` in red, white pen
  ring; under it `Boxes`: 29.7 cartons (one = $10 billion) = $297B of products, then one 0.92 carton = $9.2B net
  profit, ringed in red.
- B k1, lines 4-5: a dashed card outline with "?" and a ring showing "??%"; the ring half-fills (51 % of operating
  profit), then the `MemberCard` drops into the outline; a red `Arrow` from card to ring.
- C k2, lines 6-7: COMING UP: `Print` P02 (the aisle), `Print` P04 (hot dog) with a `PriceTag` $1.50, a small card
  (WORTH IT FOR YOU?).
- D k3, lines 8-12: the `Receipt` prints (revenue, products, running costs, operating profit, ringed) beside one
  tall column of `Block`s on the same scale; push in (zoom 1.4) on the sliver left at the top: `3.9¢`.
- E k4, lines 13-14: the revenue bar with the fees as a red sliver ($5.9B = 1.9 %); its last 3.9 % opens through
  two dashed `Rule`s into a big block, the operating profit: FROM PRODUCTS | MEMBERSHIP FEES ≈ 51 %.
- F k5, lines 15-17: two pallets of `Boxes` (one carton = $1 billion): products 5.8 white, fees 5.9 red; the red
  stack is lifted away (ghosts), $11.7B struck, $5.8B lands. Then the station is re-dressed: a `Cart` struck out
  in red pen, an arrow, the card, a `PriceTag` $65.

**Chapter 2 A FEE TO GET IN (lines 18-27, 42 s)**: the aisle IS the timeline: a red line painted up the floor (a
`Rule` or `Trail` per leg, drawn as the cart moves), one year per station in huge type (size 600-800).
- k0, 18-19: `1976`; a `Slip` (paper card): PRICE CLUB / SAN DIEGO / SOL PRICE; a small warehouse in white line with
  a MEMBERS ONLY door (draw it with `Rule`s or a new item).
- k1, 20-21: SOL PRICE'S IDEA: two `PriceTag`s: a small one A FEE AT THE DOOR, a big one where cost fills almost
  the whole price (COST + A LITTLE); then a small loop of four words that turns (PAY TO JOIN, SHOP OFTEN, RENEW):
  keep it small, chapter 5 owns the big wheel.
- k2, 22: `1983`; `Print` P06 with the tag ARCHIVE PHOTO OF A COSTCO WAREHOUSE (it is NOT the first warehouse);
  SEATTLE as a label of the year, not of the photo.
- k3, 23: `1985`; `Print` P04 or P03 / P09 (the menu board that shows 1.50) + `PriceTag` $1.50 HOT DOG + SODA.
- k4, 24-25: `1993` two `Slip`s (PRICE CLUB, COSTCO) slide together, MERGED; then `939` and a field of 939 dots
  (`engine.DotField`) in three groups: US & PUERTO RICO 647, CANADA 115, OTHER COUNTRIES 177; END OF FISCAL 2026.
- k5, 26-27: one flat price line from 1985 to TODAY with the same `PriceTag` at both ends (the hot dog that never
  moves); a red pen underline on "the price is the point".

**Chapter 3 PRICES ON PURPOSE (lines 28-38, 52 s)**
- k0, 28-30: `Print` P03 (food court) or `HiPrint` P09 (push in on the 1.50); `Ping` rings from the price = free
  advertising; a tag MISTAKE? struck, a red tag MARKETING.
- k1, 31-32: two wide `PriceTag`-like bars: COST | MARKUP ≤ 14 % (MOST BRANDS) and ≤ 15 % (KIRKLAND SIGNATURE) with
  `Print` P05; a `Stamp` or tag REPORTED and the note `F.REPORTED` (always on screen with these two numbers).
- k2, 33-34: one dollar as a shelf of 100 cartons (10 x 10 `Boxes` or L018's `CentGrid`): 89 grey (TO SUPPLIERS),
  11 white (KEPT); FISCAL 2026.
- k3, 35-36: recreation R1: a `Slip` (white paper) with only the quoted phrase `F.Q_MARGINS` in serif, source line
  COSTCO FY2026 ANNUAL REPORT (FORM 10-K); a highlighter (`PenMark("highlight")`) follows the voice; red `Stamp`
  ON PURPOSE. Not a fake 10-K page: there is no full sentence to set.
- k4, 37: the 11 kept cartons again: nine go dark (STAFF, BUILDINGS, SHIPPING), two stay.
- k5, 38: `2¢` huge, white (the hook's number, now explained); a red arrow to THE DOOR.

**Chapter 4 THE MEMBERSHIP MACHINE (lines 39-53, 69 s)**: the card chapter; red everywhere it is earned.
- k0, 39-40: `84.1M`; three rows of small cards on one scale (2024 76.2M, 2025 81.0M, 2026 84.1M; one card = 2 or
  4 million), the new ones red: +7.9M.
- k1, 41-43: two big `MemberCard`s (GOLD STAR white, EXECUTIVE `dark=True`) with `PriceTag`s $65 / $130, PER YEAR,
  US; under them a dashed empty pallet and shelf (NO PRODUCT, NO SHELF); PAID FIRST with an empty `Cart`.
- k2, 44-45: 100 small cards in a grid, 92 flip to red (US & CANADA 92.3 %); a second grid or bar: WORLDWIDE 89.8 %.
- k3, 46-47: half the cards turn dark (EXECUTIVE, 42.3M OF 84.1M); a sales bar under them fills to 75.2 %.
- k4, 48-50: the two `PriceTag`s re-priced: $60 struck in red pen, $65 stamped (SEPT 1, 2024); $120 -> $130.
- k5, 51-53: fee income as two stacks of `Boxes` (one carton = $1 billion): FISCAL 2025 $5.3B, FISCAL 2026 $5.9B,
  +11 %; the half ring of chapter 1 again: KNOWN A YEAR AHEAD.

**Chapter 5 THE FLYWHEEL (lines 54-69, 67 s; lines 64-69 are the risks, YouTube chapter "What could go wrong")**
- k0, 54-57: the big wheel (new item: four stops on a ring, arcs with arrowheads draw on their words, the whole
  ring turns on "the loop starts again"): LOW PRICES, MORE MEMBERS, HUGE VOLUME, LOWER COSTS.
- k1, 58-60: two shelves: COSTCO, a few big cartons, <4,000 ITEMS PER WAREHOUSE; TYPICAL SUPERMARKET, crowded with
  tiny ones and NO number (the old spec has none); one carton grows into a pallet stack: BIGGER ORDERS.
- k2, 61-62: `Print` P07 or P02 (real pallets) with three tags; an arrow to a `PriceTag` whose price drops.
- k3, 63: `Print` P05 (Kirkland bottles), KIRKLAND SIGNATURE · COSTCO'S OWN BRAND.
- k4, 64-65: the risks: the renewal grid again with cards going to dashed outlines; the half ring cracked or
  dashed; two plain cards (RIVAL CLUBS, ONLINE BULK DELIVERY) closing in on one `Cart`.
- k5, 66-69: the $65 `PriceTag` on a ruler pushed up past a dashed line (TOO FAR?); two ticks JUNE 2017 and SEPT
  2024; then the card alone with a "?".

**Chapter 6 IS THE CARD WORTH IT? (lines 70-83, 67 s)**: every sum carries an EXAMPLE tag.
- k0, 70-73: the Gold Star card + a `Receipt`: EXAMPLE / YOU SAVE 5 % / $65 ÷ 5 % = $1,300 PER YEAR / ≈ $108 A MONTH
  (the narrator says "roughly a hundred and ten").
- k1, 74-76: the bulk trap: 36 rolls (a 6 x 6 grid, all ticked) against a tub half greyed and struck; PRICE PER
  UNIT USED.
- k2, 77-78: the EXECUTIVE card (`dark=True`), tags 2 % BACK and +$65 A YEAR; a spending ruler with the break-even
  tick $3,250.
- k3, 79-80: on the same ruler (or the next station): $2,000 -> $40 BACK, −$25 (grey); $6,000 -> $120 BACK, +$55
  (white, red ring).
- k4, 81: a product box with a hair-thin profit sliver beside a card: THE PRODUCT / THE RELATIONSHIP.
- k5 (the checkout), 82-83: three more plain cards fan out beside the Costco card (DELIVERY CLUB, GYM, SOFTWARE: no
  logos; the narrator names Amazon Prime); a low `PriceTag` with "?" and the word ACCESS.
  **From line 82 (6:02.9) to the last frame the RIGHT THIRD of the frame stays empty floor** (YouTube end-screen
  cards go there for the last 16 s, from 6:11.9): lay station k5 out in the left two thirds of its frame.

## The final composed pull-back (`chapters/finale.py`, lines 84-85, `ctx.t_final` = L(84) = 375.55 s)

One move from the checkout (station k5 of aisle 6, top right of the board) out to the whole floor plan: a zoom
about a fixed screen point (see `films/L018_airlines/chapters/finale.py` for the maths), arriving by "charges"
(about 378.5 s), then a held, slowly drifting frame to the end (tail 6.0 s; set `film.fade_out = 0.7`).
The final frame: **the floor plan fills the LEFT 60 % of the frame**, between about 14 % and 72 % of its height;
the right third is empty floor (end screen). What reads from that far (zoom about 0.062, so 1 world px = 0.03
screen px at 1080p; type must be 1100+ world px to read):
- `ctx.plan.lift_t = ctx.t_final` brightens the racks and walls; the six red numerals (2050 high) already read;
  the titles (700) are texture only: re-set the ones that matter larger, or leave them.
- **the cart's path**: one thick red `Trail` (width about 200, corner 1500) from the ENTRANCE down aisle 1, round
  each rack end, to the EXIT, drawn over about 3 s (points: `ctx.ax(n)` at y = -2150 and 15650 alternately, the sign rows).
- a `Ping` on the entrance, where the card is checked, on "charges you for the right to shop"; optionally a big
  `MemberCard` (w about 5000) lying at the entrance.
- the end label (red `Tag`, 5 % of the frame height) top left: HOW COSTCO MAKES MONEY; under the board the hook
  paid off in two figures: `≈ 2¢` PER $1 OF PRODUCTS and `≈ HALF` OF OPERATING PROFIT FROM MEMBERSHIP FEES ·
  FISCAL 2026.
Until `finale.py` exists `scene.py` uses a plain pull-back (`_placeholder_finale`).
