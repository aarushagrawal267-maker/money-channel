# L018_airlines: the master board plan

"How Airlines Really Make Money: $4.50 a Passenger". 16:9 long film, 1920x1080, 6:52 (412.4 s), 80 lines,
7 takes, 6 build chapters. Remake of `L005_airlines`; every number lives in `facts.py` (the old spec's
constants and asserts, copied). Coordinates below are the ones `scene.py` computes; do not re-derive them.

## One look, one accent

- **Look: `night`** (dark navy board, strong glow), photos graded `natural`. Why: this is money maths and
  "how it works", not a crime wall; navy + gold is the channel's brand; colour airline photos carry the frame on
  a dark board; and the board reads as a night route map, which is the film's one idea (below).
- **Accent: GOLD** `(245, 197, 66)` = the money that is actually kept / the thing that pays (the $4.50, the
  $23B sliver, card cash, fees, premium). **RED** `(240, 84, 76)` only for losses, costs, pen rings and
  warnings. Plain values are INK (white), neutral bars and "revenue" are `S.mute` (blue-grey). GREEN is not used
  in chapter 1; use it only where something is good for the viewer (chapter 6: "miles earned $20" may stay
  mute; prefer gold / ink). No other colours.
- **The idea: a round trip.** The board is a route map with six gates. The camera flies gate to gate along a
  thin white route line (`ctx.route_out`), out along the top row and back along the bottom row, and lands where
  it started: under the hook, at the viewer's own wallet. The last shot shows the whole trip.
- **No GeoMap.** The story does not travel between real places (it is economics; the one-flight example is an
  illustration with no real route), so a real map would invent geography. `make_map.py` was not needed and was
  not tested. The engine's `Route` arcs work without a map and give the same feeling.

## Geometry (world px; a frame at zoom z shows 3840/z x 2160/z)

- **Station** = one beat or pair of beats: a box **3600 x 1600** (`ctx.SW`, `ctx.SH`). `ctx.frame(t, x, y)`
  frames one at zoom 0.90 with the block between 6 % and 72 % of the frame height.
- **Region** = one chapter: **3 x 2 stations**, pitch **4600 x 2900** (`ctx.PX`, `ctx.PY`).
  `ctx.st(ch, col, row)` = station centre, col 0..2 left to right, row 0..1 top to bottom.
  `ctx.rect(ch)` = `(ox - 1900, oy - 900, ox + 11100, oy + 3800)` where `(ox, oy) = ctx.ORG[ch]`.
- **Region pitch 16100 x 8700** (`ctx.RX`, `ctx.RY`): 3100 px of empty board between regions side by side
  (about one station), 4000 px between the rows; the upper 3500 of that band holds the gate sign of the
  region below it (GATE n tag, the chapter title at size 1500, a gold takeaway line at size 560).

| Ch | Title | Lines | Time | Region origin `ORG` (station 0,0) | Region rect (l, t, r, b) | Enters at | Leaves from |
|---|---|---|---|---|---|---|---|
| 1 | The $4.50 problem | 1-16 | 0:00.0-1:27.0 | (0, 0) | (-1900, -900, 11100, 3800) | (0,0) frame 0 | (2,1) right edge |
| 2 | Why it's so hard | 17-29 | 1:28.1-2:33.8 | (16100, 0) | (14200, -900, 27200, 3800) | (0,0) from the left | (2,1) or (2,0), right edge |
| 3 | The miles machine | 30-45 | 2:34.9-3:55.5 | (32200, 0) | (30300, -900, 43300, 3800) | (0,0) from the left | (2,1), bottom edge |
| 4 | Bags, seats & freight | 46-56 | 3:56.6-4:51.0 | (32200, 8700) | (30300, 7800, 43300, 12500) | (2,0) from above | (0,1) or (0,0), left edge |
| 5 | Buffett's warning | 57-66 | 4:52.1-5:39.7 | (16100, 8700) | (14200, 7800, 27200, 12500) | (2,0) from the right | (0,1) or (0,0), left edge |
| 6 | What it means for you | 67-80 | 5:40.8-6:52.4 | (0, 8700) | (-1900, 7800, 11100, 12500) | (2,0) from the right | final pull-back |

