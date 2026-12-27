"""156_overdraft_17000_apr: every figure the film may say or show (NEW topic, new research, verified 27 Dec 2026).

THE STORY: in July 2014 the Consumer Financial Protection Bureau (CFPB) found that most debit-card overdraft fees came
on transactions of $24 or less, that most overdrafts were repaid within three days, and that the median overdraft fee
at the banks it studied was $34. "Put in lending terms": borrow $24 for three days and pay a $34 fee, and the loan
carries a 17,000 percent APR. In January 2024 a CFPB fact sheet on the very largest banks still put it "over 16,000
percent" ($35 typical fee; most debit overdrafts under $26 and repaid within three days). The fix many people miss:
since 2010 (Regulation E, now 12 CFR 1005.17) a bank cannot charge an overdraft fee on an ATM or one-time debit card
transaction unless the customer opted in, and the customer may revoke that consent at any time. Lesson: check whether
you opted in, opt out if you do not need it, and keep a small buffer.

SOURCES (all opened 27 Dec 2026; copies in the scratchpad 156/src/):
  1. CFPB press release "CFPB Finds Small Debit Purchases Lead to Expensive Overdraft Charges", JUL 31, 2014:
     https://www.consumerfinance.gov/about-us/newsroom/cfpb-finds-small-debit-purchases-lead-to-expensive-overdraft-charges/
     "the majority of debit card overdraft fees are incurred on transactions of $24 or less and that the majority of
     overdrafts are repaid within three days. Put in lending terms, if a consumer borrowed $24 for three days and paid
     the median overdraft fee of $34, such a loan would carry a 17,000 percent annual percentage rate (APR)."
     "The median overdraft fee at the banks studied was $34." "More than half become positive within three days."
     "Opting in for overdraft coverage does not apply to checks or automated payments".
     Behind it: CFPB "Data Point: Checking account overdraft", July 2014
     (https://files.consumerfinance.gov/f/201407_cfpb_report_data-point_overdrafts.pdf): "In the case of debit card
     transactions, the median amount that leads to an overdraft fee is $24"; "More than half of all episodes last three
     days or fewer".
  2. CFPB "Fact Sheet: The CFPB's Proposed Rule to Curb Excessive Fees on Overdraft Loans by Very Large Banks and Close
     a Decades-Old Loophole", January 2024 (PDF created 16 Jan 2024):
     https://files.consumerfinance.gov/f/documents/cfpb_overdraft-credit-very-large-financial-institutions_fact-sheet_2024-01.pdf
     "Large banks typically charge $35 for an overdraft loan today, even though the majority of consumers' debit card
     overdrafts are for less than $26 and are repaid within three days--translating to pricing in annual percentage
     rate (APR) terms of over 16,000 percent."  (The film does NOT mention the proposed rule or its status.)
  3. Regulation E opt-in rule. Federal Reserve Board final rule, 74 FR 59033, Nov 17, 2009 (effective Jan 19, 2010,
     "mandatory compliance date of July 1, 2010"): https://www.govinfo.gov/content/pkg/FR-2009-11-17/pdf/E9-27474.pdf
     "limits the ability of a financial institution to assess an overdraft fee for paying automated teller machine
     (ATM) and one-time debit card transactions that overdraw a consumer's account, unless the consumer affirmatively
     consents, or opts in". Clarified by the Board's rule of June 4, 2010 (75 FR 31665; the brief's lead):
     https://www.federalregister.gov/documents/2010/06/04/2010-13280/electronic-fund-transfers (the page itself refuses
     this machine; read through the Federal Register API and the govinfo PDF
     https://www.govinfo.gov/content/pkg/FR-2010-06-04/pdf/2010-13280.pdf: "has a mandatory compliance date of July 1,
     2010"). Now 12 CFR 1005.17 (eCFR, as of 1 Dec 2026): https://www.ecfr.gov/current/title-12/part-1005/section-1005.17
     (b)(1) "a financial institution ... shall not assess a fee or charge on a consumer's account for paying an ATM or
     one-time debit card transaction pursuant to the institution's overdraft service, unless the institution: ...
     (iii) Obtains the consumer's affirmative consent, or opt-in"; (c)(1) accounts opened before July 1, 2010: no fee
     "on or after August 15, 2010" without consent; (f) "A consumer may also revoke consent at any time".
  Leads from the brief, checked:
   - CFPB press release 2014-07-31 ($34 median fee; $24 or less; three days; 17,000% APR): CONFIRMED (1).
   - CFPB fact sheet 2024-01, "average overdraft about $26 ... over 16,000% APR": CHANGED. The fact sheet does not
     give an average: it says the MAJORITY of debit card overdrafts are for LESS THAN $26, the typical large-bank fee
     is $35, and the APR is "over 16,000 percent" (2). The film says only "over 16,000%" and shows $35 / under $26.
   - Federal Register 2010-06-04 (Reg E opt-in): CONFIRMED, with the rule's origin (Nov 2009) and compliance date
     (July 1, 2010) taken from the primary rules (3).

Every number shown or spoken is a constant here with its source; anything computed is asserted. The *_TXT strings are
exactly what goes on screen. Importing this module re-runs every check.

THE WORLD: THE 2 A.M. ALERT (make_board.py, scene.py). TRUE SCALE: the fee tower over the phone is a year of the CFPB's
example: one $34 fee slip every three days for 365 days, each slip's height proportional to its dollars
(SLIP_PX_PER_USD = 4), set on the same scale as the $24 purchase slip: 4,137 / 24 = 172.4 purchase-slips tall, which IS
the 17,000% APR (17,236% before the CFPB rounds it).
"""
from datetime import date

