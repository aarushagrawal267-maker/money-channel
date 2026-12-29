# L034_buy_a_stock: LAYOUT (the world, the geometry, the stations, the turns, the finale)

Read STATE.md first. This file is the design every stage builds into. Stage 1 built the world, the scaffold and chapter 1;
chapters II-VI below are a PLAN (stages 2-4 refine it, keep its geometry and rules).

## The world: THE RELAY

One ₹10,000 order is handed on like a Mumbai tiffin carrier: picked up, coded, sorted, passed hand to hand and delivered
to one named place by the next day. Nothing is named (no organisation, no brand); the narrator never says "tiffin": the
picture carries the idea, the cards carry the facts.

- **The floor**: polished KOTA STONE (blue-green-grey Indian limestone, 1300-px slabs, thin dark grout, a fine mottle,
  per-slab tone), seen from straight above in warm MORNING SUN from the top left: shadows fall right and down; soft leaf
  shade drifts slowly over it (live, close up only). Cool stone, warm light.
- **The runner**: ONE woven JUTE strip (1300 wide, bound edges) laid in six long rows, one per chapter, folded down at the
  row ends with mitred folds (rows go DOWN; odd rows run LEFT -> RIGHT, even rows RIGHT -> LEFT). It is the route, and
  the camera's road: every glide follows it, every turn goes round its fold.
- **The stations**: BRUSHED-STEEL TRAYS lying on the runner (3900 x 1800, rolled rims, a soft window sheen; content box
  3600 x 1600), each with its relay code chalked on the stone at its top-left corner (1A ... 6F). Dark ink on the steel.
  Cards and slips on the trays are PAPER (Plate, Ticket, DocPage); photos are pinned prints with brass tacks.
- **The boards**: at the row ends lie PLYWOOD BOARDS (3000 x 1500): J = the chapter's numeral, title and sub
  hand-painted in black (Yatra One; the numeral re-painted orange as the chapter starts); U = blank until the chapter's
  payoff is hand-painted on it as the chapter ends (`F.PAYOFF`).
- **THE ORDER**: one three-tier STEEL TIFFIN CARRIER with an orange lid (`items.draw_tiffin`, `items.Courier`). It waits
  on each tray's DOCK and slides along the runner to the next tray while the camera glides; in the turns it runs past the U
  board, down the fold and past the J board. At every hand-off the relay re-codes it: the code painted on its middle tier
  (`ctx.tags`): BUY (1B) -> NSE (1E, on "sends") -> stage 2: e.g. MATCHED (2B), T+1 (III) -> stage 3: DEMAT / YOUR NAME
  (IV) -> stage 4 decides the last (VI, finale).
- **Props**: empty carriers and small plywood crates on the stone between the rows (decoration, never in a station frame).
- **ONE accent: DABBA-CODE ORANGE** (the paint the relay codes its carriers with): `ACCENT` (232, 110, 18) for fills,
  rings, lit edges, tags, the lit tier; `ACCENT_DEEP` (176, 66, 0) as type on steel / paper; `ACCENT_LT` on stone / jute.
  Orange = the key figure / the mark of the moment. Nothing else is coloured for meaning (no red / green for loss / gain).
