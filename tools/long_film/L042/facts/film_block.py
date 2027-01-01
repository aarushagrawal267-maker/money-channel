# ======================================================================================================================
# ============================== THE FILM BLOCK (stage 1, 1 Jan 2027 UTC): everything the film shows or says ===========
# Built ONLY from the MODEL BLOCK above (no new research). Every string that carries a figure is computed and asserted
# here; chapters read them as F.NAME. Later stages add their own blocks below this one (above the "later stages" line).
# ======================================================================================================================

_DOC = " ".join(__doc__.split())          # the docstring with its line breaks closed up (quotes span lines)
AIR_DATE = date(2027, 2, 10)             # Wed 10 Feb 2027, 23:30 IST (= 18:00 UTC)


def grp(n):
    """Indian digit grouping: 234551 -> '2,34,551'; 22699 -> '22,699'"""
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


def rs(n):
    """'₹22,699' (Indian grouping)"""
    return "₹" + grp(n)


def lakh(n, d=2):
    """'₹2.35 LAKH' from rupees"""
    return f"₹{n / LAKH:.{d}f} LAKH"


def crore(n, d=2):
    """'6.37 CRORE' from a count"""
    return f"{n / CRORE:.{d}f} CRORE"


def pct(x, d=1):
    return f"{x:.{d}f}%"


_MON = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
_DAY = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]


def dmy(d, day=False):
    """'27 MAR 2026' (day=True: 'FRI 27 MAR 2026')"""
    s = f"{d.day} {_MON[d.month - 1]} {d.year}"
    return (_DAY[d.weekday()] + " " + s) if day else s


assert grp(234_551) == "2,34,551" and grp(22_699) == "22,699" and grp(1_05_413) == "1,05,413" and grp(453) == "453"
assert rs(r25["p"]) == "₹22,699" and lakh(wil["average"]) == "₹2.35 LAKH" and lakh(wil["median_p50"]) == "₹1.05 LAKH"
assert crore(ITR["individual_returns_ay2021_22"]) == "6.37 CRORE" and pct(SHARES_USUAL[2025]["p"][1]) == "23.6%"
assert dmy(SURVEY_2025["released"], True) == "FRI 27 MAR 2026" and dmy(CODE_ON_WAGES["in_force"], True) == "FRI 21 NOV 2025"
assert dmy(AIR_DATE, True) == "WED 10 FEB 2027"

# ---------------------------------------------------------------- honesty labels (on screen)
EDUCATION = "FOR EDUCATION ONLY · NOT FINANCIAL OR CAREER ADVICE"
COMPUTED = "COMPUTED"
ILLUSTRATION = "ILLUSTRATION"
RECREATION = "RECREATION · REAL WORDS"
SELF_REPORTED = "SELF-REPORTED · HOUSEHOLD SURVEY"
ROUNDED = "ROUNDED TO WHOLE FIGURES"
NOT_COMPARABLE = "2025: NEW SURVEY DESIGN · MAY NOT BE STRICTLY COMPARABLE"      # MoSPI's words: "may not be strictly comparable"
RESEARCH = "RESEARCH ESTIMATE · NOT AN OFFICIAL STATISTIC"
NOT_SALARY = "INCOME PER ADULT, BEFORE TAX · NOT SALARY"
SAMPLING = "ESTIMATES MAY BE SUBJECT TO HIGH SAMPLING FLUCTUATIONS"              # MoSPI's note under Table 51 (RECREATION only)
assert "may not be strictly comparable" in _DOC and "Estimates may be subject to high sampling fluctuations." in _DOC

