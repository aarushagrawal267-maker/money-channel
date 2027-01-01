# L044_nirma: LAYOUT (the world, the geometry, the stations, the turns, the finale)

Read STATE.md first (the rules, the CARE list, the DATE RULE, the voice). This file is the design: stage 1 built chapter I;
chapters II-VI and the finale are PLANS (later stages refine them, keeping the geometry, the units, the accent and the rules).

## The world: THE SALT WORKS AT NOON

A Gujarat salt works and soda-ash yard seen from STRAIGHT ABOVE at hot noon. New for the channel: every earlier world was night,
dusk, charcoal, paper, concrete or a hall (checked against `films/*/STATE.md` and `pipeline/briefs/looks_used.txt` on 1 Jan 2027:
no salt pan, brine or soda-ash world before; Short 163 was a sunny Ahmedabad rooftop with cloth lines and coins: nothing of it is
echoed here: no rooftop, no cloth, no coins). It is the story's own ground: Nirma's soda ash works at Kalatalav came "with Soda
Ash and Industrial Salt (Salt Works)" (Nirma's timeline, 1997), and soda ash is made from salt and limestone.

- **Six pan rows** (one per chapter; rows go DOWN; odd rows run left -> right, even rows right -> left): long drained crystalliser
  pans of **white salt crust** (`salt_tex`: the crust cracked into a net of polygon plates, raised white ridges with a soft shade on
  their far side, faint beige mottling, crystal glints), a thin raked clay lip along both long sides.
- **Brine canals** between the rows (`_canal`): a raked clay bund, grey-green brine with wind ripples, another bund. The canal is the
  bottom of the frame at the station zoom, under the burned captions (the caption mask redraws it).
- **Footbridges** at each row's end: teak planks across the canal beside a **diesel brine pump** on a brick plinth with its pipe into
  the brine: the turn between two chapters crosses it.
- **Props** between the stations (`SaltWorksBoard._prop`): conical white salt heaps with short noon shadows, a wooden salt rake and a
  bamboo basket, a heap under a dull-green tarpaulin with rope, two plain steel drums (no label), a wheelbarrow of salt, woven bamboo
  baskets. No people, no vehicles, no signage.
- **`NoonLight`**: a faint warm wash and slow bands of heat shimmer drifting across the view (the world moves from frame 0). The
  spotlight dims the rest with a warm grey-brown (LOOK `dim` (112, 98, 84)), never black (a LIGHT look: `fade_out` 0, `Veil` not
  `Shade`).
- **J boards** (chapter titles): white enamel tin boards (a rolled dark edge, four bolts) at each row's START: the numeral painted
  grey (Biryani Black), turned ROSE by `NumeralLit` as the chapter starts; title and sub painted. **U boards** (payoffs): the same tin
  boards at each row's END; the chapter's payoff (`F.PAYOFF` / `F.PAYOFF_OVERRIDE`) is painted on line by line (`PayoffBoard`) as the
  chapter closes.
- **THE UNITS**: **1 POUCH = 1 KILO** (every price in the film is for one kilo; painted in 1A from frame 0: `F.A_UNIT`) and, from
  stage 2/3, **1 PAN = ₹100 CRORE OF SALES A YEAR** (`F.UNIT_PAN`, `F.PAN_CR`: a grid of small square pans filled white for soda ash,
  kraft for soaps and detergents ...; FY2025-26 standalone = 71 pans; say the unit on screen where it is first used, as 1A does).
  Prices are **teak troughs** lying on the salt, filled with white powder (`Trough`) on ONE linear axis per chart (the hook ₹0-14,
  real terms ₹0-700). Packs are **generic** (`Pack`: a plain clear plastic pouch, a plain white carton, a plain white pouch, a plain
  kraft bag) with a typed manila tag only: no livery (no yellow-blue-white), no logo, no girl, no swirl, no wheel device.