ACCESSED = date(2026, 12, 27)
MID = "\u00b7"

# ------------------------------------------------------------------ sources (name, url, date)
PR14_NAME = "CFPB press release: CFPB Finds Small Debit Purchases Lead to Expensive Overdraft Charges"
PR14_URL = ("https://www.consumerfinance.gov/about-us/newsroom/"
            "cfpb-finds-small-debit-purchases-lead-to-expensive-overdraft-charges/")                   # (1)
PR14_DATE = date(2014, 7, 31)
DP14_URL = "https://files.consumerfinance.gov/f/201407_cfpb_report_data-point_overdrafts.pdf"         # (1) behind it
FS24_NAME = ("CFPB fact sheet: The CFPB's Proposed Rule to Curb Excessive Fees on Overdraft Loans by Very Large "
             "Banks and Close a Decades-Old Loophole")
FS24_URL = ("https://files.consumerfinance.gov/f/documents/"
            "cfpb_overdraft-credit-very-large-financial-institutions_fact-sheet_2024-01.pdf")          # (2)
FS24_MONTH = (2024, 1)
REGE_2009_URL = "https://www.govinfo.gov/content/pkg/FR-2009-11-17/pdf/E9-27474.pdf"                   # (3) 74 FR 59033
REGE_2009_DATE = date(2009, 11, 17)
REGE_2010_URL = "https://www.federalregister.gov/documents/2010/06/04/2010-13280/electronic-fund-transfers"
REGE_2010_DATE = date(2010, 6, 4)                                                                      # 75 FR 31665
REGE_CFR = "12 CFR 1005.17"
REGE_CFR_URL = "https://www.ecfr.gov/current/title-12/part-1005/section-1005.17"
REGE_COMPLY = date(2010, 7, 1)        # mandatory compliance date (new accounts); existing accounts: Aug 15, 2010
REGE_EXISTING = date(2010, 8, 15)
assert PR14_DATE.weekday() == 3       # a Thursday ("Today ... released a report")
assert REGE_2009_DATE < REGE_COMPLY and REGE_2010_DATE < REGE_COMPLY < REGE_EXISTING < PR14_DATE

