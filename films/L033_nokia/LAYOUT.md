# L033_nokia: LAYOUT (the world, the geometry, the stations, the turns, the finale)

Read STATE.md first (care rules, honesty rules, how a chapter is written). This file is the map.

## The look: THE RIVER (one river, six reaches: logs to networks)

**One Finnish river seen from straight above**, in the low light of a northern evening (a warm pool of light from the top
left, cooler and darker to the bottom right). It flows in **six long reaches, one per chapter**, joined by five wide
bends; **downstream = forward in time** (odd reaches flow left -> right, even reaches right -> left; rows go DOWN). The
river rises at the top left (row 1 enters from the world's left edge) and leaves the world at the bottom left (row 6). Its
water is dark (tannin-brown with a teal sky in it); flow streaks drift downstream all the time (`RiverBoard._live`), and
single logs drift in the two outer lanes (y ± 1110-1200, outside the rafts). The banks are organic (low hills of 0-170 px,
`RiverBoard.wobble`), glacier-smoothed granite and gravel with boulder clusters and reeds; beyond them pine and birch
forest with moss clearings and granite outcrops. The world fades into dark forest at its edges.

**The stations are rafts**: pale planed-pine decks (3900 x 1800; boards run along x with visible seams), log floats showing
at both ends, rope lashings at the corners, a soft shadow on the water. Everything readable sits ON the deck (dark ink,
violet accent); credited photos are pinned with two brass tacks (`items.Pins`); printed recreations are paper pages
(`items.DocPage`). **The J / U boards** at the reach ends are tar-edged rafts (3300 x 1600): **J** = the chapter's numeral
(Big Shoulders Stencil), title, sub stencilled in black (`RiverBoard._jboard`), its numeral re-painted violet as the
chapter starts (`NumeralLit`); **U** = a blank board on which the payoff is stencil-sprayed as the chapter ends (`PaintMark`).

Row 1's stretch round station 1D is **the rapids** (x 13,300-19,100: white-water streaks, boulders; the stream speeds up),
"the mill on the rapids" of 1865; on its top bank the **pulp mills** (two roofs) and, near 1E, the **rubber and cable
works** with their **two tributary streams** joining the river (the 1967 merger, as geography). Later stages may add bank
buildings of their own (`scene.BUILDINGS`: `(kind, x, y, w, h, rot)`, kinds mill / works / shed / factory), e.g. a phone
factory on a bank of row 3 (generic, labelled nothing: decoration), an empty yard on row 5, a base-station factory on row 6
(NEVER labelled as the Chennai phone plant).

**Accent: TIMBER-MARKING VIOLET** (the paint foresters and log floaters mark wood with): `ACCENT` (124, 54, 196) fills /
rings / sprayed marks / tags; `ACCENT_DEEP` (96, 32, 166) as TYPE on the pine; `ACCENT_LT` (196, 166, 255) on the dark
water / land. Violet = the key figure of a line, the marks, the J numerals, the payoffs' accent line. Nothing else is
coloured for meaning (no green/red for up/down). New for the channel: no long film used violet, a river or rafts (L029
used a pump room, L032 a teak counter; Short 164 was a dawn riverbed with a sluice, Short 147 a cable works floor at night,
Short 139 a telecom tower in rain).
**Ink**: `INK` (34, 30, 28) on the pine; `MUTE` (104, 88, 70) notes; `DIMTXT` laid-out (unlit) labels; `GHOST` unlit
things (ghost logs); `CREAM` type on water / land.

**The unit: ONE LOG** (a cut pine log seen from above, lying across the deck; bundles of ten bound with two rope lashings;
a fraction = a log cut short). Say the unit on every station that counts with logs; logs compared side by side share
one size and pitch (`items.LogBoom`, pitch 29, d 25, length 300, bundle gap 22 in 1A). Used: **1A ONE LOG = €100
MILLION**: 2007 phone profit 75.84 logs vs the 2013 price 37.9 + 16.5 logs. Planned (stages decide, and SAY the unit):
II net sales 1997 vs 2000 (ONE LOG = €1 BILLION: 8.8 vs 30.4 logs); III phones per year 2001-2007 (ONE LOG = 10 MILLION
PHONES, or `items.PhoneRow`); IV the phone business 2007 profit vs 2012 loss (logs in the water = a loss?: keep it
honest and simple); V the price split (the 1A booms return small); VI 2025 sales by customer (telecom / enterprise /
licensees; 147 drew this as cables: use logs or skip).

**Type** (fonts/, LICENSES.txt): `cond` = Fira Sans Condensed SemiBold (labels, notes, figures in text; has € ≈ · × →
− – ₹; caps ≈ 0.69 em), `fig` = Fira Sans Extra Condensed ExtraBold (hero figures), `sten` = Big Shoulders Stencil
Display ExtraBold (years, the J numerals, the payoffs' accent line, A / B markers), `serif` = Source Serif 4 (printed
pages), `serifb` (bold; spare), `hand` = Homemade Apple (not used on screen).

## Geometry (world px; a 16:9 frame at zoom z shows 3840/z x 2160/z)

- Reach r (= chapter r) centre **y = (r - 1) x 4200** (0, 4200, 8400, 12,600, 16,800, 21,000). The river is **2600** wide
  (y ± 1300, banks wobble ± 170); **1600** of land between reaches. A raft's deck is **3900 x 1800** (y ± 900); a station's
  **content box 3600 x 1600** (y ± 800).
- Columns **x = c x 5400**, c = 0..5. **Odd chapters travel RIGHT** (station A at x = 0, F at 27,000), **even chapters
  LEFT** (A at 27,000, F at 0). `ctx.st(ch, k)` gives station k in visiting order.
- Board columns **x = -5400 (left), 32,400 (right)**: chapter n's U at the END of its reach, chapter n+1's J right BELOW
  it at the START of the next reach (J1 at (-5400, 0)). Bend centres at **x = 35,000** (right: after reaches 1, 3, 5) and
  **-8,000** (left: after reaches 2, 4), half-annuli of radius 800-3400 (`items.BEND_R0 / R1`).
- The world (`EXTENT` / `ctx.BOARD`): **(-15,500, -3,300) .. (39,200, 24,300)**; the legend plate at its bottom left.
- Station framing: `ctx.frame()` puts the block's centre at **42 % down** (a strip of water shows above the raft) at zoom
  **0.88-0.91** (`ctx.fit()` = 0.90). At 0.90 the frame shows about 4,270 x 2,400: the raft from just below the top edge
  to about 78 % down, water and the near bank below (the caption band). **Nothing readable below y + 760** of a station's
  centre (the 74 % line at zoom 0.90 is about y + 770); type at least 7 % below the frame top (about y - 830). The caption
  mask (`BoardBand`, top 0.80) redraws the plain board under the captions.
- Sizes that read (world px at zoom 0.90; 20 px caps at 1080p ≈ Fira Condensed 66): notes **80-90** (80 the floor),
  heads **96-112**, labels **100-130**, hero figures **fig 280-340**, years **sten 300-420**, page text **serif 64-76**,
  page headers 54-62, plank tags 196 high with 112 type.

## Stations (built: chapter 1; planned: II-VI — a PLAN, later stages refine)

The camera conventions, `ctx`, and the rules are in STATE.md ("How a chapter is written").

### I THE MILL ON THE RAPIDS (reach 1, lines 1-21) — BUILT (stage 1), see chapters/ch01.py docstring
- **1A** (1-4) frame 0, the hook, TRUE SCALE: 2007 · ONE YEAR · NOKIA'S PHONE BUSINESS · OPERATING PROFIT, 75.84 logs,
  **€7.58** BILLION (violet) · 4 IN 10 PHONES SOLD (ten generic candybars, four lit) · 2013 · THE WHOLE PRICE, 37.9 + 16.5
  logs, **€5.44** BILLION; line 4: the profit's logs beyond the price's length painted violet, a bracket, ≈ 1.4×.
- **1B** (5-8) THE QUESTION: P01 old Nokia phones; the study's page (RECREATION, the anonymous manager's words); OPEN
  QUESTION A (answered in IV) and B (answered in VI).
