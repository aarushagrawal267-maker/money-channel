# L039_rupee_vs_dollar · LAYOUT (read STATE.md first)

## The world: THE GADDI

The floor of an old Indian exchange house (a sarraf's / trading firm's gaddi room) seen from STRAIGHT ABOVE in
late-afternoon light. White cotton GADDIS (floor mattresses, tufted on a grid, puffs between the tufts, soft folds where
two mattresses meet every 2,700 px) are laid in **six long runs, one per chapter** (rows go DOWN; odd rows run left ->
right, even rows right -> left). A row of white BOLSTERS (takiyas) lies along the top of every run. Between the runs a
strip of dark polished SHEESHAM planks (the bottom of the frame at the station zoom: the burned captions sit on dark wood).
Between the stations, on the cotton: a low writing desk (dhalwan) with a brass inkwell and pen, a tied pair of maroon
ledgers, a brass tray with a lota, a brass-bound cash box (`items.GaddiBoard._prop`). At each row's end an engraved BRASS
PLAQUE lies on the cotton (J plaques: the chapter's numeral, title and sub; U plaques: the payoff engraved as the chapter
ends). Warm light falls through a carved JAALI window in long soft diagonal patches (eight-pointed star openings: the
lattice throws soft shade, the openings glow), drifting slowly (`items.JaaliLight`). Each station sits on a faint fresh
cotton sheet with its code (1A ... 6F) printed small at the bottom left. Nothing on the board is a logo, a banknote or a
real coin design.

New for the channel (checked against `films/*/STATE.md` and `pipeline/briefs/looks_used.txt`): no film used white cotton
gaddis, bolsters, a jaali light, engraved brass plaques, coin rows in wooden grooves, a cotton thread that snaps, Eczar /
Martel or peacock. (110 had indigo tiles with a brass balance; 163 rupee coin stacks on a rooftop wash line; 105 a marble
bank counter; L035 cream card on felt; L038 concrete and firebrick; L037 oak and sand gold: all different.)

**THE UNIT: ONE COIN = ₹1.** A RATE is a ROW of coins lying in a dark wooden groove beside a brass rule (`CoinRow`,
`RateRule`): the rupees one US dollar cost; a bigger number = a longer row = a weaker rupee. Rows compared side by side
share ONE coin size: 1A uses D = 29 world px (3.32 vs 92.91 coins on one rule ₹0-₹100 = true scale, 28 x); 1D-1E use
D = 150 (₹0-₹9), 1F 0.8 x that (₹0-₹20). A fractional coin is a cut coin (paise). Coins are generic brass discs
(`F.DRAWN_COINS` is on screen in 1A). For dollar amounts (stages 2-4): **ONE BRASS TOKEN = $1 BILLION** (`TokenGrid`,
`draw_token`; 1991's $975 million = 0.975 of one token vs 584.6 tokens for Dec 2026's foreign currency assets: the same
measure). For import cover: **ONE SQUARE = ONE WEEK OF IMPORTS** (`WeekSlips`, 1B). Say the unit on every station that
counts.

**ONE accent: PEACOCK** (`ACC` (0, 108, 118) type on the cotton, `ACC_LT` fills, `ACC_DK` type on slips; the plaques'
numerals are filled with peacock enamel). Brass, maroon cloth and sheesham are materials, never meaning. Ink: `FINK`
(printed on the cotton), `FMUTE` (small notes), `INK` / `MUTE` on slips, `GHOST` = an unlit print.

**Objects** (physical things that move and change; slips only for labels and sources):
- `CoinRow` (keys [(t, n)]: new coins drop in left -> right; the figure is a separate `ctx.Land`, so no number is ever
  shown in between), `RateRule`, `Thread` (a cotton thread that ties the rate to an anchor; `tight_t` taut and
  trembling; `snap_t` breaks it: the peg ends in 1991), `Weight` (a generic brass weight, £ / $ / blank), `Basket` (a cane
  basket of blank weights), `BrassBar` (what ₹100 fetched: shortens), `WeekSlips`, `GoldCrate` (gold bars in straw;
  `leave_t` slides it out), `Ledger` (an OPEN QUESTION: maroon cloth tied with cotton string and a tag letter;
  `open_t` unties and opens it), `TokenGrid`.
- `Slip` (a cream paper slip pinned to the cotton: title pale from arrival, subs lit on their word; (x, y) = LEFT-CENTRE),
  `Ink` (type printed on the cotton; `ghost=True` only for labels without figures), `LitTxt`, `Tag`, `RecSheet` (a typed
  RECREATION sheet in Martel, real words only), `kit.Txt` for notes.
