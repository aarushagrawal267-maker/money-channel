# =====================================================================================================================
# ============================== THE STAGE-2 BLOCK (31 Dec 2026): chapters II-III (lines 25-51) ========================
# =====================================================================================================================
# Every on-screen string of chapters II and III that is not in the FILM BLOCK, computed from the MODEL BLOCK and the
# FILM BLOCK above and asserted. Quotes are checked word for word against the research file's docstring (__doc__, its
# line breaks folded); every source label's date too. Nothing here changes a figure the voice says. No new research.
_DOC = " ".join(__doc__.split())


def _in_doc(*phrases):
    return all(" ".join(p.split()) in _DOC for p in phrases)


def _q(*lines):
    """a quote split over typed lines: the joined words must be in the research docstring (without the marks)"""
    s = " ".join(lines).replace("“", "").replace("”", "").replace("…", "").strip()
    assert _in_doc(s), s
    return tuple(lines)


# ------------------------------------------------------------------------- dated source labels (stage 2)
SRC_ES9192 = "ECONOMIC SURVEY 1991-92"                       # [ES-1991-92]
SRC_RBI04 = "RBI · 28 JAN 2004"                              # [RBI-RCF-2004] Report on Currency and Finance 2002-03
SRC_RCF04 = "RBI · REPORT ON CURRENCY AND FINANCE"           # (its page date: 28 Jan 2004)
SRC_BUDGET91 = "BUDGET SPEECH · 24 JUL 1991"                 # [BUDGET-1991]
SRC_MMD14 = "RBI · 28 JAN 2014"                              # [RBI-MMD-2014]
SRC_BOP26 = "RBI · 8 JUN 2026"                               # [RBI-BOP-FY26]
SRC_SW26 = "RBI SURVEY · 18 SEP 2026"                        # [RBI-SW-FY26]
SRC_PTI26 = "COMMERCE MINISTRY DATA VIA PTI"                 # [PTI-GOLD-FY26] (17 Apr 2026)
SRC_WB25 = "WORLD BANK · CALENDAR 2025"                      # [WB-WDI] BX.TRF.PWKR.CD.DT
SRC_CPI = "INDIA CPI: WORLD BANK (IMF) · US CPI-U: BLS VIA FRED (2025: 11 MONTHS)"
assert _in_doc("Economic Survey 1991-92", "page dated 28 Jan 2004", "Report on Currency and Finance 2002-03",
               "budget speech of 24 Jul 1991", "28 Jan 2014", "8 Jun 2026", "18 Sep 2026", "Fri 17 Apr 2026",
               "commerce ministry data", "FP.CPI.TOTL", "BLS CPI-U", "average of 11 months")

# ------------------------------------------------------------------------- II · TWO WEEKS OF DOLLARS (lines 25-37)
# 2A 1990: the Gulf War and oil (the Economic Survey's words); foreign currency $3.1 bn in Aug 1990 (RBI) as 3.1 tokens
S2A_HEAD = "1990 · GULF WAR"
S2A_Q = _q("“The first signs of the current payments crisis", "became evident in the second half of 1990-91",
           "when the Gulf War led to a sharp increase", "in oil prices.”")
