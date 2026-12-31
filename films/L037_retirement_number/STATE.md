# L037_retirement_number: build state (read this first, then LAYOUT.md)

STATE: FINISHED (stage 4, 31 Dec 2026 UTC): chapters I-VI and the finale built, sound and score mixed, the full 1080p render
reviewed, thumbnail chosen, upload files written (`tools/film_spec.py`). Nothing is uploaded, scheduled, committed or pushed
(the owner's job: listen once, commit, upload / schedule Fri 29 Jan 2027, 23:30 IST = 2027-01-29T18:00:00Z). See "Done (stage
4)" below; stages 1-3's notes follow it unchanged.

Long cinematic film, 1920x1080, **7:31.6 (451.561 s)**, 110 lines, **1,351 spoken words** (by `split()` of `spoken`;
1,244 written), 6 takes (= the 6 chapters; lines 108-110, the finale, are inside take 6). **"How Much Money Do You Need
to Retire? 25x or 33x?"** (49 characters: the researcher's TITLE_IDEA, kept: the searched question first; the curiosity
gap "25x or 33x?" is true and is paid off: 4% -> 25× (I-II), Indian studies' 3% -> 33× (V), and why the multiple moves
(III-VI); no clickbait. The alternates are weaker: "The 4% Rule, Tested" is vaguer, "4% Rule in $ and ₹" is a
description, "Is 25x Enough?" leans to a yes/no scare). Airs **Fri 29 Jan 2027, 23:30 IST** (= 2027-01-29T18:00:00Z). A NEW
topic, pillar **money_math**, currency INR with $ twins (separate example households, never converted), India and global.
Facts ONLY from the verified research of 30 Dec 2026 (`pipeline/specs/L037_retirement_number_research.py`,
`pipeline/specs/L037_retirement_number_sources.md`): no new research. Related films (looks NOT reused; nothing
re-explained): 099 (the 4% rule Short: this is its big brother), 106 / 123 (saving: link, don't recompute), 133 (Social
Security: a concept here), 166 (gratuity: not used), L022 (compounding), L024 (inflation: its US CPI numbers not repeated).
Built in 4 stages by separate agents: stage 1 (this) facts, script, voice, metadata, photos, layout, scaffold and chapter
1; stage 2 chapters II-III; stage 3 chapters IV-V; stage 4 chapter VI, the finale, continuity, sound, the full render,
thumbnail and pipeline files.

## CARE RULES (every stage, every frame; from the research file's CARE section and the brief)

- **No advice for any person.** The film explains a rule of thumb and what research found; it never tells a viewer what
  rate to use, what to buy or when to retire ("researchers estimated", "in this example"). **On screen throughout the
  money sections: FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · PAST RESULTS DON'T GUARANTEE FUTURE RETURNS** — done by
  `items.Disclaimer`, fixed in the FRAME at the top right (3.3-5.3 % from the top, 20 px caps at 1080p), added by
  scene.py from E(1) + 0.3 (so frame 0 / the thumbnail stay clean) to L(108) − 1.2 (`ctx.disclaimer`; stage 4 may move
  its t_out). World content therefore stays below 7 % from the top (checks37 enforces it).
- **No product, fund, annuity, insurer, broker or advisory firm named as a recommendation.** Morningstar is named as a
  research source only. Ravi Saraogi only as the author of the Indian studies (never his firm). Social Security,
  pensions, annuities and EPS-95 are concepts or dated facts.
