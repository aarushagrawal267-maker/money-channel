# L038_maruti_800 · LAYOUT (read STATE.md first)

## The world: THE LINE

An Indian car plant's assembly hall seen from STRAIGHT ABOVE on a winter morning. A pale, swept concrete floor
(`items.concrete_tex`, saw-cut joints every 2,700 px) crossed by long soft bands of sun from the north-light roof glazing
(`items.SunBands`, screen-blended, drifting slowly as the morning passes). ONE steel slat conveyor winds the length of the
hall in **six rows, one per chapter** (rows go DOWN; odd rows run left -> right, even rows right -> left); at each row's end
it turns down to the next row in a 180-degree bend (radius 1,500). The belt's slats RUN (150 world px a second along the
row's direction; `board.stop_t` can stop the line, e.g. when the last 800 leaves in VI). Above every row a jade-green
painted walkway with white edge lines and direction chevrons; each STATION is a work bay outlined in ochre floor paint
with corner gaps, its code (1A ... 6F) stencilled at the top left. Square concrete columns (ochre-painted bases) stand
between the belts of neighbouring rows; small props stand in the gaps between bays (a pallet with two crates, a parts
trolley with bins, stacked steel bins, a hose reel). Nothing on the board is a logo; no Maruti / Suzuki artwork.

New for the channel: no film used an assembly hall in daylight from above, a conveyor that winds row by row, car-shape
tokens in trays, cars under dust covers, a share rack, firebrick or Big Shoulders Stencil (147 was a factory floor AT
NIGHT with cable drums; 132 a bottling line at night; 144 a Himalayan road with km stones; 148 Ambassadors under a
garage bulb: all different).

**The courier**: one generic small car (`items.Courier`, cream, top view) rides the belt. During a chapter it parks at the
bay's far edge (x + 1,950 in the travel direction) under the camera, keeps up with each glide a beat behind, and runs
round the bend at every turn (scene.py builds its keys from the camera keys; a chapter may place it itself with
`ctx.hops.append((t, x, y, rot))`). It is drawn OVER the caption mask (z 96) because the belt is the bottom of the
frame; it parks clear of the centred captions. Stage 4 may paint it firebrick for the last 800 (line 77).

**THE UNIT**: ONE CAR SHAPE = 1,000 CARS (`items.draw_token`, a tiny die-cut generic car seen from above, nose up);
ONE TRAY = 40 SHAPES (8 x 5) = 40,000 CARS = India's whole car output in a year around 1983 (`items.TrayYard`). Every
count of cars is shown in shapes / trays: trays light (ghost outlines -> cream shapes) on their words; a fractional tray
holds whole rows of shapes from the top; DASHED trays (chalk outlines) are a goal or a plan, never real cars. Say the
unit on every station that counts cars (`F.UNIT_TOKEN`, `F.UNIT_TRAY`). Amounts compared side by side share one tray
size (1A: token 21 for both the 1983 tray and the 60.6-tray yard; 1E: token 70 for market and goal).

**ONE accent: FIREBRICK** (`FIRE` (180, 44, 36) for type on the floor, `FIRE_LT` fills, `FIRE_DK` type on cards) = the
colour of the last 800 (18 Jan 2014). Jade (walkways) and ochre (bay lines) are floor paint, never meaning. Ink:
`FINK` (stencil paint), `FMUTE` (small notes), `INK` / `MUTE` on cards, `GHOST` = an unlit stencil (laid out, not
readable). Drawn cars are generic shapes (`DRAWN_CAR` note where a big one appears).

**Objects** (physical things that move and change; cards only for labels and sources):
- `TrayYard` (trays of car shapes; `lit`, `dashed`, `glow`), `CarTop` (a big generic car parked in a bay),
  `CoveredCar` (an OPEN QUESTION: a car under a grey dust cover with a manila tag letter; `uncover_t` pulls the cover off),
  `ShareRack` (a horizontal 0-100 % steel rack with a firebrick slider at keyed levels, a dashed 50 % line, a ghost
  block, labelled marks below), `Tag` (a manila tag on a string: key tag, price tag; swings), `_Stamp` in ch01 (a rubber
  stamp slammed on), the running belt and the courier.