```
          x: -1900 ......... 11100   14200 ........ 27200   30300 ........ 43300
 y -4400   GATE 1 sign               GATE 2 sign             GATE 3 sign
 y  -900  +--- ch1 ---------+  ==>  +--- ch2 ---------+ ==> +--- ch3 ---------+
          | A   D   E       |       | (0,0)(1,0)(2,0) |     | (0,0)(1,0)(2,0) |
          | B   C   F  ->   |       | (0,1)(1,1)(2,1)>|     | (0,1)(1,1)(2,1) |
 y  3800  +-----------------+       +-----------------+     +---------v-------+
 y  4300   GATE 6 sign               GATE 5 sign             GATE 4 sign
 y  7800  +--- ch6 ---------+  <==  +--- ch5 ---------+ <== +--- ch4 ---------+
          | (0,0)(1,0)(2,0)<|       | (0,0)(1,0)(2,0)<|     | (0,0)(1,0)(2,0) |
          | (0,1)(1,1)(2,1) |       | (0,1)(1,1)(2,1) |     |<(0,1)(1,1)(2,1) |
 y 12500  +-----------------+       +-----------------+     +-----------------+
```
Whole board (`ctx.board`): **(-1900, -4400, 43300, 12500)** = 45200 x 16900. The frame that holds it (plus
the end label) is zoom about **0.078**.

## The camera's path

Inside a region the camera snakes station to station (every move is to a neighbour: 4600 across or 2900 down,
a 1.0-1.2 s whip that starts about 0.35 s before the line ends and lands about 0.4 s after the next line
starts). Chapter 1 snakes vertically: (0,0) down (0,1), right (1,1), up (1,0), right (2,0), down (2,1). Chapters
2 and 3 can use the same order (they enter top-left and leave on the right). Chapters 4, 5, 6 enter top-right
and work leftwards: (2,0) (2,1) (1,1) (1,0) (0,0) (0,1), or simply (2,0) (1,0) (0,0) (0,1) if four stations do.
Between regions the camera rides the route line: `ctx.route_out(ch, (x, y), t)` draws it from the last
station's edge to `ctx.arrive(ch + 1)` (arrival points: ch2 and ch3 = 2050 left of their entry station centre,
ch4 = 1050 above it, ch5 and ch6 = 2050 right of it). The take gap (1.1 s) is the flight.

## Heroes per chapter

**Chapter 1 (built, `chapters/ch01.py`)**
- A (0,0) lines 1-2: `hook(fmt="long")`: `Print` P01 cabin, question, `Num` $4.50, red `PenMark` ring; under it
  (in the gap between the rows) a `SplitBar` $229 with a 2 % gold sliver, "ABOUT 2¢ OF EVERY $1".
- B (0,1) lines 3-5: `Txt` SO WHAT PAYS? typed on; three `Print`s (P05 cards, P06 baggage, P07 premium) with gold
  `Tag`s; the tease: `HBars` with `$?.?B` values (real proportions 8.2 : 6.185, numbers held back) + COMING UP tag.
- C (1,1) lines 6-8: board-wide `SplitBar` ($1.17T inside the bar), the $23B sliver lifts out, `Num` 2.0 %,
  push in; dashed red `Rule` at 5 % + NEVER HIGHER + IATA source.
- D (1,0) lines 9-10: `Donut` (fuel red, staff gold, rest grey) with $1.12T in the middle; `Num` 84 % with a
  progress `SplitBar` and a RECORD `Stamp`.
- E (2,0) lines 11-15: `SeatMap` (items.py): 180 seats, 151 light up; three `Num`s (151, $34,600, $680); push in
  to three seats going dark (red ring); −$690 and PROFIT ≈ $0 in red, the $680 struck through.
- F (2,1) line 16: a red `Num` 3 (a "?" until the word), SEATS, BETWEEN PROFIT AND LOSS, break-even note; route out.

