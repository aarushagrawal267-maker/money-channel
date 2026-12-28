# L032_dhirubhai: LAYOUT (the world, the geometry, the stations, the turns, the finale)

Read STATE.md first (care rules, honesty rules, how a chapter is written). This file is the map.

## The look: THE THAAN (one bolt, from yarn to crude)

A merchant's long dark **teak counter** in a Mumbai cloth market, seen from **straight above** under a warm lamp (a warm
pool towards the top left, the counter's ends darker, a brass edge strip along its front and left edges). Across it lies
**ONE continuous bolt of cloth** (a *thaan*), unrolled from its **roll** at the top left and **folded flat** back and
forth in **six rows, one per chapter**. The camera travels along the bolt; the turns follow the folds down.

The bolt **changes material as the story moves back along the chain** (the chain as one material changing form):

| Row | Chapter | Material (items.material) | Why |
|---|---|---|---|
| 1 | I THE DESK | loose cotton **YARN**: a flat warp of cream threads, not woven | he traded yarn |
| 2 | II TRADER BECOMES MAKER | woven **SUITING**: a warm sand herringbone | Naroda: he made the cloth |
| 3 | III THE EQUITY CULT | **SHIRTING**: cool off-white poplin, fine grey-blue pinstripe | still a cloth company (1977-80s) |
| 4 | IV THE CHAIN | **POLYESTER** filament (station A), brushed **STEEL** (B: petrochemicals), the crude **PIPELINE** (C-F) | Patalganga, Hazira, Jamnagar |
| 5 | V THE OTHER SIDE | the **PIPELINE** (pale grey painted pipe seen from above, flanges and bolts at every station gap) | an oil-to-textiles group |
| 6 | VI WHAT TO COPY | the **PIPELINE**, ending in a cap past U6 (stage 4 may light its end) | what came after |

Between stations the material runs on with the **transverse creases** an unrolled bolt keeps (cloth rows), weld lines
(steel), **flanges with bolts** (pipe); row 4's material joins sit in its gaps (a crimped ferrule polyester -> steel at
x = 24,300, a flange steel -> pipe at x = 18,900). At the **folds** the bolt turns down in two diagonal creases; the
upper half of a fold run is the row's material, the lower half the next row's.

On the **counter strips between the rows** (1,000 px of teak) lie the merchant's things (scene.PROPS): a black rotary
**telephone** (1A: "care of a telephone number"), brass **shears**, triangles of **tailor's chalk**, **hanks of yarn**, a
glass of **cutting chai**, a brass **measuring rod**, polyester **cones**, a cast-iron **valve wheel**, a dish of polyester
**chips** (rows 4-6 get the industrial ones). They show in glides and pull-backs, not in the holds (they sit outside
the station content and under the caption band).

**THAAN TICKETS** at the row ends, on the bolt (3200 x 1500): **J** = a printed mill ticket (numeral in Rozha One, title
in Martel Bold, sub in Teko; double rule border, an eyelet), its numeral **re-inked rani pink** as the chapter starts
(`NumeralLit`); **U** = a blank merchant's ticket (three faint rules) on which the chapter's **payoff is stamped** as the
chapter ends (`PaintMark`: kicker / line / the accent line in rani pink; `F.PAYOFF`).

**THE SWATCH FIELD** (station 1B) lies on the bare counter **above row 1**: 130 x 130 places of small cut swatches of
undyed cottons (40 px, pitch 46), 16,799 laid on line 5 (row by row from the bottom left); the first (bottom left) is the
1977 swatch, rani pink. `board.sw_lit(t)` = how many are laid (set by ch01; the finale shows it full).

