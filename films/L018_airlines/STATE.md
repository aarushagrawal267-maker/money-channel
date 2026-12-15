# L018_airlines: build state (read this first, then LAYOUT.md)

Long cinematic film, 1920x1080, **6:52.4 (412.365 s)**, 80 lines, 7 takes. "How Airlines Really Make Money: $4.50
a Passenger". Remake of `L005_airlines` (owner order: no new research; use only the old spec's facts).
Built in stages by several agents. Stage 1 (15 Dec 2026) is done. Nothing is uploaded, committed or pushed.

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

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | State |
|---|---|---|---|---|---|---|
| 1 The $4.50 problem | `chapters/ch01.py` | 1-16 | 0.40 | 87.00 | 87 s | BUILT |
| 2 Why it's so hard | `chapters/ch02.py` | 17-29 | 88.10 | 153.84 | 66 s | to build |
| 3 The miles machine | `chapters/ch03.py` | 30-45 | 154.94 | 235.53 | 81 s | to build |
| 4 Bags, seats & freight | `chapters/ch04.py` | 46-56 | 236.63 | 291.02 | 54 s | to build |
| 5 Buffett's warning | `chapters/ch05.py` | 57-66 | 292.12 | 339.68 | 48 s | to build |
| 6 What it means for you | `chapters/ch06.py` | 67-78 (+79-80 finale) | 340.78 | 400.54 (407.76) | 60 s + 11.8 s | to build |
| Finale | `chapters/finale.py` | 79-80 | 401.14 | 412.37 | 11.2 s | to build |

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
- The placeholder text "CHAPTER n · LINES ... · TO BUILD" disappears when the chapter module exists.
- Whisper heard line 27's "Add it up" as "start up"; judged a transcription slip, not re-voiced.
- Film length is 6:52, inside the stage brief (6-7 min) but under `docs/FILM_BRIEF.md`'s 8-10 min for long films.

## Remaining checklist

- [ ] `chapters/ch02.py` (lines 17-29), probe + strips + contact sheet
- [ ] `chapters/ch03.py` (lines 30-45): PaperDoc R1; the film's `boom` on $8.2B
- [ ] `chapters/ch04.py` (lines 46-56)
- [ ] `chapters/ch05.py` (lines 57-66): PaperDocs R2, R3; Timeline
- [ ] `chapters/ch06.py` (lines 67-78)
- [ ] `chapters/finale.py` (lines 79-80): thick round-trip route, gate takeaways on their words, end label,
      final composed frame (LAYOUT.md, last section); check the last frame and the fade
- [ ] Sound: one `riser` into each chapter start (ends on `L(first)`), `film.cue("impact", ...)` sparingly
- [ ] Whole-film pass: probe every line once more on one sheet per chapter; check each chapter-to-chapter whip
- [ ] `tools/film_build.sh films/L018_airlines final` in the background (long: allow 30-40 min), then look at
      8+ frames of `out/final_captions.mp4` incl. the first and last; captions must not cover any hero
- [ ] Transcript check of the final mix; `credits.md`; `tools/film_spec.py` (pipeline spec + thumbnail)
- [ ] Review against `docs/FILM_BRIEF.md` "Self-review"; report. Do not upload, commit or push.
