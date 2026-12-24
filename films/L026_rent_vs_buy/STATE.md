# L026_rent_vs_buy: build state (read this first, then LAYOUT.md)

Long cinematic film, 1920x1080, **7:34.5 (454.47 s)**, 108 lines, 1,348 spoken words, 6 takes. "Rent vs Buy a Home: The Full
Math Nobody Shows You". Airs Mon 4 Jan 2027, 23:30 IST. Remake of `L009_rent_vs_buy` (owner order: OLD RESEARCH ONLY; no new
research). Built in 4 stages by separate agents (stage 1: 24 Dec 2026).
**STATE: FINISHED (stage 4, 24 Dec 2026).** All six chapters and the finale are built, the sound is mixed (THE QUILT's own
synthesised effects: thread pulls, button clicks, scissor snips, a thimble tap, pins, dial clicks, felt pops, cloth swishes,
guarded so no effect sits under a word; a quiet felt-piano waltz in 3/4), the full 1080p film is rendered, captioned and
reviewed, and the pipeline files are written (`pipeline/specs/L026_rent_vs_buy.json`, `output/L026_rent_vs_buy.mp4`,
`_thumb.png`, `_chapters.txt`). Read "Done (stage 4)" for chapter 6, the finale, the sound, the render and how to rebuild
them. Nothing is uploaded, scheduled, committed or pushed (upload is the owner's pipeline's job; it airs Mon 4 Jan 2027,
23:30 IST). Earlier: stage 1 (facts, script, voice (**FINAL, frozen**), metadata, photos, layout, the scaffold and chapter
1), stage 2 (chapters 2-3, the hook's loop), stage 3 (chapters 4-5). Still to do by the owner: commit the voice
(`audio/takes/*.wav` etc.) and `fonts/` (see the checklist).

Models for structure and quality: `films/L025_credit_cards_business/`, `films/L024_inflation/`, `films/L023_netflix_blockbuster/`
(finished; the same 4-stage plan, the same `ctx` pattern, turns and end-screen method). This film must NOT look like them: it
is **THE QUILT UNDER THE LAMP: one heirloom patchwork quilt seen from above on dark floorboards, lit by one warm lamp; the
stations are plain cream MUSLIN BLOCKS pieced into it, one ROW of six per chapter (odd rows left -> right, even rows right ->
left, like a sewing line); the path through the film is ONE MARIGOLD THREAD, a chalk line ahead of the camera, sewn in
running stitches behind it with a needle leading; ONE accent, MARIGOLD (the thread)**. The two households have their own
fabric: **THE RENTER = INDIGO, THE BUYER = TERRACOTTA**. Second motif: **ONE BUTTON = $1,000** (sewing buttons; a MISSING
button, an empty ring with four thread holes, = money gone for good). Years and payments are **stitches**
(`StitchRun`: one stitch = one year), monthly amounts are **fabric strips** on one scale (`Strip`), the households are quilt
**house blocks** (`House`). See LAYOUT.md.

## Done (stage 4, 24 Dec 2026): chapter 6, the finale, continuity, sound, render, thumbnail, pipeline files

### What chapter 6 contains (`chapters/ch06.py`, row 6, travelled LEFT: 6A at x = 27,000 ... 6F at x = 0; read its docstring)
- The eight closing lines are split over two stations (the five questions on E, 99-104; what the math leaves out on F, 105-106)
  and the cities share C with Zillow's national estimate (one source, one tape): A 86-87, B 88-90, C 91-94, D 95-98, E 99-104,
  F 105-106 (9.7 / 11.9 / 20.8 / 18.2 / 22.9 / 6.6 s).
- A (86-87), laid out at `L(86) − 0.6`: THE BIGGEST NUMBER (1A's tease, paid off at once: lit as the station arrives, a dashed
  marigold loop round it; FROM THE START: 5 YEARS OR 20? top right); PRICE ÷ (RENT × 12) lit word by word ("price", "divided",
  "year"); $421,900 on "four", $26,916 on "twenty-seven", 15.7 on "fifteen" (a ping) + PRICE-TO-RENT RATIO (typed only after
  line 86, rule 5); below, the price as one terracotta strip and 15.7 indigo patches of a year's rent sewn under it from "over"
  (one scale, × 15.7 at its end).
- B (88-90): SAME RENT · $2,243 A MONTH · ANOTHER PRICE: five rows (a house block, RATIO, THE PRICE, 30 chalk year stitches on
  one scale, the break-even) laid out dim; 15.7 × $421,900 (this example) sewn on "same" to ≈ 20 YEARS · THIS EXAMPLE in a
  dashed loop (frame 0's picture again); 12 × $322,992 on "twelve" (≈ 5 YEARS on "five"), 10 × $269,160 on "ten" (≈ 3 on
  "three"), 14 × $376,824 on "fourteen" (≈ 10 on "ten"), 18 × $484,488 on "eighteen": all 30 stitches sew in grey, NOT WITHIN
  30 YEARS on "thirty" (`F.RATIO_ROWS`, the old spec's `SENS_RATIO` runs).
- C (91-94): BREAK-EVEN ON ONE TAPE · ZILLOW · RENT OR BUY · JUN 4, 2026: a tape measure of years (0-30, a 30+ end); pins
  (`items.Pin`) drop on the words, ABOVE the tape Zillow's estimates (THE U.S. ≈ 6 YEARS on "six", ITS ASSUMPTIONS ARE NOT GIVEN
  on "assumptions"; COLUMBUS, OH 4.1 YEARS on "four"; SAN DIEGO 23.3 YEARS on "twenty-three"; SAN FRANCISCO · SAN JOSE / AND NEW
  ORLEANS: NEVER on "never"), BELOW it this film's model (THIS FILM'S EXAMPLE ≈ 20 AT $421,900, NAR'S MEDIAN on "spread"; AT
  $364,812, ZILLOW'S VALUE on "lower", ≈ 9 YEARS on "nine"); note: $364,812 = ZILLOW HOME VALUE INDEX · OCT 2026 · INCLUDES
  CONDOS; THE CITIES: ZILLOW'S METRO ESTIMATES, SAME RELEASE.
- D (95-98): OTHER DIALS · BREAK-EVEN IF ONE CHANGES · THIS FILM'S MODEL: three sewing-machine dials (`items.Dial`; a chalk
  marker at this film's setting, the pointer turns and the centre value SWAPS on the word): MORTGAGE RATE 7.28% -> 6% on "six",
  ≈ 9 YEARS on "nine"; HOME PRICES +3% -> +2% on "two", ≈ 30 YEARS on "thirty" (+4%: ≈ 10 YEARS); INVESTMENTS 6% -> 7% on
  "seven", RENTER AHEAD on "ahead" (IN ALL 30 YEARS; 5%: ≈ 14 YEARS) (`F.DIAL_SET`, `F.DIAL_BE_S`: the old spec's runs); the
  range: 30 year stitches sewn on "From", a bracket from ≈ 3 YEARS ("three") to 30+ YEARS ("thirty"); a terracotta house at
  the short end (BUYING, lit on "buying") and an indigo one at the long end (RENTING, on "renting"); EITHER CAN WIN · THE
  NUMBERS DECIDE on "math". The "throwing money away" quote is not typed.
- E (99-104): FIVE QUESTIONS · GENERAL, NOT ADVICE: a big linen sampler, five rows laid out dim; the numerals light in turn on
  "five"; each row's ring is sewn and its question lit on its line (`F.QUESTIONS`: the old spec's `CHECKS` re-worded so the
  screen never types the voice's words): 1 HOW LONG YOU STAY, 42.9 indigo buttons on "five" (5B's lead), −$43K on
  "forty-three" (THE BUYER, SOLD IN YEAR 5); 2 PRICE ÷ A YEAR'S RENT, LOCALLY, A's strip and patches small, 15.7 HERE on
  "ratio"; 3 THE WHOLE COST, EACH MONTH, 3E's five grey pieces sewn one per word ("interest", "tax", "insurance", "repairs",
  "earn"), = $3,406 GONE A MONTH · YEAR ONE; 4 THE FEES, IN AND OUT, two door blocks IN 3% on "buy" and OUT 6% on "sell", =
  $42K IF SOLD IN YEAR 5; 5 RENTING? INVEST THE GAP, indigo buttons drop into a pocket from "invest", ONLY IF INVESTED on
  "really". Note: THE OLD QUESTIONS, ASKED OF THIS EXAMPLE · NO LENDER, AGENT OR PRODUCT IS RECOMMENDED.
- F (105-106): NOT IN THE NUMBERS: P07 (row houses) with a terracotta house block: OWNING on "Owning", STABILITY on
  "stability", CONTROL on "control"; P06 (an apartment building) with an indigo house: RENTING, FLEXIBILITY, a marigold patch
  sewn onto its roof on "new" and NO ROOF BILLS on "roof"; the arrow out LEFT. Last key `E(106) − 0.15`.

### The finale (`chapters/finale.py`, from E(106) = 435.67 to the last frame at 454.47)
- The turn onto U6 as in every turn: `finale.py` moves U6's embroidery (and its Tack and shakes) from `ctx.t_final` to
  E(106) + 0.30; the camera holds the label 436.22-436.77 (zoom 0.62-0.63, leaning toward the quilt's centre): VI · IT DEPENDS
  / PRICE ÷ RENT · HOW LONG YOU STAY / AND INVESTING THE GAP.
- The lift-off 436.77 -> 438.42 (= L(107) − 0.45): ONE zoom about a fixed point (16 keys, smoothstep in log zoom) to the whole
  quilt at `ctx.Z_END` 0.0394, its centre at 30.5 % / 37 % (6.5-54.5 % across, 18-56 % down).
- Line 107: on "math" a glow of marigold light runs the whole thread J1 -> U6 in 2.4 s with a needle at its head
  (`items.ThreadRun`) and leaves the thread lit (a marigold line 190 world px wide, visible from far away); on "life" block 1B
  (the two households on one street) glows (`items.BlockGlow`).
- Line 108: on "numbers" 1B's glow goes out and 6A (the ratio) and 6E (the five questions) glow.
- After the last word (E(108) + 0.25 = 445.56): a closing line under the quilt, 28 px caps at 1080p, left-aligned with the
  quilt: AN EXAMPLE, NOT ADVICE (cream) / YOUR CITY, YOUR STAY, YOUR NUMBERS (marigold), at 65.5 % and 71 % of the height,
  6.5-35 % across (rule 5: not "run your own numbers"; it appears after line 108).
- The hold: a 1.2 % push-in about the quilt's centre to the end; `film.fade_out` 0.6. Asserted: the quilt's right edge, every
  glow and the thread stay left of 56-57 %; the closing lines end left of 57 %.

### Continuity pass
- Frame 0 / the thumbnail: chapter 1 A unchanged (stage 1's tight hold at zoom 0.975, nearly still to 12.9 s). The hook spans the
  whole block's width (the question at the left content edge, the ≈ YEARS labels at the right one), so a tighter camera would cut
  it: frame 0's framing stays. `meta.json` `thumb_t` = **9.6** (checked on the render: 5 YEARS / OR 20? and both prices on,
  both stitch runs sewn (the 5 finish at 8.9 s), both ≈ YEARS labels lit, no loop or tease yet, the camera at rest).
- The hook's thread loop (12.5-17.5 s, stage 2's rounded loop) is in the full render for the first time: checked on frames
  12.6, 13.2, 15.0, 16.6, 17.4 s of `out/final.mp4` (the loop clears every label; the sources row lights on "sourced").
