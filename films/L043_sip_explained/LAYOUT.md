# L043_sip_explained: LAYOUT (the world, the geometry, the stations, the turns, the finale)

Read STATE.md first (the rules, the CARE list, the DATE RULE, the voice). This file is the design: stage 1 built chapter I;
chapters II-VI and the finale are PLANS (later stages refine them, keeping the geometry, the unit, the accent and the rules).

## The world: THE GODOWN AT DUSK

A wholesale grain godown's floor seen from STRAIGHT ABOVE at dusk (new for the channel: no long film or Short used a godown,
mandi, grain or sack world; checked against `films/*/STATE.md` and `pipeline/briefs/looks_used.txt` on 1 Jan 2027).

- **Six aisles** of dark Deccan **basalt flagstones** (600 x 450 px flags in two offset courses, each its own tone, pale
  vesicle specks, spilled wheat dust), one aisle per chapter; a dressed-stone kerb along both long sides.
- **Stack bays** between the aisles: plain **jute sacks** (no brand, no stencil, no logo) piled on timber **dunnage**; the bay is
  the bottom of the frame at the station zoom, under the burned captions (the caption mask redraws it).
- **Cross-aisles** at each row's end (a gap in the stacks) with an iron **platform weighing scale** (chequered deck, beam, poise):
  the turn between two chapters crosses it.
- **Hurricane lanterns** hang low at each station's top corners; `DuskLight` cools the whole view and lays a warm lamp pool over
  every station and board.
- **Props** between the stations (`GodownBoard._prop`): an open sack with wheat and a scoop, iron scale weights and a broom, a
  folded tarpaulin with twine, a steel trunk (no name), a wooden grain measure, two loose sacks.
- **J boards** (chapter titles): teak-framed slate boards at each row's START (the numeral chalked dim, lit vermilion by
  `NumeralLit` as the chapter starts; title and sub in chalk). **U boards** (payoffs): tally slates at each row's END; the
  chapter's payoff (`F.PAYOFF` / `F.PAYOFF_OVERRIDE`) is chalked on line by line (`PayoffSlate`) as the chapter closes.
- **THE UNIT: 1 SACK = ONE MONTH'S ₹10,000** (one instalment; stencilled on screen in 1C, `F.UNIT`) and **the grain in it = the
  units it buys** (`F.UNIT_SUB`): more grain on a cheap day, less on a dear day. **Money PUT IN is jute** (sacking, one band a
  year in a bin); **the GAIN is wheat gold**. Amounts of one kind are compared on ONE linear ₹ scale (bins from 0).
- **ONE accent: VERMILION** (238, 84, 48), red chalk / stencil red: the key figure, the mark, the snapped chalk line (the ₹12
  lakh line), the lit numeral, underlines, ticks. Chalk white `FINK` for type, `FMUTE` for notes, `GHOST` for unlit labels;
  `GRAIN` gold for XIRR / growth notes; nothing else is coloured for meaning.
- **Type**: Kadwa Bold (`fig` / `head`: figures, headings, stencils), Yantramanav (`cond` / `condm` / `condb`: labels, notes),
  Vesper Libre (`serif`: RECREATION cards), Dekko (`hand`: chalked prices on small slates). See fonts/LICENSES.txt.
- People are never drawn (the trust is shown by objects: a padlock, a register, a strongbox, tokens).

## Geometry (world px; a 16:9 frame at zoom z shows 3840/z x 2160/z)

- Row (aisle) r = chapter r at y = (r - 1) x 3,000 (rows go DOWN). Odd chapters travel RIGHT (station A at x = 0), even chapters
  LEFT (station A at x = 27,000). Stations c = 0..5 at x = c x 5,400 (`ctx.st(ch, k)` in visiting order).
- A station's content box: x ± 1,830, y - 800 .. y + 780 (3,660 x 1,580). The aisle floor runs y - 1,150 .. y + 960; the stack bay
  y + 960 .. y + 1,850 (under the captions). At the hold zoom **0.9105** (`ctx.frame`, centre 42 % down) the frame shows x ± 2,109,
  y - 996 .. y + 1,376; **nothing readable below y + 759** (the 74 % line), nothing within 7 % of the top (y - 830), 5 % of a side.
- Props at the half-way points (x = (c + 0.5) x 5,400, y - 60). Lanterns at (x ± 1,960, y - 990) of every station.
- End bays: J boards / U boards at x = -5,400 (left) and 32,400 (right), y = row y (the slate is 3,600 x 1,500, centred 80 px up).
- The final composition (`ctx.Z_END`, `ctx.CAM_END`, `ctx.END_AT`): the whole godown 6-54 % across, above the captions.

## Sizes that read (1 world px = 0.455 px at 1080p at the hold zoom 0.9105; 20 px caps minimum)

