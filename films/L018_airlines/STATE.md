# L018_airlines: build state (read this first, then LAYOUT.md)

Long cinematic film, 1920x1080, **6:52.4 (412.365 s)**, 80 lines, 7 takes. "How Airlines Really Make Money: $4.50
a Passenger". Remake of `L005_airlines` (owner order: no new research; use only the old spec's facts).
Built in stages by several agents (15 Dec 2026). **STATE: FINISHED (stage 4).** All six chapters and the finale are
built, the full film is rendered and reviewed: `out/final_captions.mp4` (1920x1080, burned captions), `out/final.mp4`
(no captions), `out/captions.srt`, `credits.md`, `out/contact_sheet_final.jpg`; pipeline spec
`pipeline/specs/L018_airlines.json`, `output/L018_airlines.mp4`, thumbnail and `output/L018_airlines_chapters.txt` (from
`tools/film_spec.py`). Nothing is uploaded or scheduled; stage 4 committed and pushed nothing.

## Done (stage 1)

- `facts.py`: every constant, date label, quote and assert of `pipeline/specs/L005_airlines.py`, copied.
  `python3 films/L018_airlines/facts.py` re-runs the asserts (all pass). On-screen figures come from here.
- `script.json`: the whole film, 80 lines, `text` / `spoken` / `hero` / `typed` / `gap_after` per line,
  `fact_notes` (source comments of the old spec + the arithmetic). Lint: 0 warnings. `beats.md` is timed.
- Voice: Kokoro `af_heart`, speed 1.05, lead 0.4 s, tail 4.6 s (`meta.json`). `audio/narration.m4a`,
  `audio/timing.json`, `audio/words.json` (measured word times) exist and match. `split_takes`: 0 flagged.
  A faster-whisper transcript was diffed against the spoken text: only number formatting differs.
  **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not re-run `voice`:** every time
  in every chapter would move. (`hero` / `typed` may be edited; then run only
  `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L018_airlines`.)
- `meta.json`: title, description, tags, localizations, sources, thumbnail from the old spec; 7 YouTube
  chapters as `{"title", "line"}` (hook + brutal math are two YouTube chapters inside build chapter 1).
- `photos.json` + `assets/`: 9 credited photos P01-P09 (all reused from `assets/photos/`, CC BY 2.0 or CC0),
  graded `natural`; 3 `recreations` (R1 United 8-K page, R2 / R3 Buffett letter pages: PaperDocs still to draw).
- `LAYOUT.md`: look, accent, geometry, region table, suggested stations and items per chapter, the finale.
- `scene.py` (scaffold), `items.py` (`SeatMap`, `Rule`, `Arrow`), `probe_ch.py` (contact sheet per chapter).
- **Chapter 1 complete**: `chapters/ch01.py`, lines 1-16, 0:00-1:27. Probed (one still per line + in-between
  moments), five station moves stripped, fixed over three rounds. `out/contact_ch01.jpg`, `out/strips_ch01.jpg`.
  720p draft with voice: `out/draft_ch01.mp4`.

## Done (stage 2)

- **Chapter 2 complete**: `chapters/ch02.py`, lines 17-29, 1:28-2:34. Stations in visiting order:
  A (0,0) P02 + four numbered reason tags (the fourth red, shake) and a red tag UNSOLD AT DEPARTURE = $0;
  B (0,1) fuel `Bars` $252B / $350B, red +39 %; C (1,1) profit bar cut in half (the right half fades to a dashed
  red ghost, HALF GONE), $45B / $23B; D (1,0) 2020 ("????" until spoken), GROUNDED stamp, a red bar plunging under
  the $0 line, −$137.7B, −$77 per passenger against "2026 FORECAST: +$4.50"; E (2,0) the three loss years hanging
  on one scale; F (2,1) `Versus` −$182B / $146B over two `StackBar`s built year by year on one scale, the gap a
  dashed ghost stamped NOT YET; route out from F's right edge.
