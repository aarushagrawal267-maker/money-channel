# ======================================================================== THE FILM BLOCK (stage 1, 29 Dec 2026)
# Every on-screen and spoken figure, computed from the MODEL BLOCK and asserted. Later stages add blocks BELOW this one.
# (cond = Fira Sans Condensed SemiBold: has € ≈ · × → − –; sten = Big Shoulders Stencil; fig = Fira Sans Extra Cond.)
import datetime as _dt


# ---------------------------------------------------------------- 1. formatters
def eur_b(v_m, d=2):
    """EUR million -> '€7.58 BILLION'"""
    return f"€{v_m / 1000:,.{d}f} BILLION"


def eur_bs(v_m, d=2):
    """EUR million -> '€7.58B' (short)"""
    return f"€{v_m / 1000:,.{d}f}B"


def eur_m(v_m):
    """EUR million -> '€1,534 MILLION'"""
    return f"€{v_m:,.0f} MILLION"


def usd_b(v, d=1):
    """US$ (units) -> '$7.6 BILLION'"""
    return f"${v / B:,.{d}f} BILLION"


def num(n):
    return f"{n:,.0f}"


def _d(s):
    """'9 Jan 2007' -> date"""
    return _dt.datetime.strptime(s, "%d %b %Y").date()


assert eur_b(DS[2007]["op"]) == "€7.58 BILLION" and eur_b(DEAL["total"]) == "€5.44 BILLION"
assert eur_b(DEAL["business"]) == "€3.79 BILLION" and eur_b(DEAL["licence"]) == "€1.65 BILLION"

# ---------------------------------------------------------------- 2. dated source labels (short, for the screen)
SRC_20F01 = "NOKIA ANNUAL REPORT (20-F) 2001"
SRC_20F07 = "NOKIA ANNUAL REPORT (20-F) 2007"
SRC_20F08 = "NOKIA ANNUAL REPORT (20-F) 2008"
SRC_20F12 = "NOKIA ANNUAL REPORT (20-F) 2012"
SRC_20F14 = "NOKIA ANNUAL REPORT (20-F) 2014"
SRC_20F25 = "NOKIA ANNUAL REPORT (20-F) 2025"
SRC_6K_Q407 = "NOKIA Q4 2007 RESULTS · 24 JAN 2008"
SRC_MS13 = "MICROSOFT RELEASE · 3 SEP 2013"
SRC_MS15 = "MICROSOFT RELEASE · 8 JUL 2015"
SRC_ENG = "MEMO TEXT AS PUBLISHED BY ENGADGET · 8 FEB 2011"
SRC_VH = "VUORI & HUY · ADMINISTRATIVE SCIENCE QUARTERLY · 2016"
SRC_INSEAD = "HUY & VUORI · INSEAD KNOWLEDGE · 22 SEP 2015"
SRC_GWR = "GUINNESS WORLD RECORDS"
SRC_KW = "KNOWLEDGE@WHARTON · 23 AUG 2007"
SRC_PTI06 = "PTI · 11 MAR 2006"
SRC_ETLA = "ETLA (FINNISH ECONOMIC RESEARCH) · 2002, 2010"
SRC_GARTNER = "GARTNER (VIA COMPUTERWORLD, TECHCRUNCH)"
SRC_ECB = "ECB RATE · 28 DEC 2026"
RECREATION = "RECREATION · ONLY THE PUBLISHED WORDS"
CALC_MV = "CALCULATED FROM NOKIA'S ANNUAL REPORTS (SHARES × PRICE)"
COMPUTED = "COMPUTED"
NOMINAL = "EUROS OF EACH YEAR · NOT ADJUSTED FOR INFLATION"
NOKIA_EST = "NOKIA'S OWN ESTIMATE"
NOT_ADVICE = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
NOT_AFFILIATED = "NOT AFFILIATED WITH NOKIA, HMD, MICROSOFT OR APPLE"
DISCLAIMER = NOT_ADVICE + " · " + NOT_AFFILIATED
PAST_RESULTS = "PAST RESULTS DO NOT PREDICT FUTURE RETURNS · NOTHING HERE IS A RECOMMENDATION"