**Accent: RANI PINK** (the Indian dye; L030 avoided saffron, L029 used vermilion, L031 cobalt): `ACCENT` (214, 36, 112)
for fills, rings, chalk marks, tags; `ACCENT_DEEP` (166, 18, 84) as TYPE on the light materials; `ACCENT_LT`
(248, 120, 176) on the dark teak. Rani pink = the key figure / money of the story / the marks. Nothing else is coloured
(the props keep their own natural colours; the red bands of a hank and the valve wheel's paint are muted).
**Ink**: `INK` (38, 30, 34) on the bolt; `MUTE` for notes; `DIMTXT` for laid-out (unlit) labels; `CREAM` on the teak.
NB on rows 4-6 (steel / pipe, darker than cloth) pick a darker `dim_rgb` for LitTxt (e.g. (150, 156, 152)).

**The unit: ONE SWATCH** = one stated unit, said on every station that counts with swatches; swatches compared side by
side share one size and pitch. Used: 1B ONE SWATCH = ₹70 CRORE OF SALES (ALL OF 1977) -> FY2025-26 = 16,799 swatches.
Planned: III ONE SWATCH = 10 LAKH SHARES (conversions 9.44 crore vs May 1977's 59.5 lakh: 94.4 vs 6.0 swatches) and the
oversubscription picture; VI ONE SWATCH = THE WHOLE 1977 ISSUE (₹2.82 CRORE) -> Jio Platforms' issue ≈ 10,705 swatches
(about 104 x 103). Shareholders: ONE FIGURE = 58,000 (a small cut-paper figure; 1977 = 1, Jun 2000 = 37.9, Apr 2002 =
60.3, Sep 2026 = 87.5; `F.HOLDER_UNITS`), built in IV-VI on one scale.

**Type** (fonts/, LICENSES.txt; all with ₹): `cond` = Teko SemiBold (labels, numbers, notes; caps 0.62 em, so sizes are
~1.3x L031's Oswald sizes), `serif` = Martel Bold (names, titles, chits; caps 0.76), `display` = Rozha One (hero figures,
ticket numerals; caps 0.56), `book` = Martel Regular (printed speech pages), `hand` = Kalam (chalk notes on the cloth).

New for the channel: no long film has used a top-down merchant's counter, a material-changing route or rani pink; the
nearest are L026 (a quilt of cream blocks seen from above: here the bolt is one continuous material that turns into
polyester, steel and a pipe), L031 (cloth stretched in looms, face-on, cobalt) and the Short 166 (a sunlit teak table:
here a dark counter under a lamp, no window grille). Structurally it keeps the "rows of stations + a route + signs at the
row ends" scaffold of L025-L031.

## Geometry (world px; a 16:9 frame at zoom z shows 3840/z x 2160/z)

- Row r (= chapter r) centre **y = (r - 1) x 2900** (rows go DOWN: 0, 2900, 5800, 8700, 11600, 14500). The bolt is
  **1900** high (y ± 950); a station's content box is **3600 x 1600** (y ± 800) at its centre.
- Columns **x = c x 5400**, c = 0..5. **Odd chapters travel RIGHT** (station A at x = 0, F at 27,000), **even chapters
  LEFT** (A at 27,000, F at 0). `ctx.st(ch, k)` gives station k in visiting order.
- Ticket columns **x = -5400 (left), 32,400 (right)**: chapter n's U at the END of its row, chapter n+1's J right BELOW it
  at the START of the next row (J1 at (-5400, 0)). The folds at **x = 35,100** (right: after rows 1, 3, 5) and
  **-8,100** (left: after rows 2, 4). The roll at x ≈ -8,300 on row 1. Row 6 ends in a pipe cap at x ≈ -7,800.
- The swatch field: centres x = 2,433 + 46 i, y = -1,300 - 46 j (i, j = 0..129); first swatch (1977) at (2433, -1300).
- The counter (CounterBoard extent / `ctx.BOARD`): **(-11,000, -8,500) .. (38,000, 17,500)**; the legend plate at its
  bottom left. Beyond it: the shop floor in shadow.
- Station zoom (a content box filling the safe box): **0.89-0.91** (`ctx.fit()` = 0.90). At that zoom the frame shows
  about 4,270 x 2,400: the bolt fills it from the top edge to 79 % down, the teak below. **Nothing readable below the
  74 % line** = about **y + 735** of a station's centre at zoom 0.90; type at least 7 % below the frame top (about
  y - 760). The caption mask (`BoardBand`, top 0.80) redraws the plain board under the captions.
- Sizes that read (world px at zoom 0.90; 20 px caps at 1080p = Teko 72): notes **84-96** (84 the floor), heads
  **96-120**, labels **110-150**, hero figures **Rozha 280-520** / Teko 300-640, page text **book 64-70**, page headers
  62 (Teko), chits Martel 150, tickets 112-120 Teko on 196-high tickets.

## Stations (built: chapter 1; planned: II-VI)

The camera conventions, `ctx`, and the rules are in STATE.md ("How a chapter is written").

### I THE DESK (row 1, yarn, lines 1-18) — BUILT (stage 1), see chapters/ch01.py docstring
- **1A** (1-3) frame 0, the hook: nail-art portrait (P01, ARTWORK) · Civic Address page (RECREATION, 16 Dec 2000)
  · THE DESK ₹150 A MONTH vs THE COMPANY, IN ONE YEAR ₹11,75,919 CRORE (FY2025-26).
- **1B** (4-5) the swatch field above the bolt: one swatch (1977 ≈ ₹70 crore) close up, then the pull-back while 16,799
  are laid (NOT ADJUSTED FOR INFLATION).
- **1C** (6-9) IN THIS FILM tickets (I-VI) lit as named; HOW?; the OPEN LOOP: a dashed swatch slot "?" = THE ONE RAW
  MATERIAL · ANSWERED IN CHAPTER IV.
- **1D** (10-12) a chalked schematic map: Chorwad (born 28 Dec 1932) -> Aden (at 17, A. Besse & Co., Shell's sole selling
  distributor) -> Mumbai (1957 OR 1958 · ACCOUNTS DIFFER; Bhuleshwar).
- **1E** (13-16) RELIANCE / COMMERCIAL CORPORATION on a slip; traded yarn (a hank) and spices (a sack); the Civic Address
  page: Bhat Bazar / Tamba Kantha highlighted and chalk-underlined.
- **1F** (17-18) chits MAKER -> TRADER -> BUYER, A CUT; the trader slides onto the maker (NEXT: 1966); the pink arrow out.

### II TRADER BECOMES MAKER (row 2, suiting, lines 19-29; travelled LEFT: 2A at x = 27,000) — BUILT (stage 2), see
chapters/ch02.py docstring and STATE.md "What chapter 2 contains" (the plan below, as stage 1 wrote it)
- **2A** (19-21) 1966 · NARODA, AHMEDABAD. **THE CHAIN strip** appears here for the first time: five small linked tickets
  (YARN TRADING 1957/58 · CLOTH 1966 · POLYESTER YARN 1982 · PETROCHEMICALS 1991 · CRUDE OIL 1999-2000, `F.CHAIN_S`),
  links 1-2 lit, 3-5 laid out pale (no years shown for links not yet reached: "?"). (Built: `F.CHAIN_S2`, the first
  ticket 1957 OR 1958 · ACCOUNTS DIFFER; 3560 x 480, gap 100, the same size in every chapter.) Reliance's bio page (RECREATION) with
  "as a first step in Reliance's highly successful strategy of backward integration" highlighted (`F.Q_FIRST_STEP`). A
  two-step card BOUGHT -> MADE for line 21.
- **2B** (22-23) VIMAL / ONLY VIMAL in plain type on a printed bolt ticket (no logo); FIRST MAJOR RETAIL CHAIN IN THE
  COUNTRY · RELIANCE'S CLAIM (`F.VIMAL_CLAIM_SRC`).
- **2C** (24) 1975 · WORLD BANK TECHNICAL TEAM: the bio page with "excellent by developed country standards." highlighted.
- **2D** (25-26) the money question; a VOA clipping (RECREATION, 7 Jul 2002) with its lenders sentence (`F.Q_VOA_FUNDING`
  as VOA printed it, "insitutions" sic) highlighted, attributed.
- **2E** (27-28) **P02 the BSE tower** (modern photo, credit beside it, labelled THE BSE TOWER TODAY) + the Civic Address
  page (`F.Q_BSE_LINES`) highlighted line by line.
- **2F** (29) 1977 · TO THE PUBLIC (a plain card; no invented certificate); the arrow out LEFT.

### III THE EQUITY CULT (row 3, shirting, lines 30-40; RIGHT) — BUILT (stage 2), see chapters/ch03.py docstring and
STATE.md "What chapter 3 contains" (the plan below, as stage 1 wrote it)
- **3A** (30-31) his 8 Apr 2002 page (`F.Q_IPO`) highlighted; ₹2.82 CRORE / 58,000 INVESTORS land; ≈ ₹486 EACH · COMPUTED.
- **3B** (32-34) OVERSUBSCRIBED 7× as swatches (one offered, seven asked: a picture of the multiple, no bids figure);
  AGED 44; COMPANY VALUE ₹10 CRORE (1977); Reliance's history line "ushering the equity cult in India".
- **3C** (35-37) CONVERTIBLE DEBENTURE = A LOAN THAT LATER TURNS INTO SHARES; ONE SWATCH = 10 LAKH SHARES: May 1977's
  59,51,100 shares (≈ 6 swatches) vs 9,44,08,145 shares from conversions 1980-88 (≈ 94 swatches): ≈ 16× · COMPUTED ·
  RELIANCE, BUILD-UP OF EQUITY SHARE CAPITAL.
- **3D** (38) the open-ground meetings: a field of small cut-paper figures (ILLUSTRATION, numberless) and, in small type,
  both accounts attributed (`F.AGM_S`); no number in the voice.
- **3E** (39) the Civic Address page: "To win people's trust and to share wealth." (`F.Q_TRUST`); **P03 Dalal Street**
  (modern photo) beside it.
- **3F** (40) THE CHAIN strip again, link 3 (yarn: bought from others) "?" -> the arrow out RIGHT.

### IV THE CHAIN (row 4: A polyester, B steel, C-F pipeline; lines 41-54; LEFT) — BUILT (stage 3), see chapters/ch04.py
docstring and STATE.md "What chapter 4 contains" (the plan below, as stage 1 wrote it)
- **4A** (41-42) 1982 · PATALGANGA · POLYESTER FILAMENT YARN (chain link 3 lit); POLYESTER <- PETROCHEMICALS.
- **4B** (43-45) 1991 · HAZIRA · PETROCHEMICALS (link 4); his 2001 page: "the delicensing of industry, leading to the entry
  of new players" (`F.Q_DELICENSING`; the ONLY politics); 1996-97 $2.5 BILLION HAZIRA COMPLEX · WORLD'S LARGEST PRODUCER OF
  POLYESTER · RELIANCE'S CLAIM.
- **4C** (46-47) ONE LINK LEFT (link 5 dashed); JAMNAGAR · 27 MILLION TONNES A YEAR (the pipe row begins here).
- **4D** (48-49) his 24 Jun 1999 page with `F.Q_FEEDSTOCK` highlighted; **PAYS OFF 1C's OPEN LOOP**: the dashed slot of 1C
  returns (same size, 380 x 380, dashed) and is filled: CRUDE OIL (a dark crude swatch / drop; rani-pink ring) on "crude
  oil" (line 49).
- **4E** (50-52) his 13 Jun 2000 page (`F.Q_JAMNAGAR`): ₹25,000 CRORE (US $6 BILLION), LESS THAN 36 MONTHS (the voice:
  "under three years"; Reliance's refining page says 30: show his words only); OVER 25% OF INDIA'S REFINING CAPACITY;
  line 52: the chain strip complete, all five links lit in turn on "Yarn, cloth, polyester, petrochemicals, crude".
- **4F** (53-54) the shareholder ladder (ONE FIGURE = 58,000): 1977 1 -> JUN 2000 37.9 (22 LAKH); his 2001 claim on a
  page (`F.Q_ONE_IN_FOUR`, HIS CLAIM); the arrow out LEFT.

### V THE OTHER SIDE (row 5, pipeline, lines 55-63; RIGHT) — BUILT (stage 3), see chapters/ch05.py docstring and
STATE.md "What chapter 5 contains" (CARE rules in STATE.md; the plan below, as stage 1 wrote it)
- **5A** (55-56) his 8 Apr 2002 page: "Sales have grown by over 400 times from Rs. 67 crores to Rs. 28,008 crores"
  (`F.SALES_GROWTH_S`); the ladder: APR 2002 60.3 figures (OVER 35 LAKH, merged company).
- **5B** (57) the same page: the Aden dream sentence (`F.Q_DREAM_PART`); 1D's ADEN dot echoed small.
- **5C** (58) DIED 6 JULY 2002 · AGED 69 (`F.DIED_S`): plain type only, no movement, no sound, no pink.
- **5D** (59-60) the Reuters obituary sentence on a plain clipping (RECREATION, `F.Q_REUTERS_2002`, REUTERS · 8 JUL 2002),
  then HE DISMISSED THE CRITICISM: `F.Q_CONTROVERSY` (REUTERS / VOA, JUL 2002). Nothing else: no names, no list.
- **5E** (61-62) JUNE 2005 · ANNOUNCED BY KOKILABEN AMBANI; two plain columns `F.SPLIT_S` (no arrows between the brothers,
  no pink).
- **5F** (63) 1A's desk card returns small (₹150 A MONTH: the question "what did it turn into?"); the arrow out RIGHT.

### VI WHAT TO COPY (row 6, pipeline, lines 64-81; LEFT) — BUILT (stage 4), see chapters/ch06.py docstring and STATE.md
"Done (stage 4)"
- **6A** (64-66) AFTER 2005 (5F's "?" answered): three markings STENCILLED on the pipe, sprayed on their words ("????" ghosts
  before): NOV / 2006 · RELIANCE FRESH · ITS FIRST STORE · HYDERABAD; 2016 · JIO · OVER 542 MILLION · SUBSCRIBERS · 30 SEP
  2026 (Jio's one line); TODAY · JAMNAGAR · RELIANCE'S CLAIM (tag) · WORLD'S LARGEST / SINGLE-SITE / REFINERY · 1.4 MILLION
  BARRELS PER DAY (Reliance's words).
- **6B** (67-68) a merchant's ACCOUNT BOOK (bahi-khata, ILLUSTRATION): RELIANCE'S OWN CALCULATION, 1977 ₹1,000 -> 31 MAR 2025
  ₹56,88,750 (pink, double-ruled), INCL. JIO FINANCIAL SERVICES SHARES, NOT ADJUSTED FOR INFLATION; the past-results slip lit
  while line 68 plays (re-worded: rule 4) with FOR EDUCATION ONLY · NOT FINANCIAL ADVICE.
- **L** (69) THE SHAREHOLDER LADDER completed ON THE BARE COUNTER below row 6, between 6B and 6C (x = 18,900, y = 16,450; the
  camera steps off the bolt as 1B did above row 1): 1977 1 · JUN 2000 37.9 · APR 2002 60.3 · SEP 2026 87.5 figures
  (RUNG_GEOM, 2 rows, labels above the rungs), 50,72,457, ≈ 87× (cream and pink on the teak).
- **6C** (70-71) ISSUE VS ISSUE · ONE SCALE: the 1977 issue = ONE swatch (pink, ringed) beside 10,705 swatches (104 columns,
  same size and pitch) laid on "thirty thousand crore"; JIO PLATFORMS / LISTED 28 OCT 2026, ₹30,188 CRORE, ≈ 10,700
  SWATCHES; Reliance's 30 Oct 2026 release (RECREATION) with Mukesh Ambani's sentence, "the equity cult" underlined.
- **6D** (72-73) MARKET VALUE ₹18.25 LAKH CRORE (2 DEC 2026 · BUSINESS TODAY); a brass measuring rod engraved as a LOG SCALE
  (a mark per ×10), its spans inked pink to the far end, ≈ 1.8 LAKH × THE ₹10 CRORE OF 1977, NOT ADJUSTED FOR INFLATION.
- **6E** (74-77) WHAT TO COPY: three printed hang tickets (1 KNOW YOUR CHAIN · 2 EARN TRUST, SHARE GAINS · 3 SCALE, LINK BY
  LINK) lit on "First" / "Second" / "Third"; THE CHAIN lit, HE BEGAN HERE / THE SOURCE and the pink arrow along it.
- **6F** (78-81) NOT COPYABLE: four plain cards (THE LICENCE ERA · BORROWED MONEY ₹3.85 LAKH CRORE · FAMILY CONTROL 50.44% ·
  SURVIVORSHIP BIAS with a field of blank merchant's tickets, one lit); sources; F.DISCLAIMER; the pink arrow out left.

## The turns (scene.py owns them; 2.8 s pause after lines 18, 29, 40, 54, 63)

The payoff is stamped onto U(n) at E + 0.30 (`PaintMark` + `Flash`), held E + 0.55 .. E + 1.10 at zoom 0.62-0.63; the
camera follows the fold DOWN 2,900 px to J(n+1) (at the same ticket column), holds L - 0.45 .. L - 0.10 at zoom 0.60-0.61,
the numeral re-inked rani pink at L - 0.30; the chapter's first key at L + 0.45 .. 0.55 on its station A (5,400 px away
along the row). Payoffs: `F.PAYOFF` (stages refine 2-6 in their own facts blocks: re-assign `PAYOFF[n]`).

## The finale and the end screen (stage 4: chapters/finale.py) — BUILT

Line 81's 3.6 s gap is the turn onto U6 (x = -5400, y = 14,500: the payoff VI · WHAT TO COPY / COPY: KNOW THE CHAIN, EARN
TRUST / NOT: THE LICENCE ERA, DEBT, CONTROL stamped at E(81) + 0.1, held E + 0.55 .. E + 1.10) and the **lift-off**: one
zoom about a fixed point (16 keys, smoothstep in log zoom) to the whole counter at `ctx.Z_END` (≈ 0.0368), its centre at
`ctx.END_AT` = 30 % / 37 %: the counter spans **6-54 % across, 15-59 % down**; the **right 40 % is the dark shop floor**
from the end screen's start (430.334 s, `meta.json` `end_screen`). Every station's small type fades as the lift-off begins
(`items.type_out`; Txt / Num / Tag / the U payoffs get a t_out). Line 82: on "table" 1A's desk card returns as a small
rani-pink plate over station 1A (₹150 and the table-and-chair pictogram, `items.EndPlate`, a soft `Halo`). Line 83: a soft
pink halo at the pipe's end on "chain" and round the shareholder ladder on the counter on "trust". From L(82) + 0.1 the
closing rows F.DISCLAIMER (two rows, 28 px caps) at 65.5 % / 70.5 % down, 7.5 % across, left of 54 %. A 1.2 % push-in to
the end; fade-out 0.6 s.

## Photos (photos.json; graded natural)

| Id | File (assets/photos/) | Licence | Where |
|---|---|---|---|
| P01 | dhirubhai_ambani_nail_art.jpg (an ARTWORK of iron nails by Wajid Khan; Flickr) | CC0 | 1A, frame 0 (built): label NAIL ART: WAJID KHAN · CC0 |
| P02 | bse_building_mumbai.jpg (the BSE tower, modern; Niyantha, Flickr) | CC BY 2.0 | planned 2E (line 27): THE BSE TOWER TODAY · PHOTO: NIYANTHA · CC BY 2.0 |
| P03 | dalal_street_mumbai.jpg (Dalal Street, modern; Niyantha, Flickr) | CC BY 2.0 | planned 3E (line 39): DALAL STREET TODAY · PHOTO: NIYANTHA · CC BY 2.0 |

No new photos (Openverse and the Wikimedia Commons API answered 429 on 28 Dec 2026). Never use the 2002 India Post stamp
(GODL-India) or Commons' Jamnagar_Refinery.jpg (licence disputed). Prints sit on the bolt with two dressmaker's pins
(`items.Pins`), `engine.Print(border=0.035, pin=False, sfx=False)`, a short credit beside or under them (84 world px).
Recreations (photos.json): R0 the world, R1 the speech pages, R2 the swatch field, R3 the schematic map, R4 the chits,
R5 the IN THIS FILM tickets; later stages add theirs (R6 ...).
