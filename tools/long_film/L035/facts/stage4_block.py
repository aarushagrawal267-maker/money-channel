# =====================================================================================================================
# ============ THE STAGE-4 BLOCK (29 Dec 2026): the 5E fix, chapter VI and the finale's on-screen strings, asserted ======
# ============ (the MODEL BLOCK and the stage-1 / stage-2 / stage-3 blocks above are untouched) ========================
# =====================================================================================================================

# ------------------------------------------------------------------ 5E (the fix): the Annual Report 2001 sentence as a
# short RECREATION slip outside the grid (it names no count, so no headcount is drawn: the six figures are gone)
BRD_SLIP = "The executive directors who are also founders of the company have voluntarily excluded themselves"
assert FOUNDERS_EXCLUDED_WORDS.startswith(BRD_SLIP + " from the 1994 Stock Offer Plan")
BRD_SLIP_TEXT = "\u201c" + BRD_SLIP + " \u2026\u201d"           # its exact words, "..." where cut
BRD_SLIP_HI = "voluntarily excluded themselves"                    # lit on "their own choice"
assert BRD_SLIP_HI in BRD_SLIP
BRD_SLIP_HEAD = BRD_SRC2_S                                         # ANNUAL REPORT 2001
BRD_SLIP_FOOT = "RECREATION · EXCERPT"

# ------------------------------------------------------------------ chapter VI's chain tags (spoken years: 2021 in line 79,
# 2026 in line 80)
TAG_2021, TAG_2026 = "2021", "2026"
assert MCAP_100B_2021["date"].year == 2021 and FY26["released"].year == 2026

# ------------------------------------------------------------------ 6A: $100 billion (24 Aug 2021, the 4th Indian company);
# FY2025-26 revenue ₹1,78,650 crore / $20,158M; profit ₹29,474 crore; P01
MV21_HEAD_S = "MARKET VALUE · 24 AUG 2021"
MV21_FIG_S = MCAP21_S                                              # $100 BILLION
MV21_RANK_S = "THE 4TH INDIAN COMPANY"                             # BT: "the fourth Indian firm to cross the $100 billion"
MV21_SRC_S = "BUSINESS TODAY · 24 AUG 2021"
assert MCAP_100B_2021["usd"] == 100 * B and MCAP_100B_2021["rank_100b"] == 4 and MCAP_100B_2021["date"] == date(2021, 8, 24)
assert _in_doc("the fourth Indian firm to cross the $100") and _in_doc("24 Aug 2021")
RANK_FLAGS = [str(i) for i in range(1, MCAP_100B_2021["rank_100b"] + 1)]       # four paper pennants, the 4th coral
FY26_HEAD_S = FY26_LABEL                                           # FY2025-26 · YEAR TO 31 MAR 2026
FY26_REV_LBL_S = "REVENUE"
FY26_REV_S = FY26_REV_CR_S                                         # ₹1,78,650 CRORE
FY26_USD_EXACT_S = f"${FY26['rev_usd_m']:,}M"                      # $20,158M
assert FY26_USD_EXACT_S == "$20,158M" and FY26_REV_S == "₹1,78,650 CRORE"
assert round(FY26["rev_usd_m"] / 1e3, 1) == 20.2                   # the voice: "about $20.2 billion"
FY26_PROFIT_LBL_S = "PROFIT"
FY26_PROFIT_S = inr(FY26["profit_rs_crore"]) + " CRORE"            # ₹29,474 CRORE (the voice: "about 29,500")
assert FY26_PROFIT_S == "₹29,474 CRORE" and _in_doc("profit for the period ₹29,474 crore")
FY26_SLIP_FRAC = fy26_margin                                       # the coral slip: profit as a share of the revenue strip
assert 0.16 < FY26_SLIP_FRAC < 0.17
FY26_STRIP_S = "THE STRIP = REVENUE · THE CORAL SLIP = PROFIT"
P01_LABEL_S = "INFOSYS, BENGALURU · 2013"                          # photos.json: the Flickr page names no campus
P01_CREDIT_S = "PHOTO: RAJEEV RAJAGOPALAN · CC BY 2.0"

