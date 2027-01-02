# ======================================================================================================================
# ============================== THE STAGE-2 BLOCK (2 Jan 2027 UTC): chapters II and III (lines 24-47) ==================
# Built ONLY from the MODEL BLOCK and the FILM BLOCK above (no new research). Every on-screen string of chapters II-III that
# carries a figure is computed and asserted here; chapters/ch02.py and ch03.py read them as F.NAME. (insert_block45_s2.py)
# ======================================================================================================================
# ---------------------------------------------------------------- THE YEARLY UNIT (chapter II speaks YEARLY dollars)
# Lines 25-34 say the yearly figures, so II has its OWN axis: a second tape measure printed PER YEAR, its tape joints every
# $1,000 a year (said on screen). Monthly and yearly amounts never share one axis.
S2_PER_YEAR = "PER YEAR"
S2_UNIT = "1 TAPE SEGMENT = $1,000 A YEAR"
S2_SEG = 1_000.0
YEAR_TICK = lambda v: usd(v)                                           # the yearly tape measure's labels ($1,000 ...)
K_TICK = lambda v: "$0" if v == 0 else f"${v // 1000:.0f}K"            # the same, short ($2K = $2,000) where ticks sit close
PCT_TICK = lambda v: f"{v:.0f}%"                                       # III's percent tape measure
assert S2_UNIT != UNIT and YEAR_TICK(3_000) == "$3,000" and K_TICK(16_000) == "$16K" and PCT_TICK(40) == "40%"

# ---------------------------------------------------------------- the six parts, PER YEAR (AAA 2026, 15,000 miles a year)
S2_YEAR = {k: AAA_PARTS[k] for k in PART_ORDER}                        # tape lengths (exact: maintenance $1,759.50)
S2_FIG = {k: usd(round(v)) for k, v in S2_YEAR.items()}               # the figures the voice says
assert S2_FIG == {"Insurance": "$2,098", "Fuel": "$2,598", "Maintenance, repair, tires": "$1,760", "Finance charges": "$1,184",
                  "Licence, registration, taxes": "$802", "Depreciation": "$4,422"}                  # lines 25-31
# AAA's rounding (brief, extra check 2): the rounded parts add to $12,864 but AAA's total is $12,863 (the exact parts add to
# $12,863.50; maintenance is 11.73 cents x 15,000 = $1,759.50, said "$1,760"). The screen NEVER shows a sum of the rounded parts:
# the total is AAA's own $12,863, labelled AAA'S TOTAL.
assert AAA_PARTS["Maintenance, repair, tires"] == 1_759.5 and round(1_759.5) == 1_760 == round(AAA_PARTS["Maintenance, repair, tires"])
assert sum(round(v) for v in S2_YEAR.values()) == 12_864 and PARTS_SUM == 12_863.5 and AAA_TOTAL == 12_863
S2_TOTAL_FIG = usd(AAA_TOTAL)
S2_TOTAL_SUB = "A YEAR · AAA'S TOTAL"
S2_DAY = f"${round(AAA_PER_DAY_PRINTED[AAA_MILES_PER_YEAR])} / DAY"      # line 32 "about $35 a day" (AAA printed $35.24)
S2_MILE = f"{round(AAA_PER_MILE * 100)}¢ / MILE"                          # line 32 "86 cents a mile" (AAA $0.8575; fact sheet 86 cents)
S2_MONTH = f"= {usd(AAA_MONTHLY_PRINTED, 2)} A MONTH × 12 · {COMPUTED}"    # the tie to 1A's orange tape (the voice never says it)
assert (S2_TOTAL_FIG, S2_DAY, S2_MILE) == ("$12,863", "$35 / DAY", "86¢ / MILE") and AAA_PER_DAY_PRINTED[15_000] == 35.24
assert round(AAA_PER_MILE, 4) == 0.8575 and AAA_PER_MILE_FS[15_000] == 0.86 and round(AAA_MONTHLY_PRINTED * 12) == AAA_TOTAL
assert S2_MONTH == "= $1,071.92 A MONTH × 12 · COMPUTED"
S2_SRC_LINES = A_COST_SRC_LINES                                          # the AAA receipt on every station of II
assert " ".join(S2_SRC_LINES) == "AAA YOUR DRIVING COSTS 2026 15 SEP 2026"

