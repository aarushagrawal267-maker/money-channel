"""184_tax_refund_3366: every figure the film may say or show (NEW topic, verified 31 Dec 2026).

THE STORY: The IRS's 2026 filing-season statistics (cumulative through the week ending Oct 16, 2026) count 110,802,000
refunds averaging $3,366, up from $3,052 at the same point of 2025 (+10.3%). A refund is not a bonus: it is your own
pay, withheld too high during the year; $3,366 spread over 12 months is $280.50 a month. The IRS pays no interest on
it while it is withheld (overpayment interest starts at the earliest on the return's due date, and none is paid on a
refund issued within its ~45 days of administrative time). Some people like the forced saving; others update their
Form W-4. In the IRS's own words, checking withholding can give "a bigger paycheck now but a smaller refund later".
Lesson: a smaller refund and a bigger paycheck win, if the money is used well (debt, savings). Not financial advice.

SOURCES (opened and read 31 Dec 2026 with curl, HTTP 200; text copies in scratch 184/src/)
  1. IRS, "Filing season statistics for week ending Oct. 16, 2026" (page last reviewed or updated 18 Nov 2026):
     https://www.irs.gov/newsroom/filing-season-statistics-for-week-ending-oct-16-2026
     "2026 Filing season statistics - individual income tax returns. Cumulative statistics comparing Oct. 17, 2025,
     and Oct. 16, 2026." Rows (2025 / 2026 / % change):
       Total number of refunds        102,122,000 / 110,802,000 / 8.5
       Total amount refunded          $311.651 billion / $372.945 billion / 19.7
       Average refund amount          $3,052 / $3,366 / 10.3
  2. IRS, "Tax Withholding Estimator" (page last reviewed or updated 27 Jun 2026):
     https://www.irs.gov/individuals/tax-withholding-estimator
     "Or, it may help you avoid having too much tax withheld, giving you a bigger paycheck now but a smaller refund
     later." "Check your withholding every January to make sure it's correct for the year."
  3. IRS, "About Form W-4, Employee's Withholding Certificate" (page last reviewed or updated 23 Dec 2026):
     https://www.irs.gov/forms-pubs/about-form-w-4
     "Complete Form W-4 so that your employer can withhold the correct federal income tax from your pay. Consider
     completing a new Form W-4 each year and when your personal or financial situation changes."
  4. IRS, "Tax withholding" (page last reviewed or updated 26 May 2026): https://www.irs.gov/payments/tax-withholding
     "For employees, withholding is the amount of federal income tax withheld from your paycheck. The amount of income
     tax your employer withholds from your regular pay depends on two things: The amount you earn. The information you
     give your employer on Form W-4."
  5. IRS, "Interest" (page last reviewed or updated 26 Apr 2026): https://www.irs.gov/payments/interest
     "In general, we pay interest on the amount you overpay starting from the later of the: Tax return filing due date,
     Late filed tax return received date, Date we get your return in a format we can process, Date the payment was
     made" ... "Exception: We have administrative time (typically 45 days) to issue your refund without paying interest
     on it."  -> no interest accrues on pay withheld during the year (the due date comes after the year), and none on a
     refund issued inside the administrative time.

  Leads checked:
   - "Cumulative through week ending 16 Oct 2026: 110,802,000 refunds; average refund $3,366 (2025: $3,052, +10.3%);
     total $372.945 billion (IRS filing season statistics, 2026-11-18 (page updated))": CONFIRMED word for word on (1)
     (page "Last Reviewed or Updated: 18-Nov-2026"); the 2025 column is cumulative through Oct 17, 2025.
     $372.945B / 110.802M = $3,365.9 (asserted against the published $3,366).
   - "about $280 a month" (own calculation): CONFIRMED, $3,366 / 12 = $280.50 (asserted).
   - "money people lent the government at 0% interest": CONFIRMED in substance by (5): no interest while withheld or
     within the administrative time; worded in the film as "held it for months, and paid no interest".
"""

