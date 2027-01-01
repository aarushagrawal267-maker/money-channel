# ======================================================================================================================
# ============================== THE STAGE-4 BLOCK (1 Jan 2027 UTC): chapter VI (lines 76-91) and the finale (92-94) ======
# Built ONLY from the MODEL BLOCK, the FILM BLOCK and the STAGE-2 / STAGE-3 BLOCKS above (no new research). Every on-screen
# string of VI and the finale is here, computed and asserted; the chapters read them as F.NAME. RECREATION lines stand word for
# word in the research docstring (_q2). Rule 5: none of these strings repeats 3+ consecutive spoken words of the line spoken
# while it shows (rule444.py); the RECREATION quotes are the accepted exception. Factual tone: no "fall", "failure", "scandal",
# "disaster", "bleeding". The US figures: FY2025-26 (the annual report of 28 May 2026; the subsidiary's turnover and loss from its
# AOC-1) and Jul-Sep 2026 (the results of 5 Nov 2026); the two charges added only as ≈ ₹879 CR IN TWO PERIODS · COMPUTED.
# 1 PAN = ₹100 CRORE (the film's pan unit; in VI a pan holds a CHARGE, not sales: said on screen).
# ======================================================================================================================
_nov5 = dmy(H1_FY27["approved"])                                              # "5 NOV 2026"
_ar = f"ANNUAL REPORT, {dmy(FY26['report_date'])}"                             # "ANNUAL REPORT, 28 MAY 2026"
assert _nov5 == "5 NOV 2026" and _ar == "ANNUAL REPORT, 28 MAY 2026"

# ---------------------------------------------------------------- VI · 6A · THE GIANT CAUGHT UP · CHEAPER RIVALS (lines 76-78)
S6A_HEAD = "THE GIANT CAUGHT UP · c.2001"                                      # rule 5: line 76 says "the giant copied"
S6A_CARD1 = S3D_CARD1                                                           # 40% · NIRMA'S SHARE · 1997 (III's card again)
S6A_CARD2 = S3D_CARD2                                                           # 38% EACH · NIRMA AND HLL · c.2001
S6A_MID = S3D_MID[0]                                                            # "DIFFERENT MEASURES" (never a line)
S6A_CARD_HEAD = f"NIRMA LTD · {_ar}"                                            # "NIRMA LTD · ANNUAL REPORT, 28 MAY 2026"
S6A_Q = _q2("“" + QUOTES["economy_segment"][0] + "”")                          # the Board's Report, word for word
S6A_CARD_FOOT = "RECREATION · REAL WORDS · BOARD'S REPORT 2025-26"
S6A_PACKS = ("UNORGANISED PLAYERS", "GENERIC PACKS · NO BRAND")                      # the small plain pouches (no brand, no price)
S6A_STENCIL = "EVEN CHEAPER RIVALS"                                             # line 78 (rule 5: not "cheap has cheaper rivals")
assert S6A_CARD1[0] == "40%" and S6A_CARD2[0] == "38% EACH" and QUOTES["economy_segment"][2] == "28 May 2026"
assert "unorganized players" in S6A_Q and S6A_CARD_HEAD == "NIRMA LTD · ANNUAL REPORT, 28 MAY 2026"

# ---------------------------------------------------------------- VI · 6B · THE US BILL, IN PANS (lines 79-81)
S6B_HEAD = "THE US BILL · IN PANS"
S6B_UNIT = f"1 PAN = ₹{PAN_CR} CRORE"                                           # the pan unit, said on screen where used
S6B_UNIT_SUB = "HERE A PAN HOLDS A CHARGE, NOT SALES"
_wd, _ga = SVM["impairment_fy26_rs_crore"], SVM["guarantee_provision_q2fy27_rs_crore"]
S6B_WD_PANS = round(_wd / PAN_CR, 2)                                            # 5.33 pans (FY2025-26)
S6B_GA_PANS = round(_ga / PAN_CR, 2)                                            # 3.46 pans (Jul-Sep 2026)
S6B_WD = (f"{rs(_wd)} CR WRITTEN DOWN", f"{_fy} · {S6B_WD_PANS:.2f} PANS",
          f"ON THE US HOLDING · {STANDALONE.split(' · ')[0]} · {_ar}")           # line 79 ("thirty-three")
S6B_GA = (f"+ {rs(_ga)} CR SET ASIDE", f"JUL-SEP 2026 · {S6B_GA_PANS:.2f} PANS",
          f"PROVIDED AGAINST A LOAN GUARANTEE · RESULTS OF {_nov5}")             # line 81 ("forty-six")
