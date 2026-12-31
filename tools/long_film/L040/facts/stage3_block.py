# ======================================================================================================================
# ================================ STAGE-3 BLOCK (31 Dec 2026): chapters IV and V (lines 52-77) ========================
# Every on-screen string of chapters IV-V, built only from the MODEL BLOCK, stage 1's FILM BLOCK and the STAGE-2 BLOCK (no
# new research, no figure typed by hand). Worded for rule 5 (no 3 consecutive words of the line spoken while a text shows;
# quotes on RECREATION cards excepted). Inserted by insert_block40_s3.py; everything outside it is stage 2's facts.py (md5
# asserted).
# ======================================================================================================================
_LO = " ".join(LEFT_OUT.split())
SRC_NDDB_OF = "NDDB · OPERATION FLOOD"                           # [NDDB-OF] (read 31 Dec 2026)
SRC_GCMMF23 = "GCMMF STATEMENT · 19 AUG 2023"                   # [GCMMF-AGM49] (six unions and Rs 121 crore in 1973)
SRC_PIB24 = "PIB · 25 NOV 2024"                                 # [PIB-2024] (largest producer since 1998)
SRC_KTABLE = "V. KURIEN · MAY 2004 · TABLE 2"                   # Kurien's Operation Flood table [KURIEN-WB-2004]
assert "GCMMF 49th AGM statement, 19 Aug 2023" in _DOC and "turnover of Rs. 121 crores" in _DOC
assert "25 Nov 2024" in _DOC and "World's largest producer of milk since 1998" in _DOC
GLASS_FULL_G = 500                  # a DRAWING scale (not a fact): one drawn glass holds 500 g; 4B and 4F use the same glass
KG_PER_L = 1.03                     # the MODEL BLOCK's own conversion in gcmmf_share_of_india (litres x 1.03 kg)
assert abs(FY26["litres_a_day"] * 365 * KG_PER_L / (INDIA_MILK_MT["2025-26"] * 1e9) - gcmmf_share_of_india) < 1e-12
assert max(PER_CAPITA_G_DAY.values()) < GLASS_FULL_G


def _dash(s):
    return s.replace("-", "–")


# ---------------------------------------------------------------- 4A: 1964, the decision (nobody named); NDDB 1965, Anand (52-53)
S4A_HEAD = "A NATIONAL COPY"                                    # not "copy the model nationally" (line 52)
S4A_YEAR = int(CHAPTERS[4][2][:4])                              # 1964 (the J4 board's first year)
S4A_1964 = f"{S4A_YEAR}"
S4A_DECIDE = ("THE DECISION", "COPY IT ACROSS INDIA")           # "the government decided to copy the model nationally"; nobody named
S4A_DECIDE_SRC = SRC_KURIEN04                                    # his account of 1964 (the listener is NOT named)
S4A_MODEL = S3F_MODEL                                            # THE ANAND PATTERN (3F's stamp)
S4A_COPIES = S3F_COPIES                                          # ILLUSTRATION · COPIES
S4A_NDDB = "NDDB"
S4A_1965 = f"{S4_NDDB}"
S4A_NDDB_SUB = "FOUNDED AT ANAND"                               # not "set up at Anand" (line 53)
S4A_NDDB_SRC = SRC_HIST + " · " + SRC_PIB22
assert S4A_YEAR == 1964 and "in 1964 the government decided to copy the model nationally; NDDB was set up in 1965" in _LO
assert "1965 The National Dairy Development Board (NDDB) was established at Anand" in _DOC and S4A_1965 == "1965"

