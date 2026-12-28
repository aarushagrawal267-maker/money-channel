# L032_dhirubhai: build state (read this first, then LAYOUT.md)

STATE: STAGE 1 DONE (28 Dec 2026)

Long cinematic film, 1920x1080, **7:26.6 (446.579 s)**, 83 lines, 1,249 spoken words, 6 takes (= the 6 chapters; lines 82-83, the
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
- **Tone**: no hero worship. Reliance's superlatives are said AS RELIANCE'S (lines 6, 23, 45, 66 do so). The narrator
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
  private sector conglomerate?"; the promise: the one idea, the small shareholders, what you can honestly copy, and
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
  (`meta.json`; set by `tools/set_tail32.py` so the end screen is exactly the last 16.0 s from `L(82) − 0.4` = 430.579 s),
  one take per chapter (each line voiced on its own, seed 1000 x id + attempt, joined with 0.65 s pauses), chapter pauses
  **2.8 s** (`gap_after` of lines 18, 29, 40, 54, 63), line 81's `gap_after` **3.6 s** (the finale's lift-off), breathing
  gaps 0.5-1.2 s. Total **446.58 s (7:26.6)**, 1,249 spoken words.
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
  **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice`
  (except with `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move.
  (`hero` / `typed` may be edited; then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project
  films/L032_dhirubhai`.) md5 of the frozen files: `scratchpad/L032/voice_hash.txt`.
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
  50 lakh shareholders (64) · What you can copy, and what you can't (74) (0:00, 0:19, 0:50, 1:29, 2:25, 2:46, 3:18, 3:44,
  4:37, 5:28, 6:27; the shortest 19 s); `end_screen` {start 430.579, end 446.579, after line 81}. Generator:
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
- **THE CHAIN strip** (`items.ChainStrip`, tested in stage 1, not yet used): five linked tickets from `F.CHAIN_S`; plan:
  2A shows links 1-2 (YARN TRADING 1957/58 · CLOTH 1966), 3-5 "?"; 3F link 3 "?" pulsing; IV reveals 3, 4, 5 on their
  words (4A, 4B, 4C) and lights all five on line 52; VI's lesson (6E) may echo it. Keep its size the same everywhere
  (3,400 x 360 suggested).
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
- Line 6 says "what Reliance calls India's largest private sector conglomerate": the phrase is Reliance's own (the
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
| 1 I The desk | `chapters/ch01.py` | 1-18 | 0.40 | 86.28 | 85.9 s | 264 | row 1 (y 0), yarn, right | BUILT (stage 1) |
| 2 II Trader becomes maker | `chapters/ch02.py` | 19-29 | 89.08 | 142.72 | 53.6 s | 156 | row 2 (y 2,900), suiting, left | placeholder (stage 2) |
| 3 III The equity cult | `chapters/ch03.py` | 30-40 | 145.52 | 195.81 | 50.3 s | 155 | row 3 (y 5,800), shirting, right | placeholder (stage 2) |
| 4 IV The chain | `chapters/ch04.py` | 41-54 | 198.62 | 274.80 | 76.2 s | 211 | row 4 (y 8,700), polyester/steel/pipe, left | placeholder (stage 3) |
| 5 V The other side | `chapters/ch05.py` | 55-63 | 277.60 | 326.19 | 48.6 s | 141 | row 5 (y 11,600), pipe, right | placeholder (stage 3) |
| 6 VI What to copy | `chapters/ch06.py` | 64-81 | 328.99 | 427.38 | 98.4 s | 291 | row 6 (y 14,500), pipe, left | placeholder (stage 4) |
| Finale | `chapters/finale.py` | 82-83 | 430.98 | 439.13 | 8.1 s + 7.45 s tail (end 446.58) | 31 | U6, then the lift-off to the whole counter | placeholder (stage 4) |

words 1249 total 446.579 end screen 430.579 446.579

Pauses between chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`. **End screen**: the last 16 s
are 430.579-446.579 (`meta.json` `end_screen`), from `L(82) − 0.4`; line 81 ends at 427.38 and its 3.6 s gap is the lift-off.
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
`make_meta32.py` (writes meta.json from facts.py and measures the description as `pipeline/upload.py` builds it),
`heroes32.py` (hero / typed), `notes32.py` (fact_notes), `chtable32.py` (the chapter table), `set_tail32.py` (the tail for
an exact 16 s end screen), `make_est32.py` (a scratch copy with an estimated timing), `splice32.py ID` (re-voice one line
and splice it into its take). `scratchpad/L032/make_script.py` wrote script.json's text / spoken / gap (do NOT re-run it:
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

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the
      voice (built, checked with small.en and medium.en, FROZEN), meta.json (description measured), photos.json + assets
      (3 reused: P01 nail art, P02 BSE, P03 Dalal Street), credits.md (draft), LAYOUT.md, the scaffold (scene.py,
      items.py, probe_ch.py), chapter 1 built, probed, checked, stripped, 720p draft with its contact sheet and strips.
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`,
      `audio/voice_check*.json` and `fonts/` with the film (the owner's job: this stage does not commit or push).
- [ ] Stage 2: chapters II-III (`chapters/ch02.py`, `ch03.py`), hero / typed of lines 19-40, a stage-2 facts block, turns
      1->2, 2->3, 3->4 stripped, contact sheets, 720p drafts.
- [ ] Stage 3: chapters IV-V (`ch04.py`, `ch05.py`): THE CHAIN payoff (1C's open loop: crude oil, line 49), the care lines
      58-62, hero / typed of lines 41-63.
- [ ] Stage 4: chapter VI, the finale and end screen (right 40 % empty for 16 s), continuity checks, sound (effects and a
      score made in code; nothing sentimental at line 58), the full render, captions, thumbnail (the hook frame),
      `credits.md`, pipeline files (`tools/film_spec.py`).
