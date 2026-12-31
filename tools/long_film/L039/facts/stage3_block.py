# =====================================================================================================================
# ============================== THE STAGE-3 BLOCK (31 Dec 2026): chapters IV-V (lines 52-80) + the 3D/3E note =========
# =====================================================================================================================
# Every on-screen string of chapters IV and V (and stage 3's honesty note at 3D / 3E), computed from the MODEL BLOCK, the
# FILM BLOCK and the STAGE-2 BLOCK above and asserted. Quotes are checked word for word against the research file's
# docstring with stage 2's _q / _in_doc. Nothing here changes a figure the voice says. No new research; no figure typed
# by hand (every number below is read from a constant above or computed from one).

# ------------------------------------------------------------------------- dated source labels (stage 3)
SRC_GOV0626 = "RBI · 5 JUN 2026"                             # [RBI-GOV-2026-06] Governor's statement (no name shown)
SRC_GOV_DOC = "GOVERNOR'S STATEMENT"
SRC_WSS = "RBI WSS"                                          # [RBI-WSS] weekly statistical supplement, "as on" dates
SRC_FCNR = "RBI CIRCULAR · 8 JUN 2026"                       # [RBI-FCNR-2026]
SRC_BOP_Q2 = "RBI · 1 DEC 2026"                              # [RBI-BOP-Q2FY27]
SRC_FRED = "FRED"                                            # [FRED-MKT] DTWEXBGS
SRC_REER = "RBI BULLETIN · 23 OCT 2026"                      # [RBI-REER] Table 37
assert _in_doc("Governor's Statement: June 05, 2026", "As on December 18, 2026", "8 Jun 2026", "1 Dec 2026",
               "DTWEXBGS (broad trade-weighted US dollar index, Jan 2006 = 100)", "dated 23 Oct 2026")

# ------------------------------------------------------------------------- III · the 3D / 3E honesty note (stage 3 fix)
# 3D shows only petroleum + gold (paid out) and services (earned); 3E adds remittances. The deficit counts everything.
S3X_NOTE = ("NOT SHOWN: EVERY OTHER IMPORT AND EXPORT OF GOODS,", "SERVICES BOUGHT ABROAD, AND INCOME FLOWS")
S3X_NOTE_E = ("NOT PICTURED: OTHER GOODS TRADE, SERVICES BOUGHT", "ABROAD, INCOME FLOWS · THE DEFICIT COUNTS THEM ALL")
assert FY26["goods_m"] > FY26["pol_m"] + GOLD_IMPORTS_FY26["usd_bn"] and FY26["goods_x"] > 0 and FY26["services_m"] > 0
assert FY26["primary_net"] != 0                                  # income flows exist and are not pictured at 3D