- **Chapter 3 complete**: `chapters/ch03.py`, lines 30-45, 2:35-3:56. A (0,0) `Node` / `Flow` deal (thin white
  MILES streams, a thick gold CASH stream back, coins, P05, a dashed SEAT, LATER return); B (0,1) P03 + `Bars`:
  $111M sliver against the $6.2B tower, the camera rides the tower up (zoom 1.3) and pulls back to "≈ 56×";
  C (1,1) P04, `$8.2B` ("$?.?B" until the word, **the film's one `boom`**, shake), $6.2B under it with two
  underline bars in true proportion, then a `SplitBar` 1 in 8; D (1,0) three `Panel` cards with pictograms;
  E (2,0) `PaperDoc` R1 (push in to 1.68-1.86, three highlighter strokes + red underline on $21.9 billion), `$6.8B`
  and the sum $1.8B × 12 ≈ $21.9B; F (2,1) two one-dollar tracks (34¢ gold, 18¢ white), the chapter line in big
  type; route out from F's right edge, downwards (`bend=-0.1`).
- Probed (a still per line + in-between moments), every station move and both gate-to-gate whips stripped, fixed
  over five rounds: `out/contact_ch02.jpg`, `out/contact_ch03.jpg`, `out/strips_ch02.jpg`, `out/strips_ch03.jpg`.
  720p draft with voice of both chapters: `out/draft_ch02_03.mp4` (88-236 s, 4440 frames, about 5 min to render);
  20 frames pulled from it and checked.
- New reusable items in `items.py`: `Block` (a rectangle that grows on from one side; `dash=` makes a dashed
  "ghost" outline), `StackBar` (one bar built from labelled segments in turn, one scale), `Panel` (a rounded
  card in the look's panel colour; content is added on top as separate items).
- `scene.py`, `script.json`, `ch01.py` and the kit were not touched. No ctx additions.
- Departures from LAYOUT.md (positions and hand-offs kept): ch2 A lists the tags beside the photo (four tags
  on the photo hid it); ch2 C / F use bars with ghosts instead of plain `HBars` / `Versus` only; EARNED is GOLD
  (not green: LAYOUT's colour rule); ch3 C stacks the two numbers instead of a `Versus` (the $8.2B can be 600
  tall); ch3 D uses `Panel`s, not `Card`s (engine `Card` is a light panel); ch3 F uses two `SplitBar` dollar
  tracks, not `HBars`. Labels changed from the script's `typed` to respect rule 4: "SEAT, LATER", "AIRLINE
  INDUSTRY" (the narrator says "a seat, later" / "the whole airline industry"). `beats.md` was not regenerated.

## Done (stage 3)

- **Chapter 4 complete**: `chapters/ch04.py`, lines 46-56, 3:57-4:51. Stations in visiting order (in from above,
  then leftwards): A (2,0) P06 + `Units`: 7.4 gold suitcases (one = $1B of baggage fees) over 6 white coins (the US
  industry's net profit after tax), a dashed line and a red ring on the suitcases that stick out; B (1,0) a
  `Balance`: the $165B weight (FEES & EXTRAS) drops and tips it, the $162B weight (AIR CARGO) drops and it swings
  back to almost level (final tilt 2.2 degrees, fees the lower pan); C (0,0) P07 on the RIGHT (the camera comes
  from there), Delta's two ticket bars on one scale against their 2024 marks (a dashed tick in the gold bar, a red
  dashed ghost after the grey bar), +7% / −5% VS 2024, push in on the bar ends (zoom 1.32-1.35): ALMOST LEVEL;
  D (0,1) `CentGrid`: $1 as 100 coins (72 white tickets, 14 gold fees & extras, 14 blue-grey cargo), `72¢`
  ("??¢" until the word), WOULD YOU OWN ONE?; route out from the grid's left edge, up to gate 5.
- **Chapter 5 complete**: `chapters/ch05.py`, lines 57-66, 4:52-5:40. The documentary beat: paper on the dark board.
  A (2,0) P08 (tag WARREN BUFFETT, note PHOTO: 2010) + `PaperDoc` R2, push in (1.66-2.05): five highlighter passes
  follow the voice through `F.W_WORST`, "Think airlines." ringed in red pen; B (1,0) `PaperDoc` R3 beside a chalk
  `Sketch` of an early biplane (tag KITTY HAWK); close-up at 1.25-1.28 holds page and sketch, three highlighter
  passes, red underline on "shooting Orville down", a red stroke across the sketch on "shooting"; C (1,1) US Air on
  four paper `Slip` cards along a red `StringLine`: 1989 / SOON AFTER (a red corkscrew on "tailspin", DIVIDEND
  STOPS) / 1998 SOLD AT A GAIN / NEXT DECADE with two BANKRUPT stamps; the camera holds cards 1-2 (zoom 1.4), then
  slides to cards 2-4 (1.45); D (0,1) twelve `Route` arcs between six gold dots (airlines connect the world), then
  HUGE & POPULAR / ≠ A GOOD BUSINESS; the route out starts at the leftmost dot.
- Probed (a still per line + in-between moments), all eight station / gate moves stripped, fixed over five rounds:
  `out/contact_ch04.jpg`, `out/contact_ch05.jpg`, `out/strips_ch04.jpg`, `out/strips_ch05.jpg`. 720p draft with
  voice of both chapters: `out/draft_ch04_05.mp4` (236-340.2 s); 8+ frames pulled from it and checked.
- New reusable items in `items.py`: `Units` (a row of unit pictograms, the last cut to its fraction; glyph `bag`,
  `coin` or `block`), `Balance` (two pans, labelled weights that drop on their cues, a damped beam; `tilts=`),
  `CentGrid` (100 coins filled group by group; `span(i)`), `Slip` (a paper index card with pin, title and timed
  lines), `Sketch` (a line drawing that draws itself) with the stroke makers `flyer()` and `spiral()`.
- `scene.py`, `script.json`, chapters 1-3 and the kit were not touched. No ctx additions. `photos.json`
  `recreations` gained one line (the biplane sketch). `beats.md` was not regenerated.
- Departures from LAYOUT.md (positions, order and hand-offs kept): ch4 A uses unit pictograms, not `Bars`; ch4 B a
  balance, not a `Versus`; ch4 C puts the photo right and the bars left, bars are `Block`s with 2024 marks, not
  `HBars`; ch4 D a coin grid, not a `Donut` (chapter 1 already has a ring); tickets are white, cargo blue-grey.
  ch5 C uses paper cards on a thread, not the kit `Timeline` (its sub-lines shrink under the 84 px floor on four
  ticks); ch5 D adds the route fan. Labels changed for rule 4: FEES & EXTRAS (the narrator says "fees and other
  extras"), PREFERRED STOCK and BERKSHIRE BUYS on the 1989 card, SOLD AT A GAIN, NEXT DECADE.

## Done (stage 4: chapter 6, the finale, the finished film)

- **Chapter 6 complete**: `chapters/ch06.py`, lines 67-78, 5:41-6:41. Stations in visiting order (in from the right):
  A (2,0) LESSON 1: a mile coin "= ?¢" and a boarding pass (`Ticket`) priced $250 OR 25,000 MILES; `1¢` lands on the
  word; B (2,1) the same pass repriced (25,000 struck in red pen, 35,000 MILES in red, SAME SEAT tag), the coin
  (`PieCoin`) loses a 29 % wedge that stays as a red dashed ghost, `0.71¢`, −29%; C (1,1) an AIRLINE node prints five
  mile coins that shrink on "change"; a hoard of coins crossed out, EARN -> SPEND -> a small pass; D (1,0) LESSON 2: a
  drawn card (`PayCard`), ANNUAL FEE $95, $ coin -> M coin; `$9,500` and a spending bar (a dashed ghost first) whose 1 %
  gold sliver is ringed: 9,500 MILES × 1¢ = $95: THE FEE; E (0,0) a card tagged UNPAID BALANCE, $2,000 OF DEBT × 20%
  INTEREST, twenty red `Units` blocks = $400 over one gold block = $20 (ONE BLOCK = $20); F (0,1) P09 (YOU) -> YOUR
  BANK ("?" until the word; ITS BEST CUSTOMER) -> THE AIRLINE with the thick gold stream. A, B, D, E carry an EXAMPLE tag.
- **Finale complete**: `chapters/finale.py`, lines 79-80, 6:41-6:52. One zoom about a fixed screen point from station F
  to the whole board, arriving on "They" (403.5 s), then a held, slowly drifting final frame to the end (`film.fade_out`
  = 0.7 s, set in finale.py). The final frame: gold end label HOW AIRLINES REALLY MAKE MONEY top left; the board as a
  "route map": a thick gold line (`Trail`) under the gate titles, out along the top row, round the right end and back
  along the bottom row, with six numbered stops; gate 3 turns gold on "miles", gate 4 on "fees", a `Ping` ring on the
  station each of the four words belongs to; under the board `$4.50` NET PROFIT PER PASSENGER · ALL THE WORLD'S
  AIRLINES · IATA 2026 FORECAST (the hook's number, paid off).
- **End-screen area**: from line 78 (6:35) to the last frame the RIGHT THIRD of the frame is empty board on purpose
  (station F is laid out in the left two thirds of its frame; the final board fills the left 65 %). YouTube end-screen
  cards go there. The 2 s pull-back (6:41-6:43) necessarily sweeps other stations through it.
- New reusable items in `items.py`: `Ticket` (a boarding pass with its own timed text lines, `at(fx, fy)`), `PieCoin`
  (a coin that loses a wedge; `wedge_xy()`), `PayCard` (a drawn payment card, no brand), `Trail` (a thick rounded line
  through points, draws on), `Ping` (rings that open from a point; for very wide shots).
- Departures from LAYOUT.md: chapter 6 uses the pass / coin / blocks instead of `Bars` and `Versus` (chapters 1-4 already
  use those); the gate signs' small gold takeaway lines are NOT shown in the finale (15 px high at that zoom:
  finale.py moves their `t_in` past the end) and the board is NOT full-frame (end-screen area, above); the round-trip
  line is not closed (gate 6 sits under gate 1). Labels changed for rule 4: THE VALUE OF ONE MILE, REWARDS HAVE A PRICE,
  OF YEARLY SPENDING TO BREAK EVEN, UNPAID BALANCE, ITS BEST CUSTOMER, FOLLOW THE SWIPE.
- Sound: finale.py adds one quiet `riser` (gain 0.28, 1.3 s) into the start of chapters 2-6. 256 cues in all (boom 1,
  impact 51, whoosh 54, pop 47, slide 27, shimmer 20, pencil 19, marker 16, ticks 8, riser 5, stamp 5, snip 3); the
  densest 1.5 s window has 5 cues (314.7 s), so nothing was thinned.
- Continuity pass: the 3 s around every chapter boundary and the whole pull-back were probed (`out/contact_custom.jpg`
  is overwritten by each such probe); no item of one chapter shows in another, no label collides in the wide shot.
  No earlier chapter file was edited. `scene.py`, `script.json`, the voice and the kit were not touched.
- Probes: `out/contact_ch06.jpg` (a still per line + in-between moments + the finale), `out/strips_ch06.jpg` (the whip
  in from chapter 5, the five station moves, the pull-back).
- **Final render** (20:37 UTC, 15 Dec): `tools/film_build.sh films/L018_airlines final` took 51 min on this 4-CPU
  machine (sound + mix 1.5 min, 12,371 frames at 1080p on 3 workers 35.5 min, burned captions 14 min; not the 70-100
  min first feared). Mix: -15.0 LUFS. `out/final_captions.mp4` is 1.06 GB (6:52.3, h264 + aac), `out/final.mp4` 1.37 GB.
- **Review of the finished film** (`out/contact_sheet_final.jpg`: 37 frames, one every 12 s plus the first, the final
  hold and the last): frame 0 is the hook (photo, question, $4.50); captions (highlighter style, bottom band) are
  readable and never over a hero; no empty frame except two mid-whip frames in the pauses between lines (2:18, 3:18);
  the final composition holds bright from 6:44 to 6:51.7, then the 0.7 s fade (the very last frame is near black).
  One blemish, left in: at 6:17.9 the fading label A YEAR OF SPENDING ON THE CARD crosses the breathing "$?,???" for
  about 0.3 s. **`chapters/ch06.py` was fixed for this AFTER the render** (the label's `t_out` is now `L(75) - 0.85`),
  so the source is 0.6 s of one label fade ahead of `out/final*.mp4`; the next render picks it up. Not worth 51 min.
- **Transcript check** (faster-whisper `small.en` on `audio/narration.m4a`, diffed against `spoken`; 85.9 % raw match,
  every difference but these is number formatting): line 27 "Add it up" heard as "added up"; line 33 "paid it six
  point two" heard as "paid at 6.2"; lines 53-54 "main cabin" written "Maine cabin" (a homophone); line 79 "make it
  from miles" heard as "make it for miles". All small; nothing was re-voiced.
- `tools/film_spec.py`: chapters file 0:00 / 0:25 / 1:28 / 2:34 / 3:56 / 4:52 / 5:40 (matches the line times); the
  thumbnail (3 SEATS / FROM A LOSS over the cabin photo) reads well; its `tag` text (SO WHAT PAYS?) is not drawn.
- **For a re-render**: run only `tools/film_build.sh films/L018_airlines final` (never `voice`), then
  `python3 tools/film_spec.py films/L018_airlines`. Do not edit scene files while it runs (the workers import them).
  If the end-screen area is not wanted, change `zf` and `c1` in finale.py (the board's share of the frame and its
  left / top margin) and give station F back its centre (`fcx` in ch06.py).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | State |
|---|---|---|---|---|---|---|
| 1 The $4.50 problem | `chapters/ch01.py` | 1-16 | 0.40 | 87.00 | 87 s | BUILT |
| 2 Why it's so hard | `chapters/ch02.py` | 17-29 | 88.10 | 153.84 | 66 s | BUILT |
| 3 The miles machine | `chapters/ch03.py` | 30-45 | 154.94 | 235.53 | 81 s | BUILT |
| 4 Bags, seats & freight | `chapters/ch04.py` | 46-56 | 236.63 | 291.02 | 54 s | BUILT |
| 5 Buffett's warning | `chapters/ch05.py` | 57-66 | 292.12 | 339.68 | 48 s | BUILT |
| 6 What it means for you | `chapters/ch06.py` | 67-78 | 340.78 | 400.54 | 60 s | BUILT |
| Finale | `chapters/finale.py` | 79-80 | 401.14 | 412.37 | 11.2 s | BUILT |

Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`. The spoken text of each line: `script.json`.

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file
exists the chapter is a placeholder (its region + gate sign framed for its whole line range), so the film
always builds. Copy the shape of `chapters/ch01.py`.

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) - 0.3, E(last) + 0.4]`. Items may
   appear up to 0.8 s before `L(first)` (so the board is not empty when the camera lands). Chapter 6 stops
   at `E(78) + 0.4`; lines 79-80 belong to `finale.py`.
2. **Own region only.** Everything sits inside `ctx.rect(n)`; the only thing that leaves it is
   `ctx.route_out(n, (x, y), t)` (the white route line to the next gate; not for chapter 6).
3. **Facts from `ctx.F` only**, with the date label of each figure on screen (`2026 FORECAST`, `2025
   ESTIMATE`, `2025`, `MAY 2026`, `JUNE 2020` ...; see `fact_notes`). No number that is not in `facts.py`.
   Examples and the one-flight sum carry `EXAMPLE` / `ILLUSTRATION` on screen. A fact lands at once:
   `Num(..., dur=0.01)` (a rolling number passes through other real-looking figures).
4. **Show a phrase one way**: do not type on screen, word for word, what the narrator says (3+ words).
5. Do not edit `films/_kit/kit.py`, `scene.py` geometry or other chapters. New reusable items go in `items.py`.

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing`; search the SPOKEN text: "eighty-four", not "84") |
| `ctx.add(item)` | `film.add` |
| `ctx.st(ch, col, row)` | centre `(x, y)` of a station; `ctx.rect(ch)` region rect; `ctx.ORG`, `ctx.LINES`, `ctx.TITLES` |
| `ctx.frame(t, x, y, w=3600, h=1600, zoom=None, rot=0, strength=0.4, radius=None, light=None)` | camera + light key that frames a block inside the safe box (block between 6 % and 72 % of the height); returns the zoom. `ctx.fit(w, h)` = that zoom |
| `ctx.cam(t, x, y, zoom, rot=0, radius=None, strength=0.5, light=None, at=None, ax=None)` | `kit.Cam`: puts a hero POINT 50 % across, 40 % down (push-ins). `light=(x, y)` moves only the spotlight |
| `ctx.head(text, x, y, t, size=120)`, `ctx.note(text, x, y, t, size=84)` | station header (mute, tracked) and source / assumption line (84 is the floor) |
| `ctx.route_out(ch, (x, y), t)`, `ctx.arrive(ch)` | the route line out of chapter ch; where the line from the chapter before lands |
| `ctx.S` | kit look colours: `S.ink`, `S.mute`, `S.panel`, `S.rail`, `S.accent` (gold), `S.bad` (red) |
| `ctx.GOLD`, `ctx.RED`, `ctx.GREEN`, `ctx.SW`, `ctx.SH`, `ctx.PX`, `ctx.PY`, `ctx.SAFE` | constants |
| `ctx.F` | `facts.py` |
| `ctx.t_final`, `ctx.board`, `ctx.signs[n]` (`.tag`, `.title`, `.takeaway`), `ctx.band` | for the finale: start of the pull-back, the whole board rect, the gate signs, the caption mask |

### Coordinates and the safe box

World px, x right, y down; a frame at zoom z shows 3840/z x 2160/z. Captions are burned over the bottom
26 %, and `scene.py` masks the bottom 20 % with plain board (`CaptionBand(top=0.80)`), so **anything below
74 % of the frame is lost**: `probe_ch.py` draws a magenta line at 74 %; all type must sit above it.
A station (3600 x 1600) framed by `ctx.frame` sits at zoom 0.90. Text baselines: `Txt` / `Num` `y` is the
baseline. Naming in a chapter: `ax, ay = ctx.st(n, 0, 0)` ... one letter per station in visiting order.

### Timing pattern that works (from chapter 1)

- Arrive: `frame(L(i) + 0.4 .. 0.55, ...)`. Hold = a second key just before leaving with zoom x 1.03-1.05
  and a small drift (`frame(E(i) - 0.3, x + 40, y, zoom=ctx.fit(SW, SH) * 1.04)`); the spline never stops.
- Leave about 0.35 s before the line ends; the next station's first key 0.4-0.55 s into the next line: a
  1.0-1.2 s whip. Put the next station's header / chart frame on the board 0.5-0.8 s BEFORE its line starts
  (or the camera lands on empty board: see the strip check).
- Hits: `t = W(i, "word")`; bars and rings start 0.1-0.2 s before the word, numbers land on it, pen marks
  0.25-0.3 s after. A visible change every 6-8 s at most (new item, push-in, or the light moving to
  another part of the station with `light=`).
- A vertical station move (2900 px) passes over empty board for about 0.3 s: give the next station something
  that is on the board 0.6 s before its line (a header, an empty `Panel`, a `Num(spin_from=...)` showing "????").
  Horizontal moves blur at once: leave 0.2 s (not 0.35) before the line ends if a number has just landed.
- A fact the narrator says late in a line: put its `Num` on the board early with `spin_from=` ("$?.?B" breathing
  in gold) so the station is never empty, and land it on the word with `dur=0.01`.
- `Bars` / `HBars` roll their value while the bar grows: pass `fmt=lambda v: ""` (or a constant string) and
  land a separate `Num` on the word. Negative `Bars` hang below the baseline; their labels sit far below, so pass
  `label=""` and write the years above the line with `Txt`.
- Push-ins (zoom 1.25-1.9): check what the tighter frame cuts; move labels so a word is either fully in or
  fully out. At zoom z the frame top is `y_hero - 0.40 * 2160 / z` and the safe bottom `top + 0.74 * 2160 / z`.

### Sizes that read in 16:9 (world px, station zoom 0.90)

Hook question 270-450; hero number 500-900; second-rank numbers 260-320; labels beside numbers 120-170;
headers 110-120; source notes 84-100 (never smaller); `Tag` 105-120; `Stamp` 150; pen width 11-15; `Donut`
r 500; `SplitBar` h 230-380; `HBars(bar_h=190, gap=110, label_size=112)`; photos (`Print(pin=False,
border=0.02)`) about 1060 wide in a row of three, up to 1500 alone.

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L018_airlines/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg  (seconds)
python3 films/L018_airlines/probe_ch.py 2 --extra 95.5,120.3   # add pushed-in or in-between moments
python3 films/L018_airlines/probe_ch.py 0 --times 87.5,88.4    # any times -> out/contact_custom.jpg
tools/film_build.sh films/L018_airlines strip 86.6:88.6:4      # a move as 4 frames -> out/probe/strip_*.jpg
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L018_airlines --t0 88 --t1 155 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a      # 720p draft of one chapter (about 3 min for 90 s)
```
LOOK at the sheet with the Read tool (it is 2560 px wide; it reads fine as it is), fix, repeat. Then strip
every station-to-station move and the whip in from the chapter before.

## Known quirks

- `kit.hook(fmt="long")` is used without its `cam=`; chapter 1 frames it with `ctx.frame`.
- kit `Txt` takes no `sfx=` argument (it raises: unknown style argument); `Tag`, `Num`, `Print` do.
- `Shade` is not needed inside a region: at zoom >= 0.85 the neighbouring stations are out of frame and the
  spotlight dims the rest. Only a region-wide pull-back (zoom about 0.27) shows several stations at once.
- `SplitBar` draws its part from the LEFT end; put the label that belongs to the sliver on the left.
- Dark type on a bar: `Num(..., rgb=kit.NAVY, shadow=False, pop=False)` (used for $1.17T inside the bar).
- `Num(spin_from=t0)` shows "?" from t0 until the word: used so station F is not empty before "three".
- Type-on text that the camera whips onto should start 0.05 s into the line, not 0.35.
- `PaperDoc` pages are recreations: only the words in `facts.py` (`U1_SENTENCE`, `W_WORST`, `W_ORVILLE`),
  grey rows for the rest; they are already listed in `photos.json` `recreations`.
- P07 is a British Airways cabin: label it PREMIUM CABIN, never Delta. P05 shows an American Express card
  (fine beside the Delta / American Express beat; do not imply endorsement). P08 is a crop of a 2010 photo.
- The probe tile's black label box (top-left, 190 x 24 px) hides a header that starts under it: that is the
  label, not a cut. A real cut shows at the tile's edge.
- `frame(...)` at zoom `Z * 1.05` and above with the centre moved 100 px sideways brings a full-width station's
  outer edge to within 70 px of the frame edge: keep sideways drifts under 50 px for stations 3500 wide.
- Chapter 3 B (the tower) rises to y = `by - 730`, into the gap above the station; the wide key frames a block
  3500 x 1840 centred on `by - 120` (zoom 0.78). Nothing of station A (bottom at `ay + 700`) is in that frame.
- `Num(x, y, size, 0, 1e9, spin_from=t, fmt=lambda v: "= ??? MILES")` is a label that breathes and never lands
  (chapter 3 D, card 2).
- `PaperDoc` header lines are not shrunk to the page: 54 px is the limit for 30 characters on a page 1320 wide.
- A WIP commit of chapters 2-3 (`1a75a7e`) was made from outside stage 2 while it was still being fixed; the
  files on disk are newer than that commit.
- Each `Num(hit=...)` adds an `impact` cue (21 in chapters 2-3, plus the one `boom` at 177.2 s): the sound pass
  may want to thin them.
- The placeholder text "CHAPTER n · LINES ... · TO BUILD" disappears when the chapter module exists.
- Whisper heard line 27's "Add it up" as "start up"; judged a transcription slip, not re-voiced.
- Chapter 6 hand-off: chapter 5's last camera key is at E(66) + 0.3 on station (0,1) of region 5 (centre about
  x 15840, y 11560, zoom 0.90); its route line runs from (14540, 11410) up-left to `ctx.arrive(6)` = (11250, 8700),
  2050 right of station (2,0) of region 6. Chapter 6's first key should land at L(67) + 0.45 (a 1.9 s flight of
  about 7000 px: mid-flight shows only the route line for 0.3 s, as at gates 4 and 5). Put station (2,0)'s first
  item on the board 0.7 s before L(67).
- Rule 4 against the script's `typed`: check each label of chapter 6 against the SPOKEN line before using it
  (stage 3 had to change four).
- A close-up must leave a neighbour's type fully out: compute the frame (`3840 / z` wide, hero 50 % across unless
  `ax=`) and move the neighbour (photo, header) rather than accept a cut tag. A header that a later push-in would
  cut can sit lower, beside the hero (ch5 B, C), or stay out by `at=0.36` (ch5 A).
- The caption mask starts to fade the board at 77 % and is solid from 80 %: a note line placed between 74 % and
  80 % of a CLOSE frame shows half. Put notes above 74 % or below 80 % of every frame that sees them (ch5 B's
  note is on one line at `by + 750`, under the band in the close-up, readable in the wide frame).
- `PaperDoc(rows=12, sentence_size=66)` on a page 1460 wide gives 78 px leading; the highlighter is
  `PenMark("highlight", hx, hy - 8, hw + 30, width=70)` per `phrase_spans` span (helper `swipe()` in `ch05.py`).
- The font has "≠" only in a fallback face (thin): it is set at 470 beside 360 type.
- Cues in chapters 4-5 (236-340 s): 13 `marker`, 11 `impact`, 10 `whoosh`, 10 `pop`, 6 `slide`, 6 `pencil`,
  5 `shimmer`, 2 `stamp`; no `boom`.
- The whip into gate 4 passes the gate sign ("FREIGHT" fills the frame for 2-3 frames): intended.
- Film length is 6:52, inside the stage brief (6-7 min) but under `docs/FILM_BRIEF.md`'s 8-10 min for long films.

## Remaining checklist

- [x] `chapters/ch02.py` (lines 17-29), probe + strips + contact sheet
- [x] `chapters/ch03.py` (lines 30-45): PaperDoc R1; the film's `boom` on $8.2B (do not add a second boom)
- [x] `chapters/ch04.py` (lines 46-56), probe + strips + contact sheet + 720p draft
- [x] `chapters/ch05.py` (lines 57-66): PaperDocs R2, R3; US Air cards; probe + strips + contact sheet + 720p draft
- [x] `chapters/ch06.py` (lines 67-78), `chapters/finale.py` (lines 79-80), probes + strips + contact sheet
- [x] Sound: risers into chapters 2-6; cue density checked
- [x] Continuity pass over every chapter boundary and the whole-board pull-back
- [x] `tools/film_build.sh films/L018_airlines final`; `out/contact_sheet_final.jpg` reviewed
- [x] Transcript check (faster-whisper `small.en`); `credits.md`; `tools/film_spec.py` (pipeline spec, thumbnail, chapters)
- [ ] NOT done on purpose: upload, schedule, commit, push (the parent session does these)
