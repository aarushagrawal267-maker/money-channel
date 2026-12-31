# ======================================================================================================================
# ================================ STAGE-2 BLOCK (31 Dec 2026): chapters II and III (lines 24-51) ======================
# Every on-screen string of chapters II-III, built only from the MODEL BLOCK and stage 1's FILM BLOCK (no new research,
# no figure typed by hand). Worded for rule 5 (no 3 consecutive words of the line spoken while a text shows; quotes on
# RECREATION cards excepted). Inserted by insert_block40_s2.py; everything outside it is stage 1's facts.py (md5 asserted).
# ======================================================================================================================
SRC_PEOPLE = "AMUL DAIRY · LEADERSHIP PAGES"                    # [AMULDAIRY-PEOPLE] (Kurien, Patel, Dalaya pages; read 31 Dec 2026)
SRC_PATTERN = "NDDB · THE ANAND PATTERN"                       # [NDDB-PATTERN] (read 31 Dec 2026)
ROLE_ONLY = "ROLE AND DATES ONLY"
_KUR = PEOPLE["Verghese Kurien"]
_DAL = PEOPLE["H. M. (Harichand Megha) Dalaya"]
assert "Government Creamery" in _DOC and "unsuitable for spray-drying" in _DOC and "patronage bonus" in _DOC


def _frag(s):
    """a quoted fragment typed on a card, its marks stripped: it must stand word for word in the research docstring"""
    core = " ".join(s.replace("“", "").replace("”", "").replace("…", "").split())
    assert core in _DOC or core in " ".join(v[0] for v in QUOTES.values()), core
    return s


# ---------------------------------------------------------------- 2A: the engineer arrives (lines 24-25)
S2A_HEAD = "A GOVERNMENT CREAMERY · ANAND"                    # "to a Government Creamery" [AMULDAIRY-PEOPLE]; not "the ... creamery" (line 24)
S2A_DRAWN = ILLUSTRATION + " · A GENERIC CREAMERY"
S2A_KURIEN = (S2_KURIEN[0], S2_KURIEN[1])                      # VERGHESE KURIEN / ENGINEER · ANAND FROM 13 MAY 1949
S2A_ROLE = ("THE KAIRA UNION",) + tuple(S2_KURIEN[2].split(", "))   # MANAGER FROM APR 1950 / LATER GENERAL MANAGER
S2A_NOTE = ROLE_ONLY + " · AMUL DAIRY"                         # (Amul Dairy's leadership pages)
S2A_SIGN = "KAIRA UNION"
assert S2A_ROLE[1:] == ("MANAGER FROM APR 1950", "LATER GENERAL MANAGER") and "Apr 1950" in _KUR["roles"][1]
assert "13 MAY 1949" in S2A_KURIEN[1] and dmy(_KUR["arrived_anand"]) == "13 MAY 1949" and "engineer" in _KUR["roles"][0]

# ---------------------------------------------------------------- 2B: the buffalo; winter vs summer (lines 26-28)
S2B_HEAD = "THE BUFFALO"
S2B_SUMMER, S2B_WINTER = "SUMMER", "WINTER"
S2B_ROWS = (4, 10)                                              # a summer row of 4 cans, a winter pile of 2.5 rows (the RATIO only)
S2B_X = f"×{S2_WINTER:g}"                                       # ×2.5
S2B_X_SUB = "WINTER YIELD VS SUMMER"
S2B_RATIO = "ROWS SHOW THE RATIO, NOT LITRES"
S2B_1953 = f"BY {SURPLUS_CRISIS_YEAR}"
S2B_NOMKT = ("NO REGULAR MARKET", "FOR THE WINTER SURPLUS")      # "no regular market for the extra milk produced in winter"
assert S2B_ROWS[1] / S2B_ROWS[0] == S2_WINTER == 2.5 and S2B_X == "×2.5" and S2B_1953 == "BY 1953"
assert "no regular market for the extra milk produced in winter" in _DOC

# ---------------------------------------------------------------- 2C: milk spoils; buffalo milk thought unsuitable; Dalaya (29-31)
S2C_SPOILS, S2C_KEEPS = "SPOILS", "KEEPS"
S2C_POWDER, S2C_BUTTER = "POWDER", "BUTTER"
S2C_Q = [_frag("“…considered unsuitable"), _frag("for spray-drying due to"), _frag("its high fat content…”")]
S2C_Q_SRC = "AMUL DAIRY · H. M. DALAYA PAGE"
S2C_FAT = "BUFFALO MILK"
S2C_DALAYA = S2_DALAYA                                          # H. M. DALAYA / DAIRY TECHNOLOGIST · 1921–2004
S2C_NOTE = S2A_NOTE
S2C_DRYER = dict(title="SPRAY-DRYER", milk="MILK IN", air="HOT AIR", out="POWDER OUT", note=ILLUSTRATION + " · GENERIC")
_frag(" ".join(s.replace("“", "").replace("”", "").replace("…", "") for s in S2C_Q))
assert S2C_DALAYA == ("H. M. DALAYA", "DAIRY TECHNOLOGIST · 1921–2004") and (_DAL["born"], _DAL["died"]) == (1921, 2004)

