"""L024_inflation: every figure the film may show or say.

REMAKE of L006_inflation (owner order, 15 Dec 2026: no new research; owner order for this film, 20 Dec 2026: OLD
RESEARCH ONLY, do not update the CPI to a newer release). The constants, derived numbers, asserts and source comments
between the two ==== markers below are copied VERBATIM from pipeline/specs/L006_inflation.py (sources checked there on
2026-11-25); nothing is added there. Below the second marker: film-only checks (on-screen rounded forms, the bill unit,
labels, dates as the old spec states them): arithmetic on those same figures, every one asserted.
Importing this module re-runs every assert (and prints the old spec's one summary line).

DATING (keep it honest, as the old spec did): every figure is as of its own date (the CPI to Sept 2026, released
Oct 14, 2026; the FDIC rate of Nov 16, 2026; the Fed's range as of Nov 25, 2026, the day the old spec checked it).
There is NO 12-month CPI change for October 2026 (BLS did not collect October 2025 data during the 2025 lapse in
appropriations). The old spec noted the next CPI release (Dec 10, 2026) and the next Fed decision (Dec 9, 2026) as
coming AFTER it was written: the film never reports either, and says "as of" / "when these numbers were checked".

Old spec docstring (verbatim):

Long-form L006 (money math, USD): Inflation, explained: why your money quietly shrinks.

Sources (checked 2026-11-25):
  [CPI26] BLS, "Consumer Price Index - September 2026" (released Oct 14, 2026): all items +3.7% over 12 months
          (NSA); all items less food & energy +2.6%; energy +20.4%; food +2.5%; gasoline +34.2%.
  [CPI10] BLS, "Consumer Price Index - October 2026" (released Nov 10, 2026) + BLS notice "12-month changes
          for October 2026": "BLS did not collect survey data for October 2025 because of a lapse in
          appropriations", so no 12-month change for October 2026. Next release Dec 10, 2026.
  [IDX]   BLS series CUUR0000SA0 (CPI-U, US city average, NSA, 1982-84=100): Jun 2021 271.696,
          Jun 2022 296.311, Sep 2025 324.800, Sep 2026 336.940.
  [CPI22] BLS, "Consumer Price Index - June 2022" (Jul 13, 2022): all items +9.1% over 12 months, "the largest
          12-month increase since the period ending November 1981"; energy +41.6%; gasoline +59.9%.
  [MPLS]  Federal Reserve Bank of Minneapolis, "Consumer Price Index, 1913-" (annual averages from BLS):
          1913 9.9 ... 2025 321.9, and annual % changes 2015-2025.
  [FAQ]   BLS, CPI Questions and Answers: prices of "about 80,000 items each month"; "more than 200
          categories"; CPI-U covers "over 90 percent of the U.S. population"; weights from the Consumer
          Expenditure Surveys.
  [RI]    BLS, Relative importance of components in the CPI, December 2025 (CPI-U): shelter 35.625,
          food 13.698, energy 6.383 (shelter = rent + owners' equivalent rent; the broader Housing group is 44.469,
          not used).
  [FED]   FOMC, Statement on Longer-Run Goals and Monetary Policy Strategy (adopted effective Jan 24, 2012;
          reaffirmed effective Jan 27, 2026): 2% goal measured by the PCE price index; "The inflation rate
          over the longer run is primarily determined by monetary policy"; policy works "with a lag".
  [STL]   St. Louis Fed, Open Vault, "The Fed's Inflation Target: Why 2 Percent?" (Jan 16, 2019): measurement
          bias, room to cut interest rates, avoiding deflation; economists don't all agree.
  [FOMC]  FOMC statements: Mar 16, 2022 (raised to 1/4-1/2 percent, i.e. from 0-1/4); Jul 26, 2023
          (5-1/4 to 5-1/2 percent); Sep 18, 2024 (first cut, by 1/2 point to 4-3/4 to 5 percent); Dec 10, 2025
          (lowered to 3-1/2 to 3-3/4 percent); Sep 16, 2026 (raised by 1/4 point to 3-3/4 to 4 percent; "Inflation
          remains elevated"); Oct 28, 2026 (held at 3-3/4 to 4 percent). Next decision Dec 9, 2026 (after we publish).
  [RE]    BLS Real Earnings: Jun 2022 release (Jul 13, 2022) real average hourly earnings -3.6% (SA) Jun 2021 -
          Jun 2022 (Table A-1: average hourly earnings +5.1%, CPI-U SA +9.0%); Sep 2026 release (Oct 14, 2026): real AHE -0.7% Sep 2025 - Sep 2026; Table A-1: average
          hourly earnings +3.0%, CPI-U +3.7%.
  [FDIC]  FDIC national rates (Nov 16, 2026): savings 0.39%.
  [TD-I]  TreasuryDirect, I bonds: 5.51% for bonds issued Nov 1, 2026 - Apr 30, 2027, including a 1.40% fixed
          rate; 5.51% applies to a bond's first six months (the 1.40% fixed part lasts for its life, the inflation part
          resets every 6 months); up to $10,000 electronic per SSN per calendar year; cash in
          after 12 months; lose last 3 months of interest if cashed before 5 years; earns up to 30 years.
  [TD-T]  TreasuryDirect, TIPS: principal goes up with inflation (CPI) and down with deflation; fixed rate paid
          every six months on the adjusted principal; at maturity the greater of adjusted or original
          principal; terms 5, 10, 30 years.
Hypothetical (labelled on screen): $10,000 example, the 3.5% savings rate, the $2,000 fixed mortgage payment,
the 3% inflation used in the 20-year and mortgage illustrations.
Left out (not confirmed or not needed): money-supply growth figures, current high-yield savings rates.
"""