- **ILLUSTRATIONS labelled with their assumptions** on screen: "steady 7% return, 6% inflation, no tax or fees"; "same 30
  returns in opposite order, not real data"; the 6% / 3% inflation rates are assumptions close to the sourced averages
  (India 6.1%, US 2.6%, 2000-2024; Bengen's US 3%), never forecasts. $ and ₹ are SEPARATE example households
  (`F.SEPARATE`): never convert one into the other.
- **Attribute and date every research number** (Bengen, 1994; Cooley, Hubbard & Walz, 1998 / their 1999 update;
  Morningstar with its PUBLICATION month, `F.SRC_MSTAR` — its reports are named a year ahead: Dec 2025 = "for 2026",
  Dec 2026 = "2027"; Saraogi 2022, Raju & Saraogi 2024, working papers; Pfau 2010; World Bank 2000-2024; SRS 2016-20;
  EPS-95 31 Mar 2025). Things READ* or SECOND in the research file are labelled (e.g. 4.1% "as reported by Bloomberg",
  `F.SRC_MSTAR26_VIA`) or left out (Morningstar 2021-22 dates/mixes, the Dec 2026 report's 40-year / guardrail figures,
  Saraogi's 3% / 2.6%).
- **Quotes exact** (`F.BENGEN_Q`, `F.SAFE_QUOTE`, `F.HOW_QUOTE`) on typeset RECREATION pages, or paraphrased in the voice.
  Bengen's rule quote may drop only "[Figure 1(B)]" (as "...").
- **No fear-mongering**: never "you can never retire" or "4% is dead"; US estimates moved 3.3%-4.1% in six reports and the
  latest is above 4%; India: "plan for higher inflation and a long tail; a lower start or more flexibility buys safety".
  No red, no sirens.
- **India's "longer retirement" is NOT true on averages** (life at 60: India 18.8 vs US 23.3 years, WHO 2023): use the
  long tail (about 26 in 100 Indians who reach 60 live past 85, SRS 2016-20; a couple 45 in 100, independent lives
  ASSUMED and labelled).
- Don't cherry-pick inflation (one recent month only with its date, if at all). Honest limits on screen (past US data;
  future unknown; taxes, fees and health costs vary: 1% fees cut Morningstar's 3.9% to 3.4%). No politics. No photo of
  Bengen or the Trinity authors (none free).

## Honesty rules (screen)

- **Facts land at once**: a figure is static from its station's arrival (laid out pale on a card / a ghost) and lit on its
  word, or lands with `ctx.Land` (no roll). Sand levels, pours and glass runs MOVE, but no typed number ever passes
  through a wrong value; a year is never shown next to the wrong figure.
- **Rule 5 (show a phrase one way)**: never type 3+ consecutive words the narrator says in that line (`rule437.py`).
  Accepted exceptions (chapter 1): the frame-0 title question HOW MUCH DO YOU NEED / TO RETIRE? (line 1 says it: the
  hook), and the RECREATION pages' exact quotes (1D line 16, 1E line 21).
- **Chronology lint** (make_beats reads any 4-digit 1000-2099 number in `text` as a year): take 1 (exempt) 1994, 1926,
  1966, 1998; take 4: 2021, 2026; every other take has NO year in `text` (their dates are on screen only). Never put a
  year in `text` (the voice is frozen anyway).
- Every honesty label: `F.RECREATION`, `F.ILLUSTRATION`, `F.COMPUTED`, `F.NOT_ADVICE`, `F.PAST_RESULTS`, `F.DISCLAIMER`,
  `F.SEPARATE`.

## The look (details in LAYOUT.md)

**THE HOURGLASS SHELVES.** One tall wall of honey-oak shelving seen STRAIGHT ON in late-afternoon window light: six long
shelves (one per chapter; rows go DOWN; odd rows run right, even rows left), bottle-green painted plank backs, oak
uprights, a brass label rail on every shelf edge (station codes on brass plaques), a library ladder at each row's end
(the turn slides down beside it), small props (old books, a brass scoop, a linen sand bag) beside the uprights, warm
window-light patches drifting slowly left (the afternoon passing). **THE UNIT: ONE GLASS = ONE YEAR OF SPENDING** (₹6
lakh / ₹50,000 a month, or a separate US $40,000): hourglasses; gold sand in the TOP bulb = money still in the pot, sand
run down = spent (pale beige). Measuring tubes carry continuous levels; lying hourglasses in cradles are open questions;
cream cards in brass holders for labels and sources; cream sign-writing on the green for headings; typeset RECREATION
pages for quotes. ONE accent **SAND GOLD**. Type: Mukta (cond / condb), Fraunces soft (fig), Libre Caslon Text (serif).
New for the channel (no shelving wall, hourglasses, sand or ladder turn before; 106 used jars and taps, 177 a stepwell).

## Done (stage 4, 30-31 Dec 2026): chapter 6, the finale, continuity, sound and score, the full render and review, thumbnail, upload files

Files stage 4 added or changed (git untouched; the owner commits): `chapters/ch06.py`, `chapters/finale.py` (new; it holds
`_sound`, the film's whole cue list, built when `render.py --cues` asks for it), `make_score.py`, `make_sfx.py`,
`mix_final.py`, `burn_captions_end.py`, `render_final.py` (new; L036's methods, this film's sounds, score and settings),
`sfx_cues.json` / `sfx_cues_final.json`, `audio/score.wav`, `audio/sfx.wav` (24-bit), `audio/mix_music.wav` (the ducked score
stem), `audio/mix.m4a` (all derived; rebuilt by the commands below), `facts.py` (a **STAGE-4 BLOCK** above the "later stages"
line, written by `insert_block37_s4.py`: everything outside it is byte-identical to stage 3's facts.py, md5 aea9f12c...; a
copy in `tools/long_film/L037/facts/stage4_block.py`), `items.py` (a "stage-4" section at the END, listed in its docstring:
`Lever`, `TrimRow`, `ShareTubes`, `DashTubes`, `Glint`, `GlowBox`; nothing above it changed), `script.json` (hero / typed of
lines 87-110 by `heroes37_s4.py`; id / text / spoken / gap_after of all 110 lines asserted unchanged), `beats.md` (0
warnings), `photos.json` (R20-R23 added; still no photos), `credits.md` (rewritten from the film), `meta.json` (`thumb_t` 1.6
kept, the thumbnail note, the 19 chapter titles made plain and searchable; description unchanged), `LAYOUT.md` (VI and the
finale as built), this file. **The voice files are unchanged** (md5 of `audio/takes/*.wav`, `narration.m4a`, `timing.json`,
`words.json` equal to `voice_hash.txt`). scene.py and chapters 1-5 untouched. Chapter 6 and the finale were built in a
scratch copy (`scratchpad/L037/s4/dev/L037_retirement_number`; audio / assets / fonts and chapters 1-5 symlinked) while
chapters 1-5 rendered.

### What chapter 6 contains (VI · THE LEVERS AND THE LESSON, lines 87-107; shelf 6, travelled LEFT; all six stations used)
The module's docstring has every detail. Every figure / date lands on its word ("?" until then); labels arrive on their
words. The chapter's motif: a brass SIGNAL-BOX LEVER per lever (`items.Lever`, numbered 1-3 on its block, pulled over on its
word, the brass polishing and the knob glowing once).
- **6A (87-92) THREE LEVERS** (lit on "Three"; under it 1 FLEXIBILITY · 2 OTHER INCOME · 3 GUARANTEED INCOME). **OPEN QUESTION
  C answered**: a NEW `LyingGlass(x + 1450, y + 800, 340, 680, ..., "C", stand_t=W(87, "matter") − 0.05)` stands up, ringed
  (the ring until L(89)) and pinged; the card QUESTION C / THREE LEVERS THAT COUNT / FOR MORE THAN 25× OR 33× / ANSWERED:
  LEVERS 1, 2 AND 3 (pale from arrival, lit as it stands). LEVER 1 pulled on "flexibility" (LEVER 1 / FLEXIBILITY). BENGEN ·
  OCT 1994 · 1929 RETIREE (on "Bengen"): A 5% CUT IN 1930 lands on "five"; two lying tubes (brass clips) on one scale fill to
  100 on "early", the 5% CUT one (its label on "five") on to 120 on "twenty": 20% MORE WEALTH BY 1949 and WEALTH IN 1949 · NO
  CUT = 100 (a picture of the ratio; `CUT_S`, `BENGEN_CUT`). MORNINGSTAR · PUBLISHED DEC 2025: STEADY, INFLATION-ADJUSTED: 3.9%
  (on "Morningstar") and FLEXIBLE METHODS: UP TO 5.7% (lands on "seven") on one 0-6% scale. TRADE-OFF: / YEARLY SPENDING
  MOVES (on "trade-off"; ILLUSTRATION · NOT DATA): eight glasses whose sand rises on "rises" and falls on "falls". For line 92
  the card gives its place to Bengen's sentence on a RECREATION page (W. BENGEN · OCT 1994 / RECREATION · HIS WORDS;
  `BENGEN_Q["spending"]`, exact, from "...it does not depend"), its "markets" line highlighted on "markets", its "controls
  completely: his spending" line on "controls".
- **6B (93-95) LEVER 2 · OTHER INCOME** (lever and head on "other"; COMPUTED AT A 4% START · 1 GLASS = 1 YEAR'S SPENDING · $
  AND ₹ ARE SEPARATE EXAMPLES): ₹ EXAMPLE · 25 GLASSES OF ₹6 LAKH = ₹1.5 CRORE on an oak ledge; + ₹1 LAKH / YEAR on "lakh",
  WORK · RENT · PENSION on "work"; on "twenty-five" the last ≈ 4.2 glasses lift away to dashed outlines (`items.TrimRow`,
  keep 20.83): ₹25 LAKH LESS POT / ≈ 4.2 GLASSES FEWER · COMPUTED. $ EXAMPLE · 25 GLASSES OF $40,000 = $1,000,000 on the
  shelf; + $10,000 / YEAR on "ten"; on "quarter" 6¼ glasses go (keep 18.75): $250,000 LESS / 6¼ GLASSES FEWER · COMPUTED.
- **6C (96-98) LEVER 3 · GUARANTEED INCOME** (on "guaranteed"; CONCEPTS ONLY · NO PRODUCT, INSURER OR SCHEME SHOWN): PENSION
  · ANNUITY lit on their words; twelve tubes, one per year of spending, taller each year with prices (ILLUSTRATION · PRICES +3%
  A YEAR (AS IN V) · NO FIGURES); a brass rail pours a gold share into each on "guaranteed" (GOLD: THE GUARANTEED SHARE); the
  shares stay at year 1's height until "rises", then rise in step with the tubes (`items.ShareTubes`): SOCIAL SECURITY (US) /
  A YEARLY COST-OF-LIVING RAISE / MORNINGSTAR · 3 DEC 2025; EACH LEVER: A LOWER NUMBER OR A SAFER ONE lands on "lowers".
- **6D (99-103) WHAT TO TAKE AWAY** (on "take"; GENERAL LESSONS FROM THIS FILM · NOT PERSONAL ADVICE): a 2 x 2 of numbered
  brass discs and lessons, each beside an object from earlier in the film, lit on its line: 1 ONE YEAR'S SPENDING / × A
  MULTIPLE (one big glass on "spending", 25 small ones on "multiple"); 2 25×: A FIRST ESTIMATE / BUILT ON US HISTORY (1C's
  notched ruler of the 51 start years 1926-1976 lights on "history": BENGEN · 51 START YEARS); 3 CHECK: three brass tags
  (4C's) YEARS / INFLATION / FEES polished on their words; 4 INDIA: HIGHER INFLATION, / A LONG TAIL (5A's thermometer rises to
  ≈ 6.1% on "inflation") / SAFER: START LOWER OR FLEX on "lower" (RESEARCHERS: 3–3.5%).
- **6E (104-106)**: START EARLY (on "early": two schematic rows of glasses fill, the earlier start fills more; SCHEMATIC · NO
  FIGURES) · REVIEW YEARLY (on "again": SPENDING / POT / ASSUMPTIONS; five glasses ringed one a year on "every year" over a
  YEAR 1-5 ruler) · THE LIMITS (on "limits"): PAST DATA · US HISTORY beside past tubes up to a dashed TODAY line (on "past"),
  UNKNOWN FUTURE beside dashed empty tubes whose '?' appear on "future", TAXES · FEES · HEALTH COSTS beside a tube drained by a
  siphon into a beaker (1% FEES: 3.9% TO 3.4% / MORNINGSTAR · DEC 2025) on "taxes".
- **6F (107)**: A STARTING POINT, (on "rule") / NOT PERSONAL ADVICE (on "advice"), FOR EDUCATION ONLY · NOT FINANCIAL ADVICE /
  PAST RESULTS DON'T GUARANTEE FUTURE RETURNS painted in the world, 1A's two rows again (25× / 33⅓×); the gold arrow out LEFT
  at E(107) − 0.75; Veil 0.30 at E(107) + 0.1; last key E(107) − 0.15.
- U6 keeps stage 1's PAYOFF[6] (STOP VI · THE LEVERS / FLEXIBILITY · OTHER INCOME · GUARANTEED INCOME / KNOW YOUR SPENDING);
  **U5 softened** (`PAYOFF_OVERRIDE[5]`): HIGHER INFLATION · A LONG TAIL · EPS-95: MOST UNDER ₹1,500 (was "... · SMALL
  PENSIONS"; the line had to stay at a readable size, so "a month" is left to 5E, which shows UNDER ₹1,500 / MONTH 3 s earlier).
- Rule-5 re-wordings of the brief's drafts (they repeated 3+ spoken words): THE TRADE-OFF: SPENDING THAT MOVES -> TRADE-OFF: /
  YEARLY SPENDING MOVES; US SOCIAL SECURITY -> SOCIAL SECURITY (US); YOUR YEARLY SPENDING × A MULTIPLE -> ONE YEAR'S SPENDING ×
  A MULTIPLE; 25× = A STARTING ESTIMATE (US HISTORY) -> 25×: A FIRST ESTIMATE / BUILT ON US HISTORY; ... A LOWER START OR MORE
  FLEX -> SAFER: START LOWER OR FLEX; ... HEALTH COSTS VARY -> TAXES · FEES · HEALTH COSTS; A RULE OF THUMB · NOT ADVICE FOR
  ANYONE -> A STARTING POINT, / NOT PERSONAL ADVICE; FROM WORK · RENT · PENSION -> WORK · RENT · PENSION; + $10,000 A YEAR -> +
  $10,000 / YEAR (make_beats).

### The finale (`chapters/finale.py`)
- The turn onto U6 at `ctx.t_final` = E(107) + 0.1 (the payoff sign-written), held E + 0.55 .. E + 1.10 (zoom 0.62-0.63).
- The lift-off 433.46 -> 435.51 (= L(108) − 0.45): ONE zoom about a fixed point (16 keys, smoothstep in log zoom) to the whole
  wall at `ctx.Z_END`, centred at `ctx.END_AT` (6-54 % across). Every station's small type fades from t_go + 0.25 (Txt / Num
  get a t_out; every other item's own type through `items.type_fade`; U6's payoff stays to t_go + 0.7); the six chapter veils
  lift at t_go (the shelves read evenly, one story top to bottom, the J numerals I-VI gold at the rows' starts); the board's
  legend card (under the bottom shelf, seen only from 6F on) is left out (`ctx.board.legend = ()`).
- Line 108: 1A's two rows glow gold (`items.GlowBox`), row A (25) on "Twenty-five", row B (33⅓) on "thirty-three", each with a
  small glint; they glow on to E(110) + 1.2. Line 109: three glints (`items.Glint`, about 22 px): 5A's thermometers on
  "inflation", 5D's 100 tokens on "time", 6A's lever on "flexibility". Line 110: 6D's one big glass (ONE YEAR'S SPENDING) glints
  and glows on "spend".
- From L(108) + 0.1 the closing rows under the wall: FOR EDUCATION ONLY · NOT FINANCIAL ADVICE and PAST RESULTS DON'T GUARANTEE
  FUTURE RETURNS (cap heights 25.5 / 25 px: 28 px would cross 54 %) at 6.2 % across, 65.5 % / 69.5 % down (not words of line
  110); everything left of 53.5 % (asserted for both the landing and the end zoom). The fixed top-right honesty line (stage 1's
  `ctx.disclaimer`, t_out L(108) − 1.2) has faded by 435.36 s, before the end screen's 435.561 (asserted). End captions centred
  under the wall at 30 % and kept left of 58 % (`burn_captions_end.py`).

### Sound
- Effects (`finale._sound` re-voices the items' own cues by item class (`VOICE`) and adds placed cues; `make_sfx.py`
  synthesises the shelf world and writes `audio/sfx.wav` (24-bit PCM) and `sfx_cues_final.json`): **264 cues** after the word
  guard (44 turned down, 2 left out): sand 55 (glasses running, tubes filling, pours, pots draining, the TrimRows), air 47
  (camera glides; the lift-off), room 45 (a quiet room, a far wash through an open window, under 1 kHz; 12 s segments every
  10 s from the end of line 1), glass 24 (a glass set down on oak: rows laid out, a lying glass stood up), tick 20 (tube
  racks, rulers, tokens, the 3B / 3C cursor thinned to one), card 14, pencil 11 (a page's first highlight, brackets, slots),
  brush 11 (the U payoffs sign-written, the J numerals re-painted), creak 7 (the library ladder at each of the five turns;
  4B's plank), clock 7 (a soft clock far off under chapter III, 10 s segments, 1.8 kHz low-pass), tag 6 (4C's / 6D's brass
  tags), page 5 (each RECREATION page laid down), brass 5 (2A's block, 4B's weights, taps), birds 3 (far birds in the turns
  after I, III and V), lever 3 (chapter VI's levers), coin 1 (5D). **5D-5E (lines 82-85)**: gains × 0.6, at most one hit every
  1.5 s (the tokens, the coin, a little sand): calm, no swell. Restraint rules as L036 (one of a kind per gap, hits nudged into
  the gaps between words, no small tick on a line's first word); the hook (line 1) is the voice alone. No sting, no register.
- Score (`make_score.py`, made in code): **an evening of calm: a slow celesta / music-box-like melody (soft FM bells:
  modulator 3.5 x, index 2.2 -> 0.2, low-passed at 2.6 kHz) over a string-like pad (detuned additive saws, 1.4 s swells,
  1.5 kHz) and a soft heartbeat-like low pulse (lub-dub, 58 / 50 Hz), in F major at 64 bpm**: I-III contemplative (F - Dm7 -
  Bbmaj7 - C, the pulse once a bar, a bell or two a bar), IV a little more motion (Dm - Bb - F - C, slow bell arpeggios, the
  pulse on 1 and 3), V calm (Bbmaj7 - F/A - Gm7 - C, sparse), **level under 5D-5E** (the pad alone, the pre-duck held,
  `mix_final.py`'s steady duck key over lines 82-85: the stem's 2-s windows within 2.8 dB, −49.5 to −46.7 dB), VI warm and
  settled (F - Bb - F/A - C, a gentle rising melody); turns: an open fifth under one high bell on each payoff; the finale: the
  pulse stops at the lift-off, C -> F on "Twenty-five" -> Dm on "thirty-three" -> Bb on "inflation" -> C on "flexibility" ->
  **F major on "in a year" (444.19 s)**: a bell arpeggio F - A - C - F and one soft pulse, held, 4 dB lower after the voice,
  faded with the picture. Low-passed at 3 kHz (energy above 4 kHz 4.8e-7 of the total); 8 dB pre-duck, −20 dB above 650 Hz
  under every word, soft words −12 dB, no new bell in the 0.45 s before a line. The ducked score stem measures **−36.6 LUFS**
  under the −15 LUFS mix (felt, not followed). Not L025-L036's instruments, keys or tempi.
- Mix (`mix_final.py`: the skill's mix_soundtrack.py imported unedited, limiter at 0.76, the steady duck key over lines
  82-85; `--music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07
  --music-eq-dip 4`) -> **−15.0 LUFS integrated, true peak −1.8 dBTP, LRA 2.7, flat factor 0** (no clipping). Per word
  (`word_mask35.py`, voice vs score + effects in 1-4 kHz, files read through ffmpeg so the 24-bit sfx.wav is read right):
  **0 of 1,350 words under 8 dB**, 18 under 10 dB. The ending: −26.5 dB rms under the F major chord after the voice, −48.7 dB
  in the last half second: clean.
- Whisper medium.en (beam 5; the audio read with soundfile and passed as a numpy array) on the final mix, line by line
  (`mix_check35.py`; `scratchpad/L037/s4/mix_check2.json`): **mean 0.984**; every line under 0.97 hears the same in the bare
  voice (stage 1's accepted list: number formats 20, 28, 30, 64, 85; "U.S." 14, 59, 97, 101; "Morningstar simulations" 52;
  Bengen as "Bengan / Bingen / Bangin" 51, 56, 68, 89; Saraogi 79; "Raj on Raju" 80; crore as "core" 77), except **92**, where
  one window of the mix hears "Thengen" for "Bengen": re-tested in four windows (`line_retest37.py`), the mix hears "Bengen"
  in two and the bare voice hears "Thengen" in one: decoder chance, not masking (only the room tone and a pencil stroke that
  ends 0.5 s before the word are near). The voice's own "Chew?" breath after line 92 is stage 1's (voice_check_medium).

### Continuity pass
- On the render (`out/review_sheet24.jpg`, `out/review_stations.jpg`, `out/review_turns.jpg`, `out/review_end.jpg`): the three
  open questions are answered the same way (a NEW lying glass stood up, ringed, pinged, its QUESTION card lit: A in 3F, B in
  5C, C in 6A; 1B's three glasses stay lying); 1A's two rows return in 2A, 5C, 5F, 6F and glow in the finale; 1C's notched
  ruler returns in 6D; 4C's brass tags in 6D; 5A's thermometer in 6D and the finale; 4C's siphon in 6E; 1E's sorted tubes in
  6E's PAST DATA; Bengen's RECREATION pages keep one style (1C, 1D, 1E, 3D, 6A). Every U payoff and J numeral reads (U5's
  softened line included; the 5 -> 6 turn and J6 -> 6A). Nothing in chapters 1-5 needed a change.
- The cut: `camcmp37.py` (camera and focus identical for frames 0-10,547 with the placeholder chapter 6 and the real one) and
  `pixcmp37.py` (frames 300, 9,000, 10,500, 10,547 pixel-identical, max difference 0), so chapters 1-5 were rendered while
  chapter 6 was built and the two parts join without a seam.

### Render and review
- `render_final.py` (detached with `nohup setsid`): 30 chunks of ~458 frames, a fixed cut at frame 10,548 (351.6 s, the 5 -> 6
  turn's mid-point), 1920x1080, crf 18 (the disk is tight). Chapters 1-5's first 16 chunks rendered on 30 Dec while chapter 6
  was built (about 38 min on 3 workers); the machine was then replaced (the render died at chunk 16, as STATE warns: files
  survived); on 31 Dec the remaining 14 chunks (6,210 frames, chapter 6 and the finale included) rendered in 1,558 s;
  joined losslessly and muxed with `audio/mix.m4a` -> **`out/final.mp4`: 13,547 frames, 451.57 s (7:31.6), 1920x1080, 30
  fps, 1.30 GB**. The chunks were deleted once `out/final.mp4` existed and was reviewed (`out/final_chunks.json` keeps the
  plan; `render_final.py` re-renders missing chunks, but needs all 30 to join again).
- Reviewed on the render: `out/review_sheet24.jpg` (24 frames 9.4 ... 442.2 s), `out/review_stations.jpg` (1A, 1E, 1F, 2B, 2C,
  3B, 3C, 3E, 4A, 4C, 4F, 5A, 5B, 5C, 5D, 6A at lines 87 / 90 / 92, 6B-6F), `out/review_turns.jpg` (U1-U5 and J2-J6, U6, the
  lift-off), `out/review_end.jpg` (12 frames 435.6-451.2 s). **End screen measured** (`endcheck35.py`, the right 40 %, full
  height, every 0.5 s from 435.561 s on `out/final.mp4`): only the dark beyond the shelving: the largest local edge 6.6
  luminance levels (grain; a content frame gives 65.8), mean luminance 11.7; the top-right honesty strip is gone from
  435.36 s. Found and fixed during the build (dev probes, before the render): 6A's 5% CUT tube label and WEALTH IN 1949 · NO
  CUT = 100 were readable before "five" / "twenty" (now on their words); 6A's crowding (the card and page moved right,
  glass C shorter and further right, the trade-off lower, the note shortened to the three lever names); the card -> page
  cross-fade overlapped (card out 0.25 s before the page); 6D's mini tube row read as a grey block (1C's notched ruler
  instead); 6D's disc numbers under 20 px (bigger); 6E's columns touching and TODAY meeting the '?' (re-spaced); the closing
  rows crossing 54 % at 28 px (fitted); the legend card under U6 (left out); rule-5 and make_beats re-wordings (above). Nothing
  visual needed a re-render after the review.
- Captions: `burn_captions_end.py` (the skill's highlighter style, imported unedited; end-screen chunks centred under the wall
  at 30 % and kept left of 58 %; a figure never split from its unit or the rest of its range; two-word names never split: Rajan
  Raju, Ravi Saraogi, William Bengen, Trinity University, Social Security; a chunk wider than 88 % split) -> **`out/final_captions.mp4`**
  (1.17 GB, 13,547 frames, 734 s on 3 workers); `out/captions.srt` (245 cues; names and figures as script.json's text: Bengen,
  Trinity, Morningstar, Saraogi, Rajan Raju, EPS-95, ₹ with lakh / crore, $ figures, percentages: "crore" everywhere, whatever
  Whisper hears). `out/review_captions.jpg` (8 frames, incl. three in the end screen). `tools/noise_scan.py
  out/final_captions.mp4`: **0 / 1806**.

### Thumbnail and pipeline
- Compared at 540 px wide (`scratchpad/L037/s4/thumb/cmp540.png`, `cmp_crop540.png`): (a) the hook frame on 1A at 1.6 s (also
  10.5 and 20.5 s), (b) a 1.2x tighter crop of (a) (what a thumbnail-only framing would give: `tools/film_thumb.py` takes a long
  film's frame as is, time only), (c) the gap moment at 22.2 s. **Chosen: (a) at `thumb_t` 1.6 s**: HOW MUCH DO YOU NEED TO
  RETIRE? big, the two rows of hourglasses with THE 4% RULE 25× ₹1.5 CRORE and INDIA STUDIES: 3% 33⅓× ₹2 CRORE: a clear
  contrast and an honest promise; everything there has been on screen since frame 0 (no '?', nothing mid-move: the camera's
  0.872 -> 0.884 ease is imperceptible), before the honesty strip appears at 2.16 s, no person. (b) reads a little bigger but
  cuts the unit card and the right ends of the 33⅓ row; (c) is busier (the $1,000,000, the Raju note, a ping ring, the strip).
- `python3 tools/film_spec.py films/L037_retirement_number` -> `pipeline/specs/L037_retirement_number.json`,
  `output/L037_retirement_number.mp4` (re-encoded crf 21 from the captioned master: 738 MB, 451.57 s, 1920x1080, 13,547 frames;
  noise_scan 0 / 1806), `output/L037_retirement_number_thumb.png` (1440 x 810, 1.83 MB < 2 MB: film_thumb.py shrank it;
  looked at), `output/L037_retirement_number_chapters.txt`: **19 chapters, the first at 0:00, the shortest 11 s**, titles
  made plain and searchable: 0:00 How much money do you need to retire? 25x or 33x · 0:23 Three open questions · 0:38 The 4%
  rule: where it came from (Bengen, 1994) · 0:57 How the 4% rule works, year by year · 1:08 What Bengen found: 33 years, and
  1966 · 1:25 The Trinity study, 1998 · 1:43 The 25x rule: 1 divided by 4% · 1:54 25x: the hidden assumption · 2:37 Sequence of
  returns: two retirees, opposite order · 3:08 Why early losses hurt most · 3:45 Safe withdrawal rate today: Morningstar, 2021
  to 2026 · 4:08 What the estimates assume · 4:31 Beyond the US: 17 countries · 4:44 India: inflation and the yearly bill · 5:01
  A rupee example: Rs 1.5 crore vs Rs 2 crore · 5:13 Safe withdrawal rate in India: 3 to 3.5% · 5:28 Life after 60 in India, and
  EPS-95 pensions · 5:52 Three levers: flexibility, other income, guaranteed income · 6:39 What to take away, and the limits.
- The description as `pipeline/upload.py` `build_body(spec, chapters=<chapters.txt>, privacy="private",
  publish_at="2027-01-29T18:00:00Z")` builds it (the 19 chapters, no photo credits, the AI line, the subscribe line, 4
  hashtags; `measure_desc37.py`, `scratchpad/L037/s4/description_final.txt`): **3,543 bytes** (under the 4,700 asked); the
  localized ones 3,874-4,215 bytes (hi the longest). meta.json's description gained one computed note (at 4%, every Rs 1 lakh
  (or $10,000) a year of other income cuts the pot needed by Rs 25 lakh ($250,000)); it keeps the sources with their dates,
  the illustration assumptions, the computed-figures note, "Nothing here names a product, fund, annuity or firm as a
  recommendation. Taxes, fees and health costs vary." and "For education only. Not financial advice. Past results don't
  guarantee future returns." The research files are untouched.
- Disk: the 720p drafts `out/draft_ch0*.mp4`, stage 3's leftover draft chunks, the render chunks and the caption burner's
  parts were deleted; `out/` keeps `final.mp4` (1.30 GB), `final_captions.mp4` (1.17 GB), `captions.srt`, the contact sheets
  and the review sheets; 8.4 GB free at the end.

### Checked (stage 4; final code, final timing)
- `checks37.py films/L037_retirement_number 0 452 0.1`: **0 findings** (all six chapters, the turns, the lift-off, the end
  screen). `rule437.py films/L037_retirement_number 1 110`: only stage 1's accepted exceptions (line 1's title question; line
  21's RECREATION quote); nothing from chapter 6 or the finale. `make_beats.py`: **0 warnings**. `python3
  films/L037_retirement_number/facts.py`: every assert passes. The voice files' md5 match `voice_hash.txt`.
- `out/contact_ch06.jpg` (33 stills) and `out/contact_ch07.jpg` (the finale, 12 stills) from the final code; the review sheets
  from the render (above).

### Unsure (stage 4)
- **Judged without playback**: the effects and the score by measurement only (levels per section, the voice band per word,
  Whisper on the mix). Whether the FM bells read as a soft celesta / music box rather than a toy, the pad as strings rather
  than an organ, the low pulse as a heartbeat rather than a thud, and the room tone (a far wash through an open window, far
  birds in three turns) as a quiet room rather than rumble, is the owner's ear (`make_score.py`'s mix line `B * 0.70 + P *
  0.62 + H * 0.55 + FIN * 0.78`; `finale._sound` room gain 0.02). The score follows the brief's own example closely (F major,
  64 bpm, celesta-like bells over a string-like pad and a soft low pulse, resolving on "in a year").
- **The clock under chapter III**: the brief asked for "a soft clock tick under the order-of-returns chapter"; stage 1's notes
  said a clock far off was not wanted. It is there, very soft (gain 0.03 at the -8 dB bus, low-passed at 1.8 kHz, the guard
  turns it down under words), from L(41) − 0.5 to E(58). Easy to drop: delete the clock loop in `finale._sound`.
- **6A is dense** (six lines, five things: the loop, the lever, Bengen, Morningstar, the trade-off, then the page). Each part
  arrives on its own line with the spotlight; checks37 finds no overlap, but it is the busiest station of the film.
- **Bengen's tubes (6A)** show the ratio only (no cut = 100, a 5% cut = 120 by 1949): his paper's dollar figures for the 1929
  retiree are in the research file but were not needed. "20% more wealth" is his; the 100 / 120 picture is labelled
  (WEALTH IN 1949 · NO CUT = 100).
- **6C's tubes** are an illustration of a guaranteed income that keeps pace with prices (3% a year as in V, no figures); the
  45 % share is a picture, not a fact; no product, insurer, scheme or payout rate appears.
- **6E's START EARLY rows** are a schematic (more years to fill the glasses), labelled SCHEMATIC · NO FIGURES; the saving
  arithmetic is the subject of films 106 / 123, not repeated here.
- **The U5 wording** (stage 1's SMALL PENSIONS) is now HIGHER INFLATION · A LONG TAIL · EPS-95: MOST UNDER ₹1,500: "most" =
  60 % of 8.15 million (31 Mar 2025, shown dated in 5E); "a month" was dropped so the line stays readable (21 px caps).
- **The board's legend card** (stage 1: under the bottom shelf, left) is left out from 6F on (`finale.build`): it showed as a
  big pale blur under the U6 plate and a pale strip under the far wall. Nothing before 6F could see it (asserted by the pixel
  comparison of the cut).
- **The closing rows** are at 25.5 / 25 px caps (the brief: about 28 px): at 28 px the rows would cross 54 % of the width.

### Added in stage 4
- `chapters/ch06.py`, `chapters/finale.py` (with `_sound`), `make_score.py`, `make_sfx.py`, `mix_final.py`, `burn_captions_end.py`
  (+ PAIRS: Rajan Raju, Ravi Saraogi, William Bengen, Trinity University, Social Security never split across chunks),
  `render_final.py` (`[workers] [upto_s|-] [from_s]`), `sfx_cues.json`, `sfx_cues_final.json`, `out/final_chunks.json`,
  `out/review_*.jpg`, `out/contact_ch06.jpg`, `out/contact_ch07.jpg`, `out/captions.srt`.
- `items.py`: `Lever`, `TrimRow`, `ShareTubes`, `DashTubes`, `Glint`, `GlowBox` (at the END; nothing above changed).
- `facts.py` STAGE-4 BLOCK (asserted from the blocks above): `PAYOFF_OVERRIDE` (5 softened, 6 = stage 1's), `S6_HEAD_A`,
  `S6_NOTE_A`, `S6_LOOP_C`, `S6_LEVER`, `S6_BEN_*`, `S6_CUT`, `S6_MORE`, `S6_MS_*`, `S6_TRADE*`, `S6_SPEND_*`; `S6_NOTE_B`,
  `S6_ROW_IN/US`, `S6_INC_IN/US`, `S6_LESS_IN/US`, `S6_KEEP_IN/US` (20.83 / 18.75 glasses), `S6_FEWER_IN/US`; `S6_KINDS`,
  `S6_CONCEPT`, `S6_TUBES_*`, `S6_SS`, `S6_EACH`; `S6_HEAD_D`, `S6_NOTE_D`, `S6_LES`, `S6_LES_TAGS`, `S6_LES2_SUB`, `S6_LES4_*`;
  `S6_EARLY*`, `S6_REVIEW`, `S6_LIMITS`, `S6_PAST_SUB`, `S6_TODAY`, `S6_FEES_*`; `S6_START`, `S6_ROWS_F`, `S6_HONEST`; `END_ROWS`.
- Helpers (in `scratchpad/L037/tools/` and `tools/long_film/L037/`, README updated): `insert_block37_s4.py`, `heroes37_s4.py`,
  `facts/stage4_block.py`, `items/stage4_items.py`, `cuekinds37.py`, `camcmp37.py`, `pixcmp37.py`, `mix_check35.py` (WT= threads),
  `measure_desc37.py`, `review37.py`, `endcheck35.py`.

### Rebuild (stage 4's commands)
```bash
cd /home/user/money-channel
P=films/L037_retirement_number; S=.claude/skills/cinematic-film/scripts
MIX="--music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4"
python3 $S/render.py --project $P --cues                       # sfx_cues.json (finale._sound builds the list)
python3 $P/make_score.py                                       # audio/score.wav
rm -f $P/audio/sfx.wav                                         # the first mix: voice + score only, for the guard's stem
python3 $P/mix_final.py --project $P $MIX --stems              # audio/mix_music.wav (the ducked score)
python3 $P/make_sfx.py                                         # audio/sfx.wav (24-bit; + the word guard -> sfx_cues_final.json)
python3 $P/mix_final.py --project $P $MIX --stems              # audio/mix.m4a (then rm $P/audio/duck_key.wav)
nohup setsid python3 $P/render_final.py 3 > render.log 2>&1 &   # the 30 chunks, resumable; joins + muxes -> out/final.mp4
python3 $P/burn_captions_end.py --project $P --video out/final.mp4 --audio audio/mix.m4a --style highlighter \
    --out out/final_captions.mp4 --workers 3
python3 $P/burn_captions_end.py --project $P --srt-only --out out/captions.srt
python3 tools/film_spec.py $P
```
(`tools/film_build.sh ... final` would drop this film's sounds, the score, the mix's steady duck key, the end-screen caption
placement and the caption fixes, and its `fetch_commons.py credits` would overwrite credits.md.)

## Done (stage 1, 30 Dec 2026)

- `facts.py`: a header (the care rules, the layout of the file), the research file's docstring VERBATIM (every source tag
  [BENGEN-1994] [TRINITY-1998] [TRINITY-1999] [TRINITY-2011] [AAII-2008] [PFAU-2015] [PFAU-2010] [MONEY-2025]
  [MSTAR-2021..2026] [BLOOMBERG-2026] [THINKADVISOR-2026] [WB-CPI] [FRED-CPI] [PIB-CPI-2025] [MOSPI-CPI-NOV2026] [RBI-FIT]
  [SRS-2016-20] [WHO-GHE] [BT-SWR-2025] [SARAOGI-2022] [RAJU-SARAOGI-2024] [BT-EPS-2025] [PLFS-2024] [COMMONS]), then
  **lines 197-754 of the research file copied VERBATIM between the ==== markers: THE MODEL BLOCK** (BENGEN*, TRINITY*,
  MSTAR*, CPI_*, SRS, WHO_E60, INDIA_SWR_*, EPS95, LEVERS, the worked examples and functions, every derived value,
  TRUE_SCALE, every assert, TITLE_IDEA / TITLE_ALTERNATES, TIME_SENSITIVE, LEFT_OUT, CARE, STORY, PHOTOS; checked equal
  line by line by `assemble_facts37.py`). Below it the stage-1 **FILM BLOCK** (all asserted): formatters `grp()` / `inr()`
  / `usd()` / `lakh_s()` / `crore_s()`; dated source labels (`SRC_*`); honesty labels; THE UNIT (`UNIT_S`, `UNIT_IN`,
  `UNIT_US`, `GLASSES_A` 25, `GLASSES_B` 33⅓, `GLASSES_B_TOP` 28.6, `GLASSES_GAP` 8⅓); every on-screen string of chapter 1
  (`HOOK_Q`, `ROW_A_*`, `ROW_B_*`, `GAP_*`, `LOOPS`, `PAPER_*`, `TEST_*`, `RULE_*` (₹6.00 / 6.36 / 6.74 lakh), `HOW_QUOTE`,
  `RES_*` (40 / 10 / 33, 1966, 4¼%: 28), `SAFE_QUOTE`, `TRIN_*` (the 5 x 5 table, 95%), `NEXT_II`); the voice's figures for
  chapters II-VI asserted now (`MULT_S`, `ZERO_REAL_YEARS`, `REAL_NEEDED_S` +1.3%, `REAL_3_S` −0.7%, `US_1PT` 28.5 /
  `US_2PT` 33.6; `SEQ_*` (year 23, ≈ $1.8 MILLION, nearly 70%, about 4%, more than 25%); `MSTAR_RATES`, `MSTAR_GLASSES`,
  `FEES_S`, `H35_S`, `BENGEN_NOW` 4.7, `PFAU_S` 4 of 17; `INFL_IN_S` 6.1% / `INFL_US_S` 2.6%, `BILL_IN_Y30_S` ≈ ₹2.7 LAKH /
  MONTH, `BILL_US_Y30_S` ≈ $94,000, `WORKED_4` (29, 88), `WORKED_3` (3.2, 56), `SWR_X_S` ≈ 29–33×, `E60_S` 18.3, `TAIL_S` 26,
  `COUPLE_S` 45, `EPS_SHARE_S` 60; `CUT_S` (5, 20), `FLEX_MAX_S` 5.7, `OTHER_INCOME_S`, `LESSONS` / `LIMITS` (drafts: stage 4
  re-words any that repeat 3+ spoken words)); `CHAPTERS` (the J plates), `PAYOFF` (the U plates: drafts; a later stage
  may override one with `PAYOFF_OVERRIDE` in its own block), `LEGEND`. `python3 films/L037_retirement_number/facts.py`
  re-runs every assert. (The FILM BLOCK's source is `tools/long_film/L037/facts/film_block.py`; later stages add their
  blocks directly at the END of facts.py, above the "later stages" line, and never re-run the assembler.)
- `script.json`: 110 lines in 6 takes, `text` / `spoken` / `hero` / `typed` / `gap_after`, and 14 `fact_notes` (no new
  research, care, a source note per line group with tag, date and URL, the arithmetic, chronology, rule 5, the
  pronunciation test). Lint: **0 warnings**; `beats.md` timed (7:31.6). Written by `make_script37.py` (text / spoken /
  gap; do NOT re-run), hero / typed by `heroes37.py` (lines 1-25 = what chapter 1 builds, 26-110 = stage 1's PLAN marked
  "PLAN": refine them with your own heroes37_sN.py), fact_notes by `notes37.py`.
  **Story** (time only moves forward after the hook in chapter I; II-VI are an explainer whose years only go forward in
  `text`): THE HOOK (1-10: how much money do you need to retire?; count it in years of spending, ₹50,000 a month = ₹6
  lakh a year; the famous answer 25 years' worth = ₹1.5 crore ($40,000 a year -> $1 million, a separate US example);
  studies of India as much as 33 years' worth = ₹2 crore; the gap ₹50 lakh; **OPEN LOOP A** "built from one country's
  history: which years almost broke it?" (-> III); **B** "one researcher's number for India is lower than 4%: why?"
  (-> V); **C** "three things matter more than the number" (-> VI)) · I WHERE 4% CAME FROM (11-25: Bengen's paper, Oct 1994;
  51 start years from 1926, half stocks / half Treasury notes, real US returns and inflation; year one 4% of the starting
  pot, then last year's amount plus inflation, not 4% of what's left; never under 33 years; worst start 1966; 4¼% could
  run out in 28; 3% "absolutely safe, to the extent history is a guide"; Trinity, 1998: 95% of past 30-year periods with
  half in stocks; a count of the past, not a promise; "so where does 25 come from?") · II THE 25× SHORTCUT (26-40: 1 ÷ 4% =
  25; 29× at 3.5%, 33× at 3%; the hidden assumption: returns = inflation -> exactly 25 years, not 30; needs +1.3% a year
  above inflation; $ twin 28.5 / 33.5 years; the rule spends capital; 3% lasts 30 even slightly below inflation; markets
  aren't steady) · III THE ORDER OF RETURNS (41-58: two retirees, $1M, $40,000 + 3%, the same 30 returns in opposite order:
  empty in year 23 vs ≈ $1.8M; early losses hurt most; Bengen's "logical fallacy"; Morningstar: nearly 70% of failures had
  lost money by year 5, after five good years only about 4%; the worst start year: prices +25% in five years, yet 33 years;
  pays A) · IV WHAT RESEARCHERS SAY NOW (59-71: Morningstar 3.3 / 3.8 / 4.0 / 3.7 / 3.9, Dec 2026 4.1% a record; yields up ->
  up, valuations high -> down; 30 years, 9 in 10, 40% stocks, no taxes or fees, 1% fees 3.9 -> 3.4; 35 years 3.5%; Bengen now
  4.7%; 4 of 17 countries) · V INDIA (72-86: 6.1% vs 2.6%; ₹50,000 -> ≈ ₹2.7 lakh a month by year 30, $40,000 -> ≈ $94,000;
  ₹1.5 crore at 4% runs out in year 29 / age 88, ₹2 crore at 3% holds ≈ ₹3.2 crore at 90 (≈ ₹56 lakh today); Saraogi: nearly
  a third ran out early; Raju & Saraogi 3-3.5% = 29-33×; 18 more years on average but one in four past 85, a couple close to
  a coin flip; EPS-95: more than half under ₹1,500 a month; pays B) · VI THE LEVERS AND THE LESSON (87-107: flexibility
  (Bengen's 5% cut -> 20% more; Morningstar up to 5.7%; the trade-off; spending is what a retiree controls), other income
  (₹1 lakh a year = ₹25 lakh less pot; $10,000 = $250,000), guaranteed income (pension, annuity; Social Security's yearly
  raise); know your spending; 25× is a starting estimate; check the assumptions; in India higher inflation and a long life:
  a lower start or more flexibility; start early; review yearly; the limits; "a rule of thumb, not advice for anyone"; pays
  C) · FINALE (108-110: "Twenty-five years of spending, or thirty-three. The difference is inflation, time and
  flexibility. And it all starts from one figure: what you spend in a year."). Cut from the researcher's STORY: the Trinity
  2011 update, Bengen's 6% odds and 1929 portfolio fall, the 10-year yield figures in the voice (screen only, stage 3),
  the 40-year horizon, actual-spending 4.8-5%, historical 4.4 / 4.7%, the long-term-care shock, the Nov 2026 CPI months,
  the RBI / Fed targets (screen only if wanted), Bengen's 2006 4.15 -> 4.58.
- **Voice: Chatterbox** (see "The voice": built, checked, line 31 re-voiced, FROZEN).
- `meta.json`: title (49 characters), `title_alternates`, description **2,355 bytes before photo credits and chapters**
  (summary with search phrases; notes: how the rule works, illustrations with their assumptions and the separate $ / ₹
  households, every computed figure, dated research and the year-ahead report names, RECREATION pages; short sources
  with dates; no product named; taxes / fees / health costs vary; `F.DISCLAIMER` verbatim: "For education only. Not
  financial advice. Past results don't guarantee future returns."; 5 hashtags); as `pipeline/upload.py` `build_body`
  builds it with 0 photos and the 19 chapters: **3,308 bytes** (limit 5,000). Tags (16), localizations es / pt / hi /
  id / de / fr (titles 48-59 characters; Hindi in Devanagari with 4% rule / Bengen / Trinity study / Morningstar in Latin
  script), `sources` (10, with URLs), `disclaimer`, `care`, `photos` (none), a thumbnail block (the real thumbnail is the
  hook frame: `thumb_t` 1.6 s, before the honesty line appears at E(1) + 0.3 = 2.16 s; stage 4 decides on the render and
  LOOKS at the png), `pillar` **money_math**, `currency`, `airs`, YouTube chapters as `{"title", "line"}` (19, the first at
  line 1, the shortest 11 s), `end_screen` {start 435.561, end 451.561, after line 107}, `lead` 0.4, `tail` 6.586 (set by
  `set_tail37.py`). Generator: `make_meta37.py` (re-run after any timing change: it measures the description).
- `photos.json` + `assets/`: **no photos** (the world is drawn; none of the research file's leads earns a place); 7
  recreations listed (R0 the world, R1 the unit, R2 the title page, R3 / R4 Bengen's two sentences, R5 the sorted 51 results,
  R6 the Trinity grid). `credits.md` is a draft. Later stages may add 0-4 credited photos only if one truly serves a station.
- `LAYOUT.md`: the world, the accent, the unit, the type, the geometry, the stations per chapter (a plan for II-VI with the
  open loops, the callbacks), the turns, the finale and the end screen.
- `scene.py` (the scaffold: the look, the board (`items.ShelfBoard`), the window light, the caption mask (`BoardBand`,
  top 0.80), the honesty line (`items.Disclaimer`), the U-plate payoffs (`PayoffPlate` + `Flash`; `F.PAYOFF_OVERRIDE`
  honoured), the J numerals (`NumeralLit`), the turns (down beside the ladder at zoom 0.50), placeholders, the placeholder
  finale with the end-screen composition), `items.py` (this film's items; the docstring lists them), `probe_ch.py`
  (contact sheet per chapter; `L037_PROJECT=<dir>` probes a scratch copy), `fonts/` (LICENSES.txt), `credits.md` (draft).
- **Chapter 1 complete**: `chapters/ch01.py`, lines 1-25. See below.

### What chapter 1 contains (`chapters/ch01.py`, shelf 1, running RIGHT, stations 1A..1F at x = 0 ... 27,000)

- **A (lines 1-6), frame 0** (zoom 0.872 easing to 0.884): HOW MUCH DO YOU NEED / TO RETIRE? (Fraunces 155, the second line
  gold); ILLUSTRATION · $ AND ₹ ARE SEPARATE EXAMPLES; the unit card ONE GLASS = ONE YEAR OF SPENDING (title lit from frame
  0; ₹50,000 / MONTH = ₹6 LAKH / YEAR and OR A US EXAMPLE: $40,000 / YEAR lit on "fifty"); TRUE SCALE, one glass size: row A
  on an oak ledge = 25 hourglasses (THE 4% RULE · 25× · ₹1.5 CRORE, pinged on "twenty" / "point", the row glows), row B on
  the shelf = 33⅓ hourglasses (the last a third full; INDIA STUDIES: 3% · 33⅓× · ₹2 CRORE, pinged, the row glows); · $1,000,000
  lands on "million"; on "Studies" the note RAJU & SARAOGI · 2024 / WORKING PAPER: 3–3.5% / TICK: 3.5% = 28.6× and a tick on
  row B at 28.6 glasses; on "gap" 8⅓ GHOST glasses appear at row A's end with a gold bracket, THE GAP, and ₹50 LAKH lands on
  "fifty". Everything but the lit things is on screen at t = 0 (the honesty line arrives at 2.16 s).
- **B (lines 7-10)** THREE OPEN QUESTIONS · TESTED ON US HISTORY (the second lit on "history"): three hourglasses LYING ON
  THEIR SIDES in oak cradles (`items.LyingGlass`, sand resting along both bulbs), brass discs A B C; three cream cards
  QUESTION A / B / C laid out pale on arrival, each lit on its word with its question (A "broke": WHICH START YEARS / NEARLY
  FAILED? / ANSWERED IN III; B "lower": WHY DOES ONE INDIAN / STUDY LAND BELOW 4%? / ANSWERED IN V; C "matter": THREE LEVERS
  THAT COUNT / FOR MORE THAN 25× OR 33× / ANSWERED IN VI). **Stages 2-4 answer them by standing up a NEW
  `LyingGlass(x, y + SHELF_Y, 460, 1000, t_in, "A", lit_t=..., stand_t=...)` at 3F / 5C / 6A (it turns upright, glows and
  its gold sand starts to run) and ringing it; 1B's glasses stay lying (`ctx.loops`).**
- **C (lines 11-14)** pushed in (zoom 1.28) on the RECREATION title page (OCTOBER 1994 / Journal of Financial Planning /
  Determining Withdrawal Rates Using Historical Data / WILLIAM P. BENGEN; RECREATION · AS PUBLISHED), the title
  highlighted on "paper", the name on "Bengen"; the pull-back reveals HOW HE TESTED IT and the oak ruler; 51 lands on
  "fifty-one" (START YEARS / ONE RETIREMENT EACH) while the ruler's 51 notches light from 1926 to 1976; the card HALF US
  STOCKS · HALF US TREASURY NOTES / REBALANCED / DATA: IBBOTSON 1992 YEARBOOK (US) on "half".
- **D (lines 15-17)** THE RULE, YEAR BY YEAR · ILLUSTRATION · 6% INFLATION ASSUMED (INDIA 2000–2024: 6.1%): the pot (a tube
  graduated in 25 years of spending; THE POT · 25 YEARS OF SPENDING / ₹1.5 CRORE AT THE START); on "four" sand pours into
  YEAR 1 (₹6.00 LAKH lands), on "last" into YEAR 2 (₹6.36 LAKH, +6% arrow), on "inflation" into YEAR 3 (₹6.74 LAKH); the three
  measures share one scale; the pot's level drops by each withdrawal; Bengen's sentence on a RECREATION page, its first and
  last lines highlighted on "After" and "plus"; on "Not" the card 4% OF WHAT'S LEFT / A DIFFERENT METHOD, struck through on
  "whatever" (the one red pen line: a correction).
- **E (lines 18-21)** AT 4%: HOW LONG THE MONEY LASTED · 51 START YEARS, SORTED BY RESULT (NOT BY YEAR): 51 tubes fill in a
  wave on "result" (`items.TubeRow`, 22 px per year): 40 to the chart's 50-year top (40 REACHED THE CHART'S 50-YEAR TOP), 10
  with a pale dashed 33-50 band (10 MORE: 33 TO 50 YEARS / (HEIGHTS NOT GIVEN) — honest: the text gives only the count at
  the cap and the shortest), the shortest at 33 ("33" on "thirty"); the dashed 30-YEAR goal line (30 YRS / 50+); the
  shortest ringed on "sixty": 1966 / THE SHORTEST · 33 YEARS; a pale dashed tube at 28 on "twenty": 4¼%: 28 YEARS / IF THE
  PAST REPEATED; Bengen's "absolutely safe" sentence on a RECREATION slip (BENGEN · 1994 / RECREATION) highlighted on
  "absolutely" / "guide".
- **F (lines 22-25)** TRINITY UNIVERSITY / SHARE OF PAST 30-YEAR PERIODS THAT LASTED: an oak tray of 25 small tubes
  (`items.PctGrid`, the 1999 update's Table 2: rows 100% STOCKS / 75 / 25 / 50 / 50 / 25 / 75 / 100% BONDS, columns 3-7%,
  WITHDRAWAL: / STOCKS / BONDS) fills on line 22; on "four" the 4% column is framed gold and the rest dims; its values 98% /
  100% / 95% / 74% / 19% appear on "survived"; on "ninety" the 50/50 cell is ringed and 95% lands (4% START · HALF STOCKS /
  THE 1998 STUDY); the card COOLEY, HUBBARD & WALZ / AAII JOURNAL · FEB 1998 / GRID: THEIR 1999 UPDATE, / US DATA 1926–1997;
  on "count" 43 PAST PERIODS COUNTED / NOT A FORECAST; on "come" NEXT: II · THE 25× SHORTCUT (top right) and the gold arrow
  out RIGHT; the station sinks back (Veil 0.30) at E(25) + 0.1. Last key E(25) − 0.15.
- Then scene.py's turn: the payoff is sign-written into U1 at E(25) + 0.30 (STOP I · WHERE 4% CAME FROM / BENGEN: NO PAST
  START RAN OUT BEFORE 33 YEARS / A RULE FROM US HISTORY, the last line gold), held, the camera slides down beside the
  ladder to J2 (II · THE 25× SHORTCUT · AND ITS HIDDEN ASSUMPTION), whose numeral is re-painted gold at L(26) − 0.30;
  chapter 2 lands on 2A (a placeholder until stage 2).

### Checked (stage 1; final code, final timing, words.json)

- `out/contact_ch01.jpg` (frame 0 and a still per line at its landed moment); `out/strips_ch01.jpg` (every move: 1A->1B,
  1B->1C, the 1C push-in pull-back, 1C->1D, 1D->1E, 1E->1F (6 frames each) and 1F->U1->J2->2A (8 frames): no empty frame —
  uprights, props and shelves pass by; the turn shows the payoff written, the ladder, J2); 1080p stills looked at full size
  (`scratchpad/L037/f_21.9.jpg`, the hook at its gap moment; `s_1a.jpg` 1B); the 720p draft with the voice
  **`out/draft_ch01.mp4`** (0-104.5 s, 3 workers, about 280 s) and frames pulled from it at the hit words
  (`out/draft_ch01_frames.jpg`).
- `checks37.py films/L037_retirement_number 0 100.8 0.25`: **0 findings** (no text closer than 5 % to a side or 7 % to the
  top in a hold, nothing readable under the 74 % line, no text under 20 px caps at 1080p, no overlaps). `make_beats.py`:
  0 warnings. `rule437.py films/L037_retirement_number 1 25`: only the accepted exceptions (line 1's title question; the
  RECREATION quotes of line 21). `python3 films/L037_retirement_number/facts.py`: every assert passes.
- Fixed after the passes: the first open-question objects (linen drapes over glasses) read as GRAVESTONES — replaced by
  hourglasses lying in cradles; the honesty line (two lines, top right) collided with top-right content — now one line at
  3.3-5.3 % and all content below 7 %; the hook question sat in the top margin (smaller, lower); the unit card's title was
  unreadably pale at frame 0 (`Card(title_lit=True)`); 1B's cards were blank on arrival (now QUESTION A/B/C laid out pale);
  1C's empty right half while the page was discussed (now a push-in on the page, the pull-back reveals the test); RecPage
  headers / footers ran off their pages and were under 20 px (shorter, 72-76); 1D's three measure labels overlapped (wider
  spacing, 88); camera centres that wandered ±400 pushed 5 %-edge type out (centres now within ±40 of each station, the
  spotlight follows the hero instead); several notes under 20 px (re-worded into 2-3 short lines); rule 5: STUDIES OF
  INDIA, WHICH YEARS ALMOST, WHAT MATTERS MORE, BUILT FROM ONE COUNTRY'S, YEAR 1: 4% OF THE STARTING POT, US RETURNS AND
  INFLATION, THE WORST START re-worded; the ledge's brackets looked like pennants (now brass L-brackets).

## Unsure (stage 1)

- **The look**: THE HOURGLASS SHELVES is new for the channel. An hourglass stands for money here (a year of spending), not
  for a life; the narration never says "hourglass" and nothing runs out "dramatically". The owner may want to look at frame
  0 (`out/contact_ch01.jpg`), 1B and the turn.
- **The honesty line fixed in the frame** (top right, whole film) is my reading of "on screen throughout the money
  sections"; it is small (20 px caps) and leaves frame 0 clean. Stage 4 may end it earlier or restyle it.
- **The hook's "Studies of India suggest as much as thirty-three"**: 33× is the far end of Raju & Saraogi's 3-3.5% (28.6-33.3×),
  and the note on screen gives the range and the 3.5% tick.
- **1E** shows Bengen's results SORTED (40 at the cap / 10 between / the shortest) because only the count at the cap and the
  1966 height are in the text; the 10 are a pale band labelled HEIGHTS NOT GIVEN.
- **1D** shows only withdrawals leaving the pot (no growth drawn in 1D; chapter II adds the growth).
- **Photos: none.** The brief allowed 0-4; nothing in the leads (benches, an hourglass photo, coins, couples, price signs)
  earned a place in a drawn world.
- **Voice, accepted by sound** (see "The voice"): Bengen heard "Bengan / Bingen / Bangin" (51, 56, 89: the vowel; the
  possessive "Bengen's" was avoided in the script after the name test), Saraogi "Sarogi / Saruhogi" (79), Rajan Raju "Raj on
  Raju" (80), crore "core" (77), "Two:" heard "to" (93, a homophone). Stage 4 should listen once to lines 51, 80 and 89 in
  the mix.
- `pipeline/briefs/looks_used.txt` was NOT edited (pipeline is read-only): add "THE HOURGLASS SHELVES: an oak shelving wall
  seen straight on in late window light, bottle-green plank backs, brass label rails, hourglasses of gold sand (1 glass = 1
  year of spending), measuring tubes, a ladder turn (L037)" when the film ships.

## Done (stage 2, 30 Dec 2026): chapters II-III

- `chapters/ch02.py` (shelf 2, y 3,000, travelled LEFT: 2A..2F at x = 27,000 ... 0) and `chapters/ch03.py` (shelf 3, y 6,000,
  RIGHT: 3A..3F at x = 0 ... 27,000); each module's docstring lists its stations. All six bays of each shelf are used; every
  station is laid out on arrival (ghost glasses and racks, face-down cards, empty tubes, "?" figures) and lit on the words.
  Stations are glass-and-sand objects that move: a brass block that turns upside down, racks that fill, glasses that run
  down one a year over a year ruler, dashed empty slots, growth sand falling from a brass rail, $ tubes lying in chocks,
  return cards that turn face up and slide end for end, pots drawn as racks that drain or grow in step with a year cursor,
  glasses losing a fifth of their sand and being sold, 1,000 trial tubes, a thermometer, 1E's tube, a lying glass stood up.
  Cards only for labels (THE HIDDEN ASSUMPTION, RETURNS: SAME ...) and the RECREATION page.
- **Camera moves that reveal**: 2B ARRIVES pushed in (zoom 1.22) on a card lying face down; it turns over on "assumption"
  (THE HIDDEN ASSUMPTION) and the pull-back on "twenty-fifth" reveals the 25 glasses, the year ruler and "?? YEARS". 3D holds
  the selling picture for line 50, then pushes in (zoom 1.15) on Bengen's sentence for line 51 (the station's head / note
  fade out first so nothing is cut at the top). Every other station holds at 0.885-0.890 with the spotlight following the
  hero (camera centres within ±20 of the station).
- `facts.py` **STAGE-2 BLOCK** (lines 1054-1230 between `# >>> STAGE-2 BLOCK BEGIN` / `# <<< STAGE-2 BLOCK END`, above the "later
  stages" line; written by `tools/long_film/L037/insert_block37_s2.py` from `tools/long_film/L037/facts/stage2_block.py`, which
  asserts that everything outside the block is byte-identical to stage 1's facts.py, md5 2e45f704...; re-running it replaces
  the block in place). Names start `S2_` / `S3_` (+ `NEXT_III`, `NEXT_IV`, `MSTAR_TRIALS`, `MSTAR_SUCCESS_MIN`). Every figure is
  computed and asserted: 4 ÷ 100 = BENGEN_RATE, 1 ÷ 0.04 = 25; the racks 25 / ≈ 28.6 / 33⅓ (MULT); 1/25 = 4%; ZERO_REAL_YEARS 25;
  annuity_due_factor(+1.31%, 30) = 25 and (−0.71%, 30) = 33⅓ (so the pictures are true); growth glasses 5 = 30 − 25; lost
  glasses 3⅓ = 33⅓ − 30; US_1PT / US_2PT ≈ 28.5 / 33.6 YEARS with 4% / 5% steady returns vs 3% inflation; the withdrawals
  $40,000 / $41,200 / $42,436; the pots in $40,000 glasses year by year from SEQ_A / SEQ_B (A 19.2 after year 1 ... 0 in year 23;
  B 75.1 after year 27, 45.8 = ≈ 46 after year 30); 1¼ glasses sold = 1 / 0.8; Morningstar's 1,000 trials / at least 900 pass
  (the research file's [MSTAR-2025] method line, asserted = 90%); "NEARLY 70%" and "ABOUT 4%" derived from SEQ_FAIL_S /
  SEQ_GOOD5_S as facts.py words them; "MORE THAN +25%" from SEQ_1966_S. The MODEL BLOCK, stage 1's FILM BLOCK and its
  asserts are untouched. `python3 films/L037_retirement_number/facts.py`: every assert passes.
- `items.py`: new items at the END ("stage-2 items", listed in the docstring): `BrassWeight`, `FlipCard`, `DashSlots`,
  `YearRuler`, `HTube` (chocks or brass clips), `ReturnStrip`, `PotRack`, `KeyGlasses`, `Thermometer`, `TrialGrid`, `SandRail`
  (+ helpers `_keyed`, `_engraved`); `FracTxt.texts_for_check` also reports a lone fraction (whole="") in the serif face.
  Nothing existing was changed otherwise (chapter 1 renders identically).
- `script.json`: hero / typed of lines 26-58 rewritten to what the chapters build (`tools/long_film/L037/heroes37_s2.py`,
  which asserts id / text / spoken / gap_after of all 110 lines against the voiced copy), then `make_beats.py`: 0 warnings.
  The voice files are untouched (md5s equal `tools/long_film/L037/voice_hash.txt` for the takes, narration, timing, words).
- `photos.json` recreations **R7** (chapter II's drawn illustrations), **R8** (the two example retirees as labelled shelves, the
  same 30 returns, the pots; 3D's selling picture), **R9** (3D's Bengen sentence, exact, RECREATION), **R10** (3E's 1,000 trial
  tubes: the 100 that run dry are a schematic of the 90% threshold), **R11** (3F's thermometer and the stood-up glass A).

### What chapter 2 contains (`chapters/ch02.py`, shelf 2, running LEFT)

- **2A (26-28)** FROM A RATE TO A MULTIPLE · COMPUTED · MULTIPLE = 1 ÷ STARTING RATE · 1 GLASS = 1 YEAR'S SPENDING (F.UNIT_S
  re-worded: line 27 says "year of spending"). A heavy brass block engraved 4 over 100 stands on row 1's ledge; on "upside
  down" it lifts, rolls over 180° and sets down: the figures ride upright and swap (100 over 4); 4% = 4 ÷ 100 (static) and
  1 ÷ 0.04 = ?? -> 25 on "twenty-five" (gold, pinged, the block glows). Three racks of glasses on ONE scale (84 px pitch),
  laid out as ghosts with "?" labels: 4% · 25× fills on "shortcut"; ?.?% -> 3.5% on "Three", ≈ 28.6× and its rack on
  "twenty-nine"; 3% and 33⅓× (Land "33" + a serif ⅓×) and its rack on "thirty-three"; a dashed gold line at the end of
  glass 25 through all three racks.
- **2B (29-32)** HOW LONG 25 GLASSES LAST · ILLUSTRATION · ONE GLASS = ONE YEAR OF SPENDING. Arrives pushed in on a face-down
  card (linen back, brass "?"); on "assumption" it turns over: THE HIDDEN ASSUMPTION (subs RETURNS = INFLATION / NO REAL GROWTH ·
  NO TAX OR FEES lit on "keeps"). Pull-back: 25 full glasses on the shelf over an oak year ruler (notches 1-30, YEAR 1 · 5 ...
  30), "?? YEARS" top right. Glass 1 runs on "twenty-fifth" (ONE GLASS = 1/25 OF THE POT AT THE START; VALUED AT TODAY'S
  PRICES on "today's"), glasses 2-25 run one a year from "keeps" to "twenty-five" with the ruler's notches lighting in step;
  on "Not" five dashed EMPTY slots for years 26-30, NOT 30 and YEARS 26–30: NOTHING LEFT; 25 lands on "Twenty-five".
- **2C (33-36)** WHAT GROWTH ADDS · ILLUSTRATION · STEADY RETURNS, COMPUTED · ONE GLASS = ONE YEAR OF SPENDING. ONE year scale
  (80 px a year) for the glasses AND the tubes: the 25 glasses + 5 dashed slots on a ledge under a brass sand rail; on
  "keeps earning" + GROWTH ON THE MONEY STILL IN THE POT and growth sand trickles into every glass, then the five slots fill
  one by one; ≈ +1.3% A YEAR ABOVE INFLATION on "one point three". Axis 0-35 under the row, a dashed gold line at 30. $ EXAMPLE ·
  $1M · $40,000 + 3% A YEAR (3% INFLATION ASSUMED): two tubes lying in chocks on the same scale fill: 1 POINT ABOVE (on "one")
  ≈ 28.5 YEARS (on "twenty-eight"); 2 POINTS ABOVE (on "Two") ≈ 33.6 YEARS (on "thirty-three").
- **2D (37-38)** CAPITAL, NOT JUST GROWTH. THE 4% RULE: 30 glasses on a ledge all run down on "capital" (EMPTIED TO ZERO);
  · 25 + 5 FROM GROWTH and a bracket FROM GROWTH under glasses 26-30 on "growth". Below, 33⅓ ghost glasses light on "three"
  (3% START · 33⅓ GLASSES), a dashed 30-year line draws on "thirty" (30 YEARS), and on "trail" the last 3⅓ dim under a
  bracket: ≈ −0.7% REAL A YEAR · STILL 30 YEARS (COMPUTED: 33⅓ glasses pay 30 years at −0.71% real).
- **2E (39)** REAL YEARS ARE UNEVEN · YEARLY RETURNS · ILLUSTRATION · NOT DATA: twelve tall return cards at the steady height
  (a dashed THE STEADY ASSUMPTION line); on "not" their bars jump to uneven heights (`F.S2_UNEVEN`, a shape: no figures).
- **2F (40)** SAME CARDS, ANOTHER ORDER: the uneven cards twice (ONE ORDER / REVERSED), the lower strip slides end for end
  just after arrival; ORDER > AVERAGE on "matter", AVERAGE: UNCHANGED on "average"; NEXT: III · ORDER OF RETURNS (top LEFT; not
  "the order of": line 40 says it) and the gold arrow out LEFT; Veil 0.30 at E(40) + 0.1. Last key E(40) − 0.15.
- Then scene.py's turn: U2 (STOP II · THE 25× SHORTCUT / AT RETURNS = INFLATION, 25× LASTS 25 YEARS / GROWTH STRETCHES IT),
  down the ladder to J3.

### What chapter 3 contains (`chapters/ch03.py`, shelf 3, running RIGHT)

- The 30 return cards (`items.ReturnStrip`): 3 wide loss cards (ids 0-2: −20% −10% −6%) and 27 narrow gain cards (+8%), gold
  bars up for gains, pale bars down for losses; A's order = ids 0..29, B's = reversed. Every ch3 illustration station carries
  ILLUSTRATION · SAME 30 RETURNS IN OPPOSITE ORDER · NOT REAL DATA. The retirees are two labelled shelves (RETIREE / A, B): no
  people, faces, ages or genders.
- **3A (41-44)** TWO RETIREES: two ledges with face-down strips; on "million" 25 glasses fill ($1M EACH = 25 GLASSES OF
  $40,000); on "forty" the first withdrawal glass ($40,000 IN YEAR 1), on "three" two slightly taller ones ($41,200 / $42,436,
  +3% arrows; THEN +3% A YEAR); on "thirty" both strips turn face up in a wave (bars only: the figures are not spoken yet);
  AVERAGE: 6% A YEAR on "averaging"; on "order" B's cards slide end for end (0.75 s, arcing). The camera holds to E(44) + 0.15.
- **3B (45-47)** RETIREE A: THE LOSSES COME FIRST · WITHDRAWALS: $40,000, THEN +3% A YEAR · 1 GLASS = $40,000. A's strip over
  A's pot (`items.PotRack`, 25 glasses of $40,000). The loss cards get their figures and the year cursor on "twenty" / "ten" /
  "six" while the pot drains (25 -> 19.2 -> 16.35 -> 14.37 glasses; emptied glasses show their sand run down); +8% × 27 (a
  bracket over the gain cards) on "eight"; the cursor runs on card by card, the pot draining in step, from "twenty-seven" to
  card 23 on "twenty-three": YEAR ?? -> YEAR 23 · THE POT IS EMPTY; cards 24-30 dim (never reached).
- **3C (48-49)** RETIREE B: THE LOSSES COME LAST. B's strip (figures visible: spoken in 3B) over B's pot (a rack of 78 = 3 x 26):
  the cursor runs the 27 gain years in step with the pot rising to 75 glasses, then the three losses on "bad" / "years" /
  "last" (-> 45.8); ≈ $?.? MILLION -> ≈ $1.8 MILLION, ≈ 46 GLASSES OF $40,000 · COMPUTED on "one point eight"; A: EMPTY IN YEAR
  23 beside it; three cards RETURNS: SAME · AVERAGE: SAME · ORDER: REVERSED, laid out pale and lit on "returns" / "average" /
  "order" (three strings: one would type line 49).
- **3D (50-51)** WHY THE ORDER MATTERS · ILLUSTRATION · A 20% FALL IN YEAR 1, THEN A RECOVERY. Right: six glasses lose a fifth
  of their sand on "hurt" (PRICES −20%); on "sell" glass 1 empties and glass 2 gives a quarter of its sand into a one-year
  measure (1¼ GLASSES SOLD / FOR ONE YEAR'S SPENDING; an arrow; 1 YEAR); on "never" the rest recover (PRICES RECOVER / THE SOLD
  SAND MISSES IT) while glass 1 stays a dashed outline. Left: Bengen's sentence (`F.BENGEN_Q["fallacy"]`, exact) on a RECREATION
  page (W. BENGEN · OCT 1994 / RECREATION · HIS WORDS), highlighted on "averages" (the average-returns line) and "logical" (the
  first line); the camera pushes in on it for line 51.
- **3E (52-54)** MORNINGSTAR · DEC 2025 · SIMULATIONS / PUBLISHED 3 DEC 2025 ("FOR 2026") · A RESEARCH SOURCE. 1,000 thin tubes
  in an oak tray fill on "simulations" (1,000 SIMULATED TRIALS / PASS = AT LEAST 900 END WITH MONEY LEFT); 100 scattered ones run
  dry and turn pale on "same". Two share tubes on brass clips (0-100%): THE TRIALS THAT RAN OUT: (lit at L(53)) NEARLY ??% ->
  NEARLY 70% on "seventy" (filled to 68%), INVESTMENTS DOWN BY YEAR 5 on "lost"; GAINS IN THE FIRST 5 YEARS: (on "After")
  ABOUT ?% -> ABOUT 4% on "four" (filled to 4%), LATER RAN OUT on "later".
- **3F (55-58)** WHEN PRICES JUMP EARLY: a thermometer of PRICES (pale column, not gold; +10/+20/+30% scale) rises from
  "Inflation" to just above 25, a gold mark at 25 on "twenty-five"; BENGEN'S HARDEST START / 1966 on "worst"; MORE THAN +??% ->
  MORE THAN +25% on "twenty-five", IN THE FIRST 5 YEARS on "first", MORNINGSTAR · DEC 2025. 1E's tube (22 px a year) fills to 33
  over a dashed 30 YRS line; EVEN SO: 4% LASTED on "Even", ?? YEARS -> 33 YEARS and "33" on "thirty-three", BENGEN · OCT 1994.
  **OPEN QUESTION A answered**: a NEW `LyingGlass(x + 1080, y + 800, 400, 860, ..., "A", stand_t=W(58, "almost") − 0.05)` stands
  up, glows, its sand runs; a gold Ring + Ping round it; the card QUESTION A / WHICH START YEARS NEARLY FAILED? / ANSWERED:
  STARTS LIKE 1966 (pale from arrival, lit as it stands). NEXT: IV · ESTIMATES, DATED (not "what researchers say": line 58
  asks it) and the gold arrow out RIGHT on "today"; Veil 0.30 at E(58) + 0.1. Last key E(58) − 0.15.
- Then scene.py's turn: U3 (STOP III · THE ORDER OF RETURNS / SAME 30 RETURNS: EMPTY IN YEAR 23, OR ≈ $1.8M / EARLY YEARS
  MATTER MOST), down the ladder to J4 (the ch4 placeholder).

### Checked (stage 2; final code, final timing)

- `out/contact_ch02.jpg` (24 stills: one per line + the turning block, the face-down card, the flip, the slots, the trickle,
  the run-down, the jump, the swap) and `out/contact_ch03.jpg` (34 stills: one per line + every landing and move); 1080p
  sheets of every station (`scratchpad/L037/hd_ch2a.jpg`, `hd_ch2b.jpg`, `hd_ch3a.jpg`); strips `out/strips_ch02.jpg` (the 1->2
  turn, every glide of II, the push-in pull-back, the 2->3 turn) and `out/strips_ch03.jpg` (the swap, every glide of III, the
  3D push-in, the 3->4 turn into the ch4 placeholder): every glide shows uprights, props and the next bay; the turns paint U1
  / U2 / U3 and re-paint J2 / J3 / J4 cleanly; no empty frame.
- 720p drafts with the voice: **`out/draft_ch02.mp4`** (100.8-157.4 s, 1,698 frames in 247 s on 3 workers) and
  **`out/draft_ch03.mp4`** (154.4-226.0 s, 2,148 frames in 245 s), and frames pulled from them 0.4 s after every hit word
  (`out/draft_ch02_frames.jpg`, 22; `out/draft_ch03_frames.jpg`, 32): every hit lands on its word. `out/draft_ch01.mp4` kept.
- `checks37.py films/L037_retirement_number 0 226 0.25`: **0 findings** (chapters 1-3 and the turns). `rule437.py ... 1 58`: only
  stage 1's accepted exceptions (line 1's title question; line 21's RECREATION quote). `make_beats.py`: 0 warnings.
  `python3 films/L037_retirement_number/facts.py`: every assert passes.
- Fixed after the passes: a hold shorter than 0.6 s dropped its end key so the camera left 2A during line 28 (holds now keep
  any end key 0.15 s after the start); 2C's growth glasses were staggered 0.52 s each (glasses 15-25 showed empty: two racks
  now); figure labels shown as readable ghosts before their words (3.5% / 28.6× / 33⅓× in 2A, 1 / 2 POINTS ABOVE, 3% START,
  $1M EACH, $40,000 IN YEAR 1, GAINS IN THE FIRST 5 YEARS, the 1,000 TRIALS lines, 25 + 5 FROM GROWTH) now show "?" or appear
  on their word; the loss-card figures overlapped (wider loss cards); a card sub under 20 px (re-worded); 2A's bottom row
  labels under the 74 % line; 2D's 30-year line crossed STILL 30 YEARS (labels moved left of it); 3D's 1 YEAR label hit THE SOLD
  SAND MISSES IT (shorter measure); 3D's push-in cut the head at the frame top (head / note fade before it); 3F's goal label
  crowded the tube (the tube moved right, 30 YRS as in 1E); rule 5: BENGEN'S WORST START YEAR (line 56 says "worst start year")
  -> BENGEN'S HARDEST START; 2C's note "... STEADY RETURNS · ONE GLASS ..." typed "steady returns one" (line 35) -> re-ordered.

### For stage 3 (and 4), from stage 2

- **Timing unchanged** (the voice is final). Chapter 4 starts at L(59) = 225.52 s; the 3->4 turn lands on J4 at L(59) − 0.45; the
  first key is due at L(59) + 0.45 .. 0.55 on 4A (x 27,000, y 9,000: shelf 4 travels LEFT, arrows out point left).
- **Loop A is answered in 3F** with a NEW `LyingGlass` (400 x 860, not 1B's 460 x 1000, so a card fits above it): stand_t on the
  word, `Ring(x, y + 800 − 430, 330, stand_t + 0.75, width=12, ry=520)`, `Ping(..., stand_t + 0.8, r=260)`, and a Card QUESTION
  X (pale from arrival, subs lit as it stands). Do the same for B (5C) and C (6A); 1B's glasses stay lying.
- **Callbacks now on screen**: (a) 2A's three racks (25 / 28.6 / 33⅓, 84 px pitch) and 2D's 33⅓ row for 5C's 3-3.5% band;
  (b) the **year ruler** (`items.YearRuler`, notches lit at their own times) and **PotRack** (a pot drawn year by year in
  step with a cursor) suit 5B's ₹ drawdown (year 29 / age 88; ₹3.2 crore at 90): keep the year labels in step with the glass
  being emptied; (c) **HTube** (lying tubes on one scale, chocks or brass clips) suits IV's six dated Morningstar estimates on a
  0-5% scale (never start at 3%) or 4C's 3.9 -> 3.4% fees; (d) **TrialGrid** (1,000 tubes) is Morningstar's 1,000 trials: 4C's
  "9 in 10" can re-use it (900 lit); (e) **Thermometer** suits 5A's inflation (6.1% vs 2.6%; pale column, no red); (f)
  **ReturnStrip** cards, **KeyGlasses**, **DashSlots**, **FlipCard** (a hidden assumption turned over: IV's "what it assumes"),
  **BrassWeight** (any fraction turned over: 4.1% -> 24.4×) are reusable.
- **Ghosts and figures**: a label that carries a figure must not be a readable ghost before its word: use `ctx.Land(...,
  fmt=lambda v: TEXT, spin_from=tin)` (the chapters' `land()` helper: "?" in place of digits until the word) or a Paint that
  appears on its word (no ghost). Ghost Paints only for words without figures.
- Rule 5 habits from stage 2: F.UNIT_S types "year of spending" (line 27 says it: 2A shows `S2_UNIT_ALT`); watch notes that
  end in a spoken word followed by UNIT_S ("steady returns · ONE GLASS" read as "steady returns one"); "the order of", "worst
  start year", "had lost money", "chance of running out", "what researchers say" are all spoken: re-word or split
  (three cards in 3C). rule437 strips digits, so "1 POINT ABOVE" passes while "POINT ABOVE INFLATION" would not.
- `hold()` in ch02 / ch03 keeps an end key whenever the hold lasts more than 0.15 s (ch01's needs 0.6 s): copy that version.
- New sound-cue kinds from stage-2 items for stage 4: "slide" (BrassWeight turning over, FlipCard, ReturnStrip turning face up
  and sliding end for end, LyingGlass standing), "sand" (GlassRow runs, PotRack draining, HTube / SandTube filling, Pour,
  TrialGrid's failures), "tick" (ReturnStrip cursor 0.12 per year: 23 + 30 quick ticks in 3B / 3C; Thermometer rising; TrialGrid
  filling), "pencil" (DashSlots), "pop" (cards). The 3B / 3C cursor ticks may want thinning in the mix.
- Speed: a 24-34-still contact sheet takes 6-8 s; checks37 over 0-226 s about 1 s; the 720p drafts ran on 3 workers at about
  2.5-3.8 fps per worker (logs `scratchpad/L037/draft_ch02.log`, `draft_ch03.log`).

## Unsure (stage 2)

- **2E / 2F are short holds** (line 39 is 1.8 s, line 40 2.9 s): 2E shows the bars jump on "not" and holds about 0.8 s more;
  2F's NEXT and arrow land about 0.6 s before the turn starts (as 1F's do).
- **3A's swap** (B's cards sliding end for end) bunches the cards in the middle for a moment while they cross (0.75 s, lift
  70): it reads as a reshuffle; an owner may prefer the strip turning as one piece.
- **3B / 3C's pots are fast**: B's 27 gain years pass in 0.6 s (the voice gives "Retiree B gets the same" for them); the
  figures land at once and the year cursor stays in step with the pot at every frame.
- **3E's 100 pale tubes** are a schematic of Morningstar's 90% threshold (at least 900 of 1,000 pass), scattered at fixed
  places; the report does not give their places, and "nearly 70%" is shown as a share of the failures without a count
  (R10 says so). The share tubes are filled to 68% and 4% as pictures; the figures are typed as facts.py words them.
- **3D's selling picture** (six glasses, 1¼ sold, a recovery) is a generic illustration of line 50 (1 / 0.8 = 1.25 is
  arithmetic on A's −20% year); "PRICES RECOVER" carries no figure on purpose.
- **3F's thermometer** rises smoothly to just above +25% (a picture of "more than 25%"); its +10 / +20 / +30% marks are a scale.
- **Glass A** stands at 400 x 860 (1B's lying glasses are 460 x 1000): the card above it needed the room.

## Done (stage 3, 30 Dec 2026): chapters IV-V

- `chapters/ch04.py` (shelf 4, y 9,000, travelled LEFT: 4A..4F at x = 27,000 ... 0) and `chapters/ch05.py` (shelf 5, y 12,000,
  RIGHT: 5A..5F at x = 0 ... 27,000); each module's docstring lists its stations. All six bays of each shelf are used; every
  station is laid out on arrival (empty tubes, '?' tags, ghost glasses, a lying glass, "?" figures) and things land on their
  words. First keys L(59) + 0.5 / L(72) + 0.5; last keys E(71) − 0.15 / E(86) − 0.15; 4F ends with the arrow out LEFT, 5F
  RIGHT, each with a `Veil` 0.30 at E + 0.1. ONE 0-5% scale (840 px tall, 151 px per point, never from 3%) for every rate
  tube in chapter 4 (4A, 4C, 4D, 4E): the estimates compare across stations.
- **Camera moves that reveal**: **4F** arrives pushed in (zoom 1.22) on one big glowing glass, THE US, and pulls back on
  "seventeen" (275.1 -> 276.1) to the 17 markets' glasses; **5D** pushes in (zoom 1.15) on the 100 tokens for "one in four"
  (334.1 -> 335.2: the head / note fade out first and come back) and pulls back on "couple" (338.3 -> 339.0) to reveal the
  couple's coin and tube (their labels wait off-frame until then). Every other station holds at 0.885-0.889 with the
  spotlight following the hero (camera centres within ±15 of the station).
- `facts.py` **STAGE-3 BLOCK** (between `# >>> STAGE-3 BLOCK BEGIN` / `# <<< STAGE-3 BLOCK END`, above the "later stages"
  line; written by `tools/long_film/L037/insert_block37_s3.py` from `tools/long_film/L037/facts/stage3_block.py`, which
  asserts that everything outside the block is byte-identical to stage 2's facts.py, md5 539c9d2e...; re-running replaces
  the block in place; backup `scratchpad/L037/s3/facts_stage2_backup.py`). Names `S4_*`, `S5_*`, `NEXT_V`, `NEXT_VI`. All
  computed and asserted: the six rates and their PUBLICATION labels from `MSTAR` (2021-22: the year only, since their months
  are SECOND; NOV 2023 / DEC 2024 / DEC 2025 / DEC 2026), the 0-5% scale, A RECORD (= max, `MSTAR_RECORD_2026`), the yields
  4.15% TO 5.01% (`UST10_2026`), NOV 2023 UP TO 4.0% / DEC 2024 DOWN TO 3.7% (their `why` fields asserted), the tags (30 years,
  900 of 1,000 = 9 in 10, `MSTAR[2026]["equity"]` 40%), 3.9 -> 3.4 (`FEES_S`), 35 YEARS 3.5% (`H35_S`), 1994 4% / AUG 2025 4.7%
  (`BENGEN_LATER`) and = $47,000 IN YEAR 1 ON $1M (4.7% × $1M), Pfau's 4 OF 17 and 109 YEARS; the WB averages ≈ 6.1% / ≈ 2.6%
  and the bills as tube heights (1.06^k, 1.03^k: year 30 = 5.42 / 2.36), ≈ ₹2.7 LAKH / ≈ $94,000; the pots in glasses of that
  year's spending year by year (`S5_LV_A` 25 -> 0.34 at the start of year 29, `S5_LV_B` 33⅓ -> 9.37 after year 30, asserted =
  ₹56 lakh / ₹6 lakh), the ages 60-90, EMPTY IN YEAR 29 · AGE 88, ≈ ₹3.2 CRORE AT 90, ≈ ₹56 LAKH AT TODAY'S PRICES, ≈ 9.4 GLASSES;
  the schematic 9 of 30 trials (asserted between 1/4 and 1/3: "nearly a third"), 3–3.5% = ≈ 29–33×; ≈ 18 MORE YEARS (18.3),
  26 IN 100, men 23 / women 29 in 100 and the couple ≈ 45 IN 100; EPS-95 60% of 8.15 MILLION, ≈ 4.9 MILLION, UNDER ₹1,500.
  `python3 films/L037_retirement_number/facts.py`: every assert passes. MODEL BLOCK, FILM BLOCK, STAGE-2 BLOCK untouched.
- `items.py`: new items at the END ("stage-3 items", listed in the docstring): `BrassTag`, `Seesaw`, `TokenGrid`, `CoinFlip`,
  `Siphon` (+ helper `_brass_path`). Nothing existing was changed (chapters 1-3 render as before).
- `script.json`: hero / typed of lines 59-86 rewritten to what the chapters build (`tools/long_film/L037/heroes37_s3.py`,
  which asserts id / text / spoken / gap_after of all 110 lines against the voiced copy), then `make_beats.py`: **0
  warnings**. The voice files are untouched (md5s equal `tools/long_film/L037/voice_hash.txt`).
- `photos.json` recreations **R12** (4A's dated tubes), **R13** (4B's seesaw: a picture, not a model), **R14** (4C-4E: tags,
  siphon, 30 vs 35, Bengen's tubes), **R15** (4F: 17 glasses, sorted, which four not shown), **R16** (5A: thermometers and the
  bill rows), **R17** (5B: the two pots), **R18** (5C: the schematic trials, the 29-33× band, glass B), **R19** (5D-5E: the age
  bar, 100 tokens, the coin and couple tube, the EPS-95 share tube). No photos.

### What chapter 4 contains (`chapters/ch04.py`, shelf 4, running LEFT)

- **4A (59-61)** MORNINGSTAR'S YEARLY ESTIMATE · SINCE 2021 (ghost, lit on "Since") / A RESEARCH SOURCE · US RETIREES · DATES =
  WHEN PUBLISHED · 4.1% AS REPORTED BY BLOOMBERG. Six empty tubes on the 0-5% scale (0 / 1% ... 5% beside them, the 4% gold),
  a dashed gold line at 4% (DASHED: 4%, / BENGEN 1994), row heads PUBLISHED / ESTIMATE; the labels 2021 (on "Since"), 2022 /
  NOV 2023 / DEC 2024 / DEC 2025 (a wave on "every year"); each tube fills in 0.45 s and its figure lands ("?.?%" until then):
  3.3% ("point three"), 3.8% ("eight"), 4.0% ("four"), 3.7% ("seven"), 3.9% ("nine"); DEC 2026 (gold) on "December", 4.1% on
  "one", A RECORD on "record" (the tube glows, a ring at its level, a ping). 2021–22 RATES: / AS CITED IN THE / 2023–25 REPORTS.
- **4B (62-63)** WHY THE ESTIMATE MOVES / TWO PULLS NAMED IN MORNINGSTAR'S REPORTS · A PICTURE, NOT A MODEL. A seesaw (oak plank,
  brass fulcrum) with the estimate's tube at its right end. On "yields" a brass weight YIELDS drops onto the left end and the
  plank tilts the tube UP by "rise": BOND YIELDS UP (ghost, lit on "bond") · 4.15% TO 5.01% · US 10-YEAR TREASURY YIELD · START OF
  2026 TO 4 DEC 2026 · VIA BLOOMBERG (on "yields") · NOV 2023: UP TO 4.0% / ON HIGHER BOND YIELDS and THE ESTIMATE: ↑ UP (on
  "rise"); on "shares" a weight SHARES drops beside the tube and it sinks: SHARES EXPENSIVE (on "expensive"), ↓ DOWN and DEC 2024:
  DOWN TO 3.7% / ON PRICIER SHARES, LOWER YIELDS (on "fall"). The camera holds to E(63) + 0.2.
- **4C (64-66)** WHAT THE ESTIMATE ASSUMES / MORNINGSTAR'S BASE CASE FOR A NEW US RETIREE. Four brass tags on a rail, each a
  dull '?' until polished and swinging on its word: 30 / YEARS ("thirty"), 9 IN 10 / TRIALS PASS ("nine-in-ten"), ≈ 40% / IN
  SHARES ("forty"), TAXES / & FEES ("taxes"), struck through in ink on "fees" (NOT INCLUDED); PASS = MONEY LEFT AFTER 30 YEARS ·
  40% SHARES: THE DEC 2026 BASE CASE, VIA BLOOMBERG. Right: PUBLISHED DEC 2025 · NO FEES: 3.9% ("nine"); WITH 1% FEES: (on
  "one"); the tube at 3.9% drains through a brass siphon (its tap turns on "cut") into a FEES beaker, a dashed ghost line stays
  at 3.9, and 3.4% lands on "three point four".
- **4D (67)** LONGER RETIREMENT, LOWER START / MORNINGSTAR · PUBLISHED DEC 2025 · SAME 90% TEST · ONE GLASS = ONE YEAR OF
  SPENDING. 30 glasses on a ledge (30 YEARS), 35 on the shelf (the last five ghosts light on "thirty-five" under a bracket +5
  YEARS); tubes 30 YEARS 3.9% and 35 YEARS filling to 3.5% on "five" under a dashed 3.9% line.
- **4E (68)** BENGEN, THEN AND NOW / BENGEN, AS REPORTED BY MONEY.COM · 15 AUG 2025. Tubes 1994 4% and AUG 2025 filling to 4.7% on
  "seven" (dashed 4% line); cards HIS 1994 TEST / HALF US STOCKS / HALF US TREASURY NOTES and HIS 2025 UPDATE ADDS /
  INTERNATIONAL STOCKS / SMALL & MID-SIZE COMPANY STOCKS (lit on "more kinds"); = $47,000 IN YEAR 1 ON $1M.
- **4F (69-71)** BEYOND THE US / PFAU · JOURNAL OF FINANCIAL PLANNING · DEC 2010 (top right). Pushed in on THE US / THE DATA
  BEHIND 4% / A FAVORABLE CENTURY FOR RETURNS (lit on "good"; the glass glows on "unusually"); the pull-back on "seventeen":
  17 DEVELOPED MARKETS · 109 YEARS OF DATA and 17 glasses fill; on "only" 13 dim and the first 4 glow under a bracket;
  ?% SAFE IN ? OF ?? -> 4% SAFE IN 4 OF 17 on "four"; SAFE = LASTED 30 YEARS FROM EVERY START YEAR, / EVEN WITH OPTIMISTIC
  ASSUMPTIONS ("safe"); SCHEMATIC, SORTED · WHICH FOUR: NOT SHOWN; INDIA WAS NOT ONE OF THE 17. NEXT: V · INDIA (top LEFT) and the
  gold arrow out LEFT at L(71). Then scene.py's turn: U4 (stage 1's PAYOFF[4]), down the ladder to J5.

### What chapter 5 contains (`chapters/ch05.py`, shelf 5, running RIGHT)

- **5A (72-75)** PRICES: INDIA AND THE US / ILLUSTRATION · BILLS RISING A STEADY 6% (₹) AND 3% ($) · NOT A FORECAST. Two
  thermometers (pale columns, 0-8%, gold marks): INDIA ≈ 6.1% (rises from "prices", lands on "point one"), US ≈ 2.6% (on "six");
  A YEAR, AVERAGE / WORLD BANK · 2000–2024. Two rows of 30 tubes on ONE scale (year 1 = the same height): the ₹ row on a ledge
  fills in a wave from "fifty" (YEAR 1: ₹50,000 / MONTH) and YEAR 30: ≈ ₹2.7 LAKH / MONTH lands on "two point seven"; the $ row
  from "forty" (YEAR 1: $40,000 / YEAR), YEAR 30: ≈ $94,000 / YEAR on "ninety-four"; $ AND ₹ ARE SEPARATE EXAMPLES · NOT A
  CONVERSION.
- **5B (76-77)** THE ₹ POT, YEAR BY YEAR / ILLUSTRATION · RETURNS: A STEADY 7% · INFLATION: 6% · NO TAX OR FEES · RETIRE AT 60 /
  1 GLASS = 1 YEAR'S SPENDING, AT THAT YEAR'S PRICES. Row A: an AGE ruler 60-90 over a rack of 25 glasses (₹1.5 CRORE · 4% / 25
  GLASSES): from "one point five" the pot drains year by year, each ruler notch lighting with its year, to 0.34 glasses at age
  88 and empty on "twenty-nine": EMPTY IN YEAR ?? -> 29, AGE ?? -> 88 ("eighty-eight"). Row B: a ruler over 33⅓ glasses (₹2 CRORE ·
  3% / 33⅓ GLASSES) drains from "At three percent" to 9.4 glasses at 90 (notches in step): ≈ ₹3.2 CRORE on "point two", AT 90 on
  "ninety", ≈ ₹56 LAKH AT TODAY'S PRICES on "fifty-six", ≈ 9.4 GLASSES LEFT · COMPUTED.
- **5C (78-81)** BELOW 4%: TWO STUDIES FOR INDIA (ghost, lit on "lower") / BOTH WORKING PAPERS · FINDINGS AS SUMMARISED BY BUSINESS
  TODAY · 21 JUL 2025. RAVI SARAOGI · WORKING PAPER, 2022 / SIMULATIONS AT A 4% START · SCHEMATIC (on "Ravi"): a tray of 30
  trial tubes fills on "found", 9 drain on "nearly", NEARLY 1 IN 3 / EMPTIED TOO SOON on "third". RAJAN RAJU & RAVI SARAOGI ·
  WORKING PAPER, 2024 (on "Rajan"): 3–3.5% on "three"; a row of 33⅓ glasses on the shelf (1 GLASS = 1 YEAR'S SPENDING; 25 lit, a
  dashed 4%: 25× line) whose glasses 26-33⅓ fill on "twenty-nine" under a bracket over 28.6-33.3, ≈ 29–33× lands. **OPEN
  QUESTION B answered**: a NEW `LyingGlass(x + 1300, y + 800, 380, 800, ..., "B", stand_t=W(81, "thirty") − 0.05)` stands up,
  `Ring(.., 290, ry=420)` + `Ping`; the card QUESTION B / WHY DOES ONE INDIAN / STUDY LAND BELOW 4%? / ANSWERED: HIGHER INFLATION
  (pale from arrival, lit as it stands).
- **5D (82-84)** TIME: THE AVERAGE AND THE TAIL / SRS ABRIDGED LIFE TABLES 2016–20 · REGISTRAR GENERAL OF INDIA. An AGE ruler 60-100;
  a gold bar 60 -> 78.3 drawn on "eighteen" (≈ 18 MORE YEARS; AN AVERAGE · 18.3 AT 60 on "average"); 100 brass tokens in a tray
  appear on "reaches" (100 WHO REACH 60); pushed in, on "one in four" 74 fade and 26 glow (26 IN 100 on "four"; PASS 85 and the 85
  mark on the ruler on "eighty-five"); pulled back on "couple": A MAN AND A WOMAN, BOTH 60: / COMPUTED · INDEPENDENT LIVES ASSUMED,
  a brass coin tossed on "coin", a share tube filling to 45 beside a dashed 50 (COIN FLIP: 50), ≈ 45 IN 100 on "flip", ONE OR BOTH
  PASS 85 on "least".
- **5E (85)** EPS-95 PENSIONS / EPS-95 · LABOUR MINISTRY DATA (VIA PTI) · 31 MAR 2025. 8.15 MILLION PENSIONERS over a share tube
  (brass clips) with a dashed HALF at 50: it fills to 60.3 from "more" to "half"; 60% on "half", UNDER ₹1,500 / MONTH on
  "fifteen", ≈ 4.9 MILLION OF 8.15 MILLION. A dated fact only.
- **5F (86)** SAVE MORE? (ghost, lit on "answer") / THE ONLY LEVER? (on "only"); 1A's 25 glasses on the shelf with 8⅓ dashed empty
  slots drawn on "save" (THE GAP: ₹50 LAKH on "more"); NEXT: VI · THE LEVERS (top RIGHT) and the gold arrow out RIGHT. Then the turn:
  U5 (stage 1's PAYOFF[5]), down the ladder to J6 (the ch6 placeholder).

### Checked (stage 3; final code, final timing)

- `out/contact_ch04.jpg` (30 stills: one per line + every landing, the seesaw, tags, siphon, push-in and pull-back) and
  `out/contact_ch05.jpg` (37 stills); 1080p sheets of every station (`scratchpad/L037/s3/hd4a.jpg`, `hd4c.jpg`, `hd5a.jpg`,
  `hd5c.jpg`, `hd5d.jpg`); `out/strips_ch04.jpg` (3F -> U3 -> J4 -> 4A, every glide 4A -> 4F, the 4F pull-back, 4F -> U4 -> J5
  -> 5A) and `out/strips_ch05.jpg` (every glide 5A -> 5F, 5F -> U5 -> J6 -> 6A placeholder): no empty frame (uprights, props, the
  next bay pass by; the turns paint U4 / U5 and re-paint J5 / J6 cleanly).
- 720p drafts with the voice: **`out/draft_ch04.mp4`** (222.7-285.0 s, 1,869 frames, about 300 s on 3 workers) and
  **`out/draft_ch05.mp4`** (281.6-353.0 s, 2,142 frames, 327 s), with frames pulled 0.4 s after every hit word
  (`out/draft_ch04_frames.jpg`, 32; `out/draft_ch05_frames.jpg`, 38): every hit lands on its word; every figure shows "?" until
  its word and never an in-between value (all facts are `Land`s with fixed strings); the ILLUSTRATION labels are on screen
  whenever a projection is (5A, 5B).
- `checks37.py films/L037_retirement_number 0 352 0.1`: **0 findings** (chapters 1-5 and the turns). `rule437.py ... 1 86`: only
  stage 1's accepted exceptions (line 1's title question; line 21's RECREATION quote). `make_beats.py`: 0 warnings.
  `python3 films/L037_retirement_number/facts.py`: every assert passes. Voice md5s unchanged.
- Fixed after the passes: 4A's note ran to the 5 % edge (shortened) and its "0" scale label sat under the 74 % line; 4B's DOWN
  arrow touched the word (arrows now placed by the words' widths) and DOWN was seen only 0.3 s before the glide (the hold now
  runs to E(63) + 0.2); 4C's 3.4% landed 0.1 s before the camera left (now on "three point four"); 4D's / 4F's glasses were too
  small for their bays (taller); 5A's US "YEAR 30:" sat beside the separate-examples line (now inline before its figure) and
  its "?" figures stood 7 s (now from their rows' first words); 5B's AGE labels and 33⅓ GLASSES crossed the 5 % edges, AT 90:
  read oddly after its figure (re-laid); 5C's unit label touched glass B's cradle (moved left), the ring met the card;
  5D's 85 label sat in the note, ONE OR BOTH PASS 85 ran off the frame, the push-in first cut the head and put the ruler
  under the honesty line (head / note fade out, the frame lowered); 5F's glasses left the middle empty (bigger). make_beats
  flagged STEADY 7% RETURN, ₹1.5 CRORE AT 4% and GOT UNDER ₹1,500 (typed word for word from `text`): now RETURNS: A STEADY 7%,
  ₹1.5 CRORE · 4%, UNDER ₹1,500 / MONTH.

### For stage 4, from stage 3

- **Timing unchanged** (the voice is final). Chapter 6 starts at L(87) = 352.68; the 5 -> 6 turn lands on J6 at L(87) − 0.45; the
  first key is due at L(87) + 0.45 .. 0.55 on 6A (x 27,000, y 15,000: shelf 6 travels LEFT, arrows out point left). 5F's last
  key is E(86) − 0.15 = 349.73.
- **Loop C**: stand up a NEW `LyingGlass` "C" at 6A exactly as 5C did B (380 x 800 so a 1580 x 430 card fits above it at
  (x + 250, y − 300)); `Ring(gx, y + 800 − 410, 290, stand_t + 0.75, width=12, ry=420)`, `Ping(gx, y + 800 − 470, stand_t + 0.8,
  r=250)`; the card QUESTION C / LOOPS[2] lines / ANSWERED: ... 1B's glasses stay lying.
- **Callbacks ready for VI / the finale**: 4A's six dated tubes and the shared 0-5% scale (`lvl()` / `tube_y()` in ch04: 840 px,
  151 px a point) for 6A's flexible 5.7% (Dec 2025) beside 3.9%; 4C's `BrassTag` (assumptions as tags: CHECK THE ASSUMPTIONS);
  4B's `Seesaw` (a trade-off); 5B's pots + age rulers (`PotRack` + `YearRuler`) for 6B's other income (glasses removed from the
  row: ₹1 lakh a year = ₹25 lakh); 5C's glass row with the 29-33× band and 5F's 25 glasses + 8⅓ dashed slots (THE GAP: ₹50
  LAKH) for the finale's 25 vs 33⅓; `TokenGrid` (people as tokens), `CoinFlip`, `Siphon` (fees leaking) are reusable. Glass B
  stands at (x 10,800 + 1,300, y 12,800); glass A at (27,000 + 1,080, 6,800): the finale glows them.
- **The fixed top disclaimer strip (`ctx.disclaimer`, top right) must be hidden or moved left of 54 % from the end-screen start
  (435.561 s)** so the right 40 % stays empty. As scene.py has it now it starts fading at L(108) − 1.2 = 434.76 and is gone by
  435.36; if stage 4 keeps the honesty line on screen during the finale (lines 108-110 are still a money section), it must
  move left of 54 % (a left-aligned copy in finale.py from 435.561, `ctx.disclaimer.t_out` set before it); check the end-screen
  frames.
- **Sound (stage 4)**: new cue kinds/places from stage-3 items: `BrassTag` 'pop' (lit) + 'pencil' (the ink strike, 255.8);
  `Seesaw` 'slide' (tilts, 244.4-245.9, 247.1-248.0) + 'drop' (each weight landing, 244.4, 247.1); `Siphon` 'slide' (the tap) +
  'sand' (the drain, 258.8-260.1); `TokenGrid` 'tick' (the 100 appear, 330.6) + 'pop' (the 26 glow, 335.9); `CoinFlip` 'slide'
  (toss, 339.3) + 'drop' (landing, 340.2); `SandTube` / `TubeRow` / `Thermometer` / `PotRack` / `TrialGrid` / `GlassRow` /
  `LyingGlass` / `DashSlots` as before. 'drop' is a NEW kind for this film (L036 used it): map it to a brass weight set down on
  oak. The 5B pots' sand steps (28 + 30 quick 'sand' cues in 302.7-309.0) may want thinning. Keep 5D-5E (328-347) calm: soft
  tokens and coin, no music swell on the EPS-95 line.
- **Still stage 4's**: chapter VI (`ch06.py`, lines 87-107; F.NOT_ADVICE and F.PAST_RESULTS also in the world on 6F; stage 1's
  LESSONS / LIMITS drafts re-worded where they repeat 3+ spoken words: run rule437 and make_beats), the finale
  (`chapters/finale.py`, lines 108-110: the whole wall 6-54 % across, 1A's two rows and glasses A B C glowing; the right 40 %
  empty from 435.561 s), continuity (re-probe the 5 -> 6 turn once ch06 exists), sound and the mix, the full 1080p render with
  captions and its review, the thumbnail (`meta.json` `thumb_t` 1.6 s: LOOK at the png), `credits.md` (R12-R19 to add) and
  the pipeline files (`tools/film_spec.py`). Timing is unchanged, so `make_meta37.py` needs no re-run unless a title changes.
- Facts for VI already asserted in the FILM BLOCK: `CUT_S` (5, 20), `FLEX_MAX_S` 5.7, `OTHER_INCOME_S`, `LESSONS`, `LIMITS`;
  add a STAGE-4 BLOCK with `insert_block37_s4.py` (copy `insert_block37_s3.py`; protected base = this stage's facts.py: take
  its md5 first).
- Speed: a contact sheet 3-10 s; checks37 over 0-352 s about 3 s; the drafts about 300-330 s each on 3 workers at 720p (logs
  `scratchpad/L037/draft_ch04.log`, `draft_ch05.log`). Drafts 1-5 are kept (stage 4 may delete them).

## Unsure (stage 3)

- **2021 / 2022 labels**: the research file has those two reports' months only second-hand, so the tubes say 2021 / 2022 (the
  report years) with "2021–22 RATES: AS CITED IN THE 2023–25 REPORTS"; the other four show their publication months.