# ---------------------------------------------------------------- 2D: help from outside; the ₹50 lakh plant; 31 Oct 1955 (32-34)
S2D_HEAD = "OUTSIDE HELP"
S2D_HELP = (("UNICEF", ""), ("NEW ZEALAND", "COLOMBO PLAN"), ("FAO", "TECHNICAL AID"))
S2D_LAKH = f"₹{S2_PLANT_LAKH:.0f} LAKH"                          # ₹50 LAKH ("A Rs.50 - lakh factory")
S2D_LAKH_Q = "₹?? LAKH"
S2D_LAKH_SUB = "POWDER + BUTTER PLANT"                          # not "powder and butter" (line 33)
S2D_PLAN = ILLUSTRATION + " · NOT THE REAL PLAN"
S2D_DONE = S2_DONE                                              # MON 31 OCT 1955
S2D_STAMP = "COMPLETED"
S2D_READY = "THE PLANT"
S2D_SAYS = ("AMUL SAYS", "A WORLD FIRST", "FOR BUFFALO-MILK PRODUCTS", "ITS OWN CLAIM · " + SRC_HIST)
assert PLANT_1955["help"] == ("UNICEF", "Government of New Zealand (Colombo Plan)", "FAO technical aid")
assert S2D_LAKH == "₹50 LAKH" and S2D_DONE == "MON 31 OCT 1955" and PLANT_1955["cost_rs"] == 50 * LAKH
assert "for the first time in the world" in _DOC and FIRST_IN_WORLD_CLAIM.startswith("Amul says")

# ---------------------------------------------------------------- 2E: the winter pile goes into the dryer; the name (35-36)
S2E_PILE = "THE WINTER SURPLUS"
S2E_YEAR = ("MILK ACCEPTED", "YEAR-ROUND")                       # "accept milk year-round" [AMULDAIRY-PEOPLE]; not "milk all year" (line 35)
S2E_PRICES = ("PRICES", "STEADIER")                             # PLANT_1955 what_changed
S2E_SRC = SRC_PEOPLE
S2E_NAME = BRAND_NAME["name"].upper()                           # AMUL (painted as a word: never the logo)
S2E_NAME_SUB = "'AMULYA' (SANSKRIT) = PRICELESS"                 # not "Sanskrit amulya, priceless" (line 36)
S2E_NAME_SRC = SRC_HIST
assert "accept milk year-round" in _DOC and "prices steadier" in PLANT_1955["what_changed"]
assert S2E_NAME == "AMUL" and BRAND_NAME["sanskrit"] == "Amulya = priceless" and "'Amulya'" in _DOC

# ---------------------------------------------------------------- 2F: the SNF line; answer A (37-38)
S2F_Q = [_frag("“The SNF surplus was created by the"), _frag("powder plant and was a source of"),
         _frag("powerful competitive advantage"), _frag("vis-à-vis the traditional competitors.”")]
S2F_Q_SRC = SRC_KURIEN04
S2F_SNF = "SNF = SOLIDS-NOT-FAT"
S2F_ANS = ("A · SURPLUS MILK", "DRIED INTO POWDER", "ANSWERED IN II")
S2F_NEXT = "NEXT: III · THE ANAND PATTERN"
assert " ".join(s.strip("“”") for s in S2F_Q) == QUOTES["snf_surplus"][0] and QUOTES["snf_surplus"][2] == "May 2004"

# ---------------------------------------------------------------- 3A: the village society; a share; the daily can (39-40)
S3A_HEAD = "TIER 1 · A VILLAGE SOCIETY"                         # not "the village society" (line 40)
S3A_SIGN = "SOCIETY"
S3A_BOOK = ("MEMBER'S", "PASSBOOK")
S3A_PAGE = ("MEMBER", "1 SHARE", "PAID")
S3A_RULE = ("MEMBERSHIP", "BUY 1 SHARE", "SELL MILK ONLY TO THE SOCIETY")
S3A_DAILY = "DAILY"
S3A_SRC = SRC_PATTERN
assert "buying a share and committing to sell milk only to the society" in _DOC and "every day" in _DOC

# ---------------------------------------------------------------- 3B: tested and paid; the bonus; open to all, one vote (41-43)
S3B_HEAD = "PAY · BONUS · VOTE"
S3B_SLIP = ("PAYMENT SLIP", "PAID ON FAT % + SNF %", "SNF = SOLIDS-NOT-FAT")
S3B_BONUS = ("YEAR-END BONUS", "SHARED BY LITRES POURED")         # "patronage bonus based on the quantity of milk poured"
S3B_MEMBERS = (3, 2, 1)                                         # an ILLUSTRATION: three members' cans (and bonus coins in proportion)
S3B_ILLUS = ILLUSTRATION + " · 3 MEMBERS"
S3B_OPEN = ("OPEN TO ALL", "REGARDLESS OF CASTE,", "CREED OR COMMUNITY")
S3B_VOTE = ("ONE VOTE EACH", "WHATEVER THEY POUR")               # not "one member, one vote" (line 43)
assert "payments based on the percentage of fat and SNF" in _DOC and "quantity of milk poured" in _DOC
assert "regardless of caste, creed or community" in _DOC and "one man one vote" in _DOC

