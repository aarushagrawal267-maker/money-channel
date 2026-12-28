"""175_youtube_1_65_billion: every figure the film may say or show (NEW topic, verified 28 Dec 2026).

THE STORY: On 9 Oct 2006 Google agreed to buy YouTube for $1.65 billion in a stock-for-stock deal, its largest
acquisition in its eight-year history. YouTube, founded in February 2005, was less than two years old, had more than
100 million video views a day, had never made a profit, and the doubters feared copyright lawsuits; critics asked if
the price was too much. In 2025, YouTube's revenue across ads and subscriptions passed $60 billion: at that pace it
brings in $1.65 billion about every ten days, more than 36 times the price in one year (nominal dollars). Lesson:
Google was buying a habit, not this year's profit. YouTube's profit is not disclosed: the film says 'revenue' /
'brought in', never 'profit' or 'ad revenue' for the $60 billion.

SOURCES (opened and read 28 Dec 2026; page texts / quotes saved in scratch 175/src/):
  1. Google press release "Google To Acquire YouTube for $1.65 Billion in Stock", MOUNTAIN VIEW, Calif., October 9,
     2006, filed with the SEC as Exhibit 99.1 to Google's Form 8-K:
     https://www.sec.gov/Archives/edgar/data/1288776/000119312506206884/dex991.htm
       "... for $1.65 billion in a stock-for-stock transaction."
       "YouTube currently delivers more than 100 million video views every day with 65,000 new videos uploaded daily"
       "Founded in February 2005, YouTube is a consumer media company for people to watch and share original videos
       worldwide ..."
  2. Betanews (Nate Mook), "Google Buys YouTube for $1.65 Billion", October 9, 2006:
     https://betanews.com/article/google-buys-youtube-for-1-65-billion/
       "Google has agreed to purchase popular video sharing site YouTube for $1.65 billion in stock ..."
       "The deal marks the largest acquisition for Google in the company's eight-year history."
  3. Fortune (Jon Fortt), "Cost of failure for Google Video: $1.65 billion", October 9, 2006:
     https://fortune.com/2006/10/09/cost-of-failure-for-google-video-1-65-billion/
       "Investors can lay aside for the moment the question of whether YouTube, the never-profitable video site with
       a worldwide audience of 72.1 million according to comscore Media Metrix, is actually worth $1.65 billion."
  4. CBC News, "Google and YouTube" (background), Last Updated Oct. 10, 2006:
     https://www.cbc.ca/news2/background/internet/google-youtube.html
       Mark Cuban: "Would Google be crazy to buy YouTube. No doubt about it. 'Moronic' would be an understatement of a
       lifetime," he wrote last week as the rumours of the deal were circulating on the internet.
       "They say it has opened the door to countless lawsuits over materials owned by major entertainment companies."
       "So is $1.65-billion too much for the company?"
  5. Alphabet press release "Alphabet Announces Fourth Quarter and Fiscal Year 2025 Results", MOUNTAIN VIEW,
     Calif., February 4, 2026, Exhibit 99.1 to Alphabet's Form 8-K:
     https://www.sec.gov/Archives/edgar/data/1652044/000165204426000012/googexhibit991q42025.htm
       "YouTube revenue across ads and subscriptions exceeded $60 billion for the full year 2025."
       Revenue table, "YouTube ads", three months ended Dec 31: 2024 $10,473 million; 2025 $11,383 million.
  6. Sundar Pichai, "Q4 earnings call: Remarks from our CEO", blog.google, Feb 04, 2026:
     https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q4-2025/
       "YouTube's annual revenues surpassed $60 billion across ads and subscriptions."

  Leads checked:
   - $1.65 billion in stock (Google press release, SEC Ex. 99.1, 2006-10-09): CONFIRMED (1).
   - 'most expensive in Google's eight-year history' (NPR transcript 6227759): npr.org refused this machine (403 on
     every NPR URL, incl. text.npr.org); the same claim CONFIRMED in Betanews of the same day (2): "largest
     acquisition ... in the company's eight-year history". On screen: 'GOOGLE'S LARGEST DEAL SO FAR'.
   - YouTube revenue topped $60 billion across ads and subscriptions in 2025 (Marketing Dive, 2026-02): Marketing
     Dive refused (403); CONFIRMED in the primary sources (5) and (6).
   - YouTube ad revenue Q4 2025 $11.38 billion (9to5Google, 2026-02-04): CONFIRMED (9to5Google page and the primary
     (5): $11,383 million). NOT USED in the film (one number too many for 45 s); description only.
   - 'no profits' (story): CONFIRMED (3) "never-profitable". 'copyright worries': CONFIRMED (4). 'Many said Google had
     overpaid': worded as 'Critics asked if Google had overpaid' from (3) and (4) (both ask whether it was worth /
     too much); Cuban's words quoted from (4).
"""
from fractions import Fraction

