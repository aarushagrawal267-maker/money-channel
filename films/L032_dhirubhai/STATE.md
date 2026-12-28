# L032_dhirubhai: build state (read this first, then LAYOUT.md)

STATE: FINISHED (stage 4, 28 Dec 2026)

**All six chapters and the finale are built; sound (effects and a score made in code), the full 1080p render with captions,
the review, the thumbnail and the upload files are done** (`out/final.mp4`, `out/final_captions.mp4`, `out/captions.srt`;
`pipeline/specs/L032_dhirubhai.json`, `output/L032_dhirubhai.mp4`, `_thumb.png`, `_chapters.txt`). Read "Done (stage 4)"
first. Still to do by the owner: listen once (the sound was judged by measurement only: "Unsure (stage 4)"); commit the
voice files and fonts with the stage 1-4 files (stage 4 changed no voice file); then upload / schedule for Mon 18 Jan 2027,
23:30 IST (= 2027-01-18T18:00:00Z). Nothing is uploaded, scheduled, committed or pushed.

Long cinematic film, 1920x1080, **7:26.3 (446.334 s)** since stage 2 (stage 1: 7:26.6, 446.579 s), 83 lines, 1,249 spoken words, 6 takes (= the 6 chapters; lines 82-83, the
finale, are inside take 6). "How Dhirubhai Ambani Built Reliance From a Table and a Chair". Airs **Mon 18 Jan 2027,
23:30 IST** (= 2027-01-18T18:00:00Z). A NEW topic (planned as L013_dhirubhai, never made), pillar `founder`, currency INR
(lakh / crore), India audience first. Facts ONLY from the verified research of 28 Dec 2026
(`pipeline/specs/L032_dhirubhai_research.py`, `pipeline/specs/L032_dhirubhai_sources.md`): no new research. Related films
(their looks are NOT reused; the long film goes deeper): `084_dhirubhai` (Short: Aden at 17 -> Reliance, the nail-art
portrait; Aden gets ONE line here, line 11), `139_jio_100m_170_days` (Short: Jio's launch; Jio is one line here, line 65)
and the planned Short `campa_cola_comeback` (24 Jan; Campa is NOT spoken; stage 4 may put one line on screen at most),
`088_tata_nano` (tone). Built in 4 stages by separate agents: stage 1 (this) facts, script, voice, metadata, photos, the
look, layout, scaffolding and chapter 1; stage 2 chapters II-III; stage 3 chapters IV-V; stage 4 chapter VI, the
finale, continuity, sound, the full render, thumbnail and pipeline files. Nothing is uploaded, scheduled, committed or
pushed.

## CARE RULES (every stage, every frame; from the research file's CARE section and the brief)

- **The licence-era criticism**: ONE plain, attributed sentence, in chapter V only: **line 59** "Reuters' obituary
  reported accusations that his success owed as much to manipulation of government policy as to shrewd business
  decisions." and his own reply, **line 60** "He had dismissed the criticism: controversy, he said, is the price to be
  paid for success." On screen (5D) only those words, attributed (REUTERS · 8 JUL 2002; REUTERS / VOA, JUL 2002). The
  narrator never says "Reliance denied", "he admitted", "corrupt", "bribed" or "manipulated"; **name no rivals,
  journalists, officials or politicians**; list no specific allegation; never use VOA's "often corrupt administration"
  sentence. **Never in the title, the thumbnail, the hook or the description's first line.** No politics beyond the 1991
  delicensing fact (line 44, his own 2001 words on screen).
- **The family split**: one dated fact (lines 61-62): June 2005, their mother Kokilaben announced the settlement; Mukesh
  kept Reliance Industries; Anil took the telecom, power and finance companies (Reliance Infocomm, Reliance Energy,
  Reliance Capital). No "feud", "war", "bitter", no later disputes, no net worths, homes, health or private lives of
  living people. Mukesh Ambani's words only as Reliance's release quotes them (line 71: the "equity cult", 30 Oct 2026).
- **His death** (line 58): "on 6 July 2002, Dhirubhai Ambani died after a stroke, aged 69." That is all: past tense
  throughout, no eulogy, no hospital, no sentimental cue (no music swell, no dimming, no candle or portrait cue). 5C is
  plain type only, no movement, no sound, no pink.
- **Tone**: no hero worship. Reliance's superlatives are said AS RELIANCE'S (lines 6, 23, 45, 66 do so). Line 6 says "what
  Reliance calls India's largest private sector company" (Reliance's own wording in its press-release boilerplate and
  factsheet; its annual report says "enterprise"); stage 1's "conglomerate" had no dated Reliance page behind it and was
  re-voiced out in stage 2. The narrator
  never says "the greatest". "India's largest company" is never asserted.

## Honesty rules (every chapter)

- Quotes only exactly as `facts.py`'s `Q_` constants give them, attributed with the year and source on screen; a quote
  the narrator reads is shown on a printed **speech page** (`items.SpeechPage`, a RECREATION: only his published words,
  grey rows for the rest, RECREATION in its footer), never ALSO typed as a caption (show a phrase one way: rule 4).
- **The return year is "1957 or 1958"** (sources conflict): the voice says "the late 1950s" (line 1) and no year at
  line 12; the screen shows `F.RETURN_S` (1957 OR 1958 · ACCOUNTS DIFFER). Never one year as fact.
- NOT used (research LEFT_OUT): the "₹15,000" starting capital, any office size (350 / 500 sq ft), Masjid Bunder, any
  single AGM crowd number (line 38 is numberless; the screen may show both accounts attributed: `F.AGM_S`), his "43-44%
  a year" claims, Reliance's "IRR 25.74%", Patalganga's capacity, the KG-D6 story, the Fortune / Hurun ranks.
- **All ₹ are nominal**: never imply real growth; `F.NOMINAL` ("NOT ADJUSTED FOR INFLATION · RUPEES OF EACH YEAR") on
  screen wherever a multiple is shown (1B built; VI's 1.8 lakh times; III's 16x is a share count, not ₹).
- **The ₹1,000-in-1977 result is Reliance's own calculation** (31 Mar 2025, incl. Jio Financial Services shares):
  attribute it with the date (`F.IPO_1000_NOTE`) and show `F.PAST_RESULTS` with it (6B; line 68 says it).
- **Jamnagar superlatives are Reliance's** (line 66: "Reliance calls Jamnagar ..."). His 2000 words "less than 36
  months" are the voice's "under three years" (Reliance's refining page says 30 months: not shown).
- **The Jio Platforms IPO**: the voice says "about thirty thousand crore rupees" (line 70); the screen may show
  `F.JPL_GROSS_S` (₹30,188 CRORE · RELIANCE, 30 OCT 2026).
- **Market value**: `F.MCAP_S` ₹18.25 LAKH CRORE with AS OF 2 DEC 2026 · BUSINESS TODAY (`F.MCAP_NOTE`); US$ only at
  `F.SRC_RATE` (₹93.01 per $, PTI 24 Dec 2026) or as Reliance converts it ($124.0 billion for FY26).