# ------------------------------------------------------------------ 2014: the CFPB's example (1)
FEE = 34                  # median overdraft fee at the banks studied, $
LOAN = 24                 # "transactions of $24 or less" (the majority of debit card overdraft fees); the example loan
DAYS = 3                  # "the majority of overdrafts are repaid within three days"
APR_CFPB = 17_000         # "a 17,000 percent annual percentage rate (APR)" (the CFPB's rounded figure)
APR = FEE / LOAN * 365 / DAYS * 100                       # the arithmetic behind it: 17,236 %
assert round(APR) == 17_236
assert APR_CFPB <= APR < APR_CFPB + 500                   # the CFPB rounds 17,236 % down to "17,000 percent"
PERIODS = 365 / DAYS                                      # 121.67 three-day loans in a year
YEAR_FEES = FEE * PERIODS                                 # $4,136.67 in fees in a year, on $24
assert round(YEAR_FEES) == 4_137 and YEAR_FEES > 4_000    # said: "over four thousand dollars"
assert abs(YEAR_FEES / LOAN * 100 - APR) < 1e-6           # the year of fees / the loan IS the APR
TIMES = YEAR_FEES / LOAN                                  # 172.4 times the $24
assert 172 < TIMES < 173

# ------------------------------------------------------------------ 2024: the very largest banks (2)
FEE24 = 35                # "Large banks typically charge $35 for an overdraft loan today"
LOAN24 = 26               # "the majority of consumers' debit card overdrafts are for less than $26"
APR24_FLOOR = 16_000      # "over 16,000 percent"
APR24 = FEE24 / LOAN24 * 365 / DAYS * 100                 # 16,378 % at exactly $26 (more for smaller overdrafts)
assert APR24 > APR24_FLOOR and round(APR24) == 16_378
assert APR24 < APR                                        # "still": a little lower than 2014's, still over 16,000

# ------------------------------------------------------------------ the TRUE-SCALE fee tower (scene)
SLIP_PX_PER_USD = 4.0                                     # world px of slip height per dollar
SLIP_GAP = 0.0                                            # slips butt together (heights stay proportional)
N_FULL = int(PERIODS)                                     # 121 full three-day fees ...
LAST_FRAC = PERIODS - N_FULL                              # ... and two thirds of one (days 364-365)
assert N_FULL == 121 and abs(LAST_FRAC - 2 / 3) < 1e-9
TOWER_PX = YEAR_FEES * SLIP_PX_PER_USD                    # 16,547 px
LOAN_PX = LOAN * SLIP_PX_PER_USD                          # 96 px
assert abs(TOWER_PX / LOAN_PX - TIMES) < 1e-9 and round(TOWER_PX) == 16_547 and LOAN_PX == 96


def usd(v):
    return f"${v:,.0f}"


# ------------------------------------------------------------------ on-screen text (exactly as drawn)
APR_TXT = f"{APR_CFPB:,}%"                 # "17,000%"
FEE_TXT = usd(FEE)                         # "$34"
LOAN_TXT = usd(LOAN)                       # "$24"
FEE_C_TXT = f"${FEE:.2f}"                  # "$34.00" (the alert)
LOAN_C_TXT = f"${LOAN:.2f}"                # "$24.00"
DAYS_TXT = f"{DAYS} DAYS"                  # "3 DAYS"
YEAR_TXT = usd(YEAR_FEES)                  # "$4,137"
APR24_TXT = f"OVER {APR24_FLOOR:,}%"       # "OVER 16,000%"
FEE24_TXT = usd(FEE24)                     # "$35"
LOAN24_TXT = "UNDER " + usd(LOAN24)        # "UNDER $26"
assert (APR_TXT, FEE_TXT, LOAN_TXT, YEAR_TXT, APR24_TXT) == ("17,000%", "$34", "$24", "$4,137", "OVER 16,000%")
APR_PH = "??,???%"                         # a blank figure until it is spoken
YEAR_PH = "$?,???"
APR24_PH = "OVER ??,???%"

