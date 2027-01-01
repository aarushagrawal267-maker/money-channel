# L042_india_salary · LAYOUT (read STATE.md first)

## The world: THE PLATFORMS AT 7:40

A suburban railway station seen from STRAIGHT ABOVE in low morning sun, the hour India's workers of every kind share the
same platforms. Six long **ISLAND PLATFORMS** of weathered grey cement tiles (300 px tiles, grout lines, a tone per tile;
`items.plat_tex`), one platform per chapter (rows go DOWN; odd rows run left -> right, even rows right -> left). Each
platform is edged along both long sides by a **coping band**, a **white edge line** and a **mustard tactile strip** (raised
dots; a material, not the accent). Between the platforms the **TRACK** (dark ballast stones, grey concrete sleepers every 240
px, two bright steel rails): at the station zoom it is the bottom of the frame, under the burned captions. At each row's end
bay a steel **FOOTBRIDGE** (chequer-plate deck, railings, its shadow on the ballast) crosses the track to the next platform:
the turn between chapters walks over it. On the platform floor, **PAINTED MARKINGS** carry the data: boarding squares with a
simple standing figure in each (the people, in the old sign-painter's style), queue lanes with chevrons, arrows, type in
white paint, and key figures in **black on yellow painted blocks** (the station-board yellow). Between the stations: a
cast-iron bench with teak slats, a steel drinking-water cooler, a parcel handcart with jute sacks, bundles of newspapers
tied with twine, a stand of red fire buckets, and a pair of the canopy's cast-iron pillars whose long cool shadows lie
across the platform (`MorningLight`: warm sun pools over the stations). At each row's START a **BLUE ENAMEL PLATFORM BOARD**
(J: the chapter's Roman numeral, title and sub; white border, four screws; the numeral is pale and LIGHTS YELLOW as its
chapter starts, `NumeralLit`); at each row's END a black **TRAIN-INDICATOR BOARD** (U: the payoff slides into its three
slots as tin plates, the last one yellow, `IndicatorPlates`). Each station sits in a faint painted zone (dashed white
outline) with its code (1A ... 6F) painted small at the bottom left.

No railway logo, no real station name, no train brand, no rupee-note rain, no office-suit stock imagery, no company logos.
People are simple painted pictograms, never caricatures; no group is singled out by the drawing.

New for the channel (checked against `films/*/STATE.md`, `films/*/scene.py` and `pipeline/briefs/looks_used.txt`: the Short
looks and the long-film list): no film used a railway platform from above, tracks as the caption band, a footbridge turn,
enamel platform boards, a train-indicator board with tin plates, card tickets as open questions, painted figure pictograms as
units, or Kanit / Amiko / Karma type. (122 a goods railway line at dawn, 133 a post-office lobby with P.O. boxes, 172 an
airport departures hall, L036 concrete rooftops, L040 lipan clay, L041 terrazzo stairwell: all different.)

**THE UNIT: ONE FIGURE = 1 IN 100 WORKERS** (`F.UNIT`; about 62 lakh people each: 61.6 crore ÷ 100, COMPUTED, `F.UNIT_SUBS`).
The hundred appear three ways: the 10 x 10 grid of boarding squares (1A; the finale returns to it), three queue lanes true
to scale (1C: 56 / 20 / 24 figures, `FigureLane`), small 10 x 10 grids (1F). Figures carry their world's colour once named:
**SALARIED blue** (`SAL`), **SELF-EMPLOYED terracotta** (`SE`; unpaid family helpers a paler terracotta), **CASUAL green**
(`CAS`); unlit figures are pale outlines, a "?" on them means "not yet told". Say the unit on every station that counts
people. **Three worlds, three units, three objects** (1D, said on screen): a calendar MONTH page (salaried: wage/salary for
the preceding calendar month), a 30-DAY strip and a cash tin (self-employed: gross earnings in the last 30 days), one DAY
sheet (casual: earnings per day worked); three scale dials with their own unit faces (1E). They are NEVER on one axis, never
added, averaged or converted. Rupee amounts that ARE compared (same measure) sit on ONE labelled scale (later stages:
occupation bars, urban vs rural, women vs men, the tax line vs the salary; `TRUE_SCALE` lists them).