# ---------------------------------------------------------------- 2A (lines 24-27): insurance, fuel; AAA's gas price beside EIA's
S2A_HEAD = S2_PER_YEAR
S2A_AXIS_MAX = 3_000
S2A_INS_DEF = ("FULL COVERAGE · DRIVER UNDER 65 · 6+ YEARS DRIVING", "NO ACCIDENTS · SUBURB OR CITY")      # AAA's fact-sheet profile
assert all(s in _DOC for s in ("full coverage policy", "under 65 years of age", "more than 6", "no accidents", "suburbs or city"))
S2A_FUEL_DEF = f"{W['fuel_c']:.2f}¢ A MILE × {AAA_MILES_PER_YEAR:,} MILES · {COMPUTED}"
assert S2A_FUEL_DEF == "17.32¢ A MILE × 15,000 MILES · COMPUTED" and round(W["fuel_c"] / 100 * 15_000) == 2_598
S2A_GAS_LINES = (f"AAA · {dmy(AAA_RELEASED)}", f"PRICED AT ${AAA_GAS:.2f}/GAL")        # line 26 "gas priced at $4.15" (never
S2A_EIA_LINES = (SRC_EIA, f"REGULAR ${eia_nov_2026:.2f}/GAL")                          # "a 12-month average"); line 27 EIA, Nov
assert S2A_GAS_LINES == ("AAA · 15 SEP 2026", "PRICED AT $4.15/GAL") and S2A_EIA_LINES == ("EIA · NOV 2026", "REGULAR $3.82/GAL")
assert "regular grade gas averaged $4.152/gallon" in _DOC

# ---------------------------------------------------------------- 2B (lines 28-30): maintenance + tires, loan interest, license + taxes
S2B_HEAD = "THREE MORE PARTS"
S2B_MAINT_DEF = (f"{W['maint_c']:.2f}¢ A MILE × {AAA_MILES_PER_YEAR:,} = {usd(AAA_PARTS['Maintenance, repair, tires'], 2)} "
                 f"≈ {S2_FIG['Maintenance, repair, tires']} · {COMPUTED}")
S2B_FIN_DEF = "5-YEAR LOAN · 15% DOWN · NATIONAL AVERAGE RATE"
S2B_LRT_DEF = "TAXES + FEES AT PURCHASE · YEARLY LICENSE FEES"
assert S2B_MAINT_DEF == "11.73¢ A MILE × 15,000 = $1,759.50 ≈ $1,760 · COMPUTED"
assert "Based on a 5-year loan, with 15% down, at the national average interest rate." in _DOC
assert "Includes all government taxes & fees payable at time of purchase, as well as annual fees to keep the vehicle licensed" in _DOC
assert "one set of replacement tires" in _DOC

# ---------------------------------------------------------------- 2C (lines 31-32): the block with no bill (dashed, unnamed), the total
S2C_HEAD = "THE WHOLE BILL · PER YEAR"
S2C_AXIS_MAX = 13_000
S2C_Q = "?"                                                               # the block stays UNNAMED in II (named in III, line 38)
S2C_NOBILL = "NO BILL"
S2C_LEGEND = [PART_LABEL[k] for k in PART_ORDER[:-1]] + ["? · NO BILL"]
assert S2C_LEGEND[-1] == "? · NO BILL" and "DEPRECIATION" not in S2C_LEGEND

# ---------------------------------------------------------------- 2D (line 33): seven categories, true to scale, one axis from $0
S2D_HEAD = "BY TYPE OF CAR · PER YEAR"
S2D_AXIS_MAX = 17_000
_CAT_NAME = {"Small sedan": "SMALL SEDAN", "Medium sedan": "MEDIUM SEDAN", "Subcompact SUV": "SUBCOMPACT SUV",
             "Compact SUV": "COMPACT SUV", "Medium SUV": "MEDIUM SUV", "Midsize pickup": "MIDSIZE PICKUP",
             "Half-ton pickup": "1/2-TON PICKUP"}      # AAA's own names ("1/2-ton pickups" in its release; rule 5: not "half-ton")