# ---------------------------------------------------------------- the dated "today" labels (THE DATE RULE)
SRC_PLFS = "PLFS 2025 · JAN-DEC 2025 · RELEASED 27 MAR 2026"
SRC_PLFS_REV = "REVISED TABLE · REPORT FILE OF 29 MAY 2026"                     # casual wages (Statement 12, revised)
SRC_WIL = "WORLD INEQUALITY LAB · 2022-23 · PUBLISHED MAR 2024"
SRC_WIR = "WORLD INEQUALITY REPORT 2026 · TOP 10%: 58% IN 2024"
SRC_ITR = "INCOME TAX DEPT · AY 2021-22 · RELEASED OCT 2023"
SRC_CRORE = "INCOME TAX DEPT · AY 2023-24 · TO 31 DEC 2023"
SRC_TAX = "TAX YEARS 2025-26 AND 2026-27 · NEW REGIME"
SRC_CODES = "CODE ON WAGES · IN FORCE 21 NOV 2025"
SRC_RULES = "FLOOR-WAGE METHOD · RULES OF 8 MAY 2026"
SRC_NFLMW = "NON-STATUTORY · AS STATED MARCH 2021"
SRC_CPI = "MOSPI CPI · 2012 = 100 · CALENDAR-YEAR AVERAGES"
SRC_ILO = "IHD AND ILO · INDIA EMPLOYMENT REPORT 2024 · ON 2012-22"
SRC_OLD = "PLFS 2017-18 AND 2023-24 · JUL-SEP QUARTERS · OLD DESIGN"
assert SURVEY_2025["released"] == date(2026, 3, 27) and SURVEY_2025["revised_file"] == date(2026, 5, 29)
assert "2022-23" in WIL_2022_23["measure"] and "[PIB-ITR-2023]" in _DOC and "26 Oct 2023" in _DOC
assert "AY 2023-24 (to 31 Dec 2023)" in CRORE_PLUS_FILERS and ZERO_TAX_LIMIT["from_fy"] == "2025-26"
assert CODE_ON_WAGES["in_force"] == date(2025, 11, 21) and CODE_ON_WAGES["central_rules"] == date(2026, 5, 8)
assert NFLMW_RS_PER_DAY == 176 and "17 Mar 2021" in _DOC and CODE_ON_WAGES["floor_wage_amount"] is None

# ---------------------------------------------------------------- THE UNIT and the three worlds (meaning colours)
SH_SE, SH_SAL, SH_CAS = SHARES_USUAL[2025]["p"]                                  # 56.2 / 23.6 / 20.2 (usual status)
PER100 = dict(se=round(SH_SE), sal=round(SH_SAL), cas=round(SH_CAS))              # 56 / 24 / 20 figures of 100
SE_OWN, SE_HELP = round(SELF_EMPLOYED_SPLIT_2025["own_account_and_employer"]), round(SELF_EMPLOYED_SPLIT_2025["unpaid_family_helper"])
assert PER100 == dict(se=56, sal=24, cas=20) and sum(PER100.values()) == 100 and salaried_per_100 == 24
assert (SE_OWN, SE_HELP) == (40, 16) and SE_OWN + SE_HELP == PER100["se"]
PER_FIGURE_LAKH = WORKERS_2025_CRORE["all"] * CRORE / 100 / LAKH                 # 61.6 lakh people per figure
assert round(PER_FIGURE_LAKH) == 62                                             # "about sixty-two lakh people"
UNIT = "1 FIGURE = 1 IN 100 WORKERS"
UNIT_SUB = f"≈ {round(PER_FIGURE_LAKH)} LAKH PEOPLE · {WORKERS_2025_CRORE['all']} CRORE ÷ 100 · {COMPUTED}"
UNIT_SUBS = [f"≈ {round(PER_FIGURE_LAKH)} LAKH PEOPLE EACH", f"{WORKERS_2025_CRORE['all']} CRORE ÷ 100 · {COMPUTED}"]
WORLDS = dict(sal="REGULAR WAGE/SALARIED", se="SELF-EMPLOYED", cas="CASUAL LABOUR")
MEASURE = dict(sal="₹ / MONTH", se="₹ GROSS / 30 DAYS", cas="₹ / DAY WORKED")
MEASURE_SUB = dict(sal="WAGE/SALARY · PRECEDING CALENDAR MONTH", se="SELF-EMPLOYMENT · LAST 30 DAYS · ZERO OR NOT REPORTED LEFT OUT",
                   cas="WORKS OTHER THAN PUBLIC WORKS")
