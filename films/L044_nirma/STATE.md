# L044_nirma: build state (read this first, then LAYOUT.md)

STATE: FINISHED (stage 4 done, 1 Jan 2027 UTC). Stage 4 built chapter VI (`chapters/ch06.py`, lines 76-91) and the finale
(`chapters/finale.py`, lines 92-94, the end screen), did the continuity pass (U1-U6 payoffs whole before the camera lands; 2A's
source row lands whole), made the sound (effects and a code-made score, mixed to -15 LUFS), rendered the film at 1080p
(`out/final.mp4`, `out/final_captions.mp4`, 7:32.6), reviewed it, chose the thumbnail (1A at 14.3 s) and wrote the upload files
with `tools/film_spec.py`. See "Done (stage 4)". Nothing is uploaded, scheduled, committed or pushed.
STATE: STAGE 3 DONE (1 Jan 2027 UTC). Stage 3 built chapters IV (`chapters/ch04.py`, lines 48-60) and V (`chapters/ch05.py`,
lines 61-75) to the standard of I-III: a STAGE-3 BLOCK in facts.py (every on-screen string of IV-V asserted; U5's payoff
overridden), new items at the END of items.py (chapters I-III pixel-identical), `maps44.json` (Natural Earth coastlines), the photo
P01 (Searles Valley Minerals facility, Trona; Mds08011, CC BY 4.0), hero / typed of lines 48-75 (make_beats 0 warnings), answer C
(5F), contact sheets, strips, two 720p drafts with frames sheets, checks44 / clear44 / rule444 clean. See "Done (stage 3)" and "What
stage 4 must know (from stage 3)". Chapter VI and the finale are still placeholders.
STAGE 2 DONE (1 Jan 2027 UTC). Stage 2 built chapters II (`chapters/ch02.py`, lines 23-34) and III (`chapters/ch03.py`,
lines 35-47) to chapter I's standard: a STAGE-2 BLOCK in facts.py (every on-screen string of II-III asserted; U3's payoff
overridden), new items at the END of items.py (chapter I pixel-identical), hero / typed of lines 23-47 (make_beats 0 warnings),
answers A (2F) and B (3F), probe sheets, strips, two 720p drafts with frames sheets, checks44 / clear44 / rule444 clean. See "Done
(stage 2)" and "What stage 3 must know (from stage 2)".
STAGE 1 DONE (1 Jan 2027 UTC): the facts (MODEL BLOCK verbatim + FILM BLOCK, every assert passes), the script (lint 0 warnings),
the voice (Chatterbox; built, checked with small.en and medium.en; see "The voice"; FROZEN), meta.json, photos.json (no photograph;
R1-R3 in chapter I), the look and LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py) and chapter I (with the hook) to the full
standard, with self-review (probe sheet, strips, a 720p draft, checks). Nothing is uploaded, scheduled, committed or pushed.

