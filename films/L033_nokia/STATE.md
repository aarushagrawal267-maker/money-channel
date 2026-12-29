# L033_nokia: build state (read this first, then LAYOUT.md)

STATE: FINISHED (stage 4, 29 Dec 2026)

**All six chapters and the finale are built; sound (effects and a score made in code), the full 1080p render with captions,
the review, the thumbnail and the upload files are done** (`out/final.mp4`, `out/final_captions.mp4`, `out/captions.srt`;
`pipeline/specs/L033_nokia.json`, `output/L033_nokia.mp4`, `_thumb.png`, `_chapters.txt`). Read "Done (stage 4)" first.
Still to do by the owner: listen once (the sound was judged by measurement only: "Unsure (stage 4)"); commit the voice
files and fonts with the stage 1-4 files (stage 4 changed no voice file); then upload / schedule for Wed 20 Jan 2027,
23:30 IST (= 2027-01-20T18:00:00Z). Nothing is uploaded, scheduled, committed or pushed.

Long cinematic film, 1920x1080, **8:07.0 (486.968 s)**, 100 lines, **1,418 spoken words**, 6 takes (= the 6 chapters; lines
99-100, the finale, are inside take 6). **"Why Nokia Lost: One Year of Phone Profit Beat the Sale Price"** (60 characters).
Airs **Wed 20 Jan 2027, 23:30 IST** (= 2027-01-20T18:00:00Z). A NEW topic (planned as L012_nokia, never made), pillar
`case_study`, currency EUR, India audience first. Facts ONLY from the verified research of 29 Dec 2026
(`pipeline/specs/L033_nokia_research.py`, `pipeline/specs/L033_nokia_sources.md`): no new research. Related films (their
looks are NOT reused; the long film goes deeper): Short 035 "The Rise and Fall of Nokia" (`pipeline/specs/035_nokia_fall.*`,
the channel's most-viewed video: this is its big brother), `films/147_nokia_still_19_billion/` (Nokia after phones; the cable
works floor at night: chapter VI covers the survival with its own pictures and the Apple-licensee payoff), `films/095_kodak/`
(do not reuse "invented it, then lost to it"), `films/L021_apple_1997/` (Apple's side). Built in 4 stages by separate
agents: stage 1 (this) facts, script, voice, metadata, photos, the look, layout, scaffolding and chapter 1; stage 2 chapters
II-III; stage 3 chapters IV-V; stage 4 chapter VI, the finale, continuity, sound, the full render, thumbnail and pipeline
files. Nothing is uploaded, scheduled, committed or pushed.

## CARE RULES (every stage, every frame; from the research file's CARE section and the brief)

- **The fall has EXPLANATIONS, each with its owner** (never one cause as fact): (a) **the CEO's memo to staff, Feb 2011**:
  exact words only, as published by Engadget (8 Feb 2011), shown as a labelled RECREATION page (`F.MEMO`; never trim inside
  a sentence without "..."); the voice reads two of its sentences (lines 52-53) and its own **hindsight sentence** (lines
  95-96); (b) **the 2016 study** (Vuori & Huy, Administrative Science Quarterly, 76 interviews): "a study of Nokia found",
  "the researchers wrote / argue", informants ANONYMOUS ("one manager"); the rejection of "complacent / didn't see it
  coming / technically inferior" is THEIR argument (line 58); (c) **the numbers** (20-F, Gartner) are facts.
- **Living people** (Ollila b. 1950, Kallasvuo b. 1953, Elop, Siilasmaa, Hotard, Nuovo): roles, dates and their own published
  words only. No blame on a named person, no "Trojan horse", no pay, no private life, no mockery. The study's anonymous
  characterisations of "the CEO" / "the chairman" are NOT used. **Photos of living people never carry a number or an
  accent mark over the face.** P03 (Elop) is from 2015, as a Microsoft executive: label it so.
- **India**: warm and factual, no nostalgia overclaims: Wharton (Aug 2007) "58%" with its date; the 1100 as Guinness puts
  it ("biggest-selling mobile phone", "more than 250 million units", developers' nickname "The Penny"); the Chennai
  (Sriperumbudur) plant's start (production 2 Jan 2006) and the suspension of phone production (1 Nov 2014) after Microsoft
  ended its orders, assets frozen in a tax dispute: plainly, no blame, no politics, no amounts. Today: 18,300 employees in
  India (2025 average) and Nokia's largest owned factory, in Chennai, making base stations (20-F 2025). **Never claim it is
  the same building as the phone plant.**
- **Microsoft / Apple**: Microsoft bought the PHONE BUSINESS (€3.79B) + a 10-year patent licence (€1.65B), NOT Nokia (line
  70 says so). Its $7.6B impairment (Jul 2015) and job cuts are **Microsoft's own figures**, attributed, no gloating. Apple:
  "among Nokia's patent licensees" (20-F 2025) and the 14 Jun 2011 settlement (one-time payment + ongoing royalties,
  **amounts not public**). Never "Apple pays Nokia billions".
- **Money**: no advice to buy, sell or hold Nokia, Microsoft, Apple or any security. Share-price falls are history, with
  dates. Line 98 says "Past results don't predict future returns, and nothing here is a recommendation."; the screen
  shows `F.DISCLAIMER` (FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT AFFILIATED WITH NOKIA, HMD, MICROSOFT OR APPLE) on
  the legend plate, in the lessons and in the finale.
- **Tone**: Nokia is not a joke: no "dinosaur", no laughing, no mockery of the fall. It built the GSM world and still runs
  much of it.

## Honesty rules (every chapter)

- **"Four in ten" / 40% = ALL phones in Q4 2007** (Nokia's estimate, 6-K of 24 Jan 2008); **"about half" = SMARTPHONES in
  2007** (Nokia's estimate). Never "one in two phones".
- **Market values are DERIVED** (shares x price from the 20-Fs): the voice says "about", the screen `F.CALC_MV`. The end-2007
  value is ≈ €102B (line 43 "about a hundred billion euros"). Today's market value (€43.76B, aggregator) is NOT used.
- **The 2007-vs-2013 comparison spans six years: both years always said / shown** (lines 1, 3, 4; line 99 has no year in
  its text because 2007 would step back in the lint: the screen shows the years on 1A's booms).
- **Myths** (research LEFT_OUT): Nokia had touch screens (the 7710, 2 Nov 2004) but its first mass touch phone came "one and
  a half years late" (INSEAD) (lines 47-49); the researchers argue Nokia DID see the iPhone coming (attributed: lines 6,
  58); Nokia began as a pulp mill (line 12); Snake is not mentioned; "We didn't do anything wrong, but somehow, we lost" is
  NEVER used (no primary source).
- **All € figures are nominal** (`F.NOMINAL` on screen wherever two years' euros are compared: 1A has it). US$ only for
  Microsoft's own figures; ₹ / $ conversions only at the ECB rate of 28 Dec 2026 and only for 2025-26 figures.
- **Quotes** only exactly as `F.MEMO` / `Q_` constants give them, on a printed RECREATION page, never ALSO typed as a
  caption (show a phrase one way). The study quotes are anonymous; "goddamn" is replaced by "..." if shown.
- **No drawn copies**: company names in plain type; no logo drawn as artwork; drawn phones are GENERIC candybar /
  touchscreen shapes (`items.draw_candybar`), never a real model's design or menu screens; real models only as credited
  photos. No Snake recreation. No politics.
- **The model name "1100" is never in a line's `text`** (make_beats' chronology lint reads any 4-digit 1xxx number as a
  year): the voice describes the phone (lines 32-35) and the screen names it (NOKIA 1100).

## The look (details in LAYOUT.md)

**THE RIVER: ONE RIVER, SIX REACHES.** One Finnish river seen from straight above in northern evening light, flowing in six
long reaches (one per chapter, rows go DOWN, downstream = forward in time: odd reaches flow right, even left) joined by
five wide bends; it rises in white-water rapids (row 1 round station 1D: the 1865 mill on the rapids) and leaves the world
at the bottom left. Organic granite banks with boulders and reeds, pine and birch forest, flowing streaks and drifting logs
(live). **The stations are pale planed-pine RAFTS** moored mid-river (3900 x 1800 decks, log floats at the ends, rope
lashings); the **J / U boards** are tar-edged rafts at the reach ends (J: numeral, title, sub stencilled; U: the payoff
stencil-sprayed). Bank buildings (decoration): the pulp mills by the rapids, the rubber and cable works with their two
tributaries (1E). ONE accent **TIMBER-MARKING VIOLET**; the unit **ONE LOG** (bundles of ten; 1A: ONE LOG = €100
MILLION); type Fira Sans Condensed + Fira Sans Extra Condensed + Big Shoulders Stencil + Source Serif 4. New for the
channel (no long film used a river, rafts or violet; nearest: Short 164's dawn riverbed sluice, L032's top-down counter).

## Done (stage 4, 29 Dec 2026): chapter 6, the finale, continuity, sound and score, the full render and review, thumbnail, upload files

Files stage 4 added or changed (git untouched; the owner commits): `chapters/ch06.py`, `chapters/finale.py` (new; the finale
holds `_sound`, the film's whole cue list), `make_sfx.py`, `make_score.py`, `mix_final.py`, `burn_captions_end.py`,
`render_final.py` (new), `sfx_cues.json` / `sfx_cues_final.json` (new), `audio/score.wav`, `audio/sfx.wav`,
`audio/mix_music.wav`, `audio/mix.m4a` (new; derived, rebuilt by the commands below; `audio/duck_key.wav`, the
steady sidechain key, is written by every `mix_final.py` run and was deleted afterwards to spare the disk), `facts.py` (a
**STAGE-4 BLOCK** above the "later stages" line: the first 1,463 lines are byte-identical to stage 3's), `items.py` (a
stage-4 section listed in its docstring: `Transistor`, `TagPhone`, `ShareCerts`, `MarkedLogs`, `TagField`, `LessonPlank`,
`RaftField`, `MastRow`, `Halo`, `river_path_pts`, `Glint`; nothing earlier touched), `script.json` (hero / typed of lines
77-100, and lines 59 and 62's typed for the 4F change, by `scratchpad/L033/tools/heroes_s4_33.py`, which asserts id / text
/ spoken / gap_after of every line unchanged against `scratchpad/L033/script_frozen.json`), `beats.md` (0 warnings),
`photos.json` (recreations R11-R14; the 4 photos all used, none removed), `credits.md` (rewritten from the film),
`meta.json` (the description's log-unit note: "Logs on screen are a unit stated on each picture (EUR 100 million or EUR 1
billion)", and the thumbnail note; thumb_t 22.75 kept), `LAYOUT.md` (VI and the finale as built), this file, and TWO
continuity fixes in earlier chapters: `chapters/ch01.py` (1A's price source: see below) and `chapters/ch04.py` (4F at 540 px:
see below). **The voice files are unchanged** (md5 of `audio/takes/*.wav`, `narration.m4a`, `timing.json`, `words.json` equal
to `scratchpad/L033/voice_hash.txt`). scene.py untouched. Chapter 6 and the finale were built in a scratch copy
(`scratchpad/L033/s4/dev/L033_nokia`, audio / assets / fonts symlinked) while chapters 1-5 rendered.

### What chapter 6 contains (VI · WHAT WAS LEFT, lines 77-98; reach 6, travelled LEFT)
The module's docstring has every detail. Station types new to the film: a transistor's circuit symbol, a phone with a paper
name tag, fanned share certificates, log ends hammered with violet timber marks (patents as owners' marks), a field of 250
licence tags, masts whose arcs light, lesson planks nailed down, a patch of water with sinking rafts.
- A (77) 1F's GENERIC network sketch returns, the same drawing at the same scale, links drawing on on "call"; 1 JUL 1991 (on
  "first") · FIRST CALL ON GSM · NOKIA PHONE · NOKIA-BUILT NETWORK · THE NETWORK OF CHAPTER I · 20-F 2014; right, 5F's three
  planks (LEFT AFTER THE SALE · 2014): NOKIA NETWORKS lit and **KEPT** sprayed on "kept" (5A's KEPT again). No plate: the
  word appears on its word.
- B (78-80) 15 APR 2015 (on "twenty fifteen") · ALCATEL-LUCENT · **€15.6 BILLION** (on "fifteen point six") · ALL-SHARE DEAL
  (lit on "shares", a violet seal pressed on three generic certificates: ILLUSTRATION) · COMPLETED JAN 2016 · 20-F 2015; BELL
  LABS · VIA ALCATEL-LUCENT, 2016 · a transistor's circuit symbol inked violet and **1947** on "transistor" (ITS SYMBOL) · 10
  NOBEL PRIZES / NOKIA SAYS · NOKIA.COM (appear after "invented", never laid out early); FROM 2016 (on "twenty sixteen") · a
  GENERIC phone lit on "phones" whose paper name tag NOKIA is printed on "Nokia name" (GENERIC DRAWING) · **HMD** (plain, on
  "HMD") · NOKIA-BRANDED PHONES · UNDER LICENCE (on "licence") · EXCLUSIVE TO MAR 2026 · NOKIA 20-F 2025. HERE's sale (Dec
  2015) is not shown (no word for it; 5F's HERE plank stays pale).
- C (81-83) NOKIA TECHNOLOGIES: **26,000+** (on "twenty-six") PATENT FAMILIES; 26 log ends hammered one by one from "more
  than" (ONE MARKED LOG = 1,000 FAMILIES · NOKIA 20-F 2025 · BOTH FIGURES); right, **250+** (on "two hundred") LICENSEES: 250
  tags inked from "two hundred" to "companies" (ONE TAG = ONE LICENSEE), one pulled out on a string: **APPLE** (plain type, lit
  on "Apple"); line 83: 1B's ring B returns and closes as 4E's ring A did: OPEN QUESTION B · ANSWERED · WHY DOES APPLE PAY
  NOKIA TODAY? · SETTLEMENT 14 JUN 2011 · ONE-TIME PAYMENT + ONGOING ROYALTIES · AMOUNTS NOT PUBLIC · NOKIA 20-F 2011 (none
  of them types line 83).
- D (84-86) NET SALES · ONE LOG = €1 BILLION (2D's unit): 2007 · THE PHONE UNIT ALONE 37.7 logs €37.7B (3E's figure) and
  ???? · ALL OF NOKIA landing on "twenty twenty-five", 19.9 logs filling on "nineteen point nine": **€19.9 BILLION**; EUROS OF
  EACH YEAR · NOT ADJUSTED FOR INFLATION; right, three generic masts lit on "support": **4.4 BILLION+** (on "four point four")
  MOBILE SUBSCRIPTIONS · ON NOKIA NETWORKS · NOKIA SAYS; bottom left, PEOPLE · 2025 AVERAGE: 78 figures in 13 x 6 lit on
  "seventy-eight" (**≈ 78,000**), 18.3 violet on "Eighteen" (**18,300** IN INDIA), **≈ 1 IN 4** · COMPUTED on "one in four",
  ONE FIGURE = 1,000 PEOPLE · 20-F 2025; bottom right, NOKIA FACTORY · 2025: **CHENNAI** (on "Chennai") · BASE STATIONS (on
  "base stations") · RADIO CONTROLLERS, TRANSMISSION · 15,500 m² · LARGEST SITE NOKIA OWNS · NOKIA 20-F 2025 · BY FLOOR AREA,
  a generic mast. Nothing says or shows which building it is.
- E (87-94) THE SELL-OFFS: 2F's tally stick (1ST · 1989-1996 · 9 BUSINESSES cut on arrival), its pencilled second notch cut
  violet on "Twice" (2ND · 2013-2014 landing · THE PHONES); WHAT TO TAKE FROM IT (on "take"): five lesson planks nailed down on
  "First" / "Second" / "Third" / "Fourth" / "investors" (`F.LESSONS6`: 1 STRONG NUMBERS CAN MASK CHANGE · CHAPTER III: €7.58B
  PROFIT IN 2007; 2 PLATFORMS OUTLAST DEVICES · CHAPTER IV: SYMBIAN 52% TO 38%; 3 FEAR KEEPS BAD NEWS DOWN · CHAPTER IV: THE
  STUDY'S FINDING; 4 A FIRM IS MORE THAN ITS HIT · CHAPTER VI: NETWORKS, PATENTS, BELL LABS; 5 A BIG SHARE IS NO SHIELD · FOR
  INVESTORS · SEE CHAPTERS III-IV: stage 1's LESSONS strings repeated 3+ spoken words, so stage 4 re-worded them); line 94,
  bottom left: SHARE PRICE · HELSINKI, 1A's ten phones with four lit on "four" (4 IN 10 · PHONES · Q4 2007), 4F's bars small
  (€28.60, €1.33 on "did not"), **−95%** on "protect", Q4 2007 HIGH → Q3 2012 LOW, PAST PRICES · NOT A FORECAST; FOR EDUCATION
  ONLY · NOT FINANCIAL ADVICE under the lessons.
- F (95-98) HINDSIGHT · MANY CHOICES LOOKED REASONABLE THEN; 4D's memo page again (NOKIA · CEO'S MEMO TO STAFF / RECREATION ·
  ONLY THE MEMO'S OWN WORDS / MEMO TEXT AS PUBLISHED BY ENGADGET · 8 FEB 2011) with `F.Q_HINDSIGHT` highlighted line by line
  as the voice reaches each line's first word (lines 95-96); SURVIVORSHIP BIAS (on "survivorship"): 24 small rafts on a patch
  of drawn water, all but one sinking dark on "famous story", the one left ringed violet: ONE STORY TOLD · MANY NEVER TOLD ·
  ILLUSTRATION; line 98: PAST RESULTS · NO PREDICTION (on "Past results") and NOT A RECOMMENDATION (on "recommendation"):
  `F.PAST_RESULTS` re-worded; `F.DISCLAIMER` on two rows from arrival; the violet arrow out LEFT at E(98) − 0.05; Veil; last
  key E(98) − 0.15.

### The finale (`chapters/finale.py`)
- The turn onto U6 at `ctx.t_final` = E(98) + 0.1 (stage 1's PAYOFF[6] kept: VI · WHAT WAS LEFT / NETWORKS · BELL LABS ·
  26,000+ PATENT FAMILIES / A COMPANY IS NOT ITS MOST FAMOUS PRODUCT), held E + 0.55 .. E + 1.10 (zoom 0.62-0.63).
- The lift-off 468.87 -> 470.92 (= L(99) − 0.45): ONE zoom about a fixed point (16 keys, smoothstep in log zoom) to the whole
  river at `ctx.Z_END`, centred at `ctx.END_AT`; every station's small type fades from t_go + 0.25 (Txt / Num / Tag / the U
  payoffs get a t_out; other items keep their drawing and lose their type through `items.type_out`; the J numerals stay).
- Line 99: 1A's two booms glow (`Halo`: the profit in violet on "phone profit", the price in cream on "whole price"); above the
  world two small rows name them with their years (the voice has none): **2007 PROFIT · €7.58B** (violet) and **2013 PRICE ·
  €5.44B**, 26 px caps, with a thin violet leader to 1A.
- Line 100: a violet **glint** (`Glint`) runs down the whole river from the rapids (x 13,400, the 1865 mill) through the five
  bends and out at the bottom left, from "But" (474.69) to "here" (477.84), leaving a faint sheen that fades; on "still" 3A's
  'THE PENNY' glows and is sprayed again, small (21.5 px caps), on the bank above station 3A, at the world's left column.
- From L(99) + 0.1 the closing rows `F.CLOSE_ROWS` (= F.DISCLAIMER on two rows: 28 px and 24 px caps, the second row being
  longer) at 6.2 % across, 65.5 % / 70 % down.

### Continuity pass (chapters 1-5, found in this stage)
- **1A's price source was wrong since stage 3**: stage 3's 4F block re-bound `F.PRICE_SRC` (stage 1: `SRC_MS13`,
  "MICROSOFT RELEASE · 3 SEP 2013") to "NOKIA 20-F 2008, 2012" (4F's share-price source), so frame 0-24 s showed the 20-F
  under €5.44 BILLION. `chapters/ch01.py` now uses `F.SRC_MS13` directly (the earlier blocks stay untouched); chunks c000-c001
  re-rendered. A scan of facts.py finds no other name bound twice.
- **4F at 540 px** (stage 3's densest raft), looked at in a 1080p still scaled to 540 px wide before the render: every figure
  and head read; the 2012 smartphone label ran through its dashed loop at 1080p. Now (stage-4 facts `SMART_2010_SH` /
  `SMART_2012_SH`): "2010 · 103.6M" (96) and "2012 · 35.1M" (92, inside its loop), the price labels €28.60 / €1.33 at 88
  (were 80), and the footer's duplicate source dropped ("NOKIA 20-F 2008, 2011, 2012"; the 2012 share's source is in its own
  panel). Lines 59 / 62's typed follow. `checks33.py ... 295 310 0.1`: 0 findings.
- `checks33.py films/L033_nokia 0 370 0.25`: 0 findings; `366 487 0.2`: **0 findings** (542 hold times: the 5->6 turn,
  chapter 6, the turn onto U6, the lift-off, the end screen). `rule433.py films/L033_nokia 1 100`: only the quotes read off
  their pages (lines 6, 33, 52-53, 57 as before; 95-96 the memo's hindsight sentence). `make_beats.py`: **0 warnings**
  (it caught "ONE MARKED LOG = 1,000 PATENT FAMILIES": now "... = 1,000 FAMILIES"). `python3 facts.py`: every assert passes.
- Fixed on the way (dev probes): 6A's KEPT plate showed the word 3 s early (no plate now) and overlapped the sketch's phone;
  6B's notes ran into the next column ("ITS SYMBOL", "ILLUSTRATION", two rows for HMD's terms); 6C's APPLE tag sat on the
  unit note, its lower left was empty (bigger marked logs); 6D's row labels touched the logs, the people note touched the
  grid, the Chennai mast touched its text, two notes ran off the right edge; 6E's two notch labels ran together (a longer
  stick); 6F's limit line ran into SURVIVORSHIP BIAS, the memo header / footer were 19.7 px caps (now 66), the sunk rafts
  vanished on the water (now dark wet shapes); the end view's closing rows were too long at 28 px (row 2 at 24 px); the glint
  was too faint (8 px wide now); 'THE PENNY' 18.8 px caps (now 21.5).

### Sound
- Effects (`finale._sound` builds the cue list from the items' own cues re-voiced by item, plus placed cues; `render.py
  --cues` writes `sfx_cues.json`; `make_sfx.py` synthesises the river's sounds and writes `audio/sfx.wav` and
  `sfx_cues_final.json`): **219 cues**: water 49 (the running-water bed, 12 s segments every 10 s with equal-power fades,
  80-750 Hz, very low: the effects track measures -26.7 LUFS before the -8 dB bus), glide 46 (a soft water swish under the
  camera glides, no whoosh), knock 28 (planks, 2F's tally, tags), tap 20 (figures, phones, bars, quiet), spray 20 (stencils,
  SOLD / KEPT, the U payoffs), splash 8 (planks into the river, the sinking rafts), blip 7 (network sketches: first and last
  link; masts), dab 6 (J numerals), pencil 5 (a page's first highlight only), logs 5, nail 5 (6E's lessons), paper 4, tick 4,
  wind 3 (far, at the I->II, II->III and V->VI turns), gauge 2 (4C), rapids 1 (white water round 1D: the bed there about 5 dB
  louder, kept under 700 Hz), belt 1 (a soft conveyor rattle under 4A only), hammer 1 (6C's 26 timber marks), patter 1 (6C's
  tags), stamp 1 (6B's seal), click 1 (3A's torch), air 1 (the lift-off). **Chapter IV is thinned** (gains x 0.6, at most
  one hit every 1.5 s: 25 cues in 98 s, no swell, no crash); **5D (Chennai) and 5E (Microsoft's cuts)**: x 0.5 and one hit
  every 3 s: only a glide and one quiet tap there. The word guard (L025-L032's) with one change: the guard and the final
  render share ONE fixed scale (Bed.render's peak normalisation would undo every turn-down once a bed lies under every word);
  34 cues turned down, 2 left out.
- Score (`make_score.py`, made in code): a Nordic river: a KANTELE-like plucked zither (Karplus-Strong, bright but short,
  low-passed), a REED-ORGAN pad (additive reeds, odd partials stronger, a slow bellows swell each chord) on Dm - C - G - Dm,
  and a low BOWED drone on D, in **D Dorian at 66 bpm**; light and hopeful in I, fuller in II-III (an answer voice, a soft
  low-string pulse on beats 1 and 3), thinning in IV, **level under lines 51-58 and 71-75** (pad, drone and one pluck every two
  bars; the pre-duck held steady and `mix_final.py`'s steady sidechain key: the ducked score measures -43.5 to -39.5 dB rms
  per second over 51-58 (std 1.0 dB) and -45.3 to -39.5 over 71-75 (std 1.5 dB), no trend), level and quiet in V, the pulse
  again in VI (lighter under the lessons), stopping at the lift-off; a slow rising phrase, then **an open D chord (D A D E A,
  no third) on "here" (477.84 s)**, held by the pad, 5 dB lower after the voice, faded with the picture. Low-passed at 3 kHz
  (energy above 4 kHz: 2.1e-7 of the total); 8 dB pre-duck from 0.35 s before each line; above 650 Hz a further 20 dB under
  every word; soft words 12 dB lower; no pluck in the 0.45 s before a line or near a soft word. The ducked score stem
  measures **-34.5 LUFS** under the -15 LUFS mix (felt, not followed).
- Mix (`mix_final.py`: the skill's mix_soundtrack.py imported unedited, limiter at 0.76 and the steady duck key over lines
  51-58 and 71-75): `--music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07
  --music-eq-dip 4` -> **-15.0 LUFS integrated, true peak -1.5 dBTP, LRA 2.5**. Per word (`scratchpad/L033/tools/
  word_mask33.py`, voice vs score + effects at the bus gain, 1-4 kHz): **0 of 1,418 words under 8 dB**, 13 under 10 dB.
- Whisper medium.en (beam 5) on the final mix, line by line (`scratchpad/L033/tools/mix_check33.py`: mix.m4a decoded to a
  16 kHz wav, read with soundfile, the numpy array passed to faster_whisper; lines under 0.97 also on the bare voice):
  **mean 0.976; every line under 0.97 hears the same in the bare voice** (stage 1's phonetic list: Tamarkovsky, Nokian-Virta,
  Finish, Cableworks, NMT / GSM letters, Alila, Sri Purumbudur, touchscreen / touchphone, Ellup, US "license", "a question
  was"), except line 72's "1st" (mix) vs "first" (voice): a numeral spelling, not masking. **No word masked.** Line 99 (the
  spliced line) is heard exactly in the mix ("... worth more than the whole price.").

### Render and review
- `render_final.py` (film folder, started detached with `nohup setsid`): 33 chunks of 442-450 frames, a fixed cut at frame
  11,053 (368.43 s), 1920x1080, crf 16. **Chapters 1-5 (25 chunks, 0-368.43 s) were rendered first, while chapter 6 was being
  built** (`render_final.py 3 368.43`, 3,662 s): nothing of chapter 6 or the finale can change a frame before L(77) − 0.45 =
  368.73 s (the J6 hold keys hold x / y / roll / focus still and the log zoom's tangent there is 0; the engine's Spline is
  Fritsch-Carlson, so the segments before the J6 hold do not see later keys; chapter 6's items start at L(77) − 0.6 at 6A,
  outside the J6 view; the finale's fades start after E(98)). Then chapter 6 and the finale were copied in, c000-c001
  deleted (1A's source fix) and the last 8 chunks + those two rendered (`render_final.py 3`, 1,259 s), joined losslessly and
  muxed with `audio/mix.m4a` in one step -> **`out/final.mp4`: 14,609 frames, 486.97 s (8:07.0), 1920x1080, 30 fps, 1.96
  GB**. **4,921 s (82 min) of rendering.** The chunks were deleted (`out/final_chunks.json` keeps the plan;
  `render_final.py` re-renders a missing chunk).
- Reviewed on the render (sheets in `out/`): `review_sheet24.jpg` (24 frames 10.0 ... 479.2 s), `review_turns.jpg` (every
  U payoff and J numeral, U6, the lift-off), `review_doubts.jpg` (frame 0; 22.75 s the thumbnail frame; 2B's sell-off; 3E;
  4D: P03 with nothing near the face; 4E; 4F; 5B; 5D; 6A; 6C; 6E; 6F; the end screen at 472.5 / 477.3 / 486.5),
  `review_4f_540.png` (4F at 540 px wide: every panel's heads, figures and labels read). Found: nothing to re-render (the
  1A source and 4F's labels were fixed before their chunks rendered or re-rendered).
- End screen, measured (`scratchpad/L033/tools/endcheck33.py`, the right 40 %, full height, every 0.5 s from 470.968 s):
  only the dark forest edge: the largest local edge 7.4 luminance levels (film grain; a content frame measures 61.6), mean
  luminance 8.9.
- Audio on `out/final.mp4`: -15.0 LUFS, -1.5 dBTP, no clipping; the voice ends at 478.25 s, the D chord rings to the end,
  the score's last 0.3 s at -75 dB: a clean ending.
- Captions: `burn_captions_end.py` (the skill's highlighter style, imported unedited; chunks that start in the end screen
  are centred under the river at 30 % and kept left of 58 %; and a figure is never split from its unit: the stock chunker
  left "€19.9" / "billion, and ..." and "$7.6" / "billion write-down" in two highlighter chunks and "€100" / "billion." in the
  SRT) -> **`out/final_captions.mp4`** (14,609 frames, 486.97 s, 1.49 GB; 1,474 s with 3 workers: a first burn was
  stopped for the figure / unit fix and its orphaned workers ran on beside the second); `out/captions.srt` (219 cues; the names and € figures as script.json's text: Nokia,
  Idestam, Tammerkoski, Ollila, Elop, Symbian, Sriperumbudur, Chennai, Alcatel-Lucent, Bell Labs, HMD, Knowledge@Wharton,
  Guinness, €7.58 billion ... €19.9 billion). Checked on `out/review_captions.jpg` (12 frames incl. 472.6 / 476.4 / 477.9 s:
  the end captions centred under the river; measured: the right 40 % of `final_captions.mp4` from 470.968 s holds no edge
  above 7.0 luminance levels, film grain). `python3 tools/noise_scan.py films/L033_nokia/out/final_captions.mp4`: **0 /
  1947** windows flagged.

### Thumbnail and pipeline
- Long films use no `thumb_cut`. Compared at 540 px wide (`out/thumb_cmp540.png`): (a) the hook frame on 1A
  at `thumb_t` 22.75 s (E(4) − 0.2, inside 1A's last hold: sharp, every figure landed, no "?", the ≈ 1.4× bracket drawn, the
  four phones lit) and (b) the tightest 16:9 crop of the same frame that keeps both booms (about 1.35x): it cuts €7.58 and
  €5.44 at the frame's edge, because the figures sit at the raft's right end and the booms at its left; `tools/film_thumb.py`
  takes a long film's frame as is. **Chosen: (a)**: €7.58 BILLION (violet) over €5.44 BILLION, both years in big type (2007 ·
  ONE YEAR / 2013 · THE SALE PRICE), the two log booms on one scale and 4 IN 10 PHONES SOLD read at phone size; the
  comparison is honest (both years, the unit and NOT ADJUSTED FOR INFLATION on screen); no photo of a person, no "crash"
  imagery. (Found on the way: stage 3's re-binding of `F.PRICE_SRC` had put the wrong source under €5.44 in this very
  frame; fixed and re-rendered before the thumbnail was taken.)
- `python3 tools/film_spec.py films/L033_nokia` -> `pipeline/specs/L033_nokia.json`, `output/L033_nokia.mp4` (re-encoded crf 21
  from the captioned master: 963 MB, 486.97 s, 1920x1080), `output/L033_nokia_thumb.png` (1324 x 745, 1.79 MB < 2 MB: film_thumb.py shrank it; looked at full size and at 540 px), `output/L033_nokia_chapters.txt`:
  **14 chapters, the first at 0:00, the shortest 19 s** (stage 1's titles, kept: plain and neutral): 0:00 EUR 7.58B profit in 2007, sold for EUR 5.44B · 0:23 Two open questions · 0:46 1865: a pulp mill on the rapids · 1:19 1991: the first GSM call · 1:38 Selling the past: telecoms only · 2:29 The Nokia 1100, Chennai and India · 3:01 2007: four in ten phones · 3:29 2008: the peak, and the touch screen myth · 4:00 The memo and the study: why Nokia fell · 4:38 2011-2012: Windows Phone, cuts, losses · 5:09 2013: the sale to Microsoft · 6:09 What was left: networks, Bell Labs, patents · 6:39 Nokia today: India, Chennai, EUR 19.9B · 7:02 Lessons, and their limits.
- The description as `pipeline/upload.py` `build_body(spec, chapters=<chapters.txt>, privacy="private",
  publish_at="2027-01-20T18:00:00Z")` builds it (the 14 chapters, the 4 photo credits with their licence links, the AI line,
  the subscribe line, 4 hashtags; `scratchpad/L033/tools/measure_desc33.py`): **3,526 bytes** (under the 4,700 asked); the
  localized descriptions 3,883-4,433 bytes (hi the longest). It keeps the sources with their dates, the computed-figures note, "All euro figures are
  nominal", the past-results line and "For education only. Not financial advice. Not affiliated with Nokia, HMD, Microsoft
  or Apple." The research files are untouched.

### Unsure (stage 4)
- Judged without playback: the effects and the score by measurement only (levels per section, the voice band per word,
  Whisper on the mix). The kantele (Karplus-Strong), the reed organ (additive) and the bowed drone are new syntheses kept
  soft; whether they sound like a kantele and a harmonium is the owner's ear. The water bed is noise shaped under 750 Hz:
  it should read as a distant river, not hiss; the owner may want it lower still (`finale._sound`: water gain 0.025).
- 6B shows three facts at once (Alcatel-Lucent, Bell Labs, HMD) in three columns for three lines; HERE's sale (Dec 2015) is
  not shown (no word for it), so 5F's HERE plank stays pale in 6A.
- 6D compares 2025 group sales (€19.9B) with the 2007 PHONE UNIT's sales (€37.7B, chapter III) on one scale, as the brief
  suggested; labelled THE PHONE UNIT ALONE / ALL OF NOKIA and NOT ADJUSTED FOR INFLATION; no ratio is typed.
- The lessons are stage 4's wordings (`F.LESSONS6`): stage 1's `F.LESSONS` repeated 3+ spoken words; each plank points to
  the chapter that showed it. "A FIRM IS MORE THAN ITS HIT" and "A BIG SHARE IS NO SHIELD" are re-wordings of lines 92-93.
- The U6 payoff (stage 1's) repeats line 92's words ("A COMPANY IS NOT ITS MOST FAMOUS PRODUCT"); it is stencilled 25 s after
  line 92, while no line plays, and fades in the lift-off (readable for about 1 s complete, as every U payoff).
- 'THE PENNY' in the end view is 21.5 px caps on the bank above station 3A (LAYOUT's "at the edge" read as the world's left
  column, where 3A sits); the glint is a soft light, not a hard line.
- True peak -1.5 dBTP (the brief: about -1.5 to -2).
- The 10 NOBEL PRIZES figure is Nokia's own claim, shown as NOKIA SAYS · NOKIA.COM and only after "invented".

### Added in stage 4
- `chapters/ch06.py`, `chapters/finale.py` (with `_sound`), `make_sfx.py`, `make_score.py`, `mix_final.py`,
  `burn_captions_end.py`, `render_final.py` (`[workers] [upto_s|-] [from_s]`), `sfx_cues.json`, `sfx_cues_final.json`,
  `out/final_chunks.json`, `out/review_*.jpg`, `out/review_4f_540.png`, `out/contact_ch06.jpg`, `out/contact_ch07.jpg`,
  `out/strips_ch06.jpg` (the 5->6 turn, two glides, the turn onto U6 and the lift-off), `out/thumb_cmp540.png`.
- `items.py`: `Transistor`, `TagPhone`, `ShareCerts`, `MarkedLogs`, `TagField`, `LessonPlank`, `RaftField`, `MastRow`, `Halo`,
  `river_path_pts`, `Glint`.
- `facts.py` STAGE-4 BLOCK (all asserted; its source also `scratchpad/L033/tools/facts/stage4_block_s4.py`): 4F `SMART_2010_SH`,
  `SMART_2012_SH`, `FOOT4F_S`; 6A `NET6_*`, `KEPT6_S`, `LEFT6_HEAD_S`, `HERE6_*` (unused: HERE not shown); 6B `ALU_*`, `BELL_*`,
  `HMD_*`; 6C `PAT_*`, `LIC_*`, `LOOP_B_ANS_S`, `APPLE_ANS_S` (unused), `SETTLE_S`; 6D `FY_*`, `LOGS_DS07_SALES`, `LOGS_FY25`,
  `FY07_*`, `FY25_*`, `SUBS_*`, `STAFF6_*`, `INDIA6_*`, `ONE_IN_4_S`, `CHN6_*`; 6E `TWICE_*`, `LESSON_HEAD_S`, `LESSONS6`,
  `INVEST_S`, `LESSON_NOTE_S`, `PRICE6_HEAD_S`, `FOUR6_S`, `PRICE6_SPAN_S`; 6F `HIND_*`, `SURV_*`, `PAST6_S`; the finale
  `END_PROFIT_S`, `END_PRICE_S`, `CLOSE_ROWS`. Quotes and claims checked against the research docstring with `_in_doc()`.
- Scratch helpers (copied to `tools/long_film/L033/`): `heroes_s4_33.py` (hero / typed of lines 77-100 and 59 / 62; asserts
  id / text / spoken / gap unchanged), `word_mask33.py` (per-word masking: voice vs score / effects in 1-4 kHz),
  `mix_check33.py` (Whisper medium.en on the mix, line by line, the bare voice for lines under 0.97), `endcheck33.py` (the
  end screen's right 40 %), `measure_desc33.py` (the description as upload.py builds it), `facts/stage4_block_s4.py`; also
  `script_frozen.json` (the frozen script, for the heroes scripts if the scratchpad is gone).

### Rebuild (stage 4's commands)
```bash
cd /home/user/money-channel
P=films/L033_nokia; S=.claude/skills/cinematic-film/scripts
MIX="--music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4"
python3 $S/render.py --project $P --cues                       # sfx_cues.json (finale._sound builds the list)
python3 $P/make_score.py                                       # audio/score.wav
rm -f $P/audio/sfx.wav                                         # the first mix: voice + score only, for the guard's stem
python3 $P/mix_final.py --project $P $MIX --stems              # audio/mix_music.wav (the ducked score)
python3 $P/make_sfx.py                                         # audio/sfx.wav (+ the word guard -> sfx_cues_final.json)
python3 $P/mix_final.py --project $P $MIX                      # audio/mix.m4a
nohup setsid python3 $P/render_final.py 3 > render.log 2>&1 &   # the 33 chunks, resumable; joins + muxes -> out/final.mp4
python3 $P/burn_captions_end.py --project $P --video out/final.mp4 --audio audio/mix.m4a --style highlighter \
    --out out/final_captions.mp4 --workers 3
python3 $P/burn_captions_end.py --project $P --srt-only --out out/captions.srt     # (a path relative to the project)
python3 tools/film_spec.py $P
```
(`tools/film_build.sh ... final` would drop this film's sounds, the score, the mix's steady duck key, the end-screen caption
placement and the figure / unit caption fix, and its `fetch_commons.py credits` would overwrite credits.md.)


## Done (stage 1, 29 Dec 2026)

- `facts.py`: a header (the care rules, the honesty notes), the research file's docstring VERBATIM (every source tag
  [NOK-20F14] [NOK-20F01] [NOK-20F03] ... [NOK-20F25] [NOK-Q4-2025] [NOK-Q3-2026] [NOK-WEB] [NOK-SALE14] [NOK-6K-2011]
  [NOK-SNAKE] [MS-2013] [MS-10K14] [MS-2014] [MS-2015] [APPLE-07] [TMO-08] [ENG-MEMO] [VH-ASQ16] [INSEAD-15] [GWR] [KW-07]
  [PTI-06] [CD-06] [AFP-14] [REG-14] [PCW-14] [RCR-04] [CJR-12] [CW-11] [ENG-11] [TC-10] [CW-09] [GART-SECOND] [ETLA-02]
  [ETLA-10] [ECB] [SA-MCAP] [BT-12] [AA-23] [HEISE-25] [WIKI] [COMMONS]), then **lines 205-733 of
  `pipeline/specs/L033_nokia_research.py` copied VERBATIM between the ==== markers: THE MODEL BLOCK** (constants with their
  source comments, NET_SALES, OP_PROFIT, DS, FINLAND, SHARE_NOKIA_EST, UNITS_M, N1100, INDIA_2007, CHENNAI, PRICE, MEMO, the
  Q_ quotes, DEAL, MS, ALU, FY25, Q3_26, HMD, ECB, the derived values, TRUE_SCALE, every assert, TITLE_IDEA / TITLE_60 /
  TITLE_ALTERNATES, LATEST, TIME_SENSITIVE, LEFT_OUT, CARE, STORY, PHOTOS; checked equal line by line by
  `scratchpad/L033/tools/assemble_facts33.py`). Below it the stage-1 FILM BLOCK (all asserted): formatters (`eur_b`,
  `eur_bs`, `eur_m`, `usd_b`, `num`); dated source labels (`SRC_*`, `RECREATION`, `CALC_MV`, `COMPUTED`, `NOMINAL`,
  `NOKIA_EST`, `NOT_ADVICE`, `NOT_AFFILIATED`, `DISCLAIMER`, `PAST_RESULTS`); the unit (`LOG_EUR_M`, `UNIT_LOG`,
  `LOGS_PROFIT` 75.84, `LOGS_PRICE` 54.4 = 37.9 + 16.5); every on-screen string of chapter 1; the voice's figures for
  chapters 2-6, asserted now so later stages only lay them out (II `OLLILA_S`, `SOLD_S` (the 20-F's nine), `SHARE_1997_S`
  19%, `SHARE_2000_S` ≈ 32%, `SALES_1997_S` / `_2000_S` ("more than tripled"), `FIN_GDP_S`; III `N1100_S`, `Q_KW_1100`,
  `GWR_S`, `PENNY_S`, `CHENNAI_S`, `INDIA_SHARE_S` 58%, `CHENNAI_UNITS_S`, `UNITS_2007_S`, `PER_DAY_2007_S` ≈ 1.2 MILLION,
  `SMART_2007_S`, `DS_SALES_2007_S` €37.7B, `MV_2007_S` ≈ €102 BILLION, `IPHONE_S`; IV `UNITS_2008_S`, `PER_SEC_2008_S` ≈ 15,
  `G1_S`, `TOUCH_7710_S` (more than two years before the iPhone: asserted with dates), `TOUCH_5800_S`, `SYMBIAN_S` 52% / 38%,
  `JOBS_S`, `SHARE_2012_S` 21%, `SMART_FALL_S`, `DS_LOSS_2012_S` −€1.1B, `PRICE_FALL_S` −95% ("under five years": asserted),
  `PRICE_PTS_S`, `MV_2012_S` ≈ €10.9B, `UNITS_SERIES`; V `NSN_S`, `STAFF_TO_MS_S`, `CLOSED_S`, `CHENNAI_STOP_S`, `MS_CUTS_S`,
  `MS_IMPAIR_S` $7.6B; VI `ALU_S`, `BELL_S`, `HMD_S`, `PATENTS_S`, `LICENSEES_S`, `APPLE_SETTLE_S`, `FY25_S` €19.9B, `SUBS_S`,
  `STAFF_S`, `CHENNAI_NOW_S`, `LESSONS`, `LIMITS`, `Q_HINDSIGHT`); `CHAPTERS` (the J boards and 1C's tags), `PAYOFF` (the U
  boards), `LEGEND`. `python3 films/L033_nokia/facts.py` re-runs every assert. (The FILM BLOCK's source is
  `scratchpad/L033/facts/film_block.py`; later stages add their blocks directly at the end of facts.py, above the
  "later stages" line, and never re-run the assembler.)
- `script.json`: 100 lines in 6 takes (= the 6 chapters; lines 99-100 are the finale, inside take 6), `text` / `spoken` /
  `hero` / `typed` / `gap_after`, and 26 `fact_notes` (no new research, care, a source note per line group with tag, date
  and URL, the arithmetic, the chronology, left out, the pronunciation test). Lint: **0 warnings**; `beats.md` timed
  (8:07.0). Written by `scratchpad/L033/tools/make_script33.py` (text / spoken / gap; do NOT re-run), hero / typed by
  `tools/heroes33.py` (lines 1-21 = what chapter 1 builds, 22-100 = stage 1's PLAN marked "PLAN", refine them), fact_notes
  by `tools/notes33.py`.
  **Story** (forward only after the hook's bridge; years that would step back are on screen only): THE HOOK (1-10: 2007 phone
  profit €7.58B in one year; four in every ten phones at the end of 2007; 2013 Microsoft's €5.44B for the phone business
  with a patent licence; one year of profit was more than the whole price, six years later; how did the world's biggest
  phone maker lose the smartphone era that fast?; **OPEN LOOP A**: one manager told researchers they knew the iPhone was
  coming about a year in advance: so why couldn't Nokia stop it? -> paid in IV (54-58); **OPEN LOOP B**: why does the
  company behind the iPhone pay Nokia today? -> paid in VI (82-83); the promise) · I THE MILL ON THE RAPIDS (11-21: 1865,
  the Tammerkoski rapids, Idestam's wood pulp mill; the second mill on the Nokianvirta; 1871 the name; 1967 the merger with
  Finnish Rubber Works and Finnish Cable Works; five businesses; 1982 the NMT car phone; 1 Jul 1991 the first GSM call on a
  Nokia phone over a Nokia-built network: **"Remember that network."** -> VI (77); "Then it made its boldest choice: to sell
  almost everything else.") · II SELL THE PAST (22-31: telecoms as the core; Ollila CEO 1992; the nine businesses sold by
  1996, even the rubber boots; 19% (1997), world leader (1998), ≈ 32% and sales more than tripled to €30.4B (2000);
  Finland's GDP share quadrupled to about 4%; "Nokia had sold its past to pay for its future. One day, it would have to do
  that again." -> 87) · III FOUR IN TEN (32-44: 2003 a simple phone with a torch (the 1100, named on screen only);
  Knowledge@Wharton's "first made-for-India phone"; Guinness: biggest-selling, more than 250 million; "The Penny"; Chennai
  (Sriperumbudur) from Jan 2006, built in 23 weeks; 58% of India's market (Wharton, 2007); 25 million handsets from Chennai;
  437 million phones in 2007, about 1.2 million a day; about half of all smartphones; the €7.58B profit from €37.7B of
  sales, one euro in five; ≈ €100B market value (calculated); "But that January, in San Francisco, Apple had announced a
  phone with no keyboard.") · IV THE FALL (45-65: 468 million in 2008, about 15 a second; the first Android phone (Oct
  2008); the touch-screen myth: too simple (a touch phone with a pen two years before the iPhone; the first mass-market
  touch phone a year and a half late, researchers say); Symbian 52% -> 38%; the memo (Feb 2011, Stephen Elop): "a war of
  ecosystems", "We fell behind ..."; the study: fear, quarterly targets, short-term products, bad news not travelling up,
  the keyboard-phones quote, "not blindness, not complacency, not weaker technology"; Windows Phone (Feb 2011); job cuts;
  21% of phones in 2012; smartphones down two-thirds; the phone business lost €1.1B; the share price down 95% in under five
  years; "By 2013, the question was who would buy the phones.") · V THE SALE (66-76: Siemens' half bought (Aug 2013,
  €1.7B); Microsoft: €3.79B + €1.65B; ≈ 32,000 people; "Microsoft bought the phones, not Nokia"; Chennai not in the deal,
  phone production suspended from 1 Nov 2014, assets frozen in a tax dispute, thousands of people; Microsoft's own figures:
  ≈ 12,500 jobs (2014), $7.6B write-down and up to 7,800 jobs (2015); "So what was left?") · VI WHAT WAS LEFT (77-98: the
  network kept; Alcatel-Lucent €15.6B in shares, Bell Labs; HMD's licence from 2016; 26,000+ patent families; 250+
  licensees including Apple: the company behind the iPhone pays Nokia; FY2025 €19.9B, 4.4 billion+ subscriptions; ≈ 78,000
  people, 18,300 in India; the largest factory in Chennai makes base stations; "Twice."; five lessons; hindsight (the memo's
  own sentence), survivorship bias; past results / no recommendation) · FINALE (99-100: "One year of phone profit had been
  worth more than the whole price. But Nokia was never just its phones. That is why it is still here.").
  Cut from the researcher's STORY: Snake (not needed; myth-prone), the 2000 market value (derived, 56x: not linear), HERE's
  €2.8B sale in the voice, Finland's "third of growth" in the voice, the Gartner 2013 figure, Kallasvuo and Siilasmaa by name.
- **Voice: Chatterbox** (`films/_kit/voice.json`: exaggeration 0.5, cfg 0.5, temperature 0.7), lead 0.4 s, tail **8.715 s**
  (`meta.json`; set by `tools/set_tail33.py` so the end screen is exactly the last 16.0 s from `L(99) − 0.4` = 470.968 s),
  one take per chapter (each line voiced on its own, seed 1000 x id + attempt, joined with 0.65 s pauses), chapter pauses
  **2.8 s** (`gap_after` of lines 21, 31, 44, 65, 76), line 98's `gap_after` **3.6 s** (the finale's lift-off), breathing
  gaps 0.2-1.2 s. Total **486.968 s (8:07.0)**, 1,418 spoken words.
  How it was built (all logged): pronunciation test first (`scratchpad/L033/tools/name_test33.py`, `scratchpad/L033/names.txt`,
  `scratchpad/L033/names/name_test.log`, small.en + medium.en beam 5; see fact_notes "VOICE"): Sriperumbudur respelled
  "Shree-perum-budur" in `spoken`; "G S M" / "N M T" spelled out; everything else plain. Then `tools/film_build.sh
  films/L033_nokia voice` voiced all 100 lines in one run (02:05-02:50 UTC, `audio/chatterbox.log`, build log
  `scratchpad/L033/voice_build.log`): small.en, 3 lines below 0.85 (12 "Frederick Edestam" = Idestam; 16 "Cableworks"; 19
  "GSM" for "G S M"), all accepted. **medium.en, beam 5, on ALL 100 lines** (`audio/voice_check_medium.json`,
  `scratchpad/L033/medium.log`): every number heard exactly; remaining differences are spellings or Finnish / Indian names
  heard by an English model, judged by sound and accepted: 11 "Tamarkovsky" (Tammerkoski), 13 "Nokian-Virta", 15 / 16
  "Finish" (Finnish), 18 / 19 / 77 "NMT" / "GSM" (spelled-out letters), 23 "Alila" (Ollila), 36 "Sri Perum Budur", 47 / 48 /
  49 "touchscreen" / "touchphone", 51 "Ellup" (Elop), 68 / 80 "license" (US spelling), 89 "customer's value" (homophone).
  **One line re-voiced**: line 99 was "... worth more than the whole sale." (both models heard "the wholesale"): re-worded
  to "... worth more than the whole price." (it now echoes line 4) and re-voiced ALONE with the same settings (seed 1000 x
  99 + 10, attempt 0: small.en and medium.en both exact) and spliced into T06 between its pauses
  (`scratchpad/L033/tools/splice33.py 99`, L032's splice32 method; the first T06 is in `scratchpad/L033/takes_v1/`), then
  `KEEP_TAKES=1 tools/film_build.sh ... voice` re-split it (`split_takes` flags NO line), `set_tail33.py` set the tail,
  the voice step again, `word_times.py` wrote `audio/words.json`.
  **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice`
  (except with `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move.
  (`hero` / `typed` may be edited; then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project
  films/L033_nokia`.) md5 of the frozen files: `scratchpad/L033/voice_hash.txt`; a copy of the frozen script.json:
  `scratchpad/L033/script_frozen.json`.
- `meta.json`: title **Why Nokia Lost: One Year of Phone Profit Beat the Sale Price** (60 characters: the researcher's
  TITLE_60, kept: "Why Nokia Lost" is the searchable phrase, true (2007 Devices & Services operating profit €7.58B > the €5.44B
  Microsoft paid in 2013), a curiosity gap the film pays in its first 23 s and again in the finale, no clickbait; clearly
  different from Short 035 and Short 147; the alternates were weaker: "Why Nokia Lost the Smartphone War, and Why It Never
  Died" overlaps 147's angle, "... That Saw the iPhone Coming" states the researchers' argument as fact), description
  **1,957 bytes before photo credits and chapters** (summary with search phrases; notes on the figures: nominal, four in
  ten vs half of smartphones, market values calculated, ONE LOG = €100M computed, recreations, Microsoft bought the phone
  business, Apple's terms not public, the 'as of' dates of the latest figures; 4 short sources with dates; "Past results do not predict future returns. Nothing
  here is a recommendation to buy, sell or hold any security." and "For education only. Not financial advice. Not
  affiliated with Nokia, HMD, Microsoft or Apple."; 5 hashtags); as `pipeline/upload.py` `build_body` builds it with the 4
  photos and the 14 chapters: **3,489 bytes** (limit 5,000). Tags (16), localizations es / pt / hi / id / de / fr (titles
  55-59 characters; Hindi in Devanagari with Nokia / Microsoft in Latin script), `sources` (6, with URLs), `disclaimer`,
  `care`, a thumbnail block (the real thumbnail is the hook frame: `thumb_t` = E(4) − 0.2 = 22.75 s, inside 1A's last hold
  (screen speed 0.57); stage 4 decides and LOOKS at the png), `pillar` **case_study**, `currency` EUR, `airs`, YouTube
  chapters as `{"title", "line"}` (14: 0:00 EUR 7.58B profit in 2007, sold for EUR 5.44B (1) · 0:23 Two open questions (5)
  · 0:46 1865: a pulp mill on the rapids (11) · 1:19 1991: the first GSM call (18) · 1:38 Selling the past: telecoms only
  (22) · 2:29 The Nokia 1100, Chennai and India (32) · 3:01 2007: four in ten phones (40) · 3:29 2008: the peak, and the
  touch screen myth (45) · 4:00 The memo and the study: why Nokia fell (51) · 4:38 2011-2012: Windows Phone, cuts, losses
  (59) · 5:09 2013: the sale to Microsoft (66) · 6:09 What was left: networks, Bell Labs, patents (77) · 6:39 Nokia today:
  India, Chennai, EUR 19.9B (84) · 7:02 Lessons, and their limits (88); the shortest 19 s); `end_screen` {start 470.968, end
  486.968, after line 98}. Generator: `scratchpad/L033/tools/make_meta33.py` (re-run after any timing change: it also
  measures the description).
- `photos.json` + `assets/`: 4 credited photos REUSED from `assets/photos/` (graded `natural`): **P01** old Nokia phones
  (Abdulla Al Muhairi, CC BY 2.0; built into 1B), **P02** Steve Jobs talks about the iPhone (Tom Coates, CC BY 2.0; planned
  3F), **P03** Stephen Elop, 2015, Microsoft EVP, with a Lumia 640 XL (pestoverde / Maurizio Pesce, CC BY 2.0; cropped to
  the subject, `crop` 0.2,0,1,1; planned 4D), **P04** a Nokia Lumia on a Microsoft desk (Matty Ring, CC BY 2.0; planned 5B). **No new
  photos**: Openverse (429), the Commons API and upload.wikimedia.org (429) and Flickr's image host (403) refused this
  machine (one try each, 29 Dec 2026 ~02:10 UTC); nothing was downloaded into the repo. Recreations R0 (the world), R1 (the
  study page), R2 (generic phones, the network sketch, the logs), R3 (tags, the river sketch, WOOD -> PULP, the planks).
  `credits.md` is a draft.
- `LAYOUT.md`: the look, the world, the accent, the unit, the type, the geometry, the stations per chapter (a plan for II-VI
  with the open loops and the callbacks and where each photo goes), the turns, the finale and the end screen, the photos.
- `scene.py` (scaffold from L032's: the look, the board (`RiverBoard` with `BUILDINGS`), the caption mask, the U-board
  payoffs (`PaintMark` + `Flash`), the J numerals (`NumeralLit`), the turns, placeholders, the placeholder finale with the
  end-screen composition; `ctx.frame` puts a block's centre at 42 % down), `items.py` (this film's items; the docstring
  lists them; the generic marks copied from L032 and recoloured), `probe_ch.py` (contact sheet per chapter; `L033_PROJECT=<dir>`
  probes a scratch copy), `fonts/` (Fira Sans Condensed SemiBold `cond`, Fira Sans Extra Condensed ExtraBold `fig`, Big
  Shoulders Stencil Display ExtraBold `sten`, Source Serif 4 `serif` / `serifb`, Homemade Apple `hand`; LICENSES.txt),
  `credits.md` (draft).
- **Chapter 1 complete**: `chapters/ch01.py`, lines 1-21. See below.

### What chapter 1 contains (`chapters/ch01.py`, reach 1, flowing RIGHT, stations 1A..1F at x = 0 ... 27,000)

- A (lines 1-4), **frame 0** (zoom 0.84 easing to 0.905): on the raft, top row: 2007 · ONE YEAR / THE PHONE UNIT ·
  OPERATING PROFIT, a boom of **75.84 logs** (seven bundles of ten + 5.84) and **€7.58** BILLION (violet, Fira Extra
  Condensed) / DEVICES & SERVICES / NOKIA 20-F 2008; between the rows ten GENERIC candybar phones, four lit violet on
  "four" and 4 IN 10 PHONES SOLD (violet) / Q4 2007 · NOKIA'S OWN ESTIMATE; bottom row: 2013 · THE SALE PRICE / MICROSOFT ·
  PHONE BUSINESS + PATENT LICENCE, **37.9 logs** (€3.79B · BUSINESS) + **16.5 logs** (€1.65B · LICENCE), **€5.44** BILLION /
  MICROSOFT RELEASE · 3 SEP 2013; ONE LOG = €100 MILLION · EUROS OF EACH YEAR · NOT ADJUSTED FOR INFLATION. On "more than"
  (line 4) the profit's logs 55-75 (the ones beyond the price's length) get violet marking paint on their ends, a violet
  bracket over them and **≈ 1.4×** lands. Everything but the four lit phones, the paint, the bracket and the 1.4× is on
  screen at t = 0. `meta.json` `thumb_t` = 22.75 s proposed.
- B (5-8) THE QUESTION: P01 (OLD NOKIA PHONES / PHOTO: ABDULLA AL MUHAIRI / CC BY 2.0) pinned with brass tacks; the study's
  page (RECREATION: THE STUDY (ASQ, 2016), "... How Nokia Lost the Smartphone Battle" and the manager's sentence "We knew
  [the iPhone] was coming out about a year in advance." highlighted on "knew"; RECREATION · ANONYMOUS; VUORI & HUY · 76
  INTERVIEWS); right, (A) OPEN QUESTION A / IF THEY SAW IT COMING, / WHY COULDN'T THEY STOP IT? / ANSWERED IN CHAPTER IV lit on
  "stop it"; (B) OPEN QUESTION B / WHY DOES APPLE / PAY NOKIA TODAY? / ANSWERED IN CHAPTER VI lit on "pay Nokia" (violet rings
  with stencilled A / B: **chapters IV and VI re-draw them when they answer**).
- C (9-10) IN THIS FILM: six plank tags (numeral in stencil + title = `F.CHAPTERS`) laid out pale, lit with a violet edge as
  named (I "pulp mill", II / III "phone giant", IV "fell", V "survived", VI "honestly"); right, ONE RIVER · SIX REACHES: a
  sketch of the river itself (six reaches with little rafts, numerals I-VI), each reach lit violet with its tag; DOWNSTREAM =
  FORWARD IN TIME.
- D (11-14) at the foot of the rapids: **1865** (stencil; "????" until "eighteen sixty-five") · TAMMERKOSKI RAPIDS ·
  FINLAND; WOOD -> PULP (a drawn log, an arrow, a stack of pulp sheets) on "pulp mill"; FREDRIK IDESTAM / MINING ENGINEER on
  "Idestam"; right, **1871** · NOKIANVIRTA · MILL NO. 2; **NOKIA** (violet) AB lands on "Nokia", ringed; THE COMPANY'S NAME
  FROM 1871; the source line (NOKIA ANNUAL REPORT (20-F) 2014 · '150 YEARS OF REINVENTION').
- E (15-17) **1967** · THREE COMPANIES: planks NOKIA AB (FOUNDED 1865 · PULP), RUBBER WORKS (FINNISH · FOUNDED 1898), CABLE
  WORKS (FINNISH · FOUNDED 1912) lit on their names (their subs appear only when lit); a violet bracket and 1967 · ONE
  COMPANY · 5 BUSINESSES on "five businesses"; five planks RUBBER · CABLE · FORESTRY · ELECTRONICS · POWER GENERATION lit
  one by one on their words; ELECTRONICS DEPT · CABLE WORKS · 1960 under ELECTRONICS.
- F (18-21) **1982** · CAR PHONE · NMT · NORDIC ANALOG / STANDARD · A WORLD FIRST; **1 JUL 1991** · FIRST CALL ON GSM (violet)
  · NOKIA PHONE · NOKIA-BUILT NETWORK · OPERATOR: RADIOLINJA, FINLAND · NOKIA ANNUAL REPORT (20-F) 2014; a GENERIC network
  sketch (a phone, three lattice masts, a phone) whose violet links draw on from "call"; the tag REMEMBER THIS NETWORK ·
  CHAPTER VI on "Remember"; NEXT: THE GREAT SELL-OFF on "boldest"; the violet arrow out right over the water at E(21) −
  0.05; the raft sinks back (Veil 0.30). Last key E(21) − 0.15.
- Then scene.py's turn: the payoff is stencilled onto U1 at E(21) + 0.30 (I · THE MILL ON THE RAPIDS / PULP · RUBBER · CABLE
  · ELECTRONICS · POWER / 1991: THE FIRST GSM CALL, ON NOKIA KIT, the last line in violet stencil), held, the camera follows
  the bend down to J2 (II · SELL THE PAST · 1992-2000 · ONE BUSINESS: TELECOMS), whose numeral is re-painted violet at L(22)
  − 0.30; chapter 2 lands on 2A (a placeholder until stage 2).
- Checked (final code, final timing): `out/contact_ch01.jpg` (frame 0 and a still per line), `out/strips_ch01.jpg` (A->B,
  B->C, C->D, D->E, E->F: 8 frames each; F->U1->J2->2A: 12 frames: every glide shows the river, the next raft and the
  banks; the open water between two rafts fills the frame for about 0.3 s mid-glide), 1080p stills of 1A (frame 0, line 4),
  1B, 1C-1F, the 720p draft with voice `out/draft_ch01.mp4` (0-99.5 s) and frames pulled from it at the hit words
  (`out/draft_ch01_frames.jpg`). `tools/checks33.py films/L033_nokia 0 99 0.2` finds nothing (no text closer than 5 % to a
  side or 7 % to the top in a hold, nothing readable under the 74 % line, no text under 20 px caps at 1080p, no overlaps);
  `make_beats.py` 0 warnings; `rule433.py ... 1 21` finds only the narrator paraphrasing the manager's words that are shown
  on the study page (line 6: the page is the document).
  Fixed after the passes: the river read as a canal (straight grey banks: now organic banks with boulder clusters, reeds,
  clearings); the deck read as a plain card (stronger board seams, lit board edges, per-raft weathering); the raft's top
  edge sat on the frame's top (frames now put the station centre at 42 % down: a strip of water shows above); a long dashed
  line from the price's end crossed three labels (removed: the violet paint on the logs marks the excess); ≈ 1.4× ran into
  the profit label (moved past the boom's end); the 1B page's header and footer ran off the page and its type was under 20
  px (shorter, bigger); the photo credit ran under the page (three short lines); the question column was cut at the frame
  edge (narrower lines, rings moved left of the labels); 1E's company subs and the POWER GENERATION plank were under 20 px
  (shorter subs, wider planks); 1F's network was tiny and a meaningless CAR PHONE plank was removed; the 1D / 1E / 1F years'
  "????" breathed violet while the voice was elsewhere (now faint); typed labels that repeated 3+ spoken words (NOKIA'S
  PHONE BUSINESS, 2013 · THE WHOLE PRICE, 1 JULY 1991, FIRST GSM CALL) re-worded.

## Unsure (stage 1)

- **The look**: a river seen from above with pine rafts is new for the channel and carries the film's idea (the river keeps
  flowing; what sits on it and beside it changes: pulp, rubber, cables, phones, networks). From far away (the turns, the
  finale) the six reaches of evenly spaced rafts read as a tidy serpentine "board" more than a wild river; close up every
  station is a pale raft, so the holds are calm and similar: later stages should vary what lies ON the rafts (photos,
  pages, logs, planks pushed into the water) and may add bank buildings. The owner may want to look at frame 0 and a turn.
- **Violet** as the one accent (timber-marking paint) is new for the channel; it reads well on the pine and the water.
- **Photos**: only the 4 reused ones (the brief asked for about 4-7); every image host refused this machine on 29 Dec 2026.
  No photo of the 1100 (the screen names it; stage 2 may try the Commons CC BY-SA 4.0 lead again), none of Finland, Chennai
  or Ollila. P01's two phones are not claimed as any named model.
- **The 1100 is never named by the voice** (make_beats would read "1100" in a caption as a year stepping back): lines
  32-35 describe it and the screen names it. If the owner prefers the voice to say "the Nokia eleven hundred", that line
  would need a re-voice and an accepted lint warning.
- Line 6 paraphrases one anonymous manager ("they knew the iPhone was coming about a year in advance"); the page shows the
  exact sentence. Line 58 states the researchers' argument as theirs.
- Line 94 ("Selling four in ten phones did not protect its shareholders.") rests on the Q4 2007 share (40%) and the 95% fall
  of the share price from its Q4 2007 high to its Q3 2012 low (both in the research); the 2000 high (€64.88) is higher still,
  so no line says the price "peaked" in 2007.
- Line 89's "customer's value" / "customers value" is a homophone (accepted). Line 99 was re-voiced alone (spliced); its
  join was checked by Whisper on the clip only: stage 4 should listen to it in the mix.
- Word count 1,418 (the brief: about 1,250-1,450); length 8:07.0 (target 7-9 min). Stage loads are uneven: stage 3 has
  chapters IV-V = 477 words / 157 s (the fall is the film's core); stage 2 324 words / 108 s; stage 4 297 words + the finale.
- `thumb_t` 22.75 s is proposed (1A complete, inside its last hold); stage 4 decides on the render.

## Done (stage 2, 29 Dec 2026): chapters II-III

- `chapters/ch02.py` (reach 2, y 4,200, travelled LEFT: 2A..2F at x = 27,000 ... 0) and `chapters/ch03.py` (reach 3, y 8,400,
  RIGHT: 3A..3F at x = 0 ... 27,000); each module's docstring lists its stations. All six rafts of each reach are used (LAYOUT's
  plan: 2C = lines 27-28, 2D = line 29), so no empty raft shows in a glide or a turn.
- `facts.py` **STAGE-2 BLOCK** (after stage 1's FILM BLOCK, above the "later stages" line; the MODEL BLOCK and stage 1's block and
  asserts untouched; its source is also `scratchpad/L033/tools/facts/stage2_block_s2.py`): every on-screen string of chapters
  2-3, each asserted; quoted phrases asserted against the research docstring with `_in_doc()` (whitespace-normalised: "In the
  early 1990s, Nokia made a strategic decision ...", "President of Nokia Mobile Phones 1990-1992", "were divested between 1989 and
  1996", "a position Nokia has held since 1998", "from the level of 19% in 1997", "around 32% in 2000", ETLA's "quadrupled to as
  much as 4 percent", the Wharton title, "Biggest-selling mobile phone", "has shipped more than 250 million units", "known by its
  developers simply as 'The Penny'", production "on January 2, 2006", "the 10th globally", "completed in a record period of 23
  weeks", "commands a 58% market share for mobile phones", "has crossed 25 million handsets"). New computed values, asserted:
  `LOGS_SALES_1997` 8.849 / `LOGS_SALES_2000` 30.376 (ONE LOG = €1 BILLION, 2D only), `sales_mult_1997_2000` 3.43 ("MORE THAN 3×"),
  `LIT_1997` 1.9 / `LIT_2000` 3.2 / `LIT_INDIA` 5.8 / `LIT_SMART` 5 (phones lit of ten), `FIN_LIT_1995` 1 / `FIN_LIT_2000` 4 (log
  ends of 100), `LOGS_DS_SALES` 377.05 and `DS_ROWS` (75.84 x 4 + 73.69: the 2007 phone-unit sales as five rows the length of 1A's
  profit boom, "about one euro in every five" = 4.97 rows), `PER_DAY07_FIG_S` ≈ 1.2 MILLION, `SHARE_LINE_PTS` (Nokia's
  estimates 1997, 2000-2007; 1998-99 have none in the research: dashed). Rule 5 shaped several strings (comments in the block).
- **New items** in `items.py` (docstring "stage-2 items"): `Spray` (a word stencil-sprayed in violet, left -> right with an
  overspray mist; `plate_from=` lays a grey stencil plate with the letters cut out, lifted off as it sprays; REUSABLE: 'THE PENNY'
  for the finale), `SoldPlank` (a Plank with SOLD sprayed in its lower half; `push_t` pushes it off the raft's downstream end,
  it drifts with the current, turns and sinks out of sight within about 2 s of entering the water), `ShareRow` (1A's generic
  phones lit as a share with FRACTIONAL steps, the last phone painted from the bottom; `smart=True` = generic smartphones;
  `draw_smartphone`), `TorchPhone` (a generic candybar with a torch beam), `LogEnds` (a tally board of n log ends painted violet in
  steps), `Tiles` (week blocks or wooden crates filled one by one), `ShareLine` (a small line chart on the deck: dashed gaps, a
  violet peak point), `draw_slab` + `TwoShapes` (a generic keypad phone beside a generic touch-screen slab), `Tally` (a tally
  stick: notches cut violet or only pencilled), `MastPhone` (a generic mast and phone with a violet link), `NamePlank` (a plain
  name plank with a tarred edge: a living person by role and date only). `LogBoom` gained `faint=` (unfilled logs drawn as faint
  logs; ch1 unchanged). Chapter 1, scene.py and the kit are unchanged.
- `script.json` hero / typed of lines 22-44 rewritten to what is built (`scratchpad/L033/tools/heroes_s2_33.py`: asserts id /
  text / spoken / gap_after unchanged against `scratchpad/L033/script_frozen.json`; only lines 22-44's hero / typed changed,
  checked by diff); `make_beats.py`: **0 warnings**, 8:07.0. The voice files are untouched (md5 of `audio/words.json`,
  `timing.json`, `narration.m4a` as before).
- `photos.json`: P02's note (used in 3F); recreations **R4** (chapter 2 drawings), **R5** (the Knowledge@Wharton page), **R6**
  (chapter 3 drawings). `credits.md` (draft) lists them; P02 now "3F (line 44)".
- Photos: ONE more attempt (the Wikimedia Commons API, one request for File:Nokia_1100_20140624.jpg and File:Nokia_N95.jpg,
  29 Dec 2026 ~03:15 UTC): **429**; not retried, Openverse not tried (the brief allowed one attempt). No new photos; nothing
  downloaded. P02 used as planned.

### What chapter 2 contains (II · SELL THE PAST, lines 22-31)

- A (22-23) **EARLY 1990s** ("EARLY ????s" until "nineteen nineties"); the TELECOMS plank lit on "telecoms" with a generic mast
  and phone whose violet link draws on; a violet loop round the plank and THE CORE BUSINESS (violet) on "core business";
  'A STRATEGIC DECISION' · NOKIA 20-F 2014; right, a plain NAME PLANK **JORMA OLLILA** (tarred edge, no portrait, no praise or
  blame) lit on his name, PRESIDENT, NOKIA MOBILE PHONES / 1990-1992 on "run", **CEO FROM 1992** (violet; "????" until
  "nineteen ninety-two") · NOKIA ANNUAL REPORT (20-F) 2001.
- B (24-26) THE SELL-OFF (1E's planks return): nine planks in three rows (PAPER · PERSONAL COMPUTERS · RUBBER / CHEMICALS ·
  POWER PLANT · FOOTWEAR / CABLE · ALUMINIUM · TELEVISION = `F.SOLD_S`), each lit and **SOLD** sprayed violet in its lower half on
  its word; the TELECOMS plank (kept) at the right; **DIVESTED 1989-1996** lands on "nineteen ninety-six"; on "almost all of it
  was gone" seven planks are pushed off the raft's LEFT (downstream) end one after another, splash and drift away sinking (the
  camera eases back to zoom 0.83 so the water shows); KEPT sprayed on TELECOMS on "gone"; RUBBER and FOOTWEAR pushed off last on
  "rubber boots" (they drift in the open water during the glide to 2C); NOKIA ANNUAL REPORT (20-F) 2014 · NINE BUSINESSES.
- C (27-28) **1997** (lands on its year); ten generic phones, **1.9 lit** on "nineteen percent"; **19%** (violet) OF ALL MOBILE
  PHONES SOLD · NOKIA'S OWN ESTIMATE · 20-F 2001; right, **1998** and a grey stencil plate through which **NO. 1** is sprayed violet
  on "world leader": WORLD LEADER · MOBILE PHONES · 'A POSITION NOKIA HAS HELD SINCE 1998' · 20-F 2008.
- D (29) **2000** (lands on "two thousand"); SHARE OF ALL PHONES: the same ten phones lit to 1.9 (1997: 19%) light on to **3.2**
  on "thirty-two": **≈ 32%** (violet) · 2000 · NOKIA'S OWN ESTIMATE; NET SALES · **ONE LOG = €1 BILLION** (one scale): 1997 8.8
  logs €8.8B; the 2000 boom (faint logs laid out) fills from "yearly sales" to land on "thirty point four": **€30.4B** (violet);
  **MORE THAN 3×** on "tripled" · COMPUTED · 30.4 ÷ 8.8; EUROS OF EACH YEAR · NOT ADJUSTED FOR INFLATION · 20-F 2001.
- E (30) **FINLAND** · NOKIA'S PART OF GDP: a tally board of **100 log ends** (Finland's whole GDP; one = 1%): one end painted
  violet on "Nokia's" (1995: 1%), three more on "quadrupled"; **≈ 4%** (violet) on "four" · 2000 · 4× THE 1995 SHARE · ETLA
  (FINNISH ECONOMIC RESEARCH) · 2010.
- F (31) THE PAST (9 BUSINESSES · 1989-1996: nine small planks) -> a violet arrow PAID FOR -> THE FUTURE (the TELECOMS plank, mast
  and phone), lit on "past", "pay", "future"; right, THE SELL-OFFS: a **tally stick** whose first notch is cut violet on "sold"
  (1ST · 1989-1996) and whose second is only pencilled, with a violet "?" and ONE DAY, on "again" (**the plant for line 87
  "Twice."**: chapter VI draws `items.Tally` again with both notches cut); the violet arrow out LEFT at E(31) − 0.05; Veil 0.30;
  then scene.py's turn: U2 stencilled (stage 1's `PAYOFF[2]`, kept), the bend down to J3, III re-painted violet.

### What chapter 3 contains (III · FOUR IN TEN, lines 32-44)

- A (32-35) **2003** (lands on its year) · **NOKIA 1100** (type only) on "simple phone"; one generic candybar lying on the deck
  whose torch switches on on "torch" (a warm beam across the boards: light, not an accent) · A GENERIC DRAWING, NOT THE REAL
  PHONE; the **Knowledge@Wharton page** (header KNOWLEDGE@WHARTON · 23 AUG 2007, the title as the research records it ending in
  "…", **"The Nokia 1100, the first made-for-India phone"** highlighted from "first", footer RECREATION · PUBLISHED WORDS ONLY);
  right, the violet tag THE GUINNESS RECORD on "Guinness", BIGGEST-SELLING / MOBILE PHONE (the record's title on two lines), MORE
  THAN · **250** (violet, lands on "two hundred") MILLION UNITS SHIPPED · GUINNESS'S OWN FIGURE; **'THE PENNY'** sprayed violet
  through its stencil plate on "The Penny" (`items.Spray(F.PENNY_S, ...)`, sten 210, rot −2) · WHAT ITS DEVELOPERS CALLED IT. The
  last key is E(35) + 0.25 so the spray holds about 0.8 s before the glide.
- B (36-37) PRODUCTION FROM · **2 JAN 2006** (lands on "two thousand six") · PTI · 11 MAR 2006; SRIPERUMBUDUR / NEAR CHENNAI ·
  INDIA / NOKIA'S 10TH FACTORY WORLDWIDE lit on their words; BUILT IN · **23** (violet) WEEKS: 23 week blocks fill one by one
  from "built" to "weeks"; 'A RECORD PERIOD OF 23 WEEKS' (PTI); ONE BLOCK = ONE WEEK OF BUILDING. No photo, map or factory drawing.
- C (38-39) INDIA · 2007: ten generic phones (two rows of five), **5.8 lit** on "fifty-eight": **58%** (violet) SHARE OF INDIA'S /
  PHONE MARKET; right, CHENNAI PLANT: 25 wooden crates (ONE CRATE = 1 MILLION HANDSETS) stamped violet one by one to land on
  "million": **25** (violet) MILLION+ / HANDSETS MADE / BY AUG 2007; KNOWLEDGE@WHARTON · AUG 2007 · BOTH FIGURES.
- D (40-41) 2007 · WORLDWIDE: **437** (violet, on "four hundred") MILLION PHONES SHIPPED; **≈ 1.2 MILLION** (on "one point two")
  PHONES PER DAY · COMPUTED (÷ 365) · 20-F 2007; ten generic smartphones, **5 lit** on "half": **≈ 50%** (violet) OF SMARTPHONES ·
  2007 · NOKIA'S OWN ESTIMATE · 20-F 2007 (never "one in two phones"); right, SHARE OF ALL PHONES · NOKIA'S ESTIMATES: a line
  1997-2007 (dashed 1997-2000: no estimate for 1998-99) and the violet **40% · Q4 2007** point (the chapter's title) · NOKIA 20-Fs
  2001-07 · Q4 2007 RESULTS.
- E (42-43) 2007 · THE PHONE UNIT · ONE LOG = €100 MILLION: 1A's profit boom returns at the same unit and proportions, smaller
  (x 0.66), labelled €7.58B PROFIT; below it the rest of the 2007 sales as four more rows (faint logs laid out) filling from
  "came from": **€37.7B** OF SALES · ALL FIVE ROWS (lands on "thirty-seven point seven"); on "one euro" the profit row is looped
  in violet and its log ends painted: **≈ 1 EURO IN 5** · 20.1% · COMPUTED · THE TOP ROW; MARKET VALUE · END 2007: **≈ €102
  BILLION** (violet) on "hundred billion" · CALCULATED FROM NOKIA'S ANNUAL REPORTS (SHARES × PRICE) · DEVICES & SERVICES · 20-F 2008.
- F (44) **P02** (STEVE JOBS TALKS ABOUT THE IPHONE · PHOTO: TOM COATES · CC BY 2.0; no date claimed for the photo, no mark on the
  face) pinned left; **9 JAN 2007** (lands on "January") · SAN FRANCISCO · APPLE ANNOUNCES THE IPHONE (three strings) · APPLE
  NEWSROOM · 9 JAN 2007; a generic keypad phone beside a generic touch-screen slab (no buttons, no screen content), the slab
  ringed violet on "no keyboard" (KEYPAD · TOUCH SCREEN · GENERIC DRAWINGS · NO REAL MODEL); the violet arrow out RIGHT; Veil 0.30;
  then scene.py's turn: U3 stencilled (stage 1's `PAYOFF[3]`, kept), the bend down to J4, IV re-painted violet, the ch4
  placeholder's 4A. Dates and facts only.

### Checked (final code, final timing)

- `out/contact_ch02.jpg` and `out/contact_ch03.jpg` (a still per line + extras at the sell-off, the glides and the 3A spray);
  every station at its arrival moment (all laid out: "????" figures, faint labels, ghost / faint logs, pale planks); 1080p sheets
  of every station; strips of the sell-off push and the glide to 2C, and of the three turns (1->2, 2->3, 3->4): the payoff is
  stencilled on U1 / U2 / U3, the bend, J2 / J3 / J4 re-painted, the glide onto 2A / 3A / the ch4 placeholder; the planks drift in
  the gap water and fade before they could reach 2C's raft.
- 720p drafts with the voice: **`out/draft_ch02.mp4`** (95.0-150.0 s) and **`out/draft_ch03.mp4`** (146.5-210.0 s), frames pulled at
  the hit words: `out/draft_ch02_frames.jpg`, `out/draft_ch03_frames.jpg`.
- `scratchpad/L033/tools/checks33.py films/L033_nokia 97.5 207.5 0.2`: **0 findings** (EDGE / LOW / SMALL / OVER).
  `rule433.py films/L033_nokia 1 44`: only the narrator reading the words on a page (stage 1's line 6; line 33's Wharton phrase on
  its RECREATION page, as the brief asks). `make_beats.py`: 0 warnings. `python3 films/L033_nokia/facts.py`: every assert passes.
- Fixed after the passes: SOLD covered the plank names (now sprayed in the lower half; the spray had ignored its offset); the
  drifting planks slid over 2C's raft (now they sink within about 2 s and spread only a little); KEPT sprayed after the camera left
  (now on "gone"); 2A's quote ran into the mast's radio arcs; 2D's COMPUTED note ran off the raft; 2F's tally stick read as a clip
  (now a flat stick with V notches, centred); the torch beam was invisible on the pale pine (screen-blended, two passes, a pool);
  3A's page header and footer were under 20 px caps (page 1320 wide, header 66); the page touched the stencil plate; WHAT ITS
  DEVELOPERS CALLED IT ran off the frame; 3B's kicker touched the date; 3D's ≈ 50% ran into the chart's notes; 3E's four sales rows
  were invisible ghosts on arrival (now faint logs) and filled a second after €37.7B landed (now done by the word); 3F's two labels
  read as one phrase (wider gap); rule 5 re-wordings: WORLD LEADER · MOBILE PHONES, ≈ 1.2 MILLION + PHONES PER DAY, CHENNAI PLANT,
  NOKIA'S PART OF GDP, THE GUINNESS RECORD + the record title on two lines.

### For stage 3 (and 4), from stage 2

- **Timing unchanged** (the voice is final). Chapter 4 starts at L(45) = 209.04 s; the 3->4 turn lands on J4 at L(45) − 0.45 and
  the chapter's first key is due at L(45) + 0.45 .. 0.55 on 4A (x 27,000, y 12,600).
- **Callbacks now on screen**: (a) **2F's tally stick** (`items.Tally(x, y, w, t_in, cuts=(t1, t2))`, flat pine stick, two V
  notches): VI's "Twice." (line 87) should draw it again with both notches cut violet (the second on "Twice."); (b) **'THE PENNY'**
  = `items.Spray(F.PENNY_S, x, y, 210, t, rot=-2, align="left")` at 3A (0 + 720, 8,400 + 470): the finale can light it or draw it
  again small; (c) **2B's SOLD planks** (`items.SoldPlank`) and **KEPT** spray: 5B (line 70 "Microsoft bought the phones, not
  Nokia") can reuse them: a PHONES plank sprayed SOLD and pushed into the water, NETWORKS / PATENTS sprayed KEPT; 6E's "Twice" can
  show 2B and 5B side by side; (d) **3E's log rows** and 1A's booms share ONE LOG = €100 MILLION (same proportions): 4F's
  −€1.1B and 5B's price can use the same unit; (e) **3D's ShareLine** (Nokia's estimates to Q4 2007, 40%) can be extended in 4F
  to 2012 (39% 2008, 21% 2012; mark the 2009/2010 definition change dashed) with `items.ShareLine`; (f) `items.ShareRow` (fractional
  shares of ten phones) suits IV's 39% -> 21% and Symbian's 52% -> 38% (smart=True).
- Rule 5 forced these habits (keep them): split a 3-word proper name or claim across two strings (BIGGEST-SELLING / MOBILE PHONE,
  THE GUINNESS RECORD instead of "Guinness World Records"); never type "X a day" when the voice says it; say "CHENNAI PLANT" not "THE
  CHENNAI PLANT"; use digits where the voice uses words only if the remaining words do not repeat 3 spoken words.
- New sound-cue kinds from stage-2 items (stage 4 maps them, like stage 1's "plank" / "logs" / "blip"): **"spray"** (Spray,
  SoldPlank, LogEnds), **"splash"** (SoldPlank entering the water), **"knock"** (Tally notch); also "slide", "plank", "tick",
  "click" (TorchPhone), "pencil" (DocPage highlights, ShareLine), "pop" (ShareLine peak, TwoShapes), "blip" (MastPhone).
- Speed: probes are fast (a 15-still contact sheet in about 4 s); the 720p drafts ran at 1.6-2.1 frames/s a worker (1,650 frames in
  about 350 s on 3 workers).

### Unsure (stage 2)

- **The stencil plates** (2C's NO. 1, 3A's 'THE PENNY') lie on the deck from the station's arrival with their letters cut out in a
  slightly darker grey: like the faint LitTxt labels, the word can be read before it is sprayed (no figure in it). If the owner
  wants the reveal hidden, pass `plate_from=None` (the space is then empty until the spray).
- **2B** shows the planks pushed off the downstream end and sinking within about 2 s; they cannot drift for long because only
  1,500 px of water lie between two rafts. RUBBER and FOOTWEAR are still sliding as the camera leaves (they show in the glide).
  During line 26 the camera eases back (zoom 0.83) and sits about 330 world px left of the raft's centre so the water at the
  downstream end shows: deliberate, the only hold in II-III that is not centred (checks clean).
- **3A** is the densest station (year, name, torch phone, the Wharton page, the Guinness block and 'THE PENNY' for 14 s and four
  lines); it reads at 1080p. The Wharton title is shown as the research records it (shortened with "…"): the full title was not
  in the research.
- **3D's share line** uses Nokia's own estimates of different years (definitions changed; 1998-99 missing: dashed) and the Q4 2007
  quarter (40%) beside the yearly 38% (2007): labelled SHARE OF ALL PHONES · NOKIA'S ESTIMATES and 40% · Q4 2007.
- **3E** draws the 2007 phone-unit sales as five rows the length of the profit boom (the profit row is the first of them): a
  picture of "one euro in five" on 1A's unit, not a breakdown of where the profit sits inside the sales.
- **2E's** 100 log ends are a picture of a share (1% -> 4%), not of any amount; ETLA's own words are "as much as 4 percent"; the
  screen says ≈ 4%.
- No new photos (Commons answered 429). 3A's phone is a generic drawing labelled so; 3B has no picture of the plant (none free).

## Done (stage 3, 29 Dec 2026): chapters IV-V

- `chapters/ch04.py` (reach 4, y 12,600, travelled LEFT: 4A..4F at x = 27,000 ... 0) and `chapters/ch05.py` (reach 5, y 16,800,
  RIGHT: 5A..5F at x = 0 ... 27,000); each module's docstring lists its stations. All six rafts of each reach are used (5B = lines
  67-69 and 5C = line 70: LAYOUT's 5B was split so 5E is not an empty raft). The river stays calm: no crash graphics, no red,
  nothing mocking; the numbers carry the fall.
- `facts.py` **STAGE-3 BLOCK** (after the stage-2 block, above the "later stages" line; the MODEL BLOCK, stage 1's FILM BLOCK and
  the stage-2 block are untouched: the first 1,235 lines are byte-identical to stage 2's; its source is also
  `scratchpad/L033/tools/facts/stage3_block_s3.py`, copied to `tools/long_film/L033/facts/`): every on-screen string of chapters
  4-5, each asserted; quotes checked against the research docstring with `_in_doc()` (T-Mobile's "the First Phone Powered by
  Android", RCR's "with pen input includes a wide touch screen", the study's "first touch-phone, 5800 (Oct.)", INSEAD's "one and a
  half years late", "shared fear", "temporal myopia", "not meeting their quarterly targets", the three rejected explanations,
  "We argue that it was none of the above.", the 6-K's "principal smartphone strategy", Strategy Analytics' 21%, "Siemens' 50%",
  Microsoft's "approximately 32,000 people are expected to transfer", "about 12,500 professional and factory positions", "up to
  7,800 positions, primarily in the phone", Chennai "not transferring", assets "frozen ... in a dispute over taxes", the 20-F 2014's
  "three businesses - Nokia Networks, HERE and Nokia Technologies"). New computed values, asserted: `CONVEYOR_RATE` 14.8 phones a
  second (468 M / 366 days / 86,400 s), `MONTHS_7710_S` 26 MONTHS EARLIER (2 Nov 2004 -> 9 Jan 2007), `SYM_DROP_S` ≈ 15 POINTS
  LOWER (52.4 - 37.6), `LIT_2008` 3.9 / `LIT_2012` 2.1 (phones lit of ten), `SMART_FALL_PCT_S` −66%, `DSL_LOGS` (the phone unit's
  operating profit in 1A's logs: 2007 75.84, 2008 58.16, 2010 35.4, 2011 8.84, 2012 −11; the research has no 2009 figure),
  `STAFF_N` 32 / `MSF_N` (12.5, 7.8) / `JOBS_A_N`, `JOBS_B_N` (4, 10) figures. `MEMO_ECO_LINES`: the memo's "The battle of devices
  has now become a war of ecosystems" is shown with " ..." (facts.py gives it without a full stop: the sentence goes on in the
  memo). `Q_KEYS_PAGE`: the anonymous manager's sentence with "goddamn" replaced by "...". PAYOFF[4] / [5] are stage 1's (kept).
- **New items** in `items.py` (docstring "Added in stage 3"): `Conveyor` (generic phones on a belt at a true rate, into a crate),
  `MonthStrip` (month cells per year, marks at times; `cell_xy`), `TimeAxis` (a small year axis with dots; `px`), `draw_penslab` +
  `Device` (a generic wide-screen device with a pen, or a generic slab, lit, optional violet loop), `Gauge` (a river gauge staff
  0-100 %, filled violet to a level; `py`), `FallRow` (ShareRow whose steps can go DOWN), `People` (a count of small generic figures,
  lit in steps, fractional last figure, `move=` walks them; laid out pale), `VBars` (plain vertical bars on one scale). `SpeechPage`
  / `DocPage`: a `None` in `lines` is now a grey row inside the set block (used by 4D; chapters 1-3 unchanged). Nothing else in
  items.py, scene.py or the kit changed.
- `script.json` hero / typed of lines 45-76 rewritten to what is built (`scratchpad/L033/tools/heroes_s3_33.py`: asserts id / text /
  spoken / gap_after unchanged against `scratchpad/L033/script_frozen.json`; checked by diff: only lines 45-76's hero / typed
  changed); `make_beats.py`: **0 warnings**, 8:07.0. Voice files untouched (md5 of `audio/words.json`, `timing.json`,
  `narration.m4a` equal to `scratchpad/L033/voice_hash.txt`).
- `photos.json`: P03 (4D) and P04 (5C) notes; recreations **R7** (the memo page), **R8** (the study page), **R9** (chapter 4
  drawings), **R10** (chapter 5 drawings). `credits.md` (draft) and LAYOUT.md (IV, V marked BUILT; P03 / P04 rows) updated. No new
  photo searches (none needed).

### What chapter 4 contains (IV · THE FALL, lines 45-65)

- A (45-46) **2008** (lands on its year); **468** (violet, on "four hundred") MILLION PHONES SHIPPED · THE MOST IN ANY YEAR; **≈ 15
  EVERY SECOND** (on "fifteen") · COMPUTED · ÷ 366 DAYS ÷ 86,400 SECONDS · 20-F 2008; a **conveyor belt** carrying generic phones
  into a crate at the TRUE 2008 rate (14.8 a second in all, in two lanes of 7.4 with slightly irregular spacing, so the motion
  reads at 30 frames a second; THE BELT RUNS AT THE 2008 RATE · GENERIC DRAWING); right, **22 OCT 2008** (on
  "October") · 'THE FIRST PHONE / POWERED BY ANDROID' (T-Mobile's headline) · T-MOBILE G1 · IN US STORES · T-MOBILE NEWSROOM · SEP
  2008; a strip of the 24 months of 2007-2008: JAN 2007 (iPhone announced, 3F) grey, OCT 2008 lit violet (ANDROID ARRIVES).
- B (47-49) THE MYTH: a plank with the claim **'NOKIA IGNORED / TOUCH SCREENS'** (two lines) struck through violet on "too" and **TOO
  SIMPLE** sprayed on "simple"; a timeline 2004-2009 with dots 7710 · IPHONE · 5800 and a violet bracket **26 MONTHS EARLIER** on
  "two years"; right, a GENERIC wide-screen device with a pen: **NOKIA 7710** · ANNOUNCED 2 NOV 2004 (on "two years") · TOUCH SCREEN +
  PEN · RCR WIRELESS · 2 NOV 2004; a GENERIC touch slab looped violet: **NOKIA 5800** · OCT 2008 (on "October") · 'FIRST TOUCH-PHONE'
  · THE STUDY · **≈ 1½ YEARS LATE** (on "year and a half") · THE RESEARCHERS · INSEAD 2015; GENERIC DRAWINGS, NOT THE REAL PHONES.
- C (50) **SYMBIAN** · SOFTWARE ON NOKIA'S SMARTPHONES · SHARE OF ALL SMARTPHONES SOLD: three **river gauge staffs** (0-100 %)
  filled violet to **52%** (2008, on "fifty-two"), 47% (2009) and **38%** (2010, on "thirty-eight"); a dashed level from 52 to the
  2010 post; ≈ 15 POINTS LOWER · COMPUTED; EACH POST: 0 TO 100% OF SMARTPHONES SOLD · GARTNER, VIA TECHCRUNCH (23 FEB 2010) AND
  COMPUTERWORLD (9 FEB 2011).
- D (51-53) **P03** pinned left: STEPHEN ELOP (lit on his name) · NOKIA CEO FROM 21 SEP 2010 (20-F 2010) · PHOTO: 2015, AS A
  MICROSOFT EXECUTIVE · PESTOVERDE (MAURIZIO PESCE) · CC BY 2.0 (nothing violet and no number on or near the face); right, **FEB
  2011** (on "February") over **the memo page** (header NOKIA · CEO'S MEMO TO STAFF; only the memo's words: "The battle of devices has
  now become a / war of ecosystems ..." highlighted on its words with "war of ecosystems" looped violet; grey rows; "We fell behind,
  we missed big trends, / and we lost time." highlighted on its words; RECREATION · ONLY THE MEMO'S OWN WORDS / MEMO TEXT AS
  PUBLISHED BY ENGADGET · 8 FEB 2011). No push-in (the photo's labels stay wholly in frame).
- E (54-58) **the study page** (VUORI & HUY · 2016 / ADMINISTRATIVE SCIENCE QUARTERLY / "… How Nokia Lost the Smartphone Battle" /
  the anonymous manager's sentence, "goddamn" cut with "...", highlighted on line 57 / ONE MANAGER · ANONYMOUS / RECREATION · 76
  INTERVIEWS · ANONYMOUS); right, THE RESEARCHERS' FINDINGS as four planks lit on their words: **SHARED FEAR** ("fear") · THE STUDY'S
  WORDS, **QUARTERLY TARGETS** · FEAR OF MISSING THEM, **SHORT-TERM FOCUS** · 'TEMPORAL MYOPIA' · THE STUDY, **BAD NEWS STAYED
  DOWN**; line 57: the camera eases toward the page (zoom 0.935, every text in frame); line 58: **1B's ring A returns** (Ring r 66 +
  "A" in sten) · **OPEN QUESTION A · ANSWERED** · THE RESEARCHERS' ARGUMENT: **NOT BLINDNESS · NOT COMPLACENCY · NOT INFERIOR
  TECHNOLOGY** (each lit on its word: "blindness", "complacency", "weaker") · VUORI & HUY, ASQ 2016 · HUY & VUORI, INSEAD 2015.
- F (59-65) six panels laid out on arrival and lit on their words: **11 FEB 2011** (on "February") · WINDOWS PHONE · 'ITS PRINCIPAL /
  SMARTPHONE STRATEGY' · NOKIA RELEASE · 11 FEB 2011; JOB CUTS ANNOUNCED: 4 figures + **≈ 4,000** (APR 2011) on "four thousand", 10
  figures + UP TO **10,000** (JUN 2012) on "ten thousand" · ONE FIGURE = 1,000 JOBS; PHONES SOLD · NOKIA'S PART: 1A's ten phones lit
  3.9 (2008: 39%) falling to 2.1 on "twenty-one": **21%** · 2012 · 2008: NOKIA'S ESTIMATE · 2012: STRATEGY ANALYTICS; SMARTPHONES
  SHIPPED: two planks on one scale (2010 · 103.6 MILLION, 2012 · 35.1 MILLION), the missing two-thirds dashed: **−66%** · COMPUTED on
  "two-thirds"; PHONE UNIT · OPERATING PROFIT · ONE LOG = €100 MILLION: 2007 75.84 logs (€7.58B), 2012 11 logs LEFT of a zero line,
  their ends painted violet: **−€1.1B** on "one point one"; SHARE PRICE · HELSINKI: two bars on one scale (€28.60, €1.33), **−95%** on
  "ninety-five" · Q4 2007 HIGH · Q3 2012 LOW · PAST PRICES · NOT A FORECAST; footer NOKIA 20-F 2008, 2011, 2012 · 2012 SHARE: STRATEGY
  ANALYTICS (IN THE 20-F 2012) / EUROS OF EACH YEAR · NOT ADJUSTED FOR INFLATION · PHONE UNIT = DEVICES & SERVICES. Line 65: the
  camera eases back (spotlight off), the violet arrow out LEFT at E(65) − 0.05 (y + 860, over the water), Veil 0.30; then scene.py's
  turn: U4 stencilled (stage 1's PAYOFF[4]), the bend down to J5, V re-painted violet.

### What chapter 5 contains (V · THE SALE, lines 66-76)

- A (66) **AUG 2013** (on "August") · NOKIA SIEMENS NETWORKS: two half planks NOKIA · 50% | SIEMENS · 50%, the Siemens half lit on
  "Siemens'" and **BOUGHT** sprayed on it on "half"; **€1.7 BILLION** (violet, on "one point seven") · FOR SIEMENS' 50% · CLOSED 7 AUG
  2013 · NOKIA 20-F 2014 · ANNOUNCED 1 JUL 2013; right, a generic mast and phone (violet link on "networks") · NETWORKS · 100% NOKIA ·
  **KEPT** stencil-sprayed violet 0.45 s after "networks" · SEE CHAPTER VI.
- B (67-69) **3 SEP 2013** (on "September") · MICROSOFT AGREES TO BUY · THE PHONE BUSINESS + A PATENT LICENCE · MICROSOFT RELEASE · 3
  SEP 2013; **1A's price booms return** at 1A's size and pitch (pitch 29, d 25, length 300, bundle gap 22; the licence starts a new
  bundle, as 1A): 37.9 faint logs fill on "three point seven nine" (**€3.79B · BUSINESS**), 16.5 on "one point six five" (**€1.65B ·
  PATENT LICENCE · 10 YEARS**), **= €5.44 BILLION** (violet) on "licence"; ONE LOG = €100 MILLION · THE SAME LOGS AS CHAPTER I; right,
  32 small figures (ONE FIGURE = 1,000 PEOPLE) light on "thirty-two" and walk a step right on "move": **≈ 32,000** PEOPLE · EXPECTED
  TO TRANSFER.
- C (70) **P04** pinned left (A NOKIA LUMIA ON A MICROSOFT DESK · PHOTO: MATTY RING · CC BY 2.0); **KEPT**: NETWORKS and PATENTS planks
  lit on their words; **SOLD** (downstream column): THE PHONES lit on "phones", SOLD sprayed on it, pushed off the raft's downstream
  (right) end on "kept" and drifting away in the river (2B's SoldPlank, dir +1) · TO MICROSOFT · NOT THE COMPANY · NOKIA 20-F 2014 ·
  MICROSOFT RELEASE · 3 SEP 2013.
- D (71-73) CHENNAI PLANT · SRIPERUMBUDUR, plain and quiet: **25 APR 2014** (on "April") · MICROSOFT DEAL · CLOSED · **CHENNAI · NOT IN
  THE DEAL** (on "Chennai") · NOKIA RELEASE · 25 APR 2014; **FROM 1 NOV 2014** (violet, on "first of November") · PHONE PRODUCTION
  SUSPENDED · MICROSOFT'S ORDERS HAD ENDED · AFP · THE REGISTER · PCWORLD · 7 OCT 2014; a timeline 2006-2015 from 3B's 2 JAN 2006 ·
  PRODUCTION STARTS to APR and NOV 2014; **TAX DISPUTE** · ASSETS FROZEN and **THOUSANDS OF JOBS** lit on their words. No amounts, no
  headcount, no blame, no politics, no official or government named, no picture of the plant.
- E (74-75) MICROSOFT'S FIGURES · US$, AS IT REPORTED THEM: **17 JUL 2014** · **≈ 12,500 JOBS** (on "twelve thousand") · TIED TO NOKIA
  DEVICES & SERVICES · OF UP TO 18,000 CUTS · 12.5 figures · MICROSOFT RELEASE (8-K) · 17 JUL 2014; **8 JUL 2015** · **$7.6 BILLION**
  (on "seven point six") · IMPAIRMENT ('WRITE-DOWN') · UP TO **7,800 MORE JOBS** (on "seven thousand") · 7.8 figures · 'PRIMARILY'
  PHONES · NOT CONVERTED TO € · ONE FIGURE = 1,000 JOBS · MICROSOFT RELEASE (8-K) · 8 JUL 2015. The two counts are shown apart (never
  as parts of the 32,000).
- F (76) LEFT AFTER THE SALE · 2014: a dashed empty place THE PHONES · SOLD (lit on "sold"); three pale planks **NOKIA NETWORKS · HERE ·
  NOKIA TECHNOLOGIES** (the 20-F 2014's three businesses; `lit_t=1e9`: they stay faint, waiting for VI); a violet **?** (sten 560) on
  "left" · NOKIA 20-F 2014 · 'THREE BUSINESSES'; the violet arrow out RIGHT at E(76) − 0.05, Veil 0.30; then scene.py's turn: U5
  stencilled (stage 1's PAYOFF[5]), the bend down to J6, VI re-painted violet, the ch6 placeholder's 6A.

### Checked (stage 3, final code, final timing)

- `out/contact_ch04.jpg` (30 stills: one per line + every station's arrival, the 4A->4B glide, the 4E push, the 4F pull-back) and
  `out/contact_ch05.jpg` (19 stills: one per line + arrivals, a glide, the SOLD plank sprayed and pushed); 1080p sheets of every
  station (the memo loop and the conveyor close up); strips of the 3->4, 4->5 and 5->6 turns (payoff stencilled on U3 / U4 / U5, the
  bend, J4 / J5 / J6 re-painted, the glide onto 4A / 5A / the ch6 placeholder: clean): `out/strips_ch04_05.jpg` (the three turns
  and the 4A->4B, 5A->5B glides).
- 720p drafts with the voice: **`out/draft_ch04.mp4`** (205.5-307.5 s) and **`out/draft_ch05.mp4`** (305.8-370.0 s); frames pulled at
  the hit words: `out/draft_ch04_frames.jpg`, `out/draft_ch05_frames.jpg`.
- `scratchpad/L033/tools/checks33.py films/L033_nokia 206.0 370.0 0.2`: **0 findings**. `rule433.py films/L033_nokia 45 76`: only the
  memo's and the study's own words on their RECREATION pages (lines 52, 53, 57), as the brief allows. `make_beats.py`: 0 warnings.
  `python3 films/L033_nokia/facts.py`: every assert passes.
- Fixed after the passes: the source notes of 4B's 5800 ran off the raft (column moved, shorter attribution); 4C's percentages sat on
  the gauge staffs (now beside them, on their levels; the dashed level starts after 52%); 4D pushed in and cut the photo's labels
  at the frame edge (now no push-in) and its date touched the top 7 % (page shorter); the memo's violet loop was under the page
  (z 40); 4E's study source collided with its header and the line-57 push cut the right column (gentler push, source under the
  answer); 4F's panel headers ran into each other (shorter heads, re-spaced columns), the footer ran off the raft, the price note
  touched the footer; 5A's BOUGHT spray covered SIEMENS · 50% (now in the plank's lower half, a SoldPlank without a push); 5B's / 5E's
  pale figures were invisible before their word (darker pale); 5C's SOLD plank left too early (now pushed on "kept"); 5F's lower
  half was empty (re-balanced); the conveyor only flickered in the first draft (15 a second at 30 frames a second = half a phone
  pitch a frame: two phases), now two lanes at half the rate each with irregular spacing and a short motion trail (checked frame
  by frame); 5A's KEPT came 0.6 s before the glide (now 0.45 s after "networks"); make_beats flagged "UP TO 10,000" / "UP TO 7,800" (its comma split): "UP TO" is now its own string.

### For stage 4, from stage 3

- **Timing unchanged.** Chapter 6 starts at L(77) = 369.18 s; the 5->6 turn lands on J6 at L(77) − 0.45 and chapter 6's first key is
  due at L(77) + 0.45 .. 0.55 on 6A (x 27,000, y 21,000: reach 6 travels LEFT).
- **Callbacks now on screen for VI and the finale**: (a) **5A's KEPT** spray on NETWORKS (· SEE CHAPTER VI) and **5C's KEPT: NETWORKS,
  PATENTS** planks -> 6A (line 77 "That was what Nokia kept") and 6C (patents); (b) **5F's three pale planks** (NOKIA NETWORKS · HERE ·
  NOKIA TECHNOLOGIES = `F.LEFT_PLANKS_S`, `items.Plank(..., lit_t=1e9)`) wait at 5F (27,000, 16,800): VI can draw them again and light
  them (HERE sold Dec 2015: `F.HERE_SALE`), or the finale can light them; (c) **4D's memo page** -> 6F (lines 95-96, the hindsight
  sentence `F.Q_HINDSIGHT`): draw `items.DocPage` again with `header=F.MEMO_HEAD_S`, the same two footer strings (`F.MEMO_FOOT_S`,
  `F.MEMO_SRC_S`) and `None` rows for the rest; (d) **4E's ring A** (Ring r 66 + Land "A" in sten 96): 6C re-draws ring B the same way
  (OPEN QUESTION B · ANSWERED); (e) **4F's share-price bars** (`items.VBars`, `F.PRICE_HI` / `F.PRICE_LO`, `F.PRICE_FALL4_S`,
  `F.PRICE_NOTE_S`) suit line 94's picture ("did not protect its shareholders"); (f) **"Twice."**: 2B's sold planks and 5C's SOLD
  plank (THE PHONES) are the two sell-offs; 2F's tally stick waits for its second notch; (g) 1A's two booms: 5B drew the price split
  again at 1A's exact size and pitch.
- New sound-cue kinds from stage-3 items: Conveyor / MonthStrip / Gauge / People / VBars "tick", TimeAxis / Device "pop" (plus the
  existing "spray", "splash", "slide", "plank", "pencil", "logs", "blip"). Good fits: a soft belt rattle under 4A only (the conveyor
  runs from 4A's arrival), gauge ticks, quiet wooden knocks for the people counts; still no music swell on IV, nothing mocking, and
  5D (Chennai) and 5E (Microsoft's cuts) should stay quiet.
- Speed: probes about 7 s a sheet; the drafts ran at about 2 frames/s a worker (see `scratchpad/L033/s3/draft_ch0*.log`).

### Unsure (stage 3)

- **The myth plank** (4B) shows the claim the voice reads ('NOKIA IGNORED / TOUCH SCREENS', struck through): the brief asked for it;
  it is split over two strings, so rule 5's checker passes, but the viewer reads the claim while hearing it (it is the thing being
  checked). Same habit as stage 2 (split strings): "UP TO" + "10,000", "UP TO" + "7,800 MORE JOBS".
- **4F is dense**: six panels for 27.6 s and seven lines; it reads at 1080p (every text ≥ 20 px caps, checks clean) but it is the
  busiest raft of the film. The market-value comparison (≈ €102B -> ≈ €10.9B, `F.MV_2012_S`) was left out for space.
- **Figures for job cuts** (4F, 5E) are small generic pictograms lit in dark ink (no violet on people): calm, but stage 4 / the owner
  may prefer bars. Microsoft's 12,500 and 7,800 are shown apart, never as part of the 32,000.
- The memo sentence ends with "..." because facts.py gives "The battle of devices has now become a war of ecosystems" without a
  full stop (the memo sentence continues); the voice reads it as a full sentence (line 52's `text`).
- 4F's job-cut source is NOKIA 20-F 2012 (the research's source for both plans), not "Nokia releases" as the brief put it.
- 4A's 26-month and 4C's ≈ 15-point figures and 4F's −66% are computed (asserted, labelled COMPUTED / EARLIER); "≈ 1½ YEARS LATE"
  is INSEAD's "one and a half years late" re-worded (rule 5: line 49 says "a year and a half late").
- The SOLD plank (5C) slides into the river on "kept" and is out of frame by the glide (the raft's right end is the frame edge).
- Station keys follow stages 1-2 (arrival L + 0.45): where a line's first words carry the hit (4F's "February", 5A's "August"), the
  figure lands while the camera is still finishing its glide.

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Reach, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I The mill on the rapids | `chapters/ch01.py` | 1-21 | 0.40 | 95.52 | 95.1 s | 293 | reach 1 (y 0), right | BUILT (stage 1) |
| 2 II Sell the past | `chapters/ch02.py` | 22-31 | 98.32 | 147.07 | 48.8 s | 146 | reach 2 (y 4,200), left | BUILT (stage 2) |
| 3 III Four in ten | `chapters/ch03.py` | 32-44 | 149.87 | 206.24 | 56.4 s | 178 | reach 3 (y 8,400), right | BUILT (stage 2) |
| 4 IV The fall | `chapters/ch04.py` | 45-65 | 209.04 | 306.48 | 97.4 s | 296 | reach 4 (y 12,600), left | BUILT (stage 3) |
| 5 V The sale | `chapters/ch05.py` | 66-76 | 309.28 | 366.38 | 57.1 s | 181 | reach 5 (y 16,800), right | BUILT (stage 3) |
| 6 VI What was left | `chapters/ch06.py` | 77-98 | 369.18 | 467.77 | 98.6 s | 297 | reach 6 (y 21,000), left | BUILT (stage 4) |
| Finale | `chapters/finale.py` | 99-100 | 471.37 | 478.25 | 6.9 s + 8.72 s tail (end 486.97) | 27 | U6, then the lift-off to the whole river | BUILT (stage 4) |

Total 486.968 s (8:07.0), 1418 spoken words, 100 lines; end screen 470.968-486.968
lines 22-44: 324 words, 107.9 s
lines 45-76: 477 words, 157.3 s
lines 77-98: 297 words, 98.6 s

Pauses between chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`. **End screen**: the last
16 s are 470.968-486.968 (`meta.json` `end_screen`), from `L(99) − 0.4`; line 98 ends at 467.77 and its 3.6 s gap is the
lift-off.

## What stages 2-4 must know

- Keys: first `L(first) + 0.45 .. 0.55`, last `E(last) − 0.15`; arrive on a station about 0.45 s after its first line
  starts; the glide between two stations is 5,400 px (about 1.0-1.3 s: the open water between the rafts, flow streaks,
  drifting logs and the banks slide past); holds drift zoom × 1.0 -> 1.02 and 4-14 px, the light (`light=`) walking to each
  line's hero, `strength` 0.20-0.26. Push-ins on a page: zoom 1.2-1.4, aimed so every text is wholly in or out.
- **Rows go DOWN** (y = (ch − 1) × 4200). **Even chapters travel LEFT** (station A at x = 27,000; the arrow out points left);
  odd ones right. The J board sits 5,400 px from station A: station A is not in the J hold, so it may be laid out at
  `L(first) − 0.6`.
- **No station may arrive half-empty**: ch1 lays every station out on arrival (faint `LitTxt`, pale planks and tags,
  `Land(..., spin_from=...)` "????" figures, ghost logs) and lights things on their words. **A label that carries a figure
  is never laid out readable before its word** (`Land` with `spin_from`, or a `Plank` sub, which stays hidden until lit).
- Lines are quick (Chatterbox reads about 3 words a second): most stations have 8-16 s.
- **One scale per comparison; the log is the unit; say the unit on every station that counts with logs** (`items.LogBoom`).
  Facts land at once (`add(ctx.Land(...))`), never roll. **Violet = the key figure / the marks; nothing else is coloured.**
- **Callbacks set up in ch1**: (a) **1B's OPEN QUESTION A** ("IF THEY SAW IT COMING, WHY COULDN'T THEY STOP IT? · ANSWERED IN
  CHAPTER IV", ring A) -> **4E pays it off** (lines 54-58: fear, short-term targets; "the researchers argue it was not
  blindness, not complacency, and not weaker technology"): re-draw ring A (`Ring` r 66, violet, the letter in `sten`)
  beside the study's findings; (b) **1B's OPEN QUESTION B** ("WHY DOES APPLE PAY NOKIA TODAY?", ring B) -> **6C pays it
  off** (lines 82-83: 250+ licensees including Apple; the 2011 settlement, amounts not public); (c) **1F's network**
  ("REMEMBER THIS NETWORK · CHAPTER VI", `items.NetSketch`) -> **6A** (line 77: "Remember the network behind that first GSM
  call?"): draw the same NetSketch again and mark it KEPT; (d) **1A's two booms** (2007 profit 75.84 logs vs 2013 price
  37.9 + 16.5 logs, ONE LOG = €100 MILLION) -> 3E (the profit, small), 5B (the price split, the same logs), the finale
  (line 99: they light again); (e) **1E's five businesses** -> 2B (the nine businesses sold: planks sprayed SOLD and pushed
  into the water); (f) **1C's six plank tags** = the J boards' titles (`F.CHAPTERS`); (g) **"The Penny"** (line 35) -> the
  finale (small, at the edge); (h) line 31 "One day, it would have to do that again." -> line 87 "Twice."
- **The rapids** are drawn by the board on row 1 only (x 13,300-19,100). Rows 2-6 are calm water; a stage may add
  `scene.BUILDINGS` on its banks (decoration; never a labelled real building it cannot source).
- **Care rules** (top of this file) for lines 47-58 (the fall's explanations), 66-76 (the sale, Chennai, Microsoft) and
  77-98 (Apple, Chennai today, the lessons).
- **Sizes** that read in 16:9 (world px at the station zoom 0.90; Fira Condensed caps 0.69 em, Fira Extra Condensed 0.70,
  Big Shoulders Stencil 0.80, Source Serif 0.67): heads 96-112; labels 100-130; hero figures fig 280-340; years sten
  300-420; notes 80-90 (80 is the floor); page text serif 64-76, page headers 54-62; plank tags 196 high with 112 type;
  planks 230-380 high with 96-128 type.
- **Photos**: `engine.Print(border=0.035, pin=False, sfx=False)` + `items.Pins` (two brass tacks), the credit as a note under
  it (80-84). No logo drawn; companies in plain type. P02 (Jobs) is planned for 3F, P03 (Elop, 2015, Microsoft EVP:
  label it; crop already in photos.json; never a mark over the face) for 4D, P04 (a Lumia on a Microsoft desk) for 5B.
- The RiverBoard is drawn LIVE close up and from one cached image far away (screen scale under about 0.15); the flow
  streaks and drifting logs are live only close up (`RiverBoard._live`).
- Sound (stage 4): items cue their own sounds (`PaintMark` / `Flash` "stamp" = the payoff sprayed, `NumeralLit` "pop",
  `Ticket` "pop", `DocPage` "pencil" for highlights, `Plank` "plank" / "slide", `PhoneRow` "tick", `NetSketch` "blip",
  `LogBoom` "logs", `RiverMini` "tick", `Ping` "pop"). Good fits for this world: running water under everything (a quiet
  river bed, louder at the rapids of 1D), a spray-can hiss for the stencils, wooden knocks for planks and logs, a soft
  radio blip on the network, gulls or wind very far off at the turns; no music swell on the fall; nothing mocking.
- **The end screen**: `meta.json` `end_screen` {start, end, after line 98}; the placeholder finale already parks the whole
  world 6-54 % across, above the captions (the right 40 % is the dark forest edge).

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six rafts over a TO BUILD line), so the film always builds. Copy the shape
of `chapters/ch01.py` (one block per station, A ... F, each ending with its camera keys). `ctx.Land(...)` RETURNS a Num;
wrap it in `add(...)` (ch01 defines a local `Land` that adds).

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) − 0.3, E(last) + 0.4]`. Items may appear up to
   0.8 s before `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there** (the payoff
   stencilled onto the U board at `E + 0.30`, held `E + 0.55 .. E + 1.10`, the bend down to the next J board, held
   `L − 0.45 .. L − 0.10`, its numeral re-painted violet at `L − 0.30`). First key at `L(first) + 0.45 .. 0.55`, last key
   at `E(last) − 0.15`. Chapter 6 ends on its last station at `E(98) − 0.15`; the finale owns everything after.
2. **Own stations only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1780`, `y ± 800`
   of a station's centre (on its raft; type at least 7 % below the frame top, everything else 5 % inside, nothing readable
   below `y + 760`). Do not draw on the J / U boards (scene.py owns them). End the chapter with a violet `Arrow` out of
   station F along `ctx.along(n)` (over the water: `ACCENT_LT`). Stations are upright: never rotate a whole station.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when `facts.py` asserts it: add the assert in a NEW block at the END of facts.py, never inside the
   verbatim MODEL BLOCK or stage 1's FILM BLOCK). **A fact lands at once: `add(ctx.Land(x, y, size, value, t, fmt=lambda
   v: F.SOME_S, spin_from=...))`** or is static / `LitTxt`; never a rolling number.
4. **Honesty labels and care rules** above. Recreations go in `photos.json` `recreations` (add R4, R5 ... for yours).
5. **Show a phrase one way**: never type on screen, word for word, 3+ consecutive words the narrator says (company names
   of 3 words: split them, as 1E does: RUBBER WORKS + sub FINNISH · ...). Check with
   `scratchpad/L033/tools/rule433.py PROJECT first last` and `make_beats.py` (typed vs text).
6. **One accent: VIOLET** (`ACCENT` fills / rings / marks / tags; `ACCENT_DEEP` as type on the pine; `ACCENT_LT` on water
   and land) = the key figure / the marks. `INK` for type on the pine, `MUTE` for notes, `DIMTXT` for unlit labels, `GHOST`
   for unlit things; `CREAM` on water / land. No other colour for meaning.
7. **No station may arrive half-empty**; no empty slot that reads as a missing image. Lay a station out on arrival and light
   things on their words.
8. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New
   reusable items go in `items.py` (add a line to its docstring).

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`; a case-insensitive SUBSTRING of the SPOKEN text: "nineteen", "Shree-perum", "G S M") |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once (returns the Num: add it). Num takes `font=` ("fig" for hero figures, "sten" for years), `spin_rgb=` (DIMTXT on the pine) |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.ulabel(ch)` its U board, `ctx.jlabel(ch)` its J board, `ctx.along(ch)` the flow's direction ((1, 0) odd, (-1, 0) even), `ctx.row_y(ch)`, `ctx.fold_x(ch)` (the bend's centre x) |
| `ctx.frame(t, x, y, w=3600, h=1600, zoom=None, rot=0, strength=0.3, radius=None, light=None)` | camera + light key that frames a block (its centre at 42 % down); returns the zoom; `ctx.fit(w, h)` = 0.90 for a station |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down (push-ins) |
| `ctx.head(text, x, y, t, size=120)`, `ctx.note(text, x, y, t, size=96)` | station header (MUTE, tracked) and source line (pass size 80-90) |
| `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.ACCENT`, `ctx.ACCENT_DEEP`, `ctx.ACCENT_LT`, `ctx.GHOST`, `ctx.DIMTXT`, `ctx.CREAM` | colours (more in items.py) |
| `ctx.F` | `facts.py` |
| `ctx.board`, `ctx.band`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.RiverBoard`; `Veil(ctx.board, x0, y0, x1, y1, t, strength=)` sinks an old raft back), the caption mask, the payoffs (`items.PaintMark`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(98) + 0.1`) |

Items (items.py docstring): `LogBoom` (+ `x_at`, `width`, `marks=[(k0, k1, t)]`), `PhoneRow`, `draw_candybar`, `Plank` (+
`move=`), `NetSketch` (+ `nodes()`), `draw_mast`, `RiverMini`, `DocPage` / `SpeechPage` (+ `line_xy`, `row_y`; `hi=[(line,
t)]`), `Pins`, `Ticket`, `LitTxt`, `Rule`, `Arrow`, `Bracket`, `Ring`, `Loop`, `Ping`, `Check`, `Strike`, `Veil`,
`wrap_words` (font "serif"), `type_out`, `draw_log`, `draw_raft`. Stage 2 added (docstring "Added in stage 2"): `Spray` (+
`plate_from=`, `draw_local`), `SoldPlank` (+ `push_t`, `edge_x`, `dir`, `lane`), `ShareRow` (+ `steps=[(t, k)]` fractional,
`smart=`), `draw_smartphone`, `TorchPhone`, `LogEnds`, `Tiles` (`style='week'|'crate'`, `.size()`), `ShareLine` (+ `px`, `py`),
`draw_slab`, `TwoShapes` (+ `xs()`), `Tally` (+ `notch_x(k)`), `MastPhone`, `NamePlank`; `LogBoom(faint=)`. Stage 3 added
(docstring "Added in stage 3"): `Conveyor`, `MonthStrip` (+ `cell_xy`), `TimeAxis` (+ `px`), `draw_penslab`, `Device`, `Gauge` (+
`py`), `FallRow`, `People` (+ `move=`), `VBars`; `SpeechPage` / `DocPage` take `None` lines (grey rows inside the set block).

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L033_nokia/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L033_nokia/probe_ch.py 2 --extra 101.5,104    # add in-between moments
python3 films/L033_nokia/probe_ch.py 0 --times 95.2,96.0 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L033_nokia/probe_ch.py 7                      # the finale (lines 99-100 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L033_nokia --t0 95 --t1 200 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
```
Scratch tools (stage 1; they may be gone with the machine): `/tmp/claude-0/s/304593061043/scratchpad/L033/tools/`:
`checks33.py PROJECT T0 T1 [step] [maxspeed]` (every text at the camera's holds: EDGE 5 % / 7 %, LOW under 74 %, SMALL
under 20 px caps at 1080p with L033's cap heights, OVER overlaps), `rule433.py PROJECT first last` (show a phrase one way),
`strips.py PROJECT OUT t0:t1[:n] ...`, `view33.py PROJECT OUT t:x:y:zoom ...` (a FORCED camera: look at the board
anywhere), `frames.py VIDEO OUT t,t,...`, `medium_check.py PROJECT [ids]` (Whisper medium.en, beam 5), `make_meta33.py`
(writes meta.json from facts.py and the timing and measures the description as `pipeline/upload.py` builds it),
`heroes33.py` (hero / typed of every line; asserts text / spoken / gap unchanged), `notes33.py` (fact_notes), `chtable33.py`
(the chapter table), `set_tail33.py` (the tail for an exact 16 s end screen), `make_est33.py` (a scratch copy with an
estimated timing; probe it with `L033_PROJECT=...`), `splice33.py ID [offset]` (re-voice one line and splice it into its
take; tts-venv python), `name_test33.py` + `scratchpad/L033/names.txt` (the pronunciation test), `make_script33.py`
(wrote script.json's text / spoken / gap: do NOT re-run, the voice is frozen), `assemble_facts33.py` (built facts.py from
the research file + `scratchpad/L033/facts/header.txt` + `film_block.py`: do NOT re-run; later blocks are appended by hand),
`make_scene33.py` (wrote scene.py from L032's scaffold: do NOT re-run). Stage 2 added: `still33.py PROJECT OUT t [crop]` (one
1080p still, optionally cropped), `sheet33.py PROJECT OUT t,t,... [cols]` (1080p frames on 960 x 540 tiles with the 74 % line),
`frames_exact33.py VIDEO OUT T0 t,t,...` (draft frames picked by frame number: exact), `heroes_s2_33.py` (hero / typed of lines
22-44; asserts text / spoken / gap unchanged), `drafts_s2.sh` (the two 720p drafts, run detached), `facts/stage2_block_s2.py`
(the source of facts.py's stage-2 block: already appended, do NOT append again). Stage 3 added: `heroes_s3_33.py` (hero / typed
of lines 45-76; asserts id / text / spoken / gap unchanged), `drafts_s3.sh` (the two 720p drafts, run detached), `measure33.py`
(string widths in world px: `size|font|track|text` lines on stdin), `facts/stage3_block_s3.py` (the source of facts.py's stage-3
block: already appended, do NOT append again); stage 3's scratch: `scratchpad/L033/s3/` (logs, stills, the pre-stage-3 copies of
facts.py, items.py and script.json). All copied to `tools/long_film/L033/`.

## Known quirks and traps

- `cond` = Fira Sans Condensed SemiBold: caps 0.69 em; has € ≈ · × → − – ₹. `fig` = Fira Sans Extra Condensed ExtraBold.
  `sten` = Big Shoulders Stencil Display ExtraBold (caps 0.80; its "I" is a plain bar: J1's numeral). `serif` = Source Serif
  4. The engine resolves custom roles from `fonts/<role>.ttf`.
- make_beats' chronology lint reads ANY 4-digit 1000-2099 number in `text` as a year (the model name 1100 included): years
  that would step back are on screen only.
- `kit.Num` with `spin_from` shows "?" per digit and keeps letters ("? JUL ????"): good for dates.
- The planks' `sub` stays hidden until the plank is lit (so a FOUNDED year is not readable early).
- `Plank.texts_for_check` reports the plank's final position (after `move`).
- The raft deck's board seams run along x every ≈ 325 world px: they pass under type; keep big figures off a seam if a
  still shows it cutting a letter.
- Kit `Txt` takes no `sfx=`. `kit.Tag(text, x, y, size, t_in, rgb=ACCENT, text_rgb=...)`: (x, y) = TOP centre (ch01's
  `tag()` helper places it by its top-left).
- facts.py: later blocks never redefine a MODEL BLOCK name; formatters are `eur_b`, `eur_bs`, `eur_m`, `usd_b`, `num`.
- A render worker re-loads scene.py, the chapters, items.py and facts.py for every chunk: never leave a half-written file
  in the film folder while a render runs (work in a scratch copy: `L033_PROJECT=<dir>` for probe_ch.py; the scratch copy
  needs `scratchpad/L033/_kit` -> `films/_kit` (a symlink), as `make_est33.py`'s copy has).
- Openverse, the Wikimedia Commons API and upload.wikimedia.org answered 429 and Flickr's image host 403 on 29 Dec 2026:
  no new photos in stage 1 (one try each; nothing downloaded into the repo). Stage 2's one Commons API request: 429 again.
- (stage 2) `items.Spray.draw_local` draws at (0, 0) of the caller's transform: translate / rotate to the spray's own x, y, rot
  first (SoldPlank does). `SoldPlank.texts_for_check` reports the plank where it lay on the raft (checks ignore the drift).
  `Tiles.t_of(i)` gives each tile's fill time. `ShareLine` plots a year's point at yr + 0.5 (its ticks too); a quarter such as
  Q4 2007 is passed as 2007.85. facts.py's `_in_doc(phrase)` checks a quote against the research docstring with whitespace
  normalised. `frames.py`'s ffmpeg `-ss` seek is fine but the tiles are small: check doubtful moments with `still33.py`.
- (stage 3) Marks (`Loop`, `Ring`) have z 20: on a page (`DocPage` z 30) pass `z=40` or they hide under it. `SoldPlank(...,
  spray=None, push_t=None)` is a plank whose text sits in its upper half (5A pairs it with a sprayed one); `spray="BOUGHT"` works.
  `People` figures are laid out pale (`pale=0.75`, a darker tan) and lit dark; counts may be fractional (12.5). make_beats' typed
  lint splits phrases on commas, so "UP TO 10,000" reads as "UP TO 10" (spoken in the caption text): keep "UP TO" a separate
  string. Fira Sans Condensed caps run about 0.6 em a character with tracking: measure (`measure33.py`) before setting a long note
  in a narrow panel; 80 is the notes' floor, 66 the pages' floor (serif 68 for page text: its caps are 0.67 em).

- (stage 4) facts.py: a later block can silently RE-BIND an earlier name: stage 3's 4F `PRICE_SRC` replaced stage 1's
  (1A's price source) and 1A showed the share-price source for two stages. Scan for names bound twice before adding a block
  (stage 4 found no other).
- (stage 4) A long sound bed (the water) under every word defeats the stock `Bed.render` peak normalisation in the word guard
  (turning cues down and re-normalising gives the same levels back): `make_sfx.py` fixes ONE scale for the guard and the
  render, lays the bed in 12 s segments (so one segment can be turned down) and floors the beds (a hole would be heard).
- (stage 4) The skill's caption chunker can split a figure from its unit ("€19.9" / "billion, ..."): `burn_captions_end.py`
  patches `captions.chunks_for`; make the SRT through it too (`--srt-only`).
- (stage 4) `kit.Num` with `spin_from` keeps letters: "2ND" would show "?ND"; ordinals use LitTxt, figures Land.

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the
      voice (built, checked with small.en and medium.en on all 100 lines, line 99 re-voiced alone, FROZEN), meta.json
      (description measured: 1,957 / 3,489 bytes), photos.json + assets (4 reused: P01-P04), credits.md (draft),
      LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py), chapter 1 built, probed, checked, stripped, 720p draft with
      its frames sheet.
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json`
      and `fonts/` with the film (the owner's job: this stage does not commit or push).
- [x] Stage 2 (29 Dec 2026): chapters II-III (`chapters/ch02.py`, `ch03.py`), hero / typed of lines 22-44 (make_beats 0
      warnings), the stage-2 facts block (all asserts pass), recreations R4-R6, new items, the 1->2, 2->3, 3->4 turns stripped
      (`out/strips_ch02_03.jpg`), `out/contact_ch02.jpg` / `contact_ch03.jpg`, 720p drafts `out/draft_ch02.mp4` /
      `draft_ch03.mp4` with frame sheets, checks33 0 findings, rule433 clean but for the documents. No new photos (429).
- [x] Stage 3 (29 Dec 2026): chapters IV-V (`ch04.py`, `ch05.py`): OPEN QUESTION A answered (4E), the memo (4D) and the study
      (4E) pages, Chennai (5D) with care, Microsoft's figures attributed (5E); hero / typed of lines 45-76 (make_beats 0 warnings);
      the stage-3 facts block (all asserts pass); recreations R7-R10; new items; the 3->4, 4->5, 5->6 turns stripped;
      `out/contact_ch04.jpg` / `contact_ch05.jpg`; 720p drafts `out/draft_ch04.mp4` / `draft_ch05.mp4` with frame sheets; checks33 0
      findings; rule433 clean but for the documents.
- [x] Stage 4 (29 Dec 2026): chapter VI (`ch06.py`: OPEN QUESTION B answered, 1F's network kept, the lessons and their
      limits), the finale and end screen (`chapters/finale.py`; the right 40 % measured empty for the last 16 s), continuity
      (1A's price source and 4F's labels fixed; checks33 0 findings, rule433 only the quotes on their pages, make_beats 0
      warnings), sound (219 synthesised effects, IV / 5D / 5E thinned; a score made in code, level under 51-58 and 71-75,
      resolving on the last word), the mix (-15.0 LUFS, -1.5 dBTP; 0 words under 8 dB), Whisper on the mix (no word masked),
      the full 1080p render (82 min, two runs) with captions and its review, the thumbnail (the hook frame at 22.75 s),
      `credits.md`, the pipeline files (`tools/film_spec.py`).

