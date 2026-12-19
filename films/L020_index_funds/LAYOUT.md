# L020_index_funds: the master board plan

"Why 93% of Fund Managers Lose to a Simple Index Fund". 16:9 long film, 1920x1080, 6:46.4 (406.37 s), 91 lines, 6 takes, 6 build
chapters + a finale. Remake of `L003_index_funds`; every number lives in `facts.py` (the old spec's constants and
asserts, copied). Coordinates below are the ones `scene.py` computes (`ctx.*`); do not re-derive them.
Line times: `beats.md` / `ctx.L(i)`; the chapter table with times is in `STATE.md`.

## One look, one accent

- **Look: `blueprint`** (deep blue paper with a fine grid), photos graded `natural`. Why: the two long films before
  this were `night` (L018: navy + gold, a route map of gates) and `charcoal` (L019: black concrete, Costco red, a
  warehouse floor plan). This one is BLUE PAPER WITH WHITE LINE DRAWING: an architect's plan of a running track.
- **The idea: a race.** Active fund managers are runners; the index fund is the **pacer**, a GREEN dot that runs at
  the market's even pace and never tries to win. Over 20 years, 93 runners in 100 finish behind it. The board is a
  six-lane running straight seen from above; each chapter is one lane. The race motif recurs: the hook's field of 100
  runners (ch1 A), the pacer alone and the active runner carrying a bill (ch1 F), the fee hurdle (ch2 F), the bet as a
  two-runner race (ch4), 164 winners dropping out and a one-year race of luck (ch5), the finish line in the finale.
- **Accent: GREEN** `ctx.GREEN = (52, 214, 124)` = **the index** (the pacer, index funds, its tiny fee, what the
  investor keeps). `scene.py` makes green the kit accent (`S.accent`), so `Num` question marks, `Donut`, `Ping`,
  `Runner` default to it. **WHITE** `ctx.WHITE` (= `S.ink`) = active funds, managers, plain values, the pen, stamps.
  **GREY-BLUE** `S.mute` = labels, notes, costs, "the rest". **Money lost to fees and costs = white HATCHING**
  (`items.Hatch`, `Runner(weight=)`) or a dashed outline (`Block(dash=)`, `Dots` state "out"). **No red, no gold.**
  Dark type only on white paper (`items.PAPER_INK`) or on a green / white `Tag` (it picks navy ink itself).
- **Paper on the plan.** Real-looking documents are white paper lying on the blueprint: `ListSheet` (an index is a
  list), `QuoteSlip` (Buffett's quote; Sharpe's title), `Slip` (dated notes). Photos lie flat (`Print(pin=False,
  border=0.02)`).
- **No GeoMap.** Nothing travels.

## Geometry (world px; a frame at zoom z shows 3840/z x 2160/z)

- **Station** = one beat or a few beats: a box **3600 x 1600** (`ctx.SW`, `ctx.SH`). `ctx.frame(t, x, y)` frames one
  at zoom 0.90 with the block between 6 % and 72 % of the frame height (frame from `y - 937` to `y + 1466`; the 74 %
  caption line at `y + 841`: all type above it).
- **Lane** = one chapter: **6 stations in a row**, pitch **4600** (`ctx.PX`) at x = 0, 4600, 9200, 13800, 18400,
  23000 (`ctx.col_x(c)`). Lane pitch **3000** (`ctx.LP`): lane n's stations are at **y = (n - 1) * 3000**
  (`ctx.lane_y(n)`). Lane lines at y = -1500, 1500, 4500 ... 16500.
  `ctx.st(ch, k)` = centre of station k **in visiting order**: odd lanes (1, 3, 5) run LEFT -> RIGHT (k = 0 at x = 0),
  even lanes (2, 4, 6) run RIGHT -> LEFT (k = 0 at x = 23000). `ctx.right(ch)` tells which.
  `ctx.rect(ch)` = `(-1900, y - 900, 24900, y + 900)`. Neighbouring stations are just outside a station frame
  (frame 4271 wide at zoom 0.90); the lanes above / below are outside it too (1500 px to the lane line).
