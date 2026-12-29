"""177_step_up_sip_10_percent: every figure the film may say or show (NEW topic, checked 28 Dec 2026).

THE STORY (illustrative maths, not a forecast): the same SIP of Rs 10,000 a month for 20 years at an assumed 12% a
year, taken as 1% a month with each payment at the end of the month. Kept flat, it puts in Rs 24 lakh and grows to
about Rs 98.9 lakh (Rs 98,92,554). Raised by 10% every year (Rs 11,000 a month in year 2, Rs 12,100 in year 3 ...
Rs 61,159 in year 20) it puts in about Rs 68.7 lakh and grows to about Rs 1.97 crore (Rs 1,96,91,798). A flat SIP
would need about 17% a year (1.41% a month) to reach the same Rs 1.97 crore. Lesson: tie your SIP to your salary;
the maths is illustrative and returns are not guaranteed.

SOURCES (opened and read 28 Dec 2026)
  0. OWN CALCULATION (the researcher's leads, re-done here with exact fractions; every figure is asserted below):
       flat     FV = 10,000 x ((1.01^240 - 1) / 0.01)                        = 98,92,553.65
       step-up  FV = sum_{k=0..19} 10,000 x 1.1^k x a12 x 1.01^(12 x (19-k)),  a12 = (1.01^12 - 1) / 0.01 = 12.6825
                                                                              = 1,96,91,797.51
                invested = 1,20,000 x sum_{k=0..19} 1.1^k = 1,20,000 x 57.275 = 68,73,000 (68,72,999.94)
       A month-by-month loop (balance x 1.01 + that month's SIP, the SIP x 1.1 every 12 months) gives the same two
       values to the paisa (asserted).
       Leads checked: 'about Rs 98.9 lakh; invested Rs 24 lakh' CONFIRMED; 'about Rs 1.97 crore; invested about
       Rs 68.7 lakh' CONFIRMED (both under the lead's stated convention: 12% a year as 1% a month, end-of-month
       payments). Added (computed here): Rs 11,000 / Rs 12,100 / Rs 61,159 a month in years 2 / 3 / 20; the flat rate
       that matches the step-up result, 1.4093% a month = 16.9% a year (shown as about 17%).
  1. AMFI (Association of Mutual Funds in India), Mutual Funds Sahi Hai: Step-Up SIP Calculator (page (c) 2025, its
     images dated 2025-08): https://www.mutualfundssahihai.com/calculators/step-up-sip-calculator
       "A Step-Up SIP involves gradually increasing mutual fund investments over time."
       Worked example: "Initial Investment Amount: Rs. 5,000", "Increase Rate: 10%", "Investment Period: 10 Years",
       "Expected Rate of Return: 12%" -> "Invested Amount: Rs. 9,56,245", "Total Value: Rs. 16,87,163".
       "Mutual Funds do not have a fixed rate of return and it is not possible to predict the rate of return."
       "Past performance may or may not be sustained in future and is not a guarantee of any future returns."
       METHOD CHECK (asserted below): the same maths with 1% a month and the yearly 10% raise gives AMFI's invested
       Rs 9,56,245 exactly, and its Rs 16,87,163 when each payment is made at the START of the month. This film keeps
       the lead's END-of-month payments (said small on screen and in the description); at the start of the month
       the two results would be Rs 99.9 lakh and Rs 1.99 crore (same story; noted in the description).
"""
from fractions import Fraction as Fr

# ------------------------------------------------------------------ sources
OWN_NAME = "Own calculation (monthly compounding, 1% a month, payments at month-end)"
OWN_URL = "n/a"
OWN_PUB = "28 Dec 2026"
AMFI_NAME = "AMFI, Mutual Funds Sahi Hai: Step-Up SIP Calculator"
AMFI_URL = "https://www.mutualfundssahihai.com/calculators/step-up-sip-calculator"
AMFI_PUB = "2025"

