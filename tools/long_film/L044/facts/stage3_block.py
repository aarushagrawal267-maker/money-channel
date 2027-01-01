# ======================================================================================================================
# ============================== THE STAGE-3 BLOCK (1 Jan 2027 UTC): chapters IV and V (lines 48-75) ====================
# Built ONLY from the MODEL BLOCK, the FILM BLOCK and the STAGE-2 BLOCK above (no new research). Every on-screen string of IV
# and V is here, computed and asserted; the chapters read them as F.NAME. RECREATION lines stand word for word in the research
# docstring (_q2). Rule 5: none of these strings repeats 3+ consecutive spoken words of the line spoken while it shows
# (rule444.py); the RECREATION quotes are the accepted exception. Screen-only facts: the 1969 packets panel (II's figure, 4A),
# ALIVUS 74.87% and its name (5D), the shares of revenue (5E, COMPUTED), the ₹67.2 / $ rate (5C, COMPUTED), Nuvoco's 14 units (5D).
# LAB 75,000 t/yr (1997) is SECOND: left out. Listing (1994), delisting (2012), Nuvoco's listing (2021): DATES only.
# ======================================================================================================================
_fy = "FY2025-26"

# ---------------------------------------------------------------- IV · 4A · A WIDER RANGE · THE LISTING · TWO SCALES (lines 48-50)
S4A_HEAD = "1987 – 1997 · A WIDER RANGE"
S4A_RAIL = (1987, 1997)                                                        # the painted year rail (ticks a year)
S4A_RAIL_LABS = (1987, 1992, 1997)                                             # its axis labels (regular, like 1D's)
S4A_CAKE = ("DETERGENT CAKE", 1987)                                            # line 48 ("eighty-seven")
S4A_SOAP = ("BATHING SOAP", 1990)                                              # line 48 ("ninety")
S4A_TAGS = ("CAKE", "SOAP")                                                    # the plain cartons' typed tags
S4A_SRC = "SOURCE: NIRMA'S TIMELINE (WEBSITE)"                                 # lit on "timeline"
S4A_LISTED = f"LISTED · BSE · {dmy(LISTED['BSE'])}"                            # line 49 (a DATE only): "LISTED · BSE · 4 APR 1994"
S4A_LISTED_SRC = "A DATE ONLY · NUVOCO DRHP, 2021"
S4A_P1 = (S2A_COUNT, S2A_COUNT_LAB, f"{START_YEAR} · {S2A_BT}")               # 15–20 · PACKETS EACH DAY · 1969 · AS TOLD BY ...
S4A_P2 = (f"OVER {DETERGENT_MARKET_1997['nirma_tonnes_a_year'] / LAKH:.0f} LAKH", "TONNES EACH YEAR", "DETERGENT SOLD · 1997",
          "OUTLOOK, 18 OCT 1997")                                               # line 50 ("seven")
S4A_MID = "TWO PANELS · TWO UNITS · NOT ONE SCALE"
assert S4A_CAKE[1] == 1987 and PLANTS[1987] == "detergent cake" and S4A_SOAP[1] == 1990 and "bathing soap" in PLANTS[1990]
assert S4A_LISTED == "LISTED · BSE · 4 APR 1994" and S4A_P2[0] == "OVER 7 LAKH" and S4A_P1[0] == "15–20"
assert "over seven lakh tonnes of detergents sold every year" in _DOC and "Introduced in 1987" in _DOC
assert S4A_RAIL[0] <= S4A_CAKE[1] < S4A_SOAP[1] < LISTED["BSE"].year < 1997 <= S4A_RAIL[1]