# ------------------------------------------------------------------ sources
PR_NAME = "Google press release: Google To Acquire YouTube for $1.65 Billion in Stock (SEC Form 8-K, Exhibit 99.1)"
PR_URL = "https://www.sec.gov/Archives/edgar/data/1288776/000119312506206884/dex991.htm"
PR_PUB = "Oct 9, 2006"
BN_NAME = "Betanews (Nate Mook): Google Buys YouTube for $1.65 Billion"
BN_URL = "https://betanews.com/article/google-buys-youtube-for-1-65-billion/"
BN_PUB = "Oct 9, 2006"
FO_NAME = "Fortune (Jon Fortt): Cost of failure for Google Video: $1.65 billion"
FO_URL = "https://fortune.com/2006/10/09/cost-of-failure-for-google-video-1-65-billion/"
FO_PUB = "Oct 9, 2006"
CBC_NAME = "CBC News: Google and YouTube (background)"
CBC_URL = "https://www.cbc.ca/news2/background/internet/google-youtube.html"
CBC_PUB = "Oct 10, 2006"
AB_NAME = "Alphabet press release: Alphabet Announces Fourth Quarter and Fiscal Year 2025 Results (SEC Form 8-K, Exhibit 99.1)"
AB_URL = "https://www.sec.gov/Archives/edgar/data/1652044/000165204426000012/googexhibit991q42025.htm"
AB_PUB = "Feb 4, 2026"
SP_NAME = "Sundar Pichai: Q4 earnings call: Remarks from our CEO (blog.google)"
SP_URL = "https://blog.google/company-news/inside-google/message-ceo/alphabet-earnings-q4-2025/"
SP_PUB = "Feb 4, 2026"

# ------------------------------------------------------------------ (1)-(4) the deal, 2006
PRICE_B = Fraction("1.65")                   # $1.65 billion in stock (1), (2)
Y_DEAL = 2006
DEAL_MONTH = "OCT"                           # announced Oct 9, 2006 (1)
Y_FOUNDED = 2005
FOUNDED_MONTH = "FEB"                        # "Founded in February 2005" (1)
MONTHS_OLD_MAX = (Y_DEAL - Y_FOUNDED) * 12 + (10 - 2)     # Feb 2005 -> Oct 2006: 20 calendar months at most
assert MONTHS_OLD_MAX == 20 and MONTHS_OLD_MAX < 24      # "wasn't even two years old" (whatever day in Feb)
VIEWS_M = 100                                # "more than 100 million video views every day" (1)
GOOGLE_AGE = 8                               # "the company's eight-year history" (2): Google founded 1998
assert Y_DEAL - GOOGLE_AGE == 1998

# ------------------------------------------------------------------ (5), (6) 2025
REV_B = 60                                   # "exceeded $60 billion for the full year 2025" (5); "surpassed" (6)
Y_REV = 2025
Y_REPORT = 2026                              # results published Feb 4, 2026 (5)
assert Y_REV - Y_DEAL == 19                  # nineteen years (not spoken)

# ------------------------------------------------------------------ computed (all from $60B, a floor: revenue was MORE)
RATIO = Fraction(REV_B) / PRICE_B            # 60 / 1.65 = 36.36..
assert 36 < RATIO < 37 and round(float(RATIO), 1) == 36.4          # "over 36 times the price, in one year"
assert 36 * PRICE_B == Fraction("59.4") < REV_B                    # 36 lots of $1.65B fit inside $60B, with room left
DAYS = 365 * PRICE_B / REV_B                 # days of 2025 revenue (at $60B) that make $1.65B
assert Fraction(1003, 100) < DAYS < Fraction(1005, 100)            # 10.0375 -> "about every ten days"
assert round(float(DAYS)) == 10              # (more revenue than $60B -> fewer days, still about ten)
PER_DAY_M = Fraction(REV_B * 1000, 365)      # $ million a day at $60B: 164.38..
assert int(PER_DAY_M) == 164                 # "$164M+ A DAY" (floor, since revenue was more than $60B)
assert 10 * PER_DAY_M > Fraction(1640) and 10 * PER_DAY_M < 1650 < 11 * PER_DAY_M   # ten days ~ $1.64B -> "about"
NOMINAL = True                               # 2006 and 2025 dollars compared as written (not inflation-adjusted)

