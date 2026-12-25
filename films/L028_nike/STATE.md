# L028_nike: build state (read this first, then LAYOUT.md)

Long cinematic film, 1920x1080, **8:01.7 (481.70 s)**, 93 lines, 1,387 spoken words, 6 takes. "How Phil Knight Built Nike, and
Nearly Ran Out of Cash". Airs Fri 8 Jan 2027, 23:30 IST (a Short on the $50 loan from Knight's father, `films/104_phil_knight/`,
aired 25 Dec: the loan is not in the old research and is NOT mentioned; its cinder-track look is not reused). Remake of the
deleted long video `L015_nike` (owner order: OLD RESEARCH ONLY; no new research). Built in 4 stages by separate agents.
**STATE: FINISHED (stage 4, 25 Dec 2026).** All six chapters and the finale are built, the sound is mixed (THE PATTERN
BENCH's own synthesised effects: a brass die, leather snaps, a mallet's tap on leather, rubber flicks and thuds, an awl
punch, a needle drawing waxed thread, a round knife's snip, pencil on manila, a ring's ting, the gavel's knock, the waffle
iron's clunk, guarded so no effect sits under a word; a quiet pluck / felt-piano / pad / brush score in 4/4 at 96 a minute
that thins under the 1984 slump and resolves on the last word), the full 1080p film is rendered, captioned and reviewed, and
the pipeline files are written (`pipeline/specs/L028_nike.json`, `output/L028_nike.mp4`, `_thumb.png`, `_chapters.txt`).
Read "Done (stage 4)" for chapter 6, the finale, the sound, the render and how to rebuild them. Nothing is uploaded,
scheduled, committed or pushed (upload is the owner's pipeline's job; it airs Fri 8 Jan 2027, 23:30 IST). Earlier: stage 1
(facts, script, the voice (**FINAL, frozen**), metadata, photos, layout, the scaffold and chapter 1), stage 2 (chapters
2-3), stage 3 (chapters 4-5).
Still to do by the owner: commit the voice (`audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`,
`audio/words.json`, `audio/overrides.json`, `audio/voice_check*.json`) and `fonts/` (Chatterbox is not deterministic across machines).

