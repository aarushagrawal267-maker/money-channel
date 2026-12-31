# =====================================================================================================================
# ============================== THE STAGE-4 BLOCK (31 Dec 2026): chapter VI (lines 81-95) + the finale (96-97) =========
# =====================================================================================================================
# Every on-screen string of chapter VI and the finale, computed from the MODEL BLOCK, the FILM BLOCK and the STAGE-2 /
# STAGE-3 BLOCKS above and asserted. The RBI's words are checked word for word against the research file's docstring with
# stage 2's _q / _in_doc. Nothing here changes a figure the voice says. No new research; no figure typed by hand (every
# number below is read from a constant above or computed from one). Rule 5 (show a phrase one way) re-wordings are noted.

# ------------------------------------------------------------------------- dated source labels (stage 4)
SRC_GOV1226 = "RBI · 4 DEC 2026"                             # [RBI-GOV-2026-12] Governor's statement (no name shown)
SRC_MOSPI = "MoSPI · PROVISIONAL"                            # [MOSPI-CPI-NOV2026] (press release 14 Dec 2026)
SRC_USCPI = "BLS CPI-U VIA FRED"                             # [FRED-CPI] CPIAUCNS, Nov 2025 -> Nov 2026
assert _in_doc("Governor's Statement, December 4, 2026", "November, 2026 is 6.17%", "(provisional)",
               "US BLS CPI-U, not seasonally adjusted (FRED CPIAUCNS)", "4.00-4.25% 10 Dec 2026",
               "6.00 per cent", "moderated to average US$ 93.3 per barrel in November")

# ------------------------------------------------------------------------- VI · WHAT YOU CAN TAKE (lines 81-95)
# The four habits, as a rail of four numbered slips at the foot of 6B-6E (lit on "One" / "Two" / "Three" / "Four"). Rule 5:
# nothing types three spoken words of the line it is seen in (FOUR HABITS · NO FORECASTS -> HABITS, NOT PREDICTIONS; "plan
# in rupees, with a cushion" -> BUDGET THE ₹ COST / PLUS A BUFFER; "a new low is a headline, not a signal" -> A LOW IS NEWS /
# NOT A PREDICTION; "watch the drivers, not the daily tick" -> WATCH THE CAUSES / NOT DAILY MOVES; "the RBI smooths the
# speed" -> RBI DAMPS SPEED / NO TARGET LEVEL).
S6_HABITS = (("BUDGET THE ₹ COST", "PLUS A BUFFER"), ("A LOW IS NEWS", "NOT A PREDICTION"),
             ("WATCH THE CAUSES", "NOT DAILY MOVES"), ("RBI DAMPS SPEED", "NO TARGET LEVEL"))
S6_HABIT_N = ("1", "2", "3", "4")

# 6A (81-82) fast falls hurt: 2013 and 2026 side by side on ONE coin size; the RBI's own words (4 Dec 2026, para 17)
S6A_HEAD = "WHEN IT FALLS FAST"
S6A_UNIT = UNIT_COIN + " · ONE SCALE FOR BOTH ROWS"
S6A_R13 = dict(title="2013 · " + SRC_RBI_REF, r0=S3C_R0, r1=S3C_R1, r1_sub=S3C_R1_SUB, days=S3C_DAYS)       # 22 MAY · ₹55.52 -> ₹68.36
S6A_R26 = dict(title="2026 · " + SRC_FBIL, r0=S4A_R0, r1=(LOW_2026_S, RECORD_2026["rate"]), low_t=S4A_LOW_T, low_f=S4A_LOW_F)
assert S6A_R13["r0"][0] == "22 MAY · ₹55.52" and S6A_R13["r1"][0] == "₹68.36" and S6A_R13["days"] == "98 DAYS"
assert S6A_R26["r1"][0] == "₹96.84" and S6A_R26["low_t"] + ": " + S6A_R26["low_f"] == LOW_2026_LABEL
S6A_Q = _q("“Exchange rate adjustments can be absorbers", "or amplifiers of macroeconomic shocks,",
           "depending on the scale of movement…”")
S6A_Q_HEAD = (SRC_GOV1226, SRC_GOV_DOC + " · PARA 17")

