# L035_infosys: build state (read this first, then LAYOUT.md)

STATE: FINISHED (stage 4, 29 Dec 2026): chapters I-VI and the finale built, sound and score mixed, the full 1080p render
reviewed, thumbnail chosen, upload files written. Nothing is uploaded, scheduled, committed or pushed (the owner's job).

Long cinematic film, 1920x1080, **7:04.4 (424.383 s)**, 99 lines, **1,252 spoken words** (by `split()`; 1,290 counting
hyphenated parts), 6 takes (= the 6 chapters; lines 98-99, the finale, are
inside take 6). **"How Infosys Started With ₹10,000, and Who Got Rich"** (50 characters). Airs **Mon 25 Jan 2027, 23:30
IST** (= 2027-01-25T18:00:00Z). A NEW topic, pillar **founder**, currency INR (lakh / crore), India audience first. Facts
ONLY from the verified research of 29 Dec 2026 (`pipeline/specs/L035_infosys_research.py`,
`pipeline/specs/L035_infosys_sources.md`): no new research. Related films (looks NOT reused; nothing re-explained): L032
(Dhirubhai: its CARE habits, not its look), L034 (how shares, IPOs and demat work: not re-explained), 151 (Sensex), 098
(Amul), 088 (Tata Nano), Shorts 054 / 107 (Murthy: their desk look and the 70-hour / "wrongly idealistic" lines NOT used).
Built in 4 stages by separate agents: stage 1 (this) facts, script, voice, metadata, photos, the look, layout, scaffold
and chapter 1; stage 2 chapters II-III; stage 3 chapters IV-V; stage 4 chapter VI, the finale, continuity, sound, the full
render, thumbnail and pipeline files. Nothing is uploaded, scheduled, committed or pushed.

## CARE RULES (every stage, every frame; from the research file's CARE section and the brief)

- **Living people** (the seven founders, Sudha Murty, every executive): Infosys roles, dates and their OWN published words
  only, attributed and dated. No praise adjectives ("visionary", "legend", "father of Indian IT"); nothing about
  character, wealth or family beyond the record (Sudha Murty appears only through her own 2024 account of the ₹10,000;
  "her husband" is in that account). **No portraits**: the founders are seven identical paper-doll figures (`items.Dolls`,
  `items.Chain`) and their names. If a later stage uses a credited photo of a living person: never with a number or a mark
  over the face.
- **No politics**: later public roles of anyone named are not mentioned (only Infosys roles). 1991 is "the 1991 economic
  reforms" / "the liberalisation that began then": no ministers, parties or governments credited; no government photos.
- **The ₹10,000**: "Sudha Murty gave ₹10,000 from the ₹10,250 she had (her account, 2024)", from her savings; never "a
  loan", never "a gift", never that the ₹10,000 itself became the company (line 16 says "a start, not a fortune"). The
  "US$250" of Infosys's own page conflicts and is dropped (LEFT_OUT). "≈ $1,100 at the time" is COMPUTED (FRED, Jul 1981).
- **The 1993 IPO**: two accounts, each attributed, NEVER merged: Business Today (9 Jan 2011): "almost bombed", "too high
  for an obscure company", "scraped through after ... Morgan Stanley picked up 13 per cent" (lines 41-43); Forbes India (2
  Feb 2015, Nemish Shah's account): undersubscribed, Enam (the bank that took it public) had to convince investors (line
  44). The issue size is Infosys's own "$4.4 million" (1999 prospectus); ≈ ₹13.2 crore is COMPUTED (FRED, Feb 1993). The
  ₹145 opening price is second-hand: not used.
- **The 100 IPO shares -> ≈ ₹11.2 crore** (lines 85-89) is COMPUTED, price only (no dividends, buybacks, taxes or costs),
  uses a second-hand 1994 bonus (Infosys FAQ, corroborated by BT 2011) and is SURVIVORSHIP: in the SAME station show the
  fall from $100 billion (24 Aug 2021) to ≈ $47.4 billion (28 Dec 2026), the ≈ 35% fall of 2026, MOST COMPANIES THAT LISTED
  THAT YEAR DID NOT DO THIS and PAST RETURNS DO NOT PREDICT FUTURE RETURNS. All ₹ multiples are NOMINAL (label NOT ADJUSTED
  FOR INFLATION where a multiple is shown).
- **No advice, no endorsement**: no advice to buy, sell or hold Infosys or any security; never "should have bought", no
  price target, no view on the shares today. On screen: FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT AFFILIATED WITH
  INFOSYS (`F.DISCLAIMER`; the legend card carries it; chapter VI and the finale must show it). Infosys, Nasdaq, NYSE,
  Morgan Stanley, Business Today, Forbes India in PLAIN TYPE only; no logo drawn as artwork; credited photos showing
  signage are fine.
- **Nasdaq wording** exactly as the 20-F: "the first India-registered company to be listed on a stock exchange in the
  United States" (line 69 speaks it; never "the first Indian company on Nasdaq"). **Governance wording**: "one of the
  first" for US accounting (fiscal 1995) and quarterly audited results (fiscal 1998); never "the first", "the most
  ethical", "clean".