S2A_OIL = ("OIL PRICES", "UP SHARPLY")
S2A_FCA_N = V_FCA90                                                              # 3.1 tokens
S2A_FCA = usd_bn(V_FCA90)                                                        # $3.1 BILLION
S2A_FCA_SUB = ("FOREIGN CURRENCY ASSETS", "AUG 1990 · RBI")
S2A_DRAIN = "DRAINING"
assert S2A_FCA == "$3.1 BILLION" and _in_doc("from US $ 3.1 billion in August 1990")
# 2B May 1991: 20 tonnes leased to SBI to sell abroad (no buyer named); a default "had become a serious possibility"
S2B_HEAD = GOLD_1991[0]["when"].upper()                                          # MAY 1991
S2B_T = f"{GOLD_1991[0]['tonnes']} TONNES"                                       # 20 TONNES
S2B_HOW = ("LEASED TO SBI", "FOR SALE ABROAD", "OPTION TO REPURCHASE IN 6 MONTHS")
S2B_Q = _q("“A default on payments, for the first", "time in our history had become a", "serious possibility in June 1991.”")
S2_ES_HEAD = (SRC_ES9192, "THE PAYMENTS CRISIS")              # both Survey quotes: ch. 2
S2B_PHOTO = ("GOLD BARS (ILLUSTRATIVE)", "PHOTO: BRIAN GIESEN", "CC BY 2.0")
S2B_GONE = "GONE ABROAD"
assert S2B_HEAD == "MAY 1991" and S2B_T == "20 TONNES"
assert "leased by the government to the State Bank of India to sell abroad" in GOLD_1991[0]["how"]
assert "repurchase after six months" in GOLD_1991[0]["how"] and _in_doc("The Government leased 20 tonnes of gold", "This export took place in May 1991")
# 2C 1 & 3 July 1991: one row steps twice on New York rates; about 18% (RBI / Economic Survey); the RBI's reason
S2C_HEAD = "1 & 3 JULY 1991"
_ny = {d: r for d, r, _w, s in DATED_RATES if s == "[FRED-FX]" and d.year == 1991}
S2C_STEPS = [(d, r) for d, r in sorted(_ny.items())]                             # 28 Jun 21.13, 1 Jul 23.09, 3 Jul 26.28, 8 Jul 25.86
S2C_LAB = [f"{d.day} {_MON[d.month - 1]} · {inr(r)}" for d, r in S2C_STEPS]
assert S2C_LAB == ["28 JUN · ₹21.13", "1 JUL · ₹23.09", "3 JUL · ₹26.28", "8 JUL · ₹25.86"]
S2C_ROW = ("RUPEES FOR $1 IN 1991 · " + SRC_NY, "1990 AVERAGE · " + inr(RATE_WB[1990]) + " · WORLD BANK (IMF)")
S2C_CUT = f"≈ {DEVALUATION_1991['rupee_value_fall_pct'][0]}%"                   # ≈ 18%
S2C_CUT_SUB = ("OFF THE RUPEE'S DOLLAR VALUE", "RBI CHRONOLOGY · " + SRC_ES9192)
S2C_NY = f"NEW YORK: 28 JUN TO 8 JUL = {value_fall_1991_settled * 100:.1f}% · {COMPUTED}"
S2C_SETTLED = "SETTLED"
S2C_Q = _q("“…in line with the inflation differential", "with major trading partners so as to", "maintain the competitiveness of exports.”")
S2C_Q_HEAD = (SRC_RCF04 + " · 28 JAN 2004",)
S2C_FORCE = "FORCE 1 · PRICES · SEE III"
assert S2C_ROW[1] == "1990 AVERAGE · ₹17.50 · WORLD BANK (IMF)" and S2C_Q_HEAD[0].endswith("28 JAN 2004")
assert S2C_CUT == "≈ 18%" and S2C_NY == "NEW YORK: 28 JUN TO 8 JUL = 18.3% · COMPUTED"
assert _in_doc("Cumulative devaluation about 18 percent in USD terms", "a downward adjustment of about 18 per cent")
# 2D 12 July 1991: $975 million vs $584.6 billion (18 Dec 2026), the SAME measure (foreign currency assets): about 600x;
#    47 tonnes shipped by the RBI (the route is a schematic illustration; the voice names the Bank of England)
S2D_HEAD = dmy(FCA_1991_LOW["date"])                                             # 12 JUL 1991
S2D_TOK = (V_FCA90, V_FCA91 / 1000, FCA_BN)                                      # 3.1 -> 0.975 tokens; 584.6 tokens
S2D_975 = f"${V_FCA91:.0f} MILLION"                                              # $975 MILLION
S2D_975_SUB = ("FOREIGN CURRENCY ASSETS · RBI", f"AUG 1990: {S2A_FCA}", f"−{fca_1991_fall * 100:.0f}% · {COMPUTED}")
S2D_PUSH = (f"{S2D_HEAD} · FOREIGN CURRENCY ASSETS · RBI", f"−{fca_1991_fall * 100:.0f}% SINCE AUG 1990 · {COMPUTED}")   # the push-in's small labels
S2D_NOW = FCA_S                                                                  # $584.6 BILLION
S2D_NOW_SUB = f"{dmy(RESERVES_LATEST['date'])} · SAME MEASURE · RBI"            # 18 DEC 2026 · SAME MEASURE · RBI
S2D_X = f"≈ {round(fca_now_vs_1991)}×"                                           # ≈ 600×
S2D_X_SUB = "FOREIGN CURRENCY ASSETS, THEN AND NOW · " + COMPUTED
S2D_T = f"{GOLD_1991[1]['tonnes']} TONNES"                                       # 47 TONNES
S2D_HOW = ("SHIPPED BY THE RBI", "JULY 1991 · " + SRC_ES9192)
S2D_ROUTE = ("TO LONDON", "ROUTE: " + ILLUSTRATION + ",", "NOT A MAP")
assert S2D_HEAD == "12 JUL 1991" and S2D_975 == "$975 MILLION" and S2D_X == "≈ 600×" and S2D_NOW == "$584.6 BILLION"
assert S2D_975_SUB[2] == "−69% · COMPUTED" and S2D_T == "47 TONNES" and "shipped by the RBI to the Bank of England" in GOLD_1991[1]["how"]
assert _in_doc("to US $ 975 million on July 12, 1991", "ship 47 tonnes of gold to the Bank of England in July")
# 2E 24 July 1991: "a mere fortnight" (the government told Parliament; no speaker named); about $600 million; the pledged gold back
S2E_HEAD = "24 JUL 1991"
S2E_Q = _q("“The current level of foreign exchange", "reserves, in the range of Rs.2500 crores,", "would suffice to finance imports", "for a mere fortnight.”")
S2E_Q_HEAD = (SRC_BUDGET91, "THE GOVERNMENT, IN PARLIAMENT")
S2E_WEEKS = f"≈ {COVER_1991_WEEKS} WEEKS"                                        # ≈ 2 WEEKS (1B's slips)
S2E_WEEKS_SUB = UNIT_WEEK
S2E_600 = f"≈ ${GOLD_1991_RAISED_USD / M:.0f} MILLION"                          # ≈ $600 MILLION
S2E_600_SUB = ("RAISED BY THE GOLD, MAY AND JULY", SRC_ES9192)
S2E_SPOTS = (f"MAY · {GOLD_1991[0]['tonnes']} T", f"JULY · {GOLD_1991[1]['tonnes']} T")
S2E_SPOT_SUB = ("LEASED FOR SALE", "PLEDGED")
S2E_BACK = (f"PLEDGED {GOLD_1991[1]['tonnes']} T · BROUGHT BACK", "BY FEB 1992 · " + SRC_ES9192)
assert S2E_WEEKS == "≈ 2 WEEKS" and S2E_600 == "≈ $600 MILLION" and S2E_SPOTS == ("MAY · 20 T", "JULY · 47 T")
assert GOLD_1991_BROUGHT_BACK.startswith("by Feb 1992") and _in_doc("bring back the gold pledged", "This helped to raise about $ 600 million")
# 2F March 1992 (LERMS: 60% at market rates, 40% at the official rate); 1 Mar 1993 one market rate (New York 30.27 -> 33.50);
#    about Rs 31.37 from March 1993 to August 1995 (RBI); 1F's snapped thread lies loose
S2F_HEAD = f"{LERMS['start'].upper()} · LERMS"                                   # MARCH 1992 · LERMS
S2F_N = 10
S2F_K = round(LERMS["market_share"] * S2F_N)                                     # 6 of 10 slips
S2F_MKT = f"{LERMS['market_share'] * 100:.0f}%"                                  # 60%
S2F_MKT_SUB = "AT MARKET RATES"
S2F_OFF = (f"{LERMS['official_share'] * 100:.0f}%", "AT THE OFFICIAL RATE")
S2F_UNIT = "ONE SLIP = 10% OF EXCHANGE EARNINGS · " + SRC_RBI04
S2F_HEAD2 = f"{LERMS['unified'].day} MAR {LERMS['unified'].year} · ONE RATE"    # 1 MAR 1993 · ONE RATE
_ny93 = [(d, r) for d, r, _w, s in DATED_RATES if s == "[FRED-FX]" and d.year == 1993]
S2F_R0 = (f"{_ny93[0][0].day} FEB 1993 · {inr(_ny93[0][1])}", _ny93[0][1])       # 26 FEB 1993 · ₹30.27 (the dual rate's last day)
S2F_R1 = (f"{_ny93[1][0].day} MAR 1993 · {inr(_ny93[1][1])}", _ny93[1][1])       # 1 MAR 1993 · ₹33.50
S2F_R_SRC = "RUPEES FOR $1 · " + SRC_NY
S2F_UNIFIED = ("UNIFIED", "MARKET-DETERMINED · RBI")
S2F_FLAT = f"{FLAT_1993_95['period'].upper().replace('MARCH', 'MAR').replace('AUGUST', 'AUG')}: ≈ {inr(FLAT_1993_95['rate'])} · RBI"
S2F_PEG = "NO PEG · NO BAND"
S2F_NEXT = "NEXT: III · THE THREE FORCES"
assert S2F_HEAD == "MARCH 1992 · LERMS" and S2F_K == 6 and S2F_MKT == "60%" and S2F_OFF[0] == "40%"
assert S2F_HEAD2 == "1 MAR 1993 · ONE RATE" and LERMS["unified"] == _ny93[1][0]
assert S2F_R0[0] == "26 FEB 1993 · ₹30.27" and S2F_R1[0] == "1 MAR 1993 · ₹33.50"
assert S2F_FLAT == "MAR 1993 TO AUG 1995: ≈ ₹31.37 · RBI"
assert _in_doc("The balance 60 per cent of exchange earnings", "40 per cent of exchange earnings had to be surrendered",
               "became market determined", "around Rs.31.37 per US dollar")

