# L028_nike: build state (read this first, then LAYOUT.md)

Long cinematic film, 1920x1080, **8:01.7 (481.70 s)**, 93 lines, 1,387 spoken words, 6 takes. "How Phil Knight Built Nike, and
Nearly Ran Out of Cash". Airs Fri 8 Jan 2027, 23:30 IST (a Short on the $50 loan from Knight's father, `films/104_phil_knight/`,
aired 25 Dec: the loan is not in the old research and is NOT mentioned; its cinder-track look is not reused). Remake of the
deleted long video `L015_nike` (owner order: OLD RESEARCH ONLY; no new research). Built in 4 stages by separate agents.
**STATE: STAGE 1 DONE (25 Dec 2026).** Facts, script, the voice (**FINAL, frozen**), metadata, photos, layout, the scaffold
and chapter 1 are built; chapters 2-6 and the finale are placeholders (the film builds and probes end to end). Nothing is
uploaded, scheduled, committed or pushed.
Still to do by the owner: commit the voice (`audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`,
`audio/words.json`, `audio/overrides.json`, `audio/voice_check*.json`) and `fonts/` (Chatterbox is not deterministic across machines).

Models for structure: `films/L027_mcdonalds/`, `films/L026_rent_vs_buy/`, `films/L025_credit_cards_business/` (the same 4-stage
plan, the same `ctx` pattern, turns and end-screen method). This film must NOT look like them: it is **THE PATTERN BENCH: a
shoemaker's pattern-cutting bench seen from straight above under one warm lamp: a dark walnut bench top and ONE big
vegetable-tanned HIDE on it (its natural lobed outline), the tools of the trade between the work (beech lasts, an awl, a
round knife, a spool of blue waxed thread, a pricking iron, brass tacks, leather offcuts, rubber sole sheets, a hammer, a
rotary punch); the stations are manila PATTERN CARDS laid on the hide, one ROW of six per chapter (odd rows left -> right,
even rows right -> left); the path is ONE SEAM under every row, pricked into the hide and STITCHED IN BLUE WAXED THREAD
behind the camera, a steel harness needle leading; dark leather chapter TAGS at the row ends, payoffs stamped by a brass
die in cream foil; ONE accent, BLUE (Blue Ribbon blue: cash, the key figure)**. The unit: **ONE STUD of a rubber sole
sheet** (Bowerman's waffle idea, drawn generic) = **$1,000 / $1 MILLION / $1 BILLION**, always stated on the card; the
materials code the money: **BLACK RUBBER = sales, BLUE = cash / the key figure, GUM RUBBER = owed / tied up / borrowed, a
PUNCHED HOLE = cash that is not there, PENCIL = laid out**. See LAYOUT.md.

## Done (stage 1, 25 Dec 2026)

- `facts.py`: a header (the remake statement, the HONESTY NOTES, the old spec's docstring verbatim: every source comment
  [K26] [K24] [K17] [NHS] [NSW] [NMS] [PAT] [IDCH] [AP81] [KGW] [SD] [CPX] [FOOL] [CNBC] and its "Left out" note), then
  **lines 50-113 of `pipeline/specs/L015_nike.py` copied VERBATIM between the two `====` markers: THE MODEL BLOCK**
  (imports, constants, derived values, the illustrative cash example, every assert, the summary print; checked with
  `diff`); then its LOOPS (a record of the old chapter endings), SOURCES and DESCRIPTION, verbatim (its scene-list asserts
  are not applicable and are named as such); below them the film-only stage-1 block (all asserted): `B()` / `M()` /
  `USD()` / `PCT()` / `N()` formatters; the unit (`STUD_K` / `STUD_M` / `STUD_B`, `UNIT_K/M/B` = ONE STUD = $1,000 / $1
  MILLION / $1 BILLION, `studs()`, `REV26_STUDS` 46.398, `SALES64_STUDS` 8, `SALES65_STUDS` 20, `STAKE_STUDS` 0.5,
  `EARLY_STUDS` 1.96 / 5 / 14 / 28.7, `FY81_STUDS` 457.7, `SPECK` (1964's $8,000 = 1/5.8 millionth of fiscal 2026));
  dated source labels (`SRC_K26` ... `SRC_CNBC`, `RECREATION`, `NO_INFL`, `FY_NOTE`, `EXAMPLE_NOTE`, `NOT_ADVICE`,
  `MODERN_REISSUE`); every on-screen string of ch1 (`REV26_S` $46.4B, `HOOK_BIG`, `HOOK_KICK`, `SWOOSH_S` $35,
  `SALES64_S` / `SALES65_S`, `PAIRS64_S`, `PER_PAIR_S` ≈ $6 A PAIR ($6.15), `X65_S` ×2.5, `STAKE_S` $500, `HANDSHAKE_S`,
  `CAGR_S` ≈ +83% A YEAR, `S72_S` $2.0M, `S81_S` $457.7M, `OFFER_S` 51%); ch2-6: the voice's figures, asserted now so later
  stages only lay them out (`FIRST_SHOE_S` $16.95, `SETTLE_S` ≈ $400,000, `S74_S` / `S76_S` / `S77_S`, the example `EX` /
  `EX_S` / `EX_STUDS` (10 out, 15 back, +5, 20 needed, 5 short), `IPO_S`, `IPO_SHARES_S`, `X77_81_S` ×16, `NI77_S` / `NI81_S`,
  `PROFIT84_S`, `QLOSS84_S`, `LAYOFFS_S`, `DIRECT_S` 28/44/39%, `WHOLE26_S` / `DIRECT26_S`, `NET_S`, `PROFIT_DROP_S` −45%,
  `REV_S`, `JORDAN_S` $7.0B / `JORDAN_SHARE_S` 15%, `SWOOSH_LLC_S` ≈ 79%, `BOARD_S` 3/4, `INV_S` + `AR_S` = `TIED_S` $13.4B,
  `YEARS_S` 55 YEARS, "more than sixty years"); `CHAPTERS` (the J tags), `PAYOFF` (the U tags), `DISCLAIMER`. `python3
  films/L028_nike/facts.py` re-runs every assert (all pass; it prints the old spec's summary line).
- `script.json`: 93 lines in 6 takes (= the 6 chapters; lines 92-93 are the finale, inside take 6), `text` / `spoken` /
  `hero` / `typed` / `gap_after`, and 25 `fact_notes` (the remake statement, the old spec's title and its source comments
  verbatim, the honesty notes, the arithmetic, the dating, the quotes, what changed from the old video incl. the three
  re-wordings, the pronunciation tests). Lint: 0 warnings; `beats.md` is timed (8:01.7). Generated by
  `scratchpad/L028/make_script.py` + `notes.json` + `gaps.py` (scratch; do NOT regenerate text: the voice is frozen);
  hero / typed of lines 1-18 rewritten to what chapter 1 builds by `scratchpad/L028/tools/heroes_s1.py` (it asserts text /
  spoken / gap_after unchanged); lines 19-93 carry stage 1's plan (LAYOUT.md).
  Story (only forward after the hook): the hook (last year Nike sold about $46 billion; it started with one man selling
  Japanese running shoes from his car trunk; the $35 logo invoice; YET for years it kept running short of cash, not
  because sales fell: they nearly doubled every year; its only supplier turned on it, even its bank gave up on it, Knight
  writes; how does a business grow that fast and still nearly go broke? a trap that can catch your money too) · I THE
  SHOE DOG 1962-65 (the Stanford question; Onitsuka Tiger rights for the western US; Blue Ribbon Sports named; Bowerman;
  the handshake Jan 25, 1964, $500 each; the trunk of the Plymouth Valiant (in his telling); 1964: 1,300 pairs, $8,000,
  about $6 a pair; 1965: $20,000, 2.5x; a side business, Knight's day job incl. teaching accounting at Portland State;
  every shoe from one supplier -> "That was about to become a problem.") · II THE BREAKUP, AND A $35 LOGO 1971 (the 51%
  offer, per the lawsuit's records; his own factories; Nissho Iwai starts financing the orders (planted for IV); the logo
  from Carolyn Davidson; her invoice $35; "Well, I don't love it, but it will grow on me" as Nike tells it; named after the
  Greek goddess; the first shoe with the logo: a soccer boot made in Mexico, $16.95; loop: "That idea started in a
  kitchen.") · III THE WAFFLE IRON 1971-75 (Bowerman tinkering in Eugene; the urethane in the waffle iron, 1971; glued shut,
  the wedding present; a sole of square studs; the Moon Shoe at the 1972 Olympic trials; that year about $2M; the patent
  filed that August, granted Feb 1974; that same year the breakup ended in court, the judge sided with Knight; about
  $400,000 reported; sales that year about $5M; 1975 the Waffle Trainer, "first blockbuster"; loop: "So why did Knight
  keep running out of money?") · IV GROWING BROKE (the trap: factories paid months before stores pay; the illustrative
  $10 / $15 example: 1,000 pairs, $10,000 out, $15,000 back, $5,000 profit; next year 2,000 pairs, $20,000 needed, $15,000
  on hand: profitable and $5,000 short; Knight describes the squeeze in Shoe Dog; borrowing; in his telling the bank dropped
  the company in 1975 and Nissho Iwai paid it off; sales $14M (1976), $28.7M (1977); borrowing kept it alive, the lasting
  fix is different: "You sell a piece of it.") · V GOING PUBLIC, AND THE JORDAN BET (Dec 2, 1980, two million shares;
  money from shares is never paid back; two classes of stock; fiscal 1981 $457.7M, about 16x four years earlier; profit
  $1.5M -> $25.9M; passed Adidas; 1983 the ring and shares, reported; fiscal 1984 profit −30%, a $2.2M quarterly loss, 400
  layoffs; the bet on a rookie, Oct 1984; the Air Jordan on sale Apr 1985; the "banned" ad vs the Air Ship; loop: "why is
  it reversing one of its biggest bets?") · VI NIKE TODAY, AND THREE LESSONS (2017's direct push; 28% -> 44% -> 39%; back to
  full price and wholesale, +6% vs −6%; fiscal 2026 revenue $46.4B, profit $3.1B, −45% in two years; Jordan Brand $7B, 15%;
  Knight chairman emeritus, his company ≈ 79% of Class A, which elects three-quarters of the board; three lessons: growth
  eats cash ($13.4B tied up today; plan the cash before the growth), a brand is earned ($35, 55 years), never one source;
  hindsight: luck, patient lenders, a team) · FINALE (lines 92-93, the hook's question answered: "It pays for tomorrow's
  shoes before today's are paid for. Plan for that gap, and growth stops being a trap.").
  The growth-trap SPINE: teased in lines 4-7 (on screen: THE GROWTH TRAP · CHAPTER IV), set up in III's loop, paid off in IV
  (the cash gap), echoed in V (shares are never paid back), lesson one (VI) and the finale.
  Cut from the old video: the "Chapter n." lines, every "we / our", the subscribe line, the old promise line ("Using
  Nike's own filings ... we'll follow ..."). Moved so time only runs forward: the lawsuit's end into III (in 1974), the
  1983 gift into V, Nissho Iwai's financing into II (1971), the 1976-77 sales after the 1975 bank episode, the 2017-2024
  swing before the fiscal-2026 figures. Merged: the old chapters 6 (Nike today) and 7 (three lessons) into VI. Added from
  the old spec's own constants only: profit $1.5M -> $25.9M (AP81). The $50 loan from Knight's father is NOT in the old
  research and is not mentioned.
- Voice: **Chatterbox** (`films/_kit/voice.json`), lead 0.4 s, tail **6.905 s** (`meta.json`; it makes the end screen exactly
  the last 16.0 s from `L(92) − 0.4` = 465.699 s), one take per chapter, chapter pauses **2.8 s** (`gap_after` of lines 18,
  29, 41, 54, 69: the turn), line 91's `gap_after` **3.6 s** (the finale's lift-off), breathing gaps 0.65-1.0 s on every
  other line (`scratchpad/L028/gaps.py`: the first build ran 7:41 with 0.45 s between lines; the gaps are assembly only).
  `audio/takes/*.wav` (COMMIT them: Chatterbox is not deterministic across machines; a line's seed is 1000 x id),
  `audio/narration.m4a`, `audio/timing.json`, `audio/words.json` (measured word times, newer than timing.json),
  `audio/overrides.json` (two forced cuts in take 6: line 81 at 60.68 s and line 82 at 63.62 s into the take: the split had
  cut "Lesson one: growth eats cash" at its colon), `audio/voice_check.json` (all 93 lines, small.en: 60 from the first
  build, takes 1 and 5 from the re-voice, merged) and `audio/voice_check_medium.json` (Whisper **medium.en, beam 5**: lines
  1-18 and every line under 0.97 that was not number formatting, plus the re-voiced lines 6 and 67). Speech 395.8 s +
  pauses, lead and tail; total **481.70 s (8:01.7)**.
  Pronunciation test before the build (Chatterbox + small.en and medium.en, `scratchpad/L028/tools/name_test.py`; log
  `scratchpad/L028/name_test.log`, clips in `scratchpad/L028/names/`): "Nike" (both models wrote Nike; spectrograms of
  the word in three clips, `scratchpad/L028/nike2.png` via `tools/spec2.py`, show the k burst followed by a voiced /i/ with
  F2 near 2.5 kHz in all three, also when spelled plainly "Nike": it is heard NY-kee, not "nyke"; the old spec's "Nykee"
  respelling is NOT needed, `spoken` says "Nike"), "Onitsuka", "Bowerman", "Nissho Iwai" (written "Nisho Iwai": the same
  sound; "Ee-wai" not needed), "Swoosh", "Plymouth Valiant", "Eugene", "Michael Jordan", "Blue Ribbon Sports" (small.en once
  "Blue Riven", medium.en right), "forty-six billion", "fiscal twenty twenty-six" all heard right; "K G W" was heard "KDW":
  the voice says "A Portland news outlet reports" and the screen names KGW.
  First build: small.en found 13 lines under 0.97; re-heard with medium.en, beam 5: two really misheard: line 6 "In
  Knight's telling, even its bank gave up on it" (both models heard "and night's telling") -> "Its only supplier turned on
  it. Even its bank gave up on it, Knight writes."; line 67 "the N B A banned it" (both heard "bandit") -> "the N B A banned
  the shoe". Takes 1 and 5 re-voiced (`--only T01_shoe_dog,T05_going_public`; the other 31 lines came out sample-identical:
  same seeds, same machine; checked), re-split (`KEEP_TAKES=1`), the voice check merged. Final: small.en 81 of 93 lines ≥
  0.97 (min 0.90); the 12 below are number formatting (13, 55, 75: "January 25, 1964", "December 2nd, 1980", "May 31st"),
  spelling (21, 51 "Nisho", 68 "Komplex" / "Airship", 67 "NBA" vs "N B A"), homophones (9 "due to", 23 "night-met"), or heard
  right by medium.en (14 "Plymouth Valiant", 50 "banks"); line 70 "through its own stores" is "to its own stores" in
  medium.en only (small.en heard "through"): kept. Nothing is misheard. `split_takes` flags 0 lines (after the two forced
  cuts). **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice`
  (except with `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move. (`hero` /
  `typed` may be edited; then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project
  films/L028_nike`.) md5 of the frozen files: `scratchpad/L028/voice_hash.txt`. Logs: `audio/chatterbox.log` (the re-voice
  of takes 1 and 5), `scratchpad/L028/chatterbox_v1.log` (first build), `scratchpad/L028/revoice.log`,
  `scratchpad/L028/medium.log`; the first takes are in `scratchpad/L028/takes_v1/`.
- `meta.json`: title **How Phil Knight Built Nike, and Nearly Ran Out of Cash** (54 characters, the old spec's; no clearly
  better one), description **2,644 bytes before credits and chapters** (summary with search phrases, the honesty notes, the
  recreations line, 11 sources with dates (full URLs for the 10-K FY2026, IDCH, AP 1981, KGW), "For education only. Not
  financial or investment advice. Not affiliated with Nike.", 5 hashtags); as `pipeline/upload.py` `build_body` builds it
  with ALL 10 registered photos credited and the 15 chapters: **4,800 bytes** (limit 5,000; unused photos drop out at stage
  4 and free room: do not lengthen it). Tags and localizations (es, pt, hi, id, de, fr; titles 49-54 characters) = the old
  spec's; `sources` (the old spec's 14), `disclaimer`, the old thumbnail block (its text and photo, P01's Swoosh sign; the
  real thumbnail is the hook frame, `thumb_t` 14.2 (proposed: $35 landed, just before the camera leaves 1A; stage 4 decides;
  checked only in probes), `pillar` **founder** (`pipeline/remake_queue.json`), `remake_of`,
  YouTube chapters as `{"title", "line"}`: $46 billion, from a car trunk (1) · The growth trap (4) · Phil Knight's Stanford
  question (8) · Year one: $8,000 (14) · The breakup with Onitsuka (19) · The $35 logo (23) · Bowerman's waffle iron (30) ·
  The lawsuit, and sales take off (37) · Growing broke: the cash gap (42) · The 1975 cash crisis (50) · Going public in 1980
  (55) · The Jordan bet (64) · The 'banned' shoe myth (67) · Nike today (70) · Three lessons (80) (0:00, 0:15, 0:33, 1:05,
  1:34, 1:54, 2:28, 3:04, 3:28, 4:08, 4:34, 5:19, 5:30, 5:49, 6:44: the shortest is 11 s, The Jordan bet); `end_screen`
  {start 465.699, end 481.699, after line 91} (16.0 s; lines 92-93 are spoken under it). Scratch generator:
  `scratchpad/L028/tools/make_meta.py` (it also measures the description as upload.py builds it).
- `photos.json` + `assets/`: 10 credited photos from `assets/photos/` (all CC BY 2.0; none downloaded: Openverse and
  Wikimedia answer 429 here), graded `natural`: P01 a Swoosh store sign (hyku), P02 a 1962 Plymouth Valiant, cropped to the
  car (Hugo-90; "not Knight's own car"), P03 Onitsuka Tiger Mexico 66 (Kazuhiro Keino; a modern reissue), P04 Hayward Field
  (firepile), P05 a stockroom of shoeboxes (hyku), P06 an Air Jordan 1 (Mak Ting Him; a modern reissue), P07 a Nike store,
  Canada (bargainmoose), P08 the Nike World Campus sign (jumpyjodes), P09 a Nike campus building (three6ohchris), P10 an
  Onitsuka Tiger shoe, cropped above the sock (jim212jim). Used so far: P02, P03 (unused photos drop out of the credits:
  stage 4 removes them from photos.json). Recreations: R0 (the bench and everything drawn), R0b (the units and explainers),
  R1 (the invoice, ch1 A), R2 (the term paper, ch1 C). `credits.md` (draft: all 10 photos, R0-R2; stage 4 rewrites it).
- `LAYOUT.md`: look, world, metaphor, accent, the money's materials, the unit and its three values, the cash gap's
  physical picture (ch4), geometry (rows, the seam, tag columns), the chapter table with J / U texts, the camera path and
  the turn, a card plan for chapters 2-6, the finale and end screen, the photo table.
- `scene.py` (scaffold: the look, the board, the caption mask, the U tag payoffs (`LabelMark` + `Flash`) and the J numerals
  (`LabelLit`), the turns, placeholders, the placeholder finale with the end-screen composition), `items.py` (this film's
  items; the docstring lists them), `probe_ch.py` (contact sheet per chapter; `L028_PROJECT=<dir>` probes a scratch copy),
  `fonts/` (Bebas Neue cond, Homemade Apple hand, Liberation Serif, Liberation Mono; LICENSES.txt).
- **Chapter 1 complete**: `chapters/ch01.py`, lines 1-18. See below.

### What chapter 1 contains (`chapters/ch01.py`, row 1, travelled RIGHT, cards 1A..1F at x = 0 ... 27,000; read its docstring)

- A (lines 1-3), **frame 0**: $46.4 BILLION (300, ink) / NIKE'S SALES · FISCAL 2026 (left); right a rubber sole sheet of
  46.4 black studs (8 a row, pitch 165; ONE STUD = $1 BILLION, right-aligned under it); under the number, laid out dim: a
  10-px black speck, 1964: $8,000 IN SALES, FROM A CAR TRUNK · KNIGHT'S ACCOUNT · SHOE DOG, AT THIS SCALE: TOO SMALL TO SEE,
  and $?? / THE LOGO'S DESIGN FEE · 1971 / NIKE'S ACCOUNT · INVOICE: RECREATION; the source line (NIKE 10-K, FISCAL 2026 ·
  YEAR TO MAY 31, 2026 · NOT ADJUSTED FOR INFLATION). All on screen at t = 0 (`fade_in` 0), the camera nearly still at zoom
  0.95. On "started" a blue ring draws round the speck and the 1964 line lights; on "trunk" the car-trunk line (blue); on
  "Swoosh" the logo line; on "invoice" a paper slip (RECREATION: INVOICE, grey rows, TOTAL) drops in, $35 is written on it
  by hand and lands big in blue on "thirty-five".
- B (4-7) THE GROWTH TRAP: left two sole sheets on ONE scale (ONE STUD = $1 MILLION; laid out in pencil on arrival): 1972
  = 1.96 studs, FISCAL 1981 = 457.7 studs (22 a row, pitch 52), set down in black from the bottom on "doubled", ≈ +83% A YEAR
  (blue) / AVERAGE SALES GROWTH · 1972 TO FISCAL 1981; right CASH = eight blue studs, six punched through on "short" (NEVER
  ENOUGH · KNIGHT'S ACCOUNT · SHOE DOG: a picture, not data); chips 1971 · THE ONLY SUPPLIER: AN OFFER FOR 51% ("supplier")
  and 1975 · THE BANK DROPS IT · KNIGHT'S ACCOUNT ("bank"); a blue ? on "broke"; the blue tag THE GROWTH TRAP · CHAPTER IV
  on "trap" (**chapter IV must pay it off**: bring the tag back on 4A).
- C (8-9): a typed page (RECREATION · THE QUESTION AS NIKE QUOTES IT; Liberation Mono 86, four lines), highlighted blue line
  by line on "Can" / "German" / "what" / "cameras"; right PHIL KNIGHT ("Phil") / STANFORD · C. 1962 · HIS CLASS PAPER; the
  question as a picture (`Analogy`): GERMANY | JAPAN, SPORTS SHOES (generic outlines, a dashed blue arrow Japan -> Germany
  and a ?) on "shoes", CAMERAS (generic outlines, a solid arrow) on "cameras".
- D (10-13): P03 (Onitsuka Tiger shoes, a modern reissue) on a white border with four brass tacks, the blue tag ONITSUKA
  TIGER · JAPAN ("Onitsuka"); SALES RIGHTS: THE WESTERN U.S. ("western"); right BLUE RIBBON (blue, 200) / SPORTS · THE
  COMPANY'S NAME and a blue prize ribbon (1964) on "Blue" (the 3-word name is never typed: rule 5); BILL BOWERMAN / TRACK
  COACH · UNIVERSITY OF OREGON ("Bill"); JAN 25, 1964 · PORTLAND, OREGON ("January"); two half studs ($500 KNIGHT, $500
  BOWERMAN) slide together into ONE blue stud on "five" + 0.25 s: = ONE STUD / = $1,000 (the unit is born).
- E (14-15): P02 (a 1962 Plymouth Valiant, not Knight's own car) with the blue tag KNIGHT'S ACCOUNT · SHOE DOG ("telling")
  and a blue ring on its rear deck ("trunk"); right 1964 · YEAR ONE: 13 shoe-pair icons (ONE ICON = 100 PAIRS) set down
  and 1,300 PAIRS on "thirteen"; 8 black studs (ONE STUD = $1,000) and $8,000 on "eight"; ≈ $6 A PAIR (blue) on "six
  dollars".
- F (16-18): 1965 · YEAR TWO: 20 studs (10 a row, pitch 150) laid out in pencil, set down on "twenty", $20,000 and ×2.5 IN A
  YEAR (blue, "half"); chips SIDE BUSINESS ("side") and DAY JOB: TEACHING ACCOUNTING · PORTLAND STATE ("accounting"); on
  "one supplier" blue waxed threads run from all 20 studs to ONE chip, ONITSUKA · JAPAN (a fan), 100% OF ITS SHOES / ONE
  SUPPLIER ("supplier"); the threads pull taut, a blue ? and the blue arrow out right along the seam on "problem". Last key
  `E(18) − 0.15`.
- Then scene.py's turn: U1 stamped at E(18) + 0.30 (I · THE SHOE DOG / 1964: $8,000 · 1965: $20,000 / ONE SUPPLIER FOR EVERY
  SHOE, the accent line in blue foil), held, the camera follows the seam round the corner down to J2 (II · THE BREAKUP, AND A
  $35 LOGO · 1971), whose numeral is foil-stamped blue at L(19) − 0.30; chapter 2 (placeholder) lands on 2A.
- Checked (final code, final timing): `out/contact_ch01.jpg` (frame 0, a still per line and in-between moments at the hits
  and the turn U1 -> J2 -> 2A), `out/strips_ch01.jpg` (A->B, B->C, C->D, D->E, E->F: 8 frames each; F->U1->J2->2A: 12 frames:
  every glide shows the hide and its tools between two cards (a spool of blue thread, a rotary punch, a rubber sole sheet,
  leather offcuts with stitch holes, a last) with the needle leading and the blue stitches closing up behind, motion-
  blurred; no empty frame), the 720p draft with voice `out/draft_ch01.mp4` (0-96 s) and frames pulled from it at the hit
  words (`out/draft_ch01_frames.jpg`). `scratchpad/L028/tools/checks.py films/L028_nike 0 92 0.2` finds nothing closer than
  5 % to a side or 7 % to the top in a hold, nothing readable under the 74 % line, no text under 20 px caps at 1080p and no
  overlapping texts (it does not see Chip / Invoice / TermPaper / Analogy / StakeJoin / Tag texts: those were checked by eye
  in the stills); `rule4.py ... 1 19` finds nothing. Frame 0 and 1B were looked at full size at 1080p
  (`scratchpad/L028/hd_*.jpg`). Fixed after the passes: the $35 collided with its label (moved right, the invoice bigger);
  ONE STUD = $1 BILLION ran into the logo line (now right-aligned under the sheet); the term paper's mono type was 17 px caps
  (now 86 world px, four lines: about 25 px caps) and its RECREATION note was unreadable (now 80); BILL BOWERMAN collided with
  the ribbon's tails (the ribbon moved right of BLUE RIBBON); the photo tags on 1D / 1E sat at 3 % from the top (photos
  lowered); the 1F threads overlapped into two lines (now a fan down to the chip); the 1B and 1F question marks touched the
  edge / a label; the pencil studs were too faint (the 1B card read empty during line 4); the hide read as cork far away
  (smoother tannage, a soft tonal fall-off, larger tiles); the offcuts read as flat blobs (now with a cut edge, grain and
  stitch holes); the legend card moved off the seam; the 1F source line ran under the arrow out (shortened; this last fix came after the draft was rendered, the probe and checks.py were re-run on it).
- The whole film builds and probes end to end (placeholders for chapters 2-6 and the finale). The placeholder finale's
  composition (probed on the estimated timing at 445 s, `scratchpad/L028/far_445.00.jpg`): the whole hide with its stitched
  serpentine on the dark walnut, about 6.5-54.5 % across and 17-57 % down; the right 40 % is plain walnut. It is plain: stage
  4 should give it life (a light running the seam, cards glowing, a closing line).

### What stages 2-4 must know
- Keys: first `L(first) + 0.45 .. 0.55`, last `E(last) − 0.15`; arrive on a card about 0.45 s after its first line starts,
  leave it about 0.1 s before its last line ends; the glide between two cards is 5,400 px (about 1.0 s, motion blur; the
  needle leads it); holds drift zoom × 1.0 -> 1.036 and 10-35 px, the lamp (`light=`) walking to each line's hero,
  `strength` 0.28.
- **Even chapters travel LEFT** (card A at x = 27,000, the arrow out points left); odd ones right. The J tag sits 5,400 px
  from card A: card A is not in the J hold, so it may be laid out at `L(first) − 0.6`.
- **No card may arrive half-empty**: ch1 lays every card out on arrival (pencil studs, dim `LitTxt`, pale `Chip`s, ghost
  `PairRow`s, `Land(spin_from=...)` ? figures) and lights things on their words.
- Lines are quick (Chatterbox reads about 3.5 words a second): most cards have 8-20 s.
- **One scale per comparison; the materials code the money** (black rubber sales, blue cash / key figure, gum owed /
  borrowed, a punched hole = cash missing); facts land at once (`ctx.Land`), never roll; `StudSheet` / `PairRow` fills are
  pictures of the unit (fine to sweep). **State the stud's value on every card that shows studs** ($1,000 in 1964-65 and
  the example, $1 MILLION in 1972-84, $1 BILLION in fiscal 2017-26).
- Callbacks set up in ch1: 1B's tag THE GROWTH TRAP · CHAPTER IV -> ch4 A (bring it back, then pay it off); 1B's punched
  CASH strip -> ch4 C (the five holes of the example) and lesson one (6F); 1F's threads to ONE supplier -> ch2 A (cut on
  "ending", new threads to OWN FACTORIES) and lesson three (6H); 1A's 46.4-stud sheet -> ch6 D / E (Jordan's 7.0 studs lit);
  1A's $35 invoice -> ch2 C (bigger), ch5 C (the 1983 gift) and lesson two; 1D's ONE STUD = $1,000 (the unit's birth) ->
  ch3 C (the waffle studs, the unit grows to $1 MILLION); 1C's question -> nothing further needed.
- Sizes that read in 16:9 (world px at the card zoom 0.899): hook 300; hero numbers 150-230; labels 92-130; headers 110;
  notes 84 (the floor: ≈ 26 px caps at 1080p); typed paper (mono) 86; chips 84-100 high-150; studs pitch 52 (a field) to
  200 (one stud); photo widths 1240; pair icons 128; arrows 20; rings 14.
- Photos: `Mount` + `Print(border=0.0, pin=False, sfx=False)` + `Tacks` (see `photo()` in ch01.py), a PHOTO: ... note and
  where needed A MODERN REISSUE SHOWN / NOT KNIGHT'S OWN CAR. No logo drawn; "Nike" in plain type only. Recreations go in
  `photos.json` (stage 2: the patent drawing; stage 4: the 10-K page).
- The BenchBoard is drawn LIVE when the camera is close (every zoom where the cached image would blur) and from one cached
  image far away (the finale, wide pull-backs); the stitched seam is drawn live close up (holes, slanted stitches, the
  needle) and as a dashed blue line far away. `lit_s` follows the camera.
- Sound (stage 4): the items cue their own sounds (`LabelMark` / `Flash` stamp = the brass die, `LabelLit` pop,
  `StudSheet` clacks per fill, `StakeJoin` clack, `Threads` pencil + pop, `Chip` pop, `Rosette` pop, `Invoice` pencil,
  `TermPaper` marker, `Analogy` pencil, `PairRow` clacks, `Arrow` pencil when sfx=True). Good fits for this world: a soft
  rubber thud for studs set down, a hole punch's click for punched studs, a brass die's thump for the stamps, the needle's
  thread drawn through leather on glides, a pencil on manila, a soft leather slap for tags.
- The end screen: `meta.json` `end_screen` {start 465.699, end 481.699, after line 91}; the placeholder finale already parks
  the whole hide about 6.5-54.5 % across, 17-57 % down (the right 40 % is the plain walnut bench).
- `meta.json` description: 4,800 bytes as `build_body` builds it with ALL 10 photos and the 15 chapters (limit 5,000): do not
  lengthen it; unused photos drop out and free room.
- Render speed: the 720p draft of 0-96 s (2,880 frames) with 3 workers took 577 s (1.7-2.1 frames/s a worker: slower than
  L027's site model); at 1080p a hold frame takes about 0.5 s and a glide frame (motion blur) about 3.5 s, so budget roughly
  1.5-2 h for the full 1080p render in two sequential parts (L027's method). Probe sheets of 30 stills take about 1-2 min.
- Openverse / Wikimedia answer 429 here: reuse `assets/photos/` (the 10 in photos.json).

### Unsure (stage 1)
- The look: a pattern bench (leather, manila, rubber, a stitched seam) is new for the channel; conceptually it shares the
  "rows of stations + a path that lights behind the camera + tags at the row ends" structure with L025-L027 (the scaffold the
  stages rely on), but no material, colour or object repeats. Worth a look by the owner (frame 0 / the thumbnail: $46.4
  BILLION beside the 46.4-stud rubber sheet).
- The CASH strip on 1B (eight blue studs, six punched) illustrates Knight's account of being short of cash; it carries no
  figure and says KNIGHT'S ACCOUNT. ≈ +83% A YEAR is the old spec's own CAGR 1972-81 ("nearly doubled every year").
- The 1F threads say 100% OF ITS SHOES from ONE SUPPLIER: the old script's "every shoe came from one supplier in Japan".
- The unit changes value by era ($1,000 / $1 MILLION / $1 BILLION); each card says which. The scale jump is meant as part of
  the story; stage 2's waffle-iron chapter is the natural place to say the unit grows (3C).
- Line 70 "through its own stores": medium.en hears "to its own stores" (small.en "through"); kept as a soft "th".
- The hook says "last year" for fiscal 2026 (the year to May 31, 2026), as the old spec did; the screen says FISCAL 2026 and
  the year's end date.
- Film length 8:01.7: just inside the 8-9 minute target (1,387 words at Chatterbox's pace, inside the brief's 1,250-1,450;
  the voice ran 7:41 before the breathing gaps were added).
- `pillar` "founder" (pipeline/remake_queue.json for L015).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I The shoe dog | `chapters/ch01.py` | 1-18 | 0.40 | 91.59 | 91.2 s | 281 | row 1 (y 0), right | BUILT (stage 1) |
| 2 II The breakup, and a $35 logo | `chapters/ch02.py` | 19-29 | 94.39 | 145.36 | 51.0 s | 161 | row 2 (y 2,700), left | placeholder (stage 2) |
| 3 III The waffle iron | `chapters/ch03.py` | 30-41 | 148.16 | 205.75 | 57.6 s | 168 | row 3 (y 5,400), right | placeholder (stage 2) |
| 4 IV Growing broke | `chapters/ch04.py` | 42-54 | 208.55 | 271.69 | 63.1 s | 192 | row 4 (y 8,100), left | placeholder (stage 3) |
| 5 V Going public, and the Jordan bet | `chapters/ch05.py` | 55-69 | 274.49 | 346.53 | 72.0 s | 220 | row 5 (y 10,800), right | placeholder (stage 3) |
| 6 VI Nike today, and three lessons | `chapters/ch06.py` | 70-91 | 349.33 | 462.50 | 113.2 s | 332 | row 6 (y 13,500), left | placeholder (stage 4) |
| Finale | `chapters/finale.py` | 92-93 | 466.10 | 474.79 | 8.7 s + 6.91 s tail (end 481.70) | 33 | U6, then the lift-off to the whole hide | placeholder (stage 4) |

Words: 1,387 spoken. Pauses between chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`.
**End screen**: the last 16 s are 465.699-481.699 (`meta.json` `end_screen`), from `L(92) − 0.4`; line 91 ends at 462.50
and its 3.6 s gap is the lift-off. Stage loads: stage 2 = 329 words (108.6 s of lines), stage 3 = 412 words (135.1 s),
stage 4 = 332 + 33 words (113.2 s + the finale) plus sound, render, thumbnail and pipeline files.

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six cards over a TO BUILD line), so the film always builds. Copy the
shape of `chapters/ch01.py` (one block per card, A ... F, each ending with its camera keys).

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) − 0.3, E(last) + 0.4]`. Items may appear up to
   0.8 s before `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there** (the U tag
   stamped at `E + 0.30`, held `E + 0.55 .. E + 1.10`, the J tag held `L − 0.45 .. L − 0.10`, its numeral foil-stamped
   blue at `L − 0.30`). Put a chapter's LAST key at **`E(last) − 0.15`** and its FIRST key at **`L(first) + 0.45 ..
   0.55`**. Chapter 6 ends on its last card at `E(91) − 0.15`; the finale owns everything after.
2. **Own cards only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1780` and `y ± 780`
   of a card's centre (type at least 7 % below the frame's top, everything else 5 % inside, nothing readable below the
   74 % line = `y + 841` at the card zoom). Do not draw on the tags (scene.py owns them). End the chapter with a blue
   `Arrow` out of card F along `ctx.along(n)`. Cards are upright: never rotate a whole card; small `rot` on photos and
   paper is fine.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when `facts.py` asserts it: add the assert in a new block at the END of facts.py, never inside the
   verbatim MODEL BLOCK or stage 1's block). **A fact lands at once: `ctx.Land(x, y, size, value, t, fmt=lambda v:
   F.SOME_S, spin_from=...)`** or is static text; never a rolling number. Stud sheets (`StudSheet`) are pictures of the
   unit (fine to sweep).
4. **Dating, as the old spec**: today = NIKE 10-K, FISCAL 2026 (YEAR TO MAY 31, 2026; filed Jul 15, 2026), Swoosh LLC's
   stake JUN 30, 2026, inventories / receivables MAY 31, 2026; FY2024 / FY2017 shares = those years' 10-Ks; early years =
   IDCH (1964, 1965, 1972, 1974, 1976) and AP · OCT 2, 1981 (1977, fiscal 1981, profit $1.5M -> $25.9M, the Adidas pass in
   1980); the handshake JAN 25, 1964 (Nike); the patent FILED AUG 30, 1972 · GRANTED FEB 26, 1974; the IPO DEC 2, 1980
   (Motley Fool, 2019) and 2,000,000 shares (IDCH); fiscal 1984 profit ≈ −30%, −$2.2M (Sep–Nov 1984), ≈ 400 layoffs
   (IDCH); CNBC SEP 5, 2018 (the 1983 gift, REPORTED); Complex, 2017 (the Air Ship). Shoe Dog-only claims say KNIGHT'S
   ACCOUNT · SHOE DOG; KGW's say AS REPORTED BY KGW; the Swoosh story and the first shoe say NIKE'S ACCOUNT / NIKE'S
   ARCHIVE; Jordan's signing says OCT 1984 (THE WIDELY DOCUMENTED DATE; ONE HISTORY SAYS 1985); reissues say A MODERN
   REISSUE SHOWN; the cash example says AN ILLUSTRATIVE EXAMPLE · NOT NIKE'S NUMBERS; every drawn document says RECREATION.
   LEFT OUT (never shown or said): the IPO price per share, Jordan's contract value, Air Jordan first-year sales, the
   number of Davidson's shares, the bank's name, any FBI story.
5. **Show a phrase one way**: do not type on screen, word for word, what the narrator says (3+ consecutive words). Check
   with `scratchpad/L028/tools/rule4.py PROJECT first last` (and `make_beats.py` for `typed`).
6. **One accent: BLUE** (`BLUE` fills / rings / threads / arrows, `BLUE_DEEP` type) = cash, the key figure of a line.
   `INK` for everything plain; `MUTE` for notes; `GHOST` / `DIMTXT` for pencil skeletons and unlit labels. The money's
   materials: BLACK rubber = sales, BLUE = cash / key figure, GUM = owed / tied up / borrowed (`GUM_INK` as type), a
   punched HOLE = cash missing. No other colour.
7. **No card may arrive half-empty**; no empty slot that reads as a missing image. Lay a card out on arrival (pencil
   studs, dim `LitTxt`, pale `Chip`s, `Land(spin_from=...)` ? figures) and light things on their words.
8. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New
   reusable items go in `items.py` (add a line to its docstring). No stock recommendation; no logo drawn (never the
   Swoosh, the Nike wordmark, the Jumpman, the Tiger stripes or a real shoe's trade dress: `draw_shoe` is generic).

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`; a case-insensitive SUBSTRING of the spoken text: use `nth` or a longer piece, e.g. W(15, "six dollars") because "six" is in "sixty") |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once |
| `ctx.st(ch, k)` | centre of card k (0..5) in visiting order; `ctx.ulabel(ch)` its U tag, `ctx.jlabel(ch)` its J tag, `ctx.along(ch)` the seam's direction ((1, 0) odd, (-1, 0) even), `ctx.seam_y(ch)` the seam's y |
| `ctx.frame(t, x, y, w=3600, h=1600, zoom=None, rot=0, strength=0.3, radius=None, light=None)` | camera + lamp key that frames a block in the safe box (6 %-72 % of the height); returns the zoom; `ctx.fit(w, h)` = 0.899 for a card |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down (half-card close-ups) |
| `ctx.head(text, x, y, t, size=110)`, `ctx.note(text, x, y, t, size=84)` | card header (MUTE, tracked; `y − 620`) and source line (84 is the floor; `y + 640 .. 760`) |
| `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.ACCENT` (BLUE), `ctx.ACCENT_DEEP`, `ctx.GHOST` | colours (`GUM`, `GUM_INK`, `RUBBER`, `DIMTXT`, `MANILA` ... from items) |
| `ctx.F` | `facts.py` |
| `ctx.board`, `ctx.band`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.BenchBoard`; `Veil(ctx.board, ...)` sinks an old cluster back into its card; `board.lit_s(t)`, `board.point(s)`), the caption mask, the stamped payoffs (`items.LabelMark`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(91) + 0.1`) |

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L028_nike/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L028_nike/probe_ch.py 2 --extra 101.5,104    # add in-between moments
python3 films/L028_nike/probe_ch.py 0 --times 95.2,96.0 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L028_nike/probe_ch.py 7                      # the finale (lines 92-93 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L028_nike --t0 80 --t1 150 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
```
Scratch tools (stage 1; they may be gone with the machine): `/tmp/claude-0/s/304593061043/scratchpad/L028/tools/`:
`checks.py PROJECT T0 T1 [step] [maxspeed]` (every text at the camera's holds: EDGE 5 % / 7 %, LOW under 74 %, SMALL under
20 px caps at 1080p, OVER overlaps; it does not see Chip / Invoice / TermPaper / Analogy / StakeJoin texts), `rule4.py
PROJECT first last` (+ `checks_lib.py`), `strips.py PROJECT OUT t0:t1[:n] ...`, `stills.py PROJECT OUTPREFIX t,t,... [size]`,
`frames.py VIDEO OUT t,t,... [cols] [labels]`, `medium_check.py` (Whisper medium.en, beam 5), `name_test.py` +
`spec_word.py` / `spec2.py` (pronunciation tests, spectrograms), `make_meta.py` (writes meta.json and measures the
description as `pipeline/upload.py` builds it), `set_tail.py`, `heroes_s1.py`, `make_est.py` (a scratch copy with an
estimated timing). `scratchpad/L028/make_script.py` + `notes.json` wrote script.json (do NOT re-run for text: the voice
is frozen). The scratch copy for estimated timing needs `scratchpad/L028/_kit` -> `films/_kit` (a symlink).

## Known quirks and traps

- `cond` = Bebas Neue: CAPS ONLY; it HAS "≈ − – · ¢ × ÷"; NO "✓" or "→" (boxes): `items.Check`, `Arrow`. `mono` = Liberation
  Mono (mixed case is fine there), `hand` = Homemade Apple.
- skia's `Image.toarray()` is BGRA by default; textures here are built from numpy with `kRGBA_8888_ColorType`.
- skia-python `Path` has no `makeOffset`: translate the canvas instead. `_tile` clips to its rect.
- `Land` / `Num(spin_from=...)` shows ? figures from `spin_from` until the word: a card can be laid out on arrival.
- `LitTxt`'s dim colour (`DIMTXT`) reads as laid out; a tease that must be INVISIBLE before its word should be a plain
  `Txt` with `t_in` on the word.
- `StudSheet` draws every stud each frame (458 studs are fine); its fills sweep by stud index (row by row from the
  top-left, or from the bottom-left with `rows_up=True`); a fractional `hi` splits a stud between two styles.
- The hide's tonal fall-off and the tools are part of the cached board: far away (zoom < ~0.35 at 1080p) the board is one
  cached image, close up live vectors (`BenchBoard.base`). `lit_s` follows the camera: a wide pull-back centred on another
  row would stitch the seam ahead; keep pull-backs centred on the chapter's own row.
- Kit `Txt` takes no `sfx=`. `kit.Tag(text, x, y, size, t_in, rgb=BLUE, text_rgb=(255,255,255))`: (x, y) = TOP centre.

## Remaining checklist

- [x] Stage 1: facts, script (lint clean), the voice (built, checked with medium.en, FROZEN), meta.json, photos.json +
      assets, LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py), chapter 1 built, probed, stripped, 720p draft with
      its frames (25 Dec 2026).
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/overrides.json`,
      `audio/voice_check*.json` and `fonts/` with the film as soon as possible (the owner's job: this stage does not commit or push).
- [ ] Stage 2: chapters 2 and 3 (`chapters/ch02.py`, `ch03.py`), probed, stripped (incl. the turns 1->2, 2->3, 3->4), 720p
      drafts with their frames; hero / typed of lines 19-41; photos.json (the patent drawing as a recreation); STATE.md updated.
- [ ] Stage 3: chapters 4 and 5 (`chapters/ch04.py`, `ch05.py`), probed, stripped, drafts; hero / typed of lines 42-69.
- [ ] Stage 4: chapter 6, `chapters/finale.py`, continuity and sound passes (effects with a word guard, a score), full 1080p
      render and review, captions (end-screen captions under the hide: L027's `burn_captions_end.py`), `credits.md`,
      `meta.json` (`thumb_t`, unused photos out of photos.json), `tools/film_spec.py`.