# 6B (83-85) habit 1: the same $50,000 (ILLUSTRATION) in the taper tantrum, 22 May -> 28 Aug 2013 (98 days, RBI reference
#    rates): ≈ ₹27.8 lakh -> ≈ ₹34.2 lakh (COMPUTED); the gap a buffer would have had to cover: + ≈ ₹6.4 lakh (COMPUTED)
S6B_HEAD = "HABITS, NOT PREDICTIONS"
S6B_PAID = ("PAID IN DOLLARS:", "DEGREE", "TRIP", "LOAN ABROAD")       # lit on "dollars" / "degree" / "trip" / "loan"
S6B_L = tuple(x / LAKH for x in tuition_2013)                         # 27.761, 34.181 lakh
S6B_GAP_N = S6B_L[1] - S6B_L[0]                                       # 6.42 lakh
S6B_T1 = (f"≈ ₹{S6B_L[0]:.1f} LAKH", dmy(TAPER_2013["signal"]), f"{inr(TAPER_2013['rate_signal'])} · RBI")
S6B_T2 = (f"≈ ₹{S6B_L[1]:.1f} LAKH", dmy(TAPER_2013["low"]), f"{inr(TAPER_2013['rate_low'])} · RBI")
S6B_USD = ("$50,000 · THE SAME SUM", ILLUSTRATION + " · " + COMPUTED + " FROM RBI REFERENCE RATES")
S6B_GAP = (f"+ ≈ ₹{S6B_GAP_N:.1f} LAKH", "IN 98 DAYS · " + COMPUTED)
S6B_BUF = "BUFFER"
assert S6B_T1 == ("≈ ₹27.8 LAKH", "22 MAY 2013", "₹55.52 · RBI") and S6B_T2 == ("≈ ₹34.2 LAKH", "28 AUG 2013", "₹68.36 · RBI")
assert S6B_GAP[0] == "+ ≈ ₹6.4 LAKH" and TUITION_USD == 50_000 and taper_days == 98
assert abs(S6B_GAP_N - TUITION_USD * (TAPER_2013["rate_low"] - TAPER_2013["rate_signal"]) / LAKH) < 1e-9

# 6C (86-87) habit 2: May's weakest reference rate stepped back to 23 Dec 2026 on 4A's scale (both FBIL; never "record")
S6C_HEAD = "AFTER THE LOW"
S6C_LOW = (S4A_LOW_T + ":", S4A_LOW_F)                                # the exact LOW_2026_LABEL, on two lines
S6C_NOW = (LATEST_S, LATEST_LABEL.replace(LATEST_S + " PER DOLLAR · ", ""))   # ₹92.91 / 23 DEC 2026 · FBIL REFERENCE RATE
S6C_ROW_SRC = "RUPEES FOR $1 · " + SRC_FBIL + " · " + UNIT_COIN
S6C_BACK = f"{(LATEST['date'] - RECORD_2026['date']).days} DAYS LATER · " + COMPUTED          # 217 DAYS LATER
assert S6C_NOW == ("₹92.91", "23 DEC 2026 · FBIL REFERENCE RATE") and LATEST["rate"] < RECORD_2026["rate"]
assert S6C_BACK == "217 DAYS LATER · COMPUTED" and "record" not in " ".join(S6C_LOW).lower()

# 6D (88-90) habit 3: the drivers, dated: inflation (Nov 2026), oil (Nov 2026 average), interest rates (as of Dec 2026).
#    Rule 5: AS_OF_DEC ("AS OF DECEMBER 2026") would type line 90's "As of December" -> AS OF DEC 2026 (the same date).
S6D_HEAD = "THE DRIVERS, DATED"
S6D_ASOF = AS_OF_DEC.replace("DECEMBER", "DEC")                       # AS OF DEC 2026
S6D_INFL = ("INFLATION · NOV 2026", "CONSUMER PRICES OVER 12 MONTHS")
S6D_IN = ("INDIA", f"{CPI_INDIA_NOV_2026:.2f}%", "CPI · " + SRC_MOSPI)
S6D_US = ("US", f"≈ {us_cpi_nov_2026 * 100:.1f}%", SRC_USCPI + " · " + COMPUTED)
S6D_OIL = ("OIL", f"${INDIAN_BASKET_2026['Nov']:.1f}", "A BARREL · INDIAN CRUDE BASKET", "NOV 2026 AVERAGE · PPAC VIA " + SRC_GOV1226)
_fed_hi = FED_TARGET[date(2026, 12, 10)]
_fed_lo = _fed_hi - 0.25                                              # the range is a quarter point wide [FRED-FEDFUNDS]
S6D_RATES = ("INTEREST RATES · " + S6D_ASOF,)
S6D_FED = ("US FED", f"{_fed_lo:.2f}–{_fed_hi:.2f}%", "TARGET RANGE · FROM 10 DEC 2026")
S6D_REPO = ("RBI REPO", f"{REPO_2026[date(2026, 12, 4)]:.2f}%", "FROM 4 DEC 2026 · RBI")
assert S6D_ASOF == "AS OF DEC 2026" and S6D_IN[1] == "6.17%" and S6D_US[1] == "≈ 3.7%" and S6D_OIL[1] == "$93.3"
assert S6D_FED[1] == "4.00–4.25%" and S6D_REPO[1] == "6.00%" and _in_doc("4.00-4.25% 10 Dec 2026")
S6D_SCALE = "ONE SCALE FOR ALL FOUR: 0–10% A YEAR"