# ---------------------------------------------------------------- IV · 4B · IN HIS WORDS (lines 51-52): his ONLY quote
S4B_HEAD = "THE PLAN · IN HIS WORDS"
S4B_BACK = ("KARSANBHAI PATEL", "TO OUTLOOK")                                  # the card's back (no figure before its word)
S4B_CARD_HEAD = "KARSANBHAI PATEL, TO OUTLOOK · 18 OCT 1997"
S4B_Q = _q2("“" + QUOTES["backward_integration"][0] + "”")                    # “I had backward integration in mind from day one.”
S4B_CARD_FOOT = "RECREATION · REAL WORDS · OUTLOOK, 18 OCT 1997"
S4B_DEF = ("BACKWARD INTEGRATION", "= OWNING THE INPUTS")                      # line 52 (rule 5: not "making your own raw materials")
S4B_TAGS = ("POWDER", "INPUT ?", "INPUT ?")                                     # the pouch; the two inputs (named in 4C)
assert QUOTES["backward_integration"][2] == "18 Oct 1997" and "Karsanbhai Patel" in QUOTES["backward_integration"][1]

# ---------------------------------------------------------------- IV · 4C · TWO INPUTS · ONE POWDER · ALINDRA (lines 53-54)
S4C_HEAD = "TWO INPUTS · ONE POWDER"
S4C_TAGS = ("LAB", "SODA ASH", "POWDER")                                       # a plain drum, a white heap, a plain pouch
S4C_SRC = ("BOTH GO INTO ITS SOAPS + DETERGENTS", f"NIRMA LTD · ANNUAL REPORT, {dmy(FY26['report_date'])}")
S4C_MAP = ("GUJARAT", "ARABIAN SEA")
S4C_MAP_NOTE = "COASTLINE ONLY · PLACES APPROXIMATE · MAP DATA: NATURAL EARTH"
S4C_MAP_NOTE_S = "MAP: NATURAL EARTH · PLACES APPROXIMATE"
S4C_ALINDRA = ("ALINDRA", "LAB PLANT · 1997", "BUILT IN 18 MONTHS")           # line 54 ("ninety-seven", "eighteen")
S4C_ALINDRA_SRC = "NIRMA'S TIMELINE"
S4C_HANDS = ("PLANT BUILDERS", "GENERIC FIGURES")                               # "its engineers": many hands, no likeness
S4C_MONTHS = 18
assert "integrated operations with soda ash and LAB used in the manufacturing of soaps and detergents" in QUOTES["integrated"][0]
assert "LAB Plant setup in record time of 18 months" in _DOC and "Alindra" in PLANTS[1997] and S4C_MONTHS == 18

# ---------------------------------------------------------------- IV · 4D · THE PANS · SALT + LIMESTONE · PORBANDAR (lines 55-57)
S4D_HEAD = "SALT PANS · SODA ASH"
S4D_KAL = ("KALATALAV", "SODA ASH + SALT WORKS · 1997", "NIRMA'S TIMELINE · THESE PANS: A GENERIC DRAWING")   # line 55
S4D_ROUTE_TAGS = ("SALT", "LIMESTONE", "SODA ASH")
S4D_ROUTE = "SALT + LIMESTONE → SODA ASH"                                       # line 56 (the → in Jaldi; never in Cambay / Biryani)
S4D_ROUTE_SUB = "THE GUJARAT ROUTE · GENERIC DIAGRAM"
S4D_POR = ("PORBANDAR", "2005", "SAURASHTRA CHEMICALS", "BOUGHT: MORE SODA ASH", "NIRMA'S TIMELINE", "SEBI OPEN OFFER, JUL 2005")
assert "Soda Ash and Industrial Salt (Salt Works)" in _DOC and "Kalatalav" in PLANTS[1997]
assert "Saurashtra Chemicals" in PLANTS[2005] and "Porbandar" in PLANTS[2005] and "augmenting Soda Ash capacity" in _DOC
assert "July 2005" in _DOC