- **4B's seesaw is a picture** of the two pulls the reports name (yields up -> up; pricier shares -> down), labelled A PICTURE,
  NOT A MODEL; the tilt angles mean nothing. The 10-year yields (4.15% -> 5.01%) are READ* via Bloomberg.
- **4C's tags**: "9 IN 10 / TRIALS PASS" stands for the 90% target (900 of 1,000 trials, as 3E showed); "≈ 40% IN SHARES" is
  the Dec 2026 base case as reported by Bloomberg (earlier reports used 20-50% ranges: not shown).
- **4F** shows the 17 markets SORTED (the 4 safe first) and does not say which four: the research file does not list them.
  The US glass stands apart as "the data behind 4%"; it is one of the 17, unlabelled in the row.
- **5B's pots** count glasses of THAT year's spending (the pot ÷ that year's need), so a falling level is spending outpacing
  growth; at 90 the 9.4 glasses = ₹56 lakh at today's prices exactly (asserted).
- **5C's tray** (9 of 30 drain) is a schematic of "nearly a third" (labelled SCHEMATIC); Saraogi's own counts are not in the
  research file. QUESTION B's answer (HIGHER INFLATION) follows the voice ("That's why researchers test lower rates for
  India" after 5A-5B); the studies' own summary also cites India's declining asset returns (BT), not shown.
- **5D's push-in is modest** (0.885 -> 1.15): deeper would cut the ruler or the couple's labels; the head / note fade for it.
- **5E is spare** (one share tube and its figures): a dated fact said once, kept calm on purpose.
- PAYOFF[5]'s line (stage 1's draft) reads "HIGHER INFLATION · A LONG TAIL · SMALL PENSIONS": "small" summarises the EPS-95
  figure, not the scheme's policy; stage 4 may override it (`PAYOFF_OVERRIDE[5]`) if the owner prefers a neutral wording.