- `JobCard` (a manila job card on a hardboard clipboard: title pale from arrival, subs lit on their word),
  `Stencil` (floor-painted stencil type, worn; ghost until lit), `LitTxt`, `RecSheet` (a typed RECREATION sheet,
  Courier Prime, highlights on words: "Rs.", no ₹ glyph in that face), `kit.Txt` for small notes.
- Marks: `Ring`, `Ping`, `Bracket`, `Rule`, `Arrow` (all firebrick), `Veil` (an old station sinks back),
  `Flash`, `PayoffPlate`, `NumeralLit`, `type_fade`, `Disclaimer` (frame-fixed, unused so far).

**Type** (fonts/LICENSES.txt): `stencil` Big Shoulders Stencil Display 800 (headings, codes, plates; caps 0.80; has ₹ ≈ → ⅓ ½),
`fig` the same at 900 (hero figures), `cond` / `condb` / `label` Rajdhani SemiBold / Bold / Medium (labels, notes, cards;
caps 0.643; ₹ ≈ × · –; NO ½ ⅓ →), `mono` / `monob` Courier Prime (typed sheets), `hand` Kalam. Minimum sizes at the hold
zoom (0.91; 1 world px ≈ 0.455 px at 1080p): Rajdhani ≥ 70 (20 px caps; use 76-84 for notes), stencil ≥ 56, mono ≥ 76.

## Geometry (world px; a 16:9 frame at zoom z shows 3840/z x 2160/z)

- Row r (= chapter r) at y = (r - 1) x 3,000. Stations c = 0..5 at x = c x 5,400. Odd chapters travel RIGHT (station A
  at x = 0), even chapters LEFT (station A at x = 27,000): `ctx.st(ch, k)` gives the k-th station in VISITING order.
- A station's content box: x ± 1,830, y - 800 .. y + 780 (3,660 x 1,580). The bay's painted outline: x ± 1,900,
  y - 880 .. y + 830. The walkway: y - 1,080 .. y - 930. **The belt: centre y + 1,065** (slats ± 185, rails ± 238).
- Hold zoom **0.9105** (`ctx.frame(t, x, y, zoom=0.9105)` puts the box centre 42 % down): the frame shows y - 996 ..
  y + 1,376; the 74 % line is y + 759 (nothing readable below it), the 80 % line y + 901 (the caption mask `BoardBand`
  top 0.80); 5 % side margins at x ± 1,898; 7 % top at y - 830. Keep camera centres within ± 40 of the station.
- J / U plates: painted floor panels (light concrete, jade border) in the end bays at x = -5,400 (`X_LEFT`) and
  x = 32,400 (`X_RIGHT`); chapter n's U plate at the END of its row, n+1's J plate below it at the START of the next row.
  The belt's bends: at x = 34,750 (odd rows, bulging right) and x = -7,750 (even rows, bulging left).
- The world: `EXTENT` = (-11,050, -2,100, 38,050, 17,803); the floor is inset 700 / 500 (the hall's dark surround beyond).
- Final composition (`ctx.Z_END` ≈ 0.0368): the whole hall in the left 54 % of the frame (centre at 30 % / 38 %),
  above the captions; the right 40 % is the dark surround (the YouTube end screen's space).

## The turns (scene.py owns them; in each chapter's 2.8 s pause)

At E(last) + 0.30 the chapter's payoff is stencilled onto its U plate (kicker / line / firebrick accent line, a flash and
a small shake); the camera holds it (E + 0.55 .. E + 1.10, zoom 0.62), follows the belt's bend DOWN (zoom 0.46 at the
middle) to the next J plate, holds it (L - 0.45 .. L - 0.10) while its numeral is re-painted firebrick at L - 0.30; then
the chapter's first key at L + 0.35 .. 0.55. The courier runs round the bend in the same pause.