- Marks: `Ring`, `Ping`, `Bracket`, `Rule`, `Arrow` (all peacock), `Veil` (an old station sinks back), `Flash`,
  `PayoffPlate` (engraved), `NumeralLit` (enamel), `type_fade`, `Disclaimer` (frame-fixed, hidden so far).

**Type** (`fonts/LICENSES.txt`, all OFL): `fig` Eczar ExtraBold (hero figures, plaque numerals; caps 0.65; ₹ ≈ × · – ½ $ £;
NO ⅓ →), `head` Eczar SemiBold (headings, plaques), `cond` / `condb` / `label` Martel Sans SemiBold / Bold (labels, notes,
slips; caps 0.68; ₹ ≈ × · – ½; NO ⅓ →: write "TO"), `serif` / `serifb` Martel (RECREATION sheets; ₹), `hand` Kalam.
Minimum sizes at the hold zoom (0.9105; 1 world px ≈ 0.455 px at 1080p): Martel Sans ≥ 66 for 20 px caps (use 72-84 for
notes), Eczar ≥ 68 (headings 110-130, hero figures 170-300).

## Geometry (world px; a 16:9 frame at zoom z shows 3840/z x 2160/z)

- Row r (= chapter r) at y = (r - 1) x 3,000. Stations c = 0..5 at x = c x 5,400. Odd chapters travel RIGHT (station A
  at x = 0), even chapters LEFT (station A at x = 27,000): `ctx.st(ch, k)` gives the k-th station in VISITING order.
- A station's content box: x ± 1,830, y - 800 .. y + 780 (3,660 x 1,580). Its cotton sheet: x ± 1,900, y - 860 .. y + 840.
  The run's cotton: y - 1,150 .. y + 960 (bolsters y - 1,090 .. y - 935); the sheesham strip y + 960 .. y + 1,850
  (`ctx.wood_y(ch)` = y + 1,405, the turn crosses it).