# ==================================================================== VERBATIM from pipeline/specs/L006_inflation.py
import json, math, os

# ---- [IDX] CPI-U index levels
CPI = {"2021-06": 271.696, "2022-06": 296.311, "2025-09": 324.800, "2026-09": 336.940}
YOY_SEP26 = 0.037                       # [CPI26] published, rounded
CORE_SEP26, ENERGY_SEP26, GAS_SEP26 = 0.026, 0.204, 0.342
YOY_JUN22, ENERGY_JUN22, GAS_JUN22 = 0.091, 0.416, 0.599   # [CPI22]
# ---- [MPLS] annual averages and annual inflation
ANNUAL_CPI = {1913: 9.9, 1930: 16.7, 1940: 14.0, 1950: 24.1, 1960: 29.6, 1970: 38.8, 1980: 82.4,
              1990: 130.7, 2000: 172.2, 2010: 218.1, 2025: 321.9}
ANNUAL_INF = {2015: 0.1, 2016: 1.3, 2017: 2.1, 2018: 2.4, 2019: 1.8, 2020: 1.2, 2021: 4.7, 2022: 8.0,
              2023: 4.1, 2024: 2.9, 2025: 2.6}
# ---- [FAQ] / [RI]
ITEMS_PRICED, CATEGORIES, POP_COVERED = 80_000, 200, 0.90
W_SHELTER, W_FOOD, W_ENERGY = 35.625, 13.698, 6.383
# ---- [FED] / [FOMC]
FED_TARGET = 0.02
RATE_2022_TOP_BEFORE, RATE_2023 = 0.0025, (0.0525, 0.055)
RATE_SEP24 = (0.0475, 0.05)                 # first cut, Sep 18, 2024
RATE_DEC25 = (0.035, 0.0375)                # after the Dec 10, 2025 cut
RATE_SEP26 = (0.0375, 0.04)                 # +1/4 point, Sep 16, 2026; held Oct 28, 2026
# ---- [RE]
REAL_AHE_JUN22, REAL_AHE_SEP26, AHE_SEP26 = -0.036, -0.007, 0.030
AHE_JUN22, CPI_SA_JUN22 = 0.051, 0.090      # [RE] Table A-1, Jun 2022 release (CPI-U seasonally adjusted)
# ---- [FDIC]
SAVINGS_AVG = 0.0039
# ---- [TD-I]
IBOND_RATE, IBOND_FIXED, IBOND_LIMIT = 0.0551, 0.0140, 10_000

# ---------------------------------------------------------------- derived (every spoken number asserted)
P = 10_000
r = CPI["2026-09"] / CPI["2025-09"]                      # price ratio over the latest year
assert abs(round((r - 1) * 100, 1) - YOY_SEP26 * 100) < 1e-9       # index ratio reproduces BLS's 3.7%
assert abs(round((CPI["2022-06"] / CPI["2021-06"] - 1) * 100, 1) - YOY_JUN22 * 100) < 1e-9   # and the 9.1% peak
assert 3.73 < (r - 1) * 100 < 3.75                       # "three point seven four percent"
cash_real = P / r
lost = P - cash_real
assert 359.5 < lost < 361                                # hook: "about three hundred and sixty dollars"
assert 9635 < cash_real < 9645                           # "about nine thousand six hundred and forty"
assert round(P * YOY_SEP26) == 370                             # "not three hundred and seventy"
sav_real = P * (1 + SAVINGS_AVG) / r
ex_rate = 0.035                                          # example rate, not a quote
ex_real = P * (1 + ex_rate) / r
assert 322 < P - sav_real < 323.5                        # "about three hundred and twenty-three"
assert 22 < P - ex_real < 23.5                           # "about twenty-three"
bite = P * (1 + ex_rate) - ex_real
assert 372.5 < bite < 373.5                              # "about three hundred and seventy-three"
assert 9976.5 < ex_real < 9977.5                         # "about nine thousand nine hundred and seventy-seven"
real_ret = (1 + ex_rate) / r - 1
assert -0.0025 < real_ret < -0.002

# long run
dollar_1913 = ANNUAL_CPI[2025] / ANNUAL_CPI[1913]
cagr = dollar_1913 ** (1 / (2025 - 1913)) - 1
cents_left = 100 / dollar_1913
assert 32.4 < dollar_1913 < 32.6                         # "about thirty-two dollars and fifty cents"
assert 0.031 < cagr < 0.033                              # "a little over three percent a year"
assert 2.95 < cents_left < 3.15                          # "about three cents"
assert 0.965 < 1 - 1 / dollar_1913 < 0.975               # "about ninety-seven percent"
assert (2022 + 5 / 12) - (1981 + 10 / 12) > 40           # Jun 2022 vs Nov 1981: "more than forty years"
assert max(ANNUAL_INF[y] for y in range(2015, 2021)) <= 2.4 and ANNUAL_INF[2022] == 8.0
assert sum(ANNUAL_INF[y] <= 2.1 for y in range(2015, 2021)) == 5   # "around two percent or less" (2018: 2.4)