# ------------------------------------------------------------------ the assumptions (illustration)
SIP0 = 10_000                      # Rs a month, year 1 (the lead)
STEP = Fr(1, 10)                   # +10% every year (the lead)
YEARS = 20                         # (the lead)
MONTHS = 12 * YEARS
RATE_YR_PCT = 12                   # assumed, a year (the lead)
I_M = Fr(RATE_YR_PCT, 100) / 12    # taken as 1% a month (the lead)
assert MONTHS == 240 and I_M == Fr(1, 100)

# ------------------------------------------------------------------ (0) flat SIP
A240 = ((1 + I_M) ** MONTHS - 1) / I_M
FLAT_FV = SIP0 * A240                                   # Rs 98,92,553.65
FLAT_IN = SIP0 * MONTHS                                 # Rs 24,00,000
assert FLAT_IN == 2_400_000
assert 9_892_553 < FLAT_FV < 9_892_554
FLAT_FV_LAKH = FLAT_FV / 100_000                        # 98.93
assert round(float(FLAT_FV_LAKH), 1) == 98.9            # "about ninety-eight point nine lakh"
assert round(float(FLAT_FV_LAKH)) == 99                 # the hook and the title: "ninety-nine lakh"

# ------------------------------------------------------------------ (0) step-up SIP
A12 = ((1 + I_M) ** 12 - 1) / I_M                       # 12.6825: a year of month-end payments, valued at year end
G12 = (1 + I_M) ** 12                                   # 1.126825
assert round(float(A12), 4) == 12.6825 and round(float(G12), 6) == 1.126825
SIP_BY_YEAR = [SIP0 * (1 + STEP) ** k for k in range(YEARS)]          # Rs a month in year 1 ... year 20
STEP_FV = sum(SIP_BY_YEAR[k] * A12 * G12 ** (YEARS - 1 - k) for k in range(YEARS))
STEP_IN = sum(12 * s for s in SIP_BY_YEAR)
assert 19_691_797 < STEP_FV < 19_691_798
assert abs(STEP_IN - 12 * SIP0 * Fr(57275, 1000)) < 1 and 6_872_999 < STEP_IN < 6_873_000
STEP_FV_CR = STEP_FV / 10_000_000                       # 1.9692
assert round(float(STEP_FV_CR), 2) == 1.97              # "one point nine seven crore"
STEP_IN_LAKH = STEP_IN / 100_000                        # 68.73
assert round(float(STEP_IN_LAKH), 1) == 68.7            # "about sixty-eight point seven lakh"
assert SIP_BY_YEAR[1] == 11_000 and SIP_BY_YEAR[2] == 12_100           # "eleven thousand", "twelve thousand one hundred"
SIP_Y20 = SIP_BY_YEAR[-1]                               # Rs 61,159.09
assert round(float(SIP_Y20)) == 61_159 and int(float(SIP_Y20) / 1000) == 61   # "about sixty-one thousand a month"

# the same two results month by month (a different route to the same numbers)
_bal_f = _bal_s = Fr(0)
_sip = Fr(SIP0)
for _m in range(MONTHS):
    if _m and _m % 12 == 0:
        _sip *= 1 + STEP
    _bal_f = _bal_f * (1 + I_M) + SIP0
    _bal_s = _bal_s * (1 + I_M) + _sip
assert _bal_f == FLAT_FV and _bal_s == STEP_FV

# ------------------------------------------------------------------ (0) the comparison
RATIO = STEP_FV / FLAT_FV                               # 1.99
assert Fr(195, 100) < RATIO < 2                         # "nearly 2x" (not shown as a figure)


def _flat_fv(i):
    return SIP0 * ((1 + i) ** MONTHS - 1) / i


_lo, _hi = 0.010, 0.020
for _ in range(80):
    _mid = (_lo + _hi) / 2
    if _flat_fv(_mid) < float(STEP_FV):
        _lo = _mid
    else:
        _hi = _mid
MATCH_I_M = _mid                                        # 1.4093% a month
MATCH_YR_PCT = MATCH_I_M * 12 * 100                     # 16.91% a year, same convention as 12% = 1% a month
assert 16.5 < MATCH_YR_PCT < 17.5 and round(MATCH_YR_PCT) == 17       # "about seventeen percent a year"
assert abs(_flat_fv(MATCH_I_M) - float(STEP_FV)) < 1