**Chapter 2 (lines 17-29, 65.7 s)** suggested stations
- (0,0) 17-19: `Print` P02 (Delta jets at the gate) + four `Tag`s slapped on in turn: 1 EMPTY SEATS EXPIRE,
  2 FIXED COSTS, 3 RIVALS ADD SEATS, 4 SHOCKS HIT EVERYONE (the fourth in red, with `film.shake`).
- (0,1) 20-21: `Bars`: fuel bill 2025 $252B, 2026 forecast $350B (red, highlight), "+39%"; source IATA, June 2026.
- (1,1) 22: `HBars` net profit 2025 estimate $45B, 2026 forecast $23B (or 079's `ShrinkBar` idea: one bar halving).
- (1,0) 23-25: `Txt` 2020 huge; `Bars` with a negative value plunging below the line; `Num` −$137.7B
  (dur 0.01), then −$77 PER PASSENGER set against a small gold "$4.50 THIS YEAR".
- (2,0) 26: the same chart continued or its own `Bars`: 2021 −$40.4B, 2022 −$3.5B (one scale with 2020).
- (2,1) 27-29: `Versus`: LOST 2020–22 −$182B (red) vs EARNED 2023–26 $146B, sub "INCL. 2025 ESTIMATE AND 2026
  FORECAST"; `Stamp` NOT YET; `ctx.route_out(2, ...)` on "Follow the miles".

**Chapter 3 (lines 30-45, 80.6 s)** suggested stations
- (0,0) 30-31: `Node` AIRLINE / BANK / YOU with `Flow.link` (thick gold CASH bank -> airline, MILES airline ->
  bank -> you, a thin dashed "A SEAT, LATER" back) + `Coins`; `Print` P05 may sit beside YOU.
- (0,1) 32-33: `Print` P03 (American 737) + `Bars` $111M net profit vs $6.2B partner cash (ride the tall bar up),
  "≈ 56×", note "CASH FROM CARD & OTHER PARTNERS IS REVENUE, NOT PROFIT · 2025 FORM 10-K".
- (1,1) 34-36: `Print` P04 (Delta A350) + `Versus` $8.2B FROM AMERICAN EXPRESS (gold) vs $6.2B PRE-TAX PROFIT:
  **the film's one `boom` cue** on "eight point two" (it pays off the hook's `$?.?B`); then a `SplitBar`
  0.129 "≈ 1 IN 8 DOLLARS OF DELTA'S REVENUE".
- (1,0) 37-38: three `Card`s (or `Node`s): CASH TODAY, SEAT LATER / THE AIRLINE SETS THE PRICE / SOME MILES
  NEVER GET USED.