# ------------------------------------------------------------------------- III · THE THREE FORCES (lines 38-51)
# 3A QUESTION A answered (a NEW ledger "A" opened); force 1, prices: one basket = 1993 prices; India x7.5, US x2.2
S3A_HEAD = "FIRST FORCE: PRICES"
S3A_PAGE = ("A · the long climb:", "1 · prices", "2 · money flows", "3 · the current account")   # the munim's pencil
S3A_Q = ("QUESTION A", "WHY THE LONG CLIMB?", "ANSWER: THREE FORCES")
S3A_UNIT = "ONE BASKET = PRICES IN 1993"
S3A_IN = ("INDIA", f"×{G93['india_mult']:.1f}", G93["india_mult"])               # ×7.5 (7.50 baskets)
S3A_US = ("US", f"×{G93['us_mult']:.1f}", G93["us_mult"])                        # ×2.2 (2.23 baskets)
S3A_SRC = ("CONSUMER PRICES, 1993 TO 2025 · " + COMPUTED, SRC_CPI)
S3A_PHOTO = ("AN INDIAN MARKET", "PHOTO: SHANKAR S.", "CC BY 2.0")
assert S3A_IN[1] == "×7.5" and S3A_US[1] == "×2.2"
# 3B two lines from 1993 = 100 (the price gap and rupees per dollar), only at the years with data on both
S3B_HEAD = "PRICE GAP VS RATE · 1993 = 100"
S3B_YEARS = (1993, 2000, 2024, 2025)
S3B_GAP = [100 * (CPI_INDIA[y] / CPI_INDIA[1993]) / (CPI_US[y] / CPI_US[1993]) for y in S3B_YEARS]
S3B_RUP = [100 * RATE_FRED_ANNUAL[y] / RATE_FRED_ANNUAL[1993] for y in S3B_YEARS]
assert [round(v) for v in S3B_GAP] == [100, 147, 337, 337] and [round(v) for v in S3B_RUP] == [100, 144, 267, 279]
assert round(S3B_GAP[-1]) == round(G93["gap_mult"] * 100) and round(S3B_RUP[-1]) == round(G93["rupee_mult"] * 100)
S3B_GAP_END = f"{S3B_GAP[-1]:.0f}"                                               # 337
S3B_RUP_END = f"{S3B_RUP[-1]:.0f}"                                               # 279
S3B_GAP_LAB = "PRICE GAP (INDIA ÷ US)"
S3B_RUP_LAB = "RUPEES PER $1"
S3B_GAP_PA = f"≈ {G93['gap_pa'] * 100:.1f}% A YEAR"                              # ≈ 3.9% A YEAR
S3B_RUP_PA = f"≈ {G93['rupee_pa'] * 100:.1f}% A YEAR"                            # ≈ 3.3% A YEAR
S3B_GAP_SUB = "PRICE GAP (INDIA ÷ US) · " + COMPUTED
S3B_RUP_SUB = "RUPEES PER $1 · " + COMPUTED
S3B_CLOSE = ("CLOSE, BUT NOT THE SAME", "THE RUPEE FELL A LITTLE LESS")
S3B_CHECK = ("HONESTY CHECK: FROM 1960", f"RUPEE {G60['rupee_pa'] * 100:.1f}% A YEAR · GAP {G60['gap_pa'] * 100:.1f}%",
             "FIXED YEARS HELD IT UP,", "THEN TWO DEVALUATIONS · " + COMPUTED)
