# =====================================================================================================================
# ============================== THE STAGE-4 BLOCK (30 Dec 2026): chapter VI (lines 87-107), the finale (108-110) ======
# =====================================================================================================================
# Every on-screen string of chapter VI and the finale that the blocks above do not already hold, each computed from the
# MODEL BLOCK / FILM BLOCK / STAGE-2-3 BLOCKS above and asserted. No new research. Names start with S6_ (chapter VI) or
# END_ (the finale); PAYOFF_OVERRIDE softens stage 1's U5 wording and sets U6.

# ------------------------------------------------------------------------- U5: neutral wording for the EPS-95 fact
assert EPS_SHARE_S > 50                                     # "most" = more than half (60% of 8.15 million, 31 Mar 2025)
PAYOFF_OVERRIDE = {5: ("STOP V · INDIA", "HIGHER INFLATION · A LONG TAIL · EPS-95: MOST UNDER {}".format(inr(1500)),
                       "STUDIES: 3–3.5%")}
assert PAYOFF_OVERRIDE[5][1] == "HIGHER INFLATION · A LONG TAIL · EPS-95: MOST UNDER ₹1,500"   # (a month: 5E says so)
assert PAYOFF_OVERRIDE[5][2] == PAYOFF[5][2]

# ------------------------------------------------------------------------- VI-A (87-92): three levers; loop C; flexibility
S6_HEAD_A = "THREE LEVERS"
S6_NOTE_A = "1 FLEXIBILITY · 2 OTHER INCOME · 3 GUARANTEED INCOME"      # the three levers (their sources sit with them)
S6_LOOP_C = ("QUESTION C", LOOPS[2][1], LOOPS[2][2], "ANSWERED: LEVERS 1, 2 AND 3")     # 1B's question C, answered here
S6_LEVER = {1: ("LEVER 1", "FLEXIBILITY"), 2: ("LEVER 2", "OTHER INCOME"), 3: ("LEVER 3", "GUARANTEED INCOME")}
assert [v[1] for v in S6_LEVER.values()] == PAYOFF[6][1].split(" · ")           # the U6 payoff names the same three
# Bengen 1994: the 1929 retiree who cut his 1930 withdrawal by 5% had 20% more wealth by 1949 (no new figure: CUT_S)
S6_BEN_HEAD = "BENGEN · OCT 1994 · {} RETIREE".format(BENGEN_CUT["year"] - 1)
assert S6_BEN_HEAD == "BENGEN · OCT 1994 · 1929 RETIREE"
S6_CUT = "A {}% CUT IN {}".format(CUT_S[0], BENGEN_CUT["year"])
S6_MORE = "{}% MORE WEALTH BY {}".format(CUT_S[1], BENGEN_CUT["year"] + 19)
assert (S6_CUT, S6_MORE) == ("A 5% CUT IN 1930", "20% MORE WEALTH BY 1949") and BENGEN_1929["start"] == 500_000
S6_BEN_TUBES = ("NO CUT", "{}% CUT".format(CUT_S[0]))
S6_BEN_SCALE = "WEALTH IN 1949 · NO CUT = 100"                  # the tubes: 100 and 100 x (1 + 20%) = 120 (a picture)
S6_BEN_VALS = (100.0, 100.0 * (1 + BENGEN_CUT["more_by_1949"]))
assert abs(S6_BEN_VALS[1] - 120.0) < 1e-9
# Morningstar, published 3 Dec 2025: 3.9% for steady inflation-adjusted spending; flexible methods up to 5.7%
S6_MS_HEAD = "MORNINGSTAR · PUBLISHED DEC 2025"
S6_MS_ROWS = (("STEADY, INFLATION-ADJUSTED:", "{:.1f}%".format(MSTAR[2025]["rate"])),
              ("FLEXIBLE METHODS: UP TO", "{:.1f}%".format(FLEX_MAX_S)))
assert S6_MS_ROWS[0][1] == "3.9%" and S6_MS_ROWS[1][1] == "5.7%" and MSTAR[2025]["published"] == "3 Dec 2025"
S6_MS_VALS = (MSTAR[2025]["rate"], FLEX_MAX_S)
S6_MS_SCALE = {0: "0", 2: "2%", 4: "4%", 6: "6%"}                # the tubes' scale: 0-6% (never from 3%)
S6_TRADE = ("TRADE-OFF:", "YEARLY SPENDING MOVES")              # not "the trade-off: spending that ..." (line 91)
S6_TRADE_NOTE = ILLUSTRATION + " · NOT DATA"
S6_SPEND_Q = BENGEN_Q["spending"]                               # exact, on a RECREATION page (from "it does not depend")
assert S6_SPEND_Q.startswith("it does not depend") and S6_SPEND_Q.endswith("his spending.")
S6_SPEND_HEAD = "W. BENGEN · OCT 1994"
S6_SPEND_FOOT = "RECREATION · HIS WORDS"