S2D_ROWS = sorted(((_CAT_NAME[k], v["tot15"]) for k, v in AAA_CATS.items() if k != "Weighted average"), key=lambda r: r[1])
S2D_AVG = f"AVERAGE {usd(AAA_TOTAL)}"
S2D_NOTE = "AAA · 7 TYPES · 34 TOP-SELLING MODELS"
assert [v for _n, v in S2D_ROWS] == [9_259, 10_555, 10_752, 11_670, 13_089, 14_447, 16_449] and len(S2D_ROWS) == 7
assert S2D_ROWS[0][0] == "SMALL SEDAN" and S2D_ROWS[-1][0] == "1/2-TON PICKUP" and "1/2-ton pickups" in _DOC
assert "seven vehicle categories and 34 top-selling models" in _DOC

# ---------------------------------------------------------------- 2E (line 34): the miles (AAA's own three totals)
S2E_HEAD = "BY MILEAGE · PER YEAR"
S2E_ROWS = [(f"{m:,} MI/YR", W[k], f"{usd(AAA_PER_MILE_FS[m], 2) if AAA_PER_MILE_FS[m] >= 1 else f'{AAA_PER_MILE_FS[m] * 100:.0f}¢'} / MILE")
            for m, k in ((10_000, "tot10"), (15_000, "tot15"), (20_000, "tot20"))]
S2E_BASE = "AAA'S BASE"
S2E_NOTE = "NEW CAR · 5 YEARS · MILES AS SHOWN"
assert S2E_ROWS == [("10,000 MI/YR", 10_992, "$1.10 / MILE"), ("15,000 MI/YR", 12_863, "86¢ / MILE"), ("20,000 MI/YR", 14_799, "74¢ / MILE")]

# ---------------------------------------------------------------- 2F (lines 35-37): medium sedans only, EV / gas / hybrid
S2F_HEAD = "MEDIUM SEDANS ONLY"
S2F_NOTE = f"AAA: NOT COMPARABLE WITH THE {usd(AAA_TOTAL)} AVERAGE"       # with AAA_ASSUME in the frame (CARE)
assert "cannot be directly compared to the average ownership total" in _DOC
S2F_ORDER = ("fuel", "ins", "maint", "fin", "lrt", "dep")                 # fuel first (line 35 compares it from $0), the block last
S2F_PART = {"fuel": "Fuel", "ins": "Insurance", "maint": "Maintenance, repair, tires", "fin": "Finance charges",
            "lrt": "Licence, registration, taxes", "dep": "Depreciation"}
S2F_ROWS = [(pt.upper(), {k: ms[pt][k] for k in S2F_ORDER}, ms[pt]["total"]) for pt in ("Electric", "Gas", "Hybrid")]
S2F_FUEL = {pt: f"FUEL {usd(ms[pt]['fuel'], 2 if ms[pt]['fuel'] % 1 else 0)}" for pt in ("Electric", "Gas", "Hybrid")}
S2F_TOTAL = {pt: usd(ms[pt]["total"]) for pt in ("Electric", "Gas", "Hybrid")}
S2F_DEP = {pt: usd(ms[pt]["dep"]) for pt in ("Electric", "Gas", "Hybrid")}
ev_fuel_saving = ms["Gas"]["fuel"] - ms["Electric"]["fuel"]                # $1,502.50 a year (COMPUTED): "the fuel saving was real"
S2F_SAVING = f"ELECTRIC FUEL: {usd(ev_fuel_saving, 2)} LESS A YEAR · {COMPUTED}"
S2F_AXIS_MAX = 14_000
S2F_NEXT = "NEXT: III · THE MISSING BILL"                                 # rule 5: not "the block with no bill" (line 37)
assert S2F_FUEL == {"Electric": "FUEL $712.50", "Gas": "FUEL $2,215", "Hybrid": "FUEL $1,436"}
assert S2F_TOTAL == {"Electric": "$13,662", "Gas": "$10,582", "Hybrid": "$10,204"}
assert S2F_DEP == {"Electric": "$6,786", "Gas": "$3,330", "Hybrid": "$3,739"} and S2F_SAVING == "ELECTRIC FUEL: $1,502.50 LESS A YEAR · COMPUTED"
assert all(abs(sum(p.values()) - tot) <= 1 for _n, p, tot in S2F_ROWS)      # the six parts add up to AAA's totals (rounding)
assert max(S2F_ORDER[:-1] + ("dep",), key=lambda k: ms["Electric"][k] - ms["Gas"][k]) == "dep"     # line 37: the block differs most

