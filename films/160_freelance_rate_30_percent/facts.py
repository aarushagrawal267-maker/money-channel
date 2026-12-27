"""160_freelance_rate_30_percent: every figure the film may say or show (NEW topic, new research, verified 27 Dec 2026).

THE STORY: In September 2026, US private employers spent an average $47.39 per hour worked on each employee's pay
package. Only $33.17 of it was wages and salaries; the other $14.22 (30.0%) was benefits: paid leave, supplemental pay
(overtime premiums, bonuses), insurance, retirement and savings, and legally required benefits (Social Security,
Medicare, unemployment insurance, workers' compensation). A freelancer gets none of that and pays both halves of
Social Security and Medicare (the 15.3% self-employment tax), and has unpaid hours finding clients. So a $33-an-hour
job is not the same as $33 an hour freelancing. Lesson: price your time from the whole package ($47.39 an hour
worked) plus your unbilled hours. EXAMPLE (an assumption, stated on screen): if one hour in four is unbilled, the
rate per billed hour is $47.39 / 0.75 = $63.19 (about 1.9 times the $33.17 wage).

SOURCES (all opened 27 Dec 2026):
  1. US Bureau of Labor Statistics (BLS), "Employer Costs for Employee Compensation - September 2026" (news release
     USDL, ECEC), "For release 10:00 a.m. (ET) Wednesday, December 16, 2026":
     https://www.bls.gov/news.release/ecec.nr0.htm  (archived copy: https://www.bls.gov/news.release/archives/ecec_12162026.pdf)
     "Total employer compensation costs for private industry workers averaged $47.39 per hour worked in September
     2026." "Wages and salaries averaged $33.17 and accounted for 70.0 percent of employer costs, while benefit costs
     averaged $14.22 and accounted for the remaining 30.0 percent."
     Table 4 (Private industry workers, 2026 Q03, https://www.bls.gov/news.release/ecec.t04.htm): paid leave $3.56
     (7.5%), supplemental pay $1.91 (4.0%), insurance $3.73 (7.9%), retirement and savings $1.59 (3.4%), legally
     required benefits $3.42 (7.2%) (the five round to $14.21: not shown as figures, only as words).
     The same release: "Beginning with the publication of Employer Costs for Employee Compensation (ECEC) data for
     December 2026, the ECEC will remove workers' compensation costs." (lead 3: CONFIRMED in the release itself;
     said in the description, so later benefit shares are not compared with this one.)
  2. IRS, "Topic no. 554, Self-employment tax", page last reviewed or updated 09-Nov-2026:
     https://www.irs.gov/taxtopics/tc554
     "This rate consists of 12.4% for Social Security and 2.9% for Medicare taxes." "Generally, the amount subject to
     self-employment tax is 92.35% of your net earnings from self-employment." "You usually must pay self-employment
     tax if you had net earnings from self-employment of $400 or more."
  3. IRS, "Self-employment tax (Social Security and Medicare taxes)", page last reviewed or updated 27-Nov-2026:
     https://www.irs.gov/businesses/small-businesses-self-employed/self-employment-tax-social-security-and-medicare-taxes
     "The self-employment tax rate is 15.3%." "For 2026, the first $184,500 of your combined wages, tips, and net
     earnings is subject to" the Social Security part.
  Leads from the brief, checked:
   - Sep 2026 private industry $47.39 / $33.17 (70.0%) / $14.22 (30.0%), BLS 16 Dec 2026: CONFIRMED (1).
   - SE tax 15.3% = 12.4% Social Security + 2.9% Medicare: CONFIRMED (2) and (3).
   - From the December 2026 data ECEC drops workers' compensation: CONFIRMED in (1) (description only).

!!! ASSUMPTION, NOT A FACT: "one hour in four goes unbilled" (75% of hours worked are billed) is the film's example,
said as "If ..." and labelled EXAMPLE on screen. Every rate derived from it is computed below and asserted.
The $47.39 already includes what employers pay toward Social Security and Medicare (inside "legally required
benefits"), so the film adds nothing on top for the self-employment tax (no double counting); it leaves out business
costs and income tax (said in the description).

THE WORLD: BLACKLIGHT (make_board.py, scene.py): a freelancer's matte-black desk at night lit only by a UV lamp:
white paper glows ice blue, highlighter ink (green, pink) blazes, and invisible-ink figures appear where the UV beam
passes. TRUE SCALE: 1 paper note = $1. One hour worked = 47.39 notes in rows of five: 33.17 printed (wages), 14.22 in
invisible ink that only the UV lamp shows (benefits, 30%); the unbilled-hours example adds 15.80 pink notes (63.19).
Importing this module re-runs every check.
"""
from datetime import date