# ---------------------------------------------------------------- 3. the unit: ONE LOG (a cut pine log floating on the river)
# Say the unit wherever logs count; logs compared side by side share one size and pitch (one scale). Logs come in BUNDLES
# of 10 (bound with two rope lashings) so they can be counted. 1A: ONE LOG = EUR 100 MILLION.
LOG_EUR_M = 100                                                         # one log = EUR 100 million (1A)
UNIT_LOG = "ONE LOG = €100 MILLION"
BUNDLE_S = "ONE BUNDLE OF 10 LOGS = €1 BILLION"
LOGS_PROFIT = DS[2007]["op"] / LOG_EUR_M                                # 75.84 logs
LOGS_PRICE = DEAL["total"] / LOG_EUR_M                                  # 54.4 logs
LOGS_BUSINESS, LOGS_LICENCE = DEAL["business"] / LOG_EUR_M, DEAL["licence"] / LOG_EUR_M   # 37.9 + 16.5
assert abs(LOGS_PROFIT - 75.84) < 1e-9 and abs(LOGS_PRICE - 54.4) < 1e-9 and abs(LOGS_BUSINESS + LOGS_LICENCE - LOGS_PRICE) < 1e-9
assert LOGS_PROFIT > LOGS_PRICE                                         # "one year of profit was more than the whole price"

