# L039_rupee_vs_dollar: build state (read this first, then LAYOUT.md)

STATE: FINISHED (31 Dec 2026 UTC): all four stages done. Stage 4 built chapter VI (lines 81-95) and the finale (96-97) to
the standard of I-V, did the continuity pass, the sound (synthesised effects and a code-made score), the full 1080p render with
captions and its review, the thumbnail (thumb_t 23.0) and the upload files (tools/film_spec.py): see "Done (stage 4)". Nothing is
uploaded, scheduled, committed or pushed (the owner: listen once, commit, upload / schedule).

Long cinematic film, 1920x1080, **7:41.7 (461.691 s)**, 97 lines, **1,371 spoken words** (by `split()` of `spoken`), 6 takes (= the 6
chapters; lines 96-97, the finale, are inside take 6). **"Why Does the Rupee Keep Falling? And Is a Weaker Rupee Bad?"**
(59 characters: the researcher's TITLE_IDEA, kept: the searched question first (the channel's analytics: question-style
search titles work best), a second question the film pays off (III answers the first, V the second); different from the
planned Short "Was Rs 1 Equal to $1 in 1947?"; `title_alternates` in meta.json). Airs **Wed 3 Feb 2027, 23:30 IST**
(= 2027-02-03T18:00:00Z). A NEW topic, pillar **markets**, currency INR (lakh / crore), India first. Facts ONLY from the
verified research of 31 Dec 2026 (`pipeline/specs/L039_rupee_vs_dollar_research.py`, `..._sources.md`): no new research.
Related films (looks NOT reused; nothing repeated): L036 (1991 only as the banks' setting there: this film tells the 1991
PAYMENTS crisis; none of L036's Sensex, scam, SLR/CRR figures), L024 / 087 (the IDEA of inflation only, none of their US
numbers), L037 (its India 6.1% vs US 2.6% 2000-2024 is NOT quoted: this film computes 1993-2025 from index levels), 159
(Nov 2026 CPI 6.17% only as a dated aside, line 89), L034 / L030 (no overlap). Built in 4 stages: stage 1 (this) facts,
script, voice, metadata, photos, layout, scaffold and chapter I; stage 2 chapters II-III; stage 3 IV-V; stage 4 VI, the
finale, continuity, sound, the full render, thumbnail and pipeline files.

## CARE RULES (every stage, every frame; from the research file's CARE section and the brief)

- **No politics.** "The government" and "the RBI", with dates. No minister, party or Prime Minister named, shown, praised or
  blamed (the 1991 budget speeches and the Economic Survey name them: never used). Never connect a rupee move to an election
  or administration. Geopolitics only in the RBI's neutral words ("the conflict in West Asia", "sharply escalating energy
  prices", line 52). RBI governors and the 2013 Fed chairman are not named ("the RBI", "the US Federal Reserve").
- **No forecasts, no advice.** Never where the rupee "will" go, never "cheap / expensive to buy dollars now", no product,
  bank or scheme recommended (the FCNR(B) swap window is history: June-October 2026). On screen in the world:
  `F.NOT_ADVICE` "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT A FORECAST" (chapter VI at least, and the legend; the
  frame-fixed `ctx.disclaimer` is hidden: stage 4 decides). Chapter VI gives planning habits, not trades. The 3.3%-a-year
  history is never extended forward.
- **THE DATE RULE (strict).** The rate on 3 Feb 2027 will differ from every rate here. Every "today" figure carries its date
  and source ON SCREEN: `F.LATEST_LABEL` "₹92.91 PER DOLLAR · 23 DEC 2026 · FBIL REFERENCE RATE"; `F.RES_LABEL` "RESERVES
  $700.9 BILLION · AS ON 18 DEC 2026 · RBI"; Fed and RBI rates `F.AS_OF_DEC` "AS OF DECEMBER 2026". Never "today the rupee
  is X" or "latest" without the date. Prefer the decades story over the latest tick.
- **THE 2026 LOW (strict wording).** ₹96.8441 on 20 May 2026 is FBIL's weakest REFERENCE rate of 2026 up to 23 Dec, not the
  all-time intraday record (market reports put the intraday low near ₹96.96-96.97; it could be passed before airing). Never
  "record low ₹96.84" or "all-time low". On screen `F.LOW_2026_LABEL` "WEAKEST REFERENCE RATE OF 2026 (TO 23 DEC): ₹96.84 ·
  20 MAY · FBIL"; the voice says "at its weakest, in May twenty twenty-six, ... about ninety-seven rupees" (lines 53, 87).
  Where the research STORY says "record", this rule wins. Chapter VI's lesson is "a new low is a headline, not a signal".
- **Name the source type of each rate**, one per label, never mixed: RBI fiscal-year averages 1945-64 (`F.SRC_RBI_FY`),
  World Bank (IMF) calendar averages 1960-2025 (`F.SRC_WB`), New York rates for 1991 / 1993 days (`F.SRC_NY`, "in New York
  trading"), RBI reference rate 2000-2018 (`F.SRC_RBI_REF`), FBIL since July 2018 (`F.SRC_FBIL`).
- **Say "fall" one way per sentence**: "a dollar cost 57.5% more rupees" OR "a 36.5% devaluation" (1966: lines 19 / 20,
  one sentence each); never "the rupee fell 57%". 1991: about 18% (RBI / Economic Survey). 2013: RBI says 17% (22 May -> 3
  Sep); 55.52 -> 68.36 is +23.1% rupees per dollar = an 18.8% fall in value (pick one per label).
- **The inflation gap, honestly**: from 1993 (when the market set the rate) to 2025 the rupee fell about 3.3% a year while
  the India-US inflation gap was about 3.9% a year: CLOSE, not exact, and the rupee fell slightly LESS. Label it COMPUTED.
  Never cherry-pick the start year: if a start year is shown, show the 1960 honesty check too (4.6% vs 3.3%: the
  fixed-rate years held the rupee up and two devaluations caught up). India CPI = World Bank (IMF); US CPI = BLS CPI-U via
  FRED (2025 averages 11 months).
- **"Weaker" is not "worse", but don't spin it**: show the costs (oil, gold, foreign degrees, travel; pump prices +7.4% /
  +8.4% in May 2026, RBI) and that fast falls hurt (2013, 2026; "absorbers or amplifiers", RBI 4 Dec 2026). In 2026 the
  fall was sharper than some peers (Grant Thornton, single source: label it or leave it out).
- **1991 exactly as the file words it**: "the government told Parliament" (24 Jul 1991, "a mere fortnight"); "a default
  had become a serious possibility" (Economic Survey 1991-92); never "India was bankrupt". 20 tonnes leased to SBI to
  sell abroad (May 1991; the buyer is NOT named: never "UBS"); 47 tonnes shipped by the RBI to the Bank of England (July);
  together about $600 million; the pledged gold was brought back within the year.
- **Reserves honestly**: "the RBI used part of its reserves", never "the RBI spent $62 billion"; of the $61.6 bn Feb-Jun 2026
  fall, $29.1 bn was the gold PRICE. Compare 1991 with now on the SAME measure (foreign currency assets: $975 million vs
  $584.6 billion, about 600 x; total reserves $700.9 bn are a different measure: label). The RBI's 2026 sale amounts are NOT
  confirmed (LEFT_OUT).
- **Causes only where sourced** (1991: Gulf War oil, Economic Survey; 2013: the Fed's taper signal, RBI; 2026: energy
  prices, outflows, RBI statements). For 2008, 2020 and 2022 show dated facts side by side, never "because".
- **Winners / losers arithmetic** is "on paper" and COMPUTED (₹22,140 / ₹15,071 / ₹17,390 crore per rupee); no company named
  as a winner; contracts, hedges, prices and volumes all move.
- **CURRENCY NOTES**: no real banknote drawn or shown full-frame. Coins (drawn GENERIC: `items.draw_coin`, `F.DRAWN_COINS`
  on screen in 1A) and charts. A drawn note would have to be a generic block, clearly not a real note, labelled
  "illustration" (none so far). The repo's `dollar_bills_100s.jpg`: not used.
- **Not confirmed (leave out)**: the "1s 6d" sterling link; the buyer of the 20 tonnes; the RBI's 2026 dollar-sale amounts;
  the oil-bill-per-₹1 analyst figures; NSDL FPI figures beyond the file; Grant Thornton's FCNR(B) gross; the gold-duty rise.

## Honesty rules (screen)

- **Facts land at once**: `ctx.Land(...)` (no roll; `spin_from=` shows "?" until the word), a lit `Slip` (subs hidden
  until `lit_t`), an `Ink(lit_t=...)` (hidden until its word; `ghost=True` only for labels WITHOUT figures), a `LitTxt`.
  Coin rows GROW coin by coin (`CoinRow` keys), but the figure beside a row is a separate Land: no typed number ever passes
  through a wrong value; a year is never shown next to the wrong figure. A label that carries a figure is never readable
  before its word (the frame-0 hook figures are the one exception: they ARE the hook). An EMPTY groove would show a row's
  length before its word: rows that fill later have no groove (`groove=False`) or a fixed-length groove (1D, 1E).
- **Rule 5 (show a phrase one way)**: never type 3+ consecutive words the narrator says in that line (`rule439.py`; and
  `make_beats.py` for typed phrases with digits). Accepted exception (chapter I): the frame-0 question WHY DOES THE RUPEE /
  KEEP FALLING? (line 4 says it: the hook). Quotes on typed RECREATION cards are the accepted exception in later stages.
  Rule 5 bit often in stage 1 (re-worded: TIED TO THE POUND STERLING -> PEGGED TO STERLING; A BASKET OF CURRENCIES -> TIED TO
  A BASKET; the loop slips; WITH OTHER STERLING-AREA COUNTRIES -> AS THE STERLING AREA DID; AS MANY RUPEES -> IN RUPEES /
  PER DOLLAR). Watch: "weeks of imports", "a weaker rupee", "the inflation gap", "the RBI used part of its reserves",
  "does not target any specific level" (a quote card only), "on paper", "a new low is a headline".
- **Chronology lint** (make_beats reads any 4-digit 1000-2099 number in `text` as a year; take 1 is exempt): after the hook,
  years in `text` only move forward: take 2 1990, 1991, 1992, 1993; take 3 1993, 2013; take 4 2026; take 5 2026 (FY2024-25 is
  written "FY", which the lint does not read); take 6 2026. Back-references in the voice use words ("the taper tantrum",
  "four years earlier"). Years on screen only are free. The voice is frozen anyway.
- Honesty labels in facts.py: `F.RECREATION`, `F.COMPUTED`, `F.NOMINAL` ("ALL ₹ FIGURES NOMINAL"), `F.ILLUSTRATION`,
  `F.DISCLAIMER`, `F.NOT_ADVICE`, `F.DRAWN_COINS`. Recreations go in photos.json `recreations` (none in chapter I; add R1,
  R2 ...).

## The look (details in LAYOUT.md)

**THE GADDI.** The floor of an old Indian exchange house seen from straight above in late-afternoon light: white cotton
gaddis (tufted floor mattresses) in six long runs (one per chapter; rows go DOWN; odd rows run right, even rows left), a row
of white bolsters along the top of each run, dark polished sheesham strips between the runs (under the burned captions),
low writing desks / tied ledgers / brass trays / cash boxes between the stations, engraved brass plaques at the row ends
(J: numeral, title, sub; U: the payoff engraved as the chapter ends; the J numeral filled with peacock enamel as its chapter
starts), warm light through a carved jaali window in soft patterned patches drifting slowly. **THE UNIT: ONE COIN = ₹1**
(a rate = a row of coins in a wooden groove beside a brass rule; rows compared side by side share one coin size); for
dollar amounts **ONE BRASS TOKEN = $1 BILLION** (stages 2-4); for import cover **ONE SQUARE = ONE WEEK OF IMPORTS** (1B).
Physical objects that move and change (coin rows that grow, a cotton thread that ties the rate to sterling / a basket and
SNAPS in 1991, a brass bar that shortens, tied ledgers for the open questions, a crate of gold bars, week slips); cream
paper slips for labels and sources only; ink printed on the cotton for headings and figures. **ONE accent: PEACOCK** (a deep
peacock blue-green). Type: Eczar (fig / head), Martel Sans (cond / condb / label), Martel (serif), Kalam (hand). New for the
channel (checked against `films/*/STATE.md` and `pipeline/briefs/looks_used.txt`).

## Done (stage 4, 31 Dec 2026): chapter VI, the finale, continuity, sound and score, the full render and review, thumbnail, upload files

