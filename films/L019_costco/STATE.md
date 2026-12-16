# L019_costco: build state (read this first, then LAYOUT.md)

Long cinematic film, 1920x1080, **6:27.9 (387.85 s)**, 85 lines, 9 takes. "How Costco Makes Money (It's Not the
Groceries)". Remake of `L001_costco` (owner order: no new research; use only the old spec's facts).
Built in stages by several agents. **STATE: stage 1 done (16 Dec 2026): script, voice, board plan, scaffold and
chapter 1.** Chapters 2-6, the finale, sound, the final render and the pipeline spec remain (checklist at the end).
Nothing is uploaded, scheduled, committed or pushed by the stages; the parent session does that.

Model for structure and quality: `films/L018_airlines/` (finished; read its `STATE.md` for more tricks). This film
must NOT look like it: L018 is `night`, navy + gold, a route map of six gates; this one is `charcoal`, white paper
on a black concrete floor with ONE red accent, a warehouse floor plan of six aisles. See LAYOUT.md.

## Done (stage 1)

- `facts.py`: every constant, date label, quote and assert of `pipeline/specs/L001_costco.py`, copied.
  `python3 films/L019_costco/facts.py` re-runs the asserts (all pass). On-screen figures come from here.
- `script.json`: the whole film, 85 lines, `text` / `spoken` / `hero` / `typed` / `gap_after` per line, `fact_notes`
  (the old spec's source comments + the arithmetic per chapter + what was cut). Lint: 0 warnings. `beats.md` is timed.
  The story order differs from the old video: hook and maths, then the history (1976 -> 1993 -> today, so story time
  only moves forward), prices, membership, flywheel + risks, the viewer's own sums, the close.
- Voice: Kokoro `af_heart`, speed 1.05, lead 0.4 s, tail 6.0 s (`meta.json`). `audio/narration.m4a`,
  `audio/timing.json`, `audio/words.json` (measured word times) exist and match. `split_takes`: 0 flagged.
  Transcript check (faster-whisper `small.en`, diffed against `spoken`): every number, name and year was heard
  right; the first take had "Think Amazon Prime" heard as "The Amazon Prime", so line 82 now says "Think of Amazon
  Prime" and the voice was rebuilt. Left: line 77 "Now the upgrade. Executive gives" heard as "The executive gives"
  (harmless). Everything else that differs is number formatting.
  **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice`:**
  every time in every chapter would move. (`hero` / `typed` may be edited; then run only
  `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L019_costco`.)
- `meta.json`: title, description (+ one sentence saying the examples are illustrations), tags, localizations,
  sources, thumbnail ($5.9B / COSTCO'S REAL BUSINESS over the storefront photo) from the old spec; `pillar`
  business; 8 YouTube chapters as `{"title", "line"}` (hook + maths are two YouTube chapters inside build chapter
  1; flywheel + risks are two inside build chapter 5).
- `photos.json` + `assets/`: 9 credited photos, all CC BY 2.0, graded `natural`; recreations C1-C3 (card, receipt,
  pictograms) and R1 (the 10-K phrase, still to draw in chapter 3).

  | id | shows | used so far |
  |---|---|---|
  | P01 | Costco Wholesale sign on a warehouse wall | ch1 hook; thumbnail |
  | P02 | an aisle inside a Costco warehouse (racking, pallets) | ch1 "coming up"; free for ch5 |
  | P03 | food court: the menu board that reads "hot dog or Polish sausage and 20 oz. soda 1.50" (undated; has people in it) | free (ch2 / ch3) |
  | P04 | a Costco hot dog and a soda cup | ch1 "coming up"; free for ch2 |
  | P05 | Kirkland Signature water bottles | free (ch3 / ch5) |
  | P06 | archive photo (undated, B&W) of a Costco warehouse from outside. NOT the first one: tag it ARCHIVE PHOTO | free (ch2) |
  | P07 | cases on pallets under racking inside a Costco | free (ch5) |
  | P08 | rows of Costco shopping carts | free (ch4 / ch6) |
  | P09 | crop of P03: just the menu board with the 1.50 | free (ch2 / ch3; `HiPrint` for a push-in) |

  New photos only if a chapter truly needs one (`tools/fetch_photo.py`, then `tools/film_photo.py`, then
  `python3 .claude/skills/cinematic-film/scripts/prep_assets.py --project films/L019_costco`; never `voice`).
  Openverse answered 429 for minutes at a time on 16 Dec; "Costco membership card", "Price Club" and "Costco
  checkout" found nothing usable. There is no photo of Sol Price: do not look for one, use a `Slip`.
- `LAYOUT.md`: look, accent, geometry, the aisle table, suggested stations and items per chapter, the finale.
- `scene.py` (scaffold), `items.py`, `probe_ch.py` (contact sheet per chapter).
- **Chapter 1 complete**: `chapters/ch01.py`, lines 1-17, 0:00-1:12. Probed (one still per line + in-between
  moments), every station move and the U-turn stripped, fixed over five rounds: `out/contact_ch01.jpg`,
  `out/strips_ch01.jpg`. 720p draft with voice: `out/draft_ch01.mp4` (0-74.2 s, 2 min to render); 12 frames pulled
  from it and checked (`out/draft_ch01_frames.jpg`).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | State |
|---|---|---|---|---|---|---|
| 1 The two-cent store | `chapters/ch01.py` | 1-17 | 0.40 | 71.65 | 71 s | BUILT |
| 2 A fee to get in | `chapters/ch02.py` | 18-27 | 72.95 | 114.91 | 42 s | to build |
| 3 Prices on purpose | `chapters/ch03.py` | 28-38 | 116.21 | 167.90 | 52 s | to build |
| 4 The membership machine | `chapters/ch04.py` | 39-53 | 169.20 | 238.07 | 69 s | to build |
| 5 The flywheel (64-69: the risks) | `chapters/ch05.py` | 54-69 | 239.37 | 306.81 | 67 s | to build |
| 6 Is the card worth it? | `chapters/ch06.py` | 70-83 | 308.11 | 374.85 | 67 s | to build |
| Finale | `chapters/finale.py` | 84-85 | 375.55 | 387.85 | 12.3 s | to build (a plain pull-back stands in) |

Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`. The spoken text of each line: `script.json` (its `hero` and
`typed` fields are the plan for each line; LAYOUT.md groups them into stations).

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists
the chapter is a placeholder (the camera rolls along the aisle over a TO BUILD line), so the film always builds.
Copy the shape of `chapters/ch01.py`.

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) - 0.3, E(last) + 0.4]`. Items may appear
   up to 0.8 s before `L(first)` (so the floor is not empty when the cart lands). **Do not add keys in the pause
   between chapters: `scene.py` adds the U-turn there** (two keys at zoom 0.56 over the next aisle's sign, at 50 %
   and 76 % of the pause: a short hold on the title card). Put a chapter's LAST key at `E(last) + 0.1` (not later:
   the cart needs the time to swing round) and its FIRST key at `L(first) + 0.45 .. 0.55`. Chapter 6 stops at
   `E(83) + 0.4`; lines 84-85 belong to `finale.py`.
2. **Own aisle only, first key on station k = 0, last key on station k = 5** (`ctx.st(n, 0)` ... `ctx.st(n, 5)`;
   k counts in visiting order, so odd aisles run down the board and even aisles run up). Stay inside `ctx.rect(n)`
   (x within 1900 of the aisle's centre line): the racks start 2450 from it.
3. **Facts from `ctx.F` only**, with the date label of each figure on screen (`F.FY` = FISCAL 2026, `F.SRC_R`,
   `F.SRC_K`, `F.FEE_DATE` ...; see `fact_notes`). No number that is not in `facts.py`. Markup caps always carry
   "reported" (`F.REPORTED`). Examples (the 5 % saving, the spending sums) carry `EXAMPLE` on screen. The supermarket
   has NO item count. A fact lands at once: `Num(..., dur=0.01)` (a rolling number passes through other figures).
4. **Show a phrase one way**: do not type on screen, word for word, what the narrator says (3+ words). Check each
   label against the SPOKEN line, not only against `typed` in the script.
5. **One accent.** Red = membership, fees and the pen. White = products and plain values. Grey = the rest. No gold,
   green or blue. Dark type only on white paper or a light bar.
6. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text or other chapters. New reusable items go
   in `items.py` (add a line to its docstring).
7. Drawn objects that could pass for real ones say what they are: `ILLUSTRATION OF A CARD`, `ILLUSTRATION OF A
   RECEIPT`, `EXAMPLE`. No Costco logo is drawn anywhere (the real one appears only in photo P01).

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing`; search the SPOKEN text: "eighty-four", not "84") |
| `ctx.add(item)` | `film.add` |
| `ctx.st(ch, k)` | centre `(x, y)` of station k (0..5, visiting order); `ctx.ax(ch)` aisle x; `ctx.down(ch)`; `ctx.rect(ch)`; `ctx.sign_xy(ch)` |
| `ctx.frame(t, x, y, w=3600, h=1600, zoom=None, rot=0, strength=0.4, radius=None, light=None)` | camera + light key that frames a block inside the safe box (block between 6 % and 72 % of the height); returns the zoom. `ctx.fit(w, h)` = that zoom |
| `ctx.cam(t, x, y, zoom, rot=0, radius=None, strength=0.5, light=None, at=None, ax=None)` | `kit.Cam`: puts a hero POINT 50 % across, 40 % down (push-ins). `light=(x, y)` moves only the spotlight |
| `ctx.head(text, x, y, t, size=120)`, `ctx.note(text, x, y, t, size=84)` | station header (grey, tracked) and source / assumption line (84 is the floor) |
| `ctx.S` | kit look colours: `S.ink` (white), `S.mute` (grey), `S.panel`, `S.rail`, `S.accent` = `S.bad` = red |
| `ctx.RED`, `ctx.WHITE`, `ctx.SW`, `ctx.SH`, `ctx.AX`, `ctx.PY`, `ctx.NST`, `ctx.END`, `ctx.SAFE` | constants |
| `ctx.F` | `facts.py` |
| `ctx.LINES`, `ctx.TITLES`, `ctx.t0(ch)`, `ctx.t1(ch)` | line ranges, sign titles, a chapter's first line start / last line end |
| `ctx.t_final`, `ctx.board`, `ctx.wall`, `ctx.plan`, `ctx.signs[n]` (`.num`, `.tag`, `.title`, `.x`, `.y`), `ctx.door_in`, `ctx.door_out`, `ctx.band` | for the finale: start of the pull-back, the whole board rect, the wall rect, the `FloorPlan` item (`.lift_t`), the aisle signs, the ENTRANCE / EXIT words, the caption mask |

