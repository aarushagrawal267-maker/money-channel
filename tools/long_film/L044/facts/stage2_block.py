# ======================================================================================================================
# ============================== THE STAGE-2 BLOCK (1 Jan 2027 UTC): chapters II and III (lines 23-47) ==================
# Built ONLY from the MODEL BLOCK and the FILM BLOCK above (no new research). Every on-screen string of II and III is here,
# computed and asserted; the chapters read them as F.NAME. RECREATION lines stand word for word in the research docstring
# (_q2). Rule 5: none of these strings repeats 3+ consecutive spoken words of the line spoken while it shows (rule444.py);
# the RECREATION quotes are the accepted exception. Screen-only facts: NIRMA PRIVATE LIMITED · 25 FEB 1980 (2E).
# ======================================================================================================================


def _q2(s):
    """a RECREATION line must stand word for word in the research docstring (line breaks closed up)"""
    core = s.strip("“”… ").rstrip(" …")
    assert " ".join(core.split()) in _DOC, core
    return s


# ---------------------------------------------------------------- II · 2A · THE FIRST SALES (lines 23-25)
S2A_HEAD = f"THE FIRST SALES · {START_YEAR}"                                   # "THE FIRST SALES · 1969"
S2A_FILE_HEAD = "FILE · ROLE AND DEPARTMENT"                                   # a plain office file tag: no emblem, no photo
S2A_FILE = ("KARSANBHAI PATEL",                                                # line 23 (the voice says "Kursunbhai")
            "B.SC. CHEMISTRY · GUJARAT UNIVERSITY",                            # FOUNDER["degree"] [NUVOCO-DRHP-2021]
            "GEOLOGY AND MINING DEPT, GUJARAT",                                # [BT-2023] wording ([TBI-2019]: Mining and Geology)
            "NUVOCO DRHP, 2021 · BUSINESS TODAY")                              # the sources of the two rows
S2A_COUNT = f"{DOOR_TO_DOOR['packets_a_day'][0]}–{DOOR_TO_DOOR['packets_a_day'][1]}"   # "15–20" (line 24, "twenty")
S2A_COUNT_LAB = "PACKETS EACH DAY"                                             # rule 5: not "packets a day"
S2A_BT = "AS TOLD BY BUSINESS TODAY"                                           # rule 5: not "as Business Today tells it"
S2A_PATH = ("HOME", "OFFICE")                                                  # the painted cycle path's two ends
S2A_SOLID, S2A_RANGE = DOOR_TO_DOOR["packets_a_day"]                           # 15 solid pouches, 5 more outlined (the range)
S2A_MB = ("MONEY BACK", "WITH EVERY PACKET", "THEBETTERINDIA.COM · 4 FEB 2019")   # line 25 (rule 5: not "the Better India")
assert FOUNDER["degree"] == "B.Sc. chemistry, Gujarat University" and S2A_FILE[1] == "B.SC. CHEMISTRY · GUJARAT UNIVERSITY"
assert S2A_COUNT == "15–20" and (S2A_SOLID, S2A_RANGE) == (15, 20) and DOOR_TO_DOOR["by"] == "bicycle"
assert "bachelor of science in chemistry degree from the Gujarat University" in _DOC and "Geology and Mining Department" in _DOC
assert "15-20 packets a day on his way to the office" in _DOC and "money back' guarantee with every packet" in _DOC
assert "The Better India, 4 Feb 2019" in _DOC and "Department of Mining and Geology" in _DOC

# ---------------------------------------------------------------- II · 2B · CHEAPER BECAUSE … (lines 26-27)
S2B_HEAD = "CHEAPER BECAUSE …"
S2B_SUB = "BY SOURCE · NEITHER GIVES A COST FIGURE"
S2B_NIRMA_HEAD = "NIRMA LTD · ABOUT NIRMA (WEBSITE)"
S2B_NIRMA = _q2("“" + QUOTES["nirma_how"][0] + " …”")
S2B_NIRMA_FOOT = f"RECREATION · {SRC_WEB}"
S2B_PH_HEAD = "C.K. PRAHALAD & S.L. HART · 10 JAN 2002"
S2B_PH = _q2("“Nirma created a new business system that included a new product formulation, low-cost manufacturing process, …”")
S2B_PH_FOOT = "RECREATION · REAL WORDS · STRATEGY+BUSINESS"
S2B_TAGS = ("NIRMA'S OWN WORDS", "PRAHALAD & HART, 2002")
assert "indigenous process, packaging and low-profiled marketing" in S2B_NIRMA and "10 Jan 2002" in _DOC
assert "a new product formulation, low-cost manufacturing process" in S2B_PH and "C.K. Prahalad and Stuart L. Hart" in _DOC and "strategy+business" in _DOC
assert "exact cost per kg, margins" in MECHANISM_FOLKLORE[2]                  # no cost figure exists in any source read

