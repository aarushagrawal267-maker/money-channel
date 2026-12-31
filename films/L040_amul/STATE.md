# L040_amul: build state (read this first, then LAYOUT.md)

STATE: FINISHED (stage 4 done, 31 Dec 2026 UTC). Stage 4 built chapter VI (`chapters/ch06.py`, lines 78-93; OPEN QUESTION C
answered in 6C) and the finale (`chapters/finale.py`, lines 94-95, the end screen), a STAGE-4 BLOCK in facts.py (**md5 after stage 4:
0759a6b0948eb7305b1310bf85ef6da1**), 5 new items, R9-R12, the optional 1B polish, the continuity pass, the sound (synthesised effects
of a village yard at first light, a code-made handpan / viola / clay-pot score in A major at 72 bpm, mixed to −15.0 LUFS / −1.5 dBTP),
the full 1080p render (`out/final.mp4`, 457.90 s) and its review, the captions (`out/final_captions.mp4`, `out/captions.srt`), the
thumbnail (`thumb_t` 22.1) and the upload files (`tools/film_spec.py`: `pipeline/specs/L040_amul.json`, `output/L040_amul.mp4`,
`output/L040_amul_thumb.png`, `output/L040_amul_chapters.txt`; the description 3,570 bytes). See "Done (stage 4)". The voice was
not touched. Nothing is uploaded, scheduled, committed or pushed.

Stage 3 (same day) built chapters IV (`chapters/ch04.py`, lines 52-68) and V (`chapters/ch05.py`,
lines 69-77) to the full standard (OPEN QUESTION B part 2 answered in 5D), fixed 1B's buffalo (now `BuffaloTop`, horns, ears
and tail readable at 1080p), added a STAGE-3 BLOCK at the end of facts.py, hero / typed of lines 52-77, 12 new items at the end
of items.py, recreations R7-R8, self-review (contact sheets, strips, 1080p landing sheets, two 720p drafts with frames sheets,
checks40 0 findings over 0-365 s, rule440 only the accepted card quotes, make_beats 0 warnings). The voice was not touched.
Chapter VI and the finale are placeholders. Nothing is uploaded, scheduled, committed or pushed. **md5 of facts.py after stage 3:
3d59d600772e91e9e027971c4f355ae3** (= stage 4's protected base).

Stage 2 (same day) built chapters II (`chapters/ch02.py`, lines 24-38) and III (`chapters/ch03.py`,
lines 39-51) to the full standard (OPEN QUESTION A answered in 2F, B part 1 in 3D), a STAGE-2 BLOCK at the end of facts.py,
hero / typed of lines 24-51, 22 new items at the end of items.py, recreations R3-R6, self-review (contact sheets, strips,
1080p landing crops, two 720p drafts, checks40 0 findings, rule440 only the accepted card quotes, make_beats 0 warnings). The
voice was not touched. Chapters IV-VI and the finale are placeholders. Nothing is uploaded, scheduled, committed or pushed.

Stage 1 (same day) built the facts (MODEL BLOCK verbatim + FILM BLOCK, every assert passes), the
script (lint 0 warnings), the voice (Chatterbox; built, checked with small.en and medium.en, lines 2, 32, 34, 59, 71, 95 re-voiced, FROZEN),
meta.json, the look and LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py) and chapter I to the full standard, with
self-review (probe sheets, strips, a 720p draft, checks). Chapters II-VI and the finale are placeholders (the film builds and
probes end to end). Nothing is uploaded, scheduled, committed or pushed.

Long cinematic film, 1920x1080, **7:37.9 (457.908 s)**, 95 lines, **1,374 spoken words** (by `split()` of `spoken`), 6 takes (= the 6
chapters; lines 94-95, the finale, are inside take 6). **"How Did Amul Start? 250 Litres a Day to 3.1 Crore Litres"** (56
characters: the analytics' question form first ("How did Amul start?" is the searched phrase), the curiosity gap the hook and
chapter V pay off, the unit clear (litres on both sides; "3.1 crore" alone would read as rupees); never "Business Model" (the
098 Short owns that phrase); `title_alternates` in meta.json). Airs **Fri 5 Feb 2027, 23:30 IST** (= 2027-02-05T18:00:00Z). A
NEW topic, pillar **business**, currency INR (lakh / crore), India first. Facts ONLY from the verified research of 31 Dec 2026
(`pipeline/specs/L040_amul_research.py`, `..._sources.md`): no new research. Related films: 098_amul (the Short, 23 Dec 2026:
the door into this film; its FY2025-26 figures return only briefly in chapter V; its jug and can drawings, its "about a third
elsewhere" bar and its lesson line are NOT reused), L038 (CARE habits copied: many hands, roles and dates, dated "today"
figures, labelled measures), L035 / L032 (tone: product and mechanism first, no hero). Built in 4 stages: stage 1 (this)
facts, script, voice, metadata, photos, layout, scaffold and chapter I; stage 2 chapters II-III; stage 3 IV-V; stage 4 VI,
the finale, continuity, sound, the full render, thumbnail and pipeline files.

## CARE RULES (every stage, every frame; from the research file's CARE / LEFT_OUT sections and the brief)

- **NO POLITICS.** No minister, party, Chief Minister, President or Prime Minister named, shown, praised or blamed; "the
  government" (of Bombay State, of India) with dates. The independence-era leaders who advised the farmers and called the
  Samarkha meeting are OUT ("farmers' leaders called a meeting at Samarkha on 4 January 1946", line 14). Who laid the 1954
  stone, who opened the plant, the 1964 visit that led to NDDB: OUT ("in 1964 the government decided to copy the model
  nationally; NDDB was set up in 1965", lines 52-53). No ceremony or visit photos. Party control of boards, the Nandini row,
  the 2025 federation launch, GST: OUT.
- **People by role and dates.** Tribhuvandas Patel: founding chairman (1903-1994), role only (1E). Verghese Kurien: "an
  engineer who became the union's general manager" (posted to the government creamery at Anand, 13 May 1949; manager from
  April 1950, then general manager to July 1973; NDDB chairman 1965-1998; GCMMF chairman 1973-2006; 26 Nov 1921 - 9 Sep 2012).
  H. M. Dalaya: dairy technologist (1921-2004). Living people (Jayen Mehta, Ashokbhai Chaudhary, Sudha Narayanan) by role and
  their own published words only. **No portraits of anyone** (rights uncertain); no AI images of Kurien, Patel, Dalaya or the
  strike: name chits only.
- **NO HERO WORSHIP, no honorifics** ("Father of the White Revolution", "Milkman of India", "visionary", "legend": OUT; the
  UNI 2006 headline's honorific is never quoted). Many hands (line 6: farmers, milk testers, engineers, donors and lenders,
  buffaloes; later: Dalaya's team, UNICEF, New Zealand, FAO, the EEC/WFP, the World Bank, NDDB's people, timing). Kurien's own
  line is the antidote: "They can hire me, they can fire me." (line 47). Never "one man built Amul".
- **FOLKLORE OUT:** the powder-on-the-forehead story, who named Operation Flood, Manthan's "two rupees each", Amul girl
  stories, "longest-running ad campaign".
- **Exact wording:** "about 250 litres" (never 247); "two village societies when it began pasteurising in June 1948" (never
  "two societies at registration": line 20 says "from just those two village societies" about June 1948); GCMMF's founding
  turnover Rs 121 crore with its source (GCMMF's 2023 statement; never "49 crore", never the "36.5% CAGR"); "first in the
  world" only as "Amul says" (line 34) or "experts abroad had said buffalo milk could not be spray-dried".
- **THE DATE RULE (strict): every "today" figure carries its date and source ON SCREEN** (`F.SRC_FY26` "FY2025-26 · GCMMF · 5
  APR 2026" for sales ₹73,450 crore, the Amul brand over ₹1 lakh crore, 3.6 million / 36 lakh farmers, 31 million litres a
  day, 18 unions; `F.SRC_BAHS` "BAHS 2026 · RELEASED 26 NOV 2026" for 253.81 million tonnes and 492 g a day; `F.SRC_80` "GCMMF
  STATEMENT · 11 NOV 2026" for the 80% share; `F.SRC_WEB` "AMUL.COM · READ 31 DEC 2026" for the undated 18,600 societies).
  Never the dated 31 million and the undated 35 million in one line (35 million is not used at all). Prices keep their dates
  (Taaza ₹62, Gold ₹80 from 12 Nov 2026; ₹895 per kg fat from 1 Dec 2026). A dollar figure only as "over $10 billion".
- **ATTRIBUTE THE RUPEE SHARE every time:** "GCMMF says 80% of what consumers pay goes back to farmers (11 Nov 2026)" - its
  own figure, not an audit (line 75 says so); no "elsewhere one-third" bar; never multiply turnover by 80%; no per-farmer
  income, no revenue per litre, no profit figure (none was found).
- **DIFFERENT MEASURES, labelled, never joined in one line:** litres (co-operative) vs tonnes (national); availability (g/day =
  production / population) vs consumption ("availability, not what each person drinks"; 1970's 107 g and 1994's 193 g are
  "consumption" in the sources); GCMMF's own sales vs the Amul brand's (GCMMF + member unions); FAO 22% (2022) vs DAHD 25%
  (2025-26). Money is nominal unless labelled COMPUTED (CPI-adjusted, World Bank); prefer the real "about 15 times" over the
  nominal 607x.
- **HONEST LIMITS are part of the story (chapter VI)**, each attributed and dated, factual tone, no "scandal" framing: outside
  money at both key moments; a sheltered market (Narayanan, 2019); copies struggled where state governments interfered or
  local politics and caste intruded (World Bank 1998; Narayanan 2019); the burden on women (Narayanan); the 2015 "behave like
  multinationals" charge (observers she cites); the March 2006 board fight (only: a board majority moved against him; he
  resigned on 20 Mar 2006; never the "orchestrated" claim); the Dec 2026 squeeze (fat price +2.3% vs a 70 kg feed bag +11.6%,
  one district union, one month, "as reported"); Kurien's 1987 caution.
- **NO INVESTMENT ANGLE:** Amul / GCMMF is a co-operative and not listed; no share, no "if you had invested". On screen: "For
  education only." (`F.EDUCATION`; with `F.NOT_LISTED` in V, VI and the closing rows).
- **LOGO AND MASCOT:** no Amul logo as artwork; the mascot and Amul's ads are never reproduced, redrawn or imitated (no
  butter-paper livery, no red-and-white brand colours, no girl). `assets/photos/amul_butter_pack.jpg` and
  `assets/photos/amul_billboard.jpg` are NOT used. The name AMUL may be painted in lime (2E) as a word, never as the logo. A plant
  photo with signage in the background is acceptable with credit (none in stage 1). Drawn cans, sacks, crates and tins are
  generic (`F.DRAWN`).
- **A drawn document (RECREATION) may quote only words in the research file** (`RecCard`; `F.RECREATION`; listed in
  photos.json `recreations`).

## Honesty rules (screen)

- **Facts land at once**: `ctx.Land(...)` (no roll; `spin_from=` shows "?" until the word), a lit `Chit` (subs hidden until
  `lit_t`; a chit whose subs carry figures APPEARS on its word, so no blank card shows), a `Paint(lit_t=...)` (hidden until its
  word; `ghost=True` only for labels WITHOUT figures), a `LitTxt`. Cans ARRIVE can by can (`CanGrid` keys), but the figure
  beside a grid is a separate Land: no typed number ever passes through a wrong value. A label that carries a figure is never
  readable before its word (the frame-0 hook figures are the one exception: they ARE the hook). Never draw empty can slots for
  a count that lands later (they would show the count early).
- **Rule 5 (show a phrase one way)**: never type 3+ consecutive words the narrator says in that line (`rule440.py`; and
  `make_beats.py` for typed phrases of 3+ words that appear in the caption text). Accepted exceptions (chapter I): the frame-0
  question HOW DID 250 LITRES A DAY / BECOME 3.1 CRORE? (it is the hook; line 2 says "... litres a day"); the quotes on
  RECREATION cards (lines 13, 16). Rule 5 bit in stage 1 (re-worded: the loop chits TOO MUCH MILK? -> SURPLUS MILK; BY
  BOMBAY'S MILK COMMISSIONER -> BY THE MILK COMMISSIONER; GOVERNMENT OF BOMBAY -> dropped; CONTRACTORS AND MIDDLEMEN -> two
  chits CONTRACTOR / MIDDLEMAN; 3.1 CRORE L -> 3.1 CRORE + LITRES EVERY DAY; END OF 1948 -> DEC 1948). Watch: "village
  societies" (2 words are fine), "one member, one vote" (line 43), "they can hire me" (a quote card only), "first find a
  Bombay", "operation flood", "sheltered from global competition", "the burden on women", "behave like multinationals",
  "whoever owns the route", "a big claim deserves", "two village societies" (line 94).
- **Chronology lint** (make_beats reads any 4-digit 1000-2099 number in `text` as a year; take 1 is exempt): after take 1,
  years in `text` only move forward: take 2 1949, 1950, 1953, 1955; take 3 1964; take 4 1964, 1965, 1968 (1968-69), 1970,
  1973, 1996, 1998, 2025 (2025-26); take 5 2025, 2026; take 6 2026 only. Chapter VI's back-references (Narayanan 2019, the
  World Bank 1998, 20 Mar 2006, Kurien 1987) are in words; their dates are ON SCREEN only. The voice is frozen anyway.