- **ONE accent: BRINE ROSE** (196, 38, 96): the key figure, the mark, the lit numeral, the painted question, underlines, the first
  quarter. Dark bitumen ink `INK` for type, `MUTE` for notes, `GHOST` for unlit labels; `ACC_LT` a rose fill; nothing else is
  coloured for meaning (white powder = the product / the price; teak = the containers).
- **Type**: Cambay Bold (`fig` / `head`: figures, headings; NO →), Jaldi (`cond` / `condb` / `label` / `labelm` / `hand`: notes,
  typed tags; has ₹ × →), Sahitya (`serif`: RECREATION cards; NO →), Biryani Black (`display`: board numerals, the painted question;
  NO × and NO →). See fonts/LICENSES.txt.
- People are never drawn as likenesses (chapter II's "many hands" may use simple generic figures, never a portrait).

## Geometry (world px; a 16:9 frame at zoom z shows 3840/z x 2160/z) — the same grid as L041-L043

- Row r = chapter r at y = (r - 1) x 3,000 (rows go DOWN). Odd chapters travel RIGHT (station A at x = 0), even chapters LEFT
  (station A at x = 27,000). Stations c = 0..5 at x = c x 5,400 (`ctx.st(ch, k)` in visiting order).
- A station's content box: x ± 1,830, y - 800 .. y + 780 (3,660 x 1,580). The salt floor runs y - 1,150 .. y + 960; the canal
  y + 960 .. y + 1,850 (under the captions). At the hold zoom **0.9105** (`ctx.frame`, centre 42 % down) the frame shows x ± 2,109,
  y - 996 .. y + 1,376; **nothing readable below y + 759** (the 74 % line), nothing within 7 % of the top (y - 830), 5 % of a side.
- Props at the half-way points (x = (c + 0.5) x 5,400, y - 60).
- End bays: J boards / U boards at x = -5,400 (left) and 32,400 (right), y = row y (the board is 3,600 x 1,500, centred 80 px up).
- The final composition (`ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`): the whole salt works 6-54 % across, above the captions.

## Sizes that read (1 world px = 0.455 px at 1080p at the hold zoom 0.9105; 20 px caps minimum)

Jaldi (caps 0.607) **>= 74** (notes use 74-80); Cambay (caps 0.688) >= 66 (headings 104, labels 80-96, figures 120-150);
Sahitya (caps 0.637) >= 70 (cards 76-84); Biryani (caps 0.758) >= 60. At a wider zoom scale up. `checks44.py` measures it.
TinPlate shrinks a row to fit its width: watch the SMALL flag (widen the plate or split the row). Packs' tags size to their text.

## The turns (scene.py owns them; chapters never add keys in the 2.8 s pause)

In the pause after chapter n: the payoff is painted onto U(n) from E(last) - 0.20, the camera glides to it (E + 0.55), holds to
E + 1.10 (the flash at E + 1.00), glides over the canal (the footbridge and the pump, zoom 0.46) to J(n+1) (L(next) - 0.45),
whose numeral turns rose at L(next) - 0.30; the chapter's first key is due at L(first) + 0.35 .. 0.55 on station A.

## The open loops (set up in 1C; four tin plates A-D, `ctx.loops`)

- **A** PRICE OR COST? -> answered in **II** (loop line 10: "The price was not the trick. The cost was.").
- **B** THE GIANT'S REPLY? -> answered in **III** (Wheel; costs rebuilt).
- **C** SODA ASH IN CALIFORNIA? -> answered in **IV-V** (own raw materials; Searles Valley, Dec 2007).
- **D** CHEAP: DID IT LAST? -> answered in **VI** (the limits; four observations).
Answer each with a NEW small tin plate (or a copy of 1C's) ticked in rose on the answering line; 1C's four may be ticked in the
finale's whole-world view.

## Chapter I · A PREMIUM-ONLY MARKET (BUILT, stage 1; lines 1-22; row 1, y 0, RIGHT)

| Station | x | Lines | What it shows |
|---|---|---|---|
| 1A | 0 | 1-5 | THE HOOK (frame 0 moving): ONE KILO · 1969 and 1 POUCH = 1 KILO · EVERY PRICE HERE IS FOR ONE KILO; two teak troughs on ONE linear axis ₹0-14 (830 px, base y + 330, axis x - 1,340, troughs at x - 950 and x + 250, 300 wide); "₹?" beside both from frame 0; a plain clear pouch (HOME-MADE) pours from before frame 0: ₹3 lands on "three" (NIRMA'S OWN SITE · OUTLOOK, 2017), the fill tops up to ₹3.50 on "half" (rose; OUTLOOK, 1997 · BUSINESS TODAY; the ₹3 tick stays); a plain white carton (BRANDED) pours the right trough to ₹13 on "thirteen" (CHEAPEST BRAND · 1969 · NIRMA'S SITE · OUTLOOK, 1997); line 4: the ₹13 column ruled into quarters, the first lit rose, a rose dash at ₹3.25 on the short trough: ≈ ¼ · ₹3–₹3.50 = 23–27% OF ₹13 · COMPUTED; line 5: CHEAP — AND STILL IN BUSINESS? painted in rose. The camera starts at zoom 0.93 on the troughs (x - 450) and pushes in, then widens to the whole station (0.9105) as the quarters come. `ctx.hook` holds the troughs. |
| 1B | 5,400 | 6-9 | THE SAME KILOS · AT 2025 PRICES: ONE linear axis ₹0-700; troughs at x - 1,100 (the 1969 pouch: ₹160 on "sixty", ₹186 on "eighty-six"), x - 250 (the 1969 carton: ≈ ₹690 on "adjusted"), x + 650 (a plain white pouch, NOV 2026: ₹93 on "ninety-three", rose; A MASS-MARKET KILO · WHEEL 1 KG MRP · AS REPORTED 10 NOV 2026); line 8: two dashed copies of the ₹93 column stack up along the ₹186 column (they match): ≈ 2× · REAL TERMS · COMPUTED; the tin plate: PRICES × 53.3 SINCE 1969 · WORLD BANK CPI, INDIA · 1969 → 2025 · COMPUTED (on "adjusted"), ₹186 ÷ ₹93 = 2.0 · ₹160 ÷ ₹93 = 1.7 (on "twice"), NOT THE SAME PRODUCT · OR PACK · CPI TO 2025 (on "different"). |
| 1C | 10,800 | 10-14 | FOUR OPEN QUESTIONS: four tin plates A-D (pale until their lines, a rose letter each); line 14: NEXT: THE MARKET, 1959 – 1969 + arrow. The frame-fixed FOR EDUCATION ONLY · NOT FINANCIAL ADVICE starts at L(14). |
| 1D | 16,200 | 15-17 | THE MARKET BEFORE 1969: a painted year line 1959-1969 (ticks a year, labels 1959 / 1964 / 1969); 1959 marked rose on "fifty-nine" (SURF LAUNCHED · HUL CHRONOLOGY); a rose band along the decade and PREMIUM BRANDS ONLY on "premium"; Nirma's own words on a RECREATION card (R1) marked on "premium" and "multinationals"; a plain white carton (PREMIUM), generic. |
| 1E | 21,600 | 18-20 | THE FIRST STANDARD · 1968: the BIS foreword on a RECREATION card (R2), marked on "spray"; a GENERIC spray tower painted on a tin sheet draws itself on "spray" (line 19): HOT SLURRY IN, HOT AIR, POWDER OUT; SPRAY TOWER · GENERIC DIAGRAM; LARGE-SCALE PLANTS on "plants"; the tin plate SOAP PRICES · CONTROLLED INFORMALLY / 1968 – 1974 / HUL CHRONOLOGY lit on "sixty-eight" ("?" before). |
| 1F | 27,000 | 21-22 | A SEGMENT LEFT OUT: the Darden case abstract on a RECREATION card (R3; the second run of the sentence, with an ellipsis), marked on "ignored"; a GENERIC steel mixing pan: the paddle turns and the powder heaps on "mixing" (line 22), a stack of empty plain pouches; 1969 · AHMEDABAD · A MIXING PAN · GENERIC; NEXT: II · CHEAP BY DESIGN + arrow; the station sinks back (Veil 0.30) at E(22) + 0.1. |

## Chapters II-VI and the finale (PLANS)

**II · CHEAP BY DESIGN** (lines 23-34; row 2, y 3,000, LEFT: 2A at x 27,000 ... 2F at 0). Answers loop A. 2A (23-25): a plain
file tag (no emblem) KARSANBHAI PATEL · CHEMISTRY GRADUATE · GUJARAT GOVT, MINING AND GEOLOGY (no likeness, no age); a bicycle path
painted across the salt and 15-20 plain pouches dropping into a carrier basket one by one (AS BUSINESS TODAY TELLS IT); MONEY BACK
slips (THE BETTER INDIA, 4 FEB 2019). 2B (26-27): Nirma's words (RECREATION: "indigenous process, packaging and low-profiled
marketing") and Prahalad & Hart's (RECREATION, 10 Jan 2002) side by side: the "cheaper because" sources, attributed. 2C (28-29):
THE PACK: 1A's plain pouch beside the carton, OUTLOOK, 18 OCT 1997 ("plastic pouches"); THE SELLING: a tin plate JINGLE · FIRST
AIRED LATE 1970s · AN AD AGENCY (POORNIMA ADVERTISING, AFAQS 15 DEC 2025; the title phrase only, as a dated fact: no lyric, no ad,
no melody). 2D (30-32): THE PROCESS and THE RULES, side by side: 1E's spray tower beside a dry-mix pan with IS 4955 · A DRY-MIXED
GRADE ADDED 1978 · BIS; the 1981 case as a RECREATION citation card (NIRMA CHEMICAL WORKS & ORS. v. UNION OF INDIA · GUJARAT HIGH
COURT · 1981 E.L.T. 617 · "no process ... ordinarily carried on with the aid of power" (the exemption's words, via the Supreme Court,
17 Sep 1991)) · A COURT-UPHELD EXEMPTION (never "evasion"; no duty figure). 2E (33): MANY HANDS: simple generic figures mixing and
packing, a shop counter with plain pouches; NIRMA PRIVATE LIMITED · INCORPORATED 25 FEB 1980 · TRIKAMPURA (screen only: the voice
skips it for the chronology). 2F (34): a tick on loop A; NEXT: III.

**III · THE GIANT'S ANSWER** (35-47; row 3, y 6,000, RIGHT). Answers loop B. 3A (35-36): the INSEAD abstract (RECREATION, 18 Dec
2002: "overtakes the long-time market leader") and Prahalad & Hart ("initially dismissed"). 3B (37-38): PROJECT STING · DARDEN CASE
SERIES, 2004 (the name only; the acronym's expansion is SECOND: never); WHEEL · LAUNCHED "IN THE 1980s" · HUL (no year; a plain
white pouch with the typed word WHEEL on its tag, no pack design). 3C (39-42): the giant rebuilds its costs: a river-wash diagram
(LESS OIL TO WATER · FOR RIVERS AND PUBLIC WATER), one big plant splitting into many small ones along the pans (decentralised), a
stack of cost blocks re-stacked lower (no invented figures: labelled, not measured); COSTS REBUILT. 3D (43-45): the scoreboard as
TWO dated cards, never a line: 40% · DETERGENTS AND WASHING POWDER · OUTLOOK, 18 OCT 1997 and 38% EACH · NIRMA AND HLL · c.2001 ·
PRAHALAD & HART (CITING INDIAINFOLINE); DIFFERENT MEASURES. 3E (46): HUL'S CLAIM · OVER 167 MILLION HOUSEHOLDS · UNDATED PAGE, READ 31
DEC 2026 (and, if wanted, HUL · FY2025-26 · 30 APR 2026 ₹63,763 crore vs Nirma consolidated ₹12,005 crore as pans: WHOLE COMPANIES,
NOT JUST DETERGENTS; screen only). 3F (47): a tick on loop B; NEXT: IV.

**IV · MAKING THE INGREDIENTS** (BUILT, stage 3; lines 48-60; row 4, y 9,000, LEFT: 4A at x 27,000 ... 4F at 0). Answers loop C
(part 1). 4A (48-50): a year rail by the bund (1987 ... 1997, a tick a year; names above, years below): plain white cartons CAKE
(1987) and SOAP (1990) drop on their words; LISTED · BSE · 4 APR 1994 stamped on "listed" (a DATE only); TWO PANELS · TWO UNITS ·
NOT ONE SCALE, pale from arrival: 15–20 PACKETS EACH DAY · 1969 · AS TOLD BY BUSINESS TODAY (20 small pouches) and OVER 7 LAKH
TONNES EACH YEAR · DETERGENT SOLD · 1997 · OUTLOOK, 18 OCT 1997 (a heap grows); a dashed rose line from 1997 up to it. 4B
(51-52): his only quote on a RECREATION card that flips over on "had"; BACKWARD INTEGRATION / = OWNING THE INPUTS; a plain pouch,
two pale heaps, rose arrows drawn BACKWARD. 4C (53-54): LAB (a plain drum) + SODA ASH (a heap) -> POWDER (a plain pouch), BOTH GO
INTO ITS SOAPS + DETERGENTS · NIRMA LTD · ANNUAL REPORT, 28 MAY 2026; a Gujarat inset (Natural Earth coastline only; places
approximate): ALINDRA · LAB PLANT · 1997 · BUILT IN 18 MONTHS; PLANT BUILDERS · GENERIC FIGURES. 4D (55-57, the chapter's revealing
move: pushed in, then a pull-back): this world's own pans flood and crystallise (KALATALAV · SODA ASH + SALT WORKS · 1997 · THESE
PANS: A GENERIC DRAWING); SALT + LIMESTONE → SODA ASH · THE GUJARAT ROUTE · GENERIC DIAGRAM (heaps and arrows); PORBANDAR · 2005 ·
SAURASHTRA CHEMICALS (a plate set down). 4E (58-59): Nirma's words (RECREATION: "... including its competitors."); CAPTIVE USE <-
SODA ASH -> OTHER MAKERS; 4,000 TONNES · EACH DAY · SODA ASH · THE COMPANY SAYS · NIRMA.CO.IN · READ 31 DEC 2026 (LAB 75,000 t/yr
left out: SECOND). 4F (60): the inset again, three plants lit, a route leaving the coast (ABROAD?); plate C: HALF AN ANSWER: ITS
OWN INPUTS; NEXT: V.