# ---------------------------------------------------------------- IV · 4E · FIRST ITSELF, THEN OTHERS · THE CAPACITY (lines 58-59)
S4E_HEAD = "FIRST ITSELF · THEN OTHERS"
S4E_CARD_HEAD = "NIRMA LTD · INDUSTRIAL PRODUCTS (WEBSITE)"
S4E_Q = _q2("“" + QUOTES["captive"][0] + "”")                                  # "… including its competitors." (RECREATION)
S4E_CARD_FOOT = f"RECREATION · {SRC_WEB}"
S4E_FLOW = ("CAPTIVE USE", "OTHER MAKERS")                                      # rule 5: not "its own powder"
S4E_CAP = (f"{grp(CAPACITY['soda ash, t/day']['today, Kalatalav + Porbandar (undated page)'][0])} TONNES", "EACH DAY · SODA ASH",
           "KALATALAV + PORBANDAR", "THE COMPANY SAYS · UNDATED PAGE", SRC_WEB)   # line 59 ("four thousand")
assert S4E_CAP[0] == "4,000 TONNES" and "soda ash 4000 MTPD (Kalatalav and Porbandar)" in _DOC
assert S4E_CAP[4] == "NIRMA.CO.IN · READ 31 DEC 2026"

# ---------------------------------------------------------------- IV · 4F · BY 2005 · NEXT (line 60)
S4F_HEAD = "ITS OWN INPUTS · 1997 – 2005"
S4F_PLANTS = (("ALINDRA", "LAB · 1997"), ("KALATALAV", "SODA ASH · 1997"), ("PORBANDAR", "SODA ASH · 2005"))
S4F_NOTE = "PLACES APPROXIMATE"
S4F_ROUTE = "ABROAD?"                                                          # line 60 ("abroad")
S4F_C = (LOOPS["C"][0], LOOPS["C"][1] + " " + LOOPS["C"][2], "HALF AN ANSWER:", "ITS OWN INPUTS", "THE REST: CHAPTER V")
S4F_NEXT = f"NEXT: {CHAPTERS[5][0]} · {CHAPTERS[5][1]}"                        # "NEXT: V · TWO COUNTRIES AND CEMENT"
assert S4F_NEXT == "NEXT: V · TWO COUNTRIES AND CEMENT" and S4F_C[1] == "SODA ASH IN CALIFORNIA?"

# ---------------------------------------------------------------- V · 5A · CALIFORNIA, 2007 (lines 61-62)
S5A_HEAD = "THE SECOND COUNTRY · 2007"
S5A_MAP = ("GUJARAT", "TRONA, CALIFORNIA")
S5A_MAP_NOTE = "ROUTE SCHEMATIC · COASTLINES ONLY: NATURAL EARTH"
S5A_CARD_HEAD = "NIRMA LTD · OUR JOURNEY (WEBSITE) · 2007"
S5A_Q = _q2("“Acquisition of Searles Valley Minerals Inc., US, with product portfolio like natural Soda ash and Boron”")
S5A_CARD_FOOT = f"RECREATION · {SRC_WEB}"
S5A_PLATE = (dmy(SVM["completed"]), "COMPLETED · NIRMA AR, AOC-1", f"{len(SVM['plants'])} PLANTS · " +
             ", ".join(p.upper() for p in SVM["plants"]), f"{SVM['railway_miles']}-MILE RAILWAY · TRONA RAILWAY CO.")
S5A_STAMP = "TERMS NOT DISCLOSED"                                              # line 62 ("disclosed"); no invented price
S5A_PLATE_SRC = "ONEINDIA, 27 NOV 2007 · PROGRESSIVE RAILROADING, 11 DEC 2007"
S5A_PHOTO_TAG = ("SODA ASH, NATURAL", "NOT FROM SALT + LIMESTONE", "PHOTO: MDS08011 · CC BY 4.0", "TRONA, CALIFORNIA · 22 MAY 2023")
S5A_PHOTO = ("PHOTO: MDS08011 · CC BY 4.0 · TRONA, CALIFORNIA, 2023", "SODA ASH, NATURAL · NOT FROM SALT + LIMESTONE")
assert S5A_PLATE[0] == "27 DEC 2007" and S5A_PLATE[2] == "3 PLANTS · ARGUS, TRONA, WESTEND"
assert S5A_PLATE[3] == "30-MILE RAILWAY · TRONA RAILWAY CO." and "Terms weren't disclosed." in _DOC and "30-mile short line" in _DOC
assert "22 May 2023" in _SRC_TEXT and "Mds08011, CC BY 4.0" in _SRC_TEXT and "Searles_mineral_facility_Trona.jpg" in _SRC_TEXT

