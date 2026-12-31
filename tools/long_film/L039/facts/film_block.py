# ======================================================================================================================
# ================================ THE FILM BLOCK (stage 1, 31 Dec 2026): everything the film shows or says ===========
# Built ONLY from the MODEL BLOCK above (no new research). Every string that carries a figure is computed and asserted
# here; chapters read them as F.NAME. Later stages add their own blocks below this one (above the "later stages" line).
# ======================================================================================================================

def grp(n):
    """Indian digit grouping: 6471516 -> '64,71,516'"""
    s = str(int(round(n)))
    neg = s.startswith("-")
    s = s.lstrip("-")
    if len(s) <= 3:
        out = s
    else:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        out = ",".join(parts + [tail])
    return ("-" if neg else "") + out


def inr(v, d=2):
    """'₹92.91' (rupees per dollar, d decimals)"""
    return f"₹{v:,.{d}f}"


def usd_bn(v_bn, d=1):
    return f"${v_bn:,.{d}f} BILLION"


_MON = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
_DAY = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]


def dmy(d):
    return f"{d.day} {_MON[d.month - 1]} {d.year}"


def day_s(d):
    return f"{_DAY[d.weekday()]} {dmy(d)}"


assert grp(6471516) == "64,71,516" and grp(22140) == "22,140" and grp(100000) == "1,00,000" and grp(975) == "975"
assert dmy(date(2026, 12, 23)) == "23 DEC 2026" and day_s(date(2026, 12, 23)) == "WED 23 DEC 2026"

# ---------------------------------------------------------------------------------------------- honesty labels
RECREATION = "RECREATION"
COMPUTED = "COMPUTED"
NOMINAL = "ALL ₹ FIGURES NOMINAL"
ILLUSTRATION = "ILLUSTRATION"
DISCLAIMER = "For education only. Not financial advice. Not a forecast."
NOT_ADVICE = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT A FORECAST"
DRAWN_COINS = "DRAWN COINS AND WEIGHTS ARE GENERIC, NOT REAL DESIGNS"

# ---------------------------------------------------------------------------------------------- source types (one per label)
SRC_RBI_FY = "RBI · FISCAL-YEAR AVERAGE"                 # 1945-46 .. 1963-64 [RBI-FAQ-1945-71]
SRC_WB = "WORLD BANK (IMF) · CALENDAR-YEAR AVERAGE"      # 1960-2025 annual [WB-WDI]
SRC_NY = "NEW YORK RATE · FED H.10"                      # 1991 / 1993 days [FRED-FX]
SRC_RBI_REF = "RBI REFERENCE RATE"                       # 2000-2018 days [RBI-REF]
SRC_FBIL = "FBIL REFERENCE RATE"                         # since 10 Jul 2018 [FBIL]
SRC_RBI_CHRON = "RBI CHRONOLOGY"                         # devaluation dates and percentages [RBI-CHRON]

# ---------------------------------------------------------------------------------------------- the dated "today" figures
LATEST_S = inr(LATEST["rate"])                                                    # ₹92.91
assert LATEST_S == "₹92.91" and LATEST["date"] == date(2026, 12, 23)
LATEST_LABEL = f"{LATEST_S} PER DOLLAR · {dmy(LATEST['date'])} · {SRC_FBIL}"
assert LATEST_LABEL == "₹92.91 PER DOLLAR · 23 DEC 2026 · FBIL REFERENCE RATE"
RES_BN = RESERVES_LATEST["usd_mn"] / 1000                                         # 700.869
RES_S = usd_bn(RES_BN)                                                            # $700.9 BILLION
RES_LABEL = f"RESERVES {RES_S} · AS ON {dmy(RESERVES_LATEST['date'])} · RBI"
assert RES_LABEL == "RESERVES $700.9 BILLION · AS ON 18 DEC 2026 · RBI"
FCA_BN = RESERVES_LATEST["fca_mn"] / 1000                                         # 584.629
FCA_S = usd_bn(FCA_BN)                                                            # $584.6 BILLION
assert FCA_S == "$584.6 BILLION"
LOW_2026_S = inr(RECORD_2026["rate"])                                             # ₹96.84 (FBIL's weakest REFERENCE rate of 2026 to 23 Dec)
LOW_2026_LABEL = f"WEAKEST REFERENCE RATE OF 2026 (TO {dmy(LATEST['date'])[:-5]}): {LOW_2026_S} · {dmy(RECORD_2026['date'])[:-5]} · FBIL"
assert LOW_2026_LABEL == "WEAKEST REFERENCE RATE OF 2026 (TO 23 DEC): ₹96.84 · 20 MAY · FBIL"
assert round(RECORD_2026["rate"]) == 97                                           # voice: "about ninety-seven rupees at its weakest"
AS_OF_DEC = "AS OF DECEMBER 2026"                                                 # Fed and RBI rates