- **The track** (`items.Track`, drawn live under everything, seen in moves, turns and wide shots): lane lines, small
  marks along them every 1150, the **START line at x = -2400** (`ctx.XS`), the **FINISH line at x = 25400** (`ctx.XF`)
  with a chequered band past it, end zones 4200 deep beyond both lines (`ctx.END`), and the **main stand** (rows of
  seats) above lane 1 from y = -4800 to -2600 (`ctx.STAND`). START and FINISH are written in 640 type between the
  stand and the track. `ctx.track.lift_t = t` brightens it (finale).
- **Lane signs**, painted in the end zone the camera ENTERS the lane from (`ctx.sign_xy(n)`; START side for 1, 3, 5,
  FINISH side for 2, 4, 6): a white numeral 1900 high, a white `LANE n` tag, the chapter title in two lines of 560.
  A small grey numeral marks the other end of each lane. `ctx.signs[n]` holds the items.
- **Whole board** `ctx.board` = `ctx.wall` = (-6900, -5100, 29900, 16800) = 36800 x 21900 (stand included).

| Ch | Sign title | Lines | Lane y | Direction | Enters at (k = 0) | Leaves from (k = 5) |
|---|---|---|---|---|---|---|
| 1 | THE RACE | 1-15 | 0 | left -> right | (0, 0), frame 0 | (23000, 0) |
| 2 | TWO WAYS TO RUN | 16-29 | 3000 | right -> left | (23000, 3000) | (0, 3000) |
| 3 | THE ARITHMETIC | 30-45 | 6000 | left -> right | (0, 6000) | (23000, 6000) |
| 4 | THE BET | 46-59 | 9000 | right -> left | (23000, 9000) | (0, 9000) |
| 5 | PICKING WINNERS | 60-74 | 12000 | left -> right | (0, 12000) | (23000, 12000) |
| 6 | THE HONEST CATCH | 75-89 | 15000 | right -> left | (23000, 15000) | (0, 15000) |
| Finale | (the whole track) | 90-91 | | | | |

```
  y -5100  ======================== the main stand (seat rows) ===========================================
           START                                                                                FINISH
  y -1500  -----|---------------------------------------------------------------------------|##----------
  lane 1   sign1|  [A k0] ->  [B k1] ->  [C k2] ->  [D k3] ->  [E k4] ->  [F k5]            |##
  y  1500  -----|---------------------------------------------------------------------------|##----------
  lane 2        |  [F k5] <-  [E k4] <-  [D k3] <-  [C k2] <-  [B k1] <-  [A k0]            |## sign2
  ...           |  (lanes 3 and 5 like lane 1, lanes 4 and 6 like lane 2)                     |##
  y 16500  -----|---------------------------------------------------------------------------|##----------
           x: -6900   -2400 (START)   0      4600     9200    13800    18400    23000     25400 (FINISH)  29900
```

## The camera path

One run per lane, then a turn. Inside a lane the camera tracks sideways from station to station (pitch 4600: a
short whip, about 0.9 s, the next station just out of frame before it). Between chapters `scene.py` adds the TURN:
two keys at zoom 0.50 over the next lane's sign, at 50 % and 76 % of the pause (`gap_after` 1.4 s at every chapter
end): the camera swings out into the end zone, past the sign, and back into the next lane. Chapter keys stay inside
`[L(first) - 0.3, E(last) + 0.4]`; first key at `L(first) + 0.45 .. 0.55`, last key at `E(last) + 0.1`.

## What each chapter puts on its lane (hero items; adjust freely, keep the facts)