# ------------------------------------------------------------------ (1) AMFI's worked example: the method agrees
_amfi_in = sum(5000 * 12 * (1 + STEP) ** k for k in range(10))
assert round(float(_amfi_in)) == 956_245                 # "Invested Amount: Rs. 9,56,245"
_amfi_fv_start = sum(5000 * (1 + STEP) ** k * A12 * (1 + I_M) * G12 ** (9 - k) for k in range(10))
assert round(float(_amfi_fv_start)) == 1_687_163         # "Total Value: Rs. 16,87,163" (payments at month START)
FLAT_FV_START = FLAT_FV * (1 + I_M)                     # 99.9 lakh, if paid at the start of each month
STEP_FV_START = STEP_FV * (1 + I_M)                     # 1.99 crore
assert round(float(FLAT_FV_START) / 1e5, 1) == 99.9 and round(float(STEP_FV_START) / 1e7, 2) == 1.99

# ------------------------------------------------------------------ the true-scale blocks: 1 block = Rs 1 lakh
BLOCK = 100_000
BLK_FLAT_IN = Fr(FLAT_IN, BLOCK)                        # 24 plain blocks
BLK_FLAT = FLAT_FV / BLOCK                              # 98.93 blocks: 24 plain + 74.93 gold
BLK_STEP_IN = STEP_IN / BLOCK                           # 68.73 plain blocks
BLK_STEP = STEP_FV / BLOCK                              # 196.92 blocks: 68.73 plain + 128.19 gold
PER_COURSE = 6                                          # 6 blocks a course (running bond) = Rs 6 lakh a course
assert BLK_FLAT_IN == 24 and int(BLK_FLAT) == 98 and int(BLK_STEP_IN) == 68 and int(BLK_STEP) == 196
GROW_FLAT_LAKH = (FLAT_FV - FLAT_IN) / 100_000          # 74.93
GROW_STEP_LAKH = (STEP_FV - STEP_IN) / 100_000          # 128.19
assert round(float(GROW_FLAT_LAKH), 1) == 74.9 and round(float(GROW_STEP_LAKH), 1) == 128.2
# the stair: step k's top is at SIP_BY_YEAR[k] (true scale, 0 at the floor)
STAIR_TOP = float(SIP_BY_YEAR[-1] / SIP0)               # 6.116 x the first step
assert 6.1 < STAIR_TOP < 6.12


# ------------------------------------------------------------------ number formats
def inr(n):
    """Indian digit grouping: 6873000 -> '68,73,000'."""
    s = str(int(round(float(n))))
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:])
        head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts) + "," + tail


R = "\u20b9"
DOT = " \u00b7 "
assert inr(FLAT_FV) == "98,92,554" and inr(STEP_FV) == "1,96,91,798" and inr(STEP_IN) == "68,73,000"
assert inr(SIP_Y20) == "61,159" and inr(10_000) == "10,000"

# ------------------------------------------------------------------ every string on screen
# A  the hook (frame 0)
A_HEAD = f"SAME SIP: {R}{inr(SIP0)} A MONTH, {YEARS} YEARS"
A_Q = "WHAT CHANGED?"
A_BIG1 = f"{R}{float(STEP_FV_CR):.2f} CRORE"            # ₹1.97 CRORE
A_OR = "OR"
A_BIG2 = f"{R}{round(float(FLAT_FV_LAKH))} LAKH"        # ₹99 LAKH
A_TAG1 = f"+{int(STEP * 100)}% EACH YEAR"              # line 2
A_TAG2 = "NEVER RAISED"
A_SRC = "ILLUSTRATION" + DOT + f"{RATE_YR_PCT}% A YEAR ASSUMED"
assert A_BIG1 == "\u20b91.97 CRORE" and A_BIG2 == "\u20b999 LAKH"

