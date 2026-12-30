# L036_scam_1992: LAYOUT (the world, the geometry, the stations, the turns, the finale)

Read STATE.md first (the CARE rules, the voice, what each stage owns). Everything here is world px (4K px at zoom 1; a
16:9 frame at zoom z shows 3840/z x 2160/z world px; at the station zoom 0.885-0.905 one world px is about 0.45 screen px at
1080p).

## The world: THE ROOFTOPS

Six flat concrete roofs of six neighbouring Bombay buildings, seen from straight above in late-afternoon sun. Each ROOF is
one chapter, a long row; the roofs are separated by dark LANES far below (the buildings throw their shadows into them).
The story is a plumbing failure, so the world is plumbing on a roof: MONEY = WATER.

- **The roof** (`items.RoofBoard`): a weathered grey cement screed (tile `concrete_tex`, 2300 world px: mottle, grit,
  light and dark aggregate specks, faint trowel arcs; dark water stains), sealed EXPANSION JOINTS between stations (x =
  2700 + k * 5400) and one along the lower edge (y + 1250), a whitewashed PARAPET 150 thick round each roof (lit edge, a
  soft shadow inside on the sunny top and left), PROPS between stations only (spare floor tiles, a cable coil, a drain
  grating; never in a station box), the sun warm from the upper left (all shadows fall DOWN-RIGHT: `items.drop()`), the
  station codes stencilled small at each station's top left (1A ... 6F), the legend tag (bottom left of the world).
- **The gutter and THE STREAM** (the courier, `items.Stream`): an open cement gutter runs along every roof's top edge (y
  - 1040, inner width 120). Blue water runs along it, its FRONT advancing with the story (each chapter calls
  `ctx.hop(ch, k, t)` once per station; scene.py builds the keys) and pouring down a galvanised DOWNPIPE over the lane at
  each turn to the next roof's gutter. At the station zoom the gutter sits at the very top edge of the frame (a blue line
  framing the shot); in the turns and far views it is the thread that ties the film together. Stage 3 may let it run DRY
  or drain in IV (the break) with `ctx.extra_keys` or a new argument to `Stream` (keep one stream).
- **Objects that move and change** (the stations): a clear tube that fills along the Sensex line (`SensexTube`), capped
  pipe stubs that unscrew (`Stub`, the open questions), an open cistern whose compartments fill (`Cistern`), open channels
  whose WIDTH is money a day (`Channel`), steel buckets (`Buckets`, THE UNIT), a steel strongbox that slides (`StrongBox`),
  day ticks (`DayStrip`), typed RECREATION pages (`RecPage`, Courier Prime). Manila TAGS on string (`Tag`) carry labels and
  sources only; cream PAINT on the concrete (`kit.Txt`, `items.Paint`) is the roof's own sign-painting.
- **ONE accent: WATER BLUE** (`ACCENT` (44, 178, 214) for water / fills / rings; `ACCENT_LT` (126, 222, 246) as type on
  the concrete; `ACCENT_DEEP` (10, 104, 136) as type on manila / paper). Blue = money / the key figure. Nothing else is
  coloured for meaning (cream type, grey notes, manila tags).
- **THE UNIT: ONE BUCKET = ₹100 CRORE** (`Buckets`, `F.UNIT_S`, `F.buckets(crore)`): amounts compared side by side share
  one bucket size; part-filled buckets show their water as a pie slice; a range's top is drawn PALE (the rest of a bucket,
  then whole pale buckets: 1D's ₹3,000-4,000 = 30 + 10 pale; ₹50-200 = ½ + 1½ pale). Say the unit on every station that
  counts with buckets. Ready numbers for later stages (asserted in facts.py): SBI's hole 6.49 buckets, NHB's cheques 4.90,
  the exposure 35.43, BSE market value end-Mar 1992 ≈ 3,234 buckets (a field: draw it as a tile, not 3,234 items).