- **1C** (9-10) IN THIS FILM: six plank tags lit as named; a sketch of the river itself (six reaches).
- **1D** (11-14) 1865 · TAMMERKOSKI RAPIDS; WOOD -> PULP; FREDRIK IDESTAM · MINING ENGINEER; 1871 · NOKIANVIRTA · MILL NO. 2;
  NOKIA AB (the station sits at the foot of the rapids).
- **1E** (15-17) 1967: NOKIA AB / RUBBER WORKS / CABLE WORKS planks -> 1967 · ONE COMPANY · 5 BUSINESSES -> five planks.
- **1F** (18-21) 1982 · CAR PHONE · NMT; 1 JULY 1991 · FIRST GSM CALL (a generic network sketch); REMEMBER THIS NETWORK ·
  CHAPTER VI; NEXT: THE GREAT SELL-OFF; the violet arrow out right.

### II SELL THE PAST (reach 2, lines 22-31; travelled LEFT: 2A at x = 27,000) — BUILT (stage 2): see chapters/ch02.py's
docstring and STATE.md "What chapter 2 contains" (the plan below, kept for reference, was refined: 2B's planks sink within
about 2 s; 2F is THE PAST -> PAID FOR -> THE FUTURE beside a tally stick, the plant for line 87)
- **2A** (22-23) EARLY 1990s · TELECOMS AS THE CORE BUSINESS (20-F 2014's words, paraphrased); JORMA OLLILA · CEO FROM 1992
  (role and date only; no photo with a clean licence is available: plain type, a name plank).
- **2B** (24-26) **THE SELL-OFF**: 1E's five-business idea returns as nine planks stencilled PAPER · PERSONAL COMPUTERS ·
  RUBBER · FOOTWEAR · CHEMICALS · POWER PLANT · CABLE · ALUMINIUM · TELEVISION (`F.SOLD_S`), each SOLD (a violet spray
  stencil) on its word, then pushed off the raft into the water (they float away downstream: a strong picture of "sold");
  DIVESTED 1989-1996 · NOKIA 20-F 2014; line 26 "Even the rubber boots." the last plank (RUBBER / FOOTWEAR) slides off.
- **2C** (27-28) SHARE OF ALL PHONES: 19% (1997) -> No. 1 (1998) -> ≈ 32% (2000), Nokia's own estimates (a line or ten-phone
  rows: 2 of 10 -> 3 of 10, the same PhoneRow as 1A); 1998 · WORLD LEADER IN MOBILE PHONES.
