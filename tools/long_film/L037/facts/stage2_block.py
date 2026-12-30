# =====================================================================================================================
# ============================== THE STAGE-2 BLOCK (30 Dec 2026): chapters II-III (lines 26-58) =======================
# =====================================================================================================================
# Every on-screen string of chapters II and III that stage 1's FILM BLOCK does not already hold, each computed from the
# MODEL BLOCK / FILM BLOCK above and asserted. No new research: every figure is the research file's (or arithmetic on it).
# Names start with S2_ (chapter II) or S3_ (chapter III). Rule 5: none of these strings repeats 3+ consecutive words of
# the line spoken while it is on screen (checked with rule437.py; the RECREATION quote S3_FALLACY_Q is the exception).

# ------------------------------------------------------------------------- II-A (26-28): turn the rate over, three racks
S2_HEAD_A = "FROM A RATE TO A MULTIPLE"
S2_NOTE_A = "COMPUTED · MULTIPLE = 1 ÷ STARTING RATE"
S2_UNIT_ALT = "1 GLASS = 1 YEAR'S SPENDING"                 # F.UNIT_S re-worded: line 27 says "year of spending"
S2_FRAC = ("4", "100")                                     # the brass weight's face: 4 over 100 (= 4%)
assert int(S2_FRAC[0]) / int(S2_FRAC[1]) == BENGEN_RATE == RATES[0]
S2_RATE_EQ = "4% = 4 ÷ 100"
S2_FLIP_EQ = "1 ÷ 0.04 ="                                  # then "25" lands on "twenty-five"
S2_FLIP_N = round(1 / BENGEN_RATE)
assert abs(1 / 0.04 - 25) < 1e-9 and S2_FLIP_N == 25 == MULT[0.04] == GLASSES_A
S2_ROWS = [("4%", "25×"), ("3.5%", "≈ " + "{:.1f}".format(MULT[0.035]) + "×"), ("3%", ("33", "⅓×"))]   # 33⅓ via frac_text
S2_ROW_N = [MULT[0.04], MULT[0.035], MULT[0.03]]           # 25 / 28.57 / 33.33 glasses on ONE scale
assert S2_ROWS[1][1] == "≈ 28.6×" and abs(S2_ROW_N[2] - 100 / 3) < 1e-9 and MULT_S[0.035] == "28.6×"
assert round(MULT[0.035]) == 29 and round(MULT[0.03]) == 33                     # "about twenty-nine / thirty-three"

# ------------------------------------------------------------------------- II-B (29-32): the hidden assumption
S2_HEAD_B = "HOW LONG 25 GLASSES LAST"
S2_HIDDEN = "THE HIDDEN ASSUMPTION"                         # the card turned over on "assumption"
S2_HIDDEN_SUB = ("RETURNS = INFLATION", "NO REAL GROWTH · NO TAX OR FEES")
S2_NOTE_B = ILLUSTRATION + " · " + UNIT_S
S2_EACH = ("ONE GLASS = 1/25 OF THE POT AT THE START", "VALUED AT TODAY'S PRICES")
assert abs(1 / GLASSES_A - BENGEN_RATE) < 1e-12                                   # one glass = 1/25 = 4% of the pot
S2_YEARS = int(round(ZERO_REAL_YEARS))                      # 25: returns = inflation -> exactly 25 years
assert S2_YEARS == 25 and abs(ZERO_REAL_YEARS - 25) < 1e-6 and HORIZON == 30
S2_YEARS_S = "YEARS"
S2_NOT30 = "NOT 30"
S2_SLOTS_S = "YEARS 26–30: NOTHING LEFT"
S2_RULER = {0: "1", 4: "5", 9: "10", 14: "15", 19: "20", 24: "25", 29: "30"}      # year labels under notches 1..30
S2_RULER_HEAD = "YEAR"