### items.py (this film's own items; read their docstrings)

`MemberCard` (the recurring card; `dark=True` for Executive; `.h`, `.at(fx, fy)`), `Receipt` (prints row by row;
`row_y(i)`, `value_x`), `Boxes` (cartons on a pallet, the last cut to its fraction; `t_lift=` takes the stack away
and leaves ghosts; `top_y`, `box_xy(i)`), `PriceTag` (white sign: band, huge price, small line), `Cart`, `FloorPlan`
(the board itself), and, copied from L018: `Rule`, `Arrow`, `Block`, `Panel`, `Slip`, `Trail`, `Ping`.
`PAPER`, `PAPER_INK`, `PAPER_MUTE` = colours for anything drawn on white paper.
More in `films/L018_airlines/items.py` to copy when needed (`StackBar`, `Units`, `CentGrid`, `Balance`, `Sketch`).

### Coordinates and the safe box

World px, x right, y down; a frame at zoom z shows 3840/z x 2160/z. Captions are burned over the bottom 26 %, and
`scene.py` masks the bottom 20 % with plain board (`CaptionBand(top=0.80)`), so **anything below 74 % of the frame
is lost**: `probe_ch.py` draws a magenta line at 74 %; all type must sit above it. A station (3600 x 1600) framed by
`ctx.frame` sits at zoom 0.90: the frame then runs from `y - 937` to `y + 1466`, the 74 % line is at `y + 841`, so
keep type between `y - 800` and `y + 780`. Text baselines: `Txt` / `Num` `y` is the baseline.
Naming in a chapter: `ax, ay = ctx.st(n, 0)` ... one letter per station in visiting order.