# ------------------------------------------------------------------ the tickets: 1 ticket = $1 billion (true scale)
TICKET_B = 1
DEAL_TICKETS = PRICE_B / TICKET_B            # 1.65 tickets: one whole + 65% of a second (torn)
DEAL_WHOLE = 1
DEAL_PART = DEAL_TICKETS - DEAL_WHOLE
assert DEAL_PART == Fraction(65, 100)
REV_TICKETS = REV_B // TICKET_B              # 60 tickets: 6 strips of 10
STRIPS, PER_STRIP = 6, 10
assert STRIPS * PER_STRIP == REV_TICKETS
# line 8: the 60 tickets stand for the 365 days of 2025; the first 1.65 tickets = about 10 days
assert abs(float(DEAL_TICKETS / REV_TICKETS * 365) - 10.04) < 0.01
# line 9: the strip divided into lots of 1.65 tickets: 36 whole lots, and a little left over
LOTS = int(REV_TICKETS / DEAL_TICKETS)
assert LOTS == 36 and REV_TICKETS - LOTS * DEAL_TICKETS == Fraction("0.6")

# ------------------------------------------------------------------ number formats
DOT = " \u00b7 "


def bn(v, dec=2):
    return f"${float(v):.{dec}f}B"


assert bn(PRICE_B) == "$1.65B"

# ------------------------------------------------------------------ every string on screen
# A  the hook: the backlit letterboard (frame 0) + the deal's 1.65 tickets
A_ROW1 = "GOOGLE PAID"
A_NUM = bn(PRICE_B)                                                        # $1.65B
A_ROW3 = f"FOR YOUTUBE{DOT}{DEAL_MONTH} {Y_DEAL}"
A_Q = f"{Y_REV}: $??B"                                                     # the placeholder until 'sixty'
A_ANS = f"{Y_REV}: ${REV_B}B+"                                             # 2025: $60B+
A_ANS_SUB = "REVENUE, ADS + SUBSCRIPTIONS"
A_KEY = f"1 TICKET = ${TICKET_B} BILLION"
A_DEAL = f"THE PRICE: {float(DEAL_TICKETS):.2f} TICKETS"                    # 1.65 TICKETS
A_DEAL_SRC = f"IN STOCK{DOT}OCT {Y_DEAL}"
A_REV = f"{Y_REV}: {REV_TICKETS} TICKETS AND MORE"
A_SRC = f"ALPHABET RESULTS{DOT}FEB {Y_REPORT}"
# B  under two years old (line 3)
B_FOUNDED = "FOUNDED"
B_FOUNDED_D = f"{FOUNDED_MONTH} {Y_FOUNDED}"
B_SOLD = "SOLD TO GOOGLE"
B_SOLD_D = f"{DEAL_MONTH} {Y_DEAL}"
B_AGE = "UNDER 2 YEARS OLD"
# C  views (line 4)
C_NUM = f"{VIEWS_M} MILLION+"
C_NUM_A = f"{VIEWS_M}"                                                  # the card sets C_NUM in two rows
C_NUM_B = "MILLION+"
assert f"{C_NUM_A} {C_NUM_B}" == C_NUM
C_TXT = "VIDEO VIEWS EVERY DAY"
C_SRC = f"GOOGLE PRESS RELEASE{DOT}{PR_PUB.upper()}"
# D  no profits, copyright worries (line 5)
D_PROFIT = "NO PROFITS"
D_PROFIT_Q = "\u201cTHE NEVER-PROFITABLE VIDEO SITE\u201d"
D_PROFIT_SRC = f"FORTUNE{DOT}{FO_PUB.upper()}"
D_COPY = "COPYRIGHT WORRIES"
D_COPY_Q = "\u201cCOUNTLESS LAWSUITS\u201d"
D_COPY_SRC = f"THE DOUBTERS' FEAR{DOT}CBC NEWS{DOT}{CBC_PUB.upper()}"
# E  in stock, the biggest deal yet (line 6)
E_STAMP = "STOCK-FOR-STOCK"
E_NUM = bn(PRICE_B)
E_TXT = "IN GOOGLE STOCK"
E_BIG = "GOOGLE'S LARGEST DEAL SO FAR"
E_BIG_SUB = f"IN ITS {GOOGLE_AGE}-YEAR HISTORY"
E_SRC = f"BETANEWS{DOT}{BN_PUB.upper()}"
# F  the critics (line 7): words really written, credited
F_Q1 = ["\u201cWOULD GOOGLE BE CRAZY", "TO BUY YOUTUBE.", "NO DOUBT ABOUT IT.\u201d"]
F_Q1_SRC = f"MARK CUBAN, OCT {Y_DEAL}{DOT}QUOTED BY CBC NEWS"
F_Q2 = ["\u201cIS $1.65-BILLION", "TOO MUCH FOR", "THE COMPANY?\u201d"]
F_Q2_SRC = f"CBC NEWS{DOT}{CBC_PUB.upper()}"
F_HEAD = "OVERPAID?"
# G  every ten days (line 8)
G_DAYS = "\u2248 10 DAYS"
G_YEAR = f"60 TICKETS = 365 DAYS OF {Y_REV}"
G_DAY = f"${REV_B}B+ \u00f7 365 = ${int(PER_DAY_M)}M+ A DAY"
# H  over 36 times (line 9)
H_NUM = f"OVER {LOTS}\u00d7"
H_TXT = f"THE PRICE, IN {Y_REV} ALONE"
H_CALC = f"${REV_B}B \u00f7 {bn(PRICE_B)} = {float(RATIO):.1f}"
H_NOTE = "NOMINAL DOLLARS, NOT ADJUSTED FOR INFLATION"
# I  you (line 10)
I_TICKET = ["ADMIT ONE", "THIS SHORT"]
I_TXT = "YOU ARE PART OF IT"
# J  the lesson (lines 11-12) on the second letterboard
J_ROWS = ["GOOGLE BOUGHT", "A HABIT,", "NOT A BUSINESS"]
J_ROWS_PH = "A ?????,"                                                   # until 'habit'
J_PROFIT = ("PROFIT", "NONE")                          # (3) never-profitable (2006)
J_HABIT = ("HABIT", f"{VIEWS_M}M+ VIEWS A DAY")          # (1) (2006)
J_WHEN = f"YOUTUBE IN {Y_DEAL}"
J_NOTE = "A WAY OF THINKING, NOT FINANCIAL ADVICE"
# fixed lines
SOURCES_TXT = f"SOURCES: GOOGLE (OCT 2006){DOT}ALPHABET (FEB 2026){DOT}SEE DESCRIPTION"
DISCLAIMER_TXT = f"FOR EDUCATION ONLY{DOT}NOT FINANCIAL ADVICE"