# ------------------------------------------------------------------------- VI-B (93-95): other income (COMPUTED at 4%)
S6_NOTE_B = "COMPUTED AT A 4% START · " + S2_UNIT_ALT + " · " + "$ AND ₹ ARE SEPARATE EXAMPLES"
S6_ROW_IN = "₹ EXAMPLE · 25 GLASSES OF {} = {}".format(lakh_s(SPEND_IN), ROW_A_SUM)
S6_ROW_US = "$ EXAMPLE · 25 GLASSES OF {} = {}".format(usd(SPEND_US), ROW_A_USD)
assert S6_ROW_IN == "₹ EXAMPLE · 25 GLASSES OF ₹6 LAKH = ₹1.5 CRORE" and S6_ROW_US == "$ EXAMPLE · 25 GLASSES OF $40,000 = $1,000,000"
S6_INC_IN = ("+ {} / YEAR".format(OTHER_INCOME_S[0]), "WORK · RENT · PENSION")          # not "from work, rent" (line 94)
S6_INC_US = ("+ {} / YEAR".format(OTHER_INCOME_S[2]),)                 # not "$10,000 a year" (line 95)
S6_LESS_IN = "{} LESS POT".format(OTHER_INCOME_S[1])            # ₹25 LAKH LESS POT
S6_LESS_US = "{} LESS".format(OTHER_INCOME_S[3])                # $250,000 LESS
S6_KEEP_IN = GLASSES_A - OTHER_INCOME_CUT_IN[0.04] / SPEND_IN   # 25 - 4.17 = 20.83 glasses still needed
S6_KEEP_US = GLASSES_A - OTHER_INCOME_CUT_US / SPEND_US         # 25 - 6.25 = 18.75
S6_FEWER_IN = "≈ {:.1f} GLASSES FEWER · COMPUTED".format(GLASSES_A - S6_KEEP_IN)
S6_FEWER_US = "6¼ GLASSES FEWER · COMPUTED"
assert S6_LESS_IN == "₹25 LAKH LESS POT" and S6_LESS_US == "$250,000 LESS" and S6_FEWER_IN == "≈ 4.2 GLASSES FEWER · COMPUTED"
assert abs(GLASSES_A - S6_KEEP_US - 6.25) < 1e-9 and abs(OTHER_INCOME_CUT_IN[0.04] - 1 * LAKH * GLASSES_A) < 1e-6

# ------------------------------------------------------------------------- VI-C (96-98): guaranteed income (concepts only)
S6_KINDS = ("PENSION", "ANNUITY")
S6_CONCEPT = "CONCEPTS ONLY · NO PRODUCT, INSURER OR SCHEME SHOWN"
S6_TUBES_C = ("EACH TUBE: ONE YEAR'S SPENDING", "GOLD: THE GUARANTEED SHARE")
S6_TUBES_NOTE = ILLUSTRATION + " · PRICES +3% A YEAR (AS IN V) · NO FIGURES"
assert INFL_US == 0.03
S6_SS = ("SOCIAL SECURITY (US)", "A YEARLY COST-OF-LIVING RAISE", "MORNINGSTAR · 3 DEC 2025")
assert "cost-of-living adjustment" in LEVERS["guaranteed income"] and "3 Dec 2025" in LEVERS["guaranteed income"]
S6_EACH = "EACH LEVER: A LOWER NUMBER OR A SAFER ONE"

# ------------------------------------------------------------------------- VI-D (99-103): what to take away (rule 5: re-worded)
S6_HEAD_D = "WHAT TO TAKE AWAY"
S6_NOTE_D = "GENERAL LESSONS FROM THIS FILM · NOT PERSONAL ADVICE"
S6_LES = {1: ("ONE YEAR'S SPENDING", "× A MULTIPLE"),
          2: ("25×: A FIRST ESTIMATE", "BUILT ON US HISTORY"),
          3: ("CHECK:",),
          4: ("INDIA: HIGHER INFLATION,", "A LONG TAIL", "SAFER: START LOWER OR FLEX")}
S6_LES_TAGS = ("YEARS", "INFLATION", "FEES")
S6_LES2_SUB = "BENGEN · {} START YEARS".format(TEST_N_S)
S6_LES4_SUB = "RESEARCHERS: " + S5_RANGE                       # Raju & Saraogi, 2024 (5C)
S6_LES4_TH = S5_TH_FIG[0]                                       # ≈ 6.1% (World Bank, 2000-2024: 5A)
assert S6_LES2_SUB == "BENGEN · 51 START YEARS" and S6_LES4_SUB == "RESEARCHERS: 3–3.5%" and S6_LES4_TH == "≈ 6.1%"
# stage 1's drafts, re-worded so no card repeats 3+ consecutive spoken words
assert LESSONS[0] == "KNOW YOUR YEARLY SPENDING" and LIMITS[0] == "PAST US DATA"

# ------------------------------------------------------------------------- VI-E (104-106): start early, review yearly, the limits
S6_EARLY = ("START EARLY", "MORE YEARS TO FILL THE GLASSES", "SCHEMATIC · NO FIGURES")
S6_EARLY_ROWS = ("EARLIER START", "LATER START")
S6_REVIEW = ("REVIEW YEARLY", "SPENDING · POT · ASSUMPTIONS")
S6_LIMITS = ("THE LIMITS", "PAST DATA", "UNKNOWN FUTURE", "TAXES · FEES · HEALTH COSTS")
S6_PAST_SUB = "US HISTORY"
S6_TODAY = "TODAY"
S6_FEES_SUB = "1% FEES: {:.1f}% TO {:.1f}%".format(FEES_S[0], FEES_S[1])
S6_FEES_SRC = "MORNINGSTAR · DEC 2025"
assert S6_FEES_SUB == "1% FEES: 3.9% TO 3.4%"

# ------------------------------------------------------------------------- VI-F (107): a starting point; the honesty lines in the world
S6_START = ("A STARTING POINT,", "NOT PERSONAL ADVICE")          # not "a rule of thumb ... not advice for anyone" (line 107)
S6_ROWS_F = (ROW_A_X, ROW_B_X)                                  # 25× / 33⅓× (1A's two rows again)
S6_HONEST = (NOT_ADVICE, PAST_RESULTS)
PAYOFF_OVERRIDE[6] = PAYOFF[6]                                  # stage 1's U6 payoff, kept

# ------------------------------------------------------------------------- the finale: the closing rows under the wall
END_ROWS = (NOT_ADVICE, PAST_RESULTS)
assert " · ".join(END_ROWS) == "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · PAST RESULTS DON'T GUARANTEE FUTURE RETURNS"
