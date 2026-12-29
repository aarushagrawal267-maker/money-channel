"""178_card_vs_cash_spending: every figure the film may say or show (NEW topic, verified 29 Dec 2026).

THE STORY: In one MIT experiment (Drazen Prelec and Duncan Simester, published in Marketing Letters, Feb 2001), MIT
Sloan masters students bid in a sealed-bid auction for a pair of tickets to a sold-out Boston Celtics game. Half were
told the winner would pay in cash (within 24 hours), half that the winner would pay by credit card. The average cash
bid was about $29, the average card bid about $61: more than double (2.1x), for the same seats. Researchers call the
feeling behind it the "pain of paying" (Prelec and Loewenstein, 1998). It is one small study, and the premium is not
always that big: in a second test (a dinner voucher) the premium was +36% in one condition and absent (-13%, not
significant) in the other. Lesson: set your limit before you tap, and check your spending every week.

SOURCES (opened and read 29 Dec 2026; page texts saved in scratch 178/src/)
  1. Prelec, D. and Simester, D., "Always Leave Home Without It: A Further Investigation of the Credit-Card Effect on
     Willingness to Pay", Marketing Letters 12(1), pp. 5-12, February 2001. https://doi.org/10.1023/A:1008196717017
     Bibliographic data CONFIRMED from Crossref (api.crossref.org/works/10.1023/A:1008196717017: published-print
     2001-02, volume 12, issue 1, page 5-12, authors Drazen Prelec, Duncan Simester). The article itself is closed
     access (Springer answered 503 to this machine; OpenAlex / Semantic Scholar: 'closed', no open PDF), so its
     exact means could NOT be read in the paper. The means come from (2), the first author's own lecture slides.
  2. MIT OpenCourseWare, 15.821 Listening to the Customer, Fall 2002, instructor Prof. Drazen Prelec, Lecture 6:
     "The Pains and Pleasures of Pricing" (PDF; file dated 19 Jun 2003):
     https://ocw.mit.edu/courses/15-821-listening-to-the-customer-fall-2002/5cc52570803b6e1bbea64585acdce779_redblack20copy.pdf
       "Always leave home without it (Prelec and Simester, 2001)" / "Second price sealed-bid auction" /
       "Prize = one pair of Celtics tickets" / "Sloan School Masters' Students" / "1/2 think payment is in cash
       (within 24hrs)" / "1/2 think payment is by credit card" / "Results... Average bid = $29 for cash, $61 for
       Credit Card (p<.01, by t-test or MWU-test)" / "Top 20% bids average $53 for cash, $142 for Credit Card".
       Second test: "Prize = dinner for 4 at Legal's (up to $160)": "Credit card premium - 13%" (any 4 characters,
       "t=1.21, ns") and "+ 36%" (credit card digits, "t=2.58, p<.05").
  3. MIT Spectrum, Winter 1999, Eve Downing, "The Psychology of Spending":
     https://betterworld.mit.edu/spectrum/issues/winter-1999/the-psychology-of-spending
       "credit cards are insidious because they disconnect the pleasure of buying from the pain of paying."
       Prelec: "We organized a silent auction for tickets to sold-out Celtics basketball games" ("a recent experiment
       conducted on unsuspecting Sloan students"). "We told half the bidders they could only pay with cash and we
       told the other half they could only pay with a credit card." "On average, we found that the credit card
       buyers bid more than twice as much as the cash buyers bid" ... "It suggests that the psychological cost of
       spending a dollar on a credit card is only fifty cents."
  4. MIT News, In the Media: Bloomberg, "Buy now, think later", January 15, 2024:
     https://news.mit.edu/news-clip/bloomberg-196
       research by Prelec and Simester that finds "credit card buyers were willing to pay over 100% more for tickets".
  5. Prelec, D. and Loewenstein, G., "The Red and the Black: Mental Accounting of Savings and Debt", Marketing
     Science 17(1), pp. 4-28, 1998 (RePEc abstract: https://ideas.repec.org/a/inm/ormksc/v17y1998i1p4-28.html):
       "... between the pleasure of consumption and the pain of paying" / "The pain of paying, we argue, plays an
       important role in consumer self-regulation, but is hedonically costly."

  Leads checked:
   - Prelec & Simester, Marketing Letters 12(1), Feb 2001; premium potentially large but not always present:
     CONFIRMED (1) for the citation; 'not always present' CONFIRMED from (2) (dinner test: -13% ns / +36%). The
     abstract's own wording could not be opened (closed access), so it is not quoted.
   - 'credit card buyers were willing to pay over 100% more' (MIT News Bloomberg clip): CONFIRMED (4); the clip page
     shows Jan 15, 2024. Consistent with (2): (61 - 29) / 29 = +110%.
   - 'Card bids averaged roughly $60-65 vs about $28 in cash' (MSU Extension, SECONDARY): the MSU page refused this
     machine (Incapsula), and the paper is closed access. REPLACED by the first author's own figures (2): $61 card,
     $29 cash (rounded). The cash figure is shown as $29, not $28.
   - Hook 'about 2x': CONFIRMED (2) 61 / 29 = 2.10 and (3) "more than twice as much".
"""
from fractions import Fraction as Fr