# ---------------------------------------------------------------- 4B: India's milk in MILLION TONNES; glasses 124 g -> 107 g (54-55)
S4B_HEAD = "INDIA'S MILK"                                       # not "short of milk" (line 54)
S4B_UNIT = "MILLION TONNES A YEAR"
S4B_AXIS = (0, 260, 50)                                          # one axis from 0 for every bar (4B and 4E)
S4B_YEARS = (1950, 2027, 10)                                     # bars spaced by real years (fiscal year starts + 0.75)
CHART = [   # (fiscal year, x position in years, million tonnes, its source) - the bars of 4B / 4E, every value from INDIA_MILK_MT
    ("1950-51", 1950.75, INDIA_MILK_MT["1950-51"], SRC_PIB22),
    ("1968-69", 1968.75, INDIA_MILK_MT["1968-69"], SRC_PIB22),
    ("1979-80", 1979.75, INDIA_MILK_MT["1979-80"], SRC_PIB22),
    ("1989-90", 1989.75, INDIA_MILK_MT["1989-90"], SRC_PIB22),
    ("1995-96", 1995.75, INDIA_MILK_MT["1995-96"], SRC_NDDB),
    ("2010-11", 2010.75, INDIA_MILK_MT["2010-11"], SRC_NDDB),
    ("2020-21", 2020.75, INDIA_MILK_MT["2020-21"], SRC_NDDB),
    ("2025-26", 2025.75, INDIA_MILK_MT["2025-26"], SRC_BAHS),
]
CHART_LBL = [f"{v:g}" for (_y, _x, v, _s) in CHART]              # 17 · 21.2 · 30.4 · 51.4 · 66.2 · 121.8 · 210 · 253.81
S4B_1968 = (CHART_LBL[1], "1968-69 · " + SRC_PIB22)              # 21.2 (lands on "twenty-one")
S4B_GLASS = (("1950-51", PER_CAPITA_G_DAY["1950-51"]), ("1970", PER_CAPITA_G_DAY["1970"]))
S4B_G_LBL = tuple(f"{g} G" for (_y, g) in S4B_GLASS)             # 124 G · 107 G
S4B_G_HEAD = "CONSUMPTION, PER PERSON"                          # "per capita consumption" [PIB-2022]; not "milk per person" (line 55)
S4B_G_SUB = "G A DAY · " + SRC_PIB22
S4B_G_SCALE = f"1 GLASS = {GLASS_FULL_G} G · TO SCALE"
assert [y for (y, *_r) in CHART] == ["1950-51", "1968-69", "1979-80", "1989-90", "1995-96", "2010-11", "2020-21", "2025-26"]
assert CHART_LBL == ["17", "21.2", "30.4", "51.4", "66.2", "121.8", "210", "253.81"] and S4B_AXIS[1] > INDIA_MILK_MT["2025-26"]
assert S4B_G_LBL == ("124 G", "107 G") and "per capita consumption of milk in the country was only 124 grams per day" in _DOC
assert "By 1970, this figure had dropped to 107 grams per day" in _DOC

# ---------------------------------------------------------------- 4C: the gift, sold in the cities; 18 milksheds; the pump (56-59)
S4C_HEAD = "OPERATION FLOOD"
S4C_PHASE = "PHASE I · " + _dash(OF["phase1"][:9]) + " · PAID FOR BY A GIFT"      # PHASE I · 1970–1980 · PAID FOR BY A GIFT
S4C_GIFT = ("THE GIFT", "SKIMMED MILK POWDER · BUTTER OIL", "FROM THE EEC, THROUGH THE WFP")   # not "gifted by the" (line 57)
S4C_GIFT_SRC = SRC_NDDB_OF
S4C_SOLD = ("SOLD IN THE CITIES", "THE PROCEEDS BUILT DAIRIES")  # [TIF-2019] "to urban centres"; WB OED "food aid sold"
S4C_SOLD_SRC = SRC_TIF19
S4C_SHEDS = f"{S4_MILKSHEDS} MILKSHEDS"                         # 18 MILKSHEDS (lands on "eighteen")
S4C_SHEDS_SUB = "TIED TO THE 4 BIG CITIES · " + SRC_NDDB_OF       # not "linked to the four metro cities" (line 58)
S4C_METROS = ("DELHI", "MUMBAI", "KOLKATA", "CHENNAI")
S4C_MAP_NOTE = "SCHEMATIC · " + NOT_TO_SCALE + " · PLACES ILLUSTRATIVE"
S4C_Q = [_frag("“External resource support is required for"), _frag("priming the pump and must be used to enable"),
         _frag("and enhance domestic production rather than"), _frag("to promote disabling dependence.”")]
S4C_Q_HDR = "V. KURIEN · MAY 2004"
S4C_Q_SRC = SRC_KURIEN04
assert OF["phase1_funding"].endswith("skimmed milk powder and butter oil gifted by the EEC through the World Food Programme")
assert S4C_PHASE.startswith("PHASE I · 1970–1980") and "Delhi, Mumbai, Kolkata and Chennai" in _DOC and S4C_SHEDS == "18 MILKSHEDS"
assert '"to urban centres"' in _DOC and "the proceeds of such sale to build milk-processing capacity" in _DOC
assert " ".join(s.strip("“”") for s in S4C_Q) == QUOTES["pump_priming"][0]

