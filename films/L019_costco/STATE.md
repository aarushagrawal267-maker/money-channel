# L019_costco: build state (read this first, then LAYOUT.md)

Long cinematic film, 1920x1080, **6:27.9 (387.85 s)**, 85 lines, 9 takes. "How Costco Makes Money (It's Not the
Groceries)". Remake of `L001_costco` (owner order: no new research; use only the old spec's facts).
Built in stages by several agents. **STATE: stages 1-3 done (16 Dec 2026): script, voice, board plan, scaffold and
chapters 1-5 (0:00-5:07).** Chapter 6, the finale, sound, the final render and the pipeline spec remain (checklist
at the end; "Stage 2" and "Stage 3" below say what chapters 2-5 put on the board and what the next writer can reuse).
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
  pictograms), R1 (the 10-K phrase, drawn in chapter 3 D), C4 (the pictograms and price signs of chapters 2-3) and C5
  (everything drawn in chapters 4-5: mini cards, fee signs, racks, the wheel, the rival cards, the hypothetical `$??` sign).

  | id | shows | used so far |
  |---|---|---|
  | P01 | Costco Wholesale sign on a warehouse wall | ch1 hook; thumbnail |
  | P02 | an aisle inside a Costco warehouse (racking, pallets) | ch1 "coming up" (not used again) |
  | P03 | food court: the menu board that reads "hot dog or Polish sausage and 20 oz. soda 1.50" (undated; has people in it) | ch3 A (line 28) |
  | P04 | a Costco hot dog and a soda cup | ch1 "coming up"; ch2 D (1985) |
  | P05 | Kirkland Signature water bottles | ch3 B (small, beside the 15 % bar); ch5 D (line 63), 1400 wide |
  | P06 | archive photo (undated, B&W) of a Costco warehouse from outside. NOT the first one: tag it ARCHIVE PHOTO | ch2 C (1983), tagged ARCHIVE PHOTO + UNDATED · NOT THE FIRST WAREHOUSE |
  | P07 | cases on pallets under racking inside a Costco | ch5 C (lines 61-62), tagged INSIDE A COSTCO WAREHOUSE · UNDATED PHOTO |
  | P08 | rows of Costco shopping carts | free (ch6) |
  | P09 | crop of P03: just the menu board with the 1.50 | ch3 A (the enlarged detail beside P03; only 491 px wide, so it is shown 1320 world px wide, no closer) |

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

## Done (stage 2): chapters 2 and 3

Probed (a still per line + in-between moments), every station move and both U-turns stripped, fixed over four
rounds each: `out/contact_ch02.jpg`, `out/contact_ch03.jpg`, `out/strips_ch02.jpg`, `out/strips_ch03.jpg`. 720p draft
with voice of both chapters: `out/draft_ch02_03.mp4` (72-169 s); frames pulled from it: `out/draft_ch02_03_frames.jpg`.

**Chapter 2 A FEE TO GET IN** (aisle 2, up). The aisle is a timeline: a red line painted up the floor at
`x = ax(2) - 1850` (one `Rule` per leg, drawn as the cart leaves a station), a red dot and a year in type of 600 at
each dated station (`year()` / `leg()` helpers at the top of `ch02.py`).
- A k0, 18-19: `1976`; `Slip` PRICE CLUB / FOUNDER: SOL PRICE / SAN DIEGO; a warehouse in white line (`Sketch` +
  `warehouse()`), red tag MEMBERS ONLY, a red gate bar and a small `MemberCard` at its entrance.
- B k1, 20-21: SOL PRICE'S IDEA · 1976: sign 1 `A FEE` (AT THE DOOR) + sign 2 (ON THE SHELF) whose price is one bar,
  nearly all COST and `+ A LITTLE` (ILLUSTRATION, NOT TO SCALE); then a small `Loop`: PAY TO JOIN, SHOP OFTEN, RENEW.
- C k2, 22: `1983`, SEATTLE, COSTCO'S FIRST WAREHOUSE as labels of the YEAR; two red bullets (A FEE AT THE DOOR, PRICES
  NEAR COST = "copying the model"); `Print` P06 tagged ARCHIVE PHOTO with the note UNDATED · NOT THE FIRST WAREHOUSE.
- D k3, 23: `1985`; `Print` P04 and a `PriceTag` $1.50 HOT DOG + SODA (PRICE SIGN: ILLUSTRATION).
- E k4, 24-25: `1993`; two paper name cards and a red `Stamp` MERGED; then `939` WAREHOUSES and 939 dots
  (`engine.DotField`, 18 rows) in three blocks with their counts (647 / 115 / 177), END OF FISCAL 2026 · FORM 10-K.