- The turns 5 -> 6 (U5, J6, 6A laid out at L(86) − 0.6, not in the J6 hold) and 6 -> the finale (6F, U6) checked on the render.
- `scratchpad/L026/tools/checks.py films/L026_rent_vs_buy 341 437 0.2`: 0 findings in chapter 6's holds (nothing within 5 % / 7 %
  of an edge, nothing readable under the 74 % line, no overlaps, no text under 20 px caps; the smallest are the 84-size notes,
  26 px). In the end screen it lists only the far-away quilt's own labels (1-2 px, not meant to be read); the closing lines are 28
  px caps at 65.5 % / 71 %. `rule4.py ... 86 108`: nothing (it caught 6B's "× A YEAR'S RENT" header during line 89: now RATIO).
  `make_beats.py`: 0 warnings (hero / typed of lines 86-108 rewritten to what is built; text / spoken / gap_after / id asserted
  unchanged by `scratchpad/L026/s4/heroes_s4.py`).

### Sound pass
- Effects (`finale._sound` builds the whole cue list; `render.py --cues` writes `sfx_cues.json`; `make_sfx.py` synthesises THE
  QUILT's own sounds and writes `audio/sfx.wav` + `sfx_cues_final.json`): **173 cues, 0.38 a second** (thread 40, felt 42, swish
  47, buttons 16, snip 10, thimble 7, pin 6, dial 3, riser 1, shimmer 1). The items' cues are re-voiced by kind: a StitchRun /
  SewnCurve / Bracket sewing = a soft **thread** pull (airy, 3.5-9 kHz, a tiny tug); buttons sewn onto a grid or dropped into a
  pocket = a short run of **button** clicks (horn, 3.4-4.4 kHz); buttons going missing and patches cut out of a door (4A) = a
  dressmaker's **scissor snip** (two metallic snips, 4.5-7 kHz); the U labels' embroidery = a **thimble** tap (a bright tink over a
  soft wooden knock; LabelMark's and Tack's stamps merged into one); a pin dropped into 6C's tape = a **pin** tick; a 6D dial
  turning = four ratchet **dial** clicks; a label / house / J numeral lit = a soft **felt** pop (low, muffled); camera glides = a
  soft cloth **swish**; Piece slides = a low **cloth** slide, dropped wherever a word falls on it. Chalk rings laid out are
  silent. Restrained: no two hits of a kind within 0.18 s (felt pops 0.35 s), swishes <= 0.16 under words (else 0.3), texture
  sounds halved while the narrator speaks. The finale: a thread drawn as the camera lifts off, a soft riser (0.16) into the whole
  quilt, a soft run of high glints (shimmer) as the light runs the thread, felt pops as 1B and 6A / 6E glow, a last thimble tap
  as the closing line appears. No boom, no whoosh-heavy moves.
- **The voice always wins (`make_sfx.py`'s guard, L025's method)**: every spoken word vs the effects as mixed plus the ducked
  score of the last mix, in the voice's 1-4 kHz band; cues under any word with less than 8 dB of margin are turned down (3 cues).
- Score (`make_score.py`): a homely felt-piano waltz (3/4 at 66 a minute, F major; a low root on beat 1, a soft two-note chord on
  beats 2 and 3, a held melody note every other bar; stretched partials with a muted attack; nothing above 2.6 kHz: no partial past
  it and a gentle low-pass; a 4 dB pre-duck while the narrator speaks so a line's first word never meets it at full level). One
  progression per chapter (I F Dm Bb C · II Dm Bb F C · III Am Dm Bb C · IV Bb F Gm C · V F Am Bb C F Dm Gm C · VI Dm Bb F C Bb C F
  F), swelling in after each chapter's first line and dying away inside the turn (the thimble is heard alone); the finale swells
  under the lift-off, cadences Bb-C-F as the quilt is reached and holds F through the end screen, 5 dB lower once the voice has
  ended. 99 % of its energy is under 1 kHz.
- Mix: `mix_soundtrack.py --project films/L026_rent_vs_buy --music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3
  --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4 --stems` -> **-15.0 LUFS integrated, true peak -1.9 dBTP, LRA 2.5**,
  sample peak 0.80 (no clipping), the ducked score stem -34.2 LUFS (felt, not followed). Per word (scratch
  `tools/word_mask.py`: voice vs effects + score in 1-4 kHz): 1,345 of 1,347 voiced words keep 6 dB or more, 1,337 keep 10 dB;
  under 6 dB only line 8's "nine" (a nasal with almost no 1-4 kHz energy; the voice is 14 dB above the score there overall) and
  line 85's first word "So" (6.0 dB: the score just before the ducker closes); no effect sits within 8 dB of any word. The
  ending: the voice ends at 445.31 s, the score holds the end screen at about -28 dBFS and fades with the picture (-131 dBFS in
  the last 80 ms).
- Whisper **medium.en, beam 5** on the final mix, line by line (scratch `tools/mix_check.py`: each line's span cut from
  `audio/mix.m4a`, the same scoring as `audio/voice_check_medium.json`): mean match **0.991** (the bare voice check: 0.989); 98
  lines >= 0.97 (voice check: 97). Two lines score lower than the voice check: 55 "aging commissions" and 104 "if you rant"; both
  re-heard on the BARE narration cut the same way give the same words (the voice's own reading, as stage 1 found for its 11
  lines), and no effect sits near either word (55: a felt pop 0.9 s after "agent"; 104: nothing near "rent"): the mix hides no
  word. (Stage 1's misheard-but-fine list: 13, 14, 16, 25, 27, 47, 55, 75, 80, 89, 96.)

### Render and review
- Render: `render.py --size 1920x1080 --workers 3` in two sequential halves (0-227 s, 227-454.466 s; video only; scratch
  `scratchpad/L026/render/part.sh`, each started with `nohup setsid`): 1,751 s + 1,606 s (1.3-1.5 frames/s a worker), joined
  losslessly (concat), `audio/mix.m4a` muxed in (stream copy) -> **`out/final.mp4`: 13,634 frames, 454.5 s (7:34.5), 1920x1080,
  30 fps, 1.69 GB, -15.0 LUFS, -1.9 dBTP**. The render halves and chunks deleted.
- Captions: the kit's highlighter, burned by **`burn_captions_end.py`** (new here, L025's method: the skill's burn_captions.py
  imported unchanged plus one patch: caption chunks that start inside the end screen, lines 107-108, are centred under the quilt at
  30.5 % across, asserted inside 4-58 %) -> `out/final_captions.mp4`; `burn_captions.py --srt-only` -> `out/captions.srt` (218
  cues).
- Reviewed on the render (sheets kept in `out/`): `review_sheet24.jpg` (24 evenly spaced frames), `review_ch06_render.jpg` (42
  frames at chapter 6's hit words + 0.15 s and the turn 5 -> 6: every figure lands on its word: 15.7 "fifteen", ≈ 5 "five", ≈ 3
  "three", ≈ 10 "ten", NOT WITHIN 30 YEARS "thirty", ≈ 6 "six", ITS ASSUMPTIONS... "assumptions", $364,812 "lower", ≈ 9 "nine",
  4.1 "four", 23.3 "twenty-three", NEVER "never", the dials on "six" / "two" / "seven", ≈ 9 "nine", ≈ 30 "thirty", RENTER AHEAD
  "ahead", the range on "From" / "three" / "thirty", the houses on "renting" / "buying", EITHER CAN WIN "math", −$43K
  "forty-three", the grey pieces one per word, the doors "buy" / "sell", the buttons "invest", OWNING / RENTING, the roof patch
  "new", the arrow "roof"), `review_finale_render.jpg` (the turn onto U6, the lift-off, the thread run, the glows, the closing
  lines, the fade), `review_captions.jpg` (the captioned film), plus `scratchpad/L026/s4/partA_sheet.jpg` (frame 0, 9.6 s, the
  hook loop at 12.6-17.4 s, the turns I -> II -> III -> IV).
- **End screen, measured** (scratch `tools/endcheck.py` on `out/final.mp4`: the right 40 %, full height, every 0.5 s from 438.466 s
  to the end, 32 frames): plain floorboards only: max luminance 50 (the boards' grain), max channel spread 26, no pixel brighter
  than luma 60. The quilt spans 6.5-54.5 % across, 18-56 % down; the closing lines 6.5-35 % across.

### Thumbnail and pipeline
- `meta.json` `thumb_t` = **9.6** (frame 0's composition at rest, both stitch runs sewn, both ≈ YEARS lit; long films use no
  `thumb_cut`). `output/L026_rent_vs_buy_thumb.png`: 1324 x 745, 1.65 MB (< 2 MB; film_thumb.py shrank it to fit). Looked at full size and at phone sizes (400 / 246 px wide):
  5 YEARS / OR 20? about 10 % of the height a line, the prices about 5 %, ≈ 20 YEARS / ≈ 5 YEARS about 4 %; the question and
  the prices read at 246 px. Its lower fifth is patchwork (the hook spans the block's width, so frame 0 cannot be framed tighter).
- `meta.json` description shortened from 3,029 to 2,810 bytes (the summary's last sentence, "different homes; returns vary",
  shorter source titles) and a NOT AFFILIATED line added ("Not affiliated with NAR, Zillow, Freddie Mac or any company named; no
  lender, agent or product is recommended"); kept: every source with its date (URLs for 9), the dates paragraph, the assumptions,
  "illustrations drawn for this video, not recreations of documents", "For education only. Not financial advice." As
  `pipeline/upload.py` `build_body(spec, chapters=<chapters.txt>, privacy="private", publish_at=...)` builds it (the 12 chapters
  + all 7 photo credits at the fullest level with the license links, the AI line, the subscribe line, 4 hashtags): **4,667
  bytes** (target 4,700, limit 5,000). `end_screen.note` and `thumbnail.note` updated.
- `photos.json`: P02 (the Texas street, never used) removed so it is not credited (its asset stays in `assets/photos/`); recreation
  R3 (stage 4's drawings) added, R0b / R0c "where" extended. Photos used: P01, P03, P04, P05, P06, P07, P08 (all CC BY 2.0).
  `credits.md` written (the photos, R0-R3, the synthesised sound and voice, the fonts).
- `python3 tools/film_spec.py films/L026_rent_vs_buy` -> `pipeline/specs/L026_rent_vs_buy.json` (title 50 characters, 115 scenes =
  108 lines + 7 photos), `output/L026_rent_vs_buy.mp4` (re-encoded crf 21 from the captioned master: 706 MB, 454.5 s, 1920x1080,
  12.4 Mb/s, 13,634 frames), `output/L026_rent_vs_buy_thumb.png`,
  `output/L026_rent_vs_buy_chapters.txt`: 12 chapters, the first at 0:00, the shortest 18 s: 0:00 5 years or 20? · 0:18 Two homes,
  one street · 0:44 The loan and day one's cash · 1:21 The real monthly cost of owning · 2:23 Interest vs principal: gone or kept ·
  3:09 Will price growth close the gap? · 3:37 The fees to buy and to sell · 4:14 The rules of the race · 4:48 30 years, year by
  year · 5:43 The price-to-rent ratio · 6:05 Zillow's break-even by city · 6:45 Five questions before you buy.
- Disk: the render halves, chunks, caption chunks, the 720p drafts `out/draft_ch0*.mp4` and the score stem (`audio/mix_music.wav`)
  deleted; kept `out/final.mp4` (the clean master, the thumbnail's source), `out/final_captions.mp4`, `out/captions.srt`, the
  contact sheets, the strips, the draft frame sheets and `out/review_*.jpg`.

### Unsure (stage 4)
- Judged without playback (none possible here): the score and the effects by measurement only (levels, the voice band per word,
  Whisper on the mix). The quilt's sounds (thread, button, snip, thimble, pin, dial, felt, swish) and the felt-piano waltz are new
  syntheses, kept soft (effects 0.08-0.42 before the -8 dB bus; the score stem -34 LUFS).
- 6B's prices ($269,160, $376,824, $484,488) are 10 / 14 / 18 × the year's rent (`F.RATIO_ROWS`, asserted against the old spec's
  `SENS_RATIO` runs); the voice names only the multiples. 6C pins Zillow's estimates and this model's on one tape (above / below,
  labelled ABOVE: ZILLOW / BELOW: THIS FILM, ITS ASSUMPTIONS ARE NOT GIVEN): the two are different models, shown apart.
- 6D's dial faces are drawings (ticks only, no scale numbers); the settings are the old spec's sensitivity runs. RENTER AHEAD /
  IN ALL 30 YEARS is the 7 % run (asserted: the renter ahead in every year 1-30). The range 3 -> 30+ is the chapter's spread
  (10 × a year's rent -> 3; 18 × and 7 % -> never within 30). EITHER CAN WIN · THE NUMBERS DECIDE paraphrases line 98's point
  without typing the quote.
- 6E's five questions are the old spec's CHECKS re-worded (rule 5); question 1's −$43K is the buyer behind if sold in year 5 (=
  the renter's lead, 5B's 42.9 indigo buttons). 6F pairs owning with row houses (P07) and renting with an apartment building
  (P06), both labelled ILLUSTRATIVE.
- The end screen is calm: the whole quilt is small (6.5-54.5 % across); its life is the thread run, the three glows and the
  closing lines. The lit thread is about 4 px wide at 1080p.
- Line 104's "rent" is heard "rant" by medium.en on the bare voice too (the take's own vowel; not re-voiced: the voice is FINAL).

### Added in stage 4
- `chapters/ch06.py`, `chapters/finale.py` (with `_sound`, the film's final cue list), `make_sfx.py` (THE QUILT's sounds and the
  word guard), `make_score.py` (the felt-piano waltz), `burn_captions_end.py`, `credits.md`, `sfx_cues.json` /
  `sfx_cues_final.json`.
- `items.py` (docstring): `Pin`, `Dial`, `ThreadRun`, `BlockGlow`.
- `facts.py` stage-4 block (all asserted; `python3 facts.py` passes): `YEAR_RENT`, `RATIO_PATCHES`, `RATIO_FORMULA`,
  `RATIO_ROWS`, `ZILLOW_PLACES`, `ZHVI_K`, `DIAL_SET`, `DIAL_BE_S`, `RANGE_LO` / `RANGE_LO_S` / `RANGE_HI_S`, `QUESTIONS`,
  `Q1_S`. The verbatim block is untouched.
- `script.json`: `hero` / `typed` of lines 86-108 (text / spoken / gap_after / id / takes / fact_notes asserted unchanged);
  `beats.md` re-made (0 warnings). `LAYOUT.md`: ch6 and the finale marked built, the photo table, R3. `photos.json`: R3, P02 out.
  `meta.json`: description, notes (`thumb_t` stays 9.6).

### Rebuild (stage 4's commands)
```bash
cd /home/user/money-channel
P=films/L026_rent_vs_buy; S=.claude/skills/cinematic-film/scripts
python3 $S/render.py --project $P --cues                       # sfx_cues.json (finale._sound builds the list)
python3 $P/make_score.py                                       # audio/score.wav
rm -f $P/audio/sfx.wav                                         # the first mix: voice + score only, for the guard's stem
python3 $S/mix_soundtrack.py --project $P --music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 \
    --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4 --stems
python3 $P/make_sfx.py                                         # audio/sfx.wav (+ the word guard -> sfx_cues_final.json)
python3 $S/mix_soundtrack.py --project $P --music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 \
    --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4             # audio/mix.m4a
python3 $S/render.py --project $P --size 1920x1080 --t0 0 --t1 227 --workers 3 --out <scratch>/part_A.mp4      # ~29 min
python3 $S/render.py --project $P --size 1920x1080 --t0 227 --t1 454.466 --workers 3 --out <scratch>/part_B.mp4 # ~27 min
# join part_A + part_B (ffmpeg concat, -c:v copy) and mux audio/mix.m4a (-c:a copy) -> out/final.mp4
python3 $P/burn_captions_end.py --project $P --video out/final.mp4 --audio audio/mix.m4a --style highlighter \
    --out out/final_captions.mp4 --workers 3                                                                       # ~16 min
python3 $S/burn_captions.py --project $P --srt-only --out out/captions.srt
python3 tools/film_spec.py $P
```
(`tools/film_build.sh ... final` would drop this film's sounds, the score and the end-screen caption placement.)

## Done (stage 1, 24 Dec 2026)

- `facts.py`: a DATING / ASSUMPTIONS header, the old spec's docstring (every source comment [NAR] ... [IRS] and its assumptions)
  and lines 31-176 of `pipeline/specs/L009_rent_vs_buy.py` copied VERBATIM between the two `====` markers (constants, `model()`
  and `breakeven()` unchanged, the base case, every assert, the sensitivity runs and their asserts, the two summary prints);
  then the old spec's factual hook assert and its `SOURCES` list; below them the film-only block (all asserted): `USD()` /
  `K()` / `PCT()` formatters, the unit (`BUTTON`, `UNIT`, `buttons()`, `CASH_BTN` 97.04 = `DOWN_BTN` 84.38 + `CLOSE_BTN` 12.66),
  the dated source labels (`SRC_*`, `D_FM`, `MODEL_NOTE`), `ASSUME` (the screen's assumption labels), every on-screen string
  per chapter (ch1: `HOOK_Q`, `HOOK_KICK`, `BE_LOW` 5 / `BE_BASE` 21 (the lines cross between 20 and 21: "about twenty"),
  `PRICE_LOW_S` $322,992 (= 12 × 12 × $2,243, breakeven 5), `PRICE_S`, `RENT_S`, `RENT_YOY_S`, `PRICE_YOY_S`, `DOWN_S` $84,380,
  `LOAN_S` $337,520, `RATE_S` 7.28%, `RATE_YR_AGO_S` 6.26%, `CLOSE_S` $12,657, `CLOSE_RANGE_S` 2%–5%, `CASH_S` $97,037 /
  `CASH_K` $97K; ch2: `PMT_S` $2,309, `TAX_M_S` $316, `INS_M_S` $214, `MAINT_M_S` $352, `OWN_M_S` $3,191, `GAP_M_S` $948, `BILL`,
  `GAP_Y_S` $11,376; ch3: `PAID_Y1_S` $27,712, `INT_Y1_S` $24,465, `PRIN_Y1_S` $3,248, `PRIN_SHARE_S` ≈ 12%, `amort()` / `AMORT`
  (the same loan month by month; sums asserted against the old spec's year-one figures), `CROSS_MONTH` 247 / `CROSS_YEAR_S` YEAR
  21, `LOST_S` $5,822, `GONE_M_S` $3,406, `NET_GONE_M_S` $2,351, `APPREC_S` $12,657, `APPREC_M_S` $1,055; ch4: `COMMISSION_S`
  5.46%, `VALUE_5_S` $489K, `SELL_5_S` $29K, `FEES_5_S` $42K, `CLOSE_K` $13K; ch5: `NW` (buyer, renter by year), `GAP5_S` $43K,
  `GAP10_S` $41K, `GAP30_S` $126K, `CROSS_S`, `Y_SINGLE_S` YEAR 19, `BE_SINGLE_S` YEAR 22, `NW30_B_S` $1.03M, `NW30_R_K` $908K,
  `NW0_B_K` $59K / `NW0_R_K` $97K; ch6: `RATIO_V` 15.7, `YEAR_RENT_S` $26,916, `SENS_S`, `ZILLOW_S`, `ZHVI_S` $364,812,
  `BE_ZHVI_S` ≈ 9 YEARS, `DIALS`, `CHECKS` (the old spec's five questions)), the J titles `CHAPTERS`, the U payoffs `PAYOFF`,
  `DISCLAIMER`. `python3 films/L026_rent_vs_buy/facts.py` re-runs every assert (all pass; it prints the old spec's two lines).
- `script.json`: 108 lines in 6 takes (= the 6 chapters; lines 107-108 are the finale, inside take 6), `text` / `spoken` /
  `hero` / `typed` / `gap_after`, and 26 `fact_notes` (the remake statement, the old spec's 10 source comments and its
  assumptions verbatim, the sources, the DATING rule, the arithmetic of every figure per chapter, the voice's rounding,
  fairness, what was cut, the story, the pronunciation tests, the world). Lint: 0 warnings; `beats.md` is timed (7:34.5).
  Generated by `scratchpad/L026/make_script.py` + `notes.json` (scratch; do not regenerate text: the voice is frozen). Lines
  1-20 `hero` / `typed` describe what chapter 1 shows; lines 21-108 carry stage 1's plan (LAYOUT.md).
  Story (two households on one street, 30 years): the hook (buying can take 5 years to beat renting, or 20: same rent, the
  median price vs a cheaper one; "most buyers never check the biggest one" = the tease for chapter VI; every number sourced
  and dated); I two households, the house ($421,900, NAR, October), the rent ($2,243, Zillow), not the same homes but a fair
  match, 20% down, the loan, 7.28% (Freddie Mac, Nov 19; 6.26% a year earlier), closing costs (Redfin 2-5%, 3% assumed), day
  one: $97K (the buyer's into the house and fees; the renter invests it); II the monthly bill ($2,309 + $316 + $214 + $352 =
  $3,191 vs $2,243: $948 more, $11,376 a year; "part of that payment isn't a cost at all"); III gone or kept (interest vs
  principal, year one $27,700 / $24,500 / $3,200, principal overtakes interest only in year 21, unrecoverable costs, the lost
  return $5,800, $3,400 a month gone vs $2,243, growth 3% assumed vs +0.4% actual, $2,350 vs $2,243: close; "two big fees");
  IV in and out (5.46% commissions, 6% assumed, sell in year 5: $489K, $29K + $13K = $42K; how the buyer catches up; fees come
  first) and the rules (invest the difference at 6%, +3% a year, 15% tax, 6% to sell, the married couple's exclusion, a
  single owner passes it in year 19 and breaks even a year later); V the race (the renter ahead $43K at 5, $41K at 10, the lines
  cross around year 20, the buyer +$126K at 30: $1.03M vs $908K; only if the renter invests; a mortgage forces you to save);
  VI one number (price-to-rent 15.7; 12× -> 5, 10× -> 3, 14× -> 10, 18× never within 30; Zillow ~6 years nationally on
  unpublished assumptions; at its $364,812 value this model gives ~9; Columbus ~4, San Diego 23+, San Francisco and San Jose
  never; the other dials; "anyone who says renting is throwing money away, or that buying is always a trap, is skipping the
  math"; five questions; stability and control vs flexibility and no roof bills); finale: "Rent versus buy isn't a moral
  question. It's a math question, and a life question. Run your own numbers before you sign anything." Cut from the old
  video: the "Chapter n." lines, every "we / our" (the narrator says "this example", "this model"), the subscribe line,
  renters insurance as a spoken item (still in the description), the old flywheel card. Re-ordered: the rules close chapter IV
  so chapter V is the race itself; the checklist closes chapter VI.
- Voice: **Chatterbox** (`films/_kit/voice.json`), lead 0.4 s, tail **9.151 s** (`meta.json`; it makes the end screen exactly
  the last 16.0 s from `L(107) − 0.4`), one take per chapter, chapter pauses **2.4 s** (`gap_after` of lines 20, 35, 53, 71,
  85: the turn), line 106's `gap_after` **3.2 s** (the finale's lift-off), a few beats breathe (line 1 0.5, 3 0.6, 4 0.7, 5 0.8,
  11 0.6). `audio/takes/*.wav` (COMMIT them: Chatterbox is not deterministic across machines; a line's seed is 1000 x id),
  `audio/narration.m4a`, `audio/timing.json`, `audio/words.json` (measured word times, newer than timing.json),
  `audio/voice_check.json` (all 108 lines, small.en: lines 1-85 from the first full build, 86-108 from the re-voice of take 6,
  merged) and `audio/voice_check_medium.json` (all 108 lines re-heard with **Whisper medium.en, beam 5**; 86-108 from the
  re-voiced take). Speech 383.3 s + pauses, lead and tail; total **454.47 s (7:34.5)**. Pronunciation test before the build
  (Chatterbox + Whisper small.en and medium.en, `scratchpad/L026/tools/name_test.py`): "Zillow", "Zillow's", "Freddie Mac's",
  "PMI" (and "P M I"), "the National Association of Realtors", "NAR", "Columbus, Ohio", "San Diego", "NerdWallet", "Redfin",
  "Clever Real Estate" all heard right; "Attom" was heard "Adam", "ATTOM" is heard "ATOM" (the company's own pronunciation):
  the spoken text uses "ATTOM"; "principal" is heard "principal" by medium.en (small.en sometimes writes the homophone
  "principle": the same sound; the lines say "principal plus interest" / "pays down the loan" around it). First build: small.en
  found 11 lines under 0.97, all re-heard with medium.en beam 5: one really misheard, line 86 "That number is the price-to-rent
  ratio" (the take's first word heard "Dot" by both models); re-worded to "One number: the price-to-rent ratio. The price,
  divided by a full year of rent." and take 6 re-voiced (`--only T06_change_one_number`; the other 22 lines came out identical:
  same seeds, same machine), then re-split (`KEEP_TAKES=1`). Final (medium.en beam 5, all 108): 97 lines ≥ 0.97; the 11 below
  are number formatting or the same sound (13 "$337,500", 14 "Freddie Macs ... 19th", 16 "2-5%", 25 "ATOM", 27 "U.S. ... 2026",
  55 "5.5%", 75 "a head" = ahead, 89 "breakeven", 96 "Price is growing" = "Prices growing", 80 "and a buyer pulls ahead"
  (article), 47 "The renter's rent has gone too" (= "is gone", a contraction): nothing is really misheard. `split_takes` flags
  one line, 71 "Now, the race, year by year." (a slow, deliberate read; its cut is right: medium.en hears it word for word).
  **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice`
  (except with `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move. (`hero` /
  `typed` may be edited; then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project
  films/L026_rent_vs_buy`.) The re-voice's log is `scratchpad/L026/revoice6.log`; `audio/chatterbox.log` is the first build's.
- `meta.json`: title (50 chars, the old spec's: no clearly better one), description **3,029 bytes before credits and chapters**
  (summary, the dates of every figure, the assumptions in brief, "drawings (illustrations, not recreations of documents)", no
  lender / agent / product recommended, 10 sources with dates (URLs for 9; ZHVI by name), "For education only. Not financial
  advice.", 5 hashtags). As `pipeline/upload.py` `build_body` builds it with ALL 8 photos credited at the fullest level and
  the 12 chapters: **4,678 bytes** (limit 5,000; unused photos drop out and free room). Tags and localizations (es, pt, hi, id,
  de, fr) = the old spec's; `sources` (the old spec's 11), `disclaimer`, the old thumbnail block (its text and its photo, the
  for-sale sign; the real thumbnail is the hook frame, `thumb_t` 9.6 for now (5 YEARS / OR 20?, both stitch runs sewn, both
  ≈ YEARS labels lit, the camera nearly still); stage 4 decides), `pillar` **financing_traps** (the old spec's pillar in
  `pipeline/remake_queue.json`; the brief called it "smart financing"), `remake_of`, YouTube chapters as `{"title", "line"}`:
  5 years or 20? (1) · Two homes, one street (6) · The loan and day one's cash (12) · The real monthly cost of owning (21) ·
  Interest vs principal: gone or kept (36) · Will price growth close the gap? (48) · The fees to buy and to sell (54) · The
  rules of the race (64) · 30 years, year by year (72) · The price-to-rent ratio (86) · Zillow's break-even by city (91) ·
  Five questions before you buy (99) (0:00, 0:18, 0:44, 1:21, 2:23, 3:09, 3:37, 4:14, 4:48, 5:43, 6:05, 6:45: the shortest is
  22 s); `end_screen` {start 438.466, end 454.466, after line 106} (16.0 s; lines 107-108 are spoken under it).
- `photos.json` + `assets/`: 8 credited photos from `assets/photos/` (all CC BY 2.0; none fetched: Openverse searches for
  Columbus / San Diego skylines timed out on 429s, and the library had what the story needs), graded `natural`: P01 a brick
  single-family house (LincolnSquareInsider), P02 a street of single-family homes, Cedar Park TX (rutlo), P03 house keys on
  dollar bills (Images_of_Money), P04 single-family homes in snow, Hartford VT (NNECAPA), P05 a FOR SALE sign, cropped so no
  agency name shows (Diana Parkhouse), P06 a brick apartment building (Jason Pratt), P07 row houses, Logan Circle DC (Elvert
  Barnes), P08 US $100 bills (Ervins Strauhmanis). Only P01 and P03 are used so far (unused photos drop out of the credits).
  Recreations R0 (the quilt and its blocks / labels / thread), R0b (the buttons), R0c (house blocks, fabric strips, stitch runs,
  the tape measure); no document is recreated. Table in LAYOUT.md.
- `LAYOUT.md`: look, world, metaphor, accent, the households' fabrics, the button unit, geometry (rows, label columns, the
  thread), the chapter table, the camera path and the turn, a station plan for chapters 2-6, the finale and end screen, the
  photo table.
- `scene.py` (scaffold: the look, the board, the caption mask, the U label payoffs (`LabelMark` + `Tack`) and J numerals
  (`LabelLit`), the turns, placeholders, the placeholder finale with the end-screen composition), `items.py` (this film's
  items; docstring lists them), `probe_ch.py` (contact sheet per chapter; `L026_PROJECT=<dir>` probes a scratch copy),
  `fonts/` (Bebas Neue cond, Liberation Serif, Homemade Apple; LICENSES.txt; copied from L025).
- **Chapter 1 complete**: `chapters/ch01.py`, lines 1-20. See below.

### What chapter 1 contains (`chapters/ch01.py`, row 1, travelled RIGHT, stations 1A..1F at x = 0 ... 27,000; read its docstring)

- A (lines 1-5), **frame 0**: 5 YEARS / OR 20? (330; OR 20? marigold), UNTIL BUYING BEATS RENTING, SAME RENT $2,243 · SAME RATE
  7.28% (left); two terracotta house blocks with $421,900 MEDIAN PRICE · OCT 2026 and $322,992 12 × A YEAR'S RENT, each over
  a chalked run of year stitches on one scale (20 and 5; ONE STITCH = ONE YEAR) and a faint ≈ 20 YEARS / ≈ 5 YEARS (right);
  the sources row and EVERY FIGURE CARRIES ITS DATE · THIS FILM'S MODEL · ASSUMPTIONS ON SCREEN · AN EXAMPLE, NOT A FORECAST
  (bottom). All on screen at t = 0 (`fade_in` 0), the camera nearly still at zoom 0.975 (the thumbnail frame). On "twenty"
  (6.22 s) the 20 stitches sew in with a needle leading and ≈ 20 YEARS lights; on "five" (8.62) the 5; on "biggest" (12.56)
  a marigold thread loop round both prices and THE BIGGEST NUMBER · CHAPTER VI (the tease); on "sourced" (16.36) the sources
  row lights and a stitch line runs under it; the pull-back to 0.94 into the glide.
- B (6-7): ONE STREET · TWO HOUSEHOLDS; two big house blocks on a street strip, laid out pale: THE RENTER (indigo) / THE BUYER
  (terracotta) light on "households"; RENTS + the renter's windows on "rents", BUYS + the buyer's windows and a brass key on
  "buys"; the 30-stitch ruler YEAR 0 ... YEAR 30 sews in on "Thirty"; NET WORTH / IN YEAR 30 and a big marigold ? on "more"
  (chapter V pays it off: $1.03M vs $908K).
- C (8-11): P01 (PHOTO: A DETACHED HOUSE (ILLUSTRATIVE)) left; THE HOUSE: $421,900 lands on "four" (a small terracotta house
  lights), OCT 2026 · HALF SOLD FOR MORE, HALF FOR LESS on "median" (what a median is, no figure), SOURCE: NAR · NOV 12, 2026 on
  "National"; THE RENT: $2,243 A MONTH (indigo) on "two thousand" (a small indigo house lights), +3.2% IN A YEAR · ZILLOW RENT
  INDEX · OCT 2026 on "Zillow's"; on "match" a marigold ≈ between the two houses and DIFFERENT HOMES · A FAIR PAIR.
- D (12-15): THE PRICE · $421,900 as one long fabric strip (laid out on arrival); its first 20 % turns terracotta on "twenty"
  (20% DOWN, $84,380 on "eighty"), the other 80 % turns to the loan's fabric on "borrows" (THE LOAN, $337,520 on "three
  hundred", 30-YEAR FIXED · BORROWED on "thirty"); right: 7.28% (marigold) on "seven", FREDDIE MAC · 30-YEAR FIXED / WEEKLY
  AVERAGE · NOV 19, 2026 on "Freddie", the 7.28% strip sews on (one scale, 0-8 %), NOV 2025 · 6.26% and its strip on "six".
  Note: AN EXAMPLE · 20% DOWN IS THIS FILM'S ASSUMPTION · NO PMI.
- E (16-17): P03 (PHOTO: HOUSE KEYS ON DOLLAR BILLS (ILLUSTRATIVE)) left; CLOSING COSTS · PAID TO BUY over a 0-6 % tape measure
  (laid out on arrival): its 2 %-5 % band shades on "two to five" (USUALLY: 2%–5% · REDFIN); a marigold pin at 3% on "three"
  (3% · ASSUMPTION); $12,657 lands on "thirteen" (= 3% × $421,900); the Redfin source line.
- F (18-20): THE BUYER / THE RENTER over two grids of 98 chalk rings (laid out on arrival) and a button = $1,000; on "ninety"
  = $97,037 lands (DAY-ONE CASH) and the buyer's 97 horn buttons sew on, then 84.4 turn terracotta ($84,380 DOWN PAYMENT) and
  12.7 go missing (+ $12,657 CLOSING COSTS · GONE; 84.4 IN THE HOUSE · 12.7 GONE); on "keeps" the renter's 97 horn buttons,
  indigo on "invests" (INVESTED · 6% A YEAR, ASSUMED); EACH MONTH? on "month"; the thread's marigold arrow out to the right on
  "mortgage". Last key `E(20) − 0.15`.
- Then scene.py's turn: U1 embroidered at E(20) + 0.30 (I · DAY ONE / THE BUYER PAYS $97K / THE RENTER INVESTS $97K), held,
  the camera follows the thread down to J2 (II · THE MONTHLY BILL · YEAR ONE), whose numeral is re-stitched in marigold at
  L(21) − 0.30; chapter 2 (placeholder) lands on 2A (the right end of row 2).
- Checked (final code): `out/contact_ch01.jpg` (frame 0, a still per line and 10 in-between moments at the hits and the turn
  U1 -> J2 -> 2A), `out/strips_ch01.jpg` (A->B, B->C, C->D, D->E, E->F: 8 frames each; F->U1->J2->2A: 12 frames: every glide shows
  the patchwork between two blocks with the thread being sewn and the needle leading (a full-size glide frame was looked at:
  `scratchpad/L026/hd_glide.jpg`), no empty frame), the 720p draft with voice `out/draft_ch01.mp4` (0-84.6 s) and 40 frames
  pulled from it at the hit words (`out/draft_ch01_frames.jpg`): every hit lands on its word (stitches on "twenty" / "five",
  the loop on "biggest", the houses on "rents" / "buys", the ruler on "Thirty", ? on "more", $421,900 on "four", $2,243 on "two
  thousand", ≈ on "match", $84,380 on "eighty", $337,520 on "three hundred", 7.28% on "seven", 6.26% on "six", the band on "two
  to five", the pin on "three", $12,657 on "thirteen", $97,037 and the buttons on "ninety", indigo on "invests", EACH MONTH? on
  "month", the arrow on "mortgage"). `scratchpad/L026/tools/checks.py films/L026_rent_vs_buy 0 84 0.2` finds nothing closer
  than 5 % to a side or 7 % to the top in a hold, nothing readable under the 74 % line, no text under 20 px caps at 1080p (the
  smallest: the 84-size notes, 26.4 px) and no overlapping texts (sanity run at 12 % / 30 px: it does see the items, 56
  findings); `rule4.py ... 1 20` finds nothing. Frame 0 was looked at full size at 1080p (`scratchpad/L026/hd_0.jpg`).
  Fixed after the passes: the hook's kicker repeated "to beat renting" (now UNTIL BUYING BEATS RENTING), 1B's header "the same
  kind" (now ONE STREET · TWO HOUSEHOLDS), 1C's photo note "single-family home" and 1F's "on day one" (rule 5); the hook's bottom
  note sat at 74.0 % (moved up); THE BIGGEST NUMBER showed faintly before its word (now appears on "biggest"); the thread loop
  ran into ≈ 20 YEARS (narrowed); 1C's source lines ran under the small houses (shortened, houses moved right); the houses had a
  rectangular shadow (now in the house's shape); the U label's embroidery took 0.5 s and the hold ended 0.35 s later: the payoff
  was barely readable (the reveal now 0.3 s, the hold `E + 0.55 .. E + 1.10`); the turn holds' patchwork was too bright
  (lamp strength 0.28); the first quilt texture had red and blue swapped (BGRA, see quirks).
- The placeholder finale was probed on the final timing (436.5, 438.5, 442, 445.3, 450, 454.3 s) and measured (every second
  from 438.466 s): from the end screen's start the whole quilt sits 6.6-54.7 % across, 18-55 % down, and the right 40 % above
  the 80 % line is plain floorboards (max luma 49 of 255, max channel spread 27: no fabric, no thread). The composition is
  small and plain: stage 4 should give it life (the sewn thread, the two houses, a closing line).

### What stages 2-4 must know
- Keys: first `L(first) + 0.45 .. 0.55`, last `E(last) − 0.15`; arrive on a station about 0.45 s after its first line starts,
  leave it about 0.1 s before its last line ends; the glide between two blocks is 5,400 px horizontal (about 1.0 s); holds
  drift zoom ×1.0 -> 1.04 and 5-35 px, the lamp (`light=`) walking to each line's hero, `strength` 0.28.
- **Even chapters travel LEFT** (station A at x = 27,000, the arrow out points left); odd ones right. The J label sits 5,400 px
  from station A: station A is not in the J hold, so it may be laid out at `L(first) − 0.6`.
- **No station may arrive half-empty** (rule 7): ch1 lays every block out on arrival (pale houses, dim `LitTxt`, chalk rings,
  chalked stitches, `?` figures, ghost strips) and lights things on their words.
- Lines are quick (Chatterbox reads about 3.5 words a second): many stations have 7-12 s.
- The unit is ONE BUTTON = $1,000 wherever thousands of dollars are counted (`ButtonGrid`, 10 a row, d 86, gap 20 for ~100);
  missing buttons = money gone (interest, fees, the lost return); the renter's money indigo, the buyer's terracotta. Ch3 D and
  ch6 F (question 1, −$43K) should call back 1F's grids. Monthly dollars are `Strip`s on one scale per station; years and
  payments are `StitchRun` stitches (ch5's race, ch6 B's break-even runs: frame 0's picture again).
- The hook's tease: THE BIGGEST NUMBER · CHAPTER VI (1A). Chapter VI must pay it off (the price-to-rent ratio; 6B can repeat
  1A's two stitch rows inside its five).
- 1B's NET WORTH / IN YEAR 30 ? is paid off in ch5 E ($1.03M vs $908K, `F.NW30_B_S`, `F.NW30_R_K`).
- No brand logos (sources in plain type); the photos say PHOTO: ... (ILLUSTRATIVE).
- Sound (stage 4): the items cue their own sounds (`LabelMark` / `Tack` stamp on the U labels, `LabelLit` pop, `ButtonGrid`
  ticks when buttons fill after t = 0, `House` pop when lit (sfx=True), `Strip` pop when a part turns, `StitchRun` pencil when it
  sews, `Ping` pop, `Arrow` pencil, `Ring` silent). The thread and its needle are silent: a soft "sewing" tick or a thread
  pull on the glides may suit this world (the engine adds whooshes on fast moves). Make the score as L023-L025 did.
- The end screen: `meta.json` `end_screen` {start 438.466, end 454.466}; the placeholder finale already parks the whole quilt
  about 6.5-54.5 % across, 18-56 % down (probed: the right 40 % is plain floorboards).
- `meta.json` description: 4,678 bytes as `build_body` builds it with ALL 8 photos and the 12 chapters (limit 5,000): do not
  lengthen it; unused photos drop out and free room.
- Render speed (720p draft, 3 workers): 84.6 s of film (2,538 frames) in about 6 min, 2.4-3.5 frames/s a worker (glides with
  motion blur are the slow part); the draft file is 145 MB. Probe sheets of 20-30 stills take 1-2 min. Not measured at 1080p.
- Openverse answered with 429s (a search timed out after 5 min): reuse `assets/photos/` (the 8 in photos.json) rather than
  searching; if a city photo is wanted, try once and give up quickly.

### Unsure (stage 1)
- The look: a quilt is a warm, homely world, far from every earlier film; the lamp's warm shadow keeps it cinematic. Text sits on
  cream muslin blocks (dark ink): a light station inside a darker world. Worth a look by the owner (frame 0 / the thumbnail is
  5 YEARS / OR 20? with two house blocks and their year stitches).
- The hook's "five years" is the old spec's sensitivity case (the same rent, the price at 12 years of rent = $322,992,
  breakeven 5), shown with its price on screen; "about twenty" is the base case where the lines cross between year 20 and 21
  (the renter is $514 ahead in year 20).
- 1C pairs the NAR median sale price with Zillow's typical asking rent, as the old spec does, and says so (DIFFERENT HOMES ·
  A FAIR PAIR); HALF SOLD FOR MORE, HALF FOR LESS is the definition of a median, not a new figure.
- 1F's 84.4 / 12.7 button split is the down payment / closing costs in the unit (84.38 + 12.66 = 97.04, asserted).
- The pillar is `financing_traps` (the remake queue's value; the brief to this stage called it smart financing).
- Chapter VI is the longest (21 lines, 92.2 s, 280 words) and carries the five questions; stage 4 also has the finale, the
  sound and the render. LAYOUT suggests splitting 6F's eight lines with half-block close-ups.
- Openverse timed out (429) for city photos: Columbus / San Diego are type, not photos.

## Done (stage 2, 24 Dec 2026)

- `facts.py`: a stage-2 block BELOW stage 1's (arithmetic on the verbatim figures only, every rounding asserted): `TAX_Y_S`
  $3,797 / `MAINT_Y_S` $4,219 / `INS_Y_S` $2,564 (the yearly costs, each = 12 × its monthly piece), `BILL_V` / `BILL_S` (the four
  pieces; their rounded sum = $3,191; $3,191 − $2,243 = $948; 12 × $948 = $11,376), `PAYMENTS` 360, `VALUE_PATCH` (the home as
  100 patches: one patch = 1% = $4,219 = the repairs), `TAX_PATCHES` 0.9; month 1 of the loan `INT_M1` / `PRIN_M1`, shown in
  cents `PMT_C` $2,309.35 = `INT_M1_C` $2,047.62 + `PRIN_M1_C` $261.73 (cents add up exactly; the rounded dollars would not),
  `INT_M1_FRAC` 0.887; `SPLIT_M12` (each year-one payment's interest share), `YEAR_INT` / `YEAR_PRIN` / `YEAR_PRIN_SHARE` (30
  year sums of `AMORT`), `CROSS_Y` 21 (year 21 by the year's sums too: 50.04 %), `INT_SHARE_S` ≈ 88%; `GONE_Y1` (interest, tax,
  insurance, repairs in year one) and `GONE_Y1_TOT_S` $35,045, `PRIN_BTN` 3.25 / `PRIN_BTN_S` "3.2", `LOST_BTN` 5.82 /
  `LOST_BTN_S` "5.8"; `GONE_M_PARTS` / `GONE_M_PARTS_S` ($2,039 + $316 + $214 + $352 + $485 = $3,406, asserted), `GROWTH_S` +3%,
  `RETURN_S` 6%, `CLOSE_GAP_S` $108 ($2,351 − $2,243), `D_YOY` OCT 2025 – OCT 2026. Note: year one's $24,465 + $3,248 =
  $27,713 vs $27,712 (each rounded): the screen never writes them as a sum (the note says YEAR-ONE FIGURES EACH ROUNDED).
- `items.py` (docstring updated): `draw_fabric` / `draw_ghost`, `Piece` (a fabric piece on one scale: sews on, or FLIES in
  from a rect, or lies loose then slides into place), `MonthGrid` (a year as 12 month-patches, or 12 split payments), `StitchGrid`
  (30 x 12 payment stitches), `SplitColumns` (30 split year-patches), `Glint`, `Sampler`, `ValueSquare`, `MendPatch`, `Door`, `Loop`;
  `draw_button` styles `gone` (a stronger missing button) and `lost` (gone, marigold ring: never earned). Nothing old changed.
- `chapters/ch02.py`, `chapters/ch03.py` (each docstring lists its stations and hits).
- `chapters/ch01.py`: ONLY the hook's thread loop (1A, on "biggest") changed: the old ellipse crossed MEDIAN PRICE · OCT 2026
  and 12 × A YEAR'S RENT; an ellipse cannot circle the prices without crossing a label (the sub-labels run under the ≈ YEARS
  labels), so it is now a dashed rounded loop (`items.Loop`) round the whole price panel (both prices, their labels, the ≈ YEARS
  labels), clear of every text by 18-30 world px and inside the 5 % margin (`scratchpad/L026/s2/fx_13.20.jpg`).
- `script.json` `hero` / `typed` of lines 21-53 rewritten to what is built (scratch `scratchpad/L026/s2/heroes_s2.py`; text,
  spoken, gap_after and id asserted unchanged); `beats.md` re-made (`make_beats.py`: 0 warnings, 7:34.5).
- `photos.json`: R1 (the drawn explainers of chapters II-III); R0b / R0c "where" updated. Photos now used: P01, P03 (ch1), P04
  (2C), P08 (3D). P02, P05, P06, P07 are free for chapters 4-6 (LAYOUT's plan: P05 ch4 B, P06 ch6 E, P07 ch6 F / finale, P02 ch5).

### What chapter 2 contains (`chapters/ch02.py`, row 2, travelled LEFT: 2A at x = 27,000 ... 2F at x = 0)
- THE BILL row (A-D): along the bottom of stations A-D (bar `y + 480 .. 590`, labels above at `y + 445`, names below at `y + 680`,
  notes `y + 770`), the owner's monthly bill as a strip-pieced bar on ONE scale (1 world px = $1): MORTGAGE (terracotta), then
  TAX, INSURANCE, REPAIRS (three terracotta shades); unsewn pieces are chalk slots with a breathing +$???.
- A (21-23): MORTGAGE; the mortgage strip sews onto the bill on "mortgage", PRINCIPAL + INTEREST on "principal", $2,309 A MONTH
  on "two thousand" (7.28% · 30-YEAR FIXED · ON A $337,520 LOAN); right: 360 PAYMENTS · 30 YEARS × 12 as a 30 x 12 grid of chalk
  stitches sewn in marigold column by column from "fixed" (EVERY PAYMENT THE SAME); a linen sampler tag lit on "PMI" (ASSUMED: NO
  PMI · 20% DOWN / NO MORTGAGE-INTEREST DEDUCTION).
- B (24-26): PROPERTY TAX; TAX · INSURANCE · REPAIRS appear under the slots on "three"; the home as 100 patches (THE HOME ·
  $421,900 · 100 PATCHES), 0.9% on "zero", 0.9 of the last patch marigold + a ring on "nine", ATTOM · AVERAGE RATE on "ATTOM",
  ONE PATCH = 1%; $3,797 A YEAR on "year" and its 12 month-patches (3 x 4, each $316 wide); ÷ 12 = $316 A MONTH on "three"; one
  patch flies onto the TAX slot (+$316). Source note (ATTOM, Apr 9, 2026).
- C (27-28): P04 (PHOTO: HOMES IN SNOW (ILLUSTRATIVE)); HOME INSURANCE $2,564 A YEAR on "two thousand", NERDWALLET · TYPICAL U.S.
  PREMIUM / EARLY 2026 on "NerdWallet's"; 12 month-patches; ÷ 12 = $214 A MONTH on "two hundred"; VARIES WIDELY BY STATE on
  "states"; a patch flies onto the INSURANCE slot. Source note (NerdWallet, report of Oct 2, 2026).
- D (29-30): REPAIRS; the buyer's house block gets a marigold repair patch sewn on ("repairs"); 1% on "one" (OF THE VALUE, YEARLY ·
  ASSUMPTION); $4,219 A YEAR on "every year"; ÷ 12 = $352 A MONTH on "three"; a patch flies onto the REPAIRS slot; AN ESTIMATE,
  NOT DATA on "rough", OLDER HOMES: OFTEN MORE on "older".
- E (31-33): THE WHOLE BILL · AND THE RENT · ONE SCALE: the four pieces lie loose (staggered) on arrival and slide into one strip
  on "about", $3,191 A MONTH on "three thousand" (OWNING, a glint); the renter's indigo strip on "Renting", $2,243 A MONTH on "two
  thousand"; on "nine" a marigold line at the rent's end, the overhang picked out, +$948 A MONTH.
- F (34-35): THE GAP, FOR A YEAR: 12 marigold patches of $948 sew in on "Over", 12 × $948 = $11,376 A YEAR on "eleven"; the
  buyer's house (lit on "buyer") and ONE PAYMENT · $2,309 (a terracotta strip with its month-1 seam); on "Part" the principal
  sliver brightens, glints twice, is outlined in marigold (a ping); a big ? on "cost"; the arrow out LEFT on "all". Last key
  `E(35) − 0.15`. Then scene.py's turn: U2 (II · EVERY MONTH / $3,191 VS $2,243 / +$948 A MONTH TO OWN), J3.

### What chapter 3 contains (`chapters/ch03.py`, row 3, travelled RIGHT: 3A at x = 0 ... 3F at x = 27,000)
- A (36-39): PAYMENT 1 OF 360 · $2,309.35 as one big terracotta patch; a seam is sewn on "split"; the left 88.7 % turns grey on
  "interest" (INTEREST $2,047.62 · TO THE BANK · GONE); the principal sliver brightens, is outlined and glints on "principal"
  ($261.73 · KEPT); note INTEREST = 7.28% ÷ 12 × WHAT IS STILL OWED. Right: YEAR ONE · 12 PAYMENTS as 12 stacked strips (each
  split at its own month's share) sewn in on "year one"; PAID $27,712 on "twenty-seven"; the interest parts grey on "twenty-four"
  (INTEREST · ≈ 88%, $24,465); the principal slivers light on "three thousand" (PRINCIPAL · ≈ 12%, $3,248).
- B (40-41): 30 YEARS · ONE PATCH = A YEAR OF PAYMENTS: 30 tall split year-patches (grey interest over terracotta principal, by
  the year's sums) fill year by year from "slowly" (2 s); on "twenty-one" year 21 is framed in marigold, YEAR 21 lands, the half
  line is re-sewn in marigold (HALF; MORE PRINCIPAL THAN INTEREST); a legend INTEREST · GONE / PRINCIPAL · KEPT; on "savings" a
  glint wave runs over every terracotta part and 3.2 terracotta buttons sew in under the buyer's house; EQUITY · KEPT on
  "belongs" (YEAR ONE: $3,248 = 3.2 BUTTONS).
- C (42-43): YEAR ONE · ONE BUTTON = $1,000: PRINCIPAL $3,248 as 3.2 terracotta buttons, dimmed on "fair" (KEPT · NOT COUNTED); a
  chalk divider; GONE: four rows of chalk rings (button d 86) fill with horn buttons on "gone", then go missing ('gone' style)
  row by row on "Interest" ($24,465), "tax" ($3,797), "insurance" ($2,564), "repairs" ($4,219); = $35,045 A YEAR; UNRECOVERABLE
  on "unrecoverable".
- D (44-45): THE HIDDEN COST · YEAR ONE: P08 (PHOTO: U.S. $100 BILLS / (ILLUSTRATIVE)); day one's 97 buttons as 1F left them
  (84.4 terracotta + 12.7 gone: a callback); DAY-ONE CASH $97,037 on "ninety-seven" (a ping); × 6% A YEAR · ASSUMPTION on "six"
  (5.8 chalk rings appear after the 97); = $5,822 on "five thousand": the 5.8 buttons flash marigold, then turn 'lost' (empty,
  marigold ring): LOST RETURN · YEAR ONE, 5.8 BUTTONS, NEVER SEWN.
- E (46-49): GONE EACH MONTH · YEAR ONE · ONE SCALE (0.85 px = $1), three rows each with its house block: THE BUYER's five grey
  pieces (INTEREST $2,039, $316, $214, $352, $485) sew on from the arrival ("up"), $3,406 A MONTH on "three thousand", · GONE FOR
  GOOD on "gone"; THE RENTER's indigo strip (RENT · GONE TOO) on "rent is", $2,243 A MONTH on "two thousand"; THE HOME'S VALUE on
  "house" (its house lights on "grow"), +3% YEARLY · ASSUMPTION on "three percent", $12,657 A YEAR ÷ 12 = on "twelve", a terracotta
  piece ≈ $1,055 A MONTH under the gone bar's end (marigold outline and guide line).
- F (50-53): HOME PRICES, ONE YEAR: ASSUMED +3% A YEAR (long strip) vs ACTUAL · OCT 2025 – OCT 2026 +0.4% (short marigold strip)
  on "zero" (NAR · MEDIAN PRICE, ALL HOME TYPES); $3,406 on "Take", − $1,055 on "off", = $2,351 on "two thousand"; OWNING · NET OF
  GROWTH $2,351 and RENTING $2,243 strips (0.5 px = $1); a marigold loop and CLOSE on "Close" ($108 A MONTH APART); right: two pale
  door blocks IN / OUT; WHY ≈ 20 YEARS? on "twenty", ? on both on "fees" (TO BUY · TO SELL), IN opens a lit crack on "get in", OUT
  on "get out"; the arrow out RIGHT. Last key `E(53) − 0.15`. Then U3 (III · GONE FOR GOOD, A MONTH / $2,351 VS $2,243 / IF PRICES
  RISE 3% A YEAR), J4.

### Checked (stage 2, final code)
- `out/contact_ch02.jpg` (27 stills: a still per line + the U1 -> J2 -> 2A turn, the hits, the patch flights, 2F's glint) and
  `out/contact_ch03.jpg` (36 stills: likewise, J3 -> 3A, every station's hits, to 3F's doors); `out/strips_ch02.jpg` (the turn
  1->2, A->B ... E->F, the turn 2->3) and `out/strips_ch03.jpg` (A->B ... E->F, the turn 3->4 to the ch4 placeholder): every glide
  shows the patchwork and the sewn thread between two blocks, no empty frame; the joins J2 -> 2A, J3 -> 3A, U3 -> J4 are clean.
- Full-size frames looked at (`scratchpad/L026/s2/hd*_*.jpg`, `fx_*.jpg`): 2A, 2B, 2E, 2F, 3A, 3B, 3C, 3D, 3E, 3F and 1A's new loop.
- `scratchpad/L026/tools/checks.py films/L026_rent_vs_buy 81 216 0.2`: nothing closer than 5 % / 7 % to an edge in a hold, nothing
  readable under the 74 % line, no overlapping texts, no text under 20 px caps (it found 3C's note at 18 px and 3E's at 20.0 px:
  both shortened); `checks.py ... 10 18` (1A with the new loop): 0 findings.
  `rule4.py ... 21 53`: it found 2D's note repeating "rule of thumb" (re-worded); `make_beats.py` found line 49's "3% A YEAR"
  (now +3% YEARLY on 3E). Both clean now.
- 720p drafts with voice: `out/draft_ch02.mp4` (79.3-143.6 s: from U1's embroidery through J3 to 3A) and `out/draft_ch03.mp4`
  (140.5-217.9 s: from U2 through J4 to the ch4 placeholder), and frames pulled at the hit words: `out/draft_ch02_frames.jpg`
  (35 hits) and `out/draft_ch03_frames.jpg` (40 hits): every hit lands on its word. The ch3 draft predates two small changes
  (3F's arrow now on "out", 0.2 s earlier; 3E's note shortened), probed after: `out/contact_ch03.jpg` is the final code.
  `out/contact_ch01.jpg` was re-made with the new 1A loop (the stills at 12.9 / 13.0 / 17.3 s); `out/draft_ch01.mp4` still shows the
  OLD ellipse (12.5-17.5 s): stage 4's full render replaces it.
- Fixed after the passes: 2A's sampler words ran into its cross-stitch border (taller tag); 2B's 100-patch square ran into its
  caption (moved up, ring smaller); 2E's stitch rules + bracket + dashed box were cluttered (now the pieces slide together, one
  dashed box) and read "A MONTH $3,191" (now $3,191 A MONTH); 2F read "12 × = $11,376" (now 12 × $948 = $11,376); 3B's caption ran
  into the notes (house stack raised, note shortened); 3C's missing buttons were too faint (bigger buttons, 'gone' style); 3D's
  lost buttons looked like the closing costs (now 'lost', marigold rings); 3E's pieces finished sewing after $3,406 landed ("about"
  and "three thousand" are 0.18 s apart: they now sew from the arrival); 3F's +0.4% touched its labels and CLOSE's note touched the
  IN door (re-laid, bars at 0.5 px = $1); hand-typed "3.2" / "5.8" replaced by asserted `F.PRIN_BTN_S` / `F.LOST_BTN_S`; a stage-2
  name had shadowed stage 1's `F.GONE_M_S` ($3,406): renamed `GONE_M_PARTS_S`.

### What stages 3-4 must know (from stage 2)
- Same key pattern as ch1: first key `L(first) + 0.45 .. 0.5`, last `E(last) − 0.15`, glides 1.0 s (leave `E(i) − 0.1`, arrive
  `L(i+1) + 0.45`), holds drift zoom × 1.0 -> 1.04 and 10-35 px, `strength` 0.28, the lamp (`light=`) walking to each line's hero.
- 4A sits 5,400 px from J4 (not in the J hold): lay it out at `L(54) − 0.6`. Ch3 ends on "Two big fees: one to get in, one to get
  out" with two door blocks IN / OUT and "?" (3F) and U3's payoff: ch4 A should open on IN 3% vs OUT 6% (the doors could return
  as a callback: `items.Door`).
- Units and colours used: one button = $1,000 ('gone' / 'lost' styles for money gone in ch3); GREY = money gone (interest, tax,
  insurance, repairs, lost return); terracotta = the buyer's money (and kept principal / growth), indigo = the renter; the bill
  pieces in four terracotta shades (`ch02.BILL_RGB`). `F.GONE_M_PARTS` / `F.GONE_Y1` hold the gone pieces if ch4-6 recall them.
- Station types used so far (vary them in ch4-6): a hook with year stitches (1A), house blocks on a street (1B), photo + figures
  (1C, 1E, 2C, 3D), a price strip split (1D), a tape measure (1E), button grids (1F, 3B, 3C, 3D), a strip-pieced bill row (2A-D), a
  30 x 12 stitch grid (2A), a sampler tag (2A), a 100-patch value square (2B), a mended house block (2D), two bars on one scale
  (2E, 3E, 3F), 12 month-patches (2B-D, 2F), split patches (3A), 30 split year-patches (3B), door blocks (3F).
- Sound (stage 4): the new items cue their own sounds: `Piece` slide (when it sews or flies in), `MonthGrid` ticks when it fills
  and pop when a split turns, `StitchGrid` pencil, `SplitColumns` ticks + pop (the year-21 frame), `ValueSquare` pop, `MendPatch`
  pencil, `Door` pop when it opens; `Glint`, `Sampler`, `Loop` are silent. The ch2 bill pieces laid out on arrival are silent.
- Render speed (720p drafts, 3 workers): ch2's 64.3 s (1,929 frames) in 267 s, ch3's 77.4 s (2,322 frames) in 315 s (2.4-2.9
  frames/s a worker). Probe sheets of 30-40 stills: 2-3 min; `checks.py` over 135 s: about 3 min.
- Rule-5 traps met: "rule of thumb", "of the home's value", "in year one", "a month gone", "the mortgage payment", "easy to miss",
  "gone for good" (line 42), "3% a year" (line 49). Run `rule4.py` AND `make_beats.py` (it catches digit phrases rule4 skips).
- `ctx.W` substrings met: W(47, "rent is") (plain "rent" matches "renter's"), W(26/30, "three") = "three hundred ...",
  W(31, "about") / W(46, "about") (the words after "Add it (all) up"), W(53, "get in") / W(53, "get out").

### Unsure (stage 2)
- 3A shows month 1 in cents ($2,309.35 = $2,047.62 + $261.73) so the parts add up; elsewhere the payment is $2,309. Year one's
  rounded $24,465 and $3,248 add to $27,713 vs $27,712: never shown as a sum (the note says so).
- 2B's 100-patch square shows 0.9% as 0.9 of one patch (honest, but small); 2D's $4,219 a year equals one patch of it (said only
  in the hero text, not on screen).
- 3C counts year one's gone money as $35,045 (interest + tax + insurance + repairs, derived) and 3E monthly as five pieces; the
  voice gives only "$3,400 a month". 3E's ≈ $1,055 A MONTH and 3F's $108 A MONTH APART are derived (asserted), not spoken.
- The ch1 loop now circles the whole price panel (prices, their labels and the ≈ YEARS labels), not the two prices alone: no
  closed loop round the prices alone can avoid the labels. Its right edge is 18 world px from the ≈ YEARS labels.

## Done (stage 3, 24 Dec 2026)

- `facts.py`: a stage-3 block BELOW stage 2's (arithmetic on the verbatim figures only, every rounding asserted): ch4
  `BUY_PCT_S` 3% / `SELL_PCT_S` 6%, `BUY_PATCHES` 3 / `COMM_PATCHES` 5.46 / `SELL_PATCHES` 6 (the doors: one patch = 1% of the
  price), `SELL_COST == 2 × BUY_COST`, `SELL_YEAR` 5, `SELL_5_BTN` 29.35 / `FEES_5_BTN` 42.00 (= `CLOSE_BTN` 12.66 + 29.35; $13K +
  $29K = $42K asserted on the rounded forms), `VALUE_Y` / `BAL_Y` (the home's value and the loan still owed, end of each year;
  `BAL_Y[30]` = 0), `RENT_Y` (rent a month, years 1-30 = `ROWS[y][1]`), `CGT_S` 15%, `EXCL_JOINT_S` $500,000 / `EXCL_SINGLE_S`
  $250,000, `GAIN_Y` (the home's profit if sold at the end of year y, the old spec's `GAIN`; year 0 = minus both fees),
  `Y_JOINT_S` YEAR 29 (with stage 1's `Y_SINGLE_S` YEAR 19, `BE_SINGLE_S` YEAR 22); ch5 `LEAD_Y` (the buyer's lead = buyer −
  renter net worth by year; negative to year 20, positive from 21; = −`gap`), `CROSS_X` 20.07 (where the drawn threads cross: a
  position, never a label), `GAP0` / `GAP0_S` $38K (= 3% to buy + 6% to sell at once; $97K − $59K), `NW0_B_BTN` 59.07 /
  `SELL0_BTN` 25.31 (59.07 + 12.66 + 25.31 = 97.04), `GAP5_BTN` 42.92 / `GAP10_BTN` 40.72, `NW5_S` ($184K, $141K) / `NW10_S`
  ($282K, $241K) (their differences = $43K / $41K asserted), `OWN20_S` $3,855 / `RENT20_S` $3,933 / `RENT_OVER20_S` $78 (rent
  passes owning in year 19: asserted), $908K + $126K = $1.034M asserted. `python3 films/L026_rent_vs_buy/facts.py`: all pass.
- `items.py` (docstring updated, a stage-3 block at the end): `draw_thread`, `PatchDoor`, `RaceThreads`, `XStitch`, `SewnCurve`,
  `Wedge`, `YearBars`, `Pocket`, `ButtonDrop`, `VBracket`, `HeadGap` (see the docstring). Nothing old changed.
- `chapters/ch04.py`, `chapters/ch05.py` (each docstring lists its stations and hits).
- `script.json` `hero` / `typed` of lines 54-85 rewritten to what is built (scratch `scratchpad/L026/s3/heroes_s3.py`; text,
  spoken, gap_after, id, fact_notes asserted unchanged; written back with the file's own indent); `beats.md` re-made
  (`make_beats.py`: 0 warnings, 7:34.5). It caught "AT 6% A YEAR" (line 65) and "+3% A YEAR" (line 66): now EARNING 6% YEARLY
  and +3% YEARLY on 4E.
- `photos.json`: R2 (stage 3's drawn explainers) added; R0b / R0c "where" updated; P05 (the FOR SALE sign, cropped: no agency
  name) is now used (4B). Photos used: P01, P03 (ch1), P04 (2C), P08 (3D), P05 (4B). P02, P06, P07 are free for ch6 / the finale.
  `LAYOUT.md`: ch4 / ch5 marked built, the photo table, R2. `meta.json` not touched.

### What chapter 4 contains (`chapters/ch04.py`, row 4, travelled LEFT: 4A at x = 27,000 ... 4F at x = 0)
- A (54-56), laid out at `L(54) − 0.6`: THE FEES · EACH DOOR = THE HOME IN 100 PATCHES · ONE PATCH = 1% OF THE PRICE: two PATCH
  DOORS (3F's doors come back; leaf 5 x 20 patches, a lintel, a doorstep). IN lit on "Getting in"; 3% lands on "closing"
  (CLOSING COSTS · ASSUMPTION, = $12,657 · CHAPTER I), the 3 threshold patches are marked in marigold and cut out (dark holes) on
  "costs" (3 PATCHES CUT OUT). OUT lit on "out"; "?%" breathes from "more"; 5.46 patches marked and 5.46% lands on "five" (AGENT
  COMMISSIONS; AVERAGE · CLEVER REAL ESTATE · 2026 EDITION lit on "survey"); on "six" the mark grows to 6 patches and 6% lands
  (IN TOTAL · ASSUMPTION / AGENTS + OTHER COSTS); the 6 are cut out just before "sell" ends. Source note (Clever, Oct 26, 2026).
- B (57-58): THE SALE · YEAR 5: P05 (PHOTO: A FOR SALE SIGN (ILLUSTRATIVE)) over 5 year-stitches sewn on "five" (+3% A YEAR ·
  ASSUMED lit on "house"); the buyer's house lit on "house", VALUE IN YEAR 5 on "worth", $489K on "four" (FROM $421,900 · +3% A
  YEAR); × 6% TO SELL on "Six" (29.3 horn buttons sew in), = $29K on "twenty-nine" and the buttons go missing (GONE AT THE SALE).
- C (59-60): BOTH FEES · ONE BUTTON = $1,000: the buyer's house; $13K on "thirteen" (12.7 missing buttons fill the TO BUY · DAY
  ONE grid) + $29K (B's 29.3 missing, laid out: TO SELL · YEAR 5); = $42K on "forty-two" (IN FEES · IF SOLD IN YEAR 5) and a
  dashed marigold loop round both grids; on "win" the 42 turn into marigold rings ('lost' style): TO WIN BACK.
- D (61-63): HOW THE BUYER CATCHES UP · 30 YEARS: left, the home's value sewn year by year on "Rising" (PRICES RISE · +3% A YEAR ·
  ASSUMED, from $421,900) and the loan still owed sewn on "paying" (LOAN SHRINKS), the wedge between them fills (EQUITY);
  middle, 30 indigo rent bars grow from "rent" (RENT +3% A YEAR, 0.12 px = $1) and one flat terracotta thread at $2,309 is sewn
  across them on "mortgage" (THE PAYMENT), FIXED on "fixed"; right, C's 42 marigold rings: FEES · FIRST on "first" (a ping), a
  needle sews four back from "Time", SLOWLY on "slowly" (AN ILLUSTRATION). Note: the model's value / loan / rent.
- E (64-66): THE RULES as a big linen sampler (cross-stitch border): 30 year-stitches sewn on "Thirty" (30 YEARS · ONE STITCH =
  ONE YEAR); THE RULES lit on "rules"; three numbered rules laid out dim, each ring sewn and lit on its word: 1 WHO PAYS LESS EACH
  MONTH INVESTS THE GAP ("invests"), EARNING 6% YEARLY ("six"); 2 RENT, PRICES, TAX, INSURANCE, REPAIRS ("Rent"), +3% YEARLY
  ("three"); 3 AN EXAMPLE, NOT A FORECAST ("Assumptions"); right column SET EARLIER (20% DOWN · 7.28% FIXED, 3% TO BUY · 6% TO
  SELL, REPAIRS 1% A YEAR, NO PMI (20% DOWN), NO INTEREST DEDUCTION, NO RENTERS INSURANCE).
- F (67-71): CASHING OUT: left, THE RENTER (house lit on "renter"), 15% on "fifteen" and an indigo piece flies into a TAX
  envelope, TAX ON THE GAINS / IRS TOPIC 409 on "tax"; THE BUYER (house lit on "buyer"), 6% on "six" and a terracotta piece flies
  into a FEES pocket (TO SELL · ASSUMPTION). Right, THE HOME'S PROFIT IF SOLD (lit on "profit"): the $500,000 limit lit on
  "married" ($500,000 · MARRIED · IRS TOPIC 701); the profit (`F.GAIN_Y`) sewn year by year from "profit" over 2 s with the 30
  year-stitches (it starts just below $0: the fees); a ring and YEAR 29 where it passes $500,000 on "end"; the $250,000 limit lit
  on "single" ($250,000 · SINGLE), a cross-stitch X and YEAR 19 on "nineteen"; IF SINGLE: BREAK-EVEN YEAR 22 on "later"; the arrow
  out LEFT on "race". Last key `E(71) − 0.15`. Then U4 (IV · THE FEES / FEES COME FIRST / $42K IF SOLD IN YEAR 5), J5.

### What chapter 5 contains (`chapters/ch05.py`, row 5, travelled RIGHT: 5A at x = 0 ... 5F at x = 27,000)
- THE RACE is ONE chart sewn across the whole row (`items.RaceThreads`): year j at x = 720 j (year 0 at 5A's centre, year 30 at
  5E's centre), two embroidery threads, one stitch a year (a small gap at each year boundary; a chalk tick a year and a chalk
  level line wait ahead). The RENTER's thread (indigo) is kept LEVEL 261 px below the row's centre; the BUYER's (terracotta)
  sits at `y_r − 0.006 × F.LEAD_Y[year]` (6 world px = $1,000): below the renter's by the renter's lead, crossing at ≈ 20.07,
  above it after. So the distance between the threads is the gap in net worth, true to one scale; higher = more. The sewing head
  follows keys: year 0 just after "fees" (line 74), 5 on "five" (75), 10 on "ten" (76), 12.4 on the arrival at C, 17.6 near
  C's end, 20 on "twenty" (79), 25.3 at line 80's end, 30 on "thirty" (81): the threads are sewn over the patchwork gutters during
  the glides, with a needle at each head.
- A (72-74), laid out at `L(72) − 0.6`: THE RACE · NET WORTH IF EACH CASHED OUT; right, a legend lit on line 72 (TWO THREADS · ONE
  SCALE: THE RENTER · KEPT LEVEL / THE BUYER · ABOVE IT = AHEAD / THE DISTANCE BETWEEN THEM = THE GAP IN NET WORTH, TO SCALE);
  left, DAY ONE as two 10 x 10 button grids (1F's callback): the renter's 97 indigo on "Day one", $97K on "cash" (INVESTED); the
  buyer's 59.1 terracotta on "buyer", $59K on "behind" (IF SOLD AT ONCE), the other 38 go missing on "fees" (12.7 to buy + 25.3
  to sell at once); a marigold bracket between the two thread knots at YEAR 0 and $38K · THE FEES on "behind" / "fees".
- B (75-76): THE RENTER'S LEAD · ONE BUTTON = $1,000: year 5 (x 3,600, the block's left content edge) and year 10 (x 7,200, its
  right edge): a bracket between the threads and a dashed guide up to a grid of the lead in indigo buttons (42.9 / 40.7), YEAR 5
  on "five", +$43K on "forty-three" (NET WORTH $184K VS $141K); YEAR 10 on "ten", +$41K on "forty-one" ($282K VS $241K).
- C (77-78): WHY THE BUYER CATCHES UP: years 12-18 sewn slowly with a dashed marigold GAP bracket riding behind the needle
  (`HeadGap`; no number); YEAR 15; four small samplers (years 10-20 each): RENT +3% A YEAR (indigo bars rise, lit on "Rent"), THE
  PAYMENT $2,309 · FIXED (flat terracotta bars on the same scale, "mortgage" / "doesn't"), PRINCIPAL · A BIGGER SHARE EACH YEAR
  (split year-patches, 3B's look, "pays"), THE HOUSE'S VALUE +3% A YEAR (bars rise, "growing").
- D (79-80): THE CROSSING: the crossing sits at x ≈ 14,450, just inside D's left edge; ≈ YEAR 20 lands on "twenty" (upper left),
  a marigold cross-stitch X + ping on "cross" with THE THREADS CROSS and a dashed leader; year 20 a month on one scale (0.45 px
  = $1): RENT $3,933 on "rent" (YEAR 20 · A MONTH inside the strip), OWNING $3,855 on "owning", the rent's overhang ringed;
  BUYER AHEAD on "pulls" while the buyer's thread climbs to year 25.
- E (81-82): YEAR 30 · 360 OF 360 PAYMENTS MADE: sewn to year 30 (the threads end at E's centre); the buyer's house + LOAN: $0
  OWED on "paid off"; a bracket from the renter's thread up to the buyer's end on "ahead", +$126K on "twenty-six" (BUYER AHEAD);
  right, NET WORTH IN YEAR 30 (1B's question paid off, lit on "thirty"): THE BUYER $1.03M on "one point", THE RENTER $908K on
  "nine", two strips on one scale (1.4 px = $1,000), the difference ringed in marigold.
- F (83-85): THE CATCH: two pockets with chalk button slots, each by its house. The renter's fills with indigo buttons (one every
  0.09 s) from "invests", ONLY IF INVESTED on "only"; on "don't" the buttons are lifted out (IF SPENT: THE POCKET EMPTIES); the
  buyer's fills on "mortgage", FORCED SAVING on "forces", its opening is sewn shut in marigold just after "save" (EQUITY, BUILT
  INTO EACH PAYMENT); A CHOICE under the renter on "Renting"; a big ? on "deal"; THE BIGGEST NUMBER · CHAPTER VI (1A's tease,
  word for word) on "number"; the arrow out RIGHT on "does". Note: AN ILLUSTRATION. Last key `E(85) − 0.15`. Then U5 (V · THIRTY
  YEARS / LINES CROSS ≈ YEAR 20 / ONLY IF THE RENTER INVESTS), J6 -> 6A (the ch6 placeholder).

### Checked (stage 3, final code)
- `out/contact_ch04.jpg` and `out/contact_ch05.jpg` (a still per line + the turns U3 -> J4 -> 4A and U4 -> J5 -> 5A, the hits, the
  glides, U5 -> J6 -> 6A); `out/strips_ch04.jpg` (the turn 3->4, A->B ... E->F, the turn 4->5) and `out/strips_ch05.jpg` (the turn
  4->5, A->B ... E->F, the turn 5->6 to the ch6 placeholder): every glide shows the patchwork between two blocks (in ch5 with the
  race threads carried over it), no empty frame; 4A and 5A are not in the J holds; the joins are clean.
- `scratchpad/L026/tools/checks.py films/L026_rent_vs_buy 216 342 0.2`: 0 findings (it found 4E's NO MORTGAGE-INTEREST DEDUCTION
  at 19.9 px caps: now NO INTEREST DEDUCTION); `rule4.py ... 54 85`: nothing; `make_beats.py`: 0 warnings.
- 720p drafts with voice: `out/draft_ch04.mp4` (214.8-289.0 s: from U3's embroidery through J4, ch4, U4, J5 to 5A) and
  `out/draft_ch05.mp4` (285.3-344.2 s: from U4 through J5, ch5, U5, J6 to the ch6 placeholder), and frames pulled at the hit words
  (+0.15 s; video time = film time − t0): `out/draft_ch04_frames.jpg` (38 hits) and `out/draft_ch05_frames.jpg` (38 hits): every
  hit lands on its word.
- Full-size frames looked at (`scratchpad/L026/s3/*.jpg`): every station of both chapters at 720p, 4A's doors and 5F's pocket at
  1080p.
- Fixed after the passes: 4A's IN holes were drawn BEFORE their marks (W(54, "costs") hit the line's first "costs": now nth=1)
  and the OUT column ran past the right margin (5.46% line split); 4B's photo caption touched the photo and the +3% label (photo
  up, stitches down); 4C's $42K label ran into the loop (smaller grids); 4D's SLOWLY sat on AN ILLUSTRATION and LOAN SHRINKS on
  its curve; 4F's break-even and YEAR 29 labels sat on the $500,000 line / the curve, BELOW $0: THE FEES sat on the curve (removed),
  TAX ON THE GAINS ran into IRS TOPIC 409 (re-spaced); the OUT holes were cut as the camera left (now just before "sell" ends);
  5A's two sub-labels overlapped (INVESTED); 5C's sampler titles sat on the cross-stitch border (taller samplers) and the last
  patch filled as the camera left (faster); 5E's house touched the note; 5F's A CHOICE ran into ONLY IF INVESTED (re-laid) and
  the empty pockets read as blank cards before their buttons (chalk slots from the arrival).

### What stage 4 must know (from stage 3)
- Same key pattern as chapters 1-5 (first key `L(first) + 0.45 .. 0.5`, last `E(last) − 0.15`, glides of about 1.0 s, holds
  drift zoom ×1.0 -> 1.036-1.04 and 10-35 px, `strength` 0.28). 6A sits 5,400 px from J6 (not in the J hold): lay it out at
  `L(86) − 0.6`.
- Ch5 ends on "So is buying a bad deal? Not necessarily. Watch what one number does." with a big ?, THE BIGGEST NUMBER · CHAPTER
  VI (1A's tease repeated) and the arrow out RIGHT; U5 embroiders V · THIRTY YEARS / LINES CROSS ≈ YEAR 20 / ONLY IF THE RENTER
  INVESTS; ch6 A opens "One number: the price-to-rent ratio": it should pay the tease off at once (e.g. light THE BIGGEST NUMBER
  again over PRICE ÷ (RENT × 12)).
- Ch6 F question 1 (−$43K IN YEAR 5) can call back 5B (+$43K and its 42.9 indigo buttons, `F.GAP5_BTN`) and 4B's sale in year 5.
  Ch6 B's break-even stitch runs can reuse 5D's ≈ YEAR 20 / `XStitch`.
- Station types used in ch4-5 (vary ch6): patch doors with holes (4A), photo + year stitches + buttons gone (4B), two missing-button
  grids + loop (4C), two sewn curves with a wedge + year bars against a flat thread + rings sewn back (4D), a sampler of rules
  (4E), pockets / envelope + a curve against two limit lines (4F), ONE race chart across a row with brackets (5A-E), button grids
  of the lead (5B), four mini samplers (5C), a cross-stitch X + two strips (5D), two long strips (5E), button pockets (5F).
- `ctx.W` substrings met: W(54, "costs", nth=1) (the plain "costs" is "Getting in COSTS"), W(81, "paid off"), W(82, "one point"),
  W(80, "rent") / W(77, "Rent") (no clash here), W(84, "don't") (not "doesn't").
- Sound (stage 4): the new items cue their own sounds: `PatchDoor` pop on a mark / pencil on a cut, `RaceThreads` a pencil when a
  long stretch starts sewing, `XStitch` pencil, `SewnCurve` pencil, `YearBars` ticks, `Pocket` pencil when sewn shut,
  `ButtonDrop` ticks when the stream starts, `VBracket` pencil; `Wedge`, `HeadGap` are silent. A soft "sewing" tick on the race's
  glides (the threads cross the gutters) may suit.
- Render speed (720p drafts, 3 workers): ch4's 74.2 s (2,226 frames) in 304 s, ch5's 58.9 s (1,767 frames) in 282 s (2.1-2.7
  frames/s a worker); drafts 132 MB / 107 MB. Probe sheets of 45 stills: about 15 s; `checks.py` over 126 s: about 2 s.

### Unsure (stage 3)
- 5's race shows the GAP: the renter's thread is drawn level and the buyer's sits above or below it by the true gap (6 px =
  $1,000), so both threads' absolute growth is not drawn; the absolute net worths are given as numbers at years 0 ($97K / $59K),
  5 ($184K / $141K), 10 ($282K / $241K) and 30 ($1.03M / $908K). Two absolute threads on one honest scale would sit 40-50 px apart
  for 20 years and cross at a near-flat angle; the legend says KEPT LEVEL and ABOVE IT = AHEAD. Worth a look by the owner.
- The race's x-scale is one uniform 720 px a year across the row, so year 5 / 10 sit at 5B's content edges and the crossing just
  inside 5D's left edge (the X and its label are inside the frame and the 5 % margin).
- 4A shows the fees as patches of the CURRENT price (3 and 6 of 100); the 6% is of the price at the sale (B shows $489K × 6%).
- 4D's EQUITY wedge = value − loan (before selling costs); its rent bars compare the rent with the payment alone, as the voice does.
- 4F's profit curve is the old spec's `GAIN(y)` (value × 94% − price × 103%), drawn year by year; only the limits, YEAR 19, YEAR 29
  and YEAR 22 are labelled. "IF SINGLE: BREAK-EVEN YEAR 22" (the voice: "about a year later"); the married couple's own break-even
  (year 21 in the model) is shown in ch5 as ≈ YEAR 20, as the voice says.
- 4D's four buttons sewn back and 5F's pockets are illustrations (labelled AN ILLUSTRATION), not data.
- 5D shows year 20's rent $3,933 vs owning $3,855 (the voice: rent costs more "by then"); in the model rent first passes owning
  in year 19 (asserted), not shown.

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I Two homes, one street | `chapters/ch01.py` | 1-20 | 0.40 | 79.50 | 79.1 s | 241 | row 1 (y 0), right | BUILT (stage 1) |
| 2 II The monthly bill | `chapters/ch02.py` | 21-35 | 81.90 | 140.62 | 58.7 s | 187 | row 2 (y 2,700), left | BUILT (stage 2) |
| 3 III Gone or kept | `chapters/ch03.py` | 36-53 | 143.02 | 215.32 | 72.3 s | 235 | row 3 (y 5,400), right | BUILT (stage 2) |
| 4 IV In and out | `chapters/ch04.py` | 54-71 | 217.72 | 285.64 | 67.9 s | 210 | row 4 (y 8,100), left | BUILT (stage 3) |
| 5 V Thirty years | `chapters/ch05.py` | 72-85 | 288.04 | 341.04 | 53.0 s | 172 | row 5 (y 10,800), right | BUILT (stage 3) |
| 6 VI Change one number | `chapters/ch06.py` | 86-106 | 343.44 | 435.67 | 92.2 s | 280 | row 6 (y 13,500), left | BUILT (stage 4) |
| Finale | `chapters/finale.py` | 107-108 | 438.87 | 445.32 | 6.4 s + 9.15 s tail (end 454.47) | 23 | U6, then the lift-off to the whole quilt | BUILT (stage 4) |

Words: 1,348 spoken. Pauses between chapters: 2.40 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`.
**End screen**: the last 16 s are 438.466-454.466 (`meta.json` `end_screen`), from `L(107) − 0.4`; line 106 ends at 435.67
and its 3.2 s gap is the lift-off. Stage loads: stage 2 = 422 words (131.0 s of lines), stage 3 = 382 words (120.9 s), stage 4 =
303 words (98.6 s) plus the finale, sound, render, thumbnail and pipeline files.

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six blocks over a TO BUILD line), so the film always builds. Copy the shape
of `chapters/ch01.py` (one block per station, A ... F, each ending with its camera keys).

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) − 0.3, E(last) + 0.4]`. Items may appear up to 0.8 s
   before `L(first)` (check the J label's hold frames: station A is 5,400 px from its J label, so it is NOT in the J hold).
   **Do not add keys in the pause between chapters: `scene.py` adds the TURN there** (the U label embroidered at `E + 0.30`,
   held `E + 0.55 .. E + 1.10`, the J label held `L − 0.45 .. L − 0.10`, lit at `L − 0.30`). Put a chapter's LAST key at
   **`E(last) − 0.15`** and its FIRST key at **`L(first) + 0.45 .. 0.55`**. Chapter 6 ends on its last station at
   `E(106) − 0.15`; the finale owns everything after.
2. **Own stations only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order (odd chapters rightward, even ones leftward).
   Keep content within `x ± 1780` and `y ± 780` of a block's centre (its block is 3800 x 1760; type at least 7 % below the
   frame's top, everything else 5 % inside, nothing readable below the 74 % line = `y + 841` at the station zoom). Do not draw
   on the U / J labels (scene.py owns them). End the chapter with a marigold `Arrow` out of station F along `ctx.along(n)`.
   Blocks are upright: never rotate a whole station; small `rot` on photos (`Patch` + `Print`) is fine.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when `facts.py` asserts it: add the assert in a new block below stage 1's, never inside the verbatim
   block). **A fact lands at once: `ctx.Land(x, y, size, value, t, fmt=lambda v: F.SOME_S, spin_from=...)`** or is static
   text; never a rolling number. `ButtonGrid` fills and `StitchRun` sewing are pictures (the unit), not numbers: fine to sweep.
4. **Dating, as the old spec**: the price OCT 2026 (NAR, Nov 12, 2026); the rent OCT 2026 (Zillow, Nov 12, 2026); the rate
   NOV 19, 2026 (Freddie Mac); tax ATTOM 2025 ANALYSIS (Apr 9, 2026); insurance NERDWALLET, EARLY 2026; closing REDFIN (Apr 24,
   2026); commission CLEVER, 2026 EDITION; Zillow's break-even JUN 4, 2026 (ITS ASSUMPTIONS ARE NOT GIVEN); ZHVI OCT 2026 (INCL.
   CONDOS); IRS TOPICS 409 / 701. Every assumption says ASSUMPTION / ASSUMED / AN EXAMPLE on screen. The voice avoids years
   that step back (the beats lint): put the years on screen.
5. **Show a phrase one way**: do not type on screen, word for word, what the narrator says (3+ consecutive words). Check
   with `scratchpad/L026/tools/rule4.py PROJECT first last`.
6. **One accent: MARIGOLD** (`ACCENT` fills / thread / rings, `ACCENT_DEEP` type) = the key figure of a line, marks, rings,
   arrows, sewn stitches. `INK` for everything plain; `MUTE` for notes; `GHOST` for chalk skeletons and unlit labels. INDIGO =
   the renter, TERRACOTTA = the buyer, GONE (grey) = money gone for good. No other colour.
7. **No station may arrive half-empty**: lay it out on arrival (pale `House`s lit on their word, `LitTxt` dim labels,
   `ButtonGrid` 'ghost' chalk rings, chalked `StitchRun`s, `Land(spin_from=...)` `?` figures, ghost `Strip`s that sew on later);
   no dashed empty slots that read as missing images.
8. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New
   reusable items go in `items.py` (add a line to its docstring). Drawn things that could pass for real ones say what they
   are and go in `photos.json` `recreations`. Photos: `Patch(x, y, w, h, t_in, rot)` + `Print(key, x, y, w, rot=..., t_in=...,
   border=0.0, pin=False)` with a PHOTO: ... (ILLUSTRATIVE) note. No lender, agent or product is recommended; no brand logos.

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`; a case-insensitive SUBSTRING of the spoken text: use `nth` or a longer piece) |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.ulabel(ch)` its U label, `ctx.jlabel(ch)` its J label, `ctx.along(ch)` the thread's direction ((1, 0) odd, (-1, 0) even) |
| `ctx.frame(t, x, y, w=3600, h=1600, zoom=None, rot=0, strength=0.3, radius=None, light=None)` | camera + lamp key that frames a block in the safe box (6 %-72 % of the height); returns the zoom; `ctx.fit(w, h)` = 0.899 for a station |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down (half-block close-ups) |
| `ctx.head(text, x, y, t, size=110)`, `ctx.note(text, x, y, t, size=84)` | station header (MUTE, tracked; `y − 620`) and source line (84 is the floor; `y + 640 .. 760`) |
| `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.ACCENT`, `ctx.GHOST` | colours (`items.ACCENT_DEEP`, `INDIGO`, `TERRA`, `GONE`, `HORN` from items) |
| `ctx.F` | `facts.py` |
| `ctx.board`, `ctx.band`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.Quilt`; `Veil(ctx.board, ...)` sinks an old cluster back into its block; `board.lit_s(t)`, `board.point(s)`), the caption mask, the embroidered payoffs (`items.LabelMark`, `.tack` its `Tack`), the end-screen composition, the finale's start (= `E(106) + 0.1`) |

### items.py (read the docstring)

Written for L026: `quilt_tex` / `muslin_tex` / `linen_tex` / `floor_tex` (textures), `Quilt` (the board: floor, quilt,
binding, legend label, the thread (chalk ahead, marigold stitches behind, the needle), the muslin blocks, the label blocks;
`base()` redraws the plain board), `BoardBand` (caption mask), `Veil`, `Tack`, `LabelMark`, `LabelLit`, `draw_button` +
`ButtonGrid` (the unit), `House`, `Strip`, `StitchRun` (with its needle), `Patch`, `Check`, `Ping`, `draw_stitches`,
`draw_needle`. Copied from L025 (via L024 / L023): `Strike`, `Rule`, `Arrow`, `Block`, `Bracket`, `Marker`, `LitTxt`, `Ring`
(`Ring` takes `ry=` for an oval thread loop). Stage 2 added `Piece`, `MonthGrid`, `StitchGrid`, `SplitColumns`, `Glint`,
`Sampler`, `ValueSquare`, `MendPatch`, `Door`, `Loop`; stage 3 `draw_thread`, `PatchDoor`, `RaceThreads`, `XStitch`, `SewnCurve`,
`Wedge`, `YearBars`, `Pocket`, `ButtonDrop`, `VBracket`, `HeadGap` (the docstring lists them all). Worth copying when needed:
L025 `StackBar`, `Ribbon`; L024 `Rail`, `Seal`; L023 `Series`.

### Sizes that read in 16:9 (world px, station zoom 0.90)

Hook question 330; hero numbers 200-260; labels 100-150; headers 110; notes 84-104 (84 is the floor: ≈ 26 px caps at 1080p);
house blocks 380-760 wide; buttons d 86 (gap 20, 10 a row) for ~100 buttons; stitch runs width 24-32 (one year = 50-60 px);
strips 100-330 tall; arrows 20; thread loops (`Ring`) width 16.

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L026_rent_vs_buy/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L026_rent_vs_buy/probe_ch.py 2 --extra 101.5,104    # add in-between moments
python3 films/L026_rent_vs_buy/probe_ch.py 0 --times 95.2,96.0 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L026_rent_vs_buy/probe_ch.py 7                      # the finale (lines 107-108 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L026_rent_vs_buy --t0 80 --t1 150 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
```
Scratch tools (stage 1; they may be gone with the machine): `/tmp/claude-0/s/304593061043/scratchpad/L026/tools/`:
`checks.py PROJECT T0 T1 [step] [maxspeed]` (every text at the camera's holds: EDGE 5 % / 7 %, LOW under 74 %, SMALL under
20 px caps at 1080p, OVER overlaps), `rule4.py PROJECT first last` (+ `checks_lib.py`), `still.py PROJECT OUT t [size]`,
`strips.py PROJECT OUT t0:t1[:n] ...`, `stills.py PROJECT OUTPREFIX t,t,... [size]` (stage 3: several stills, one build),
`frames.py VIDEO OUT t,t,... [cols] [labels]`, `medium_check.py` (Whisper medium.en,
beam 5), `name_test.py` (pronunciation tests), `make_meta.py` (writes meta.json and measures the description as
`pipeline/upload.py` builds it). `scratchpad/L026/make_script.py` + `notes.json` wrote script.json (do NOT re-run for text:
the voice is frozen; it may rewrite hero / typed only, asserting text / spoken / gap_after unchanged).

## Known quirks and traps

- `cond` = Bebas Neue: CAPS ONLY; it HAS "≈ − – · ¢ × ÷"; NO "✓" or "→" (boxes): `items.Check`, `Arrow`.
- skia's `Image.toarray()` returns BGRA by default here: pass `colorType=skia.ColorType.kRGBA_8888_ColorType` (the first quilt
  texture came out with red and blue swapped).
- `Land` / `Num(spin_from=...)` shows marigold-grey "?" figures from `spin_from` until the word: a station can be laid out on
  arrival.
- The board is drawn live every frame (floor, quilt tiles, thread, blocks, labels). `Quilt.lit_s(t)` samples the camera path
  once per process (every 0.05 s; the camera's nearest thread point, never going back): a wide pull-back centred near ANOTHER
  row would sew the thread ahead; keep pull-backs centred on the chapter's own row.
- `LitTxt`'s dim colour must differ from the muslin enough to read as "laid out" but a tease that must be INVISIBLE before its
  word should be a plain `Txt` with `t_in` on the word (a dim LitTxt still shows faintly).
- `StitchRun` draws a needle at the sewing head while it sews (`needle=False` turns it off); `House(lit_t=...)` is pale until lit.
- Kit `Txt` takes no `sfx=`.

## Remaining checklist

- [x] Stage 1: facts, script (lint clean), the voice (built, checked with medium.en, re-voiced where misheard, FROZEN),
      meta.json, photos.json + assets, LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py), chapter 1 built, probed,
      stripped, 720p draft with its frames (24 Dec 2026).
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and
      `fonts/` with the film as soon as possible (the owner's job: this stage does not commit or push; Chatterbox is not
      deterministic across machines).
- [x] Stage 2: chapters 2 and 3 (`chapters/ch02.py`, `ch03.py`), probed, stripped (incl. the turns 1->2, 2->3, 3->4), 720p drafts
      with frames at the hit words; hero/typed of lines 21-53; the ch1 hook loop; STATE.md updated (24 Dec 2026).
- [x] Stage 3: chapters 4 and 5 (`chapters/ch04.py`, `ch05.py`), probed, stripped (incl. the turns 3->4, 4->5, 5->6), 720p
      drafts with frames at the hit words; hero/typed of lines 54-85; photos.json R2; STATE.md updated (24 Dec 2026).
- [x] Stage 4: chapter 6, `chapters/finale.py`, continuity and sound passes (effects: `make_sfx.py` with the word guard, score:
      `make_score.py`), full 1080p render (two halves) and review, captions (`burn_captions_end.py`), `credits.md`,
      `meta.json` `thumb_t` 9.6 and the description (4,667 bytes as built), `tools/film_spec.py` (24 Dec 2026).

