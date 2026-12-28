"""171_investment_scams_8_6_billion: every figure the film may say or show (NEW topic, verified 28 Dec 2026).

THE STORY: In 2025 the FBI's Internet Crime Complaint Center (IC3) logged 1,008,597 complaints with $20.877 billion
in reported losses. Investment fraud was the costliest crime type: $8,648,617,756 (about $8.6 billion, 41% of all
reported losses), and cryptocurrency investment fraud alone was about $7.2 billion. The usual pattern (FBI, FTC):
a stranger makes contact by text, social media or a dating app, an app or platform shows fake profits, and when the
victim tries to withdraw, they are charged "taxes and fees" before the scammers disappear with the money. Red flags
(SEC, FTC): guaranteed returns, pressure to invest right now, being asked to pay in crypto or by gift card. Lesson:
if you can't withdraw it, it was never yours.

SOURCES (all opened and read 28 Dec 2026):
  1. FBI Internet Crime Complaint Center, "2025 IC3 Annual Report" (Internet Crime Report), April 2026 (press
     coverage of the release from 7 Apr 2026; PDF created 16 Apr 2026). Primary source, downloaded from ic3.gov:
     https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf
       p.4/p.6: 1,008,597 complaints; $20.877 billion in losses (26% more than 2024).
       p.3: "Investment-related fraud was once again the largest component of these losses".
       p.8 (2025 Crime Types, By Complaint Loss): Investment $8,648,617,756 (first row); Business Email Compromise
            $3,046,598,558; Tech/Customer Support $2,134,675,818. Descriptor Cryptocurrency $11,366,669,732.
       p.7: Investment 72,984 complaints.
       p.11-12 (Cryptocurrency Investment Fraud): "Cryptocurrency investment fraud was the highest source of financial
            losses to Americans in 2025 with $7.2 billion reported in losses." Contact "through text messages, social
            media sites, advertisements, or dating applications"; victims "are shown fake profits"; "when the victims
            try to withdraw their money, they will be charged taxes and fees as a final attempt to exploit money from
            the victims before the scammers disappear with all the victim funds."
       p.53: Cryptocurrency Investment: 61,559 complaints; $7.228 billion.
       p.26: Investment losses 2024 $6,570,639,864; 2023 $4,570,275,683 (not shown).
       p.24: "IC3 received complaints from more than 200 countries in 2025, which accounts for almost $1.6 billion
            of the overall 2025 losses" (not split by crime type). The FBI frames the figures as losses to Americans
            (p.11; press release "Cryptocurrency and AI Scams Bilk Americans of Billions"), so the film says
            "Americans reported losing" in the voice and "REPORTED TO THE FBI" on screen.
  2. U.S. SEC, Investor.gov, "Red Flags of Investment Fraud Checklist", 2020 (PDF created 27 Mar 2020):
     https://www.investor.gov/files/red-flags-investment-fraud-checklist-2020
       "Promises of great wealth and guaranteed returns"; "Pressure to invest right now"; "Asked to pay for
       investments by credit card, gift card, or wiring money abroad or to a personal account".
  3. U.S. FTC, Consumer Advice, "What To Know About Cryptocurrency and Scams", May 2022:
     https://consumer.ftc.gov/articles/what-know-about-cryptocurrency-and-scams
       "Only scammers will guarantee profits or big returns."; "Only scammers demand payment in cryptocurrency.";
       "you won't be able to withdraw your money at all, or only if you pay high fees."

  Leads checked:
   - 2025 total losses $20.877B, 1,008,597 complaints, investment fraud $8,648,617,756 (the lead's ppc.land copy):
     CONFIRMED in the ic3.gov original (1), which is the one cited.
   - "Investment scams: $8.6 billion" (AARP): CONFIRMED by (1); AARP answers 403 to this machine, so it is not cited.
   - Crypto-related fraud a record $11.37 billion; crypto investment fraud about $7.2 billion (The Block, 12 Apr
     2026): CONFIRMED in (1) ($11,366,669,732 on p.8; $7.2 billion on p.11, $7.228 billion on p.53). The $11.37B
     (all crypto-linked complaints, a descriptor that overlaps every crime type) is NOT used: only the $7.2B crypto
     investment figure is. Note: the report's crypto-nexus loss table (p.55) gives Investment $7,277,868,919; the
     film uses the report's own headline figure, $7.2 billion (p.11) / $7.228 billion (p.53).
   - Red flags (guaranteed high returns, pressure to act fast, payment in crypto or gift cards): CONFIRMED in (2)
     and (3) (added from the primary sources; the lead gave none).
"""
import datetime as dt
from fractions import Fraction