## Stations, per chapter (chapter 1 BUILT; II-VI a PLAN for stages 2-4: refine freely, keep the loops and callbacks)

**I · A FROZEN MARKET** (lines 1-22, row 1, RIGHT) — built, see STATE.md.
1A hook at true scale (the question; one tray = all of India around 1983 vs the 60.6-tray yard = Maruti Suzuki FY2025-26;
one tray = about 6 days) · 1B the car (generic), key tag 14 DEC 1983, price tag ≈ ₹47,500 + OTHER REPORTS ₹48,000–50,000 ·
1C three OPEN QUESTIONS (covered cars A B C; `ctx.loops`) · 1D 1981 two makers (photo P01) and one tray of 35-40 shapes ·
1E Maruti Udyog 1981, the goal 2.5 dashed trays · 1F the partner: the share rack (aim 40 %, offer 25 %, 26 %, ghost
40 % within 5 years), Suzuki's conditions ($200 million cap), SIGNED · SAT 2 OCT 1982, NEXT: II · THE CAR.

**II · THE CAR** (lines 23-33, row 2, LEFT; stage 2)
2A the survey (MORE THAN 90 % · 4 OR FEWER ON BOARD; Bhargava 2022): a big generic car with four seat marks lit; sized to the
need (a smaller outline inside a dashed larger one: an illustration) · 2B engine card 796 cc · 3 CYLINDERS · 39 BHP; FRONT-WHEEL
DRIVE · FRONT DISC BRAKES (Autocar Professional's list of firsts) · 2C 14 MONTHS on a date strip (2 OCT 1982 -> 14 DEC 1983,
COMPUTED); GURGAON (NOW GURUGRAM); the first buyer's typed card (name, Indian Airlines employee, lucky draw; nothing more,
no photo); the restored car at the headquarters (PTI) · 2D price in years of income: two bars of YEAR tokens 15.6 vs 1.6 on
one scale (World Bank, per person, COMPUTED; EARLY BUYERS WERE THE BETTER-OFF) · 2E ALTO K10 ₹3.70 LAKH · 22 SEP 2025 ·
2F NEXT: III · THE QUEUE. (`F.SURVEY_S`, `F.ENGINE_S`, `F.FIRSTS_S`, `F.MONTHS_TO_FIRST`, `F.INCOME_YEARS_S`, `F.ALTO_YEARS_S`,
`F.ALTO_S`, `F.SRC_ALTO`, `F.SRC_WB`; screen-only extras `F.PRICE_USD_S` ≈ $4,700, `F.PRICE_2025_S` ≈ ₹8.3 LAKH IN 2025 RUPEES.)

