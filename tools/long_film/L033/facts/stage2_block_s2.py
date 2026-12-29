# ======================================================================== THE STAGE-2 BLOCK (chapters II-III, 29 Dec 2026)
# Every on-screen string of chapters 2 and 3, from the MODEL BLOCK and stage 1's FILM BLOCK, asserted. No new research.
# Rule 5 (show a phrase one way) shaped several wordings: see the comments. Quoted phrases are asserted against the
# research docstring (copied verbatim into this file's docstring).
_DOC1 = " ".join(__doc__.split())


def _in_doc(phrase):
    return " ".join(phrase.split()) in _DOC1


# ---------------------------------------------------------------- II, 2A: the decision and the new chief executive
EARLY_S = "EARLY 1990s"                                                  # "In the early 1990s, Nokia made a strategic ..."
assert _in_doc("In the early 1990s, Nokia made a strategic decision to focus on telecommunications as its core business")
CORE_PLANK_S = "TELECOMS"
CORE_S = "THE CORE BUSINESS"                                             # (line 22 says "its core business")
DECISION_SRC = SRC_20F14 + " · 'A STRATEGIC DECISION'"
assert _in_doc("a strategic decision")
OLLILA_NAME_S = OLLILA_S[0]                                              # "JORMA OLLILA" (a plain name plank)
OLLILA_BEFORE_S = "PRESIDENT, NOKIA MOBILE PHONES · 1990-92"             # [NOK-20F01] (never the voice's "mobile phone unit")
assert _in_doc("President of Nokia Mobile Phones 1990-1992")
OLLILA_CEO_S = f"CEO FROM {OLLILA_CEO[0]}"                               # lands on "nineteen ninety-two"
assert OLLILA_CEO_S == "CEO FROM 1992" and OLLILA_CEO_S in OLLILA_S[1]
OLLILA_SRC = SRC_20F01
# ---------------------------------------------------------------- II, 2B: the sell-off (1E's planks return, nine of them)
SOLD_ROWS = (("PAPER", "PERSONAL COMPUTERS", "RUBBER"), ("CHEMICALS", "POWER PLANT", "FOOTWEAR"),
             ("CABLE", "ALUMINIUM", "TELEVISION"))                       # rows on the raft (RUBBER, FOOTWEAR leave last)