- **2D** (29) NET SALES 1997 €8.8B vs 2000 €30.4B in LOGS (ONE LOG = €1 BILLION: 8.8 vs 30.4 logs; "more than tripled").
- **2E** (30) FINLAND: Nokia's share of GDP 1% (1995) -> about 4% (2000), ETLA (`F.FIN_GDP_S`); optionally "almost a third
  of 2000's growth" on screen only (the voice line was cut).
- **2F** (31) "sold its past to pay for its future": the planks of 2B far downstream / a ledger line PAST -> FUTURE; the
  violet arrow out LEFT. (Callback for line 87 and the finale: "Twice.")

### III FOUR IN TEN (reach 3, lines 32-44; RIGHT) — BUILT (stage 2), INDIA FIRST: see chapters/ch03.py's docstring and
STATE.md "What chapter 3 contains" (refined: 3C's handsets are 25 crates; 3E shows the sales as five rows of 1A's logs)
- **3A** (32-35) THE NOKIA 1100 · LAUNCHED 2003 (text on screen only: the voice never says "1100", see STATE.md "lint"): a
  GENERIC candybar drawing (no copy of the real model: no Nokia keypad layout or screen) or a credited photo if one can be
  fetched (Commons CC BY-SA 4.0 lead in the research PHOTOS; give it CC BY-SA credit); Knowledge@Wharton's page
  (RECREATION, 23 Aug 2007) with "The Nokia 1100, the first made-for-India phone" highlighted on line 33; a torch (line 32:
  a small torch beam from the drawn phone); GUINNESS: BIGGEST-SELLING MOBILE PHONE · MORE THAN 250 MILLION UNITS (line 34);
  'THE PENNY' stencilled violet on line 35 (the channel's own name: let it land quietly).
- **3B** (36-37) SRIPERUMBUDUR, NEAR CHENNAI · PRODUCTION FROM 2 JAN 2006 · BUILT IN 23 WEEKS · NOKIA'S 10TH FACTORY (PTI,
  11 Mar 2006); a schematic of 23 week-blocks filling (a picture of the time). No photo (none free; never another factory
  as if it were Chennai).
