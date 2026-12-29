# L034_buy_a_stock: build state (read this first, then LAYOUT.md)

STATE: FINISHED (stage 4 done, 29 Dec 2026)

**All four stages are done: the film is finished** (chapters I-VI, the finale and end screen, sound and score, the full 1080p
render with burned captions, reviewed; the thumbnail chosen; the upload files written by `tools/film_spec.py`:
`pipeline/specs/L034_buy_a_stock.json`, `output/L034_buy_a_stock.mp4`, `_thumb.png`, `_chapters.txt`). Read "Done (stage 4)"
first. Still to do by the owner: listen once (the sound was judged by measurement only: "Unsure (stage 4)"); commit the voice
files and fonts with the stage 1-4 files (stage 4 changed no voice file); then upload / schedule for Fri 22 Jan 2027, 23:30
IST (= 2027-01-22T18:00:00Z). Nothing is uploaded, scheduled, committed or pushed.

Long cinematic film, 1920x1080, **7:31.3 (451.342 s)**, 106 lines, **1,370 spoken words**, 6 takes (= the 6
chapters; lines 105-106, the finale, are inside take 6). **"What Happens When You Buy a Share in India? Who Holds It?"**
(57 characters: the researcher's TITLE_IDEA, kept). Airs **Fri 22 Jan 2027, 23:30 IST** (= 2027-01-22T18:00:00Z). A NEW
topic (planned as L008_stock_market, "What Actually Happens When You Buy a Stock", never made), pillar **markets**,
currency INR (lakh / crore), India audience first. Facts ONLY from the verified research of 29 Dec 2026
(`pipeline/specs/L034_buy_a_stock_research.py`, `pipeline/specs/L034_buy_a_stock_sources.md`): no new research. Related
films (looks NOT reused; this one goes deeper into the plumbing): Shorts 151 (Sensex), 097 (market cap), 113 (splits),
164 (Bessembinder), 169 (SEBI F&O), 100 (buying a share, US: its Apple slice and US path are NOT reused), 091 (zero
brokerage), long L020 (index funds). Built in 4 stages by separate agents: stage 1 (this) facts, script, voice, metadata,
photos, the look, layout, scaffold and chapter 1; stage 2 chapters II-III; stage 3 chapters IV-V; stage 4 chapter VI,
the finale, continuity, sound, the full render, thumbnail and pipeline files.

## CARE RULES (every stage, every frame; from the research file's CARE section and the brief)

- **Brokers and apps**: none named, shown or implied better or worse; no logos, no branded app screens. Drawn phones and
  apps are GENERIC (`items.Phone`: a plain order ticket; labelled A GENERIC APP · NO REAL BROKER). Never "cheapest",
  "best", "avoid". Zero brokerage is not zero cost; a fee is not a scandal. The tariffs are SCENARIO A (zero delivery
  brokerage) and SCENARIO B (₹20 or 0.1% per order, whichever is lower, min ₹5), AS PUBLISHED BY LARGE BROKERS (29 Dec
  2026); the brokers are named only in the sources file.
- **NSE, BSE, NSE Clearing, BSE Clearing (ICCL), NSDL, CDSL and SEBI in plain type only**: no logo drawn as artwork.
  Credited photos showing signage (the BSE tower, P01) are fine. A share is drawn as a GENERIC entry / block / tier, never
  a real company's certificate or ticker.
- **Karvy** only as SEBI found and ordered, attributed and dated, in SEBI's words ("misuse", "unauthorisedly transferred",
  "undisclosed account", "per NSE's interim report"); no promoter name; no mockery; no "fraud". Then what changed (margin
  pledge 1 Aug 2020, no client money with brokers overnight 1 Jul 2023, UPI block 1 Jan 2024, direct payout to your demat
  11 Nov 2024: `F.REFORMS_S`) and what still matters (check your CAS). Never imply brokers in general misuse money.
- **No advice**: no security, broker or app recommended; the ₹10,000 trade and the "four round trips a month" are
  ARITHMETIC ILLUSTRATIONS (`F.ILLUSTRATION`); capital-gains tax in ONE dated line (`F.SRC_BUDGET`), no tax advice. On
  screen: `F.NOT_ADVICE` / `F.DISCLAIMER` (the legend plate already carries it; VI and the finale must show it).
- **Settlement safety is not investment safety**: said plainly where the clearing corporation and the guarantee fund
  appear (lines 43-45) and with the IPF (lines 97-99: a defaulting broker, not market losses).
- **Ownership wording exactly** (SEBI FAQ): "you are the beneficial owner; the depository holds the shares in your demat
  account, in your name" (lines 64-65). Never "the company knows your name" or "the broker never touches your shares".
  "Since November 2024, bought shares are paid out directly to your demat account" (line 96).
- **Numbers with dates**: every count (demat accounts, investors, trades, SGF) carries its date on screen. Accounts are
  not people (24.65 crore accounts vs 14 crore unique NSE investors: line 71).
- **No politics**: no ministers, parties or credit to governments; budgets only as UNION BUDGET · 23 JUL 2024.

## Honesty rules (every chapter)

- Every rate and rule carries its effective date (STT 0.1% each side on delivery, unchanged from 1 Apr 2026; NSE ₹306.99
  + 0.01 = ₹307 per crore each side from 1 Mar 2026; SEBI ₹10 per crore; stamp 0.015% on the BUY only from 1 Jul 2020;
  GST 18% on brokerage + exchange + SEBI charges; the DP charge on a SELL). The contract note is labelled AN EXAMPLE ·
  RATES AS OF 29 DEC 2026 (`F.SRC_RATES`).
- **Never "first" on T+1**: Bloomberg (24 Jan 2023) "the second market after China" (`F.BBG_S`, screen only). The US
  moved on 28 May 2024, about 16 months after India (line 55).
- The 2000 figure is ABOUT 7–14 DAYS in **CALENDAR** days (account period, NSE's ISMR 2000); T+n counts business days:
  1A says so; 3E must too. Paper transfers took "much longer than the two months stipulated in the statutes".
- **No matching speed** (no "microseconds"), no order count per day (trades only). Optional T+0: "optional" only.
- All ₹ multiples are NOMINAL (`F.NOMINAL`). No US$ conversions in the film (not needed).
- BSE's banyan tree "in the mid-1800s" only "as BSE tells it" (line 36); BOLT 14 Mar 1995. P03 (a New York floor) only as
  A TRADING FLOOR, NEW YORK · NOT INDIA.
- Quotes only exactly as facts.py gives them (`F.OUTCRY_QUOTE` = `OPEN_OUTCRY_QUOTE`, `F.PAPER_QUOTE`,
  `NSDL_PAPER_QUOTE`), on a printed RECREATION page; a phrase the voice reads is not also typed as a label.
- **Chronology lint** (make_beats reads any 4-digit 1000-2099 number in a line's `text` as a year): after take 1 the
  years in `text` are 1875, 1995, 2001, 2002, 2003, 2023, 2023 (line 91). Years that would step back are ON SCREEN ONLY
  (NSDL 1996, CDSL 1999, demat-only 2019, Mar 2020, Karvy 2019, the reforms 2020-2024); the voice says "just before the
  pandemic", "last November", "in November that year". A typed label never puts a year in `text`.

## The look (details in LAYOUT.md)

**THE RELAY.** One ₹10,000 order handed on like a Mumbai tiffin carrier: a polished KOTA-STONE floor (blue-green-grey
limestone slabs) seen from straight above in warm morning sun (shadows right and down, slow leaf shade drifting); ONE
woven JUTE RUNNER laid in six rows (one per chapter; rows go DOWN; odd rows run right, even rows left), folded down at
the row ends with mitred folds; the stations are BRUSHED-STEEL TRAYS on the runner (3900 x 1800, rolled rims) with
their codes chalked on the stone; PLYWOOD BOARDS at the row ends (J: numeral, title, sub hand-painted; U: the payoff
hand-painted as the chapter ends). **THE ORDER** is one three-tier steel TIFFIN CARRIER with an orange lid (`items.Courier`)
that waits on each tray's dock, slides along the runner with every glide and round every fold, re-coded at each
hand-off (BUY -> NSE so far). ONE accent **DABBA-CODE ORANGE**; the unit **ONE TIER** (1A: ONE TIER = ONE DAY); type Khand
+ Rajdhani + Yatra One + Laila + Space Mono + Kalam (all OFL, all with ₹). New for the channel (no film used Kota stone,
jute, steel trays, tiffins or this orange; nearest: Short 159's granite counter with steel bowls, Short 133's post-office
lobby). Not a cut-away, not a wall, not a map, not L030's telephone exchange.

## Done (stage 4, 29 Dec 2026): chapter 6, the finale, continuity, sound and score, the full render and review, thumbnail, upload files

Files stage 4 added or changed (git untouched; the owner commits): `chapters/ch06.py`, `chapters/finale.py` (new; the finale
holds `_sound`, the film's whole cue list, built when `render.py --cues` asks for it, after scene.py has built the courier),
`make_sfx.py`, `make_score.py`, `mix_final.py`, `burn_captions_end.py`, `render_final.py` (new), `sfx_cues.json` /
`sfx_cues_final.json` (new), `audio/score.wav`, `audio/sfx.wav`, `audio/mix_music.wav`, `audio/mix.m4a` (new; derived,
rebuilt by the commands below; `audio/duck_key.wav`, the steady sidechain key, is written by every `mix_final.py` run and
was deleted afterwards to spare the disk), `facts.py` (a **STAGE-4 BLOCK** above the "later stages" line: the first 1,331
lines are byte-identical to stage 3's; a copy in `tools/long_film/L034/facts/stage4_block_s4.py`; a name scan finds no name bound
twice in the whole file), `items.py` (a stage-4 section listed in its docstring: `CalendarLeaf`, `GuardRail`, `SafetyNet`,
`PathsCard`, `Halo` (L033's, orange, + `fill=`), `runner_path_pts`, `Glint`; nothing earlier touched; a copy in
`tools/long_film/L034/items/stage4_items_s4.py`), `script.json` (hero / typed of lines 86-106 by
`tools/long_film/L034/heroes34_s4.py`, which asserts id / text / spoken / gap_after of all 106 lines unchanged against the
frozen copy and nothing outside 86-106 changed: a diff shows only those 42 fields), `beats.md` (0 warnings), `photos.json`
(P02 removed: unused; recreations R8-R10), `credits.md` (rewritten from the film), `meta.json` (the two chapter-6 YouTube
chapter titles made plain and neutral; `make_meta34.py` carries the same titles), `LAYOUT.md` (VI and the finale as built;
P02 not used), this file. **The voice files are unchanged** (md5 of `audio/takes/*.wav`, `narration.m4a`, `timing.json`,
`words.json` equal to `voice_hash.txt`). scene.py and chapters 1-5 untouched. Chapter 6 and the finale were built in a
scratch copy (`scratchpad/L034/s4/dev/L034_buy_a_stock`, audio / assets / fonts symlinked) while chapters 1-5 rendered.

### What chapter 6 contains (VI · THE GUARD RAILS, lines 86-104; row 6, travelled LEFT)
The module's docstring has every detail. Station types new to the film: a legal order page under a push-in, desk-calendar
leaves, steel guard rails painted on their words, a cord safety net catching a claim slip, lessons each beside a small copy
of the object that taught it, a price card whose futures fan out to '?'. All six trays are used (6F holds lessons 4-5, so
no tray of the far view is empty). Facts land on their words with "?" until spoken; every one carries its source and date.
- A (86-89) 1C's card C again (2019 · SEBI ORDER: A BROKER MOVED / CLIENTS' SHARES. WHAT STOPS IT NOW? / ANSWERED AT STOP
  VI) lit on "broker"; SEBI · INTERIM ORDER · 22 NOV 2019; a RECREATION page of SEBI's order of 29 Nov 2019 (header SEBI ·
  ORDER · 29 NOV 2019, footer RECREATION · ONLY THE ORDER'S OWN WORDS) setting only its sentence on NSE's interim report
  ('the securities worth Rs. 2300 crore (approx.) of more than 95,000 clients, were unauthorizedly transferred into this
  account by KSBL, by misusing the PoA given by its clients.'), each line highlighted as the voice names it ("moved",
  "undisclosed", "two thousand", "ninety-five", "misusing"); the camera pushes in on the page (zoom 1.45) from "Sebi's"
  through "undisclosed account" (a paper tag 'THIS ACCOUNT': UNDISCLOSED DEMAT ACCOUNT lights on "undisclosed") and pulls
  back as ≈ ₹2,300 CRORE lands on "two thousand" (OF SECURITIES · APPROX.), 95,000+ CLIENTS on "ninety-five", MISUSE OF
  CLIENTS' POA on "powers" (PER NSE'S INTERIM REPORT / CITED IN THE ORDER). The push-in is framed so every text is wholly in
  or out (checks clean). The broker is named only by the voice (and as KSBL inside the quote); no promoter name.
- B (90-91) AFTER THE ORDERS · TWO DATES; left, a desk-calendar leaf DEC 2019 whose day (2) is printed on "December":
  NEARLY 83,000 (on "eighty-three") GOT THEIRS BACK, a bar of 83,000 on the 95,000+ clients' scale (OF 95,000+ CLIENTS, no
  % typed), PTI · 2 DEC 2019; right, a leaf APR 2023 (28 on "April"): SEBI · FINAL ORDER, 7-YEAR BAN (on "seven years") /
  FROM THE SECURITIES MARKET / BROKER AND PROMOTER, ₹21 CRORE (on "twenty-one") PENALTY / FOR MISUSE OF CLIENTS' POA,
  BUSINESS STANDARD · 28 APR 2023. No stamp, no verdict word, no sound but a soft paper touch.
- C (92-96) SINCE 2019 · FOUR DATED RULES; 1C's ring C (Ring r 62 + C in sten 92) with OPEN QUESTION C / WHAT STOPS IT NOW?,
  stamped ANSWERED on "changed" (as rings A and B in 4C / 5B); four steel guard rails on bolted posts across the tray, each
  painted orange along its length on its word with its date: 1 AUG 2020 · MARGIN: A PLEDGE, NOT A TRANSFER ("margin";
  COLLATERAL ONLY AS A 'MARGIN PLEDGE' · SEBI), 1 JUL 2023 · NO CLIENT MONEY WITH BROKERS OVERNIGHT ("client"; UPSTREAMED TO
  THE CLEARING CORPORATION · SEBI), 1 JAN 2024 · UPI BLOCK: MONEY STAYS IN YOUR BANK ("blocked"; OPTIONAL · BLOCKED UNTIL
  SETTLEMENT), 11 NOV 2024 · PAYOUT DIRECT TO THE CLIENT'S DEMAT ("paid"; NOT VIA THE BROKER'S POOL · NSE CLEARING); SEBI
  CIRCULARS 29 JUL 2020 & 8 JUN 2023 · BUSINESS STANDARD · 11 NOV 2024 · NSE CLEARING. Dated rules, not praise. (The
  locker / window phone was not brought back: the four rails fill the tray; the payout's locker returns in the finale.)
- D (97-99) NSE · IPF / FOR CLAIMS AGAINST A DEFAULTED BROKER (NSE · 13 AUG 2024; ILLUSTRATION · NO REAL COMPANY for the
  card); a cord safety net between four steel posts (seen from above, sagging) into which a claim slip (A CLAIM / BROKER
  DECLARED A DEFAULTER) falls on "defaults"; ₹35 LAKH (on "thirty-five") LIMIT PER CLAIM / PER INVESTOR / RAISED FROM ₹25
  LAKH; 3B's falling-price card again, its fall drawn on "market": NOT MARKET LOSSES / NOT THE IPF · NOT THE CORE SGF; 3B's
  SETTLEMENT SAFETY ≠ INVESTMENT SAFETY returns on "settles".
- E (100-102) FIVE LESSONS · 1–3 OF 5, FOR EDUCATION ONLY · NOT FINANCIAL ADVICE; three columns, each a numbered roundel
  lit on its word, a title, a sub and its callback object: 1 READ IT / EVERY CHARGE AND ITS DATE with 5A's contract note in
  small (grey rows, TOTAL · ₹37.59 highlighted on "contract", CHAPTER V · AN EXAMPLE); 2 COSTS ADD UP / TAXES TOO · ≈ ₹1,800
  A YEAR with 5E's year planner (all 48 receipts), looped on "add up" (48 ROUND TRIPS · ILLUSTRATION); 3 CHECK YOUR CAS / NOT
  ONLY THE APP with 4D's CAS page in small (its EXAMPLE SHARE · QTY 100 row highlighted on "statement"; RECREATION · EXAMPLE).
- F (103-104) FIVE LESSONS · 4–5 OF 5: 4 LIMIT OR MARKET? / KNOW WHICH, BEFORE THE TAP with 1E's two cards (LIMIT · YOU
  NAME THE PRICE on "limit", MARKET · BEST PRICE ON OFFER, NOW on "market"); 5 PAST RETURNS ≠ FUTURE RETURNS (on "past") with
  a price card (ILLUSTRATION · NO REAL DATA): the past drawn solid to a dashed TODAY mark, three pale futures fanning out to
  '?' (on "future"), NOT A RECOMMENDATION on "recommendation"; F.DISCLAIMER on two rows (FOR EDUCATION ONLY · NOT FINANCIAL
  ADVICE / NOT AFFILIATED WITH NSE, BSE, SEBI OR ANY BROKER) from arrival; the orange arrow out LEFT at E(104) − 0.05; Veil;
  last key E(104) − 0.15. (Stage 1's PAST_RETURNS and LESSONS repeated 3+ spoken words: re-worded in the STAGE-4 BLOCK.)
- The courier keeps YOURS through VI (its code since 4C); at the turn it slides past U6 to the runner's end, as in every
  turn.

### The finale (`chapters/finale.py`)
- The turn onto U6 at `ctx.t_final` = E(104) + 0.1 (stage 1's PAYOFF[6] kept: VI · THE GUARD RAILS / SAFER PLUMBING, STEP
  BY STEP / NO GUARD RAIL FOR THE PRICE), held E + 0.55 .. E + 1.10 (zoom 0.62-0.63).
- The lift-off 433.24 -> 435.29 (= L(105) − 0.45): ONE zoom about a fixed point (16 keys, smoothstep in log zoom) to the
  whole floor at `ctx.Z_END`, centred at `ctx.END_AT`; every station's small type fades from t_go + 0.25 (Txt / Num / Tag /
  the U payoffs get a t_out; other items keep their drawing and lose their type through `items.type_out`; the J numerals
  stay). In the far view the six rows read as one route: the jute runner snaking down from the tap at the top left to the
  lessons at the bottom.
- Line 105: 1A's two tier rows glow (`Halo` with a wash: the 7 + 7 tiers on "Seven", today's tier and T+1 on "One
  business"); above the floor two small rows name them (the voice has no year): **2000 · ABOUT 7–14 DAYS** (cream) and
  **TODAY · T+1** (orange), 26 px caps, with a thin orange leader to 1A.
