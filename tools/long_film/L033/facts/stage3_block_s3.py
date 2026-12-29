# ======================================================================== THE STAGE-3 BLOCK (chapters IV-V, 29 Dec 2026)
# Every on-screen string of chapters 4 and 5, from the MODEL BLOCK, stage 1's FILM BLOCK and the stage-2 block, asserted.
# No new research. Rule 5 (show a phrase one way) shaped many wordings: see the comments. Quotes are checked against the
# research docstring with _in_doc(). CARE: the fall's explanations keep their owners (the memo = the CEO's published
# words; the study = the researchers' findings and argument; informants anonymous); Elop: role, date, memo words only;
# Microsoft's figures are Microsoft's, in US$, never converted; Chennai: plain, no amounts, no blame, no headcount.
import math as _math

# ---------------------------------------------------------------- IV, 4A: 2008, the most phones ever; the first Android phone
YEAR08_S = "2008"                                                        # lands on "two thousand eight"
UNITS08_N = UNITS_M[2008]                                                # 468 (lands on "four hundred")
UNITS08_LABEL_S = "MILLION PHONES SHIPPED"                               # (as 3D; never "more phones than ever")
UNITS08_MOST_S = "THE MOST IN ANY YEAR"
assert UNITS08_N == 468 and UNITS08_N == max(UNITS_SERIES.values()) and UNITS_2008_S == "468 MILLION"
PER_SEC08_S = PER_SEC_2008_S                                             # "≈ 15 EVERY SECOND" (lands on "fifteen")
PER_SEC08_NOTE_S = "COMPUTED · ÷ 366 DAYS ÷ 86,400 SECONDS"              # 2008 was a leap year
CONVEYOR_RATE = phones_per_sec_2008                                      # 14.8 phones a second: the belt runs at this rate
assert 14.5 < CONVEYOR_RATE < 15.0
CONVEYOR_S = "THE BELT RUNS AT THE 2008 RATE · GENERIC DRAWING"
UNITS08_SRC = SRC_20F08
G1_DATE_S = G1_S[0]                                                      # "22 OCT 2008" (lands on "October")
G1_QUOTE_S = "'THE FIRST PHONE POWERED BY ANDROID'"                      # T-Mobile's own headline (never "first Android phone")
assert _in_doc("the First Phone Powered by Android") and ANDROID_G1["on_sale_us"] == "22 Oct 2008"
G1_WHAT_S = "T-MOBILE G1 · IN US STORES"                                 # (never "on sale in the US": line 46)
G1_SRC = "T-MOBILE NEWSROOM · SEP 2008"
MONTHS_HEAD_S = "2007-2008, MONTH BY MONTH"
IPHONE_MARK_S = "IPHONE ANNOUNCED"                                       # 9 Jan 2007 (3F)
ANDROID_MARK_S = "ANDROID ARRIVES"                                       # (never "first Android phone": line 46)
assert IPHONE_ANNOUNCED.endswith("Jan 2007")
# ---------------------------------------------------------------- IV, 4B: the touch-screen myth, checked
MYTH_HEAD_S = "THE MYTH"
MYTH_L1_S, MYTH_L2_S = "'NOKIA IGNORED", "TOUCH SCREENS'"                # the claim being checked, on two lines of a plank
TOO_SIMPLE_S = "TOO SIMPLE"                                              # sprayed on "too simple"
T7710_NAME_S, T7710_DATE_S, T7710_WHAT_S = TOUCH_7710_S                  # "NOKIA 7710" · "ANNOUNCED 2 NOV 2004" · "TOUCH SCREEN + PEN"
T7710_SRC = "RCR WIRELESS · 2 NOV 2004"
assert _in_doc("with pen input includes a wide touch screen")
_m_7710 = (_d(IPHONE_ANNOUNCED).year - _d(NOKIA_7710_ANNOUNCED).year) * 12 + (_d(IPHONE_ANNOUNCED).month - _d(NOKIA_7710_ANNOUNCED).month)
MONTHS_7710_S = f"{_m_7710} MONTHS EARLIER"                              # 2 Nov 2004 -> 9 Jan 2007 (and 7 days)
assert _m_7710 == 26 and _d(IPHONE_ANNOUNCED).day > _d(NOKIA_7710_ANNOUNCED).day and MONTHS_7710_S == "26 MONTHS EARLIER"
T5800_NAME_S, T5800_DATE_S = TOUCH_5800_S[0], TOUCH_5800_S[1]           # "NOKIA 5800" · "OCT 2008" (lands on "October")
T5800_STUDY_S = "'FIRST TOUCH-PHONE' · THE STUDY"                        # Vuori & Huy's words
assert _in_doc("first touch-phone, 5800 (Oct.)") and NOKIA_5800 == "Oct 2008"
T5800_LATE_S = "≈ 1½ YEARS LATE"                                         # lands on "year and a half" (INSEAD's "one and a half
T5800_WHO_S = "THE RESEARCHERS · INSEAD 2015"                            #  years late": rule 5 -> not quoted word for word)
assert _in_doc('"one and a half years late"')
SHAPES4_S = "GENERIC DRAWINGS, NOT THE REAL PHONES"
TL_YEARS = (2004, 2005, 2006, 2007, 2008, 2009)                          # the small timeline under the myth
TL_IPHONE_S = "IPHONE"                                                   # 9 Jan 2007
# ---------------------------------------------------------------- IV, 4C: Symbian, 52% -> 38% of smartphones sold (Gartner)
SYM_NAME_S = "SYMBIAN"
SYM_SUB_S = "SOFTWARE ON NOKIA'S SMARTPHONES"                            # (never "its smartphone software")
SYM_HEAD_S = "SHARE OF ALL SMARTPHONES SOLD"                             # (line 50: "of the smartphones sold")
SYM_PTS = [(y, SYMBIAN_SHARE[y]) for y in (2008, 2009, 2010)]            # 52.4, 46.9, 37.6 (Gartner, smartphones sold)
SYM_VALS_S = {y: f"{v:.0f}%" for y, v in SYM_PTS}
assert SYM_VALS_S == {2008: "52%", 2009: "47%", 2010: "38%"} and (SYM_VALS_S[2008], SYM_VALS_S[2010]) == SYMBIAN_S
SYM_DROP_S = f"≈ {symbian_drop_2008_2010:.0f} POINTS LOWER · COMPUTED"   # 14.8 points in two years
assert SYM_DROP_S == "≈ 15 POINTS LOWER · COMPUTED"
SYM_SRC = "GARTNER · VIA TECHCRUNCH (23 FEB 2010) AND COMPUTERWORLD (9 FEB 2011)"
SYM_GAUGE_S = "EACH POST: 0 TO 100% OF SMARTPHONES SOLD"
# ---------------------------------------------------------------- IV, 4D: the memo (Feb 2011), exact words as Engadget printed them
MEMO_DATE_S = "FEB 2011"                                                 # lands on "February" (the memo; published 8 Feb 2011)
MEMO_HEAD_S = "NOKIA · CEO'S MEMO TO STAFF"                              # (never "wrote to staff": line 51)
MEMO_FOOT_S = "RECREATION · ONLY THE MEMO'S OWN WORDS"
MEMO_SRC_S = SRC_ENG                                                     # "MEMO TEXT AS PUBLISHED BY ENGADGET · 8 FEB 2011"
MEMO_LABEL_S = "RECREATION · " + MEMO_SRC_S
assert MEMO_LABEL_S == "RECREATION · MEMO TEXT AS PUBLISHED BY ENGADGET · 8 FEB 2011" and MEMO_PUBLISHED == "8 Feb 2011"
assert not MEMO["ecosystems"].endswith(".")                              # the sentence goes on in the memo: shown with "..."
MEMO_ECO_LINES = ("The battle of devices has now become a", "war of ecosystems ...")
assert " ".join(MEMO_ECO_LINES) == MEMO["ecosystems"] + " ..."
MEMO_FELL_LINES = ("We fell behind, we missed big trends,", "and we lost time.")
assert " ".join(MEMO_FELL_LINES) == MEMO["fell_behind"]
ELOP_NAME_S = "STEPHEN ELOP"
ELOP_ROLE_S = "NOKIA CEO FROM 21 SEP 2010"                               # [NOK-20F10]: role and date only
assert _in_doc("Stephen Elop \"as from September 21, 2010\"")
P03_LABEL_S = ("PHOTO: 2015, AS A MICROSOFT EXECUTIVE", "PESTOVERDE (MAURIZIO PESCE) · CC BY 2.0")
ELOP_SRC = "NOKIA ANNUAL REPORT (20-F) 2010"
# ---------------------------------------------------------------- IV, 4E: the study (Vuori & Huy, ASQ 2016) and OPEN QUESTION A
STUDY_PAGE_HEAD_S = "VUORI & HUY · 2016"
STUDY_PAGE_HEAD2_S = "ADMINISTRATIVE SCIENCE QUARTERLY"
STUDY_PAGE_FOOT_S = "RECREATION · 76 INTERVIEWS · ANONYMOUS"
assert STUDY_N == 76 and "76 interviews" in __doc__ and _in_doc("Administrative Science Quarterly 61(1): 9-51, 2016")
STUDY_TITLE_S = "\u2026 How Nokia Lost the Smartphone Battle"           # the subtitle (as 1B shows it)
assert _in_doc("Process: How Nokia Lost the Smartphone Battle")
Q_KEYS_PAGE = Q_VH_KEYBOARDS.replace("goddamn ", "... ")                 # exact; "goddamn" cut with "..." (CARE)
assert Q_KEYS_PAGE == ("[We sold] the classic smartphones with old-fashioned keyboards in such ... huge numbers that some "
                       "people questioned why we should even make touch-screen phones")