# basket weights
w_other = 100 - W_SHELTER - W_FOOD - W_ENERGY
assert round(W_SHELTER) == 36 and round(W_FOOD) == 14 and round(W_ENERGY) == 6
assert round(ENERGY_JUN22 * 100) == 42 and round(GAS_JUN22 * 100) == 60
assert round(ENERGY_SEP26 * 100) == 20 and round(GAS_SEP26 * 100) == 34

# doubling times
dbl_2 = math.log(2) / math.log(1 + FED_TARGET)
dbl_37 = math.log(2) / math.log(1 + YOY_SEP26)
assert round(dbl_2) == 35 and round(dbl_37) == 19         # "about every thirty-five / nineteen years"

# wages
assert abs((1 + AHE_SEP26) / (1 + YOY_SEP26) - 1 - REAL_AHE_SEP26) < 0.001   # 3.0% vs 3.7% -> about -0.7%
assert abs((1 + AHE_JUN22) / (1 + CPI_SA_JUN22) - 1 - REAL_AHE_JUN22) < 0.001 # 5.1% vs 9.0% -> about -3.6%

# fixed-rate borrower (illustration, 3% a year)
PAY, INF_EX = 2000, 0.03
pay10, pay20 = PAY / (1 + INF_EX) ** 10, PAY / (1 + INF_EX) ** 20
assert 1485 < pay10 < 1492                               # "about fourteen hundred and ninety"
assert 1100 < pay20 < 1110                               # "about eleven hundred"

# 20 years at 3% inflation (illustration)
yrs = list(range(0, 21))
path = lambda rate: [P * ((1 + rate) / (1 + INF_EX)) ** n for n in yrs]
cash20, sav20, ex20 = path(0)[-1], path(SAVINGS_AVG)[-1], path(ex_rate)[-1]
assert 5500 < cash20 < 5560                              # "about five thousand five hundred"
assert 10900 < ex20 < 11100                              # "about eleven thousand"

assert RATE_SEP24[1] < RATE_2023[1] and RATE_DEC25[1] < RATE_SEP24[1]           # cuts in 2024 and 2025
assert abs(RATE_SEP26[0] - RATE_DEC25[0] - 0.0025) < 1e-9                       # "a quarter point"
# I bonds: the composite should sit above the fixed rate
assert IBOND_RATE > IBOND_FIXED
print(f"r={r:.5f} lost ${lost:.1f} sav ${P - sav_real:.1f} ex ${P - ex_real:.1f} bite ${bite:.1f} "
      f"1913 x{dollar_1913:.2f} cagr {cagr:.4f} dbl {dbl_2:.1f}/{dbl_37:.1f} pay {pay10:.0f}/{pay20:.0f} "
      f"20y {cash20:.0f}/{sav20:.0f}/{ex20:.0f}")
# ==================================================================== end of the verbatim block

# ==================================================================== film-only checks (stage 1, 20 Dec 2026)
# Arithmetic on the figures above only: on-screen rounded forms, the bill unit, dates and labels. Every one asserted.


def D(v, d=0):
    """$ with thousands commas: D(9639.7) -> '$9,640'"""
    return f"${v:,.{d}f}"


def PCT(v, d=1, sign=False):
    """0.037 -> '3.7%' ('+3.7%' with sign=True; '−' for negatives)"""
    s = f"{abs(v) * 100:.{d}f}%"
    return ("−" if v < 0 else ("+" if sign else "")) + s


# ---- the film's unit (second motif): ONE BILL = $100 of buying power (Sept 2025 prices)
BILL = 100
UNIT = "ONE BILL = $100"
N_BILLS = round(P / BILL)                                   # the drawer: 100 bills
LOST_BILLS = round(lost / BILL, 1)                          # 3.6 bills of buying power gone ("hollow")
KEPT_BILLS = round(cash_real / BILL, 1)                     # 96.4 bills still buy something
assert N_BILLS == 100 and LOST_BILLS == 3.6 and KEPT_BILLS == 96.4 and abs(LOST_BILLS + KEPT_BILLS - N_BILLS) < 1e-9