# ---------------------------------------------------------------- V · 5B · PRIVATE AGAIN (line 63): a DATE only
S5B_HEAD = "THE SHARES · DATES ONLY"
S5B_FILE_HEAD = "NIRMA LTD · EQUITY SHARES · DATES ONLY"
S5B_FILE = (S4A_LISTED, "DELISTED · BSE + NSE", dmy(DELISTED["BSE"]))         # the third row types on "delisted"
S5B_STAMP = f"DELISTED · {dmy(DELISTED['BSE'])}"                               # "DELISTED · 28 MAR 2012"
S5B_PRIVATE = ("PRIVATE", "AGAIN")                                              # line 63 ("private"); rule 5: not "a private company again"
S5B_SRC = "NUVOCO DRHP, 2021 · NO PRICES SHOWN"
assert S5B_STAMP == "DELISTED · 28 MAR 2012" and DELISTED["BSE"] == DELISTED["NSE"]

# ---------------------------------------------------------------- V · 5C · CEMENT (lines 64-67): SEPARATE labelled panels
S5C_HEAD = "CEMENT · 2014 – 2021"
S5C_UNIT = "1 BAG = 1 MMTPA · MILLION TONNES EACH YEAR"                         # rule 5: not "million tonnes a year"
_mm = lambda v: (f"{v:.1f}" if v != int(v) else f"{v:.0f}") + " MMTPA"
S5C_NIMBOL = (_mm(CEMENT["nimbol_mmtpa"]), f"NIMBOL · {CEMENT['nimbol_start']}", "GREENFIELD PLANT",
              "NUVOCO DRHP, 2021 · CONSTRUCTION WORLD, 2026")                    # line 64 ("three")
S5C_LAFARGE = ("≈ " + _mm(CEMENT["lafarge_mtpa"]), f"LAFARGE INDIA · {CEMENT['lafarge_deal'].year}",
               CEMENT["lafarge_sites"].replace("+", "+").upper(), f"LAFARGEHOLCIM, {dmy(CEMENT['lafarge_deal'])}")   # line 65 ("eleven")
_fx16 = RS_PER_USD[2016]
S5C_EV = ("EV ≈ $1.4 BN", f"≈ ₹{round(lafarge_rs_crore, -2):,.0f} CRORE", f"$1.4 BN × ₹{_fx16:.1f} PER $", SRC_FX,
          "EV = ENTERPRISE VALUE · LAFARGEHOLCIM")                               # line 66 ("four", "nine")
S5C_NUVOCO = (f"NOW: NUVOCO VISTAS · RENAMED {CEMENT['renamed_nuvoco']}", "OWNER: NIYOGI ENTERPRISE",
              "THE FOUNDER'S COMPANY · 2019-20", "NUVOCO DRHP, 2021")            # line 67
S5C_LISTED = f"LISTED · {dmy(CEMENT['listed'])}"                               # line 67 ("listed"): a DATE only
S5C_LISTED_SRC = "BUSINESS TODAY, 23 AUG 2021 · A DATE ONLY"
assert S5C_NIMBOL[0] == "2.3 MMTPA" and S5C_LAFARGE[0] == "≈ 11 MMTPA" and S5C_LAFARGE[2] == "3 PLANTS + 2 GRINDING STATIONS"
assert S5C_EV[1] == "≈ ₹9,400 CRORE" and S5C_EV[2] == "$1.4 BN × ₹67.2 PER $" and CEMENT["lafarge_ev_usd"] == 1.4e9
assert abs(1.4e9 * _fx16 / CRORE - lafarge_rs_crore) < 1e-6 and S5C_LISTED == "LISTED · 23 AUG 2021"
assert "enterprise value of approximately USD 1.4 billion" in _DOC and "Niyogi Enterprise Pvt Ltd (the founder's company" in _DOC
assert "renamed Nuvoco Vistas 2017" in _DOC and "greenfield cement plant in Nimbol" in _DOC

