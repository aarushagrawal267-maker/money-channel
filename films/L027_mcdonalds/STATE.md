# L027_mcdonalds: build state (read this first, then LAYOUT.md)

Long cinematic film, 1920x1080, **8:01.2 (481.22 s)**, 116 lines, 1,364 spoken words, 6 takes. "How McDonald's Really Makes Money".
Airs Wed 6 Jan 2027, 23:30 IST (a Short on Ray Kroc buying out the McDonald brothers airs Sat 2 Jan: the founder story is
not retold here beyond one line on Harry Sonneborn's real-estate idea). Remake of the deleted long video `L016_mcdonalds`
(owner order: OLD RESEARCH ONLY; no new research). Built in 4 stages by separate agents.
**STATE: FINISHED (stage 4, 25 Dec 2026).** All six chapters and the finale are built, the sound is mixed (THE SITE MODEL's own
synthesised effects: wooden clacks, card slides, pencil scratches, a laser engraver's hiss, a model crane's winch, a till's dot-matrix
chatter, a line-marking roll, a ticket punch, a toy car's roll, soft pops, the van's tyre roll, guarded so no effect sits under a word;
a quiet mallet / pad / bass score in 4/4 at 84 a minute that resolves on the last word), the full 1080p film is rendered, captioned
and reviewed, and the pipeline files are written (`pipeline/specs/L027_mcdonalds.json`, `output/L027_mcdonalds.mp4`, `_thumb.png`,
`_chapters.txt`). Read "Done (stage 4)" for chapter 6, the finale, the sound, the render and how to rebuild them. Nothing is uploaded,
scheduled, committed or pushed (upload is the owner's pipeline's job; it airs Wed 6 Jan 2027, 23:30 IST). Earlier: stage 1 (facts,
script, voice (**FINAL, frozen**), metadata, photos, layout, the scaffold and chapter 1), stage 2 (chapters 2-3), stage 3 (chapters
4-5).
Still to do by the owner: commit the voice (`audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`,
`audio/words.json`, `audio/voice_check*.json`) and `fonts/` (Chatterbox is not deterministic across machines).

Models for structure: `films/L026_rent_vs_buy/` and `films/L025_credit_cards_business/` (the same 4-stage plan, the same
`ctx` pattern, turns and end-screen method). This film must NOT look like them: it is **THE SITE MODEL: an architect's
model of an imaginary town seen from straight above on a dark worktable under one daylight lamp (basswood base, grey-card
roads, cork and flocked-grass parcels, lichen trees, generic white restaurant models with drive-thru lanes and parking,
tiny cars, a highway along the top); the stations are white FOAM-BOARD LOTS set into the model, one ROW of six per
chapter (odd rows left -> right, even rows right -> left); the path is ONE ROAD under every row, its fibre-optic studs
lit TEAL behind the camera, a small white model van leading; black acrylic title plates, payoffs laser-engraved; ONE
accent, TEAL ACRYLIC (rent, the land, the key figure)**. The money has materials: **TEAL ACRYLIC = rent, BASSWOOD =
royalties / the franchisees' side, WHITE FOAM = the restaurants McDonald's runs, GREY CARD = other, PLAIN FOAM = sales
at all restaurants**. The unit: **ONE BLOCK = $1 BILLION** (massing blocks in cabinet view), plus ONE MODEL = 1% OF THE
RESTAURANTS, ONE FIGURE = 100,000 PEOPLE, and (planned, ch5) ONE PARKING SPACE = $10,000 OF SALES. See LAYOUT.md.

## Done (stage 4, 25 Dec 2026): chapter 6, the finale, continuity, sound, render, thumbnail, pipeline files

### What chapter 6 contains (`chapters/ch06.py`, row 6, travelled LEFT: 6A at x = 27,000 ... 6F at x = 0; read its docstring)
- The 24 lines are split A 91-95, B 96-98, C 99-102, D 103-105, E 106-109, F 110-114 (19.3 / 11.5 / 19.3 / 14.7 / 14.2 /
  21.8 s): the pandemic year's two figures share one lot (A), and the three lessons are split over E (lesson one) and F (lessons
  two and three, one half each, with half-lot close-ups).
- A (91-95), laid out at `L(91) − 0.6`, answering ch5's "?" at once: 2020 (teal) VS 2019; LOCKDOWNS · DINING ROOMS CLOSED on
  "Lockdowns"; PENCIL = 2019 · BLOCKS = 2020 · ONE BLOCK = $1 BILLION; five ROWS of blocks on one scale (`DropBar`): each row is
  the 2019 figure; on "fell" its 2020 loss lifts off (a teal outline as it goes) and leaves its pencil outline and a dashed teal
  tick where 2019 ended: SALES · RESTAURANTS IT RUNS (white2) −14% on "fourteen" ($9.4B TO $8.1B), RENT PAID BY FRANCHISEES (teal)
  −9% on "nine" ($7.5B TO $6.8B), MARGIN · RESTAURANTS IT RUNS (white2) −30% on "thirty" ($1.66B TO $1.16B), MARGIN · FRANCHISED
  RESTAURANTS (basswood) −10% on "ten" ($9.46B TO $8.52B), OCCUPANCY · FRANCHISED SITES (grey) BARELY MOVED on "barely" ($2.20B TO
  $2.21B, a ping). Notes: SOURCE: MCDONALD'S 10-K FOR 2020 · 2019 VS 2020 · ALL FRANCHISED REVENUES −8% / MARGIN_NOTE_NP.
- B (96-98): RENT BY YEAR · 2019–2025: a skyline of teal towers on one scale (2019 $7.5B and 2020 $6.8B standing as A left them;
  2021-2025 set down one by one from "climbed"; $10.4B on "ten" with a ping); the FLOOR: a dashed teal line at three blocks on
  "floor", 4A / 4F's teal site band back as a teal ground plate under 2026-2027 (lit on "floor"), 2026 and 2027's minimum rents
  set in pale teal (`teal_lt`) on "minimum" ($3.0B, $2.9B, MINIMUM DUE); right ≈ $3B A YEAR on "three" (MINIMUM RENT DUE · 2026
  $3.0B · 2027 $2.9B), FLOOR, $31.5B on "Thirty" (IN ALL · ALREADY SIGNED). Notes: the 10-K's minimum rents and the rents' sources.
