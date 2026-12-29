# L036_scam_1992: build state (read this first, then LAYOUT.md)

STATE: STAGE 1 DONE (29 Dec 2026): facts, script, the voice (built, checked, FROZEN), metadata, photos, the look and layout,
the scaffold and chapter 1 built and self-reviewed. Chapters 2-6 and the finale are placeholders (the film builds and probes
end to end). Nothing is uploaded, scheduled, committed or pushed (the owner's job).

Long cinematic film, 1920x1080, **7:57.6 (477.577 s)**, 109 lines, **1,471 spoken words** (by `split()` of `spoken`), 6 takes (=
the 6 chapters; lines 108-109, the finale, are inside take 6). **"1992 Scam Explained: How ₹3,500 Crore Slipped Out of
Banks"** (58 characters). Airs **Wed 27 Jan 2027, 23:30 IST** (= 2027-01-27T18:00:00Z). A NEW topic, pillar **markets**,
currency INR (lakh / crore), India audience first. Facts ONLY from the verified research of 29 Dec 2026
(`pipeline/specs/L036_scam_1992_research.py`, `pipeline/specs/L036_scam_1992_sources.md`): no new research; the JPC report
was not read and none of its findings is used. Related films (looks NOT reused; nothing re-explained): L034 (today's share
plumbing: line 99 points to it; T+1, demat, the clearing corporation are NOT explained here), 151 (Sensex long run), 171
(US investment scams). Built in 4 stages by separate agents: stage 1 (this) facts, script, voice, metadata, photos, layout,
scaffold and chapter 1; stage 2 chapters II-III; stage 3 chapters IV-V; stage 4 chapter VI, the finale, continuity, sound,
the full render, thumbnail and pipeline files.

## CARE RULES (every stage, every frame; from the research file's CARE section and the brief) - THE HEART OF THIS FILM

- **Official findings in their own words**, attributed and dated ("the RBI's Janakiraman Committee found, in 1992-93, ...").
  Quote only the exact sentences in facts.py (`RF_JC_WORDS`, `BR_JC_WORDS`, `STAGE_SET`, `PAPER_MONEY`, `MUSICAL_CHAIRS`,
  `DIVERSION`, `RF_GUISE`, `RF_PAWNBROKER`, `BR_IOU`, the parking and "no inkling" words in the docstring's [JC-6]). The
  committee's numbers are **"PROBLEM EXPOSURE"**: never "losses", "loot", "stolen", "profit" (line 75-76 say what it is and is
  not). Never "scam money caused the crash".
- **Court outcomes only. Harshad Mehta** (died 31 Dec 2001) is named **ONCE** in the voice (line 84) and may appear on screen
  only with the documented facts: the Special Court convicted him in Sept 1999 in the Maruti Udyog funds case (about ₹39
  crore); he died while his appeal was pending (line 85); on 14 Jan 2003 the Supreme Court, 2-1, confirmed that conviction
  (line 86). `F.COURT_ROWS` holds the three plain dated rows. **No** adjectives ("mastermind", "Big Bull", "kingpin",
  "genius"), motives, lifestyle, wealth, health, family, custody; **never** in the title, thumbnail or the description's first
  line; **no photo of him or anyone**. The committee's "one broker" (line 54, SBI's 35.6%) stays UNNAMED. At most one more
  on-screen mention (5E's court rows); no second spoken mention is possible (the voice is frozen).
- **No living individual named**: brokers, bankers, officials, journalists (the 23 Apr 1992 report's author), committee
  members, relatives, the IIM Ahmedabad researchers (the voice says "two researchers at IIM Ahmedabad"; on screen "IIM
  AHMEDABAD WORKING PAPER · 1 SEP 1992"). Institutions only, as the reports named them, with the date: SBI, the National
  Housing Bank (line 61), "one small co-operative bank" / "one large bank" (lines 40-41; the report names Metropolitan
  Co-operative Bank and Standard Chartered: keep them unnamed unless a station truly needs the report's own names, dated),
  "four foreign banks" (the report's aggregate). Never imply anything about any bank TODAY.
- **No dramatisation as fact**: nothing from the 2020 series or any film or book. Recreated pages (`items.RecPage`) quote only
  the committee's / RBI's real sentences and are labelled RECREATION; a bank receipt is a GENERIC form labelled ILLUSTRATION
  (no bank name, number or signature); the 23 Apr 1992 report appears only as the dated plain card `F.TOI_CARD` = "A TIMES OF
  INDIA REPORT · 23 APR 1992" (no headline, no masthead, no text of the report).
- **No politics** beyond the dates of laws, committees and reports. No party, minister or politician. (The JPC: only its
  appointment, 7 Aug 1992, may be shown; it is not in the voice.)
- **No mockery** of anyone. Ordinary investors who lost money did nothing wrong: line 71 says it plainly.
- **The crash, honestly** (lines 66-70): the Sensex monthly average fell about 47% (Apr 1992 -> Jul 1993); BSE market value
  about 42% (end-Mar 1992 -> end-Mar 1993); the committee's exposure was about 1% of market value; IIM Ahmedabad's 1992 view
  (panic over 'tainted' shares under the Special Court ordinance) is ATTRIBUTED, not settled.
- **What changed** (lines 88-99): only the RBI's June 1992 rules ("following the initial recommendations of the Janakiraman
  Committee"; no bank-to-bank ready forwards in dated securities from 22 Jun 1992), the Special Court Act (Aug 1992) and the
  committee's recommendations (a central depository) follow from the scam; NSE screens (Nov 1994), DvP (Jul 1995), the
  clearing corporation and depositories (1996), the end of carry-forward (2 Jul 2001) and T+1 (2023) are "IN THE YEARS
  AFTER", never "because of". **SEBI's statutory powers (30 Jan / 4 Apr 1992) came BEFORE the 23 Apr 1992 report** (open
  question C; line 88-89).
- **No advice**: on screen `F.NOT_ADVICE` (FOR EDUCATION ONLY · NOT FINANCIAL ADVICE) and `F.PAST_RESULTS` in VI; RBI, SEBI,
  BSE, NSE, SBI, NHB in plain type only; no logo drawn as artwork; building photos are A LATER PHOTO (NOT 1992), never 1992.
- **Units and dates**: ₹ with crore / lakh crore first; "about $1.2 billion at the time" second (`F.SRC_FRED92`). All ₹ figures
  NOMINAL. The Sensex CLOSES are the committee's (956.11, 4,467.32); the LINE is RBI's MONTHLY AVERAGES: label which is which
  (`F.LINE_NOTE`). Never draw a daily path. The 28 Apr 1992 one-day fall is SECOND: not used.

## Honesty rules (screen)

- **Facts land at once**: a figure is static from its station's arrival (laid out pale / on an unlit tag) and lit on its
  word, or lands with `ctx.Land` (no roll). Water levels, bucket fills and the tube's water front MOVE, but no typed number
  ever passes through a wrong value; a date is never shown next to the wrong figure (the tube's x labels are fixed; its tags
  are the committee's closes, fixed).
- **Rule 5 (show a phrase one way)**: never type 3+ consecutive words the narrator says in that line (`rule436.py`). Accepted
  exceptions: quotes on RECREATION pages (1F) and the source name on the dated card "A TIMES OF INDIA REPORT" (line 4: the
  brief's own wording for the card).
- **Chronology lint** (make_beats reads any 4-digit 1000-2099 number in `text` as a year): after take 1 the years in `text`
  are: take 2 none | take 3 1991, 1992 | take 4 1992, 1992 | take 5 1992, 1992, 1999, 2001, 2003 | take 6 NONE (its dates are
  on screen only). Never put a year in `text` (the voice is frozen anyway).

## The look (details in LAYOUT.md)

**THE ROOFTOPS.** Six flat concrete roofs of six neighbouring Bombay buildings seen from straight above in late-afternoon
sun (one roof = one chapter; rows go DOWN; odd rows run right, even rows left), dark lanes between them. A plumbing failure
told as plumbing: **MONEY = WATER**. Weathered cement screed with expansion joints, whitewashed parapets, an open gutter
along each roof's top edge in which **THE STREAM** (the courier: blue water) advances with the story and pours down a
downpipe over the lane at each turn. Stations are rooftop OBJECTS THAT MOVE AND CHANGE (a clear tube filling along the
Sensex line, capped pipe stubs that unscrew, an open cistern whose compartments fill, open channels whose WIDTH is money a
day, steel buckets, a strongbox, valves for VI); manila tags on string for labels and sources only; cream sign-painting on
the concrete; typed RECREATION pages (Courier Prime). ONE accent **WATER BLUE**. The unit **ONE BUCKET = ₹100 CRORE**. Type:
Anek Latin Condensed (cond / fig), Allerta Stencil (sten), Courier Prime (mono). New for the channel (no roof, concrete,
water-as-money, buckets or gutter courier before; L029's pump-room control wall with glass tanks is a different world).

## Done (stage 1, 29 Dec 2026)

- `facts.py`: a header (the care rules, the layout of the file), the research file's docstring VERBATIM (every source tag
  [JC] [JC-1] [JC-2] [JC-3] [JC-6] [RBI-REPO-1999] [RBI-DVP-2000] [RBI-GSEC-2002] [RBI-HBS-2004] [RBI-HBS-2005] [IIMA-1992]
  [SEBI-ACT-1992] [SEBI-ABOUT] [SEBI-BROKERS-1992] [SEBI-2001] [SPC-ACT-1992] [SC-POPLI-2003] [TRIB-2018] [AFP-DAWN-2002]
  [ISMR-2000] [NSDL-STORY] [BS-BSE150] [L034-T1] [FRED] [BT-2011] [BS-CRASH-2025] [JPC-1993] [COMMONS]), then **lines 237-740
  of `pipeline/specs/L036_scam_1992_research.py` copied VERBATIM between the ==== markers: THE MODEL BLOCK** (conversions, the
  two markets, the mechanism and the reports' sentences, the amounts, the Sensex, the TIMELINE, CHANGES, the derived values,
  TRUE_SCALE, every assert, TITLE_IDEA / TITLE_ALTERNATES, TIME_SENSITIVE, LEFT_OUT, CARE, STORY, PHOTOS; checked equal line by
  line by `assemble_facts36.py`). Below it the stage-1 **FILM BLOCK** (all asserted): formatters `grp()` / `inr()` / `cr()`
  (Indian grouping: ₹3,23,363); dated source labels (`SRC_JC1/2/6`, `SRC_JC`, `SRC_IIMA`, `SRC_HBS04/05`, `SRC_REPO99`,
  `SRC_SC03`, `SRC_SEBI`, `SRC_ISMR`, `SRC_FRED92`, `TOI_CARD`, `NOMINAL_ALL`, `COMPUTED`, `RECREATION`, `ILLUSTRATION`,
  `NOT_ADVICE`, `PAST_RESULTS`, `DISCLAIMER`); THE UNIT (`UNIT_S` ONE BUCKET = ₹100 CRORE, `buckets()`, asserted counts: 30-40 vs
  0.5-2 a day, the exposure 35.43, market value ≈ 3,234, SBI 6.49, NHB 4.90); every on-screen string of chapter 1 (`CLOSE_*`,
  `RISE_S` × 4.67, `DAYS_S` IN 453 DAYS, `HOOK_Q`, `HOOK_KICK`, `LINE_NOTE`, `MCAP_FALL_S` −42%, `TOI_SUB`, `month_index()`,
  `TUBE_PTS` / `TUBE_PEAK_I` / `TUBE_MAR93_I` / `TUBE_END_I`, `LOOP_A/B/C`, `SLR_S` / `CRR_S` / `LOW_S`, `SLR_LAB` / `CRR_LAB` /
  `SLR_CODE` / `CRR_CODE`, `LOW_LAB`, `TANK_HEAD`, `PSU_S` / `PSU_SUB`, `WANT_S`, `GSEC_*` / `STOCK_*`, `COST_A_S` 18–20% /
  `COST_B_S` 35–40%, `DOUBLE_S` ≈ 2×, `BADLA_RANGE_S`, `WIDTH_NOTE`, `RF_*`, `NEXT_II`); the voice's figures for chapters II-VI
  asserted now (`FAKE_BR_S`, `MCB_S` / `MCB_BR_S` ₹576 CRORE, `FOREIGN_*` 3% / 68%, `MCAP91_S` / `MCAP92_S`, `AVG_JAN92_S` 2,074 /
  `AVG_MAR92_S` 3,487 / `AVG_APR92_S` 4,131, `TRACED_S`, `SBI_X_S` ≈ 8.7×, `ONE_BROKER_S` 35.6%, `SHORT_S` ₹649 CRORE, `REPAID_S`
  ₹622.72 CRORE, `NHB_S` ₹489.75 CRORE, `REPAY_DAYS` 12, `FALL_AVG_S` −47%, `EXPO_OVER_S`, `EXPO_PCT_S` ≈ 1%, `EXPO_S` ₹3,542.79
  CRORE, `EXPO_USD_S` ≈ $1.2 BILLION, `GROSS_S` ₹4,024.45 CRORE, `CBI_CASES_S` 32, `MARUTI_S` ≈ ₹39 CRORE, `COURT_ROWS`,
  `SC_SPLIT_S` 2–1, `SEBI_DAYS_S`, `RF_BAN_DAYS_S`, `CHANGES_AFTER`, `LESSONS` / `LIMITS` (drafts: stage 4 re-words any that repeat
  3+ spoken words)); `CHAPTERS` (the J plates), `PAYOFF` (the U plates: drafts; a later stage may override one with
  `PAYOFF_OVERRIDE` in its own block), `LEGEND`. `python3 films/L036_scam_1992/facts.py` re-runs every assert. (The FILM BLOCK's
  source is `scratchpad/L036/facts/film_block.py`; later stages add their blocks directly at the END of facts.py, above the
  "later stages" line, and never re-run the assembler.)
- `script.json`: 109 lines in 6 takes (= the 6 chapters; lines 108-109 are the finale, inside take 6), `text` / `spoken` /
  `hero` / `typed` / `gap_after`, and 25 `fact_notes` (no new research, care, a source note per line group with tag, date and
  URL, the arithmetic, the chronology, the pronunciation test). Lint: **0 warnings**; `beats.md` timed. Written by
  `make_script36.py` (text / spoken / gap; do NOT re-run), hero / typed by `heroes36.py` (lines 1-27 = what chapter 1 builds,
  28-109 = stage 1's PLAN marked "PLAN": refine them with your own heroes36_sN.py), fact_notes by `notes36.py`.
  **Story** (time only moves forward after the hook; each chapter ends on a hand-off): THE HOOK (1-11: 956 on 25 Jan 1991 ->
  4,467 on 22 Apr 1992, almost five times in about fifteen months; the next day the Times of India item on SBI's shortfall; by
  March 1993 the market had lost about 42% of its value; **OPEN LOOP A**: part of the money came from a market most people
  never see, 15-80 times the share market each day (-> 1D); **B**: an RBI committee called one kind of paper "a kind of paper
  money" (-> II, 2C); **C**: the regulator already had its legal powers before any of this came out, so what fixed it? (-> VI,
  6A)) · I TWO MARKETS (12-27: SLR 38.5%, CRR 25% of new deposits, the committee's 63.5% earning little or nothing; banks and PSUs
  wanting returns; ₹3,000-4,000 crore vs ₹50-200 crore a day; 18-20% vs badla 35-40%, about double; the ready forward / repo as
  IIM Ahmedabad's pawnbroker's loan, usually a fortnight; "the stage was set ...") · II THE PAPER (28-44: the loan changes shape
  in three steps (IIMA); the bank receipt, "something like an IOU"; fake receipts a little more than half (IIMA); the
  committee's "kind of paper money" and "stage army"; one small co-operative bank with < ₹10 crore of assets, ₹576 crore of
  its receipts held by one large bank; four foreign banks with 3% of deposits in two-thirds of the deals; "that bank money was
  looking for somewhere to go") · III THE BOOM (45-55: market value ₹90,836 -> ₹3,23,363 crore; monthly averages 2,074 / 3,487 /
  4,131; everyone felt richer; over ₹433 crore traced into shares; SBI's deals ninefold, 35.6% through one broker; the RBI's
  question) · IV THE BREAK (56-72: enquiries since Jan 1992; 2 Apr; only January's statement; ₹649 crore short; ₹623 crore back
  in two weeks, nearly ₹490 crore of it from seven NHB cheques; one hole filled by opening another; musical chairs; the 23 Apr
  report, the committee a week later; −47% in fifteen months; the exposure about 1% of market value; IIMA's view attributed;
  investors did nothing wrong) · V WHAT WAS FOUND (73-87: "systematic diversion" (May 1992); ₹3,542.79 crore problem exposure
  (Jul 1992), what it is and is not, about $1.2 billion; the Special Court law (Aug 1992), 32 CBI cases; the hand-kept ledger,
  "parking regulations", "no inkling"; the one court outcome, 1999 / 2001 / 2003; "Punishment came slowly. The plumbing changed
  faster.") · VI WHAT CHANGED (88-107: SEBI's powers came first, 19 days before the report; the RBI's June 1992 rules following
  the committee; SGL, pay after the transfer form, brokers only bring parties together; the ledger computerised; a central
  depository recommended; in the years after: NSE screens, DvP, clearing, depositories, demat, the end of carry-forward; the
  share-buying film; three lessons and three limits) · FINALE (108-109: "956, to 4,467, and down again. And under the line,
  paper that promised securities nobody held."). Cut from the researcher's STORY: the 87,271 deals / ₹12.86 lakh crore line
  (asserted, screen only if wanted), the JPC in the voice, the gross ₹4,024.45 crore in the voice (screen only), the fourth
  lesson ("prices fell for everyone": said in line 71 instead).
- **Voice: Chatterbox** (see "The voice" below: built, checked, the doubtful lines re-voiced, FROZEN).
- `meta.json`: title **1992 Scam Explained: How ₹3,500 Crore Slipped Out of Banks** (58 characters; the researcher's idea kept:
  the searchable phrase first, "how" is paid off by chapters I-II (ready forwards routed through brokers, receipts with
  nothing behind them), "slipped out of banks" is the committee's "diversion of funds from the banking system" in plain words,
  ₹3,500 crore is IIMA's "over Rs. 3500 crores" / the committee's ₹3,542.79 crore (line 68 says "over ₹3,500 crore"); no name,
  no "stolen" / "looted" / "losses"), description **2,337 bytes before photo credits and chapters** (summary with search
  phrases, the first line names no one; notes: problem exposure and what it is not, closes vs monthly averages, every computed
  figure, nominal ₹, court outcomes as documented, IIMA's view attributed, what changed and when, SEBI before; 4 short sources
  with dates; "Ordinary investors ... did nothing wrong. Past results do not predict future returns ..."; "For education only.
  Not financial advice."; 5 hashtags); as `pipeline/upload.py` `build_body` builds it with the 2 photos and the 18 chapters:
  **3,531 bytes** (limit 5,000). Tags (16; one is "harshad mehta case": the owner may drop it), localizations es / pt / hi / id /
  de / fr (titles 52-59 characters; Hindi in Devanagari with Sensex / RBI / Janakiraman Committee / ready forward (repo) / bank
  receipts in Latin script; no person named), `sources` (8, with URLs), `disclaimer`, `care`, a thumbnail block (the real
  thumbnail is the hook frame; `thumb_t` 2.0 is a placeholder: stage 4 picks a frame on the render with no ping ring crossing
  a tag), `pillar` **markets**, `currency` INR, `airs`, YouTube chapters as `{"title", "line"}` (18, the first at line 1, the
  shortest 16 s), `end_screen` {start 461.577, end 477.577, after line 107}, `lead` 0.4, `tail` 8.094 (set by `set_tail36.py`).
  Generator: `make_meta36.py` (re-run after any timing change: it measures the description).
- `photos.json` + `assets/`: 2 credited photos REUSED from `assets/photos/` (graded `natural`; none used in chapter 1): **P01**
  the BSE tower (Niyantha, CC BY 2.0; a later photo: caption A LATER PHOTO (NOT 1992); planned 3C), **P02** Dalal Street
  (Niyantha, CC BY 2.0; a later photo; `crop` [0.36, 0, 1, 1] keeps two distant pedestrians OUT; planned 4E or 3A). **No new
  photo**: one Commons API request for the RBI building (Sailko, CC BY 3.0) answered 429 (29 Dec 2026 ~22:00 UTC); nothing
  downloaded into the repo. Recreations R0 (the world, the stream), R1 (chapter I's objects). `credits.md` is a draft.
- `LAYOUT.md`: the world, the accent, the unit, the type, the geometry, the stations per chapter (a plan for II-VI with the
  open loops, the callbacks and where each photo goes), the turns, the finale and the end screen.
- `scene.py` (the scaffold: the look, the board (`items.RoofBoard`), the caption mask (`BoardBand`, top 0.80, which also keeps
  the gutter water), the U-plate payoffs (`PayoffPlate` + `Flash`; `F.PAYOFF_OVERRIDE` honoured), the J numerals
  (`NumeralLit`), the turns (down the downpipe over the lane at zoom 0.48, so roof edges, the lane and the pipe fill the
  frame), THE STREAM (`items.Stream`, built LAST from every chapter's `ctx.hop()` and the turns), placeholders, the placeholder
  finale with the end-screen composition), `items.py` (this film's items; the docstring lists them), `probe_ch.py` (contact
  sheet per chapter; `L036_PROJECT=<dir>` probes a scratch copy), `fonts/` (LICENSES.txt), `credits.md` (draft).
- **Chapter 1 complete**: `chapters/ch01.py`, lines 1-27. See below.

### What chapter 1 contains (`chapters/ch01.py`, roof 1, running RIGHT, stations 1A..1F at x = 0 ... 27,000)

- **A (lines 1-5), frame 0** (zoom 0.885 easing to 0.905): painted big WHERE DID THE MONEY COME FROM? (fig 200, cream) and
  THE SENSEX, 1991–93; a CLEAR TUBE laid on painted axes (0-5,000, ticks 1,000-4,000; JAN 1991 · APR 1992 · MAR 1993) bent along
  RBI's MONTHLY AVERAGES (`F.TUBE_PTS`, Jan 1991 -> Jul 1993, only the months the file gives, joined by straight runs),
  already FULL of blue water from Jan 1991 to the Apr 1992 peak at t = 0; the committee's two DAILY CLOSES on manila tags tied
  to the tube (956 · CLOSE · 25 JAN 1991; 4,467 · CLOSE · 22 APR 1992, blue), both on screen at t = 0 and pinged on "fifty-six"
  and "four thousand"; × 4.67 / IN 453 DAYS (right, pinged on "five"); `F.LINE_NOTE` under the axis; on "Times" the dated
  plain card A TIMES OF INDIA REPORT / 23 APR 1992 / A SHORTFALL AT SBI tied by a string to the peak; on "March" the water runs
  DOWN the tube to Mar 1993 and −42% · BSE MARKET VALUE · END-MAR 1992 TO END-MAR 1993 lands on "forty". The tube's last months
  (Apr-Jul 1993) stay EMPTY (a callback for IV: "over the next fifteen months ... 47%").
- **B (lines 6-11)** THREE OPEN QUESTIONS: three capped pipe stubs through the roof (`Stub`, r 205, letters A B C painted on the
  caps), each with a manila tag on a string; the stub lights on its word (A "never", B "paper", C "powers"), the tag's lines
  light on the next beat (A "fifteen": DAILY: 15–80× SHARE TRADING / ANSWERED AT STOP 1D; B "What": THE COMMITTEE'S OWN PHRASE
  / ANSWERED AT STOP II; C "fixed": IN FORCE FROM 30 JAN 1992 / SO WHAT FIXED IT? · STOP VI) and stub C is ringed on "fixed".
  **Stage 2 unscrews B (2C), stage 4 unscrews C (6A)**: draw a new `Stub(x, y, r, t_in, "B", cap_off_t=...)` in the answering
  station and ring it (the caps of 1B stay on: the film moves on). A is answered in 1D (its channels).
- **C (lines 12-16)** A BANK'S DEPOSITS · 1991: an open concrete CISTERN (2300 × 1080) in three compartments by width (38.5 /
  25 / 36.5); the SLR compartment fills with water on "thirty-eight" (SLR · 38.5% · GOVERNMENT SECURITIES · OF ALL DEPOSITS),
  the CRR one on "quarter" (CRR · 25% · CASH AT THE RBI · OF NEW DEPOSITS), both hatched with a bracket under them on
  "sixty-three" (63.5% · LITTLE OR NO RETURN · THE COMMITTEE'S SUM); THE REST stays dark; on "higher" a blue arrow out of
  THE REST (WANTED: A HIGHER RETURN) and on "public" the tag ₹20,700 CRORE · PSU BONDS ISSUED · APR 1986 – MAR 1992; the source
  painted top right (SOURCE: RBI COMMITTEE · FINAL REPORT · 29 APR 1993).
- **D (lines 17-21)** TWO MARKETS, ONE SCALE (the unit introduced): a wide open CHANNEL of government securities (width =
  money a day: 0.16 world px per ₹ crore; ₹3,000 crore = 480 px, a pale band to ₹4,000) pours into a grid of BUCKETS (30 fill
  on "three thousand" .. the line's end, 10 more pale on "four thousand"); a hair-thin channel of shares (8 px, a band to 32
  px) into HALF a bucket on "fifty" (the rest of it and one more bucket pale on "two hundred"); labels left (GOVERNMENT
  SECURITIES · ₹3,000–4,000 CRORE · A DAY · ≈ 12 RBI-APPROVED BROKERS; SHARES · ₹50–200 CRORE · A DAY · ≈ 500 BSE BROKERS); ONE
  BUCKET = ₹100 CRORE; WIDTH = MONEY TRADED A DAY · ONE SCALE; IIM AHMEDABAD WORKING PAPER · 1 SEP 1992; tags 18–20% · MONEY ·
  A YEAR ("eighteen") and 35–40% · BADLA ("thirty"); ≈ 2× on "double".
- **E (lines 22-25)** READY FORWARD (REPO): two painted bays BANK A / BANK B (cream lines like parking bays); a steel STRONGBOX
  (GOVT SECURITIES, padlock) in A, five buckets of CASH in B; the tag A PAWNBROKER'S LOAN · IIM AHMEDABAD WORKING PAPER · 1 SEP
  1992 lit on "Ahmedabad"; on "lends" the cash slides to bank A, on "securities" the strongbox slides to bank B (the loan
  against the pawn); on "fortnight" 14 day ticks fill (≈ 14 DAYS, THEN BOUGHT BACK / AT A FIXED, AGREED PRICE); the padlock is
  ringed on "safety". (Nothing slides back: line 26 starts at 1F.)
- **F (lines 26-27)** the committee's sentence on a typed RECREATION page (Courier Prime, header JANAKIRAMAN COMMITTEE · FINAL
  REPORT, footer RECREATION · FINAL REPORT · 29 APR 1993, tilted 1°), highlighted on "stage", "irregular", "disguised"; NEXT: II
  · THE PAPER and the blue arrow out RIGHT on "transactions"; the station sinks back (Veil 0.30) at E(27) + 0.1. Last key
  E(27) − 0.15.
- Then scene.py's turn: the payoff is painted onto U1 at E(27) + 0.30 (STOP I · TWO MARKETS / BANK MONEY 18–20% · BADLA 35–40% /
  THE STAGE WAS SET, the last line blue), held, the camera follows the downpipe over the lane to J2 (II · THE PAPER · THE BANK
  RECEIPT), whose numeral is re-painted blue at L(28) − 0.30; the stream pours down the same pipe; chapter 2 lands on 2A (a
  placeholder until stage 2).

### Checked (stage 1; final code, final timing, words.json)

- `out/contact_ch01.jpg` (32 stills: frame 0, t = 0.0, a still per line at its landed moment, 14.0, 22.0 (the water running
  down the tube), 95.5 (the strongbox sliding)); `out/strips_ch01.jpg` (every move: 1A->1B, 1B->1C, 1C->1D, 1D->1E, 1E->1F (6
  frames each) and 1F->U1->J2->2A (8 frames): no empty frame (props and joints between stations; the turn shows roof edges,
  the lane, the downpipe and the stream pouring down)); two 1080p frames looked at full size (`scratchpad/L036/f_0.2.jpg`,
  `f_90.5.jpg`); the 720p draft with the voice **`out/draft_ch01.mp4`** (0-112.5 s, 3 workers) and frames pulled from it
  (`out/draft_ch01_frames.jpg`).
- `checks36.py films/L036_scam_1992 0 111.5 0.2`: **0 findings** (no text closer than 5 % to a side or 7 % to the top in a hold,
  nothing readable under the 74 % line, no text under 20 px caps at 1080p, no overlaps). `make_beats.py`: 0 warnings.
  `rule436.py films/L036_scam_1992 1 27`: only the accepted exceptions (line 4's card name A TIMES OF INDIA REPORT; the
  RECREATION page's quote in 1F). `python3 films/L036_scam_1992/facts.py`: every assert passes.
- Fixed after the passes: the 4,467 tag touched the question and the 956 tag covered the axis labels (vmax 5,000; tags moved
  above the line); the tube's axis labels collided with the line note; hairline "cracks" in the concrete read as stray chart
  lines (removed); visible tile repetition in the concrete (2300-px tile, gentler mottle, aggregate specks, expansion joints
  between stations); a broom prop read as a rake (removed); 1B's tags ran off the right edge; 1C's 63.5% collided with the
  heading (bracket moved under the cistern), the PSU tag's lines were 10 px (wider tag, shorter lines), the CRR label was under
  20 px (codes SLR / CRR painted above, shorter labels) and "CASH WITH THE RBI" repeated the voice (CASH AT THE RBI); 1D's
  price tags overlapped the unit notes (moved under the shares row), the source line sat under the 74 % line, and the shares'
  range showed 2.5 buckets (fractional ghost: ½ + 1½ pale = 2); 1E's day ticks showed as empty boxes before "fortnight" (they
  now arrive on the word), the strongbox and cash slid back before "safety" so the ring circled nothing (no slide-back), the
  bay labels sat under the box (moved up); a blank TOI card stood for a second before "Times", and in the first 720p draft the
  BADLA, 18–20%, PSU and IIMA tags stood blank before their words (all now arrive on their words); the RECREATION page's header
  and footer were under 20 px (84). The draft was rendered again after these fixes (296 s on 3 workers).

## Unsure (stage 1)

- **The look**: THE ROOFTOPS (concrete roofs, money as water in gutters, buckets) is new for the channel and carries the
  film's idea (a plumbing failure; "the fix was plumbing too"). It is warm grey and quiet by design (sober, not a crime drama);
  the blue water is the only colour. The owner may want to look at frame 0, 1D (channels and buckets) and the turn.
- **Water blue** as the one accent: never a gain / loss colour; it means money (and the key figure).
- **1D's channel widths** are on one linear scale of money traded a day (0.16 px per ₹ crore), so the shares' channel is 8-32
  px wide against 480-640: true to scale, hair-thin by design. The buckets carry the same comparison countably (30-40 vs ½-2).
- **1C's cistern** shows the committee's own sum (38.5% SLR + 25% CRR = 63.5%) as compartments "of deposits", though the CRR
  was 25% of NEW deposits; the labels say OF ALL DEPOSITS / OF NEW DEPOSITS and THE COMMITTEE'S SUM.
- **1E's ready forward** is an ILLUSTRATION (two bays, a generic strongbox, five buckets: no amount); the five buckets are not
  a figure.
- **The TOI card** follows the brief's wording (A TIMES OF INDIA REPORT / 23 APR 1992) plus A SHORTFALL AT SBI (the committee's
  description of the item, not the report's text). rule436 lists "A TIMES OF INDIA REPORT" against line 4 (accepted: a source
  name).
- **Words**: 1,471 spoken (number words counted) / 1,324 written, a little over the 1,250-1,450 guide; the film is 7:57.6
  (target 7-9 min). Stage 3 has the most words (460).
- **Voice, accepted by sound** (see "The voice"): Janakiraman heard "Jana Kirman / John Akiraman" (the sound is right);
  "demat" heard "demand / to match" (line 98: an English model's guess at an Indian term); "Maruti Udyog" heard "Maruti Ujog";
  "badla" heard "Badla / Bodla"; "crore" heard "core / Quarry" (lines 45, 52, 59; as L034 / L035 accepted); line 22 "lent" heard
  "lint" by medium.en only; line 46 "Sensex" heard "senseiks" by medium.en only (small.en exact). Stage 4 should listen once to
  lines 22, 36, 46 and 98 in the mix.
- Photos: none in chapter 1 (the brief allows 2-5); 2 reused credited photos are planned for III-IV; no new photo (Commons 429).
- `pipeline/briefs/looks_used.txt` was NOT edited (pipeline is read-only for film stages): add "THE ROOFTOPS: six concrete
  Bombay roofs from above in late sun, money as blue water in the gutters, buckets (1 bucket = ₹100 crore), manila tags, cream
  sign-painting (L036)" when the film ships.

## The voice (Chatterbox; built, checked, FROZEN)

- **Chatterbox** (`films/_kit/voice.json`: exaggeration 0.5, cfg 0.5, temperature 0.7), lead 0.4 s, tail **8.094 s**
  (`meta.json`; set by `set_tail36.py` so the end screen is exactly the last 16.0 s from L(108) − 0.4 = 461.577 s), one take
  per chapter (each line voiced on its own, seed 1000 x id + attempt, joined with 0.65 s pauses), chapter pauses **2.8 s**
  (`gap_after` of lines 27, 44, 55, 72, 87), line 107's `gap_after` **3.6 s** (the finale's lift-off), breathing gaps
  0.15-1.0 s. Total **477.577 s (7:57.6)**.
- How it was built (all logged): the pronunciation test first (`name_test36.py`, `scratchpad/L036/names.txt` / `names2.txt`,
  logs `scratchpad/L036/names/name_test.log`, `name_test2.log`; small.en + medium.en, beam 5): Sensex, ready forward, repo, SLR,
  bank receipt / BR, Harshad Mehta, National Housing Bank, lakh, crore, rupees, RBI, SEBI, NSE heard right; Janakiraman ->
  "John O'Kearman / John Akiraman" (the respellings Jaanakiraman / Janaki Raman did no better; the plain spelling kept: the
  sound is Jaa-na-ki-raman), Maruti Udyog -> "Maruti Ujog", badla -> "BODLA" (accepted by sound). "R B I", "S B I", "C B I",
  "I I M", "I O U", "B R" are spelled out in `spoken`. Then `tools/film_build.sh films/L036_scam_1992 voice` voiced all 109 lines
  in one run (21:37-22:43 UTC, `audio/chatterbox.log`, build log `scratchpad/L036/voice_build.log`); split_takes flagged 29 and
  58 (abbreviations read letter by letter: slow letters/s, cuts right). Then **medium.en, beam 5, on ALL 109 lines**
  (`audio/voice_check_medium.json`, `scratchpad/L036/medium.log`).
- **Fixed after the checks** (`splice36.py`, L035's single-line method; first takes in `scratchpad/L036/takes_v1/`; logs
  `scratchpad/L036/splices.log`, `splices2.log`): **56** "The R B I" was heard "The RB, I" by both models (a hitch): re-voiced,
  attempt 2 kept (both: "The RBI had been looking into some banks' securities deals"); **76** "not the fall in share prices"
  was heard "not the fallen share prices" by both: RE-WORDED to "not the drop in share prices" (text and spoken; both models
  exact); **58** "S B I could give only January's" had a questioning tone ("SB, I ... ?"): re-voiced (both models: "SBI could
  give only January's"); **94** "The R B I began computerising" was heard "The RB, I" by both: re-voiced with `REQUIRE=rbi`,
  attempt 1 kept ("The RBI began computerizing that ledger"). A TRAP met on the way (now in the splice notes): after the first
  splice of 58 the re-split mis-cut take 4 (line 58 had almost no pause before it), so a second splice overwrote line 59; take 4
  was rebuilt from the good parts (the backup's lines 59-72 + the spliced 56-58) with a 0.62 s pause restored before 58, then
  re-split (lines 56-72 checked by medium.en and by word times: aligned; split flags only 29). Each fix: `KEEP_TAKES=1 ...
  voice`, then `set_tail36.py`, `word_times.py` (1,471 words). splice36.py's chooser scores "RBI" (one token) below "RB, I"
  (three): ALWAYS pass `REQUIRE=<word>` for an abbreviation and read the attempts.
- **Accepted** (the remaining differences): abbreviations written as one token by Whisper (8, 23, 29, 34, 56, 58, 79, 94, 97:
  "RBI", "IIM", "IOU", "SBI", "CBI" for the spelled-out letters), number formats (1, 2, 18-20, 49: medium.en writes "₹23,363"
  for "three lakh twenty-three thousand ..." while small.en hears "3 lakh, 23,363 crore rupees": the voice says it right),
  spellings (computerizing, cheques -> checks, cooperative), names and Indian terms (36 Janakiraman, 84 Maruti Udyog, 20 badla, 98
  demat), crore heard as core / quarry (45, 52, 59), 22 "lent" -> "lint" and 46 "Sensex" -> "senseiks" by medium.en only.
- **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice` (except with
  `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move. (`hero` / `typed` may be
  edited; then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L036_scam_1992`.) md5 of
  the frozen files: `scratchpad/L036/voice_hash.txt` (and `tools/long_film/L036/voice_hash.txt`); a copy of the frozen
  script.json: `tools/long_film/L036/script_frozen.json`.
- `audio/voice_check.json` (small.en, all 109, the re-voiced lines re-heard and merged) and `audio/voice_check_medium.json`
  (medium.en, all 109, the re-voiced lines and their neighbours re-checked and merged) are complete; `audio/words.json` is
  written. **Commit** `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`,
  `audio/voice_check*.json` and `fonts/` with the film (the owner's job).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Roof, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I Two markets | `chapters/ch01.py` | 1-27 | 0.40 | 108.75 | 108.3 s | 339 | roof 1 (y 0), right | BUILT (stage 1) |
| 2 II The paper | `chapters/ch02.py` | 28-44 | 111.55 | 177.50 | 66.0 s | 220 | roof 2 (y 4,800), left | placeholder (stage 2) |
| 3 III The boom | `chapters/ch03.py` | 45-55 | 180.30 | 233.05 | 52.7 s | 169 | roof 3 (y 9,600), right | placeholder (stage 2) |
| 4 IV The break | `chapters/ch04.py` | 56-72 | 235.85 | 307.86 | 72.0 s | 239 | roof 4 (y 14,400), left | placeholder (stage 3) |
| 5 V What was found | `chapters/ch05.py` | 73-87 | 310.66 | 375.26 | 64.6 s | 221 | roof 5 (y 19,200), right | placeholder (stage 3) |
| 6 VI What changed | `chapters/ch06.py` | 88-107 | 378.06 | 458.38 | 80.3 s | 261 | roof 6 (y 24,000), left | placeholder (stage 4) |
| Finale | `chapters/finale.py` | 108-109 | 461.98 | 469.48 | 7.5 s + 8.09 s tail (end 477.58) | 22 | U6, then the lift-off to the whole roofscape | placeholder (stage 4) |

Total 477.577 s (7:57.6), 1471 spoken words, 109 lines; end screen 461.577-477.577
lines 1-27: 339 words, 108.3 s
lines 28-55: 389 words, 121.5 s
lines 56-87: 460 words, 139.4 s
lines 88-109: 283 words, 91.4 s

Pauses between chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`. **End screen**: the last 16 s
are 461.577-477.577 (`meta.json` `end_screen`), from L(108) − 0.4; line 107 ends at 458.38 and its 3.6 s gap is the lift-off.
Word balance per stage: stage 1 339 (incl. the hook), stage 2 389, stage 3 460 (the heaviest: IV + V), stage 4 283 + the finale.

## What stages 2-4 must know

- **The voice is final** (see above). Timing: `ctx.L(i)` / `ctx.E(i)` / `ctx.W(i, word)` (words.json). The chapter table
  above gives each chapter's start / end; the turn lands on chapter n's J plate at L(first) − 0.45 and the chapter's first key
  is due at L(first) + 0.45 .. 0.55 on station A (even chapters: x = 27,000, travelling LEFT).
- **Rows go DOWN** (y = (ch − 1) × 4800). Even chapters travel LEFT (station A at x = 27,000; arrows out point left).
- **THE STREAM (money = water, the courier)**: call `ctx.hop(ch, k, t_arrive)` for EVERY station you use (t_arrive = about your
  arrival key − 0.1), in order. It may stop, run dry or speed up for a reason in the story (IV: the music stops; VI: valves);
  do it with `ctx.extra_keys` (t, s) or an argument on `items.Stream` (one stream, never a second).
- **No station may arrive half-empty**: lay every station out on arrival (pale tags with `title_early=True`, ghost buckets,
  empty compartments, a dark tube) and light things on their words. **A label that carries a figure is never readable before
  its word** (`Tag(..., title_early=False)`, `ctx.Land(..., spin_from=...)`).
- **One scale per comparison; ONE BUCKET = ₹100 CRORE for amounts** (`items.Buckets`, `F.buckets()`; say `F.UNIT_S` on every
  station that counts with buckets); channel WIDTH = money a day (1D's scale 0.16 px per ₹ crore). Facts land at once. **Blue =
  money / the key figure; nothing else is coloured.**
- **Callbacks set up in ch1**: (a) **1A's tube** (`SensexTube` with `F.TUBE_PTS`; its last months Apr-Jul 1993 are EMPTY): III
  (lines 46-48) draws it again filling month by month (tags 2,074 / 3,487 / 4,131 on their words), IV (66-67) drains it and
  fills the last months to Jul 1993 (−47%), the finale can glint it; (b) **1B's stubs**: B answered in 2C (lines 36-37:
  unscrew a stub B, ring it), C in 6A (lines 88-89: SEBI's Act, 19 days before; unscrew a stub C); A is answered in 1D; (c)
  **1C's cistern** (SLR / CRR) suits V-VI (the banks' own books) as a small callback; (d) **1D's channels and buckets**:
  the unit for SBI's hole (6.49 buckets), NHB's cheques (4.90), the exposure (35.43) vs market value (≈ 3,234 buckets, a
  field tile, 4F), 2D's < ₹10 crore vs ₹576 crore (0.1 vs 5.76 buckets); (e) **1E's bays, strongbox and cash**: II (lines
  28-33) re-routes the same bays through a BROKER box, a cheque into the broker's bucket, the strongbox lifted out leaving the
  bay EMPTY, then a GENERIC receipt form in the empty bay; VI (90-97) fits VALVES to the same bays (DvP = a coupled valve: the
  box and the water pass together); (f) **1F's RECREATION page** style (`RecPage`) for the committee's other sentences
  (2C "a kind of paper money", 4C musical chairs, 5A the diversion, 5D the parking words).
- **CARE** (top of this file) for lines 33-43 (institutions unnamed or as the report named them, dated), 54 (one broker,
  unnamed), 56-65 (SBI, NHB: the committee's findings, attributed; nothing about either bank today), 66-71 (the honest crash),
  73-87 (problem exposure; court outcomes only; one name, once), 88-107 (what changed: only three things tied to the scam; the
  rest "in the years after"; SEBI before; no advice).
- **Sizes** that read in 16:9 (world px at the station zoom 0.885-0.905; one world px ≈ 0.45 px at 1080p): heads 104-112; hero
  figures 150-250 (fig); labels 84-104; notes 80 (the floor); tag subs ≥ 84 (Tag shrinks a line to fit its width: make the tag
  wider rather than accept small type; `checks36.py` flags under 20 px caps); RecPage text 80-82, headers 84.
- **Photos**: P01 (the BSE tower) planned for 3C, P02 (Dalal Street, cropped: no person) for 4E or 3A; `engine.Print(...,
  pin=False, sfx=False)` with two brass tacks (items.py has none yet: copy L035's `Pins` if wanted) and a manila caption tag
  (A LATER PHOTO (NOT 1992) · PHOTO: NIYANTHA · CC BY 2.0). No photo of any person.
- **Sound** (stage 4): items cue their own sounds (`Stub` "pop" lit / "slide" cap off; `Tag` "pop"; `Cistern` "slide" per
  compartment; `Channel` "slide"; `Buckets` "tick" (a run of fills, with dur) and "slide" when they move; `StrongBox` "slide";
  `DayStrip` "tick"; `RecPage` "pencil" per highlight; `Ping` "pop"; `Bracket` "pencil"; `PayoffPlate` / `Flash` "stamp";
  `NumeralLit` "pop"). Good fits for this world: a rooftop room tone (far traffic, crows, a fan from a window, wind), water
  running in a gutter (the stream) and pouring down a downpipe at each turn, steel buckets set down, a cap unscrewing, a
  strongbox scraping on concrete, a rubber stamp; no cash-register ding, nothing that gloats; no newsroom or courtroom cues.
- **The end screen**: `meta.json` `end_screen` {start = L(108) − 0.4, end = start + 16.0}; the placeholder finale already parks
  the world 6-54 % across, above the captions (the right 40 % is the dark beyond the roofs).

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six stations over a TO BUILD line; the stream hops with it), so the film
always builds. Copy the shape of `chapters/ch01.py` (one block per station, A ... F, each ending with its camera keys
(`hold()`) and its `ctx.hop`). `ctx.Land(...)` RETURNS a Num; wrap it in `add(...)`.

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) − 0.3, E(last) + 0.4]`. Items may appear up to 0.8 s
   before `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there** (payoff painted on
   the U plate at `E + 0.30`, held `E + 0.55 .. E + 1.10`, down the downpipe to the next J plate, held `L − 0.45 .. L − 0.10`,
   its numeral re-painted blue at `L − 0.30`). First key at `L(first) + 0.45 .. 0.55`, last key at `E(last) − 0.15`.
   Chapter 6 ends on its last station at `E(107) − 0.15`; the finale owns everything after.
2. **Own stations only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1800`, `y − 760 ..
   y + 760` of a station centre (type caps not above y − 840; nothing readable below y + 760 at the hold zoom). Do not draw
   on the J / U plates (scene.py owns them). End the chapter with a blue `Arrow` out of station F in `ctx.along(n)` and a
   `Veil(ctx.board, ..., strength=0.30)`.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when `facts.py` asserts it: add the assert in a NEW block at the END of facts.py, above the "later
   stages" line, never inside the verbatim MODEL BLOCK or stage 1's FILM BLOCK; scan for names already bound first). **A fact
   lands at once** (`add(ctx.Land(...))`, a lit `Tag`, or static); never a rolling number.
4. **Honesty labels and CARE rules** above. Recreations go in `photos.json` `recreations` (add R2, R3 ... for yours).
5. **Show a phrase one way** (`rule436.py PROJECT first last`; `make_beats.py`).
6. **One accent: WATER BLUE** (`ACCENT` water / fills / rings; `ACCENT_LT` type on the concrete; `ACCENT_DEEP` type on manila /
   paper). `CREAM` type, `CMUTE` notes, `GHOSTP` unlit painted type, `INK` / `MUTE` on manila. No other colour for meaning.
7. **No station may arrive half-empty**; lay a station out on arrival and light things on their words. Build stations from
   **rooftop objects that move and change**; tags only for labels and sources.
8. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New reusable
   items go in `items.py` (add a line to its docstring).

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`; a case-insensitive SUBSTRING of the SPOKEN text: "nineteen", "Janakiraman", "crore", "four thousand") |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once (returns the Num: add it) |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.ulabel(ch)` its U plate, `ctx.jlabel(ch)` its J plate, `ctx.along(ch)` the direction ((1, 0) odd, (-1, 0) even), `ctx.row_y(ch)`, `ctx.pipe_x(ch)` (the downpipe's x) |
| `ctx.dock(ch, k)`, `ctx.hop(ch, k, t_arrive, dur=1.1)`, `ctx.extra_keys`, `ctx.stream` | the stream: its front's dock on a station (on the gutter, 1300 downstream), its arrival there; `ctx.extra_keys` = more (t, s) keys; `ctx.stream` (the `items.Stream`) exists only after all chapters ran (scene.py builds it last) |
| `ctx.frame(t, x, y, w=3600, h=1600, zoom=None, rot=0, strength=0.3, radius=None, light=None)` | camera + light key that frames a block (its centre at 42 % down); returns the zoom |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down (push-ins) |
| `ctx.head(text, x, y, t, size=110)`, `ctx.note(text, x, y, t, size=84)` | station header (CMUTE, tracked) and source line |
| `ctx.stubs` | 1B's three `Stub`s (A, B, C) (positions `.x`, `.y`, `.r`): to answer a question, draw a NEW `Stub` at your station with `cap_off_t=` (and ring it); do not move 1B's |
| `ctx.S`, `ctx.CREAM`, `ctx.CMUTE`, `ctx.INK`, `ctx.MUTE`, `ctx.ACCENT`, `ctx.ACCENT_DEEP`, `ctx.ACCENT_LT`, `ctx.GHOSTP`, `ctx.MANILA` | colours (more in items.py) |
| `ctx.F` | `facts.py` |
| `ctx.board`, `ctx.band`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.RoofBoard`; `Veil(ctx.board, x0, y0, x1, y1, t, strength=)` sinks an old station back), the caption mask, the payoffs (`items.PayoffPlate`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(107) + 0.1`) |

Items (items.py docstring): `RoofBoard`, `concrete_tex`, `para_tex`, `water_tex`, `draw_water`, `draw_tag`, `drop`,
`Stream`, `Tag` (+ `string=False` when a drawn string ties it), `Paint`, `LitTxt`, `Rule`, `Arrow`, `Bracket`, `Ring`, `Ping`,
`wrap_words`, `BoardBand`, `Veil`, `Flash`, `PayoffPlate`, `NumeralLit`, `SensexTube` (+ `xy(m, v)`, `fills`, `ghost_to`),
`Stub` (+ `cap_off_t`), `Cistern` (+ `comp_rect(i)`, `hatch`), `Channel` (+ `band`), `Buckets` (+ `cell(i)`, `size()`,
fractional `n` and `ghost`, `keys` to slide), `StrongBox` (+ keys, `at(t)`), `DayStrip`, `RecPage` (+ `hi`, `hsize`).

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L036_scam_1992/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L036_scam_1992/probe_ch.py 2 --extra 140.5,150    # add in-between moments
python3 films/L036_scam_1992/probe_ch.py 0 --times 120,121.5 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L036_scam_1992/probe_ch.py 7                      # the finale (lines 108-109 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L036_scam_1992 --t0 T0 --t1 T1 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
python3 /tmp/claude-0/s/304593061043/scratchpad/L036/tools/checks36.py films/L036_scam_1992 T0 T1 0.25   # layout checks
python3 /tmp/claude-0/s/304593061043/scratchpad/L036/tools/rule436.py films/L036_scam_1992 FIRST LAST   # rule 5
```
`L036_PROJECT=<dir>` makes probe_ch.py probe a scratch copy (`make_est36.py` builds one with symlinks to the film's code).

## Helper scripts

Scratch: `/tmp/claude-0/s/304593061043/scratchpad/L036/tools/`; durable copy with a README: `tools/long_film/L036/` (copy it
back to the scratchpad if the scratchpad is gone). Stage 1 wrote: `make_script36.py` (text / spoken / gap: do NOT re-run),
`heroes36.py` (hero / typed; asserts the voice fields), `notes36.py` (fact_notes), `assemble_facts36.py` (built facts.py: do NOT
re-run once a later block exists), `make_meta36.py` (meta.json + the description measured as upload.py builds it),
`set_tail36.py`, `chtable36.py`, `make_est36.py`, `name_test36.py` (+ `names.txt`, `names2.txt`), `checks36.py` +
`checks_lib.py`, `rule436.py`, `splice36.py` (re-voice ONE line and splice it in), `medium_check.py`, `sheet36.py`; generic
copies from L035: `strips.py`, `still35.py`, `frames.py`, `line_retest35.py`, `merge_vc.py`, `word_mask35.py`,
`landcheck35.py`, `times35.py`. Later stages: put yours there too (heroes36_s2.py etc.) and list them here.

## Known quirks and traps

- Fonts: `cond` / `fig` Anek Latin Condensed (caps 0.64 em; ₹ ≈ − × · present); `sten` Allerta Stencil (caps 0.72, WIDE
  0.67 em a character; NO ₹ · −: plain words and numerals only); `mono` Courier Prime (caps 0.58; NO ₹: pages say "Rs.").
  **No font has →**: use `items.Arrow` or "TO". `checks36.py` knows these cap heights.
- The 74 % line: the BoardBand masks the bottom 20 %; checks flag LOW from 74 %.
- skia-python has no `Path.makeTransform`: use `items._xf(path, matrix)`.
- `Buckets` draws a fractional last bucket as a pie slice; `ghost` may be fractional (the rest of that bucket first).
- `Tag(x, y, ...)`: (x, y) is the tag's LEFT-centre (the eyelet end); `title_early=False` keeps the title pale until lit.
- A render worker re-loads scene.py, the chapters, items.py and facts.py for every chunk: never leave a half-written file
  in the film folder while a render runs (work in a scratch copy).
- Wikimedia answered 429 to the one request made on 29 Dec 2026 (the RBI building photo): one try, no loops.
- make_beats' chronology lint reads ANY 4-digit 1000-2099 number in `text` as a year.

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the voice
      (built, checked with small.en and medium.en on all 109 lines, 4 lines re-voiced (one re-worded), take 4 repaired, FROZEN),
      meta.json (description 2,337 / 3,531 bytes), photos.json + assets (2 reused: P01-P02), credits.md (draft), LAYOUT.md, the
      scaffold (scene.py, items.py, probe_ch.py), chapter 1 built, probed, checked, stripped, 720p draft with its frames sheet;
      helper scripts in `tools/long_film/L036/`.
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and
      `fonts/` with the film (the owner's job: this stage does not commit or push).
- [ ] Stage 2: chapters II-III (`chapters/ch02.py`, `ch03.py`; lines 28-55): OPEN QUESTION B answered (2C: unscrew a stub B),
      the bank receipt as a GENERIC ILLUSTRATION, the stage army, the true-scale small bank vs its receipts, 1A's tube again in
      III, P01 in 3C; hero / typed of 28-55 (make_beats 0 warnings); the 1->2, 2->3, 3->4 turns probed; contact sheets; 720p
      drafts with frames; checks36 0 findings; rule436 clean but for accepted exceptions; R2 / R3 in photos.json and credits.md.
- [ ] Stage 3: chapters IV-V (`ch04.py`, `ch05.py`; lines 56-87): the SBI hole and NHB's cheques in buckets, musical chairs,
      the tube's last months (−47%), the honest scale (≈ 1%), IIMA's view attributed, line 71; problem exposure and what it is
      not; the Special Court law and 32 cases; the parking picture; COURT OUTCOMES ONLY (one name, `F.COURT_ROWS`); P02 if used.
- [ ] Stage 4: chapter VI (`ch06.py`, lines 88-107: OPEN QUESTION C answered (6A); the June 1992 valves; "in the years after";
      lessons and limits; F.NOT_ADVICE and F.PAST_RESULTS on screen), the finale (`chapters/finale.py`, lines 108-109, the right
      40 % empty from 461.577 s), continuity, sound (the items' cues + a rooftop room tone and running water), the mix, Whisper
      on the mix (listen to 22, 36, 46, 98), the full 1080p render with captions and its review, the thumbnail (`thumb_t`),
      `credits.md`, the pipeline files.
- [ ] The owner: listen once, commit, upload / schedule (Wed 27 Jan 2027, 23:30 IST = 2027-01-27T18:00:00Z); add THE ROOFTOPS to
      `pipeline/briefs/looks_used.txt`.