- (2,0) 39-42: `PaperDoc` recreation R1 (header UNITED AIRLINES HOLDINGS, INC. · FORM 8-K · JUNE 15, 2020; the
  one real sentence `F.U1_SENTENCE`; `phrase_spans` + `PenMark("highlight")` on "a MileagePlus valuation of
  approximately $21.9 billion"), push in to 1.6-1.9; beside it `Num` $6.8B "BORROWED AGAINST MILEAGEPLUS, JULY
  2020 · $3.8B NOTES + $3.0B LOAN" and the sum "≈ $1.8B (2019 EBITDA) × 12 ≈ $21.9B".
- (2,1) 43-45: `HBars` 34¢ (gold, MILEAGEPLUS) vs 18¢ (grey, AIRLINE INDUSTRY), note "EBITDA MARGIN VS INDUSTRY
  EBITDAR MARGIN, 2019"; `Txt` NOT JUST AN AIRLINE. A MILES BUSINESS.; route out downwards.

**Chapter 4 (lines 46-56, 54.4 s)** suggested stations
- (2,0) 46-48: `Print` P06 (baggage claim) + `Bars`: BAGGAGE FEES $7.4B (gold) vs NET PROFIT (AFTER TAX) $6.0B
  (grey); pen bracket on the gap; note "US AIRLINES, 2025 · US BUREAU OF TRANSPORTATION STATISTICS, MAY 2026 ·
  FEES ARE REVENUE, NOT PROFIT". (Change fees were cut from the script: do not show them.)
- (1,0) 49-50: `Versus` FEES & OTHER EXTRAS $165B (gold) vs AIR CARGO $162B, "GLOBAL AIRLINES, 2026 FORECAST".
- (0,0) 51-54: `Print` P07 (premium cabin; label PREMIUM CABIN, never "Delta") + `HBars` DELTA TICKET REVENUE,
  2025: PREMIUM $22.1B +7 % (gold), MAIN CABIN $23.4B −5 % (grey); a pen line across the bar ends.
- (0,1) 55-56: `Donut` slices 72 % tickets (grey) / fees & extras (gold) / cargo (ink), $1.17T in the middle;
  `Txt` WOULD YOU OWN ONE?; route out to the left.

**Chapter 5 (lines 57-66, 47.6 s)** suggested stations
- (2,0) 57-59: `Print` P08 (Buffett, with name `Tag`) + `PaperDoc` R2 (header BERKSHIRE HATHAWAY INC. · 2007
  SHAREHOLDER LETTER; sentence `F.W_WORST`), highlighter following the voice, red ring on "Think airlines."
- (1,0) 60-61: `PaperDoc` R3 (sentence `F.W_ORVILLE`), highlight "a huge favor by shooting Orville down".
- (1,1) or a double-wide (1,1)+(0,1) 62-64: `Timeline` from `F.USAIR`: 1989 / SOON AFTER (red) / 1998 (gold,
  label SOLD AT A GAIN) / NEXT DECADE (red, BANKRUPT ×2; two `Stamp`s).
- (0,0) or (0,1) 65-66: `Txt` HUGE & POPULAR ≠ A GOOD BUSINESS; route out to the left.

**Chapter 6 (lines 67-80, 71.6 s)** suggested stations
- (2,0) 67-68: the sum in big type: EXAMPLE tag, $250 ÷ 25,000 MILES, then `Num` 1¢ PER MILE (gold).
- (2,1) 69-71: `Bars` 1.0¢ vs 0.71¢ (red), "SAME $250 SEAT", bracket −29 %.
- (1,1) 72-73: `Coins` (symbol "M" or "✈") THE AIRLINE'S OWN CURRENCY; EARN AND SPEND · DON'T HOARD.
- (1,0) 74-75: EXAMPLE · $95 ANNUAL FEE · 1 MILE PER $1; `Num` $9,500 YEARLY SPENDING TO BREAK EVEN.
- (0,0) 76-77: `Versus` INTEREST PAID $400 (red, "$2,000 AT 20%") vs MILES EARNED $20.
- (0,1) 78: `Print` P09 (card tap) + `Node`/`Flow`: YOU -> YOUR BANK -> THE AIRLINE (gold stream).
- 79-80: the final pull-back (below). Every example in this chapter carries an EXAMPLE tag.

## The final composed pull-back (`chapters/finale.py`, lines 79-80, `ctx.t_final` = L(79) = 401.1 s)

One move from station (0,1) of chapter 6 out to the whole board: `end_card(film, doc, "HOW AIRLINES REALLY MAKE
MONEY", ctx.board, t_move=W(79, "miles") or so, fmt="long", frac=0.05)` (or its own keys with `ctx.frame`).
What reads at zoom 0.078: the six GATE tags and chapter titles (already on the board), the gold takeaway lines
(`ctx.signs[n].takeaway`, they appear at `ctx.t_final`; re-time them to the words: "miles" -> gate 3, "fees"
-> gate 4, "front seats" / "freight" -> gate 4, then 1, 2, 5, 6), and a THICK round-trip route (width about
110, gold or white, drawn gate to gate over about 2 s; the thin in-flight routes fade at `t_final - 0.3`).
Dim nothing: every station stays as its chapter left it, so the board looks populated. Lift the caption mask
for this shot only if the frame needs its lower fifth (`ctx.band.t_out = ...`); captions are still burned
over lines 79-80, so keep the end label and the gates above 74 %. Keep the engine's 2.2 s fade to black
(`film.fade_out` default); the tail after the last word is 4.6 s.
