# L025_credit_cards_business: build state (read this first, then LAYOUT.md)

Long cinematic film, 1920x1080, **7:01.7 (421.68 s)**, 109 lines, 1279 spoken words, 6 takes. "How Credit Card Companies
Really Make Money". Airs Friday 1 Jan 2027, 23:30 IST. Remake of `L004_credit_cards_business` (owner order: OLD RESEARCH
ONLY; no new research). Built in 4 stages by separate agents (stage 1: 21 Dec 2026).
**STATE: FINISHED (stage 4, 24 Dec 2026).** All six chapters and the finale are built, the sound is mixed (effects with this
board's own blips, clinks, chirps and relay clicks, guarded so no effect sits on a word; a quiet synthesised score), the full
1080p film is rendered, captioned and reviewed, and the pipeline files are written (`pipeline/specs/L025_credit_cards_business.json`,
`output/L025_credit_cards_business.mp4`, `_thumb.png`, `_chapters.txt`). Read "Done (stage 4)" for chapter 6, the finale, the
sound, the render and how to rebuild them. Nothing is uploaded, scheduled, committed or pushed (upload is the owner's
pipeline's job; it airs Fri 1 Jan 2027, 23:30 IST). Earlier: stage 1 (facts, script, voice (FINAL, frozen), metadata, photos,
layout, scaffold, chapter 1), stage 2 (chapters 2-3), stage 3 (chapters 4-5); the voice was re-recorded on a new machine on
24 Dec with the same seeds and identical timings, and committed with the fonts.

Models for structure and quality: `films/L024_inflation/` and `films/L023_netflix_blockbuster/` (finished; the same 4-stage
plan, the same `ctx` pattern, turns and end-screen method). This film must NOT look like them: it is **THE PAYMENT CIRCUIT:
one giant printed circuit board on a dark bench mat (green solder mask, copper traces, vias, small parts, white
silkscreen); the money's path is a BUS of five traces that meanders down column 1, up column 2, ... (one column per
chapter); stations are calm ZONES (dark copper pours with silkscreen outlines); the bus LIGHTS UP SIGNAL BLUE behind the
camera; ONE accent, SIGNAL BLUE (a lit status LED)**. Second motif: **ONE GOLD PAD = $1 BILLION** (gold SMD pads; a HOLLOW
pad = money that went elsewhere). The five parties are IC chips; messages run as blue beads, money as gold pads. See
LAYOUT.md.

## Done (stage 4, 24 Dec 2026): chapter 6, the finale, continuity, sound, render, thumbnail, pipeline files

Started from the committed state on a new machine (the earlier stage-4 attempt's files were gone). The re-recorded voice was
checked first: chapters 1-5 probed again (`out/contact_ch01.jpg` ... `contact_ch05.jpg`, a still per line) and every one of the
1,279 word starts in `audio/words.json` sits on voiced audio in `audio/narration.m4a` (one exception: line 88's first word "A",
a near-silent cut, as before): the chapters land on their words with this audio.

### What chapter 6 contains (`chapters/ch06.py`, column 6, travelled UP: 6A at y = 13,500 ... 6F at y = 0; read its docstring)
- A (91-93) LOOK INSIDE A CARD BANK: right, a big YOUR BANK chip (`items.DecapChip`) lights on "card bank" and its lid comes off on
  "Look"; inside, the die holds 28.2 pad slots (the unit, 8 a row) that fill gold on "twenty-eight" ($28.2B TOTAL NET REVENUE · IN
  ONE YEAR lands); on "four" the first 22.1 light blue and 78% lands on "five" (FROM INTEREST; $22.1B NET INTEREST INCOME on
  "interest"; $6.1B NON-INTEREST INCOME after it). Left: CREDIT CARD BUSINESS · 2024 and CAPITAL ONE light on "Capital". The source
  line says TABLE 8, CREDIT CARD BUSINESS RESULTS · 2024 COLUMN (`F.SRC_COF_T8`): the card-business column, not 5B's consolidated
  Note 18. Note: NET INTEREST INCOME = INTEREST EARNED − INTEREST PAID · BLUE PADS = INTEREST · ONE PAD = $1 BILLION.
- B (94-96) FROM REVENUE TO PROFIT: a waterfall in pads, five columns that share ONE pile (5 pads a row, piling up, pad 108):
  REVENUE 28.2 gold from the arrival; the other columns wait as dashed slots of their own slice of the pile (`F.WATERFALL`); on
  "ten" CREDIT LOSSES goes hollow (−$10.3B, BAD LOANS) and the revenue column's top slice dims; on "thirteen" COSTS (−$13.6B, INCL.
  MARKETING on "marketing"); on "taxes" TAX (−$1.0B); on "three" the 3.3 pads left light blue: $3.3B NET INCOME · WHAT IT KEPT.
- C (97-98) left, PROFIT PER $1 OF REVENUE: two $1 bars (3C's look): CAPITAL ONE · CARDS 12¢ on "twelve" (2024 · $3.3B ÷ $28.2B),
  VISA 51¢ on "fifty-one" (FISCAL 2026 · $23.5B ÷ $45.9B). Right: RISK on "risk" (WHO HOLDS THE LOANS / AND TAKES THE LOSSES); a
  CARD LOANS gold bar laid out from the arrival loses its last 5.88 % in blue on "six" and 5.88% lands (WRITTEN OFF IN 2024 · NET
  CHARGE-OFF RATE); VISA: NO LOANS TO WRITE OFF (3D's callback). Both sources as notes.
- D (99-101) AN EXAMPLE CARD, NOT A PRODUCT: a generic card (rewards tier) and a YOU chip (lit on "you"); the card's chip pings on
  "card"; PAID IN FULL (an LED) on "full". Right: $1,000 on "thousand" · A MONTH; twelve month LEDs light across the year; × 12
  MONTHS × 2% (on "two") CASH BACK; +$240 on "two hundred" (IN REWARDS · PER YEAR); $0 INTEREST on "zero". Note: AN EXAMPLE ·
  $1,000 × 12 × 2% = $240 · NO CARD OR BANK IS RECOMMENDED.
- E (102-103) THE SAME EXAMPLE CARD · A $5,000 BALANCE KEPT 12 MONTHS: left, 4D's look (the $5,000 bar slides in on "five", the
  22.36 % blue piece on "rate", = $1,118 on "interest", A YEAR IN INTEREST / AT THE Q3 2026 RATE); right, one scale: the INTEREST
  $1,118 bar grows on "interest", the REWARDS +$240 bar sits under it; on "four" four copies of the $240 bar tick in under the
  interest bar and still fall short (4 ×); +$240 − $1,118 = −$878 lands on "eight" (A YEAR). The G.19 source and SIMPLE
  ARITHMETIC, NO COMPOUNDING as notes.
- F (104-107) FOUR HABITS · GENERAL, NOT ADVICE / WHAT EACH ONE SAVES: four LED rows laid out dark, each lit on its line with what
  it saves on the right (a trace between them lights, a bead runs it): PAY IN FULL -> $0 INTEREST (ON PURCHASES · MOST CARDS);
  AUTOPAY -> NO LATE FEES ($17.0B OF THEM IN 2024); ANNUAL FEE < PERKS YOU USE -> PERKS > FEE ($8.7B IN ANNUAL FEES IN 2024); PAY
  DOWN A BALANCE FIRST -> 22.36% > 2% (THE RATE OUTRUNS CASH BACK) (`F.HABITS`); the arrow out UP on "rewards". Last key
  `E(107) − 0.15`. Note: THE OLD RULES OF THUMB, NOTHING MORE · NO CARD OR BANK IS RECOMMENDED · the CFPB source.

### The finale (`chapters/finale.py`, from E(107) = 402.88 to the last frame at 421.68)
- The turn onto U6 as in every turn: `finale.py` moves U6's etch (and its shakes) from `ctx.t_final` to E(107) + 0.30; the camera
  holds the chip 403.43-403.73 (zoom 0.62-0.63): VI · THE BOTTOM LINE / PAY IN FULL / BE THE CHEAPEST CUSTOMER.
- The lift-off 403.73 -> 405.63 (= L(108) − 0.45): ONE zoom about a fixed point (16 keys, smoothstep in log zoom) to the whole
  board at `ctx.Z_END` 0.0535, its centre at 30.5 % / 39 % (6-55 % across, 7-71 % down): the whole meander lit blue.
- Line 108: a train of 14 gold pads runs the whole bus J1 -> U6 from "business" (2.6 s, `items.BusRun`); on "late" chapter IV's
  fee stations (4E fees, 4F late fees by score) are outlined in signal blue (`items.ZoneGlow`), on "carry" its interest stations
  (4C the rate and balances, 4D the interest) too: where the business makes the most.
- Line 109: on "least" chapter IV's glow goes out and 6F (the four habits) and U6 (PAY IN FULL) light instead. After the last word
  (E(109) + 0.25) U6's payoff is re-set under the board, readable on a phone (about 28 px caps at 1080p, 6-38 % across, 73-76 %
  down, above the captions' band at 84-92 %): PAY IN FULL · BE THE CHEAPEST CUSTOMER.
- The hold: a 1.2 % push-in about the board's centre to the end; `film.fade_out` 0.6. Asserted: the board's right edge and every
  glow stay left of 57-58 %, the payoff line ends left of 57 %.

### Continuity pass
- Frame 0 / the thumbnail: chapter 1 A's camera now holds the hook tight (zoom 0.975 -> 0.968, nearly still, the light walking from
  the question to $160B to the fee pads) until the fees have landed (+$31.3B on "thirty-one" at 5.58 s, the pad sweep done by
  6.0 s), then pulls back to 0.935 over the end of line 2 into the glide to B (was: a slow pull-back from 0.6 s). `meta.json`
  `thumb_t` = 6.4: WHO REALLY / PAYS?, ONE PAD = $1 BILLION, $160B INTEREST CHARGED · 2024 over 160 gold pads, the 31.3 fee pads
  gold and +$31.3B FEES · 2024 landed, the CFPB source; the camera at rest (no blur).
