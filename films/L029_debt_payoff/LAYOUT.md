# L029_debt_payoff: the master board plan

"How to Pay Off Debt Fast: Avalanche vs Snowball, Real Math". 16:9 long film, 1920x1080, 98 lines, 6 takes = 6 build
chapters + a finale (lines 97-98, inside take 6). Remake of `L017_debt_payoff`; every number lives in `facts.py` (the old
spec's constants, example household, `card_min`, `simulate` and asserts, copied verbatim, plus film-only checks). The
coordinates below are the ones `scene.py` computes (`ctx.*`); do not re-derive them. Line times: `beats.md` /
`ctx.L(i)`; the chapter table with times is in `STATE.md`.

## One look, one world, one accent

- **Look: THE PUMP ROOM** (custom: `scene.LOOK` = the engine's `studio` finish under one lamp in a dark room: grade
  (1.02, 1.0, 0.98), grain 0.02, glow 0.05, vignette 0.6, curve 0.15, dim = dark slate (16, 20, 22); the board is
  `items.PumpBoard`; the engine's tiled board is removed). Photos graded **`natural`**. Why: the long films before were
  night (L018), charcoal (L019), a blueprint running track (L020), a paper ledger (L021), a snowfield (L022), a 35mm strip
  on a light table (L023), a giant copper penny (L024), a green circuit board (L025), a patchwork quilt (L026), an
  architect's site model (L027) and a leather pattern bench (L028); no Short is a pump room, plumbing or any water works
  (`films/*/STATE.md`, `LAYOUT.md` grepped for plumb / valve / pipe / boiler / cistern / gauge: nothing). The related Shorts
  are a goods railway at dawn (122), a plum metal card (096), a time-clock wall (114) and a car-loan board (102); L025 was a
  green circuit board: none of their looks or materials repeats here. No snow, no mountain, no railway, no ledger.
- **The world: a 1930s waterworks CONTROL WALL seen face-on**, lit by one lamp (the spotlight): big riveted sheets of
  **EAU-DE-NIL enamelled steel** (the pale grey-green of old power-station and pump-room panels; sheets 2700 x 1350 with
  seams and rivet lines) in a dark steel angle frame with bolts, on a dark plaster wall (`PLASTER`: the end screen's right
  side). Between the panels, generic **brass plumbing**: vertical pipe runs with collars, gate-valve hand wheels (dark
  iron), pressure gauges (cream dials, a red zone, black needles), a water meter, sight glasses with a little debt ink,
  stop-cocks, grey junction boxes with conduit (CIRCUIT n), small navy enamel number plates (VALVE n). Textures:
  `enamel_tex` (orange peel, mottle, brush runs, specks), `plaster_tex`, `cream_tex`, tiled with `drawImageRect`.
- **Stations = INSTRUMENT PANELS**: cream enamel faces (3800 x 1760; content box 3600 x 1600) in a brass bezel with four
  slotted brass bolts and a small engraved plate PANEL 1A ... 6F. Navy-black ink (`INK`) on them; notes `MUTE`; unlit
  things `DIMTXT` / `GHOST`.
- **The path = ONE MAIN PIPE**: a glass pipe between brass couplings (every 900 px), 1230 px under each row (under the
  burned captions at the panel zoom), turning 2300 px beyond the sign columns. **Behind the camera it FILLS with flowing
  VERMILION** (streaks moving along, a glass highlight over it), a brass float leading the front while the camera glides
  (`PumpBoard.lit_s(t)`: the camera's progress, sampled from the camera path; nothing to key by hand). Far away it is a
  vermilion line. At the end the whole pipe is full: the plan, paid through to the end.
- **Signs at the row ends: navy vitreous enamel** (cream border line, chrome bolts in chipped corners). J signs carry the
  numeral, title and sub in cream; U signs carry a **brass cover plate** engraved PAYOFF until the chapter's end, when it
  shakes loose and drops away (`LabelMark`) and the payoff is left in cream, the accent line in vermilion.
- **Accent: VERMILION** `VERM = (222, 72, 36)` (type on cream `VERM_DEEP = (176, 44, 16)`, light `VERM_HI`) = the plan's
  payment, the aimed extra, the key figure of a line, rings, loops, arrows, tags, the main pipe's flow.
- **The money's materials**: **DEBT INK** `DEBT = (46, 40, 112)` (deep indigo; type `DEBT_INK`) in **glass TANKS** = what
  is owed; interest **DRIPS** in from a brass tap above each tank (drip speed = the rate); the payment leaves through the
  **drain valve** under it (its lever: iron = minimum only; **VERMILION = the valve the extra is aimed at**; the lever
  turns along the pipe = open); an **EMPTY tank** (the glass rings clean once, `dry_t`) = a debt paid off. **Brass** is the
  plumbing (never money). No other colour (photos keep their own).
- **The unit: ONE MARK etched on the glass = $1,000.** All tanks of one panel share ONE diameter and ONE ppm (px a mark),
  so the ink stands as high as the balance: amounts compared side by side are on one scale. Say `F.UNIT` on every panel
  with tanks. (1C: ONE MARK = $1 TRILLION for the nation's debt, said on that panel.) Interest PAID, when shown as an
  amount, is a cylinder of debt ink on the same scale (e.g. 3F: the avalanche's 4.47 marks beside the snowball's 5.06;
  6D: 19.63 marks of interest beside the 25 borrowed).
- **Time on one scale**: `TimePipe` (a glass tube that fills: 1A's 30 months vs 259 months, one tick = 1 year) and
  `ChartRecorder` (graph paper behind glass, a pen draws on). **The minimum trap (ch6) uses both on 1A's scale**: 30 vs
  259 months.
- **Type**: `cond` = Bebas Neue (CAPS ONLY; it HAS "≈ − – · ¢ × ÷ $ %"; NO "✓ →": `items.Check`, `Arrow`), `serif`
  Liberation Serif, `mono` Liberation Mono (forms), `hand` Homemade Apple.
- **No logos drawn**: cards are generic; banks, card networks, lenders, the NFCC, Experian, the CFPB and the FTC are named in
  plain type only. Real photos may show logos (P02's card fan, P05's terminal), credited.

## Geometry (world px; a frame at zoom z shows 3840/z x 2160/z; panel 1A = (0, 0))

- Rows: chapter n at `y = (n - 1) * 2700`. Columns: `x = c * 5400`, c = 0..5. **Odd chapters travel RIGHT** along their
  row (A at column 0), **even chapters LEFT** (A at column 5): `ctx.st(ch, k)`. Neighbouring panels are 5400 apart along a
  row (1600 px of wall and plumbing between them) and 2700 apart between rows (940 px): at the panel zoom (0.899) no
  neighbour is in frame.
- `ctx.frame(t, x, y)` frames a panel at zoom 0.899 with its content box between 6 % and 72 % of the height; the 74 %
  caption line is at `y + 841`. Keep type between `y - 780` and `y + 780` (type at least 7 % below the frame top: about
  `y - 690` for a header's baseline at 110), everything else 5 % inside the frame.
- Sign columns: `x = -5400` (J1, U2, J3, U4, J5, U6) and `x = 32,400` (U1, J2, U3, J4, U5, J6); signs 3400 x 1500
  centred on the row's y. Main pipe: `ctx.seam_y(ch) = row y + 1230`.
- The wall: `scene.EXTENT` (the sign columns plus 3600 px, the rows plus 2800 px); the enamel wall is EXTENT inset 900,
  in its steel frame; the legend sign (cream enamel, navy type: `F.LEGEND`) sits at the bottom-left under row 6.

## The camera path and the turns

Inside a chapter the camera follows the pipe from panel to panel (5400 px, horizontal: right in odd chapters, left in
even ones; a glide of about 1.0 s, motion-blurred; the float leads, the flow fills behind). Arrive on a panel about 0.45 s
after its first line starts (`frame(L(i) + 0.45, ...)`), hold with small drifts (zoom x 1.01-1.036, 10-40 px, roll
-0.14..+0.1, the lamp walking to each line's hero: `light=`), leave about 0.1 s before its last line ends. Between chapters
`scene.py` owns the camera (the TURN, in the 2.8 s pause after every chapter's last line): the chapter's LAST key is at
`E(last) - 0.15`; the payoff is revealed on its U sign at `E(last) + 0.30` (`LabelMark` + `Flash`: the brass cover
plate jiggles, drops away, the words appear in cream, the accent line in vermilion, a warm flash and a small shake); the
camera holds the sign `E + 0.55 .. E + 1.10` (zoom 0.62-0.63), follows the pipe DOWN round the corner to the next J sign
and holds it `L(next) - 0.45 .. L(next) - 0.10` (zoom 0.60-0.61) while its numeral is repainted vermilion (`LabelLit` at
`L(next) - 0.30`); the chapter's FIRST key then lands on its panel A at `L(first) + 0.45 .. 0.55`. Chapter keys stay
inside `[L(first) - 0.3, E(last) + 0.4]`. Every chapter ENDS with a vermilion `Arrow` out of panel F along the pipe
(`ctx.along(ch)`: (1, 0) right in odd chapters, (-1, 0) left in even).

## What each chapter puts on its panels (hero items; adjust freely, keep the facts)

Panel k in VISITING order. `script.json` `hero` / `typed` say what each line shows (lines 17-98 carry stage 1's plan).
Every figure from `ctx.F` with its date and source on screen; facts land with `ctx.Land` (never a rolling number) or as
static text; tank levels and fills are pictures of the model's real month-by-month balances (`F.bal(sim, k, m)`, `F.A`,
`F.SN`, `F.MO`, `F.FX`, `F.BT`: `hist`, `total`, `cum`), fine to move. Do not type what the voice says word for word (3+
words). No panel may arrive half-empty: lay it out on arrival (empty tanks, dim `LitTxt`, pale `Plate`s, `Land(spin_from=)`
question marks, a blank clipboard) and light things on their words. Vary the panel types (stage 1 used: a hook with four
tanks + two time pipes; two rigs with a month dial + plates + tags; a photo + a tall tank with a band + plates; a photo +
a chart recorder; a big tap over one tank + figures; four dripping tanks + a clipboard form).

**I · WHY DEBT COSTS SO MUCH** (lines 1-16, row 1, RIGHT; BUILT in stage 1, see STATE.md). U1: I · WHY DEBT COSTS SO
MUCH / CARD RATE 22.36% · Q3 2026 / ≈ 1.86% ADDED EVERY MONTH.

**II · ONE HOUSEHOLD, FOUR DEBTS** (lines 17-28, row 2, LEFT: 2A at x = 27,000 ... 2F at x = 0).
- 2A (17-18): P03 (a planner page with bills) in a brass bezel + STEP 1; 1F's clipboard returns as the hero: its three
  columns BALANCE · RATE · MINIMUM light on "balance" / "rate" / "minimum" (the form is `items.ListForm`, a RECREATION).
- 2B (19-21): four EMPTY tanks laid out (one ppm, ONE MARK = $1,000) under a plate AN EXAMPLE HOUSEHOLD · OUR SIMULATION
  (`F.EXAMPLE`); Card A fills to 9 marks on "nine" (24%, a plate NATIONAL AVERAGE 22.36% · G.19, Q3 2026 (P): `F.AVG_NOTE`),
  Card B to 1.5 on "fifteen".
- 2C (22): the personal loan (4.5 marks, 12%) and the car loan (10 marks, 7.5%) fill; the Fed's averages 11.9% / 7.54%
  (`F.PL_S`, `F.CAR_S`) as plates.
- 2D (23-24): Card A's valve close up: the formula as an engraved plate INTEREST + 1% OF THE BALANCE · AT LEAST $35 (OUR
  ASSUMPTION) and month one worked: $180 + $90 = $270 (`F.CARD_A_INT1`, `F.CARD_A_ONE1`); the loans' fixed valves $160 /
  $260 (`F.FIX_PAY_S`).
- 2E (25-26): the whole rig of four tanks on a manifold into one PUMP (a brass pump with a dial): $25,000 · MINIMUMS ≈ $728
  A MONTH on "twenty-five" / "seven hundred"; on "one thousand" the dial is set and LOCKED at $1,000 (a vermilion lock pin).
- 2F (27-28): month one split as flows on one width scale: $270 + $37.50 + $160 + $260 = $727.50 (`F.MIN_SUM_S`) and the
  EXTRA ≈ $272 in vermilion on "two hundred"; the extra flow runs to a T-junction: AVALANCHE one way, SNOWBALL the other
  ("split"); the arrow out left.
- U2: II · ONE HOUSEHOLD, FOUR DEBTS / $25,000 · MINIMUMS ≈ $728 / $1,000 FIXED: ≈ $272 EXTRA.

**III · THE RACE** (lines 29-46, row 3, RIGHT). The main event: BOTH METHODS SIDE BY SIDE, month by month, from the real
balances (`F.A["hist"]`, `F.SN["hist"]`), one ppm for both rigs, one MonthDial each (or one shared clock).
- 3A (29-30): two rigs (as 1B, bigger): the avalanche's vermilion lever on Card A (HIGHEST RATE · 24%) on "highest"; the
  snowball's on Card B (SMALLEST BALANCE · $1,500) on "smallest".
- 3B (31-32): every valve cracked open on "every minimum"; then the ROLL: when a tank runs dry its lever closes and its
  flow is re-routed along the manifold into the next aimed tank (a vermilion flow arrow jumps along; "rolls").
- 3C (33-35): the AVALANCHE rig runs months 0 -> 30 on the dial (clock keyed so month 21 lands on "twenty-one", 23 / 25 /
  30 on their words); each tank's dry moment gets a plate MONTH 21 / 23 / 25 / 30 (`F.PAID_A`).
- 3D (36-37): FOR 20 MONTHS: a row of 20 month marks (a strip of the chart recorder or 20 small gauges) with nothing
  crossed off; the avalanche's Card A still half full at month 20 (`F.bal(F.A, 0, 20)`), "willpower".
- 3E (38-39): the SNOWBALL rig runs 0 -> 31: Card B dry at MONTH 5 on "five", then 14, 26, 31 (`F.PAID_S`).
- 3F (40-46): the chart recorder draws `F.GAP_CUM` (the snowball's extra interest so far, month by month: it grows while
  Card A waits, flat from month 26-30) to ≈ $587; FINAL SCORE: two interest cylinders on one scale, 4.47 vs 5.06 marks
  (`F.A_INT_MARKS`, `F.SN_INT_MARKS`), 30 MONTHS · ≈ $4,470 and 31 MONTHS · ≈ $5,055; ≈ $587 AND 1 MONTH; ≈ 13% MORE;
  MONTH 5 vs MONTH 21 (16 MONTHS: 1B's tease paid off); a ? on "matter"; the arrow out right.
- U3: III · THE RACE / AVALANCHE: ≈ $587 LESS INTEREST / SNOWBALL: FIRST WIN 16 MONTHS SOONER.

**IV · WHAT RESEARCH SAYS** (lines 47-58, row 4, LEFT).
- 4A (47-48): GAL & MCSHANE · 2012 · KELLOGG, ≈ 6,000 PEOPLE (`F.GM_N_S`) in a debt settlement program; their own words
  as a typed excerpt (`F.GM_QUOTE`: "closing debt accounts, independent of the dollar balances of the closed accounts,
  predicted successful debt elimination"), highlighted in turn on "closing" / "predicted"; P04 (a coin into a piggy bank)
  if a photo helps; source `F.SRC_GM`.
- 4B (49-51): KETTLE, TRUDEL, BLANCHARD & HÄUBL · 2016 (`F.SRC_KT`): one valve wide open vs four half-open ("focusing");
  the smallest tank lit ("smallest balances").
- 4C (52-53): LINKED, NOT PROOF (`F.LINKED`): a plate; the avalanche still ≈ $587 cheaper (3F's two cylinders return).
- 4D (54-55): a fair rule as a two-way valve: STAY ON TRACK -> AVALANCHE / NEED EARLY WINS -> SNOWBALL.
- 4E (56): the line set big (it is spoken: show it as a picture, e.g. a finish flag on the pipe, not as the same words).
- 4F (57-58): the tap: can it be turned down? two valves labelled BALANCE TRANSFER / CONSOLIDATION LOAN, a ?; arrow out left.
- U4: IV · WHAT RESEARCH SAYS / SMALL WINS: LINKED TO, NOT PROOF / PICK THE ONE YOU'LL FINISH.

**V · LOWER THE RATE?** (lines 59-76, row 5, RIGHT). Every offer is AN EXAMPLE · YOUR TERMS WILL DIFFER (`F.TERMS`); add
`F.NO_RECO` on the panel with the offer.
- 5A (59-60): P05 (a card terminal) or a generic card; 3%–5% (EXPERIAN · SEP 28, 2026).
- 5B (61-62): an offer letter (RECREATION / EXAMPLE: 0% FOR 15 MONTHS · 3% FEE · 24% AFTER); + $270 poured into Card A's
  tank (`F.FEE_S`).
- 5C (63-64): two cylinders on one scale: ≈ $4,470 -> ≈ $2,570 (fee included, `F.BT_COST_S`), 28 MONTHS (2 sooner);
  Card A at month 15: ≈ $1,100 (`F.BT_LEFT_S`; `F.BT["hist"][15][0]`).
- 5D (65-67): the same tank, minimum only for 15 months: ALMOST $8,000 left (`F.LONE_S`), the tap turning back to 24%;
  P06 (tap to pay, CC0) + CFPB: new purchases may be charged interest right away.
- 5E (68-70): two card tanks piped into one LOAN tank; 11.9% vs 22.36% on one scale (`F.DOUBLE_S` ×1.88).
- 5F (71-76): $10,500 · 24 MONTHS · 11.9% -> ≈ $494 A MONTH (`F.CONS_PMT_S`); APR = THE RATE + THE FEES (Ask CFPB
  #733); the catch: P07 (online shopping) and the card tanks refilling; FTC: a home-backed loan puts the home at risk; arrow out.
- U5: V · LOWER THE RATE? / 0% OFFER: ≈ $2,570 INSTEAD OF ≈ $4,470 / ONLY WITH THE CARDS KEPT AT $0.

**VI · THE MINIMUM TRAP, AND YOUR PLAN** (lines 77-96, row 6, LEFT) + the finale (97-98).
- 6A-6B (77-78): **the trap on ONE TIME SCALE**: 1A's two pipes come back (or a long chart-recorder strip): the plan's 30
  months (`F.A["total"]`) beside the minimums' 259 (`F.MO["total"]`, sample by year: `F.MO["total"][12 * y]`) drawn on one
  month scale, the long trace crawling on far past the short one: 259 MONTHS · 21+ YEARS. (The strip may run long across
  panel 6B; keep the scale of 1A or say the new one.)
- 6C (79-81): the PUMP SLOWS as the tank falls: Card A minimum $270 -> ≈ $148 at year 5, balance ≈ $4,900 (`F.Y5_BAL_S`,
  `F.Y5_MIN_S`; `F.MO["hist"][60][0]`).
- 6D (82): interest ≈ $19,600 as a cylinder of 19.6 marks beside the 25 borrowed, ≈ $44,600 in all (`F.MO_INT_S`,
  `F.PAID_MO_S`).
- 6E (83-84): the pump's dial LOCKED at the first month's $728: 47 MONTHS on the same time scale, less than half the
  interest (`F.FX_MONTHS_S`, `F.FX_SHARE`).
- 6F (85): a card statement (RECREATION) with the MINIMUM PAYMENT WARNING box (Regulation Z, 12 CFR 1026.7(b)(12); the
  box's words are not quoted: grey rows only) + P08 (CHECK CREDIT REPORT tiles) if wanted.
- 6G (86-89): P09 (a counselor's meeting, nobody identifiable); NONPROFIT CREDIT COUNSELING · NFCC.ORG; DEBT MANAGEMENT PLAN:
  UNSECURED DEBTS · 48+ MONTHS (`F.DMP_S`, FTC).
- 6H (90-92): RED FLAGS (FTC): FEES FIRST? · "NONPROFIT" ISN'T FREE · NO FEES BEFORE A SETTLEMENT · YOU COULD BE SUED ·
  FORGIVEN DEBT MAY BE TAXED.
- 6I (93-96): the plan as four numbered valves along one pipe, each opened on its number ("One" ... "Four"): LIST ·
  ONE FIXED NUMBER · AIM THE EXTRA · ROLL IT ON. (Six panels: fold 6A/6B and 6G/6H as needed; ch6 has 20 lines.)
- U6: VI · THE MINIMUM TRAP, AND YOUR PLAN / MINIMUMS ONLY: 259 MONTHS / ONE FIXED NUMBER: 30 MONTHS.

## The finale and the end screen

Line 96's `gap_after` is 3.6 s: the turn onto U6 (revealed at `ctx.t_final`) and the lift-off. From `L(97) - 0.4`
(`meta.json` `end_screen`) the last 16.0 s: the camera pulls back until the whole control wall sits LEFT of the middle
(its centre at `scene.END_AT` = 30.5 % across, 37 % down, zoom `Z_END`), about 6.5-54.5 % across; nothing enters the right
40 % (the dark plaster: YouTube's end-screen elements go there). Lines 97-98 are spoken over it: give it life (a run of
vermilion along the whole main pipe on "plan", the 1A panel glowing on "thirty", the U6 sign on "start") and a closing
line under the wall (FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · WE DON'T RECOMMEND ANY LENDER, CARD OR COMPANY). The
placeholder finale in `scene.py` already parks the wall there.

## Photos (`photos.json`; graded natural; all CC BY 2.0 unless noted; credits in `credits.md`)

| id | file | shows | by | used |
|---|---|---|---|---|
| P01 | ny_fed_cornerstone | the Federal Reserve Bank of New York's cornerstone | epicharmus | 1C |
| P02 | credit_cards_fanned | a fan of credit cards (real logos in a real photo) | frankieleon | 1D |
| P03 | bill_due_dates_planner | a planner page with bills and pay days | trenttsd | planned 2A |
| P04 | piggy_bank_coin_drop | a coin into a piggy bank | Alan Cleaver | optional 4A |
| P05 | card_payment_terminal | a card terminal at a counter | JeepersMedia | planned 5A |
| P06 | credit_card_tap_terminal_hand | a card held to a terminal (CC0) | rawpixel.com | planned 5D |
| P07 | online_shopping_phone_cart | online shopping on a phone | Robbert Noordzij | planned 5F |
| P08 | check_credit_report_tiles | tiles: CHECK CREDIT REPORT | cafecredit | optional 6F |
| P09 | business_meeting_coworkers | two people over papers (nobody identifiable) | Rawpixel Ltd | planned 6G |
| P10 | family_beach_sunset | a family in silhouette at sunset (not the example household) | Weekend Wayfarers | optional finale |

Photos sit in a brass `Bezel` (four bolts, an inspection window) with a `Glint` over them, a PHOTO: ... note under each.
Unused photos are removed from `photos.json` at stage 4 (they would be credited in the description otherwise).
