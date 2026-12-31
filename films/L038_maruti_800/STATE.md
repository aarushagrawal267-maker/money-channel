# L038_maruti_800: build state (read this first, then LAYOUT.md)

STATE: FINISHED (stage 4, 31 Dec 2026 UTC): chapters I-VI and the finale built, sound and score made in code and mixed, the
full 1080p render reviewed (and captioned), the thumbnail chosen, the upload files written (`tools/film_spec.py`). Nothing is
uploaded, scheduled, committed or pushed (the owner's job: listen once, commit, upload / schedule Mon 1 Feb 2027, 23:30 IST =
2027-02-01T18:00:00Z). See "Done (stage 4)" below; stages 1-3's notes follow it unchanged.

Long cinematic film, 1920x1080, **7:21.8 (441.764 s)**, 96 lines, **1,325 spoken words** (by `split()` of `spoken`),
6 takes (= the 6 chapters; lines 95-96, the finale, are inside take 6). **"Maruti 800 History: How a ₹47,500 Car Put India
on Wheels"** (57 characters: the researcher's TITLE_IDEA, kept: the searched phrase "Maruti 800 history" first; the gap "how
... put India on wheels" is paid off (the frozen market, the partner, the queue, the suppliers, control, the end of the car,
the honest limits); the price is "about ₹47,500" in the voice (line 6 adds "Other reports say forty-eight to fifty thousand")
and on screen (1B: OTHER REPORTS: ₹48,000–50,000 · CITY AND EX-SHOWROOM BASIS NOT DOCUMENTED), and in the description. The
safe alternative "How Did the Maruti 800 Put India on Wheels?" is kept in `title_alternates` if the owner prefers no price in
the title). Airs **Mon 1 Feb 2027, 23:30 IST** (= 2027-02-01T18:00:00Z). A NEW topic, pillar **case_study**, currency INR
(lakh / crore), India first. Facts ONLY from the verified research of 30 Dec 2026 (`pipeline/specs/L038_maruti_800_research.py`,
`pipeline/specs/L038_maruti_800_sources.md`): no new research. Related films (looks NOT reused; nothing repeated): 148
(Ambassador Short: none of its numbers or its lesson line), 088 (Tata Nano: one line of contrast at line 94, no numbers), L036
(mentions Maruti Udyog only in a court case: NEVER connected), L035 / L032 (their CARE habits). Built in 4 stages: stage 1
(this) facts, script, voice, metadata, photos, layout, scaffold and chapter 1; stage 2 chapters II-III; stage 3 IV-V; stage 4
VI, the finale, continuity, sound, the full render, thumbnail and pipeline files.

## CARE RULES (every stage, every frame; from the research file's CARE section and the brief)

- **No investment advice.** Never buy / hold / sell, no price target, no "if you had invested". The market value is shown
  **ONCE** (6E), dated: ≈ ₹4.08 LAKH CRORE · AS OF 29 DEC 2026 · COMPUTED FROM THE NSE CLOSE (`F.MCAP_S`, `F.SRC_MCAP`), with
  "Past results do not predict future returns. For education only. Not investment advice." on screen (`F.CARE_PAST`, also
  `F.PAST_RESULTS`, `F.NOT_ADVICE`); the voice says line 86 "Past results do not predict future returns." Show the bad with
  the good: Q2 FY2026-27 profit fell 26.9% (line 84; "mark-to-market losses on invested surplus"). No IPO-return story.
- **No politics.** "The government" with dates; no minister, party or Prime Minister named or shown; no ceremony photos (the
  first-keys ceremony is never shown or described); "the 1991 economic reforms"; "car making was delicensed in 1993" (as the
  file words it); "a GST cut on 22 Sep 2025" (no credit to anyone). Not "was it sold too cheaply?".
- **Living people** (R. C. Bhargava, Toshihiro Suzuki, Hisashi Takeuchi, C. V. Raman, Puneet Dhawan, Hormazd Sorabjee): roles,
  dates and their own published words only; "Bhargava recalls" for his memories (lines 18, 23, 33-38); no praise adjectives;
  no portraits.
- **The dead**: Osamu Suzuki is NOT named (his death date is SECOND). Harpal Singh, a private person: name, "an Indian Airlines
  employee", "won the chance in a lucky draw", "paid about ₹47,500"; the restored car at the headquarters (PTI) may be mentioned;
  nothing more; no photo of him or his family.
- **No hero worship**: many hands (the government company and its managers, Suzuki's engineers, suppliers, dealers, service
  workshops, workers, buyers, timing). Line 96 ends on "one small car and many hands". Bhargava's own line (92): "Maruti
  succeeded in growing because it actually met the real needs of the market."
- **Competitors factually**: Hindustan Motors (Ambassador), Premier (Padmini), "two makers had shared the market for decades";
  never "dinosaurs", never what they "lacked".