- The turns 5 -> 6 (U5, J6, 6A) and 6 -> the finale (6F, U6) probed: 6A (laid out at L(91) − 0.6) is not in the J6 hold.
- Checks on the final code (scratch `scratchpad/L025/tools/checks.py`, written again here: every Txt / Num at the camera's holds):
  0-402.9 s: nothing within 5 % of the sides or 5 % of the top, nothing readable under the 74 % line in a hold except stations
  peeking in under the caption mask during the turns' holds (hidden by it: 122.9, 257.3, 403.7 s); no two texts overlap; the
  smallest cap height in a hold 21.4 px (a 3D note), chapter 6's 25.7 px. Rule 5 (no 3+ spoken words typed while they are
  said): nothing in chapter 6; the matches it lists are earlier chapters' labels seen from far away in the finale, PAY IN FULL
  (6F / U6, not shown while line 100 says "pay in full") and CAPITAL ONE · CARD LOANS (6C) vs line 91. The end line under the
  board sits at 73-76 % (after the last caption; the captions' box is at 84-92 %).

### Sound pass
- Effects: `sfx_cues.json` 240 cues (blip 14, boom 1, chirp 6, clink 15, clinks 29, marker 3, pencil 7, pop 89, relay 11, riser 1,
  shimmer 1, slide 8, snip 2, stamp 7, whoosh 46): 0.57 cues/s (chapters 0.40-0.81/s, the finale 0.32/s). `finale._sound` builds
  the final cue list itself (`film.sfx`, automatic cues off) from the items' own cues, re-voiced for this board with this film's
  own synthesised sounds (`make_sfx.py`): **gold pads clink** ('clinks', a settling run of small metal clinks at 4.2-10 kHz, for a
  grid filling gold; 'clink' for one; fills that only lay out dashed slots or dim pads are silent); **message beads blip** (a soft
  electronic tick at 3.6-4.2 kHz, one per wire on its first pulse, never within 0.45 s of another or 0.3 s of a hit; gold beads
  clink instead); **card taps chirp** (two quick rising tones, 2.6-3.9 kHz: where a card's chip pings, and the taps of lines 6 and
  17; each moved into the first gap after its word); **relay clicks in the turns** (as the signal leaves each U chip along the turn
  row, and as the next J header's LED lights, replacing its pop). The U chips' etch keeps its stamp (0.55). The finale: **the film's
  ONE boom** (0.4) on U6's payoff in the pause after line 107, a relay as the camera lifts off, a riser (0.2) peaking as the whole
  board is reached, a soft shimmer as the gold runs the bus, blips as the zones light, a soft chirp as the payoff line appears.
  Restrained: camera whooshes <= 0.22 if any word falls in their 0.55 s, else <= 0.45; texture sounds (pencil, slide, clinks,
  whoosh, marker) halved while the narrator speaks.
- **The voice always wins (a guard in `make_sfx.py`)**: before it writes `audio/sfx.wav` it renders the effects as the mix hears
  them (peak normalisation, the -8 dB bus) plus the ducked score of the last mix, compares every spoken word (`audio/words.json`)
  with them in the voice's 1-4 kHz band and turns down the cues under any word with less than 8 dB of margin, until none is left
  (4 passes; 22 cues turned down, e.g. 1B's PAID IN FULL stamp 0.55 -> 0.29; `sfx_cues_final.json` keeps the gains used).
- Score (`make_score.py`, L023 / L024's method re-voiced: pure sine voices, just intonation in E minor, deterministic): one held
  chord per chapter (I Em, II C, III Am, IV B (the dominant: the interest engine), V G, VI C) with a few slow held notes on top,
  swelling in after each chapter's first line and dying away inside the turn; the finale swells in under the lift-off and settles
  on E minor through the end screen, 5 dB lower once the voice has ended.
- Mix: `mix_soundtrack.py --project films/L025_credit_cards_business --music audio/score.wav --music-db -5 --sfx-db -8
  --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4` -> **-15.0 LUFS integrated, true peak -2.1 dBTP, LRA
  2.6**, sample peak 0.79 (no clipping); the ducked score stem -33.0 LUFS (felt, not followed). Per word (scratch
  `tools/word_mask.py`: each word's span, voice vs effects + score in 1-4 kHz, a conservative downmix): 1,277 of 1,279 words keep
  6 dB or more, 1,259 keep 10 dB; the two under 6 dB are line 88's silent first cut "A" and line 105's soft first word "Set"
  (4.1 dB: the score just before the ducker closes, no effect there). The 100 ms window measure of L023 / L024: 120 of 3,358
  voiced windows (3.6 %; L024 6.8 %, L023 7.3 %). Whisper base.en on the whole mix vs the bare narration: 89.1 % vs 89.5 % match;
  the spans heard differently were re-heard with small.en beam 5 on both files (390.4-399.0, 165.7-169.6, 8.0-12.0, 209.5-212.5 s):
  identical transcripts ("Set up auto pay, so you're never late." in both). The ending: the voice ends at 411.82 s, the score holds
  the end screen at about -27 dBFS and fades with the picture (-121 dBFS in the last 80 ms).
- **A plain `tools/film_build.sh ... final` would break here** (build_sfx.py refuses this film's sounds and the plain mix has no
  score). Rebuild the sound with: `render.py --project films/L025_credit_cards_business --cues`, `python3
  films/L025_credit_cards_business/make_sfx.py`, `python3 films/L025_credit_cards_business/make_score.py`, then the mix command above
  (run the mix once more after a changed score: the guard reads the ducked score stem of the last mix).

### Render and review
- Render: `render.py --size 1920x1080 --workers 3` in two sequential halves (0-211 s, 211-421.678 s; video only; scratch
  `scratchpad/L025/render_part.sh`), 1,602 s + 1,627 s (1.3-1.6 frames/s a worker; a hold costs about 0.4-0.7 s a frame, a glide
  with motion blur about 2.7 s, the lift-off about 3.5 s, the end screen about 0.6 s), joined losslessly (concat), then
  `audio/mix.m4a` muxed in (stream copy) -> **`out/final.mp4`: 12,650 frames, 421.7 s (7:01.7), 1920x1080, 30 fps, 1.37 GB,
  -15.0 LUFS, true peak -2.1 dBTP**. Captions: the kit's highlighter style, burned by **`burn_captions_end.py`** (new, in this
  folder: the skill's burn_captions.py imported unchanged, plus one patch: the caption chunks that start inside the end screen,
  lines 108-109, are centred under the board at 30.5 % across instead of the frame's middle; asserted inside 4-58 % across, so
  they stay out of the right 40 %; measured on the layer: 6.8-54.2 % across, 84-92 % down; every earlier caption is exactly the
  skill's) -> `out/final_captions.mp4` (`--workers 3`, about 14 min); `burn_captions.py --srt-only` -> `out/captions.srt` (189
  cues). The first burn with the plain script centred lines 108-109 at 26-74 % across, into the end-screen area: re-burned.
- Reviewed on the render (sheets kept in `out/`): `review_sheet24.jpg` (24 evenly spaced frames), `review_ch06_render.jpg` (32 frames
  at chapter 6's hit words and the turn onto U6: every figure lands on its word: $28.2B "twenty-eight", 78% "five", −$10.3B
  "ten", −$13.6B "thirteen", −$1.0B "taxes", $3.3B "three", 12¢ "twelve", 51¢ "fifty-one", RISK "risk", 5.88% "six", YOU "you",
  $1,000 "thousand", 2% "two", PAID IN FULL "full", +$240 "two hundred", $0 "zero", the $5,000 bar "five", 22.36 % "rate", $1,118
  and the four $240 bars "interest" / "four", −$878 "eight", the four LEDs on "full", "autopay", "annual", "pay", the arrow on
  "rewards"), `review_finale_render.jpg` (the lift-off, the gold train, the lit zones, the end line), `review_turns.jpg` (frame 0,
  the thumbnail frame, the turns I -> II -> III -> IV at the etch, the U hold, the run, the J hold and the arrival),
  `review_captions.jpg` (the captioned film). `out/contact_ch01.jpg` ... `contact_ch07.jpg` are the probes on the final code.
- **End screen, measured** (scratch `tools/endcheck.py` on `out/final.mp4`: the right 40 % above the 80 % line, every 0.5 s from
  405.678 s to the end, 33 frames): plain bench mat only: max luminance 34 (the mat's grain), max channel spread 12 (no blue, no
  gold, no green), no pixel brighter than luma 60. The board spans 6-55 % across, 7-71 % down; the payoff line 6-38 % across.
- Captions (`out/review_captions.jpg`): in their band at the bottom, never on a figure; lines 108-109 under the board, left of
  55 %. The captioned film's right 40 % (full height) from 405.7 s to the end: max luminance 32 (plain mat, no caption).
- Audio of the render: the muxed `audio/mix.m4a` (stream copy): no clipping, the voice clear (the guard and the transcripts
  above), a clean ending.
- Found and fixed during stage 4: 6C's first $1 bar label (CAPITAL ONE · CARD BUSINESS) was too wide for its bar (now CAPITAL
  ONE · CARDS); 6B's waterfall pads were small with empty space around them (pad 100 -> 108, the gutters computed from the width);
  the finale's gold train was invisible from far away (pads 330 -> 640 world px, 2.6 s); the end hold had nothing to read
  (the payoff line under the board, after the last word); the thumbnail frame had +$??.?B (the tight frame-0 hold now lasts until
  the fees land; `thumb_t` 6.4); effects moved out of the voice's band (blip 3.6-4.2 kHz, clink 4.2+ kHz, chirp 2.6-3.9 kHz),
  chirps moved into the gap after their word (the line-6 chirp sat on "your"), whooshes softened where a word falls inside them,
  and the word guard added (before it, 20 words had effects within 6 dB; after it none but the two above); the first caption burn
  put lines 108-109 into the end-screen area (re-burned with `burn_captions_end.py`).

### Thumbnail and pipeline
- `meta.json` `thumb_t` = **6.4** (frame 0's composition, tight, with +$31.3B landed and the camera at rest; long films use no
  `thumb_cut`). `output/L025_credit_cards_business_thumb.png`: 1440 x 810, 1.70 MB (< 2 MB). Looked at full size and at phone
  sizes (400 / 246 px wide): WHO REALLY / PAYS? about 10.5 % of the height a line, $160B about 10 %, +$31.3B about 6 %; all read at
  246 px. A tighter frame would cut the pad grid (the width binds: the question and the grid span 6-95 % across).
- `meta.json`: the description shortened (the dates paragraph without the release dates the sources list repeats, the swipe-fee
  sentence, "not products"), the FEDS paper's date (Jan 2023) added to its source (description and `sources`), `end_screen.note`
  and `thumbnail.note` updated. Kept: every source with its date and URL, the dates paragraph, the assumptions, "drawings made for
  this video (no real logos or card designs)", the typeset-recreations line, "Not affiliated with Visa, Mastercard, Capital One,
  Costco or any bank; nothing here recommends a card or a bank", "For education only. Not financial advice." As
  `pipeline/upload.py` `build_body(spec, chapters=<chapters.txt>, privacy="private", publish_at=...)` builds it (chapters + all 8
  photo credits at the fullest level with the license links, AI line, subscribe line, 4 hashtags): **4,656 bytes** (target 4,700,
  limit 5,000). The localized descriptions fall back to summary + subscribe line (the uploader's rule).
- `photos.json`: recreation R5 (stage 4's drawings) added, R0b / R0c "where" extended. `credits.md` written (8 photos: 2 CC0, 6 CC
  BY 2.0; R0-R5; the synthesised sound and voice; the fonts).
- `python3 tools/film_spec.py films/L025_credit_cards_business` -> `pipeline/specs/L025_credit_cards_business.json` (title 43
  characters, 117 scenes = 109 lines + 8 photos), `output/L025_credit_cards_business.mp4` (re-encoded crf 21 from the captioned
  master: 617 MB, 421.7 s, 1920x1080, 11.7 Mb/s, 12,650 frames), `output/L025_credit_cards_business_thumb.png`, `output/L025_credit_cards_business_chapters.txt`: 10 chapters, first at
  0:00, the shortest 14 s: 0:00 Who really pays? · 0:18 Five parties on every tap · 0:32 Network vs your bank · 1:03 The swipe fee
  (interchange) · 2:04 How Visa makes money · 2:51 The interest engine · 3:47 Late fees: who pays them · 4:19 Who pays for your
  rewards · 5:40 What a card bank keeps · 6:12 How to come out ahead.
- Disk: the render halves, chunks, caption chunks and the score stem (`audio/mix_music.wav`) deleted; kept `out/final.mp4` (clean
  master, the thumbnail's source), `out/final_captions.mp4`, `out/captions.srt`, the contact sheets and `out/review_*.jpg`.

### Unsure (stage 4)
- Judged without playback (none possible here): the score and the effects by measurement only (levels, the voice band per word,
  transcripts of the mix); this board's sounds (blip, clink, chirp, relay) are new syntheses, felt at 0.1-0.4 gain.
- 6A shows Capital One's card business as a YOUR BANK chip (the film's name for the issuer since 1C), with CAPITAL ONE and the
  Table 8 source beside it; 78% is the voice's "almost four of every five" ($22.1B ÷ $28.2B = 78.4 %, asserted).
- 6B's waterfall slices are drawn at the filed values (28.164 / 10.272 / 13.576 / 1.024 / 3.292 pads) under one-decimal labels.
- 6F's right column ("what each one saves") pairs each habit with figures shown earlier ($0 interest on purchases, the CFPB's
  $17.0B of late fees and $8.7B of annual fees in 2024, 22.36% > 2%); the habits are the old spec's four rules, general, with
  NO CARD OR BANK IS RECOMMENDED on screen. "Know who pays for rewards" is chapter V and the finale's line 108, not a fifth LED.
- The finale's end line PAY IN FULL · BE THE CHEAPEST CUSTOMER sits at 73-76 % of the height, below the usual 74 % line, after the
  last caption (the captions' box is at 84-92 %): nothing overlaps it.
- The end-screen captions (lines 108-109) are centred under the board instead of the frame's middle (only those two lines).
- The thumbnail is the film's own frame (6.4 s): readable at phone size, but its lower fifth is plain board.

### Added in stage 4
- `chapters/ch06.py`, `chapters/finale.py` (with `_sound`, the film's final cue list), `make_sfx.py` (this board's sounds and the
  word guard), `make_score.py`, `burn_captions_end.py`, `credits.md`, `sfx_cues.json` / `sfx_cues_final.json`.
- `items.py` (docstring): `DecapChip`, `ZoneGlow`, `BusRun`.
- `facts.py` stage-4 block (all asserted; `python3 facts.py` passes): `D_COF_T8`, `SRC_COF_T8`, `C_REV_PADS` / `C_NII_PADS` /
  `C_NONII_PADS`, `C_INT_SHARE_S` 78%, `C_PROV_PADS` / `C_EXP_PADS` / `C_TAX_PADS` / `C_NI_PADS`, `WATERFALL`, `C_MARGIN_FRAC`,
  `NCO_FRAC`, `SPEND_MO_S`, `CASHBACK_S`, `MONTHS`, `EX_YEAR_S`, `INT_VS_REWARDS` (4 × $240 < $1,118 < 5 × $240), `NET_CARRY_MATH`,
  `HABITS`.
- `chapters/ch01.py`: frame 0's tight hold until the fees land, then the pull-back (see "Continuity pass").
- `script.json`: `hero` / `typed` of lines 91-109 rewritten to what is built (text / spoken / gap_after / takes / fact_notes
  asserted unchanged); `make_beats.py` re-run: 0 warnings. `LAYOUT.md`: ch6 and the finale marked built, R5. `photos.json`: R5.

### Rebuild (stage 4's commands)
```bash
cd /home/user/money-channel
P=films/L025_credit_cards_business; S=.claude/skills/cinematic-film/scripts
python3 $S/render.py --project $P --cues                       # sfx_cues.json (finale._sound builds the list)
python3 $P/make_score.py                                       # audio/score.wav
python3 $S/mix_soundtrack.py --project $P --music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 \
    --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4 --stems    # once first: the guard reads the ducked score stem
python3 $P/make_sfx.py                                         # audio/sfx.wav (+ the word guard -> sfx_cues_final.json)
python3 $S/mix_soundtrack.py --project $P --music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 \
    --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4             # audio/mix.m4a
python3 $S/render.py --project $P --size 1920x1080 --t0 0 --t1 211 --workers 3 --out out/part_A.mp4        # ~27 min
python3 $S/render.py --project $P --size 1920x1080 --t0 211 --t1 421.678 --workers 3 --out out/part_B.mp4  # ~27 min
# join part_A + part_B (ffmpeg concat, -c:v copy) and mux audio/mix.m4a (-c:a copy) -> out/final.mp4
python3 $P/burn_captions_end.py --project $P --video out/final.mp4 --audio audio/mix.m4a --style highlighter \
    --out out/final_captions.mp4 --workers 3
python3 $S/burn_captions.py --project $P --srt-only --out out/captions.srt
python3 tools/film_spec.py $P
```
(`tools/film_build.sh ... final` would drop this film's sounds, the score and the end-screen caption placement.)

## Done (stage 1)

- `facts.py`: a DATING header, the old spec's docstring (every source comment [NYF] ... [L001]) and all its constants,
  derived numbers, asserts and its summary print, copied VERBATIM between the two `====` markers (the scene list and spec
  dict are not copied); below the markers the film-only block (all asserted): `B()` / `T()` / `USD()` formatters, the unit
  (`PAD`, `UNIT`, `pads()`, `INT24_PADS` 160, `FEES24_PADS` 31.3, `PAID24` $191.3B), the dated source labels (`SRC_*`,
  `D_*`), every on-screen string per chapter (ch1: `INT24_S` $160B, `FEES24_S` $31.3B, `HOOK_Q`, `TAP_S` $100, `EXAMPLE`,
  `PARTIES`, `Q_VISA` / `Q_VISA_MARK` (the 10-K's words), `Q_IRF`; ch2: `FEE_S` $1.61 / $1.75 / $2.20 / $2.40, `RATE_S`,
  `TIER_NAMES`, `STORE_FEE_S` $1.70 / $2.20 / $2.50 / $2.60, `KEEPS_S` $97.80, `PREMIUM_PCT`, `PURCH_S` $3.6T, `CUT2_V` /
  `CUT2_S` TENS OF BILLIONS; ch3: `V_VOL_S` $15.3T, `V_REV_S` $45.9B, `V_NI_S` $23.5B, `V_INC_S` $18.3B, `V_PER100_S` 30¢,
  `V_MARGIN_S` 51¢, `COSTCO_S` 3¢; ch4: `GRACE_S` 21+ DAYS, `BAL_S` $1.29T, `QOQ_S` +$22B, `APR_S` 22.36%, `APR_HIST_S`,
  `INT5K_S` $1,118, `PER_DAY_S` ≈ $3, `INT22_S` $105B, `GROWTH_S` +52%, `HOLDERS_S` +9.5%, `REVOLVE_S` ≈ 50%, `MIN_ONLY_S`
  ≈ 15%, `LATE_S` / `ANNUAL_S` / `OTHER_S`, `LOW_*` 14% / 40%, `TOP_*` 59% / 7.8%; ch5: `REWARDS_S` $47.5B, `PAID24_S`,
  `QUARTER_S` ≈ 25%, `C_IX_GROSS_S` $13.9B, `C_REWARDS_S` $9.0B, `C_IX_NET_S` $4.9B, `TWO_OF_3_S` 65%, `REDEEMED_S`,
  `TOP2_S` 82%, `REDISTRIB_S`, `CASH_PAYS_S` −$149, `CARD_GETS_S` +$1,133; ch6: `C_REV_S` $28.2B, `C_NII_S` $22.1B,
  `C_PROV_S` / `C_EXP_S` / `C_TAX_S` / `C_NI_S` / `C_PRETAX_S`, `C_MARGIN_S` 12¢, `NCO_S` 5.88%, `SPEND_MO`, `CASHBACK`,
  `REWARDS_2_S` +$240, `NET_CARRY_S` −$878, `EXAMPLE_CARD`), the J titles `CHAPTERS`, the U payoffs `PAYOFF`, `DISCLAIMER`,
  and the spans the voice says instead of years (nine years, five years earlier, two years). `python3
  films/L025_credit_cards_business/facts.py` re-runs every assert (all pass; it prints the old spec's one summary line).
- `script.json`: 109 lines in 6 takes (= the 6 chapters; lines 108-109 are the finale, inside take 6), `text` / `spoken` /
  `hero` / `typed` / `gap_after`, and 27 `fact_notes` (the remake statement, the old spec's 10 source comments, its
  assumptions and source URLs verbatim, the DATING rule, the arithmetic of every figure per chapter, the rounding in the
  voice, what was cut, the story order, the pronunciation tests, the world). Lint: 0 warnings; `beats.md` is timed.
  Generated by `scratchpad/L025/make_script.py` + `notes.py` (scratch; do not regenerate: the voice is frozen);
  `scratchpad/L025/heroes.py` then rewrote `hero` / `typed` of lines 21-109 to LAYOUT's station plan (text, spoken and
  gap_after asserted unchanged). Lines 1-20 `hero` / `typed` describe what chapter 1 shows.
  Story (one $100 tap, followed): the hook (2024: $160B interest + $31B fees; pay in full and most cards charge no interest
  on purchases, many pay rewards: so who really pays?); I the five parties, network vs bank (Visa's 10-K), the tap in
  order, "the biggest cut is one you never see"; II the swipe fee (Visa's rates effective Oct 24, 2026: $2.20 on a $100
  premium purchase, by card and by store, the store keeps $97.80, $3.6T of purchases, built into prices, even cash payers);
  III the network's slice (Visa FY2026: $15T paid on its cards, $45.9B revenue = 30¢ per $100, $23.5B profit = 51¢ per $1
  vs Costco's 3¢, no lending, $18.3B incentives); IV interest and fees (the 21-day rule, half carry a balance, 15% pay the
  minimum, $1.29T Q3 2026, 22.36% APR Q3 2026 vs about 16.5% five years earlier, the $5,000 example = $1,118 / ≈ $3 a day,
  the $160B, +52% vs +9.5%; fees $31.3B, late fees by credit score: 14% -> 40%, 59% -> under 8%); V who pays for rewards
  ($47.5B ≈ a quarter of interest + fees, Capital One's $9B of rewards out of its swipe fees: two of three, the loop, the
  best credit takes four of five reward dollars, cash households −$149 / card households +$1,133 (2010), $15B a year from
  poorer to richer areas, "reverse Robin Hood"); VI the bottom line (Capital One's card business 2024: $28.2B, four of five
  from interest, −$10.3B, −$13.6B, taxes, $3.3B = 12¢ vs Visa's 51¢: the difference is risk, 5.88% written off; the 2%
  card example +$240 vs −$878 when carrying $5,000; four habits); finale: "This business makes the most from people who pay
  late and carry balances. Be the customer it makes the least from." Cut from the old video: the "Chapter n." lines, "a
  record" (no source comment says it), annual fees "most likely paid by excellent credit" (no source comment), the 16%
  fee share (kept in facts.py), the subscribe line (no "we", no spoken subscribe). The lint forbids a year that steps back
  after chapter I: the voice says spans ("in at least nine years", "five years earlier", "an older Boston Fed study",
  "one year of Capital One's card business", "that year") and the screen carries every year.
- Voice: **Chatterbox** (`films/_kit/voice.json`), lead 0.4 s, tail 9.857 s (`meta.json`; it makes the end screen exactly
  the last 16.0 s from `L(108) − 0.4`), one take per chapter, chapter pauses **2.4 s** (`gap_after` of lines 20, 37, 50, 72,
  90: the turn has 1.1 s to run along the turn row), line 107's `gap_after` **3.2 s** (the finale's lift-off), a few beats
  breathe (line 2 0.7, line 5 0.9, line 16 0.75, line 42 0.8). `audio/takes/*.wav` (commit them: Chatterbox is not
  deterministic across machines; a line's seed is 1000 x id), `audio/narration.m4a`, `audio/timing.json`,
  `audio/words.json` (measured word times, newer than timing.json), `audio/voice_check.json` (all 109 lines: lines 1-20 and
  91-109 from the first full build, 21-90 from the re-voice of takes 2-5, merged). Speech 347.0 s + pauses, lead and
  tail; total **421.68 s (7:01.7)**. Pronunciation test before the build (Chatterbox + Whisper small.en and medium.en,
  `scratchpad/L025/tools/name_test.py`): "CFPB" / "C-F-P-B" and "APR" / "A-P-R" are all heard as CFPB / APR (the plain
  spellings are used), "Fed", "Boston Fed", "Federal Reserve", "Capital One", "interchange", "Costco", "Mastercard" read
  right, "Superprime" is heard "Super Prime" (the same sound). First build: Whisper small.en found 4 lines really misheard
  when re-heard with **medium.en, beam 5** (`scratchpad/L025/tools/beam5.py`): 21 "It's called the interchange fee" (heard
  "interchange B" / "if called"), 44 "cents of profit" (heard "cents a profit"), 58 "cards that charged interest" (heard
  "cards, the charged interest"), 78 "swipe fee dollars" (heard "swipe V dollars"). Re-worded (21 "That's the interchange
  fee, also called the swipe fee."; 44 "cents in profit"; 58 "cards charging interest"; 78 "two of every three dollars of
  swipe fees") and takes 2-5 re-voiced (`--only`), then re-split (`KEEP_TAKES=1`). Final check: 103 of 109 lines ≥ 0.97 in
  small.en; the rest re-heard with medium.en beam 5 and all right: 1 ("U.S.", spelling), 59 / 74 / 83 (number formatting,
  "Cashback", "Super Prime"), 98 (small.en "rode off"; medium.en "wrote off"), 105 ("auto pay"); 21, 44, 58, 78 now heard
  word for word. `split_takes` flags one line, 103 "You'd be about $878 a year behind." (a fast read; its cut is right:
  medium.en hears the whole line). Nothing is really misheard.
  **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice`
  (except with `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move. (`hero` /
  `typed` may be edited; then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project
  films/L025_credit_cards_business`.)
- `meta.json`: title (43 chars, the old spec's: no clearly better one), description **2,787 bytes before credits and
  chapters** (summary, the dates of every figure, the assumptions, "drawings ... (no real logos or card designs)", "the Visa
  10-K excerpt is a typeset recreation", "Not affiliated with Visa, Mastercard, Capital One, Costco or any bank; nothing
  here recommends a card or a bank", 10 sources with URLs, disclaimer, 5 hashtags). As `pipeline/upload.py` `build_body` builds it with ALL 8 photos credited at the fullest level and the 10 chapters: **4,792 bytes** (limit 5,000). Tags and localizations (es, pt,
  hi, id, de, fr) = the old spec's; sources, disclaimer, the old thumbnail block (its photo dropped: it showed real card
  logos; the real thumbnail is the hook frame, `thumb_t` 0.25 for now, stage 4 decides), `pillar` **financing_traps** (the
  old spec's pillar in `pipeline/remake_queue.json`; the brief to this stage called it a business breakdown, the old spec's
  badge), `remake_of`, YouTube chapters as `{"title", "line"}`: Who really pays? (line 1) · Five parties on every tap (line 6) · Network vs your bank (line 11) · The swipe fee (interchange) (line 21) · How Visa makes money (line 38) · The interest engine (line 51) · Late fees: who pays them (line 65) · Who pays for your rewards (line 73) · What a card bank keeps (line 91) · How to come out ahead (line 99); `end_screen` {start 405.678, end 421.678, after line
  107} (16.0 s; lines 108-109 are spoken under it).
- `photos.json` + `assets/`: 8 credited photos from `assets/photos/` (none fetched: they were the old card videos'
  photos and earlier films'), graded `natural`: P01 a card tap (rawpixel, CC0), P02 a terminal (JeepersMedia, CC BY 2.0),
  P03 Visa HQ (sarahstierch, CC0), P04 the Fed's Eccles Building (Ken_Mayer, CC BY 2.0), P05 the NY Fed cornerstone
  (epicharmus, CC BY 2.0), P06 a Costco sign (ccPixs.com, CC BY 2.0), P07 a grocery aisle (rutlo, CC BY 2.0), P08 a
  planner with bill due dates (trenttsd, CC BY 2.0). Only P01 and P03 are used so far (unused photos drop out of the
  credits). Recreations R0 (the board), R0b (the pads), R0c (generic cards, party chips, statement slips), R1 (the Visa
  10-K excerpt). Table in LAYOUT.md.
- `LAYOUT.md`: look, world, metaphor, accent, the pad unit, geometry (columns, rows, turn rows, U chips, J headers, the
  bus), the chapter table, the camera path and the turn, a station plan for chapters 2-6, the finale and end screen, the
  photo table.
- `scene.py` (scaffold: the look, the board, the caption mask, the U chip payoffs (`ChipMark` + `Etch`) and J header lights
  (`SectionLit`), the turns, placeholders, the placeholder finale with the end-screen composition), `items.py` (this film's
  items; docstring lists them), `probe_ch.py` (contact sheet per chapter; `L025_PROJECT=<dir>` probes a scratch copy),
  `fonts/` (Bebas Neue cond, Liberation Serif, Homemade Apple; LICENSES.txt; copied from L024).
- **Chapter 1 complete**: `chapters/ch01.py`, lines 1-20. See below.

### What chapter 1 contains (`chapters/ch01.py`, column 1, travelled DOWN, stations 1A..1F at y = 0 ... 13,500; read its docstring)

- A (lines 1-2), **frame 0**: WHO REALLY / PAYS? (330; PAYS? signal blue), one gold pad + ONE PAD = $1 BILLION, the source
  CFPB, THE CONSUMER CREDIT CARD MARKET / DEC 30, 2025 · 2024 DATA (left); $160B (290, blue) INTEREST / CHARGED · 2024
  over 160 gold pads (20 x 8, pad 66); under them 31.3 dashed pad slots and +$??.?B FEES · 2024 (right). All on screen
  at t = 0 (`fade_in` 0), the camera nearly still at zoom 0.975 (the thumbnail frame, `thumb_t` 0.25), pulling back to
  0.935 over the two lines; on "thirty-one" the 31.3 slots fill gold in a 0.45 s sweep and +$31.3B lands.
- B (3-5): a generic card (blue, no brand, no number) and its statement slip (an illustration; both laid out on
  arrival): PAID IN FULL stamped on "full", DUE DATE · PAID ON TIME on "on time", PURCHASE INTEREST $0.00 (blue) on "no
  interest"; on "back" two runs of gold pads go from the slip into the card, + REWARDS (blue) on "rewards"; a blue ? on
  "who"; on "tap" the card's chip pings (the signal leaves: the bus carries it down to C). Notes: A GENERIC CARD AND
  STATEMENT · AN ILLUSTRATION; MOST CARDS · PURCHASES ONLY · BY THE DUE DATE.
- C (6-10): P01 (PHOTO: A CARD TAP AT A TERMINAL); $100 lands on "hundred" with AN EXAMPLE PURCHASE; WHO TOUCHES IT and
  5 (blue) on "five"; the five parties as five dark chips in the four-party loop from the arrival (YOU / STORE on top,
  YOUR BANK / NETWORK / STORE'S BANK below), each lit on its word with its trade name (CARDHOLDER, THE ISSUER, E.G. VISA,
  MASTERCARD, THE MERCHANT, THE ACQUIRER); the loop's traces draw on as both ends light.
- D (11-13): NETWORK ≠ YOUR BANK as two big chips (≠ blue on "mix"); the lower half laid out dark from the arrival: THE
  RAILS / BETWEEN THE BANKS (five traces under the network chip, lit blue on "rails", pulses on "move"); THE LOAN (gold
  pads run from the bank to a card on "lends"); THE BILL (a statement slip, pings on "bill").
- E (14-16): P03 (PHOTO: VISA HEADQUARTERS, / SAN FRANCISCO) and the typeset excerpt of the 10-K (R1, kicker VISA FORM
  10-K · FISCAL 2026 · FILED NOV 5, 2026 / TYPESET EXCERPT OF ITS OWN WORDS): "We do not issue cards, extend credit or set
  rates and fees" marked blue from "issue"; the bottom row (laid out dark from the arrival): a YOUR BANK chip lit on
  "bank's" and CARDS · CREDIT · RATES · FEES ticked one by one (line 16 lasts 1.1 s).
- F (17-20): the loop filling the zone (chips 600 x 240, all lit); 1 · REQUEST on "request" while a blue bead runs YOU ->
  STORE (on "tap") -> STORE'S BANK -> NETWORK -> YOUR BANK, each trace turning blue as it passes; an LED and 2 ·
  APPROVED (blue) on "approves" (the bank pings); 3 · THE $100 COMES BACK on "money" while gold pads run back YOUR BANK ->
  NETWORK -> STORE'S BANK -> STORE; three "− ?" cuts pop under the bottom chips on "cuts" (no sizes: chapter II gives
  them); on "biggest" the cut your bank keeps is ringed blue and the other two sink under a veil; the arrow out down the
  bus on "never". Last key `E(20) − 0.15`.
- Then scene.py's turn: U1 etched at E(20) + 0.30 (I · ONE TAP / NETWORK: THE RAILS / YOUR BANK: THE LOAN), held, the
  camera runs right along the bottom turn row to J2 (II · THE SWIPE FEE · RATES OF OCT 24, 2026), whose LED and numeral
  light at L(21) − 0.30; chapter 2 (placeholder) lands on 2A (bottom of column 2).
- Checked (final code): `out/contact_ch01.jpg` (frame 0, a still per line and 20 in-between moments at the hits, the
  pushes, the turn U1 -> J2 -> 2A), `out/strips_ch01.jpg` (A->B, B->C, C->D, D->E, E->F, F->U1, U1->J2->2A; 8 frames
  each: every glide shows the bus and its blue pulse between two zones, no empty frame), the 720p draft with voice
  `out/draft_ch01.mp4` (0-66.5 s) and 30 frames pulled from it at the hit words (`out/draft_ch01_frames.jpg`): every hit
  lands on its word. `scratchpad/L025/tools/margin.py films/L025_credit_cards_business 0 64.4` finds nothing closer than
  5 % to an edge in a hold and nothing readable under the 74 % line (sanity run at 10 %: it does see the items);
  `textsize.py ... 0 64.4 0.1 20` finds no text under 20 px caps at 1080p (66 texts); `rule4.py ... -1 64.4 1 21` finds
  only the 10-K excerpt's own words (a document: allowed). Fixed after the passes: B's PAID IN FULL stamp sat on the
  slip's rows (moved to the slip's lower third: `Slip(stamp_at=...)`); D's lower half was empty for 3 s and its rails hid
  under the chip (the rails now run under the chip, the labels / card / slip are laid out dark from the arrival); E's
  excerpt kicker was small (size 110 now; its paper margin asserted ≥ 7 %) and its bank row arrived late and its ticks
  ran into the words and past the 1.1-s line (laid out dark from the arrival, ticks start on "bank's", words measured);
  the J headers' strike flash washed the header out during its hold (`Etch(flash=0.15)`); the turn holds saw the board's
  edge, mounting holes and legend (board margins widened to 2,800 / 2,600 px, holes moved into the corners: now off
  frame in every turn hold); the frame-0 hook was looked at full size at 1080p (`scratchpad/L025/hd_0.jpg`).
- The placeholder finale was probed on the final timing (403.2, 405.7, 410.0, 420.5 s; the composition is also asserted in
  scene.py): from the end screen's start the whole board sits about 6-55 % across, 7-71 % down and the right 40 % is plain
  bench mat.

### What stages 2-4 must know
- Keys: first `L(first) + 0.45 .. 0.55`, last `E(last) − 0.15`; arrive on a station about 0.45 s after its first line
  starts, leave it about 0.1 s before its last line ends; the glide between two zones is 2,700 px vertical (0.8-1.0 s).
  Even chapters travel UP their column: station A is at the bottom (row 5), the moves run upward, the arrow out points up.
- **No station may arrive half-empty** (rule 7 below): ch1 lays every zone out on arrival (dark chips, dark `LitTxt`
  labels, 'ghost' pads, `?` figures) and lights things on their words.
- Lines are short and quick (Chatterbox reads at about 3.7 words a second): many stations have only 7-10 s; a line of
  1.1 s (line 16) cannot carry a sequence that starts on its last word: start such hits on an earlier word.
- The unit is ONE GOLD PAD = $1 BILLION in every chapter where billions appear (`PadGrid`, 20 a row, pad 66, gap 18 for
  up to ~200 pads; smaller pads for more). Ch4 E and ch5 A should call back 1A's 160 + 31.3 pads (the same grid look);
  ch5 B's Capital One rewards are 9.0 HOLLOW pads leaving 13.9 (money that went elsewhere). Trillions are type.
- Money moves as gold pads on a trace (`Wire(..., gold=3, line=False)` or with a copper line), messages as blue beads
  (`Wire(pulses=...)`), a party is a `PartChip`. Re-use ch1's four-party loop (1C small, 1F full zone) whenever the story
  asks "who pays whom" (ch2 A: the fee's path STORE -> STORE'S BANK -> NETWORK -> YOUR BANK; ch2 E: −$2.20 to YOUR BANK).
- Ch2 has to give the "− ?" cuts of 1F their sizes: the biggest, the one your bank keeps, is the swipe fee ($2.20 on a $100
  premium-card purchase). Only the swipe fee has a figure in the old research: never size the network's or the store's
  bank's cut.
- Visa and Capital One are named only as the sources of their own filed figures. No logos, no real card designs (only
  `PayCard` tiers). No card or bank is recommended: ch6's 2% card is AN EXAMPLE CARD, NOT A PRODUCT.
- Dating on screen with every figure (see rule 4). The voice never says a year after chapter I that steps back (the beats
  lint): ch4 says "five years earlier" (2021) and "in at least nine years" (since 2015); the screen shows the years.
- Ch4 has 22 lines on six zones (plan in LAYOUT.md); ch5 has 18.
- Sound (stage 4): the items cue their own sounds (`ChipMark` / `Etch` stamp on the U chips, `SectionLit` pop, `PadGrid`
  ticks when pads fill after t = 0, `PartChip` pop when lit, `Slip` pop + stamp, `PayCard` slide, `Wire` slide on pulses
  when `sfx=True`, `Ping` / `LED` pop, `Arrow` pencil, `Marker` marker). The board's lit bus and its pulse are silent:
  a soft electric hum or a filtered whoosh on the glides may suit this world (the engine adds whooshes on fast moves).
- The end screen: `meta.json` `end_screen` {start 405.678, end 421.678}; the placeholder finale already parks the whole
  board 6-55 % across, 7-71 % down (probed: the right 40 % is plain bench mat).
- `meta.json` description: 4,792 bytes as `pipeline/upload.py` `build_body` builds it with ALL 8 photos credited at the
  fullest level and the 10 chapters (limit 5,000): do not lengthen it; unused photos drop out and free room (with fewer
  photos the localized descriptions may also fit with the English text; now they fall back to their summaries).
- Render speed (stage 1, 720p draft on 3 workers): 66.5 s of film (1,995 frames) in about 3.5 min, about 3 frames/s a worker; the draft file is 56 MB. Not measured at 1080p yet (stage 4: probe one chunk first).

### Unsure (stage 1)
- The look: a green PCB is a strong, clear world, but green is the channel's own colour too; the signal blue and gold
  pads keep the frames from reading as a flat green slide. Worth a look by the owner (frame 0 / the thumbnail is
  WHO REALLY PAYS? over 160 gold pads).
- The hook's question WHO REALLY PAYS? is on screen at frame 0 and the voice asks "So who really pays for all of it?" at
  line 5, on the next zone (the frame-0 question is not on screen then). Kept on purpose (the hook and its callback);
  `rule4.py` does not flag it.
- 1F's three "− ?" cuts have no sizes on purpose (no source gives the network's or acquirer's cut). The voice's "minus a
  few small cuts" and "the biggest cut is one you never see" come from the old spec.
- The pillar is `financing_traps` (the remake queue's value for the old video); the brief called the old video a
  business breakdown (its badge). The upload pipeline reads `pillar` only for variety; change it if the owner prefers.
- The film is 7:01.7: inside 7-9 minutes, at the short end (1,279 spoken words, quick lines).

## Done (stage 2, 21 Dec 2026)

- `facts.py`: a stage-2 block BELOW stage 1's (all asserted, arithmetic on the verbatim figures only): `TIERS` (IRF key, the
  old labels BASIC / REWARDS / PREMIUM / TOP TIER, the `PayCard` tier), `FEE_MAX` 2.50 (2C's meter scale), `PREM_FEE` /
  `PREM_FRAC` ($2.20 = 2.2 % of the $100 bar), `FORMULA_S` (2.10% · × $100 · + 10¢ · = $2.20), `STORES`, `RATE_STORE_S`
  (1.65% + 5¢ / 2.10% + 10¢ / 2.40% + 10¢ / 2.60%), `KEEPS_FRAC`, `CUT2_PADS` (72: ≈ 2% × $3.6T as pads), `IRF_NOTE`,
  `SRC_VIRF_2`, `NEGOTIATE`, `NOT_SHOWN` (the DATING header's "stores also pay network and processor fees"); `V_GROSS_TOT` /
  `V_GROSS_S` $64.2B, `V_LINES_S` (SERVICE $19.9B, DATA PROCESSING $23.4B, INTERNATIONAL $15.3B, OTHER $5.7B), `V_REV_PADS`
  45.9, `V_NI_PADS` 23.5, `V_INC_PADS` 18.3, `V_GROSS_PADS` 64.2 (tie out), `V_SLICE_FRAC` (0.3 %), `V_MARGIN_FRAC`,
  `COSTCO_FRAC`, `V_PER100_LBL` "≈ 30¢", `SRC_COSTCO_2`, `V_KEEP_S`.
- `items.py` (docstring updated): `FeeMeter` (an upright LED bar-graph part, gold column to value / vmax, one scale),
  `Footprint` (an IC footprint with no part fitted; a `PartChip` of the same x, y, w, h drops onto it), `Loupe` (a magnifier
  on a bar's end: the lens shows the last cents, the share lit blue; `sliver_x()`), `PriceTag` (paper tag on a string, its
  price bar's last frac = the swipe fee lights blue + ring + a label), `ShareBar` ($1 bar, blue share from the left),
  `Shine` (a light band sweeping a bar once).
- `chapters/ch02.py`, `chapters/ch03.py` (each docstring lists its stations and hits).
- `script.json` `hero` / `typed` of lines 21-50 rewritten to what is built (scratch `scratchpad/L025/heroes_s2.py`; text,
  spoken and gap_after asserted unchanged); `beats.md` re-made (`make_beats.py`, 0 warnings, 7:01.7).
- `photos.json`: R2 (the IRF excerpt, ch2 A) and R3 (drawn explainers: fee meters, the silkscreen rate table, the price
  tag, the loupe, $1 share bars, empty footprints); R0b / R0c "where" updated. Photos now used: P01, P02 (2B), P03, P06
  (3C), P07 (2D); P04, P05, P08 are for chapter 4.
- `meta.json`: "the Visa 10-K excerpts are typeset recreations" (two excerpts now; +2 bytes, still far under 5,000).

### What chapter 2 contains (`chapters/ch02.py`, column 2, travelled UP: 2A at y = 13,500 ... 2F at y = 0)
- A (21-22): INTERCHANGE FEE (250, blue, lit on "interchange"), A.K.A. SWIPE FEE (on "swipe"); a typeset excerpt of Visa's
  FY2026 10-K (R2, kicker VISA FORM 10-K · FISCAL 2026 · FILED NOV 5, 2026 / TYPESET EXCERPT OF ITS OWN WORDS): "Generally,
  IRFs are paid by acquirers to issuers." + IRF = INTERCHANGE REIMBURSEMENT FEE; the fee's path as a chain of four chips
  (1F's bottom row + the store): YOUR BANK · NETWORK · STORE'S BANK · STORE, laid out dark; STORE lights on "store", gold
  fee beads run right -> left (each trace lit as they pass, arrowheads), YOUR BANK lit + ping on "bank"; "acquirers"
  marked + THE ACQUIRER lit blue on "pays", "issuers" + THE ISSUER on "issued".
- B (23-24): THE STORE'S SIDE OF ONE $100 TAP: P02 (PHOTO: A CARD TERMINAL / ON A STORE COUNTER); the $100 `MoneyBar`
  (pings on "hundred"), a premium `PayCard` (PREMIUM CARD on "premium"); on "two dollars" the bar's 2.2 % nick drops off in
  blue and $2.20 (300, blue) lands under it with SWIPE FEE / PAID BY THE STORE; VISA'S DEFAULT RATE · PREMIUM CARD, RETAIL on
  "published"; the formula etched in silkscreen lights piece by piece: 2.10% ("two point one"), × $100 ("sale"), + 10¢
  ("ten"), = $2.20 ("cents"). Notes: Visa USA default rates · consumer credit · retail · card present · premium card =
  Signature Preferred; rates effective Oct 24, 2026 · large stores can negotiate lower rates.
- C (25-26): FEE METERS: four `FeeMeter`s (one scale to $2.50) over four generic cards (plain, rewards, premium, top), the
  fees as ? figures and each rate (1.51% + 10¢ ...) laid out; the cards' chips ping in turn on "fancier", the meters'
  frames light blue on "bigger"; the gold columns rise and the fees land: $1.61 (blue) on "sixty-one", $1.75 and $2.20 in
  the pause, $2.40 (blue) on "two"; labels BASIC / REWARDS / PREMIUM / TOP TIER light with their meters; Visa's product
  names under them.
- D (27-28): A RATE TABLE ETCHED IN SILKSCREEN beside P07 (PHOTO: A SUPERMARKET AISLE): ONE PREMIUM CARD · FOUR KINDS OF
  STORE; columns TYPE OF STORE / VISA RATE / ON $100; the store types light on "shop" (line 27 is 1.1 s), the rates on
  "premium"; SUPERMARKET banded blue on "grocery", $1.70 on "dollar seventy"; $2.20, $2.50 follow; RESTAURANT banded on
  "restaurant", $2.60 on "two sixty".
- E (29-31): WHERE THE $100 ENDS UP: the $100 bar (AN EXAMPLE PURCHASE, pings on "follow" / "hundred") splits at its end
  into a thin trace (the fee) to YOUR BANK and a thick one (the rest) to the STORE; on "swipe" the nick drops and −$2.20
  lands; gold beads run to YOUR BANK (lit on "bank"); STORES ALSO PAY NETWORK AND PROCESSOR FEES (NOT SHOWN) lights on
  "Before"; STORE lights, big beads run the thick trace on "ends up", $97.80 lands on "ninety-seven".
- F (32-37): left, EVERY SWIPE, ADDED UP: seven taps (pings) merge into one bus with beads from "multiply"; $3.6T lands on
  "three" (CREDIT CARD PURCHASES · 2024 DATA); ≈ 2% lights on "two", × $3.6T = on "that", 72 pads fill gold on "tens" (ONE
  PAD = $1 BILLION · PADS: A YEAR'S CUT AT ≈ 2%; CFPB source). Right, WHO PAYS IT?: a paper `PriceTag` $100; YOU lights on
  "you" (SEES ONLY THE PRICE); the tag's fee slice lights and is ringed on "built" (SWIPE FEE INSIDE); on "everyone" both
  payers' traces light and gold runs up into the price, CASH lights; SAME PRICE + ping on "cash"; the arrow out UP on
  "cash". Last key `E(37) − 0.15`. Then scene.py's turn: U2 ($2.20 OF EVERY $100 / PAID BY THE STORE, IN YOUR PRICES), J3.

### What chapter 3 contains (`chapters/ch03.py`, column 3, travelled DOWN: 3A at y = 0 ... 3F at y = 13,500)
- A (38-39): a NETWORK hub chip (pins on four sides) with traces fanning out to the zone's edges, laid out in copper; it
  lights on "network" and every trace turns blue; beads stream in and out from "every tap" (gold beads out to the right);
  VISA lights on the chip on "Visa" (+ ping); right: FISCAL 2026 · YEAR TO SEPT 30, 2026 (lit on "fiscal"), $15.3T (400,
  blue) on "fifteen", NOMINAL PAYMENTS VOLUME / ALL PAYMENTS MADE WITH VISA CARDS on "paid"; the 10-K source. 3A is laid
  out at `L(38) − 0.1` because the J3 hold sees the zone's top 340 px.
- B (40-42): VISA · NET REVENUE · FISCAL 2026: $45.9B on "forty-five" and 45.9 pads fill gold (the unit's grid: pad 66, gap
  18, 20 a row); right, ITS SLICE OF EACH $100 PAID: one $100 bar with a `Loupe` on its end (the lens shows the bar's last
  cents); on "thirty" the 0.3 % share lights blue in the lens and ≈ 30¢ lands (PER $100 PAID on "hundred", = $45.9B ÷
  $15.3T); the slice pings on "slice"; a light sweeps the whole bar twice on "giant flow".
- C (43-45): VISA · NET INCOME · FISCAL 2026: the same 45.9 pads (callback, gold from the arrival), 23.5 light blue and
  $23.5B lands on "twenty-three" (OF $45.9B REVENUE; BLUE = PROFIT); right, PROFIT PER $1 OF REVENUE: two $1 `ShareBar`s on
  one scale: VISA 51¢ (51 % blue) on "fifty-one" (FISCAL 2026 · $23.5B ÷ $45.9B), COSTCO 3¢ on "three" with P06 (PHOTO: A
  COSTCO SIGN, pings on "Costco"; FY2026 · $9.2B ÷ $303.2B).
- D (46-48): POPULATED VS EMPTY: NETWORK | YOUR BANK split by a silkscreen dashed divider; under each chip two
  `Footprint`s; NETWORK lights on "Visa"; its footprints stay empty: NO LOANS (blue, the frame lit) on "lend", NO CREDIT
  LOSSES on "loses" (ping on "can't"); YOUR BANK lights on "Your bank"; parts drop into its footprints: LOANS on "risk"
  (TAKES THE RISK), REWARDS on "funds" with gold beads down its trace (FUNDS THE REWARDS on "rewards"). Notes: VISA FORM
  10-K, FISCAL 2026: "VISA IS NOT A FINANCIAL INSTITUTION" · YOUR BANK: THE ISSUER, WHICH LENDS.
- E (49, one 5.5 s line): VISA · REVENUE BEFORE INCENTIVES · FISCAL 2026: $64.2B as 64.2 gold pads (20 a row); on "eighteen"
  the last 18.3 go HOLLOW and $18.3B lands; CLIENT INCENTIVES on "incentives"; gold beads run from the hollow pads to a
  CLIENTS chip (BANKS, PARTNERS) lit on "banks"; $45.9B KEPT · NET REVENUE on "win" (callback). Notes: the four revenue
  lines, the 10-K, HOLLOW PADS = MONEY PAID OUT.
- F (50, 3.5 s): NETWORK with ≈ 30¢ PER $100 (lit on "cents"; the small $100 bar's end ringed); a blue signal runs to a big
  YOUR BANK chip (THE ISSUER; lit + ping on "bank"); a big blue ? on "real"; the arrow out DOWN on "money". Last key
  `E(50) − 0.15`. Then U3 (≈ 30¢ PER $100 / 51¢ PROFIT PER $1), J4.

### Checked (stage 2, final code)
- `out/contact_ch02.jpg` (34 stills: a still per line + the turn U1 -> J2 -> 2A, every glide, the hits, U2 -> J3) and
  `out/contact_ch03.jpg` (30 stills: likewise, to U3 -> J4); `out/strips_ch02.jpg` (the turn 1->2, A->B ... E->F, the turn
  2->3) and `out/strips_ch03.jpg` (A->B ... E->F, the turn 3->4): every glide shows the bus and its pulse between two
  zones, no empty frame; the joins at J2 -> 2A, J3 -> 3A and U3 -> J4 are clean.
- `scratchpad/L025/tools/margin.py films/L025_credit_cards_business 63.6 169.5` finds nothing closer than 5 % to an edge in
  a hold and nothing readable under the 74 % line (sanity run at 10 %: it flags items); `textsize.py ... 63.6 169.5 0.1 20`:
  141 texts, none under 20 px caps at 1080p; `rule4.py` finds only the scene-owned title 'II · THE SWIPE FEE' (J2 / U2).
- 720p drafts with voice: `out/draft_ch02.mp4` (61.2-124.8 s: from the U1 etch through the J3 hold) and `out/draft_ch03.mp4`
  (122.3-172.4 s: from the U2 etch through the J4 hold), and frames pulled at the hit words (+0.15 s):
  `out/draft_ch02_frames.jpg` (36 hits), `out/draft_ch03_frames.jpg` (33 hits): every hit lands on its word.
- Fixed after the passes: 2A's excerpt ran off its paper (rows resized, margin asserted ≥ 7 %); 2B's rate label ran past
  the right 5 % margin (right-aligned with the formula); 2F's tag string ran into its head (head moved right) and the unit
  note ran into SEES ONLY THE PRICE (moved left); the tag's SWIPE FEE INSIDE was 18 px caps (now 25 px); 2A's chip row and
  3A / 3B / 3C's lower halves were re-spaced so no quarter of a zone sits empty in a hold; typed phrases that repeated 3+
  spoken words were re-worded (LAYOUT had "BEFORE ITS OWN PROCESSING FEES", "TENS OF BILLIONS", "PAID ON VISA CARDS").

### What stage 3 must know (from stage 2)
- Same key pattern: first key `L(first) + 0.45`, last `E(last) − 0.15`, glides of 1.0 s between zones (leave a zone at
  `E(i) − 0.1`, arrive at `L(i+1) + 0.45`), holds drift zoom ×1.0 -> 1.04 and 5-35 px.
- J holds and station A: J4 sits at y = 16,200 (bottom of col 4); its hold does NOT see 4A (frame top 14,598, zone bottom
  14,380): 4A may be laid out at `L(51) − 0.6` (as 2A). J5 sits at y = −2,700 (top of col 5); its hold sees 5A's top
  340 px (as 3A): lay 5A out at `L(73) − 0.1`.
- Ch3 F ends on "where does your bank make its real money?" with a big ? under YOUR BANK and U3's payoff: ch4 A answers
  (the 21-day rule, then interest). Ch2's $2.20 / $97.80 and the U2 payoff "PAID BY THE STORE, IN YOUR PRICES" are the
  setup for ch5 (who pays for rewards; ch5 E's cash payers: 2F already shows CASH · SAME PRICE, so ch5 E should add the
  Boston Fed figures rather than repeat the tag).
- The unit's grid look (pad 66, gap 18, 20 a row) is used in 1A, 3B, 3C, 3E; 2F used small pads (44, 12 a row) for the 72.
  'hollow' = money paid out (3E's client incentives): ch5 B's 9.0 hollow rewards pads of 13.9 match it.
- Station types used so far (vary them in ch4-5): chip loops / chains (1C, 1F, 2A, 2E, 3F), typeset 10-K excerpts (1E,
  2A), photo + bar (1C, 2B), fee meters (2C), a silkscreen table (2D), pad grids (1A, 2F, 3B, 3C, 3E), a loupe (3B), $1
  share bars (3C), footprints (3D), a price tag (2F), a hub fan-out (3A).
- Rule 4 traps in LAYOUT's ch4-5 plan (run `rule4.py` per chapter): "≈ 15% PAY ONLY THE MINIMUM" repeats line 54 ("pay only
  the minimum"); "ONE PRICE however you pay" repeats line 85; check every planned label against lines 51-90.
- `ctx.W` substrings met in chapters 2-3: W(22, "bank") = "the bank that issued", W(23, "two") = "two dollars and twenty",
  W(24, "two") = "two point one", W(26, "two") = "two dollars forty", W(28, "dollar", nth=1) = "a dollar seventy" (nth 0 is
  "hundred dollar"), W(28, "two") = "two sixty", W(31, "store") = "the store ends", W(34, "two") = "two percent",
  W(35, "you.") (the last word), W(38, "Visa") = "Take Visa", W(46, "Visa") = "Visa doesn't".
- Sound (stage 4): the new items cue their own sounds: `FeeMeter` ticks as a column rises, `Loupe` pops (appears, lights),
  `PriceTag` slide + pop on the fee, `ShareBar` pop, `Footprint` and `Shine` silent; the parts dropped in 3D are
  `PartChip`s (pop when lit); fan / bus beads are `Wire`s (silent unless `sfx=True`).
- Render speed (720p drafts, 3 workers): ch2's 63.6 s (1,908 frames) in 187 s, about 3.4-4.3 frames/s a worker.

### Unsure (stage 2)
- 2F answers "a cut of around 2% ... is tens of billions" with 72 pads (≈ 2% × $3.6T; one pad = $1 billion; the note says
  PADS: A YEAR'S CUT AT ≈ 2%), not the typed words (rule 5) and not "$72B" (stage 1: not a reported figure). A viewer who
  counts gets $72B: it is the voice's own arithmetic (asserted in facts.py), not a sourced total.
- 2B / 2C call the $2.20 rate "RETAIL" (Visa's retail CPS rate, as [VIRF] lists it); 2D's SUPERMARKET row is Visa's
  "Supermarket Tier I" (said in a note). The old spec's labels BASIC / REWARDS / PREMIUM / TOP TIER sit over Visa's own
  product names.
- 3A glosses NOMINAL PAYMENTS VOLUME (the 10-K's term) as ALL PAYMENTS MADE WITH VISA CARDS (the voice's "paid on Visa
  cards"). 3E names Visa's four gross revenue lines from the old spec's keys (service, data processing, international,
  other) and their sum $64.2B (derived, asserted); the voice says only the $18.3B.
- 3D's labels restate the voice (NO LOANS, NO CREDIT LOSSES, TAKES THE RISK, FUNDS THE REWARDS); NO CREDIT LOSSES follows
  the old script ("it never loses money when someone can't pay"), and the note quotes the 10-K's "Visa is not a financial
  institution".
- P07 (the supermarket aisle) shows its own price signs (".99¢", "$2.19") next to 2D's table (the $2.20 row); they are small
  at the station zoom. P02's terminal shows its maker's small wordmark (a photo; stage 1 chose it).
- J2 / U2 (scene.py, stage 1) carry "THE SWIPE FEE", which the voice says in lines 21 and 30 (rule4 flags it): a chapter
  title, left as it is.

## Done (stage 3, 21 Dec 2026)

- `facts.py`: a stage-3 block BELOW stage 2's (all asserted, arithmetic on the verbatim figures only): `GRACE_PADS` 21,
  `ZERO_S` $0, `REVOLVE_LEDS` 50 / `MIN_ONLY_LEDS` 15, `MIN_SINCE` 2015 + `SINCE_S`, `APR_YEARS` / `APR_XLAB` (2026 = Q3 2026) /
  `APR_VMIN` 15 / `APR_VMAX` 24 / `APR_GUIDE` 22 (2021 < 2022 < 22 < 2023..2026 asserted) / `APR_GUIDE_S`, `APR_ABOUT_S`, `EX_BAL` /
  `EX_BAL_S` $5,000, `EX_INT_FRAC` (22.36 % of the bar), `EX_FORMULA_S` ($5,000 · × 22.36% · = $1,118), `DAYS_YEAR`, `INT22_PADS`
  105 / `GROWTH_PADS` 55, `HOLDERS_GROWTH` 0.095 (= `HOLDERS_S`), `LATE_PADS` / `ANNUAL_PADS` / `OTHER_PADS` and `FEE_KINDS`,
  `LOW_TIER` DEEP SUBPRIME / `TOP_TIER` SUPERPRIME + PRIME PLUS, `LOW_ACCTS_LBL` ≈ 14% (the report's "~14%"), `MID_ACCTS` /
  `MID_LATE` (drawn, never labelled with a figure); ch5: `REWARDS_PADS` 47.5 / `PAID24_PADS` 191.3, `C_IX_GROSS_PADS` 13.88 /
  `C_REWARDS_PADS` 9.0 / `C_IX_NET_PADS` 4.88, `COF_NOTE` (Note 18's own words), `TIER_ROWS`, `REDEEMED_PADS`, `REDEEMED_TOT`
  (43.0 < 47.5 asserted; not shown), `REDISTRIB_PADS` 15, `CASH_PAYS_LBL` / `CARD_GETS_LBL`, `SRC_BOS_S`, `SRC_FRB_S`.
- `items.py` (docstring updated, a stage-3 block at the end): `DelayLine` (a serpentine of day pads; a blue bead runs it and
  pads light as it passes), `LedMatrix` (100-LED dot-matrix part, fills column by column by default), `RateTrace` (a rate
  history etched like a scope trace: year ticks, a dashed guide level with its label at its start, vias, the trace point to
  point, labels appear at once; optional 6th element = when the trace INTO a point arrives), `StackBar` (a 100 % bar whose
  segments fill on cue: 'lit', 'gold', 'silk', 'dim'), `Ribbon` (a copper pour / Sankey band between two bar segments, lit
  blue on cue), `LoopBus` (a closed elliptical loop of three traces: arcs light in order with chevrons short of the next
  chip, one-lap pulses, gold beads circulating). No kit or scene.py change.
- `chapters/ch04.py`, `chapters/ch05.py` (each docstring lists its stations and hits).
- `script.json` `hero` / `typed` of lines 51-90 rewritten to what is built (scratch `scratchpad/L025/heroes_s3.py`; text,
  spoken, gap_after, fact_notes asserted unchanged; written back with the file's own indent=1); `beats.md` re-made
  (`make_beats.py`, 0 warnings, 7:01.7).
- `photos.json`: R4 (stage 3's drawn explainers) added; R0b / R0c "where" and P04 / P05 "what" updated. **All 8 photos are now
  used**: P04 (ch5 F), P05 (ch4 C), P08 (ch4 A). `LAYOUT.md`: ch4 / ch5 marked built, the photo table, R4.
- `meta.json` not touched (its credits come from `assets/photos/*.json`, not from photos.json's "what").

### What chapter 4 contains (`chapters/ch04.py`, column 4, travelled UP: 4A at y = 13,500 ... 4F at y = 0)
- A (51-52): left, P08 (PHOTO: A PLANNER'S DUE DATES; a blue ring on its handwritten "Cable due" on "due"), BY LAW (on "law"),
  CREDIT CARD ACT OF 2009, REGULATION Z, 12 CFR 1026.5(B)(2)(II). Right, FROM STATEMENT TO DUE DATE: a serpentine DELAY LINE of
  21 day pads (3 rows of 7) from a STATEMENT test point (lit on "reach") to a DUE DATE LED; a blue bead runs it from "reach"
  and every pad lights as it passes; a bracket and 21+ DAYS on "twenty-one"; the DUE DATE LED on "due". Line 52: PAID IN FULL
  (an LED) on "all", $0 on "no interest", INTEREST ON PURCHASES / MOST CARDS · BY THE DUE DATE. 4A is laid out at L(51) − 0.6.
- B (53-55): two 100-LED dot-matrix parts (20 x 5, column by column): OF EVERY 100 CARD ACCOUNTS: 50 light on "half", ≈ 50%,
  REVOLVE / THE BALANCE ROLLS OVER on "carry"; OF EVERY 100 CARDHOLDERS (frame lit on "cardholders"): 15 light on "fifteen",
  ≈ 15%, MINIMUM PAYMENT ONLY / GENERAL PURPOSE CARDS on "minimum"; an LED + HIGHEST SINCE AT LEAST 2015 on "highest" (the voice:
  "nine years"); BLUE = A BALANCE CARRIED INTO THE NEXT MONTH; the CFPB source. Different bases (accounts vs general purpose
  cardholders), so two separate matrices.
- C (56-60, 20 s on one station): left (a dashed divider), P05 (PHOTO: THE NEW YORK FED), $1.29T on "one point two nine",
  +$22B FROM Q2, CARD BALANCES · Q3 2026 on "third". Right, CARD RATE (APR) · ACCOUNTS ASSESSED INTEREST: 22.36% on
  "twenty-two" (Q3 2026 · PRELIMINARY; FEDERAL RESERVE G.19 lit on "Federal"); a `RateTrace` 2021 ... Q3 2026 on one scale
  (15-24 %): the Q3 2026 via lights and is ringed with the hero; 2021 16.45% (blue) on "sixteen"; the trace runs to 2022
  (17.91%) on "Within", 2023 (22.15%) on "passed", the dashed 22% guide lights on "twenty-two", 2024 (22.89%), 2025 (22.32%)
  and into Q3 2026 on "stayed"; every year under the axis. Both sources (NY Fed, G.19) as notes. The camera pushes ×1.0 ->
  1.042 over the 20 s.
- D (61-64): left, AN EXAMPLE · A BALANCE KEPT 12 MONTHS: a $5,000 gold bar slides into its dashed slot on "five"; a blue piece
  of 22.36 % of its length grows on its end on "rate" (+ 22.36%); the formula $5,000 × 22.36% lights, = $1,118 on "eleven", A
  YEAR IN INTEREST; gold runs from the piece to YOUR BANK on "pay" and drips every 0.28 s from "every" to the line's end; ≈ $3
  on "three", A DAY on "day"; note AN EXAMPLE · $5,000 × THE Q3 2026 RATE · SIMPLE ARITHMETIC. Right, INTEREST CHARGED · 2024
  DATA: the hook's grid (20 x 8, pad 60): ghost, gold on "reached", $160B on "hundred"; on "fifty-two" the first 105 dim
  (2022: $105B lit) and the 55 more light blue, +52% INTEREST; +9.5% CARDHOLDERS on "ten"; note ... BOTH CHANGES 2022 TO 2024.
- E (65-67): WHAT CARDHOLDERS PAID · 2024 DATA: left, the 160 interest pads (pad 58) gold, dimmed on "only" ($160B INTEREST),
  a blue "+"; right, $31.3B CARD FEES on "thirty-one" and three STACKS of pads (5 a row, piled up, pad 84) fill gold: LATE
  (17.0, lit blue on "Late", $17.0B on "seventeen"), ANNUAL ($8.7B on "eight"), OTHER ($5.6B 0.2 s after "eight point seven
  billion": not spoken).
- F (68-72): LATE FEES BY CREDIT SCORE · 2024 DATA: two 100 % bars (`StackBar`) SHARE OF ACCOUNTS over SHARE OF LATE FEES (LATE
  FEES lit on "late", a light runs the fee bar on "evenly"); LOWEST SCORES · DEEP SUBPRIME on "lowest", their segment fills
  blue on "hold", ≈ 14% on "fourteen"; a blue copper pour (`Ribbon`) widens down to 40 % of the late-fee bar, 40% on "forty";
  BEST SCORES · SUPERPRIME + PRIME PLUS on "best", 59% (pale segment) on "fifty-nine", a pour narrows to 7.8 % (7.8% on
  "eight"); the middle (ALL OTHER SCORES, no figure) fills on "Keep"; the arrow out UP on "who (benefits)". Last key
  `E(72) − 0.15`. Then U4 (22.36% · Q3 2026 / $160B + $31.3B IN 2024), J5.

### What chapter 5 contains (`chapters/ch05.py`, column 5, travelled DOWN: 5A at y = 0 ... 5F at y = 13,500)
- A (73-75), laid out at `L(73) − 0.1` (the J5 hold sees the zone's top): left, REWARDS EARNED · 2024 DATA: $47.5B on
  "forty-seven", 47.5 pads (the unit's grid, pad 62, 20 a row) fill gold (a ping on "loves"); LEDs CASH BACK / POINTS / MILES
  on their words; ≈ 25% on "quarter" (OF INTEREST + FEES / WHAT CARDHOLDERS PAID). Right, INTEREST + FEES PAID · 2024 DATA:
  191.3 pad slots (= 1A's 160 + 31.3) fill gold on "interest", $191.3B ($160B INTEREST + $31.3B FEES); on "quarter" the first
  47.5 light blue (BLUE = REWARDS). CFPB source.
- B (76-78): CAPITAL ONE · INTERCHANGE (SWIPE) FEES · 2024 (lit on "Capital"): STORES (ON EVERY CARD SALE) -> 13.9 big pads (7 a
  row, pad 150) -> REWARDS (TO CARDHOLDERS), chips and traces. REWARDS pings on "where"; STORES lights on "swipe", gold runs in,
  the pads fill, $13.9B (INTERCHANGE, BEFORE REWARDS); on "nine" the last 9.0 go HOLLOW and −$9.0B lands over REWARDS; gold runs
  out on "nine", "taken" and "back out"; $4.9B KEPT · NET OF REWARDS on "income"; 65% OF ITS INTERCHANGE on "two". Notes: Note
  18's own words ("presented net of customer reward expenses", consolidated) and the 10-K source + HOLLOW PADS = MONEY PAID OUT.
- C (79-81): THE REWARDS LOOP (`LoopBus`, an ILLUSTRATION): five chips on a closed loop of three traces; a blue lap on "loop";
  REWARDS on "Rewards"; arcs light with chevrons to MORE SPENDING ("more"), SWIPE FEES ("swipe"), BIGGER BALANCES · FOR SOME
  ("bigger"), INTEREST + FEES ("interest") and back to REWARDS ("help"; a double ping on "richer"); gold money beads keep
  running round from "fund"; EACH TURN FEEDS THE NEXT in the middle.
- D (82-84): REWARDS REDEEMED BY CREDIT SCORE · 2024 DATA: four rows of pads (pad 66): SUPERPRIME 18.5 fills on "Superprime"
  ($18.5B on "eighteen"), PRIME PLUS 16.6 and PRIME 5.0 in the pause after "dollars" ($16.6B, $5.0B: not spoken), BELOW PRIME
  2.9 on "Below" ($2.9B on "three": the voice says "under three billion"); a ping at SUPERPRIME on "best"; on "two best" the top
  two rows light blue and a bracket draws; 82% on "four" (TOP TWO GROUPS). Notes: CFPB FIGURE 103, the source.
- E (85-87): left, AT THE CHECKOUT: PAYS CASH lights on "Cash", STORE on "stores", ONE PRICE (blue) on "one price", both
  households wired up to the store (lit on "however", gold up on "pay"); gold runs from PAYS CASH to PAYS BY CARD under them from
  "hands" to the end of line 87. Right, BOSTON FED · 2010 STUDY (on "Boston") / PER HOUSEHOLD, PER YEAR: two gold bars on one
  zero line (dashed outlines from the arrival): PAYS CASH −$149 (down, on "forty-nine"), PAYS BY CARD +$1,133 (up, on "eleven";
  560 px vs 74 px: one scale). The Boston Fed paper as the note.
- F (88-90): P04 (PHOTO: THE FED'S ECCLES BUILDING; ping on "Federal"), FEDS WORKING PAPER 2023-007 / THE AUTHORS' VIEWS, NOT THE
  FED'S (lit on "Federal"); $15B on "fifteen", A YEAR, MOVED BY REWARDS CARDS; 15 pads fill above the flow; POORER AREAS · LESS
  EDUCATED (on "poorer") -> a thick trace with gold running from "move" (arrowhead) -> RICHER AREAS · MORE EDUCATED (on
  "richer"); under it a dashed ghost arrow pointing the other way, ROBIN HOOD (lit on "critics"), struck in blue on "reverse";
  the arrow out DOWN the bus on "Hood". Notes: the authors, FEDS 2023-007 · JAN 2023 (left), ONE PAD = $1 BILLION (right). Last
  key `E(90) − 0.15`. Then U5 (PAID BY MANY / COLLECTED BY THE FEW), J6.

### Checked (stage 3, final code)
- `out/contact_ch04.jpg` (49 stills: a still per line + the turn U3 -> J4 -> 4A, the hits, the pushes, U4 -> J5) and
  `out/contact_ch05.jpg` (48 stills: likewise to U5 -> J6); `out/strips_ch04.jpg` (the turn 3->4, A->B ... E->F, the turn
  4->5) and `out/strips_ch05.jpg` (the turn 4->5, A->B ... E->F, the turn 5->6): every glide shows the bus and its pulse
  between two zones, no empty frame; 4A is not in the J4 hold; the joins at J4 -> 4A, U4 -> J5 -> 5A and U5 -> J6 are clean.
- `scratchpad/L025/tools/margin.py films/L025_credit_cards_business 171 257.2` and `... 258.5 338.1` find nothing closer than 5 %
  to an edge in a hold and nothing readable under the 74 % line; `textsize.py ... 0.1 20`: ch4 93 texts, ch5 75 texts, none
  under 20 px caps at 1080p; `rule4.py ... 51 72` finds nothing; `... 73 90` finds only U4's scene-owned title 'IV · INTEREST
  AND FEES' ("interest and fees", line 75), a chapter title, left as it is.
- 720p drafts with voice: `out/draft_ch04.mp4` (169.4-259.6 s: from the U3 etch through the J5 hold) and `out/draft_ch05.mp4`
  (256.4-340.6 s: from the U4 etch through the J6 hold), and frames pulled at the hit words (+0.15 s):
  `out/draft_ch04_frames.jpg` (39 hits), `out/draft_ch05_frames.jpg` (42 hits): every hit lands on its word.
- Fixed after the passes: 4A's 21+ DAYS crowded the line-52 row (re-spaced) and its delay line ran past the right margin
  (pitch 160); 4B's left LED part was 4.9 % from the edge (moved in); 4D's "2022: $105B" collided with the head (moved to the
  $160B row, the unit line dropped there) and its notes sat on the labels (moved to the bottom line); 4D's example note was
  19.7 px caps (shortened); 4E sat high with small stacks and OTHER landed as the camera left (bigger grid and stacks, OTHER
  after "billion"); 5A's LED labels ran into each other (spaced by width); 5B left its lower band empty and 65% touched the
  chip's sub (bigger pads, re-spaced); 5C's FOR SOME crowded the note (loop raised); 5E's right half was bare before the bars
  grew (dashed outlines from the arrival; the card bar shortened under the sub-head); 5F's unit label crowded ROBIN HOOD (moved
  to the bottom right); 5D's pad rows were declared 40 columns wide (the margin check saw them past the edge: now ceil(n)).

### What stage 4 must know (from stage 3)
- Same key pattern as chapters 1-5 (first key `L(first) + 0.45`, last `E(last) − 0.15`, glides of about 1.0 s, holds drift
  zoom ×1.0 -> 1.035-1.042 and 5-35 px). J6 sits at y = 16,200 (bottom of col 6, like J4 / J2): its hold does not see 6A, so
  6A may be laid out at `L(91) − 0.6` (check the turn's frames: `probe_ch.py 0 --times 339.2,339.7,340.1`).
- Ch5 F ends on "That's why critics call rewards a reverse Robin Hood." with the arrow out DOWN and U5's PAID BY MANY /
  COLLECTED BY THE FEW; ch6 A opens "Now, what does a card bank keep?" on Capital One's card business (2024, from its 2025
  10-K): ch5 B already named Capital One (CAPITAL ONE · INTERCHANGE (SWIPE) FEES · 2024, consolidated, 13.9 / 9.0 hollow / 4.9):
  ch6's figures are the CARD BUSINESS column (Table 8), not the consolidated Note 18: say so on screen (e.g. CARD BUSINESS ·
  TABLE 8) so the two don't read as one account.
- Ch6's $1,118 / −$878 example (lines 102-103) calls back 4D: 4D's $5,000 bar + 22.36 % blue piece + = $1,118 (the same
  `F.EX_*` / `F.INT5K_S`); ch6 D-E can reuse that look (MoneyBar + a Block of `F.EX_INT_FRAC`) next to +$240.
- Station types used so far (vary ch6): chip loops / chains (1C, 1F, 2A, 2E, 3F, 5B, 5E, 5F), typeset 10-K excerpts (1E, 2A),
  photo + bar (1C, 2B), fee meters (2C), a silkscreen table (2D), pad grids (1A, 2F, 3B, 3C, 3E, 4D, 4E, 5A), a loupe (3B), $1
  share bars (3C), footprints (3D), a price tag (2F), a hub fan-out (3A), a delay line (4A), LED matrices (4B), an etched rate
  trace (4C), an example bar (4D), pad stacks (4E), 100 % bars + copper pours (4F), big pads with hollow (5B), a loop (5C), pad
  rows by tier (5D), zero-line bars (5E), an area-to-area flow (5F). LAYOUT's ch6 plan (a pad waterfall, 12¢ vs 51¢, the four
  habits as LEDs) is still unused territory: the waterfall in pads and the LED checklist are new.
- `ctx.W` substrings met in stage 3: W(52, "no interest") (the plain "no" also hits it, but the longer piece is safer);
  W(56, "one point"); W(64, "two") = "fifty-two" (use "just two"); W(67, "billion", nth=1) = "eight point seven billion";
  W(80, "more") = "cards more." (nth 0; "More spending" is W(80, "More spending")); W(83, "Below") = "Below-prime"; W(84, "two
  best"); W(85, "pay") = the last word "pay."; W(87, "card-using"); W(90, "Hood").
- Sound (stage 4): the new items cue their own sounds: `DelayLine` ticks when the bead starts, `LedMatrix` ticks per fill,
  `RateTrace` a pop per point, `StackBar` a pop per segment; `Ribbon` and `LoopBus` are silent (a soft whoosh on 4F's pours and a
  hum on 5C's lap may suit); `Strike` (5F) a pencil; `LED`, `PartChip`, `Ping`, `PadGrid` as before. 4D's drip Wire is silent
  (gold beads every 0.28 s: a soft tick per bead would be too busy; one cue on "every" is enough if wanted).
- Render speed (720p drafts, 3 workers): ch4's 90.2 s (2,706 frames) in 228 s (4.0 frames/s a worker); ch5's 84.2 s (2,526
  frames) in 208 s. Draft files: 135 MB (ch4), 128 MB (ch5); free disk after stage 3: about 8.5 GB.

### Unsure (stage 3)
- 4B shows the two CFPB shares on two separate 100-LED parts (accounts vs general purpose cardholders: different bases), as
  the report gives them (≈ 50%, ≈ 15%); "REVOLVE" is the CFPB's word for carrying a balance.
- 4C's chart shows every G.19 year 2021-2025 and Q3 2026 (preliminary) as given in the old spec; the voice says "about sixteen
  and a half percent" over 16.45%. The scale starts at 15 % (stated by the axis only through the values; no y-axis labels
  except the 22% guide): the rise 2021 -> 2023 is drawn on a truncated scale. Worth a look; a 0-25 % scale would flatten the
  2023-2026 plateau into one line.
- 4D's $5,000 × 22.36% = $1,118 is the old spec's simple arithmetic (no compounding), labelled SIMPLE ARITHMETIC; the drip is a
  picture of "about three dollars a day", not a daily-interest calculation.
- 4F shows the CFPB tiers exactly as the report gives them (deep subprime ≈ 14% / 40%; superprime + prime plus 59% / 7.8%) and
  draws the remaining middle (all other scores: 27 % of accounts, 52.2 % of late fees) as unlabelled segments: their sizes are
  arithmetic, not report figures, so no number is printed on them.
- 5B shows Capital One's consolidated interchange (Note 18) before rewards ($13.9B = $4.9B net + $9.0B rewards, as the old spec
  derives it); ch6 uses the card-business column. See stage 4 notes above.
- 5C's loop is an illustration of the voice's argument (labelled AN ILLUSTRATION), not data.
- 5E draws the Boston Fed's per-household figures on one scale (−$149 vs +$1,133) as the old spec gives them; the screen
  does not claim the two balance or explain why they differ.
- 5F names the paper "FEDS WORKING PAPER 2023-007" (the old spec: "Federal Reserve FEDS 2023-007"; FEDS = the Fed's Finance and
  Economics Discussion Series) and "THE AUTHORS' VIEWS, NOT THE FED'S". The ROBIN HOOD ghost arrow (rich -> poor) struck in
  blue is the picture of the voice's "reverse Robin Hood"; the words "reverse Robin Hood" are not typed (rule 5).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Column, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I One tap | `chapters/ch01.py` | 1-20 | 0.40 | 61.25 | 60.8 s | 200 | col 1 (x 0), down | BUILT (stage 1) |
| 2 II The swipe fee | `chapters/ch02.py` | 21-37 | 63.65 | 122.32 | 58.7 s | 196 | col 2 (x 5,200), up | BUILT (stage 2) |
| 3 III The network's slice | `chapters/ch03.py` | 38-50 | 124.72 | 169.47 | 44.7 s | 133 | col 3 (x 10,400), down | BUILT (stage 2) |
| 4 IV Interest and fees | `chapters/ch04.py` | 51-72 | 171.87 | 256.71 | 84.8 s | 281 | col 4 (x 15,600), up | BUILT (stage 3) |
| 5 V Who pays for rewards | `chapters/ch05.py` | 73-90 | 259.11 | 337.60 | 78.5 s | 236 | col 5 (x 20,800), down | BUILT (stage 3) |
| 6 VI The bottom line | `chapters/ch06.py` | 91-107 | 340.00 | 402.88 | 62.9 s | 212 | col 6 (x 26,000), up | BUILT (stage 4) |
| Finale | `chapters/finale.py` | 108-109 | 406.08 | 411.82 | 5.7 s + 9.86 s tail (end 421.68) | 21 | U6, then the lift-off to the whole board | BUILT (stage 4) |

Words: 1279 spoken. Pauses between chapters: 2.40 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`.
**End screen**: the last 16 s are 405.678-421.678 (`meta.json` `end_screen`), from `L(108) − 0.4`; line 107 ends at 402.88
and its 3.2 s gap is the lift-off. Stage loads: stage 2 = 329 words (103.4 s of lines), stage 3 = 517 words (163.3 s),
stage 4 = 212 words (62.9 s) plus the finale, sound, render, thumbnail and pipeline files.

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six zones over a TO BUILD line), so the film always builds. Copy the shape
of `chapters/ch01.py` (one block per station, A ... F, each ending with its camera keys).

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) − 0.3, E(last) + 0.4]`. Items may appear up to 0.8 s
   before `L(first)` (but a station A seen in the J header's hold must start at `L(first) − 0.1`; check the turn's frames).
   **Do not add keys in the pause between chapters: `scene.py` adds the TURN there** (the U chip etched at `E + 0.30`,
   held `E + 0.55 .. E + 0.85`, the J header held `L − 0.45 .. L − 0.10`, lit at `L − 0.30`). Put a chapter's LAST key at
   **`E(last) − 0.15`** and its FIRST key at **`L(first) + 0.55`** (or `+ 0.45`, as ch1 does). Chapter 6 ends on its
   last station at `E(107) − 0.15`; the finale owns everything after.
2. **Own stations only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order (odd chapters down their column, even ones
   up). Keep content within `x ± 1780` and `y ± 780` of a station's centre (its zone is 3800 x 1760; type at least 7 %
   below the frame's top, everything else 5 % inside, nothing readable below the 74 % line = `y + 841` at the station
   zoom). Do not draw on the U chips or J headers (scene.py owns them). End the chapter with a blue `Arrow` out of
   station F along `ctx.along(n)`. Zones are upright: never rotate a whole station; small `rot` on prints, cards and
   slips is fine.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when `facts.py` asserts it: add the assert in a new block below stage 1's, never inside the
   verbatim block). **A fact lands at once: `ctx.Land(x, y, size, value, t, fmt=lambda v: F.SOME_S, spin_from=...)`** or
   is static text; never a rolling number. `PadGrid` fills are pictures (the unit), not numbers: fine to sweep.
4. **Dating, as the old spec**: CFPB figures are 2024 DATA; balances Q3 2026; the card rate Q3 2026 PRELIMINARY (G.19,
   Nov 6, 2026); swipe fees RATES EFFECTIVE OCT 24, 2026; Visa FISCAL 2026; Capital One 2024; the Boston Fed study 2010;
   the FEDS paper 2023 (THE AUTHORS' VIEWS). Examples say AN EXAMPLE / NOT A PRODUCT on screen. The voice avoids years
   that step back after chapter I (the lint): put the years on screen.
5. **Show a phrase one way**: do not type on screen, word for word, what the narrator says (3+ consecutive words, years
   too). Check with `scratchpad/L025/tools/rule4.py PROJECT T0 T1 first last`.
6. **One accent: SIGNAL BLUE** (`ctx.ACCENT`) = the key figure of a line, marks, rings, arrows, lit traces and LEDs.
   INK (silkscreen white) for everything plain; MUTE for notes; GHOST for dashed skeletons and unlit parts. Gold only
   for pads, money beads and metal. No other colour.
7. **No station may arrive half-empty**: lay it out on arrival (dark `PartChip`s lit on their word, `LitTxt` dark labels,
   `PadGrid` 'ghost' slots, `Land(spin_from=...)` `?` figures, `Wire`s drawn in copper that light later); no dashed
   empty slots that read as missing images.
8. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New
   reusable items go in `items.py` (add a line to its docstring). Drawn things that could pass for real ones say what
   they are and go in `photos.json` `recreations`. Photos: `Print(key, x, y, w, rot=±1.0, t_in=..., border=0.0, pin=False)`.
   No card, network or bank logos are drawn; no card or bank is recommended.

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`; a case-insensitive SUBSTRING of the spoken text: use `nth` or a longer piece) |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.uchip(ch)` its U chip, `ctx.jsec(ch)` its J header, `ctx.along(ch)` the bus's direction of travel ((0, 1) odd, (0, -1) even) |
| `ctx.frame(t, x, y, w=3600, h=1600, zoom=None, rot=0, strength=0.2, radius=None, light=None)` | camera + light key that frames a block in the safe box (6 %-72 % of the height); returns the zoom; `ctx.fit(w, h)` = 0.899 for a station |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down (half-zone close-ups) |
| `ctx.head(text, x, y, t, size=110)`, `ctx.note(text, x, y, t, size=84)` | station header (MUTE, tracked; `y − 620`) and source line (84 is the floor; `y + 640 .. 760`) |
| `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.ACCENT`, `ctx.GHOST` | colours (`S.accent` = `S.good` = `S.bad` = signal blue) |
| `ctx.F` | `facts.py` |
| `ctx.board`, `ctx.band`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.Circuit`; `Veil(ctx.board, ...)` sinks an old cluster back into its zone; `board.lit_s(t)`, `board.point(s)`), the caption mask, the etched payoffs (`items.ChipMark`, `.etch` its `Etch`), the end-screen composition, the finale's start (= `E(107) + 0.1`) |

### items.py (read the docstring)

Written for L025: `pcb_tex`, `Circuit` (the board: mat, PCB texture, edge, holes, fingers, legend, the bus and its lit
part, zones, U chips, J headers; `base()` redraws the plain board), `BoardBand` (caption mask), `Veil`, `Etch`, `ChipMark`,
`SectionLit`, `draw_pad` + `PadGrid` (the unit), `PartChip`, `Wire` (traces with blue message beads or gold money pads),
`LED`, `PayCard`, `Slip`, `MoneyBar`, `Check`, `Ping`; stage 2: `FeeMeter`, `Footprint`, `Loupe`, `PriceTag`, `ShareBar`,
`Shine`; stage 3: `DelayLine`, `LedMatrix`, `RateTrace`, `StackBar`, `Ribbon`, `LoopBus`; stage 4: `DecapChip`, `ZoneGlow`,
`BusRun`. Copied from L024 (via L023): `Strike`,
`Rule`, `Arrow`, `Block`,
`Hatch`, `Shift`, `Bracket`, `Excerpt`, `Marker`, `LitTxt`, `Ring`. Worth copying when needed: L024 `Units`/`Seal`/`Gauge`/
`Rail`/`Orbit` (ch5 C's loop bead), L023 `DateRail`, `Series` (ch4 C's rate line), L022 `Columns`.

### Sizes that read in 16:9 (world px, station zoom 0.90)

Hook question 330; hero numbers 200-300; labels 100-150; headers 110; notes 84-104 (84 is the floor: ≈ 26 px caps at
1080p); party chips 500 x 210 (name 96) in a five-chip loop, 600 x 240 (name 104) when the loop fills a zone, 1240 x 400
(name 170) for two; pads 66 (gap 18, 20 a row) for 160-200 pads; pen / trace width 18-24; arrows 20. `Excerpt` size 110
(its kicker is then ≈ 21 px caps).

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L025_credit_cards_business/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L025_credit_cards_business/probe_ch.py 2 --extra 101.5,104    # add in-between moments
python3 films/L025_credit_cards_business/probe_ch.py 0 --times 95.2,96.0 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L025_credit_cards_business/probe_ch.py 7                      # the finale (lines 108-109 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L025_credit_cards_business --t0 80 --t1 150 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
```
Scratch tools (stages 1-3, gone with the old machine): `/tmp/claude-0/-home-user/c283dfc0-975e-58fb-a197-58d88a110d6f/scratchpad/L025/tools/`;
stage 4 wrote `still.py`, `checks.py` (margins, overlaps, cap heights, rule 5), `word_mask.py`, `audio_check.py`, `frames.py`, `endcheck.py`,
`desc_bytes.py` in `/tmp/claude-0/s/304593061043/scratchpad/L025/tools/` (may be gone too).
`sheet.py PROJECT OUT t,t,...` (stills with 5 % / 7 % / 74 % guides), `margin.py PROJECT T0 T1 [step] [maxspeed] [margin]`,
`textsize.py PROJECT T0 T1 [step] [min_px]`, `rule4.py PROJECT T0 T1 first last`, `strips.py PROJECT OUT t0:t1 ...`,
`frames.py MP4 OUT t,t,...`, `beam5.py ids [model]` (re-hear lines with Whisper medium.en, beam 5), `name_test.py`
(pronunciation tests). `scratchpad/L025/make_script.py` + `notes.py` wrote script.json (do NOT re-run: the voice is
frozen); `heroes.py` rewrote hero/typed of lines 21-109 to LAYOUT's plan.

## Known quirks and traps

- `cond` = Bebas Neue: CAPS ONLY; it HAS "≠ ≈ − – · ¢ × ÷"; NO "✓" or "→" (they print as boxes): `items.Check`, `Arrow`.
- `Land` / `Num(spin_from=...)` shows blue "?" figures from `spin_from` until the word: a station can be laid out on arrival.
- The board is drawn live every frame (mat, texture tiles, bus, zones, chips, headers). `Circuit.lit_s(t)` samples the
  camera path once per process (every 0.05 s; the camera's nearest bus point, never going back): a chapter's wide
  pull-back that puts the camera centre near ANOTHER column would light the bus ahead; keep pull-backs centred on the
  chapter's own column (or accept it). The zones' connector pads glow once the signal has passed them.
- `Wire(gold=n, line=False)` = money beads only (no trace drawn); `Wire(lit=t)` turns a copper trace blue.
- `PartChip.pin(side, f)` gives the pin tips; a chip's sub-label sits `sub_gap` under it.
- `Excerpt` asserts nothing itself: check `exc.margin(res) >= 0.07` (ch1 E does).
- Kit `Txt` takes no `sfx=`; `Tag` picks its text colour from the bar.
- `ctx.W` substring traps met in chapter 1: W(8, "You") (the first "You"), W(10, "store") (= "The store."), W(10,
  "store's bank"), W(17, "to your bank"), W(2, "thirty") (= "thirty-one").

## Remaining checklist

- [x] Stage 1: facts, script (lint clean), the voice (built, checked, re-voiced where misheard, FROZEN), meta.json,
      photos.json + assets, LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py), chapter 1 built, probed, stripped,
      720p draft with its frames (21 Dec 2026).
- [x] Stage 2: chapters 2 and 3 (`chapters/ch02.py`, `ch03.py`), probed, stripped (incl. the turns 1->2, 2->3, 3->4), 720p
      drafts with frames at the hit words; hero/typed of lines 21-50; R2 + R3; STATE.md updated (21 Dec 2026).
- [x] Stage 3: chapters 4 and 5 (`chapters/ch04.py`, `ch05.py`), probed, stripped (incl. the turns 3->4, 4->5, 5->6), 720p
      drafts with frames at the hit words; hero/typed of lines 51-90; R4; STATE.md updated (21 Dec 2026).
- [x] Stage 4: chapter 6, `chapters/finale.py`, continuity and sound passes (effects: `make_sfx.py` with the word guard, score:
      `make_score.py`), full 1080p render and review, `credits.md`, `meta.json` `thumb_t` 6.4, `tools/film_spec.py` (24 Dec 2026).
- [x] `audio/takes/*.wav`, the timing files and `fonts/` are committed (24 Dec, the re-recorded voice). Upload is the owner's
      pipeline's job; commit the stage-4 files with the film (chapters/ch06.py, finale.py, make_sfx.py, make_score.py, burn_captions_end.py, sfx_cues*.json,
      credits.md and the edited facts.py, items.py, chapters/ch01.py, script.json, beats.md, photos.json, meta.json, LAYOUT.md).
