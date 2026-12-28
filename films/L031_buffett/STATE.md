# L031_buffett: build state (read this first, then LAYOUT.md)

Long cinematic film, 1920x1080, **8:00.4 (480.427 s)**, 93 lines, 1,349 spoken words, 6 takes. "Warren Buffett's 'Dumbest'
Stock Is Now Worth $1.2 Trillion". Airs **Fri 15 Jan 2027, 23:30 IST**. A NEW topic (planned as L011_buffett, never made),
pillar `markets`, currency USD, global audience first. Facts ONLY from the verified research of 28 Dec 2026
(`pipeline/specs/L031_buffett_research.py`, `pipeline/specs/L031_buffett_sources.md`): no new research. Related films
(their looks are NOT reused; the long film goes deeper): `082_buffett_after_50` (Short: most of his fortune came after
52; not repeated here), `150_buffett_coke_dividend` (Short: Coca-Cola appears here only as a one-line callback, line 44),
`L022_compounding` (snowfield look). Built in 4 stages by separate agents.

**STATE: STAGE 3 DONE (28 Dec 2026).** Stage 1: facts, script, the voice (built, checked, FROZEN), meta.json, photos,
LAYOUT.md, the scaffold and chapter 1. Stage 2: line 73 re-worded and re-voiced alone (see "Done (stage 2)"), chapters 2
and 3 built, probed, checked, stripped and drafted. Stage 3: chapters 4 and 5 built, probed, checked, stripped and drafted
(see "Done (stage 3)"; the voice untouched). Chapter 6 and the finale are placeholders (the film builds and probes end to
end). Nothing is uploaded, scheduled, committed or pushed.
Still to do by the owner: commit the voice (`audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`,
`audio/words.json`, `audio/voice_check*.json`) and `fonts/` (Chatterbox is not deterministic across machines), with the
stage-1, stage-2 and stage-3 files (T05 changed in stage 2: its line 73; stage 3 changed no audio file).

## CARE RULES: WARREN BUFFETT DIED ON 1 DEC 2026, AGED 96 (every stage, every frame)

- Confirmed by Berkshire's release on Business Wire (1 Dec 2026, "Berkshire Hathaway Announces the Passing of Warren E.
  Buffett, its Chairman Emeritus") and CNBC (1 Dec 2026); in the research file as [BRK-PR-1201-26] / [CNBC26], with the
  earlier steps (Greg Abel CEO from 1 Jan 2026; Buffett Chairman Emeritus from 18 Sep 2026, Howard G. Buffett Chairman).
- **Past tense throughout** ("he wrote", "he called it", "his will said"); the company may be present tense.
- **Stated ONCE, plainly, where it belongs**: line 75, the end of chapter V (the succession): "Warren Buffett died on
  1 December 2026. He was 96." On screen at 5F: plain type only (1 DEC 2026 · AGED 96, source BERKSHIRE HATHAWAY RELEASE
  · 1 DEC 2026: `facts.DIED_S`, `facts.SRC_PR1201`). **Never in the hook, the title, the thumbnail**; the description
  mentions it once, in the summary's last sentence.
- No cause of death (none was disclosed), no eulogy, no sentimental music cue (stage 4: no score change, no silence cue,
  no swell at line 75; the turn after it is the normal 2.8 s turn), no black band, candle or portrait cue, nothing about
  his estate or the stock's reaction. The sky keeps rising (`ctx.sky_keys`): never darken at line 75.
- "Greatest investor" style praise: not used (LEFT_OUT: Abel's opinion). No hero worship: the film shows the mistakes,
  the bad years and the decade the index won.

## Honesty rules (every chapter)

- Quotes only exactly as `facts.QUOTES` / the `Q_` constants give them, with year and source on screen. NOT used: "Rule
  No. 1: never lose money" (no primary text); the 2008 op-ed's fear/greed wording (use the 1986 letter's, line 90).
- A quote the narrator reads appears on a typed page (`items.LetterPage`, a RECREATION: only the published words, the
  rest of the page grey rows, RECREATION + source in its footer); never ALSO typed as a caption (show a phrase one way).
- The 1964-65 share prices $12.375 / $18.50 are DERIVED (not printed by Berkshire): IMPLIED / "about" if ever shown.
- The record is Berkshire's own table (2025 letter): attribute it; show the honest part (2016-25 the index won, 14.8%
  vs 14.3%; the worst years −48.7% in 1974 and −31.8% in 2008; ahead in 40 of 61 years).
- $1,000 -> about $61M vs about $462K, the sub-period CAGRs and the funds' 36.3% average: COMPUTED FROM BERKSHIRE'S
  TABLE / COMPUTED (label them).
- Market value and price: the dated closes (18 Dec 2026, "AS OF" on screen; `facts.MCAP_*`, `PRICE_NOW_S`); the
  unresolved 24 Dec close is never shown.
- "$200 billion" is his 2010 WHAT-IF (CNBC), not an accounting loss; never merged with the separate "$100 billion or so"
  NICO-for-Berkshire mistake (not used).
