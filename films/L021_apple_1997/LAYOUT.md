# L021_apple_1997: the master board plan

"Apple in 1997: How a $1 Billion Loss Became a Comeback". 16:9 long film, 1920x1080, 74 lines, 6 takes = 6 build
chapters + a finale (lines 73-74). Remake of `L014_apple_1997`; every number lives in `facts.py` (the old spec's
constants and asserts, copied). Coordinates below are the ones `scene.py` computes (`ctx.*`); do not re-derive them.
Line times: `beats.md` / `ctx.L(i)`; the chapter table with times is in `STATE.md`.

## One look, one world, one accent

- **Look: `paper`** (a warm light desk), photos graded `natural`. Why: the three long films before this were `night`
  (L018: navy + gold, a route map of gates), `charcoal` (L019: black concrete, Costco red, a warehouse floor plan) and
  `blueprint` (L020: white lines on blue, green, a running track). This one is LIGHT: black and red INK ON PAPER.
- **The world: Apple's books.** ONE huge accountant's ledger sheet lies on the desk (`items.Ledger`): cream paper, pale
  blue ruled lines, double red column rules. It has **six entries (bands), one per chapter**, each read left -> right
  like a line of a ledger. Left of every entry is the **margin column** (the entry's number, its title, its dates);
  right of it is the **money column, THE BOTTOM LINE**: the chapter's net income in $ millions, inked by `scene.py` at
  the end of the chapter: (1,045) FISCAL 1997 · (708) JAN–MAR 1997 · (161) JUL–SEPT 1997 · 47 OCT–DEC 1997 · 309
  FISCAL 1998 · 132,175 FISCAL 2026 (`facts.BOTTOM_LINE`). Read top to bottom, the money column IS the story.
- **The metaphor: red ink -> black ink.** A loss is written in RED, in parentheses (the accountant's way); a profit
  in BLACK, a total with a double rule. The film moves Apple's bottom line out of the red. Second motif, the film's
  unit of time: **days** (`items.DayCells`, one square = one day): the 1997 loss earned back in under 3 days (ch1 B),
  "90 days" from bankruptcy, his memory (ch1 E), 31 days of supply cut to 6 (ch5 E), the runway in months (ch6 E).
- **Accent: RED** `ctx.RED = (190, 34, 28)` = losses, cuts, warnings, the red pencil (rings, underlines, arrows,
  stamps, hatching of money lost). **BLACK INK** `ctx.INK` = everything plain: figures, profits, bars, labels.
  **GREY** `ctx.MUTE` = small labels, notes, sources. **No gold, no green, no blue type** (the iMac photo brings its
  own blue). `scene.py` makes red the kit accent, so `Num(spin_from=)` question marks breathe red.
- **Paper on the paper.** Real-looking documents are white slips lying on the sheet: `Excerpt` (a typeset page of
  a filing / release / article with ONE real passage in serif), `QuoteSlip` (a quote), `NameCard` (a person or a
  company: names in serif keep their lowercase: NeXT, iMac). Photos lie flat (`Print(pin=False, border=0.025-0.03)`).
- **Type**: `cond` (Bebas Neue, CAPS ONLY: "iMac" renders IMAC, "NeXT" renders NEXT, which reads as the word
  "next": write NeXT only in `serif` (NameCard name, Excerpt, `Txt(font="serif")`); in cond write e.g. "THE $427M
  BET"), `serif` = Liberation Serif (`fonts/serif.ttf`, OFL: the excerpts and quotes), `hand` (Homemade Apple: a few
  red pencil words; ch1 tried it for AGING and dropped it). Bebas has NO "→" and NO "✓" (boxes): use `Arrow` items and drawn ticks.
  "÷ ≈ − × · – … ’" are there.
- **No map.** Nothing travels.

## Geometry (world px; a frame at zoom z shows 3840/z x 2160/z)

- **Station** = one beat or a few beats: a box **3600 x 1600** (`ctx.SW`, `ctx.SH`). `ctx.frame(t, x, y)` frames one
  at zoom 0.899 with the block between 6 % and 72 % of the frame height (frame from `y - 937` to `y + 1466`; the 74 %
  caption line at `y + 841`: keep all type between `y - 800` and `y + 780`).
- **Entry (band)** = one chapter: **6 stations in a row**, pitch **4600** (`ctx.PX`) at x = 0, 4600, 9200, 13800,
  18400, 23000 (`ctx.col_x(c)`), always visited LEFT -> RIGHT: `ctx.st(ch, k)` = `(k * 4600, (ch - 1) * 3000)`.
  Band pitch **3000** (`ctx.BP`): entry n's stations are at **y = (n - 1) * 3000** (`ctx.band_y(n)`). Band rules
  (heavier double lines) at y = -1500, 1500, ... 16500. `ctx.rect(ch)` = `(-1900, y - 900, 24900, y + 900)`.
- **Margin column**: x = -6700 .. -2300 (`ctx.XM0`, `ctx.XL`; centre `ctx.XNC` = -4500): per entry a numeral (1500),
  the title in two lines (430) and the dates (230) (`ctx.signs[n]`: `.num`, `.title`, `.date`).
- **Money column**: x = 25300 .. 29900 (`ctx.XR`, `ctx.XM1`; centre `ctx.XMC` = 27600): per entry the period (300,
  grey), the figure (`InkFig`, 1150, right-aligned at x = 29500), NET LOSS / NET PROFIT (200) (`ctx.entries[n]`: `.fig`,
  `.period`, `.kind`, `.t` = when it is inked = `E(last line) + 0.1`).
- **Sheet title and column heads** above entry 1: APPLE'S BOOKS (1150), A LEDGER DRAWN FOR THIS FILM · FIGURES FROM
  APPLE'S 10-K FILINGS (300), heads ENTRY / WHAT HAPPENED / BOTTOM LINE (420) in the strip y = -2650 .. -1500
  (`ctx.HEAD`), and NET INCOME, $ MILLIONS · ( ) IN RED = A LOSS (300) on the right (`ctx.head_items`).
- **The sheet** `ctx.SHEET` = (-7100, -4400, 30300, 17100) = 37400 x 21500 on the desk; `ctx.board` = the sheet + 900
  of desk.

| Ch | Margin title | Dates | Lines | Entry y | Bottom line (inked after the chapter) |
|---|---|---|---|---|---|
| 1 | THE HOLE | FISCAL 1995–1997 | 1-16 | 0 | (1,045) FISCAL 1997, red |
| 2 | THE $427M BET | DEC 1996–SEPT 1997 | 17-27 | 3000 | (708) JAN–MAR 1997, red |
| 3 | THE RIVAL'S LIFELINE | AUGUST 1997 | 28-36 | 6000 | (161) JUL–SEPT 1997, red |
| 4 | FOUR BOXES | 1997–1999 | 37-45 | 9000 | 47 OCT–DEC 1997, black |
| 5 | THE IMAC + THE BORING FIX | 1998 | 46-58 | 12000 | 309 FISCAL 1998, black |
| 6 | WHAT IT BOUGHT | 2001–2026 | 59-72 | 15000 | 132,175 FISCAL 2026, black, double rule |
| Finale | (the whole sheet) | | 73-74 | | |

```
  y -4400  +------------------------------------------------------------------------------------------+
           | APPLE'S BOOKS                                              NET INCOME, $M · ( ) RED = LOSS |
           | ENTRY        |  WHAT HAPPENED                                              | BOTTOM LINE   |
  y -1500  |==============|=============================================================|===============|
  entry 1  | 1 THE HOLE   |  [A k0] -> [B k1] -> [C k2] -> [D k3] -> [E k4] -> [F k5]    |  (1,045)  red |
  y  1500  |==============|=============================================================|===============|
  entry 2  | 2 THE $427M  |  [A] -> ... (every entry left -> right)                      |    (708)  red |
  ...      |              |                                                             |               |
  entry 6  | 6 WHAT IT    |  [A] -> ...                                       [F]       |  132,175      |
  y 16500  |==============|=============================================================|===============|
           +------------------------------------------------------------------------------------------+
     x: -7100   -6700   -2300 (XL)  0     4600    9200   13800   18400   23000   25300 (XR)    29900  30300
```

## The camera path

Inside an entry the camera tracks sideways from station to station (pitch 4600: a short whip of about 0.9 s, the next
station just out of frame before it). Between chapters `scene.py` owns the camera (the TURN, in the 2.0 s pause after
every chapter's last line): `E(last) + 0.5` the money column of the entry at zoom 0.56 (its bottom line is inked from
`E(last) + 0.1` while the camera swings in), a hold to `E(last) + 0.85`, then the **carriage return**: a fast pull-back
to zoom 0.19 over the middle of the sheet and down into the next entry's margin label (zoom 0.50, held from
`L(next) - 0.55` to `L(next) - 0.05`). The chapter's first key then lands on its
station A. Chapter keys stay inside `[L(first) - 0.3, E(last) + 0.4]`; first key at `L(first) + 0.45 .. 0.55`, last
key at `E(last) + 0.1`. Every chapter should END with something pointing right (a red pencil arrow toward the money
column, as ch1 F does): the turn picks it up.

## What each chapter puts on its entry (hero items; adjust freely, keep the facts)

Station k in visiting order; lines are suggestions that fit the voice (see `beats.md` for each line's `hero` /
`typed`). Every figure from `ctx.F` with its date label; facts land with `ctx.Land` (never a rolling number). People
are credited by role, as the old spec names them; nothing heroic, say what was hard.

- **Ch 1 THE HOLE (built, see `chapters/ch01.py`)**: A 1 the hook; B 2-3 today + the three days; C 4-6 the question and
  COMING UP tiles (the red "?" box = the boring fix, opened again in ch5 E); D 7-10 sales bars and red loss entries;
  E 11-13 his 90-day memory vs the filings' cash; F 14-16 junk rating, the 10-K's "significant voluntary employee
  turnover", MAC OS AGING, LATE 1996, a red arrow out.
- **Ch 2 THE $427M BET** (entry 2; BUILT in stage 2 with B 19-21 and C 22: see `chapters/ch02.py` and STATE.md; the plan
  as first written:). A k0 17-18: `DEC 20, 1996` big (black); `NameCard` "Gil Amelio" (APPLE'S CEO) and
  a `NameCard` "NeXT" (serif) FOUNDER: STEVE JOBS; P07 (Steve Jobs, tag LATER PHOTO) small; FEB 4, 1997 · DEAL CLOSES
  on "closed". B k1 19-20: `$400M` as a dashed price tag THE HEADLINE (on "four hundred"); one stacked bar on one scale:
  CASH $319M, STOCK $25M, OPTIONS $16M, DEBT PAID $56M, COSTS & OTHER $11M (`F.NEXT_PARTS`) = `$427M` (on "twenty-seven"),
  it runs $27M past the dashed $400M. C k2 21-22: $375M of that bar hatched red / struck: WRITTEN OFF AT ONCE · IN-PROCESS
  R&D; the quarter as a red ink figure `−$708M` · JAN–MAR 1997, INCLUDES THE $375M WRITE-OFF + $155M RESTRUCTURING (no
  "rest" figure). D k3 23-24: two drawers / tabs SOFTWARE · PEOPLE; NameCards Avie Tevanian (SOFTWARE · FROM NeXT) and
  Jon Rubinstein (HARDWARE · JOINED FEB 1997, EX-NeXT) on their names. E k4 25: TO BE FAIR: NameCard Fred Anderson
  (FINANCE CHIEF · JOINED APRIL 1996); `Excerpt` of the fiscal 1998 10-K: the restructuring "began in 1996" (`F.Q_RESTRUCT`).
  F k5 26-27: a dated strip JUL 9, 1997 AMELIO RESIGNS · SEPT 16, 1997 INTERIM CEO; `Excerpt` of the Sept 16, 1997 press
  release: "until a new CEO is named" (`F.Q_INTERIM`); line 27: NEW SOFTWARE = YEARS (a row of year squares, no number),
  a red pencil arrow out.
- **Ch 3 THE RIVAL'S LIFELINE** (entry 3; BUILT in stage 2: see `chapters/ch03.py` and STATE.md; the plan as first
  written:). A k0 28: AUG 6, 1997 · MACWORLD BOSTON; P03 (Microsoft's campus sign);
  `$150M` (on "hundred"). B k1 29-30: a share certificate drawn plain (ILLUSTRATION) stamped NON-VOTING; NO SAY IN
  RUNNING APPLE; five year squares (`DayCells`, n=5) fill on "five": OFFICE FOR MAC · 5 YEARS; small notes INTERNET
  EXPLORER AS DEFAULT · PATENT CROSS-LICENCE (the deal's other terms; not spoken any more) · MICROSOFT PRESS RELEASE,
  AUG 6, 1997. C k2 31-32: Apple's cash $1.46B (SEPT 1997) as one long black bar, Microsoft's $150M as a red slice of
  it on the same scale: `~10%` (`F.msft_share_of_cash`); line 32: the five year squares again, bigger than the slice.
  D k3 33-34: `Excerpt` MACLEAN'S, AUG 18, 1997: "initially drew boos and jeers" (`F.Q_BOOS`); `QuoteSlip` with
  `F.Q_MACWORLD`, the last clause underlined in red. E k4 35: NEW BOARD · ALL BUT 2 DIRECTORS REPLACED (no seat count
  exists in the facts: do not draw a number of seats); the four new names from the source comment (Campbell, Ellison,
  Jobs, York) as small cards. F k5 36: TIME (an hourglass of squares) and red scissors: CUT; a red arrow out.
- **Ch 4 FOUR BOXES** (entry 4; BUILT in stage 3 with B 39, C 40, D 41-42: see `chapters/ch04.py` and STATE.md "Done (stage 3)"; the plan as first written:). A k0 37-38: `Excerpt` of the fiscal 1998 10-K with `F.Q_PRODUCTS`; red pencil rings
  on "15" and "three"; line 38: ~15 plain product boxes (unnamed: the filing names none) that collapse into 3 families.
  B k1 39-40: P04 (Newton MessagePads + eMate) with a red stamp DISCONTINUED; printer / monitor boxes struck, the
  10-K's "significantly reduced" (`F.Q_REDUCED`); MAC CLONES struck; POWER COMPUTING ~$110M · $100M IN STOCK
  (`F.PCC_PRICE`, `F.PCC_STOCK`). C k2 41: the two-by-two grid drawn in black ink, the headings CONSUMER / PRO /
  DESKTOP / PORTABLE land on their words; note AS TOLD BY `F.SRC_ISA`. D k3 42: the four boxes fill: IMAC, IBOOK,
  POWER MAC, POWERBOOK (`F.SRC_K99`); P06 (the museum iMac) can sit in its box. E k4 43-44: headcount on one scale
  (marks of 100 regular employees, SEPT 1996 / 1997 / 1998: 10,896 / 8,437 / 6,658), the lost marks turn red: `−39%`.
  F k5 45: the grid again, CONSUMER x DESKTOP lit (the first bet); a red arrow out.
- **Ch 5 THE IMAC + THE BORING FIX** (entry 5; BUILT in stage 3 with B 48-49, C 50-51, D 52-53, E 54-55, F 56-58: see `chapters/ch05.py` and STATE.md; the plan as first written:). A k0 46-47: P05 or P06 (the iMac, Bondi blue), a price tag `$1,299`
  · MAY 6, 1998; an AUGUST 1998 calendar page (Aug 1, 1998 was a Saturday; Aug 15 a Saturday, as the release says)
  with the 15th ringed in red: ON SALE. B k1 48: NameCards Jony Ive (INDUSTRIAL DESIGN · AT APPLE SINCE 1992) and Jon
  Rubinstein (HARDWARE). C k2 49: one bar = all Macs shipped JUL–SEPT 1998, its first third in black: 278,000 IMACS ·
  33%. D k3 50-51: the quarterly bottom line on one scale: fiscal 1997's four red quarters (−120, −708, −56, −161;
  `F.Q_1997`) and fiscal 1998's four black ones (47, 55, 101, 106; `F.Q_1998`); IMAC SHIPS on the last; the first three
  ringed: BEFORE THE IMAC; POWER MAC G3 · LATE 1997 (on screen only). E k4 52-54: INVENTORY: $437M (SEPT 1997) and $78M
  (SEPT 1998) on one scale; 31 day squares shrink to 6 (`F.INV_DAYS`, the days motif); the freed $359M beside
  Microsoft's $150M on one scale: `2.4×`; ch1 C's red "?" box opens. F k5 55-58: NameCard Tim Cook (OPERATIONS · JOINED
  MARCH 1998 · FROM COMPAQ) + P09 (LATER PHOTO); fiscal 1998: `+$309M`, cash `$2.3B` next to $1.46B; line 57: ch1 D's
  sales bars again, 1998 the shortest: STILL SHRINKING; line 58: the NeXT card again, a red arrow out.
- **Ch 6 WHAT IT BOUGHT** (entry 6; BUILT in stage 4 with A 59-60, B 61-62, C 63-65, D 66-68, E 69-70, F 71-72 and the camera
  ending ON the money column: see `chapters/ch06.py` and STATE.md "Done (final stage)"; the plan as first written:). A k0 59-60: a timeline in ink: NeXT -> MAC OS X (2001, NeXT ROOTS) -> IPOD (2001)
  -> IPHONE (JAN 2007), note COMPUTER HISTORY MUSEUM · APPLE PRESS RELEASES; P08 (Jobs presenting the iPhone, LATER
  PHOTO) or P10 (an iPhone, a later model). B k1 61-62: the loop drawn in ink with `Arrow`s: FOCUS, BETTER PRODUCTS,
  PROFIT + CASH, BIGGER BETS (with the iPod and iPhone on it). C k2 63: one bar = revenue, FISCAL 2026, $478.8B; the
  iPhone slice $254.1B = 53% (`F.iphone_share`). D k3 64-65: a red pencil HINDSIGHT box round a mini timeline; NOT
  GUARANTEED; A CHANCE in black, A RESULT struck in red. E k4 66-68: LESSON 1 FOCUS (~15 PRODUCTS, 4 LINES BY 1999) and a
  short list of monthly costs, some struck (ILLUSTRATION); LESSON 2 RUNWAY: CASH ÷ MONTHLY COSTS; $9,000 ÷ $3,000 = 3
  MONTHS as three month squares (`F.RUNWAY_*`, ILLUSTRATION). F k5 69-72: LESSON 3: the inventory blocks again, −82%;
  a fan of cards / subscriptions mostly struck (drawn generic, no brands); the film's NameCards gathered in one row:
  Amelio · Jobs · Ive · Rubinstein · Tevanian · Anderson · Cook (on their names). Chapter 6 stops at `E(72) + 0.1`.
- **Finale (lines 73-74, `chapters/finale.py`)**: BUILT in stage 4 (a hold on 132,175, then one zoom about a fixed point ON
  the sheet's right edge, so nothing ever enters the right 40 %; the money column re-set 1.2 x and read top to bottom;
  three red pencil rings; THE BOTTOM LINE). See STATE.md "Done (final stage)" and the plan below.

## The composed final pull-back (the end screen needs the right 40 % calm for the last 16 s)

`meta.json` gives an 8.5 s tail. The finale's pull-back starts at `E(72) + 0.1` (`ctx.t_final`) and should arrive by
about `E(72) + 1.6`; from then to the end nothing new may appear in the right 40 % of the frame. `film.fade_out` = 0.6
(set in scene.py; a light look should not fade to black for long over the end screen).
- **Composition**: the whole sheet (`ctx.SHEET`, 37400 x 21500) on the **LEFT 60 %** of the frame (zoom about 0.06:
  1 world px = 0.03 screen px at 1080p; type must be 1100+ world px to read), between about 10 % and 70 % of the
  height; the right 40 % shows only the desk.
- **What reads from that far**: the margin numerals (1500), APPLE'S BOOKS (1150), and the money column: chapter 6's
  entry 132,175 is inked at `E(72) + 0.1` with its double rule as the pull-back starts. The six figures (1150) are
  borderline at that zoom: re-set them bigger in the finale if needed (e.g. red / black 1600+ over the money column,
  or lift the column's figures with a `Shift`), so the column reads (1,045) (708) (161) 47 309 132,175 from red to
  black. End label (lines 73-74 `typed`: A TEAM, THE BOTTOM LINE), sized as a share of the final frame, above the sheet
  or in its title strip; rule 4: do not type "a team effort" or "boring work" word for word.
- Until `finale.py` exists `scene.py` uses `_placeholder_finale` (a plain pull-back that already leaves the right 40 %
  empty).

## Photos (all in `photos.json`, credited; graded `natural`)

| id | file | shows | planned use |
|---|---|---|---|
| P01 | apple_infinite_loop_sign | Apple Campus, One Infinite Loop sign (CC BY 2.0, nan palmero); a later photo | ch1 A (used), the hook |
| P02 | apple_infinite_loop_hq | Apple's Infinite Loop buildings (CC BY 2.0, chatani); a later photo | ch2 A (used) |
| P03 | microsoft_campus_sign | Microsoft sign on its campus (CC BY 2.0, Marcin Wichary) | ch1 C (used), ch3 A (used) |
| P04 | apple_newton_emate | Newton MessagePads and an eMate (CC0, stiefkind) | ch1 C (used), ch4 B (used) |
| P05 | imac_g3_bondi_blue | an iMac G3, Bondi blue, on a display stand (CC BY 2.0, Marcin Wichary) | ch1 C (used), ch5 B (used) |
| P06 | imac_g3_museum | iMac G3 1998, museum object on white (CC BY 4.0, Benjamin Healley / Museums Victoria); 2878 px tall: sharp up close | ch5 A (used: the reveal) |
| P07 | steve_jobs_stage | Steve Jobs on stage (CC BY 2.0, jdlasica); a LATER photo: tag it so | ch2 A (used) |
| P08 | steve_jobs_iphone_keynote | Steve Jobs presenting the iPhone (CC BY 2.0, Tom Coates); a LATER photo; also the thumbnail photo | ch6 A |
| P09 | tim_cook_stage | Tim Cook on stage years later, as CEO (CC BY 2.0, deerkoski) | ch5 E (used, cropped in code with `CropPrint`, A LATER PHOTO) |
| P10 | iphone_5_back | the back of an iPhone 5 (CC BY 2.0, Sean MacEntee); a later model | ch6 A or C |

No photo of Gil Amelio, Avie Tevanian, Jon Rubinstein, Fred Anderson or Jony Ive exists in `assets/photos/` and none
was fetched: use `NameCard`s. Every photo of a person is that person, as themselves, labelled with what it is (LATER
PHOTO), nothing implying endorsement. Recreations (typeset slips, excerpts, the ledger itself) must be listed in
`photos.json` `recreations` when a chapter adds one.
