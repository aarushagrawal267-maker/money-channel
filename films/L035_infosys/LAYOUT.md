# L035_infosys: LAYOUT (the world, the geometry, the stations, the turns, the finale)

Read STATE.md first. This file is the design every stage builds into. Stage 1 built the world, the scaffold and chapter 1;
chapters II-VI and the finale are as built by stages 2-4 (stage 4: VI, the finale, the 5E fix).

## The world: THE FOLD-OUT

How Infosys was built, printed and paper-engineered on ONE long concertina of card. The idea it carries: a company that
began as a blank strip with seven figures on it and grew, panel by panel, into something that had to be shared; the
"open books" of the story literally opened out. Nothing is branded (no logo, no real document drawn as if real); the
narrator never says "paper": the picture carries it, the printed cards carry the facts.

- **The table**: graphite-blue WOOL FELT (fuzzy fibre texture, `items.felt_tex`) under a warm LAMP (a soft pool over the
  upper left, cooler corners), seen from straight above. Paper offcuts, pencils and a bone folder (the creasing tool) lie on
  the felt BETWEEN the rows (decoration, never in a station frame).
- **The strip**: ONE concertina of warm cream COTTON CARD (`items.paper_tex`, fine tooth and fibres), 2100 tall, laid in six
  long rows (one per chapter; rows go DOWN; odd rows run LEFT -> RIGHT, even rows RIGHT -> LEFT), turned down at the row ends
  by DIAGONAL FOLDS (a corner square with the crease and the folded-under triangle shaded). Along each row the card is creased
  every 5400 px (valley / mountain alternately: a fine shadow line + a highlight), and each PANEL tilts a little (a soft
  light-to-shade gradient one way or the other): the concertina reads in every glide. It casts a soft shadow on the felt.
- **The stations**: ONE PANEL each (5400 wide; content box 3600 x 1600 inside a hairline printed frame; the station code
  printed small in mono at the frame's top left: 1A ... 6F). **Stations are built from paper objects that move and change**
  (a stopwatch dial with a split-pin hand, a true-scale dot field, a cut-paper telephone, a pull-out month strip,
  lift-the-flaps, paper-doll figures, a perforated sheet that tears, pop-ups, volvelles, pull-tabs): printed cards
  (`items.Plate`) only for labels and sources. Photos are tipped-in prints (paper corners or brass tacks, `items.Pins`).
- **The J / U panels**: at the row ends the card carries a printed DOUBLE-RULE frame (3600 x 1500). J = the chapter's title
  page: numeral (Eczar ExtraBold 600; re-inked CORAL as the chapter starts: `NumeralLit`), title (Eczar 250), sub (Plex 118).
  U = blank until the chapter's payoff is PRINTED on it as the chapter ends (`PaintMark`: kicker, line, the accent line in
  coral, inked left -> right; `F.PAYOFF`).
- **THE CHAIN** (the courier, `items.Chain`): seven paper-doll figures cut from one strip, holding hands: the founding team
  (identical figures, never portraits, never named on the chain). It waits on each panel's DOCK and walks (bobbing) along
  the card to the next panel while the camera glides; in the turns it walks past the U panel, down the fold and past the J
  panel. A small CORAL TAG over it shows the YEAR (`ctx.tags`): 1981 (1E). Planned: 1983 (2A), 1990 (2E), 1993 (III), 1999
  (V) ... Stage 3 may let it GROW (more figures: `Chain(n=...)` is fixed per film today; add a tags-like `grow` list in
  items.py if wanted: the company shared with the people who built it); the finale can lead it into the dot field.
- **ONE accent: CORAL** (a gulmohar flame red): `ACCENT` (226, 86, 58) fills, rings, marks, lit edges, tags, wedges, the
  founders' dots; `ACCENT_DEEP` (172, 46, 26) as TYPE on the card; `ACCENT_LT` on the felt. Coral = the key figure / the mark
  of the moment. Nothing else is coloured for meaning (no red / green for loss / gain). Ink-dark type (34, 36, 44) on the
  card; MUTE (106, 100, 92) for notes; DIMTXT / GHOST for laid-out-but-unlit things; CREAM on the felt.