- Honesty labels in facts.py: `F.RECREATION` ("RECREATION · REAL WORDS"), `F.COMPUTED`, `F.NOMINAL` ("ALL ₹ FIGURES NOMINAL
  UNLESS MARKED COMPUTED"), `F.EDUCATION`, `F.NOT_LISTED`, `F.DRAWN`, `F.ILLUSTRATION`, `F.NOT_TO_SCALE`,
  `F.TRUE_SCALE_NOTE`. Recreations go in photos.json `recreations` (R1, R2 in chapter I; add R3 ...).

## The look (details in LAYOUT.md)

**THE OTLA AT DAWN.** A Gujarati village milk society's collection yard seen from straight above at first light: six long
raised otla platforms of hand-smoothed lipan clay (warm brown, the hand's swirls, hairline cracks) with lime-washed borders,
one per chapter (rows go DOWN; odd rows run right, even rows left); dark cart tracks with wheel ruts between them (under the
burned captions); generic aluminium cans drying upside down, a brass lota and tumbler on an indigo cloth, a coil of jute rope
and a wooden hand-cart between the stations; an indigo-painted tin signboard (J: numeral, title, sub; the numeral repainted
neel as its chapter starts) and a black slate (U: the payoff chalked as the chapter ends) at each row's end; a low dawn sun
from the upper left throws long shadows to the right; neem-leaf shadows drift over the clay. **THE UNIT: ONE CAN = 250 LITRES**
(the whole June 1948 day) and **ONE POOL = 10,000 CANS** (an Olympic pool, 50 × 25 × 2 m = 25 lakh litres); the hook is true
scale (area at a pool's 2 m depth). Physical objects that move and change (cans that arrive in waves, sealed cans for the open
questions, a milk route whose flow stops, day chits that flip, rubber stamps, spilt milk, hand prints); cream receipt chits
(held down by a pebble) for labels and sources only; lime paint on the clay for headings and figures; RECREATION cards in Rasa
for real words. **ONE accent: NEEL** (the light indigo-blue of a lime-and-indigo wall wash). Type: Baloo Bhai 2 (fig / head),
Hind Vadodara (cond / condb / label), Rasa (serif): the Gujarati members of their families. New for the channel (checked
against `films/*/STATE.md` and `pipeline/briefs/looks_used.txt`).

## Done (stage 4, 31 Dec 2026): chapter VI, the finale, continuity, sound and score, the full render and review, thumbnail, upload files

Files stage 4 added or changed (git untouched; the owner commits): `chapters/ch06.py`, `chapters/finale.py` (new; it holds
`_sound`, the film's whole cue list, built when `render.py --cues` asks for it), `make_score.py`, `make_sfx.py`, `mix_final.py`,
`burn_captions_end.py`, `render_final.py` (new; L039's methods, this film's sounds, score and settings), `sfx_cues.json` /
`sfx_cues_final.json`, `audio/score.wav`, `audio/sfx.wav` (24-bit), `audio/mix_music.wav` (the ducked score stem), `audio/mix.m4a`
(all derived; rebuilt by the commands below; `mix_final.py` writes `audio/duck_key.wav`, deleted after the mix), `facts.py` (a
**STAGE-4 BLOCK** above the "later stages" line, written by `insert_block40_s4.py`: everything outside it is byte-identical to
stage 3's facts.py, md5 3d59d600...; **md5 after stage 4: 0759a6b0948eb7305b1310bf85ef6da1**; every assert passes), `items.py` (a
stage-4 section at the END, listed in its docstring: `WashedPrints`, `YardWall`, `GlowBox`, `Glint`, `CanIcon`; nothing above it
changed), `chapters/ch01.py` (the optional 1B polish only: chits A / B / C at y - 570 / - 30 / + 560 instead of - 520 / - 10 / +
500 and the brand note 7 px lower, so AMUL BRAND: OVER ₹1 LAKH CRORE / FY2025-26 · GCMMF · 5 APR 2026 has room; checks40 22-45 s
0 findings), `script.json` (hero / typed of lines 78-95 by `heroes40_s4.py`; id / text / spoken / gap_after of all 95 lines
asserted unchanged), `beats.md` (0 warnings), `photos.json` (recreations R9-R12), `credits.md` (rewritten from the film),
`meta.json` (`thumb_t` 22.1 and its note; nothing else), `LAYOUT.md` (VI and the finale as built), this file. **The voice files
are unchanged** (md5 of `audio/takes/*.wav`, `narration.m4a`, `timing.json`, `words.json` equal to
`tools/long_film/L040/voice_hash.txt`). scene.py and chapters 2-5 untouched. Chapter 6 and the finale were built in a scratch
copy (`scratchpad/L040/s4/dev/L040_amul`; audio / assets / fonts symlinked) while chapters 1-5 rendered.

### What chapter 6 contains (`chapters/ch06.py`, VI · WHY IT WORKED, lines 78-93; row 6, y 15,000, LEFT, 6A at x 27,000 ... 6F at 0)
- **6A (78-79) WHY IT WORKED** (ghost until "worked"): 1C's chain recalled pale (1945 · 1C: four village cans -> CONTRACTOR ->
  MIDDLEMAN -> POLSON, PRIVATE BUYERS IN BETWEEN) and struck through neel on "owned"; THE FARMERS' OWN ROUTE draws on below it
  from "owned" (five cans -> a SOCIETY tin sign -> the union's dairy tank -> a jute sack and a drum (the BRAND's goods, generic) ->
  a MARKET pin), a lime hand print at every step; UNION DAIRY on "dairy", BRAND on "brand", MARKET lit on "market"; EVERY STEP
  OWNED BY THE FARMERS · NDDB · THE ANAND PATTERN on "customer". Right column (II-IV recalled, each lit on its word): the dryer
  (THE DRYER · FOR BUFFALO MILK · 1955) on "technology", the federation's tin-roofed depot (ONE SELLER · UNIONS MARKET JOINTLY) on
  "unions", the ballot box (AN ELECTED BOARD · IT HIRES THE MANAGERS) on "managers".
- **6B (80-81) OUTSIDE MONEY · TWICE** (ghost until "Outside"): 2D's three aid crates (cans, gear, drawings) open again on
  "powder" (1955 · POWDER + BUTTER PLANT / UNICEF · NEW ZEALAND · FAO · AMUL DAIRY · HISTORY PAGE); 4C's three sacks and two
  drums light on "Operation" (1970–1996 · OPERATION FLOOD / EEC GIFT VIA THE WFP / WORLD BANK LOANS · NDDB · OPERATION FLOOD ·
  WORLD BANK OED · 1998); a low lime-washed compound wall around a little yard of ten cans, its gate barred, dashed arrows
  stopping at it (A PROTECTED MARKET · INDIAN DAIRY · ILLUSTRATION; the CARE section's own "a protected market") edges neel on
  "sheltered"; S. NARAYANAN · ECONOMIST on "Narayanan" and **R9**, her words on a RecCardLate (THE INDIA FORUM · 2 DEC 2019:
  "…nurtured in a context where / Indian dairy was sheltered / from global competition…"), revealed on "Narayanan", marked on
  "sheltered" / "global".
- **6C (82-84) NOT EVERYWHERE** (ghost until "everywhere"): six lime prints of the pattern's stamp (ILLUSTRATION · COPIES); three
  crack and wash out to dashed outlines on "everywhere" (`WashedPrints`); WORLD BANK OED · 1998 (pale title) lights STATE
  INTERFERENCE / IN APPOINTMENTS, STAFFING, PRICES on "interference"; CRITICS · AS S. NARAYANAN REPORTS · 2019 lights POLITICS ·
  CULTURE · CASTE on "caste"; **ANSWER C**: a NEW `SealedCan` C (lit on "everywhere") is cut open on "caste" and ringed
  (`ctx.answer_C`; chit C · ANSWERED / STATE INTERFERENCE, / LOCAL POLITICS, CASTE; 1B's three stay sealed); **R10** (her words,
  S. NARAYANAN · THE INDIA FORUM · 2 DEC 2019: "…increased the burden on women…") revealed on "writes", marked on "burden"; **R11**
  (CITED BY S. NARAYANAN · 2 DEC 2019: "…'behave like multinationals'…") revealed on "Observers", marked on "multinationals". No
  state government, party or minister named; the 2015 example is not shown (the voice does not give it).
- **6D (85-87) THE BOARD · 2006** (ghost until "board"): the federation's board as 12 blank union plaques (`SignGrid`); GCMMF
  BOARD · 12 UNION CHAIRMEN (pale) lights NO-CONFIDENCE MOVE BY MOST OF THEM on "majority" (a ping over the plaques); V. KURIEN
  (pale) lights GCMMF CHAIRMAN · 1973–2006 / ROLE AND DATES ONLY on "Kurien"; RESIGNED / 20 MAR 2006 stamped in lime on
  "resigned"; UNI · 20 MAR 2006 · ACCEPTED 24 MAR 2006. No motive, no other name, no honorific. **COSTS · DEC 2026** (ghost until
  "Costs"; AS REPORTED · DESHGUJARAT · 2 DEC 2026 on "December"): two horizontal bars on ONE axis from 0 % (0 4% 8% 12%, RISE IN
  ONE MONTH · ONE AXIS FROM 0): FAT PRICE · PER KG (pale) · ₹875 TO ₹895 on "price", its bar grows and **+2.3%** lands on "two
  point"; FEED · 70 KG BAG · ₹1,720 TO ₹1,920 on "seventy-kilo", **+11.6%** on "eleven" ("+?.?%" / "+??.?%" before); ONE UNION,
  ONE MONTH / AMUL DAIRY (KAIRA UNION) · FROM 1 DEC 2026 on "report".
- **6E (88)**: **R12**, Kurien's own caution on a big RecCardLate (V. KURIEN · 1987 · QUOTED IN HIS MAY 2004 CASE STUDY:
  "Operation Flood is not an all / purpose poverty removal program."), words on "Operation", marked on "not" and "poverty"; HIS
  OWN CAUTION (pale) / V. KURIEN · NDDB CHAIRMAN 1965–1998 / ROLE AND DATES ONLY on "Kurien"; 4C's gift (two sacks, a drum ·
  OPERATION FLOOD · 1970–1996) beside it.
- **6F (89-93) FOUR LESSONS** (ghost until "lessons"; GENERAL LESSONS · NOT ADVICE): four numbered objects laid out dim, each lit
  with its neel numeral and its title on its line (rule 5: re-worded): **1 OWN THE ROUTE** · FARM TO CUSTOMER (a can, a milk route,
  a MARKET sign, a hand print) on "owns"; **2 POOL TO BARGAIN** · MANY CANS, ONE SELLER (six small cans pour into one big can) on
  "bargaining"; **3 FIX THE BOTTLENECK** · LIKE THE 1955 DRYER (a dryer starts) on "bottleneck"; **4 CHECK SOURCE AND DATE** ·
  EVERY FIGURE DATED (a claim chit stamped SOURCED · DATED) on "claim"; FOR EDUCATION ONLY / AMUL IS A CO-OPERATIVE, NOT A LISTED
  COMPANY printed in the world from "lessons" (9 s before line 93 ends); the neel arrow out LEFT on "date"; Veil at E(93) + 0.1.