assert sorted(sum(SOLD_ROWS, ())) == sorted(SOLD_S) and len(SOLD_S) == 9
SOLD_SPRAY_S = "SOLD"
KEPT_SPRAY_S = "KEPT"
SOLD_HEAD_S = "THE SELL-OFF"
SOLD_YEARS_S2 = (DIVESTED_1989_1996 and "DIVESTED 1989-1996")             # lands on "nineteen ninety-six"
assert SOLD_YEARS_S2 == SOLD_YEARS_S and _in_doc("were divested between 1989 and 1996")
SOLD_SRC = SRC_20F14 + " · NINE BUSINESSES"
# ---------------------------------------------------------------- II, 2C: 19% (1997), world leader (1998)
SHARE97_YEAR_S = "1997"
SHARE97_S = SHARE_1997_S                                                 # "19%"
SHARE_LABEL_S = "OF ALL MOBILE PHONES SOLD"                              # (line 27: "of the world's mobile phones")
SHARE_SRC_01 = NOKIA_EST + " · " + SRC_20F01
assert _in_doc("from the level of 19% in 1997") and SHARE_NOKIA_EST[1997] == 19
LIT_1997 = SHARE_NOKIA_EST[1997] / 10                                    # 1.9 of ten phones lit (the last one 90 %)
NO1_YEAR_S = f"{WORLD_NO1_FROM}"                                         # "1998"
NO1_SPRAY_S = "NO. 1"
NO1_LABEL_S = "WORLD LEADER · MOBILE PHONES"                             # (never "world leader in mobile phones": line 28)
NO1_QUOTE_S = "'A POSITION NOKIA HAS HELD SINCE 1998'"
NO1_SRC = SRC_20F08
assert _in_doc("a position Nokia has held since 1998") and _in_doc("By 1998, Nokia was the world leader in mobile phones")
# ---------------------------------------------------------------- II, 2D: ≈ 32% (2000) and net sales on one scale
SHARE00_YEAR_S = "2000"
SHARE00_S = SHARE_2000_S                                                 # "≈ 32%"
assert _in_doc("around 32% in 2000") and SHARE_NOKIA_EST[2000] == 32
LIT_2000 = SHARE_NOKIA_EST[2000] / 10                                    # 3.2 of ten phones lit
SHARE_RECAP_S = f"{SHARE97_YEAR_S}: {SHARE97_S}"                         # the row lit to 1.9 on arrival (said in line 27)
SALES_LOG_EUR_M = 1_000                                                  # ONE LOG = €1 BILLION (this station only)
UNIT_LOG_B = "ONE LOG = €1 BILLION"
LOGS_SALES_1997 = NET_SALES[1997] / SALES_LOG_EUR_M                      # 8.849 logs
LOGS_SALES_2000 = NET_SALES[2000] / SALES_LOG_EUR_M                      # 30.376 logs
assert abs(LOGS_SALES_1997 - 8.849) < 1e-9 and abs(LOGS_SALES_2000 - 30.376) < 1e-9
SALES_HEAD_S = "NET SALES · NOKIA GROUP"
SALES_1997_SS, SALES_2000_SS = eur_bs(NET_SALES[1997], 1), eur_bs(NET_SALES[2000], 1)   # "€8.8B" / "€30.4B"
assert SALES_1997_SS == "€8.8B" and SALES_2000_SS == "€30.4B"
sales_mult_1997_2000 = NET_SALES[2000] / NET_SALES[1997]                 # 3.43
SALES_MULT_S = "MORE THAN 3×"                                            # lands on "tripled"
assert 3.0 < sales_mult_1997_2000 < 3.5
SALES_NOTE_S = UNIT_LOG_B + " · " + COMPUTED + " · " + NOMINAL
SALES_SRC = SRC_20F01
# ---------------------------------------------------------------- II, 2E: Finland: 100 log ends = the whole economy
FIN_HEAD_S = "FINLAND"
FIN_LABEL_S = "NOKIA'S PART OF GDP"                                      # (line 30: "Nokia's share of the whole economy")
FIN_1995_S = f"1995: {FIN_GDP_S[0]}"                                     # "1995: 1%"
FIN_2000_S = f"≈ {FIN_GDP_S[1]}"                                         # "≈ 4%" (lands on "four"; ETLA: "as much as 4 percent")
FIN_2000_YEAR_S = "2000"
assert FIN_2000_S == "≈ 4%" and FIN_1995_S == "1995: 1%"
assert _in_doc("In 1995, Nokia's share of the Finnish GDP was only 1 percent, but five years later, in 2000, the share had "
               "quadrupled to as much as 4 percent")