Q_TXT = ["HOW IS A $34 FEE", "A 17,000% LOAN?"]               # the hook question (2 lines)
assert FEE_TXT in Q_TXT[0] and APR_TXT in Q_TXT[1]
LOCK_SUB = "APR"                                              # under the lock-screen figure
ALERT_HEAD = "OVERDRAFT FEE"
ALERT_ROWS = [("PURCHASE", LOAN_C_TXT), ("FEE", FEE_C_TXT), ("REPAID IN", DAYS_TXT)]
ILLU_TXT = "ILLUSTRATION OF THE CFPB'S 2014 EXAMPLE"
MATH_TXT = [f"{FEE_TXT} \u00f7 {LOAN_TXT} \u00d7 365 \u00f7 {DAYS} DAYS", f"\u2248 {APR_TXT} APR"]
MATH_NOTE = "CFPB, JUL 31, 2014 " + MID + " EXACT: 17,236%"

DOC14_KICK = "CONSUMER FINANCIAL PROTECTION BUREAU " + MID + " PRESS RELEASE"
DOC14_DATE = "JUL 31, 2014"
DOC14_HEAD = ["CFPB Finds Small Debit Purchases", "Lead to Expensive Overdraft Charges"]
# the real sentences, word for word (1), set on the page in the order they appear; [[...]] = highlighted on cue
DOC14_QUOTES = [
    "...the majority of debit card overdraft fees are incurred on transactions of [[$24 or less]] and that the "
    "majority of overdrafts are [[repaid within three days.]]",
    "The [[median overdraft fee]] at the banks studied was [[$34.]]",
]
DOC14_NOTE = "RECREATION " + MID + " EXCERPTS, WORD FOR WORD " + MID + " CFPB, JUL 31, 2014"

TOWER_HEAD = ["A YEAR OF", "$34 FEES"]
TOWER_SUB = "1 SLIP = 3 DAYS"
RIDE_TXT = "+" + FEE_TXT                       # rides the newest slip while the tower grows
TOWER_SCALE = "TO SCALE"
TOWER_LOAN = "THE $24"
TOWER_SUM = "IN FEES, ON A $24 LOAN"
TOWER_X = "172 \u00d7 THE $24: THE 17,000% APR"
assert int(TIMES) == 172

DOC24_KICK = "CFPB " + MID + " FACT SHEET"
DOC24_DATE = "JAN 2024"
DOC24_HEAD = ["Overdraft: From occasional", "convenience to routine,", "expensive loan product"]
DOC24_QUOTES = [
    "Large banks typically charge [[$35]] for an overdraft loan today, even though the majority of consumers' debit "
    "card overdrafts are for [[less than $26]] and are repaid within three days\u2014translating to pricing in ... "
    "(APR) terms of [[over 16,000 percent.]]",
]
DOC24_NOTE = "RECREATION " + MID + " EXCERPT, WORD FOR WORD " + MID + " CFPB FACT SHEET, JAN 2024"
BIG_BANKS = "VERY LARGE BANKS " + MID + " JAN 2024"

REG_KICK = "REGULATION E " + MID + " " + REGE_CFR + " " + MID + " OVERDRAFT SERVICES"
REG_DATE = "IN FORCE SINCE JUL 1, 2010"
REG_HEAD = ["\u00a7 1005.17 Requirements for", "overdraft services."]
REG_QUOTES = [
    "(b)(1) ...a financial institution ... [[shall not assess a fee]] ... for paying an [[ATM or one-time debit card "
    "transaction]] ..., unless the institution: ... (iii) Obtains the consumer's [[affirmative consent, or opt-in]]",
    "(f) ... A consumer may also [[revoke consent at any time]]",
]
REG_NOTE = "RECREATION " + MID + " EXCERPTS, WORD FOR WORD " + MID + " eCFR, AS OF DEC 2026"
NOT_COVERED = ["THE OPT-IN IS FOR ATM + ONE-TIME DEBIT CARD ONLY:", "NOT CHECKS OR AUTOPAY (CFPB, JUL 2014)"]

NOTE_ROWS = ["OPTED IN? CHECK", "NOT NEEDED? OPT OUT", "LEAVE A CUSHION"]

# ------------------------------------------------------------------ fixed lines
SOURCES_TXT = ("Sources: CFPB (Jul 31, 2014; Jan 2024) " + MID + " Regulation E, 12 CFR 1005.17 " + MID +
               " see description")
DISCLAIMER_TXT = "For education only " + MID + " not financial advice"

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper():
            print(f"{k:24s} {v}")