# ---------------------------------------------------------------- 4. chapter 1 (lines 1-21): every on-screen string
# 1A the hook (frame 0): one year's phone profit (2007) vs the whole price (2013), on one scale
PROFIT_YEAR_S = "2007 · ONE YEAR"
PROFIT_WHAT_S = "THE PHONE UNIT · OPERATING PROFIT"
PROFIT_S = eur_b(DS[2007]["op"])                                        # "€7.58 BILLION"
PROFIT_SRC = "DEVICES & SERVICES · " + SRC_20F08
PRICE_YEAR_S = "2013 · THE SALE PRICE"
PRICE_WHAT_S = "MICROSOFT"
PRICE_S = eur_b(DEAL["total"])                                          # "€5.44 BILLION"
PRICE_PARTS_S = (eur_bs(DEAL["business"]) + " PHONE BUSINESS", "+ " + eur_bs(DEAL["licence"]) + " PATENT LICENCE")
PRICE_SRC = SRC_MS13
assert PROFIT_S == "€7.58 BILLION" and PRICE_S == "€5.44 BILLION"
assert round(DS[2007]["op"] / 1000, 2) == 7.58                          # "seven point five eight billion euros"
assert round(DEAL["total"] / 1000, 2) == 5.44                           # "five point four four billion euros"
assert DEAL["announced"].endswith("2013") and 2013 - 2007 == 6          # "six years later"
FOUR_S = "4 IN 10"
FOUR_NOTE = "PHONES SOLD WORLDWIDE · Q4 2007 · " + NOKIA_EST
assert SHARE_Q4_2007 == 40                                              # "four in every ten phones" (end of 2007)
HOOK_MULT_S = f"≈ {ds_profit_vs_deal:.1f}×"                             # 1.39 -> "≈ 1.4×"
assert HOOK_MULT_S == "≈ 1.4×"
# 1B the question and the two open loops
Q_VH_KNEW_PAGE = Q_VH_KNEW                                              # "We knew [the iPhone] was coming out about a year in advance."
LOOP_A_S = ("OPEN QUESTION A", "IF THEY SAW IT COMING, WHY COULDN'T THEY STOP IT?", "ANSWERED IN CHAPTER IV")
LOOP_B_S = ("OPEN QUESTION B", "WHY DOES APPLE PAY NOKIA TODAY?", "ANSWERED IN CHAPTER VI")
STUDY_HEAD_S = "HOW NOKIA LOST THE SMARTPHONE BATTLE"                   # the study's own subtitle
STUDY_NOTE_S = "76 INTERVIEWS · INFORMANTS ANONYMOUS"
assert "76 interviews" in __doc__ and STUDY_HEAD_S.lower() in __doc__.lower()
# 1D the start: the rapids, the mill, the name
MILL_YEAR_S = f"{FOUNDED}"
MILL_PLACE_S = "TAMMERKOSKI RAPIDS · FINLAND"
FOUNDER_S = ("FREDRIK IDESTAM", "MINING ENGINEER")
assert FOUNDER == "Fredrik Idestam, mining engineer"
MILL_WHAT_S = "A WOOD PULP MILL"
NAME_YEAR_S = f"{NAMED_NOKIA_AB}"
NAME_S = "NOKIA AB"
RIVER_S = "NOKIANVIRTA RIVER"
HIST_SRC = SRC_20F14 + " · '150 YEARS OF REINVENTION'"
# 1E the merger and the five businesses
MERGER_S = f"{MERGER}"
RUBBER_S = ("FINNISH RUBBER WORKS", f"FOUNDED {RUBBER_WORKS_FOUNDED} · BOOTS, TYRES")
CABLE_S = ("FINNISH CABLE WORKS", f"FOUNDED {CABLE_WORKS_FOUNDED} · TELEPHONE AND POWER CABLES")
NOKIA_AB_S = ("NOKIA AB", f"FOUNDED {FOUNDED} · PULP, FORESTRY")
FIVE_S = tuple(b.upper() for b in BUSINESSES_1967)                      # RUBBER, CABLE, FORESTRY, ELECTRONICS, POWER GENERATION
assert len(FIVE_S) == 5 and FIVE_S[-1] == "POWER GENERATION"
ELEC_S = f"ELECTRONICS DEPARTMENT · CABLE WORKS · {ELECTRONICS_DEPT}"
# 1F the car phone, the first GSM call, the turn
NMT_S = (f"{NMT_CAR_PHONE}", "CAR PHONE", "NMT · THE NORDIC ANALOG STANDARD", "A WORLD FIRST")
GSM_DATE_S = "1 JUL 1991"
GSM_S = ("FIRST CALL ON GSM", "NOKIA PHONE", "NOKIA-BUILT NETWORK", "OPERATOR: RADIOLINJA, FINLAND")
assert FIRST_GSM_CALL == "1 Jul 1991"
GSM_TAG_S = "REMEMBER THIS NETWORK · CHAPTER VI"
NEXT1_S = "NEXT: THE GREAT SELL-OFF"