# ---------------------------------------------------------------- 3A (lines 38-41): the block named; answer A
S3A_HEAD = "THE SIXTH PART · PER YEAR"
S3A_NAME = PART_LABEL["Depreciation"]
S3A_DEF = "NEW PRICE − TRADE-IN VALUE AFTER 5 YEARS · AAA"                 # AAA's fact-sheet definition
assert "difference between new-vehicle purchase price & estimated trade-in value at the end of five years" in _DOC
S3A_A = ("THE COST WITH NO BILL?", S3A_NAME)                              # answer A: a new small tag + an orange tick
assert LOOPS[0][1] + " " + LOOPS[0][2] == S3A_A[0]
S3A_YEAR = "A YEAR"
S3A_5Y = usd(AAA_DEP_5Y)
S3A_5Y_SUB = f"OVER {AAA_YEARS} YEARS · {S2_FIG['Depreciation']} × {AAA_YEARS}"
S3A_PCT = pct(PART_SHARE["Depreciation"])
S3A_PCT_SUB = "≈ 1/3 · BIGGEST OF THE SIX"
S3A_TAG = ("PAID AT THE END:", "SOLD · TRADED ·", "WRITTEN OFF")           # line 41 (rule 5: not "sold, traded or written off")
assert (S3A_5Y, S3A_5Y_SUB, S3A_PCT) == ("$22,110", "OVER 5 YEARS · $4,422 × 5", "34%") and AAA_DEP_5Y == 5 * W["dep"]
assert round(W["dep"] / AAA_TOTAL * 100, 1) == 34.4 and max(S2_YEAR, key=S2_YEAR.get) == "Depreciation"

# ---------------------------------------------------------------- 3B (lines 42-43): KBB's average table, five year marks (never a curve)
S3B_HEAD = "KBB · VALUE LEFT"
S3B_ROWS = [("NEW" if y == 0 else f"{y} YEAR" + ("S" if y > 1 else ""), round(KBB_LEFT[y] * 100)) for y in range(6)]
S3B_NOTE = "% OF THE NEW PRICE · AVERAGE TABLE · YEAR MARKS ONLY"
S3B_SRC_LINES = ("KBB", "CAR DEPRECIATION", "PAGE · UNDATED", "READ 1 JAN 2027")
assert S3B_ROWS == [("NEW", 100), ("1 YEAR", 84), ("2 YEARS", 72), ("3 YEARS", 61), ("4 YEARS", 52), ("5 YEARS", 45)]
assert "www.kbb.com/car-depreciation/, undated; read 1 Jan 2027" in _DOC and SRC_DEP_KBB.endswith("READ 1 JAN 2027")

# ---------------------------------------------------------------- 3C (line 44): iSeeCars, asking prices
S3C_HEAD = "A SECOND MEASURE"
S3C_ISC = ISEECARS["overall"][2026]
S3C_LOST = f"{S3C_ISC:.1f}% LOST"
S3C_LEFT = 100 - S3C_ISC                                                  # the value-left tape's length (58.2%; not shown as a figure)
assert round(S3C_LEFT, 1) == 58.2
S3C_ROWS = ("NEW PRICE*", "5 YEARS OLD")
S3C_NOTE = ("ASKING PRICES OF 5-YEAR-OLD CARS", "VS THEIR NEW PRICE (*INFLATION-ADJUSTED)")
S3C_TAG = "ASKING PRICE"
S3C_KBB = f"KBB TABLE, 5 YEARS: {round(KBB_LEFT[5] * 100)}% LEFT"
S3C_SRC_LINES = ("ISEECARS", "MARCH 2026", "ASKING PRICES", f"{ISEECARS['cars']:,}+ CARS")
assert S3C_LOST == "41.8% LOST" and S3C_KBB == "KBB TABLE, 5 YEARS: 45% LEFT" and S3C_SRC_LINES[3] == "950,000+ CARS"
assert "analyzed over 950,000" in _DOC and "MSRPs were inflation-adjusted to 2026 dollars" in _DOC and "average asking price" in _DOC