# ------------------------------------------------------------------------- IV · WHAT THE RBI DOES (lines 52-67)
# 4A 2026: the RBI's words (5 Jun 2026); the coin row from 1 Jan 2026 to the weakest reference rate (LOW_2026_LABEL,
#    never "record"); the broad dollar index barely moved (FRED); the Indian crude basket (Apr 2026); FPI net outflows
S4A_HEAD = "2026 · THE SLIDE"
S4A_Q = _q("“…the continuing geopolitical impasse in West Asia,", "as sharply escalating energy prices…”")
S4A_Q_HEAD = (SRC_GOV0626, SRC_GOV_DOC)
_jan26 = [(d, r) for d, r, _w, s in DATED_RATES if d == date(2026, 1, 1)][0]
S4A_R0 = (f"1 JAN · {inr(_jan26[1])}", _jan26[1])                                  # 1 JAN · ₹89.98 (FBIL, first 2026 rate)
S4A_LOW_T, S4A_LOW_F = LOW_2026_LABEL.split(": ")                                  # the exact label, on two lines
assert S4A_LOW_T + ": " + S4A_LOW_F == LOW_2026_LABEL and S4A_LOW_F == "₹96.84 · 20 MAY · FBIL"
assert S4A_R0[0] == "1 JAN · ₹89.98" and "record" not in (S4A_LOW_T + S4A_LOW_F).lower()
S4A_LOW_N = RECORD_2026["rate"]                                                    # 96.84 coins
S4A_ROW_SRC = "RUPEES FOR $1 · " + SRC_FBIL + " · " + UNIT_COIN
S4A_DXY = ("BROAD DOLLAR INDEX · " + SRC_FRED, "JAN 2006 = 100")
_dx0, _dx1 = DOLLAR_INDEX[date(2026, 1, 2)], DOLLAR_INDEX[date(2026, 5, 20)]
S4A_DXY0 = (f"2 JAN · {_dx0:.2f}", _dx0)                                           # 2 JAN · 119.61
S4A_DXY1 = (f"20 MAY · {_dx1:.2f}", _dx1)                                          # 20 MAY · 119.16
S4A_DXY_CH = f"BARELY MOVED: {dollar_index_jan_to_may_2026 * 100:.1f}% · {COMPUTED}".replace("-", "−")
assert S4A_DXY0[0] == "2 JAN · 119.61" and S4A_DXY1[0] == "20 MAY · 119.16" and S4A_DXY_CH == "BARELY MOVED: −0.4% · COMPUTED"
S4A_OIL = (f"${INDIAN_BASKET_2026['Apr']:.1f}", "A BARREL · INDIAN CRUDE BASKET", "APR 2026 AVERAGE", "PPAC VIA " + SRC_GOV0626)
assert S4A_OIL[0] == "$114.5" and _in_doc("averaged $114.5 in April")
S4A_FPI_N = -FY26["fpi_net"]                                                       # 16.4 tokens
S4A_FPI = f"${S4A_FPI_N:.1f} BN OUT"
S4A_FPI_SUB = ("FPI NET OUTFLOWS · FY2025-26", SRC_BOP26)
S4A_UNITS = UNIT_COIN + " · " + UNIT_TOKEN
assert S4A_FPI == "$16.4 BN OUT" and _in_doc("FPIs recorded net outflows of US$ 16.4 billion in 2025-26")
S4A_INDIA = "INDIA"
# 4B the reserves as a brass strongbox (18 Dec 2026): foreign currency assets (dollars and other currencies), gold, SDR,
#    the IMF position; sells / buys as an ILLUSTRATION with no amounts (the RBI's 2026 sale amounts are NOT confirmed)
S4B_HEAD = "FOREIGN EXCHANGE RESERVES"
S4B_TOT = (RES_S, f"AS ON {dmy(RESERVES_LATEST['date'])} · RBI")
assert "RESERVES " + S4B_TOT[0] + " · " + S4B_TOT[1] == RES_LABEL
S4B_N = dict(fca=RESERVES_LATEST["fca_mn"] / 1000, gold=RESERVES_LATEST["gold_mn"] / 1000,
             sdr=RESERVES_LATEST["sdr_mn"] / 1000, imf=RESERVES_LATEST["imf_mn"] / 1000)  # tokens ($1 bn each)
S4B_FCA = ("FOREIGN CURRENCY ASSETS", "DOLLARS AND OTHER CURRENCIES", f"${S4B_N['fca']:.1f} BN")
S4B_GOLD = ("GOLD", f"${S4B_N['gold']:.1f} BN")
S4B_SDR = ("SDR", f"${S4B_N['sdr']:.1f} BN")
S4B_IMF = ("IMF", f"${S4B_N['imf']:.1f} BN")
assert (S4B_FCA[2], S4B_GOLD[1], S4B_SDR[1], S4B_IMF[1]) == ("$584.6 BN", "$93.3 BN", "$18.2 BN", "$4.7 BN")
assert abs(sum(S4B_N.values()) - RES_BN) < 0.01                                   # the four parts make the total
S4B_SELL = ("SELLS $", "IN A FAST SLIDE")
S4B_BUY = ("BUYS $", "WHEN MONEY POURS IN")
S4B_MKT = "THE MARKET"
S4B_ILL = ILLUSTRATION + " · NO AMOUNTS"
S4B_PHOTO = ("THE RBI, MUMBAI", "PHOTO: DESIBOY101 · CC BY 4.0", "SEP 2024")
# 4C QUESTION B answered (a NEW ledger "B" opened); the RBI's words (5 Jun 2026) on two RECREATION sheets
S4C_HEAD = "QUESTION B, ANSWERED"
S4C_PAGE = ("B · hold the line?", "1 · no level, no band", "2 · damps fast swings")
S4C_Q1 = _q("“We do not target any specific level", "or band; instead, we allow the exchange",
            "rate to be determined by market forces.”")