# ---------------------------------------------------------------------------------------------- THE UNIT
UNIT_COIN = "ONE COIN = ₹1"
UNIT_COIN_SUB = "A ROW OF COINS = THE RUPEES ONE US DOLLAR COST"
UNIT_TOKEN = "ONE BRASS TOKEN = $1 BILLION"                     # for dollar amounts (stages 2-4: reserves, flows)
UNIT_WEEK = "ONE SQUARE = ONE WEEK OF IMPORTS"
WEEKS_PER_MONTH = 52 / 12
COVER_1991_WEEKS = 2                                            # "a mere fortnight" [BUDGET-1991]; "two weeks" [BUDGET-1992]
COVER_2026_MONTHS = 10                                          # "around 10 months" [RBI-GOV-2026-12]
COVER_2026_WEEKS = COVER_2026_MONTHS * WEEKS_PER_MONTH          # 43.3 squares (same measure: import cover)
assert round(COVER_2026_WEEKS, 1) == 43.3 and round(COVER_2026_WEEKS / COVER_1991_WEEKS) == 22

# ---------------------------------------------------------------------------------------------- 1A · the hook (true scale)
HOOK_Q = ("WHY DOES THE RUPEE", "KEEP FALLING?")
A_R1 = dict(label="1947-48", fig=inr(rate_1947), coins=rate_1947, note="RBI FISCAL-YEAR AVERAGE · TIED TO STERLING")
A_R2 = dict(label=dmy(LATEST["date"]), fig=LATEST_S, coins=LATEST["rate"], note=SRC_FBIL)
assert A_R1["fig"] == "₹3.32" and A_R2["fig"] == "₹92.91"
A_TIMES = f"×{round(hook_mult)}"                                                  # ×28 ("twenty-eight times")
assert A_TIMES == "×28"
A_TIMES_SUB = "AS MANY RUPEES FOR ONE DOLLAR"
A_READ = ("THE RATE = RUPEES FOR $1", "BIGGER NUMBER = WEAKER RUPEE")
YEARS_SPAN = round(years_1947_2026)                                               # 79 ("seventy-nine years", finale)
assert YEARS_SPAN == 79

# ---------------------------------------------------------------------------------------------- 1B · the twist (same measure)
B_HEAD = "IMPORT COVER: THEN AND NOW"
B_91 = dict(label="JULY 1991", fig="≈ ₹26", note=f"8 JUL 1991: {inr(25.86)} · {SRC_NY}",
            cover="≈ 2 WEEKS", cover_src="“A MERE FORTNIGHT” · BUDGET SPEECH · 24 JUL 1991")
assert round(DATED_RATES[3][1]) == 26 and DATED_RATES[3][0] == date(1991, 7, 8)     # 25.86 New York, 8 Jul 1991 ("about twenty-six")
B_26 = dict(label="LATE 2026", fig="≈ ₹93", note=LATEST_LABEL,
            cover="≈ 10 MONTHS", cover_src="“AROUND 10 MONTHS” · RBI · 4 DEC 2026")
assert round(LATEST["rate"]) == 93 and round(FBIL_2026_MONTHLY["Nov"]) == 94 and round(FBIL_2026_MONTHLY["Dec (to 23rd)"]) == 93
B_GOLD = "GOLD SHIPPED ABROAD · MAY AND JULY 1991"
B_RES = RES_LABEL
B_HOW = "WEAKER RUPEE, STRONGER POSITION?"

# ---------------------------------------------------------------------------------------------- 1C · three open questions
LOOPS = [
    ("QUESTION A", "WHY THE LONG CLIMB,", "EVER SINCE 1947?", "OPENED IN III"),
    ("QUESTION B", "THE RBI:", "CAN IT HOLD THE LINE?", "OPENED IN IV"),
    ("QUESTION C", "WEAKER = WORSE?", "WHO GAINS, WHO PAYS", "OPENED IN V"),
]
C_HEAD = "THREE SEALED LEDGERS"