# ---------------------------------------------------------------- 3D (line 45): by model (NO model names)
S3D_HEAD = "ISEECARS · BY MODEL"
S3D_ROWS = [("LOWEST", ISEECARS["lowest"]), ("AVERAGE", S3C_ISC), ("HIGHEST", ISEECARS["highest"])]       # no model names
S3D_FIG = [f"{v:.1f}%" for _n, v in S3D_ROWS]
S3D_RANGE = f"BY MODEL: {ISEECARS['lowest']:.1f}% TO {ISEECARS['highest']:.1f}%"
S3D_NOTE = "% LOST AFTER 5 YEARS · MODEL NAMES LEFT OUT"
assert S3D_FIG == ["9.6%", "41.8%", "63.1%"] and S3D_RANGE == "BY MODEL: 9.6% TO 63.1%"

# ---------------------------------------------------------------- 3E (line 46): the spread of measures (never one as "the" truth)
S3E_HEAD = "DIFFERENT MEASURES"
kbb_lost_5y = 1 - KBB_LEFT[5]                                              # 55% (KBB's table; its text: "about 55%")
S3E_MARKS = [("ISEECARS", S3C_ISC, f"{S3C_ISC:.1f}% ISEECARS", ("ASKING PRICES · MAR 2026",)),
             ("KBB", kbb_lost_5y * 100, f"{pct(kbb_lost_5y)} KBB", ("TABLE, YEAR 5 · READ 1 JAN 2027",)),
             ("AAA", AAA_DEP_5Y_SHARE_MSRP * 100, f"AAA ≈ {AAA_DEP_5Y_SHARE_MSRP * 100:.0f}%",
              (f"{usd(AAA_DEP_5Y)} ÷ ITS OWN", f"{usd(AAA_MSRP)} AVERAGE MSRP", f"{COMPUTED} · {dmy(AAA_RELEASED)}"))]
S3E_AXIS = "% OF THE NEW PRICE LOST IN 5 YEARS"
S3E_MODELS = f"MODELS: {ISEECARS['lowest']:.1f}–{ISEECARS['highest']:.1f}%"
S3E_STRIP = "EACH MEASURES SOMETHING DIFFERENT"
assert round(kbb_lost_5y * 100) == 55 and "shed about 55% of their original purchase price" in _DOC
assert [m[2] for m in S3E_MARKS] == ["41.8% ISEECARS", "55% KBB", "AAA ≈ 56%"] and round(AAA_DEP_5Y_SHARE_MSRP * 100, 2) == 56.15
assert " ".join(S3E_MARKS[2][3]) == "$22,110 ÷ ITS OWN $39,376 AVERAGE MSRP COMPUTED · 15 SEP 2026" and AAA_MSRP == 39_376   # AAA's basket, never KBB's $51,091

# ---------------------------------------------------------------- 3F (line 47): the hand-off to IV (1B's tag B; 1A's payment tape)
S3F_NEXT = "NEXT: IV · THE LOAN"
S3F_PAY_SRC = "EXPERIAN · Q3 2026 · RELEASED 3 DEC 2026"
S3F_AXIS_MAX = 900
assert S3F_PAY_SRC == SRC_EXP
assert LOOPS[1][0] == "B" and A_PAY == 773

# ---------------------------------------------------------------- the J panel of III (stage-2 review): its sub must not name the
# block before line 38 says "depreciation" (188.62 s): the panel is read during the II->III turn. Stage 1's CHAPTERS stays as it is;
# scene.py reads CHAPTERS_OVERRIDE (like PAYOFF_OVERRIDE).
CHAPTERS_OVERRIDE = {3: (CHAPTERS[3][0], CHAPTERS[3][1], "ONE BLOCK · THREE MEASURES")}
assert CHAPTERS[3] == ("III", "THE COST WITH NO BILL", "DEPRECIATION")               # stage 1's FILM BLOCK untouched
assert all("DEPRECIATION" not in " ".join(v).upper() for v in CHAPTERS_OVERRIDE.values())
assert len(S3E_MARKS) == 3                                                           # "THREE MEASURES" (iSeeCars, KBB, AAA)

# ---------------------------------------------------------------- the U panels of II and III (the payoff written as a chapter closes)
PAYOFF_OVERRIDE.update({3: ("CLOSED · III · THE COST WITH NO BILL", f"ANSWER A: DEPRECIATION · {S2_FIG['Depreciation']} A YEAR",
                            "A RANGE, NOT ONE NUMBER")})
assert PAYOFF[2][1] == "$12,863 A YEAR · NEW CAR · 5 YEARS · 75,000 MILES"      # U2 keeps stage 1's draft (AAA_ASSUME with it)