S6B_SUM = (f"≈ {rs(us_hits)} CR IN TWO PERIODS", f"{rs(_wd)} + {rs(_ga)} CR · {COMPUTED}")   # line 81 (shown, not spoken)
S6B_SVM_HEAD = "SEARLES VALLEY MINERALS · US SUBSIDIARY"                        # which US business: V's (5A), named
S6B_TURN = (f"TURNOVER {rs(SVM['fy26_turnover_rs_crore'])} CR", f"{_fy} · AOC-1 · {_ar}")      # line 80 ("seventy-one")
S6B_LOSS = (f"LOSS {rs(SVM['fy26_loss_after_tax_rs_crore'])} CR", f"AFTER TAX · {_fy} · AOC-1")  # line 80 ("eleven")
S6B_TWO = "TWO FIGURES · TWO PLATES · NOT ONE SCALE"
S6B_PHOTO_TAG = ("PHOTO: MDS08011 · CC BY 4.0", "TRONA, CALIFORNIA · CHAPTER V")   # P01 again, with its credit
assert S6B_WD[0] == "₹533 CR WRITTEN DOWN" and S6B_GA[0] == "+ ₹346 CR SET ASIDE" and S6B_SUM[0] == "≈ ₹879 CR IN TWO PERIODS"
assert S6B_TURN[0] == "TURNOVER ₹2,371 CR" and S6B_LOSS[0] == "LOSS ₹211 CR" and S6B_WD_PANS == 5.33 and S6B_GA_PANS == 3.46
assert round(us_hits) == round(_wd + _ga) == 879 and rs(_wd) == "₹533" and rs(_ga) == "₹346"
assert "provision made against corporate guarantee given for loan taken by its US Subsidiary" in _DOC
assert "Rs 533 crore impairment of the US holding company" in _DOC and "loss after tax Rs 211.05 crore" in _DOC

# ---------------------------------------------------------------- VI · 6C · THE COMPANY'S REASONS (lines 82-83)
S6C_HEAD = "JUL-SEP 2026 · THE REASONS GIVEN"
S6C_CARD_HEAD = f"NIRMA LTD · RESULTS OF {_nov5}"                          # (its note on the US subsidiary)
S6C_Q = _q2("“… the earthquake in 2019 and its consequential operational disruptions, followed by disruptions on account of "
            "COVID 2019, Increasingly adverse and evolving regulatory environment in California; and Multiple geopolitical "
            "developments, including material trade-related uncertainties”")
S6C_CARD_FOOT = f"RECREATION · REAL WORDS · RESULTS OF {_nov5}"
S6C_TAGS = ("EARTHQUAKE · 2019", "COVID", "CALIFORNIA RULES", "TRADE UNCERTAINTY")   # four tags, lit on their words (82)
S6C_STAMP = f"DATED · RESULTS OF {_nov5}"                                        # line 83 (rule 5: not "as of the November ... results")
assert S6C_STAMP == "DATED · RESULTS OF 5 NOV 2026" and "COVID" in S6C_Q and "California" in S6C_Q

# ---------------------------------------------------------------- VI · 6D · PHOSPHATES AND LAKES · IISc, MARCH 2017 (line 84)
S6D_HEAD = "OTHER COSTS · PHOSPHATES IN WATER"
S6D_SRC = ("IISc · ENVIS REPORT 108 · MARCH 2017", "T.V. RAMACHANDRA AND COLLEAGUES")    # rule 5: not "Indian Institute of Science"
S6D_LABS = ("PHOSPHATE 'BUILDERS'", "DETERGENT", "WATER BODY", "FOAM · ALGAL BLOOM")      # the generic diagram's labels
S6D_URGES = "THE REPORT: RESTRICT PHOSPHATE-BASED DETERGENTS"                     # (its title's words; not "urged cutting")
S6D_GENERAL = "GENERAL · NOT ABOUT NIRMA'S FORMULA"
S6D_DIAG = "GENERIC DIAGRAM · NO PARTICULAR LAKE"
assert "Indian Institute of Science, March 2017" in _DOC and "Restrict Phosphate (P)" in _DOC
assert "phosphate as a 'builder'" in _DOC and "Foaming or Algal Bloom in Water Bodies of India" in _DOC

# ---------------------------------------------------------------- VI · 6E · A DEMERGER, PROPOSED AND WITHDRAWN (lines 85-86)
S6E_HEAD = "2026 · A SCHEME, THEN NOT"
S6E_FILE_HEAD = "NIRMA LTD · SCHEME OF DEMERGER"
S6E_FILE = ("ALL OPERATING BUSINESSES", f"PROPOSED {dmy(DEMERGER_2026['approved'])}",
            f"WITHDRAWN {dmy(DEMERGER_2026['withdrawn'])}")                      # line 85 ("April", "August")
S6E_STAMP = "WITHDRAWN"                                                          # line 85 ("withdrew")
S6E_SRC = f"{_ar} · RESULTS OF {_nov5}"
S6E_CARD_HEAD = "NIRMA LTD · THE SCHEME WITHDRAWN, 25 AUG 2026"
S6E_Q = _q2("“… in view of the change in business priorities”")
S6E_CARD_FOOT = f"RECREATION · REAL WORDS · RESULTS OF {_nov5}"
assert S6E_FILE[1] == "PROPOSED 15 APR 2026" and S6E_FILE[2] == "WITHDRAWN 25 AUG 2026"
assert "demerger of all operating businesses" in _DOC and "withdrawn by circular resolution on 25 Aug 2026" in _DOC

