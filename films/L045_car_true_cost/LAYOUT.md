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
- PER YEAR (chapter II, stage 2): a second tape measure printed per year, floor tape jointed every $1,000 (`F.S2_UNIT`); the
  categories' totals are grey vinyl, AAA's average orange. Percent tape measures in III (`F.PCT_TICK`): slate = value left,
  charcoal = lost (depreciation, named from 3A on).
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

### II · THE WHOLE BILL (lines 24-37, row 2, LEFT) — BUILT (stage 2); see `chapters/ch02.py`'s docstring and STATE.md
II speaks YEARLY dollars, so it has its own axis: a second tape measure printed PER YEAR, floor tape jointed every $1,000
(`F.S2_UNIT`); never one axis with monthly amounts (the one monthly figure is a note: = $1,071.92 A MONTH × 12 · COMPUTED).
2A per year (24-27: yearly tape measure pulled out; insurance $2,098 with AAA's profile, fuel $2,598 (17.32¢ × 15,000 · COMPUTED);
a red fuel can; AAA's PRICED AT $4.15/GAL beside EIA · NOV 2026 · REGULAR $3.82/GAL) · 2B three more parts (28-30: $1,760 with
11.73¢ × 15,000 = $1,759.50, a tire stack; $1,184 5-year loan, 15% down; $802, a blank plate tag) · 2C the whole bill (31-32;
the revealing move: pushed in, pull-back on "Altogether"; the hook's orange tape peeled off the five parts laid end to end in
PART_ORDER; the DASHED, UNNAMED block $4,422; five bills on a spike and an EMPTY spike (NO BILL); AAA'S TOTAL $12,863 · NEW CAR · 5
YEARS · 75,000 MILES · $35 / DAY · 86¢ / MILE) · 2D by type (33: seven grey category tapes + AAA's orange average, $9,259 ..
$16,449, 1/2-TON PICKUP) · 2E by mileage (34: $10,992 / $12,863 / $14,799, cost a mile) · 2F medium sedans only (35-37: three
generic cars; stacked tapes fuel first: $712.50 / $2,215 / $1,436, totals $13,662 / $10,582 / $10,204; the fuel saving boxed,
$1,502.50 COMPUTED; the dashed blocks glow $6,786 / $3,330 / $3,739; NEXT: III · THE MISSING BILL).