# every on-screen string that holds a digit, with its source or formula
FIGURES = {
    A_NUM: "(1) $1.65 billion",
    A_ROW3: "(1) Oct 9, 2006",
    A_ANS: "(5) 'exceeded $60 billion for the full year 2025' (ads + subscriptions)",
    A_Q: "placeholder for (5)",
    A_KEY: "scale: 1 ticket = $1B",
    A_DEAL: "(1) $1.65B = 1.65 tickets",
    A_DEAL_SRC: "(1) stock-for-stock, Oct 2006",
    A_REV: "(5) more than $60B = 60 tickets and more",
    A_SRC: "(5) Feb 4, 2026",
    B_FOUNDED_D: "(1) Founded in February 2005",
    B_SOLD_D: "(1) Oct 9, 2006",
    B_AGE: "(1) Feb 2005 -> Oct 2006: at most 20 months (asserted)",
    C_NUM: "(1) more than 100 million video views every day",
    C_NUM_A: "(1) 100 (million)",
    C_SRC: "(1) date",
    D_PROFIT_SRC: "(3) date",
    D_COPY_SRC: "(4) date",
    E_NUM: "(1), (2) $1.65 billion",
    E_BIG_SUB: "(2) eight-year history",
    E_SRC: "(2) date",
    F_Q1_SRC: "(4) Cuban wrote it the week before Oct 10, 2006",
    F_Q2[0]: "(4) '$1.65-billion'",
    F_Q2_SRC: "(4) date",
    G_DAYS: "365 x 1.65 / 60 = 10.04 (asserted)",
    G_YEAR: "scale: 60 tickets = $60B = one year of 2025 revenue",
    G_DAY: "60,000 / 365 = 164.4 -> $164M+ a day (asserted)",
    H_NUM: "60 / 1.65 = 36.36 -> over 36 (asserted)",
    H_TXT: "(5) full year 2025",
    J_HABIT[1]: "(1) more than 100 million video views every day (2006)",
    J_WHEN: "(1), (3) 2006",
    H_CALC: "60 / 1.65 = 36.4 (one decimal; asserted)",
    SOURCES_TXT: "dates of (1) and (5)",
}
for _s in FIGURES:
    assert any(ch.isdigit() for ch in _s), _s