# ---- ch1: the drawer, the definition, the BLS basket, the index, the October gap
P_S = D(P)                                                  # "$10,000"
LOST_S = "−" + D(round(lost, -1))                           # "−$360"
KEPT_S = "≈ " + D(round(cash_real, -1))                     # "≈ $9,640"
YOY_S = PCT(YOY_SEP26)                                      # "3.7%"
YOY_PLUS = PCT(YOY_SEP26, sign=True)                        # "+3.7%"
R_S = f"{(r - 1) * 100:.2f}%"                               # "3.74%" (unrounded index ratio)
assert (P_S, LOST_S, KEPT_S, YOY_S, YOY_PLUS, R_S) == ("$10,000", "−$360", "≈ $9,640", "3.7%", "+3.7%", "3.74%")
PERIOD = "SEPT 2025 – SEPT 2026"
ITEMS_S, CATS_S, POP_S = "≈ 80,000", "200+", "90%+"
assert ITEMS_PRICED == 80_000 and CATEGORIES == 200 and POP_COVERED == 0.90
W_OTHER = round(w_other, 3)                                 # 44.294: everything else in the basket
WEIGHTS = [("SHELTER", W_SHELTER), ("FOOD", W_FOOD), ("ENERGY", W_ENERGY), ("EVERYTHING ELSE", W_OTHER)]
WEIGHTS_S = {k: f"{v:.0f}%" for k, v in WEIGHTS}            # 36% 14% 6% 44%
assert WEIGHTS_S == {"SHELTER": "36%", "FOOD": "14%", "ENERGY": "6%", "EVERYTHING ELSE": "44%"}
assert abs(sum(v for _, v in WEIGHTS) - 100) < 1e-6
IDX0_S, IDX1_S = f"{CPI['2025-09']:.1f}", f"{CPI['2026-09']:.1f}"     # "324.8", "336.9"
assert (IDX0_S, IDX1_S) == ("324.8", "336.9")
IDX_BASE = "CPI-U · US CITY AVERAGE · 1982–84 = 100"
CHECKED = "NOV 25, 2026"                                    # the day the old spec checked every figure
RELEASED = "OCT 14, 2026"                                   # the Sept 2026 CPI release [CPI26]
NOTICE = "NOV 10, 2026"                                     # the BLS notice on October 2026 [CPI10]
Q_NO_DATA = "BLS did not collect survey data for October 2025 because of a lapse in appropriations"   # [CPI10], its words
SRC_CPI = "BLS CPI, SEPT 2026 (RELEASED OCT 14, 2026)"
SRC_FAQ = "BLS, CPI QUESTIONS AND ANSWERS"
SRC_RI = "BLS, RELATIVE IMPORTANCE OF CPI COMPONENTS, DEC 2025"
EXAMPLE = "AN EXAMPLE ON REAL US PRICE DATA"

# ---- ch2: a century of prices
X1913_S = D(dollar_1913, 2)                                 # "$32.52" -> spoken / shown "$32.50"
X1913_SAY = "$32.50"
assert X1913_S == "$32.52" and abs(dollar_1913 - 32.5) < 0.05
YEARS_1913 = 2025 - 1913
assert YEARS_1913 == 112                                    # "a hundred and twelve years later"
CAGR_S = f"{cagr * 100:.1f}%"                               # "3.2%" ("a little over three percent")
CENTS_S = f"{cents_left:.0f}¢"                              # "3¢"
GONE_S = f"−{(1 - 1 / dollar_1913) * 100:.0f}%"             # "−97%"
assert (CAGR_S, CENTS_S, GONE_S) == ("3.2%", "3¢", "−97%")
CENTS_KEPT = round(cents_left, 1)                           # 3.1 of 100 cents
assert CENTS_KEPT == 3.1
ANNUAL_S = {y: f"{v:.1f}%" for y, v in ANNUAL_INF.items()}  # 2015 "0.1%" ... 2022 "8.0%"
PEAK_S = PCT(YOY_JUN22)                                     # "9.1%"
PEAK_SINCE = "NOV 1981"
WAGE22 = (PCT(AHE_JUN22, sign=True), PCT(CPI_SA_JUN22, sign=True), PCT(REAL_AHE_JUN22))   # +5.1% +9.0% −3.6%
assert PEAK_S == "9.1%" and WAGE22 == ("+5.1%", "+9.0%", "−3.6%")
GOAL_S, GOAL_SINCE, GOAL_REAFFIRMED = PCT(FED_TARGET, 0), "JAN 24, 2012", "JAN 27, 2026"
assert GOAL_S == "2%"

# ---- ch3: causes
SHOCK22 = (PCT(ENERGY_JUN22, 0, True), PCT(GAS_JUN22, 0, True))                 # +42% +60%
SHOCK26 = (PCT(ENERGY_SEP26, 1, True), PCT(GAS_SEP26, 1, True), PCT(CORE_SEP26, 1, True))   # +20.4% +34.2% +2.6%
assert SHOCK22 == ("+42%", "+60%") and SHOCK26 == ("+20.4%", "+34.2%", "+2.6%")
Q_FED = "The inflation rate over the longer run is primarily determined by monetary policy"    # [FED], its words

# ---- ch4: the Fed
RATES = [("MAR 2022", "0–¼%", "BEFORE THE FIRST HIKE"), ("JUL 2023", "5¼–5½%", "PEAK"), ("SEPT 2024", "4¾–5%", "FIRST CUT"),
         ("DEC 2025", "3½–3¾%", "AFTER THE CUTS"), ("SEPT 2026", "3¾–4%", "+¼ POINT"), ("OCT 2026", "3¾–4%", "HELD")]
assert RATE_2023 == (0.0525, 0.055) and RATE_SEP24 == (0.0475, 0.05) and RATE_DEC25 == (0.035, 0.0375) and RATE_SEP26 == (0.0375, 0.04)
assert RATE_2022_TOP_BEFORE == 0.0025
DBL_S = (f"{dbl_2:.0f}", f"{dbl_37:.0f}")                   # "35", "19" years
assert DBL_S == ("35", "19")
NOT_A_FORECAST = "IF IT STAYED THERE · SIMPLE MATH, NOT A FORECAST"

