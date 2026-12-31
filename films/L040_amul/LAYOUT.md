# L040_amul · LAYOUT (read STATE.md first)

## The world: THE OTLA AT DAWN

A Gujarati village milk society's collection yard seen from STRAIGHT ABOVE at first light. Six long raised **OTLA**
platforms (the plinth in front of a Gujarati village house or society office where farmers bring their cans) of hand-smoothed
**lipan**: clay-and-dung plaster, warm brown, mottled where it dried, with the arcs of the hand that smoothed it and a few
hairline cracks (`items.clay_tex`). One platform per chapter (rows go DOWN; odd rows run left -> right, even rows right ->
left). Both long edges carry a **lime-washed border band** (chipped here and there) and the platform's low step throws a long
shadow onto a dark **CART TRACK** of packed earth with two wheel ruts and grit between the platforms (the bottom of the frame
at the station zoom: the burned captions sit on the dark track). Between the stations, on the clay: three generic aluminium
cans set upside down to dry with water rings, a brass lota and a steel tumbler on a folded indigo cloth, a coil of jute rope,
a wooden hand-cart with two cans (`OtlaBoard._prop`). At each row's end: a painted **INDIGO TIN SIGNBOARD** in a wooden frame
(J boards: the chapter's numeral, title and sub in lime white; the numeral starts worn and is **repainted NEEL** as its chapter
starts, `NumeralLit`) and a black **SLATE** (U slates: the payoff **chalked** as the chapter ends, `PayoffSlate`). A low
**dawn sun from the east (the upper LEFT)** throws long soft shadows to the right; **neem-leaf shadows** drift slowly over the
clay (`DawnLight`). Each station sits on a fresher coat of plaster with its code (1A ... 6F) painted small at the bottom left.

Nothing on the board is a logo, a mascot, an ad or a brand livery; every can is generic aluminium (no name, no colours). No
photo was available in stage 1 (Wikimedia answered 429 to every file, Openverse was throttled): the world is drawn.

New for the channel (checked against `films/*/STATE.md` and `pipeline/briefs/looks_used.txt`, the Short looks and the long-film
list on line 45): no film used a lipan clay platform, a cart track, aluminium milk cans, indigo tin signboards, slates, neem
shadows, Baloo Bhai 2 / Hind Vadodara / Rasa, or neel. (L034 Kota stone + steel tiffins + orange; L036 concrete roofs + blue
water; L038 a conveyor from above (no conveyor spine here: the rows are platforms, not a line); L039 white cotton + peacock;
Short 180 red-oxide floor + rice-flour type + turmeric; 098 kraft carton inks: all different. Type here is brush-painted lime
on clay, on cream receipt chits, on tin and on slate - not poured powder.)

**THE UNIT: ONE CAN = 250 LITRES** - the whole day of June 1948 (about 250 litres, two village societies). **ONE POOL =
10,000 CANS** - an Olympic pool, 50 × 25 × 2 m = 25 lakh litres. Say the unit on every station that counts milk
(`F.UNIT_CAN`, `F.UNIT_POOL`). The hook is TRUE SCALE as AREA at a pool's 2 m depth (one can's 250 litres = a 0.354 m square;
`F.TRUE_SCALE_NOTE`): 1 can -> 10 -> 100 -> 1,000 -> 10,000 = 1 pool -> 12.4 pools (×1,24,000). End of 1948 = 20 cans; a
society today ≈ 6.8 cans (1,700 L); GCMMF's day = 12.4 pools; the Kaira union alone ≈ 1.9 pools (4.84 M L, if a stage uses
it). National milk is in TONNES (a different measure): never drawn in cans or pools without the COMPUTED 1.03 kg/L note
(allowed only for the one share-of-India line, 5D).