# ---------------------------------------------------------------- 5. chapters 2-6: every figure the voice says (asserted now)
# II (lines 22-31)
OLLILA_S = ("JORMA OLLILA", "CEO FROM 1992 · RAN NOKIA MOBILE PHONES 1990-92")
assert OLLILA_CEO[0] == 1992
SOLD_S = ("PAPER", "PERSONAL COMPUTERS", "RUBBER", "FOOTWEAR", "CHEMICALS", "POWER PLANT", "CABLE", "ALUMINIUM", "TELEVISION")
assert len(SOLD_S) == len(DIVESTED_1989_1996) == 9                       # the 20-F's list (aluminum -> aluminium)
SOLD_YEARS_S = "DIVESTED 1989-1996"
SHARE_1997_S, SHARE_2000_S = f"{SHARE_NOKIA_EST[1997]}%", f"≈ {SHARE_NOKIA_EST[2000]}%"   # "nineteen percent", "about thirty-two"
NO1_S = f"{WORLD_NO1_FROM} · WORLD LEADER IN MOBILE PHONES"
SALES_1997_S, SALES_2000_S = eur_b(NET_SALES[1997], 1), eur_b(NET_SALES[2000], 1)          # €8.8 / €30.4 BILLION
assert SALES_1997_S == "€8.8 BILLION" and SALES_2000_S == "€30.4 BILLION"
assert NET_SALES[2000] / NET_SALES[1997] > 3                             # "more than tripled" (x3.43)
FIN_GDP_S = (f"{FINLAND['gdp_share_1995']:.0%}", f"{FINLAND['gdp_share_2000']:.0%}")      # 1% -> 4%: "quadrupled"
assert FINLAND["gdp_share_2000"] / FINLAND["gdp_share_1995"] == 4
# III (lines 32-44)
N1100_S = ("NOKIA 1100", f"LAUNCHED {N1100['launched']}")
assert N1100["launched"] == 2003
Q_KW_1100 = "The Nokia 1100, the first made-for-India phone"                # [KW-07] (docstring)
assert Q_KW_1100 in __doc__ and "known by its developers simply as 'The Penny'" in __doc__ and "more than 250 million units" in __doc__
GWR_S = ("BIGGEST-SELLING MOBILE PHONE", "MORE THAN 250 MILLION UNITS")
PENNY_S = "'THE PENNY'"
CHENNAI_S = ("SRIPERUMBUDUR, NEAR CHENNAI", "PRODUCTION FROM 2 JAN 2006", "BUILT IN 23 WEEKS")
assert CHENNAI["production_start"] == "2 Jan 2006" and CHENNAI["build_weeks"] == 23
INDIA_SHARE_S = f"{INDIA_2007['nokia_share']:.0%}"                      # "58%"
assert INDIA_SHARE_S == "58%"
CHENNAI_UNITS_S = f"{INDIA_2007['chennai_units_m']} MILLION+ HANDSETS"   # "more than 25 million"
UNITS_2007_S = f"{UNITS_M[2007]} MILLION"
PER_DAY_2007_S = f"≈ {phones_per_day_2007 / M:.1f} MILLION A DAY"        # "about 1.2 million a day"
assert PER_DAY_2007_S == "≈ 1.2 MILLION A DAY"
SMART_2007_S = f"≈ {SMART_SHARE_NOKIA_EST_2007}% OF SMARTPHONES"          # "about half"
DS_SALES_2007_S = eur_b(DS[2007]["sales"], 1)                            # "€37.7 BILLION"
assert DS_SALES_2007_S == "€37.7 BILLION" and 0.19 < DS[2007]["margin"] < 0.21   # "about one euro in every five"
MV_2007_S = f"≈ €{mcap_2007 / B:.0f} BILLION"                            # "about a hundred billion euros" (≈ €102B)
assert MV_2007_S == "≈ €102 BILLION" and 95e9 < mcap_2007 < 105e9
IPHONE_S = ("9 JAN 2007", "SAN FRANCISCO", "APPLE ANNOUNCES THE IPHONE")
assert IPHONE_ANNOUNCED == "9 Jan 2007"
# IV (lines 45-65)
UNITS_2008_S = f"{UNITS_M[2008]} MILLION"
PER_SEC_2008_S = f"≈ {phones_per_sec_2008:.0f} EVERY SECOND"             # "about fifteen every second"
assert PER_SEC_2008_S == "≈ 15 EVERY SECOND" and UNITS_M[2008] == max(UNITS_M.values())   # "more phones than ever"
G1_S = ("22 OCT 2008", "FIRST ANDROID PHONE ON SALE IN THE US")
assert ANDROID_G1["on_sale_us"] == "22 Oct 2008"
TOUCH_7710_S = ("NOKIA 7710", "ANNOUNCED 2 NOV 2004", "TOUCH SCREEN + PEN")
assert (_d(IPHONE_ANNOUNCED) - _d(NOKIA_7710_ANNOUNCED)).days > 2 * 365  # "more than two years before the iPhone"
TOUCH_5800_S = ("NOKIA 5800", "OCT 2008", "'ONE AND A HALF YEARS LATE' · INSEAD")
SYMBIAN_S = (f"{SYMBIAN_SHARE[2008]:.0f}%", f"{SYMBIAN_SHARE[2010]:.0f}%")   # "fifty-two" / "thirty-eight" percent
assert SYMBIAN_S == ("52%", "38%")
STUDY_N = 76
JOBS_S = ("≈ 4,000 · APR 2011", "UP TO 10,000 · JUN 2012")
assert JOB_CUTS_NOKIA == {"Apr 2011": 4_000, "Jun 2012": 10_000}
SHARE_2012_S = f"{SHARE_NOKIA_EST[2012]}%"                              # "twenty-one percent" (Strategy Analytics)
SMART_FALL_S = f"{SMART_DEVICES_M[2010]:g}M TO {SMART_DEVICES_M[2012]:g}M"   # "fallen by two-thirds in two years"
DS_LOSS_2012_S = "−" + eur_b(-DS[2012]["op"], 1)                        # "−€1.1 BILLION"
assert DS_LOSS_2012_S == "−€1.1 BILLION"
PRICE_FALL_S = f"−{price_fall_peak2007_low2012:.0%}"                    # "−95%" (Q4 2007 high -> Q3 2012 low)
assert PRICE_FALL_S == "−95%"
assert _dt.date(2012, 9, 30) < _dt.date(2007, 10, 1).replace(year=2007 + 5)   # Q4 2007 high -> Q3 2012 low: under 5 years:
                                                                        # "in under five years"