Files stage 4 added or changed (git untouched; the owner commits): `chapters/ch06.py`, `chapters/finale.py` (new; it holds
`_sound`, the film's whole cue list, built when `render.py --cues` asks for it), `make_score.py`, `make_sfx.py`, `mix_final.py`,
`burn_captions_end.py`, `render_final.py` (new; L038's methods, this film's sounds, score and settings), `sfx_cues.json` /
`sfx_cues_final.json`, `audio/score.wav`, `audio/sfx.wav` (24-bit), `audio/mix_music.wav` (the ducked score stem), `audio/mix.m4a`
(all derived; rebuilt by the commands below; `mix_final.py` writes and uses `audio/duck_key.wav`, deleted after the mix),
`facts.py` (a **STAGE-4 BLOCK** above the "later stages" line, written by `insert_block39_s4.py`: everything outside it is
byte-identical to stage 3's facts.py, md5 7a1c8537...; **md5 after stage 4: 15f57259e467a64fa9be473c80d35a6d**; every assert
passes), `items.py` (a stage-4 section at the END, listed in its docstring: `Cushion`, `Rod`, `Glint`, `GlowBox`, `HabitRail`,
`CutNum`; nothing above it changed), `script.json` (hero / typed of lines 81-97 by `heroes39_s4.py`; id / text / spoken / gap_after
of all 97 lines asserted unchanged), `beats.md` (0 warnings), `photos.json` (P01's `used` adds 6A; recreations R11-R12),
`credits.md` (rewritten from the film), `meta.json` (`thumb_t` 23.0 and its note; two chapter titles made plainer: "Fast falls,
and four habits" (line 81), "The three answers, and back to 1947" (line 92); nothing else), `LAYOUT.md` (VI and the finale as
built), this file. **The voice files are unchanged** (md5 of `audio/takes/*.wav`, `narration.m4a`, `timing.json`, `words.json`
equal to `tools/long_film/L039/voice_hash.txt`). scene.py and chapters 1-5 untouched. Chapter 6 and the finale were built in a
scratch copy (`scratchpad/L039/s4/dev/L039_rupee_vs_dollar`; audio / assets / fonts symlinked) while chapters 1-5 rendered.

### What chapter 6 contains (VI · WHAT YOU CAN TAKE, lines 81-95; row 6, y 15,000, travelled LEFT, 6A at x 27,000 ... 6F at 0)
The module's docstring has every detail. Every figure / date lands on its word ("?" until then); labels arrive on their words.
- **6A (81-82) WHEN IT FALLS FAST**: the film's two fast slides on ONE coin size (D = 32, ₹0-₹100; ONE COIN = ₹1 · ONE SCALE FOR
  BOTH ROWS): 2013 (3C's row) fills to 55.52 on "taper" (22 MAY · ₹55.52 · RBI REFERENCE RATE) and steps to **₹68.36** · 28 AUG
  2013 on "tantrum", **98 DAYS**; 2026 (4A's row) fills to 89.98 on "twenty" (1 JAN · ₹89.98 · FBIL REFERENCE RATE) and steps to
  **₹96.84** on "twenty-six" with the exact WEAKEST REFERENCE RATE OF 2026 (TO 23 DEC): ₹96.84 · 20 MAY · FBIL (never "record");
  the RBI's own words typed on a RECREATION sheet on "says" (RBI · 4 DEC 2026 · GOVERNOR'S STATEMENT · PARA 17: "Exchange rate
  adjustments can be absorbers / or amplifiers of macroeconomic shocks, / depending on the scale of movement…"), marked on
  "absorbers" and "amplifiers"; P01 beside it (THE RBI, MUMBAI / PHOTO: DESIBOY101 / CC BY 4.0 · SEP 2024). 5C's pump dials are
  not re-shown.
- **6B (83-85) HABITS, NOT PREDICTIONS** (on "four"; rule 5: not FOUR HABITS · NO FORECASTS); **F.NOT_ADVICE** FOR EDUCATION ONLY
  · NOT FINANCIAL ADVICE · NOT A FORECAST printed on the cotton on "forecasts" (readable from line 83, never seen in line 95);
  THE RAIL: four numbered cream slips at the foot of 6B-6E (`items.HabitRail`), each lit on its number word, the earlier ones in
  muted ink, the current one framed peacock: 1 BUDGET THE ₹ COST / PLUS A BUFFER ("One") · 2 A LOW IS NEWS / NOT A PREDICTION
  ("Two") · 3 WATCH THE CAUSES / NOT DAILY MOVES ("Three") · 4 RBI DAMPS SPEED / NO TARGET LEVEL ("Four"); line 84: PAID IN
  DOLLARS: DEGREE · TRIP · LOAN ABROAD on their words, a generic suitcase, a $ weight lit on "dollars", the arrow on "plan", a ₹
  weight on "rupees", a tufted white cushion with peacock piping slides into its dashed place on "cushion" (BUFFER); line 85: the
  slip ONE SUM, TWO DATES / $50,000 · ILLUSTRATION / COMPUTED AT RBI RATES on "fifty", two price tags on the suitcase: **≈ ₹27.8
  LAKH** / 22 MAY 2013 / ₹55.52 · RBI on "twenty-seven", **≈ ₹34.2 LAKH** / 28 AUG 2013 / ₹68.36 · RBI on "thirty-four", and the
  gap **+ ≈ ₹6.4 LAKH** / IN 98 DAYS · COMPUTED beside the cushion on "ninety-eight" (asserted = $50,000 × (68.36 − 55.52)).
- **6C (86-87) AFTER THE LOW**: habit 2 lit on "Two"; one row on 4A's ₹0-₹100 rule (D = 28) from 1 JAN · ₹89.98 · FBIL (4A's start,
  from arrival) steps to 96.84 coins on "ninety-seven" (**₹96.84** · 20 MAY 2026 · FBIL beside the row's end) and back to 92.91 on
  "ninety-two": the dated label is replaced at once (`items.CutNum` / `CutTxt`: **₹92.91** · 23 DEC 2026 · FBIL), the removed coins
  outlined (dashed peacock); under the row the exact LOW_2026_LABEL (lit from "weakest", figure on "ninety-seven") and THE LATEST
  RATE IN THIS FILM: ₹92.91 PER DOLLAR · 23 DEC 2026 · FBIL REFERENCE RATE (F.LATEST_LABEL) on "ninety-two"; THE SAME ROW · 217
  DAYS LATER · COMPUTED. Both FBIL; never "record".
- **6D (88-90) THE DRIVERS, DATED**: habit 3 lit on "Three"; five objects in one row (ONE SCALE FOR ALL FOUR: 0–10% A YEAR):
  INFLATION · NOV 2026 (lit on "inflation"): two dials, INDIA **6.17%** on "six" (CPI · MoSPI / PROVISIONAL), US **≈ 3.7%** on
  "three" (BLS CPI-U VIA FRED / COMPUTED), CONSUMER PRICES OVER 12 MONTHS; OIL · NOV 2026 AVERAGE (on "oil"): the drum glints,
  **$93.3** A BARREL / INDIAN CRUDE BASKET / PPAC VIA RBI / 4 DEC 2026; RATES · AS OF DEC 2026 (on "interest"): US FED
  **4.00–4.25%** on "quarter" (TARGET RANGE / FROM 10 DEC 2026; a ghost tick at 4.00) and RBI REPO **6.00%** on "six" (FROM 4 DEC
  2026 / RBI). Rule 5: AS_OF_DEC "AS OF DECEMBER 2026" would type line 90's own words -> AS OF DEC 2026 (`S6D_ASOF`, the same date).
- **6E (91) SPEED, NOT LEVEL**: habit 4 lit on "Four"; 4F's chart recorder again (ILLUSTRATION · NOT DATA): the damper engages on
  "smooths" and the trace calms (HOW FAST: RBI SMOOTHING / A BRAKE, NOT A WALL / WHERE IT SITS: MARKET FORCES on "smooths" /
  "speed" / "level"); ledger B (4C's answer) seen again, open, its pencil answer (B · hold the line? / 1 · no level, no band / 2 ·
  damps fast swings), "1 · no level, no band" ringed on "says", the slip ITS OWN WORDS, IN IV / RBI · 5 JUN 2026 / GOVERNOR'S
  STATEMENT (no second quote sheet).
- **6F (92-95) THE THREE LEDGERS, OPEN**: three tied ledgers A, B, C (1C's look) ping on their questions ("falling", "stop", "bad")
  and are untied and opened on their answers ("Mostly", "slows", "Not"); in pencil (re-worded, rule 5): A · the long climb / prices:
  the trend / oil, flows: swings; B · hold the line? / no level promised / it damps the speed; C · weaker = worse? / not on its own /
  fast falls hurt; OPENED IN III / IV / V written on the inside covers; **1C's own three ledgers (`ctx.loops`) are untied at the same
  moments** (silent: the camera is at 6F; the finale's whole room shows them open); line 95: WHERE THE RATE GOES NEXT: / NOT SHOWN
  HERE (laid out pale, lit on "None" / "next") and a stamp FOR EDUCATION ONLY / NO ADVICE · NO FORECAST on "advice" (rule 5: line 95
  says "not a forecast"); the peacock arrow out LEFT at E(95) - 0.05; Veil at E(95) + 0.1; last key E(95) - 0.15.
- U6 is **PAYOFF_OVERRIDE[6]**: CLOSED VI · WHAT YOU CAN TAKE / BUDGET IN ₹ · KEEP A BUFFER · WATCH THE CAUSES / HABITS, NOT
  FORECASTS (stage 1's draft had NOT_ADVICE as the accent line: too long to read in the short hold; the closing rows carry it).

### The finale (`chapters/finale.py`)
- The turn onto U6 at `ctx.t_final` = E(95) + 0.1, held E + 0.50 .. E + 1.00 (zoom 0.62-0.63; the payoff whole by E + 0.95); the
  lift-off 444.09 -> 445.64 s (= L(96) - 0.45; 1.55 s): ONE zoom about a fixed point (16 keys, smoothstep in log zoom) to the whole
  room at `ctx.Z_END`, centred at `ctx.END_AT` (6-54 % across, 20-56 % down). Every station's small type fades from t_go + 0.25
  (Txt / Num get a t_out; other items through `items.type_fade`; U6's at t_go + 0.7); the chapter veils lift (the six rows read
  evenly, top to bottom, the J numerals I-VI peacock); the board's legend card under row 6 is left out (`ctx.board.legend = ()`).
- Line 96: 1A's two coin rows glow peacock (`GlowBox` + `Glint`) and are ringed: the 1947-48 row on "Seventy-nine" with **79 YEARS**,
  the 23 Dec 2026 row on "twenty-eight" with **· ×28** (Eczar, 34 px caps) above the room. Line 97: two rods from ₹0 on one scale
  above the room (`items.Rod`; the part to 1993's ₹31 pale): ACTUAL (NEW YORK) draws on to **≈ ₹87** on "climb", PRICE-GAP PATH to
  **≈ ₹105** on "gap" (2025; 1993 = ₹31 · COMPUTED: New York calendar averages, as 3B; the path = 1993's rate × the India ÷ US CPI
  ratio = G93's ppp_rate, asserted); never extended past 2025, no forecast.
- From L(96) + 0.1 the closing rows under the room: FOR EDUCATION ONLY · NOT FINANCIAL ADVICE / NOT A FORECAST · ALL ₹ FIGURES
  NOMINAL (Martel Sans, 24 px caps as fitted, 64.5 % / 68.5 % down, left of 53.5 %; not words of lines 96-97). Everything is
  left of 54 % (asserted for the landing and the end zoom). The frame-fixed `ctx.disclaimer` is never shown. End captions centred
  under the room at 30 % and kept left of 58 % (`burn_captions_end.py`).

### Sound
- Effects (`finale._sound` re-voices the items' own cues by item class (`VOICE`) and adds placed cues; `make_sfx.py` synthesises
  THE GADDI's world and writes `audio/sfx.wav` (24-bit PCM) and `sfx_cues_final.json`): **221 cues** after the word guard (41
  turned down, 1 left out): room 46 (a quiet room in the afternoon: a ceiling fan turning far off, its air swelling at the blade
  rate, and a faint street murmur through the jaali, all under 1 kHz, 12 s segments every 10 s from the end of line 1), air 54
  (camera glides; the lift-off), pencil 22, slip 16 (slips, tags, the habit rail), coin 15 (coins clinking into a wooden groove as
  a row grows), tick 14 (dials, week slips, baskets), token 13 (brass tokens), string 6 / page 6 (a ledger's string untied, its
  cover swung open), engrave 6 (the payoffs engraved), enamel 5 (the J numerals), bar 4, crate 3, weight 3, stamp 2, scratch 2 (the
  recorder), cushion 1, lid 1 (the strongbox), snap 1 (1F's thread), paper 1. Restraint as L036-L038 (one of a kind per gap, hits
  nudged into the gaps between words, no small tick on a line's first word, lines 89-90 sparser and softer); the hook (line 1) is
  the voice alone; 1C's ledgers opening far away in VI are silent. No cash-register ding, no siren, no sting.
- Score (`make_score.py`, made in code): **"an afternoon in the exchange house": soft vibraphone-like chords (struck-bar partials,
  soft mallets, a slow 3.4 Hz motor tremolo), a plucked upright-bass-like line, a very soft brushed swish on the off-beats and a
  felt pad for still moments, in B-flat major at 84 bpm**: I curious (Bbmaj7 - Gm7 - Ebmaj7 - F6), II tense, 1991 (Gm - Eb - Cm - D7,
  a quicker tremolo, the bass in quarters, no brush), III questioning (Ebmaj7 - Dm7 - Cm7 - F7sus4, rising arpeggios, the brush
  enters), IV watchful, the turn to G minor (Gm - Gm/F - Ebmaj7 - D7sus4, a chord a bar, the pad), V measured (Bb - F/A - Gm7 -
  Ebmaj7, quarters), VI warm and steady (Ebmaj7 - Bb/D - Cm7 - F, with the pad) with **lines 89-90 held LEVEL** (the dated drivers:
  the pad alone, the pre-duck held; `mix_final.py`'s steady duck key); turns: one soft vibraphone chord on each payoff and the next
  chapter's root in the bass; the finale: Ebmaj7 under the lift-off, Cm7 on "Seventy-nine", F on "twenty-eight", **Bbmaj9 on
  "prices" (452.99 s)**: a slow vibraphone roll up the chord and a low Bb, 4 dB lower after the voice, faded with the picture.
  Low-passed at 3.2 kHz (energy above 4 kHz 1.6e-7 of the total); 8 dB pre-duck, −20 dB above 650 Hz under every word, soft words
  −12 dB, no new chord in the 0.45 s before a line. The ducked score stem measures **−37.1 LUFS** under the −15 LUFS mix. Not
  L025-L038's instruments, keys or tempi (the brief's example followed in spirit).
- Mix (`mix_final.py`: the skill's mix_soundtrack.py imported unedited, limiter at 0.76, the steady duck key over lines 89-90;
  `--music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4`)
  -> **−15.0 LUFS integrated, true peak −1.6 dBTP, LRA 2.6**. Per word (`word_mask35.py`, voice vs score + effects in 1-4 kHz,
  read through ffmpeg so the 24-bit sfx.wav is read right): **0 of 1,371 words under 8 dB**, 22 under 10 dB.
- Whisper medium.en (beam 5; soundfile -> numpy) on the final mix, line by line (`mix_check35.py`;
  `scratchpad/L039/s4/mix_check.json`): **mean 0.971**; every line under 0.97 hears the same in the bare voice (number formats;
  "pie say" for paise in 17; "Ruby" for rupee in 10, 29, 57, 77, 92 (medium.en hears it in the bare voice too: the frozen voice's
  own; captions read "rupee"); "lack" for lakh in 75; "weak or" in 76 and 94; "tons" for tonnes) except **39**, where the mix reads
  "U.S." and the voice "US" (spelling only, every word heard): no word masked. The lines STATE asked for: **1** "3 rupees, 32 paise"
  and **22** "17 rupees 50 paise" heard right; **13** "is a weaker rupee actually bad?" exact; **29** "the Ruby was cut" in both
  the mix and the bare voice (as stage 1 found with medium.en).

### Continuity pass
- On the render (`out/review_sheet24.jpg`, `out/review_stations.jpg`, `out/review_six.jpg`, `out/review_turns.jpg`,
  `out/review_end.jpg`, `out/review_captions.jpg`): the three open questions are answered the same way (a NEW ledger untied and
  opened, the answer in pencil: A in 3A, B in 4C, C in 5F) and recapped at 6F with three ledgers like 1C's; 1C's own three open in
  VI and lie open in the whole room; 3C's 2013 row and 4A's 2026 row return in 6A on one coin size; 4A's row returns in 6C (from 1
  Jan to the low and back to 23 Dec); 5D's suitcase returns in 6B with a twist (the cushion); 4C's ledger B and 4F's recorder return
  in 6E; 1A's two rows glow in the finale; the RECREATION sheets keep one style; every U payoff and J numeral reads (U1-U6, J2-J6).
  Chapters 1-5 needed no change (U2-U5 keep stage 1's PAYOFF drafts: rule-5 clean, each read whole as the camera glides away).
- The cut: `camcmp39.py` (camera and focus identical for frames 10,700-11,016 with the placeholder chapter 6 and the real one) and
  `pixcmp39.py` (frames 300, 10,500, 10,950, 11,016 pixel-identical, max difference 0), so chapters 1-5 were rendered while chapter
  6 was built and the parts join without a seam.

### Render and review
- `render_final.py` (detached with `nohup setsid`): 30 chunks of ~460 frames, a fixed cut at frame 11,017 (367.2 s, the 5 -> 6
  turn's mid-point), 1920x1080, crf 18. Chapters 1-5's 24 chunks rendered while chapter 6 was built (2,598 s on 3 workers); the 6
  chunks of chapter 6 and the finale in 580 s; after the review three of them (c024, c027, c028) re-rendered (361 s); joined
  losslessly and muxed with `audio/mix.m4a` -> **`out/final.mp4`: 13,851 frames, 461.70 s (7:41.7), 1920x1080, 30 fps, 1.18 GB**.
  The chunks were deleted once the final files existed and were reviewed (`out/final_chunks.json` keeps the plan;
  `render_final.py` re-renders missing chunks, but needs all 30 to join again).
- Reviewed on the render: 24 evenly spaced frames, every station named in the brief (1A, 1B, 1D, 1F, 2B, 2C, 2E, 3B, 3C, 3D, 3E,
  4A, 4B, 4D, 4E, 5A, 5B, 5D, 5E), 6A-6F at two moments each, every turn (U1-U5, J2-J6, U6, the lift-off), the end window (12
  frames 445.8-461.4 s) and the captions over the cotton, a turn and the end screen. **End screen measured** (`endcheck35.py`, the
  right 40 %, full height, every 0.5 s from 445.691 s on `out/final.mp4`): only the dark room: the largest local edge 5.0 luminance
  levels (grain; a content frame gives 79), mean luminance 22.1. 4A (judged dense by stage 3) reads in the render: kept.
- Found and fixed on the render (c024, c027, c028 re-rendered): 6A's RECREATION footer touched the quote's last line (the sheet made
  taller); 6E's citation slip had "RBI" alone on a row (now RBI · 5 JUN 2026 / GOVERNOR'S STATEMENT); 6F's bottom right was empty
  until line 95 (NOT SHOWN HERE now laid out pale from arrival). Found and fixed during the build (dev probes and 1080p sheets, before
  the render): 6A's rows, labels and quote sheet crowding (re-laid: years left of the rows, flags under them, sources in the flags);
  6B's honesty line ran into the heading (its own line now), a blank slip for 8 s (ONE SUM, TWO DATES laid out, the figures on
  "fifty"), the weights moved off the suitcase; 6C bare during line 86 (the row from 1 Jan, the labels laid out pale) and its date
  label at the 95 % edge (D 30 -> 28); 6F's three ledgers too small in one row (now a 2 x 2 grid with line 95 bottom right); the
  rail's texts under 20 px (re-worded and the discs made smaller); the finale's band crowded and its warm glow invisible on the
  light cotton (one line of figures, the rods with their names beside them, a peacock glow and rings).
- Captions: `burn_captions_end.py` (the skill's highlighter style, imported unedited; end-screen chunks centred under the room at
  30 % and kept left of 58 %; a figure never split from its unit or range; names never split: State Bank of India, Bank of England,
  US Federal Reserve, Gulf War, West Asia, Economic Survey, taper tantrum) -> **`out/final_captions.mp4`** (1.04 GB, 13,851 frames,
  941 s on 3 workers); `out/captions.srt` (252 cues; text from script.json: "rupee", "paise", "lakh", "crore", ₹92.91, ₹96.84,
  $584.6 billion, 6.17%, 4 to 4.25%, ₹27.8 lakh whatever Whisper hears). `tools/noise_scan.py out/final_captions.mp4`: **0 / 1846**.

### Thumbnail and pipeline
- Compared at 540 px wide (`scratchpad/L039/s4/thumb/cmp540.png`): (a) the hook frame on 1A at 15.0 s (×28 landed) and at 23.0 s
  (everything landed: the question underlined, BIGGER NUMBER = WEAKER RUPEE lit), (b) 4A's ₹96.84 frame (252.9 s) and 5F's WEAKER ≠
  WORSE (365.0 s). `tools/film_thumb.py` takes a long film's frame as is (time only): no tighter framing exists. **Chosen: (a) at
  `thumb_t` 23.0 s**: WHY DOES THE RUPEE / KEEP FALLING? in big Eczar, ₹3.32 (1947-48 · RBI) and ₹92.91 with its date and source on
  the frame (23 DEC 2026 · FBIL REFERENCE RATE), ×28 in big peacock, and the read-the-rate slip; the title's promise honestly;
  nothing mid-move, no '?', no person, no logo, no banknote. (b) 4A is dense and its type small at phone size; 5F answers only
  the second question.
- `python3 tools/film_spec.py films/L039_rupee_vs_dollar` -> `pipeline/specs/L039_rupee_vs_dollar.json`, `output/L039_rupee_vs_dollar.mp4`
  (re-encoded crf 21 from the captioned master: 611 MB, 461.70 s, 1920x1080, 13,851 frames; noise_scan 0 / 1846),
  `output/L039_rupee_vs_dollar_thumb.png` (1440 x 810, 1.87 MB < 2 MB; looked at), `output/L039_rupee_vs_dollar_chapters.txt`:
  **16 chapters, the first at 0:00, the shortest 15 s**: 0:00 Why does the rupee keep falling? · 0:24 1991 vs 2026: the strange part
  · 0:51 The fixed years: tied to sterling · 1:11 6 June 1966: one event, two measures · 1:44 1991: two weeks of dollars · 2:30
  1992-93: the market takes over · 2:45 Force 1: prices · 3:06 Force 2: money flows · 3:23 Force 3: the current account · 3:56 2026:
  the slide · 4:13 What the RBI does · 4:43 The swap window · 5:08 Who wins, who loses · 5:45 Is a weaker rupee bad? · 6:08 Fast
  falls, and four habits · 7:06 The three answers, and back to 1947.
- The description as `pipeline/upload.py` `build_body(spec, chapters=<chapters.txt>, privacy="private",
  publish_at="2027-02-03T18:00:00Z")` builds it (`measure_desc39s4.py`, `scratchpad/L039/s4/description_final.txt`): **4,395 bytes**
  (under the 4,700 asked; limit 5,000); the localized ones 848-4,764 bytes (es the longest, all under 5,000). meta.json's description
  is stage 1's (sources with dates, the dated "today" figures, the 2026-low wording, the computed-figures note, "All ₹ figures
  nominal", `F.DISCLAIMER` verbatim): not changed. The research files are untouched.
- Disk: the 720p drafts, the render chunks and the caption burner's parts were deleted; `out/` keeps `final.mp4` (1.18 GB),
  `final_captions.mp4` (1.04 GB), `captions.srt`, the contact / strip sheets and the review sheets; 9.9 GB free at the end.

### Checked (stage 4; final code, final timing)
- `checks39.py films/L039_rupee_vs_dollar 365 461.6 0.25`: **0 findings** (chapter 6, the 5 -> 6 turn, the U6 turn, the lift-off, the
  end screen). `rule439.py films/L039_rupee_vs_dollar 1 97`: only the accepted exceptions (line 4's hook question; the quotes on
  typed RECREATION sheets: 25, 28, 33, 52, 58, 59, **82** (the RBI's 4 Dec 2026 words)). `make_beats.py`: **0 warnings**.
  `python3 films/L039_rupee_vs_dollar/facts.py`: every assert passes. The voice files' md5 match `voice_hash.txt`.
- `out/contact_ch06.jpg` (16 stills), `out/contact_ch07.jpg` (the finale) and `out/strips_ch06.jpg` (J6 -> 6A, every station move,
  6F -> U6 -> the lift-off) from the final code; the review sheets from the render.

### Unsure (stage 4)
- **Judged without playback**: the effects and the score by measurement only (levels, the voice band per word, Whisper on the mix).
  Whether the vibraphone reads as a soft vibraphone rather than a bell, the upright bass as a plucked bass rather than a thump, the
  brush as a brush rather than hiss, the room as a fan and a street rather than rumble, is the owner's ear (`make_score.py`'s mix line
  `V * 0.70 + B * 0.62 + P * 0.55 + S * 0.30 + FIN * 0.80`; `finale._sound` room gain 0.022). The score follows the brief's own
  example (B-flat major, 84 bpm, vibraphone, upright bass, brush) closely.
- **"Ruby"**: medium.en hears "Ruby" for "rupee" in lines 10, 29, 57, 77, 92 in the bare voice as well as in the mix (the frozen
  voice's own; stage 1 accepted line 29); the captions read "rupee". Worth a listen to 10 and 92 (line 92 repeats the hook's question).
- **The finale's actual rate is ≈ ₹87 (New York calendar average 2025, ₹87.15)**: the brief / LAYOUT write ₹87.16, which is the World
  Bank's 2025 average; the price-gap path ≈ ₹105 is computed on the New York base (G93), so both rods use the New York series (one
  source type per label) and show "≈ ₹87".
- **AS OF DEC 2026** stands for F.AS_OF_DEC at 6D (rule 5: line 90 says "As of December twenty twenty-six"); the Fed's range carries
  FROM 10 DEC 2026 and the repo FROM 4 DEC 2026 (both in the research).
- **The added figures** (all computed from existing constants, asserted in the STAGE-4 block): + ≈ ₹6.4 LAKH (6B: the 2013 gap for
  the $50,000 illustration), 217 DAYS LATER (6C), the Fed's lower bound 4.00 (= 4.25 − 0.25, matching the research's 4.00-4.25%).
- **U6 is overridden** (stage 1's accent NOT_ADVICE was too long for the 0.5 s hold); the honesty line stays in the world at 6B, the
  stamp at 6F and the closing rows.
- **The closing rows are 24 px caps** (the brief: about 28 px): Martel Sans is wide, and at 28 px FOR EDUCATION ONLY · NOT FINANCIAL
  ADVICE would cross 54 % (fitted to end left of 53.5 %). The finale's band above the room carries 34 px (79 YEARS · ×28) and 20.5-22
  px caps (the rods' names and values).
- The localized descriptions reach 4,764 bytes (es; under YouTube's 5,000); the main one is 4,395.
- `pipeline/briefs/looks_used.txt` is still not edited (pipeline is read-only for film stages): add THE GADDI when the film ships.

### Added in stage 4
- `chapters/ch06.py`, `chapters/finale.py` (with `_sound`), `make_score.py`, `make_sfx.py`, `mix_final.py`, `burn_captions_end.py`,
  `render_final.py` (`[workers] [upto_s|-] [from_s]`), `sfx_cues.json`, `sfx_cues_final.json`, `out/final_chunks.json`,
  `out/review_*.jpg`, `out/contact_ch06.jpg`, `out/contact_ch07.jpg`, `out/strips_ch06.jpg`, `out/captions.srt`.
- `items.py`: `Cushion`, `Rod`, `Glint`, `GlowBox`, `HabitRail`, `CutNum` (at the END; nothing above changed).
- `facts.py` STAGE-4 BLOCK (asserted from the blocks above and the research docstring): `SRC_GOV1226`, `SRC_MOSPI`, `SRC_USCPI`;
  `S6_HABITS`, `S6A_*` (incl. the quote `S6A_Q`), `S6B_*` (incl. `S6B_GAP`), `S6C_*`, `S6D_*` (incl. `S6D_ASOF`), `S6E_*`, `S6F_*`,
  `PAYOFF_OVERRIDE` (U6), `SF_*` (79 YEARS, ×28, the rods: `SF_R93`, `SF_PATH`, `SF_ACT`), `END_ROWS`.
- Helpers (in `scratchpad/L039/tools/` and `tools/long_film/L039/`, README updated): `insert_block39_s4.py`, `heroes39_s4.py`,
  `facts/stage4_block.py`, `items/stage4_items.py`, `camcmp39.py`, `pixcmp39.py`, `review39.py`, `endcheck35.py`, `mix_check35.py`,
  `measure_desc39s4.py`, `cuekinds38.py`.

### Rebuild (stage 4's commands)
```bash
cd /home/user/money-channel
P=films/L039_rupee_vs_dollar; S=.claude/skills/cinematic-film/scripts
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

## Done (stage 3, 31 Dec 2026)

- **The ch3 honesty fix** (`chapters/ch03.py`): 3D now says what its two trays leave out: from line 48 (+0.55 s after
  "twenty-one") NOT SHOWN: EVERY OTHER IMPORT AND EXPORT OF GOODS, / SERVICES BOUGHT ABROAD, AND INCOME FLOWS (`F.S3X_NOTE`,
  under the EARNED tray); 3E carries it from arrival to the end (through the deficit's landing): NOT PICTURED: OTHER GOODS
  TRADE, SERVICES BOUGHT / ABROAD, INCOME FLOWS · THE DEFICIT COUNTS THEM ALL (`F.S3X_NOTE_E`, between the remittances and the
  deficit). No figure; rule 5 clean; 3D / 3E re-probed at 1080p and in `out/contact_ch03.jpg` (re-made with stage 2's extras).
- `chapters/ch04.py`, `chapters/ch05.py` (below); hero / typed of lines 52-80 (`heroes39_s3.py`; make_beats **0 warnings**;
  text / spoken / gap_after of all 97 lines asserted unchanged; the frozen voice files' md5s re-checked OK against
  `tools/long_film/L039/voice_hash.txt`); a **STAGE-3 BLOCK** at the end of `facts.py` (`insert_block39_s3.py` +
  `facts/stage3_block.py`, between `# >>> STAGE-3 BLOCK BEGIN` / `# <<< STAGE-3 BLOCK END`, below the STAGE-2 block and above
  the "later stages" line; the script asserts everything outside it equals stage 2's md5 f100aa66...). **md5 of facts.py
  after stage 3: 7a1c85372c317d5040cde825b7f1b44c** (= stage 4's protected base; includes the reviewer's one-word fix S4E_LEG1 "NOW" -> "FIRST"). The block holds every on-screen string of
  IV-V (`S4A_*` ... `S4F_*`, `S4_RES*`, `S5A_*` ... `S5F_*`, `S5_CR*`, `S5_PAPER`) and the 3D / 3E note (`S3X_*`), dated source
  labels (`SRC_GOV0626` RBI · 5 JUN 2026, `SRC_GOV_DOC`, `SRC_WSS`, `SRC_FCNR`, `SRC_BOP_Q2`, `SRC_FRED`, `SRC_REER`), the
  QUOTES (`S4A_Q`, `S4C_Q1`, `S4C_Q2`: asserted word for word with stage 2's `_q`), `S4A_LOW_T` / `S4A_LOW_F` (= `LOW_2026_LABEL`
  split at ": ", asserted to rejoin; never "record"), the reserves points `S4_RES` (27 Feb, 26 Jun, 4 Sep, 18 Dec: total / FCA /
  gold / SDR + IMF, asserted: the 2026 high and low), the fall `S4D_FALL_N` (32.06 FCA + 29.09 gold + 0.41 SDR / IMF = 61.6,
  gold share 47 %, COMPUTED), `TOKEN_X_RS1_CRORE` ($1 bn × ₹1 = ₹100 crore, asserted to give 22,140 / 15,071 / 17,390), the
  tuition tags (₹39.33 / ₹46.45 lakh, +18 %), `REL_PRICES_FY25` (REER ÷ NEER = 1.16: India's prices ≈ 16 % above its partners'
  since 2015-16, COMPUTED). No new research; no figure typed by hand.
- `items.py`: new items at the END (docstring lists them): `Strongbox` / `StrongLid`, `BrassTray`, `ReserveChart`, `Dial`,
  `MoveWeight`, `ArcArrow`, `DropCoin`, `Sheen`, `InkStamp`, `Suitcase`, `Recorder`, `CutTxt`. Earlier items unchanged.
  `photos.json`: P01 (4B) and P05 (5D) placed with credits beside them (`used`); **P05 now has `crop` [0.27, 0.40, 1.0, 1.0]**
  (the bags only: no airline sign / logo, no person); only the photos were re-graded (`prep_assets.prep_photos`: P01-P04's
  prepped files byte-identical, P05 re-cut); recreations R7-R10 added.

### What chapter 4 contains (`chapters/ch04.py`, row 4, y 9,000, running LEFT, stations 4A..4F at x = 27,000 ... 0)

Station map (adjusted from LAYOUT's plan so no station is crowded or short): 4A 52-55 · 4B 56-57 · 4C 58-59 · 4D 60-62 ·
4E 63-65 · 4F 66-67.
- **4A (52-55) 2026 · THE SLIDE** (heading on "twenty-six"): the RBI's words typed on a RECREATION sheet on "Energy" (RBI · 5 JUN
  2026 · GOVERNOR'S STATEMENT: "…the continuing geopolitical impasse in West Asia, as sharply escalating energy prices…"),
  marked on "sharply"; the 2026 coin row (D = 24, ₹0-₹100, no groove; 1 JAN · ₹89.98 · FBIL from arrival) steps to 96.84 coins
  on "ninety-seven": **₹96.84** (peacock) and the exact label WEAKEST REFERENCE RATE OF 2026 (TO 23 DEC): (on "weakest") /
  ₹96.84 · 20 MAY · FBIL (on "ninety-seven"); the broad dollar index dial (BROAD DOLLAR INDEX · FRED, 100-140): its needle
  barely moves on "stronger" (2 JAN · 119.61 is replaced by 20 MAY · 119.16 at once; a ghost tick where it stood), BARELY
  MOVED: −0.4% · COMPUTED; the oil drum glints on "oil" and **$114.5** lands (A BARREL · INDIAN CRUDE BASKET / APR 2026 AVERAGE /
  PPAC VIA RBI · 5 JUN 2026); on "money" 16.4 tokens fly out of the dashed INDIA tray off the station and **$16.4 BN OUT** lands
  (FPI NET OUTFLOWS · FY2025-26 / RBI · 8 JUN 2026). The row does NOT settle back to ₹92.91 (that is 6C's habit 2).
- **4B (56-57) FOREIGN EXCHANGE RESERVES** (chapter IV's revealing move): the camera arrives pushed in (zoom 1.55) on a closed
  brass-bound sheesham strongbox; the lid swings up on "reserves" and the camera pulls back (hold at +1.0 s): 700.9 tokens
  (3D's size, columns of 20) in four compartments: FOREIGN CURRENCY ASSETS (on "dollars") / DOLLARS AND OTHER CURRENCIES (on
  "currencies") / **$584.6 BN**, GOLD **$93.3 BN** (on "gold", gold tokens), SDR $18.2 BN, IMF $4.7 BN; **$700.9 BILLION** / AS ON 18
  DEC 2026 · RBI (peacock); P01 (THE RBI, MUMBAI · PHOTO: DESIBOY101 · CC BY 4.0 · SEP 2024); a brass $ weight slides from the box
  to THE MARKET on "sells" (SELLS $ / IN A FAST SLIDE), another comes back on "buys" (BUYS $ / WHEN MONEY POURS IN), ILLUSTRATION
  · NO AMOUNTS (no 2026 sale amount anywhere).
- **4C (58-59) QUESTION B, ANSWERED**: a NEW `AnswerLedger` "B" (1C's stay tied) untied and opened on "target" (+0.2 s); in pencil:
  B · hold the line? / 1 · no level, no band / 2 · damps fast swings (peacock); ringed; the slip QUESTION B / CAN IT HOLD THE LINE? /
  ANSWER: NO TARGET; IT DAMPS SWINGS; two RECREATION sheets (RBI · 5 JUN 2026 · GOVERNOR'S STATEMENT): "We do not target any
  specific level or band; instead, we allow the exchange rate to be determined by market forces." typed on "said", marked on
  "target" and "band"; THE SAME STATEMENT: "…we will curb excessive volatility and prevent disorderly market movements." typed on
  "aim", marked on "excessive".
- **4D (60-62) RESERVES IN 2026 (I)**: ONE AXIS FROM $0 · RBI WSS, AS-ON DATES ($0-$800, 0.75 world px per $1 bn); stacked bands
  (`ReserveChart`: FOREIGN CURRENCY ASSETS brass, GOLD, AT MARKET PRICES, SDR + IMF; DOTS: DATED WEEKS · STRAIGHT JOINS):
  **$728.5 BN** above 27 FEB on "February", the bands draw to 26 JUN and **$666.9 BN** lands on "June"; **−$61.6 BN** on
  "sixty-one" (27 FEB TO 26 JUN · RBI WSS) as two token piles (ONE BRASS TOKEN = $1 BILLION): GOLD: **−$29.1 BN** (gold tokens,
  a sheen and a ring on "gold") / VALUED AT A LOWER PRICE / **≈ 47% OF THE FALL · COMPUTED** (on "half"); FOREIGN CURRENCY:
  **−$32.1 BN** (sheen on "currency") + $0.4 BN SDR AND IMF; PART OF IT USED TO STEADY THE RUPEE / WITH VALUATION CHANGES / NO SALE
  AMOUNT SHOWN (on "used").
- **4E (63-65) 8 JUN 2026 · SWAP WINDOW** (on "eighth"): slips A BANK / THE RBI; on "swap" a $ weight rides the solid arc to the RBI
  (NOW: THE BANK SELLS $ TO THE RBI / AT THE FBIL REFERENCE RATE), on "three" the dashed return arc (AT MATURITY (3 TO 5 YEARS) / IT
  BUYS THEM BACK AT THE SAME RATE); FOR FRESH FCNR(B) DEPOSITS · RBI CIRCULAR · 8 JUN 2026 / HISTORY: OPEN TO 16 OCT 2026 · NOT A
  RECOMMENDATION; on "brought" 122.8 tokens pour in from off the station into a dashed place, **$122.8 BN** on "twenty-two" (NET
  NRI DEPOSITS · JUL-SEP 2026 / RBI · 1 DEC 2026); RESERVES, CONTINUED · THE SAME SCALE: 26 JUN $666.9 BN (from arrival), the bands
  draw to 4 SEP on "fourth" and **$785.7 BN** lands on "eighty-six" (2026 HIGH · RBI WSS, peacock), then 18 DEC **$700.9 BN**
  (+0.6 s); 2013: FCNR(B) FUNDS AND SWAPS / BROUGHT $34 BN · RBI · 28 JAN 2014; DOTS: DATED WEEKS · STRAIGHT JOINS.
- **4F (66-67) LEVEL AND SPEED** (ILLUSTRATION · NOT DATA): a chart recorder: a brass slider on a rule whose pen zigzags on a
  scrolling paper tape; WHERE IT SITS: / MARKET FORCES and the slow drift (dashed) light on "level"; a brass damper engages on
  "slow" and the trace calms (HOW FAST IT MOVES: / RBI SMOOTHING; A BRAKE, NOT A WALL on "speed"); a ₹ weight slides from one brass
  tray to the other: PAYS (on "pays") / GAINS (on "gains"); NEXT: V · WHO WINS, WHO LOSES; the peacock arrow out LEFT at E(67) -
  0.05; Veil at E(67) + 0.1. Then scene.py's turn (U4: CLOSED IV · THE RBI / NO TARGET LEVEL OR BAND / IT SLOWS THE SPEED; J5).

### What chapter 5 contains (`chapters/ch05.py`, row 5, y 12,000, running RIGHT, stations 5A..5F at x = 0 ... 27,000)

Station map: 5A 68-70 · 5B 71-72 · 5C 73 · 5D 74-75 · 5E 76-79 · 5F 80.
- **5A (68-70) ONE RUPEE MORE PER DOLLAR** (chapter V's revealing move; heading on "add"): the 23 Dec 2026 row (D = 30, 92.91
  coins; 23 DEC 2026 · ₹92.91 / FBIL REFERENCE RATE · ONE COIN = ₹1) gets ONE peacock-rimmed coin on "one", ringed, **+ ₹1** (IF A
  DOLLAR COST ₹1 MORE / ILLUSTRATION); the camera pushes in on it (zoom 2.4) through "to the rate", then pulls back on "year" as
  two brass trays fill with tokens (a year's dollar flows; ONE BRASS TOKEN = $1 BILLION): SOFTWARE EXPORTS / FY2025-26 · $221.4 BN
  / RBI SURVEY · 18 SEP 2026 / INVOICED MAINLY IN DOLLARS, a sheen and **+ ≈ ₹22,140 CRORE** on "twenty-two"; MONEY SENT HOME /
  $150.7 BN / WORLD BANK · CALENDAR 2025, **+ ≈ ₹15,071 CRORE** on "fifteen"; ON PAPER · COMPUTED under each; EACH TOKEN ($1 BN) × ₹1
  = ₹100 CRORE.
- **5B (71-72) WHO PAYS**: PETROLEUM IMPORTS / FY2025-26 · $173.9 BN / RBI · 8 JUN 2026 (173.9 tokens in a tray), **− ≈ ₹17,390
  CRORE** on "seventeen"; a cream slip sums the three (₹1 ON THE RATE, ONE YEAR OF FLOWS: SOFTWARE EXPORTERS + ₹22,140 CRORE /
  FAMILIES + ₹15,071 CRORE / PETROLEUM IMPORTERS − ₹17,390 CRORE, the last row on "seventeen"); an **ON PAPER · COMPUTED** stamp
  slams on "paper"; REAL RESULTS DIFFER: CONTRACT TERMS (on "contracts") · CURRENCY HEDGES ("hedges") · PRICE CHANGES ("prices") ·
  VOLUMES ("shift"); NO COMPANY'S GAIN OR LOSS IS SHOWN.
- **5C (73) AT THE PUMP · MAY 2026**: two pump dials (0-10 %) tick on their words: PETROL **+7.4%** on "seven", DIESEL **+8.4%** on
  "eight" (each figure lands at once); RISE OVER THE MONTH OF MAY 2026 · RBI · 5 JUN 2026.
- **5D (74-75) A YEAR ABROAD**: a generic suitcase; the slip **$50,000 · ONE YEAR OF STUDY ABROAD** / ILLUSTRATION on "fifty"; tag 1
  (2022 AVERAGE / ₹78.65 · FBIL from arrival) gets **≈ ₹39.33 LAKH** on "thirty-nine"; tag 2 is tied on at "twenty-third" (23 DEC
  2026 / ₹92.91 · FBIL) and gets **≈ ₹46.45 LAKH** on "forty-six"; **+18%** / COMPUTED · THE SAME $50,000; P05 (BAGGAGE CLAIM
  (ILLUSTRATIVE) / PHOTO: TOASTYKEN · CC BY 2.0).
- **5E (76-79) NOMINAL VS REAL** (on "real") / 40 CURRENCIES, TRADE-WEIGHTED (on "forty"); FY2024-25 · RBI BULLETIN · 23 OCT 2026 /
  REER BASED ON CPI (COMBINED); one scale from 0 (0-110), a dashed peacock line at 100 = 2015-16, THE BASE YEAR; two brass bars
  start at 100: NEER · PLAIN TERMS shortens to **91.03** on "nine" (−9.0% · WEAKER), REER · AFTER INFLATION lengthens to **105.41**
  on "five" (+5.4% · STRONGER, peacock); REER = NEER ADJUSTED FOR PRICES (on "inflation"); a peacock bracket between the bar ends on
  "kept": THE DIFFERENCE IS PRICES: / INDIA'S ROSE ≈ 16% MORE THAN ITS PARTNERS' / COMPUTED: 105.41 ÷ 91.03; LATER, SEP 2026
  (PROVISIONAL): / NEER 78.10 · REER 92.24 (on "fall", for balance).
- **5F (80) QUESTION C, ANSWERED**: a NEW `AnswerLedger` "C" (1C's stay tied) untied and opened on "automatically"; in pencil: C ·
  weaker = worse? / 1 · not by itself (on "worse") / 2 · speed matters (peacock, on "Speed"); ringed; WEAKER / ≠ WORSE (fig 200, on
  "worse") / BUT FAST FALLS HURT (on "Speed"); the slip QUESTION C / WEAKER = WORSE? / ANSWER: NOT BY ITSELF; FAST FALLS HURT;
  NEXT: VI · WHAT YOU CAN TAKE; the peacock arrow out RIGHT at E(80) - 0.05; Veil at E(80) + 0.1. Then scene.py's turn (U5: CLOSED
  V · WINNERS AND LOSERS / EXPORTERS AND FAMILIES GAIN · IMPORTERS PAY / WEAKER ≠ WORSE · FAST HURTS; J6 -> the ch6 placeholder).

### Checked (stage 3; final code, final timing, words.json)

- `out/contact_ch04.jpg` (a still per line + 8 extras: the 4B push-in and pull-back, ledger B opening, the fall landing, the NRI
  pour, the damper, U4, J5) and `out/contact_ch05.jpg` (a still per line + 6 extras: the 5A push-in and pull-back, the stamp, ledger
  C opening, U5, J6); `out/strips_ch04.jpg` (U3 -> J4 -> 4A, every station move, the 4B landing and pull-back, 4F -> U4 -> J5 ->
  5A) and `out/strips_ch05.jpg` (J5 -> the 5A push-in -> pull-back, every move, 5F -> U5 -> J6 -> the ch6 placeholder): the joins
  clean (props, bolsters and motion blur mid-whip). 1080p sheets at every figure change (4A's row, dial label, oil, FPI; 4B's
  compartments; 4D's points and piles; 4E's NRI, 4 SEP and 18 DEC; 5A's coin and results; 5B; the pump dials; the tags; NEER /
  REER): "?" before the word, the figure at once, no in-between value, no date beside a wrong figure (scratch sheets deleted).
  720p drafts with the voice **`out/draft_ch04.mp4`** (233.9-308.3 s) and **`out/draft_ch05.mp4`** (305.4-368.4 s), frames pulled
  at the hit words (`out/draft_ch04_frames.jpg`, `out/draft_ch05_frames.jpg`).
- `checks39.py films/L039_rupee_vs_dollar 0 370 0.25`: **0 findings**. `make_beats.py`: **0 warnings**. `facts.py`: every assert
  passes. `rule439.py films/L039_rupee_vs_dollar 1 80`: only accepted exceptions: line 4's hook question and the quotes on typed
  RECREATION sheets (25, 28, 33, 52, 58, 59).
- Fixed after the passes: 4A was a dashboard (the dial moved bottom-right, FPI to the right edge so its tokens fly off without
  crossing type, BARELY MOVED under the row's source); the strongbox's SDR / IMF labels sat on the dark wall (now beside the
  total); 4C's pencil lines ran under the opened cover (shortened); 4C's sheets typed into their RECREATION footers (taller);
  4D's −$61.6 BN overlapped its source and the right half looked empty before "gold" (gold / FCA names ghosted from arrival,
  their figures as "?" until the word); 4E's NRI tokens waited visibly at the left edge (source moved off the station, a dashed
  landing place added) and the 2013 note collided with the NRI source; 5A's push-in cut the heading and ₹50 at the frame edge
  (re-centred at zoom 2.4 between rule labels; the tray names appear with the pull-back); 5B's slip rows collided (FAMILIES) and
  its bottom half was empty (the list spread across); 5D's second tag was a blank card for 7 s (tied on at "twenty-third") and the
  tags' rows were under 20 px (re-worded); 5E's labels ran past the edge (scale moved left); 5E's Sep 2026 note lit 0.2 s before
  the camera left (now on "fall"); `Sheen` crashed (a 3-stop gradient needs positions); the reserves charts lacked the
  straight-join note (added to 4D and 4E).

## Unsure (stage 3)

- **Station map differs from LAYOUT's plan** (question B at **4C**, not 4B; question C at **5F**, not 5E; the reserves line in
  two panels 4D / 4E on one scale; the swap with the 4 Sep high at 4E; level / speed at 4F). The brief's payoffs all land on
  their words.
- **4A is dense** (the RBI's words, the row, the dial, oil, FPI in 16.6 s). It reads at 1080p; stage 4 may judge it in the full
  render.
- **The FPI figure is FY2025-26** ($16.4 bn, Apr 2025-Mar 2026, RBI 8 Jun 2026) as the brief suggested: it ends before the May
  low; the Apr-Sep 2026 outflow ($9.3 bn) is not shown. Dated on screen.
- **The reserves charts** join four dated weeks with straight lines (bands exist only for 27 Feb, 26 Jun, 4 Sep, 18 Dec); the 4E
  panel re-starts at 26 Jun on the same scale (labelled RESERVES, CONTINUED · THE SAME SCALE). 18 Dec lands 0.6 s after the 4 Sep
  high (not a spoken word: the voice says only "nearly $786 billion").
- **REER ÷ NEER = 1.16** is shown as "India's prices rose ≈ 16 % more than its partners'" (COMPUTED): true by the indices'
  construction (same weights; CPI-based REER), but it is our arithmetic, not an RBI sentence. The Sep 2026 provisional pair
  (NEER 78.10, REER 92.24) is shown small for balance (not voiced).
- **5D's 2022 average (₹78.65)** is FBIL's calendar average computed by the researcher from daily values (labelled "2022 AVERAGE"
  and "FBIL"; the lakh figures and +18 % are COMPUTED). The tags carry "≈".
- **U4 / U5 keep stage 1's PAYOFF drafts** (U4's IT SLOWS THE SPEED echoes line 66 after the chapter ends; U5 uses ≠, present in
  Eczar). Stage 4 may override (`PAYOFF_OVERRIDE`).
- `F.NOT_ADVICE` is not printed in IV-V (4E says NOT A RECOMMENDATION beside the swap window); stage 4 places it in VI.
- The 4B strongbox lid seen from straight above stands as a dark bar along the top of the box when open (it reads as a lid in
  the draft). The recorder's jitter is a deterministic schematic (labelled).

## Done (stage 2, 31 Dec 2026)

- `chapters/ch02.py` and `chapters/ch03.py` (below); hero / typed of lines 25-51 (`heroes39_s2.py`; make_beats **0 warnings**;
  text / spoken / gap_after of all 97 lines asserted unchanged; the frozen voice files' md5s re-checked OK against
  `tools/long_film/L039/voice_hash.txt`); a **STAGE-2 BLOCK** at the end of `facts.py` (`insert_block39_s2.py` +
  `facts/stage2_block.py`, between `# >>> STAGE-2 BLOCK BEGIN` / `# <<< STAGE-2 BLOCK END`, above the "later stages" line; the
  MODEL and FILM BLOCKS untouched: the script asserts everything outside the block equals stage 1's md5 774160bc...).
  **md5 of facts.py after stage 2: f100aa66ffe22360f65834e1b5412758** (= stage 3's protected base). The block holds every
  on-screen string of II-III (`S2A_*` ... `S2F_*`, `S3A_*` ... `S3F_*`), dated source labels (`SRC_ES9192`, `SRC_RBI04`,
  `SRC_RCF04`, `SRC_BUDGET91`, `SRC_MMD14`, `SRC_BOP26`, `SRC_SW26`, `SRC_PTI26`, `SRC_WB25`, `SRC_CPI`), the QUOTES (`S2A_Q`,
  `S2B_Q`, `S2C_Q`, `S2E_Q`: each asserted word for word against the research docstring by `_q` / `_in_doc`), the token
  counts (`S2D_TOK` 3.1 -> 0.975 / 584.6, `S3C_OUT_N` 13.4, `S3D_*_N`, `S3E_*_N`), the 1991 New York steps (`S2C_STEPS`,
  `S2C_LAB` from DATED_RATES), the chart points (`S3B_YEARS` 1993, 2000, 2024, 2025; `S3B_GAP` / `S3B_RUP` = 1993 = 100,
  asserted to end at 337 / 279 = G93), `S3B_BUY` (1 / 7.5 = 0.13 of a 1993 basket, COMPUTED), the 1960 check (`S3B_CHECK`
  4.6% vs 3.3%), `S2D_X` ≈ 600× (fca_now_vs_1991), `S2D_975_SUB` −69% (fca_1991_fall), `S2C_NY` 18.3% (value_fall_1991_settled).
  No new research; no figure typed by hand.
- `items.py`: new items at the END (docstring lists them): `draw_token_rgb`, `TokenPile` (tokens in rows / columns, up or
  down; keys pop new tokens in or slide extra ones away, `ghost_lost` dashed outlines, `segs` colour runs), `TokenFlight`,
  `QuoteSheet` (a RECREATION sheet whose lines are grey rows until typed), `OilDrum`, `DashBox`, `CrateBack` (a GoldCrate
  that comes back), `Dockets`, `ThreadLine` (a pinned thread = a chart line), `LooseThread` (1F's snapped thread lying loose),
  `draw_basket` / `BasketRow` (ONE BASKET = 1993 PRICES), `AnswerLedger` (a Ledger answered with `open_t`; its tag leaves
  the layout checks once untied: use it for 4B and 5E). Stage-1 items unchanged (only the stale L038 comment at the end
  was replaced). `photos.json`: P02 (2B), P03 (3C), P04 (3A) placed with credits beside them (`used`); recreations R1-R6.

### What chapter 2 contains (`chapters/ch02.py`, row 2, y 3,000, running LEFT, stations 2A..2F at x = 27,000 ... 0)

- **2A (25-26) 1990 · GULF WAR**: the Economic Survey 1991-92's words typed on a RECREATION sheet on "ninety" ("The first signs
  of the current payments crisis ... when the Gulf War led to a sharp increase in oil prices."), marked on "oil"; a steel oil
  drum glints on "oil", OIL PRICES / UP SHARPLY (+ a peacock up-arrow) on "sharply"; FOREIGN CURRENCY ASSETS: 3.1 big brass
  tokens drop in on "three" and **$3.1 BILLION** lands (AUG 1990 · RBI; ONE BRASS TOKEN = $1 BILLION); DRAINING and an arrow
  on "drain" (no token moves: no undocumented amount is pictured).
- **2B (27-28) MAY 1991**: **20 TONNES** on "twenty", LEASED TO SBI (on "leased") / FOR SALE ABROAD (on "State"), OPTION TO
  REPURCHASE IN 6 MONTHS · ECONOMIC SURVEY 1991-92 (no buyer named); a crate of generic gold glints on "gold" and slides off
  the gaddi on "abroad" (a dashed empty place: GONE ABROAD); P02 gold bars (GOLD BARS (ILLUSTRATIVE) · PHOTO: BRIAN GIESEN ·
  CC BY 2.0); the Survey's "A default on payments, for the first time in our history had become a serious possibility in June
  1991." typed on a RECREATION sheet on "Economic", marked on "default" / "serious". Never "bankrupt".
- **2C (29-30) 1 & 3 JULY 1991**: 1F's ladder continues on its scale (D = 97.5, ₹0-₹30; the pale 1990 row: 1990 AVERAGE · ₹17.50
  · WORLD BANK (IMF)); the 1991 row (28 JUN · ₹21.13, New York) steps on "first" (1 JUL · ₹23.09 flag) and on "third" (3 JUL ·
  ₹26.28 flag), each flag landing with its step (RUPEES FOR $1 IN 1991 · NEW YORK RATE · FED H.10); **≈ 18%** on "eighteen" (OFF
  THE RUPEE'S DOLLAR VALUE · RBI CHRONOLOGY; NEW YORK: 28 JUN TO 8 JUL = 18.3% · COMPUTED); the RBI's reason typed on a
  RECREATION sheet on "reason" (RBI · REPORT ON CURRENCY AND FINANCE · 28 JAN 2004: "...in line with the inflation
  differential with major trading partners ..."), marked on "inflation"; the slip FORCE 1 · PRICES / SEE III lights.
- **2D (31-32) 12 JUL 1991** (chapter II's revealing move): the whip lands wide and pushes in to zoom 4.5 on 1990's 3.1 tokens
  (small labels sized for that view: AUG 1990: $3.1 BILLION / $??? MILLION / 12 JUL 1991 · FOREIGN CURRENCY ASSETS · RBI); on
  "seventy-five" they drain to **0.975 of ONE token** (the rest slide away, dashed outlines stay; **$975 MILLION**, −69% SINCE AUG
  1990 · COMPUTED, ringed); the camera pulls back to the station as **584.6 tokens** of the same size pour in beside it ($584.6
  BILLION · 18 DEC 2026 · SAME MEASURE · RBI) and **≈ 600×** · COMPUTED lands (the push-in labels fade; the hold's own labels come
  in); **47 TONNES** on "forty-seven", SHIPPED BY THE RBI (on "shipped") · JULY 1991 · ECONOMIC SURVEY 1991-92; the second crate
  rides a dashed peacock route off the station on "England", TO LONDON lights (ROUTE: ILLUSTRATION, NOT A MAP).
- **2E (33-34) 24 JUL 1991**: the budget speech's words typed on a RECREATION sheet on "told" (BUDGET SPEECH · 24 JUL 1991 / THE
  GOVERNMENT, IN PARLIAMENT; no speaker named: "The current level of foreign exchange reserves, in the range of Rs.2500 crores,
  would suffice to finance imports for a mere fortnight."), the fortnight marked on "mere"; 1B's two week slips light on
  "fortnight" (**≈ 2 WEEKS**, ONE SQUARE = ONE WEEK OF IMPORTS); two dashed crate spots (MAY · 20 T / LEASED FOR SALE, JULY · 47 T
  / PLEDGED); **≈ $600 MILLION** on "six" (RAISED BY THE GOLD, MAY AND JULY · ECONOMIC SURVEY 1991-92); the PLEDGED crate slides
  back into its spot on "back", ringed (PLEDGED 47 T · BROUGHT BACK / BY FEB 1992 · ECONOMIC SURVEY 1991-92). The 20 t spot stays
  empty (that gold was leased to be sold; only the pledged gold came back).
- **2F (35-37) MARCH 1992 · LERMS / 1 MAR 1993 · ONE RATE**: ten cream dockets split on "sixty": 6 with a peacock band (**60%** ·
  AT MARKET RATES), 4 slide apart with a brass band (**40%** · AT THE OFFICIAL RATE) (ONE SLIP = 10% OF EXCHANGE EARNINGS · RBI ·
  28 JAN 2004); 1F's snapped thread lies loose by a cut brass weight, NO PEG · NO BAND on "one"; the 1993 row (D = 60, ₹0-₹35)
  fills on "first" (26 FEB 1993 · ₹30.27 flag, the dual rate's last day) and steps to **1 MAR 1993 · ₹33.50** on "one" (RUPEES FOR
  $1 · NEW YORK RATE · FED H.10); UNIFIED / MARKET-DETERMINED · RBI on "market", MAR 1993 TO AUG 1995: ≈ ₹31.37 · RBI; a dashed
  climbing arrow and a peacock "?" on "climbing"; NEXT: III · THE THREE FORCES; the peacock arrow out LEFT at E(37) - 0.05; Veil
  at E(37) + 0.1. Then scene.py's turn (U2: CLOSED II · 1991 / ≈ 2 WEEKS OF IMPORTS · GOLD ABROAD / FROM 1 MAR 1993: THE MARKET;
  J3).

### What chapter 3 contains (`chapters/ch03.py`, row 3, y 6,000, running RIGHT, stations 3A..3F at x = 0 ... 27,000)

- **3A (38-39) QUESTION A ANSWERED / FIRST FORCE: PRICES** (chapter III's revealing move): the camera arrives pushed in (zoom
  2.1) on a NEW `AnswerLedger` "A" (1C's three stay tied): its string is untied and the cover opens on "move" (+0.25); in the
  munim's pencil (Kalam) on its pages: A · the long climb: / 1 · prices (peacock, on "prices") / 2 · money flows / 3 · the
  current account; ringed; the camera pulls back on "prices": the slip QUESTION A / WHY THE LONG CLIMB? / ANSWER: THREE FORCES,
  FIRST FORCE: PRICES, P04 (AN INDIAN MARKET · PHOTO: SHANKAR S. · CC BY 2.0); ONE BASKET = PRICES IN 1993: India's row fills to
  7.5 baskets on "seven" (**×7.5**), the US row to 2.2 on "two" (**×2.2**); CONSUMER PRICES, 1993 TO 2025 · COMPUTED / INDIA CPI:
  WORLD BANK (IMF) / US CPI-U: BLS VIA FRED (2025: 11 MONTHS).
- **3B (40-42) PRICE GAP VS RATE · 1993 = 100**: one axis from 0; two threads pinned (brass pins) only at the years with data for
  both lines (1993, 2000, 2024, 2025; DOTS: THE YEARS WITH DATA FOR BOTH): the price gap (peacock) on "gap" to **337**, rupees
  per dollar (dark, New York calendar averages) on "dollar" to **279**; **≈ 3.9% A YEAR** (PRICE GAP (INDIA ÷ US) · COMPUTED) on
  "three", **≈ 3.3% A YEAR** (RUPEES PER $1 · COMPUTED) on "three"; CLOSE, BUT NOT THE SAME / THE RUPEE FELL A LITTLE LESS on
  "close"; the HONESTY CHECK: FROM 1960 slip (RUPEE 4.6% A YEAR · GAP 3.3% / FIXED YEARS HELD IT UP, / THEN TWO DEVALUATIONS ·
  COMPUTED) lights after "exact"; WHAT ₹1 BUYS IN INDIA · COMPUTED: a full basket (1993) and ≈ 0.13 of one (2025) on "buys".
- **3C (43-45) SECOND FORCE: MONEY FLOWS**: P03 (THE FED, WASHINGTON · PHOTO: PEDRIK · CC BY 2.0); US RATES UP / OR FEAR on
  "rates" / "fear"; **WED 22 MAY 2013** on "twenty-second", CAUSE, PER THE RBI: / THE FED'S TAPER SIGNAL / RBI · 28 JAN 2014 on
  "hinted"; on "rushed" 13.4 tokens appear in a dashed INDIA tray and fly to beside the Fed (**OVER $13.4 BILLION OUT** · FII NET
  OUTFLOWS · 22 MAY TO 3 SEP 2013 · RBI); **98 DAYS** on "ninety-eight"; the 2013 row (D = 42, ₹0-₹70) fills to 55.52 coins on
  "fifty-five" (22 MAY · ₹55.52 flag) and steps to 68.36 on "sixty-eight" (**₹68.36** · 28 AUG 2013), RBI REFERENCE RATE · ONE
  COIN = ₹1. The 2022 dated facts were not added (the station is full; optional in the brief).
- **3D (46-48) THIRD FORCE: CURRENT ACCOUNT** (FY2025-26 (APR 2025 TO MAR 2026); ONE BRASS TOKEN = $1 BILLION; tokens 34 px in
  columns of 8, the same in 3E: one scale): two EQUAL dashed trays from arrival (no size shown early); PAID OUT / EARNED light on
  "spent" / "earned"; PAID OUT fills with petroleum tokens on "seventy-four" (PETROLEUM $173.9 BN · RBI · 8 JUN 2026) and gold-
  coloured tokens on "seventy-two" (GOLD $72.0 BN · COMMERCE MINISTRY DATA VIA PTI), **= $245.9 BN** · COMPUTED; EARNED fills with
  services tokens on "twenty-one" (**$421.3 BN** · SERVICES · RBI) and a peacock bracket over the software part on "software" (OF
  WHICH SOFTWARE $221.4 BN · RBI SURVEY).
- **3E (49-50) SENT HOME, AND THE BALANCE**: remittances as a SEPARATE stack in its own dashed tray, same tokens, on "fifty-one"
  (**$150.7 BN** · PERSONAL REMITTANCES · WORLD BANK · CALENDAR 2025 / MOST OF ANY COUNTRY · 2.3× MEXICO · COMPUTED / A SEPARATE
  STACK: NOT ADDED TO THE RBI'S FY FIGURES); DEFICIT: 25.2 tokens drop on "twenty-five", ringed (**$25.2 BN**), **= 0.6% OF GDP**
  on "zero" (CURRENT-ACCOUNT DEFICIT · FY2025-26 · RBI / ALL GOODS, SERVICES, INCOME AND TRANSFERS).
- **3F (51) QUESTION A, ANSWERED**: PRICES / = THE TREND (a dashed peacock line pinned across the station on "prices"); OIL · MONEY
  FLOWS / = THE SWINGS (a dark thread winding around it on "Oil"), ILLUSTRATION · NOT DATA; NEXT: IV · WHAT THE RBI DOES; the
  peacock arrow out RIGHT at E(51) - 0.05; Veil at E(51) + 0.1. Then scene.py's turn (U3: CLOSED III · THE THREE FORCES /
  PRICES · MONEY FLOWS · CURRENT ACCOUNT / PRICES SET THE TREND; J4 -> chapter 4's placeholder).

### Checked (stage 2; final code, final timing, words.json)

- `out/contact_ch02.jpg` (a still per line + 7 extras: the turn into J2, the 2B->2C whip, the 2D push-in and pull-back, the 2D->2E
  whip, J3) and `out/contact_ch03.jpg` (a still per line + 6 extras: the 3A push-in, opening and pull-back, the 3C token flight,
  the 3C->3D whip, U3); `out/strips_ch02.jpg` (J2 -> 2A, every station move, the 2D landing and pull-back, 2F -> U2 -> sheesham ->
  J3 -> 3A) and `out/strips_ch03.jpg` (J3 -> the 3A push-in -> pull-back, every move, 3F -> U3 -> J4): the joins clean; mid-whip
  frames show props, bolsters or motion blur (one wide-cotton frame at 131.0 s as the 2C->2D whip turns into the push-in). 1080p
  sheets at every figure change (2C's two steps, 2D's 975 / 600×, 2E, 2F's steps, 3A's baskets, 3B's threads and rates, 3C's row,
  3D's bands, 3E): "?" before the word, the figure at once, no in-between value, no year beside a wrong figure (scratch sheets
  deleted). The 720p drafts with the voice **`out/draft_ch02.mp4`** (101.5-165.6 s; deleted in stage 3 for disk space, its frames sheet
  kept) and **`out/draft_ch03.mp4`** (162.9-237.0 s; made before stage 3's 3D / 3E note),
  and frames pulled at the hit words (`out/draft_ch02_frames.jpg`, `out/draft_ch03_frames.jpg`).
- `checks39.py films/L039_rupee_vs_dollar 0 240 0.25`: **0 findings**. `make_beats.py`: **0 warnings**. `facts.py`: every assert
  passes. `rule439.py films/L039_rupee_vs_dollar 1 51`: only accepted exceptions: line 4's hook question (stage 1) and the quotes on
  typed RECREATION sheets (25, 28, 33).
- Fixed after the passes: 2B's crate slid on into 2C (it now fades as it leaves; 2D's too); 2C's ≈ 18% block and flags collided
  (re-laid: flags left of their leaders, the 18% block right of the last leader); the 2D push-in was too wide (tokens tiny) and
  its labels were cut by the caption band (now zoom 4.5 with small push-in labels that fade, and the hold's own labels after);
  the 2C->2D whip zoomed through a prop (a wide landing key first); 2D's 47 TONNES touched the token grid; two notes at the 5 %
  edge (2D, 2E); 3A's push-in hid the QUESTION slip under the caption band (the slip now comes in with the pull-back) and opened
  the ledger before the tag could be read (+0.25 s; the answer written in pencil before the pull-back); 3A's labels ran under
  the photo; 3D arrived empty (two equal dashed trays now, titles lit on line 46); rule 5: PRICES AND THE RATE (line 42 "and the
  rate") -> PRICE GAP VS RATE; make_beats: "22 MAY 2013" equalled line 44's caption text -> WED 22 MAY 2013; checks39 reads an
  `Ink` with `lit_t` as visible from its t_in (headings outside a push-in frame now get t_in = lit_t); 2A's quote typed too late
  for its "oil" mark.

## Unsure (stage 2)

- **Rule 5 over the brief's wording**: "47 TONNES · BANK OF ENGLAND" would type line 32's "Bank of England" -> the route's tag
  reads TO LONDON (a schematic ILLUSTRATION; the voice names the Bank of England); "ONE RATE · SET BY THE MARKET" (line 36 says "set
  by the market") -> ONE RATE + UNIFIED · MARKET-DETERMINED · RBI (the RBI's own phrase "became market determined"); "CLOSE, NOT
  EXACT" (line 41) -> CLOSE, BUT NOT THE SAME; "TO SELL ABROAD" (line 27) -> FOR SALE ABROAD. Same facts, re-worded.
- **The pledged gold**: only the 47 t crate comes back in 2E (the Survey: "bring back the gold pledged to the Bank of England and
  the Bank of Japan"); the 20 t were leased to SBI to sell. The brief's idea of both crates sliding back was not followed.
- **2D's token scale**: 0.975 of a token (38 world px, ≈ 17 px at 1080p in the hold) beside 584.6 tokens is true scale; it reads
  in the push-in (zoom 4.5) and is ringed in the hold. 2A's 3.1 tokens are bigger (another station, the same unit).
- **3B's lines** join only four data years (1993, 2000, 2024, 2025: the years with CPI data for both countries in the research);
  the straight joins between 2000 and 2024 are labelled as joins (DOTS: ...), not yearly data.
- **3D/3E tokens are small** (34 world px, columns of 8): they read as brass bands of true length; the figures carry the values.
- **U2 / U3 keep stage 1's PAYOFF drafts**. U3's "PRICES SET THE TREND" is engraved after line 51 ("prices set the long climb"):
  not inside the line, so rule 5 is not broken, but it echoes the voice; stage 4 may override it (`PAYOFF_OVERRIDE`).
- The 2D push-in at zoom 4.5 shows the cotton's tufts large; it looked fine in the draft. The arrows out (E - 0.05) draw on as the
  camera leaves (as in chapter I).
- `meta.json` / `credits.md` were not touched (no timing change; stage 4 finalises credits: P02, P03, P04 are now on screen).

## Done (stage 1, 31 Dec 2026)

- `facts.py`: a header (layout, CARE short form), the research file's docstring VERBATIM (every source tag), then **lines
  250-815 of the research file copied VERBATIM between the ==== markers: THE MODEL BLOCK** (rates, 1991, the mechanics,
  reserves, REER, every derived value, TRUE_SCALE, every assert, TITLE_IDEA / TITLE_ALTERNATES, TIME_SENSITIVE, LEFT_OUT,
  CARE, STORY, PHOTOS; checked equal line by line by `assemble_facts39.py`). Below it the stage-1 **FILM BLOCK** (all
  asserted): formatters `grp()` (Indian grouping), `inr()`, `usd_bn()`, `dmy()`, `day_s()`; honesty labels; source-type
  labels (`SRC_*`); the dated "today" labels (`LATEST_LABEL`, `RES_LABEL`, `FCA_S`, `LOW_2026_LABEL`, `AS_OF_DEC`); THE UNIT
  (`UNIT_COIN`, `UNIT_TOKEN`, `UNIT_WEEK`, `COVER_1991_WEEKS` 2, `COVER_2026_WEEKS` 43.3); every on-screen string of chapter
  I (`HOOK_Q`, `A_*`, `B_*`, `LOOPS`, `C_HEAD`, `D_*`, `E_*` incl. `E_USD100` $21.00 -> $13.33, `F_*` incl. `F_ROWS`); the
  voice's figures for II-VI and the finale asserted now (FCA 3.1 / 975, 20 + 47 t, ~18%, 60%, x7.5 / x2.2, 3.9 / 3.3%,
  98 days, 55.52 / 68.36, 174 / 72 / 421 / 151 / 25.2 / 0.6%, ~97, 61.6 and nearly half gold, 122.8, ~786, 22,000 / 15,000 /
  17,000 crore, 7.4 / 8.4%, 39 / 46.5 lakh, -9% / +5%, 27.8 / 34.2 lakh, 6.17% / 3.7%, 4.25% / 6.00%, 28x, 79 years);
  `CHAPTERS` (the J plaques) and `PAYOFF` (the U plaques: drafts; a later stage may override one with `PAYOFF_OVERRIDE` in
  its own block); `LEGEND`. `python3 films/L039_rupee_vs_dollar/facts.py` re-runs every assert. **md5 of facts.py after
  stage 1: 774160bc65b4be56440602778571cbe4** (stage 2's protected base). Later stages add their blocks at the END of facts.py, above the "later
  stages" line, and never re-run the assembler.
- `script.json`: 97 lines in 6 takes, `text` / `spoken` / `hero` / `typed` / `gap_after`, and 15 `fact_notes` (no new
  research, CARE, the 2026-low wording, a source note per line group with the arithmetic, chronology, the pronunciation
  test). Lint: **0 warnings**; `beats.md` timed. Written by `make_script39.py` (text / spoken / gap; do NOT re-run), hero /
  typed and fact_notes by `heroes39.py` (lines 1-24 = what chapter I builds; 25-97 = stage 1's PLAN marked "PLAN": refine
  them with your own heroes39_sN.py, asserting against `script_voiced.json`).
  **Story** (time only moves forward after the hook; each chapter ends on a hand-off):
  HOOK (1-13: 1947 about ₹3.32; 23 Dec 2026 the official benchmark ₹92.91; 28 times; "So why does the rupee keep falling?";
  how to read the rate (a higher number = a weaker rupee); the twist on ONE measure: July 1991, about ₹26, reserves for about
  two weeks of imports and gold shipped abroad vs late 2026, about ₹93, around ten months (RBI); "A weaker rupee, and a far
  stronger position. How can both be true?"; **OPEN LOOP A** "Why does it keep falling, decade after decade?" (-> III);
  **B** "Does the RBI try to stop it?" (-> IV); **C** "And is a weaker rupee actually bad?" (-> V)) · I THE FIXED YEARS
  (14-24: tied to sterling; Sep 1949 with the sterling area, 30.5%; close to ₹4.76 for almost seventeen years; 6 Jun 1966
  ₹7.50 overnight: 57.5% more rupees = the RBI's 36.5% devaluation; from 1975 a basket within a band; ₹17.50 by 1990; "a rate
  set by officials does not adjust to prices by itself. The pressure builds."; "In 1991, it broke.") · II TWO WEEKS OF DOLLARS
  (25-37: Gulf War oil; $3.1 bn (Aug 1990) draining; May 1991 20 t leased to SBI; June: a default a serious possibility; 1 & 3
  July about 18%, the RBI's reason the inflation gap; 12 July $975 million; 47 t to the Bank of England; 24 July "a mere
  fortnight"; about $600 million, the pledged gold back within the year; March 1992 60% at market rates; 1 March 1993 one
  rate, set by the market; "So once the market decides, why does the line keep climbing?") · III THE THREE FORCES (38-51:
  prices since 1993 x7.5 vs x2.2, a gap of 3.9% a year vs the rupee's 3.3%: close, not exact; money flows: 22 May 2013 the
  taper hint, 55.52 -> 68.36 in 98 days; the current account FY2025-26: petroleum 174, gold 72, services 421 (over half
  software), remittances about 151 a year (the most of any country), deficit 25.2 = 0.6% of GDP; "So prices set the long
  climb. Oil and money flows set the swings.") · IV WHAT THE RBI DOES (52-67: 2026: energy prices and West Asia (RBI's
  words); at its weakest in May about ₹97; the dollar no stronger worldwide; India's own slide; reserves, sells / buys; "does
  not target any specific level or band"; curb excessive volatility; reserves -61.6 bn Feb-Jun, nearly half the gold price;
  "used part of its reserves"; the 8 June swap window for NRI dollar deposits; $122.8 bn Jul-Sep; nearly $786 bn on 4 Sep;
  "the market sets the level. The RBI tries to slow the speed."; "someone pays, and someone gains.") · V WHO WINS, WHO LOSES
  (68-80: one rupee on the rate: software +₹22,000 crore, families +₹15,000 crore, petroleum importers +₹17,000 crore, on paper;
  pump prices +7.4 / +8.4% (May 2026); a $50,000 year abroad ₹39 lakh -> ₹46.5 lakh; the real exchange rate: FY2024-25 9%
  weaker in plain terms, 5% stronger after inflation; "So weaker is not automatically worse. Speed is another matter.") · VI
  WHAT YOU CAN TAKE (81-95: fast falls hurt (2013, 2026); "absorbers or amplifiers"; four habits, no forecasts: plan in rupees
  with a cushion (2013: ₹27.8 -> ₹34.2 lakh in 98 days); a new low is a headline (about ₹97 in May -> ₹92.91 on 23 Dec);
  watch the drivers (CPI 6.17% vs about 3.7%, Nov 2026; Fed 4-4.25%, repo 6%, as of Dec 2026); the RBI smooths, no promised
  level; the three loops answered in one line each; "not advice, and not a forecast") · FINALE (96-97: "Seventy-nine years,
  twenty-eight times as many rupees for a dollar. Since the market took over, the climb has roughly tracked the gap in
  prices.").
  Cut from the researcher's STORY: 2008 / 2020 / 2022 (dated facts only; not voiced: screen-only if stage 3 wants them side
  by side, no "because"); the yen contrast; the peers' 2026 falls (single source); FPI H1 2026-27 and Nov 2026 inflows; the
  2013 swap's year in the voice (line 66's screen may date it); LERMS by name (line 35 says "sixty percent of foreign
  exchange earnings moved to market rates"; the name may appear on screen); "FBIL" aloud (heard "FBI-L": "the official
  benchmark rate"); ₹31.37 for 1993-95 in the voice (screen only, 2F).
- **Voice: Chatterbox** (see "The voice": built, checked, FROZEN).
- `meta.json`: title (59 characters), `title_alternates`, description **2,654 bytes before photo credits and chapters**
  (summary with search phrases; notes: the rate source types, the dated "today" figures, the 2026-low wording, what is
  computed, 1991 as the documents word it, generic coins; short sources with dates; `F.DISCLAIMER` verbatim "For education
  only. Not financial advice. Not a forecast."; 5 hashtags); as `pipeline/upload.py` `build_body` builds it with the 5
  photos and the 16 chapters: **4,283 bytes** (limit 5,000; keep under ~4,700). Tags (16), localizations es / pt / hi /
  id / de / fr (titles 49-60 characters; Hindi in Devanagari), `sources` (13, with URLs), `disclaimer`, `care`, `photos`, a
  thumbnail block (the real thumbnail is the hook frame: `thumb_t` 15.0 s = 1A with ×28 landed; stage 4 decides on the render
  and LOOKS at the png), `pillar` **markets**, `currency`, `airs`, YouTube chapters as `{"title", "line"}` (16, the first at
  line 1, the shortest 15 s), `end_screen` {start 445.691, end 461.691, after line 95}, `lead` 0.4, `tail` 7.99 (set by
  `set_tail39.py`). Generator: `make_meta39.py` (re-run after any timing change).
- `photos.json` + `assets/`: **5 credited photos** (LOOKED at, all exteriors / objects; none used in chapter I; later stages
  place them): **P01** the Reserve Bank of India's Mumbai HQ, Sep 2024 (DesiBoy101, Wikimedia Commons, **CC BY 4.0**,
  confirmed on the file page today; downloaded once; also added to the repo library as `assets/photos/rbi_mumbai_hq_2024.jpg`
  + `.json`, 2400 px; no person as a subject; the emblem above the door is small, not used as artwork) -> 4A / 4B; **P02**
  gold bars (Brian Giesen, CC BY 2.0; generic: caption "gold bars (illustrative)", never India's 1991 gold) -> 2B; **P03** the
  US Federal Reserve (pedrik, CC BY 2.0) -> 3C; **P04** an Indian vegetable market (shankar s., CC BY 2.0; `crop` 0-0.72 keeps
  the vendor at the right out) -> 3A; **P05** an airport baggage claim (ToastyKen, CC BY 2.0; a man seen from behind, not a
  subject) -> 5C / 6B. The coin leads (public domain) answered 429 once: not retried. `credits.md` is a draft.
- `LAYOUT.md`: the world, the accent, the unit, the type, the geometry, the turns, the stations per chapter (a plan for II-VI
  with the open loops and callbacks), the finale and the end screen.
- `scene.py` (the scaffold: the look (studio-based, light, warm), the board (`items.GaddiBoard`), the jaali light, the
  caption mask (`BoardBand`, top 0.80), the U-plaque payoffs (`PayoffPlate` + `Flash`; `F.PAYOFF_OVERRIDE` honoured), the J
  numerals (`NumeralLit`), the turns (down across the sheesham strip at zoom 0.46), placeholders, the placeholder finale with
  the end-screen composition, a hidden frame-fixed `ctx.disclaimer`), `items.py` (this film's items; the docstring lists
  them), `probe_ch.py` (contact sheet per chapter; `L039_PROJECT=<dir>` probes a scratch copy), `fonts/` (LICENSES.txt),
  `credits.md` (draft).
- **Chapter I complete**: `chapters/ch01.py`, lines 1-24. See below.

### What chapter I contains (`chapters/ch01.py`, row 1, running RIGHT, stations 1A..1F at x = 0 ... 27,000)

- **A (lines 1-6), frame 0** (zoom 0.899 drifting to 0.915; the light moves to the rows and the slips): WHY DOES THE RUPEE /
  KEEP FALLING? (Eczar 200, the second line peacock); one brass rule ₹0-₹100 and two coin rows on it (D = 29 world px, one
  coin = ₹1): **3.32 coins** (₹3.32 · 1947-48 · RBI FISCAL-YEAR AVERAGE · TIED TO STERLING) and **92.91 coins** (23 DEC 2026 ·
  FBIL REFERENCE RATE, ₹92.91 in peacock) = true scale; DRAWN COINS AND WEIGHTS ARE GENERIC, NOT REAL DESIGNS; the unit slip
  ONE COIN = ₹1 / A ROW = RUPEES NEEDED FOR $1. Everything is on screen at t = 0. Line 1 "three": the short row is ringed;
  line 2 "ninety-two": a ping at the long row's end; line 3 "Twenty-eight": **×28** (Eczar 300, peacock) with IN RUPEES / PER
  DOLLAR, the long row underlined; line 4 "falling": the question underlined; lines 5-6: the slip THE RATE = RUPEES FOR $1 /
  BIGGER NUMBER = WEAKER RUPEE lights on "price".
- **B (lines 7-10)** IMPORT COVER: THEN AND NOW (ONE SQUARE = ONE WEEK OF IMPORTS): left JULY 1991 (on "July"), **≈ ₹26** (on
  "twenty-six"; 8 JUL 1991: ₹25.86 / NEW YORK RATE · FED H.10), **2 week slips** light on "two" (≈ 2 WEEKS, “A MERE FORTNIGHT” /
  BUDGET SPEECH · 24 JUL 1991), a crate of generic gold bars glints on "gold" (GOLD SHIPPED ABROAD / MAY AND JULY 1991); right
  LATE 2026 (on "late"), **≈ ₹93** (on "ninety-three"; 23 DEC 2026: ₹92.91 / FBIL REFERENCE RATE), **43.3 week slips** light in a
  wave on "ten" (≈10 MONTHS, “AROUND 10 MONTHS” · RBI / 4 DEC 2026), the slip **$700.9 BILLION** / RESERVES · AS ON 18 DEC 2026 ·
  RBI on "reserves"; line 10 "stronger": the 2 slips ringed, the 43.3 bracketed.
- **C (lines 11-13)** THREE SEALED LEDGERS: three maroon ledgers tied with cotton string, cream tags A B C (letters peacock
  when lit); slips QUESTION A / WHY THE LONG CLIMB, / EVER SINCE 1947? / OPENED IN III (on "falling"), B / THE RBI: / CAN IT
  HOLD THE LINE? / OPENED IN IV (on "stop"), C / WEAKER = WORSE? / WHO GAINS, WHO PAYS / OPENED IN V (on "bad"). **Stages 2-4
  answer them by adding a NEW `items.Ledger(x, y, 880, 600, t_in, "A", lit_t=t, open_t=t_answer)` at their station (3A, 4B,
  5E) whose string is untied and cover opened on the answer, and ringing it; 1C's ledgers stay tied (`ctx.loops`).**
- **D (lines 14-17)** THE FIXED YEARS: a brass £ weight (POUND STERLING); a rule ₹0-₹8 and a coin row (D = 150) with
  3.32 coins (1947-48: ₹3.32 / RBI · FISCAL-YEAR AVERAGE); a cotton thread ties the row to the weight on "tied" (PEGGED TO
  STERLING · RBI lights); line 16 "thirty": the row steps to 4.76 coins and 19 SEP 1949 · DEVALUED 30.5% lands (AS THE STERLING
  AREA DID · RBI CHRONOLOGY); line 17 "four": **≈ ₹4.76** (RBI FISCAL-YEAR AVERAGES / ₹4.76–4.79), "seventeen": SEP 1949 TO JUN
  1966 · ≈ 16.7 YEARS · COMPUTED underlined.
- **E (lines 18-20)** MON 6 JUN 1966 (on "sixth"): RUPEES FOR $1: the row (D = 150, ₹0-₹9) steps 4.76 -> 7.50 coins on
  "seven", **₹7.50** lands (WAS ₹4.76 marked); BEFORE: OFFICIAL RATE 1960–65 · WORLD BANK (IMF) · CALENDAR-YEAR AVERAGE / AFTER:
  FROM 6 JUN 1966 · RBI CHRONOLOGY; **+57.5%** RUPEES NEEDED PER DOLLAR on "fifty-seven"; WHAT ₹100 FETCHED, IN DOLLARS ·
  COMPUTED: a brass bar $21.00 shortens to **$13.33** on "thirty-six" and **−36.5%** DOLLAR VALUE OF ONE RUPEE / THE RBI'S
  MEASURE lands; ONE EVENT, TWO MEASURES lights on "other".
- **F (lines 21-24)** FROM 25 SEP 1975 (on "seventy-five") / TIED TO A BASKET (on "basket"): the thread now ties a cane
  basket of blank brass weights to four coin rows on one scale (D = 97.5, ₹0-₹20; no grooves): 1975 · ₹8.38, 1980 · ₹7.86,
  1985 · ₹12.37 fill in a wave after "basket", **1990 · ₹17.50** on "seventeen" (WORLD BANK (IMF) · CALENDAR-YEAR AVERAGES; SET
  BY THE RBI · ±5% BAND · TO 1992 on "band"); line 23 "pressure": the thread pulls taut and trembles; line 24 "ninety-one":
  **1991** (peacock) under the basket, "broke": the thread SNAPS (the ends recoil; a snip, a small shake); NEXT: II · 1991 and
  the peacock arrow out RIGHT at E(24) - 0.05; the station sinks back (Veil 0.30) at E(24) + 0.1. Last key E(24) - 0.15.
- Then scene.py's turn: the payoff is engraved into U1 at E(24) + 0.30 (CLOSED I · THE FIXED YEARS / ₹3.32 → ₹4.76 → ₹7.50
  → ₹17.50 / SET BY OFFICIALS, NOT PRICES, the last line peacock), held, the camera glides down across the sheesham to J2
  (II · TWO WEEKS OF DOLLARS · 1990–1993 · THE PAYMENTS CRISIS), whose numeral is enamelled at L(25) - 0.30; chapter 2 lands on
  2A (a placeholder until stage 2).

### Checked (stage 1; final code, final timing, words.json)

- `out/contact_ch01.jpg` (frame 0 and a still per line at its landed moment, plus three turn moments); `out/strips_ch01.jpg`
  (every move: 1A->1B, 1B->1C, 1C->1D, 1D->1E, 1E->1F (6 frames each) and 1F->U1->sheesham->J2->2A (8 frames): no empty frame
  (props, bolsters and the sheesham strip pass by; the turn shows the engraved payoff, the strip and J2 with its numeral
  enamelled)); 1080p sheets of 1A, 1B, 1F and the turn looked at full size (`scratchpad/L039/hd1.jpg`, `hd2.jpg`); the 720p
  draft with the voice **`out/draft_ch01.mp4`** (0-105.2 s, 295 s on 3 workers) and frames pulled from it at the hit words
  (`out/draft_ch01_frames.jpg`: every figure lands on its word; "?" before, never a value in between).
- `checks39.py films/L039_rupee_vs_dollar 0 106 0.25`: **0 findings** (no text closer than 5 % to a side or 7 % to the top in a
  hold, nothing readable under the 74 % line, no text under 20 px caps at 1080p, no overlaps). `make_beats.py`: 0 warnings.
  `rule439.py films/L039_rupee_vs_dollar 1 24`: only the accepted exception (line 4's hook question). `facts.py`: every assert
  passes.
- Fixed after the passes: the jaali light was invisible on the light cotton (screen blend), then too strong (a wallpaper
  pattern behind type): now soft shade bars + warm openings in sparse patches; tufts too faint (puffs, creases and buttons
  added); the → glyph (no font here has it) in BIGGER NUMBER → WEAKER RUPEE, SEP 1949 → JUN 1966 and the U1 payoff (now "=",
  "TO", "·"); 1B's long notes ran into the other column (split in two lines); the reserves slip showed blank before its word
  (it now appears on "reserves"); 1D-1F's coins were too small (D 110 -> 150); 1E's ₹7.50 sat on the groove (moved past it);
  1F's empty grooves showed each row's length before its word (no grooves there now); 1F's labels ran past the right edge,
  the 1991 label overlapped NEXT and the thread was too short to read when it snapped (rows moved, thread 390 px, 1991
  under the basket); NEXT: II · 1991 landed as the camera left (now on "ninety-one", the arrow on "broke"); DRAWN COINS ...
  was 14 px on a slip (now its own line); 1E's ₹0 touched the 5 % margin; rule-5 repeats re-worded (see Honesty rules).

## Unsure (stage 1)

- **The look is LIGHT** (white cotton, dark ink, like L038's concrete): the burned captions sit on the dark sheesham strip at
  the station zoom, but stage 4 should check the caption style once over a turn (the plaques are bright brass).
- **The cotton reads as cloth but quietly**: tufts, folds, bolsters and the jaali patches carry it; at the hold zoom it can
  look like cream paper in a still. Stage 4 may raise the tuft contrast a little if the render agrees.
- **1A's coins are small** (D = 29 world px ≈ 13 px at 1080p): true scale for 3.32 vs 92.91 on one rule needs it; they read
  as coins in the draft; a push-in was not added (the hook holds the whole station).
- **"About ninety-three rupees" in line 9** is "late 2026" (FBIL Nov average 93.65, 23 Dec 92.91); the RBI's "around 10
  months" is dated 4 Dec 2026 (reserves as on 27 Nov); the slip shows $700.9 bn AS ON 18 DEC 2026: all dated on screen.
- **1B compares import cover** ("about two weeks" from the 1991 / 1992 budget speeches vs "around 10 months", RBI) on one
  scale of week squares (10 months = 43.3 weeks, COMPUTED at 52/12 a month): the same measure, both quoted.
- **1F's drift rows** (1975, 1980, 1985, 1990) are World Bank (IMF) calendar averages shown on screen only (the voice says
  "from 1975 ... by 1990"): 1980 is lower than 1975 (honest; not a smooth line).
- The voice's line 92 "Mostly prices, plus oil and money flows" summarises the market years (1993-2025: 3.3% vs 3.9% a
  year, close, slightly less); stage 4's finale must keep the qualifier on screen ("since the market took over", line 97) and
  never apply "mostly prices" to 1947-1993 (from 1960 the rupee fell MORE than the gap: the fixed years).
- **Photos**: none in chapter I (the world is drawn); P01-P05 are registered for II-VI. The coin leads (public domain) were
  not fetched (429 once).
- `pipeline/briefs/looks_used.txt` was NOT edited (pipeline is read-only): see the checklist line for the owner.

## The voice (Chatterbox; built, checked, lines 1, 13, 22 re-voiced, FROZEN)

- **Chatterbox** (`films/_kit/voice.json`: exaggeration 0.5, cfg 0.5, temperature 0.7), lead 0.4 s, tail **7.99 s**
  (`meta.json`; set by `set_tail39.py` so the end screen is exactly the last 16.0 s from L(96) - 0.4 = 445.691 s), one take
  per chapter (each line voiced on its own, seed 1000 x id + attempt, joined with 0.65 s pauses), chapter pauses **2.8 s**
  (`gap_after` of lines 24, 37, 51, 67, 80), line 95's `gap_after` **3.0 s** (the finale's lift-off), breathing gaps
  0.3-0.75 s. Total **461.691 s (7:41.7)**.
- How it was built (all logged): the pronunciation test first (`name_test39.py`, `scratchpad/L039/names.txt` and
  `names2.txt`, logs `scratchpad/L039/names/name_test*.log`; small.en + medium.en, beam 5): rupee, rupees, devaluation,
  sterling, sterling-area, RBI, remittances, taper / tapering / taper tantrum, lakh, crore, fortnight, Parliament, NRI dollar
  deposits, the real exchange rate, Bank of England, State Bank of India, absorbers or amplifiers, GDP heard right; **"paise"
  heard "pays" by both models -> spoken "pie-say"** (heard "paise" by both); **"FBIL" heard "FBI-L" -> never voiced** ("the
  official benchmark rate"; FBIL on screen only); "LERMS" not voiced ("sixty percent ... moved to market rates"). Then
  `tools/film_build.sh films/L039_rupee_vs_dollar voice` voiced all 97 lines in one run (10:33-11:08 UTC,
  `audio/chatterbox.log`, build log `scratchpad/L039/voice_build.log`; split_takes flags only line 83 "So, four habits. No
  forecasts." — a short line with two pauses: the cut is right). Then **medium.en, beam 5, on ALL 97 lines**
  (`audio/voice_check_medium.json`, `scratchpad/L039/medium.log`; Whisper loaded from soundfile as a numpy array).
- **Fixed after the checks** (`splice39.py`, one line at a time, each followed by a `KEEP_TAKES=1` re-split; the first T01 is
  in `scratchpad/L039/takes_v1/`; chain `scratchpad/L039/splice_chain.sh`, log `splice_chain.log`): **13** "And is a weaker
  rupee actually bad?" was heard "weaker Ruby" (small) and "a week or Ruby" (medium): re-voiced with `REQUIRE=rupee`
  (attempt 1: both models exact, 1.00 / 1.00); **1** "three rupees thirty-two pie-say" came out "pie say" / "pi, say"
  (a gap inside the word): re-voiced with `REQUIRE=paise` (attempt 0: both models "32 paise"); **22** "seventeen rupees fifty
  pie-say" lost its last syllable ("50 pie" / "50 pi"): re-voiced with `REQUIRE="paise|say"` (attempt 0: both "50 paise").
  Then `set_tail39.py`, `KEEP_TAKES=1 ... voice`, `word_times.py`, medium.en on 1, 13, 22 again (merged). The voice_check
  scores of 1 and 22 read 0.62-0.77 only because the spoken text is the respelling "pie-say" while Whisper writes "paise".
- **Accepted** (the remaining differences): number formats (2, 18, 36, 39, 44: "92.91 rupees", "7.50 rupees", "On 1 March
  1993", "7.5 times", "On 22 May 2013"); 29 "the ruby was cut" (medium only; small.en "rupee"); 75 "46 and a half lack"
  (medium's spelling of lakh; small.en "46.5 lakh"); 76 / 94 "weak or" for "weaker" (medium only; small.en exact). Stage 4
  should listen once to lines 1, 13, 22 and 29 in the mix.
- **THE VOICE IS FINAL. Do not edit `text` / `spoken` / `gap_after` and do not run `tools/film_build.sh ... voice` (except
  with `KEEP_TAKES=1`, which only re-splits the same takes):** every time in every chapter would move. (`hero` / `typed` may
  be edited; then run only `python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L039_rupee_vs_dollar`.)
  md5 of the frozen files: `tools/long_film/L039/voice_hash.txt`; a copy of the frozen script.json:
  `tools/long_film/L039/script_frozen.json`.
- `audio/voice_check.json` (small.en, all 97, the re-voiced lines merged) and `audio/voice_check_medium.json` (medium.en, all
  97, 1 / 13 / 22 re-checked and merged) are complete; `audio/words.json` is written. **Commit** `audio/takes/*.wav`,
  `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and `fonts/` with the film (the
  owner's job).

## Chapters: lines and times

| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |
|---|---|---|---|---|---|---|---|---|
| 1 I The fixed years (with the hook) | `chapters/ch01.py` | 1-24 | 0.40 | 101.92 | 101.5 s | 309 | row 1 (y 0), right | BUILT (stage 1) |
| 2 II Two weeks of dollars | `chapters/ch02.py` | 25-37 | 104.72 | 162.92 | 58.2 s | 190 | row 2 (y 3,000), left | BUILT (stage 2) |
| 3 III The three forces | `chapters/ch03.py` | 38-51 | 165.72 | 233.94 | 68.2 s | 212 | row 3 (y 6,000), right | BUILT (stage 2) |
| 4 IV What the RBI does | `chapters/ch04.py` | 52-67 | 236.74 | 305.45 | 68.7 s | 219 | row 4 (y 9,000), left | BUILT (stage 3) |
| 5 V Who wins, who loses | `chapters/ch05.py` | 68-80 | 308.25 | 365.51 | 57.3 s | 177 | row 5 (y 12,000), right | BUILT (stage 3) |
| 6 VI What you can take | `chapters/ch06.py` | 81-95 | 368.31 | 443.09 | 74.8 s | 240 | row 6 (y 15,000), left | BUILT (stage 4) |
| Finale | `chapters/finale.py` | 96-97 | 446.09 | 453.70 | 7.6 s + 7.99 s tail (end 461.69) | 24 | U6, then the lift-off to the whole room | BUILT (stage 4) |

Total 461.691 s (7:41.7), 1371 spoken words, 97 lines; end screen 445.691-461.691
lines 1-24: 309 words, 101.5 s
lines 25-51: 402 words, 129.2 s
lines 52-80: 396 words, 128.8 s
lines 81-97: 264 words, 85.4 s

Word balance per stage: stage 1 (lines 1-24) 309 words / 101.5 s; stage 2 (25-51) 402 / 129.2 s; stage 3 (52-80) 396 / 128.8 s; stage 4 (81-97) 264 / 85.4 s + the sound, render and pipeline work (the brief's guide: about 300 / 380 / 380 / 300). Pauses between chapters: 2.80 s (the turn). Line times: `beats.md`, or `ctx.L(i)` / `ctx.E(i)`.

## What stages 2-4 must know

- **The voice is final** (see above). Timing: `ctx.L(i)` / `ctx.E(i)` / `ctx.W(i, word)` (words.json; a case-insensitive
  SUBSTRING of the SPOKEN text: "two" finds "twenty-two"; "paise" is spoken "pie-say"; use `nth=` for a repeat). The turn
  lands on chapter n's J plaque at L(first) - 0.45; the chapter's first key is due at L(first) + 0.35 .. 0.55 on station A
  (even chapters: x = 27,000, travelling LEFT).
- **Rows go DOWN** (y = (ch - 1) x 3,000). Even chapters travel LEFT (station A at x = 27,000; arrows out point left).
- **The sheesham strip is the bottom of the frame** (the cotton ends at y + 960): nothing readable below y + 759 (the 74 %
  line at the hold zoom 0.9105); content x ± 1,830, y - 800 .. y + 780 (top 7 %); keep camera centres within about ± 40 of the
  station (move the light with `light=` instead).
- **No station may arrive half-empty or show a blank card**: lay every station out on arrival (slips with a title, ghost
  inks without figures, coin rows / grooves, week slips as dashed slots, tied ledgers) and light things on their words. **A
  label that carries a figure is never readable before its word** (`Slip` subs, `Ink(lit_t=)` without ghost, `ctx.Land(...,
  spin_from=)`). An empty groove reveals a row's length early: use `groove=False` or a fixed-length groove.
- **One unit, one scale**: ONE COIN = ₹1 (rows compared side by side share one D; say `F.UNIT_COIN` on every station that
  shows rates); ONE BRASS TOKEN = $1 BILLION (`TokenGrid`, `F.UNIT_TOKEN`: reserves, flows, the current account on one axis);
  ONE SQUARE = ONE WEEK OF IMPORTS (`WeekSlips`). Peacock = the key figure / the mark; nothing else is coloured for meaning.
- **Build stations from physical objects that move and change** (coin rows that grow, tokens that leave and return, the
  crate of gold that goes and comes back, a strongbox, the thread, ledgers untied); slips only for labels and sources.
- **Callbacks set up in chapter I**: (a) **1C's tied ledgers** (`ctx.loops`): answered A in 3A, B in **4C**, C in **5F** (NEW
  `AnswerLedger` with `open_t`, ringed; stage 3 moved B / C from LAYOUT's 4B / 5E); (b) **1A's two rows** (`ctx.rates["hook"]`, D = 29, X0 = -1,750): the finale returns to them; (c)
  **1F's snapped thread** (loose ends: 2F, the market rate from 1 Mar 1993); (d) **1B's week slips** (s = 96): 2E's "mere
  fortnight"; (e) **1D-1F's coin scale** (D = 150 / 97.5): 2C continues the ladder (1990 ₹17.50 -> the July 1991 steps).
- **CARE per chapter**: II (the government / the RBI with dates; the documents' words; no buyer named; never "bankrupt";
  New York rates labelled as such for 1991 / 1993 days); III (COMPUTED inflation gap, the 1960 check if a start year is
  shown; 2013's cause sourced (RBI); remittances (World Bank, calendar 2025) never added to RBI FY bars); IV (`LOW_2026_LABEL`;
  the RBI's words only; "used part of its reserves"; gold price vs sales; the swap window as history); V (on paper,
  COMPUTED, no company; the costs shown; the tuition is an ILLUSTRATION); VI (habits, not trades; no "will"; `NOT_ADVICE` in
  the world; the dated drivers).
- **Sizes** that read (world px at the hold zoom 0.9105; 1 world px ≈ 0.455 px at 1080p): headings (Eczar head) 110-130;
  hero figures (fig) 150-300; labels (condb) 76-96; notes 70-80 (Martel Sans ≥ 66 = 20 px caps; checks39 flags under);
  slip subs ≥ 74 (a slip shrinks a long line to fit: make it wider or split the line).
- **Photos**: P01-P05 registered (see Done). Place with `engine.Print("P0n", x, y, w, rot, t_in, pin=False, sfx=False)` and a
  credit line beside it (`kit.Txt`, 72-80, e.g. "PHOTO: DESIBOY101 · CC BY 4.0 · SEP 2024"). Never a person as the subject.
- **Sound** (stage 4): items cue their own sounds (`CoinRow` "ticks" (coins dropping in), `WeekSlips` "tick", `Slip` /
  `Ledger` / `Ping` / `NumeralLit` "pop", `Ledger.open_t` "snip" + "slide", `Thread.snap_t` "snip", `GoldCrate` "shimmer" /
  "slide", `BrassBar` "slide", `Bracket` "pencil", `PayoffPlate` / `Flash` "stamp"). Good fits for this world: a quiet room in
  the afternoon (a ceiling fan far off, street sound through the jaali), coins clinking into a wooden groove, a ledger string
  untied, paper slips, a brass weight set down; no cash-register ding, no siren.
- **The end screen**: `meta.json` `end_screen` {start = L(96) - 0.4, end = start + 16.0}; the placeholder finale already
  parks the whole room 6-54 % across, above the captions (the right 40 % is the dark room). Keep any frame-fixed overlay
  (`ctx.disclaimer`, hidden so far) out of the right 40 % then.

- **From stage 2 (for stage 3)**: (1) facts: copy `insert_block39_s2.py` as `insert_block39_s3.py` with **f100aa66ffe22360f65834e1b5412758**
  as the protected base (strip the STAGE-3 block, keep the STAGE-2 block) and new names `S4_*` / `S5_*` (the STAGE-2 block
  binds `_DOC`, `_in_doc`, `_q`, `SRC_ES9192`, `SRC_RBI04`, `SRC_RCF04`, `SRC_BUDGET91`, `SRC_MMD14`, `SRC_BOP26`, `SRC_SW26`,
  `SRC_PTI26`, `SRC_WB25`, `SRC_CPI`, `S2*`, `S3*`: reuse `_q` for quotes, e.g. the RBI's "We do not target any specific level
  or band" on a `QuoteSheet`). (2) Answer B (4B) and C (5E) with a NEW `items.AnswerLedger(x, y, 900, 620, t_in, "B",
  lit_t=..., open_t=...)`, ring it; write the answer on its opened pages in the munim's pencil (`Ink(font="hand", worn=False,
  track=0.0)`, 72, from x - 335 of the ledger centre; the opened book spans x - w/2 .. x + 1.5 w) as 3A does. (3) Dollars:
  `TokenPile` (ONE BRASS TOKEN = $1 BILLION; 3D/3E use s = 34, g = 6, columns of 8, `order="col"`: reuse that size for reserves
  and flows so chapters IV-V share 3D's scale, e.g. $700.9 bn = 88 columns would be 3,500 px: use a larger column, e.g. 20,
  and say the unit), `TokenFlight` for money moving (FPI outflows, the swap window's inflows), `segs` to colour FCA / gold.
  (4) A push-in must keep everything it shows between 7 % and 74 % of ITS frame (the caption mask redraws the bottom 20 %):
  size push-in labels for the push-in, fade them (`t_out`) as the camera pulls back and bring the hold's labels in after
  (2D). Land the whip wide before a deep push-in (2D's extra key at L - 0.25). (5) Rule 5 bites on names and dates too:
  "Bank of England", "set by the market", "22 MAY 2013" (make_beats compares `typed` with the caption TEXT): re-word or put
  the words on a RECREATION sheet. (6) `checks39` treats an `Ink` with `lit_t` as visible from its `t_in`: give a heading that
  sits outside a push-in frame `t_in = lit_t`.

- **From stage 3 (for stage 4)**: (1) facts: copy `insert_block39_s3.py` as `insert_block39_s4.py` with
  **7a1c85372c317d5040cde825b7f1b44c** as the protected base (strip the STAGE-4 block, keep the STAGE-2 and STAGE-3 blocks) and
  new names `S6*` / `SF*` (the STAGE-3 block binds `SRC_GOV0626`, `SRC_GOV_DOC`, `SRC_WSS`, `SRC_FCNR`, `SRC_BOP_Q2`, `SRC_FRED`,
  `SRC_REER`, `S3X_*`, `S4*`, `S5*`, `TOKEN_X_RS1_CRORE`, `REL_PRICES_FY25`, `_RD`, `_jan26`, `_dx0`, `_dx1`, `_pr`). (2) **The
  answered ledgers stand at 3A (A), 4C (B) and 5F (C)**; 1C's three stay tied (`ctx.loops`) for 6F's recap. (3) 6C's habit 2 (a new
  low is a headline): 4A's row stops at ₹96.84 (20 May) and never settles back: 6C can step a row ₹96.84 -> ₹92.91 (both FBIL) on
  1A's / 4A's scale. 6A (fast falls: 2013, 2026): 3C has the 2013 row (D = 42) and 4A the 2026 row (D = 24): reuse one coin size
  if they sit side by side. (4) Already on screen, do not repeat as new: the RBI's "absorbers or amplifiers" is NOT yet shown
  (6A's quote); "We do not target any specific level or band" is shown in 4C (6E may call back with the words, not a second
  sheet). (5) New items: `Dial` (a gauge with keyed needles: 6D's drivers?), `Recorder` (4F), `InkStamp`, `MoveWeight`, `Sheen`,
  `CutTxt` (a dated label replaced at once), `ReserveChart`, `Strongbox` / `StrongLid`. (6) Sound cues added by stage-3 items:
  `StrongLid` "snip" + "slide", `Dial` "tick" per needle key, `MoveWeight` "slide", `DropCoin` "ticks", `InkStamp` "stamp" (+ a
  shake), `Recorder` "slide" (the damper), `TokenFlight` "whoosh" + "ticks"; `Sheen`, `CutTxt`, `ArcArrow`, `BrassTray`,
  `Suitcase` are silent. (7) P05 is cropped to the bags (`crop` in photos.json; prepped file re-cut): usable at 6B as is.

## How a chapter is written

Create `chapters/chNN.py` with `def build(film, doc, ctx):`. `scene.py` imports and calls it; until the file exists the
chapter is a placeholder (the camera visits its six stations over a TO BUILD line), so the film always builds. Copy the shape
of `chapters/ch01.py` (one block per station, A ... F, each ending with its camera keys (`hold()`)). `ctx.Land(...)` RETURNS
a Num; wrap it in `add(...)`.

Rules:
1. **Own time only.** Camera / focus keys of chapter n lie in `[L(first) - 0.3, E(last) + 0.4]`. Items may appear up to 0.8 s
   before `L(first)`. **Do not add keys in the pause between chapters: `scene.py` adds the TURN there.** First key at
   `L(first) + 0.35 .. 0.55`, last key at `E(last) - 0.15`. Chapter 6 ends on its last station at `E(95) - 0.15`; the finale
   owns everything after.
2. **Own stations only.** `ctx.st(n, 0)` ... `ctx.st(n, 5)` in visiting order. Keep content within `x ± 1830`, `y - 800 ..
   y + 780`. Do not draw on the J / U plaques. End the chapter with a peacock `Arrow` out of station F in `ctx.along(n)` and
   a `Veil(ctx.board, ..., strength=0.30)`.
3. **Facts from `ctx.F` only**, each with its date and source on screen. No number that is not in `facts.py` (derived
   arithmetic is fine when facts.py asserts it: add the assert in a NEW block at the END of facts.py, above the "later stages"
   line; scan for names already bound first). **A fact lands at once**; never a rolling number.
4. **Honesty labels and CARE rules** above. Recreations go in `photos.json` `recreations` (R1, R2 ...).
5. **Show a phrase one way** (`rule439.py PROJECT first last`; `make_beats.py`).
6. **One accent: PEACOCK** (`ACC` type on the cotton, `ACC_LT` fills, `ACC_DK` type on slips). `FINK` ink, `FMUTE` notes,
   `GHOST` unlit, `INK` / `MUTE` on slips.
7. Do not edit `films/_kit/kit.py`, `scene.py` geometry, `script.json` text / spoken / gap_after or other chapters. New
   reusable items go at the END of `items.py` (add a line to its docstring).

### ctx (everything a chapter needs)

| Field | What |
|---|---|
| `ctx.L(i)`, `ctx.E(i)`, `ctx.W(i, "word", nth=0)` | line start, line end, heard time of a spoken word (`kit.Timing` + `audio/words.json`) |
| `ctx.add(item)`, `ctx.Land(x, y, size, value, t, **Num_kwargs)` | `film.add`; a fact that lands at once (font fig by default; returns the Num: add it) |
| `ctx.st(ch, k)` | centre of station k (0..5) in visiting order; `ctx.ulabel(ch)` its U plaque, `ctx.jlabel(ch)` its J plaque, `ctx.along(ch)` the direction, `ctx.row_y(ch)`, `ctx.wood_y(ch)` |
| `ctx.frame(t, x, y, w=3660, h=1580, zoom=None, rot=0, strength=0.22, radius=None, light=None)` | camera + light key framing a block (its centre 42 % down); returns the zoom; ch01 uses zoom 0.9105 |
| `ctx.cam(t, x, y, zoom, ...)` | `kit.Cam`: a hero POINT at 50 % across, 40 % down |
| `ctx.head(text, x, y, t, size=118)`, `ctx.note(text, x, y, t, size=80)` | a heading printed on the cotton (`Ink`); a small note (condb) |
| `ctx.loops`, `ctx.rates` | 1C's three `Ledger`s (A, B, C); `ctx.rates["hook"]` = 1A's two `CoinRow`s |
| `ctx.F`, `ctx.S`, `ctx.INK`, `ctx.MUTE`, `ctx.FINK`, `ctx.FMUTE`, `ctx.ACC`, `ctx.ACC_DK`, `ctx.ACC_LT`, `ctx.GHOST`, `ctx.CARD`, `ctx.BRASS`, `ctx.COIN` | facts and colours (more in items.py) |
| `ctx.board`, `ctx.band`, `ctx.disclaimer`, `ctx.marks[n]`, `ctx.BOARD`, `ctx.B_CX/B_CY`, `ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`, `ctx.P_END`, `ctx.t_final` | the board (`items.GaddiBoard`; `Veil(ctx.board, x0, y0, x1, y1, t, strength=)`), the caption mask, the hidden honesty line, the payoffs (`PayoffPlate`, `.tack` its `Flash`), the end-screen composition, the finale's start (= `E(95) + 0.1`) |

Items (items.py docstring): `GaddiBoard`, `JaaliLight`, `cotton_tex`, `wood_tex`, `brass_tex`, `jaali_tex`, `print_tex`,
`engrave`, `draw_coin`, `draw_token`, `CoinRow` (keys, `x_of(n)`, `groove`, `groove_n`, `ghost_n`), `RateRule`, `Slip`,
`draw_slip`, `Ink`, `LitTxt`, `WeekSlips` (`xy(k)`, `span()`), `GoldCrate` (`lit_t`, `leave_t`), `Ledger` (`open_t`),
`Weight`, `Basket`, `Thread` (`tight_t`, `snap_t`), `BrassBar`, `TokenGrid`, `Tag`, `RecSheet`, `Disclaimer`; stage 2:
`TokenPile`, `TokenFlight`, `QuoteSheet`, `OilDrum`, `DashBox`, `CrateBack`, `Dockets`, `ThreadLine`, `LooseThread`,
`BasketRow` / `draw_basket`, `draw_token_rgb`, `AnswerLedger`; stage 3: `Strongbox` / `StrongLid`, `BrassTray`,
`ReserveChart`, `Dial`, `MoveWeight`, `ArcArrow`, `DropCoin`, `Sheen`, `InkStamp`, `Suitcase`, `Recorder`, `CutTxt`; from L038 /
L037: `Rule`, `Arrow`, `Bracket`, `Ring`, `Ping`, `wrap_words`, `BoardBand`, `Veil`, `Flash`, `PayoffPlate`, `NumeralLit`,
`type_fade`.

## Probing one chapter

```bash
cd /home/user/money-channel
python3 films/L039_rupee_vs_dollar/probe_ch.py 2                      # a still per line -> out/contact_ch02.jpg
python3 films/L039_rupee_vs_dollar/probe_ch.py 2 --extra 120.5,130    # add in-between moments
python3 films/L039_rupee_vs_dollar/probe_ch.py 0 --times 101,102.5 --cols 2   # any times -> out/contact_custom.jpg
python3 films/L039_rupee_vs_dollar/probe_ch.py 7                      # the finale (lines 96-97 + the last frame)
python3 .claude/skills/cinematic-film/scripts/render.py --project films/L039_rupee_vs_dollar --t0 T0 --t1 T1 \
    --size 1280x720 --out out/draft_ch02.mp4 --audio audio/narration.m4a --workers 3     # 720p draft (run it detached)
python3 /tmp/claude-0/s/304593061043/scratchpad/L039/tools/checks39.py films/L039_rupee_vs_dollar T0 T1 0.25   # layout checks
python3 /tmp/claude-0/s/304593061043/scratchpad/L039/tools/rule439.py films/L039_rupee_vs_dollar FIRST LAST   # rule 5
python3 /tmp/claude-0/s/304593061043/scratchpad/L039/tools/strips.py films/L039_rupee_vs_dollar OUT.jpg t0:t1:6 ...
python3 /tmp/claude-0/s/304593061043/scratchpad/L039/tools/sheet39.py films/L039_rupee_vs_dollar OUT.jpg t1,t2,... 2   # 1080p sheet
python3 /tmp/claude-0/s/304593061043/scratchpad/L039/tools/frames.py out/draft_ch02.mp4 OUT.jpg t1,t2,... 5 "labels|..."
```
A probe sheet takes about 10-20 s; checks39 over a 100 s chapter about 1 s (no rendering); the 720p draft of 105 s took 295 s on 3 workers (it writes about 160 MB; render.py leaves `out/chunks/`: delete it; keep 8 GB free). `L039_PROJECT=<dir>` makes probe_ch.py probe a scratch copy (`make_est39.py` builds one with symlinks).

## Helper scripts

Scratch: `/tmp/claude-0/s/304593061043/scratchpad/L039/tools/`; durable copy with a README: `tools/long_film/L039/` (copy it back
to the scratchpad if the scratchpad is gone: `*.py` -> `scratchpad/L039/tools`, `facts/` -> `scratchpad/L039/facts`,
`names*.txt` / `script_voiced.json` / `script_frozen.json` / `voice_hash.txt` -> `scratchpad/L039/`). Stage 1 wrote:
`make_script39.py` (text / spoken / gap: do NOT re-run), `heroes39.py` (hero / typed / fact_notes; asserts the voice fields
against `script_voiced.json`), `assemble_facts39.py` (built facts.py: do NOT re-run once a later block exists),
`make_meta39.py` (meta.json + the description measured as upload.py builds it), `set_tail39.py`, `chtable39.py`,
`make_est39.py`, `name_test39.py` (+ `names.txt`, `names2.txt`), `checks39.py` + `checks_lib.py` (L039 cap heights),
`rule439.py`, `splice39.py` (re-voice ONE line and splice it in; ALWAYS pass `REQUIRE=<word>`; `REQUIRE="a|b"` accepts
either), `medium_check.py`, `sheet39.py`, `still39.py`, `strips.py`, `frames.py`, `measure_desc39.py`; generic copies from
L035-L038: `line_retest35.py`, `merge_vc.py`, `word_mask35.py`, `landcheck35.py`, `times35.py`. Stage 2 wrote:
`insert_block39_s2.py` (+ `facts/stage2_block.py`; protected base = stage 1's md5), `heroes39_s2.py` (hero / typed of 25-51),
`tw39.py` (text widths in world px with the film's fonts: `python3 tw39.py "condb:72:SOME TEXT"`). Stage 3 wrote:
`insert_block39_s3.py` (+ `facts/stage3_block.py`; protected base = stage 2's md5 f100aa66...), `heroes39_s3.py` (hero / typed of
52-80). Stage 4 wrote: `insert_block39_s4.py` (+ `facts/stage4_block.py`; protected base 7a1c8537...), `heroes39_s4.py`,
`items/stage4_items.py`, `camcmp39.py`, `pixcmp39.py`, `review39.py`, `measure_desc39s4.py`; copied from L038: `endcheck35.py`,
`mix_check35.py`, `cuekinds38.py`. Later stages: copy
`insert_block39_s2.py` as `insert_block39_sN.py` with the previous stage's facts.py md5 as the protected base (stage 3:
f100aa66...; stage 4: 7a1c8537...), and `heroes39_s3.py` as `heroes39_sN.py`.

## Known quirks and traps

- Fonts: `fig` / `head` Eczar (caps 0.65; ₹ ≈ × · – ½ $ £; NO ⅓ →), `cond` / `condb` / `label` Martel Sans (caps 0.68; ₹ ≈ ×
  · – ½; NO ⅓ →: write "TO"; Martel Sans is WIDE: about 0.62 em a capital; measure with `kit.text_width`), `serif` Martel
  (₹), `hand` Kalam (₹). Arrows: `items.Arrow`.
- The light look: `Txt` shadows are off (kit style "studio", overridden in scene.py); dark ink on the cotton; peacock for the
  accent. `Veil` redraws the cotton (not a dark shade).
- `Slip(x, y, ...)`: (x, y) is the slip's LEFT-CENTRE; a brass pin sits on its top edge. A slip's height must hold title x
  0.70 + subs x 1.30 + margins; a long sub shrinks to fit the width (checks39 then flags SMALL): widen it or shorten it.
- `CoinRow`: keys [(t, n)]: the first key is the count shown from that time (n fractional: the last coin is cut); later keys
  add coins in a wave (`wave` s). The groove (`groove_n` coins, default the largest count) is drawn from `t_in`: give a row
  that fills later `groove=False` or a fixed-length groove, or its length shows early. The figure beside a row is NOT part
  of the item: add a `ctx.Land` at the row's end (`x_of(n)`).
- `Thread`: needs a visible length (≥ 300 world px) to read when it snaps; `tight_t` before `snap_t`.
- `JaaliLight` is faint on purpose (bars shade 0.06, openings glow 0.045, patches 2,300 wide every 8,800); the cotton's tufts
  sit on a 675 x 520 grid.
- `GaddiBoard` caches a far view below zoom 0.09.
- A render worker re-loads scene.py, the chapters, items.py and facts.py for every chunk: never leave a half-written file in
  the film folder while a render runs.
- make_beats' chronology lint reads ANY 4-digit 1000-2099 number in `text` as a year ("FY2025-26" is not read).
- `nohup setsid CMD &` prints "Done" at once (setsid forks): check with `pgrep -fa`.
- (stage 2) `ctx.W(i, "one")` etc. are SUBSTRINGS of the spoken text: check the word is not inside an earlier word (line 36
  "one" is safe; "two" in line 39 finds "two point two"). The opened `Ledger` hides its tag; `AnswerLedger` also drops the
  tag from the checks. A white `Thread` on white cotton barely reads when short: `LooseThread` draws a dark edge.
- Whisper writes "rupee" as "Ruby" now and then (small.en more than medium.en): accept a one-model "Ruby" (line 29 medium),
  re-voice when both models hear it (line 13 was re-voiced). "pie-say" (paise) can come out as "pie say" / "pi" with a gap:
  lines 1 and 22 were re-voiced until both models heard "paise" / the full word.

## Remaining checklist

- [x] Stage 1: facts (MODEL BLOCK verbatim + FILM BLOCK, all asserts pass), script (lint 0 warnings, fact_notes), the voice
      (built, checked with small.en and medium.en on all 97 lines, lines 1 / 13 / 22 re-voiced, FROZEN), meta.json, photos.json
      (P01-P05) + credits.md (draft), LAYOUT.md, the scaffold (scene.py, items.py, probe_ch.py), chapter I built, probed,
      checked (checks39 0 findings, rule439 only the hook), stripped, 720p draft with its frames sheet; helper scripts in
      `tools/long_film/L039/`.
- [ ] Commit `audio/takes/*.wav`, `audio/narration.m4a`, `audio/timing.json`, `audio/words.json`, `audio/voice_check*.json` and
      `fonts/` with the film (the owner's job: this stage does not commit or push).
- [x] Stage 2: chapters II-III (`ch02.py`, `ch03.py`; lines 25-51) built, probed, checked (checks39 0 findings, rule439 only
      accepted exceptions, make_beats 0 warnings), stripped, 720p drafts with frames sheets; OPEN QUESTION A answered (3A);
      hero / typed of 25-51 (`heroes39_s2.py`); the STAGE-2 facts block (facts.py md5 f100aa66...); helpers in
      `tools/long_film/L039/`.
- [x] Stage 3: chapters IV-V (`ch04.py`, `ch05.py`; lines 52-80) built, probed, checked (checks39 0 findings, rule439 only
      accepted exceptions, make_beats 0 warnings), stripped, 720p drafts with frames sheets; OPEN QUESTION B answered (4C), C (5F);
      the 3D / 3E honesty note (ch3); hero / typed of 52-80 (`heroes39_s3.py`); the STAGE-3 facts block (facts.py md5
      7a1c8537...); P05 cropped; recreations R7-R10; helpers in `tools/long_film/L039/`.
- [x] Stage 4: chapter VI (`ch06.py`, lines 81-95) and the finale (`chapters/finale.py`, 96-97) built, probed, checked (checks39
      365-462 s 0 findings, rule439 1-97 only accepted exceptions, make_beats 0 warnings), the STAGE-4 facts block (md5 15f57259...),
      the continuity pass, the effects and the score (-15.0 LUFS, -1.6 dBTP, 0 words under 8 dB, Whisper mean 0.971), the full 1080p
      render (7:41.7) with captions (noise_scan 0 / 1846) reviewed and fixed, the end screen measured, thumb_t 23.0, credits.md,
      photos.json R11-R12, the pipeline files (tools/film_spec.py; description 4,395 bytes; 16 chapters); helpers in
      `tools/long_film/L039/`.
- [ ] The owner: listen once, commit, upload / schedule (Wed 3 Feb 2027, 23:30 IST = 2027-02-03T18:00:00Z); add THE GADDI to
      `pipeline/briefs/looks_used.txt` (pipeline is read-only for film stages): "THE GADDI: an exchange house's white cotton
      gaddis from above in late-afternoon jaali light, bolsters, sheesham strips, engraved brass plaques, coin rows in wooden
      grooves (1 coin = ₹1), a cotton thread that snaps, peacock (L039)".