ACCESSED = date(2026, 12, 27)
AIR = date(2027, 1, 13)
assert AIR.weekday() == 2                                    # a Wednesday
MID = "\u00b7"
APPROX = "\u2248"
MINUS = "\u2212"
TIMES = "\u00d7"
DIV = "\u00f7"
NE = "\u2260"

# ------------------------------------------------------------------ (1) BLS ECEC, September 2026 (released 16 Dec 2026)
ECEC_NAME = "US Bureau of Labor Statistics, Employer Costs for Employee Compensation, September 2026 (news release)"
ECEC_URL = "https://www.bls.gov/news.release/ecec.nr0.htm"
ECEC_ARCHIVE_URL = "https://www.bls.gov/news.release/archives/ecec_12162026.pdf"
ECEC_T4_URL = "https://www.bls.gov/news.release/ecec.t04.htm"
ECEC_DATE = date(2026, 12, 16)                               # "Wednesday, December 16, 2026"
assert ECEC_DATE.weekday() == 2
ECEC_MONTH = "SEP 2026"                                      # the reference month
TOTAL = 47.39                    # $ per hour worked, private industry, total compensation
WAGES = 33.17                    # $ per hour worked, wages and salaries (70.0 %)
BENEFITS = 14.22                 # $ per hour worked, total benefits (30.0 %)
WAGES_PCT_BLS, BEN_PCT_BLS = 70.0, 30.0                      # as BLS prints them
# Table 4 components (not shown as figures; the words on the tags only)
PAID_LEAVE, SUPPLEMENTAL, INSURANCE, RETIREMENT, LEGAL = 3.56, 1.91, 3.73, 1.59, 3.42
assert round(WAGES + BENEFITS, 2) == TOTAL                   # 33.17 + 14.22 = 47.39
assert round(100 * BENEFITS / TOTAL, 1) == BEN_PCT_BLS       # 30.006 % -> 30.0 %
assert round(100 * WAGES / TOTAL, 1) == WAGES_PCT_BLS        # 69.99 % -> 70.0 %
assert abs(PAID_LEAVE + SUPPLEMENTAL + INSURANCE + RETIREMENT + LEGAL - BENEFITS) < 0.015    # 14.21 (rounding)
BEN_PCT = round(100 * BENEFITS / TOTAL)                      # 30 (shown "30%", spoken "thirty percent")
assert BEN_PCT == 30
PER10_WAGES = round(10 * WAGES / TOTAL)                      # of every $10: $7 wages ...
PER10_BEN = round(10 * BENEFITS / TOTAL)                     # ... and $3 benefits (the hook's row of ten notes)
assert (PER10_WAGES, PER10_BEN) == (7, 3) and abs(10 * BENEFITS / TOTAL - 3) < 0.01

# ------------------------------------------------------------------ (2, 3) IRS self-employment tax
SE_RATE = 15.3                   # % self-employment tax
SE_SS, SE_MED = 12.4, 2.9        # % Social Security + % Medicare
SE_BASE = 92.35                  # % of net earnings that is subject to SE tax (generally)
SS_CAP_2026 = 184_500            # $ 2026 maximum combined earnings for the Social Security part (description only)
assert round(SE_SS + SE_MED, 1) == SE_RATE
IRS554_NAME = "IRS, Topic no. 554, Self-employment tax"
IRS554_URL = "https://www.irs.gov/taxtopics/tc554"
IRS554_DATE = date(2026, 11, 9)                              # page last reviewed or updated
IRSSE_NAME = "IRS, Self-employment tax (Social Security and Medicare taxes)"
IRSSE_URL = ("https://www.irs.gov/businesses/small-businesses-self-employed/"
             "self-employment-tax-social-security-and-medicare-taxes")