- 1977 figures stay in ₹ (no 1977 exchange rate was sourced).
- **No investment advice, no endorsements**: Reliance, Vimal, Shell, Jio, Jio Platforms, Jio Financial Services,
  Reliance Fresh named in plain type only; no company logo drawn as artwork (credited photos with signage, like P02's BSE
  sign, are fine). On screen `F.PAST_RESULTS` (6B) and `F.DISCLAIMER` ("FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT
  AFFILIATED WITH RELIANCE INDUSTRIES": the legend plate, 6F, the finale).

## The look (details in LAYOUT.md)

**THE THAAN: ONE BOLT, FROM YARN TO CRUDE.** A merchant's dark teak counter in a Mumbai cloth market, seen from straight
above under a warm lamp; one continuous bolt of cloth unrolled from its roll at the top left and folded flat back and
forth in six rows (one per chapter, rows go DOWN, odd rows travelled right, even rows left). The bolt **changes material
as the story moves back along the chain**: loose cotton yarn (I), the mill's herringbone suiting (II), poplin shirting
(III), glossy polyester filament -> brushed steel -> the crude-oil pipeline (IV), the pipeline (V, VI). Stations are
positions on the bolt (content 3600 x 1600) between its creases / flanges; the merchant's props lie on the counter
between the rows (telephone, shears, chalk, hank, chai, measuring rod; cones, a valve wheel, polyester chips); THAAN
TICKETS at the row ends (J printed, U blank until the payoff is stamped on); the hook's SWATCH FIELD above row 1. ONE
accent **RANI PINK**; the unit **ONE SWATCH**; type Teko + Martel + Rozha One + Kalam (Indian Type Foundry fonts). New for
the channel (see LAYOUT.md for how it differs from L026, L031 and Short 166).

## Done (stage 4, 28 Dec 2026): chapter 6, the finale, sound and score, the full render and review, thumbnail, upload files

Files stage 4 added or changed (git untouched; the owner commits): `chapters/ch06.py`, `chapters/finale.py` (new; the finale
holds `_sound`, the film's whole cue list), `make_sfx.py`, `make_score.py`, `mix_final.py`, `burn_captions_end.py`,
`render_final.py` (new), `sfx_cues.json` / `sfx_cues_final.json` (new), `audio/score.wav`, `audio/sfx.wav`,
`audio/mix_music.wav`, `audio/duck_key.wav`, `audio/mix.m4a` (new; derived, rebuilt by the commands below), `facts.py` (a
**STAGE 4 BLOCK** above the "later stages" line: the first 1,226 lines are byte-identical to stage 3's), `items.py` (a
stage-4 section listed in its docstring: `Stencil`, `Ledger`, `HangTicket`, `IssueField`, `LogRod`, `TicketCrowd`,
`EndPlate`, `Halo`; nothing earlier touched), `script.json` (hero / typed of lines 64-83 only, by
`scratchpad/L032/s4/tools/heroes_s4.py`, which asserts id / text / spoken / gap_after / fact_notes and every other line
unchanged), `beats.md` (only stage 3's accepted line-58 warning), `photos.json` (recreations R23-R30; the 3 photos all
used, none removed), `credits.md` (rewritten from the film), `meta.json` (only `thumb_t` 18.1, the thumbnail note and chapter
V's YouTube title "2002-2005: the handover"; the owner's description untouched), `LAYOUT.md` (VI and the finale as built),
this file. **The voice files are unchanged** (md5 of `audio/takes/*.wav`, `narration.m4a`, `timing.json`, `words.json`,
`segments.json`, `voice_check*.json` checked equal to `scratchpad/L032/s4/voice_md5_before.txt`). scene.py untouched;
chapters 1-5 untouched but for ONE line added to `chapters/ch02.py` (2E: P02's credit returns as line 28's push-in ends, so
the photo never passes without it; found in the render review, see below). Chapter 6 was built in a scratch copy (`scratchpad/L032/s4/dev/L032_dhirubhai`, audio / assets / fonts
symlinked) while chapters 1-5 rendered.

### What chapter 6 contains (VI · WHAT TO COPY, lines 64-81; row 6, the pipe, travelled LEFT)
The module's docstring has every detail. Station types new to the film: stencils, an account book, a log-scale rod, hang
tickets, a ticket field; the ladder leaves the bolt for the bare counter (as 1B's field did).
- A (64-66) AFTER 2005 (5F's "?" answered): three markings STENCILLED on the pipe, sprayed on their words ("????" ghosts
  before): NOV / 2006 · RELIANCE FRESH · ITS FIRST STORE · HYDERABAD (RELIANCE AGM · 19 JUN 2026); 2016 · JIO · OVER **542
  MILLION** (on "five hundred") · SUBSCRIBERS · 30 SEP 2026 (Jio's one line; Campa not shown); TODAY · JAMNAGAR ·
  RELIANCE'S CLAIM (tag) · WORLD'S LARGEST / SINGLE-SITE / REFINERY (three strings: rule 4) · **1.4** (pink, on "one point
  four") MILLION BARRELS / PER DAY (Reliance's own words; the voice says "a day").
- B (67-68) RELIANCE'S OWN CALCULATION in a merchant's ACCOUNT BOOK (a bahi-khata; ILLUSTRATION · AN ACCOUNT BOOK · THE
  FIGURES ARE RELIANCE'S): 1977 · IN THE 1977 ISSUE · ₹1,000 written on "one thousand rupees"; 31 MAR 2025 · WORTH (INCL.
  JFS) · **₹56,88,750** (pink, at once, double-ruled) on "fifty-six point nine lakh"; 31 MAR 2025 / INCL. JIO FINANCIAL /
  SERVICES SHARES / RELIANCE, DUBAI EXPO PAGE, NOT ADJUSTED FOR INFLATION / RUPEES OF EACH YEAR; while line 68 plays a
  plain slip is lit: PAST RESULTS ARE NO PROMISE / OF FUTURE ONES, NOT A RECOMMENDATION · FOR EDUCATION ONLY · NOT
  FINANCIAL ADVICE (F.PAST_RESULTS re-worded: line 68 says its words).
- L (69) THE SHAREHOLDER LADDER COMPLETED on the bare counter below row 6 (x 18,900, y 16,450, between 6B and 6C; cream and
  pink on the teak): ONE FIGURE = 58,000 SHAREHOLDERS, 4F / 5A's figure size and pitch (`F.RUNG_GEOM`, 2 rows, the labels
  ABOVE the rungs so the 44 columns fit): 1977 1 · JUN 2000 37.9 · APR 2002 60.3 · SEP 2026 87.5 figures filled from
  "September" to land with **50,72,457** on "fifty"; **≈ 87×** (Rozha, pink) on "eighty-seven"; the 1977 figure ringed on
  "first issue's"; ≈ 87.5 FIGURES · 50,72,457 ÷ 58,000 · COMPUTED, RELIANCE SHAREHOLDING FILING · 30 SEP 2026.
- C (70-71) ISSUE VS ISSUE · ONE SCALE: ONE SWATCH = ₹2.82 CRORE (THE WHOLE 1977 ISSUE): the single 1977 swatch (pink,
  ringed) beside 10,705 swatches of the same size and pitch (104 columns, laid out pale on arrival, laid from "thirty" to
  "crore"); JIO PLATFORMS / LISTED 28 OCT 2026; **₹30,188** CRORE on "thirty"; ≈ 10,700 SWATCHES and = ₹30,188 CRORE ÷ ₹2.82
  CRORE · COMPUTED ("?" until "crore"); RELIANCE · 30 OCT 2026; right, Reliance's release of 30 Oct 2026 (RECREATION · THE
  RELEASE'S WORDS ONLY) with `F.Q_EQUITY_CULT_2026` highlighted as paraphrased, "the equity cult" underlined on "equity";
  MUKESH AMBANI · AS QUOTED IN IT.
- D (72-73) MARKET VALUE **₹18.25** LAKH CRORE (pink) on "eighteen", AS OF 2 DEC 2026 · BUSINESS TODAY, ≈ $196 BILLION AT
  ₹93.01 PER $ · PTI, 24 DEC 2026; a brass measuring rod engraved as a LOG SCALE (A LOG SCALE · EACH MARK = ×10: ₹10 CR ...
  ₹10 LAKH CR), 2 DEC 2026 lit at its far end on "valued"; on line 73 the spans are inked pink mark by mark to land with
  **≈ 1.8 LAKH ×** on "one point eight"; THE ₹10 CRORE OF 1977 on "ten crore"; NOT ADJUSTED FOR INFLATION (the voice says
  "in rupees of each year": rule 4, so `F.NOMINAL`'s second half is the voice's).
- E (74-77) WHAT TO COPY: three printed hang tickets, laid out pale, each printed and edged pink on "First" / "Second" /
  "Third": 1 KNOW YOUR CHAIN (CHAPTERS II AND IV), 2 EARN TRUST, SHARE GAINS (CHAPTER III), 3 SCALE, LINK BY LINK (CHAPTER
  IV) (rule 4: no ticket repeats 3+ spoken words); THE CHAIN lit along the bottom: link 1 ringed and HE BEGAN HERE on
  "began", the pink arrow to CRUDE OIL on "kept moving", THE SOURCE on "source"; the links ping one by one on "one link".
- F (78-81) NOT COPYABLE: four plain cards lit on their words: THE LICENCE ERA (BEFORE 1991 · SEE CHAPTER IV: a plain
  limit, no allegation, no names), BORROWED MONEY (**₹3.85** LAKH CRORE on "three point eight five", GROSS DEBT · 30 SEP
  2026), FAMILY CONTROL (**50.44%** on "about half", PROMOTER GROUP · 30 SEP 2026), SURVIVORSHIP BIAS (a field of 18 blank
  merchant's tickets, one lit pink on "told", the rest greyer on "Most": ONE TOLD / MANY UNTOLD / ILLUSTRATION); the
  sources line; `F.DISCLAIMER` from arrival; the pink arrow out LEFT at E(81) − 0.05; last key E(81) − 0.15.
- CARE: past tense for him; nothing of chapter V repeated beyond 6F's THE LICENCE ERA; no tribute, no portrait, no
  "in memory"; Reliance's superlative tagged RELIANCE'S CLAIM; companies in plain type only.

### The finale (`chapters/finale.py`)
- The turn onto U6 at `ctx.t_final` = E(81) + 0.1: `F.PAYOFF[6]` re-assigned in the stage-4 block (VI · WHAT TO COPY /
  COPY: KNOW THE CHAIN, EARN TRUST / NOT: THE LICENCE ERA, DEBT, CONTROL: stage 1's lines would have read under 20 px),
  held E + 0.55 .. E + 1.10 (zoom 0.62-0.63).
- The lift-off 428.23 -> 430.28 (= L(82) − 0.45): ONE zoom about a fixed point (16 keys, smoothstep in log zoom) to the
  whole counter at `ctx.Z_END`, centred at `ctx.END_AT`; every station's small type fades from t_go + 0.25 (Txt / Num /
  Tag / the U payoffs get a t_out; other items keep their drawing and lose their type through `items.type_out`; the J
  numerals stay).
- Line 82: on "table" (431.30) 1A's desk card returns as a small rani-pink plate over station 1A (`EndPlate`: the
  table-and-chair pictogram and ₹150 at 30 px caps; "A MONTH" is the voice's: rule 4) with a soft halo. Line 83: a soft pink
  halo at the pipe's end cap on "chain" (436.42) and round the shareholder ladder on the counter on "trust" (437.18): the
  brief's suggested halo on the 16,799 field was replaced by the ladder (the small backers' trust is what line 83 names).
- From L(82) + 0.1 the closing rows `F.CLOSE_ROWS` (= F.DISCLAIMER on two rows, 28 px caps) at 7.5 % across, 65.5 % /
  70.5 % down. Measured on the render: the counter spans 6.2-53.5 % across; the right 40 % is plain floor from 430.334 s.

### Continuity pass
- `checks.py films/L032_dhirubhai 326 447 0.2`: **0 findings** (531 hold times: the 5->6 turn, chapter 6, the turn onto U6,
  the lift-off, the end screen). `rule4.py films/L032_dhirubhai 1 83`: only the quotes read off their pages / clippings
  (lines 1, 2, 15, 16, 24, 26, 27, 28, 30, 34, 39, 48, 53, 54, 57, 59, 60 as before; 71 new: Mukesh Ambani's sentence on the
  release page). (The scratch `checks_lib.py` now skips an item whose type has faded (`type_out`), as checks.py does: the
  1A page's sentence was flagged under line 82 while it is a faded speck in the end view.) `make_beats.py`: only stage 3's
  accepted line-58 warning. `python3 facts.py`: every assert passes.
- Fixed on the way (dev probes): the ledger's date ran into its particulars and the amount into the fold (date above the
  particulars, smaller amount); 6C's field area was empty for 3 s before it filled (laid out pale now); figure-carrying
  notes laid out readable before their words (≈ 10,700 SWATCHES, the ÷ line, ≈ 87.5 FIGURES, THE ₹10 CRORE OF 1977: now "?"
  until their words); 6A's column 3 claim row overflowed (two rows); the 6F sources line ran past the right margin
  (shorter); ledger head / foot and date under 20 px (bigger); "₹150 A MONTH" on the plate typed line 82 (now ₹150 and the
  pictogram).

### Sound
- Effects (`finale._sound` builds the cue list from the items' own cues re-voiced by item, plus placed cues; `render.py
  --cues` writes `sfx_cues.json`; `make_sfx.py` synthesises THE THAAN's sounds and writes `audio/sfx.wav` and
  `sfx_cues_final.json`): **110 cues, 0.25 a second**: rustle 24 (a short cloth rustle under glides over the cloth rows and
  folds), pipe 16 (a faint hollow pipe ring under glides over steel / pipe), pencil 13 (a speech page's FIRST highlight
  only), chalk 11 (drawn rings, the chalk map's routes, the log rod), tap 10 (tickets, J numerals), pop 9 (THE CHAIN's links;
  line 52 thinned to 4 by a 0.45 s gap), stamp 6 (the U tickets: a rubber stamp; Flash silent), patter 3 (1B's field, 3D's
  crowd, 6C's issue field), spray 3 (6A's stencils), brass 2 (2D's plate, the finale's ₹150 plate), paper 2, pen 2 (the
  ledger), punch 2 (4B's stamps thinned from 4), refinery 2 (a far low hum under row 4 from 4C to the 4->5 turn and under row
  6; not row 5), gauge 1 (4C), drop 1 (line 49's crude: 246.41 s), riser 1 (the push-in on "So that was the answer", no
  whoosh), snip 1 (brass shears, once, on 1F's "cut"), air 1 (the lift-off). **Line 58: NOTHING**: no cue starts in [L(58)
  − 0.6, E(58) + 0.25], no texture runs into it (asserted), and the glides into and out of 5C (292.27, 299.6) are silent:
  `sfx.wav` is digital silence from 292.0 to 300.8 s; 5D / 5E glides at half gain. Line 49: after the drop nothing new
  until the next line (its tail decays through the pause). The word guard (L025-L031's, copied; the low refinery hum
  excluded from blame): 3 cues turned down, 1 left out.
- Score (`make_score.py`, made in code): a Mumbai morning: a TANPURA-like drone (Pa, Sa, Sa, low Sa, one string every 1.5 s;
  additive partials with a slow jawari-like shimmer) and a low sine bed on Sa / Pa all through; a SANTOOR-like line
  (Karplus-Strong strikes, often double-struck) on the C major pentatonic (C D E G A), 80 bpm, eight-beat cycles; a soft
  synthesised HAND DRUM (a low thump and a muted tap, keherwa-like) entering at Naroda (line 19) over two cycles; fuller in IV
  (taps filling in, a second santoor voice an octave up between the words of lines 50-52); **from line 55 the drone and one
  soft note a cycle, unchanged through 58-62** (pre-duck held down from L(55) − 0.35 to E(63) + 0.05, no soft-word dips
  there, and `mix_final.py`'s steady sidechain key so the ducking cannot lift between lines: the ducked score measures
  -44.5 to -52 dB rms per second over 285-325 s, ±3 dB from the tanpura's own plucks, no trend); warm again in VI (drum
  light); the drum stops at the lift-off, a slow rising phrase, and **Sa on "copying" (438.25 s)**: a struck C chord and the
  tanpura on Sa, 5 dB lower after the voice, faded over the last 2.2 s. Low-passed at 3 kHz (energy above 4 kHz: 8e-7 of
  the total); 8 dB pre-duck from 0.35 s before each line; above 650 Hz a further 20 dB under every word; under a soft word
  (7 dB under the median) the bed 12 dB lower; no strike in the 0.45 s before a line or near a soft word.
- Mix (`mix_final.py`: the skill's mix_soundtrack.py imported unedited, with the limiter at 0.76 and the steady duck key for
  lines 55-63): `--music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07
  --music-eq-dip 4` -> **-15.0 LUFS integrated, true peak -2.5 dBTP, sample peak -2.5 dBFS (no clipping), LRA 2.9**. Per
  word (`scratchpad/L032/s4/word_mask.py`, voice vs score + effects at the bus gain, 1-4 kHz): **0 of 1,247 words under 8
  dB**, 4 under 10 dB (lowest 8.9 dB, line 55 "he").
- Whisper medium.en (beam 5) on the final mix, line by line (`scratchpad/L032/s4/mix_check.py`: mix.m4a decoded to a 16 kHz
  wav, read with soundfile, the numpy array passed to faster_whisper; lines under 0.97 also on the bare voice): **mean 0.968;
  every line under 0.97 hears the same in the bare voice** (stage 1's phonetic list: Aiden, Botbazaar, Tambacantha, Nerota,
  Reliant, Azira, 22-lack, Kokoloban, Thirubhai, GEO, "10 core", license-era), except three Whisper spellings: 47 "tons"
  (voice "tonnes"), 65 "GEO" (voice "Jio"; line 70 is "Geoplatforms" in both), 72 "rubies" (voice "rupees"; line 30 is
  "rubies" in the bare voice too). No word masked (line 72's "rupees": the score is 30 dB under the voice there, no effect).

### Render and review
- `render_final.py` (film folder, started detached with `nohup setsid`): 30 chunks of 443-450 frames, a fixed cut at frame
  9,840 (328.0 s), 1920x1080, crf 16. **Chapters 1-5 (22 chunks, 0-328.0 s) were rendered first, while chapter 6 was being
  built** (`render_final.py 3 328.0`, 3,319 s): nothing of chapter 6 or the finale can change a frame before 328.3 s (the
  J6 hold keys hold x / y still, so the monotone spline's tangent there is 0; chapter 6's items start at L(64) − 0.6 at
  6A, outside the J6 view; the finale's fades start after E(81)). Then chapter 6 and the finale were copied in and the last 8
  chunks rendered (`render_final.py 2 - 328.0`, 1,424 s). **4,743 s (79 min) for the two runs.** The chunks were joined
  losslessly and `audio/mix.m4a` muxed in (stream copy) -> **`out/final.mp4`: 13,390 frames, 446.33 s (7:26.3), 1920x1080,
  30 fps, 1.83 GB**; the chunks were deleted (`out/final_chunks.json` keeps the plan; `render_final.py` re-renders a
  missing chunk).
- Reviewed on the render (sheets in `out/`): `review_sheet24.jpg` (24 frames 10.0 ... 436.0 s), `review_turns.jpg` (every
  turn: the U payoffs stamping, every J numeral, the U6 hold and the lift-off), `review_doubts.jpg` (18.1 s the thumbnail
  frame; 242.6 the push-in; 246.6 / 247.4 the crude payoff and the glide out; 259.95 / 262.6 line 52's chain; 293.6, 296.5,
  299.1 line 58's card, plain; 303.5 / 311.0 the two clippings; 321.5 the settlement; frame 0; the end screen at 431.5,
  437.6, 445.9). **Found and fixed after the render**: in 2E (stage 2) P02's credit left with the push-in on line 28, so the
  BSE photo passed without its credit in the glide to 2F (138.3-138.8 s; during the push-in only a sliver of it shows at the
  frame's left edge): a second credit note from E(28) − 0.35 (out of frame during the push-in) was added to ch02.py, chunk
  c009 (frames 4,025-4,472) re-rendered alone (479 s) and spliced into out/final.mp4 with the concat demuxer (out/final.mp4's
  first 4,025 frames cut exactly, the new chunk, then out/final.mp4 from its keyframe at 149.0667 s: 13,390 frames, no
  duplicate timestamps, every frame outside 134.17-149.07 s identical to before; `scratchpad/L032/s4/splice3.txt`).
  `checks.py ... 125 150 0.1`: 0 findings; rule4 27-29 unchanged. 5,222 s of rendering in all.
- End screen, measured (`scratchpad/L032/s4/endcheck.py`, the right 40 %, full height, every 0.5 s from 430.334 s): only
  the dark floor: the largest local edge 9.0 luminance levels (film grain), mean 9, max 33 (type would be 100+).
- Audio on `out/final.mp4`: -15.0 LUFS, -2.5 dBTP, no clipping; the voice ends at 438.88 s, the Sa chord -24 to -29 dB rms
  to 442 s, -34 dB by 443, -50 dB at 445, -86 dB over the last 0.3 s: a clean ending.
- Captions: `burn_captions_end.py` (the skill's highlighter style, imported unedited; chunks that start in the end screen
  are centred under the counter at 30 % and kept left of 58 %) -> **`out/final_captions.mp4`** (13,390 frames, 446.33 s, 1.41 GB; 824 s with 3 workers);
  `out/captions.srt` (190 cues; the names and ₹ figures as script.json's text: Dhirubhai, Reliance, Naroda, Ahmedabad,
  Vimal, Patalganga, Hazira, Jamnagar, Kokilaben, Mukesh, Anil, Jio, Chorwad, Aden, Bhat Bazar, Tamba Kantha, ₹11,75,919,
  ₹56.9 lakh ...). Checked on `out/review_captions.jpg` (12 frames incl. 431.8 / 436.5 s: the end captions centred under the counter; measured: the right 40 % of
  `final_captions.mp4` from 430.334 s holds no edge above 9.4 luminance levels, film grain).

### Thumbnail and pipeline
- Long films use no `thumb_cut`. Compared at 540 px wide (`scratchpad/L032/s4/thumb_cmp540.png`): (a) the hook frame on 1A
  and (b) a tighter 16:9 crop of the same frame. **Stage 1's `thumb_t` 18.79 s fell in the glide to 1B (motion blur, the
  portrait cut at the left edge)**, so the moment moved to **18.1 s**, inside 1A's last hold (sharp: every figure landed, no
  "?", both rings drawn, ≈ $124.0 BILLION lit). (b): the content (portrait, page, both figures) is wider than 16:9, so the
  tightest 16:9 crop that keeps all of it is only about 10 % bigger and cuts A MONTH; `tools/film_thumb.py` takes the frame as
  is for a long film. **Chosen: (a) at 18.1 s** — his face (the nail-art portrait, labelled NAIL ART: WAJID KHAN · CC0) and
  the two ringed figures, ₹150 A MONTH (pink) against ₹11,75,919 CRORE, read at phone size; the title's own words. Never
  chapter V, never a mourning cue.
- `python3 tools/film_spec.py films/L032_dhirubhai` -> `pipeline/specs/L032_dhirubhai.json`, `output/L032_dhirubhai.mp4`
  (re-encoded crf 21 from the captioned master: 930 MB, 446.33 s, 1920x1080, 16.7 Mb/s, 13,390 frames), `output/L032_dhirubhai_thumb.png` (1218 x 685, 1.63 MB < 2 MB: film_thumb.py shrank it; looked at full size and at 540 px), `output/L032_dhirubhai_chapters.txt`: **11 chapters, the
  first at 0:00, the shortest 19 s**: 0:00 Rs 150 a month vs Rs 11.76 lakh crore · 0:19 1977 vs today, on one scale · 0:50
  Aden, and a trading desk in Mumbai · 1:28 Trader becomes maker: Naroda and Vimal · 2:25 The 1977 IPO: 58,000 investors ·
  2:46 Debentures and the equity cult · 3:18 The chain: polyester to petrochemicals · 3:44 Jamnagar: crude oil · 4:37
  2002-2005: the handover (stage 4: was "his death and the handover"; plain and neutral) · 5:28 What came after: Jio and 50
  lakh shareholders · 6:26 What you can copy, and what you can't.
- The description as `pipeline/upload.py` `build_body(spec, chapters=<chapters.txt>, privacy="private",
  publish_at="2027-01-18T18:00:00Z")` builds it (the 11 chapters, the 3 photo credits with their licence links, the AI line,
  the subscribe line, 4 hashtags; `scratchpad/L032/s4/measure_desc.py`): **3,515 bytes** (under the 4,700 asked); the
  localized descriptions 3,850-4,151 bytes (hi the longest). Its first line is unchanged ("India's largest private sector
  company"); it keeps the sources with their dates, the past-results line and "For education only. Not financial advice.
  Not affiliated with Reliance Industries." The research files are untouched.

### Unsure (stage 4)
- Judged without playback: the effects and the score by measurement only (levels, the voice band per word, Whisper on the
  mix). The tanpura (additive partials with a moving formant), the santoor (Karplus-Strong) and the hand drum are new
  syntheses kept soft; whether they sound like a tanpura and a santoor is the owner's ear.
- True peak -2.5 dBTP (the brief asked about -1.5 to -2): the limiter is not reached at -15 LUFS with this voice, so the
  peak is the material's own; lower is safe.
- 6C's field: at the station zoom one swatch is about 5 px on a 1080p screen (the 1977 swatch is a ringed pink dot beside a
  1,144 px square), the way 1B's wide view shows its 1977 swatch; no push-in on it.
- The ladder sits on the bare counter below row 6 (not on the bolt) so the 44-column rung fits with its labels above;
  between 6B and 6C the camera dips off the bolt and back (as 1B's field lies off the bolt above row 1).
- Line 83's second halo goes round the shareholder ladder ("earning trust"), not the 16,799 field the brief suggested.
- `F.PAST_RESULTS` and `F.NOMINAL`'s second half are not typed while lines 68 / 73 say their words (rule 4): the slip
  re-words the first, and line 73 shows NOT ADJUSTED FOR INFLATION only.
- The U payoffs (all six, stage 1's design) finish stamping about 0.1 s before the camera leaves each U ticket; U6's payoff
  is readable for about half a second complete before the lift-off fades it.
- Whisper hears line 72's "rupees" as "rubies" in the mix (0.88) and "rupees" in the bare cut; line 30's "rupees" is
  "rubies" in the bare voice too: the voice's own p/b, not masking (no effect there; the score 30 dB under the voice).
- The 6B ledger's cover is a dark madder-brown cloth (a bahi-khata's natural colour, muted), the only non-neutral prop colour
  in chapter 6; its column rules are rani pink.

### Added in stage 4
- `chapters/ch06.py`, `chapters/finale.py` (with `_sound`), `make_sfx.py`, `make_score.py`, `mix_final.py`,
  `burn_captions_end.py`, `render_final.py` (`[workers] [upto_s|-] [from_s]`), `sfx_cues.json`, `sfx_cues_final.json`,
  `out/final_chunks.json`, `out/review_*.jpg`.
- `items.py`: `Stencil`, `Ledger`, `HangTicket`, `IssueField`, `LogRod`, `TicketCrowd`, `EndPlate`, `Halo`.
- `facts.py` STAGE 4 BLOCK (all asserted): 6A `AFTER_HEAD_S`, `FRESH_*`, `JIO_*`, `JAM_TODAY_*`, `JAM_CLAIM_*`; 6B
  `LEDGER_*`, `IPO_NOTE_ROWS`, `NOMINAL_ROWS`, `PAST_ROWS`; the ladder `FIG_2026`, `RUNG_2026`, `FIG_2026_S`,
  `HOLDERS_MULT_BIG` / `_SUB`, `LADDER_HEAD_S`; 6C `SW_JPL_N`, `JPL_GRID`, `ISSUE_HEAD_S`, `JPL_NAME_S`, `JPL_LISTED_S`,
  `JPL_SRC_S`, `JPL_SW_S`, `JPL_CALC_S`, `ISSUE77_S`, `REL_*`; 6D `MCAP_HEAD_S`, `MCAP_DATE_S`, `MCAP_MULT_BIG` / `_SUB`,
  `ROD_TICKS`, `ROD_END`, `ROD_HEAD_S`, `ROD_ENDS_S`; 6E `COPY_HEAD_S`, `LESSONS`, `BEGAN_S`, `SOURCE_S`; 6F `CANT_HEAD_S`,
  `LIMITS`, `LICENCE_SUB_S`, `DEBT_SUB_S`, `PROM_NUM_S`, `PROM_SUB_S`, `CANT_SRC_S`, `SURV_NOTE_S`, `SURV_LBL_S`; `PAYOFF[6]`
  (refined), `END_PLATE_S`, `CLOSE_ROWS`.

### Rebuild (stage 4's commands)
```bash
cd /home/user/money-channel
P=films/L032_dhirubhai; S=.claude/skills/cinematic-film/scripts
MIX="--music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4"
python3 $S/render.py --project $P --cues                       # sfx_cues.json (finale._sound builds the list)
python3 $P/make_score.py                                       # audio/score.wav
rm -f $P/audio/sfx.wav                                         # the first mix: voice + score only, for the guard's stem
python3 $P/mix_final.py --project $P $MIX --stems              # audio/mix_music.wav (the ducked score)
python3 $P/make_sfx.py                                         # audio/sfx.wav (+ the word guard -> sfx_cues_final.json)
python3 $P/mix_final.py --project $P $MIX                      # audio/mix.m4a
nohup setsid python3 $P/render_final.py 3 > render.log 2>&1 &   # the 30 chunks of out/final_chunks.json, resumable
ffmpeg -f concat -safe 0 -i $P/out/final_chunks/list.txt -i $P/audio/mix.m4a -map 0:v -map 1:a -c copy -shortest \
    -movflags +faststart $P/out/final.mp4                      # (or render_final.py's own join -> out/final_video.mp4)
python3 $P/burn_captions_end.py --project $P --video out/final.mp4 --audio audio/mix.m4a --style highlighter \
    --out out/final_captions.mp4 --workers 3
python3 $S/burn_captions.py --project $P --srt-only --out out/captions.srt
python3 tools/film_spec.py $P
```
(`tools/film_build.sh ... final` would drop this film's sounds, the score, the mix's steady duck key and the end-screen
caption placement, and its `fetch_commons.py credits` would overwrite credits.md.)


## Done (stage 1, 28 Dec 2026)

- `facts.py`: a header (the care rules, the honesty notes), the research file's docstring VERBATIM (every source tag
  [RIL-HIST] [RIL-FOUNDER] [RIL-BIO] [DHA-CIVIC] [DHA-WHARTON] [DHA-ET01] [DHA-AGM99] [DHA-AGM00] [DHA-AGM01] [DHA-EGM02]
  [RIL-EXPO] [RIL-TEXT] [RIL-PETCHEM] [RIL-REFINE] [RIL-POLY] [RIL-CAP] [RIL-SHP] [RIL-FY26] [RIL-Q2FY27] [RIL-AGM49]
  [DAIICT] [REU02] [VOA02] [REU05] [UPI05] [BT26] [BT26b] [PTI26] [EQM26] [VEN26] [BS12] [IT24] [MCD] [OPEN26] [OUT95]
  [CARAVAN] [FG500] [HURUN26] [JIO-139] [CAMPA] [WIKI] [COMMONS]), then **lines 181-614 of
  `pipeline/specs/L032_dhirubhai_research.py` copied VERBATIM between the ==== markers: THE MODEL BLOCK** (constants with
  their source comments, SHAREHOLDERS, DEBENTURE_CONVERSIONS, CHAIN, FY26, Q2FY27, JPL_IPO, MCAP, PRICE, IPO_1000_VALUE,
  the derived values, TRUE_SCALE, every assert, TITLE_IDEA / ALTERNATES, LATEST, TIME_SENSITIVE, LEFT_OUT, CARE, STORY,
  PHOTOS; checked equal line by line by `scratchpad/L032/facts/assemble_facts.py`). Below it the stage-1 FILM BLOCK (all
  asserted): formatters `ind` (Indian grouping: 11,75,919), `rs`, `cr`, `lkcr`, `lakh`, `usd_b`; dated source labels
  (`SRC_*`, `RECREATION`, `RECREATION_S`, `COMPUTED`, `NOMINAL`, `NOT_ADVICE`, `NOT_AFFILIATED`, `DISCLAIMER`,
  `PAST_RESULTS`, `RETURN_S`); the units (`UNIT_SALES`, `SW_FY26_N` = 16,799, `SW_GRID`, `UNIT_HOLDERS`, `HOLDER_UNITS`,
  `UNIT_ISSUE`, `SW_JPL`); every on-screen string of chapter 1 (`DESK_S`, `Q_DESK_LINES`, `REV_S` / `REV_CR_S` /
  `REV_USD_S` ("nearly twelve lakh crore" asserted), `SALES_1977_S` / `_NOTE`, `SW_FY26_S`, `SW_CALC`, `LOOP_S`, `BORN_S`,
  `CHORWAD_S`, `TEACHER_S`, `ADEN_S`, `ADEN_JOB_S`, `BHULESHWAR_S`, `RCC_S`, `TRADED_S`, `Q_MARKETS_LINES`, `CHAIN_ROLES`);
  chapters 2-6: every figure the voice says, asserted now so later stages only lay them out (`NARODA_S`, `Q_FIRST_STEP`,
  `WORLD_BANK_S`, `Q_BSE_LINES`; `IPO_RAISED_S` ₹2.82 CRORE, `AVG_S` ≈ ₹486 ("under five hundred"), `OVERSUB_S`,
  `AGE_IPO_S` 44, `MCAP_1977_S`, `DEB_SHARES_S` 9,44,08,145 ("more than nine crore"), `DEB_MULT_S` ≈ 16× ("nearly
  sixteen"), `AGM_S`; `CHAIN_S`, `JAMNAGAR_CAP_S`, `JAMNAGAR_COST_S`, `JAMNAGAR_SHARE_S`, `Q_FEEDSTOCK`, `HOLDERS_2000_S`;
  `SALES_GROWTH_S`, `HOLDERS_2002_S`, `DIED_S`, `SPLIT_S`, `Q_DREAM_PART`; `FRESH_S`, `JIO_S`, `STORES_S`,
  `JAMNAGAR_TODAY_S`, `IPO_1000_S` / `_NOTE`, `HOLDERS_NOW_S` / `_MULT_S` ≈ 87×, `JPL_GROSS_S` / `_MULT_S` ≈ 10,700×,
  `Q_EQUITY_CULT_2026`, `MCAP_S` ₹18.25 LAKH CRORE / `_NOTE` / `_USD_S` ≈ $196 BILLION / `_MULT_S` ≈ 1.8 LAKH ×, `DEBT_S`
  ₹3.85 LAKH CRORE, `PROMOTER_S` 50.44%); `CHAPTERS` (the J tickets and 1C's tickets), `PAYOFF` (the U tickets),
  `LEGEND`. `python3 films/L032_dhirubhai/facts.py` re-runs every assert. (The FILM BLOCK's source is
  `scratchpad/L032/facts/film_block.py`; the assembler rebuilt facts.py from the research file + it. Later stages add
  their blocks directly at the end of facts.py, above the `__main__` line, and never re-run the assembler.)
- `script.json`: 83 lines in 6 takes (= the 6 chapters; lines 82-83 are the finale, inside take 6), `text` / `spoken` /
  `hero` / `typed` / `gap_after`, and 27 `fact_notes` (no new research, care, tone, honesty, nominal, no advice, a source
  note per line group with tag, date and URL, the arithmetic, the chronology, the pronunciation test). Lint: **0
  warnings**; `beats.md` timed (7:26.6). Written by `scratchpad/L032/make_script.py` (text / spoken / gap; do NOT re-run),
  hero / typed by `scratchpad/L032/tools/heroes32.py` (asserts text / spoken / gap unchanged; lines 1-18 = what chapter 1
  builds, 19-83 = stage 1's PLAN marked "PLAN", refine them), fact_notes by `tools/notes32.py`.
  **Story** (forward only after the hook; years that would step back are not spoken): THE HOOK (1-9: the late 1950s,
  Dhirubhai Ambani's table and chair at ₹150 a month and his address "care of a telephone number" (his words, 16 Dec
  2000); FY2025-26 revenue nearly ₹12 lakh crore (≈ $124 billion); true scale: 1977's sales (≈ ₹70 crore) = one swatch,
  the latest year more than 16,000 swatches; "How did a trader at one table build what Reliance calls India's largest
  private sector company?" (stage 2: it said "conglomerate", re-voiced alone, see "Done (stage 2)"); the promise: the one idea, the small shareholders, what you can honestly copy, and
  what you can't; **OPEN LOOP**: by the end the yarn trader's company needed just one major raw material: which one? ->
  paid off at line 49) · I THE DESK (10-18: born 1932 in Chorwad, a school teacher's son; Aden at 17 (the Shell
  distributor); back in Mumbai, Bhuleshwar; Reliance Commercial Corporation, yarn and spices; Bhat Bazar and Tamba Kantha
  (his words); a trader earns only a cut -> "So he decided to become the maker.") · II TRADER BECOMES MAKER (19-29: Naroda
  1966, Reliance's "first step" of backward integration, defined; Vimal / Only Vimal; Reliance's retail-chain claim; the
  World Bank team 1975; money: VOA's line on lenders; "When I needed money ... I went to Bombay Stock Exchange"; 1977, to
  the public) · III THE EQUITY CULT (30-40: ₹2.82 crore from 58,000 investors (his words), under ₹500 each, 7× oversubscribed,
  aged 44, valued ₹10 crore, Reliance's "equity cult"; convertible debentures, defined: more than nine crore new shares
  in the 1980s, nearly 16× the shares of May 1977; open-ground meetings (numberless); "To win people's trust and to share
  wealth."; "a cloth maker depends on whoever sells it yarn. So he kept going: backwards.") · IV THE CHAIN (41-54:
  Patalganga 1982 polyester yarn; polyester comes from petrochemicals; Hazira 1991; delicensing the same year (the only
  politics); 1997 Reliance's "world's largest producer of polyester"; one link left; Jamnagar 27 million tonnes; **24 Jun
  1999: "The Reliance group's sole major feedstock will be crude oil." -> the answer (loop closed)**; ₹25,000 crore in
  under three years, over a quarter of India's capacity; "Yarn, cloth, polyester, petrochemicals, crude"; 22 lakh
  shareholders; his one-in-four claim) · V THE OTHER SIDE (55-63: April 2002, his last meeting: sales up more than 400
  times, over 35 lakh shareholders, his Aden dream (his words); **6 July 2002, died after a stroke, aged 69**; **the
  Reuters sentence and his reply**; **June 2005, Kokilaben's settlement: who got what**; "So what did that table and chair
  turn into?") · VI WHAT TO COPY (64-81: Reliance Fresh 2006, Jio 2016 (over 540 million), Reliance's Jamnagar
  superlative; Reliance's own ₹1,000 -> ₹56.9 lakh (31 Mar 2025); past results / no recommendation; over 50 lakh
  shareholders (≈ 87×); Jio Platforms' IPO (about ₹30,000 crore) and Mukesh Ambani's "equity cult" line; ₹18 lakh crore
  (2 Dec 2026), ≈ 1.8 lakh times, in rupees of each year; the three copyable lessons; the four limits (licence era,
  borrowed money ₹3.85 lakh crore, family control, survivorship bias)) · FINALE (82-83: "It began with a table and a
  chair, at ₹150 a month. Anyone can start there. Knowing the chain, and earning trust, is the part worth copying.").
  Cut from the researcher's STORY: the "Think Big" philosophy line (undated), the Wharton "thousand Dhirubhais" line (it
  reads as self-praise at the close), the 1986 stroke (would step back in time), Campa (its Short is 24 Jan), the store
  count in the voice (screen only if wanted), the Q2 FY27 revenue in the voice.
- **Voice: Chatterbox** (`films/_kit/voice.json`: exaggeration 0.5, cfg 0.5, temperature 0.7), lead 0.4 s, tail **7.453 s**
  (`meta.json`; set by `tools/set_tail32.py` so the end screen is exactly the last 16.0 s from `L(82) − 0.4` = 430.334 s
  since stage 2; stage 1: 430.579 s),
  one take per chapter (each line voiced on its own, seed 1000 x id + attempt, joined with 0.65 s pauses), chapter pauses
  **2.8 s** (`gap_after` of lines 18, 29, 40, 54, 63), line 81's `gap_after` **3.6 s** (the finale's lift-off), breathing
  gaps 0.5-1.2 s. Total **446.33 s (7:26.3)** since stage 2 (stage 1: 446.58 s), 1,249 spoken words.
  How it was built (all logged): pronunciation test first (`scratchpad/L032/name_test.py`, `names.txt`, `name_test.log`:
  small.en + medium.en beam 5): "Dhirubhai Ambani" plain is heard right (084's "Dheeroo-bhai" respelling not needed),
  Reliance, Aden ("Aiden" = the English AY-den), Bhuleshwar ("Bulishwar"), Bhat Bazar ("Bhat Bazaar"), Tamba Kantha
  ("Tomba Cantha"), Naroda ("Narodha"), Vimal, Patalganga ("Petal Ganga"), Hazira, Jamnagar, Kokilaben, Mukesh, Anil, Jio,
  debentures, lakh, crore, Chorwad: all right or phonetic matches. Then `tools/film_build.sh films/L032_dhirubhai voice`
  voiced all 83 lines in one run (10:33-11:13 UTC, `audio/chatterbox.log`, build log `scratchpad/L032/voice_build.log`):
  small.en, 2 lines below 0.85 (16 "Tambacanta": accepted; 44 "began **the licensing** industry" for "delicensing": the
  opposite meaning).
  Checks after the build: **medium.en, beam 5** on lines 1-19 and every doubtful line (40 lines,
  `audio/voice_check_medium.json`, `tools/medium_check.py`). Found and fixed: line 44 re-worded "That same year, India
  began scrapping industrial licences. Until then, new factories needed a government licence." (heard exactly but for
  the US spelling); line 2 "his address **with** care of" (medium) -> re-voiced: both models exact; line 23 "Reliant says
  **ZMall**" (both models) -> re-voiced: "Reliance says Vimal" (medium "Reliant says, Vimal": the two s sounds merge);
  line 36 "nine **quarry** new shares" -> re-voiced twice (the first try added a filler "a"): now "nine core new shares"
  (crore with a soft r, as line 73: accepted); line 66 "Reliance calls **Dominagar**" -> re-voiced: small "Jamnagar",
  medium "Jaumnagar"; line 70 "**Joe** Platforms" -> re-voiced: "GEO platforms" (= Jio, jee-oh). The six lines were
  re-voiced ALONE with the same voice settings (seed 1000 x id + 10 + attempt; line 36's second try + 20) and spliced into
  their takes between the 0.65 s pauses (`scratchpad/L032/tools/splice32.py`, logs `splice32.log`, `splice32b.log`), then
  `KEEP_TAKES=1 tools/film_build.sh ... voice` re-split them, `set_tail32.py` set the tail and `word_times.py` wrote
  `audio/words.json` (30 s). The first takes are in `scratchpad/L032/takes_v1/`. (The brief's `--only TAKE` route was not
  used: re-voicing five whole takes for six lines would have taken about 30 minutes; the splice is L030 / L031's method.)
  `split_takes` flags only line 18 (10.8 letters/s: "So he decided to become the maker." spoken slowly at the end of
  its take: no cut can be misplaced there). Remaining medium.en differences are spellings / Indian words heard by an
  English model, judged by sound and accepted: 1 "150 rupees", 9 / 49 "yarn traders company", 10 "schoolteacher", 11 / 57
  "Aiden", 15 "Butbazaar" (Bhat Bazar), 16 "Tambacantha", 19 "Nerota" (Naroda), 23 / 54 "Reliant" (s + s merge), 45
  "Azira" (Hazira, soft h; heard right at line 43), 53 "22-lack" (lakh), 61 "Kokolaben", 66 "Jaumnagar", 70 "GEO", 73 "10
  core" (crore), 78 "license-era".
  (Stage 2 re-voiced line 6 alone with the same splice: "company" for "conglomerate"; see "Done (stage 2)".)
  **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice`
  (except with `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move.
  (`hero` / `typed` may be edited; then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project
  films/L032_dhirubhai`.) md5 of the frozen files: `scratchpad/L032/voice_hash.txt` (stage 1), `scratchpad/L032/s2/voice_hash_s2.txt` (since stage 2: T01 changed).
- `meta.json`: title **How Dhirubhai Ambani Built Reliance From a Table and a Chair** (60 characters: the researcher's,
  kept: the searchable "How Dhirubhai Ambani Built Reliance" first, "a table and a chair" is his own phrase (16 Dec 2000),
  a curiosity gap the film pays off in its first 10 s and again in the finale; no clearly better one), description
  **2,298 bytes before photo credits and chapters** (summary with search phrases, never the criticism; notes on the
  figures: nominal, the swatch maths COMPUTED, Reliance's own ₹1,000 calculation, the market value AS OF 2 DEC 2026, the
  Jio Platforms figure, the return year, Reliance's superlatives, the recreations and the nail-art portrait; 5 short
  sources with dates; "Past results do not predict future returns. Nothing here is a recommendation to buy, sell or hold
  any security." and "For education only. Not financial advice. Not affiliated with Reliance Industries."; 5 hashtags);
  as `pipeline/upload.py` `build_body` builds it with the 3 photos and the 11 chapters: **3,534 bytes** (limit 5,000).
  Tags (16), localizations es / pt / hi / id / de / fr (titles 55-60 characters; Hindi in Devanagari with the names in
  Latin script), `sources` (6, with URLs), `disclaimer`, `care`, a thumbnail block (the real thumbnail is the hook frame:
  `thumb_t` = E(3) + 0.3 = 18.79 s proposed; stage 4 decides and LOOKS at the png; never the criticism), `pillar`
  **founder**, `currency` INR, `airs`, YouTube chapters as `{"title", "line"}`: Rs 150 a month vs Rs 11.76 lakh crore (1)
  · 1977 vs today, on one scale (4) · Aden, and a trading desk in Mumbai (10) · Trader becomes maker: Naroda and Vimal
  (19) · The 1977 IPO: 58,000 investors (30) · Debentures and the equity cult (35) · The chain: polyester to
  petrochemicals (41) · Jamnagar: crude oil (46) · 2002-2005: his death and the handover (55) · What came after: Jio and
  50 lakh shareholders (64) · What you can copy, and what you can't (74) (0:00, 0:19, 0:50, 1:28, 2:25, 2:46, 3:18, 3:44,
  4:37, 5:28, 6:26 since stage 2 (stage 1: 1:29 and 6:27); the shortest 19 s); `end_screen` {start 430.334, end 446.334,
  after line 81} since stage 2 (stage 1: 430.579-446.579). Generator:
  `scratchpad/L032/tools/make_meta32.py` (re-run after any timing change: it also measures the description).
- `photos.json` + `assets/`: 3 credited images REUSED from `assets/photos/` (graded `natural`): **P01** the nail-art
  portrait of Dhirubhai Ambani by Wajid Khan (an ARTWORK, CC0; built into 1A, labelled NAIL ART: WAJID KHAN · CC0),
  **P02** the BSE tower (Niyantha, CC BY 2.0; planned 2E), **P03** Dalal Street (Niyantha, CC BY 2.0; planned 3E). **No new
  photos**: Openverse and the Wikimedia Commons API both answered 429 (checked with curl; `tools/fetch_photo.py search`
  timed out on retries); nothing was downloaded into the repo. Recreations R0 (the world), R1 (the speech pages), R2 (the
  swatch field), R3 (the schematic map), R4 (the chits), R5 (the IN THIS FILM tickets). `credits.md` is a draft.
- `LAYOUT.md`: the look, the world, the materials per row, the accent, the unit, the type, the geometry, the stations per
  chapter (a plan for II-VI with the open loop and the callbacks and where each photo goes), the turns, the finale and
  the end screen, the photo table.
- `scene.py` (scaffold: the look, the board (`CounterBoard` with the props list), the caption mask, the U-ticket payoffs
  (`PaintMark` + `Flash`), the J numerals (`NumeralLit`), the turns, placeholders, the placeholder finale with the
  end-screen composition), `items.py` (this film's items; the docstring lists them; `ChainStrip` written and test-rendered
  for stages 2-4), `probe_ch.py` (contact sheet per chapter; `L032_PROJECT=<dir>` probes a scratch copy), `fonts/` (Teko
  SemiBold `cond`, Martel Bold `serif`, Rozha One `display`, Martel Regular `book`, Kalam `hand`; LICENSES.txt).
- **Chapter 1 complete**: `chapters/ch01.py`, lines 1-18. See below.

### What chapter 1 contains (`chapters/ch01.py`, row 1 (yarn), travelled RIGHT, stations 1A..1F at x = 0 ... 27,000)

- A (lines 1-3), **frame 0** (zoom 0.83 easing to 0.90): pinned to the yarn, left, P01 the nail-art portrait (NAIL ART:
  WAJID KHAN · CC0 under it); middle, his Civic Address page (RECREATION: CIVIC ADDRESS · 16 DEC 2000, `F.Q_DESK_LINES`
  set in Martel, grey rows, RECREATION · HIS WORDS ONLY) highlighted sentence by sentence as the voice reads ("table" ->
  the table-and-chair sentence, "hundred and fifty" -> "At Rs.150/- per month.", "care of" -> the address); right, THE
  DESK · MUMBAI, LATE 1950s / **₹150** (Rozha, rani pink) A MONTH (chalk-ringed on "hundred and fifty") against THE
  COMPANY · ONE YEAR (FY2025-26) / **₹11,75,919** CRORE (Rozha, ink; chalk-ringed on "twelve lakh"), ≈ $124.0 BILLION (lit
  on "hundred and twenty-four"), GROSS REVENUE · RELIANCE, 24 APR 2026: all on screen at t = 0. The black telephone on the
  counter shows at the frame's bottom left. `meta.json` `thumb_t` = 18.79 s (both figures ringed, the portrait) proposed.
- B (4-5), **the swatch field** on the bare counter above row 1: the camera drops to zoom 2.45 on the field's first place
  (a dashed slot): 1977 · ALL YEAR (lit) ≈ ₹70 CRORE (lands on "seventy crore"), ONE SWATCH = ₹70 CRORE OF SALES (ALL OF
  1977), RELIANCE'S FIGURE · HE SAID ₹67 CRORE (8 APR 2002); the rani-pink swatch drops on "swatch" (ring + ping). On
  "same scale" the close labels leave and the camera pulls back to zoom 0.236 while the field is laid row by row (board
  .sw_lit: 1 -> 16,799 by "sixteen thousand"): FY2025-26 / **16,799** (Rozha, pink, lands on "sixteen thousand") /
  SWATCHES / = ₹11,75,919 CRORE ÷ ₹70 CRORE · COMPUTED / NOT ADJUSTED FOR INFLATION / RUPEES OF EACH YEAR (pink) right of
  the field; left of it 1977 (Rozha, pink) / ONE SWATCH / = ₹70 CRORE with a pink leader to the first swatch, ringed. The
  field's top-right notch (129 full rows + 29) is the true 16,799.
- C (6-9) IN THIS FILM: six small thaan tickets (numeral in Rozha + title) laid out pale and lit with a pink edge as named:
  I on "trader", II and IV on "one idea", III on "small shareholders", VI on "honestly copy", V on "can't"; right, FROM A
  DESK AT ₹150 A MONTH / TO ₹11,75,919 CRORE IN A YEAR and **HOW?** (Rozha, pink, lit on "build"); below, the **OPEN
  LOOP**: a dashed 380 x 380 swatch slot that pulses on "raw material", "?" lands in it on "Which one", OPEN QUESTION / THE
  ONE RAW MATERIAL / ANSWERED IN CHAPTER IV. **Chapter IV (4D) must pay it off: the same dashed slot returns and is filled:
  CRUDE OIL (line 49).**
- D (10-12) a SCHEMATIC MAP chalked on the yarn (coasts of the Arabian Sea from rough coordinates, ARABIAN SEA in Kalam):
  the CHORWAD dot and BORN 28 DEC 1932 / CHORWAD, GUJARAT on "Chorwad", FATHER: SCHOOL TEACHER on "school teacher"; on
  "Aden" a dashed pink route draws to ADEN (ADEN · AT 17, A. BESSE & CO. / SHELL'S SOLE DISTRIBUTOR on "distributor");
  on "Mumbai" the route back to MUMBAI (BACK TO MUMBAI / 1957 OR 1958 · ACCOUNTS DIFFER in pink), BHULESHWAR, JAIHIND
  ESTATE on "Bhuleshwar".
- E (13-16) left, HIS FIRST COMPANY on a paper slip: RELIANCE / COMMERCIAL CORPORATION (Martel, two lines: rule 4) lit on
  its name; TRADED: a hank of yarn (YARN, on "yarn") and a jute sack of spices (SPICES, on "spices"); right, the Civic
  Address page (RECREATION) with `F.Q_MARKETS_LINES` highlighted as read and "Bhat Bazar" / "Tamba Kantha" underlined in
  pink chalk on their words (`underline()` in ch01).
- F (17-18) HOW A TRADER EARNS: three chits MAKER (MAKES THE GOODS) -> TRADER (HIM, IN THE 1950s) -> BUYER (BUYS THE
  GOODS) with GOODS arrows on "buys from"; TRADER lit (pink border) on "trader"; under them a grey price bar, THE PRICE THE
  BUYER PAYS (ILLUSTRATION), and A CUT (a thin pink sliver) on "cut". On "decided" the TRADER chit slides onto MAKER, ringed
  on "become", the pink tag NOW THE MAKER · NEXT: 1966 (held about a second before the turn); the pink arrow out right along the bolt at E(18) − 0.05; the
  station sinks back (Veil 0.30). Last key E(18) − 0.15.
- Then scene.py's turn: the payoff is stamped onto U1 at E(18) + 0.30 (I · THE DESK / A TABLE, A CHAIR, ₹150 A MONTH: A
  TRADER IN YARN / NEXT: MAKE WHAT HE USED TO BUY, the last line in rani pink), held, the camera follows the fold down to
  J2 (II · TRADER BECOMES MAKER · 1966-1977 · THE MILL AND THE BRAND), whose numeral is re-inked pink at L(19) − 0.30;
  chapter 2 lands on 2A (built in stage 2).
- Checked (final code, final timing): `out/contact_ch01.jpg` (frame 0 and a still per line), `out/strips_ch01.jpg`
  (A->B, the B pull-back, B->C, C->D, D->E, E->F: 8 frames each; F->U1->J2->2A: 12 frames: every glide shows the bolt's
  material and creases or the counter and the field; no empty frame beyond a 0.3 s pass over the teak on the way to the
  swatch), the 720p draft with voice `out/draft_ch01.mp4` (0-91.5 s) and frames pulled from it at the hit words
  (`out/draft_ch01_frames.jpg`). `tools/checks.py films/L032_dhirubhai 0 92 0.25` finds nothing (no text closer than 5 %
  to a side or 7 % to the top in a hold, nothing readable under the 74 % line, no text under 20 px caps at 1080p, no
  overlaps); `make_beats.py` 0 warnings; `rule4.py ... 1 18` finds only the narrator reading his words that are shown on
  their speech pages (lines 1, 2, 15, 16: allowed, the pages are the documents).
  Fixed after the passes: the yarn read as wood grain (re-made as plied threads), the suiting as mottled paper (a coarser
  herringbone), the shirting as ruled paper (a Bengal stripe); the swatch field read as graph paper (natural colours,
  jitter); the page header ran into THE DESK and the right pin covered it (shorter header, shorter pins); the ₹ was
  missing on ₹11,75,919; the ring of ₹150 touched the page; the 1E market labels collided (now chalk underlines on the
  page); the 1F price bar was invisible on the yarn (darker); "DISTRIBUTOR OF SHELL PRODUCTS" was typed and spoken (now
  SHELL'S SOLE DISTRIBUTOR); a ticket title WHAT YOU CAN COPY repeated line 7's words (now WHAT TO COPY); the close-up
  labels of 1B stayed small in the pull-back (they leave now) and 1A's content sat at the bottom edge of the wide shot
  (the wide shot is aimed higher: 1A falls under the caption mask); text under 20 px at frame 0 (zoom 0.83, bigger notes);
  the frame showed mostly empty teak before the swatch landed (a dashed slot and a lit label now).

## Done (stage 2, 28 Dec 2026)

### Line 6 re-voiced (job A, done first)

- Why: line 6 said "what Reliance calls India's largest private sector conglomerate"; Reliance's own wording (press-release
  boilerplate, factsheet) is "India's largest private sector company" (its annual report says "enterprise"); "conglomerate"
  had no dated Reliance page behind it. New `text` = `spoken`: **"How did a trader at one table build what Reliance calls
  India's largest private sector company?"** `gap_after` (0.8) and `id` unchanged; no other line's text / spoken / gap / id
  was touched (checked against stage 1's script.json, backup `scratchpad/L032/s2/backup_v1/`).
- Method: stage 1's single-line splice: `scratchpad/L032/tools/splice32.py 6` (same voice settings, seed 1000 x 6 + 10 +
  attempt; log `scratchpad/L032/s2/splice6.log`): **attempt 0 accepted (4.95 s; was 5.17 s); small.en (beam 1) and
  medium.en (beam 5) both heard the line exactly**; spliced into T01 between the 0.65 s pauses (29.84-35.01 s of the
  take). After the re-split: **medium.en on `audio/lines/seg06.wav`: 1.00, exact** (`audio/voice_check_medium.json` row
  6); small.en on that short clip hears "build **but** Reliance" (beam 1 and 5), but small.en is **exact** on the take
  audio (29.4-35.3 s of T01) and on the narration in context (25-41 s: lines 5-7); judged a clip-edge artefact of the
  small model, accepted (`audio/voice_check.json` row 6 = the splice's small.en check, exact).
- Then `KEEP_TAKES=1 tools/film_build.sh films/L032_dhirubhai voice` (re-split; `split_takes` flags only line 18, as in
  stage 1), `set_tail32.py` (tail stays **7.453 s**: L82 and E83 moved together), the voice step again, `word_times.py`
  (it re-measured every take and nudged words by 0.01-0.2 s on the SAME audio: stage 1's word times were put back for
  every line but 6, shifted with their line; line 6's words are the new measurement), `make_beats.py` (0 warnings).
  T02-T06 are byte-identical (md5 as in `scratchpad/L032/voice_hash.txt`); new md5s in `scratchpad/L032/s2/voice_hash_s2.txt`.
- New times: **line 6 30.306-35.121 s** (was -35.366); **lines 1-5 keep exactly their start / end and word times**;
  **lines 7-83 moved 0.245 s earlier** (start and end, ±0.001 s rounding; their word times shifted by the same amount);
  total **446.334 s (7:26.3)**; end screen **430.334-446.334** (exactly 16.0 s from `L(82) − 0.4`); YouTube chapters
  "Trader becomes maker" 1:28 and "What you can copy" 6:26 (were 1:29 / 6:27; the shortest is still 19 s). `meta.json`
  regenerated by `make_meta32.py` (its description template now says "company", as the owner's hand-fixed description
  already did): only `end_screen` changed (diffed); `thumb_t` 18.79 unchanged (lines 1-5 did not move). Chapter 1
  re-probed on the new timing: every land on its word (it reads `ctx.L` / `ctx.W`); the placeholders build end to end.
- Notes that said "conglomerate": script.json fact_notes (TONE, line 6) rewritten; STATE.md (tone rule, story, unsure);
  facts.py: the stage-2 block's first section (`LINE6_PHRASE`, `COMPANY_SRC`) supersedes the header's TONE line and
  `CONGLOMERATE_SRC` (the MODEL BLOCK and stage 1's FILM BLOCK are untouched). `meta.json`'s description was left as the
  owner fixed it.

### Chapters 2 and 3 (job B)

- `chapters/ch02.py` (row 2, suiting, travelled LEFT, 2A..2F at x = 27,000 ... 0) and `chapters/ch03.py` (row 3,
  shirting, RIGHT, 3A..3F at x = 0 ... 27,000); each module's docstring lists its stations.
- `facts.py` STAGE 2 BLOCK (below stage 1's FILM BLOCK; the MODEL BLOCK and stage 1's asserts untouched): every
  chapter-2/3 string, asserted; phrases that live only in the research docstring (copied verbatim into facts.py's
  docstring) asserted against it ("is also the first major retail chain in the country", "certified that the RIL
  textile plant was", "In 1977, the company went public.", "The issue is oversubscribed seven times", "market
  capitalisation of Rs. 10 crores in 1977", Q_FIRST_STEP, Q_WORLD_BANK, Q_VOA_FUNDING, Q_EQUITY_CULT_RIL). New figures,
  computed + asserted: `IPO_RAISED_FULL_S` ₹2,82,00,000, `CHALK_SUM_S`, `AVG_EACH_S` ≈ ₹486 EACH, `SW_SH_1977` 5.95 and
  `SW_SH_DEB` 94.41 swatches (ONE SWATCH = 10 LAKH SHARES), `DEB_MULT_BIG` ≈ 16×, `DEB_YEARS_S` 1980-88 (from the
  ledger's series), `AGE_LABEL_S` HIS AGE · COMPUTED, `CHAIN_S2` (the strip's links with the first year "1957 OR 1958" +
  ACCOUNTS DIFFER, asserted equal to `RETURN_S`), `AGM_S2` (both AGM accounts attributed with no journalist named: CARE;
  stage 1's `AGM_S` named one).
- New items in `items.py` (docstring "Added in stage 2"): `BoltTicket`, `BrassClip`, `MoneyPlate`, `Clipping` (+
  `SpeechPage._paper`), `FoldSlip`, `SwatchPile`, `PaperCrowd`, `TapeMeasure`; `ChainStrip` extended (a 4th NOTE line
  per link, `q_lit` for a pink breathing "?"; old calls draw as before). Chapter 1 is unchanged.
- `script.json` hero / typed of lines 19-40 rewritten to what is built (`scratchpad/L032/s2/tools/heroes_s2.py`, asserts
  text / spoken / gap unchanged); `make_beats.py` 0 warnings. `photos.json` recreations R6-R14
  (`scratchpad/L032/s2/tools/recreations_s2.py`); `credits.md` draft lists them and where P02 / P03 now appear.
- Photos: ONE more search attempt (Openverse and the Wikimedia Commons API, one request each, 28 Dec 2026 ~12:00 UTC):
  **both answered 429** (Openverse: "expected available in 7819 seconds"); not retried. No new photos; P02 and P03 used
  as planned.

### What chapter 2 contains (II · TRADER BECOMES MAKER, lines 19-29)

- A (19-21) HIS FIRST MILL: **1966** (Rozha, ???? before) lands on "nineteen sixty-six", NARODA / NEAR AHMEDABAD,
  GUJARAT (two strings: rule 4) on their words; middle, BACKWARD INTEGRATION: chits BOUGHT -> MADE (1F's chit style, MADE
  edged pink on "make", a short pink arrow); right, Reliance's biographical note (RECREATION · RELIANCE'S WORDS ONLY,
  header RELIANCE'S BIOGRAPHICAL NOTE · 2000-01): `F.Q_FIRST_STEP` highlighted from "first step" to "backward
  integration", "backward integration" chalk-underlined; along the bottom **THE CHAIN** (first appearance, `ChainStrip`
  3560 x 480, gap 100, `F.CHAIN_S2`): link 1 (1957 OR 1958 · YARN TRADING · MUMBAI · ACCOUNTS DIFFER) lit on arrival,
  link 2 (1966 · CLOTH · NARODA) revealed on "1966" and lit on "textile mill", links 3-5 pale "?"; on "raw material" a
  pink arrow runs under the strip into the "?" links, BACKWARD (pink) at its tail on "Backward".
- B (22-23) a printed BOLT TICKET (clipped corners, double rule, brass eyelet and cord; ILLUSTRATION · THE BRAND NAME IN
  PLAIN TYPE, NO LOGO): **VIMAL** printed on "Vimal", ONLY VIMAL on "Only Vimal", NARODA · AHMEDABAD; right, the pink
  tag RELIANCE'S CLAIM on "Reliance says", FIRST MAJOR / RETAIL CHAIN / IN THE COUNTRY (Teko 220, three strings) lit on
  "first major", "retail chain", "country's", chalk-underlined; RELIANCE, TEXTILES PAGE · RIL.COM.
- C (24) the pink tag RELIANCE'S ACCOUNT on "Reliance's account"; **1975** (Rozha 450) on "nineteen seventy-five", WORLD
  BANK TECHNICAL TEAM on "World Bank", CERTIFIED THE RIL TEXTILE PLANT; a tailor's tape measure unrolls along the cloth
  (a prop); right, a slip of the same note (RECREATION): "excellent by developed country standards." (book 104)
  highlighted on "excellent", a pink chalk tick on "standards"; on "excellent" the camera pushes in on the slip (zoom 1.4,
  every other text wholly out).
- D (25-26) THE MONEY QUESTION: an engraved brass plate **₹ ?** (no figure) whose "?" is inked pink on "a lot of it",
  HOW MUCH? (on "a lot of it") / FROM WHOM? (on "lenders"); right, Voice of America's clipping (`Clipping`, torn
  newsprint, dateline VOA · 7 JUL 2002, footer RECREATION · VOICE OF AMERICA'S WORDS (SIC)): `F.Q_VOA_FUNDING` exactly
  ("insitutions", sic) highlighted as read, "tiny clique" chalk-underlined on "tiny clique".
- E (27-28) P02 (brass bulldog clip) THE BSE TOWER TODAY · PHOTO: NIYANTHA · CC BY 2.0; right, the Civic Address page
  (CIVIC ADDRESS · 16 DEC 2000, RECREATION · HIS WORDS ONLY): `F.Q_BSE_LINES[0]` highlighted through line 27, "Bombay Stock
  Exchange" underlined on its words; line 28: the photo labels leave and the camera pushes in on the page (zoom 1.2)
  while `F.Q_BSE_LINES[1]` is highlighted from "generating" to "assets".
- F (29) the brass "₹ ?" plate small, a pink arrow on "public" to a plain card (a `BoltTicket` with no brand: **1977**
  lands on "nineteen seventy-seven", TO THE PUBLIC on "public", A PUBLIC ISSUE OF SHARES on "shares"); 1977: RELIANCE'S
  BIOGRAPHICAL NOTE · A PLAIN CARD, NOT A CERTIFICATE OR PROSPECTUS; the pink arrow out LEFT at E(29) − 0.05, Veil 0.30;
  then scene.py's turn: U2 stamped (stage 1's `PAYOFF[2]`, kept), the fold down to J3, III re-inked.

### What chapter 3 contains (III · THE EQUITY CULT, lines 30-40)

- A (30-31) his statement of 8 Apr 2002 (TO SHAREHOLDERS · 8 APR 2002, RECREATION · HIS WORDS ONLY; "his last" is NOT
  said: that is chapter V): `F.Q_IPO` highlighted as read, the "Rs. 2.82 crores" line on "two point eight two", the
  "58,000" line on "fifty-eight thousand"; right, THE FIRST ISSUE · 1977: **₹2.82** (Rozha, pink) CRORE lands on "two
  point eight two", **58,000** INVESTORS on "fifty-eight thousand"; on "under" the sum is chalked on the shirting (Kalam,
  dark tailor's chalk: ₹2,82,00,000 ÷ 58,000, underlined) and **≈ ₹486 EACH** (pink) lands on "five hundred", AN AVERAGE ·
  COMPUTED (rule 4: never ", ON AVERAGE" with it).
- B (32-34) **OVERSUBSCRIBED 7×** (?× before) lands on "seven": ONE SWATCH = ALL THE SHARES ON OFFER (pink), one pink
  swatch OFFERED, seven swatches (one size and pitch) ASKED FOR: ≈ 7× laid on "seven"; ILLUSTRATION OF THE MULTIPLE · NO
  BIDS FIGURE · RELIANCE, 'OUR HISTORY'; HIS AGE · COMPUTED **44** on "forty-four"; COMPANY VALUE · 1977 **₹10 CRORE** on
  "ten crore" (HIS WORDS · 8 APR 2002); right, Reliance's history page (RELIANCE · 'OUR HISTORY' · RIL.COM, RECREATION ·
  RELIANCE'S WORDS ONLY): "ushering the equity cult in India" (book 96) highlighted on "equity cult", chalk-underlined, the
  pink tag RELIANCE'S HISTORY on "history".
- C (35-37) CONVERTIBLE DEBENTURE on "convertible", = A LOAN THAT LATER TURNS INTO SHARES on "loans"; a plain folded slip
  (`FoldSlip`, ILLUSTRATION · A PLAIN SLIP, NOT A REAL DEBENTURE): A LOAN edged pink on "loans", unfolds on "turn into"
  to SHARES (pink, three small swatches); top right ONE SWATCH = 10 LAKH SHARES (pink, lit as line 36 starts), **≈ 16×**
  (Rozha 420, pink, ??× before) on "sixteen", A SHARE COUNT, NOT RUPEES · COMPUTED, RELIANCE, BUILD-UP OF EQUITY SHARE
  CAPITAL; bottom, one scale (swatch 80, pitch 96): MAY 1977 · 59,51,100 SHARES = ≈ 6 SWATCHES (5.95: the last one cut)
  laid as line 36 starts; CONVERSIONS, 1980-88: 94.4 swatches (24 x 4) laid from "conversions" to land on "nine crore"
  with 9,44,08,145 NEW SHARES and ≈ 94 SWATCHES; the May 1977 pile ringed on "May".
- D (38) THE 1980s · MEETINGS ON OPEN GROUND (ILLUSTRATION · NOT A HEADCOUNT): a chalked oval ground with a few cut-paper
  figures scattered on arrival fills with about 300 (back row to front) from "open grounds" to "thousands"; THE ACCOUNTS DIFFER ON THE YEAR AND THE CROWD lit on
  "thousands"; both accounts in small type (`F.AGM_S2`); no number in the voice.
- E (39) the Civic Address page (RECREATION · HIS WORDS ONLY): "Here, I developed the basic philosophy of my life." on
  "philosophy", "To win people's trust and to share wealth." from "win" to "wealth", "trust" chalk-underlined on "trust";
  right, P03 (brass clip) DALAL STREET TODAY · PHOTO: NIYANTHA · CC BY 2.0.
- F (40) THE CHAIN again (same size): links 1-2 lit; HE MAKES THIS (pink tag) over CLOTH on "cloth maker"; link 3's "?"
  inked pink and breathing on "whoever", BOUGHT FROM OTHERS (pink) and a hank of yarn over it on "yarn"; on "kept going"
  the pink arrow under the strip into the "?" links, NEXT: MAKE THE YARN TOO; the pink arrow out RIGHT on "backwards";
  Veil 0.30; then scene.py's turn: U3 stamped (stage 1's `PAYOFF[3]`, kept), the fold down to J4, IV re-inked, row 4's
  polyester (the ch4 placeholder).

### Checked (final code, final timing)

- `out/contact_ch02.jpg` and `out/contact_ch03.jpg` (a still per line + extras at the arrivals, the push-in and the
  piles), `out/strips_ch02.jpg` (the 1->2 turn, A->B ... E->F, the 2->3 turn) and `out/strips_ch03.jpg` (A->B ... E->F, the
  3->4 turn; a strip of the 3D fill after its last change): every glide shows the cloth, its creases and the counter strips; the turns stamp U1 / U2 / U3 and re-ink J2 /
  J3 / J4 cleanly (the pink triangle on the teak in the 3->4 turn is stage 1's tailor's-chalk prop). 1080p close-ups of
  2A, 3D and 3F. The 720p drafts with voice `out/draft_ch02.mp4` (85.5-146.0 s) and `out/draft_ch03.mp4` (142.0-199.5 s)
  with frames pulled at the hit words (`out/draft_ch02_frames.jpg`, `out/draft_ch03_frames.jpg`). Stage 1's
  `out/draft_ch01.mp4` (174 MB) was deleted for disk space (its frames sheet stays); render chunks and probe stills removed.
- `tools/checks.py films/L032_dhirubhai 86.8 199.8 0.1`: **0 findings** in the holds (with maxspeed 30, i.e. counting slow
  moves: only stage 1's U1 payoff in the turn and the ch4 placeholder line). `rule4.py ... 1 40`: only the narrator
  reading words shown on their documents (stage 1's 1, 2, 15, 16; stage 2's 24, 26, 27, 28, 30, 34, 39: the quote is on
  its page / slip / clipping, never typed as a caption). `make_beats.py`: 0 warnings. `python3 films/L032_dhirubhai/facts.py`:
  every assert passes.
- Fixed after the passes: 2A's BACKWARD label sat on the MADE chit (the arrow now runs under the strip); the underline
  helper failed on phrases that wrap (now draws one stroke per line); 2C's left block was small and the wide view
  half-empty (bigger 1975 / labels, a larger slip, the tape lower) and the push-in cut WORLD BANK TECHNICAL TEAM at the
  frame edge (zoom 1.4, aimed so it is wholly out); 2E's push-in cut the page header (zoom 1.2, aimed lower) and slid the
  photo labels out over the frame edge (they now leave as the push starts); 3A's chalk sum was laid out readable before
  "two point eight two" (now chalked on "under"); 3B's history quote wrapped as "... in / India" (narrower page, bigger
  type) and HIS AGE · COMPUTED ran into COMPANY VALUE (moved); 3B's 1 vs 7 swatches were small (bigger); 3C's ring of the
  May 1977 pile touched its labels (smaller); 3F's HE MAKES THIS tag ran into BOUGHT FROM OTHERS and the lower half was
  empty (re-spread, NEXT: MAKE THE YARN TOO under the arrow); rule 4: BY RELIANCE'S ACCOUNT (now RELIANCE'S ACCOUNT),
  the clipping's VOICE OF AMERICA dateline (now VOA · 7 JUL 2002, the full name in the footer); a source / COMPUTED label
  added to 1977 (2F) and to his age (3B).

### For stage 3 (and 4), from stage 2

- **Timing moved** (line 6): lines 7-83 are 0.245 s earlier than in stage 1's notes; ch4 starts at L(41) = 198.37 s.
  Everything reads `ctx.L` / `ctx.W`, so nothing to change; quote times from `beats.md`.
- **THE CHAIN**: always `ChainStrip(x, y, F.CHAIN_W, t_in, F.CHAIN_S2, reveal=[...], lit=[...], h=F.CHAIN_H,
  gap=F.CHAIN_GAP)` (3560 x 480, gap 100; the first ticket's year is "1957 OR 1958" with ACCOUNTS DIFFER as its 4th line;
  `q_lit=[...]` makes a "?" pink and breathing). In 2A and 3F links 1-2 are lit and 3-5 are "?"; 3F inked link 3's "?" pink
  (BOUGHT FROM OTHERS, NEXT: MAKE THE YARN TOO). IV reveals 3 (1982 POLYESTER YARN PATALGANGA), 4, 5 on their words and
  lights all five on line 52. At this size every product fits (CRUDE OIL REFINING shrinks to ≈ 75 Teko = 21 px caps at
  zoom 0.9). The device "a pink arrow under the strip pointing along it = backward, towards the raw material" (2A, 3F) can
  return.
- `PAYOFF[2]` and `PAYOFF[3]` are stage 1's, kept (U3 says THEN DEBENTURES: 9 CRORE+ NEW SHARES).
- Reusable: `MoneyPlate` ("₹ ?"), `SwatchPile` (one size and pitch, fractional last swatch), `PaperCrowd` (its figure
  drawing suits the planned shareholder ladder, ONE FIGURE = 58,000), `Clipping` (the Reuters sentence in 5D: torn
  newsprint, plain-type dateline), `BoltTicket` (any plain printed card), `BrassClip` (photos), `FoldSlip`.
- Rule 4 forced these wordings (keep the habit): NARODA / NEAR AHMEDABAD, GUJARAT as two strings; FIRST MAJOR / RETAIL
  CHAIN / IN THE COUNTRY as three; RELIANCE'S ACCOUNT (line 24 says "by Reliance's account"); ≈ ₹486 EACH + AN AVERAGE ·
  COMPUTED (line 31 says "each, on average"); the VOA clipping's dateline VOA · 7 JUL 2002 (line 26 says "Voice of
  America"). For 5D: the narrator says "Reuters' obituary reported": a dateline "REUTERS · 8 JUL 2002" is fine (one word).
- CARE: `F.AGM_S` (stage 1) names a journalist: use `F.AGM_S2`. Chapters II-III show nothing of chapter V.
- Sound (stage 4): item cues in place: `BoltTicket` pop (VIMAL), `MoneyPlate` pop ("?" inked), `FoldSlip` slide (the slip
  opens), `ChainStrip` pop per lit link, `SpeechPage` / `Clipping` pencil per highlight, `Tag` slide. Good fits: a paper
  rustle as the 3D crowd fills (soft, many small taps from "so big" to "thousands"), a tape measure's soft unroll (2C), a
  rubber stamp for the U tickets.
- Speed: the 720p drafts ran 2.2-3.0 frames/s a worker (1,815 frames in 275 s on 3 workers).

### Unsure (stage 2)

- Line 6: small.en hears "build **but** Reliance" on the short re-split clip only; on the take audio and in context
  (lines 5-7) small.en is exact, and medium.en is exact on the clip. Judged right.
- 2A is the densest station (the 1966 block, BOUGHT -> MADE, the bio page and the chain strip, for 11.8 s and three
  lines); it reads at 1080p, but the owner may find it busy (the chits could go if so: line 21 would rest on the strip's
  arrow alone).
- The brief asked for the attribution "VOICE OF AMERICA · 7 JUL 2002" and "BY RELIANCE'S ACCOUNT"; both repeat 3 spoken
  words while their lines play (rule 4), so the clipping's dateline is VOA · 7 JUL 2002 with "VOICE OF AMERICA'S WORDS
  (SIC)" in its footer, and the tag is RELIANCE'S ACCOUNT.
- 2C's CERTIFIED THE RIL TEXTILE PLANT paraphrases [RIL-BIO]'s "certified that the RIL textile plant was" (asserted).
- 2B's ticket prints NARODA · AHMEDABAD under the brand ([RIL-TEXT]: "From its plant at Naroda"); everything on it is plain
  type and it is labelled ILLUSTRATION.
- 3B uses ONE SWATCH = ALL THE SHARES ON OFFER for the 7× picture and 3C ONE SWATCH = 10 LAKH SHARES: two units in two
  stations, each stated on screen.
- 3D's AGM accounts: "A BIOGRAPHER'S BOOK, AS REPORTED" stands for the 1985 Cooperage account (the research's [MCD],
  SECOND); the name is left off (CARE).
- Photos: still only 3 (the one allowed retry answered 429 at both Openverse and Commons).

## Done (stage 3, 28 Dec 2026): chapters IV-V

- `chapters/ch04.py` (row 4, travelled LEFT, 4A..4F at x = 27,000 ... 0: 4A on the polyester filament, 4B on the brushed
  steel, 4C-4F on the pipe) and `chapters/ch05.py` (row 5, the pipe, travelled RIGHT, 5A..5F at x = 0 ... 27,000); each
  module's docstring lists its stations. Nothing was changed in ch01-ch03, scene.py, the kit, the voice or the timing
  (md5 of `audio/narration.m4a`, `timing.json`, `words.json` and the takes checked equal before and after).
- `facts.py` STAGE 3 BLOCK (above the "later stages" line; the MODEL BLOCK, stage 1's FILM BLOCK and the stage-2 block are
  untouched): every chapter-4/5 string, asserted. Quotes that the research file gives only in its docstring were added as
  constants and asserted word for word against the docstring copy: `Q_22LAKH` ("I attribute this success to the continued
  support of our 22 lakh strong family of Reliance shareholders.", [DHA-AGM00]), `Q_SHARE_2000` ("accounting for over 25%
  of the country's total refining capacity", [DHA-AGM00]), `Q_SALES_2002` ("Sales have grown by over 400 times from Rs. 67
  crores to Rs. 28,008 crores", [DHA-EGM02]); `Q_CHAIN_LINES`, `Q_DREAM_LINES` split existing quotes (joined == the
  original). New computed values: `FIG_2000` 37.93 and `FIG_2002` 60.34 figures (ONE FIGURE = 58,000), `RUNG_GEOM` (s 66,
  pitch 72 x 78, 2 rows: one scale for every rung), `POLY97_NOTE_S` ($2.5 BILLION HAZIRA COMPLEX, `usd_b`). `PAYOFF[4]` and
  `PAYOFF[5]` re-assigned (see below). `python3 films/L032_dhirubhai/facts.py`: every assert passes.
- New items in `items.py` (docstring "Added in stage 3"): `FilamentSpool`, `SteelPlate` (rows stamped on their words,
  "????" before), `GaugeDial` (unnumbered ticks; the needle is a picture), `CrudeDrop` (a drop that spreads into a pinked
  swatch of crude), `FigureRung` (+ `draw_figure`, PaperCrowd's figure), `PlainCard` (rows printed by a plain fade or lit
  from faint), `draw_table_chair` / `Pictogram`; `ChainStrip(dashed=[...])` (an unrevealed ticket as 1C's empty dashed
  slot; old calls draw as before); `poly_tex` RE-MADE (round glossy filaments with pearly streaks: the polyester read as
  white satin before) and a stronger specular band on the polyester row.
- `script.json` hero / typed of lines 41-63 rewritten to what is built (`scratchpad/L032/s3/tools/heroes_s3.py`, asserts
  text / spoken / gap / id unchanged; diffed against stage 2's copy: only lines 41-63's hero / typed changed);
  `make_beats.py`: 1 warning, line 58 ("6 JULY 2002" is typed and in the caption text: it is the date `F.DIED_S` the brief
  and the care rules ask for on the card; the voice says "the sixth of July, two thousand two", so `rule4.py`, which reads
  the spoken words, passes). `photos.json` recreations R15-R22 (`scratchpad/L032/s3/tools/recreations_s3.py`).
- Photos: none (none were planned; Openverse / Commons not tried again; nothing downloaded).

### What chapter 4 contains (IV · THE CHAIN, lines 41-54)

- A (41-42, the polyester filament) LINK 3 · YARN: MADE, NOT BOUGHT; **1982** (Rozha, pink, ???? before) on "nineteen
  eighty-two", PATALGANGA / MAHARASHTRA on "Patalganga", RELIANCE: SET UP 1980-82; a spool of shiny polyester filament
  lying on the filament bolt (its strand draws off on "polyester"), POLYESTER / FILAMENT YARN (two strings) on their words;
  along the bottom THE CHAIN (3560 x 480): link 3 (1982 · POLYESTER YARN · PATALGANGA) revealed on "1982", lit on
  "polyester"; line 42 as a picture: POLYESTER ↑ MADE FROM ↑ PETROCHEMICALS (an Arrow, lit word by word), then link 4's "?"
  inked pink on "next link" with NEXT: MAKE THEM TOO and a short pink arrow into it.
- B (43-45, brushed steel) a riveted steel NAMEPLATE stamped on the words: LINK 4 · **1991** ("????" engraved before) ·
  HAZIRA · GUJARAT · PETROCHEMICALS; RELIANCE: COMMISSIONED 1991; his statement of 15 Jun 2001 (27TH AGM, RECREATION):
  "the delicensing of industry, leading to the entry of new players" highlighted on "scrapping ... licences", "delicensing
  of industry" chalk-underlined, ALSO 1991 (pink) on "same year" (the only politics); RELIANCE'S CLAIM (tag) on "Reliance
  says", **1996-97** on "nineteen ninety-seven", WORLD'S LARGEST / PRODUCER OF / POLYESTER (three strings) lit on their
  words, $2.5 BILLION HAZIRA COMPLEX · RELIANCE, DUBAI EXPO PAGE.
- C (46-47, the pipe begins) THE CHAIN at the top: links 1-4 lit, link 5 an empty DASHED slot (1C's dash); a chalk arrow
  MADE FROM from the slot back to link 4 on "come from"; the slot's "?" inked pink and breathing on "One link", ONE LINK LEFT
  (tag); below, a pressure GAUGE fitted to the pipe (THE GAUGE: AN ILLUSTRATION; unnumbered ticks): JAMNAGAR / GUJARAT on
  "Jamnagar", the needle swings and **27** lands on "twenty-seven" with MILLION TONNES A YEAR; A REFINERY · RELIANCE
  PETROLEUM (plain type); HIS STATEMENTS · JUN 1999, JUN 2000.
- D (48-49) **THE PAYOFF of 1C's open question.** Left, his statement of 24 Jun 1999 (25TH AGM, RECREATION): only "The
  Reliance group's sole major feedstock will be crude oil." set (grey rows for the rest), highlighted as he is quoted,
  "crude oil" chalk-underlined; right, THE QUESTION FROM THE START over 1C's dashed slot (same 380 x 380, dash 34/22, colour
  and labels: OPEN QUESTION / THE ONE RAW MATERIAL / ANSWERED IN CHAPTER IV) with its pink "?". On "So that was the answer"
  the camera pushes in on the slot (zoom 1.30, the page wholly out of frame); on "crude oil" (W(49) ≈ 246.24 s) a drop of
  crude falls in and spreads into a glossy dark SWATCH (pinked edges, the film's unit shape), a pink chalk loop draws round
  the slot, ANSWERED (pink tag) replaces OPEN QUESTION, **CRUDE OIL** (Rozha) lands, HIS STATEMENT · 24 JUN 1999; the camera
  rests through the 0.9 s pause (held to E(49) + 0.3) before gliding on.
- E (50-52) his statement of 13 Jun 2000 (26TH AGM, RECREATION): `F.Q_JAMNAGAR` highlighted as read, "Rs. 25,000 crore" and
  "less than 36 months" chalk-underlined; JAMNAGAR · 2000: **₹25,000** CRORE on "twenty-five thousand", LESS THAN 36 MONTHS
  ("LESS THAN ?? MONTHS" before; HIS WORDS) on "under", **OVER 25%** on "quarter" with OF THE COUNTRY'S TOTAL / REFINING
  CAPACITY (his exact words, `Q_SHARE_2000`; rule 4 forbade "of India's refining capacity") and HIS CLAIM · 13 JUN 2000
  (tag); along the bottom THE CHAIN complete, every link revealed pale on arrival, each lit on its word in line 52 (Yarn
  257.39, cloth 257.68, polyester 258.51, petrochemicals 259.33, crude 259.86 s), then the pink arrow along it on "used to
  buy".
- F (53-54) THE SHAREHOLDER LADDER, ONE FIGURE = 58,000 SHAREHOLDERS (pink, said on screen; `F.RUNG_GEOM`): 1977 · 58,000 =
  1 figure; a faint rule; JUN 2000 = 37.9 figures filled from "credited" to land with **22 LAKH** on "twenty-two lakh" (≈ 37.9
  FIGURES = 22,00,000 ÷ 58,000 · COMPUTED); right, his 13 Jun 2000 page with his phrase (`Q_22LAKH`) highlighted, "22 lakh
  strong family" underlined; at L(54) his 15 Jun 2001 page (27TH AGM) is laid over it (the first page's type, pins and
  underline leave) with `F.Q_ONE_IN_FOUR` highlighted, HIS CLAIM · 15 JUN 2001 (tag); bottom left four large paper figures,
  the fourth inked pink and **1 IN 4** landing on "one in every four" (ILLUSTRATION OF HIS CLAIM); the pink arrow out LEFT at
  E(54) − 0.05, Veil 0.30; then scene.py's turn: U4 stamped (stage 3's `PAYOFF[4]`: IV · THE CHAIN / FIVE LINKS: FROM YARN
  BACK TO CRUDE / ONE MAJOR RAW MATERIAL: CRUDE OIL), the fold down to J5, V re-inked.
- The row's material joins show in the glides: the crimped ferrule (polyester -> steel) in the 4A -> 4B glide, the flange
  (steel -> pipe) in the 4B -> 4C glide, flanges with bolts between every pipe station.

### What chapter 5 contains (V · THE OTHER SIDE, lines 55-63; the CARE lines 58-62)

- A (55-56) APRIL 2002 · HIS LAST STATEMENT (rule 4: never "his last shareholders' meeting"); his 8 Apr 2002 page (TO
  SHAREHOLDERS · 8 APR 2002, as 3A; RECREATION) with `Q_SALES_2002` highlighted, "over 400 times" underlined; **OVER 400×**
  (Rozha, pink) on "four hundred" with ₹67 CRORE TO ₹28,008 CRORE (HIS WORDS · 8 APR 2002) and NOT ADJUSTED FOR INFLATION ·
  RUPEES OF EACH YEAR (pink); below, the ladder on 4F's scale (same figure size and pitch, faint rules between the rungs):
  1977 = 1 (ONE FIGURE = 58,000 SHAREHOLDERS beside it), JUN 2000 = 37.9 (22 LAKH), APR 2002 = 60.3 figures filled from
  "merged" to land with **OVER 35 LAKH** on "thirty-five"; ≈ 60.3 FIGURES · COMPUTED; AFTER THE MERGER WITH RELIANCE
  PETROLEUM (rule 4: never "the merged company").
- B (57) 1D's schematic chalk map returns small (SCHEMATIC MAP · AS IN CHAPTER I): ADEN · AT 17 lit and its pink dot pinged
  on "Aden", the route back to MUMBAI drawn on "coming back"; the same statement's page: "At that time, far away from my
  native shores in Gujarat," set (not highlighted) and "I had a dream ... global energy giant." (`Q_DREAM_PART`) highlighted
  as he is quoted.
- **C (58) his death, by the care rules**: ONE plain printed card (paper, one thin printed rule) on a calm stretch of pipe,
  laid out before the camera arrives, its small source line printed (RELIANCE · REUTERS · VOA, JULY 2002); its rows printed
  by a plain 0.5 s fade on their words: 6 JULY 2002 (Martel) on "sixth of July", DIED on "died", AGED 69 on "aged". Ink and
  grey only: no pink, no portrait, no candle, no black band, no veil, dimming or change of light (strength 0.24 as its
  neighbours), no movement on the station (no item moves; the camera arrives as the line starts, L(58) + 0.1, and RESTS on
  two identical keys until E(58) + 0.3, then glides on normally), no sound cue (every item sfx=False).
- **D (59-60) the criticism, by the care rules**: left, a plain torn clipping, REUTERS · 8 JUL 2002 (RECREATION · REUTERS'
  WORDS ONLY) with exactly `F.Q_REUTERS_2002`; right, HIS REPLY (lit on "dismissed"; rule 4: never "HE DISMISSED THE
  CRITICISM") over a second plain clipping, REUTERS / VOA · JUL 2002 (RECREATION · HIS WORDS, AS QUOTED) with exactly
  `F.Q_CONTROVERSY`. Both laid out on arrival in the same type size; no highlighter, no underline, no stamp, no pink, no
  names, no list, no headline or masthead; only the light moves from one to the other.
- **E (61-62) the settlement, by the care rules**: THE SETTLEMENT; **JUNE 2005** (Rozha, ink; grey "????" before, no pop, no
  pink) on "June"; ANNOUNCED BY THEIR MOTHER / KOKILABEN AMBANI (two strings: rule 4) on "mother" / "Kokilaben"; REUTERS ·
  UPI · 18 JUN 2005; two plain cards side by side, the same size and style, no arrows between them, no portraits, no pink:
  MUKESH · RELIANCE INDUSTRIES · IPCL (INDIAN PETROCHEMICALS CORP) and ANIL · RELIANCE INFOCOMM (TELECOM) · RELIANCE ENERGY
  (POWER) · RELIANCE CAPITAL (FINANCE), each row lit from faint on its word. Nothing after 2005. (`F.Q_KOKILABEN` was not used.)
- F (63) 1A's desk returns small on a plain card: THE DESK · MUMBAI, LATE 1950s, a line pictogram of a table and a chair
  (ringed in pink chalk on "table"), ₹150 A MONTH (pink); a pink arrow to a plain card whose "?" is inked pink on "turn into"
  (AFTER 2005, chapter VI's ticket sub); the pink arrow out RIGHT at E(63) − 0.05, Veil 0.30; then scene.py's turn: U5
  stamped (stage 3's neutral `PAYOFF[5]`: V · THE OTHER SIDE / 58,000 TO OVER 35 LAKH SHAREHOLDERS / 1977-2002 · NEXT: WHAT
  IT TURNED INTO: no death date stamped with a flash, no criticism, no split), the fold down to J6, VI re-inked, the ch6
  placeholder.
- Past tense for him throughout; no rival, official, politician or journalist is named in chapters IV-V.

### Checked (stage 3, final code, final timing)

- `out/contact_ch04.jpg` (a still per line + 199.1 the arrival, 242.8 the push-in, 246.6 / 247.05 the crude fill, 259.6 the
  chain lighting) and `out/contact_ch05.jpg` (a still per line + 293.5 the arrival at 5C, 296.0 on the card, 325.4),
  `out/strips_ch04.jpg` (the 3->4 turn and every glide of IV, the 4D push-in, the payoff, the 4->5 turn) and
  `out/strips_ch05.jpg` (every glide of V, the arrival at 5C, its rest and the glide out, the 5->6 turn); 1080p / 720p
  close-ups of 4A (the filament reads as round shiny strands, the spool as a spool), the 4D payoff before / after the fill,
  4B, 4C, 4E, 4F, 5A-5F. The 720p drafts with voice `out/draft_ch04.mp4` (196.0-277.6 s: the 3->4 turn to the 4->5 turn) and
  `out/draft_ch05.mp4` (275.0-330.0 s: the 4->5 turn to the 5->6 turn), with frames pulled at the hit words
  (`out/draft_ch04_frames.jpg`, `out/draft_ch05_frames.jpg`): every land on its word (1982, polyester, 1991, 1996-97, 27,
  the crude drop at 246.4 s, ₹25,000, OVER 25%, each chain link, 22 LAKH, 1 IN 4, OVER 400×, OVER 35 LAKH, JUNE 2005, the
  "?" on "turn into"); the turns 3->4, 4->5, 5->6 stamp U3 / U4 / U5 and re-ink J4 / J5 / J6 cleanly.
- `checks.py films/L032_dhirubhai 196 330 0.2`: **0 findings** (and 0 over 0-330); with maxspeed 30 only stage 4's ch6
  placeholder line. `rule4.py ... 41 63`: only the narrator reading words shown on their pages / clippings (48, 53, 54, 57,
  59, 60: the quote is on its document, never typed as a caption). `make_beats.py`: the one line-58 warning above.
- Fixed after the passes: pages too short for their quotes (a `page_h` helper now sizes every page to its lines); the 1999
  page set only the sentence he is quoted on (both sentences needed 9 lines); the spool read as a white roller (dark flanges,
  visible winding); 4C's notes ran into JAMNAGAR / GUJARAT and RELIANCE PETROLEUM; 4F's underline and pins stayed on top of
  the 2001 page; ALSO 1991 sat on the claim block (now beside the page); the crude fill was a rounded black tile (now a
  pinked swatch) and ANSWERED repeated ANSWERED IN CHAPTER IV (that label leaves at the fill); the ping rings crossed CRUDE
  OIL (smaller); 5A's rungs ran together (rules between rungs, tighter rows); 5B's ADEN · AT 17 sat on the route; 5F's ring
  hid under its card; U4's stage-1 line and the first U5 line were 17 px caps on the ticket (shorter lines).

### For stage 4, from stage 3

- **Chapter VI (lines 64-81, row 6, the pipe, travelled LEFT: 6A at x = 27,000 ... 6F at x = 0)**: Reliance Fresh (Nov 2006,
  `F.FRESH_S`), Jio (2016; `F.JIO_S` over 542 million, 30 Sep 2026; one line), Jamnagar today (`F.JAMNAGAR_TODAY_S` 1.4
  million barrels a day, RELIANCE CALLS IT ...: Reliance's superlative), the ₹1,000-in-1977 result (`F.IPO_1000_S`,
  RELIANCE'S OWN CALCULATION · 31 MAR 2025 · INCL. JIO FINANCIAL SERVICES SHARES, with `F.PAST_RESULTS`), the shareholder
  ladder completed (SEP 2026 = 87.5 figures, `F.HOLDER_UNITS["30 Sep 2026"]`, 50,72,457, ≈ 87×): **use `F.RUNG_GEOM`** (s 66,
  pitch 72 x 78, 2 rows; 87.5 figures = 44 columns ≈ 3,170 px: it fits a station only without a label column, so put the
  labels above the rungs or use 3 rows for ALL rungs shown in VI and say so), the Jio Platforms IPO (`F.JPL_GROSS_S`, ONE
  SWATCH = THE WHOLE 1977 ISSUE, `F.SW_JPL`), the equity cult today (`F.Q_EQUITY_CULT_2026`, Reliance's release), the market
  value (`F.MCAP_S`, `F.MCAP_NOTE`, `F.MCAP_MULT_S` with `F.NOMINAL`), what to copy (6E) and what not to (6F, `F.DEBT_S`,
  `F.PROMOTER_S`, the licence era named only as a limit, no allegation repeated), `F.DISCLAIMER`. The chain strip (3560 x
  480, `F.CHAIN_S2`) may return in 6E fully lit (4E lights all five).
- The finale and the 16,799-swatch callback, the end screen (`meta.json` `end_screen`, right 40 % empty from 430.334 s),
  as LAYOUT.md plans; 5F already echoes 1A's ₹150 desk card (THE DESK · MUMBAI, LATE 1950s, pictogram, ₹150 A MONTH) at
  (27,000 − 820, 11,600 − 160): the finale may reuse `items.PlainCard` + `items.Pictogram` for line 82.
- **Sound (CARE): NO sound effect at all on line 58 (293.27-299.22 s) and keep the score calm and level, with no swell or
  dip, under lines 58-62 (293.3-322.6 s).** The 5C items are sfx=False; but the engine adds an automatic whoosh on fast
  camera moves: REMOVE or make very soft the glide whooshes into and out of 5C (≈ 292.2-293.4 s and ≈ 299.5-300.8 s), and keep
  the glides of 5D / 5E soft. The 5D clippings and 5E cards make no cue by themselves.
- Good cues elsewhere: line 49's payoff (the crude drop lands ≈ W(49, "crude oil") + 0.17 ≈ 246.4 s: a soft low drop / thud
  and a short shimmer as the pink loop draws, then silence for the 0.9 s pause); the push-in on "So that was the answer"
  (242.1-242.9 s: a soft riser, no whoosh); line 52's chain: one soft pop per link as it lights (`ChainStrip` cues them at
  257.36, 257.65, 258.48, 259.30, 259.83 s) and a slide as the arrow runs (262.35 s); the 4B plate stamps (`SteelPlate` cues
  "stamp" at 1991 / HAZIRA / GUJARAT / PETROCHEMICALS: thin them to one or two); the 4C gauge "tick" as the needle swings;
  `CrudeDrop` "pop"; the turns' stamps (U4 / U5) as before; a refinery hum far off from 4C on.
- The full render, captions (the caption band is kept empty in IV-V), the thumbnail (still the hook frame), `credits.md`
  (a draft: stage 3 added R15-R22 to it and to photos.json) and the pipeline files (`tools/film_spec.py`).
- Stage 3's scratch: `scratchpad/L032/s3/` (`tools/heroes_s3.py` = hero / typed of lines 41-63, `tools/recreations_s3.py` =
  R15-R22, `*_stage2.*` = stage 2's items / facts / script / STATE / photos, `voice_md5_before.txt`, `polytest.py`).

### Unsure (stage 3)

- Line 58: `make_beats.py` flags "6 JULY 2002" (typed and in the caption text); kept because the brief and the care rules
  ask for `F.DIED_S` on the card and the voice says it differently ("the sixth of July, two thousand two"). The card's
  rows appear by a plain fade on their words (the date on "sixth", DIED on "died", AGED 69 on "aged"); the brief's "no
  movement" is read as: nothing moves and the camera rests (a plain fade of type is not motion). The owner may prefer all
  rows printed at once on arrival.
- Line 58's card says DIED · 6 JULY 2002 · AGED 69 and RELIANCE · REUTERS · VOA, JULY 2002 (the sources of the date and
  age); the stroke is not typed (the voice says it).
- 5D shows no highlight at all (the care rule allowed "a neutral grey underline at most"); the light alone leads from the
  Reuters sentence to his reply. HIS REPLY replaces the brief's "HE DISMISSED THE CRITICISM" (rule 4: line 60 says
  "dismissed the criticism").
- 5E: `F.Q_KOKILABEN` was not used (optional, partial, and "the issues between my two sons" could read as a dispute).
- The polyester row and the spool were re-made to read as filament (1080p checked: round shiny strands); the owner may
  still find the polyester close to a silk / satin look from far away (in the glides).
- 4B's claim is split WORLD'S LARGEST / PRODUCER OF / POLYESTER (rule 4), as stage 2 split the Vimal claim; the year shows
  1996-97 (Reliance's "Between 1996 - 97") while the voice says "By 1997".
- 4E's OVER 25% sits with his exact words OF THE COUNTRY'S TOTAL / REFINING CAPACITY (a typed quote of his, not read by the
  narrator) because rule 4 forbade the planned "OVER 25% OF INDIA'S REFINING CAPACITY" while line 51 plays.
- 4C's gauge is an illustration (unnumbered ticks, labelled); the needle's swing is a picture, the 27 lands at once.
- The 1999 page sets only "The Reliance group's sole major feedstock will be crude oil." (both sentences of
  `Q_CHAIN_PAYOFF` needed nine lines; `Q_CHAIN_LINES` is in facts.py if stage 4 wants the chain sentence in VI).
- `PAYOFF[4]` / `PAYOFF[5]` were re-assigned in the stage-3 block (U4: FIVE LINKS: FROM YARN BACK TO CRUDE; U5: 58,000 TO
  OVER 35 LAKH SHAREHOLDERS · 1977-2002 · NEXT: WHAT IT TURNED INTO) because stage 1's U4 line and a first U5 line read at 17
  px caps, and U5 had to stay neutral (no death date stamped with a pink flash and a shake).

## What stages 2-4 must know

- Keys: first `L(first) + 0.45 .. 0.55`, last `E(last) − 0.15`; arrive on a station about 0.45 s after its first line
  starts; the glide between two stations is 5,400 px (about 1.0-1.3 s: the bolt's material, its creases / flanges and the
  props on the counter strips slide past); holds drift zoom × 1.0 -> 1.02 and 4-14 px, the light (`light=`) walking to
  each line's hero, `strength` 0.20-0.26. Push-ins on a page: zoom 1.2-1.4, aimed so every text is wholly in or out.
- **Rows go DOWN** (y = (ch − 1) × 2900). **Even chapters travel LEFT** (station A at x = 27,000; the arrow out points
  left); odd ones right. The J ticket sits 5,400 px from station A: station A is not in the J hold, so it may be laid
  out at `L(first) − 0.6`.
- **No station may arrive half-empty**: ch1 lays every station out on arrival (faint `LitTxt`, pale tickets, `Land(...,
  spin_from=...)` "?" figures, a dashed slot) and lights things on their words.
- Lines are quick (Chatterbox reads about 3 words a second): most stations have 6-15 s.
- **One scale per comparison; the swatch is the unit; say the unit on every station that counts with swatches.** Facts
  land at once (`add(ctx.Land(...))`), never roll. **Rani pink = the key figure / the marks; nothing else is coloured.**
- **Callbacks set up in ch1**: (a) **1C's OPEN LOOP** "THE ONE RAW MATERIAL · ANSWERED IN CHAPTER IV" (a dashed 380 x 380
  swatch slot with "?") -> **4D pays it off** on line 49 ("crude oil"): re-create the same dashed slot and fill it
  (CRUDE OIL), right after his 24 Jun 1999 sentence (line 48) is highlighted on its page; (b) **1C's six chapter
  tickets** -> each chapter's J ticket (same titles: `facts.CHAPTERS`); (c) **1A's ₹150 A MONTH** -> 5F (line 63, "what
  did that table and chair turn into?") and the finale (line 82 repeats line 1's words); (d) **1B's swatch unit** ->
  III (shares, oversubscription) and VI (the 1977 issue vs Jio Platforms' issue); (e) **1D's map (Aden)** -> 5B (line
  57, his Aden dream); (f) **1E's Civic Address page** -> 2E (the BSE sentences) and 3E (trust and wealth) are on the
  SAME speech of 16 Dec 2000: re-use the page header `HIS SPEECH · CIVIC ADDRESS · 16 DEC 2000`; (g) **1F's MAKER /
  TRADER chits** -> 2A (the maker, 1966).
- **THE CHAIN strip** (`items.ChainStrip`, built in stage 2: 2A and 3F): five linked tickets from `F.CHAIN_S2` (the first
  ticket: 1957 OR 1958 · YARN TRADING · MUMBAI · ACCOUNTS DIFFER); 2A shows links 1-2 lit, 3-5 "?"; 3F inks link 3's "?"
  pink; IV reveals 3, 4, 5 on their words (4A, 4B, 4C) and lights all five on line 52; VI's lesson (6E) may echo it. Its
  size is the same everywhere: **3560 x 480, gap 100** (`F.CHAIN_W`, `F.CHAIN_H`, `F.CHAIN_GAP`; stage 1 had suggested
  3,400 x 360, whose place line was under 20 px).
- **The bolt's materials change at fixed places** (`items.material`): row 4 is polyester at station A (x > 24,300), steel
  at B (18,900-24,300), pipe from C (x < 18,900). On steel and pipe the `DIMTXT` laid-out colour is too faint: pass
  `dim_rgb=(150, 156, 152)`; MUTE notes still read. The pipe is shaded darker at its edges: keep type inside y ± 760.
- **Care rules** (top of this file) for lines 58-62 and everywhere: plain type at 58, one attributed sentence and his
  reply at 59-60, one dated fact at 61-62.
- Sizes that read in 16:9 (world px at the station zoom 0.90; Teko caps 0.62 em, Martel 0.76, Rozha 0.56): headers
  96-120; labels 110-150; hero figures Rozha 280-520; notes 84-96 (84 is the floor); page text (book) 64-70, page
  headers 62; tickets 196 high with 112 type; chits 900 x 480 with Martel 150.
- Photos: `engine.Print(border=0.035, pin=False, sfx=False)` + `items.Pins` on the bolt, a short credit under or beside
  it (84). No logo drawn; companies in plain type. P02 (BSE tower) is planned for 2E, P03 (Dalal Street) for 3E: both are
  MODERN photos: say TODAY on the label.
- The CounterBoard is drawn LIVE close up and from one cached image far away; the swatch field is live when fewer than
  ~5,000 swatches are in view. `board.sw_lit` is set by ch01 (all 16,799 laid from W(5, "sixteen thousand")).
- Sound (stage 4): items cue their own sounds (`PaintMark` / `Flash` stamp = the ticket stamped, `NumeralLit` pop,
  `Ticket` pop, `SpeechPage` pencil for highlights, `Ping` pop). Good fits for this world: cloth being unrolled and
  smoothed under glides (a soft swish), the snip of tailor's shears, a chalk stroke for rings and underlines, a rubber
  stamp for the U tickets, a soft telephone ring once at 1A (line 2, "care of a telephone number": optional, under the
  words' guard), the hum of a refinery far off from IV on; a mill / market ambience low; no cue at line 58.
- The end screen: `meta.json` `end_screen` {start, end, after line 81}; the placeholder finale already parks the whole
  counter 6-54 % across, above the captions (the right 40 % is the dark shop floor).

## Unsure (stage 1)

- The look: a top-down teak counter with one bolt that turns from yarn into suiting, shirting, polyester, steel and a
  pipe is new for the channel and carries the film's one idea; rows 1-3 are cloth (like L031's cloth panels and L026's
  quilt, but laid flat as one continuous bolt, seen from above, and changing material), so the owner may want to look at
  frame 0 and the 1B pull-back.
- Photos: only 3 (the brief asked for about 4-7): Openverse and the Wikimedia Commons API answered 429 all day; no new
  photo could be searched. P01 is an ARTWORK (nail art), labelled so; P02 / P03 are modern Mumbai photos (planned II, III).
- (SUPERSEDED in stage 2: line 6 now says "company", Reliance's own wording; see "Done (stage 2)".) Line 6 said "what
  Reliance calls India's largest private sector conglomerate": the phrase is Reliance's own (the
  research's LEFT_OUT / STORY and the brief), but the research file gives no dated page for it; it is attributed in the
  voice and never typed.
- 1B's "one swatch" = Reliance's ₹70 crore (its Expo page); he said ₹67 crore (2002): the screen notes both; the 16,799
  is computed on Reliance's base (on his ₹67 crore it would be 17,551: "more than sixteen thousand" holds on every base).
- Line 1 says "at a hundred and fifty rupees a month" (his "At Rs.150/- per month"); the description says "at Rs 150 a
  month" (not "rented", which his words imply but do not say).
- 1F's MAKER / TRADER / BUYER and the price bar are the film's framing of a trader's position (no figures, labelled
  ILLUSTRATION on the bar); the subs are generic (MAKES THE GOODS / BUYS THE GOODS).
- Chatterbox's voice for Indian names: Whisper hears "Aiden" (Aden: the English pronunciation, right), "Bulishwar"
  (Bhuleshwar), "Tomba Cantha" (Tamba Kantha), "Narodha" (Naroda), "Petal Ganga" (Patalganga): judged phonetic matches
  of a narrator's English reading, accepted (see the voice notes).
- Word count 1,249 (the brief: about 1,250-1,450); length 7:26.6 (target 7-9 min).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, material, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I The desk | `chapters/ch01.py` | 1-18 | 0.40 | 86.03 | 85.6 s | 264 | row 1 (y 0), yarn, right | BUILT (stage 1) |
| 2 II Trader becomes maker | `chapters/ch02.py` | 19-29 | 88.83 | 142.48 | 53.6 s | 156 | row 2 (y 2,900), suiting, left | BUILT (stage 2) |
| 3 III The equity cult | `chapters/ch03.py` | 30-40 | 145.28 | 195.57 | 50.3 s | 155 | row 3 (y 5,800), shirting, right | BUILT (stage 2) |
| 4 IV The chain | `chapters/ch04.py` | 41-54 | 198.37 | 274.55 | 76.2 s | 211 | row 4 (y 8,700), polyester/steel/pipe, left | BUILT (stage 3) |
| 5 V The other side | `chapters/ch05.py` | 55-63 | 277.35 | 325.94 | 48.6 s | 141 | row 5 (y 11,600), pipe, right | BUILT (stage 3) |
| 6 VI What to copy | `chapters/ch06.py` | 64-81 | 328.75 | 427.13 | 98.4 s | 291 | row 6 (y 14,500), pipe, left (the ladder on the counter below) | BUILT (stage 4) |
| Finale | `chapters/finale.py` | 82-83 | 430.73 | 438.88 | 8.1 s + 7.45 s tail (end 446.33) | 31 | U6, then the lift-off to the whole counter | BUILT (stage 4) |

words 1249 total 446.334 end screen 430.334 446.334 (since stage 2)

Pauses between chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`. **End screen**: the last 16 s
are 430.334-446.334 (`meta.json` `end_screen`, since stage 2), from `L(82) − 0.4`; line 81 ends at 427.13 and its 3.6 s gap is the
lift-off.
Stage loads: stage 2 = chapters II-III (lines 19-40, 311 words, 103.9 s of lines), stage 3 = IV-V (lines 41-63, 352 words,
124.8 s), stage 4 = VI (lines 64-81, 291 words, 98.4 s) + the finale (31 words) plus sound, render, thumbnail and pipeline files.

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six stations over a TO BUILD line), so the film always builds. Copy the
shape of `chapters/ch01.py` (one block per station, A ... F, each ending with its camera keys). `ctx.Land(...)` RETURNS a
Num; wrap it in `add(...)` (ch01 defines a local `Land` that adds).

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) − 0.3, E(last) + 0.4]`. Items may appear up to
   0.8 s before `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there** (the payoff
   stamped onto the U ticket at `E + 0.30`, held `E + 0.55 .. E + 1.10`, the fold down to the next J ticket, held
   `L − 0.45 .. L − 0.10`, its numeral re-inked rani pink at `L − 0.30`). First key at `L(first) + 0.45 .. 0.55`, last
   key at `E(last) − 0.15` (a station whose hit is the line's last word may hold to `E(last) + 0.3` when the next station
   is in the same chapter). Chapter 6 ends on its last station at `E(81) − 0.15`; the finale owns everything after.
2. **Own stations only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1780`, `y ± 780`
   of a station's centre (type at least 7 % below the frame top, everything else 5 % inside, nothing readable below the
   74 % line = about `y + 735` at zoom 0.90). Do not draw on the tickets (scene.py owns them). End the chapter with a
   rani-pink `Arrow` out of station F along `ctx.along(n)`. Stations are upright: never rotate a whole station.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when `facts.py` asserts it: add the assert in a NEW block at the END of facts.py, never inside the
   verbatim MODEL BLOCK or stage 1's FILM BLOCK). **A fact lands at once: `add(ctx.Land(x, y, size, value, t,
   fmt=lambda v: F.SOME_S, spin_from=...))`** or is static / `LitTxt`; never a rolling number. Swatch fields are pictures
   of the unit. A dim `LitTxt` is readable: a label that CARRIES A FIGURE must not be laid out before its word (use
   `Land(..., spin_from=t_lay)`, which shows "?" until the word).
4. **Honesty labels and care rules** above. Recreations go in `photos.json` `recreations` (add R6, R7 ... for yours).
5. **Show a phrase one way**: never type on screen, word for word, 3+ consecutive words the narrator says (company
   names of 3 words: split them over two lines, as 1E does). Check with `scratchpad/L032/tools/rule4.py PROJECT first
   last` and `make_beats.py` (typed).
6. **One accent: RANI PINK** (`ACCENT` fills / rings / chalk / tags; `ACCENT_DEEP` as type on the light materials;
   `ACCENT_LT` on the teak) = the key figure / money of the story / the marks. `INK` for type on the bolt, `MUTE` for
   notes, `DIMTXT` for unlit labels on cloth (on steel / pipe pass a darker `dim_rgb`); `CREAM` on the teak. No other
   colour for meaning (no green / red for up / down).
7. **No station may arrive half-empty**; no empty slot that reads as a missing image. Lay a station out on arrival
   (faint `LitTxt`, pale tickets, `?` figures) and light things on their words.
8. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New
   reusable items go in `items.py` (add a line to its docstring).

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`; a case-insensitive SUBSTRING of the SPOKEN text: "nineteen", "Hazira", "lakh") |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once (returns the Num: add it). Num takes `font=` ("display" for Rozha figures), `spin_rgb=` (on the teak use a light one) |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.ulabel(ch)` its U ticket, `ctx.jlabel(ch)` its J ticket, `ctx.along(ch)` the route's direction ((1, 0) odd, (-1, 0) even), `ctx.row_y(ch)`, `ctx.fold_x(ch)` |
| `ctx.frame(t, x, y, w=3600, h=1600, zoom=None, rot=0, strength=0.3, radius=None, light=None)` | camera + light key that frames a block in the safe box (centre at 39 % down); returns the zoom; `ctx.fit(w, h)` = 0.90 for a station |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down (push-ins) |
| `ctx.head(text, x, y, t, size=120)`, `ctx.note(text, x, y, t, size=96)` | station header (MUTE, tracked) and source line (84 is the floor) |
| `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.ACCENT`, `ctx.ACCENT_DEEP`, `ctx.ACCENT_LT`, `ctx.GHOST`, `ctx.DIMTXT`, `ctx.CREAM` | colours (more in items.py) |
| `ctx.F` | `facts.py` |
| `ctx.board`, `ctx.band`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.CounterBoard`; `Veil(ctx.board, x0, y0, x1, y1, t, strength=)` sinks an old cluster back; `board.sw_lit(t)` the swatch field), the caption mask, the payoffs (`items.PaintMark`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(81) + 0.1`) |

Items (items.py docstring): `SpeechPage` (+ `line_xy`, `row_y`; `hi=[(line, t)]`; ch01's `underline()` puts a chalk
stroke under a word on a page), `Pins`, `Ticket`, `Chit` (with `move=` to slide), `Swatch`, `ChalkMap`, `LitTxt`, `Rule`,
`Arrow`, `Bracket`, `Ring`, `Loop`, `Ping`, `Check`, `Strike` (marks are chalky by default: `chalk=False` for a clean
line), `Veil`, `wrap_words` (font "book"), `type_out`, the prop drawings (`draw_phone`, `draw_shears`, `draw_chalk`,
`draw_hank`, `draw_chai`, `draw_spool`, `draw_valve`, `draw_pellets`, `draw_rod`), `draw_swatch`.

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L032_dhirubhai/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L032_dhirubhai/probe_ch.py 2 --extra 101.5,104    # add in-between moments
python3 films/L032_dhirubhai/probe_ch.py 0 --times 95.2,96.0 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L032_dhirubhai/probe_ch.py 7                      # the finale (lines 82-83 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L032_dhirubhai --t0 85 --t1 190 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
```
Scratch tools (stage 1; they may be gone with the machine): `/tmp/claude-0/s/304593061043/scratchpad/L032/tools/`:
`checks.py PROJECT T0 T1 [step] [maxspeed]` (every text at the camera's holds: EDGE 5 % / 7 %, LOW under 74 %, SMALL under
20 px caps at 1080p with L032's fonts: Teko 0.62, Martel 0.76, Rozha 0.56, Kalam 0.74; OVER overlaps), `rule4.py PROJECT
first last`, `strips.py PROJECT OUT t0:t1[:n] ...`, `stills.py`, `view.py PROJECT OUT t:x:y:zoom ...` (a FORCED camera:
look at the board anywhere), `frames.py VIDEO OUT t,t,...`, `medium_check.py PROJECT [ids]` (Whisper medium.en, beam 5),
`make_meta32.py` (writes meta.json from facts.py and measures the description as `pipeline/upload.py` builds it; its
description template says "company" since stage 2),
`heroes32.py` (hero / typed), `notes32.py` (fact_notes), `chtable32.py` (the chapter table), `set_tail32.py` (the tail for
an exact 16 s end screen), `make_est32.py` (a scratch copy with an estimated timing), `splice32.py ID` (re-voice one line
and splice it into its take). Stage 2's: `scratchpad/L032/s2/` (`splice6.log`, `backup_v1/` = stage 1's audio / script / meta / STATE, `measure.py
"TEXT|size|font"` = text widths in the film's fonts, `tools/heroes_s2.py` = hero / typed of lines 19-40,
`tools/recreations_s2.py` = R6-R14). `scratchpad/L032/make_script.py` wrote script.json's text / spoken / gap (do NOT re-run it:
the voice is frozen). `scratchpad/L032/facts/assemble_facts.py` built facts.py (do NOT re-run: later blocks are appended
by hand).

## Known quirks and traps

- `cond` = Teko SemiBold: caps only 0.62 em (sizes ~1.3x Oswald's for the same height), it HAS ₹ ≈ − – · ×, NO arrow glyph
  (`items.Arrow`; write "TO"). `display` = Rozha One (caps 0.56: a 280 figure is ~157 px caps). `book` = Martel Regular
  (pages). The engine resolves custom roles from `fonts/<role>.ttf`.
- The board (`CounterBoard`) is drawn LIVE close up (culled to the view) and from one cached image far away (screen scale
  under about 0.17); the swatch field is drawn live when fewer than ~5,000 swatches are in view, else from its own cache
  (clipped to `sw_lit`).
- The yarn texture tiles at 1,100 world px (threads ~23 px): it reads as threads from zoom ~0.5 up; under ~0.3 it is a
  cream band.
- `SpeechPage(lines=..., at=row, rows=n)`: set lines start at row `at`; other rows are grey bars. Wrap each sentence on
  its own lines (ch01's `page_lines`) so highlights can follow the voice sentence by sentence. Headers must fit the page
  width (62 Teko, about 900 px of text on a 1060 page).
- `Pins` heads sit just above the page's top edge; keep page headers short so the right pin does not cover them.
- Kit `Txt` takes no `sfx=`. `kit.Tag(text, x, y, size, t_in, rgb=ACCENT, text_rgb=...)`: (x, y) = TOP centre (ch01's
  `tag()` helper places it by its top-left).
- facts.py: later blocks never redefine a MODEL BLOCK name; formatters are `ind` (Indian grouping), `rs`, `cr`, `lkcr`,
  `lakh`, `usd_b`.
- make_beats.py flags any typed segment of 3+ words found in a line's text (it caught "DISTRIBUTOR OF SHELL PRODUCTS" at
  line 11); rule4.py checks what is VISIBLE while a line plays: run both.
- Openverse and the Wikimedia Commons API answered 429 all through stage 1: no new photos.
- A render worker re-loads scene.py, the chapters, items.py and facts.py for every chunk: never leave a half-written file
  in the film folder while a render runs (work in a scratch copy: `L032_PROJECT=<dir>` for probe_ch.py).

- (stage 4) `np.convolve(x, ones(k)/k)` over a whole 48 kHz track is direct convolution (minutes for k = 7,200): the score
  smooths its gain curves with cumulative sums (`make_score.smooth`).
- (stage 4) The score's vocal gate must split near 650 Hz, not 900: a 900 Hz low-pass leaves 1-1.4 kHz (inside the 1-4 kHz
  word check) ungated; line 50's "built" kept only 4 dB of margin until it moved.
- (stage 4) The skill's `burn_captions.py --srt-only --out` with an ABSOLUTE path fails (`rel()` returns a str): give a
  path relative to the project.
- (stage 4) Check `thumb_t` on the render: stage 1's E(3) + 0.3 fell in the glide to 1B (blurred); 18.1 s is inside the hold.
- (stage 4) A chunked render can start before the last chapter is built when the earlier chapters cannot change: cut the
  plan just before the previous turn's J hold keys (their x / y are equal, so the spline's tangent there is 0).

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the
      voice (built, checked with small.en and medium.en, FROZEN), meta.json (description measured), photos.json + assets
      (3 reused: P01 nail art, P02 BSE, P03 Dalal Street), credits.md (draft), LAYOUT.md, the scaffold (scene.py,
      items.py, probe_ch.py), chapter 1 built, probed, checked, stripped, 720p draft with its contact sheet and strips.
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`,
      `audio/voice_check*.json` and `fonts/` with the film (the owner's job: this stage does not commit or push).
- [x] Stage 2 (28 Dec 2026): line 6 re-voiced alone ("company"; small.en and medium.en checks), timings / meta / tail /
      notes updated; chapters II-III (`chapters/ch02.py`, `ch03.py`), hero / typed of lines 19-40, the stage-2 facts block,
      new items, recreations R6-R14, turns 1->2, 2->3, 3->4 stripped, contact sheets, 720p drafts, checks clean.
- [x] Stage 3 (28 Dec 2026): chapters IV-V (`ch04.py`, `ch05.py`): THE CHAIN and its payoff (1C's open loop filled with
      crude oil on line 49), the care lines 58-62, the stage-3 facts block, new items, hero / typed of lines 41-63,
      recreations R15-R22, U4 / U5 payoffs, turns 3->4, 4->5, 5->6 stripped, contact sheets, 720p drafts, checks clean.
- [x] Stage 4 (28 Dec 2026): chapter VI (`chapters/ch06.py`), the finale and end screen (`chapters/finale.py`; the right
      40 % measured empty for the last 16 s), continuity checks (checks.py 0 findings 326-447, rule4 only quotes on their
      pages, make_beats only the accepted line-58 warning), sound (110 synthesised effects, nothing at line 58; a score
      made in code, level under 55-63, resolving on the last word), the mix (-15.0 LUFS, -2.5 dBTP), Whisper on the mix,
      the full 1080p render (87 min: two runs and one re-rendered chunk) with captions and its review, the thumbnail (the hook frame at 18.1 s),
      `credits.md`, the pipeline files (`tools/film_spec.py`; the description 3,515 bytes).