- F k5, 26-27: the 1985 sign and the TODAY sign joined by a flat white arrow, SAME PRICE; a dashed rising price with
  "?" is struck in red pen, the price ringed. The timeline ends in an arrowhead here.

**Chapter 3 PRICES ON PURPOSE** (aisle 3, down).
- A k0, 28-30: `Print` P03 with its menu board enlarged beside it (P09, a dashed lens), red pen ring on the 1.50 and
  white `Ping` rings: FREE ADVERTISING. Line 28 is framed closer (zoom x 1.2-1.27); the pull-back for line 29 brings
  in a door in white line (`door()`) carrying a $1.50 sign: FAIR PRICES. Line 30: tag A MISTAKE? struck, THE MARKETING.
- B k1, 31-32: two bars on one scale, COST (grey) + the markup (white) up to a dashed red cap line: `14%` MOST BRANDS
  (a pallet of cartons), `15%` KIRKLAND SIGNATURE · COSTCO'S OWN BRAND (P05). A REPORTED tag and `F.REPORTED` are on
  screen from the first "reportedly"; the numbers are "??%" until spoken.
- C k2, 33-34: $1 of sales as a shelf of 100 cartons (`Cartons`, 20 x 5): 89 turn grey (`89¢` PAID FOR THE PRODUCTS),
  the last 11 light up white (`11¢` GROSS MARGIN), ringed in red pen.
- D k3, 35-36: recreation R1: `QuoteSlip` with only `F.Q_MARGINS` in serif on three lines, highlighted line by line
  with the voice (push-in to zoom x 1.16), source line, VERBATIM WORDS · TYPESET FOR THIS FILM; red `Stamp` ON PURPOSE.
- E k4, 37: the 11 cartons large in a row: nine go dark in ONE sweep over "staff, buildings and shipping" under one
  bracket RUNNING COSTS (the split between the three is not a fact: never label them 3 + 3 + 3); two stay: `≈ 2¢`.
- F k5, 38: `2¢` at size 950, white, white pen ring (the hook's number); a red arrow to a door tagged THE DOOR with a
  small `MemberCard` on it. Chapter 4 opens on the card.

Changed from LAYOUT.md, and why: ch2 k5 has no 1985-to-today chart axis (two signs and one flat arrow read faster in
6 s) and the hero is the struck-out rising price; ch2 k1's loop has three stops; ch3 k1 uses bars to scale instead of
`PriceTag`s (the 14 / 15 difference is then visible); ch3 k3's stamp sits at the slip's lower right, off the quoted
words. `FREE ADVERTISING · $0` of the script's `typed` became FREE ADVERTISING only ("$0" could read as Costco's
advertising budget, which is not in the old spec). No fact was added.

For the next writer:
- New in `items.py` (docstring updated): `Cartons` (a counted shelf whose ranges are repainted on cue; chapter 4's
  100-card renewal grid can copy its `steps` logic), `Loop` (small; chapter 5 needs its own big wheel), `QuoteSlip`,
  `Sketch` + `warehouse()` / `door()` (chapter 4's "pay at the door" and the finale's entrance can reuse `door()`).
- A `PenMark` over a `Tag` needs `z=80` (tags are z 72, pen marks z 50). A `MemberCard` or `PriceTag` laid over a
  `Sketch` needs `z=40` (sketch lines are z 30).
- `engine.DotField` dots glow: at pitch 36 and r 10 a block reads as dots; closer than that it turns into a grey slab.
- `engine.Stamp` is about `0.56 * size` wide per letter + `0.84 * size`; keep it off quoted words.
- In an UP aisle (2, 4, 6) the station just left lies under the caption band, so nothing needs a `t_out` when the cart
  moves on; in a DOWN aisle (3, 5) the old station is above the frame top and is not seen either, as long as nothing
  hangs more than 900 px below a station's centre.
- The probe tile's label box hides the top 24 px of a tile: a header at `y - 690` or a photo edge at `y - 650` in a
  pushed-in frame looks cut there but is not (measure it: frame top = `y_key - 0.39 * 2160 / zoom`).
