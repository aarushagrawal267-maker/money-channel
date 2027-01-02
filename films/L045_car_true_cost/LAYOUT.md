# L045_car_true_cost · LAYOUT (the world, the geometry, the stations, the turns, the finale)

## The world: THE GARAGE FLOOR AT FOUR
An American two-car garage's sealed concrete floor, seen from STRAIGHT ABOVE at four in the afternoon with the door open. Warm
low sun falls in as a long slanted patch over each station (its right edge crosses the top right of the frame, the door frame's
soft shadow beyond it); the rest of the floor lies in cool shade; dust drifts through the light (`items.SunLight`, alive from
frame 0). The floor is light sealed concrete (fine grain, small dark and pale aggregate specks, faint trowel arcs), cut into slabs
by saw-cut control joints between the stations. Between the rows a galvanised TRENCH DRAIN runs between two worn yellow painted
lines (under the burned captions); at each row's end a round floor drain and a coiled green garden hose (the turn crosses there).
Between the stations: a stack of tires, an oil drip pan, a red fuel can, a floor jack, a creeper, a coiled extension cord, a push
broom, a taped cardboard box, oil stains (`GarageBoard._prop_zone`, never inside a station's content box). At each row's start a
flattened CARDBOARD panel (J: the chapter's numeral sprayed through a stencil, title, sub; the numeral is sprayed SAFETY ORANGE as
the chapter starts), at its end another (U: the payoff, written on in black marker, the third line orange and underlined).

New for the channel (checked against films/*/STATE.md and pipeline/briefs/looks_used.txt on 2 Jan 2027): no garage floor seen in
daylight before. Not 148's "last Ambassadors under a garage bulb" (night, taxi panels, finger-wiped dirt), not 115's pegboard
shadow board (no pegboard here), not 111's used-car lot at night, 102's dashboard at night or 152's pool; not L038's assembly hall;
not L041's stairwell. No dealer showroom, no speedometer or odometer, no ticker.

## The units and the materials
- **1 TAPE SEGMENT = $100 A MONTH** (`F.UNIT`, said in 1A and 1E): every MONTHLY figure is a strip of vinyl floor-marking tape
  unrolled from its roll (`items.Tape`), printed with a joint every $100. Amounts compared share ONE linear axis from $0: a steel
  TAPE MEASURE whose yellow blade is printed in dollars (`items.TapeMeasure`; monthly axis $0-$1,100, 2.0 world px per dollar).
- The PRICE of a car is a lump, not a monthly figure: slate-blue tape on its own tape measure ($0-$60,000 over 2,000 px; no
  segments; `F.PRICE_TICK`). Never mix the two axes in one chart.
- AAA's six parts = six tape colours (`items.PART_RGB`; `F.PART_ORDER`, `F.PART_LABEL`): INSURANCE blue, FUEL yellow, MAINTENANCE +
  TIRES green, LOAN INTEREST violet, LICENSE + TAXES teal, DEPRECIATION charcoal. On the $1,072 tape the order is left -> right as
  in `F.PART_ORDER` with depreciation LAST ($703.46 -> $1,071.92 = `F.DEP_FROM`). Depreciation is a DASHED EMPTY BLOCK (the tape
  peeled away, `t_lift`) until it is named in III (stage 2 fills it charcoal with `style="ghost", t_solid=`).
- The payment is WHITE tape (`PAY_TAPE`); the hook's full cost is ORANGE (the accent) until II splits it into its six colours.
- Labels: black marker on masking tape (`MaskLabel`, Mansalva). Sources and dates: thermal RECEIPTS (`Receipt`, Sometype Mono, the
  first line the source; at most ~13 characters a line at w 590-620, ~21 at w 940). Headings: sprayed through a stencil
  (`Stencil`, Stick No Bills). Figures: `ctx.Land` / ch01's `land()` in Staatliches ("?" for each digit until the word).
- Questions: manila work-order tags (`WorkTag`). Generic car from above (`CarTop`: no badge, no grille, no plate).
- ONE accent: SAFETY ORANGE (236, 90, 14) (`ACC`; type on light concrete or paper in `ACC_DK`). INK (28, 28, 32), MUTE (66, 64, 62).
  Light look: `film.fade_out = 0`, `Veil` (redraws the floor), never `Shade`.

## The type (world px at the hold zoom 0.9105; 1 world px ≈ 0.455 px at 1080p; 20 px caps = the floor)
Stencil headings 120 · hero figures (fig) 150-170 · marker labels 66-76 · notes (condb) 66 (the floor is 64) · receipts (mono) 68-70
(the floor is 68) · tag questions (condx) 104 · computed labels (condx) 80-130. Measure long strings with `tools/long_film/L045/tw45.py`
(Mansalva and Sometype are WIDE: "MONTHLY LOAN PAYMENT" at 70 = 1,012 px; a receipt line at 70 = 40.8 px a character).

## The geometry (the scaffold is L040-L044's; `scene.py`, `items.py`)
- Row r = chapter r at y = (r - 1) × 3,000; rows go DOWN; odd chapters run RIGHT (station A at x = 0), even chapters LEFT (station
  A at x = 27,000). Stations c = 0..5 at x = c × 5,400. J / U panels in the end bays at x = -5,400 and x = 32,400.
- A station's content box: x ± 1,830, y - 800 .. y + 759 (the 74 % line at the hold zoom 0.9105; `ctx.frame` puts the box centre
  42 % down). Headings at (x - 1,830, y - 690). Nothing readable below y + 759; the trench drain at y + 1,405 sits under the captions.
- The disclaimer `F.EDUCATION` is fixed in the frame (top right, inside the top 5 %) from L(12) to the finale's start.
- Chart stations: tapes start at x - 1,400 (monthly: 2.0 px per dollar, $1,100 -> x + 800) or x - 1,400 (price: 2,000 / 60,000);
  the tape measure's case sits LEFT of $0 (x - 1,850 .. x - 1,470); the last tick's label is covered by the blade's tail (190 px).
  Receipts top right (x + 890 .. x + 1,830) or bottom right (y + 180 .. y + 750).

## The open loops (1B, `ctx.loops` = the three WorkTags' (x, y, letter))
A THE COST WITH NO BILL? -> answered in III (depreciation). B SMALLER PAYMENT, BIGGER WHAT? -> IV (the interest). C USED: REALLY
CHEAPER? -> V (the illustration). Each answer: a NEW small tag (or the same words on masking tape) and an orange `TickMark`.

## Stations per chapter
### I · THE PRICE OF ENTRY (lines 1-23, row 1, RIGHT) — BUILT (stage 1); see `chapters/ch01.py`'s docstring
1A hook (1-8: two tapes on one tape measure, $773 white / $1,072 orange, the 1.39× bracket, the dashed third) · 1B three questions
(9-12) · 1C the price (13-16: three dated KBB points, never a line; +31% in dollars) · 1D in Nov 2026 dollars (17-19: striped
inflation tape; level with 2019; 10% below the 2021 peak) · 1E the monthly payment (20-21: $553 -> $773, +40%) · 1F a used car
(22-23: the new price as a dashed outline, the used asking price $26,955; a generic car rolls in; NEXT: II).

### II · THE WHOLE BILL (lines 24-37, row 2, LEFT) — PLAN for stage 2
2A (24-27) the $1,072 ORANGE tape from 1A comes back and is RE-LAID in six colours as each part is named, on the monthly tape
measure (per month: insurance $174.83, fuel $216.50, maintenance $146.62, interest $98.67, license + taxes $66.83, depreciation
$368.50 dashed) OR per year with its own axis ($0-$13,000) — choose one and say the unit; each part lands on its word with a
receipt: AAA · YOUR DRIVING COSTS 2026 · 15 SEP 2026 + its own definition (insurance: full coverage, driver under 65, 6+ years, no
accidents, suburb or city; fuel: priced at $4.152 a gallon — never "a 12-month average"); line 27: an EIA receipt EIA · NOV 2026 ·
REGULAR · $3.82/GAL beside AAA's $4.15 (a fuel can / pump nozzle as the object). 2B (28-30) maintenance, interest, license + taxes.
2C (31-32) the dashed block $4,422 (no receipt: an EMPTY receipt spike); $12,863 a year · $35 a day · 86¢ a mile, with
`F.AAA_ASSUME` EVERY time. 2D (33) seven category tapes true to scale ($9,259 small sedan .. $16,449 half-ton pickup; the average
as a line; pickups carry work: no shaming). 2E (34) miles: $10,992 / $12,863 / $14,799 at 10k / 15k / 20k. 2F (35-37) medium sedans
EV / gas / hybrid side by side WITHIN the category only (AAA: not comparable with the overall average): fuel $712.50 / $2,215 /
$1,436, totals $13,662 / $10,582 / $10,204; the depreciation part glows as the biggest difference; NEXT: III.

### III · THE COST WITH NO BILL (lines 38-47, row 3, RIGHT) — PLAN for stage 2
3A (38-41) the dashed block filled charcoal at last: DEPRECIATION · $4,422 A YEAR · $22,110 OVER 5 YEARS · 34% (answer A: tag A
ticked); "paid when the car is sold, traded or written off" as a picture (a trade-in tag / a title envelope, generic). 3B (42-43)
KBB's average table as five tape lengths shrinking (84 / 72 / 61 / 52 / 45% of the value left; `F.KBB_LEFT`), label KBB CAR
DEPRECIATION PAGE · READ 1 JAN 2027 (the Short's $14,311 may be referred to as "the Short's figure" only). 3C (44-45) iSeeCars 41.8%
after five years (asking prices; range 9.6-63.1% by model; NO model names) beside KBB's "about 55%" and AAA's $22,110 ≈ 56% of its
MSRP: a spread, never one truth. 3D-3F (46-47) "no single true number" and the turn to the loan.

### IV · THE LOAN (lines 48-61, row 4, LEFT) — PLAN for stage 3
4A (48-49) Experian Q3 2026: $43,898 · 6.36% · 69 months (the formula once: payment = P × r / (1 − (1 + r)^−n), r = APR / 12).
4B (50-52) term shares (three 100% stacked tapes Q3 2024 / 2025 / 2026, the >72-month slice 29.0% -> 35.5%) and 19 in 100 payments
$1,000+ (a 10×10 grid of tape squares). 4C-4D (53-58) the grid 48 / 60 / 72 / 84 months, ILLUSTRATION (same rate every term):
payment tapes shrink ($1,038 / $856 / $735 / $649, monthly axis) and interest tapes grow ($5,936 / $7,464 / $9,022 / $10,609, their own
axis); $389 less a month, $4,673 more interest (answer B). 4E (59-60) value vs balance, ILLUSTRATION (`F.VALUE_VS_BALANCE`,
`F.CUSHION`: year marks only, computed points, labelled "average price, average loan, average depreciation; no taxes or fees
financed"). If $761 (the payment on the average loan) appears, say the average payment need not equal it. 4F (61) NEXT: V.

### V · THE BUDGET · USED OR NEW (lines 62-71, row 5, RIGHT) — PLAN for stage 3
5A-5B (62-65) BLS 2025: a 100-cell grid of floor squares (housing 33.9, transportation 16.5, food 13.0 ...), $13,492 = $1,124 a
month; all households, 1.9 vehicles; "one new car by AAA's measure ≈ a household's whole transport spend" after the explanation.
5C-5F (66-70) used vs new, ILLUSTRATION (every assumption on a receipt): two stacked tapes from $0, the same parts: new $64,315 vs
used $55,401 (depreciation $22,110 vs $12,798; interest $5,920 vs $6,316); the used repair block grows 1.5× ($59,800) and 2× ($64,199:
level). Answer C. NEXT: VI.

### VI · WHAT YOU CAN TAKE (lines 72-89, row 6, LEFT) — PLAN for stage 4
AAA's own sentence on a RECREATION card (line 72); the figures move (KBB monthly); Census ACS 2025 69.8% / 3.8% (Trafficjam.jpg,
public domain, is a lead); the set-aside piles (77-79: $149 a month for 5 years = $8,914 at 0%, ≈ $9,849 at an ASSUMED 4%, stamp
`F.NOT_ADVICE_SET_ASIDE`, the 0% line visible); 20/4/10 (80-82: "a commonly cited rule of thumb", versions differ; ≈ $116,000 vs
the MEAN household pre-tax income $110,847, ILLUSTRATION); six questions (83-89) as six work tags or six receipts.

## The turns
In the 2.8 s pause after each chapter the scaffold owns the camera: U panel (payoff written from E(last) - 1.60, the camera lands at
E + 0.55), a glide over the trench drain past the floor drain and the hose (zoom 0.46), the next J panel (its numeral sprayed orange
at L(next) - 0.30). Chapters keep their keys inside [L(first) - 0.3, E(last) + 0.4].

## The finale and the end screen (stage 4)
Lines 90-92 are spoken over the end-screen composition (the last 16.0 s; `meta.json` `end_screen`). Bring the hook back BIG: the
$773 white tape and the $1,072 tape, now in its SIX COLOURS with the depreciation block labelled (charcoal), on one tape measure;
key figures about 56 px cap height at 1080p; `F.AAA_ASSUME` and `F.EDUCATION` in the world; everything left of about 54 % of the
width; nothing enters the right 40 % in the last 16 s (the placeholder finale parks the whole floor 6-54 % across).