# ---------------------------------------------------------------- V · 5D · PHARMA · CEMENT, FY2025-26 (lines 68-69)
S5D_HEAD = "PHARMA, 2024 · CEMENT, FY2025-26"
S5D_PHARMA = (f"{ALIVUS['stake_pct']:.2f}%", f"HELD SINCE {dmy(ALIVUS['acquired'])}", "ALIVUS LIFE SCIENCES",
              "FORMERLY GLENMARK LIFE SCIENCES", "PHARMA INGREDIENTS", "NIRMA AR 2025-26 (AOC-1)", "A STAKE HELD")   # line 68
S5D_NUVOCO = (_mm(CEMENT["capacity_mmtpa"][_fy]), "NUVOCO · CEMENT", SRC_NUVOCO, f"{CEMENT['units_fy26']} UNITS · FREE PRESS JOURNAL",
              "HELD VIA THE FOUNDER'S COMPANY")                                  # line 69 ("twenty-seven")
S5D_DRUMS = "INGREDIENTS · GENERIC DRUMS"
assert S5D_PHARMA[0] == "74.87%" and S5D_PHARMA[1] == "HELD SINCE 6 MAR 2024" and S5D_NUVOCO[0] == "27 MMTPA"
assert "formerly Glenmark Life Sciences" in _DOC and "27 MMTPA of cement capacity across 14 manufacturing units" in _DOC

# ---------------------------------------------------------------- V · 5E · FY2025-26 · THE PANS (lines 70-74): the payoff
S5E_HEAD = f"{_fy} · BY BUSINESS"
S5E_REPORT_HEAD = "ANNUAL REPORT · PLAIN COVER"
S5E_REPORT = ("NIRMA LTD · ANNUAL REPORT 2025-26", _fy, f"BOARD'S REPORT DATED {dmy(FY26['report_date'])}")   # line 70 ("twenty-six")
S5E_CONSO = (cr(FY26["consolidated_rs_crore"]), "REVENUE · " + CONSO.split(" · ")[0], CONSO.split(" · ")[1], SRC_AR26)   # line 71
S5E_STAND = (cr(FY26["standalone_rs_crore"]), "REVENUE · " + STANDALONE.split(" · ")[0], STANDALONE.split(" · ")[1], SRC_AR26)
_other = FY26["standalone_rs_crore"] - FY26["soda_ash"] - FY26["soaps_detergents"] - FY26["lab"] - FY26["caustic"] - FY26["salt"]
S5E_SEGS = [   # (name, ₹ crore, pans, share) in fill order; pans = ₹ crore / PAN_CR (true scale); shares COMPUTED
    ("SODA ASH", FY26["soda_ash"]), ("SOAPS + DETERGENTS", FY26["soaps_detergents"]), ("LAB", FY26["lab"]),
    ("CAUSTIC SODA", FY26["caustic"]), ("SALT", FY26["salt"]), ("OTHER", _other)]