S4C_Q2 = _q("“…we will curb excessive volatility", "and prevent disorderly market movements.”")
S4C_Q_HEAD = (SRC_GOV0626, SRC_GOV_DOC)
S4C_Q2_HEAD = ("THE SAME STATEMENT", SRC_GOV0626)
S4C_SLIP = ("QUESTION B", "CAN IT HOLD THE LINE?", "ANSWER: NO TARGET; IT DAMPS SWINGS")
# 4D / 4E reserves in 2026 on ONE axis from 0 (RBI WSS, as-on dates), in bands: foreign currency assets, gold, SDR + IMF
_RD = [date(2026, 2, 27), date(2026, 6, 26), date(2026, 9, 4), date(2026, 12, 18)]
S4_RES = [dict(d=d, lab=f"{d.day} {_MON[d.month - 1]}", tot=RESERVES_2026[d] / 1000, fca=FCA_2026[d] / 1000,
               gold=GOLD_RES_2026[d] / 1000, other=(RESERVES_2026[d] - FCA_2026[d] - GOLD_RES_2026[d]) / 1000) for d in _RD]
S4_RES_LAB = [f"{p['lab']} · ${p['tot']:.1f} BN" for p in S4_RES]
assert S4_RES_LAB == ["27 FEB · $728.5 BN", "26 JUN · $666.9 BN", "4 SEP · $785.7 BN", "18 DEC · $700.9 BN"]
assert all(0 < p["other"] < 25 for p in S4_RES) and RESERVES_2026[_RD[3]] == RESERVES_LATEST["usd_mn"]
assert max(RESERVES_2026.values()) == RESERVES_2026[_RD[2]] and min(RESERVES_2026.values()) == RESERVES_2026[_RD[1]]
S4_RES_AXIS = "ONE AXIS FROM $0 · " + SRC_WSS + ", AS-ON DATES"
S4_RES_KEY = ("FOREIGN CURRENCY ASSETS", "GOLD, AT MARKET PRICES", "SDR + IMF")
S4_RES_JOIN = "DOTS: DATED WEEKS · STRAIGHT JOINS"
S4D_HEAD = "RESERVES IN 2026"
S4D_FALL = f"−${total_fall_feb_jun_mn / 1000:.1f} BN"                                  # −$61.6 BN
S4D_FALL_SUB = "27 FEB TO 26 JUN · " + SRC_WSS
S4D_FALL_N = (fca_fall_feb_jun_mn / 1000, gold_fall_feb_jun_mn / 1000,
              (total_fall_feb_jun_mn - fca_fall_feb_jun_mn - gold_fall_feb_jun_mn) / 1000)   # 32.06 / 29.09 / 0.41 tokens
S4D_GOLD_SHARE = gold_fall_feb_jun_mn / total_fall_feb_jun_mn                         # 0.473: "nearly half"
S4D_GOLD = (f"GOLD: −${S4D_FALL_N[1]:.1f} BN", "VALUED AT A LOWER PRICE", f"≈ {S4D_GOLD_SHARE * 100:.0f}% OF THE FALL · {COMPUTED}")
S4D_FCA = (f"FOREIGN CURRENCY: −${S4D_FALL_N[0]:.1f} BN", "PART OF IT USED TO STEADY THE RUPEE",
           "WITH VALUATION CHANGES", "NO SALE AMOUNT SHOWN")