Yantramanav (caps 0.625) **>= 72**; Kadwa (caps 0.705) >= 64 (headings 104, labels 80, figures 110-190); Vesper Libre (caps
0.676) >= 66 (cards use 76); Dekko (caps 0.556) >= 80. At a wider zoom scale up. `checks43.py` measures it.

## The turns (scene.py owns them; chapters never add keys in the 2.8 s pause)

In the pause after chapter n: the payoff is chalked onto U(n) from E(last) - 0.20, the camera glides to it (E + 0.55), holds to
E + 1.10 (the flash at E + 1.00), glides over the cross-aisle with the weighing scale (zoom 0.46) to J(n+1) (L(next) - 0.45),
whose numeral lights vermilion at L(next) - 0.30; the chapter's first key is due at L(first) + 0.35 .. 0.55 on station A.

## The open loops (set up in 1B; three clerk's slates A, B, C, `ctx.loops`)

- **A** THE LATER START: A MISTAKE? -> answered in **IV** (4D/4F: no, the last month did it; the dates decided).
- **B** AVERAGING: WHAT IT REALLY DOES -> answered in **II** (2C: it sets what a unit costs, not the result).
- **C** A COST THAT COMPOUNDS -> answered in **V** (5C: one point over 20 years ≈ ₹9.3-9.7 lakh).
Answer each with a NEW small slate (or a copy of 1B's) ticked in vermilion on the answering line; 1B's three may be ticked in
the finale's whole-world view.

## Chapter I · THE MACHINE (BUILT, stage 1; lines 1-24; row 1, y 0, RIGHT)

| Station | x | Lines | What it shows |
|---|---|---|---|
| 1A | 0 | 1-7 | THE HOOK (frame 0 moving): two grain bins on one linear scale (₹0-45 lakh, `PPU` 24 px per lakh, base y + 480; bins at x - 1,250 and x - 600, 380 wide), OCT 2000 – SEP 2010 / APR 2010 – MAR 2020; jute rises in both from before frame 0 to ₹12 lakh as line 1 ends; wheat surges to ₹40.8 LAKH on "forty" and ₹15.2 LAKH on "fifteen" (XIRR 23.2% / 4.6% A YEAR lit with them); the red chalk line snaps across at ₹12 LAKH PUT IN, BOTH on "twelve"; 2.7 dashed copies of the short bin along the tall one on "three" (2.7×, COMPUTED); the slate (frame 0): PAST · 10 YEARS · INDEX, NOT A FUND / NIFTY 50 TRI · NSE INDICES · TO 31 DEC 2026 / BEFORE COSTS AND TAX · COMPUTED / the conventions (two lines), underlined on "past" and "fees"; HOW DOES SIP WORK? stencilled on "S-I-P". `ctx.hook` holds the bins. |
| 1B | 5,400 | 8-11 | THREE OPEN QUESTIONS: three slates A / B / C lit on their lines (`ctx.loops`); NEXT: THE MACHINE + arrow. |
| 1C | 10,800 | 12-13 | WHAT AN SIP IS: AMFI's definition (RECREATION card, real words, "fixed amount" / "once a month" marked); twelve monthly sacks JAN-DEC drop into chalked slots on "once"; THE UNIT stencilled (1 SACK = ONE MONTH'S ₹10,000 · THE GRAIN IN IT = THE UNITS IT BUYS); MINIMUM ₹500 A MONTH · ₹250 UNDER CHHOTI SIP. |
| 1D | 16,200 | 14-17 | NAV · THE PRICE OF ONE UNIT: the formula slate (NAV = / NET ASSETS / ÷ UNITS OUTSTANDING / worked out daily, reg. 43); the clock at 3:00 with the cut-off sector (MONEY IN BY 3:00 PM / CLOSING NAV OF THE DAY / equity schemes, the master circular of 20 Mar 2026); SAME ₹10,000 sacks: a big heap on a CHEAP DAY (MORE UNITS), a small one on a DEAR DAY (FEWER UNITS), no figures. |
| 1E | 21,600 | 18-21 | THE TRUST: SEBI (MUTUAL FUNDS) REGULATIONS, 2026 · IN FORCE 1 APR 2026; the sealed godown (sacks inside); the trustee's padlock (TRUSTEE COMPANY · HOLDS IT IN TRUST), unit-holder tokens (UNIT HOLDERS · OWN THE UNITS), the register (AMC · MANAGES THE SCHEME · REG. 12), the strongbox and key (CUSTODIAN · SAFEKEEPING OF ASSETS · REG. 13). |
| 1F | 27,000 | 22-24 | SIP MONEY, EVERY NOVEMBER: eleven jute bars 2016-2026 on one scale; ₹31,965 CRORE on "thirty-one" (AMFI · NOVEMBER 2026 · RELEASED 10 DEC 2026; 8.2× IN TEN YEARS · COMPUTED); 9.99 CRORE ACCOUNTS ("nine"); ≈ ₹3,200 PER ACCOUNT ("three"; A MONTH · COMPUTED · ACCOUNTS, NOT PEOPLE); NEXT: II · AVERAGING, HONESTLY + arrow; the station sinks back (Veil 0.30). |