- Line 106: an orange **glint** (`Glint` on `runner_path_pts`, 12 px wide) runs the courier's route from 1B's tap along rows
  I-IV (broker, exchange, clearing corporation, depository) and into 4C's locker compartment (15,150, 12,570), from "tap"
  (439.16) to "in your name" (441.44 + 0.15); the compartment and its name card glow (a `Halo` with a wash) and **BENEFICIAL
  OWNER: YOU** (stage 1's OWNER_S, 4C's words; not words of line 106) is written under the floor in orange, 27 px caps.
- From L(105) + 0.1 the closing rows `F.CLOSE_ROWS` (= F.DISCLAIMER on two rows: 24 px and 21.5 px caps) at 6.2 % across,
  69 % / 73 % down. Everything is left of 54 %.

### Continuity pass (chapters 1-5, in this stage)
- Read on the render (`out/review_sheet24.jpg`, `review_stations.jpg`, `review_turns.jpg`, `review_3e.jpg`): the courier's
  codes run BUY -> NSE -> MATCHED -> CLEAR -> T+1 -> YOURS and keep YOURS through VI; rings A (4C), B (5B) and C (6C) are
  answered the same way (ring, letter, OPEN QUESTION, ANSWERED stamp); 1C's card C, 3B's falling price and SETTLEMENT SAFETY ≠
  INVESTMENT SAFETY, 5A's contract note, 5E's year planner, 4D's CAS page and 1E's LIMIT / MARKET cards come back in VI as
  the same drawings; 3E shows no wrong year beside any cycle (frames every second 204-220 s: T+5 ???? -> 2001, T+3 ???? ->
  2002, T+2 2003, T+1 ???? -> 27 JAN 2023); the 5->6 turn (U5 painted, the fold, J6's numeral, 6A) is clean.
- facts.py: a name scan finds no name bound twice in the whole file (the trap L033 hit); the earlier blocks are untouched.
- Nothing in chapters 1-5 needed a change, so no chunk of 0-358 s was re-rendered.
- Not changed, noted: in every turn the courier slides across the U board while its payoff is being painted (scene.py's
  turn path), so the payoff's last words are covered for a moment (about E + 0.6 .. E + 0.95) and read whole for about
  0.2 s before the fold; stages 1-3 built and approved it, and scene.py is not edited by film stages.

### Sound
- Effects (`finale._sound` builds the cue list from the items' own cues re-voiced by item, plus placed cues; it runs when
  `render.py --cues` calls `film.all_cues()`, after scene.py has built the courier; `make_sfx.py` synthesises the relay's
  sounds and writes `audio/sfx.wav` (24-bit PCM) and `sfx_cues_final.json`): **264 cues** after the guard: room 46 (a quiet
  morning room: a ceiling fan's slow swish over a low hum, under 600 Hz, 12 s segments every 10 s), jute 55 (the carrier
  sliding along the runner: a soft fibrous shuffle, each as long as its slide), clinklo 29 + clink 1 (the carrier set down
  on a tray: a soft steel clink in a word gap when there is one, else a duller one under 1.6 kHz that the guard checks), card
  24 (paper cards laid / lit), tick 20, pencil 16 (a page's first highlight only, the string, drawn lines), paper 14 (slips,
  flips, the calendar leaves), stamp 11 (the rubber stamp and the ink stamps), air 8 (glides with no slide under them; the
  lift-off), brush 6 (the U payoffs hand-painted), tier 6 (steel tiers laid), dab 5 (the J numerals), bird 5 (one far bird
  at the I->II, II->III and IV->V turns and twice in the end hold), rail 3 (6C's guard rails), brass 2 (the paperweight, the
  magnifier), printer 2 (5A's note unrolling, 4F's till), heavy 1 (3A's block), padlock 1 (3B), latch 1 + hinge 1 (4C's
  locker door), tear 1 (4B), clock 1 (3C's night, 11 s), drops 1 (5E's 48 receipts), patter 1 (2D's dots), tap 2 (1B's tap,
  4C's window), net 1 (6D's claim slip). **No cash-register sound anywhere; 6A-6B (the Karvy lines 86-91) are sparse and
  neutral** (gains x 0.6, at most one hit every 2 s, nothing struck: the order page's pencil, the two calendar leaves'
  paper, the carrier's slides, two soft air movements under the push-in and pull-back). The word guard (L025-L033's, ONE fixed scale for the guard and the render): 29 cues turned down, 3 left out.
- Score (`make_score.py`, made in code): a Mumbai morning commute: kalimba-like FM tines (a sine carrier with a 3:1
  modulator whose index decays in 12 ms: the thumb's attack; a faint 5.93x overtone; low-passed) playing a light, steady
  eighth-note figure over a warm pad (detuned saws through a 1.1 kHz low-pass) on Eb - Cm - Ab - Bb, a warm sub-bass on the
  downbeats and a soft shaker-like roll (ticks under 3.4 kHz) only while the carrier slides along the runner, in **E-flat
  major at 96 bpm**. Each chapter is its own section (the figure starts on Eb at the chapter's J numeral and stops at its last
  word; the turns hold the pad on Bb with a three-note pickup into the next downbeat). The arc: I light (3-4 eighths a bar),
  II-III fuller (every eighth, the sub on the downbeats), **3C's night: a clock motif** (two tines, tick ... tock, every beat,
  while the clock sweeps, 184.4-195.5 s), IV warm, V moderate, **VI level and calm under lines 86-91 and 97-99** (the pad and
  one soft tine every two bars; the pre-duck held steady and `mix_final.py`'s steady sidechain key: the ducked score
  measures -49.7 to -42.8 dB rms per second over 86-91 (std 1.2 dB, trend +0.04 dB/s) and -49.2 to -45.8 over 97-99 (std 1.2
  dB)), a gentle return under the dated rules (92-96), light under the lessons; in the finale the figure stops at the
  lift-off, a rising tine phrase over Ab, Bb under line 106, and **a warm Eb major chord (with its third) on "in your name"
  (441.44 s)**: tines, pad and sub, held, 4 dB lower after the voice, faded with the picture. Low-passed at 3 kHz (energy
  above 4 kHz: 1.6e-8 of the total); 8 dB pre-duck from 0.35 s before each line; above 650 Hz a further 20 dB under every
  word; soft words 12 dB lower; no tine in the 0.45 s before a line or near a soft word. The ducked score stem measures
  **-35.3 LUFS** under the -15 LUFS mix (felt, not followed).
- Mix (`mix_final.py`: the skill's mix_soundtrack.py imported unedited, limiter at 0.76 and the steady duck key over lines
  86-91 and 97-99): `--music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07
  --music-eq-dip 4` (L033's settings) -> **-15.0 LUFS integrated, true peak -2.4 dBTP, LRA 2.6**. Per word
  (`word_mask34.py`, voice vs score + effects at the bus gain, 1-4 kHz): **0 of 1,369 words under 8 dB**, 13 under 10 dB.
- Whisper medium.en (beam 5) on the final mix, line by line (`mix_check34.py`: mix.m4a decoded to a 16 kHz wav, read with
  soundfile, the numpy array passed to faster_whisper; lines under 0.97 also on the bare voice; `scratchpad/L034/s4/
  mix_check.json`): **mean 0.941; every line under 0.97 hears the same in the bare voice** (stage 1's phonetic list: the
  spelled letters N S E / B S E / N S D L / C D S L written back, "DeMott / DIMAT / Demod" for demat (2, 50, 58, 62, 64, 69,
  93, 96), "Carby" for Karvy (87), "SEPI" for Sebi and "pays" for paise (76, 77: the mix is better than the voice on 77), "14
  core" for crore (71), "Neat Plus" (26), "pre-opened" (19), "guardrails" (12), number spellings), except line 47's "By
  9-nut-night" (mix) vs "By 9 that night" (voice): re-tested with four windows (`line_retest34.py`), three hear "By 9 that
  night" in the mix; the word "that" keeps 50 dB (1-4 kHz) and 33 dB (200-1000 Hz) of margin over score and effects: the
  decoder's chance, not masking. **No word masked.** "paise" (76-77) and "demat" (58) sound as in the voice check.

### Render and review
- `render_final.py` (film folder, started detached with `nohup setsid`): 30 chunks of 447-466 frames, a fixed cut at frame
  10,745 (358.17 s), 1920x1080, crf 16. **Chapters 1-5 (24 chunks, 0-358.17 s) were rendered first, while chapter 6 was
  being built** (`render_final.py 3 358.17`, 3,333 s): nothing of chapter 6 or the finale can change a frame before
  L(86) − 0.45 = 358.18 s (the J6 hold's first key has every tangent 0 in the Fritsch-Carlson spline: x and focus still, y
  arriving, the zoom at a local minimum; the courier is piecewise between its own keys and waits at J6 until L(86) − 0.10;
  chapter 6's items start at 6A, outside the J6 view; the finale's fades start after E(104)). Then chapter 6 and the finale
  were copied in and the last 6 chunks rendered (`render_final.py 3`, 752 s), joined losslessly and muxed with
  `audio/mix.m4a` in one step -> **`out/final.mp4`: 13,540 frames, 451.33 s (7:31.3), 1920x1080, 30 fps, 1.61 GB**.
  **4,085 s (68 min) of rendering.** The chunks were deleted once the captioned file and the upload copy existed
  (`out/final_chunks.json` keeps the plan; `render_final.py` re-renders a missing chunk).
- Reviewed on the render (sheets in `out/`): `review_sheet24.jpg` (24 frames 9.4 ... 441.9 s), `review_stations.jpg` (1A at
  9.11 s = the thumbnail frame, 2B, 2D, 3B, 3C, 4C, 4E, 5A, 5B, 6A-6F, the end screen), `review_turns.jpg` (every U payoff and
  J numeral, U6, the lift-off), `review_3e.jpg` (3E every second 204-220 s: no wrong year beside any cycle),
  `review_captions.jpg` (the burned captions, incl. the end screen). Found: nothing that needed a re-render (6A's card,
  header and ticket and the finale's glows were fixed in the dev copy before chapter 6 rendered).
- End screen, measured (`endcheck34.py`, the right 40 %, full height, every 0.5 s from 435.342 s): only the dark beyond the
  floor: the largest local edge 6.1 luminance levels (film grain; type gives 100+), mean luminance 12.8.
- Audio on `out/final.mp4`: -15.0 LUFS, true peak -2.4 dBTP, sample peak -2.4 dBFS, flat factor 0 (no clipping); the voice
  ends at 442.07 s, the Eb chord rings under -24 dB rms, -39 dB at 450 s, -48 dB in the last half second: a clean ending.
- Captions: `burn_captions_end.py` (the skill's highlighter style, imported unedited; chunks that start in the end screen are
  centred under the floor at 30 % and kept left of 58 %; a figure is never split from its unit (lakh, crore, paise, days ...);
  "NEAT plus" in line 26's text is shown as NEAT+) -> **`out/final_captions.mp4`**; `out/captions.srt` (208 cues; the names
  and ₹ figures as script.json's text: NSE, BSE, SEBI, NSDL, CDSL, NEAT+, demat, Karvy Stock Broking, CAS, STT, T+1, paise,
  ₹1.28 lakh crore, ₹2,300 crore, ₹35 lakh). A first burn was stopped after 2 minutes to show NEAT+ (the stock chunk read
  "NEAT plus numbers and"); its pieces were deleted and the burn re-run.

### Unsure (stage 4)
- Judged without playback: the effects and the score by measurement only (levels per section, the voice band per word,
  Whisper on the mix). The tines are FM syntheses kept soft and low-passed; whether they read as a kalimba, and whether the
  room tone (a fan and a hum under 600 Hz) reads as a morning room rather than hiss, is the owner's ear
  (`finale._sound`: room gain 0.022; `make_score.py`: the instrument mix line).
- True peak -2.4 dBTP with L033's mix settings (the brief: about -1.5 to -2); raising `mix_final.py`'s limiter from 0.76 to
  about 0.80 would land near -2.0 (not done: L033's settings, as the brief asked, and the margin is on the safe side).
- **6F holds lessons 4-5** (the brief put all five lessons on 6E): so no tray is left empty in the far view and each lesson
  keeps room for its object; the header says FIVE LESSONS · 1–3 OF 5 / 4–5 OF 5. F.DISCLAIMER is on 6F's tray while line 104
  plays, NOT_ADVICE on 6E's.
- 6A's page is SEBI's order of **29 Nov 2019** (the research READ that order; it records NSE's interim report), headed SEBI ·
  ORDER · 29 NOV 2019, under a station line SEBI · INTERIM ORDER · 22 NOV 2019 (the voice: "Sebi's interim order"). The tag
  'THIS ACCOUNT': UNDISCLOSED DEMAT ACCOUNT is the research's own description of the account the quoted sentence calls "this
  account" (outside the quotation marks in the research), on a separate tag, not as the order's words.
- 6B shows NEARLY 83,000 GOT THEIRS BACK on a bar of the 95,000+ clients (no percentage typed: PTI's "nearly 90 per cent" is
  not spoken).
- The locker / window phone did not return for the 11 Nov 2024 payout rail (the four rails fill the tray); the locker's
  glow at the end of line 106 carries it.
- 6C's rail subs sit just under the rails' right-hand posts (a flange touches the last letters of COLLATERAL ONLY AS A
  'MARGIN PLEDGE' · SEBI at the right end); readable, left as is (no chunk re-rendered for it).
- The U payoffs (every turn, scene.py) are crossed by the sliding courier for a moment while they are painted; unchanged.
- The chapter titles at 5:58 and 6:46 were renamed (A 2019 SEBI ORDER, AND THE GUARD RAILS SINCE / WHAT NO FUND COVERS;
  FIVE LESSONS) so no chapter title names the firm; the description still says "the Karvy case of 2019" and "Karvy is
  described only as SEBI's orders found".

### Added in stage 4
- `chapters/ch06.py`, `chapters/finale.py` (with `_sound`), `make_sfx.py`, `make_score.py`, `mix_final.py`,
  `burn_captions_end.py`, `render_final.py` (`[workers] [upto_s|-] [from_s]`), `sfx_cues.json`, `sfx_cues_final.json`,
  `out/final_chunks.json`, `out/review_*.jpg`, `out/captions.srt`.
- `items.py`: `CalendarLeaf`, `GuardRail`, `SafetyNet`, `PathsCard`, `Halo`, `runner_path_pts`, `Glint`.
- `facts.py` STAGE-4 BLOCK (all asserted; quotes and claims checked against the research docstring): 6A `LOOP_C_CARD`,
  `K_INTERIM_S` / `K_ORDER_S`, `K_HEAD_S`, `K_PAGE_HEAD_S`, `K_PAGE_FOOT_S`, `K_QUOTE` (verbatim), `K_ACCOUNT_S`,
  `K_AMOUNT_S` / `_SUB`, `K_CLIENTS_S`, `K_POA_S` / `_SUB`; 6B `K_BACK_DAY` / `_MON`, `K_BACK_FIG_S`, `K_BACK_SUB_S`, `K_OF_S`,
  `K_BAR`, `K_FIN_DAY` / `_MON`, `K_FINAL_HEAD_S`, `K_BAN_S` / `_SUB`, `K_PEN_S` / `_SUB`, `K_FIN_SRC_S`, `K6B_HEAD_S`; 6C
  `C_HEAD_S`, `OPEN_C_HEAD_S`, `LOOP_C_Q_S`, `RAILS`, `C_SRC_S`; 6D `IPF_HEAD_S`, `IPF_FOR_S`, `IPF_FIG_S`, `IPF_PER_S`,
  `IPF_SUB_S`, `IPF_SRC_S`, `IPF_CLAIM_S` / `_SUB`, `NOTML_S`, `NOTML_SUB_S`; 6E-6F `LESSON_HEAD_S`, `LESSON_PART_S`,
  `LESSONS6`, `L1_NOTE_S`, `L1_TOTAL_S`, `L2_NOTE_S`, `L3_FOOT_S`, `L3_ROWS`, `L5_NOTE_S`, `L5_NOW_S`; the finale
  `END_THEN_S`, `END_NOW_S`, `END_OWNER_S`, `CLOSE_ROWS`; the helper `_day()`.
- Scratch helpers (copied to `tools/long_film/L034/`, README updated): `heroes34_s4.py`, `cuekinds34.py`, `stills_png34.py`,
  `vsheet34.py` (frames from a video on a sheet), `mix_check34.py`, `line_retest34.py` (one line, four windows),
  `endcheck34.py`, `measure_desc34.py`, `facts/stage4_block_s4.py`, `items/stage4_items_s4.py`; `make_meta34.py` carries the
  renamed chapter titles (a re-run also resets `thumb_t` to E(2) − 0.2 = 9.11, the value chosen).

### Rebuild (stage 4's commands)
```bash
cd /home/user/money-channel
P=films/L034_buy_a_stock; S=.claude/skills/cinematic-film/scripts
MIX="--music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4"
python3 $S/render.py --project $P --cues                       # sfx_cues.json (finale._sound builds the list)
python3 $P/make_score.py                                       # audio/score.wav (reads sfx_cues.json: the carrier's slides, 3C's clock)
rm -f $P/audio/sfx.wav                                         # the first mix: voice + score only, for the guard's stem
python3 $P/mix_final.py --project $P $MIX --stems              # audio/mix_music.wav (the ducked score)
python3 $P/make_sfx.py                                         # audio/sfx.wav (+ the word guard -> sfx_cues_final.json)
python3 $P/mix_final.py --project $P $MIX                      # audio/mix.m4a (then rm $P/audio/duck_key.wav)
nohup setsid python3 $P/render_final.py 3 > render.log 2>&1 &   # the 30 chunks, resumable; joins + muxes -> out/final.mp4
python3 $P/burn_captions_end.py --project $P --video out/final.mp4 --audio audio/mix.m4a --style highlighter \
    --out out/final_captions.mp4 --workers 3
python3 $P/burn_captions_end.py --project $P --srt-only --out out/captions.srt     # (a path relative to the project)
python3 tools/film_spec.py $P
```
(`tools/film_build.sh ... final` would drop this film's sounds, the score, the mix's steady duck key, the end-screen caption
placement, the figure / unit and NEAT+ caption fixes, and its `fetch_commons.py credits` would overwrite credits.md.)

### Thumbnail and pipeline
- Long films use no `thumb_cut`; `tools/film_thumb.py` takes a long film's frame as is (it supports only the time, so the
  tighter framings were compared as crops). Compared at 540 px wide (`scratchpad/L034/s4/thumb/thumb_cmp540.png`): (a) the
  hook frame on 1A at `thumb_t` 9.11 s (E(2) − 0.2, inside 1A's hold: sharp on the render, every figure landed, no "?"),
  (b) 4C's ownership moment at 267.6 s (the locker with the carrier inside, YOUR NAME, BENEFICIAL OWNER: YOU, ANSWERED), (c)
  tighter crops (about 1.25-1.3x) of both. **Chosen: (a)**: ABOUT 7–14 DAYS and T+1 are the two biggest things on the tray,
  the tiers compare them on one scale (ONE TIER = ONE DAY), PAID OUT TO YOUR DEMAT BY 3:30 PM reads, and the promise is
  honest (calendar days, NSE REVIEW · 2000 on screen); (b)'s type is small at phone size and busy; the crops cut ONE TIER =
  ONE DAY and the MON / TUE chips (4C's crop cuts BENEFICIAL OWNER: YOU). Nothing about Karvy, no broker or app brand.
  `thumb_t` 9.11 kept; meta.json's thumbnail note records the comparison.
- `python3 tools/film_spec.py films/L034_buy_a_stock` -> `pipeline/specs/L034_buy_a_stock.json`, `output/L034_buy_a_stock.mp4`
  (re-encoded crf 21 from the captioned master: 716 MB, 451.33 s, 1920x1080), `output/L034_buy_a_stock_thumb.png` (1440 x 810,
  1.87 MB < 2 MB: film_thumb.py shrank it; looked at full size and at 540 px), `output/L034_buy_a_stock_chapters.txt`: **15
  chapters, the first at 0:00, the shortest 14 s** (stage 1's titles, the two in chapter 6 renamed plain and neutral): 0:00
  Settlement: about 7-14 days in 2000, T+1 today · 0:24 Three questions: the holder, the bill, 2019 · 0:49 The tap: your app
  is a stockbroker · 1:03 Limit vs market; the 9:00 pre-open; open outcry · 1:39 The book: best price first, then the
  earliest · 2:03 4 crore trades a day; BSE's story · 2:39 The middle: the clearing corporation · 3:03 Overnight: T+1, from 9
  pm to 3:30 pm · 3:23 From T+5 (2001) to T+1 (2023) · 3:48 The vault: NSDL, CDSL and paper certificates · 4:14 Who holds
  your share? The beneficial owner · 4:52 The bill: a Rs 10,000 contract note · 5:31 Costs that add up, and capital gains
  tax · 5:58 A 2019 SEBI order, and the guard rails since · 6:46 What no fund covers; five lessons.
- The description as `pipeline/upload.py` `build_body(spec, chapters=<chapters.txt>, privacy="private",
  publish_at="2027-01-22T18:00:00Z")` builds it (the 15 chapters, the 2 photo credits with their licence links, the
  recreations line, the AI line, the subscribe line, 4 hashtags; `measure_desc34.py`): **3,586 bytes** (under the 4,700
  asked; meta.json's description unchanged); the localized descriptions 3,913-4,311 bytes (hi the longest). It keeps the
  sources with their dates, the rates-as-of date, the computed-figures note, "All Rs figures are nominal", the past-returns
  line and "For education only. Not financial advice. Not affiliated with NSE, BSE, SEBI or any broker." The research files
  are untouched.
- Disk: the 720p drafts `out/draft_ch0*.mp4` and the render chunks were deleted; `out/` keeps `final.mp4` (1.61 GB),
  `final_captions.mp4` (1.19 GB), `captions.srt`, the contact sheets and the review sheets.

### Checked (stage 4; final code, final timing)
- `checks34.py films/L034_buy_a_stock 355 452 0.2`: **0 findings** (the 5->6 turn, chapter 6, the turn onto U6, the
  lift-off, the end screen). `rule434.py films/L034_buy_a_stock 1 106`: only line 61's NSE sentence on its RECREATION page
  (the allowed exception). `make_beats.py`: **0 warnings**. `python3 films/L034_buy_a_stock/facts.py`: every assert passes.
  `python3 tools/noise_scan.py films/L034_buy_a_stock/out/final_captions.mp4`: **0 / 1805** windows flagged.
- `out/contact_ch06.jpg` (31 stills) and `out/contact_ch07.jpg` (the finale, 10 stills) from the final code.
- Fixed on the way (dev probes, before chapter 6 rendered): 6A's paper tag sat on the page's footer (moved up); card C's
  third line ran into SEBI · INTERIM ORDER · 22 NOV 2019 and the carrier touched the card (the card taller and shifted right,
  the station line moved to the left column, where it is wholly out of the push-in); the finale's glows on 1A and the locker
  were too faint from far away (`Halo(fill=)`: a wash over the rect; the glint 12 px wide); the sound cue list was built
  before scene.py made the courier (no jute, no clinks): `_sound` now runs when the cues are asked for.

## Done (stage 1, 29 Dec 2026)

- `facts.py`: a header (the care rules, the honesty notes), the research file's docstring VERBATIM (every source tag
  [SEBI-T1-2021] [SEBI-T0-2024] [SEBI-T0-2024b] [NSE-T0] [SEBI-RS-2001] [SEBI-T3-2002] [BS-T1-EXPL] [BS-T1-2023]
  [SEC-2024] [NSE-TS] [NSE-PREOPEN] [SEBI-CAS-2026] [NSE-CAS] [NSE-TIMINGS] [NSE-ABOUT] [ISMR-2000] [NSE-MP-DEC26]
  [NCL-ABOUT] [NCL-SGF-NOV26] [NCL-CM] [SEBI-CC] [NSDL-STORY] [NSDL-STATS] [NSDL-CAS] [NSDL-CHARGES] [SEBI-FAQ-DEP]
  [SEBI-DEMAT-2018] [SEBI-RTA-CHARTER] [BS-DEMAT-NOV26] [BS-DEMAT-100M] [BS-DEMAT-FY22] [BS-DEMAT-15CR] [BS-DEMAT-200M]
  [NSE-PR-FEB26] [BT-14CR] [NSE-STT-2026] [NSE-TXN-2026] [NSE-LEVIES] [BROKER-TARIFFS] [BUDGET-2024] [BS-BUDGET26]
  [SEBI-KARVY-2019] [PTI-KARVY-2019] [BS-KARVY-2023] [SEBI-PLEDGE-2020] [SEBI-UPSTREAM-2023] [BS-QSB-2024] [NSE-IPF-2024]
  [BS-BSE150] [BS-BSE140] [ECB] [COMMONS] [SECOND]), then **lines 233-679 of `pipeline/specs/L034_buy_a_stock_research.py`
  copied VERBATIM between the ==== markers: THE MODEL BLOCK** (SESSION, NSE_NOV26, T1_TIMELINE, SETTLEMENT_INDIA,
  NSDL, DEMAT_ACCOUNTS_M, NSE_UNIQUE_INVESTORS_CRORE, the contract-note function and NOTE_A / NOTE_B, CGT, BSE, the
  quotes, KARVY, REFORMS, NSE_IPF, ECB, the derived values, TRUE_SCALE, every assert, TITLE_IDEA / TITLE_ALTERNATES,
  LATEST, TIME_SENSITIVE, LEFT_OUT, CARE, STORY, PHOTOS; checked equal line by line by `assemble_facts34.py`). Below it
  the stage-1 FILM BLOCK (all asserted): formatters `inr()` (Indian grouping: ₹1,27,562) and `grp()`; dated source
  labels (`SRC_*`, `RECREATION`, `EXAMPLE`, `ILLUSTRATION`, `COMPUTED`, `NOMINAL`, `NOT_ADVICE`, `NOT_AFFILIATED`,
  `DISCLAIMER`, `PAST_RETURNS`, `GENERIC_APP`); the unit (`UNIT_DAY`, `UNIT_CRORE`, `THEN_LO` 7 / `THEN_HI` 14 /
  `NOW_DAYS` 1, `TIERS_DEMAT` 4.09 / 24.65); every on-screen string of chapter 1; the voice's figures for chapters II-VI,
  asserted now so later stages only lay them out (II `TRADES_DAY_S` ≈ 4 CRORE, `ADT_S` ≈ ₹1.28 LAKH CRORE, `PER_SEC_S`
  ≈ 1,800, `AVG_TRADE_S` ₹31,330, `THIRD_S`, `BSE_1875_S/_SUB`, `BOLT_S`; III `SGF_S` OVER ₹13,700 CRORE, `CLOCK` (the four
  T / T+1 times), `CYCLES` (14 / 5 / 3 / 2 / 1 with years), `T2_YEARS_S`, `US_T1_S`, `US_LAG_S`, `BBG_S`, `T0_S`; IV
  `NSDL_S`, `CDSL_S`, `DEMAT_ONLY_S`, `DEMAT_2020_S/_SUB`, `DEMAT_2026_S/_SUB`, `MULT_S`, `INVESTORS_S/_SUB`, `OWNER_S`;
  V `NOTE_ROWS` / `NOTE_ROWS_S` (the six rows of scenario A: 10.00, 10.00, 1.50, 0.63, 0.11, 15.34 = ₹37.59), `BILL_A_S`,
  `BILL_A_PCT`, `BILL_B_S` ₹69.45, `BILL_B_PCT`, `STT_S`, `DP_FLAT_S`, `FREQ_S`, `CGT_S`; VI `KARVY_S`, `FINAL_S`,
  `REFORMS_S`, `IPF_S`, `LESSONS`); `CHAPTERS` (the J boards and 1C's stops), `PAYOFF` (the U boards), `LEGEND`.
  `python3 films/L034_buy_a_stock/facts.py` re-runs every assert. (The FILM BLOCK's source is
  `scratchpad/L034/facts/film_block.py`; later stages add their blocks directly at the END of facts.py, above the
  "later stages" line, and never re-run the assembler. Scan for names already bound before adding one.)
- `script.json`: 106 lines in 6 takes (= the 6 chapters; lines 105-106 are the finale, inside take 6), `text` / `spoken`
  / `hero` / `typed` / `gap_after`, and 25 `fact_notes` (no new research, care, a source note per line group with tag,
  date and URL, the arithmetic, the chronology, left out, the pronunciation test). Lint: **0 warnings**; `beats.md` timed
  (7:31.3). Written by `tools/make_script34.py` (text / spoken / gap; do NOT re-run), hero / typed by `tools/heroes34.py`
  (lines 1-25 = what chapter 1 builds, 26-106 = stage 1's PLAN marked "PLAN": refine them), fact_notes by `tools/notes34.py`.
  **Story** (one ₹10,000 order is the thread; the order's clock only moves forward: Monday before 9 -> 9:15 -> matched ->
  9 pm -> 9 am -> 10:30 -> 3:30 pm Tuesday; history is "then vs now" asides with their years on screen when they would step
  back): THE HOOK (1-12: about 7 to 14 days to settle in 2000 (NSE's own review) vs the next business day by 3:30 today;
  one tap, at least four institutions: broker, exchange, clearing corporation, depository; one ₹10,000 order through all
  of them; **OPEN LOOP A**: "Your app shows the share. But is your app holding it?" -> IV (63-65); **OPEN LOOP B**: "Even
  with zero brokerage, buying and later selling it costs about ₹38. More than half of that is one tax." -> V (78-79);
  **OPEN LOOP C**: "in 2019, a SEBI order said one broker had moved clients' shares into an undisclosed account. What stops
  that from happening now?" -> VI (86-96); six stops) · I THE TAP (13-25: Monday before 9; the app is your stockbroker,
  SEBI-registered; as few as one share; limit vs market (NSE's definitions); pre-open 9-9:15 finds one opening price;
  normal market 9:15-3:30; the order sent to NSE; before NSE's screens (1994) open outcry, no computers to match or record;
  "Today, your order becomes one line in a very long book.") · II THE BOOK (26-39: NEAT+ numbers and time-stamps every
  order; buy vs sell; best price first, then earliest; the best buy meets the best sell; a low limit waits; anonymous;
  last November ≈ 4 crore trades a day, ≈ ₹1.28 lakh crore, ≈ 1,800 a second, our ₹10,000 ≈ a third of an average trade;
  BSE as it tells its story: banyan tree, 1875, on-line trading 1995; "matched, but not paid or delivered") · III THE
  MIDDLE (40-56: NSE Clearing becomes buyer to every seller and seller to every buyer; completes the settlement if one side
  goes under; guarantee fund over ₹13,700 crore; protects the trade, not the price; the overnight clock 9 pm / 9 am /
  10:30 / 3:30 straight to your demat; T+1 = trade day + one business day; T+5 2001, T+3 2002, T+2 2003, twenty years on
  T+2, T+1 27 Jan 2023; the US about sixteen months later; "where does your share go at 3:30?") · IV THE VAULT (57-72:
  NSDL and CDSL; NSDL coined "demat"; paper certificates, transfers far beyond two months, bad delivery; NSE's words:
  "theft, forgery, mutilation of certificates and other irregularities were rampant"; transfers only in demat today; the
  depository holds it in your demat account, in your name; you are the beneficial owner; the app is a window; benefits and
  a vote; the CAS from the depository; about 4 crore demat accounts just before the pandemic, 24.65 crore last November,
  six times; accounts are not people: about 14 crore unique NSE investors; "Now, the bill.") · V THE BILL (73-85: the
  contract note, zero brokerage, bought and sold at the same price: STT 10 + 10, stamp 1.50 on the buy, exchange + SEBI
  63 paise, GST 11 paise, DP 15.34 on the sell, about ₹38, under 0.4%; ₹20 of it STT; ₹20-or-0.1% brokerage: about ₹69;
  the DP charge is flat (1.5% of a ₹1,000 sale); four round trips a month ≈ ₹1,800 a year; tax on gains, one line;
  "fast and cheap, but is it safe?") · VI THE GUARD RAILS (86-104: SEBI's interim order on Karvy Stock Broking (Nov
  2019): ≈ ₹2,300 crore of securities of 95,000+ clients moved to an undisclosed account, misusing powers of attorney, per
  NSE's interim report; nearly 83,000 had them back by early December (PTI); final order April 2023: seven-year ban, ₹21
  crore fine; then the rules changed: margin pledges in your own demat, no client money with brokers overnight, UPI block,
  direct payout; NSE's IPF up to ₹35 lakh per claim; neither fund covers market losses; settles, not makes money; the five
  lessons; past returns; nothing here is a recommendation) · FINALE (105-106: "Seven to fourteen days then. One business day
  now. One tap, four institutions, and a share held in your name.").
  Cut from the researcher's STORY: the closing auction, optional T+0 in the voice (screen only), the Gensler quote, the
  SGF 2000 figure, NSDL's PIN-code and custody figures, the IPF corpus, the Bloomberg line in the voice (screen only), any
  company as "one share".
- **Voice: Chatterbox** (`films/_kit/voice.json`: exaggeration 0.5, cfg 0.5, temperature 0.7), lead 0.4 s, tail **9.273 s**
  (`meta.json`; set by `tools/set_tail34.py` so the end screen is exactly the last 16.0 s from `L(105) − 0.4` = 435.342 s),
  one take per chapter (each line voiced on its own, seed 1000 x id + attempt, joined with 0.65 s pauses), chapter pauses
  **2.8 s** (`gap_after` of lines 25, 39, 56, 72, 85), line 104's `gap_after` **3.6 s** (the finale's lift-off), breathing
  gaps 0.25-1.2 s. Total **451.342 s (7:31.3)**, 1,370 spoken words.
  How it was built (all logged): pronunciation test first (`tools/name_test34.py`, `scratchpad/L034/names.txt`,
  `scratchpad/L034/names/name_test.log`, small.en + medium.en beam 5): acronyms spelled with spaces in `spoken` ("N S E",
  "B S E", "N S D L", "C D S L", "S T T", "D P", "G S T", "C A S", "U P I", "P T I"; Whisper writes them back as NSE etc.);
  "Sebi" as a word (heard SEBI / Cebi); "Karvy" plain (heard Carbi / CARB: v -> b, accepted by sound); "demat", "lakh",
  "crore", "rupees", "T plus one", "Dalal Street", "pledge", "clearing corporation", "depository", "contract note" plain.
  Then `tools/film_build.sh films/L034_buy_a_stock voice` voiced all 106 lines in one run (07:41-08:38 UTC,
  `audio/chatterbox.log`, build log `scratchpad/L034/voice_build.log`): small.en, 11 lines below 0.85, every one an
  acronym written back as letters or an Indian word heard by an English model (21, 32, 38, 40, 57, 71 "NSE / BSE /
  NSDL / CDSL" for the spelled letters; 58 "DIMAT" for demat; 71 "14 core" for crore; 76 / 77 "pays" / "pais" for
  paise; 79 "STT"; 87 "Carby stockbroking" for Karvy Stock Broking). split_takes flags only line 72 ("Now, the bill.",
  9.6 letters a second: a short line with a comma pause, not a bad cut). Then `set_tail34.py` and `KEEP_TAKES=1
  tools/film_build.sh ... voice` (the same takes re-split, the narration rebuilt with the tail), then `word_times.py`
  wrote `audio/words.json`. **medium.en, beam 5, on ALL 106 lines**
  (`audio/voice_check_medium.json`, `scratchpad/L034/medium.log`): every number and every word of content heard; the remaining differences are acronyms written back as words (NSE, BSE, NSDL, CDSL, STT, GST, DP, UPI, PTI, CAS), 'Neat Plus' for NEAT plus, 'DeMott / Demod / DMAAT' for demat, 'Carby stockbroking' for Karvy Stock Broking (87), 'SEPI' for Sebi (76), '14 core' for crore (71), '63 Pays / 34 pays' for paise (76-77), 'BAT is' for 'That is' (34; the clip starts in the pause, nothing cut), 'guardrails' (12), 'pre-opened' (19): judged by sound and ACCEPTED. **Fixed after this check**: (1) the split had put two boundaries inside a line's own pause (the colon in 51 'That is T plus one: ...' and in 57 'India has two: ...'), so lines 51 and 58-60 were cut a phrase off: `audio/overrides.json` {"cut_before": {"51": 43.55, "58": 6.20, "59": 9.20, "60": 12.70}} (found from the take's silences and the medium transcripts), re-split with `KEEP_TAKES=1`; (2) line 33's 'lakh crore' was heard 'lakh, 4' (small.en) and 'lakh rupees' (medium.en): re-voiced ALONE (`tools/splice34.py 33`, seed 1000 x 33 + 10 + 3, attempt 3: small.en and medium.en both exact 'worth about 1.28 lakh crore rupees a day.') and spliced into T02 between its pauses (the first T02 is in `scratchpad/L034/takes_v1/`); then `KEEP_TAKES=1 ... voice`, `set_tail34.py` (tail unchanged 9.273), `word_times.py` (1,370 words, 82 pauses inside lines) and medium.en again on 33, 50, 51, 57-61: all content exact (33 1.00, 51 1.00, 59 1.00, 60 1.00). `audio/voice_check.json` (small.en, all 106) has line 33's splice result merged.
  **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice`
  (except with `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move.
  (`hero` / `typed` may be edited; then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project
  films/L034_buy_a_stock`.) md5 of the frozen files: `scratchpad/L034/voice_hash.txt` (and `tools/long_film/L034/`); a
  copy of the frozen script.json: `scratchpad/L034/script_frozen.json` (also `tools/long_film/L034/script_frozen.json`).
- `meta.json`: title **What Happens When You Buy a Share in India? Who Holds It?** (57 characters: the researcher's
  TITLE_IDEA, kept: the searchable phrase first, the curiosity gap "Who holds it?" paid at line 64-65 (the depository, in
  your name), true, no clickbait; the alternates were weaker: "Tap to Demat" is jargon, "14 Days to 1" mixes calendar and
  business days, "Who Holds It, and What It Costs" spends the gap), description **2,256 bytes before photo credits and
  chapters** (summary with search phrases; notes: illustrations, the example's rates as of 29 Dec 2026 with their dates,
  scenarios as published by large brokers, computed figures, calendar vs business days, all Rs figures nominal, accounts
  are not people, tax as announced 23 Jul 2024, Karvy as SEBI found, recreations; 4 short sources with dates; "Past returns
  do not predict future returns ..." and "For education only. Not financial advice. Not affiliated with NSE, BSE, SEBI or
  any broker."; 5 hashtags); as `pipeline/upload.py` `build_body` builds it with the 3 photos and the 15 chapters: **3,717
  bytes** (limit 5,000). Tags (16), localizations es / pt / hi / id / de / fr (titles 55-59 characters; Hindi in Devanagari
  with NSE / NSDL / CDSL / T+1 in Latin script), `sources` (7, with URLs), `disclaimer`, `care`, a thumbnail block (the real
  thumbnail is the hook frame: `thumb_t` = E(2) − 0.2 = 9.11 s, 1A complete; stage 4 decides and LOOKS at the png),
  `pillar` **markets**, `currency` INR, `airs`, YouTube chapters as `{"title", "line"}` (15, the first at line 1, the
  shortest 14 s: 0:00 Settlement: about 7-14 days in 2000, T+1 today (1) · 0:24 Three questions: the holder, the bill, 2019 (7) · 0:49 The tap: your app is a stockbroker (13) · 1:03 Limit vs market; the 9:00 pre-open; open outcry (17) · 1:39 The book: best price first, then the earliest (26) · 2:03 4 crore trades a day; BSE's story (32) · 2:39 The middle: the clearing corporation (40) · 3:03 Overnight: T+1, from 9 pm to 3:30 pm (46) · 3:23 From T+5 (2001) to T+1 (2023) (52) · 3:48 The vault: NSDL, CDSL and paper certificates (57) · 4:14 Who holds your share? The beneficial owner (63) · 4:52 The bill: a Rs 10,000 contract note (73) · 5:31 Costs that add up, and capital gains tax (81) · 5:58 Karvy (2019) and what changed (86) · 6:46 Guard rails, their limits, five lessons (97)), `end_screen` {start 435.342, end 451.342, after line 104}. Generator:
  `tools/make_meta34.py` (re-run after any timing change: it also measures the description).
- `photos.json` + `assets/`: 3 credited photos REUSED from `assets/photos/` (graded `natural`): **P03** a trading floor,
  New York (Bernard Gotfryd / Library of Congress, CC0; BUILT into 1F as A TRADING FLOOR, NEW YORK · NOT INDIA), **P01** the
  BSE tower (Niyantha, CC BY 2.0; planned 2E), **P02** Dalal Street (Niyantha, CC BY 2.0; planned 2E or optional). **No
  new photos**: one Openverse search (`tools/fetch_photo.py search "Bombay stock exchange building"`) hung on the API (429
  retries) and was stopped after 60 s, 29 Dec 2026 ~08:00 UTC; nothing was downloaded into the repo; the Commons leads in
  the research's PHOTOS (the CC0 BSE tower, the CC BY share certificate) remain for a later stage. Recreations R0 (the
  world), R1 (NSE's review page, 1F), R2 (chapter I's drawings). `credits.md` is a draft.
- `LAYOUT.md`: the world, the accent, the unit, the type, the geometry (the dock!), the stations per chapter (a plan for
  II-VI with the open loops, the callbacks and where each photo goes), the turns, the finale and the end screen.
- `scene.py` (the scaffold: the look, the board (`items.RelayBoard`), the caption mask (`BoardBand`, top 0.80), the U-board
  payoffs (`PaintMark` + `Flash`), the J numerals (`NumeralLit`), the turns, the courier (`items.Courier`, built LAST from
  every chapter's `ctx.hop()` and the turns' runner path), placeholders, the placeholder finale with the end-screen
  composition; `ctx.frame` puts a block's centre at 42 % down), `items.py` (this film's items; the docstring lists them;
  the generic marks copied from L033 and recoloured), `probe_ch.py` (contact sheet per chapter; `L034_PROJECT=<dir>`
  probes a scratch copy), `fonts/` (Khand SemiBold `cond`, Rajdhani Bold `fig`, Yatra One `sten`, Laila Medium / SemiBold
  `serif` / `serifb`, Space Mono Bold `mono`, Kalam `hand`; LICENSES.txt), `credits.md` (draft).
- **Chapter 1 complete**: `chapters/ch01.py`, lines 1-25. See below.

### What chapter 1 contains (`chapters/ch01.py`, row 1, running RIGHT, stations 1A..1F at x = 0 ... 27,000)

- A (lines 1-2), **frame 0** (zoom 0.86 easing to 0.90): 2000 · SETTLEMENT, **ABOUT 7–14 DAYS** (Rajdhani 250), a row of
  7 steel tiers + 7 pale dashed tiers (ONE TIER = ONE DAY, orange tag top right), the scale's **7** and **14** turn orange
  on "seven" and "fourteen"; CALENDAR DAYS · ACCOUNT-PERIOD SETTLEMENT · NSE REVIEW · 2000; below, TODAY: ONE tier (lit
  orange on "Today"), **T+1** (orange, 300), ONE BUSINESS DAY, PAID OUT TO YOUR DEMAT BY 3:30 PM (lit on "three thirty"),
  NSE CLEARING · DIRECT TO CLIENTS SINCE 11 NOV 2024; MON (YOU BUY) -> TUE (SHARES IN) chips, IF NEITHER IS A HOLIDAY.
  Everything but the lights is on screen at t = 0. `meta.json` `thumb_t` = 9.11 s proposed.
- B (3-6) ONE TAP: a GENERIC phone (order ticket: BUY · ₹10,000 · LIMIT | MARKET · an orange BUY button) tapped on "tap"
  (ripple); A GENERIC APP · NO REAL BROKER; ONE TRADE · FOUR HANDS (lit on "four") over four numbered cards BROKER / YOUR
  APP, EXCHANGE / NSE, CLEARING CORPORATION / NSE CLEARING, DEPOSITORY / NSDL / CDSL, laid out pale on arrival and lit on
  their words in line 5, linked by small orange arrows; ONE ORDER · ₹10,000 · BUY lights on "ten-thousand", FOLLOWED TO
  THE END; **the courier (the tiffin carrier, coded BUY) appears on the dock on "order"**.
- C (7-12) three OPEN QUESTION cards with letter roundels: A THE APP SHOWS IT. / DOES THE APP HOLD IT? / ANSWERED AT STOP
  IV (lit on "holding"); B ZERO BROKERAGE, YET ≈ ₹38 / OVER HALF IS A SINGLE TAX / ANSWERED AT STOP V (on "thirty-eight");
  C 2019 · SEBI ORDER: A BROKER MOVED / CLIENTS' SHARES. WHAT STOPS IT NOW? / ANSWERED AT STOP VI (on "undisclosed");
  right, THE ROUTE · SIX STOPS: I TAP ... VI GUARD RAILS lit on their words in line 12, with rings A, B, C beside IV, V, VI.
  **Stages 3-4 re-draw rings A / B / C when they answer** (`items.Ring` r 62, width 10, + the letter in `sten` 92).
- D (13-16) a steel clock at 8:55 (minute hand orange on "nine"), MONDAY (Yatra One) · BEFORE 9:00 AM; the generic app
  again; YOUR STOCKBROKER · SEBI-REGISTERED FIRM (on "stockbroker"); 1 SHARE · MARKET LOT IN DEMAT · NSE TRADING SYSTEM
  PAGE (on "one").
- E (17-21) LIMIT · YOU NAME THE PRICE (on "limit"), MARKET · BEST PRICE ON OFFER, NOW (on "market"), NSE'S DEFINITIONS;
  the trading day on ONE scale (`items.DayStrip`, 9:00 AM -> 3:30 PM): the pre-open sliver lights orange on "pre-open" and
  is magnified above (PRE-OPEN 9:00–9:15, ORDERS IN · 9:00–9:10, MATCH · BUFFER · TO 9:15), the normal market fills on
  "normal" (NORMAL MARKET 9:15–3:30), the source line; TO THE EXCHANGE · NSE (on "N S E"); the courier slides off on
  "sends", re-coded NSE, and waits on 1F's dock.
- F (22-25) 1994 (Rajdhani 300) · NSE BEGINS SCREEN TRADING (on "nineteen") · NSE · ABOUT NSE · UPDATED 1 SEP 2026; P03
  pinned (brass tacks) with A TRADING FLOOR, NEW YORK · NOT INDIA and its credit; NSE'S MARKET REVIEW · 2000: the open-outcry
  sentence on a RECREATION page, highlighted on "outcry" and "match"; NEXT STOP: THE BOOK (on "book"); the orange arrow
  out right along the runner at E(25) − 0.05; the tray sinks back (Veil 0.30). Last key E(25) − 0.15.
- Then scene.py's turn: the payoff is painted onto U1 at E(25) + 0.30 (I · THE TAP / YOUR APP = A SEBI-REGISTERED BROKER /
  ORDER SENT TO THE EXCHANGE, the last line in orange Yatra One), held, the camera and the courier follow the runner's fold
  down to J2 (II · THE BOOK · THE EXCHANGE MATCHES), whose numeral is re-painted orange at L(26) − 0.30; chapter 2 lands
  on 2A (a placeholder until stage 2).
- Checked (final code, final timing, words.json): `out/contact_ch01.jpg` (frame 0 and a still per line), `out/strips_ch01.jpg`
  (A->B, B->C, C->D, D->E, E->F: 8 frames each; F->U1->J2->2A: 12 frames: every glide shows the runner, the next tray and
  the courier sliding; the turn shows the payoff painted, the fold, J2 and 2A), 1080p sheets of every station
  (`scratchpad/L034/s_*.jpg`), the 720p draft with voice **`out/draft_ch01.mp4`** (0-100.5 s) and frames pulled from it at
  the hit words (`out/draft_ch01_frames.jpg`). `tools/checks34.py films/L034_buy_a_stock 0 97 0.2` finds **nothing** (no
  text closer than 5 % to a side or 7 % to the top in a hold, nothing readable under the 74 % line, no text under 20 px
  caps at 1080p, no overlaps); `make_beats.py` 0 warnings; `rule434.py ... 1 25` finds nothing.
  Fixed after the passes: the ghost tiers were invisible on the steel (now a darker dashed outline with a faint fill); the
  tiers were small (now 170 x 270); 1A's right half was empty under row 1 (the MON -> TUE chips); the chips' subs were under
  20 px (now notes under the chips); the phone's LIMIT / MARKET under 20 px (bigger); 1B's cards appeared only on "four"
  (half-empty arrival: now laid out pale on arrival, the header lights on "four"); 1F's photo ran into 1994 and its note,
  the page's last line ("or recording of trades.") was cut, its header ran off the page, NEXT STOP collided with the 1994
  line (all re-laid: photo lower and smaller, page taller with set leading, short header NSE'S MARKET REVIEW · 2000, NEXT
  STOP as a lit line under the page); the photo credit touched the 5 % edge (shorter); 1B's app note sat under the 74 %
  line; rule 5: the six stop cards drop "THE" (the narrator names them), the pre-open source no longer repeats "pre-open
  session"; the caption mask drew Kota stone beyond the floor in the far view (RelayBoard.base now draws the dark and clips
  to the floor).

## Unsure (stage 1)

- **The look**: THE RELAY (Kota stone, a jute runner, steel trays, a tiffin carrier) is new for the channel and carries the
  film's idea (one order handed on and delivered to one named place by the next day). The narrator never says "tiffin":
  the picture carries it. Close up every station is a steel tray with paper cards, so the holds are calm and similar:
  later stages should vary what lies ON the trays (photos, pages, the generic locker, the contract note, tier stacks,
  clocks, a magnifier) and let the courier do something at the key moments (deliver into the locker at 4C; the bill
  opened tier by tier at 5A could use the carrier's three tiers). The owner may want to look at frame 0 and a turn.
- **Orange** as the one accent ("dabba-code orange") reads well on the steel and the stone; it is never used as a loss /
  gain colour.
- **Photos**: only 3 reused ones (the brief asked for about 3-6); Openverse hung on one search. No photo of the BSE ring,
  NSDL, a certificate or a demat statement (the PHOTOS leads remain: the CC0 BSE tower on Commons, the CC BY "Best share
  certificate" (a real company's certificate: if used, only as "an old share certificate", no year, credited)).
- **P03** is a New York floor used to show what open outcry looked like; it is labelled A TRADING FLOOR, NEW YORK · NOT
  INDIA right under it while the voice speaks of India's exchanges (lines 23-24). If the owner prefers no foreign photo
  there, 1F can lose it (the page carries the fact).
- Line 16 ("Since shares went electronic, you can buy as few as one.") rests on NSE's "the market lot of these shares is
  one" (demat) and SEBI's FAQ ("even one share can be traded"); line 17-18's order types are NSE's definitions in plain
  words. Line 24 paraphrases the ISMR sentence shown on the page.
- **paise** (lines 76-77) was heard "pays" / "pais" by both Whisper models: an English model's spelling; see the voice
  notes above. Stage 4 should listen once in the mix.
- Word count 1,370 spoken words (the brief: about 1,250-1,450); length 7:31.3 (target 7-9 min). Stage loads: stage 2
  (II-III) 409 words / 126 s; stage 3 (IV-V) 393 words / 127 s; stage 4 (VI + finale) 261 words / 83 s + the sound,
  render and pipeline work. Stage 1 (I) 307 words / 96 s.
- `thumb_t` 9.11 s is proposed (1A complete, inside its last hold); stage 4 decides on the render.

## Done (stage 2, 29 Dec 2026): chapters II-III

- `chapters/ch02.py` (row 2, y 4,200, travelled LEFT: 2A..2F at x = 27,000 ... 0) and `chapters/ch03.py` (row 3, y 8,400,
  RIGHT: 3A..3F at x = 0 ... 27,000); each module's docstring lists its stations. All six trays of each row are used, every
  station is laid out on arrival (pale labels, "?" figures, ghost tiers, dotted tally), and each calls `ctx.hop`. **The
  stage-1 review's note (too many "cards on a steel tray") drove the design: the holds are real objects on the trays**
  (paper order slips that fly in, pile up and are stamped by a rubber stamp from its ink pad; the orange string tying the
  best buy to the best sell; a slip held down by a brass paperweight; BUYER / SELLER cards flipped face down; a 1,800-dot
  tally filling at the true average rate; a dried banyan leaf; a heavy NSE CLEARING block set down between the parties; a
  padlocked strongbox that opens; a falling price stamped NOT COVERED; 1D's clock swept overnight while the tray darkens
  and relights; tiers shrinking on 1A's scale; a cloth tape at true scale); cards are kept for labels and sources.
  **Camera moves that reveal**: 2A pushes in on the stamp (zoom 1.35) while "numbers and time-stamps" is spoken and pulls
  back as the slips split into the two sides; 3C pushes in on the clock (zoom 1.70) while its hands spin through the night
  and pulls back on "final" to reveal TUE 9:00 AM · FINAL OBLIGATIONS lit. Both push-ins are framed so every text is
  wholly in or wholly out (checks clean).
- **The courier** is re-coded MATCHED at 2B (on "matched"), CLEAR at 3A (as the NSE CLEARING block lands) and T+1 at 3C
  (on "paid"), each with an orange ping at the dock. `ctx.tags` now ends with T+1 (stage 3: DEMAT / YOUR NAME in IV).
- `facts.py` **STAGE-2 BLOCK** (after stage 1's FILM BLOCK, above the "later stages" line; the MODEL BLOCK and stage 1's
  block and asserts untouched: facts.py's first 949 lines are byte-identical to stage 1's; a copy of the block is in
  `tools/long_film/L034/facts/stage2_block_s2.py`): every on-screen string of chapters 2-3 not already in stage 1's block,
  each computed and asserted: `NEAT_S`, `STAMP_RULE_S` (asserted against the research docstring: "numbered and time-stamped
  on receipt"), the GENERIC EXAMPLE book `SLIPS` (side, price, number, time; our ₹10,000 = 100 × ₹100.00 asserted; numbers
  and times in order of receipt; `BUYS_SORTED` / `SELLS_SORTED` by price-time priority, the best buy = ours, the match at
  ₹100.00), `RULE1_S` / `RULE2_S` + subs (RULE2_SUB quotes NSE "the order that is entered first", asserted), `LOW_LIMIT`
  ₹98.50 < `NEXT_SELL` ₹100.10, `ANON_*` ("an anonymous order driven system", ISMR 2000, asserted), 2D's labels, `GRID_N`
  = round(trades_per_second, -2) = 1,800 = 60 × 30, `THIRD_FRAC` = 10,000 / 31,330 and `THIRD_NOTE_S` (COMPUTED), BSE's
  strings (`BSE_HEAD_S` AS TOLD BY BSE, `BSE_MID_S`, `BSE_1875_DAY` / `_ASSOC` split from stage 1's sub, `BOLT_DAY_S`,
  `BOLT_SUB_S`, `BSE_SRC_S`, P01's label and credit), 2F's, 3A's (`NOV_QUOTE_S` asserted inside `NOVATION`, `NOV_SRC_S`),
  3B's (`SGF_OVER_S` / `SGF_FIG_S` split from `SGF_S`, `SGF_NOTE_S` ALL SEGMENTS, `SAFETY_S` = `LESSONS[4]`, `PRICE_PTS` a
  shape only), 3C's (`CLOCK_START_MIN` 3:30 PM, `CLOCK_MIN` asserted against `T1_TIMELINE`, `CLOCK_ROWS`, `NCL_SRC_S`), 3D's,
  3E's (`CYCLE_*`, `PHASED_S` from `T1_FIRST_PHASE`, `T2_YEARS_NOTE`, `AXIS_YEARS`), 3F's (`TAPE_DAYS` 487, `TAPE_TICKS`
  computed month by month, `US_LAG_NOTE`, `BBG_Q_S` / `BBG_SRC_S` split from `BBG_S`, `WHERE_S`, `US_HEAD_S`).
  `python3 films/L034_buy_a_stock/facts.py`: every assert passes.
- **New items** in `items.py` ("stage-2 items" at the end; listed in its docstring): `Slip`, `Stamper`, `Twine`,
  `Paperweight`, `FaceCard`, `DotGrid`, `Bar`, `BanyanLeaf`, `StrongBox`, `PriceSketch`, `InkStamp`, `ClockKeys`,
  `NightVeil`, `ClearBlock`, `MonthTape`, `TickBox`, `StepLabel`, `TierSteps`. Moving items give `texts_for_check(res, t)`
  (see the patched checks below). Stage 1's items, `scene.py`, `ch01.py` and the kit are unchanged.
- `script.json`: hero / typed of lines 26-56 rewritten to what is built (`tools/long_film/L034/heroes34_s2.py`: asserts id
  / text / spoken / gap_after of all 106 lines against the frozen copy and that nothing outside 26-56 changes; checked by a
  diff: only hero / typed of 26-56 differ). `make_beats.py`: **0 warnings**, 7:31.3. The voice files are untouched (md5 of
  `audio/words.json`, `timing.json`, `narration.m4a` as in `voice_hash.txt`).
- `photos.json`: P01 marked USED in 2E; P02 noted as not used in I-III (still available); recreations **R3** (chapter II's
  drawings) and **R4** (chapter III's drawings). `credits.md` (draft) updated the same way. No photo searches.

### What chapter 2 contains (II · THE BOOK, lines 26-39)

- A (26-27) NSE · NEAT+ (source NSE · TRADING SYSTEM PAGE · UPDATED 28 FEB 2024 top right): GENERIC EXAMPLE slips fly in
  from upstream and pile up in the middle; a rubber stamp flies from its ink pad, presses each slip's receipt stamp (#0411 ...
  #0426, 09:15-09:17) and goes back to the pad; the camera pushes in on the stamp from "numbers" and pulls back for line 27;
  EVERY ORDER TIME-STAMPED ON RECEIPT lights on "time-stamps"; EXAMPLE ORDERS · NO REAL COMPANY; on "Buy orders" the four BUY
  slips slide into the left column (in arrival order: "line up"), on "sell orders" the SELL slips into the right; orange
  chalk loops round each column. Our order is the slip BUY · YOURS ₹100.00 #0417.
- B (28-29) NSE · PRICE-TIME PRIORITY: the same book; on "price" both columns re-sort best price first (buys highest,
  sells lowest; rule card 1 BEST PRICE FIRST · BUY: HIGHEST · SELL: LOWEST lights), the two ₹100.00 buys still the wrong way
  round; on "same" both light, their stamps are ringed and on "earlier" the earlier (#0417, YOURS) moves ahead (rule card 2
  SAME PRICE? EARLIEST STAMP FIRST · 'THE ORDER THAT IS ENTERED FIRST' · NSE); BEST BUY / BEST SELL on their words; on
  "matched" the orange string ties the two top slips (knot; MATCHED tag); the courier re-coded MATCHED.
- C (30-31) LOWEST SELL NOW (SELL ₹100.10); a BUY · LIMIT slip at ₹98.50 slides in under it (1E's LIMIT, again); BELOW THE
  LOWEST SELL lights on "low"; on "waits" the slip is set aside and a brass paperweight comes down on its left end; IT
  WAITS. Right: ANONYMOUS ('AN ANONYMOUS ORDER DRIVEN SYSTEM' · NSE, 2000) lights on "anonymous"; BUYER and SELLER cards (a
  title and a blank NAME line: never a person) light on their words and flip face down on "never" ('?' HIDDEN); NEITHER
  SIDE SEES THE OTHER'S NAME.
- D (32-35) ONE DAY AT NSE · NOV 2026 · CASH MARKET · DAILY AVERAGES (NSE MARKET PULSE · DEC 2026 (NOV 2026 DATA)): a paper
  day sheet, TRADES ≈ 4 CRORE on "four", TURNOVER ≈ ₹1.28 LAKH CRORE on "one" ("?" until then); right, a TRUE-SCALE tally of
  60 × 30 = 1,800 dots filling in exactly one second from "eighteen" (the newest dots flash orange): ≈ 1,800 A SECOND ·
  AVERAGE, 9:15–3:30 · COMPUTED · 1 DOT = 1 TRADE; bottom left, AVERAGE TRADE · ₹31,330 and OUR ORDER · ₹10,000 as two bars on
  one scale, ≈ 1/3 on "third", COMPUTED · ₹10,000 ÷ ₹31,330 appearing with it.
- E (36-38) AS TOLD BY BSE (orange tag); P01 pinned with brass tacks (BSE TOWER, DALAL STREET, MUMBAI · PHOTO: NIYANTHA · CC
  BY 2.0); a timeline on a jute string with three brass tacks: MID-1800s (lands on "mid") · BANYAN TREE · WHERE BROKERS MET
  (lit on "banyan", a dried banyan leaf set down), 1875 · 9 JUL 1875 (on "eighteen seventy-five") · BROKERS' ASSOCIATION (on
  "association"), 1995 · 14 MAR 1995 (on "nineteen ninety-five") · BOLT · BSE'S ON-LINE SYSTEM (on "launched"); BUSINESS
  STANDARD · 9 JUL 2015 & 18 JUL 2025.
- F (39) YOUR ORDER · ₹10,000: the matched pair (BUY · YOURS #0417 over SELL #0419, tied, MATCHED tag); a paper docket of
  three tick boxes: MATCHED (ticked on "matched"), PAID? (on "paid"), DELIVERED? (on "delivered"); the orange arrow out LEFT
  at E(39) − 0.05; Veil 0.30; then scene.py's turn (U2 painted with stage 1's `PAYOFF[2]`, the fold down to J3).

### What chapter 3 contains (III · THE MIDDLE, lines 40-56)

- A (40-42) 1B's card 3 again (3 · CLEARING CORPORATION · NSE CLEARING, lit on "clearing"); BUYER · YOU and SELLER cards
  face down, tied by the orange string; on "N S E Clearing" a heavy steel block NSE CLEARING · THE CLEARING CORPORATION is set
  down between them (a small shake), the direct string falls away and two strings tie each party to the block; the courier
  re-coded CLEAR; BUYS FROM ALL SELLERS (on "buyer to every seller") and SELLS TO ALL BUYERS (on "seller to every buyer")
  light under the strings, the block's edge lit; on "goes under" the seller's card fades out of a dashed outline and its
  string with it; IF A SIDE FAILS: THE TRADE STILL SETTLES on "steps"; a tick on the buyer's string on "completes";
  'STANDS AS COUNTER PARTY FOR ALL TRADES' · NSE REVIEW 2000 · ON NSCCL, NOW NSE CLEARING.
- B (43-45) CORE SETTLEMENT GUARANTEE FUND · NSE CLEARING · ALL SEGMENTS · NOV 2026: a steel strongbox (lid CORE SGF) with a
  brass padlock; the lock opens on "sits" and drops away, the lid swings up on "guarantee"; inside, a paper slip OVER ·
  ₹13,700 CRORE (lands on "thirteen"; its orange edge lights on "trade"); SETTLEMENT SAFETY ≠ INVESTMENT SAFETY across the
  tray on "not"; right, a share price on a paper card (ILLUSTRATION · NO REAL COMPANY: a shape, no axis values) whose fall is
  drawn on "falls" and bracketed in orange; NOT COVERED stamped on "cover".
- C (46-50) MONDAY (TUESDAY from "Tuesday") · NSE CLEARING · SETTLEMENT PAGE · 10 MAR 2026; 1D's clock drawing, big (r 450),
  with a MON / TUE day window (between 4 and 5 o'clock, clear of the hands at 9:00, 10:30 and 3:30); its hands sweep from MON
  3:30 PM (the close) to 9:00 PM on "nine that night" while the tray darkens (`NightVeil`, under the type); MON 9:00 PM ·
  PROVISIONAL OBLIGATIONS lands; the camera pushes in on the clock while its hands spin through the night (the window turns
  TUE at midnight) to 9:00 AM on "Tuesday" as the tray relights; pull back on "final" to TUE 9:00 AM · FINAL OBLIGATIONS;
  TUE 10:30 AM · SELLER'S SHARES IN on "ten"; TUE 3:30 PM · PAID INTO YOUR DEMAT · DIRECT FROM NSE CLEARING · SINCE 11 NOV
  2024 on "three" (the times are "?" until spoken); the courier re-coded T+1 on "paid".
- D (51) ONE TIER = ONE DAY; T+1 (lands on "one") = two of 1A's tiers drawn at twice the size, MON · TRADE DAY lit orange on
  "trade" + TUE · +1 BUSINESS DAY on "business"; an arrow to 1D's clock at 3:30 (window TUE): TUE 3:30 PM · SHARES IN YOUR
  DEMAT · IF NEITHER IS A HOLIDAY.
- E (52-54) INDIA'S SETTLEMENT CYCLE · ONE TIER = ONE DAY · NSE REVIEW 2000 · SEBI · BUSINESS STANDARD; 1A's EXACT tiers
  (170 x 270, 14 px gap): 2000 · ABOUT 7–14 DAYS · CALENDAR DAYS (7 tiers + 7 pale) as the reference; below, one row of 5
  ghost tiers that fills and shrinks on its words: T+5 on "five" (2001 on "two thousand one"), T+3 (2002), T+2 (2003), T+1
  on "one" (the one tier orange; 27 JAN 2023 on "January"; PHASED IN FROM 25 FEB 2022 from "Step"); dropped tiers turn back
  into ghosts; the year (a dim "????") waits for its own word; BUSINESS DAYS AFTER THE TRADE; a year axis 2000-2023 at true
  scale (dots lit per step), its 2003-2023 span bracketed on "twenty": 20 YEARS ON T+2 · COMPUTED · 2003–2023.
- F (55-56) T+1 · INDIA, THEN THE US: a cloth tape at TRUE SCALE in days from 27 JAN 2023 (INDIA · T+1) to 28 MAY 2024 (US ·
  T+1; the date "?" until "United"), month ticks, 1 JAN 2024 marked, brass tacks at both ends; bracketed above: ≈ 16 MONTHS
  LATER on "sixteen", COMPUTED · 487 DAYS · SEC · 21 MAY 2024 appearing with it; 'THE SECOND MARKET AFTER CHINA' · BLOOMBERG VIA
  BUSINESS STANDARD · 24 JAN 2023 as an attributed note (never "first"; optional T+0 left out: no room without clutter);
  1D's clock at 3:30 (minute hand orange on "three") and WHERE DOES IT GO AT 3:30? on "where"; the orange arrow out RIGHT;
  Veil 0.30; then scene.py's turn (U3 painted with `PAYOFF[3]`, the fold down to J4, the ch4 placeholder's 4A).

### Checked (stage 2; final code, final timing)

- `out/contact_ch02.jpg` (24 stills: one per line + the stamp push-in, the split, the sort, the tie, the paperweight, the
  flip, the dots, the leaf) and `out/contact_ch03.jpg` (28 stills: + the block landing, the seller going under, the lid,
  the fall, the night, the push-in on the clock, the cycle steps, the tape); 1080p sheets of every station and close-ups
  (the clock window, the bars, the cycle labels); strips `out/strips_ch02.jpg` (the 1->2 turn, every glide of II, the 2->3
  turn) and `out/strips_ch03.jpg` (the block, the strongbox, the night and the push-in, every glide of III, the 3->4 turn
  into the ch4 placeholder): every glide shows the runner, the next tray and the courier sliding; the turns paint U1 / U2 /
  U3 and re-paint J2 / J3 / J4 cleanly.
- 720p drafts with the voice: **`out/draft_ch02.mp4`** (96.5-158.6 s, 1,863 frames in 304 s on 3 workers) and
  **`out/draft_ch03.mp4`** (156.5-229.2 s, 2,181 frames in 375 s), and frames pulled from them 0.4 s after every hit word
  (`out/draft_ch02_frames.jpg`, 18; `out/draft_ch03_frames.jpg`, 28): every hit lands on its word. One tight moment: 2F's
  DELIVERED? lights on "delivered" (156.16 s), 0.35 s before the camera starts the turn (the word comes at the line's end).
- `tools/long_film/L034/checks34.py films/L034_buy_a_stock 0 229 0.2`: **0 findings** (EDGE / LOW / SMALL / OVER, chapters
  1-3 and the turns). `rule434.py films/L034_buy_a_stock 1 56`: **nothing**. `make_beats.py`: 0 warnings.
  `python3 films/L034_buy_a_stock/facts.py`: every assert passes.
- Fixed after the passes: the stamp was hidden under the stamper between hits (it now flies back to its pad each time);
  the YOURS / LIMIT corner tags overlapped the slip above (now an orange word after the side: BUY · YOURS); the paperweight
  hid LIMIT (now on the slip's left end); 2C's source ran off the tray (re-worded and moved); 2D's ≈ 1/3 sat on the bar's
  outline and the bottom notes collided (re-laid; the OUR ORDER bar is its own length on the same scale); the strongbox's
  open lid covered the fund's note (opens to 100°); the clock's day window sat under the minute hand at 3:30 (moved between
  4 and 5 o'clock) and its type was under 20 px on the small clocks (bigger window); 3E showed T+3 beside 2001 for a moment
  (the year now waits as a dim "????"); mono type on the slips was 19.9 px (now 66); rule 5: RULE2 ("SAME PRICE: THE EARLIER
  ONE" typed "same price, the earlier") re-worded; make_beats flagged AS BSE TELLS IT against the caption "As BSE tells its
  own story" (now AS TOLD BY BSE); figures that are not spoken but derived (487 DAYS, ₹10,000 ÷ ₹31,330) appear with their
  word instead of being laid out early.

### For stage 3 (and 4), from stage 2

- **Timing unchanged** (the voice is final). Chapter 4 starts at L(57) = 228.39 s; the 3->4 turn lands on J4 at L(57) − 0.45
  and the chapter's first key is due at L(57) + 0.45 .. 0.55 on 4A (x 27,000, y 12,600: row 4 travels LEFT, the dock is the
  tray's TOP-LEFT corner).
- **The courier's codes so far**: BUY (1B) -> NSE (1E) -> MATCHED (2B) -> CLEAR (3A) -> T+1 (3C). IV can re-code it on
  delivery (e.g. DEMAT or YOURS at 4C) and could open it there (no item does that yet: `items.draw_tiffin` draws it shut).
- **Callbacks now on screen**: (a) 2A-2F's slip **BUY · YOURS ₹100.00 #0417** (`items.Slip`) is our order's paper: 4C or 5A
  can show it again (e.g. clipped to the contract note); (b) **1D's clock with a day window** (`items.ClockKeys`, keys in
  minutes from Monday 0:00; days=("MON", "TUE")): 4C can open on TUE 3:30 PM (= `F.CLOCK_MIN[3]`), the payout moment; (c) the
  **orange string** (`items.Twine`) and the **NSE CLEARING block** (`items.ClearBlock`); (d) **SETTLEMENT SAFETY ≠ INVESTMENT
  SAFETY** (3B) returns in VI with the IPF (lines 97-99) and as lesson 5 (`F.LESSONS[4]` = `F.SAFETY_S`); (e) 3E's
  **TierSteps** on 1A's exact tier (the finale's "7 to 14 days then, one business day now" can light 1A and 3E); (f) the
  1,800-dot **DotGrid** and the **Bar** pair (one scale) suit IV's accounts vs people and V's ₹10,000 vs ₹37.59 (a sliver
  on one scale, then a magnifier); (g) **StrongBox** / **TickBox** / **InkStamp** / **MonthTape** / **StepLabel** are reusable
  (a locker, a CAS check, a RECREATION stamp, dated rates).
- Rule 5 habits from stage 2: never type "to your demat" / "the trade day" / "on-line trading" / "if one side" /
  "completes the settlement" while the voice says them; split a phrase or re-word it (PAID INTO YOUR DEMAT, +1 BUSINESS DAY,
  BOLT · BSE'S ON-LINE SYSTEM, IF A SIDE FAILS: THE TRADE STILL SETTLES). make_beats also compares typed strings with the
  CAPTION text (not only the spoken words): AS BSE TELLS IT was caught that way.
- Checks: `checks34.py` / `checks_lib.py` (and so `rule434.py`) were PATCHED to pass the time to `texts_for_check(res, t)`
  when an item takes it; write moving items that way (a slip in a pile reports nothing while covered: `Slip(hide=[...])`).
- New sound-cue kinds from stage-2 items for stage 4: 'stamp' (the rubber stamp, 0.22 per hit; InkStamp), 'slide' (slips,
  card flips, the strongbox lid), 'drop' (paperweight, the NSE CLEARING block), 'click' (padlock), 'pencil' (string, price
  line), 'ticks' (the dot tally), 'tick' (bars, cycle steps), 'pop' (tick boxes), 'clock' (3C's overnight sweep:
  `ClockKeys(cue=(t, dur))`, 184.4 s for about 11 s). Good fits: a soft rubber-stamp thump, paper slides, a brass clunk for
  the paperweight, a heavy steel set-down for the block, a padlock click, a clock tick under 3C's night.
- Speed: a 16-28-still contact sheet takes about 5-8 s; the 720p drafts ran on 3 workers (see the logs in
  `scratchpad/L034/draft_ch02.log`, `draft_ch03.log`).

### Unsure (stage 2)

- **2A shows the book filling in arrival order and 2B sorts it** (price first, then the earlier stamp). NSE's real book
  is always in price-time order and matches on arrival; the picture follows the narration's order (line up, then price,
  then time, then match). The slips are labelled EXAMPLE ORDERS · NO REAL COMPANY. The owner may prefer 2A's columns sorted
  from the start.
- **The example's times** (09:15-09:18) put our order at 9:16 on Monday, although 1D says the tap was before 9:00 (an
  order can wait in the app and enter after the open): an illustration, not a claim; the slips carry EXAMPLE ORDERS.
- **AS TOLD BY BSE** replaces the brief's AS BSE TELLS IT (make_beats flagged the latter against the caption "As BSE tells
  its own story"); same attribution, the dates as facts.py gives them, P01 credited.
- **3A shows the SELLER failing** ("if one side goes under"): the seller's card fades and the trade still settles for the
  buyer; either side could be the one; the card is anonymous.
- The **NightVeil** darkens the tray to 42 % at night: the labels stay bright (they are above it); on a dim screen the night
  may read a little grey rather than dark.
- **Optional T+0** (`F.T0_S`) is not shown in 3F (the tray was full; it is optional in the brief). P02 is not used.
- The **strongbox** lid opens to 100° (its lining shows as a dark strip above the box): a stylised top view.

## Done (stage 3, 29 Dec 2026): the 3E fix, chapters IV-V

- **The 3E fix (job A, first)**: `out/contact_ch03.jpg` (made at 09:38:00, before stage 2's last ch03.py write at 09:38:27)
  showed "T+1 2003" at 216.5 s; the final stage-2 code and `out/draft_ch03.mp4` already showed a dim "?? JAN ????" there.
  To match the brief exactly the year label now waits as a dim **"????"** from every step until its own year is spoken
  (`chapters/ch03.py` 3E: steps 2001 on "two thousand one", "????" from T+3, 2002, "????" from T+2, 2003, "????" from T+1
  (216.32), **27 JAN 2023 on "January" (217.59)**). Re-probed every 0.25 s from 204 s to 220 s with
  `tools/probe3e34.py` (prints the cycle and year label at each step + a crop sheet `scratchpad/L034/p3e.jpg`): **no wrong
  year at any step**; `checks34.py ... 203 222 0.2`: 0 findings; `out/contact_ch03.jpg` re-made from the final code. The
  ch03 draft was not re-rendered (the change only swaps a placeholder string; the 720p draft already had no wrong year).
- `chapters/ch04.py` (row 4, y 12,600, travelled LEFT: 4A..4F at x = 27,000 ... 0) and `chapters/ch05.py` (row 5, y 16,800,
  RIGHT: 5A..5F at x = 0 ... 27,000); each module's docstring lists its stations. All six trays of each row are used, every
  station is laid out on arrival (pale labels, "?" figures, dashed outlines), each calls `ctx.hop`. Real objects again (locker
  cabinets whose door opens, a certificate stamped and torn, an envelope a page slides out of, tiers, a contract note that
  unrolls and inks in row by row, a magnifier, a year planner that receipts fly into, a steel ruler, tick boxes); cards only
  for labels and sources. **Camera moves that reveal**: 4D pushes in on the CAS page as it lands (zoom 1.30) and pulls back
  on "shows" to reveal NSDL's quote lit; 5B pushes in on the bill's 12-px sliver at the end of the true-scale ₹10,000 bar
  (zoom 1.80) while "about ₹38: under 0.4%" is spoken and pulls back as the magnifier is set down and the bill is drawn
  magnified. Both are framed so every text is wholly in or out (checks clean).
- **The courier**: arrives T+1 at 4A; at 4C it slides off the dock INTO the opened locker compartment on "in your name"
  (`ctx.extra_keys`: dock 258.56 -> inside 259.16, inside until 267.85) and is **re-coded YOURS** (258.98, orange ping);
  it leaves the locker at 267.85 as the camera starts to glide and reaches 4D's dock at 269.0 (`ctx.hop(4, 3, 269.0,
  dur=0.9)`: scene.py's key "(t − dur, previous dock)" = 268.10, so locker -> 4C dock in 0.25 s, then along the runner).
  4F's hop is 289.15 (the 4E -> 4F glide starts at 288.05 so 4F holds ~0.7 s before the turn). YOURS stays through V.
- `facts.py` **STAGE-3 BLOCK** (after stage 2's block, above the "later stages" line; the MODEL BLOCK and the stage-1 and
  stage-2 blocks untouched: facts.py's first 1,115 lines are byte-identical to stage 2's; a copy of the block in
  `tools/long_film/L034/facts/stage3_block_s3.py`). A name scan found no earlier name re-bound. Every on-screen string of
  IV-V not already in the earlier blocks, computed and asserted (quotes asserted against the research docstring): 4A
  `DEP_CARD_S`, `NSDL_NAME/_DATE`, `CDSL_NAME/_DATE`, `NSDL_OPS_S` SINCE NOV 1996, `CDSL_SET_S`, `DEMAT_WORD_S`, `COINED_S`
  COINED BY NSDL, `COINED_TAG_S` AS TOLD BY NSDL, `DEMATZ_S` SHARES IN ELECTRONIC FORM (SEBI FAQ), the sources; 4B
  `CERT_*`, `STATUTE_S` 2 MONTHS, `STATUTE_LBL_S`, `BAD_DELIVERY_S`, `PAGE4_HEAD_S` / `PAGE4_QUOTE` (= `PAPER_QUOTE`),
  `DEMAT_ONLY_T_S` TRANSFERS: DEMAT ONLY, `DEMAT_ONLY_D_S` SINCE 1 APR 2019 · SEBI, `HOLD_PAPER_S` (not shown: no room);
  4C `WHO_S`, `LOOP_A_HEAD_S`, `LOOP_A_Q_S`, `ANSWERED_S`, `DEP_CAB_S`, `NAME_CARD_S` YOUR NAME, `REG_OWNER_S`,
  `REG_SUB1_S/2_S`, `APP_SHOWS_S` / `DEP_HOLDS_S` (not shown), `APP_SCREEN_S` HOLDINGS, `DIV_*`, `VOTE_*`; 4D `CAS_*`
  (`CAS_ROWS`: HOLDER · YOUR NAME, PAN · XXXXXXXXXX, DEMAT A/C · XXXX XXXX XXXX XXXX, HOLDINGS, EXAMPLE SHARE · QTY 100;
  `CAS_SENT_S` SENT BY NSDL / CDSL; `CAS_QUOTE_S` 'REFLECTS TRUE STATUS OF YOUR INVESTMENTS'); 4E `DEMAT_HEAD_S`,
  `TIERS_PEOPLE` 14, `UNIT_PEOPLE_S` PALE TIER = 1 CRORE PEOPLE, `NEQ_S` ACCOUNTS ≠ PEOPLE, `MULT_NOTE_S` COMPUTED · 24.65 ÷
  4.09; 4F `NEXT_BILL_S`, `LOOP_B_CARD` (1C's card B as ch01 shows it); 5A `NOTE_HEAD_S`, `EXAMPLE_TAG_S`, `NOTE_META1/2_S`,
  the rates (`STT_RATE_S` 0.1%, `STAMP_RATE_S` 0.015%, `GST_RATE_S` 18%, `NSE_TXN_S` ₹307, `SEBI_FEE_S` ₹10, all from the
  MODEL BLOCK's constants) and **`NOTE_TABLE`** (9 rows: label, rate · effective date, amount; the six charge rows are stage
  1's `NOTE_ROWS_S`); 5B `TOTAL_*`, `SLIVER_FRAC`, `MAG_BLOCKS` / `MAG_*_S`, `OVER_HALF_S` OVER HALF · ≈ 53% · COMPUTED; 5C
  `TARIFF_HEAD_S`, `SCEN_A/B_LBL_S`, `B_TOTAL_S` ≈ ₹69, `B_EXACT_S` (₹69.45 · ≈ 0.7%), `A_EXACT_S`, `BAR_A` / `BAR_B` (blocks
  summing to a_rt / b_rt), `BAR_LBL`, `STT_BOTH_S`, `SMALL_S`, `ONE_SCALE_S`; 5D `DP_HEAD_S`, `SALE_*`, `DP_10K_PCT_S` ≈
  0.15%, `DP_1K_PCT_S` ≈ 1.5%, `DP_*_NOTE_S`, `GRID_UNIT_S`, `DP_CELLS`; 5E `CAL_*`, `PER_MONTH`, `TRIPS_YEAR_S`,
  `FREQ_NOTE_S` COMPUTED · 48 × ₹37.59 = ₹1,804, `FREQ_FIG_S` / `FREQ_UNIT_S`; 5F `CGT_HEAD_S`, `ST_/LT_LBL_S`,
  `ST_/LT_RATE_S`, `EXEMPT1/2_S`, `CGT_DATE_S` RATES AS ANNOUNCED 23 JUL 2024 · NOT TAX ADVICE, `CGT_SRC_S`, `FAST_S` /
  `CHEAP_S` / `SAFE_S`. `python3 films/L034_buy_a_stock/facts.py`: every assert passes.
- **New items** in `items.py` ("stage-3 items" at the end; listed in its docstring "Added in stage 3"): `Locker`,
  `Certificate`, `WindowPhone`, `Envelope`, `SlidePage`, `NoteSheet` (+ `foot=`), `Till`, `SplitBar`, `Magnifier`,
  `PctGrid`, `CalendarSlips`, `PaleTierRow`, `PaperClip`, `MonthRuler`. Moving / covered texts report through
  `texts_for_check(res, t)` (SlidePage reports nothing while it moves or before it lands; NoteSheet only the unrolled rows,
  placeholders before lit; SplitBar its labels after the fill). Stage 1-2 items, `scene.py`, ch01-ch02 and the kit are
  unchanged; ch03 changed only in 3E's year placeholder.
- `script.json`: hero / typed of lines 57-85 rewritten to what is built, and line 54's hero (the "????" year)
  (`tools/long_film/L034/heroes34_s3.py`: asserts id / text / spoken / gap_after of all 106 lines against the frozen copy
  and that nothing outside 54 and 57-85 changes; a diff confirms only hero / typed of those lines differ). `make_beats.py`:
  **0 warnings**, 7:31.3. Voice files untouched (md5 of `audio/words.json`, `timing.json`, `narration.m4a` as in
  `voice_hash.txt`).
- `photos.json`: recreations **R5** (NSE's review page, 4B), **R6** (chapter IV's drawings), **R7** (chapter V's drawings);
  no photo added or searched. `credits.md` (draft) lists R5-R7.

### What chapter 4 contains (IV · THE VAULT, lines 57-72)

- A (57-58) 1B's card 4 (4 · DEPOSITORY · NSDL / CDSL) lit on "depository"; two GENERIC steel locker cabinets (3 x 3 doors,
  blank brass plates), one per depository, each with a paper plate: NSDL (SINCE NOV 1996, hidden until lit) on "N S D L",
  CDSL (SET UP 1999) on "C D S L", each cabinet's outline lit with its plate; right: AS TOLD BY NSDL (orange tag), DEMAT
  painted in Yatra One and COINED BY NSDL lit on "coined", SHARES IN ELECTRONIC FORM on "demat"; NSDL · OUR STORY · UPDATED
  29 DEC 2026 / CDSL · BUSINESS STANDARD · 9 JUL 2015.
- B (59-62) a GENERIC paper share certificate (engraved border, title SHARE CERTIFICATE, blank ruled lines, an empty seal,
  scribbles; ILLUSTRATION · NO REAL COMPANY OR DESIGN); top right A PAPER TRANSFER: an orange line from "much" that reaches
  the statutes' limit as 2 MONTHS lands on "two months" (bracket; LIMIT IN THE STATUTES) and runs on past it as an arrow with
  an open dashed end (no end date: none is published); BAD DELIVERY stamped on the certificate on "bad"; NSE's sentence on
  a RECREATION page (NSE MARKET REVIEW · 2000 / RECREATION · ONLY THE PUBLISHED WORDS), line 1 highlighted on "theft",
  line 2 on "other"; the certificate's corner tears off on "mutilation"; TRANSFERS: DEMAT ONLY / SINCE 1 APR 2019 · SEBI
  lit on "only".
- C (63-66) WHO HOLDS IT? on "holds"; 1C's ring A (Ring r 62, "A" in sten 92) with OPEN QUESTION A / DOES THE APP HOLD
  IT?; a GENERIC locker cabinet with a printed band THE DEPOSITORY · NSDL / CDSL, one wide compartment and three small
  doors; on "in your name" its brass card holder's name card YOUR NAME lights, the door swings open (to 96 deg: a thin
  steel edge at the hinge) and the carrier slides inside, re-coded YOURS; on "beneficial" BENEFICIAL OWNER: YOU (orange),
  on "owner" REGISTERED OWNER: THE DEPOSITORY / IN THE COMPANY'S BOOKS / 'IN A FIDUCIARY CAPACITY' / SEBI · FAQ ON THE
  DEPOSITORY SYSTEM; the generic phone (HOLDINGS; A GENERIC APP · NO REAL BROKER) whose screen is a window frame onto the
  compartment (the carrier inside): on "window" the frame lights orange, two dashed sight lines run to the compartment and
  ANSWERED is stamped under question A; DIVIDENDS · WHEN DECLARED ticked on "dividends", A VOTE · AGM / EGM · E-VOTING on
  "vote"; SEBI · INVESTOR CHARTER (RTAs) · 26 NOV 2021. (The ownership words are as facts.py has them; never "the company
  knows your name", never "the broker never touches your shares"; the U board then paints stage 1's PAYOFF[4].)
- D (67-68) a paper window envelope (no address text) with a big CAS printed on it (lit on "C A S"); on "statement" a
  GENERIC CAS page slides out of it and lands on "C A S" (CAS · NSDL / CDSL; HOLDER · YOUR NAME; PAN · XXXXXXXXXX; DEMAT A/C
  · XXXX XXXX XXXX XXXX; HOLDINGS; EXAMPLE SHARE · QTY 100; RECREATION / EXAMPLE · NO REAL PERSON); push-in on the page;
  SENT BY NSDL / CDSL stamped on it on "directly"; pull back on "shows": 'REFLECTS TRUE STATUS OF YOUR INVESTMENTS' · NSDL ·
  KNOW YOUR CAS lights; the holding row highlighted on "really".
- E (69-71) DEMAT ACCOUNTS · NSDL + CDSL (BUSINESS STANDARD · 5 SEP 2022; 7 DEC 2026) on **ONE TIER = 1 CRORE ACCOUNTS** (a
  DARK tag, and a smaller tier, 124 x 196, than 1A's orange-tagged ONE TIER = ONE DAY tier, 170 x 270: no one reads days):
  4.09 CRORE · ACCOUNTS · MAR 2020 on "four" (4 tiers and a 0.09 sliver set down); 24.65 CRORE · ACCOUNTS · 30 NOV 2026 on
  "twenty-four" (its row fills, the last tier cut to .65); six orange brackets, each the first row's length, under the
  second row and ≈ 6× (COMPUTED · 24.65 ÷ 4.09) on "six times"; ACCOUNTS ≠ PEOPLE on "not"; 14 PALE tiers (cream with an
  orange-deep outline): 14 CRORE / UNIQUE NSE INVESTORS · 17 DEC 2026 / PALE TIER = 1 CRORE PEOPLE on "fourteen"; BUSINESS
  TODAY · 19 DEC 2026. (The "14 crore" and "unique investors" strings are kept apart: "crore unique investors" is spoken.)
- F (72) a GENERIC receipt printer prints a CONTRACT NOTE strip during the glide in; NEXT STOP: THE BILL (as 1F's NEXT STOP:
  THE BOOK) lights on "Now" (the line is 0.93 s long: on its first word, so it is seen before the turn) and 1C's card B (ZERO
  BROKERAGE, YET ≈ ₹38 / OVER HALF IS A SINGLE TAX / ANSWERED AT STOP V, laid out from the start) gets its orange edge on
  "bill"; the
  orange arrow out LEFT at E(72) − 0.05; Veil 0.30; scene.py's turn (U4 painted with PAYOFF[4], the fold down to J5).

### What chapter 5 contains (V · THE BILL, lines 73-85)

- A (73-77) CONTRACT NOTE + AN EXAMPLE tag; RATES AS OF 29 DEC 2026 · NO BROKER NAMED / SCENARIO A · ZERO DELIVERY
  BROKERAGE; 2A's slip BUY · YOURS ₹100.00 #0417 09:16 clipped (brass clip) to the note, lit on "ten"; the note (3,460 x
  1,120, three columns: charge | rate · effective date | ₹) unrolls from its paper roll on "contract" with every row laid out
  pale ("₹?.??"); each row inks in on its word (an orange mark, the amount lands at once, its rate line appears): BUY · 100 ×
  ₹100.00 · TRADE VALUE · ₹10,000.00 ("ten"), SELL · 100 × ₹100.00 · SAME PRICE · ₹10,000.00 ("sold"), BROKERAGE · SCENARIO A
  · AS PUBLISHED BY LARGE BROKERS · ₹0.00 ("zero"), STT · BUY · 0.1% ON DELIVERY · UNCHANGED FROM 1 APR 2026 · ₹10.00 ("ten"),
  STT · SELL · 0.1% ON DELIVERY · EACH SIDE · ₹10.00 (second "ten"), STAMP DUTY · BUY ONLY · 0.015% · FROM 1 JUL 2020 · ₹1.50
  ("one"), EXCHANGE + SEBI · NSE ₹307/CR FROM 1 MAR 2026 + SEBI ₹10/CR · EACH SIDE · ₹0.63 ("sixty-three"), GST · 18% ON
  EXCHANGE + SEBI CHARGES · ₹0.11 ("eleven"), DP CHARGE · SELL · PER SCRIP SOLD · INCL. GST · SCENARIO A · ₹15.34
  ("fifteen"); footer NSE CIRCULARS 27 FEB & 31 MAR 2026 · NSE LEVIES PAGE. Every line reads at 1080p (rates at 80 =
  22 px caps): no push-in or split was needed. (GST 0.11 is on exchange + SEBI only; the DP charge already includes its GST.)
- B (78-79) 1C's ring B + OPEN QUESTION B / OVER HALF IS A SINGLE TAX; TOTAL · SCENARIO A ₹37.59 (fig 220) on
  "thirty-eight", UNDER 0.4% on "under", COMPUTED · ₹37.59 ÷ ₹10,000; THE TRADE · ₹10,000 · TRUE SCALE: a 3,300-px bar whose
  last 12.4 px (the bill) turn orange on "thirty-eight", labelled UNDER 0.4% ₹37.59 below; push-in (zoom 1.80) on the sliver
  316.4-318.1; pull back as a brass magnifier is set on it (318.45) with a dashed call-out to the bill drawn MAGNIFIED (STT
  ₹20.00 | DP ₹15.34 | a pale sliver; STAMP 1.50 · EXCH. + SEBI 0.63 · GST 0.11); ₹20 = STT + OVER HALF · ≈ 53% · COMPUTED
  on "twenty", the STT block lit orange; ANSWERED stamped beside question B on "S T T".
- C (80-81) ONE ROUND TRIP · TWO TARIFFS / SCENARIOS AS PUBLISHED BY LARGE BROKERS · 29 DEC 2026 / BOTH BARS ON ONE SCALE
  (₹1 = 40 px): SCENARIO A · ZERO DELIVERY BROKERAGE: STT ₹20 | pale | DP ₹15.34 → ₹37.59 · UNDER 0.4%; SCENARIO B ·
  BROKERAGE ₹20 OR 0.1% PER ORDER, THE LOWER · MIN ₹5 (lit on "brokerage"): STT ₹20 | BROKERAGE ₹20 | pale | DP ₹23.60, drawn on "whichever", ≈ ₹69
  on "sixty-nine" + (₹69.45 · ≈ 0.7%); on "same" both STT blocks light orange and are looped: THE SAME ₹20 OF STT IN BOTH;
  PALE: STAMP, EXCHANGE + SEBI, GST; SMALL · FOR ONE ROUND TRIP on "small".
- D (82) DP CHARGE: FLAT · ₹15.34 PER SCRIP SOLD on "flat"; tag 1 SQUARE = 1% OF THE SALE; two 10 x 10 paper grids: SALE ·
  ₹10,000 (0.15 of one square fills on "flat": ≈ 0.15% · COMPUTED · ₹15.34 ÷ ₹10,000) and SALE · ₹1,000 (lit on
  "one-thousand"; 1.53 squares fill on "one and a half": ≈ 1.5% · COMPUTED · ₹15.34 ÷ ₹1,000).
- E (83) A YEAR OF ROUND TRIPS · ILLUSTRATION / ARITHMETIC ILLUSTRATION · NOT A STRATEGY; a paper year planner (JAN-DEC)
  that 48 small receipts fly into, four to a month (339.4-341.9, the newest flash orange); 4 A MONTH on "month", × 12 = 48
  ROUND TRIPS as the planner fills, SAME ₹10,000 EACH TIME · SCENARIO A on "ten thousand"; ≈ ₹1,800 / A YEAR on "eighteen"
  + COMPUTED · 48 × ₹37.59 = ₹1,804.
- F (84-85) CAPITAL-GAINS TAX · LISTED SHARES; the one dated line RATES AS ANNOUNCED 23 JUL 2024 · NOT TAX ADVICE; UNION
  BUDGET · UNCHANGED IN BUDGET 2026; a steel ruler at true scale, 0-24 MONTHS (12-month mark orange on "after"), brackets
  over 0-12 ("within") and 12-24 ("after"); SHORT-TERM · HELD UP TO 12 MONTHS / 20% on "twenty"; LONG-TERM · HELD OVER 12
  MONTHS / 12.5% on "twelve"; FIRST ₹1.25 LAKH A YEAR / OF LONG-TERM GAINS: EXEMPT on "one point two five"; three tick boxes:
  FAST (tick, "fast"), CHEAP (tick, "cheap"), SAFE? ('?', orange) from "But" (0.57 s before "safe", the line's last word,
  so it holds about 0.9 s before the turn); the orange arrow out RIGHT; Veil; scene.py's
  turn (U5 painted with PAYOFF[5], the fold down to J6, the ch6 placeholder's 6A).

### Checked (stage 3; final code, final timing)

- `out/contact_ch04.jpg` (25 stills: one per line + the transfer arrow, the stamp, the tear, the carrier going in, the
  window, the CAS push-in, the tiers, 4E complete, 4F) and `out/contact_ch05.jpg` (31 stills: + the unroll, the rows, the
  push-in on the sliver, the magnifier, the bars, the grids, the planner, the ruler, SAFE?); `out/contact_ch03.jpg`
  re-made (28 stills, the stage-2 extras; 216.5 s now shows T+1 ????); 1080p stills and sheets of every station and of
  every frame with the contract note, the CAS page and the ownership wording (looked at, then deleted); the 3->4, 4->5
  and 5->6 turns stripped (kept: `scratchpad/L034/s3/turns.jpg`: U3 / J4 / 4A, 4F / U4 / J5 / 5A with the note unrolling,
  5F / U5 / J6 / 6A placeholder; the courier slides the runner each time).
- 720p drafts with the voice: **`out/draft_ch04.mp4`** (225.4-292.9 s, 2,025 frames in 321 s on 3 workers) and
  **`out/draft_ch05.mp4`** (289.5-359.0 s, 2,085 frames in 372 s), and frames pulled from them 0.4 s after the hit words
  (`out/draft_ch04_frames.jpg`, 27; `out/draft_ch05_frames.jpg`, 30): every hit lands on its word. The first drafts showed
  4F's NEXT STOP (on "bill") and 5F's SAFE? (on "safe") lighting only 0.2-0.36 s before the turn's whip: both now light on
  their line's first word of the phrase ("Now", "But"); both drafts were re-rendered with the final code.
- `checks34.py films/L034_buy_a_stock 200 360 0.2`: **0 findings** (662 hold times: 3E, chapters IV-V and the turns).
  `rule434.py films/L034_buy_a_stock 40 85`: only line 61's NSE sentence on its RECREATION page (the allowed exception).
  `make_beats.py`: 0 warnings. `python3 films/L034_buy_a_stock/facts.py`: every assert passes.
- Fixed after the passes: two texts under 20 px (NSDL's plate sub shrunk by the plate's fit: now SINCE NOV 1996; the YOUR
  NAME card: taller); the note's first row sat under the paper roll (rows moved down); the paper clip hid the slip's B; 5C's
  single loop round both STT blocks cut through scenario B's label (two loops); BOTH BARS ON ONE SCALE touched the docked
  carrier (moved to the A row); the torn corner turned about the certificate's centre and fell onto its note (now turns
  about its own centre); DIVIDENDS / WHEN DECLARED ran together; the ANSWERED stamp touched question A; the ruler's 24
  MONTHS label reached the tray edge (ruler shortened); 4C's bottom notes nearly touched (phone moved left, source up); 4F
  was sparse (1C's card B added as the hook to V); the CAS page's CAS was small (a big CAS on the envelope, lit on "C A S").
- **Rule 5: the brief's suggested wordings that type the voice were re-worded** (rule434 / make_beats would flag them):
  NSDL SAYS IT COINED THE WORD -> AS TOLD BY NSDL + COINED BY NSDL; MUCH LONGER THAN THE 2 MONTHS ALLOWED -> 2 MONTHS /
  LIMIT IN THE STATUTES + the arrow running past it; TRANSFERS ONLY IN DEMAT -> TRANSFERS: DEMAT ONLY; IN YOUR NAME (door) ->
  the name card YOUR NAME; FROM THE DEPOSITORY DIRECTLY -> SENT BY NSDL / CDSL; 14 CRORE UNIQUE INVESTORS kept as two strings;
  MORE THAN HALF -> OVER HALF · ≈ 53%; ₹20 OR 0.1% PER ORDER, WHICHEVER IS LOWER -> SCENARIO B · BROKERAGE ₹20 OR 0.1%
  PER ORDER, THE LOWER · MIN ₹5; SMALL ON ONE TRADE -> SMALL · FOR ONE ROUND TRIP; THE DP CHARGE IS FLAT -> DP CHARGE: FLAT · ₹15.34 PER
  SCRIP SOLD; FOUR ROUND TRIPS A MONTH -> 4 A MONTH / × 12 = 48 ROUND TRIPS; 20% WITHIN A YEAR / 12.5% AFTER, ON GAINS ABOVE
  -> SHORT-TERM · HELD UP TO 12 MONTHS / LONG-TERM · HELD OVER 12 MONTHS / FIRST ₹1.25 LAKH A YEAR / OF LONG-TERM GAINS:
  EXEMPT; NOW, THE BILL -> NEXT STOP: THE BILL.

### For stage 4, from stage 3

- **Timing unchanged** (the voice is final). Chapter 6 starts at L(86) = 358.63 s; the 5->6 turn lands on J6 at L(86) −
  0.45 and chapter 6's first key is due at L(86) + 0.45 .. 0.55 on 6A (x 27,000, y 21,000: row 6 travels LEFT; the dock
  is each tray's TOP-LEFT corner).
- **The courier's codes so far**: BUY (1B) -> NSE (1E) -> MATCHED (2B) -> CLEAR (3A) -> T+1 (3C) -> **YOURS (4C, inside
  the locker)**. It is YOURS through V. VI decides its last code (or keeps YOURS); the finale (line 106 "a share held in
  your name") can glint the route and end at 4C's locker (x 16,200 − 1,050, y 12,600 − 30: the compartment's centre).
- **Callbacks now on screen**: (a) **rings A and B are answered** (4C: ring A + OPEN QUESTION A / DOES THE APP HOLD IT? +
  an InkStamp ANSWERED; 5B: ring B + OPEN QUESTION B / OVER HALF IS A SINGLE TAX + ANSWERED): VI re-draws **ring C** the same
  way (Ring r 62 width 10 + the letter in sten 92 + an 80-size OPEN QUESTION C + the question at 96 + `InkStamp(F.ANSWERED_S,
  ..., 80)`), on lines 92-96; (b) **4D's CAS page** (`items.SlidePage` / `DocPage` with `F.CAS_ROWS`, header
  `F.CAS_PAGE_HEAD_S`, footer `F.CAS_FOOT_S`) suits lesson 3 (CHECK YOUR CAS, NOT ONLY THE APP: line 102) and "what still
  matters (check your CAS)" after the reforms; (c) **5A's contract note** (`items.NoteSheet` + `F.NOTE_TABLE`) suits lesson
  1 (READ YOUR CONTRACT NOTE, line 100); **5E's year planner** (`items.CalendarSlips`) and ≈ ₹1,800 suit lesson 2 (COSTS
  ADD UP WHEN YOU TRADE OFTEN, line 101); (d) **5F's SAFE? box** (`items.TickBox(mark="?")`) is VI's opening question (line
  85 -> 86): 6A could show it again and tick or leave it (VI answers "safer plumbing", not market safety); (e) **3B's
  SETTLEMENT SAFETY ≠ INVESTMENT SAFETY** returns with the IPF (lines 97-99) and as lesson 5; (f) the locker (`items.Locker`,
  `open_k` / `card`) and the generic window phone (`items.WindowPhone`) can return for the reforms (direct payout to your
  demat, 11 Nov 2024: `F.REFORMS_S[3]`) or the finale; (g) `items.PaleTierRow` (a second unit), `PctGrid`, `SplitBar`,
  `MonthRuler`, `Magnifier`, `Envelope`, `Certificate` are reusable.
- New sound-cue kinds from stage-3 items for stage 4: Locker 'click' + 'slide' (the door, 258.5), Certificate 'slide' (the
  tear, 247.4), WindowPhone 'pop' (261.7), NoteSheet 'slide' (the unroll, 293.2) + 'stamp' per row printed (9 rows, 294.2 ->
  312.6: a soft printer / stamp tick, not a cash register), Till 'ticks' (288.6), SplitBar / PctGrid 'tick', Magnifier
  'drop' (318.45), CalendarSlips 'ticks' with dur (339.4 for 2.5 s: a light paper flutter), InkStamp 'stamp' (BAD DELIVERY
  244.0, ANSWERED 261.8 and 322.1, SENT BY NSDL / CDSL 273.6), TickBox 'pop'. Good fits: a steel locker latch and hinge, a
  paper tear, an envelope slide, a receipt-printer chatter under 5A's unroll, quiet paper drops for the 48 receipts. Still no
  cash-register "ding", nothing that gloats over the fees (a fee is not a scandal).
- **Rule 5 habits**: see "Checked (stage 3)": split or re-word any phrase of 3+ spoken words; numbers in a typed string are
  stripped by rule434 (so "₹20 OR 0.1% PER ORDER" tokenises to "or per order"), and make_beats compares each comma / · piece
  of `typed` with the line's `text`. The page quote is the one exception.
- Speed: a 24-30-still contact sheet takes about 8 s; checks over 160 s about 4 min; the 720p drafts ran on 3 workers at
  about 2.9 frames/s a worker (`scratchpad/L034/s3/draft_ch04.log`, `draft_ch05.log`).
- **What is left for stage 4** (unchanged by stage 3): chapter VI (`chapters/ch06.py`, lines 86-104: ring C answered, Karvy
  only as SEBI found it, the dated reforms, the IPF and its limit, the five lessons, `F.PAST_RETURNS` + `F.DISCLAIMER` on
  screen), the finale (`chapters/finale.py`, lines 105-106: 1A's two tier rows lit again; the route glinting to 4C's locker
  for "held in your name": the compartment centre is (15,150, 12,570), its name card (15,150, 12,855); the right 40 % empty
  from the end screen's start 435.342 s), continuity across I-VI (ch1-5 are final code; re-probe the 5->6 turn once ch06
  exists), sound (the cue kinds above plus stages 1-2's) and an optional score, the mix and Whisper on the mix (listen to
  "paise" in 76-77 and "demat" in 58), the full 1080p render with captions and its review, the thumbnail (stage 1 proposed
  `thumb_t` 9.11 s, 1A complete: decide and LOOK at the png), `credits.md` (R5-R7 already listed), and the pipeline files
  (`tools/film_spec.py`). Timing is unchanged, so `meta.json` (chapters, end screen, description) needs no re-run of
  `make_meta34.py` unless stage 4 changes a title.

### Unsure (stage 3)

- **4C's ownership picture**: the depository is drawn as a locker cabinet with your compartment named YOUR NAME and the
  carrier (the order) placed inside; registered owner = THE DEPOSITORY (in the company's books, 'in a fiduciary capacity')
  and beneficial owner = YOU are typed as facts.py words them (SEBI FAQ). The picture is a metaphor (a demat account is an
  electronic record, not a box); the voice and the type carry the facts. The phone's screen shows a window onto the
  compartment (the app is a window), never an app design.
- **The CAS page** is a GENERIC recreation (YOUR NAME, XXXX for PAN and account, EXAMPLE SHARE · QTY 100 = stage 2's 100 ×
  ₹100.00 example); "CAS" is not expanded on screen (the research file never spells it out). NSDL's 'reflects true status of
  your investments' is shown as a quote with its source; the stamp SENT BY NSDL / CDSL stands for "from the depository
  directly".
- **The paper transfer arrow** runs past the 2-month limit with an open dashed end: its length is a picture, not a duration
  (the research has no figure; the label says only 2 MONTHS / LIMIT IN THE STATUTES).
- **5B's push-in** shows a thin strip (the bar, its 12-px orange end and UNDER 0.4% ₹37.59) with plain steel around it for
  about 1.7 s: deliberate (the bill is tiny on the trade's scale), but the frame is mostly empty steel.
- **The bill's rows**: EXCHANGE + SEBI and GST are round-trip totals (63 and 11 paise, as the voice says); per-side values
  are not shown (₹0.32 + ₹0.32 would not add to ₹0.63). The SCENARIO B bar's GST (₹3.71) and the small charges are a pale,
  unlabelled block (rounded block values would not add to ₹69.45); only STT, brokerage and DP carry figures there.
- **4F holds for about 0.7 s** (line 72 is 0.93 s long): it is read mostly during the glide in; its till starts printing at
  288.6 so the motion is seen.
- **5F's dated line** is exactly RATES AS ANNOUNCED 23 JUL 2024 · NOT TAX ADVICE, with UNION BUDGET · UNCHANGED IN BUDGET
  2026 under it as the source (the research's Budget 2026 note); stage 4 may drop the second line if "one dated line" is
  read strictly.
- The brief's alternative 4A re-code (DEMAT) was not used: the carrier keeps T+1 until it is placed in the locker (YOURS).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Reach, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I The tap | `chapters/ch01.py` | 1-25 | 0.40 | 96.67 | 96.3 s | 307 | row 1 (y 0), right | BUILT (stage 1) |
| 2 II The book | `chapters/ch02.py` | 26-39 | 99.47 | 156.66 | 57.2 s | 190 | row 2 (y 4,200), left | BUILT (stage 2) |
| 3 III The middle | `chapters/ch03.py` | 40-56 | 159.46 | 225.59 | 66.1 s | 219 | row 3 (y 8,400), right | BUILT (stage 2) |
| 4 IV The vault | `chapters/ch04.py` | 57-72 | 228.39 | 290.05 | 61.7 s | 191 | row 4 (y 12,600), left | BUILT (stage 3) |
| 5 V The bill | `chapters/ch05.py` | 73-85 | 292.85 | 355.83 | 63.0 s | 202 | row 5 (y 16,800), right | BUILT (stage 3) |
| 6 VI The guard rails | `chapters/ch06.py` | 86-104 | 358.63 | 432.14 | 73.5 s | 241 | row 6 (y 21,000), left | BUILT (stage 4) |
| Finale | `chapters/finale.py` | 105-106 | 435.74 | 442.07 | 6.3 s + 9.27 s tail (end 451.34) | 20 | U6, then the lift-off to the whole floor | BUILT (stage 4) |

Total 451.342 s (7:31.3), 1370 spoken words, 106 lines; end screen 435.342-451.342
lines 1-25: 307 words, 96.3 s
lines 26-56: 409 words, 126.1 s
lines 57-85: 393 words, 127.4 s
lines 86-106: 261 words, 83.4 s

Pauses between chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`. **End screen**: the last
16 s are 435.342-451.342 (`meta.json` `end_screen`), from `L(105) − 0.4`; line 104 ends at 432.14 and its 3.6 s gap is
the lift-off.

## What stages 2-4 must know

- **The voice is final** (see Done). Chapter 2 starts at L(26) = 99.465 s; the 1->2 turn lands on J2 at L(26) − 0.45 and
  the chapter's first key is due at L(26) + 0.45 .. 0.55 on 2A (x 27,000, y 4,200: row 2 travels LEFT).
- Keys: first `L(first) + 0.45 .. 0.55`, last `E(last) − 0.15`; arrive on a station about 0.45 s after its first line
  starts; the glide between two stations is 5,400 px along the runner (about 1.0-1.4 s); holds drift zoom 0.885 -> 0.90 and
  a few px, the light (`light=`) walking to each line's hero, `strength` 0.24. Push-ins on a page: zoom 1.2-1.4, aimed so
  every text is wholly in or out. (ch01's `hold(t_a, t_b, x, y)` helper does the arrive-and-drift pair.)
- **Rows go DOWN** (y = (ch − 1) × 4200). **Even chapters travel LEFT** (station A at x = 27,000; the arrow out points
  left; the DOCK is the tray's LEFT top corner). The J board sits 5,400 px from station A: station A is not in the J hold,
  so it may be laid out at `L(first) − 0.6`.
- **THE COURIER (the order)**: call `ctx.hop(ch, k, t_arrive)` for EVERY station you use (t_arrive = about your arrival
  key − 0.1; default slide 1.1 s; `dur=` for another), in order; `ctx.tags.append((t, "CODE"))` re-codes the carrier at a
  hand-off (short codes, 3-6 letters: it is painted on one tier at 120 world px: MATCHED is about the longest). **Keep the
  dock free**: x ∈ [x ± 950 .. x ± 1800] (downstream side), y ∈ [y − 800 .. y − 430] on every tray from the courier's
  arrival. scene.py adds the turns' runner path itself. `ctx.extra_keys` (list of (t, x, y)) lets a chapter move the
  carrier elsewhere (e.g. INTO the locker at 4C, or off the dock and back); keys are sorted with the rest, so keep them
  inside your own time.
- **No station may arrive half-empty**: ch1 lays every station out on arrival (pale `Plate`s, `LitTxt` in DIMTXT, pale
  tiers) and lights things on their words. **A label that carries a figure is never laid out readable before its word**
  (`Land` with `spin_from`, or a `Plate` sub, which stays hidden until lit).
- Lines are quick (Chatterbox reads about 3 words a second): most stations have 8-20 s.
- **One scale per comparison; the tier is the unit; say the unit on every station that counts with tiers**
  (`items.TierRow`; 1A's tier is 170 x 270 with a 14 px gap: 3E should reuse exactly that so 14 / 5 / 3 / 2 / 1 compare
  with 1A). Facts land at once (`add(ctx.Land(...))`), never roll. **Orange = the key figure / the mark; nothing else is
  coloured.**
- **Callbacks set up in ch1**: (a) **1C's OPEN QUESTION A** ("THE APP SHOWS IT. / DOES THE APP HOLD IT? / ANSWERED AT
  STOP IV", ring A) -> **4C pays it off** (lines 63-66: the depository holds it in your demat account, in your name; you are
  the beneficial owner; the app is a window): re-draw ring A (`Ring` r 62, orange, the letter in `sten`) with ANSWERED;
  (b) **OPEN QUESTION B** (≈ ₹38, over half a single tax) -> **5B** (lines 78-79: ₹20 = STT, ring B); (c) **OPEN QUESTION C**
  (2019, a broker moved clients' shares) -> **6A-6C** (lines 86-96, ring C); (d) **1A's two tier rows** (7 + 7 pale vs 1,
  ONE TIER = ONE DAY) -> 3E (the cycles by year on the same scale), the finale (line 105: they light again); (e) **1B's
  four cards** (BROKER / EXCHANGE / CLEARING CORPORATION / DEPOSITORY) -> each chapter can show its card again small as
  the stop it is (II exchange, III clearing, IV depository); the finale can light all four on "four institutions"; (f) the
  **generic phone** (`items.Phone`) -> 4C (the app as a window onto the depository account), 5A (the order's confirmation);
  (g) **1E's LIMIT / MARKET** -> 2C (a limit that waits) and lesson 4 (line 103); (h) **1D's clock** (`items.Clock`) -> 3C's
  overnight clock (four clocks, the same drawing); (i) the payout line PAID OUT TO YOUR DEMAT BY 3:30 PM -> 3C (line 50).
- **Care rules** (top of this file) for lines 40-45 (the guarantee: not the price), 63-66 (ownership wording), 73-85 (no
  broker, scenarios, dated rates, one tax line), 86-99 (Karvy as SEBI found; the reforms; the IPF's limits).
- **Sizes** that read in 16:9 (world px at the station zoom 0.90; Khand caps 0.688 em, Rajdhani 0.656, Yatra One 0.672,
  Laila 0.734): heads 100-110; card titles 92-124; hero figures `fig` 250-300; notes 80-90 (80 is the floor: 21-22 px caps
  at 1080p); page text `serif` 64-66, page headers / footers 66-68 (cond); `Plate` subs 84-96. Khand is condensed (about
  0.46 em a character): measure long lines (`tools/measure34.py`).
- **Photos**: `engine.Print(border=0.035, pin=False, sfx=False)` + `items.Pins` (two brass tacks), the label and the credit
  as notes under it (88 / 80). No logo drawn; companies in plain type. P01 (the BSE tower) is planned for 2E.
- The RelayBoard is drawn LIVE close up and from one cached image far away (screen scale under 0.11: the finale); the leaf
  shade is live only close up. Props (empty carriers, crates) lie between the rows, never in a station frame.
- Sound (stage 4): items cue their own sounds (`PaintMark` / `Flash` "stamp" = the payoff painted, `NumeralLit` "pop",
  `Plate` "pop" when lit, `TierRow` "tick" per lit range, `Phone` "click" (the tap), `Clock` "tick", `DayStrip` "tick",
  `Courier` "slide" per hop, `DocPage` "pencil" for highlights, `Arrow` / `Ring` silent, kit `Tag` "slide"). Good fits for
  this world: a quiet morning room tone (birds far off, a ceiling fan), soft steel clinks when the carrier lands on a tray,
  a jute shuffle as it slides, a brush stroke for the painted payoffs, the clock's tick under III's overnight clock, a cash
  register's "ding" NOT used (no gloating); nothing mocking under Karvy.
- **The end screen**: `meta.json` `end_screen` {start, end, after line 104}; the placeholder finale already parks the whole
  floor 6-54 % across, above the captions (the right 40 % is the dark beyond the floor).

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six trays over a TO BUILD line; the courier hops with it), so the film
always builds. Copy the shape of `chapters/ch01.py` (one block per station, A ... F, each ending with its camera keys and
its `ctx.hop`). `ctx.Land(...)` RETURNS a Num; wrap it in `add(...)`.

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) − 0.3, E(last) + 0.4]`. Items may appear up to
   0.8 s before `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there** (the payoff
   painted onto the U board at `E + 0.30`, held `E + 0.55 .. E + 1.10`, the fold down to the next J board, held
   `L − 0.45 .. L − 0.10`, its numeral re-painted orange at `L − 0.30`). First key at `L(first) + 0.45 .. 0.55`, last key
   at `E(last) − 0.15`. Chapter 6 ends on its last station at `E(104) − 0.15`; the finale owns everything after.
2. **Own stations only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1780`, `y ± 800`
   of a tray's centre (type at least 7 % below the frame top, everything else 5 % inside, nothing readable below
   `y + 760`), and the DOCK free. Do not draw on the J / U boards (scene.py owns them). End the chapter with an orange
   `Arrow` out of station F along `ctx.along(n)` at the dock's height (over the runner). Trays are upright: never rotate a
   whole station.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when `facts.py` asserts it: add the assert in a NEW block at the END of facts.py, never inside the
   verbatim MODEL BLOCK or stage 1's FILM BLOCK). **A fact lands at once: `add(ctx.Land(x, y, size, value, t, fmt=lambda
   v: F.SOME_S, spin_from=...))`** or is static / `LitTxt` / a `Plate`; never a rolling number.
4. **Honesty labels and care rules** above. Recreations go in `photos.json` `recreations` (add R3, R4 ... for yours).
5. **Show a phrase one way**: never type on screen, word for word, 3+ consecutive words the narrator says. Check with
   `tools/rule434.py PROJECT first last` and `make_beats.py` (typed vs text). The quotes on RECREATION pages are the
   allowed exception (the page is the document).
6. **One accent: ORANGE** (`ACCENT` fills / rings / marks / tags; `ACCENT_DEEP` as type on steel and paper; `ACCENT_LT` on
   stone and jute) = the key figure / the mark. `INK` for type on steel, `MUTE` for notes, `DIMTXT` for unlit labels,
   `GHOST` for unlit things; `CREAM` on the stone. No other colour for meaning.
7. **No station may arrive half-empty**; no empty slot that reads as a missing image. Lay a station out on arrival and light
   things on their words.
8. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New
   reusable items go in `items.py` (add a line to its docstring).

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`; a case-insensitive SUBSTRING of the SPOKEN text: "nineteen", "N S E", "Sebi", "ten" for "ten-thousand-rupee") |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once (returns the Num: add it). Num takes `font=` ("fig" for hero figures, "sten" for the painted look), `spin_rgb=` |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.ulabel(ch)` its U board, `ctx.jlabel(ch)` its J board, `ctx.along(ch)` the direction ((1, 0) odd, (-1, 0) even), `ctx.row_y(ch)`, `ctx.fold_x(ch)` (the fold's x) |
| `ctx.dock(ch, k)`, `ctx.hop(ch, k, t_arrive, dur=1.1)`, `ctx.tags`, `ctx.extra_keys`, `ctx.courier` | the courier: its dock on a tray, its arrival there, its codes, extra keys; `ctx.courier` (the `items.Courier`) exists only after all chapters ran (scene.py builds it last) |
| `ctx.frame(t, x, y, w=3600, h=1600, zoom=None, rot=0, strength=0.3, radius=None, light=None)` | camera + light key that frames a block (its centre at 42 % down); returns the zoom; `ctx.fit(w, h)` = 0.90 for a station |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down (push-ins) |
| `ctx.head(text, x, y, t, size=120)`, `ctx.note(text, x, y, t, size=90)` | station header (MUTE, tracked) and source line (pass size 80-90) |
| `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.ACCENT`, `ctx.ACCENT_DEEP`, `ctx.ACCENT_LT`, `ctx.GHOST`, `ctx.DIMTXT`, `ctx.CREAM` | colours (more in items.py) |
| `ctx.F` | `facts.py` |
| `ctx.board`, `ctx.band`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.RelayBoard`; `Veil(ctx.board, x0, y0, x1, y1, t, strength=)` sinks an old tray back), the caption mask, the payoffs (`items.PaintMark`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(104) + 0.1`) |

Items (items.py docstring): `RelayBoard`, `draw_tray`, `draw_ply`, `draw_tier`, `draw_tiffin`, `draw_phone`, `BoardBand`,
`Veil`, `Flash`, `PaintMark`, `NumeralLit`, `SpeechPage` / `DocPage` (+ `line_xy`, `row_y`; `hi=[(line, t)]`; `None` lines
are grey rows), `Pins`, `Ticket`, `LitTxt`, `Rule`, `Arrow`, `Bracket`, `Ring`, `Loop`, `Ping`, `Check`, `Strike`,
`wrap_words` (font "serif"), `type_out`, `TierRow` (+ `x_at`, `width`; `ghost=`, `lit=[(k0, k1, t)]`), `Courier`, `Plate`
(+ `num=`, `subs=`, `title_font=`, `edge=`, `subs_early=`), `Phone` (+ `tap_t`, `sent_t`, `mode_t`, `button_xy()`), `Clock`
(+ `hm0`, `hm1`, `t0`, `t1`, `lit_t`), `DayStrip` (+ `px(h, m)`, `callout()`). Stage 2 added (items.py docstring "Added in stage 2"): `Slip`, `Stamper`,
`Twine`, `Paperweight`, `FaceCard`, `DotGrid`, `Bar` (+ `frac`), `BanyanLeaf`, `StrongBox` (+ `.inner`), `PriceSketch` (+
`fall_draw`), `InkStamp`, `ClockKeys` (keys in minutes from Monday 0:00, a day window), `NightVeil`, `ClearBlock`,
`MonthTape` (+ `px(day)`), `TickBox`, `StepLabel` (steps may carry a dim colour), `TierSteps`.

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L034_buy_a_stock/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L034_buy_a_stock/probe_ch.py 2 --extra 101.5,104    # add in-between moments
python3 films/L034_buy_a_stock/probe_ch.py 0 --times 96.5,98.0 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L034_buy_a_stock/probe_ch.py 7                      # the finale (lines 105-106 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L034_buy_a_stock --t0 96 --t1 228 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
```
Helper scripts (stage 1): `/tmp/claude-0/s/304593061043/scratchpad/L034/tools/` (durable copy with a README:
`tools/long_film/L034/`): `checks34.py PROJECT T0 T1 [step] [maxspeed]` (every text at the camera's holds: EDGE 5 % / 7 %,
LOW under 74 %, SMALL under 20 px caps at 1080p with L034's cap heights, OVER overlaps), `rule434.py PROJECT first last`
(show a phrase one way), `strips.py PROJECT OUT t0:t1[:n] ...`, `sheet34.py PROJECT OUT t,t,... [cols]` (1080p tiles),
`still34.py PROJECT OUT t [crop]`, `view34.py PROJECT OUT t:x:y:zoom ...` (a FORCED camera), `frames.py VIDEO OUT t,t,...`,
`frames_exact34.py`, `medium_check.py PROJECT [ids]` (Whisper medium.en, beam 5), `make_meta34.py` (writes meta.json from
facts.py and the timing and measures the description as `pipeline/upload.py` builds it), `heroes34.py` (hero / typed;
asserts text / spoken / gap unchanged against `scratchpad/L034/script_voiced.json`), `notes34.py` (fact_notes),
`chtable34.py` (the chapter table), `set_tail34.py` (the tail for an exact 16 s end screen), `make_est34.py` (a scratch copy
with an estimated timing; probe it with `L034_PROJECT=...`), `splice34.py ID [offset]` (re-voice one line and splice it into
its take; tts-venv python; then `KEEP_TAKES=1 ... voice` + `word_times.py`), `name_test34.py` + `scratchpad/L034/names.txt`
(the pronunciation test), `make_script34.py` (wrote script.json's text / spoken / gap: do NOT re-run, the voice is frozen),
`assemble_facts34.py` (built facts.py: do NOT re-run; later blocks are appended by hand), `assemble_items34.py` (built
items.py from `scratchpad/L034/items/*.py` + L033's generic items: do NOT re-run once a later stage edits items.py),
`measure34.py`, `word_mask34.py`, `merge_vc.py` (from L033, for later stages). **Stage 2 added** `heroes34_s2.py` (hero / typed of lines
26-56; asserts the voice fields of all 106 lines; then make_beats) and PATCHED `checks34.py` / `checks_lib.py` (an item's
`texts_for_check(res, t)` gets the time when it takes it: moving and covered texts are checked where they are; `rule434.py`
follows); copies of the stage-2 facts block and items section in `tools/long_film/L034/facts/` and `items/` (copies only:
facts.py and items.py are the sources). All in both places (scratchpad and `tools/long_film/L034/`, README updated).
**Stage 3 added** `heroes34_s3.py` (hero / typed of lines 57-85 and line 54's hero; asserts the voice fields of all 106
lines; then make_beats) and `probe3e34.py PROJECT OUT.jpg [t0 t1 step]` (3E's cycle label and year at every step, with a
crop sheet; flags a year beside the wrong cycle); copies of the stage-3 facts block and items section in
`tools/long_film/L034/facts/stage3_block_s3.py` and `items/stage3_items_s3.py` (copies only).

## Known quirks and traps

- `cond` = Khand SemiBold (caps 0.688 em, condensed); `fig` = Rajdhani Bold (0.656); `sten` = Yatra One (0.672; a wide
  painted face: keep painted words short); `serif` = Laila Medium (0.734); `mono` = Space Mono Bold; `hand` = Kalam. All
  have ₹ ≈ · × − –; **none has →** (use `items.Arrow`). The engine resolves custom roles from `fonts/<role>.ttf`.
- make_beats' chronology lint reads ANY 4-digit 1000-2099 number in `text` as a year; after take 1 the years must not step
  back (see Honesty rules); "mid-1800s" does not match (no word boundary).
- `kit.Num` with `spin_from` shows "?" per digit and keeps letters ("? JUL ????"): good for dates; ordinals use LitTxt.
- `Plate` subs stay hidden until the plate is lit (`subs_early=True` shows them pale from the start).
- `Courier` keys are built by scene.py AFTER every chapter: a chapter cannot read `ctx.courier` (it does not exist yet);
  use `ctx.hop` / `ctx.tags` / `ctx.extra_keys`. Two hops to the same station: the later one wins.
- `RelayBoard.base()` is what `Veil` and `BoardBand` draw: it fills the dark beyond the floor and uses the cached image far
  away. The tray's sheen and the per-slab tone are in the static drawing (cheap).
- A render worker re-loads scene.py, the chapters, items.py and facts.py for every chunk: never leave a half-written file
  in the film folder while a render runs (work in a scratch copy: `L034_PROJECT=<dir>` for probe_ch.py; the copy needs
  `scratchpad/L034/_kit` -> `films/_kit` (a symlink), as `make_est34.py`'s copy has).
- Openverse hung (429 retries) on 29 Dec 2026: no new photos in stage 1 (one try; nothing downloaded into the repo).
- Chatterbox: lines with spelled acronyms ("N S E", "D P", "G S T") score low on the small.en check (Whisper writes the
  letters back as a word) and burn all four attempts: the voice build took 57 min for 106 lines. That is expected; the
  medium.en check is the judge.

- (stage 3) `scene.py` builds the courier's keys as "(t_arrive − dur, previous dock), (t_arrive, dock)" per hop and adds
  `ctx.extra_keys` afterwards (sorted together): to keep the carrier somewhere off its dock (4C's locker) add a key at the
  place until the moment it should leave, and give the NEXT hop a `dur` so that "t_arrive − dur" falls just after it
  (`ctx.hop(4, 3, 269.0, dur=0.9)` with the locker key at 267.85). A key left earlier makes it drift slowly back.
- (stage 3) Marks (`Loop`, `Ring`) are z 20: on paper (`DocPage` / `NoteSheet` z 30) pass `z=40`. `InkStamp` (z 66) checks
  as text: keep its box clear of other type (OVER). `Plate` subs shrink to fit (`kit.fit`): a long sub can fall under 20 px
  (NSDL's OPERATING SINCE NOV 1996 did): shorten it. `Certificate`'s torn corner turns about its own centre.
- (stage 3) `W(i, "two months")`, `W(i, "in your name")`, `W(i, "one and a half")` (several words) work; `W(85, "But")` is
  the capital B as spoken. Lines 72 ("Now, the bill.", 0.93 s) and 85 end right before a turn: a hit on the line's LAST word
  is seen for only 0.2-0.4 s before the whip (light it on the phrase's first word).

- (stage 4) scene.py builds the courier AFTER chapters/finale.py: a cue list that needs the courier's slides cannot be built
  in finale.build. `finale.py` replaces `film.all_cues` on the instance so `_sound` runs when `render.py --cues` asks.
- (stage 4) `make_score.py` reads `sfx_cues.json` (the carrier's slides for the shaker, 3C's clock span): run `render.py
  --cues` first. Every script that reads `audio/sfx.wav` goes through ffmpeg (24-bit PCM safe).
- (stage 4) Whisper medium.en can flip one word on a line between windows (line 47: "9-nut-night" in one window, "9 that
  night" in three): re-test with `line_retest34.py` before calling it masking.

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the
      voice (built, checked with small.en and medium.en on all 106 lines, FROZEN), meta.json (description measured: 2,256
      / 3,717 bytes), photos.json + assets (3 reused: P01-P03), credits.md (draft), LAYOUT.md, the scaffold (scene.py,
      items.py, probe_ch.py), chapter 1 built, probed, checked, stripped, 720p draft with its frames sheet.
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json`
      and `fonts/` with the film (the owner's job: this stage does not commit or push).
- [x] Stage 2 (29 Dec 2026): chapters II-III (`chapters/ch02.py`, `ch03.py`), hero / typed of lines 26-56 (make_beats 0
      warnings), the STAGE-2 facts block, 18 new items, recreations R3 / R4, the 1->2, 2->3, 3->4 turns stripped, contact
      sheets, 720p drafts, checks34 0 findings (0-229 s), rule434 clean (1-56).
- [x] Stage 3 (29 Dec 2026): the 3E year placeholder ("????" until each year is spoken; re-probed every 0.25 s 204-220 s),
      chapters IV-V (`ch04.py`, `ch05.py`): OPEN QUESTION A answered (4C), B answered (5B), the contract note with dated
      rates, the CAS page, the demat tiers; the STAGE-3 facts block, 14 new items, hero / typed of 54 and 57-85 (make_beats 0
      warnings), recreations R5-R7, the 3->4, 4->5, 5->6 turns stripped, contact sheets, 720p drafts, checks34 0 findings
      (200-360 s), rule434 clean (40-85, the page quote excepted).
- [x] Stage 4 (29 Dec 2026): chapter VI (`ch06.py`: OPEN QUESTION C answered, Karvy as SEBI found, the dated reforms, the
      IPF's limit, the five lessons), the finale and end screen (`chapters/finale.py`; the right 40 % measured empty for the
      last 16 s), continuity, sound and score, the mix, Whisper on the mix, the full 1080p render with captions and its
      review, the thumbnail (the hook frame, 9.11 s), `credits.md`, the pipeline files (`tools/film_spec.py`).
- [ ] The owner: listen once; commit; upload / schedule (Fri 22 Jan 2027, 23:30 IST).