### The finale (`chapters/finale.py`)
- The turn onto U6 at `ctx.t_final` = E(93) + 0.1 (U6 = `PAYOFF_OVERRIDE[6]`: CLOSED VI · WHY IT WORKED / OWNERSHIP · A DRYER ·
  ONE SELLER / AND ITS LIMITS, EACH DATED), held E + 0.50 .. E + 1.00 (zoom 0.62-0.63); the lift-off 440.31 -> 441.86 s (=
  L(94) - 0.45; 1.55 s): ONE zoom about a fixed point (16 keys, smoothstep in log zoom) to the whole yard at `ctx.Z_END`, centred
  at `ctx.END_AT` (6.9-53 % across, 20-56 % down). Every station's small type fades from t_go + 0.25 (Txt / Num get a t_out; other
  items through `items.type_fade`; U6's at t_go + 0.7): 1A's hook question fades with it (rule440: line 94 is clean now); the
  veils lift (the six rows read evenly, the J boards' numerals and titles stay); the legend card is left out
  (`ctx.board.legend = ()`).
- Line 94: 1A's 1948 can (the true-scale speck on pool 1) ringed and glinting; above the yard a drawn can beside **1948 · 2
  VILLAGE SOCIETIES** (Baloo, 25 px caps) on "two". Line 95: **TODAY · ≈ 18,600 VILLAGE SOCIETIES** (neel, 25 px caps) with
  AMUL.COM · READ 31 DEC 2026 (20.5 px) beside 1A's 12.4 pools drawn small, on "eighteen"; on "three" 1A's pools glow neel
  (`GlowBox`) and **3.1 CRORE L A DAY = 12.4 POOLS** (neel, 25 px) with FY2025-26 · GCMMF · 5 APR 2026 lands under the yard.
- From L(94) + 0.1 the closing rows (66.7 / 69.8 / 72.8 % down): FOR EDUCATION ONLY (27 px caps) / AMUL IS A CO-OPERATIVE, NOT A
  LISTED COMPANY / ALL ₹ FIGURES NOMINAL UNLESS MARKED COMPUTED (about 22 px caps: Hind Vadodara's width allows no more left of
  54 %; `F.END_ROWS` split at its " · "). Everything ends left of 53.5 % (asserted for the landing and the end zoom). The
  frame-fixed `ctx.disclaimer` is never shown. End captions centred under the yard at 30 % and kept left of 58 %
  (`burn_captions_end.py`).

### Sound
- Effects (`finale._sound` re-voices the items' own cues by item class (`VOICE`) and adds placed cues; `make_sfx.py` synthesises
  THE OTLA AT DAWN's world and writes `audio/sfx.wav` (24-bit PCM) and `sfx_cues_final.json`): **194 cues** after the word guard
  (17 turned down, 4 left out): yard 46 (a village at first light under the whole film: a soft open-air bed 80-500 Hz, sparse soft
  birds, a far cow bell, in some segments a cycle bell down the lane or a hand pump's creak; 12 s segments every 10 s from the end
  of line 1; **the birds, bells and pump sound only in the pauses between words** (`yard(at=)` checks words.json): they sit in the
  voice's band), air 47 (camera glides; the lift-off), chit 34 (chits laid down with their pebble), stamp 13, tap 7 (pins, tokens),
  tin 6 (tin plaques, the J numerals repainted), chalk 6 (the U payoffs), sack 5, cans 4
  (aluminium cans set down on the clay), coin 4, hum 4 (the dryer starting), lid 4 (a can's lid slid off), snip 3 (seal wires cut:
  A, B part 2, C), page 3, crate 1, pole 1 (1D's bamboo pole), pat 3 (hand prints
  pressed on the clay, in the pauses), drip 1, brush 1, pencil 1. Restraint as L036-L039 (one of a kind per
  gap, at least 0.12 s between hits, no small tick on a line's first word, the board and the dated squeeze of lines 85-87 sparser
  and softer: 0.6 gain, 1.5 s apart); the hook (line 1) is the voice alone; hits are nudged into the nearest gap between words; a
  soft touch that finds no gap is left out if it sits in the voice's band or Whisper caught it (pencil, pour, brush, pat) or kept
  at 0.4 × (cans, coins, drips, hum). No cash-register ding, no siren, no moo, no sting.
- Score (`make_score.py`, made in code): **"first light in the village": soft handpan-like tones (struck steel: a fundamental, an
  octave a few cents sharp and a faint twelfth, a palm thump, rolled), a lower handpan "ding" on the root, a warm bowed viola-like
  line for the still moments and a very soft clay-pot (ghatam-like) tick at the can rhythm, in A major at 72 bpm**: I hopeful (A -
  E/G# - F#m7 - Dmaj7), II strained (F#m - Dmaj7 - Bm7 - C#7sus4, the viola) then relieved from line 35 when the dryer works (A -
  Dmaj9 - E - A, the pot enters), III steady over the A pedal (rising arpeggios, the pot), IV broad and building (Dmaj7 - E - C#m7 -
  F#m7; arpeggios and the viola in its second half), V measured (A - E - D - E, a chord a beat), VI reflective (Dmaj7 - A/C# - Bm7 -
  E, the viola), **turning to F-sharp minor for the limits** (lines 82-87: F#m - D - Bm - C#m) with **lines 85-87 held LEVEL** (the
  viola alone, no new note, the pre-duck held; `mix_final.py`'s steady duck key), back to Dmaj7 - E - A/C# - D for 88-93; turns:
  one rolled handpan chord on each payoff and the next chapter's root on the ding; the finale: Dmaj7 under the lift-off, E on
  "two", F#m7 on "eighteen", **Amaj9 on "hands" (452.63 s)**: a slow roll up the chord, a low A, the viola's A, 4 dB lower after
  the voice, faded with the picture. Low-passed at 3.2 kHz (energy above 4 kHz 5.8e-9 of the total); 8 dB pre-duck, −20 dB above
  650 Hz under every word, soft words −12 dB, no new chord in the 0.45 s before a line. The ducked score stem measures **−38.1
  LUFS** under the −15 LUFS mix. Not L025-L039's instruments, keys or tempi (the brief's example followed in spirit).
- Mix (`mix_final.py`: the skill's mix_soundtrack.py imported unedited, limiter at 0.72 (−1.4 dBTP at 0.76), the steady duck key over lines 85-87;
  `--music audio/score.wav --music-db -6 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4`) ->
  **−15.0 LUFS integrated, true peak −1.5 dBTP, LRA 2.2**. Per word (`word_mask35.py`, voice vs score + effects in 1-4 kHz, read
  through ffmpeg so the 24-bit sfx.wav is read right): **0 of 1,374 words under 8 dB**, 4 under 10 dB. The ending fades cleanly (RMS −17 dB at 450 s,
  −28 at 455, −39 at 457); the highest sample −1.55 dBFS.
- Whisper medium.en (beam 5; soundfile -> numpy) on the mix, line by line (`mix_check35.py`): the first full pass (mean 0.949)
  found four lines heard worse in the mix than in the bare voice: **16** ("note merchants": a pencil touch under "milk merchants";
  left out) and **48** ("role" for "rule"), both heard right on the final mix; **62** (spelling only: "cooperatives", "The cost?");
  **40** ("pours nook" for "pours milk"): a voice-only pass through the same mix chain (no score, no effects) hears "nook" too, as
  stage 1's medium.en did on the take: the frozen voice's own, not masking. The score was set 1 dB lower (−6) after a test showed
  line 16 flipping on the borderline. The lines STATE asked for, on the final mix: **2** "3.1 crore liters a day" (medium writes
  Amul "AMOL" here, as in the bare voice), **19** "Tripu Vanda's Patel" (= the bare voice), **34** "Amol says" (= the bare voice;
  spoken "Amool"), **71** "the Amul brand ... over one lakh crore rupees" exact, **95** "3.1ql of milk a day" in the mix and worse in
  the bare voice clip ("crore" is Whisper's blind spot, as stage 1 found; the captions read "3.1 crore litres"). A last full pass on the next-to-final
  mix (`scratchpad/L040/s4/mix_check_final.json`): **mean 0.949**, 54 of 95 lines at 0.97 or more, every other line hearing the same
  in the bare voice (number formats, "liters" / "tons", "Kurian / Korean", "Kyra" for Kaira, "Samarka", "Dulaalaya", "AMOL" in
  one model, "18 milk sheds") except **6** ("nulk testers": soft palm pats under "milk"; pats under words left out, then heard
  right), **40** (the voice's own, above) and **62** (spelling only). The final mix was checked again on lines 6, 16, 40, 48: all
  heard right except 40's "nook" (and "buffalos" spelled so in 6). No word is masked by the effects or the score.

### Continuity pass
- On the render (`out/review_sheet24.jpg`, `out/review_stations.jpg`, `out/review_six.jpg`, `out/review_turns.jpg`,
  `out/review_end.jpg`, `out/landcheck_ch06.jpg`): the three open questions are answered the same way (a NEW sealed can lit,
  its wire snipped and its lid slid off on the answer, ringed: A in 2F, B in 3D and 5D, C in 6C), 5F's sealed C hands over to
  6C, 1B's three stay sealed; 1C's chain returns in 6A without its middlemen; 2D's crates and 4C's sacks and drums return in 6B
  (and 4C's gift in 6E); 3F's stamp prints return in 6C (three wash out); 2E's dryer, 3C's depot and 3B's ballot box return in
  6A's right column and 6F; 1A's one can and 12.4 pools glow in the finale; the RECREATION cards keep one style (R1-R12); every U
  payoff and J numeral reads (U1-U6 are read whole as the camera glides down; J2-J6 repainted). Chapters 2-5 needed no change;
  chapter 1 only the optional 1B polish (done before the render). U2-U5 keep their payoffs (U2's "ANSWER A: A DRYER FOR BUFFALO
  MILK" read again: consistent with A, the winter surplus); U6 is overridden.
- The cut: `camcmp39.py` (camera and focus identical for frames 10,500-10,883 with the placeholder chapter 6 and the real one)
  and `pixcmp39.py` (frames 300, 1,200, 10,500, 10,850 pixel-identical; frame 10,883, the last before the cut, differs by at most
  3 levels in 4,472 pixels: its motion-blur sub-frames reach past the turn's mid-point; invisible in a whip frame), so chapters 1-5
  were rendered while chapter 6 was built and the parts join without a seam.

### Render and review
- `render_final.py` (detached with `nohup setsid`): 30 chunks of ~450-475 frames, a fixed cut at frame 10,884 (362.8 s, the 5 -> 6
  turn's mid-point), 1920x1080, crf 18. Chapters 1-5's 24 chunks rendered while chapter 6 was built (3,210 s on 3 workers); the 6
  chunks of chapter 6 and the finale in 686 s; after the review three of them (c025, c026, c028) re-rendered (347 s); joined
  losslessly and muxed with `audio/mix.m4a` -> **`out/final.mp4`: 13,737 frames, 457.90 s (7:37.9), 1920x1080, 30 fps, 1.52 GB**;
  re-muxed (stream copy) with each later mix; `out/final_captions.mp4` and `output/L040_amul.mp4` were likewise re-muxed with the
  last mix (the pats change; noise_scan 0 / 1830 on both). The chunks were deleted once the final files existed and were reviewed
  (`out/final_chunks.json` keeps the plan; `render_final.py` re-renders missing chunks, but needs all 30 to join again).
- Reviewed on the render: 24 evenly spaced frames, every station named in the brief (1A, 1B, 1C, 1D, 1F, 2B, 2C, 2D, 2E, 2F, 3B,
  3C, 3E, 4B, 4C, 4D, 4E, 5A, 5B, 5D, 5E), 6A-6F at two moments each, every turn (U1-U5, J2-J6, U6, the lift-off), the landings of
  VI and the finale (+2.3%, +11.6%, 1948, ≈ 18,600, 3.1 CRORE, can C: "?" or nothing before the word, the figure at once, nothing
  between) and the end window (12 frames 442.0-457.7 s). **End screen measured** (`endcheck35.py`, the right 40 %, full height,
  every 0.5 s from 441.908 s on `out/final.mp4`): only the dark earth: the largest local edge 6.1 luminance levels (grain; a
  content frame gives 61), mean luminance 19.5.
- Found and fixed on the render (c025, c026, c028 re-rendered): 6C's WORLD BANK chit was too short for its third line (270 -> 300
  world px); 6F's SOURCED · DATED stamp sat over the claim chit's title (moved lower). Found and fixed during the build
  (dev probes and 1080p stills, before the render): 6A's old-chain chits under 20 px (wider chits, size 72); 6B's source line ran
  under the quote card and its role line off the frame (split; S. NARAYANAN · ECONOMIST right-aligned; the card narrower with THE
  INDIA FORUM · 2 DEC 2019 as its header); 6C's prints over their label (label moved right) and the answer chit's subs shrunk
  (shorter subs); 6D's plaques drawn huge (plaque size 180 x 96), the RESIGNED stamp over the chair chit (moved right, lime), the
  12 % tick under the axis title (the title moved under the ticks), the bar labels on the axis line (moved right), the right half
  bare during line 85 (the bar names laid out pale from arrival); 6E's gift label against the card (moved under the gift); 6F's
  MARKET sign at 10 px and the stamp at 17 px (bigger), lesson 4's title past the margin (columns shifted, size 76); the finale's
  pools icon over TODAY (smaller); rule 5: "1955 · THE POWDER PLANT" -> 1955 · POWDER + BUTTER PLANT (line 80), "OBSERVERS SHE CITES"
  -> CITED BY S. NARAYANAN (line 84).
- Captions: `burn_captions_end.py` (the skill's highlighter style, imported unedited; end-screen chunks centred under the yard at
  30 % and kept left of 58 %; a figure never split from its unit (3.1 / crore, 18,600 / village); names never split: Sudha
  Narayanan, Tribhuvandas Patel, Verghese Kurien, Amul Dairy, World Bank, New Zealand, Colombo Plan, Operation Flood, World Food
  Programme, European Economic Community, National Dairy Development Board) -> **`out/final_captions.mp4`** (1.35 GB, 13,737 frames, 728 s on 3 workers; the caption burner's parts in `out/burn` deleted); `out/captions.srt`
  (258 cues; text from script.json: Amul, Kaira, Anand, Samarkha, Polson, Kurien, Dalaya, UNICEF, FAO, NDDB, GCMMF, "lakh",
  "crore", "litres", 3.1 crore, 18,600, 253.81 million tonnes, 2.3%, 11.6%, whatever Whisper hears). `tools/noise_scan.py
  out/final_captions.mp4`: **0 / 1830**.

### Thumbnail and pipeline
- Compared at 540 px wide (`scratchpad/L040/s4/thumb/cmp540.png`, `cmp540b.png`): (a) the hook frame on 1A at 21.1 s (stage 1's
  pick), 21.6, 21.9 and **22.1 s** (everything landed and still: the question underlined, the 1948 can ringed as a speck on pool 1),
  22.6 s (already moving: rejected); (b) 1F's ×20 frame (94.0 s). `tools/film_thumb.py` takes a long film's frame as is (time
  only): no tighter framing exists. **Chosen: (a) at `thumb_t` 22.1 s**: HOW DID / 250 LITRES A DAY / BECOME 3.1 CRORE? in big
  Baloo (the title's own question), JUNE 1948 · ≈ 250 L, 3.1 CRORE in neel with FY2025-26 · GCMMF · 5 APR 2026 (the dated "today"
  figure keeps its date), ×1,24,000 and 12.4 OLYMPIC POOLS with the pools of milk; nothing mid-move, no '?', no person, no logo, no
  brand colours. (b) tells only the 1948 half of the promise, in smaller type. (5B's 12.4 pools frame was not needed: 1A carries
  the same pools plus the question.)
- `python3 tools/film_spec.py films/L040_amul` -> `pipeline/specs/L040_amul.json`, `output/L040_amul.mp4`
  (re-encoded crf 21 from the captioned master: 786 MB, 457.90 s, 1920x1080, 13,737 frames; noise_scan 0 / 1830),
  `output/L040_amul_thumb.png` (1324 x 745, 1.84 MB < 2 MB; looked at, at 540 px), `output/L040_amul_chapters.txt`: **17 chapters,
  the first at 0:00, the shortest 11 s**: 0:00 How did Amul start? · 0:23 Three questions · 0:40 1945: Bombay's milk and the
  middlemen · 0:56 1946: the milk strike · 1:21 1948: 250 litres, then 5,000 · 1:39 Too much winter milk · 2:04 1955: powder from
  buffalo milk · 2:48 The Anand pattern: who owns what · 3:18 Who runs it · 3:52 Operation Flood · 4:10 Paid for by gifted milk
  powder · 4:37 India's milk, then and now · 5:15 Amul today, with dates · 5:44 Does the money reach farmers? · 6:03 Why it worked ·
  6:14 Where it falls short · 7:04 Four lessons, and back to 1948 (meta.json's titles unchanged: plain and searchable).
- The description as `pipeline/upload.py` `build_body(spec, chapters=<chapters.txt>, privacy="private",
  publish_at="2027-02-05T18:00:00Z")` builds it (`measure_desc40s4.py`, `scratchpad/L040/s4/description_final.txt`): **3,570
  bytes** (under the 4,700 asked; limit 5,000); the localized ones 3,905-4,371 bytes (hi the longest). meta.json's description is
  stage 1's (the dated "today" figures with GCMMF 5 Apr 2026, BAHS 2026 released 26 Nov 2026 and amul.com read 31 Dec 2026; the
  80% as GCMMF's own statement of 11 Nov 2026, not an independent audit; the different measures; the computed-figures note; "All ₹
  figures nominal unless marked computed"; short sources with dates; "For education only. Amul is a co-operative, not a listed
  company."): not changed. The research files are untouched.

### Checked (stage 4; final code, final timing)
- `checks40.py films/L040_amul 360 458 0.25`: **0 findings** (chapter 6, the 5 -> 6 turn, the U6 turn, the lift-off, the end
  screen); `checks40.py films/L040_amul 0 458 0.25`: **0 findings** (1,607 hold times, the whole film). `rule440.py films/L040_amul
  1 95`: only the accepted exceptions (line 2's hook "250 LITRES A DAY"; the quotes on RECREATION cards: 16, 30, 37, 47, 48, **81,
  83, 84, 88**); line 94 is clean now (1A's question fades in the lift-off). `make_beats.py`: **0 warnings**. `python3
  films/L040_amul/facts.py`: every assert passes. The voice files' md5 match `voice_hash.txt` (9 of 9).
- `out/contact_ch06.jpg` (17 stills), `out/contact_ch07.jpg` (the finale, with the lift-off) and `out/strips_ch06.jpg` (5F -> U5 ->
  J6 -> 6A, every station move, 6F -> U6 -> the lift-off) from the final code; the review sheets from the render.

### Unsure (stage 4)
- **Judged without playback**: the effects and the score by measurement only (levels, the voice band per word, Whisper on the mix).
  Whether the handpan reads as a soft handpan rather than a bell, the viola as a bowed viola rather than an organ, the clay pot as
  a ghatam tick rather than a knock, and the yard's birds as birds rather than whistles, is the owner's ear (`make_score.py`'s mix
  line `H * 0.70 + D * 0.60 + VA * 0.45 + G * 0.25 + FIN * 0.80`; `finale._sound` yard gain 0.022, the guard's floor 0.010).
- **Line 40** "pours milk" is heard "pours nook" by medium.en on the final mix and on the voice alone through the same mix chain
  (no score, no effects): the frozen voice's own (stage 1 saw it on the take); worth one listen. Line 95's "crore" is Whisper's
  blind spot (the words are there; the captions read "3.1 crore litres"); line 19's "Tribhuvandas" is heard as syllables.
- **The closing rows are about 22 px caps** (FOR EDUCATION ONLY 27 px): the brief asks for about 28 px, but Hind Vadodara is wide:
  AMUL IS A CO-OPERATIVE, NOT A LISTED COMPANY and ALL ₹ FIGURES NOMINAL UNLESS MARKED COMPUTED (44 characters each) fit left of
  53.5 % only at about 22 px; `F.END_ROWS[0]` is split at its " · " into two rows.
- **6B's yard wall** (A PROTECTED MARKET) is an ILLUSTRATION of Narayanan's point, worded from the research's own CARE section
  ("a protected market"); her exact words are on R9. **6C's 2015 example** (₹4 a litre cheaper) is not shown: the voice does not
  give it and the state would have to be named. **6D's "MOST OF THEM"** stands for UNI's "majority of the board members" (no
  count is in the research; no plaque is singled out).
- **The 12 plaques in 6D** are the 12 union chairmen who formed the board in March 2006 (UNI); 4D's ladder showed 12 UNIONS · 2006.
- **U6 is overridden** (`PAYOFF_OVERRIDE[6]`: OWNERSHIP · A DRYER · ONE SELLER / AND ITS LIMITS, EACH DATED): stage 1's draft
  repeated lesson 1 word for word.
- **The cut frame 10,883** differs from the real chapter-6 build by at most 3 levels (motion-blur sub-frames past the turn's
  mid-point; a whip frame): accepted.
- **Disk**: 8,003 MiB free at the end (df -h: 7.8G): this film's masters are bigger than L039's (`out/final.mp4` 1.52 GB,
  `out/final_captions.mp4` 1.35 GB, `output/L040_amul.mp4` 786 MB). To stay at 8 GB the deterministic derived files
  `audio/score.wav` (make_score.py) and `audio/mix_music.wav` (mix_final.py --stems) were deleted after the mix; `audio/sfx.wav`,
  `audio/mix.m4a` and the cue lists are kept. The 720p drafts, the render chunks and the caption parts were deleted.
- `pipeline/briefs/looks_used.txt` is still not edited (pipeline is read-only for film stages): add THE OTLA AT DAWN when the film
  ships.

### Added in stage 4
- `chapters/ch06.py`, `chapters/finale.py` (with `_sound`), `make_score.py`, `make_sfx.py`, `mix_final.py`, `burn_captions_end.py`,
  `render_final.py` (`[workers] [upto_s|-] [from_s]`), `sfx_cues.json`, `sfx_cues_final.json`, `out/final_chunks.json`,
  `out/review_*.jpg`, `out/landcheck_ch06.jpg`, `out/contact_ch06.jpg`, `out/contact_ch07.jpg`, `out/strips_ch06.jpg`,
  `out/captions.srt`.
- `items.py`: `WashedPrints`, `YardWall`, `GlowBox`, `Glint`, `CanIcon` (at the END; nothing above changed but the docstring).
- `facts.py` STAGE-4 BLOCK (asserted from the blocks above and the research docstring / CARE / STORY): `S6A_*` ... `S6F_*`
  (incl. the quotes `S6B_Q`, `S6C_Q`, `S6E_Q` asserted word for word), `S6D_FAT` / `S6D_FEED` (₹875 TO ₹895 · +2.3%, ₹1,720 TO
  ₹1,920 · +11.6%, asserted against KAIRA_FAT_PRICE_DEC26), `PAYOFF_OVERRIDE` (U5 kept, U6 added), `SF_94`, `SF_95A`, `SF_95B`
  (+ subs). No new research; no figure typed by hand.
- Helpers (in `scratchpad/L040/tools/` and `tools/long_film/L040/`, README updated): `insert_block40_s4.py`, `heroes40_s4.py`,
  `facts/stage4_block.py`, `items/stage4_items.py`, `review40.py`, `camcmp39.py`, `pixcmp39.py`, `mix_check35.py` (now with
  `IDS=`), `measure_desc40s4.py`, `cuekinds38.py`.

### Rebuild (stage 4's commands)
```bash
cd /home/user/money-channel
P=films/L040_amul; S=.claude/skills/cinematic-film/scripts
MIX="--music audio/score.wav --music-db -6 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4"
python3 $S/render.py --project $P --cues                       # sfx_cues.json (finale._sound builds the list)
python3 $P/make_score.py                                       # audio/score.wav
rm -f $P/audio/sfx.wav                                         # the first mix: voice + score only, for the guard's stem
python3 $P/mix_final.py --project $P $MIX --stems              # audio/mix_music.wav (the ducked score)
python3 $P/make_sfx.py                                         # audio/sfx.wav (24-bit; + the word guard -> sfx_cues_final.json)
python3 $P/mix_final.py --project $P $MIX --stems              # audio/mix.m4a (then rm $P/audio/duck_key.wav)
nohup setsid python3 $P/render_final.py 3 > render.log 2>&1 &   # the 30 chunks, resumable; joins + muxes -> out/final.mp4
python3 $P/burn_captions_end.py --project $P --video out/final.mp4 --audio audio/mix.m4a --style highlighter \
    --out out/final_captions.mp4 --workers 3                   # then rm -r $P/out/burn
python3 $P/burn_captions_end.py --project $P --srt-only --out out/captions.srt
python3 tools/film_spec.py $P
```
(`tools/film_build.sh ... final` would drop this film's sounds, the score, the mix's steady duck key, the end-screen caption
placement and the caption fixes, and its `fetch_commons.py credits` would overwrite credits.md.)

## Done (stage 3, 31 Dec 2026)

- **1B fix** (`chapters/ch01.py`, the only change there): the "buffaloes" object is now `BuffaloTop(x - 330, y + 440, 560,
  rot=-6)` (barrel, hook bones, ears, crescent horns, tail; s 330 -> 560 px, set a little below the row of objects, clear of the
  crate and of sealed can C), its ping moved with it; re-probed at 1080p (`out/check_1b_buffalo.jpg`, t = 39.0 s): reads as a
  buffalo. checks40 over 22-41 s: 0 findings. Everything else in 1B unchanged.
- `chapters/ch04.py` and `chapters/ch05.py` (below); hero / typed of lines 52-77 (`heroes40_s3.py`; make_beats **0 warnings**;
  text / spoken / gap_after / id of all 95 lines asserted unchanged against `script_voiced.json`; the frozen voice files' md5s
  re-checked OK against `voice_hash.txt`); a **STAGE-3 BLOCK** at the end of `facts.py` (`insert_block40_s3.py` +
  `facts/stage3_block.py`, between `# >>> STAGE-3 BLOCK BEGIN` / `# <<< STAGE-3 BLOCK END`; the script asserts everything
  outside the block equals stage 2's md5 045e55e3..., the MODEL, FILM and STAGE-2 BLOCKS included). It holds every on-screen
  string of IV-V (`S4A_*` ... `S4F_*`, `S5A_*` ... `S5F_*`), the chart series `CHART` / `CHART_LBL` (8 bars from INDIA_MILK_MT with
  their sources), source labels `SRC_NDDB_OF`, `SRC_GCMMF23` ("GCMMF STATEMENT · 19 AUG 2023", the ₹121 crore), `SRC_PIB24`
  (largest producer since 1998), `SRC_KTABLE` (Kurien's Operation Flood table), the quotes typed on cards (`S4C_Q`, `S5D_Q`:
  asserted word for word against QUOTES), `GLASS_FULL_G` = 500 (a DRAWING scale, not a fact: one glass holds 500 g in 4B and 4F),
  `KG_PER_L` = 1.03 (asserted equal to the MODEL BLOCK's own conversion), and **`PAYOFF_OVERRIDE = {5: ...}`** (U5's accent line
  now "≈ 1 LITRE IN 20 OF INDIA'S MILK · COMPUTED"). No new research; no figure typed by hand.
- `items.py`: new items at the END (the docstring lists them): `StepTxt`, `ChartAxis`, `Bar`, `GlassFill`, `OilDrum` /
  `draw_drum`, `TokenFly`, `Ledger` (bound at the top: one wide page, nothing crosses a spine), `PoolGrid` (1A's pools in a grid,
  `cells=` order), `PartCoin`, `SquareBar`, `DropSplit`, `SignGrid`. One small additive change to stage-3's own `ChartAxis`
  (`edge_to`); stage 1-2 items unchanged.
- `photos.json`: recreations R7 (4C, Kurien's pump-priming words) and R8 (5D, GCMMF's 11 Nov 2026 words) added; `credits.md`
  R7-R8. No photos (no retry: Wikimedia refused this machine twice).

### What chapter 4 contains (`chapters/ch04.py`, row 4, y 9,000, running LEFT, stations 4A..4F at x = 27,000 ... 0)

- **4A (52-53) A NATIONAL COPY** (ghost until "copy"): 3F's stamp (THE ANAND PATTERN) on the clay; **1964** on "sixty-four";
  THE DECISION (pale title) lights COPY IT ACROSS INDIA on "nationally" (V. KURIEN · WORLD BANK CASE STUDY · MAY 2004; nobody
  named: no visitor, minister or ceremony) while six small copies of the stamp are pressed from "copy" (ILLUSTRATION · COPIES); a
  generic office from above (ILLUSTRATION) with its tin sign NDDB lights and pings on "Board", a dashed arrow from the copies;
  **1965** on "sixty-five"; FOUNDED AT ANAND lights on "Anand" (AMUL DAIRY · HISTORY PAGE · PIB · 7 SEP 2022).
- **4B (54-55) INDIA'S MILK**: the national chart in lime on the clay (`ChartAxis`: ONE axis 0-260 MILLION TONNES A YEAR, dashed
  grid, ticks 0..250, decade ticks, bars spaced by real years at fiscal-year starts); **17** (1950-51) rises on "short", **21.2**
  (1968-69 · PIB · 7 SEP 2022) on "twenty-one" (its bar edged neel). Two glasses drawn to ONE scale (1 GLASS = 500 G · TO SCALE;
  CONSUMPTION, PER PERSON · G A DAY · PIB · 7 SEP 2022): 1950-51 fills to **124 G** on "milk", 1970 to **107 G** (neel) on
  "hundred", a neel arrow between. The plot is mostly empty above two small bars on purpose (short of milk; 4E fills it).
- **4C (56-59) OPERATION FLOOD** (ghost until "Operation"; PHASE I · 1970–1980 · PAID FOR BY A GIFT on "first"): three jute sacks
  and two steel drums laid out, pinged on "powder" / "butter"; THE GIFT · SKIMMED MILK POWDER · BUTTER OIL · FROM THE EEC, THROUGH
  THE WFP (NDDB · OPERATION FLOOD) on "gifted"; a schematic map (SCHEMATIC · NOT TO SCALE · PLACES ILLUSTRATIVE; no country
  outline): pins DELHI · MUMBAI · KOLKATA · CHENNAI; on "sold" a sack / drum flies to each city (SOLD IN THE CITIES · S. NARAYANAN ·
  THE INDIA FORUM · 2 DEC 2019); on "money" coins fly from the cities to 18 places where dairy tanks appear (THE PROCEEDS BUILT
  DAIRIES); **18 MILKSHEDS** on "eighteen" ("??" from "money"; TIED TO THE 4 BIG CITIES · NDDB · OPERATION FLOOD); milk routes
  flow tank -> city from "linked" (1D's stopped route, flowing now); the pins light neel on "four". On "Kurien's" the gift leaves
  the table and R7 is laid there (`RecCardLate`, grey rows until "Kurien's"; V. KURIEN · MAY 2004; the whole quote in 4 lines),
  marked on "prime" and "disabling".
- **4D (60-62) 1973 · GCMMF**: **1973** on "seventy-three"; six blank union plaques on "six" (`SignGrid`) with the ladder
  (`StepTxt`, label + year + source change together, never a value between): **6 UNIONS · 1973** (GCMMF STATEMENT · 19 AUG 2023)
  -> **12 UNIONS · 2006** (UNI · 20 MAR 2006, on "Co-operative" + 0.35) -> **18 UNIONS · 2023–26** (FY2025-26 · GCMMF · 5 APR
  2026, on "Federation" + 0.2), plaques arriving six by six; a federation depot with a dock (ILLUSTRATION) and dashed arrows on
  "formed": GCMMF · TO MARKET JOINTLY; **₹121 CRORE** FIRST-YEAR TURNOVER (GCMMF STATEMENT / 19 AUG 2023) at "formed" + 0.45.
  Right: THE WORLD BANK (pale) lights LOANS FROM MAR 1974 · 5 PROJECTS / $360 MILLION IN PHASE III on "World" (WORLD BANK OED ·
  1998 · V. KURIEN · MAY 2004); VILLAGE SOCIETIES IN THE SCHEME as three lime bars stepping **13,300** (MAR 1981, after "loans")
  -> **34,500** (MAR 1985, "ended") -> **72,500** (MAR 1996, "ninety-six") (V. KURIEN · MAY 2004 · TABLE 2); **≈ 73,000** on
  "seventy-three" (BY 1996 / PIB · 7 SEP 2022); **≈ ₹1,700 CRORE** on "seventeen" (3 PHASES · 1970–1996 / NOMINAL / V. KURIEN ·
  MAY 2004 / TABLE 2 · AMUL DAIRY).
- **4E (63-66) THE CHART AGAIN** (chapter IV's revealing move): the camera arrives pushed in (zoom 1.30) on the chart's low part
  with OPERATION FLOOD 1970–1996 shaded; bars rise 30.4 (1979-80), 51.4 (1989-90), 66.2 (1995-96) through line 63, each value at
  once; **UNDER 1%** · A YEAR · 1951–69 on "under", **OVER 4%** · A YEAR · 1971–94 (neel) on "over" (WORLD BANK OED · 1998); a neel
  dashed line at 1998: **SINCE 1998** on "ninety-eight" (PIB · 25 NOV 2024), LARGEST PRODUCER on "largest"; 121.8 (2010-11) and
  210 (2020-21) rise; on "two hundred" the 2025-26 bar shoots up and the camera pulls back to the station (zoom 0.91 by "two
  hundred" + 0.95): **253.81** (MILLION TONNES · 2025-26 / BAHS 2026 · RELEASED 26 NOV 2026) with a neel arrow to the bar; **×12** on
  "twelve" (SINCE 1968-69 · COMPUTED) as eleven neel ticks mark twelve 1968-69 bars on it; **≈ 30 DAYS** on "month" (FOR ALL OF
  1968-69's MILK, NOW / COMPUTED · 21.2 ÷ 253.81 × 365) as the bar's bottom twelfth is edged; BARS: PIB · 7 SEP 2022 · NDDB · BAHS
  2026 after the pull-back.
- **4F (67-68) INDIA VS THE WORLD**: the same glasses (1 GLASS = 500 G · TO SCALE): **492 G A DAY** on "four" (INDIA · 2025-26 ·
  BAHS 2026 · RELEASED 26 NOV 2026) and **333 G** on "three" (WORLD AVERAGE · DAHD YEAR-END REVIEW · DD NEWS · 16 DEC 2026), dashed
  level lines from each glass's milk to its label; AVAILABILITY / NOT WHAT EACH PERSON DRINKS / = PRODUCTION ÷ POPULATION (pale
  title, lit on "available", before either figure lands); NEXT: V · AMUL TODAY on "become" and the neel arrow out LEFT; Veil at
  E(68) + 0.1. Then scene.py's turn (U4: CLOSED IV · OPERATION FLOOD / 21.2 TO 253.81 MILLION TONNES / GIFTED POWDER BUILT
  DAIRIES; J5).

### What chapter 5 contains (`chapters/ch05.py`, row 5, y 12,000, running RIGHT, stations 5A..5F at x = 0 ... 27,000)

Station plan (refined from LAYOUT.md): 5A = 69-71, 5B = 72, 5C = 73, 5D = 74-75 (B part 2), 5E = 76, 5F = 77.

- **5A (69-71) ITS OWN BOOKS** (ghost until "Amul"): the date first: **FY2025-26** on "twenty", RELEASED 5 APR 2026 · GCMMF on
  "fifth"; two closed ledgers side by side (`Ledger`, cover titles GCMMF / AMUL BRAND). The first opens on "own": GCMMF'S OWN
  SALES / THE FEDERATION ALONE, **₹73,450 CRORE** on "seventy-three" ("₹??,??? CRORE" before), **+11.4%** on "eleven", ON ₹65,911
  CRORE · FY2024-25, FY2025-26 · GCMMF · 5 APR 2026 under it. The second opens on "Everything": AMUL BRAND / GCMMF + MEMBER UNIONS,
  **OVER ₹1 LAKH CRORE** on "over", **OVER $10 BILLION** on the second "Over", its own FY2025-26 · GCMMF · 5 APR 2026; TWO MEASURES ·
  NEVER ADDED TOGETHER under both. Never one line, never a sum.
- **5B (72)**: **36 LAKH** FARMERS on "Thirty-six" (as the camera arrives), **18** UNIONS on "eighteen" (FY2025-26 · GCMMF · 5 APR
  2026); one Olympic pool of milk (1A's `CanZoom._pool`) waits; on "three" **3.1 CRORE L A DAY** lands and the other pools pop in
  (`PoolGrid`, 4 columns, the 0.4 pool part-filled); **= 12.4 POOLS** (neel) on "litres", the milk glows; 1 POOL = 10,000 CANS ·
  OLYMPIC POOL · 50 × 25 × 2 M · 25 LAKH LITRES; THE 1948 DAY · ONE CAN ringed as a true-scale speck on pool 1.
- **5C (73) IN REAL TERMS**: ONE brass coin = 1973 · FIRST YEAR / ₹121 CRORE THEN / ≈ ₹4,780 CRORE IN 2025 RUPEES; 15.4 coins
  (`CoinRow` + `PartCoin` 0.4) for FY2025-26 · ₹73,450 CRORE arrive from "federation's"; 1 COIN = ≈ ₹4,780 CRORE (2025 ₹); **≈ 15×**
  on "fifteen" (AFTER INFLATION / COMPUTED · CPI, WORLD BANK); the 1973 coin ringed on "first".
- **5D (74-75) WHERE THE RUPEES GO** (ghost until "money"): a bar of 100 lime squares (100 SQUARES = ₹100 PAID BY CONSUMERS); 80
  light neel in a wave and **80%** lands on "eighty" WITH its attribution: TO FARMERS, GCMMF SAYS / GCMMF STATEMENT · 11 NOV 2026 /
  GCMMF'S OWN FIGURE / NOT AN AUDIT; R8 (GCMMF's own words, GCMMF · 11 NOV 2026 · VIA DESHGUJARAT) on a `RecCardLate` revealed on
  "eighty", marked on "eighty" and "consumers"; **ANSWER B, PART 2**: a NEW `SealedCan` B (lit on "money") cut open on "farmers"
  and ringed (`ctx.answer_B2`), its chit B · PART 2 OF 2 / THE RUPEES: 80% TO FARMERS / BY GCMMF'S OWN ACCOUNT; NOT AN AUDIT
  underlined neel on "audit". No turnover × 80%, no per-farmer income, no revenue per litre, no profit, no "elsewhere" bar.
- **5E (76) INDIA'S MILK** (chapter V's revealing move): the camera arrives pushed in (zoom 1.50) on ONE big milk drop (INDIA:
  253.81 MILLION TONNES); on "one" it splits into 20 drops, the first neel (`DropSplit`), and the camera pulls back: **≈ 1 LITRE IN
  20** (OF ALL MILK MADE IN INDIA / COMPUTED · APPROXIMATE / 3.1 CRORE L × 365 × 1.03 KG ÷ 253.81 MILLION TONNES), GCMMF: 3.1 CRORE
  L A DAY (FY2025-26 · GCMMF · 5 APR 2026) over the lit drop, EACH DROP = 1/20 OF THE TOTAL, INDIA'S MILK / 2025-26 · BAHS 2026 ·
  RELEASED 26 NOV 2026.
- **5F (77)**: the pattern's stamp (THE ANAND PATTERN) pings on "work"; a NEW still-SEALED can C lights on "short", its chit LIMITS
  (pale) / WHERE THE COPIES STRUGGLED / OPENED IN VI; NEXT: VI · WHY IT WORKED and the neel arrow out RIGHT; Veil at E(77) + 0.1.
  Then scene.py's turn (U5: CLOSED V · AMUL TODAY / ITS OWN FIGURES, EACH DATED / ≈ 1 LITRE IN 20 OF INDIA'S MILK · COMPUTED; J6
  -> chapter 6's placeholder).

### Checked (stage 3; final code, final timing, words.json)

- `out/contact_ch04.jpg` and `out/contact_ch05.jpg` (a still per line plus extras at the 4A arrival, 4C's coins, the 4E push-in /
  pull-back, the 5A ledgers, the 5B pools, the 5E push-in and split, the 5F arrival); `out/strips_ch04.jpg` (3F -> U3 -> J4 -> 4A,
  every station move, the 4E reveal, 4F -> U4 -> J5 -> 5A) and `out/strips_ch05.jpg` (every move, the 5E split, 5F -> U5 -> J6 ->
  6A placeholder): the joins are clean; mid-whip frames show the rope coil, the drying cans or the hand-cart. 1080p landing sheets
  `out/landcheck_ch04a.jpg`, `landcheck_ch04b.jpg`, `landcheck_ch05.jpg` (just before / after 21.2, 18 MILKSHEDS, the ladder steps,
  ≈ 73,000, 253.81, ×12, 492 G, 1964, ₹73,450, OVER ₹1 LAKH CRORE, 36 LAKH, ≈ 15×, 80%, ≈ 1 IN 20): "?" (or nothing) before the
  word, the figure at once, no in-between value, no year beside a wrong figure; every source / COMPUTED / AVAILABILITY / NOT AN
  AUDIT label present where its figure shows. The 720p drafts with the voice **`out/draft_ch04.mp4`** (229.0-316.6 s, 377 s on 3
  workers) and **`out/draft_ch05.mp4`** (312.5-364.6 s, 302 s), frames at the hit words (`out/draft_ch04_frames.jpg`,
  `out/draft_ch05_frames.jpg`).
- `checks40.py films/L040_amul 0 365 0.25`: **0 findings**. `make_beats.py`: **0 warnings**. `facts.py`: every assert passes.
  `rule440.py films/L040_amul 1 95`: lines 52-77 clean; only the accepted exceptions elsewhere (lines 2, 16, 30, 37, 47, 48; line
  94 = the placeholder finale's whole-yard view still showing 1A's question: stage 4).
- Fixed after the passes: 4C's gift chit was a blank card before its word (now appears on "gifted"; the sacks and drums are laid
  out from arrival instead); a second, title-less chit removed; 4C's map labels collided with tanks (tanks moved) and the top
  labels overlapped (the milkshed sub moved to the bottom); 4D's sources overlapped across the halves (split into lines, bars
  re-spaced); 4E's band edge cut through the 66.2 label (`edge_to`), the growth labels and the World Bank source collided
  (re-stacked, brackets dropped), the push-in cut the 250 tick and the band title (shown after the pull-back / moved down); the
  1950-51 bar sat on the axis (the year axis now starts at 1947); 5A's two-page ledgers put titles across the spine (a top-bound
  register instead); 5B's push-in on a small pool read poorly (5B now holds still and chapter V's reveal is 5E's drop);
  rule 5: "linked to the" -> TIED TO THE 4 BIG CITIES.

### Unsure (stage 3)

- **1964's on-screen source** is V. KURIEN · WORLD BANK CASE STUDY · MAY 2004 (his account of 1964); the research gives the
  decision only in its CARE / LEFT_OUT wording ("in 1964 the government decided to copy the model nationally"), no other dated
  source. Nobody is named.
- **The 4C map is schematic** (no India outline on purpose: no boundary data was sourced and an outline would raise border
  politics): city positions are rough, the 18 milkshed places are illustrative (said on screen).
- **The glasses** use one drawing scale (`GLASS_FULL_G` = 500, not a fact) for both 4B's CONSUMPTION (124 / 107 g, PIB's word)
  and 4F's AVAILABILITY (492 / 333 g); each station labels its measure; they are never side by side.
- **Chart values without a year tag**: 17, 30.4, 51.4, 66.2, 121.8, 210 are dated by the year axis (bars at real fiscal years)
  and the BARS source line; the spoken ones carry their years beside them (21.2 · 1968-69; 253.81 · 2025-26). 1995-96 (66.2),
  2010-11, 2020-21 are NDDB's statistics (from BAHS); 1950-51 to 1989-90 PIB; 2025-26 BAHS 2026.
- **The union ladder steps fast** (6 -> 12 -> 18 within line 60, about 1 s apart) so that 61-62 belong to the World Bank and the
  societies; the 18 UNIONS label carries its FY2025-26 source.
- **₹121 CRORE is labelled FIRST-YEAR TURNOVER** (the brief's words; GCMMF's 2023 statement says "founded in 1973 with just six
  Member Unions and a turnover of Rs. 121 crores").
- **Rule-5 wordings**: the gift reads FROM THE EEC, THROUGH THE WFP (line 57 speaks "gifted by the European Economic Community
  through the World Food Programme"); GCMMF's claim is typed as 80% · TO FARMERS, GCMMF SAYS with GCMMF's own words on R8 (line 74
  speaks "80% of what consumers pay goes back to farmers"); "its own figure" is typed GCMMF'S OWN FIGURE / NOT AN AUDIT on two
  lines (line 75).
- **B part 2 is in 5D** (lines 74-75), not "5C" as the stage-2 notes said: chapter V now uses one station per beat.
- 5F shows a NEW sealed can C, NOT opened (a hand-off to VI): 6C must still open its own NEW `SealedCan` C.
- `meta.json` was not touched (no timing change).

## Done (stage 2, 31 Dec 2026)

- `chapters/ch02.py` and `chapters/ch03.py` (below); hero / typed of lines 24-51 (`heroes40_s2.py`; make_beats **0 warnings**;
  text / spoken / gap_after / id of all 95 lines asserted unchanged against `script_voiced.json`; the frozen voice files' md5s
  re-checked OK against `tools/long_film/L040/voice_hash.txt`); a **STAGE-2 BLOCK** at the end of `facts.py`
  (`insert_block40_s2.py` + `facts/stage2_block.py`, between `# >>> STAGE-2 BLOCK BEGIN` / `# <<< STAGE-2 BLOCK END`, above the
  "later stages" line; the MODEL and FILM BLOCKS untouched: the script asserts everything outside the block equals stage 1's
  md5 ca571d1b...). **md5 of facts.py after stage 2: 045e55e38c3087920d85c1aefac4d12b** (= stage 3's protected base). The block
  holds every on-screen string of II-III (`S2A_*` ... `S2F_*`, `S3A_*` ... `S3F_*`), two source labels (`SRC_PEOPLE` "AMUL DAIRY ·
  LEADERSHIP PAGES", `SRC_PATTERN` "NDDB · THE ANAND PATTERN"), `ROLE_ONLY`, the quotes typed on cards (`S2C_Q`, `S2F_Q`,
  `S3D_Q1`, `S3D_Q2`: each line asserted word for word against the research docstring / QUOTES by `_frag`), the summer / winter
  ratio rows (`S2B_ROWS` 4 / 10 = 2.5), the tiers (`S3E_TIERS` 36 LAKH / ≈ 18,600 / 18 / 1, each with its dated source), the
  averages (`S3E_FARMERS` ≈ 194, `S3E_LITRES` ≈ 1,700 L A DAY, `S3E_CANS_N` 1,700 / 250 = 6.8 cans, `S3E_AVG_NOTE` COMPUTED with
  the divisions). No new research; no figure typed by hand.
- `items.py`: new items at the END (the docstring lists them): `Shed`, `Sack`, `ButterBlock`, `FreshCan`, `DryerSketch`,
  `OpenCrate`, `PlantPlan` (`ghost_t`), `CanPile` (`back=True`), `DryerTop`, `Passbook`, `draw_coin` / `CoinRow` / `CoinRoute`,
  `BallotBox` / `SlipFly`, `Tank`, `Pyramid`, `PartCan`, `StampPrints`, `BuffaloTop` (1B's small `Buffalo` icon read as a beetle
  at station size: `BuffaloTop` is the one to use from now on), `MonthChits`, `Counter`, `RecCardLate`. Stage-1 items unchanged.
- `photos.json`: recreations R3 (2C), R4 (2F), R5 and R6 (3D) added; the one photo retry (the Mehsana buffaloes, for 2B) got 429
  from Wikimedia again: no photos, the world stays drawn (noted under `photo_leads_not_fetched`). `credits.md`: R3-R6 added.

### What chapter 2 contains (`chapters/ch02.py`, row 2, y 3,000, running LEFT, stations 2A..2F at x = 27,000 ... 0)

- **2A (24-25) A GOVERNMENT CREAMERY · ANAND** (ghost until "creamery"; ILLUSTRATION · A GENERIC CREAMERY): a generic creamery drawn
  from above (`Shed`: tile roof, annex, a smoking boiler chimney, a lime-washed compound wall, cans drying upside down); the name
  chit VERGHESE KURIEN (pale title from arrival) lights on "Kurien": ENGINEER · ANAND FROM 13 MAY 1949, ROLE AND DATES ONLY · AMUL
  DAIRY (no portrait, no honorific); the KAIRA UNION tin sign and three cans; a dashed lime footpath runs from the creamery to the
  union on "stayed", a ping on "union"; the role chit THE KAIRA UNION lights on "manager": MANAGER FROM APR 1950 / LATER GENERAL
  MANAGER.
- **2B (26-28) THE BUFFALO** (chapter II's revealing move): the camera arrives pushed in (zoom 1.42) on three buffaloes
  (`BuffaloTop`) and ONE summer row of 4 cans (SUMMER / WINTER ghost labels; ROWS SHOW THE RATIO, NOT LITRES under the heading);
  the buffalo lights and pings on "buffalo"; on "two" ten winter cans (2.5 rows) arrive in a wave and the camera pulls back to the
  station as **×2.5** lands (WINTER YIELD VS SUMMER · AMUL DAIRY · HISTORY PAGE); **BY 1953** on "fifty-three"; NO REGULAR MARKET
  (pale after the pull-back) lights on "nowhere": FOR THE WINTER SURPLUS · AMUL DAIRY · HISTORY PAGE; on "extra" milk spills from
  three winter cans (1F's spill, again).
- **2C (29-31)**: a fresh can sours on "spoils" (SPOILS); a jute sack and a butter block pop in on "powder" / "butter" (KEEPS on
  "keep"); R3 on a RECREATION card on "buffalo" (AMUL DAIRY · H. M. DALAYA PAGE: "…considered unsuitable / for spray-drying due to /
  its high fat content…"), marked on "fat", "unsuitable", "spray"; a buffalo beside it lights; the chit H. M. DALAYA (pale title)
  lights on "Duh-laa-ya": DAIRY TECHNOLOGIST · 1921–2004 / ROLE AND DATES ONLY · AMUL DAIRY; five hand prints (his team) on "team";
  a generic SPRAY-DRYER sketched on a cream sheet (MILK IN · HOT AIR · POWDER OUT · ILLUSTRATION · GENERIC) starts to mist and drop
  powder on "found".
- **2D (32-34) OUTSIDE HELP**: three crates open on "UNICEF", "Zealand", "F A O" (equipment cans, a gear, rolled drawings), their
  chits lighting (UNICEF · NEW ZEALAND / COLOMBO PLAN · FAO / TECHNICAL AID); a dashed arrow to a plant plan (laid out faintly,
  painted on in lime on "build"; ILLUSTRATION · NOT THE REAL PLAN); **₹50 LAKH** on "fifty" (₹?? before; POWDER + BUTTER PLANT ·
  AMUL DAIRY · HISTORY PAGE); the chit THE PLANT shows **MON 31 OCT 1955** on "thirty-first", stamped COMPLETED; a sack and a
  butter block pop in on "powder" / "butter"; the chit AMUL SAYS (pale from arrival) lights on "Amool": A WORLD FIRST / FOR
  BUFFALO-MILK PRODUCTS / ITS OWN CLAIM · AMUL DAIRY · HISTORY PAGE. No ceremony, no visitor, no stone.
- **2E (35-36) THE WINTER SURPLUS**: 2B's winter pile (10 cans) with its spilt milk; from "take" the cans empty one by one into a
  spray-dryer drawn from above (`DryerTop`, mist swirling) and come back upside down to dry; six sacks pop out of its chute; the
  spilt milk dries up; twelve month chits (J ... D) turn over on "all", a can on each back; MILK ACCEPTED · YEAR-ROUND on "year",
  PRICES · STEADIER on "steadier" (AMUL DAIRY · LEADERSHIP PAGES); **AMUL** painted in lime as a word (ghost before) on "Amul",
  'AMULYA' (SANSKRIT) = PRICELESS · AMUL DAIRY · HISTORY PAGE on "amulya". Never the logo, the mascot or the brand colours.
- **2F (37-38)**: R4 on a RECREATION card (V. KURIEN · WORLD BANK CASE STUDY · MAY 2004), marked on "surplus" and "powerful";
  SNF = SOLIDS-NOT-FAT lights on "solids"; **ANSWER A**: a NEW `SealedCan` A (lit at L(37) + 0.3) is cut open on "worked" and ringed
  (`ctx.answer_A`; 1B's three stay sealed); its chit A · SURPLUS MILK lights: DRIED INTO POWDER / ANSWERED IN II; a small dryer
  and two sacks (dims on "dryer"); NEXT: III · THE ANAND PATTERN on "strength" and the neel arrow out LEFT; Veil at E(38) + 0.1.
  Then scene.py's turn (U2: CLOSED II · THE WINTER FLOOD / WINTER MILK TURNED INTO POWDER / ANSWER A: A DRYER FOR BUFFALO MILK;
  J3).

### What chapter 3 contains (`chapters/ch03.py`, row 3, y 6,000, running RIGHT, stations 3A..3F at x = 0 ... 27,000)

- **3A (39-40) TIER 1 · A VILLAGE SOCIETY** (ghost until "owned"): the SOCIETY tin sign over a wooden counter (`Counter`) with an
  open collection can; a member's passbook (MEMBER'S PASSBOOK on its cover) opens on "share": MEMBER · **1 SHARE**, stamped PAID;
  the chit MEMBERSHIP lights: BUY 1 SHARE / SELL MILK ONLY TO THE SOCIETY (NDDB · THE ANAND PATTERN); a member's can slides in, a
  hand print beside it, and milk flows to the counter on "pours"; DAILY on "every".
- **3B (41-43) PAY · BONUS · VOTE**: the fat-test bottle glints on "tested"; the PAYMENT SLIP lights on "fat": PAID ON FAT % + SNF %
  / SNF = SOLIDS-NOT-FAT (NDDB); three members (hand prints with 3, 2, 1 cans: ILLUSTRATION · 3 MEMBERS) get brass bonus coins in
  proportion on "bonus" (YEAR-END BONUS on "end"; SHARED BY LITRES POURED on "poured"); OPEN TO ALL on "open", REGARDLESS OF CASTE, /
  CREED OR COMMUNITY (AMUL DAIRY · LEADERSHIP PAGES) on "caste"; each member drops ONE slip into a tin ballot box on "One member";
  ONE VOTE EACH (neel) / WHATEVER THEY POUR on "vote". No per-farmer income, no profit figure.
- **3C (44-45) MILK OUT · MONEY BACK**: three SOCIETY signs with a can each (SOCIETIES); the DISTRICT UNION (a steel tank, feed
  sacks) on "district" (OWNED BY THE SOCIETIES; PROCESSING · FEED / VET CARE · BREEDING on "processes"); milk flows society ->
  union on "buys"; the STATE FEDERATION (a tin-roofed depot with a loading dock) on "federation" (OWNED BY THE UNIONS), milk flows
  union -> federation; brass coins flow back federation -> union -> societies from "sells" (MILK / MONEY labels); ONE BRAND (neel)
  on "brand". NDDB · THE ANAND PATTERN.
- **3D (46-48) WHO HIRES WHOM**: PROFESSIONALS / HIRED BY THE BOARD on "Professionals"; ACCOUNTABLE TO ELECTED LEADERS (NDDB) on
  "answerable"; THE BOARD / ELECTED BY MEMBERS on "boards"; six members' hand prints and an arrow on "farmers" / "elect"; R5 and R6
  on two RECREATION cards laid out with grey rows (`RecCardLate`): "They can hire me, they can fire me." appears on "Kurien" (V.
  KURIEN · RECALLING 1964), marked on "hire" / "fire"; "In order to create an Anand ... first find a Bombay (milk demand system)."
  appears on "rule" (V. KURIEN · MAY 2004), marked on "Bombay"; V. KURIEN · WORLD BANK CASE STUDY · MAY 2004 under them; **ANSWER
  B, PART 1**: a NEW `SealedCan` B (lit on "rule") is cut open on "market" and ringed (`ctx.answer_B1`), its chit lights: B · PART
  1 OF 2 / OWNERS: THE FARMERS / WHERE THE RUPEES GO: SEE V.
- **3E (49-50) FOUR TIERS · TODAY** (chapter III's revealing move; AREAS NOT TO SCALE on "pyramid"): the camera arrives low and
  close (zoom 1.28) on the pyramid's dashed outline and rises to the station as the `Pyramid` is pressed in tier by tier: **36
  LAKH** FARMERS (FY2025-26 · GCMMF / 5 APR 2026) on "thirty-six", **≈ 18,600** VILLAGE SOCIETIES (AMUL.COM / READ 31 DEC 2026) on
  "eighteen", **18** DISTRICT UNIONS (FY2025-26 · GCMMF / 5 APR 2026) on "eighteen unions", **1** FEDERATION · GCMMF / ONE BRAND on
  "one federation"; THE AVERAGE SOCIETY: **≈ 194 FARMERS** on "ninety-four", **≈ 1,700 L A DAY** on "seventeen" ("?" before),
  six cans and a 0.8 can (`PartCan`) on "litres", **= 6.8 CANS** · 1 CAN = 250 LITRES; AVERAGES · COMPUTED / 36 LAKH ÷ 18,600 /
  3.1 CRORE L ÷ 18,600.
- **3F (51)**: the pattern's stamp (THE ANAND PATTERN, a lime print) pressed again twelve times across the clay from "whole"
  (`StampPrints`; ILLUSTRATION · COPIES); NEXT: IV · OPERATION FLOOD (ghost) lights on "country"; the neel arrow out RIGHT on
  "copied"; Veil at E(51) + 0.1. The last copies land as the turn begins. Then scene.py's turn (U3: CLOSED III · THE ANAND PATTERN
  / SOCIETY · UNION · FEDERATION / FARMERS OWN EVERY STEP; J4 -> chapter 4's placeholder).

### Checked (stage 2; final code, final timing, words.json)

- `out/contact_ch02.jpg` and `out/contact_ch03.jpg` (a still per line plus extras at the 2B push-in / pull-back, 2E's drain, the
  3A arrival, the 3E rise and 3F); `out/strips_ch02.jpg` (1F -> U1 -> cart track -> J2 -> 2A, every station move, 2F -> U2 -> J3 ->
  3A) and `out/strips_ch03.jpg` (every move, the 3E arrival and rise, 3F -> U3 -> J4 -> 4A placeholder): the joins are clean;
  mid-whip frames show the rope coil, the drying cans or the hand-cart. 1080p crops just before / at / after every figure or
  year change (×2.5, BY 1953, ₹50 LAKH, MON 31 OCT 1955, the four tiers, ≈ 194, ≈ 1,700, 6.8 CANS): "?" (or nothing) before the
  word, the figure at once, no in-between value, no year beside a wrong figure; every COMPUTED / attribution / date label present
  where its figure shows. The 720p drafts with the voice **`out/draft_ch02.mp4`** (99.0-168.7 s, 320 s on 3 workers) and
  **`out/draft_ch03.mp4`** (165.9-232.8 s), frames pulled at the hit words (`out/draft_ch02_frames.jpg`,
  `out/draft_ch03_frames.jpg`).
- `checks40.py films/L040_amul 99.0 232.5 0.25`: **0 findings**. `make_beats.py`: **0 warnings**. `facts.py`: every assert passes.
  `rule440.py films/L040_amul 23 52`: only the accepted exception (the quotes on RECREATION cards: lines 30, 37, 47, 48).
- Fixed after the passes: 1B's `Buffalo` read as a beetle at station size (new `BuffaloTop`: a barrel with hook bones, ears,
  crescent horns, a tail); the creamery read as a red slab (weathered tiles, a compound wall, visible smoke); the dryer sketch's
  mist was white on white (a pale neel chamber, powder in ochre); 2E's left half went empty once the pile drained (the cans now
  come back upside down to dry; month chits fill the bottom right; AMUL moved under the pile); empty areas before their words
  (2A's role chit, 2B's no-market chit, 2D's AMUL SAYS and date chits now lay out pale titles; 2D's plan is laid out faintly
  before it is painted); the 3E push-in arrived on bare clay (the pyramid's dashed outlines now show from arrival); the tier
  labels touched the tiers' feet (moved clear); 3B's fat-test bottle was a thin stick (bigger); 2A's role note ran to the frame
  edge (shortened to ROLE AND DATES ONLY · AMUL DAIRY); rule 5 / wording: "the government creamery" -> A GOVERNMENT CREAMERY,
  "milk all year" -> MILK ACCEPTED · YEAR-ROUND, "Sanskrit amulya, priceless" -> 'AMULYA' (SANSKRIT) = PRICELESS, "powder and
  butter" -> POWDER + BUTTER PLANT, "in the world" -> A WORLD FIRST, "by milk poured" -> SHARED BY LITRES POURED, "one member, one
  vote" -> ONE VOTE EACH, "the village society" -> A VILLAGE SOCIETY, "who runs it" -> WHO HIRES WHOM, "and his team" -> hand
  prints only.

### Unsure (stage 2)

- **2B's rows are a RATIO picture**: no daily litres for 1949-53 summer or winter milk are in the research, so the summer row (4
  cans) and the winter pile (10 cans) are labelled ROWS SHOW THE RATIO, NOT LITRES; the legend's 1 CAN = 250 LITRES still holds
  everywhere a count is shown (3E's 6.8 cans).
- **R3 is a fragment** ("…considered unsuitable for spray-drying due to its high fat content…"): the research quotes only these
  words from Amul Dairy's Dalaya page; the card marks the cut with ellipses and its header names the page.
- **Name chits say the names the voice says** (VERGHESE KURIEN, H. M. DALAYA): the brief asks for them; rule440 does not flag
  them ("Dalaya" is spoken "Duh-laa-ya"); `typed` describes the Dalaya chit as "name chit: H. M. DALAYA" for make_beats.
- **2E's month chits** (J F M ... D) show "all year" as a picture; the research gives no month-by-month data (none is implied).
- **3B's three members (3, 2, 1 cans) and their coins** are an ILLUSTRATION of "bonus by milk poured"; no amounts.
- **U2 / U3 keep stage 1's PAYOFF drafts** (no `PAYOFF_OVERRIDE`). U2's "ANSWER A: A DRYER FOR BUFFALO MILK" is chalked after line
  38 ("Its real strength was not the dryer"): consistent (A was the winter surplus), but stage 4 may reword it.
- The 2B push-in shows the bottom two buffaloes cut by the caption band (objects, not text); the ×2.5 lands while the camera is
  still pulling back (it is fully in frame about 0.6 s after "two").
- `meta.json` was not touched (no timing change).

## Done (stage 1, 31 Dec 2026)

- `facts.py`: a header (layout, CARE short form), the research file's docstring VERBATIM (every source tag), then **lines
  263-807 of the research file copied VERBATIM between the ==== markers: THE MODEL BLOCK** (START, PEOPLE, QUOTES, PLANT_1955,
  BRAND_NAME, TIERS, GCMMF_*, MILK_A_DAY_LITRES, OF, OF_TABLE, INDIA_MILK_MT, PER_CAPITA_G_DAY, FY26, VILLAGES, AMUL_WEB,
  FARMER_SHARE, prices, KAIRA_TODAY, GOVERNANCE_2006, every derived value, TRUE_SCALE, every assert, SHORT_098_USED,
  TITLE_IDEA / TITLE_ALTERNATES, TIME_SENSITIVE, LEFT_OUT, CARE, STORY, PHOTOS; checked equal line by line by
  `assemble_facts40.py`). Below it the stage-1 **FILM BLOCK** (all asserted): formatters `grp()` (Indian grouping: 1,24,000),
  `dmy()` (with weekdays: FRI 4 JAN 1946, SAT 14 DEC 1946, MON 31 OCT 1955); `_DOC` (the docstring with line breaks closed, for
  quote asserts); honesty labels; the dated "today" labels (`SRC_FY26`, `SRC_BAHS`, `SRC_80`, `SRC_WEB`) and source labels
  (`SRC_HIST`, `SRC_KURIEN04`, `SRC_PIB22`, `SRC_DAHD`, `SRC_WB98`, `SRC_TIF19`, `SRC_FAT`, `SRC_UNI06`, `SRC_CPI`); THE UNIT
  (`CAN_L` 250, `POOL_CANS` 10,000, `CANS_TODAY` 1,24,000, `POOLS_TODAY` 12.4, `CANS_END_1948` 20, `CAN_M2` 0.125 m2,
  `UNIT_CAN`, `UNIT_POOL`, `TRUE_SCALE_NOTE`); every on-screen string of chapter I (`HOOK_Q`, `A_*`, `B_*`, `LOOPS`, `C_*` incl.
  the R1 quote, `D_*` incl. the R2 quote, `E_*`, `F_*`); the voice's figures for II-VI and the finale asserted now (`S2_*` ..
  `S6_*`: 2.5x, ₹50 lakh, MON 31 OCT 1955, the tiers, 36 lakh / 18,600 / 18 / 1, 194 and 1,700 per society, 1965, 21.2 MT, 107 g,
  18 milksheds, 73,000, ₹1,700 crore, 1998, 253.81 MT, 12x, 30 days, 492 / 333 g, GCMMF 1973 / 6 unions / ₹121 crore, ₹73,450
  crore, 11.4%, over ₹1 lakh crore, over $10 billion, 15x real, 80% (11 Nov 2026), about 1 in 20, +2.3% / +11.6%, 20 MAR
  2006, 80 years, the four lessons, `END_ROWS`, `SF_1948`, `SF_TODAY`); `CHAPTERS` (the J boards) and `PAYOFF` (the U slates:
  drafts; a later stage may override one with `PAYOFF_OVERRIDE` in its own block); `LEGEND`. `python3 films/L040_amul/facts.py`
  re-runs every assert. **md5 of facts.py after stage 1: ca571d1be331a0dd8242925006a0116a** (stage 2's protected base). Later stages add their blocks at
  the END of facts.py, above the "later stages" line, and never re-run the assembler.
- `script.json`: 95 lines in 6 takes, `text` / `spoken` / `hero` / `typed` / `gap_after`, and 14 `fact_notes` (no new research,
  CARE, a source note per line group with the arithmetic, chronology, the pronunciation test). Lint: **0 warnings**; `beats.md`
  timed. Written by `make_script40.py` (text / spoken / gap; do NOT re-run), hero / typed and fact_notes by `heroes40.py` (lines
  1-23 = what chapter I builds; 24-95 = stage 1's PLAN marked "PLAN": refine them with your own heroes40_sN.py, asserting
  against `script_voiced.json`).
  **Story** (time only moves forward after take 1; each chapter ends on a hand-off):
  HOOK (1-9: June 1948, a handful of farmers in two village societies, about 250 litres a day; the year to March 2026, the
  federation behind Amul about 3.1 crore litres a day; about 1,24,000 times; more than twelve Olympic pools a day; "So how did
  a farmers' strike become this?"; not one hero: many hands; **OPEN LOOP A** "Why did too much milk nearly sink it?" (-> II);
  **B** "Why do farmers own a brand that sells over a lakh crore rupees a year? Does the money reach them?" (-> III, V); **C**
  "And if it worked here, why didn't it work everywhere?" (-> VI)) · I THE MIDDLEMAN PROBLEM (10-23: 1945 the Bombay milk
  scheme; milk from Kaira, around Anand, 427 km; Polson, contractors and middlemen; nobody fixed the farmers' price; 4 Jan 1946
  Samarkha; the demand and the milk strike; fifteen days, not a drop sold; the commissioner accepted; 14 Dec 1946 the union
  registered; founding chairman Tribhuvandas Patel; June 1948 pasteurising for Bombay from those two societies; end of 1948
  432 farmers and 5,000 litres; twenty times in about six months; "And more milk was about to become a problem.") · II THE
  WINTER FLOOD (24-38: Kurien posted to the government creamery, May 1949; manager from 1950, later general manager; the
  buffalo; winter 2.5x; by 1953 nowhere steady to sell; milk spoils, powder and butter keep; buffalo milk thought unsuitable
  for spray-drying; Dalaya and his team; UNICEF, New Zealand (Colombo Plan), FAO; a ₹50 lakh plant completed 31 Oct 1955;
  Amul says the first; milk all year, steadier prices; the name Amul from 'amulya'; the SNF-surplus line; "Its real strength
  was not the dryer.") · III THE ANAND PATTERN (39-51: who owned what; the share, the daily can; tested and paid on fat and
  solids other than fat; the year-end bonus; open to all, one member one vote; the union; the federation; professionals
  answerable to elected boards; "they can hire me, they can fire me"; "first find a Bombay"; 36 lakh farmers, about 18,600
  societies, 18 unions, one federation; about 194 farmers and 1,700 litres a society; "Then the whole country copied it.") ·
  IV OPERATION FLOOD (52-68: 1964 the government decided; NDDB 1965 at Anand; 21.2 MT in 1968-69; 107 g by 1970; Operation
  Flood from 1970; EEC-gifted powder and butter oil sold in India; dairies in 18 milksheds for the four metros; prime the pump;
  1973 GCMMF; World Bank loans; about 73,000 co-operatives and about ₹1,700 crore by 1996; growth under 1% -> over 4%; largest
  producer by 1998; 253.81 MT in 2025-26, about twelve times; a year of the old output in about a month; 492 g vs 333 g;
  "So what did the Gujarat federation become?") · V AMUL TODAY (69-77: FY2025-26 released 5 Apr 2026; ₹73,450 crore, +11.4%;
  the brand over ₹1 lakh crore, over $10 billion; 36 lakh farmers, 18 unions, 3.1 crore litres a day; about fifteen times
  1973 after inflation; GCMMF's 80% (Nov 2026), its own figure; about one litre in twenty; "So why did it work, and where does
  it fall short?") · VI WHY IT WORKED, AND ITS LIMITS (78-93: the farmers owned the route; technology, one seller, managers
  answerable; outside money at both moments; sheltered from global competition; copies did not succeed everywhere; the burden
  on women; "behave like multinationals"; the board moved against Kurien, he resigned; Dec 2026 +2.3% vs +11.6%; Kurien's
  1987 caution; four plain lessons) · FINALE (94-95: "It began with two village societies, and about 250 litres a day." /
  "Eighty years on: about 18,600 village societies, and 3.1 crore litres a day, by many hands.").
  Cut from the researcher's STORY (not voiced): the Kaira union's own 4.84 million litres a day today and 7,27,846 members
  (KAIRA_TODAY: a stage may show it on screen, dated "AMUL DAIRY · READ 31 DEC 2026"); 50+ countries; 24 billion packs; the
  2.3 million / 22% vs 25% world shares; fodder area -19%; consumer prices (Taaza ₹62 / Gold ₹80); 6 -> 12 -> 18 unions in the
  voice (screen only: 4D); the 2004 "production by the masses" line; the memoir lines (unconfirmed wording).
- **Voice: Chatterbox** (see "The voice": built, checked, FROZEN).
- `meta.json`: title (56 characters), `title_alternates`, description **2,711 bytes before photo credits and chapters**
  (summary with search phrases; notes: the dated "today" figures, the 80% as GCMMF's own statement, the different measures,
  "All ₹ figures nominal unless marked computed" and what is computed, "Amul says" for first in the world, drawn objects;
  short sources with dates; "For education only. Amul is a co-operative, not a listed company."; 5 hashtags); as
  `pipeline/upload.py` `build_body` builds it with the 17 chapters (no photos): **3,478 bytes**. Tags (16), localizations
  es / pt / hi / id / de / fr (titles 51-59 characters; Hindi in Devanagari with Amul in Latin script), `sources` (15, with
  URLs), `disclaimer`, `care`, `photos` (none: why, and the leads), a thumbnail block (the real thumbnail is the hook frame:
  `thumb_t` 21.1 s = 1A with ×1,24,000 and 12.4 OLYMPIC POOLS landed; stage 4 decides on the render and LOOKS at the png),
  `pillar` **business**, `currency`, `airs`, YouTube chapters as `{"title", "line"}` (17, the first at line 1, the shortest
  11 s), `end_screen` {start 441.908, end 457.908, after line 93}, `lead` 0.4, `tail` 5.051 (set by `set_tail40.py`).
  Generator: `make_meta40.py` (re-run after any timing change).
- `photos.json` + `assets/`: **no photos** (Wikimedia answered 429 to every file; Openverse throttled for 22 h): the leads (the
  Amul plant at Anand CC BY-SA 3.0; the 1951 Delhi Milk Supply Scheme photos PD-India; buffaloes near Mehsana CC BY-SA 4.0; a rail
  milk wagon CC BY-SA 4.0; a village milk collection point CC BY-SA 4.0) are kept under `photo_leads_not_fetched` with labels;
  `recreations` R1 (1C) and R2 (1D). `credits.md` is a draft.
- `LAYOUT.md`: the world, the accent, the unit, the type, the geometry, the turns, the stations per chapter (a plan for II-VI
  with the open loops and callbacks), the finale and the end screen.
- `scene.py` (the scaffold, made from L039's: the look (wall-based, dark-ish, warm), the board (`items.OtlaBoard`), the dawn
  light (`DawnLight`), the caption mask (`BoardBand`, top 0.80), the U-slate payoffs (`PayoffSlate` + `Flash`;
  `F.PAYOFF_OVERRIDE` honoured), the J numerals (`NumeralLit`), the turns (down across the cart track at zoom 0.46),
  placeholders, the placeholder finale with the end-screen composition, a hidden frame-fixed `ctx.disclaimer`), `items.py`
  (this film's items; the docstring lists them), `probe_ch.py` (contact sheet per chapter; `L040_PROJECT=<dir>` probes a
  scratch copy), `fonts/` (LICENSES.txt), `credits.md` (draft).
- **Chapter I complete**: `chapters/ch01.py`, lines 1-23. See below.

### What chapter I contains (`chapters/ch01.py`, row 1, running RIGHT, stations 1A..1F at x = 0 ... 27,000)

- **1A (lines 1-5), frame 0** (zoom 0.899 drifting to 0.915): HOW DID / 250 LITRES A DAY / BECOME 3.1 CRORE? (Baloo head 150,
  the last line neel); JUNE 1948 · ≈ 250 L (fig 160) · A DAY · 2 VILLAGE SOCIETIES · KAIRA UNION · AMUL DAIRY · HISTORY PAGE;
  FY2025-26 pale with ?.? CRORE (spins until "three"); ONE big generic can in the `CanZoom` window (x - 150 .. x + 1,830) and
  the unit chit 1 CAN = 250 LITRES / THE WHOLE DAY OF JUNE 1948. Everything is on screen at t = 0. Line 2: from L(2) + 0.45 the
  window pulls back at TRUE SCALE (area at a pool's 2 m depth) through ×10 CANS, ×100 CANS, ×1,000 CANS (dashed outlines and
  one readout chit at the window's top left), the 10,000 cans of pool 1, the pool itself (stone coping, milk with a sheen,
  neel-and-white lane-rope floats, starting blocks), then all 12.4 pools (the 0.4 pool part-filled, the rest an empty tiled
  basin), ending at W(2, "three") + 0.25 when **3.1 CRORE** (neel, FY2025-26 · GCMMF · 5 APR 2026, LITRES EVERY DAY · 18 UNIONS)
  lands; TRUE SCALE · AREA AT A POOL'S 2 M DEPTH during the pull-back. Line 3 "lakh": **×1,24,000** (fig 190, neel) with (1.24
  LAKH TIMES). Line 4 "twelve": **12.4 OLYMPIC POOLS** and the pools' milk glows neel; 1 POOL = 10,000 CANS · OLYMPIC POOL · 50 ×
  25 × 2 M · 25 LAKH LITRES. Line 5 "strike": the 1948 can, a true-size neel speck on pool 1, is ringed with an arrow: THE 1948
  DAY / 1/10,000 OF ONE POOL; the question underlined.
- **1B (lines 6-9)**: NOT ONE HERO · MANY HANDS (ghost until "hero"); 26 lime hand prints pressed one by one from "took";
  a can, a fat-test bottle, a spanner, an aid crate and a buffalo light (with a ping) on "farmers", "testers", "engineers",
  "donors", "buffaloes" (no labels: rule 5). Right: three **sealed cans** (wire seal, lead seal, tags A B C; `ctx.loops`),
  each with its question chit appearing and lighting on its word: A SURPLUS MILK / WHY IT NEARLY SANK THE UNION / OPENED IN II
  ("sink"); B OWNERSHIP / WHOSE BRAND IS IT? / WHERE DO THE RUPEES GO? / OPENED IN III AND V ("brand") with AMUL BRAND: OVER
  ₹1 LAKH CRORE · FY2025-26 · GCMMF · 5 APR 2026; C LIMITS / WHERE THE COPIES STRUGGLED / OPENED IN VI ("everywhere").
- **1C (lines 10-13)** BOMBAY'S MILK · 1945 (on "Bombay"; BOMBAY MILK SCHEME · AMUL DAIRY · HISTORY PAGE): a schematic map on
  the clay: ANAND pin (KAIRA DISTRICT (KHEDA); lit on "Anand") and BOMBAY (NOW MUMBAI); the milk route draws on, milk drops
  flowing; **427 KM** on "four" (NOT TO SCALE). The chain: five village cans -> CONTRACTOR (on "contractors") -> MIDDLEMAN (on
  "middlemen") -> Anand; the POLSON chit (PRIVATE DAIRY · SINCE 1929) on "Polson". Line 13 "fixed": PRICE TO THE FARMER /
  **NOT FIXED**; R1, Amul Dairy's own line on a RECREATION card ("No one had taken the trouble to fix the price of milk to be
  paid to the producers."), its middle line marked.
- **1D (lines 14-16)**: the SAMARKHA VILLAGE pin with FRI 4 JAN 1946 (lit on "Samarkha"); the meeting: 16 lime hand prints
  pressed in a ring around a lime circle (from "Samarkha"; gone 0.8 s before "fifteen"); THE DEMAND / THEIR OWN
  CO-OPERATIVE (appears and lights on "demanded"); villages' cans -> the milk route -> a can at POLSON: the drops flow until
  "strike", then freeze and fade as a bamboo pole drops across the route; MILK STRIKE (neel); ?? DAYS waits from "strike".
  Line 16: 15 numbered day chits appear on "fifteen" (never before: the count is a figure) and flip to their dark side (a neel
  stroke) in a wave; **15 DAYS** lands; R2 on a RECREATION card ("The farmers called a
  'milk strike'. It lasted 15 days. Not a drop of milk was sold to the milk merchants."), lines 3-4 marked on "drop" /
  "merchants".
- **1E (lines 17-19)**: the chit THEIR DEMAND / A CO-OPERATIVE OF THEIR OWN is stamped **ACCEPTED** on "accepted" (BY THE MILK
  COMMISSIONER · AMUL DAIRY · HISTORY PAGE); THE KAIRA UNION lights on "registered", its chit REGISTERED / SAT 14 DEC 1946 /
  UNDER BOMBAY ACT VII OF 1925 appears and a second stamp REGISTERED presses on; line 19: TRIBHUVANDAS PATEL / FOUNDING
  CHAIRMAN · 1903–1994 (ROLE AND DATES ONLY); three cans wait bottom right.
- **1F (lines 20-23)**: JUNE 1948 (on "June"); ONE can (the unit) ringed, fed by two SOCIETY tin signs (dashed lines) on
  "village": ≈ 250 L A DAY / 2 VILLAGE SOCIETIES; DEC 1948 (on "end"): 20 cans arrive in a wave on "five" with **5,000 L A
  DAY** (and 20 CANS · AMUL DAIRY · HISTORY PAGE) and **432 FARMERS** on "four"; line 22 "Twenty": **×20** (neel) / IN ABOUT 6
  MONTHS; line 23: one more can and milk spills over it onto the clay; NEXT: II · TOO MUCH MILK on "problem" and the neel arrow
  out RIGHT; the station sinks back (Veil 0.30) at E(23) + 0.1. Last key E(23) - 0.15.
- Then scene.py's turn: the payoff is chalked onto U1 at E(23) + 0.30 (CLOSED I · THE MIDDLEMAN PROBLEM / A STRIKE, A UNION,
  ×20 BY DEC 1948 / FARMERS SELL TO THEIR OWN UNION, the last line neel), held, the camera glides down across the cart track to
  J2 (II · THE WINTER FLOOD · 1949–1955 · THE POWDER PLANT), whose numeral is repainted neel at L(24) - 0.30; chapter 2 lands on
  2A (a placeholder until stage 2).

### Checked (stage 1; final code, final timing, words.json)

- `out/contact_ch01.jpg` (frame 0 and a still per line at its landed moment, plus the turn at 99.0 s); `out/strips_ch01.jpg`
  (every move: 1A->1B, 1B->1C, 1C->1D, 1D->1E, 1E->1F (6 frames each), 1F->U1->cart track->J2->2A (8 frames) and the hook's
  pull-back inside 1A (8 frames): no empty frame - the rope coil, the drying cans and the hand-cart pass by; the turn shows the
  chalked payoff, the track and J2 with its numeral repainted); the 720p draft with the voice **`out/draft_ch01.mp4`** (0-100.5
  s, 397 s on 3 workers; 219 MB) and frames pulled from it at every hit word (`out/draft_ch01_frames.jpg`: every figure lands on
  its word; "?" before, never a value in between; the draft predates one tweak: 1D's meeting ring now fades 0.45 s earlier,
  before the day chits appear); `out/landcheck_ch01.jpg` (1080p crops just before / at / after 3.1 CRORE,
  ×1,24,000, 15 DAYS, 5,000 L A DAY, ×20: "?" -> the value, nothing between).
- `checks40.py films/L040_amul 0 100.5 0.25`: **0 findings** (no text closer than 5 % to a side or 7 % to the top in a hold,
  nothing readable under the 74 % line, no text under 20 px caps at 1080p, no overlaps). `make_beats.py`: **0 warnings**.
  `rule440.py films/L040_amul 1 23`: only the accepted exceptions (line 2 vs the frame-0 question's "250 LITRES A DAY"; line 16
  vs the R2 quote card). `facts.py`: every assert passes. The voice files' md5 match `voice_hash.txt`. The whole film builds and
  probes end to end (placeholders for II-VI; the placeholder finale parks the whole yard 6-54 % across from 441.9 s).
- Fixed after the passes: the pools first read as ruled notebook pages (now a stone coping, a milk sheen, neel-and-white
  lane-rope floats, starting blocks, an empty tiled basin for the 0.4 pool); the step labels sat on the milk (one readout chit
  at the window's top left now); the speck label collided with ×1,24,000 (the grid shrunk to 0.84 and lowered 60 px; the label
  above the grid); the frame-0 can was small (s0 1,350 -> 1,950 px/m); RecCards too short (the footer over the last line:
  `RecCard.need_h`) and their type 17 px (Rasa 64 -> 76); 1C's Kaira label ran under the chits and the chain chits were 14-15 px
  (re-laid: the chain as a column on the left, chits 640 wide, POLSON / PRICE chits 1,350 wide, KAIRA DISTRICT (KHEDA));
  1B's brand note ran off the right edge and its B chit sub was 17 px (two short subs); 1D's day chits showed the count 15
  before "fifteen" (they appear on the word now) and lines 14-15 were half empty (a ring of hand prints = the meeting, gone
  before the days are counted); 1E's ACCEPTED stamp covered the demand text (moved right) and its chits were blank before
  their words (they appear on their words); 1F's village-society signs were unreadable (bigger, "SOCIETY") and its grid
  collided with them (the 20 cans moved right of the one can); the clay was too orange (desaturated) and the indigo boards too
  bright (darkened); rule-5 and lint re-wordings (see Honesty rules).

### Unsure (stage 1)

- **No photos.** Wikimedia and Openverse refused this machine all day (429; Openverse "expected available in 80,710 s"). The
  world is drawn; the leads are in photos.json. A later stage may try once (the Amul plant at Anand would suit 2E or 5A, the
  buffaloes 2B); do not burn time on it.
- **Line 95 (the closing line)**: medium.en heard "3.1 crore litres of milk a day" exactly on the take audio, but "3.1ql of Nulka
  Day" on the split clip, and small.en "core leaders of Nokude". Whisper does not know "crore" well; the words are there, but
  stage 4 should listen once in the mix (with 2, 19, 34, 71).
- **"Amul" is spoken "Amool" in lines 34 and 71** (the respelling both models hear as Amul); elsewhere the plain spelling (one
  model sometimes writes AMOL / AMEL). Captions read "Amul" everywhere (`text`).
- **The hook's true-scale square of milk**: one can = 250 litres is a drawn unit (not a real can size; real cans are smaller):
  `F.UNIT_CAN_SUB` says "THE WHOLE DAY OF JUNE 1948" and the hook says TRUE SCALE · AREA AT A POOL'S 2 M DEPTH. At 360p the
  1,000-can block draws as a plain fill for a few frames (the cans are under 2.2 px); at 720p / 1080p they are discs.
- **Line 2's spoken words repeat the frame-0 question** ("litres a day"): accepted as the hook exception (as L039's line 4).
- **1C's POLSON and PRICE chits are laid out with their titles from arrival** (their subs light on "Polson" / "fixed"): titled,
  not blank, but they wait about 8 s.
- The map in 1C is schematic (NOT TO SCALE): Anand and Bombay only; no district outline (none was sourced).
- `pipeline/briefs/looks_used.txt` was NOT edited (pipeline is read-only): see the checklist line for the owner.

## The voice (Chatterbox; built, checked, lines 2, 32, 34, 59, 71, 95 re-voiced, FROZEN)

- **Chatterbox** (`films/_kit/voice.json`: exaggeration 0.5, cfg 0.5, temperature 0.7), lead 0.4 s, tail **5.051 s**
  (`meta.json`; set by `set_tail40.py` so the end screen is exactly the last 16.0 s from L(94) - 0.4 = 441.908 s), one take
  per chapter (each line voiced on its own, seed 1000 x id + attempt, joined with 0.65 s pauses), chapter pauses **2.8 s**
  (`gap_after` of lines 23, 38, 51, 68, 77), line 93's `gap_after` **3.0 s** (the finale's lift-off), breathing gaps
  0.35-0.8 s. Total **457.908 s (7:37.9)**.
- How it was built (all logged): the pronunciation test first (`name_test40.py`, `names.txt` / `names2.txt` / `names3.txt`,
  logs `scratchpad/L040/names/name_test*.log`; small.en + medium.en, beam 5): Amul, Anand, Polson, Tribhuvandas Patel,
  pasteurising, UNICEF, Colombo Plan, F A O, milksheds, lakh, crore rupees, solids other than fat heard right; "Samarkha" heard
  "Samarka" (accepted); "Kaira" heard "Kyra" (medium) / "Cairo" (small) (accepted: KAI-ra; "Kayra" was worse); "Kurien" heard
  "Kurian" (medium) / "Korean" (small) (accepted; "Koorien" garbled); **"Dalaya" heard "DeLea" by both -> spoken "Duh-laa-ya"**
  (heard "de la Aya" / "Dulaalaya": duh-LAA-ya). Then `tools/film_build.sh films/L040_amul voice` voiced all 95 lines in one run
  (15:53-16:48 UTC, 55 min: lines with names were retried up to 4 times; `audio/chatterbox.log`, build log
  `scratchpad/L040/voice_build.log`; split_takes flagged 0 lines). Then **medium.en, beam 5, on ALL 95 lines**
  (`audio/voice_check_medium.json`, `scratchpad/L040/medium.log`; Whisper loaded from soundfile as a numpy array).
- **Fixed after the checks** (`splice40.py`, one line at a time, `REQUIRE=` a word both models must hear; KEEP_TAKES=1 re-splits
  between lines of one take; chains `splice_chain*.sh`, logs `scratchpad/L040/splice_chain*.log`; the first takes are in
  `scratchpad/L040/takes_v1/`): **2** "three point one crore litres" heard "core liters" (small) / "QL" (medium): re-voiced
  (attempt 1: "3.1 crore liters" by both; medium writes Amul as "AMOL"); **32** "fifty lakh rupee plant" heard "ruby" by both:
  re-voiced (both "50 lakh rupee plant"); **34** "Amul says" heard "Amel / Amal says" by both in every seed -> spoken **"Amool"**
  (names3: "Amool" / "Uh-mool" heard "Amul" by both) -> both "Amul says" (on the split clip medium hears "A mole says": the
  same sounds); **59** "Kurien's rule" heard "Kudian's" by both -> small "Korean's", medium "Kurian's" (as lines 24, 37, 47);
  **71** "the Amul brand" heard "Amel brand" by both -> spoken **"Amool"** -> both "Amul brand ... one lakh crore rupees";
  **95** "three point one crore litres a day" heard "core leaders" / "Qa" by both -> **re-worded "... 3.1 crore litres of
  milk a day ..."** (text and spoken; line 72's wording, which medium hears exactly) and chosen by medium.en (`CHOOSE=medium`:
  medium 1.00 on the take audio; small "core leaders of Nokude"; on the split clip medium hears "3.1ql of Nulka Day"). Then
  `set_tail40.py`, `KEEP_TAKES=1 ... voice`, `word_times.py`, medium.en on 2, 32, 34, 59, 71, 95 again (merged).
- **Accepted** (the remaining differences; small.en mean 0.951, medium.en mean 0.945): number formats ("1,24,000",
  "On 4 January 1946", "₹73,450" (70, medium drops "crore"; small hears it), "21.2 million tons"); "liters" / "tons" spellings;
  "farmer's / farmers" apostrophes (5, 17); "Kyra / Khyra / Kyrie" for Kaira (11, 18); "Samarka" (14); "Tripu Vanda's /
  Dripuvandas" for Tribhuvandas (19: the syllables are there; the name test heard it exact); "Dula Alayah / Dulaalaya" (31: the
  respelling's sounds); "Kurian / Korean" (24, 37, 47, 59, 85, 88); "AMOL / AMEL" in one model for Amul (2, 36, 69); "lakh core
  / lack core" (8) and "36 loch / lock farmers" (49: "laakh"); one-model slips: 9 "if it were TIR" (medium; small exact), 11
  "The mill came" (medium), 40 "pours nook" (medium), 42 "Milkport" (milk poured), 64 "note producer" (medium), 72
  "correlators" (small; medium exact); both: 58 "and 18 milksheds" (for "in"), 79 "the union sold as one" (for "the unions":
  the captions read "unions"). **Stage 4 should listen once to lines 2, 19, 34, 71 and 95 in the mix** (95 is the closing line).
- **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice` (except
  with `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move. (`hero` / `typed` may
  be edited; then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L040_amul`.)
  md5 of the frozen files: `tools/long_film/L040/voice_hash.txt`; a copy of the frozen script.json:
  `tools/long_film/L040/script_frozen.json`.
- `audio/voice_check.json` (small.en, all 95, the re-voiced lines merged) and `audio/voice_check_medium.json` (medium.en, all
  95, the re-voiced lines re-checked and merged) are complete; `audio/words.json` is written. **Commit** `audio/takes/*.wav`,
  `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and `fonts/` with the film (the
  owner's job).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I The middleman problem (with the hook) | `chapters/ch01.py` | 1-23 | 0.40 | 96.76 | 96.4 s | 309 | row 1 (y 0), right | BUILT (stage 1) |
| 2 II The winter flood | `chapters/ch02.py` | 24-38 | 99.56 | 165.84 | 66.3 s | 214 | row 2 (y 3,000), left | BUILT (stage 2) |
| 3 III The Anand pattern | `chapters/ch03.py` | 39-51 | 168.65 | 229.65 | 61.0 s | 193 | row 3 (y 6,000), right | BUILT (stage 2) |
| 4 IV Operation Flood | `chapters/ch04.py` | 52-68 | 232.45 | 312.92 | 80.5 s | 251 | row 4 (y 9,000), left | BUILT (stage 3) |
| 5 V Amul today | `chapters/ch05.py` | 69-77 | 315.71 | 361.04 | 45.3 s | 141 | row 5 (y 12,000), right | BUILT (stage 3) |
| 6 VI Why it worked, and its limits | `chapters/ch06.py` | 78-93 | 363.84 | 439.31 | 75.5 s | 228 | row 6 (y 15,000), left | BUILT (stage 4) |
| Finale | `chapters/finale.py` | 94-95 | 442.31 | 452.86 | 10.5 s + 5.05 s tail (end 457.91) | 38 | U6, then the lift-off to the whole yard | BUILT (stage 4) |

Total 457.908 s (7:37.9), 1,374 spoken words, 95 lines; end screen 441.908-457.908.
Word balance per stage: stage 1 (lines 1-23) 309 words / 96.4 s; stage 2 (24-51) 407 / 130.1 s; stage 3 (52-77) 392 / 128.6 s;
stage 4 (78-95) 266 / 89.0 s + the sound, render and pipeline work (the brief's guide: about 300 / 380 / 380 / 300). Pauses
between chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`.

## What stage 4 must know (from stage 3)

- **facts.py**: stage 3's protected base md5 is **3d59d600772e91e9e027971c4f355ae3**. Add a STAGE-4 BLOCK the same way
  (`insert_block40_s4.py`: copy `insert_block40_s3.py`, set that md5, rename the markers to STAGE-4; the protected text is everything
  outside the STAGE-4 markers, the STAGE-2 and STAGE-3 blocks included). Names already bound by stage 3: `SRC_NDDB_OF`,
  `SRC_GCMMF23`, `SRC_PIB24`, `SRC_KTABLE`, `GLASS_FULL_G`, `KG_PER_L`, `CHART`, `CHART_LBL`, `_LO`, `_dash`, `_PCT`, `S4A_*` ...
  `S5F_*`, and **`PAYOFF_OVERRIDE`** (= {5: ...}): to override U6 keep U5's line, e.g. `PAYOFF_OVERRIDE = dict(PAYOFF_OVERRIDE, **{6:
  (...)})`.
- **Callbacks state**: A answered (2F, `ctx.answer_A`); B part 1 (3D, `ctx.answer_B1`) and **B part 2 (5D, `ctx.answer_B2`)**
  answered; **C stays for 6C**: open a NEW `SealedCan(..., "C", lit_t=.., open_t=..)` there (5F already shows a new sealed C,
  unopened, as the hand-off; 1B's three stay sealed). Callbacks used in stage 3: 3F's stamp opens 4A and closes 5F; 1D's stopped
  route flows again in 4C; 1A's pools return in 5B (`PoolGrid`) and 1A's 1948 can is ringed there as a speck. For 6B ("outside
  money at both moments") the 1955 crates (2D, `OpenCrate`) and 4C's sacks / drums (`Sack`, `OilDrum`) are the objects to recall.
- **Items to reuse in VI / the finale**: `StepTxt` (a label + year that step together), `Bar` + `ChartAxis` (Dec 2026's +2.3% vs
  +11.6% as two bars on one axis from 0), `SquareBar`, `DropSplit`, `PoolGrid` (the finale's 12.4 pools beside the one can),
  `Ledger`, `TokenFly`, `SignGrid`, `GlassFill`, `PartCoin`. ch04.py's `chart()` and the `land()` helper (a fact with "?" from
  `q_from`) are local: copy them.
- **Rows**: row 6 (y 15,000) travels LEFT from x 27,000; J6 shows VI · WHY IT WORKED · AND WHERE IT FALLS SHORT; 5F hands off with
  NEXT: VI · WHY IT WORKED, the pattern's stamp and a sealed can C (LIMITS · WHERE THE COPIES STRUGGLED · OPENED IN VI).
- **The finale placeholder** still shows 1A's hook question in its whole-yard view while line 94 is spoken (rule440 flags "250
  LITRES A DAY" for line 94): stage 4's finale should dim or fade it (`type_fade`) or accept it as the hook callback.
- Stage 3 kept to the stage-2 patterns: chits with figures appear on their word; pale titles otherwise; `Land` with `q_from`
  ("?" for each digit) before a spoken figure; push-ins (4E at zoom 1.30, 5E at 1.50) keep every visible text inside the margins
  and above their own 74 % line (texts that would be cut appear after the pull-back).

## What stage 3 must know (from stage 2)

- **facts.py**: stage 2's protected base md5 is **045e55e38c3087920d85c1aefac4d12b**. Add a STAGE-3 BLOCK the same way
  (`insert_block40_s3.py`: copy `insert_block40_s2.py`, set that md5 and rename the markers to STAGE-3; the protected text is
  everything outside the STAGE-3 markers, the STAGE-2 block included, so leave the STAGE-2 block alone). Scan for names already
  bound first (`SRC_PEOPLE`, `SRC_PATTERN`, `ROLE_ONLY`, `_frag`, `S2*_*`, `S3*_*` exist).
- **Callbacks state**: A is answered (2F, `ctx.answer_A`); **B part 1** is answered in 3D (`ctx.answer_B1`, chit "B · PART 1 OF 2 /
  OWNERS: THE FARMERS / WHERE THE RUPEES GO: SEE V"): **5C must open B part 2** with a NEW `SealedCan(..., "B", lit_t=..,
  open_t=..)` (word its chit "B · PART 2 OF 2"); C stays for 6C. 1B's three cans stay sealed. 1A's pools return in 5B; 3E's
  per-society 6.8 cans are on the unit.
- **Items to reuse**: `BuffaloTop` (not 1B's `Buffalo` icon), `Sack` / `ButterBlock` / `OpenCrate` (4C's EEC/WFP sacks and drums
  can be `Sack` + a new drum), `CoinRoute` (money flowing), `Tank` / `Shed(roof="tin", dock=True)` (dairies, depots),
  `PlantPlan(ghost_t=)`, `RecCardLate` (a card laid out from arrival, its words appearing when spoken), `MonthChits`, `PartCan`
  (a fraction of a can), `StampPrints` (3F's copies: 4A may open on the same stamp), `Pyramid` (`tier_y`).
- **Rows**: row 4 (y 9,000) travels LEFT from x 27,000; the J4 board already shows IV · OPERATION FLOOD · 1964–1996 · THE
  NATIONAL COPY; 3F hands off with NEXT: IV · OPERATION FLOOD and a pyramid stamp pressed twelve times (the copies are an
  ILLUSTRATION, not a count).
- **Chit pattern used in stage 2**: titles with no figure are laid out pale from arrival (`title_lit=False`, `t_in` = the
  station's) and their subs light on the word, so no station arrives half-empty; chits whose titles would carry a figure appear
  on the word (`t_in = lit_t - 0.3`). `Paint(..., ghost=True)` for headings, hidden `Paint(lit_t=, t_in=lit_t - 0.3)` for dates.
- **Push-ins**: 2B (zoom 1.42 -> 0.91 on "two") and 3E (zoom 1.28, rising to 0.91 by "eighteen unions") are the revealing moves;
  checks40 skips frames while the camera moves, so keep a push-in's own frame free of text cut by the edge or under 74 %.

## What stages 2-4 must know

- **The voice is final** (see "The voice"). Timing: `ctx.L(i)` / `ctx.E(i)` / `ctx.W(i, word)` (words.json; a case-insensitive
  SUBSTRING of the SPOKEN text: check the word is not inside an earlier word, e.g. "one" in "nineteen forty-one", "four" in
  "fourteenth"; "Dalaya" is spoken "Duh-laa-ya"; use `nth=` for a repeat). The turn lands on chapter n's J board at L(first) -
  0.45; the chapter's first key is due at L(first) + 0.35 .. 0.55 on station A (even chapters: x = 27,000, travelling LEFT).
- **Rows go DOWN** (y = (ch - 1) x 3,000). Even chapters travel LEFT (station A at x = 27,000; arrows out point left).
- **The cart track is the bottom of the frame** (the clay ends at y + 960): nothing readable below y + 759 (the 74 % line at the
  hold zoom 0.9105); content x ± 1,830, y - 800 .. y + 780 (top 7 %); keep camera centres within about ± 40 of the station
  (move the light with `light=` instead).
- **No station may arrive half-empty or show a blank card**: lay every station out on arrival (objects, ghost Paint labels
  without figures, sealed cans) and light things on their words. **A label that carries a figure is never readable before
  its word** (`Chit` subs, `Paint(lit_t=)` without ghost, `ctx.Land(..., spin_from=)`). A chit whose subs carry figures
  appears on its word (`t_in = lit_t - 0.3`), so no blank chit shows. Never draw empty can slots for a count that lands
  later.
- **One unit, one scale**: ONE CAN = 250 LITRES (`F.UNIT_CAN`, `CanGrid`, `draw_can`) and ONE POOL = 10,000 CANS (`F.UNIT_POOL`,
  `CanZoom._pool` draws one pool; reuse it for 5B's 12.4 pools and 5D). Say the unit on every station that counts milk. National
  milk is in TONNES (bars, `F.SRC_BAHS`), never cans, except the one COMPUTED share line (5D, approximate). Neel = the key
  figure / the mark; nothing else is coloured for meaning.
- **Build stations from physical objects that move and change** (cans arriving, sealed cans opened, routes that flow and
  stop, sacks and drums that are sold, crates that open, a dryer that swallows the winter pile, glasses that fill to scale, a
  pyramid of real counts, a bar of 100 with 80 lit); chits only for labels and sources.
- **Callbacks set up in chapter I**: (a) **1B's sealed cans** (`ctx.loops`, A B C): answer A in **2F**, B in **3D** (part 1) and
  **5D** (part 2; stage 3 moved it from 5C), C in **6C**, each with a NEW `items.SealedCan(x, y, 150, t_in, "A", lit_t=t, open_t=t_answer)` whose wire is
  cut and lid slid off on the answer, ringed; 1B's three stay sealed (stage 4 may open them in the whole-yard view). (b) **1A's
  one can and 12.4 pools** (`CanZoom`; the speck): 5B ("3.1 crore litres a day" = 12.4 pools again) and the finale (the one can
  beside the pools, "1948: two villages" / "today: about 18,600"). (c) **1C's chain** (villages -> contractor -> middleman ->
  Polson): 6A redraws it without the middlemen. (d) **1F's spill** (too much milk): 2B's winter pile overflows the same way.
  (e) **1D's stopped route**: 4C's milk routes to the four metros flow.
- **CARE per chapter**: II (Kurien by role and dates, no honorific; Dalaya by role; "Amul says" for first in the world; no
  ceremony; the name AMUL as a word, never the logo); III (NDDB's and Kurien's words; real counts dated; areas NOT to scale,
  said so; averages COMPUTED); IV (nobody named for 1964; EEC/WFP gift labelled; tonnes not litres; availability vs
  consumption; World Bank's words "under 1% ... over 4%"); V (every figure with `F.SRC_FY26`; two sales measures, two labels;
  the 80% attributed, `F.SRC_80`, "not an audit"; COMPUTED 15x and 1-in-20; no profit, no per-farmer income, no Short
  drawings); VI (each limit attributed and dated; 2006: only the dated facts; Dec 2026: one union, one month, as reported;
  `F.EDUCATION` + `F.NOT_LISTED` in the world; lessons general, not advice).
- **Sizes** that read (world px at the hold zoom 0.9105; 1 world px ≈ 0.455 px at 1080p): headings (Baloo head) 110-150; hero
  figures (fig) 130-260; labels (condb) 70-96; notes 66-72 (Hind ≥ 66 = 20 px caps; checks40 flags under); RecCard size 76
  (Rasa caps 0.58: 76 = 20 px); chit subs ≥ 70 (a chit shrinks a long line to fit: make it wider or split the line).
- **Photos**: none (see `photos.json` `photo_leads_not_fetched`). If a later stage gets one, place it with
  `engine.Print("P01", x, y, w, rot, t_in, pin=False, sfx=False)` and a credit line beside it (66-72, e.g. "PHOTO: NOTNARAYAN ·
  CC BY-SA 3.0 · 2009"), add it to photos.json and credits.md. Never a person as the subject; no logo as the hero.
- **Sound** (stage 4): items cue their own sounds (`CanGrid` "ticks" (cans set down), `SealedCan` "pop" / "snip" + "slide",
  `Chit` / `Pin` / `Ping` / `NumeralLit` "pop", `RubberStamp` "stamp" (+ a small shake), `MilkRoute` / `Spill` "slide",
  `Barrier` "impact", `DayChits` / `HandPrints` "tick", `RecCard` "pencil", `PayoffSlate` "pencil" (chalk), `Flash` "stamp").
  Good fits for this world: a village at first light (birds, a far cow bell, a cycle bell, a hand pump), cans set down on
  clay, chalk on a slate, a rubber stamp, paper chits; no cash-register ding, no siren.
- **The end screen**: `meta.json` `end_screen` {start = L(94) - 0.4, end = start + 16.0}; the placeholder finale already parks
  the whole yard 6-54 % across, above the captions (the right 40 % is the dark earth). Keep any frame-fixed overlay
  (`ctx.disclaimer`, hidden so far) and every closing text left of about 54 % then.

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six stations over a TO BUILD line), so the film always builds. Copy the shape
of `chapters/ch01.py` (one block per station, A ... F, each ending with its camera keys (`hold()`)). `ctx.Land(...)` RETURNS
a Num; wrap it in `add(...)`.

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) - 0.3, E(last) + 0.4]`. Items may appear up to 0.8 s
   before `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there.** First key at
   `L(first) + 0.35 .. 0.55`, last key at `E(last) - 0.15`. Chapter 6 ends on its last station at `E(93) - 0.15`; the finale
   owns everything after.
2. **Own stations only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1830`, `y - 800 ..
   y + 780`. Do not draw on the J boards / U slates. End the chapter with a neel `Arrow` out of station F in `ctx.along(n)`
   and a `Veil(ctx.board, ..., strength=0.30)`.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when facts.py asserts it: add the assert in a NEW block at the END of facts.py, above the "later stages"
   line, with insert_block40_sN.py; scan for names already bound first). **A fact lands at once**; never a rolling number.
4. **Honesty labels and CARE rules** above. Recreations go in `photos.json` `recreations` (R3 ...).
5. **Show a phrase one way** (`rule440.py PROJECT first last`; `make_beats.py`).
6. **One accent: NEEL** (`ACC` type and marks on the clay, `ACC_LT` fills, `ACC_DK` type on chits / paper). `FINK` lime-white
   type, `FMUTE` notes, `GHOST` unlit, `INK` / `MUTE` on chits.
7. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New
   reusable items go at the END of `items.py` (add a line to its docstring).

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`) |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once (font fig by default; returns the Num: add it) |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.ulabel(ch)` its U slate, `ctx.jlabel(ch)` its J board, `ctx.along(ch)` the direction, `ctx.row_y(ch)`, `ctx.wood_y(ch)` (the cart track) |
| `ctx.frame(t, x, y, w=3660, h=1580, zoom=None, rot=0, strength=0.22, radius=None, light=None)` | camera + light key framing a block (its centre 42 % down); returns the zoom; ch01 uses zoom 0.9105 |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down |
| `ctx.head(text, x, y, t, size=118)`, `ctx.note(text, x, y, t, size=80)` | a heading lime-painted on the clay (`Paint`); a small note (condb) |
| `ctx.loops` | 1B's three `SealedCan`s (A, B, C) |
| `ctx.F`, `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.FINK`, `ctx.FMUTE`, `ctx.ACC`, `ctx.ACC_DK`, `ctx.ACC_LT`, `ctx.GHOST`, `ctx.CARD`, `ctx.BRASS` | facts and colours (more in items.py) |
| `ctx.board`, `ctx.band`, `ctx.disclaimer`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.OtlaBoard`; `Veil(ctx.board, x0, y0, x1, y1, t, strength=)`), the caption mask, the hidden honesty line, the payoffs (`PayoffSlate`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(93) + 0.1`) |

Items (items.py docstring): `OtlaBoard`, `DawnLight`, `clay_tex`, `track_tex`, `slate_tex`, `tin_tex`, `brush_tex`,
`leaf_tex`, `draw_can`, `CanGrid` (keys, `xy(i)`), `CanZoom` (`s_at`, `to_world`, `speck_xy`, `pool_rect`, `grid_rect`,
`_pool`), `SealedCan` (`open_t`), `draw_chit`, `Chit`, `Paint`, `LitTxt`, `RecCard` (`need_h`), `HandPrints`, `Buffalo`,
`TestBottle`, `Spanner`, `AidCrate`, `MilkRoute` (`stop_t`, `go_t`, `at(d)`), `Pin`, `Barrier`, `DayChits`, `RubberStamp`,
`Spill`, `TinSign`, `Disclaimer`; from L039 / L038: `Rule`, `Arrow`, `Bracket`, `Ring`, `Ping`, `wrap_words`, `BoardBand`,
`Veil`, `Flash`, `PayoffSlate`, `NumeralLit`, `type_fade`. (ch01.py also has a tiny local `_Can`: one can with `lit_t`.)

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L040_amul/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L040_amul/probe_ch.py 2 --extra 120.5,130    # add in-between moments
python3 films/L040_amul/probe_ch.py 0 --times 101,102.5 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L040_amul/probe_ch.py 7                      # the finale (lines 94-95 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L040_amul --t0 T0 --t1 T1 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
python3 /tmp/claude-0/s/304593061043/scratchpad/L040/tools/checks40.py films/L040_amul T0 T1 0.25   # layout checks
python3 /tmp/claude-0/s/304593061043/scratchpad/L040/tools/rule440.py films/L040_amul FIRST LAST   # rule 5
python3 /tmp/claude-0/s/304593061043/scratchpad/L040/tools/strips.py films/L040_amul OUT.jpg t0:t1:6 ...
python3 /tmp/claude-0/s/304593061043/scratchpad/L040/tools/sheet40.py films/L040_amul OUT.jpg t1,t2,... 2   # 1080p sheet
python3 /tmp/claude-0/s/304593061043/scratchpad/L040/tools/frames.py out/draft_ch02.mp4 OUT.jpg t1,t2,... 5 "labels|..."
python3 /tmp/claude-0/s/304593061043/scratchpad/L040/tools/landcheck35.py films/L040_amul OUT.jpg t:x0,y0,x1,y1 ...
```
A probe sheet takes about 20-60 s; checks40 over a 100 s chapter a few seconds (no rendering). render.py leaves `out/chunks/`:
delete it; keep 8 GB free. `L040_PROJECT=<dir>` makes probe_ch.py probe a scratch copy (`make_est40.py` builds one with
symlinks and an estimated timing).

## Helper scripts

Scratch: `/tmp/claude-0/s/304593061043/scratchpad/L040/tools/`; durable copy with a README: `tools/long_film/L040/` (copy it back
to the scratchpad if the scratchpad is gone: `*.py` -> `scratchpad/L040/tools`, `facts/` -> `scratchpad/L040/facts`,
`names*.txt` / `script_voiced.json` / `script_frozen.json` / `voice_hash.txt` -> `scratchpad/L040/`). Stage 1 wrote:
`make_script40.py` (text / spoken / gap: do NOT re-run), `heroes40.py` (hero / typed / fact_notes; asserts the voice fields
against `script_voiced.json`), `assemble_facts40.py` (built facts.py: do NOT re-run once a later block exists),
`make_meta40.py` (meta.json + the description measured as upload.py builds it), `set_tail40.py`, `chtable40.py`,
`make_est40.py`, `name_test40.py` (+ `names.txt`, `names2.txt`), `conv_scene.py` (+ `scene_doc.txt`), `checks40.py` +
`checks_lib.py` (L040 cap heights), `rule440.py`, `splice40.py` (re-voice ONE line and splice it in; ALWAYS pass
`REQUIRE=<word>`; `REQUIRE="a|b"` accepts either), `medium_check.py`, `sheet40.py`, `still40.py`, `strips.py`, `frames.py`,
`measure_desc40.py`; generic copies from L035-L039: `line_retest35.py`, `merge_vc.py`, `word_mask35.py`, `landcheck35.py`,
`times35.py`, `endcheck35.py`. Later stages: copy L039's `insert_block39_s2.py` as `insert_block40_sN.py` with the previous
stage's facts.py md5 as the protected base, and `heroes40.py` as `heroes40_sN.py`.
Stage 2 wrote: `insert_block40_s2.py` (+ `facts/stage2_block.py`: the STAGE-2 BLOCK; protected base = stage 1's md5),
`heroes40_s2.py` (hero / typed of lines 24-51; asserts the voice fields), `itemtest40.py` (renders items alone on plain clay for
a quick look: `python3 itemtest40.py OUT.png "[I.BuffaloTop(700, 700, 900, 0)]"`). All in both places (scratchpad and
`tools/long_film/L040/`, README updated).
Stage 4 wrote: `insert_block40_s4.py` (+ `facts/stage4_block.py`), `heroes40_s4.py`, `items/stage4_items.py`, `review40.py`,
`measure_desc40s4.py`, and copied L039's `camcmp39.py`, `pixcmp39.py`, `mix_check35.py` (now with `IDS=`), `cuekinds38.py`: all in
both places (README updated). The film folder holds the stage-4 pipeline (see "Rebuild (stage 4's commands)").
Stage 3 wrote: `insert_block40_s3.py` (+ `facts/stage3_block.py`: the STAGE-3 BLOCK; protected base = stage 2's md5
045e55e3...), `heroes40_s3.py` (hero / typed of lines 52-77; asserts the voice fields). Both in the scratchpad and in
`tools/long_film/L040/` (README updated). Stage 4: copy them as `insert_block40_s4.py` (protected base 3d59d600...) and
`heroes40_s4.py`.

## Known quirks and traps

- Fonts: `fig` / `head` Baloo Bhai 2 (caps 0.61 / 0.63; ₹ ≈ × · – → ½ ⅓), `cond` / `condb` / `label` Hind Vadodara (caps
  0.67; ₹ ≈ × · – ½; NO → ⅓: write "TO"; about 0.63 em a capital: measure with `kit.text_width`), `serif` Rasa (caps 0.58: use
  76+ for 20 px caps). Arrows: `items.Arrow`.
- The look is dark-ish (lime-white type on warm brown clay): `Txt` shadows are off (kit style "wall", overridden in
  scene.py); `Veil` redraws the clay (not a dark shade).
- `Chit(x, y, ...)`: (x, y) is the chit's LEFT-CENTRE; a pebble sits on its top edge. A chit's height must hold title x 0.70 +
  subs x 1.30 + margins; a long sub shrinks to fit the width (checks40 then flags SMALL): widen it or shorten it.
- `checks40` counts a `Paint` with `lit_t` (and no ghost) as visible from its `t_in`: give a label whose place is shared
  earlier `t_in = lit_t - 0.3` (1A's ×1,24,000 and 12.4 OLYMPIC POOLS).
- `CanZoom` draws its own internal camera (keys of world px per metre, log-eased); the 10,000 cans of pool 1 are drawn one by
  one only while each is ≥ 2.2 px on screen, then as a fill; the step readout chit sits at the window's top left.
- `RecCard.need_h(n, size)` gives the card height for n lines (header + footer); a card shorter than that lets the footer
  overlap the last line.
- `CanGrid`: keys [(t, n)]: the first key is the count shown from that time; later keys add cans in a wave (`wave` s). The figure
  beside a grid is NOT part of the item: add a `ctx.Land`.
- `OtlaBoard` caches a far view below zoom 0.09.
- A render worker re-loads scene.py, the chapters, items.py and facts.py for every chunk: never leave a half-written file in
  the film folder while a render runs.
- make_beats' chronology lint reads ANY 4-digit 1000-2099 number in `text` as a year ("FY2025-26" is not read; "2025-26" is
  read as 2025). Its rule-5 check is a SUBSTRING test of typed phrases (3+ words) against the caption text: "3.1 CRORE L" was
  flagged inside "3.1 crore litres".
- `nohup setsid CMD &` prints "Done" at once (setsid forks): check with `pgrep -fa`.
- Wikimedia (upload.wikimedia.org) and Openverse refused this machine on 31 Dec 2026 (429): do not burn time on them.
- The Chatterbox build took 55 min for 95 lines (lines with names were retried up to 4 times): run the voicing alone.

- (stage 2) `W(i, "F A O")` finds line 32's spelled-out FAO; `W(43, "One member")` and `W(49, "eighteen unions")` pick a later
  occurrence by phrase; "powerful" not "power" (line 37 has "powder" first).
- (stage 2) `checks40` reads a `Chit`'s pale title as visible text from its `t_in`: a chit that would sit outside a push-in's
  frame or under its 74 % line must come in after the push-in (2B's no-market chit enters at "two" + 1.0).
- (stage 2) Wikimedia answered 429 again to the one photo retry (31 Dec 2026, late).
- (stage 3) `W(71, "Over", nth=1)` is the second "over" (OVER $10 BILLION); `W(65, "two hundred")` finds 253.81's first word (not
  "twenty"); `W(58, "four")`, `W(67, "four")`, `W(67, "three")`, `W(76, "one")` are the figures' first words (checked: no earlier
  substring). `kit.Num`'s "?" breathes between `spin_rgb` and the light neel: on cream paper pass `spin_rgb=MUTE`.
- (stage 3) Hind Vadodara / Rasa are wider than 0.6 em for caps: measure long source lines with `kit.text_width` before placing
  them (e.g. "BAHS 2026 · RELEASED 26 NOV 2026" at 66 = 1,112 px; a Rasa 76 line of 44 characters ≈ 1,480 px).
- (stage 3) A render worker reloads the film's files: stage 3 edited nothing in the film folder while its two drafts rendered.

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the voice
      (built, checked with small.en and medium.en, lines 2, 32, 34, 59, 71, 95 re-voiced, FROZEN), meta.json, photos.json (no photos: leads kept) +
      credits.md (draft), LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py), chapter I built, probed, checked (checks40
      0 findings, rule440 only the accepted exceptions), stripped, 720p draft with its frames sheet; helper scripts in
      `tools/long_film/L040/`.
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and
      `fonts/` with the film (the owner's job: this stage does not commit or push).
- [x] Stage 2: chapters II-III (`ch02.py`, `ch03.py`; lines 24-51); OPEN QUESTION A answered (2F), B part 1 (3D); STAGE-2
      BLOCK in facts.py; hero / typed 24-51; R3-R6; contact sheets, strips, landing crops, 720p drafts with frames sheets;
      checks40 0 findings, rule440 only the accepted card quotes, make_beats 0 warnings; helpers in `tools/long_film/L040/`.
- [x] Stage 3: chapters IV-V (`ch04.py`, `ch05.py`; lines 52-77); B part 2 (5D); 1B's buffalo fixed; STAGE-3 BLOCK in
      facts.py; hero / typed 52-77; R7-R8; contact sheets, strips, landing sheets, 720p drafts with frames sheets; checks40 0
      findings (0-365 s), rule440 lines 52-77 clean, make_beats 0 warnings; helpers in `tools/long_film/L040/`.
- [x] Stage 4: chapter VI (`ch06.py`, lines 78-93; C in 6C) and the finale (`chapters/finale.py`, 94-95), continuity, sound and
      score, the full 1080p render and its review, captions, thumbnail (`thumb_t` 22.1), pipeline files (`tools/film_spec.py`);
      checks40 0 findings (0-458 s), rule440 only the accepted exceptions, make_beats 0 warnings; helpers in `tools/long_film/L040/`.
- [ ] The owner: listen once, commit, upload / schedule (Fri 5 Feb 2027, 23:30 IST = 2027-02-05T18:00:00Z); set the 098_amul
      Short's "Related video" to this film once public (Studio only); add THE OTLA AT DAWN to `pipeline/briefs/looks_used.txt`
      (pipeline is read-only for film stages): "THE OTLA AT DAWN: a Gujarati village milk society's yard from above at first
      light, lipan clay platforms with lime borders, cart tracks, generic aluminium cans (1 can = 250 L; 1 pool = 10,000 cans),
      indigo tin boards, slates, neem shadows, neel (L040)".