FIG = dict(sal=rs(r25["p"]), se=rs(SELF_EMPLOYED_30D[2025]["p"]), cas=rs(CASUAL_DAILY[2025]["p"]))
assert FIG == dict(sal="₹22,699", se="₹14,861", cas="₹453")                       # the voice: twenty-two thousand, six hundred ...

# ---------------------------------------------------------------- chapter I (the hook + THREE WORLDS OF WORK), on screen
HOOK_FIG, HOOK_UNIT = FIG["sal"], "A MONTH"
HOOK_TAG = "AVERAGE SALARY · REGULAR WAGE/SALARIED EMPLOYEES"
A_GRID = "100 WORKERS · 1 FIGURE EACH"
A_TICKET = ("HOUSEHOLD SURVEY · SELF-REPORTED", "PLFS · ANNUAL REPORT 2025")   # (stage-1 review) the survey as a card ticket, line 2
A_STAMP = f"RELEASED {dmy(SURVEY_2025['released'])}"                            # stamped on it on "March"
assert A_STAMP == "RELEASED 27 MAR 2026" and SURVEY_2025["period"] == "January-December 2025"
A_LIT = f"{pct(SH_SAL)} OF WORKERS"                                               # lands on "four" (fewer than one in four)
A_LIT_SUB = f"{PER100['sal']} OF 100 FIGURES · ROUNDED · USUAL STATUS"
A_ONLY = f"THE SALARIED {PER100['sal']} ONLY"
A_REST = "THE REST: ?"
assert SH_SAL < 25 and round(not_salaried_share, 1) == 76.4
LOOPS = {"A": ("NOT SALARIED", "WHAT DO THEY EARN?", "ANSWER: CHAPTER I"),
         "B": ("THE SALARIED", "TYPICAL, OR LIFTED?", "ANSWER: CHAPTER II"),
         "C": ("YEARLY RAISES", "REAL, AFTER PRICES?", "ANSWER: CHAPTER III")}
B_HEAD = "OPEN QUESTIONS"
B_NEXT = "NEXT: WHO WORKS, AND HOW"
C_FIG = f"{WORKERS_2025_CRORE['all']} CRORE"                                      # lands on "sixty-one"
C_FIG_SUB = "WORKERS · AGED 15+ · USUAL STATUS · 2025 AVERAGE"
C_MILLION = f"≈ {round(WORKERS_2025_CRORE['all'] * 10)} MILLION"                  # the one global aside of chapter I
assert C_MILLION == "≈ 616 MILLION"
C_LANE = dict(se=f"{WORLDS['se']} · {pct(SH_SE)}", cas=f"{WORLDS['cas']} · {pct(SH_CAS)}", sal=f"{WORLDS['sal']} · {pct(SH_SAL)}")
C_SE_OWN = f"OWN ACCOUNT, EMPLOYERS · {pct(SELF_EMPLOYED_SPLIT_2025['own_account_and_employer'])}"
C_SE_HELP = f"UNPAID FAMILY HELPERS · {pct(SELF_EMPLOYED_SPLIT_2025['unpaid_family_helper'])}"
C_NOTE = f"{SRC_PLFS} · {ROUNDED}"
D_HEAD = "EACH WORLD, ITS OWN UNIT"
D_AVG = "AVERAGE"
D_SUBS = dict(sal=("PRECEDING CALENDAR MONTH", "REGULAR WAGE/SALARY"),
              se=("GROSS · LAST 30 DAYS", "ZERO OR NOT REPORTED LEFT OUT"),
              cas=("EACH DAY WORKED", "OTHER THAN PUBLIC WORKS", "REVISED TABLE, 29 MAY 2026"))