# ------------------------------------------------------------------ 6B: growth slowed (FY2025-26 +3.1% cc; FY2026-27 forecast
# 1%-2% cc, 23 Oct 2026); market value ≈ ₹4.43 lakh crore (28 Dec 2026, computed); $100B vs ≈ $47.4B as areas
GROW_HEAD_S = "REVENUE GROWTH · CONSTANT CURRENCY"
GROW_FY26_S = f"FY2025-26: {FY26['growth_cc']:.1%}"                # FY2025-26: 3.1%
GROW_FY26_SRC_S = "INFOSYS · 23 APR 2026"
assert GROW_FY26_S == "FY2025-26: 3.1%" and _in_doc("+3.1% constant currency")
GROW_AXIS = [0, 1, 2, 3, 4]                                        # % (the printed scale)
GROW_LO, GROW_HI = 1.0, 2.0
assert Q2FY27["guidance"].startswith(f"{GROW_LO:.0f}%-{GROW_HI:.0f}%") and _in_doc("FY27 guidance cut to 1%-2%")
GUIDE_LBL_S = "GUIDANCE FOR FY2026-27"
GUIDE_SRC_S = "FORECAST OF 23 OCT 2026 · INFOSYS"                  # always dated (a newer forecast may exist by air)
assert Q2FY27["released"] == date(2026, 10, 23)
MV26_HEAD_S = "MARKET VALUE · AS OF 28 DEC 2026"
MV26_SRC_A, MV26_SRC_B = "COMPUTED FROM THE NSE CLOSE", "AND THE SHARE COUNT"
assert SRC_MCAP == "AS OF 28 DEC 2026 · " + MV26_SRC_A + " " + MV26_SRC_B
SQ_HEAD_S = "IN US$ · ONE SCALE: AREA = VALUE"
SQ21_FIG_S, SQ21_SUB_S = "$100B", "24 AUG 2021"
SQ26_FIG_S, SQ26_SUB_S = f"≈ ${MCAP_28DEC26_USD / B:.1f}B", "28 DEC 2026"   # ≈ $47.4B
assert SQ26_FIG_S == "≈ $47.4B"
SQ_SIDE = _math.sqrt(MCAP_28DEC26_USD / MCAP_100B_2021["usd"])     # side of the 2026 square, the 2021 square's = 1
assert SQ_SIDE < _math.sqrt(0.5)                                   # "less than half" (in area)
SQ_RATE_S = f"AT ₹{USD_INR:.2f} PER $ · ECB · COMPUTED"            # AT ₹93.50 PER $
assert SQ_RATE_S == "AT ₹93.50 PER $ · ECB · COMPUTED"

# ------------------------------------------------------------------ 6C: OPEN QUESTION B answered: 100 -> 1,02,400 shares ->
# ≈ ₹11.2 crore (computed, price only, nominal, at the 28 Dec 2026 close), with every caveat in the same station
FLAP_B6 = ("B", FLAP_B[1], FLAP_B[2], "OPEN QUESTION B · ANSWERED")  # 1D's / 3D's flap B, opened
FLAP_B6_UNDER_S = LOT_VALUE_S                                      # ≈ ₹11.2 CRORE (under the flap, on "eleven")
STAIR_STEPS = [("FY94*" if _ev[0] == "FY1994" else "'" + _ev[0][-2:], _ev[2]) for _ev in SHARE_EVENTS]   # one step per
#   bonus / split: (its year, its factor on the share count)
assert [l_ for l_, f in STAIR_STEPS] == ["FY94*", "'97", "'99", "'00", "'04", "'06", "'14", "'15", "'18"]
assert [f for l_, f in STAIR_STEPS] == [2, 2, 2, 2, 4, 2, 2, 2, 2] and _math.prod(f for l_, f in STAIR_STEPS) == 1024
STAIR_BASE_S = str(IPO_LOT_SHARES)                                 # 100
STAIR_TOP_S = LOT_SHARES_S + " SHARES"                             # 1,02,400 SHARES
STAIR_HEAD_S = "100 SHARES OF FEB 1993, THEN"
STAIR_NOTE_A = "EACH STEP: A BONUS OR THE SPLIT · ×2 ('04: ×4)"
STAIR_NOTE_B = "*FY1994 BONUS: SECOND-HAND · INFOSYS FAQ"
assert SHARE_EVENTS[0][0] == "FY1994" and "SECOND" in SHARE_EVENTS[0][3] and SHARE_EVENTS[4][2] == 4
assert sum(1 for e in SHARE_EVENTS if "split" in e[1]) == 1 and SHARE_EVENTS[3][0] == "Feb 2000"
LOT_CAV_A = "PRICE ONLY · COMPUTED · NOMINAL ₹"
LOT_CAV_B = f"AT THE 28 DEC 2026 CLOSE: ₹{NSE_CLOSE['28 Dec 2026']:,.2f}"     # ₹1,093.30
LOT_CAV_C = "NO DIVIDENDS, TAXES OR COSTS"
assert LOT_CAV_B.endswith("₹1,093.30") and round(IPO_LOT_SHARES_NOW * NSE_CLOSE["28 Dec 2026"] / CRORE, 1) == 11.2
SURV_A = "A SURVIVOR: ONE OF THE FEW"                              # the research's CARE wording ("one of the few that did
SURV_B = "MOST 1993 ISSUES DID NOT"                                #  this; most 1993 IPOs did not"), re-worded (rule 5)
assert "one of the few that did this; most 1993 IPOs did not" in " ".join(CARE.split())
DROP_FIG_S = DROP26_S + " FALL"                                    # ≈ 35% FALL
DROP_SUB_S = "16 JAN → 28 DEC 2026 · NSE CLOSES"
DROP_SRC_S = f"₹{PRICE_16JAN2026:,.2f} → ₹{NSE_CLOSE['28 Dec 2026']:,.2f} · COMPUTED"   # ₹1,689.80 → ₹1,093.30
assert DROP_SRC_S == "₹1,689.80 → ₹1,093.30 · COMPUTED" and round(price_drop_2026, 2) == 0.35
FALL21_S = f"MARKET VALUE: $100B (AUG 2021) → {SQ26_FIG_S} (28 DEC 2026)"
PAST6_S = "PAST RETURNS ≠ FUTURE RETURNS"