PRICE_PTS_S = (f"€{PRICE['2007 high (Q4)']:.2f} · Q4 2007 HIGH", f"€{PRICE['2012 low (Q3)']:.2f} · Q3 2012 LOW")
MV_2012_S = f"≈ €{mcap_2012 / B:.1f} BILLION"                          # end 2012, DERIVED (screen only: CALC_MV)
assert MV_2012_S == "≈ €10.9 BILLION"
UNITS_SERIES = {y: UNITS_M[y] for y in range(2001, 2013)}             # phones shipped a year (millions), 2001-2012
assert max(UNITS_SERIES, key=UNITS_SERIES.get) == 2008 and len(UNITS_SERIES) == 12
# V (lines 66-76)
NSN_S = (eur_b(NSN_BUYOUT["price"], 1), "SIEMENS' HALF OF NOKIA SIEMENS NETWORKS", "CLOSED 7 AUG 2013")
assert NSN_BUYOUT["price"] == 1_700 and NSN_BUYOUT["closed"] == "7 Aug 2013"
STAFF_TO_MS_S = f"≈ {DEAL['staff_to_ms']:,} PEOPLE"
CLOSED_S = "CLOSED 25 APR 2014"
CHENNAI_STOP_S = "PHONE PRODUCTION SUSPENDED FROM 1 NOV 2014"
assert CHENNAI["suspended"] == "1 Nov 2014"
MS_CUTS_S = (f"≈ {MS['cuts_2014_nokia']:,} JOBS · JUL 2014", f"UP TO {MS['cuts_2015']:,} JOBS · JUL 2015")
MS_IMPAIR_S = usd_b(MS["impairment_usd"])                               # "$7.6 BILLION" (Microsoft's own figure)
assert MS_IMPAIR_S == "$7.6 BILLION"
# VI (lines 77-100)
ALU_S = (eur_b(ALU["value"], 1), "ALCATEL-LUCENT · ALL SHARES", "ANNOUNCED 15 APR 2015")
assert ALU_S[0] == "€15.6 BILLION"
BELL_S = ("BELL LABS", f"THE TRANSISTOR · {BELL_LABS['transistor']}", f"{BELL_LABS['nobel_prizes']} NOBEL PRIZES · NOKIA SAYS")
HMD_S = ("HMD", f"LICENSED THE NOKIA NAME FOR PHONES FROM {HMD['licence_from']}")
PATENTS_S = f"{PATENT_FAMILIES['y2025']:,}+ PATENT FAMILIES"
LICENSEES_S = f"{LICENSEES['count_min']}+ LICENSEES · INCLUDING APPLE"
APPLE_SETTLE_S = "SETTLEMENT 14 JUN 2011: ONE-TIME PAYMENT + ONGOING ROYALTIES · AMOUNTS NOT PUBLIC"
FY25_S = eur_b(NET_SALES[2025], 1)                                      # "€19.9 BILLION"
assert FY25_S == "€19.9 BILLION"
SUBS_S = "4.4 BILLION+ MOBILE SUBSCRIPTIONS ON NOKIA NETWORKS · NOKIA SAYS"
assert GSM_TODAY_SUBS == 4.4 * B
STAFF_S = (f"≈ {78_000:,}", f"{FY25['employees_india']:,} IN INDIA")
assert 0.23 < india_staff_share < 0.25                                  # "nearly one in four"
CHENNAI_NOW_S = ("CHENNAI", "BASE STATIONS, RADIO CONTROLLERS, TRANSMISSION", f"{FY25['chennai_m2']:,} m² · LARGEST SITE NOKIA OWNS")
assert FY25["chennai_m2"] == 15_500
LESSONS = ("A LEADER'S NUMBERS CAN HIDE A SHIFT", "SOFTWARE AND ECOSYSTEMS", "FEAR BENDS DECISIONS",
           "A COMPANY IS NOT ITS PRODUCT", "MARKET SHARE IS NOT A MOAT")