S3B_BUY = 1 / G93["india_mult"]                                                  # 0.13 of a 1993 basket
S3B_BUY_S = ("WHAT ₹1 BUYS IN INDIA · " + COMPUTED, "1993", f"2025: ≈ {S3B_BUY:.2f}")
S3B_SRC_LINES = ("DOTS: THE YEARS WITH DATA FOR BOTH · " + COMPUTED, "PRICES: INDIA CPI (WORLD BANK, IMF), US CPI-U",
                 "(BLS VIA FRED; 2025 = 11 MONTHS)", "RATES: NEW YORK (FED H.10), YEAR AVERAGES")
assert S3B_GAP_PA == "≈ 3.9% A YEAR" and S3B_RUP_PA == "≈ 3.3% A YEAR" and (S3B_GAP_END, S3B_RUP_END) == ("337", "279")
assert S3B_CHECK[1] == "RUPEE 4.6% A YEAR · GAP 3.3%" and S3B_BUY_S[2] == "2025: ≈ 0.13"
# 3C force 2, money flows: 22 May 2013 (the taper signal, per the RBI); FII net outflows over $13.4 bn; Rs 55.52 -> 68.36 in 98 days
S3C_HEAD = "SECOND FORCE: MONEY FLOWS"
S3C_DATE = day_s(TAPER_2013["signal"])                                           # WED 22 MAY 2013
S3C_CAUSE = ("CAUSE, PER THE RBI:", "THE FED'S TAPER SIGNAL · " + SRC_MMD14)
S3C_PHOTO = ("THE FED, WASHINGTON", "PHOTO: PEDRIK", "CC BY 2.0")
S3C_US = ("US RATES UP", "OR FEAR")
S3C_OUT_N = TAPER_2013["fii_out_usd"] / BN                                       # 13.4 tokens
S3C_OUT = f"OVER ${S3C_OUT_N:.1f} BILLION OUT"
S3C_OUT_SUB = ("FII NET OUTFLOWS · " + UNIT_TOKEN, f"22 MAY TO {dmy(TAPER_2013['rbi_end'])[:-5]} 2013 · RBI")
S3C_R0 = (f"{dmy(TAPER_2013['signal'])[:-5]} · {inr(TAPER_2013['rate_signal'])}", TAPER_2013["rate_signal"])    # 22 MAY · ₹55.52
S3C_R1 = (inr(TAPER_2013["rate_low"]), TAPER_2013["rate_low"])                                  # ₹68.36
S3C_R1_SUB = dmy(TAPER_2013["low"])                                                             # 28 AUG 2013
S3C_DAYS = f"{taper_days} DAYS"                                                                  # 98 DAYS
S3C_ROW_SRC = SRC_RBI_REF + " · " + UNIT_COIN
assert S3C_DATE == "WED 22 MAY 2013" and S3C_OUT == "OVER $13.4 BILLION OUT" and S3C_OUT_SUB[1] == "22 MAY TO 3 SEP 2013 · RBI"
assert S3C_R0[0] == "22 MAY · ₹55.52" and S3C_R1[0] == "₹68.36" and S3C_R1_SUB == "28 AUG 2013" and S3C_DAYS == "98 DAYS"
assert _in_doc("net FII disinvestments of over US$13.4 billion", "Unlike the May 22 situation when the tapering")
# 3D / 3E force 3, the current account FY2025-26 (RBI), tokens on one scale; remittances (World Bank, calendar 2025) SEPARATE
S3D_HEAD = "THIRD FORCE: CURRENT ACCOUNT"
S3D_SUB = "FY2025-26 (APR 2025 TO MAR 2026) · " + UNIT_TOKEN
S3D_POL_N, S3D_GOLD_N = FY26["pol_m"], round(GOLD_IMPORTS_FY26["usd_bn"], 1)    # 173.9 and 72.0 tokens
S3D_SERV_N, S3D_SW_N = FY26["services_x"], SOFTWARE_FY26["usd_bn"]               # 421.3 and 221.4 tokens
S3D_OUT = ("PAID", "OUT")
S3D_IN = ("EARNED",)
S3D_POL = f"PETROLEUM ${S3D_POL_N:.1f} BN · " + SRC_BOP26
S3D_GOLD = f"GOLD ${S3D_GOLD_N:.1f} BN · " + SRC_PTI26
S3D_OUT_SUM = (f"= ${oil_plus_gold:.1f} BN", COMPUTED)
S3D_SERV = ("SERVICES", f"${S3D_SERV_N:.1f} BN · RBI")
S3D_SW = f"OF WHICH SOFTWARE ${S3D_SW_N:.1f} BN · RBI SURVEY"   # (RBI survey of 18 Sep 2026)
assert (S3D_POL_N, S3D_GOLD_N, S3D_SERV_N, S3D_SW_N) == (173.9, 72.0, 421.3, 221.4) and S3D_OUT_SUM[0] == "= $245.9 BN"
assert S3D_POL == "PETROLEUM $173.9 BN · RBI · 8 JUN 2026" and S3D_SW_N / S3D_SERV_N > 0.5
S3E_HEAD = "SENT HOME, AND THE BALANCE"
S3E_REM_N = round(REMITTANCES_WB["India 2025"], 1)                               # 150.7 tokens
S3E_REM = f"${S3E_REM_N:.1f} BN"
S3E_REM_T = ("SENT", "HOME")
S3E_REM_SUB = ("PERSONAL REMITTANCES · " + SRC_WB25,
               f"MOST OF ANY COUNTRY · {remit_india_vs_mexico:.1f}× MEXICO · {COMPUTED}",
               "A SEPARATE STACK: NOT ADDED TO THE RBI'S FY FIGURES")
S3E_CAD_N = FY26["cad"]                                                          # 25.2 tokens
S3E_CAD_T = ("DEFICIT",)
S3E_CAD = f"${S3E_CAD_N:.1f} BN"
S3E_GDP = f"{FY26['cad_pct_gdp']:.1f}% OF GDP"
S3E_CAD_SUB = ("CURRENT-ACCOUNT DEFICIT · FY2025-26 · RBI", "ALL GOODS, SERVICES, INCOME AND TRANSFERS")
assert S3E_REM == "$150.7 BN" and S3E_CAD == "$25.2 BN" and S3E_GDP == "0.6% OF GDP" and S3E_REM_SUB[1].endswith("2.3× MEXICO · COMPUTED")
# 3F the payoff of question A: prices = the trend; oil and money flows = the swings
S3F_HEAD = "QUESTION A, ANSWERED"
S3F_TREND = ("PRICES", "= THE TREND")
S3F_SWING = ("OIL · MONEY FLOWS", "= THE SWINGS")
S3F_NOTE = ILLUSTRATION + " · NOT DATA"
S3F_NEXT = "NEXT: IV · WHAT THE RBI DOES"