S4D_OTHER = f"+ ${S4D_FALL_N[2]:.1f} BN SDR AND IMF"
S4D_FALL_T = "THE FALL, AS TOKENS · " + UNIT_TOKEN
assert S4D_FALL == "−$61.6 BN" and S4D_GOLD[0] == "GOLD: −$29.1 BN" and S4D_FCA[0] == "FOREIGN CURRENCY: −$32.1 BN"
assert S4D_GOLD[2] == "≈ 47% OF THE FALL · COMPUTED" and 0.45 < S4D_GOLD_SHARE < 0.5 and S4D_OTHER == "+ $0.4 BN SDR AND IMF"
assert abs(sum(S4D_FALL_N) - total_fall_feb_jun_mn / 1000) < 1e-9
# 4E the swap window (history: 8 Jun to 16 Oct 2026), net NRI deposits Jul-Sep 2026, reserves to the 2026 high (4 Sep)
S4E_HEAD = f"{FCNR_2026['circular'].day} JUN 2026 · SWAP WINDOW"                        # 8 JUN 2026 · SWAP WINDOW
S4E_LEG1 = ("FIRST", "THE BANK SELLS $ TO THE RBI", "AT THE " + SRC_FBIL)
S4E_LEG2 = (f"AT MATURITY ({FCNR_2026['tenor_years'][0]} TO {FCNR_2026['tenor_years'][1]} YEARS)", "IT BUYS THEM BACK",
            "AT THE SAME RATE")
S4E_WHO = ("FOR FRESH FCNR(B) DEPOSITS", SRC_FCNR, f"HISTORY: OPEN TO {dmy(FCNR_2026['window_until'])}",
           "NOT A RECOMMENDATION")
assert S4E_HEAD == "8 JUN 2026 · SWAP WINDOW" and S4E_LEG2[0] == "AT MATURITY (3 TO 5 YEARS)"
assert S4E_WHO[2] == "HISTORY: OPEN TO 16 OCT 2026"
assert _in_doc("the bank will sell US Dollars to RBI at FBIL Reference Rate", "at the same rate as the first leg",
               "minimum tenor of three years and maximum tenor of five years", "remain open up to October 16, 2026")
S4E_NRI_N = H1FY27["q2_nri"]                                                      # 122.8 tokens
S4E_NRI = f"${S4E_NRI_N:.1f} BN"
S4E_NRI_SUB = ("NET NRI DEPOSITS · JUL-SEP 2026", SRC_BOP_Q2)
assert S4E_NRI == "$122.8 BN" and _in_doc("recorded a net inflow of US$ 122.8 billion in Q2:2026-27")
S4E_HIGH = "2026 HIGH · " + SRC_WSS
S4E_LATEST = RES_LABEL.replace("RESERVES ", "")                                    # $700.9 BILLION · AS ON 18 DEC 2026 · RBI
S4E_2013 = ("2013: FCNR(B) FUNDS AND SWAPS", f"BROUGHT ${TAPER_2013['swap_inflow_usd'] / BN:.0f} BN · " + SRC_MMD14)
assert S4E_2013[1] == "BROUGHT $34 BN · RBI · 28 JAN 2014"
assert _in_doc("US$ 34 billion inflow under FCNR(B) funds and banks' overseas borrowing related swap facilities")
S4E_RES2 = "RESERVES, CONTINUED · THE SAME SCALE"
# 4F the level and the speed (a schematic, ILLUSTRATION); NEXT: V
S4F_HEAD = "LEVEL AND SPEED"
S4F_LEVEL = ("WHERE IT SITS:", "MARKET FORCES")
S4F_SPEED = ("HOW FAST IT MOVES:", "RBI SMOOTHING")
S4F_BRAKE = "A BRAKE, NOT A WALL"
S4F_NOTE = ILLUSTRATION + " · NOT DATA"
S4F_NEXT = "NEXT: V · WHO WINS, WHO LOSES"