## The voice (Chatterbox; built, checked, FROZEN)

- **Chatterbox** (`films/_kit/voice.json`: exaggeration 0.5, cfg 0.5, temperature 0.7), lead 0.4 s, tail **6.586 s**
  (`meta.json`; set by `set_tail37.py` so the end screen is exactly the last 16.0 s from L(108) − 0.4 = 435.561 s), one take
  per chapter (each line voiced on its own, seed 1000 x id + attempt, joined with 0.65 s pauses), chapter pauses **2.8 s**
  (`gap_after` of lines 25, 40, 58, 71, 86), line 107's `gap_after` **3.6 s** (the finale's lift-off), breathing gaps
  0.3-1.0 s. Total **451.561 s (7:31.6)**.
- How it was built (all logged): the pronunciation test first (`name_test37.py`, `scratchpad/L037/names.txt`, log
  `scratchpad/L037/names/name_test.log`; small.en + medium.en, beam 5): Bengen, Trinity, Morningstar, lakh, crore, rupees,
  annuity, sequence of returns, guardrails, Treasury notes, "E P S ninety-five", Rajan Raju heard right; Saraogi heard
  "Sarahouhi / Saruhogi" (the sound is right: accepted); "Bengen's" heard "Bangan's", so the script uses no possessive.
  Then `tools/film_build.sh films/L037_retirement_number voice` voiced all 110 lines in one run (05:09-05:49 UTC,
  `audio/chatterbox.log`, build log `scratchpad/L037/voice_build.log`; split_takes flags only line 65 "And no taxes or
  fees." — a short line, the cut is right). Then **medium.en, beam 5, on ALL 110 lines** (`audio/voice_check_medium.json`,
  `scratchpad/L037/medium.log`).