# ------------------------------------------------------------------ sources
IC3_NAME = "FBI Internet Crime Complaint Center (IC3): 2025 IC3 Annual Report"
IC3_URL = "https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf"
IC3_PUB = "Apr 2026"                                   # released early April 2026 (coverage 7 Apr 2026)
SEC_NAME = "U.S. SEC, Investor.gov: Red Flags of Investment Fraud Checklist"
SEC_URL = "https://www.investor.gov/files/red-flags-investment-fraud-checklist-2020"
SEC_PUB = "2020"
FTC_NAME = "U.S. FTC Consumer Advice: What To Know About Cryptocurrency and Scams"
FTC_URL = "https://consumer.ftc.gov/articles/what-know-about-cryptocurrency-and-scams"
FTC_PUB = "May 2022"
READ_ON = dt.date(2026, 12, 28)

# ------------------------------------------------------------------ the figures (1)
YEAR = 2025
COMPLAINTS = 1_008_597                     # p.4 / p.6: all IC3 complaints, 2025
TOTAL_LOSS_M = 20_877                      # p.4 / p.6: "$20.877 billion" in losses, 2025 (in $ millions)
INV_LOSS = 8_648_617_756                   # p.8: Investment, 2025 crime types by complaint loss (first row)
INV_COMPLAINTS = 72_984                    # p.7 (not shown)
BEC_LOSS = 3_046_598_558                   # p.8: Business Email Compromise (second row of the page shown)
TECH_LOSS = 2_134_675_818                  # p.8: Tech/Customer Support (third row)
CRYPTO_INV_M = 7_228                       # p.53: Cryptocurrency Investment, "$7.228 billion"; p.11: "$7.2 billion"
INV_2024 = 6_570_639_864                   # p.26 (not shown)
FOREIGN_LOSS_B = Fraction("1.6")           # p.24: complaints from outside the U.S., "almost $1.6 billion" of all losses
assert FOREIGN_LOSS_B / Fraction(TOTAL_LOSS_M, 1000) < Fraction(1, 12)  # under 8% of the total

assert COMPLAINTS > 1_000_000                                          # 'over a million complaints'
assert INV_LOSS > BEC_LOSS > TECH_LOSS                                 # investment: the costliest crime type
INV_B = round(Fraction(INV_LOSS, 10 ** 9), 1)
assert INV_B == Fraction("8.6")                                        # $8.6 billion (spoken 'eight point six')
TOTAL_B = round(Fraction(TOTAL_LOSS_M, 1000), 1)
assert TOTAL_B == Fraction("20.9")                                     # $20.9 billion
SHARE_PCT = round(Fraction(INV_LOSS, TOTAL_LOSS_M * 10 ** 6) * 100)
assert SHARE_PCT == 41                                                 # 8.6486 / 20.877 = 41.4% -> 41%
CRYPTO_B = round(Fraction(CRYPTO_INV_M, 1000), 1)
assert CRYPTO_B == Fraction("7.2")                                     # $7.2 billion
assert CRYPTO_INV_M * 10 ** 6 < INV_LOSS                               # crypto investment fraud is part of it ...
assert Fraction(CRYPTO_INV_M * 10 ** 6, INV_LOSS) > Fraction(4, 5)     # ... and most of it (83.6%)