# ---- ch5: who wins, who loses; the formula; the drawer's math
SAV_S = f"{SAVINGS_AVG * 100:.2f}%"                         # "0.39%"
PAY_S, PAY10_S, PAY20_S = D(PAY), "≈ " + D(round(pay10, -1)), "≈ " + D(round(pay20, -2))   # $2,000 ≈ $1,490 ≈ $1,100
assert (SAV_S, PAY_S, PAY10_S, PAY20_S) == ("0.39%", "$2,000", "≈ $1,490", "≈ $1,100")
WAGE26 = (PCT(AHE_SEP26, sign=True), PCT(YOY_SEP26, sign=True), PCT(REAL_AHE_SEP26))     # +3.0% +3.7% −0.7%
assert WAGE26 == ("+3.0%", "+3.7%", "−0.7%")
NOT_370 = "−" + D(round(P * YOY_SEP26))                     # "−$370" (the wrong shortcut)
DIV_S = f"{P_S} ÷ {r:.4f} ≈ {D(round(cash_real, -1))}"      # "$10,000 ÷ 1.0374 ≈ $9,640"
assert NOT_370 == "−$370" and DIV_S == "$10,000 ÷ 1.0374 ≈ $9,640"

# ---- ch6: three homes, twenty years, the moves
HOMES = [("CASH", "0%", "−" + D(round(lost))), ("AVERAGE SAVINGS", SAV_S, "−" + D(round(P - sav_real))),
         ("EXAMPLE RATE", f"{ex_rate * 100:.1f}%", "−" + D(round(P - ex_real)))]
assert [h[2] for h in HOMES] == ["−$360", "−$323", "−$23"]
WATERFALL = (P_S, "+" + D(P * ex_rate), "−" + D(round(bite)), D(round(ex_real)))   # $10,000 +$350 −$373 $9,977
assert WATERFALL == ("$10,000", "+$350", "−$373", "$9,977")
Y20 = ("≈ " + D(round(cash20, -2)), "≈ " + D(round(ex20, -3)))   # ≈ $5,500 / ≈ $11,000
assert Y20 == ("≈ $5,500", "≈ $11,000")
IBOND = (PCT(IBOND_RATE, 2), PCT(IBOND_FIXED, 2), D(IBOND_LIMIT))   # 5.51% 1.40% $10,000
assert IBOND == ("5.51%", "1.40%", "$10,000")

# ---- the chapters: the medallion where each starts (numeral, title, years) and the payoff struck where it ends
CHAPTERS = {1: ("I", "THE QUIET LOSS", "2025–2026"),
            2: ("II", "A CENTURY OF PRICES", "1913–2022"),
            3: ("III", "WHAT CAUSES IT", "2022–2026"),
            4: ("IV", "THE FED'S BRAKE", "2012–2026"),
            5: ("V", "WHO WINS, WHO LOSES", "SEPT–NOV 2026"),
            6: ("VI", "WHAT YOU CAN DO", "FOUR MOVES")}
PAYOFF = {1: ("I · THE QUIET LOSS", "THE DRAWER, ONE YEAR", f"{LOST_S} · NO BILL TAKEN"),
          2: ("II · A CENTURY OF PRICES", "A 1913 DOLLAR", f"≈ {CENTS_S} OF BUYING POWER"),
          3: ("III · WHAT CAUSES IT", "DEMAND · SUPPLY · CREDIT", "+ EXPECTATIONS"),
          4: ("IV · THE FED'S BRAKE", f"GOAL {GOAL_S}", "RATES 3¾–4% · NOV 25, 2026"),
          5: ("V · WHO WINS, WHO LOSES", "REAL RETURN", "≈ RATE − INFLATION"),
          6: ("VI · WHAT YOU CAN DO", "KEEP PACE", "MEASURE IT")}
DISCLAIMER = "DATA: BLS, FEDERAL RESERVE, FDIC, TREASURYDIRECT · EXAMPLES LABELLED · EDUCATION, NOT ADVICE"
DOLLAR_NOW_S = f"≈ {100 / r:.0f}¢"                          # what $1 buys after the year, in Sept 2025 prices: "≈ 96¢"
assert DOLLAR_NOW_S == "≈ 96¢" and abs(100 / r * 100 - cash_real) < 1e-6
LOST_PCT_S = f"{lost / P * 100:.1f}%"                       # "3.6%": the buying power lost (not 3.7%: see ch5's drawer math)
assert LOST_PCT_S == "3.6%"

# ==================================================================== film-only checks (stage 2, 21 Dec 2026)
# Arithmetic on the verbatim figures above only (on-screen forms for chapters 2 and 3). Every one asserted.