- **Type** (fonts/LICENSES.txt): `cond` Anek Latin Condensed SemiBold (labels, notes; caps 0.64 em; about 0.38 em a
  character), `fig` Anek Latin Condensed ExtraBold (hero figures), `sten` Allerta Stencil (painted words / numerals: NO ₹ ·
  −; wide, 0.67 em a character), `mono` / `monob` Courier Prime (RECREATION pages: "Rs.", NO ₹). NO font has →: use
  `items.Arrow`. Sizes at the station zoom: heads 104-112 (cond, CMUTE, tracked); hero figures 150-250 (fig); labels
  84-104; notes 80 (the floor: about 23 px caps at 1080p; `mono` page text ≥ 80; page headers 84). `checks36.py` enforces
  20 px caps.
- New for the channel: no film used a roof, concrete, water as money, buckets, a gutter courier or this blue (L029 was a
  1930s pump-room CONTROL WALL with glass tanks, straight on; this is an open roof from above with no tanks or gauges;
  Short 152's pool and 163's Ahmedabad rooftop wash lines are different worlds).

## Geometry (scene.py; items.py constants)

| | value |
|---|---|
| roof r = chapter r | centre y = (r − 1) × 4800 (RY); a roof is 3600 tall (y − 1800 .. y + 1800), parapet 150 |
| stations | 6 per roof at x = c × 5400 (CX), c = 0..5; content box 3600 × 1600 centred on (x, y) |
| direction | odd chapters travel RIGHT (station A at x = 0), even chapters LEFT (station A at x = 27,000) |
| J plates (chapter title painted on the roof) | at the START of each row: x = −5400 (odd) / 32,400 (even) |
| U plates (the payoff painted as the chapter ends) | at the END of each row: x = 32,400 (odd) / −5400 (even) |
| roof ends | x = −8100 and 35,100; the world rect EXTENT (−12,500, −3700) .. (39,500, 27,700) |
| gutter | y − 1040 on every roof; downpipes at x = 34,690 (odd → even) and −7690 (even → odd) |
| station hold | zoom 0.885 → 0.905 (`hold()` in ch01), block centre at 42 % down (`ctx.frame`), strength 0.22-0.26 |
| safe area | everything readable above 74 % of the frame (BoardBand masks the bottom 20 %); 5 % from the sides, 7 % from the top |

Keep content within x ± 1800 and y − 760 .. y + 760 of a station centre (type caps not above y − 840; nothing readable below
y + 760 at the hold zoom). The gutter strip at the frame top is board, not content.

## The stations per chapter (stage 1 built I; II-VI are the PLAN: refine, keep the callbacks)

**I · TWO MARKETS** (lines 1-27; roof 1, running RIGHT) BUILT, see STATE.md "What chapter 1 contains":
1A the Sensex tube (frame 0) · 1B three capped stubs A / B / C · 1C a bank's cistern (38.5 / 25 / the rest) · 1D two
channels and buckets, one scale · 1E READY FORWARD: bays BANK A / BANK B, strongbox, cash · 1F the committee's sentence
(RECREATION).

**II · THE PAPER** (lines 28-44; roof 2, running LEFT from 2A at x = 27,000; stage 2):
- 2A (28-32) the 1E bays again: three numbered PIPE JOINTS laid out pale (1 2 3), lit on "First / Second / Third": (1) the
  bank-to-bank pipe re-routed through a BROKER box; (2) a cheque made out to BANK B drops into the broker's own bucket; (3)
  the strongbox lifts out of its bay, leaving it EMPTY. Source tag IIM AHMEDABAD · 1 SEP 1992.
- 2B (33-35) a GENERIC bank-receipt form (ILLUSTRATION: no bank name, number or signature) laid in the empty bay: the BR; its
  definition in the committee's words can sit on a small RECREATION slip; IIMA's "something like an IOU (I owe you
  securities!)" attributed on a tag; a little more than half of a stack of receipts marked NOTHING BEHIND (IIMA's estimate,
  no number).