S5E_SEGS = [(n, v, v / PAN_CR, v / FY26["standalone_rs_crore"]) for n, v in S5E_SEGS]
S5E_PANS = FY26["standalone_rs_crore"] / PAN_CR                                 # 70.91 pans: 70 full + one 91% full
S5E_UNIT = UNIT_PAN                                                             # "1 PAN = ₹100 CRORE OF SALES A YEAR" (first used here)
S5E_PANS_LAB = f"= {S5E_PANS:.0f} PANS · THE LAST ONE {(S5E_PANS % 1) * 100:.0f}% FULL"
S5E_SRC_ROW = f"ANNUAL REPORT, {dmy(FY26['report_date'])}"                     # on every FY2025-26 plate (THE DATE RULE)
S5E_CONSO_ROW = f"{CONSO.split(' · ')[0]} · {_fy}"                              # "CONSOLIDATED · FY2025-26"
S5E_STAND_ROW = f"{STANDALONE.split(' · ')[0]} · {_fy}"                        # "STANDALONE · FY2025-26"
S5E_OVER2 = ("THE INGREDIENT", "OUTSELLS THE POWDER")
S5E_SODA = f"SODA ASH {rs(FY26['soda_ash'])} CR · {pct(soda_share)}"           # line 73 ("twenty")
S5E_SD = f"SOAPS + DETERGENTS {rs(FY26['soaps_detergents'])} CR · {pct(sd_share)}"   # line 73 ("forty-six")
S5E_REST = " · ".join(f"{n} {'≈ ' if n == 'OTHER' else ''}{pct(s)}" for n, v, p, s in S5E_SEGS[2:])
S5E_NOTE = f"SHARES: {COMPUTED} · {STANDALONE.split(' · ')[0]} · ANNUAL REPORT, {dmy(FY26['report_date'])}"
S5E_OVER = "THE INGREDIENT OUTSELLS THE POWDER"                                 # line 74 (rule 5: not "had overtaken the powder")
S5E_OVER_SUB = f"{rs(FY26['soda_ash'])} CR > {rs(FY26['soaps_detergents'])} CR · {STANDALONE.split(' · ')[0]} · {_fy}"
S5E_HEAPS = ("SODA ASH", "SOAPS + DETERGENTS", "HEAP AREAS TO SCALE")
assert S5E_CONSO[0] == "₹12,005 CRORE" and S5E_CONSO[1] == "REVENUE · CONSOLIDATED" and S5E_CONSO[2] == "THE GROUP, INCL. US AND PHARMA"
assert S5E_STAND[0] == "₹7,091 CRORE" and S5E_STAND[2] == "THE INDIA COMPANY" and S5E_PANS_LAB == "= 71 PANS · THE LAST ONE 91% FULL"
assert abs(sum(p for n, v, p, s in S5E_SEGS) - S5E_PANS) < 1e-9 and abs(sum(s for n, v, p, s in S5E_SEGS) - 1) < 1e-9
assert S5E_SODA == "SODA ASH ₹2,520 CR · 36%" and S5E_SD == "SOAPS + DETERGENTS ₹1,846 CR · 26%"
assert S5E_REST == "LAB 16% · CAUSTIC SODA 10% · SALT 7% · OTHER ≈ 6%"
assert [round(p, 2) for n, v, p, s in S5E_SEGS] == [25.2, 18.46, 11.3, 6.92, 4.94, 4.09]
assert S5E_OVER_SUB == "₹2,520 CR > ₹1,846 CR · STANDALONE · FY2025-26" and FY26["soda_ash"] > FY26["soaps_detergents"]
assert "46th Annual Report 2025-26, Board's Report dated 28 May 2026" in _DOC

# ---------------------------------------------------------------- V · 5F · ANSWER C (line 75)
S5F_HEAD = "QUESTION C · ANSWERED"
S5F_C = (LOOPS["C"][0], LOOPS["C"][1] + " " + LOOPS["C"][2], "OWNING ITS RAW MATERIALS", "AT HOME, THEN ABROAD")
S5F_NEXT = f"NEXT: {CHAPTERS[6][0]} · {CHAPTERS[6][1]}"                        # "NEXT: VI · WHAT CHEAP COSTS"
assert S5F_NEXT == "NEXT: VI · WHAT CHEAP COSTS" and S5F_C[1] == "SODA ASH IN CALIFORNIA?"

# ---------------------------------------------------------------- U5: stage 1's draft said "POWDER AND SOAP" and carried no report
# date; the override names the annual report's own business ("Soaps and Detergent") and dates the figures (THE DATE RULE)
PAYOFF_OVERRIDE.update({5: (f"CLOSED · V · STANDALONE · ANNUAL REPORT, {dmy(FY26['report_date'])}",
                            f"SODA ASH {rs(FY26['soda_ash'])} CR", f"SOAPS + DETERGENTS {rs(FY26['soaps_detergents'])} CR")})
assert "→" not in "".join(PAYOFF_OVERRIDE[5])