Station k in visiting order; lines are suggestions that fit the voice (see `beats.md` for each line's `hero` / `typed`).
Every figure from `ctx.F` with its date label; every return shown carries `F.DISCLAIMER` as a note in that station.

- **Ch 1 THE RACE (built, see `chapters/ch01.py`)**: A 1-3 hook + the race of 100 (92.6% / 79%); B 4-6 experts vs
  autopilot, LUCK? struck, ARITHMETIC; C 7-8 COMING UP tiles; D 9-11 the list (`ListSheet`), P01, the committee's
  rules; E 12-13 BUY ALL / HOLD, `SliceBar` (cap weighting, illustration); F 14-15 the pacer alone, the active runner
  weaving with a hatched bill.
- **Ch 2 TWO WAYS TO RUN** (lane 2, right -> left). A k0 16-17: `1975` and `1976` big (white, 500); a `Slip` JOHN BOGLE
  · VANGUARD; a typeset card FIRST INDEX INVESTMENT TRUST · AUG 31, 1976 · TRACKS THE S&P 500 (a recreation: list it);
  white `Stamp` FLOP on "flopped". B k1 18: the goal as a tall dashed `Block` ($150M), what it raised as a green block
  at its foot on ONE scale ($11.3M = 7.5 % of the height), UNDER A TENTH OF THE GOAL; source `F.SRC_VANGUARD`. C k2
  19-21: a white `Runner` breaking out of its lane ahead of a green one; photo P02 (tag only A STOCK EXCHANGE); a small
  loop RESEARCH -> PICK -> SKIP -> TRADE that keeps turning (copy `Loop` from L019 items if wanted). D k3 22-23: a price
  sign drops on the white runner; a fund fact sheet (`ListSheet`-like paper, ILLUSTRATION) with one row highlighted
  EXPENSE RATIO, "% OF YOUR MONEY, EVERY YEAR". E k4 24-26: ONE $10,000 bar; at its end the active fee sliver 0.64%
  (hatched, white) and the index fee 0.05% (green hair-line), true scale (22 px and 2 px on a 3400 bar), then a LENS:
  the bar's last 1 % enlarged: `$64` vs `$5` (`F.PER_10K_*`), label `F.FEE_LABEL`, source `F.SRC_ICI_FEES`.
  F k5 27-29: the hatched sliver repeats at yearly ticks along the lane (YEAR 1, 2, 3 ...); a HURDLE drawn on the
  lane (two posts and a bar, side view) as tall as the fee: THE HURDLE · 0.64% A YEAR; the white runner must clear it
  to draw level with the pacer; on line 29 a paper slides in at the lane end with 1991 (chapter 3 opens on it).
- **Ch 3 THE ARITHMETIC** (lane 3, left -> right). A k0 30-31: Sharpe's title page as a typeset recreation (`QuoteSlip`
  or `Slip`: only "The Arithmetic of Active Management", "William F. Sharpe", "Financial Analysts Journal, 1991"),
  push in, highlight the title (`PenMark("highlight")`) on "Arithmetic". B k1 32-33: one long bar = THE WHOLE MARKET,
  split green (INDEX) + white (ACTIVE) (SPLIT: ILLUSTRATION), brackets: INDEX + ACTIVE = THE MARKET. C k2 34-36: `8%`
  lands on the whole bar, the green part, then the white part (SAY THE MARKET: 8% · ILLUSTRATION); a beam that stays
  level, +1 POINT / −1 POINT (copy `Balance` from L018 items). D k3 37-39: a waterfall 8% − 0.64% = 7.36%
  (`F.MKT`, `F.FEE_ACTIVE`, `F.AVG_ACTIVE_NET`), ringed; the hurdle of ch2 again, taller, three hatched layers FEES ·
  TRADING COSTS · TAXES SOONER (TAXABLE ACCOUNTS) (no numbers for the last two: none in the old spec).
  E k4 40-43: `kit.LineChart` of `F.grow(F.FEE_INDEX, y)` (green) and `F.grow(F.FEE_ACTIVE, y)` (white) for y = 0..30,
  $100,000 at year 0, `7% A YEAR, ASSUMED`, labels `$750,626` and `$635,843` on their words; note `F.ILLUS` +
  `F.DISCLAIMER`. F k5 44-45: the gap as a hatched block `$114,783` (`F.FEE_GAP`), FEE DIFFERENCE 0.59 POINTS A YEAR;
  line 45: a single white dot far ahead of a green pacer, with a question mark: PICK THE WINNERS?
