# L037_retirement_number: LAYOUT (the world, the geometry, the stations, the turns, the finale)

Read STATE.md first. This file is the design every stage builds on. World px = 4K px at zoom 1 (a 16:9 frame at zoom z
shows 3840/z x 2160/z world px). Station 1A = (0, 0).

## The world: THE HOURGLASS SHELVES

One tall wall of honey-oak shelving seen STRAIGHT ON, in a quiet room in late-afternoon window light. Six long shelves,
one per chapter (rows go DOWN; odd rows run left -> right, even rows right -> left, as in L034-L036). The back of every
bay is a deep BOTTLE-GREEN painted plank wall (vertical tongue-and-groove, matte, a few chips); oak uprights between the
bays; a brass label rail along every shelf's front edge (the station code on a small brass plaque); a library ladder at
each row's far end; old books, a brass scoop and a linen sand bag stand on the shelves beside the uprights. Soft window
light lies on the wall in warm patches (with two mullion shadows) that drift slowly LEFT as the film goes on: the
afternoon passing (`items.WindowLight`). Calm, warm, reassuring; never a clock ticking down, never red.

THE IDEA: your retirement number is counted in YEARS OF SPENDING. **THE UNIT: ONE GLASS = ONE YEAR OF SPENDING**
(`items.GlassRow`, `items.draw_glass`): an hourglass with oak caps and turned pillars. Gold sand in the TOP bulb is money
still in the pot; sand that has RUN DOWN into the bottom bulb is spent (a paler beige, not the accent). A glass's worth
is ₹6 lakh (₹50,000 a month) in the rupee example or $40,000 in the separate US example: the same glass, because the
unit is a year of spending, not a currency (never a conversion). Amounts that are compared share one glass size or one
tube scale. Continuous levels (a pot, a yearly bill, a success share) are GRADUATED MEASURING TUBES on oak feet
(`items.SandTube`, `items.TubeRow`, `items.PctGrid`). Pours of sand (`items.Pour`) measure out a year's withdrawal.
Open questions are hourglasses LYING ON THEIR SIDES in oak cradles (time not yet started; `items.LyingGlass`); a question
is answered by standing a new one up (its sand starts to run).

- ONE accent: **SAND GOLD** (`SAND` fills; `SAND_LT` type on the green; `SAND_DEEP` type on cream cards / paper). It
  means money still there / the key figure. Never a gain / loss colour; nothing red except the one strike-through pen line
  in 1D (a correction, not a loss).
- Labels and sources: cream CARDS in brass holders (`items.Card`, laid out pale, lit on the word); headings and notes:
  cream SIGN-WRITING on the green (`kit.Txt`, `items.Paint`); quotes: typeset RECREATION pages (`items.RecPage`, Libre
  Caslon, real sentences only).