# ------------------------------------------------------------------------- V · WHO WINS, WHO LOSES (lines 68-80)
# 5A one coin added to the rate (23 Dec 2026); a year's dollar flows as tokens: each $1 bn token x Rs 1 = Rs 100 crore
S5A_HEAD = "ONE RUPEE MORE PER DOLLAR"
S5A_ROW = (f"{dmy(LATEST['date'])} · {LATEST_S}", SRC_FBIL + " · " + UNIT_COIN)
S5A_PLUS = "+ ₹1"
S5A_PLUS_SUB = ("IF A DOLLAR COST ₹1 MORE", ILLUSTRATION)
TOKEN_X_RS1_CRORE = BN * 1 / CRORE                                                  # $1 bn x Rs 1 = Rs 100 crore
S5A_EACH = f"EACH TOKEN ($1 BN) × ₹1 = ₹{TOKEN_X_RS1_CRORE:.0f} CRORE"
assert S5A_EACH == "EACH TOKEN ($1 BN) × ₹1 = ₹100 CRORE" and S5A_ROW[0] == "23 DEC 2026 · ₹92.91"
_pr = {k.split(" (")[0]: v for k, v in per_rupee_crore.items()}
S5_CR = dict(sw=_pr["software exports FY26"], rem=_pr["remittances 2025"], pol=_pr["petroleum imports FY26"])
S5_CR_S = {k: f"₹{grp(v)} CRORE" for k, v in S5_CR.items()}
assert S5_CR_S == dict(sw="₹22,140 CRORE", rem="₹15,071 CRORE", pol="₹17,390 CRORE")
assert all(abs(S5_CR[k] - n * TOKEN_X_RS1_CRORE) < 1e-6 for k, n in
           (("sw", SOFTWARE_FY26["usd_bn"]), ("rem", REMITTANCES_WB["India 2025"]), ("pol", FY26["pol_m"])))
S5A_SW_N, S5A_REM_N = SOFTWARE_FY26["usd_bn"], round(REMITTANCES_WB["India 2025"], 1)   # 221.4 and 150.7 tokens
S5A_SW = ("SOFTWARE EXPORTS", f"FY2025-26 · ${S5A_SW_N:.1f} BN", SRC_SW26, "INVOICED MAINLY IN DOLLARS")
S5A_REM = ("MONEY SENT HOME", f"${S5A_REM_N:.1f} BN", SRC_WB25)
S5A_SW_R = "+ ≈ " + S5_CR_S["sw"]
S5A_REM_R = "+ ≈ " + S5_CR_S["rem"]
S5_PAPER = "ON PAPER · " + COMPUTED
assert _in_doc("The US dollar was the principal invoicing currency for India's software exports")
# 5B petroleum importers pay more; the ON PAPER stamp; what really moves (no company named)
S5B_HEAD = "WHO PAYS"
S5B_POL_N = FY26["pol_m"]                                                          # 173.9 tokens
S5B_POL = ("PETROLEUM IMPORTS", f"FY2025-26 · ${S5B_POL_N:.1f} BN", SRC_BOP26)
S5B_POL_R = "− ≈ " + S5_CR_S["pol"]
S5B_RECAP = ("₹1 ON THE RATE, ONE YEAR OF FLOWS:", ("SOFTWARE EXPORTERS", "+ " + S5_CR_S["sw"]),
             ("FAMILIES", "+ " + S5_CR_S["rem"]), ("PETROLEUM IMPORTERS", "− " + S5_CR_S["pol"]))
S5B_MOVES = ("REAL RESULTS DIFFER:", "CONTRACT TERMS · CURRENCY HEDGES", "PRICE CHANGES · VOLUMES",
             "NO COMPANY'S GAIN OR LOSS IS SHOWN")