## Chapters II-VI and the finale (PLANS)

**II · AVERAGING, HONESTLY** (lines 25-40; row 2, y 3,000, LEFT: 2A at x 27,000 ... 2F at 0). BUILT in stage 2 (as built: STATE.md
"What chapter 2 contains"; 2E = lines 36-37, 2F = FINRA + the salary flip side + NEXT, lines 38-40). The plan was: ILLUSTRATION (made-up prices)
until 2D. 2A (25-29): five SAME ₹10,000 sacks poured at five chalked price slates (₹10, 12, 15, 20, 25) into five heaps sized
true to their units (1,000 / 833 / 667 / 500 / 400), counts landing on their words; 3,400 UNITS for ₹50,000; two lines on one ₹
axis: AVERAGE COST ₹14.71 vs AVERAGE PRICE ₹16.40 (COMPUTED). Rule 5: never type RUPEE-COST AVERAGING while line 29 says
"rupee cost averaging". 2B (30-32): the same prices reversed (₹25 -> ₹10): the same heaps in reverse; same 3,400, same ₹14.71;
worth ₹34,000 vs ₹50,000 put in (a bin whose wheat ends BELOW the red chalk line). 2C (33): the two bins side by side (₹85,000 /
₹34,000, the red line at ₹50,000): averaging sets the cost, the day of valuing sets the result (ANSWER B). 2D (34-35): the REAL
path: 24 monthly heaps Jan 2008 - Dec 2009 from `UNITS_2008` (1,000 units at the rescaled ₹10.00 on 1 Jan 2008; about 2,270 at
₹4.41 on 1 Dec 2008, "eleven months later"); INDEX LEVEL RESCALED TO ₹10 ON 1 JAN 2008 · MECHANICS, NOT A FUND NAV; PAST +
SRC_TRI. 2E (36-39): lump sum vs SIP: 319 twelve-month windows as 319 ticks, 223 lump-sum ahead (≈ 7 IN 10, COMPUTED, PAST
INDEX, WAITING CASH EARNING NOTHING; 195 / ≈ 61% if it earned 6%); FINRA's words on a RECREATION card (19 May 2026), the
salary flip side lit on line 39. 2F (40): NEXT: III.

