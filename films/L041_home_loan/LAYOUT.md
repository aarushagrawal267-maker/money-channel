# L041_home_loan · LAYOUT (read STATE.md first)

## The world: THE STAIRWELL AT NIGHT

A housing society's stairwell seen from STRAIGHT ABOVE at night. Six long **LANDINGS** of dark charcoal **TERRAZZO** (cement
with white, grey, black and a few red-oxide marble chips, polished; `items.terr_tex`) with **BRASS DIVIDER STRIPS** laid in a
1,200 px grid and a black terrazzo border band between brass strips along both long edges. One landing per chapter = one
floor (rows go DOWN; odd rows run left -> right, even rows right -> left). Along each landing's TOP edge the whitewashed
**WALL** (its top seen from above) with the flats' **DOORWAYS** (a black granite threshold, a coir doormat, a pair of blue
rubber chappals, a white rangoli of dots and loops by one door); along its BOTTOM edge a black iron **RAILING** (balusters
seen as dots) with a **TEAK HANDRAIL**, and below it the dark **STAIRWELL** (the bottom of the frame at the station zoom:
the burned captions sit on the dark well). At each row's end bay a **FLIGHT** of twelve light terrazzo treads with brass
nosings goes down across the well to the next landing, handrails on both sides (the turn between chapters walks down it:
12 treads = one year, a nod to the unit). Between the stations on the floor: a steel bucket and mug, a terracotta tulsi pot,
a folded newspaper, a low shoe rack with shoes (`StairwellBoard._prop`). At each row's end: a black **GRANITE FLOOR PLATE**
in a brass frame with brass letters (J plates: the chapter's numeral, title and sub; the numeral is dull brass and LIGHTS in
the accent as its chapter starts, `NumeralLit`) and the society's green **NOTICE BOARD** in a teak frame with a chalk tray
(U boards: the payoff **chalked** as the chapter ends, `PayoffBoard`). A warm bulb over each station throws a pool of light
(`NightLight`); between the pools the landing is darker. Each station sits on a faint inlaid panel in a brass frame with its
code (1A ... 6F) inlaid small at the bottom left.

Nothing on the board is a logo, a bank's colours, a developer's branding or a house key on dollar notes. The doors are
thresholds and mats only (no miniature houses, no model city: L027). A loan statement is never the whole world (L021). The
stair is terrazzo with brass nosings seen from above, nothing like Short 177's sandstone stepwell seen straight on.

New for the channel (checked against `films/*/STATE.md` and `pipeline/briefs/looks_used.txt`, the Short looks and the
long-film list): no film used terrazzo with brass divider strips, a stairwell from above, treads as units, granite floor
plates, a society notice board, chappals / rangoli / tulsi props, Poppins / Sarala / Tiro Devanagari Hindi, or society green.
(L034 Kota stone + steel trays; L036 concrete roofs; L040 lipan clay + neel; L039 white gaddis + peacock; 159 black granite
counter + steel bowls; 177 sandstone stepwell straight on + gold leaf: all different.)