### Timing pattern that works (chapter 1)

- Arrive: `frame(L(i) + 0.45 .. 0.55, ...)`. Hold = a second key just before leaving with zoom x 1.03-1.06 and a
  small drift (`frame(E(i) - 0.3, x + 40, y, zoom=ctx.fit(SW, SH) * 1.04)`); the spline never stops.
- Leave about 0.3 s before the line ends; the next station's first key 0.45-0.55 s into the next line. Put the next
  station's first item (a header, a dashed outline, a `Num(spin_from=...)` showing "??%") on the floor shortly
  BEFORE its line starts, or the cart lands on bare concrete.
- The stations of an aisle are only 1100 px apart: whatever hangs below a station's box (y + 800 and more) shows at
  the top of the next frame. Give such items a `t_out` at the moment the camera leaves (chapter 1 A: `t_go`) and
  bring the next station's header in late (`L(i) - 0.1`).
- Hits: `t = W(i, "word")`; bars and rings start 0.1-0.25 s before the word, numbers land on it, pen marks 0.25-0.3 s
  after. A visible change every 6-8 s at most (new item, push-in, or the light moving with `light=`).
- A fact the narrator says late in a line: put its `Num` on the floor early with `spin_from=` (question marks
  breathing in red) and land it on the word with `dur=0.01`.
