# ======================================================================================================================
# ============================== THE STAGE-4 BLOCK (chapter VI and the finale, 1 Jan 2027 UTC): every new on-screen string ==
# Built ONLY from the MODEL BLOCK, the FILM BLOCK and the STAGE-2 / STAGE-3 BLOCKS above (no new research, no new fact).
# Chapter VI recaps figures that already landed in chapters I-V (with their dates, sources and COMPUTED labels) and asks
# questions about them; the finale brings back chapter I's hundred and its three figures with their own units.
# Rule 5 (show a phrase one way) shaped the wording: no label repeats 3+ consecutive words of the line spoken while it shows
# (the habits are gerunds that the voice does not say: "COMPARING LIKE WITH LIKE", "WEIGHING THE PAPERWORK", "TRACKING PAY
# AGAINST PRICES"; line 91 "a fall in real terms" -> "SHORT OF THIS LINE: REAL PAY FALLS"; line 92 "self-reported, sampled,
# and dated" -> "HOUSEHOLDS' OWN ANSWERS · A SAMPLE, NOT A COUNT · DATED: JAN-DEC 2025"; "NO WRITTEN CONTRACT" painted only
# after line 89, which says it). CARE: questions and habits only (no order, no employer, course, app or platform); no
# politics; no group shamed; every measure labelled and never mixed in one line; every figure dated.
# ======================================================================================================================

# ---------------------------------------------------------------- chapter VI: 5F's rack, filled one question at a time
S6_QS = ("WHOSE?", "WHICH MEASURE?", "AVERAGE OR MEDIAN?", "WHOSE NUMBERS?", "WHICH YEAR?")
S6_RACK = "5 QUESTIONS"
S6_HABITS = ("COMPARING LIKE WITH LIKE", "WEIGHING THE PAPERWORK", "TRACKING PAY AGAINST PRICES")   # habits, never orders
S6_BOARD = "3 HABITS"
assert len(S6_QS) == 5 and len(S6_HABITS) == 3 and S5F_RACK == "5 QUESTIONS · 3 HABITS · NOT ADVICE"
assert all(h.split()[0].endswith("ING") for h in S6_HABITS)                                       # gerunds: no orders

# ---------------------------------------------------------------- 6A · FIVE QUESTIONS, THREE HABITS; Q1 WHOSE? (lines 80-82)
S6A_HEAD = "5 QUESTIONS · 3 HABITS"
S6A_NOT = "NOT ADVICE"
S6A_LANES = (C_LANE["sal"], C_LANE["se"], C_LANE["cas"])                                           # 1C's three lanes
S6A_PHOTO = "THE SELF-EMPLOYED WORLD"
S6A_SAL = A_LIT                                                                                  # 23.6% OF WORKERS
S6A_SAL_SUB = A_ONLY                                                                             # THE SALARIED 24 ONLY
S6A_SRC = C_NOTE
assert S6A_SAL == "23.6% OF WORKERS" and S6A_SAL_SUB == "THE SALARIED 24 ONLY" and PER100["sal"] == 24

# ---------------------------------------------------------------- 6B · Q2 WHICH MEASURE? (line 83): 1D's three objects
S6B_HEAD = D_HEAD                                                                                # EACH WORLD, ITS OWN UNIT
S6B_NOTE = "3 UNITS · NEVER ADDED · NEVER ONE SCALE"
S6B_SRC = D_SRC

# ---------------------------------------------------------------- 6C · Q3 AVERAGE OR MEDIAN? (line 84): 2D's queue (WIL)
S6C_HEAD = S2D_HEAD
S6C_TWICE, S6C_TWICE_SUB = S2D_TWICE, S2D_TWICE_SUB                                              # MORE THAN 2× · 2.2× COMPUTED
assert S6C_TWICE_SUB.endswith("= 2.2× · COMPUTED") and wil_avg_to_median > 2                      # "more than twice"

# ---------------------------------------------------------------- 6D · Q4 WHOSE NUMBERS? Q5 WHICH YEAR? (lines 85-86)
S6D_HEAD = "THREE SOURCES"
S6D_SRCS = (("OFFICIAL SURVEY", "PLFS 2025 · HOUSEHOLDS", "SELF-REPORTED · JAN-DEC 2025"),
            ("RESEARCH ESTIMATE", "WORLD INEQUALITY LAB", "INCOME PER ADULT · 2022-23"),
            ("TAX RETURNS", "INCOME TAX DEPT", f"{S5C_STAMP} · AY 2021-22"))
S6D_NOTE = ("DIFFERENT PEOPLE,", "DIFFERENT MEASURES,", "DIFFERENT YEARS")
assert "2022-23" in WIL_2022_23["measure"] and "AY 2021-22" in SRC_ITR and S5C_STAMP == "FILERS ONLY"
S6D_Q5 = "PAY VS PRICES · INDEX, 2022 = 100"
S6D_BEFORE = f"AS PAID {S3A_UP}"                                                                 # AS PAID +11.1% (2022-24)
S6D_AFTER = f"AFTER PRICES: {S3B_REAL}"                                                          # AFTER PRICES: REAL +0.2%
S6D_SPAN = f"2022-24 · {COMPUTED}"
S6D_NEW = "2025: NEW DESIGN"
S6D_SRC = S3B_SRC
assert (S6D_BEFORE, S6D_AFTER) == ("AS PAID +11.1%", "AFTER PRICES: REAL +0.2%") and S3B_REAL_SUB[1] == S6D_SPAN