### III · THE COST WITH NO BILL (lines 38-47, row 3, RIGHT) — BUILT (stage 2); see `chapters/ch03.py`'s docstring and STATE.md
3A the sixth part (38-41: the block filled charcoal and named DEPRECIATION; answer A: a new small tag + an orange tick; AAA's
definition; $22,110 = the block × 5 true to scale; 34%; a trade-in tag tied to a generic car's mirror: SOLD · TRADED · WRITTEN OFF)
· 3B KBB value left (42-43: six separate rows, never a curve: 100 / 84 / 72 / 61 / 52 (no word) / 45%; KBB CAR DEPRECIATION PAGE ·
UNDATED · READ 1 JAN 2027) · 3C a second measure (44: iSeeCars 41.8% LOST peeled on its word, asking prices, KBB's 45% mark dashed)
· 3D by model (45: 9.6% / 41.8% / 63.1%, no model names) · 3E different measures (46: the revealing move: pushed in on three markers
41.8% ISEECARS / 55% KBB / AAA ≈ 56% (its own MSRP, COMPUTED), pulled back by 227.85 and still for 2.15 s; the 9.6-63.1% band
unrolls on "range") · 3F per month
(47: 1A's $773 white tape, 1B's tag B lit, NEXT: IV · THE LOAN).

### IV · THE LOAN (lines 48-61, row 4, LEFT) — BUILT (stage 3); see `chapters/ch04.py`'s docstring and STATE.md
4A (48-49) the average loan on a long thermal slip: $43,898 / 6.36% / 69.3 MONTHS (Experian Q3 2026, released 3 Dec 2026); the
formula ONCE in marker on masking tape · 4B (50-51) three dated 100% stacked term tapes in Experian's buckets (never a line): 35.5% /
29.0% (31.1%, no word) longer than 72 months · 4C (52) a 10 × 10 TileGrid, 19.08 tiles orange: 19.1% · ≈ 1 IN 5 (new-vehicle LOAN
payments of $1,000+) · 4D (53-58) the grid, ILLUSTRATION (same 6.36% rate every term; no fees or taxes financed): payments on the
monthly tape measure (copy the row above, then SHRINK: $1,038 / $856 / $735 / $649), total interest on a steel rule (GROW: $5,936 /
$7,464 / $9,022 / $10,609); −$389 A MONTH · COMPUTED; the 84-month excess boxed; answer B on tag B (INTEREST: +$4,673 · 84 VS 48
MONTHS · ILLUSTRATION) + tick · 4E (59) value vs balance at YEAR MARKS ONLY (ILLUSTRATION · COMPUTED; five separate rows; cushions
+$4,161 .. +$8,404; the 48-month loan paid off by year 4); IV's revealing push-in on the cushions · 4F (60-61) SOLD OR TRADED
EARLY?: a schematic with no figure; the car rolls away; a dashed SHORTFALL? block rolls onto a NEXT LOAN tape; NEXT: V.

### V · THE BUDGET · USED OR NEW (lines 62-71, row 5, RIGHT) — BUILT (stage 3); see `chapters/ch05.py`'s docstring and STATE.md
5A (62-63) EVERY $100 SPENT · 2025: a 10 × 10 TileGrid painted by category (BLS 2025: housing 33.9, transportation 16.5, food 13.0,
personal insurance + pensions 12.4, healthcare 7.9, all other 16.3 COMPUTED); $13,492 A YEAR; ≈ $1,124 / MONTH (÷ 12 · COMPUTED);
#2 AFTER HOUSING · 5B (64) what the average covers (explained before compared): BLS's $13,492 in its four parts; all households
(consumer units), new and old vehicles; 1.9 VEHICLES PER HOUSEHOLD · 5C (65) AAA's one new car $12,863 beside BLS's household
$13,492 on one yearly axis: ≈ 95% · COMPUTED; TWO DIFFERENT MEASURES · NOT A SUM · 5D (66-67) USED OR NEW · ILLUSTRATION: V's
revealing pull-back from the two cars to six assumption receipts · 5E (68-71) 5-year totals: two StackTapes in II's six colours on a
steel rule ($0-$70K): $64,315 vs $55,401; DEPRECIATION −$9,312 · INTEREST +$396; the used repair block grows × 1.5 ($59,800, gap
$4,515 ≈ half) and × 2 ($64,199, LEVEL ($116)); answer C (CHEAPER HERE, BY LESS THAN IT LOOKS · IT DEPENDS ON REPAIRS ·
ILLUSTRATION) + tick · 5F (71) 1B's three tags ticked; NEXT: VI · WHAT YOU CAN TAKE.

### VI · WHAT YOU CAN TAKE (lines 72-89, row 6, LEFT) — PLAN for stage 4
AAA's own sentence on a RECREATION card (line 72); the figures move (KBB monthly); Census ACS 2025 69.8% / 3.8% (Trafficjam.jpg,
public domain, is a lead); the set-aside piles (77-79: $149 a month for 5 years = $8,914 at 0%, ≈ $9,849 at an ASSUMED 4%, stamp
`F.NOT_ADVICE_SET_ASIDE`, the 0% line visible); 20/4/10 (80-82: "a commonly cited rule of thumb", versions differ; ≈ $116,000 vs
the MEAN household pre-tax income $110,847, ILLUSTRATION); six questions (83-89) as six work tags or six receipts.

## The turns
(Stage 2: the J3 panel's sub is ONE BLOCK · THREE MEASURES via `F.CHAPTERS_OVERRIDE`, so the block is first named on line 38's word.)
In the 2.8 s pause after each chapter the scaffold owns the camera: U panel (payoff written from E(last) - 1.60, the camera lands at
E + 0.55), a glide over the trench drain past the floor drain and the hose (zoom 0.46), the next J panel (its numeral sprayed orange
at L(next) - 0.30). Chapters keep their keys inside [L(first) - 0.3, E(last) + 0.4].

## The finale and the end screen (stage 4)
Lines 90-92 are spoken over the end-screen composition (the last 16.0 s; `meta.json` `end_screen`). Bring the hook back BIG: the
$773 white tape and the $1,072 tape, now in its SIX COLOURS with the depreciation block labelled (charcoal), on one tape measure;
key figures about 56 px cap height at 1080p; `F.AAA_ASSUME` and `F.EDUCATION` in the world; everything left of about 54 % of the
width; nothing enters the right 40 % in the last 16 s (the placeholder finale parks the whole floor 6-54 % across).