- **The 2017 dispute is LEFT OUT** (the film never claims Infosys was flawless; the 2021 -> 2026 fall carries "big
  companies stumble too"). If a later stage adds it: one plain dated sentence from Infosys's notices (18 and 24 Aug 2017),
  no names of who blamed whom, no pay figures, no commentary (it would need a re-voice: do not).
- **No hero worship**: many hands (the founders, the employees, bankers, clients, the reforms, timing). The founders'
  choice to stay out of the stock plans is a fact from the annual report, not sainthood.
- **Units**: ₹ with lakh / crore first; US$ only where the research gives the figure or a conversion (with its rate and
  date). "Employees" (3,28,594) vs "IT professionals" (about 480 in FY1994): label them. Offers are not hires.

## Honesty rules (dates that will not go stale before air)

- **"Today" figures are always dated**: the main ones are the FULL YEAR TO MARCH 2026 (FY2025-26: revenue ₹1,78,650 crore
  / $20,158M, profit ₹29,474 crore, 3,28,594 employees: `F.FY26_LABEL`); the quarter to Sep 2026 only with QUARTER TO SEP
  2026 (`F.SRC_Q2`); the market value only with AS OF 28 DEC 2026 · COMPUTED FROM THE NSE CLOSE AND THE SHARE COUNT
  (`F.SRC_MCAP`). Never "latest", "now worth" or "today's market value" without the date, in the voice or on screen.
  Infosys's Q3 FY2026-27 will probably be out before 25 Jan: every figure stays dated, so nothing goes stale. Line 82 says
  "this financial year" (= FY2026-27, current at air).
- 1A's WHILE YOU WATCH counter steps in whole ₹10,000 at the FY2025-26 average (`F.watch_rs`): every value it shows is n
  x ₹10,000, never an in-between value; labelled AT THE FY2025-26 AVERAGE.
- **Facts land at once** (`ctx.Land` with `spin_from` = "?" until the word; or `LitTxt` laid out pale / hidden): no
  rolling fact number; a label that carries a figure is never readable before its word (`Flap` fronts stay hidden until
  lit; `LitTxt(dim_rgb=PAPER)` is invisible until lit).
- **Chronology lint** (make_beats reads any 4-digit 1000-2099 number in a line's `text` as a year): after take 1 the years
  in `text` are 1983, 1987, 1990, 1991 | 1991, 1993, 1993 | 1994 | 1994, 1995, 1998, 1999, 2000, 2001, 2004 | 2021, 2026,
  2026. Years that would step back are ON SCREEN ONLY (FY1998 / FY1999 / FY2004 in IV; the 1993 issue and the 1999 campus
  in VI); never put such a year in `text`.
- Quotes only exactly as facts.py gives them (`SUDHA_QUOTES`, `MURTHY_TEN_YEARS`, `MURTHY_LIFEBOAT_EXCERPT`,
  `MURTHY_ADVANCES`, `SHARE_WEALTH_QUOTE`, `FIRST_US_LISTING_WORDS`, `GDM_IN_ITS_WORDS`, `FOUNDERS_EXCLUDED_WORDS`); a
  phrase the voice reads is not also typed as a label (rule 5), except on a printed RECREATION page (the page is the
  document) and name bars (1E's name tags).

## The look (details in LAYOUT.md)

**THE FOLD-OUT.** The story printed and paper-engineered on ONE long CONCERTINA of warm cream cotton card lying unfolded on
graphite-blue WOOL FELT under a warm lamp, seen from straight above: six long rows (one per chapter; rows go DOWN; odd rows
run right, even rows left) turned down at the row ends by diagonal folds; a mountain / valley crease every 5400 px, each
panel tilting a little in the light; each STATION is one PANEL (a hairline printed frame, its code printed small at the top
left); J / U title panels at the row ends (a printed double rule: J = numeral, title, sub, the numeral re-inked coral as
the chapter starts; U = the payoff printed as the chapter ends). Stations are built from **PAPER OBJECTS THAT MOVE AND
CHANGE** (a stopwatch dial with a split-pin hand, a true-scale dot field, a cut-paper telephone with a pull-out month strip,
lift-the-flaps, paper-doll figures, a perforated sheet that tears): cards only for labels and sources. **THE CHAIN** (the
courier, `items.Chain`) is seven paper-doll figures holding hands (the founding team; identical, never portraits) that walks
from panel to panel and round the folds with a coral YEAR tag (1981 so far). ONE accent **CORAL** (a gulmohar flame red);
the unit **ONE DOT = ONE PERSON** (1B: 3,28,594 dots in seven blocks of 46,942, a coral founder dot over each block); type
IBM Plex Sans Condensed + Eczar + Gelasio + IBM Plex Mono + Caveat (all OFL, all with ₹). New for the channel (no film used a
concertina, paper engineering, felt, a dot field of people, paper-doll figures or this coral; not a desk (Short 107), not a
green-bar printout (Short 140), not a wall, not a map, not a cut-away).

## Done (stage 4, 29 Dec 2026): the 5E fix, chapter 6, the finale, continuity, sound and score, the full render and review, thumbnail, upload files

Files stage 4 added or changed (git untouched; the owner commits): `chapters/ch05.py` (5E only), `chapters/ch06.py`,
`chapters/finale.py` (new; it holds `_sound`, the film's whole cue list, built when `render.py --cues` asks for it, after
scene.py has built the chain), `make_sfx.py`, `make_score.py`, `mix_final.py`, `burn_captions_end.py`, `render_final.py` (new;
L034's methods, this film's sounds, score and settings), `sfx_cues.json` / `sfx_cues_final.json`, `audio/score.wav`,
`audio/sfx.wav` (24-bit), `audio/mix_music.wav` (the ducked score stem), `audio/mix.m4a` (derived, rebuilt by the commands
below; `audio/duck_key.wav` is written by every `mix_final.py` run and deleted afterwards), `facts.py` (a **STAGE-4 BLOCK**
above the "later stages" line: the first 1,395 lines are byte-identical to stage 3's; a copy in
`tools/long_film/L035/facts/stage4_block.py`; an AST scan finds no name bound twice in the whole file), `items.py` (a
"stage-4 items" section listed in its docstring: `RankFlags`, `GrowthSlider`, `AreaSquares`, `Stairs`, `LessonCard`,
`CardField`, `PaperGlobe`, `PastCard`, `Halo` (L033 / L034's, coral); one argument added to stage 3's `Ledger`:
`cover_scale=1.0` (the default draws 5B exactly as before); a copy in `tools/long_film/L035/items/stage4_items_s4.py`),
`script.json` (hero / typed of line 75 and lines 79-99 by `tools/long_film/L035/heroes35_s4.py`, which asserts id / text /
spoken / gap_after of all 99 lines unchanged against the voiced copy and nothing else changed), `beats.md` (0 warnings),
`photos.json` (P03 and P04 removed: unused; P01 USED in 6A; recreation R6 added, R5 updated for the 5E fix), `credits.md`
(rewritten from the film), `meta.json` (`thumb_t` 9.25 and the thumbnail note; nothing else), `LAYOUT.md` (5E, VI and the
finale as built), this file. **The voice files are unchanged** (md5 of `audio/takes/*.wav`, `narration.m4a`, `timing.json`,
`words.json`, `overrides.json` equal to `voice_hash.txt`). scene.py and chapters 1-4 untouched. Chapter 6 and the finale
were built in a scratch copy (`scratchpad/L035/s4/dev/L035_infosys`, audio / assets / fonts symlinked) while chapters 1-5
rendered. (The unused P03 / P04 image files are still in `assets/photos/`; they are not in photos.json and not shown.)

### The 5E fix (lines 74-75)
The six paper-doll figures (FOUNDERS ON THE BOARD) implied a headcount the Annual Report 2001 sentence does not give. They
are gone; outside the 99-of-100 grid now stand FOUNDERS ON THE BOARD (on "board"), the report's own sentence on a short
RECREATION slip (header ANNUAL REPORT 2001, footer RECREATION · EXCERPT: "The executive directors who are also founders of
the company have voluntarily excluded themselves …", `F.BRD_SLIP_TEXT`, asserted to open `FOUNDERS_EXCLUDED_WORDS`), its two
lines printing in on "founders" (`PrintPage`), 'voluntarily excluded themselves' lit on "their" (own choice), and FROM THE
1994, 1998 AND 1999 PLANS on "three". Everything else in 5E is as stage 3 built it (the grid, its border, the figures 9,767
OF 9,831, the chain's 2001 tag). Re-probed 5E and the 5E -> 5F move (`scratchpad/L035/s4/strip_5e5f.jpg`); checks35 0 over
300-315 s; rule435 clean (the slip repeats no 3 spoken words); the 5A seven figures (THE CHAIN's motif) untouched.

### What chapter 6 contains (VI · TODAY, lines 79-97; row 6, travelled LEFT; all six panels used)
The module's docstring has every detail; every "today" figure carries its date; facts land on their words ("?" until
spoken; `scratchpad/L035/s4/lands6.jpg`: no in-between value anywhere).
- A (79-81) P01 tipped in with two tacks (INFOSYS, BENGALURU · 2013 / PHOTO: RAJEEV RAJAGOPALAN / CC BY 2.0); MARKET VALUE ·
  24 AUG 2021: **$100 BILLION** on "hundred"; four paper pennants carrying only 1-4, the fourth turning coral on "fourth": THE
  4TH INDIAN COMPANY / BUSINESS TODAY · 24 AUG 2021; FY2025-26 · YEAR TO 31 MAR 2026: **₹1,78,650 CRORE** on "one" (the voice:
  "nearly 1.8 lakh crore"), **$20,158M** on "twenty point" (REVENUE); a paper strip (= revenue) on which a coral slip (=
  profit, to scale: 16.5 %, no % typed) is set down on "Profit": PROFIT **₹29,474 CRORE** on "twenty-nine"; INFOSYS RESULTS FOR
  FY2025-26 · 23 APR 2026. The chain re-tagged 2021 ("twenty-one") and 2026 ("twenty-six").
- B (82-84) REVENUE GROWTH · CONSTANT CURRENCY: a printed scale 0-4 % with a slot (paper engineering): FY2025-26: 3.1 % (its
  printed mark; INFOSYS · 23 APR 2026) on "slowed"; a paper slider pulled along the slot until it covers 1-2 %, coral as it
  lands on "one": **1%–2%** GUIDANCE FOR FY2026-27 / FORECAST OF 23 OCT 2026 · INFOSYS (dated: a newer forecast may exist by
  air); MARKET VALUE · AS OF 28 DEC 2026 (on "twenty-eighth"): **≈ ₹4.43 LAKH CRORE** on "four" / COMPUTED FROM THE NSE CLOSE AND
  THE SHARE COUNT; IN US$ · ONE SCALE: AREA = VALUE: the 2021 square ($100B · 24 AUG 2021) printed on "dollars", the coral 2026
  square (**≈ $47.4B** · 28 DEC 2026; side 0.688 of the other, `F.SQ_SIDE`, asserted < √0.5) dropped onto its corner on "less";
  AT ₹93.50 PER $ / ECB · COMPUTED.
- C (85-89) **OPEN QUESTION B answered, with every caveat in the same panel**: PAST RETURNS ≠ FUTURE RETURNS (a coral tag, from
  arrival); 1D's / 3D's flap B (1993 · THE FIRST PUBLIC ISSUE / 100 SHARES: ₹ ? / OPEN QUESTION B · ANSWERED) lit and ringed on
  "hundred" (ring B as rings A and C); 3D's bundle returns, its string already tied (100 SHARES / ₹9,500 · 1993); a paper
  staircase, one step per bonus or the split (FY94*, '97, '99, '00, '04 (×4: two units), '06, '14, '15, '18; one unit = ×2;
  NOT a share scale), built step by step from "bonus" to "became": **1,02,400 SHARES** on "one lakh" (EACH STEP: A BONUS OR THE
  SPLIT · ×2 ('04: ×4) / *FY1994 BONUS: SECOND-HAND · INFOSYS FAQ); the flap opens on "eleven": **≈ ₹11.2 CRORE** with PRICE
  ONLY · COMPUTED · NOMINAL ₹ / AT THE 28 DEC 2026 CLOSE: ₹1,093.30; A SURVIVOR: ONE OF THE FEW on "survivor's", MOST 1993 ISSUES
  DID NOT on "most" (the research's CARE wording, re-worded so it does not type line 88); MARKET VALUE: $100B · AUG 2021 / → ≈
  $47.4B · 28 DEC 2026 on "fell"; **≈ 35% FALL** on "thirty-five" / 16 JAN → 28 DEC 2026 · NSE CLOSES · COMPUTED.
- D (90-94) 1C's YOU CAN COPY flap returns and opens on "what" (FOUR LESSONS under it); four lesson cards are pulled out from
  under it to a 2 x 2 table whose four places are printed as dashed outlines from arrival, each card lit on its number with a
  small copy of the object that taught it (stage 1's LESSONS repeat 3+ spoken words: re-worded in the STAGE-4 BLOCK): 1
  OWNERSHIP, SHARED (STAFF OPTIONS FROM 1994 / OFFERED TO 99 OF 100 · 2001; 5E's grid, 99 squares turning coral on
  "ownership"), 2 PATIENCE (12 YEARS on "Twelve" / TO THE 1993 ISSUE, 23 YEARS on "Twenty-three" / TO $1 BILLION · FY2004; year
  tabs pulled out; ONE TAB = ONE YEAR), 3 OPEN BOOKS (US GAAP · FROM FY1995 / QUARTERLY AUDITS · FY1998; 5B's ledger in small,
  opening on "open"), 4 A SKILL, SOLD ABROAD (82% OF REVENUE FROM / NORTH AMERICA · FY1999; 4B's disc, its wedge lifting on
  "bigger"); FOR EDUCATION ONLY / NOT FINANCIAL ADVICE at the top right.
- E (95-96) 1C's YOU CAN'T COPY flap opens on "copy" (THE LIMITS under it; ALL ₹ FIGURES NOMINAL); TIMING on "timing": 3A's
  lifebuoy dropped on "reforms" (THE 1991 REFORMS), a GENERIC punched card punched on "Y" (Y2K), a cut-paper globe (no map) on
  "internet" (INTERNET BOOM: 'the internet boom' is spoken, so two words); SURVIVORSHIP on "most": fifty small blank cards turn
  face down one by one, one left lit on "this" (FEW GET THIS FAR; ILLUSTRATION · NOT A COUNT).
- F (97) THE PAST IS NO FORECAST (lit on "Past"); a card printed with a thumbnail of the fold-out (1981–2026 · PRINTED) beside
  the next card, face down (NEXT), which turns over on "future" to show only '?'; NOT A RECOMMENDATION stamped on "not";
  F.DISCLAIMER (FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT AFFILIATED WITH INFOSYS) and ALL ₹ FIGURES NOMINAL from arrival;
  the coral arrow out LEFT at E(97) − 0.05; Veil 0.30; last key E(97) − 0.15. (The brief had lines 95-97 on 6E; line 97 got its
  own panel so no panel of the far view is empty: the six rows all full.)

### The finale (`chapters/finale.py`)
- The turn onto U6 at `ctx.t_final` = E(97) + 0.1 (stage 1's PAYOFF[6]: STOP VI · TODAY / SHARE IT · BE PATIENT · OPEN THE BOOKS
  / THE TIMING CAN'T BE COPIED), held E + 0.55 .. E + 1.10 (zoom 0.62-0.63); the chain walks off 6F's dock past U6 along the
  card's top margin, as in every turn.
- The lift-off 406.28 -> 408.33 (= L(98) − 0.45): ONE zoom about a fixed point (16 keys, smoothstep in log zoom) to the whole
  fold-out at `ctx.Z_END`, centred at `ctx.END_AT` (6-54 % across); every station's small type fades from t_go + 0.25 (Txt / Num
  / Tag / PaintMark get a t_out, other items lose their type through `items.type_out`; the chain's year tag goes too; U6's own
  payoff stays to t_go + 0.7 so it reads whole). In the far view the six rows read as one story: I-VI in their J numerals, 1981
  at the top left (the stopwatch, the dots, Pune), the founders' figures, the issue, the model's bars, the shares, today at the
  bottom.
- Line 98: 1A's stopwatch and ₹10,000 glow coral on "Ten" (`Halo` with a wash), 1F's forty coral squares on "savings"; above the
  fold-out **1981 · ₹10,000** (coral, 30 px caps) and **HER SAVINGS · HER ACCOUNT, 2024** (24 px caps; not "from her savings":
  rule 5), a thin coral leader to 1A.
- Line 99: 5D's staff dots and 5E's grid glow on "shared"; 1B's 3,28,594 dots on "people", where THE CHAIN, at the end of the
  strip, is joined by seven more identical figures (`ctx.chain_counts` 7 -> 14) and glows; under the fold-out **≈ 270 STAFF
  DOLLAR MILLIONAIRES · APR 2000** (coral, 26 px caps) on "built".
- From L(98) + 0.1 the closing rows `F.CLOSE_ROWS` (= F.DISCLAIMER on two rows, 26 px caps) at 6.2 % across, 69 % / 72.5 % down.
  Everything is left of 54 % (asserted). End captions centred under the fold-out at 30 % (`burn_captions_end.py`).
- **End screen measured** (`endcheck35.py`, the right 40 %, full height, every 0.5 s from 408.382 s on `out/final.mp4`): only
  the dark beyond the felt: the largest local edge 7.1 luminance levels (grain; type gives 100+), mean luminance 15.6.

### Continuity pass
- Read on the render (`out/review_sheet24.jpg`, `review_stations.jpg`, `review_turns.jpg`): THE CHAIN's tags run 1981 -> 1983
  -> 1990 -> 1991 -> 1993 -> 1994 -> 1999 -> 2000 -> 2001 -> 2004 -> 2021 -> 2026; rings A (2E), C (5D) and B (6C) are answered
  the same way (the flap card again, ring, OPEN QUESTION · ANSWERED, `open_to` 0.62 pi); 1C's two COPY flaps return in 6D / 6E
  as the same drawing (letter '?', OPENED AT STOP VI); 3D's bundle, 5E's grid, 5B's ledger, 4B's disc, 3A's lifebuoy and 4D's
  punched card return as the same drawings; every turn (payoff printed, numeral re-inked, the fold) is clean, the 5 -> 6 turn
  and the J6 -> 6A glide included.
- facts.py: no name bound twice; the earlier blocks untouched. Nothing in chapters 1-4 needed a change; ch05 changed in 5E only.

### Sound
- Effects (`finale._sound` builds the cue list from the items' own cues re-voiced by item class, plus placed cues;
  `make_sfx.py` synthesises the paper world's sounds and writes `audio/sfx.wav` (24-bit PCM) and `sfx_cues_final.json`): **240
  cues** after the guard (18 turned down, 2 left out): room 43 (a quiet office: a far ceiling fan's slow swish, a low hum and a
  little far-off typing now and then, all under 1.5 kHz, 12 s segments every 10 s), shuffle 52 (THE CHAIN's paper figures
  walking), card 31, paper 22, pencil 13 (a page's first highlight only), air 12 (glides with no walk under them; the lift-off),
  clocktick 9 (a soft wooden tick under 1A's stopwatch, one a second, as its hand turns), block 7 (wooden blocks: 3B's blocks,
  the bars, 6C's staircase), punch 7 (a hole-punch clack: 2A's tag, 5C's ticket, the punched cards, thinned), fold 6 (flaps,
  the map, the ledger), press 6 (the U payoffs printed), patter 6, dab 5 (the J numerals), tear 5 (1F, 2B, 5A's tabs), stamp 3
  (rubber stamps), string 3 (3D's bundle, 3E's surveyor's string), leaf 2, thud 2 (the lifebuoys), dial 1 (1C's rotary
  telephone, one whir in the pause after line 3), scissors 1 (4A's cut), seal 1 (2E's wax seal), slider 1 (6B), roll 1 (2A's
  scooter), flips 1 (6E's cards). **No cash register, no coins anywhere** (nothing on the millionaires or the ₹11.2 crore: the
  flap's soft fold is its only sound); lines 82-89 and 95-97 sparse and soft (gains × 0.6, at most one hit every 1.5 s). The
  word guard (L033 / L034's, ONE fixed scale for the guard and the render) at 8 dB in 1-4 kHz.
- Score (`make_score.py`, made in code): **a patient build in A minor at 78 bpm**: a soft muted piano (additive: 8 slightly
  stretched partials, each damped faster the higher it is, a felt-hammer thud, low-passed at 2.4 kHz) plays a slow eighth-note
  ostinato over a warm cello-like drone (band-limited bowed harmonics, a slow late vibrato, a little bow noise, a body
  resonance, low-passed at 1 kHz) on A - F - C - G (i - VI - III - VII); from chapter III a soft low pizzicato pulse on the
  downbeats. Each chapter its own section (from its J numeral to its last word); the turns hold an open fifth on E with a
  pickup E - F# - G# into the next downbeat. The arc: I two notes a bar (the drone carries the hook), II three (the wait), III
  four + pizzicato (the issue), IV six + pizzicato on 1 and 3 + a second cello a fifth up, V all eight (the shares), VI: 6A
  four; **calm and level under lines 82-89 and 95-97** (the drone and one soft note every two bars; the pre-duck held steady
  and `mix_final.py`'s steady sidechain key over both spans); four notes under the lessons; in the finale the pulse stops at
  the lift-off, a slow rising piano phrase, F under line 98, G under the start of 99 and **a warm C major (piano C-E-G-C, both
  cellos, a low C and a pizzicato) on "built" (413.80 s)**, held, 4 dB lower after the voice, faded with the picture.
  Low-passed at 3 kHz (energy above 4 kHz 2.9e-8 of the total); 8 dB pre-duck from 0.35 s before each line; above 650 Hz a
  further 20 dB under every word; soft words 12 dB lower; no note in the 0.45 s before a line. The ducked score stem measures
  **-34.9 LUFS** under the -15 LUFS mix (felt, not followed). Not L025-L034's instruments, keys or tempi.
- Mix (`mix_final.py`: the skill's mix_soundtrack.py imported unedited, limiter at 0.76, the steady duck key over lines 82-89
  and 95-97; L034's settings `--music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03
  --music-level 0.07 --music-eq-dip 4`) -> **-15.0 LUFS integrated, true peak -1.7 dBTP, LRA 2.7, sample peak -1.75 dBFS, flat
  factor 0** (no clipping). Per word (`word_mask35.py`, voice vs score + effects at the bus gain, 1-4 kHz): **0 of 1,252 words
  under 8 dB**, 10 under 10 dB. `tools/noise_scan.py` on `audio/mix.m4a`: **0 / 1697**.
- Whisper medium.en (beam 5) on the final mix, line by line (`mix_check35.py`: soundfile -> numpy -> faster_whisper; lines
  under 0.97 also on the bare voice; `scratchpad/L035/s4/mix_check.json`): **mean 0.975**; every line under 0.97 hears the same
  in the bare voice (stage 1's phonetic list: "Murti", "Nilakani", "Sibalal / Shibuulal", "Kay Dinesh", "Electronic City",
  "license", "liberalization", "startups", number formats; **line 87 "11.2 Quora Rupees" in the mix and in the voice alike**:
  the caption shows "₹11.2 crore" from script.json's text; line 11 hears every name), except two: 37 ("Infosys'" for
  "Infosys's": the apostrophe) and 26 ("a word trip" for "a work trip", stable in four windows): the word "work" keeps 60 dB
  (1-4 kHz) and 33 dB (200-1000 Hz) over score and effects, and **the voice alone through the same mix chain (limiter,
  loudness, AAC) is heard "word trip" too** (`scratchpad/L035/s4/voice_chain.m4a`): the decoder on the processed voice, not
  masking. No word masked.

### Render and review
- `render_final.py` (detached with `nohup setsid`): 29 chunks of 422-445 frames, a fixed cut at frame 9,777 (325.90 s),
  1920x1080, crf 16. **Chapters 1-5 (22 chunks, 0-325.90 s) were rendered first, while chapter 6 was being built** (2,815 s on 3
  workers): nothing of chapter 6 or the finale can change a frame before the 5 -> 6 turn's mid-point (325.96 s; the reasoning is
  in render_final.py's docstring) and it was checked: `camcmp35.py` (camera, focus and the chain identical for frames
  8,800-9,776 with and without chapter 6) and two frames (320.0, 325.8 s) pixel-identical. Then chapter 6 and the finale were
  copied in and the last 7 chunks rendered (614 s); two chunks were re-rendered after the review (c025: 6D's opening, 260 s;
  c027: U6's payoff, 333 s), joined losslessly and muxed with `audio/mix.m4a` -> **`out/final.mp4`: 12,731 frames, 424.37 s
  (7:04.4), 1920x1080, 30 fps, 1.71 GB**. **4,022 s (67 min) of rendering.** The chunks were deleted once the captioned file and
  the upload copy existed (`out/final_chunks.json` keeps the plan; `render_final.py` re-renders a missing chunk).
- Reviewed on the render: `out/review_sheet24.jpg` (24 frames 8.8 ... 415.5 s), `out/review_stations.jpg` (1A at 10.34 s, 1B's
  push-in, 1E, 2E, 3B, 3C, 3D, 4A, 4C, 5A, 5C, 5D, 5E (the fix), 6A-6F, the end screen), `out/review_turns.jpg` (every U payoff
  and J numeral, U6, the lift-off, the end screen), `out/review_captions.jpg` (the burned captions, incl. the end screen).
  **Found and fixed**: (1) 6D looked nearly empty for about a second at the start of line 90 (the lesson cards waited under
  the flap until "take"): the flap now opens on "what", the cards come out from "what" + 0.3 s, and their four places are
  printed as darker dashed outlines from arrival (chunk c025 re-rendered); (2) U6's payoff faded with the other type 0.25 s
  into the lift-off and read whole for only about 0.3 s: it now stays to t_go + 0.7 (chunk c027 re-rendered). The sound cues
  near line 90 moved with (1): cues, effects (guard), mix rebuilt, Whisper and the word check run on that final mix.

- Captions: `burn_captions_end.py` (the skill's highlighter style, imported unedited; chunks that start in the end screen are
  centred under the fold-out at 30 % and kept left of 58 %; a figure is never split from its unit (lakh, crore, billion ...);
  a founder's initials are joined to the name ("N. S. Raghavan" never splits into "N. S." / "Raghavan"); a chunk wider than 88 %
  of the frame is split at the word boundary nearest its middle) -> **`out/final_captions.mp4`** (1.30 GB); `out/captions.srt`
  (229 cues; names and ₹ figures as script.json's text: Infosys, Narayana Murthy, Nandan Nilekani, N. S. Raghavan, S.
  Gopalakrishnan, K. Dinesh, S. D. Shibulal, Ashok Arora, Sudha Murty, Pune, Bengaluru, Bangalore, Nasdaq, Vespa, Y2K, ₹1.8
  lakh crore, ₹29,500 crore, ₹4.4 lakh crore, 1,02,400, ₹11.2 crore; line 87 reads "crore", whatever Whisper hears). A first
  burn showed line 11's names as one chunk wider than the frame ("…OPALAKRISHNAN, K. DINESH, S. D. SHIBULAL AND ASHOK ARO"):
  the width split was added and the captions burned again (`out/review_captions.jpg` is the second burn).
- Audio on `out/final_captions.mp4`: `tools/noise_scan.py` **0 / 1697** windows; -15.0 LUFS, true peak -1.7 dBTP, sample peak
  -1.75 dBFS, flat factor 0 (no clipping); the voice ends at 414.29 s, the C major chord rings at -22 to -24 dB rms, -34 dB at
  422.4 s, -50 dB in the last half second: a clean ending.

### Unsure (stage 4)
- Judged without playback: the effects and the score by measurement only (levels per section, the voice band per word,
  Whisper on the mix). Whether the muted piano reads as a piano with the felt down, the cello-like drone as warm rather than
  buzzy, and the office room tone (a fan, a hum, a little far-off typing, all under 1.5 kHz) as a quiet room rather than hiss,
  is the owner's ear (`make_score.py` instrument mix line; `finale._sound` room gain 0.022).
- **6F**: the brief put lines 95-97 on 6E; line 97 got its own panel (6F: THE PAST IS NO FORECAST, a printed card and a face-down
  '?' card, NOT A RECOMMENDATION, F.DISCLAIMER) so no panel of the far view is empty. It holds about 1.9 s (line 97 is 2.5 s).
- **6A's pennants** carry only the numbers 1-4 (the first three companies are not named, though Business Today names them:
  TCS, Reliance Industries, HDFC Bank); the numbers are visible pale from arrival, the 4th turns coral on "fourth".
- **6A's profit slip** is drawn to scale (29,474 / 1,78,650 = 16.5 % of the strip, `F.fy26_margin`), no percentage typed.
- **6B** shows FY2025-26's growth (3.1 %, constant currency, INF-FY26) beside the 1-2 % forecast on one scale, to show "growth has
  slowed"; the voice gives no FY2025-26 figure. The forecast is dated (FORECAST OF 23 OCT 2026); Infosys's Q3 FY2026-27 release
  will probably be out before 25 Jan 2027 and may revise it.
- **6B's areas**: the two squares compare market value by area (the brief's choice); the 2026 square's side is 69 % of the 2021
  square's, which can look larger than "less than half" at a glance; the labels carry the figures.
- **6C's staircase** is not a share scale (one unit = ×2; the 3:1 bonus is two units); its year labels FY94*, '97 ... mix a
  fiscal year and calendar years (the note says FY1994 and second-hand).
- **The finale's growing chain** (7 -> 14 identical figures on "people") is a picture of "shared itself with the people who built
  it", not a count; it is a few screen pixels wide in the far view, carried by its glow.
- **Line 26** "a work trip" is heard "a word trip" by medium.en in the mix: the voice alone through the same mix chain is heard the
  same way (the decoder, not masking); the caption reads "work trip".
- `output/L035_infosys.mp4` is 859 MB (crf 21 re-encode of the captioned master; L034's was 716 MB: the felt and card grain).

### Added in stage 4
- `chapters/ch06.py`, `chapters/finale.py` (with `_sound`), `make_sfx.py`, `make_score.py`, `mix_final.py`,
  `burn_captions_end.py`, `render_final.py` (`[workers] [upto_s|-] [from_s]`), `sfx_cues.json`, `sfx_cues_final.json`,
  `out/final_chunks.json`, `out/review_*.jpg`, `out/contact_ch06.jpg`, `out/contact_ch07.jpg`, `out/captions.srt`.
- `items.py`: `RankFlags`, `GrowthSlider`, `AreaSquares`, `Stairs`, `LessonCard`, `CardField`, `PaperGlobe`, `PastCard`, `Halo`;
  `Ledger(cover_scale=)`.
- `facts.py` STAGE-4 BLOCK (all asserted against the research docstring, the CARE text or the MODEL BLOCK's constants): 5E
  `BRD_SLIP`, `BRD_SLIP_TEXT`, `BRD_SLIP_HI`, `BRD_SLIP_HEAD`, `BRD_SLIP_FOOT`; `TAG_2021`, `TAG_2026`; 6A `MV21_*`, `RANK_FLAGS`,
  `FY26_HEAD_S`, `FY26_REV_*`, `FY26_USD_EXACT_S`, `FY26_PROFIT_*`, `FY26_SLIP_FRAC`, `FY26_STRIP_S`, `P01_*`; 6B `GROW_*`,
  `GUIDE_LBL_S`, `GUIDE_SRC_S`, `MV26_*`, `SQ_*`; 6C `FLAP_B6`, `FLAP_B6_UNDER_S`, `STAIR_*`, `LOT_CAV_A/B/C`, `SURV_A/B`,
  `DROP_FIG_S`, `DROP_SUB_S`, `DROP_SRC_S`, `FALL21_S`, `PAST6_S`; 6D `COPY_FOOT_S`, `LESSON_HEAD_S`, `LESSONS6`, `L1_SUB`,
  `L2_ROWS`, `L2_UNIT_S`, `L3_SUB`, `L4_SUB`, `L4_FRAC`; 6E-6F `LIMIT_HEAD_S`, `TIMING_S`, `TIMING_ITEMS`, `SURV6_*`,
  `PAST_NEW_S`, `NOT_REC_S`, `PAST_CARD_A/B`, `FUTURE_CARD_S`, `CLOSE_ROWS`; the finale `END_SEED_S`, `END_STAFF_S`.
- Helpers (in `scratchpad/L035/tools/` and `tools/long_film/L035/`, README updated): `heroes35_s4.py`, `times35.py`,
  `camcmp35.py`, `cuekinds35.py`, `endcheck35.py`, `mix_check35.py`, `line_retest35.py`, `vsheet35.py`, `measure_desc35.py`,
  `make_meta35.py` (thumb_t 9.25), `facts/stage4_block.py`, `items/stage4_items_s4.py`.

### Rebuild (stage 4's commands)
```bash
cd /home/user/money-channel
P=films/L035_infosys; S=.claude/skills/cinematic-film/scripts
MIX="--music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4"
python3 $S/render.py --project $P --cues                       # sfx_cues.json (finale._sound builds the list)
python3 $P/make_score.py                                       # audio/score.wav
rm -f $P/audio/sfx.wav                                         # the first mix: voice + score only, for the guard's stem
python3 $P/mix_final.py --project $P $MIX --stems              # audio/mix_music.wav (the ducked score)
python3 $P/make_sfx.py                                         # audio/sfx.wav (+ the word guard -> sfx_cues_final.json)
python3 $P/mix_final.py --project $P $MIX --stems              # audio/mix.m4a (then rm $P/audio/duck_key.wav)
nohup setsid python3 $P/render_final.py 3 > render.log 2>&1 &   # the 29 chunks, resumable; joins + muxes -> out/final.mp4
python3 $P/burn_captions_end.py --project $P --video out/final.mp4 --audio audio/mix.m4a --style highlighter \
    --out out/final_captions.mp4 --workers 3
python3 $P/burn_captions_end.py --project $P --srt-only --out out/captions.srt
python3 tools/film_spec.py $P
```
(`tools/film_build.sh ... final` would drop this film's sounds, the score, the mix's steady duck key, the end-screen caption
placement and the caption fixes, and its `fetch_commons.py credits` would overwrite credits.md.)

### Thumbnail and pipeline
- Long films use no `thumb_cut`; `tools/film_thumb.py` takes a long film's frame as is (it supports only the time, so tighter
  framings were compared as crops). Compared at 540 px wide (`scratchpad/L035/s4/thumb/thumb_cmp540.png`, `cmp2.png`): (a) the
  hook frame on 1A (9.66, 10.15, 10.34 and 9.25 s), (b) 5D's ≈ 270 coral dots (295.5 s pushed in; 298.0 s pulled back), (c)
  tighter crops (1A at 1.25x, 5D at 1.3x). **Chosen: (a) at `thumb_t` 9.25 s**: ₹10,000 (coral, 1981 · SUDHA MURTY · HER
  SAVINGS) and 0.18 s (coral, FY2025-26 · ₹10,000 OF REVENUE, ON AVERAGE, EVERY) are the two biggest things in the frame with the
  paper stopwatch between them: a clear subject and an honest promise (both figures dated and sourced on the frame); every
  figure has been on screen since frame 0 (no "?"), nothing moves but the hand, which at 9.25 s points to three o'clock across
  no label (at 10.34 s it crossed FY2025-26 AVERAGE, and the "fifth" ping's ring was still on the dial at 9.66-10.34 s); the
  counter reads as the counter under its WHILE YOU WATCH · AT THE FY2025-26 AVERAGE label. (b) is unreadable at phone size and
  its attrition figure is still "?.?%"; (c)'s 1A crop cuts 0.18 s. No photo of anyone. meta.json's thumbnail note records it.
- `python3 tools/film_spec.py films/L035_infosys` -> `pipeline/specs/L035_infosys.json`, `output/L035_infosys.mp4` (re-encoded
  crf 21 from the captioned master: 859 MB, 424.37 s, 1920x1080), `output/L035_infosys_thumb.png` (1440 x 810, 1.80 MB < 2 MB:
  film_thumb.py shrank it; looked at full size and at 540 px), `output/L035_infosys_chapters.txt`: **17 chapters, the first at
  0:00, the shortest 11 s** (stage 1's titles, plain and neutral, unchanged): 0:00 Rs 10,000 in 1981 vs every 0.18 s (FY2026) ·
  0:11 7 founders vs 3,28,594 employees · 0:25 Three open questions · 0:42 1981: Pune, seven founders, Rs 10,000 · 1:20 1983:
  Bengaluru, a rented scooter, the US · 1:47 A year for a phone, two for a licence · 2:04 1990: the $1 million offer · 2:22
  1991 and the 1993 share sale · 2:45 It almost bombed: two accounts · 3:23 The Global Delivery Model · 3:41 Revenue, Y2K and
  timing · 4:15 Stock options for nearly everyone · 4:37 1999 Nasdaq; 270 dollar millionaires · 5:11 $1 billion and a bonus for
  staff · 5:27 2021 to 2026: the figures, dated · 5:56 What 100 issue shares became (computed) · 6:18 What you can copy, and what
  you can't.
- The description as `pipeline/upload.py` `build_body(spec, chapters=<chapters.txt>, privacy="private",
  publish_at="2027-01-25T18:00:00Z")` builds it (the 17 chapters, the 2 photo credits with their licence links, the
  recreations line, the AI line, the subscribe line, 4 hashtags; `measure_desc35.py`, `scratchpad/L035/s4/description_final.txt`):
  **3,787 bytes** (under the 4,700 asked; meta.json's description unchanged); the localized descriptions 4,211-4,669 bytes (hi the
  longest). It keeps the sources with their dates, the as-of dates and the dated October 2026 forecast, the computed-figures
  note, "All Rs figures are nominal", the past-returns line and "For education only. Not financial advice. Not affiliated with
  Infosys." The research files are untouched.
- Disk: the 720p drafts `out/draft_ch0*.mp4`, the render chunks and the caption burner's parts were deleted; `out/` keeps
  `final.mp4` (1.71 GB), `final_captions.mp4` (1.30 GB), `captions.srt`, the contact sheets and the review sheets.

### Checked (stage 4; final code, final timing)
- `checks35.py films/L035_infosys 300 424.3 0.1`: **0 findings** (the 5E fix, the 5 -> 6 turn, chapter 6, the turn onto U6, the
  lift-off, the end screen). `rule435.py films/L035_infosys 1 99`: only the accepted exceptions (line 11's name tags; the
  RECREATION pages of lines 27, 28, 36, 37, 42, 50, 63, 66, 69, 76, 77); nothing from chapter 6 or the finale. `make_beats.py`:
  **0 warnings**. `python3 films/L035_infosys/facts.py`: every assert passes. `tools/noise_scan.py
  films/L035_infosys/out/final_captions.mp4`: **0 / 1697**.
- `out/contact_ch06.jpg` (20 stills) and `out/contact_ch07.jpg` (the finale, 10 stills) from the final code;
  `scratchpad/L035/s4/lands6.jpg` (every figure of chapter 6 before / after its word: "?" then the figure, never an in-between
  value); `scratchpad/L035/s4/s6a.jpg`, `s6b.jpg` (1080p sheets of 6A-6F).
- Fixed on the way (dev probes, before chapter 6 rendered): 5E's FOUNDERS ON THE BOARD overlapped 5E's source line (moved
  down); 6A's pennants and their note collided with $100 BILLION and the FY header (the pennants moved beside THE 4TH INDIAN
  COMPANY, the note dropped); 6A's photo credit ran into the source line (photo narrower, credit on two rows); 6B's source note
  sat on FY2025-26: 3.1 % and the forecast's source ran into the 2026 square (both moved); 6C's bundle labels overlapped its
  certificate and the 1,02,400 label (the bundle widened to fit its print, labels below it, the figure split into 1,02,400 /
  SHARES), a step note ran to the frame edge (moved left), the year labels FY94* / '97 touched (steps 180 wide); 6D's card 3
  sub ran under the small ledger (re-worded) and the ledger's cover label was wider than the small ledger (`cover_scale`);
  the finale's 1981 · ₹10,000 row sat in the top 7 % (moved down) and the chain's year tag showed as a 1-px speck in the far
  view (it goes with the type); labels carrying a figure (THE 4TH INDIAN COMPANY, the bundle's ₹9,500, 6C's $100B -> ≈ $47.4B)
  are now invisible until their words.

## Done (stage 1, 29 Dec 2026)

- `facts.py`: a header (the care rules, the honesty notes, the chronology), the research file's docstring VERBATIM (every
  source tag [INF-F1-1999] [INF-20F-1999] [INF-AR2000] [INF-AR2001] [INF-20F-2004] [INF-20F-2007/2016/2019] [INF-20F]
  [INF-FY26] [INF-Q2FY27] [INF-2017] [CNBC-2017] [BT-SUDHA-2024] [BS-SUDHA-2024] [CW-2006] [KW-2001] [FI-1990-2009]
  [BT-IPO-2011] [FI-ENAM-2015] [BT-ESOP-2024] [BT-100B-2021] [BT-TOP10-2026] [NSE-BHAV] [BS-QUOTE-DEC26] [ECB] [FRED]
  [INF-FAQ] [INF-HIST] [COMMONS] [SECOND-OTHER]), then **lines 181-677 of `pipeline/specs/L035_infosys_research.py` copied
  VERBATIM between the ==== markers: THE MODEL BLOCK** (the dated conversions, the start, the IPO and SHARE_EVENTS with
  `ipo_lot_today()`, the model, sharing and disclosure, the hard moments, today, the derived values, TRUE_SCALE, every
  assert, TITLE_IDEA / TITLE_ALTERNATES, LATEST, TIME_SENSITIVE, LEFT_OUT, CARE, STORY, PHOTOS; checked equal line by line by
  `assemble_facts35.py`). Below it the stage-1 **FILM BLOCK** (all asserted): formatters `grp()` / `inr()` (Indian grouping:
  ₹3,28,594) and `usd()`; dated source labels (`SRC_*`, `NOMINAL`, `COMPUTED`, `RECREATION`, `ILLUSTRATION`, `NOT_ADVICE`,
  `NOT_AFFILIATED`, `DISCLAIMER`, `PAST_RETURNS`, `FY26_LABEL`); the unit (`UNIT_DOT`, `DOT_GROUPS` 7, `DOT_G_N` 46,942,
  `DOT_G_COLS` 91 x `DOT_G_ROWS` 516, 14 empty per block); every on-screen string of chapter 1 (`SEED_S`, `HOOK_*`, `SECS_S`
  0.18 s, `PER_SEC_S` ₹56,650, `FY26_REV_CR_S`, `watch_rs()`, `EMP26_S`, `PER_FOUNDER_S`, `PHONE_*`, `COPY_CARDS`,
  `LOOP_A/B/C`, `MILLIONAIRES_S`, `FOUNDERS_OUT_S`, `ROUTE`, `REG_*`, `NAMES`, `NAMES_NOTE`, `HAD_S`, `GAVE_S`, `SQ_N` 41 /
  `SQ_GAVE` 40 / `SQUARE_RS` 250, `LEFT_S`, `SHARE_S` 97.6%, `UNIT_SQ`, `USD81_S` ≈ $1,100, `NEXT_I`); the voice's figures
  for chapters II-VI asserted now, so later stages only lay them out (`ISSUE_S` ₹95, `PAR_S` / `PREM_S`, `ISSUE_USD` 3,
  `MS_PCT_S` 13%, `IPO_USD_S` / `IPO_RS_S` ≈ ₹13.2 CRORE, `LOT_COST_S` ₹9,500, `LAND_ACRES` 5, `OFFSHORE_S` 68%, `NA99_S`
  82%, `REV94_S` / `REV98_S` / `REV99_S`, `Y2K_PEAK_S` 23.3% / `Y2K_FY00_S` 6.3%, `ESOP_PRICE_S` ₹100, `NASDAQ_PRICE_S` $34
  / `NASDAQ_RAISED_S`, `ATTRITION_S` 9.2%, `OPTIONS_S` 9,767 OF 9,831, `BONUS_S` ≈ $23 MILLION, `MCAP21_S`, `FY26_REV_LK_S`
  ≈ ₹1.79 LAKH CRORE, `FY26_USD_S`, `PROFIT_S`, `GUIDE_S`, `MCAP26_S` ≈ ₹4.43 LAKH CRORE / `MCAP26_USD_S` ≈ $47.4 BILLION,
  `LOT_SHARES_S` 1,02,400 / `LOT_VALUE_S` ≈ ₹11.2 CRORE, `DROP26_S` ≈ 35%, `LESSONS`, `LIMITS` (drafts: stage 4 re-words any
  that repeat 3+ spoken words)); `CHAPTERS` (the J panels), `PAYOFF` (the U panels), `LEGEND`.
  `python3 films/L035_infosys/facts.py` re-runs every assert. (The FILM BLOCK's source is
  `scratchpad/L035/facts/film_block.py`; later stages add their blocks directly at the END of facts.py, above the
  "later stages" line, and never re-run the assembler. Scan for names already bound before adding one.)
- `script.json`: 99 lines in 6 takes (= the 6 chapters; lines 98-99 are the finale, inside take 6), `text` / `spoken` /
  `hero` / `typed` / `gap_after`, and 24 `fact_notes` (no new research, care, a source note per line group with tag, date
  and URL, the arithmetic, the chronology, left out, the pronunciation test). Lint: **0 warnings**; `beats.md` timed.
  Written by `make_script35.py` (text / spoken / gap; do NOT re-run), hero / typed by `heroes35.py` (lines 1-17 = what
  chapter 1 builds, 18-99 = stage 1's PLAN marked "PLAN": refine them), fact_notes by `notes35.py`.
  **Story** (time only moves forward after the hook; each chapter ends on a hand-off): THE HOOK (1-9: ₹10,000 from Sudha
  Murty's savings in 1981 vs ₹10,000 of revenue in under a fifth of a second in the year to March 2026; seven founders vs
  3,28,594 employees; "How did a company that waited a year for a telephone line get this big?"; "what can an ordinary
  person honestly copy?"; **OPEN LOOP A**: "Nine years in, the founders nearly sold the whole thing. For how much?" -> II
  (29-33); **OPEN LOOP B**: "Its first share sale almost bombed. So what happened to someone who bought a hundred shares?"
  -> VI (85-89); **OPEN LOOP C**: "by 2000, about 270 of its employees were dollar millionaires. The founders had kept
  themselves out of the plan that did it." -> V (71-75)) · I THE START (10-17: registered in Pune on 2 July 1981 as Infosys
  Consultants Private Limited; the seven founders named; her ₹10,250, ₹10,000 given to her husband to start the company; "I
  took a little bit of risk" (2024); she assumed she would write it off; about $1,100 at the time: a start, not a fortune;
  "What came next was years of waiting.") · II THE WAIT (18-34: by 1983 in Bengaluru; N. S. Raghavan employee Number One and
  the first chauffeur of an Infosys vehicle, a rented Vespa scooter (Murthy's words); three founders in the US (Nilekani
  marketing to 1987; Dinesh, Shibulal projects about a decade); advances from customers; a year for a telephone, two years
  for a computer licence, about fifteen days for foreign currency; "interminable and frustrating"; "floundering"; 1990, an
  outside investor, $1 million; Forbes India: the others wanted to sell, Murthy offered to buy them out without the money;
  they did not sell; "A year later, the rules changed.") · III THE ISSUE (35-49: the 1991 reforms, "the lifeboat"; Infosys's
  filings still say it benefited from liberalisation; Feb 1993 at ₹95 (₹10 + ₹85), about $3 a share; BT: almost bombed,
  premium too high for an obscure company, scraped through after Morgan Stanley picked up 13%; Forbes India: undersubscribed,
  the bank had to convince investors; about $4.4 million, around ₹13 crore; trading from June 1993; 100 shares cost ₹9,500
  ("Keep them in mind"); about five acres in Electronics City; "What it built there was a way of working.") · IV THE MODEL
  (50-62: the Global Delivery Model; split the project, some at the client's site, most in India at the same time; about
  two thirds of the work it charged clients for done in India; 82% from North America; $9.5M (FY1994) -> $68M -> $121M; about
  480 -> 2,200 IT professionals; Y2K timing: nearly a quarter of revenue, then about 6%: it helped, then faded; "the boldest
  idea ... was about who owned the company") · V THE SHARE (63-78: 1994, one of the first employee stock option plans in
  India; ₹100, below the market, five-year vesting; founders could not join; US accounting from fiscal 1995 and quarterly
  audits from fiscal 1998, one of the first; Nasdaq, March 1999, the 20-F's words; about $70M, never below the $34 offer that
  month; around 270 dollar millionaires by April 2000, "a huge success", turnover 9.2%; 99 of every 100 offered options by
  March 2001; the founders on the board stayed out of all three plans; $1 billion in the year to March 2004, 23 years after
  the start; a one-time incentive of about $23 million for employees; "here is where it stands") · VI TODAY (79-97: $100
  billion in Aug 2021, the fourth Indian company; FY2025-26 nearly ₹1.8 lakh crore / $20.2 billion; profit about ₹29,500
  crore; growth slowed: 1-2% forecast for this financial year (Oct); 28 Dec 2026 market value about ₹4.4 lakh crore, less than
  half that peak in dollars; the hundred shares -> 1,02,400 shares, about ₹11.2 crore, price alone; a survivor's story; this
  share fell about 35% in 2026; four lessons (share ownership; patience 12 / 23 years; open books build trust; sell a skill
  to a bigger market); the limits (timing: the reforms, Y2K, the internet boom; most start-ups never became anything like
  this); "Past returns do not predict future returns.") · FINALE (98-99: "Ten thousand rupees from her savings, at the start.
  And a company that shared itself with the people who built it.").
  Cut from the researcher's STORY: the 2017 dispute, the campus 1999 -> 2026 multiple and the applicants in the voice (screen
  only if wanted), the IPO money vs market value multiple, the Data Basics client, the Matunga / Jayanagar houses, India
  Today's crorepati counts.
- **Voice: Chatterbox** (see "The voice" below: built, checked, the doubtful lines re-voiced, FROZEN).
- `meta.json`: title **How Infosys Started With ₹10,000, and Who Got Rich** (50 characters; chosen over the researcher's
  "How Infosys Was Built From ₹10,000, and Who Got Rich" because "built from ₹10,000" reads as if the ₹10,000 became the
  company (the brief's warning); "started with" is true (her account), keeps the searchable phrase first ("how infosys
  started"), and "Who Got Rich" is paid off by the stock options (≈ 270 staff dollar millionaires by Apr 2000, founders
  outside the plans) and the computed 100-share line, both with their care labels), description **2,448 bytes before photo
  credits and chapters** (summary with search phrases; notes: every today figure dated, computed figures and their rates,
  the 100-share caveats, nominal ₹, the two IPO accounts, quotes and drawings; 4 short sources with dates; "Past returns do
  not predict future returns ..."; "For education only. Not financial advice. Not affiliated with Infosys."; 5 hashtags); as
  `pipeline/upload.py` `build_body` builds it with the 4 photos and the 17 chapters: **3,995 bytes** (limit 5,000). Tags (16),
  localizations es / pt / hi / id / de / fr (titles 49-59 characters; Hindi in Devanagari with Infosys / Sudha Murty / Nasdaq
  / IPO in Latin script), `sources` (7, with URLs), `disclaimer`, `care`, a thumbnail block (the real thumbnail is the hook
  frame: `thumb_t` = E(2) − 0.2; stage 4 decides and LOOKS at the png: the dial's hand turns, pick a frame where it does not
  cross a label), `pillar` **founder**, `currency` INR, `airs`, YouTube chapters as `{"title", "line"}` (17, the first at
  line 1, the shortest 11 s), `end_screen` {start L(98) − 0.4, end + 16.0, after line 97}. Generator: `make_meta35.py`
  (re-run after any timing change: it also measures the description).
- `photos.json` + `assets/`: 4 credited photos REUSED from `assets/photos/` (graded `natural`; none used in chapter 1):
  **P01** a glass pyramid on an Infosys campus, Bengaluru (Rajeev Rajagopalan, CC BY 2.0; the Flickr page's tags are
  "bangalore, infosys", taken 10 Feb 2013; it does NOT name Electronics City, so caption it only INFOSYS, BENGALURU · 2013;
  planned VI), **P02** the Nasdaq MarketSite wall, New York (bfishadow, CC BY 2.0; a later photo, not 1999; planned V),
  **P03** the NYSE facade, Wall Street (wwward0, CC BY 2.0; optional VI: NYSE since 12 Dec 2012), **P04** the BSE tower,
  Mumbai (Niyantha, CC BY 2.0; optional, true caption only: never as the place of the 1993 issue). **No new photos**: one
  Commons API request worked (the metadata of "Infosys Mysore Campus.jpg": L'Astorina, CC BY 4.0, 25 Jul 2016, "Library
  Building at Infosys campus in Mysore"), then the API and upload.wikimedia.org answered 429 (29 Dec 2026 ~14:50 UTC);
  nothing downloaded into the repo. Leads for a later stage (one try, no loops): that Mysore library photo (label
  MYSURU), Infosys HQ entrance 2005 (CC BY-SA 3.0), an IBM PC 5150 (CC BY-SA 3.0, "a personal computer of 1981", never
  Infosys's). Recreations R0 (the world, the chain), R1 (chapter I's paper objects). `credits.md` is a draft.
- `LAYOUT.md`: the world, the accent, the unit, the type, the geometry (the dock!), the stations per chapter (a plan for
  II-VI with the open loops, the callbacks and where each photo goes), the turns, the finale and the end screen.
- `scene.py` (the scaffold: the look, the board (`items.FoldBoard`), the caption mask (`BoardBand`, top 0.80), the U-panel
  payoffs (`PaintMark` + `Flash`), the J numerals (`NumeralLit`), the turns (the camera swings toward the fold on the way
  down, so no frame is empty felt), the chain (`items.Chain`, built LAST from every chapter's `ctx.hop()` and the turns'
  path along the card's top margin), placeholders, the placeholder finale with the end-screen composition), `items.py`
  (this film's items; the docstring lists them; the generic marks copied from L034 and recoloured), `probe_ch.py` (contact
  sheet per chapter; `L035_PROJECT=<dir>` probes a scratch copy), `fonts/` (LICENSES.txt), `credits.md` (draft).
- **Chapter 1 complete**: `chapters/ch01.py`, lines 1-17. See below.

### What chapter 1 contains (`chapters/ch01.py`, row 1, running RIGHT, stations 1A..1F at x = 0 ... 27,000)

- **A (lines 1-2), frame 0** (zoom 0.885 easing to 0.905): left 1981 · **₹10,000** (coral, Eczar 330) · SUDHA MURTY · HER
  SAVINGS · HER OWN ACCOUNT, 2024 · BUSINESS TODAY · 15 MAR 2024; centre a paper STOPWATCH DIAL (r 560: ONE SECOND round the
  face, tenths, the FY2025-26 average 0.1765 s as a coral wedge, a card hand on a brass split pin turning once a second);
  right FY2025-26 · ₹10,000 OF REVENUE, / ON AVERAGE, EVERY · **0.18 s** (coral) · ₹1,78,650 CRORE A YEAR · = ₹56,650 A
  SECOND · NOMINAL ₹ · INFOSYS · 23 APR 2026; under the dial WHILE YOU WATCH · AT THE FY2025-26 AVERAGE and the counter
  (₹0 at t = 0, stepping ₹10,000 every 0.1765 s). Everything is on screen at t = 0; the wedge pings on "fifth".
- **B (line 3)** ONE DOT = ONE PERSON at TRUE SCALE: seven printed blocks of 46,942 dots (91 x 516, the last row cut short;
  3,28,594 in all), a coral founder dot over each block, ringed (on "Seven"), a magnifier callout on the first; left **7**
  FOUNDERS · 1981 (on "Seven"), **3,28,594** (lands on "Three"), EMPLOYEES · 31 MAR 2026, ≈ 46,942 FOR EVERY FOUNDER (on
  "March"), INFOSYS 20-F · FILED 15 JUN 2026, the coral tag ONE DOT = ONE PERSON. The camera pushes in to zoom 6 on the first
  two blocks' tops after "Three" (the grey resolves into dots, the founder dots in their rings) and pulls back on "March".
- **C (lines 4-5)** A TELEPHONE CONNECTION: a cut-paper rotary telephone (silent), a strip of 12 month tabs (J F M ... D)
  pulled out from under it on "year", bracketed **≈ 1 YEAR** (coral), IN N. R. NARAYANA MURTHY'S WORDS · WHARTON TALK · 20
  MAY 2001; right two lift-the-flaps YOU CAN COPY / YOU CAN'T COPY (lit on "copy"; closed: OPENS AT STOP VI).
- **D (lines 6-9)** THREE OPEN QUESTIONS (lift-the-flaps laid out pale, fronts hidden until lit, flaps closed): A 1990 · AN
  OFFER TO SELL THE COMPANY / PRICE: $ ? / OPENS AT STOP II (on "how"); B 1993 · THE FIRST PUBLIC ISSUE / 100 SHARES: ₹ ? /
  OPENS AT STOP VI (on "hundred"); C BY APRIL 2000 · THE STAFF / ≈ 270 DOLLAR MILLIONAIRES / OPENS AT STOP V (on
  "seventy"); FOUNDERS: OUTSIDE THE PLAN (coral, on "out"); right THE ROUTE · SIX STOPS (I THE START ... VI TODAY) with coral
  rings A, B, C beside II, VI, V. **Stages 2-4 open these flaps when they answer** (draw the same `Flap` small in the answering
  station with `open_t=` and `under=[(text, size, font, rgb)]`; ring the letter as 1D does).
- **E (lines 10-11)** a printed card INCORPORATED · 20-F: **2 JUL** (on "registered"), **1981** (coral, on "nineteen"),
  PUNE (on "Pune"), INFOSYS CONSULTANTS / PVT. LTD. (on "Consultants"); seven identical paper-doll figures holding hands
  (H 540), each lit (a coral dot) with its name tag on its name (NARAYANA MURTHY · NANDAN NILEKANI · N. S. RAGHAVAN · S.
  GOPALAKRISHNAN · K. DINESH · S. D. SHIBULAL · ASHOK ARORA), SIX NAMES AS IN THE 1999 PROSPECTUS · ASHOK ARORA AS IN LATER
  LISTS; **THE CHAIN** (the courier) appears on the dock at E(11) + 0.05 with a coral 1981 tag (a ping).
- **F (lines 12-17)** SHE HAD **₹10,250** (lands on "two hundred") · SUDHA MURTY'S OWN ACCOUNT · BUSINESS TODAY · 15 MAR
  2024; the coral tag ONE SQUARE = ₹250; a perforated sheet of 41 squares of card (rows of 8, the last row cut short); on
  "ten" 40 squares turn coral, on "start" they come away as ONE piece and slide right (**₹10,000** lands; 97.6% OF IT,
  GIVEN), one square stays (₹250 LEFT); her quote is spoken, not typed: a coral quotation mark and SUDHA MURTY · INDIA TODAY
  CONCLAVE · 15 MAR 2024 · VIA BUSINESS TODAY (on "risk"); write-off? pencilled in coral · HER WORDS, 2024 (on "write");
  **≈ $1,100** (on "eleven") · AT ₹8.91 PER $ · JUL 1981 AVERAGE · FRED · COMPUTED; NEXT: II · THE WAIT (on "waiting"); the
  coral arrow out RIGHT along the card at E(17) − 0.05; the panel sinks back (Veil 0.30). Last key E(17) − 0.15.
- Then scene.py's turn: the payoff is printed onto U1 at E(17) + 0.30 (STOP I · THE START / SEVEN FOUNDERS · ₹10,000 OF HER
  ₹10,250 / THEN, THE WAITING, the last line in coral Eczar), held, the camera swings toward the fold and down to J2 (II ·
  THE WAIT · 1981–1990 · A YEAR FOR A PHONE), whose numeral is re-inked coral at L(18) − 0.30; the chain walks the same way;
  chapter 2 lands on 2A (a placeholder until stage 2).

### Checked (stage 1; final code, final timing, words.json)

See "Checked" at the end of the voice section below for the files; in short: `out/contact_ch01.jpg` (frame 0, a still per
line and the push-in), `out/strips_ch01.jpg` (A->B, B's push-in, B->C, C->D, D->E, E->F, F->U1->J2->2A: 8 frames each),
1080p sheets of every station (`scratchpad/L035/s_*.jpg`), the 720p draft with voice **`out/draft_ch01.mp4`** and frames
pulled from it (`out/draft_ch01_frames.jpg`). `checks35.py films/L035_infosys 0 81.5 0.2`: **0 findings** (no text closer
than 5 % to a side or 7 % to the top in a hold, nothing readable under the 74 % line, no text under 20 px caps at 1080p, no
overlaps); `make_beats.py` 0 warnings; `rule435.py films/L035_infosys 1 17`: only the name tags of line 11 (N. S. RAGHAVAN,
S. D. SHIBULAL: name bars, accepted). Fixed after the passes: the dot field's moire (now a flat printed tone until the dots
resolve) and its tile seams (`_tile_periodic`, one layer); one big grey field became seven founder blocks (the 46,942 people per
founder made visible, a coral dot over each); the callout disc was cut by the frame top; "→" printed as "¤" in Eczar
(colons now); FROM SUDHA MURTY'S SAVINGS repeated the voice (now SUDHA MURTY · HER SAVINGS); ₹1,78,650 CRORE IN THE YEAR
repeated "in the year" (now A YEAR); 1C's copy flaps ran off the frame (narrower, shorter titles YOU CAN COPY / YOU CAN'T
COPY); the month tabs ran together (single letters); 1D's FOUNDERS line sat under the 74 % line; the flap footers (mono) and
1E's name tags were under 20 px caps; 1E's source note overlapped a name tag; 1F was rebuilt (a 41-square strip became an
8-wide sheet whose 40 squares slide away as one piece; its quote source overlapped the ₹10,000 line); the turn showed bare
felt on the way down (the camera now swings toward the fold).

## Unsure (stage 1)

- **The look**: THE FOLD-OUT (a paper concertina on felt) is new for the channel and carries the film's idea (a blank strip
  with seven figures, opened out panel by panel; "open books"). It is light (cream) where L032-L034 were darker; the lamp
  pool and the felt keep the turns and the far views dark. The owner may want to look at frame 0, 1B's push-in and a turn.
- **Coral** as the one accent reads well on cream and on felt; it is close to L029's vermilion in hue (a different world).
  It is never used as a loss / gain colour.
- **1B's seven blocks** split the 3,28,594 employees into 7 x 46,942 (the research's TRUE_SCALE suggestion, "46,942 dots
  behind each founder"): it is arithmetic, labelled ≈ 46,942 FOR EVERY FOUNDER, not a claim that each founder manages them.
  At the station zoom the blocks are a flat printed tone (one dot is 1.3 px at 1080p); the push-in shows the dots for about
  1.5 s (line 3 is 5.5 s long).
- **1F's tear** (40 squares come away "to start the company") is an illustration of 40 x ₹250 = ₹10,000; ₹250 LEFT is
  arithmetic, not a claim from her account.
- **Ashok Arora** is named (voice and a tag) as the research allows ("seventh co-founder", SECOND, name only), with SIX NAMES
  AS IN THE 1999 PROSPECTUS · ASHOK ARORA AS IN LATER LISTS on screen.
- **WHILE YOU WATCH**: a counter of FY2025-26 average revenue since the video began is a vivid hook but a running number;
  it never shows an in-between value (whole ₹10,000 steps) and is labelled AT THE FY2025-26 AVERAGE. Stage 4 may echo it in
  the finale (e.g. "≈ ₹2.4 crore while you watched", computed from the film's length) or leave it.
- Photos: none in chapter 1 (the brief allows 3-6 in the film); 4 reused credited photos are planned for III-VI; no new
  photo (Commons 429).
- Length 7:04 (target 7-9 min) and about 1,250 spoken words (target about 1,250-1,450): at the low end of both.
- `thumb_t` (E(2) − 0.2) is proposed; stage 4 decides on the render.
- 1B's dots need resolution: in the 640-px strips the zoom-6 push shows a grey tone; in the 720p draft and at 1080p the dots
  are clear (`out/draft_ch01_frames.jpg` at 14.4 s, `scratchpad/L035/s_1b2.jpg`). Judge dot frames at 720p or more.
- `pipeline/briefs/looks_used.txt` was NOT edited (pipeline is read-only for film stages): add "THE FOLD-OUT: a cream
  cotton-card concertina on graphite felt from above, paper engineering, paper-doll founders, coral, one dot = one person
  (L035)" when the film ships.

## Done (stage 2, 29 Dec 2026): chapters II-III

- `chapters/ch02.py` (row 2, y 4,200, travelled LEFT: 2A..2F at x = 27,000 ... 0; the dock is each panel's TOP-LEFT
  corner) and `chapters/ch03.py` (row 3, y 8,400, RIGHT: 3A..3F at x = 0 ... 27,000; dock TOP-RIGHT). All six panels of each
  row are used; every station is laid out on arrival (pale labels, "?" figures, dashed outlines where a block or the
  lifebuoy will land, a card lying face down, flaps shut) and calls `ctx.hop`. Each module's docstring lists its stations.
  **Paper objects that move** (cards only for labels and sources): a strip map that unfolds panel by panel, a staff tag
  punched hole by hole, a generic scooter that rolls, three of THE CHAIN's figures walking off to a US card and back, year
  slips and month strips pulled out on one scale, a receipt slip torn off its pad, a crate, a note, ten year tabs lit in
  turn, an envelope whose wax seal splits and whose card (1D's flap A) slides out and opens, a rubber stamp, a tear-off
  calendar, a lifebuoy dropped, a form filled in by hand, blocks dropped onto a scale, a disc whose wedge lifts out, a card
  that turns over, a bundle of certificates stamped and tied with string, a plot cut out of the card with pegs and a
  string, a building cut out.
- **Camera moves that reveal**: 2D pushes in on Murthy's page (zoom 1.24-1.27) from "interminable" to the end of line 28
  (the year tabs and the dock wholly out of frame); 2E pushes in on flap card A as it opens on "million" (zoom 1.28-1.30;
  the envelope's printed lines sit wholly under the caption mask) and pulls back on "Forbes"; 3E pushes in on the plot as it
  is cut (zoom 1.6, every label wholly out) and pulls back on "Bengaluru" to reveal ELECTRONICS CITY / BENGALURU / ≈ 5
  ACRES. (Push-ins elsewhere were rejected: at zoom > 0.92 the chain's year tag at the dock, or a neighbouring text block,
  ends up cut by the frame.)
- **THE CHAIN**: re-tagged 1983 (2A, on "Bengaluru"), 1990 (2E, on "nineteen"), 1991 (3A, on "economic"), 1993 (3B, on
  "ninety-three"), each with a coral ping at the dock. In 2B its figures 4, 5, 6 walk off to the US card's three rows on
  "United States" and walk back from E(23) − 0.55 (`ctx.chain_away`, see below); in 2E it is pinged on "not" (NOT SOLD:
  the seven still together). `ctx.tags` now ends with 1993.
- **items.py** ("stage-2 items" at the end; listed in its docstring): `FoldMap`, `IdTag`, `Scooter`, `TabStrip`, `Crate`,
  `Banknote`, `PhrasePage` (a SpeechPage that highlights a PHRASE: hi = [(line, phrase, t)]), `InkStamp` (L034's, coral),
  `SlideFlap` (a moving Flap; `skeys` folds it while inside an envelope), `OfferEnvelope`, `TearCalendar`, `Lifebuoy`, `AppForm`, `BlockStack`, `PaperDisc`,
  `ShareBundle`, `LandPlot`, `ReceiptPad`, `FlipCard`. Two stage-1 items got an argument (defaults unchanged, chapter 1
  renders the same): **`Chain(counts=[(t, n)], away=[(t_go, t_back, [i...], [(x, y, s)...], dur)])`** (figures walk off
  to their own points and back; counts lets the chain shrink or grow, e.g. stage 3's "shared with the people who built it")
  and **`Flap(open_to=)`** (pi = the stage-1 behaviour: the flap turns flat over the title; 0.62 pi = it stands up and the
  title stays readable: use it whenever a flap opens).
- **scene.py**: ONE small edit, not geometry: `ctx.chain_counts` / `ctx.chain_away` (lists, empty by default) are passed
  to `Chain(...)`; append to them from a chapter.
- `facts.py` **STAGE-2 BLOCK** (after stage 1's FILM BLOCK, above the "later stages" line; the MODEL BLOCK and the FILM
  BLOCK untouched: facts.py's first 996 lines are byte-identical to stage 1's; a copy of the block is in
  `tools/long_film/L035/facts/stage2_block.py`): every on-screen string of chapters 2-3 not already in stage 1's block,
  computed and asserted; quotes asserted against the research docstring (`_in_doc`, whitespace-normalised): `BLR_YEAR` /
  map strings, `SRC_NSR_S` (= `SRC_AR2000`), `NSR_*` (EMPLOYEE NO. 1, RAGHAVAN, N. S.: surname first on a staff tag),
  `SCOOTER_*`, `US_ROWS` (1981-87 / 1981-90 / 1981-91 asserted inside the 1999 prospectus roles in `FOUNDERS`), `US_AXIS`,
  `US_END_S`, `US_DECADE_S`, `ADV_*` (`MURTHY_ADVANCES`), `WAITS` (12, 24 and 15 / 30.44 = 0.493 months on one scale),
  `UNIT_TAB`, `TEN_*` (`MURTHY_TEN_YEARS`, '81-'90), `OFFER_*` ($1 MILLION, AN EXTERNAL INVESTOR = Forbes India's word),
  `FLAP_A`, `FI09_ROWS` (each asserted inside `NEAR_SALE["account"]`), `CAL_FROM/TO`, `YEAR_ON_S`, `NEXT_2`, `REFORM_*`,
  `LIB_FULL` / `LIB_EXCERPT` (the 2026 20-F's sentence; the excerpt drops "by the successive Indian governments": no
  government named), `ISSUE_MONTH_S`, `ISSUE_USD_S` (≈ $3.16), `BAND_RS`, `BANDS_PAR/PREM` (1 and 8.5), `FORM_*`,
  `ISSUE_SRC_A/B`, `FRED93_A/B`, `BT_WORDS` (BT's three sentences, asserted), `MS_*`, `FI15_*` (re-worded for rule 5),
  `ACCOUNT_TAGS`, `LISTED_S`, `LOT_HEAD_S`, `CERT_*`, `FLAP_B`, `BUNDLE_NOTE_S`, `LAND_*`, `NEXT_3`.
  `python3 films/L035_infosys/facts.py`: every assert passes.
- `script.json`: hero / typed of lines 18-49 rewritten to what is built (`tools/long_film/L035/heroes35_s2.py`: asserts id /
  text / spoken / gap_after of all 99 lines against the frozen copy and that nothing else changes). `make_beats.py`:
  **0 warnings**, 7:04.4. The voice files are untouched (md5 of `audio/words.json`, `timing.json`, `narration.m4a` as in
  `voice_hash.txt`).
- `photos.json`: recreations **R2** (chapter II's drawings) and **R3** (chapter III's); `credits.md` (draft) the same. No
  photo used or searched (P04, the BSE tower, was NOT put in 3D: our facts do not say the 1993 listing was on the BSE, and
  the issue itself was on the Bangalore Stock Exchange; a BSE photo beside LISTED · JUN 1993 would mislead).

### What chapter 2 contains (II · THE WAIT, lines 18-34)

- A (18-20) a paper STRIP MAP folded in three unfolds (on "company"); a coral route PUNE (1981 · REGISTERED) -> BENGALURU
  (BANGALORE), BY 1983 lit as the route arrives on "Bengaluru" (the chain re-tagged 1983); ALL FROM MURTHY'S NOTE · ANNUAL
  REPORT · 11 APR 2000. A paper STAFF TAG (ILLUSTRATION, an eyelet and string): EMPLOYEE NO., the numeral 1 PUNCHED through
  it hole by hole on "Number", RAGHAVAN, N. S. on "One". A GENERIC cut-paper scooter (no maker's design) rolls 330 px on
  "chauffeur" (wheels turning), a coral pencil link 'its chauffeur' from the tag to its seat on "vehicle", its hire tag
  'rented' on "rented", A VESPA SCOOTER, RENTED on "Vespa" and THE FIRST INFOSYS VEHICLE · 1983 on "vehicle".
- B (21-23) UNITED STATES: a card with a year ruler '81-'91 (ONE TICK = ONE YEAR); on "United States" three of THE CHAIN's
  figures walk off it to the card's three rows; on each name a year slip pulls out from under its figure: NILEKANI, NANDAN
  · MARKETING to 1987 (TO 1987 on "nineteen"), DINESH, K. · PROJECTS to 1990, SHIBULAL, S. D. · PROJECTS to 1991 (TO 1990
  / TO 1991 and ≈ A DECADE on "decade"); INFOSYS PROSPECTUS (NASDAQ) · 11 MAR 1999. Left: a receipt pad (RECEIPT /
  ADVANCE / PAID BEFORE THE WORK: an illustration) whose slip tears off on "advances", and his words on a small RECREATION
  clipping (COMPUTERWORLD · 1 AUG 2006, "advances from / our customers" lit); the three walk back as the line ends.
- C (24-26) AT HOME, THE 1980s · ONE TAB = ONE MONTH: 1C's rotary phone again with 12 month tabs pulled out on
  "telephone" (≈ 1 YEAR on "year"), an import crate with 24 tabs (≈ 2 YEARS on "two"), a generic currency note with a sliver
  of 0.49 of a tab (≈ 15 DAYS · PARAPHRASE on "fifteen"): three strips on ONE month scale; N. R. NARAYANA MURTHY · WHARTON
  TALK / 20 MAY 2001 · A YEAR, TWO YEARS: HIS WORDS.
- D (27-28) his sentences on a RECREATION page (REFLECTIONS OF AN ENTREPRENEUR · WHARTON · 20 MAY 2001; RECREATION · ONLY HIS
  PUBLISHED WORDS (KNOWLEDGE AT WHARTON)), 'interminable and frustrating' highlighted on its words, 'floundering' on its
  word; ten year tabs '81-'90 (1981–1990 · TEN YEARS) lit one by one on "ten"; the camera pushes in on the page.
- E (29-33) a sealed envelope: 1990 · FROM AN EXTERNAL INVESTOR (lit on "nineteen"; the chain re-tagged 1990); on "ready"
  its coral wax seal splits, the flap opens and 1D's flap card A (1990 · AN OFFER TO SELL THE COMPANY / PRICE: $ ? / OPEN
  QUESTION A · ANSWERED) slides out folded and opens out; the camera pushes in and the flap opens on "million": $1 MILLION
  (the flap stands up: the title stays readable); ring A on "dollars";
  pull back: FORBES INDIA'S ACCOUNT · 5 JUN 2009 on "Forbes", OTHER FOUNDERS: SELL on "sell", MURTHY: A BUY-OUT OFFER on
  "buy", NO MONEY IN HAND on "money", THE MAGAZINE'S ACCOUNT, NOT A QUOTE; NOT SOLD stamped into the empty envelope on
  "not", the chain at the dock pinged.
- F (34) a tear-off desk calendar flips 1990 -> 1991 on "later"; ONE YEAR ON; NEXT: III · THE ISSUE (lit 0.35 s after
  "later", so it is read before the whip); the coral
  arrow out LEFT at E(34) − 0.05; Veil 0.30; then scene.py's turn (U2 printed with stage 1's `PAYOFF[2]`, the fold down to
  J3).

### What chapter 3 contains (III · THE ISSUE, lines 35-49)

- A (35-37) 1991 (coral, on "nineteen") · THE ECONOMIC REFORMS (on "economic"; no politics); a paper lifebuoy (A PICTURE FOR
  HIS WORD; a dashed ring shows where it lands) dropped on "lifeboat" beside his words on a RECREATION page (WHARTON TALK ·
  20 MAY 2001 · RECREATION · EXCERPT, "lifeboat that rescued Infosys" lit); the 2026 20-F's sentence (EXCERPT: "We have also
  benefited from the liberalization and deregulation of the Indian economy ... since 1991.", INFOSYS 20-F · FILED 15 JUN
  2026) on a second page, "liberalization" lit on "liberalisation"; the chain re-tagged 1991.
- B (38-40) ₹95 A SHARE (lands on "ninety-five") · FEB 1993 ISSUE · INFOSYS 20-F; a GENERIC share-application form
  (GENERIC RECREATION · AN EXAMPLE): DATE "Feb 1993" written by hand on "February" (the chain re-tagged 1993), PRICE PER
  SHARE "95" on "ninety-five"; two paper blocks on ONE scale cut in ₹10 bands (ONE BAND = ₹10): ₹10 FACE VALUE drops in on
  "ten", the coral ₹85 PREMIUM (8.5 bands) on "eighty-five" (BUSINESS TODAY · 9 JAN 2011); ≈ $3.16 A SHARE on "three" (AT
  ₹30.04 PER $ · FEB 1993 / AVERAGE · FRED · COMPUTED).
- C (41-44) two accounts kept apart by a dashed fold: left, a Business Today clipping (BUSINESS TODAY · 9 JAN 2011, its three
  sentences, RECREATION) with 'almost bombed' lit on "almost", 'too high for an obscure company' on "too", 'scraped through'
  on "scraped", '13 per cent' on "thirteen"; a paper disc whose 13% wedge lifts out on "thirteen": MORGAN STANLEY · 13% ·
  OF THE EQUITY. Right, a card lying face down (ACCOUNT 2) turns over on "Forbes": FORBES INDIA · 2 FEB 2015 · NEMISH SHAH'S
  ACCOUNT, UNDERSUBSCRIBED on its word, INVESTORS HAD TO / BE CONVINCED on "convince", THE BANK: ENAM on "bank".
- D (45-47) RAISED IN THE ISSUE: $4.4 MILLION on "four" (INFOSYS PROSPECTUS (NASDAQ) / 11 MAR 1999), ≈ ₹13.2 CRORE on
  "thirteen" (FRED, COMPUTED); a bundle of 100 GENERIC certificates (SHARE CERTIFICATE / EXAMPLE · ₹10 SHARES) stamped
  LISTED · JUN 1993 on "June", tied with a coral string on "hundred"; 100 SHARES = ₹9,500 (on "nine"); 1D's flap B (1993 ·
  THE FIRST PUBLIC ISSUE / 100 SHARES: ₹ ? / OPENS AT STOP VI) lit on "Keep", still SHUT, ringed; THIS BUNDLE RETURNS AT
  STOP VI on "Keep".
- E (48) a plot printed faintly on the card is CUT OUT on "land", lifts, four pegs and a coral surveyor's string go round
  it; the camera pushes in on it and pulls back on "Bengaluru": ELECTRONICS CITY (on "Electronics"), BENGALURU / ACQUIRED
  1993, ≈ 5 ACRES (on "five"); INFOSYS PROSPECTUS (NASDAQ) · 11 MAR 1999.
- F (49) a cut-paper building (its outline cut on "built"); NEXT: IV · THE MODEL on "built"; the coral arrow out RIGHT at
  E(49) − 0.05; Veil 0.30; then scene.py's turn (U3 printed with `PAYOFF[3]`, the fold down to J4 and the ch4 placeholder).

### Checked (stage 2; final code, final timing)

- `out/contact_ch02.jpg` (30 stills: one per line + the map unfolding, the punch, the roll, the walk, the tear, the strips,
  the year tabs, the push-in, the card sliding, the flap opening, the stamp, the calendar) and `out/contact_ch03.jpg` (30:
  + the lifebuoy, the form, both blocks, the wedge, the card turning, the stamp, the string, flap B, the cut, the push-in,
  the pull-back); 1080p sheets of every station (`scratchpad/L035/s2a.jpg`, `s2_sheet.jpg`, `s3_sheet.jpg`); crops at every
  figure that lands in III (`scratchpad/L035/lands.jpg`: "?" until the word, then the figure; never an in-between value);
  the three turns (`out/strips_turns_s2.jpg`: 1->2, 2->3, 3->4, 6 frames each: payoffs printed, numerals re-inked, the chain
  round the folds); the 720p drafts with the voice **`out/draft_ch02.mp4`** (77.8-142.5 s) and **`out/draft_ch03.mp4`**
  (140.0-204.0 s), with frames pulled from them (`out/draft_ch02_frames.jpg`, `out/draft_ch03_frames.jpg`).
- `checks35.py films/L035_infosys 0 203.5 0.1`: **0 findings** (chapters 1-3 and the turns). `rule435.py films/L035_infosys
  1 49`: only the accepted exceptions (line 11's name tags; the RECREATION pages of lines 27, 28, 36, 37, 42).
  `make_beats.py`: 0 warnings. `python3 films/L035_infosys/facts.py`: every assert passes.
- Fixed after the passes: the strip map's PUNE sub was clipped by the strip's end; the US year slips ran off the card (year
  pitch 170 -> 140); the unit tag sat on the source line; the receipt slip's text ran below the slip and the Computerworld
  page lost its third line; the scooter was a box on sticks (redrawn: cowl, leg shield, mudguard, saddle); the punched
  numeral was too faint (holes now show the card below in shadow) and touched EMPLOYEE; the 2D push-in cut the year tabs at
  the frame top (re-aimed: wholly out); flap card A's title ran off the card (2250 wide, as 1D) and the opened flap covered
  the title (`Flap(open_to=0.62 pi)`); ring A was drawn under the card (z 40); the envelope's printed lines sat between the
  74 % line and the caption mask during the push-in (re-aimed: wholly under it) and the first Forbes plate touched the 74 %
  line (plates moved); 2C's month letters and the page headers were under 20 px caps (66); 2C's source overlapped ≈ 15
  DAYS · PARAPHRASE; 3B was re-laid (the date note ran into ≈ $3.16; the heading row moved top left, the form shortened to 4
  fields); 3D's ₹9,500 overlapped the prospectus note (note split), the string ran through the certificate's sub line and
  the stamp (text moved into the quadrants the string leaves free), flap B slid under the bundle; the 20-F page's footer
  fell under the caption band (page widened to 2 lines); the lifebuoy's corner was empty until it dropped (a dashed landing
  ring now); in the first 720p draft flap card A stuck out of both sides of its envelope before it opened (2250 wide in a
  1400-wide envelope): it now lies FOLDED inside and opens out as it slides (`SlideFlap(skeys=[(t, 0.55), (t2, 1.0)])`);
  2F's and 3F's NEXT labels lit on the line's last word were readable for only 0.3-0.4 s before the turn's whip (now lit on
  "later" + 0.35 and on "built").

### For stage 3 (and 4), from stage 2

- **Timing unchanged** (the voice is final). Chapter 4 starts at L(50) = 203.43 s; the 3->4 turn lands on J4 at L(50) −
  0.45 and the chapter's first key is due at L(50) + 0.45 .. 0.55 on 4A (x 27,000, y 12,600: row 4 travels LEFT, the dock
  is the panel's TOP-LEFT corner).
- **THE CHAIN's tags so far**: 1981 (1E) -> 1983 (2A) -> 1990 (2E) -> 1991 (3A) -> 1993 (3B). Stage 3 can re-tag it in IV /
  V (1994, 1999, 2004 ...) and can let it GROW with `ctx.chain_counts.append((t, n))` (n figures from t, centred on the
  chain; drawn as identical figures) or send figures off with `ctx.chain_away` (2B is the model). A walk across a station
  passes over its top band (the turn path and the hop are straight lines): keep the hop short or accept the overlap.
- **Callbacks now on screen**: (a) 1D's flap A is ANSWERED (2E); flap B is still SHUT in 3D with its ring and THIS BUNDLE
  RETURNS AT STOP VI: **6C** opens it (`Flap(..., open_t=, under=[...], open_to=0.62 * math.pi)` so the title stays
  readable) and should show 3D's bundle again (`items.ShareBundle(..., F.CERT_S, F.CERT_SUB_S)`, its string already tied:
  pass `tie_t` before the station's t_in); (b) 3B's `BlockStack` (₹10 bands) can return for the ESOP's ₹100 (5A: ten
  bands) on the same unit; (c) 2C's `TabStrip` (one tab = one month) and 2D's year tabs suit IV / V time spans (12 / 23
  years in VI: `TabStrip(labels=..., lit_seq=)`); (d) `InkStamp`, `FlipCard`, `PaperDisc` (shares of a whole: 68 % in 4B,
  82 % NA), `PhrasePage` (phrase highlights for the 2004 GDM sentence, the Nasdaq words, "a huge success") are reusable.
- Rule 5 habits from stage 2: rule435 strips digits, so "EMPLOYEE NO. 1" passes but a name like "N. S. RAGHAVAN" does not
  (write it "RAGHAVAN, N. S." on a card); never type "a telephone connection", "the United States", "an outside investor",
  "about a decade", "at the time", "keep them in mind", "a way of working", "Bengaluru, then Bangalore": re-word (PHONE
  LINE, UNITED STATES, AN EXTERNAL INVESTOR, ≈ A DECADE, THIS BUNDLE RETURNS AT STOP VI ...). A quote on a RECREATION page
  is the only accepted repeat.
- Pages: `PhrasePage` rows need height: h = hs × 3.6 + n_lines × 1.62 × size + hs × 2.2 + 30 (ch03's `page()` helper
  computes it); its footer must fit inside the page's text width (0.82 × w) or it overruns the page.
- New sound-cue kinds from stage-2 items for stage 4: 'tick' (the punch, 0.18 each: 2A), 'tear' (the receipt slip: 2B),
  'slide' (map, strips, envelope flap, card turning, calendar, disc wedge, plot lift, building), 'pencil' (route, string,
  highlights, form fills, the bundle's string, the plot's string), 'pop' (plates, tag name, card rows), 'stamp' (NOT SOLD,
  LISTED), 'drop' (the lifebuoy, the two blocks). Good fits: a hole-punch clack, a paper tear, a wax seal cracking, a
  rubber-stamp thump, wooden blocks set down, string pulled tight.
- Speed: a 30-still contact sheet takes about 10 s; checks35 over 0-203.5 s takes a few seconds; the 720p drafts ran on 3
  workers (logs `scratchpad/L035/draft_ch02.log`, `draft_ch03.log`).

### Unsure (stage 2)

- **2B's three figures** are THE CHAIN's own (identical, unnamed); each walks to one founder's row (Nilekani, Dinesh,
  Shibulal): the names are on the rows, never on the figures. The years are the 1999 prospectus's (1981-87, 1981-90,
  1981-91); the voice says "about a decade" for the last two (9 and 10 years): ≈ A DECADE.
- **The receipt pad** (RECEIPT / ADVANCE / PAID BEFORE THE WORK) is an illustration of what an advance is, not a document;
  Murthy's own words sit beside it on a small RECREATION clipping (Computerworld, 1 Aug 2006), not read verbatim by the voice.
- **The 20-F excerpt** leaves out "by the successive Indian governments" (marked "..." and EXCERPT) to keep the no-politics
  rule; the owner may prefer the full sentence (it names no government).
- **The lifebuoy** is a picture for "lifeboat" (labelled A PICTURE FOR HIS WORD), not a lifeboat; his word is on the page.
- **2E**: NOT SOLD is stamped into the opened envelope (the offer), the chain pinged; no figure, tear or arrow suggests
  conflict between the founders (Forbes India's account only, as plates).
- **3C**: Business Today's "13 per cent of the company's equity" is shown as a 13% wedge of a disc labelled OF THE EQUITY;
  the disc is the whole equity, the wedge what Morgan Stanley picked up (BT's account). The Forbes India card says THE
  BANK: ENAM (their account: "it was Enam that took Infosys public in 1993").
- **2F and 3F** hold for about one second each (lines 34 and 49 are 1.6-1.7 s): a calendar and a building, with NEXT: ...;
  enough for a hand-off, not more.
- `out/draft_ch01.mp4` is kept (stage 4 may delete it).

## Done (stage 3, 29 Dec 2026): chapters IV-V

- `chapters/ch04.py` (row 4, y 12,600, travelled LEFT: 4A..4F at x = 27,000 ... 0; the dock is each panel's TOP-LEFT corner)
  and `chapters/ch05.py` (row 5, y 16,800, RIGHT: 5A..5F at x = 0 ... 27,000; dock TOP-RIGHT). All six panels of each row are
  used (LAYOUT's 4C was split: 4D = what Y2K was, 4E = how big it was); every station is laid out on arrival (pale labels,
  "?" figures, dashed outlines, ghost dots, a closed ledger, flaps shut) and calls `ctx.hop`. Each module's docstring lists
  its stations. **Paper objects that move** (cards only for labels and sources): a project card cut by a scissors line whose
  parts slide to two cards at once, discs whose wedges lift, bars that grow on one scale, true-scale dot blocks that print in,
  a punched card punched hole by hole, a tear-off calendar, coral slips set down on 100% strips, a disc whose slices move
  apart, an option certificate whose vesting tabs tear off, paper-doll founders outside a dashed border, a ledger that opens
  with a stamp and index tabs, a ticket punched, a tipped-in photo, a price ruler with a range slip, a dot field whose coral
  dots light, a flap that opens, a grid of squares that turns coral, year tabs pulled out.
- **Camera moves that reveal**: **4C** pushes in on the small FY1994 bar (zoom 2.6: $9.5M and UNAUDITED, RESTATED fill the
  frame beside the tall empty dashed outline of FY1998's bar) and pulls back on "Four years later" as FY1998's bar rises:
  the scale revealed; **5D** pushes in among the 5,390 staff dots (zoom 1.9) as the ≈ 270 coral dots light on "two hundred"
  and pulls back on line 72 to the letter and the opened flap C. Both framed so every text is wholly in or out (checks 0).
  (A 4D push-in on the punched card was tried and dropped: too busy in a 4.5 s station.)
- **THE CHAIN**: re-tagged 1994 (4C, on "ninety-four"), 1999 (5C, "ninety-nine"), 2000 (5D, "thousand"), 2001 (5E, "one"),
  2004 (5F, "four"), each with a coral ping at the dock. It stays SEVEN figures (no `chain_counts`, no `chain_away`): the
  chain is the founding team, and chapter V's point is that the founders stayed out of the plans (stage 4 may still grow it
  in the finale for "shared itself with the people who built it"; mind the dock width: 9 figures ≈ 1,130 px).
- **items.py** ("stage-3 items" at the end; listed in its docstring "Added in stage 3"): `SlotCard`, `ProjectCard`,
  `PunchCard`, `PaperBars` (+ `top(i)`, `line=`, `line_t=`), `ShareStrip` (+ `slip_right()`), `SliceDisc`, `OptionCert`
  (+ `box()`), `Ledger`, `Ticket`, `RangeScale` (+ `y_of(v)`, `slip_cx=`, `slip_w=`), `TileGrid` (+ `rect()`, `cell(i)`),
  `PrintPage` (a PhrasePage whose lines wait as grey rows and print in: `show={line: t}`). One stage-1 item got an argument
  (default unchanged, chapters 1-3 render the same): **`DotField(coral_idx=[...])`** (explicit coral dots scattered in the
  field). Moving / covered texts report through `texts_for_check(res, t)` (Ledger: the cover until it opens, tabs once out;
  Ticket: rows once lit; PrintPage: lines once printed). scene.py, ch01-ch03 and the kit are unchanged.
- `facts.py` **STAGE-3 BLOCK** (after stage 2's block, above the "later stages" line; the MODEL BLOCK and the stage-1 and
  stage-2 blocks untouched: the first 1,172 lines are byte-identical to stage 2's; a copy in
  `tools/long_film/L035/facts/stage3_block.py`; a name scan finds no name bound twice): dated short sources `SRC_20F99`,
  `SRC_20F00`, `SRC_AR01`, `SRC_20F04` (filing dates asserted in the docstring), the chain's `TAG_1994` ... `TAG_2004`; 4A
  `GDM_*` (`GDM_HI` phrases asserted inside `GDM_IN_ITS_WORDS`), `PROJ_*` (8 parts: 2 at the client site, 6 in India: a
  picture), `SITE_S`, `INDIA_S`; 4B `OFF_*` (≈ 68%, 68.1% asserted in the 20-F's words), `NA_*` (82%: $99,203,989 of
  $120,955,226 asserted), `UNIT_DISC4`; 4C `REV_*` (`REV_BARS` from `REVENUE_USD_M`, `REV94_NOTE_S` UNAUDITED, RESTATED
  asserted), `PPL_*` (480 and 2,200 asserted in the prospectus sentence; `PPL_PITCH` 14 = the staff-dot pitch of 4C and 5D;
  `PPL_GRID` 24 x 20 and 50 x 44); 4D `Y2K_S`, `Y2K_TIMING_S`, `Y2K_FIX_S`, `Y2K_TERM_S` ('YEAR 2000 CONVERSION PROJECTS',
  asserted), `Y2K_CAL`; 4E `Y2K_ROWS`, `UNIT_Y2K`, `QUARTER_MARK`, `FADE_S`; 4F `OWN_*`, `NEXT_4`; 5A `ESOP_SENT` (asserted
  in the docstring; ends with `ESOP_1994["words"]`), `OPT_*` (`OPT_BELOW_S` SUBSTANTIALLY BELOW MARKET, `OPT_VEST_TABS`,
  `OPT_VEST_S`), `FOUNDERS_NE_*`; 5B `GAAP_*` (`GAAP_SENT` asserted; FROM FY1995 / QUARTERLY AUDITS · FROM FY1998), `QTR_TABS`;
  5C `NAS_*` (`NAS_LETTER` asserted, contains `FIRST_US_LISTING_WORDS`; $70.38M, 2.07M ADS), `RNG_*` (low $37.375, high
  $50.00 asserted), `P02_*`; 5D `FLAP_C` (1D's card C: APRIL 2000 · THE STAFF / ≈ 270 DOLLAR MILLIONAIRES / OPEN QUESTION C ·
  ANSWERED), `FLAP_C_UNDER_S` THE STOCK OFFER PLAN, `MIL_*` (5,390 = 98 x 55 dots, 270 coral, ≈ 5% COMPUTED), `LET_*` (the
  letter's two parts asserted as one passage; `LET_A_EX` the excerpt), `ATT_*`; 5E `OPT5_*` (≈ 99.3% COMPUTED), `GRID5_LIT`
  99, `BRD_*` (six figures = `FOUNDERS_STILL_THERE_1999`; 'VOLUNTARILY EXCLUDED THEMSELVES' and the three plans asserted in
  `FOUNDERS_EXCLUDED_WORDS`); 5F `BIL_*` ($121.0M -> $1,062.6M, the 20-F 2004's own pair, asserted; the $1 BILLION line),
  `YRS_*` (23 tabs '81-'03), `UNIT_TAB5`, `BON_*` (the 20-F's words asserted), `NEXT_5`. `python3 films/L035_infosys/facts.py`:
  every assert passes.
- `script.json`: hero / typed of lines 50-78 rewritten to what is built (`tools/long_film/L035/heroes35_s3.py`: asserts id /
  text / spoken / gap_after of all 99 lines against the frozen copy and that nothing else changes). `make_beats.py`:
  **0 warnings**, 7:04.4. The voice files are untouched (md5 of `audio/words.json`, `timing.json`, `narration.m4a` as in
  `voice_hash.txt`).
- `photos.json`: P02 marked USED in 5C; recreations **R4** (chapter IV) and **R5** (chapter V); `credits.md` (draft) the
  same. No photo searched or downloaded.

### What chapter 4 contains (IV · THE MODEL, lines 50-62)

- A (50-52) Infosys's 2004 sentence on a RECREATION page (INFOSYS 20-F · FILED 7 MAY 2004; RECREATION · ONLY THE PUBLISHED
  WORDS), 'Global Delivery Model' highlighted and the coral tag INFOSYS'S TERM on "Global" (the term is shown on the page,
  not typed: rule 5); a PROJECT card (ILLUSTRATION · NOT TO SCALE): a coral scissors line runs along its cuts on "Split",
  its 4 x 2 parts come apart on "parts" ('divide projects into components' lit); on "client's" ALL EIGHT slide AT ONCE, the
  left two to the CLIENT SITE card (lit on "client's"), six to the INDIA card (lit on "India"); 'at the client site' and
  'in India' lit on their words; on "same" both cards ping together and 'simultaneously' is lit.
- B (53-54) EACH DISC = 100%: IN INDIA · FY2004, a paper disc whose coral wedge lifts on "two": ≈ 68% / OF BILLED
  PERSON-MONTHS (on "charged") / 68.1% · INFOSYS 20-F · 7 MAY 2004; NORTH AMERICA · FY1999 (on "North"), the wedge and 82%
  on "eighty-two" / OF REVENUE / INFOSYS 20-F · 17 MAY 1999.
- C (55-58) REVENUE · US$ · ONE SCALE (FY1994, FY1998: PROSPECTUS · 11 MAR 1999 / FY1999: 20-F · 17 MAY 1999): the camera
  pushes in on the FY1994 bar: $9.5M lands on "nine" (UNAUDITED, RESTATED above it); pull back on "Four years later": the
  FY1998 bar rises, $68M on "sixty-eight"; IT PROFESSIONALS (on "professionals") · NOT ALL STAFF · ONE DOT = ONE PERSON: the
  FY1994 block of 480 dots prints and ≈ 480 lands on "four hundred", the FY1998 block of 2,200 on "two thousand"
  (INFOSYS PROSPECTUS · 11 MAR 1999); the coral FY1999 bar rises, $121M on "hundred". Chain re-tagged 1994 on "ninety-four".
- D (59) PART OF IT: TIMING on "timing"; Y2K (coral, Eczar 300) on "Y two K"; FIXING OLD SYSTEMS / BEFORE 2000 on "fixing";
  'YEAR 2000 CONVERSION PROJECTS' / AS INFOSYS'S FILINGS NAME THE WORK; a GENERIC punched card (no characters; A GENERIC
  PUNCHED CARD · ILLUSTRATION) punched hole by hole from "fixing" (34 holes); a tear-off calendar flips 1999 -> 2000 on
  "new century". (No claim about how the Y2K problem worked: not in the research.)
- E (60-61) Y2K WORK · SHARE OF EACH YEAR'S REVENUE, the tag EACH BAR = THAT YEAR'S REVENUE; two paper strips (100% each):
  FY1998's coral slip set down and 23.3% on "quarter" with a coral pencil tick at 25% and 'a quarter' pencilled (INFOSYS
  PROSPECTUS (NASDAQ) · 11 MAR 1999); FY2000's slip and 6.3% on "six" (INFOSYS 20-F · FY2000 · FILED 3 MAY 2000), a dashed
  coral line from the first slip's end to the second's; 'helped, then faded' pencilled on "helped".
- F (62) a paper disc cut into twelve slices (THE COMPANY on "idea" / ALL ITS SHARES · A PICTURE) whose slices move apart
  on "owned"; WHO OWNED IT? on "who"; NEXT: V · THE SHARE on "clients" (held about 2.4 s); the coral arrow out LEFT at
  E(62) − 0.05; Veil 0.30; then scene.py's turn (U4 printed with `PAYOFF[4]`, the fold down to J5). 4F holds 3.2 s.

### What chapter 5 contains (V · THE SHARE, lines 63-78)

- A (63-65) 1994 (coral) on "ninety-four"; the 1999 prospectus's sentence on a RECREATION clipping (INFOSYS PROSPECTUS
  (NASDAQ) · 11 MAR 1999 / RECREATION · EXCERPT) with 'one of the first employee stock option plans in India' lit on "one";
  a GENERIC option certificate (STOCK OPTION / FOR EMPLOYEES · SEP 1994 / GENERIC · AN EXAMPLE / PRICE PER SHARE): ₹100 lands
  in its box on "hundred", SUBSTANTIALLY / BELOW MARKET (the prospectus's "substantially below the market price", re-worded
  for rule 5) on "below", its five tabs YEAR 1 ... YEAR 5 tear away one by one from "vesting" (turning coral), FIVE-YEAR
  VESTING on "five"; seven paper-doll founders stand to its right, lit on "founders"; on "not" a coral dashed border is
  drawn round the certificate (the plan) and FOUNDERS NOT ELIGIBLE · 1999 PROSPECTUS · 11 MAR 1999 lights.
- B (66-67) HOW IT REPORTED; a LEDGER (A LEDGER · ILLUSTRATION: grey rows, no numbers) closed, opens on "also"; FROM FY1995 on
  "ninety-five"; US GAAP stamped on its left page on "accounting"; the prospectus's excerpt on a RECREATION page (PROSPECTUS ·
  11 MAR 1999 / RECREATION · EXCERPT): 'U.S. GAAP reporting in fiscal 1995' lit on "accounting", 'one of the first public
  Indian companies' on "one", 'quarterly audited Indian financial statements in fiscal 1998' on "quarter"; QUARTERLY AUDITS ·
  FROM FY1998 on "ninety-eight"; index tabs Q1-Q4 slide out of the ledger, coral, on "every".
- C (68-70) P02 tipped in with two brass tacks: NASDAQ MARKETSITE, NEW YORK / A LATER PHOTO / PHOTO: BFISHADOW · CC BY 2.0; a
  listing ticket punched on "ninety-nine": NASDAQ · LISTED / 11 MAR 1999 / $34 PER ADS / 2 ADS = 1 SHARE (THEN) (chain
  re-tagged 1999); the FY1999 20-F letter's sentence on a RECREATION page (INFOSYS 20-F · 17 MAY 1999 / RECREATION · ITS
  LETTER), "the first India-registered company to be listed on a stock exchange in the United States" lit from "first" as
  the voice reads it; $70.38M on "seventy" / RAISED · 2.07M ADS / INFOSYS 20-F · 17 MAY 1999; MARCH 1999 · ADS PRICE: a paper
  ruler $30-$50, the coral dashed OFFER $34 line (on "ninety-nine"), the range slip set down on "never": HIGH $50.00, LOW
  $37.375 (on "below"), wholly above the line.
- D (71-73) ONE DOT = ONE PERSON: ≈ 5,390 staff dots (98 x 55 at 4C's pitch; OF ≈ 5,390 STAFF · 31 MAR 2000) printed on
  arrival; on "two hundred" ≈ 270 coral dots light, scattered among them (≈ 270 IN CORAL · 11 APR 2000), the camera pushes in
  among the dots, and the letter's second sentence prints in on its RECREATION page (LETTER TO THE SHAREHOLDERS · 11 APR 2000
  / RECREATION · EXCERPT · 20-F · 3 MAY 2000: "Our stock offer plan … was and continues to be a huge success – / we have
  around 270 dollar-equivalent millionaires in our workforce today …", 'around 270 dollar-equivalent millionaires' lit); pull
  back on line 72: 1D's flap C (APRIL 2000 · THE STAFF / ≈ 270 DOLLAR MILLIONAIRES / OPEN QUESTION C · ANSWERED) lit and
  ringed at E(71) + 0.05 (after the line: its front would repeat "270 dollar millionaires"), 'a huge success' lit on "huge",
  the flap opens on "plan" (`open_to` 0.62 pi, the title stays readable): THE STOCK OFFER PLAN; 9.2% on "nine" / ATTRITION ·
  FY2000 / THE SAME LETTER · 11 APR 2000. Chain re-tagged 2000 on "thousand".
- E (74-75) OPTIONS OFFERED · MAR 2001; 9,767 OF 9,831 on "ninety-nine" / EMPLOYEES · ≈ 99.3% · COMPUTED / ANNUAL REPORT
  2000-01 · FILED 4 MAY 2001; a 10 x 10 grid of paper SQUARES (ONE SQUARE = 1% OF EMPLOYEES: squares, not dots, so the dot
  stays one person), 99 turn coral on "ninety-nine", a coral dashed border (the plans) drawn round it on "offered" (chain
  re-tagged 2001 on "one"); six paper-doll founders stand outside it, lit on "founders": FOUNDERS ON THE BOARD on "board";
  'VOLUNTARILY EXCLUDED THEMSELVES' (their words) / FROM THE 1994, 1998 AND 1999 PLANS / ANNUAL REPORT 2001 on "by" (5E holds
  to E(75) + 0.25 so the quote reads ~1.1 s).
- F (76-78) REVENUE · US$ · ONE SCALE: FY1999 $121.0M (4C's bar) and the coral FY2004 bar rising past a printed dashed
  $1 BILLION line on "passed": $1,062.6M and PAST $1 BILLION on "billion", the line turning coral (INFOSYS 20-F · FY2004 ·
  FILED 7 MAY 2004); 23 YEARS (COMPUTED) on "twenty-three" as 23 year tabs pull out (1981–2004 · ONE TAB = ONE YEAR); the
  20-F's words on a RECREATION page (INFOSYS 20-F · 7 MAY 2004 / RECREATION · ITS WORDS: "… a one-time incentive payment to
  employees on the company achieving one billion dollars in revenues …", the first phrase lit on "one-time"); ≈ $23 MILLION
  / PROVIDED FOR IT / IN FY2004 on "twenty-three"; NEXT: VI · TODAY on "More" (held about 2.6 s); chain re-tagged 2004 on
  "four"; the coral arrow out RIGHT at E(78) − 0.05; Veil 0.30; then scene.py's turn (U5 printed with `PAYOFF[5]`, the fold
  down to J6 and the ch6 placeholder's 6A).

### Checked (stage 3; final code, final timing)

- `out/contact_ch04.jpg` (26 stills: one per line + the cut, the slide, the discs, the push-in and pull-back, the dots
  printing, the punch, the calendar, the strips, the slices) and `out/contact_ch05.jpg` (34: + the tabs tearing, the border,
  the ledger opening, the tabs, the ticket, the range slip, the dot push-in, the flap opening, the grid, the bars, the year
  tabs, NEXT); 1080p sheets of every station (`scratchpad/L035/s4a.jpg`, `s5a.jpg`, `s5b.jpg`); crops at every figure that
  lands in IV-V (`scratchpad/L035/lands45.jpg`: "?" until the word, then the figure; never an in-between value; years never
  change beside a figure); the 3->4, 4->5 and 5->6 turns (`out/strips_turns_s3.jpg`, 6 frames each: payoffs printed, numerals
  re-inked, the chain round the folds); the 720p drafts with the voice **`out/draft_ch04.mp4`** (200.0-256.5 s) and
  **`out/draft_ch05.mp4`** (252.5-328.0 s), with frames pulled from them (`out/draft_ch04_frames.jpg`,
  `out/draft_ch05_frames.jpg`).
- `checks35.py films/L035_infosys 0 330 0.1`: **0 findings** (chapters 1-5 and the turns). `rule435.py films/L035_infosys
  1 78`: only the accepted exceptions (line 11's name tags; the RECREATION pages of lines 27, 28, 36, 37, 42 and, new, 50,
  63, 66, 69, 76, 77). `make_beats.py`: 0 warnings. `python3 films/L035_infosys/facts.py`: every assert passes.
- Fixed after the passes: 4A's 2004 page wrapped to four lines and covered the INDIA card's title (page widened to 2,560);
  INDIA's sub DEVELOPMENT CENTERS overlapped the title (dropped: the page says it); 4B's headings sat right under the
  chain (all moved 40 px down); 4B's source line ran past the panel (short forms); 4C's push-in showed the end of the dots'
  source at the frame edge and its bar sources sat in the 74-80 % band (sources moved to the top, the bar scale lowered to
  6.5 px per $M, the push re-aimed); 4C's unit tag crowded ≈ 480 (moved up); 4F's label sat under the chain (disc moved
  right); 5A's clipping was 19.6 px caps (66 px Gelasio on a wider page, two lines asserted); 5B's page header ran past the
  page (PROSPECTUS · 11 MAR 1999); 5C's HIGH / LOW labels covered the ruler (the slip moved right: `RangeScale(slip_cx=)`; the
  page narrowed to 1,240); 5D's unit tag covered the staff line, its page footer ran past the page, the push-in caught the
  page's first letters (tag to its own row, footer shortened, push re-aimed); 5F's COMPUTED touched 23 YEARS; make_beats
  flagged FROM FISCAL 1995 / 1998 and BY APRIL 2000 (now FROM FY1995 / FY1998 and APRIL 2000 · THE STAFF).

### For stage 4, from stage 3

- **Timing unchanged** (the voice is final). Chapter 6 starts at L(79) = 327.04 s; the 5->6 turn lands on J6 at L(79) − 0.45
  and chapter 6's first key is due at L(79) + 0.45 .. 0.55 on 6A (x 27,000, y 21,000: row 6 travels LEFT, the dock is the
  panel's TOP-LEFT corner). 5F's last key is E(78) − 0.15 = 324.09; the arrow out RIGHT at E(78) − 0.05.
- **THE CHAIN's tags so far**: 1981 (1E) -> 1983 (2A) -> 1990 (2E) -> 1991 (3A) -> 1993 (3B) -> 1994 (4C) -> 1999 (5C) ->
  2000 (5D) -> 2001 (5E) -> **2004 (5F)**. Spoken years left for VI: 2021 (line 79), 2026 (lines 80-83 / 89). Still seven
  figures, never grown or split in IV-V (see "Done (stage 3)"); `ctx.chain_counts` / `ctx.chain_away` are empty.
- **Callbacks now on screen**: (a) **OPEN QUESTION C is ANSWERED** in 5D (1D's flap C again, ring C, THE STOCK OFFER PLAN under
  the flap) and 5E (the founders outside the grid); rings A and C are answered, **ring B is left for 6C** (3D's bundle and
  flap B: `Flap(..., open_t=, under=[...], open_to=0.62 * math.pi)` so the title stays readable; `ShareBundle(...,
  F.CERT_S, F.CERT_SUB_S)` with `tie_t` before the station's t_in); (b) **4C / 5D's staff dots** (`F.PPL_PITCH` 14, one dot =
  one person) can return in VI for 3,28,594 employees only as 1B's field (pitch 2.9): say the unit and do not mix the two
  pitches in one station; (c) **5F's bars** (`items.PaperBars`, $1 BILLION line) and **4C's bars** suit VI's revenue
  ($20,158M would need a new scale: one bar per scale, say so on screen); (d) `TileGrid` (a 100-square grid), `SliceDisc`,
  `PrintPage` (lines printing in on their words), `Ticket`, `RangeScale`, `OptionCert`, `Ledger` are reusable; (e) 5F's 23
  year tabs (`TabStrip(labels=[""] * 23)`) and the 12 years to the issue suit lesson 2 (PATIENCE: line 92 "12 / 23 years");
  (f) the 2004 GDM page (4A), the ESOP clipping (5A) and the governance page (5B) suit lessons 1 and 3 (share ownership; open
  books) as small callbacks.
- **LESSONS / LIMITS drafts** (stage 1's FILM BLOCK): `LESSONS[0]`, `[2]`, `[3]` repeat lines 91, 93, 94 word for word,
  `LESSONS[1]` shares "years to the" with line 92, and `PAST_RETURNS` is line 97's text: re-word them in a STAGE-4 BLOCK
  (never edit the FILM BLOCK) or show the words only where the rule allows; check with rule435 and make_beats.
- **Rule-5 habits** (stage 3): make_beats compares each typed piece with the line's TEXT (digits count there: "FROM FISCAL
  1995" was flagged; "FROM FY1995" passes), rule435 compares screen strings with the SPOKEN words (digits stripped). A
  card's front can repeat the voice even when it is a callback (1D's flap C front "≈ 270 DOLLAR MILLIONAIRES" vs line 71):
  light it after the line. Quotes stay on RECREATION pages (the accepted exception); short quotes as labels carry their
  source (5E's 'VOLUNTARILY EXCLUDED THEMSELVES' · ANNUAL REPORT 2001).
- **Pages**: a page header / footer must fit 0.82 × w at 66 px (≈ 41 px a character): use the short sources (`SRC_20F99`
  ... with "FY1999 · FILED " removed, "PROSPECTUS · 11 MAR 1999"); `PrintPage(show={line: t})` keeps a line as a grey row until
  its word.
- **New sound cues** (all existing kinds): ProjectCard 'pencil' (the scissors line, 205.7) + 'tear' (the parts, 207.2) +
  'slide' (all eight parts at once, 208.5); PaperDisc 'slide' (213.3, 218.6); PaperBars 'slide' per bar (224.0, 226.8, 236.0,
  313.65); DotField 'ticks' (231.5, 232.6, the 5D print); PunchCard 'tick' x 34 (240.65-241.8: a card-punch chatter);
  TearCalendar 'slide' (242.3); ShareStrip 'drop' (244.4, 246.2); SliceDisc 'slide' (251.85); OptionCert 'tear' x 5
  (264.5-265.1); Loop (no sound); Ledger 'slide' (269.35) + 'pop' x 4 (276.2-276.6); InkStamp 'stamp' (US GAAP, 270.6);
  Ticket 'tick' (the punch, 278.3) + 'pop'; RangeScale 'drop' (287.3); Flap 'pop' + 'slide' (295.1, 296.9); TileGrid 'ticks'
  (303.8, dur 0.6); TabStrip 'slide' (315.4); PrintPage 'pencil' (the lines printing, 292.3). Good fits: scissors on card, a
  card punch, wooden blocks for the bars, a rubber stamp, a ticket punch, paper slips set down; no cash register.
- **What is left for stage 4** (unchanged by stage 3): chapter VI (`chapters/ch06.py`, lines 79-97: OPEN QUESTION B answered
  with every caveat in the same station; the COPY flaps opened; P01; `F.DISCLAIMER` and `F.PAST_RETURNS` on screen; the
  dated "today" figures), the finale (`chapters/finale.py`, lines 98-99, the right 40 % empty from 408.382 s), continuity
  across I-VI (ch1-5 are final code; re-probe the 5->6 turn once ch06 exists), sound (stages 1-3's cue kinds) and an
  optional score, the mix, Whisper on the mix (listen to 11 and 87), the full 1080p render with captions and its review,
  the thumbnail (`thumb_t`), `credits.md` (R4 / R5 and P02 already listed), and the pipeline files (`tools/film_spec.py`).
  Timing is unchanged, so `meta.json` needs no re-run of `make_meta35.py` unless stage 4 changes a title.
- Speed: a 26-33-still contact sheet takes about 6-8 s; checks35 over 0-330 s about 3 s; the 720p drafts ran on 3 workers at
  2.1-2.7 frames/s a worker (`scratchpad/L035/draft_ch04.log`, `draft_ch05.log`).

### Unsure (stage 3)

- (Stage 4: the six figures were replaced by the Annual Report 2001's sentence on a RECREATION slip; see "Done (stage 4)".)
  **5E's six figures** followed the research's TRUE_SCALE note ("the six founders shown OUTSIDE the grid") and
  `FOUNDERS_STILL_THERE_1999` (six founders remained in 1999, prospectus). The Annual Report 2001 sentence names no count
  ("the executive directors who are also founders"), and Murthy's "Adieu, NSR" note (11 Apr 2000) suggests N. S. Raghavan had
  retired by then, so the count on the board in 2001 may have been five. The figures carry no number; the owner may prefer
  five, or no figures (only the label) in 5E.
- **5A's seven figures** stand for "the founders" as a class ("Founders of the Company are not eligible", 1999 prospectus),
  the film's established symbol; Ashok Arora had left by 1989 (second-hand), so in 1994 six founders were at the company.
- **4A's project card** (8 parts: 2 to the client site, 6 to India) is an ILLUSTRATION · NOT TO SCALE; the split is a
  picture of "some ... most", not a figure (the measured share, 68%, is 4B's).
- **5D's coral dots** are scattered at random positions (seed 35): the count is true (≈ 270 of ≈ 5,390), the positions are a
  picture. The letter's two dates differ (≈ 270 "today" on 11 Apr 2000; ≈ 5,390 employees at 31 Mar 2000): both dated.
- **5D's letter** is shown as an EXCERPT ("Our stock offer plan … was and continues to be a huge success – we have around 270
  dollar-equivalent millionaires in our workforce today …"): the cut drops "driven by a desire to share wealth with our
  highly driven workforce" and the sentence's end ("our attrition rate, at 9.2% ... is among the lowest in the industry",
  a self-description); 9.2% is shown as ATTRITION · FY2000 · THE SAME LETTER.
- **5E uses squares, not dots** (ONE SQUARE = 1% OF EMPLOYEES) where the brief said "a 100-dot grid", so a dot stays one
  person throughout the film.
- **4D shows no mechanism of the Y2K problem** (two-digit years etc. are not in the research): only Y2K, 'YEAR 2000
  CONVERSION PROJECTS', a generic punched card and the calendar turning to 2000.
- `out/draft_ch01.mp4` .. `draft_ch03.mp4` are kept (stage 4 may delete them).

## The voice (Chatterbox; built, checked, FROZEN)

- **Chatterbox** (`films/_kit/voice.json`: exaggeration 0.5, cfg 0.5, temperature 0.7), lead 0.4 s, tail **10.091 s**
  (`meta.json`; set by `set_tail35.py` so the end screen is exactly the last 16.0 s from L(98) − 0.4 = 408.382 s), one take
  per chapter (each line voiced on its own, seed 1000 x id + attempt, joined with 0.65 s pauses), chapter pauses **2.8 s**
  (`gap_after` of lines 17, 34, 49, 62, 78), line 97's `gap_after` **3.6 s** (the finale's lift-off), breathing gaps
  0.25-1.3 s. Total **424.383 s (7:04.4)**.
- How it was built (all logged): the pronunciation test first (`name_test35.py`, `scratchpad/L035/names.txt`,
  `scratchpad/L035/names/name_test.log`, small.en + medium.en, beam 5): Infosys, Pune, Narayana Murthy, Nandan Nilekani,
  N. S. Raghavan, Gopalakrishnan, K. Dinesh, Ashok Arora, Bengaluru, Nasdaq, lakh, crore, rupees and ESOP all heard right;
  Murty -> "Murti", Nilekani -> "Nilakani", Shibulal -> "Sibhulal / Sivulal", Electronics City -> "Electronic City"
  (accepted by sound); "one lakh seventy-eight thousand six hundred and fifty crore rupees" voiced cleanly, but line 80
  says "nearly one point eight lakh crore rupees" (shorter; the exact figure on screen); "ESOP" is never spoken. Then
  `tools/film_build.sh films/L035_infosys voice` voiced all 99 lines in one run (14:46-15:28 UTC, `audio/chatterbox.log`,
  build log `scratchpad/L035/voice_build.log`): small.en, 8 lines below 0.9, each a name or a spelling (1 "Murti Savings",
  10 "Puna", 11 "Nanda Nilakani", 12 "Sudha Mirdi", 22 "Nila Khani", 25 "license", 57 "IT", 96 "startups"); split_takes
  flagged **0** lines. Then `set_tail35.py`, `KEEP_TAKES=1 ... voice`, `word_times.py`, and **medium.en, beam 5, on ALL 99
  lines** (`audio/voice_check_medium.json`, `scratchpad/L035/medium.log`).
- **Fixed after the medium check** (`splice35.py`, L034's single-line method: the line re-voiced alone with the same
  settings, checked by small.en and medium.en, spliced into its take between its pauses; the first takes are in
  `scratchpad/L035/takes_v1/`; log `scratchpad/L035/splices.log`): **44** "Forbes India's" was heard "Ford's India's" by
  BOTH models (re-voiced: both exact); **53** "the work it billed" was heard "built" by both (RE-WORDED to "the work it
  charged clients for" and re-voiced: both exact; `make_script35.py` holds the new text); **69** the 20-F's
  "India-registered" was heard "India-register" by both (re-voiced: both exact); **11** "Nandan" was heard "Nanda" by both
  (re-voiced with `REQUIRE=nandan`, attempt 1 kept: medium.en "Narayana Murthy, Nandan Nilakani, N. S. Raghavan, S.
  Gopalakrishnan, K. Dinesh, S. D. Sibalal, and Ashok Arora", 0.89; `scratchpad/L035/splice11.log`); and the split had put
  line 93's "Three:" at the end of line 92 (the colon pause after "Three" taken for the boundary): `audio/overrides.json`
  {"cut_before": {"93": 67.30}} (found from T06's silences), re-split with `KEEP_TAKES=1`, medium.en then exact on 92 and 93.
  After every fix: `KEEP_TAKES=1 ... voice`, `set_tail35.py`, `word_times.py` (1,252 words, 67 pauses inside lines).
- **Accepted by sound** (the remaining medium.en differences): names written back by an English model (1 / 12 "Murti", 11
  / 22 "Nilakani", 11 / 22 "Sibalal / Shibuulal", 22 "Kay Dinesh" for "K. Dinesh", 48 "Electronic City"), spellings (25
  "license", 37 "liberalization", 57 "IT", 96 "startups", 53 "two-thirds"), number formats (3, 12, 55, 83: digits; 80-83 lakh
  / crore heard right), and 87 "11.2 Quora Rupees" (medium, four windows, stable) where small.en hears "11.2 Crore rupees":
  an English model's spelling of crore (L034 accepted "14 core" the same way). Stage 4 should listen once to 87 and 11 in the
  mix.
- **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice`
  (except with `KEEP_TAKES=1`, which only re-splits the same takes with `audio/overrides.json`):** every time in every
  chapter would move. (`hero` / `typed` may be edited; then run only `python3 .claude/skills/cinematic-film/scripts/
  make_beats.py --project films/L035_infosys`.) md5 of the frozen files: `scratchpad/L035/voice_hash.txt` (and
  `tools/long_film/L035/voice_hash.txt`); a copy of the frozen script.json: `tools/long_film/L035/script_frozen.json`.
- `audio/voice_check.json` (small.en, all 99, with the splices' results merged by `splice35.py`) and
  `audio/voice_check_medium.json` (medium.en, all 99, the re-voiced lines and 92-93 re-checked and merged) are complete;
  `audio/words.json` is written. **Commit** `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`,
  `audio/words.json`, `audio/voice_check*.json`, `audio/overrides.json` and `fonts/` with the film (the owner's job).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Reach, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I The start | `chapters/ch01.py` | 1-17 | 0.40 | 77.92 | 77.5 s | 243 | row 1 (y 0), right | BUILT (stage 1) |
| 2 II The wait | `chapters/ch02.py` | 18-34 | 80.72 | 140.03 | 59.3 s | 177 | row 2 (y 4,200), left | BUILT (stage 2) |
| 3 III The issue | `chapters/ch03.py` | 35-49 | 142.82 | 200.63 | 57.8 s | 180 | row 3 (y 8,400), right | BUILT (stage 2) |
| 4 IV The model | `chapters/ch04.py` | 50-62 | 203.43 | 252.87 | 49.4 s | 173 | row 4 (y 12,600), left | BUILT (stage 3) |
| 5 V The share | `chapters/ch05.py` | 63-78 | 255.67 | 324.24 | 68.6 s | 220 | row 5 (y 16,800), right | BUILT (stage 3; 5E fixed in stage 4) |
| 6 VI Today | `chapters/ch06.py` | 79-97 | 327.04 | 405.18 | 78.1 s | 238 | row 6 (y 21,000), left | BUILT (stage 4) |
| Finale | `chapters/finale.py` | 98-99 | 408.78 | 414.29 | 5.5 s + 10.09 s tail (end 424.38) | 21 | U6, then the lift-off to the whole floor | BUILT (stage 4) |

Total 424.383 s (7:04.4), 1252 spoken words, 99 lines; end screen 408.382-424.382
lines 1-17: 243 words, 77.5 s
lines 18-49: 357 words, 119.9 s
lines 50-78: 393 words, 120.8 s
lines 79-99: 259 words, 87.3 s

Pauses between chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`. **End screen**: the last
16 s are 408.382-424.382 (`meta.json` `end_screen`), from `L(98) − 0.4`; line 97 ends at 405.18 and its 3.6 s gap is the
lift-off.

## What stages 2-4 must know

- **The voice is final** (see above). Chapter 2 starts at L(18) = 80.72 s; the 1->2 turn lands on J2 at L(18) − 0.45 and
  the chapter's first key is due at L(18) + 0.45 .. 0.55 on 2A (x 27,000, y 4,200: row 2 travels LEFT).
- Keys: first `L(first) + 0.45 .. 0.55`, last `E(last) − 0.15`; arrive on a station about 0.45 s after its first line starts;
  the glide between two stations is 5,400 px along the card (about 1.0-1.4 s); holds drift zoom 0.885 -> 0.90 and a few px,
  the light (`light=`) walking to each line's hero, `strength` 0.24. Push-ins: frame them so every text is wholly in or
  wholly out (1B pushes to zoom 6 on dots only). (ch01's `hold(t_a, t_b, x, y)` helper does the arrive-and-drift pair.)
- **Rows go DOWN** (y = (ch − 1) × 4200). **Even chapters travel LEFT** (station A at x = 27,000; the arrow out points
  left; the DOCK is the panel's LEFT top corner). The J panel sits 5,400 px from station A: station A is not in the J hold,
  so it may be laid out at `L(first) − 0.6`.
- **THE CHAIN (the founding team, the courier)**: call `ctx.hop(ch, k, t_arrive)` for EVERY station you use (t_arrive =
  about your arrival key − 0.1; default walk 1.1 s; `dur=` for another), in order; `ctx.tags.append((t, "1983"))` re-tags
  the year (short text; Plex 104 world px). **Keep the dock free**: x ∈ [x ± 800 .. x ± 1800] (downstream side), y ∈
  [y − 800 .. y − 430] on every panel from the chain's arrival. scene.py adds the turns' path itself (along the card's top
  margin, y − 760). `ctx.extra_keys` (list of (t, x, y) or (t, x, y, s)) moves the chain elsewhere (e.g. three figures'
  worth "to the US" in 2B: today the chain is always 7 figures; to split or grow it, add an argument to `items.Chain` (a
  `counts=[(t, n)]` list) in items.py, not a second chain). Keys are sorted with the rest: keep them inside your own time.
- **No station may arrive half-empty**: lay every station out on arrival (pale `Plate`s, `LitTxt` in DIMTXT, `Flap`s with
  hidden fronts, ghost dots) and light things on their words. **A label that carries a figure is never readable before its
  word** (`Land` with `spin_from`, `LitTxt(dim_rgb=PAPER)`, or a `Flap` front).
- Lines are quick (Chatterbox reads about 3 words a second): most stations have 8-20 s.
- **One scale per comparison; ONE DOT = ONE PERSON for people** (`items.DotField`, pitch 2.9-3, `groups` / `gutter` /
  `heads` for blocks; say the unit on every station that counts with dots: `F.UNIT_DOT`); money as paper strips / squares
  / bars on one scale per station. Facts land at once (`add(ctx.Land(...))`), never roll. **Coral = the key figure / the
  mark; nothing else is coloured.**
- **Callbacks set up in ch1**: (a) **1D's OPEN QUESTION A** (1990 · AN OFFER TO SELL THE COMPANY / PRICE: $ ? / OPENS AT
  STOP II) -> **2E answers it** (lines 29-33: $1 MILLION, Forbes India's account): draw the same `Flap` (letter A) and open it
  (`open_t`, `under=[("$1 MILLION", 120, "fig", ACCENT_DEEP)]`), ring A again (`Ring` r 58 width 10 + the letter in `sten`);
  (b) **OPEN QUESTION B** (1993 · THE FIRST PUBLIC ISSUE / 100 SHARES: ₹ ?) -> **3D plants the bundle** (100 SHARES =
  ₹9,500, line 47 "Keep them in mind") and **6C answers** (lines 85-89, with every caveat); (c) **OPEN QUESTION C** (BY
  APRIL 2000 · THE STAFF / ≈ 270 DOLLAR MILLIONAIRES; FOUNDERS: OUTSIDE THE PLAN) -> **5D-5E** (lines 71-75); (d) **1C's two
  flaps** YOU CAN COPY / YOU CAN'T COPY -> **6D / 6E** open them (lessons / limits); (e) **1C's rotary phone and month strip**
  (`RotaryPhone`, `MonthPull`) -> 2C (a year for a phone, two for a licence: the strips on one month scale); (f) **1E's seven
  paper-doll founders** (`Dolls`) and THE CHAIN -> 2B (three of them in the US), 5A / 5E (the founders outside the option
  plan / the grid); (g) **1B's dot field** (7 x 46,942, the coral founder dots) -> 4C (480 -> 2,200 IT professionals at the
  same pitch), 5D (≈ 270 coral among 5,390), 5E (99 of 100), the finale; (h) **1A's stopwatch** (`Volvelle`) and WHILE YOU
  WATCH (`WatchCounter`, `F.watch_rs`) -> the finale (lines 98-99) may return to them; (i) **1F's coral block of ₹10,000**
  -> the finale (line 98 "Ten thousand rupees from her savings, at the start").
- **Care rules** (top of this file) for lines 18-22 (living people: roles and their words only), 29-33 (Forbes India's
  account, attributed), 35-37 (no politics), 41-45 (two IPO accounts, never merged), 63-77 (governance wording, Nasdaq
  wording, founders outside the plans as a fact), 79-97 (dated figures, the 100-share caveats, past returns, no advice, not
  affiliated).
- **Sizes** that read in 16:9 (world px at the station zoom 0.90; one world px = 0.45 px at 1080p; caps: Plex 0.698, Eczar
  0.662, Gelasio 0.693, Plex Mono 0.698, Caveat 0.61): heads 96-110; card titles 76-104; hero figures `fig` 170-330; notes
  76-84 (76 is the floor: 21 px caps); `Flap` footers 66 (mono); page text `serif` ≥ 68. **Plex Condensed is WIDE** (about
  0.59 em a character with tracking): measure long lines (`measure35.py`, `L035_PROJECT=` a scratch copy works too).
- **Photos**: `engine.Print(border=0.035, pin=False, sfx=False)` + `items.Pins` (two brass tacks) or drawn paper corners, the
  label and the credit as notes under it (84 / 76). No logo drawn; companies in plain type. P02 is planned for 5C, P01 for
  6A; P03 / P04 optional (photos.json says how to caption them).
- The FoldBoard is drawn LIVE close up and from one cached image far away (screen scale under 0.11: the finale). Props
  (pencils, offcuts, a bone folder) lie on the felt between the rows, never in a station frame.
- Sound (stage 4): items cue their own sounds (`PaintMark` / `Flash` "stamp" = the payoff printed, `NumeralLit` "pop",
  `Plate` / `Flap` "pop" when lit, `Flap` "slide" when it opens, `Dolls` "pop" per figure lit, `DotField` "ticks" (the print
  run, with dur), `Callout` "pop", `MonthPull` "slide", `PerfStrip` "tick" (lit) + "tear" (a NEW kind: the 40 squares coming
  away, 63.9 s), `Chain` "slide" per walk, `Ping` "pop", `Bracket` "pencil"; `Volvelle` and `WatchCounter` are silent (a
  soft stopwatch tick under 1A would suit). Good fits for this world: a quiet room tone with a far-off ceiling fan, paper
  slides and folds, a card being creased, a perforation tearing, a pencil, soft felt thumps when cards land, a printing-press
  thunk for the payoffs; no cash-register "ding" (nothing gloats).
- **The end screen**: `meta.json` `end_screen` {start, end, after line 97}; the placeholder finale already parks the whole
  world 6-54 % across, above the captions (the right 40 % is the dark beyond the felt).

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six panels over a TO BUILD line; the chain hops with it), so the film
always builds. Copy the shape of `chapters/ch01.py` (one block per station, A ... F, each ending with its camera keys and
its `ctx.hop`). `ctx.Land(...)` RETURNS a Num; wrap it in `add(...)`.

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) − 0.3, E(last) + 0.4]`. Items may appear up to
   0.8 s before `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there** (the payoff
   printed on the U panel at `E + 0.30`, held `E + 0.55 .. E + 1.10`, a swing toward the fold and down to the next J panel,
   held `L − 0.45 .. L − 0.10`, its numeral re-inked coral at `L − 0.30`). First key at `L(first) + 0.45 .. 0.55`, last key
   at `E(last) − 0.15`. Chapter 6 ends on its last station at `E(97) − 0.15`; the finale owns everything after.
2. **Own stations only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1800`, `y ± 800` of
   a panel's centre (type caps not above y − 840, everything 5 % inside, nothing readable below `y + 760`), and the DOCK
   free. Do not draw on the J / U panels (scene.py owns them). End the chapter with a coral `Arrow` out of station F along
   `ctx.along(n)` at the dock's height (y − 560) and a `Veil(ctx.board, ..., strength=0.30)`.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when `facts.py` asserts it: add the assert in a NEW block at the END of facts.py, never inside the
   verbatim MODEL BLOCK or stage 1's FILM BLOCK). **A fact lands at once: `add(ctx.Land(x, y, size, value, t, fmt=lambda
   v: F.SOME_S, spin_from=...))`** or is static / `LitTxt` / a `Plate` / a `Flap` front; never a rolling number.
4. **Honesty labels and care rules** above. Recreations go in `photos.json` `recreations` (add R2, R3 ... for yours).
5. **Show a phrase one way**: never type on screen, word for word, 3+ consecutive words the narrator says. Check with
   `rule435.py PROJECT first last` and `make_beats.py` (typed vs text). Quotes on RECREATION pages and name tags are the
   allowed exceptions.
6. **One accent: CORAL** (`ACCENT` fills / rings / marks / tags; `ACCENT_DEEP` as type on the card; `ACCENT_LT` on the felt)
   = the key figure / the mark. `INK` for type, `MUTE` for notes, `DIMTXT` for unlit labels, `GHOST` for unlit things. No
   other colour for meaning.
7. **No station may arrive half-empty**; no empty slot that reads as a missing image. Lay a station out on arrival and
   light things on their words. Build stations from **paper objects that move and change** (pop-ups, flaps, pull-tabs,
   volvelles, figures, perforations, folds); printed cards only for labels and sources.
8. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New
   reusable items go in `items.py` (add a line to its docstring).

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`; a case-insensitive SUBSTRING of the SPOKEN text: "nineteen", "Forbes", "lakh", "two hundred") |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once (returns the Num: add it). Num takes `font=` ("fig" for hero figures), `spin_rgb=` |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.ulabel(ch)` its U panel, `ctx.jlabel(ch)` its J panel, `ctx.along(ch)` the direction ((1, 0) odd, (-1, 0) even), `ctx.row_y(ch)`, `ctx.fold_x(ch)` (the fold's x) |
| `ctx.dock(ch, k)`, `ctx.hop(ch, k, t_arrive, dur=1.1)`, `ctx.tags`, `ctx.extra_keys`, `ctx.chain_counts`, `ctx.chain_away`, `ctx.courier` | the chain: its dock on a panel, its arrival there, its year tags, extra keys, (stage 2) its size over time and figures sent off and back (`items.Chain` counts / away); `ctx.courier` (the `items.Chain`) exists only after all chapters ran (scene.py builds it last) |
| `ctx.frame(t, x, y, w=3600, h=1600, zoom=None, rot=0, strength=0.3, radius=None, light=None)` | camera + light key that frames a block (its centre at 42 % down); returns the zoom; `ctx.fit(w, h)` = 0.90 for a station |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down (push-ins) |
| `ctx.head(text, x, y, t, size=110)`, `ctx.note(text, x, y, t, size=84)` | station header (MUTE, tracked) and source line (76-84) |
| `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.ACCENT`, `ctx.ACCENT_DEEP`, `ctx.ACCENT_LT`, `ctx.GHOST`, `ctx.DIMTXT`, `ctx.CREAM`, `ctx.PAPER` | colours (more in items.py) |
| `ctx.F` | `facts.py` |
| `ctx.board`, `ctx.band`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.FoldBoard`; `Veil(ctx.board, x0, y0, x1, y1, t, strength=)` sinks an old panel back), the caption mask, the payoffs (`items.PaintMark`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(97) + 0.1`) |

Items (items.py docstring): `FoldBoard`, `felt_tex`, `paper_tex`, `dot_tile`, `draw_card`, `BoardBand`, `Veil`, `Flash`,
`PaintMark`, `NumeralLit`, `SpeechPage` / `DocPage` (RECREATION pages; `hi=[(line, t)]`; `None` lines are grey rows),
`Pins`, `LitTxt`, `Rule`, `Arrow`, `Bracket`, `Ring`, `Loop`, `Ping`, `Check`, `Strike`, `wrap_words` (font "serif"),
`type_out`, `Plate` (+ `num=`, `subs=`, `title_font=`, `edge=`, `subs_early=`), `figure_path` / `draw_figure`, `Chain`
(+ `pos(t)`, `width()`), `Dolls` (+ `fx(i)`), `Volvelle`, `WatchCounter`, `DotField` (+ `dot_xy(i, g)`, `head_xy(g)`,
`width()`, `rect()`; `groups`, `gutter`, `heads`), `Callout`, `Flap` (+ `open_t`, `under`), `PerfStrip` (+ `sq_xy(k)`,
`cols`, `tear`), `RotaryPhone`, `MonthPull`, `QuoteMark`; chapter 1's local `CardBack` and `Thread` live in ch01.py.
**Stage 2 added** `FoldMap`, `IdTag`, `Scooter`, `TabStrip`, `Crate`, `Banknote`, `PhrasePage`, `InkStamp`, `SlideFlap`,
`OfferEnvelope`, `TearCalendar`, `Lifebuoy`, `AppForm`, `BlockStack` (+ `block_rect(i)`), `PaperDisc` (+ `wedge_xy()`),
`ShareBundle` (+ `stamp_xy()`), `LandPlot`, `ReceiptPad`, `FlipCard`; `Chain(counts=, away=)` and `Flap(open_to=)`;
ch02's local `_Card` (a plain backing card) and ch03's local `_Building` live in their chapters.
**Stage 3 added** `SlotCard`, `ProjectCard`, `PunchCard`, `PaperBars` (+ `top(i)`), `ShareStrip` (+ `slip_right()`),
`SliceDisc`, `OptionCert` (+ `box()`), `Ledger`, `Ticket`, `RangeScale` (+ `y_of(v)`), `TileGrid` (+ `rect()`, `cell(i)`),
`PrintPage` (`show={line: t}`) and `DotField(coral_idx=)`.

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L035_infosys/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L035_infosys/probe_ch.py 2 --extra 82.5,85      # add in-between moments
python3 films/L035_infosys/probe_ch.py 0 --times 78,79.5 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L035_infosys/probe_ch.py 7                      # the finale (lines 98-99 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L035_infosys --t0 78 --t1 203 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
```
Helper scripts (stage 1): `/tmp/claude-0/s/304593061043/scratchpad/L035/tools/` (durable copy with a README:
`tools/long_film/L035/`): `checks35.py PROJECT T0 T1 [step] [maxspeed]` (every text at the camera's holds: EDGE 5 % / 7 %,
LOW under 74 %, SMALL under 20 px caps at 1080p with L035's cap heights, OVER overlaps; items' `texts_for_check(res, t)`
get the time), `rule435.py PROJECT first last` (show a phrase one way), `strips.py PROJECT OUT t0:t1[:n] ...`,
`sheet35.py PROJECT OUT t,t,... [cols]` (1080p tiles), `still35.py`, `view35.py` (a FORCED camera), `frames.py VIDEO OUT
t,t,...`, `frames_exact35.py`, `stills_png35.py`, `measure35.py` (string widths), `medium_check.py PROJECT [ids]` (Whisper
medium.en, beam 5), `line_retest35.py PROJECT ID [AUDIO]` (one line, four windows), `make_meta35.py` (writes meta.json
from facts.py and the timing and measures the description as `pipeline/upload.py` builds it), `heroes35.py` (hero /
typed; asserts text / spoken / gap unchanged against `script_voiced.json`), `notes35.py` (fact_notes), `chtable35.py`
(the chapter table), `set_tail35.py` (the tail for an exact 16 s end screen), `make_est35.py` (a scratch copy with an
estimated timing; probe it with `L035_PROJECT=...`), `splice35.py ID [offset]` (re-voice one line and splice it into its
take; tts-venv python; `REQUIRE=word` keeps only an attempt both models hear the word in; then `KEEP_TAKES=1 ... voice` +
`word_times.py`), `name_test35.py` + `names.txt` (the pronunciation test), `make_script35.py` (wrote script.json's text /
spoken / gap: do NOT re-run, the voice is frozen), `assemble_facts35.py` (built facts.py: do NOT re-run; later blocks are
appended by hand), `assemble_items35.py` (built items.py from `scratchpad/L035/items/*.py` + L034's generic items: do NOT
re-run once a later stage edits items.py), `merge_vc.py`, `word_mask35.py` (from L033 / L034, for stage 4). **Stage 2 added** `heroes35_s2.py` (hero / typed of lines 18-49;
asserts the voice fields unchanged and nothing else touched) and `landcheck35.py PROJECT OUT.jpg t:x0,y0,x1,y1 ...` (1080p
crops at the moments figures land: look for in-between values); both in `scratchpad/L035/tools/` and
`tools/long_film/L035/`. **Stage 3 added** `heroes35_s3.py` (hero / typed of lines 50-78; same asserts) and
`facts/stage3_block.py` (a copy of the STAGE-3 BLOCK); both in `scratchpad/L035/tools` (or `facts`) and `tools/long_film/L035/`.

## Known quirks and traps

- `cond` = IBM Plex Sans Condensed SemiBold (caps 0.698 em; WIDE: about 0.59 em a character with tracking); `fig` = Eczar
  Bold (0.662); `sten` = Eczar ExtraBold (0.666); `serif` / `serifb` = Gelasio (0.693); `mono` = IBM Plex Mono Medium
  (0.698); `hand` = Caveat SemiBold (0.61; it needs ≥ 73 world px for 20 px caps). All have ₹ ≈ · − –; **`fig`, `sten`
  and `hand` have NO →** (it prints "¤"): use `items.Arrow` or a colon. The engine resolves custom roles from
  `fonts/<role>.ttf`.
- skia-python has no `Path.makeTransform`: use `items._xf(path, matrix)`.
- **DotField**: at the station zoom a dot is ~1.3 px at 1080p: the field draws a flat printed tone below 1.6 screen px a
  dot and the dot tile from 2.6 px (a crossfade between); the tile is periodic and drawn with `_tile_periodic` inside one
  layer (no seams). Moire can flicker briefly during a fast zoom; holds are clean. Pushing in to see dots needs zoom ≥ 4.
- `Flap` fronts are hidden until `lit_t` (the "?" or the figure appears on the word); its footer is mono at ≥ 66.
- `LitTxt(dim_rgb=PAPER)` is invisible on the card until lit (checks still see it as visible: keep its box clear).
- make_beats' chronology lint reads ANY 4-digit 1000-2099 number in `text` as a year; "1980s" does not match.
- `kit.Num` with `spin_from` shows "?" per digit and keeps symbols ("₹??,???", "≈ $?,???").
- facts.py: later blocks never redefine a MODEL BLOCK or FILM BLOCK name (scan before adding; L033 lost a label that way).
- A render worker re-loads scene.py, the chapters, items.py and facts.py for every chunk: never leave a half-written file
  in the film folder while a render runs (work in a scratch copy: `L035_PROJECT=<dir>` for probe_ch.py; `make_est35.py`'s
  copy needs `scratchpad/L035/_kit` -> `films/_kit`, a symlink).
- Wikimedia (API and upload.wikimedia.org) answered 429 after one request on 29 Dec 2026; Openverse was not tried (it hung
  for L034). One try, no loops.
- Chatterbox: the split can take a colon pause after a number word ("Three:") for the line boundary when the line starts
  with it: check medium.en on list lines ("One: ... Four: ...") and fix with `audio/overrides.json` `cut_before`.

- (stage 4) Frames before a cut are unchanged by later chapters only if no camera key's tangent can feel them: the engine's
  Fritsch-Carlson spline limits slopes (a tangent can depend on the NEXT key through the limiter), so cut where x and the zoom
  have local extremes (the turn's mid-point) and prove it (`camcmp35.py`, a pixel compare of frames before the cut).
- (stage 4) `Chain` tags: a tag of "" hides the year tag (the finale does it as the type fades). `ctx.chain_counts` grows the
  chain about its centre: keep room on the card for the wider chain.
- (stage 4) The stock highlighter caption never wraps or shrinks: a long run of names (line 11) overflowed the frame;
  `burn_captions_end.py` splits any chunk wider than 88 % of the frame. Check a caption sheet after every burn.
- (stage 4) A worker of `render_final.py` reloads the film per chunk: edit film files only between chunks, by writing a temp
  file and renaming it (atomic), or in the scratch copy.

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the voice
      (built, checked with small.en and medium.en on all 99 lines, 4 lines re-voiced, 1 boundary fixed, FROZEN), meta.json
      (description measured: 2,448 / 3,995 bytes), photos.json + assets (4 reused: P01-P04), credits.md (draft), LAYOUT.md,
      the scaffold (scene.py, items.py, probe_ch.py), chapter 1 built, probed, checked, stripped, 720p draft with its frames
      sheet (`out/draft_ch01.mp4`, 0-82.5 s, 1280x720 with the narration, rendered in 315 s on 3 workers; log
      `scratchpad/L035/draft_ch01.log`); helper scripts in `tools/long_film/L035/`.
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json`,
      `audio/overrides.json` and `fonts/` with the film (the owner's job: this stage does not commit or push).
- [x] Stage 2: chapters II-III (`chapters/ch02.py`, `ch03.py`; lines 18-49): OPEN QUESTION A answered (2E), the IPO's two
      accounts kept apart (3C), the bundle of 100 shares planted with flap B shut (3D); hero / typed of 18-49 (make_beats 0
      warnings); the 1->2, 2->3, 3->4 turns probed; contact sheets; 720p drafts with frames; checks35 0 findings (0-203.5 s);
      rule435 clean but for the accepted exceptions; R2 / R3 in photos.json and credits.md.
- [x] Stage 3: chapters IV-V (`ch04.py`, `ch05.py`; lines 50-78): OPEN QUESTION C answered (5D-5E), P02 in 5C; hero / typed
      of 50-78 (make_beats 0 warnings); the 3->4, 4->5, 5->6 turns probed; contact sheets; 720p drafts with frames; checks35 0
      findings (0-330 s); rule435 clean but for the accepted exceptions; R4 / R5 in photos.json and credits.md.
- [x] Stage 4: the 5E fix; chapter VI (`ch06.py`, lines 79-97: OPEN QUESTION B answered with every caveat; the COPY flaps
      opened; P01) and the finale (`chapters/finale.py`, lines 98-99, the right 40 % measured empty from 408.382 s); continuity;
      effects and a code-made score; the mix (-15.0 LUFS, -1.7 dBTP); Whisper medium.en on the mix; the full 1080p render with
      captions, reviewed (two chunks re-rendered); the thumbnail (`thumb_t` 9.25); `credits.md`; the pipeline files
      (`tools/film_spec.py`). See "Done (stage 4)".
- [ ] The owner: listen once (the effects and the score are judged by measurement only), commit, upload / schedule (Mon 25 Jan
      2027, 23:30 IST = 2027-01-25T18:00:00Z); add THE FOLD-OUT to `pipeline/briefs/looks_used.txt`.