LIMITS = ("HINDSIGHT", "SURVIVORSHIP BIAS", "MANY CHOICES LOOKED REASONABLE THEN")
Q_HINDSIGHT = MEMO["hindsight"]

# ---------------------------------------------------------------- 6. the boards: J (chapter start) and U (payoff)
CHAPTERS = {   # n: (numeral, title, sub)  - the J boards and 1C's IN THIS FILM
    1: ("I", "THE MILL ON THE RAPIDS", "1865-1991 · PULP, RUBBER, CABLES"),
    2: ("II", "SELL THE PAST", "1992-2000 · ONE BUSINESS: TELECOMS"),
    3: ("III", "FOUR IN TEN", "2003-2007 · INDIA FIRST"),
    4: ("IV", "THE FALL", "2008-2012 · SOFTWARE, FEAR, TIME"),
    5: ("V", "THE SALE", "2013-2015 · THE PHONES GO"),
    6: ("VI", "WHAT WAS LEFT", "2015-TODAY · AND WHAT TO TAKE FROM IT"),
}
PAYOFF = {     # n: (kicker, line, accent line) - stencilled onto the U board as chapter n ends (later stages refine 2-6)
    1: ("I · THE MILL ON THE RAPIDS", "PULP · RUBBER · CABLE · ELECTRONICS · POWER", "1991: THE FIRST GSM CALL, ON NOKIA KIT"),
    2: ("II · SELL THE PAST", "SOLD: PAPER, PCs, RUBBER, TVs · KEPT: TELECOMS", "1998: WORLD NO. 1 IN MOBILE PHONES"),
    3: ("III · FOUR IN TEN", "437 MILLION PHONES · 58% OF INDIA'S MARKET", "2007 PHONE PROFIT: €7.58 BILLION"),
    4: ("IV · THE FALL", "SYMBIAN 52% TO 38% · ALL PHONES 39% TO 21%", "2012: THE PHONE BUSINESS LOST €1.1 BILLION"),
    5: ("V · THE SALE", "€3.79B BUSINESS + €1.65B LICENCE = €5.44B", "KEPT: NETWORKS AND PATENTS"),
    6: ("VI · WHAT WAS LEFT", "NETWORKS · BELL LABS · 26,000+ PATENT FAMILIES", "A COMPANY IS NOT ITS MOST FAMOUS PRODUCT"),
}
assert SHARE_NOKIA_EST[2008] == 39 and SHARE_NOKIA_EST[2012] == 21
LEGEND = "THE RIVER · ONE RIVER, SIX REACHES · ONE LOG = ONE STATED UNIT · " + DISCLAIMER
