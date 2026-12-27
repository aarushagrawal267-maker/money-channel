# L030_upi: build state (read this first, then LAYOUT.md)

Long cinematic film, 1920x1080, **7:50.2 (470.198 s)**, 102 lines, 1,223 spoken words, 6 takes. "How India's UPI Works: 800
Million Payments a Day". Airs **Wed 13 Jan 2027, 23:30 IST**. A NEW topic (planned as L007_upi, never made), pillar
`business`, currency INR, India first. Facts ONLY from the verified research of 27 Dec 2026
(`pipeline/specs/L030_upi_research.py`, `pipeline/specs/L030_upi_sources.md`): no new research. Related films (their looks
are NOT reused; the long film goes deeper and covers "who pays" only briefly): `103_upi_free` (Short: "India's UPI Is
Free. So Who Pays for It?"), `139_jio_100m_170_days` (Jio), `151_sensex_100_to_80000` (flower-market stall). Built in 4
stages by separate agents.

**STATE: STAGE 3 DONE (27 Dec 2026).** Stage 1: facts, script (lint clean), the voice (Chatterbox, built, checked with
Whisper small.en and medium.en, **FINAL, frozen**), metadata, photos, LAYOUT.md, the scaffold (scene.py, items.py,
probe_ch.py) and chapter 1. Stage 2: chapters 2 and 3. **Stage 3: chapters 4 and 5 built to the same standard**
(`chapters/ch04.py`, `ch05.py`; see "What chapters 4 and 5 contain"), probed, stripped (incl. the turns 3->4, 4->5, 5->6),
checked, 720p drafts. Chapter 6 and the finale are placeholders (the film builds and probes end to end). Nothing is
uploaded, scheduled, committed or pushed (stages 2-3 left git alone: their new and changed files are listed under
"Done (stage 2)" / "Done (stage 3)").
Still to do by the owner: commit the voice (`audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`,
`audio/words.json`, `audio/voice_check*.json`) and `fonts/` (Chatterbox is not deterministic across machines).

**RE-CHECK BEFORE THE FINAL RENDER AND BEFORE UPLOAD (the owner's coordinator):** two facts can change before 13 Jan 2027.
Their current status is ON SCREEN and in the description ONLY, from three constants in `facts.py` (FILM BLOCK, section 0):
`FEE_STATUS = "ON HOLD"` (the 0.4% fee on shop payments above ₹2,000, announced 15 Sep 2026, put on hold 13 Oct 2026),
`CAP_STATUS = "DEADLINE 31 DEC 2026 · A FURTHER EXTENSION BEING WEIGHED"` (the 30% cap on any one app) and
`STATUS_AS_OF = "27 DEC 2026"`. If either changes: edit those constants only, re-run `python3 films/L030_upi/facts.py`, re-run
`scratchpad/L030/tools/make_meta30.py` (or edit the description's "Status as of" line by hand) and re-render the positions
that show `F.FEE_STATUS_S` (5E) / `F.CAP_STATUS_S` (6C). The voice never says what happens next ("In September 2026, NPCI
announced a small fee on bigger shop payments, paid by the shop ... Then, in October, it was put on hold." / "A 30% cap on
any one app has been on the books for years. Its deadline has been pushed back more than once."), so it never needs re-voicing.
Also time-sensitive (research TIME_SENSITIVE): November 2026 is the latest month (December data arrive about 1 Jan 2027: the
film keeps "November 2026" on screen; do not add December without re-voicing); 11 countries (PIB, 24 Aug 2026).

Models for structure: `films/L029_debt_payoff/`, `films/L028_nike/`, `films/L027_mcdonalds/` (the same 4-stage plan, the same
`ctx` pattern, turns and end-screen method). This film must NOT look like them: it is **THE EXCHANGE: a 1970s
telephone-exchange switchboard seen face-on under one lamp: a long cabinet of oiled TEAK on a dark distempered wall; its
face black BAKELITE filled with JACK FIELDS (an opal lamp cap over every brass-ringed jack, ivory designation strips with
grey writing), generic exchange hardware between the stations (hanging patch cords with brass plugs, lever keys, an
operator's rotary dial, a bell, call meters, card holders, a fuse panel); the stations are POSITIONS (satin black Bakelite
faces in chrome rims), one ROW of six per chapter (odd rows left -> right, even rows right -> left); the path is THE TRUNK
LINE, a chrome rail with a row of lamp caps under every row that LIGHT GREEN behind the camera, a lead lamp running ahead;
ivory enamel SIGNS at the row ends (J: numeral repainted green; U: the payoff under a black DROP SHUTTER that falls); the
whole board's lamps flicker with the story (`ctx.glow_keys`: a blaze today, nearly dark "ten years ago", rising with the
curve); ivory type on black; ONE accent, GREEN (a lit lamp = a payment that went through; the key figure)**. The unit:
**ONE LAMP = one stated unit**, said on every position that counts with lamps (lamps compared side by side share one pitch:
one scale). Type: Teko SemiBold (has ₹) + IBM Plex Mono. See LAYOUT.md.

## Done (stage 1, 27 Dec 2026)

- `facts.py`: a header (the honesty notes and the time-sensitive rule), the research file's docstring VERBATIM (every source
  tag [PIB26] [PIB25] [PIB25T] [RBI-PSI] [RBI-ATM16] [RBI-CP16] [RBI-AR17] [RBI-PP19] [RBI-PSR25] [RBI-PSR26] [RBI-NEFT]
  [NPCI-M] [NPCI-APP] [NPCI-MS] [EARLY] [AIR-10Y] [NPCI16] [MoF26] [MIB21] [AIR-USERS] [LS-FRAUD] [NPCI-MDR] [NPCI-CAP]
  [NPCI-PPI] [BUD26] [SCF26] [PCI26] [ACI23] [ACI24] [IMF25] [IMFFD] [IMF23] [RIL16] [MAS23] [KT26] [OUT25] [CBDT]), then
  **lines 185-598 of `pipeline/specs/L030_upi_research.py` copied VERBATIM between the ==== markers: THE MODEL BLOCK**
  (constants with their source comments, MONTHLY, ANNUAL, the derived values, every assert, TITLE_IDEA, TIME_SENSITIVE,
  LEFT_OUT, STORY; checked equal line by line). Below it the stage-1 FILM BLOCK (all asserted): section 0 the STATUS
  constants (`FEE_STATUS`, `CAP_STATUS`, `STATUS_AS_OF`, `FEE_STATUS_S`, `CAP_STATUS_S`, `CAP_DEADLINES` 2022 -> 2024 -> 2026:
  "pushed back more than once" asserted); formatters `IN` (Indian grouping 1,03,764), `CR`, `LK`, `RS_CR`, `RS_LC`, `PCTS`;
  the units (`LAMP_QR` 1 lakh, `LAMP_MONTH` 10 crore a month, `LAMP_RS` ₹100 crore; `QR_GRID` 115 x 77 = 8,855;
  `CURVE_LAMPS` from the real months; `COST_LAMPS` 200 vs `SUPPORT_LAMPS` 20); dated source labels (`SRC_*`, `REPORTED`,
  `RECREATION`, `NOT_ADVICE`, `NOT_AFFILIATED`, `DISCLAIMER`); every on-screen string of ch1 (`PER_SEC_S` 9,500 (9,537, the
  average), `METER_RATE`, `SHARE_S` 87% (Sep 2026), `FREE_S` ₹0, `POS_S` 13.9 LAKH, `QR_S` 88.6 CRORE, `RATIO_S` ×639,
  `ATM_S` 87% / `POSUSE_S` 13% (807 vs 117 crore), `CARD_IN_S` 6.7 / `CARD_CN_S` 14.4, `IMPS_S` 22 CRORE, `IMPS_HOURS_S`
  ≈ 6.4 HOURS, `NPCI_SUB`, `NPCI_NOTE`); chapters 2-6: the voice's figures asserted now so later stages only lay them out
  (`VPA_EXAMPLE`, `PILOT_S`, `PUBLIC_S`, `FIRST_MONTH_S` ≈ 90,000, `JIO_DAYS` 11, `SBN_S` ≈ 86%, `POS_NOV16_S` 15.9 LAKH,
  `EARLY_S` (≈ 3 / 20 / 42 LAKH), `DATA_FALL_S` 90%, `OLD_MDR_S` 0.3%, `DEBIT_MDR_S` 0.9%, `MILESTONES`, `RECORD_S`,
  `NOV_VOL_S`, `NOV_VAL_S`, `PER_DAY_S`, `FY_MULT_S` OVER 13,000×, `FY_VAL_MULT_S` OVER 4,000×, `USERS_S`, `AVG_FY17_S`
  ≈ ₹3,900, `AVG_NOV_S` ≈ ₹1,260, `UNDER500_S`, `VALUE_SHARE_S` 9.7%, `ACI_S`, `COST_S`, `COST_DAY_S` ≈ ₹55 CRORE A DAY,
  `PAID_S`, `UPTIME_SHARE` / `UPTIME_MIN`, `SUPPORT_S` ₹2,000 CRORE, `PPI_S` 1.1%, `MDR_S` 0.4%, `MDR_CAP_S` ₹300,
  `TOP2_S` 77%, `OUTAGE_DAYS` 17, `FRAUD_CASES_S`, `FRAUD_RS_S`, `FRAUD_PER_LAKH_S` ≈ ₹4 PER ₹1 LAKH PAID, `YOY_S` +21%);
  `CHAPTERS` (the J signs), `PAYOFF` (the U signs), `LEGEND`. `python3 films/L030_upi/facts.py` re-runs every assert.
- `script.json`: 102 lines in 6 takes (= the 6 chapters; lines 101-102 are the finale, inside take 6), `text` / `spoken` /
  `hero` / `typed` / `gap_after`, and 31 `fact_notes` (the no-new-research statement, the honesty notes, the time-sensitive
  rule, a source note per line group with tag, date and URL, the arithmetic, the pronunciation test, the chronology). Lint:
  **0 warnings**; `beats.md` is timed (7:53.1). Generated by `scratchpad/L030/make_script.py` (text / spoken / gap; do NOT
  re-run), hero / typed by `scratchpad/L030/tools/heroes30.py` (asserts text / spoken / gap unchanged; lines 1-17 = what
  chapter 1 builds, 18-102 = stage 1's plan), fact_notes by `tools/notes30.py`.
  Story (only forward after the hook; years that would step back stay on screen only): THE HOOK (1-9: about 9,500 payments
  a second, on average; nearly nine in ten digital payments on one system; free for the person paying; 13.9 lakh card
  machines in March 2016 vs 88.6 crore UPI QR codes in September 2026, more than 600 for each; how, in ten years? how it
  works, why it took off, where it can crack; "And if it's free, who pays the bill?" = open loop A, paid off in V) · I A
  CASH COUNTRY (10-17: ten years ago; 87% of debit-card uses were ATM withdrawals in 2015-16; card transactions per person
  6.7 vs China 14.4; NEFT in batches in banking hours; IMPS 22 crore transfers that year = 6.4 hours of UPI today; NPCI, a
  not-for-profit set up in December 2008; "Its next idea would connect every app to every bank. At first, it was barely a
  trickle.") · II ONE ADDRESS FOR EVERY BANK (18-35: name@bank; any app to any address at any bank; push / request;
  interoperability (IMF); money stays in the bank; one app, several accounts; phone + PIN; QR; built on IMPS; India Stack;
  Aadhaar face check; pilot 11 Apr 2016 with 21 banks; public 25 Aug 2016; about 90,000 payments the first month (reported);
  Jio 11 days later; data cost −90% (IMF); "Then came 8 November 2016.") · III THE SHOCK AND THE SPARK (36-48: nearly 86% of
  the cash withdrawn (RBI); demonetisation named plainly; 15.9 lakh card machines that month; the IMF on the shock; users chose
  the interoperable UPI; about 3 lakh -> 20 lakh -> 42 lakh (reported); BHIM; cheap data, a phone, one address; zero shop fee
  by law from January 2020 (it had been up to 0.3% on UPI, 0.9% on debit cards); "So how fast can a free thing grow?") · IV
  THE CURVE (49-67: 1 billion a month about three years in; 5 billion Mar 2022; ACI 46% (2022); PayNow Feb 2023; 10 billion
  Aug 2023, ACI 49% (2023); 20 billion Aug 2025, nearly double in two years; record over 25 billion Oct 2026 (reported); Nov
  2026 24.72 billion, over ₹31 lakh crore; more than 800 million a day; more than 13,000x yearly volume, 4,000x value; banks 21
  -> 741; about 55 crore users signed up, about 40 payments a month each; average ₹3,900 -> ₹1,260; 86% of shop payments under
  ₹500 (the kirana store, the vegetable cart, the tea stall); under a tenth by value (RTGS); 11 countries; "So who pays the
  bill?") · V WHO PAYS FOR FREE (68-82: about ₹20,000 crore a year (industry estimate cited by NPCI), about ₹55 crore a day;
  incentive payouts more than doubled in two years (reported; ₹1,389 -> ₹3,631 crore on screen); a tenth of a recent scheme tied to 99.5% uptime; ₹2,000 crore for
  2026-27, about a tenth; the rest on banks and payment companies; wallets up to 1.1%, not paid by customers; the September
  2026 fee announcement and its October hold (status on screen only); payments up to ₹2,000, over 95%, never part of it;
  "money isn't the only crack") · VI WHERE IT CAN CRACK (83-100: outages, three in under three weeks, NPCI's words; fraud
  17.25 lakh cases, about ₹1,300 crore, about ₹4 per ₹1 lakh, real for every victim, the safeguards; concentration: two apps
  about 77% (reported), the 30% cap on the books for years, pushed back more than once (status on screen only); growth
  cooling, +21%; three lessons: free is never costless, small payments add up, instant cuts both ways: check the name before
  the PIN, no PIN to receive) · FINALE (101-102: "Ten years ago, a country of cash. Now, about 9,500 payments a second. Free to
  use. Never free to run.").
  Cut from the researcher's STORY: the "per person" figure for all Indians (no population source), the 1.1% PPI category
  rates and the 15 bps loading fee (description only: not used), the outage root causes, Malaysia / Uzbekistan agreements,
  dollar conversions, the "UPI Vyapaar Saksham Scheme", the 49%-"by the IMF" attribution. Added from the research: the uptime
  condition of the incentive [PIB25], Jio's 11 days [RIL16], push / pull [IMF25].
- Voice: **Chatterbox** (`films/_kit/voice.json`: exaggeration 0.5, cfg 0.5, temperature 0.7), lead 0.4 s, tail **8.158 s**
  (`meta.json`; set by `scratchpad/L030/tools/set_tail30.py` so the end screen is exactly the last 16.0 s from `L(101) − 0.4`
  = 454.198 s), one take per chapter (each line voiced on its own, seed 1000 x id + attempt, joined with 0.65 s pauses, as
  `tools/chatterbox_film.py` does), chapter pauses **2.8 s** (`gap_after` of lines 17, 35, 48, 67, 82: the turn), line 100's
  `gap_after` **3.6 s** (the finale's lift-off), breathing gaps 0.6-1.1 s. Speech ≈ 363 s + pauses, lead and tail; total
  **470.20 s (7:50.2)**, 1,223 spoken words (a little under the brief's 1,250-1,450: the voice reads about 3.4 words a
  second, and the length sits inside the 7-9 minute target).
  How it was built (all logged): take 1 by `tools/film_build.sh films/L030_upi voice` (`audio/chatterbox.log`, a copy in
  `scratchpad/L030/chatterbox_part1.log`). That build was stopped after take 1 because every line with a spelled acronym
  (U-P-I, N-P-C-I ...) was being regenerated four times (`chatterbox_film.py`'s check splits "U-P-I" into letters while Whisper
  writes "UPI", so a correct line never passed): takes 2-6 were voiced by `scratchpad/L030/cb30.py`, a copy of
  `tools/chatterbox_film.py` with ONE change, an acronym-aware check (the same model, voice.json, seeds and joining;
  `audio/chatterbox_part2.log`). `tools/` was not edited. Then `KEEP_TAKES=1 tools/film_build.sh films/L030_upi voice` (split,
  narration, fonts, assets, beats).
  Pronunciation test before the build (Chatterbox + small.en and medium.en, `scratchpad/L030/name_test.py`, phrases
  `names.txt` / `names2.txt`, logs `name_test.log` / `name_test2.log`): U-P-I, N-P-C-I, R-B-I, I-M-P-S, N-E-F-T, R-T-G-S,
  M-D-R, I-M-F, Q-R (hyphenated in `spoken`, heard as the acronyms), lakh, crore, India Stack, demonetisation, Jio, PayNow,
  Aadhaar, kirana, PhonePe ("Phone-Pay"), RuPay ("Roo-pay"), BHIM ("Bheem"; the plain spelling was heard "BHI-HAM") all heard
  acceptably; "U-P-I PIN" was heard "upipipi" (the line says "your PIN"), "N-P-C-I watches" was heard "NPC iWatch" (the line
  ends "... fraud monitoring by N-P-C-I"), "A-T-Ms" was heard "ATNs" ("ATMs" unhyphenated is right).
  Checks after the build: small.en (`audio/voice_check.json`, all 102 lines: takes 2-6 from cb30's own check, take 1 from the
  first build's log with the heard text re-transcribed from its line clips by `scratchpad/L030/tools/merge_vc.py`) and
  **medium.en, beam 5** (`audio/voice_check_medium.json`: lines 1-48 and every later line under 0.97, 57 lines;
  `scratchpad/L030/medium30.py`). Found and fixed: (1) the split cut line 19 in the wrong place (medium heard "... like an
  email. Something like name at bank." in line 18 and "A UPI ID." in line 19; `split_takes` flagged it): fixed with
  `audio/overrides.json` {"cut_before": {"19": 3.85}}; (2) "crore" heard as "core" by both models in line 61 ("fifty-five
  crore users") and line 72 ("fourteen hundred crore rupees ..."): takes 4 and 5 re-voiced with `scratchpad/L030/cb30b.py`
  (cb30 plus a rule that a line whose heard text has fewer "crore" than its spoken text fails), logs
  `audio/chatterbox_part3.log` / `_part4.log`: line 61 is now heard right; line 72 failed in every attempt and with three
  re-wordings (`scratchpad/L030/test72.py`, `test72.log`), so it was re-worded to "Reported payouts more than doubled in two
  years." (x2.61, asserted; the figures go on screen) and re-voiced ALONE, spliced into the take between its 0.65 s pauses
  (`scratchpad/L030/splice72.py`, `splice72.log`: both models heard it exactly). The first takes 4-5 are in
  `scratchpad/L030/takes_v1/`. Final: medium.en lines under 0.95 are only spelling or acronym forms (5 "UPIQR", 15 / 52 / 83 "UP,
  I", 69 / 84 "NPC, I" / "And PC, I" for N-P-C-I, 16 "setup", 29 "Adhar", 37 "demonetization", 41 "U.P. I", 42 "Beam" for
  Bheem, 43 "lack" for lakh, 12 "and China", 30 / 35 ordinals); 46 "rupee debit cards" (small.en: "RuPay") is the one doubt
  (see Unsure). `split_takes` flags only line 96 (slow: "So, three lessons from U-P-I." with the spelled letters).
  **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice` (except with
  `KEEP_TAKES=1`, which only re-splits the same takes with `audio/overrides.json`):** every time in every chapter would move.
  (`hero` / `typed` may be edited; then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project
  films/L030_upi`.) md5 of the frozen files: `scratchpad/L030/voice_hash.txt`.
- `meta.json`: title **How India's UPI Works: 800 Million Payments a Day** (49 characters: the researcher's; searchable phrase
  first, the curiosity gap the film pays off; no clearly better one), description **2,311 bytes before photo credits and
  chapters** (summary with search phrases, notes on the figures: the average not a peak, what is "reported" and why, ACI not
  the IMF, the industry estimate, **"Status as of 27 Dec 2026"** built from `F.FEE_STATUS` / `F.CAP_STATUS` /
  `F.STATUS_AS_OF`, the recreations line, 9 short sources with dates, "For education only. Not financial advice. Not
  affiliated with NPCI or any app or bank.", 5 hashtags); as `pipeline/upload.py` `build_body` builds it with ALL 5
  registered photos and the 14 chapters: **3,894 bytes** (limit 5,000). Tags (16), localizations es / pt / hi / id / de / fr
  (titles 48-60 characters; Hindi in Devanagari with ₹ figures unchanged and 800 million as 80 करोड़), `sources` (10, with
  URLs where they fit), `disclaimer`, `status` (the three constants and the re-check note), a thumbnail block (the real
  thumbnail is the hook frame: `thumb_t` 13.13 proposed, 1A with everything lit), `pillar` **business**, `currency` INR,
  `airs`, YouTube chapters as `{"title", "line"}`: 9,500 payments a second (1) · A cash country: India before UPI (10) · NEFT,
  IMPS and NPCI (13) · The idea: one address for every bank (18) · The 2016 launch (30) · 8 November 2016 (36) · Zero fee for
  shops, from 2020 (45) · The curve: 1 to 25 billion a month (49) · Smaller payments, everywhere (62) · Who pays for free UPI?
  (68) · The 0.4% fee: announced, then on hold (78) · Outages and fraud (83) · Two apps, 77% of payments (91) · Three lessons
  (96) (0:00, 0:39, 0:53, 1:21, 2:09, 2:36, 3:14, 3:36, 4:35, 5:06, 5:48, 6:14, 6:51, 7:12; the shortest is 14 s);
  `end_screen` {start 454.198, end 470.198, after line 100} (16.0 s; lines 101-102 are spoken under it). Generator:
  `scratchpad/L030/tools/make_meta30.py` (re-run it after any status change: it also measures the description).
- `photos.json` + `assets/`: 5 credited photos, graded `natural`: P01 a card machine (JeepersMedia, CC BY 2.0; 1B), P02 a card
  at a terminal (rawpixel.com, CC0; spare), P03 an Indian grocery store's shelves (djanimal, CC BY 2.0; planned 4D), P04
  shopping on a phone (Robbert Noordzij, CC BY 2.0; planned 6E), **P05 an Indian vegetable market (shankar s., CC BY 2.0; NEW,
  fetched from Openverse on 27 Dec 2026, credit file `assets/photos/india_vegetable_market.json`; 1D)**. Openverse answered
  429 to most searches (UPI QR, Paytm QR, ATM queue 2016, market crowd: nothing fetched); a second candidate (a Pushkar street
  vendor, a child in frame) was fetched and removed. Recreations R0 (the exchange and everything on it), R0b (the lamp units,
  the call meter, the clocks, the generic switch). Unused photos drop out of the credits at stage 4. `credits.md` is a draft.
- `LAYOUT.md`: the look, the world, the accent, the unit, the geometry, the camera path and the turns, a position plan for
  chapters 2-6 (the curve as lamp columns from the real monthly values in IV; the bill on one ₹100-crore lamp scale in V; the
  status plates in V and VI), the finale and end screen, the photo table.
- `scene.py` (scaffold: the look, the board, the glow keys, the caption mask, the U sign payoffs (`DropMark` + `Flash`) and
  the J numerals (`LabelLit`), the turns, placeholders, the placeholder finale with the end-screen composition), `items.py`
  (this film's items; the docstring lists them), `probe_ch.py` (contact sheet per chapter; `L030_PROJECT=<dir>` probes a
  scratch copy), `fonts/` (Teko SemiBold cond, IBM Plex Mono mono, Homemade Apple hand, Liberation Serif; LICENSES.txt).
- **Chapter 1 complete**: `chapters/ch01.py`, lines 1-17. See below.

### What chapter 1 contains (`chapters/ch01.py`, row 1, travelled RIGHT, positions 1A..1F at x = 0 ... 27,000; read its docstring)

- A (lines 1-3), **frame 0**: UPI IN INDIA · NOVEMBER 2026 (header); **9,500** (600, ivory) / PAYMENTS EVERY SECOND / ON
  AVERAGE · NOVEMBER 2026 (green) / NPCI DATA, AS REPORTED · 1 DEC 2026; a **call meter** (Bakelite box, nine white-on-black
  drums) counting payments SINCE THIS FILM BEGAN, AT THAT RATE (`F.METER_RATE` × t: a clock; fast drums drawn crisp); right
  a dark 10 x 10 lamp square, ??%, the dim ₹0 row. All on screen at t = 0 (`fade_in` 0), the camera a little wide (zoom 0.80:
  the switchboard round the position blazing, glow 0.42) easing in to 0.885. On "one system" 87 lamps light from the bottom,
  87% lands on "U-P-I" (OF ALL DIGITAL / PAYMENTS, BY COUNT / RBI · SEPTEMBER 2026 / ONE LAMP = 1% OF THEM); ₹0 / FEE FOR
  CONSUMERS (PAYMENTS COUNCIL OF INDIA · 7 AUG 2026 / NPCI MDR FAQ · 15 SEP 2026) lights on "free". `meta.json` `thumb_t`
  13.13 (E(3) + 0.3: everything lit, the frame still) is proposed; stage 4 decides and LOOKS at the png.
- B (4-6) ONE LAMP = 1 LAKH · ONE SCALE: one field of 115 x 77 lamp caps (pitch 17); the camera pushes in (zoom 1.13) on its
  corner where the first 13.86 lamps light on "thirteen", ringed, an arrow from 13.9 LAKH / CARD MACHINES · MARCH 2016; P01 (a
  card machine) in a chrome bezel with its credit beside it; on "eighty-eight" the camera pulls back as the whole field sweeps
  on (1.3 s) and 88.6 CRORE (green) / QR CODES FOR UPI · SEPTEMBER 2026 lands; ×639 on an ivory plate in the middle of the lit
  field on "six hundred" / QR CODES FOR EACH 2016 CARD MACHINE; RBI: STATIC QR CODES ONLY · CARD MACHINES, MARCH 2016.
- C (7-9) IN THIS FILM: a rail of eleven year-lamps 2016 -> 2026 fills on "ten years" (A CASH COUNTRY / 9,500 A SECOND);
  five ivory designation strips (II THE IDEA · III THE SHOCK · IV THE CURVE · V THE BILL · VI THE CRACKS) whose lamps light as
  the voice names them ("works", "took", "crack", "bill"); THE BILL · CHAPTER V (a green tag) on "who" and the plate ₹ ?
  CRORE A YEAR on "bill" (**the open loop: chapter V must pay it off with ₹20,000 crore a year vs ₹2,000 crore, 1C's plate
  returning**); the camera holds through line 9's 1.1 s beat (last key E(9) + 0.3) so the loop is read before the glide.
- D (10-12) 2015-16 · DEBIT CARDS: on "Ten" the whole switchboard's lamps go nearly dark (glow 0.42 -> 0.012 over 1.2 s:
  "ten years ago"); P05 (an Indian vegetable market) in a bezel; ONE LAMP = 10 CRORE: 80.7 ivory lamps (807 crore ATM
  withdrawals) and 11.7 green lamps (117 crore shop payments) light on "nine", 87% / AT ATMS: 807 CRORE and 13% / AT SHOPS:
  117 CRORE land; INDIA 6.7 lamps on "six point", CHINA 14.4 on "fourteen" (one lamp = one; same row length: one scale);
  RBI BULLETIN · 10 JAN 2017 · YEAR 2015-16 and RBI · CONCEPT PAPER ON CARD ACCEPTANCE · 8 MAR 2016.
- E (13-15) BEFORE UPI · TWO RAILS BETWEEN BANKS: two 24-hour exchange clocks; NEFT's batch dots appear inside grey bank
  hours on "batches" (IN BATCHES · BEFORE 16 DEC 2019 / ILLUSTRATION · RBI, 6 DEC 2019: the times are a picture); IMPS 22
  CRORE lands on "twenty-two" (TRANSFERS, ALL OF 2015-16); an arrow to ONE UPI DAY, NOV 2026, whose green sector sweeps 6.4
  hours on "six and a half", ≈ 6.4 HOURS lands.
- F (16-17) THE BANKS' SHARED SWITCH: NPCI in a chrome ring (lit green on "N-P-C-I"), NON-PROFIT · SINCE DEC 2008 / SET UP BY
  BANKS, GUIDED BY THE RBI AND THE IBA / RBI · POLICY PAPER · 21 JAN 2019; five generic APP plugs left, six generic BANK jacks
  right; on "connect" patch cords run from the plugs into the switch, on "every bank" arrows run to the jacks and their lamps
  light; on "At first" the arrows and lamps go out, one faint lamp flickers (THE FIRST MONTHS: A TRICKLE); the green arrow out
  right along the trunk line. Last key `E(17) − 0.15`.
- Then scene.py's turn: U1's shutter falls at E(17) + 0.30 (I · A CASH COUNTRY / 2015-16: 87% OF DEBIT-CARD USES WERE AT
  ATMS / ALL THAT YEAR'S IMPS ≈ 6.4 HOURS OF UPI TODAY, the last line in green), held, the camera follows the trunk line round
  the corner down to J2 (II · ONE ADDRESS FOR EVERY BANK · 2016: THE IDEA), whose numeral is repainted green at L(18) − 0.30;
  chapter 2 lands on 2A (built in stage 2).
- Checked (final code, final timing): `out/contact_ch01.jpg` (frame 0 and a still per line), `out/strips_ch01.jpg` (A->B,
  the B push-in and pull-back, B->C, C->D, D->E, E->F: 8 frames each; F->U1->J2->2A: 12 frames: every glide shows the jack
  field and the hardware between two positions (a rotary dial, a card holder, call meters, a bell, cords) with the lead lamp
  running ahead and the trunk line lighting behind, motion-blurred; no empty frame), the 720p draft with voice
  `out/draft_ch01.mp4` (0-83.5 s) and frames pulled from it at the hit words (`out/draft_ch01_frames.jpg`).
  `scratchpad/L030/tools/checks.py films/L030_upi 0 79.5 0.25` finds nothing closer than 5 % to a side or 7 % to the top in
  a hold, nothing readable under the 74 % line, no text under 20 px caps at 1080p and no overlapping texts; `rule4.py ... 1 17`
  finds nothing; `make_beats.py` 0 warnings. Frame 0 and the thumbnail candidate were looked at full size at 1080p.
  Fixed after the passes: kit `Land` returns a Num (now added: the first probes showed no figures); the meter's label ran off
  the position; 1A's 9,500 comma sat on PAYMENTS (raised); the fast meter drums showed two half digits (crisp now); 1B's photo
  credit and labels fell under the floor or the caption line in the push-in (credit beside the photo, push-in aimed lower,
  88.6 CRORE appears on its word); 1C's two rail labels ran together; 1D's photo notes and card blocks collided (photo P05
  instead of a drawn card, notes on two lines); 1E's source note sat under the left clock; 1F's long note ran into the bank
  column, the trickle label crossed the arrows; phrases that repeated the voice (FEE FOR THE PERSON PAYING, DEBIT-CARD USES,
  UPI QR CODES, NOT-FOR-PROFIT · SET UP DECEMBER 2008) re-worded; in the draft the bill (1C) and the trickle (1F) landed as
  the camera was leaving (1C now holds through the beat, 1F dims on "At first"); the U sign's dropped shutter hung as a heavy
  black block (now a slim slab in the sign's margin).

## Done (stage 2, 27 Dec 2026)

Files stage 2 added or changed (git untouched; the owner commits): `chapters/ch02.py`, `chapters/ch03.py` (new);
`facts.py` (a **STAGE 2 BLOCK** appended after the FILM BLOCK, before `__main__`: every new on-screen string of II-III,
computed and asserted, and `QUOTED()`, which asserts each quoted phrase word for word against the research file's docstring
that this module carries verbatim; MODEL BLOCK, FILM BLOCK, stage 1's asserts and the STATUS constants untouched);
`items.py` (new items appended in a stage-2 section, listed in its docstring: `DirCard`, `LitPath`, `PhoneOutline`, `PinPad`,
`QRSticker`, `FaceOutline`, `Breaker`, `QuoteCard`, `DayTiles`, helper `_ivory_card`, colour `HILITE`; `Strip` got an optional
`pre=` (text shown before `lit_t`), default unchanged); `script.json` (**hero / typed of lines 18-48 only**, by
`scratchpad/L030/tools/heroes_s2.py`, which asserts id / text / spoken / gap_after unchanged; then `make_beats.py`: 0
warnings); `beats.md` (regenerated); `photos.json` (P02 now used in 3B; recreations R2a directory card, R2b QR sticker, R2c
phone + PIN pad, R2d face outline, R3a the IMF quote cards, R2e the explainers of II-III); this file. The voice files are
unchanged (narration.m4a sha256 = `scratchpad/L030/voice_hash.txt`).

### What chapters 2 and 3 contain (read the docstrings of `chapters/ch02.py` / `ch03.py`)

**Chapter 2 (row 2, LEFT, 2A at x = 27,000):**
- 2A (18-19) THE IDEA · ONE ADDRESS PER ACCOUNT: an exchange DIRECTORY CARD (`DirCard`, RECREATION, header VIRTUAL ADDRESS)
  hangs over a chrome holder and drops in on "address" (its lamp lights), a cord runs to a jack A BANK ACCOUNT; name@bank types
  on as it is spoken; "@bank" turns green and UPI ID lights on "I-D"; "A UNIQUE VIRTUAL ID" · IMF · 25 JUN 2025; VIRTUAL
  ADDRESSES: PIB · 24 MAR 2025; AN EXAMPLE ADDRESS, NOT A REAL ONE.
- 2B (20-22) ANY TO ANY · THE SHARED SWITCH: 1F's NPCI hub (lit), five APP plugs corded in, six BANK jacks; three calls put
  through app -> bank (`LitPath`, pulses keep travelling) on "pay" / "any address" / "any bank"; right: PAY · PUSH (payer ->
  payee) on "push"; REQUEST · APPROVE · PULL (a request arrow back on "request", a tick and the green money arrow on
  "approve"); "PUSH (PAY) AND PULL (RECEIVE)"; the plate INTEROPERABLE on "interoperability"; IMF FINTECH NOTE 2025/004.
- 2C (23-25) WHERE THE MONEY SITS | TWO FACTORS (a chrome divider): an APP plate corded to a BANK jack whose 8 ivory lamps are
  the money; THE APP HOLDS NO MONEY on "app"; THE MONEY STAYS HERE, ringed, on "stays" ("FUNDS REMAIN IN USERS' BANK
  ACCOUNTS" · IMF); two more cords to two more banks on "several" (ONE APP, MANY ACCOUNTS · PIB 24 MAR 2025); a generic
  phone outline lights on "phone", PIN dots fill on "PIN" (RECREATION; PIB RESEARCH · 24 AUG 2026).
- 2D (26-29) four quarters, all laid out on arrival, each lit on its word: a QR sticker (`QRSticker`: random modules crossed by
  an EXAMPLE band, not scannable) scanned on "scan" (SCAN TO PAY; QR PAYMENTS: PIB, MAR 2025); 1E's 24-hour clock small (a
  running hand) + the layers UPI over IMPS, BUILT OVER IMPS on "I-M-P-S" (IMF); INDIA STACK: strips DATA · DIGILOCKER /
  PAYMENTS · UPI (ringed, on "layer") / IDENTITY · AADHAAR, lit on their words (IMF WP 23/78); a face outline (no person)
  locks on on "face" -> PIN dots on "PIN" (FACE AUTHENTICATION · 2025; PIB · 24 AUG 2026).
- 2E (30-32) THE LAUNCH · 2016: strip PILOT -> PILOT · 11 APR 2016 on "eleventh"; 21 bank jacks (ONE JACK = ONE BANK) light
  and 21 lands on "twenty-one"; PUBLIC -> PUBLIC · 25 AUG 2016 on "twenty-fifth"; THE DEBUT MONTH · AUG 2016: 9 lamps (ONE
  LAMP = 10,000 PAYMENTS) and ≈ 90,000 on "ninety" (REPORTED, APPROXIMATE; MINISTRY OF FINANCE, AS REPORTED · BUSINESS TODAY ·
  24 AUG 2026); the plate ≈ 9 SECONDS OF UPI TODAY (at Nov 2026's average: `F.FIRST_SECS`, 9.4 s) on "payments"; holds to
  E(32) + 0.25 so it is read.
- 2F (33-35) a calendar strip 25 AUG -> 5 SEP 2016 (`DayTiles`): day lamps run on "Eleven days", 11 DAYS lands under a bracket,
  5 SEP turns green on "fifth", JIO SERVICES BEGIN on "Jio" (RIL MEDIA RELEASE · 2 SEP 2016; UPI LIVE · NPCI · 25 AUG 2016);
  MOBILE DATA COST: ten ivory lamps, nine go dark on "ninety", −90% lands (IMF: AFTER A NEW OPERATOR ARRIVED, 2016; ONE LAMP =
  A TENTH OF THE EARLIER COST; IMF WP 23/78); the plate ? -> 8 NOV 2016 on "eighth" with a ping; the green arrow out LEFT.
**Chapter 3 (row 3, RIGHT, 3A at x = 0):**
- 3A (36-37) THE SHOCK · ALL NOTES, BY VALUE: a 10 x 10 block of ivory lamps (ONE LAMP = 1% OF ALL NOTES, BY VALUE; 1D's
  cash colour); on "eighty-six" (+0.15) a `Breaker` trips ON -> OFF (spark, shake) and 86 lamps go dark at once (14 left);
  8 NOV 2016 / ≈ 86% / OF ALL NOTES, BY VALUE / NO LONGER LEGAL TENDER (on "legal") / RBI ANNUAL REPORT 2016-17 · 30 AUG
  2017; DEMONETISATION as a plain label on its word. Glow keys: 0.02 until "eighty-six" + 0.3, then a step to 0.05.
- 3B (38) 1B's field returns at the same pitch (17) and scale (ONE LAMP = 1 LAKH · THE SAME SCALE, green head): 15.9 lamps light
  in its corner on "fifteen", ringed, an arrow; 15.9 LAKH / CARD MACHINES · NOV 2016 / RBI BULLETIN · 10 JAN 2017; a plate in
  the field THE WHOLE FIELD: 88.6 CRORE QR CODES · SEP 2026; P02 (a card at a terminal, rawpixel.com, CC0) in a bezel. A mild
  push (zoom × 1.03-1.04), not 1B's deep push-in (it cut the plate).
- 3C (39-40) IN THE IMF'S OWN WORDS: two typed `QuoteCard`s with clips (RECREATION · 25 JUN 2025): the note's sentence "The
  November 2016 demonetization shock sharply increased demand for non-cash payment forms" highlighted line by line from
  "shock"; THE NOTE'S TITLE "Growing Retail Digital Payments: The Value of Interoperability", the last two lines highlighted
  on "worked"; plain type (not a quote): IMF, IN SUMMARY: SAMPLED USERS INCREASINGLY CHOSE INTEROPERABLE UPI on "chose".
- 3D (41-43) THE JUMP · UPI PAYMENTS A MONTH: three lamp columns 3 x 14 at one pitch (ONE LAMP = 1 LAKH PAYMENTS A MONTH · ONE
  SCALE · REPORTED, APPROXIMATE): ≈ 3 LAKH (NOV 2016) on "three", ≈ 20 LAKH (DEC 2016) on "twenty", ≈ 42 LAKH (JAN 2017) on
  "forty-two" (? until each word); the plate REPORTED · APPROXIMATE (PRESS REPORTS OF JAN-FEB 2017 / CITING NPCI AND RBI DATA ·
  OUTLETS DIFFER); the strip BHIM APP -> BHIM APP · LAUNCHED DEC 2016 on "Bheem" (PIB RESEARCH · 24 AUG 2026 · PLAIN TYPE, NO
  LOGO). Glow keys 0.06 ("three") -> 0.075 -> 0.10 ("forty-two" + 0.4).
- 3E (44) THE SPARK · 2016: three strips light on their words, each with a small callback icon: CHEAP DATA · −90% (IMF) (2F's
  ten lamps -> one), A PHONE · TWO FACTORS (2C's phone), ONE ADDRESS · ANY APP, ANY BANK (2A's card, "@bank" turning green).
  A 2.1 s hold (line 44 is the only line; the camera arrives at L(44) + 0.25).
- 3F (45-48) THE RULE · THE FEE A SHOP PAYS (MDR) (lit on "rule"): BEFORE 2020 plates UPI ≤ ?% / DEBIT CARDS ≤ ?% and FROM
  1 JAN 2020 plates UPI · ? / RUPAY DEBIT · ? (green); arrows and ZERO land on "zero"; BY LAW: PAYMENT AND SETTLEMENT SYSTEMS
  ACT S.10A · INCOME-TAX ACT S.269SU on "law" (PIB / MINISTRY OF FINANCE · 24 MAR 2025); the old caps land on "point three"
  (UPI ≤ 0.3%, then struck through) and "point nine" (DEBIT CARDS ≤ 0.9%, NOT struck: OTHER DEBIT CARDS: STILL UP TO 0.9% ·
  NPCI, 2026, [NPCI-MDR] Q4); PAYER ₹0 and SHOP ₹0 with green ticks on "pay" / "accept" (PAYER: PAYMENTS COUNCIL OF INDIA · 7
  AUG 2026); the tag IV · THE CURVE on "fast"; the dim ? lights green with a ping on "grow"; the green arrow out RIGHT.
- The turns 1->2, 2->3 and 3->4 are scene.py's (U shutter, the corner, the J numeral), unchanged; stripped clean.
- Checked (final code, final timing): `out/contact_ch02.jpg`, `out/contact_ch03.jpg` (a still per line plus extras at the
  arrivals and big moments), `out/strips_ch02.jpg`, `out/strips_ch03.jpg` (every glide and the three turns), the 720p drafts
  `out/draft_ch02.mp4` (78.5-156.6 s) and `out/draft_ch03.mp4` (152.6-217.0 s) with frames pulled at the hits
  (`out/draft_ch02_frames.jpg`, `out/draft_ch03_frames.jpg`), close-ups at 1080p (2A, 2C, 2D, 3A, 3C, 3D, 3F).
  `scratchpad/L030/tools/checks.py films/L030_upi 79 216 0.2`: 0 findings; `rule4.py films/L030_upi 1 48`: nothing;
  `make_beats.py`: 0 warnings; `python3 films/L030_upi/facts.py`: every assert passes.
  Fixed after the passes: 2C's two note columns ran together (re-set; a chrome divider between the halves; TWO FACTORS centred
  over its half); 2A's card header and corner touched (corner RECREATION only, card narrowed); notes shrunk under the floor by
  max_w (2A, 2D re-worded / split); the QR sticker's EXAMPLE band was under 20 px caps (sticker and band enlarged); 3A's unit
  note ran into DEMONETISATION; 3B's push-in cut the field's plate and pushed the photo credit to the caption line (mild push,
  photo raised); 3C's second card's last line touched its footer; 3D's right half was empty at the bottom (re-laid); 3F's law
  line sat on the plates, the IV tag was still typing on as the camera left (now on "fast"); make_beats flagged RUPAY DEBIT
  CARDS as typed and spoken (plate now RUPAY DEBIT · ZERO); the IMF quote card had a full stop inside the quote (removed: the
  quote is word for word); the 2A card hung high over a black slot on arrival (lift 230 -> 160 px, the holder's back plate
  now dark Bakelite); 2F's ping swept across the Jio note (smaller).

## Done (stage 3, 27 Dec 2026)

Files stage 3 added or changed (git untouched; the owner commits): `chapters/ch04.py`, `chapters/ch05.py` (new);
`facts.py` (a **STAGE 3 BLOCK** appended after the STAGE 2 BLOCK, before `__main__`: every new on-screen string and lamp
count of IV-V, computed and asserted; the first 970 lines are byte-identical to stage 2's: MODEL BLOCK, FILM BLOCK, STAGE 2
BLOCK, their asserts and the STATUS constants untouched); `items.py` (a stage-3 section appended, listed below; one optional
argument added to the new `PlanCard`; nothing above changed); `script.json` (**hero / typed of lines 49-82 only**, by
`scratchpad/L030/s3/heroes_s3.py`, which asserts id / text / spoken / gap_after / fact_notes and every other line's hero /
typed unchanged; then `make_beats.py`: **0 warnings**); `beats.md` (regenerated); `photos.json` (P03 and P05 now used in 4D;
recreations R4a the fee-plan card, R4b the explainers of IV-V); this file. The voice files are unchanged (md5 of
`audio/takes/*.wav`, `narration.m4a`, `timing.json`, `words.json`, `overrides.json` checked against
`scratchpad/L030/s3/voice_md5_before.txt`).

New items (`items.py`, stage-3 section): `CurveColumns` (lamp columns at x by date, w lamps wide, filled by a time front
`front(t)` with a lead lamp; unlit lamps drawn dim so the shape is laid out; a chrome axis with January ticks and ivory dots
under `marks`), `FieldRows` (a very big lamp field, points cached by row: 4C's 24,162 lamps), `Loupe` (a chrome magnifier
showing a field's corner big, with leader lines), `JackGrid` (many small jacks with lamp caps: 741 banks), `LampTray` (a
chrome-rimmed tray of n lamps; lit lamps can cross-fade ivory -> green: 5A/5C's ₹100-crore trays), `StatusPlate` (a black
plate under glass that drops in; its text built from a constant: 5E's `F.FEE_STATUS_S`), `PlanCard` (a typed designation
card in a holder, rows typing on at their own times, grey placeholder bars before; `footer=`), `Flicker` (a faulty lamp).
Helpers `_pts`, `_lamp_pts`, `_off_pts`, `_round`. Chapters 4-5 also use a local `LandT(text, ...)`: a label that carries a
figure shows "?" for its digits until its word (kit `Num` with `fmt` + `spin_from`).

### What chapters 4 and 5 contain (read the docstrings of `chapters/ch04.py` / `ch05.py`)

**Chapter 4 (row 4, LEFT, 4A at x = 27,000):**
- 4A (49-54) THE CURVE: `CurveColumns` with one column for every month in `F.MONTHLY` (37 months, Aug 2016 -> Nov 2026), x
  by date (`F.CURVE_SLOT`, 27.2 px a month), 2 lamps wide (pitch 11 x 10.4, r 4), ONE LAMP = 10 CRORE / PAYMENTS IN A MONTH
  (`F.UNIT_MONTH_L1/L2`: "payments a month" is spoken in 49); years 2017-2026 under the axis; ivory dots under the months
  whose figure is AS REPORTED (`F.CURVE_REPORTED`, legend • AS REPORTED · THE REST: RBI); NO MONTHLY FIGURE in the big gap
  (Feb 2017 - Aug 2019). The dim curve is laid out on arrival; the green front climbs with the voice (to Oct 2019 on "first",
  Mar 2022 on "March", Mar 2023 on "twenty-three", Aug 2023 on "August", Aug 2025 on "August"; the rest to Nov 2026 as the
  camera leaves, so the finale's pull-back shows the whole curve lit); tags (right-aligned at their columns, with leaders)
  1 BN · OCT 2019 on "first" + 38 MONTHS IN on "three", 5 BN · MAR 2022 on "March", 10 BN · AUG 2023 on "August", 20 BN ·
  AUG 2025 on "August"; left plates ACI 2022: INDIA 46% ("forty-six"), PAYNOW LINK · 21 FEB 2023 ("twenty-three"), ACI 2023:
  INDIA 49% ("forty-nine") with ACI WORLDWIDE: INDIA'S SHARE / OF GLOBAL REAL-TIME VOLUME / ACI: MAR 2023 · APR 2024 /
  PAYNOW: SINGAPORE · MAS (lit on "Singapore's"); on line 54 a dashed 10 BN level from Aug 2023 to Aug 2025, a green arrow
  up to 20 BN, ×1.89 on "double", IN 24 MONTHS on "two". The board's glow follows the curve (keys 0.14 / 0.20 / 0.28 / 0.40
  / 0.45 at the milestones). **The camera rides the curve**: arrives whole (216.6), pushes into the low left (zoom 1.30,
  the first years and 1 BN, 217.7-219.4), back to the whole curve for 2022-2023 (the lamp walking to each plate and tag),
  then rides up to the top right on line 54 (zoom 1.56: 20 BN, ×1.89, the lamps big) and glides to 4B from there. The two
  push-ins are framed so every text is either wholly in the frame or wholly out / under the caption mask (checks.py: 0).
- 4B (55-57) THE RECORD (on 4A's scale, said in green top right): two horizontal lamp bars 5 high x 51 long (pitch 46),
  OCT 2026 254.7 lamps (THE RECORD tag on "record", lit on "October", 25.47 BILLION / PAYMENTS · REPORTED on "twenty-five",
  ringed) and NOV 2026 247.2 lamps (on "November": 24.72 BILLION on "twenty-four", ₹31.13 LAKH CRORE on "thirty-one");
  NPCI DATA FOR NOV 2026, AS REPORTED · BUSINESS TODAY, INC42 · 1 DEC 2026; **1A's call meter returns** (SINCE THIS FILM
  BEGAN: the same clock at Nov 2026's average rate, about 2.4 million by then) beside ≈ 824 MILLION A DAY on "eight"
  (24.72 BILLION ÷ 30 DAYS · NOV 2026).
- 4C (58-61) A YEAR OF UPI PAYMENTS · THEN AND NOW (ONE LAMP = 1 CRORE PAYMENTS): a `Loupe` over the corner of a
  `FieldRows` field shows FY 2016-17's 1.79 lamps (1.79 CRORE on "financial"); the whole field (172 x 141 slots, 24,162
  lamps, pitch 6.8) sweeps on from "yearly" and OVER 13,000× lands on "thirteen" (plate on the field, like 1B's ×639), FY
  2025-26: 24,162 CRORE (plate), VALUE · OVER 4,000× on "four"; BANKS LIVE ON UPI: 21 -> 741 (on "twenty-one" / "seven"),
  a `JackGrid` of 741 jacks (39 x 19) lights 21 then all; ONE JACK = ONE BANK (PIB, AUG 2026); strips 55.49 CRORE USERS SIGNED
  UP · JUN 2026 ("fifty-five") and OVER 40 PAYMENTS PER USER, PER MONTH ("forty"); sources line.
- 4D (62-64) SMALLER PAYMENTS · AVERAGE SIZE (lit on "smaller"), ONE LAMP = ₹100 · ONE SCALE: FY 2016-17 one row of 38.8
  lamps, ≈ ₹3,900 on "three thousand"; NOV 2026 12.6 lamps, ≈ ₹1,260 on "twelve"; a 10 x 10 square, 86 lit on
  "Eighty-six": 86% / OF SHOP PAYMENTS / UNDER ₹500 (on "five hundred") / ONE LAMP = 1% · FY 2025-26 / MINISTRY OF FINANCE,
  AS REPORTED; P03 (SHOP SHELVES) and P05 (VEGETABLE MARKET) in bezels, ringed on "kirana" / "vegetable".
- 4E (65) UPI'S SHARE OF ALL DIGITAL PAYMENTS · FY 2025-26: BY COUNT 85.8% (lit on arrival) and BY VALUE 9.7% (on
  "tenth"), two 10 x 10 squares, the same year and source (RBI BULLETIN · FY 2025-26 DATA); THE OTHER 90.3% OF THE VALUE,
  an arrow, RTGS (plain type, 300) / CARRIES THE BIG MONEY on "R-T-G-S".
- 4F (66-67) UPI ABROAD · 11 COUNTRIES (on "eleven"): eleven country `Jack`s with plain-type names (no flags) light in a
  ripple; LIVE FOR UPI ACCEPTANCE AND/OR REMITTANCES / PIB RESEARCH · 24 AUG 2026 · PLAIN TYPE, NO FLAGS; a small copy of
  the curve on "Billions", PAYER ₹0 + tick on "free"; **1C's tag THE BILL · CHAPTER V (on "So") and its plate ₹ ? CRORE A
  YEAR, still ?, lit on "who"**, a ping on "bill"; the green arrow out LEFT. Then U4 (NOV 2026: 24.72 BILLION PAYMENTS /
  OVER 13,000× IN NINE YEARS), J5.
**Chapter 5 (row 5, RIGHT, 5A at x = 0):**
- 5A (68-70) THE BILL · WHAT RUNNING UPI COSTS: strips SERVERS / FRAUD CHECKS / BANK SUPPORT on their words; ten
  `LampTray`s of 20 ivory lamps (ONE LAMP = ₹100 CRORE; 200 LAMPS · 10 TRAYS OF 20) light tray by tray on "twenty" and
  ₹20,000 CRORE / A YEAR lands; INDUSTRY ESTIMATE, CITED IN NPCI'S FAQ on "Industry"; ≈ ₹55 CRORE A DAY on "fifty-five";
  NPCI · MDR FAQ · 15 SEP 2026 · Q10.
- 5B (71-73) THE GOVERNMENT'S INCENTIVE (ONE LAMP = ₹100 CRORE · THE SAME SCALE): three lamp columns 4 wide, ₹1,389 /
  ₹2,210 / ₹3,631 (INCENTIVE PAID, ₹ CRORE A YEAR · REPORTED; FY 2021-22 .. 2023-24) light in turn on "payouts" / "more" /
  "doubled", ×2.6 on "doubled"; UPI AND RUPAY DEBIT TOGETHER · REPORTED / PIB CABINET RELEASE · 19 MAR 2025, AS REPORTED;
  THE 2024-25 SCHEME: ten lamps (ONE LAMP = 10% OF THE SCHEME; 8 + 1 ivory on "scheme", the last green on "uptime") and three
  strips 80% · PAID IN ANY CASE / 10% · IF TECHNICAL DECLINES < 0.75% / 10% · IF UPTIME > 99.5% (ringed on "tenth", lit on
  "ninety-nine"); PIB / MINISTRY OF FINANCE · 24 MAR 2025.
- 5C (74-75) **THE BILL, PAID OFF**: 1C's tag and plate return; the plate flips ₹ ? -> ₹20,000 CRORE A YEAR with a ping
  just after arrival (INDUSTRY ESTIMATE, CITED IN NPCI'S FAQ); 5A's ten trays, lit ivory; the top tray turns green on
  "budget", an arrow and ₹2,000 CRORE on "two" (FOR 2026-27 · UNION BUDGET); 1/10 · ONE TRAY IN TEN on "tenth"; a bracket
  over the other nine on "rest": THE OTHER 180 LAMPS: / BANKS · PAYMENT COMPANIES on "banks"; UNION BUDGET 2026-27 · 1 FEB
  2026 / THE REST: PAYMENTS COUNCIL OF INDIA · 7 AUG 2026.
- 5D (76-77) WALLETS · A CHARGE THAT ALREADY EXISTS (on "charge"): CUSTOMER -> WALLET (PPI) -> SHOP (a generic wallet, no
  app named), a payment travels on "wallet"; INTERCHANGE on the wallet-to-shop link, ABOVE ₹2,000 on "above"; ≤ 1.1% · THE
  MOST IT CAN BE on "one point one", WALLET (PPI) PAYMENTS TO SHOPS ABOVE ₹2,000 / SINCE 1 APR 2023 · AN INTERCHANGE FEE /
  NPCI CIRCULAR · 24 MAR 2023, AS REPORTED; CUSTOMER ₹0 + tick on "pay", "NO CHARGE" TO CUSTOMERS (the circular's words as
  reported).
- 5E (78-80) THE FEE PLAN · NPCI · MDR FAQ · 15 SEP 2026: a `PlanCard` (RECREATION · A SUMMARY OF THE PLAN) THE PLAN
  ANNOUNCED 15 SEP 2026, rows typing on as spoken: THE SHOP PAYS, NOT THE CUSTOMER ("paid"), 0.4% OVER ₹2,000 (green,
  "point four"), CAP ₹300 ("three"), SMALL SHOPS: EXEMPT ("small"); SMALL SHOPS: UP TO ₹1 LAKH A MONTH (FAQ Q24); EXAMPLE ·
  UNDER THE PLAN ₹5,000 -> ₹20 / THE SHOP'S FEE ON A ₹5,000 PAYMENT (F.mdr) after "above"; plates ANNOUNCED · 15 SEP 2026 ("announced") and
  DEFERRED · 13 OCT 2026 (on "October": history, true whatever happens next); **on "hold" the `StatusPlate` drops in:
  STATUS: ON HOLD / AS OF 27 DEC 2026, built from `F.FEE_STATUS_S` (`F.FEE_STATUS_LINES`), never typed by hand.**
- 5F (81-82) SHOP PAYMENTS BY SIZE: a 10 x 10 square, 95 green on "ninety-five": OVER 95% / OF PAYMENTS TO SHOPS / ARE
  ₹2,000 OR LESS (NPCI · MDR FAQ · 15 SEP 2026 · Q2); the five above ringed on "never": ABOVE ₹2,000: THE PLAN'S SCOPE;
  TO PAY ₹0 on "free", TO RUN ₹20,000 CRORE (A YEAR · INDUSTRY ESTIMATE) on "bill"; **the tease: 1C's strip VI · THE CRACKS
  beside a faulty, flickering lamp (`Flicker`) on "only"**; the green arrow out RIGHT on "crack". Then U5 (TO RUN: ≈ ₹20,000
  CRORE A YEAR (INDUSTRY ESTIMATE) / SUPPORT: ₹2,000 CRORE, ABOUT A TENTH), J6.
- Checked (final code, final timing): `out/contact_ch04.jpg` (31 stills: a still per line plus the J4 hold, the arrival,
  both push-ins, the ride, the glide out, the arrivals of 4B-4F) and `out/contact_ch05.jpg` (27 stills: per line plus U4,
  arrivals, the trays' sweep, 5C's flip, 5E's status drop, the glide, U5); `out/strips_ch04.jpg` (the turn 3->4 in 12
  frames, every glide A->F, the turn 4->5 in 12) and `out/strips_ch05.jpg` (the turn 4->5, every glide, the turn 5->6 to
  the ch6 placeholder in 12): every glide shows the jack field and hardware with the lead lamp; the joins U3 -> J4 -> 4A,
  U4 -> J5 -> 5A and U5 -> J6 -> 6A are clean; 1080p close-ups of 4A (push 1, the whole curve, push 2).
  720p drafts with voice: `out/draft_ch04.mp4` (210-307 s: 3F, U3, J4, chapter 4, U4, J5, 5A) and `out/draft_ch05.mp4`
  (300.5-376 s: 4F, U4, J5, chapter 5, U5, J6, the ch6 placeholder), with frames pulled at the hit words
  (`out/draft_ch04_frames.jpg`, 28; `out/draft_ch05_frames.jpg`, 32): every fact lands on its word, the "?" figures turn
  over on their words, the camera's ride on 4A and the turns play cleanly.
  `scratchpad/L030/tools/checks.py films/L030_upi 211 374 0.2`: **0 findings**; `rule4.py films/L030_upi 1 82`: nothing;
  `make_beats.py`: 0 warnings; `python3 films/L030_upi/facts.py`: every assert passes.
  Fixed after the passes: 4A's left block was over the 74 % / push-in limits (re-set as short lines that end left of the
  push-in's frame; the unit on two lines), its notes ran into 38 MONTHS IN and the 1 BN tag (tag moved right with a leader),
  the 5 BN and 10 BN tags covered later columns (right-aligned), the push-ins cut "2025" and the unit line (re-aimed), the
  doubling's date span ran off the push-in's frame (IN 24 MONTHS); 4B's header ran into the unit line, the meter's label sat
  on the source note and shrank under the floor (SINCE THIS FILM BEGAN); 4C's labels AT LAUNCH / JUL 2026 touched, the loupe
  note sat on the strips, the field plate's text shrank under the floor; 4D's photo labels ran together and the notes touched
  the credit; 4E's count square lit 5 s late (a late-binding lambda: fixed with a default argument), its source shrank under
  the floor; 5B's source note shrank (two lines); 5C's tag touched the plate; 5D showed ≤ 1.1% twice (the link plate now
  INTERCHANGE); 5E's card header ran into its corner (RECREATION moved to a footer), the example now reads EXAMPLE · UNDER THE PLAN
  (the brief: label the September plan's figures as the plan's); 5D's "≤ ?.?%" touched its label (gap widened); 5F's cost ran off the edge; figures in
  dim labels showed before their words (now `LandT` "?" until spoken: 38 MONTHS IN, UNDER ₹500, 90.3%, 180 LAMPS, ABOVE
  ₹2,000, ₹5,000, ₹2,000 OR LESS); rule 5 / make_beats: "of shop payments" (5F note), "cited by NPCI" (now CITED IN NPCI'S
  FAQ), "up to 1.1%" (now ≤ 1.1%), "0.4% above ₹2,000" (now 0.4% OVER ₹2,000), "real-time payments", "a month each",
  "payments a month", "banks and payment companies", "about a tenth", "paid by the shop", "put on hold" avoided.

### What stage 4 must know (from stage 3)

- **Chapter VI opens on 5F's tease**: the strip VI · THE CRACKS beside a faulty, flickering lamp (`items.Flicker`); 6A
  (outages) can bring the flicker back (and LAYOUT's dip of the board's glow to 0 on "disrupted").
- **6C's cap status**: build it like 5E: `StatusPlate(x, y, w, h, t, F.CAP_STATUS_S.split("  ·  "), ...)`. `CAP_STATUS`
  itself contains " · " (single spaces), so the split gives two lines; the first ("STATUS: DEADLINE 31 DEC 2026 · A FURTHER
  EXTENSION BEING WEIGHED") is long: give the plate about 2,000 px or 3 lines, and check it is not shrunk under the floor
  (StatusPlate fits its type to `w - 180`; it gives `texts_for_check`).
- **6D (growth, +21%)**: NOV 2025 vs NOV 2026 on 4A's scale: `F.CURVE_LAMPS["2025-11"]` (204.7) vs `["2026-11"]` (247.2);
  4B's horizontal 5-high bars (`LampField(order="cols")`, pitch 46) are a ready pattern.
- Reusable now: `CurveColumns` (any dated series as lamp columns), `FieldRows`, `Loupe`, `JackGrid`, `LampTray` (cross-fade
  ivory -> green), `StatusPlate`, `PlanCard` (footer), `Flicker`; the `LandT` pattern for labels that carry a figure.
- Callbacks for the finale: **4A's curve ends fully lit** (its last columns light at 244.0-244.8 as the camera leaves), so
  the final pull-back shows it; **1A's call meter** came back in 4B (SINCE THIS FILM BEGAN) and can return in the finale
  (about 4.5 million at the end); 1C's ₹ ? plate is now paid off (5C).
- Glow keys added: 4A follows the curve (0.14 at "first", 0.20 at Mar 2022, 0.28 at Aug 2023, 0.40 at Aug 2025, 0.45 by
  E(54) + 0.4); chapter V stays at scene.py's 0.45.
- Sound (stage 4): the new items cue: `StatusPlate` "stamp" (hold + 0.28) and a small shake, `PlanCard` "click" per row,
  `Plate` / `Strip` pops (as before), `LitPath` pops (5D), `Ping` pops (4F, 5C). Silent, worth a relay-click burst: the
  curve's front (216.2-217.5, 220.0-220.9, 229.0-230.8, 234.2-235.2, 240.3-241.2, 243.95-244.75), 4B's bars (246.2-247.1,
  250.4-251.3), 4C's field sweep (261.4-262.7) and the jacks (268.6, 269.2-269.9), 5A's trays (314.1-315.4), 5B's lamps
  (326.3), 5F's square (364.9-365.5); 5E's typed rows suit a teleprinter clatter; 5F's flicker a faint electrical buzz
  (368-371.4); the meter (4B) its ticking. Guard all off the words (L029's word guard).
- Render speed (720p, 3 workers): ch4's 97 s (2,910 frames) in 537-606 s, ch5's 75.5 s (2,265 frames) in 410 s (1.8-2.3
  frames/s a worker, as before); probe sheets of 25-31 stills about 30-60 s; `checks.py` over 163 s about 1-2 min.
- `ctx.W` words met: W(49, "first"/"three"), W(52, "twenty-three"), W(53, "A-C-I's"), W(54, "two"), W(58, "financial"),
  W(60, "seven"), W(63, "three thousand"), W(64, "five hundred"), W(65, "R-T-G-S"), W(69, "twenty"), W(74, "two"), W(76,
  "one point"), W(79, "point four"/"three"/"small"), W(81, "two").

### Unsure (stage 3)

- 4A: columns exist only for the 37 months the research has a figure for (x by date), so the curve has gaps (the big one,
  Feb 2017 - Aug 2019, is labelled NO MONTHLY FIGURE; smaller ones are not). The 2016-17 months are under one lamp each
  (approximate, reported): drawn as partly lit lamps, barely visible; no separate label.
- 4C: OVER 40 PAYMENTS PER USER, PER MONTH (June 2026 volume ÷ 55.49 crore onboarded = 40.9): the voice says "about forty";
  the brief suggested "≈ 40", but 40.9 rounds to 41, so the screen says OVER 40. FY 2016-17 = 1.79 crore ([MIB21]; the
  Ministry of Finance says 1.78 crore; either gives over 13,000×).
- 4E: the count share is shown as 85.8% (FY 2025-26, one decimal like 9.7%) so it is not confused with 4D's 86% (shop
  payments under ₹500). CARRIES THE BIG MONEY is the research STORY's "(RTGS carries the big money)"; no RTGS figure.
- 5A / 5C: the cost reads INDUSTRY ESTIMATE, CITED IN NPCI'S FAQ (the brief's "CITED BY NPCI" is the voice's own words in
  line 69: make_beats flags it). 5C's "about a tenth" is shown as 1/10 · ONE TRAY IN TEN (the voice's words not typed).
- 5B: the payouts (₹1,389 / ₹2,210 / ₹3,631 crore) are UPI and RuPay debit together ([PIB25T]); said on screen.
- 5D: ≤ 1.1% · THE MOST IT CAN BE (the voice says "up to 1.1%"); who pays the interchange is not stated (the research gives
  only "no charge" to customers).
- 5E: the card is our summary of the plan (RECREATION · A SUMMARY OF THE PLAN), not the FAQ's words; DEFERRED · 13 OCT 2026 is
  history ([NPCI-MDR] deferral note) and stays true; the status comes only from `F.FEE_STATUS_S`.
- 4B: the call meter shows payments since the film began at the average rate (about 2.4 million at 4B), a picture of a rate,
  next to the day figure; cut it if it reads as a second, competing number.

### What stage 3 had to know (stage 2's notes for chapters 4-5; done, kept for the record)

- Chapter 3 ends on 3F with the tag IV · THE CURVE and a green ? (the question "how fast can a free thing grow?"); 4A should
  answer it at once with the curve (the board's glow from 0.10 at E(48) / 0.12 at L(49) rising to 0.45 across IV: stage 1's
  keys; ch3 added keys only inside its own time).
- Reusable now: `LitPath` (green routes with travelling pulses), `DayTiles` (a calendar strip with day lamps: 6A's outage dates),
  `QuoteCard` (typed RECREATION cards with highlighted lines: only words the research file quotes; use `F.QUOTED()` in a new
  facts block to assert them), `Breaker` (6A's outages?), `PhoneOutline` + `PinPad` (6F's phone: PAYING: A NAME? / RECEIVING:
  NO PIN), `DirCard` (a typed card in a holder: 5E's fee card could be one), `Strip(pre=)` / `Plate(pre=)` for dates or figures
  that must not show before their word.
- Callbacks still open: 1C's ₹ ? CRORE A YEAR plate (4F returns it still ?, 5C fills it with ₹20,000); 1A's call meter (4B, the
  finale); 2E's ≈ 90,000 first month and 3D's ≈ 3 / 20 / 42 lakh could appear as the first lamp columns at the left of 4A's
  curve (they are 0.0009 / 0.003 / 0.02 / 0.04 of a lamp at ONE LAMP = 10 CRORE: too small to see; say so or leave them out).
- Facts blocks: add a STAGE 3 BLOCK after the STAGE 2 BLOCK (before `__main__`). Do not redefine names used above.
- Draft render speed at 720p with 3 workers: ~6 frames/s (78 s of film in 390 s).

### What stages 2-4 must know (stage 1's notes, still true)

- Keys: first `L(first) + 0.45 .. 0.55`, last `E(last) − 0.15` (a position whose hit is the line's LAST word may hold to
  `E(last) + 0.3` when the next position is in the same chapter: 1C does, so the bill is read); arrive on a position about
  0.45 s after its first line starts; the glide between two positions is 5,400 px (about 1.0-1.3 s, motion blur; the lead lamp
  runs ahead, the trunk line lights behind); holds drift zoom × 1.0 -> 1.03 and 4-14 px, the lamp (`light=`) walking to each
  line's hero, `strength` 0.26-0.34.
- **Even chapters travel LEFT** (position A at x = 27,000, the arrow out points left); odd ones right. The J sign sits 5,400 px
  from position A: position A is not in the J hold, so it may be laid out at `L(first) − 0.6`.
- **No position may arrive half-empty**: ch1 lays every position out on arrival (unlit lamp fields, dim `LitTxt`, pale
  `Strip`s and `Plate`s, `Land(spin_from=...)` ? figures) and lights things on their words.
- Lines are quick (Chatterbox reads about 3.4 words a second): most positions have 7-14 s.
- **One scale per comparison; the lamps are the unit; say the unit on every position that counts with lamps.** Facts land at
  once (`add(ctx.Land(...))`), never roll. Lamp sweeps are pictures. **Green = a payment that went through / the key figure;
  nothing else is coloured** (ivory lamps for cash are neutral).
- **The board's glow (`ctx.glow_keys`)**: stage 1's plan in `scene.py` (0.42 at frame 0 -> 0.012 from line 10 -> 0.006-0.02 in
  II -> up to 0.10 in III -> 0.12 -> 0.45 across IV -> 0.45 in V-VI -> 0.55 at the end). Chapters may add keys inside their
  own time (`ctx.glow_keys.append((t, g))`): e.g. III a visible jump after "eighty-six" / the December surge; IV the board
  following the curve; VI a dip to 0 for half a second on the outages line. Keep ch1's keys.
- Callbacks set up in ch1: **1C's open loop THE BILL · CHAPTER V and the plate ₹ ? CRORE A YEAR** -> V (5C: 200 lamps vs 20,
  `F.COST_S` vs `F.SUPPORT_S`, "about a tenth"; let the plate return with ₹20,000 filled in) and 4F (the plate returns, still ?);
  **1C's five chapter strips** (II THE IDEA · III THE SHOCK · IV THE CURVE · V THE BILL · VI THE CRACKS) -> each chapter's J sign;
  **1F's switch** (NPCI hub, generic APP plugs, BANK jacks, patch cords) -> 2B (any app to any bank); **1E's IMPS clock** -> 2D
  ("runs on IMPS"); **1B's lamp field (ONE LAMP = 1 LAKH)** -> 3B (15.9 lakh card machines in Nov 2016 on the same scale);
  **1A's call meter** -> 4B (824 million a day) and the finale (it has been counting all film: about 4.5 million payments by
  the end at the average rate); **1D's ivory "cash" lamps** -> 3A (86 of 100 go dark).
- Sizes that read in 16:9 (world px at the position zoom 0.899, Teko caps 0.636 em): hook 600; hero numbers 210-320;
  labels 92-110; headers 100-110; notes 86 (the floor: 24 px caps at 1080p); strips 150-210 high with 104 type; lamps r 6
  (field) to 40 (rails); rings 9-16; arrows 10-16.
- Photos: `Bezel` (chrome, four screws) + `Print(border=0.0, pin=False, sfx=False)` + `Glint`, a short credit note beside or
  under it (two lines if long: the floor). No logo drawn; apps and banks generic or plain type. Recreations go in
  `photos.json` `recreations` (stage 2: the directory card, the QR sticker, the phone + PIN pad, the IMF quote card; stage 3:
  the fee card; stage 4: the phone in 6F).
- The ExchangeBoard is drawn LIVE close up and from one cached image far away; the jack-field lamps (glow) and the trunk
  line's lamps are drawn live at every zoom. `lit_s` follows the camera.
- Sound (stage 4): items cue their own sounds (`DropMark` / `Flash` stamp = the shutter dropping, `LabelLit` pop, `Plate` /
  `Strip` pop, `Cord` slide, `Ping` pop). Good fits for this world: relay clicks for lamps lighting (soft, in bursts on the big
  sweeps), a plug seated in a jack, a lever key's clack, the call meter's ticking, a bell's single ring for a turn, the hum of
  the exchange under glides; guard them off the words (L029's word guard).
- The end screen: `meta.json` `end_screen` {start 454.198, end 470.198, after line 100}; the placeholder finale already parks
  the whole board about 6.5-54.5 % across, above the captions (the right 40 % is the dark wall).
- `meta.json` description: 3,894 bytes as `build_body` builds it with all 5 photos and 14 chapters (limit 5,000): do not
  lengthen it much; unused photos drop out and free room.
- Render speed: the 720p draft of 0-83.5 s (2,505 frames) with 3 workers took about 370 s (2.3 frames/s a worker); at 1080p
  expect about 2.2x the pixels, so budget roughly 1.5 h for the full render (14,100 frames) in two sequential parts (L027 /
  L028 / L029's method). Probe sheets of 18 stills take about 15-25 s.
- **The machine was replaced once during stage 1 (about 04:12 UTC): background jobs died, files survived.** Commit the voice
  and fonts as soon as the owner can.

### Unsure (stage 2)

- 3C: the IMF note's second point ("sampled users increasingly chose interoperable UPI") is the RESEARCH FILE'S SUMMARY, not a
  quotation, so it is plain type ("IMF, IN SUMMARY: ..."), not on a quote card; the second card carries the note's TITLE
  instead (quoted word for word). The IMF spelling "demonetization" stays inside the quote; 3A's label uses "demonetisation".
- 3F: the 0.9% cap applied to debit cards; only RuPay debit (and UPI) went to zero, so the debit plate is not struck and a note
  says OTHER DEBIT CARDS: STILL UP TO 0.9% (NPCI MDR FAQ Q4, 2026). The plate reads RUPAY DEBIT · ZERO (not "RUPAY DEBIT CARDS":
  make_beats counts that as typing the voice).
- 2E: ≈ 9 SECONDS OF UPI TODAY compares the approximate, reported first month (≈ 90,000) with Nov 2026's average rate
  (asserted 9 <= x < 10: `F.FIRST_SECS`); a picture of scale, labelled AT NOV 2026'S AVERAGE RATE. Cut it if the owner finds
  an approximate-by-average comparison too loose.
- 2E: the debut month is labelled AUG 2016 (the research's MONTHLY key "2016-08", "debut month"; the public launch was
  25 Aug 2016).
- 3B uses P02 (a stock photo of a card at a terminal, not India-specific; a card network's logo shows only in the real photo),
  labelled A CARD AT A TERMINAL. Drop it (and from photos.json at stage 4) if the owner prefers no non-Indian stock photo.
- 3E's hold is short (about 2.1 s: line 44 is 2.7 s and the only line there); the three strips are short and light one by
  one. 3D's ≈ 42 LAKH lands about 0.8 s before the glide to 3E starts (its word is near the end of line 43).
- 3A: the block is lit for only ~0.3 s before 86 lamps go dark (the J3 -> 3A whip ends at L(36) + 0.5 and "eighty-six" is
  the line's 4th word); the dark-out sits 0.15 s into the word so the lit block is seen first.
- The 2A card hangs raised (160 px, the holder's dark back plate under it) for about 1 s after the camera lands, then drops
  on "address".

### Unsure (stage 1)

- The look: a telephone-exchange switchboard (teak, black Bakelite jack fields, lamp caps, a green trunk line) is new for the
  channel; structurally it shares the "rows of stations + a lit path + signs at the row ends" scaffold with L025-L029, but no
  material, colour or object repeats. The green accent was chosen over amber to avoid saffron for an India-first audience.
  Worth a look by the owner (frame 0 / the thumbnail: 9,500 / PAYMENTS EVERY SECOND with the 87 lamps and ₹0).
- The call meter (payments since the film began at November 2026's average) is a picture of a rate, labelled as such; stage 4
  may bring it back in the finale (about 4.5 million by the end).
- 1E: NEFT's batch dots inside bank hours are an ILLUSTRATION (the research gives "in batches, in banking hours" before
  16 Dec 2019, no times); labelled so on screen.
- 1D uses P05 (an Indian vegetable market) for "India ran on cash": the photo shows a market, not cash; its note says what it is.
- Line 46: medium.en heard "Roo-pay" as "rupee" (small.en: "RuPay"); kept (the name test heard RuPay twice). Line 84 "N-P-C-I"
  at a sentence start is transcribed "And PC, I" (the letter N); kept.
- Word count 1,223 (the brief asked about 1,250-1,450); the length (7:50) is inside the 7-9 minute target.
- `pillar` "business" (the brief's).
- The cap line says "pushed back more than once": supported by sources.md [NPCI-CAP] (Inc42, 31 Dec 2024: original deadline
  31 Dec 2022, then 31 Dec 2024; now 31 Dec 2026), asserted in facts.py (`CAP_DEADLINES`).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I A cash country | `chapters/ch01.py` | 1-17 | 0.40 | 79.07 | 78.7 s | 217 | row 1 (y 0), right | BUILT (stage 1) |
| 2 II One address for every bank | `chapters/ch02.py` | 18-35 | 81.87 | 153.24 | 71.4 s | 200 | row 2 (y 2,700), left | BUILT (stage 2) |
| 3 III The shock and the spark | `chapters/ch03.py` | 36-48 | 156.04 | 213.28 | 57.2 s | 160 | row 3 (y 5,400), right | BUILT (stage 2) |
| 4 IV The curve | `chapters/ch04.py` | 49-67 | 216.08 | 303.42 | 87.3 s | 231 | row 4 (y 8,100), left | BUILT (stage 3) |
| 5 V Who pays for free | `chapters/ch05.py` | 68-82 | 306.22 | 371.42 | 65.2 s | 191 | row 5 (y 10,800), right | BUILT (stage 3) |
| 6 VI Where it can crack | `chapters/ch06.py` | 83-100 | 374.22 | 451.00 | 76.8 s | 201 | row 6 (y 13,500), left | placeholder (stage 4) |
| Finale | `chapters/finale.py` | 101-102 | 454.60 | 462.04 | 7.4 s + 8.16 s tail (end 470.20) | 23 | U6, then the lift-off to the whole board | placeholder (stage 4) |

Total 470.20 s (7:50.2), 1223 spoken words, 102 lines
lines 18-48: 360 words, 131.4 s
lines 49-82: 422 words, 155.3 s
lines 83-100: 201 words, 76.8 s
Pauses between chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`. **End screen**: the last 16 s
are 454.198-470.198 (`meta.json` `end_screen`), from `L(101) − 0.4`; line 100 ends at 451.00 and its 3.6 s gap is the lift-off.
Stage loads: stage 2 = chapters II-III (lines 18-48, 360 words, 131.4 s of lines), stage 3 = IV-V (lines 49-82, 422 words,
155.3 s), stage 4 = VI (lines 83-100, 201 words, 76.8 s) + the finale (23 words) plus sound, render, thumbnail and pipeline files.

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six positions over a TO BUILD line), so the film always builds. Copy the
shape of `chapters/ch01.py` (one block per position, A ... F, each ending with its camera keys). Note: `ctx.Land(...)`
RETURNS a Num; wrap it in `add(...)` (ch01 defines a local `Land` that adds).

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) − 0.3, E(last) + 0.4]`. Items may appear up to
   0.8 s before `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there** (the U sign's
   shutter falls at `E + 0.30`, held `E + 0.55 .. E + 1.10`, the J sign held `L − 0.45 .. L − 0.10`, its numeral repainted
   green at `L − 0.30`). Put a chapter's LAST key at **`E(last) − 0.15`** and its FIRST key at **`L(first) + 0.45 ..
   0.55`**. Chapter 6 ends on its last position at `E(100) − 0.15`; the finale owns everything after.
2. **Own positions only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1780` and `y ± 780`
   of a position's centre (type at least 7 % below the frame's top, everything else 5 % inside, nothing readable below the
   74 % line = `y + 841` at the position zoom). Do not draw on the signs (scene.py owns them). End the chapter with a green
   `Arrow` out of position F along `ctx.along(n)`. Positions are upright: never rotate a whole position.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when `facts.py` asserts it: add the assert in a NEW block at the END of facts.py, never inside the
   verbatim MODEL BLOCK or stage 1's FILM BLOCK). **A fact lands at once: `add(ctx.Land(x, y, size, value, t, fmt=lambda v:
   F.SOME_S, spin_from=...))`** or is static text; never a rolling number. Lamp sweeps (`LampField(lit=lambda t: ...)`)
   are pictures of the unit; the call meter is a clock.
4. **Honesty labels**: SECOND figures carry REPORTED (small type) or "about"; the 2016 months are APPROXIMATE (no decimals);
   ACI's shares say ACI WORLDWIDE; the cost says INDUSTRY ESTIMATE, CITED BY NPCI; the fraud figures say LOK SABHA WRITTEN
   REPLY, 21 DEC 2026, AS REPORTED and come with the proportion (≈ ₹4 per ₹1 lakh); recreations say RECREATION / EXAMPLE;
   the fee and cap status come ONLY from `F.FEE_STATUS_S` / `F.CAP_STATUS_S` (screen only). No politics (no politician
   named or shown, no praise or blame), no logos, apps and banks in plain type or generic.
5. **Show a phrase one way**: do not type on screen, word for word, what the narrator says (3+ consecutive words). Check
   with `scratchpad/L030/tools/rule4.py PROJECT first last` and `make_beats.py` (typed).
6. **One accent: GREEN** (`LAMP` fills / rings / arrows / tags / lit lamps, `LAMP_DEEP` as type on ivory) = a payment that
   went through, the key figure of a line. `INK` (ivory) for plain type on the black positions; `MUTE` for notes; `DIMTXT` /
   `GHOST` for unlit labels; `PRINT` (black) on ivory things; neutral ivory lamps `(214, 206, 186)` for cash. No red.
7. **No position may arrive half-empty**; no empty slot that reads as a missing image. Lay a position out on arrival and
   light things on their words.
8. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New
   reusable items go in `items.py` (add a line to its docstring). Glow keys: append to `ctx.glow_keys` inside your own time.

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`; a case-insensitive SUBSTRING of the SPOKEN text: write "U-P-I", "N-P-C-I", "Bheem", "Phone-Pay", "Roo-pay" as spoken) |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once (returns the Num: add it) |
| `ctx.st(ch, k)` | centre of position k (0..5) in visiting order; `ctx.ulabel(ch)` its U sign, `ctx.jlabel(ch)` its J sign, `ctx.along(ch)` the route's direction ((1, 0) odd, (-1, 0) even), `ctx.seam_y(ch)` the trunk line's y |
| `ctx.frame(t, x, y, w=3600, h=1600, zoom=None, rot=0, strength=0.3, radius=None, light=None)` | camera + lamp key that frames a block in the safe box; returns the zoom; `ctx.fit(w, h)` = 0.899 for a position |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down (close-ups) |
| `ctx.head(text, x, y, t, size=110)`, `ctx.note(text, x, y, t, size=86)` | position header (MUTE, tracked) and source line (86 is the floor: 24 px Teko caps at 1080p) |
| `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.ACCENT` (LAMP), `ctx.ACCENT_DEEP`, `ctx.GHOST` | colours (`PRINT`, `IVORY`, `DIMTXT`, `CHROME` ... from items) |
| `ctx.F` | `facts.py` |
| `ctx.board`, `ctx.glow_keys`, `ctx.band`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.ExchangeBoard`; `Veil(ctx.board, ...)` sinks an old cluster back into its position; `board.lit_s(t)`, `board.point(s)`, `board.glow(t)`), the glow keys (append (t, g)), the caption mask, the revealed payoffs (`items.DropMark`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(100) + 0.1`) |

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L030_upi/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L030_upi/probe_ch.py 2 --extra 101.5,104    # add in-between moments
python3 films/L030_upi/probe_ch.py 0 --times 95.2,96.0 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L030_upi/probe_ch.py 7                      # the finale (lines 101-102 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L030_upi --t0 75 --t1 160 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
```
Scratch tools (stage 1; they may be gone with the machine): `/tmp/claude-0/s/304593061043/scratchpad/L030/tools/`:
`checks.py PROJECT T0 T1 [step] [maxspeed]` (every text at the camera's holds: EDGE 5 % / 7 %, LOW under 74 %, SMALL under
20 px caps at 1080p (CAP = 0.636: Teko), OVER overlaps; it sees Txt / LitTxt / Num and every item with `texts_for_check`:
Strip, Plate, Jack, CallMeter, DropMark), `rule4.py PROJECT first last` (+ `checks_lib.py`), `strips.py PROJECT OUT
t0:t1[:n] ...`, `stills.py PROJECT OUTPREFIX t,t,... [size]`, `frames.py VIDEO OUT t,t,... [cols] [labels]`,
`medium_check.py` (Whisper medium.en, beam 5), `make_meta30.py` (writes meta.json from facts.py and measures the
description as `pipeline/upload.py` builds it; re-run it after a status change), `heroes30.py` (hero / typed), `notes30.py`
(fact_notes), `make_est30.py` (a scratch copy with an estimated timing). `scratchpad/L030/make_script.py` wrote script.json
(do NOT re-run it: it blanks hero / typed and the voice is frozen). `scratchpad/L030/cb30.py`: the voice script used for
takes 2-6 (see "Voice").

## Known quirks and traps

- `cond` = Teko SemiBold: caps AND lower case; it HAS "₹ ≈ − – · × ÷ %"; NO "→" or "✓" (boxes): `items.Arrow`, `items.Check`.
  Its comma descends far: leave room under big numbers with commas (1A's 9,500 was raised for it). `mono` = IBM Plex Mono.
- `LampField(lit=...)` takes a number or a function of t (a float: the last lamp lit in part). Use `glow=False` for big
  fields (thousands of lamps: 1B) or the blur gets heavy; `n=` for a partial last row; `order='up'` fills from the bottom.
- The board's jack-field lamps are drawn LIVE every frame (`ExchangeBoard._field_lamps`, numpy-vectorised, culled to the
  view; sparser far away); the static board (teak, Bakelite, jacks, hardware, positions, signs) is one cached image far away
  and live vectors close up. `lit_s` follows the camera: keep pull-backs centred on the chapter's own row.
- `DropMark` repaints the U sign's ivory middle and animates the shutter itself; the board's cached image still holds the
  closed shutter, so a U sign is never drawn without its DropMark (scene.py adds all six). Never fade a DropMark.
- `CallMeter(value=lambda t: ...)` is a clock; drums that turn faster than the frame rate are drawn as crisp digits.
- `Num(spin_from=...)` shows ? figures until its word: lay a position out on arrival with them.
- Kit `Txt` takes no `sfx=`. `kit.Tag(text, x, y, size, t_in, rgb=LAMP, text_rgb=PRINT)`: (x, y) = TOP centre (ch01's `tag()`
  helper places it by its top-left).
- `skia` `Image.toarray()` is BGRA; textures here are built from numpy with `kRGBA_8888_ColorType`.
- facts.py: never define a model name (`PCT`-like) in a later block; formatters are `IN`, `CR`, `LK`, `RS_CR`, `RS_LC`, `PCTS`.
- (stage 3) A chapter reuses names like `t_lay` for every position: a `lambda t: ...` that reads such a name sees the LAST
  position's value when it is called (4E's square lit 5 s late). Bind it: `lambda t, t0_=t_lay: ...`.
- (stage 3) A dim `LitTxt` is readable: a label that carries a figure must not show it before its word. Use a kit `Num` with
  `fmt=lambda v: text` and `spin_from=t_lay` (chapters 4-5's `LandT`): digits show as "?" until the word.
- (stage 3) `make_beats.py` lints `typed` against `text` with digits ("UP TO 1.1%", "0.4% ABOVE ₹2,000", "CITED BY NPCI"
  were flagged); `rule4.py` drops digits and splits hyphens ("real-time payments" = 3 words). Run both.
- (stage 3) Push-ins deeper than the position zoom crop the top or the sides: every text must be wholly in (5 % / 7 %
  margins, above 74 %) or wholly out or wholly under the 80 % caption mask (checks.py ignores what lies wholly under it).
  4A's two push-ins were framed that way: re-run checks.py after moving anything in 4A.

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the voice
      (built, checked with small.en and medium.en, the split fixed, two lines fixed, FROZEN), meta.json (description measured),
      photos.json + assets (5 photos, one new), credits.md (draft), LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py),
      chapter 1 built, probed, checked (checks.py, rule4.py), stripped, 720p draft with its frames (27 Dec 2026).
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/overrides.json`,
      `audio/voice_check*.json` and `fonts/` with the film as soon as possible (the owner's job: this stage does not commit or push).
- [x] Stage 2: chapters 2 and 3 (`chapters/ch02.py`, `ch03.py`), probed, stripped (incl. the turns 1->2, 2->3, 3->4), 720p
      drafts with their frames; hero / typed of lines 18-48; photos.json recreations (directory card, QR sticker, phone + PIN
      pad, face outline, the IMF quote cards, the explainers); STATE.md updated (27 Dec 2026).
- [x] Stage 3: chapters 4 and 5 (`chapters/ch04.py`, `ch05.py`): the curve from `F.MONTHLY` (the camera rides it), the bill
      on one ₹100-crore scale paying off 1C's open loop (5C), the fee STATUS plate from `F.FEE_STATUS_S` (5E); hero / typed of
      lines 49-82; photos.json recreations R4a, R4b; probed, stripped (turns 3->4, 4->5, 5->6), checked, 720p drafts;
      STATE.md updated (27 Dec 2026).
- [ ] Stage 4: chapter 6 (`chapters/ch06.py`, the cap STATUS plate from `F.CAP_STATUS_S`), `chapters/finale.py`, continuity and
      sound passes (effects with a word guard, an optional score), **re-check FEE_STATUS / CAP_STATUS / STATUS_AS_OF with the
      coordinator**, full 1080p render and review, captions (end-screen captions under the board), `credits.md`, `meta.json`
      (`thumb_t`, re-run make_meta30.py if a status changed), unused photos out of `photos.json`, `tools/film_spec.py`.