D_SRC = "PLFS 2025 · STATEMENTS 11, 12, 13 · JAN-DEC 2025 · RELEASED 27 MAR 2026"
E_DIALS = dict(sal="1 MONTH", se="30 DAYS", cas="1 DAY")
E_TIMES = f"{FIG['cas']} × ? DAYS = NOT KNOWN"                                    # days worked vary: no monthly figure exists
E_NO = ("NO SUM", "NO AVERAGE", "NO SHARED SCALE")
E_SRC = "THREE SEPARATE TABLES · NEVER ADDED"
F_CITY = f"CITIES (URBAN) · {pct(SHARES_USUAL[2025]['urban_p'][1])} SALARIED"
F_VILL = f"VILLAGES (RURAL) · {pct(SHARES_USUAL[2025]['rural_p'][1])} SALARIED"
F_N = dict(city=round(SHARES_USUAL[2025]["urban_p"][1]), vill=round(SHARES_USUAL[2025]["rural_p"][1]))
assert F_N == dict(city=48, vill=14)                                             # "about forty-eight ... about fourteen"
F_NOTE = f"{SRC_PLFS} · USUAL STATUS · {ROUNDED}"
ANSWER_A = ("A · ANSWERED", "3 WORLDS · 3 UNITS")
F_NEXT = "NEXT: II · AVERAGE VS TYPICAL"

# ---------------------------------------------------------------- the voice's figures for chapters II-VI and the finale (asserted now;
# later stages show them, with their labels, in their own blocks)
S2_OCC_LO, S2_OCC_HI = OCCUPATION_REGULAR_2025["Elementary occupations"], OCCUPATION_REGULAR_2025["Managers"]
assert (S2_OCC_LO, S2_OCC_HI) == (12_270, 50_408) and round(occ_top_bottom) == 4 and len(occ_below_avg) == 5   # "about four times"; "five of the nine"
assert round(wil["average"] / LAKH, 2) == 2.35 and round(wil["median_p50"] / LAKH, 2) == 1.05 and wil_avg_to_median > 2   # "more than twice"
assert wil["top10_share"] == 57.7 and wil["bottom50_share"] == 15.0
assert "one would have to be at nearly the 90th percentile to earn the average income in India" in _DOC
S3 = dict(y2022=r22["p"], y2024=r24["p"], nom_22_24=real[(2022, 2024)]["nominal"], pri_22_24=real[(2022, 2024)]["prices"],
          real_22_24=real[(2022, 2024)]["real"], nom_24_25=real[(2024, 2025)]["nominal"], pri_24_25=real[(2024, 2025)]["prices"],
          real_24_25=real[(2024, 2025)]["real"], in_2025_prices=salary_2022_in_2025_rupees)