# ------------------------------------------------------------------ sources
PAPER_NAME = ("Prelec & Simester, 'Always Leave Home Without It: A Further Investigation of the Credit-Card Effect "
              "on Willingness to Pay', Marketing Letters 12(1), 5-12")
PAPER_URL = "https://doi.org/10.1023/A:1008196717017"
PAPER_PUB = "Feb 2001"
OCW_NAME = ("Drazen Prelec, lecture slides 'The Pains and Pleasures of Pricing', MIT OpenCourseWare 15.821 "
            "Listening to the Customer (Fall 2002)")
OCW_URL = ("https://ocw.mit.edu/courses/15-821-listening-to-the-customer-fall-2002/"
           "5cc52570803b6e1bbea64585acdce779_redblack20copy.pdf")
OCW_PUB = "Fall 2002"
SPEC_NAME = "MIT Spectrum, Eve Downing, 'The Psychology of Spending'"
SPEC_URL = "https://betterworld.mit.edu/spectrum/issues/winter-1999/the-psychology-of-spending"
SPEC_PUB = "Winter 1999"
BLOOM_NAME = "MIT News, In the Media: Bloomberg, 'Buy now, think later'"
BLOOM_URL = "https://news.mit.edu/news-clip/bloomberg-196"
BLOOM_PUB = "Jan 15, 2024"
RB_NAME = ("Prelec & Loewenstein, 'The Red and the Black: Mental Accounting of Savings and Debt', Marketing Science "
           "17(1), 4-28")
RB_URL = "https://ideas.repec.org/a/inm/ormksc/v17y1998i1p4-28.html"
RB_PUB = "1998"

# ------------------------------------------------------------------ (1) the study
PAPER_YEAR = 2001                  # Marketing Letters 12(1), Feb 2001 (Crossref)
RB_YEAR = 1998                     # 'pain of paying' (Marketing Science 17(1), 1998)
SPEC_YEAR = 1999                   # MIT Spectrum, Winter 1999
TICKETS = 2                        # "Prize = one pair of Celtics tickets" (2)
SHARE_EACH = Fr(1, 2)              # "1/2 think payment is in cash" / "1/2 ... by credit card" (2)
CASH_DAYS_H = 24                   # cash "within 24hrs" (2)

# ------------------------------------------------------------------ (2) the average bids (rounded on the slide)
CASH_BID = 29                      # "Average bid = $29 for cash" (2)
CARD_BID = 61                      # "$61 for Credit Card" (2)
RATIO = Fr(CARD_BID, CASH_BID)     # 2.103...
assert round(float(RATIO), 1) == 2.1                    # "2.1x" (shown)
assert round(float(RATIO)) == 2                         # "about twice as much" (line 1), "ABOUT 2x" (hook)
assert RATIO > 2                                        # "more than double" (line 8); (3) "more than twice as much"
PREMIUM_PCT = (CARD_BID - CASH_BID) * 100 / Fr(CASH_BID)   # +110.3%
assert PREMIUM_PCT > 100                                # (4) "over 100% more" agrees
assert round(float(PREMIUM_PCT)) == 110
EXTRA = CARD_BID - CASH_BID                             # $32 more (not shown)
assert EXTRA == 32

# the true-scale notes: 1 note = $1
NOTE = 1
N_CASH = CASH_BID // NOTE                               # 29 notes
N_CARD = CARD_BID // NOTE                               # 61 notes
assert (N_CASH, N_CARD) == (29, 61) and N_CASH * NOTE == CASH_BID and N_CARD * NOTE == CARD_BID

# ------------------------------------------------------------------ (2) the second test: not always that big
DINNER_MAX = 160                   # "dinner for 4 at Legal's (up to $160)"
DINNER_PREM_A = 36                 # "+ 36%" (credit card digits; p<.05)
DINNER_PREM_B = -13                # "- 13%" (any 4 characters; "ns" = not significant)
assert round((71.78 - 52.80) / 52.80 * 100) == DINNER_PREM_A      # the slide's means: $71.78 card vs $52.80 cash
assert round((67.12 - 77.08) / 77.08 * 100) == DINNER_PREM_B      # $67.12 card vs $77.08 cash
assert DINNER_PREM_A < PREMIUM_PCT                      # "the gap isn't always that big"

# ------------------------------------------------------------------ (3) Prelec's own reading of the result
FEEL_CENTS = 50                    # "the psychological cost of spending a dollar on a credit card is only fifty cents"
assert Fr(FEEL_CENTS, 100) == Fr(1, 2)                  # = 1 / 2: the same 'twice'