**III · THE QUEUE** (lines 34-47, row 3, RIGHT; stage 2) — pays OPEN QUESTION A
3A Suzuki's doubt (Bhargava recalls) · 120 shapes POUR from the belt into a queue on the floor (1 shape = 1,000 bookings:
1,20,000) · 3B the plan: 20 shapes lit (year one), 40 dashed (year two); 6× bracket; "they were shocked" (Bhargava recalls) ·
3C Toshihiro Suzuki's words (16 Nov 2026) on a typed card; **QUESTION A answered: a NEW `CoveredCar(..., "A",
uncover_t=...)` at 3C, its cover pulled off on the answer (two makers for decades; a new light car, cheap to run)**;
1C's covered cars stay covered · 3D 1E's 2.5 dashed trays come back FILLED (more than 1,00,000 a year within 5-6 years) ·
3E CAPACITY NOT RAISED UNTIL 1992–93 · NEEDED FOREIGN EXCHANGE; the queue stays long; “MORE THAN RS 1 LAKH” · AUTOCAR INDIA
(attributed: willing to pay) · 3F 1987 · 500 CARS · HUNGARY (500 cars = half a shape: show it as a shipping crate stencilled
HUNGARY 1987 · 500 CARS, not as tokens); the 800 milestones 1 LAKH (1986-87) / 5 LAKH (1992-93) on screen (PTI) · NEXT: IV.

**IV · THE SUPPLIERS** (lines 48-59, row 4, LEFT; stage 3)
4A crates of CKD kits (plain type: KITS FROM JAPAN · GURGAON) feed the line; Bhargava's exact words on a typed RECREATION
sheet ("reduce the level of global content in the car by about 93 percent within five years") · 4B supplier bays join the
belt with feeder roller lanes (the visual spine): BHARAT SEATS (1986) 14.81 % · SKH METALS (1986) 37.03 % · JAY BHARAT MARUTI
(1987) 29.28 % (annual report 2025-26) · 4C ≈ 225 VENDORS · DEC 2008 -> 450+ TIER-I SUPPLIERS · FY2025-26 · 4D a 100-coin tray,
91 lit: 91.06 % of inputs bought in India FY2025-26 (94.36 % FY2024-25; lower "largely on account of EVs") · 4E "the
foundation for global car companies as well" (Maruti 2008); MORE THAN $20 BILLION A YEAR (component exports, whole
industry, Bhargava 2023); service points outside the cities · 4F ≈ 83 % · CARS · ABOUT 1998 (Ward's) as a labelled dot ·
NEXT: V. (The 1980s localisation percentages are SECOND: left out.)

**V · CONTROL** (lines 60-74, row 5, RIGHT; stage 3) — pays OPEN QUESTION B
5A **the share rack of 1F returns** (same item, same scale): 26 % -> 40 % (1987) -> 50 % (1992) on the words · 5B 1997
ARBITRATION · SETTLED JUN 1998 (no names, no blame); market-share DOTS ≈ 83 % (≈ 1998) -> 56.8 % (2000) (Ward's: passenger
cars), never joined to later measures; LOW COST OF OWNERSHIP · ACCESS TO DEALERS (Bhargava) · 5C the slider to 54.2 % (May
2002): the rights issue (₹400 CRORE) the government renounced; CONTROL PREMIUM ₹1,000 CRORE · 5D JUNE 2003 · ₹125 · 10.68×
OVERSUBSCRIBED · 27.5 % sold; two tranches to institutions · 5E 10 MAY 2007 · 10.27 % · ₹2,360 CRORE: the government's last
share leaves; RENAMED MARUTI SUZUKI INDIA · 2007 · 5F 58.53 % · 31 MAR 2026; **QUESTION B answered: a NEW covered car "B"
uncovered** · NEXT: VI. (Do not draw the government's stake path: the sources do not add up.)

**VI · THE END OF THE CAR, AND THE LESSON** (lines 75-94, row 6, LEFT; BUILT in stage 4: `chapters/ch06.py`) — pays OPEN
QUESTION C
6A 2010 · LOSING POPULARITY: Autocar India's own sentence (13 Feb 2010) on a typed RECREATION card, its aspirations / Alto
lines marked on their words; the 800 parked, the Alto (ITS SIBLING) rolls up off the belt, a firebrick arrow BUYERS; the tag
THE 800 / NOT UPGRADED / FOR BS IV NORMS, BS IV EMISSION NORMS / APRIL 2010 ONWARD; 13 city tiles (ILLUSTRATION · NOT A MAP)
whose little cars drive out on "left", 13 BIG CITIES on "thirteen" · 6B (chapter VI's revealing move) arrives PUSHED IN low on
the line: Raman's words on a RECREATION card, a tag mirroring 1B's (THE LAST 800 / SAT 18 JAN 2014 / GURGAON PLANT /
'FIREBRICK RED' / TO SHILLONG), the courier on the belt under it turns firebrick on "Firebrick" and the line winds down
to a stop (`items.wind_down`; it stays stopped); it PULLS BACK to the whole run on 1A's scale: 73 trays = 29.2 LAKH (≈ 2.4
LAKH EXPORTED) beside one year of FY2025-26 sales, 60.6 trays = 24,22,713, = LESS THAN 15 MONTHS (COMPUTED ≈ 14.5) · 6C WHY
STOP MAKING IT?: Dhawan's words (AFP 2014) and just-auto's words (2014) on typed cards; **QUESTION C answered here** (line 80
asks "Why stop?"): a NEW covered car C uncovered as line 81 begins, ringed on "outgrown", ANSWER: THE COMPANY OUTGREW IT /
BUYERS · NEW NORMS · COST · 6D MARUTI SUZUKI NOW · DATED: 60.6 trays and 24,22,713 (FY2025-26), NET SALES ≈ ₹1.74 LAKH
CRORE, NET PROFIT ≈ ₹14,445 CRORE; QUARTER TO SEP 2026: A RECORD, 6,96,654 = 17.4 trays; two steel bars (net profit a year
apart), the gap hatched, −26.9% with the company's reason; the frame-fixed honesty line (6D-6E) · 6E ONE DAY'S MARKET VALUE:
a split-flap board ('?' until "four") ≈ ₹4.08 LAKH CRORE, AS OF 29 DEC 2026 · COMPUTED FROM THE NSE CLOSE with the arithmetic;
FOR EDUCATION ONLY · NOT INVESTMENT ADVICE and PAST RESULTS DON'T GUARANTEE FUTURE RETURNS painted in the world · 6F WHAT TO
TAKE AWAY: four lesson strips (2A's seat car, 2B's engine crate, 4D's coin tray, a tray of price tag / fuel can / spanner,
each beside a card lit on its line: SIZE IT TO THE NEED · BORROW KNOW-HOW · BUILD LOCAL SUPPLIERS · RUNNING COST COUNTS);
Bhargava's line spoken (his source only, a bracket, lesson 1 ringed on "needs"); THE LIMITS: four floor-painted caution panels
(PROTECTED MARKET · GOVERNMENT OWNER · TAX CONCESSIONS, REPORTED with Sorabjee's words as his view · TIMING); SURVIVORSHIP:
ANOTHER "PEOPLE'S CAR", LATER: BIG BOOKINGS, THEN IT FAILED beside a small car that stays covered; the arrow out LEFT.

**FINALE** (lines 95-96; BUILT in stage 4: `chapters/finale.py`): the turn onto U6 in line 94's 3.0 s gap (stage 1's payoff
stencilled at E + 0.1, held E + 0.50 .. E + 1.00), then ONE lift-off (E + 1.00 .. L(95) - 0.45, a zoom about a fixed point) to
the whole hall at `ctx.Z_END`, centred at `ctx.END_AT` (6-54 % across, 22-55 % down); every station's small type fades, the
veils lift, the legend card is left out; line 95: 1A's one tray glows firebrick on "Forty" (1983 · ALL OF INDIA above the hall,
a thin leader); line 96: the 60.6-tray yard glows on "six" (≈ 6 DAYS), the whole line glows softly on "many" and the supplier
lanes of IV glint; the closing rows (FOR EDUCATION ONLY · NOT INVESTMENT ADVICE / PAST RESULTS DON'T GUARANTEE FUTURE
RETURNS) under the hall at 65.5 / 69.5 %; from the end screen's start (L(95) - 0.4) NOTHING enters the right 40 % (measured on
the render); the courier (the last 800, firebrick) rests on row 6's belt at the hall's bottom left.

## Callbacks set up in chapter 1

(a) 1C's three covered cars (`ctx.loops`): answer A in 3C, B in 5F, C in 6B by uncovering a NEW `CoveredCar` there
(`uncover_t` on the answering word; ring it); 1C's stay covered. (b) 1A's single tray and 60.6-tray yard (token 21): 6B's
73 trays of 800s beside the yard, the finale. (c) 1E's 2.5 dashed trays: 3D fills them. (d) 1F's `ShareRack` (x0 = 27,000 -
1,600, x1 = 27,000 + 250 in row 1): V re-creates it at the same scale (1,850 px = 100 %) for the ladder. (e) The belt: II-VI
may let objects ride it (`Courier`-like keyed items), the line stops in 6B. (f) The tray/token item for every count of cars.
