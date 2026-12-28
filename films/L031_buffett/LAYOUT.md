# L031_buffett: LAYOUT (the world, the geometry, the stations, the turns, the finale)

Read STATE.md first. This file is the design every stage builds to. Stage 1, 28 Dec 2026.

## The look: THE MILL AT FIRST LIGHT

One world, one board, one camera. A **face-on cut-away of an imaginary six-storey New England brick textile mill**
(no real mill, no name on it; listed in photos.json `recreations` R0), as if the front wall were lifted off:

- **Walls**: soot-dark red brick in running bond (`items.brick_tex`), a soot shadow under every ceiling.
- **Storeys**: heavy oak floor beams with bolt rows (`oak_tex`), worn maple floorboards (`maple_tex`), cast-iron columns
  painted mill green-grey (`IRON`) at the edges of every loom and beside the signs.
- **Windows**: a tall round-arched window in every gap between two looms (and between the end looms and the signs):
  granite sill, a brick arch, muntins; **the glass shows the sky outside, drawn live from `MillBoard.sky(t)`**.
- **The machines on the floor** in the gaps (generic, no maker's name): a spinning frame full of bobbins, a loom's side
  frame, cotton bales, a crate of bobbins (`FILLERS`, chosen per gap).
- **THE LINE SHAFT** (the route): a polished steel shaft on cast-iron drop hangers under every ceiling (1130 px above the
  storey's centre), a pulley in every gap with a tan leather belt running down past the window to the machine below.
  **Ahead of the camera it stands still; behind the camera it RUNS** (`MillBoard.lit_s(t)` samples the camera path:
  streaks slide along the turning shaft, a cobalt glint runs along it, pulley faces and belt lacing stream). Nothing to
  key by hand. In a hold at the loom zoom the shaft is just above the frame; it is seen in every glide.
- **The stations are LOOMS seen from the front**: a panel of unbleached cotton (greige, a fine weave: `cloth_tex`)
  stretched in a cast-iron frame with corner bolts, a wooden warp beam above and a cloth roller below, the side posts
  running down to the floor, a small brass number plate (LOOM 1A ...). 3800 x 1760; the content box is 3600 x 1600.
- **The signs** at the storey ends are **painted on the brick** (cream sign-writer's paint worn thin, under a green
  enamel shade lamp with a warm pool): J = the chapter's numeral (Zilla Slab), title and sub; the numeral is repainted
  COBALT as the chapter starts (`NumeralLit`). U = a blank painted panel with faint pencil guide lines; when the chapter
  ends the payoff is BRUSHED ON left to right (`PaintMark`: kicker, line, cobalt accent line, from `facts.PAYOFF`).
- **Outside**: the sky (time of day), the slate roof with a bell cupola (the New England mill's bell tower), the granite
  foundation, a mill pond in front of the mill holding the sky (it fills the lower frame in the end screen), a small enamel legend plate on the foundation at the far left
  (`facts.LEGEND`: THE MILL AT FIRST LIGHT · AN IMAGINARY ... · the disclaimer).
- **The time of day is the story's arc** (`ctx.sky_keys`, scene.py): night over the dying mill (I), the first grey on
  "float" (II), dawn through the first buys (III), sunrise through the big buys (IV), full morning by the scoreboard (V)
  and the end (VI, the finale). Keep it rising; **no darkening or any cue at the death line in V** (care rules).
- **ONE accent: COBALT** (`COBALT` fills, rings, arrows, tags, bobbin thread; `COBALT_DEEP` as type on cloth / paper;
  `COBALT_LT` light on brick) = money at work: the float, the key figure of a line. Everything else is ink (`INK`) on
  the cloth, `MUTE` for notes, `DIMTXT` for unlit (laid-out) labels, cream on the brick. No red, no green.
- **The unit: ONE BOBBIN** (a wooden bobbin: wound with thread = counted, bare = not; `items.Bobbins`). Say the unit
  on every loom that counts with bobbins (`facts.UNIT_*`); bobbins compared side by side share one pitch (one scale).
  Chapter 1: ONE BOBBIN = $1 A SHARE (1E), = 1% OF THE SHARES (1F). Planned for II-VI: **ONE BOBBIN = $1 BILLION**
  (float 176 in 2025; BNSF 44; tax 26.8; Apple 174 at end-2023; cash 352): see the plan below. Small amounts use a
  partly wound bobbin (19 million = 0.019 of a bobbin: a single wrap of thread, ringed and labelled).
  Second symbol: ONE MILL = ONE PLANT (`MillIcons`, 1D).
- **Type**: Oswald SemiBold (`cond`: labels, numbers, notes; has ¢ ₹ ≈ − ·, no arrow glyph: `items.Arrow`), Zilla Slab
  Bold (`slab`: hero figures, the company name, the signs), Zilla Slab SemiBold (`serif`), Special Elite (`mono`: the
  typed letter pages, RECREATIONS). Licences in `fonts/LICENSES.txt`.
- **Photos** are pinned to the cloth by two brass clips (`Clips` + `engine.Print(border=0.03, pin=False)`), with a
  short credit beside or under them (the floor size, two lines if long).
- **Documents** are typed pages (`LetterPage`): off-white paper, a mono header, grey rows for the rest of the page, the
  REAL sentence typed in lines and highlighted pale cobalt when the narrator reads it; footer RECREATION · source. The
  narrator may read a quote that is shown on a page (that is "a real document"); never ALSO type it as a caption.

## Geometry (world px; 4K px at zoom 1; a 16:9 frame at zoom z shows 3840/z x 2160/z)

- Storey r (= chapter r + 1) at **y = -r x 2700** (storeys go UP: chapter 1 is the ground floor, y = 0; chapter 6 is the
  top floor, y = -13,500). Looms at **x = c x 5400**, c = 0..5. Loom 1A = (0, 0).
- **Odd chapters travel RIGHT** (loom A at column 0), **even chapters LEFT** (loom A at column 5). `ctx.st(ch, k)`.
- Sign columns **x = -5400** (left) and **x = 32,400** (right); signs 3400 x 1500. Chapter n's **U sign** at the END of
  its storey; chapter n+1's **J sign** directly ABOVE it at the START of the next storey (the turn climbs one storey).
  J1 is left of 1A; U6 is at the left end of the top floor.
- Mill walls (`scene.BLD`): x -8100 .. 35,100, y -14,850 .. 1350; roof and cupola above to about -18,400; foundation
  and mill race below to about 3,100. The route (`scene.route_points`) runs along every shaft line and climbs 2300 px
  beyond the sign columns.
- In a hold at the loom zoom (`ctx.fit(3600, 1600)` = 0.899) the frame shows about 4270 x 2400 world px: the loom fills
  it, a strip of brick and column at each side. **Keep content within x ± 1780, y ± 780** of the loom centre; type at
  least 7 % below the frame top (header baseline at about y - 650), everything else 5 % inside, nothing readable below
  the 74 % line (about y + 840 at the loom zoom). Push-ins (zoom 1.2-1.35 on a letter page) must leave every text
  wholly in or wholly out.
- Sizes (world px at the loom zoom; Oswald caps 0.81 em, Zilla Slab caps 0.65 em): headers 96-104; labels 96-150; hero
  figures 190-560; notes 72-84 (the floor: 72 = 23 px Oswald caps at 1080p); typed page lines 72-86 (Special Elite).
- Glides between looms: 5400 px in about 1.0-1.3 s (the windows, columns, belts and machines slide past, the shaft starts
  running under the camera). Holds drift zoom x 1.0 -> 1.02 and 4-14 px, the light (`light=`) walking to each line's
  hero, strength 0.24-0.30.

## Chapters and stations (what each storey holds)

Lines and times: STATE.md "Chapters: lines and times". The voice is FROZEN.

### I · THE CIGAR BUTT (storey 1, y = 0, right; lines 1-20; BUILT in stage 1: chapters/ch01.py)
1A the hook (frame 0: 12.5¢, the tender letter, AGREED / OFFERED, WHAT IT BECAME: $1.2 TRILLION) · 1B P01 Buffett,
BERKSHIRE HATHAWAY, $1.2 TRILLION as of 18 Dec 2026 · 1C IN THIS FILM (six woven tapes) and the open loop INCOME TAX
1965 $0 / 2024 $ ? BILLION / ANSWERED IN CHAPTER V · 1D the 1954 minutes, 14 plants -> 9 closed, net worth −37% · 1E
December 1962 per share in bobbins ($7.50 vs $10.25), the cigar-butt letter, the "monumentally stupid" slip · 1F April
1965: 38.6 of 100 bobbins, CONTROL, AGED 34, 25%+ of BPL's money, the dog-and-car slip, the arrow out. (Details in the
docstring of chapters/ch01.py and in STATE.md.)

### II · THE ENGINE (storey 2, y = -2700, LEFT from x = 27,000; lines 21-33; BUILT in stage 2: chapters/ch02.py, see STATE.md)
Plan (stage 2 refined it; what was built is in STATE.md "What chapter 2 contains"):
- 2A (21) the textile years after 1966: the looms of 1C-1D as icons, "18 YEARS" of struggle (a bobbin-less loom?).
- 2B (22-24) his verdicts: the 2024 letter page ("That move was a mistake – my mistake – and one that plagued us for two
  decades.", `Q_MISTAKE_2024`, highlighted on "mistake"), then **$200 BILLION** with CNBC · 18 OCT 2010 and the what-if
  label (`MISTAKE_2010_S`; "worth twice as much": a pair of bars, Berkshire then vs twice it, labelled HIS 2010 WHAT-IF).
- 2C (25-26) 1967: NATIONAL INDEMNITY · $8.6 MILLION (`NICO_S`), a 1½-page contract page (RECREATION: grey rows only,
  no invented words) and a stopwatch-style 15 MINUTES dial (`NICO_DEAL_MINUTES`).
- 2D (27-30) FLOAT explained: premiums in now -> claims paid later, the money held in between (a millpond / reservoir
  drawn on the cloth is a good picture: PREMIUMS flow in at the top, CLAIMS flow out later at the bottom, the water in
  between is the float, invested; label it an ILLUSTRATION); the 2021 letter page "money we hold and can invest but
  that does not belong to us" (`Q_FLOAT_2021`) highlighted on line 30. **The sky's first grey comes on "float"**
  (scene.py's key at W(27, "float")).
- 2E (31-32) the float in bobbins, **ONE BOBBIN = $1 BILLION** introduced: $19 MILLION (1967) = 0.019 of a bobbin
  (one wrap of thread, ringed, with a loupe), $39 MILLION (1970) = 0.039 ("doubled").
- 2F (33) the turn: other people's money to invest; WHAT WOULD HE BUY? (a ? plate), the cobalt arrow out LEFT.

### III · THE FIRST BUYS (storey 3, y = -5400, right; lines 34-45; BUILT in stage 2: chapters/ch03.py, see STATE.md)
- 3A (34) SEE'S CANDIES · 1972 · $25 MILLION, BOUGHT THROUGH BLUE CHIP STAMPS (later merged into Berkshire): plain type,
  no logo. 3B (35-37) See's on ONE scale: $25M price vs $1.9B pre-tax by 2014 vs $40M added investment (76×); bars or
  bobbins at ONE BOBBIN = $25 MILLION (76 bobbins vs 1.6) — say the unit; the 2014 letter slip "(Envision rabbits
  breeding.)" highlighted. 3C (38-39) GEICO: 1951 MORE THAN 65% OF HIS NET WORTH (screen only), 1976 BERKSHIRE BUYS IN,
  1980 33.3% FOR $45.7M. 3D (40-41) the float $237M (1980) and 1985 THE TEXTILE BUSINESS CLOSED: **the looms of this
  storey stop** (a good moment to show the floor machines going still). 3E (42-43) 1986 AJIT JAIN, BORN AND RAISED IN
  INDIA, NO INSURANCE EXPERIENCE; the 2016 letter slip with "Make the trade!". 3F (44-45) COCA-COLA (callback only,
  plain type): $1.3B (1988-1994), $816M dividend in 2025 = 63% OF THE COST (`COKE_PCT_S`); float passes $1.6B (1990);
  arrow out right.

### IV · GOING BIG (storey 4, y = -8100, left; lines 46-58; stage 3)
- 4A (46) GEICO: $2.3B FOR THE OTHER HALF (1995), WHOLLY OWNED 2 JAN 1996. 4B (47) float $27.9B (2000) = 27.9 bobbins.
- 4C (48-50) THE BET · 19 DEC 2007: S&P 500 INDEX FUND vs FIVE FUNDS OF HEDGE FUNDS (PROTÉGÉ PARTNERS), $1,000,000 prize
  for charity: two empty bobbin racks laid out side by side (**open loop B: chapter VI fills them**).
- 4D (51) 2008: −31.8% (Berkshire) and −37.0% (S&P 500), P04 the NYSE floor (CC0) as the crash picture.
- 4E (52-55) BNSF: ABOUT $44 BILLION INCLUDING $10 BILLION OF DEBT = 44 bobbins (ONE BOBBIN = $1 BILLION), the release's
  "all-in wager on the economic future of the United States" on a page; $4.4B dividend in 2025 (5-YEAR AVERAGE $4.1B).
- 4F (56-58) APPLE: late 2016, more than a billion shares (split-adjusted) by July 2018, cost ≈ $36B at end-2018 = 36
  bobbins; P03 (Apple's former HQ, no logo drawn); float $123B (2018) = 123 bobbins; "the old mill had become a
  machine": the storey's shaft and belts running at full speed. Arrow out left.

### V · THE SCOREBOARD (storey 5, y = -10,800, right; lines 59-75; stage 3)
- 5A (59-60) Apple $174.3B at end-2023 (≈ 4.8× the end-2018 cost: "almost five times") then about two-thirds sold
  (13F: 915.6M -> 300M shares, Sep 2023 -> Sep 2024): bobbins unwinding.
- 5B (61) 28 AUG 2024: FIRST US COMPANY OUTSIDE TECH TO CLOSE ABOVE $1 TRILLION (Reuters, CNBC).
- 5C (62-65) **pays off 1C's open loop**: 1C's INCOME TAX plate returns: 1965 $0 -> 2024 $26.8 BILLION (= 26.8 bobbins),
  ABOUT 5% OF ALL US CORPORATE TAX, a $1 MILLION CHECK EVERY 20 MINUTES = 26,352 CHECKS = $26.35B: STILL SHORT; P05 the
  US Treasury Building.
- 5D (66) the handover: 3-4 MAY 2025 -> 1 JAN 2026 GREG ABEL CEO (plain type; no photo of Abel is available).
- 5E (67-72) **THE SCOREBOARD**: Berkshire's own table (61 yearly bars, 1965-2025, `TABLE`; the bars are real data,
  BRK vs S&P side by side), 19.7% vs 10.5%, 6,099,294% vs 46,061%, $1,000 -> ≈ $61M vs ≈ $462,000 (COMPUTED FROM
  BERKSHIRE'S TABLE; one scale: 132 to 1, e.g. 132 bobbins vs 1), 40 OF 61 YEARS AHEAD, the worst years −48.7% (1974),
  −31.8% (2008) marked; source BERKSHIRE HATHAWAY 2025 LETTER (GREG ABEL) · 28 FEB 2026.
- 5F (73-75) the Class A share: $7.50 (Dec 1962) vs $863,236.63 (CLOSE 18 DEC 2026; ×115,098: a log ladder or a
  pull-back, never a linear bar); 18 SEP 2026 CHAIRMAN EMERITUS · HOWARD G. BUFFETT CHAIRMAN; then line 75, **plain
  type only**: 1 DEC 2026 · AGED 96 with BERKSHIRE HATHAWAY RELEASE · 1 DEC 2026 (`DIED_S`, `SRC_PR1201`). No portrait
  cue, no black band, no music cue; the sky keeps its morning. Arrow out right.

### VI · WHAT TO COPY (storey 6, the top floor, y = -13,500, left; lines 76-91; BUILT in stage 4: chapters/ch06.py)
Built (the docstring of chapters/ch06.py has the details; STATE.md "Done (stage 4)"). Stage 1's plan put lines 84-87 on one
loom; 4C's racks (re-created exactly) fill a loom by themselves, so the bet's result is 6D and the verdict / charity 6E,
and the habits share 6F with past results:
- 6A (76-77) BERKSHIRE'S ADVANTAGES / NOT FOR COPYING: three name tapes (1C's device), INSURANCE FLOAT · DEALS OF $44
  BILLION · A HEAD START FROM 1965, each with its chapter, lit on each "Not" and struck through in ink.
- 6B (78-81) GAIN PER YEAR · COMPUTED FROM BERKSHIRE'S TABLE: a shuttle race on one scale (0-30%): 1965-1994 ≈ 28% vs
  ≈ 10%, 1996-2025 ≈ 11% vs ≈ 10%, 2016-2025 14.3% vs 14.8% (THE INDEX WON); below, the Thanksgiving letter of
  10 Nov 2025 (RECREATION), "our size takes its toll." highlighted.
- 6C (82-83) HIS WILL · INSTRUCTIONS TO THE TRUSTEE: the 2013 letter page (INDEX_WORDS, no fund brand) and a woven band
  split 90% (cobalt) / 10% (grey) on their words; FOR EDUCATION ONLY · NOT FINANCIAL ADVICE.
- 6D (84-85) **pays off 4C's open loop B**: THE BET · THE RESULT, the same two creels (6 x 4 pegs, 1150 x 720, names and
  subs as 4C), ONE BOBBIN = $100,000, 10 bare bobbins each at the start; INDEX FUND winds to 22.58 (+125.8%, $1M BECAME
  $2.26 MILLION), 5 FUNDS-OF-FUNDS to 13.63 in grey (+36.3%, AVERAGE OF THE FIVE · COMPUTED).
- 6E (86-87) HIS VERDICT: the 2017 letter page ("Performance comes, performance goes. Fees never falter."), THE FUNDS'
  FEES ≈ 2.5% OF ASSETS, A YEAR; HIS CHARITY: GIRLS INC. / OF OMAHA, RECEIVED $2,222,279 (cobalt), INSTEAD OF THE
  $1,000,000 PRIZE. P02 is not used (its restaurant branding beside the lessons).
- 6F (88-91) THE HABITS: three tapes LOW COSTS · CIRCLE OF COMPETENCE · PATIENCE, lit and ticked; the 1996 and 1986
  letter pages; along the foot F.PAST_RESULTS (lit on "Past") and F.DISCLAIMER; the arrow out LEFT.

### Finale (lines 92-93; BUILT in stage 4: chapters/finale.py)
Line 91's 3.6 s gap: the U6 payoff is brushed on (VI · WHAT TO COPY / HIS WILL: 90% IN A LOW-COST INDEX FUND / THE BET:
INDEX FUND +125.8%, FUNDS-OF-FUNDS +36.3%), held, then ONE lift-off to the WHOLE MILL in the morning (scene.Z_END, centre
at END_AT: 6-54 % across); every loom's small type and the payoffs fade; storeys 1, 2, 5, 6 spin up gently, storey 4 runs
at full speed since line 58 and storey 3 stays still (the story). From the end screen's start (464.427 s) nothing enters
the right 40 % (the morning sky over the mill pond). Line 92: on "twelve" 1A's 12.5¢ returns as a small cobalt enamel
plate on the ground floor; line 93: on "index fund" a soft cobalt glow round 6D's filled rack; the closing line under the
mill: F.DISCLAIMER on two rows (28 px caps, 7.5-45 % across, 65.5 % and 70.5 % down); the score resolves on "time".

## Photos (photos.json; all real, credited, graded natural)

| id | file | what | licence | where |
|---|---|---|---|---|
| P01 | warren_buffett_2010_cropped | Warren Buffett, a tight portrait (Aaron Friedman) | CC BY 2.0 | 1B (built) |
| P02 | berkshire_shareholders_sign | WELCOME BERKSHIRE HATHAWAY SHAREHOLDERS roadside sign (Neubie) | CC BY 2.0 | NOT USED (stage 4: restaurant branding beside the lessons); removed from photos.json |
| P03 | apple_infinite_loop_hq | Apple's former Infinite Loop HQ (chatani) | CC BY 2.0 | 4F (built) |
| P04 | nyse_trading_floor_gotfryd | NYSE trading floor, Bernard Gotfryd (Library of Congress) | CC0 | 4D (built) |
| P05 | us_treasury_building | US Treasury Building (Supermac1961) | CC BY 2.0 | 5C (built) |

No new photos could be fetched on 28 Dec 2026 (Openverse and the Wikimedia Commons API answered 429). Stage 4 dropped the
unused P02 from photos.json and credits.md.