**ONE accent: NEEL** (`ACC` (142, 198, 252): the light indigo-blue of a lime-and-indigo wall wash): the key figure, the
mark (rings, arrows, underlines, pings), the repainted J numeral, the lane-rope floats of the pools. Type on cream chits uses
the deep neel-indigo `ACC_DK`. Lime white `FINK` = type painted on the clay; `FMUTE` = small notes; `GHOST` = an unlit painted
label. Aluminium, brass, indigo tin, slate and wood are materials, never meaning; milk white is milk.

**Objects** (physical things that move and change; chits only for labels and sources):
- `draw_can` / `CanGrid` (keys [(t, n)]: cans arrive in a quick wave; the figure is a separate `ctx.Land`), `CanZoom` (the
  true-scale pull-back; `speck_xy`, `pool_rect`, `grid_rect`), `SealedCan` (an OPEN QUESTION: wire seal + tag letter;
  `open_t` cuts the wire and slides the lid off: milk inside), `MilkRoute` (a lime route with milk drops; `stop_t` freezes the
  flow), `Barrier` (a bamboo pole drops across a route), `DayChits` (day chits flip in a wave), `RubberStamp`, `Spill`,
  `HandPrints`, `Buffalo`, `TestBottle` (butyrometer), `Spanner`, `AidCrate`, `TinSign`, `Pin` (a brass-headed nail).
- `Chit` (a cream receipt chit held by a pebble: title pale from arrival, subs lit on their word; (x, y) = LEFT-CENTRE),
  `Paint` (lime brush type on the clay; `ghost=True` only for labels without figures), `LitTxt`, `RecCard` (a typed
  RECREATION card in Rasa: real words only; `RecCard.need_h(n, size)` gives the height), `kit.Txt` for notes.
- Marks: `Ring`, `Ping`, `Bracket`, `Rule`, `Arrow` (neel or lime), `Veil` (an old station sinks back), `Flash`,
  `PayoffSlate`, `NumeralLit`, `type_fade`, `Disclaimer` (frame-fixed, hidden).

**Type** (`fonts/LICENSES.txt`, all OFL; the Gujarati members of their families): `fig` Baloo Bhai 2 ExtraBold (hero
figures; caps 0.61; ₹ ≈ × · – → ½ ⅓), `head` Baloo Bhai 2 Bold (headings, boards, the question; caps 0.63), `cond` /
`condb` / `label` Hind Vadodara SemiBold / Bold (labels, notes, chits; caps 0.67; ₹ ≈ × · – ½; NO → ⅓: write "TO", use
`items.Arrow`), `labelm` Hind Vadodara Medium, `serif` / `serifb` Rasa Medium / Bold (RECREATION cards; caps 0.58).
Minimum sizes at the hold zoom (0.9105; 1 world px ≈ 0.455 px at 1080p): Hind ≥ 66 (20 px caps; use 70-84 for notes),
Baloo fig ≥ 72, head ≥ 70 (headings 110-150, hero figures 130-260), Rasa ≥ 76 (RecCard size 76).

## Geometry (world px; a 16:9 frame at zoom z shows 3840/z x 2160/z)

- Row r (= chapter r) at y = (r - 1) x 3,000. Stations c = 0..5 at x = c x 5,400. Odd chapters travel RIGHT (station A
  at x = 0), even chapters LEFT (station A at x = 27,000): `ctx.st(ch, k)` gives the k-th station in VISITING order.
- A station's content box: x ± 1,830, y - 800 .. y + 780 (3,660 x 1,580); its fresher plaster x ± 1,900, y - 860 .. y + 840.
  The platform's clay: y - 1,150 .. y + 960 (lime bands 70 px along both edges); the cart track y + 960 .. y + 1,850
  (`ctx.wood_y(ch)` = y + 1,405, the turn crosses it).
- Hold zoom **0.9105** (`ctx.frame(t, x, y, zoom=0.9105)` puts the box centre 42 % down): the frame shows y - 996 ..
  y + 1,376; the 74 % line is y + 759 (nothing readable below it), the 80 % line y + 901 (the caption mask `BoardBand` top
  0.80; the lime band and the dark track below it); 5 % side margins at x ± 1,898; 7 % top at y - 830.