# ---- ch2 A: the price of $1 of 1913 goods in each listed year (CPI-U annual averages ÷ the 1913 average)
PATH_1913 = [(y, ANNUAL_CPI[y] / ANNUAL_CPI[1913]) for y in sorted(ANNUAL_CPI)]
assert PATH_1913[0] == (1913, 1.0) and PATH_1913[-1][0] == 2025 and abs(PATH_1913[-1][1] - dollar_1913) < 1e-12
IDX1913_S, IDX2025_S = f"{ANNUAL_CPI[1913]:.1f}", f"{ANNUAL_CPI[2025]:.1f}"
assert (IDX1913_S, IDX2025_S) == ("9.9", "321.9")
YEARS_S = f"{YEARS_1913} YEARS"                                       # "112 YEARS"
assert YEARS_S == "112 YEARS"
SRC_MPLS = "FEDERAL RESERVE BANK OF MINNEAPOLIS, CONSUMER PRICE INDEX, 1913– (BLS ANNUAL AVERAGES)"
# ---- ch2 B: the 1913 dollar as 100 cents
CAGR_SAY = "≈ " + CAGR_S                                              # "≈ 3.2%" ("a little over three percent")
assert CAGR_SAY == "≈ 3.2%" and 3.0 < cagr * 100 < 3.3
CENTS_SAY = "≈ " + CENTS_S                                            # "≈ 3¢"
# ---- ch2 C / D: the annual figures and the goal
LOW_N = sum(ANNUAL_INF[y] <= 2.1 for y in range(2015, 2021))
LOW_S = f"{LOW_N} OF 6 YEARS: 2.1% OR LESS"
assert LOW_N == 5 and LOW_S == "5 OF 6 YEARS: 2.1% OR LESS"
assert ANNUAL_S[2021] == "4.7%" and ANNUAL_S[2022] == "8.0%"
# ---- ch2 E: the peak, from the index levels
IDX_JUN21_S, IDX_JUN22_S = f"{CPI['2021-06']:.1f}", f"{CPI['2022-06']:.1f}"
assert (IDX_JUN21_S, IDX_JUN22_S) == ("271.7", "296.3")
PEAK_PLUS = "+" + PEAK_S                                              # "+9.1%"
PEAK_GAP = (2022 + 5 / 12) - (1981 + 10 / 12)                         # Nov 1981 to June 2022, in years
PEAK_GAP_S = f"{int(PEAK_GAP)}+ YEARS"                                # "40+ YEARS" ("more than forty years")
assert 40 < PEAK_GAP < 41 and PEAK_GAP_S == "40+ YEARS"
SRC_CPI22 = "BLS CPI, JUNE 2022 (RELEASED JULY 13, 2022) · SERIES CUUR0000SA0"
# ---- ch2 F: pay vs prices, 12 months to June 2022 (the rises / fall the tags show, in % points)
WAGE22_V = (AHE_JUN22 * 100, CPI_SA_JUN22 * 100, REAL_AHE_JUN22 * 100)   # 5.1, 9.0, -3.6
assert [round(v, 1) for v in WAGE22_V] == [5.1, 9.0, -3.6]
SRC_RE22 = "BLS REAL EARNINGS, JUNE 2022 (RELEASED JULY 13, 2022)"

# ---- ch3: the engines' figures
SHOCK22_V = (ENERGY_JUN22 * 100, GAS_JUN22 * 100)                     # 41.6, 59.9 (shown rounded: +42%, +60%)
SHOCK26_V = (ENERGY_SEP26 * 100, GAS_SEP26 * 100, YOY_SEP26 * 100, CORE_SEP26 * 100)   # 20.4 34.2 3.7 2.6
assert [round(v) for v in SHOCK22_V] == [42, 60] and [round(v, 1) for v in SHOCK26_V] == [20.4, 34.2, 3.7, 2.6]
SRC_SHOCK22 = "BLS CPI, JUNE 2022 (RELEASED JULY 13, 2022)"
SRC_FED = "FOMC, STATEMENT ON LONGER-RUN GOALS AND MONETARY POLICY STRATEGY"
Q_FED_KICKER = f"FOMC · LONGER-RUN GOALS · REAFFIRMED {GOAL_REAFFIRMED} · TYPESET EXCERPT"
Q_FED_MARK = "primarily determined by monetary policy"
assert Q_FED_MARK in Q_FED

# ==================================================================== film-only checks (stage 3, 21 Dec 2026)
# Arithmetic on the verbatim figures above only (on-screen forms for chapters 4 and 5). Every one asserted.

# ---- ch4 A: the goal and its measure
SRC_GOAL = SRC_FED + " · ADOPTED " + GOAL_SINCE
# ---- ch4 B: why 2% and not 0% (the St. Louis Fed's three reasons; no figures)
SRC_STL = "FEDERAL RESERVE BANK OF ST. LOUIS, OPEN VAULT BLOG, JAN 16, 2019"
STL_TITLE = "THE FED'S INFLATION TARGET: WHY 2 PERCENT?"                     # the post's title [STL]
# ---- ch4 C / D: the key rate's target range at the dated decisions (in % points; the chart's bands)
_pts = lambda rg: (round(rg[0] * 100, 4), round(rg[1] * 100, 4))           # noqa: E731  (fractions -> % points)
RATE_BANDS = [("MAR 2022", _pts((0.0, RATE_2022_TOP_BEFORE)), RATES[0][1], "BEFORE THE FIRST HIKE"),
              ("JUL 2023", _pts(RATE_2023), RATES[1][1], "PEAK"),
              ("SEPT 2024", _pts(RATE_SEP24), RATES[2][1], "FIRST CUT"),
              ("DEC 2025", _pts(RATE_DEC25), RATES[3][1], "AFTER THE CUTS")]
RATE_MONTHS = {"MAR 2022": 0, "JUL 2023": 16, "SEPT 2024": 30, "DEC 2025": 45, "SEPT 2026": 54, "OCT 2026": 55}   # months after Mar 2022
_MON = {"MAR": 3, "JUL": 7, "SEPT": 9, "OCT": 10, "DEC": 12}
assert all(v == (int(k.split()[1]) - 2022) * 12 + _MON[k.split()[0]] - 3 for k, v in RATE_MONTHS.items())
for (_d, (_lo, _hi), _s, _n) in RATE_BANDS:
    assert abs(_hi - _lo - 0.25) < 1e-9, _d                                   # every range is a quarter point wide