- **The price**: "about ₹47,500" (the first buyer's price, Autocar x3); other reports ₹48,000-50,000; basis undocumented. The
  15.6-years-of-income figure is COMPUTED (World Bank, per person, not per household; "early buyers were the better-off").
  ₹8.3 lakh is "in 2025 rupees, using consumer prices", never "what it would cost today" (screen only if used).
- **Different measures**: market share (cars vs retail vs domestic) and localisation are labelled dot by dot, never one line.
  The 1980s localisation percentages, 1982 rival prices, the 2.87 million figure and the booking-date snippets are SECOND or
  replaced: left out. Do not draw the government's stake path (its sources do not add up); draw Suzuki's ladder only.
- **Plain type**: Maruti, Suzuki, Hindustan Motors, Premier in plain type; no logo drawn as artwork; drawn cars are GENERIC
  small-car shapes (`items.draw_car`; 1B says DRAWN CARS ARE GENERIC SHAPES, NOT THE REAL DESIGN); real cars only in credited
  photos (P01).

## Honesty rules (screen)

- **Dates that won't go stale**: Maruti Suzuki's Q3 FY2026-27 results will likely be out before 1 Feb 2027. "Today" figures are
  ALWAYS dated: FY2025-26 (the year to March 2026: `F.FY26_LABEL`) as the main numbers; Q2 FY2026-27 only with QUARTER TO SEP
  2026 (`F.Q2_LABEL`, `F.SRC_Q2`); the market value only AS OF 29 DEC 2026 · COMPUTED FROM THE NSE CLOSE. Never "latest" or "now
  worth". Line 32 says "Recently" (the Alto K10 price of 22 Sep 2025: `F.SRC_ALTO` must be on screen with it); line 53 "Today it
  buys from more than 450 direct suppliers" (FY2025-26 on screen); line 72 "has since reached 58.53%" (31 MAR 2026 on screen).
- **Facts land at once**: `ctx.Land(...)` (no roll; `spin_from=` shows "?" until the word), a lit `JobCard` (subs hidden until
  `lit_t`), a `Stencil(lit_t=..., ghost=True)` (laid out as an unreadable ghost, lit on its word), a `LitTxt`. Trays MOVE and
  light, the rack's slider moves, but no typed number ever passes through a wrong value; a year is never shown next to the
  wrong figure. A label carrying a figure is never readable before its word (the frame-0 hook figures are the one exception:
  they ARE the hook).
- **Rule 5 (show a phrase one way)**: never type 3+ consecutive words the narrator says in that line (`rule438.py`). Accepted
  exception (chapter 1): the frame-0 question HOW DID ONE SMALL CAR / PUT INDIA ON WHEELS? (line 4 says it: the hook). Watch:
  "cars a year", "the whole market", "of its sales", "suzuki of japan", "a government company", "why did the", "the car itself",
  "R. C. Bhargava" (line 18 speaks it: chapter 1 types BHARGAVA RECALLS instead).
- **Chronology lint** (make_beats reads any 4-digit 1000-2099 number in `text` as a year): take 1 (exempt) 1983, 2026, 1983,
  1981, 1982, 1982; take 2: 1983; take 3: 1987; take 4: none; take 5: 1987, 1992, 1997, 1998, 2000, 2002, 2003, 2007; take 6:
  2010, 2010, 2014, 2026, 2026, 2026. Every other year is ON SCREEN ONLY. The voice is frozen anyway.
- Honesty labels in facts.py: `F.RECREATION`, `F.COMPUTED`, `F.NOMINAL` ("ALL ₹ FIGURES NOMINAL"), `F.NOT_ADVICE`,
  `F.PAST_RESULTS`, `F.NOT_AFFILIATED`, `F.DISCLAIMER`, `F.CARE_PAST`, `F.DRAWN_CAR`. Recreations go in photos.json
  `recreations` (R0-R12 so far; add R13, R14 ...).

## The look (details in LAYOUT.md)

**THE LINE.** An Indian car plant's assembly hall seen from straight above on a winter morning: a pale swept concrete floor
(saw-cut joints) crossed by soft bands of sun from the north-light roof; ONE steel slat conveyor winds the length of the hall in
six rows (one per chapter; rows go DOWN; odd rows run right, even rows left; the slats RUN), turning down in a 180-degree bend at
each row's end (the turn between chapters follows the bend); jade walkways with white edges and chevrons; ochre bay outlines
with the bay code stencilled at the bottom left; square concrete columns and props (pallets of crates, parts trolleys, steel
bins, a hose reel) in the gaps; J / U plates are painted floor panels (jade border; the numeral re-painted firebrick as the
chapter starts; the payoff stencilled as it ends). The courier: one generic small car rides the belt (parks at the bay's far
edge, runs round each bend). **THE UNIT: ONE CAR SHAPE = 1,000 CARS; ONE TRAY = 40 SHAPES = 40,000 CARS** (India's whole car
output around 1983). Physical objects that move and change (trays that light, dashed goal trays, cars under dust covers that
are pulled off, a share rack with a sliding block, swinging manila tags, a rubber stamp, the running belt); manila job cards on
clipboards for labels and sources only; floor stencils for headings. **ONE accent: FIREBRICK** (the last 800's colour). Type:
Big Shoulders Stencil Display (stencil / fig), Rajdhani (cond / condb / label), Courier Prime (mono), Kalam (hand). New for the
channel (checked against `films/*/STATE.md` and `pipeline/briefs/looks_used.txt`: 147 was a factory floor AT NIGHT with cable
drums, 132 a bottling line at night, 144 a mountain road with km stones; no daylight assembly hall, conveyor, car-shape trays,
covered cars, share rack, firebrick or stencil face before).

## Done (stage 4, 31 Dec 2026): chapter VI, the finale, continuity, sound and score, the full render and review, thumbnail, upload files

Files stage 4 added or changed (git untouched; the owner commits): `chapters/ch06.py`, `chapters/finale.py` (new; it holds
`_sound`, the film's whole cue list, built when `render.py --cues` asks for it), `make_score.py`, `make_sfx.py`, `mix_final.py`,
`burn_captions_end.py`, `render_final.py` (new; L037's methods, this film's sounds, score and settings), `sfx_cues.json` /
`sfx_cues_final.json`, `audio/score.wav`, `audio/sfx.wav` (24-bit), `audio/mix_music.wav` (the ducked score stem),
`audio/mix.m4a` (all derived; rebuilt by the commands below; `mix_final.py` writes and uses `audio/duck_key.wav`, the steady duck key, deleted after the mix),
`facts.py` (a **STAGE-4 BLOCK** above the "later stages" line, written by `insert_block38_s4.py`: everything outside it is
byte-identical to stage 3's facts.py, md5 7dfd5368...; every assert passes), `items.py` (a stage-4 section at the END, listed in
its docstring: `Courier.repaint`, `wind_down`, `CityTiles`, `FlapBoard`, `ProfitBars`, `RunCost`, `CautionPanel`, `Glint`,
`GlowBox`, `LineGlow`; nothing above it changed: the two patches keep every earlier frame as it was), `script.json` (hero / typed
of lines 75-96 by `heroes38_s4.py`; id / text / spoken / gap_after of all 96 lines asserted unchanged), `beats.md` (0 warnings),
`photos.json` (R13-R18 added; still P01 only), `credits.md` (rewritten from the film), `meta.json` (`thumb_t` 135.5 and its
note; three chapter titles made plainer; the description's notes use ₹ instead of "Rs"; nothing else), `LAYOUT.md` (VI and the
finale as built), this file. **The voice files are unchanged** (md5 of `audio/takes/*.wav`, `narration.m4a`, `timing.json`,
`words.json` equal to `voice_hash.txt`). scene.py and chapters 1-5 untouched. Chapter 6 and the finale were built in a scratch
copy (`scratchpad/L038/s4/dev/L038_maruti_800`; audio / assets / fonts symlinked) while chapters 1-5 rendered.

### What chapter 6 contains (VI · THE END OF THE CAR, AND THE LESSON, lines 75-94; row 6, travelled LEFT; all six stations)
The module's docstring has every detail. Every figure / date lands on its word ("?" until then); labels arrive on their words.
- **6A (75-76) 2010 · LOSING POPULARITY**: Autocar India's own sentence (13 Feb 2010) typed on a RECREATION card on "Autocar",
  "rising buyer aspirations" marked on "aspirations" and "the Alto" on "Alto"; the 800 parked, the ALTO · ITS SIBLING rolls up
  off the belt on "sibling", a firebrick arrow BUYERS on "pulling"; the tag THE 800 / NOT UPGRADED / FOR BS IV NORMS lit on
  "upgrade", BS IV EMISSION NORMS / APRIL 2010 ONWARD on "April"; 13 city tiles (ILLUSTRATION · 1 TILE = 1 CITY · NOT A MAP)
  whose little cars drive out on "left", 13 BIG CITIES / 800 SALES STOPPED THERE on "thirteen" (Autocar India 2010; PTI 2023).
- **6B (77-79) THE LAST 800** (chapter VI's revealing move): the camera ARRIVES PUSHED IN low on the line (zoom 1.25, the belt
  at 77 % of the height): C. V. Raman's words typed on a RECREATION card on "last" (EXECUTIVE DIRECTOR · JUST-AUTO (PTI) · 10 FEB
  2014; "stopped ... completely" marked as the line stops), and a manila tag that mirrors 1B's first-delivery tag: THE LAST 800 /
  SAT 18 JAN 2014 on "eighteenth" / GURGAON PLANT on "Gurgaon" / 'FIREBRICK RED' on "Firebrick" / TO SHILLONG on "Shillong" (PTI
  2023 · DRIVESPARK 2014); the courier waits on the belt under the tag (`ctx.hops`) and **on "Firebrick" it takes firebrick paint
  (`Courier.repaint`, a sheen sweeps over it) and the line winds down to a stop over 1.8 s (`items.wind_down`: the slats
  decelerate evenly; `board.stop_t` = 346.9 s; the belt stays stopped to the end)**; the courier then drives on along the
  stopped belt (the last car leaving) and stays firebrick. On line 78 the camera PULLS BACK (the card and the tag clear) to the
  whole run on 1A's scale (token 21, pitch 128 x 134): MARUTI 800s MADE, IN ALL: 73 trays (2,920 shapes) lit and **29.2 LAKH** on
  "twenty-nine" (= 73 TRAYS · DEC 1983 – JAN 2014), **≈ 2.4 LAKH EXPORTED** in the yard's last row on "two point four", 26.8 LAKH
  SOLD IN INDIA · PTI · 14 DEC 2023; beside it FY2025-26 · ONE YEAR'S SALES: 60.6 trays lit with **24,22,713** on "sales" (line
  79); **= LESS THAN 15 MONTHS** on "fifteen" / OF FY2025-26 SALES · ≈ 14.5 MONTHS · COMPUTED.
- **6C (80-81) WHY STOP MAKING IT?** (1C's question C in its own words): Puneet Dhawan's words typed on "Buyers" (DGM (2014) · TO
  AFP · DAWN · 9 FEB 2014; "a more modern car" marked on "modern"); just-auto's own words typed on "rules" ("without considerable
  investment in re-engineering", marked on "re-engineering"); **OPEN QUESTION C answered here**: a NEW covered car C, its tag lit
  on "Why", uncovered as line 81 begins and ringed on "outgrown"; the card QUESTION C / ANSWER: THE COMPANY OUTGREW IT / BUYERS ·
  NEW NORMS · COST lit on "outgrown" (1C's three cars stay covered).
- **6D (82-84) MARUTI SUZUKI NOW · DATED**: FY2025-26 · APR 2025 – MAR 2026, **24,22,713** on "twenty-four" with 1A's 60.6 trays
  lit (CARS SOLD · = 60.6 TRAYS; FY2025-26 RESULTS · 28 APR 2026); cards FY2025-26 · NET SALES **≈ ₹1.74 LAKH CRORE** on "one" and
  FY2025-26 · NET PROFIT **≈ ₹14,445 CRORE** on "fourteen"; QUARTER TO SEP 2026 (RESULTS · 27 OCT 2026): A RECORD on "record",
  **6,96,654** and 17.4 trays (CARS SOLD · = 17.4 TRAYS, COMPUTED) on "six lakh"; two steel bars on one scale (NET PROFIT · JUL–SEP
  QUARTER · ONE SCALE: 2025 / 2026): the 2026 bar fills to 73.1 % on "profit", the missing part hatched firebrick and **−26.9%** on
  "twenty-six point nine", THE COMPANY'S REASON: "OWING TO MARK-TO-MARKET LOSSES ON INVESTED SURPLUS". The frame-fixed honesty
  line (`ctx.disclaimer`: FOR EDUCATION ONLY · NOT INVESTMENT ADVICE · NOT AFFILIATED WITH MARUTI SUZUKI OR SUZUKI) shows from
  L(82) - 0.5 to E(86) + 0.6 (6D-6E only; gone long before the end screen).
- **6E (85-86) ONE DAY'S MARKET VALUE** (the market value ONCE): a split-flap board (`items.FlapBoard`) shows '?' in every cell
  until "four", then each cell flips once: **≈ ₹4.08 LAKH CRORE**; AS OF 29 DEC 2026 · COMPUTED FROM THE NSE CLOSE / NSE CLOSE, TUE
  29 DEC 2026: ₹12,963 A SHARE / × 31,44,02,574 SHARES (31 MAR 2026) / PRICE: YAHOO FINANCE (NSE DATA) · SHARES: ANNUAL REPORT
  2025-26; painted in the world: FOR EDUCATION ONLY · NOT INVESTMENT ADVICE, and PAST RESULTS DON'T GUARANTEE FUTURE RETURNS lit on
  "Past" (re-worded: the CARE wording PAST RESULTS DO NOT PREDICT FUTURE RETURNS would type line 86 word for word).
- **6F (87-94) WHAT TO TAKE AWAY / THE LIMITS**: four lesson strips, each an object from the film beside a manila card (LESSON n
  OF 4, the lesson lit on its line): SIZE IT TO THE NEED (2A's car with its four seats lit), BORROW KNOW-HOW (2B's engine crate,
  its bores lit), BUILD LOCAL SUPPLIERS (4D's coin tray, 91 of 100 turn brass), RUNNING COST COUNTS (a tray with a price tag, a
  fuel can and a spanner, brightened in turn); GENERAL LESSONS · NOT ADVICE; line 92 (Bhargava's line) is spoken, not typed: a
  bracket under the four and his source only (BHARGAVA · AUTOCAR PROFESSIONAL · 14 AUG 2022), lesson 1 ringed on "needs"; THE
  LIMITS: four floor-painted caution panels (`items.CautionPanel`, ochre and dark hatching) lit on "protected" / "government" /
  "reported" / "timing": PROTECTED MARKET · GOVERNMENT OWNER · TAX CONCESSIONS, REPORTED (under it "SEVERAL TAX CONCESSIONS WHICH
  FAVOURED MARUTI CARS" · H. SORABJEE · AUTOCAR INDIA · 14 DEC 2013 · HIS VIEW) · TIMING; SURVIVORSHIP on "survivor's", ANOTHER
  "PEOPLE'S CAR", LATER: / BIG BOOKINGS, THEN IT FAILED on "later" beside a small car under a dust cover that stays covered (no
  name, no numbers); the firebrick arrow out LEFT at E(94) - 0.65; Veil 0.30 at E(94) + 0.1; last key E(94) - 0.15.
- U6 keeps stage 1's PAYOFF[6] (STOP VI · THE LESSON / THE NEED · A PARTNER · LOCAL SUPPLIERS / AND HONEST LIMITS).
- Rule-5 re-wordings of the brief's / stage 1's drafts (they repeated 3+ spoken words): BUILD THE CHAIN AROUND YOU -> BUILD LOCAL
  SUPPLIERS; A PROTECTED MARKET / A GOVERNMENT OWNER / REPORTED TAX HELP -> PROTECTED MARKET / GOVERNMENT OWNER / TAX CONCESSIONS,
  REPORTED; THE COMPANY OUTGREW ITS FIRST CAR -> ANSWER: THE COMPANY OUTGREW IT; NOT UPGRADED FOR THE TIGHTER EMISSION RULES -> NOT
  UPGRADED / FOR BS IV NORMS; TO A DEALER IN SHILLONG -> TO SHILLONG (the dealership in the source line); "the whole country"
  (finale) -> 1983 · ALL OF INDIA; PAST RESULTS DO NOT PREDICT ... -> PAST RESULTS DON'T GUARANTEE FUTURE RETURNS; YEAR TO MARCH
  2026 -> APR 2025 – MAR 2026; NET PROFIT · QUARTER TO SEP -> NET PROFIT · JUL–SEP QUARTER (make_beats); "its own sibling, the
  Alto", Dhawan's and Raman's words appear only as quotes on RECREATION cards (accepted exceptions, as in II-V).

### The finale (`chapters/finale.py`)
- The turn onto U6 at `ctx.t_final` = E(94) + 0.1 (the payoff stencilled, whole by E + 0.95), held E + 0.50 .. E + 1.00 (zoom
  0.62-0.63; line 94's gap is 3.0 s, so the hold is short; the payoff's type stays to t_go + 0.7).
- The lift-off 424.16 -> 425.71 s (= L(95) - 0.45; 1.55 s): ONE zoom about a fixed point (16 keys, smoothstep in log zoom) to the
  whole hall at `ctx.Z_END`, centred at `ctx.END_AT` (6-54 % across, 22-55 % down). Every station's small type fades from t_go +
  0.25 (Txt / Num get a t_out; every other item's own type through `items.type_fade`); the chapter veils lift at t_go (the six
  rows read evenly, one story top to bottom, the J numerals I-VI firebrick at the rows' starts); the board's legend card (under
  row 6, seen only from 6F on) is left out (`ctx.board.legend = ()`).
- Line 95: 1A's one tray glows firebrick on "Forty" (`items.GlowBox` + `Glint`), 1983 · ALL OF INDIA above the hall (stencil,
  27 px caps) with a thin firebrick leader down to it. Line 96: 1A's 60.6-tray yard glows on "six" (≈ 6 DAYS beside the first
  label, its own leader); on "many" the whole line glows softly (`items.LineGlow`: every belt and bend, warm) and the three
  supplier lanes of 4B glint ("many hands").
- From L(95) + 0.1 the closing rows under the hall: FOR EDUCATION ONLY · NOT INVESTMENT ADVICE and PAST RESULTS DON'T GUARANTEE
  FUTURE RETURNS (Rajdhani, about 25 px caps: 28 px would cross 54 %) at 6 % across, 65.5 % / 69.5 % down; everything left of
  53.5 % (asserted for the landing and the end zoom). The courier (firebrick) rests on row 6's belt at the hall's bottom left.
  End captions centred under the hall at 30 % and kept left of 58 % (`burn_captions_end.py`).

### Sound
- Effects (`finale._sound` re-voices the items' own cues by item class (`VOICE`) and adds placed cues; `make_sfx.py`
  synthesises THE LINE's world and writes `audio/sfx.wav` (24-bit PCM) and `sfx_cues_final.json`): **273 cues** after the word
  guard (23 turned down, 3 left out): hall 44 (a quiet factory hall: a far machinery wash and a very faint 100 Hz mains hum, all
  under 1 kHz, 12 s segments every 10 s from the end of line 1; a little quieter once the line has stopped), belt 35 (the
  conveyor's soft slat clicks, 4.7 a second, over a roller rumble, 10 s segments to 6B), **winddown 1 (on "Firebrick": the clicks
  slow evenly to nothing over 1.8 s, the drive's hum falls, one soft clunk)**, **door 1 (a car door shut softly in the gap after
  line 77: the last 800 leaves)**, hiss 5 (a pneumatic release far away, one in each turn), air 49 (camera glides; the lift-off),
  clip 27 (job cards and typed cards), tag 10, spray 14 (the payoffs and numerals stencilled; the caution panels), pencil 18,
  tick 23, tray 11, coin 3, roller 3, slider 8, slide 6, stamp 6, crate 3, cloth 3 (dust covers pulled off), roll 1, clunk 1, flap 1
  (6E's board). Restraint rules as L036-L037 (one of a kind per gap, hits nudged into the gaps between words, no small tick on a
  line's first word, 6D-6E (lines 82-86) sparser and softer: gains × 0.6, at most one hit every 1.5 s); the hook (line 1) is the
  voice alone. No cash-register ding, no siren, no sting.
- Score (`make_score.py`, made in code): **"a morning on the line": soft muted plucks (additive string partials, palm-muted,
  2.2 kHz), a round soft bass, a bansuri-like flute line (breathy sine, slow vibrato, meends between notes on the G major
  pentatonic: an Indian colour without a sitar, 2.8 kHz) and a soft shaker-like tick on the eighths at the belt's rhythm
  (1.4-3.4 kHz, very quiet), with a glow pad (stacked soft sines) for the still moments, in G major at 92 bpm**: I curious
  (quarter plucks, G - Em7 - Cmaj7 - D), II building (eighths, G - D/F# - Em - C), III the shaker enters, IV steady and busy
  (accented eighths, walking bass, G - D - Em - C), V measured (quarters, no shaker, Em - C - G - D), VI reflective and warm
  (C - G/B - Am7 - D) until **the pulse falls away with the belt at 6B** ("Firebrick", one low G under the wind-down), the glow pad
  holds; **level under 6D-6E** (lines 82-86: the pad alone, no new note, the pre-duck held; `mix_final.py`'s steady duck key);
  soft quarter plucks return for the lessons (6F); turns: an open fifth under one flute note on each payoff; the finale: C under
  the lift-off, Am7 on "Forty", D on "six", **G major on "many hands" (432.23 s)**: a slow pluck arpeggio G - B - D - G and a long
  flute D -> G, held, 4 dB lower after the voice, faded with the picture. Low-passed at 3.2 kHz (energy above 4 kHz 3.0e-9 of the
  total); 8 dB pre-duck, −20 dB above 650 Hz under every word, soft words −12 dB, no new flute note in the 0.45 s before a line.
  The ducked score stem measures **−35.1 LUFS** under the −15 LUFS mix (felt, not followed). Not L025-L037's instruments, keys or
  tempi (the brief's example followed in spirit: no brass, no drums, nothing anthemic).
- Mix (`mix_final.py`: the skill's mix_soundtrack.py imported unedited, limiter at 0.76, the steady duck key over lines 82-86;
  `--music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4`)
  -> **−15.0 LUFS integrated, true peak −1.5 dBTP, LRA 2.4**. Per word (`word_mask35.py`, voice vs score + effects in 1-4 kHz,
  files read through ffmpeg so the 24-bit sfx.wav is read right): **0 of 1,325 words under 8 dB**, 11 under 10 dB.
- Whisper medium.en (beam 5; the audio read with soundfile and passed as a numpy array) on the final mix, line by line
  (`mix_check35.py`; `scratchpad/L038/s4/mix_check.json`): **mean 0.977**; every line under 0.97 hears the same in the bare voice
  (stage 1's accepted list: number formats 5, 7, 21, 25, 35, 82, 84; "the cart self" 9; "one light cars" 14 (lakh); Bhargava as
  "Bargava" 18, 23, 34; "one-lap" 43; Gurgaon as "Gurgon" 48; "PartsMaker" 50; "part owned" 51; "rubies" 85; "survivor story"
  94), except **55** ("car makers" for "carmakers") and **68** ("10 times over-subscribed"): spelling / hyphen differences only,
  every word heard in the mix, not masking. The three lines STATE asked for: 38 heard exactly in the mix ("Suzuki, Bhargava
  recalls, was shocked."), 51 "Bharat Seats and SKH Metals" right, 85 "rupees" heard "rubies" (as in the bare voice).

### Continuity pass
- On the render (`out/review_sheet24.jpg`, `out/review_stations.jpg`, `out/review_turns.jpg`, `out/review_end.jpg`,
  `out/review_captions.jpg`): the three open questions are answered the same way (a NEW covered car uncovered, ringed, its
  QUESTION card lit: A in 3C, B in 5F, C in 6C; 1C's three cars stay covered); 1B's key tag returns as 6B's last-car tag; 1A's
  one tray and 60.6-tray yard return in 6B, 6D and the finale (token 21, same pitch); 2A's seat car, 2B's engine crate and 4D's coin
  tray return in 6F; the RECREATION cards keep one style; the courier is cream through chapters I-V and firebrick from 6B to the
  end; the belt runs until 6B and stands still after. Every U payoff and J numeral reads (U1-U6, J2-J6). Nothing in chapters
  1-5 needed a change.
- The cut: `camcmp38.py` (camera and focus identical for frames 9,000-9,816 with the placeholder chapter 6 and the real one) and
  `pixcmp38.py` (frames 300, 9,000, 9,700, 9,816 pixel-identical, max difference 0), so chapters 1-5 were rendered while chapter 6
  was built and the two parts join without a seam.

### Render and review
- `render_final.py` (detached with `nohup setsid`): 30 chunks of ~446 frames, a fixed cut at frame 9,817 (327.2 s, the 5 -> 6
  turn's mid-point), 1920x1080, crf 18. Chapters 1-5's 22 chunks rendered while chapter 6 was built (1,967 s on 3 workers); the
  remaining 8 chunks (3,436 frames, chapter 6 and the finale) in 595 s; joined losslessly and muxed with `audio/mix.m4a` ->
  **`out/final.mp4`: 13,253 frames, 441.77 s (7:21.8), 1920x1080, 30 fps, 1.12 GB**. The chunks were deleted once the final
  files existed and were reviewed (`out/final_chunks.json` keeps the plan; `render_final.py` re-renders missing chunks, but needs
  all 30 to join again).
- Reviewed on the render: `out/review_sheet24.jpg` (24 frames 9.2 ... 432.6 s), `out/review_stations.jpg` (1A, 1D, 1F, 2B, 2D,
  2E, 3A, 3B, 3C, 3D, 4C, 4D, 5A, 5C, 5D, 5F, 6A, 6B pushed and pulled back, 6C, 6D, 6E, 6F at lines 91 / 94), `out/review_turns.jpg`
  (U1-U5 and J2-J6, U6, the lift-off), `out/review_end.jpg` (12 frames 425.8-441.4 s). **End screen measured** (`endcheck35.py`,
  the right 40 %, full height, every 0.5 s from 425.764 s on `out/final.mp4`): only the dark beyond the hall: the largest local
  edge 5.3 luminance levels (grain; a content frame gives 60+), mean luminance 51.2; the frame-fixed honesty strip is gone
  from 393.2 s. Found and fixed during the build (dev probes and 1080p sheets, before the render): 6A's crowding (the cars, the
  arrow and its label overlapping the quote card; the tag and tiles re-laid; the quote card clear of the heading); 6B's first push
  (zoom 1.45: Raman's card header overflowed and its sources ran onto the belt) re-framed at 1.25 with the sources on the card /
  the tag; 6B's sub line and unit note too wide (shortened, re-sized); 6C's covered car tag mirrored (rot 180 -> 0) and the
  station rebalanced; 6D's A RECORD over the figure and the label, the cards under the frame-fixed strip, the unit note into the
  reason row, the bars' title at the frame edge (checks38 EDGE: shortened); 6F's caution panels too wide (stripes dominated) and
  Sorabjee's line overflowing (under the tax panel now), lesson 1's ring crossing lesson 2; the finale's U6 payoff not whole when
  the lift-off began (the hold moved to E + 0.50 .. 1.00) and the line glow too faint (strength 1.35). Nothing needed a re-render
  after the review.
- Captions: `burn_captions_end.py` (the skill's highlighter style, imported unedited; end-screen chunks centred under the hall at
  30 % and kept left of 58 %; a figure never split from its unit (incl. spelled ones: "forty" / "thousand"), names never split:
  Maruti Suzuki, Maruti Udyog, Harpal Singh, Toshihiro Suzuki, Bharat Seats, SKH Metals, Hindustan Motors, Indian Airlines,
  Autocar India / Professional, Firebrick Red; initials joined (R. C. Bhargava); a chunk wider than 88 % split) ->
  **`out/final_captions.mp4`** (0.97 GB, 13,253 frames, 635 s on 3 workers); `out/captions.srt` (222 cues; names and figures as
  script.json's text: ₹ with lakh / crore, 1,20,000 / 24,22,713 / 6,96,654, 796 cc, percentages: "crore", "lakh", "rupees"
  whatever Whisper hears). The highlighter's dark box reads over both the light floor and the belt (`out/review_captions.jpg`);
  the courier parks clear of it. `tools/noise_scan.py out/final_captions.mp4`: **0 / 1766**.

### Thumbnail and pipeline
- Compared at 540 px wide (`scratchpad/L038/s4/thumb/cmp540.png`, `cmp540b.png`): (a) the hook frame on 1A at 1.6 s (it still shows
  ≈ ? DAYS) and at 14.5 s (everything landed), (b) 2D's price tag with ≈ 15.6 YEARS (133.4 s, and 135.9 s with its reading note
  lit). `tools/film_thumb.py` takes a long film's frame as is (time only), so no tighter thumbnail-only framing exists. **Chosen:
  (b) at `thumb_t` 135.5 s**: ≈ 15.6 YEARS in big firebrick stencil, the price tag ≈ ₹47,500 (the title's price, honestly
  framed: PRICE PAID / 1983 / (AUTOCAR)), the row of calendars, ₹47,500 ÷ ₹3,040 A YEAR · COMPUTED and the note EARLY BUYERS:
  BETTER-OFF / AVERAGE PER PERSON, NOT A HOUSEHOLD; everything landed, nothing mid-move, no '?', no person, no logo. (a) repeats
  the title's words and its figures read smaller on a phone.
- `python3 tools/film_spec.py films/L038_maruti_800` -> `pipeline/specs/L038_maruti_800.json`, `output/L038_maruti_800.mp4`
  (re-encoded crf 21 from the captioned master: 558 MB, 441.77 s, 1920x1080, 13,253 frames; noise_scan 0 / 1766),
  `output/L038_maruti_800_thumb.png` (1440 x 810, 1.82 MB < 2 MB: film_thumb.py shrank it; looked at),
  `output/L038_maruti_800_chapters.txt`: **16 chapters, the first at 0:00, the shortest 14 s**: 0:00 How did one small car put
  India on wheels? · 0:29 Three open questions · 0:43 1981: two makers, and a new government company · 1:03 The Suzuki deal, 1982
  · 1:34 A car sized for four · 1:53 The first buyer and the price · 2:26 1,20,000 bookings for 20,000 cars · 2:50 Why the rush, and
  the waiting lists · 3:22 From Japanese kits to Indian suppliers · 3:39 The supply chain today · 4:17 Control: from 26% to a
  majority · 4:53 The government sells and leaves · 5:28 The end of the Maruti 800 · 6:04 Maruti Suzuki today: sales, profit,
  market value · 6:33 Lessons from the Maruti 800 · 6:52 The honest limits, and back to the start.
- The description as `pipeline/upload.py` `build_body(spec, chapters=<chapters.txt>, privacy="private",
  publish_at="2027-02-01T18:00:00Z")` builds it (the 16 chapters, the photo credit, the AI line, the subscribe line, 4 hashtags;
  `measure_desc38.py`, `scratchpad/L038/s4/description_final.txt`): **3,236 bytes** (under the 4,700 asked); the localized
  ones 3,601-3,975 bytes (hi the longest). meta.json's description is stage 1's (sources with dates, the price note, the
  computed-figures note, "All ₹ figures nominal", "Past results do not predict future returns ..." and `F.DISCLAIMER` verbatim);
  stage 4 only wrote ₹ for "Rs" in its notes. The research files are untouched.
- Disk: the 720p drafts `out/draft_ch0*.mp4`, the render chunks and the caption burner's parts (`out/burn/`) were deleted; `out/` keeps `final.mp4` (1.12 GB),
  `final_captions.mp4` (0.97 GB), `captions.srt`, the contact sheets and the review sheets; 12 GB free at the end.

### Checked (stage 4; final code, final timing)
- `checks38.py films/L038_maruti_800 0 442 0.25` and `325 442 0.1`: **0 findings** (all six chapters, the turns, the lift-off, the
  end screen). `rule438.py films/L038_maruti_800 1 96`: only the accepted exceptions (line 4's hook question; the quotes on typed
  RECREATION cards: 34, 39, 45, 64, **75** (Autocar India's words), **80** (Dhawan's words)). `make_beats.py`: **0 warnings**.
  `python3 films/L038_maruti_800/facts.py`: every assert passes. The voice files' md5 match `voice_hash.txt`.
- `out/contact_ch06.jpg` (23 stills) and `out/contact_ch07.jpg` (the finale) from the final code; the review sheets from the render.

### Unsure (stage 4)
- **Judged without playback**: the effects and the score by measurement only (levels, the voice band per word, Whisper on the
  mix). Whether the muted plucks read as a gentle guitar-like pulse rather than a toy, the flute as a bansuri-like breath rather
  than a whistle, the shaker as soft rather than hissy, the hall tone as a hall rather than rumble and the wind-down as a conveyor
  stopping, is the owner's ear (`make_score.py`'s mix line `P * 0.62 + B * 0.55 + Fl * 0.60 + G * 0.58 + S * 0.35 + FIN * 0.78`;
  `finale._sound` hall gain 0.022, belt 0.022). The score follows the brief's own example (G major, 92 bpm) closely.
- **Question C is answered at 6C, not 6B** (the brief / LAYOUT planned 6B): line 80 asks it ("Why stop?") and line 81 answers
  it ("outgrown"); 6B is the last car and the whole run, already full. Same device as A (3C) and B (5F).
- **The courier drives on along the stopped belt** after 6B (the last 800 leaving the plant); it parks under each station as
  before, firebrick, and ends at the hall's bottom left in the end screen (left of 54 %).
- **Raman's role** is on the card's header (EXECUTIVE DIRECTOR) as the research gives it; Dhawan's as "DGM (2014)" (the
  research's abbreviation).
- **6D's profit bars** show the ratio only (the quarter's net profit a year apart, 73.1 %); the rupee amounts (₹3,302.8 / ₹2,414.9
  crore) are in the research but not on screen. The 17.4 trays are COMPUTED from 6,96,654 (asserted).
- **6E's arithmetic line** (₹12,963 × 31,44,02,574 shares) shows how the value was computed; the share count is the annual
  report's of 31 Mar 2026 ("no change reported since", research).
- **The closing rows** are at about 25 px caps (the brief: about 28 px): at 28 px the rows would cross 54 % of the width.
- **The lift-off is 1.55 s** (line 94's gap is 3.0 s; the U6 payoff needs its own half second): fast but smooth (log zoom,
  smoothstep), motion-blurred.
- The true peak is −1.5 dBTP (the brief: −1.5 to −2.5): at the edge; the limiter (0.76) is L037's.
- `pipeline/briefs/looks_used.txt` is still not edited (pipeline is read-only for film stages): add THE LINE when the film ships.

### Added in stage 4
- `chapters/ch06.py`, `chapters/finale.py` (with `_sound`), `make_score.py`, `make_sfx.py`, `mix_final.py`, `burn_captions_end.py`,
  `render_final.py` (`[workers] [upto_s|-] [from_s]`), `sfx_cues.json`, `sfx_cues_final.json`, `out/final_chunks.json`,
  `out/review_*.jpg`, `out/contact_ch06.jpg`, `out/contact_ch07.jpg`, `out/captions.srt`.
- `items.py`: `Courier.repaint`, `wind_down`, `CityTiles`, `FlapBoard`, `ProfitBars`, `RunCost`, `CautionPanel`, `Glint`, `GlowBox`,
  `LineGlow` (at the END; nothing above changed).
- `facts.py` STAGE-4 BLOCK (asserted from the blocks above and the research docstring): `SRC_ACI10`, `SRC_JA14`, `SRC_AFP14`,
  `SRC_DS14`, `SRC_SOR13`, `SRC_RES_Q2`, `SRC_NSE`; `S6A_*`, `S6B_*` (incl. `S6B_TRAYS` 73, `S6B_MONTHS_ROWS`, `S6B_UNIT`), `S6C_*`,
  `Q2_TRAYS`, `S6D_*` (incl. `S6D_BAR_RATIO`, `S6D_FALL` −26.9%, `S6D_WHY_ROWS`), `S6E_*`, `S6_PAST`, `S6F_*` (incl. `S6F_LESSONS`,
  `S6F_LIMITS`, `S6F_TAX_NOTE`, `S6F_SURV`), `FIN_1983`, `FIN_DAYS`, `END_ROWS`.
- Helpers (in `scratchpad/L038/tools/` and `tools/long_film/L038/`, README updated): `insert_block38_s4.py`, `heroes38_s4.py`,
  `facts/stage4_block.py`, `items/stage4_items.py`, `tw38.py`, `cuekinds38.py`, `camcmp38.py`, `pixcmp38.py`, `review38.py`,
  `endcheck35.py`, `mix_check35.py`, `measure_desc38.py`.

### Rebuild (stage 4's commands)
```bash
cd /home/user/money-channel
P=films/L038_maruti_800; S=.claude/skills/cinematic-film/scripts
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

## Done (stage 1, 31 Dec 2026)

- `facts.py`: a header (the care rules, the layout of the file), the research file's docstring VERBATIM (every source tag),
  then **lines 234-693 of the research file copied VERBATIM between the ==== markers: THE MODEL BLOCK** (JV, INDUSTRY_1983,
  FIRST_BUYER, PRICE_1983 and the other reports, ENGINE, FIRSTS, BOOKINGS_FIRST_YEAR, PLAN, M800_CUMULATIVE, SUZUKI_STAKE,
  RIGHTS_2002, IPO_2003, GOVT_EXIT_2007, MARKET_SHARE, LOCALISATION, VENDORS, SUPPLIER_ASSOCIATES, FY26, Q2FY27, NSE_CLOSE,
  GNI_PC, every derived value, TRUE_SCALE, every assert, TITLE_IDEA / TITLE_ALTERNATES, TIME_SENSITIVE, LEFT_OUT, CARE, STORY,
  PHOTOS; checked equal line by line by `assemble_facts38.py`). Below it the stage-1 **FILM BLOCK** (all asserted): formatters
  `grp()` (Indian grouping: 24,22,713) / `inr()` / `lakh_s()` / `crore_s()` / `lakh_crore_s()` / `day_s()` (weekday dates:
  WED 14 DEC 1983, SAT 2 OCT 1982, SAT 18 JAN 2014); dated source labels (`SRC_*`); honesty labels; THE UNIT (`UNIT_TOKEN`,
  `UNIT_TRAY`, `TRAYS_FY26` 60.6, `TOKENS_FY26` 2,423, `TRAY_LAST_TOKENS` 23); every on-screen string of chapter 1 (`HOOK_Q`,
  `A_*`, `B_*`, `LOOPS`, `C_HEAD`, `D_*`, `E_*`, `F_*`); the voice's figures for II-VI asserted now (`SURVEY_S`, `ENGINE_S`,
  `FIRSTS_S`, `MONTHS_TO_FIRST` 14, `INCOME_YEARS_S` ≈ 15.6, `ALTO_YEARS_S` ≈ 1.6, `ALTO_S` ₹3.70 LAKH, `PRICE_USD_S`,
  `PRICE_2025_S`; `BOOK_S`, `PLAN_S`, `BOOK_X` 6×, `BOOK_TOKENS` 120 / `PLAN_TOKENS` 20, `CAPACITY_S`, `PREMIUM_S`,
  `YEAR_LAKH_S`, `EXPORT_S`, `M800_MILESTONES`; `VENDORS_2008_S`, `SUPPLIERS_S`, `INPUTS_S` 91.06% / `INPUTS_PREV_S` 94.36% /
  `INPUTS_COINS` 91, `ASSOC_S`, `COMP_EXPORTS_S`, `SHARE_98_S`; `STAKE_S`, `SHARE_2000_S`, `RIGHTS_S` ₹400 CRORE,
  `PREMIUM_CTRL_S` ₹1,000 CRORE, `IPO_S`, `EXIT_S`, `STAKE_NOW_S`, `CONTROL_YEARS` 20; `M800_TOTAL_S` 29.2 LAKH,
  `M800_SPLIT_S`, `M800_MONTHS` 14.5, `M800_TOKENS` 2,920, `FY26_SALES_S`, `FY26_PROFIT_S`, `Q2_UNITS_S`, `Q2_PROFIT_S` -26.9%,
  `MCAP_S`, `EXPORTS_FY26_S`, `LESSONS` / `LIMITS` (drafts: stage 4 re-words any that repeat 3+ spoken words)); `CHAPTERS`
  (the J plates), `PAYOFF` (the U plates: drafts; a later stage may override one with `PAYOFF_OVERRIDE` in its own block),
  `LEGEND`. `python3 films/L038_maruti_800/facts.py` re-runs every assert. (The FILM BLOCK's source is
  `tools/long_film/L038/facts/film_block.py`; later stages add their blocks at the END of facts.py, above the "later stages"
  line, and never re-run the assembler.)
- `script.json`: 96 lines in 6 takes, `text` / `spoken` / `hero` / `typed` / `gap_after`, and 16 `fact_notes` (no new research,
  care, a source note per line group with tag, date and URL, the arithmetic, chronology, the pronunciation test). Lint: **0
  warnings**; `beats.md` timed (7:21.8). Written by `make_script38.py` (text / spoken / gap; do NOT re-run), hero / typed and
  fact_notes by `heroes38.py` (lines 1-22 = what chapter 1 builds; 23-96 = stage 1's PLAN marked "PLAN": refine them with your
  own heroes38_sN.py, asserting against `script_voiced.json`).
  **Story** (time only moves forward after the hook; each chapter ends on a hand-off):
  HOOK (1-9: around 1983 India's whole car industry made about 40,000 cars a year; in the year to March 2026 one company sold
  more than sixty times as many; 40,000 is about six days of its sales; "So how did one small car put India on wheels?"; the
  Maruti 800, first keys 14 Dec 1983, about ₹47,500, other reports ₹48,000-50,000; **OPEN LOOP A** "1,20,000 bookings for a
  plan of 20,000 cars. Why?" (-> III); **B** "How did a government company end up controlled by its Japanese partner?" (-> V);
  **C** "why did the car itself have to end? That part holds the lesson." (-> VI)) · I A FROZEN MARKET (10-22: 1981, two
  companies, the Ambassador and the Padmini, stuck at 35-40,000 a year; Maruti Udyog; goal one lakh a year = 2.5× the market;
  the government wanted a foreign partner with 40%; talks with Suzuki April 1982; Bhargava recalls the terms: under $200
  million, a quarter of the shares; 26% rising to 40% over five years; signed 2 October 1982; "Now the partners needed a car
  that Indian families would actually buy.") · II THE CAR (23-33: the survey, four or fewer nine times in ten; small and light,
  cheaper to run; Suzuki's 796 cc, three cylinders, about 39 hp; front-wheel drive and front disc brakes (Autocar
  Professional's firsts); ready about 14 months after the agreement at Gurgaon, now Gurugram; Harpal Singh, Indian Airlines
  employee, lucky draw; the restored car at the HQ; in 1983 about 15½ years of average income; early buyers better-off;
  recently Maruti's cheapest car about 1½ years; "The real test was whether people would book a car they had never seen.") ·
  III THE QUEUE (34-47: Suzuki's warning (Bhargava recalls); 1,20,000 bookings in the first year; plan 20,000 then 40,000; six
  times; Suzuki was shocked; Toshihiro Suzuki: no idea how big; why the rush: two makers for decades, a new light car cheap to
  run and keep; more than one lakh a year within five or six years; waiting lists, no expansion until the early nineties
  (foreign exchange); Autocar India: some willing to pay more than ₹1 lakh; 1987, 500 to Hungary; "But where did all its parts
  come from?") · IV THE SUPPLIERS (48-59: kits from Japan at Gurgaon; a phased plan; parts makers helped by Maruti; Bharat Seats
  and SKH Metals still partners, part-owned; about 225 vendors 25 years in, many listed; 450+ direct suppliers today; 91 of
  every ₹100 of materials to suppliers in India; a base for global carmakers (Maruti); component exports over $20 billion a
  year (Bhargava); service points outside the cities; about 83% of the car market by the late nineties; "Then rivals arrived,
  and so did a question: who controls Maruti?") · V CONTROL (60-74: 26% -> 40% (1987) -> 50% (1992); the 1997 arbitration,
  settled 1998; rivals: 56.8% by 2000; its edge (Bhargava): low cost of ownership, access to dealers; May 2002, a rights issue
  the government passed up -> 54.2%; ₹1,000 crore control premium; June 2003 public offer at ₹125, about ten times
  oversubscribed; two steps to institutions; the last 10.27% in May 2007; renamed Maruti Suzuki India; 58.53% since; "control
  moved step by step, by agreement, over twenty years"; "Its time was running out.") · VI THE END OF THE CAR, AND THE LESSON
  (75-94: aspirations and the Alto (2010); not upgraded for tighter emission rules, out of 13 cities from April 2010; 18 Jan
  2014, the last one, Firebrick Red, to Shillong; about 29 lakh made, 2.4 lakh exported; less than 15 months of today's sales;
  why stop; the company outgrew its first car; FY2025-26 over 24 lakh cars, ₹1.74 lakh crore, ₹14,445 crore; the quarter to
  Sep 2026 a record but profit -26.9%; 29 Dec 2026 ≈ ₹4.08 lakh crore; past results...; four lessons; Bhargava's line; the
  limits; a survivor's story, the later people's car) · FINALE (95-96: "Forty thousand cars a year was once the whole
  country. Now it is about six days, built on one small car and many hands.").
  Cut from the researcher's STORY: the FIVA award (2026), the 2.7 million 2008 figure, ₹8.3 lakh and $4,700 in the voice (screen
  only if wanted), exports 4,47,774 / 49% (screen only, 6D), the 1993 delicensing line, the 3 crore Marutis "one in ten",
  the Q2 market share 40.8% (screen only), the government's total proceeds.
- **Voice: Chatterbox** (see "The voice": built, checked, FROZEN).
- `meta.json`: title (57 characters), `title_alternates`, description **2,068 bytes before photo credits and chapters**
  (summary with search phrases; notes: the price, every computed figure, dated "today" figures, nominal ₹, measures labelled,
  drawn cars, RECREATION; short sources with dates; "Past results do not predict future returns ..."; `F.DISCLAIMER` verbatim:
  "For education only. Not financial advice. Not affiliated with Maruti Suzuki or Suzuki."; 5 hashtags); as
  `pipeline/upload.py` `build_body` builds it with the 1 photo and the 16 chapters: **3,213 bytes** (limit 5,000). Tags (16),
  localizations es / pt / hi / id / de / fr (titles 56-59 characters; Hindi in Devanagari with Maruti 800 / Suzuki in Latin
  script), `sources` (12, with URLs), `disclaimer`, `care`, `photos`, a thumbnail block (the real thumbnail is the hook frame:
  `thumb_t` 1.6 s; stage 4 decides on the render and LOOKS at the png), `pillar` **case_study**, `currency`, `airs`, YouTube
  chapters as `{"title", "line"}` (16, the first at line 1, the shortest 11 s), `end_screen` {start 425.764, end 441.764, after
  line 94}, `lead` 0.4, `tail` 8.465 (set by `set_tail38.py`). Generator: `make_meta38.py` (re-run after any timing change).
- `photos.json` + `assets/`: **1 credited photo**: **P01** a Premier Padmini (left) and a Hindustan Ambassador (right), Goa,
  October 1994 (Andrew Bone, Flickr, **CC BY 2.0** confirmed on the Flickr page today; the top photo of his two-photo scan,
  the Padmini's number plate blurred; no person as a subject), also in the repo library as
  `assets/photos/ambassador_padmini_goa_1994.jpg` + `.json` (same format as the others); USED in 1D. No Maruti 800 photo: the
  BEST lead (Aashim Tyagi's "Bangalore_Street 8", Commons says CC BY 2.0) now shows **"All rights reserved" on Flickr**, and
  Commons (API and upload.wikimedia.org) answered 429, so its licence could not be confirmed today: NOT used. Openverse
  searches returned nothing usable (429 / timeouts). Recreations R0-R4 listed. `credits.md` is a draft. Later stages may add
  0-3 credited photos only from the research file's PHOTOS leads, one try each (no loops), never a person as the subject.
- `LAYOUT.md`: the world, the accent, the unit, the type, the geometry, the turns, the stations per chapter (a plan for II-VI
  with the open loops and callbacks), the finale and the end screen.
- `scene.py` (the scaffold: the look (studio-based, light), the board (`items.HallBoard`), the sun bands, the caption mask
  (`BoardBand`, top 0.80), the U-plate payoffs (`PayoffPlate` + `Flash`; `F.PAYOFF_OVERRIDE` honoured), the J numerals
  (`NumeralLit`), the turns (down along the belt's bend at zoom 0.46), placeholders, the placeholder finale with the end-screen
  composition, the courier (built LAST from the camera keys, `ctx.hops` honoured), a hidden frame-fixed `ctx.disclaimer`),
  `items.py` (this film's items; the docstring lists them), `probe_ch.py` (contact sheet per chapter; `L038_PROJECT=<dir>`
  probes a scratch copy), `fonts/` (LICENSES.txt), `credits.md` (draft).
- **Chapter 1 complete**: `chapters/ch01.py`, lines 1-22. See below.

### What chapter 1 contains (`chapters/ch01.py`, row 1, running RIGHT, stations 1A..1F at x = 0 ... 27,000)

- **A (lines 1-4), frame 0** (zoom 0.899 easing to 0.911; the light moves to the yard on "sixty"): HOW DID ONE SMALL CAR / PUT
  INDIA ON WHEELS? (stencil 200, the second line firebrick); left AROUND 1983, ONE tray (token 21) and ≈ 40,000 (fig 200), A YEAR
  · THE WHOLE INDUSTRY, ALL OF INDIA · TWO MAKERS, the 2008 source; the unit card ONE CAR SHAPE = 1,000 CARS / ONE TRAY = 40 SHAPES
  = 40,000 CARS; right FY2025-26 · MARUTI SUZUKI ALONE, **24,22,713** (fig 205, firebrick), SOLD · = 60.6 TRAYS, the results
  source, and the yard: 60.6 trays at the SAME tray size (12 a row; the 61st holds 23 shapes). Everything is on screen at t = 0
  (≈ ? DAYS until the word). Line 1 "forty": the one tray pings and is ringed; line 2 "sixty": a firebrick bracket over the
  yard and a ping on the figure; line 3 "six": tray 60 is framed firebrick and ≈ 6 DAYS lands with = ONE TRAY / AT THE FY2025-26
  PACE / ≈ 6,638 CARS A DAY; line 4 "wheels": the question underlined in firebrick.
- **B (lines 5-6)** THE CAR · MARUTI 800: a big generic car shape (DRAWN CARS ARE GENERIC SHAPES, NOT THE REAL DESIGN); a manila
  key tag FIRST DELIVERY / WED 14 DEC 1983 / GURGAON PLANT lit on "fourteenth"; a price tag PRICE PAID / **≈ ₹47,500** / BY THE
  FIRST BUYER / (AUTOCAR) lit on "forty"; the job card THE PRICE, REPORTED: OTHER REPORTS: ₹48,000–50,000 / CITY AND EX-SHOWROOM
  BASIS NOT DOCUMENTED on "Other". The tags swing a little when hung and when lit.
- **C (lines 7-9)** THREE OPEN QUESTIONS: three generic cars under grey dust covers (tyres showing, folds), manila tags A B C on
  the bonnets (letters firebrick when lit); job cards QUESTION A / B / C laid out pale, each lit on its word (A "Why":
  1,20,000 BOOKED / 20,000 PLANNED · WHY? / ANSWERED IN III; B "Japanese": STATE-OWNED, THEN / SUZUKI-CONTROLLED: HOW? /
  ANSWERED IN V; C "end": WHY STOP MAKING IT, / AS THE COMPANY GREW? / ANSWERED IN VI). **Stages 2-4 answer them by adding a
  NEW `items.CoveredCar(x, y, L, t_in, "A", lit_t=t, uncover_t=t_answer)` at their station (3C, 5F, 6B) whose cover is pulled
  off on the answer, and ringing it; 1C's cars stay covered (`ctx.loops`).**
- **D (lines 10-12)** P01 (the credited photo, A LATER PHOTO: GOA, OCTOBER 1994 / PHOTO: ANDREW BONE · CC BY 2.0) left; under it
  PREMIER / PADMINI (under the left car) and HINDUSTAN MOTORS / AMBASSADOR (under the right car) lit on "Premier" /
  "Hindustan"; right 1981 · TWO MAKERS (on "nineteen"), THE WHOLE MARKET, IN A YEAR, one tray (token 52) whose first 35 shapes
  light on "thirty" while the last 5 stay ghosts, **35,000–40,000** lands, EACH YEAR · 35 TO 40 SHAPES, the card “STAGNANT” /
  R. C. BHARGAVA, ON THE MARKET THEN / AUTOCAR PROFESSIONAL · 14 AUG 2022.
- **E (lines 13-15)** 1981 · MARUTI UDYOG (on "Udyog") / SET UP BY THE GOVERNMENT / ESTABLISHED 1981 · MARUTI SUZUKI · ANNUAL
  REPORT 2025-26; THE MARKET: 1 TRAY (token 70, lit) beside the GOAL: 2.5 DASHED trays (GOAL: 1,00,000 A YEAR on "lakh", a
  ping); on "two" a firebrick bracket, = 2.5 TRAYS and **2½×** / ALL CARS SOLD THEN; source BHARGAVA · AUTOCAR PROFESSIONAL ·
  14 AUG 2022.
- **F (lines 16-22)** THE PARTNER; TALKS BEGAN · APRIL 1982 (on "April"); the job cards BHARGAVA RECALLS / MARUTI SINCE 1981 ·
  CHAIRMAN TODAY (on "Bhargava") and SUZUKI'S CONDITIONS / PROJECT CAP: $200 MILLION / BHARGAVA · AUTOCAR PROFESSIONAL · 15 DEC
  2023 (on "hundred"); the **share rack** (FOREIGN PARTNER'S SHARE OF MARUTI; 0-100 % at x - 1,600 .. x + 250, a dashed 50 %
  line): GOVERNMENT'S AIM: 40% FOREIGN (on "forty", line 16), SUZUKI'S OFFER: 25% (on "quarter"), the firebrick slider lands at
  **26%** at once (on "twenty"), the dashed ghost at 40 % TO 40% WITHIN 5 YEARS (on "forty", line 20); the rubber stamp SIGNED /
  SAT 2 OCT 1982 slams on "second" (a small shake); NEXT: II · THE CAR (on "car") and the firebrick arrow out RIGHT at E(22) -
  0.05; the station sinks back (Veil 0.30) at E(22) + 0.1. Last key E(22) - 0.15.
- Then scene.py's turn: the payoff is stencilled onto U1 at E(22) + 0.30 (STOP I · A FROZEN MARKET / ≈ 40,000 CARS A YEAR, TWO
  MAKERS / A NEW COMPANY, A PARTNER, the last line firebrick), held, the camera follows the belt's bend down to J2 (II · THE CAR
  · 1982–1983 · SIZED TO THE NEED), whose numeral is re-painted firebrick at L(23) - 0.30; the courier runs round the bend;
  chapter 2 lands on 2A (a placeholder until stage 2).

### Checked (stage 1; final code, final timing, words.json)

- `out/contact_ch01.jpg` (frame 0 and a still per line at its landed moment); `out/strips_ch01.jpg` (every move: 1A->1B, 1B->1C,
  1C->1D, 1D->1E, 1E->1F (6 frames each) and 1F->U1->bend->J2->2A (8 frames): no empty frame (columns, pallets, trolleys and the
  belt pass by; the turn shows the payoff, the bend and J2)); 1080p stills of every station looked at full size
  (`scratchpad/L038/s_1a.jpg`, `scratchpad/L038/hd_ch1.jpg`); the 720p draft with the voice **`out/draft_ch01.mp4`** (0-97 s)
  and frames pulled from it at the hit words (`out/draft_ch01_frames.jpg`).
- `checks38.py films/L038_maruti_800 0 96 0.25`: **0 findings** (no text closer than 5 % to a side or 7 % to the top in a hold,
  nothing readable under the 74 % line, no text under 20 px caps at 1080p, no overlaps). `make_beats.py`: 0 warnings.
  `rule438.py films/L038_maruti_800 1 22`: only the accepted exception (line 4's hook question). `facts.py`: every assert passes.
- Fixed after the passes: the hook question ran into the yard's figure (the yard moved under it, the figure beside the
  question); trays were light grey with invisible shapes (dark steel trays now); the 6-days card was crowded (a figure plus
  three lines in the yard's empty last row); dust covers read as stones / pillows (now car-shaped with tyres, the roof under the
  cloth, a tag letter); the rack's figure and ghost label collided with the 50 % and 0 % labels (labels moved); the bay code was
  cut at the frame top (now bottom left); five notes under 20 px (re-worded, split or enlarged); the stacked job cards in 1F
  overlapped; "CARS A YEAR" repeated line 12 (EACH YEAR); a push-in on the yard cut the left column at the frame edge
  (dropped: the light moves instead).

## Unsure (stage 1)

- **The title carries "₹47,500"**: the film says "about" and gives the other reports at once (line 6, 1B); the owner may prefer
  the alternate "How Did the Maruti 800 Put India on Wheels?" (`title_alternates`).
- **The look** is LIGHT (a sunlit concrete floor, dark ink); captions burned over the belt's dark band at the bottom read well
  in the probes, but stage 4 should check the caption style over it once.
- **No Maruti 800 photo**: the car is a generic shape (by rule); the one credited photo shows the two incumbents. Stage 2 may try
  ONE more lead from PHOTOS (e.g. the Polytope4d 1980s model, CC BY-SA 3.0, or the MartinHansV public-domain photo) if
  Commons answers; otherwise none.
- The 1D tray shows "35 TO 40 SHAPES" as 35 lit + 5 ghosts: a picture of the 35,000-40,000 range, not data per maker.
- Line 32 "Recently, Maruti's cheapest car cost about a year and a half of average income" relies on the 22 Sep 2025 Alto
  price (Autocar's dealer list): stage 2 must put ALTO K10 FROM ₹3.70 LAKH · EX-SHOWROOM · 22 SEP 2025 and COMPUTED on screen.
- Line 52 "many of them listed on stock exchanges" (2008 release) and line 51 "part-owned by Maruti" (annual report): both dated
  on screen in IV.
- The courier rides over the caption mask at the bottom of the frame (it parks at the bay's right edge during holds); stage 4
  should watch one hold with captions burned in and move its parking spot if it crowds a long caption.
- `pipeline/briefs/looks_used.txt` was NOT edited (pipeline is read-only): add "THE LINE: an Indian car plant's assembly hall
  from above in morning sun, pale concrete, one winding slat conveyor in six rows, jade walkways, ochre bays, car-shape tokens in
  trays (1 shape = 1,000 cars, 1 tray = 40,000), cars under dust covers, a share rack, firebrick, stencil type (L038)" when the
  film ships.

## Done (stage 2, 31 Dec 2026)

- `chapters/ch02.py` and `chapters/ch03.py` (below), hero / typed of lines 23-47 (`heroes38_s2.py`; make_beats 0 warnings; the
  voice files' md5s re-checked OK against `tools/long_film/L038/voice_hash.txt`), a **STAGE-2 BLOCK** at the end of
  `facts.py` (`insert_block38_s2.py` + `facts/stage2_block.py`, between `# >>> STAGE-2 BLOCK BEGIN` / `# <<< STAGE-2 BLOCK END`;
  the MODEL and FILM BLOCKS untouched: the script asserts everything outside the block equals stage 1's md5
  ef52d437...; facts.py's md5 after stage 2: **a7318d1631046b7e78733941bbc62867** = stage 3's protected base). The block
  holds every on-screen string of II-III (`S2_*`, `S3_*`), new dated source labels (`SRC_ACI09` AUTOCAR INDIA · 16 DEC
  2009, `SRC_ACI13` · 14 DEC 2013, `SRC_ACIGST` · 22 SEP 2025, `SRC_WARDS` WARD'S · 2001), the computed `S2_GNI83_S` ₹3,040,
  `S2_GNI25_S` ₹2,32,986, `S2_SPAN` 2 OCT 1982 – 14 DEC 1983 · COMPUTED, the 15 month slats `S2_MONTHS`, the tray counts
  (`S3_BOOK_TRAYS` 3, `S3_PLAN_TRAYS` 0.5 / 1, `S3_GOAL_TRAYS` 2.5, `S3_MILES` 2.5 / 12.5) and the QUOTES (`S3_WARN_Q`,
  `S3_SHOCK_Q`, `S3_TOSHI_Q`, `S3_FOREX_Q`, `S3_PREMIUM_Q`, `S3_ACP_Q`, `S3_WARDS_Q`), each asserted word for word against the
  research docstring (`_in_doc`, line breaks folded). No new research; no figure typed by hand.
- `items.py`: 15 new items at the END (docstring lists them): `SeatCar`, `DashCar`, `EngineCrate`, `Chassis`, `DateStrip`,
  `Stanchions`, `CalendarRow`, `PourYard` (+ `.flight`), `Barrier`, `QueueCars`, `Crate`, `RubberStamp`, `QuoteCard`, `RollCar`,
  `ClipYard`. Stage-1 items unchanged. `photos.json`: P01 also used in 3C (noted); recreations R5-R9 added.

### What chapter 2 contains (`chapters/ch02.py`, row 2, y 3,000, running LEFT, stations 2A..2F at x = 27,000 ... 0)

- **2A (23-24) THE MARKET SURVEY**: a generic car rides up off the belt into the bay (roof cut away, steering wheel on the
  right) inside a dashed larger car (DASHED: A BIGGER CAR); MORE THAN 90% lands on "nine" (OF THE TIME lit), the four seats
  light firebrick on "four" and 4 OR FEWER ON BOARD appears; the card BHARGAVA RECALLS / MARUTI'S MARKET SURVEY / AUTOCAR
  PROFESSIONAL · 14 AUG 2022; on "small" the dashed outline shrinks onto the car: SIZED TO THE NEED, SMALL · LIGHT, LOWER
  RUNNING COST (on "cheaper"); DRAWN CARS ARE GENERIC SHAPES, NOT THE REAL DESIGN.
- **2B (25-26) SUZUKI'S ENGINE**: an open crate with a generic three-cylinder block; 796 CC (firebrick) on "seven", the three
  bores light and 3 CYLINDERS on "three", ≈ 39 BHP on "thirty", stencilled on the crate's front board; sources CC, CYLINDERS:
  AUTOCAR PROFESSIONAL · 15 AUG 2022 / BHP: AUTOCAR INDIA · 16 DEC 2009; a chalk X-ray of a car (nose LEFT): the front wheels
  light and turn on "front-wheel" (DRIVE · TO THE FRONT WHEELS), discs and calipers appear on "disc" (BRAKES · DISCS AT THE
  FRONT); ON AUTOCAR PROFESSIONAL'S LIST OF FIRSTS · AUTOCAR PROFESSIONAL · 15 AUG 2022 on "Autocar".
- **2C (27-29) FROM AGREEMENT TO FIRST CAR**: 15 month slats OCT 1982 .. DEC 1983 (years under OCT / JAN) tick in a wave, pins
  on OCT and DEC; ≈ 14 MONTHS lands on "fourteen" (2 OCT 1982 – 14 DEC 1983 · COMPUTED); a pale car rolls up off the belt into
  a dashed slot on "ready"; GURGAON on "Gurgaon", HARYANA · TODAY: GURUGRAM on "now"; THE FIRST BUYER / HARPAL SINGH / INDIAN
  AIRLINES STAFF · LUCKY-DRAW WINNER on "Harpal" (nothing more; no picture of a person) with AUTOCAR PROFESSIONAL · 15 AUG 2022
  · PTI · 14 DEC 2023; on "restored" the car brightens with a polish sweep and is roped off by six posts, and FIRST CAR, TODAY
  / RESTORED · DISPLAYED AT THE COMPANY'S HEADQUARTERS lights (PTI's wording "displayed").
- **2D (30-31) THE PRICE IN YEARS OF INCOME** (chapter II's revealing move): the camera ARRIVES PUSHED IN (zoom 1.50) on a price
  tag (PRICE PAID / 1983 on "nineteen" / ≈ ₹47,500 · (AUTOCAR) on "forty"), then pulls back as 15.6 calendars drop into dashed
  slots (1 CALENDAR = 1 YEAR'S AVERAGE INCOME PER PERSON) with a firebrick bracket; ≈ 15.6 YEARS lands on "fifteen" with
  ₹47,500 ÷ ₹3,040 A YEAR · COMPUTED and WORLD BANK · GNI PER PERSON, 1983 AND 2025; the card HOW TO READ IT / EARLY BUYERS:
  BETTER-OFF / AVERAGE PER PERSON, NOT A HOUSEHOLD lights on "better-off".
- **2E (32) THE CHEAPEST MARUTI**: a price tag ALTO K10 / FROM ₹3.70 LAKH / EX-SHOWROOM / 22 SEP 2025 lit on "cheapest" (AUTOCAR
  INDIA · 22 SEP 2025 · DEALER PRICE LIST); SAME SCALE · 1 CALENDAR = 1 YEAR OF INCOME PER PERSON · DIFFERENT CARS, DIFFERENT
  TAXES · WORLD BANK; the 1983 row (15.6 calendars, ≈ 15.6 YEARS) and below it, same calendar size, 1.6 calendars drop on
  "year": ≈ 1.6 YEARS · ₹3.70 LAKH ÷ ₹2,32,986 A YEAR · COMPUTED.
- **2F (33) THE TEST**: a car under a dust cover (tag A lit on "never"), WOULD BUYERS BOOK / AN UNSEEN CAR?, an empty roped
  queue lane with chalk chevrons pointing LEFT and BOOKINGS lit on "book"; QUESTION A / 1,20,000 BOOKED · 20,000 PLANNED · WHY?
  / ANSWERED IN III; NEXT: III · THE QUEUE on "seen"; the firebrick arrow out LEFT at E(33) - 0.05; Veil 0.30 at E(33) + 0.1.
  Then scene.py's turn (U2: STOP II · THE CAR / SMALL, LIGHT, ≈ ₹47,500 / BUILT FOR FOUR OR FEWER; J3).

### What chapter 3 contains (`chapters/ch03.py`, row 3, y 6,000, running RIGHT, stations 3A..3F at x = 0 ... 27,000)

- **3A (34-35) BOOKINGS, YEAR ONE** (chapter III's revealing move): arrives at the station zoom, PUSHES IN (zoom 1.60) on a
  typed card as Suzuki's words are typed on "warning" (SUZUKI, AS BHARGAVA RECALLS · RECREATION · AUTOCAR PROFESSIONAL · 15 DEC
  2023), holds, then PULLS BACK as 120 car shapes POUR up off the belt into three empty trays (ONE SHAPE = 1,000 BOOKINGS);
  1,20,000 lands on "one lakh".
- **3B (36-38) BOOKINGS AND THE PLAN**: 1,20,000 BOOKED (3 lit trays) above THE PLAN: year one's tray lights its LEFT HALF
  (20 shapes = 4 columns x 5 rows, `ClipYard`) on "twenty" (20,000 · YEAR ONE), year two's dashed tray (40,000 · YEAR TWO) on
  "forty"; on "six" chalk lines split the booked trays into six halves numbered 1-6 in firebrick, a firebrick frame rings the
  year-one half, 6× lands (BOOKINGS ÷ YEAR-ONE PLAN · COMPUTED); ONE SHAPE = 1,000 BOOKINGS OR CARS / ONE TRAY = 40 SHAPES =
  40,000 CARS; a typed card BHARGAVA RECALLS: “…they were shocked!” typed on "shocked" (the camera holds to 165.2 s so it reads).
- **3C (39-41) QUESTION A ANSWERED**: Toshihiro Suzuki's words typed on a card (TOSHIHIRO SUZUKI · PRESIDENT · MARUTI SUZUKI
  RELEASE · 16 NOV 2026 · RECREATION), the "no idea" line marked on "no idea"; a NEW `CoveredCar` "A" (1C's stay covered) has
  its cover pulled off on "why" and is ringed on "rush"; the card QUESTION A / ANSWER: TWO MAKERS, FOR DECADES / “DECADES-OLD
  DUOPOLY” · WARD'S · 2001 lights on "Two"; P01 (A LATER PHOTO: GOA, OCTOBER 1994 · PHOTO: ANDREW BONE · CC BY 2.0) pings.
- **3D (42-43) WHAT BUYERS GOT**: IN AUTOCAR PROFESSIONAL'S WORDS / “RELIABILITY AND FRUGALITY” / “LOW COST OF MAINTENANCE” /
  AUTOCAR PROFESSIONAL · 15 AUG 2022 on "cheap"; 1E's trays come back at 1E's geometry (token 70): 1981 MARKET: 1 TRAY and
  GOAL: 1,00,000 A YEAR = 2.5 dashed trays, which FILL on "one lakh" (= 2.5 TRAYS, a bracket); MORE THAN 1,00,000 A YEAR lands
  on "one", AFTER ABOUT 5–6 YEARS on "five" (Bhargava's "after about 5-6 years of inception"), BHARGAVA · AUTOCAR PROFESSIONAL ·
  14 AUG 2022; ONE CAR SHAPE = 1,000 CARS / ONE TRAY = 40,000 CARS.
- **3E (44-45) THE WAITING LISTS**: a queue of five generic cars rolls up between roped posts and stalls on "long"
  (ILLUSTRATION · NOT TO SCALE); CAPACITY NOT RAISED UNTIL 1992–93 lands on "nineties"; a boom barrier's striped arm drops on
  "foreign" (a clunk) and FOREIGN EXCHANGE lights; typed cards: R. C. BHARGAVA “…we couldn't raise the capacity at Maruti till
  1992-93 because it needed foreign exchange.” (typed on "foreign", marked) and AUTOCAR INDIA STAFF “…customers were willing to
  pay more than Rs 1 lakh” · AUTOCAR INDIA · 14 DEC 2013 (typed on "willing", marked on "one lakh").
- **3F (46-47) FIRST EXPORTS**: a shipping crate rides up off the belt: 1987 on "nineteen", 500 CARS on "five", FIRST LOT; a
  HUNGARY rubber stamp slams on "Hungary" (MARUTI SUZUKI · ANNUAL REPORT 2025-26); MARUTI 800s MADE, IN ALL: 2.5 trays = 1 LAKH ·
  BY 1986-87 and 12.5 trays = 5 LAKH · BY 1992-93 (same shape size, lit from "lot"; PTI · 14 DEC 2023 · ONE TRAY = 40,000 CARS);
  NEXT: IV · THE SUPPLIERS on "parts"; the firebrick arrow out RIGHT at E(47) - 0.05; Veil at E(47) + 0.1. Then scene.py's turn
  (U3: STOP III · THE QUEUE / 1,20,000 BOOKED · 20,000 PLANNED / SIX TIMES THE PLAN; J4).

### Checked (stage 2; final code, final timing, words.json)

- `out/contact_ch02.jpg` (a still per line + 6 extras at moves), `out/contact_ch03.jpg` (a still per line + 7 extras),
  `out/strips_ch02.jpg` (J1/U1 -> J2 -> 2A, every station move, the 2D pull-back, 2F -> U2 -> bend -> J3) and
  `out/strips_ch03.jpg` (the 3A push and pull, every move, 3F -> U3 -> bend -> J4): no empty frame, the joins clean; 1080p sheets
  of every station and the push-ins looked at, 1080p crops at the figure landings (15.6, 1.6, 1,20,000, 1,00,000, 1992–93: "?"
  then the figure, no in-between value; scratch sheets deleted); the 720p drafts with the voice **`out/draft_ch02.mp4`**
  (91.7-146.9 s) and **`out/draft_ch03.mp4`** (144.1-202.6 s) and frames pulled at the hit words (`out/draft_ch02_frames.jpg`,
  `out/draft_ch03_frames.jpg`).
- `checks38.py films/L038_maruti_800 0 205 0.25`: **0 findings**. `make_beats.py`: 0 warnings. `facts.py`: every assert passes.
  `rule438.py films/L038_maruti_800 1 47`: only accepted exceptions: line 4's hook question (stage 1) and the quotes on typed
  RECREATION cards (34 Suzuki's words, 39 Toshihiro Suzuki's words, 45 Autocar India's words).
- Fixed after the passes: on-screen phrases that repeated 3+ spoken words were re-worded (FRONT-WHEEL DRIVE -> DRIVE · TO THE
  FRONT WHEELS; FRONT DISC BRAKES -> BRAKES · DISCS AT THE FRONT; GURGAON (NOW GURUGRAM) -> GURGAON · HARYANA · TODAY: GURUGRAM;
  "an Indian Airlines employee" / "won the chance in a lucky draw" -> INDIAN AIRLINES STAFF · LUCKY-DRAW WINNER; EARLY BUYERS WERE
  THE BETTER-OFF -> EARLY BUYERS: BETTER-OFF; NEEDED FOREIGN EXCHANGE / WILLING TO PAY -> Bhargava's / Autocar's own words on
  typed cards; CHEAP TO RUN AND TO KEEP -> Autocar Professional's own words; ON DISPLAY AT -> DISPLAYED AT; YEAR OF AVERAGE
  INCOME -> YEAR'S AVERAGE INCOME); job cards whose text overflowed (heights now hold title x 0.68 + subs x 1.28 + margins);
  RECREATION footers that touched the source line (now on the header line when they fit); a pushed-in frame that cut a source
  line at its edge (2D re-centred); overlay trays that showed dark before they lit (their t_in now at the fill); PourYard
  showing ghosts after the pour (lit at the landing); a label with a figure readable as a ghost (4 OR FEWER ON BOARD, the crate's
  rows: now hidden until their word); four notes under 20 px; 2C's and 2E's crowded labels; 3A's empty lower half (re-laid).

## Unsure (stage 2)

- **Re-worded payoffs**: the brief's wording FRONT-WHEEL DRIVE · FRONT DISC BRAKES, GURGAON (NOW GURUGRAM), the CARE phrases for
  Harpal Singh and EARLY BUYERS WERE THE BETTER-OFF would each type 3+ words the voice says in that line (rule 5): they are
  shown re-worded (same facts, see "Fixed"). INDIAN AIRLINES STAFF / LUCKY-DRAW WINNER stand for "an Indian Airlines employee"
  / "won the chance in a lucky draw".
- **Quotes on typed cards** are accepted rule-5 exceptions (34, 39, 45); they are labelled RECREATION (photos.json R8).
- The 15.6 / 1.6 calendars are "1 CALENDAR = 1 YEAR OF AVERAGE INCOME PER PERSON" (World Bank GNI per person), a picture of a
  COMPUTED ratio, not wages; 2E says DIFFERENT CARS, DIFFERENT TAXES (from the research file's caption).
- 3D's filled third tray shows 20 shapes as the top 2.5 rows (TrayYard's fractional rule), while its dashed outline is half a
  tray wide (1E's dashed rule); both are stage-1 behaviour.
- The 3E queue cars are an illustration (no waiting-list count exists in the research); they are bigger, detailed car tops,
  unlike the die-cut unit shapes.
- The arrows out (E - 0.05) draw on as the camera leaves, as in chapter I; stage 4 may move all three earlier together.

## Done (stage 3, 31 Dec 2026)

- `chapters/ch04.py` and `chapters/ch05.py` (below), hero / typed of lines 48-74 (`heroes38_s3.py`; make_beats 0 warnings; the
  voice files' md5s unchanged against `tools/long_film/L038/voice_hash.txt`), a **STAGE-3 BLOCK** at the end of `facts.py`
  (`insert_block38_s3.py` + `facts/stage3_block.py`, between `# >>> STAGE-3 BLOCK BEGIN` / `# <<< STAGE-3 BLOCK END`, after the
  STAGE-2 block; the MODEL, FILM and STAGE-2 BLOCKS untouched: the script asserts everything outside the block equals stage
  2's md5 a7318d16...; facts.py's md5 after stage 3: **7dfd536833177b4f0b1b943684269d5e** = stage 4's protected base). The block
  holds every on-screen string of IV-V (`S4_*`, `S5_*`), new dated source labels (`SRC_WARDS01` WARD'S · MAY 2001, `SRC_SMC02`
  SUZUKI GLOBAL NEWS · 16 MAY 2002, `SRC_SMCHIST`, `SRC_ES0203`, `SRC_ES0304`, `SRC_BT06` BUSINESS TODAY · 30 NOV 2006,
  `SRC_UNI07` UNI · 10 MAY 2007, `SRC_WARDS07`), the stake steps with their own years (`S5_STEPS`, `S5_FMT`, `S5_MARK`), the
  computed `S5_YEARS` (≈ 20 YEARS · OCT 1982 – MAY 2002 · COMPUTED), `S4_PEGS` (225 / 450), `S4_COINS` (100 / 91), and the
  QUOTES and quoted phrases (`S4_PHASED_Q` Bhargava's 93 percent words, "set up and nurtured by Maruti Suzuki", "…became the
  foundation for global car companies as well.", "largely on account of EVs", "three years ago", "a 50/50 joint venture",
  `S5_EDGE_Q`), each asserted word for word against the research docstring (`_in_doc`). No new research; no figure typed by
  hand.
- `items.py`: 12 new items at the END (docstring lists them): `KitCrate`, `FeederLanes`, `PegBoard`, `CoinTray`, `Container`,
  `PinField`, `ShareGauge`, `StepRack` (1F's `ShareRack`, same drawing and scale, whose label STEPS: the new figure and its own
  year at once while the slider slides; '?%' until the first key; a firebrick CONTROL line at 50 %; the 50 % line is knocked
  out behind the label), `Envelope`, `Certificate`, `Bundles`, `NamePlate`. Earlier items unchanged. `photos.json`:
  recreations R10-R12 added.

### What chapter 4 contains (`chapters/ch04.py`, row 4, y 9,000, running LEFT, stations 4A..4F at x = 27,000 ... 0)

- **4A (48-49) ASSEMBLED FROM KITS**: two pine kit crates ride up off the belt; CKD KIT / FROM: JAPAN / TO: GURGAON stencilled on
  "kits" / "Japan" / "Gurgaon"; the second crate's lid lifts off on "assembled" (generic parts in straw: tyre, seat, steering
  wheel, boxes); CKD = COMPLETELY KNOCKED-DOWN · DEC 1983 ONWARD · AUTOCAR PROFESSIONAL · 15 AUG 2022; Bhargava's own words typed
  on a RECREATION card on "phased" ("…we adopted a phased manufacturing programme … by about 93 percent within five years.",
  14 Aug 2022), the 93-percent line marked on "year by year", HIS WORDS · NOT A MEASURED SHARE; five YEAR slats (PLAN PERIOD ·
  1983–88) light in a wave on "year by year". The 1980s localisation percentages are NOT shown.
- **4B (50-51) THE PARTS MAKERS**: three supplier bays (ochre dashed floor paint) send roller feeder lanes down to the main belt
  one by one on "parts makers", parts boxes riding them (ILLUSTRATION · PARTS ON FEEDER LANES); IN MARUTI SUZUKI'S WORDS “SET
  UP AND NURTURED BY MARUTI SUZUKI” · PRESS RELEASE · 13 DEC 2008 on "helped"; BHARAT SEATS · INCORPORATED 1986 · MARUTI'S
  STAKE 14.81% on "Bharat", SKH METALS · 1986 · 37.03% on "Metals", JAY BHARAT MARUTI · 1987 · 29.28% on "partners"; AS OF 31
  MAR 2026 · ANNUAL REPORT 2025-26 · YEAR: FROM THE CIN with the first stake. Plain type, no logos.
- **4C (52-53) THE SUPPLIER BASE** (chapter IV's revealing move): the camera ARRIVES PUSHED IN (zoom 1.50) on a steel pegboard:
  225 pegs hang in a wave, ≈ 225 · VENDORS · DEC 2008 · MARUTI SUZUKI · 13 DEC 2008 lands on "two hundred", MANY: LISTED
  COMPANIES on "listed"; it PULLS BACK as a second board twice as wide on the SAME scale (1 PEG = 1 SUPPLIER · SAME SCALE ON
  BOTH BOARDS · COUNTS AS EACH SOURCE GIVES THEM) takes 450 pegs: 450+ · FY2025-26 · TIER-I (DIRECT) SUPPLIERS on "four
  hundred"; cards DEC 2008 · 25 YEARS IN (on "Twenty") and SOURCE · FY2025-26 · ANNUAL REPORT 2025-26.
- **4D (54-55) BOUGHT IN INDIA**: a steel tray of 100 generic ₹1 coins (bracketed on "hundred"); 91 turn brass in a wave and
  **91.06%** lands on "ninety-one" (OF INPUTS BY VALUE, SOURCED DIRECTLY FROM WITHIN INDIA · FY2025-26 · ANNUAL REPORT 2025-26),
  then FY2024-25: 94.36% · LOWER IN FY2025-26: “LARGELY ON ACCOUNT OF EVs”; 1 COIN = ₹1 OF EVERY ₹100 OF INPUTS (the 9 dull coins
  are not labelled); MARUTI SUZUKI, ON THE 1990s “…BECAME THE FOUNDATION FOR GLOBAL CAR COMPANIES AS WELL.” · PRESS RELEASE ·
  13 DEC 2008 on "global", with arrows from INDIA'S PARTS MAKERS to three generic cars (MARUTI · OTHER CARMAKERS · ILLUSTRATION
  · GENERIC SHAPES) on "base" / "global".
- **4E (56-57) COMPONENT EXPORTS**: a pale steel container (AUTO COMPONENTS) rides in; EXPORT stamped on it on "export"; **OVER
  $20 BILLION** lands on "twenty", EACH YEAR · IN COMPONENT EXPORTS · INDIA'S WHOLE COMPONENT INDUSTRY · NOT MARUTI ALONE ·
  BHARGAVA · AUTOCAR PROFESSIONAL · 15 DEC 2023; SERVICE STATIONS (on "service") · BEYOND THE CITIES · FOR 800 OWNERS (on
  "outside") · AUTOCAR PROFESSIONAL · 14 AUG 2022: service pins pop up between big-city circles (legend LARGE CITY / SERVICE
  STATION; ILLUSTRATION · NOT A MAP).
- **4F (58-59) MARKET SHARE · PASSENGER CARS**: a vertical 0-100 % gauge (`ShareGauge`); ≈ 83% · ABOUT 1998 · “THREE YEARS AGO” ·
  WARD'S · MAY 2001 lands as ONE labelled dot on "eighty-three" (ONE DOT = ONE SOURCE, ONE MEASURE); three generic rival cars
  roll up off the belt on "rivals" (NEW RIVALS · GENERIC SHAPES); a car under a dust cover, tag B lit on "question", the card
  QUESTION B (1C's words) lit; NEXT: V · CONTROL on "controls"; the firebrick arrow out LEFT at E(59) - 0.05; Veil 0.30 at
  E(59) + 0.1. Then scene.py's turn (U4: STOP IV · THE SUPPLIERS / 91 OF EVERY ₹100 OF INPUTS: BOUGHT IN INDIA / FY2025-26; J5).

### What chapter 5 contains (`chapters/ch05.py`, row 5, y 12,000, running RIGHT, stations 5A..5F at x = 0 ... 27,000)

- **5A (60-61) SUZUKI'S STAKE** (1F's rack returns: `StepRack`, same drawing, 100 % = 1,850 world px): SUZUKI'S SHARE OF MARUTI ·
  THE RACK FROM CHAPTER I; the SIGNED / SAT 2 OCT 1982 stamp slams again on "deal"; '?%' until the slider lands at **26% · 1982**
  on "twenty-six"; the dashed 1982 plan block (AGREED 1982: TO 40% WITHIN 5 YEARS) is filled on "forty": **40% · 1987**; **50% ·
  1992** on "fifty"; EQUAL PARTNERS on "equal", “A 50/50 JOINT VENTURE” on "fifty" (WARD'S · MAY 2001); sources 1982: BHARGAVA ·
  AUTOCAR PROFESSIONAL · 15 DEC 2023 (on "twenty-six") / 1987, 1992: AUTOCAR PROFESSIONAL · 4 SEP 2007 (on "forty"). The label
  and its year change together on the word; the slider slides 0.45 s (a picture); no value in between is ever shown.
- **5B (62-64) A DISPUTE, THEN RIVALS**: a sealed manila envelope: SEP 1997 on "ninety-seven", OVER AN APPOINTMENT on "dispute",
  ARBITRATION on "arbitration"; SETTLED / JUN 1998 stamped on "settled" (SUZUKI · CORPORATE HISTORY; no names, no blame); the
  gauge again: ≈ 83% · ABOUT 1998 (from 4F) and **56.8% · 2000** on "fifty-six" (PASSENGER CARS · WARD'S · MAY 2001 · DOTS, NOT A
  TREND LINE; never joined to later measures); Bhargava's words typed on a RECREATION card on "Bhargava" ("Low cost of
  ownership, and convenience in terms of access to dealers, were some of the key differentiators.", 14 Aug 2022), the
  ownership line marked on "low", the dealers line on "access".
- **5C (65-66) CONTROL** (chapter V's revealing move): the camera ARRIVES PUSHED IN (zoom 1.48) on the rack at 50% · 1992; the
  50 % line turns firebrick on "majority" (MAJORITY: OVER 50%); **54.2% · MAY 2002** on "fifty-four" (54.2%: SUZUKI GLOBAL NEWS ·
  16 MAY 2002 beside the rack); the camera PULLS BACK to the card RIGHTS ISSUE · MAY 2002 · ₹400 CRORE · THE GOVERNMENT RENOUNCED
  ITS RIGHTS (lit on "rights") and the swinging tag CONTROL PREMIUM · **₹1,000 CRORE** · PAID TO THE GOVERNMENT (on "one
  thousand"); sources ₹400 CRORE, PREMIUM: SUZUKI GLOBAL NEWS · 16 MAY 2002 / RENOUNCED: ECONOMIC SURVEY 2002-03.
- **5D (67-69) THE PUBLIC OFFER**: a share certificate drawn in code (RECREATION · WORDS FROM THE SOURCES): MARUTI UDYOG LIMITED ·
  OFFER FOR SALE · JUNE 2003 (on "June") · FINAL OFFER PRICE · **₹125 A SHARE** (on "one hundred"); 27.5% OF THE EQUITY ·
  ECONOMIC SURVEY 2003-04 on "sold"; PRICE, DEMAND: BUSINESS TODAY · 30 NOV 2006; OVERSUBSCRIBED / **10.68×** stamped on "ten"; a
  tray THE GOVERNMENT'S SHARES · NOT TO SCALE with three same-size bundles (2003 · 2006 · LAST): the 2003 bundle leaves (down
  into the belt) on "public", TWO TRANCHES lit and bracketed on "two", the 2006 bundle leaves on "rest", BOUGHT BY FINANCIAL
  INSTITUTIONS · UNI · 10 MAY 2007 on "financial". No return figure, no listing price.
- **5E (70-71) THE LAST SHARES**: **10.27% · THU 10 MAY 2007 · ₹2,360 CRORE · TO 32 FINANCIAL INSTITUTIONS** land on "ten" (UNI ·
  10 MAY 2007 · WARD'S · MAY 2007); the LAST bundle slides out of the tray on "went"; THE JOINT-VENTURE PARTNERS: two steel plates
  SUZUKI / THE GOVERNMENT: the government's plate is unbolted and slides off on "left", GOVERNMENT EXITS stencilled where it
  was; a steel name plate MARUTI UDYOG / LIMITED is rolled over and re-stencilled MARUTI SUZUKI / INDIA LIMITED on "renamed"
  (RENAMED · 2007 · SUZUKI · CORPORATE HISTORY · AUTOCAR PROFESSIONAL · 4 SEP 2007).
- **5F (72-74) THE STAKE LADDER · 1982–2026**: the rack with every rung (marks 1982 · 1987 · 1992 · 2002 · 2026); **58.53% · 31 MAR
  2026** on "fifty-eight" (31 MAR 2026: MARUTI SUZUKI · ANNUAL REPORT 2025-26); **QUESTION B answered**: a NEW `CoveredCar` "B"
  (1C's stays covered) is uncovered on "step" and ringed on "agreement", the card QUESTION B / ANSWER: IN AGREED STEPS / 26% ·
  40% · 50% · 54.2% lit on "agreement"; a bracket from the 1982 rung to the 2002 rung and ≈ 20 YEARS · OCT 1982 – MAY 2002 ·
  COMPUTED on "twenty"; NEXT: VI · THE END OF THE CAR on "little"; the firebrick arrow out RIGHT at E(74) - 0.05; Veil 0.30 at
  E(74) + 0.1. Then scene.py's turn (U5: STOP V · CONTROL / 26% · 40% · 50% · 54.2% · 58.53% / THE GOVERNMENT LEFT IN 2007; J6).

### Checked (stage 3; final code, final timing, words.json)

- `out/contact_ch04.jpg` (a still per line + extras at moves), `out/contact_ch05.jpg` (a still per line + extras),
  `out/strips_ch04.jpg` (3F -> U3 -> bend -> J4 -> 4A, every station move, the 4C pull-back, 4F -> U4 -> bend -> J5 -> 5A) and
  `out/strips_ch05.jpg` (every station move, the 5C push and pull-back, 5F -> U5 -> bend -> J6 -> the ch6 placeholder): no empty
  frame, the joins clean; 1080p sheets of every station, of the 4C / 5C pushed frames and of every rack step (a frame just
  before, on and after each of 26 / 40 / 50 / 54.2 / 58.53: '?' or the old figure with its own year, then the new figure with
  its year at once; never a value in between) and of every figure landing (scratch sheets deleted); the 720p drafts with the
  voice **`out/draft_ch04.mp4`** (199.4-258.0 s) and **`out/draft_ch05.mp4`** (255.2-329.0 s) and frames pulled at the hit words
  (`out/draft_ch04_frames.jpg`, `out/draft_ch05_frames.jpg`).
- `checks38.py films/L038_maruti_800 0 330 0.25`: **0 findings**. `rule438.py films/L038_maruti_800 1 74`: only accepted
  exceptions (line 4's hook question; the quotes on typed RECREATION cards: 34, 39, 45 and **64** Bhargava's words). `make_beats.py`:
  0 warnings. `facts.py`: every assert passes.
- Fixed after the passes: the brief's MORE THAN $20 BILLION A YEAR typed line 56 word for word (make_beats flagged it): shown as
  OVER $20 BILLION / EACH YEAR · IN COMPONENT EXPORTS (same figure, `S4_EXP_FIG`); LOW COST OF OWNERSHIP / ACCESS TO DEALERS
  would type line 64: shown only as Bhargava's words on a RECREATION card, marked on their words; the renamed plate is two lines
  (MARUTI SUZUKI / INDIA LIMITED, the name in plain type) so no single string types line 71; the dashed / firebrick 50 % line ran
  through the rack's figure (now knocked out behind the label); the kit crate's lid swung about the world origin (now about the
  crate); the container's EXPORT stamp did not read on dark steel (pale container); the 4C / 5C pushed frames cut the heading
  and a right-column label at the frame edge (re-aimed; boards and labels moved) and showed a figure without its source (a
  source line now sits beside the 225 and the 54.2%); labels carrying a figure were readable as dim ghosts before their word
  (5A sources, "A 50/50 JOINT VENTURE", the tranche source, ≈ 20 YEARS, 54.2%'s source: now hidden until the word; the last
  bundle reads LAST, its date lands on its word); 4B's stake figures ran into their labels; 4E's figure sat under the container;
  5E's tray label read as one phrase with 10.27% and its GOVERNMENT EXITS ran into the source line; the last bundle slid down
  across the name plate (now out to the left); the certificate's footer touched ₹125.

## Unsure (stage 3)

- **Re-worded payoffs** (rule 5): MORE THAN $20 BILLION A YEAR -> OVER $20 BILLION / EACH YEAR · IN COMPONENT EXPORTS; LOW COST OF
  OWNERSHIP · ACCESS TO DEALERS -> Bhargava's own words on a RECREATION card (an accepted exception, line 64); NEXT: V · CONTROL /
  NEXT: VI · THE END OF THE CAR do not type lines 59 / 74.
- **The renamed plate** shows the company's name on two lines (MARUTI SUZUKI / INDIA LIMITED) while line 71 says "renamed Maruti
  Suzuki India": a name on a physical plate, checked per string by rule438 (each line has 2 spoken words). Stage 4 / the owner may
  prefer the plate lit just after line 71 ends.
- **The government's shares are NOT drawn on the rack** (their sources do not add up): 5D / 5E show them as same-size bundles in
  a tray (NOT TO SCALE) with only the documented labels (2003 · 27.5% OF THE EQUITY on the certificate's station; 2006 unlabelled
  in size; the LAST 10.27%). UNI's "25 per cent" for 2003 and the 18.27% of the two tranches are NOT shown.
- The 2006 tranche is dated 2006 from Ward's (single source, READ) and UNI's "two tranches"; its amount (₹1,580 crore) is not shown.
- 4D's 9 dull coins are not labelled (the report's measure is inputs sourced "directly from within India"; the rest is not
  described in the research).
- 4C compares Maruti's 2008 "vendors" with the annual report's FY2025-26 "Tier-I suppliers" on one scale (the research's
  TRUE_SCALE allows it): COUNTS AS EACH SOURCE GIVES THEM is on screen.
- AGREED 1982: TO 40% WITHIN 5 YEARS (5A) and ≈ 83% (5B) are on screen before their lines because they are callbacks (said in
  lines 20 and 58).
- The arrows out (E - 0.05) draw on as the camera leaves, as in I-III.

## The voice (Chatterbox; built, checked, line 51 re-voiced, FROZEN)

- **Chatterbox** (`films/_kit/voice.json`: exaggeration 0.5, cfg 0.5, temperature 0.7), lead 0.4 s, tail **8.465 s**
  (`meta.json`; set by `set_tail38.py` so the end screen is exactly the last 16.0 s from L(95) - 0.4 = 425.764 s), one take per
  chapter (each line voiced on its own, seed 1000 x id + attempt, joined with 0.65 s pauses), chapter pauses **2.8 s**
  (`gap_after` of lines 22, 33, 47, 59, 74), line 94's `gap_after` **3.0 s** (the finale's lift-off), breathing gaps 0.3-1.0 s.
  Total **441.764 s (7:21.8)**.
- How it was built (all logged): the pronunciation test first (`name_test38.py`, `scratchpad/L038/names.txt`, log
  `scratchpad/L038/names/name_test.log`; small.en + medium.en, beam 5): Maruti, Maruti 800, Suzuki, Harpal Singh, Indian
  Airlines, Ambassador, Padmini, Shillong, rupees, Toshihiro heard right; "Udyog" heard "Ujog", "Gurgaon" "Gurgon", "Gurugram"
  "Gudagram / Gudigram", "Bhargava" "Bargava / Bargatha", "Takeuchi" "Takuchi", "lakh" sometimes "LAC", "crore" right: the
  sounds match (Indian / Japanese names, Whisper spelling): accepted, no respellings. Then `tools/film_build.sh
  films/L038_maruti_800 voice` voiced all 96 lines in one run (05:55-06:33 UTC, `audio/chatterbox.log`, build log
  `scratchpad/L038/voice_build.log`; split_takes flags only line 40 "So why the rush?", a short line: the cut is right). Then
  **medium.en, beam 5, on ALL 96 lines** (`audio/voice_check_medium.json`, `scratchpad/L038/medium.log`).
- **Fixed after the checks**: **51** "like Bharat Seats and S K H Metals" was heard "Bharat Seeds" by BOTH models: re-voiced alone
  with `REQUIRE=seats` (`splice38.py 51`, attempt 2: small.en and medium.en both "Bharat Seats and SKH Metals"; 0.88 is only
  "S K H" vs "SKH") and spliced into T04 (the first T04 is in `scratchpad/L038/takes_v1/`); then `KEEP_TAKES=1 ... voice`,
  `set_tail38.py`, `KEEP_TAKES=1 ... voice`, `word_times.py`; medium.en on 51 again and merged. Chapter 1's times are unchanged
  by the splice (everything after line 51 moved by -0.37 s).
- **Accepted** (the remaining differences): number formats (5, 21, 25, 30: "2 October 1982", "796cc", "Rs. 47,500", "15.5
  years"), lakh heard "light" / "locked" / "lap" by one model each (14, 35, 43: the other model heard it right), rupees heard
  "rubies" by one model each (83 small, 85 medium), 9 "the cart self" (medium only; small.en exact), names (18 / 23 / 34 / 38 /
  92 Bhargava -> "Bargava / Baragawa / Barkava"; 27 / 48 / 77 Gurgaon -> "Gurgon"), 45 "AutoCart India" (small only), 55
  "car makers" (spelling). Stage 4 should listen once to lines 38, 51 and 85 in the mix.
- **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice` (except
  with `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move. (`hero` / `typed` may
  be edited; then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L038_maruti_800`.) md5
  of the frozen files: `tools/long_film/L038/voice_hash.txt`; a copy of the frozen script.json:
  `tools/long_film/L038/script_frozen.json`.
- `audio/voice_check.json` (small.en, all 96, the re-voiced line merged) and `audio/voice_check_medium.json` (medium.en, all 96,
  51 re-checked and merged) are complete; `audio/words.json` is written. **Commit** `audio/takes/*.wav`, `audio/narration.m4a`,
  `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and `fonts/` with the film (the owner's job).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I A frozen market | `chapters/ch01.py` | 1-22 | 0.40 | 91.91 | 91.5 s | 289 | row 1 (y 0), right | BUILT (stage 1) |
| 2 II The car | `chapters/ch02.py` | 23-33 | 94.70 | 144.09 | 49.4 s | 163 | row 2 (y 3,000), left | BUILT (stage 2) |
| 3 III The queue | `chapters/ch03.py` | 34-47 | 146.89 | 199.41 | 52.5 s | 174 | row 3 (y 6,000), right | BUILT (stage 2) |
| 4 IV The suppliers | `chapters/ch04.py` | 48-59 | 202.21 | 255.17 | 53.0 s | 172 | row 4 (y 9,000), left | BUILT (stage 3) |
| 5 V Control | `chapters/ch05.py` | 60-74 | 257.97 | 325.53 | 67.6 s | 205 | row 5 (y 12,000), right | BUILT (stage 3) |
| 6 VI The end of the car, and the lesson | `chapters/ch06.py` | 75-94 | 328.33 | 423.16 | 94.8 s | 298 | row 6 (y 15,000), left | BUILT (stage 4) |
| Finale | `chapters/finale.py` | 95-96 | 426.16 | 433.30 | 7.1 s + 8.47 s tail (end 441.76) | 24 | U6, then the lift-off to the whole hall | BUILT (stage 4) |

Total 441.764 s (7:21.8), 1,325 spoken words, 96 lines; end screen 425.764-441.764.
Word balance per stage: stage 1 (lines 1-22) 289 words / 91.5 s; stage 2 (23-47) 337 / 104.7 s; stage 3 (48-74) 377 / 123.3 s;
stage 4 (75-96) 322 / 105.0 s + the sound, render and pipeline work. Pauses between chapters: 2.80 s (the turn). Line times:
`beats.md`, or `ctx.L(i)` / `ctx.E(i)`.

## What stages 2-4 must know

- **The voice is final** (see above). Timing: `ctx.L(i)` / `ctx.E(i)` / `ctx.W(i, word)` (words.json; a case-insensitive
  SUBSTRING of the SPOKEN text: "forty" finds "forty-seven"; use `nth=` for a repeat). The turn lands on chapter n's J plate
  at L(first) - 0.45; the chapter's first key is due at L(first) + 0.35 .. 0.55 on station A (even chapters: x = 27,000,
  travelling LEFT).
- **Rows go DOWN** (y = (ch - 1) x 3,000). Even chapters travel LEFT (station A at x = 27,000; arrows out point left).
- **The belt is the bottom of the frame** (centre y + 1,065): nothing readable below y + 759 (the 74 % line at the hold zoom
  0.9105); content x ± 1,830, y - 800 .. y + 780 (top 7 %); keep camera centres within about ± 40 of the station (move the
  spotlight with `light=` instead; a push-in that cuts text at the frame edge fails checks38 and was dropped in 1A).
- **No station may arrive half-empty**: lay every station out on arrival (pale job cards with a title, ghost stencils,
  ghost / dashed trays, covered cars) and light things on their words. **A label that carries a figure is never readable
  before its word** (`JobCard` subs, `Stencil(lit_t=, ghost=True)`, `ctx.Land(..., spin_from=)`). No blank cards.
- **One unit, one scale**: ONE CAR SHAPE = 1,000 CARS, ONE TRAY = 40 SHAPES = 40,000 CARS (`items.TrayYard`; say `F.UNIT_TOKEN`
  / `F.UNIT_TRAY` on every station that counts cars; the same token size for amounts compared side by side). Firebrick =
  the key figure / the mark; nothing else is coloured for meaning (jade and ochre are floor paint).
- **Build stations from physical objects that move and change** (trays that light or fill, dashed goal trays, covered cars
  uncovered, the share rack's slider, tags that swing, crates, things riding the belt, the courier); job cards only for labels
  and sources (the stage-1 lesson of L035 / L037).
- **Callbacks set up in ch1**: (a) **1C's covered cars** (`ctx.loops`): answer A in 3C, B in 5F, C in 6B by adding a NEW
  `CoveredCar(..., uncover_t=)` there (L 700-900, a tag letter, `lit_t`), ringing it (`Ring(..., ry=)`); 1C's stay covered;
  (b) **1A's tray / yard** (token 21, pitch 128 x 134): 6B's 29.2-lakh 800s = 73 trays beside 60.6, the finale; (c) **1E's 2.5
  dashed trays** (token 70): 3D fills them (more than 1,00,000 a year); (d) **1F's ShareRack** (100 % = 1,850 world px): V
  draws the same rack and climbs 26 -> 40 -> 50 -> 54.2 -> 58.53 (`F.STAKE_S`; never the government's path); (e) **the belt**:
  `board.stop_t` stops the slats (6B, the last 800), `ctx.hops` places the courier, stage 4 may paint it firebrick.
- **CARE** (top of this file) per chapter: II (Harpal Singh: name, job, lucky draw, price; the income figure per person,
  COMPUTED, early buyers better-off; the Alto price dated 22 Sep 2025), III (Bhargava recalls; Toshihiro Suzuki's own words,
  16 Nov 2026; Autocar's premium attributed as "willing to pay"), IV (Bhargava's 93 % quote only as his words on a RECREATION
  sheet; the 1980s percentages are SECOND: left out; suppliers part-owned "as of 31 Mar 2026"), V (no names, no blame in the
  dispute; 56.8 % and 83 % are passenger cars per Ward's, labelled; no "sold too cheaply"; the IPO without returns), VI (the
  market value ONCE, dated, with PAST RESULTS + NOT ADVICE in the world; the Q2 profit fall; lessons general; limits honest;
  the Nano in one line, no numbers).
- **Sizes** that read (world px at the hold zoom 0.9105; 1 world px ≈ 0.455 px at 1080p): heads (stencil) 104-130; hero
  figures (fig) 170-420; labels (condb) 84-96; notes 76-84 (Rajdhani ≥ 70 = 20 px caps; checks38 flags under); job-card subs
  ≥ 84 (a card shrinks a long line to fit: make it wider or split the line); tag rows ≥ 80; Courier Prime ≥ 76.
- **Photos**: P01 used (1D). If one is added: `engine.Print(..., pin=False, sfx=False)` with the credit line above or below it
  (`kit.Txt`, 76-80), a .json credit file in `assets/photos/` (same format), `tools/film_photo.py`, never a person as the
  subject, plates blurred.
- **Sound** (stage 4): items cue their own sounds (`TrayYard` "tick" (lit), `CoveredCar` "pop" (lit) / "slide" (uncovered),
  `ShareRack` "slide", `JobCard` / `Tag` / `Ping` / `NumeralLit` "pop", `Rule(sfx=True)` / `Bracket` / `RecSheet` "pencil",
  `PayoffPlate` / `Flash` / ch01's `_Stamp` "stamp"). Good fits for this world: a quiet factory hall (a far-off conveyor hum,
  the belt's slats clicking softly, a pneumatic hiss far away), a tag set swinging, a clipboard clip, a rubber stamp; no
  cash-register ding, no siren.
- **The end screen**: `meta.json` `end_screen` {start = L(95) - 0.4, end = start + 16.0}; the placeholder finale already
  parks the whole hall 6-54 % across, above the captions (the right 40 % is the hall's dark surround). Keep the courier and any
  frame-fixed overlay (`ctx.disclaimer`, hidden so far) out of the right 40 % then.

- **From stage 2 (for stages 3-4)**:
  - **Facts**: add a STAGE-3 block the same way: copy `insert_block38_s2.py` to `insert_block38_s3.py` with its own BEGIN / END
    markers and **STAGE2_MD5 = a7318d1631046b7e78733941bbc62867** as the protected base (facts.py after stage 2; the STAGE-2 block
    stays as it is); put the block ABOVE the "later stages" line (after the STAGE-2 block). Assert quotes and source dates
    against the research docstring with `_in_doc(...)` (defined in the STAGE-2 block). Names already bound: `S2_*`, `S3_*`,
    `SRC_ACI09`, `SRC_ACI13`, `SRC_ACIGST`, `SRC_WARDS`, `_DOC`, `_in_doc`.
  - **hero / typed**: copy `heroes38_s2.py` (lines 48-74 for stage 3); do not copy a quote into `typed` (make_beats flags a
    typed phrase of 3+ words that is also in the line's text): describe it ("[his words, ...]").
  - **Rule 5 bites often**: the brief's own payoff wordings repeated the voice in II-III (see "Unsure (stage 2)"). Check every
    label against its line with `rule438.py` early. Quotes go on `QuoteCard`s (typed, RECREATION) = the accepted exception.
  - **Items to reuse**: `QuoteCard` (Bhargava's 93 % words in 4A; Raman's line in 6B), `Crate` + `RubberStamp` (kits from Japan
    in 4A), `PourYard` (things arriving off the belt), `Stanchions`, `Barrier`, `CalendarRow`, `ClipYard`, `RollCar`, `SeatCar`.
    The belt-riders (`RollCar`, `Crate`, `PourYard.flight`) draw at z 97 so they come up out of the caption band.
  - **Callbacks used**: 1C's question A is answered (3C's new covered car A, uncovered and ringed); B (5F) and C (6B) remain.
    1E's 2.5 dashed trays were filled in 3D (token 70, 1E's geometry). 1F's share rack (V) and 1A's yard (VI, finale) remain.
  - **Pushed-in frames**: a push-in passes checks38 only if every text is wholly inside the pushed frame (5 % / 7 % margins, above
    its 74 % line) or wholly outside it (or below its 80 % line). 2D (zoom 1.50) and 3A (zoom 1.60) show how: the right column
    starts beyond the pushed frame's right edge; texts low in the station sit under the pushed frame's 80 % line.

- **From stage 3 (for stage 4)**:
  - **Facts**: add a STAGE-4 block the same way: copy `insert_block38_s3.py` to `insert_block38_s4.py` with its own BEGIN / END
    markers and **STAGE3_MD5 = 7dfd536833177b4f0b1b943684269d5e** as the protected base; put the block ABOVE the "later stages"
    line (after the STAGE-3 block). Names already bound: `S2_*`, `S3_*`, `S4_*`, `S5_*`, `SRC_ACI09`, `SRC_ACI13`, `SRC_ACIGST`,
    `SRC_WARDS`, `SRC_WARDS01`, `SRC_SMC02`, `SRC_SMCHIST`, `SRC_ES0203`, `SRC_ES0304`, `SRC_BT06`, `SRC_UNI07`, `SRC_WARDS07`,
    `_DOC`, `_in_doc`.
  - **hero / typed**: copy `heroes38_s3.py` (lines 75-96 for stage 4); quotes described, not copied.
  - **Callbacks used**: question B is answered (5F's new covered car B, uncovered and ringed); **C (6B) remains**. 1F's share rack
    came back in V (`StepRack`, 5A / 5C / 5F). **1A's yard (VI, finale) remains.** 4F / 5B's vertical `ShareGauge` (market-share
    dots, Ward's passenger cars) could hold VI's later measures only as separately labelled dots (or leave them off: the research
    says never join them).
  - **Items to reuse**: `StepRack` (any stepped figure: the label shows each step's own figure and year at once), `ShareGauge`
    (labelled, unjoined dots), `NamePlate` (a plate re-stencilled: e.g. a model name), `Bundles` (things leaving a tray),
    `Container` (exports in VI: 4,47,774 in FY2025-26 if shown), `KitCrate`, `Envelope`, `Certificate` (a RECREATION; source
    words only), `CoinTray`, `PegBoard`, `PinField` (ILLUSTRATION, not a map), `FeederLanes`.
  - **The 4C and 5C push-ins** show the pattern again: aim the pushed frame so the heading lies wholly above it and the right
    column wholly beyond it; put a source line for the hero figure INSIDE the pushed frame; hide every label carrying a figure
    until its word (`kit.Txt` with `t_in` at the word; a dim `LitTxt` / ghost `Stencil` is readable at 1080p).
  - **Rule 5 again**: the brief's wordings for IV-V typed the voice twice (line 56's MORE THAN $20 BILLION A YEAR, line 64's
    LOW COST OF OWNERSHIP · ACCESS TO DEALERS): make_beats catches a typed phrase equal to the line's `text` (with digits) that
    rule438 (digits dropped) misses: run both.

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six stations over a TO BUILD line), so the film always builds. Copy the shape
of `chapters/ch01.py` (one block per station, A ... F, each ending with its camera keys (`hold()`)). `ctx.Land(...)` RETURNS
a Num; wrap it in `add(...)`.

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) - 0.3, E(last) + 0.4]`. Items may appear up to 0.8 s
   before `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there.** First key at
   `L(first) + 0.35 .. 0.55`, last key at `E(last) - 0.15`. Chapter 6 ends on its last station at `E(94) - 0.15`; the finale
   owns everything after.
2. **Own stations only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1830`, `y - 800 ..
   y + 780`. Do not draw on the J / U plates. End the chapter with a firebrick `Arrow` out of station F in `ctx.along(n)` and
   a `Veil(ctx.board, ..., strength=0.30)`.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when facts.py asserts it: add the assert in a NEW block at the END of facts.py, above the "later stages"
   line; scan for names already bound first). **A fact lands at once**; never a rolling number.
4. **Honesty labels and CARE rules** above. Recreations go in `photos.json` `recreations` (R5, R6 ...).
5. **Show a phrase one way** (`rule438.py PROJECT first last`; `make_beats.py`).
6. **One accent: FIREBRICK** (`FIRE` type on the floor, `FIRE_LT` fills, `FIRE_DK` type on cards). `FINK` stencil ink, `FMUTE`
   notes, `GHOST` unlit, `INK` / `MUTE` on cards.
7. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New
   reusable items go at the END of `items.py` (add a line to its docstring).

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`) |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once (font fig by default; returns the Num: add it) |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.ulabel(ch)` its U plate, `ctx.jlabel(ch)` its J plate, `ctx.along(ch)` the direction, `ctx.row_y(ch)`, `ctx.belt_y(ch)`, `ctx.bend_x(ch)` |
| `ctx.frame(t, x, y, w=3660, h=1580, zoom=None, rot=0, strength=0.22, radius=None, light=None)` | camera + light key framing a block (its centre 42 % down); returns the zoom; ch01 uses zoom 0.9105 |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down |
| `ctx.head(text, x, y, t, size=118)`, `ctx.note(text, x, y, t, size=84)` | a stencilled heading; a small note (condb) |
| `ctx.loops` | 1C's three `CoveredCar`s (A, B, C) |
| `ctx.hops` | append `(t, x, y, rot)` to place the courier yourself inside your chapter |
| `ctx.F`, `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.FINK`, `ctx.FMUTE`, `ctx.FIRE`, `ctx.FIRE_DK`, `ctx.FIRE_LT`, `ctx.GHOST`, `ctx.CARD`, `ctx.JADE`, `ctx.OCHRE`, `ctx.TOKEN` | facts and colours (more in items.py) |
| `ctx.board`, `ctx.band`, `ctx.disclaimer`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.HallBoard`; `Veil(ctx.board, x0, y0, x1, y1, t, strength=)`; `ctx.board.stop_t` stops the belt), the caption mask, the hidden honesty line, the payoffs (`PayoffPlate`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(94) + 0.1`) |

Items (items.py docstring): `HallBoard`, `SunBands`, `concrete_tex`, `worn_tex`, `draw_car`, `draw_token`, `Courier`, `CarTop`,
`CoveredCar` (+ `uncover_t`), `TrayYard` (`lit`, `dashed`, `glow`, `tray_xy(i)`, `span()`), `draw_clip_card`, `JobCard`,
`Stencil`, `LitTxt`, `Tag`, `ShareRack` (horizontal; `keys`, `marks`, `ghost`, `x_of(pct)`), `RecSheet`, `Disclaimer`; from
L037: `Rule`, `Arrow`, `Bracket`, `Ring`, `Ping`, `wrap_words`, `BoardBand`, `Veil`, `Flash`, `PayoffPlate`, `NumeralLit`,
`type_fade`; in ch01: `_Stamp`; from stage 2: `SeatCar`, `DashCar`, `EngineCrate`, `Chassis`, `DateStrip`, `Stanchions`,
`CalendarRow`, `PourYard`, `Barrier`, `QueueCars`, `Crate`, `RubberStamp` (= `_Stamp` generalised), `QuoteCard`, `RollCar`,
`ClipYard`; from stage 3: `KitCrate`, `FeederLanes`, `PegBoard`, `CoinTray`, `Container`, `PinField`, `ShareGauge`, `StepRack`,
`Envelope`, `Certificate`, `Bundles`, `NamePlate`.

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L038_maruti_800/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L038_maruti_800/probe_ch.py 2 --extra 120.5,130    # add in-between moments
python3 films/L038_maruti_800/probe_ch.py 0 --times 101,102.5 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L038_maruti_800/probe_ch.py 7                      # the finale (lines 95-96 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L038_maruti_800 --t0 T0 --t1 T1 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
python3 /tmp/claude-0/s/304593061043/scratchpad/L038/tools/checks38.py films/L038_maruti_800 T0 T1 0.25   # layout checks
python3 /tmp/claude-0/s/304593061043/scratchpad/L038/tools/rule438.py films/L038_maruti_800 FIRST LAST   # rule 5
python3 /tmp/claude-0/s/304593061043/scratchpad/L038/tools/strips.py films/L038_maruti_800 OUT.jpg t0:t1:6 ...
python3 /tmp/claude-0/s/304593061043/scratchpad/L038/tools/sheet38.py films/L038_maruti_800 OUT.jpg t1,t2,... 2   # 1080p sheet
python3 /tmp/claude-0/s/304593061043/scratchpad/L038/tools/frames.py out/draft_ch02.mp4 OUT.jpg t1,t2,... 5 "labels|..."
```
A probe sheet takes about 10-20 s; checks38 over a 96 s chapter about 30 s; the 720p draft of 97 s about 6 min on 3 workers
(it writes a large file: about 150 MB; delete old drafts if disk runs low, keep 8 GB free). `L038_PROJECT=<dir>` makes
probe_ch.py probe a scratch copy (`make_est38.py` builds one with symlinks to the film's code).

## Helper scripts

Scratch: `/tmp/claude-0/s/304593061043/scratchpad/L038/tools/`; durable copy with a README: `tools/long_film/L038/` (copy it back
to the scratchpad if the scratchpad is gone: `*.py` -> `scratchpad/L038/tools`, `facts/` -> `scratchpad/L038/facts`,
`names.txt` / `script_voiced.json` / `script_frozen.json` / `voice_hash.txt` -> `scratchpad/L038/`). Stage 1 wrote:
`make_script38.py` (text / spoken / gap: do NOT re-run), `heroes38.py` (hero / typed / fact_notes; asserts the voice fields
against `script_voiced.json`), `assemble_facts38.py` (built facts.py: do NOT re-run once a later block exists),
`make_meta38.py` (meta.json + the description measured as upload.py builds it), `set_tail38.py`, `chtable38.py`,
`make_est38.py`, `name_test38.py` (+ `names.txt`), `checks38.py` + `checks_lib.py` (L038 cap heights), `rule438.py`,
`splice38.py` (re-voice ONE line and splice it in; ALWAYS pass `REQUIRE=<word>`), `medium_check.py`, `sheet38.py`,
`still38.py`, `strips.py`, `frames.py`; generic copies from L035-L037: `line_retest35.py`, `merge_vc.py`, `word_mask35.py`,
`landcheck35.py`, `times35.py`. Later stages: copy L037's `insert_block37_s2.py` pattern (`insert_block38_sN.py` with this
stage's facts.py as the protected base: take its md5 first) and `heroes37_s2.py` (`heroes38_sN.py`). Stage 2 wrote
`insert_block38_s2.py` (+ `facts/stage2_block.py`) and `heroes38_s2.py` (both in the scratchpad and in `tools/long_film/L038/`,
README updated): copy them for stage 3. Stage 3 wrote `insert_block38_s3.py` (+ `facts/stage3_block.py`) and `heroes38_s3.py`
(both in the scratchpad and in `tools/long_film/L038/`, README updated): copy them for stage 4.

## Known quirks and traps

- Fonts: `stencil` / `fig` Big Shoulders Stencil Display (caps 0.80; ₹ ≈ → ⅓ ½ present), `cond` / `condb` / `label` Rajdhani
  (caps 0.643; ₹ ≈ × · – present; NO ½ ⅓ →: write 2.5 or use the stencil face), `mono` Courier Prime (NO ₹: typed pages say
  "Rs."), `hand` Kalam (₹). Arrows: `items.Arrow`.
- The light look: `Txt` shadows are off (kit style "studio", overridden in scene.py); dark ink on the concrete; firebrick for
  the accent. `Veil` redraws the floor (not a dark shade).
- `JobCard(x, y, ...)`: (x, y) is the card's LEFT-CENTRE; the clipboard's clip sticks up 74 px above the card: leave room
  above a card (stacked cards overlapped in 1F until spaced).
- `Tag`: rows after the first are hidden until `lit_t`; the tag's height must hold its rows (h - 140 ≥ 1.25 x the sum of the row
  sizes) or the text overflows.
- `TrayYard`: `n` may be fractional (the last tray holds whole rows of shapes from the top); `ghost=False` hides unlit trays;
  two yards can overlay (1D: a 40-ghost tray under a 35/40 lit one).
- `HallBoard` caches a far view below zoom 0.09 (the slats stop drawing at far zoom); the bay codes sit at each bay's bottom
  left, just under the 74 % line (decoration).
- `Courier` is drawn over the caption mask (z 96); its keys come from the camera keys (+ 0.25 s, x + 1,950 in the travel
  direction), so a chapter that adds odd camera moves moves the courier too: use `ctx.hops` to pin it.
- A render worker re-loads scene.py, the chapters, items.py and facts.py for every chunk: never leave a half-written file in
  the film folder while a render runs.
- make_beats' chronology lint reads ANY 4-digit 1000-2099 number in `text` as a year.
- `nohup setsid CMD &` prints "Done" at once (setsid forks): check with `pgrep -fa`.
- (stage 2) `JobCard` does not grow with its text: its height must hold title x 0.68 + the subs x 1.28 + about 35 px a side,
  or the title pokes above the face and the clip covers it / the last sub falls below the card. The clip reaches 100 px above
  the face (the board 74). A long sub shrinks to fit the width (checks38 then flags SMALL): widen the card or shorten it.
- (stage 2) A `TrayYard(ghost=False)` laid over a ghost / dashed tray still draws its dark steel tray before it lights: give it
  `t_in` at the fill (3B, 3D). A `Stencil(ghost=True)` is readable at 1080p: use it only for labels WITHOUT figures.
- (stage 2) `kit.Timing.W` finds a SUBSTRING: W(35, "one") is "one lakh" (no earlier "one"); check new words the same way.
- (stage 2) A 720p draft of about 55 s took about 3.5 min on 3 workers; render.py leaves `out/chunks/` behind: delete it.
- (stage 3) `ShareRack` eases between keys over the whole gap between them (a slow slide that passes wrong values in its label):
  use `StepRack` (keys [(t, pct, year)]) for a stake that steps. A rotated drawing must rotate about its own centre
  (translate, rotate, translate back), or it swings about the world origin (4A's lid did).
- (stage 3) checks38 counts a `kit.Txt` / `Stencil` / `LitTxt` from its `t_in` even while it is unlit or ghosted: give a label
  that appears later its `t_in` at its word, or it OVERs whatever sits there before (5E's GOVERNMENT EXITS over the plate).
- (stage 3) A 720p draft of 59 s took 3.2 min, of 74 s 4.1 min (3 workers).

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the voice
      (built, checked with small.en and medium.en on all 96 lines, line 51 re-voiced, FROZEN), meta.json (description 2,068 /
      3,213 bytes), photos.json (P01) + credits.md (draft), LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py), chapter
      1 built, probed, checked (checks38 0 findings, rule438 only the hook), stripped, 720p draft with its frames sheet;
      helper scripts in `tools/long_film/L038/`.
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and
      `fonts/` with the film (the owner's job: this stage does not commit or push).
- [x] Stage 2: chapters II-III (`ch02.py`, `ch03.py`; lines 23-47): the car sized to the need, the first delivery and the price
      in years of income; the queue (120 shapes vs 20 / 40), OPEN QUESTION A answered (3C: a NEW covered car uncovered), the
      waiting lists, 1987 Hungary; hero / typed of 23-47 (`heroes38_s2.py`, make_beats 0 warnings); the STAGE-2 facts block;
      contact sheets, strips, 720p drafts with frame sheets; checks38 0 findings (0-205 s); rule438 only accepted exceptions.
- [x] Stage 3: chapters IV-V (`ch04.py`, `ch05.py`; lines 48-74): kits to suppliers (crates, feeder lanes, pegboards, the
      91-of-100 coin tray, exports, service, the 83 % dot), the share rack stepping 26 -> 40 -> 50 -> 54.2 -> 58.53 % with each
      year, the dispute, the rights issue and premium, the public offer, the government's exit, the new name, OPEN QUESTION B
      answered (5F); hero / typed of 48-74 (`heroes38_s3.py`, make_beats 0 warnings); the STAGE-3 facts block; contact sheets,
      strips, 720p drafts with frame sheets; checks38 0 findings (0-330 s); rule438 only accepted exceptions (1-74).
- [x] Stage 4: chapter VI (`ch06.py`, lines 75-94: 2010 and the Alto, 13 cities; the last 800 (the courier firebrick, the line
      winds down and stops); the whole run on 1A's scale; OPEN QUESTION C answered (6C); today, dated; the market value once;
      lessons and limits), the finale (`chapters/finale.py`: the lift-off, the glows, the closing rows; the right 40 % empty from
      425.764 s, measured), continuity, sound and score, the full 1080p render with captions and its review, the thumbnail
      (`thumb_t` 135.5, looked at), `credits.md`, the pipeline files (`tools/film_spec.py`).
- [ ] The owner: listen once, commit, upload / schedule (Mon 1 Feb 2027, 23:30 IST = 2027-02-01T18:00:00Z); add THE LINE to
      `pipeline/briefs/looks_used.txt`.