# ------------------------------------------------------------------ 6D: the YOU CAN COPY flap opens; four lessons (stage 1's
# LESSONS repeat 3+ spoken words of lines 91-94: re-worded here), each beside a small copy of the object that taught it
COPY_FOOT_S = "OPENED AT STOP VI"
LESSON_HEAD_S = "FOUR LESSONS"
LESSONS6 = [("OWNERSHIP,", "SHARED"), ("PATIENCE", ""), ("OPEN BOOKS", ""), ("A SKILL,", "SOLD ABROAD")]
L1_SUB = ("STAFF OPTIONS FROM 1994", "OFFERED TO 99 OF 100 · 2001")
assert ESOP_1994["adopted"].endswith("1994") and GRID5_LIT == 99
L2_ROWS = [(years_to_ipo, f"{years_to_ipo} YEARS", "TO THE 1993 ISSUE"), (years_to_billion, f"{years_to_billion} YEARS",
           "TO $1 BILLION · FY2004")]
assert [r[1] for r in L2_ROWS] == ["12 YEARS", "23 YEARS"]
L2_UNIT_S = "ONE TAB = ONE YEAR"
L3_SUB = ("US GAAP · FROM FY1995", "QUARTERLY AUDITS · FY1998")
assert US_GAAP_FROM == "fiscal 1995" and QUARTERLY_AUDITED_FROM == "fiscal 1998"
L4_SUB = (f"{NA99_S} OF REVENUE FROM", "NORTH AMERICA · FY1999")    # 82% (4B)
L4_FRAC = NORTH_AMERICA_SHARE["FY1999"]

# ------------------------------------------------------------------ 6E-6F: the YOU CAN'T COPY flap; the limits (stage 1's
# LIMITS re-worded); line 97's caveat re-worded (rule 5) and the disclaimer
LIMIT_HEAD_S = "THE LIMITS"
TIMING_S = "TIMING"
TIMING_ITEMS = ["THE 1991 REFORMS", "Y2K", "INTERNET BOOM"]        # (no politics; 'the internet boom' is spoken: 2 words)
SURV6_S = "SURVIVORSHIP"
SURV6_SUB = "FEW GET THIS FAR"
SURV6_NOTE = ILLUSTRATION + " · NOT A COUNT"
PAST_NEW_S = "THE PAST IS NO FORECAST"
NOT_REC_S = "NOT A RECOMMENDATION"
PAST_CARD_A, PAST_CARD_B = "1981–2026", "PRINTED"
FUTURE_CARD_S = "?"
CLOSE_ROWS = (NOT_ADVICE, NOT_AFFILIATED)                          # = DISCLAIMER on two rows
assert " · ".join(CLOSE_ROWS) == DISCLAIMER

# ------------------------------------------------------------------ the finale (under the whole fold-out)
END_SEED_S = f"{HOOK_YEAR} · {SEED_S} · HER SAVINGS · HER ACCOUNT, 2024"   # line 98 lights 1A again (not its words)
END_STAFF_S = f"{MILLIONAIRES_S} STAFF DOLLAR MILLIONAIRES · APR 2000"     # line 99: 5D's coral dots glint
assert END_SEED_S == "1981 · ₹10,000 · HER SAVINGS · HER ACCOUNT, 2024"