# ------------------------------------------------------------------------- II-C (33-36): growth stretches it
S2_HEAD_C = "WHAT GROWTH ADDS"
S2_NOTE_C = "ILLUSTRATION · STEADY RETURNS, COMPUTED · " + UNIT_S       # never "steady returns one" (line 35)
S2_GLASSES_25 = "THE 25 GLASSES"
S2_GROWTH = "+ GROWTH ON THE MONEY STILL IN THE POT"
S2_REAL_S = "≈ " + REAL_NEEDED_S                            # ≈ +1.3% A YEAR ABOVE INFLATION
assert S2_REAL_S == "≈ +1.3% A YEAR ABOVE INFLATION"
assert abs(annuity_due_factor(REAL_NEEDED[0.04], HORIZON) - GLASSES_A) < 1e-6    # at +1.31% real, 25 glasses pay 30 years
S2_US_HEAD = "$ EXAMPLE · $1M · $40,000 + 3% A YEAR (3% INFLATION ASSUMED)"
assert POT_US[0.04] == 1_000_000 and SPEND_US == 40_000 and INFL_US == 0.03
S2_TUBE_LAB = ("1 POINT ABOVE", "2 POINTS ABOVE")           # steady returns 4% / 5% with 3% inflation
assert abs(RETURNS_GRID_US[0] - INFL_US - 0.01) < 1e-12
assert abs(RETURNS_GRID_US[1] - INFL_US - 0.02) < 1e-12
S2_TUBE_FIG = ("≈ {:.1f} YEARS".format(US_1PT), "≈ {:.1f} YEARS".format(US_2PT))
assert S2_TUBE_FIG == ("≈ 28.5 YEARS", "≈ 33.6 YEARS")
S2_AXIS = [0, 5, 10, 15, 20, 25, 30, 35]
S2_AXIS_HEAD = "YEARS"

# ------------------------------------------------------------------------- II-D (37-38): capital, not just growth
S2_HEAD_D = "CAPITAL, NOT JUST GROWTH"
S2_NOTE_D = "ILLUSTRATION · STEADY RETURNS · COMPUTED · " + UNIT_S
S2_GROWTH_GL = HORIZON - S2_YEARS                           # 5 glasses' worth come from growth (30 - 25)
assert S2_GROWTH_GL == 5
S2_TOP_FIG = "THE 4% RULE"
S2_TOP_SUB = "· 25 + 5 FROM GROWTH"
S2_EMPTY_FIG = "EMPTIED TO ZERO"
S2_EMPTY_SUB = "THE CAPITAL GOES, NOT ONLY THE GAINS"
S2_FROM_GROWTH = "FROM GROWTH"
S2_BOT_FIG = "3% START"
S2_BOT_N = ("33", "⅓")                                      # 33⅓ glasses (frac_text)
S2_BOT_SUB = "GLASSES"
S2_LOST_GL = GLASSES_B - HORIZON                            # 3⅓ glasses' worth eaten by a real return of -0.71%
assert abs(S2_LOST_GL - 10 / 3) < 1e-9
assert abs(annuity_due_factor(REAL_NEEDED[0.03], HORIZON) - GLASSES_B) < 1e-6    # 33⅓ glasses pay 30 years at -0.71% real
S2_REAL3_S = "≈ " + REAL_3_S.replace("-", "−") + " REAL A YEAR"                  # ≈ −0.7% REAL A YEAR
assert S2_REAL3_S == "≈ −0.7% REAL A YEAR"
S2_STILL30 = "STILL 30 YEARS"
S2_MARK30 = "30 YEARS"

# ------------------------------------------------------------------------- II-E / F (39-40): uneven years; order vs average
S2_HEAD_E = "REAL YEARS ARE UNEVEN"
S2_NOTE_E = "YEARLY RETURNS · ILLUSTRATION · NOT DATA"
S2_STEADY_S = "THE STEADY ASSUMPTION"
S2_UNEVEN = [0.55, -0.35, 0.95, 0.15, -0.75, 1.0, 0.4, -0.2, 0.8, -0.55, 0.3, 0.7]   # a SHAPE only (no figures shown)
S2_STEADY = 0.30                                            # the steady bar height in the same shape units
assert abs(sum(S2_UNEVEN) / len(S2_UNEVEN) - 0.25) < 0.01   # the uneven shape averages about the steady line
S2_HEAD_F = "SAME CARDS, ANOTHER ORDER"
S2_ROW_LAB = ("ONE ORDER", "REVERSED")
S2_ORDER_S = "ORDER > AVERAGE"
S2_AVG_S = "AVERAGE: UNCHANGED"
NEXT_III = ("NEXT: III", "ORDER OF RETURNS")               # not "the order of": line 40 says it