- J boards / U slates (3,600 x 1,500) in the end bays at x = -5,400 (`X_LEFT`) and x = 32,400 (`X_RIGHT`): chapter n's U slate
  at the END of its row, n+1's J board right below it at the START of the next row. The platforms reach x = -8,100 .. 35,100;
  the world `EXTENT` = (-9,600, -2,450, 36,600, 17,805) (dark earth beyond).
- Final composition (`ctx.Z_END` ≈ 0.0391): the whole yard in the left 54 % of the frame (centre at 30 % / 38 %), above the
  captions; the right 40 % is the dark earth beyond the yard (the YouTube end screen's space).

## The turns (scene.py owns them; in each chapter's 2.8 s pause)

At E(last) + 0.30 the chapter's payoff is chalked onto its U slate (kicker / line / neel accent line, a small shake); the
camera holds it (E + 0.55 .. E + 1.10, zoom 0.62), glides DOWN across the cart track (zoom 0.46 at the middle) to the next J
board, holds it (L - 0.45 .. L - 0.10) while its numeral is repainted neel at L - 0.30; then the chapter's first key at
L + 0.35 .. 0.55. Payoff texts are `F.PAYOFF` drafts (a later stage may override one with `PAYOFF_OVERRIDE` in its own facts
block; check rule 5 against the NEXT line only if the slate is still on screen then).

## Stations, per chapter (chapter I BUILT; II-VI a PLAN for stages 2-4: refine freely, keep the loops and callbacks)

**I · THE MIDDLEMAN PROBLEM** (lines 1-23, row 1, RIGHT) — built, see STATE.md "What chapter I contains".
1A hook (true-scale pull-back, 12.4 pools) · 1B many hands + three sealed cans · 1C Bombay's milk 1945 (map, chain,
NOT FIXED) · 1D Samarkha and the strike (the route stops, 15 day chits) · 1E accepted / registered / founding chairman ·
1F June 1948 one can -> Dec 1948 twenty cans, ×20, the spill (NEXT: II).

**II · THE WINTER FLOOD** (lines 24-38, row 2, y 3,000, LEFT, stations from x = 27,000) — stage 2. Pays OPEN QUESTION A.
- 2A (24-25) the engineer arrives: a name chit (VERGHESE KURIEN · ENGINEER · ANAND FROM 13 MAY 1949 / MANAGER FROM APR 1950,
  LATER GENERAL MANAGER; no portrait, no honorific); a drawn government creamery building from above (generic).
- 2B (26-28) THE BUFFALO: `Buffalo`s; summer vs winter milk ON THE UNIT: a row of cans in summer vs 2.5 rows in winter
  (×2.5, Amul Dairy) - cans pile up; BY 1953 no regular market: cans overflow (`Spill`), the 1F spill callback.