- **No investment advice, no endorsements**: companies in plain type only, no logo drawn as artwork (credited photos
  with signage are fine). Line 91 says past results don't predict future returns and nothing is a recommendation; on
  screen `facts.PAST_RESULTS` and `facts.DISCLAIMER` ("FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT AFFILIATED WITH
  BERKSHIRE HATHAWAY"; also on the legend plate). His 2013 index-fund sentence is shown WITHOUT the fund brand.
- No politics.

## The look (details in LAYOUT.md)

**THE MILL AT FIRST LIGHT**: a face-on cut-away of an imaginary six-storey New England brick textile mill; the stations
are LOOMS seen from the front (unbleached cotton stretched in a cast-iron frame), one STOREY of six per chapter, chapter
1 on the ground floor, rising one storey per chapter (odd storeys left -> right, even right -> left); the route is THE
LINE SHAFT under every ceiling, still ahead of the camera and RUNNING behind it (pulleys, belts, a cobalt glint);
round-arched windows between the looms show the SKY, which follows story time from night (the dying mill) through dawn
(the float) and sunrise (the big buys) to morning (the scoreboard, the lessons); signs painted on the brick at the storey
ends (J: numeral, title, sub; U: the payoff brushed on); ONE accent COBALT (thread on the bobbins, the key figure,
money at work); the unit ONE BOBBIN; type Oswald + Zilla Slab + Special Elite. New for the channel: no material, object
or colour of L018-L030 or the recent Shorts repeats (no water tanks or pipes (L029), no lamp fields (L030), no quilt or
thread path (L026, L028)); structurally it shares the "rows of stations + a path + signs at the row ends" scaffold
with L025-L030.

## Done (stage 1, 28 Dec 2026)

- `facts.py`: a header (the care rules about his death, the honesty notes), the research file's docstring VERBATIM (every
  source tag [BRK-2014] [BRK-2025] [BRK-2024] [BRK-2023] [BRK-2022] [BRK-2021] [BRK-2020] [BRK-2016] [BRK-2017]
  [BRK-2018] [BRK-2013] [BRK-2009] [BRK-2007] [BRK-1996] [BRK-1995] [BRK-1988/89] [BRK-1986] [BRK-AR23/24/25]
  [BRK-Q3-26] [BRK-PR-0505-25] [BRK-PR-1110-25] [BRK-PR-0714-26] [BRK-PR-0918-26] [BRK-PR-1116-26] [BRK-PR-1201-26]
  [BRK-PR-26] [BRK-BNSF] [SEC-13F] [CNBC10] [CNBC26] [REU24] [REU26] [247W] [SA] [GP10] [CNBC17] [MSNBC08] [OBIT]
  [PTI26] [FILM082] [FILM150]), then **lines 188-680 of `pipeline/specs/L031_buffett_research.py` copied VERBATIM between
  the ==== markers: THE MODEL BLOCK** (constants with their source comments, FLOAT, TABLE, PRICE, QUOTES, BET,
  SUCCESSION, CASH, the derived values, TRUE_SCALE, every assert, TITLE_IDEA, TIME_SENSITIVE, LEFT_OUT, STORY; checked
  equal line by line by `scratchpad/L031/assemble_facts.py`). Below it the stage-1 FILM BLOCK (all asserted): formatters
  `usd`, `usd_b`, `usd_m`, `pct`; dated source labels (`SRC_*`, `RECREATION`, `COMPUTED_TABLE`, `NOT_ADVICE`,
  `NOT_AFFILIATED`, `DISCLAIMER`, `PAST_RESULTS`); the units (`UNIT_SHARE_DOLLAR`, `UNIT_PCT`, `UNIT_BILLION`,
  `UNIT_PLANT`, `BOB_1962`); every on-screen string of chapter 1 (`GAP_S` 12.5¢, `AGREED_S` $11.50, `OFFERED_S`
  $11.375, `TENDER_WORDS`, `MCAP` / `MCAP_S` $1.2 TRILLION / `MCAP_NOTE` / `MCAP_CALC` (1,418,900 × $863,236.63 = $1.22T,
  COMPUTED) / `MCAP_CNBC`, `CONTROL_S`, `NAME_S`, `MINUTES_WORDS`, plants 14 / 9 closed / `WORKERS_S`, `SHRINK_S` −37%,
  `PRICE_1962_S` / `WC_1962_S` / `BOOK_1962_S`, `STAKE_S` 38.6% ("nearly 39%" asserted), `STAKE_SHARES_S`, `AGE_S`,
  `QUARTER_S`, the quote constants); chapters 2-6: every figure the voice says, asserted now so later stages only lay
  them out (`MISTAKE_2010_S`, `NICO_S`, `FLOAT_1967_S` / `_1970_S` ("doubled"), See's `SEES_*` (76×, "four decades"),
  GEICO, `FLOAT_1980_S` / `_1990_S`, Coca-Cola `COKE_PCT_S` 63%, `GEICO_HALF_S`, `FLOAT_2000_S`, 2008 (−31.8% "nearly
  a third", S&P −37.0%), `BNSF_S`, "about $4 billion a year", `APPLE_COST_S`, `FLOAT_2018_S`, `APPLE_2023_S`
  ("almost five times"), two-thirds sold, `TAX_2024_S`, `CHECKS_2024` 26,352, `CAGR_S`, `OVERALL_S`, `THOUSAND_S`,
  40 of 61, `PRICE_NOW_S` / `PRICE_MULT_S` ×115,098, `DIED_S`, the sub-period CAGRs, `DECADE_S`, `BET_S`, `GIRLS_S`,
  `INDEX_WORDS` (no fund brand)); `CHAPTERS` (the J signs), `PAYOFF` (the U signs), `LEGEND`.
  `python3 films/L031_buffett/facts.py` re-runs every assert. (The FILM BLOCK's source is
  `scratchpad/L031/film_block.py`; `assemble_facts.py` rebuilds facts.py from the research file + it. Later stages add
  their blocks directly at the end of facts.py and never re-run the assembler.)
- `script.json`: 93 lines in 6 takes (= the 6 chapters; lines 92-93 are the finale, inside take 6), `text` / `spoken` /
  `hero` / `typed` / `gap_after`, and 25 `fact_notes` (no new research, care, honesty, a source note per line group with
  tag, date and URL, the arithmetic, the chronology, the pronunciation test, what was left out). Lint: **0 warnings**;
  `beats.md` timed (8:01.2). Written by `scratchpad/L031/make_script.py` (text / spoken / gap; do NOT re-run),
  hero / typed by `tools/heroes31.py` (asserts text / spoken / gap unchanged; lines 1-20 = what chapter 1 builds,
  21-93 = stage 1's PLAN, refine them), fact_notes by `tools/notes31.py`.
  Story (forward only after the hook; years that would step back are spoken without a year and shown on screen only):
  THE HOOK (1-9: May 1964, the mill's tender offer; agreed $11.50, the letter said $11.375; "an eighth of a dollar less:
  12.5 cents a share"; he didn't sell, he bought control; "the dumbest stock he ever bought: Berkshire Hathaway" (CNBC
  2010); the dying mill became a company worth about $1.2 trillion; the promise (the engine, the big buys, the record,
  what you can honestly copy); **open loop A**: how did a mill that paid no income tax end up paying America's biggest
  corporate tax bill? -> paid off in V) · I THE CIGAR BUTT (10-20: 1954 minutes; 1955 merger 14 plants / 10,000
  workers; seven years of losses, nine mills closed, net worth −37%; Dec 1962 at $7.50 < $10.25 working capital; the
  cigar butt; turning down the offer "a monumentally stupid decision"; April 1965 nearly 39%; May 1965 control at 34;
  more than a quarter of BPL's money in a terrible business; "the dog who caught the car"; "Now he had to drive it.") ·
  II THE ENGINE (21-33: 18 years of struggle; "a mistake, his mistake" (2024 letter); about $200 billion (his 2010
  what-if); NICO 1967 $8.6M, 15 minutes, a page and a half, no lawyers; float explained; "money we hold ... does not
  belong to us"; $19M -> $39M; "What would he buy?") · III THE FIRST BUYS (34-45: See's $25M -> $1.9B pre-tax over four
  decades on $40M, 76×, "envision rabbits breeding"; GEICO (once most of his net worth; a third by 1980 for $45.7M);
  float $237M; 1985 the textile business closed, the looms went quiet; 1986 Ajit Jain (India beat), "Make the trade!";
  Coca-Cola callback (one line); float passes $1.6B) · IV GOING BIG (46-58: GEICO's other half $2.3B; float $27.9B; **the
  bet, Dec 2007 (open loop B -> paid off in VI)**; 2008 the S&P −37%, Berkshire nearly −⅓; BNSF about $44B, "an all-in
  wager ..."; about $4B a year of dividends; Apple from late 2016, more than a billion shares for about $36B; float
  $123B; "The old mill had become a machine.") · V THE SCOREBOARD (59-75: Apple $174B, about two-thirds sold; the $1T
  close (Aug 2024); **the tax: $26.8B, a record, a $1M check every 20 minutes would fall short; when he took over, not a
  dime (loop A closed)**; May 2025 -> Abel CEO 1 Jan 2026; Abel's first letter, the table: 19.7% vs 10.5%, six million vs
  forty-six thousand percent, $1,000 -> $61M vs $462K, 40 of 61 years, once almost half lost; the stock at $7.50 now
  for more than $800,000 (stage 2's wording); Chairman Emeritus Sep 2026, Howard chairman; **"Warren Buffett died on 1 December 2026. He was 96."**)
  · VI WHAT TO COPY (76-91: not the float, not $44B deals, not a 60-year head start; 28% -> 11% vs about 10%; the index
  won 2016-25; "our size takes its toll"; his will: 90% low-cost S&P 500 index fund, 10% short-term government bonds;
  the bet: +125.8% vs +36.3%, "Fees never falter", Girls Inc. $2.2M; the habits: low costs, what you understand,
  patience (ten years / ten minutes), fearful / greedy (1986 wording); "Past results don't predict future returns ...
  not a recommendation to buy any share") · FINALE (92-93: "It began with a quarrel over 12.5 cents. For most people, his
  own advice was simpler: a low-cost index fund, and time.").
  Cut from the researcher's STORY (for length or because it did not earn its place): the one 1967 dividend, Waumbec
  (1975), the 99% pledge and giving, the cash pile ($352B; free for stage 3/4 on screen only if wanted), the ₹ figure,
  "Rule No. 1", the 2008 op-ed, the NICO-for-Berkshire $100B, the last Thanksgiving "kindness compounds" line (kept out
  of the close on purpose: the brief asked for a usable lesson there, and it would read as a eulogy after line 75).
- Voice: **Chatterbox** (`films/_kit/voice.json`: exaggeration 0.5, cfg 0.5, temperature 0.7), lead 0.4 s, tail
  **8.706 s** since stage 2 (`meta.json`; set by `tools/set_tail31.py` so the end screen is exactly the last 16.0 s from
  `L(92) − 0.4` = 464.427 s; stage 1: 8.705 s and 465.181 s), one take per chapter (each line voiced on its own,
  seed 1000 x id + attempt, joined with 0.65 s pauses, `tools/chatterbox_film.py`), chapter pauses **2.8 s**
  (`gap_after` of lines 20, 33, 45, 58, 75), line 91's `gap_after` **3.6 s** (the finale's lift-off), breathing gaps
  0.6-1.1 s. Total **480.43 s (8:00.4)** since stage 2 (stage 1: 481.18 s), 1,349 spoken words.
  How it was built (all logged): `tools/film_build.sh films/L031_buffett voice` voiced all 93 lines in one run (04:25-05:00
  UTC, `audio/chatterbox.log`, build log `scratchpad/L031/voice_build.log`): small.en check 93 lines, 0 below 0.85.
  Pronunciation test first (`scratchpad/L031/name_test.py`, `names.txt`, `name_test.log`: small.en + medium.en): every
  brief word right except GEICO in capitals (spelled "GE Ico": spoken as "Geico", heard GEICO); BNSF plain is heard
  right; "S and P five hundred" is heard "S&P 500"; Protégé Partners right.
  Checks after the build: **medium.en, beam 5** on lines 1-20 and every doubtful later line (`audio/voice_check_medium.json`,
  36 lines, `tools/medium_check.py`). Found and fixed: line 12 "Nine plants closed" heard "nine plans closed" by both
  models -> re-worded "Nine of its mills closed"; line 38 "an insurer" heard "and ensure" by both -> "an insurance
  company"; line 51 "as markets crashed" heard "crushed" by medium -> "as the S&P 500 fell 37%" (TABLE 2008, asserted).
  The three lines were re-voiced ALONE with the same voice settings (seed 1000 x id + 10 + attempt) and spliced into
  their takes between the 0.65 s pauses (`scratchpad/L031/splice31.py`, log `splice31.log`; both models then heard 12
  and 38 exactly and 51 as "Berkshire shares" for "Berkshire's shares"), then `KEEP_TAKES=1 tools/film_build.sh ...
  voice` re-split them (`split_takes` flags nothing) and `word_times.py` re-ran. The first takes are in
  `scratchpad/L031/takes_v1/`. The brief's single `--only TAKE` route was not used because re-voicing three whole takes
  (45 lines) would have taken about 20 minutes for three lines; the splice is the method L030 used for its line 72.
  Remaining medium.en differences are spelling / number forms only: 10 "board minute said" (the s merges into
  "said"), 34 "C's candies" (See's), 37 "helped by" (buy), 45 "a float" (the float), 51 / 68 "Berkshire shares"
  (Berkshire's), 66 "January 1, 2026", 75 "December 1, 2026. He was 96."
  **Stage 2 changed line 73 only** (see "Done (stage 2)": re-voiced alone and spliced into T05, both models heard it
  exactly; lines 1-72 keep their times to the millisecond, 74-93 moved 0.755 s earlier).
  **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice`
  (except with `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move.
  (`hero` / `typed` may be edited; then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project
  films/L031_buffett`.) md5 of the frozen files: `scratchpad/L031/voice_hash.txt`.
- `meta.json`: title **Warren Buffett's 'Dumbest' Stock Is Now Worth $1.2 Trillion** (59 characters: the researcher's,
  kept: searchable name first, "dumbest" is his own word (CNBC 2010), a curiosity gap the film pays off in its first 30
  s; no clearly better one), description **2,049 bytes before photo credits and chapters** (summary with search phrases,
  his death stated once in the summary's last sentence (never the first line), notes on the figures: Berkshire's own
  table, the decade the index won, what is COMPUTED, the market value AS OF 18 DEC 2026 and how it is computed, the
  $200B what-if, the recreations; 5 short sources with dates; "Past results do not predict future returns. Nothing here
  is a recommendation to buy any share." and "For education only. Not financial advice. Not affiliated with Berkshire
  Hathaway."; 5 hashtags); as `pipeline/upload.py` `build_body` builds it with all 5 photos and the 11 chapters: **3,588
  bytes** (limit 5,000). Tags (16), localizations es / pt / hi / id / de / fr (titles 56-60 characters; Hindi in
  Devanagari with the names in Latin script), `sources` (6, with URLs), `disclaimer`, `care`, a thumbnail block (the
  real thumbnail is the hook frame: `thumb_t` = E(3) + 0.3 proposed; stage 4 decides and LOOKS at the png; never a
  mourning cue), `pillar` **markets**, `currency` USD, `airs`, YouTube chapters as `{"title", "line"}`: 12.5 cents, and
  $1.2 trillion (1) · A dying mill, 1954-1962 (10) · The cigar butt and the takeover (13) · His mistake, and the engine:
  float (21) · See's Candies and GEICO (34) · Ajit Jain and Coca-Cola (42) · GEICO, the $1M bet, BNSF and Apple (46) ·
  $1 trillion and a record tax bill (59) · The scoreboard: 19.7% vs 10.5% (67) · What you can copy (76) · The index fund
  and the bet's result (82) (0:00, 0:42, 1:00, 1:38, 2:40, 3:24, 3:50, 4:53, 5:35, 6:22, 6:51 since stage 2; the
  shortest is 18 s); `end_screen` {start 464.427, end 480.427, after line 91} (stage 2; stage 1: 465.181-481.181).
  Generator: `tools/make_meta31.py` (re-run after any timing change: it also measures the description).
- `photos.json` + `assets/`: 5 credited photos REUSED from `assets/photos/` (graded `natural`): P01 Warren Buffett, a
  tight portrait (Aaron Friedman, CC BY 2.0; built into 1B; no year claimed for it), P02 the WELCOME BERKSHIRE HATHAWAY
  SHAREHOLDERS roadside sign (Neubie, CC BY 2.0; planned V/VI), P03 Apple's former Infinite Loop HQ (chatani, CC BY 2.0;
  planned 4F), P04 the NYSE trading floor by Bernard Gotfryd (Library of Congress, CC0; planned 4D), P05 the US Treasury
  Building (Supermac1961, CC BY 2.0; planned 5C). **No new photos**: Openverse answered 429 to every search
  (`scratchpad/L031/ph/search.log`) and the Wikimedia Commons API answered 429 too; nothing was downloaded into the repo.
  Recreations R0 (the mill), R1 (the typed pages of chapter 1), R2 (mill icons and bobbins). Unused photos drop out of
  the credits at stage 4. `credits.md` is a draft.
- `LAYOUT.md`: the look, the world, the accent, the unit, the geometry, the stations per chapter (a plan for II-VI with
  the open loops and where each photo goes), the turns, the finale and the end screen, the photo table.
- `scene.py` (scaffold: the look, the board, the sky keys, the caption mask, the U-sign payoffs (`PaintMark` + `Flash`),
  the J numerals (`NumeralLit`), the turns, placeholders, the placeholder finale with the end-screen composition),
  `items.py` (this film's items; the docstring lists them), `probe_ch.py` (contact sheet per chapter;
  `L031_PROJECT=<dir>` probes a scratch copy), `fonts/` (Oswald SemiBold `cond`, Zilla Slab Bold `slab`, Zilla Slab
  SemiBold `serif`, Special Elite `mono`, Homemade Apple `hand`; LICENSES.txt).
- **Chapter 1 complete**: `chapters/ch01.py`, lines 1-20. See below.

### What chapter 1 contains (`chapters/ch01.py`, storey 1, travelled RIGHT, looms 1A..1F at x = 0 ... 27,000)

- A (lines 1-4), **frame 0**: the camera a little wide (zoom 0.74: the loom, the dark night windows and a bobbin frame
  either side) easing in to 0.895; left, Berkshire's tender letter (RECREATION: header BERKSHIRE · 6 MAY 1964, the one
  typed line "for $11.375 per share", grey rows, footer RECREATION · 2014 LETTER) clipped to the cloth; right, MAY 1964
  · ONE SHARE, TWO PRICES, AGREED $11.50 / OFFERED $11.375 laid out faint, **12.5¢** (Zilla Slab, cobalt, 560) / THE
  GAP, A SHARE, and WHAT IT BECAME: $1.2 TRILLION / MARKET VALUE · AS OF 18 DEC 2026, all on screen at t = 0. AGREED
  lights on "eleven and a half", OFFERED and the letter's highlight on "three-eighths", 12.5¢ is ringed on "twelve", the
  letter's offer is struck through on "didn't sell", the cobalt tag MAY 1965 · CONTROL wipes in on "control".
  `meta.json` `thumb_t` = E(3) + 0.3 (12.5¢ ringed, both prices lit) is proposed.
- B (5-6): P01 clipped to the cloth (credit under it on three short lines); HIS VERDICT, DECADES LATER;
  BERKSHIRE HATHAWAY (slab) lights on "Berkshire" with a cobalt ping, CNBC, SQUAWK BOX · 18 OCT 2010 under it (his
  words are spoken, not typed); $?.? TRILLION laid out, **$1.2 TRILLION** lands on "one point two" (cobalt) with MARKET
  VALUE · AS OF 18 DEC 2026, the computation on two lines and the CNBC close.
- C (7-9) IN THIS FILM: six woven name tapes (I THE CIGAR BUTT · II THE ENGINE · III THE FIRST BUYS · IV GOING BIG ·
  V THE SCOREBOARD · VI WHAT TO COPY) laid out pale, each lit (cobalt edge, dark type) as the voice names it ("failing
  mill", "engine", "big buys" x2, "record", "copy"); right, the open loop: INCOME TAX PAID · 1965 $0 (lands on "no
  income tax", WHEN HE TOOK OVER) · 2024 $ ? BILLION (lights on "biggest"; A RECORD FOR ANY COMPANY?) and the tag
  ANSWERED IN CHAPTER V; the camera holds through line 9's 1.1 s beat. **Chapter V (5C) must pay it off: 1C's plate
  returns with $26.8 BILLION.**
- D (10-12): the board minutes (RECREATION: MINUTES · 29 JUL 1954, the real sentence in three typed lines highlighted
  as "dying" is said); 1955 · THE MERGER, ONE MILL = ONE PLANT: 14 mill icons in two rows; 14 PLANTS and 10,000 WORKERS
  light on their words; LOSSES FOR 7 YEARS; on "Nine of its mills" nine icons go dark one after another, 9 OF 14 SHUT;
  NET WORTH −37% lands on "more than a third"; 1955-1962 · BERKSHIRE HATHAWAY 2014 LETTER.
- E (13-15): DECEMBER 1962, ONE BOBBIN = $1 A SHARE: PRICE PAID $7.50 (7.5 of 11 bobbins wind cobalt on "seven
  dollars") and WORKING CAPITAL $10.25 (10.25 wind in dark thread on "working capital"), one pitch (one scale); BOOK
  VALUE: $20.20 A SHARE as a note; the camera pushes in (zoom 1.22) on the 2014 letter page (RECREATION: 2014 LETTER ·
  27 FEB 2015; the cigar-butt sentence highlighted line by line from "discarded"); back out, a typed slip "That was a
  monumentally stupid decision." slides on and is highlighted on "monumentally".
- F (16-20): APRIL 1965, ONE BOBBIN = 1% OF THE SHARES: 100 bobbins, 38.6 wind from the bottom on "thirty-nine",
  **38.6%** / OF THE SHARES / 392,633 OF 1,017,547 SHARES / HELD BY HIS PARTNERSHIP (BPL); MAY 1965 · CONTROL on
  "control", AGED 34 on "thirty-four"; a quarter ring sweeps on "quarter", 25%+ / OF BPL'S CAPITAL, IN BERKSHIRE; a
  typed slip "I became the dog who caught the car." highlighted on "dog" (2014 LETTER · RECREATION); on "drive" the
  cobalt arrow runs out right and the loom sinks back (Veil 0.35). Last key `E(20) − 0.15`.
- Then scene.py's turn: the payoff is brushed onto U1 at E(20) + 0.30 (I · THE CIGAR BUTT / MAY 1965: CONTROL OF A
  DYING MILL, AGED 34 / MORE THAN 25% OF HIS PARTNERSHIP'S MONEY IN IT, the last line in cobalt), held, the camera
  climbs the stair tower to J2 (II · THE ENGINE · 1965-1970 · INSURANCE AND FLOAT), whose numeral is repainted cobalt
  at L(21) − 0.30; chapter 2 lands on 2A (built in stage 2).
- Checked (final code, final timing): `out/contact_ch01.jpg` (frame 0 and a still per line), `out/strips_ch01.jpg`
  (A->B, B->C, C->D, D->E, the E push-in, E->F: 8 frames each; F->U1->J2->2A: 12 frames: every glide shows the
  windows, columns, belts and floor machines between two looms, motion-blurred, the shaft running behind; no empty
  frame), the 720p draft with voice `out/draft_ch01.mp4` (0-100.5 s) and frames pulled from it at the hit words
  (`out/draft_ch01_frames.jpg`). `tools/checks.py films/L031_buffett 0 96.5 0.25` finds nothing (no text closer than 5 %
  to a side or 7 % to the top in a hold, nothing readable under the 74 % line, no text under 20 px caps at 1080p, no
  overlaps); `make_beats.py` 0 warnings; `rule4.py ... 1 20` finds only the narrator reading the quotes that are shown on
  their typed pages (lines 14, 15, 19-20: allowed, the pages are the documents).
  Fixed after the passes: the frame-0 camera widened to show the world; 1B's computation ran off the loom (two lines
  now); 1C's note repeated the spoken "biggest corporate tax bill" (now A RECORD FOR ANY COMPANY?); 1D's 14 PLANTS ran
  into 10,000 WORKERS and LOSSES / 9 SHUT collided; typed labels that repeated the voice re-worded ("7 YEARS OF
  LOSSES", "MORE THAN A QUARTER"; chapter titles IV THE BIG BUYS -> GOING BIG and VI WHAT YOU CAN COPY -> WHAT TO COPY,
  because 1C's tapes light while the voice says "the big buys" / "what you can honestly copy"); 1E's labels and values
  collided, the push-in cut a header and a figure at its edges (aimed right, page shortened, header shortened), the
  camera began the push-in during line 13 (now holds to E(13)); the letter pages' headers and footers were under 20 px
  (now 70-72); 1F's slip overlapped the bobbin field (smaller field, slip lower); the 1C tapes read as blank when laid
  out (stronger unlit tape and type); the legend plate showed at the bottom of frame 0 (moved to the far left).

## Done (stage 2, 28 Dec 2026)

### Line 73 re-worded and re-voiced (job A, done first)

- Why: line 73 said "now trades above $860,000 a share"; the 18 Dec close ($863,236.63) was only 0.4% above that, the
  film airs 15 Jan 2027 and a YouTube video cannot be edited after upload. New `text`: "The stock he first bought at
  $7.50 now trades for more than $800,000 a share." / `spoken`: "... at seven dollars fifty now trades for more than
  eight hundred thousand dollars a share." (the fact note of lines 67-73 says why). `gap_after` (0.9) and `id`
  unchanged; no other line's text / spoken / gap / id was touched (checked against stage 1's script.json).
- Method: stage 1's single-line splice. `scratchpad/L031/splice31.py 73` (same voice settings, seed 1000 x 73 + 10 +
  attempt): attempt 0 accepted (4.50 s); **small.en and medium.en (beam 5) both heard "The stock he first bought at $7.50
  now trades for more than $800,000 a share."** (ratio 1.0); spliced into T05 between the 0.65 s pauses (72.24-77.52 s of
  the take). Log `scratchpad/L031/s2/splice73.log`. After the re-split, medium.en on `audio/lines/seg73.wav`: 1.00, the
  same words (`audio/voice_check_medium.json` row 73; `audio/voice_check.json` row 73 updated by the splice).
- Then `KEEP_TAKES=1 tools/film_build.sh films/L031_buffett voice` (re-split, `split_takes` flags nothing),
  `tools/set_tail31.py` (tail 8.705 -> **8.706 s**), the same voice step again (narration with the new tail),
  `films/_kit/word_times.py`, `make_beats.py` (0 warnings), `tools/make_meta31.py` (only `tail` and `end_screen`
  changed). T01-T04 and T06 are byte-identical (md5 as in `scratchpad/L031/voice_hash.txt`); T05 md5 now
  5e01b8b450aaf0644cf1d4741cb9ee2f.
- New times: **line 73 365.73-370.117 s** (was -370.872); **lines 1-72 keep exactly their start / end** (timing.json
  compared line by line) and their word times (word_times.py, re-run over the whole take, had nudged three words of
  lines 70-72 by 0.02 s on the SAME audio; stage 1's word times of lines 1-72 were put back, so `W()` of 1-72 is
  identical); **lines 74-93 moved 0.755 s earlier**; total **480.427 s (8:00.4)**, 1,349 words; end screen
  **464.427-480.427** (exactly 16.0 s from `L(92) − 0.4`); YouTube chapters "What you can copy" 6:22 and "The index fund
  and the bet's result" 6:51 (were 6:23 / 6:52; the shortest is still 18 s). `ctx.t_final`, the turns and the
  placeholder finale follow `ctx.L` / `ctx.E` (nothing in scene.py is tied to the old length; `END_AT` / `Z_END` /
  `CAM_END` are geometry). Chapter 1 renders pixel-identical to stage 1's code and audio (frames 0, 17, 45, 70, 92,
  96.5, 98 compared: max difference 0); the whole film builds and probes (`probe_ch.py 7`: the finale placeholder).
- `facts.py` stage-2 block: `PRICE_FLOOR = 800_000`, **`PRICE_FLOOR_S = "MORE THAN $800,000"`**, asserted below the 1 Dec,
  18 Dec and 24 Dec closes (the 18 Dec close is 7.9% above it). Stage 1's assert `PRICE_NOW > 860_000` stays (true of
  the dated close).

### Chapters 2 and 3 (job B)

- `chapters/ch02.py` (storey 2, travelled LEFT, looms 2A..2F at x = 27,000 ... 0) and `chapters/ch03.py` (storey 3,
  RIGHT, 3A..3F at x = 0 ... 27,000); each module's docstring lists its looms.
- New items in `items.py` (listed in its docstring): `wrap_words`, `Tally`, `Dial`, `InkStamp`, `FloatSpool`, `Loupe`,
  `BrassPlate`, `CandyBox`, `Bar`, `DateBeam`, and `MillBoard.machines` / `set_gap_kind` / `belt_phase` (a storey that
  is a WORKING textile floor until a time, then coasts to rest; empty by default, so storeys 1-2 draw as stage 1 built
  them). `facts.py` stage-2 block: every chapter-2/3 string and derived figure, asserted (the float in bobbins
  0.019 / 0.039 / 0.237 / 1.632, ×2.05 COMPUTED, See's 76 and 1.6 bobbins at ONE BOBBIN = $25 MILLION, GEICO 1951 /
  1976 / 33.3%, Coca-Cola 63% OF THE COST, 1990 $1,632 MILLION, the tally's 1967-1984; phrases that live only in the
  research docstring are asserted against `__doc__`). `photos.json` recreations R3-R8. `script.json` hero / typed of
  lines 21-45 rewritten to what is built (`scratchpad/L031/s2/tools/heroes_s2.py`, asserts text / spoken / gap
  unchanged); `make_beats.py` 0 warnings.

### What chapter 2 contains (II · THE ENGINE, lines 21-33)

- A (21) THE TEXTILE YEARS: **18** (Zilla Slab 820, cobalt) lands on "eighteen", YEARS / OF STRUGGLE; right, 1D's 14 mill
  icons return (9 dark: 1955-1962: 9 OF 14 SHUT) over a TALLY of 18 strokes scratched on through the line (ONE STROKE =
  ONE YEAR, 1967 ... 1984).
- B (22-24) the 2024 letter page (RECREATION, HIS LAST ANNUAL LETTER; `Q_MISTAKE_2024` typed, each line highlighted as
  read, the "mistake" line on "mistake"); **$200 BILLION** lands on "two hundred" with the tag HIS 2010 WHAT-IF, NOT AN
  ACCOUNTING LOSS and CNBC, SQUAWK BOX · 18 OCT 2010; two bars: BERKSHIRE, OCT 2010 (solid, on "Berkshire") and ×2 · HIS
  WHAT-IF (the same solid half + a hatched, dashed half growing on "twice"), the dashed half bracketed THE $200 BILLION.
  The NICO "$100 billion" mistake is not shown.
- C (25-26) 1967 · INSURANCE: NATIONAL / INDEMNITY (on "National"), WITH NATIONAL FIRE & MARINE, **$8.6 MILLION** (on
  "eight"); a stopwatch whose cobalt quarter sweeps to 15, **15 MINUTES** on "fifteen"; the contract as a full page and a
  half page of grey rows only (RECREATION), 1½ PAGES on "page"; NO LAWYERS stamped in ink on "lawyer".
- D (27-30) FLOAT (ILLUSTRATION): the camera arrives wide (zoom 0.74, the windows either side; scene.py's first grey
  key on "float") as FLOAT lands; a big spool: PREMIUMS IN · NOW (the top thread runs in on "up front", the winding
  rises), CLAIMS OUT · LATER (the bottom thread runs out on "later"), HELD IN BETWEEN, and on "invests" the winding turns
  COBALT and INVESTED lights; then a push-in (zoom 1.18) on the 2021 letter page (`Q_FLOAT_2021` highlighted).
- E (31-32) **ONE BOBBIN = $1 BILLION** introduced (header in cobalt): one big bobbin; a brass loupe over its foot shows
  ONE WRAP of cobalt thread on "nineteen" ($19 MILLION · 1967 = 0.019 OF A BOBBIN) and a second on "thirty-nine" ($39
  MILLION · 1970 = 0.039); ×2.05 · COMPUTED on "doubled".
- F (33) right to left (the storey's direction): THE MILL (TEXTILES, 1970), THE FLOAT (the bobbin, $39 MILLION · 1970),
  a cobalt thread runs left on "money" into a brass plate NEXT BUY / ? polished and pinged on "buy"; the cobalt arrow
  out LEFT, Veil; then scene.py's turn (U2 payoff, the climb to J3).

### What chapter 3 contains (III · THE FIRST BUYS, lines 34-45)

- Storey 3 is a WORKING TEXTILE FLOOR until line 41: `ctx.board.machines[row_y(3)] = (W(41, "looms") − 0.05, 0.9)`;
  its belts stream and its floor machines move along the whole storey (the gaps beside 3D set to a loom and a spinning
  frame); on "looms" everything coasts to rest and **stays still for the rest of the film** (the line shaft itself
  keeps running behind the camera: the insurance engine).
- A (34) 1972 · A CANDY COMPANY: a plain box of chocolates (ILLUSTRATION · PLAIN SHAPES, NO BRAND); SEE'S CANDIES (on
  "See's"), WITH CHARLIE MUNGER (on "Charlie"), **$25 MILLION** THE PRICE (on "twenty-five"), THE SELLERS ASKED $30
  MILLION; BOUGHT THROUGH BLUE CHIP STAMPS, LATER MERGED INTO BERKSHIRE; 2014 letter.
- B (35-37) ONE SCALE, **ONE BOBBIN = $25 MILLION** (on screen): THE PRICE, 1972 = 1 bobbin; 76 bobbins wind cobalt and
  **$1.9 BILLION** lands on "billion" (PRE-TAX EARNINGS 1972-2014, 76 BOBBINS); 1.6 bobbins and **$40 MILLION** on
  "forty" (ADDED INVESTMENT TO 2014, 1.6 BOBBINS); **76×** on "seventy-six" (EARNINGS ÷ PRICE); the slip "(Envision
  rabbits breeding.)" (2014 LETTER · RECREATION) highlighted on "envision".
- C (38-39) GEICO (on "Geico"); an oak timeline beam with brass date plates: 1951 (screen only) on "most": HIS OWN
  MONEY, a bar 65% cobalt, MORE THAN 65% OF HIS NET WORTH, 350 SHARES FOR $10,282; 1976 on "seventy-six": BERKSHIRE BUYS
  IN (SECOND HALF OF 1976); 1980 on "eighty": a pie, **33.3%** OF GEICO on "third", **$45.7 MILLION** on "forty-five",
  BY END-1980; 1995 letter.
- D (40-41) ONE BOBBIN = $1 BILLION again: FLOAT · 1980, the bobbin winds from 0.039 to 0.237, **$237 MILLION** on "two
  hundred"; 1D's mill icon (big): 1985 · TEXTILES on "eighty-five", its windows go dark and CLOSED lands on "closed";
  the small notes fade and the camera pulls back (zoom 0.50) to the whole bay (dawn in the windows, the loom and the
  spinning frame on the floor, their belts); **on "looms" every machine on the storey coasts to a stop**; the camera
  holds still through "quiet" (to E(41) + 0.3).
- E (42-43) 1986 · JOINED BERKSHIRE'S INSURANCE BUSINESS; an engraved brass name plate **AJIT JAIN**, dull until "Ajit",
  then polished (a sweep, a cobalt rule, a ping); NEW TO INSURANCE (on "insurance"), FROM INDIA (cobalt, on "India"); no
  flags; the 2016 letter page (RECREATION: `Q_AJIT` exactly) highlighted as read, "Make the trade!" underlined in cobalt
  on "Make".
- F (44-45) COCA-COLA (plain type, a callback: Short 150): 1988-1994, COST $1.3 BILLION (a bar, on "one point three"),
  DIVIDEND · 2025 $816 MILLION (a cobalt bar on the same scale, on "dividend"), **63%** OF THE COST (on "sixty-three");
  right, THE FLOAT SO FAR on one scale (ONE BOBBIN = $1 BILLION): 1967 $19M, 1970 $39M, 1980 $237M, then 1990 winds
  1.63 bobbins and **$1,632 MILLION** (the 2014 letter's table; the voice says "passed $1.6 billion") lands on "one point
  six"; on "bigger" the cobalt arrow out RIGHT, Veil; then scene.py's turn (U3, J4).

### Checked (final code, final timing)

- `out/contact_ch02.jpg` and `out/contact_ch03.jpg` (a still per line + extras in every glide, the push-in, the
  pull-back, the turns), `out/strips_ch02.jpg` / `out/strips_ch03.jpg` (every move: 1->2 turn, A->B ... E->F, 2->3 turn,
  the 3D pull-back, 3->4 turn), 1080p close-ups of the doubtful moments (the 3D bay; the machines cropped across the
  stop: the shuttle and flywheel run, then rest), the 720p drafts with voice `out/draft_ch02.mp4` (95.5-160.6 s) and
  `out/draft_ch03.mp4` (157.5-231.2 s) with frames at the hit words (`out/draft_ch02_frames.jpg`,
  `out/draft_ch03_frames.jpg`). `tools/checks.py films/L031_buffett 96 231 0.2`: **0 findings**. `rule4.py ... 1 45`: only
  the narrator reading quotes shown on their typed pages (14, 15, 19-20 from stage 1; 22, 30, 37, 43). `make_beats.py`:
  0 warnings. `python3 films/L031_buffett/facts.py`: every assert passes.
- Fixed after the passes: 2A and 2F left their lower thirds empty (re-spread, bigger); the loupe's rim was drawn filled
  and hid the view; the float spool's winding stayed under the in-thread (raised); the 2D push-in cut the page header
  (page shortened, aim lowered, zoom 1.18); 3B's labels ran into the bobbin grid (narrower pitch); 3F's 1990 figure
  collided with the ladder labels (moved up) and repeated the caption word for word (now the table's $1,632 MILLION);
  the 3D pull-back first left the floor machines under the caption band (re-aimed: the floor sits at 74 %) and its small
  notes under 20 px (they fade as the camera pulls back); labels that carried a figure were laid out readable before
  their word (×2, THE $200 BILLION, 1½ PAGES, 0.019 / 0.039 / 0.237 OF A BOBBIN, 76 / 1.6 BOBBINS, MORE THAN 65%: now
  `Land` with "?" until the word); the 1951 bar had no visible 100 % (a pale full bar under the cobalt 65 %); THE $200
  BILLION landed as the camera left (now 0.3 s after "twice").

### For stage 3 (and 4), from stage 2

- **Line 73 on screen (5F)**: keep the DATED close: `PRICE_NOW_S` ($863,236.63) with AS OF 18 DEC 2026 / `SRC_CLOSE`;
  the voice now says "for more than $800,000": `PRICE_FLOOR_S` is there if a label wants the spoken floor (never show
  the unresolved 24 Dec close). Rule 4: do not type "for more than $800,000 a share" while line 73 plays.
- **ONE BOBBIN = $1 BILLION** is established (2E, 3D, 3F's ladder: 1967 0.019, 1970 0.039, 1980 0.237, 1990 1.632).
  IV can continue the ladder: 2000 27.9 bobbins (`FLOAT_2000_S`), 2018 123 (`FLOAT_2018_S`), BNSF 44, Apple 36.
- Storey 3's belts and floor machines are STILL from 202.31 s to the end (finale pull-backs included); the other
  storeys keep stage 1's behaviour (belts stream behind the camera). Do not set `machines` for another storey unless it
  also tells a story.
- Rule 4 forced two wordings the brief had asked for literally: 2F shows NEXT BUY / ? (not "WHAT WOULD HE BUY?", which is
  line 33's words) and 3E shows NEW TO INSURANCE / FROM INDIA (not "BORN AND RAISED IN INDIA, NO INSURANCE EXPERIENCE",
  line 42's words); 3D shows 1985 · TEXTILES / CLOSED (not "THE TEXTILE BUSINESS CLOSED").
- Sound (stage 4): storey 3 under 3A-3D wants a low working-floor clatter (looms, spindles) that winds down with the
  machines from "looms" (202.3 s) and is gone by 203.2 s, leaving only the shaft's hum through "quiet" and the glide to
  3E (the chapter's turning picture; it is NOT the death line). Item cues already in place: Dial "ticks" (2C), InkStamp
  "stamp" (2C), BrassPlate "pop" (2F, 3E), DateBeam "pop" per plate (3C), LetterPage "pencil" highlights, Ping "pop".
- Speed: the 720p drafts ran 2.3-2.9 frames/s a worker (1,953 frames in 287 s; 2,211 in 284 s, 3 workers).

### Unsure (stage 2)

- 2B's what-if bars: the dashed half is labelled THE $200 BILLION because his own words tie the two ("twice as much ...
  This is $200 billion"); Berkshire's value in Oct 2010 ($205.6B) is SECOND and is not shown, so the bars are drawn as
  "×2", not to a dollar scale.
- 3C shows 1951 (screen only, as stage 1 planned) and "350 SHARES FOR $10,282" from the 1995 letter; the 2014 letter's
  "$9,800 net worth" was left out (it does not square with the 1995 figures).
- 3A's candy box is a generic ILLUSTRATION in plain shapes (labelled); if the owner prefers no candy picture at all,
  the box can be dropped and the name block centred.
- 3D's "felt" stop relies on motion and (later) sound: in a still the bay simply looks quiet. The machines are small at
  zoom 0.50 (the floor must stay above the caption band).
- The 720p drafts are silent apart from the voice (no effects yet: stage 4).


## Done (stage 3, 28 Dec 2026)

Chapters 4 and 5 (`chapters/ch04.py`, `ch05.py`; each module's docstring lists its looms). The voice was not touched:
script.json `text` / `spoken` / `gap_after` / `id` identical (checked against the backup), `audio/` md5s unchanged; only
`hero` / `typed` of lines 46-75 were rewritten to what is built (`scratchpad/L031/s3/tools/heroes_s3.py`, asserts the
rest unchanged), then `make_beats.py` (0 warnings, 8:00.4).

- `facts.py` STAGE 3 BLOCK (below stage 2's; the MODEL BLOCK and the stage 1-2 asserts untouched): every chapter-4/5
  string and derived figure, asserted (phrases that live only in the research docstring are asserted against it with
  whitespace normalised: "half of the company we didn't own", "wholly-owned subsidiary ... January 2, 1996", "largest
  acquisition in Berkshire Hathaway history", "the first U.S. company outside of tech", "four payments to the IRS ...",
  "about 5% of what all of corporate America paid", "Protege Partners picked five funds-of-funds (200+ hedge funds)").
  New figures, all computed + asserted: FLOAT_JUMP ×17 (1990 -> 2000, COMPUTED), FLOAT_BOB_2000 27.9, FLOAT_BOB_2018 123,
  APPLE_BOB 36, BNSF_BOB (34 + 10 debt = 44), BNSF_DIV_BOB 4.4, APPLE_MULT_S ≈ 4.8×, APPLE_SH_BOB 9.16 -> 3.00 (ONE BOBBIN
  = 100 MILLION APPLE SHARES), APPLE_SOLD_S −67%, T1_CLOSE_S $696,502.02, GAUGE_LABELS ($0 ... $1.25T), CHECKS_SUM_S
  $26.35 BILLION, CHECK_FRAC 0.983, TAX_GAP_S $448 MILLION SHORT · COMPUTED, OVERALL_ROUND_S ≈ 6,000,000% / ≈ 46,000%,
  THOUSAND_DISP ≈ $61 MILLION / ≈ $462,000, THOUSAND_BOB 132, BEAT_S, WORST_S, LADDER_RUNGS ($1 ... $1M, short labels
  $1K / $10K / $100K / $1M), PRICE_MULT_DISP ×115,098 · COMPUTED, DIED_PLATE_S ("1 DEC 2026", "AGED 96"); the bet's
  unit for chapter VI: BET_UNIT $100,000 (UNIT_BET), BET_RACK (6, 4), BET_BOB (22.58, 13.63).
- New items in `items.py` (listed in its docstring, "Added by stage 3"): `Swatches`, `Creel`, `DropGauge`, `Train`,
  `Unwind`, `Gauge`, `TallyCounter`, `RosterBoard` / `NameSlat`, `ScoreCloth`, `LogLadder`, `DatePlate`, and
  `MillBoard.spinup` / `spin_phase` / `spin_u` (a storey that spins up and keeps running; empty by default, so storeys 1-3,
  5, 6 draw exactly as before). `photos.json` recreations R9-R12 (photos list unchanged).
- P03 (4F) and P04 (4D) and P05 (5C) are now used, credited on screen. P04 is captioned "THE NYSE FLOOR · AN EARLIER
  ARCHIVE PHOTO, NOT 2008" (Gotfryd's photo is decades older). P02 is still unused (free for VI or the finale).

### What chapter 4 contains (IV · GOING BIG, lines 46-58; storey 4, travelled LEFT, 4A..4F at x = 27,000 ... 0)

- A (46) 1995 · GEICO: two cloth swatches with pinked edges: ALREADY OWNED (ABOUT HALF, VIA GEICO'S BUYBACKS, BERKSHIRE'S
  HALF, a cobalt edge) and THE OTHER HALF (pale, dashed until) **$2.3 BILLION** lands on "two point three"; on "half" a
  cobalt zig-zag stitch sews the seam; the tag WHOLLY OWNED · 2 JAN 1996 on "Geico"; 1995 and 1996 letters.
- B (47) THE FLOAT, ONE BOBBIN = $1 BILLION: the camera ARRIVES PUSHED IN (zoom 1.15) on 1990's 1.6 bobbins (the end of
  3F's ladder) with the bare bobbins of a 7 x 4 grid at the frame's edge; on "twenty-seven" it pulls back to the loom as
  27.9 bobbins wind and **$27.9** BILLION lands; a cobalt arrow 1990 -> 2000, 27.9 BOBBINS, ×17 IN TEN YEARS · COMPUTED.
- C (48-50) THE BET · 19 DEC 2007 (on "December"): **two EMPTY bobbin creels** (open loop B) side by side: INDEX FUND
  (S&P 500 · ONE FUND, HIS PICK) vs 5 FUNDS-OF-FUNDS (200+ HEDGE FUNDS INSIDE, PICKED BY PROTÉGÉ PARTNERS, lit on
  "Protégé"); 2008-2017 on "ten years"; THE PRIZE **$1,000,000** lands on "million", TO CHARITY on "charity", the tag THE
  RESULT: CHAPTER VI; 2017 letter.
- D (51) 2008: P04 clipped to the cloth; two drop gauges on one scale (0 .. −50%): S&P 500 falls to **−37.0%** on
  "thirty-seven", BERKSHIRE (cobalt) to **−31.8%** past a dashed 1/3 tick ("nearly a third") on "nearly"; the table's
  row, 2025 letter, S&P 500 with dividends.
- E (52-55) 2009 · A RAILROAD: BNSF lands on "BNSF", 3 NOV 2009, THE 77.4% NOT YET OWNED · $100 A SHARE; a plain train of
  11 flatcars (ILLUSTRATION: no livery, no lettering, no locomotive) carrying 44 bare bobbins rolls in from the right on
  "railroad" (the storey's direction); on "forty-four" they wind, 34 cobalt + 10 GREY (the debt), **≈ $44 BILLION**,
  INCL. $10 BILLION OF BNSF DEBT, LARGEST IN BERKSHIRE'S HISTORY (on "biggest"); ONE BOBBIN = $1 BILLION · GREY = DEBT;
  the release page (RECREATION: `Q_BNSF`) highlighted line by line as read; 2025 DIVIDEND TO BERKSHIRE **$4.4 BILLION**
  on "four billion", 5-YEAR AVERAGE $4.1 BILLION · 2025 LETTER.
- F (56-58) 2016-2018: APPLE on "Apple", FROM LATE 2016, P03 (APPLE'S FORMER HQ, PHOTO: CHATANI · CC BY 2.0; no logo
  drawn); 1 BILLION+ SHARES on "billion shares" (BY JULY 2018 · SPLIT-ADJUSTED); 36 bobbins wind and **≈ $36 BILLION**
  (COST AT END-2018 · 2018 LETTER) on "thirty-six"; FLOAT · 2018: a wall of 123 bobbins (14 x 9, the last 3 bare) winds
  and **$123 BILLION** lands on "one hundred" (one scale with Apple's 36); on "old mill" the camera pulls back to the bay
  (zoom 0.52, the floor above the 74 % line) and **storey 4 SPINS UP**: `ctx.board.spinup[row_y(4)] = (W(58, "old mill")
  + 0.15, 0.75, 2.2)` = 289.49 s, full speed (2.2× the normal belt speed) by 290.24 s, just as "machine" is said
  (290.22): the whole storey's shaft (ahead of the camera too), every belt and the floor machines (the gaps beside 4F set
  to a loom and a spinning frame) run, and keep running for the rest of the film; the small notes fade as the camera
  pulls back; the cobalt arrow out LEFT; then scene.py's turn (U4, J5).

### What chapter 5 contains (V · THE SCOREBOARD, lines 59-75; storey 5, travelled RIGHT, 5A..5F at x = 0 ... 27,000)

- A (59-60) APPLE · END-2023: **$174 BILLION** on "one hundred seventy" (MARKET VALUE, END-2023); two bars on one scale
  (COST, END-2018 $36 BILLION grey; VALUE, END-2023 cobalt); **≈ 4.8×** THE COST · COMPUTED on "five times"; right,
  SHARES HELD · SEC 13F FILINGS, ONE BOBBIN = 100 MILLION APPLE SHARES: 10 big bobbins, 9.16 wound (915.6 MILLION · 30 SEP
  2023), **unwind to 3** on "sold" (loose cobalt thread spins off them and drifts away), 300 MILLION · 30 SEP 2024,
  **−67%** OF THE SHARES on "two-thirds" (CHANGE COMPUTED).
- B (61) MARKET VALUE: 28 AUG 2024 on "August"; FIRST US COMPANY OUTSIDE OF TECH (CNBC's own words) on "outside tech"; a
  brass pressure gauge ($0 ... $1.25T, a cobalt mark at $1T) whose needle swings past the mark on "close"; **$1
  TRILLION** on "one trillion", MARKET VALUE AT THE CLOSE, CLASS A CLOSE $696,502.02; a dashed mark at 1B's $1.2 TRILLION
  lights on "market value" (DASHED LINE: $1.2 TRILLION · AS OF 18 DEC 2026); REUTERS AND CNBC · 28 AUG 2024.
- C (62-65) **pays off 1C's open loop**: P05 (THE US TREASURY BUILDING, PHOTO: SUPERMAC1961 · CC BY 2.0); 1C's plate
  INCOME TAX PAID returns (same rows, same type): 1965 **$0** and 2024 **$26.8 BILLION** landing on "twenty-six point
  eight"; FOUR PAYMENTS TO THE IRS · ABOUT 5% OF ALL US CORPORATE TAX; the tag A US RECORD FOR ANY COMPANY on "ever"; the
  mill's tally counter runs on "check" (ONE CHECK = $1 MILLION · EVERY 20 MINUTES, ALL OF 2024 (366 DAYS)) to
  **26,352** while a cobalt bar fills toward THE 2024 BILL's tick and stops short: **= $26.35 BILLION**, **STILL SHORT**
  on "short", $448 MILLION SHORT · COMPUTED; line 65: THE MILL, 1965 lights on "mill" beside a mill icon and the $0 is
  ringed on "dime" (loop A closed: "the mill's $0").
- D (66) THE HANDOVER (plain type): 3 MAY 2025 · THE ANNUAL MEETING, 4 MAY 2025 · THE BOARD VOTES, UNANIMOUSLY, 1 JAN
  2026 · ABEL BECOMES CEO; the mill office's roster board BERKSHIRE HATHAWAY · CEO: the slat WARREN E. BUFFETT · CEO
  UNTIL 31 DEC 2025 (greys back a little on "Abel took") and the slat GREG ABEL · CEO FROM 1 JAN 2026 slides in on "Greg
  Abel"; no photo of Abel (none available); 5 May 2025 release, Reuters 2 Jan 2026.
- E (67-72) **THE SCOREBOARD**, the chapter's hero: BERKSHIRE'S OWN TABLE · 1965-2025, the key (BERKSHIRE cobalt, S&P 500
  ink), 2025 LETTER (GREG ABEL) · 28 FEB 2026; 61 pairs of warp threads (the real yearly rows of `TABLE`, one scale,
  3.9 px per %) laid out pale on arrival and dyed left to right on "sixty-one"; **19.7%** A YEAR · BERKSHIRE on "nineteen
  point seven", **10.5%** A YEAR · S&P 500 on "ten point five"; OVERALL GAIN · 1964-2025 **≈ 6,000,000%** / **≈
  46,000%** on their words with TABLE: 6,099,294% / TABLE: 46,061% small; line 71 swaps that row for $1,000 IN THE TABLE,
  1965-2025: ONE BOBBIN ≈ $462,000 (the index's result): 132 bobbins wind on "sixty-one million" (BERKSHIRE **≈ $61
  MILLION**) vs the index's ONE bobbin on "four hundred" (S&P 500 **≈ $462,000**), ONE SCALE, 132 TO 1 · COMPUTED FROM
  BERKSHIRE'S TABLE; line 72: a selvedge row of 61 cells lights cobalt for every year ahead from "beat", **40 OF 61
  YEARS AHEAD** on "forty", rings on 1974 (**−48.7%**) and 2008 (**−31.8%**) on "almost half".
- F (73-75) ONE CLASS A SHARE on a wooden ladder that is a LOG SCALE ($1 ... $1M, LOG SCALE · EACH RUNG = ×10): **$7.50**
  (DEC 1962 · HIS FIRST BUY) on "seven dollars", a cobalt thread climbs the ladder to **$863,236.63** (CLOSE · AS OF 18
  DEC 2026, 24/7 WALL ST AND STOCKANALYSIS.COM: the dated close; the 24 Dec close is never shown; PRICE_FLOOR_S is not
  typed) on "eight hundred", ×115,098 · COMPUTED; right, 18 SEP 2026 · CHAIRMAN EMERITUS · HOWARD G. BUFFETT, CHAIRMAN
  (plain type, on their words); **line 75 by the care rules**: at L(75) the rest of the loom sinks back softly (Veil 0.30,
  the same device every loom ends with: it lightens, it never darkens), a plain painted plate (off-white, a thin ink line,
  no colour, no flash, no sound, no movement) fades in with plain ink type: **1 DEC 2026** on "first of December",
  **AGED 96** on "ninety-six", BERKSHIRE HATHAWAY RELEASE · 1 DEC 2026; the camera keeps the same slow drift and light
  strength (no push, no slow motion); the sky keeps rising (no key added); no portrait, band or candle. After the line
  (E(75) − 0.05) the cobalt arrow out RIGHT, then scene.py's normal 2.8 s turn (U5 painted, the climb to J6).

### Checked (final code, final timing)

- `out/contact_ch04.jpg`, `out/contact_ch05.jpg` (a still per line + extras: the 4B push-in, the 4F pull-back, the 5A
  unwinding, the 5C counter, the 5E swap), `out/strips_ch04.jpg` / `out/strips_ch05.jpg` (every move: 3->4 turn, A->B ...
  E->F, the 4B pull-back, the 4F pull-back -> U4 -> J5 -> 5A, the 5F -> U5 -> J6 turn), 720p close-ups of 4C, 4F, 5E and
  line 75, the 720p drafts with voice `out/draft_ch04.mp4` (227.0-292.6 s) and `out/draft_ch05.mp4` (290.4-383.2 s) with
  frames at the hit words (`out/draft_ch04_frames.jpg`, `out/draft_ch05_frames.jpg`); consecutive draft frames in the U4
  hold show storey 4's belts, shaft and flywheel moving. `tools/checks.py films/L031_buffett 228 383 0.2`: **0
  findings**. `rule4.py ... 46 75`: line 54 (the release's words, read off their typed page: allowed, as in 1-3) and line
  48 'PICKED BY PROTÉGÉ PARTNERS' (a tokenizer artefact: the checker splits "Protégé" at its accents into "prot g", so
  the 2-word name counts as 3 tokens). `make_beats.py`: 0 warnings. `python3 films/L031_buffett/facts.py`: every assert
  passes.
- Fixed after the passes: 4C's unit note ran across the racks (removed; the unit for VI is in facts / this file), the
  racks' subs touched the racks (moved), "HIS SIDE" / "HIS PICK" doubled (S&P 500 · ONE FUND); 4E's footer ran off its
  page and the dividend note off the loom (shorter, max_w); 4F's photo credit ran into the cost note (shortened); 5A's
  label ran off the loom (shortened); 5C was re-laid out (the counter collided with the photo credit, the source with the
  tag, STILL SHORT with the gap note); 5E's two row-B headers collided (re-laid out: BERKSHIRE ≈ $61 MILLION on the
  right), the chart arrived empty (the threads are now laid out pale and dyed on the word), the scale was raised (3.9 px
  per %), 40 OF 61 no longer shows "??" for 26 s (it appears with line 72); the gauge's callback label read "DASHED: 18 DEC
  2026: ..." (re-worded); CHAIRMAN EMERITUS touched the loom edge (smaller); 4C's tag THE RESULT: CHAPTER VI was still
  wiping in as the camera left (now 0.55 s after "million"). Chapters 1-3 render pixel-identical to before stage 3's
  items.py / facts.py changes (frames 12, 150, 201, 215 s compared at 960x540 against the backups: max difference 0).

### For stage 4, from stage 3

- **The bet's racks (open loop B, 4C -> 6D)**: 4C draws two EMPTY `items.Creel(x, y, 1150, 720, 6, 4, t_in, lit=0.0)` at
  `ctx.st(4, 2)` ± (950, −25) with the names `F.BET_SIDES_S` (INDEX FUND / 5 FUNDS-OF-FUNDS) above (Zilla Slab 130) and the
  subs under them, VS between, THE RESULT: CHAPTER VI tagged. Storey 4 is two floors below VI, so **re-create the same
  pair on 6D** with the same item, size, labels and layout (`Creel` and `F.BET_SIDES_S` / `F.BET_RACK`), then fill them:
  unit `F.UNIT_BET` (ONE BOBBIN = $100,000, `F.BET_UNIT`): optionally place 10 bare bobbins each first ($1M each way:
  `placed=lambda t: 10`), then wind `lit=lambda t: F.BET_BOB[0] * clamp(...)` = 22.58 for the index fund (+125.8%,
  $2.26M) on its word and `F.BET_BOB[1]` = 13.63 for the funds' average (+36.3%, COMPUTED) on its word; 6 x 4 = 24 pegs
  hold 22.58. Empty pegs show faint dashed bobbin outlines (`ghost=True`); `peg_xy(i)` / `bob_size()` give positions.
- **Storey 4 runs for good** from 289.49 s (2.2× belt speed; storey 3 is still since 202.31 s; storeys 1, 2, 5, 6 keep
  stage 1's behaviour: belts stream behind the camera). The finale's whole-mill view will show storey 4 running and
  storey 3 still: that is the story (textiles stopped, the machine runs). If the finale wants every storey running, add
  `ctx.board.spinup[row_y(ch)] = (t, dur, k)` for the others at the lift-off (never storey 3).
- **Sound** (stage 4): (a) line 41 (ch3, 3D): a mechanical wind-down: the working-floor clatter (looms, spindles) and a
  belt slap slowing from 202.31 s (`W(41, "looms") − 0.05`) and gone by about 203.2 s, before "quiet" (the machines coast
  over 0.9 s: `MillBoard.belt_phase`); only the shaft's hum through "quiet". (b) line 58 (4F): the reverse: a belt / shaft
  whir and floor clatter rising from 289.49 s to full speed at 290.24 s (on "machine", 290.22), then a steady, louder
  running hum under the U4 turn that thins as the camera climbs (keep it off the words: "machine" ends 290.68). (c) item
  cues added by stage 3: Swatches "pencil" (the stitch, 233.74), Train "slide" (roll-in, 263.08), LetterPage "pencil"
  (4E highlights), Unwind "slide" (5A, from 302.3), Gauge "ticks" (5B, 307.89), TallyCounter "ticks" (5C, 320.48; better
  a run of counter clicks to 322.41), NameSlat "slide" (5D, 330.34), ScoreCloth "slide" (the weave, 337.83), LogLadder
  "slide" (the climb, 366.93). **Nothing cues at line 75** (DatePlate, Txt, Veil and the arrow are silent by design): no
  score change, no silence cue, no swell; the turn after it is the normal turn with its usual bell / brush sounds.
- **Full render**: the 720p drafts ran 2.1-3.1 frames/s a worker (ch4: 1,968 frames in 317 s; ch5: 2,784 frames in
  363 s; 3 workers each). Storey 4's spin-up and 5E's 132 + 61-pair cloth are the heaviest frames of IV-V. Budget as stage 1-2
  said (about 1.5-2 h at 1080p in two parts).
- **Thumbnail**: unchanged (the hook frame, `thumb_t` = E(3) + 0.3; never a mourning cue, never 5F).
- **Spec / pipeline files**: stage 4 (meta.json needs no change from stage 3: no timing changed; the YouTube chapters at
  46 / 59 / 67 still match what IV-V show).

### Unsure (stage 3)

- P04 (Gotfryd's NYSE floor) is decades older than 2008; it is captioned AN EARLIER ARCHIVE PHOTO, NOT 2008. If the owner
  wants no non-2008 picture at a 2008 line, drop the photo and widen the gauges.
- Wording forced by rule 4: 4E shows LARGEST IN BERKSHIRE'S HISTORY (the release's "largest acquisition in Berkshire
  Hathaway history"), not "BIGGEST DEAL IN ITS HISTORY" (line 53's words); 5B shows FIRST US COMPANY OUTSIDE OF TECH
  (CNBC's words) + $1 TRILLION · MARKET VALUE AT THE CLOSE, not "... OUTSIDE TECH TO CLOSE ABOVE $1 TRILLION" (line
  61's words); 4C shows $1,000,000 · TO CHARITY (not "the winner's charity"); 5A −67% OF THE SHARES (not "ABOUT
  TWO-THIRDS"); 5C THE MILL, 1965 (not "WHEN HE TOOK OVER", line 65's words).
- 5A uses two units on one loom (value as bars in $; shares as bobbins, ONE BOBBIN = 100 MILLION APPLE SHARES), each
  labelled, because "sold two-thirds" is about share counts (13F), not the dollar value.
- 5C's counter rolls through the intermediate counts (a running tally of checks through 2024, as the brief asked); the
  $26.35 BILLION figure itself lands at once when the counter stops. The 1.7 % shortfall is thin on the bar (a dashed
  track end and THE 2024 BILL tick); STILL SHORT and $448 MILLION SHORT · COMPUTED carry it.
- 4E's train is a generic flatcar train (no locomotive, no livery), labelled ILLUSTRATION (THE TRAIN).
- Line 75 sits on 5F (after the share and the succession), not on a loom of its own: a dedicated loom would have to be
  empty but for the date and read like a memorial panel. The plate's second line (AGED 96) stays empty until "ninety-six"
  (about 2 s), by the rule that a figure appears on its word.
- 5F's lower right (the plate's place) is empty cloth through lines 73-74 (about 9 s, a quarter of the loom): kept clear
  on purpose so that line 75 needs no movement and no swap; if it reads as a gap, a quiet laid-out element could go
  there, as long as it leaves before the plate.
- 4B shows 1990 as $1.6 BILLION (3F showed the table's $1,632 MILLION); 2000 as $27.9 BILLION (the table: $27,871M).

## What stages 2-4 must know

- Keys: first `L(first) + 0.45 .. 0.55`, last `E(last) − 0.15` (a loom whose hit is the line's LAST word may hold to
  `E(last) + 0.3` when the next loom is in the same chapter: 1C does); arrive on a loom about 0.45 s after its first line
  starts; the glide between two looms is 5,400 px (about 1.0-1.3 s; the windows, belts and machines slide past and the
  shaft starts running); holds drift zoom × 1.0 -> 1.02 and 4-14 px, the light (`light=`) walking to each line's hero,
  `strength` 0.24-0.30. Push-ins on a page: zoom 1.2-1.3, aimed so every text is wholly in or out (re-run checks.py).
- **Storeys go UP** (y = −(ch − 1) × 2700). **Even chapters travel LEFT** (loom A at x = 27,000, the arrow out points
  left); odd ones right. The J sign sits 5,400 px from loom A: loom A is not in the J hold, so it may be laid out at
  `L(first) − 0.6`.
- **No loom may arrive half-empty**: ch1 lays every loom out on arrival (faint `LitTxt`, bare bobbins, pale tapes,
  `Land(spin_from=...)` ? figures) and lights things on their words.
- Lines are quick (Chatterbox reads about 3.4 words a second): most looms have 7-16 s.
- **One scale per comparison; the bobbins are the unit; say the unit on every loom that counts with bobbins.** Facts
  land at once (`add(ctx.Land(...))`), never roll. **Cobalt = money at work / the key figure; nothing else is coloured.**
- **The sky (`ctx.sky_keys`)**: stage 1's plan in scene.py (night 0.02-0.06 through I -> first grey 0.12 on
  W(27, "float") -> 0.30 by the end of II -> 0.52 by the end of III (dawn) -> 0.74 by the end of IV (sunrise) -> 0.92
  by the end of V -> 1.0 at the end). Chapters may add keys inside their own time (rising only). **No change at line
  75.**
- Callbacks set up in ch1: **1C's open loop INCOME TAX PAID · 1965 $0 · 2024 $ ? BILLION · ANSWERED IN CHAPTER V** ->
  5C (the plate returns with $26.8 BILLION, a US record for any company, 26,352 $1M checks still short, 1965 $0);
  **1C's six chapter tapes** -> each chapter's J sign (same titles: `facts.CHAPTERS`); **1A's 12.5¢** -> the finale
  (line 92 "It began with a quarrel over 12.5 cents."); **1E/1F's bobbins** -> the unit of II-VI (`UNIT_BILLION`: the
  float, BNSF, Apple, the tax); **1D's mill icons** -> 3D (1985: the textile business closed: the looms go still);
  **1B's $1.2 TRILLION (AS OF 18 DEC 2026)** -> 5B / 5F (the $1T close of Aug 2024, the share price).
- **Care rules** (top of this file) at line 75 and everywhere: no cue, plain type, past tense.
- Sizes that read in 16:9 (world px at the loom zoom 0.899; Oswald caps 0.81 em, Zilla Slab 0.65, Special Elite
  ~0.66): headers 96-104; labels 96-150; hero figures 190-560; notes 72-84 (72 is the floor); typed page lines 72-86,
  page headers / footers 70-72; tapes 170 high with 92 type; bobbins 64-78 wide; rings 10-16; arrows 14-20.
- Photos: `engine.Print(border=0.03, pin=False, sfx=False)` + `Clips` (two brass clips) on the cloth, a short credit
  under or beside it (the floor size, two or three lines if long). No logo drawn; companies in plain type. Recreations
  go in `photos.json` `recreations` (stage 2: the 2024 / 2021 letter pages, the NICO contract (grey rows only), the float
  illustration; stage 3: the bet racks, the release page, the scoreboard bars (real data from TABLE); stage 4: the
  2013 / 2017 / 1996 / 1986 pages).
- The MillBoard is drawn LIVE close up and from one cached image far away; the window skies and the running shaft are
  drawn live at every zoom. `lit_s` follows the camera.
- Sound (stage 4): items cue their own sounds (`PaintMark` / `Flash` stamp = the sign painted, `NumeralLit` pop,
  `ClothTag` pop, `LetterPage` pencil for highlights, `Ping` pop). Good fits for this world: the line shaft's low hum and
  the slap of a leather belt under glides (rising through the film as the mill wakes), a loom's shuttle clack for hits,
  a brush stroke for the signs, a mill bell's single strike for a turn (NOT at line 75), the creak of a stair on the
  climbs; guard them off the words (L029's word guard). No sentimental cue anywhere near line 75.
- The end screen: `meta.json` `end_screen` {start 464.427, end 480.427, after line 91}; the placeholder finale already
  parks the whole mill 6-54 % across, above the captions (the right 40 % is the morning sky).
- `meta.json` description: 3,588 bytes as `build_body` builds it with all 5 photos and 11 chapters (limit 5,000).
- Render speed: the 720p draft of 0-100.5 s (3,015 frames) with 3 workers took 358 s (2.8-3.8 frames/s a worker; 1F's 100 bobbins are the slowest); at 1080p expect about 2.2x
  the pixels: budget roughly 1.5-2 h for the full render (14,400 frames) in two sequential parts. Probe sheets of 21
  stills take about 20-40 s.
- Disk: about 12 GB free on 28 Dec 2026; keep at least 8 GB free before a render.

## Unsure (stage 1)

- The look: a brick textile mill with looms as stations is new for the channel and fits the story (the dying mill that
  became the machine); structurally it shares the "rows of stations + a path + signs at the row ends" scaffold with
  L025-L030. The stations are cloth panels: L026 used cream muslin blocks in a quilt seen from above; here the cloth is
  framed upright in cast-iron looms in a brick mill, so I judged it distinct, but the owner may want to look (frame 0).
- P01: the portrait's year is not certain (its Flickr title names a visit by Fisher College of Business students); the
  film claims no year for it and places it beside the CNBC 2010 quote only as "his verdict, decades later".
- The narrator reads three quotes that are also shown on their typed pages (lines 14, 15, 19): allowed by the skill
  (a phrase shown on a real document while it is read); rule4.py lists them. If the owner reads "show a phrase one way"
  strictly, the pages could show only grey rows around a shorter excerpt.
- Line 2 speaks the prices in the eighths of the day ("eleven and a half", "eleven and three-eighths") while the
  captions show $11.50 / $11.375: correct, but a viewer may notice the difference.
- 1F says 25%+ (the letter: "more than 25%"): the ring shows exactly a quarter, labelled 25%+.
- Word count 1,349 (the brief: about 1,250-1,450); length 8:00.4 (target 7-9 min).
- `pillar` "markets" (the brief allowed markets or business).
- The three re-worded lines were spliced in (see Voice), not re-voiced as whole takes.

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I The cigar butt | `chapters/ch01.py` | 1-20 | 0.40 | 96.08 | 95.7 s | 291 | storey 1 (y 0), right | BUILT (stage 1) |
| 2 II The engine | `chapters/ch02.py` | 21-33 | 98.88 | 158.08 | 59.2 s | 172 | storey 2 (y -2,700), left | BUILT (stage 2) |
| 3 III The first buys | `chapters/ch03.py` | 34-45 | 160.88 | 227.51 | 66.6 s | 191 | storey 3 (y -5,400), right | BUILT (stage 2) |
| 4 IV Going big | `chapters/ch04.py` | 46-58 | 230.31 | 290.68 | 60.4 s | 186 | storey 4 (y -8,100), left | BUILT (stage 3) |
| 5 V The scoreboard | `chapters/ch05.py` | 59-75 | 293.48 | 379.56 | 86.1 s | 253 | storey 5 (y -10,800), right | BUILT (stage 3) |
| 6 VI What you can copy | `chapters/ch06.py` | 76-91 | 382.36 | 461.23 | 78.9 s | 231 | storey 6 (y -13,500), left | placeholder (stage 4) |
| Finale | `chapters/finale.py` | 92-93 | 464.83 | 471.72 | 6.9 s + 8.71 s tail (end 480.43) | 25 | U6, then the lift-off to the whole mill | placeholder (stage 4) |
words 1349 total 480.427 end screen 464.427 480.427

Pauses between chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`. **End screen**: the last 16 s
are 464.427-480.427 (`meta.json` `end_screen`), from `L(92) − 0.4`; line 91 ends at 461.23 and its 3.6 s gap is the lift-off.
Stage loads: stage 2 = chapters II-III (lines 21-45, 363 words, 125.8 s of lines), stage 3 = IV-V (lines 46-75, 438 words,
147.2 s), stage 4 = VI (lines 76-91, 231 words, 78.9 s) + the finale (25 words) plus sound, render, thumbnail and pipeline files.

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six looms over a TO BUILD line), so the film always builds. Copy the
shape of `chapters/ch01.py` (one block per loom, A ... F, each ending with its camera keys). `ctx.Land(...)` RETURNS a
Num; wrap it in `add(...)` (ch01 defines a local `Land` that adds).

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) − 0.3, E(last) + 0.4]`. Items may appear up to
   0.8 s before `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there** (the
   payoff brushed onto the U sign at `E + 0.30`, held `E + 0.55 .. E + 1.10`, the climb, the J sign held `L − 0.45 ..
   L − 0.10`, its numeral repainted cobalt at `L − 0.30`). First key at `L(first) + 0.45 .. 0.55`, last key at
   `E(last) − 0.15` (a loom whose hit is the line's last word may hold to `E(last) + 0.3` when the next loom is in the
   same chapter: 1C does). Chapter 6 ends on its last loom at `E(91) − 0.15`; the finale owns everything after.
2. **Own looms only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1780`, `y ± 780`
   of a loom's centre (type at least 7 % below the frame top, everything else 5 % inside, nothing readable below the
   74 % line = about `y + 840` at the loom zoom 0.899). Do not draw on the signs (scene.py owns them). End the chapter
   with a cobalt `Arrow` out of loom F along `ctx.along(n)`. Looms are upright: never rotate a whole loom.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when `facts.py` asserts it: add the assert in a NEW block at the END of facts.py, never inside the
   verbatim MODEL BLOCK or stage 1's FILM BLOCK). **A fact lands at once: `add(ctx.Land(x, y, size, value, t,
   fmt=lambda v: F.SOME_S, spin_from=...))`** or is static / `LitTxt`; never a rolling number. Bobbin windings are
   pictures of the unit. A dim `LitTxt` is readable: a label that CARRIES A FIGURE must not be laid out before its word
   (use `Land(..., spin_from=t_lay)`, which shows "?" until the word).
4. **Honesty labels and care rules** above. Recreations go in `photos.json` `recreations` (add R3, R4 ... for yours).
5. **Show a phrase one way**: never type on screen, word for word, 3+ consecutive words the narrator says. Check with
   `scratchpad/L031/tools/rule4.py PROJECT first last` and `make_beats.py` (typed).
6. **One accent: COBALT** (`COBALT` fills / rings / arrows / tags / thread; `COBALT_DEEP` as type on cloth and paper;
   `COBALT_LT` for light on brick) = money at work / the key figure. `INK` for type on the cloth, `MUTE` for notes,
   `DIMTXT` for unlit labels; cream on brick. No red, no green.
7. **No loom may arrive half-empty**; no empty slot that reads as a missing image. Lay a loom out on arrival (faint
   `LitTxt`, bare bobbins, `?` figures) and light things on their words.
8. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New
   reusable items go in `items.py` (add a line to its docstring). Sky keys: append to `ctx.sky_keys` inside your own
   time, rising only.

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`; a case-insensitive SUBSTRING of the SPOKEN text: "nineteen", "Geico", "S and P", "BNSF") |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once (returns the Num: add it) |
| `ctx.st(ch, k)` | centre of loom k (0..5) in visiting order; `ctx.ulabel(ch)` its U sign, `ctx.jlabel(ch)` its J sign, `ctx.along(ch)` the route's direction ((1, 0) odd, (-1, 0) even), `ctx.row_y(ch)`, `ctx.shaft_y(ch)` |
| `ctx.frame(t, x, y, w=3600, h=1600, zoom=None, rot=0, strength=0.3, radius=None, light=None)` | camera + light key that frames a block in the safe box; returns the zoom; `ctx.fit(w, h)` = 0.899 for a loom |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down (push-ins) |
| `ctx.head(text, x, y, t, size=104)`, `ctx.note(text, x, y, t, size=78)` | loom header (MUTE, tracked) and source line (72-78 is the floor) |
| `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.ACCENT` (COBALT), `ctx.ACCENT_DEEP`, `ctx.GHOST`, `ctx.DIMTXT`, `ctx.CREAM` | colours (more in items.py) |
| `ctx.F` | `facts.py` |
| `ctx.board`, `ctx.sky_keys`, `ctx.band`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.BLD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.MillBoard`; `Veil(ctx.board, x0, y0, x1, y1, t, strength=)` sinks an old cluster back; `board.lit_s(t)`, `board.sky(t)`), the sky keys (append (t, s), rising), the caption mask, the payoffs (`items.PaintMark`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(91) + 0.1`) |

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L031_buffett/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L031_buffett/probe_ch.py 2 --extra 101.5,104    # add in-between moments
python3 films/L031_buffett/probe_ch.py 0 --times 95.2,96.0 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L031_buffett/probe_ch.py 7                      # the finale (lines 92-93 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L031_buffett --t0 95 --t1 220 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
```
Scratch tools (stage 1; they may be gone with the machine): `/tmp/claude-0/s/304593061043/scratchpad/L031/tools/`:
`checks.py PROJECT T0 T1 [step] [maxspeed]` (every text at the camera's holds: EDGE 5 % / 7 %, LOW under 74 %, SMALL
under 20 px caps at 1080p (per font: Oswald 0.81, Zilla Slab 0.65, Special Elite 0.66), OVER overlaps; it sees kit
Txt / LitTxt / Num and every item with `texts_for_check`: LetterPage, ClothTag, PaintMark), `rule4.py PROJECT first
last`, `strips.py PROJECT OUT t0:t1[:n] ...`, `stills.py PROJECT OUTPREFIX t,t,... [size]`, `frames.py VIDEO OUT
t,t,... [cols] [labels]`, `medium_check.py PROJECT [ids]` (Whisper medium.en, beam 5), `make_meta31.py` (writes
meta.json from facts.py and measures the description as `pipeline/upload.py` builds it), `heroes31.py` (hero / typed),
`chtable31.py` (the chapter table), `set_tail31.py` (the tail for an exact 16 s end screen), `make_est31.py` (a scratch
copy with an estimated timing). `scratchpad/L031/make_script.py` wrote script.json's text / spoken / gap (do NOT re-run
it: the voice is frozen).

## Known quirks and traps

- `cond` = Oswald SemiBold (caps 0.81 em: tall; it HAS ¢ ₹ ≈ − – · ×, NO → or ✓: `items.Arrow`, `items.Check`);
  `slab` = Zilla Slab Bold (caps 0.65 em); `mono` = Special Elite (typed pages). The engine resolves custom roles from
  `fonts/<role>.ttf`.
- The board (`MillBoard`) is drawn LIVE close up (culled to the view) and from one cached image far away (zoom under
  about 0.38 at 1080p); the window skies and the running shaft are drawn live at every zoom. `lit_s` follows the camera:
  keep pull-backs centred on the chapter's own storey.
- `LetterPage(lines=..., at=row, rows=n)`: typed lines start at row `at`; other rows are grey bars. A one-line SLIP:
  `rows=1, at=0, lead=1.0` and `slip.row_y = lambda i, _s=slip: 22.0` (see 1E / 1F). `hi=[(line, t)]` sweeps a pale
  cobalt highlight. `line_xy(i)` gives the world point of typed line i (for strikes, rings).
- `Bobbins(..., lit=lambda t, t0_=...: ...)`: bind loop variables (a lambda reading a reused name like `t_lay` sees the
  LAST value when called). `order='up'` winds from the bottom row.
- Kit `Txt` takes no `sfx=`. `kit.Tag(text, x, y, size, t_in, rgb=COBALT, text_rgb=...)`: (x, y) = TOP centre (ch01's
  `tag()` helper places it by its top-left).
- facts.py: later blocks never redefine a MODEL BLOCK name; formatters are `usd`, `usd_b`, `usd_m`, `pct`.
- Openverse and the Wikimedia Commons API answered 429 all through stage 1: no new photos.

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the
      voice (built, checked with small.en and medium.en, FROZEN), meta.json (description measured), photos.json + assets
      (5 reused photos), credits.md (draft), LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py), chapter 1 built,
      probed, checked, stripped, 720p draft with its contact sheet and strips (28 Dec 2026).
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`,
      `audio/voice_check*.json` and `fonts/` with the film (the owner's job: this stage does not commit or push).
- [x] Stage 2 (28 Dec 2026): line 73 re-worded and re-voiced alone (both checks exact), timings / meta / tail updated;
      chapters 2 and 3 (`chapters/ch02.py`, `ch03.py`), hero / typed of lines 21-45, the stage-2 facts block, new items,
      recreations R3-R8, turns 1->2, 2->3, 3->4 stripped, contact sheets, 720p drafts with frames, STATE.md.
- [x] Stage 3 (28 Dec 2026): chapters 4 and 5 (`ch04.py`, `ch05.py`): the bet racks (open loop B), BNSF and Apple in
      bobbins, 1C's tax plate paying off (5C), the scoreboard from `TABLE`, the share-price ladder, line 75 by the care
      rules; the stage-3 facts block, new items, recreations R9-R12, hero / typed of lines 46-75, turns 3->4, 4->5, 5->6
      stripped, contact sheets, 720p drafts with frames, STATE.md.
- [ ] Stage 4: chapter 6 (the bet's result paying off 4C; his will; the habits; the disclaimer), `chapters/finale.py`
      (end screen: the mill 6-54 % across, the right 40 % free), continuity, sound (no cue at line 75), full 1080p
      render and review, captions, thumbnail (the hook frame, never a mourning cue), `credits.md`, pipeline files.