# B  the assumptions (line 3)
B_HEAD = "THE MATHS"
B_YEARS = f"{YEARS} YEARS"
B_RATE = f"{RATE_YR_PCT}% YEARLY RETURN"
B_ASSUMED = "ASSUMED"
B_NOTE1 = f"TAKEN AS {int(I_M * 100)}% A MONTH" + DOT + "PAID AT MONTH-END"
B_NOTE2 = "REAL RETURNS VARY" + DOT + "NOT GUARANTEED"

# S  the stair (lines 4, 6, 7): one step per year, its height = that year's monthly SIP
S_HEAD = "MONTHLY SIP, YEAR BY YEAR"
S_KEY = "STEP HEIGHT = THAT YEAR'S MONTHLY SIP"
S_FLAT = f"FLAT: {R}{inr(SIP0)} EVERY MONTH"
S_FLAT_BASE = f"FLAT {R}{inr(SIP0)}"
S_FLAT_IN = f"{R}{inr(SIP0)} \u00d7 {MONTHS} MONTHS"
S_FLAT_IN2 = f"= {R}{inr(FLAT_IN // 100_000)} LAKH PUT IN"
S_Y = [f"YR {k + 1}" for k in range(YEARS)]
S_AMT = [f"{R}{inr(s)}" for s in SIP_BY_YEAR]          # ₹10,000 ₹11,000 ₹12,100 ... ₹61,159
assert S_AMT[0] == "\u20b910,000" and S_AMT[1] == "\u20b911,000" and S_AMT[2] == "\u20b912,100"
assert S_AMT[-1] == "\u20b961,159"
S_STEPUP = f"STEP-UP: +{int(STEP * 100)}% EACH YEAR"
S_TOP_SUB = "A MONTH IN YEAR 20"

# P  the two pillars (lines 5, 8, 9, 10): 1 block = ₹1 lakh
P_KEY = f"1 BLOCK = {R}1 LAKH"
P_FLAT = "FLAT SIP"
P_STEP = "STEP-UP SIP"
P_FLAT_FV = f"{R}{float(FLAT_FV_LAKH):.1f} LAKH"        # ₹98.9 LAKH
P_STEP_FV = f"{R}{float(STEP_FV_CR):.2f} CRORE"         # ₹1.97 CRORE
P_FLAT_IN = f"{R}{inr(FLAT_IN // 100_000)} LAKH"        # ₹24 LAKH
P_STEP_IN = f"{R}{float(STEP_IN_LAKH):.1f} LAKH"        # ₹68.7 LAKH
P_IN = "PUT IN"
P_GROW = "GROWTH"
P_AT12 = f"AT {RATE_YR_PCT}% A YEAR"
P_MATCH = f"\u2248{round(MATCH_YR_PCT)}% A YEAR"        # ≈17% A YEAR
P_MATCH_SUB = "A FLAT SIP NEEDS"
P_MATCH_NOTE = f"TO REACH {P_STEP_FV}" + DOT + "SAME METHOD"
assert P_FLAT_FV == "\u20b998.9 LAKH" and P_STEP_FV == "\u20b91.97 CRORE" and P_STEP_IN == "\u20b968.7 LAKH"
assert P_FLAT_IN == "\u20b924 LAKH" and P_MATCH == "\u224817% A YEAR"

# F  the lesson (lines 11, 12)
F_T1 = "PAY RISE"
F_T2 = "SIP RISE"
F_RULE = "EVERY YEAR, LIFT THE SIP WITH YOUR PAY"
F_NOTE = "ILLUSTRATION" + DOT + "RETURNS NOT GUARANTEED"
F_NOTE2 = "NOT FINANCIAL ADVICE"

# the fixed lines (all film long)
SOURCES_TXT = "MATHS: OWN CALCULATION" + DOT + "12% A YEAR AS 1% A MONTH" + DOT + "SEE DESCRIPTION"
DISCLAIMER_TXT = "ILLUSTRATION" + DOT + "RETURNS NOT GUARANTEED" + DOT + "NOT FINANCIAL ADVICE"