- C (99-102): the 10-K's risk factor on a page (`FilingPage`, a RECREATION, R3: grey rows; the only typeset words are the filing's
  own: "…relies to a large degree on the financial success and cooperation of our franchisees."), highlighted line by line on
  "report"; a teal tag TENANTS = FRANCHISEES on "tenants"; right THE VALUE MENU · BOTH SIDES: four entries on a spine, each a dated
  chip + title + sub + source, lit on their words: MAY 2024 (basswood: the franchisees' side) FRANCHISEES WARN ON THE $5 MEAL DEAL /
  NOT SUSTAINABLE WITHOUT COMPANY INVESTMENT / NATIONAL OWNERS ASSOCIATION · CNBC · MAY 21, 2024 ("five" / "warned" / "without");
  SEP 8, 2025 VALUE MEALS BACK: 15%+ OFF / VS BUYING THE SAME ITEMS ONE BY ONE / FORTUNE · SEP 2, 2025 ("Extra" / "fifteen");
  SEP–DEC 2025 MCDONALD'S PAYS HALF THE DISCOUNT / IT CO-INVESTS WITH ITS FRANCHISEES ("half"); Q1 2026 SMALLER SUPPORT, THEN NONE
  / AS SET OUT ON THE SAME CALL ("Smaller"). Rule 5 kept "Extra Value Meals", "last without company", "a franchisee group",
  "covered half of" off the screen.
- D (103-105): ONE SALE, TWO SIDES: P07 (drive-thru menu boards at night, CC0); a column of ONE sale (`SaleColumn`, ILLUSTRATIVE,
  no figures): COSTS · FOOD, CREW, MORE (grey), MCDONALD'S CUT · % OF SALES (teal, lit on "sales"), OWNER'S MARGIN · WHAT'S LEFT
  (basswood, on "profit"); WITH A DISCOUNT (a teal tag) on "discount"; on "customers" the column grows (MORE CUSTOMERS · SALES UP,
  a dashed line keeps the old top) and McDonald's cut grows with it; on "squeezing" the owner's margin thins (a ping); right
  MCDONALD'S SIDE on "reason", THE CEO · Q3 2025 (a chip) on "chief", FEWER VISITS FROM / LOW-INCOME DINERS on "visits", a teal
  arrow down (INDUSTRY TRAFFIC) on "down" (the voice says "nearly double digits"; the screen does not repeat it: rule 5).
- E (106-109): THREE LESSONS · GENERAL, NOT ADVICE: three small black acrylic plates (`LessonTab`) set on "Three": 1 MARGIN, NOT
  REVENUE (its numeral lit teal on "One") · 2 YOUR FLOOR · 3 EVERY %; two grey-card discs (`Disc`, each = 100%): REVENUE · $26.9B
  (lit on "comes") and RESTAURANT MARGIN · $15.4B (on "keep"); the white wedge of the 2,039 restaurants it runs sweeps in: 36% on
  "thirty-six", ≈ 9% on "nine"; MARGIN FIRST (a teal tag) on "check" (FOR ANY SIDE / INCOME, TOO). Notes: EACH DISC = 100% · WHITE
  = THE 2,039 RESTAURANTS IT RUNS · source / LOT 3F SHOWED THE OTHER SIDE: 62% OF REVENUE, ≈ 90% OF THE MARGIN · FOR EDUCATION ONLY
  · NOT INVESTMENT ADVICE.
- F (110-114), two half-lot close-ups (blocks 1,560 x 855 world px, zoom about 1.69; asserted: the other half never enters a
  close-up): the RIGHT half first (110-111): FOR EDUCATION ONLY / NOT INVESTMENT ADVICE, 2 YOUR FLOOR (lit on "Two"), AN EXAMPLE YEAR
  · NO REAL FIGURES; 12 basswood months (`MonthBars`, J ... D); BEST MONTH on "best"; a dashed teal floor at the lowest month on
  "floor" (FLOOR); the lowest ringed on "lowest" (LOWEST); RENT / BILLS / DEBT slide in as grey slabs under the floor on their
  words (`CostSlabs`, FIXED COSTS). The camera pans to the LEFT half (112-114): the same disclaimer, 3 EVERY % (lit on "Three"),
  ROYALTY 4% + RENT ≈ 10% + ADS 4% · THE $4M EXAMPLE (lit on "royalty"); four grey chips FRANCHISE FEES / DELIVERY APPS / PAYMENT
  FEES / FUND FEES on their words (a silent ping on "stack"); lot 5D's car park of the $4M example repainted: 16 basswood on
  "royalty", 40 teal on "rent", 16 grey on "advertising"; 18% on "eighteen" (OF SALES, OFF THE TOP · 72 OF 400 SPACES); then the
  camera pulls back to the whole lot (both lessons; notes LESSON 2: AN EXAMPLE YEAR, NO REAL FIGURES · LESSON 3: THE ILLUSTRATIVE
  $4M RESTAURANT OF CHAPTER V, RENT ≈ 10% AN ESTIMATE / F.NOT_ADVICE) and the teal arrow points out LEFT on "bought". Last key
  `E(114) − 0.15`.

### The finale (`chapters/finale.py`, from E(114) = 462.42 to the last frame at 481.22)
- The turn onto U6 as in every turn: `finale.py` moves U6's engraving (its Flash and shakes) from `ctx.t_final` to E(114) + 0.30;
  the camera holds the plate 462.97-463.52 (zoom 0.62-0.63, leaning toward the model's centre): VI · STEADY, NOT SAFE / RENT −9% WHEN
  SALES FELL 14% / ONLY AS STRONG AS ITS TENANTS.
- The lift-off 463.52 -> 465.17 (= L(115) − 0.45): ONE zoom about a fixed point (16 keys, smoothstep in log zoom) to the whole model
  at `ctx.Z_END` 0.0384, its centre at 30.5 % / 37 % (6.5-54.5 % across, 18-56 % down). Every lot's TYPE (Txt / Num / Tag and the
  items with `texts_for_check`, incl. the U payoffs) fades from t_go + 0.25: from far away it would be 1-3 px specks; the model keeps
  its towers, blocks, photos, car parks, plates and the lit route.
- Line 115: on "burger" lot 1A (the rent tower beside the royalties) glows (`LotGlow`); on "both" a glow of teal light runs the whole
  route J1 -> U6 in 2.4 s (`RouteRun`) and leaves it lit brighter. Line 116: on "sales" lot 5E (one restaurant's $1,534 a day) glows;
  on "rent" 1A's glow pulses.
- After the last word (E(116) + 0.25 = 472.30): the closing line under the model, 28 px caps at 1080p, in two rows (one row would
  run to 72 % across): FOR EDUCATION ONLY · NOT INVESTMENT ADVICE (light) / NOT AFFILIATED WITH MCDONALD'S (grey), at 64.5 % and 70 %
  of the height, 6.5-42 % across. The hold: a 1.2 % push-in about the model's centre; `film.fade_out` 0.6. Asserted: the model's
  right edge, every glow, the route and the closing rows stay left of 56-57 %.

### Continuity pass
- `scratchpad/L027/tools/checks.py films/L027_mcdonalds 356 481.2 0.2`: **0 findings** over chapter 6, the turn and the finale
  (557 hold times: nothing within 5 % / 7 % of an edge, nothing readable under the 74 % line, no text under 20 px caps, no overlaps).
  Fixed on the way: the halves' disclaimer touched the 7 % line (blocks re-framed), the C timeline's sub-lines shrank under 20 px
  (one line each now), E's discs' titles collided, F's chips overlapped the car park, the risk page's sub ran off the paper.
- `rule4.py films/L027_mcdonalds 1 116`: only line 56's Sonneborn honesty label (the accepted exception). The extended check
  (`scratchpad/L027/s4/rule5x.py 89 116`, incl. chips, tags, plates, digits kept): nothing. It caught on the way "THE $4M EXAMPLE:
  ROYALTY ..." (line 114 "the example, royalty, rent"), "SALES · ITS OWN RESTAURANTS" (line 94), "RENT FROM FRANCHISEES" (93),
  "EXTRA VALUE MEALS" (101), "LAST WITHOUT COMPANY" (100), "OF RESTAURANT MARGIN" (108), "WHAT YOU KEEP" (107), "ON YOUR FLOOR" (110).
- `make_beats.py`: 0 warnings (hero / typed of lines 91-116 rewritten to what is built by `scratchpad/L027/tools/heroes_s4.py`;
  text / spoken / gap_after / id / fact_notes and lines 1-90 asserted unchanged). The voice files' md5 (takes, narration, timing,
  words, segments) checked unchanged.
- The turn 5 -> 6 (U5, J6, 6A laid out at L(91) − 0.6) and every glide of chapter 6 probed (`out/contact_ch06.jpg`, the lots and
  in-between moments; the glides show the town, no pop-in).

### Sound pass
- Effects (`finale._sound` builds the whole cue list from the items' own cues, re-voiced by the ITEM that makes them; `render.py
  --cues` writes `sfx_cues.json`; `make_sfx.py` synthesises THE SITE MODEL's sounds and writes `audio/sfx.wav` +
  `sfx_cues_final.json`): **205 cues, 0.43 a second** (roll 46, pop 36, card 37, clacks 15, pencil 13, marker 11, clack 10, liner 9,
  till 9, laser 7, lift 4, thud 3, winch 2, punch 1, toycar 1, riser 1). The kinds: blocks set down (BlockTower / Wall / Field /
  SortBlocks / ShopGrid / FigureRow / MonthBars) = a run of wooden **clacks**; one block or icon = a **clack**; 6A's lifted blocks =
  a **lift** (a light knock and a card brush); 3C's weights = a muffled **thud**; card and foam (Parcel, ScaleRule, StackBar, Column,
  SaleColumn, Disc, CostSlabs, GroundPlate, Tag, the 1B ticket, the quote card's turn) = a soft **card** slide; Rule / Arrow /
  Bracket / Check / StruckIcon / LotPlan / ParcelGrid lines = a light graphite **pencil**; highlighters = a soft felt **marker**;
  the U plates' engraving = a short **laser** engraver's hiss (LabelMark + Flash merged; 2C's cut too); 3A/3B's crane lifts = the
  model crane's **winch**; 5C's tape = a till's dot-matrix chatter (**till**); 5A/5D/6F's car park = a **liner** (a line-marking
  roll); 5E's punch = a ticket **punch**; 4F's car = a **toycar** roll; labels lit (LabelLit, Ping, Chip, LessonTab, Magnifier,
  YearRoad branches) = a soft round **pop**; camera glides = the van's soft rubber-tyre **roll**. Restrained: never two of a kind
  within 0.25 s (pops 0.6 s, markers 0.5 s, rolls 1 s), never two hits of any kind within 0.12 s, texture sounds at half gain while
  the narrator speaks. The finale: a soft riser under the lift-off, pops as 1A and 5E glow, a last soft clack as the closing line
  appears (a glint run under "both" was left out by the guard).
- **The voice always wins (`make_sfx.py`'s guard, L025/L026's method)**: every spoken word vs the effects as mixed plus the ducked
  score of the last mix, in the voice's 1-4 kHz band; cues under a word with less than 8 dB of margin are turned down (45 cues);
  cues pushed under 0.03 are left out (7); each cue keeps its own seed, so leaving one out changes no other sound. 6F's ping on
  "stack" is silent (`sfx=False`).
- Score (`make_score.py`): an architect's studio at work, its own character (not L026's 3/4 felt piano, not L025's circuit pulse):
  an unhurried clean 4/4 at 84 a minute in G major with soft sevenths and ninths; a soft wooden **mallet** ostinato (marimba-like:
  a round fundamental, the bar's quiet 4th partial, a felt attack) playing eighth-note figures that never fill all eight; a warm low
  **pad**; a round **bass** note on beat 1 of every bar. One progression per chapter (I Gmaj7 Em7 Cmaj9 Dsus4-D · II Em7 Cmaj7 G/B D
  · III Am7 D Gmaj7 Cmaj7 · IV Cmaj7 G Am7 Dsus4-D · V G Bm7 Cmaj7 D Em7 Am7 Cmaj7 D · VI Em7 Cmaj7 Am7 D Cmaj7 D G G), swelling in
  after each chapter's first line, dying away inside the turn (the laser is heard alone). The finale lifts a little (the mallet
  doubles an octave up, the pad opens) over Em7 | Cmaj9 | Dsus4-D and lands on G exactly on the last word ("rent", 471.70 s): a
  soft rolled G chord, the pad and the bass held through the end screen, 5 dB lower once the voice ends, a last quiet echo, fading
  with the picture. Nothing above 3.6 kHz (partials left out) and a 3 kHz low-pass (energy above 4 kHz: 3e-8 of the total); a 6 dB
  pre-duck from 0.35 s before every line.
- Mix: `mix_soundtrack.py --project films/L027_mcdonalds --music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3
  --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4 --stems` -> **-15.0 LUFS integrated, true peak -1.4 dBTP (sample peak
  -1.37 dBFS), LRA 2.6**; the ducked score stem -37.0 LUFS (felt, not followed). Per word (scratch `tools/word_mask.py`: voice vs
  effects + score in 1-4 kHz): **0 of 1,364 words under 6 dB**, 3 under 8 dB (7.7-7.9 dB), 44 under 10 dB. (A first pass found 4
  words under 6 dB: line 3 "So" and line 81 "four" under the score: the mallet's 4th partial halved, the low-pass 3.6 -> 3 kHz, the
  pre-duck 4 -> 6 dB from 0.35 s before a line; line 74 "four" and line 116 "the" under two cues the guard could not save: left out.)
  The ending: the voice ends at 472.05 s, the G chord holds about -28 dB, the picture and the score fade together (the last 80 ms at
  -68 dB).
- Whisper **medium.en, beam 5** on the final mix, line by line (scratch `scratchpad/L026/tools/mix_check.py`, the same cut and
  scoring as `audio/voice_check_medium.json`; the soundfile/numpy path): mean match **0.99** (the voice checks, medium.en where it
  exists and small.en elsewhere, re-scored the same way: 0.992); 104 lines >= 0.97 (voice: 106). The three below their voice score:
  72 and 80 (medium.en hears the BARE voice the same way: "franchisee's", the scoring), and 113 "small percentage of stock" where the
  bare voice gives "small percentages stack": the mix without its limiter is heard right; the limiter here changes nothing but a
  5 ms look-ahead delay, and the bare voice cut 5 ms later is ALSO heard "percentage of stock" (scratch `s4/shift.py`): a
  window-edge flip of Whisper on a quick phrase, no effect or score on the word. Lines 97 and 112-114 re-heard after the last
  change of the cues: same as the first pass.

### Render and review
- Render: `render.py --size 1920x1080 --workers 3` in two sequential parts (0-240 s, 240-481.217 s; video only; scratch
  `scratchpad/L027/render/render_all.sh`, started with `nohup setsid`): 1,660 s + 1,626 s (1.4-1.5 frames/s a worker), joined
  losslessly (concat), `audio/mix.m4a` muxed in (stream copy) -> **`out/final.mp4`: 14,437 frames, 481.2 s (8:01.2), 1920x1080, 30
  fps, 1.44 GB, -15.0 LUFS, -1.4 dBTP**. The parts and chunks deleted.
- Captions: the kit's highlighter, burned by **`burn_captions_end.py`** (L025 / L026's method: the skill's burn_captions.py imported
  unchanged plus one patch: caption chunks that start inside the end screen, lines 115-116, are centred under the model at 30.5 %
  across, asserted inside 4-58 %) -> `out/final_captions.mp4` (972 s, 1.04 GB); `burn_captions.py --srt-only` -> `out/captions.srt`
  (214 cues).
- Reviewed on the render (sheets kept in `out/`): `review_sheet24.jpg` (24 evenly spaced frames, 10.0 ... 471.2 s: every lot laid
  out, nothing cut, the finale composed), `review_ch06_hits_a.jpg` / `review_ch06_hits_b.jpg` (64 frames at chapter 6's and the
  finale's hit words + 0.2 s, plus the U6 engraving, the hold and the lift-off: every figure lands on its word: LOCKDOWNS, the rows
  lifting on each "fell", −14% "fourteen", −9% "nine", −30% "thirty", −10% "ten", BARELY MOVED "barely", the towers on "climbed",
  $10.4B "ten", the floor "floor", 2026-27 "minimum", ≈ $3B "three", $31.5B "Thirty", TENANTS = FRANCHISEES "tenants", the quote's
  highlight "report", the four timeline entries on "five" / "warned" / "without" / "Extra" / "fifteen" / "half" / "Smaller", the
  cut "sales", the margin "profit", WITH A DISCOUNT "discount", the column "customers" / "squeezing", MCDONALD'S SIDE "reason", the
  CEO chip "chief", FEWER VISITS "visits", the arrow "down", the plates "Three", 1 lit "One", the disc titles "keep" / "comes",
  36% "thirty-six", ≈ 9% "nine", MARGIN FIRST "check", 2 lit "Two", the floor "floor", BEST MONTH "best", LOWEST "lowest", RENT /
  BILLS / DEBT on their words, 3 lit "Three", the four chips on their words, the car park on "royalty" / "rent" / "advertising", 18%
  "eighteen", the arrow "bought"), `review_finale_render.jpg` (the end-screen start, 1A's glow on "burger", the route run on "both",
  5E's glow on "sales", the pulse on "rent", the closing line, the hold, the fade, the last frame), `review_captions.jpg` (the
  captioned film incl. the end-screen captions under the model), `scratchpad/L027/s4/partA_sheet.jpg` (frame 0, 11.2 s, the turns I
  -> II -> III -> IV on the render). Found and fixed before the final render (in the probes): see "Continuity pass"; nothing new was
  found on the render, so no part was re-rendered.
- **End screen, measured** (scratch `scratchpad/L026/tools/endcheck.py`, the right 40 %, full height, every 0.5 s from 465.217 s to
  the end, 32 frames): `out/final.mp4` max luminance 38, max channel spread 8, no pixel brighter than luma 60; `out/final_captions.mp4`
  37 / 10 / 0. The model spans 6.5-54.5 % across, 18-56 % down; the closing rows 6.5-42 % across.
- Audio on the render: sample peak -1.37 dBFS (no clipping; astats flat factor 0), -15.0 LUFS, the ending clean (see "Sound pass").

### Thumbnail and pipeline
- `meta.json` `thumb_t` = **11.2** (checked on the render: frame 0's composition at rest, both towers filled, $6.0B and + $4.4B on,
  BURGER COMPANY · OR LANDLORD? lit; at 12.0 the camera is already moving). The hook already fills the safe box vertically (7.4-71.3
  % of the height: a closer camera would push the source line under the 74 % line while line 3's caption is up), so frame 0's framing
  stays. `output/L027_mcdonalds_thumb.png`: 1440 x 810, 1.35 MB (< 2 MB; film_thumb.py shrank it). Looked at full size and at phone
  sizes (400 / 246 px wide): $10.4 BILLION and IN RENT about 9 % of the height a line, the towers and $6.0B / $10.4B read at 246 px;
  + $4.4B and the question are small there (they read at 400 px). Its lower fifth is the road (the caption band).
- `meta.json`: the thumbnail block's old photo (the arches sign, never shown in the film) removed so the upload does not credit it;
  `thumbnail.note` and `end_screen.note` updated; the description's recreations line now names the risk-factor page ("the 10-K table,
  risk-factor page and franchise terms shown are recreations, not images of the documents"; kept: every source with its date, the
  honesty notes, "Not affiliated with McDonald's", "For education only. Not financial or investment advice."). As
  `pipeline/upload.py` `build_body(spec, chapters=<chapters.txt>, privacy="private", publish_at=...)` builds it (the 15 chapters +
  all 7 photo credits at the FULLEST level with the license links, the AI line, the subscribe line, 5 hashtags -> 4): **4,628 bytes**
  (level 0 forced gives the same text; scratch `scratchpad/L027/s4/measure_desc.py`); the pt / id / de / fr localizations keep the
  full English description (4,978 / 4,949 / 4,994 / 4,985 bytes; es and hi fall back to summary + subscribe, as before).
- `photos.json`: P08 and P09 (registered in stage 1, never used) removed so they are not credited (their assets stay in
  `assets/photos/`); recreation R3 (the risk-factor page) added, R0b's "what" / "where" extended to stage 4's drawings. Photos used:
  P01-P07 (six CC BY 2.0, P07 CC0). `credits.md` rewritten (the photos and where they appear, R0-R3, the synthesised sound, score and
  voice, the fonts).
- `python3 tools/film_spec.py films/L027_mcdonalds` -> `pipeline/specs/L027_mcdonalds.json` (title 33 characters, 123 scenes = 116 lines + 7 photos, no thumbnail photo), `output/L027_mcdonalds.mp4`
  (re-encoded crf 21 from the captioned master: 600 MB, 481.2 s, 1920x1080, 10.0 Mb/s, 14,437 frames), `output/L027_mcdonalds_thumb.png`, `output/L027_mcdonalds_chapters.txt`: 15 chapters, the first at 0:00, the shortest
  17 s: 0:00 $10.4 billion in rent · 0:25 Who runs the restaurants · 0:46 Three kinds of franchise · 1:04 19 cents of every dollar · 1:21 Where the money comes from · 1:44 Rent vs royalties · 2:14 What McDonald's keeps · 2:45 The franchise side: 84% margins · 3:16 The landlord under the arches · 3:38 The land and buildings it owns · 4:26 One restaurant's checks · 5:14 $1,500 a day, worked out · 5:58 When sales fell · 6:30 The value-menu tension · 7:05 Three lessons.
- Disk: the render parts and chunks, the caption chunks, the 720p drafts `out/draft_ch0*.mp4`, the score stem `audio/mix_music.wav`
  and scratch test mixes deleted; kept `out/final.mp4` (the clean master, the thumbnail's source), `out/final_captions.mp4`,
  `out/captions.srt`, the contact sheets, strips, draft frame sheets and `out/review_*.jpg`.

### Unsure (stage 4)
- Judged without playback (none possible here): the effects and the score by measurement only (levels, the voice band per word,
  Whisper on the mix). The site model's sounds (clacks, card, pencil, laser, winch, till, liner, punch, toy car, pops, the tyre roll)
  and the mallet / pad / bass score are new syntheses, kept soft (effects 0.12-0.40 before the -8 dB bus; the score stem -37 LUFS).
- The pandemic year's two figures (sales vs rent, then the margins) share lot 6A as five rows; 6A's legend says PENCIL = 2019 ·
  BLOCKS = 2020, but each row shows 2019 in blocks until its "fell" (the loss then lifts off and leaves the pencil outline).
- 6B's floor: the minimum rents are the 10-K's figures for 2026 ($3.0B) and 2027 ($2.9B) and the total ($31.5B); the dashed line
  at three blocks across 2019-2025 compares them with the past years' rent, it is not a floor for those years. The teal ground plate
  under 2026-2027 is a picture (the sites whose rent is already signed), not a figure.
- 6C's timeline titles are the old research's facts reworded so the screen never types the voice (rule 5): "not sustainable without
  company investment" paraphrases CNBC's report (no quote marks); VALUE MEALS BACK: 15%+ OFF avoids typing "Extra Value Meals" while
  line 101 says it. The CEO's "nearly double digits" is only spoken; the screen says FEWER VISITS FROM LOW-INCOME DINERS (INDUSTRY
  TRAFFIC).
- 6D's column of one sale and 6F's example year carry no figures (labelled ILLUSTRATIVE / AN EXAMPLE YEAR · NO REAL FIGURES).
- The thumbnail keeps frame 0's framing (see above): + $4.4B and the question are small at the smallest phone size.
- The true peak is -1.4 dBTP (mix_soundtrack's loudnorm targets -1.5; the AAC encode adds 0.1 dB).

### Added in stage 4
- `chapters/ch06.py`, `chapters/finale.py` (with `_sound`, the film's final cue list), `make_sfx.py` (THE SITE MODEL's sounds and the
  word guard), `make_score.py` (the mallet / pad / bass score), `burn_captions_end.py`, `credits.md`, `sfx_cues.json` /
  `sfx_cues_final.json`.
- `items.py` (docstring): `MATS['teal_lt']`, `DropBar`, `FilingPage`, `SaleColumn`, `Disc`, `LessonTab`, `MonthBars`, `CostSlabs`,
  `RouteRun`, `LotGlow`.
- `facts.py` stage-4 block (all asserted; `python3 facts.py` passes; the first 526 lines identical to stage 3's): `Y20`, `Y20_BLK`,
  `Y20_DROP_S`, `Y20_S` (2019 vs 2020: sales, rent, both margins, franchised occupancy $2.20B -> $2.21B), `FR_REV_20_NOTE`,
  `RENT_YR_BLK`, `MIN_RENT_BLK`, `MIN_RENT_YR`, `FLOOR_BLK`, `RISK_SRC`, `VM_TIMELINE`, `CEO_LINE`, `L1_REV_FRAC` / `L1_MARGIN_FRAC`,
  `L3_SPACES` / `L3_S` (72 OF 400 SPACES), `L3_SUM_S`. The verbatim model block and the earlier asserts are untouched.
- `script.json`: `hero` / `typed` of lines 91-116 (text / spoken / gap_after / id / fact_notes and lines 1-90 asserted unchanged);
  `beats.md` re-made (0 warnings). `LAYOUT.md`: ch6 and the finale marked built, the photo table, R3. `photos.json`: R3, P08 / P09
  out. `meta.json`: the description's recreations line, the thumbnail block's photo out, notes (`thumb_t` stays 11.2).

### Rebuild (stage 4's commands)
```bash
cd /home/user/money-channel
P=films/L027_mcdonalds; S=.claude/skills/cinematic-film/scripts
MIX="--music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4"
python3 $S/render.py --project $P --cues                       # sfx_cues.json (finale._sound builds the list)
python3 $P/make_score.py                                       # audio/score.wav
rm -f $P/audio/sfx.wav                                         # the first mix: voice + score only, for the guard's stem
python3 $S/mix_soundtrack.py --project $P $MIX --stems
python3 $P/make_sfx.py                                         # audio/sfx.wav (+ the word guard -> sfx_cues_final.json)
python3 $S/mix_soundtrack.py --project $P $MIX                 # audio/mix.m4a
python3 $S/render.py --project $P --size 1920x1080 --t0 0 --t1 240 --workers 3 --out <scratch>/part_A.mp4        # ~28 min
python3 $S/render.py --project $P --size 1920x1080 --t0 240 --t1 481.217 --workers 3 --out <scratch>/part_B.mp4  # ~27 min
# join part_A + part_B (ffmpeg concat, -c:v copy) and mux audio/mix.m4a (-c:a copy) -> out/final.mp4
python3 $P/burn_captions_end.py --project $P --video out/final.mp4 --audio audio/mix.m4a --style highlighter \
    --out out/final_captions.mp4 --workers 3                                                                       # ~16 min
python3 $S/burn_captions.py --project $P --srt-only --out out/captions.srt
python3 tools/film_spec.py $P
```
(`tools/film_build.sh ... final` would drop this film's sounds, the score and the end-screen caption placement.)

## Done (stage 1, 25 Dec 2026)

- `facts.py`: a header (the remake statement, the HONESTY NOTES, the old spec's docstring verbatim: every source comment
  [K25] [K22] [K20] [RD] [FDD] [CNBC] [Q325] [HS] and its "Left out" note), then **lines 50-168 of
  `pipeline/specs/L016_mcdonalds.py` copied VERBATIM between the two `====` markers: THE MODEL BLOCK** (constants, the
  history, the franchise terms, every derived value, the worked example and every assert, the summary print); then its
  LOOPS (a record of the old chapter endings), SOURCES and DESCRIPTION, verbatim (its scene-list asserts are not
  applicable and are named as such); below them the film-only stage-1 block (all asserted): `B()` / `USD()` / `K()` /
  `PCT()` / `N()` formatters; the units (`BLOCK`, `UNIT` = ONE BLOCK = $1 BILLION, `blocks()`, `RENT_BLK` 10.442,
  `ROY_BLK` 6.018, `INIT_BLK`, `FR_REV_BLK` 16.548, `CO_BLK` 9.69, `OTHER_BLK`, `REV_BLK` 26.885, `SYS_BLK` 139.365;
  `FR_MODELS` 95.5 / `CO_MODELS` 4.5 (ONE MODEL = 1%); `FR_FIG` 20 / `CO_FIG` 1.5 (ONE FIGURE = 100,000 PEOPLE);
  `SPACE` / `EX_SPACES` (ONE PARKING SPACE = $10,000: 400 = 16 + 40 + 16 + 328, for ch5)); dated source labels
  (`SRC_K25` ... `SRC_HS`, `RECREATION`, `MARGIN_NOTE`, `EXAMPLE_NOTE`, `RENT_EST_NOTE`, `NOT_ADVICE`); every on-screen
  string per chapter (ch1: `RENT_S` $10.4B, `ROY_S` $6.0B, `HOOK_BIG`, `HOOK_IN`, `HOOK_KICK`, `RENT_GT_ROY` ($4.4B),
  `TEASE_DAY_S` ≈ $1,500 A DAY, `UNITS_TOTAL_S` 45,356, `FR_SHARE_S` ≈ 95%, `CO_UNITS_S` 2,039, `FR_UNITS_S` 43,317,
  `FR_WORKERS_S` 2,000,000+, `EMPLOYEES_S` 150,000+, `CONV_S` / `DEV_S` / `AFF_S`, `SYS_S` $139.4B, `REV_S` $26.9B,
  `CENTS_S` 19¢, `SYS_NOTE`; ch2-6: the voice's figures, asserted now so later stages only lay them out: `FR_REV_S`,
  `CO_REV_S`, `OTHER_S`, the shares, `RENT_GT_CO` (rent $10.4B > own sales $9.7B), the margins, the property, the
  example (`EX_*_S`), the 2020 drops, `RENTS_S`, `MIN_RENT_*`, `RISK_QUOTE`, `EVM_*`, `HS_QUOTE` (screen ONLY with
  `SRC_HS`)); the voice's spans (every spoken number of lines 1-116 is asserted in the model block or here); `CHAPTERS`
  (the J plates), `PAYOFF` (the U plates), `DISCLAIMER`. `python3 films/L027_mcdonalds/facts.py` re-runs every assert
  (all pass; it prints the old spec's summary line).
- `script.json`: 116 lines in 6 takes (= the 6 chapters; lines 115-116 are the finale, inside take 6), `text` / `spoken`
  / `hero` / `typed` / `gap_after`, and 23 `fact_notes` (the remake statement, the old spec's title and its 9 source
  comments verbatim, the honesty notes, the dating, the arithmetic of every figure per chapter, the quotes, what changed
  from the old video, the story, the pronunciation tests, the world, the voice). Lint: 0 warnings; `beats.md` is timed (8:01.2).
  Generated by `scratchpad/L027/make_script.py` + `notes.json` (scratch; do NOT regenerate text: the voice is frozen);
  hero / typed of lines 1-21 rewritten to what chapter 1 builds by `scratchpad/L027/tools/heroes_s1.py` (it asserts text
  / spoken / gap_after unchanged); lines 22-116 carry stage 1's plan (LAYOUT.md).
  Story: the hook (in 2025 McDonald's collected $10.4B in rent, more than its royalties; burger company or a landlord
  that sells burgers?; the annual report line by line; who runs it, where the money comes from, who owns the ground;
  the tease: one restaurant pays about $1,500 a day, paid off in V); I who runs the restaurants (45,356, about 95%
  franchised, about 2,000 run by McDonald's; your fries; over 2 million people in franchised restaurants vs about
  150,000 staff; three kinds of franchise, conventional ones rent the site; either way McDonald's takes a cut of sales;
  $139B spent, under $27B of revenue = 19 cents; loop: where does that $27B come from?); II where the money comes from
  (fees $16.5B 62%, own sales $9.7B 36%, other; fees from about 43,000 restaurants it doesn't run vs sales from 2,000 it
  does; rent $10.4B, royalties $6B, initial fees $88M; rent 63% of fees, nearly 4 in 10 of revenue; rent topped the
  combined sales of the restaurants it runs; loop: revenue isn't profit, which part does it keep?); III what it keeps
  (own restaurants $9.7B − $3.0B − $2.9B − $2.4B = $1.4B, about 15 cents; busy, real and thin; that year US company
  margins −14%; the franchise side $16.5B − $2.6B = $13.9B, 84%; same arches, very different math; 62% of revenue, about
  90% of margin; loop: what are they paying rent for?); IV the landlord (the site; Sonneborn's idea in one line; the
  widely attributed quote, no record; 56% of land, 80% of buildings; leases about 20 years; $8.2B / $22.2B / $15.5B at
  cost; $28.2B net = nearly half of assets; the 20-year franchise and who controls the site after; loop: what does one
  restaurant pay?); V one restaurant's checks (the $4M example, close to the $3.99M average; FDD terms; the 14.2% − 4% ≈
  10% estimate and its 11% cross-check; $160K / $400K / $160K / $3.28M; $560K a year, $47K a month, about $1,500 a day;
  what the franchisee pays; paid on sales, not profit; loop: when sales fall?); VI when sales fall (the pandemic year:
  −14% vs −9%, margins −30% vs −10%, the landlord's costs barely moved; rent up every year since to $10.4B; the minimum-
  rent floor about $3B a year, $31.5B in all; only as strong as its tenants; the value-menu tension, both sides; three
  lessons: what you keep, your floor, every percentage); finale: "So, burger company or landlord? Honestly, both. The
  burgers make the sales. And the sales pay the rent."
  Cut from the old video: the "Chapter n." lines, every "we / our", the subscribe line, the flywheel scene, the long-term
  debt / interest line, any founder detail beyond Sonneborn's idea. Merged: the old chapters 6 (risks) and 7 (lessons)
  into VI. The voice says a year only in take 1 (2025), then 2024 (V) and 2026 (VI) only forward; 2020 is "the pandemic
  year" (on screen as 2020 VS 2019).
- Voice: **Chatterbox** (`films/_kit/voice.json`), lead 0.4 s, tail **9.171 s** (`meta.json`; it makes the end screen exactly
  the last 16.0 s from `L(115) − 0.4` = 465.217 s), one take per chapter, chapter pauses **2.4 s** (`gap_after` of lines 21,
  34, 51, 69, 90: the turn), line 114's `gap_after` **3.2 s** (the finale's lift-off), breathing beats (lines 1 0.5, 2 0.5,
  3 0.7, 6 0.8, 20 0.7, 33 0.7, 48 0.8, 56 0.6, 65 0.6, 86 0.9, 98 0.6, 105 0.7, 109 0.6, 111 0.6, 113 0.6, 116 1.0).
  `audio/takes/*.wav` (COMMIT them: Chatterbox is not deterministic across machines; a line's seed is 1000 x id),
  `audio/narration.m4a`, `audio/timing.json`, `audio/words.json` (measured word times, newer than timing.json),
  `audio/voice_check.json` (all 116 lines, small.en: 77 from the first build, takes 1 and 4 from the re-voice, merged) and
  `audio/voice_check_medium.json` (Whisper **medium.en, beam 5**: lines 1-13, every line under 0.97 and the two re-voiced
  lines). Speech 404.2 s + pauses, lead and tail; total **481.22 s (8:01.2)**. Pronunciation test before the build
  (Chatterbox + small.en and medium.en, `scratchpad/L027/tools/name_test.py`): "McDonald's", "ten point four billion
  dollars", "franchisee(s)", "royalties", "Harry Sonneborn" (small.en wrote "Saunaborn", medium.en heard it right),
  "Developmental licensees ... affiliates", "forty-five thousand, three hundred fifty-six", "Extra Value Meals",
  "occupancy and depreciation" (small.en "appreciation", medium.en right), "franchise disclosure document", "fifteen
  hundred dollars" all heard right; "Ten-K" / "ten K" are heard "10K": the voice says "annual report" instead. First
  build: small.en found 14 lines under 0.97; re-heard with medium.en (beam 5, word probabilities): two really misheard:
  line 60 "Where it leases the land" (heard "Where at least it's the land" by both models) -> "On land McDonald's leases,
  the lease usually runs around twenty years."; line 14 "rent their site from McDonald's" ("from" mumbled: small.en p 0.43,
  medium.en heard "for", p 0.69) -> "... rent their site. Their landlord is McDonald's." Takes 1 and 4 re-voiced
  (`--only T01_who_runs_it,T04_the_landlord`; the other 37 lines came out identical: same seeds, same machine), re-split
  (`KEEP_TAKES=1`), the voice check merged. Final: small.en 103 of 116 lines ≥ 0.97 (min 0.88); the 13 below are number
  formatting (23, 43, 44, 63, 71, 74, 98: "$16.5 billion", "14%", "U.S.", "15.5 billion"), the same sound (2 "it's
  franchisees", 92 "McDonald's-owned", 95 "Franchise margins"), or heard right by medium.en (14 0.96, 45, 55, 60, 97 1.00):
  nothing is misheard. `split_takes` flags 0 lines. The breathing gaps were added after the voice check and before the
  freeze (only the narration's assembly changed). **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do
  not run `tools/film_build.sh ... voice` (except with `KEEP_TAKES=1`, which only re-splits the same takes):** every time in
  every chapter would move. (`hero` / `typed` may be edited; then run only `python3
  .claude/skills/cinematic-film/scripts/make_beats.py --project films/L027_mcdonalds`.) Logs: `audio/chatterbox.log` (first
  build), `scratchpad/L027/revoice.log`, `scratchpad/L027/medium.log`; the first takes are in `scratchpad/L027/takes_v1/`.
- `meta.json`: title **How McDonald's Really Makes Money** (33 characters, the old spec's; no clearly better one), description
  **2,818 bytes before credits and chapters** (summary with search phrases, the honesty notes, the recreations line, 9
  sources with dates and URLs, "For education only. Not financial or investment advice. Not affiliated with McDonald's.",
  5 hashtags); as `pipeline/upload.py` `build_body` builds it with ALL 9 photos credited at the fullest level and the 15
  chapters: **4,743 bytes** (limit 5,000; unused photos drop out and free room: do not lengthen it). Tags and
  localizations (es, pt, hi, id, de, fr; titles 38-46 characters) = the old spec's; `sources` (the old spec's 9),
  `disclaimer`, the old thumbnail block (its text and photo; the real thumbnail is the hook frame, `thumb_t` 11.2:
  both towers filled, $6.0B and + $4.4B on, the question laid out; stage 4 decides), `pillar` **business** (the brief's
  "pillar business breakdown"; `pipeline/remake_queue.json` has `null` for L016), `remake_of`, YouTube chapters as
  `{"title", "line"}`: $10.4 billion in rent (1) · Who runs the restaurants (7) · Three kinds of franchise (13) · 19 cents of every dollar (18) · Where the money comes from (22) · Rent vs royalties (27) · What McDonald's keeps (35) · The franchise side: 84% margins (44) · The landlord under the arches (52) · The land and buildings it owns (58) · One restaurant's checks (70) · $1,500 a day, worked out (81) · When sales fell (91) · The value-menu tension (99) · Three lessons (106) (0:00, 0:25, 0:46, 1:04, 1:21, 1:44, 2:14, 2:45, 3:16, 3:38, 4:26, 5:14, 5:58, 6:30, 7:05: the shortest is 17 s); `end_screen` {start 465.217, end 481.217, after line 114} (16.0 s; lines 115-116 are spoken under it).
  Scratch generator: `scratchpad/L027/tools/make_meta.py` (it also measures the description as upload.py builds it).
- `photos.json` + `assets/`: 9 credited photos from `assets/photos/` (CC BY 2.0, one CC0; none fetched: Openverse and
  Wikimedia answer 429 here), graded `natural`: P01 a McDonald's on its lot (Random Retail), P02 a counter, Miles City
  (dave_mcmt), P03 Tokyo (Goat Tree Designs), P04 a burger in its box (pointnshoot), P05 a restaurant building, Miles
  City (dave_mcmt), P06 a burger meal (herval), P07 drive-thru menu boards at night (dankeck, CC0), P08 a sign, Meriden CT
  (JeepersMedia), P09 a drive-thru (Clotee Pridgen Allochuku). Used so far: P01, P02, P03 (unused photos drop out of the
  credits). Recreations: R0 (the site model and everything in it), R0b (the units), R1 (the 10-K revenue table, ch1 B).
  `credits.md` (draft: all 9 photos, R0-R1; stage 4 rewrites it).
- `LAYOUT.md`: look, world, metaphor, accent, the money's materials, the units, geometry (rows, the road, plate columns),
  the chapter table, the camera path and the turn, a lot plan for chapters 2-6, the finale and end screen, the photo
  table.
- `scene.py` (scaffold: the look, the board, the caption mask, the U plate payoffs (`LabelMark` + `Flash`) and the J
  numerals (`LabelLit`), the turns, placeholders, the placeholder finale with the end-screen composition), `items.py`
  (this film's items; the docstring lists them), `probe_ch.py` (contact sheet per chapter; `L027_PROJECT=<dir>` probes a
  scratch copy), `fonts/` (Bebas Neue cond, Liberation Serif, Homemade Apple; LICENSES.txt; copied from L026).
- **Chapter 1 complete**: `chapters/ch01.py`, lines 1-21. See below.

### What chapter 1 contains (`chapters/ch01.py`, row 1, travelled RIGHT, lots 1A..1F at x = 0 ... 27,000; read its docstring)

- A (lines 1-3), **frame 0**: $10.4 BILLION (300, teal) / IN RENT (300) / COLLECTED BY MCDONALD'S IN 2025 (left) and BURGER
  COMPANY · OR LANDLORD? laid out dim; right two towers of massing blocks on ONE scale (block 110 px): ROYALTIES = six
  pencil outlines with $?.?B, RENT = 10.44 teal acrylic blocks with $10.4B; ONE BLOCK / = $1 BILLION beside the rent
  tower; SOURCE: MCDONALD'S 10-K FOR 2025 · FILED FEB 24, 2026 · RENT AND ROYALTIES PAID BY ITS FRANCHISEES. All on
  screen at t = 0 (`fade_in` 0), the camera nearly still at zoom 0.95. On "royalties" (5.88 s) six basswood blocks drop
  in, $6.0B lands 0.45 s later, then a teal dashed level from its top to the rent tower, a bracket and + $4.4B; BURGER
  COMPANY lights on "burger", OR LANDLORD? (teal) on "landlord".
- B (4-6): P01 (a McDonald's on its lot) on a white mount with tape, left; right the RECREATION of the 10-K's 2025 revenue
  table (`PaperTable`, serif rows, $ millions), its seven rows highlighted teal one after another on "line by line", all
  but RENTS fading again 1.6 s later; on "ground" a teal dashed property line round the photo's lot and a teal tag THE
  SITE · CHAPTER IV; on "fifteen" the teal ticket ≈ $1,500 A DAY / ONE EXAMPLE RESTAURANT · CHAPTER V drops in under the
  table (chapter V must pay it off: $1,534, `F.EX_DAY_S`).
- C (7-9): MCDONALD'S RESTAURANTS · YEAR-END 2025; 100 tiny restaurant models (`ShopGrid`, 10 x 10 in cabinet view, ONE
  MODEL = 1% ≈ 454 RESTAURANTS) in pencil, set down (grey) on "forty-five" with 45,356; 95.5 turn basswood on
  "franchised" (≈ 95% FRANCHISED · 43,317 RUN BY FRANCHISEES AND PARTNERS); the front 4.5 light white with teal rings on
  "two thousand" (2,039 RUN BY MCDONALD'S).
- D (10-12): P02 (a counter) left, a teal ring round the counter and WHO EMPLOYS THEM? on "work"; right two rows of scale
  figures (`FigureRow`, ONE FIGURE = 100,000 PEOPLE): 20 basswood figures stand up on "million" (2,000,000+ AT
  FRANCHISEES' RESTAURANTS), 1.5 white ones on "hundred" (150,000+ MCDONALD'S EMPLOYEES · INCL. OFFICES; both "over" in
  the 10-K).
- E (13-17): THREE KINDS OF FRANCHISE · YEAR-END 2025: three rows laid out (pale `SitePlate`s, dim labels, pencil
  `Parcel`s on ONE scale, ? counts); CONVENTIONAL (teal plate = McDonald's land) on "Conventional", 22,570 + its parcel on
  "twenty-two", SITE: MCDONALD'S · PAYS RENT + ROYALTY; DEVELOPMENTAL LICENSE (basswood plate) 9,675 on "Developmental",
  OWN SITE · MAINLY ROYALTY; AFFILIATES 11,072 on "affiliates", MOSTLY CHINA, JAPAN · MAINLY ROYALTY; P03 (Tokyo) right;
  on "cut" a teal loop round the three plates: ALL THREE: A % OF SALES TO MCDONALD'S.
- F (18-21): ALL SALES, ALL 45,356 RESTAURANTS · 2025: a wall of 139.4 foam blocks (`BlockWall`, 15 a row, block 100 px)
  set down row by row on "hundred" ($139.4B ALL SALES); on "twenty-seven" the bottom 26.9 blocks pull forward with teal
  outlines IN THEIR MATERIALS (10.44 teal rent, 6.11 basswood royalties + initial fees, 9.69 white own restaurants, 0.65
  grey other: chapter II explains them; frame 0 already taught teal = rent, basswood = royalties) and the other 112.5
  fade ($26.9B MCDONALD'S REVENUE); 19¢ OF EACH $1 SPENT on "nineteen"; a teal ? beside the wall on "where"; the teal
  arrow out to the right on "from". Last key `E(21) − 0.15`.
- Then scene.py's turn: U1 laser-engraved at E(21) + 0.30 (I · WHO RUNS IT / 45,356 RESTAURANTS · ≈ 95% FRANCHISED /
  MCDONALD'S REVENUE: 19¢ OF EACH $1 SPENT), held, the camera follows the road down to J2 (II · WHERE THE MONEY COMES
  FROM · 2025 REVENUE), whose numeral lights teal at L(22) − 0.30; chapter 2 (placeholder) lands on 2A.
- Checked (final code, final timing): `out/contact_ch01.jpg` (frame 0, a still per line and 15 in-between moments at the
  hits and the turn U1 -> J2 -> 2A), `out/strips_ch01.jpg` (A->B, B->C, C->D, D->E, E->F: 8 frames each; F->U1->J2->2A: 12
  frames: every glide shows the town between two lots (gravel lots with cars, parks, restaurant parcels, a cross street)
  with the van leading and the studs lighting behind, motion-blurred; no empty frame), the 720p draft with voice
  `out/draft_ch01.mp4` (0-83 s) and 26 frames pulled from it at the hit words (`out/draft_ch01_frames.jpg`): every hit
  lands on its word (the royalty blocks on "royalties", the question on "burger" / "landlord", the table rows on "line
  by line", the property line on "ground", the ticket on "fifteen", 45,356 on "forty", the basswood models on
  "franchised", 2,039 on "two thousand", the ring on "work", the figures on "million" / "hundred", CONVENTIONAL on
  "Conventional", 22,570 on "twenty-two", DEVELOPMENTAL on "Developmental", AFFILIATES on "affiliates", the loop on
  "cut", the wall on "hundred", the 26.9 lit blocks on "twenty-seven", 19¢ on "nineteen", ? on "where", the arrow on
  "from"). `scratchpad/L027/tools/checks.py films/L027_mcdonalds 0 82 0.2` finds nothing closer than 5 % to a side or 7 %
  to the top in a hold, nothing readable under the 74 % line, no text under 20 px caps at 1080p (it flagged 1D's photo
  note at 18 px in an earlier pass: shortened) and no overlapping texts; `rule4.py ... 1 22` finds nothing. Frame 0 and
  1B were looked at full size at 1080p (`scratchpad/L027/hd_*.jpg`). Fixed after the passes: the texture tiles spilled
  past the lots (`_tile` now clips); the plywood read as sand (now a long grain along x); every stacked block cast its
  own shadow (a sawtooth: one ground shadow per tower now); the unit legend collided with the rent tower (now beside its
  foot); the 1B ticket covered the table (now under it) and its sub line was 17 px (bigger); THE SITE · CHAPTER IV was
  teal type over the busy photo (now a teal tag); all seven table rows stayed teal (only RENTS stays); the 1E loop
  crossed the labels (labels moved right, plates smaller); 1F was first a field of 139 blocks in rows receding (the back
  rows hid behind the front: unreadable) and is now a WALL with every block countable, the foam darker so the blocks read
  on the white lot; the cached far image blurred the plates at the turns in 720p probes (the board now draws live
  whenever the cache would blur).
- The whole film builds and probes end to end (placeholders for chapters 2-6 and the finale; probed at 100, 200, 300, 400,
  463, 465.3 s). The placeholder finale was measured on the final timing (every second from 465.217 s): the right 40 % of the
  frame above the caption band is the plain dark worktable (max luma 40 of 255, max channel spread 7: no model, no route);
  the whole model sits about 6.5-54.5 % across, 18-56 % down, its route lit as a teal serpentine. The composition is plain:
  stage 4 should give it life (a light running the route, lots glowing, a closing line).

### What stages 2-4 must know
- Keys: first `L(first) + 0.45 .. 0.55`, last `E(last) − 0.15`; arrive on a lot about 0.45 s after its first line
  starts, leave it about 0.1 s before its last line ends; the glide between two lots is 5,400 px (about 1.0 s, motion
  blur; the van leads it); holds drift zoom × 1.0 -> 1.036 and 5-35 px, the lamp (`light=`) walking to each line's hero,
  `strength` 0.28.
- **Even chapters travel LEFT** (lot A at x = 27,000, the arrow out points left); odd ones right. The J plate sits 5,400
  px from lot A: lot A is not in the J hold, so it may be laid out at `L(first) − 0.6`.
- **No lot may arrive half-empty**: ch1 lays every lot out on arrival (pencil block outlines, `ShopGrid` 'ghost',
  `FigureRow` outlines, pale `SitePlate`s, pencil `Parcel`s, dim `LitTxt`, `Land(spin_from=...)` ? figures) and lights
  things on their words.
- Lines are quick (Chatterbox reads about 3.5 words a second): many lots have 8-15 s.
- **One scale per comparison; the materials code the money** (teal acrylic rent, basswood royalties / franchisees,
  white foam McDonald's own restaurants, grey card other, plain foam systemwide); facts land at once (`ctx.Land`), never
  roll; `BlockTower` / `BlockWall` / `ShopGrid` / `FigureRow` fills are pictures of the unit (fine to sweep).
- Callbacks set up in ch1: 1F's 26.9 lit blocks in their materials -> ch2 A sorts them into piles; 1B's ticket ≈ $1,500 A
  DAY · CHAPTER V -> ch5 E pays it off ($1,534; the ticket can come back and be punched); 1B's THE SITE · CHAPTER IV ->
  ch4 A (P01 or a model lot, its land outlined teal); 1A's question BURGER COMPANY · OR LANDLORD? -> the finale ("both");
  1C's restaurant models -> ch2 B (43,317 vs 2,039).
- Sizes that read in 16:9 (world px at the lot zoom 0.899): hook 300; hero numbers 190-260; labels 92-130; headers 110;
  notes 84 (the floor: ≈ 26 px caps at 1080p); paper rows (serif) 74; blocks 96-120; restaurant models 118; scale
  figures 250 tall; parcels 46 thick; arrows 20; loops / rings 14-16.
- Photos: `Mount` + `Print(border=0.0, pin=False, sfx=False)` + `Tape` (see `photo()` in ch01.py) and a PHOTO: ...
  (ILLUSTRATIVE) note. No logo drawn; "McDonald's" in plain type only. Recreations go in `photos.json` (stage 3: R2 for
  the term sheet).
- The SiteModel is drawn LIVE when the camera is close (every zoom where the cached image would blur, `k > cs`) and from
  one cached image far away (the finale, wide pull-backs at zoom < ~0.35 at 1080p, < ~0.52 at 720p); the lit route is
  studs close up and a teal line far away. `lit_s` follows the camera: a wide pull-back centred on ANOTHER row would light
  the route ahead; keep pull-backs centred on the chapter's own row.
- Sound (stage 4): the items cue their own sounds (`LabelMark` / `Flash` stamp = the laser engraving, `LabelLit` pop,
  `BlockTower` / `BlockWall` / `FigureRow` ticks, `Parcel` slide, `PaperTable` marker, `Ticket` pop, `Ping` pop, `Arrow`
  pencil when sfx=True). Good fits for this world: a soft laser hiss for the engraving, wooden block clacks for blocks
  set down, a tiny electric hum as studs light, a soft rubber-tyre roll for the van on glides, foam-board taps.
- The end screen: `meta.json` `end_screen` {start 465.217, end 481.217, after line 114}; the placeholder finale already parks the whole model about 6.5-54.5
  % across, 18-56 % down (probed: the right 40 % is the plain dark table).
- `meta.json` description: 4,743 bytes as `build_body` builds it with ALL 9 photos and the 15 chapters (limit 5,000): do
  not lengthen it; unused photos drop out and free room.
- Render speed (720p draft, 3 workers): 83 s of film (2,490 frames) in about 270 s, 3.1-3.8 frames/s a worker (glides with motion blur are the slow part); the draft is about 113 MB. Probe sheets of 30-40 stills take 1-2 min. Not measured at 1080p (the 1080p stills take about 1-2 s each).
- Openverse / Wikimedia answer 429 here: reuse `assets/photos/` (the 9 in photos.json).

### Unsure (stage 1)
- The look: a physical architect's model in daylight is far from every earlier film, but conceptually near the 112 Short
  (an ink plat of a town of lots, red ink = what McDonald's holds); here everything is material (basswood, grey card,
  foam board, acrylic), the accent is teal, and the stations are 3D foam lots with massing blocks. Worth a look by the
  owner (frame 0 / the thumbnail: $10.4 BILLION / IN RENT beside the two block towers).
- 1F colours the 26.9 revenue blocks by material before chapter II explains them (teal and basswood were taught at frame
  0; white = its own restaurants and grey = other are new): a deliberate preview that chapter II pays off.
- Line 33 ("Rent even topped the combined sales of all the restaurants McDonald's runs itself") and line 26 (43,000 vs
  2,000 restaurants) are arithmetic on the old spec's figures, not new facts (asserted). Line 43 ("That year ... US
  restaurants fell fourteen percent ... ongoing inflationary cost pressures") moves the old chapter 6 risk into III.
- The photos show real McDonald's signage (P01, P03, P08): allowed (credited CC photos); nothing is drawn as a logo.
- `pillar` "business": `pipeline/remake_queue.json` has `null` for L016; the brief says business breakdown.
- Film length 8:01.2: at the bottom of the 8-9 minute target (1,364 words at Chatterbox's pace, inside the brief's 1,250-
  1,450; the voice ran 7:57.8 before the breathing gaps were added).

## Done (stage 2, 25 Dec 2026)

- `facts.py`: a stage-2 block BELOW stage 1's (arithmetic on the verbatim figures only, every rounding asserted; the MODEL
  BLOCK and stage 1's asserts untouched): `INIT_SLIVER_BLK` (0.088 < 1/10 of a block), `INIT_SHARE_FEES_S` ≈ 0.5%,
  `OTHER_SHARE` / `OTHER_SHARE_S` ≈ 2%, `RENT_TENTHS_S` "3.9" (of every $10 of revenue), `RENT_GT_CO_S` $0.8B; the stack of
  its own restaurants `CO_TOP` / `CO_FOOD_AT` / `CO_STAFF_AT` / `CO_OCC_AT` (9.69 − 3.006 − 2.905 − 2.358 = 1.421 blocks: the
  10-K's lines add to 1,421, its margin is 1,422; `CO_ROUND_NOTE` says so on screen, computed), `CO_PCT_ROUND_S` 15%,
  `CO_CENTS_S` ≈ 15¢, `US_CO_M_S` $417M / $360M, `US_CO_DROP_S` −14%, `FR_OCC_BLK` 2.618 / `FR_MARGIN_BLK` 13.93,
  `FR_WOOD_BLK` 6.106 (royalties + initial fees), `TOTAL_MARGIN_S` $15.4B, `MARGIN_NOTE_NP` (= `MARGIN_NOTE` + " · NOT NET
  PROFIT": restaurant margins are not net profit; on every margin lot). `python3 films/L027_mcdonalds/facts.py`: all asserts pass.
- `items.py` (docstring updated; nothing old changed): materials `wood_lt` (the initial fees' paler basswood) and `white2`
  (white foam blocks that read on the white lot: its own restaurants' money everywhere in ch2-3); `SortBlocks`, `CutBar`,
  `Magnifier`, `ScaleRule`, `Balance`, `CostStack` (with an optional model tower crane), `Squeeze`, `StruckIcon`, `Column`,
  `StackBar`.
- `chapters/ch02.py`, `chapters/ch03.py` (each docstring lists its lots and hits).
- `chapters/ch01.py`: ONLY lot 1B's table highlight changed (the optional fix): the teal highlight now sweeps down the seven
  rows and passes (each row fades 0.28 s after it lights, 0.12 s apart from "line by line"); only RENTS stays; by 16.2 s
  (line 5 starts at 16.0) the other rows are clear (`scratchpad/L027/s2/`, probe 14.7-16.2 s). `out/draft_ch01.mp4` still
  shows the old behaviour: stage 4's full render replaces it.
- `script.json` `hero` / `typed` of lines 22-51 rewritten to what is built (`scratchpad/L027/tools/heroes_s2.py`; text,
  spoken, gap_after and id asserted unchanged); `beats.md` re-made (`make_beats.py`: 0 warnings, 8:01.2).
- `photos.json`: P04 (a burger in its box) now used (3C); `R1b` added (the RECREATION of the 10-K's lines for the
  restaurants McDonald's runs, 3B); R0b's "what" / "where" name stage 2's drawn explainers. Photos used so far: P01, P02, P03,
  P04. Free for chapters 4-6: P05, P06, P07, P08, P09.

### What chapter 2 contains (`chapters/ch02.py`, row 2, travelled LEFT: 2A at x = 27,000 ... 2F at x = 0)
- A (22-24) SORTED BY MATERIAL: 1F's 26.9 lit blocks arrive as 1F left them (two rows of 15, teal outlines, in their
  materials; $26.9B ALL REVENUE · THE BLOCKS LIT ON LOT 1F top right); on "three" they fly (arcs, 1 s stagger) into three
  piles on one scale (5 a row, block 130; pencil outlines waiting): FRANCHISE FEES (teal under basswood, a paler sliver),
  ITS OWN RESTAURANTS' SALES (white2, 'COMPANY-OPERATED' IN THE 10-K), OTHER (grey card, $?.?B until 2B); $16.5B on
  "sixteen", · 62% on "sixty-two", $9.7B on "nine", · 36% on "thirty-six".
- B (25-26): OTHER REVENUE · AND WHO PAYS WHAT: one pencil block outline ($1 billion) with its 0.647 set in grey card on
  "other" ($0.6B, TECH FEES · BRAND LICENSING · ≈ 2%); 1C's restaurant models, sorted apart: 95.5 pale models turn
  basswood on "forty-three" (43,317 FRANCHISED · THEY PAY FEES · THEIR FEES: $16.5B), 4.5 light white with teal rings on
  "two thousand" (2,039 RUN BY MCDONALD'S · ITS SALES: $9.7B).
- C (27-29) A SLICED MASSING MODEL: the 16.5 fee blocks in ONE row (block 170); a teal laser cuts it on "franchise", the
  basswood part slides off on "fees"; RENT on "Rent", $10.4B on "ten" (FOR THE SITE); ROYALTIES, $6.0B on "six" (A % OF
  SALES); a small teal ring finds the paler sliver at the end.
- D (30) DETAIL A: the same bar small; a teal detail ring round its end, a dashed leader and a magnifier lens (x9) showing
  the sliver; INITIAL FEES; $88M on "eighty-eight" (the sliver outlined teal, a ping); ONE-OFF: NEW RESTAURANTS, NEW
  FRANCHISES; LESS THAN 1/10 OF ONE BLOCK · ≈ 0.5% OF THE FEES.
- E (31-32) HOW BIG IS RENT?: two architect's scale rules on one scale (1 tick = $1 billion): ALL FRANCHISE FEES $16.5B,
  its teal inlay (RENT $10.4B) grows on "about", 63% on "sixty-three"; ALL REVENUE $26.9B in tenths (1-10), its inlay grows
  on "nearly", 39% on "four", a teal pointer 3.9 OF EVERY $10 on "ten".
- F (33-34) A HANGING BALANCE: rent's tower (10.4 teal) and its own restaurants' sales (9.7 white2) on two pans; the beam
  tips toward rent on "topped" (+ $0.8B); a teal tag REVENUE ≠ PROFIT on "isn't"; a teal ? on "keep"; the arrow out LEFT.
  Last key `E(34) − 0.15`. Then U2 (II · WHERE IT COMES FROM / RENT $10.4B · ROYALTIES $6.0B / RENT > SALES OF ITS OWN
  RESTAURANTS), J3.

### What chapter 3 contains (`chapters/ch03.py`, row 3, travelled RIGHT: 3A at x = 0 ... 3F at x = 27,000)
- A (35-37) A MODEL TOWER CRANE: its own restaurants' sales as one tower of 9.7 white2 blocks (block 100; ITS OWN 2,039
  RESTAURANTS, $9.7B on "nine", SALES · 2025); on "Minus" the hook lifts the top 3.0 blocks and sets them down to the side
  (pencil outlines stay), −$3.0B on "three" (FOOD & PAPER); then the next 2.9 (−$2.9B on "two", STAFF).
- B (38-40): a RECREATION of the 10-K's lines for the restaurants it runs ($ millions; food and staff marked on arrival,
  occupancy on "two", the margin on "one"); the tower as 3A left it (outlines); the occupancy blocks lift off on "Minus",
  −$2.4B on "point" (OCCUPANCY & OTHER); LEFT $1.4B · 14.7% on "one" with a teal loop round what stays; ≈ 15¢ OF EACH $1 OF
  SALES on "fifteen"; notes: the rounding (1,421 vs 1,422) and MARGIN_NOTE_NP.
- C (41-43): P04 (a burger in its box) with a teal ring on "burger"; the thin slab (LEFT: $1.4B OF $9.7B · 14.7%) flashes
  teal on "thin"; three grey-card weights PRICE WAR / WAGES / BEEF drop onto it on "war" / "wages" / "beef" and press it
  thinner; a teal pulse runs along it on "here"; 'U.S. COMPANY-OPERATED MARGINS' (the filing's own term, quoted; its reason,
  spoken, is NOT typed: rule 5) 2024 $417M / 2025 $360M as two slabs on one scale, −14% on "fourteen".
- D (44-46): WHAT THE FEES COST MCDONALD'S: the 16.5 fee blocks as 2A's pile (5 a row, block 130) but with rent on top
  (basswood royalties under teal rent); $16.5B on "sixteen"; the 2.6 blocks of occupancy (taken from the rent, the cost of
  the sites) lift off the top on "two" and land aside (−$2.6B, OCCUPANCY, LEASES · DEPRECIATION), outlines left; KITCHEN
  COSTS: NONE ON ITS SIDE: a food icon struck through teal on "food", a crew figure on "crew"; THE FRANCHISEES PAY THEIR OWN
  FOOD AND CREW (basswood: their side, for fairness).
- E (47-48): WHAT EACH SIDE KEEPS OF $1: two clear acrylic columns on one scale (EACH COLUMN = $1 OF ITS OWN REVENUE): RUN
  BY MCDONALD'S filled 15% (white2; $1.4B OF $9.7B IN SALES); FRANCHISED fills to 84% (basswood) on "thirteen", $13.9B then
  (OF $16.5B IN FEES), 84% on "eighty-four"; on "Same" the same plain restaurant model drops onto both columns; teal pings
  at both levels on "different".
- F (49-51): SHARE OF REVENUE VS SHARE OF MARGIN: two 100% bars: REVENUE $26.9B (FROM FRANCHISEES sets in on "sixty-two"
  with 62%; ITS OWN RESTAURANTS 36%; OTHER) and RESTAURANT MARGIN $15.4B (FROM FRANCHISEES on "ninety", ≈ 90%, a teal loop;
  ≈ 9%); THE 10-K'S OWN WORDS: 'APPROXIMATELY 90%'; a teal ? on "question"; a restaurant on a teal site plate (McDonald's
  land: chapter IV's subject) lights on "rent"; the arrow out RIGHT on "for". Last key `E(51) − 0.15`. Then U3 (III · WHAT IT
  KEEPS / 15% VS 84% MARGIN / ≈ 90% OF THE MARGIN FROM FRANCHISEES), J4.

### Checked (stage 2, final code)
- `out/contact_ch02.jpg` (a still per line + the U1 -> J2 -> 2A turn and the hits) and `out/contact_ch03.jpg` (a still per
  line + the hits, the crane's lifts, the U2 -> J3 -> 3A and U3 -> J4 turns); `out/strips_ch02.jpg` (the turn 1->2, A->B ...
  E->F, the turn 2->3) and `out/strips_ch03.jpg` (A->B ... E->F, the turn 3->4 to the ch4 placeholder): every glide shows the
  town between two lots, motion-blurred, no empty frame; the joins J2 -> 2A, J3 -> 3A and U3 -> J4 are clean.
- 720p drafts with voice: `out/draft_ch02.mp4` (78.5-135.5 s: from 1F's last line through U1, J2, chapter 2, U2, J3 to 3A)
  and `out/draft_ch03.mp4` (132.0-197.5 s: from U2 through J3, chapter 3, U3, J4 to the ch4 placeholder), and frames pulled at
  the hit words: `out/draft_ch02_frames.jpg` and `out/draft_ch03_frames.jpg`: every hit lands on its word.
- Full-size frames looked at (`scratchpad/L027/s2/hd_*.jpg`): 2A, 3A, 3B, 3C, 3D.
- `scratchpad/L027/tools/checks.py films/L027_mcdonalds 80 197 0.2`: 0 findings (nothing closer than 5 % / 7 % to an edge in
  a hold, nothing readable under the 74 % line, no text under 20 px caps, no overlapping texts); `rule4.py ... 1 51`: nothing
  (rule 5 traps avoided while writing: "fees from franchisees", "the franchise side", "on the dollar", "of every sale", "when a
  restaurant opens", "restaurants it runs", "of restaurant margin", "ongoing inflationary cost pressures" (line 43: the
  filing's reason is spoken, never typed), "sales at the"); `make_beats.py`: 0 warnings.
- Fixed after the passes: white foam blocks read as empty pencil outlines on the white lot (new material `white2`); the sorted
  piles showed a seam inside every block cut by the two layouts (pieces of one block are drawn as one); 2B's pencil models
  were invisible before their word (pale 'dim' models now); 3A's tower was too thin and the crane's cab touched the frame top
  (block 100, no header, the cab under the jib, a tower shadow); labels above the cost drops were crossed by the blocks
  being lowered (labels now beside the drops, 3A, 3B, 3D); 3D's lifted chunk floated (a wall chunk is now re-laid by
  `SortBlocks`); 3D's wall now matches 2A's pile.

### What stages 3-4 must know (from stage 2)
- Same key pattern as ch1: first key `L(first) + 0.45 .. 0.5`, last `E(last) − 0.15`, glides about 1.0 s (leave `E(i) − 0.1`,
  arrive `L(i+1) + 0.3 .. 0.45`: arrive at + 0.3 when the first hit word comes early, as 2C, 2F, 3B do).
- 4A sits 5,400 px from J4 (not in the J hold): lay it out at `L(52) − 0.6`. Ch3 ends on "what exactly are they paying rent
  for?" with a teal ? and a restaurant on a teal site plate (3F): ch4 A should open on the site (P01 or a model lot, its land
  outlined teal), paying off 1B's THE SITE · CHAPTER IV and 3F's plate.
- Colours used in ch2-3 (keep them): TEAL ACRYLIC = rent (the inlays, the rent tower, the occupancy lifted from it);
  BASSWOOD = royalties AND the franchise side (3E's franchised column, 3F's FROM FRANCHISEES, the fairness line in 3D);
  `white2` = its own restaurants (blocks, columns, bar parts); GREY CARD = other revenue, and the weights of 3C (pressures,
  not money); `wood_lt` = the initial fees. Units: ONE BLOCK = $1 BILLION everywhere except 3E's columns (EACH COLUMN = $1 OF
  ITS OWN REVENUE, said on screen) and 3F's 100% bars.
- Lot types used so far (vary them in ch4-6): hook towers (1A); photo + paper table + ticket (1B); 100 restaurant models (1C,
  2B); photo + scale figures (1D); site plates + parcels + photo (1E); a block wall (1F); piles sorted by material (2A); a
  pencil block with a fraction (2B); a cut bar (2C); a magnifier detail (2D); scale rules (2E); a hanging balance (2F); a
  crane and a tower (3A); a paper recreation + tower (3B); photo + weights on a slab + two slabs (3C); a wall + struck icons
  (3D); acrylic columns (3E); two 100% bars (3F).
- New items cue their own sounds: `SortBlocks` ticks, `CutBar` pencil + slide (the laser), `Magnifier` pop, `ScaleRule`
  slide, `Balance` pop (the tip), `CostStack` slide per lift (a crane hum / winch would fit), `Squeeze` ticks per weight
  (a heavy thud would fit), `StruckIcon` pencil, `Column` slide (fill) + pop (the model), `StackBar` slide.
- Render speed (720p, 3 workers): ch2's 57 s (1,710 frames) in 211 s, ch3's 65.5 s (1,965 frames) in 267 s; probe sheets of 25-50 stills take under a minute;
  `checks.py` over 117 s takes seconds.
- `ctx.W` words met: W(36/37/38, "Minus"), W(38, "point") (the −$2.4B lands on "point": "two" is spoken before 3B's
  arrival), W(26, "two thousand"), W(47, "thirteen"), W(51, "question").

### Unsure (stage 2)
- 3D lifts the occupancy cost off the RENT part of the fee pile (the cost of the sites McDonald's leases to franchisees);
  the 10-K does not split occupancy between rent and royalties: it is a picture of the totals ($16.5B − $2.6B = $13.9B),
  not a claim about which fee pays it.
- 3E's columns use a second unit (each column = $1 of its own revenue) so 15% and 84% stand on one scale; said on screen.
- "Same arches": the two restaurant models on 3E's columns are the same plain generic model (no arches, no logo).
- 2B's line 25 "mostly technology fees and brand licensing" comes from the old video's script (old research), typed as TECH
  FEES · BRAND LICENSING; ≈ 2% is derived (647 / 26,885, asserted).
- 3C's weights (price war, wages, beef) are the voice's examples of pressure, not figures; the only figure is the 10-K's US
  company-operated margin drop.
- The 3A crane's jib sits near the frame top (about 7 % down; no text there); the space under it is the hook's working space.

## Done (stage 3, 25 Dec 2026)

- `facts.py`: a stage-3 block BELOW stage 2's (arithmetic on the verbatim figures only, every rounding asserted; the MODEL
  BLOCK and the asserts of stages 1-2 untouched; `diff` of the first 471 lines against stage 2's copy: identical): ch4
  `LAND_PARCELS` 56 / `BLDG_MODELS` 80 (ONE SQUARE = 1% OF THE SITES), `LEASE_YEARS` = `TERM_YEARS` (the old spec's [K25]
  "restaurant leases generally 20 years") and `LEASE_S` ≈ 20 YEARS, `CONTROL_QUOTE` (the 10-K's words, [K25]), the 4D piles
  `PPE_LAND_BLK` / `PPE_BOWN_BLK` / `PPE_BLEASE_BLK` / `PPE_EQOTH_BLK` (equipment + other = 3.413: `PPE_EQOTH_S` $3.4B, so the
  four rounded piles 8.2 + 22.2 + 15.5 + 3.4 add to `PPE_COST_S` $49.3B: asserted), `ASSETS_BLK` 59.515 / `PPE_NET_BLK` 28.241 /
  `HALF_BLK` (net property sits just under half: asserted), `DEPREC_S` $21.0B; ch5 `SPACE_S`, `EX_N` (400 = 16 + 40 + 16 + 328,
  each × $10,000 asserted), `EX_CUT_S` 14% (4% + ≈ 10%), `EX_MCD_SPACES` 56, `MONTHS` 12 / `DAYS` 365 (the divisions asserted),
  `US_FR_REV_S` $7.37B, `US_FR_SALES_S` $51.9B, `CONV_SALES_S` $93.8B, `CONV_RENT_S` ≈ 11%, `US_REST_S` 13,706, `US_FR_SHARE_S` 95%
  (the average's base), `ROY_NEW_FROM` JAN 1, 2024 ([RD]), `AD_FDD_S` NOT LESS THAN 4% OF SALES ([FDD]'s wording),
  `EX_SALES_LONG_S` $4,000,000, `SRC_HS_IDEA` (Kroc's book 1977, the Chicago Tribune obituary Oct 6, 1992: [HS]).
  `python3 films/L027_mcdonalds/facts.py`: all asserts pass.
- `items.py` (docstring updated; a stage-3 block at the end): `LotPlan`, `QuoteCard` + `CardBack`, `ParcelGrid`, `GroundPlate`,
  `YearRoad`, `CarPark`, `Chip`, `Receipt`, `YearPlanner`, `PunchTicket` (a `Ticket` subclass), `draw_cost_icon` + `CostTray`;
  `PaperTable` got ONE new optional argument `vals=[t per row]` (a row's value is a dotted blank until its t, then written in;
  default None: chapters 1-3 draw exactly as before). Nothing else old changed.
- `chapters/ch04.py`, `chapters/ch05.py` (each docstring lists its lots and hits).
- `script.json` `hero` / `typed` of lines 52-90 rewritten to what is built (`scratchpad/L027/tools/heroes_s3.py`: text, spoken,
  gap_after, id, fact_notes, title asserted unchanged; lines outside 52-90 byte-identical); `beats.md` re-made (`make_beats.py`:
  0 warnings, 8:01.2). The lint caught the term sheet's ROYALTY row "4% OF SALES" (line 74 says "4% of sales"): now "4%".
  `audio/timing.json` / `words.json` / takes untouched (md5 checked).
- `photos.json`: R2 added (the franchise term sheet, a RECREATION, ch5 B); R0b's "what" / "where" name stage 3's drawn
  explainers. Photos used so far: P01, P02, P03, P04, P05 (4A), P06 (5A). Free for chapter 6 / the finale: P07, P08, P09.
- `LAYOUT.md`: ch4 / ch5 marked built, the photo table (P04-P06 used), the recreations line (R1b, R2).

### What chapter 4 contains (`chapters/ch04.py`, row 4, travelled LEFT: 4A at x = 27,000 ... 4F at x = 0)
- A (52-54), laid out at `L(52) − 0.6`: THE SITE: 1B's teal tag THE SITE · CHAPTER IV comes back on the property line of ONE
  restaurant's lot, drawn as a cut-out of the town seen from above (`LotPlan`: building, drive-thru lane, two rows of parking
  with model cars, two grey-card streets meeting at the corner, a plain grey pole sign, trees; no logo); dark tags BUILDING /
  PARKING / CORNER (with pings) on "building" / "parking" / "corner"; on "owns" the property line is drawn over in teal and
  the land takes a teal tint: THE SITE: MCDONALD'S, OWNED, OR LEASED LONG-TERM on "lease"; on "rents" a teal arrow RENT runs
  FRANCHISEE (basswood) -> MCDONALD'S (teal); P05 (PHOTO: A MCDONALD'S (ILLUSTRATIVE)) right; notes A MODEL, NOT A REAL SITE ·
  CONVENTIONAL FRANCHISES, SOURCE (10-K).
- B (55-57) SONNEBORN'S ONE IDEA, type only: HARRY SONNEBORN · FIRST PRESIDENT · HIS IDEA; HOLD THE LAND (a teal parcel grows)
  on "own", LEASE IT TO THE OPERATOR (a model on a teal plate) on "rent"; right a quote card lies FACE DOWN (`CardBack`: a teal
  quote mark and a ?, no words) and turns over on "quote": F.HS_QUOTE in serif caps with F.SRC_HS in full ON the card (two lines:
  WIDELY ATTRIBUTED TO HARRY SONNEBORN / NO PRIMARY RECORD FOUND), a teal highlighter over NO PRIMARY RECORD FOUND on "No"; WHAT
  THE FILINGS SHOW + a teal arrow pointing on along the road (left) on "filings"; note HIS IDEA: `F.SRC_HS_IDEA`.
- C (58-60) A LAND-PARCEL GRID: WHO OWNS THE SITES · ITS 'CONSOLIDATED MARKETS' · END OF 2025; 10 x 10 parcels from above with a
  pale roof on each (ONE SQUARE = 1% OF ITS RESTAURANT SITES THERE); 56 parcels turn teal acrylic on "fifty-six" (THE LAND 56%
  OWNED); 80 crisp white roofs set on on "eighty" (THE BUILDINGS 80% OWNED); a dashed teal lease line round the other 44 on
  "leases" (WHERE IT LEASES); ≈ 20 YEARS on "twenty" (A TYPICAL LEASE); legend swatches; the 10-K's 'APPROXIMATELY'.
- D (61-63) PROPERTY AT COST as a massing model on ONE scale (ONE BLOCK = $1 BILLION, block 88): LAND 8.2 teal blocks set down on
  "eight" ($8.2B); BUILDINGS ON OWNED LAND 22.2 white blocks on "Twenty-two" ($22.2B), their teal ground plate lights on "owns";
  BUILDINGS ON LEASED LAND 15.5 on "Fifteen" ($15.5B), a dashed teal lease plate on "leases"; EQUIPMENT & OTHER 3.4 grey (laid
  out); ALL PROPERTY AT COST $49.3B (static).
- E (64-65) A TOWER OF ALL ITS ASSETS: 59.5 foam blocks, 5 a floor (TOTAL ASSETS $59.5B); PROPERTY & EQUIPMENT, AT COST $49.3B,
  − DEPRECIATION $21.0B on "depreciation"; on "twenty-eight" the bottom 28.2 light (white, teal outlines, a teal bracket) and
  the rest turn grey card (OTHER ASSETS): $28.2B NET; on "half" a dashed teal HALF line across the tower: the lit part stops just
  under it; 47% OF TOTAL ASSETS.
- F (66-69) A ROAD OF YEARS, laid out at `E(65) − 0.2`: A FRANCHISE ON MCDONALD'S SITE · THE 10-K'S TERMS; 20 grey-card year
  segments (YEAR 0 · 5 · 10 · 15 · YEAR 20) lying on the site's teal band; a basswood model car drives YEAR 0 -> YEAR 20 from
  "franchise" to "years", each year's stud lighting teal behind it (the film's own lit route in miniature); THE FRANCHISE 20 YEARS
  on "twenty"; TERM ENDS + a ping at YEAR 20 on "ends"; the teal band runs on past year 20 on "controls" (THE SITE STAYS WITH
  MCDONALD'S + THE 10-K: 'MAINTAINS CONTROL OF THE UNDERLYING REAL ESTATE AND BUILDING'); three branches fork, each on teal:
  SAME OWNER (the car drives on) on "same", A NEW FRANCHISEE (a white car) on "different", CLOSED (a barrier) on "close"; a teal
  ? on "pay"; the arrow out LEFT on "after". Last key `E(69) − 0.15`. Then U4 (IV · THE LANDLORD / 56% OF THE LAND · 80% OF THE
  BUILDINGS / IT KEEPS THE SITE AFTER 20 YEARS), J5.

### What chapter 5 contains (`chapters/ch05.py`, row 5, travelled RIGHT: 5A at x = 0 ... 5F at x = 27,000)
- A (70-72), laid out at `L(70) − 0.6`: a teal tag AN ILLUSTRATIVE EXAMPLE on "example"; P06 (PHOTO: A BURGER MEAL
  (ILLUSTRATIVE)); $4M on "four" (OF SALES A YEAR); ≈ $3.99M on "average" (US FRANCHISED AVERAGE; the note works it out: US
  FRANCHISEE SALES $51.9B ÷ 95% OF 13,706 US RESTAURANTS); right the restaurant's car park (`CarPark`, 400 spaces in 10 rows of
  40, its building at the head): the stall lines are painted on on "million" (400 SPACES = $4M OF SALES · ONE SPACE = $10,000 OF
  SALES); `F.EXAMPLE_NOTE` appears just after line 70 (it repeats "not one real restaurant": rule 5).
- B (73-76) THE TERM SHEET, a RECREATION (`PaperTable` as a form filled in on the words): TERM 20 YEARS on "document", ROYALTY 4%
  on "four", IF NEW, FROM JAN 1, 2024: 5% ROYALTY on "Five", ADVERTISING NOT LESS THAN 4% OF SALES on "four", INITIAL FEE $45,000
  on "forty-five", RENT A % OF SALES on "Rent" (its row stays highlighted); right EACH A % OF SALES: three material chips set in
  on their words: ROYALTY 4% (basswood, "royalty"), ADVERTISING 4%+ (grey, "advertising"), RENT ?% (teal, "Rent"), VARIES BY SITE on
  "varies". The sources (`F.SRC_FDD` in two lines, 5%: `F.SRC_RD`) appear at `E(73) + 0.05` (they name the "franchise disclosure
  document" that line 73 speaks).
- C (77-80) AN ADDING-MACHINE TAPE (`Receipt`) prints the estimate line by line: TYPICAL RENT, ESTIMATED · US, 2025 (on arrival);
  US FRANCHISED REVENUES $7.37B ("everything"), ÷ US FRANCHISEE SALES $51.9B ("came"), = FEES, AS A % OF SALES 14.2% ("fourteen"),
  − ROYALTY 4% ("four"), = RENT ≈ 10% ("ten", highlighted); a rule, then CHECK · RENT, ALL MARKETS $10.4B ("rent"), ÷ SALES,
  CONVENTIONAL FRANCHISES $93.8B ("was"), = RENT, AS A % OF THOSE SALES ≈ 11% ("eleven"); right TYPICAL RENT? on "typical", ≈ 10%
  big on "ten" (RENT AS A % OF SALES), a teal ESTIMATE tag on "estimate", A CHECK ≈ 11% WORLDWIDE, 2025; `F.RENT_EST_NOTE`.
- D (81-84) THE 400 SPACES PAINTED (5A's car park, big: stall 45 x 76; painted in COLUMN order so each cut reads as a band from
  the left): 16 basswood on "royalty" ($160K on "sixty", ROYALTY 4% · 16 SPACES), 40 teal on "rent" ($400K on "four", RENT ≈ 10%
  · 40 SPACES), 16 grey on "advertising" ($160K on "sixty", ADVERTISING 4% · 16 SPACES · FUNDS MARKETING), the other 328 marked
  fresh white on "leaves" ($3.28M on "three", LEFT · 328 SPACES); a one-stall legend per row.
- E (85-86) WHAT THE $4M RESTAURANT PAYS MCDONALD'S · ROYALTY + RENT: $560K A YEAR on "five"; a wall planner (`YearPlanner`, 12
  month tiles) whose months get their teal (rent) + basswood (royalty) strips on "year" (TEAL = RENT / BASSWOOD = ROYALTY); ÷ 12
  $46,667 A MONTH on "forty-seven" (one month lifts out on "month"); ÷ 365 $1,534 A DAY on "fifteen"; one day lights in the lifted
  month on "every"; right 1B's teal ticket ≈ $1,500 A DAY · ONE EXAMPLE RESTAURANT · CHAPTER V is back from arrival (THE TICKET
  FROM LOT 1B) and is PUNCHED on "fifteen" (`PunchTicket`: a hole, the paper disc pops away), CHECKED: $1,534 A DAY + a tick:
  the tease paid off.
- F (87-90), laid out at `E(86) − 0.2`: THE FRANCHISEE'S OWN COSTS · FROM THE $3.28M LEFT: a basswood-rimmed model tray
  (`CostTray`) of plain costs, pale until their words: FOOD, CREW, UTILITIES, EQUIPMENT ("food" / "crew" / "utilities" /
  "equipment"), PROPERTY TAXES, INSURANCE, UPKEEP, LOANS ("property" / "insurance" / "upkeep" / "loans"); right ITS CUT: 14% OF
  SALES on "sales", TAKEN BEFORE ANY COSTS on "profit" (worded unlike line 89); COSTS UP (an arrow by the tray) on "rise"; ITS
  14%: UNCHANGED on "shrink" (a ping on the 14%); a teal ? on "happens"; the arrow out RIGHT on "fall". Notes: THE 10-K:
  FRANCHISEES GENERALLY COVER A SITE'S TAXES, INSURANCE, UPKEEP / AN ILLUSTRATIVE EXAMPLE · FOR EDUCATION ONLY · NOT INVESTMENT
  ADVICE. Last key `E(90) − 0.15`. Then U5 (V · ONE RESTAURANT / $560K A YEAR · $1,534 A DAY / PAID ON SALES, NOT PROFIT,
  engraved in the pause after line 90), J6 -> 6A (the ch6 placeholder).

### Checked (stage 3, final code)
- `out/contact_ch04.jpg` and `out/contact_ch05.jpg` (a still per line + the turns U3 -> J4 -> 4A, U4 -> J5 -> 5A, U5 -> J6 and the
  hits); `out/strips_ch04.jpg` (the turn 3->4, A->B ... E->F, the turn 4->5) and `out/strips_ch05.jpg` (the turn 4->5, A->B ...
  E->F, the turn 5->6 to the ch6 placeholder): every glide shows the town between two lots, motion-blurred, no empty frame; 4A
  and 5A are not in the J holds; the joins are clean.
- 720p drafts with voice: `out/draft_ch04.mp4` (192.5-268.0 s: U3, J4, chapter 4, U4, J5, 5A) and `out/draft_ch05.mp4`
  (263.5-360.0 s: U4, J5, chapter 5, U5, J6, the ch6 placeholder), and frames pulled at the hit words (video time = film time −
  t0): `out/draft_ch04_frames.jpg` (38) and `out/draft_ch05_frames.jpg` (55): every hit lands on its word.
- Full-size frames looked at (1080p, `scratchpad/L027/s3/hd*.jpg`): every lot of both chapters.
- `scratchpad/L027/tools/checks.py films/L027_mcdonalds 194 360 0.2`: 0 findings. `rule4.py ... 1 91`: ONE finding, deliberate:
  line 56 vs `F.SRC_HS` (WIDELY ATTRIBUTED TO HARRY SONNEBORN repeats "widely attributed to" of "A famous quote is widely
  attributed to him"); the brief requires the quote ONLY with `F.SRC_HS` in full beside / under it, so the honesty label wins (it
  is ON the card, from the turn-over; before it the card is face down with no words, so line 55 is clean). U5's PAID ON SALES, NOT
  PROFIT is engraved after line 90 and passes (lines 89-91 checked). An extended check that also reads PaperTable rows, tags,
  tickets, chips and the tape with digits kept (`scratchpad/L027/s3/rule5x.py`) finds the same line 56 plus one false hit (the
  advertising row's value, still a dotted blank during line 74). `make_beats.py`: 0 warnings.
- Fixed after the passes: 4A's parking was squeezed under the drive-thru lane (now two rows right of the building), its photo
  note and the RENT label overlapped the lines under them (re-spaced), the CORNER tag sat on the lot, not the corner (now on the
  street corner), a note shrank to 18.7 px caps (shortened); 4B's quote ran into its rule (re-laid) and the face-down card's
  words counted for line 55 (the back is now its own item with no words); 4D/4E's notes said "property and equipment" during line
  64 (now PROPERTY & EQUIPMENT); 4E's tower was slim and pale and touched the header (5 a floor, lower; the other assets turn grey
  card on "twenty-eight"); 4F's ? sat on the note and TERM ENDS on the fork (moved); 5A's ONE SPACE line touched the note (car
  park smaller, building bigger); 5B's ROYALTY row echoed line 74 (now 4%); 5C's tape stood blank on arrival (its heading prints
  first); 5E's punch and tick covered CHAPTER V on the ticket (the hole is in the top corner; the tick sits by CHECKED) and the
  legend ran into CHECKED (two lines); 5F's icons were small and PROPERTY TAXES shrank (bigger tray and icons); 4F and 5F were
  laid out mid-glide in view (now before the camera leaves the lot before).

### What stage 4 must know (from stage 3)
- Same key pattern as chapters 1-5 (first key `L(first) + 0.45`, last `E(last) − 0.15`, glides of about 1.0 s (1.45 s after
  line 86's 0.9 s pause), holds drift zoom × 1.0 -> 1.036 and 10-35 px, `strength` 0.28). 6A sits 5,400 px from J6 (not in the J
  hold): lay it out at `L(91) − 0.6`. A lot after a long pause should be laid out before the camera leaves the lot before
  (`E(prev) − 0.2`), or it pops in during the glide.
- Ch5 ends on "If costs rise, its cut doesn't shrink. So what happens when sales fall?" with a teal ?, ITS 14%: UNCHANGED and the
  arrow out RIGHT; U5 engraves V · ONE RESTAURANT / $560K A YEAR · $1,534 A DAY / PAID ON SALES, NOT PROFIT. Ch6 A (2020 vs 2019:
  own-restaurant sales −14% vs rent −9%) should answer the ? at once.
- Callbacks set up in ch4-5 for ch6 / the finale: the teal site (4A's lot model, 4F's band that runs on past year 20) -> 6C's
  minimum-rent floor / the finale's lit route (the land McDonald's holds); 5D's 400-space car park (16 / 40 / 16 / 328) and 5F's
  14% -> 6F lesson three (4% + ≈ 10% + 4% = 18%: the 16 + 40 + 16 painted spaces = 72 of 400 = 18%: `F.EX_STACK_S`; a repaint of
  the car park would be an honest callback); 5F's tray (plain costs) -> 6E (owners live on profit); 1B's ticket is now paid off
  (5E): do not reuse it.
- Colours used in ch4-5 (kept): TEAL ACRYLIC = rent and the land McDonald's holds (4A's land, 4C's owned parcels, 4D's land
  blocks and owned-land plate, 4F's site band, 5B/5D's rent chip / spaces, 5E's rent strips); BASSWOOD = royalties and the
  franchisee's side (5B/5D royalty, the franchisee's car in 4F, the cost tray's rim, FRANCHISEE in 4A); `white2` = its buildings
  / property (4C's owned roofs, 4D's buildings, 4E's net property); GREY CARD = other (4D equipment & other, 4E other assets, 5B/5D
  advertising); plain fresh white = what the franchisee has left (5D's 328 spaces). Dashed teal = a lease (4C, 4D).
- Lot types used in ch4-5 (vary ch6): a site model of one lot + photo + tags (4A); a quote card turned over + type (4B); a
  land-parcel grid (4C); a massing model on ground plates (4D); a tower of assets with a half line (4E); a road of years with a
  fork (4F); photo + numbers + a car park laid out (5A); a form-like term sheet + material chips (5B); an adding-machine tape (5C);
  a car park painted by material (5D); numbers + a wall planner + a punched ticket (5E); a tray of cost icons (5F). Also see the
  ch1-3 list above.
- New items cue their own sounds (stage 4's sound pass): `LotPlan` pencil (the teal property line), `QuoteCard` pop (the turn) +
  marker (the highlighter), `ParcelGrid` ticks (land, roofs) + pencil (lease line), `GroundPlate` slide, `YearRoad` slide (the
  car sets off) + pop per branch, `CarPark` slide (lines painted) + ticks per paint, `Chip` pop, `Receipt` ticks per printed line,
  `YearPlanner` ticks / slide / pop, `PunchTicket` pop (the punch), `CostTray` pop per icon; `PaperTable` marker per highlight (as
  before). Good fits for this world: a till's dot-matrix chatter for the tape, a spray-can hiss or a line-marking roll for the
  car park, a ticket punch's click, a toy car's roll on the road of years, wooden clacks for blocks and icons set down.
- Render speed (720p, 3 workers): ch4's 75.5 s (2,265 frames) in 208 s (3.7-3.8 frames/s a worker); ch5's 96.5 s (2,895 frames)
  in 313 s (3.1-3.9 frames/s a worker); drafts 104 MB / 131 MB; probe sheets of 40-60 stills about 1-2 min; `checks.py` over 166 s a few seconds.
- `ctx.W` substrings met (no clash): W(55, "own"), W(55, "rent") (not in "president"), W(56, "No"), W(61, "eight"), W(79, "ten"),
  W(82, "four") / W(75, "four") / W(74, "four") (first "four" of each line), W(86, "every").

### Unsure (stage 3)
- Rule 5 vs the Sonneborn label: line 56 ("A famous quote is widely attributed to him") is spoken while F.SRC_HS (WIDELY
  ATTRIBUTED TO HARRY SONNEBORN / NO PRIMARY RECORD FOUND) is on the card. The brief requires the quote only with F.SRC_HS in
  full; the honesty label was kept word for word (the one deliberate rule-5 exception in lines 1-90). Worth a look by the owner.
- 4C draws a dashed teal lease line round the 44 parcels McDonald's does not own (the voice: "On land McDonald's leases ...");
  the old research gives only the 56% owned, so no "44%" is typed; the rest being leased is the natural reading of the 10-K's
  owned-or-leased wording, not a separate figure.
- `LEASE_YEARS` (≈ 20 YEARS, line 60) comes from the old spec's [K25] summary ("restaurant leases generally 20 years"), which has
  no constant of its own in the model block; it is set equal to `TERM_YEARS` (also 20) with the source in a comment.
- `CONTROL_QUOTE` and the 5F note (franchisees generally cover a site's taxes, insurance, upkeep) are the old spec's [K25]
  summary of the 10-K's words (the old spec quoted "maintains control of the underlying real estate and building").
- 4D shows equipment + other as one pile ($3.4B) so the four rounded piles add to the rounded $49.3B; 4E's grey part is all the
  assets that are not net property (not itemised in the old research).
- 5A's car park (400 spaces = $4M) and 5E's planner (each month's strip in the 400 : 160 rent : royalty split) are pictures of
  the example's figures, not a real car park or monthly data; 5F's cost icons carry no figures (the old research left out
  franchisee costs and profit on purpose).
- 4B's sources (Ray Kroc's book, 1977; the Chicago Tribune obituary, Oct 6, 1992) are the old spec's [HS] note (secondary, via
  Wikipedia), typed as `F.SRC_HS_IDEA`.
- P05 (4A) and P06 (5A) show real signage / packaging (credited CC BY 2.0 photos); nothing is drawn as a logo; the lot model
  and the restaurant roofs are generic.

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I Who runs the restaurants | `chapters/ch01.py` | 1-21 | 0.40 | 78.82 | 78.4 s | 224 | row 1 (y 0), right | BUILT (stage 1) |
| 2 II Where the money comes from | `chapters/ch02.py` | 22-34 | 81.22 | 132.20 | 51.0 s | 142 | row 2 (y 2,700), left | BUILT (stage 2) |
| 3 III What it keeps | `chapters/ch03.py` | 35-51 | 134.60 | 193.75 | 59.2 s | 174 | row 3 (y 5,400), right | BUILT (stage 2) |
| 4 IV The landlord under the arches | `chapters/ch04.py` | 52-69 | 196.15 | 264.38 | 68.2 s | 216 | row 4 (y 8,100), left | BUILT (stage 3) |
| 5 V One restaurant's checks | `chapters/ch05.py` | 70-90 | 266.78 | 356.51 | 89.7 s | 274 | row 5 (y 10,800), right | BUILT (stage 3) |
| 6 VI When sales fall | `chapters/ch06.py` | 91-114 | 358.91 | 462.42 | 103.5 s | 316 | row 6 (y 13,500), left | BUILT (stage 4) |
| Finale | `chapters/finale.py` | 115-116 | 465.62 | 472.05 | 6.4 s + 9.17 s tail (end 481.22) | 18 | U6, then the lift-off to the whole model | BUILT (stage 4) |

Words: 1,364 spoken. Pauses between chapters: 2.40 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`.
**End screen**: the last 16 s are 465.217-481.217 (`meta.json` `end_screen`), from `L(115) − 0.4`; line 114 ends at 462.42
and its 3.2 s gap is the lift-off. Stage loads: stage 2 = 316 words (96.9 s of lines), stage 3 = 490 words (140.6 s:
the heaviest; chapter V's 21 lines), stage 4 = 334 words (98.3 s) plus the finale, sound, render, thumbnail and pipeline
files.

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six lots over a TO BUILD line), so the film always builds. Copy the shape
of `chapters/ch01.py` (one block per lot, A ... F, each ending with its camera keys).

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) − 0.3, E(last) + 0.4]`. Items may appear up to
   0.8 s before `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there** (the U plate
   engraved at `E + 0.30`, held `E + 0.55 .. E + 1.10`, the J plate held `L − 0.45 .. L − 0.10`, lit at `L − 0.30`). Put a
   chapter's LAST key at **`E(last) − 0.15`** and its FIRST key at **`L(first) + 0.45 .. 0.55`**. Chapter 6 ends on its
   last lot at `E(114) − 0.15`; the finale owns everything after.
2. **Own lots only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1780` and `y ± 780`
   of a lot's centre (type at least 7 % below the frame's top, everything else 5 % inside, nothing readable below the 74 %
   line = `y + 841` at the lot zoom). Do not draw on the plates (scene.py owns them). End the chapter with a teal `Arrow`
   out of lot F along `ctx.along(n)`. Lots are upright: never rotate a whole lot; small `rot` on photos and paper is fine.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when `facts.py` asserts it: add the assert in a new block at the END of facts.py, never inside the
   verbatim MODEL BLOCK or stage 1's block). **A fact lands at once: `ctx.Land(x, y, size, value, t, fmt=lambda v:
   F.SOME_S, spin_from=...)`** or is static text; never a rolling number.
4. **Dating, as the old spec**: 2025 figures = MCDONALD'S 10-K FOR 2025 (FILED FEB 24, 2026); restaurants / property =
   END OF 2025; history = 10-Ks FOR 2020 / 2022 / 2025; terms = FDD SUMMARIES (ENTREPRENEUR, JUL 31, 2024; FRANCHISE
   CHATTER, 2026) and RESTAURANT DIVE (SEP 22, 2023); CNBC MAY 21, 2024; FORTUNE SEP 2, 2025; Q3 2025 CALL NOV 5, 2025.
   The example says AN ILLUSTRATIVE EXAMPLE, the 10% says ESTIMATE, the Sonneborn quote says WIDELY ATTRIBUTED · NO
   PRIMARY RECORD FOUND, every drawn document says RECREATION. The voice avoids years after take 1 except 2024 (V) and
   2026 (VI); put years on screen.
5. **Show a phrase one way**: do not type on screen, word for word, what the narrator says (3+ consecutive words). Check
   with `scratchpad/L027/tools/rule4.py PROJECT first last`.
6. **One accent: TEAL** (`TEAL` fills / rings / arrows, `TEAL_DEEP` type) = rent, the land, the key figure of a line.
   `INK` for everything plain; `MUTE` for notes; `GHOST` / `DIMTXT` for pencil skeletons and unlit labels. The money's
   materials as above. No other colour.
7. **No lot may arrive half-empty**; no empty slot that reads as a missing image.
8. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New
   reusable items go in `items.py` (add a line to its docstring). No stock recommendation; no logo drawn.

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`; a case-insensitive SUBSTRING of the spoken text: use `nth` or a longer piece) |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once |
| `ctx.st(ch, k)` | centre of lot k (0..5) in visiting order; `ctx.ulabel(ch)` its U plate, `ctx.jlabel(ch)` its J plate, `ctx.along(ch)` the road's direction ((1, 0) odd, (-1, 0) even), `ctx.road_y(ch)` the road's y |
| `ctx.frame(t, x, y, w=3600, h=1600, zoom=None, rot=0, strength=0.3, radius=None, light=None)` | camera + lamp key that frames a block in the safe box (6 %-72 % of the height); returns the zoom; `ctx.fit(w, h)` = 0.899 for a lot |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down (half-lot close-ups) |
| `ctx.head(text, x, y, t, size=110)`, `ctx.note(text, x, y, t, size=84)` | lot header (MUTE, tracked; `y − 620`) and source line (84 is the floor; `y + 640 .. 760`) |
| `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.ACCENT` (TEAL), `ctx.ACCENT_DEEP`, `ctx.GHOST` | colours (`WOOD`, `WOOD_INK`, `WHITE`, `GREY`, `DIMTXT` ... from items) |
| `ctx.F` | `facts.py` |
| `ctx.board`, `ctx.band`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.SiteModel`; `Veil(ctx.board, ...)` sinks an old cluster back into its lot; `board.lit_s(t)`, `board.point(s)`), the caption mask, the engraved payoffs (`items.LabelMark`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(114) + 0.1`) |

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L027_mcdonalds/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L027_mcdonalds/probe_ch.py 2 --extra 101.5,104    # add in-between moments
python3 films/L027_mcdonalds/probe_ch.py 0 --times 95.2,96.0 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L027_mcdonalds/probe_ch.py 7                      # the finale (lines 115-116 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L027_mcdonalds --t0 80 --t1 150 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
```
Scratch tools (stage 1; they may be gone with the machine): `/tmp/claude-0/s/304593061043/scratchpad/L027/tools/`:
`checks.py PROJECT T0 T1 [step] [maxspeed]` (every text at the camera's holds: EDGE 5 % / 7 %, LOW under 74 %, SMALL under
20 px caps at 1080p, OVER overlaps; it does not see PaperTable / Ticket / plate texts), `rule4.py PROJECT first last`
(+ `checks_lib.py`), `strips.py PROJECT OUT t0:t1[:n] ...`, `stills.py PROJECT OUTPREFIX t,t,... [size]`, `frames.py VIDEO
OUT t,t,... [cols] [labels]`, `medium_check.py` (Whisper medium.en, beam 5), `name_test.py` (pronunciation tests),
`make_meta.py` (writes meta.json and measures the description as `pipeline/upload.py` builds it), `set_tail.py`,
`heroes_s1.py`, `heroes_s2.py` (lines 22-51), `heroes_s3.py` (lines 52-90), `make_est.py` (a scratch copy with an estimated timing). Stage 2's stills, its
backups of the stage-1 files and its logs are in `scratchpad/L027/s2/` (`tw.py SIZE 'TEXT'` measures Bebas Neue widths). `scratchpad/L027/make_script.py` + `notes.json`
wrote script.json (do NOT re-run for text: the voice is frozen). Stage 3's stills, logs, backups of the stage-2 files
and `rule5x.py` (rule 5 incl. paper / tags / tickets, digits kept) are in `scratchpad/L027/s3/`.

## Known quirks and traps

- `cond` = Bebas Neue: CAPS ONLY; it HAS "≈ − – · ¢ × ÷"; NO "✓" or "→" (boxes): `items.Check`, `Arrow`.
- skia's `Image.toarray()` is BGRA by default; textures here are built from numpy with `kRGBA_8888_ColorType`.
- skia-python `Path` has no `makeOffset`: translate the canvas instead. `_tile` clips to its rect (a texture tile drawn
  without a clip spills over the neighbours).
- `Land` / `Num(spin_from=...)` shows ? figures from `spin_from` until the word: a lot can be laid out on arrival.
- `LitTxt`'s dim colour (`DIMTXT`) reads as laid out; a tease that must be INVISIBLE before its word should be a plain
  `Txt` with `t_in` on the word.
- In cabinet view blocks behind other blocks are hidden: a `BlockField` (rows receding) hides its back rows; use
  `BlockWall` (stacked rows, every block countable) when the count matters.
- The SiteModel's town is deterministic (`_make_fillers`); the restaurant models carry no logo.
- Kit `Txt` takes no `sfx=`.

## Remaining checklist

- [x] Stage 1: facts, script (lint clean), the voice (built, checked with medium.en, FROZEN), meta.json, photos.json +
      assets, LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py), chapter 1 built, probed, stripped, 720p draft with
      its frames (25 Dec 2026).
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json`
      and `fonts/` with the film as soon as possible (the owner's job: this stage does not commit or push).
- [x] Stage 2: chapters 2 and 3 (`chapters/ch02.py`, `ch03.py`), probed, stripped (incl. the turns 1->2, 2->3, 3->4), 720p
      drafts with their frames; hero / typed of lines 22-51; photos.json (P04, R1b); STATE.md updated (25 Dec 2026).
- [x] Stage 3: chapters 4 and 5 (`chapters/ch04.py`, `ch05.py`), probed, stripped (incl. the turns 3->4, 4->5, 5->6), 720p
      drafts with their frames; hero / typed of lines 52-90; photos.json R2 (the term sheet); STATE.md updated (25 Dec 2026).
- [x] Stage 4: chapter 6, `chapters/finale.py`, continuity and sound passes (effects: `make_sfx.py` with the word guard, score:
      `make_score.py`), full 1080p render and review, captions (`burn_captions_end.py`), `credits.md`, `meta.json` (`thumb_t` 11.2, the
      description: 4,628 bytes as uploaded), `tools/film_spec.py` (25 Dec 2026).
