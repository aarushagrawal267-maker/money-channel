# L024_inflation: build state (read this first, then LAYOUT.md)

Long cinematic film, 1920x1080, **8:13.1 (493.09 s)**, 119 lines, 1,430 spoken words, 6 takes. "Inflation Explained: Why Your Money
Quietly Shrinks". Airs Wednesday 30 Dec 2026, 23:30 IST. Remake of `L006_inflation` (owner order: OLD RESEARCH ONLY; no new
research, no newer CPI release). Built in 4 stages by separate agents (stage 1: 20 Dec 2026).
**STATE: FINISHED (stage 4, 21 Dec 2026).** All six chapters and the finale are built, the sound is mixed (effects with
this film's own coin ring, a quiet synthesised score), the full 1080p film is rendered, captioned and reviewed, and the
pipeline files are written (`pipeline/specs/L024_inflation.json`, `output/L024_inflation.mp4`, `_thumb.png`,
`_chapters.txt`). Read "Done (stage 4)" for chapter 6, the finale, the sound, the render and how to rebuild them. Nothing is
uploaded, scheduled, committed or pushed (upload is the owner's pipeline's job; it airs Wed 30 Dec 2026, 23:30 IST).
Earlier: stage 1 (facts, script, voice (FINAL, frozen), metadata, photos, layout, scaffold, chapter 1), stage 2 (the copper
made to read as metal, chapters 2 and 3), stage 3 (chapters 4 and 5).

Models for structure and quality: `films/L023_netflix_blockbuster/` (finished 20 Dec; the same 4-stage plan, the same `ctx`
pattern, turns and end-screen method) and `films/L022_compounding/` (a money-math film). This film must NOT look like them:
it is **THE PENNY: one giant copper coin on navy velvet, a spiral groove cut into its face from the rim to the centre; the
film travels the groove INWARD (every turn smaller than the last: money that quietly shrinks); stations are dark
mirror-polished fields sunk into the copper; ONE accent, VERDIGRIS (the green time leaves on copper)**. Second motif: **ONE
BILL = $100** (cream bills; buying power that is gone = a HOLLOW verdigris bill that is still there). See LAYOUT.md.

## Done (stage 4, 21 Dec 2026): chapter 6, the finale, continuity, sound, render, thumbnail, pipeline files

### What chapter 6 contains (`chapters/ch06.py`, slots 40-45, the inner turn: down the right side, then along the bottom)

- A (95-98) $10,000 · THREE HOMES · ONE YEAR (PRICES +3.74% as the yardstick in the header): three drawers of 100 bills (w 96),
  laid out dim on arrival with −$??? skeletons; they light on "three homes"; each column lights on its line: CASH · 0% (the
  last 3.6 bills go hollow, −$360 on "three"), AVERAGE SAVINGS · 0.39% (3.23 hollow, −$323 on "three"), EXAMPLE RATE · 3.5%
  (3.5% lands on "three"; 0.23 of the last bill hollow, −$23 on "twenty-three", the sliver ringed on "only"). Notes: WHAT EACH
  BUYS AFTER ONE YEAR, IN SEPT 2025 PRICES · ONE BILL = $100 · BEFORE TAX; 3.5%: AN EXAMPLE ONLY · FDIC · CPI-U.
- B (99-100) 20 YEARS · AN EXAMPLE, NOT A FORECAST; ASSUMED: 3% INFLATION (verdigris) on "three": two piles of 100 bills (w 96,
  a pile = buying power in today's prices). The cash pile's rail (YEAR 0 ... YEAR 20) runs from "twenty" to "five" while its
  bills go hollow year by year (`F.Y20_PATH`, 20 paints), ≈ $5,500 on "five"; the 3.5% pile's rail runs from "three" to
  "eleven" and the pile grows to 110 bills, ≈ $11,000 on "eleven". A BILL SHOWS BUYING POWER (...), NOT THE DOLLAR COUNT.
- C (101-104) THE FOUR MOVES: four blank copper discs struck 1-4 on "Four" (0.13 s apart: EMERGENCY FUND, TIPS · I BONDS,
  LONG-TERM MONEY, YOUR RAISE); EDUCATION, NOT ADVICE (a verdigris tag) on "None". The lower half is laid out from the
  arrival under a veil (strength 0.8) that lifts on "First": disc 1 ringed, discs 2-4 sink (veil 0.6); P06 (PHOTO: A PIGGY
  BANK); SAFE on "safe", QUICK ACCESS on "easy", EARNS SOMETHING on "earn" (verdigris check rings); US AVERAGE 0.39% · NOV 16,
  2026 on a sunk plate, ringed on "national"; three generic banks (GHOST -> ink on "banks") with ?% paper tags that lift on
  "more" (verdigris arrows) and shift on "change"; a bracket and COMPARE RATES on "compare" (THE BANKS: AN ILLUSTRATION).
- D (105-107) move 2 · TIPS (disc 2 struck on "Second"; TREASURY INFLATION-PROTECTED SECURITIES): P07 (PHOTO: THE TREASURY
  BUILDING, WASHINGTON DC); an illustration in three columns on one base line, dashed on arrival: AT THE START (the original
  principal fills on "principal"), IF PRICES RISE (its top grows verdigris on "rises", + CPI on "CPI", three coins on
  "interest"; INTEREST = FIXED RATE × ADJUSTED PRINCIPAL / PAID EVERY 6 MONTHS), IF PRICES FALL (on "maturity" the principal
  sinks below its start; a dashed verdigris floor at the start level on "never"; the gap fills verdigris with an arrow on
  "original": AT MATURITY: THE GREATER OF THE TWO). AN ILLUSTRATION · NO REAL AMOUNTS · TERMS: 5, 10 OR 30 YEARS.
- E (108-112) move 2 · I BONDS (US SAVINGS BONDS): a CLOSE-UP on the left half for lines 108-109 (zoom 1.14-1.17): the rate as
  one bar (dashed on arrival), its INFLATION PART fills verdigris on "inflation", CHANGES TWICE A YEAR on "resets"; BONDS
  BOUGHT NOV 2026 – APR 2027 on "November"; 5.51% (300, verdigris) on "five", THE FIRST 6 MONTHS on "start"; the bar's fixed
  part (25.4 % of it, `F.IBOND_FIXED_SHARE`) and 1.40% FIXED on "one point four", FOR THE BOND'S LIFE on "fixed". Line 110
  pulls back (L(110) − 0.55 .. + 0.75) and the right half appears as the camera leaves the close-up: TRADE-OFFS as three
  sunk plates with ? skeletons: $10,000 on "ten" (MAXIMUM PER SSN, EACH CALENDAR YEAR · ELECTRONIC), 12 MONTHS on "twelve"
  (BEFORE YOU CAN CASH IN), −3 MONTHS (verdigris) on "three" (OF INTEREST LOST IF CASHED IN UNDER 5 YEARS lights on "five");
  a solid seal KEEPS PACE on "keep", NOT A WAY TO GET RICH on "not".
- F (113-117) left: move 3 · LONG-TERM MONEY (disc 3 on "Third"): an illustration (AN ILLUSTRATION · NOT REAL DATA · NOT A
  FORECAST): a dashed KEEPING PACE WITH PRICES line; the wavy line of MIXED INVESTMENTS draws on from "long" to "beating"
  and ends above it; its long dip below the line ringed on "fall", DROPS CAN LAST YEARS; a hollow seal NO GUARANTEE on
  "guarantee". Right: move 4 · YOUR RAISE VS PRICES (disc 4 on "Fourth"; the right half sunk under a veil (0.7) until then):
  paper tags on one scale from last year's level (170 px a point; ch2 F / ch5 D's look): RAISE +3% on "three", PRICES +3.7%
  on "three point", a hollow REAL PAY tag sinks −0.7% on "cut" (AN EXAMPLE · REAL PAY: 1.03 ÷ 1.037 − 1 ≈ −0.7% / AS IN THE
  YEAR TO SEPT 2026 (BLS)); the verdigris arrow out (left, up) on "disguise". Last key `E(117) − 0.15`.

### The finale (`chapters/finale.py`, from E(117) = 474.29 to the last frame at 493.09)
- The turn onto hallmark VI as in every turn: `finale.py` sets its strike to E(117) + 0.30 (scene.py planted it at
  `ctx.t_final`); the camera holds the plate 474.84-475.14 (zoom 0.62-0.63): VI · WHAT YOU CAN DO / KEEP PACE / MEASURE IT
  AGAINST PRICES (`F.PAYOFF[6]` reworded in the stage-4 block of facts.py; was MEASURE IT).
- The lift-off 475.14 -> 477.04 (= L(118) − 0.45): ONE zoom about a fixed point (16 keys, smoothstep in log zoom) to the whole
  coin at `ctx.Z_END` 0.0345, its centre at 30 % / 42 % (9-51 % across): the whole journey at once.
- Line 118: a dashed verdigris ring draws round the whole coin on "never" (`Ring`, z 96: drawn over the caption mask; ch1
  A's frame round all 100 bills). Line 119: on "takes" a 3.6 % wedge of the coin's face (`F.FINALE_SHARE`, the drawer's
  year) turns hollow like the bills (`items.CoinWedge`, from 12 o'clock counter-clockwise); just after "do" (E(119) + 0.02)
  −$360 is struck into the centre boss (`items.BossMark`, ACCENT_DEEP on bright copper): the answer to WHO TOOK $360?
- The hold: a 1.5 % push-in about the coin's centre to the end; `film.fade_out` 0.6. Asserted: the coin's right edge stays
  left of 56 % and the ring's left of 60 %.

### Continuity pass
- Frame 0 / the thumbnail: chapter 1 A's camera now holds the whole hook tighter (zoom 0.985 instead of 0.899, 0-0.55 s:
  the question, the drawer and −$360 fill the frame inside the 5 % margins; the notes stay above the 74 % line) and pulls
  back slowly over lines 1-2 to 0.935 (the same end key as before). `meta.json` `thumb_t` 0.25 (inside the hold).
- Hallmark VI reworded (`F.PAYOFF[6]`: KEEP PACE / MEASURE IT AGAINST PRICES); its strike moved to E(117) + 0.30 like the
  other turns.
- Stage 2's open question (the coin's reflection band under the caption box): checked with the highlighter captions
  composited onto 1080p stills where the band's pale core sits right behind the caption (`scratchpad/L024/s4/capsim.py`,
  e.g. 339.5 s "AVERAGE PAY ROSE 3%", 463.5 s): the caption's dark box (62 %) keeps the cream type readable once it has
  faded in (0.12 s). Left as it is (softening it would have meant a different look in the captions' band only).
- Checks on the final code (scratch tools): `margin.py ... 374.5 493`: only scene.py's known turn sliver (376.1-376.4 s);
  `textsize.py ... 374.5 474.3 0.1 20`: 0 of 100 texts under 20 px; `rule4.py ... 374.5 493 95 119`: nothing (fixed: "year
  before tax" in a note, "the US Treasury" in the photo label). Fixed after the probes: ch6 C's ring touched EMERGENCY FUND
  (discs raised, ring 176); E's TRADE-OFFS ran into the header's sub (sub shortened to US SAVINGS BONDS); E's and F's seals
  were 17-19 px type (r 170 / 185); F's right note shrank to 16 px (split, shortened); F's tags had their punched hole on
  the label (taller tags, the labels lower); E's right half peeked in at the close-up's edge for one frame (the close-up's
  last key moved to L(110) − 0.55, the right half appears at L(110) − 0.1); F's right half was empty-looking for 13 s (now
  laid out under a veil until "Fourth"); the C bottom half the same (veil until "First").

### Sound pass
- Effects: `sfx_cues.json` 219 cues (boom 1, coin 29, marker 5, pencil 22, pop 20, riser 1, shimmer 1, slide 24, snip 2, stamp
  39, tick 7, ticks 4, whoosh 64): 0.44 cues/s. Hand cues in `finale._sound`: **coin rings** (this film's own synthesised
  sound, `make_sfx.py` 'coin': five inharmonic partials of a struck disc, slow beating, a click) a little after every copper
  medallion strike in the turns (0.22) and every copper disc struck on its word (0.17; the silent ones in ch6 C's quick run
  0.12) and after −$360 struck into the boss (0.34); **bill flutters** (a soft paper slide, 0.18-0.2) when a drawer's or a
  pile's bills turn hollow or a pile grows (once per item and moment); **the turns**: one soft groove whoosh each (0.28) on
  the run from the hallmark to the medallion (the strikes keep their own stamps); **the finale**: a whoosh onto hallmark VI,
  a riser (0.22) under the lift-off that peaks as the whole coin lands, a soft shimmer as the ring draws round the coin, a
  snip as the wedge opens, and **the film's ONE boom** (0.42) with the coin ring as −$360 is struck into the boss just after
  the last word. Restrained as in L023: camera whooshes on the narrator's words ≤ 0.34 (pauses ≤ 0.5); texture sounds
  (pencil, slide, ticks, whoosh, marker) halved while the narrator speaks.
- Score (`make_score.py`, L023's method re-voiced: pure sine voices, just intonation in D minor, deterministic): one held chord
  per chapter (I Dm, II Bb, III Gm, IV F, V A (the dominant: who wins, who loses), VI Bb) with a few slow held notes on top,
  swelling in after each chapter's first line and dying away inside the turn; the finale swells in under the lift-off and
  settles on D minor through the end screen, 5 dB lower once the voice has ended.
- Mix: `mix_soundtrack.py --project films/L024_inflation --music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3
  --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4` -> **-15.0 LUFS integrated, true peak -2.0 dBTP, LRA 2.5**,
  sample peak 0.80 (no clipping); the ducked score stem -33.1 LUFS (felt, not followed). Voice band check
  (`scratchpad/L024/s4/audio_check.py`, L023's: 100 ms windows where the voice is up, voice vs effects + score in 1-4 kHz):
  264 of 3,899 voiced windows have effects + score within 6 dB of the voice (6.8 %; L023: 7.3 %): short overlaps, mostly a
  stamp or coin on its word or a medallion strike as the next chapter's first word starts. The boss strike was moved from
  "do" to just after it (it masked the last word). The ending: the voice ends at 480.64 s, the score holds the end screen at
  about -26.7 dBFS and fades to silence with the picture (-133 dBFS in the last 50 ms).
- **A plain `tools/film_build.sh ... final` would break here**: build_sfx.py refuses the 'coin' cues and the plain mix has no
  score. Rebuild the sound with: `render.py --project films/L024_inflation --cues`, `python3 films/L024_inflation/make_sfx.py`,
  `python3 films/L024_inflation/make_score.py`, then the mix command above.

### Render and review
- Render (`scratchpad/L024/s4/render_full.sh`): `render.py --size 1920x1080 --workers 3` in two sequential halves (0-246.5 s,
  246.5-493.085 s; video only), 3,007 s + 2,606 s, joined losslessly (concat), then `audio/mix.m4a` muxed in (stream copy)
  -> **`out/final.mp4`: 14,793 frames, 493.1 s (8:13.1), 1920x1080, 30 fps, 1.70 GB, -15.0 LUFS, true peak -2.0 dBTP**. Then
  `burn_captions.py --style highlighter --workers 3` -> `out/final_captions.mp4`; `--srt-only` -> `out/captions.srt`.
  Speed: 0.8-1.0 fps a worker (1.0-1.25 s a frame on 3 busy workers; the lift-off frames cost about 7.6 s each at 1080p:
  every item of the film is in view and the camera blurs).
- Reviewed on the render (sheets in `out/review_*.jpg`): 24 evenly spaced frames, chapter 6 at its hits (24 frames: every
  figure lands on its word), the finale and the turns IV -> V and V -> VI (hallmark, medallion, arrival), the first half's
  turns I -> II -> III -> IV, frame 0 / the thumbnail, the captioned film.
- **End screen, measured** (`scratchpad/L024/s4/endcheck.py` on the render, the right 40 % above the 80 % line, every 0.5 s
  from 477.085 s to 493.0 s, 32 frames): plain navy velvet only: max luminance 34 (mean 13-15), no verdigris, no copper, no
  bright pixel. The coin spans 9-51 % across; the ring reaches about 52 %. The burned captions of lines 118-119 run in their
  band at the bottom centre (477.5-480.9 s), as in L022 / L023.
- Voice over the effects and score: `tools/voice_check.py` (Whisper base.en) on `audio/mix.m4a` and on the bare
  `audio/narration.m4a`: 88.8 % vs 88.9 % match, 106 vs 107 differing spans (the ASR's own number formatting and names);
  the four spans heard differently in the mix are ASR noise (e.g. "barrowers"), none sits under an effect.
- Captions (`out/review_captions.jpg`): in their band at the bottom, never on a figure; readable over the copper band.

### Thumbnail and pipeline
- `meta.json` `thumb_t` = **0.25** (frame 0's hold: WHO TOOK $360?, the drawer of 100 bills with 3.6 hollow, −$360 BUYING
  POWER GONE and the notes, all on from t = 0, the camera still; the tighter frame-0 camera is the most the layout allows:
  the question and −$360 sit at opposite corners, so the width binds). Long films use no `thumb_cut`. Looked at full size and
  at phone sizes (400 / 246 / 168 px wide): the question and −$360 read at 400 and 246 px. `output/L024_inflation_thumb.png` looked at full size: WHO TOOK / $360? about 11 % of the height a line, −$360
  about 9 %.
- `meta.json`: the description's dating made honest for airing on 30 Dec 2026 ("CPI figures as published by 25 Nov 2026 ... the
  10 Dec 2026 CPI release is not included", "Fed target range as of 25 Nov 2026 (3.75%-4%, held 28 Oct 2026; the Fed's 9 Dec
  2026 decision is not included)"), "charts marked as illustrations" added to the drawings line, "Nothing here is a product
  recommendation or a forecast." added; the old thumbnail block's `photo` (P08, not in the film) removed so it is not
  credited; `end_screen.note` updated. As `pipeline/upload.py` `build_body` builds it (chapters + 7 photo credits at the
  fullest level, with the license links, AI line, subscribe line, 4 hashtags): **4,581 bytes** (limit 5,000; target
  4,700); the localized descriptions es/pt/id/de/fr fit with the English text (4,815-4,865 bytes), hi falls back to summary +
  subscribe line (the uploader's rule).
- `photos.json`: P08, P09, P10 removed (unused); P06 / P07 described; recreation R4 (ch6 and the finale) added. `credits.md`
  written (7 photos, all CC BY 2.0, R0-R4, the synthesised sound and voice, the fonts).
- `python3 tools/film_spec.py films/L024_inflation` -> `pipeline/specs/L024_inflation.json` (title 51 characters, 126 scenes =
  119 lines + 7 photos), `output/L024_inflation.mp4` (re-encoded crf 21 from the captioned master: 818 MB, 493.1 s, 1920x1080, 13.3 Mb/s), `output/L024_inflation_thumb.png` (1440 x 810, 1.68 MB), `output/L024_inflation_chapters.txt`: 11
  chapters, first at 0:00, the shortest 23 s: 0:00 The $360 drawer · 0:34 How the CPI is measured · 1:29 A century of prices ·
  1:58 The 2021-2022 surge · 2:30 What causes inflation · 3:35 Why the Fed aims for 2% · 4:05 Interest rates, 2022-2026 ·
  4:49 Who wins, who loses · 5:53 The real-return formula · 6:16 $10,000 in three places · 6:41 Four moves you can make.
- Disk: the 720p drafts (`out/draft_ch0*.mp4`), the render halves, chunks, caption chunks and the score stem
  (`audio/mix_music.wav`) deleted; kept `out/final.mp4` (clean master, the thumbnail's source), `out/final_captions.mp4`,
  `out/captions.srt`, the contact sheets, strips and `out/review_*.jpg`.

### Unsure (stage 4)
- Judged without playback (none possible here): the score and the effects by measurement only (levels, the voice band, a
  transcript of the mix); the coin ring is this film's own synthesis (felt at 0.12-0.34 gain, never on its own).
- The end screen is calm but plain: the whole coin with its ring, the hollow wedge and −$360 on the boss for 12 s after the
  voice, the right 40 % empty velvet (as required). −$360 on the boss is about 30 px cap height at 1080p.
- Ch6 B's piles show 110 bills for ≈ $11,000 (ex20 = $11,017 rounds to 110.2 bills; the last count is 110 so no lone sliver of
  a bill sits on a 12th row); the cash pile keeps the exact 55.4.
- Ch6 C's three banks and their ?% tags are an illustration (no real bank or rate: the old research left current high-yield
  rates out); only the FDIC's 0.39% is a figure.
- Ch6 D's TIPS columns (heights 1.22 and 0.86 of the start) and ch6 F's long-term line are illustrations without figures,
  labelled so; the I bond bar's fixed part is drawn to its share of 5.51% (1.40 ÷ 5.51), the inflation part has no figure
  (the old research does not give it).
- Ch6 F's RAISE example: a 3% raise vs 3.7% prices = −0.7% (1.03 ÷ 1.037 − 1 = −0.675%), the same as the BLS real earnings to
  Sept 2026 (pay +3.0%, CPI +3.7%); labelled AN EXAMPLE and AS IN THE YEAR TO SEPT 2026 (BLS).
- The 5 turns' medallion strikes (scene.py) land 0.3 s before each chapter's first word; their stamp + coin ring overlap the
  first syllable a little (the voice-band check's worst window, 376.5 s).

### Added in stage 4
- `chapters/ch06.py`, `chapters/finale.py` (with `_sound`, the film's hand cues), `make_score.py`, `make_sfx.py`, `credits.md`.
- `items.py` (docstring): `Rail` (a year rail with a running bead), `CoinWedge` (the finale's hollow wedge of the whole coin),
  `BossMark` (a figure struck into the centre boss).
- `facts.py` stage-4 block (all asserted; `python3 facts.py` passes): `HOMES_LOST_V` / `HOMES_LOST_BILLS` (3.60 / 3.23 / 0.23),
  `EX_RATE_S`, `Y20_BILLS` (55, 110), `Y20_PATH`, `SRC_FDIC_AVG`, `TIPS_TERMS`, `SRC_TIPS`, `IBOND_V`, `IBOND_FIXED_SHARE`,
  `IBOND_ISSUED`, `IBOND_HOLD_S` / `IBOND_EARLY_S` / `IBOND_PENALTY_S`, `SRC_IBOND`, `RAISE_EX` / `RAISE_V` / `RAISE_MATH`,
  `FINALE_SHARE`; `PAYOFF[6]` reworded.
- `chapters/ch01.py`: frame 0's tighter hold and the slow pull-back over lines 1-2 (see "Continuity pass").
- `script.json`: `hero` / `typed` of lines 95-119 rewritten to what is built (text / spoken / gap_after / takes / fact_notes
  diffed: unchanged); `make_beats.py` re-run: 0 warnings. `LAYOUT.md`: ch6, the finale, the photo table.

## Done (stage 3, 21 Dec 2026)

- **Chapter 4 built** (`chapters/ch04.py`, lines 56-74, 215.3-287.6 s): see "What chapter 4 contains".
- **Chapter 5 built** (`chapters/ch05.py`, lines 75-94, 289.6-374.6 s): see "What chapter 5 contains".
- **Ch3 E fixed** (192-197 s held off-centre with the field's lower-left corner showing; `out/contact_ch03.jpg` regenerated): lines 49-50 now hold the station
  centred (zoom 0.899-0.917, the light on the left illustration); the FOMC excerpt (R2) lies on the right from the arrival,
  sunk dim under a `Veil` (strength 0.8), and lights up on "Fed" (the veil lifts from `W(51, "Fed") - 0.25`); its
  AN ILLUSTRATION note now shows from the arrival. Checked in stills 191.8-202.3 s.
- `items.py` (docstring updated, a "stage 3" block): `LitTxt` (Txt drawn dim until its word, so a station is laid out on
  arrival), `Seal` (a verdict seal: 'hollow' LOSE, 'solid' WIN, 'plain' IT DEPENDS; `ghost_from` = a dashed '?' slot),
  `Balance` + `OnPan` (a beam balance that tips on cue, bills sliding along the beam; items ride a pan), `Gauge` (a half
  dial whose needle swings), `Ring`; icons 'drawer', 'mirror' (rear-view), 'clock'.
- `facts.py`: a stage-3 block below stage 2's (all asserted): `SRC_GOAL`, `SRC_STL`, `STL_TITLE`, `RATE_BANDS` (the four
  dated target ranges in % points, each a quarter point wide), `RATE_MONTHS` (asserted from the dates), `RATE_NOW` /
  `RATE_NOW_S` 3¾–4%, `STEP_S` +¼ POINT, `RATE_RAISED` / `RATE_HELD`, `Q_ELEVATED` (the Sept 16, 2026 statement's words, as
  the old spec quotes them), `SRC_FOMC`, `SRC_FOMC26`, `DBL_V` / `DBL_YRS_S` (≈ 35 / ≈ 19 YEARS; (1+rate)^years = 2
  asserted), `DBL_MATH`, `NOT_FORECAST_S`, `SAV_V`, `SRC_FDIC`, `PAY_BILLS` / `PAY10_BILLS` / `PAY20_BILLS` (20, 14.88, 11.07),
  `ASSUMED_S`, `WAGE26_V`, `SRC_RE26`, `R_PLUS` +3.74%, `R4_S` 1.0374, `EXACT_V` / `SHORT_V` (−3.6 % vs −3.7 % -> −$360 vs
  −$370), `IDX_STEP_S`. `python3 facts.py` passes.
- `script.json`: `hero` / `typed` of lines 56-94 rewritten to what chapters 4-5 show (diffed: text, spoken, gap_after,
  takes and fact_notes unchanged); `beats.md` rebuilt with `make_beats.py` (0 warnings).
- `photos.json`: recreation R3 (ch4 D's typeset slip of the FOMC's Sept 16, 2026 words "Inflation remains elevated.") and R0c
  extended (the target, gauge, balance, seals, new icons). P03, P04, P05 now used (LAYOUT's photo table says so).
- Checks (final code): `out/contact_ch04.jpg` (44 stills) and `out/contact_ch05.jpg` (54 stills), `out/strips_ch04_05.jpg`
  (the turns 3->4, 4->5, 5->6 and every move inside both chapters; 8 frames each), 720p drafts with voice
  `out/draft_ch04.mp4` (211.5-290.6 s) and `out/draft_ch05.mp4` (286.6-377.6 s), frames pulled at the hit words
  (`out/draft_ch04_frames.jpg`, `out/draft_ch05_frames.jpg`). `margin.py ... 188 376.6`: only scene.py's turn holds (a
  text-free sliver of the previous hallmark plate at a frame edge while a medallion holds: 214.8-215.1, 289.2-289.4,
  376.1-376.4 s); `textsize.py ... 188 376.6 0.1 20`: 0 texts under 20 px (201); `rule4.py ... 188 376.6 49 94`: only the
  FOMC excerpt's own words (a document) and the category label FIXED-RATE BORROWERS (the group the voice names, like
  ch3's DEMAND / SUPPLY SHOCKS). Fixed after the passes: ch4 A's and ch5 A's items peeked into the medallion holds at the
  frame edge (they now appear at `L(first) - 0.1`, as the camera leaves the medallion); ch4 C's quarter-point ranges were
  thin dashes (now columns with the range on top, dashed skeletons on arrival); ch4 E's lower half was empty for 6 s (larger
  plates, a dashed LAG skeleton); ch5 A's BEHIND PRICES ran into the header, and its hatch covered the 0% / 0.39% figures;
  ch5 B's and D's seals covered the headers; ch5 E's seal type was 18.9 px (seals r 168); ch5 F's lone +?.??% (PRICES now
  waits dim beside it) and a stray ÷ beside the fraction; REPAYING IN CHEAPER DOLLARS repeated the voice (now WITH).

### What chapter 4 contains (`chapters/ch04.py`, slots 24-29, from the top right of the coin down its right side)

- A (56-58) THE GOAL · FEDERAL RESERVE: P03 (PHOTO: THE ECCLES BUILDING, / FEDERAL RESERVE BOARD, WASHINGTON DC); a target
  (three rings, a cross) whose bullseye takes 2% (verdigris) on "two", INFLATION, PER YEAR; two sunk plates: CPI · CHAPTER I
  (lights on "CPI") and PCE · THE GOAL'S YARDSTICK (PCE verdigris on "PCE"); an arrow from PCE to the target on "Measured";
  a ruler from ADOPTED JAN 24, 2012 draws on to a verdigris tag REAFFIRMED JAN 27, 2026 on "reaffirmed"; FOMC source.
- B (59-63) WHY AIM FOR 2%: 0%? on "zero" (AS THE GOAL, INSTEAD OF 2%); three sunk plates laid out dim with blank copper
  numerals, each struck and lit on its line: 1 MEASUREMENT BIAS / THE INDEXES MAY READ A LITTLE HIGH (a measured bar on
  "two", a shorter dashed one and ? on "closer"), 2 DEFLATION / FALLING PRICES MAY HURT MORE (three paper tags sink), 3
  SPACE FOR RATE CUTS / WHEN A RECESSION HITS (a rate bar, a verdigris arrow down on "cut"); SOME ECONOMISTS DISAGREE
  (a verdigris tag) on "Not"; FEDERAL RESERVE BANK OF ST. LOUIS, OPEN VAULT BLOG, JAN 16, 2019 + the post's title.
- C (64-66) THE KEY RATE · ITS TARGET RANGE, DECISION BY DECISION: one scale (130 px a point, 63 px a month from Mar 2022),
  0 / 2 / 4% lines (on "interest"); four columns, dashed with ? ranges on arrival: MAR 2022 0–¼% (BEFORE THE FIRST HIKE) on
  "near", JUL 2023 5¼–5½% (PEAK, verdigris) jumps on "five", SEPT 2024 4¾–5% (FIRST CUT) on "cut", DEC 2025 3½–3¾% (AFTER
  THE CUTS, verdigris) on "three"; a dashed line joins the ranges as the voice moves; SELECTED DECISIONS ONLY · OTHER
  MEETINGS NOT SHOWN. The voice says no years here: the screen dates every step.
- D (67-68) THE KEY RATE IN 2026: a magnified ruler (3¼-4¼%, 880 px a point) with the DEC 2025 range; on "quarter" the SEPT
  2026 range (verdigris) slides up out of it, an arrow, +¼ POINT; SEPT 16, 2026 on "September"; 3¾–4% on "three"; AS OF
  NOV 25, 2026 on "late"; HELD OCT 28, 2026; a typeset slip of the FOMC's words "Inflation remains elevated." (R3), marked
  on "elevated". Never the Dec 9 decision.
- E (69-71) THE BRAKE · HOW IT WORKS (an illustration): three sunk plates laid out dim: RATES UP / BORROWING COSTS MORE (a
  bank, an arrow up) on "Higher"; SPENDING DOWN / PEOPLE AND FIRMS BUY LESS (a person, a shop, an arrow down) on
  "People" / "less"; INFLATION EASES / PRICES RISE MORE SLOWLY (a gauge's needle drops out of its verdigris band) on
  "cools"; a dashed skeleton under them becomes a verdigris bracket and LAG (a clock) on "lag"; a rear-view mirror on
  "rear".
- F (72-74) DOUBLING TIME · SIMPLE MATH, NOT A FORECAST: two bars on one scale (60 px a year) that grow linearly while the
  voice speaks: 2% · THE GOAL to ≈ 35 YEARS on "thirty-five", 3.7% · 12 MONTHS TO SEPT 2026 (verdigris) to ≈ 19 YEARS on
  "nineteen"; at each bar's end one bill turns half hollow (ONE BILL BUYS HALF); a years axis; YEARS TO DOUBLE = LN 2 ÷
  LN (1 + RATE); three people on "everyone" who move apart on "same" (one up, verdigris; one down, grey: a lead into
  chapter V); the arrow out (down-left) on "way". Last key `E(74) − 0.15`. Then hallmark IV (GOAL 2% / RATES 3¾–4% · NOV
  25, 2026) and medallion V.

### What chapter 5 contains (`chapters/ch05.py`, slots 32-37, along the bottom and up the left side)

- A (75-77) RATE PER YEAR · WHAT THE MONEY EARNS VS PRICES: a hollow verdigris seal LOSE on "losers" (a dashed ? slot on
  arrival); CASH SAVERS on "cash" (CASH AT HOME, / LOW-RATE ACCOUNTS); three columns on one scale (160 px a point): CASH 0%
  (NO INTEREST) on "drawer", SAVINGS (its bar on "account"; US AVG, NOV 16), PRICES +3.7% (CPI-U, TO SEPT 2026) jumps on
  "inflation"; on "loses" a dashed verdigris line at the prices level and the gaps under it hatched, BEHIND PRICES; 0.39%
  (verdigris) on "zero", ringed on "according"; FDIC and BLS sources.
- B (78-81) FIXED-RATE BORROWERS · AN EXAMPLE: P04 (PHOTO: HOUSE KEYS ON DOLLAR BILLS) with a solid verdigris seal WIN on
  "winners" (the payoff of ch1's WHO WINS? · CHAPTER V tag); ASSUMED: 3% INFLATION on "three"; the payment as 20 bills (ONE
  BILL = $100) in three rows, dim on arrival: START $2,000 on "two" (THE PAYMENT: 20 BILLS); YEAR 10 on "ten", the last 5.1
  bills go hollow, ≈ $1,490 (verdigris) on "fourteen"; YEAR 20 on "twenty", the last 8.9 hollow, ≈ $1,100 on "eleven" (IN
  TODAY'S PRICES); AN EXAMPLE, NOT A QUOTE · THE PAYMENT DEFLATED AT THE ASSUMED 3%, COMPOUNDED YEARLY · ONE BILL = $100.
- C (82-84) THE TWIST · AN ILLUSTRATION: a beam balance (`Balance`), LENDER (a bank, 12 bills) and FIXED-RATE BORROWER (a
  home, 4 bills); on "moves" three bills slide along the beam to the borrower's pan (9 / 7 left) and the beam tips 8° the
  borrower's way, VALUE (verdigris); labels light on "lenders" / "borrowers"; on "cheaper" every bill left with the lender
  turns 30 % hollow: THE BANK IS REPAID IN / DOLLARS THAT BUY LESS; THE TWIST IS BIGGEST WHEN: 1 INFLATION HIGHER / THAN
  PEOPLE EXPECTED (struck on "higher"), 2 INCOME STILL / GROWING (on "income").
- D (85-87) PAY VS PRICES · 12 MONTHS TO SEPT 2026: P05 (AN ILLUSTRATIVE PHOTO: / AN UNNAMED WORKER) with a cream seal IT
  DEPENDS on "depends"; paper tags on one scale from the SEPT 2025 level (120 px a point; ch2 F's look as a callback): PAY
  rises 3.0 on "rose", +3.0% on "three"; PRICES 3.7 on "Prices", +3.7% on "three point"; a hollow REAL PAY tag on "Real"
  sinks 0.7 on "fell", −0.7% on "zero"; legend and BLS REAL EARNINGS, SEPT 2026 as notes.
- E (88-89) THE SCOREBOARD · ROUGHLY: one sunk plate, three rows laid out dim with dashed ? seal slots: CASH SAVERS ·
  LENDERS / EARNING LESS THAN PRICES RISE (drawer + bank) lights on "cash", LOSE on "lose"; FIXED-RATE BORROWERS /
  REPAYING WITH CHEAPER DOLLARS (home) on "Fixed", WIN on "win"; WORKERS / DEPENDS ON PAY VS PRICES (person) on "Workers",
  IT DEPENDS on "depending"; TENDENCIES, NOT RULES.
- F (90-94) THE REAL RETURN · WHICH SIDE ARE YOU ON?: left, a sunk plate with the formula set as a fraction, laid out dim
  and lit as the voice reads it (REAL RETURN = on "formula", 1 + RATE on "one", the bar on "divided", 1 + INFLATION, − 1
  on "minus"); SHORTCUT, ≈ RATE − INFLATION (verdigris) on "rate"; line 94: $10,000 on "ten", ÷ 1.0374 on "divided",
  ≈ $9,640 (verdigris) on "nine"; CPI-U: 324.8 TO 336.9 · ×1.0374. Right: THE DRAWER · CHAPTER I (100 bills, w 120, dim)
  lights on "drawer", its last 3.6 bills go hollow on "lost"; −$360 (verdigris) on "three", BUYING POWER GONE; −$370 (RATE −
  INFLATION) on "not", struck through on "seventy"; PRICES +3.74% on "three" (line 94); the arrow out (up-right) on "forty".
  Last key `E(94) − 0.15`. Then hallmark V (REAL RETURN / ≈ RATE − INFLATION) and medallion VI.

### What stage 4 must know (stage 3)

- Chapter 6 starts at slot 40 (top right of the inner turn) and runs down the right side and along the bottom (`along`
  of 6F = (−0.90, −0.43)): moves down, then left. Its station A appears in medallion VI's hold frame at the edge, as 4A and 5A
  did: start its items at `L(95) - 0.1` (not `- 0.8`) or `margin.py` flags them.
- Reusable now: `Seal` (ch6's four moves could be struck seals or Discs), `LitTxt` (lay a station out dim, light on the word),
  `Units` drawers (ch6 A's three homes: the same 10 x 10 look as ch1 A / ch5 F), `Gauge`, `Ring`, `Balance` + `OnPan`.
- `ctx.W` traps met in stage 3: W(66, "three") = "three and a half"; W(68, "three") = "three and three-quarters"; W(86,
  "three", nth=1) = "three point seven"; W(91, "one", nth=1) = the second "one plus"; W(93, "not") = 365.47 (the "not" before
  "three hundred and seventy"); W(94, "nine") = "nine thousand" (373.06); W(80, "ten") = "in ten years".
- Rule 5: typed labels must not repeat 3+ spoken words; hyphenated words count as two for `rule4.py` (FIXED-RATE BORROWERS is
  kept as the voice's category name). Spoken "if it stayed" made stage 1's `F.NOT_A_FORECAST` unusable in full: use
  `F.NOT_FORECAST_S`.
- Sound (stage 4): the new items cue their own sounds: `Seal` "stamp" (+ a small shake), `Balance` "whoosh" on the tip,
  `Gauge` "whoosh" on the needle swing, `JumpBar` "whoosh", `Disc` "stamp" (ch4 B numerals: shake off), `Strike` "pencil"
  (ch5 F's −$370), `Marker` "marker", `Tag` "slide", `Arrow` out "pencil".
- Renders: the 720p drafts (3 workers, CRF 20) took about 7-8 min each: 79 s of film (draft_ch04, 72 MB) and 91 s
  (draft_ch05, 84 MB). A probe sheet of 40-55 stills takes about 20-30 s; `strips.py` with 13 moves about 2.5 min.

### Unsure (stage 3)

- Ch4 C joins the four dated ranges with a dashed line (SELECTED DECISIONS ONLY · OTHER MEETINGS NOT SHOWN on screen): the
  real path had many steps in between that the old research does not list.
- Ch4 B's three reasons are short paraphrases of the St. Louis Fed post as the old spec summarises it (MEASUREMENT BIAS is
  the old spec's own term); the small drawings are illustrations without figures.
- Ch4 F's "ONE BILL BUYS HALF" restates "prices double" in the film's unit (no new figure). Its three people on line 74 are a
  lead into chapter V, not data.
- Ch5 C's 30 % hollow bills and the 8° tilt are a picture (labelled AN ILLUSTRATION · NO REAL AMOUNTS), not an amount.
- Ch5 A shows cash as 0% (NO INTEREST): definitional, not a sourced rate.
- FIXED-RATE BORROWERS is typed in ch5 B's header and E's scoreboard while the voice says it in lines 82 and 88 (a category
  label; `rule4.py` lists it).

## Done (stage 2, 21 Dec 2026)

- **The copper reads as metal now** (review: at 720p it looked like brown wood or leather). All in the shared board
  (`items.Coin`), so every chapter and the turns get it; `scene.py` only adds `board.film = film`:
  - the key light's REFLECTION (`Coin._light`, `_spec`, `_glint`): a bright radial band across the lathe lines (pale core,
    warm edges, the copper darkening away from it), placed a little behind the view's centre in a hold and lagging the
    camera in a glide (a weighted average of the camera's angle over the last 1.6 s), so it slides across the frame on every
    move and settles on arrival; it fades out in the far pull-back (the two world-scale lobes take over there);
  - crisp regular lathe lines (`_rings`): two repeating radial gradients, one cut line + one lit line about every 4 screen
    px, spacing quantised to powers of two in world px (a slow zoom drift does not make them crawl); the lit lines flare
    only inside the reflection band;
  - the groove: a copper floor, the outer wall a bright bevel that flares in the band, the inner wall in shadow, fine
    reeding; the fields' and plates' lips: a bevel (bright top-left, dark bottom-right) plus the band's glint;
  - the copper base and the two lobes in one sweep pass; the velvet and the coin's shadow are skipped when the coin fills
    the view. Render cost: board 0.579 s a frame at 1080p (stage 1: 0.586).
- **Ch1 fixes**: E (lines 15-17) arrives as a dashed bar holding station D's six icons (100% OF WHAT GOES IN THE BASKET);
  on "weighted" the bar fills and the icons slide to their shares (`Shift`), dashed borders and ??% skeletons appear, each
  icon turns dark ink when its segment fills (`Icon(recolor=...)`); RENT + OWNERS' EQUIVALENT RENT now on "rent". C:
  `BigBill` arrives whole (fully opaque from its first frame, dropping in from above; no grey fade) and the light reaches
  it as it lands. `out/contact_ch01.jpg` regenerated (44 stills).
- **Chapter 2 built** (`chapters/ch02.py`, lines 23-37, 89.7-148.3 s): see "What chapter 2 contains".
- **Chapter 3 built** (`chapters/ch03.py`, lines 38-55, 150.3-213.3 s): see "What chapter 3 contains".
- `items.py` (docstring updated): `Disc` (a struck copper medallion), `Series`, `JumpBar`, `PaperTag`, `MiniPlate`, `Burst`,
  `Orbit`, `BillFlow`; icons person, shop, box, truck, drop; `Icon(recolor=)`; `BigBill` drops in whole.
- `facts.py`: a stage-2 block below stage 1's (all asserted): `PATH_1913`, `IDX1913_S`/`IDX2025_S`, `YEARS_S`, `SRC_MPLS`,
  `CAGR_SAY`, `CENTS_SAY`, `LOW_N`/`LOW_S` (5 OF 6 YEARS: 2.1% OR LESS), `IDX_JUN21_S`/`IDX_JUN22_S` (271.7 / 296.3),
  `PEAK_PLUS`, `PEAK_GAP`/`PEAK_GAP_S` (40+ YEARS), `SRC_CPI22`, `WAGE22_V`, `SRC_RE22`, `SHOCK22_V`, `SHOCK26_V`,
  `SRC_SHOCK22`, `SRC_FED`, `Q_FED_KICKER`, `Q_FED_MARK`. `python3 facts.py` passes.
- `photos.json`: P02's crop tightened to the regular-gasoline price panel ([0.33, 0.04, 0.8, 0.35]; the old crop showed a
  fuel-additive brand panel) and only P02 re-graded (`assets/prep/photos/P02.jpg`, meta.json); recreation R2 (the FOMC
  statement excerpt) added; R0c extended (medallions, cents, the new icons, the labelled tags).
- `script.json`: `hero` / `typed` of lines 23-55 rewritten to what chapters 2-3 show (diffed: text, spoken, gap_after,
  takes and fact_notes unchanged); `beats.md` rebuilt with `make_beats.py` (0 warnings).
- Checks (final code): `out/contact_ch02.jpg` (29 stills), `out/contact_ch03.jpg` (38 stills), `out/strips_ch02_03.jpg` (every
  move of both chapters and the turns 1->2, 2->3, 3->4; 8 frames each), 720p drafts with voice `out/draft_ch02.mp4`
  (87.4-151.0 s) and `out/draft_ch03.mp4` (147.9-216.0 s), frames pulled at the hit words (`out/draft_ch02_frames.jpg`,
  `out/draft_ch03_frames.jpg`): every hit lands on its word. `margin.py ... 89.6 213.4`: nothing flagged;
  `textsize.py ... 89.6 213.4 0.1 20`: 0 texts under 20 px (116); `rule4.py`: only the FOMC excerpt's own words (a
  document: allowed). Fixed after the passes: P02's brand panel; ch2 A's empty close-up (1913 now lands on "go back", a
  $1 bill drops in on "nineteen"); ch2 B's ring touching its label; ch2 E's empty second plate on arrival and its crowded
  INDEX row (moved into the source line); ch2 F's small tags, thin arrival (legend now on arrival), the hole cutting the
  tags' type, and the arrow out crossing the source line (it now leaves on the left; ? sits beside PRICES); ch3 D's thin
  bars (one bigger scale, 140-px bars); ch3 F's empty quarters (a larger ring, off centre); ch3 E's two texts under 20 px
  and its close-up note under the caption line (it appears on the pull-back).

### What chapter 2 contains (`chapters/ch02.py`, right side down and along the bottom, slots 8-13; read its docstring)

- A (lines 23-24) a century timeline, x = years 1913 -> 2025, y = the price of $1 of 1913 goods (CPI-U annual averages ÷ 9.9,
  the old spec's selected years). Line 23 a CLOSE-UP (zoom 1.32-1.35) on the 1913 end: 1913 on "go back", a $1 bill on
  "nineteen"; the $1 price point on "one dollar"; on "then" the camera pulls back as the line draws on to ≈ $32.50
  (verdigris) on "thirty-two"; 112 YEARS on "hundred"; CPI-U ANNUAL AVERAGES 1913: 9.9 · 2025: 321.9 · 321.9 ÷ 9.9 ≈ 32.5.
- B (25-27) the 1913 dollar as 100 copper cents (dim on arrival): ≈ 3.2% PER YEAR on "three"; the cents light row by row on
  "nineteen thirteen dollar"; on "three cents" all but 3.1 go hollow (a sweep from the last row), ≈ 3¢ lands and the kept
  cents are ringed; −97% (verdigris) on "Ninety-seven", SINCE 1913 on "gone".
- C (28-29) THE GOAL: a blank copper medallion struck 2% PER YEAR on "two" (`Disc`: flash, stamp, shake); FEDERAL RESERVE ·
  ADOPTED JAN 24, 2012; the goal's dashed verdigris line draws out on "goal"; the bars 2015-2020 rise in turn on "twenty
  fifteen to twenty twenty" (360 px a point), each with its figure; 5 OF 6 YEARS: 2.1% OR LESS on "less".
- D (30-31) a new scale (125 px a point): the goal line and the 2015-2020 bars small; 2021's bar jumps through the line on
  "jumped" (overshoot, a burst, a camera shake), 4.7% on "Four"; 2022's bar (verdigris) on "eight", 8.0%, THE YEAR'S AVERAGE.
- E (32-33) THE PEAK: index plates JUNE 2021 271.7 -> JUNE 2022 296.3 (a verdigris bracket under the second on "June"); +9.1%
  struck into a plate on "nine" (`Strike_`); LARGEST 12-MONTH RISE SINCE NOV 1981 on "biggest"; a ruler NOV 1981 ... JUNE 2022,
  40+ YEARS on "forty".
- F (34-37) PAY VS PRICES · 12 MONTHS TO JUNE 2022 as paper price tags on one scale from the June 2021 level (62 px a point):
  PAY rises 5.1 on "rose" (+5.1% on "five"), PRICES 9.0 on "Prices" (+9.0% on "nine"); a hollow REAL PAY tag appears on
  "real" and sinks 3.6 on "fell" (−3.6% on "three"); a legend (AVERAGE HOURLY EARNINGS · CPI-U, SEASONALLY ADJUSTED · PAY
  ADJUSTED FOR PRICES); a verdigris ? beside PRICES on "what"; the arrow out on the left on "fast". Last key `E(37) − 0.15`.
- Then scene.py's turn: hallmark II (A 1913 DOLLAR / ≈ 3¢ OF BUYING POWER) and medallion III.

### What chapter 3 contains (`chapters/ch03.py`, up the left side, slots 16-21; read its docstring)

- A (38-39) three blank copper medallions struck 1 · 2 · 3 with their icons (basket, oil drop, bank) in a triple stamp on
  "three engines"; DEMAND, SUPPLY SHOCKS, MONEY & CREDIT (verdigris underlines) on their words.
- B (40-42) 1 · DEMAND (an illustration, no amounts): each engine station's header is its own small struck medallion; dim
  buyers (person, shop, a columned building) light on "people", "businesses", "governments" (icons only: the voice names
  them); a pile of bills grows on "buy" (MONEY TO SPEND); five crates light on "economy" (WHAT GETS MADE); the price tags over
  them lift on "raise prices"; the pile grows again on "money", a verdigris arrow and a stream of bills on "chasing".
- C (43-45) 2 · SUPPLY SHOCKS: P02 (PHOTO: A GAS STATION SIGN, MAY 2011 · ITS PRICE IS NOT A 2022 FIGURE); an oil drop
  lights on "oil" and ripples through a truck, a crate and a basket on "ripples through everything"; 12 MONTHS TO JUNE 2022;
  ENERGY +42% on "forty-two", GASOLINE +60% (verdigris) on "sixty".
- D (46-48) AGAIN · 12 MONTHS TO SEPT 2026: four bars on one scale (52 px a point) over the dashed June 2022 bars (+42%,
  +60%): ENERGY +20.4% on "twenty" (the 3rd "twenty"), GASOLINE +34.2% on "thirty-four", ALL ITEMS +3.7% on "But", CORE
  (EX. FOOD, ENERGY) +2.6% (verdigris) on "two point six".
- E (49-51) 3 · MONEY & CREDIT: (stage 3: the station now holds CENTRED for lines 49-50 and the FOMC excerpt waits dim on
  the right from the arrival, lighting up on "Fed"; stage 2 had a close-up on the left half) an illustration: a bank, CHEAP
  LOANS on "cheap", bills flowing to a basket on "flows", SPENDING outruns OUTPUT on "outrun" (the overshoot hatched
  verdigris); the FOMC statement (R2, a typeset excerpt of its real words, size 106) and "primarily determined by monetary
  policy" marked from "primarily".
- F (52-55) THE LOOP · AN ILLUSTRATION: three blank medallions on a ring round INFLATION; struck in turn: EXPECTATIONS (a
  rising chart) on "expect", WAGES UP (a worker) on "raises", PRICES UP (a shop) on "raise prices"; the ring's arrows draw
  on "workers", "Businesses", "cycle"; a verdigris bead runs round from "turning" (`Orbit`); ? on "who's"; the arrow out on
  "stop". Last key `E(55) − 0.15`. Then hallmark III (DEMAND · SUPPLY · CREDIT / + EXPECTATIONS) and medallion IV.

### What stages 3-4 must know (stage 2)
- The look is in the board: do not paint copper anywhere else. The reflection band lags the camera by itself (it reads
  `film.camera` at earlier times); a long hold keeps it about 16 % of the frame width behind the view's centre, on the side
  the camera came from. It is brightest under the fields' bottom lip, i.e. under the burned captions: fine.
- New items worth reusing: `Disc` (ch4's 2% or the three WHY NOT 0% reasons, ch6's four moves), `PaperTag` + `Shift` (ch5 D's
  PAY +3.0% vs PRICES +3.7% -> REAL PAY −0.7%: the same picture as ch2 F; reuse it as a callback), `JumpBar` (ch4 F's doubling
  bars), `MiniPlate` (dated readings: ch4 D's rate as of NOV 25, 2026), `Series` (ch4 C's rate path, ch6 B's 20 years),
  `BillFlow` (ch5 C's value moving from lender to borrower), `Orbit`.
- Each engine station in ch3 opens with a small struck medallion + name (a header); ch4-6 may echo it for the four moves.
- `ctx.W` traps met in stage 2: W(23, "go"); W(24, "one") (not "Something"); W(29, "twenty", nth=2) = the last "twenty";
  W(47, "twenty", nth=2) = "about twenty" (the first two are the year); W(48, "But").
- `margin.py ... 0 216` flags only scene.py's turn 3->4: during medallion IV's hold (214.8-215.1 s) a text-free sliver of
  hallmark III's plate shows at the left edge (the turn's own framing on the left side of the coin; not chapter code).
- Rule 5 and dates: dated labels on figures (12 MONTHS TO JUNE 2022, JUNE 2021 / JUNE 2022 plates, ADOPTED JAN 24, 2012) and
  axis years repeat what the voice dates; that is deliberate (every figure carries its date), as in ch1. Category labels
  (DEMAND, SUPPLY SHOCKS, MONEY & CREDIT) name the engines the voice lists (LAYOUT's own plan).
- Renders: the 720p drafts ran at 1.5-1.9 fps a worker on 3 workers (64 s of film in about 7 min); a 64-s 720p draft is
  about 100-150 MB.

### Unsure (stage 2)
- The reflection band is a strong light under each field at the bottom of the frame (under the captions' box) and
  brightest in the turns: worth a look in the full render; `_spec`'s core alpha (215) and the dark falloff (150) are the
  knobs.
- Ch2 A's line uses the old spec's selected years only (1913, 1930, ... 2010, 2025), joined straight (SELECTED YEARS on
  screen); 2010 -> 2025 is one straight segment.
- Ch2 F's tags rise by percentage points from the June 2021 level; REAL PAY is shown as its own −3.6% (not as the 3.9-point
  gap between the tags, which would contradict ch5's $360-not-$370 point).
- Ch3 D labels core inflation CORE (EX. FOOD, ENERGY) to avoid typing the voice's "food and energy".
- Ch3 B/E/F are illustrations (labelled); B's buyers are icons only.

## Done (stage 1)

- `facts.py`: the old spec's docstring (every source comment [CPI26] ... [TD-T], its "Hypothetical" and "Left out" notes),
  all its constants, derived numbers, asserts and its summary print, copied VERBATIM between the two `====` markers (the
  scene list and spec dict are not copied); a DATING note in the header; below the markers the film-only block (all
  asserted): `D()` / `PCT()` formatters, the bill unit (`BILL`, `UNIT`, `N_BILLS` 100, `LOST_BILLS` 3.6, `KEPT_BILLS` 96.4),
  every on-screen string per chapter (ch1: `P_S`, `LOST_S` −$360, `KEPT_S` ≈ $9,640, `YOY_S`/`YOY_PLUS` 3.7%, `R_S` 3.74%,
  `PERIOD`, `ITEMS_S`/`CATS_S`/`POP_S`, `WEIGHTS`/`WEIGHTS_S` 36/14/6/44, `IDX0_S`/`IDX1_S` 324.8/336.9, `IDX_BASE`, `CHECKED`
  NOV 25, 2026, `RELEASED`, `NOTICE`, `Q_NO_DATA` (the BLS notice's words), `SRC_*`, `EXAMPLE`, `DOLLAR_NOW_S` ≈ 96¢,
  `LOST_PCT_S`; ch2: `X1913_S`/`X1913_SAY` $32.50, `YEARS_1913` 112, `CAGR_S` 3.2%, `CENTS_S` 3¢, `CENTS_KEPT` 3.1, `GONE_S`
  −97%, `ANNUAL_S`, `PEAK_S` 9.1%, `PEAK_SINCE`, `WAGE22`, `GOAL_*`; ch3: `SHOCK22`, `SHOCK26`, `Q_FED` (the Fed's words); ch4:
  `RATES` (the dated steps), `DBL_S` 35/19, `NOT_A_FORECAST`; ch5: `SAV_S`, `PAY_S`/`PAY10_S`/`PAY20_S`, `WAGE26`, `NOT_370`,
  `DIV_S`; ch6: `HOMES`, `WATERFALL`, `Y20`, `IBOND`), the medallions `CHAPTERS` and payoffs `PAYOFF`, `DISCLAIMER`.
  `python3 films/L024_inflation/facts.py` re-runs every assert (all pass; it prints the old spec's one summary line).
- `script.json`: 119 lines in 6 takes (= the 6 chapters; lines 118-119 are the finale, inside take 6), `text` / `spoken` /
  `hero` / `typed` / `gap_after`, and 37 `fact_notes` (the remake statement, the old spec's 14 source comments and its
  hypothetical note verbatim, its assumptions, the DATING rule, the arithmetic of every figure, the rounding in the voice,
  the story order, what was cut, the pronunciation tests, the world). Lint: 0 warnings; `beats.md` is timed. Generated by
  `scratchpad/L024/make_script.py` + `notes.py` (scratch; do not regenerate: the voice is frozen). Lines 1-22 `hero` /
  `typed` were rewritten to what chapter 1 shows (diffed: text, spoken and gap_after unchanged); lines 23-119 carry stage
  1's plan. Story (time only moves forward after take 1): ch1 the cold open in 2025-2026 (the $10,000 drawer, "nobody took a
  single bill", the definition, the tease "some people come out ahead", how the BLS measures it, the basket's weights, the
  index 324.8 -> 336.9, "the latest yearly figure when these numbers were checked, in late November 2026", no figure for
  October 2026); ch2 the one bridge back ("go back to 1913") then forward: $1 -> $32.50 "a hundred and twelve years later",
  3%+ a year, 3 cents, −97%, the 2% goal (2012), 2015-2020, 2021, 2022, the June 2022 peak, real pay −3.6%; ch3 the three
  engines (June 2022 energy/gas, Sept 2026 again, core 2.6%, the Fed quote, the expectations loop); ch4 the Fed (2%, PCE,
  reaffirmed Jan 2026, why not zero, the rate path WITHOUT spoken years (dated on screen), Sept 2026 +¼, "where they stood
  in late November", the lag, doubling 35 / 19 "if it stayed"); ch5 savers, fixed-rate borrowers (the $2,000 example: pays
  off ch1's tease), workers (Sept 2026), the scoreboard, the formula and the drawer's math ($360 not $370); ch6 three
  homes, twenty years, four moves (emergency fund, TIPS, I bonds, long-term money, the raise check); finale: "Inflation never
  takes your money. It takes what your money can do." Cut from the old video: the chapter-title lines, the "what you'll
  learn" bullets, the spoken waterfall (its figures stay in facts.py), "the next report is due December tenth" (past at
  airing), the subscribe line (no "we", no spoken subscribe).
- Voice: **Chatterbox** (`films/_kit/voice.json`), lead 0.4 s, tail 12.444 s, one take per chapter, chapter pauses 2.0 s
  (`gap_after` of lines 22, 37, 55, 74, 94), line 117's `gap_after` **3.2 s** (the finale's pull-back; set before the
  build); the tail makes the end screen exactly the last 16.0 s from `L(118) − 0.4` (re-split with `KEEP_TAKES=1`, no
  re-voice). `audio/takes/*.wav` (commit them: Chatterbox is not deterministic across machines; a line's seed is 1000 x
  id), `audio/narration.m4a`, `audio/timing.json`, `audio/words.json` (measured word times, newer than timing.json),
  `audio/voice_check.json` (all 119 lines, from the only full build: nothing was re-voiced). Speech 413.6 s + pauses,
  lead and tail; total **493.09 s (8:13.1)**. Pronunciation test before the build (Chatterbox + Whisper small.en and
  medium.en, `scratchpad/L024/tools/name_test.py`): "CPI", "C-P-I" and "C. P. I." are all heard "CPI" (plain "CPI" used);
  "PCE", "TIPS" (heard "tips"), "I bonds", "Saint Louis", "Bureau of Labor Statistics" and the index readings ("three
  twenty-four point eight") read right. Voice check (Whisper small.en on every line during the build): 111 lines ≥ 0.97,
  the lowest 0.88 (lines 59, 105); re-heard with Whisper **medium.en, beam 5** (`scratchpad/L024/tools/beam5.py`): 40 "First,
  demand." (split_takes' one flag: a short, slow line; its cut is right), 58 (small.en dropped "It"; medium.en hears it), 59
  "St. Louis Fed" (spelling), 66 / 98 / 100 (number formatting), 105 "U.S." / "inflation protected" (spelling), 106-107
  "principle" for "principal" (homophone). Nothing is really misheard: nothing was re-worded or re-voiced.
  **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice`
  (except with `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move. (`hero` /
  `typed` may be edited; then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project
  films/L024_inflation`.)
- `meta.json`: title (51 chars, the old spec's: no clearly better one), description **2,557 bytes before credits and
  chapters** (summary, the dating, the assumptions incl. "drawings ... not real currency" and "typeset recreations quoting
  only their real words", 13 sources with URLs, disclaimer, 5 hashtags). Measured as `pipeline/upload.py` `build_body`
  builds it with ALL 10 photos credited at the fullest level and the chapters: **4,673 bytes** (unused photos drop out and
  free more). Tags and localizations (es, pt, hi, id, de, fr) = the old spec's; sources, disclaimer, the old thumbnail block
  (−$360 / $10K in a drawer / NOBODY TOOK IT; the real thumbnail is the hook frame: `thumb_t` 1.6 for now, stage 4 decides),
  `pillar` money_math, `remake_of`, 11 YouTube chapters as `{"title", "line"}` (lines 1, 11, 23, 30, 38, 56, 64, 75, 90, 95,
  101; the shortest 23.3 s: 0:00 The $360 drawer · 0:34 How the CPI is measured · 1:29 A century of prices · 1:58 The
  2021-2022 surge · 2:30 What causes inflation · 3:35 Why the Fed aims for 2% · 4:05 Interest rates, 2022-2026 · 4:49 Who
  wins, who loses · 5:53 The real-return formula · 6:16 $10,000 in three places · 6:41 Four moves you can make),
  `end_screen` {start 477.085, end 493.085, after line 117} (16.0 s; lines 118-119 are spoken under it).
- `photos.json` + `assets/`: 10 credited photos from `assets/photos/` (all CC BY 2.0, none fetched: they were the old
  inflation videos' photos), graded `natural`; P02 cropped to the gas sign's price panel (no brand logo). Recreations R0
  (the coin and its world), R0b (the bills), R0c (envelope, price tags, icons), R1 (the BLS notice excerpt). Table in
  LAYOUT.md. Only P01 is used so far.
- `LAYOUT.md`: look, world, metaphor, accent, the bill unit, geometry (the spiral, slots, fields, signs), the chapter
  table, the camera path and the turn, a station plan for chapters 2-6, the finale and end screen, the photo table.
- `scene.py` (scaffold: the look, the coin, the caption mask, the hallmarks and medallion strikes, the turns, placeholders,
  the placeholder finale with the end-screen composition), `items.py` (this film's items; docstring lists them),
  `probe_ch.py` (contact sheet per chapter; `L024_PROJECT=<dir>` probes a scratch copy), `fonts/` (Bebas Neue cond,
  Liberation Serif, Homemade Apple; LICENSES.txt; copied from L023).
- **Chapter 1 complete**: `chapters/ch01.py`, lines 1-22, 0:00.4-1:27.7 (87.3 s). See below.

### What chapter 1 contains (`chapters/ch01.py`, the outer turn along the top of the coin, slots 0-5; read its docstring)

- A (slot 0, 12 o'clock), lines 1-2, **frame 0**: WHO TOOK / $360? (330, $360? verdigris), THE DRAWER: 100 BILLS, ONE BILL =
  $100 · NOTHING SPENT, AN EXAMPLE ON REAL US PRICE DATA / SEPT 2025 – SEPT 2026 · BLS CPI-U; right: the drawer, 100 cream
  bills (10 x 10, w 140), the last 3.6 hollow (dashed verdigris, the 97th cut 0.4 / 0.6), −$360 (300, verdigris) · BUYING
  POWER GONE. All on screen at t = 0 (`fade_in` 0). "quietly": a verdigris ring round the hollow bills; "single": a dashed
  verdigris frame round all 100, ALL 100 STILL THERE. The camera nearly still; the light walks question -> bills.
- B (slot 1), lines 3-5: the whole station is laid out on arrival (dashed bars, $??,??? / $?,??? / +?.?% skeletons): THE SAME
  $10,000, ONE YEAR ON; ON PAPER $10,000 on "ten" + a full cream bar; WHAT IT BUYS · IN SEPT 2025 PRICES: the same bar to
  96.4 % on "nine", ≈ $9,640 (verdigris), the missing 3.6 % hatched verdigris + an arrow: −$360; US PRICES +3.7% on "three
  point"; source note.
- C (slot 2), lines 6-10: lines 6-7 a CLOSE-UP on the left half (zoom 1.18-1.21): INFLATION (330), a dashed verdigris
  envelope on "never" (NO BILL), the $1 bill drops in on "bill" and on "shrinks" its right 3.6 % turns hollow: $1 NOW BUYS
  ≈ 96¢ / OF LAST YEAR'S BASKET; line 8 pulls back: the tag WHO WINS? · CHAPTER V on "ahead" (ch5 pays it off); lines 9-10:
  eight paper price tags (no prices) on a rail, six lift on "rise" with verdigris arrows, two sink; a verdigris bracket and
  MOST GO UP on "most"; AN ILLUSTRATION · NO REAL PRICES.
- D (slot 3), lines 11-14: P01 (a supermarket aisle) left, THE BASKET: WHAT HOUSEHOLDS BUY; right: BLS on "Bureau" (the voice
  says the full name: the screen does not repeat it), ≈ ??,??? / ???+ skeletons from the arrival, ≈ 80,000 PRICES EVERY
  MONTH on "eighty", 200+ CATEGORIES on "two hundred"; six line icons on their words (home "Rent", basket "groceries", pump
  "gas", car "car", cross "doctor", phone "phone"); on "basket" a dashed verdigris basket round them (they turn verdigris);
  = CPI on "CPI"; CPI-U COVERS 90%+ / OF THE US POPULATION; BLS, CPI QUESTIONS AND ANSWERS.
- E (slot 4), lines 15-17: THE BASKET'S WEIGHTS · CPI-U · DEC 2025; one bar = the basket (100%, grey) on "weighted"; SHELTER
  turns verdigris (35.6 % of the bar) on "Shelter", 36% on "thirty", RENT + OWNERS' EQUIVALENT RENT; FOOD (cream) 14% on
  "fourteen"; ENERGY (pale) 6% on "six" (label above on a leader: the segment is narrow); EVERYTHING ELSE 44% (grey); BLS
  relative-importance source.
- F (slot 5), lines 18-22: line 18 a CLOSE-UP on the index pair (zoom 1.60-1.63): THE INDEX · CPI-U · US CITY AVERAGE ·
  1982–84 = 100, SEPT 2025 324.8 on "three twenty", the arrow + SEPT 2026 336.9 on "three thirty"; line 19 pulls back: =
  +3.7% IN 12 MONTHS on "three point", AS CHECKED NOV 25, 2026 / LATEST: SEPT 2026 · RELEASED OCT 14, 2026 on "checked", an
  OCT 2026 slot with a grey ?; line 20: a verdigris — and NO 12-MONTH FIGURE on "no yearly"; line 21: the BLS notice as a
  typeset excerpt (R1) on "shutdown", "did not collect survey data for October 2025" marked on "collected"; line 22: a
  verdigris ? beside +3.7% on "is it" and a verdigris arrow out along the groove. Last key `E(22) − 0.15`.
- Then scene.py's turn (87.7-90.2 s): hallmark I (I · THE QUIET LOSS / THE DRAWER, ONE YEAR / −$360 · NO BILL TAKEN) struck at
  88.0 s and held 88.2-88.5 s, the camera follows the groove down to medallion II (CHAPTER II · A CENTURY OF PRICES ·
  1913–2022), held 89.2-89.6 s and struck at 89.4 s; chapter 2 (placeholder) lands on 2A at 90.2 s.
- Checked (final code): `out/contact_ch01.jpg` (frame 0, a still per line and 16 in-between moments at the hits, the
  close-ups and the turn), `out/strips_ch01.jpg` (A->B, B->C into the close-up, C's pull-back, C->D, D->E, E->F, F's
  close-up pull-back, F -> hallmark I -> medallion II -> 2A; 8 frames each), the 720p draft with voice `out/draft_ch01.mp4`
  (0-92.5 s) and 27 frames pulled from it at the hit words (`out/draft_ch01_frames.jpg`): every hit lands on its word. Fixed
  after the passes: "→" printed as a box in Bebas (`F.PERIOD` now uses "–"); C's close-up put NO BILL under the caption line
  and showed a wide copper strip (content raised, aim moved); the price tags ran to 2.6 % of the right edge (moved in, made
  bigger); B, D and F arrived half-empty (now laid out on arrival with dashed bars and verdigris `?` figures); D's CPI-U line
  was shrunk to unreadable by `max_w` (now two lines); F's right half was empty through line 19 (now AS CHECKED NOV 25, 2026
  and the OCT 2026 slot) and its close-up on line 18 left half the frame empty (zoom 1.60-1.64, held to the end of the
  line); the BLS excerpt overflowed its paper (size 100, no grey rows); the turn's medallion hold sat under the caption line
  (the sign now sits about 42 % down); the header THE SAME $10,000, A YEAR LATER and two notes typed "a year later" /
  "consumer price index" that the voice says (reworded). `scratchpad/L024/tools/margin.py films/L024_inflation 0 91.6`
  finds nothing closer than 5 % to an edge in a hold and nothing readable under the 74 % line; `textsize.py ... 0 91.6 0.1
  20` finds no text under 20 px caps at 1080p (65 texts); `rule4.py ... 0 91.6 1 22` finds only the BLS notice's own words
  (a document: allowed; the SEPT 2025 / SEPT 2026 date labels on the figures are deliberate: every figure carries its date).
- The placeholder finale was probed at 474.1-492.9 s: from the end screen's start (477.085 s) the coin sits 9-51 % across
  and the right 40 % is plain navy velvet to the end.
- Render speed: about 0.75 s a frame at 1080p on one worker (720p drafts ran at 1.7-2.3 fps a worker on 3 workers); the
  full 1080p film (14,800 frames) needs about an hour on 3 workers. The 92.5-s 720p draft is 142 MB (the film grain and the
  turned copper are high-detail): expect a final file of 1.5-2 GB like L023's; free disk is about 12 GB.

### What stages 2-4 must know
- Keys: first `L(first) + 0.55`, last `E(last) − 0.15`; arrive on a station about 0.45 s after its first line starts, leave
  it about 0.1 s before its last line ends; the glide between two fields is 4,600 px along the groove (0.9-1.1 s). In a
  chapter on the right or left side of the coin the moves run vertically (the stations stack down / up): that is the spiral,
  keep it.
- **No station may arrive half-empty**: lay it out on arrival with skeletons (dashed bars, `Land(..., spin_from=...)` `?`
  figures, dark unlit prints that light up on their word, as L023 did with `Print.dim`) or use a close-up on the filled half
  until the pull-back (ch1 C, F). No dashed empty slots that read as missing images.
- Chapter V must pay off ch1's tease (the tag WHO WINS? · CHAPTER V): the fixed-rate borrower is the one who "comes out
  ahead". Ch5 F calls the drawer back (−$360, not −$370; `F.DIV_S`): reuse ch1 A's look (`Units`, 10 x 10, w 140).
- The unit: ONE BILL = $100 in every chapter where bills appear; ch2 B's 1913 dollar is better shown as 100 cents
  (`Units(kind="cent")`, `F.CENTS_KEPT` 3.1 of 100 left) than by changing what a bill is worth.
- P02 (the gas sign) is a 2011 photo: say PHOTO, MAY 2011 on screen next to it; its price is not a 2022 or 2026 figure.
  P05 (a worker) is an unnamed person: label it as an illustrative photo.
- Line 51 is the Fed's own sentence (paraphrased by the voice); show it as a typeset excerpt of its real words (`F.Q_FED`,
  add recreation R2 to photos.json), never typed as a title.
- Stage 4 (sound): the items already cue their own sounds (hallmark + medallion strikes "stamp", `PriceTags` ticks, `Icon` and
  `Envelope` pops, `BigBill` slide + snip, `Arrow` / `Marker` pencil and marker, `Units` ticks when counts change after t = 0);
  the finale's 3.2 s pull-back after line 117 is silent in the voice: it wants a whoosh / riser and the score's lift. The
  hook's bills and −$360 are static at t = 0 (no sound). Make the score like L023's `make_score.py`.

### Unsure (stage 1)
- The look: copper and dark mirror fields are warm and dark; the turned finish, the sheen lobes, the reeded groove and the
  verdigris keep it reading as metal (not L019 charcoal, not the `wall` cork look). The whole-coin pull-back (the end screen)
  is the strongest image: worth a look by the owner.
- Ch1 C shows "$1 NOW BUYS ≈ 96¢" (derived: 100 ÷ 1.03738 = 96.4¢, asserted as `F.DOLLAR_NOW_S`) and its tags (six of eight
  up) are an illustration, labelled AN ILLUSTRATION · NO REAL PRICES.
- The voice says "the latest yearly figure when these numbers were checked, in late November 2026" and "where they stood in
  late November": honest at airing (30 Dec), after the Dec 9 Fed decision and the Dec 10 CPI release, which the old research
  does not have. If the owner wants the newer figures, that is new research (not allowed in this remake).
- Chapter 6 is the longest (97.7 s, 316 words, 23 lines): stage 4 carries it plus the finale, the sound and the render.

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Stations (slots) | Hallmark struck after it | State |
|---|---|---|---|---|---|---|---|---|---|
| 1 I The quiet loss | `chapters/ch01.py` | 1-22 | 0.40 | 87.69 | 87.3 s | 264 | 0-5 (top, 12 -> 3 o'clock) | THE DRAWER, ONE YEAR / −$360 · NO BILL TAKEN | BUILT (stage 1) |
| 2 II A century of prices | `chapters/ch02.py` | 23-37 | 89.69 | 148.33 | 58.6 s | 179 | 8-13 | A 1913 DOLLAR / ≈ 3¢ OF BUYING POWER | BUILT (stage 2) |
| 3 III What causes it | `chapters/ch03.py` | 38-55 | 150.33 | 213.27 | 62.9 s | 171 | 16-21 | DEMAND · SUPPLY · CREDIT / + EXPECTATIONS | BUILT (stage 2) |
| 4 IV The Fed's brake | `chapters/ch04.py` | 56-74 | 215.27 | 287.60 | 72.3 s | 225 | 24-29 | GOAL 2% / RATES 3¾–4% · NOV 25, 2026 | BUILT (stage 3) |
| 5 V Who wins, who loses | `chapters/ch05.py` | 75-94 | 289.60 | 374.57 | 85.0 s | 263 | 32-37 | REAL RETURN / ≈ RATE − INFLATION | BUILT (stage 3) |
| 6 VI What you can do | `chapters/ch06.py` | 95-117 | 376.57 | 474.29 | 97.7 s | 316 | 40-45 | KEEP PACE / MEASURE IT AGAINST PRICES (struck at E + 0.30 by finale.py) | BUILT (stage 4) |
| Finale | `chapters/finale.py` | 118-119 | 477.49 | 480.64 | 3.2 s + 12.44 s tail (end 493.09) | 12 | hallmark VI, then the lift-off (475.1-477.0) to the whole coin | | BUILT (stage 4) |

Words: 1,430 spoken. Pauses between chapters: 2.00 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`.
**End screen**: the last 16 s are 477.085-493.085 (`meta.json` `end_screen`), from `L(118) − 0.4`; line 117 ends at 474.285
and its 3.2 s gap is the pull-back. Stage loads: stage 2 = 350 words (121.5 s), stage 3 = 488 words (157.3 s), stage 4 =
328 words (97.7 s + the finale) plus sound, render and pipeline files.

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six fields over a TO BUILD line), so the film always builds. Copy the shape
of `chapters/ch01.py` (one block per station, A ... F, each ending with its camera keys).

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) − 0.3, E(last) + 0.4]`. Items may appear up to 0.8 s
   before `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there** (hallmark struck at
   `E + 0.30`, plate held `E + 0.55 .. E + 0.85`, the medallion held `L − 0.45 .. L − 0.10` and struck at `L − 0.30`). Put a
   chapter's LAST key at **`E(last) − 0.15`** and its FIRST key at **`L(first) + 0.55`** (L023's eased timing). Chapter 6
   ends on its last station at `E(117) − 0.15`; the finale owns everything after.
2. **Own stations only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order (the groove's order). Keep content within
   `x ± 1780` and `y ± 780` of a station's centre (its mirror field is 3800 x 1760; type at least 7 % below the frame's
   top, everything else 5 % inside, nothing readable below the 74 % line). Do not draw on the hallmark plates or the
   medallions (scene.py owns them). End the chapter with a verdigris `Arrow` out of station F along `ctx.along(n, 5)`.
   Stations are upright: never rotate a whole station; small `rot` on prints and cards is fine.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when `facts.py` asserts it: add the assert in a new block below stage 1's, never inside the verbatim
   block). **A fact lands at once: `ctx.Land(x, y, size, value, t, fmt=lambda v: F.SOME_S, spin_from=...)`** or is static
   text; never a rolling number. Unit grids (`items.Units`) are pictures, not numbers: fine to fill, empty or repaint.
4. **Dating, as the old spec**: every figure keeps its own date; the Fed's range is AS OF NOV 25, 2026 (held Oct 28,
   2026); there is no 12-month CPI figure for October 2026; never report the Dec 9, 2026 Fed decision or the Dec 10 CPI
   release (the old research does not have them). Examples say EXAMPLE / ASSUMED / ILLUSTRATION on screen; the doubling
   times and the 20-year path say NOT A FORECAST.
5. **Show a phrase one way**: do not type on screen, word for word, what the narrator says (3+ consecutive words, years
   too). Check with `scratchpad/L024/tools/rule4.py PROJECT T0 T1 first last` (years by hand).
6. **One accent: VERDIGRIS** (`ctx.ACCENT`) = the key figure of a line, marks, brackets, arrows, what inflation takes.
   INK (cream) for everything plain; MUTE for notes; GHOST for dashed skeletons. No other colour.
7. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New
   reusable items go in `items.py` (add a line to its docstring). Drawn things that could pass for real ones say what
   they are and go in `photos.json` `recreations`. Photos: `Print(key, x, y, w, rot=±1.2, border=0.0, pin=False)`.

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`; a case-insensitive SUBSTRING of the spoken text: use `nth` or a longer piece) |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.plate(ch)` its hallmark plate, `ctx.medal(ch)` its medallion (ch ≥ 2), `ctx.along(ch, k)` the groove's unit direction there, `ctx.spiral` (`items.Spiral`: `xy(s)`, `slot(j)`, `tangent(s)`), `ctx.slot_of(ch, k)` |
| `ctx.frame(t, x, y, w=3600, h=1600, zoom=None, rot=0, strength=0.2, radius=None, light=None)` | camera + light key that frames a block in the safe box (6 %-72 % of the height); returns the zoom; `ctx.fit(w, h)` = 0.899 for a station |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down (half-field close-ups) |
| `ctx.head(text, x, y, t, size=110)`, `ctx.note(text, x, y, t, size=84)` | station header (grey, tracked; `y − 620`) and source line (84 is the floor; `y + 640 .. 760`) |
| `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.ACCENT`, `ctx.GHOST` | colours (`S.accent` = `S.good` = `S.bad` = verdigris) |
| `ctx.F` | `facts.py` |
| `ctx.board`, `ctx.band`, `ctx.hallmarks[n]`, `ctx.BOARD`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.Coin`; `Veil(ctx.board, ...)` sinks an old cluster back into its field), the caption mask, the struck payoffs (`items.Hallmark`), the end-screen composition, the finale's start (= `E(117) + 0.1`) |

### items.py (read the docstring)

Written for L024: `Spiral`, `Coin` (the board; `base()` redraws the plain board), `CoinBand` (caption mask), `Veil`,
`Strike_` (a die strike: flash + ring + stamp sound), `Hallmark` (a struck payoff), `draw_unit` + `Units` (the bill / cent
unit chart: counts fill / empty, `paint` ranges with fractional ends: 'ink', 'lost', 'accent', 'ghost', 'dim'), `BigBill`
(one generic bill; `cut=` turns its right part hollow), `Envelope` (`dashed=True`), `PriceTags` (tags on strings that lift
or sink, no prices), `draw_icon` / `Icon` (home, basket, pump, car, cross, phone, bank, chart). Copied from L023 (recoloured
through the constants): `Strike`, `Rule`, `Arrow`, `Block`, `Hatch`, `Shift`, `Bracket`, `Words`, `Grow`, `Excerpt`, `NameCard`,
`QuoteSlip`, `LoopArrow` (ch3 F's loop), `Sticker`, `Marker`, `CurveArrow`, `Zigzag`. Worth copying when needed: L023
`DateRail` (ch4 C's rate timeline), `Series` (a line through points), L022 `Columns`, `Curve`, `Ruler` (ch2 A's long line,
ch6 B's 20 years), L023 `ReTape` / L022 `ReSign` (a finale that re-sets the six hallmarks).

### Sizes that read in 16:9 (world px, station zoom 0.90)

Hook question 330; hero numbers 200-330; labels 100-150; headers 110; notes 84-104 (84 is the floor: ≈ 26 px caps at 1080p);
bills 140 wide (gap 16) for a 10 x 10 drawer; icons 220; pen width 12-16; arrows 14-22. Type on a paper slip: `Excerpt`
size 100 (its kicker is then ≈ 20 px caps).

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L024_inflation/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L024_inflation/probe_ch.py 2 --extra 101.5,104    # add in-between moments
python3 films/L024_inflation/probe_ch.py 0 --times 95.2,96.0 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L024_inflation/probe_ch.py 7                      # the finale (lines 118-119 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L024_inflation --t0 95 --t1 160 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a      # 720p draft (run it detached)
```
Scratch tools (may be gone): `/tmp/claude-0/-home-user/c283dfc0-975e-58fb-a197-58d88a110d6f/scratchpad/L024/tools/`
`sheet.py PROJECT OUT t,t,...` (stills with 5 % / 7 % / 74 % guides), `margin.py PROJECT T0 T1 [step] [maxspeed] [margin]`,
`textsize.py PROJECT T0 T1 [step] [min_px]`, `rule4.py PROJECT T0 T1 first last`, `strips.py PROJECT OUT t0:t1 ...`,
`frames.py MP4 OUT t,t,...`, `beam5.py ids [model]` (re-hear lines with Whisper medium.en, beam 5), `name_test.py`
(pronunciation tests). `scratchpad/L024/make_script.py` + `notes.py` wrote script.json (do NOT re-run: the voice is frozen).

## Known quirks and traps

- `cond` = Bebas Neue: CAPS ONLY; NO "→", "✓", "◀" (they print as boxes: `F.PERIOD` uses "–"); use `Arrow`.
  "÷ × ≈ − – · ¢ ¼ ½ ¾ ✦" are there.
- `Land` / `Num(spin_from=...)` shows verdigris "?" figures from `spin_from` until the word: a station can be laid out on
  arrival with skeletons (ch1 B, D, F) so it never arrives half-empty.
- `ctx.W` substring traps met in chapter 1: W(3, "ten"), W(4, "nine"), W(5, "three point"), W(13, "car") is the first "car";
  W(18, "three twenty") / W(18, "three thirty"), W(20, "no yearly"), W(22, "is it").
- The turn's sign holds put the sign about 42 % down (`lift = 0.08 * 2160 / 0.62`); a lean toward the next sign larger than
  ~10 % of the vector pushed the medallion under the caption line (fixed in stage 1).
- The spotlight dims toward near-black navy (`LOOK["dim"]`); keep `strength` 0.14-0.22 (the fields are already dark).
- Close-ups (zoom 1.2-1.6) show the field's copper lip at one side: that is the world. Keep a close-up's lowest type above
  74 % (`margin.py` flags LOW) and its top type ≥ 7 %.
- `Excerpt` sizes its rows from `size`; at size 100 in a 1420 x 720 slip the BLS sentence fits with 0 grey rows (more rows
  overflow the paper).
- Kit `Txt` takes no `sfx=`; `Tag` picks its text colour from the bar (pass `text_rgb` on a verdigris bar).
- The board is drawn live every frame (velvet, copper, rings, sheen, patina, groove, fields, rim): at zoom < 0.1 the rings
  and the reeding switch off by themselves (screen-spacing tests in `Coin`).

## Remaining checklist

- [x] Stage 2: chapters 2 and 3 (`chapters/ch02.py`, `ch03.py`), probed, stripped (incl. the turns in and out), 720p drafts;
      fixes to chapter 1 (the copper, E's empty bar, C's grey bill); STATE.md updated (21 Dec 2026).
- [x] Stage 3: chapters 4 and 5, probed, stripped (incl. the turns 3->4, 4->5, 5->6), 720p drafts; ch3 E centred;
      STATE.md updated (21 Dec 2026).
- [x] Stage 4: chapter 6, `chapters/finale.py`, continuity and sound passes (score: `make_score.py`, effects: `make_sfx.py`),
      full 1080p render and review, `credits.md`, `meta.json` `thumb_t` 0.25, `tools/film_spec.py` (21 Dec 2026).
- [ ] Commit `audio/takes/*.wav` with the film (Chatterbox is not deterministic). Upload is the owner's pipeline's job.