- 2C (29-31) milk spoils, powder and butter keep (a fresh can vs a generic sack of powder and a block of butter); buffalo
  milk "unsuitable for spray-drying" (Amul Dairy's words on a RECREATION card); a name chit H. M. DALAYA · DAIRY
  TECHNOLOGIST · 1921–2004; a drawn spray-dryer (a tall cone from above with a spray ring; ILLUSTRATION).
- 2D (32-34) three crates of help that open (UNICEF · NEW ZEALAND (COLOMBO PLAN) · FAO TECHNICAL AID); ₹50 LAKH PLANT;
  MON 31 OCT 1955; "AMUL SAYS" first in the world (attributed).
- 2E (35-36) the winter cans now go into the dryer (the pile empties into sacks): milk taken all year, steadier prices; the
  name AMUL painted in lime (from Sanskrit 'amulya' = priceless) - never the logo, never the brand colours.
- 2F (37-38) Kurien's SNF-surplus line on a RECREATION card; **answer A**: a NEW `SealedCan(x, y, 150, t_in, "A",
  lit_t=..., open_t=t_answer)` whose wire is cut and lid slid off on the answer, ringed (1B's three cans stay sealed:
  `ctx.loops`); NEXT: III; the arrow out LEFT.

**III · THE ANAND PATTERN** (lines 39-51, row 3, y 6,000, RIGHT) — stage 2. Pays OPEN QUESTION B (part 1).
- 3A (39-40) who owns what: a member's passbook (a share) and the daily can at a society counter.
- 3B (41-43) the fat test (`TestBottle`) and a payment chit PAID ON FAT + SOLIDS OTHER THAN FAT; the year-end bonus BY
  MILK POURED; open to all, one member one vote (NDDB, Amul Dairy, Kurien 2004) - rule 5: not the spoken words.
- 3C (44-45) the district union (processing, feed, vet care, breeding) and the state federation (one brand): the tiers as
  physical objects joined by milk routes (society counter -> union tank -> federation depot), money flowing back.
- 3D (46-48) who runs it: elected boards -> hired professionals; Kurien's "They can hire me, they can fire me." and "first
  find a Bombay" on RECREATION cards (his May 2004 words).
- 3E (49-50) THE PYRAMID WITH REAL COUNTS (numbers big, areas NOT to scale, said so): 36 LAKH FARMERS (FY2025-26 · GCMMF ·
  5 APR 2026) · ≈ 18,600 VILLAGE SOCIETIES (AMUL.COM · READ 31 DEC 2026) · 18 UNIONS · 1 FEDERATION; per society ≈ 194
  farmers and ≈ 1,700 L a day = 6.8 cans on the unit (AVERAGES · COMPUTED).
- 3F (51) hand-off (NEXT: IV).

**IV · OPERATION FLOOD** (lines 52-68, row 4, y 9,000, LEFT) — stage 3.
- 4A (52-53) 1964: the government decides to copy it (nobody named); NDDB · 1965 · ANAND.
- 4B (54-55) India's milk in MILLION TONNES (bars on a 0-260 axis spaced by real years; 21.2 in 1968-69 first) and glasses
  to scale (124 g in 1950-51 -> 107 g in 1970; "consumption" in the sources: label it).
- 4C (56-59) the trick: sacks of skimmed milk powder and drums of butter oil (generic, labelled GIFTED BY THE EEC VIA THE
  WFP) sold in the cities; the money becomes dairies in 18 milksheds linked to Delhi, Mumbai, Kolkata, Chennai (a map of India:
  `make_map.py`); Kurien's pump-priming words on a RECREATION card.
- 4D (60-62) 1973: six unions -> GCMMF (₹121 CRORE first-year sales, GCMMF's 2023 statement); the union ladder 6 -> 12 (2006)
  -> 18 (2023-26); World Bank loans; village co-operatives 13,300 -> 34,500 -> 72,500 (≈ 73,000 by 1996); ≈ ₹1,700 crore.
- 4E (63-66) growth under 1% -> over 4% a year (World Bank, 1998); largest producer since 1998 (PIB); the 2025-26 bar 253.81
  MILLION TONNES (BAHS 2026 · RELEASED 26 NOV 2026), Operation Flood shaded, ×12 (COMPUTED); all of 1968-69's milk in ≈ 30
  days now (COMPUTED).
- 4F (67-68) glasses: 492 G A DAY vs WORLD 333 G (DAHD, Dec 2026) · AVAILABILITY, NOT WHAT EACH PERSON DRINKS; hand-off.

**V · AMUL TODAY** (lines 69-77, row 5, y 12,000, RIGHT) — stage 3. Pays OPEN QUESTION B (part 2). The Short 098's figures
appear here only, briefly, never its jugs, cans-as-farmers drawing, "about a third elsewhere" bar or lesson line.
- 5A (69-71) FY2025-26 · GCMMF · 5 APR 2026 first; GCMMF'S OWN SALES ₹73,450 CRORE (+11.4%) and AMUL BRAND (GCMMF + UNIONS):
  OVER ₹1 LAKH CRORE · OVER $10 BILLION - two measures, two labels, never one line.
- 5B (72-73) 36 LAKH FARMERS · 18 UNIONS · 3.1 CRORE L A DAY = 12.4 POOLS (1A's pools return); turnover 1973 vs FY2025-26 in
  2025 rupees: ≈ ₹4,780 crore vs ₹73,450 crore = ≈ 15× AFTER INFLATION (COMPUTED · CPI, WORLD BANK).
- 5C (74-75) one bar of 100 with 80 in the farmers' colour: GCMMF SAYS 80% OF CONSUMER REVENUE GOES BACK TO FARMERS (GCMMF
  STATEMENT · 11 NOV 2026) · ITS OWN FIGURE · NOT AN AUDIT; **answer B**: a NEW `SealedCan` B opened.
- 5D (76) twenty pools (or twenty drops) with ONE lit: ≈ 1 LITRE IN 20 OF INDIA'S MILK (COMPUTED · APPROXIMATE).
- 5E/5F (77) hand-off (NEXT: VI).

**VI · WHY IT WORKED, AND ITS LIMITS** (lines 78-93, row 6, y 15,000, LEFT) — stage 4. Pays OPEN QUESTION C.
- 6A (78-79) why it worked: 1C's chain redrawn without the middlemen (the farmers own every step to the customer); the dryer,
  one brand, an elected board.
- 6B (80-81) outside money at both moments (the 1955 crates, the Operation Flood sacks); SHELTERED FROM GLOBAL COMPETITION
  (Narayanan, 2 Dec 2019, her words).
- 6C (82-84) copies struggled: STATE INTERFERENCE (World Bank OED, 1998), POLITICS, CULTURE, CASTE (Narayanan, 2019); THE
  BURDEN ON WOMEN; "BEHAVE LIKE MULTINATIONALS" (observers she cites; 2015 Andhra Pradesh) - each attributed and dated;
  **answer C**: a NEW `SealedCan` C opened.
- 6D (85-87) 20 MAR 2006 (UNI): a majority of the board moved against him; he resigned (dated facts only); Dec 2026: price per
  kg fat ₹875 -> ₹895 (+2.3%) vs a 70 kg feed bag ₹1,720 -> ₹1,920 (+11.6%) · AS REPORTED · ONE UNION, ONE MONTH.
- 6E (88) "Operation Flood is not an all purpose poverty removal program." (1987) on a RECREATION card.
- 6F (89-93) FOR EDUCATION ONLY · AMUL IS A CO-OPERATIVE, NOT A LISTED COMPANY (in the world); four lessons as objects (rule
  5: not the spoken words); the turn to U6.

## The finale and the end screen (stage 4: `chapters/finale.py`; now a placeholder in scene.py)

- Line 93's 3.0 s gap is the turn onto U6 and the lift-off: ONE zoom about a fixed point to the whole yard at `ctx.Z_END`,
  centred at `ctx.END_AT` (6-54 % across, 20-56 % down). Lines 94-95 are spoken over the whole yard: 1A's ONE CAN beside the
  12.4 POOLS glow (callback): "1948: 2 VILLAGE SOCIETIES" and "TODAY: ≈ 18,600 VILLAGE SOCIETIES · AMUL.COM · READ 31 DEC
  2026" (`F.SF_1948`, `F.SF_TODAY`), big enough to read in the whole-yard view, LEFT of 54 %.
- **End screen**: `meta.json` `end_screen` = the last 16 s from L(94) - 0.4. From then nothing (no fixed overlay, no closing
  row, no caption) may enter the right 40 % of the frame; keep every closing text left of about 54 % of the width.
  Closing rows (`F.END_ROWS`): FOR EDUCATION ONLY · AMUL IS A CO-OPERATIVE, NOT A LISTED COMPANY / ALL ₹ FIGURES NOMINAL UNLESS
  MARKED COMPUTED.