# ---------------------------------------------------------------- 4D: GCMMF 1973; the union ladder; World Bank; societies; cost (60-62)
S4D_1973 = f"{S4_GCMMF[0]}"
S4D_UNION = "UNION"
S4D_LADDER = [   # (count label, year, source): the label and its year change at the same moment
    (f"{GCMMF_UNIONS[1973]} UNIONS", "1973", SRC_GCMMF23),
    (f"{GCMMF_UNIONS[2006]} UNIONS", "2006", SRC_UNI06),
    (f"{GCMMF_UNIONS[2026]} UNIONS", _dash("2023-26"), SRC_FY26),
]
S4D_LADDER_N = (GCMMF_UNIONS[1973], GCMMF_UNIONS[2006], GCMMF_UNIONS[2026])
S4D_FED = ("GCMMF", "TO MARKET JOINTLY")                         # "established in 1973 to jointly market" [KURIEN-WB-2004]
S4D_121 = f"₹{S4_GCMMF[2]} CRORE"                                # ₹121 CRORE (never ₹49 crore)
S4D_121_SUB = "FIRST-YEAR TURNOVER"
S4D_121_SRC = SRC_GCMMF23
S4D_WB = ("THE WORLD BANK", "LOANS FROM MAR 1974 · 5 PROJECTS", "$360 MILLION IN PHASE III")   # not "World Bank loans" (line 61)
S4D_WB_SRC = SRC_WB98 + " · " + SRC_KURIEN04.replace(" · WORLD BANK CASE STUDY", "")
S4D_SOC_HEAD = "VILLAGE SOCIETIES IN THE SCHEME"
S4D_SOC = [(grp(OF_TABLE[p]["dcs_thousand"] * 1000), d) for p, d in (("Phase I", "MAR 1981"), ("Phase II", "MAR 1985"),
                                                                       ("Phase III", "MAR 1996"))]
S4D_SOC_N = tuple(OF_TABLE[p]["dcs_thousand"] for p in ("Phase I", "Phase II", "Phase III"))
S4D_SOC_SRC = SRC_KTABLE
S4D_73K = f"≈ {grp(S4_COOPS_1996)}"                              # ≈ 73,000 (lands on "seventy-three")
S4D_73K_SUB = "BY 1996 · " + SRC_PIB22
S4D_COST = f"≈ ₹{grp(S4_COST_CR)} CRORE"                         # ≈ ₹1,700 CRORE (lands on "seventeen")
S4D_COST_SUB = "3 PHASES · " + _dash(f"{OF['launched']}-{OF['ended']}") + " · NOMINAL"
S4D_COST_SRC = SRC_KTABLE + " · AMUL DAIRY"
assert S4D_1973 == "1973" and S4D_121 == "₹121 CRORE" and [s[0] for s in S4D_LADDER] == ["6 UNIONS", "12 UNIONS", "18 UNIONS"]
assert OF["world_bank_projects_from"] == "March 1974 (five projects)" and OF["world_bank_phase3_usd"] == 360 * M
assert "five dairy development projects" in _DOC and "US$360 million from the World Bank" in _DOC
assert "to jointly market" in _DOC
assert S4D_SOC == [("13,300", "MAR 1981"), ("34,500", "MAR 1985"), ("72,500", "MAR 1996")]
assert "July 1970 - March 1981" in _DOC and "Oct 1979 - Mar 1985" in _DOC and "Apr 1985 - Mar 1996" in _DOC
assert S4D_73K == "≈ 73,000" and S4D_COST == "≈ ₹1,700 CRORE" and S4D_COST_SUB == "3 PHASES · 1970–1996 · NOMINAL"

# ---------------------------------------------------------------- 4E: growth; largest since 1998; 253.81 MT; ×12; ≈ 30 days (63-66)
S4E_HEAD = S4B_HEAD
S4E_GROWTH = ((S4_GROWTH[0], _dash("1951-69")), (S4_GROWTH[1], _dash("1971-94")))   # UNDER 1% A YEAR (1951–69) -> OVER 4% (1971–94)
S4E_GROWTH_SRC = SRC_WB98
S4E_OF = "OPERATION FLOOD · " + _dash(f"{OF['launched']}-{OF['ended']}")
S4E_1998 = ("LARGEST PRODUCER", f"SINCE {LARGEST_PRODUCER_SINCE}", SRC_PIB24)   # not "largest milk producer" (line 64)
S4E_NOW = (CHART_LBL[-1], "MILLION TONNES", "2025-26", SRC_BAHS)  # 253.81 (lands on "two hundred")
S4E_X = (f"×{S4_X}", "SINCE 1968-69 · " + COMPUTED)               # ×12 (lands on "twelve")
S4E_DAYS = (f"≈ {S4_DAYS} DAYS", "FOR ALL OF 1968-69's MILK, NOW", COMPUTED + f" · {S4_1968:g} ÷ {S4_NOW:g} × 365")
S4E_SRC = "BARS: " + SRC_PIB22 + " · " + SRC_NDDB + " · BAHS 2026"
assert OF_GROWTH_PCT["1951-69"] < 1 and OF_GROWTH_PCT["1971-94"] > 4 and S4E_GROWTH[0][1] == "1951–69"
assert S4E_OF == "OPERATION FLOOD · 1970–1996" and S4E_1998[1] == "SINCE 1998" and S4E_NOW[0] == "253.81"
assert S4E_X[0] == "×12" and S4E_DAYS[0] == "≈ 30 DAYS" and round(S4_1968 / S4_NOW * 365) == 30