# ---------------------------------------------------------------- II · 2C · THE PACK · THE SELLING (lines 28-29)
S2C_HEAD = "THE PACK · THE SELLING"
S2C_POUCH = "“IN PLASTIC POUCHES”"
S2C_POUCH_SRC = "OUTLOOK, 18 OCT 1997"
S2C_JINGLE = ("THE JINGLE", "FIRST AIRED: LATE 1970s", f"AGENCY: {JINGLE['made_by'].upper()}", "AFAQS · 15 DEC 2025")
S2C_JINGLE_NOTE = "ITS TITLE WORDS ONLY · NO AD SHOWN"
assert "in plastic pouches" in QUOTES["outlook_price"][0] and QUOTES["outlook_price"][2] == "18 Oct 1997" and PACKAGING_1997 == "plastic pouches"
assert JINGLE["first_aired"] == "late 1970s" and S2C_JINGLE[2] == "AGENCY: POORNIMA ADVERTISING" and "afaqs, 15 Dec 2025" in _DOC

# ---------------------------------------------------------------- II · 2D · THE PROCESS · THE RULES (lines 30-32)
S2D_HEAD = "THE PROCESS · THE RULES"
S2D_TOWER = ("SPRAY-DRIED", f"{IS4955['first']} GRADE")                          # "1968 GRADE" (lit on "spray-dried")
S2D_PAN = ("DRY-MIXED", f"{IS4955['dry_mix_grade_added']} GRADE")               # "1978 GRADE" (lands on "seventy-eight")
S2D_NOTE = "GENERIC DIAGRAMS"
S2D_STD = "IS 4955 · BIS · FOREWORD, DEC 2001"                                  # the source of both grades
S2D_CASE_BACK = ("THE RULES", "A COURT CASE")                                  # the card's back (no figure before "eighty-one")
S2D_CASE_HEAD = f"{COURT_1981['citation'].upper()} · HIGH COURT OF GUJARAT"      # "1981 E.L.T. 617 (GUJ.) · HIGH COURT OF GUJARAT"
S2D_CASE_NAME = COURT_1981["case"]                                             # "Nirma Chemical Works & Ors. v. Union of India & Ors."
S2D_CASE_Q = _q2("“… no process is ordinarily carried on with the aid of power”")      # the exemption's words, via the SC
S2D_CASE_FOOT = f"RECREATION · CITED BY SUPREME COURT, {dmy(SC_1991)}"        # "... 17 SEP 1991"
S2D_EXEMPT = "EXCISE DUTY · EXEMPT"
S2D_STAMP = "A COURT-UPHELD EXEMPTION"                                          # line 32 (never "evasion"; no duty figure)
assert S2D_TOWER[1] == "1968 GRADE" and S2D_PAN[1] == "1978 GRADE" and "produced by dry mixing" in _DOC and IS4955["fourth_revision"] == "Dec 2001"
assert S2D_CASE_HEAD == "1981 E.L.T. 617 (GUJ.) · HIGH COURT OF GUJARAT" and COURT_1981["court"] == "Gujarat High Court" and COURT_1981["decided"].year == 1981
assert "Nirma Chemical Works & Ors. v. Union of india & Ors., 1981 E.L.T. 617 (Guj.)" in _DOC and dmy(SC_1991) == "17 SEP 1991"
assert "court-upheld exemption" in LEFT_OUT + CARE or "court-upheld excise exemption" in CARE