# ---------------------------------------------------------------- 6E · THREE HABITS: 1 and 2; MORE THAN HALF (lines 87-89)
S6E_HEAD = "THREE HABITS"
S6E_LIKE = "SAME JOB · SAME PLACE"
S6E_MOVES = ((S4F_RECAP[0][0], S4A_RATIO), (S4F_RECAP[1][0], S2B_RATIO))                           # PLACE ≈ 1.5× · JOB ≈ 4.1×
S6E_MOVES_SUB = f"SALARIED AVERAGES · {S4F_NOTE}"
S6E_HEADLINE = "ONE HEADLINE AVERAGE MIXES BOTH"
S6E_PAPER = f"{ILLUSTRATION} · A GENERIC NEWSPAPER · NO REAL TEXT"
S6E_SQ = ("CONTRACT", "PAID LEAVE", "SOCIAL SECURITY")
S6E_SQ_SUB = "PF/PENSION · HEALTH"
S6E_SQ_HEAD = "SHARE WITHOUT · NON-FARM SALARIED EMPLOYEES · 2025"
S6E_SQ_VAL = S4D_VAL                                                                              # 58.2% / 47.3% / 51.7% (4D)
S6E_PAY = "PAY = ₹ + PAPERWORK"
S6E_FIG = S4D_VAL[0]
S6E_FIG_LAB = S4D_SQ[0][0]                                                                        # painted after line 89
S6E_SRC = S4D_SRC
assert S6E_MOVES == (("PLACE", "≈ 1.5×"), ("JOB", "≈ 4.1×")) and S6E_FIG == "58.2%" and C25["no_written_contract"] > 50
assert S6E_FIG_LAB == "NO WRITTEN CONTRACT" and S4D_SS_NOTE.startswith("NO SOCIAL SECURITY: NONE OF PF/PENSION")

# ---------------------------------------------------------------- 6F · HABIT 3; A RAISE UNDER PRICES; THE DATA (lines 90-92)
S6F_HEAD = "PAY VS PRICES, YEARLY"
S6F_ROWS = S3C_ROWS                                                                              # 3C: ₹19,316 / ₹21,889 / ₹22,699
S6F_CALC, S6F_PARTS, S6F_TICKS, S6F_NOTE, S6F_NEW = S3C_CALC, S3C_PARTS, S3C_TICKS, S3C_NOTE, S3C_NEW
S6F_LINE = "SHORT OF THIS LINE: REAL PAY FALLS"                                                   # line 91, re-worded
S6F_GHOST = ("A SMALLER RAISE", f"{ILLUSTRATION} · NO REAL VALUE")
S6F_DATA_HEAD = "HOW THE SURVEY COUNTS"
S6F_DATA = ("HOUSEHOLDS' OWN ANSWERS", "A SAMPLE, NOT A COUNT", "DATED: JAN-DEC 2025")           # line 92, re-worded
assert S6F_ROWS[1][1] == "₹21,889" and salary_2022_in_2025_rupees < r25["p"] and SURVEY_2025["period"] == "January-December 2025"
assert "SELF-REPORTED" in SELF_REPORTED and "sampling fluctuations" in _DOC

# ---------------------------------------------------------------- U6 (the chapter's payoff): stage 1's accent plate said line 95's
# words ("ONE NUMBER NEVER ...") before the finale; it now names the chapter's own offer
PAYOFF_OVERRIDE.update({6: ("CLOSED · VI · QUESTIONS TO ASK", "WHOSE? WHICH MEASURE? WHICH YEAR?", S5F_RACK)})

# ---------------------------------------------------------------- the finale: chapter I's hundred, every figure lit, each with its unit
S7_HEAD = f"AVERAGES · {SRC_PLFS.split(' · RELEASED')[0]}"                                        # AVERAGES · PLFS 2025 · JAN-DEC 2025
S7_ROWS = tuple((k, PER100[k], FIG[k], MEASURE[k].replace("₹ ", "")) for k in ("sal", "se", "cas"))
S7_NOSUM = "NO SUM · NO SINGLE FIGURE"
END_ROWS = (EDUCATION, "EVERY FIGURE DATED AND SOURCED", "TAX RULES CHANGE")
assert S7_HEAD == "AVERAGES · PLFS 2025 · JAN-DEC 2025"
assert S7_ROWS == (("sal", 24, "₹22,699", "/ MONTH"), ("se", 56, "₹14,861", "GROSS / 30 DAYS"), ("cas", 20, "₹453", "/ DAY WORKED"))
assert sum(r_[1] for r_ in S7_ROWS) == 100 and END_ROWS[0] == "FOR EDUCATION ONLY · NOT FINANCIAL OR CAREER ADVICE"