**III · THE MATHS OF TIME** (41-53; row 3, y 6,000, RIGHT). BUILT in stage 2 (as built: STATE.md "What chapter 3 contains"). The
plan was: Every frame: `F.ILLUS`. 3A (41-42): AMFI's formula chalked (FV =
P × ((1 + i)^n - 1) / i × (1 + i), i = rate / 12, payments at the start of each month); a 10-year bin: ₹12 lakh jute + wheat to
₹20.7 lakh. 3B (43-45): 10 / 20 / 30-year bins on ONE scale: the 30-year bin (₹2.28 crore) runs off the top and the camera pans
up it (TRUE_SCALE); 3× THE YEARS, 11× THE MONEY; a bracket: the last ten years add more than the first twenty. 3C (46-48):
start at 30 / 35 / 40, all stop at 60: ₹2.28 crore / ₹1.34 crore / ₹76.6 lakh; catching up from 40 ≈ ₹29,768 a month ("nearly
₹30,000"). 3D (49-50): a 5% step-up: yearly sacks that grow 5% a row; ₹39.7 lakh put in -> ₹1.08 crore vs the flat ₹76.6 lakh.
3E (51-52): 8% and 12% as faint ghost marks only (never a hero number for 12%'s ₹99.9 lakh: too close to 177's headline); AMFI's
disclaimer on a RECREATION card. 3F (53): NEXT: IV.

**IV · REAL HISTORY** (54-66; row 4, y 9,000, LEFT). BUILT in stage 3 (as built: STATE.md "What chapter 4 contains"; P01 not
placed; the revealing move is 4C's glide into 2009). The plan was: Every real-window frame: `F.PAST` + `F.SRC_TRI`. 4A (54-56): all 211
ten-year windows as a histogram of small grain tokens in 1-point bins (`HIST10`, 4% .. 23%, true scale), NONE LOST, the median
13.5% marked, the 5 under 8% lit vermilion (4 of them end Mar-Jun 2020). 4B (57): the best (Oct 2000 - Sep 2010, 23.2%) lit;
its monthly index path (`TRI_FIRST` / `TRI_LAST` only: no invented points; a labelled gap if a value is missing). 4C (58-59):
the 2008 ride (`S2008_PATH`: value vs money put in, 24 month-ends): ₹1 lakh -> about ₹62,000 after ten instalments (the index
-59.5% peak to low), +31% after two years, 12.7% a year over ten. 4D (60-63): the worst (Apr 2010 - Mar 2020, 4.6%): its path
ending in the crash (14 Jan -> 23 Mar 2020, -38%); 4.6% vs CPI ≈ 5.9% a year (SRC_CPI, COMPUTED): the last month did it
(ANSWER A). 4E (64): twelve more instalments -> ₹27.8 lakh for ₹13.2 lakh (12.9%). 4F (65-66): five-year windows: one lost
(Apr 2015 - Mar 2020, -2.8% a year); NEXT: V.

**V · COSTS AND TAX** (67-77; row 5, y 12,000, RIGHT). BUILT in stage 3 (as built: STATE.md "What chapter 5 contains"; the
revealing move is 5C's push-in onto the real path; 5E is the staircase sawn down). The plan was: 5A (67-69): the BER staircase, 2026 slabs beside the 2018 ones
(`BER_EQUITY_2026`, `TER_EQUITY_2018`), labelled MAXIMUMS; brokerage (up to 0.06% of trade value), transaction costs and levies
ON TOP; exit load at most 3% of NAV; `F.SRC_REGS`. 5B (70-71): direct vs regular, SEBI's FY 2021-22 table (8 fund-size bands,
`DIRECT_VS_REGULAR_FY22`), ≈ 0.9-1.1 POINTS; `F.SRC_DVR`; no judgement of distributors. 5C (72-73): the one-point gap: 10% vs 9%
over 20 years (₹76.6 vs ₹67.3 lakh, ILLUS) and the real path minus 1% vs 2% a year (₹78.3 vs ₹68.6 lakh: ₹9.7 LAKH; untouched
₹89.5 lakh; JAN 2007 - DEC 2026, PAST) (ANSWER C). 5D (74-75): the tax slate (`F.SRC_TAX`; equity-oriented funds; 20% up to 12
months; 12.5% above ₹1.25 lakh a year; optional ILLUSTRATION ₹3 lakh gain -> ₹21,875 before surcharge and cess). 5E (76): the
old caps struck, the new chalked; A UNION BUDGET CAN CHANGE THE TAX. 5F (77): NEXT: VI.

**VI · STAYING POWER** (78-93; row 6, y 15,000, LEFT). BUILT in stage 4 (as built: STATE.md "What chapter 6 contains"): 6A the
decade's bin (Jan 2017 - Dec 2026, ₹22.1 lakh, XIRR 11.8% A YEAR) beside the index's month-end closes over the same ten years with its
two deep falls dotted and dated (no cause), and AMFI's SIP money in ten financial years as jute bars from ₹0 (FY 2020-21's −4.0%
boxed, INDEX +72.5%); 6B eight pairs of chalk bars Apr - Nov 2026 (new vs discontinued or tenure completed), SEP 2026: INDEX −6.0%,
October boxed (ENDED: 59.12 LAKH, NEW SIPS: 50.68 LAKH), AMFI's column and footnote on a RECREATION card (R4), NO REASONS RECORDED;
6C STOP ≠ SALE (the stack stays, the slots beyond the vermilion line stay empty, four sacks carried out: THE RESULT IS FIXED ONLY AT
A SALE); 6D the two US gap studies as rate bars from 0 (≈ 1.2 POINTS vs 0.10 POINT), DISPUTED; 6E NOT ADVICE and five habit slates
(KNOWING / READING / ASKING / DECIDING / CHECKING, each with a question) lit one per line; 6F WHICH DATES?, 1A's two windows on sack
tags, F.EDUCATION in the world, the arrow out LEFT.

**FINALE** (94-96): BUILT in stage 4 (STATE.md "The finale"): U6's payoff (STAGE-4 override) reads as the camera lands, then ONE
lift-off to an end framing of its own (revised after the review): a tally slate (x 100-1,120 px, y 60-405 at 1080p) over the whole
godown (604 × 265 px, x 308-912, y 410-675, centred under the slate); every station's small type fades, the veils lift. On the slate
1A's two bins stand BIG (60 px wide, 252 / 94 px tall) at the two ends of 4A's 211-grain histogram: ₹40.8 LAKH (56 px caps) high on
the right with OCT 2000 – SEP 2010, ₹15.2 LAKH low on the left with APR 2010 – MAR 2020, the grains dropping in on "two" .. "eleven",
211 WINDOWS · PAST · INDEX, NOT A FUND under them; 1B's three slates ticked in the world; the closing rows centred under the godown
at 66-73 % (25 / 24 px caps). **The end screen** is the last 16 s (`meta.json end_screen`): nothing in the right 40 % (measured on
the render).