- **Fixed after the checks**: **31** "If the pot only keeps up with inflation" was heard "heats up" by BOTH models: re-voiced
  alone with `REQUIRE=keeps` (`splice37.py 31`, attempt 0: small.en and medium.en both exact) and spliced into T02 (the first
  T02 is in `scratchpad/L037/takes_v1/`); then `KEEP_TAKES=1 ... voice`, `set_tail37.py`, `KEEP_TAKES=1 ... voice`,
  `word_times.py` (1,351 words); medium.en again on 29-33: all ≥ 0.96. Chapter 1's times are unchanged by the splice.
- **Accepted** (the remaining differences): number formats (5, 28, 35, 64, 85: "Rs. 2 crore", "3.5%", "1. above",
  "a 9 in 10 chance that money left" (medium only; small.en exact)), spellings / abbreviations (14, 59, 97, 101: "U.S."),
  18 "As a result" (medium only; small.en "His result"), 27 "a pod of" (small only), 52 "Morningstar simulations" (the
  possessive s), names (51 / 56 / 89 Bengen, 79 Saraogi, 80 Rajan), 77 crore -> "core" (as L034-L036 accepted), 93 "Two:" ->
  "to".
- **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice` (except
  with `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move. (`hero` / `typed` may
  be edited; then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project
  films/L037_retirement_number`.) md5 of the frozen files: `tools/long_film/L037/voice_hash.txt`; a copy of the frozen
  script.json: `tools/long_film/L037/script_frozen.json`.
- `audio/voice_check.json` (small.en, all 110, the re-voiced line merged) and `audio/voice_check_medium.json` (medium.en,
  all 110, 29-33 re-checked and merged) are complete; `audio/words.json` is written. **Commit** `audio/takes/*.wav`,
  `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and `fonts/` with the film
  (the owner's job).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Shelf, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I Where 4% came from | `chapters/ch01.py` | 1-25 | 0.40 | 100.79 | 100.4 s | 309 | shelf 1 (y 0), right | BUILT (stage 1) |
| 2 II The 25× shortcut | `chapters/ch02.py` | 26-40 | 103.59 | 154.41 | 50.8 s | 166 | shelf 2 (y 3,000), left | BUILT (stage 2) |
| 3 III The order of returns | `chapters/ch03.py` | 41-58 | 157.21 | 222.72 | 65.5 s | 208 | shelf 3 (y 6,000), right | BUILT (stage 2) |
| 4 IV What researchers say now | `chapters/ch04.py` | 59-71 | 225.52 | 281.58 | 56.1 s | 176 | shelf 4 (y 9,000), left | BUILT (stage 3) |
| 5 V India | `chapters/ch05.py` | 72-86 | 284.38 | 349.88 | 65.5 s | 220 | shelf 5 (y 12,000), right | BUILT (stage 3) |
| 6 VI The levers and the lesson | `chapters/ch06.py` | 87-107 | 352.68 | 432.36 | 79.7 s | 246 | shelf 6 (y 15,000), left | BUILT (stage 4) |
| Finale | `chapters/finale.py` | 108-110 | 435.96 | 444.98 | 9.0 s + 6.59 s tail (end 451.56) | 26 | U6, then the lift-off to the whole wall | BUILT (stage 4) |

Total 451.561 s (7:31.6), 1351 spoken words, 110 lines; end screen 435.561-451.561.
Word balance per stage: stage 1 (lines 1-25) 309 words / 100.4 s; stage 2 (26-58) 374 / 119.1 s; stage 3 (59-86) 396 / 124.4 s;
stage 4 (87-110) 272 / 92.3 s + the sound, render and pipeline work.

Pauses between chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`.

## What stages 2-4 must know

- **The voice is final** (see above). Timing: `ctx.L(i)` / `ctx.E(i)` / `ctx.W(i, word)` (words.json; a case-insensitive
  SUBSTRING of the SPOKEN text: "twenty", "thirty", "Morningstar"). The turn lands on chapter n's J plate at L(first) − 0.45;
  the chapter's first key is due at L(first) + 0.45 .. 0.55 on station A (even chapters: x = 27,000, travelling LEFT).
- **Rows go DOWN** (y = (ch − 1) × 3000). Even chapters travel LEFT (station A at x = 27,000; arrows out point left).
- **Things STAND ON THE SHELF at y + 800 (`ctx.SHELF_Y`), which sits on the 74 % line at the hold zoom**: nothing readable
  below y + 780; content x ± 1830, y − 800 .. y + 780 (top 7 %); keep camera centres within about ± 40 of the station's x
  (move the spotlight with `light=` instead), hold zoom 0.872-0.892; push in (to 1.2-1.3) only on a page or a detail.
  A second level inside a bay: `items.OakLedge(x0, x1, y_top, t_in)` (1A's row A stands on one at y + 60).
- **No station may arrive half-empty**: lay every station out on arrival (pale cards with a title, ghost glasses, empty tubes)
  and light things on their words. **A label that carries a figure is never readable before its word** (`Card(...,
  lit_t=)` subs, `Paint(..., lit_t=)`, `ctx.Land(...)`). No blank cards: a card shows a title (pale) from its arrival.
- **One unit, one scale**: ONE GLASS = ONE YEAR OF SPENDING (`items.GlassRow`; say `F.UNIT_S` on every station that counts in
  glasses; the same glass size for amounts compared side by side); tubes on one scale per comparison (`items.TubeRow`
  22 px / year in 1E). **Gold = money still there / the key figure; spent sand is pale beige; nothing else is coloured.**
- **Callbacks set up in ch1**: (a) **1B's lying glasses** (`ctx.loops`): answer A in 3F, B in 5C, C in 6A by standing up a
  NEW `LyingGlass(..., stand_t=)` there and ringing it; (b) **1A's rows** (25 / 33⅓ glasses): 2A's three rows (25 / 28.6 /
  33.3), 5C's 3-3.5% band, the finale's glow; (c) **1D's pot tube graduated in 25 years** -> 2B (the 25 glasses run out at
  returns = inflation) and 5B's drawdown; (d) **1E's TubeRow** scale -> 2C (28.5 / 33.6 years), 5B (ages); (e) **1F's
  PctGrid** style -> 4F (17 countries, 4 lit), 5D (100 markers: never people drawn as individuals); (f) **RecPage** for 3D
  (`F.BENGEN_Q["fallacy"]`) and 6A (`F.BENGEN_Q["spending"]`).
- **CARE** (top of this file) for II (steady-return arithmetic = ILLUSTRATION), III (ILLUSTRATION · NOT REAL DATA; Morningstar
  dated 3 Dec 2025), IV (each estimate with its publication month; 4.1% via Bloomberg; never start the axis at 3%; Pfau: India
  not in the sample), V (the illustration rates are assumptions; one recent month only, dated; the long tail, not "longer
  retirements"; EPS-95 dated; no red), VI (no product, insurer or rate for annuities; lessons general; NOT_ADVICE and
  PAST_RESULTS also in the world on 6F).
- **Sizes** that read (world px at the hold zoom; one world px ≈ 0.44 px at 1080p): heads 112; hero figures 150-340 (fig);
  labels 84-110; notes 80 (the floor: Mukta caps 0.63); RecPage text ≥ 64 (serif caps 0.76) with headers / footers ≥ 72;
  card subs ≥ 80 (a card shrinks a long line to fit: make it wider or split the line; `checks37.py` flags under 20 px).
- **Photos**: none planned. If one is added: `engine.Print(..., pin=False, sfx=False)` standing on the shelf or on an
  `OakLedge`, a cream caption card with the credit, a .json credit file via `tools/film_photo.py`, never a person.
- **Sound** (stage 4): items cue their own sounds (`GlassRow` "tick" (fills) and "sand" (runs); `SandTube` "sand"; `Pour`
  "sand"; `TubeRow` / `PctGrid` / `NotchRuler` "tick"; `Card` "pop"; `LyingGlass` "pop" lit / "slide" + "sand" on standing;
  `Ping` "pop"; `Bracket` / `Rule(sfx=True)` "pencil"; `RecPage` "pencil" per highlight; `PayoffPlate` / `Flash` "stamp";
  `NumeralLit` "pop"). "sand" is a NEW cue kind (build_sfx.py may not know it: map it to a soft hiss / shaker or synthesise a
  sand trickle). Good fits for this world: a quiet room tone (a clock far off is NOT wanted; birds outside a window, a
  fan), sand trickling, glass set down on wood, a card sliding into a brass holder, a ladder creak at the turns, a pencil;
  no cash-register ding, nothing that gloats or alarms.
- **The end screen**: `meta.json` `end_screen` {start = L(108) − 0.4, end = start + 16.0}; the placeholder finale already
  parks the whole wall 6-54 % across, above the captions (the right 40 % is the dark room beyond the shelving).

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six stations over a TO BUILD line), so the film always builds. Copy the
shape of `chapters/ch01.py` (one block per station, A ... F, each ending with its camera keys (`hold()`)). `ctx.Land(...)`
RETURNS a Num; wrap it in `add(...)`.

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) − 0.3, E(last) + 0.4]`. Items may appear up to 0.8 s
   before `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there** (payoff sign-written
   on the U plate at `E + 0.30`, held `E + 0.55 .. E + 1.10`, down beside the ladder to the next J plate, held
   `L − 0.45 .. L − 0.10`, its numeral re-painted gold at `L − 0.30`). First key at `L(first) + 0.45 .. 0.55`, last key at
   `E(last) − 0.15`. Chapter 6 ends on its last station at `E(107) − 0.15`; the finale owns everything after.
2. **Own stations only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1830`,
   `y − 800 .. y + 780` of a station centre. Do not draw on the J / U plates (scene.py owns them). End the chapter with a
   gold `Arrow` out of station F in `ctx.along(n)` and a `Veil(ctx.board, ..., strength=0.30)`.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when `facts.py` asserts it: add the assert in a NEW block at the END of facts.py, above the "later
   stages" line, never inside the verbatim MODEL BLOCK or stage 1's FILM BLOCK; scan for names already bound first).
   **A fact lands at once** (`add(ctx.Land(...))`, a lit `Card`, a lit `Paint`, or static); never a rolling number.
4. **Honesty labels and CARE rules** above. Recreations go in `photos.json` `recreations` (add R7, R8 ... for yours).
5. **Show a phrase one way** (`rule437.py PROJECT first last`; `make_beats.py`).
6. **One accent: SAND GOLD** (`SAND` fills; `SAND_LT` type on the green; `SAND_DEEP` type on cards / paper). `CREAM` type,
   `CMUTE` notes, `GHOSTP` unlit sign-writing, `INK` / `MUTE` on cards. No other colour for meaning.
7. **No station may arrive half-empty**; build stations from **glass-and-sand objects that move and change** (glasses that
   run, tubes that fill or drain, pours, lying glasses that stand up); cards only for labels and sources.
8. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New
   reusable items go at the END of `items.py` (add a line to its docstring).

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`) |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once (returns the Num: add it) |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.ulabel(ch)` its U plate, `ctx.jlabel(ch)` its J plate, `ctx.along(ch)` the direction ((1, 0) odd, (-1, 0) even), `ctx.row_y(ch)`, `ctx.ladder_x(ch)` |
| `ctx.frame(t, x, y, w=3600, h=1600, zoom=None, rot=0, strength=0.3, radius=None, light=None)` | camera + light key that frames a block (its centre at 42 % down); returns the zoom |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down |
| `ctx.head(text, x, y, t, size=110)`, `ctx.note(text, x, y, t, size=84)` | station heading and source line (sign-writing) |
| `ctx.loops` | 1B's three `LyingGlass`es (A, B, C): to answer one, draw a NEW `LyingGlass` at your station with `stand_t=` (and ring it) |
| `ctx.SHELF_Y` | 800: the shelf's top surface relative to a station's y (things stand on it) |
| `ctx.S`, `ctx.CREAM`, `ctx.CMUTE`, `ctx.INK`, `ctx.MUTE`, `ctx.SAND`, `ctx.SAND_DEEP`, `ctx.SAND_LT`, `ctx.GHOSTP`, `ctx.CARD`, `ctx.BRASS` | colours (more in items.py) |
| `ctx.F` | `facts.py` |
| `ctx.board`, `ctx.band`, `ctx.disclaimer`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.ShelfBoard`; `Veil(ctx.board, x0, y0, x1, y1, t, strength=)` sinks an old station back), the caption mask, the honesty line, the payoffs (`items.PayoffPlate`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(107) + 0.1`) |

Items (items.py docstring): `ShelfBoard`, `WindowLight`, `plank_tex`, `oak_tex`, `linen_tex`, `draw_oak`, `draw_glass`,
`GlassRow` (n fractional; ghosts until lit; `ghost_after` / `ghost_lit_t`; `runs` [(i, t, dur)]; `keys` to move; `glow_t`;
`spent_from`; `dim_after`; `pos(i)`, `span()`), `draw_card`, `Card` (+ `title_lit`), `Paint`, `LitTxt`, `FracTxt` /
`frac_text` (33⅓), `LyingGlass` (+ `stand_t`), `SandTube` (keys (t, level); `ticks`, `major`, `ghost`), `TubeRow` (styles
full / range / short / alt; `x(i)`, `y_of(years)`), `NotchRuler`, `Pour`, `PctGrid` (+ `tray`, `hi_col`, `show_vals`,
`dim_t`), `RecPage` (serif; `hi`, `hsize`, `lead`), `OakLedge`, `Disclaimer`; from L036: `Rule`, `Arrow`, `Bracket`,
`Ring`, `Ping`, `wrap_words`, `BoardBand`, `Veil`, `Flash`, `PayoffPlate`, `NumeralLit`, `type_fade`. Stage 2 added: `BrassWeight`, `FlipCard`, `DashSlots`,
`YearRuler`, `HTube`, `ReturnStrip`, `PotRack`, `KeyGlasses`, `Thermometer`, `TrialGrid`, `SandRail` (see items.py's docstring). Stage 3 added: `BrassTag`,
`Seesaw`, `TokenGrid`, `CoinFlip`, `Siphon`.

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L037_retirement_number/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L037_retirement_number/probe_ch.py 2 --extra 120.5,130    # add in-between moments
python3 films/L037_retirement_number/probe_ch.py 0 --times 101,102.5 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L037_retirement_number/probe_ch.py 7                      # the finale (lines 108-110 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L037_retirement_number --t0 T0 --t1 T1 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
python3 /tmp/claude-0/s/304593061043/scratchpad/L037/tools/checks37.py films/L037_retirement_number T0 T1 0.25   # layout checks
python3 /tmp/claude-0/s/304593061043/scratchpad/L037/tools/rule437.py films/L037_retirement_number FIRST LAST   # rule 5
python3 /tmp/claude-0/s/304593061043/scratchpad/L037/tools/strips.py films/L037_retirement_number OUT.jpg t0:t1:6 ...
python3 /tmp/claude-0/s/304593061043/scratchpad/L037/tools/still37.py films/L037_retirement_number OUT.jpg t [x0,y0,x1,y1]
```
A probe sheet takes about 10 s; checks37 over a 100 s chapter about 1 min; the 720p draft of 104 s about 280 s on 3 workers.
`L037_PROJECT=<dir>` makes probe_ch.py probe a scratch copy (`make_est37.py` builds one with symlinks to the film's code).

## Helper scripts

Scratch: `/tmp/claude-0/s/304593061043/scratchpad/L037/tools/`; durable copy with a README: `tools/long_film/L037/` (copy it
back to the scratchpad if the scratchpad is gone: `tools/` -> `scratchpad/L037/tools`, `facts/` -> `scratchpad/L037/facts`,
`script_voiced.json` -> `scratchpad/L037/script_voiced.json`). Stage 1 wrote: `make_script37.py` (text / spoken / gap: do NOT
re-run), `heroes37.py` (hero / typed; asserts the voice fields against `script_voiced.json`), `notes37.py` (fact_notes),
`assemble_facts37.py` (built facts.py: do NOT re-run once a later block exists), `make_meta37.py` (meta.json + the description
measured as upload.py builds it), `set_tail37.py`, `chtable37.py`, `make_est37.py`, `name_test37.py` (+ `names.txt`),
`checks37.py` + `checks_lib.py` (L037 cap heights), `rule437.py`, `splice37.py` (re-voice ONE line and splice it in; ALWAYS
pass `REQUIRE=<word>`), `medium_check.py`, `sheet37.py`, `still37.py`, `strips.py`, `frames.py`; generic copies from L035 /
L036: `line_retest35.py`, `merge_vc.py`, `word_mask35.py`, `landcheck35.py`, `times35.py`. Stage 2 wrote: `insert_block37_s2.py` (puts
`facts/stage2_block.py` into facts.py between markers; asserts the rest is stage 1's byte for byte; re-runnable), `heroes37_s2.py`
(hero / typed of lines 26-58; asserts the voice fields of all 110 lines), `facts/stage2_block.py` (the STAGE-2 BLOCK's source).
Stage 3 wrote: `insert_block37_s3.py` (puts `facts/stage3_block.py` into facts.py between markers;
asserts the rest is stage 2's byte for byte, md5 539c9d2e...; re-runnable), `heroes37_s3.py` (hero / typed of lines 59-86; asserts
the voice fields of all 110 lines), `facts/stage3_block.py` (the STAGE-3 BLOCK's source); all in both places. Stage 4: copy the
pattern (`insert_block37_s4.py` with this facts.py, stage 3's block included, as the protected base). Stage 4 wrote: `insert_block37_s4.py`,
`heroes37_s4.py`, `facts/stage4_block.py`, `items/stage4_items.py`, `cuekinds37.py`, `camcmp37.py`, `pixcmp37.py`, `mix_check35.py`
(WT= threads), `line_retest37.py`, `measure_desc37.py`, `review37.py`, `endcheck35.py` (all in both places).

## Known quirks and traps

- Fonts: `cond` / `condb` / `label` Mukta (caps 0.63 em; ₹ ≈ − × · – ¼ present; NO ⅓ or →), `fig` / `head` Fraunces (caps 0.70;
  ₹ present; NO ⅓ or →), `serif` / `serifb` Libre Caslon Text (caps 0.76; ⅓ ¼ → present; NO ₹: pages say "$" or "Rs."),
  `hand` Caveat (₹, ⅓). Thirds: `items.FracTxt` / `frac_text` (the fraction in serif). Arrows: `items.Arrow`.
- The 74 % line is the shelf's top surface at the hold zoom: things stand ON it, their labels go above.
- `Card(x, y, ...)`: (x, y) is the card's LEFT-CENTRE; a card with `title=""` shows nothing before `lit_t` (avoid: give it a
  title); `title_lit=True` keeps the title fully dark before the subs light.
- `LyingGlass` draws the glass rotated by canvas transform; its resting sand is clipped in world space (skia-python's Path
  has `transform()` but no `makeOffset` / `makeTransform`).
- `Disclaimer` draws in device space (resetMatrix): it is not in the layout checks (on purpose, in the top margin).
- A render worker re-loads scene.py, the chapters, items.py and facts.py for every chunk: never leave a half-written file in
  the film folder while a render runs (work in a scratch copy).
- make_beats' chronology lint reads ANY 4-digit 1000-2099 number in `text` as a year.
- `nohup setsid CMD &` prints "Done" at once (setsid forks): check with `pgrep -fa`.
- The window light is faint on purpose (`WindowLight(strength=0.10)`); it drifts 0.55 world px a second.

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the voice
      (built, checked with small.en and medium.en on all 110 lines, line 31 re-voiced, FROZEN), meta.json (description 2,355 /
      3,308 bytes), photos.json (none) + credits.md (draft), LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py),
      chapter 1 built, probed, checked, stripped, 720p draft with its frames sheet; helper scripts in `tools/long_film/L037/`.
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and
      `fonts/` with the film (the owner's job: this stage does not commit or push).
- [x] Stage 2: chapters II-III (`chapters/ch02.py`, `ch03.py`; lines 26-58): the 25× shortcut and its hidden assumption; the
      two retirees; OPEN QUESTION A answered (3F: a NEW LyingGlass "A" stood up); hero / typed of 26-58 (`heroes37_s2.py`, then
      make_beats: 0 warnings); facts STAGE-2 BLOCK; photos.json R7-R11; contact sheets, strips, 720p drafts with frame sheets;
      checks37 0 findings (0-226 s); rule437 only stage 1's exceptions.
- [x] Stage 3: chapters IV-V (`ch04.py`, `ch05.py`; lines 59-86): Morningstar's six dated estimates, why they move, what they
      assume, 35 years, Bengen now, Pfau's 4 of 17; India's prices and bills, the ₹ pots drawn down, the Indian studies and
      OPEN QUESTION B (5C: a NEW LyingGlass "B" stood up), the average and the tail, EPS-95, save more?; hero / typed of 59-86
      (`heroes37_s3.py`, then make_beats: 0 warnings); facts STAGE-3 BLOCK; photos.json R12-R19; contact sheets, strips, 720p
      drafts with frame sheets; checks37 0 findings (0-352 s); rule437 only stage 1's exceptions.
- [x] Stage 4: chapter VI (`ch06.py`, lines 87-107; OPEN QUESTION C answered in 6A; the levers, lessons and limits;
      NOT_ADVICE + PAST_RESULTS in the world on 6F), the finale (`chapters/finale.py`: the right 40 % dark from 435.561 s,
      measured), continuity (nothing in I-V changed; U5 softened), sound (effects + a code-made score, mixed -15.0 LUFS /
      -1.8 dBTP), the full 1080p render with captions and its review, the thumbnail (`thumb_t` 1.6), `credits.md`, the
      pipeline files (`tools/film_spec.py`). checks37 0 findings (0-452 s), rule437 only stage 1's exceptions, make_beats 0.
- [ ] The owner: listen once, commit, upload / schedule (Fri 29 Jan 2027, 23:30 IST = 2027-01-29T18:00:00Z); add THE
      HOURGLASS SHELVES to `pipeline/briefs/looks_used.txt`.