Models for structure: `films/L027_mcdonalds/`, `films/L026_rent_vs_buy/`, `films/L025_credit_cards_business/` (the same 4-stage
plan, the same `ctx` pattern, turns and end-screen method). This film must NOT look like them: it is **THE PATTERN BENCH: a
shoemaker's pattern-cutting bench seen from straight above under one warm lamp: a dark walnut bench top and ONE big
vegetable-tanned HIDE on it (its natural lobed outline), the tools of the trade between the work (beech lasts, an awl, a
round knife, a spool of blue waxed thread, a pricking iron, brass tacks, leather offcuts, rubber sole sheets, a hammer, a
rotary punch); the stations are manila PATTERN CARDS laid on the hide, one ROW of six per chapter (odd rows left -> right,
even rows right -> left); the path is ONE SEAM under every row, pricked into the hide and STITCHED IN BLUE WAXED THREAD
behind the camera, a steel harness needle leading; dark leather chapter TAGS at the row ends, payoffs stamped by a brass
die in cream foil; ONE accent, BLUE (Blue Ribbon blue: cash, the key figure)**. The unit: **ONE STUD of a rubber sole
sheet** (Bowerman's waffle idea, drawn generic) = **$1,000 / $1 MILLION / $1 BILLION**, always stated on the card; the
materials code the money: **BLACK RUBBER = sales, BLUE = cash / the key figure, GUM RUBBER = owed / tied up / borrowed, a
PUNCHED HOLE = cash that is not there, PENCIL = laid out**. See LAYOUT.md.

## Done (stage 4, 25 Dec 2026): chapter 6, the finale, continuity, sound, render, thumbnail, pipeline files

### What chapter 6 contains (`chapters/ch06.py`, row 6, travelled LEFT: 6A at x = 27,000 ... 6F at x = 0; read its docstring)
- The 22 lines are re-cut from LAYOUT's plan so that the twelve lesson lines get two cards: A 70-72, B 73-74, C 75-77, D 78-79,
  E 80-83, F 84-91 (15.4 / 10.6 / 17.9 / 8.7 / 17.3 / 39.4 s). Every callback of the plan is kept (only the letters moved: the
  brief's "6D" 46.4-stud sheet is on 6C, its "6E" class chips on 6D, the swing tag on 6C).
- A (70-72), laid out at `L(70) − 0.6`, answering 5F's ? at once: P07 (a Nike store, Canada) with the blue tag JUNE 2017 on
  "announced" and the 10-K's own name for the push, 'CONSUMER DIRECT OFFENSE' (attributed: NIKE 10-K, FISCAL 2017 (ITS WORDS)),
  in blue on "push"; NIKE DIRECT on "directly", ITS OWN SHOPS + ITS APP on "stores"; three strips of 25 studs (EACH STRIP =
  100% OF THE NIKE BRAND'S REVENUE · ONE STUD = 4% · BLUE = SOLD DIRECT · BLACK = THE REST) laid out in pencil and set down on
  their words: FISCAL 2017 28% on "twenty-eight", 2024 44% on "forty-four", 2026 39% on "thirty-nine" (2024's level stays in
  pencil on the 2026 strip; a dashed blue mark drops from it on "slipped"). The reversal is shown as the filings state it.
- B (73-74): a RECREATED 10-K page (`FilingPage`, R4: serif type, FORM 10-K, a blue FISCAL 2026 index tab, grey rows; the only
  other words are the filing's own: "Repositioning NIKE Brand Digital as a full-price platform and reinvesting in wholesale
  distribution"), a pencil bracket on "report", the passage highlighted line by line on "online" / "full-price" /
  "reinvesting" / "wholesale"; right FISCAL 2026 VS 2025 at ONE STUD = $1 BILLION · AS ON CARD 1A (the unit back to frame 0's):
  WHOLESALE $27.5B (27.5 black studs; its 1.6 studs over 2025 set down on "rose"), +6% on "six"; NIKE DIRECT $17.7B (18.8 blue
  studs, the last 1.1 back to pencil on "fell"), −6% on "six"; FISCAL 2025: WHOLESALE $25.9B · NIKE DIRECT $18.8B, PENCIL =
  THE CHANGE.
- C (75-77): 1A's sheet again (46.4 black studs, ONE STUD = $1 BILLION · THE SHEET OF CARD 1A); $46.4B on "forty-six" (REVENUE ·
  YEAR ENDED MAY 31, 2026 on "revenue"; FY2024 $51.4B · FY2025 $46.3B); PROFIT on the same scale: FY2024 5.7 blue studs
  ($5.7B), FY2026 3.1 set in blue on "three" ($3.1B), the rest of 2024's in pencil, −45% on "forty-five" (IN TWO YEARS);
  line 77: 5E's swing tag swings in on "bet" (THE BET, 1984) and JORDAN BRAND lands on it on "Brand"; the first 7.0 studs of the
  sheet turn blue with a loop and $7.0B lands on "seven"; ≈ 15% (OF ALL SALES) on "fifteen".
- D (78-79): P08 (the Nike World Campus sign) with the blue tag PHIL KNIGHT · 'OUR CHAIRMAN EMERITUS' (the 10-K's words) on
  "chairman"; WHO CONTROLS NIKE: 5B's chips (CLASS A lit on "Class", CLASS B tan); CLASS A STOCK = 100% as a leather strip
  (`ShareBar`): a blue thread is sewn along 79% of it, ≈ 79% on "seventy-nine", SWOOSH, LLC · FORMED BY KNIGHT on "company"
  (OF CLASS A · JUN 30, 2026); four seats (`Seats`, FOUR SEATS: A PICTURE, NOT THE BOARD'S SIZE), three lit one by one on
  "three-quarters": 3/4 OF THE SEATS · ELECTED BY CLASS A.
- E (80-83): THREE LESSONS (SINCE 1964 · 60+ YEARS on "sixty"; FOR EDUCATION ONLY · NOT INVESTMENT ADVICE); three chestnut
  leather lesson tags laid out: 1 · CASH FIRST (lit on "one"), 2 · A NAME IS EARNED, 3 · NEVER ONE SOURCE (lit on F). Lesson
  one: card 4C again (CARD 4C, AGAIN · STILL PROFITABLE on "growth"; 20 studs, 15 blue, the steel punch through the last five
  on "cash": $5,000 SHORT · THE EXAMPLE · ONE STUD = $1,000); TIED UP · MAY 31, 2026: 13.4 GUM studs set down with = $13.4B on
  "thirteen" (ONE STUD = $1 BILLION · GUM = TIED UP), INVENTORY $7.5B on "unsold", OWED BY STORES $5.9B on "bills"; CASH, THEN
  GROWTH on "before" (ten pencil studs: four set blue on "cash", six black on "growth"); chips SIDE BUSINESS (1F's) on "side",
  HOUSEHOLD on "household".
- F (84-91), two half-card close-ups (blocks 1,520 / 1,440 x 965 world px, zoom ≈ 1.49; asserted: the other half never enters a
  close-up), then the whole card. RIGHT half (84-86): 2 · A NAME IS EARNED on "two" (FOR EDUCATION ONLY / NOT INVESTMENT
  ADVICE); 2C's $35 invoice (INVOICE: RECREATION; written already: no figure ever half-written) and 5C's plain ring; $35 lands
  on "thirty-five" with a blue ring on the invoice (THE LOGO'S FEE on "Swoosh"); a blue thread 1971 → 2026 drawn and 55 YEARS
  on "fifty-five"; PRODUCTS · ATHLETES on "products"; YOUR REPUTATION on "reputation", CHEAP AT FIRST on "cheap", a leather
  strip sewn stitch by stitch from "builds" to "promise" (`StitchRow`, A STITCH PER PROMISE KEPT). LEFT half (87-88): 3 ·
  NEVER ONE SOURCE on "three"; 1971 · BLUE RIBBON on "Blue": studs tied by 1F's blue threads to ONITSUKA · ONE SUPPLIER, cut by
  2A's round knife on "turned" (the chip goes pale); YOUR INCOME on "income" (threads to EMPLOYER / CLIENT, lit on
  "employer"); a second, thinner thread to SOURCE NO. 2 on "second"; SMALL IS FINE on "small". Then the pull-back (the band is
  laid out as it starts; the two halves sink back under a feathered veil, their tags and disclaimers stay bright): HINDSIGHT
  stamped in brown ink on "hindsight", SIMILAR BETS SANK OTHERS on "companies", A SURVIVOR'S STORY, NOT A RECIPE on "failed";
  the people as chips on their words: LUCK, PATIENT LENDERS, KNIGHT, BOWERMAN, DAVIDSON, NISSHO IWAI (on "Japanese"), THOUSANDS
  MORE (≈ 73,000 PEOPLE WORK AT NIKE TODAY · NIKE 10-K · FISCAL 2026); NO LONE GENIUS on "genius"; a blue stitched loop round the
  chips and A TEAM in blue on "team"; the blue arrow out LEFT. The last key is `E(91) + 0.2` (A TEAM lands on the line's last
  word; the finale's turn is shifted to match).

### The finale (`chapters/finale.py`, from E(91) = 462.50 to the last frame at 481.70)
- The turn onto U6: `finale.py` moves U6's stamp (its Flash and shakes) from `ctx.t_final` to `E(91) + 0.70` = 463.20, as the
  camera arrives from 6F (chapter 6's last key is E(91) + 0.2, a 0.75 s glide); the tag is held 463.45-463.95 (zoom 0.62-0.63,
  leaning toward the hide's centre): VI · THE LESSONS / GROWTH EATS CASH · A BRAND IS EARNED / NEVER ONE SOURCE.
- The lift-off 463.95 -> 465.65 (= L(92) − 0.45): ONE zoom about a fixed point (16 keys, smoothstep in log zoom) to the whole
  hide at `ctx.Z_END` 0.0381, its centre at 30.5 % / 37 % (6.5-54.5 % across, 17-57 % down). Every card's small type fades from
  t_go + 0.25 (Txt / Num / Tag, the U payoffs, ink stamps and name plates fade; Chip / LeatherTag / SwingTag / ShareBar keep
  their leather, only their type fades through the new optional `type_out`); 1B's blue tag THE GROWTH TRAP stays.
- Line 92: on "fast" card 1A glows (`CardGlow`). Line 93: on "pays" a blue light runs the whole seam end to end in 2.6 s
  (`SeamRun`) and leaves it stitched brighter; on "gap" card 4A (THE CASH GAP) glows; on "trap" 1B's tag glows and 1A pulses.
- After the last word (E(93) + 0.25 = 475.04): the closing line under the hide, 28 px caps at 1080p, two rows (FOR EDUCATION
  ONLY · NOT INVESTMENT ADVICE / NOT AFFILIATED WITH NIKE) at 64.5 % and 70 % of the height, left of 56 % (asserted). The hold:
  a 1.2 % push-in about the hide's centre; `film.fade_out` 0.6. Asserted: the hide's right edge, every glow, the seam and the
  closing rows stay left of 56-57 %.

### Continuity pass
- `scratchpad/L028/tools/checks.py films/L028_nike 347 482 0.2`: **0 findings** (603 hold times over chapter 6, the turn and the
  finale); `... 0 347 0.25`: 0 findings (the earlier chapters after stage 4's changes). Fixed on the way: 6B's source note and
  2025 legend shrank under 20 px caps (split / full width), 6D's ≈ 79% sat on its label and OF THE SEATS ran past 95 % (re-laid
  out), 6F's disclaimers touched the 7 % line in the close-ups (lowered), 6F's right half ran under the 74 % line (the halves'
  blocks re-spaced to 965 px), WHAT GAVE IT VALUE shrank under 20 px (now PRODUCTS · ATHLETES under 55 YEARS). Found by eye in
  the probes: 6C's swing tag crowded the sheet (now the middle column, the sheet lower), 6E's CASH, THEN GROWTH ran into its
  chips, 6F's CHEAP AT FIRST ran into the stitch line, the hindsight veil showed a hard seam (`Veil(feather=)`), CLASS B read
  as missing (now tan), the team loop crossed the note.
- `rule4.py films/L028_nike 1 93`: nothing. The extended check (`scratchpad/L028/s4/rule5x.py 69 93`: chips, leather tags,
  swing tags, the share strip, stamps, the invoice and the page's own words; text and spoken, digits kept): nothing. Rule-5 traps
  avoided while writing: "its own stores and app" (70) -> ITS OWN SHOPS + ITS APP; "of Nike Brand revenue" (71) -> EACH STRIP =
  100% OF THE NIKE BRAND'S REVENUE; "the year to May" (75) -> YEAR ENDED MAY 31, 2026 (SRC_K26's "YEAR TO MAY 31" is not used on
  6C); "Class A shares" (78) -> CLASS A STOCK; "Class A holders" / "of the board" (79) -> ELECTED BY CLASS A / 3/4 OF THE SEATS;
  "growth eats cash" (81) -> 1 · CASH FIRST; "a brand is earned" / "earned, not bought" (84) -> 2 · A NAME IS EARNED; "years of
  products and athletes" (85) -> PRODUCTS · ATHLETES; "cheap to start" / "keep a promise" (86) -> CHEAP AT FIRST / A STITCH PER
  PROMISE KEPT; "one employer or one client" / "a second source" / "even a small one" (88) -> EMPLOYER / CLIENT / SOURCE NO. 2 /
  SMALL IS FINE; "the same risks and failed" (89) -> SIMILAR BETS SANK OTHERS; "luck, patient lenders" (90) -> two chips; "Not
  one genius. A team." (91) -> NO LONE GENIUS + A TEAM (two items, no 3-word run).
- `make_beats.py`: 0 warnings (hero / typed of lines 70-93 rewritten to what is built by `scratchpad/L028/tools/heroes_s4.py`;
  text / spoken / gap_after / id / fact_notes and lines 1-69 asserted unchanged). The voice files' md5 (takes, narration,
  timing, words, overrides, segments) checked unchanged against `scratchpad/L028/s4/voice_md5_before.txt`.
- Probed: `out/contact_ch06.jpg` (a still per line + in-between moments), `out/contact_ch07.jpg` (the turn, the lift-off, the
  end screen), `out/strips_ch06.jpg` (the turn 5->6, every glide of chapter 6, the right -> left half pan, the pull-back, the
  turn onto U6 and the lift-off: the hide and its tools between the cards, the needle leading, no empty frame).
- Chapter 1 (the thumbnail, see below): the $35 and its label a little bigger (255 / 112 world px) and a short still hold at the
  closest framing the 5 % margins allow at the end of line 3 (two identical keys at `W(3, "thirty") + 0.30` and `E(3) + 0.06`;
  `checks.py ... 0 20 0.1`: 0 findings).

### Sound pass
- Effects (`finale._sound` builds the whole cue list from the items' own cues, re-voiced by the ITEM that makes them; `render.py
  --cues` writes `sfx_cues.json`; `make_sfx.py` synthesises THE PATTERN BENCH's sounds and writes `audio/sfx.wav` +
  `sfx_cues_final.json`): **224 cues, 0.47 a second** (glide 43, tap 39, studs 35, pencil 29, snap 26, marker 8, die 7, punch
  7, flick 7, stamp 5, zip 4, slide 2, snip 2, and one each of clunk, knock, ting, peel, pour, tumble, stitches, riser,
  seamrun, mallet). The kinds: U tags / brand tag = a brass **die** (LabelMark + Flash merged); ink stamps = a rubber **stamp**;
  labels lit, chips, the J numerals, seats = a soft mallet **tap** on leather; leather tags = a leather **snap**; stud sheets set
  down = a run of soft rubber **studs**; studs that travel = rubber **flicks**; the steel punch = an awl **punch**'s click; the
  round knife = a **snip**; threads, the share strip, the stitch row = a needle drawing waxed thread (**zip**, **stitches**);
  the gold ring = a soft **ting**; the gavel = a wooden **knock**; the waffle iron = a metal **clunk** (and a **pour**); the
  peeled sheet = a sticky **peel**; 5D's falling studs = a rubber **tumble**; lines and arrows = **pencil**; highlighters =
  **marker**; camera glides = the needle's thread drawn through leather (**glide**). Restrained: never two of a kind within 0.25 s
  (taps / snaps 0.6 s, markers 0.5 s, glides 1 s), never two hits within 0.12 s, textures at half gain while the narrator speaks.
  The finale: a soft riser under the lift-off, a long thread drawn the length of the seam under the light (**seamrun**), taps as
  1A / 4A / 1B glow, a last mallet tap as the closing line appears.
- **The voice always wins (`make_sfx.py`'s guard, L025-L027's method)**: every spoken word vs the effects as mixed plus the ducked
  score of the last mix, in the voice's 1-4 kHz band; cues under a word with less than 8 dB are turned down (8), cues pushed
  under 0.03 left out (1).
- Score (`make_score.py`): a workshop at dawn, a runner's even stride, its own character (not L027's 84-bpm mallet ostinato, not
  L026's 3/4, not L025's pulse): a steady 4/4 at 96 a minute in D major; a PLUCKED arpeggio (nylon / harp-like: additive
  strings whose upper partials die fast) in eighth notes through the chord with the bass string on beat 1; warm FELT-PIANO chords
  every two bars (three detuned strings, a muffled hammer); a low PAD; a soft BRUSHED tick on 2 and 4 (filtered noise under 2.6
  kHz). One progression per chapter (I D Bm7 Gmaj7 Asus4-A · II Bm7 G D/F# A · III G A F#m7 Bm7 · IV Em7 Bm7 Gmaj7 Asus4-A · V
  D A/C# Bm7 G Em7 F#m7 G A · VI Bm7 G D A Em7 G Asus4-A A), swelling in after each chapter's first line and dying away inside
  the turn (the die is heard alone). Under the 1984 slump (5D, 307.9-319.4 s) it thins: no brushes, the arpeggio on the beats
  only, Bm7 / Em7, no piano. The finale lifts a little (the pad opens under the lift-off on Gmaj7, then G | Em7 | Asus4-A with
  the arpeggio doubled an octave up) and lands on D exactly on the last word ("trap", 474.42 s): a rolled pluck chord, a
  felt-piano D chord, the pad held through the end screen, 5 dB lower once the voice ends, a last quiet echo, fading over the
  last 2.2 s with the picture. The strings keep no partial above 2.2 kHz, the bed is low-passed at 2.8 kHz (energy above 4 kHz:
  5e-12 of the total), an 8 dB pre-duck from 0.35 s before every line, and under every word the bed's band above 900 Hz steps
  down a further 10 dB (a first pass with brighter plucks and brushes left 12 words under 6 dB, all under the score: fixed).
- Mix: `mix_soundtrack.py --project films/L028_nike --music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3
  --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4 --stems` -> **-15.0 LUFS integrated, true peak -1.8 dBTP (sample peak
  -1.78 dBFS, flat factor 0: no clipping), LRA 2.8**; the ducked score stem -36.9 LUFS (felt, not followed). Per word (scratch
  `scratchpad/L026/tools/word_mask.py`: voice vs effects + score in 1-4 kHz): **0 of 1,386 words under 6 dB**, 5 under 8 dB
  (6.8-7.9), 15 under 10 dB.

### Unsure (stage 4)
- Judged without playback (none possible here): the effects and the score by measurement only (levels, the voice band per
  word, Whisper on the mix). The bench's sounds and the pluck / felt-piano / pad / brush score are new syntheses, kept soft
  (effects 0.10-0.42 before the -8 dB bus; the score stem -36.9 LUFS).
- The stations of chapter 6 are re-cut from LAYOUT's plan (A 70-72 ... F 84-91) so the lessons get two cards; the brief's card
  letters for the callbacks (6D's sheet, 6E's chips) now sit on 6C / 6D.
- 6A's strips use a share unit (ONE STUD = 4% of that year's NIKE Brand revenue: 7.04 / 10.91 / 9.80 studs of 25, asserted),
  said on the card. 6B's pencil studs show the change from fiscal 2025 (both years are the FY2026 10-K's).
- 6C: "the Jordan bet?" brings back 5E's swing tag as THE BET, 1984 (the signing year, as 5E dated it).
- 6D: CLASS A / CLASS B are 5B's chips; the four seats are a picture of three-quarters (FOUR SEATS: A PICTURE, NOT THE BOARD'S
  SIZE). The tag quotes the 10-K's "our Chairman Emeritus".
- 6E: SINCE 1964 · 60+ YEARS reads line 80's "more than sixty years" from the handshake (1964) to fiscal 2026 (asserted ≥ 60).
- 6F: THOUSANDS MORE is backed by the old spec's ~73,000 employees ([K26]); the hindsight band carries no figure (SIMILAR BETS
  SANK OTHERS / A SURVIVOR'S STORY, NOT A RECIPE restate line 89). The $35 invoice on 6F arrives already written (a callback).
- The thumbnail framing changed chapter 1 a little (a 7 % push-in and a still hold over the last 0.5 s of line 3; the $35 and its
  label about 10-20 % bigger from frame 0); the opening still plays the same.

### Added in stage 4
- `chapters/ch06.py`, `chapters/finale.py` (with `_sound`, the film's final cue list), `make_sfx.py` (THE PATTERN BENCH's sounds
  and the word guard), `make_score.py` (the pluck / felt piano / pad / brush score), `burn_captions_end.py`, `sfx_cues.json` /
  `sfx_cues_final.json`, `credits.md` (rewritten).
- `items.py` (docstring): `FilingPage`, `ShareBar`, `Seats`, `StitchRow`, `SeamRun`, `CardGlow`; optional `.type_out` on Chip /
  LeatherTag / SwingTag (default None: unchanged), `Veil(feather=)` (default 0: unchanged).
- `facts.py` stage-4 block (all asserted; `python3 facts.py` passes; the first 482 lines identical to stage 3's): the June 2017
  words checked against the docstring, `STRIP_N` / `STRIP_UNIT` / `DIRECT_STUDS`, `K26_QUOTE` (checked against the docstring),
  `WHOLE25/26_STUDS`, `DIRECT25/26_STUDS`, `WHOLE_CHG_S` / `DIRECT_CHG_S`, `WHOLE25_S` / `DIRECT25_S`, `UNIT_BACK`, `FY_END_S`,
  `REV_PAST_S`, `NET24/26_STUDS`, `JORDAN_STUDS`, `JORDAN_SHARE_LONG`, `SWOOSH_LLC_DATE`, `BOARD_PIC`, `INV_STUDS` / `AR_STUDS`,
  `TIED_DATE`, `SINCE_S`, `YEARS_SPAN_S`, `EMP_S`, `TEAM`, `CLOSE_1` / `CLOSE_2`. The verbatim model block and the earlier
  asserts are untouched.
- `chapters/ch01.py`: the thumbnail's hold and the bigger $35 / label (see Continuity pass).
- `script.json`: `hero` / `typed` of lines 70-93; `beats.md` re-made (0 warnings). `LAYOUT.md`: ch6 and the finale marked built,
  the photo table (P09 / P10 out), R4. `photos.json`: P09 / P10 out, R4 (the 10-K page) added, R0b / R1 extended, P07 / P08
  "what" updated. `meta.json`: `thumb_t` 14.5, the thumbnail and end-screen notes.

### Rebuild (stage 4's commands)
```bash
cd /home/user/money-channel
P=films/L028_nike; S=.claude/skills/cinematic-film/scripts
MIX="--music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4"
python3 $S/render.py --project $P --cues                       # sfx_cues.json (finale._sound builds the list)
python3 $P/make_score.py                                       # audio/score.wav
rm -f $P/audio/sfx.wav                                         # the first mix: voice + score only, for the guard's stem
python3 $S/mix_soundtrack.py --project $P $MIX --stems
python3 $P/make_sfx.py                                         # audio/sfx.wav (+ the word guard -> sfx_cues_final.json)
python3 $S/mix_soundtrack.py --project $P $MIX                 # audio/mix.m4a
for p in "A 0 160" "B 160 320" "C 320 481.699"; do set -- $p    # three parts, one at a time (video only, 3 workers)
  python3 $S/render.py --project $P --size 1920x1080 --t0 $2 --t1 $3 --workers 3 --out <scratch>/part_$1.mp4; done
# join the parts (ffmpeg concat, -c:v copy) and mux audio/mix.m4a (-c:a copy) -> out/final.mp4
python3 $P/burn_captions_end.py --project $P --video out/final.mp4 --audio audio/mix.m4a --style highlighter \
    --out out/final_captions.mp4 --workers 3
python3 $S/burn_captions.py --project $P --srt-only --out out/captions.srt
python3 tools/film_spec.py $P
```
(`tools/film_build.sh ... final` would drop this film's sounds, the score and the end-screen caption placement.)

### Whisper on the final mix
- Whisper **medium.en, beam 5** on the final mix, line by line (scratch `scratchpad/L028/s4/mix_check.py`: `audio/mix.m4a`
  decoded to a 16 kHz wav, read with soundfile, the numpy array passed to faster_whisper; the same cut and scoring as
  `audio/voice_check_medium.json`): mean match **0.989** (the voice checks re-scored the same way, medium.en where it exists
  and small.en elsewhere: 0.994); 81 lines ≥ 0.97 (voice: 85). The four lines more than 0.05 under their voice score are
  Whisper's reading of the bare voice itself: cut from `audio/narration.m4a` the same way, medium.en hears line 79 "holder
  select" (the mix: "holders select"), 23 "nightmare" (the mix: "night-met"; both homophones of "Knight met"), 33 "a soul
  covered" (sole), and 45 "upfront" (formatting) (scratch `s4/recheck.py`: voice / voice + score / mix): no effect or score
  sits on a word.

### Render and review
- Render: `render.py --size 1920x1080 --workers 3` in three sequential parts, each its own background job (0-160 s, 160-320 s,
  320-481.699 s; video only; scratch `scratchpad/L028/render/part.sh`, started with `nohup setsid`): 1,703 s + 1,778 s + 1,788 s
  (0.9-1.1 frames/s a worker: holds about 0.5 s a frame, glides more), joined losslessly (concat), `audio/mix.m4a` muxed in
  (stream copy) -> **`out/final.mp4`: 14,451 frames, 481.70 s (8:01.7), 1920x1080, 30 fps, 1.57 GB, -15.0 LUFS, -1.8 dBTP**.
  The parts and chunks deleted.
- Captions: the kit's highlighter, burned by **`burn_captions_end.py`** (L025-L027's method: the skill's burn_captions.py
  imported unchanged plus one patch: caption chunks that start inside the end screen, lines 92-93, are centred under the hide at
  30.5 % across, asserted inside 4-58 %) -> `out/final_captions.mp4` (981 s, 1.17 GB, 14,451 frames); `burn_captions.py
  --srt-only` -> `out/captions.srt` (213 cues).
- Reviewed on the render (sheets kept in `out/`): `review_sheet24.jpg` (24 evenly spaced frames, 10.0 ... 471.0 s: every card
  laid out, nothing cut, the finale composed), `review_turns.jpg` (the five turns U1 -> J2 ... U5 -> J6: the payoff stamped and
  readable, the seam round the corner, the numeral foil-stamped), `review_finale_render.jpg` (the E -> F glide into the
  close-up, the right -> left half pan, the pull-back with the band, 6F's last frame, the U6 stamp and hold, the lift-off, the
  end screen from 465.7 s, the glows on 1A / the seam / 4A / 1B's tag, the closing line, the fade), `review_captions.jpg` (the
  captioned film incl. the end-screen captions under the hide), `scratchpad/L028/s4/partA_sheet.jpg` / `partB_sheet.jpg`
  (frame 0, the thumbnail frame at 14.5 s, the turns I -> IV on the parts). Found and fixed before the final render (in the
  probes): see "Continuity pass"; nothing new was found on the render, so no part was re-rendered.
- **End screen, measured** (scratch `scratchpad/L026/tools/endcheck.py`, the right 40 %, full height, every 0.5 s from 465.699 s
  to the end, 32 frames): `out/final.mp4` max luminance 47, max channel spread 22 (the walnut's own warm grain: mean RGB 26 / 17
  / 12.5), no pixel brighter than luma 60; `out/final_captions.mp4` the same (47 / 22 / 0). The hide spans 6.5-54.5 % across,
  17-57 % down; the closing rows 6.9-42 % across.
- Audio on the render: sample peak -1.78 dBFS (no clipping; astats flat factor 0), -15.0 LUFS, LRA 2.8; the ending clean: the
  voice ends at 474.79 s, the D chord holds about -26 dBFS (rms) and falls to -37 dBFS by 480.5 s, -87 dBFS over the last 0.4 s.

### Thumbnail and pipeline
- `meta.json` `thumb_t` = **14.5** (stage 1's 14.2 checked: everything landed, but at 540 px wide the $35's label THE LOGO'S
  DESIGN FEE · 1971 was about 8 px caps). Now the hook is framed closer at that moment: chapter 1 holds 1A still from 14.25 to
  14.72 s at the closest framing the 5 % margins allow (zoom 1.0, every text of 1A inside, `checks.py ... 0 20`: 0 findings),
  and the $35 / its label are 255 / 112 world px (were 230 / 92). The frame: $46.4 BILLION / NIKE'S SALES · FISCAL 2026 beside
  the 46.4-stud sheet, $35 / THE LOGO'S DESIGN FEE · 1971 landed, the invoice visible, no motion. `output/L028_nike_thumb.png`:
  1440 x 810, 1.66 MB (< 2 MB; film_thumb.py shrank it). Looked at full size and at 540 / 320 px wide: $46.4 BILLION, $35 and
  THE LOGO'S DESIGN FEE · 1971 read at 540 px (about 32 / 26 / 11 px caps); the sheet reads at 320. Its lower fifth is the hide
  and the seam (the caption band).
- `meta.json`: `thumb_t`, the thumbnail and end-screen notes (the thumbnail block's text and photo are the old spec's; P01 is
  shown in the film, so its credit appears once). The description is unchanged (2,644 bytes before credits and chapters; its
  "the invoice, the term paper and the other documents shown are recreations" covers the 10-K page). As `pipeline/upload.py`
  `build_body(spec, chapters=<chapters.txt>, privacy="private", publish_at="2027-01-08T18:00:00Z")` builds it from the spec
  film_spec.py wrote (the 15 chapters + the 8 photo credits at the FULLEST level with the license links, the AI line, the
  subscribe line, 5 hashtags -> 4): **4,510 bytes** (level 0 forced gives the same text; scratch `scratchpad/L028/s4/
  measure_desc.py`; P09 / P10 out freed 290 bytes from stage 1's 4,800); the pt / id / de / fr / es localizations keep the full
  English description (4,929 / 4,918 / 4,941 / 4,993 / 4,947 bytes; hi falls back to summary + subscribe, 815).
- `photos.json`: P09 and P10 removed (never used; their assets stay in `assets/photos/`); R4 (the 10-K page) added; R0b's "what"
  / "where" extended to stage 4's drawings, R1's "where" to 6F. Photos used: P01-P08 (all CC BY 2.0). `credits.md` rewritten
  (the photos with title, creator, licence, source and where they appear; R0-R4; the synthesised sound, score and voice; the
  fonts).
- `python3 tools/film_spec.py films/L028_nike` -> `pipeline/specs/L028_nike.json` (title 54 characters, 101 scenes = 93 lines + 8
  photos), `output/L028_nike.mp4` (re-encoded crf 21 from the captioned master: 691 MB, 481.7 s, 1920x1080, 11.5 Mb/s, 14,451
  frames), `output/L028_nike_thumb.png`, `output/L028_nike_chapters.txt`: 15 chapters, the first at 0:00, the shortest 11 s (The
  Jordan bet): 0:00 $46 billion, from a car trunk · 0:15 The growth trap · 0:33 Phil Knight's Stanford question · 1:05 Year one:
  $8,000 · 1:34 The breakup with Onitsuka · 1:54 The $35 logo · 2:28 Bowerman's waffle iron · 3:04 The lawsuit, and sales take
  off · 3:28 Growing broke: the cash gap · 4:08 The 1975 cash crisis · 4:34 Going public in 1980 · 5:19 The Jordan bet · 5:30
  The 'banned' shoe myth · 5:49 Nike today · 6:44 Three lessons. `pipeline/specs/L015_nike.py` / `.json` untouched.
- Disk: the render parts and chunks, the caption chunks, the 720p drafts `out/draft_ch0*.mp4` and the score stem
  `audio/mix_music.wav` deleted; kept `out/final.mp4` (the clean master, the thumbnail's source), `out/final_captions.mp4`,
  `out/captions.srt`, the contact sheets, strips, draft frame sheets and `out/review_*.jpg`.

## Done (stage 1, 25 Dec 2026)

- `facts.py`: a header (the remake statement, the HONESTY NOTES, the old spec's docstring verbatim: every source comment
  [K26] [K24] [K17] [NHS] [NSW] [NMS] [PAT] [IDCH] [AP81] [KGW] [SD] [CPX] [FOOL] [CNBC] and its "Left out" note), then
  **lines 50-113 of `pipeline/specs/L015_nike.py` copied VERBATIM between the two `====` markers: THE MODEL BLOCK**
  (imports, constants, derived values, the illustrative cash example, every assert, the summary print; checked with
  `diff`); then its LOOPS (a record of the old chapter endings), SOURCES and DESCRIPTION, verbatim (its scene-list asserts
  are not applicable and are named as such); below them the film-only stage-1 block (all asserted): `B()` / `M()` /
  `USD()` / `PCT()` / `N()` formatters; the unit (`STUD_K` / `STUD_M` / `STUD_B`, `UNIT_K/M/B` = ONE STUD = $1,000 / $1
  MILLION / $1 BILLION, `studs()`, `REV26_STUDS` 46.398, `SALES64_STUDS` 8, `SALES65_STUDS` 20, `STAKE_STUDS` 0.5,
  `EARLY_STUDS` 1.96 / 5 / 14 / 28.7, `FY81_STUDS` 457.7, `SPECK` (1964's $8,000 = 1/5.8 millionth of fiscal 2026));
  dated source labels (`SRC_K26` ... `SRC_CNBC`, `RECREATION`, `NO_INFL`, `FY_NOTE`, `EXAMPLE_NOTE`, `NOT_ADVICE`,
  `MODERN_REISSUE`); every on-screen string of ch1 (`REV26_S` $46.4B, `HOOK_BIG`, `HOOK_KICK`, `SWOOSH_S` $35,
  `SALES64_S` / `SALES65_S`, `PAIRS64_S`, `PER_PAIR_S` ≈ $6 A PAIR ($6.15), `X65_S` ×2.5, `STAKE_S` $500, `HANDSHAKE_S`,
  `CAGR_S` ≈ +83% A YEAR, `S72_S` $2.0M, `S81_S` $457.7M, `OFFER_S` 51%); ch2-6: the voice's figures, asserted now so later
  stages only lay them out (`FIRST_SHOE_S` $16.95, `SETTLE_S` ≈ $400,000, `S74_S` / `S76_S` / `S77_S`, the example `EX` /
  `EX_S` / `EX_STUDS` (10 out, 15 back, +5, 20 needed, 5 short), `IPO_S`, `IPO_SHARES_S`, `X77_81_S` ×16, `NI77_S` / `NI81_S`,
  `PROFIT84_S`, `QLOSS84_S`, `LAYOFFS_S`, `DIRECT_S` 28/44/39%, `WHOLE26_S` / `DIRECT26_S`, `NET_S`, `PROFIT_DROP_S` −45%,
  `REV_S`, `JORDAN_S` $7.0B / `JORDAN_SHARE_S` 15%, `SWOOSH_LLC_S` ≈ 79%, `BOARD_S` 3/4, `INV_S` + `AR_S` = `TIED_S` $13.4B,
  `YEARS_S` 55 YEARS, "more than sixty years"); `CHAPTERS` (the J tags), `PAYOFF` (the U tags), `DISCLAIMER`. `python3
  films/L028_nike/facts.py` re-runs every assert (all pass; it prints the old spec's summary line).
- `script.json`: 93 lines in 6 takes (= the 6 chapters; lines 92-93 are the finale, inside take 6), `text` / `spoken` /
  `hero` / `typed` / `gap_after`, and 25 `fact_notes` (the remake statement, the old spec's title and its source comments
  verbatim, the honesty notes, the arithmetic, the dating, the quotes, what changed from the old video incl. the three
  re-wordings, the pronunciation tests). Lint: 0 warnings; `beats.md` is timed (8:01.7). Generated by
  `scratchpad/L028/make_script.py` + `notes.json` + `gaps.py` (scratch; do NOT regenerate text: the voice is frozen);
  hero / typed of lines 1-18 rewritten to what chapter 1 builds by `scratchpad/L028/tools/heroes_s1.py` (it asserts text /
  spoken / gap_after unchanged); lines 19-93 carry stage 1's plan (LAYOUT.md).
  Story (only forward after the hook): the hook (last year Nike sold about $46 billion; it started with one man selling
  Japanese running shoes from his car trunk; the $35 logo invoice; YET for years it kept running short of cash, not
  because sales fell: they nearly doubled every year; its only supplier turned on it, even its bank gave up on it, Knight
  writes; how does a business grow that fast and still nearly go broke? a trap that can catch your money too) · I THE
  SHOE DOG 1962-65 (the Stanford question; Onitsuka Tiger rights for the western US; Blue Ribbon Sports named; Bowerman;
  the handshake Jan 25, 1964, $500 each; the trunk of the Plymouth Valiant (in his telling); 1964: 1,300 pairs, $8,000,
  about $6 a pair; 1965: $20,000, 2.5x; a side business, Knight's day job incl. teaching accounting at Portland State;
  every shoe from one supplier -> "That was about to become a problem.") · II THE BREAKUP, AND A $35 LOGO 1971 (the 51%
  offer, per the lawsuit's records; his own factories; Nissho Iwai starts financing the orders (planted for IV); the logo
  from Carolyn Davidson; her invoice $35; "Well, I don't love it, but it will grow on me" as Nike tells it; named after the
  Greek goddess; the first shoe with the logo: a soccer boot made in Mexico, $16.95; loop: "That idea started in a
  kitchen.") · III THE WAFFLE IRON 1971-75 (Bowerman tinkering in Eugene; the urethane in the waffle iron, 1971; glued shut,
  the wedding present; a sole of square studs; the Moon Shoe at the 1972 Olympic trials; that year about $2M; the patent
  filed that August, granted Feb 1974; that same year the breakup ended in court, the judge sided with Knight; about
  $400,000 reported; sales that year about $5M; 1975 the Waffle Trainer, "first blockbuster"; loop: "So why did Knight
  keep running out of money?") · IV GROWING BROKE (the trap: factories paid months before stores pay; the illustrative
  $10 / $15 example: 1,000 pairs, $10,000 out, $15,000 back, $5,000 profit; next year 2,000 pairs, $20,000 needed, $15,000
  on hand: profitable and $5,000 short; Knight describes the squeeze in Shoe Dog; borrowing; in his telling the bank dropped
  the company in 1975 and Nissho Iwai paid it off; sales $14M (1976), $28.7M (1977); borrowing kept it alive, the lasting
  fix is different: "You sell a piece of it.") · V GOING PUBLIC, AND THE JORDAN BET (Dec 2, 1980, two million shares;
  money from shares is never paid back; two classes of stock; fiscal 1981 $457.7M, about 16x four years earlier; profit
  $1.5M -> $25.9M; passed Adidas; 1983 the ring and shares, reported; fiscal 1984 profit −30%, a $2.2M quarterly loss, 400
  layoffs; the bet on a rookie, Oct 1984; the Air Jordan on sale Apr 1985; the "banned" ad vs the Air Ship; loop: "why is
  it reversing one of its biggest bets?") · VI NIKE TODAY, AND THREE LESSONS (2017's direct push; 28% -> 44% -> 39%; back to
  full price and wholesale, +6% vs −6%; fiscal 2026 revenue $46.4B, profit $3.1B, −45% in two years; Jordan Brand $7B, 15%;
  Knight chairman emeritus, his company ≈ 79% of Class A, which elects three-quarters of the board; three lessons: growth
  eats cash ($13.4B tied up today; plan the cash before the growth), a brand is earned ($35, 55 years), never one source;
  hindsight: luck, patient lenders, a team) · FINALE (lines 92-93, the hook's question answered: "It pays for tomorrow's
  shoes before today's are paid for. Plan for that gap, and growth stops being a trap.").
  The growth-trap SPINE: teased in lines 4-7 (on screen: THE GROWTH TRAP · CHAPTER IV), set up in III's loop, paid off in IV
  (the cash gap), echoed in V (shares are never paid back), lesson one (VI) and the finale.
  Cut from the old video: the "Chapter n." lines, every "we / our", the subscribe line, the old promise line ("Using
  Nike's own filings ... we'll follow ..."). Moved so time only runs forward: the lawsuit's end into III (in 1974), the
  1983 gift into V, Nissho Iwai's financing into II (1971), the 1976-77 sales after the 1975 bank episode, the 2017-2024
  swing before the fiscal-2026 figures. Merged: the old chapters 6 (Nike today) and 7 (three lessons) into VI. Added from
  the old spec's own constants only: profit $1.5M -> $25.9M (AP81). The $50 loan from Knight's father is NOT in the old
  research and is not mentioned.
- Voice: **Chatterbox** (`films/_kit/voice.json`), lead 0.4 s, tail **6.905 s** (`meta.json`; it makes the end screen exactly
  the last 16.0 s from `L(92) − 0.4` = 465.699 s), one take per chapter, chapter pauses **2.8 s** (`gap_after` of lines 18,
  29, 41, 54, 69: the turn), line 91's `gap_after` **3.6 s** (the finale's lift-off), breathing gaps 0.65-1.0 s on every
  other line (`scratchpad/L028/gaps.py`: the first build ran 7:41 with 0.45 s between lines; the gaps are assembly only).
  `audio/takes/*.wav` (COMMIT them: Chatterbox is not deterministic across machines; a line's seed is 1000 x id),
  `audio/narration.m4a`, `audio/timing.json`, `audio/words.json` (measured word times, newer than timing.json),
  `audio/overrides.json` (two forced cuts in take 6: line 81 at 60.68 s and line 82 at 63.62 s into the take: the split had
  cut "Lesson one: growth eats cash" at its colon), `audio/voice_check.json` (all 93 lines, small.en: 60 from the first
  build, takes 1 and 5 from the re-voice, merged) and `audio/voice_check_medium.json` (Whisper **medium.en, beam 5**: lines
  1-18 and every line under 0.97 that was not number formatting, plus the re-voiced lines 6 and 67). Speech 395.8 s +
  pauses, lead and tail; total **481.70 s (8:01.7)**.
  Pronunciation test before the build (Chatterbox + small.en and medium.en, `scratchpad/L028/tools/name_test.py`; log
  `scratchpad/L028/name_test.log`, clips in `scratchpad/L028/names/`): "Nike" (both models wrote Nike; spectrograms of
  the word in three clips, `scratchpad/L028/nike2.png` via `tools/spec2.py`, show the k burst followed by a voiced /i/ with
  F2 near 2.5 kHz in all three, also when spelled plainly "Nike": it is heard NY-kee, not "nyke"; the old spec's "Nykee"
  respelling is NOT needed, `spoken` says "Nike"), "Onitsuka", "Bowerman", "Nissho Iwai" (written "Nisho Iwai": the same
  sound; "Ee-wai" not needed), "Swoosh", "Plymouth Valiant", "Eugene", "Michael Jordan", "Blue Ribbon Sports" (small.en once
  "Blue Riven", medium.en right), "forty-six billion", "fiscal twenty twenty-six" all heard right; "K G W" was heard "KDW":
  the voice says "A Portland news outlet reports" and the screen names KGW.
  First build: small.en found 13 lines under 0.97; re-heard with medium.en, beam 5: two really misheard: line 6 "In
  Knight's telling, even its bank gave up on it" (both models heard "and night's telling") -> "Its only supplier turned on
  it. Even its bank gave up on it, Knight writes."; line 67 "the N B A banned it" (both heard "bandit") -> "the N B A banned
  the shoe". Takes 1 and 5 re-voiced (`--only T01_shoe_dog,T05_going_public`; the other 31 lines came out sample-identical:
  same seeds, same machine; checked), re-split (`KEEP_TAKES=1`), the voice check merged. Final: small.en 81 of 93 lines ≥
  0.97 (min 0.90); the 12 below are number formatting (13, 55, 75: "January 25, 1964", "December 2nd, 1980", "May 31st"),
  spelling (21, 51 "Nisho", 68 "Komplex" / "Airship", 67 "NBA" vs "N B A"), homophones (9 "due to", 23 "night-met"), or heard
  right by medium.en (14 "Plymouth Valiant", 50 "banks"); line 70 "through its own stores" is "to its own stores" in
  medium.en only (small.en heard "through"): kept. Nothing is misheard. `split_takes` flags 0 lines (after the two forced
  cuts). **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice`
  (except with `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move. (`hero` /
  `typed` may be edited; then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project
  films/L028_nike`.) md5 of the frozen files: `scratchpad/L028/voice_hash.txt`. Logs: `audio/chatterbox.log` (the re-voice
  of takes 1 and 5), `scratchpad/L028/chatterbox_v1.log` (first build), `scratchpad/L028/revoice.log`,
  `scratchpad/L028/medium.log`; the first takes are in `scratchpad/L028/takes_v1/`.
- `meta.json`: title **How Phil Knight Built Nike, and Nearly Ran Out of Cash** (54 characters, the old spec's; no clearly
  better one), description **2,644 bytes before credits and chapters** (summary with search phrases, the honesty notes, the
  recreations line, 11 sources with dates (full URLs for the 10-K FY2026, IDCH, AP 1981, KGW), "For education only. Not
  financial or investment advice. Not affiliated with Nike.", 5 hashtags); as `pipeline/upload.py` `build_body` builds it
  with ALL 10 registered photos credited and the 15 chapters: **4,800 bytes** (limit 5,000; unused photos drop out at stage
  4 and free room: do not lengthen it). Tags and localizations (es, pt, hi, id, de, fr; titles 49-54 characters) = the old
  spec's; `sources` (the old spec's 14), `disclaimer`, the old thumbnail block (its text and photo, P01's Swoosh sign; the
  real thumbnail is the hook frame, `thumb_t` 14.2 (proposed: $35 landed, just before the camera leaves 1A; stage 4 decides;
  checked only in probes), `pillar` **founder** (`pipeline/remake_queue.json`), `remake_of`,
  YouTube chapters as `{"title", "line"}`: $46 billion, from a car trunk (1) · The growth trap (4) · Phil Knight's Stanford
  question (8) · Year one: $8,000 (14) · The breakup with Onitsuka (19) · The $35 logo (23) · Bowerman's waffle iron (30) ·
  The lawsuit, and sales take off (37) · Growing broke: the cash gap (42) · The 1975 cash crisis (50) · Going public in 1980
  (55) · The Jordan bet (64) · The 'banned' shoe myth (67) · Nike today (70) · Three lessons (80) (0:00, 0:15, 0:33, 1:05,
  1:34, 1:54, 2:28, 3:04, 3:28, 4:08, 4:34, 5:19, 5:30, 5:49, 6:44: the shortest is 11 s, The Jordan bet); `end_screen`
  {start 465.699, end 481.699, after line 91} (16.0 s; lines 92-93 are spoken under it). Scratch generator:
  `scratchpad/L028/tools/make_meta.py` (it also measures the description as upload.py builds it).
- `photos.json` + `assets/`: 10 credited photos from `assets/photos/` (all CC BY 2.0; none downloaded: Openverse and
  Wikimedia answer 429 here), graded `natural`: P01 a Swoosh store sign (hyku), P02 a 1962 Plymouth Valiant, cropped to the
  car (Hugo-90; "not Knight's own car"), P03 Onitsuka Tiger Mexico 66 (Kazuhiro Keino; a modern reissue), P04 Hayward Field
  (firepile), P05 a stockroom of shoeboxes (hyku), P06 an Air Jordan 1 (Mak Ting Him; a modern reissue), P07 a Nike store,
  Canada (bargainmoose), P08 the Nike World Campus sign (jumpyjodes), P09 a Nike campus building (three6ohchris), P10 an
  Onitsuka Tiger shoe, cropped above the sock (jim212jim). Used so far: P02, P03 (unused photos drop out of the credits:
  stage 4 removes them from photos.json). Recreations: R0 (the bench and everything drawn), R0b (the units and explainers),
  R1 (the invoice, ch1 A), R2 (the term paper, ch1 C). `credits.md` (draft: all 10 photos, R0-R2; stage 4 rewrites it).
- `LAYOUT.md`: look, world, metaphor, accent, the money's materials, the unit and its three values, the cash gap's
  physical picture (ch4), geometry (rows, the seam, tag columns), the chapter table with J / U texts, the camera path and
  the turn, a card plan for chapters 2-6, the finale and end screen, the photo table.
- `scene.py` (scaffold: the look, the board, the caption mask, the U tag payoffs (`LabelMark` + `Flash`) and the J numerals
  (`LabelLit`), the turns, placeholders, the placeholder finale with the end-screen composition), `items.py` (this film's
  items; the docstring lists them), `probe_ch.py` (contact sheet per chapter; `L028_PROJECT=<dir>` probes a scratch copy),
  `fonts/` (Bebas Neue cond, Homemade Apple hand, Liberation Serif, Liberation Mono; LICENSES.txt).
- **Chapter 1 complete**: `chapters/ch01.py`, lines 1-18. See below.

### What chapter 1 contains (`chapters/ch01.py`, row 1, travelled RIGHT, cards 1A..1F at x = 0 ... 27,000; read its docstring)

- A (lines 1-3), **frame 0**: $46.4 BILLION (300, ink) / NIKE'S SALES · FISCAL 2026 (left); right a rubber sole sheet of
  46.4 black studs (8 a row, pitch 165; ONE STUD = $1 BILLION, right-aligned under it); under the number, laid out dim: a
  10-px black speck, 1964: $8,000 IN SALES, FROM A CAR TRUNK · KNIGHT'S ACCOUNT · SHOE DOG, AT THIS SCALE: TOO SMALL TO SEE,
  and $?? / THE LOGO'S DESIGN FEE · 1971 / NIKE'S ACCOUNT · INVOICE: RECREATION; the source line (NIKE 10-K, FISCAL 2026 ·
  YEAR TO MAY 31, 2026 · NOT ADJUSTED FOR INFLATION). All on screen at t = 0 (`fade_in` 0), the camera nearly still at zoom
  0.95. On "started" a blue ring draws round the speck and the 1964 line lights; on "trunk" the car-trunk line (blue); on
  "Swoosh" the logo line; on "invoice" a paper slip (RECREATION: INVOICE, grey rows, TOTAL) drops in, $35 is written on it
  by hand and lands big in blue on "thirty-five".
- B (4-7) THE GROWTH TRAP: left two sole sheets on ONE scale (ONE STUD = $1 MILLION; laid out in pencil on arrival): 1972
  = 1.96 studs, FISCAL 1981 = 457.7 studs (22 a row, pitch 52), set down in black from the bottom on "doubled", ≈ +83% A YEAR
  (blue) / AVERAGE SALES GROWTH · 1972 TO FISCAL 1981; right CASH = eight blue studs, six punched through on "short" (NEVER
  ENOUGH · KNIGHT'S ACCOUNT · SHOE DOG: a picture, not data); chips 1971 · THE ONLY SUPPLIER: AN OFFER FOR 51% ("supplier")
  and 1975 · THE BANK DROPS IT · KNIGHT'S ACCOUNT ("bank"); a blue ? on "broke"; the blue tag THE GROWTH TRAP · CHAPTER IV
  on "trap" (**chapter IV must pay it off**: bring the tag back on 4A).
- C (8-9): a typed page (RECREATION · THE QUESTION AS NIKE QUOTES IT; Liberation Mono 86, four lines), highlighted blue line
  by line on "Can" / "German" / "what" / "cameras"; right PHIL KNIGHT ("Phil") / STANFORD · C. 1962 · HIS CLASS PAPER; the
  question as a picture (`Analogy`): GERMANY | JAPAN, SPORTS SHOES (generic outlines, a dashed blue arrow Japan -> Germany
  and a ?) on "shoes", CAMERAS (generic outlines, a solid arrow) on "cameras".
- D (10-13): P03 (Onitsuka Tiger shoes, a modern reissue) on a white border with four brass tacks, the blue tag ONITSUKA
  TIGER · JAPAN ("Onitsuka"); SALES RIGHTS: THE WESTERN U.S. ("western"); right BLUE RIBBON (blue, 200) / SPORTS · THE
  COMPANY'S NAME and a blue prize ribbon (1964) on "Blue" (the 3-word name is never typed: rule 5); BILL BOWERMAN / TRACK
  COACH · UNIVERSITY OF OREGON ("Bill"); JAN 25, 1964 · PORTLAND, OREGON ("January"); two half studs ($500 KNIGHT, $500
  BOWERMAN) slide together into ONE blue stud on "five" + 0.25 s: = ONE STUD / = $1,000 (the unit is born).
- E (14-15): P02 (a 1962 Plymouth Valiant, not Knight's own car) with the blue tag KNIGHT'S ACCOUNT · SHOE DOG ("telling")
  and a blue ring on its rear deck ("trunk"); right 1964 · YEAR ONE: 13 shoe-pair icons (ONE ICON = 100 PAIRS) set down
  and 1,300 PAIRS on "thirteen"; 8 black studs (ONE STUD = $1,000) and $8,000 on "eight"; ≈ $6 A PAIR (blue) on "six
  dollars".
- F (16-18): 1965 · YEAR TWO: 20 studs (10 a row, pitch 150) laid out in pencil, set down on "twenty", $20,000 and ×2.5 IN A
  YEAR (blue, "half"); chips SIDE BUSINESS ("side") and DAY JOB: TEACHING ACCOUNTING · PORTLAND STATE ("accounting"); on
  "one supplier" blue waxed threads run from all 20 studs to ONE chip, ONITSUKA · JAPAN (a fan), 100% OF ITS SHOES / ONE
  SUPPLIER ("supplier"); the threads pull taut, a blue ? and the blue arrow out right along the seam on "problem". Last key
  `E(18) − 0.15`.
- Then scene.py's turn: U1 stamped at E(18) + 0.30 (I · THE SHOE DOG / 1964: $8,000 · 1965: $20,000 / ONE SUPPLIER FOR EVERY
  SHOE, the accent line in blue foil), held, the camera follows the seam round the corner down to J2 (II · THE BREAKUP, AND A
  $35 LOGO · 1971), whose numeral is foil-stamped blue at L(19) − 0.30; chapter 2 (placeholder) lands on 2A.
- Checked (final code, final timing): `out/contact_ch01.jpg` (frame 0, a still per line and in-between moments at the hits
  and the turn U1 -> J2 -> 2A), `out/strips_ch01.jpg` (A->B, B->C, C->D, D->E, E->F: 8 frames each; F->U1->J2->2A: 12 frames:
  every glide shows the hide and its tools between two cards (a spool of blue thread, a rotary punch, a rubber sole sheet,
  leather offcuts with stitch holes, a last) with the needle leading and the blue stitches closing up behind, motion-
  blurred; no empty frame), the 720p draft with voice `out/draft_ch01.mp4` (0-96 s) and frames pulled from it at the hit
  words (`out/draft_ch01_frames.jpg`). `scratchpad/L028/tools/checks.py films/L028_nike 0 92 0.2` finds nothing closer than
  5 % to a side or 7 % to the top in a hold, nothing readable under the 74 % line, no text under 20 px caps at 1080p and no
  overlapping texts (it does not see Chip / Invoice / TermPaper / Analogy / StakeJoin / Tag texts: those were checked by eye
  in the stills); `rule4.py ... 1 19` finds nothing. Frame 0 and 1B were looked at full size at 1080p
  (`scratchpad/L028/hd_*.jpg`). Fixed after the passes: the $35 collided with its label (moved right, the invoice bigger);
  ONE STUD = $1 BILLION ran into the logo line (now right-aligned under the sheet); the term paper's mono type was 17 px caps
  (now 86 world px, four lines: about 25 px caps) and its RECREATION note was unreadable (now 80); BILL BOWERMAN collided with
  the ribbon's tails (the ribbon moved right of BLUE RIBBON); the photo tags on 1D / 1E sat at 3 % from the top (photos
  lowered); the 1F threads overlapped into two lines (now a fan down to the chip); the 1B and 1F question marks touched the
  edge / a label; the pencil studs were too faint (the 1B card read empty during line 4); the hide read as cork far away
  (smoother tannage, a soft tonal fall-off, larger tiles); the offcuts read as flat blobs (now with a cut edge, grain and
  stitch holes); the legend card moved off the seam; the 1F source line ran under the arrow out (shortened; this last fix came after the draft was rendered, the probe and checks.py were re-run on it).
- The whole film builds and probes end to end (placeholders for chapters 2-6 and the finale). The placeholder finale's
  composition (probed on the estimated timing at 445 s, `scratchpad/L028/far_445.00.jpg`): the whole hide with its stitched
  serpentine on the dark walnut, about 6.5-54.5 % across and 17-57 % down; the right 40 % is plain walnut. It is plain: stage
  4 should give it life (a light running the seam, cards glowing, a closing line).

### What stages 2-4 must know
- Keys: first `L(first) + 0.45 .. 0.55`, last `E(last) − 0.15`; arrive on a card about 0.45 s after its first line starts,
  leave it about 0.1 s before its last line ends; the glide between two cards is 5,400 px (about 1.0 s, motion blur; the
  needle leads it); holds drift zoom × 1.0 -> 1.036 and 10-35 px, the lamp (`light=`) walking to each line's hero,
  `strength` 0.28.
- **Even chapters travel LEFT** (card A at x = 27,000, the arrow out points left); odd ones right. The J tag sits 5,400 px
  from card A: card A is not in the J hold, so it may be laid out at `L(first) − 0.6`.
- **No card may arrive half-empty**: ch1 lays every card out on arrival (pencil studs, dim `LitTxt`, pale `Chip`s, ghost
  `PairRow`s, `Land(spin_from=...)` ? figures) and lights things on their words.
- Lines are quick (Chatterbox reads about 3.5 words a second): most cards have 8-20 s.
- **One scale per comparison; the materials code the money** (black rubber sales, blue cash / key figure, gum owed /
  borrowed, a punched hole = cash missing); facts land at once (`ctx.Land`), never roll; `StudSheet` / `PairRow` fills are
  pictures of the unit (fine to sweep). **State the stud's value on every card that shows studs** ($1,000 in 1964-65 and
  the example, $1 MILLION in 1972-84, $1 BILLION in fiscal 2017-26).
- Callbacks set up in ch1: 1B's tag THE GROWTH TRAP · CHAPTER IV -> ch4 A (bring it back, then pay it off); 1B's punched
  CASH strip -> ch4 C (the five holes of the example) and lesson one (6F); 1F's threads to ONE supplier -> ch2 A (cut on
  "ending", new threads to OWN FACTORIES) and lesson three (6H); 1A's 46.4-stud sheet -> ch6 D / E (Jordan's 7.0 studs lit);
  1A's $35 invoice -> ch2 C (bigger), ch5 C (the 1983 gift) and lesson two; 1D's ONE STUD = $1,000 (the unit's birth) ->
  ch3 C (the waffle studs, the unit grows to $1 MILLION); 1C's question -> nothing further needed.
- Sizes that read in 16:9 (world px at the card zoom 0.899): hook 300; hero numbers 150-230; labels 92-130; headers 110;
  notes 84 (the floor: ≈ 26 px caps at 1080p); typed paper (mono) 86; chips 84-100 high-150; studs pitch 52 (a field) to
  200 (one stud); photo widths 1240; pair icons 128; arrows 20; rings 14.
- Photos: `Mount` + `Print(border=0.0, pin=False, sfx=False)` + `Tacks` (see `photo()` in ch01.py), a PHOTO: ... note and
  where needed A MODERN REISSUE SHOWN / NOT KNIGHT'S OWN CAR. No logo drawn; "Nike" in plain type only. Recreations go in
  `photos.json` (stage 2: the patent drawing; stage 4: the 10-K page).
- The BenchBoard is drawn LIVE when the camera is close (every zoom where the cached image would blur) and from one cached
  image far away (the finale, wide pull-backs); the stitched seam is drawn live close up (holes, slanted stitches, the
  needle) and as a dashed blue line far away. `lit_s` follows the camera.
- Sound (stage 4): the items cue their own sounds (`LabelMark` / `Flash` stamp = the brass die, `LabelLit` pop,
  `StudSheet` clacks per fill, `StakeJoin` clack, `Threads` pencil + pop, `Chip` pop, `Rosette` pop, `Invoice` pencil,
  `TermPaper` marker, `Analogy` pencil, `PairRow` clacks, `Arrow` pencil when sfx=True). Good fits for this world: a soft
  rubber thud for studs set down, a hole punch's click for punched studs, a brass die's thump for the stamps, the needle's
  thread drawn through leather on glides, a pencil on manila, a soft leather slap for tags.
- The end screen: `meta.json` `end_screen` {start 465.699, end 481.699, after line 91}; the placeholder finale already parks
  the whole hide about 6.5-54.5 % across, 17-57 % down (the right 40 % is the plain walnut bench).
- `meta.json` description: 4,800 bytes as `build_body` builds it with ALL 10 photos and the 15 chapters (limit 5,000): do not
  lengthen it; unused photos drop out and free room.
- Render speed: the 720p draft of 0-96 s (2,880 frames) with 3 workers took 577 s (1.7-2.1 frames/s a worker: slower than
  L027's site model); at 1080p a hold frame takes about 0.5 s and a glide frame (motion blur) about 3.5 s, so budget roughly
  1.5-2 h for the full 1080p render in two sequential parts (L027's method). Probe sheets of 30 stills take about 1-2 min.
- Openverse / Wikimedia answer 429 here: reuse `assets/photos/` (the 10 in photos.json).

### Unsure (stage 1)
- The look: a pattern bench (leather, manila, rubber, a stitched seam) is new for the channel; conceptually it shares the
  "rows of stations + a path that lights behind the camera + tags at the row ends" structure with L025-L027 (the scaffold the
  stages rely on), but no material, colour or object repeats. Worth a look by the owner (frame 0 / the thumbnail: $46.4
  BILLION beside the 46.4-stud rubber sheet).
- The CASH strip on 1B (eight blue studs, six punched) illustrates Knight's account of being short of cash; it carries no
  figure and says KNIGHT'S ACCOUNT. ≈ +83% A YEAR is the old spec's own CAGR 1972-81 ("nearly doubled every year").
- The 1F threads say 100% OF ITS SHOES from ONE SUPPLIER: the old script's "every shoe came from one supplier in Japan".
- The unit changes value by era ($1,000 / $1 MILLION / $1 BILLION); each card says which. The scale jump is meant as part of
  the story; stage 2's waffle-iron chapter is the natural place to say the unit grows (3C).
- Line 70 "through its own stores": medium.en hears "to its own stores" (small.en "through"); kept as a soft "th".
- The hook says "last year" for fiscal 2026 (the year to May 31, 2026), as the old spec did; the screen says FISCAL 2026 and
  the year's end date.
- Film length 8:01.7: just inside the 8-9 minute target (1,387 words at Chatterbox's pace, inside the brief's 1,250-1,450;
  the voice ran 7:41 before the breathing gaps were added).
- `pillar` "founder" (pipeline/remake_queue.json for L015).

## Done (stage 2, 25 Dec 2026)

- `facts.py`: a stage-2 block at the END (below stage 1's; the MODEL BLOCK and stage 1's lines 1-350 are byte-identical to
  stage 1's copy, checked with `diff`; arithmetic on the verbatim figures only, every rounding asserted): `COMPANY_STUDS` 100 /
  `OFFER_STUDS` 51 / `UNIT_PCT` ONE STUD = 1% OF THE COMPANY / `OFFER_OF_S` 51 OF 100 STUDS (2A); `OFFER_YEAR`,
  `NISSHO_FROM` 1971; `FIRST_SHOE_TAG` $16.95; `UNIT_GROWS` ×1,000, `UNIT_FROM_S` $1,000, `UNIT_TO_S` (3C); `WAFFLE_YEAR`
  1971, `MOON_YEAR` 1972, `TRAINER_YEAR` 1975 ([NMS]); `S72_STUDS` 1.96, `S74_STUDS` 5; `X72_74` 2.55 -> `X74_S` ≈ ×2.6 (IN
  TWO YEARS); the patent's own words `PAT_NO` US 3,793,750, `PAT_TITLE` ATHLETIC SHOE FOR ARTIFICIAL TURF, `PAT_BY` W. J.
  BOWERMAN, `PAT_FILED` / `PAT_GRANTED` (+ `_D`: the dates alone), asserted against `SRC_PAT`; the lawsuit ([KGW]):
  `SUIT_YEAR` 1973, `TRIAL_S` APR 1974, `TRIAL_DAYS` 10; `SETTLE_STUDS` 0.4 (at ONE STUD = $1 MILLION), `SETTLE_OF_S` ≈ 0.4
  OF ONE STUD. `python3 films/L028_nike/facts.py`: every assert passes.
- `items.py` (docstring updated): two optional arguments on old items, defaults unchanged (chapter 1 renders as before):
  `Threads(rgb=, cut_t=, cut_u=)` (a colour; a knife's cut: both ends fall slack and fade) and `Chip(off_t=)` (goes pale).
  New: `BlockSheet` (a sheet whose first k studs are a block: lit blue, cut round, lifted, set back), `RoundKnife`,
  `LeatherTag` (gum leather hang tag), `InkStamp` (a rubber stamp in ink, any colour), `BrandTag` (blank with a pencil
  layout / an empty die face up beside it / a die strike leaving plain SERIF type in cream foil / `stamped=True`),
  `BootPattern`, `ShoeOutline` (draw_shoe as an item; `waffle=True`), `SwingTag` (a pinned paper tag that swings; a word or
  figure lands whole, `hand_font='cond'` for a printed figure), `SoleSlot`, `SoleSketches`, `Prop` (a bench tool laid on a
  card), `WaffleIron` (pour / shut / cured / peel_t; `grid()`), `PeelSheet`, `PatentSheet`, `Gavel`, `StudSole`.
- `chapters/ch02.py`, `chapters/ch03.py` (each docstring lists its cards and hits).
- `script.json`: `hero` / `typed` of lines 19-41 rewritten to what is built (`scratchpad/L028/tools/heroes_s2.py`: it asserts
  text / spoken / gap_after / id / fact_notes and every other line unchanged); `beats.md` re-made with `make_beats.py`
  (0 warnings, 8:01.7). The voice files are untouched (md5 of `audio/takes/*.wav`, `timing.json`, `words.json`,
  `narration.m4a` checked against the pre-stage copy).
- `photos.json`: R3 added (the patent drawing, a RECREATION: only the patent's own words, a generic studded sole); R0b and
  R1 extended to chapters II-III. Photos used so far: P01 (2D), P02, P03, P04 (3A). Not used: P10 (2A did not need it; stage 4
  drops it with the other unused ones). `meta.json` unchanged (its "the other documents shown are recreations" covers R3).

### What chapter 2 contains (`chapters/ch02.py`, row 2, travelled LEFT: 2A at x = 27,000 ... 2F at x = 0)
- A (19-20) 1971 · THE OFFER: the company as a 10 x 10 sheet of grey ("dim") studs, ONE STUD = 1% OF THE COMPANY, still tied
  by 1F's blue threads (from its right edge) to the chip ONITSUKA · JAPAN / THE ONLY SUPPLIER; AS REPORTED BY KGW, PORTLAND /
  FROM THE LAWSUIT'S RECORDS on "records", ONITSUKA'S OFFER on "Onitsuka"; on "fifty-one" 51 studs turn blue, a cut line runs
  round them, 51% lands (??% before), 51 OF 100 STUDS, and the block lifts toward Onitsuka (a dashed blue arrow). On
  "ending" a round knife sweeps down through the threads (they fall slack and fade), the block settles back, the ONITSUKA chip
  goes pale; on "factories" new threads run to three FACTORY chips and OWN FACTORIES lights (one source -> several).
- B (21-22) FROM 1971 · FINANCING: the GUM-leather tag NISSHO IWAI / TRADING HOUSE · JAPAN on "Nissho" (gum = borrowed money,
  first used here); CREDIT FOR ITS SHOE ORDERS and three orders (shoe-pair icons) set down and stamped FINANCED in gum ink on
  "financing". Right: THE BRAND / NOT YET NAMED on "brand", a dark leather brand tag with a pencil layout (dashed box, corner
  ticks, the pencil word NAME) and an empty brass die lying face up beside it: the blank reads as waiting, not missing art.
- C (23-24) 1971 · THE LOGO: the invoice (RECREATION, 1300 x 980, no logo drawn); CAROLYN DAVIDSON on "Carolyn", DESIGN
  STUDENT · PORTLAND STATE on "design", the chip KNIGHT TAUGHT ACCOUNTING THERE on "Knight" (1F callback); on "thirty-five"
  $35 is written on the invoice (a blue ring) and lands big in blue: HER FEE FOR THE LOGO · 1971 · NIKE'S ACCOUNT · INVOICE:
  RECREATION.
- D (25-26): P01 (the logo on a Nike store sign: the chapter's only Swoosh, in a credited photo) with the blue tag KNIGHT'S
  VERDICT · NIKE'S ACCOUNT on "verdict" (the quote is spoken, never typed); THE NAME and the same brand tag: on "Nike" a brass
  die strikes it and leaves NIKE in plain serif type, cream foil; IN GREEK MYTH / THE GODDESS NIKE = VICTORY (blue, on
  "victory").
- E (27-28) THE FIRST NIKE SHOE (no year: the archive note gives none): a generic shoe drawn as a pattern in pencil (studs
  hidden); MEXICO · NIKE'S ARCHIVE on "Mexico"; a pencil running shoe inked on "running" and struck through in blue on
  "shoe"; on "soccer" SOCCER BOOT lights, the pattern is inked as a football boot and six studs are pressed in black rubber; a
  paper price tag swings in, PRICE / $16.95 lands whole on "sixteen".
- F (29) THE PIECES SO FAR: the NIKE tag (NAME, a tick on "name"), the small $35 invoice (LOGO, a tick on "logo"; $35 ·
  INVOICE: RECREATION), an empty dashed sole (THE SHOE) with a blue ? on "nobody"; from "idea" a pencil grid of square studs
  draws inside the empty sole (the tease of the waffle sole); on "kitchen" the blue arrow points out LEFT. Last key `E(29) − 0.15`.
  Then U2 (II · THE BREAKUP / A 51% OFFER · OWN FACTORIES / A $35 LOGO · A $16.95 BOOT), J3.

### What chapter 3 contains (`chapters/ch03.py`, row 3, travelled RIGHT: 3A at x = 0 ... 3F at x = 27,000)
- A (30): P04 (Hayward Field, Eugene) with the blue tag EUGENE, OREGON on "Eugene"; BILL BOWERMAN (lit on "Bill") / TRACK
  COACH · KNIGHT'S PARTNER SINCE 1964; a beech last and an awl laid on the card; three sole sketches inked one by one on
  "tinkering" (ribs, chevrons, square studs) with DRAWN: AN IMPRESSION, NOT HIS DESIGNS.
- B (31-32) 1971 · THE KITCHEN EXPERIMENT: a generic chrome waffle iron from above, open; GOAL: MORE GRIP, LESS WEIGHT on
  "grip"; on "poured" dark urethane spreads over the left plate's pockets (studs form); LIQUID URETHANE on "urethane"; a gift
  tag A WEDDING / PRESENT pinned on the card. On "glued" the right plate folds over (its back, with a dial, comes down on the
  left plate; a thud and a shake), urethane squeezes out at the seam and GLUED SHUT appears in blue where the open lid lay; on
  "ruined" the tag jolts and RUINED lands on it in blue.
- C (33-34) 1971–1972 · THE STUDDED SOLE: the iron open again with the cured sheet in it; on "worked" the 6 x 6 sheet of black
  studs peels off (a curl of light, a widening shadow), travels and lands bigger; its studs pop on "square"; on "studs" the
  top-left stud turns BLUE with a blue ring: THE UNIT GROWS ×1,000 / ONE STUD = $1 MILLION / IN 1964–65 IT WAS $1,000 (the
  card that says the unit changes). Right: a generic sole seen from below, set in black studded rubber on "Moon": MOON SHOE,
  1972 U.S. OLYMPIC TRIALS · EUGENE on "Olympic".
- D (35-36): left the patent drawing (R3, RECREATION; header US 3,793,750 · W. J. BOWERMAN / ATHLETIC SHOE FOR ARTIFICIAL
  TURF) laid out faint, inked on "patent" (a studded sole, top and side views); right SALES OF ITS OWN SHOES on "products",
  1972 / 1.96 studs set in black / $2.0M on "two" (ONE STUD = $1 MILLION); BOWERMAN'S PATENT; a dated span: FILED · AUG 30,
  1972 on "August", a blue line runs to GRANTED · FEB 26, 1974 on "February" (it draws on between the two words), a tick on
  "seventy-four".
- E (37-38) 1973–1974 · IN COURT: 1973 · KNIGHT SUES ONITSUKA on "breakup", APR 1974 · A 10-DAY TRIAL on "ten"; a gavel held
  over its block (a wide shadow) strikes on "sided" (blue rings, a shake) and FOR KNIGHT / THE JUDGE'S RULING is stamped in
  blue; THE SETTLEMENT on "settlement", ≈ $400,000 on "four" (≈ $???,??? before), AS REPORTED BY KGW, PORTLAND; one stud
  outlined in pencil fills 0.4 blue: ≈ 0.4 OF ONE STUD / ONE STUD = $1 MILLION (the record as it stands: the offer, the
  suit, the ruling, the settlement; no heroes or villains drawn).
- F (39-41) 1972 AND 1974 · SALES: one scale (ONE STUD = $1 MILLION, pitch 170, five a row): 1972 1.96 studs $2.0M, 1974 five
  studs set down with $5M on "five"; a generic trainer inked with a row of black square studs under its sole, 1975 · WAFFLE
  TRAINER on "Waffle", IN NIKE'S WORDS: 'FIRST BLOCKBUSTER' on "blockbuster"; ≈ ×2.6 IN TWO YEARS on "exploding"; on "So"
  an empty CASH slot (five pencil studs) appears, a blue ? lands over it on "why" (seen 1.4 s before the camera leaves) and
  pulses on "money", the blue arrow points out RIGHT. Last key
  `E(41) − 0.15`. Then U3 (III · THE WAFFLE IRON / 1972: $2.0M · 1974: $5M / A SOLE NOBODY ELSE HAD), J4.

### Checked (stage 2, final code)
- `out/contact_ch02.jpg` (a still per line + the U1 -> J2 -> 2A turn, the hits, every glide's middle, the 2F -> U2 -> J3 turn)
  and `out/contact_ch03.jpg` (a still per line + the hits, the pour, the shut, the peel, every glide, the U3 -> J4 turn to
  the ch4 placeholder); `out/strips_ch02.jpg` (the turn 1->2 in 12 frames, A->B ... E->F in 8, the turn 2->3 in 12) and
  `out/strips_ch03.jpg` (A->B ... E->F, the turn 3->4): every glide shows the hide and its tools between two cards with the
  needle leading and the blue stitches closing behind, no empty frame; the joins J2 -> 2A, J3 -> 3A and U3 -> J4 are clean.
- Full-size 1080p frames looked at (`scratchpad/L028/hd2_*.jpg`): 2A, 2B, 2D, 2F, 3B, 3C, 3D, 3E.
- 720p drafts with voice: `out/draft_ch02.mp4` (88-150 s: from 1F's last line through U1, J2, chapter 2, U2, J3 to 3A) and
  `out/draft_ch03.mp4` (142-211 s: from 2F through U2, J3, chapter 3, U3, J4 to the ch4 placeholder); frames pulled at the
  hit words: `out/draft_ch02_frames.jpg`, `out/draft_ch03_frames.jpg`.
- `scratchpad/L028/tools/checks.py films/L028_nike 92 209 0.2`: 0 findings; `rule4.py ... 19 41` and `... 1 18`: nothing.
  Texts drawn inside items (Chip, LeatherTag, InkStamp, BrandTag, SwingTag, PatentSheet, Invoice) checked by hand: no 3-word
  repeat of a line spoken while visible; sizes computed (the smallest: BrandTag's pencil NAME ≈ 22-24 px caps, the 2C invoice's
  own RECREATION ≈ 22 px (also typed at 84 beside it), the patent header ≈ 24-26 px caps).
- Rule-5 traps avoided while writing: "of Blue Ribbon" (19), "offered to buy" (19), "his own factories" (20), "the company's
  shoe orders" (21), "the new shoes" (22), "design student Knight" (23), "goddess of victory" / "the Greek goddess" (26), "the
  first shoe" / "made in Mexico" / "a running shoe" (27), "University of Oregon" (30), "family's waffle iron" / "more grip
  without" (31), "Nike's own history" / "couple's wedding present" (32; the source note dropped "NIKE'S OWN HISTORY" after
  rule4 caught it), "the Moon Shoe" / "Olympic trials in" (34), "Nike's own products" (35), "the breakup ended" / "the judge
  sided" (37), "its first blockbuster" / "Nike calls its" (40).
- Fixed after the passes: 2A's text column left the lower left empty (re-spaced, bigger); 2C's right column ended high
  (moved down, $35 bigger); 2F's three slots were small (enlarged); the price was hand-written in Homemade Apple (its $ reads
  like #): now printed (`SwingTag(hand_font='cond')`) and landing whole (no letter-by-letter reveal of a figure); the gift
  tag's RUINED overlapped PRESENT and was a scribble (a taller tag, printed blue type); 3B's middle was empty after the lid
  closed (GLUED SHUT now takes the lid's place); 3D's right half was empty (the patent dates became a dated span across the
  card, the 1972 row bigger); 3E's 0.4 stud was small (pitch 440); the over-long source notes of 3D / 3F shrank below the
  84 floor (split into two lines); the patent's RECREATION note was 20 px (now 84); the BrandTag's pencil box and NAME
  were faint and small (brighter, ≈ 23 px caps); the waffle iron's squeezed urethane read as dots (now smears along the
  edges); the years 1971 on 2E / 2F were dropped (the archive gives no year for the boot). After the first drafts: 2F's
  pencil grid (the kitchen tease) started on "kitchen" and was seen only in the glide out (now from "idea"); 3C's unit
  words, laid out dim, sat under the peeled sheet's flight (now they appear when it has landed); 3F's ? landed on
  "money", 0.3 s before the camera left (now on "why", with a pulse on "money"). Both drafts were re-rendered on the
  final code.

### What stages 3-4 must know (from stage 2)
- Same key pattern as ch1 (first key `L(first) + 0.45`, last `E(last) − 0.15`, glides about 1.0-1.2 s; holds drift zoom
  × 1.0 -> 1.036 and 10-35 px; even chapters drift −x). Card A of a chapter is laid out at `L(first) − 0.6`.
- **Chapter IV must open on the cash gap** (3F ends on an empty CASH slot with a blue ?: "So why did Knight keep running out
  of money?") and pay off 1B's tag THE GROWTH TRAP · CHAPTER IV (bring the tag back on 4A).
- **NISSHO IWAI (planted on 2B) for 4E**: `LeatherTag(x, y, 1080, 320, t_in, lit_t, lines=[("NISSHO IWAI", 140),
  ("TRADING HOUSE  ·  JAPAN", 84)])` (GUM leather; the same look reads as the same lender). GUM = borrowed money was
  introduced there (the tag, CREDIT FOR ITS SHOE ORDERS and the FINANCED stamps in `GUM_INK`): ch4's borrowed studs in gum match.
- **The unit**: 3C says ONE STUD = $1 MILLION from 1972 (THE UNIT GROWS ×1,000 / IN 1964–65 IT WAS $1,000). Chapters IV-V
  stay at $1 MILLION (4F: 1976 14 studs, 1977 28.7 studs: continue 3F's sheets, pitch 170, five a row, black; 5B: 457.7);
  the illustrative example of 4B-4C is at ONE STUD = $1,000: say so on those cards (it is not Nike's money). 2A used a share
  unit (ONE STUD = 1% OF THE COMPANY) said on the card.
- Card types used in ch2-3 (vary them in ch4-6): a 100-stud sheet with a lifted block + threads cut by a knife (2A); a gum
  tag + order icons stamped (2B); a brand tag with a pencil layout + an empty die (2B, 2D stamped, 2F small); a big invoice +
  name + chip (2C); photo + brand tag stamped (2D); a boot pattern + a struck shoe + a swing tag (2E); three slots with ticks
  + an empty sole (2F); photo + tools + sole sketches (3A); a waffle iron poured and shut + a gift tag (3B); a sheet peeled
  off the iron + a studded sole (3C); a patent drawing + a dated span (3D); a gavel + an ink stamp + a fraction of a stud
  (3E); two stud rows on one scale + a trainer + an empty cash slot (3F).
- Sounds the new items cue (stage 4): `BlockSheet` clacks + slide (lift) + click (set back), `RoundKnife` snip, `LeatherTag`
  pop, `InkStamp` stamp, `BrandTag` stamp (the die), `BootPattern` pencil + clacks, `ShoeOutline` pencil, `SwingTag` pop +
  pencil, `SoleSlot` pencil, `SoleSketches` pencil, `WaffleIron` slide (pour) + impact (the lid; a heavier metal clunk would
  fit), `PeelSheet` slide + clacks + pop, `PatentSheet` pencil, `Gavel` impact (a wooden knock would fit), `StudSole`
  clacks. Several sibling items pass `sfx=False` so a hit sounds once.
- `ctx.W` words met: W(27, "shoe", nth=1) (the running shoe), W(29, "shoe") (THE SHOE), W(36, "seventy") ("seventy-four").
- Render speed (720p, 3 workers): ch2's 62 s (1,860 frames) in 341 s, ch3's 69 s (2,070 frames) in 343 s (1.4-2.4
  frames/s a worker); probe sheets of 30-40 stills take under a minute; `checks.py` over 117 s takes seconds.
- A probe of a scratch copy is not needed any more: the real timing is in `audio/`.

### Unsure (stage 2)
- 2A: the company as 100 studs uses a SHARE unit (ONE STUD = 1% OF THE COMPANY), not dollars; said on the card. The block
  settles back on "ending": the offer was not taken (the breakup and the lawsuit follow); the screen claims nothing more.
- 2A: OWN FACTORIES as three FACTORY chips = "several": the old research names no number and no places for them.
- 2B: "financing the company's shoe orders" is drawn as CREDIT FOR ITS SHOE ORDERS (IDCH: "Nissho Iwai financing from 1971")
  with order icons (a picture, no figures).
- 2D: the P01 note says THE LOGO TODAY, ON A NIKE STORE SIGN (the photo's date is not known exactly; it is a modern sign).
- 2E: the boot pattern, the running shoe, 3C's Moon Shoe sole and 3F's trainer are generic drawings (no real model's look).
- 3A: KNIGHT'S PARTNER SINCE 1964 comes from chapter I's handshake (Jan 25, 1964, [NHS]); the sole sketches are labelled an
  impression.
- 3B: GOAL: MORE GRIP, LESS WEIGHT restates the voice (line 31) in other words, sourced to Nike's history ([NMS]).
- 3C: the peeled sheet travels and lands bigger (a stylised close-up); the unit change is said in words on the card.
- 3E: who paid the ≈ $400,000 is not in the old research: the card says THE SETTLEMENT only. 1973 · KNIGHT SUES ONITSUKA and
  APR 1974 · A 10-DAY TRIAL are [KGW] (the old spec's source comment).
- 3F: ≈ ×2.6 IN TWO YEARS is 5 / 1.96 = 2.55, rounded (asserted); the voice says only "sales were exploding".

## Done (stage 3, 25 Dec 2026)

- `facts.py`: a stage-3 block at the END (the MODEL BLOCK and the blocks of stages 1-2, lines 1-404, are byte-identical to
  stage 2's copy, checked with `diff`; arithmetic on the verbatim figures only, every rounding asserted): `GAP_OUT` (2, 4) /
  `GAP_BACK` (3, 6) / `GAP_PROFIT` (1, 2) (4A's picture: the example's cost : price = 10 : 15 and its doubling); `COST_S`
  $10, `PRICE_S` $15, `PAIRS_Y1_S` / `PAIRS_Y2_S`, `OUT1_S` −$10,000, `BACK1_S` +$15,000, `PROFIT1_S` +$5,000, `OUT2_S`
  $20,000, `SHORT_S` $5,000, `DEMAND_X_S` ×2, `ROW5` (five studs a row on the example sheets); `BANK_YEAR` 1975; `S76_STUDS`
  14 / `S77_STUDS` 28.7, `X76_77` / `X77_S` ≈ ×2 IN A YEAR (asserted, not shown); `IPO_SHARES_LONG` 2,000,000 SHARES;
  `FY81_ROW` 24, `NI77_STUDS` 1.5 / `NI81_STUDS` 25.9, `X16_S` ×16 IN FOUR YEARS (457.7 / 28.7 = 15.9); `ADIDAS_PASS_YEAR`
  1980 ([AP81] "last year" in an Oct 1981 story), `NO1_S`, `GIFT_YEAR` 1983; `PROFIT84_PIC` (10, 7) (≈ −30% as a picture),
  `QLOSS84_STUDS` 2.2, `LAYOFFS_LONG_S` ≈ 400 LAYOFFS; `JORDAN_SIGNED_S` OCT 1984, `JORDAN_SALE_S` APR 1985, `JORDAN_CAVEAT`
  (asserted against `PAYOFF[5]`). `python3 films/L028_nike/facts.py`: every assert passes.
- `items.py` (docstring updated): `BlockSheet(block_style=)` (optional, default "blue": 2A renders as before) and
  `BlockSheet.poly` draws only the block's own cells when k is shorter than one row (2A's k = 51 is not affected; ch2's
  contact sheet re-probed). New: `MonthRule`, `StudMove`, `Punch`, `CropPrint`, `FallSheet`, `GoldRing`, `SwapPlates`,
  `CurveArrow` (see "What stage 4 must know").
- `chapters/ch04.py`, `chapters/ch05.py` (each docstring lists its cards and hits).
- `script.json`: `hero` / `typed` of lines 42-69 rewritten to what is built (`scratchpad/L028/tools/heroes_s3.py`: it asserts
  text / spoken / gap_after / id / fact_notes and every other line unchanged; re-checked against the pre-stage copy);
  `beats.md` re-made with `make_beats.py` (0 warnings, 8:01.7; it caught "$20,000 UP FRONT" on 4C: now "$20,000"). The voice
  files are untouched (md5 of `audio/takes/*.wav`, `timing.json`, `words.json`, `narration.m4a`, `overrides.json` checked
  against the pre-stage copy).
- `photos.json`: R0b extended to chapters IV-V (every drawn picture listed), R1 to 5C. Photos used so far: P01, P02, P03, P04,
  P05 (4D, cropped: its top 10 %, a poster on the stockroom wall, is left out), P06 (5E). Still unused: P07-P09 (ch6's) and P10.

### What chapter 4 contains (`chapters/ch04.py`, row 4, travelled LEFT: 4A at x = 27,000 ... 4F at x = 0)
- A (42-43) THE CASH GAP, a picture with no figures (A PICTURE OF HOW IT WORKS · NO REAL DATES OR AMOUNTS): 1B's blue tag THE
  GROWTH TRAP · CHAPTER IV at the head (a pulse as the camera lands, just after "trap"); a beech pattern-maker's rule marked
  in MONTHS (ticks, no numerals) across the card; 3F's blue ? over it. On "factories" the FACTORY chip lights and two blue
  studs hang under the rule at month 0 (PAID UP FRONT); from "factories" to "stores" the months pass and a row of PUNCHED
  HOLES opens column by column along the rule (13 columns); on "pay" three blue studs stand over the rule at month 6 (STORES ·
  PAY MONTHS LATER), the top one marked + PROFIT; the blue bracket over the span closes and the ? becomes THE CASH GAP. On
  "bigger" A BIGGER ORDER lights and both columns double in pencil; the studs out fill on "cash", the holes deepen to four
  rows ("up front" -> "profit"), the six studs back fill on "profit" (+ PROFIT: the top two). Legend: CASH (blue) / CASH
  STILL OUT (a hole).
- B (44-45) AN ILLUSTRATIVE EXAMPLE · NOT NIKE'S NUMBERS (lit on "example"): a generic shoe drawn as a pattern, inked on
  "Each pair"; two pattern-maker's dimension lines (one unit = $1): COST $10 on "ten", PRICE $15 on "fifteen" (the extra
  length in blue), A PAIR. YEAR 1 · 1,000 PAIRS (on "thousand"): the CASH sheet (5 a row, ONE STUD = $1,000 · IN THIS
  EXAMPLE) holds ten blue studs; on "pay" they fly off one by one into the FACTORY chip (−$10,000); on "fifteen thousand
  back" fifteen fly in from the STORES chip and fill the sheet (+$15,000); on "Five" its third row is looped in blue:
  +$5,000 PROFIT. Note: THE PAIRS, COSTS AND PRICES ARE MADE UP TO SHOW HOW THE TRAP WORKS.
- C (46-47) YEAR 2 · 2,000 PAIRS (on "two") · DEMAND ×2 (on "doubles"); left CASH FROM YEAR 1 (15 blue studs, $15,000); on
  "factory" THE FACTORY'S BILL is laid out in pencil (20 studs), $20,000 on "twenty"; on "fifteen" the 15 blue studs fly over
  and fill 15 of the 20 (pencil outlines stay behind); STILL PROFITABLE on "profitable" (YEAR 1 MADE +$5,000); on "short" a
  steel punch goes down the last five (a click each, the discs jump aside): punched through, SHORT $5,000 lands in blue. The
  camera holds 0.45 s after "short" (the line's last word) and reaches 4D at L(48) + 0.5.
- D (48-49) P05 (PHOTO: A MODERN NIKE STOCKROOM; cropped) with the blue tag KNIGHT'S ACCOUNT · SHOE DOG (on "Knight"); THE
  SQUEEZE (on "squeeze") ≈ +83% A YEAR on "doubled" (AVERAGE SALES GROWTH · 1972 TO FISCAL 1981, as 1B); the bill sheet
  again as a picture (15 blue, 5 holes; EACH ORDER, PAID FOR FIRST on "orders"; A PICTURE, NOT DATA); on "bigger" a fifth row
  is punched (10 holes); on "borrowed" the gum tag BANK LOANS lights and ten GUM studs fly from it into the holes up to
  "lend": BORROWED (gum) · GUM = BORROWED MONEY.
- E (50-51) 1975 (on "nineteen") and the blue tag KNIGHT'S ACCOUNT · SHOE DOG (on "telling"); the gum tag HIS BANK (on
  "banks", a pulse on "nervous"); the sheet with its ten gum studs; on "dropped" a blue ink stamp THE BANK DROPS IT · 1975
  lands under the bank's tag and the ten gum studs fly back into it (holes again); on "Nissho" 2B's NISSHO IWAI / TRADING
  HOUSE · JAPAN tag lights (stage 2's recipe; SINCE 1971: CREDIT FOR ORDERS); on "paid off" ten gum studs fly from it into the
  holes; BANK PAID OFF with a blue tick on "bank"; the KNIGHT'S ACCOUNT tag pulses on "account". The bank is never named.
- F (52-54) 1976 AND 1977 · SALES on 3F's scale (ONE STUD = $1 MILLION, pitch 170, five a row, black, rows stacked up from
  the bottom): 14 studs and $14M on "fourteen", 28.7 studs and $28.7M on "twenty-eight"; right four gum studs set on
  "Borrowing" with a gum U-turn arrow (MUST BE REPAID), BORROWED · KEPT IT ALIVE on "alive"; THE COMPANY (a 6 x 3 sheet of
  pale studs: OWNERSHIP, AS A PICTURE) on "company"; on "piece" four of its studs are cut round in blue and lifted: FOR SALE;
  the blue arrow out LEFT. Last key `E(54) − 0.15`. Then U4 (IV · GROWING BROKE / PROFITABLE, AND STILL SHORT / THE BIGGER THE
  ORDER, THE BIGGER THE GAP), J5.

### What chapter 5 contains (`chapters/ch05.py`, row 5, travelled RIGHT: 5A at x = 0 ... 5F at x = 27,000)
- A (55-56) DEC 2, 1980 (on "December") · NIKE GOES PUBLIC (on "public") · 2,000,000 SHARES in blue (on "two"; no price per
  share). Top right THE COMPANY with 4F's piece cut round in blue: the piece flies into the INVESTORS chip on "offering";
  on "shares" four blue studs come back from it along the SHARES lane (a blue arrow in). Two lanes compare: BORROWED (4F's
  gum studs, lit on "Money"; BANKS; an arrow in and a curved return arrow: MUST BE REPAID) and SHARES (lit on "selling"; the
  return arc in pencil is struck through with a blue cross on "never": NO REPAYMENT).
- B (57-59) The camera lands CLOSE (zoom ≈ 1.55) on the left half: two leather class chips, CLASS A (dark chestnut, lit on
  "control") and CLASS B (tan, on "classes"), CONTROL STAYS WITH KNIGHT; 1977 · $28.7M as a small sheet (28.7 black studs,
  six a row, pitch 56; ONE STUD = $1 MILLION). On "fiscal" the camera pulls back to the whole card (≈ 1.4 s): a big sheet of
  457.7 studs (24 a row, the SAME pitch) laid out in pencil as the pull-back starts, set down in black from "four hundred":
  FISCAL 1981 · $457.7M (ONE STUD = $1 MILLION · ONE SCALE FOR BOTH); a blue arrow from the small sheet to the big one and
  ×16 IN FOUR YEARS on "sixteen". PROFIT (blue, same scale): 1977 1.5 studs, $1.5M on "one point five"; FISCAL 1981 25.9
  studs, $25.9M on "twenty-five".
- C (60-61) Left (1980): a blue #1 beside two name plates in plain type, ADIDAS over NIKE; on "passed" NIKE slides up past it
  into the #1 place (lit); #1 IN U.S. ATHLETIC SHOES · 1980 on "America's" (SOURCE: AP · OCT 2, 1981). A stitched divider.
  Right: 1983 · A RING AND SHARES (on "nineteen"), CAROLYN DAVIDSON (on "Carolyn"), 2C's $35 invoice (RECREATION; HER $35
  INVOICE · 1971); a plain gold ring (A PLAIN RING, DRAWN: no emblem, not a Swoosh) on "gold"; a SHARES chip on "shares" (no
  count); REPORTED on "according" (SOURCE: CNBC · SEP 5, 2018).
- D (62-63) 1984 · THE SLUMP: FISCAL 1984 (on "eighty-four"), YEAR ENDING MAY 1984 (on "May"); PROFIT as a picture (A
  PICTURE: 10 STUDS = THE YEAR BEFORE'S PROFIT): on "fell" three studs break off and fall down the card while the strip tips
  down 4°; ≈ −30% on "thirty". SEP–NOV 1984 (on "November") · A QUARTERLY LOSS (on "lost"): a steel punch goes through 2.2 of
  three cells (ONE STUD = $1 MILLION), −$2.2M on "two"; ≈ 400 LAYOFFS on "four hundred", 1984 (plain type, no drama).
- E (64-66) P06 (PHOTO: AN AIR JORDAN 1 · A MODERN REISSUE SHOWN) laid out left, its blue tag AIR JORDAN 1 on "Air"; the chip
  1984 · PROFIT ≈ −30% · THE SLUMP lights on "slump"; a paper swing tag swings in on "bet": THE BET, and MICHAEL JORDAN lands
  on it in plain type on "Michael"; OCT 1984 · SIGNED on "October" with THE WIDELY DOCUMENTED DATE / ONE HISTORY SAYS 1985;
  ROOKIE on "rookie"; APR 1985 · ON SALE in blue on "April". No contract value, no first-year sales, no picture of Jordan.
- F (67-69) MYTH CHECK, two columns and a stitched divider: an ink stamp "BANNED" (in brown ink, not blue) lands on "banned";
  THE AD SAID and WHAT NIKE'S AD CLAIMED light on "famous"; SNEAKER HISTORIANS (on "historians") · COMPLEX · 2017 (on
  "Complex") · MOST LIKELY: (on "most") · AN EARLIER MODEL (on "earlier") · AIR SHIP in blue on "Air"; line 69: the chip
  NEXT: NIKE TODAY · FISCAL 2017–2026 lights on "now", a blue ? on "why" (a pulse on "bets"), the blue arrow out RIGHT. Last
  key `E(69) − 0.15`. Then U5 (V · THE JORDAN BET / DEC 2, 1980 · 2,000,000 SHARES / SIGNED OCT 1984 · ON SALE APR 1985), J6.

### Checked (stage 3, final code)
- `out/contact_ch04.jpg` (43 stills: a still per line, the U3 -> J4 -> 4A turn, every glide's middle, the hits, the U4 -> J5
  turn) and `out/contact_ch05.jpg` (44 stills: per line, the glides, the hits incl. 5B's pull-back, the U5 -> J6 turn to the
  ch6 placeholder); strips of every glide and the three turns (`out/strips_ch04.jpg`: the turn 3->4, A->B ... E->F, the turn 4->5;
  `out/strips_ch05.jpg`: A->B (the zoom-in), 5B's pull-back, B->C ... E->F, the turn 5->6): the
  hide and its tools between the cards, the needle leading, the blue stitches closing behind, no empty frame; the joins U3 ->
  J4 -> 4A, U4 -> J5 -> 5A and U5 -> J6 -> 6A (placeholder) are clean. `out/contact_ch02.jpg` was overwritten by a check probe
  and re-made (a still per line + the turns, glides and hits).
- Full-size 1080p frames of every card looked at (`scratchpad/L028/stage3/hd3_*.jpg`, `hd4_*.jpg`).
- 720p drafts with voice: `out/draft_ch04.mp4` (202.5-276 s: from 3F's last line through U3, J4, chapter 4, U4, J5 to 5A) and
  `out/draft_ch05.mp4` (271.5-351 s: from 4F through U4, J5, chapter 5, U5, J6 to the ch6 placeholder); frames pulled at the
  hit words: `out/draft_ch04_frames.jpg`, `out/draft_ch05_frames.jpg`.
- `scratchpad/L028/tools/checks.py films/L028_nike 206 349 0.2`: 0 findings; `rule4.py ... 1 69`: nothing. Texts drawn inside
  items checked by hand against the lines spoken while visible (Chip FACTORY / STORES / BANKS / INVESTORS / SHARES / 1984 ·
  PROFIT ≈ −30% · THE SLUMP / NEXT: NIKE TODAY · FISCAL 2017–2026; LeatherTag BANK LOANS / HIS BANK / NISSHO IWAI · TRADING
  HOUSE · JAPAN / CLASS A / CLASS B; InkStamp THE BANK DROPS IT · 1975 / "BANNED"; SwingTag THE BET / MICHAEL JORDAN;
  SwapPlates ADIDAS / NIKE; Invoice INVOICE / TOTAL / $35 / RECREATION): no 3-word repeat. Sizes: the smallest readable item
  text is the stamp's 1975 (≈ 22 px caps); the small 5C invoice's own TOTAL / RECREATION words are decorative (≈ 13-16 px, as
  2F's small invoice), RECREATION is typed at 84 under it.
- Rule-5 traps avoided while writing: "a shoe company" (42), "the factory wants" -> THE FACTORY'S BILL (46), "$20,000 UP
  FRONT" -> $20,000 (46, caught by make_beats), "Knight kept control" -> CONTROL STAYS WITH KNIGHT (57), "two classes of"
  (57), "top athletic shoe seller" -> #1 IN U.S. ATHLETIC SHOES (60), "gold Swoosh ring" -> A RING AND SHARES (61), "many
  later reports" -> REPORTED (61), "the year to May" -> YEAR ENDING MAY 1984 (62), "the three months" (63), "the Air Ship" ->
  MOST LIKELY: AIR SHIP (68), "an earlier Nike model" -> AN EARLIER MODEL (68), "the league objected" (68), "never has to be
  paid back" -> NO REPAYMENT (56), "financing its orders" -> SINCE 1971: CREDIT FOR ORDERS (51), "paid off the bank" -> BANK
  PAID OFF (51), "a piece of" (54), "the lasting fix" (53).
- Fixed after the passes: 4A's ? and THE CASH GAP overlapped while the ? faded (the ? now leaves 0.5 s earlier); 4A was
  crowded at the top and empty below (the picture moved down and grew: pitch 110, 260 px a month); 4A's + PROFIT had no mark
  (a short blue bar now marks the profit studs); 4B's loop cut into row 2; 4C's SHORT $5,000 landed as the camera left (the
  card now holds 0.45 s after "short"); 4D's photo tag ran into THE SQUEEZE and its photo note into A PICTURE, NOT DATA
  (re-spaced, the note shortened); 4E's pulse ran off the card top (smaller), its stamp repeated the tag (now 1975), the gum
  legend had no swatch; 4F's piece-cut line ran along the whole top row (BlockSheet.poly fixed), the U-turn arrow bowed into
  the studs, MUST BE REPAID crowded THE COMPANY; 5A's strike cross sat on NO REPAYMENT (the cross moved along the arc, the
  labels centred further right); 5B's close-up showed the big sheet's pencil and FISCAL 1981 cut at its right edge and ×?? in
  its middle (they now appear with the pull-back, ×16 only on its word), its PROFIT label sat in the caption band (laid out
  halfway through the pull-back), the close-up was left-heavy (its column is centred under the chips); 5C's left half was
  empty (bigger plates; a meta line PLAIN TYPE · NO LOGOS SHOWN dropped) and REPORTED was said twice; 5E's source note was
  below 84 (now full width); 4E's source note was 19.9 px caps (shortened).

### What stage 4 must know (from stage 3)
- Same key pattern (first key `L(first) + 0.45 .. 0.5`, last `E(last) − 0.15`, glides 1.0-1.2 s, holds drift zoom × 1.0 ->
  1.036 and 10-35 px; even chapters drift −x). A hit on a card's LAST word: hold 0.4-0.5 s after it and shorten the glide
  (4C does: its last key is `W(47, "short") + 0.45`, 4D's first `L(48) + 0.5`). A close-up arrival followed by a pull-back
  reveal works (5B: `frame(..., 1800, 900, zoom=1.55)` then the card frame 1.4 s later); lay out the hidden half only as
  the pull-back starts so nothing is cut by the frame edge during the close hold.
- **Chapter VI opens on Nike today**: 5F ends on the chip NEXT: NIKE TODAY · FISCAL 2017–2026 and a blue ? (line 69: "why is
  it reversing one of its biggest bets?"); 6A (P07 + the June 2017 push) answers it.
- **Callbacks for chapter VI**: lesson one GROWTH EATS CASH (6F) should bring back **4C's punched bill** (5 a row: 15 blue
  studs, the last five punched through) and/or **4A's cash-gap picture** (rule in months, blue out under it, blue back over
  it, punched holes between); 4D-4E's GUM studs = borrowed (gum is also "tied up": inventories + receivables $13.4B as gum
  studs fits the code); **5A's two lanes** (BORROWED: MUST BE REPAID / SHARES: NO REPAYMENT) for any financing point;
  **5B's CLASS A / CLASS B chips** (LeatherTag, chestnut with FOIL ink for A, tan for B) for 6E's Swoosh, LLC ≈ 79% OF CLASS A
  and 3/4 OF THE BOARD; **5E's swing tag** (MICHAEL JORDAN) and the 1A sheet for Jordan Brand $7.0B (6E); **5C's invoice +
  plain gold ring** for lesson two (A BRAND IS EARNED: $35 in 1971 ... 55 YEARS).
- **Unit**: chapters IV-V used ONE STUD = $1 MILLION for Nike's figures and ONE STUD = $1,000 only on 4B-4C (the example, said
  on the cards); pictures without a unit say so (4A A PICTURE OF HOW IT WORKS · NO REAL DATES OR AMOUNTS, 4D A PICTURE, NOT
  DATA, 4F OWNERSHIP, AS A PICTURE, 5D A PICTURE: 10 STUDS = THE YEAR BEFORE'S PROFIT). Chapter VI switches to $1 BILLION
  (frame 0 already showed it): say so on the card where it changes.
- **New items (items.py) and the sounds they cue** (stage 4's sound pass): `MonthRule` (none: a good place for a soft wood
  tap as it lands, 4A), `StudMove` "clacks" over its stagger (studs flying: a soft rubber flick per stud would fit; 4B's
  flights to FACTORY / from STORES, 4C's 15 studs into the bill, 4D-4E's gum studs, 5A's piece and blue studs), `Punch`
  "click" per hole (a hole punch's click; 4C ×5, 4D ×5, 5D ×3; it also shakes the camera lightly on its first hit), `CropPrint`
  none, `FallSheet` "slide" (studs falling: a light tumble, 5D), `GoldRing` "pop" (a small metallic ting would fit, 5C),
  `SwapPlates` "slide" (5C), `CurveArrow` silent by default (sfx=True gives pencil + pencil on the strike; 5A's strike is
  silent now: a pencil scratch on "never" would fit). Old items used: `StudSheet` clacks (most sheets with only static fills
  pass `sfx=False`; the 4A hole columns sound once), `Chip` pop, `LeatherTag` pop (BANK LOANS, HIS BANK, NISSHO IWAI, CLASS
  A, CLASS B), `InkStamp` stamp (THE BANK DROPS IT, "BANNED"), `SwingTag` pop + pencil, `Bracket` pencil, `Loop` silent,
  `Ping` pop (4A tag, 4E bank and tag, 5F ?), `Check` pencil, `BlockSheet` clacks/slide (4F's piece), `Arrow` pencil (the
  chapter arrows), `Invoice` silent on 5C (sfx=False).
- `ctx.W` words met: W(42, "pay for") (the second "pay": "pays" comes first), W(53, "company", nth=1) (the second
  "company"), W(51, "bank") (only once there; in line 50 "banks" comes first), W(66, "Air"), W(68, "Air Ship"),
  W(61, "according").
- Render speed (720p, 3 workers): ch4's 73.5 s (2,205 frames) in 333 s; ch5's 79.5 s (2,385 frames) in 423-440 s (1.9-2.6 frames/s a
  worker); probe sheets of 40-45 stills take under a minute; `checks.py` over 143 s takes seconds.
- Probe sheets and drafts land in `out/` (git-ignored); `probe_ch.py N` OVERWRITES `out/contact_chNN.jpg`: use
  `probe_ch.py 0 --times ...` (contact_custom.jpg) for ad-hoc looks at finished chapters.

### Unsure (stage 3)
- 4A is a picture of the mechanism (no figures, no months numbered): the rule's month ticks and "month 6" for the stores'
  payment are schematic; the card says A PICTURE OF HOW IT WORKS · NO REAL DATES OR AMOUNTS. Its stud counts keep the
  example's proportions (out 2 -> back 3, doubled to 4 -> 6; `GAP_*` asserted).
- 4B's dimension lines use one length unit per dollar (COST 10 units, PRICE 15); no figure beyond the example's own.
- 4D: P05 is a modern Nike stockroom (PHOTO: A MODERN NIKE STOCKROOM), not a 1970s one; it illustrates stock paid for before
  it sells. The sheet with holes and gum studs is a picture of Knight's account (A PICTURE, NOT DATA); the fifth punched row on
  "orders kept getting bigger" is a picture too. ≈ +83% A YEAR is the 1972-81 average (stage 1's, as 1B).
- 4E: "Nissho Iwai paid off the bank" is drawn as gum studs from the NISSHO IWAI tag filling the holes (still borrowed money:
  gum); the screen does not say the debt moved to Nissho Iwai or on what terms (not in the old research). HIS BANK is unnamed.
- 4F: the four gum studs with a return arrow (MUST BE REPAID) and THE COMPANY sheet with a piece FOR SALE are pictures; the
  company sheet carries no share unit (OWNERSHIP, AS A PICTURE).
- 5A: the INVESTORS / BANKS chips and the four studs in each lane are a picture of the difference (no amounts); the IPO raised
  money from 2,000,000 shares, its price is left out (old spec).
- 5B: CONTROL STAYS WITH KNIGHT restates line 57; the old research does not give 1980's class rights (the 3/4-of-the-board
  rule is the fiscal 2026 10-K's), so the chips say only CLASS A / CLASS B.
- 5C: the name plates show only the order (Adidas, then Nike on top) and #1 for Nike in 1980 (AP: "overtook Adidas as top U.S.
  athletic shoe seller 'last year'"); no rank is given to Adidas.
- 5D: the ten-stud profit strip is a picture of "almost 30%" (3 of 10 fall); fiscal 1983's profit in dollars is not in the
  old research.
- 5E: the swing tag says THE BET and MICHAEL JORDAN (plain type; no likeness); the photo is a modern reissue of the Air Jordan
  1 (its own logos are inside the credited photo).
- 5F: "BANNED" is shown as THE AD SAID / WHAT NIKE'S AD CLAIMED, the historians' view as MOST LIKELY: AIR SHIP (Complex, 2017),
  hedged as the voice is; no ad date is given (not in the old research).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I The shoe dog | `chapters/ch01.py` | 1-18 | 0.40 | 91.59 | 91.2 s | 281 | row 1 (y 0), right | BUILT (stage 1) |
| 2 II The breakup, and a $35 logo | `chapters/ch02.py` | 19-29 | 94.39 | 145.36 | 51.0 s | 161 | row 2 (y 2,700), left | BUILT (stage 2) |
| 3 III The waffle iron | `chapters/ch03.py` | 30-41 | 148.16 | 205.75 | 57.6 s | 168 | row 3 (y 5,400), right | BUILT (stage 2) |
| 4 IV Growing broke | `chapters/ch04.py` | 42-54 | 208.55 | 271.69 | 63.1 s | 192 | row 4 (y 8,100), left | BUILT (stage 3) |
| 5 V Going public, and the Jordan bet | `chapters/ch05.py` | 55-69 | 274.49 | 346.53 | 72.0 s | 220 | row 5 (y 10,800), right | BUILT (stage 3) |
| 6 VI Nike today, and three lessons | `chapters/ch06.py` | 70-91 | 349.33 | 462.50 | 113.2 s | 332 | row 6 (y 13,500), left | BUILT (stage 4) |
| Finale | `chapters/finale.py` | 92-93 | 466.10 | 474.79 | 8.7 s + 6.91 s tail (end 481.70) | 33 | U6, then the lift-off to the whole hide | BUILT (stage 4) |

Words: 1,387 spoken. Pauses between chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`.
**End screen**: the last 16 s are 465.699-481.699 (`meta.json` `end_screen`), from `L(92) − 0.4`; line 91 ends at 462.50
and its 3.6 s gap is the lift-off. Stage loads: stage 2 = 329 words (108.6 s of lines), stage 3 = 412 words (135.1 s),
stage 4 = 332 + 33 words (113.2 s + the finale) plus sound, render, thumbnail and pipeline files.

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six cards over a TO BUILD line), so the film always builds. Copy the
shape of `chapters/ch01.py` (one block per card, A ... F, each ending with its camera keys).

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) − 0.3, E(last) + 0.4]`. Items may appear up to
   0.8 s before `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there** (the U tag
   stamped at `E + 0.30`, held `E + 0.55 .. E + 1.10`, the J tag held `L − 0.45 .. L − 0.10`, its numeral foil-stamped
   blue at `L − 0.30`). Put a chapter's LAST key at **`E(last) − 0.15`** and its FIRST key at **`L(first) + 0.45 ..
   0.55`**. Chapter 6 ends on its last card at `E(91) − 0.15`; the finale owns everything after.
2. **Own cards only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1780` and `y ± 780`
   of a card's centre (type at least 7 % below the frame's top, everything else 5 % inside, nothing readable below the
   74 % line = `y + 841` at the card zoom). Do not draw on the tags (scene.py owns them). End the chapter with a blue
   `Arrow` out of card F along `ctx.along(n)`. Cards are upright: never rotate a whole card; small `rot` on photos and
   paper is fine.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when `facts.py` asserts it: add the assert in a new block at the END of facts.py, never inside the
   verbatim MODEL BLOCK or stage 1's block). **A fact lands at once: `ctx.Land(x, y, size, value, t, fmt=lambda v:
   F.SOME_S, spin_from=...)`** or is static text; never a rolling number. Stud sheets (`StudSheet`) are pictures of the
   unit (fine to sweep).
4. **Dating, as the old spec**: today = NIKE 10-K, FISCAL 2026 (YEAR TO MAY 31, 2026; filed Jul 15, 2026), Swoosh LLC's
   stake JUN 30, 2026, inventories / receivables MAY 31, 2026; FY2024 / FY2017 shares = those years' 10-Ks; early years =
   IDCH (1964, 1965, 1972, 1974, 1976) and AP · OCT 2, 1981 (1977, fiscal 1981, profit $1.5M -> $25.9M, the Adidas pass in
   1980); the handshake JAN 25, 1964 (Nike); the patent FILED AUG 30, 1972 · GRANTED FEB 26, 1974; the IPO DEC 2, 1980
   (Motley Fool, 2019) and 2,000,000 shares (IDCH); fiscal 1984 profit ≈ −30%, −$2.2M (Sep–Nov 1984), ≈ 400 layoffs
   (IDCH); CNBC SEP 5, 2018 (the 1983 gift, REPORTED); Complex, 2017 (the Air Ship). Shoe Dog-only claims say KNIGHT'S
   ACCOUNT · SHOE DOG; KGW's say AS REPORTED BY KGW; the Swoosh story and the first shoe say NIKE'S ACCOUNT / NIKE'S
   ARCHIVE; Jordan's signing says OCT 1984 (THE WIDELY DOCUMENTED DATE; ONE HISTORY SAYS 1985); reissues say A MODERN
   REISSUE SHOWN; the cash example says AN ILLUSTRATIVE EXAMPLE · NOT NIKE'S NUMBERS; every drawn document says RECREATION.
   LEFT OUT (never shown or said): the IPO price per share, Jordan's contract value, Air Jordan first-year sales, the
   number of Davidson's shares, the bank's name, any FBI story.
5. **Show a phrase one way**: do not type on screen, word for word, what the narrator says (3+ consecutive words). Check
   with `scratchpad/L028/tools/rule4.py PROJECT first last` (and `make_beats.py` for `typed`).
6. **One accent: BLUE** (`BLUE` fills / rings / threads / arrows, `BLUE_DEEP` type) = cash, the key figure of a line.
   `INK` for everything plain; `MUTE` for notes; `GHOST` / `DIMTXT` for pencil skeletons and unlit labels. The money's
   materials: BLACK rubber = sales, BLUE = cash / key figure, GUM = owed / tied up / borrowed (`GUM_INK` as type), a
   punched HOLE = cash missing. No other colour.
7. **No card may arrive half-empty**; no empty slot that reads as a missing image. Lay a card out on arrival (pencil
   studs, dim `LitTxt`, pale `Chip`s, `Land(spin_from=...)` ? figures) and light things on their words.
8. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New
   reusable items go in `items.py` (add a line to its docstring). No stock recommendation; no logo drawn (never the
   Swoosh, the Nike wordmark, the Jumpman, the Tiger stripes or a real shoe's trade dress: `draw_shoe` is generic).

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`; a case-insensitive SUBSTRING of the spoken text: use `nth` or a longer piece, e.g. W(15, "six dollars") because "six" is in "sixty") |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once |
| `ctx.st(ch, k)` | centre of card k (0..5) in visiting order; `ctx.ulabel(ch)` its U tag, `ctx.jlabel(ch)` its J tag, `ctx.along(ch)` the seam's direction ((1, 0) odd, (-1, 0) even), `ctx.seam_y(ch)` the seam's y |
| `ctx.frame(t, x, y, w=3600, h=1600, zoom=None, rot=0, strength=0.3, radius=None, light=None)` | camera + lamp key that frames a block in the safe box (6 %-72 % of the height); returns the zoom; `ctx.fit(w, h)` = 0.899 for a card |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down (half-card close-ups) |
| `ctx.head(text, x, y, t, size=110)`, `ctx.note(text, x, y, t, size=84)` | card header (MUTE, tracked; `y − 620`) and source line (84 is the floor; `y + 640 .. 760`) |
| `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.ACCENT` (BLUE), `ctx.ACCENT_DEEP`, `ctx.GHOST` | colours (`GUM`, `GUM_INK`, `RUBBER`, `DIMTXT`, `MANILA` ... from items) |
| `ctx.F` | `facts.py` |
| `ctx.board`, `ctx.band`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.BenchBoard`; `Veil(ctx.board, ...)` sinks an old cluster back into its card; `board.lit_s(t)`, `board.point(s)`), the caption mask, the stamped payoffs (`items.LabelMark`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(91) + 0.1`) |

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L028_nike/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L028_nike/probe_ch.py 2 --extra 101.5,104    # add in-between moments
python3 films/L028_nike/probe_ch.py 0 --times 95.2,96.0 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L028_nike/probe_ch.py 7                      # the finale (lines 92-93 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L028_nike --t0 80 --t1 150 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
```
Scratch tools (stage 1; they may be gone with the machine): `/tmp/claude-0/s/304593061043/scratchpad/L028/tools/`:
`checks.py PROJECT T0 T1 [step] [maxspeed]` (every text at the camera's holds: EDGE 5 % / 7 %, LOW under 74 %, SMALL under
20 px caps at 1080p, OVER overlaps; it does not see Chip / Invoice / TermPaper / Analogy / StakeJoin texts), `rule4.py
PROJECT first last` (+ `checks_lib.py`), `strips.py PROJECT OUT t0:t1[:n] ...`, `stills.py PROJECT OUTPREFIX t,t,... [size]`,
`frames.py VIDEO OUT t,t,... [cols] [labels]`, `medium_check.py` (Whisper medium.en, beam 5), `name_test.py` +
`spec_word.py` / `spec2.py` (pronunciation tests, spectrograms), `make_meta.py` (writes meta.json and measures the
description as `pipeline/upload.py` builds it), `set_tail.py`, `heroes_s1.py`, `make_est.py` (a scratch copy with an
estimated timing). `scratchpad/L028/make_script.py` + `notes.json` wrote script.json (do NOT re-run for text: the voice
is frozen). The scratch copy for estimated timing needs `scratchpad/L028/_kit` -> `films/_kit` (a symlink).

## Known quirks and traps

- `cond` = Bebas Neue: CAPS ONLY; it HAS "≈ − – · ¢ × ÷"; NO "✓" or "→" (boxes): `items.Check`, `Arrow`. `mono` = Liberation
  Mono (mixed case is fine there), `hand` = Homemade Apple.
- skia's `Image.toarray()` is BGRA by default; textures here are built from numpy with `kRGBA_8888_ColorType`.
- skia-python `Path` has no `makeOffset`: translate the canvas instead. `_tile` clips to its rect.
- `Land` / `Num(spin_from=...)` shows ? figures from `spin_from` until the word: a card can be laid out on arrival.
- `LitTxt`'s dim colour (`DIMTXT`) reads as laid out; a tease that must be INVISIBLE before its word should be a plain
  `Txt` with `t_in` on the word.
- `StudSheet` draws every stud each frame (458 studs are fine); its fills sweep by stud index (row by row from the
  top-left, or from the bottom-left with `rows_up=True`); a fractional `hi` splits a stud between two styles.
- The hide's tonal fall-off and the tools are part of the cached board: far away (zoom < ~0.35 at 1080p) the board is one
  cached image, close up live vectors (`BenchBoard.base`). `lit_s` follows the camera: a wide pull-back centred on another
  row would stitch the seam ahead; keep pull-backs centred on the chapter's own row.
- Kit `Txt` takes no `sfx=`. `kit.Tag(text, x, y, size, t_in, rgb=BLUE, text_rgb=(255,255,255))`: (x, y) = TOP centre.

## Remaining checklist

- [x] Stage 1: facts, script (lint clean), the voice (built, checked with medium.en, FROZEN), meta.json, photos.json +
      assets, LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py), chapter 1 built, probed, stripped, 720p draft with
      its frames (25 Dec 2026).
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/overrides.json`,
      `audio/voice_check*.json` and `fonts/` with the film as soon as possible (the owner's job: this stage does not commit or push).
- [x] Stage 2: chapters 2 and 3 (`chapters/ch02.py`, `ch03.py`), probed, stripped (incl. the turns 1->2, 2->3, 3->4), 720p
      drafts with their frames; hero / typed of lines 19-41; photos.json (R3, the patent drawing); STATE.md updated (25 Dec 2026).
- [x] Stage 3: chapters 4 and 5 (`chapters/ch04.py`, `ch05.py`), probed, stripped (incl. the turns 3->4, 4->5, 5->6), 720p
      drafts with their frames; hero / typed of lines 42-69; photos.json (R0b, R1 extended); STATE.md updated (25 Dec 2026).
- [x] Stage 4: chapter 6 (`chapters/ch06.py`), `chapters/finale.py`, continuity and sound passes (effects with a word guard,
      a score), full 1080p render and review, captions (end-screen captions under the hide: `burn_captions_end.py`),
      `credits.md`, `meta.json` (`thumb_t` 14.5), unused photos out of `photos.json`, `tools/film_spec.py` (25 Dec 2026).