assert [b[2] for b in RATE_BANDS] == ["0–¼%", "5¼–5½%", "4¾–5%", "3½–3¾%"]
assert RATE_BANDS[1][1] == (5.25, 5.5) and RATE_BANDS[2][1] == (4.75, 5.0) and RATE_BANDS[3][1] == (3.5, 3.75)
RATE_NOW = _pts(RATE_SEP26)                      # 3.75 .. 4.0
RATE_NOW_S = RATES[4][1]                                                      # "3¾–4%"
assert RATE_NOW == (3.75, 4.0) and RATE_NOW_S == "3¾–4%" and RATES[5][1] == RATE_NOW_S          # held Oct 28, 2026
STEP_S = "+¼ POINT"
assert abs(RATE_NOW[0] - RATE_BANDS[3][1][0] - 0.25) < 1e-9                  # Dec 2025 -> Sept 2026: a quarter point up
RATE_RAISED, RATE_HELD = "SEPT 16, 2026", "OCT 28, 2026"
Q_ELEVATED = "Inflation remains elevated"                                     # [FOMC] Sep 16, 2026 statement, its words
SRC_FOMC = "FOMC STATEMENTS: MAR 16, 2022 · JUL 26, 2023 · SEPT 18, 2024 · DEC 10, 2025"
SRC_FOMC26 = "FOMC STATEMENTS: SEPT 16, 2026 · OCT 28, 2026 · TARGET RANGE OF THE KEY RATE"
# ---- ch4 F: doubling times (the voice's "about every thirty-five / nineteen years")
DBL_V = (dbl_2, dbl_37)                                                       # 35.0 and 19.1 years
DBL_YRS_S = (f"≈ {DBL_S[0]} YEARS", f"≈ {DBL_S[1]} YEARS")
assert DBL_YRS_S == ("≈ 35 YEARS", "≈ 19 YEARS") and abs(dbl_2 - 35.0) < 0.1 and abs(dbl_37 - 19.1) < 0.1
assert abs((1 + FED_TARGET) ** dbl_2 - 2) < 1e-9 and abs((1 + YOY_SEP26) ** dbl_37 - 2) < 1e-9
DBL_MATH = "YEARS TO DOUBLE = LN 2 ÷ LN (1 + RATE)"
NOT_FORECAST_S = NOT_A_FORECAST.split(" · ")[1]                               # "SIMPLE MATH, NOT A FORECAST"
assert NOT_FORECAST_S == "SIMPLE MATH, NOT A FORECAST"

# ---- ch5 A: cash savers (the rates per year, % points: cash 0, the FDIC average 0.39, prices 3.7)
SAV_V = SAVINGS_AVG * 100
assert abs(SAV_V - 0.39) < 1e-9 and SAV_S == "0.39%" and SAV_V < YOY_SEP26 * 100
SRC_FDIC = "FDIC NATIONAL RATES, NOV 16, 2026 (SAVINGS)"
# ---- ch5 B: the $2,000 payment as 20 bills; what it is worth in today's prices after 10 / 20 years (3% assumed)
PAY_BILLS = PAY / BILL                                                        # 20 bills
PAY10_BILLS, PAY20_BILLS = pay10 / BILL, pay20 / BILL                         # 14.88 and 11.07 bills
assert PAY_BILLS == 20 and 14.8 < PAY10_BILLS < 14.95 and 11.0 < PAY20_BILLS < 11.1
ASSUMED_S = f"ASSUMED: {INF_EX * 100:.0f}% INFLATION"                         # "ASSUMED: 3% INFLATION"
assert ASSUMED_S == "ASSUMED: 3% INFLATION"
# ---- ch5 D: pay vs prices, 12 months to Sept 2026 (the tags move by these % points)
WAGE26_V = (AHE_SEP26 * 100, YOY_SEP26 * 100, REAL_AHE_SEP26 * 100)           # 3.0, 3.7, -0.7
assert [round(v, 1) for v in WAGE26_V] == [3.0, 3.7, -0.7]
SRC_RE26 = "BLS REAL EARNINGS, SEPT 2026 (RELEASED OCT 14, 2026)"
# ---- ch5 F: the formula and the drawer's math
R_PLUS = "+" + R_S                                                            # "+3.74%" (the unrounded index ratio)
R4_S = f"{r:.4f}"                                                             # "1.0374"
assert R_PLUS == "+3.74%" and R4_S == "1.0374" and DIV_S == f"{P_S} ÷ {R4_S} ≈ {KEPT_S[2:]}"
EXACT_V = (1 / r - 1) * 100                                                   # -3.6 %: the real return of cash, exact
SHORT_V = (0 - YOY_SEP26) * 100                                               # -3.7 %: the shortcut (rate 0 minus inflation)
assert round(EXACT_V, 1) == -3.6 and round(SHORT_V, 1) == -3.7
assert round(P * -EXACT_V / 100, -1) == 360 and round(P * -SHORT_V / 100) == 370      # -$360 (the drawer) vs -$370
IDX_STEP_S = f"{IDX0_S} TO {IDX1_S}  ·  ×{R4_S}"                              # "324.8 TO 336.9 · ×1.0374"

# ==================================================================== film-only checks (stage 4, 21 Dec 2026)
# Arithmetic on the verbatim figures above only (on-screen forms for chapter 6 and the finale). Every one asserted.