**V · TWO COUNTRIES AND CEMENT** (BUILT, stage 3; lines 61-75; row 5, y 12,000, RIGHT). Answers loop C; the payoff. 5A (61-62): a
route map (Natural Earth land only; ROUTE SCHEMATIC) from GUJARAT to TRONA, CALIFORNIA (SODA ASH, NATURAL · NOT FROM SALT +
LIMESTONE); Nirma's 2007 timeline entry on a RECREATION card (it carries the company's name: rule 5); 27 DEC 2007 · 3 PLANTS ·
ARGUS · TRONA · WESTEND · 30-MILE RAILWAY; TERMS NOT DISCLOSED (stamp); P01, the Searles Valley Minerals facility (Mds08011, CC BY
4.0) with its credit tag. 5B (63): the listing file; DELISTED · 28 MAR 2012 (stamp); PRIVATE AGAIN. 5C (64-67): separate labelled
cement panels, pale from arrival: NIMBOL · 2014 · 2.3 MMTPA (2.3 kraft bags; 1 BAG = 1 MMTPA), LAFARGE INDIA · 2016 · ≈ 11 MMTPA (11
bags), NOW: NUVOCO VISTAS · RENAMED 2017 · OWNER: NIYOGI ENTERPRISE · THE FOUNDER'S COMPANY + LISTED · 23 AUG 2021 (stamp); EV ≈
$1.4 BN -> ≈ ₹9,400 CRORE · $1.4 BN × ₹67.2 PER $ · COMPUTED · 2016 AVERAGE RATE. 5D (68-69): PHARMA INGREDIENTS · ALIVUS ·
74.87% (a stake ring) · HELD SINCE 6 MAR 2024; generic drums; the third cement panel 27 MMTPA · NUVOCO · FY2025-26 (REPORTED 12
OCT 2026) with 27 bags (the panel moved from 5C to 5D: the camera cannot return to 5C between lines 68 and 69). 5E (70-74, the
chapter's revealing move: pushed in on the report, pull-back to the pans): the annual report file; ₹12,005 CRORE · CONSOLIDATED;
₹7,091 CRORE · STANDALONE = 71 pans (1 PAN = ₹100 CRORE OF SALES A YEAR), filled column by column, true to scale; legend with
COMPUTED shares; the soda ash heap outgrows the powder heap; THE INGREDIENT OUTSELLS THE POWDER. 5F (75): answer C: OWNING ITS RAW
MATERIALS (tick); plate D lights; NEXT: VI.

**VI · WHAT CHEAP COSTS** (BUILT, stage 4; lines 76-91; row 6, y 15,000, LEFT: 6A at x 27,000 ... 6F at 0). Answers loop D;
honest limits in a factual tone (no "fall", "failure", "scandal"). Station types vary (cards + pouches, pans + plates, pans + a
card, a diagram, a file + a card, tin plates). 6A (76-78) THE GIANT CAUGHT UP · c.2001: III's two dated share cards set down again
(40% · 1997 · OUTLOOK; 38% EACH · c.2001 · PRAHALAD & HART; "?" until "giant" / "caught"), a rose ≠, DIFFERENT MEASURES / TWO
SNAPSHOTS, NOT A LINE; the Board's Report on a RECREATION card (R12, 28 May 2026: "... exposes it to competition from unorganized
players."); seven small plain unbranded pouches drop into dashed spots on "unorganised" (UNORGANISED PLAYERS · GENERIC PACKS · NO
BRAND); EVEN CHEAPER RIVALS stencilled on "rivals". 6B (79-80) THE US BILL · IN PANS: 1 PAN = ₹100 CRORE / HERE A PAN HOLDS A
CHARGE, NOT SALES; 5.33 of six pans fill rose and are struck on "thirty-three": ₹533 CR WRITTEN DOWN · FY2025-26 · 5.33 PANS · ON
THE US HOLDING · STANDALONE · ANNUAL REPORT, 28 MAY 2026; V's photo P01 again with its credit (which US business), SEARLES VALLEY
MINERALS · US SUBSIDIARY; line 80: two separate plates, never one axis: TURNOVER ₹2,371 CR and LOSS ₹211 CR (AFTER TAX ·
FY2025-26 · AOC-1). 6C (81-83) JUL-SEP 2026 · THE REASONS GIVEN: nine pans, the FY26 5.33 pale and struck, 3.46 more fill rose on
"forty-six": + ₹346 CR SET ASIDE · JUL-SEP 2026 · PROVIDED AGAINST A LOAN GUARANTEE · RESULTS OF 5 NOV 2026; ≈ ₹879 CR IN TWO
PERIODS · ₹533 + ₹346 CR · COMPUTED on "guarantee" (the 8.79 pans rimmed rose); the company's reasons on a RECREATION card (R13, its
words), marked on "earthquake", "COVID", "California's", "trade"; DATED · RESULTS OF 5 NOV 2026 stamped on "November". 6D (84)
OTHER COSTS · PHOSPHATES IN WATER: a GENERIC drain-and-pond diagram (a plain pouch tips powder into a drain, grey water into a pond;
foam and algal patches spread on "lakes"; NO particular lake): PHOSPHATE 'BUILDERS', FOAM · ALGAL BLOOM; IISc · ENVIS REPORT 108 ·
MARCH 2017 · T.V. RAMACHANDRA AND COLLEAGUES · THE REPORT: RESTRICT PHOSPHATE-BASED DETERGENTS; a rose stamp GENERAL · NOT ABOUT
NIRMA'S FORMULA. 6E (85-86) 2026 · A SCHEME, THEN NOT: a plain file NIRMA LTD · SCHEME OF DEMERGER / ALL OPERATING BUSINESSES /
PROPOSED 15 APR 2026 / WITHDRAWN 25 AUG 2026 (each landing on its "twenty-six"); WITHDRAWN stamped on "withdrew"; R14 ("... in view of
the change in business priorities") marked on "priorities". 6F (87-91) WHAT IT SHOWS · OBSERVATIONS: NOT ADVICE stencilled on
"advice"; four tin plates, two by two, lit one per line (1 LOW PRICE, LOW COST: / PROCESS · PACK · ROUTE; 2 PRICES CAN BE COPIED; /
OWNING THE RAW MATERIALS; 3 INTEGRATION: A SHIELD / AT HOME, A RISK ABROAD; 4 A SOURCE AND A DATE / ₹3 OR ₹3.50 · BY SOURCE); QUESTION
D · ANSWERED: a NEW small plate D · CHEAP: DID IT LAST? · NOT SIMPLY (rose tick) · CHEAPER RIVALS · A US WRITE-DOWN; FOR EDUCATION
ONLY · NOT FINANCIAL ADVICE painted in the world; NEXT: THE KILOS, AGAIN and the arrow out LEFT. The board's legend card (over U6 and
the left of 6F) is left out.