# ------------------------------------------------------------------------- III-A (41-44): two retirees, the same 30 cards
S3_HEAD_A = "TWO RETIREES"
S3_NOTE = "ILLUSTRATION · SAME 30 RETURNS IN OPPOSITE ORDER · NOT REAL DATA"
S3_WHO = ("RETIREE", "A", "B")
S3_POT_S = "$1M EACH = 25 GLASSES OF $40,000"
assert 25 * SPEND_US == 1 * M == POT_US[0.04]
S3_SPEND = ("$40,000 IN YEAR 1", "THEN +3% A YEAR")
S3_SPEND_W = [usd(YEARLY_NEED_US[k]) for k in range(3)]   # $40,000 / $41,200 / $42,436 (the glasses grow)
assert S3_SPEND_W == ["$40,000", "$41,200", "$42,436"]
S3_STEP = "+3%"
S3_AVG_S = "AVERAGE: {:.0f}% A YEAR".format(seq_avg * 100)
assert S3_AVG_S == "AVERAGE: 6% A YEAR"
S3_RET = list(SEQ_BAD_FIRST)                                # A's order (B's is reversed)
S3_RET_S = list(SEQ_RETURNS_S)                              # −20% −10% −6% +8% ...
S3_RUN_S = "+8% × 27"
assert S3_RET[3:] == [0.08] * 27 and S3_RUN_S == SEQ_RETURNS_S[3] + " × " + str(len(SEQ_BAD_FIRST) - 3)
S3_SWAP_S = "B: THE SAME CARDS, END FOR END"

# ------------------------------------------------------------------------- III-B / C (45-49): A's run, B's run
S3_HEAD_B = "RETIREE A: THE LOSSES COME FIRST"
S3_HEAD_C = "RETIREE B: THE LOSSES COME LAST"
S3_GLASS_S = "1 GLASS = $40,000"
S3_POT_A = [r["end"] / SPEND_US for r in SEQ_A]             # A's pot in $40,000 glasses after each year (0 in year 23)
S3_POT_B = [r["end"] / SPEND_US for r in SEQ_B]             # B's: 25.9 ... 75.1 (year 27) ... 45.8 (year 30)
assert len(S3_POT_A) == SEQ_A_EMPTY_YEAR == 23 and S3_POT_A[-1] == 0 and len(S3_POT_B) == 30
assert round(S3_POT_A[0], 1) == 19.2 and round(max(S3_POT_B), 1) == 75.1 and round(S3_POT_B[-1], 1) == 45.8
S3_A_YEAR = str(SEQ_A_EMPTY_YEAR)                           # "23"
S3_A_YEAR_S = ("YEAR", "THE POT IS EMPTY")
S3_WITHDRAW_S = "WITHDRAWALS: $40,000, THEN +3% A YEAR"
S3_SWAP_HINT = "SAME 30 CARDS · B GETS THEM END FOR END"
S3_A_SHORT = "A: EMPTY IN YEAR {}".format(SEQ_A_EMPTY_YEAR)
S3_B_END = SEQ_B_END_S                                      # ≈ $1.8 MILLION
S3_B_GL = round(seq_b_end / SPEND_US)                       # ≈ 46 glasses of $40,000
assert S3_B_GL == 46
S3_B_GL_S = "≈ {} GLASSES OF $40,000".format(S3_B_GL)
S3_SAME = ("RETURNS: SAME", "AVERAGE: SAME", "ORDER: REVERSED")   # three cards (one string would type line 49)