- Every drawn price sign, door, card and pictogram of chapters 2-3 carries a small ILLUSTRATION / PICTOGRAM note and is
  in `photos.json` recreation C4. Keep doing that (chapter 1's `PriceTag`s do not carry one: a point for the review).
- Sound cues so far: chapter 1 52, chapter 2 31, chapter 3 40 (about 0.7 per second each; `render.py --cues`). No
  `boom` and no `riser` is placed; chapter 3 F's `2¢` lands with `hit=0.4` at L(38) - 0.15 and is the natural place
  for the film's one boom.

## Done (stage 3): chapters 4 and 5

Probed (a still per line + in-between moments), every station move, both re-dressed stations and the U-turns in and
out stripped, fixed over three rounds each: `out/contact_ch04.jpg`, `out/contact_ch05.jpg`, `out/strips_ch04.jpg`,
`out/strips_ch05.jpg`. 720p draft with voice of both chapters: `out/draft_ch04_05.mp4` (168-308.4 s; 3.6 min to render);
16 frames pulled from it: `out/draft_ch04_05_frames.jpg`. After the draft only two labels were nudged (ch4 B's header
50 px lower, ch5 E's ILLUSTRATION note 80 px left); the contact sheets are from the final code. Cues: chapter 4 52, chapter 5 45 (0.75 / 0.67 per second).

**Chapter 4 THE MEMBERSHIP MACHINE** (aisle 4, up). People are counted in MINI CARDS (`items.Cards`); red = the fee.
- A k0, 39-40: `84.1M` PAID MEMBERS · END OF FISCAL 2026; three rows of mini cards on one scale (one card = 4 million):
  2026 on top (it fills as the number lands), then 2025 and 2024 under it; a dashed line at 2024's end, the cards past it
  red, ringed: `+7.9M` SINCE THE END OF FISCAL 2024.
- B k1, 41-43: two big `MemberCard`s GOLD STAR (white) and EXECUTIVE (`dark=True`) with `PriceTag`s `$65` / `$130`
  (PER YEAR · US; head: US MEMBERSHIP FEES · SINCE SEPT 1, 2024). Line 41 is framed closer (zoom x 1.08-1.12, left);
  the pull-back brings in WHAT A FEE HAS TO PAY FOR: an empty pallet (dashed cartons) NO PRODUCT, an empty shelf NO
  SHELF. Line 43 re-dresses that column: red tag PAID FIRST, an arrow, a `Cart`: THE CART: STILL EMPTY.
- C k2, 44-45: 100 cards (10 x 10): 92.3 sweep red, the other 7.7 go back to dashed outlines; `92.3%` US & CANADA,
  RENEWAL RATE (red pen underline); a small 10 x 10 grid: WORLDWIDE `89.8%`.
- D k3, 46-47: the member row of A again (21.03 cards): 10.6 go dark (`exec` state), bracket, `42.3M` + red tag
  EXECUTIVE + MEMBERS, an Executive card; then a funnel (`items.Quad`) from that half down to a sales bar:
  SALES TO EXECUTIVE MEMBERS | THE REST, `75.2%` OF COSTCO'S SALES · FISCAL 2026 · FORM 10-K.
- E k4, 48-50: top left the renewal recalled as ten cards (RENEWAL RATE 92.3% · US & CANADA); a big red arrow up, THE
  FEE; two grey old signs `$60` / `$120` struck in red pen, the new signs `$65` / `$130` dropped over them (pen arrows),
  white tag FEE INCREASE · SEPT 1, 2024; red `Stamp`s PAID on "paid it".
- F k5, 51-53: fee income as `Boxes` (one box = $1 billion, as in chapter 1 F): FISCAL 2025 `$5.3B` grey, FISCAL 2026
  `$5.9B` red, `+11%` IN ONE YEAR; a red arrow to the half ring `≈ 51%` OF OPERATING PROFIT · FISCAL 2026 over a
  12-month rail (DAY 1: FEE PAID ... 12 MONTHS). Line 53 re-dresses the whole station (`t_sw = E(52)`): the card
  -- NEEDS --> a LOW PRICES sign -- NEEDS --> a small unlit `Wheel` that starts to turn on "flywheel".

**Chapter 5 THE FLYWHEEL** (aisle 5, down).
- A k0, 54-57: the flywheel (`items.Wheel`, r 480): the rim, six spokes and a white mark really turn (5 -> 24 -> 48 -> 80
  -> 115 deg/s as the stages light, 400 deg/s on "the loop starts again"); LOW PRICES (top), MORE MEMBERS (right), HUGE
  VOLUME (bottom), LOWER COSTS (left) light on their words, red rim segments with arrowheads join them; line 57: the
  last segment closes, white tag EVEN LOWER, red underline, a slight pull-back while it spins.
- B k1, 58-60: `Shelf` Costco (9 big cartons) with `< 4,000` ITEMS IN ONE WAREHOUSE (ACTIVE ITEMS (SKUs) · FORM 10-K);
  `Shelf` TYPICAL SUPERMARKET (144 tiny cartons, PICTOGRAM · NOT A COUNT, no number). Line 60: the supermarket rack
  leaves; one Costco carton is ringed, an arrow, a pallet of 20 (`Boxes`): BIGGER ORDERS, white tag BARGAINING POWER.
- C k2, 61-62: `Print` P07 (framed closer, zoom x 1.07-1.12) with three white tags CONCRETE FLOORS / ON PALLETS / NO
  DISPLAYS; pull-back: CHEAPER TO RUN, an arrow to a SHELF PRICE sign whose red line steps down (no number;
  ILLUSTRATION), an arrow down to a small lit wheel that takes a push on "flywheel".
- D k3, 63: `Print` P05, tag KIRKLAND SIGNATURE, COSTCO'S OWN BRAND (red underline on "controls"); the small wheel
  with one more red turn drawn round it (`items.Arc` + arrowhead): ONE MORE TURN; QUALITY (white arrow up), PRICE (red
  arrow down).
- E k4, 64-65 (the risks: white line, grey, darker light, a dashed cordon on the floor, white tag WHAT COULD GO WRONG):
  100 cards drop out one by one in random order (IF RENEWALS STOP); the half ring `≈ 51%` turns from solid red to a
  breathing dashed red, white tag AT STAKE. Re-dressed for line 65 (`t_sw = E(64) - 0.05`): a `Cart`, two grey-banded
  cards RIVAL CLUB and ONLINE · BULK DELIVERY slide in from the sides (`items.Shift`), two arrows, SAME SHOPPERS.
- F k5, 66-69: a gauge (grey rail with ticks), the `$65` sign (GOLD STAR · US, SINCE SEPT 1, 2024) at its level, a
  white arrow pushing up to a dashed line THE LIMIT?; line 67: a grey sign `$??` (A BIGGER RISE) rises past the line,
  red tag TOO FAR?. Line 68, right half: a rail of years 2017-2025 with two dots JUNE 2017 and SEPT 2024, `+$5` GOLD
  STAR, a bracket NO INCREASE IN BETWEEN. Line 69 re-dresses the station (`t_end = L(69) - 0.25`): the card alone
  (w 1480) and a huge `?` ringed in red pen. Chapter 6 opens on the card.

Changed from LAYOUT.md, and why: ch4 A puts the newest year on top (the row under the number fills first; with 2026 at
the bottom line 39 left the middle of the frame empty); ch4 B shows PAID FIRST as a tag + arrow + cart instead of a
flow (the cards stay where they are); ch4 C's second measure is a small grid, not a bar; ch4 D uses the member row of A
and a funnel instead of "half the cards of a grid"; ch4 F's ring sits on a 12-month rail, and line 53 got its own
re-dressed set (card, LOW PRICES, wheel) as the hand-off; ch5 B drops the supermarket rack when the pallet grows (room);
ch5 C uses one photo (P07; P02 was the chapter 1 teaser) and a falling line instead of a price that drops (no price
is in the old spec); ch5 E re-dresses in place instead of fitting both risks side by side (bigger objects); ch5 F's
ruler is a vertical gauge and the two increases are a horizontal rail in the right half. The script's `typed`
"KNOWN A YEAR AHEAD" became DAY 1: FEE PAID / 12 MONTHS (the narrator says "a year in advance"); "ITEMS PER
WAREHOUSE" became ITEMS IN ONE WAREHOUSE (rule 4). No fact was added: every figure is from `facts.py`; the only
derived label is NO INCREASE IN BETWEEN (the old spec: "Previous increase: June 2017").

For the next writer (chapter 6, finale, review):
- New in `items.py` (docstring updated): `Cards` (mini cards; float ranges, states member / paid / exec / plain / out,
  `order=` for a shuffled sweep, `edge_x(v)`), `Quad`, `Wheel` (`spin=[(t, deg_per_s), ...]`, `labels=False` = the
  small wheel mark; a stage with `t` in the far future stays unlit), `Shelf` (`box(level, i)`), `Arc` (dashed /
  breathing ring segment), `Shift` (slides any item: `add(Shift(item, a=(dx, dy), b=(0, 0), t0=.., dur=..))`; give the
  child its `t_out` BEFORE wrapping it). Chapter 6 can reuse `Cards(6 x 6)` for the 36 rolls (state "plain") and the
  gauge / rail idiom of ch5 F for the spending ruler; the finale can put a small `Wheel` or a `Cards` row nowhere: at
  zoom 0.062 only type of 1100+ px reads.
- The mini wheels of ch4 F, ch5 C and ch5 D keep turning for ever (cheap); they are specks in the final pull-back.
- `kit.Donut` cannot change style mid-way: for the ring that goes dashed use three `Arc`s (ch5 E).
- A dark (Executive) card reads on the black floor because of its red band and pale edge; do not use it smaller than
  about 600 wide without them. `Cards` state "exec" has a pale edge for the same reason.
- `PriceTag(band=G3, big_rgb=(96, 92, 88))` = an old / hypothetical sign (grey band, grey price).
- A station that pushes in left or right of the aisle centre: keep the frame's edge inside x = aisle +/- 2450 (racks).
  ch5 F's gauge frame (centre X - 560, zoom x 1.12) is at that limit.
- Re-dressing in place in a DOWN or UP aisle works as in chapter 1 F: old set `t_out = t_sw`, new set from
  `t_sw + 0.3`; when the next line's first word is its first hit (ch5 E "Rival"), let the old set go 0.4 s before the
  line ends and slide the new item in from outside the frame.
- Review points left open: the head tag WHAT COULD GO WRONG sits 80-150 px under the frame top in pushed-in frames
  (fine at 1080p, hidden by the probe tile's label); ch4 B line 41 leaves the right third of the frame empty for 7 s
  (the cards and signs fill the left two thirds; the pull-back for line 42 fills it).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | State |
|---|---|---|---|---|---|---|
| 1 The two-cent store | `chapters/ch01.py` | 1-17 | 0.40 | 71.65 | 71 s | BUILT |
| 2 A fee to get in | `chapters/ch02.py` | 18-27 | 72.95 | 114.91 | 42 s | BUILT |
| 3 Prices on purpose | `chapters/ch03.py` | 28-38 | 116.21 | 167.90 | 52 s | BUILT |
| 4 The membership machine | `chapters/ch04.py` | 39-53 | 169.20 | 238.07 | 69 s | BUILT |
| 5 The flywheel (64-69: the risks) | `chapters/ch05.py` | 54-69 | 239.37 | 306.81 | 67 s | BUILT |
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
(the board itself), stage 2's `Cartons`, `Loop`, `QuoteSlip`, `Sketch` (+ `warehouse()`, `door()`), stage 3's `Cards`,
`Quad`, `Wheel`, `Shelf`, `Arc`, `Shift`, and, copied from L018: `Rule`, `Arrow`, `Block`, `Panel`, `Slip`, `Trail`, `Ping`.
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

- [x] `chapters/ch02.py` (lines 18-27): the aisle as a timeline; P06 tagged ARCHIVE PHOTO; 939 dots; probe + strips + sheet
- [x] `chapters/ch03.py` (lines 28-38): markup bars with REPORTED; the 10-K phrase on a `QuoteSlip` (R1); `2¢` paid off;
      720p draft of chapters 2-3
- [x] `chapters/ch04.py` (lines 39-53): mini cards, renewals grid, funnel, re-priced signs; probe + strips + sheet + 720p draft
- [x] `chapters/ch05.py` (lines 54-69): the turning `Wheel`, racks (no supermarket number), the risks (cooler); 720p draft of chapters 4-5
- [ ] `chapters/ch06.py` (lines 70-83): EXAMPLE on every sum; right third calm from line 82 (end screen); it opens on the card
      (ch5 F ends on the card and a `?`); P08 (carts) is still unused
- [ ] `chapters/finale.py` (lines 84-85): the floor plan, the red cart path, the end label; `film.fade_out = 0.7`
- [ ] Sound: decide the film's ONE `boom` (suggested: the `2¢` of line 38 or the 51 % of line 14; none placed yet);
      a quiet `riser` into chapters 2-6 (and under the wheel's spin-up, 251.5 s); check cue density (`render.py --cues`:
      225 cues with chapters 1-5 built)
- [ ] Continuity pass over every chapter boundary (U-turns) and the whole-board pull-back
- [ ] `tools/film_build.sh films/L019_costco final` (about 50 min on this 4-CPU machine; background), then look at
      30+ frames (`out/contact_sheet_final.jpg`)
- [ ] `credits.md` (written by `final`), `python3 tools/film_spec.py films/L019_costco` (pipeline spec, thumbnail,
      chapters file); set `pipeline/remake_queue.json` status (parent session)
- [ ] NOT for the stages: upload, schedule, commit, push