# ------------------------------------------------------------------ sources
IRS_NAME = "IRS: 'Filing season statistics for week ending Oct. 16, 2026'"
IRS_URL = "https://www.irs.gov/newsroom/filing-season-statistics-for-week-ending-oct-16-2026"
IRS_PUB = "page updated Nov 18, 2026"
TWE_NAME = "IRS: 'Tax Withholding Estimator'"
TWE_URL = "https://www.irs.gov/individuals/tax-withholding-estimator"
TWE_PUB = "page updated Jun 27, 2026"
W4_NAME = "IRS: 'About Form W-4, Employee's Withholding Certificate'"
W4_URL = "https://www.irs.gov/forms-pubs/about-form-w-4"
W4_PUB = "page updated Dec 23, 2026"
WH_NAME = "IRS: 'Tax withholding'"
WH_URL = "https://www.irs.gov/payments/tax-withholding"
WH_PUB = "page updated May 26, 2026"
INT_NAME = "IRS: 'Interest'"
INT_URL = "https://www.irs.gov/payments/interest"
INT_PUB = "page updated Apr 26, 2026"

# ------------------------------------------------------------------ figures (1): cumulative, 2026 filing season
REFUNDS_2026 = 110_802_000         # total number of refunds, through Oct 16, 2026 (1)
REFUNDS_2025 = 102_122_000         # same, through Oct 17, 2025 (1)
AMOUNT_2026 = 372.945e9            # total amount refunded, $ (1)
AMOUNT_2025 = 311.651e9            # (1)
AVG_2026 = 3366                    # average refund amount, $ (1)
AVG_2025 = 3052                    # (1)
AVG_PCT_PUB = 10.3                 # published % change of the average (1)
REFUNDS_PCT_PUB = 8.5              # (1)
AMOUNT_PCT_PUB = 19.7              # (1)
AS_OF = "THROUGH OCT 16, 2026"     # on-screen date label of every IRS figure
AS_OF_25 = "THROUGH OCT 17, 2025"

# ------------------------------------------------------------------ computed (asserted)
AVG_PCT = (AVG_2026 - AVG_2025) / AVG_2025 * 100                # 10.29%
assert abs(AVG_PCT - 10.288) < 0.001 and round(AVG_PCT, 1) == AVG_PCT_PUB
assert round((REFUNDS_2026 - REFUNDS_2025) / REFUNDS_2025 * 100, 1) == REFUNDS_PCT_PUB
assert round((AMOUNT_2026 - AMOUNT_2025) / AMOUNT_2025 * 100, 1) == AMOUNT_PCT_PUB
assert round(AMOUNT_2026 / REFUNDS_2026) == AVG_2026                  # $3,365.89 -> the published $3,366
assert round(AMOUNT_2025 / REFUNDS_2025) == AVG_2025                  # $3,051.79 -> $3,052
REFUNDS_M = REFUNDS_2026 / 1e6                                  # 110.8 million
assert round(REFUNDS_M, 1) == 110.8
MONTHS = 12
PER_MONTH = AVG_2026 / MONTHS                                   # $280.50 a month
assert abs(PER_MONTH - 280.5) < 1e-9 and int(PER_MONTH) == 280   # spoken "about two hundred eighty dollars"
assert abs(PER_MONTH * MONTHS - AVG_2026) < 1e-9
DIFF = AVG_2026 - AVG_2025                                      # $314 more than 2025
assert DIFF == 314
INTEREST_PCT = 0                                                # interest paid on pay while it is withheld (5)

# ------------------------------------------------------------------ the dial's true scale
# The clock dial is the average 2026 refund: its 12 panes are 12 months of over-withheld pay, $280.50 each.
DEG_PER_DOLLAR = 360.0 / AVG_2026
assert abs(PER_MONTH * DEG_PER_DOLLAR - 30.0) < 1e-9            # one pane = one month = 30 degrees
PANES_2025 = AVG_2025 / PER_MONTH                               # 2025's average = 10.88 panes of the dial
assert abs(PANES_2025 - 10.880) < 0.001