# ------------------------------------------------------------------------- III-D (50-51): selling low; Bengen's warning
S3_HEAD_D = "WHY THE ORDER MATTERS"
S3_NOTE_D = "ILLUSTRATION · A 20% FALL IN YEAR 1, THEN A RECOVERY"
S3_FALL = SEQ_BAD_FIRST[0]                                  # -20%: each glass is worth 0.8
S3_SELL_GL = 1 / (1 + S3_FALL)                              # 1.25 glasses sold to raise one year's spending
assert abs(S3_SELL_GL - 1.25) < 1e-12
S3_PRICES_DOWN = "PRICES −20%"
S3_SOLD_S = ("1¼ GLASSES SOLD", "FOR ONE YEAR'S SPENDING")
S3_MEASURE_S = "ONE YEAR'S SPENDING"
S3_RECOVER_S = ("PRICES RECOVER", "THE SOLD SAND MISSES IT")
S3_FALLACY_Q = BENGEN_Q["fallacy"]                          # exact, on a RECREATION page
S3_FALLACY_HEAD = "W. BENGEN · OCT 1994"
S3_FALLACY_FOOT = "RECREATION · HIS WORDS"

# ------------------------------------------------------------------------- III-E (52-54): Morningstar's simulations (3 Dec 2025)
S3_HEAD_E = "MORNINGSTAR · DEC 2025 · SIMULATIONS"
S3_NOTE_E = SRC_MSTAR[2025].replace("MORNINGSTAR · ", "") + " · A RESEARCH SOURCE"   # PUBLISHED 3 DEC 2025 ("FOR 2026")
MSTAR_TRIALS, MSTAR_SUCCESS_MIN = 1000, 900                 # research file [MSTAR-2025]: "Monte Carlo, 1,000 trials,
assert MSTAR_SUCCESS_MIN / MSTAR_TRIALS == 0.90             #  success = at least 900 end positive" (the 90% base case)
S3_TRIALS_S = ("1,000 SIMULATED TRIALS", "PASS = AT LEAST 900 END WITH MONEY LEFT")
S3_FAILED_HEAD = "THE TRIALS THAT RAN OUT:"
S3_FAIL_FIG = SEQ_FAIL_S.upper()                            # NEARLY 70%  (as facts.py words it)
S3_FAIL_SUB = "INVESTMENTS DOWN BY YEAR 5"
S3_GOOD_HEAD = "GAINS IN THE FIRST 5 YEARS:"
S3_GOOD_FIG = SEQ_GOOD5_S.replace("only ", "").replace("a ", "").replace(" chance", "").upper()   # ABOUT 4%
S3_GOOD_SUB = "LATER RAN OUT"
assert S3_FAIL_FIG == "NEARLY 70%" and S3_GOOD_FIG == "ABOUT 4%"
S3_FAIL_FILL, S3_GOOD_FILL = 0.68, 0.04                     # the share tubes' fill (a picture: "nearly 70%", "about 4%")

# ------------------------------------------------------------------------- III-F (55-58): inflation early; 1966; loop A answered
S3_HEAD_F = "WHEN PRICES JUMP EARLY"
S3_THERMO_S = "PRICES"
S3_THERMO_TICKS = {10: "+10%", 20: "+20%", 30: "+30%"}      # the thermometer's scale (not facts)
S3_1966 = str(BENGEN_WORST_START)                           # "1966" (Bengen's worst start, Oct 1994)
S3_1966_SUB = "BENGEN'S HARDEST START"
S3_INFL_FIG = SEQ_1966_S.upper().replace("25%", "+25%")     # MORE THAN +25%
S3_INFL_SUB = "IN THE FIRST 5 YEARS"
S3_INFL_SRC = "MORNINGSTAR · DEC 2025 (THE 1966 RETIREE)"
assert S3_INFL_FIG == "MORE THAN +25%" and MSTAR_2025["y1966"]["infl_5y"] == "more than 25%"
S3_EVENSO = ("EVEN SO: 4% LASTED", "33 YEARS")
S3_EVENSO_FIG = str(BENGEN_SHORTEST_50_50)
S3_EVENSO_SRC = "BENGEN · OCT 1994"
assert BENGEN_SHORTEST_50_50 == 33 and BENGEN_RATE == 0.04
S3_GOAL_S = "30 YRS"                                      # as 1E wrote it
S3_LOOP_A = ("QUESTION A", "WHICH START YEARS NEARLY FAILED?", "ANSWERED: STARTS LIKE 1966")
assert LOOPS[0][0] == "A"
NEXT_IV = ("NEXT: IV", "ESTIMATES, DATED")                  # not "what researchers say": line 58 asks it
assert NEXT_IV[1] == CHAPTERS[4][2]