- The honesty line, fixed in the FRAME at the top right (3.3-5.3 % from the top): FOR EDUCATION ONLY · NOT FINANCIAL
  ADVICE · PAST RESULTS DON'T GUARANTEE FUTURE RETURNS (`items.Disclaimer`, added by scene.py from E(1) + 0.3 to
  L(108) - 1.2). World content therefore stays below 7 % from the top (it does at every station's hold).
- Type: Mukta SemiBold (cond: labels, notes, cards), Mukta ExtraBold (condb), Fraunces soft (fig: figures, the title
  question, J numerals), Libre Caslon Text (serif: RECREATION pages). No font but serif has ⅓ or →: `items.frac_text` /
  `FracTxt` for 33⅓, `items.Arrow` for arrows.
- New for the channel: no film used an oak shelving wall, green plank backs, hourglasses, sand or a ladder turn (106 used
  jars and taps; 177 a sandstone stepwell; L036 rooftops and water; L034 Kota stone and steel; L021 a ledger).

## Geometry (items.py constants)

- Row r = chapter r at y = (r - 1) * 3000 (`RY`). Stations c = 0..5 at x = c * 5400 (`CX`); uprights half-way between
  (x = (c + 0.5) * 5400, 200 wide). The J / U bays at x = -5400 and x = 32,400; the shelving's sides at -8100 / 35,100.
- A station's content box: 3600 x 1600 centred on it (y - 800 .. y + 800). **Its shelf's top surface is at y + 800
  (`SHELF_Y`): things STAND on it**; the shelf's oak front y + 800 .. y + 1010 with the brass rail at y + 870. The shelf
  above's underside is at y - 1990 (nothing there is seen at the hold zoom).
- Hold zoom 0.872-0.892 via `ctx.frame` (block centre at 42 % down): the frame shows about y - 1030 .. y + 1415. **The 74 %
  line falls at about y + 780: the shelf surface sits on it**, so objects stand ON the caption line and everything
  readable is above it. Readable content: x ± 1950 (5 % sides), y - 800 .. y + 780 (top 7 % .. 74 %). The station's head
  line at y - 640 (head 112), its note at y - 560 (80-84).
- Sizes that read (world px at hold zoom; one world px ≈ 0.44 px at 1080p): heads 112; hero figures 150-340 (fig);
  labels 84-110; notes 80 (the floor: Mukta caps 0.63 -> 22 px at 1080p); RecPage text 60-92 (serif caps 0.76: 64 ->
  21 px); card subs >= 80 (a card shrinks a long line to fit its width: make the card wider, never accept small type).
- Glasses: 1A uses w 96 / h 200 at a 112 pitch (33⅓ fit in 3730 px); the drawn glass scales with w / h.
- The far view (finale): the whole wall, `ctx.BOARD` = EXTENT; `ctx.Z_END` puts it 6-54 % across, above the captions.

## The stations

### I · WHERE 4% CAME FROM (row 1, RIGHT; lines 1-25; BUILT in stage 1: see STATE.md "What chapter 1 contains")
1A the hook (two rows of glasses, 25 vs 33⅓, true scale; ₹1.5 CRORE / $1,000,000 / ₹2 CRORE / the ₹50 LAKH gap) ·
1B three open questions (lying glasses A B C) · 1C the paper (RECREATION title page, push-in) and the test (51 start
years on a notched ruler; half stocks / half Treasury notes) · 1D the rule as a mechanism (the pot tube graduated in 25
years of spending pours YEAR 1-3: ₹6.00 / 6.36 / 6.74 lakh at 6%; "4% OF WHAT'S LEFT" struck) · 1E the 51 results
sorted (40 at the cap, 10 a pale 33-50 band, 1966 at 33; 4¼% at 28; the "absolutely safe" slip) · 1F Trinity (5 x 5
rack of tubes, the 4% column, 95%, "43 past periods counted, not a forecast").

### II · THE 25× SHORTCUT (row 2, LEFT from x = 27,000; lines 26-40; stage 2)
- 2A (26-28) A brass 4% weight turned upside down becomes 25× (1 ÷ 0.04 = 25, sign-written); then three rows of glasses
  on ONE scale: 25 (4%), 28.6 (3.5%), 33⅓ (3%) (`F.MULT_S`).
- 2B (29-32) The hidden assumption: 25 glasses on the shelf, a year strip 1-30 above them; each year one glass RUNS DOWN
  (`GlassRow(runs=...)`): 1/25 of the starting pot in today's money; ILLUSTRATION: returns = inflation; at 25 the row is
  spent and years 26-30 stand as five dashed EMPTY slots ("Not thirty. Twenty-five." `F.ZERO_REAL_YEARS`).
- 2C (33-36) Growth stretches it: sand poured back into the glasses not yet spent (the pot keeps earning) until the five
  slots fill: +1.3% A YEAR ABOVE INFLATION (`F.REAL_NEEDED_S`, steady-return arithmetic); the $ twin as two tubes on one
  year scale: 1 point above, ≈ 28.5 years; 2 points, ≈ 33.6 (`F.US_1PT`, `F.US_2PT`; ILLUSTRATION 3% inflation).
- 2D (37-38) The rule spends capital (glasses emptied, not just their growth); 3% (33⅓ glasses) lasts 30 years even at
  −0.7% real (`F.REAL_3_S`).
- 2E (39) real markets are not steady: a strip of uneven yearly-return cards (labelled ILLUSTRATION, no data).
- 2F (40) NEXT: III and the gold arrow out LEFT.

### III · THE ORDER OF RETURNS (row 3, RIGHT; lines 41-58; stage 2) — pays OPEN QUESTION A
- 3A (41-44) Two retirees A and B on two shelves-within-a-bay (two `OakLedge`s): 25 glasses each ($1M = 25 × $40,000);
  the same 30 return cards (−20, −10, −6, then +8 × 27; average 6%), then swapped end for end (`F.SEQ_RETURNS_S`).
- 3B (45-47) A: the bad years first; the glasses drawn down year by year (withdrawals growing 3%); A's run out in year 23
  (`F.SEQ_A_EMPTY_YEAR`). 3C (48-49) B: ends with ≈ $1.8 MILLION (≈ 46 glasses; `F.SEQ_B_END_S`). SAME RETURNS · SAME
  AVERAGE · OPPOSITE ORDER (show it one way: the voice says it; type something else). ILLUSTRATION · NOT REAL DATA.
- 3D (50-51) why: selling while prices are down; Bengen's "logical fallacy" sentence (`F.BENGEN_Q["fallacy"]`) on a
  RECREATION page. 3E (52-54) Morningstar (3 Dec 2025): nearly 70% of failures had lost money by year 5; after five good
  years only about a 4% chance (dated card). 3F (55-58) the worst start year: inflation over 25% in five years
  (Morningstar); even so 4% lasted 33 years (Bengen); **stand up a NEW LyingGlass "A" (stand_t) and ring it: loop A
  answered**; NEXT: IV.

### IV · WHAT RESEARCHERS SAY NOW (row 4, LEFT; lines 59-71; stage 3)
- 4A (59-61) Morningstar's six dated tubes on a 0-5% scale (never start at 3%): 3.3 / 3.8 / 4.0 / 3.7 / 3.9 / 4.1, each
  with its PUBLICATION month (`F.SRC_MSTAR`); 4.1% "a record for the annual report" (8 Dec 2026, via Bloomberg); a dashed
  line at 4% (Bengen 1994). Optional: the same as glasses (multiples 30.3 ... 24.4, `F.MSTAR_GLASSES`).
- 4B (62-63) why it moves: bond yields (10-year 4.15% -> 5.01% in 2026, `F.UST10_2026`) and share valuations.
- 4C (64-66) what it assumes: 30 years, a 90% chance, about 40% stocks; no taxes or fees; 1% fees: 3.9% -> 3.4% (Dec 2025).
  4D (67) 35 years: 3.5% (Dec 2025). 4E (68) Bengen now: 4.7% (Money.com, 15 Aug 2025).
- 4F (69-71) beyond the US: 17 small glasses for 17 countries, 4 lit (Pfau, Dec 2010; India not in the sample: never say
  "4% failed in India"); NEXT: V.

### V · INDIA (row 5, RIGHT; lines 72-86; stage 3) — pays OPEN QUESTION B
- 5A (72-75) two rows of 30 tubes (years 1-30) on ONE scale: India at 6% grows to ×5.42, the US at 3% to ×2.36
  (ILLUSTRATION rates, close to the World Bank 2000-2024 averages 6.1% / 2.6%); ₹50,000 a month -> ≈ ₹2.7 lakh;
  $40,000 a year -> ≈ $94,000 (`F.BILL_*`). Show ONE recent month only with its date if at all (Nov 2026: 6.17% vs 3.7%).
- 5B (76-77) the rupee example drawn down year by year (steady 7%, 6% inflation, no tax or fees; ILLUSTRATION): ₹1.5
  crore at 4% empties in year 29 (age 88); ₹2 crore at 3% holds ≈ ₹3.2 crore at 90 (≈ ₹56 lakh today) (`F.WORKED_*`).
- 5C (78-81) Saraogi (2022, working paper): nearly a third ran out early; Raju & Saraogi (2024): 3-3.5% = ≈ 29-33×
  (`F.SWR_X_S`); the author named only as the author; **stand up a NEW LyingGlass "B": loop B answered** (row B of 1A is
  the callback: the 3.5% tick and the 3% end).
- 5D (82-84) time: life at 60 18.3 years on average (SRS 2016-20) - an average, not a plan; 100 small markers (no people
  drawn as individuals: brass tokens or small glasses), 26 lit past 85; a couple 45 in 100 (independent lives assumed,
  labelled). 5E (85) EPS-95: 60% of 8.15 million pensioners under ₹1,500 a month (31 Mar 2025). No red, no sirens.
- 5F (86) NEXT: VI.

### VI · THE LEVERS AND THE LESSON (row 6, LEFT; lines 87-107; BUILT in stage 4) — pays OPEN QUESTION C
As built (`chapters/ch06.py`; STATE.md "What chapter 6 contains"): a brass SIGNAL-BOX LEVER per lever (`items.Lever`,
numbered 1-3, pulled over on its word) is the chapter's motif.
- 6A (87-92) THREE LEVERS; a NEW LyingGlass "C" stands up on "matter" (ringed; QUESTION C card, ANSWERED: LEVERS 1, 2 AND
  3); LEVER 1 on "flexibility"; Bengen's 1929 retiree (A 5% CUT IN 1930 / 20% MORE WEALTH BY 1949, two lying tubes 100 vs
  120); Morningstar (published Dec 2025) 3.9% steady vs up to 5.7% flexible on one 0-6% scale; TRADE-OFF: YEARLY SPENDING
  MOVES (eight glasses whose sand rises and falls, ILLUSTRATION); for line 92 Bengen's "controls completely: his spending"
  on a RECREATION page in the card's place.