# ---------------------------------------------------------------------------------------------- 1D · tied to sterling, 1949
D_HEAD = "THE FIXED YEARS"
D_TIED = "PEGGED TO STERLING · RBI"
D_R47 = dict(label="1947-48", fig=inr(rate_1947), note=SRC_RBI_FY)
D_DEV49 = f"19 SEP 1949 · DEVALUED {DEVALUATION_1949['rupee_value_fall_pct']}%"
assert D_DEV49 == "19 SEP 1949 · DEVALUED 30.5%"
D_DEV49_NOTE = "WITH OTHER STERLING-AREA COUNTRIES · " + SRC_RBI_CHRON
D_R50 = dict(label="1950-51 TO 1963-64", fig="≈ " + inr(OFFICIAL_1960_65), note="RBI FISCAL-YEAR AVERAGES: ₹4.76–4.79")
_fy50s = [v for k, v in RATE_FY_RBI.items() if k >= "1950-51"]
assert round(OFFICIAL_1960_65, 2) == 4.76 and round(min(_fy50s), 2) == 4.76 and round(max(_fy50s), 2) == 4.79
FLAT_YEARS = (DEVALUATION_1966["date"] - DEVALUATION_1949["date"]).days / 365.25          # 16.7: "almost seventeen years"
assert 16.5 < FLAT_YEARS < 17
D_FLAT = f"SEP 1949 TO JUN 1966 · ≈ {FLAT_YEARS:.1f} YEARS · {COMPUTED}"
assert D_FLAT == "SEP 1949 TO JUN 1966 · ≈ 16.7 YEARS · COMPUTED"

# ---------------------------------------------------------------------------------------------- 1E · 6 June 1966
E_HEAD = f"{day_s(DEVALUATION_1966['date'])}"                                       # MON 6 JUN 1966
assert E_HEAD == "MON 6 JUN 1966"
E_BEFORE = dict(fig=inr(OFFICIAL_1960_65), note="OFFICIAL RATE 1960–65 · " + SRC_WB)
E_AFTER = dict(fig=inr(DEVALUATION_1966["after"]), note="FROM 6 JUN 1966 · " + SRC_RBI_CHRON)
assert E_BEFORE["fig"] == "₹4.76" and E_AFTER["fig"] == "₹7.50"
E_MORE = f"+{more_rupees_1966 * 100:.1f}%"                                          # +57.5% rupees per dollar
E_DEV = f"−{value_fall_1966 * 100:.1f}%"                                            # −36.5% dollar value of a rupee
assert E_MORE == "+57.5%" and E_DEV == "−36.5%"
E_MORE_SUB = ("RUPEES NEEDED", "PER DOLLAR")
E_DEV_SUB = ("DOLLAR VALUE OF", "ONE RUPEE · THE RBI'S MEASURE")
E_SAME = "ONE EVENT, TWO MEASURES"
E_USD100 = (100 / OFFICIAL_1960_65, 100 / DEVALUATION_1966["after"])               # $21.00 -> $13.33 for ₹100 (COMPUTED)
E_USD100_S = tuple(f"${v:.2f}" for v in E_USD100)
assert E_USD100_S == ("$21.00", "$13.33") and round((1 - E_USD100[1] / E_USD100[0]) * 100, 1) == 36.5

# ---------------------------------------------------------------------------------------------- 1F · the basket, 1990, the snap
F_BASKET = "FROM 25 SEP 1975: TIED TO A BASKET"
F_BAND = "SET BY THE RBI · ±5% BAND · TO 1992"
F_R90 = dict(label="1990", fig=inr(RATE_WB[1990]), note=SRC_WB)
assert F_R90["fig"] == "₹17.50"
F_ROWS = [(yr, f"{yr} · {inr(RATE_WB[yr])}", RATE_WB[yr]) for yr in (1975, 1980, 1985, 1990)]   # the drift (World Bank)
assert [r[1] for r in F_ROWS] == ["1975 · ₹8.38", "1980 · ₹7.86", "1985 · ₹12.37", "1990 · ₹17.50"]
F_SNAP = "1991"
F_NEXT = "NEXT: II · 1991"

