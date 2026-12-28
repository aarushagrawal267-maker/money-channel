# L031_buffett: build state (read this first, then LAYOUT.md)

Long cinematic film, 1920x1080, **8:01.2 (481.181 s)**, 93 lines, 1,348 spoken words, 6 takes. "Warren Buffett's 'Dumbest'
Stock Is Now Worth $1.2 Trillion". Airs **Fri 15 Jan 2027, 23:30 IST**. A NEW topic (planned as L011_buffett, never made),
pillar `markets`, currency USD, global audience first. Facts ONLY from the verified research of 28 Dec 2026
(`pipeline/specs/L031_buffett_research.py`, `pipeline/specs/L031_buffett_sources.md`): no new research. Related films
(their looks are NOT reused; the long film goes deeper): `082_buffett_after_50` (Short: most of his fortune came after
52; not repeated here), `150_buffett_coke_dividend` (Short: Coca-Cola appears here only as a one-line callback, line 44),
`L022_compounding` (snowfield look). Built in 4 stages by separate agents.

**STATE: STAGE 1 DONE (28 Dec 2026).** Facts, script, the voice (built, checked, FROZEN), meta.json, photos, LAYOUT.md,
the scaffold and chapter 1 are done; chapters 2-6 and the finale are placeholders (the film builds and probes end to
end). Nothing is uploaded, scheduled, committed or pushed.
Still to do by the owner: commit the voice (`audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`,
`audio/words.json`, `audio/voice_check*.json`) and `fonts/` (Chatterbox is not deterministic across machines), with the
stage-1 files.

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
  above $860,000; Chairman Emeritus Sep 2026, Howard chairman; **"Warren Buffett died on 1 December 2026. He was 96."**)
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
  **8.705 s** (`meta.json`; set by `tools/set_tail31.py` so the end screen is exactly the last 16.0 s from `L(92) − 0.4`
  = 465.181 s), one take per chapter (each line voiced on its own, seed 1000 x id + attempt, joined with 0.65 s pauses,
  `tools/chatterbox_film.py`), chapter pauses **2.8 s** (`gap_after` of lines 20, 33, 45, 58, 75), line 91's
  `gap_after` **3.6 s** (the finale's lift-off), breathing gaps 0.6-1.1 s. Total **481.18 s (8:01.2)**, 1,348 spoken
  words.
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
  and the bet's result (82) (0:00, 0:42, 1:00, 1:38, 2:40, 3:24, 3:50, 4:53, 5:35, 6:23, 6:52; the shortest is 18 s);
  `end_screen` {start 465.181, end 481.181, after line 91}. Generator: `tools/make_meta31.py` (re-run after any timing
  change: it also measures the description).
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
- The end screen: `meta.json` `end_screen` {start 465.181, end 481.181, after line 91}; the placeholder finale already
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
- Word count 1,348 (the brief: about 1,250-1,450); length 8:01 (target 7-9 min).
- `pillar` "markets" (the brief allowed markets or business).
- The three re-worded lines were spliced in (see Voice), not re-voiced as whole takes.

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I The cigar butt | `chapters/ch01.py` | 1-20 | 0.40 | 96.08 | 95.7 s | 291 | storey 1 (y 0), right | BUILT (stage 1) |
| 2 II The engine | `chapters/ch02.py` | 21-33 | 98.88 | 158.08 | 59.2 s | 172 | storey 2 (y -2,700), left | placeholder (stage 2) |
| 3 III The first buys | `chapters/ch03.py` | 34-45 | 160.88 | 227.51 | 66.6 s | 191 | storey 3 (y -5,400), right | placeholder (stage 2) |
| 4 IV The big buys | `chapters/ch04.py` | 46-58 | 230.31 | 290.68 | 60.4 s | 186 | storey 4 (y -8,100), left | placeholder (stage 3) |
| 5 V The scoreboard | `chapters/ch05.py` | 59-75 | 293.48 | 380.32 | 86.8 s | 252 | storey 5 (y -10,800), right | placeholder (stage 3) |
| 6 VI What you can copy | `chapters/ch06.py` | 76-91 | 383.12 | 461.98 | 78.9 s | 231 | storey 6 (y -13,500), left | placeholder (stage 4) |
| Finale | `chapters/finale.py` | 92-93 | 465.58 | 472.48 | 6.9 s + 8.70 s tail (end 481.18) | 25 | U6, then the lift-off to the whole mill | placeholder (stage 4) |

words 1348 total 481.181 end screen 465.181 481.181
Pauses between chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`. **End screen**: the last 16 s
are 465.181-481.181 (`meta.json` `end_screen`), from `L(92) − 0.4`; line 91 ends at 461.98 and its 3.6 s gap is the lift-off.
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
- [ ] Stage 2: chapters 2 and 3 (`chapters/ch02.py`, `ch03.py`); hero / typed of lines 21-45; recreations; turns 1->2,
      2->3, 3->4 stripped; 720p drafts; STATE.md.
- [ ] Stage 3: chapters 4 and 5 (`ch04.py`, `ch05.py`): the bet racks (open loop B), BNSF and Apple in bobbins, 1C's tax
      plate paying off (5C), the scoreboard from `TABLE`, the share-price ladder, line 75 by the care rules; STATE.md.
- [ ] Stage 4: chapter 6 (the bet's result paying off 4C; his will; the habits; the disclaimer), `chapters/finale.py`
      (end screen: the mill 6-54 % across, the right 40 % free), continuity, sound (no cue at line 75), full 1080p
      render and review, captions, thumbnail (the hook frame, never a mourning cue), `credits.md`, pipeline files.