**FINALE** (BUILT, stage 4; 92-94, the last 16 s = the end screen): U6's payoff (override: CLOSED · VI · WHAT CHEAP COSTS / CHEAPER
RIVALS · A US WRITE-DOWN · A WITHDRAWN DEMERGER / ANSWER D: NOT SIMPLY) painted off frame from E(91) - 1.6, read about a second as
the camera lands; then ONE lift-off (1.2 s, log zoom about a fixed point) to the end framing: the WHOLE salt works small at the
bottom left (x 100-500 px, y 620-795 px at 1080p), a white enamel tin sheet above it (x 96-1,036, y 66-614) in three parts: 1A's
two troughs BIG on 1A's own axis (₹0-14, nominal 1969 rupees): ₹3 (NIRMA'S SITE · OUTLOOK, 2017) and ₹3.50 (OUTLOOK, 1997 ·
BUSINESS TODAY) BY SOURCE on "first", ₹13 (CHEAPEST BRAND · 1969) on "kilo"; on its OWN plate (never on the 1969 axis) a plain white
pouch and ₹93 on "ninety-three": WHEEL 1 KG MRP · AS REPORTED 10 NOV 2026 · 2026 RUPEES · NOT ADJUSTED · NOT THE SAME PRODUCT OR
PACK · 1969'S KILO ≈ 2× THIS / IN REAL TERMS · COMPUTED (two rows: the subject and direction on screen); the powder heap grows on "powder's" (> SOAPS + DETERGENTS ₹1,846 CR), the soda ash heap
grows past it on "outsold" (SODA ASH ₹2,520 CR; areas to scale) · STANDALONE · FY2025-26 · ANNUAL REPORT, 28 MAY 2026. Key figures
56 px caps, labels 20+ px caps (asserted); the closing rows right of the works from E(92) + 0.2: FOR EDUCATION ONLY / NOT FINANCIAL
ADVICE / EVERY FIGURE / DATED AND SOURCED (24 / 22 px caps, 63-72 % of the height). Everything left of 54 % (asserted); the right
40 % is the plain dry earth for the whole end screen. A slow 0.6 % push-in to the end.