- **The unit: ONE TIER** (one steel tiffin tier lying flat, `items.TierRow`): tiers compared side by side share one size
  and pitch; the unit is said on every station that counts with tiers. 1A: ONE TIER = ONE DAY (the 2000 bar: 7 solid +
  7 pale dashed tiers = "about 7 to 14" CALENDAR days; today: ONE tier = T+1, one business day). Planned: 3E the
  settlement cycles by year (14 / 5 / 3 / 2 / 1 tiers, the same 1A size), 4E demat accounts (ONE TIER = 1 CRORE
  ACCOUNTS: 4.09 vs 24.65 tiers, the last cut to its fraction; NSE's 14 crore unique investors as a paler row).
- **Type** (fonts/<role>.ttf; all OFL; every one has ₹, none has an arrow glyph: use `items.Arrow`): `cond` Khand SemiBold
  (labels, notes; caps 0.688 em), `fig` Rajdhani Bold (hero figures; caps 0.656), `sten` Yatra One (the painted boards,
  numerals, codes, MONDAY; caps 0.672), `serif` / `serifb` Laila (printed pages; caps 0.734), `mono` Space Mono Bold
  (slips, time stamps), `hand` Kalam (chalk codes).
- **New for the channel**: no film used Kota stone, a jute runner, steel trays, tiffin carriers or this orange (nearest:
  Short 159's black-granite kitchen counter with steel bowls, Short 133's post-office lobby, L033's pine rafts on a river,
  L030's telephone exchange). It is not a cut-away, not a wall, not a map.

## Geometry (world px; a 16:9 frame at zoom z shows 3840/z x 2160/z)

- Row r = chapter r at y = (r − 1) × 4200; columns c = 0..5 at x = c × 5400. Odd chapters travel RIGHT (station A at
  x = 0), even chapters LEFT (station A at x = 27,000). `ctx.st(ch, k)` gives station k (0..5) in VISITING order.
- J board of chapter n at the START of its row, U board at the END: x = −5400 (left column) or 32,400 (right column).
  J1 = (−5400, 0); U1 = (32,400, 0); J2 = (32,400, 4200); U2 = (−5400, 4200) ... U6 = (−5400, 21,000).
- The runner's folds: x = 35,000 (after odd rows) and −8000 (after even rows). The floor: x −12,500 .. 39,300,
  y −3300 .. 24,300 (`items.EXTENT`); beyond it the dark (14, 18, 18) with a soft edge fade.
- Station frame: `ctx.frame(t, x, y)` = zoom 0.899, the tray's centre at 42 % down (a strip of stone above, the tray's
  bottom rim at about 78 %); nothing readable below y + 760 (the captions take the bottom ~20 %; checks use the 74 %
  line); text at least 5 % from the sides and 7 % from the top during holds.
- **THE DOCK (keep it free on every tray)**: the courier waits at `ctx.dock(ch, k)` = (x ± 1330, y − 600) (+ for odd
  rows, − for even: the tray's DOWNSTREAM TOP corner). Keep x ∈ [x ± 950 .. x ± 1800], y ∈ [y − 800 .. y − 430] empty
  from the courier's arrival (1B on: chapter 1 keeps it free from 1B). It passes over the next tray's top strip for a
  moment while it slides in (the camera is gliding then).
- Glides: station to station is 5400 px along the runner (about 1.0-1.4 s); keys: arrive L(first line) + 0.45, last
  key of a station E(last line) − 0.05, the chapter's last key E(last) − 0.15.

## Chapter by chapter (stations; lines; open loops and callbacks)

**I · THE TAP** (lines 1-25, row 1, RIGHT) — BUILT in stage 1 (see STATE.md "What chapter 1 contains").
1A hook (true scale: ABOUT 7–14 DAYS vs T+1, ONE TIER = ONE DAY) · 1B one tap, four hands (BROKER / EXCHANGE / CLEARING
CORPORATION / DEPOSITORY), ONE ORDER ₹10,000, the courier appears (BUY) · 1C the three OPEN QUESTIONS A / B / C and the
route I-VI (rings A, B, C beside stops IV, V, VI) · 1D Monday before 9, the app = YOUR STOCKBROKER (SEBI-registered), 1 SHARE
market lot · 1E LIMIT / MARKET, the trading day on one scale (pre-open magnified), TO THE EXCHANGE · NSE, the courier leaves
on "sends" (code NSE) · 1F then: 1994 screen trading, P03 (A TRADING FLOOR, NEW YORK, never India), the NSE review's
open-outcry sentence (RECREATION), NEXT STOP: THE BOOK; the arrow out right into the turn.

**II · THE BOOK** (lines 26-39, row 2, LEFT; stage 2). 2A (26) the order book on a tray: two columns of GENERIC order
slips (BUY / SELL, EXAMPLE prices labelled "EXAMPLE ORDERS"), every slip stamped TIME-STAMPED ON RECEIPT (mono; no clock
time to the second, no speed: none is published); NEAT+ in plain type. 2B (27-29) price first, then time: two slips at the
same price, the earlier one first; the best buy meets the best sell: the pair tied with orange string, MATCHED (courier
re-coded). 2C (30-31) a limit too low waits in the book (a slip set aside); ANONYMOUS: the names on both slips hidden.
2D (32-35) one day at NSE, NOV 2026 (`F.TRADES_DAY_S`, `F.ADT_S`, `F.PER_SEC_S`; date on screen), our ₹10,000 vs the
average trade ₹31,330 as two bars to scale (`F.THIRD_S`). 2E (36-38) BSE, as BSE tells it: P01 (the BSE tower, credited)
pinned; a short timeline MID-1800s BANYAN TREE (as told) · 9 JUL 1875 · 14 MAR 1995 BOLT (`F.BSE_1875_SUB`, `F.BOLT_S`);
P02 (Dalal Street) optional. 2F (39) MATCHED, with two empty boxes PAID? / DELIVERED? -> turn.

**III · THE MIDDLE** (lines 40-56, row 3, RIGHT; stage 2). 3A (40-42) novation: buyer -> NSE CLEARING <- seller, the
clearing corporation becomes the counterparty to both (`F.NOVATION`, ISMR 2000); IF ONE SIDE GOES UNDER: IT COMPLETES THE
SETTLEMENT. 3B (43-45) CORE SETTLEMENT GUARANTEE FUND, OVER ₹13,700 CRORE · NOV 2026 (`F.SGF_S`); then plainly
SETTLEMENT SAFETY ≠ INVESTMENT SAFETY: a price line drawn falling marked NOT COVERED (illustration). 3C (46-50) the
overnight clock (`F.CLOCK`): MON 9:00 PM provisional obligations, TUE 9:00 AM final, 10:30 AM seller's shares in, 3:30 PM
paid out to your demat (since 11 Nov 2024): four steel clocks (`items.Clock`), the tray darkening for the night and
brightening for Tuesday; the courier re-coded T+1. 3D (51) T+1 explained: MON | TUE, trade day + one business day.
3E (52-54) the shrinking settlement cycle on 1A's scale (`F.CYCLES`: 14 (2000, calendar days) / 5 (2001) / 3 (2002) /
2 (2003) / 1 (27 JAN 2023) tiers), `F.T2_YEARS_S`. 3F (55-56) US: T+1 ON 28 MAY 2024, ≈ 16 MONTHS LATER (SEC); Bloomberg's
"second market after China" (`F.BBG_S`) and OPTIONAL T+0 SINCE 28 MAR 2024 (`F.T0_S`) on screen only (never "first",
never "popular"); WHERE AT 3:30? -> turn.

**IV · THE VAULT** (lines 57-72, row 4, LEFT; stage 3). 4A (57-58) two depositories in plain type: NSDL · NOV 1996 (it
coined "demat") and CDSL · 1999; a GENERIC steel locker cabinet. 4B (59-62) paper: a GENERIC old-style certificate
(no company name: "ILLUSTRATION") marked BAD DELIVERY; the NSE review's sentence (lines 60-61: "much longer than the two
months stipulated in the statutes"; line 61 is the exact quote `F.PAPER_QUOTE`) on a RECREATION page; TRANSFERS ONLY IN
DEMAT · SINCE 1 APR 2019 (`F.DEMAT_ONLY_S`; holding paper still allowed). 4C (63-66) **pays OPEN QUESTION A**: one locker
with YOUR NAME (the courier delivers into it, re-coded): THE DEPOSITORY HOLDS IT IN YOUR DEMAT ACCOUNT, IN YOUR NAME;
REGISTERED OWNER: THE DEPOSITORY (FIDUCIARY) · BENEFICIAL OWNER: YOU (SEBI FAQ); the app = a window (the generic phone
drawn as a pane over the locker); re-draw ring A (`items.Ring` r 62 + the letter in `sten`) with ANSWERED; benefits:
declared dividends, a vote at the AGM (SEBI investor charter). 4D (67-68) the CAS: a RECREATION of a generic statement
page (header CONSOLIDATED ACCOUNT STATEMENT, grey rows, no real name or number) and NSDL's line (`F.SRC_NSDL`). 4E
(69-71) demat accounts on ONE TIER = 1 CRORE ACCOUNTS: 4.09 (MAR 2020) vs 24.65 (30 NOV 2026) tiers, ≈ 6×; NSE's 14 CRORE
UNIQUE INVESTORS (17 DEC 2026) as a paler row: ACCOUNTS ≠ PEOPLE. 4F (72) NOW, THE BILL -> turn.

**V · THE BILL** (lines 73-85, row 5, RIGHT; stage 3). 5A (73-77) the CONTRACT NOTE (AN EXAMPLE · RATES AS OF 29 DEC
2026; `F.NOTE_ROWS_S`), each row lit on its word with its effective date (STT 0.1% each side, unchanged 1 Apr 2026; stamp
0.015% buy, from 1 Jul 2020; NSE ₹307 per crore each side from 1 Mar 2026 + SEBI ₹10 per crore; GST 18% on charges; DP
on the sell), SCENARIO A · ZERO DELIVERY BROKERAGE · AS PUBLISHED BY LARGE BROKERS. 5B (78-79) **pays OPEN QUESTION B**: the
TRUE-SCALE bar ₹10,000 vs ₹37.59 (a sliver), then a magnifier strip: STT ₹20 (more than half; ring B) · DP 15.34 · stamp
1.50 · exchange + SEBI 0.63 · GST 0.11. 5C (80) SCENARIO B (₹20 or 0.1%, whichever is lower): ₹69.45 vs A ₹37.59, two
stacked bars, the STT block identical. 5D (81-82) the DP charge is flat: 1.5% OF A ₹1,000 SALE. 5E (83) four round trips a
month: ≈ ₹1,800 A YEAR (`F.FREQ_S`, ILLUSTRATION · NOT A STRATEGY). 5F (84-85) capital-gains tax in ONE dated line
(`F.CGT_S`, `F.SRC_BUDGET`, NOT TAX ADVICE); FAST · CHEAP · SAFE? -> turn.

**VI · THE GUARD RAILS** (lines 86-104, row 6, LEFT) — BUILT in stage 4 (`chapters/ch06.py`; its docstring has every
detail). 6A (86-89) 1C's card C again (lit on "broker"); SEBI · INTERIM ORDER · 22 NOV 2019; a RECREATION page of SEBI's
order of 29 Nov 2019 quoting only its sentence on NSE's interim report, highlighted as the voice names each part; a
push-in on the page during line 87 (the tag 'THIS ACCOUNT': UNDISCLOSED DEMAT ACCOUNT on "undisclosed"), pull back for ≈
₹2,300 CRORE ("two thousand"), 95,000+ CLIENTS ("ninety-five"), MISUSE OF CLIENTS' POA ("powers") / PER NSE'S INTERIM
REPORT / CITED IN THE ORDER. 6B (90-91) two desk-calendar leaves: 2 DEC 2019, NEARLY 83,000 GOT THEIRS BACK (a bar on the
95,000+ clients' scale), PTI; 28 APR 2023, SEBI · FINAL ORDER, 7-YEAR BAN, ₹21 CRORE PENALTY, BUSINESS STANDARD. 6C (92-96)
ring C answered on "changed"; four steel guard rails painted orange on their words with their dates (1 AUG 2020 MARGIN: A
PLEDGE, NOT A TRANSFER; 1 JUL 2023 NO CLIENT MONEY WITH BROKERS OVERNIGHT; 1 JAN 2024 UPI BLOCK: MONEY STAYS IN YOUR BANK;
11 NOV 2024 PAYOUT DIRECT TO THE CLIENT'S DEMAT). 6D (97-99) NSE · IPF, a cord safety net catching a claim slip, ₹35 LAKH
LIMIT PER CLAIM (NSE · 13 AUG 2024); 3B's falling price card: NOT MARKET LOSSES; SETTLEMENT SAFETY ≠ INVESTMENT SAFETY on
"settles". 6E (100-102) FIVE LESSONS 1-3 with their callback objects (the contract note, the year planner, the CAS page);
6F (103-104) lessons 4-5 (1E's LIMIT / MARKET cards; PAST RETURNS ≠ FUTURE RETURNS with a price card whose futures fan out
to '?', NOT A RECOMMENDATION) and F.DISCLAIMER on two rows; the arrow out left. (6F holds lessons 4-5 so no tray of the
far view is left empty.) Never implies brokers in general misuse money.

**Finale** (lines 105-106) — BUILT in stage 4 (`chapters/finale.py`, which also holds `_sound`, the film's cue list):
the turn onto U6 (PAYOFF[6] painted at E(104) + 0.1, held E + 0.55 .. E + 1.10); the lift-off (one zoom about a fixed
point) to the whole floor at `ctx.Z_END` by L(105) - 0.45, every station's small type fading; line 105: 1A's two tier rows
glow (`items.Halo`) and two small rows above the floor name them (2000 · ABOUT 7–14 DAYS, TODAY · T+1) with a leader to 1A;
line 106: an orange glint (`items.Glint` on `items.runner_path_pts`) runs the carrier's route from 1B's tap through rows
I-IV into 4C's locker compartment ("tap" -> "in your name"), the compartment glows, BENEFICIAL OWNER: YOU under the floor;
the closing rows F.DISCLAIMER (two rows, 24 / 21.5 px caps) under the floor. End screen: from L(105) - 0.4 the floor sits
6-54 % across and nothing enters the right 40 % (measured on the render: STATE.md).

## The turns (scene.py owns them; chapters never key the camera in the pause)

In the 2.8 s after a chapter's last line: the payoff is painted onto the U board at E + 0.30 (`PaintMark` + `Flash`),
held E + 0.55 .. E + 1.10 (zoom 0.62), the camera follows the fold DOWN to the next J board, held L − 0.45 .. L − 0.10,
its numeral re-painted orange at L − 0.30, then the chapter's first key at L + 0.45. The courier leaves the last dock at
E + 0.15, runs past the U board (E + 0.95), round the fold and past the J board (L − 0.40), and lands on the next chapter's
first dock at that chapter's first hop.

## Photos (credited, pinned prints on the trays)

- **P03** A TRADING FLOOR, NEW YORK (Bernard Gotfryd / Library of Congress, CC0): 1F, labelled "A TRADING FLOOR, NEW
  YORK · NOT INDIA". BUILT.
- **P01** the BSE tower, Dalal Street (Niyantha, CC BY 2.0): 2E (BSE's story).
- **P02** Dalal Street, Mumbai (Niyantha, CC BY 2.0): NOT USED (removed from photos.json in stage 4).
- No new photos in stage 1 (see STATE.md). Recreations: R0 the world, R1 the NSE review page (1F); later stages add
  theirs to `photos.json` `recreations` (contract note, CAS page, SEBI order page, a generic certificate).

## The end screen

`meta.json` `end_screen` {start = L(105) − 0.4, end = start + 16.0 = the film's end, after_line 104}: the placeholder finale
parks the whole floor 6-54 % across, above the captions (`scene.END_AT`, `Z_END`); the right 40 % is the dark beyond the
floor. `tools/set_tail34.py` made the tail so the end screen is exactly the last 16.0 s.