**ONE accent: SIGNAL YELLOW** (`ACC` (250, 206, 40)): the key figure (black type on a yellow painted block), the mark
(brackets, rules, arrows, the punch tick, strikes), the lit J numeral, the yellow tin plate. `ACC_DK` for type on cream
paper. Blue / terracotta / green mean the three worlds and nothing else. Cream-white paint `FINK` = type on the platform;
`FMUTE` = notes; `GHOST` = an unlit painted label.

**Objects** (physical things that move and change; labels only for sources):
- `FigureGrid` (boarding squares with figures: per-cell colour and lit time, a pulse wave, "?" on the unlit), `FigureLane`
  (a queue lane whose figures step in; `tint=(k, rgb, t)` re-tints a sub-part), `MiniGrid`, `SignBlock` (the hook's yellow
  block; slides and scales along keys), `PaintBlock` (a yellow patch rolled on: a figure `Land` sits on it, "?" before),
  `Ticket` (a card ticket printed with an OPEN QUESTION: printed pale, lit on its line; `punch_t` clips it: a bite, a hole,
  a yellow tick), `TicketRack` (the booking window's teak case), `MonthPage`, `DayStrip`, `DaySheet`, `CashTin`, `Dial`,
  `StrikeMark`.
- `Slip` (a manila label with a string hole; (x, y) = LEFT-CENTRE; subs hidden until lit), `SlipPale`, `Inlay` (paint type;
  `ghost=True` only for labels WITHOUT figures), `LitTxt`, `RecCard` (a typed RECREATION card in Karma: real words only),
  `kit.Txt` for notes.
- Marks: `Rule`, `Arrow`, `Bracket`, `Ring`, `Ping`, `Veil` (an old station sinks back), `Flash`, `IndicatorPlates`,
  `NumeralLit`, `type_fade`, `Disclaimer` (frame-fixed honesty line).

**Type** (`fonts/LICENSES.txt`, OFL): `fig` Kanit Bold (hero figures; caps 0.644; ₹ ≈ × · – → ½ ≠), `head` Kanit SemiBold
(headings, boards, dial faces), `cond` / `labelm` Amiko Regular, `condb` / `label` Amiko Bold (labels, notes, sources; caps
0.696; ₹ ≈ × · – ½ ≠; NO →: draw `items.Arrow`), `serif` / `serifb` Karma Regular / SemiBold (tickets, RECREATION cards;
caps 0.677; NO →). Minimum sizes at the hold zoom (0.9105; 1 world px ≈ 0.455 px at 1080p): Amiko ≥ 64 (20 px caps),
Kanit ≥ 68, Karma ≥ 66. Headings 96-110, hero figures 110-190, labels 70-84, notes 64-66.

## Geometry (world px; a 16:9 frame at zoom z shows 3840/z x 2160/z)

- Row r (= chapter r) at y = (r - 1) x 3,000. Stations c = 0..5 at x = c x 5,400. Odd chapters travel RIGHT (station A at
  x = 0), even chapters LEFT (station A at x = 27,000): `ctx.st(ch, k)` gives the k-th station in VISITING order.
- A station's content box: x ± 1,830, y - 800 .. y + 780 (3,660 x 1,580); its painted zone x ± 1,900, y - 860 .. y + 840.
  The platform's floor: y - 1,150 .. y + 960 (edge bands: coping, white line, tactile strip, 190 px each side); the track
  y + 960 .. y + 1,850 (`ctx.wood_y(ch)` = y + 1,405, the middle of the track; the footbridge crosses it at the end bay).
- Hold zoom **0.9105** (`ctx.frame(t, x, y, zoom=0.9105)` puts the box centre 42 % down): the frame shows y - 996 .. y + 1,376;
  the 74 % line is y + 759 (nothing readable below it), the 80 % line y + 901 (the caption mask `BoardBand` top 0.80; the
  edge band and the track below); 5 % side margins at x ± 1,898; 7 % top at y - 830.
- J boards / U boards (3,600 x 1,500) in the end bays at x = -5,400 (`X_LEFT`) and x = 32,400 (`X_RIGHT`): chapter n's U board
  at the END of its row, n+1's J board right below it at the START of the next row, the footbridge (1,500 wide) between them
  across the track. Platforms reach x = -8,100 .. 35,100; the world `EXTENT` = (-9,600, -2,450, 36,600, 17,805).
- Final composition (`ctx.Z_END` ≈ 0.0391): the whole station in the left 54 % of the frame (centre at 30 % / 38 %), above
  the captions; the right 40 % is the dark beyond the station (the YouTube end screen's space).

## The turns (scene.py owns them; in each chapter's 2.8 s pause)

From E(last) - 0.20 the chapter's payoff slides onto its U indicator board as three tin plates (kicker / line / yellow accent
plate, 0.40 s each, staggered); a flash strikes as the camera lands (E + 0.55); the camera holds it (E + 0.55 .. E + 1.10, zoom
0.62), glides DOWN over the footbridge (zoom 0.46 over the track) to the next J enamel board, holds it (L - 0.45 .. L - 0.10)
while its numeral lights yellow at L - 0.30; then the chapter's first key at L + 0.35 .. 0.55. Payoff texts are `F.PAYOFF`
drafts (a later stage may override one with `PAYOFF_OVERRIDE` in its own facts block; scene.py honours it).

## Stations, per chapter (chapter I BUILT; II-VI a PLAN for stages 2-4: refine freely, keep the loops, callbacks and facts)

**I · THREE WORLDS OF WORK** (lines 1-25, row 1, RIGHT, with the hook) — built, see STATE.md "What chapter I contains".
1A hook (the 10 x 10 grid, the yellow ₹22,699 / A MONTH block, 24 lit blue, the block slides beside them, "?" on the rest) ·
1B the open questions (three card tickets A B C in a teak rack) · 1C 61.6 CRORE, the unit, three lanes 56 / 20 / 24 · 1D three
objects, three units (month page ₹22,699, 30-day strip + cash tin ₹14,861 gross, day sheet ₹453) · 1E three dials, never one
scale (₹453 × ? DAYS = NOT KNOWN; the "+" struck) · 1F cities 48 / villages 14 in 100; ticket A punched (answer A); NEXT: II.

**II · AVERAGE VS TYPICAL** (lines 26-40, row 2, y 3,000, LEFT, stations from x = 27,000) — BUILT (stage 2; as built: STATE.md
"What chapter 2 contains"; the plan below was stage 1's). Pays OPEN QUESTION B.
- 2A (26) how an average works: an ILLUSTRATION (labelled, no rupee values): ten painted figures with bars, one very tall bar;
  the dashed yellow average line rises as the tall bar grows.
- 2B (27-30) the nine job groups (Table 51) as horizontal painted bars on ONE scale, the dashed yellow line at ₹22,699 (the
  overall average): ₹12,270 ELEMENTARY OCCUPATIONS ... ₹50,408 MANAGERS; a bracket ≈ 4.1× (COMPUTED); the 5 groups below the
  line ringed (5 OF 9). Line 30: a RecCard with MoSPI's note ("Estimates may be subject to high sampling fluctuations.",
  `F.SAMPLING`; RECREATION), `F.SELF_REPORTED`. Bars are group averages, not counts (say so small). Rule 5: no label may
  repeat 3+ consecutive words of the line being spoken (check every bar label and note with rule442.py).
- 2C (31-33) the ministry publishes averages only (no median; `F.RESEARCH`, `F.NOT_SALARY`, `F.SRC_WIL` from line 32).
- 2D (34-36) THE QUEUE OF 100 ADULTS: 100 figures in one line along the platform edge, sorted by income (WIL 2022-23); a
  marker at no. 50 (THE MEDIAN ≈ ₹1.05 LAKH A YEAR) and the AVERAGE ≈ ₹2.35 LAKH that only adults near no. 90 reach; bars on
  one linear axis (median 1.05, average 2.35, top-10% threshold 2.91, top-10% average 13.5; the top-1% average 53 lakh as an
  arrow off the frame "× 23 THE AVERAGE"); MORE THAN 2× (COMPUTED 2.2).
- 2E (37-38) the WIL quote on a RecCard (RECREATION; dated MAR 2024); a 100-cell bar split 15 / 27.3 / 57.7 (BOTTOM 50% /
  MIDDLE 40% / TOP 10%), `F.SRC_WIR` (58% in 2024); per person ≈ 19× (COMPUTED, screen only).
- 2F (39-40) **answer B**: a NEW `Ticket(..., "B", LOOPS["B"][:2], punch_t=...)` punched (B · ANSWERED / AVERAGE ≠ TYPICAL);
  NEXT: III · NOMINAL VS REAL; arrow out LEFT. (1B's three tickets stay unpunched; stage 4 may punch them in the whole view.)

**III · NOMINAL VS REAL** (lines 41-54, row 3, y 6,000, RIGHT) — BUILT (stage 2; as built: STATE.md "What chapter 3
contains"; the plan below was stage 1's). Pays OPEN QUESTION C.
- 3A (41-42) the salaried average as a line from 2022 = 100: ₹19,316 (2022) -> ₹21,455 (2024), +11.1%; (the 2023 point ₹20,408
  is real data: show it, no rolling label).
- 3B (43-44) prices (MoSPI CPI, calendar averages, `F.SRC_CPI`): 100 -> 110.9 (2024); the two lines lie on top of each other;
  REAL +0.2% (COMPUTED). Lines draw on between KNOWN yearly points only.
- 3C (45-47) 2025: pay 117.5, prices 113.3 (+5.8% vs +2.2%; OCT 2025: 0.25%); REAL +3.5% (COMPUTED); on line 47 the 2025 segment
  is marked `F.NOT_COMPARABLE` (a dashed segment / hatched year).
- 3D (48) ₹19,316 IN 2025 PRICES = ₹21,889 (COMPUTED) vs ₹22,699: three bars on one scale; the price part of the rise shaded.
- 3E (49-52) SIX YEARS ON (`F.SRC_OLD`: Jul-Sep 2017 vs Jul-Sep 2023, rural and urban separately, each deflated by its own CPI):
  small multiples: salaried urban +1.7% / rural +0.4% (ROUGHLY FLAT), self-employed −4.1% / −1.7%, casual +21.7% / +22.4% (from ₹294
  -> ₹497 and ₹232 -> ₹387 a day: a low base); all COMPUTED. Line 52: the IHD-ILO quote on a RecCard (`F.SRC_ILO`, 2012-22).
- 3F (53-54) **answer C**: a NEW ticket C punched (C · ANSWERED / BARELY, UNTIL 2025); NEXT: IV; arrow out RIGHT.

**IV · WHAT MOVES EARNINGS** (lines 55-67, row 4, y 9,000, LEFT) — stage 3.
- 4A (55-56) PLACE: salaried averages URBAN ₹26,247 vs RURAL ₹17,841 on one scale; ≈ 1.5× (COMPUTED 1.47); 1F's grids echoed.
- 4B (57) JOB: 2B's bars come back small (≈ 4× between group averages).
- 4C (58-61) GENDER, HONESTLY: women ₹18,353 vs men ₹24,217 (salaried averages, one scale); ≈ ₹76 PER ₹100 (COMPUTED);
  HOURS A WEEK 50.8 vs 42.9 (PLFS Statement 14); PER HOUR ROUGHLY 90 PER 100 (COMPUTED, rough: different questions); a label:
  GROUP AVERAGES · DIFFERENT JOBS, PLACES, HOURS · NOT "EQUAL WORK, LESS PAY". No caricature, no shaming.
- 4D (62-63) PAPERWORK (non-farm salaried employees, 2025, Statement 10): three 100-cell squares 58.2 NO WRITTEN CONTRACT / 47.3
  NO PAID LEAVE / 51.7 NO SOCIAL SECURITY; a ghost outline of 2024 (56.1 / 47.6 / 53.9) with `F.NOT_COMPARABLE`; 73.1% of non-farm
  workers in proprietary/partnership enterprises (screen only, optional).
- 4E (64-66) THE RULES ARE CHANGING: a generic appointment letter (ILLUSTRATION: grey rows, no invented words) on "letters";
  `F.SRC_CODES`; the floor wage: `F.SRC_RULES` (method only; no amount); the old ₹176 A DAY with `F.SRC_NFLMW`. No minister,
  no praise, no credit or blame.
- 4F (67) NEXT: V · THE TAX MIRROR; arrow out LEFT.

**V · THE TAX MIRROR** (lines 68-79, row 5, y 12,000, RIGHT) — stage 3. The VOICE says no year in lines 68-74 (chronology):
dates on screen only.
- 5A (68) MOST WORKERS NEVER FILE (no share computed: returns and workers are different counts and years).
- 5B (69-72) 6.37 CRORE INDIVIDUAL RETURNS (`F.SRC_ITR`); ≈ +90% SINCE AY 2013-14 (3.36 crore); a split bar: 3.47 CRORE UP TO
  ₹5 LAKH GROSS TOTAL INCOME (54.5%); the department's caveat on a RecCard ("This range of income includes individuals having
  income below taxable limit who may not be filing returns.").
- 5C (73-74) THE AVERAGE DECLARED ≈ ₹7 LAKH (FILERS ONLY); OVER 2.16 LAKH ABOVE ₹1 CRORE (`F.SRC_CRORE`).
- 5D (75-77) THE TAX LINE (`F.SRC_TAX`): two bars per month on one scale, ₹22,699 (the salaried average, 2025) vs ₹1,00,000 (₹12
  LAKH A YEAR ÷ 12); ≈ 4.4× (COMPUTED; different concepts: earnings vs taxable income, label both); ₹12.75 lakh for salaried
  with the standard deduction (screen only, optional).
- 5E/5F (78-79) NEXT: VI · QUESTIONS TO ASK; arrow out RIGHT.

**VI · QUESTIONS TO ASK** (lines 80-92, row 6, y 15,000, LEFT) — BUILT (stage 4; as built: STATE.md "What chapter 6 contains"; the plan below was stage 1's: 5F's teak rack of five slots stands at the right of 6A-6D and fills one ticket per question, a blue enamel board of three habits at the right of 6E-6F; `F.EDUCATION` printed in the world in 6F on "learning").
- 6A (80-82) FIVE QUESTIONS, THREE HABITS · NOT ADVICE; Q1 WHOSE? the three lanes return; **P01** (a market in India, CC BY
  2.0, `assets/photos/P01_india_vegetable_market.jpg`, crop 0.17,0.14,0.80,1.0) as the self-employed world with its credit
  line ("PHOTO: SHANKAR S. · CC BY 2.0 · A MARKET IN INDIA").
- 6B (83) Q2 WHICH MEASURE? 1D's three objects (month page, 30-day strip, day sheet).
- 6C (84) Q3 AVERAGE OR MEDIAN? 2D's queue with its two markers.
- 6D (85-86) Q4 WHOSE NUMBERS? three small plates: OFFICIAL SURVEY / RESEARCH ESTIMATE / TAX RETURNS; Q5 WHICH YEAR? BEFORE OR
  AFTER PRICES? 3B's two lines.
- 6E (87-89) THREE HABITS (painted as habits, never orders): the same kind of work, the same place (4A echoed); the paperwork as
  part of the pay (4D's squares: a contract, paid leave, a pension, health cover); MORE THAN HALF: NO WRITTEN CONTRACT (58.2%).
- 6F (90-92) once a year, pay against the consumer price index (3C's lines); A RAISE BELOW INFLATION = A FALL IN REAL TERMS;
  THE DATA: SELF-REPORTED · SAMPLED · DATED; the yellow arrow out LEFT; Veil at E(92) + 0.1.

## The finale and the end screen (BUILT in stage 4: `chapters/finale.py`; as built: STATE.md "The finale")

- The turn onto U6 (stage 1's payoff draft) and ONE lift-off to the whole station at `ctx.Z_END`, centred at `ctx.END_AT`
  (6-54 % across, the platforms 22-53 % down); every station's small type fades as it begins (`type_fade`), the veils lift.
- (as built: the hundred comes back ABOVE the station, 10 x 10, top left, with three rows count · figure · unit beside it and AVERAGES · PLFS 2025 · JAN-DEC 2025 over them; 1A ringed in the world on "true"; 1B's tickets punched; NO SUM · NO SINGLE FIGURE under the station on "never"; the closing rows on four lines at 63-72 %)
- Lines 93-95: the 100-figure grid comes back (above the station, or 1A ringed in the world), EVERY figure lit in its own
  colour with its own unit: 24 blue ₹22,699 / MONTH (line 93 "true"), 56 terracotta ₹14,861 GROSS / 30 DAYS and 20 green ₹453
  / DAY WORKED (line 94, on their words); line 95 "one number never described them all": no sum, no single figure.
- Closing rows under the station, left of 54 % (FOR EDUCATION ONLY · NOT FINANCIAL OR CAREER ADVICE / EVERY FIGURE DATED AND
  SOURCED / TAX RULES CHANGE).
- **End screen**: `meta.json` `end_screen` = the last 16 s, from L(94) - 0.4 = 445.828 to 461.828: nothing fixed in the right 40 % (assert in
  finale.py; measure on the render with endcheck35.py); `ctx.disclaimer` is off from `ctx.t_final`.