# ---------------------------------------------------------------- 4F: availability vs the world; hand-off (67-68)
S4F_AV = ("AVAILABILITY", "NOT WHAT EACH PERSON DRINKS", "= PRODUCTION ÷ POPULATION")
S4F_G = ((f"{S4_G[0]} G A DAY", "INDIA · 2025-26", SRC_BAHS), (f"{S4_G[1]} G", "WORLD AVERAGE", SRC_DAHD))
S4F_SCALE = S4B_G_SCALE
S4F_NEXT = "NEXT: V · AMUL TODAY"                                 # not "what did the Gujarat federation become" (line 68)
assert S4F_G[0][0] == "492 G A DAY" and S4F_G[1][0] == "333 G" and "Per capita milk availability stood at 492 grams" in _DOC
assert "global average of 333 grams" in _DOC

# ---------------------------------------------------------------- 5A: the dated year; two measures, two ledgers (69-71)
S5A_HEAD = "ITS OWN BOOKS"                                         # not "by its own latest" (line 69)
S5A_FY = "FY2025-26"
S5A_REL = "RELEASED " + dmy(FY26["released"]) + " · GCMMF"        # RELEASED 5 APR 2026 · GCMMF
S5A_L1 = ("GCMMF'S OWN SALES", "THE FEDERATION ALONE")           # not "the federation's own sales" (line 70)
S5A_L1_FIG = f"₹{grp(S5_SALES_CR)} CRORE"                         # ₹73,450 CRORE (lands on "seventy-three")
S5A_L1_UP = f"+{S5_GROWTH:g}%"                                    # +11.4% (lands on "eleven")
S5A_L1_PREV = f"ON ₹{grp(FY26['gcmmf_prev_rs'] / CRORE)} CRORE · FY2024-25"
S5A_L2 = ("AMUL BRAND", "GCMMF + MEMBER UNIONS")                  # un-duplicated, everything under the brand
S5A_L2_FIG = S5_BRAND                                             # OVER ₹1 LAKH CRORE (lands on "over")
S5A_L2_USD = S5_USD                                               # OVER $10 BILLION (lands on the second "Over")
S5A_SRC = SRC_FY26
S5A_TWO = ("TWO MEASURES", "NEVER ADDED TOGETHER")
assert S5A_REL == "RELEASED 5 APR 2026 · GCMMF" and S5A_L1_FIG == "₹73,450 CRORE" and S5A_L1_UP == "+11.4%"
assert S5A_L1_PREV == "ON ₹65,911 CRORE · FY2024-25" and S5A_L2_FIG == "OVER ₹1 LAKH CRORE" and S5A_L2_USD == "OVER $10 BILLION"

# ---------------------------------------------------------------- 5B: 36 lakh farmers, 18 unions, 3.1 crore litres = 12.4 pools (72)
S5B_FARMERS = (f"{FY26['farmers'] / LAKH:.0f} LAKH", "FARMERS")
S5B_UNIONS = (f"{FY26['unions']}", "UNIONS")
S5B_LITRES = f"{FY26['litres_a_day'] / CRORE:g} CRORE L A DAY"    # 3.1 CRORE L A DAY (lands on "three")
S5B_POOLS = f"= {POOLS_TODAY:.1f} POOLS"                         # = 12.4 POOLS (lands on "litres")
S5B_SRC = SRC_FY26
S5B_UNIT = (UNIT_POOL, UNIT_POOL_SUB)
S5B_SPECK = ("THE 1948 DAY", "ONE CAN")
assert (S5B_FARMERS[0], S5B_UNIONS[0], S5B_LITRES, S5B_POOLS) == ("36 LAKH", "18", "3.1 CRORE L A DAY", "= 12.4 POOLS")