# ---------------------------------------------------------------- II · 2E · MANY HANDS (line 33)
S2E_HEAD = "MANY HANDS"
S2E_LABS = ("WORKERS · MIXING", "WORKERS · PACKING", "SHOPKEEPERS · STOCKING")
S2E_GENERIC = "SIMPLE FIGURES · GENERIC"
S2E_CO = ("NIRMA PRIVATE LIMITED", f"INCORPORATED {dmy(NIRMA_LTD_INCORPORATED)}",
          f"FIRST FACTORY: {FIRST_FACTORY_1980.split(',')[0].upper()}", "NUVOCO DRHP, 2021 · NIRMA'S TIMELINE")
assert S2E_CO[1] == "INCORPORATED 25 FEB 1980" and S2E_CO[2] == "FIRST FACTORY: TRIKAMPURA" and "“Nirma Private Limited”" in _DOC

# ---------------------------------------------------------------- II · 2F · ANSWER A (line 34)
S2F_HEAD = "QUESTION A · ANSWERED"
S2F_A = (LOOPS["A"][0], LOOPS["A"][1] + " " + LOOPS["A"][2], "THE COST", "KEPT LOW, BY DESIGN")   # A · PRICE OR COST? · THE COST
S2F_NEXT = f"NEXT: {CHAPTERS[3][0]} · {CHAPTERS[3][1]}"                        # "NEXT: III · THE GIANT'S ANSWER"
assert S2F_A[1] == "PRICE OR COST?" and S2F_NEXT == "NEXT: III · THE GIANT'S ANSWER"

# ---------------------------------------------------------------- III · 3A · THE CASE WRITERS (lines 35-36)
S3A_HEAD = "THE CASE WRITERS"
S3A_INSEAD_HEAD = "INSEAD CASE 4985 · BUTLER & GHOSHAL · 18 DEC 2002"
S3A_INSEAD = _q2("“" + QUOTES["insead"][0] + " …”")
S3A_INSEAD_FOOT = F_REC_FOOT                                                    # "RECREATION · CASE ABSTRACT, READ 31 DEC 2026"
S3A_PH_HEAD = S2B_PH_HEAD
S3A_PH = _q2("“" + QUOTES["hll_dismissed"][0] + "”")                          # EXACT: "HLL, in typical MNC fashion, ..."
S3A_PH_FOOT = S2B_PH_FOOT
S3A_KEY = "HLL = HINDUSTAN LEVER (LATER HUL)"
assert "INSEAD case 4985, 18 Dec 2002" in _DOC and "overtakes the long-time market leader" in S3A_INSEAD
assert S3A_PH == "“HLL, in typical MNC fashion, initially dismissed Nirma's strategy.”" and "Hindustan Lever's (now HUL)" in _DOC

# ---------------------------------------------------------------- III · 3B · STING · WHEEL (lines 37-38)
S3B_HEAD = "A CODE NAME · A NEW BRAND"
S3B_STING = ("PROJECT STING", "HLL'S CODE NAME", "DARDEN CASE SERIES · 3 SEP 2004")   # the name only (the expansion is SECOND)
S3B_FILE_ROW = "HINDUSTAN LEVER (HLL)"                                         # the giant named on the file (line 37: "a Lever project")
S3B_WHEEL_TAG = ("WHEEL",)                                                     # a plain white pouch with the typed word only
S3B_WHEEL = ("LAUNCHED IN THE 1980s", "HUL'S OWN WORDS · NO EXACT YEAR", f"HUL WHEEL PAGE · READ {dmy(WEBSITE_TODAY['read'])}")
assert "STING" in PROJECT_STING and "3 Sep 2004" in _DOC and "Hindustan Lever (HLL)" in _DOC and "expansion of the acronym SECOND" in PROJECT_STING
assert WHEEL["launched"] == "the 1980s" and "Launched in the 1980s by Hindustan Unilever" in QUOTES["wheel_1980s"][0]