- 2C (36-39) **OPEN QUESTION B ANSWERED**: unscrew stub B (`Stub(..., "B", cap_off_t=)` drawn again in 2C, its letter
  ringed), a RECREATION page of the final report with "a kind of paper money" highlighted; the STAGE ARMY: a loop of pipe
  between three bank tanks with the same few receipts going round and round (count them once, then the same ones again).
- 2D (40-42) one small co-operative bank's tank (< ₹10 CRORE OF ASSETS: a tenth of a bucket) beside 5.76 buckets of its
  receipts held by one large bank (₹576 CRORE), one scale; > 57× painted.
- 2E (43) two 100-square grids: 3 lit (FOUR FOREIGN BANKS' DEPOSITS) vs 68 lit (THEIR SHARE OF THE DEALS) · JC-2 · JUL 1992
  (no bank named).
- 2F (44) the stream speeds toward the next roof: NEXT: III · THE BOOM; arrow out LEFT.

**III · THE BOOM** (lines 45-55; roof 3, running RIGHT; stage 2):
- 3A (45) market value end-Mar 1991 ₹90,836 CRORE as a bucket field (≈ 908 buckets, a tile); 3B (46-48) 1A's tube again (a
  CALLBACK: draw `SensexTube` again with the same points) filling month by month, tags 2,074 / 3,487 / 4,131 (monthly
  averages, landed on their words, no roll); 3C (49-50) end-Mar 1992 ₹3,23,363 CRORE beside 1991's on one scale (× 3.56),
  **P01 the BSE tower** pinned as a print (A LATER PHOTO (NOT 1992) · PHOTO: NIYANTHA · CC BY 2.0), every bucket glints
  (felt richer); 3D (51-52) OVER ₹433 CRORE · SHARES, DEBENTURES, UNITS (brokers' accounts at six banks, JC-6); 3E (53-54)
  SBI's monthly deals: a thin pipe (Apr 1991) vs one 8.7× wider (Mar 1992); 35.6% through ONE BROKER (unnamed) as a slice;
  3F (55) the RBI's question (a tag: INVESTMENT STATEMENT?), NEXT: IV · THE BREAK.

**IV · THE BREAK** (lines 56-72; roof 4, running LEFT; stage 3):
- 4A (56-58) RBI ENQUIRIES SINCE JAN 1992 / 2 APR 1992 / ONLY JANUARY'S (a day strip, dated tags); 4B (59-61) SBI's tank with a
  hole: ₹649 CRORE SHORT (6.49 buckets missing), ₹622.72 CRORE poured back 13-24 APR 1992, ₹489.75 CRORE of it through a pipe
  from the NATIONAL HOUSING BANK's tank (seven cheques); 4C (62-64) MUSICAL CHAIRS: tanks in a ring, the hole moving from
  tank to tank, caught when the music stops (no bank today implied); 4D (65) the dated plain card A TIMES OF INDIA REPORT ·
  23 APR 1992 again, COMMITTEE · 30 APR 1992; 4E (66-67) 1A's tube again: the water drains and fills its LAST MONTHS to Jul
  1993: −47% (monthly averages), **P02 Dalal Street** (A LATER PHOTO (NOT 1992), cropped: no person) if wanted; 4F (68-72)
  THE HONEST SCALE: the exposure (≈ 35 buckets) beside BSE market value (≈ 3,234 buckets, a field): ≈ 1%; IIMA's 1992 view
  attributed ('tainted' shares, Special Court ordinance 6 Jun 1992); line 71 plainly; NEXT: V.
- The stream may stop or run dry here (the music stopped); it must flow again by VI.

**V · WHAT WAS FOUND** (lines 73-87; roof 5, running RIGHT; stage 3):
- 5A (73) a RECREATION page of the first report (31 May 1992), the sentence highlighted; 5B (74-77) PROBLEM EXPOSURE
  ₹3,542.79 CRORE · JUL 1992 as three parts (₹1,967.84 + ₹1,470.12 + ₹104.83), buckets paid out against an EMPTY strongbox;
  NOT A PROFIT / NOT THE FALL IN PRICES; ≈ $1.2 BILLION (F.SRC_FRED92); 5C (78-79) SPECIAL COURT ACT · 18 AUG 1992 (deemed 6 JUN
  1992; offences 1 APR 1991 – 6 JUN 1992), 32 CBI CASES; 5D (80-83) a ledger kept by hand; gross ₹4,024.45 CRORE (29 APR 1993) on
  a tag; a painted NO PARKING bay on the roof and a fine slip (the committee's picture, labelled as its words); 'had no
  inkling' on a tag; 5E (84-86) COURT OUTCOMES ONLY: three dated plain rows (`F.COURT_ROWS`), no photo, no adjectives; 5F (87)
  a slow calendar vs a fast valve: NEXT: VI.

**VI · WHAT CHANGED** (lines 88-107; roof 6, running LEFT; stage 4: BUILT, see STATE.md "What chapter 6 contains"):
6A (88-89) OPEN QUESTION C answered: stub C unscrewed, the SEBI Act's dates, the 19 days enlarged on a painted strip · 6B
(90-95) NEW VALVES: 1E's bays with two pipes, valves fitted, the ready-forward pipe shut (22 Jun 1992), the RBI's ledger on
the other pipe (SGL), the SGL FORM before the payment valve opens, 2A's BROKER box tied by dashed lines only, the ledger
turned into a terminal (computerised), a dashed CENTRAL DEPOSITORY (recommended) · 6C (96-99) IN THE YEARS AFTER (painted
after line 96 says it): NSE's screen, DvP as a coupled valve, a clearing hub, demat (certificates dissolving), a cap on the
carry-forward branch, the tag to the share-buying film · 6D (100-104) THREE LESSONS with 2A's numbered discs · 6E (105-106)
THE LIMITS: hindsight (1A's tube with its line after Apr 1992 hidden, then shown), risk reduced not removed (a narrowed
flow) · 6F (107) PAST RESULTS ≠ FUTURE RETURNS (a channel dry ahead with a '?'), FOR EDUCATION ONLY · NOT FINANCIAL ADVICE,
the arrow out LEFT. (Line 107 got its own station so no station of the far view is empty.)

## The turns (scene.py owns them; nothing to do for a chapter)

In the 2.8 s pause after each chapter: the payoff is painted on the U plate at E + 0.30 (`PayoffPlate`, drafts in
`F.PAYOFF`; a later stage may replace a chapter's payoff in its own facts block as `PAYOFF_OVERRIDE = {n: (kicker, line,
accent)}`), held E + 0.55 .. E + 1.10 at zoom 0.62, then the camera follows the downpipe DOWN over the lane (zoom 0.48 at
the mid-point, so roof edges, the lane and the pipe fill the frame: never an empty frame) to the next J plate, held L − 0.45
.. L − 0.10 while its numeral is re-painted blue (L − 0.30). The stream pours down the same pipe in the same time. A
chapter's first key is at L(first) + 0.45 .. 0.55 on its station A; its last key at E(last) − 0.15.

## The finale and the end screen (stage 4)

Lines 108-109 ("956, to 4,467, and down again. And under the line, paper that promised securities nobody held.") are the
finale (`chapters/finale.py`, BUILT in stage 4: the turn onto U6, one lift-off, I-VI beside the roofs, 1A's tube glowing with
956 / 4,467 labelled as closes above the world, a light along every gutter, 2B's receipts glinting, the closing rows under
the world; the sound list `_sound` lives in it too). Line 107's 3.6 s gap_after is the lift-off: the camera rises
off U6 to the whole roofscape (all six roofs, the stream in every gutter, 1A's tube glinting) and parks it with the world's
centre at END_AT = (0.30, 0.39) of the frame, so the world spans about 6-54 % across and nothing enters the RIGHT 40 % (the
dark lanes beyond the roofs) for the LAST 16 s (YouTube end screen: `meta.json` `end_screen`, from L(108) − 0.4 to the end;
stage 1 set `tail` so the end screen is exactly the last 16.0 s). Keep the right 40 % empty: measure it on the render (stage 4: measured empty, see STATE.md).