# ---------------------------------------------------------------- 5C: about fifteen times the first year, after inflation (73)
S5C_HEAD = "IN REAL TERMS"                                        # not "after inflation" as a heading (line 73)
S5C_COIN_CR = round(turnover_1973_in_2025_rs_crore, -1)          # one coin = GCMMF's 1973 turnover in 2025 rupees (≈ ₹4,780 crore)
S5C_COINS = round(turnover_real_x, 1)                            # 15.4 coins for FY2025-26 (15 and a part)
S5C_1973 = ("1973 · FIRST YEAR", f"₹{S4_GCMMF[2]} CRORE THEN", f"≈ ₹{grp(S5C_COIN_CR)} CRORE IN 2025 RUPEES")
S5C_NOW = ("FY2025-26", S5A_L1_FIG, SRC_FY26)
S5C_COIN = f"1 COIN = ≈ ₹{grp(S5C_COIN_CR)} CRORE (2025 ₹)"
S5C_X = (f"≈ {S5_REAL_X}×", "AFTER INFLATION", SRC_CPI)          # ≈ 15× (lands on "fifteen")
assert S5C_COIN_CR == 4_780 and S5C_COINS == 15.4 and S5C_X[0] == "≈ 15×" and SRC_CPI == "COMPUTED · CPI, WORLD BANK"

# ---------------------------------------------------------------- 5D: where the rupees go, as GCMMF says it; answer B, part 2 (74-75)
S5D_HEAD = "WHERE THE RUPEES GO"                                  # not "where does the money go" (line 74)
S5D_BAR = "100 SQUARES = ₹100 PAID BY CONSUMERS"
S5D_80 = f"{S5_SHARE}%"                                          # 80% (lands on "eighty")
S5D_80_SUB = "TO FARMERS, GCMMF SAYS"
S5D_80_SRC = SRC_80
S5D_OWN = ("GCMMF'S OWN FIGURE", "NOT AN AUDIT")                  # two lines (line 75 says "its own figure, not an independent audit")
S5D_Q = [_frag("“Under the Amul cooperative structure,"), _frag("80% of the revenue generated from"),
         _frag("consumers is returned to its 3.6 million"), _frag("(36 lakh) milk producers.”")]
S5D_Q_HDR = "GCMMF · 11 NOV 2026 · VIA DESHGUJARAT"
S5D_ANS = ("B · PART 2 OF 2", "THE RUPEES: 80% TO FARMERS", "BY GCMMF'S OWN ACCOUNT")   # not "back to farmers" (line 74)
assert " ".join(s.strip("“”") for s in S5D_Q) == QUOTES["gcmmf_80pct_2026"][0] and QUOTES["gcmmf_80pct_2026"][2] == "11 Nov 2026"
assert S5D_80 == "80%" and FARMER_SHARE["11 Nov 2026, GCMMF statement"] == (80, 80)

# ---------------------------------------------------------------- 5E: about one litre in twenty of India's milk (76)
_PCT = round(gcmmf_share_of_india * 100)                         # 5 (%)
S5E_ONE_IN = 100 // _PCT                                          # 20
S5E_HEAD = "INDIA'S MILK"
S5E_YEAR = "2025-26 · " + SRC_BAHS
S5E_ALL = (f"{S4_NOW:g} MILLION TONNES", SRC_BAHS)
S5E_GCMMF = ("GCMMF: " + S5B_LITRES, SRC_FY26)
S5E_ONE = f"≈ 1 LITRE IN {S5E_ONE_IN}"                           # ≈ 1 LITRE IN 20 (lands on "one")
S5E_ONE_SUB = "OF ALL MILK MADE IN INDIA"                        # not "of India's milk" (line 76)
S5E_NOTE = (COMPUTED + " · APPROXIMATE", f"3.1 CRORE L × 365 × {KG_PER_L:g} KG ÷ {S4_NOW:g} MILLION TONNES")
S5E_DROP = f"EACH DROP = 1/{S5E_ONE_IN} OF THE TOTAL"
assert _PCT == 5 and S5E_ONE == "≈ 1 LITRE IN 20" and S5E_NOTE[1] == "3.1 CRORE L × 365 × 1.03 KG ÷ 253.81 MILLION TONNES"

# ---------------------------------------------------------------- 5F: hand-off (77)
S5F_C = LOOPS["C"]                                                # C · LIMITS · WHERE THE COPIES STRUGGLED · OPENED IN VI (still sealed)
S5F_NEXT = "NEXT: VI · WHY IT WORKED"                             # not "why did it work" (line 77)

# ---------------------------------------------------------------- U5's payoff: the computed share keeps its label
PAYOFF_OVERRIDE = {5: (PAYOFF[5][0], PAYOFF[5][1], f"≈ 1 LITRE IN {S5E_ONE_IN} OF INDIA'S MILK · {COMPUTED}")}
assert PAYOFF_OVERRIDE[5][2] == "≈ 1 LITRE IN 20 OF INDIA'S MILK · COMPUTED"