IRSSE_DATE = date(2026, 11, 27)

# ------------------------------------------------------------------ the example (an ASSUMPTION, labelled on screen)
BILLED_SHARE = 0.75              # one hour in four unbilled (finding clients, admin): the film's example
RATE_EX = round(TOTAL / BILLED_SHARE, 2)                     # $63.19 per billed hour
UNBILLED_ADD = round(RATE_EX - TOTAL, 2)                     # +$15.80 for the unbilled hours
RATIO_EX = round(RATE_EX / WAGES, 1)                         # about 1.9x the $33.17 wage
assert RATE_EX == 63.19 and UNBILLED_ADD == 15.80 and RATIO_EX == 1.9
assert abs(TOTAL / 3 - UNBILLED_ADD) < 0.005                 # the extra is a third of the package (1 hour in 3 billed ones)
assert abs(63.18667 - TOTAL / BILLED_SHARE) < 1e-4
JOB_RATE = round(WAGES)                                      # "a $33-an-hour job" (the average wage, rounded)
assert JOB_RATE == 33

# ------------------------------------------------------------------ TRUE SCALE: 1 note = $1
NOTE_USD = 1.0
N_WAGES = WAGES / NOTE_USD                                   # 33.17 printed notes
N_TOTAL = TOTAL / NOTE_USD                                   # 47.39 notes
N_RATE = RATE_EX / NOTE_USD                                  # 63.19 notes with the unbilled hours
assert abs(N_TOTAL - N_WAGES - BENEFITS) < 1e-9 and abs(N_RATE - N_TOTAL - UNBILLED_ADD) < 1e-9
COLS = 5                                                     # notes to a row ($5 a row; a gap every $10)


def usd(v, dec=2):
    """'$47.39'; dec=0 -> '$33'."""
    return f"${v:,.{dec}f}"


def pct(v, dec=0):
    return f"{v:.{dec}f}%"


# ------------------------------------------------------------------ on-screen text (exactly as drawn)
Q_TXT = ["WHAT SHOULD A", "FREELANCER", "CHARGE?"]
HOOK_PCT = pct(BEN_PCT)                                      # "30%"
HOOK_LAB = ["OF A WORKER'S PAY PACKAGE", "IS BENEFITS, NOT WAGES"]
HOOK_ROW = "EVERY $10 OF PAY"                                # the row of ten notes: 7 printed, 3 green
HOOK_ROW_A, HOOK_ROW_B = "WAGES", "BENEFITS"
HOOK_SRC = f"US PRIVATE INDUSTRY {MID} {ECEC_MONTH} {MID} BLS"
assert HOOK_PCT == "30%"

FIELD_HEAD = "ONE HOUR WORKED"
FIELD_SUB = f"AVERAGE COST TO A US PRIVATE EMPLOYER {MID} {ECEC_MONTH}"
FIELD_KEY = "1 NOTE = $1"
TOTAL_TXT = usd(TOTAL)                                       # "$47.39"
TOTAL_PH = "$??.??"
WAGES_TXT = usd(WAGES)                                       # "$33.17"
WAGES_PH = "$??.??"
WAGES_LAB = "WAGES"
WAGES_SUB = "ON THE PAYCHECK"
BEN_TXT = usd(BENEFITS)                                      # "$14.22"
BEN_PH = "$??.??"
BEN_LAB = "BENEFITS"
BEN_PCT_TXT = HOOK_PCT                                       # "30%"
BEN_PCT_PH = "??%"
TAGS = ["PAID LEAVE", "INSURANCE", "RETIREMENT", "EMPLOYER TAXES"]
TAGS_NOTE = "PLUS BONUSES AND OVERTIME PREMIUMS, AS BLS COUNTS THEM"
FIELD_SRC = f"BLS, EMPLOYER COSTS FOR EMPLOYEE COMPENSATION {MID} RELEASED 16 DEC 2026"
assert (TOTAL_TXT, WAGES_TXT, BEN_TXT) == ("$47.39", "$33.17", "$14.22")