- 6B (93-95) LEVER 2 · OTHER INCOME: two rows of 25 glasses (₹6 lakh / $40,000, separate examples) from which ≈ 4.2 and
  6¼ glasses lift away (`items.TrimRow`): ₹25 LAKH LESS POT / $250,000 LESS (COMPUTED at 4%).
- 6C (96-98) LEVER 3 · GUARANTEED INCOME (concepts only): twelve tubes, one per year, taller with prices; a brass rail
  pours a gold guaranteed share that first stays flat, then rises in step on "rises" (`items.ShareTubes`); SOCIAL SECURITY
  (US) / A YEARLY COST-OF-LIVING RAISE (Morningstar, 3 Dec 2025); EACH LEVER: A LOWER NUMBER OR A SAFER ONE.
- 6D (99-103) WHAT TO TAKE AWAY, a 2 x 2 of numbered lessons beside callback objects (one glass x 25; 1C's ruler of 51
  start years; 4C's tags YEARS / INFLATION / FEES; 5A's thermometer and 5C's 3-3.5%).
- 6E (104-106) START EARLY (two schematic rows) · REVIEW YEARLY (five glasses ringed one a year) · THE LIMITS (past tubes
  to a dashed TODAY line, dashed tubes with '?', a siphon: 1% fees 3.9% to 3.4%).
- 6F (107) A STARTING POINT, / NOT PERSONAL ADVICE over 1A's two rows (25× / 33⅓×); NOT_ADVICE + PAST_RESULTS painted in
  the world; the gold arrow out LEFT.

### The finale (lines 108-110; BUILT in stage 4: chapters/finale.py)
Line 107's 3.6 s gap: the turn onto U6 (stage 1's PAYOFF[6] sign-written), then ONE zoom about a fixed point to the WHOLE
WALL at `ctx.Z_END`, centred at `ctx.END_AT` (6-54 % across); every station's small type fades as it begins, the veils
lift, the board's legend card is left out. Line 108: 1A's two rows glow gold (25 on "Twenty-five", 33⅓ on
"thirty-three"); line 109: three glints (5A's thermometers on "inflation", 5D's tokens on "time", 6A's lever on
"flexibility"); line 110: 6D's one big glass glints and glows on "spend". From L(108) + 0.1 the closing rows FOR EDUCATION
ONLY · NOT FINANCIAL ADVICE / PAST RESULTS DON'T GUARANTEE FUTURE RETURNS under the wall (left of 53 %, 65.5 / 69.5 %
down). **End screen: the last 16.0 s from L(108) - 0.4: the right 40 % is the plain dark room** (the top-right honesty
line has faded by L(108) - 0.6; the end captions are centred under the wall).