Long cinematic film, 1920x1080, **7:32.6 (452.580 s)**, 94 lines, **1,332 spoken words** (`split()` of `spoken`), 6 takes (= the 6
chapters; lines 92-94, the finale, are inside take 6). **"Nirma Success Story: From a Bicycle to Soda Ash and Cement"** (58
characters; the research's TITLE_IDEA). Chosen because search is now 35% of the channel's views (docs/analytics/2026-12-30.md) and
"Nirma success story" is the searchable phrase first; the curiosity gap (why would a detergent maker end up with soda ash and
cement?) is paid by IV-V and the FY2025-26 payoff; true as stated (the bicycle is Business Today's telling, attributed in line 24;
soda ash from 1997, Porbandar 2005, California 2007; cement from 2014). It does not start with "Nirma vs Surf", does not say "took
on a giant", is not L040's "How Did X Start? A to B", and carries no ₹ price. `title_alternates` in meta.json keep the research's
four. Airs **Mon 15 Feb 2027, 23:30 IST** (= 2027-02-15T18:00:00Z). A NEW topic, pillar **case_study**, currency INR (lakh /
crore), India first. Facts ONLY from the verified research of 31 Dec 2026 (`pipeline/specs/L044_nirma_research.py`,
`..._sources.md`): no new research. Related films (no repeats): **163_nirma_vs_surf** (the Short, 14 Jan 2027, the door into this
film): its 3-coins-vs-13-coins drawing, its "took on a giant" line and its lesson line ("below every premium price is a huge
market") are NOT used; the 1969 price is restated ONCE (the hook), with BOTH source figures (₹3 / ₹3.50) and the real-terms twist;
**L040_amul**: no "Gujarat model", no co-operative pride, no zoom-out-to-pools hook; **L038_maruti_800**: its CARE habits copied (many
hands, roles and dates, dated "today" figures, labelled measures). Built in 4 stages: stage 1 (this) facts, script, voice, metadata,
photos, layout, scaffold and chapter I; stage 2 chapters II-III; stage 3 IV-V; stage 4 VI, the finale, continuity, sound, the full
render, thumbnail and pipeline files.

## CARE RULES (every stage, every frame; from the research file's CARE / LEFT_OUT sections and the brief; STRICT)

- **LEFT OUT ENTIRELY**: the family tragedy and the "named after his daughter" line: not a word, image or hint; the brand name's
  origin is not discussed. The jingle: only the title phrase "Washing powder Nirma", as a dated fact (first aired in the late 1970s,
  afaqs 15 Dec 2025; line 29 says it): no other lyric, no melody, no ad recreation, no actress.
- **NO LOGO, PACK OR MASCOT AS ARTWORK**: the Nirma packet and its girl, the Surf / Wheel / HUL / Nuvoco logos and packs are never
  reproduced, redrawn or imitated. Drawn packs are `items.Pack` only: a plain clear plastic pouch, a plain white carton, a plain
  white pouch, a plain kraft bag, each with a typed manila tag (Jaldi Bold) and nothing else: no yellow-blue-white livery, no frocked
  girl, no swirl, no wheel or chakra device. Brand names appear only as plain typed words in labels (e.g. a tag reading WHEEL in
  III, never a pack design). The film's one accent is rose: keep any pack white / kraft / clear.
- **NO HERO WORSHIP**: many hands (the workers who mixed and packed by hand, shopkeepers, the plant builders (line 54 "its engineers"),
  the ad agency (line 29), the US workforce, Hindustan Lever's own Wheel teams (line 41 "Lever's teams")), timing and rules. Never "one
  man beat a giant", "rags to riches", "legend", "visionary", "Dr.", "self-made billionaire". Living people: roles and their own
  published words only; Karsanbhai Patel's 1997 Outlook quote ("I had backward integration in mind from day one.") is the ONLY quote of
  his (line 51); never drawn as a likeness; his age is never stated. His sons only by role if at all.
- **THE PRICE IS "BY SOURCE"**: ₹3 (Nirma's own site; Outlook 2017) and ₹3.50 (Outlook 1997; Business Today): both on screen with
  their sources (1A). ₹13 is "the cheapest brand" (Nirma's site; Outlook 1997); Surf is named as the leader (line 14) without its own
  price. The voice states the 1969 price ONCE (lines 1-3); line 91 says only "the price of that first kilo".
- **PROCESS WORDING** (II, lines 30-32, side by side): "in 1978, India's standard added a separate grade for dry-mixed powder" (BIS)
  and "in 1981, the Gujarat High Court accepted that powder made without powered machinery was exempt from excise duty" (the case of
  Nirma Chemical Works and others, 1981 E.L.T. 617, cited by the Supreme Court on 17 Sep 1991). Never "Nirma invented / used dry
  mixing" as fact. The excise case is a court-upheld exemption, never evasion; no duty-saved figure. The "workers mixed soda ash by
  hand" detail is SECOND: never.
- **WHEEL'S YEAR**: "in the 1980s" (HUL's own words; line 38). Never a specific year.
- **CAUSATION IS ATTRIBUTED**: every "cheaper because ..." line cites its source (Nirma's words, line 26; Prahalad & Hart, line 27;
  Outlook's pouches, line 28; the court case, line 31). No invented cost breakdown (III's "cost structure" blocks are labelled, not
  measured).
- **HONEST LIMITS** (VI, lines 76-86), factual tone, no "fall" or "scandal": the giant copied the model and caught up (38% each, c.
  2001); the 2026 report on unorganised competitors; the US write-down ₹533 crore (FY2025-26), SVM's FY26 turnover ₹2,371 crore and loss
  ₹211 crore, the ₹346 crore provision (Jul-Sep 2026), causes in the company's words; IISc (Mar 2017) on phosphates, general, NOT about
  Nirma's formula; the demerger approved 15 Apr 2026 and withdrawn 25 Aug 2026 ("change in business priorities"). Mahuva is NOT used.
- **NO POLITICS**: "the government" with dates; no office, party, campaign or minister; no state incentives.
- **NO INVESTMENT ANGLE**: no share prices, IPO or delisting prices, market cap, promoter percentages, "if you had invested", ratings,
  dividends, net worth. Listing (BSE 4 Apr 1994, line 49) and delisting (28 Mar 2012, line 63), Nuvoco's listing (23 Aug 2021, line 67)
  are DATES only. Alivus's 74.87% is an ownership stake (screen only, optional), not share talk.
- **"FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"**: fixed in the frame (top right, `ctx.disclaimer`, `F.EDUCATION`) from L(14) to the
  finale's start (`ctx.t_final`); keep station content out of the top 7 %; it is OFF for the end screen (stage 4: closing rows in the
  world, left of 54 %), and in the description.
- **COMPUTED labels** on every real-terms price (1B), share of price (1A: 23-27%) or revenue (V), ratio (≈ 2×, ≈ ¼) and conversion
  (₹9,400 crore at the 2016 average rate).
- **THE DATE RULE (strict): every "today" figure carries its date and source ON SCREEN** (facts.py): `F.SRC_AR26` ("NIRMA LTD ·
  FY2025-26 · ANNUAL REPORT, 28 MAY 2026"), `F.SRC_H1` ("APR-SEP 2026 · RESULTS OF 5 NOV 2026"), and `F.CONSO` ("CONSOLIDATED · THE
  GROUP, INCL. US AND PHARMA") or `F.STANDALONE` ("STANDALONE · THE INDIA COMPANY") EVERY time; `F.SRC_NUVOCO` ("NUVOCO · FY2025-26
  (REPORTED 12 OCT 2026)"); `F.SRC_HUL` ("HUL · FY2025-26 · 30 APR 2026"); `F.SRC_WHEEL` ("WHEEL 1 KG MRP · AS REPORTED 10 NOV 2026");
  `F.SRC_WEB` ("NIRMA.CO.IN · READ 31 DEC 2026": the website's undated capacities, "over INR 7100 Cr", "8000+ employees": "the company
  says"); `F.SRC_CPI` ("COMPUTED · WORLD BANK CPI FOR INDIA, 1969 → 2025"); `F.SRC_FX` ("COMPUTED · 2016 AVERAGE RATE").
  **TIME_SENSITIVE (the voice is frozen and dates itself)**: Nirma's Oct-Dec 2026 results may come out about 11 Feb 2027, days before
  airing: the voice dates every results figure ("in the year to March 2026", "annual report of 28 May 2026", "In July to September
  2026", "as of the November 2026 results"); the demerger "In April 2026 ... proposed ... In August 2026, it withdrew it"; Nuvoco "27
  million tonnes a year of cement capacity in the year to March 2026"; the ₹93 kilo "reported ... in November 2026" (lines 7, 92). The
  voice never says today / now / currently / this year / latest about a figure, price, capacity or rule (make_script44.py checks).
- **PHOTOS**: no identifiable private person as the subject, no Nirma / Surf / Wheel / HUL / Nuvoco packs or logos as the subject, no
  ads, no portraits of living people; the Dhobi Ghat photo (if ever used) is labelled "MUMBAI, 1965", never Ahmedabad.

## Honesty rules (screen)

- **Facts land at once** (the `Land` rule): ch01's `land()` (no roll; `q_from=` shows "?" for each digit until the word; 1A shows
  "₹?" beside both troughs from frame 0), labels with a figure hidden until their word (`txt(..., t_in=word time)`), `TinPlate(qmark=
  True)` shows "?" for digits until lit; `Inlay(ghost=True)` only for labels WITHOUT figures. Figures never roll; pictures move
  (troughs fill and pour, pouches tip, quarters tick in, a tower draws itself, a paddle turns).
- **A chart never invents values between known points.** Market share is THREE dated cards at most (different measures; never a
  line); capacities are separate panels (different units; never one axis); revenue series only where the research gives each year
  (NIRMA_LTD_SALES_RS_CRORE: FY18-FY20, FY25, FY26 only: a labelled gap between FY20 and FY25).
- **Rule 5 (show a phrase one way)**: no on-screen string repeats 3+ consecutive spoken words of the line being spoken (`rule444.py`
  reads spoken words, digits dropped; `make_beats.py` checks typed phrases of 3+ words, digits kept, as substrings of `text`). Quotes
  on RECREATION cards (`RecCard.quote`) are the accepted exception. Planned short labels in I: "CHEAPEST BRAND · 1969" (voice "the
  cheapest brand"); "CHEAP — AND STILL IN BUSINESS?" (voice "stay in business"); "≈ ¼ · 23–27%" (voice "a quarter of the price");
  "THE SAME KILOS · AT 2025 PRICES" (text "in 2025 rupees"); "≈ 2× · REAL TERMS" (voice "in real terms"); "NOT THE SAME PRODUCT OR
  PACK" (voice "different products and"); the loop plates "PRICE OR COST?", "THE GIANT'S REPLY?", "SODA ASH IN CALIFORNIA?",
  "CHEAP: DID IT LAST?"; "SURF LAUNCHED" (voice "launched Surf in"); "PREMIUM BRANDS ONLY" (voice "only a premium segment"); "SOAP
  PRICES · CONTROLLED INFORMALLY" (voice "informal price control on soap"). Watch in later lines: "door to door" (1), "the way to
  work" (24), "money-back guarantee" (25), "indigenous process, packaging and low-profiled marketing" (26: a quote card), "a
  separate grade" (30), "without powered machinery" / "exempt from excise duty" (31), "a legal exemption" (32), "many hands" (33),
  "the long-time market leader" (35: card), "in typical multinational fashion" (36: card), "rivers and public water" (39), "the cost
  structure" (41), "rebuilt its costs" (42), "thirty-eight percent each" (44: type "38% EACH"), "two dated snapshots" (45), "backward
  integration" (51-52: card / type "OWNING THE INPUTS"), "salt and limestone" (56: type "SALT + LIMESTONE → SODA ASH"), "including its
  competitors" (58: card), "a thirty-mile railway" (62: type "30-MILE RAILWAY"), "the enterprise value" (66: type "EV"), "the whole
  group's revenue" (71: type CONSOLIDATED), "the ingredient had overtaken" (73-74), "unorganised players" (77: card), "a change in
  business priorities" (86: card), the four observations (88-91).
- **Chronology lint** (make_beats reads any 4-digit 1000-2099 number in `text` as a year; take 1 is exempt): after take 1 the years in
  `text` only move forward: II 1978 (30), 1981 (31) ("late 1970s" is not read as a year); III none (the 1997 / c.2001 shares are dated
  ON SCREEN; voice "by the late 1990s", "a few years later"); IV 1987, 1990 (48), 1994 (49), 1997 (50, 54), 2005 (57); V 2007 (61), 2012
  (63), 2014 (64), 2016 (65), 2021 (67), 2024 (68), 2026 (69-71); VI 2026 only (77, 79, 81, 83, 85). NIRMA PRIVATE LIMITED · 25 FEB
  1980 and IISc · MARCH 2017 are ON SCREEN only (the voice skips them for the lint). The voice is frozen anyway.
- Honesty labels in facts.py: `F.EDUCATION`, `F.COMPUTED`, `F.RECREATION`, `F.CONSO`, `F.STANDALONE`. Recreations go in photos.json
  `recreations` (R1-R3 in chapter I).

## The look (details in LAYOUT.md)

**THE SALT WORKS AT NOON.** A Gujarat salt works and soda-ash yard from straight above at hot noon: six long drained crystalliser
pans of white salt crust (the crust cracked into polygon plates; one pan row per chapter; rows go DOWN; odd rows run right, even rows
left), raked clay bunds; grey-green brine canals between the rows under the captions; at each row's end a plank footbridge over the
canal beside a diesel brine pump on a brick plinth (the turn crosses it); white salt heaps with short noon shadows, wooden rakes,
bamboo baskets, plain steel drums, a wheelbarrow, a tarpaulin-covered heap between the stations; heat shimmer drifting across
(`NoonLight`); white enamel tin boards (J: the chapter; the numeral turns rose) at each row's start and (U: the payoff, painted on)
at its end. **THE UNITS: 1 POUCH = 1 KILO** (1A, from frame 0) and **1 PAN = ₹100 CRORE OF SALES A YEAR** (`F.UNIT_PAN`, for V and
VI). Prices are teak troughs filled with white powder on ONE linear axis per chart. **ONE accent: BRINE ROSE** (196, 38, 96). Type:
Cambay Bold (fig / head), Jaldi (cond / condb / label / labelm / hand), Sahitya (serif: RECREATION cards), Biryani Black (display:
numerals, the painted question). A LIGHT look: dark ink on white salt; `film.fade_out = 0`; `Veil` (redraws the board), never
`Shade`. New for the channel (checked against `films/*/STATE.md` and `pipeline/briefs/looks_used.txt`: no salt pan, brine or
soda-ash world before; Short 163's sunny rooftop with cloth lines and coins is not echoed).

## Done (stage 4, 1 Jan 2027 UTC): chapter VI, the finale, continuity, sound and score, the full render and review, thumbnail, upload files

Files stage 4 added or changed (git untouched; the owner commits): `chapters/ch06.py`, `chapters/finale.py` (new; the finale holds
`_sound`, the film's whole cue list, built when `render.py --cues` asks for it), `render_final.py`, `make_sfx.py`, `make_score.py`,
`mix_final.py`, `burn_captions_end.py` (new; L043's methods, this film's sounds, score and settings), `sfx_cues.json` /
`sfx_cues_final.json`, `audio/score.wav`, `audio/sfx.wav` (24-bit), `audio/mix_music.wav` (the ducked score stem), `audio/mix.m4a`
(all derived; rebuilt by the commands below), `facts.py` (a **STAGE-4 BLOCK** above the "later stages" line, written by
`insert_block44_s4.py`: everything outside it is byte-identical to stage 3's facts.py, md5 4612a10a...; **md5 after stage 4 (after the review fix):
a57fa7a4b3b1070863ba7fa7e8921f1c**; every assert passes), `items.py` (a stage-4 section at the END, listed in its docstring:
`Scaled`, `BloomPool`, `PanStrike`; nothing above it changed), `script.json` (hero / typed of lines 76-94 by `heroes44_s4.py`; id /
text / spoken / gap_after of all 94 lines asserted unchanged), `beats.md` (0 warnings), `photos.json` (P01 also in 6B; R12-R14),
`credits.md` (rewritten from the film), `meta.json` (by `make_meta44.py`: the chapter at line 79 retitled, the description dated;
`thumb_t` 14.3 kept), `LAYOUT.md` (VI and the finale as built), this file; **continuity**: `scene.py` (one line: PayoffBoard from
E(last) - 1.60; md5 101de28f...) and `chapters/ch02.py` (2A's file is a FileFolderLand; md5 42ee182c...). **The voice files are
unchanged** (`md5sum -c ../../tools/long_film/L044/voice_hash.txt`: OK; narration.m4a 64239551...). Chapters 1, 3, 4, 5 untouched.
Chapter 6 and the finale were built in a scratch copy (`scratchpad/L044/s4/dev/L044_nirma`; audio / assets / fonts symlinked) while
chapters 1-5 rendered.

### What chapter VI contains (`chapters/ch06.py`, VI · WHAT CHEAP COSTS, lines 76-91; row 6, y 15,000, LEFT, 6A at x 27,000 ... 6F at 0)
- **6A (76-78) THE GIANT CAUGHT UP · c.2001**: III's two dated share cards set down again (40% · NIRMA'S SHARE · DETERGENTS +
  WASHING POWDER · OUTLOOK, 18 OCT 1997 on "giant"; 38% EACH · NIRMA AND HLL · c.2001 · PRAHALAD & HART, JAN 2002 · CITING
  INDIAINFOLINE.COM on "caught"; "?" before), a rose ≠ and DIFFERENT MEASURES / TWO SNAPSHOTS, NOT A LINE; the Board's Report on a
  RECREATION card (**R12**: “The Company’s focus continued to be on economy segment exposes it to competition from unorganized
  players.” · NIRMA LTD · ANNUAL REPORT, 28 MAY 2026 · RECREATION · REAL WORDS · BOARD'S REPORT 2025-26), marked on "economy" and
  "unorganised"; seven small plain unbranded pouches drop into dashed spots on "unorganised" (UNORGANISED PLAYERS · GENERIC PACKS ·
  NO BRAND); line 78: **EVEN CHEAPER RIVALS** stencilled in rose on "rivals" (rule 5: not "cheap has cheaper rivals").
- **6B (79-80) THE US BILL · IN PANS**: 1 PAN = ₹100 CRORE / HERE A PAN HOLDS A CHARGE, NOT SALES; six empty pans laid out, 5.33
  fill rose and are struck (true to scale) on "thirty-three": **₹533 CR** WRITTEN DOWN · FY2025-26 · 5.33 PANS · ON THE US HOLDING
  · STANDALONE · ANNUAL REPORT, 28 MAY 2026; which US business: **P01 again** (the Trona works) with its credit tag (PHOTO:
  MDS08011 · CC BY 4.0 / TRONA, CALIFORNIA · CHAPTER V) and SEARLES VALLEY MINERALS · US SUBSIDIARY (lit on "US"); line 80: two
  separate plates, never one axis: TURNOVER **₹2,371 CR** ("seventy-one") · FY2025-26 · AOC-1 · ANNUAL REPORT, 28 MAY 2026 and LOSS
  **₹211 CR** ("eleven") · AFTER TAX · FY2025-26 · AOC-1.
- **6C (81-83) JUL-SEP 2026 · THE REASONS GIVEN**: nine pans: FY26's 5.33 pale and struck (₹533 CR · FY2025-26), 3.46 more fill rose
  on "forty-six": **+ ₹346 CR SET ASIDE** · JUL-SEP 2026 · 3.46 PANS · PROVIDED AGAINST A LOAN GUARANTEE · RESULTS OF 5 NOV 2026;
  **≈ ₹879 CR IN TWO PERIODS** · ₹533 + ₹346 CR · COMPUTED on "guarantee" (asserted = round(533.38 + 345.53); the 8.79 pans rimmed
  rose); the company's reasons on a RECREATION card (**R13**, its words: “… the earthquake in 2019 … COVID 2019, Increasingly adverse
  and evolving regulatory environment in California; and Multiple geopolitical developments, including material trade-related
  uncertainties” · NIRMA LTD · RESULTS OF 5 NOV 2026 · NOTE ON THE US UNIT), marked on "earthquake", "COVID", "California's",
  "trade"; line 83: a rose stamp **DATED · RESULTS OF 5 NOV 2026** on "November" (rule 5: not "as of the November 2026 results").
- **6D (84) OTHER COSTS · PHOSPHATES IN WATER**: a GENERIC diagram on a tin sheet (`BloomPool`: a plain pouch tips powder into a
  drain, grey water runs into a pond; foam and olive algal patches spread on "lakes"; GENERIC DIAGRAM · NO PARTICULAR LAKE; no photo,
  no blame): DETERGENT, PHOSPHATE 'BUILDERS' (on "phosphates"), WATER BODY, FOAM · ALGAL BLOOM (on "lakes"); a plate IISc · ENVIS
  REPORT 108 · **MARCH 2017** (on "Indian") · T.V. RAMACHANDRA AND COLLEAGUES · THE REPORT: RESTRICT PHOSPHATE-BASED DETERGENTS (on
  "urged"; the report title's words); a rose stamp **GENERAL · NOT ABOUT NIRMA'S FORMULA**.
- **6E (85-86) 2026 · A SCHEME, THEN NOT**: a plain file NIRMA LTD · SCHEME OF DEMERGER / ALL OPERATING BUSINESSES / **PROPOSED 15
  APR 2026** (on the first "twenty-six") / **WITHDRAWN 25 AUG 2026** (on the second; FileFolderLand: dates land whole); a rose stamp
  WITHDRAWN on "withdrew"; ANNUAL REPORT, 28 MAY 2026 · RESULTS OF 5 NOV 2026; line 86: **R14** “… in view of the change in
  business priorities” (NIRMA LTD · THE SCHEME WITHDRAWN, 25 AUG 2026 / RECREATION · REAL WORDS · RESULTS OF 5 NOV 2026), marked on
  "priorities". No speculation about why.
- **6F (87-91) WHAT IT SHOWS · OBSERVATIONS**: **NOT ADVICE** stencilled on "advice"; four tin plates two by two, pale from arrival,
  each lit (and underlined) on its line while the light walks along them: 1 LOW PRICE, LOW COST: / PROCESS · PACK · ROUTE ("low");
  2 PRICES CAN BE COPIED; / OWNING THE RAW MATERIALS ("copy"); 3 INTEGRATION: A SHIELD / AT HOME, A RISK ABROAD ("integration"); 4 A
  SOURCE AND A DATE / ₹3 OR ₹3.50 · BY SOURCE ("source"; "?" before): observations, never orders; none types three words of its line
  (the brief's "THE SAME INTEGRATION, ABROAD" would: reworded). **QUESTION D · ANSWERED**: a NEW small tin plate D · CHEAP: DID IT
  LAST? · **NOT SIMPLY** (rose tick) · CHEAPER RIVALS · A US WRITE-DOWN, landing as the camera arrives (L(87) + 0.35); **FOR
  EDUCATION ONLY · NOT FINANCIAL ADVICE** painted in the world; NEXT: THE KILOS, AGAIN and the rose arrow out LEFT; Veil 0.30 at
  E(91) + 0.1. The board's legend card (it lay over U6 and the left of 6F, x -7,800 .. -800) is left out (`ctx.board.legend = ()`;
  never seen in I-V).

### The finale (`chapters/finale.py`)
- U6's payoff is the STAGE-4 override (CLOSED · VI · WHAT CHEAP COSTS / CHEAPER RIVALS · A US WRITE-DOWN · A WITHDRAWN DEMERGER /
  ANSWER D: NOT SIMPLY), painted from E(91) - 1.60 while off frame (`ucheck44.py`: 0 % in frame while painting), whole as the camera
  lands (E + 0.50), read to E + 1.35; then **ONE lift-off** (16 keys, log zoom about a fixed point, smoothstep, 1.2 s) to the end
  framing. Every station's small type fades from t_go + 0.25 (Txt / Num get a t_out; other items through `items.type_fade`; U6's at
  t_go + 0.7); the veils lift. The frame-fixed disclaimer ends at the finale's start.
- **The end framing**: the WHOLE salt works small at the bottom left (x 100-500 px, y 620-795 px at 1080p; all six pan rows, the
  canals, footbridges, J / U boards, the stations' objects), and above it a white enamel tin sheet (`Scaled(TinPlate)`, x 96-1,036,
  y 66-614) in three parts, everything left of 54 % (asserted; the right 40 % is the plain dry earth): **the kilos** (left): 1A's two
  teak troughs BIG (`Scaled(Trough)`) on 1A's own axis ₹0-14 (nominal 1969 rupees, one linear scale, ₹0 / ₹14 ticks): **₹3**
  (NIRMA'S SITE / OUTLOOK, 2017) and **₹3.50** (rose; OUTLOOK, 1997 / BUSINESS TODAY) BY SOURCE on "first" (a ₹3 tick on the ₹3.50
  trough), **₹13** (CHEAPEST / BRAND · 1969) on "kilo", ONE KILO · 1969 · BY SOURCE; **the ₹93 kilo on its OWN plate** (top right,
  never on the 1969 axis): a plain white pouch drops in on "mass-market", **₹93** (rose) on "ninety-three" · WHEEL 1 KG MRP · AS
  REPORTED 10 NOV 2026 · 2026 RUPEES · NOT ADJUSTED · NOT THE SAME PRODUCT OR PACK · 1969'S KILO ≈ 2× THIS / IN REAL TERMS · COMPUTED
  (1B's callback, with its subject and direction on screen: two rows);
  **the heaps** (bottom right, `Scaled(TintHeap)`, areas to scale, r ∝ √value): the kraft powder heap grows on "powder's" (> SOAPS +
  DETERGENTS **₹1,846 CR**), the white soda ash heap grows past it on "outsold" (SODA ASH **₹2,520 CR**, rimmed rose) · STANDALONE ·
  FY2025-26 · ANNUAL REPORT, 28 MAY 2026. Key figures 56 px caps at 1080p; every other text 20.1+ px caps at the landing (asserted;
  checks44 SMALL clean). Line 94: no new figure. From E(92) + 0.2 the closing rows right of the works: FOR EDUCATION ONLY / NOT
  FINANCIAL ADVICE (24 px caps) / EVERY FIGURE / DATED AND SOURCED (22 px caps), at 63-72 % of the height. A slow 0.6 % push-in to
  the end. The end captions are centred under the sheet (29.5 %).

- **Fixed after the coordinator's review (1 Jan 2027)**: the finale's ₹93 plate read "≈ 2× IN REAL TERMS · COMPUTED" under ₹93 with
  no subject (it could be read as "₹93 is 2×"): now two rows, **1969'S KILO ≈ 2× THIS / IN REAL TERMS · COMPUTED** (same 20 px caps;
  298 / 395 px wide in a 482 px column; `S7_REAL` a pair in the STAGE-4 BLOCK, asserted with the ratio's direction; rule 5 clean:
  no "that first kilo"); to make room the heaps, the sheet's bottom, the whole works and the closing rows moved down 20 px. facts.py
  rc 0, heroes44_s4 + make_beats 0 warnings, checks44 / clear44 436-453: 0, rule444 92-94: clean. Chunks c029-c030 re-rendered and
  spliced by `rechunk44.py` (341 s); `out/final_captions.mp4` burned again and `output/L044_nirma.mp4` re-encoded (crf 21) by
  film_spec; the mix and audio unchanged (decoded audio md5 of output/L044_nirma.mp4 and out/final_captions.mp4 identical before and after: 0309fc3a...); endcheck44 on output/L044_nirma.mp4, 436.58-452.5 s: the largest local edge 4.0 (the plain earth); duration
  452.57 s, 13,577 frames; noise_scan 0 / 1810; the description 4,113 bytes. Still: `scratchpad/r44s4/fix_finale.jpg` (448.5 s).

### Sound
- Effects (`finale._sound` re-voices the items' own cues by item class (`VOICE`) and adds placed cues; `make_sfx.py` synthesises THE
  SALT WORKS AT NOON and writes `audio/sfx.wav` (24-bit PCM) and `sfx_cues_final.json`): **171 cues** (216 built, 45 left out below
  0.012 by the word guard at **10 dB**, 19 turned down): works 45 (the works at noon under the film from the end of line 1: wind over
  the pans 150-900 Hz, a low air hum, 16 dB down under every spoken word, a far faint lap of brine only in the pauses; 12 s segments
  every 10 s), brush 47 (a brush of paint: plates lit, payoffs, ticks; at most one every 2 s: not on every hit), air 31 (camera
  glides; the lift-off), spray 10 (the stencils), paper 9 (files, cards), plate 5 (a tin plate set down), pump 5 (the diesel brine
  pump's slow thump at each turn, as the camera crosses the footbridge), sift 5 (heaps), paddle 3 (the steel paddle in powder), rake
  2, slide 2, **stamp 2** (a rubber stamp twice: A COURT-UPHELD EXEMPTION, 2D; WITHDRAWN, 6E; the other stamps silent), pour 1
  (powder into a wooden trough), lap 1 (brine into a pan), bag 1, hiss 1, **kite 1** (a far kite's call, once, in line 91's gap as the
  camera lifts off). (Review: Whisper heard "rubies" for "rupees" in lines 2 and 79 of the first mix: a wash of powder or brine never lies under a
  word with a "p" or a "b" now (left out), the bed breathes 16 dB down under words, and the score dips 12 dB under every word with a
  "p" or a "b".) The hook (line
  1) is the voice alone; no hits in the end screen; hits nudged into the gaps between words; no hit on a line's first word; no cash
  register, coins, siren, voices or crowd.
- Score (`make_score.py`, made in code): **"the salt works at noon": a rubab-like plucked lute figure (Karplus-Strong with a bright,
  short plectrum attack, a skin-bellied body near 250 / 900 Hz, under 2.9 kHz), a soft accordion-like reed pad (two dry reeds, a slow
  bellows swell, under 2 kHz) that swells at the chapter turns, a low tabla-bayan-like pulse on beats 1 and 3 (62 -> 88 Hz glide,
  under 700 Hz), a glassy two-operator shimmer only at the turns, in C Mixolydian at 82 bpm**: I bright and curious (C - Bb - F - C,
  the figure up and back in eighths), II (F - C/E - Gm7 - C), III curious (C - Gm7 - Bb - F, six notes a bar), IV steady and building
  (Fmaj7 - C - Bb - Csus4, the reed pad entering from line 54), V steady and building (C - F/C - Bb/C - C, the pad and the pulse),
  **VI a thoughtful turn to A minor with fewer notes** (Am - Fmaj7 - C - G: four notes a bar, the pulse on beat 1 only, the pad low,
  the same level); the finale: F under the lift-off (held 8 dB down: no swell), Dm7 on "first", G7sus4 on "outsold", **Cadd9 on
  "cost"** (448.17 s): a slow lute roll, a low C on the reed, a faint shimmer, 4 dB lower after the voice, faded over the last 3 s.
  Low-passed at 3 kHz (energy above 4 kHz 1.5e-7 of the total); 8 dB pre-duck, −20 dB above 650 Hz under every word, soft words −12
  dB, no new attack in the 0.45 s before a line. Not L025-L043's instruments, keys or tempi.
- Mix (`mix_final.py`: the skill's mix_soundtrack.py imported unedited, limiter at 0.78; `--music audio/score.wav --music-db -6
  --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4 --stems`) -> **−15.0 LUFS integrated, true
  peak −2.5 dBTP, LRA 2.7**; the ducked score stem −36.9 LUFS (felt, not followed). Per word (`word_mask44.py`, voice vs score +
  effects in 1-4 kHz): **0 of 1,332 words under 10 dB** (the closest 10.2 dB).
- Whisper medium.en (beam 5; soundfile -> numpy) on the FINAL mix, line by line (`mix_check44.py`, `scratchpad/L044/s4/
  mix_check_final.json`): mean 0.957 (the scorer counts number formats, "NERMA" for Nirma, "tons", "U.S." as misses), 58 of 94 lines
  at 0.97 or more; every line hears the same in the mix as in the bare voice except 2, 16, 46, 69 and 79: 16 "NERMA's" (medium's
  spelling of Nirma), 46 "WheelLasted" (two words joined), 69 "tons" (for tonnes): spellings, the same sounds; **2 and 79: "rubies"
  for "rupees"**. Under both words the effects are only the quiet works bed and the score and effects sit 30-40 dB under the voice
  (RMS in the window); Whisper hears "rupees" in the bare voice, in the voice through a -15 LUFS limiter / loudnorm / AAC chain, and in
  the raw sum of voice + ducked score + effects, and flips between "rupees" and "rubies" on the final mix with the crop (a test crop of
  line 79 heard "rupees", the full run "rubies"). Stage 4 removed every wash under a "p" / "b" word, breathed the bed 16 dB down under
  words and dipped the score 12 dB under "p" / "b" words; the flip remains a borderline consonant in the voice (which is frozen).
  The lines the brief asked for, on the final mix: **51** "That year, Curson by Patel told the magazine, I had backward integration
  in mind from day one." (= the bare voice; the name as accepted in stage 1; the captions read Karsanbhai), **62** "... three plants
  and a 30-mile railway. The prize was not disclosed." (= the bare voice: the voice's own "p"), **79** (above). No word sits under
  10 dB of score + effects.

### Continuity pass
- **U1-U5 payoffs**: scene.py now paints each from E(last) - 1.60 while the camera is still on station F (`ucheck44.py`: the board
  0 % in frame while it is painted; wholly in frame from about E + 0.37; the camera lands at E + 0.55), so no figure is
  ever seen typed letter by letter (U1's ₹13, U3's 38%, U5's ₹2,520 CR / ₹1,846 CR); U6 the same from the finale. Checked on the
  render (`out/review_turns.jpg`: U1-U6 whole as the camera lands; J2-J6).
- **2A's source row** (NUVOCO DRHP, 2021 · BUSINESS TODAY typed through "20", "202"): the file is now a `FileFolderLand`, so the row
  lands whole; rows without figures still type on. 3B's file has no figure in a typed row (its date is the header): unchanged. 3D's
  "38%" lands whole on its TinPlate ("??" before); the partial 38% the brief saw was U3's payoff typing on (fixed above).
- New contact sheets: `out/contact_ch02.jpg` (chapter II changed), `out/contact_ch06.jpg`, `out/contact_ch07.jpg`. checks44 and
  clear44 over **0-453 s: 0 findings each**; rule444 1-94: only the accepted RECREATION quotes (R1 17, R3 21, R4 26, R5 27, R6 32, R7
  35, R8 36, R9 51, R10 58, R11 61-62, R12 77, R14 86); make_beats 0 warnings.
- The cut: `camdump44.py` — camera and light identical (max difference 0) for frames 0-10,623 between the build that rendered
  chapters 1-5 and the final build; chapter 6's items appear only after the cut; items.py changed only at its END.

### Render and review
- `render_final.py` (detached with `nohup setsid`): 31 chunks of ~420-445 frames, a fixed cut at frame 10,624 (354.13 s, the 5 -> 6
  turn's mid-point), 1920x1080, crf 18. Chapters 1-5's 24 chunks in 2,653 s on 3 workers (while chapter 6 was built); the 7 chunks of
  chapter 6 and the finale in 741 s; joined losslessly and muxed with `audio/mix.m4a` -> **`out/final.mp4`: 13,577 frames, 452.57 s
  (7:32.6), 1920x1080, 30 fps, 880 MB**. After the review, chunks c024-c029 (chapter VI) were re-rendered and spliced in by
  `rechunk44.py` (860 s), and the audio re-muxed after the mix changes (stream copy). The chunks are deleted (`out/final_chunks.json`
  keeps the plan; `render_final.py` re-renders all 31 to join again).
- **Found and fixed on the render** (c024-c029 re-rendered): 6B's photo was two-thirds covered by its credit tag (the tag now lies
  under the print; the works and hills read); 6C's card header ran past the card (shortened to NIRMA LTD · RESULTS OF 5 NOV 2026);
  6D's WATER BODY label sat on the basin's outline (moved left of the basin); 6E's card header touched the card edge (wider card);
  6F's four plates touched rim to rim (smaller, further apart; the answer plate lower). checks44 / clear44 re-run over 354-453 s: 0;
  rule444 76-94: only R12 / R14; make_beats 0 warnings. **Found and fixed in the mix**: Whisper heard "rubies" for "rupees" (lines 2
  and 79) under a powder pour and a brine lap; washes under words with a "p" or "b" left out, the bed 16 dB down under words, the
  score 12 dB down under words with a "p" or "b" (line 79 now heard right; see the Whisper note for line 2).
- Reviewed on the render (seek-based frames): `out/review_sheet24.jpg` (24 evenly spaced), `out/review_turns.jpg` (U1-U6 landing and
  leaving, J2-J6, the lift-off, the landing), `out/review_stations.jpg` (1A frame 0 and landed, 1B, 1C, 2A, 2D, 3D, 3E, 4C, 4F, 5A, 5C,
  5E, 6A-6F, the finale's lines and last frame), `out/review_land.jpg` (before / after each VI and finale landing word: "?" before,
  the figure at once, never an in-between value), 1080p frames of 6A, 6B, 6D, 6F and the finale. **End screen measured**
  (`endcheck44.py`, the right 40 %, full height, every 0.5 s from 436.58 s): only the dry earth: the largest local edge 4.0
  luminance levels on `out/final.mp4` and 4.1 on `out/final_captions.mp4` (type gives 100+); the end captions stay left of 58 %
  (`out/review_end.jpg`).
- Captions: `burn_captions_end.py` (the skill's highlighter style, imported unedited; end-screen chunks centred under the sheet at
  29.5 % and kept left of 58 %; a figure never split from its unit; names never split: Karsanbhai Patel, Hindustan Lever, Searles
  Valley Minerals, Indian Institute of Science, Prahalad and Hart, Business Today, Nuvoco Vistas) -> **`out/final_captions.mp4`**
  (746 MB, 13,577 frames; burned again after each fix pass, 1,187 s on 3 workers the last time; the burner's parts deleted);
  `out/captions.srt` (228 cues; the text is script.json's: Karsanbhai (the voice says "Kursunbhai"), ₹533 crore, ₹3.50, LAB, COVID,
  years as written; `out/review_captions.jpg`). `tools/noise_scan.py out/final_captions.mp4`: **0 / 1810**.

- md5 after stage 4 (final, after the review fix): facts.py a57fa7a4b3b1070863ba7fa7e8921f1c, items.py ceb1a7586311ba911b661d28d13f7b2a, script.json 1e3198294953c6ca39f6f196ee10319a, scene.py 101de28f48960dd16f3e877b8da80799, chapters/ch02.py 42ee182c265cdbe8e8d7650dae97cea6, chapters/ch06.py 40004733ec400fe4d6f8a34de1f01d02, chapters/finale.py b837c20b34d08eb72bc64ac61f061508, make_sfx.py d435a80b0f25b5158ee79295211a0c1d, make_score.py d42246e699ac6dfbfcf8f9ca678413f9, audio/narration.m4a 64239551baac39aab7d23f7fdf1e43c9 (narration.m4a unchanged).

### Thumbnail and pipeline
- Compared at 540 px wide (`scratchpad/L044/s4/thumbcmp.png`): (a) 1A at **14.3 s** (everything landed and still: both troughs, ₹3.50
  / ₹3 BY SOURCE with their sources, ₹13 CHEAPEST BRAND · 1969, ≈ ¼ · 23–27% · COMPUTED, CHEAP — AND STILL IN BUSINESS?; before the
  frame-fixed disclaimer) and (b) the finale's landed composition at 449.0 s (six figures and many 20 px rows on the left half, the
  right 40 % bare earth: small at phone size). `tools/film_thumb.py` takes a long film's frame as is. **Chosen: (a) at `thumb_t`
  14.3**: big type, one clear contrast (₹3 / ₹3.50 vs ₹13 on one axis), the story's first promise (the title's "From a Bicycle ...");
  no person, no logo, no pack design, nothing mid-move, no "?". `output/L044_nirma_thumb.png` 1324 x 745, 1.70 MB (< 2 MB), looked
  at, at 540 px.
- `python3 tools/film_spec.py films/L044_nirma` (run again after the last description trim) -> `pipeline/specs/L044_nirma.json` (94
  spoken scenes + one photo scene: `assets/photos/searles_mineral_facility_trona.jpg`, whose `.json` gives upload.py the credit:
  "Searles mineral facility Trona (...) by Mds08011, CC BY 4.0 (licence link), Commons link"; the recreations line is in the
  description), `output/L044_nirma.mp4` (re-encoded crf 21 from the captioned master: 401 MB, 13,577 frames, 452.57 s),
  `output/L044_nirma_thumb.png`, `output/L044_nirma_chapters.txt`: **15 chapters, the first at 0:00, the shortest 11 s**: 0:00
  Nirma's 1969 kilo: ₹3 or ₹3.50 vs ₹13, in real terms · 0:36 Four open questions · 0:50 A premium-only market, 1959-1969 · 1:36
  Cheap by design: door to door · 1:49 How it was cheaper: pack, selling, process, rules · 2:39 The giant's answer: Wheel · 3:14
  Market share: two dated snapshots · 3:39 Making the ingredients: LAB and soda ash · 4:39 Soda ash in California · 4:53 Cement:
  Nimbol, Lafarge India, Nuvoco · 5:26 FY2025-26: soda ash outsells the powder · 5:55 What cheap costs: cheaper rivals (11 s) · 6:06
  **US write-down, phosphates and a withdrawn demerger** (retitled: it holds lines 79-86) · 6:53 Four observations, not advice · 7:16
  Back to the first kilo. meta.json's description: dated for the air date (FY2025-26 annual report of 28 May 2026; results of 5 Nov
  2026; the ₹93 Wheel 1 kg MRP "as reported on 10 Nov 2026"; Nuvoco FY2025-26 reported 12 Oct 2026); the US business named
  (Searles Valley Minerals, bought Dec 2007; its own FY2025-26 turnover ₹2,371 crore and loss ₹211 crore; causes in the company's
  words); the demerger proposed 15 Apr 2026 and withdrawn 25 Aug 2026 ("change in business priorities"); IISc general, not about
  Nirma's formula; ~₹879 crore COMPUTED; the recreations and map notes; sources with dates; "For education only. Not financial
  advice."; no "now", "today", "current" or "this year" (asserted in make_meta44.py). Measured as `pipeline/upload.py`
  `build_body(spec, chapters=<chapters.txt>, privacy="private", publish_at="2027-02-15T18:00:00Z")` builds it (run from
  `pipeline/`; `desc_measure44.py`): **4,113 bytes** (the localized ones 1,171-4,674; P01's credit line is in it).
- Disk: the 720p drafts deleted at the start; the render chunks deleted once `out/final.mp4` was final; the burner's parts deleted.
  Kept: `out/final.mp4`, `out/final_captions.mp4`, `out/captions.srt` and the small review files (review_*.jpg, contact_ch0*.jpg).
  No job left running.

### Unsure (stage 4)
- **The finale's end framing is its own**: the whole works is small (400 px wide) under a tin sheet that holds the six key figures at
  56 px caps; "the whole salt works small behind" is read as the world beside / below the composition (as L043's godown), so the
  stations' objects stay visible and the sheet's figures stay big.
- **"THE SAME INTEGRATION, ABROAD"** (the brief's plate 3) types three words of line 90 ("the same integration"): plate 3 reads
  INTEGRATION: A SHIELD / AT HOME, A RISK ABROAD. Likewise 6C's date stamp reads DATED · RESULTS OF 5 NOV 2026 (not "AS OF THE
  NOVEMBER 2026 RESULTS", line 83's words) and the finale's ₹93 reads WHEEL 1 KG MRP · AS REPORTED 10 NOV 2026 (not "A MASS-MARKET
  KILO", line 92's words); the pouch's tag is left off.
- **6B / 6C split the US bill**: lines 79-80 at 6B (the write-down pans, P01, the two plates), 81-83 at 6C (the pans again with the
  provision, the reasons card, the stamp) so no station carries more than 3 lines; the FY26 pans reappear pale in 6C.
- **P01 is shown twice** (5A and 6B), with its credit on screen both times; the description credit is one line (upload.py reads
  assets/photos/searles_mineral_facility_trona.json: creator Mds08011, CC BY 4.0, the Commons link).
- **The bayan and the reed are synthesis**: the score is quiet (the ducked stem −36.9 LUFS) so every word keeps 10 dB over score +
  effects; nobody has listened to it by ear (this machine has no speakers): judged by the per-word measure, Whisper and its spectrum.

## Done (stage 3, 1 Jan 2027 UTC)

- `chapters/ch04.py` (IV · MAKING THE INGREDIENTS) and `chapters/ch05.py` (V · TWO COUNTRIES AND CEMENT), below. Hero / typed of
  lines 48-75 (`heroes44_s3.py`: typed strings built from facts.py; RECREATION quotes described, not copied; id / text / spoken /
  gap_after of all 94 lines asserted unchanged against `script_voiced.json`; fact_notes untouched); `make_beats.py`: **0 warnings**.
  The frozen voice files' md5s re-checked OK (`md5sum -c ../../tools/long_film/L044/voice_hash.txt`).
- **facts.py: a STAGE-3 BLOCK** (`insert_block44_s3.py` + `facts/stage3_block.py`, between `# >>> STAGE-3 BLOCK BEGIN` / `# <<<
  STAGE-3 BLOCK END`, above the "later stages" line; the MODEL, FILM and STAGE-2 BLOCKS untouched: the script asserts everything
  outside the block equals stage 2's md5 6f2cd811...). **md5 of facts.py after stage 3: 4612a10a4470b556ac3fb92d0063c58c** (= stage 4's protected base;
  `insert_block44_s4.py` is READY with it). It holds every on-screen string of IV-V, computed and asserted (`S4A_*` .. `S4F_*`,
  `S5A_*` .. `S5F_*`; RECREATION lines by `_q2`: the 1997 quote, "including its competitors", Nirma's 2007 timeline entry), the
  pan segments `S5E_SEGS` (name, ₹ crore, pans = ₹ crore / 100, share COMPUTED; their sum asserted = 70.91 pans = ₹7,091 crore),
  the EV conversion (`$1.4 BN × ₹67.2 PER $` = ≈ ₹9,400 CRORE, asserted against `lafarge_rs_crore`), and
  `PAYOFF_OVERRIDE.update({5: ...})`: U5 = CLOSED · V · STANDALONE · ANNUAL REPORT, 28 MAY 2026 / SODA ASH ₹2,520 CR / SOAPS +
  DETERGENTS ₹1,846 CR (stage 1's draft said "POWDER AND SOAP" and carried no report date). U4 keeps stage 1's draft. No figure is
  typed by hand in the chapters.
- `items.py`: new items at the END only (the docstring lists them): `load_maps` / `CoastMap`, `PanBeds`, `TintHeap`, `Drum`,
  `PanGrid` (rows or columns, true-to-scale segments), `CementBags`, `StakeRing`, `MonthTicks` (spare), `FileFolderLand` (rows with a
  figure land at once). `maps44.json` (new, in the film folder, commit it): coastlines from Natural Earth 1:50m LAND polygons
  (public domain, via world-atlas@2, ISC), LAND ONLY (no border of any country or state is drawn), built by `map44.py`.
  **Chapters I-III draw exactly as before**: frames at 0, 2.5, 14.5, 40, 85, 100, 130, 150, 175, 200, 214, 216.9, 218.0 s rendered
  at 1080p from a scratch copy with stage 2's facts.py / items.py / script.json and from the stage-3 film are pixel-identical (max
  difference 0; `pixdump44.py` / `pixcmp44.py`, re-run after the last items.py change). scene.py and ch01-ch03 unchanged.
- **Photo P01** (5A): "Searles mineral facility Trona" by Mds08011, **CC BY 4.0**, Wikimedia Commons, 22 May 2023, fetched with
  its licence from the Commons API (extmetadata) in two tries; LOOKED AT: plant buildings, desert hills, parked pick-ups, power
  lines, no person as the subject; the two company signs at the right are CROPPED OUT (crop 0.05-0.70 across, 0.40-0.74 down);
  repo copy `assets/photos/searles_mineral_facility_trona.jpg` + `.json` (the spec's file name, lower case like the others), film
  copy `assets/photos/P01_searles_mineral_facility_trona.jpg`, prepped by `prep_assets.py` (grade natural); on screen with its credit
  on a manila tag (PHOTO: MDS08011 · CC BY 4.0 / TRONA, CALIFORNIA, 22 MAY 2023). photos.json and credits.md updated.
- `photos.json` `recreations` R9 (4B, the 1997 quote), R10 (4E, "including its competitors"), R11 (5A, Nirma's 2007 timeline entry);
  `credits.md` (draft) updated: P01, the map data, R9-R11, the new drawn objects. `LAYOUT.md`: IV and V rewritten as built.
- md5 after stage 3: facts.py 4612a10a4470b556ac3fb92d0063c58c, items.py 2559a26b5607cf7fd00000b05827a80f, chapters/ch04.py 6b609f1f37212cc928df264f9bfea9da, chapters/ch05.py 917b50062564302d1a9fbbf3bf7b101c,
  script.json 228cf7a45887212f926869c7f11eb410, maps44.json 19b6cccb9096f3c976276f08309f2913; scene.py 50332534... and chapters 1-3 unchanged; narration.m4a
  64239551baac39aab7d23f7fdf1e43c9 unchanged.

### What chapter IV contains (`chapters/ch04.py`, row 4, y 9,000, running LEFT, 4A at x 27,000 ... 4F at 0)

- **4A (48-50) 1987 – 1997 · A WIDER RANGE**: a year rail painted along the bottom of the pan by the bund (a tick a year; names
  above, years below): a plain white carton (tag CAKE) drops at 1987 on "cake" (DETERGENT CAKE; 1987 turns rose on "eighty-seven"),
  another (SOAP) at 1990 on "soap" (BATHING SOAP; 1990 on "ninety"); SOURCE: NIRMA'S TIMELINE (WEBSITE) on "timeline"; line 49: a
  rose stamp **LISTED · BSE · 4 APR 1994** on "listed" (A DATE ONLY · NUVOCO DRHP, 2021; 1994 on "ninety-four"); line 50: TWO
  SEPARATE PANELS, laid out pale ("?") from arrival, never one axis: **15–20** PACKETS EACH DAY · 1969 · AS TOLD BY BUSINESS TODAY
  (II's figure, with its 20 small pouches: 15 solid, 5 outlined) and **OVER 7 LAKH** ("seven", nth=1) TONNES EACH YEAR ("tonnes") ·
  DETERGENT SOLD · 1997 · OUTLOOK, 18 OCT 1997 (a heap grows on "tonnes"); a dashed rose line from 1997 up to it; TWO PANELS · TWO
  UNITS · NOT ONE SCALE.
- **4B (51-52) THE PLAN · IN HIS WORDS**: Karsanbhai Patel's ONLY quote on a RECREATION card lying face down (KARSANBHAI PATEL / TO
  OUTLOOK on its back; no likeness) that flips on "had": “I had backward integration in mind from day one.” (KARSANBHAI PATEL, TO
  OUTLOOK · 18 OCT 1997 / RECREATION · REAL WORDS · OUTLOOK, 18 OCT 1997), marked on "backward"; a plain pouch (POWDER) and two
  pale heaps (its inputs); line 52: the heaps turn solid and rose arrows draw BACKWARD from the pouch to them on "Backward";
  BACKWARD INTEGRATION painted and **= OWNING THE INPUTS** stencilled on "making" (rule 5: not "making your own raw materials").
- **4C (53-54) TWO INPUTS · ONE POWDER**: a plain steel drum (tag LAB on "L-A-B") and a white heap (tag SODA ASH on "soda"), rose
  arrows into a plain pouch (POWDER): BOTH GO INTO ITS SOAPS + DETERGENTS · NIRMA LTD · ANNUAL REPORT, 28 MAY 2026 (the report's
  "integrated operations" line; "linear alkyl benzene" is spoken, never typed: rule 5); line 54: a Gujarat inset (coastline only,
  places approximate): **ALINDRA** lights on its word with a plant pictogram and a dashed leader to its label block (LAB PLANT · 1997
  · NIRMA'S TIMELINE / **BUILT IN 18 MONTHS** on "eighteen" / MAP: NATURAL EARTH · PLACES APPROXIMATE); three generic pictogram
  figures ink on "engineers" (PLANT BUILDERS · GENERIC FIGURES: many hands, no likeness).
- **4D (55-57) SALT PANS · SODA ASH, chapter IV's revealing move**: the camera arrives pushed in (zoom 1.22) on THIS world's own
  pans: six beds marked out on the salt flood with brine and crystallise white, a rose line runs round them (KALATALAV / SODA ASH +
  SALT WORKS · 1997 / NIRMA'S TIMELINE / THESE PANS: A GENERIC DRAWING); on line 56 it pulls back to the station: a salt heap (a
  dashed rose line from the pans) and a grey limestone heap with rock lumps, rose arrows into a white soda ash heap: **SALT +
  LIMESTONE → SODA ASH** (Jaldi, rose, on "limestone") · THE GUJARAT ROUTE · GENERIC DIAGRAM; line 57: a tin plate set down as the
  camera lands, with a plant pictogram: PORBANDAR / **2005** ("five") / SAURASHTRA CHEMICALS / BOUGHT: MORE SODA ASH / NIRMA'S
  TIMELINE / SEBI OPEN OFFER, JUL 2005. Visibly distinct from V's natural soda ash (pans and heaps vs a desert works photo; "THE
  GUJARAT ROUTE" vs "SODA ASH, NATURAL · NOT FROM SALT + LIMESTONE").
- **4E (58-59) FIRST ITSELF · THEN OTHERS**: Nirma's words on a RECREATION card (“In the beginning industrial products catered to
  captive consumption, however later on started serving other sectoral players including its competitors.” · NIRMA LTD ·
  INDUSTRIAL PRODUCTS (WEBSITE) · RECREATION · NIRMA.CO.IN · READ 31 DEC 2026), marked on "supplied" and "competitors"; a soda ash
  heap in the middle: to a plain pouch on the left (CAPTIVE USE, rimmed rose on "supplied"), later to two plant pictograms on the right
  (OTHER MAKERS on "others"; the second rimmed rose on "competitors"); line 59: the capacity plate (set down pale on arrival) lights:
  **4,000 TONNES** ("four") · EACH DAY · SODA ASH · KALATALAV + PORBANDAR · THE COMPANY SAYS · UNDATED PAGE · NIRMA.CO.IN · READ 31
  DEC 2026 (rule 5: EACH DAY, not "a day"; LAB 75,000 t/yr is SECOND: left out).
- **4F (60) ITS OWN INPUTS · 1997 – 2005**: the Gujarat inset again, its three plants lit one after another (ALINDRA · LAB · 1997,
  KALATALAV · SODA ASH · 1997, PORBANDAR · SODA ASH · 2005; PLACES APPROXIMATE), a dashed rose route leaving the coast westward on
  "abroad" (ABROAD?); plate C (pale letter, lit lines): SODA ASH IN CALIFORNIA? · HALF AN ANSWER: · ITS OWN INPUTS · THE REST:
  CHAPTER V; NEXT: V · TWO COUNTRIES AND CEMENT and the rose arrow out LEFT; Veil 0.30 at E(60) + 0.1; then scene.py's turn (U4,
  stage 1's draft: CLOSED · IV · INGREDIENTS / LAB · SODA ASH · SALT PANS / ITS OWN RAW MATERIALS; the canal; J5).

### What chapter V contains (`chapters/ch05.py`, row 5, y 12,000, running RIGHT, 5A at x 0 ... 5F at 27,000)

- **5A (61-62) THE SECOND COUNTRY · 2007**: a route map on a tin sheet (Natural Earth land only; ROUTE SCHEMATIC / MAP: NATURAL
  EARTH): a dashed rose route draws from GUJARAT over Asia and the Pacific to **TRONA, CALIFORNIA** through line 61 (the label on
  "California"; SODA ASH, NATURAL / NOT FROM SALT + LIMESTONE on "Natural"); Nirma's own 2007 timeline entry on a RECREATION card
  (R11: “Acquisition of Searles Valley Minerals Inc., US, with product portfolio like natural Soda ash and Boron”; it carries the
  company's three-word name, which may not be typed while line 61 says it: rule 5), marked on "Searles" and "Natural"; a tin plate:
  **27 DEC 2007** ("seven") · COMPLETED · NIRMA AR, AOC-1 · **3 PLANTS** ("three") · ARGUS · TRONA · WESTEND · **30-MILE RAILWAY**
  ("thirty-mile"); a rose stamp **TERMS NOT DISCLOSED** on "disclosed" (no invented price); ONEINDIA, 27 NOV 2007 · PROGRESSIVE
  RAILROADING, 11 DEC 2007; the photo P01 (the desert works) with its credit tag.
- **5B (63) THE SHARES · DATES ONLY**: IV's listing file (NIRMA LTD · EQUITY SHARES · DATES ONLY: LISTED · BSE · 4 APR 1994);
  **28 MAR 2012** lands on "twelve", DELISTED · BSE + NSE types on "delisted", a rose stamp DELISTED · 28 MAR 2012 lands; PRIVATE /
  AGAIN, laid out ghost-pale, stencilled rose on "private"; NUVOCO DRHP, 2021 · NO PRICES SHOWN.
- **5C (64-67) CEMENT · 2014 – 2021**, separate labelled panels (never one axis), pale ("?") from arrival, with the unit 1 BAG = 1
  MMTPA · MILLION TONNES EACH YEAR (rule 5: not "a year"; MMTPA, as the research's glossary: MTPA means tonnes a year): NIMBOL ·
  2014 · **2.3 MMTPA** ("three") · GREENFIELD PLANT with 2.3 plain kraft bags (the third cut to 0.3, a dashed outline) · NUVOCO DRHP
  · CW, OCT 2026; LAFARGE INDIA · 2016 · **≈ 11 MMTPA** ("eleven") · 3 PLANTS + 2 GRINDING STATIONS with 11 bags · LAFARGEHOLCIM, 11
  JUL 2016; line 66: **EV ≈ $1.4 BN** ("four") · EV = ENTERPRISE VALUE · LAFARGEHOLCIM, 11 JUL 2016 -> **≈ ₹9,400 CRORE** ("nine") ·
  $1.4 BN × ₹67.2 PER $ · COMPUTED · 2016 AVERAGE RATE; line 67 (a rose arrow from the Lafarge panel): NOW: NUVOCO VISTAS ·
  RENAMED 2017 · OWNER: NIYOGI ENTERPRISE · THE FOUNDER'S COMPANY · 2019-20 · NUVOCO DRHP, 2021 and a rose stamp **LISTED · 23 AUG
  2021** on "listed" (a DATE only; BUSINESS TODAY, 23 AUG 2021).
- **5D (68-69) PHARMA, 2024 · CEMENT, FY2025-26**: a painted ring fills rose to **74.87%** on "control" (A STAKE HELD; screen only,
  no share talk): PHARMA INGREDIENTS · ALIVUS LIFE SCIENCES · FORMERLY GLENMARK LIFE SCIENCES · HELD SINCE 6 MAR 2024 · NIRMA AR
  2025-26 (AOC-1); four plain drums (INGREDIENTS · GENERIC DRUMS); the third cement panel, separate and dated: **27 MMTPA**
  ("twenty-seven") · NUVOCO · CEMENT · NUVOCO · FY2025-26 (REPORTED 12 OCT 2026) · 14 UNITS · FREE PRESS JOURNAL with 27 kraft
  bags set down; HELD VIA THE FOUNDER'S COMPANY · 1 BAG = 1 MMTPA. (LAYOUT planned this panel at 5C; it sits at 5D because the camera
  cannot go back to 5C between lines 68 and 69 and then whip 10,800 px to 5E.)
- **5E (70-74) FY2025-26 · BY BUSINESS, chapter V's revealing move**: the camera arrives pushed in (zoom 1.12) on a plain annual
  report file (NIRMA LTD · ANNUAL REPORT 2025-26 / BOARD'S REPORT DATED 28 MAY 2026, landing on "twenty-six") and the consolidated
  plate (**₹12,005 CRORE** on "twelve" · CONSOLIDATED · FY2025-26 · THE GROUP, INCL. US AND PHARMA · ANNUAL REPORT, 28 MAY 2026); on
  line 72 it pulls back while 71 small salt pans are dug in a wave: **₹7,091 CRORE** ("seven") · STANDALONE · FY2025-26 · THE INDIA
  COMPANY = 71 PANS · ANNUAL REPORT, 28 MAY 2026, and **1 PAN = ₹100 CRORE OF SALES A YEAR** stencilled where first used; line 73:
  the pans (4 deep, filled column by column, so each business is a band; 70 full pans + one 91% full) fill TRUE TO SCALE, a pan shared
  by two businesses split in proportion: soda ash 25.2 pans white from "Soda" (**SODA ASH ₹2,520 CR · 36%** on "twenty"), soaps and
  detergents 18.46 pans kraft from "Soaps" (**SOAPS + DETERGENTS ₹1,846 CR · 26%** on "forty-six"), then LAB 11.3 (grey), caustic
  soda 6.92 (pale brine), salt 4.94, other 4.09 (LAB 16% · CAUSTIC SODA 10% · SALT 7% · OTHER ≈ 6% · SHARES: COMPUTED · STANDALONE);
  line 74: the powder heap (kraft) is there, the soda ash heap (white, areas to scale) grows past it on "overtaken", the soda ash pans
  rimmed rose, **THE INGREDIENT OUTSELLS THE POWDER** stencilled (rule 5), ₹2,520 CR > ₹1,846 CR · STANDALONE · FY2025-26 · HEAP
  AREAS TO SCALE. Held about 1.0 s after the heap has grown (line 74 is 1.8 s; see Unsure).
- **5F (75) QUESTION C · ANSWERED**: a NEW small tin plate C · SODA ASH IN CALIFORNIA? · **OWNING ITS RAW MATERIALS** (rose tick) ·
  AT HOME, THEN ABROAD, landing as the camera arrives (L(75) - 0.2; the camera arrives at L(75) - 0.15 so the 1.26-s line gets about
  1.6 s of answer before the turn); 1C's plate D (CHEAP: DID IT LAST?) lights on "cheap"; NEXT: VI · WHAT CHEAP COSTS and the rose
  arrow out RIGHT; Veil 0.30 at E(75) + 0.1; then scene.py's turn (U5 with the override, the canal, J6, the VI placeholder).

### Checked (stage 3; final code, final timing, words.json)

- `out/contact_ch04.jpg` (a still per line + 222.2 cake, 228.3 stamp, 254.0 pushed in, 256.2 beds flooding, 257.6 pull-back,
  267.6 others, 275.0 route) and `out/contact_ch05.jpg` (a still per line + 281.5 route drawing, 288.4 stamp, 318.9 ring, 331.0
  push-in, 336.8 pull-back, 338.5 pans dug, 343.0 soda ash filled, 349.8 overtaken, 351.2 answer tick); `out/strips_ch04.jpg` (3F ->
  U3 -> the canal -> J4 -> 4A; every station move; the 4D pull-back; 4F -> U4 -> J5 -> 5A) and `out/strips_ch05.jpg` (J5 -> 5A, every
  move, the 5E pull-back, 5E -> 5F, 5F -> U5 -> J6 -> the 6A placeholder): the joins are clean; whips pass heaps, drums, baskets,
  tarpaulins. 1080p frames (`scratchpad/L044/s3/hd/`, `hd2/`: 234.0, 239.3, 252.6, 256.7, 262.3, 272.9, 276.6, 288.7, 293.1,
  316.4, 326.4, 331.0, 348.2, 350.5, 352.2): the map labels read (GUJARAT, ALINDRA, KALATALAV, PORBANDAR, ABROAD?, TRONA, CALIFORNIA;
  no border drawn), the pans read as salt pans, the bags as plain kraft bags, the drums as plain drums, the photo as a desert works;
  every card quote is word for word (asserted by `_q2`) with its source and date; every COMPUTED / CONSOLIDATED / STANDALONE / dated
  label sits where its figure shows; **the pan grid counted**: soda ash 25.2 pans (6 full columns + 1 pan + 0.2), soaps and
  detergents 18.46, LAB 11.3, caustic soda 6.92, salt 4.94, other 4.09 = 70.91 (71 pans, the last 91% full; the last column holds 3).
- The 720p drafts with the voice **`out/draft_ch04.mp4`** (216.5-280.6 s, 1,923 frames, 259 s on 3 workers) and
  **`out/draft_ch05.mp4`** (276.5-356.2 s, 2,391 frames, about 300 s; re-rendered after the two fixes below), frames before / after
  11 + 20 landing words (`out/draft_ch04_frames.jpg`, `out/draft_ch05_frames.jpg`): "?" (or nothing) before each word, the figure at
  once, never an in-between value (1987, 1990, 1994, 1997, OVER 7 LAKH, the card flip, ALINDRA, 18 MONTHS, 2005, 4,000 TONNES, 27
  DEC 2007, 3 PLANTS, 30-MILE, 28 MAR 2012, 2.3, ≈ 11, $1.4 BN, ₹9,400, 23 AUG 2021, 74.87%, 27, ₹12,005, ₹7,091, ₹2,520, ₹1,846).
- `checks44.py films/L044_nirma 217 356 0.25`: **0 findings**; `clear44.py films/L044_nirma 217 356 0.25` (24 px; now also counting
  the pan grid and the bags as bars): **0 findings**; `rule444.py films/L044_nirma 1 75`: clean but for the accepted RECREATION quotes
  (R1 17, R3 21, R4 26, R5 27, R6 32, R7 35, R8 36, R9 51, R10 58, R11 61-62); `make_beats.py`: **0 warnings**; `facts.py`: every
  assert passes; voice md5s OK; chapters I-III pixel-identical.
- **Fixed after the passes**: the brief's "no dashed outlines on arrival" (4A's panels, 4D's and 4E's plates first arrived as dashed
  spots: now pale plates with "?" digits, set down as the camera lands); 4B's right half was empty during line 51 (the two inputs lie
  pale from arrival); 4C's map labels collided (GUJARAT under Alindra's plant; a label block on the salt with a dashed leader now);
  4D's long Kalatalav label ran under the soda ash heap (four rows), the route label was a cut ghost in the push-in frame (hidden
  until its word), the arrows crossed the SALT / LIMESTONE tags (they start under the tags); 4E's flow read as plant -> plant (the
  heap feeds the pouch on the left and the makers on the right); 4F's heading was under the map sheet (smaller map, lower); SMALL rows
  (SEBI OPEN OFFER, THE COMPANY SAYS, COMPLETED · NIRMA AR, COMPUTED · 2016 AVERAGE RATE, FORMERLY GLENMARK LIFE SCIENCES, U5's kicker)
  widened or reworded; the bags were drawn under their plates (z); 5A's photo tag covered half the photo (a small tag on the sky) and
  its card ran past the 74 % line; Hawaii sat under SODA ASH, NATURAL (islands under 1.5° dropped from the route map); 5D's plate hid
  the heading and its lower half was empty (drums); 5E's payoff ran off the frame (one line in Cambay), the kraft heap looked white
  (tinted), the report file's date row was hidden (one row) and its header ran past the label; 5F's tick crossed the plate edge;
  make_beats flagged "28 MAY 2026" typed and spoken in line 70 (BOARD'S REPORT DATED 28 MAY 2026); the legend swatches sat 12 px from
  their labels (clear44 BAR). **In the V draft**: the file rows typed on letter by letter, so 28 MAR 2012 passed through "28 MAR 201"
  (FileFolderLand: rows with a figure land whole; 5B and 5E), and 5B's right half was empty until "private" (PRIVATE AGAIN laid out
  ghost-pale): the V draft was re-rendered.

- **Fixed after the coordinator's review (1 Jan 2027)**: every map label now has a paper-coloured knock-out halo (`CoastMap(halo=14)`,
  about 6 px at 1080p) and sits at least 9 px inside the map's inner frame (measured per label); 4F uses a closer Gujarat window
  (`gujarat2` in maps44.json) with ABROAD? as a map label and PLACES APPROXIMATE moved to the bottom right; 5A's GUJARAT label moved
  above its dot (it sat on the inner frame), TRONA's block lifted, the map note on one line at the top left (clear of the route);
  TERMS NOT DISCLOSED is midway between the 27 DEC 2007 plate and the photo (flatter, size 80; the photo 45 world px lower), about
  30 px clear of each; 5E's legend line has a swatch before LAB, CAUSTIC SODA, SALT and OTHER in their pans' colours (the " · "
  separators replaced by the swatches; same words). Checks re-run: checks44 0, clear44 0 (217-356), rule444 1-75 clean but for the
  accepted quotes, make_beats 0, chapters I-III pixel-identical; facts.py and script.json unchanged. The 720p drafts predate these
  three layout fixes (stills: out/f0276.60.jpg, f0284.00.jpg, f0288.60.jpg, f0350.30.jpg; contact sheets re-rendered).

### Unsure (stage 3)

- **5C / 5D split**: LAYOUT planned Nuvoco's 27 MMTPA panel at 5C (64-67, 69); it is the third panel at 5D with pharma (68-69), next
  to its source and dated; the three cement panels are still separate, labelled and dated, never one axis.
- **Units**: the brief wrote "Lafarge India ≈ 11 MTPA"; the research's glossary defines MTPA as tonnes a year and MMTPA as million
  tonnes a year, and LafargeHolcim's "around 11 million tonnes per annum" is 11 MMTPA: the screen says ≈ 11 MMTPA.
- **"OWNER: NIYOGI ENTERPRISE · THE FOUNDER'S COMPANY · 2019-20"** and "HELD VIA THE FOUNDER'S COMPANY": from the DRHP (Niyogi bought
  the shares from Nirma Ltd on 30 Apr 2019 and 7 Jan 2020); the screen does not say whether Nirma Ltd still holds any Nuvoco shares.
- **"SODA ASH, NATURAL · NOT FROM SALT + LIMESTONE"** (5A) contrasts Nirma's own "natural Soda ash" with line 56's route; the research
  does not describe SVM's process, so nothing more is claimed (not "mined").
- **Generic pictures**: 4B's two input heaps, 4C's drum, 4E's plant pictograms, 5D's drums (INGREDIENTS · GENERIC DRUMS) are drawn
  stand-ins, labelled GENERIC where they could be read as fact. 4D's pans are this world's (THESE PANS: A GENERIC DRAWING).
- **Maps**: land polygons only (Natural Earth), so no border is drawn at all; places are approximate (my own placement of Alindra,
  Kalatalav and Porbandar on the coast outline; Trona from the photo's GPS); the route is schematic (it bulges north over the
  Pacific).
- **5E's hold**: "overtaken" lands 0.9 s into line 74 and the camera leaves at E(74) (the gap before 75 is 0.6 s; 5F's answer needs
  the 1.26-s line): the grown heap and the stencil are on screen about 1.0 s; stage 4 may judge it on the full render.
- **FileFolder type-on** (stage 2's item, kept for I-III): 2A's row "NUVOCO DRHP, 2021 · BUSINESS TODAY" types on letter by letter
  ("20", "202"...) at L(23) + 2.6 s; IV-V use FileFolderLand. Stage 4 may decide whether 2A needs it (it would change chapter II).
- **The payoff boards type on letter by letter too** (scene.py's PayoffBoard): U5's "₹2,520 CR" / "₹1,846 CR" (and U1's "₹13", U3's
  "38%") show partial figures for a few frames while the camera is still gliding in; stage 4's continuity pass (starting PayoffBoard
  earlier, as stage 2 noted) would have them whole before the camera lands.

## Done (stage 2, 1 Jan 2027 UTC)

- `chapters/ch02.py` (II · CHEAP BY DESIGN) and `chapters/ch03.py` (III · THE GIANT'S ANSWER), below. Hero / typed of lines 23-47
  (`heroes44_s2.py`: typed strings built from facts.py; RECREATION quotes described, not copied; id / text / spoken / gap_after of
  all 94 lines asserted unchanged against `script_voiced.json`; fact_notes untouched); `make_beats.py`: **0 warnings**. The frozen
  voice files' md5s re-checked OK (`md5sum -c ../../tools/long_film/L044/voice_hash.txt`).
- **facts.py: a STAGE-2 BLOCK** (`insert_block44_s2.py` + `facts/stage2_block.py`, between `# >>> STAGE-2 BLOCK BEGIN` / `# <<<
  STAGE-2 BLOCK END`, above the "later stages" line; the MODEL and FILM BLOCKS untouched: the script asserts everything outside the
  block equals stage 1's md5 0b9488d3...). **md5 of facts.py after stage 2: 6f2cd8112f09c491118b399e4c12f729** (= stage 3's protected
  base). It holds every on-screen string of II-III, computed and asserted: `_q2` (a RECREATION line must stand word for word in the
  research docstring), `S2A_*` .. `S2F_*`, `S3A_*` .. `S3F_*`, `_s97` / `_s01` (MARKET_SHARE rows), and `PAYOFF_OVERRIDE.update({3:
  ...})`: U3 = CLOSED · III · THE ANSWER / WHEEL · DECENTRALISED · COSTS REBUILT / LEVEL BY c.2001: 38% EACH (stage 1's draft "40%
  (1997) → 38% EACH (c.2001)" joined two different measures with an arrow, i.e. a trend: removed). U2 keeps stage 1's draft.
  `S2C_JINGLE_NOTE` is defined but not shown (harmless). No figure is typed by hand in the chapters.
- `items.py`: new items at the END only (the docstring lists them): `TickMark`, `FileFolder`, `PaintedBicycle`, `PouchOutline`,
  `Slips`, `CaseCard` (a RecCard lying face down that flips), `StampMark`, `draw_figure` / `Figures` (generic pictogram people),
  `ShopCounter`, `SoundArcs`, `RiverWash` (with an oil/water jar, `jar_t=`), `RatioJar` (spare), `draw_plant` / `PlantSplit`,
  `CostStack`, `DropPlate`. **Chapter I draws exactly as before**: frames at 0, 2.5, 8, 14.5, 24, 40, 57, 71.5, 85, 92, 93.5 s rendered
  at 1080p from a scratch copy with stage 1's facts.py / items.py / scene.py / ch01.py and from the stage-2 film are pixel-identical
  (max difference 0; `pixdump44.py` / `pixcmp44.py`; 95.5 s differs: the turn now lands on the built 2A). scene.py and ch01.py
  unchanged.
- `photos.json` `recreations` R4-R8 and `credits.md` (draft) updated: R4 Nirma's website words (2B), R5 Prahalad & Hart (2B), R6 the
  1981 citation + the exemption's words via the Supreme Court (2D), R7 the INSEAD abstract (3A), R8 Prahalad & Hart's "initially
  dismissed" (3A); credits.md's "Drawn" now names the generic pictogram figures (2E, 3C) and the bicycle pictogram (2A).
- md5 after stage 2: facts.py 6f2cd8112f09c491118b399e4c12f729, items.py d03f98dd71d09a1b96ace6981c95cef4, chapters/ch02.py
  07838187e8134a90e5fb9f2bbaa452a0, chapters/ch03.py 0b49bd3fe4fc8c4071e45c8cabe22453, script.json 91ae0bf3f33874c215f6f075a54356c6;
  scene.py 50332534... and chapters/ch01.py 69a79cd8... unchanged; narration.m4a 64239551baac39aab7d23f7fdf1e43c9 unchanged.

### What chapter II contains (`chapters/ch02.py`, row 2, y 3,000, running LEFT, 2A at x 27,000 ... 2F at 0)

- **2A (23-25) THE FIRST SALES · 1969**, chapter II's revealing move: the camera arrives pushed in (zoom 1.35) on a plain manila office
  file (FILE · ROLE AND DEPARTMENT; no emblem, no photo, no likeness, no age): KARSANBHAI PATEL ("name") / B.SC. CHEMISTRY · GUJARAT
  UNIVERSITY / GEOLOGY AND MINING DEPT, GUJARAT ("Department") / NUVOCO DRHP, 2021 · BUSINESS TODAY (rows grey until typed on); on
  "tells" (line 24) it pulls back to the whole station: a bicycle painted on the salt (a side-view pictogram with a woven basket of
  pouch tops) rides a painted dashed path from HOME (right) to OFFICE (left) and drops a plain clear pouch at each of 20 doorstep
  ticks: 15 solid, then 5 rose dashed outlines (the range); **15–20** lands on "twenty" ("??–??" before) with PACKETS EACH DAY and AS
  TOLD BY BUSINESS TODAY; line 25: 15 small money-back slips flutter down onto the pouches and a manila slip lands on "money-back":
  MONEY BACK / WITH EVERY PACKET / THEBETTERINDIA.COM / 4 FEB 2019.
- **2B (26-27) CHEAPER BECAUSE … · BY SOURCE · NEITHER GIVES A COST FIGURE**: two RECREATION cards pinned side by side (Sahitya 92):
  Nirma's words (R4: "It was really an innovative, quality product – with indigenous process, packaging and low-profiled marketing
  …"; NIRMA LTD · ABOUT NIRMA (WEBSITE) / RECREATION · NIRMA.CO.IN · READ 31 DEC 2026; marked on "indigenous" / "packaging" /
  "low-profiled") and Prahalad & Hart's (R5: "Nirma created a new business system that included a new product formulation, low-cost
  manufacturing process, …"; C.K. PRAHALAD & S.L. HART · 10 JAN 2002 / RECREATION · REAL WORDS · STRATEGY+BUSINESS; marked on
  "formulation" / "manufacturing"); NIRMA'S OWN WORDS and PRAHALAD & HART, 2002 under them, lit on their names.
- **2C (28-29) THE PACK · THE SELLING**: 1A's plain clear pouch (HOME-MADE) beside 1A's plain white carton (BRANDED), the pouch rimmed
  rose and tipped on "plain": “IN PLASTIC POUCHES” (Outlook's words) on "pouches", OUTLOOK, 18 OCT 1997 on "Outlook"; a tin plate
  painted line by line (digits "?" until lit): AGENCY: POORNIMA ADVERTISING ("agency") / THE JINGLE ("jingle") / FIRST AIRED: LATE
  1970s ("seventies") / AFAQS · 15 DEC 2025; painted sound arcs pulse while the voice says the title phrase (spoken only, never typed;
  no lyric, no melody, no ad, no actress).
- **2D (30-32) THE PROCESS · THE RULES**, side by side as two facts (a dashed divider): 1E's spray tower (inked, droplets falling;
  SPRAY-DRIED / 1968 GRADE on "spray-dried") beside a dry-mix pan whose paddle turns on "dry-mixed" (DRY-MIXED / **1978 GRADE** on
  "seventy-eight", "???? GRADE" before); IS 4955 · BIS · FOREWORD, DEC 2001 · GENERIC DIAGRAMS; a citation card (R6) lies face down
  (THE RULES / A COURT CASE: no figure before its word) and flips over on "eighty-one": 1981 E.L.T. 617 (GUJ.) · HIGH COURT OF GUJARAT
  / Nirma Chemical Works & Ors. v. Union of India & Ors. / “… no process is ordinarily carried on with the aid of power” / RECREATION
  · CITED BY SUPREME COURT, 17 SEP 1991; the exemption's words marked on "powered", the case name on "Nirma"; EXCISE DUTY · EXEMPT on
  "exempt"; line 32: a rose rubber stamp A COURT-UPHELD EXEMPTION lands on "upheld" just under the card. Never "evasion", no duty
  figure, never "Nirma invented / used dry mixing" (the grade and the case are separate facts).
- **2E (33) MANY HANDS · SIMPLE FIGURES · GENERIC**: generic pictogram people painted on the salt (round head, no face, no likeness),
  ghost until their words: WORKERS · MIXING at 1F's mixing pan (its paddle turns on "mixed"), WORKERS · PACKING (four plain pouches
  fill on "packed"), SHOPKEEPERS · STOCKING (a figure behind a teak counter; five plain pouches set on it on "stocked"); a tin plate
  (screen only, lit on "built"): NIRMA PRIVATE LIMITED · INCORPORATED 25 FEB 1980 / FIRST FACTORY: TRIKAMPURA · NUVOCO DRHP, 2021 ·
  NIRMA'S TIMELINE. (Not "by hand": that detail is SECOND.)
- **2F (34) QUESTION A · ANSWERED**: a NEW tin plate A · PRICE OR COST? · **THE COST** (at L(34) + 0.25) with a rose tick, KEPT LOW, BY
  DESIGN; 1C's plate B (THE GIANT'S REPLY? / ANSWER: CHAPTER III) lights with a flash on "giant"; NEXT: III · THE GIANT'S ANSWER and the
  rose arrow out LEFT; Veil 0.30 at E(34) + 0.1. The camera holds the answer 1.55 s (L(34) + 0.25 .. E(34) - 0.15), then scene.py's
  turn (U2, the canal, J3).

### What chapter III contains (`chapters/ch03.py`, row 3, y 6,000, running RIGHT, 3A at x 0 ... 3F at 27,000)

- **3A (35-36) THE CASE WRITERS**: the INSEAD abstract on a RECREATION card (R7: "His product, marketed in a revolutionary way,
  overtakes the long-time market leader, Hindustan Lever (HLL), …"; INSEAD CASE 4985 · BUTLER & GHOSHAL · 18 DEC 2002 / RECREATION ·
  CASE ABSTRACT, READ 31 DEC 2026), marked on "overtook"; Prahalad & Hart's card lies face down (PRAHALAD & HART / THEIR ACCOUNT) and
  flips on line 36: R8 “HLL, in typical MNC fashion, initially dismissed Nirma's strategy.” (EXACT words; the voice says
  "multinational"), marked on "typical" and "dismissed"; HLL = HINDUSTAN LEVER (LATER HUL) lit on "Hindustan".
- **3B (37-38) A CODE NAME · A NEW BRAND**: a manila file (DARDEN CASE SERIES · 3 SEP 2004 / HINDUSTAN LEVER (HLL) / HLL'S CODE NAME)
  stamped PROJECT STING in rose on "sting" (the name only, never its expansion); a grey dashed spot where a plain white pouch drops in
  on "Wheel" with only the typed word WHEEL on its tag (no pack design; a rectangular flash, no ring: nothing like a wheel device);
  LAUNCHED IN THE 1980s on "eighties" (no year), HUL'S OWN WORDS · NO EXACT YEAR and HUL WHEEL PAGE · READ 31 DEC 2026 on "account".
- **3C (39-42) HOW WHEEL WAS BUILT · SOURCE: PRAHALAD & HART, 2002 (STRATEGY+BUSINESS)** (visible for all four lines), chapter III's
  revealing move: the camera arrives pushed in (zoom 1.22) on a generic river-wash diagram on a tin sheet (a river band, a washing
  stone with a cloth and suds, a simple figure; an oil-over-water jar whose oil layer thins on "less"): FOR RIVERS · PUBLIC WATER
  SYSTEMS ("rivers") / OIL : WATER RATIO · REDUCED ("less"); on "production" it pulls back while one plant pictogram splits into five
  small ones with dashed delivery lines to plain pouches (DECENTRALISED on "decentralised" · SCHEMATIC · NOT A MAP); line 41: six plain,
  unlabelled teak blocks re-stack from one tall column into three wide and two high on "changed" (COST STRUCTURE: CHANGED · DIAGRAM ·
  NOT TO SCALE · NO FIGURES GIVEN), a dashed rose LOW PRICE POINT line at the new top on "low"; line 42: NOT ONLY A PRICE CUT: (lit on
  "price") and **COSTS REBUILT** stencilled in rose on "rebuilt" (held about 1.4 s).
- **3D (43-45) THE SHARE CARDS · NOT A LINE**: two dashed card spots laid out on arrival; two tin cards set down (never a line, never
  one axis): **40%** ("forty") · NIRMA'S SHARE · DETERGENTS + WASHING POWDER · OUTLOOK, 18 OCT 1997; **38% EACH** ("thirty-eight") ·
  NIRMA AND HLL · DETERGENTS · c.2001 · PRAHALAD & HART, JAN 2002 · CITING INDIAINFOLINE.COM ("??" before); a rose ≠ painted between
  them and DIFFERENT MEASURES · TWO SNAPSHOTS, NOT A LINE on "measures"; “CLOSE COMPETITORS” · c.2001 (Prahalad & Hart's words, for
  the voice's "the gap had closed") stencilled on "But" and held to L(46).
- **3E (46) WHEEL, DECADES ON**: the plain WHEEL pouch with 1B's dated price **₹93** · WHEEL 1 KG MRP · AS REPORTED 10 NOV 2026 (lands as
  the camera arrives, on "Hindustan"); a tin card: **167 MILLION** on "sixty-seven" · HOUSEHOLDS · HUL'S CLAIM · HUL WEBSITE · UNDATED
  PAGE / READ 31 DEC 2026 ("???" before).
- **3F (47) QUESTION B · ANSWERED**: a NEW tin plate B · THE GIANT'S REPLY? · **ITS OWN COSTS, REBUILT** with a rose tick · PRAHALAD &
  HART'S ACCOUNT; 1C's plate C (SODA ASH IN CALIFORNIA? / ANSWER: IV AND V) lights on "ingredients"; NEXT: IV · MAKING THE INGREDIENTS
  and the rose arrow out RIGHT; Veil 0.30 at E(47) + 0.1; then scene.py's turn (U3 with the override, the canal, J4, the IV
  placeholder).

### Checked (stage 2; final code, final timing, words.json)

- `out/contact_ch02.jpg` (a still per line + the push-in at 98.0, the pull-back at 101.2, the ride at 104.5) and
  `out/contact_ch03.jpg` (a still per line + the push-in at 181.5, the pull-back at 184.3, COSTS REBUILT at 193.9, 3D's arrival at
  195.3); `out/strips_ch02.jpg` (1F -> U1 -> the canal -> J2 -> 2A; the 2A pull-back; every station move; 2F -> U2 -> J3 -> 3A) and
  `out/strips_ch03.jpg` (every move, the 3C pull-back, 3F -> U3 -> J4 -> the 4A placeholder): the joins are clean; whips pass salt
  heaps, drums, baskets and tarpaulins. 1080p sheets at doubtful moments (`scratchpad/L044/s2/a1.jpg`, `hd1.jpg`, `hd2.jpg`): the
  bicycle, pouches, file, spray tower, mixing pan, pictogram people, river-wash sheet, factory pictograms and blocks read as what
  they are; the packs are plain (typed tags only; nothing like any brand); every card quote is word for word (asserted by `_q2`) with
  its source and date; every COMPUTED / RECREATION / source / date label sits where its figure shows.
- The 720p drafts with the voice **`out/draft_ch02.mp4`** (92.6-160.2 s, 2,028 frames, 235 s on 3 workers) and
  **`out/draft_ch03.mp4`** (156.0-220.6 s, 1,938 frames, about 222 s; re-rendered after the 3E fix), frames at 26 + 32 landing moments
  (`out/draft_ch02_frames.jpg`, `out/draft_ch03_frames.jpg`): "?" before each word, the figure at once, never an in-between value
  (15–20, 1970s, 1978, the 1981 card flip, 25 FEB 1980, 40%, 38% EACH, ₹93, 167 MILLION).
- `checks44.py films/L044_nirma 93 220 0.25`: **0 findings**; `clear44.py films/L044_nirma 93 220 0.25` (24 px): **0 findings**;
  `rule444.py films/L044_nirma 1 47`: clean but for the accepted RECREATION quotes (R1 17, R3 21, R4 26, R5 27, R6 31-32, R7 35, R8
  36); `make_beats.py`: **0 warnings**; `facts.py`: every assert passes; voice md5s OK.
- **Fixed after the passes**: 2A's pushed-in heading sat on the 7 % line and 5 % margin (re-aimed twice); 2A's count block touched the
  money-back slip and the right half was empty (block moved left and down, the slip lower); the bicycle parked on the outlined
  pouches (stops shifted, the ride ends past them); the Better India slip's domain ran past the slip (wider); 2B's header / footer ran
  past the cards (shorter C.K. PRAHALAD & S.L. HART · 10 JAN 2002 and RECREATION · REAL WORDS · STRATEGY+BUSINESS) and its sub
  under the heading crossed the corner plank (now beside the heading; headings on stations with a top-left plank start at x - 1,760:
  2B, 2D, 3D); 2D's stamp sat on the card's footer (lowered), GENERIC DIAGRAMS crossed the plank and the tower sheet (moved down); the
  case card's header typed "Gujarat High Court" with line 31 (now 1981 E.L.T. 617 (GUJ.) · HIGH COURT OF GUJARAT); 2E's shopkeeper
  stood on the counter (the counter now hides his legs); 2C's packs and plate enlarged; 3A's P&H footer ran past its card (wider
  cards, bigger type); 3B's pouch got a rose RING on landing that could read as a wheel device (now a rectangular flash); 3C's
  delivery lines and pouches ran into the labels (now out of the plants' sides at mid-height) and the cost label crossed the 5 %
  margin; 3D arrived with no cards (dashed spots laid out on arrival); 3E's ping covered 167 MILLION (a plate flash) and its plate
  was half empty (shorter); 3D's hold ran into 3E's first key (3E's camera now arrives on "Hindustan" and ₹93 lands then).

### Unsure (stage 2)

- **Rule 5 vs the brief's source labels**: "AS BUSINESS TODAY TELLS IT" repeats 5 words of line 24 and "THE BETTER INDIA, 4 FEB 2019"
  3 of line 25, both spoken while they show; the screen says **AS TOLD BY BUSINESS TODAY** and **THEBETTERINDIA.COM · 4 FEB 2019** (the
  publication's web name). Likewise "15–20 PACKETS EACH DAY" (not "a day"), "DETERGENTS + WASHING POWDER" (not "and"), "FOR RIVERS ·
  PUBLIC WATER SYSTEMS" (Prahalad & Hart's "public water systems"), "OIL : WATER RATIO · REDUCED" (not "oil to water"), “CLOSE
  COMPETITORS” · c.2001 for "THE GAP CLOSED" (P&H's own words), LOW PRICE POINT (not "a low price"), THE JINGLE / AGENCY: (not "an ad
  agency"). The jingle's title phrase is spoken, never typed.
- **2A's 20 doorsteps**: 15 solid pouches + 5 rose outlines show the range 15-20 (Business Today's telling), not a count of a real
  day; HOME and OFFICE are the path's ends (BT: "on his way to the office").
- **The 2D case card's quote** is the exemption notification's wording as the Supreme Court quoted it (17 Sep 1991), not the 1981
  judgment's text (unread); the footer says CITED BY SUPREME COURT. The notification number is not shown (the research has 179/77-CE in
  the SC text and 101/66 in SECOND snippets of the Nirma case).
- **3C's diagrams are schematic**: one plant -> five small ones, six blocks re-stacked lower, the oil layer thinning: no figures, all
  labelled SCHEMATIC / DIAGRAM · NOT TO SCALE · NO FIGURES GIVEN; P&H give no numbers.
- **U2 / U3 are still being painted when the camera lands** (scene.py starts PayoffBoard at E - 0.20, its third line ends about E +
  0.95; the camera lands at E + 0.55 and leaves at E + 1.10): the same as U1 in stage 1; a continuity fix for stage 4 (L043 started
  them at E - 0.70). scene.py was not touched.
- 2F and 3F hold their answer about 1.5 s and 2.5 s (lines 34 and 47 are 2.1 s and 2.9 s long); stage 4 may judge on the full render.

## Done (stage 1, 1 Jan 2027 UTC)

- `facts.py`: a header (the film, CARE short form), the research file's docstring VERBATIM (every source tag), then **lines
  272-814 of the research file copied VERBATIM between the ==== markers: THE MODEL BLOCK** (every constant: SURF_LAUNCH, IS4955,
  CHEAPEST_BRAND_RS_PER_KG, LAUNCH_PRICE_BY_SOURCE, FOUNDER, DOOR_TO_DOOR, JINGLE, MECHANISM_*, COURT_1981, QUOTES, WHEEL, MARKET_SHARE,
  PLANTS, CAPACITY, NIRMA_LTD_SALES_RS_CRORE, SVM, CEMENT, ALIVUS, DEMERGER_2026, FY26, H1_FY27, WEBSITE_TODAY, HUL_FY26, PEOPLE,
  CPI_INDIA, RS_PER_USD, POPULATION; every derived value (cpi_x, launch_low/high_2025, cheapest_2025, then_vs_wheel_*, lafarge_rs_crore,
  sd_share, soda_share, chem_share, soda_vs_sd, us_hits, hul_vs_nirma, cement_x ...), TRUE_SCALE, every assert, SHORT_163_USED,
  TITLE_IDEA / TITLE_ALTERNATES, TIME_SENSITIVE, LEFT_OUT, CARE, STORY, PHOTOS; checked equal line by line by
  `assemble_facts44.py`). Below it the stage-1 **FILM BLOCK** (all asserted): formatters `grp()` (Indian grouping), `rs()`, `cr()`,
  `pct()`, `dmy()`, `my()`; `_DOC`, `_SRC_TEXT`; `AIR_DATE`; the honesty labels (`EDUCATION`, `COMPUTED`, `RECREATION`, `CONSO`,
  `STANDALONE`); the dated labels (`SRC_AR26`, `SRC_H1`, `SRC_NUVOCO`, `SRC_HUL`, `SRC_WHEEL`, `SRC_WEB`, `SRC_CPI`, `SRC_FX`); THE UNITS
  (`UNIT`, `UNIT_SUB`, `UNIT_PAN`, `PAN_CR`); `CHAPTERS` (the J boards), `PAYOFF` (the U boards: drafts; a later stage overrides one with
  `PAYOFF_OVERRIDE.update({n: (...)})` in its own block), `LEGEND`, `LOOPS` (1C's plates); every on-screen string of chapter I (`A_*`,
  `B_*` incl. `B_PLATE`, `C_*`, `D_*` incl. the RECREATION line `D_REC`, `E_*` incl. `E_REC`, `F_*` incl. `F_REC` / `F_REC_SHOWN`); and an
  assert for every figure and rounding the VOICE says in all 94 lines (line numbers in the comments). `python3
  films/L044_nirma/facts.py` re-runs every assert. **md5 of facts.py after stage 1: 0b9488d335009fe872d51f2bd96fbdd3** (stage 2's protected base). Later
  stages add their blocks at the END of facts.py, above the "later stages" line (`insert_block44_sN.py`), and never re-run the
  assembler.
- `script.json`: 94 lines in 6 takes, `text` / `spoken` / `hero` / `typed` / `gap_after`, and 8 `fact_notes` (no new research, the
  title, the hook's computation, chapter I, the plan of II-VI with every source, the DATE RULE, LEFT OUT, the pronunciation test).
  Lint: **0 warnings**; `beats.md` timed. Written by `make_script44.py` (text / spoken / gap; do NOT re-run), hero / typed and
  fact_notes by `heroes44.py` (lines 1-22 = what chapter I builds; 23-94 = stage 1's PLAN marked "PLAN": refine them with your own
  heroes44_sN.py, asserting against `script_voiced.json`).
  **Story** (time only moves forward after take 1; each chapter ends on a hand-off): HOOK (1-13: 1969, a home-made powder sold door to
  door in Ahmedabad for about ₹3 a kilo, "₹3.50 in some accounts"; the cheapest brand ₹13; "roughly a quarter of the price"; "How do
  you sell that cheap, and stay in business?"; adjusted with the World Bank's CPI for India, ₹160 to ₹186 in 2025 rupees vs a
  mass-market kilo reported at ₹93 in November 2026: "nearly twice as much", "different products, and fifty-seven years apart";
  **OPEN LOOP A** "The price was not the trick. The cost was." (-> II), **B** "The giant it faced had every advantage. Its answer came
  from the challenger's own playbook." (-> III), **C** "Then a washing-powder maker ended up with a soda ash works in a California
  desert. Why?" (-> IV-V), **D** "And did cheap win in the end?" (-> VI); "First, the market it walked into.") · I A PREMIUM-ONLY
  MARKET (14-22: Surf 1959 (HUL); Nirma's own history: "only a premium segment", very few players, multinationals; the 1968 standard
  for spray-dried powder from large-scale makers (BIS); big plants, tall spray towers; soap price control 1968-1974 (HUL); Darden: "a
  previously ignored market segment"; "In 1969, a chemistry graduate in a Gujarat government job began mixing his own.") · II CHEAP
  BY DESIGN (23-34) · III THE GIANT'S ANSWER (35-47) · IV MAKING THE INGREDIENTS (48-60) · V TWO COUNTRIES AND CEMENT (61-75) · VI WHAT
  CHEAP COSTS (76-91) · FINALE (92-94: "Fifty-seven years after that first kilo, a mass-market kilo was reported at ₹93." / "And soda
  ash, the powder's own ingredient, outsold the powder." / "Cheap was never only a price. It was a cost, kept low."). The stations
  of II-VI are planned in LAYOUT.md.
  Cut from the researcher's STORY (not voiced): Mahuva (optional), HUL's FY26 turnover vs Nirma's (screen only if wanted), the
  company's "over INR 7100 Cr" / "8000+ employees" (screen only), LAB 125,000 t/yr (screen only), Nuvoco's FY26 income ₹11,362 crore and
  the 35 MMTPA target (screen only), H1 FY27 revenue ₹4,281.98 crore (screen only), NIRMA PRIVATE LIMITED · 25 FEB 1980 (screen only,
  for the chronology), the population ratio.
- **Voice: Chatterbox** (see "The voice": built, checked, FROZEN).
- `meta.json`: title (58 characters), `title_alternates` (the research's four), description **2,454 bytes before photo credits
  and chapters** (summary with search phrases and the price BY SOURCE; notes: the real-terms twist COMPUTED, FY2025-26 consolidated vs
  standalone with the report date, the US charges and the demerger dated, market shares as dated snapshots, Wheel "in the 1980s",
  Nuvoco dated, the website's undated figures, what else is computed; short sources with dates; "For education only. Not financial
  advice."; 5 hashtags); as `pipeline/upload.py` `build_body` builds it with 15 chapters: **3,269 bytes**. Tags (15),
  localizations es / pt / hi / id / de / fr (titles 46-56 characters; Hindi in Devanagari with Nirma / Hindustan Lever / Wheel in
  Latin), `sources` (28, with URLs), `disclaimer`, `care`, a thumbnail block (the real thumbnail is the hook frame: `thumb_t`
  14.3 s = 1A at the end of line 5, the camera holding (both troughs filled, the quarters, the painted question); stage 4 decides on the render and LOOKS at
  the png), `pillar` **case_study**, `currency`, `airs`, YouTube chapters as `{"title", "line"}` (15, the first at line 1, every one
  at least 11 s: see make_meta44.py's output), `end_screen` {start 436.580, end 452.580, after_line 91}, `lead` 0.4, `tail` 3.318 (set by
  `set_tail44.py`: the end screen is the last 16 s from L(92) - 0.4; lines 92-94 are spoken over the end-screen composition).
  Generator: `make_meta44.py` (re-run after any timing change).
- `photos.json` + `assets/`: **no photograph** (the film is drawn). The best lead (Searles_mineral_facility_Trona.jpg, Mds08011, CC BY
  4.0) was tried once through the Commons API ("You are making too many requests") and once through `tools/fetch_photo.py search`
  (Openverse: no answer): not pursued (the brief: "don't burn time on it"). `recreations`: **R1** (1D) Nirma's website line, **R2** (1E)
  the IS 4955 foreword, **R3** (1F) the Darden abstract (real words; asserted in facts.py). `credits.md`: a draft.
- `LAYOUT.md`: the world, the accent, the units, the type, the geometry, sizes, the turns, the open loops, the stations per chapter
  (chapter I as built, II-VI planned), the finale and the end screen.
- `scene.py` (the scaffold, made from L043's: the look (studio-based, LIGHT), the board (`items.SaltWorksBoard`), the noon light
  (`NoonLight`: a warm wash and drifting heat shimmer), the caption mask (`BoardBand`, top 0.80), the U-board payoffs (`PayoffBoard`,
  painted on from E(last) - 0.20, a flash at E + 1.00; `F.PAYOFF_OVERRIDE` honoured), the J numerals (`NumeralLit`, rose), the turns
  (over the canal with the footbridge and the pump at zoom 0.46), placeholders, the placeholder finale with the end-screen
  composition, and the frame-fixed `ctx.disclaimer` = `F.EDUCATION` from L(14) to the finale's start), `items.py` (this film's items;
  the docstring lists them), `probe_ch.py` (contact sheet per chapter; `L044_PROJECT=<dir>` probes a scratch copy), `fonts/`
  (LICENSES.txt), `credits.md` (draft).
- **Chapter I complete**: `chapters/ch01.py`, lines 1-22. See below.

### What chapter I contains (`chapters/ch01.py`, row 1, running RIGHT, stations 1A..1F at x = 0 ... 27,000)

- **1A (lines 1-5), frame 0, moving**: ONE KILO · 1969 and 1 POUCH = 1 KILO · EVERY PRICE HERE IS FOR ONE KILO (frame 0); two teak
  troughs on ONE linear price axis ₹0-14 a kilo (830 px, base y + 330, axis x - 1,340; troughs at x - 950 / x + 250, 300 wide); "₹?"
  beside both from frame 0. From T0 = -1.6 a plain clear pouch (tag HOME-MADE) pours white powder into the left trough (a falling
  stream, the pouch tipped) while the camera pushes in (zoom 0.93 -> 0.968 on the troughs); line 1 "three": **₹3** lands (NIRMA'S OWN
  SITE / OUTLOOK, 2017, an ink tick at ₹3); line 2 "half": the fill tops up to ₹3.50, **₹3.50** lands in rose (OUTLOOK, 1997 / BUSINESS
  TODAY; a rose tick; the ₹3 tick stays: the price BY SOURCE); line 3 "thirteen": a plain white carton (tag BRANDED) pours the right
  trough to ₹13, **₹13** lands (CHEAPEST BRAND · 1969 / NIRMA'S SITE · OUTLOOK, 1997); line 4 "quarter": the camera widens to the
  whole station (0.9105); the ₹13 column ruled into quarters (dashed rose, the first filled pale rose), a rose dash at ₹3.25 across the
  short trough, **≈ ¼** / ₹3–₹3.50 = 23–27% OF ₹13 · COMPUTED; line 5: CHEAP — AND STILL painted in rose from the line's start and IN BUSINESS? on "cheap"
  (Biryani Black; a tin stencil lifts away); the camera holds the whole question about 1.5 s and leaves at E(5) + 0.05. `ctx.hook` holds x, y, XL, XR, base, ppu, trL, trR for the finale.
- **1B (lines 6-9)**: THE SAME KILOS · AT 2025 PRICES; ONE linear axis ₹0-700 (830 px); the 1969 pouch's trough (x - 1,100) fills to
  ₹160 on "sixty" (**₹160** / FROM ₹3) and ₹186 on "eighty-six" (**₹186** / FROM ₹3.50), the 1969 carton's (x - 250) to ≈ ₹690 on
  "adjusted" (**≈ ₹690** / FROM ₹13; shown, not spoken), a plain white pouch (NOV 2026) fills a third (x + 650) to ₹93 on
  "ninety-three", rose (**₹93** / A MASS-MARKET KILO / WHEEL 1 KG MRP / AS REPORTED 10 NOV 2026); line 8 "twice": two dashed rose
  copies of the ₹93 column stack up along the ₹186 column (they match: 2 × 93 = 186, asserted), **≈ 2×** / REAL TERMS / COMPUTED; the
  tin plate (x + 1,350, y - 300): PRICES × 53.3 SINCE 1969 / WORLD BANK CPI, INDIA / 1969 → 2025 · COMPUTED (on "adjusted"), ₹186 ÷
  ₹93 = 2.0 / ₹160 ÷ ₹93 = 1.7 (on "twice"), NOT THE SAME PRODUCT / OR PACK · CPI TO 2025 (on "different"); "?" for every digit
  before.
- **1C (lines 10-14)**: FOUR OPEN QUESTIONS; four tin plates (x - 1,380 / - 460 / + 460 / + 1,380), pale from arrival and lit on their
  lines with a flash (`ctx.loops`): A PRICE / OR COST? / ANSWER: CHAPTER II; B THE GIANT'S / REPLY? / ANSWER: CHAPTER III; C SODA ASH IN /
  CALIFORNIA? / ANSWER: IV AND V; D CHEAP: / DID IT LAST? / ANSWER: CHAPTER VI; line 14 "market": NEXT: THE MARKET, 1959 – 1969 + arrow.
- **1D (lines 15-17)**: THE MARKET BEFORE 1969; a painted year line 1959-1969 (y - 250; a tick a year; 1959 / 1964 / 1969); 1959 marked
  rose on "fifty-nine" with SURF LAUNCHED / HUL CHRONOLOGY; a rose band along the decade on "premium" and PREMIUM BRANDS ONLY; Nirma's
  words on a RECREATION card (R1, Sahitya 84, 2,880 wide) marked on "premium" and "multinationals"; a plain white carton (PREMIUM),
  generic.
- **1E (lines 18-20)**: THE FIRST STANDARD · 1968; the IS 4955 foreword on a RECREATION card (R2), its "spray dried ... large scale
  sector" lines marked on "spray"; a GENERIC spray tower painted on a tin sheet (x + 1,180) draws itself on "spray" (line 19): droplets
  fall, powder runs out onto a heap, hot-air arrows; HOT SLURRY IN / HOT AIR / POWDER OUT; SPRAY TOWER / GENERIC DIAGRAM; LARGE-SCALE
  PLANTS (rose) on "plants"; the tin plate SOAP PRICES · CONTROLLED INFORMALLY / 1968 – 1974 (rose) / HUL CHRONOLOGY lit on
  "sixty-eight" ("????" before).
- **1F (lines 21-22)**: A SEGMENT LEFT OUT; the Darden abstract on a RECREATION card (R3: "… primarily because Nirma is being
  distributed and sold to this previously ignored market segment."), marked on "ignored"; a GENERIC steel mixing pan (x + 980): the
  wooden paddle turns and the powder heap rises on "mixing" (line 22), a stack of empty plain pouches beside it; 1969 · AHMEDABAD / A
  MIXING PAN · GENERIC; NEXT: II · CHEAP BY DESIGN and the arrow out RIGHT (from E(22) - 0.9); the station sinks back (Veil 0.30) at
  E(22) + 0.1. Last key E(22) - 0.15.
- Then scene.py's turn: U1's payoff is painted on from E(22) - 0.20 (CLOSED · I · THE MARKET / PREMIUM ONLY · BIG PLANTS · ₹13 A
  KILO / A SEGMENT LEFT OUT, the last line rose and underlined), the camera lands on it (E + 0.55), holds, glides over the canal (the
  footbridge and the pump) to J2 (II · CHEAP BY DESIGN · 1969 – 1981 · PROCESS · POUCH · SELLING · RULES), whose numeral turns rose at
  L(23) - 0.30; chapter 2 lands on 2A (a placeholder until stage 2).

### Checked (stage 1; final code, final timing, words.json)

- `out/contact_ch01.jpg` (frame 0, 2.5 s and 11.5 s, and a still per line at its landed moment) and `out/strips_ch01.jpg` (the hook
  0-6 s; the pull-out 10.5-13 s; every move: 1A->1B, 1B->1C, 1C->1D, 1D->1E, 1E->1F (8 frames each) and 1F->U1->the canal->J2->2A (8
  frames)): no empty frame (salt heaps, drums, baskets and rakes pass by; every station arrives laid out: axes, empty troughs, "₹?"
  figures, pale plates, a faint pencil outline of the spray tower before it is inked); the turn shows U1's payoff painted on, the
  footbridge and the pump over the canal and J2's numeral turning rose. 1080p stills of 1A at frame 0, 1A after line 5, 1B after line 8,
  1E and 1F (`scratchpad/L044/still_0.jpg`, `hd1.jpg`, `hd2.jpg`, `s1f.jpg`): the crust reads as cracked white salt, the bunds as raked
  clay, the canal as brine, the troughs as teak with white powder; the clear pouch, the plain carton and the plain white pouch read as
  plain packs (typed manila tags only; nothing like any brand's pack); the spray tower and the mixing pan read at 1080p; type sharp.
- The 720p draft with the voice **`out/draft_ch01.mp4`** (0-97 s, 3 workers) and frames pulled from it at the landing moments
  (`out/draft_ch01_frames.jpg`): every figure lands on its word, "?" before, the value at once, never a value in between (₹3 on "three", ₹3.50 on "half", ₹13 on "thirteen", ≈ ¼ on "quarter", ≈ ₹690 on "adjusted", ₹160 on "sixty", ₹186 on "eighty-six", ₹93 on "ninety-three", ≈ 2× on "twice", 1968 – 1974 on "sixty-eight"); the hook moves from frame 0 (the pour and its stream, the tipped pouch, the push-in, the heat shimmer); the painted question holds about 1.5 s; the plates light line by line; the tower inks itself on "spray" and its droplets fall; the paddle turns on "mixing"; U1's payoff and J2's numeral in the turn. 2,910 frames on 3 workers in about 5 min (re-rendered after the question fix).
- `checks44.py films/L044_nirma 0 96 0.25`: **0 findings** (no text closer than 5 % to a side or 7 % to the top in a hold, nothing
  readable under the 74 % line, no text under 20 px caps at 1080p, no overlaps). `clear44.py films/L044_nirma 0 96 0.25` (24 px):
  **0 findings** (text vs text across groups, text vs troughs, text vs the axis spines). `rule444.py films/L044_nirma 1 22`: **clean**
  but for the accepted RECREATION quotes (R1 in line 17, R3 in line 21). `make_beats.py`: **0 warnings** (94 beats, timed). `facts.py`:
  every assert passes. The voice files' md5 match `voice_hash.txt`. The whole film builds and probes end to end (placeholders for
  II-VI; the placeholder finale parks the whole salt works 6-54 % across from L(92) - 0.45).
- Fixed after the passes: every painted label was centre-aligned by default (kit Txt): `paint_()` now defaults to left (the
  headings were cut at the left edge); 1B re-laid out twice (a label sat over another trough's empty upper part: clear44 BAR; the
  caveat plate overlapped the third trough); the pack tags overflowed their manila slips (tags now size to their text); pack tags and
  plate rows under 20 px caps (checks44 SMALL: 66 -> 78, rows 74 -> 76-84); the card footers were wider than the cards (shortened);
  1E's HOT SLURRY IN label sat above the sheet (the pipe moved inside); the Darden card's header repeated "Darden School case series"
  (rule 5: now DARDEN · HLL AND PROJECT STING · 3 SEP 2004); 1E's tower sheet was blank for line 18 (now a faint pencil outline until
  "spray"); the painted question held only 0.7 s in the first draft (it now paints from L(5) and the camera leaves at
  E(5) + 0.05: draft re-rendered); frame 0 had an empty right half ("₹?" beside both troughs from frame 0 and a closer, moving framing); 1D and 1F had empty
  bands (bigger year line and card); the clay bunds read as wood (re-textured as raked earth); the salt crust read as paper
  (stronger polygon ridges and plate tones). md5 after stage 1: scene.py 50332534c7e2a560cfd9efe55986a6ef, items.py 8aaeda09912db0770eed55a294466251, chapters/ch01.py
  69a79cd8c08285dff81070947da91c81, facts.py 0b9488d335009fe872d51f2bd96fbdd3.

### Unsure (stage 1)

- **The title** is the research's TITLE_IDEA ("Nirma Success Story: From a Bicycle to Soda Ash and Cement"); "Nirma History: Why a
  Detergent Maker Now Sells Soda Ash" names the payoff more directly but starts with a weaker search phrase. Both are in meta.json.
- **Line 2 was re-worded before the freeze**: "three rupees fifty paise" was heard "3 rupees, 50 pays" (small) and "50 pes" (medium),
  so `spoken` became "Some accounts say three and a half rupees." (the research CARE's own alternative wording; `text` and the screen
  keep ₹3.50). The film's number style is otherwise "... rupees", "... crore rupees" throughout.
- **Kept although a model slipped** (the other model heard it right, or it is a spelling / format / name): 21, 29, 35, 63, 70, 89
  "NERMA" (medium's spelling of Nirma; lines 43 / 58 hear "Nirma"), 23 / 51 "Kursambhai" / "Curson by" (the name, said KUR-sun-bhai as
  the research asks), 44 medium "Prahalad and Haark" (small: Hart), 45 medium "the GOP had closed" (small: gap), 64 "Nimble" (Nimbol),
  69 "Nuvoko", 55 "Kalatalov", 75 medium "Cheep" (a homophone; both heard "cheap" in the splice test), 81 medium "346 Quarry rupees"
  (small: crore), 30 both "India Standard ... besides spray dried" (the possessive is light; the meaning holds), 58 both "the plant
  supplied" (for "plants"), 18 medium "spray-dry powder".
- **Word balance**: 289 / 362 / 398 / 283 words for stages 1-4 (the guide: about 300 / 380 / 380 / 300); stage 3 carries the most
  (IV-V hold the payoff).
- **No photograph**: the Commons API refused ("too many requests") and Openverse did not answer; the Searles Valley lead stays a lead
  (photos.json `not_used`). The film works drawn.
- **1B's ≈ ₹690 is shown, not spoken** (it lands on "adjusted" with its trough; the voice says only ₹160 to ₹186); the Land rule is kept
  ("?" until its word).
- **The hook's pour starts 1.6 s before frame 0** and the camera moves from frame 0 (zoom 0.93 -> 0.968 on the troughs, then out to the
  whole station at "quarter"); stage 4 may judge its pace on the full render.
- The J1 board (chapter I's title) sits in the left end bay and is never on screen in chapter I (the film opens on 1A, as in
  L040-L043); stage 4 may show it in the whole-world view. `pipeline/briefs/looks_used.txt` was NOT edited (read-only).

## The voice (Chatterbox; built, checked, FROZEN)

- **Chatterbox** (`films/_kit/voice.json`: exaggeration 0.5, cfg 0.5, temperature 0.7), lead 0.4 s, tail **3.318 s** (`meta.json`;
  set by `set_tail44.py` so the end screen is exactly the last 16.0 s from L(92) - 0.4 = 436.580 s: the finale's three lines last
  12.3 s), one take per chapter (each line voiced on its own, seed 1000 x id + attempt, joined with 0.65 s pauses), chapter pauses
  **2.8 s** (`gap_after` of lines 22, 34, 47, 60, 75), line 91's `gap_after` **3.0 s** (the finale's lift-off), breathing gaps
  0.30-0.60 s. Total **452.580 s (7:32.6)**.
- Spellings in `spoken` (keep them in any splice): numbers in words, Indian style ("three rupees a kilo", "three and a half rupees",
  "thirteen rupees", "one hundred and sixty to one hundred and eighty-six rupees, in the rupees of twenty twenty-five", "ninety-three
  rupees", "twelve thousand and five crore rupees", "seven thousand and ninety-one crore rupees", "two thousand five hundred and twenty
  crore rupees", "one thousand, eight hundred and forty-six crore rupees", "five hundred and thirty-three crore rupees", "nine thousand
  four hundred crore rupees", "seven lakh tonnes", "two point three million tonnes", "nineteen sixty-nine", "two thousand seven",
  "twenty twelve", "the twenty-eighth of May, twenty twenty-six"); **"Kursunbhai"** for Karsanbhai (the name test: heard "Kursumbhai";
  `text` keeps Karsanbhai); **"L-A-B"** (letters; heard "LAB"; "L-A-B, linear alkyl benzene" once, line 53); "soda ash, or sodium
  carbonate" once (53); "sting" for STING (37); INSEAD, Poornima, Trikampura, Saurashtra, Alivus are never said (screen only).
- How it was built (all logged): the pronunciation test first (`name_test44.py`, `names.txt`, log `tools/long_film/L044/
  names_test.log`; small.en + medium.en, beam 5, word times; 8 phrases): Karsanbhai ("Carson Bai") vs Kursunbhai ("Kursumbhai":
  chosen), L-A-B ("LAB"), Alindra, Kalatalav ("Kalatalov"), Porbandar, Nimbol ("Nimble", accepted), Nuvoco ("Nuvoko"), Searles, Trona,
  Prahalad (at a sentence start heard "Rahalad": line 36 was written so the name is not its first word), Hindustan Lever, Darden,
  excise, enterprise value, backward integration, Lafarge: all heard right. Then the voice: `chatterbox44.py` (log
  `audio/chatterbox.log`; 94 lines in about 51 min, 2 below 0.85 on small.en: 2 and 40 (40 = "decentralized" spelling)), then
  `KEEP_TAKES=1 tools/film_build.sh films/L044_nirma voice` (split, narration, fonts, assets; 1 flagged: 75, slow), `set_tail44.py`,
  the build again, `word_times.py`. Then **medium.en, beam 5, on ALL 94 lines** (`medium_check44.py`, `audio/voice_check_medium.json`,
  log `scratchpad/L044/medium.log`; soundfile -> numpy).
- **Fixed after the checks** (`splice44.py`, one line at a time, `REQUIRE=` a word both models must hear; lines in different takes, so
  one re-split after the chain `splice_chain44.sh`): **2** "three rupees fifty paise" (both "50 pays / 50 pes") -> `spoken` "Some
  accounts say three and a half rupees." (REQUIRE="half|3.5": small writes 3.5; medium "three and a half rupees"); **26** "How was it
  so cheap?" (both "How is it") -> re-voiced (both "was"); **60** "soda ash" (both "soad / sowed ash") -> re-voiced (both "soda
  ash"); **75** "So did cheap win?" (medium "sheep"; split flagged it slow) -> re-voiced (both "cheap"); **79** "five hundred and
  thirty-three crore rupees" (both lost "crore": "Rs. 533", "533.4 rupees") -> re-voiced (both "533 crore rupees"). The re-voiced
  lines and their neighbours (1-3, 25-27, 59-61, 74-76, 78-80) were re-checked with medium and merged; `audio/voice_check.json`
  (small.en) has the splices merged. The first take of T1 is in `scratchpad/L044/takes_v1/` (the others were overwritten in place by
  the splices; their old audio is not needed).
- **Accepted** (small.en mean 0.977, medium.en mean 0.964, 63 of 94 lines at 0.97 or more on medium): see "Unsure (stage 1)"; the
  rest are number formats (1960s and 70s, 2,520 crore), "tons" for tonnes, "decentralized", "low-profile", "U.S.".
- **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice` (except with
  `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move. (`hero` / `typed` may be edited;
  then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L044_nirma`.) md5 of the frozen
  files: `tools/long_film/L044/voice_hash.txt` (check: `cd films/L044_nirma && md5sum -c ../../tools/long_film/L044/voice_hash.txt`);
  a copy of the frozen script: `tools/long_film/L044/script_frozen.json` (voice fields) and `script_voiced.json` (as voiced, with
  heroes).
- `audio/voice_check.json` (small.en, all 94, the re-voiced lines merged by splice44.py) and `audio/voice_check_medium.json`
  (medium.en, all 94, the re-voiced lines and their neighbours re-checked and merged) are complete; `audio/words.json` is written.
  **Commit** `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and
  `fonts/` with the film (the owner's job).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I A premium-only market (with the hook) | `chapters/ch01.py` | 1-22 | 0.40 | 93.26 | 92.9 s | 289 | row 1 (y 0), right | BUILT (stage 1) |
| 2 II Cheap by design | `chapters/ch02.py` | 23-34 | 96.06 | 156.48 | 60.4 s | 190 | row 2 (y 3,000), left | BUILT (stage 2) |
| 3 III The giant's answer | `chapters/ch03.py` | 35-47 | 159.28 | 216.96 | 57.7 s | 172 | row 3 (y 6,000), right | BUILT (stage 2) |
| 4 IV Making the ingredients | `chapters/ch04.py` | 48-60 | 219.76 | 276.90 | 57.1 s | 177 | row 4 (y 9,000), left | BUILT (stage 3) |
| 5 V Two countries and cement | `chapters/ch05.py` | 61-75 | 279.70 | 352.41 | 72.7 s | 221 | row 5 (y 12,000), right | BUILT (stage 3) |
| 6 VI What cheap costs | `chapters/ch06.py` | 76-91 | 355.21 | 433.98 | 78.8 s | 247 | row 6 (y 15,000), left | BUILT (stage 4) |
| Finale | `chapters/finale.py` | 92-94 | 436.98 | 449.26 | 12.3 s + 3.32 s tail (end 452.58) | 36 | U6, then the lift-off to the end framing | BUILT (stage 4) |

Total 452.580 s (7:32.6), 1332 spoken words (1332 by split()), 94 lines; end screen 436.580-452.580
lines 1-22: 289 words, 92.9 s
lines 23-47: 362 words, 120.9 s
lines 48-75: 398 words, 132.6 s
lines 76-94: 283 words, 94.1 s

Word balance per stage: stage 1 (lines 1-22) 289 words / 92.9 s; stage 2 (23-47) 362 / 120.9 s; stage 3 (48-75) 398 / 132.6 s; stage 4 (76-94) 283 / 94.1 s + the sound, render and pipeline work (the brief's guide: about 300 / 380 / 380 / 300). Pauses between chapters: 2.80 s (the turn); line 91's gap 3.0 s (the finale's lift-off). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`.

## What stages 2-4 must know

- **The voice is final** (see "The voice"). Timing: `ctx.L(i)` / `ctx.E(i)` / `ctx.W(i, word)` (words.json; a case-insensitive
  SUBSTRING of the SPOKEN text: check the word is not inside an earlier word of its line: e.g. "two" inside "twenty-two" /
  "thirty-two", "one" inside "twenty-one", "four" inside "fourteen" / "forty" / "twenty-four", "six" inside "sixty" / "twenty-six",
  "seven" inside "seventy" / "twenty-seven", "eight" inside "eighteen" / "eighty", "nine" inside "nineteen" / "ninety" (every year in
  the 1900s says "nineteen"!), "ten" inside "often", "cost" inside "costs", "plant" inside "plants", "price" inside "prices", "cheap"
  inside "cheaper", "soda" (twice in 62, 93), "Nirma" inside "Nirma's"; use `nth=` for a repeat; `python3 words44.py PROJECT A B` lists
  every word with its heard time). The turn lands on chapter n's J board at L(first) - 0.45; the chapter's first key is due at
  L(first) + 0.35 .. 0.55 on station A (even chapters: x = 27,000, travelling LEFT).
- **Rows go DOWN** (y = (ch - 1) x 3,000). Even chapters travel LEFT (station A at x = 27,000; arrows out point left).
- **The canal is the bottom of the frame** (the pan's floor ends at y + 960): nothing readable below y + 759 (the 74 % line at the hold
  zoom 0.9105); content x ± 1,830, y - 800 .. y + 780 (top 7 %); **keep camera centres within ± 30-40 of the station and the zoom at
  Z = 0.9105 (+ at most 0.006)** in holds (move the light with `light=` instead); a closer framing is fine when every text in it is
  wholly inside its readable box or wholly outside the frame (1A's opening at 0.93-0.968 is centred x - 450 .. x - 210 and the camera
  widens before the right-hand labels come).
- **No station may arrive half-empty or show a blank plate**: lay every station out on arrival (objects, axes, empty troughs, ghost
  labels without figures, pale plates with "?" digits) and light things on their words. **A label that carries a figure is never
  readable before its word** (`txt(..., t_in=word)`, ch01's `land(..., q_from=)`, `TinPlate(qmark=True)`).
- **Units**: 1 POUCH = 1 KILO (prices, one linear axis per chart, troughs from 0); 1 PAN = ₹100 CRORE OF SALES A YEAR (`F.UNIT_PAN`,
  `F.PAN_CR`) for V's FY2025-26 grid (71 pans standalone; soda ash 25.2, soaps and detergents 18.5, LAB 11.3, caustic soda 6.9, salt
  4.9, other 4.1) and VI's US bill (₹533 crore = 5.3 pans, ₹346 crore = 3.5 pans): say the unit on screen where it is first used;
  draw a new `PanGrid` item at the END of items.py. Market share: three dated cards at most, never a line; capacities: separate
  panels, never one axis.
- **Build stations from physical objects that move and change** (troughs that fill and pour, pouches that tip, tin plates painted on
  line by line, stencils sprayed, a tower that draws itself, a paddle that turns, heaps that grow, pans that fill or drain); cards
  only for labels and sources.
- **Callbacks set up in chapter I**: (a) **1C's four plates** (`ctx.loops`, A B C D): answer **A in II** (2F), **B in III** (3F), **C in
  IV-V** (5F), **D in VI** (6D), each with a NEW small `TinPlate` carrying the question and a rose tick (draw a `TickMark`-like item at
  the END of items.py: see L043's `TickMark`); stage 4 may tick 1C's four in the whole-world view. (b) **1A's troughs and packs**
  (`ctx.hook`: x, y, XL, XR, base, ppu, trL, trR): II's pack station (2C) can bring the plain pouch and carton back; the finale brings
  the two kilos back BIG with the ₹93 kilo (1B) and the soda ash heap (V). (c) **1E's spray tower**: II's process station (2D) puts a
  dry-mix pan beside it (1978 grade) with the 1981 case. (d) **1F's mixing pan**: II's "many hands" (2E). (e) The world itself: IV's
  Kalatalav (soda ash + salt works, 1997) is this salt works: light its pans.
- **CARE per chapter**: II (every "cheaper because" with its source; the 1978 grade and the 1981 case side by side; a court-upheld
  exemption; the jingle's title phrase only; no likeness of the founder; "as Business Today tells it" on the bicycle and packets);
  III (Wheel "in the 1980s", no pack; STING's expansion never; the two share cards dated and labelled, different measures; HUL's
  167 million as HUL's undated claim); IV (the 1997 quote on a RECREATION card; website capacities "the company says", dated READ 31 DEC
  2026; LAB 75,000 t/yr 1997 is SECOND: leave out or label); V (terms not disclosed; the ₹9,400 crore COMPUTED at the 2016 average rate;
  listings as dates; CONSOLIDATED / STANDALONE on every FY26 figure with SRC_AR26; shares of revenue COMPUTED); VI (honest limits,
  factual tone; the company's words on a RECREATION card; IISc general; "not advice"; `F.EDUCATION` in the world for the end screen).
- **Sizes** that read (world px at the hold zoom 0.9105; 1 world px ≈ 0.455 px at 1080p): headings (Cambay head) 104; hero figures
  (fig) 120-150; labels (head) 80-96; notes (Jaldi condb) **74-80** (72.4 is the 20 px floor; checks44 flags under); cards (Sahitya)
  76-84, headers and footers 74; pack tags 78. Measure long labels with `tw44.py` (Cambay and Biryani are WIDE). `TinPlate` shrinks a
  row to fit its width (watch SMALL).
- **Photos**: P01 placed in 5A by stage 3 (Searles Valley Minerals facility, Trona; Mds08011, CC BY 4.0; cropped clear of the
  signs; its credit on a manila tag on the print; photos.json, credits.md and the repo's assets/photos/ updated). Any further
  photo: LOOK at it, place it with `engine.Print(key, x, y, w, rot, t_in, pin=False, sfx=False)` with a credit line (74+), add it
  to photos.json and credits.md, copy the pair to the repo's `assets/photos/`, then `prep_assets.py --project films/L044_nirma`.
- **Sound** (stage 4): items cue their own sounds (`Trough` "pour" (with a dur), `TinPlate` / `Rule(sfx=True)` / `Bracket` /
  `PayoffBoard` / `NumeralLit` "paint", `Stencil` "spray", `SprayTower` "paint" + "hiss", `MixingPan` "scrape", `Copies` "tick",
  `Flash` "stamp", `RecCard` "pencil", `Ping` "pop"): synthesise them for THE SALT WORKS AT NOON (powder poured into a wooden trough,
  a tin plate set down, a brush of paint, a stencil spray, a steel paddle in powder, the diesel pump's slow thump at each turn, brine
  lapping, a far crow or kite once, wind over the pans); no cash register, no siren, no crowd chatter, no ticker beeps.
- **The end screen**: `meta.json` `end_screen` {start = L(92) - 0.4, end = the film's last second (16 s)}; the placeholder finale parks
  the whole salt works 6-54 % across from L(92) - 0.45 (the right 40 % is the dry earth beyond). Keep any frame-fixed overlay
  (`ctx.disclaimer`, off from `ctx.t_final`) and every closing text left of about 54 % then; the finale's key figures at about **56 px
  cap height** at 1080p (₹3 / ₹3.50, ₹13, ₹93, ₹2,520 CR, ₹1,846 CR), troughs and heaps large enough to read on a phone.

## What stage 3 must know (from stage 2)

- **Protected base**: facts.py md5 after stage 2 = **6f2cd8112f09c491118b399e4c12f729**. `insert_block44_s3.py` is READY (scratchpad
  and `tools/long_film/L044/`): `STAGE2_MD5` set, markers `# >>> STAGE-3 BLOCK BEGIN` / `# <<< STAGE-3 BLOCK END`, it strips only its
  own block and reads `facts/stage3_block.py`. Names already bound by stage 2 (scan before adding): `_q2`, `_s97`, `_s01`, every
  `S2A_*` .. `S2F_*` and `S3A_*` .. `S3F_*` (no `S4*` / `S5*` yet); `PAYOFF_OVERRIDE` holds 3 (U3); U4 / U5 are stage 1's drafts.
  `_q2(s)` asserts a RECREATION line word for word against the research docstring (reuse it for IV's 1997 quote and "including its
  competitors").
- `heroes44_s2.py` is the pattern for `heroes44_s3.py` (lines 48-75; set `n == 28`); run make_beats after it (0 warnings now).
- **Chapter IV starts at L(48) = 219.76** on 4A (x 27,000, y 9,000, travelling LEFT); III's last key is E(47) - 0.15 = 216.81 on 3F
  (x 27,000, y 6,000); scene.py's turn (U3 -> the canal -> J4) is unchanged. 3F's NEXT reads NEXT: IV · MAKING THE INGREDIENTS.
- **Line 56 ("Soda ash is made from salt and limestone")**: on screen tie it to THIS Gujarat salt works (the salt-and-limestone route:
  type "SALT + LIMESTONE → SODA ASH" with the → drawn by `items.Arrow` or typed in Jaldi, never in Cambay / Biryani; light this world's
  own pans: Kalatalav came "with Soda Ash and Industrial Salt (Salt Works)", 1997) and keep it visibly DISTINCT from the NATURAL soda
  ash of California in V (line 62: Searles Valley, "natural soda ash", trona from the ground): e.g. label IV's "MADE FROM SALT +
  LIMESTONE · GUJARAT" and V's "NATURAL SODA ASH · MINED · CALIFORNIA", different pictures (pans and a limestone heap vs a desert
  works), never one picture for both.
- **Items ready for IV-V** (items.py END; all opt-in; chapter I unchanged): `FileFolder` (a plain office file with typed rows: e.g. the
  1994 listing / 2012 delisting as dates), `StampMark` (a rose rubber stamp: LISTED · BSE 4 APR 1994 / DELISTED ...), `CaseCard` (a
  RecCard face down that flips on its word: the 1997 quote, "including its competitors"), `DropPlate` (a tin card set down: the
  separate capacity panels), `draw_plant` / `PlantSplit` (factory pictograms: Alindra, Kalatalav, Porbandar on a Gujarat inset),
  `draw_figure` / `Figures` (generic pictogram people: the plant builders, the US workforce; never a likeness), `PouchOutline`
  (dashed spots where something lands: no station arrives half-empty), `TickMark` (answer C in 5F: a NEW small plate + a rose tick,
  as 2F / 3F), `ShopCounter`, `Slips`, `SoundArcs`, `CostStack`, `RiverWash`.
- **Layout lessons**: the board puts a small thing at each station's outer corners (x - 2,060, y - 640 and x + 2,060, y + 560): a
  heap, a basket or a PLANK whose blade reaches x - 1,780 (top left) and crosses a heading / note starting at x - 1,830. Planks sit at
  **4B, 4D, 4F, 5B, 5F (top left)** and 4A, 4E, 5B, 5D (bottom right): start headings there at x - 1,760 and keep notes off (x - 1,830,
  y - 600) and off the bottom-right corner (hash in `SaltWorksBoard`; stage 2 did the same at 2B, 2D, 3D). Cambay is WIDE: card
  headers / footers must fit the card (measure with `tw44.py`; RecCard footers at 74 need card width + 100). A push-in is fine when
  every text in the close frame is wholly inside its readable box or wholly outside the frame: give labels that would straddle the edge
  a `t_in` after the pull-back (2A, 3C). Two stations in a row of two cards get monotonous: 2B pins two cards, 3A flips one.
- **Timing lessons**: 2-3 s lines (2F, 3F) hold their answer 1.5-2.5 s; a figure that lands during a whip is missed (3E's ₹93 lands
  when the camera arrives); when a hold is extended into the next line, start the next station's first key later (3D -> 3E).
- **Rule 5**: source names of 3+ words spoken in the same line must be reworded on screen (AS TOLD BY BUSINESS TODAY,
  THEBETTERINDIA.COM); card headers count too unless they are RecCard text (rule444 then reports them as accepted).
- **For stage 4** (carried here so it is not lost): the YouTube chapter at line 79 ("The US bill", `meta.json` `chapters`) also holds
  lines 84-86 (IISc on phosphates, the demerger proposed and withdrawn): retitle it in `make_meta44.py` (e.g. "The US bill, phosphates
  and a withdrawn demerger") and re-run it, keeping every chapter at least 11 s. Also: U1-U3's third line is still being painted as
  the camera lands (see "Unsure (stage 2)"): start PayoffBoard earlier in stage 4's continuity pass.

## What stage 4 must know (from stage 3)

- **Protected base**: facts.py md5 after stage 3 = **4612a10a4470b556ac3fb92d0063c58c**. `insert_block44_s4.py` is READY (scratchpad and
  `tools/long_film/L044/`): `STAGE3_MD5` set, markers `# >>> STAGE-4 BLOCK BEGIN` / `# <<< STAGE-4 BLOCK END`, it strips only its
  own block and reads `facts/stage4_block.py` (dry-tested on a copy). Names already bound by stage 3 (scan before adding): `_fy`,
  `_mm`, `_fx16`, `_other`, every `S4A_*` .. `S4F_*` and `S5A_*` .. `S5F_*` (no `S6*` yet); `PAYOFF_OVERRIDE` holds 3 (U3) and 5 (U5);
  U4 / U6 are stage 1's drafts. `heroes44_s3.py` is the pattern for `heroes44_s4.py` (lines 76-94; `n == 19`); run make_beats after.
- **Chapter VI starts at L(76) = 355.21** on 6A (x 27,000, y 15,000, travelling LEFT); V's last key is E(75) - 0.15 = 352.26 on 5F
  (x 27,000, y 12,000); scene.py's turn (U5 with the override -> the canal -> J6) is unchanged. 5F's NEXT reads NEXT: VI · WHAT
  CHEAP COSTS and 1C's plate D is lit there (answer D in 6D, as planned).
- **Items ready for VI and the finale** (items.py END): `PanGrid` (VI's US bill as pans: ₹533 crore = 5.33 pans, ₹346 crore =
  3.46 pans; `segs` fill in order, true to scale; `by="cols"` makes bands; the bill is a charge, not sales: say what a pan stands for
  there, e.g. "1 PAN = ₹100 CRORE"), `TintHeap` (the finale's soda ash heap beside
  the powder heap: white / kraft-tinted, areas to scale as in 5E: r ∝ √value), `CoastMap` (`route` map: Trona; `gujarat`), `Drum`,
  `CementBags`, `StakeRing`, `FileFolderLand` (use it, not FileFolder, for any row with a date or figure), `TickMark` (answer D).
- **Callbacks set up in IV-V**: 5E's grid and heaps (soda ash ₹2,520 CR > soaps + detergents ₹1,846 CR, STANDALONE, FY2025-26,
  ANNUAL REPORT, 28 MAY 2026) for line 93 and the finale; 5A's route / Trona and P01 for VI's US bill (6B); 4D's pans (this world) for
  the finale's whole-world view; 1C's plate D is lit at 5F.
- **Photo**: P01 is placed (5A) with its credit; `credits.md` lists it (CC BY 4.0, Mds08011). The credit must also reach the video
  description (tools/fetch_photo.py's docstring says upload.py adds the credit from the photo's .json; stage 4 should check how
  the film's pipeline files name the photo: repo asset `assets/photos/searles_mineral_facility_trona.json`, short credit "Photo:
  Mds08011 / CC BY 4.0 (Wikimedia Commons)"). The map-data credit (Natural Earth, public domain) is in credits.md.
- **Still for stage 4 (carried from stage 2)**: U1-U5's third line is still being painted as the camera lands, and PayoffBoard types
  figures on letter by letter (see "Unsure (stage 3)"): start PayoffBoard earlier in scene.py (L043 used E - 0.70) so every payoff is
  whole before the camera arrives; retitle the YouTube chapter at line 79 ("The US bill", `meta.json` `chapters`) in `make_meta44.py`
  (it also holds lines 84-86), keeping every chapter at least 11 s.
- **Rule 5 traps met in IV-V** (for VI): three-word names spoken in a line cannot be typed while it is spoken (Searles Valley
  Minerals went on Nirma's own RECREATION card); dates spoken word for word ("28 May 2026") trip make_beats (BOARD'S REPORT DATED
  ...); "a day" / "a year" after a number (EACH DAY / EACH YEAR); "its own powder", "first cement plant", "linear alkyl benzene",
  "natural soda ash", "made from salt" all avoided on screen. W() traps: "seven" inside "ninety-seven" (line 50: nth=1), "rupees" twice
  in 73 (nth=1), "twenty" in 73 is the right one.
- **Layout lessons from IV-V**: TinPlate auto-shrinks long rows under the 20 px floor (pad 56-80 on plates of 1,000-1,200 or split the
  row); Cambay's figures are old-style (a "7" sits lower than the capitals: OVER 7 LAKH); a RecCard's footer must end above y + 759
  (need_h for 3 lines at 80 is 665); CementBags / PanGrid must be z 41 over a TinPlate (z 38); a tinted TintHeap needs rgb sum < 700
  for the tint to show; place map labels over clear land or sea (the 1:50m coast runs through long labels).

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the chapter
is a placeholder (the camera visits its six stations over a TO BUILD line), so the film always builds. Copy the shape of
`chapters/ch01.py` (one block per station, A ... F, each ending with its camera keys (`hold()`)). `ctx.Land(...)` RETURNS a Num;
wrap it in `add(...)` (ch01's local `land()` does both, with `q_from=` for the "?").

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) - 0.3, E(last) + 0.4]`. Items may appear up to 0.8 s before
   `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there.** First key at `L(first) + 0.35 ..
   0.55`, last key at `E(last) - 0.15`. Chapter 6 ends on its last station at `E(91) - 0.15`; the finale owns everything after.
2. **Own stations only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1830`, `y - 800 .. y + 759`.
   Do not draw on the J / U boards. End the chapter with a rose `Arrow` out of station F in `ctx.along(n)` and a
   `Veil(ctx.board, ..., strength=0.30)`.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived arithmetic is
   fine when facts.py asserts it: add the assert in a NEW block at the END of facts.py, above the "later stages" line, with
   insert_block44_sN.py; scan for names already bound first). **A fact lands at once**; never a rolling number.
4. **Honesty labels and CARE rules** above. Recreations go in `photos.json` `recreations` (R4 ...).
5. **Show a phrase one way** (`rule444.py PROJECT first last`; `make_beats.py`).
6. **One accent: BRINE ROSE** (`ACC` marks, lit numerals, key figures; `ACC_DK` type on cream paper; `ACC_LT` a fill). `INK` type,
   `MUTE` notes, `GHOST` unlit; white powder / teak / kraft are materials, not meanings.
7. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New reusable
   items go at the END of `items.py` (add a line to its docstring); chapter I must draw exactly as before.

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`) |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once (font fig by default; returns the Num: add it) |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.ulabel(ch)` its U board, `ctx.jlabel(ch)` its J board, `ctx.along(ch)` the direction, `ctx.row_y(ch)`, `ctx.wood_y(ch)` (the middle of the canal) |
| `ctx.frame(t, x, y, w=3660, h=1580, zoom=None, rot=0, strength=0.18, radius=None, light=None)` | camera + light key framing a block (its centre 42 % down); returns the zoom; ch01 holds at zoom 0.9105 |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down |
| `ctx.head(text, x, y, t, size=110)`, `ctx.note(text, x, y, t, size=80)` | a heading painted on the salt (`Inlay`; pass align="left"); a small note (condb) |
| `ctx.loops`, `ctx.hook` | 1C's four `TinPlate`s (A, B, C, D); 1A's troughs and geometry (x, y, XL, XR, base, ppu, trL, trR) |
| `ctx.F`, `ctx.INK`, `ctx.MUTE`, `ctx.FINK`, `ctx.FMUTE`, `ctx.ACC`, `ctx.ACC_DK`, `ctx.ACC_LT`, `ctx.ON_ACC`, `ctx.GHOST`, `ctx.CARD` | facts and colours (more in items.py: SALT, CLAY, BRINE, TEAK, KRAFT, POWDER, TIN ...) |
| `ctx.board`, `ctx.band`, `ctx.disclaimer`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.SaltWorksBoard`; `Veil(ctx.board, x0, y0, x1, y1, t, strength=)`), the caption mask, the frame-fixed honesty line, the payoffs (`PayoffBoard`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(91) + 0.1`) |

Items (items.py docstring): `SaltWorksBoard`, `NoonLight`, `salt_tex`, `clay_tex`, `brine_tex`, `teak_tex`, `powder_tex`, `tin_tex`,
`draw_heap`, `draw_pack`, `Trough` (`top_y(v)`, `value(t)`; fill keys; `src=` the pour's source; `lit=`; `inner=`), `Pack` (kind,
tag, tilt / fill keys, lit, `drop_in`), `Copies` (`fill_first`), `PowderHeap`, `TinPlate` (lines lit on times, marks, auto-fit,
`qmark`, `row_y()`), `SprayTower` (`geom()`), `MixingPan`, `Stencil`, `PayoffBoard`, `NumeralLit`, `Inlay`, `LitTxt`, `Tag`, `RecCard`
(`need_h`, `.quote`), `Rule`, `Arrow`, `Bracket`, `Ring`, `Ping`, `wrap_words`, `BoardBand`, `Veil`, `Flash`, `type_fade`, `Disclaimer`.

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L044_nirma/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L044_nirma/probe_ch.py 2 --extra 120.5,130    # add in-between moments
python3 films/L044_nirma/probe_ch.py 0 --times 103,104.5 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L044_nirma/probe_ch.py 7                      # the finale (lines 92-94 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L044_nirma --t0 T0 --t1 T1 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
T=/tmp/claude-0/s/304593061043/scratchpad/L044/tools
python3 $T/checks44.py films/L044_nirma T0 T1 0.25      # layout checks (EDGE / LOW / SMALL / OVER)
python3 $T/clear44.py films/L044_nirma T0 T1 0.25       # clearance (NEAR / BAR / LINE at 24 px)
python3 $T/rule444.py films/L044_nirma FIRST LAST       # rule 5
python3 $T/strips.py films/L044_nirma OUT.jpg t0:t1:6 ...
python3 $T/frames.py out/draft_ch02.mp4 OUT.jpg t1,t2,... 5 "labels|..."
python3 $T/still44.py films/L044_nirma OUT.jpg t [x0,y0,x1,y1];  python3 $T/hdsheet44.py films/L044_nirma OUT.jpg t1,t2,... [cols]
```
A probe sheet takes about 10-30 s; checks44 / clear44 over a 110 s chapter under a minute (no rendering). render.py leaves
`out/chunks/`: delete it; keep 8 GB free (the disk had about 13 GB free on 1 Jan 2027). `L044_PROJECT=<dir>` makes probe_ch.py probe a
scratch copy (`make_est44.py` builds one with symlinks and an estimated timing).

## Helper scripts

Scratch: `/tmp/claude-0/s/304593061043/scratchpad/L044/tools/`; durable copy with a README: `tools/long_film/L044/` (copy it back to
the scratchpad if the scratchpad is gone: `*.py` / `*.sh` -> `scratchpad/L044/tools`, `facts/` -> `scratchpad/L044/facts`,
`names.txt` / `names_test.log` / `script_voiced.json` / `script_frozen.json` / `voice_hash.txt` -> `scratchpad/L044/`). Stage 1 wrote:
`make_script44.py` (text / spoken / gap: do NOT re-run), `heroes44.py` (hero / typed / fact_notes; asserts the voice fields against
`script_voiced.json`), `assemble_facts44.py` (built facts.py: do NOT re-run once a later block exists), `make_meta44.py` (meta.json +
the description measured as upload.py builds it), `set_tail44.py`, `chtable44.py`, `make_est44.py`, `name_test44.py` (+ `names.txt`,
`names_test.log`), `chatterbox44.py`, `splice44.py` + `splice_chain44.sh` (re-voice ONE line; ALWAYS pass `REQUIRE=<word>`; re-split
between two splices in one take), `medium_check44.py`, `freeze44.sh` (voice_hash.txt + the frozen script copies), `checks44.py` +
`checks_lib.py` (L044 cap heights), `clear44.py` (Trough counted as a bar), `rule444.py` (RecCard quotes reported as accepted),
`words44.py`, `tw44.py`, `still44.py`, `hdsheet44.py`, `strips.py`, `frames.py`; `insert_block44_s2.py` (a TEMPLATE for stage 2: set
`STAGE1_MD5` to facts.py's stage-1 md5 above, write `facts/stage2_block.py`). Stage 2 wrote: `facts/stage2_block.py` (the STAGE-2
BLOCK; inserted by `insert_block44_s2.py`, STAGE1_MD5 set), `heroes44_s2.py` (hero / typed of lines 23-47; asserts the voice fields
of all 94 lines), `pixdump44.py` + `pixcmp44.py` (dump 1080p frames of a build as .npy / compare two dumps: the chapter I
pixel-identical check), `insert_block44_s3.py` (a TEMPLATE for stage 3: STAGE2_MD5 = facts.py's md5 after stage 2, markers STAGE-3
BLOCK, reads `facts/stage3_block.py`). Stage 3 wrote: `facts/stage3_block.py` (the STAGE-3 BLOCK; inserted by `insert_block44_s3.py`), `heroes44_s3.py` (hero / typed of lines 48-75), `map44.py` (maps44.json from Natural Earth land-50m via world-atlas@2), `hdframes44.py` (1080p frames of one build), `insert_block44_s4.py` (a TEMPLATE for stage 4: STAGE3_MD5 set, markers STAGE-4 BLOCK, reads `facts/stage4_block.py`); it changed `clear44.py` (PanGrid and CementBags count as bars). All in both places; the README lists them.

Stage 4 wrote (both places; the README lists them): `facts/stage4_block.py` (the STAGE-4 BLOCK; inserted by `insert_block44_s4.py`), `heroes44_s4.py` (hero / typed of lines 76-94), `ucheck44.py` (U boards off frame while painted), `camdump44.py` (camera + light of frames f0..f1 as .npy: the render-while-building check), `cuekinds44.py` (item classes and their cue kinds), `seeksheet44.py` (seek-based review sheets from a long render), `word_mask44.py`, `mix_check44.py`, `endcheck44.py`, `rechunk44.py`, `desc_measure44.py` (L043's stage-4 helpers for this film); it changed `make_meta44.py` (chapter titles, the dated description, the thumbnail note). In the film folder: `render_final.py`, `make_sfx.py`, `make_score.py`, `mix_final.py`, `burn_captions_end.py`.

## Known quirks and traps

- Fonts: `fig` / `head` Cambay Bold (caps 0.688; ₹ × · – ÷ ≈ ½ ¼; NO →: draw `items.Arrow`), `cond` / `condb` / `label` / `labelm` /
  `hand` Jaldi Regular / Bold (caps 0.607: **74 is the safe floor** at the hold zoom; ₹ × · – → ÷ ≈ ½ ¼), `serif` / `serifb` Sahitya
  (caps 0.637; ₹ × ¼ ½; NO →), `display` Biryani Black (caps 0.758; ₹ – — ¼ ½; NO × and NO →). F.SRC_CPI's "→" is drawn in condb
  (Jaldi has it); never put "→" in head / fig / serif / display text (PAYOFF[3]'s "→" is drawn by PayoffBoard in condb).
- The look is LIGHT (dark ink on white salt, rose marks): `Txt` shadows are off (kit style "studio", overridden in scene.py);
  `Veil` redraws the board; `film.fade_out = 0`. The spotlight dims with a warm grey-brown (LOOK dim (112, 98, 84)); keep focus
  `strength` about 0.10-0.18 (more turns the salt muddy).
- `kit.Txt` / `Inlay` default to CENTRE alignment: pass `align="left"` for left-anchored labels (ch01's `paint_()` defaults to left).
- `TinPlate(x, y, w, h, t_in, lines=[(text, size, font, rgb, lit_t)])`: rows are PALE from t_in and lit at lit_t (no blank plate);
  each row shrinks to fit `w - 2 x pad` (can fall under the floor: checks44 flags SMALL); `marks=[(i, t)]` underline in rose;
  `qmark=True` hides digits as "?" until lit.
- `Trough(x, base_y, w, ppu, top_units, t_in, fill=[(t, v)], src=(x, y))`: a falling powder stream shows from `src` while the fill
  rises; the trough's full length spans the axis (`inner=` can shorten it, but a short trough reads as a smaller scale: avoid).
  `clear44.py` counts a Trough's whole box as a bar: a label over another trough's empty upper part is flagged (1B was re-laid out
  for that).
- `Pack`'s tag sizes itself to its text; keep tags to one short word or two (tags at 78 world px).
- `checks44` counts a `Txt` as visible from its `t_in`; items with `texts_for_check` from `t_in + 0.6`. It reads texts from
  `texts_for_check` (TinPlate, Pack tags, Stencil, PayoffBoard, RecCard, Tag).
- `SaltWorksBoard` caches a far view below zoom 0.09. The canals (with the footbridge and the pump) are drawn by the board (`_canal`).
- A render worker re-loads scene.py, the chapters, items.py and facts.py for every chunk: never leave a half-written file in the
  film folder while a render runs; never change the timing while a render runs.
- make_beats' chronology lint reads ANY 4-digit 1000-2099 number in `text` as a year. Its rule-5 check is a SUBSTRING test of typed
  phrases (3+ words, split at "+ · , ;") against the caption text, digits included.
- `nohup setsid CMD &` prints "Done" at once (setsid forks): check with `pgrep -fa`.
- Chatterbox voiced the 94 lines in about 51 min with 4 threads while probes ran; an L043 `film_spec.py` / ffmpeg job of
  another stage shared the CPUs for the first minutes. Whisper medium on all 94 line clips about 20 min.
- `tools/film_build.sh ... voice` without `KEEP_TAKES=1` would re-voice everything (the voice would change): never run it.
- Wikimedia's API answered "too many requests" and Openverse did not answer (1 Jan 2027): the film is drawn.
- (stage 3) The Commons API answered on 1 Jan 2027 (evening): P01 was fetched with its licence (extmetadata) through the thumb.wikimedia.org 3840 px rendition (upload.wikimedia.org's thumb path returned an error page). cdn.jsdelivr.net is reachable (world-atlas). `maps44.json` is read by items.load_maps() (cached per process).
- (stage 3) render.py leaves `out/chunks/`: deleted after the drafts. A render worker reloads every film module per chunk: stage 3 stopped one V draft, fixed, and re-rendered rather than edit during a render.

- (stage 4) `tools/film_build.sh ... final` would drop the custom cue list and re-render everything: never run it; the chain is `render.py --cues` (finale._sound), `make_sfx.py`, `mix_final.py --stems`, `make_sfx.py` again (the guard hears the ducked score), `mix_final.py --stems`, `render_final.py`, `burn_captions_end.py` (+ `--srt-only`), `tools/film_spec.py`.
- (stage 4) The board's legend card lay over U6 and the left of 6F (x -7,800 .. -800): chapter 6 sets `ctx.board.legend = ()`.
- (stage 4) A long `ctx.Land` / Txt in the finale is sized in px at 1080p through the end zoom (about 0.0175): `Rule` widths there are huge in world px, so clear44 counts even a short tick as a "long line" (keep labels 7+ px from ticks).

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the voice (built,
      checked with small.en and medium.en, FROZEN), meta.json, photos.json (no photo; R1-R3) + credits.md (draft), LAYOUT.md, the
      scaffold (scene.py, items.py, probe_ch.py), chapter I built, probed, checked (checks44, clear44, rule444, make_beats),
      stripped, 720p draft with its frames sheet; helper scripts in `tools/long_film/L044/`.
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and
      `fonts/` with the film (the owner's job: this stage does not commit or push).
- [ ] `pipeline/briefs/looks_used.txt`: add THE SALT WORKS AT NOON (L044) (pipeline is read-only for film stages: the owner's job).
- [x] Stage 2: chapters II-III (`ch02.py`, `ch03.py`; lines 23-47); answers A (2F) and B (3F); STAGE-2 BLOCK; heroes 23-47; R4-R8
      in photos.json and credits.md; probe sheets, strips, 720p drafts + frames sheets; checks44 / clear44 / rule444 / make_beats clean;
      chapter I pixel-identical.
- [x] Stage 3: chapters IV-V (`ch04.py`, `ch05.py`; lines 48-75); answer C (5F); the pan grid; STAGE-3 BLOCK; heroes 48-75; P01
      placed with its credit; maps44.json; R9-R11; contact sheets, strips, 720p drafts + frames sheets; checks44 / clear44 / rule444 /
      make_beats clean; chapters I-III pixel-identical.
- [x] Stage 4: chapter VI (`ch06.py`; lines 76-91), the finale (`finale.py`; lines 92-94), continuity, sound and score, the full render
      and captions, the thumbnail, the pipeline files, credits.md final (see "Done (stage 4)").
- [ ] The owner: re-check Nirma's results page before upload (Q3 FY27 results may land about 11 Feb 2027: the voice and screen are dated
      "FY2025-26, annual report of 28 May 2026" and "as of the November 2026 results", so nothing is wrong, only older; if a new US
      charge, sale or restructuring appears, add a dated note to the description); re-check a dated report of Wheel's 1 kg MRP (₹93,
      reported 10 Nov 2026) and Nuvoco's capacity. After this film is public, set Short 163's "Related video" to it (Studio only).