# ---------------------------------------------------------------- VI · 6F · NOT ADVICE · FOUR PLATES · ANSWER D (lines 87-91)
S6F_HEAD = "WHAT IT SHOWS · OBSERVATIONS"
S6F_STENCIL = "NOT ADVICE"                                                       # line 87 ("advice"); the count not typed with it
S6F_PLATES = (
    ("1", "LOW PRICE, LOW COST:", "PROCESS · PACK · ROUTE"),                      # line 88 (rule 5: not "a low price lasts")
    ("2", "PRICES CAN BE COPIED;", "OWNING THE RAW MATERIALS"),                   # line 89 (not "can copy a price")
    ("3", "INTEGRATION: A SHIELD", "AT HOME, A RISK ABROAD"),                     # line 90 (not "the same integration")
    ("4", "A SOURCE AND A DATE", f"{A_LO} OR {A_HI} · BY SOURCE"),               # line 91 (not "its source and its date")
)                                                                                 # (four plates, two by two)
S6F_D = (LOOPS["D"][0], LOOPS["D"][1] + " " + LOOPS["D"][2], "NOT SIMPLY", "CHEAPER RIVALS · A US WRITE-DOWN")   # answer D
S6F_EDU = EDUCATION                                                              # printed in the world in VI
S6F_NEXT = "NEXT: THE KILOS, AGAIN"
assert S6F_D[1] == "CHEAP: DID IT LAST?" and S6F_PLATES[3][2] == "₹3 OR ₹3.50 · BY SOURCE"

# ---------------------------------------------------------------- U6 (the payoff board), overridden
PAYOFF_OVERRIDE.update({6: ("CLOSED · VI · WHAT CHEAP COSTS", "CHEAPER RIVALS · A US WRITE-DOWN · A WITHDRAWN DEMERGER",
                            "ANSWER D: NOT SIMPLY")})                           # stage 1's draft's third line was FOR EDUCATION ONLY

# ---------------------------------------------------------------- THE FINALE (lines 92-94): 1A's kilos BIG, the ₹93 kilo on its own
# plate (2026 rupees, not adjusted), the soda ash heap beside the powder heap (areas to scale), the closing rows
S7_KILO_HEAD = "ONE KILO · 1969 · BY SOURCE"
S7_AXIS = [(0, "₹0"), (A_AXIS_MAX, f"₹{A_AXIS_MAX}")]                            # 1A's axis, ₹0-14 (nominal 1969 rupees)
S7_LO = (A_LO, A_LO_SRC[0], A_LO_SRC[1])                                         # ₹3 · NIRMA'S OWN SITE · OUTLOOK, 2017
S7_HI = (A_HI, A_HI_SRC[0], A_HI_SRC[1])                                         # ₹3.50 · OUTLOOK, 1997 · BUSINESS TODAY
S7_CHEAP = (A_CHEAP, "CHEAPEST BRAND", str(START_YEAR))                          # ₹13 · CHEAPEST BRAND · 1969
S7_NOW = (B_NOW, "WHEEL 1 KG MRP", "AS REPORTED 10 NOV 2026", "2026 RUPEES · NOT ADJUSTED", B_CAVEAT[0])   # line 92 ("ninety-three")
S7_NOW_TAG = ("MASS-MARKET",)                                                    # the plain white pouch's tag (rule 5: not "a mass-market kilo")
S7_REAL = (f"{START_YEAR}'S KILO {B_TWICE} THIS", f"IN REAL TERMS · {COMPUTED}")      # (review) 1B's callback with its subject
                                                                                 # and direction: 1969's ₹3-₹3.50 kilo (₹160-₹186
                                                                                 # in 2025 rupees) ≈ 1.7-2× the ₹93 kilo
S7_SODA = ("SODA ASH", f"{rs(FY26['soda_ash'])} CR")                             # line 93
S7_SD = ("SOAPS + DETERGENTS", f"{rs(FY26['soaps_detergents'])} CR")
S7_HEAP_SRC = (f"{STANDALONE.split(' · ')[0]} · {_fy}", _ar, "HEAP AREAS TO SCALE")
S7_END = ("FOR EDUCATION ONLY", "NOT FINANCIAL ADVICE", "EVERY FIGURE", "DATED AND SOURCED")   # the closing rows (not words of 92-94)
assert " · ".join(S7_END[:2]) == EDUCATION and S7_NOW[0] == "₹93" and S7_NOW[4] == "NOT THE SAME PRODUCT OR PACK"
assert S7_SODA[1] == "₹2,520 CR" and S7_SD[1] == "₹1,846 CR" and FY26["soda_ash"] > FY26["soaps_detergents"]
assert S7_HI[0] == "₹3.50" and S7_LO[0] == "₹3" and S7_CHEAP[0] == "₹13" and S7_REAL == ("1969'S KILO ≈ 2× THIS", "IN REAL TERMS · COMPUTED")
assert round(then_vs_wheel_high) == 2 and launch_high_2025 > launch_low_2025 > WHEEL["mrp_1kg_nov2026"]   # 1969's kilo is the bigger one
assert 1.6 < then_vs_wheel_low < then_vs_wheel_high < 2.05 and SRC_WHEEL == "WHEEL 1 KG MRP · AS REPORTED 10 NOV 2026"