assert (S3["y2022"], S3["y2024"]) == (19_316, 21_455) and round(S3["nom_22_24"] * 100, 1) == 11.1 and round(S3["pri_22_24"] * 100, 1) == 10.9
assert round(S3["real_22_24"] * 100, 1) == 0.2 and round(S3["nom_24_25"] * 100, 1) == 5.8 and round(S3["pri_24_25"] * 100, 1) == 2.2
assert CPI_INFLATION_OCT_2025 == 0.25 and round(S3["real_24_25"] * 100, 1) == 3.5 and round(S3["in_2025_prices"]) == 21_889
assert (salary_2022_in_2025_rupees - r22["p"]) / (r25["p"] - r22["p"]) > 0.5          # "most of the rise was prices"
assert abs(six_year["regular_urban"]["real"]) < 0.02 and abs(six_year["regular_rural"]["real"]) < 0.02      # "roughly flat"
assert six_year["self_urban"]["real"] < 0 and six_year["self_rural"]["real"] < 0                             # "slipped a little"
assert round(six_year["casual_urban"]["real"] * 100) == 22 and round(six_year["casual_rural"]["real"] * 100) == 22   # "about 22%"
assert "real wages of regular workers either remained stagnant or declined" in _DOC
assert (r25["urban_p"], r25["rural_p"]) == (26_247, 17_841) and round(urban_rural_ratio, 1) == 1.5          # "one and a half times"
assert (r25["f"], r25["m"]) == (18_353, 24_217) and round(gender["regular"] * 100) == 76
assert round(HOURS_PER_WEEK_2025["regular_m"] - HOURS_PER_WEEK_2025["regular_f"]) == 8 and round((1 - per_hour_ratio_regular) * 100) == 10
assert CONDITIONS[2025] == dict(no_written_contract=58.2, no_paid_leave=47.3, no_social_security=51.7)
assert ITR["individual_returns_ay2021_22"] == 6.37 * CRORE and round(itr_growth * 100) == 90                 # "about ninety percent more"
assert ITR["upto_5_lakh_gti_ay2021_22"] == 3.47 * CRORE and itr_upto5_share > 0.5 and ITR["avg_gti_ay2021_22"] == 7 * LAKH
assert CRORE_PLUS_FILERS["AY 2023-24 (to 31 Dec 2023)"] == 216_000                                          # "over 2.16 lakh"
assert ZERO_TAX_LIMIT["new_regime"] == 12 * LAKH and ZERO_TAX_LIMIT["new_regime"] / 12 == LAKH and tax_free_vs_salary > 4   # "more than four times"
assert CONDITIONS[2025]["no_written_contract"] > 50                                                          # VI: "more than half ... no written contract"

# ---------------------------------------------------------------- the J enamel boards (chapter titles) and the U indicator boards (payoffs)
CHAPTERS = {1: ("I", "THREE WORLDS OF WORK", "100 WORKERS · 3 UNITS · NEVER ADDED"),
            2: ("II", "AVERAGE VS TYPICAL", "JOB GROUPS · THE MIDDLE ADULT · THE TOP TENTH"),
            3: ("III", "NOMINAL VS REAL", "PAY VS PRICES · 2022–2025 · SIX YEARS ON"),
            4: ("IV", "WHAT MOVES EARNINGS", "PLACE · JOB · GENDER · PAPERWORK · THE CODES"),
            5: ("V", "THE TAX MIRROR", "WHO FILES · THE TOP · THE ₹12 LAKH LINE"),
            6: ("VI", "QUESTIONS TO ASK", "FIVE QUESTIONS · THREE HABITS · NOT ADVICE")}
PAYOFF = {1: ("CLOSED · I · THREE WORLDS OF WORK", "3 WORLDS · 3 UNITS", "MONTH · 30 DAYS · DAY: NEVER ONE SCALE"),
          2: ("CLOSED · II · AVERAGE VS TYPICAL", "AVERAGE ≠ TYPICAL", "A FEW HIGH FIGURES LIFT IT"),
          3: ("CLOSED · III · NOMINAL VS REAL", "2022–24: PAY +11.1% · PRICES +10.9%", "REAL GAIN ABOUT 0.2% · COMPUTED"),
          4: ("CLOSED · IV · WHAT MOVES EARNINGS", "PLACE · JOB · HOURS · PAPERWORK", "THE CODES: A LETTER, A FLOOR"),
          5: ("CLOSED · V · THE TAX MIRROR", "RETURNS MIRROR THE FILERS", "₹12 LAKH ≈ 4.4× THE AVERAGE SALARY · COMPUTED"),
          6: ("CLOSED · VI · QUESTIONS TO ASK", "WHOSE? WHICH MEASURE? WHICH YEAR?", "ONE NUMBER NEVER COVERED ALL 100")}
assert round(tax_free_vs_salary, 1) == 4.4
LEGEND = ("THE PLATFORMS AT 7:40",
          f"{UNIT} (≈ {round(PER_FIGURE_LAKH)} LAKH) · BLUE SALARIED · TERRACOTTA SELF-EMPLOYED · GREEN CASUAL",
          "YELLOW = THE KEY FIGURE · EVERY FIGURE DATED AND SOURCED · " + EDUCATION)