- **Ch 4 THE BET** (lane 4, right -> left; BUILT in stage 3 with a different split, see `chapters/ch04.py` and STATE.md). A k0 46: P05 (Buffett, 2010 photo) + `$1,000,000` · FOR CHARITY · 2007.
  B k1 47-48: two lanes: the green pacer INDEX FUND (S&P 500) and a white runner HEDGE FUNDS; a rail 2008 ... 2017;
  five white cards A-E: PROTÉGÉ PARTNERS · 5 FUNDS OF FUNDS. C k2 49-51: the five cards fan out into 200 small dots
  (`Dots`, 200+); FREE TO SWITCH (dots swap); a fat hatched fee block `~2.5%` A YEAR · FIXED FEES · BUFFETT'S ESTIMATE ·
  + A SHARE OF GAINS (no index-fund fee is given for the bet: do not draw one). D k3 52-53: the race on the 10-year
  rail: ONLY three known points (start, END OF 2008: −37%, END OF 2017: +125.8%); draw the drop to −37% at year one,
  then a straight dashed climb labelled PATH BETWEEN NOT SHOWN; "And it still won" lands on the +125.8% end.
  E k4 54-56: six bars on one scale (`kit.Bars`, value labels only when landed: `fmt` that returns ""): index +125.8%
  green, A-E 21.7 / 42.3 / 87.7 / 2.8 / 27.0 white; brackets on 2.8% and 87.7%; per year 8.5% (green) vs BEST OF FIVE
  6.5%; source `F.SRC_BET`, `F.DISCLAIMER`. F k5 57-59: `$2,222,279` lands once (dur=0.01) + tag GIRLS INC. · OMAHA ·
  EARLY 2018; the `QuoteSlip` with `F.QUOTE` (three lines, highlighted line by line on "performance comes",
  "performance goes", "Fees never falter"), source `F.QUOTE_SRC`; it is a recreation (listed in photos.json). Line 59:
  FEES NEVER FALTER stays lit; a whole field of white dots appears at the lane end: EVERY FUND?
- **Ch 5 PICKING WINNERS** (lane 5, left -> right; BUILT in stage 3, see `chapters/ch05.py` and STATE.md). A k0 60-61: P04 (an old quotation board) with a lone dot far ahead
  ringed: FIND A WINNER?; a typeset report card S&P DJI · U.S. PERSISTENCE SCORECARD · YEAR-END 2025 (title only).
  B k1 62-64: `Dots` 164 (TOP QUARTER · 2021); a rail 2021 -> 2025; on "every year" they drop out in RANDOM order
  (`order="random"`, no counts on the way: the old spec gives none), `0` huge on "Zero" (line 64). C k2 65-67: TOP HALF
  · 2021 -> 2025: `4.5%` vs four coins ½ × ½ × ½ × ½ = `6.25%` (kit `Coins`), 4.5 < 6.25 drawn on one bar scale.
  D k3 68-69: a one-year `Race` (another seed, `behind` any number: label it ILLUSTRATION, no figure) where the leaders
  carry a small die; "next year" re-runs it with different leaders. E k4 70-71: `Dots` 100 (ONE DOT = 1% OF FUNDS ·
  ALIVE IN MID-2006), 63.5 go to "out" (dashed rings) -> `36.5%` STILL HERE · MID-2006 -> MID-2026 (`F.LC_SURVIVE_20Y`);
  CLOSED · MERGED. F k5 72-74: `$19.1T` green, huge; two bars 2010 19% (white) / 2025 52% (green), SHARE OF LONG-TERM
  FUND ASSETS · `F.SRC_ICI_BOOK`; line 74: a crack runs across the green pacer: THE CATCH.
- **Ch 6 THE HONEST CATCH** (lane 6, right -> left; BUILT in stage 4, see `chapters/ch06.py` and STATE.md "Done (final
  stage)": four numbered warning signs for the catches A-D, the principles on one card that slides from E to F). A k0 75-76: P06 (the NYSE facade), the list again (`ListSheet`
  with every row ticked), a few rows get a white "?" price tag: BARGAIN? NOT ASKED. B k1 77-79: the `SliceBar` of ch1
  with its first ten slices lifting; a `Donut` 40.7% (green) TOP 10 · YEAR-END 2025 · A RECORD; a band 18–23% under it,
  1990–2015; source `F.SRC_RBC`. C k2 80-82: the −37% drop of ch4 again (3 · THE FULL CRASH), an empty dashed box
  NO ONE STEPS IN; the pacer exactly on the market line: MARKET − A SMALL FEE (4 · NEVER AHEAD). D k3 83-84: a few
  white dots ahead of the pacer for several years: WINNERS EXIST; a curtain or a dashed screen IN ADVANCE?.
  E k4 85-87: a clean card of four numbered principles; 1 COSTS lights with the two fee slivers (0.64% vs 0.05%);
  2 DIVERSIFY with ~500 and 40.7%. F k5 88-89: 3 LONG TERM: 79% (2025) and 92.6% (20 years) side by side; 4 BORING IS
  SMART: LOW COSTS + TIME. `F.DISCLAIMER` in E or F.