# ---- ch6 A: the same $10,000 in three homes for the same year (buying power lost, in Sept 2025 prices; bills of $100)
HOMES_LOST_V = (lost, P - sav_real, P - ex_real)                              # 360.3, 322.7, 22.9 dollars
HOMES_LOST_BILLS = tuple(v / BILL for v in HOMES_LOST_V)                      # 3.60, 3.23, 0.23 bills go hollow
assert [round(v, 2) for v in HOMES_LOST_BILLS] == [3.6, 3.23, 0.23]
assert [h[2] for h in HOMES] == ["−" + D(round(v)) for v in HOMES_LOST_V]
EX_RATE_S = f"{ex_rate * 100:.1f}%"                                           # "3.5%" (an example rate, not a quote)
assert EX_RATE_S == "3.5%" == HOMES[2][1] and HOMES[1][1] == SAV_S and HOMES[0][1] == "0%"
assert ex_rate * 100 < (r - 1) * 100                                          # 3.5% < 3.74%: even the example loses a little
# ---- ch6 B: twenty years at the assumed 3% inflation: what the $10,000 buys, in today's prices (bills of $100)
Y20_BILLS = (round(cash20 / BILL), int(round(ex20 / BILL, -1)))                    # 55 (≈ $5,500) and 110 (≈ $11,000) bills
assert Y20_BILLS == (55, 110) and Y20 == ("≈ " + D(Y20_BILLS[0] * BILL), "≈ " + D(Y20_BILLS[1] * BILL))
Y20_PATH = {"CASH": [v / BILL for v in path(0)], "EXAMPLE": [v / BILL for v in path(ex_rate)]}   # bills, year 0 .. 20
assert len(Y20_PATH["CASH"]) == 21 and abs(Y20_PATH["CASH"][0] - 100) < 1e-9 and abs(Y20_PATH["CASH"][-1] * BILL - cash20) < 1e-6
assert abs(Y20_PATH["EXAMPLE"][-1] * BILL - ex20) < 1e-6 and all(a_ < b_ for a_, b_ in zip(Y20_PATH["EXAMPLE"], Y20_PATH["EXAMPLE"][1:]))
assert abs(P * (1 + ex_rate) ** 20 / (1 + INF_EX) ** 20 - ex20) < 1e-6 and abs(P / (1 + INF_EX) ** 20 - cash20) < 1e-6
# ---- ch6 C: move 1, the emergency fund: the FDIC national average (as of Nov 16, 2026) is the only rate shown
SRC_FDIC_AVG = "FDIC NATIONAL RATES, NOV 16, 2026"
# ---- ch6 D: move 2, TIPS (no figures: how they work, per TreasuryDirect [TD-T])
TIPS_TERMS = "5, 10 OR 30 YEARS"                                              # [TD-T] terms
SRC_TIPS = "TREASURYDIRECT, TIPS"
# ---- ch6 E: move 2, I bonds [TD-I]
IBOND_V = (IBOND_RATE * 100, IBOND_FIXED * 100)                               # 5.51, 1.40
IBOND_FIXED_SHARE = IBOND_FIXED / IBOND_RATE                                  # the fixed part's share of the bar (a picture)
assert IBOND == ("5.51%", "1.40%", "$10,000") and 0.25 < IBOND_FIXED_SHARE < 0.26
IBOND_ISSUED = "NOV 2026 – APR 2027"                                          # bonds issued Nov 1, 2026 - Apr 30, 2027
IBOND_HOLD_S, IBOND_EARLY_S, IBOND_PENALTY_S = "12 MONTHS", "5 YEARS", "−3 MONTHS' INTEREST"   # [TD-I]
SRC_IBOND = "TREASURYDIRECT, I BONDS · RATE FOR BONDS ISSUED NOV 1, 2026 – APR 30, 2027"
# ---- ch6 F: move 4, a 3% raise in a year when prices rise 3.7% (the old spec's Sept 2026 pay and prices: [RE], [CPI26])
RAISE_EX = (PCT(AHE_SEP26, 0, True), YOY_PLUS, PCT((1 + AHE_SEP26) / (1 + YOY_SEP26) - 1))     # "+3%", "+3.7%", "−0.7%"
RAISE_V = (AHE_SEP26 * 100, YOY_SEP26 * 100, ((1 + AHE_SEP26) / (1 + YOY_SEP26) - 1) * 100)   # 3.0, 3.7, -0.675
assert RAISE_EX == ("+3%", "+3.7%", "−0.7%") and RAISE_EX[2] == WAGE26[2] and round(RAISE_V[2], 1) == -0.7
RAISE_MATH = "1.03 ÷ 1.037 − 1 ≈ −0.7%"
assert abs(1.03 / 1.037 - 1 - RAISE_V[2] / 100) < 1e-12
# ---- the finale: the drawer's year as a share of the whole coin (the hollow wedge) and its figure
FINALE_SHARE = lost / P                                                       # 0.036: the share of buying power gone
assert abs(FINALE_SHARE * 100 - float(LOST_PCT_S[:-1])) < 0.05 and LOST_S == "−$360"
# ---- the hallmark struck after chapter 6 (stage 1's wording "MEASURE IT" made precise)
PAYOFF[6] = ("VI · WHAT YOU CAN DO", "KEEP PACE", "MEASURE IT AGAINST PRICES")