**THE UNIT: ONE TREAD = ONE EMI** (₹43,391 in the example, `F.UNIT_TREAD`); **12 treads = one flight = one year**; **240
treads = 20 flights = the whole 20-year loan** (`F.UNIT_TREAD_SUB`). Each tread's inlay is **TWO-TONE and TRUE TO SCALE**:
**red-oxide chips** from the left for the interest part of that EMI, **white marble chips** for the part that repays the loan
(`F.UNIT_COLOURS`; `F.SHARES[m-1]` = EMI m's interest share). Flight by flight the red recedes; EMI 143 is the first where
white wins. Say the unit on every station that counts EMIs. Rupee amounts that are compared sit on ONE scale (`InlayBar`,
brass-edged bars of white / red-oxide chips): chapter I uses **1 lakh = 11 world px** (`ch01.LAKH_PX`; borrowed ₹50 lakh =
550 px, repaid ₹1.04 crore = 1,145 px, paid ₹52.1 lakh, owed ₹35.0 lakh). Later stations keep a labelled scale per station
(`F.SCALE_NOTE`), from 0 or a labelled broken axis (repo / EBLR steps).

**ONE accent: SOCIETY GREEN** (`ACC` (122, 228, 180): the pale green of a housing society's oil-painted dado): the key figure,
the mark (rings, brackets, arrows, the 80% line), the lit J numeral, the walked treads' wash. `ACC_DK` for type on cream slips.
**Red-oxide `INT` = interest, white `PRIN` = the loan repaid** (the two inlay tones; also on bars). Cream `FINK` = type inlaid
in the floor; `FMUTE` = small notes; `GHOST` = an unlit inlaid label. Brass, teak, iron, granite, coir and steel are
materials, never meaning.

**Objects** (physical things that move and change; slips only for labels and sources):
- `draw_tread` (one tread: terrazzo, brass nosing, short shadow; `share=` paints the two-tone inlay), `Tread` (one big tread:
  blank grey, then the interest fills from the left at `fill_t`, the rest turns white; `lit_t` edges it), `Flight` (a run of
  treads laid in a wave, two-tone; `tread_rect(k)`), `Stair` (20 flights x 12 treads laid flight by flight, floor plates
  Y1..Y20, `walk=` lights walked treads; `tread_rect(m)`, `flight_rect(k)`), `InlayBar` (stacked segments on one scale,
  height keys, a kind change at a time (`to=`), `ribs=` tread nosings across it: one per EMI, every 12th stronger),
  `TiedFile` (an OPEN QUESTION: a buff file tied with cotton tape, its letter stencilled, its question on a slip lit on its
  word; `open_t` slides the tape off and lifts the cover: a green tick), `MonthRing` (12 month segments, one lit).
- `Slip` (a cream slip held by a strip of tape: title pale from arrival, subs lit on their word; (x, y) = LEFT-CENTRE), `Inlay`
  (type inlaid in the floor, a thin groove shadow; `ghost=True` only for labels WITHOUT figures), `LitTxt`, `RecCard` (a typed
  RECREATION card in Tiro Devanagari: real words only; `RecCard.need_h(n, size)` gives the height), `kit.Txt` for notes.
- Marks: `Ring`, `Ping`, `Bracket`, `Rule`, `Arrow`, `Veil` (an old station sinks back), `Flash`, `PayoffBoard`, `NumeralLit`,
  `type_fade`, `Disclaimer` (frame-fixed, hidden).

**Type** (`fonts/LICENSES.txt`, all OFL): `fig` Poppins Bold (hero figures; caps 0.705; ₹ ≈ × · – ½; NO → ⅓), `head` Poppins
SemiBold (headings, plates, the question), `cond` / `labelm` Sarala Regular, `condb` / `label` Sarala Bold (labels, notes,
slips; caps 0.709; ₹ ≈ × · – → ½), `serif` / `serifb` Tiro Devanagari Hindi Regular (RECREATION cards; caps 0.70; ₹ × · – ½;
NO ≈ →). Minimum sizes at the hold zoom (0.9105; 1 world px ≈ 0.455 px at 1080p): Sarala ≥ 64 (20 px caps; use 66-84 for
notes), Poppins ≥ 64, Tiro ≥ 66. Headings 96-130, hero figures 96-150.

## Geometry (world px; a 16:9 frame at zoom z shows 3840/z x 2160/z)

- Row r (= chapter r) at y = (r - 1) x 3,000. Stations c = 0..5 at x = c x 5,400. Odd chapters travel RIGHT (station A at
  x = 0), even chapters LEFT (station A at x = 27,000): `ctx.st(ch, k)` gives the k-th station in VISITING order.
- A station's content box: x ± 1,830, y - 800 .. y + 780 (3,660 x 1,580); its inlaid panel x ± 1,900, y - 860 .. y + 840.
  The landing's floor: y - 1,150 .. y + 960 (the wall top y - 1,150 .. y - 1,030; border bands; the railing at y + 918); the
  stairwell y + 960 .. y + 1,850 (`ctx.wood_y(ch)` = y + 1,405, the middle of the well; the turn crosses it on the flight).
- Hold zoom **0.9105** (`ctx.frame(t, x, y, zoom=0.9105)` puts the box centre 42 % down): the frame shows y - 996 .. y + 1,376;
  the 74 % line is y + 759 (nothing readable below it), the 80 % line y + 901 (the caption mask `BoardBand` top 0.80; the
  railing and the dark well below it); 5 % side margins at x ± 1,898; 7 % top at y - 830.
- J plates / U boards (3,600 x 1,500) in the end bays at x = -5,400 (`X_LEFT`) and x = 32,400 (`X_RIGHT`): chapter n's U board
  at the END of its row, n+1's J plate right below it at the START of the next row, the flight (1,500 wide) down between them.
  The landings reach x = -8,100 .. 35,100; the world `EXTENT` = (-9,600, -2,450, 36,600, 17,805).
- Final composition (`ctx.Z_END` ≈ 0.0391): the whole stairwell in the left 54 % of the frame (centre at 30 % / 38 %), above
  the captions; the right 40 % is the dark beyond the building (the YouTube end screen's space).

## The turns (scene.py owns them; in each chapter's 2.8 s pause)

At E(last) + 0.30 the chapter's payoff is chalked onto its U board (kicker / line / green accent line, a small shake); the
camera holds it (E + 0.55 .. E + 1.10, zoom 0.62), glides DOWN the flight across the well (zoom 0.46 at the middle) to the
next J plate, holds it (L - 0.45 .. L - 0.10) while its numeral lights green at L - 0.30; then the chapter's first key at
L + 0.35 .. 0.55. Payoff texts are `F.PAYOFF` drafts (a later stage may override one with `PAYOFF_OVERRIDE` in its own facts
block; check rule 5 against the NEXT line only if the board is still on screen then).

## Stations, per chapter (chapter I BUILT; II-VI a PLAN for stages 2-4: refine freely, keep the loops, callbacks and facts)

**I · HOW AN EMI IS BUILT** (lines 1-26, row 1, RIGHT, with the hook) — built, see STATE.md "What chapter I contains".
1A hook (two bars on one scale, the unit tread, the red-oxide interest block > the loan) · 1B ten years in (paid vs owed
columns; three tied files A B C) · 1C one EMI (the blank tread, the rule, 12 months, the fill) · 1D EMI 1 and EMI 2 · 1E year
one (a flight of 12, the 80% line) · 1F the whole loan (20 flights, EMI 143, EMI 166, 10 years walked = under a third; answer
A; 30 YEARS?; NEXT: II).

**II · THE TENURE TRADE** (lines 27-38, row 2, y 3,000, LEFT, stations from x = 27,000) — BUILT in stage 2 (what was built, with its changes to this plan: STATE.md "What chapter 2 contains"); the plan as written:
- 2A (27-28) THREE STAIRS side by side on the same tread unit: 20 / 25 / 30 flights (`Stair` at a small pitch, or one flight
  per 5 years); the three EMIs land as tread WIDTHS (₹43,391 / ₹40,261 / ₹38,446: the treads get narrower, true to scale).
- 2B (29-31) the interest as tall bars on ONE scale (₹54.1 / ₹70.8 / ₹88.4 lakh; `InlayBar` kind 'int'); ₹4,945 A MONTH LESS
  vs ₹34.3 LAKH MORE (a small tread sliver vs a tall red block: the honest contrast).
- 2C (32-34) the rate grid at 20 years: 8% ₹41,822 · 8.5% ₹43,391 · 9% ₹44,986 (three treads, widths to scale); EVEN AT 8%:
  JUST OVER ₹1 CRORE (COMPUTED; never "nearly"). No years in this chapter's `text` (chronology lint).
- 2D (35-37) THE RBI'S CAP (LTV): a home's value as a floor area of terrazzo tiles = loan (80%) + own money (20%) for loans
  above ₹30 lakh up to ₹75 lakh (the three bands on a slip: UP TO ₹30 LAKH 90% · ₹30-75 LAKH 80% · ABOVE ₹75 LAKH 75%; RBI ·
  CREDIT FACILITIES DIRECTIONS · UPDATED 1 OCT 2026); ≥ ₹62.5 LAKH home = ₹50 LAKH + ≥ ₹12.5 LAKH; STAMP DUTY AND
  REGISTRATION ON TOP · NOT COUNTED IN THE HOME'S COST (RBI). P02 (housing under construction, CC0) may sit here with its
  credit line.
- 2E/2F (38) a tread that wobbles (floating); NEXT: III · WHO MOVES YOUR RATE; arrow out LEFT.

**III · WHO MOVES YOUR RATE** (lines 39-51, row 3, y 6,000, RIGHT) — BUILT in stage 2 (STATE.md "What chapter 3 contains"; the repo line shows 4.00% to 4 May 2022, its READ step to 4.40% and 6.50% from 8 Feb 2023, with NO line in between); the plan as written:
- 3A (39-40) THE RBI: P01 (the RBI building, CC BY 4.0, credit beside it) or a drawn repo dial; EXTERNAL BENCHMARK RULE ·
  RBI · 4 SEP 2019 · NEW FLOATING-RATE RETAIL LOANS OF BANKS FROM 1 OCT 2019 (commercial banks; HFCs / NBFCs use their own
  benchmarks: say so small).
- 3B (41-43) the allowed benchmarks on slips (REPO · 3-MONTH T-BILL · 6-MONTH T-BILL · OTHER FBIL); YOUR RATE = BENCHMARK +
  SPREAD (two stacked inlays); R3 RECREATION: "The interest rate under external benchmark shall be reset at least once in three
  months." (RBI, 4 Sep 2019).
- 3C (44-46) THE STEP LINES from 0 (or a labelled broken axis): repo 4.00 (to May 2022) -> 6.50 (8 FEB 2023); +2.5 POINTS IN 9
  MONTHS; SBI's EBLR 6.65 -> 9.15 (+2.5; SBI · EBLR HISTORY), 2.65 above (COMPUTED). Steps never show an in-between value
  (a StepRack / StepTxt that jumps).
- 3D (47-50) one step on the example (ILLUSTRATION, from EMI 1): two levers: EMI (a tread that widens) or tenure (treads added
  to the stair): +25 BP +₹794 OR +12.4 MONTHS; +50 BP +₹1,595 OR +27.2 MONTHS; −50 BP −₹1,569 OR −20 MONTHS ("rates fall too").
- 3E/3F (51) BIGGER EMI OR LONGER LOAN: WHO DECIDES? (no answer yet); NEXT: IV; arrow out RIGHT.

**IV · THE TENURE-CREEP TRAP** (lines 52-65, row 4, y 9,000, LEFT) — stage 3. Pays OPEN QUESTION B.
- 4A (52-54) the 2022-23 ILLUSTRATION with `F.ASSUME_SHOCK` on screen: 6.75%, EMI ₹38,018; +2.5 to 9.25% after 12 EMIs; EMI 13:
  ₹37,598 OF ₹38,018 IS INTEREST (a tread almost all red-oxide).
- 4B (55-58) THE STAIR KEEPS GOING DOWN: 599 treads (about 50 flights) running off the station and down the well (the flight
  extends past the railing); ₹1.78 CRORE vs ₹41.2 LAKH (bars on one scale); above 9.35% the EMI no longer covers the interest
  (a tread that is ALL red: never ends; negative amortisation, which the RBI's rules forbid). ARITHMETIC ONLY · LENDERS CAP
  TENURE BY POLICY.
- 4C (59-60) R4 RECREATION: the RBI, 10 Aug 2023: "...several instances of unreasonable elongation of tenor of floating rate
  loans by lenders without proper consent and communication to the borrowers." (marked on its last words); **answer B**: a NEW
  `TiedFile(..., "B", ..., open_t=...)` opened (1B's three stay tied).
- 4D (61-64) THE 2023 RULES (18 AUG 2023 · ALL LOANS BY 31 DEC 2023): TOLD AT SANCTION AND AT EVERY INCREASE · CHOOSE: HIGHER
  EMI · LONGER TENURE · A MIX · PREPAY ANY TIME · NO NEGATIVE AMORTISATION · QUARTERLY STATEMENT WITH EMIs LEFT · FIXED-RATE
  SWITCH: AT THE LENDER'S OPTION SINCE 1 OCT 2025 (slips lit one by one; rule 5: never the spoken wording).
- 4E/4F (65) NEXT: V; arrow out LEFT.

**V · PAYING EARLY** (lines 66-75, row 5, y 12,000, RIGHT) — stage 3. The VOICE says no year here (VI starts in 2025): dates on
screen only.
- 5A (66-67) the rules as a dated run of slips: 5 JUN 2012 · BANKS · FLOATING-RATE HOME LOANS; 7 MAY 2014 · ALL FLOATING-RATE
  TERM LOANS TO INDIVIDUALS; 2 AUG 2019 · NON-BUSINESS (R5 RECREATION may quote the 7 May 2014 sentence). Never "free" without
  "floating-rate".
- 5B (68-69) DIRECTIONS · 2 JUL 2025 · LOANS SANCTIONED OR RENEWED FROM 1 JAN 2026: BANKS, CO-OP BANKS, NBFCs INCL. HFCs · ANY
  SOURCE OF MONEY · NO LOCK-IN; FIXED-RATE LOANS: THE LENDER'S POLICY.
- 5C (70-72) THE RACE IN REVERSE: 1F's stair returns; after EMI 60 (₹44.06 LAKH OWED) ₹5 LAKH paid in: a run of 36 treads lifts
  out of the stair (keep the EMI: 204 treads); ₹10.7 LAKH LESS INTEREST.
- 5D (73-74) keep the end date: every remaining tread gets narrower (EMI −₹4,924 to ₹38,467); ₹3.9 LAKH SAVED; two balance
  curves vs the original; A TRADE-OFF · NOT ADVICE (an emergency fund, a costlier debt).
- 5E/5F (75) NEXT: VI; arrow out RIGHT.

**VI · ONE RISE, TWO PRICES · TAX · HABITS** (lines 76-92, row 6, y 15,000, LEFT) — stage 4. Pays OPEN QUESTION C.
- 6A (76-77) the repo path from 0: 2025's four cuts (7 FEB, 9 APR, 6 JUN, 5 DEC: 6.50 -> 5.25, −1.25) and 2026's two rises (7 OCT
  5.50, 4 DEC 6.00): 6.00% `F.SRC_REPO`; SBI's EBLR 8.65% (`F.SRC_SBI`), 6-11 days after each repo move (COMPUTED, 2023-2026
  only); the card range 8.00%-9.30% (`F.SRC_SBI`) as a band.
- 6B (78-81) the example, +0.75 from EMI 13: KEEP THE EMI: 39 treads added (279 in all), +₹16.6 LAKH; RAISE IT ₹2,321 (to
  ₹45,712): same 240 treads, +₹5.3 LAKH; × MORE THAN 3; **answer C**: a NEW TiedFile C opened.
- 6C (82-86) tax as dated facts (`F.SRC_TAX`): SECTION 22 (FORMERLY 24(b)): ₹2,00,000 A YEAR ON A SELF-OCCUPIED HOME (₹30,000
  IF THE CONDITIONS ARE NOT MET); year-1 interest ₹4.21 LAKH = 2.1× THE CAP; SECTION 123 + SCHEDULE XV (FORMERLY 80C): ₹1,50,000
  SHARED; SECTION 202 · THE DEFAULT REGIME: NEITHER. No regime advice, no rupee savings.
- 6D (87) THE 100-CELL SQUARE: all bank credit ₹229.9 lakh crore; about 15 cells = housing ₹34.92 LAKH CRORE (`F.SRC_CREDIT`;
  "ABOUT 15%": different RBI returns); +11.5% IN A YEAR.
- 6E/6F (88-92) HABITS, NOT ADVICE: a generic KFS form (R6, ILLUSTRATION: "Total Interest Amount to be charged during the entire
  tenor of the loan" with the example's ₹54.1 lakh); BENCHMARK · SPREAD · RESET DATES; ASK IN WRITING: EMI OR TENURE?; THE
  QUARTERLY STATEMENT: EMIs LEFT; HOW WILL A PREPAYMENT BE APPLIED?; `F.EDUCATION` + `F.NO_LENDER` in the world; the arrow out
  LEFT; Veil at E(92) + 0.1.

## The finale and the end screen (stage 4: `chapters/finale.py`; the placeholder already parks the world)

- Line 92's 3.0 s gap: the turn onto U6, then ONE zoom about a fixed point to the whole stairwell at `ctx.Z_END`, centred at
  `ctx.END_AT` (6-54 % across, 20-56 % down). Line 93: 1A's two bars (₹50 LAKH · ₹1.04 CRORE) recalled big, left of 54 %;
  line 94: the three levers between them (RATE · TENURE · PAYING EARLY), each a small object (a rate dial, a flight, a lifted
  run of treads). Closing rows `F.EDUCATION` / `F.NO_LENDER` / ILLUSTRATION · COMPUTED left of 54 %.
- **End screen**: `meta.json` `end_screen` = the last 16 s from L(93) - 0.4: nothing fixed in the right 40 %; keep every
  closing text left of about 54 %.