## The turns (scene.py owns them; in each chapter's 2.8 s pause)
At E(last) + 0.30 the payoff is sign-written into the U frame at the row's far end (kicker / line / gold accent line,
`F.PAYOFF`; a later stage may override one with `PAYOFF_OVERRIDE` in its own facts block); the camera holds it at zoom
0.62 (E + 0.55 .. E + 1.10), slides DOWN beside the library ladder (zoom 0.50 mid-way) to the next row's J frame (the
chapter's numeral, title and sub), holds it while its numeral is re-painted gold (L(first) - 0.30), then the chapter
takes over at L(first) + 0.45 .. 0.55 on station A.

## Open loops and callbacks (set up in chapter 1)
- (a) **1B's lying glasses** A / B / C (`ctx.loops`): answered by standing up a NEW `LyingGlass(..., stand_t=)` at the
  answering station (3F, 5C, 6A) and ringing it; 1B's stay lying (the film moves on).
- (b) **1A's two rows** (25 vs 33⅓, `GlassRow`) are the film's frame: 2A re-uses the glass rows for 25 / 28.6 / 33.3, 5C
  points back to row B (the 3-3.5% band), the finale glows them.
- (c) **1D's pot tube graduated in 25 years of spending** is 2B's starting point (the 25 glasses run out at returns =
  inflation) and 5B's drawdown style.
- (d) **1E's TubeRow scale** (22 px per year) suits 2C's 28.5 / 33.6 years and 5B's ages.
- (e) **1F's PctGrid** style suits 4F's 17 countries (4 lit) and 5D's 100 markers.
- (f) RecPage style for Bengen's other sentences (3D "logical fallacy", 6A "his spending").