- **The unit: ONE DOT = ONE PERSON** (`items.DotField`, pitch 3, dot radius 1.1, tiled from one dot tile; a flat printed
  tone when the dots are finer than 1.6 screen px, so no moire, the dots appearing as the camera pushes in). People compared
  side by side share one dot size and pitch, and the unit is said on every station that counts with dots. 1B: 3,28,594 dots
  (640 x 514, the last row cut short at 274), the first 7 coral (the founders, 1981). Planned: 4C about 480 -> about 2,200 IT
  professionals (FY1994 -> FY1998), 5D about 270 coral dots among 5,390 employees (31 Mar 2000), 5E a 100-dot grid with 99
  coral (9,767 of 9,831 offered options, Mar 2001) and the founders' 6 dots OUTSIDE it, the finale (1B's field again).
  Money is drawn as paper too (strips, squares, stacked blocks, one scale per comparison): 1F's sheet of 41 squares of ₹250.
- **Type** (fonts/<role>.ttf; all OFL, all with ₹; LICENSES.txt): `cond` IBM Plex Sans Condensed SemiBold (labels, notes;
  caps 0.698 em; it is WIDE for a condensed face, about 0.59 em a character with tracking: measure with
  `tools/long_film/L035/measure35.py`), `fig` Eczar Bold (hero figures, titles; caps 0.662), `sten` Eczar ExtraBold
  (numerals, printed payoffs, roundel letters; caps 0.666), `serif` / `serifb` Gelasio (printed RECREATION pages; caps 0.693),
  `mono` IBM Plex Mono Medium (codes, footers, recreations; caps 0.698), `hand` Caveat SemiBold (pencil notes; caps 0.61).
  `cond`, `serif` and `mono` have → ; `fig`, `sten` and `hand` do NOT (1D's first draft showed "¤" for → in `fig`): use
  `items.Arrow` or a colon.
- **New for the channel**: no film used a concertina, paper engineering, felt, a paper stopwatch, a true-scale dot field of
  people, paper-doll figures or this coral. Nearest: Short 107 (a 1980s desk under glass: not used), Short 140 (green-bar
  print room: not used), L021 (a paper ledger: columns of figures, not paper objects), L029's vermilion (a pump room). It is
  not a desk, not a wall, not a map, not a cut-away.

## Geometry (world px; a 16:9 frame at zoom z shows 3840/z x 2160/z)

- Row r = chapter r at y = (r − 1) × 4200; panels c = 0..5 at x = c × 5400. Odd chapters travel RIGHT (station A at x = 0),
  even chapters LEFT (station A at x = 27,000). `ctx.st(ch, k)` gives station k (0..5) in VISITING order.
- J panel of chapter n at the START of its row, U panel at the END: x = −5400 (left column) or 32,400 (right column).
  J1 = (−5400, 0); U1 = (32,400, 0); J2 = (32,400, 4200); U2 = (−5400, 4200) ... U6 = (−5400, 21,000).
- The strip: each row runs x −8100 .. 35,100 (y ± 1050); the folds' vertical runs are centred at x = 36,150 (after odd rows)
  and −9150 (after even rows), 2100 wide. Row 1 begins and row 6 ends at x = −8100 (cut ends). The felt: x −12,500 .. 39,300,
  y −3300 .. 24,300 (`items.EXTENT`); beyond it the dark (18, 20, 24) with a soft edge fade. The legend card lies on the felt
  at the bottom left.
- Station frame: `ctx.frame(t, x, y)` = zoom 0.899, the panel's centre at 42 % down (the card fills the frame; the felt shows
  only under the captions); nothing readable below y + 760 (the captions take the bottom ~20 %; checks use the 74 % line);
  text at least 5 % from the sides (x within ± 1920 at the station zoom; keep content inside ± 1800) and 7 % from the top
  (caps not above y − 840). At zoom 0.90 one world px is 0.45 px at 1080p: a 20 px cap height needs Plex ≥ 64, Eczar ≥ 68,
  Caveat ≥ 73 world px (76 is this film's note floor; Flap footers 66).
- **THE DOCK (keep it free on every panel)**: the chain waits at `ctx.dock(ch, k)` = (x ± 1300, y − 560) (+ for odd rows, −
  for even: the panel's DOWNSTREAM TOP corner). Keep x ∈ [x ± 800 .. x ± 1800], y ∈ [y − 800 .. y − 430] empty from the
  chain's arrival (chapter 1 keeps it free from 1E). The chain is 7 × 124 px wide (≈ 880), 230 tall, its tag above it.
- Glides: station to station is 5400 px along the card (about 1.0-1.4 s); keys: arrive L(first line) + 0.45, the last key
  of a station E(last line) − 0.05, the chapter's last key E(last) − 0.15.

## Chapter by chapter (stations; lines; open loops and callbacks)

**I · THE START** (lines 1-17, row 1, RIGHT) — BUILT in stage 1 (see STATE.md "What chapter 1 contains").
1A frame 0, the hook in TIME (1981 · ₹10,000 vs FY2025-26 · EVERY 0.18 s, the paper stopwatch, WHILE YOU WATCH) · 1B one dot
= one person: 3,28,594 dots, 7 coral, the push-in · 1C a telephone connection: the cut-paper phone, 12 months pulled out (≈ 1
YEAR), the two COPY flaps (closed until VI) · 1D the three OPEN QUESTIONS A / B / C (flaps, closed) and THE ROUTE (rings A, B,
C beside II, VI, V) · 1E 2 JUL 1981 · PUNE, the seven paper-doll founders with name tags, THE CHAIN peels off (1981) · 1F her
₹10,250 as 41 squares, 40 torn off (₹10,000 · 97.6%), the quote spoken, write-off?, ≈ $1,100, NEXT: II · THE WAIT.

**II · THE WAIT** (lines 18-34, row 2, LEFT; stage 2). Planned stations (refine freely; every object physical):
2A (18-20) PUNE -> BENGALURU: a paper route strip, BY 1983 (Murthy's note); N. S. RAGHAVAN · EMPLOYEE NO. 1 as a paper ID tag;
a cut-paper SCOOTER (generic, no brand drawn; A RENTED VESPA · 1983 in plain type, his words) that rolls a few cm on
'chauffeur'; the chain re-tagged 1983. 2B (21-23) THREE FOUNDERS IN THE US: three of 1E's figures slide onto a US-labelled
card (NILEKANI · MARKETING, TO 1987; DINESH, SHIBULAL · PROJECTS, ABOUT A DECADE: 1999 prospectus roles); ADVANCES FROM
CUSTOMERS as a paper receipt pad, sheets torn off (Computerworld 2006). 2C (24-26) THE LICENCE YEARS ON ONE SCALE: 1C's rotary
phone again with its 12-month strip (1 YEAR), a paper import form / crate with a 24-month strip (2 YEARS), a tiny ≈ 15 DAYS
strip (PARAPHRASE): three strips on ONE month scale. 2D (27-28) Murthy's 2001 sentences on a RECREATION page (Gelasio),
highlighted on 'interminable' and 'floundering' (the voice reads them; the page is the document). 2E (29-33) 1990 · AN
OUTSIDE INVESTOR: a sealed offer card; **OPEN QUESTION A answered**: 1D's flap A drawn again small, it OPENS (`Flap(open_t=)`)
on 'million': $1 MILLION (FORBES INDIA'S ACCOUNT · 5 JUN 2009); the founders' card torn half through, then NOT SOLD (a coral
stamp) on 'did not sell'; the chain re-tagged 1990. 2F (34) A YEAR LATER: a calendar leaf 1991 lifting, NEXT: III · THE
ISSUE; the arrow out LEFT into the turn.

**III · THE ISSUE** (lines 35-49, row 3, RIGHT; stage 2). 3A (35-37) 1991 · THE ECONOMIC REFORMS (no politics): a door cut
in the card that swings open (a pop-up) with Murthy's 'lifeboat' (KW 2001) on a small RECREATION page; the 2026 20-F's
sentence on liberalisation as a source line. 3B (38-40) FEB 1993 · ₹95: a GENERIC share-application form (RECREATION ·
EXAMPLE, no real form copied) with the price box; ₹95 = ₹10 FACE VALUE + ₹85 PREMIUM as two paper blocks on one scale (9.5 x
face value); ≈ $3.16 (FRED, COMPUTED). 3C (41-44) THE ISSUE ALMOST BOMBED: two separate, attributed cards: BUSINESS TODAY · 9
JAN 2011 ('almost bombed', 'too high for an obscure company', MORGAN STANLEY PICKED UP 13%: a 13 % wedge cut out of a paper
disc) and FORBES INDIA · 2 FEB 2015 (NEMISH SHAH'S ACCOUNT: UNDERSUBSCRIBED; ENAM HAD TO CONVINCE INVESTORS): never merged. 3D
(45-47) $4.4 MILLION (1999 prospectus) ≈ ₹13.2 CRORE (COMPUTED); LISTED · JUN 1993; a paper bundle of 100 SHARES = ₹9,500
(keep it: it returns in VI); P04 (BSE tower) is OPTIONAL here only with a true caption (photos.json). 3E (48) ELECTRONICS
CITY · ≈ 5 ACRES · 1993: a plot cut out of the card with surveyor's string (1999 prospectus). 3F (49) NEXT: IV · THE MODEL;
the arrow out RIGHT.

**IV · THE MODEL** (lines 50-62, row 4, LEFT; stage 3). 4A (50-52) THE GLOBAL DELIVERY MODEL: a project card CUT into pieces
(scissors line drawn on), most pieces sliding to an INDIA card and a few to a CLIENT SITE card at the same time; Infosys's
2004 sentence on a RECREATION page. 4B (53-54) 68% OF BILLED PERSON-MONTHS IN INDIA · FY2004 (a 100-square paper grid, 68
coral) and 82% OF REVENUE FROM NORTH AMERICA · FY1999 (a split paper bar). 4C (55-58) REVENUE ON ONE SCALE: paper bars FY1994
$9.5M (UNAUDITED, RESTATED) · FY1998 $68M · FY1999 $121M; the dot unit: ABOUT 480 -> ABOUT 2,200 IT PROFESSIONALS
(dots; 'IT professionals', not employees). 4D (59-61) Y2K: 23.3% OF FY1998 REVENUE -> 6.3% IN FY2000: a paper slice that
shrinks (helped, then faded). 4F (62) NEXT: V · THE SHARE; the arrow out LEFT. (4E is free: stage 3 may split 4C.)

**V · THE SHARE** (lines 63-78, row 5, RIGHT; stage 3). 5A (63-65) 1994 · ONE OF THE FIRST EMPLOYEE STOCK OPTION PLANS IN
INDIA: a printed option certificate (GENERIC, RECREATION) at ₹100 · FIVE-YEAR VESTING · BELOW THE MARKET PRICE; the seven
founder figures stand OUTSIDE its border: FOUNDERS NOT ELIGIBLE (1999 prospectus). 5B (66-67) OPEN BOOKS: a ledger page
that opens: US ACCOUNTING FROM FISCAL 1995 · QUARTERLY AUDITED RESULTS FROM FISCAL 1998 · 'ONE OF THE FIRST' (never 'the
first'). 5C (68-70) 11 MAR 1999 · NASDAQ · $34 PER ADS (2 ADS = 1 SHARE THEN); P02 tipped in (A LATER PHOTO); the 20-F's
words on a RECREATION page (the voice reads them); $70.38M; MARCH 1999 LOW $37.375 > $34. 5D (71-73) **OPEN QUESTION C
answered**: about 270 coral dots among 5,390 (dots at 1B's scale) · DOLLAR-EQUIVALENT MILLIONAIRES · LETTER OF 11 APR 2000;
'a huge success' on a RECREATION page; ATTRITION 9.2% · FY2000. 5E (74-75) 9,767 OF 9,831 · MAR 2001: a 100-square grid, 99
coral; outside it (stage 4's fix) the Annual Report 2001's sentence on a short RECREATION slip, no headcount drawn. 5F (76-78) FY2004 $1,062.6M: PAST
$1 BILLION · 23 YEARS (a paper bar crossing a printed $1B line); ≈ $23 MILLION ONE-TIME INCENTIVE FOR EMPLOYEES; NEXT: VI ·
TODAY; the arrow out RIGHT.

**VI · TODAY** (lines 79-97, row 6, LEFT) — BUILT in stage 4 (see `chapters/ch06.py`'s docstring and STATE.md "Done (stage 4)").
6A (79-81) P01 tipped in (INFOSYS, BENGALURU · 2013); $100 BILLION · 24 AUG 2021, four numbered pennants (the 4th coral: THE 4TH
INDIAN COMPANY · BUSINESS TODAY); FY2025-26 · ₹1,78,650 CRORE · $20,158M, a revenue strip with a coral profit slip to scale,
PROFIT ₹29,474 CRORE. 6B (82-84) a growth scale with a slot: FY2025-26 3.1% marked, a paper slider pulled to 1%–2% (GUIDANCE FOR
FY2026-27 · FORECAST OF 23 OCT 2026); ≈ ₹4.43 LAKH CRORE · AS OF 28 DEC 2026 · COMPUTED FROM THE NSE CLOSE AND THE SHARE COUNT;
$100B vs ≈ $47.4B as two paper squares on one scale (area). 6C (85-89) **OPEN QUESTION B answered** with every caveat in the
same panel: PAST RETURNS ≠ FUTURE RETURNS (a tag), flap B ringed and opened (≈ ₹11.2 CRORE · PRICE ONLY · COMPUTED · NOMINAL ₹ ·
AT THE 28 DEC 2026 CLOSE), 3D's bundle, a paper staircase of nine dated steps to 1,02,400 SHARES (FY94* second-hand), A
SURVIVOR: ONE OF THE FEW / MOST 1993 ISSUES DID NOT, ≈ 35% FALL · 16 JAN → 28 DEC 2026, MARKET VALUE $100B → ≈ $47.4B. 6D (90-94)
1C's YOU CAN COPY flap opens; four lesson cards pulled out of it (OWNERSHIP, SHARED / PATIENCE: 12 YEARS · 23 YEARS / OPEN BOOKS /
A SKILL, SOLD ABROAD), each with a small copy of the object that taught it (5E's grid, year tabs, 5B's ledger, 4B's disc). 6E
(95-96) 1C's YOU CAN'T COPY flap opens: TIMING (a lifebuoy: THE 1991 REFORMS, a punched card: Y2K, a paper globe: INTERNET
BOOM); SURVIVORSHIP: fifty small cards turn face down, one left lit (FEW GET THIS FAR · ILLUSTRATION · NOT A COUNT). 6F (97) THE
PAST IS NO FORECAST: a card printed with the fold-out beside a face-down card that turns over to '?'; NOT A RECOMMENDATION
stamped; F.DISCLAIMER; the arrow out LEFT. (Line 97 has its own panel, 6F, so no panel of the far view is empty.)

**FINALE** (lines 98-99) — BUILT in stage 4 (`chapters/finale.py`): line 97's 3.6 s gap is the turn onto U6 (stage 1's PAYOFF[6]
printed) and ONE lift-off to the whole fold-out (`ctx.Z_END`, centred at `ctx.END_AT`, 6-54 % across); every station's small
type fades as it lifts. Line 98: 1A's stopwatch and ₹10,000 glow coral ("Ten"), 1F's forty squares ("savings"); above the
fold-out 1981 · ₹10,000 / HER SAVINGS · HER ACCOUNT, 2024. Line 99: 5D's staff dots and 5E's grid glow ("shared"), 1B's dots
and THE CHAIN at the end of the strip ("people", where seven more identical figures join it); ≈ 270 STAFF DOLLAR MILLIONAIRES ·
APR 2000 under it ("built"); F.DISCLAIMER on two rows under the fold-out (26 px caps, 69 % / 72.5 % down, left of 54 %).

## The turns (scene.py owns them; chapters never key the camera in the 2.8 s pause)

E(last) + 0.30: the payoff is printed on the U panel (`PaintMark` + a soft `Flash`); the camera holds the U panel
(E + 0.55 .. E + 1.10, zoom 0.62-0.63, the panel at about 40 % down), follows the fold DOWN to the next J panel (one row lower)
and holds it (L(next) − 0.45 .. − 0.10) while its numeral is re-inked coral (L(next) − 0.30). The chain walks along the card's
top margin past the U panel, down the fold and past the J panel (`turn_keys` in scene.py). Chapter n's last station ends with
a coral `Arrow` out along `ctx.along(n)` at the dock's height and a `Veil` (0.30) that sinks the panel back.

## The finale and the end screen

`meta.json` `end_screen` = the last 16.0 s, from L(98) − 0.4 (`tools/long_film/L035/set_tail35.py` sets the tail). From its
start the whole world sits LEFT of the middle (its centre at `END_AT` = 30 % across, 39 % down; about 6-54 % across, above the
captions: asserted in scene.py) and NOTHING enters the right 40 % of the frame (the dark beyond the felt). The placeholder
finale in scene.py already makes this composition; stage 4 replaces it with `chapters/finale.py` and checks the right 40 %
(`endcheck` in L034's tools).