# ---------------------------------------------------------------------------------------------- the voice's figures (II-VI), asserted now
V_FCA90 = FCA_1990_AUG_USD / BN                     # 3.1 ("three point one billion dollars that August")
V_FCA91 = FCA_1991_LOW["usd"] / M                   # 975 ("nine hundred and seventy-five million dollars", 12 Jul 1991)
assert V_FCA90 == 3.1 and V_FCA91 == 975 and FCA_1991_LOW["date"] == date(1991, 7, 12)
assert [g["tonnes"] for g in GOLD_1991] == [20, 47] and GOLD_1991_RAISED_USD == 600 * M
assert DEVALUATION_1991["rupee_value_fall_pct"][0] == 18                            # "about eighteen percent"
assert LERMS["market_share"] == 0.60 and LERMS["unified"] == date(1993, 3, 1)       # "sixty percent ... market rates"; 1 Mar 1993
assert round(G93["india_mult"], 1) == 7.5 and round(G93["us_mult"], 1) == 2.2         # "seven and a half times" / "two point two times"
assert round(G93["gap_pa"] * 100, 1) == 3.9 and round(G93["rupee_pa"] * 100, 1) == 3.3
assert TAPER_2013["signal"] == date(2013, 5, 22) and taper_days == 98
assert round(TAPER_2013["rate_signal"], 2) == 55.52 and round(TAPER_2013["rate_low"], 2) == 68.36
assert TAPER_2013["fii_out_usd"] / BN > 13                                         # (screen) "over $13.4 billion"
assert round(FY26["pol_m"]) == 174 and round(GOLD_IMPORTS_FY26["usd_bn"]) == 72     # "a hundred and seventy-four" / "seventy-two"
assert round(FY26["services_x"]) == 421 and SOFTWARE_FY26["usd_bn"] / FY26["services_x"] > 0.5   # "over half of it from software"
assert round(REMITTANCES_WB["India 2025"]) == 151                                   # "a hundred and fifty-one billion dollars a year"
assert FY26["cad"] == 25.2 and FY26["cad_pct_gdp"] == 0.6
assert round(RECORD_2026["rate"]) == 97 and dollar_index_jan_to_may_2026 < 0        # "about ninety-seven"; dollar no stronger
assert round(total_fall_feb_jun_mn / 1000, 1) == 61.6 and 0.45 < gold_fall_feb_jun_mn / total_fall_feb_jun_mn < 0.5
assert FCNR_2026["circular"] == date(2026, 6, 8) and FCNR_2026["tenor_years"] == (3, 5)
assert H1FY27["q2_nri"] == 122.8
assert round(RESERVES_2026[date(2026, 9, 4)] / 1000) == 786                         # "nearly seven hundred and eighty-six billion"
assert [round(v / 1000) * 1000 for k, v in per_rupee_crore.items()] == [22000, 15000, 17000, 7000]   # "about 22,000 / 15,000 / 17,000 crore"
assert PUMP_MAY_2026 == dict(petrol_pct=7.4, diesel_pct=8.4)
assert round(tuition_2022 / LAKH) == 39 and round(tuition_latest / LAKH, 1) == 46.5   # "about thirty-nine lakh" / "forty-six and a half"
assert round(neer_fy25_vs_base * 100) == -9 and round(reer_fy25_vs_base * 100) == 5   # "nine percent weaker" / "five percent stronger"
assert [round(x / LAKH, 1) for x in tuition_2013] == [27.8, 34.2]                   # "twenty-seven point eight" -> "thirty-four point two"
assert round(us_cpi_nov_2026 * 100, 1) == 3.7 and CPI_INDIA_NOV_2026 == 6.17
assert FED_TARGET[date(2026, 12, 10)] == 4.25 and REPO_2026[date(2026, 12, 4)] == 6.00
assert (RATE_FY_RBI["1947-48"], round(hook_mult)) == (3.3175, 28)

# ---------------------------------------------------------------------------------------------- the plates
CHAPTERS = {   # n: (numeral, title, sub) — engraved on the J plates
    1: ("I", "THE FIXED YEARS", "1947–1990 · A RATE THAT WAS SET, NOT FOUND"),
    2: ("II", "TWO WEEKS OF DOLLARS", "1990–1993 · THE PAYMENTS CRISIS"),
    3: ("III", "THE THREE FORCES", "PRICES · MONEY FLOWS · THE CURRENT ACCOUNT"),
    4: ("IV", "WHAT THE RBI DOES", "2026 · RESERVES, SMOOTHING, NO TARGET"),
    5: ("V", "WHO WINS, WHO LOSES", "ONE RUPEE ON THE RATE · AND AFTER INFLATION"),
    6: ("VI", "WHAT YOU CAN TAKE", "FOUR HABITS · NO FORECASTS"),
}
PAYOFF = {     # n: (kicker, line, accent) — engraved on the U plates as each chapter ends (drafts: a later stage may
               # override one with PAYOFF_OVERRIDE in its own block; check rule 5 against the chapter's last lines)
    1: ("CLOSED I · THE FIXED YEARS", "₹3.32 · ₹4.76 · ₹7.50 · ₹17.50", "SET BY OFFICIALS, NOT PRICES"),
    2: ("CLOSED II · 1991", "≈ 2 WEEKS OF IMPORTS · GOLD ABROAD", "FROM 1 MAR 1993: THE MARKET"),
    3: ("CLOSED III · THE THREE FORCES", "PRICES · MONEY FLOWS · CURRENT ACCOUNT", "PRICES SET THE TREND"),
    4: ("CLOSED IV · THE RBI", "NO TARGET LEVEL OR BAND", "IT SLOWS THE SPEED"),
    5: ("CLOSED V · WINNERS AND LOSERS", "EXPORTERS AND FAMILIES GAIN · IMPORTERS PAY", "WEAKER ≠ WORSE · FAST HURTS"),
    6: ("CLOSED VI · WHAT YOU CAN TAKE", "PLAN IN RUPEES · WATCH THE DRIVERS", NOT_ADVICE),
}
LEGEND = ("WHY DOES THE RUPEE KEEP FALLING?", f"{UNIT_COIN} · {UNIT_TOKEN} · {NOMINAL}",
          "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT A FORECAST")
