# L039_rupee_vs_dollar: build state (read this first, then LAYOUT.md)

STATE: STAGE 1 DONE (31 Dec 2026 UTC): facts, script, the voice (built, checked, three lines re-voiced, FROZEN), meta.json,
photos, LAYOUT.md, the scaffold and chapter I built to the full standard and reviewed. Chapters II-VI and the finale are
placeholders (the film builds and probes end to end). Nothing is uploaded, scheduled, committed or pushed.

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
| 2 II Two weeks of dollars | `chapters/ch02.py` | 25-37 | 104.72 | 162.92 | 58.2 s | 190 | row 2 (y 3,000), left | placeholder (stage 2) |
| 3 III The three forces | `chapters/ch03.py` | 38-51 | 165.72 | 233.94 | 68.2 s | 212 | row 3 (y 6,000), right | placeholder (stage 2) |
| 4 IV What the RBI does | `chapters/ch04.py` | 52-67 | 236.74 | 305.45 | 68.7 s | 219 | row 4 (y 9,000), left | placeholder (stage 3) |
| 5 V Who wins, who loses | `chapters/ch05.py` | 68-80 | 308.25 | 365.51 | 57.3 s | 177 | row 5 (y 12,000), right | placeholder (stage 3) |
| 6 VI What you can take | `chapters/ch06.py` | 81-95 | 368.31 | 443.09 | 74.8 s | 240 | row 6 (y 15,000), left | placeholder (stage 4) |
| Finale | `chapters/finale.py` | 96-97 | 446.09 | 453.70 | 7.6 s + 7.99 s tail (end 461.69) | 24 | U6, then the lift-off to the whole room | placeholder (stage 4) |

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
- **Callbacks set up in chapter I**: (a) **1C's tied ledgers** (`ctx.loops`): answer A in 3A, B in 4B, C in 5E (NEW Ledger
  with `open_t`, ringed); (b) **1A's two rows** (`ctx.rates["hook"]`, D = 29, X0 = -1,750): the finale returns to them; (c)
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
`Weight`, `Basket`, `Thread` (`tight_t`, `snap_t`), `BrassBar`, `TokenGrid`, `Tag`, `RecSheet`, `Disclaimer`; from L038 /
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
L035-L038: `line_retest35.py`, `merge_vc.py`, `word_mask35.py`, `landcheck35.py`, `times35.py`. Later stages: copy L038's
`insert_block38_s2.py` pattern (`tools/long_film/L038/`) as `insert_block39_sN.py` with this stage's facts.py as the protected
base (md5 above), and `heroes39.py` as `heroes39_sN.py`.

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
- [ ] Stage 2: chapters II-III (`ch02.py`, `ch03.py`; lines 25-51): 1991 (tokens draining, the gold crates, the July steps,
      the fortnight, the market from 1 Mar 1993); the three forces (the inflation gap chart, 2013, the current-account stacks),
      OPEN QUESTION A answered (3A); hero / typed of 25-51 (`heroes39_s2.py`); a STAGE-2 facts block.
- [ ] Stage 3: chapters IV-V (`ch04.py`, `ch05.py`; lines 52-80): 2026 and the RBI (the weakest reference rate, reserves on
      one axis, the swap window), OPEN QUESTION B (4B); winners and losers, the real exchange rate, OPEN QUESTION C (5E).
- [ ] Stage 4: chapter VI (`ch06.py`, lines 81-95), the finale (`chapters/finale.py`, lines 96-97: back to 1A's rows, the
      inflation-gap line over the market years, the right 40 % empty for the last 16 s), continuity, sound and score, the full
      render with captions and its review, the thumbnail, `credits.md`, the pipeline files (`tools/film_spec.py`).
- [ ] The owner: listen once, commit, upload / schedule (Wed 3 Feb 2027, 23:30 IST = 2027-02-03T18:00:00Z); add THE GADDI to
      `pipeline/briefs/looks_used.txt` (pipeline is read-only for film stages): "THE GADDI: an exchange house's white cotton
      gaddis from above in late-afternoon jaali light, bolsters, sheesham strips, engraved brass plaques, coin rows in wooden
      grooves (1 coin = ₹1), a cotton thread that snaps, peacock (L039)".