# 6E (91) habit 4: the RBI smooths the speed and promises no level: ledger B (4C) seen again, its own words cited, and
#    4F's recorder with the damper
S6E_HEAD = "SPEED, NOT LEVEL"
S6E_PAGE = S4C_PAGE                                                   # B · hold the line? / 1 · no level, no band / 2 · damps fast swings
S6E_SEE = ("ITS OWN WORDS, IN IV", SRC_GOV0626 + " · " + SRC_GOV_DOC)
S6E_REC = ("WHERE IT SITS: MARKET FORCES", "HOW FAST: RBI SMOOTHING", S4F_BRAKE, ILLUSTRATION + " · NOT DATA")

# 6F (92-95) the three ledgers, all open (1C's A, B, C): each answer in pencil on its word, re-worded where the voice
#    would be typed (A "mostly prices, plus oil and money flows"; B "it slows it, by design"; C "not by itself; speed is
#    what hurts"); line 95: what the film does not say (re-worded: "not a forecast" is line 95's own words)
S6F_HEAD = "THE THREE LEDGERS, OPEN"
S6F_PAGES = (("A · the long climb", "prices: the trend", "oil, flows: swings"),
             ("B · hold the line?", "no level promised", "it damps the speed"),
             ("C · weaker = worse?", "not on its own", "fast falls hurt"))
S6F_SEE = tuple(s[3] for s in LOOPS)                                  # OPENED IN III / IV / V (1C's own slips)
S6F_NEXT = ("WHERE THE RATE GOES NEXT:", "NOT SHOWN HERE")
S6F_STAMP = ("FOR EDUCATION ONLY", "NO ADVICE · NO FORECAST")
assert S6F_SEE == ("OPENED IN III", "OPENED IN IV", "OPENED IN V")

# U6: the payoff engraved after line 95 (a short accent so it reads in the short hold; NOT_ADVICE closes the film)
PAYOFF_OVERRIDE = {6: ("CLOSED VI · WHAT YOU CAN TAKE", "BUDGET IN ₹ · KEEP A BUFFER · WATCH THE CAUSES", "HABITS, NOT FORECASTS")}

# ------------------------------------------------------------------------- THE FINALE (lines 96-97)
# line 96: 1A's two rows glow again: 79 YEARS · ×28 (as chapter 1 has them), the two dated rates beneath
SF_79 = f"{YEARS_SPAN} YEARS"
SF_X = A_TIMES
SF_ROWS = (f"{A_R1['label']}: {A_R1['fig']} · RBI", f"{A_R2['label']}: {A_R2['fig']} · FBIL")
assert SF_79 == "79 YEARS" and SF_X == "×28" and SF_ROWS == ("1947-48: ₹3.32 · RBI", "23 DEC 2026: ₹92.91 · FBIL")
# line 97: since the market took over (1993-2025, New York calendar averages, as 3B): the rate as it was (≈ ₹87) and the
#    price-gap path from 1993's rate (≈ ₹105), COMPUTED: close, the rupee fell a little less. Never past 2025.
SF_R93 = RATE_FRED_ANNUAL[1993]                                       # ₹31.29 (1993, New York)
SF_PATH = SF_R93 * G93["gap_mult"]                                    # ≈ 105.4 (= G93 ppp_rate)
SF_ACT = RATE_FRED_ANNUAL[2025]                                       # ≈ 87.15 (2025, New York)
SF_HEAD = "SINCE 1993 · " + COMPUTED
SF_PATH_T = ("PRICE-GAP PATH", f"≈ ₹{SF_PATH:.0f}")
SF_ACT_T = ("ACTUAL (NEW YORK)", f"≈ ₹{SF_ACT:.0f}")
assert abs(SF_PATH - G93["ppp_rate"]) < 1e-9 and SF_PATH_T[1] == "≈ ₹105" and SF_ACT_T[1] == "≈ ₹87" and SF_ACT < SF_PATH
assert round(G93["rupee_mult"] * SF_R93, 4) == round(SF_ACT, 4)
# the closing rows under the room (not words of lines 96-97)
END_ROWS = ("FOR EDUCATION ONLY · NOT FINANCIAL ADVICE", "NOT A FORECAST · " + NOMINAL)
assert " · ".join(END_ROWS[0].split(" · ") + ["NOT A FORECAST"]) == NOT_ADVICE