- Push-ins (zoom 1.25-1.4): compute the frame (`3840 / z` wide) and place it so a neighbour is fully out or fully in
  (chapter 1 D and F set the frame's LEFT edge just right of the receipt / the cart). Fade labels the tighter frame
  would cut (`t_out=L(i) - 0.2`).
- Re-dressing a station in place (chapter 1 F): give the first set `t_out=t_swap` (they fade over 0.6 s) and start
  the second set at `t_swap + 0.3`.

### Sizes that read in 16:9 (world px, station zoom 0.90)

Hook question about 330; hero number 380-520; second-rank numbers 250-300; labels beside numbers 120-170; headers
110-120; source notes 84-100 (never smaller); `Tag` 105-125; pen width 12-22; `Donut` r 430; `MemberCard` w
1500-1650 as a hero, 1000 as one of three; `Receipt` w 1560, size 112; `PriceTag` 540 x 400 (price only) or 640 x 540
(with band and small line); `Boxes` box 300 x 220 (one = $1B) or 190 x 150 (a row of 30); photos (`Print(pin=False,
border=0.02)`) about 1080 wide in a row of three.

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L019_costco/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg  (seconds)
python3 films/L019_costco/probe_ch.py 2 --extra 95.5,101.3   # add pushed-in or in-between moments
python3 films/L019_costco/probe_ch.py 0 --times 71.9,72.6 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L019_costco/probe_ch.py 7                      # the finale (lines 84-85 + last frame) -> out/contact_ch07.jpg
tools/film_build.sh films/L019_costco strip 71.4:73.8:8      # a move as 8 frames -> out/probe/strip_*.jpg
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L019_costco --t0 72 --t1 169 \
    --size 1280x720 --out out/draft_ch02_03.mp4 --audio audio/narration.m4a      # 720p draft (about 3 min per 75 s; run in the background)
```
LOOK at the sheet with the Read tool, fix, repeat. Then strip every station-to-station move and the U-turn in from
the chapter before. Do not edit scene files while a render runs (the workers import them).

## Known quirks

- `kit.hook(fmt="long")` is used without its `cam=`; chapter 1 frames it with `ctx.frame`. Its payoff here is
  `Num(value=2, prefix="ABOUT ", suffix="¢")`.
- `scene.py` sets `kit._cur["accent"]` to red at run time (kit.py itself is untouched): every kit item made in a
  chapter gets the red accent. `Tag(rgb=RED)` gets white ink by itself; `Tag(rgb=WHITE)` gets dark ink.
- kit `Txt` takes no `sfx=` argument (it raises: unknown style argument); `Tag`, `Num`, `Print` do. Dark type on a
  light bar: `Txt(..., rgb=PAPER_INK, shadow=False)`.
- `Num(prefix="≈ ")` works (the glyph falls back to a thinner face, fine at 200+).
- `Receipt`: the first header line is condensed caps (1.25 x size), further header lines and `note` rows are small
  mono; row labels are mono and shrink to leave room for the amount. The paper grows as rows print, so nothing
  may sit under it within `bottom_y`. Row times are WORD times (`W(i, "word")`).
- `Boxes` fills bottom row first, left to right; `value=5.8` draws five cartons and 80 % of a sixth with a thin
  dashed ghost for the rest. `pallet=False` + a `Rule` under it makes a floor row (chapter 1 A).
- `PriceTag` small line: 15 % of the tag height; under about 500 high it is unreadable, leave `small=""`.
- `FloorPlan` is drawn live (no cache); in shots wider than zoom 0.2 it fills the pallets so the racks read as
  blocks. `ctx.plan.lift_t = t` brightens it from t (for the finale). Chevrons on the floor show only in moves.
- The U-turn keys sit at `t1(n) + 0.50` and `0.76 * pause`; with the 1.3 s pause the title card (numeral, AISLE n,
  two title lines) is sharp and above the caption line for about 0.6 s (strip 71.5:73.9 in `out/strips_ch01.jpg`).
- P01 shows Costco's real logo (a photo of a storefront): fine editorially; never redraw the logo in code.
- The probe tile's black label box (top-left, 190 x 24 px) hides a header that starts under it: that is the label,
  not a cut. A real cut shows at the tile's edge.
- Line 3 says "over $9 billion in profit": that is NET profit ($9.2B, labelled so on screen); every other profit
  figure in the film is OPERATING profit. Keep the labels exact.
- Film length is 6:28, inside the stage brief (6-7 min) but under `docs/FILM_BRIEF.md`'s 8-10 min for long films
  (same as L018, 6:52).

## Remaining checklist

- [ ] `chapters/ch02.py` (lines 18-27): the aisle as a timeline; P06 tagged ARCHIVE PHOTO; 939 dots; probe + strips + sheet
- [ ] `chapters/ch03.py` (lines 28-38): markup tags with REPORTED; the 10-K phrase on a `Slip` (R1); `2¢` paid off
- [ ] `chapters/ch04.py` (lines 39-53): cards, renewals grid, re-priced tags; probe + strips + sheet + 720p draft
- [ ] `chapters/ch05.py` (lines 54-69): the flywheel item, shelves (no supermarket number), risks
- [ ] `chapters/ch06.py` (lines 70-83): EXAMPLE on every sum; right third calm from line 82 (end screen)
- [ ] `chapters/finale.py` (lines 84-85): the floor plan, the red cart path, the end label; `film.fade_out = 0.7`
- [ ] Sound: decide the film's ONE `boom` (suggested: the `2¢` of line 38 or the 51 % of line 14; none placed yet);
      a quiet `riser` into chapters 2-6; check cue density (`render.py --cues`)
- [ ] Continuity pass over every chapter boundary (U-turns) and the whole-board pull-back
- [ ] `tools/film_build.sh films/L019_costco final` (about 50 min on this 4-CPU machine; background), then look at
      30+ frames (`out/contact_sheet_final.jpg`)
- [ ] `credits.md` (written by `final`), `python3 tools/film_spec.py films/L019_costco` (pipeline spec, thumbnail,
      chapters file); set `pipeline/remake_queue.json` status (parent session)
- [ ] NOT for the stages: upload, schedule, commit, push