- Hold zoom **0.9105** (`ctx.frame(t, x, y, zoom=0.9105)` puts the box centre 42 % down): the frame shows y - 996 ..
  y + 1,376; the 74 % line is y + 759 (nothing readable below it), the 80 % line y + 901 (the caption mask `BoardBand`
  top 0.80, the cotton's edge just under it, then dark wood); 5 % side margins at x ± 1,898; 7 % top at y - 830.
- J / U plaques (3,600 x 1,500 brass) in the end bays at x = -5,400 (`X_LEFT`) and x = 32,400 (`X_RIGHT`): chapter n's U
  plaque at the END of its row, n+1's J plaque right below it at the START of the next row. The runs reach x = -8,100 ..
  35,100; the world `EXTENT` = (-9,600, -2,450, 36,600, 17,805) (the dark room beyond).
- Final composition (`ctx.Z_END` ≈ 0.0391): the whole room in the left 54 % of the frame (centre at 30 % / 38 %), above
  the captions; the right 40 % is the dark room (the YouTube end screen's space).

## The turns (scene.py owns them; in each chapter's 2.8 s pause)

At E(last) + 0.30 the chapter's payoff is engraved into its U plaque (kicker / line / peacock accent line, a flash and a
small shake); the camera holds it (E + 0.55 .. E + 1.10, zoom 0.62), glides DOWN across the sheesham strip (zoom 0.46 at
the middle) to the next J plaque, holds it (L - 0.45 .. L - 0.10) while its numeral is filled with peacock enamel at
L - 0.30; then the chapter's first key at L + 0.35 .. 0.55.

## Stations, per chapter (chapter 1 BUILT; II-VI a PLAN for stages 2-4: refine freely, keep the loops and callbacks)

**I · THE FIXED YEARS** (lines 1-24, row 1, RIGHT) — built, see STATE.md.
1A hook at true scale (the question; one rule, 3.32 coins vs 92.91 coins, ×28; how to read the rate) · 1B the twist on
one measure (import cover: ≈ 2 weeks in July 1991 vs ≈ 10 months in late 2026; ≈ ₹26 vs ≈ ₹93; gold leaving; reserves
$700.9 bn dated) · 1C three OPEN QUESTIONS (tied ledgers A B C; `ctx.loops`) · 1D pegged to sterling (a thread to a £
weight; 1949: 3.32 -> 4.76 coins; ≈ 16.7 years) · 1E 6 Jun 1966 (4.76 -> 7.50 coins, +57.5%; ₹100 fetched $21.00 ->
$13.33, −36.5%: one event, two measures) · 1F the basket (1975), the drift in four rows to ₹17.50 (1990), the thread
pulls taut and SNAPS ("In 1991, it broke"), NEXT: II · 1991.

**II · TWO WEEKS OF DOLLARS** (lines 25-37, row 2, LEFT; stage 2)
2A 1990, the Gulf War, oil (the Economic Survey's words, an oil-drum token); FCA $3.1 BILLION · AUG 1990 (RBI) as 3.1
brass tokens · 2B MAY 1991: 20 TONNES leased to SBI to sell abroad (a `GoldCrate` leaves; P02 gold bars, illustrative);
"A default ... had become a serious possibility" (RECREATION, Economic Survey 1991-92) · 2C 1 & 3 JULY 1991: the 1990 row
of 1F's scale steps in two steps (New York rates 21.13 -> 23.09 -> 26.28; settled 25.86 on 8 Jul) = ABOUT 18%; the RBI's
reason "in line with the inflation differential with major trading partners" (RECREATION, 28 Jan 2004) — plants force 1 ·
2D 12 JUL 1991: $975 MILLION: the tokens drain to 0.975 of ONE token (and, beside it, 584.6 tokens = Dec 2026's foreign
currency assets: ABOUT 600× on the SAME measure); 47 TONNES to the Bank of England (a schematic route, ILLUSTRATION) ·
2E the budget-speech line (24 Jul 1991) "would suffice to finance imports for a mere fortnight" (RECREATION; 1B's two week
slips return); ≈ $600 MILLION; the pledged gold brought back (the crate returns) · 2F MARCH 1992: 10 slots, 6 at market
rates; 1 MAR 1993: ONE RATE · SET BY THE MARKET (New York 30.27 -> 33.50); ≈ ₹31.37 MAR 1993 TO AUG 1995 (RBI) on screen;
1F's snapped thread lies loose; NEXT: III.

**III · THE THREE FORCES** (lines 38-51, row 3, RIGHT; stage 2) — pays OPEN QUESTION A
3A **QUESTION A answered: a NEW `Ledger(..., "A", open_t=...)` is untied and opened** (1C's stay tied); force 1, prices
(P04 the vegetable market) · 3B two price stacks from 1993: India ×7.5, US ×2.2; the gap 3.9% a year vs the rupee 3.3%:
two lines from 1993 = 100 on one chart (gap 337, rupee 279 by 2025), CLOSE, NOT EXACT, COMPUTED; the 1960 honesty check
small (4.6% vs 3.3%: the fixed years) · 3C force 2, money flows (P03 the Fed): 22 MAY 2013, the taper signal; FII
outflows over $13.4 bn (tokens leaving); the row 55.52 -> 68.36 in 98 days (RBI reference rate) · 3D force 3, the current
account: two token stacks on one axis: OUT petroleum 173.9 + gold 72.0 = 245.9; IN services 421.3 (software 221.4);
remittances 150.7 (World Bank 2025) as a separate stack (never added to RBI bars); DEFICIT $25.2 BN · 0.6% OF GDP ·
3E/3F the payoff (prices = the trend; oil and flows = the swings); NEXT: IV.

**IV · WHAT THE RBI DOES** (lines 52-67, row 4, LEFT; stage 3) — pays OPEN QUESTION B
4A 2026 (P01 the RBI building): the Indian crude basket $114.5 (Apr); the RBI's words on energy prices; the row to the
2026 weakest: `F.LOW_2026_LABEL` (never "record"); the broad dollar index 119.61 -> 119.16 (no stronger); FPI outflow
FY2025-26 $16.4 bn · 4B a brass strongbox of tokens (reserves $700.9 bn as on 18 Dec 2026: FCA 584.6 + gold 93.3 + SDR +
IMF); **QUESTION B answered: a NEW ledger "B" opened**; "We do not target any specific level or band" (RECREATION, 5 Jun
2026) · 4C 2026 reserves on one axis from 0 (728.5 -> 666.9 -> 785.7 -> 700.9; RBI WSS), two bands FCA / gold: of the
$61.6 bn fall, $29.1 bn gold PRICE; "the RBI used part of its reserves" (no amounts) · 4D the swap window (8 Jun 2026,
3-5 years: sell dollars to the RBI now at the FBIL rate, buy back at the same rate: a two-leg arrow); NRI deposits $122.8
bn (Jul-Sep); 785.7 on 4 Sep · 4E managed float: the market sets the level, the RBI slows the speed; 2013's $34 bn swap
dated small · 4F NEXT: V.

**V · WHO WINS, WHO LOSES** (lines 68-80, row 5, RIGHT; stage 3) — pays OPEN QUESTION C
5A one coin added to the rate: software ≈ ₹22,140 crore, remittances ≈ ₹15,071 crore (ON PAPER · COMPUTED) · 5B
petroleum imports ≈ ₹17,390 crore; contracts, hedges, prices move; no company named · 5C pump prices +7.4% / +8.4% (May
2026, RBI); a $50,000 year abroad (ILLUSTRATION; P05 baggage claim): ₹39.33 lakh (2022 FBIL average) -> ₹46.45 lakh
(23 Dec 2026) · 5D the real exchange rate: NEER 91.03 vs REER 105.41 (FY2024-25, 2015-16 = 100; RBI Bulletin 23 Oct
2026): weaker on the board, stronger after inflation · 5E **QUESTION C answered: a NEW ledger "C" opened** (weaker is
not automatically worse; speed matters) · 5F NEXT: VI.

**VI · WHAT YOU CAN TAKE** (lines 81-95, row 6, LEFT; stage 4) — BUILT (see STATE.md "Done (stage 4)")
6A WHEN IT FALLS FAST: 2013 (3C's row: 22 MAY ₹55.52 -> ₹68.36 · 28 AUG 2013, 98 DAYS, RBI reference rate) and 2026 (4A's row:
1 JAN ₹89.98 -> ₹96.84 under the exact LOW_2026_LABEL, FBIL) on ONE coin size (D = 32); the RBI's 4 Dec 2026 words (para 17,
"absorbers or amplifiers") on a RECREATION sheet; P01 · 6B HABITS, NOT PREDICTIONS; F.NOT_ADVICE printed on the cotton; the
RAIL of the four habits (numbered slips at the foot of 6B-6E, lit on "One" ... "Four"); habit 1: PAID IN DOLLARS (degree, trip,
loan abroad), $ -> ₹ weights, a tufted CUSHION (a buffer) slides in; the same $50,000 in 2013: ≈ ₹27.8 -> ≈ ₹34.2 lakh,
+ ≈ ₹6.4 lakh in 98 days (COMPUTED) · 6C AFTER THE LOW: one row on 4A's ₹0-₹100 rule from 1 JAN ₹89.98 to ₹96.84 (20 May) and
back to ₹92.91 (23 Dec 2026), the dated label replaced at once · 6D THE DRIVERS, DATED: India CPI 6.17% / US ≈ 3.7% (Nov 2026),
the Indian crude basket $93.3 (Nov 2026 average), the Fed 4.00–4.25% / repo 6.00% (AS OF DEC 2026) on five objects · 6E SPEED,
NOT LEVEL: 4F's recorder (the damper on "smooths") and ledger B (4C) seen again, ringed on "says" · 6F THE THREE LEDGERS, OPEN:
A, B, C (1C's) ping on their questions and open on their answers (1C's own ledgers open too); WHERE THE RATE GOES NEXT: NOT
SHOWN HERE; a stamp FOR EDUCATION ONLY / NO ADVICE · NO FORECAST; the arrow out LEFT.

**FINALE** (lines 96-97; stage 4: `chapters/finale.py`) — BUILT: the turn onto U6 (PAYOFF_OVERRIDE: CLOSED VI · WHAT YOU CAN
TAKE / BUDGET IN ₹ · KEEP A BUFFER · WATCH THE CAUSES / HABITS, NOT FORECASTS), the lift-off (1.55 s, one zoom about a fixed
point) to the whole room at Z_END (6-54 % across); every station's type fades, the veils lift, the legend card is left out;
line 96: 1A's two coin rows glow and are ringed in peacock, 79 YEARS · ×28 above the room; line 97: two rods from ₹0 above the
room (the market years, New York calendar averages): the actual rate to ≈ ₹87 and the price-gap path from 1993 (₹31) to ≈ ₹105
(2025; COMPUTED; never past 2025); the closing rows FOR EDUCATION ONLY · NOT FINANCIAL ADVICE / NOT A FORECAST · ALL ₹ FIGURES
NOMINAL at 64.5 / 68.5 % of the height; from L(96) - 0.4 nothing enters the right 40 %.

## Callbacks set up in chapter 1

(a) `ctx.loops`: 1C's three tied ledgers; answer A in 3A, B in 4B, C in 5E with a NEW `Ledger(..., open_t=)` at that
station (ring it), 1C's stay tied. (b) `ctx.rates["hook"]`: 1A's two coin rows (D = 29, X0 = -1,750): the finale returns
to them. (c) 1F's snapped `Thread`: 2F can show its loose ends (the market rate). (d) 1B's week slips (s = 96): 2E.
(e) The coin scale of 1D-1F (D = 150 / 120): 2C continues the ladder (1990 ₹17.50 -> 1991 steps) on the same scale.