FIN_ENDS = 100                                                           # 100 log ends = all of Finland's GDP
FIN_LIT_1995, FIN_LIT_2000 = round(FINLAND["gdp_share_1995"] * FIN_ENDS), round(FINLAND["gdp_share_2000"] * FIN_ENDS)
assert (FIN_LIT_1995, FIN_LIT_2000) == (1, 4)
FIN_UNIT_S = "100 LOG ENDS = FINLAND'S WHOLE GDP · ONE = 1%"
SRC_ETLA10 = "ETLA (FINNISH ECONOMIC RESEARCH) · 2010"
# ---------------------------------------------------------------- II, 2F: the past paid for the future (a plant for line 87)
PAST_S, FUTURE_S = "THE PAST", "THE FUTURE"
PAST_SUB_S = "9 BUSINESSES · 1989-1996"
assert len(SOLD_S) == 9
FUTURE_SUB_S = "TELECOMS"
TALLY_S = "TIMES IT SOLD ITS PAST"                                       # a tally of two: one cut now, one outline (VI, line 87)
# ---------------------------------------------------------------- III, 3A: the simple phone, India, Guinness, The Penny
N1100_YEAR_S = f"{N1100['launched']}"                                    # "2003" (lands on "two thousand three")
N1100_NAME_S = N1100_S[0]                                                # "NOKIA 1100" (on screen only, never in the voice)
N1100_SUB_S = "A SIMPLE PHONE · A TORCH BUILT IN"                        # hmm-free: rule 5 checked (line 32: "with a torch built in")
KW_HEAD_S = SRC_KW                                                       # "KNOWLEDGE@WHARTON · 23 AUG 2007"
KW_TITLE_S = "How Did Nokia Succeed in the Indian Mobile Market \u2026"   # the article's title as the research gives it
assert _in_doc("How Did Nokia Succeed in the Indian Mobile Market")
KW_FOOT_S = "RECREATION · ONLY THE PUBLISHED WORDS"
assert KW_FOOT_S == RECREATION
GWR_TAG_S = "THE GUINNESS RECORD"                                        # (never the voice's 3 words "Guinness World Records")
GWR_T1_S, GWR_T2_S = "BIGGEST-SELLING", "MOBILE PHONE"                   # the record's title, on two lines
assert _in_doc('"Biggest-selling mobile phone"')
GWR_MORE_S = "MORE THAN"
GWR_UNITS_S = "MILLION UNITS SHIPPED"
assert _in_doc("has shipped more than 250 million units") and N1100["units_m"] == 250
GWR_SRC_S = "GUINNESS'S OWN FIGURE · READ 29 DEC 2026"
PENNY_SUB_S = "WHAT ITS DEVELOPERS CALLED IT"
assert _in_doc("known by its developers simply as 'The Penny'") and PENNY_S == "'THE PENNY'"
# ---------------------------------------------------------------- III, 3B: Sriperumbudur, from 2 Jan 2006, built in 23 weeks
CHENNAI_KICK_S = "PRODUCTION FROM"
CHENNAI_DATE_S = CHENNAI["production_start"].upper()                     # "2 JAN 2006"
assert CHENNAI_DATE_S == "2 JAN 2006" and _in_doc('production "on January 2, 2006"')
CHENNAI_PLACE_S = ("SRIPERUMBUDUR", "NEAR CHENNAI · INDIA")
CHENNAI_NTH_S = f"NOKIA'S {CHENNAI['nth_factory']}TH FACTORY WORLDWIDE"   # PTI: "the 10th globally"
assert _in_doc('"the 10th globally"') and CHENNAI["nth_factory"] == 10
WEEKS = CHENNAI["build_weeks"]                                           # 23 week blocks
WEEKS_PRE_S, WEEKS_POST_S = "BUILT IN", "WEEKS"
WEEKS_QUOTE_S = "'A RECORD PERIOD OF 23 WEEKS'"
assert _in_doc("completed in a record period of 23 weeks") and WEEKS == 23
WEEKS_UNIT_S = "ONE BLOCK = ONE WEEK OF BUILDING"
CHENNAI_SRC = SRC_PTI06
# ---------------------------------------------------------------- III, 3C: India 58% (Aug 2007); the plant's 25 million handsets
INDIA_HEAD_S = "INDIA · 2007"
INDIA_LABEL_S = "SHARE OF INDIA'S PHONE MARKET"                          # (line 38: "India's mobile phone market")
assert _in_doc("commands a 58% market share for mobile phones")
LIT_INDIA = INDIA_2007["nokia_share"] * 10                               # 5.8 of ten phones lit
INDIA_SRC = "KNOWLEDGE@WHARTON · AUG 2007"
PLANT_HEAD_S = "THE CHENNAI PLANT"
PLANT_N = INDIA_2007["chennai_units_m"]                                  # 25 crates (ONE CRATE = 1 MILLION HANDSETS)
PLANT_FIG_S = f"{PLANT_N} MILLION+"
PLANT_LABEL_S = "HANDSETS MADE · BY AUG 2007"
PLANT_UNIT_S = "ONE CRATE = 1 MILLION HANDSETS"
assert _in_doc('"has crossed 25 million handsets"') and PLANT_N == 25 and PLANT_FIG_S in CHENNAI_UNITS_S
# ---------------------------------------------------------------- III, 3D: 2007 worldwide
UNITS07_YEAR_S = "2007 · WORLDWIDE"
UNITS07_N = UNITS_M[2007]                                                # 437
UNITS07_LABEL_S = "MILLION PHONES SHIPPED"
PER_DAY07_FIG_S = f"≈ {phones_per_day_2007 / M:.1f} MILLION"             # "≈ 1.2 MILLION" (lands on "one point two")
PER_DAY07_LABEL_S = "PHONES PER DAY · COMPUTED (÷ 365)"                  # (never "million a day": line 40)
assert PER_DAY07_FIG_S == "≈ 1.2 MILLION" and PER_DAY_2007_S.startswith(PER_DAY07_FIG_S)
UNITS07_SRC = SRC_20F07
SMART07_FIG_S = f"≈ {SMART_SHARE_NOKIA_EST_2007}%"                       # "≈ 50%" (lands on "half")
SMART07_LABEL_S = "OF SMARTPHONES · 2007"                                # SMARTPHONES only (never "one in two phones")
SMART07_SRC = NOKIA_EST + " · " + SRC_20F07
assert SMART07_FIG_S + " " + SMART07_LABEL_S.split(" · ")[0] == SMART_2007_S
LIT_SMART = SMART_SHARE_NOKIA_EST_2007 / 10                              # 5 of ten smartphones lit
SHARE_LINE_PTS = [(y, SHARE_NOKIA_EST[y]) for y in (1997, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007)]
SHARE_LINE_GAP = (1997, 2000)                                            # no estimate for 1998-99 in the research: dashed
SHARE_PEAK = ("Q4 2007", SHARE_Q4_2007)                                  # 40 %: "four in ten" (the chapter's title)
SHARE_LINE_HEAD_S = "SHARE OF ALL PHONES · NOKIA'S ESTIMATES"
SHARE_PEAK_S = f"{SHARE_Q4_2007}% · Q4 2007"                             # "40% · Q4 2007"
SHARE_LINE_SRC = "20-Fs 2001-07 · " + SRC_6K_Q407
assert SHARE_Q4_2007 == 40 and max(v for _, v in SHARE_LINE_PTS) < SHARE_Q4_2007
# ---------------------------------------------------------------- III, 3E: one euro in five; ≈ €102 billion (end 2007)
LOGS_DS_SALES = DS[2007]["sales"] / LOG_EUR_M                            # 377.05 logs (ONE LOG = €100 MILLION, as 1A)
DS_ROWS = [LOGS_PROFIT] * 4 + [LOGS_DS_SALES - 4 * LOGS_PROFIT]          # five rows the length of the profit boom
assert abs(sum(DS_ROWS) - LOGS_DS_SALES) < 1e-9 and 73 < DS_ROWS[-1] < LOGS_PROFIT
assert 4.9 < LOGS_DS_SALES / LOGS_PROFIT < 5.0                           # "about one euro in every five"
DS07_HEAD_S = "2007 · THE PHONE UNIT"
DS07_PROFIT_S = eur_bs(DS[2007]["op"]) + " PROFIT"                       # "€7.58B PROFIT"
DS07_SALES_S = eur_bs(DS[2007]["sales"], 1)                              # "€37.7B" (lands on "thirty-seven point seven")
DS07_SALES_LABEL_S = "OF SALES"
assert DS07_PROFIT_S == "€7.58B PROFIT" and DS07_SALES_S == "€37.7B"
ONE_IN_FIVE_S = "≈ 1 EURO IN 5"
ONE_IN_FIVE_NOTE_S = f"{DS[2007]['margin'] * 100:.1f}% · " + COMPUTED
assert ONE_IN_FIVE_NOTE_S.startswith("20.1%")
DS07_SRC = "DEVICES & SERVICES · " + SRC_20F08
MV07_HEAD_S = "MARKET VALUE · END 2007"
MV07_S = MV_2007_S                                                       # "≈ €102 BILLION" (the voice: "about a hundred")
MV07_SUB_S = "ALL SHARES × THE PRICE, 28 DEC 2007"
assert PRICE["28 Dec 2007 close"] == 26.52
# ---------------------------------------------------------------- III, 3F: 9 Jan 2007
IPHONE_DATE_S, IPHONE_PLACE_S, IPHONE_WHAT_S = IPHONE_S                  # three strings (never "San Francisco, Apple")
P02_LABEL_S = ("STEVE JOBS TALKS ABOUT THE IPHONE", "PHOTO: TOM COATES · CC BY 2.0")
SHAPES_S = ("KEYPAD", "TOUCH SCREEN", "GENERIC DRAWINGS · NO REAL MODEL")
IPHONE_SRC = "APPLE PRESS RELEASE · 9 JAN 2007"
assert IPHONE_ANNOUNCED == "9 Jan 2007"