Q_KEYS_WHO_S = "ONE MANAGER · ANONYMOUS"
FIND_HEAD_S = "THE RESEARCHERS' FINDINGS"
FIND_SRC_S = "VUORI & HUY, ASQ 2016 · HUY & VUORI, INSEAD 2015"
FIND_S = (("SHARED FEAR", "THE STUDY'S WORDS"),
          ("QUARTERLY TARGETS", "FEAR OF MISSING THEM"),                 # (never "missing quarterly targets": line 55)
          ("SHORT-TERM FOCUS", "'TEMPORAL MYOPIA' · THE STUDY"),          # (never "short-term products": line 56)
          ("BAD NEWS STAYED DOWN", ""))                                   # (never "did not travel up": line 56)
assert _in_doc("shared fear") and _in_doc('"temporal myopia"') and _in_doc("not meeting their quarterly targets")
assert _in_doc("afraid to publicly acknowledge the inferiority of Symbian")
LOOP_A_ANS_S = ("OPEN QUESTION A · ANSWERED", "IF THEY SAW IT COMING, WHY COULDN'T THEY STOP IT?")
assert LOOP_A_ANS_S[1] == LOOP_A_S[1]
ARGUE_HEAD_S = "THE RESEARCHERS' ARGUMENT:"
ARGUE_S = ("NOT BLINDNESS", "NOT COMPLACENCY", "NOT INFERIOR TECHNOLOGY")   # (line 58 says "not weaker technology")
assert _in_doc("that its leaders didn't see the disruptive") and _in_doc("that the company was complacent")
assert _in_doc("that Nokia was technically inferior to Apple")
ARGUE_QUOTE_S = "'" + Q_INSEAD_NONE.upper() + "' · HUY & VUORI, INSEAD 2015"
assert Q_INSEAD_NONE == "We argue that it was none of the above."
# ---------------------------------------------------------------- IV, 4F: 2011-2012 in six panels
WP_DATE_S = MS_PARTNERSHIP.upper()                                       # "11 FEB 2011" (lands on "February")
WP_S = "WINDOWS PHONE"
WP_SUB_S = "MICROSOFT'S SOFTWARE"                                        # (never "Microsoft's Windows Phone")
WP_QUOTE_S = "'ITS PRINCIPAL SMARTPHONE STRATEGY'"
assert WP_DATE_S == "11 FEB 2011" and _in_doc("Nokia would adopt Windows Phone as its principal smartphone strategy")
WP_SRC = "NOKIA RELEASE · 11 FEB 2011"                                  # (Form 6-K)
JOBS_HEAD_S = "JOB CUTS ANNOUNCED"
JOBS_A_N, JOBS_B_N = JOB_CUTS_NOKIA["Apr 2011"] // 1000, JOB_CUTS_NOKIA["Jun 2012"] // 1000      # 4 and 10 figures
JOBS_A_S, JOBS_B_S = JOBS_S[0].split(" · "), JOBS_S[1].split(" · ")      # ("≈ 4,000", "APR 2011"), ("UP TO 10,000", "JUN 2012")
assert (JOBS_A_N, JOBS_B_N) == (4, 10) and JOBS_A_S == ["≈ 4,000", "APR 2011"] and JOBS_B_S == ["UP TO 10,000", "JUN 2012"]
JOBS_UNIT_S = "ONE FIGURE = 1,000 JOBS"
JOBS_SRC = SRC_20F12
ALLPH_HEAD_S = "PHONES SOLD · NOKIA'S PART"                              # (never "share of all phones": line 61)
LIT_2008 = SHARE_NOKIA_EST[2008] / 10                                    # 3.9 of ten phones lit (as 1A / 2C / 3C)
LIT_2012 = SHARE_NOKIA_EST[2012] / 10                                    # 2.1
assert (LIT_2008, LIT_2012) == (3.9, 2.1)
ALLPH_2008_S = f"2008: {SHARE_NOKIA_EST[2008]}%"                         # "2008: 39%" (laid out lit: the start point)
ALLPH_2012_S = SHARE_2012_S                                              # "21%" (lands on "twenty-one")
ALLPH_2012_YEAR_S = "2012"
ALLPH_SRC_S = ("2008: NOKIA'S OWN ESTIMATE", "2012: STRATEGY ANALYTICS, IN NOKIA'S 20-F")
assert _in_doc("According to Strategy Analytics, Nokia's mobile device volume market share was 21% in 2012")
SMART_HEAD_S = "SMARTPHONES SHIPPED"                                     # Nokia's (line 62: "smartphone shipments")
SMART_2010_S = f"2010 · {SMART_DEVICES_M[2010]:g} MILLION"
SMART_2012_S = f"2012 · {SMART_DEVICES_M[2012]:g} MILLION"
SMART_FALL_PCT_S = f"−{smart_fall_2010_2012:.0%}"                        # "−66%" (lands on "two-thirds")
assert SMART_FALL_PCT_S == "−66%" and SMART_FALL_S == "103.6M TO 35.1M"
SMART_NOTE_S = COMPUTED + " · 2010 TO 2012"
SMART_SRC = "NOKIA 20-F 2011, 2012"
DSL_HEAD_S = "PHONE UNIT · OPERATING PROFIT"                             # (never "the phone business": line 63)
DSL_YEARS = (2007, 2008, 2010, 2011, 2012)                               # the research has no 2009 figure for the unit
DSL_LOGS = {y: DS[y]["op"] / LOG_EUR_M for y in DSL_YEARS}               # 75.84, 58.16, 35.4, 8.84, -11 (ONE LOG = €100M)
assert DSL_LOGS[2012] == -11 and abs(DSL_LOGS[2007] - LOGS_PROFIT) < 1e-9 and 2009 not in DS
DSL_2007_S = eur_bs(DS[2007]["op"])                                      # "€7.58B"
DSL_2012_S = "−" + eur_bs(-DS[2012]["op"], 1)                            # "−€1.1B" (lands on "one point one")
assert DSL_2012_S == "−€1.1B" and DS_LOSS_2012_S.startswith("−€1.1")
DSL_NOTE_S = UNIT_LOG + " · NO 2009 FIGURE IN THIS SOURCE"
DSL_SRC = "DEVICES & SERVICES · 20-F 2008, 2012 · " + NOMINAL
PRICE_HEAD_S = "SHARE PRICE · HELSINKI"                                  # (never "Nokia's share price": line 64)
PRICE_HI, PRICE_LO = PRICE["2007 high (Q4)"], PRICE["2012 low (Q3)"]
PRICE_HI_S, PRICE_LO_S = PRICE_PTS_S                                     # "€28.60 · Q4 2007 HIGH", "€1.33 · Q3 2012 LOW"
PRICE_FALL4_S = PRICE_FALL_S                                             # "−95%" (lands on "ninety-five")
PRICE_NOTE_S = "PAST PRICES · NOT A FORECAST"
PRICE_SRC = "NOKIA 20-F 2008, 2012"
assert PRICE_HI_S == "€28.60 · Q4 2007 HIGH" and PRICE_LO_S == "€1.33 · Q3 2012 LOW"
# ---------------------------------------------------------------- V, 5A: Siemens' half of the networks joint venture (Aug 2013)
NSN_DATE_S = "AUG 2013"                                                  # lands on "August" (closed 7 Aug 2013)
NSN_HEAD_S = "NOKIA SIEMENS NETWORKS"                                    # the joint business (split from "Siemens' half")
NSN_HALF_S = ("NOKIA · 50%", "SIEMENS · 50%")
assert _in_doc("Siemens' 50%")
NSN_BOUGHT_S = "BOUGHT"
NSN_PRICE_S = NSN_S[0]                                                   # "€1.7 BILLION" (lands on "one point seven")
NSN_FOR_S = "FOR SIEMENS' 50% · " + NSN_S[2]                             # "... · CLOSED 7 AUG 2013"
NSN_NOW_S = "NETWORKS · 100% NOKIA"
NSN_KEPT_S = "KEPT"
NSN_KEPT_SUB_S = "SEE CHAPTER VI"
NSN_SRC = SRC_20F14 + " · ANNOUNCED 1 JUL 2013"
assert NSN_BUYOUT["announced"] == "1 Jul 2013" and NSN_PRICE_S == "€1.7 BILLION"
# ---------------------------------------------------------------- V, 5B: Microsoft (3 Sep 2013): the price, the same logs as 1A
DEAL_DATE_S = DEAL["announced"].upper()                                  # "3 SEP 2013" (lands on "September")
DEAL_WHAT_S = "MICROSOFT AGREES TO BUY"                                  # (never "sell its phone business to Microsoft")
DEAL_SUB_S = "THE PHONE BUSINESS + A PATENT LICENCE"
DEAL_BUS_S = eur_bs(DEAL["business"]) + " · BUSINESS"                    # "€3.79B · BUSINESS"
DEAL_LIC_S = eur_bs(DEAL["licence"]) + " · PATENT LICENCE"               # "€1.65B · PATENT LICENCE"
DEAL_LIC_YRS_S = "10 YEARS"                                              # (never "ten-year patent licence": line 68)
DEAL_TOTAL_S = "= " + eur_b(DEAL["total"])                               # "= €5.44 BILLION"
assert DEAL_TOTAL_S == "= €5.44 BILLION" and _in_doc("EUR 1.65 billion to license Nokia's patents")
DEAL_UNIT_S = UNIT_LOG + " · THE SAME LOGS AS CHAPTER I"
STAFF_N = DEAL["staff_to_ms"] // 1000                                    # 32 figures (ONE FIGURE = 1,000 PEOPLE)
STAFF_FIG_S = STAFF_TO_MS_S                                              # "≈ 32,000 PEOPLE" (lands on "thirty-two")
STAFF_SUB_S = "EXPECTED TO TRANSFER"                                     # Microsoft's word (never "expected to move")
STAFF_UNIT_S = "ONE FIGURE = 1,000 PEOPLE"
assert STAFF_N == 32 and STAFF_FIG_S == "≈ 32,000 PEOPLE" and _in_doc("approximately 32,000 people are expected to transfer")
DEAL_SRC = SRC_MS13
# ---------------------------------------------------------------- V, 5C: the phones sold, networks and patents kept (line 70)
SOLD5_HEAD_S, KEPT5_HEAD_S = "SOLD", "KEPT"
SOLD5_PLANK_S = "THE PHONES"
SOLD5_SUB_S = "TO MICROSOFT · NOT THE COMPANY"
KEPT5_PLANKS_S = ("NETWORKS", "PATENTS")
P04_LABEL_S = ("A NOKIA LUMIA ON A MICROSOFT DESK", "PHOTO: MATTY RING · CC BY 2.0")
SPLIT_SRC = SRC_20F14 + " · " + SRC_MS13
# ---------------------------------------------------------------- V, 5D: Chennai (plain and factual; no amounts, no blame)
CHN_HEAD_S = "CHENNAI PLANT · SRIPERUMBUDUR"
CHN_CLOSED_S = CLOSED_S                                                  # "CLOSED 25 APR 2014" (lands on "April")
CHN_CLOSED_WHAT_S = "MICROSOFT DEAL"
CHN_OUT_S = "CHENNAI · NOT IN THE DEAL"                                  # lit on "Chennai"
assert DEAL["closed"] == "25 Apr 2014" and _in_doc("Nokia's manufacturing facilities in Chennai in India")
CHN_STOP_S = "PHONE PRODUCTION SUSPENDED"                                # (never "suspended phone production": line 72)
CHN_STOP_DATE_S = "FROM 1 NOV 2014"                                      # lands on "first of November"
assert CHENNAI_STOP_S == CHN_STOP_S + " " + CHN_STOP_DATE_S and CHENNAI["suspended"] == "1 Nov 2014"
CHN_ORDERS_S = "MICROSOFT'S ORDERS HAD ENDED"                            # (never "ended its orders")
CHN_TAX_S = "TAX DISPUTE"
CHN_FROZEN_S = "ASSETS FROZEN"
assert _in_doc('Assets "frozen') and _in_doc("in a dispute over taxes")
CHN_JOBS_S = "THOUSANDS OF JOBS"                                         # no number: 6,600 vs 7,000 (two counts)
assert CHENNAI["staff_2013_14"] == (6_600, 7_000)
CHN_START_S = "2 JAN 2006 · PRODUCTION STARTS"                           # 3B's date, recalled
CHN_RECAP_S = "25 MILLION+ HANDSETS BY AUG 2007 · CHAPTER III"
CHN_SRC_A = "NOKIA RELEASE · 25 APR 2014"
CHN_SRC_B = "AFP · THE REGISTER · PCWORLD · 7 OCT 2014"
# ---------------------------------------------------------------- V, 5E: Microsoft's own figures (US$, as Microsoft reported them)
MSF_HEAD_S = "MICROSOFT'S FIGURES · US$, AS IT REPORTED THEM"
MSF_2014_DATE_S = "17 JUL 2014"
MSF_2014_S = f"≈ {MS['cuts_2014_nokia']:,} JOBS"                         # "≈ 12,500 JOBS" (lands on "twelve thousand")
MSF_2014_SUB_S = ("TIED TO NOKIA DEVICES & SERVICES", f"OF UP TO {MS['cuts_2014']:,} CUTS")
assert MSF_2014_S == "≈ 12,500 JOBS" and MS_CUTS_S[0].startswith(MSF_2014_S) and _in_doc("about 12,500 professional and factory positions")
MSF_2015_DATE_S = "8 JUL 2015"
MSF_2015_S = MS_IMPAIR_S                                                 # "$7.6 BILLION" (lands on "seven point six")
MSF_2015_WHAT_S = "IMPAIRMENT ('WRITE-DOWN')"
MSF_2015_JOBS_S = f"UP TO {MS['cuts_2015']:,} MORE JOBS"                 # lands on "seven thousand eight hundred"
MSF_2015_JOBS_SUB_S = "'PRIMARILY' PHONES · NOT CONVERTED TO €"
assert MSF_2015_JOBS_S == "UP TO 7,800 MORE JOBS" and _in_doc("reduction of up to 7,800 positions, primarily in the phone")
MSF_SRC_S = ("MICROSOFT RELEASE (8-K) · 17 JUL 2014", "MICROSOFT RELEASE (8-K) · 8 JUL 2015")
MSF_UNIT_S = "ONE FIGURE = 1,000 JOBS"
MSF_N = (MS["cuts_2014_nokia"] / 1000, MS["cuts_2015"] / 1000)           # 12.5 and 7.8 figures (the last cut to its part)
assert MSF_N == (12.5, 7.8)
# ---------------------------------------------------------------- V, 5F: what remained (laid out pale: chapter VI lights it)
LEFT_HEAD_S = "LEFT AFTER THE SALE"                                      # (never "what was left": line 76)
LEFT_PLANKS_S = ("NOKIA NETWORKS", "HERE", "NOKIA TECHNOLOGIES")          # the 20-F 2014's three businesses
assert _in_doc("Nokia emerged with three businesses - Nokia Networks, HERE and Nokia Technologies")
LEFT_GONE_S = "THE PHONES · SOLD"
LEFT_SRC = SRC_20F14 + " · 'THREE BUSINESSES'"
assert _in_doc("three businesses")