# ------------------------------------------------------------------ the true-scale mesh: 1 square = $1 million
SQ_M = 1                                   # $ millions per square
SQ_TOTAL = TOTAL_LOSS_M // SQ_M            # 20,877 squares: every reported loss, 2025
SQ_INV = round(Fraction(INV_LOSS, 10 ** 6))                            # 8,649 squares (8,648.6 rounded)
SQ_CRYPTO = CRYPTO_INV_M // SQ_M           # 7,228 squares, inside the investment ones
assert (SQ_TOTAL, SQ_INV, SQ_CRYPTO) == (20_877, 8_649, 7_228)
MESH_COLS = 116                            # the panel: 116 squares a row, 180 rows (the last one 3 squares short)
MESH_ROWS = -(-SQ_TOTAL // MESH_COLS)
assert MESH_ROWS == 180 and MESH_COLS * MESH_ROWS - SQ_TOTAL == 3
assert round(Fraction(SQ_INV, SQ_TOTAL) * 100) == SHARE_PCT            # the painted share is the 41% too


# ------------------------------------------------------------------ number formats
def usd_b(x):
    return f"${float(x):g}"


def commas(n):
    return f"{n:,}"


DOT = " \u00b7 "
DASH = "\u2013"

# ------------------------------------------------------------------ every string on screen
# A  the hook (frame 0) and the loop
Q_TXT = ["HOW DOES THE", "TRAP WORK?"]
HOOK_BIG = usd_b(INV_B)                                                # $8.6
HOOK_UNIT = "BILLION"
HOOK_KICK = "LOST TO INVESTMENT SCAMS"
HOOK_DATE = f"REPORTED TO THE FBI{DOT}{YEAR}"
# B1 the report page (line 3): the real document, its first row highlighted
B1_HEAD = "THE FBI'S INTERNET CRIME REPORT"
B1_TAG = "#1 CRIME TYPE BY LOSSES"
B1_SRC = [f"FBI IC3 2025 ANNUAL REPORT, P. 8{DOT}{IC3_PUB.upper()}", "U.S. GOVERNMENT WORK, PUBLIC DOMAIN"]
# B2 the mesh (lines 4-6)
B2_HEAD = f"EVERY LOSS REPORTED TO THE FBI{DOT}{YEAR}"
B2_KEY = f"1 SQUARE = ${SQ_M} MILLION"
B2_TOTAL = usd_b(TOTAL_B)                                              # $20.9
B2_TOTAL_UNIT = "BILLION"
B2_TOTAL_SUB = f"{commas(COMPLAINTS)} COMPLAINTS"
B2_TOTAL_SQ = f"{commas(SQ_TOTAL)} SQUARES"
B2_PCT = f"{SHARE_PCT}%"                                               # 41%
B2_PCT_TXT = "INVESTMENT FRAUD"
B2_PCT_SQ = f"{commas(SQ_INV)} SQUARES"
B2_CRYPTO = f"{usd_b(CRYPTO_B)}B"                                       # $7.2B
B2_CRYPTO_TXT = "INVOLVED CRYPTO"
B2_CRYPTO_SQ = f"{commas(SQ_CRYPTO)} SQUARES"
B2_SRC = f"FBI IC3 2025 ANNUAL REPORT, PP. 4, 8, 53{DOT}{IC3_PUB.upper()}"
# C the pattern (lines 7-10): a drawn phone, no real app, no brand
C_STRANGER = ["A FRIENDLY", "STRANGER"]
C_STRANGER_SUB = f"TEXT{DOT}SOCIAL MEDIA{DOT}DATING APP"
C_APP_TITLE = "Portfolio"                                              # the drawn app's own screen words
C_APP_PROFIT = "Profit"
C_APP_WITHDRAW = "Withdraw"
C_PROFITS = "BIG \u201cPROFITS\u201d"
C_FEE = "FEE"
C_TAX = "TAXES"
C_FEE_POP = "Pay withdrawal fee first"
C_TAX_POP = "Pay taxes first"
C_FEE_TXT = ["A FEE.", "THEN TAXES."]
C_GONE = ["THE MONEY", "IS GONE."]
C_SRC = f"THE PATTERN: FBI IC3 2025 REPORT, PP. 11{DASH}12{DOT}FTC"
C_ILLU = "ILLUSTRATION: NOT A REAL APP"
# D red flags (lines 11-12)
D_HEAD = "RED FLAGS"
D_FLAGS = [["GUARANTEED", "HIGH RETURNS"], ["PRESSURE TO", "ACT FAST"], ["PAY IN CRYPTO", "OR BY GIFT CARD"]]
D_SRC = f"SEC INVESTOR.GOV CHECKLIST ({SEC_PUB}){DOT}FTC ({FTC_PUB.upper()})"
# E the lesson (line 13)
E_HEAD = "THE LESSON"
E_TXT = ["CAN'T", "CASH OUT?", "IT'S NOT", "YOUR MONEY."]
# fixed lines
SOURCES_TXT = f"SOURCES: FBI IC3 2025 REPORT{DOT}SEC{DOT}FTC{DOT}SEE DESCRIPTION"
DISCLAIMER_TXT = f"FOR EDUCATION ONLY{DOT}NOT FINANCIAL ADVICE"

# every on-screen string that holds a digit, with its source
FIGURES = {
    HOOK_BIG + " " + HOOK_UNIT: f"Investment ${INV_LOSS:,} (1) p.8, 2025",
    B2_TOTAL + " " + B2_TOTAL_UNIT: f"${TOTAL_LOSS_M / 1000:.3f} billion (1) p.4, 2025",
    B2_TOTAL_SUB: "(1) p.4, 2025",
    B2_TOTAL_SQ: "20,877 squares x $1M = $20.877B",
    B2_PCT: "8,648,617,756 / 20,877,000,000 = 41.4%",
    B2_PCT_SQ: "8,648.6 -> 8,649 squares x $1M",
    B2_CRYPTO: "(1) p.11 $7.2 billion; p.53 $7.228 billion",
    B2_CRYPTO_SQ: "7,228 squares x $1M = $7.228B (1) p.53",
    B2_KEY: "scale",
    B1_TAG: "(1) p.8: Investment is the first (largest) row",
}