# ---------------------------------------------------------------- III · 3C · HOW WHEEL WAS BUILT (lines 39-42; Prahalad & Hart)
S3C_HEAD = "HOW WHEEL WAS BUILT"
S3C_SRC = "SOURCE: PRAHALAD & HART, 2002 (STRATEGY+BUSINESS)"                  # visible on the station for lines 39-42 (CARE)
S3C_RIVER = ("FOR RIVERS · PUBLIC WATER SYSTEMS", "OIL : WATER RATIO · REDUCED", "OIL", "WATER")
S3C_PLANT = ("DECENTRALISED", "SCHEMATIC · NOT A MAP")
S3C_COST = ("COST STRUCTURE: CHANGED", "LOW PRICE POINT", "DIAGRAM · NOT TO SCALE", "NO FIGURES GIVEN")
S3C_NOT = "NOT ONLY A PRICE CUT"
S3C_REBUILT = "COSTS REBUILT"                                                   # line 42 ("rebuilt")
assert "rivers and other public water systems" in _DOC and "reduce the ratio of oil to water" in _DOC
assert "HLL decentralized the production, marketing, and distribution" in _DOC and "changed the cost structure" in _DOC
assert "no invented cost breakdown" in (CARE + LEFT_OUT).lower() or "No invented cost breakdown" in CARE

# ---------------------------------------------------------------- III · 3D · THE SHARE CARDS (lines 43-45): two dated cards, never a line
S3D_HEAD = "THE SHARE CARDS · NOT A LINE"
_s97, _s01 = MARKET_SHARE["1997"], MARKET_SHARE["c.2001"]
S3D_CARD1 = (f"{_s97[0]}%", "NIRMA'S SHARE", "DETERGENTS + WASHING POWDER", "OUTLOOK, 18 OCT 1997")
S3D_CARD2 = (f"{_s01[0]}% EACH", "NIRMA AND HLL · DETERGENTS", "c.2001 · PRAHALAD & HART, JAN 2002", "CITING INDIAINFOLINE.COM")
S3D_MID = ("DIFFERENT MEASURES", "TWO SNAPSHOTS, NOT A LINE")
S3D_CLOSE = "“CLOSE COMPETITORS” · c.2001"
assert S3D_CARD1[0] == "40%" and S3D_CARD2[0] == "38% EACH" and _s01[0] == _s01[1] == 38
assert "40 per cent share" in _DOC and "close competitors in the detergent market, with 38 percent market share each" in _DOC
assert "citing IndiaInfoline.com" in _DOC and _s97[3] == "Outlook, 18 Oct 1997"

# ---------------------------------------------------------------- III · 3E · WHEEL, DECADES ON (line 46)
S3E_HEAD = "WHEEL, DECADES ON"
S3E_FIG = f"{WHEEL['households_claim'] / M:.0f} MILLION"                       # "167 MILLION" (line 46, "sixty-seven")
S3E_LAB = "HOUSEHOLDS · HUL'S CLAIM"
S3E_SRC = f"HUL WEBSITE · UNDATED PAGE · READ {dmy(WEBSITE_TODAY['read'])}"
S3E_NOW = (B_NOW, SRC_WHEEL)                                                   # "₹93" · "WHEEL 1 KG MRP · AS REPORTED 10 NOV 2026"
assert S3E_FIG == "167 MILLION" and "trusted by over 167 million Indian households" in _DOC and S3E_NOW[0] == "₹93"
assert "a trusted name in the market for decades" in _DOC

# ---------------------------------------------------------------- III · 3F · ANSWER B (line 47)
S3F_HEAD = "QUESTION B · ANSWERED"
S3F_B = (LOOPS["B"][0], LOOPS["B"][1] + " " + LOOPS["B"][2], "ITS OWN COSTS, REBUILT", "PRAHALAD & HART'S ACCOUNT")
S3F_NEXT = f"NEXT: {CHAPTERS[4][0]} · {CHAPTERS[4][1]}"                        # "NEXT: IV · MAKING THE INGREDIENTS"
assert S3F_B[1] == "THE GIANT'S REPLY?" and S3F_NEXT == "NEXT: IV · MAKING THE INGREDIENTS"

# ---------------------------------------------------------------- U3: stage 1's draft "40% (1997) → 38% EACH (c.2001)" joined two
# different measures with an arrow (a trend): replaced by one dated measure
PAYOFF_OVERRIDE.update({3: ("CLOSED · III · THE ANSWER", "WHEEL · DECENTRALISED · COSTS REBUILT", "LEVEL BY c.2001: 38% EACH")})
assert "→" not in PAYOFF_OVERRIDE[3][2]