# ------------------------------------------------------------------ on-screen strings
DOT = " \u00b7 "
DIV = "\u00f7"
TIMES = "\u00d7"
ARROW = "\u2192"
LQ, RQ = "\u201c", "\u201d"


def usd(v, d=0):
    return f"${v:,.{d}f}"


# A: the hook (frame 0; lines 1, 12)
A_BIG = usd(AVG_2026)                                           # $3,366
A_KICK = "AVERAGE TAX REFUND"
A_NOTE = "2026 FILING SEASON" + DOT + AS_OF
A_Q1 = "IS A BIG REFUND"
A_Q2 = "GOOD NEWS?"
assert A_BIG == "$3,366"

# B: the season (lines 2, 3)
B_HEAD = "THE 2026 FILING SEASON"
B_REF = f"{REFUNDS_M:.1f} MILLION"                              # 110.8 MILLION
B_REF2 = "REFUNDS SENT"
B_ROWS = [("2025", usd(AVG_2025), AS_OF_25), ("2026", usd(AVG_2026), AS_OF)]
B_PCT = f"+{AVG_PCT:.1f}%"                                      # +10.3%
B_KEY = "AVERAGE REFUND"
B_SRC = "IRS FILING SEASON STATISTICS"
assert (B_REF, B_PCT, B_ROWS[0][1], B_ROWS[1][1]) == ("110.8 MILLION", "+10.3%", "$3,052", "$3,366")

# C: the reframe (lines 4, 5)
C_BONUS = "BONUS"
C_NOT = "NOT A BONUS"
C_OWN = "YOUR MONEY"
C_OWN2 = "TOO MUCH WITHHELD"
C_STUB = "FEDERAL INCOME TAX WITHHELD"                          # the row of a generic pay stub (illustration)
C_ILLU = "ILLUSTRATION"

# D: the dial, month by month (lines 6, 7)
D_MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
D_PANE = usd(PER_MONTH, 2)                                      # $280.50
D_SUM = f"{usd(AVG_2026)} {DIV} {MONTHS} = {usd(PER_MONTH, 2)}"   # $3,366 / 12 = $280.50
D_A_MONTH = "A MONTH"
D_KEY = "1 PANE = 1 MONTH = " + usd(PER_MONTH, 2)
D_INT = f"{INTEREST_PCT}% INTEREST"                             # 0% INTEREST
D_INT2 = "NONE PAID WHILE IT'S WITHHELD" + DOT + "IRS"
assert (D_PANE, D_SUM, D_INT) == ("$280.50", "$3,366 \u00f7 12 = $280.50", "0% INTEREST")
assert len(D_MONTHS) == MONTHS

# E: the choice (lines 8, 9)
E_L = "FORCED SAVING"
E_L2 = "ONE BIG REFUND A YEAR"
E_R = "UPDATE YOUR W-4"
E_R2 = "LESS WITHHELD EACH PAYDAY"
E_Q = LQ + "A BIGGER PAYCHECK NOW" + "|" + "BUT A SMALLER REFUND LATER" + RQ
E_SRC = "IRS" + DOT + "TAX WITHHOLDING ESTIMATOR"

# F: the lesson (lines 10, 11)
F_HEAD = usd(PER_MONTH, 2) + " A MONTH"                         # $280.50 A MONTH
F_TO = ["DEBT", "SAVINGS"]
F_LESSON1 = "SMALLER REFUND"
F_LESSON2 = "BIGGER PAYCHECK"
F_IF = "IF USED WELL"
F_JAN = "CHECK YOUR WITHHOLDING EVERY JANUARY" + DOT + "IRS"
F_NOTE = "NOT FINANCIAL ADVICE"

# fixed lines (all film long)
SOURCES_TXT = "SOURCES: IRS FILING SEASON STATISTICS (NOV 18, 2026), IRS.GOV" + DOT + "SEE DESCRIPTION"
DISCLAIMER_TXT = "FEDERAL INCOME TAX" + DOT + "EDUCATIONAL ONLY" + DOT + "NOT FINANCIAL ADVICE"