- **Finale (lines 90-91, `chapters/finale.py`)**: see below (BUILT in stage 4: the race of 100 runs the whole straight in the
  lanes' free strips; the end label is above the board, 92.6% in the stand, the key under the board; board at 3.5-55.5 % across).

## The composed final pull-back (the end screen needs the right third calm for the last 16 s)

`meta.json` gives a 9.5 s tail: E(89) = 390.07 s, the film ends at 406.37 s, so the last 16 s start at 390.37. The
finale's pull-back starts at `E(89) + 0.1` (the pause before line 90 is 0.45 s), **arrives by about 391.6** and holds
(a slow drift, no new item in the right 40 %) to the end. Put `film.fade_out = 0.7` (the default 2.2 s darkens the
end screen).
- **Composition**: the whole track (`ctx.board`, 36800 x 21900) on the **LEFT 60 %** of the frame, between about 10 %
  and 70 % of its height (zoom about 0.063: 1 world px = 0.032 screen px at 1080p; type must be 1100+ world px to
  read). The right 40 % shows only blank blueprint paper: YouTube's end-screen cards go there.
- **What reads from that far**: the lane numerals (1900) and sign titles (560: texture only; re-set what matters at
  1200+ in the stand), the START / FINISH lines (`ctx.track.lift_t = ctx.t_final` brightens them), and:
  the 100-runner field crossing the FINISH line in big dots (r about 140; a `Race` placed across all six lanes at the
  finish, 93 behind the green pacer line, 7 ahead), and the end label painted in the stand (white `Tag` or `Txt`
  1500+): WHY THE PROS LOSE · and under it COSTS, EVERY YEAR (the script's `typed` for line 91; rule 4: do not type
  "the math of costs").
- Until `finale.py` exists `scene.py` uses `_placeholder_finale` (a plain pull-back that already leaves the right 40 %
  empty).

## Photos (all in `photos.json`, credited; graded `natural`)

| id | file | shows | planned use |
|---|---|---|---|
| P01 | nyse_facade_flag | NYSE facade with a US flag (CC BY 2.0, goetzihh) | ch1 D (used) |
| P02 | stock_ticker_exchange_hall | an exchange hall ringed by ticker boards; Japanese tickers, exchange not named by the photographer (CC BY 2.0, ehnmark) | ch2 C; tag only A STOCK EXCHANGE |
| P03 | wall_street_sign | WALL ST street sign (CC BY 2.0, southbendvoice) | ch3 D (costs) or ch2 D |
| P04 | chicago_stock_exchange_board | CHICAGO STOCK EXCHANGE QUOTATIONS board, an old trading room (CC BY 2.0, tziralis) | ch5 A |
| P05 | warren_buffett_2010_cropped | Warren Buffett, 2010 (CC BY 2.0, Aaron Friedman); 494 px wide: show it at most 1300 world px wide | ch1 C (used), ch4 A |
| P06 | nyse_facade_low_angle | NYSE facade from below (CC BY 2.0, David Blaikie); also the thumbnail photo | ch6 A |
| P07 | nyse_trading_floor_gotfryd | NYSE trading floor, crowded (CC0, Bernard Gotfryd / Library of Congress, undated) | ch1 B (used) |

No photo of John Bogle or William Sharpe exists in `assets/photos/` and none was fetched: use typeset cards.
Recreations (typeset, only real words) must be listed in `photos.json` `recreations` when a chapter adds one.