# ---------------------------------------------------------------- 3C: union and federation; milk out, money back (44-45)
S3C_SOC = "SOCIETIES"
S3C_UNION = ("DISTRICT UNION", "OWNED BY THE SOCIETIES", "PROCESSING · FEED", "VET CARE · BREEDING")
S3C_FED = ("STATE FEDERATION", "OWNED BY THE UNIONS", "ONE BRAND")
S3C_MILK, S3C_MONEY = "MILK", "MONEY"
S3C_SRC = SRC_PATTERN
assert "owned by dairy cooperative societies" in _DOC and "provides feed, veterinary care and AI" in _DOC
assert "under one brand" in TIERS[2]

# ---------------------------------------------------------------- 3D: who runs it; Kurien's words; answer B part 1 (46-48)
S3D_HEAD = "WHO HIRES WHOM"
S3D_FARMERS = "MEMBERS"
S3D_BOARD = ("THE BOARD", "ELECTED BY MEMBERS")
S3D_PROS = ("PROFESSIONALS", "HIRED BY THE BOARD")
S3D_ACC = ("ACCOUNTABLE TO ELECTED LEADERS", SRC_PATTERN)         # "professionals are accountable to leaders elected by producers"
S3D_Q1 = [_frag("“They can hire me,"), _frag("they can fire me.”")]
S3D_Q1_HDR = "V. KURIEN · RECALLING 1964"
S3D_Q2 = [_frag("“In order to create an Anand"), _frag("(milk production system) it is"),
          _frag("important to first find a Bombay"), _frag("(milk demand system).”")]
S3D_Q2_HDR = "V. KURIEN · MAY 2004"
S3D_SRC = SRC_KURIEN04
S3D_ANS = ("B · PART 1 OF 2", "OWNERS: THE FARMERS", "WHERE THE RUPEES GO: SEE V")
assert " ".join(s.strip("“”") for s in S3D_Q1) == QUOTES["hire_fire"][0] and "1964" in QUOTES["hire_fire"][1]
assert " ".join(s.strip("“”") for s in S3D_Q2) == QUOTES["first_find_a_bombay"][0]
assert "professionals are accountable to leaders elected by producers" in _DOC

# ---------------------------------------------------------------- 3E: the pyramid with real counts; the average society (49-50)
S3E_HEAD = "FOUR TIERS · TODAY"
S3E_NTS = "AREAS " + NOT_TO_SCALE
S3E_TIERS = (   # (figure on the tier, words beside it, dated source)
    (f"{S3_COUNTS['farmers'] / LAKH:.0f} LAKH", "FARMERS", SRC_FY26),
    (f"≈ {grp(S3_COUNTS['societies'])}", "VILLAGE SOCIETIES", SRC_WEB),
    (f"{S3_COUNTS['unions']}", "DISTRICT UNIONS", SRC_FY26),
    (f"{S3_COUNTS['federation']}", "FEDERATION · GCMMF", "ONE BRAND"),
)
S3E_AVG = "THE AVERAGE SOCIETY"
S3E_FARMERS = f"≈ {S3_PER_SOC[0]} FARMERS"
S3E_LITRES = f"≈ {grp(S3_PER_SOC[1])} L A DAY"
S3E_CANS_N = S3_PER_SOC[1] / CAN_L                              # 6.8 cans on the unit
S3E_CANS = f"= {S3E_CANS_N:.1f} CANS · " + UNIT_CAN
S3E_AVG_NOTE = (f"AVERAGES · {COMPUTED}", f"36 LAKH ÷ {grp(VILLAGES['Sep 2024 (GCMMF AGM)'])} · 3.1 CRORE L ÷ "
                f"{grp(VILLAGES['Sep 2024 (GCMMF AGM)'])}")
assert [t[0] for t in S3E_TIERS] == ["36 LAKH", "≈ 18,600", "18", "1"]
assert S3E_FARMERS == "≈ 194 FARMERS" and S3E_LITRES == "≈ 1,700 L A DAY" and abs(S3E_CANS_N - 6.8) < 1e-9
assert FY26["farmers"] / LAKH == 36 and FY26["litres_a_day"] / CRORE == 3.1 and VILLAGES["Sep 2024 (GCMMF AGM)"] == 18_600

# ---------------------------------------------------------------- 3F: the copies; hand-off (51)
S3F_MODEL = "THE ANAND PATTERN"
S3F_COPIES = ILLUSTRATION + " · COPIES"
S3F_NEXT = "NEXT: IV · OPERATION FLOOD"
assert NDDB_FOUNDED == 1965