# ------------------------------------------------------------------ number formats
DOT = " \u00b7 "
X = "\u00d7"                       # ×
assert f"{float(RATIO):.1f}" == "2.1"

# ------------------------------------------------------------------ every string on screen
# A  the hook (frame 0; lines 1, 2, 14)
A_KICK = "SAME TICKETS" + DOT + "SAME SEATS"
A_BIG = f"2{X}"                    # the hook number: about 2x (61 / 29 = 2.1)
A_BIG_PRE = "ONE GROUP BID ABOUT"
A_Q = "CASH OR CARD?"
A_SRC = f"ONE MIT EXPERIMENT{DOT}PRELEC & SIMESTER, {PAPER_YEAR}"
A_CASH = "CASH"
A_CARD = "CARD"

# B  the experiment (lines 3, 4, 5)
B_HEAD = "THE MIT AUCTION"
B_R1 = "BIDDERS: SLOAN STUDENTS"
B_R2 = "SEALED BIDS"
B_R3 = f"PRIZE: {TICKETS} TICKETS"
B_R4 = "SOLD-OUT CELTICS GAME"
B_R5 = "PRELEC & SIMESTER"
B_R6 = f"MARKETING LETTERS{DOT}{PAPER_YEAR}"
B_ENV1 = "HALF"
B_ENV1B = "WINNER PAYS"
B_ENV1S = "IN CASH"
B_ENV1C = f"WITHIN {CASH_DAYS_H} HRS"
B_ENV2 = "HALF"
B_ENV2B = "WINNER PAYS"
B_ENV2S = "BY CARD"
B_SEAL = "SEALED BID"

# C  the result (lines 6, 7, 8): 1 note = $1
C_HEAD = "AVERAGE BID"
C_KEY = f"1 NOTE = ${NOTE}"
C_CASH = "CASH"
C_CARD = "CARD"
C_CASH_BID = f"${CASH_BID}"
C_CARD_BID = f"${CARD_BID}"
C_RATIO = f"{float(RATIO):.1f}{X}"                     # 2.1×
C_RATIO_TXT = "THE CASH BID"
C_SRC = f"AVERAGES, ROUNDED{DOT}PRELEC, MIT OCW SLIDES ({OCW_PUB.upper()})"
assert C_CASH_BID == "$29" and C_CARD_BID == "$61" and C_RATIO == "2.1\u00d7"

# D  why (lines 9, 10)
D_HEAD = "WHY?"
D_RB = ["\u201c...THE PLEASURE OF", "CONSUMPTION AND", "THE PAIN OF PAYING.\u201d"]
D_SRC = f"PRELEC & LOEWENSTEIN{DOT}{RB_YEAR}"
D_CASH = "CASH"
D_CARD = "CARD"
D_QUOTE = [  # Prelec, MIT Spectrum 1999, verbatim; not on screen in the final cut (too much to read)
    "\u201cTHE PSYCHOLOGICAL COST OF", "SPENDING A DOLLAR ON A", "CREDIT CARD IS ONLY", "FIFTY CENTS.\u201d"]
D_QUOTE_BY = f"DRAZEN PRELEC{DOT}MIT SPECTRUM{DOT}{SPEC_YEAR}"
assert "\u201c...the pleasure of consumption and the pain of paying.\u201d" == " ".join(D_RB).lower()
assert " ".join(D_QUOTE).lower().strip("\u201c\u201d.") == \
    "the psychological cost of spending a dollar on a credit card is only fifty cents"

# E  fairness (line 11)
E_HEAD = "THE FINE PRINT"
E_TIX = f"TICKETS: CARD +{round(float(PREMIUM_PCT))}%"
E_DIN = "2ND TEST, A DINNER:"
E_DIN2 = f"CARD +{DINNER_PREM_A}%"
E_DIN3 = "OR NO CLEAR GAP"
E_DIN4 = f"(DINNER FOR 4, UP TO ${DINNER_MAX})"
E_SRC1 = "PRELEC, MIT OCW SLIDES"
E_SRC2 = OCW_PUB.upper()
assert E_TIX == "TICKETS: CARD +110%" and E_DIN2 == "CARD +36%"

# F  the lesson (lines 12, 13)
F_T1 = "LIMIT FIRST"
F_T1B = "THEN TAP"
F_LIMIT = "MY LIMIT: $"
F_T2 = "WEEKLY"
F_T2B = "SPENDING CHECK"
F_DAYS = ["M", "T", "W", "T", "F", "S", "S"]
F_NOTE = "NOT FINANCIAL ADVICE"

# the fixed lines (all film long)
SOURCES_TXT = f"SOURCES: PRELEC & SIMESTER, MARKETING LETTERS ({PAPER_YEAR}){DOT}MIT OCW ({OCW_PUB.upper()})" \
              f"{DOT}SEE DESCRIPTION"
DISCLAIMER_TXT = "ONE SMALL STUDY" + DOT + "FOR EDUCATION ONLY" + DOT + "NOT FINANCIAL ADVICE"
