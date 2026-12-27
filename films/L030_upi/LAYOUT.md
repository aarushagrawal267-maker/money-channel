# L030_upi: the master board plan

"How India's UPI Works: 800 Million Payments a Day". 16:9 long film, 1920x1080, 102 lines, 6 takes = 6 build chapters
+ a finale (lines 101-102, inside take 6). A new topic; every number lives in `facts.py` (the research file's constants,
derived values and asserts copied verbatim as the MODEL BLOCK, plus the stage-1 FILM BLOCK). The coordinates below are
the ones `scene.py` computes (`ctx.*`); do not re-derive them. Line times: `beats.md` / `ctx.L(i)`; the chapter table with
times is in `STATE.md`.

## One look, one world, one accent

- **Look: THE EXCHANGE** (custom: `scene.LOOK` = the engine's `charcoal` finish under one lamp in a dark hall: grade
  (1.03, 1.0, 0.97), grain 0.025, glow 0.16 (the lamps bloom a little), vignette 0.62, curve 0.12, dim near-black; the
  board is `items.ExchangeBoard`; the engine's tiled board is removed). Photos graded **`natural`**. Why this world: the
  story is about a SWITCH. UPI lets any app reach any bank through one shared exchange (NPCI), and a payment that goes
  through is a lamp lighting on a board: an old telephone exchange is that idea made physical, and its lamp fields are a
  natural unit for counts. Not used before: the long films were night (L018), charcoal (L019), a blueprint track (L020),
  a paper ledger (L021), a snowfield (L022), a film strip on a light table (L023), a copper penny (L024), a green circuit
  board (L025), a quilt (L026), a site model (L027), a leather pattern bench (L028) and a pump-room control wall (L029);
  `pipeline/briefs/looks_used.txt` and every `films/*/STATE.md` / `LAYOUT.md` were grepped for switchboard / telephone
  exchange / jack: nothing. The related films are a teal shop counter at night (103, UPI free), a lattice telecom tower in
  rain (139, Jio) and a flower-market stall (151): no material repeats (no shop counter, no tower, no marigolds, no LED
  boards, no tube lights or shutters as in 134).
- **The world: a 1970s telephone-exchange SWITCHBOARD seen face-on**, lit by one lamp (the spotlight): a long cabinet of
  oiled **TEAK** (vertical grain, a moulded frame) on a dark distempered wall (`WALL`: the end screen's right side). Its
  face is black **BAKELITE** filled with **JACK FIELDS**: in every 120 x 150 cell an opal lamp cap over a brass-ringed jack,
  an ivory designation strip with grey writing under every row (`jack_tex`, tiled with `drawImageRect`), chrome dividers
  between sections every 2700 px. Between the positions, generic exchange hardware (`FILLER_KINDS`): hanging patch cords
  with brass plugs, lever-key strips, an operator's rotary dial, a bell, a bank of call meters, card holders, a fuse panel.
  No maker's name anywhere.
- **The board is alive: `ExchangeBoard.glow(t)`** = the share of jack-field lamps lit at a moment, each lamp lighting in its
  own random slots (deterministic). It follows the story (`ctx.glow_keys`, stage 1's plan in `scene.py`): a blaze (0.42) at
  frame 0, nearly dark (0.012) from "Ten years ago" (line 10), a few lamps in chapter II (0.006-0.02), a jump after 8 Nov
  2016 in III (to 0.10), rising with the curve in IV (to 0.45), a blaze in V-VI and the finale (0.45-0.55). Chapters add
  keys inside their own time only (`ctx.glow_keys.append((t, g))`). Idea for VI: a dip to 0 for half a second on the
  outages line ("disrupted").
- **Stations = POSITIONS** (an operator's position): satin black Bakelite faces (3800 x 1760; content box 3600 x 1600) in
  a chrome rim with four screws and an ivory plate POSITION 1A ... 6F. **Ivory type (`INK`) on them; notes `MUTE`; unlit
  things `DIMTXT` / `GHOST`.** Light objects (ivory designation strips, plates, dials, the directory card) carry black
  type (`PRINT`), the accent as type on ivory is `LAMP_DEEP`.
- **The path = THE TRUNK LINE**: a chrome rail with a dark channel and a row of opal lamp caps (every 150 px), 1230 px under
  each row (under the burned captions at the position zoom), turning 2300 px beyond the sign columns. **Behind the camera
  its lamps LIGHT GREEN** (`ExchangeBoard.lit_s(t)`, sampled from the camera path: nothing to key by hand), a bright lead
  lamp flickering ahead of the front while the camera glides; far away a green line. At the end the whole line is lit.
- **Signs at the row ends: ivory enamel in a teak surround.** J signs carry the numeral, title and sub in black (the numeral
  repainted green when the chapter starts: `LabelLit`); U signs are covered by a **black Bakelite DROP SHUTTER** engraved
  CALL (an exchange's call indicator): at the chapter's end it jiggles and falls on its hinge (`DropMark`), leaving the
  payoff in black with its key line in green.
- **Accent: GREEN** `LAMP = (74, 232, 142)` (hot centre `LAMP_HI`, type on ivory `LAMP_DEEP = (0, 112, 62)`) = a lit lamp
  = a payment that went through (UPI apps show green on success), the key figure of a line, rings, loops, arrows, tags,
  the trunk line. Chosen over amber/saffron on purpose: India-first audience, no colour that reads as a party's. No other
  accent (ivory lamps `(214, 206, 186)` are used for cash / card uses in 1D: a neutral, not an accent).
- **The unit: ONE LAMP = one unit, said on every position that counts with lamps** (`LampField`; lamps compared side by
  side share ONE pitch: one scale): 1A one lamp = 1% of digital payments; 1B **ONE LAMP = 1 LAKH** (13.86 card machines vs
  8,855 QR codes, one field 115 x 77); 1C one lamp a year; 1D **ONE LAMP = 10 CRORE** debit-card uses (80.7 vs 11.7) and one
  lamp = one card transaction a person (6.7 vs 14.4); IV **`F.UNIT_MONTH` ONE LAMP = 10 CRORE PAYMENTS A MONTH** (the curve
  from the real monthly values, `F.CURVE_LAMPS`: Oct 2026 = 254.7 lamps, Dec 2016 = 0.02 of one); V **`F.UNIT_RS` ONE LAMP
  = ₹100 CRORE** (the ₹20,000 crore cost = 200 lamps vs the ₹2,000 crore budget = 20 lamps; payouts 13.9 / 22.1 / 36.3).
- **Type**: `cond` = **Teko SemiBold** (ITF; caps and lower case; it HAS ₹ ≈ − – · × ÷ %; NO → or ✓: `items.Arrow`,
  `items.Check`; cap height 0.636 em, so 86 world px at the position zoom = 24 px caps at 1080p: the floor), `mono` =
  **IBM Plex Mono Medium** (typed strips, the call meter's drums, recreated cards; has ₹ @), `hand` Homemade Apple, `serif`
  Liberation Serif. `fonts/LICENSES.txt`.
- **No logos drawn**: apps and banks are generic (APP / BANK) or named in plain type (PhonePe, Google Pay, BHIM); no UPI,
  NPCI, RuPay, BHIM, app or bank logo. Real photos may show logos (P01's terminal), credited. Recreations (a QR sticker, a
  phone screen, the directory card) are labelled RECREATION / EXAMPLE, generic, not scannable.

## Geometry (world px; a frame at zoom z shows 3840/z x 2160/z; position 1A = (0, 0))

- Rows: chapter n at `y = (n - 1) * 2700`. Columns: `x = c * 5400`, c = 0..5. **Odd chapters travel RIGHT** along their
  row (A at column 0), **even chapters LEFT** (A at column 5): `ctx.st(ch, k)`. Neighbouring positions are 5400 apart
  (1600 px of jack field and hardware between them) and 2700 apart between rows.
- `ctx.frame(t, x, y)` frames a position at zoom 0.899 with its content box between 6 % and 72 % of the height; the 74 %
  caption line is at `y + 841`. Keep type between `y - 770` and `y + 780` (type at least 7 % below the frame top),
  everything else 5 % inside the frame.
- Sign columns: `x = -5400` (J1, U2, J3, U4, J5, U6) and `x = 32,400` (U1, J2, U3, J4, U5, J6); signs 3400 x 1500 centred
  on the row's y. The trunk line: `ctx.seam_y(ch) = row y + 1230`.
- The board: `scene.EXTENT` (the sign columns plus 3600 px, the rows plus 2800 px); the teak cabinet is EXTENT inset 900,
  the Bakelite face inset 260 more; the legend card (ivory, black type: `F.LEGEND`) sits at the bottom-left under row 6.

## The camera path and the turns

Inside a chapter the camera follows the trunk line from position to position (5400 px, horizontal; a glide of about
1.0 s, motion-blurred; the lead lamp runs ahead, the lamps light behind). Arrive on a position about 0.45 s after its
first line starts (`frame(L(i) + 0.45, ...)`), hold with small drifts (zoom x 1.01-1.03, 4-14 px, roll -0.08..+0.1, the
lamp walking to each line's hero: `light=`), leave about 0.15 s before its last line ends. Push in where a detail is the
hero (1B pushes to zoom 1.14 on the 13.86 lamps of 2016, then pulls back as the field lights). Between chapters `scene.py`
owns the camera (the TURN, in the 2.8 s pause after every chapter's last line): the chapter's LAST key is at
`E(last) - 0.15`; the payoff is revealed on its U sign at `E(last) + 0.30` (`DropMark` + `Flash`: the shutter jiggles and
falls, the words appear, a soft flash and a small shake); the camera holds the sign `E + 0.55 .. E + 1.10` (zoom 0.62-0.63),
follows the trunk line DOWN round the corner to the next J sign and holds it `L(next) - 0.45 .. L(next) - 0.10` (zoom
0.60-0.61) while its numeral is repainted green (`L(next) - 0.30`); the chapter's FIRST key then lands on its position A at
`L(first) + 0.45 .. 0.55`. Chapter keys stay inside `[L(first) - 0.3, E(last) + 0.4]`. Every chapter ENDS with a green
`Arrow` out of position F along the trunk line (`ctx.along(ch)`).

## What each chapter puts on its positions (hero items; adjust freely, keep the facts)

Position k in VISITING order. `script.json` `hero` / `typed` say what each line shows (lines 18-102 carry this plan).
Every figure from `ctx.F` with its date and source on screen; facts land with `ctx.Land` (never a rolling number) or as
static text; lamp sweeps are pictures of the unit. Do not type what the voice says word for word (3+ words). No position
may arrive half-empty: lay it out on arrival (unlit lamps, dim `LitTxt`, pale `Plate`s and `Strip`s, `Land(spin_from=)`
question marks) and light things on their words. Vary the position types (stage 1 used: a hook with a big number, a call
meter and a 10 x 10 lamp square; a 115 x 77 lamp field with a photo; a year rail + five designation strips + a tag; a card
+ two lamp blocks + two lamp rows; two 24-hour dials + a number; a hub with cords and jacks).

**I · A CASH COUNTRY** (lines 1-17, row 1, RIGHT; BUILT in stage 1, see STATE.md). U1: I · A CASH COUNTRY / 2015-16: 87%
OF DEBIT-CARD USES WERE AT ATMS / ALL THAT YEAR'S IMPS ≈ 6.4 HOURS OF UPI TODAY.

**II · ONE ADDRESS FOR EVERY BANK** (lines 18-35, row 2, LEFT: 2A at x = 27,000 ... 2F at x = 0). 18 lines, ≈ 200 words.
- 2A (18-19): THE DIRECTORY CARD: an exchange directory card (RECREATION, typed in mono, generic) for `F.VPA_EXAMPLE`
  name@bank, slid into a chrome card holder on "address"; on "I-D" the "@bank" part lights green; a small note "AN EXAMPLE
  ADDRESS, NOT A REAL ONE".
- 2B (20-22): THE PATCHBOARD: five generic APP plugs left, six generic BANK jacks right, 1F's NPCI hub between (callback):
  cords patch app 3 -> bank 5, app 1 -> bank 2 ... on "any" (any to any); PAY (push) and REQUEST -> APPROVE (pull) as two
  arrows on "push" / "request" ([IMF25]); a plate INTEROPERABLE · IMF FINTECH NOTE 2025/004 (25 JUN 2025) on "word".
- 2C (23-25): WHERE THE MONEY SITS: a bank jack with its balance as lamps (the money stays there; the app is only a cord);
  one app plug with three cords to three bank jacks ("several"); TWO FACTORS: a generic phone outline + a PIN pad
  (RECREATION), each lighting on "phone" / "PIN" ([PIB26], [LS-FRAUD]).
- 2D (26-29): a QR sticker (RECREATION / EXAMPLE, a generic pattern, not scannable) on "scan"; "RUNS ON IMPS" with 1E's
  rail as a small dial (callback); INDIA STACK as three stacked ivory strips IDENTITY (AADHAAR) · PAYMENTS (UPI) · DATA
  ([IMF23]) lit on their words; a face outline (no person) -> PIN on "face" ([PIB26], 2025).
- 2E (30-32): THE LAUNCH: designation strips PILOT · 11 APR 2016 · 21 BANKS ([PIB26], [AIR-10Y]) and PUBLIC · 25 AUG 2016
  ([NPCI16]); 21 bank jacks light on "twenty-one"; FIRST MONTH ≈ 90,000 PAYMENTS (REPORTED, APPROXIMATE) as a lamp row (one
  lamp = 10,000: 9 lamps), barely a glow on the board (glow ≈ 0.006).
- 2F (33-35): a calendar strip 25 AUG -> 5 SEP 2016 = 11 DAYS (`F.JIO_DAYS`), JIO SERVICES FROM 5 SEP 2016 (RIL MEDIA RELEASE,
  2 SEP 2016); MOBILE DATA COST −90% (IMF WORKING PAPER 23/78) as a lamp bar 10 -> 1; then the date plate 8 NOV 2016
  (big, black on ivory) lights on "eighth" (the open loop); arrow out left.
- U2: II · ONE ADDRESS FOR EVERY BANK / ANY APP, ANY BANK, ONE ADDRESS / LIVE 25 AUG 2016 · 21 BANKS.

**III · THE SHOCK AND THE SPARK** (lines 36-48, row 3, RIGHT). 13 lines, ≈ 160 words. NO POLITICS: dated facts only, no
politician, no photo of identifiable people framed as victims.
- 3A (36-37): THE SHOCK: a 10 x 10 block of ivory lamps = the value of notes in circulation; on "eighty-six" 86 of them go
  dark at once (a breaker trips on the fuse panel beside it): ≈ 86% · 8 NOV 2016 · RBI ANNUAL REPORT 2016-17 (30 AUG 2017).
  The board's glow stays low. "It was called demonetisation": the word as a plain label (or not at all: it is spoken).
- 3B (38): 15.9 LAKH CARD MACHINES · NOV 2016 (`F.POS_NOV16_S`, RBI BULLETIN 10 JAN 2017) on 1B's scale (ONE LAMP = 1 LAKH:
  15.9 lamps, tiny; callback to 1B's field outline, unlit, for scale).
- 3C (39-40): the IMF's own words on a typed card (RECREATION of a quote): "sharply increased demand for non-cash payment
  forms" and "increasingly chose interoperable UPI" ([IMF25], 25 JUN 2025), highlighted in turn; the voice paraphrases
  (never type the voice's words).
- 3D (41-43): THE JUMP (ONE LAMP = 1 LAKH, REPORTED, APPROXIMATE): three lamp columns ≈ 3 LAKH (NOV 2016), ≈ 20 LAKH (DEC),
  ≈ 42 LAKH (JAN 2017) (`F.EARLY_S`; no decimals); BHIM APP · DEC 2016 (PIB) as a plain strip (no logo); glow keys rising.
- 3E (44): three strips light (callbacks): CHEAP DATA −90% (2F) · A PHONE (2C) · ONE ADDRESS (2A).
- 3F (45-48): THE RULE: two fee plates UPI ≤ 0.3% and DEBIT CARDS ≤ 0.9% (`F.OLD_MDR_S`, `F.DEBIT_MDR_S`, [PIB25]) struck to
  ZERO · FROM 1 JAN 2020 · PSS ACT S.10A, IT ACT S.269SU; PAYER ₹0 and SHOP ₹0 with green Checks on "pay" / "accept"; a green ?
  on "grow"; arrow out right.
- U3: III · THE SHOCK AND THE SPARK / 8 NOV 2016: ≈ 86% OF THE CASH WITHDRAWN / ZERO SHOP FEE BY LAW FROM JAN 2020.

**IV · THE CURVE** (lines 49-67, row 4, LEFT). 19 lines, ≈ 230 words: the film's climax.
- 4A (49-54): THE CURVE: lamp columns for every month in `F.MONTHLY` (x by date, Aug 2016 -> Nov 2026), height in lamps =
  `F.CURVE_LAMPS[k]` (ONE LAMP = 10 CRORE PAYMENTS A MONTH, one scale; RBI where it exists, REPORTED marks on SECOND months),
  lit left -> right as the voice passes each milestone; tags 1 BN · OCT 2019 · 38 MONTHS IN, 5 BN · MAR 2022, 10 BN · AUG
  2023, 20 BN · AUG 2025 (×1.89 IN TWO YEARS) on their words; small plates at their dates: ACI: 46% OF THE WORLD'S
  REAL-TIME PAYMENTS (2022), PAYNOW LINK · 21 FEB 2023 (MAS), ACI: 49% (2023) (`F.ACI_S`; ACI, not the IMF). The camera
  rides the curve left -> right (push-in along it), the board's glow rising with it.
- 4B (55-57): THE RECORD: OCT 2026 25.47 BILLION (REPORTED) and NOV 2026 24.72 BILLION · ₹31.13 LAKH CRORE (`F.NOV_VOL_S`,
  `F.NOV_VAL_S`); ≈ 824 MILLION A DAY (`F.PER_DAY_S`); 1A's call meter returns (callback: 9,500 a second).
- 4C (58-61): TEN YEARS IN ONE FIELD (ONE LAMP = 1 CRORE): FY 2016-17 = 1.79 lamps vs FY 2025-26 = 24,162 lamps (a field like
  1B), MORE THAN 13,000× (`F.FY_MULT_S`), value MORE THAN 4,000×; banks 21 -> 741 (jacks); 55.49 CRORE USERS SIGNED UP
  (JUN 2026, LOK SABHA REPLY) ≈ 40 PAYMENTS A MONTH EACH.
- 4D (62-64): SMALLER PAYMENTS: ≈ ₹3,900 (FY17) vs ≈ ₹1,260 (NOV 2026) as two lamp bars on one scale (one lamp = ₹100:
  38.8 vs 12.6); 86% OF SHOP PAYMENTS UNDER ₹500 (FY26, MINISTRY OF FINANCE, AS REPORTED) as a 100-lamp square; P03 (an
  Indian grocery store's shelves).
- 4E (65): BY COUNT vs BY VALUE: two 100-lamp squares, ≈ 86% (FY26 count) vs 9.7% (FY26 value, `F.VALUE_SHARE_S`); RTGS
  named in plain type.
- 4F (66-67): ELEVEN COUNTRIES (`F.COUNTRIES`, PIB 24 AUG 2026) as 11 jacks with plain names, lit; the bill returns: 1C's
  ₹ ? CRORE A YEAR plate (callback, the open loop); arrow out left.
- U4: IV · THE CURVE / NOV 2026: 24.72 BILLION PAYMENTS / MORE THAN 13,000× IN NINE YEARS.

**V · WHO PAYS FOR FREE** (lines 68-82, row 5, RIGHT). 15 lines, ≈ 200 words. ONE LAMP = ₹100 CRORE throughout.
- 5A (68-70): THE RUNNING COST: three strips SERVERS · FRAUD CHECKS · BANK SUPPORT; ₹20,000 CRORE A YEAR = 200 lamps
  (INDUSTRY ESTIMATE, CITED BY NPCI · MDR FAQ 15 SEP 2026); ≈ ₹55 CRORE A DAY (`F.COST_DAY_S`).
- 5B (71-73): THE INCENTIVE: payouts ₹1,389 / ₹2,210 / ₹3,631 CRORE (FY22-FY24, REPORTED: PIB CABINET RELEASE 19 MAR 2025)
  as lamp columns on the same scale; the 2024-25 scheme's split 80% · 10% (DECLINES < 0.75%) · 10% (UPTIME > 99.5%) [PIB25].
- 5C (74-75): ONE SCALE, THE BILL PAID OFF: 200 lamps (cost) vs 20 lamps (2026-27 budget ₹2,000 CRORE [BUD26]) = ABOUT A
  TENTH; the other 180 labelled BANKS AND PAYMENT COMPANIES ([PCI26]).
- 5D (76-77): wallet (PPI) shop payments above ₹2,000: up to 1.1% since 1 APR 2023 (NPCI CIRCULAR 24 MAR 2023, AS
  REPORTED), CUSTOMER ₹0.
- 5E (78-80): THE ANNOUNCED FEE (15 SEP 2026, NPCI MDR FAQ) as a designation card: 0.4% ABOVE ₹2,000 · CAP ₹300 · SMALL SHOPS
  EXEMPT · PAID BY THE SHOP; an example ₹5,000 -> ₹20 (`F.mdr`); then a STATUS plate **`F.FEE_STATUS_S`** (STATUS: ON HOLD ·
  AS OF 27 DEC 2026) on "hold". **The voice never says what happens next; the status is ON SCREEN ONLY.**
- 5F (81-82): MORE THAN 95% OF SHOP PAYMENTS ARE UP TO ₹2,000 (Q2) as a 100-lamp square, 95 green; arrow out right.
- U5: V · WHO PAYS FOR FREE / TO RUN: ≈ ₹20,000 CRORE A YEAR (INDUSTRY ESTIMATE) / SUPPORT: ₹2,000 CRORE, ABOUT A TENTH.

**VI · WHERE IT CAN CRACK** (lines 83-100, row 6, LEFT) + the finale (101-102). BUILT in stage 4 (`chapters/ch06.py`,
`chapters/finale.py`: read their docstrings and STATE.md "Done (stage 4)"; the plan below is kept for the record: 6E's
keys are thrown on "One" / "Two" / "Three" (the third as line 99 starts), P04 was dropped, 6D adds 4A's curve small).
- 6A (83-85): OUTAGES: a calendar strip 26 MAR · 2 APR · 12 APR 2025 (`F.OUTAGES_2025`, 17 DAYS); the board's lamps DIP to dark
  for half a second on "disrupted" (a glow key); source NEWS ON AIR / GREATER KASHMIR, 12 APR 2025 (NPCI's words are spoken:
  do not type them).
- 6B (86-90): FRAUD, IN PROPORTION: 17.25 LAKH CASES · ₹1,300 CRORE (FY 2025-26; MINISTRY OF FINANCE, LOK SABHA WRITTEN REPLY,
  21 DEC 2026, AS REPORTED); ≈ ₹4 PER ₹1 LAKH PAID as a long rail of 100 lamps (₹1,000 each) with a ₹4 sliver; four safeguard
  strips DEVICE BINDING · PIN · DAILY LIMITS · NPCI FRAUD MONITORING. Calm: no red, no alarm.
- 6C (91-94): CONCENTRATION: a 100-lamp square, PhonePe 45 lamps and Google Pay 32 lamps (plain type, REPORTED, NOV 2026,
  INC42 15 DEC 2026), a 30% CAP line across; ANNOUNCED NOV 2020; DEADLINES 31 DEC 2022 -> 31 DEC 2024 -> 31 DEC 2026
  (`F.CAP_DEADLINES`); **`F.CAP_STATUS_S` ON SCREEN ONLY**.
- 6D (95): growth: NOV 2025 20.47 BN vs NOV 2026 24.72 BN on 4A's scale, +21% (`F.YOY_S`).
- 6E (96-98): THREE LESSONS as three lever keys thrown on "One" / "Two" / "Three", each with a short label that is NOT the
  spoken line (e.g. WHO PAYS? · ₹1,260 A TIME · NAME FIRST).
- 6F (99-100): a generic phone (RECREATION, no app UI) showing PAYING: A NAME? with a PIN pad; RECEIVING: NO PIN; arrow out left.
- U6: VI · WHERE IT CAN CRACK / TWO APPS 77% · FRAUD ≈ ₹4 PER ₹1 LAKH / CHECK THE NAME BEFORE THE PIN.

## The finale and the end screen

Line 100's `gap_after` is 3.6 s: the turn onto U6 (revealed at `ctx.t_final`) and the lift-off. From `L(101) - 0.4`
(`meta.json` `end_screen`) the last 16.0 s: the camera pulls back until the whole switchboard sits LEFT of the middle
(its centre at `scene.END_AT` = 30.5 % across, 37 % down, zoom `Z_END`), about 6.5-54.5 % across; nothing enters the right
40 % (the plain dark wall: YouTube's end-screen elements go there). Lines 101-102 are spoken over it: give it life (the
whole board ablaze on "Now" (glow to 0.8), 1A's call meter glowing on "nine thousand"; the trunk line fully lit; on "run"
the board settles) and a closing line under the board (`F.DISCLAIMER`: FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT
AFFILIATED WITH NPCI OR ANY APP OR BANK), left of 56 %. The placeholder finale in `scene.py` already does the pull-back.

## Photos (`photos.json`; graded natural; credits in `credits.md`)

| id | file | shows | by | licence | used |
|---|---|---|---|---|---|
| P01 | card_payment_terminal | a card machine at a shop counter (real logos in a real photo) | JeepersMedia | CC BY 2.0 | 1B |
| P02 | credit_card_tap_terminal_hand | a card held to a terminal (no person identifiable) | rawpixel.com | CC0 | 3B |
| P03 | grocery_shelves_produce_crates | an Indian grocery store's shelves and vegetable crates | djanimal | CC BY 2.0 | 4D |
| (P04) | online_shopping_phone_cart | shopping on a phone (a Dutch shop's app on screen) | Robbert Noordzij | CC BY 2.0 | dropped in stage 4 (not used; out of photos.json) |
| P05 | india_vegetable_market | an Indian vegetable market under tin roofs | shankar s. | CC BY 2.0 | 1D, 4D |

Photos sit in a chrome `Bezel` (four screws) with a `Glint`, a short PHOTO: ... note under each. New photos (a UPI QR
sticker at an Indian shop, a street vendor with a QR code) could not be fetched in stage 1 (Openverse answered 429);
stage 2 may try once more with `tools/fetch_photo.py` (credit .json in the same format) or draw a RECREATION.