NONE_TXT = "NO BENEFITS"
NONE_LAB = "FREELANCER"

SE_TXT = pct(SE_RATE, 1)                                     # "15.3%"
SE_PH = "??.?%"
SE_LAB = "SELF-EMPLOYMENT TAX"
SE_HALF_A, SE_HALF_B = "EMPLOYER'S HALF", "YOUR HALF"
SE_SPLIT = f"{pct(SE_SS, 1)} SOCIAL SECURITY + {pct(SE_MED, 1)} MEDICARE"      # "12.4% SOCIAL SECURITY + 2.9% MEDICARE"
SE_SRC = f"IRS {MID} 2026 {MID} ON {SE_BASE}% OF NET EARNINGS"
assert SE_TXT == "15.3%" and SE_SPLIT == "12.4% SOCIAL SECURITY + 2.9% MEDICARE"

DAY_HEAD = "A WORKDAY, FOR EXAMPLE"
DAY_BILLED = "CLIENT WORK"
DAY_UNPAID = ["FINDING CLIENTS", "INVOICES, ADMIN"]
DAY_LAB = "UNPAID HOURS"
DAY_SLOTS = 8                                                # 6 billed + 2 unpaid = 1 in 4 unbilled, as in the example
assert (DAY_SLOTS - len(DAY_UNPAID)) / DAY_SLOTS == BILLED_SHARE

JOB_TXT = f"{usd(JOB_RATE, 0)}/HR"                           # "$33/HR"
JOB_PH = "$??/HR"
JOB_LAB_A, JOB_LAB_B = "AT A JOB", "FREELANCING"
assert JOB_TXT == "$33/HR"

START_LAB = "PRICE FROM THE WHOLE PACKAGE"
START_SUB = "PER HOUR WORKED"
UNB_TXT = "+" + usd(UNBILLED_ADD)                            # "+$15.80"
UNB_LAB = "UNBILLED HOURS"
RATE_TXT = usd(RATE_EX)                                      # "$63.19"
RATE_PH = "$??.??"
RATE_LAB = "PER BILLED HOUR"
RATE_F = f"{usd(TOTAL)} {DIV} 0.75 = {usd(RATE_EX)}"         # "$47.39 ÷ 0.75 = $63.19"
RATE_NOTE_A = "EXAMPLE: 3 OF 4 HOURS BILLED"                  # the assumption, on screen with the figure
RATE_NOTE_B = f"{APPROX}{RATIO_EX}{TIMES} THE {usd(WAGES)} WAGE"   # "≈1.9× THE $33.17 WAGE"
RATE_NOTE = f"{RATE_NOTE_A} {MID} {RATE_NOTE_B}"
assert abs(BILLED_SHARE - 3 / 4) < 1e-12 and RATE_NOTE_B == "\u22481.9\u00d7 THE $33.17 WAGE"
assert (UNB_TXT, RATE_TXT) == ("+$15.80", "$63.19")
assert RATE_F == "$47.39 \u00f7 0.75 = $63.19"
assert RATE_NOTE == "EXAMPLE: 3 OF 4 HOURS BILLED \u00b7 \u22481.9\u00d7 THE $33.17 WAGE"

for s in (Q_TXT + HOOK_LAB + [HOOK_ROW_A, HOOK_ROW_B, FIELD_HEAD, WAGES_LAB, WAGES_SUB, BEN_LAB] + TAGS +
          [NONE_TXT, NONE_LAB, SE_LAB, SE_HALF_A, SE_HALF_B, DAY_HEAD, DAY_BILLED, DAY_LAB] + DAY_UNPAID +
          [JOB_LAB_A, JOB_LAB_B, START_LAB, START_SUB, UNB_LAB, RATE_LAB]):
    assert not any(ch.isdigit() for ch in s), s

# ------------------------------------------------------------------ fixed lines
SOURCES_TXT = f"Sources: BLS ECEC (16 Dec 2026) {MID} IRS {MID} see description"
DISCLAIMER_TXT = f"For education only {MID} not financial advice"

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper() and not callable(v):
            print(f"{k:16s} {v}")