- **3C** (38-39) INDIA · 58% OF THE MOBILE PHONE MARKET · KNOWLEDGE@WHARTON, AUG 2007 (ten phones, about six lit: 5.8 of 10)
  and CHENNAI: 25 MILLION+ HANDSETS (by Aug 2007). Warm, factual, no nostalgia overclaim.
- **3D** (40-41) 2007 · 437 MILLION PHONES · ≈ 1.2 MILLION A DAY; ≈ 50% OF SMARTPHONES (Nokia's estimate; never "one in two
  phones"); a share line 1997-2007 rising to 40% in Q4 2007 (Nokia's estimates; dashed at definition changes).
- **3E** (42-43) €7.58B FROM €37.7B OF SALES · ABOUT ONE EURO IN FIVE (1A's profit boom returns small, beside a sales boom
  377 logs? too many: show the margin as 1 of 5 coins/logs); MARKET VALUE ≈ €102 BILLION (end 2007) · CALCULATED FROM
  NOKIA'S ANNUAL REPORTS (`F.CALC_MV`).
- **3F** (44) 9 JAN 2007 · SAN FRANCISCO · APPLE ANNOUNCES THE IPHONE (`F.IPHONE_S`); **P02** (Steve Jobs talks about the
  iPhone, Tom Coates, CC BY 2.0; no date claimed on the photo); a GENERIC touchscreen slab drawing beside 1A's candybar
  (no copy of the iPhone's screen); the violet arrow out RIGHT.

### IV THE FALL (reach 4, lines 45-65; LEFT) — BUILT (stage 3): see chapters/ch04.py's docstring and STATE.md "What
chapter 4 contains" (refined: 4A has a conveyor at the true 2008 rate and a month strip; 4C draws river gauge staffs; 4F
shows six panels; the market-value comparison was left out; OPEN QUESTION A paid in 4E). The plan, kept for reference:
- **4A** (45-46) 2008 · 468 MILLION · ≈ 15 EVERY SECOND (the fact lands at once; a decorative pulse of 15 dots a second is
  allowed); PHONES SHIPPED A YEAR 2001-2012 (`F.UNITS_SERIES`) as stacks of logs on one scale (ONE LOG = 10 MILLION PHONES:
  14 ... 46.8 ... 33.6 logs), 2008 the tallest, the years after it drawn as they come; 22 OCT 2008 · FIRST ANDROID PHONE ON
  SALE IN THE US (T-Mobile, plain type).
- **4B** (47-49) THE MYTH CHECK: "NOKIA IGNORED TOUCH SCREENS" struck through (a violet line) -> TOO SIMPLE; NOKIA 7710 ·
  ANNOUNCED 2 NOV 2004 · TOUCH SCREEN + PEN (RCR Wireless); NOKIA 5800 · OCT 2008 · 'ONE AND A HALF YEARS LATE' (INSEAD).
- **4C** (50) SYMBIAN'S SHARE OF SMARTPHONES SOLD: 52% (2008) -> 38% (2010), Gartner (logs or a shrinking bar).
- **4D** (51-53) THE MEMO (RECREATION, `F.MEMO`, exact words, MEMO TEXT AS PUBLISHED BY ENGADGET · 8 FEB 2011): "The battle
  of devices has now become a war of ecosystems" and "We fell behind, we missed big trends, and we lost time." highlighted
  as read; **P03** Stephen Elop (2015, AS A MICROSOFT EXECUTIVE: label it so; no mark or number over the face).
- **4E** (54-58) THE STUDY (RECREATION, Vuori & Huy, ASQ 2016; 76 INTERVIEWS; INFORMANTS ANONYMOUS): its findings in plain
  type (SHARED FEAR · SHORT-TERM TARGETS · BAD NEWS DID NOT TRAVEL UP), the INSEAD sentence on a page, the keyboard-phones
  quote (with "..." for "goddamn": [We sold] the classic smartphones with old-fashioned keyboards in such ... huge numbers
  ... ), **OPEN QUESTION A ANSWERED** (1B's ring A returns: "NOT BLINDNESS, NOT COMPLACENCY, NOT WEAKER TECHNOLOGY: THE
  RESEARCHERS' ARGUMENT").
- **4F** (59-65) 11 FEB 2011 · WINDOWS PHONE; JOBS ≈ 4,000 (2011) · UP TO 10,000 (2012); SHARE OF ALL PHONES 39% -> 21%;
  SMARTPHONES 103.6M -> 35.1M; THE PHONE BUSINESS 2012: −€1.1 BILLION (1A's profit boom against it); SHARE PRICE −95%
  (€28.60 Q4 2007 HIGH -> €1.33 Q3 2012 LOW) and MARKET VALUE ≈ €102B (END 2007) vs ≈ €10.9B (END 2012) on one scale
  (`F.MV_2007_S`, `F.MV_2012_S`, `F.CALC_MV`; screen only); line 65 the arrow out LEFT.

### V THE SALE (reach 5, lines 66-76; RIGHT) — BUILT (stage 3): see chapters/ch05.py's docstring and STATE.md "What
chapter 5 contains" (refined: 5B = lines 67-69, 5C = line 70 with P04, 5D Chennai, 5E Microsoft's figures, 5F line 76).
The plan, kept for reference:
- **5A** (66) AUG 2013 · €1.7B · SIEMENS' HALF OF NOKIA SIEMENS NETWORKS (the networks raft is KEPT: a violet KEPT stencil).
- **5B** (67-70) 3 SEP 2013 · MICROSOFT: 1A's price booms return (37.9 + 16.5 logs, the same unit) €3.79B BUSINESS + €1.65B
  10-YEAR PATENT LICENCE = €5.44B; ≈ 32,000 PEOPLE; **P04** (a Nokia Lumia on a Microsoft desk, Matty Ring, CC BY 2.0);
  line 70: SOLD: THE PHONES · KEPT: NETWORKS, PATENTS (two planks; the phones plank floats away).
- **5C** (71-73) CLOSED 25 APR 2014 · CHENNAI NOT PART OF THE DEAL; PHONE PRODUCTION SUSPENDED FROM 1 NOV 2014 (after Microsoft
  ended its orders; assets frozen in a tax dispute; THOUSANDS OF PEOPLE: 6,600-7,000 by two counts) — plain, warm, no
  blame, no politics, no amounts.
- **5D** (74-75) MICROSOFT'S OWN FIGURES: ≈ 12,500 JOBS (JUL 2014) · $7.6 BILLION IMPAIRMENT + UP TO 7,800 JOBS (JUL 2015),
  attributed (MICROSOFT 8-K) and calm: no gloating.
- **5E-F** (76) "So what was left?": an almost empty raft with three things on it (NETWORKS · HERE · TECHNOLOGIES); the arrow
  out RIGHT.

### VI WHAT WAS LEFT (reach 6, lines 77-98; LEFT) — BUILT (stage 4): see chapters/ch06.py's docstring and STATE.md
"Done (stage 4)". Station types new to the film: a transistor's circuit symbol, a phone with a paper name tag, share
certificates, log ends hammered with timber marks (patents), a field of licence tags, masts whose arcs light, lesson planks
nailed down, a patch of water with sinking rafts (survivorship bias). Callbacks: 1F's network sketch and 5F's three planks
(6A), 1B's ring B (6C), 3E's 2007 phone-unit sales at ONE LOG = €1 BILLION (2D's unit) beside 2025 (6D), 2F's tally stick
cut twice, 1A's phone row and 4F's price bars (6E), 4D's memo page (6F).
- **6A** (77) 1F's NetSketch (same drawing, same scale) and 1 JUL 1991 · FIRST CALL ON GSM; 5F's three planks: NOKIA
  NETWORKS lit and KEPT sprayed on "kept".
- **6B** (78-80) 15 APR 2015 · ALCATEL-LUCENT · €15.6 BILLION · ALL-SHARE DEAL (certificates: ILLUSTRATION) · COMPLETED JAN
  2016; BELL LABS · the transistor's symbol · 1947 · 10 NOBEL PRIZES · NOKIA SAYS; FROM 2016 · a generic phone with a NOKIA
  name tag · HMD · NOKIA-BRANDED PHONES · UNDER LICENCE · EXCLUSIVE TO MAR 2026. (HERE's sale is not shown: no word for it.)
- **6C** (81-83) NOKIA TECHNOLOGIES: 26,000+ PATENT FAMILIES (26 marked log ends); 250+ LICENSEES (250 tags), APPLE pulled
  out; ring B: OPEN QUESTION B · ANSWERED, SETTLEMENT 14 JUN 2011 · ONE-TIME PAYMENT + ONGOING ROYALTIES · AMOUNTS NOT PUBLIC.
- **6D** (84-86) NET SALES · ONE LOG = €1 BILLION: 2007 the phone unit alone €37.7B vs 2025 all of Nokia €19.9B (NOT
  ADJUSTED FOR INFLATION); 4.4 BILLION+ MOBILE SUBSCRIPTIONS · NOKIA SAYS; 78 figures, 18.3 violet (18,300 IN INDIA, ≈ 1 IN
  4 · COMPUTED); NOKIA FACTORY · 2025: CHENNAI · BASE STATIONS · 15,500 m² · LARGEST SITE NOKIA OWNS (never the old plant).
- **6E** (87-94) THE SELL-OFFS (2F's tally stick, the second notch cut on "Twice": 2ND · 2013-2014 · THE PHONES); WHAT TO
  TAKE FROM IT: five lesson planks (stage 4's wordings, `F.LESSONS6`: no plank repeats 3 spoken words); line 94: 1A's
  phone row 4 IN 10 and 4F's bars €28.60 -> €1.33, −95%, PAST PRICES · NOT A FORECAST; FOR EDUCATION ONLY · NOT FINANCIAL
  ADVICE.
- **6F** (95-98) HINDSIGHT (the memo page's own sentence, highlighted); SURVIVORSHIP BIAS (24 small rafts, one kept:
  ILLUSTRATION); PAST RESULTS · NO PREDICTION / NOT A RECOMMENDATION; F.DISCLAIMER on two rows; the arrow out LEFT.

## The turns (scene.py owns them; 2.8 s pause after lines 21, 31, 44, 65, 76)

The payoff is stencilled onto U(n) at E + 0.30 (`PaintMark` + `Flash`), held E + 0.55 .. E + 1.10 at zoom 0.62-0.63; the
camera follows the bend DOWN 4,200 px to J(n+1) (at the same board column), holds L - 0.45 .. L - 0.10 at zoom 0.60-0.61,
the numeral re-painted violet at L - 0.30; the chapter's first key at L + 0.45 .. 0.55 on its station A (5,400 px away
along the reach). Payoffs: `F.PAYOFF` (stages refine 2-6 in their own facts blocks: re-assign `PAYOFF[n]`).

## The finale and the end screen (stage 4: chapters/finale.py) — BUILT

Line 98's 3.6 s gap: the turn onto U6 (x = -5400, y = 21,000; the payoff, stage 1's PAYOFF[6], stencilled at
`ctx.t_final` = E(98) + 0.1, held E + 0.55 .. E + 1.10) and the **lift-off** from E + 1.10 to L(99) − 0.45: one zoom about a
fixed point to the whole river at `ctx.Z_END`, centred at `ctx.END_AT` (the world 6-54 % across, 18-60 % down); every
station's small type fades from the lift-off + 0.25 s (`items.type_out`, Txt / Num / Tag / PaintMark t_out; the J numerals
stay). Line 99: 1A's two booms glow (`items.Halo`) and two small rows above the world name them with their years: 2007
PROFIT · €7.58B (violet, on "phone profit") and 2013 PRICE · €5.44B (on "whole price"), a thin violet leader to 1A. Line
100: a violet glint (`items.Glint`) runs down the whole river from the rapids (x 13,400) through the five bends and out at
the bottom left, from "But" to "here"; 3A's 'THE PENNY' glows and is sprayed again small (21.5 px caps) on the bank above
station 3A. From L(99) + 0.1 the closing rows (`F.CLOSE_ROWS`: 28 px and 24 px caps) at 6.2 % across, 65.5 % / 70 % down.
The right 40 % is the plain dark forest edge from `end_screen.start` (470.968 s): measured on the render (STATE.md).
Fade-out 0.6 s (scene.py).

## Photos (photos.json; graded natural)

| Id | File (assets/photos/) | Licence | Where |
|---|---|---|---|
| P01 | nokia_classic_phones.jpg (two old Nokia keypad phones in a hand; Abdulla Al Muhairi, Flickr) | CC BY 2.0 | 1B (built): OLD NOKIA PHONES · PHOTO: ABDULLA AL MUHAIRI · CC BY 2.0 |
| P02 | steve_jobs_iphone_keynote.jpg (Steve Jobs on stage talking about the iPhone; Tom Coates, Flickr) | CC BY 2.0 | planned 3F (line 44); no date claimed |
| P03 | stephen_elop.jpg (Stephen Elop, 2015, Microsoft EVP, with a Lumia 640 XL; pestoverde / Maurizio Pesce, Flickr; cropped to the subject) | CC BY 2.0 | 4D (built, lines 51-53): STEPHEN ELOP · NOKIA CEO FROM 21 SEP 2010 · PHOTO: 2015, AS A MICROSOFT EXECUTIVE |
| P04 | nokia_lumia_microsoft.jpg (a Nokia Lumia on a Microsoft-branded desk; Matty Ring, Flickr) | CC BY 2.0 | 5C (built, line 70): A NOKIA LUMIA ON A MICROSOFT DESK |

No new photos in stage 1: Openverse (429), the Commons API and upload.wikimedia.org (429) and Flickr's image host (403)
refused this machine on 29 Dec 2026. Research PHOTOS leads for later stages, if a host answers: Nokia 1100 (CC BY-SA 4.0,
Namlong618), Nokia N95 (CC BY 2.0, Luca Conti), Tammerfors rapids 1894 (PD), Nokia 1930s (PD-Finland50), Elop as Nokia CEO
2014 (CC BY 2.0). Never: logos as artwork, press photos, the Free Art License 3310, AI images of real people or events.
Recreations (photos.json): R0 the world, R1 the study page (1B), R2 the drawn phones / network / car-phone ideas, R3 the
plank tags and the river sketch (1C); later stages add theirs (R4 ...).