# 5C at the pump, May 2026 (RBI, 5 Jun 2026): each rise lands at once
S5C_HEAD = "AT THE PUMP · MAY 2026"
S5C_PETROL = ("PETROL", f"+{PUMP_MAY_2026['petrol_pct']:.1f}%", PUMP_MAY_2026["petrol_pct"])
S5C_DIESEL = ("DIESEL", f"+{PUMP_MAY_2026['diesel_pct']:.1f}%", PUMP_MAY_2026["diesel_pct"])
S5C_SRC = ("RISE OVER THE MONTH OF MAY 2026", SRC_GOV0626)
assert (S5C_PETROL[1], S5C_DIESEL[1]) == ("+7.4%", "+8.4%")
assert _in_doc("Petrol and Diesel prices were cumulatively increased by 7.4 per cent and 8.4 per cent, respectively, in May")
# 5D a $50,000 year abroad (ILLUSTRATION): Rs 39.33 lakh at 2022's FBIL average vs Rs 46.45 lakh at 23 Dec 2026's rate
S5D_HEAD = "A YEAR ABROAD"
S5D_USD = (f"${TUITION_USD:,}", "ONE YEAR OF STUDY ABROAD", ILLUSTRATION)
S5D_T1 = (f"≈ ₹{tuition_2022 / LAKH:.2f} LAKH", "2022 AVERAGE", f"{inr(RATE_FBIL_AVG[2022])} · FBIL")
S5D_T2 = (f"≈ ₹{tuition_latest / LAKH:.2f} LAKH", dmy(LATEST['date']), f"{LATEST_S} · FBIL")
S5D_RISE = f"+{tuition_rise * 100:.0f}% · {COMPUTED}"
S5D_PHOTO = ("BAGGAGE CLAIM (ILLUSTRATIVE)", "PHOTO: TOASTYKEN · CC BY 2.0")
assert S5D_USD[0] == "$50,000" and S5D_T1[0] == "≈ ₹39.33 LAKH" and S5D_T2[0] == "≈ ₹46.45 LAKH" and S5D_RISE == "+18% · COMPUTED"
assert S5D_T1[2] == "₹78.65 · FBIL" and S5D_T2[1:] == ("23 DEC 2026", "₹92.91 · FBIL")
# 5E nominal vs real (40 currencies, trade-weighted, base 2015-16 = 100; FY2024-25; RBI Bulletin 23 Oct 2026)
S5E_HEAD = ("NOMINAL VS REAL", "40 CURRENCIES, TRADE-WEIGHTED")
S5E_BASE = "100 = 2015-16, THE BASE YEAR"
S5E_NEER = ("NEER · PLAIN TERMS", f"{NEER_40['2024-25']:.2f}", f"{neer_fy25_vs_base * 100:.1f}% · WEAKER".replace("-", "−"))
S5E_REER = ("REER · AFTER INFLATION", f"{REER_40['2024-25']:.2f}", f"+{reer_fy25_vs_base * 100:.1f}% · STRONGER")
S5E_WHAT = "REER = NEER ADJUSTED FOR PRICES"
S5E_SRC = ("FY2024-25 · " + SRC_REER, "REER BASED ON CPI (COMBINED)")
assert S5E_NEER[1:] == ("91.03", "−9.0% · WEAKER") and S5E_REER[1:] == ("105.41", "+5.4% · STRONGER")
assert _in_doc("40-currency, trade-weighted, base 2015-16 = 100", "REER figures are based on Consumer Price Index (combined)")
REL_PRICES_FY25 = REER_40["2024-25"] / NEER_40["2024-25"]                          # REER / NEER = India's prices vs partners'
S5E_GAP = ("THE DIFFERENCE IS PRICES:", f"INDIA'S ROSE ≈ {(REL_PRICES_FY25 - 1) * 100:.0f}% MORE THAN ITS PARTNERS'",
           f"{COMPUTED}: {REER_40['2024-25']:.2f} ÷ {NEER_40['2024-25']:.2f}")
assert S5E_GAP[1] == "INDIA'S ROSE ≈ 16% MORE THAN ITS PARTNERS'" and round(REL_PRICES_FY25, 2) == 1.16
S5E_LATER = ("LATER, SEP 2026 (PROVISIONAL):", f"NEER {NEER_40['Sep 2026']:.2f} · REER {REER_40['Sep 2026']:.2f}")
assert S5E_LATER[1] == "NEER 78.10 · REER 92.24" and _in_doc("2025-26 and 2026-27 provisional")
# 5F QUESTION C answered (a NEW ledger "C" opened)
S5F_HEAD = "QUESTION C, ANSWERED"
S5F_PAGE = ("C · weaker = worse?", "1 · not by itself", "2 · speed matters")
S5F_SLIP = ("QUESTION C", "WEAKER = WORSE?", "ANSWER: NOT BY ITSELF; FAST FALLS HURT")
S5F_NEXT = "NEXT: VI · WHAT YOU CAN TAKE"
S5F_BIG = ("WEAKER", "≠ WORSE", "BUT FAST FALLS HURT")
