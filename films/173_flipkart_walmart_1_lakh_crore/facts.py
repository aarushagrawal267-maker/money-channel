"""173_flipkart_walmart_1_lakh_crore: every figure the film may say or show (NEW topic, verified 28 Dec 2026).

THE STORY: In May 2018 Walmart agreed to pay about $16 billion (PTI: Rs 1.05 lakh crore) for about 77% of Flipkart;
PTI reported the deal valued Flipkart at $20.8 billion. Flipkart was founded in 2007 by two former Amazon employees,
Sachin Bansal and Binny Bansal (not related), and like Amazon it started as an online bookstore (AFP). By 2018 it
offered over 80 million products in 80+ categories (Walmart). In April 2016 it had bought PhonePe, a payments
start-up (TNM / PTI); Walmart's 2018 release lists PhonePe in the Flipkart Group. In July 2023 Walmart paid $1.4
billion for Tiger Global's remaining stake, a deal that valued Flipkart at $35 billion (Bloomberg). In November 2026
PhonePe handled about 45% of all UPI transactions (NPCI data, via Inc42). Lesson: buyers pay for customers and
habits, not for what a company sells today.

SOURCES (all opened and read 28 Dec 2026; copies of the AFP PDF in scratch 173/src/):
  1. Walmart Inc., press release "Walmart to Invest in Flipkart Group, India's Innovative eCommerce Company",
     May 9, 2018: https://corporate.walmart.com/news/2018/05/09/walmart-to-invest-in-flipkart-group-indias-innovative-ecommerce-company
       "Walmart will pay approximately $16 billion for an initial stake of approximately 77 percent" (subject to
       regulatory approval); "Founded in 2007, Flipkart has led India's eCommerce revolution"; "offering over 80
       million products across 80+ categories"; "PhonePe, India's first UPI based payment app" (a Flipkart Group
       company); includes "$2 billion of new equity funding". No total valuation in the release.
  2. PTI, "Walmart buys 77% stake in Flipkart for $16 bn", 9 May 2018 (Millennium Post's copy of the PTI story; the
     lead's Business Standard copy, https://www.business-standard.com/article/pti-stories/correction-advisory-118051000559_1.html,
     answers 403 to this machine but its search snippet shows the same "$16 billion (Rs 1.05 lakh crore)"):
     https://www.millenniumpost.in/big-stories/walmart-buys-77-stake-in-flipkart-for-16-bn-298736
       "Walmart Inc today said it is buying 77 per cent stake in Flipkart for about USD 16 billion (Rs 1.05 lakh
       crore)"; "... values Flipkart at USD 20.8 billion."
     Other outlets converted at a different rupee rate (IANS: Rs 1,07,662 crore at Rs 67.3; Scroll: Rs 1.07 lakh
     crore), so the film says "PTI" next to the rupee figure and "about" next to the dollars.
  3. AFP (Gulab Chand, Peter Hutchison), "Walmart buys 77% of India's Flipkart for $16 bn", Phys.org, May 9, 2018:
     https://phys.org/news/2018-05-walmart-india-flipkart-e-commerce-mega.pdf
       "Flipkart was founded in 2007 by former Amazon employees Sachin Bansal and Binny Bansal, who are not related.
       Like Amazon, it started as an online bookstore."
  4. The News Minute, "Flipkart acquires payment firm PhonePe", 1 Apr 2016:
     https://www.thenewsminute.com/news/flipkart-acquires-payment-firm-phonepe-41024
       Flipkart acquired "PhonePe, a Bangalore based mobile payments company", "co-founded by ex-Flipkart employees
       Sameer Nigam and Rahul Chari". (The lead's PTI copy on Business Standard, 1 Apr 2016, answers 403; its search
       snippet says "payments start-up PhonePe".)
  5. Bloomberg (Hema Parmar), "Walmart Buys Tiger Global's Flipkart Stake for $1.4 Billion", 30-31 Jul 2023 (the
     lead's bloomberg.com URL answers 403; read in full on Yahoo Finance's syndicated copy):
     https://www.bloomberg.com/news/articles/2023-07-31/walmart-buys-tiger-global-s-flipkart-stake-for-1-4-billion
     https://au.finance.yahoo.com/news/walmart-buys-tiger-global-flipkart-021517559.html
       "Walmart Inc. paid $1.4 billion to buy Tiger Global Management's remaining stake in Flipkart"; "The
       transaction ... valued the Indian e-commerce giant at $35 billion" (per a Tiger Global letter to investors).
  6. Inc42 (Palak Sharma), "Navi Gains UPI Market Share In November, Google Pay And Paytm Slip", 15 Dec 2026:
     https://inc42.com/buzz/navi-gains-upi-market-share-in-november-google-pay-and-paytm-slip/
       "PhonePe's market share remained broadly unchanged at 45.30% in November" (NPCI data); "PhonePe processed
       11.1 Bn transactions worth Rs 14.86 Lakh Cr during the month"; "UPI processed 24.72 Bn transactions in
       November". Cross-check: 11.1 / 24.72 = 44.9%, and productgrowth.in (NPCI app table, accessed 11 Dec 2026)
       gives 11,103.24 million of 24,715.00 million = 44.93%. Both round to "about 45%", which is what the film says
       and shows; the exact 45.30% is only in the description, attributed to Inc42.

  Leads checked:
   - $16 billion for ~77%, founded 2007 (Walmart, 9 May 2018): CONFIRMED (1).
   - USD 16 billion (Rs 1.05 lakh crore), valued at $20.8 billion (PTI, 9-10 May 2018): CONFIRMED (2) on the PTI
     copy; the "Rs 1.39 lakh crore" valuation in rupees was not found in the copy read: NOT USED.
   - founded 2007 by former Amazon employees Sachin and Binny Bansal; started as an online bookstore: CONFIRMED (3).
   - $1.4 billion for Tiger Global's stake, valuing Flipkart at $35 billion (Bloomberg, Jul 2023): CONFIRMED (5).
   - Flipkart acquired payments start-up PhonePe (1 Apr 2016): CONFIRMED (4).
   - PhonePe ~45.30% of UPI transaction volume in Nov 2026 (NPCI via Inc42): CONFIRMED (6); film says "about 45%".
"""
import datetime as dt
from fractions import Fraction

# ------------------------------------------------------------------ sources
WMT_NAME = "Walmart press release: Walmart to Invest in Flipkart Group"
WMT_URL = ("https://corporate.walmart.com/news/2018/05/09/"
           "walmart-to-invest-in-flipkart-group-indias-innovative-ecommerce-company")
WMT_PUB = "May 9, 2018"
PTI_NAME = "PTI: Walmart buys 77% stake in Flipkart for $16 bn (Millennium Post copy)"
PTI_URL = "https://www.millenniumpost.in/big-stories/walmart-buys-77-stake-in-flipkart-for-16-bn-298736"
PTI_URL_BS = "https://www.business-standard.com/article/pti-stories/correction-advisory-118051000559_1.html"
PTI_PUB = "May 9, 2018"
AFP_NAME = "AFP via Phys.org: Walmart buys 77% of India's Flipkart for $16 bn"
AFP_URL = "https://phys.org/news/2018-05-walmart-india-flipkart-e-commerce-mega.pdf"
AFP_PUB = "May 9, 2018"
TNM_NAME = "The News Minute: Flipkart acquires payment firm PhonePe"
TNM_URL = "https://www.thenewsminute.com/news/flipkart-acquires-payment-firm-phonepe-41024"
TNM_PUB = "Apr 1, 2016"
BBG_NAME = "Bloomberg: Walmart Buys Tiger Global's Flipkart Stake for $1.4 Billion"
BBG_URL = "https://www.bloomberg.com/news/articles/2023-07-31/walmart-buys-tiger-global-s-flipkart-stake-for-1-4-billion"
BBG_URL_YAHOO = "https://au.finance.yahoo.com/news/walmart-buys-tiger-global-flipkart-021517559.html"
BBG_PUB = "Jul 31, 2023"
INC42_NAME = "Inc42: Navi Gains UPI Market Share In November, Google Pay And Paytm Slip (NPCI data)"
INC42_URL = "https://inc42.com/buzz/navi-gains-upi-market-share-in-november-google-pay-and-paytm-slip/"
INC42_PUB = "Dec 15, 2026"
READ_ON = dt.date(2026, 12, 28)

# ------------------------------------------------------------------ (1) (2) the 2018 deal
Y_DEAL = 2018
PAID_USD_B = 16                              # "approximately $16 billion" (1), "about USD 16 billion" (2)
STAKE_PCT = 77                               # "approximately 77 percent" (1), "77 per cent" (2)
PAID_INR_LAKH_CR = Fraction("1.05")          # "Rs 1.05 lakh crore" (2, PTI)
PAID_INR_CR = int(PAID_INR_LAKH_CR * 100_000)                            # 1 lakh crore = 1,00,000 crore
assert PAID_INR_CR == 105_000
VALUE_2018_USD_B = Fraction("20.8")          # "values Flipkart at USD 20.8 billion" (2)
assert round(PAID_USD_B / VALUE_2018_USD_B * 100) == STAKE_PCT            # 16 / 20.8 = 76.9% -> 77%
assert round(VALUE_2018_USD_B * STAKE_PCT / 100, 1) == Fraction("16.0")   # 77% of $20.8B = $16.0B
NEW_EQUITY_USD_B = 2                         # "$2 billion of new equity funding" (1): description only
PRODUCTS_M = 80                              # "over 80 million products" (1)
CATEGORIES = 80                              # "across 80+ categories" (1)

# ------------------------------------------------------------------ (3) the start
Y_FOUND = 2007
FOUNDERS = ("SACHIN BANSAL", "BINNY BANSAL")  # former Amazon employees, not related (3)

# ------------------------------------------------------------------ (4) PhonePe
Y_PHONEPE = 2016                             # acquired 1 Apr 2016 (4)
assert Y_FOUND < Y_PHONEPE < Y_DEAL

# ------------------------------------------------------------------ (5) 2023
Y_2023 = 2023
VALUE_2023_USD_B = 35                        # "valued the Indian e-commerce giant at $35 billion" (5)
TIGER_USD_B = Fraction("1.4")                # "paid $1.4 billion" (5)
assert VALUE_2023_USD_B > VALUE_2018_USD_B
assert Y_2023 - Y_DEAL == 5                  # (not spoken as "five years later"; just the years)

# ------------------------------------------------------------------ (6) UPI, Nov 2026
UPI_SHARE_INC42 = Fraction("45.30")          # Inc42, NPCI data, Nov 2026
PHONEPE_TXN_BN = Fraction("11.1")            # Inc42
UPI_TXN_BN = Fraction("24.72")               # Inc42
UPI_SHARE_CALC = PHONEPE_TXN_BN / UPI_TXN_BN * 100                      # 44.90%
assert round(UPI_SHARE_CALC, 1) == Fraction("44.9")
assert round(Fraction("11103.24") / Fraction("24715.00") * 100, 2) == Fraction("44.93")   # productgrowth (NPCI table)
UPI_SHARE = 45                               # "about 45%": every reading rounds to 45
assert round(UPI_SHARE_INC42) == UPI_SHARE and round(UPI_SHARE_CALC) == UPI_SHARE

# ------------------------------------------------------------------ the true-scale stacks: 1 book = $1 billion
BOOK_USD_B = 1
STACK_2018 = VALUE_2018_USD_B / BOOK_USD_B                               # 20.8 books (the top one 0.8 thick)
STACK_WMT = Fraction(PAID_USD_B, BOOK_USD_B)                             # 16 of them gold = Walmart's ~77%
STACK_2023 = Fraction(VALUE_2023_USD_B, BOOK_USD_B)                      # 35 books
assert STACK_2018 == Fraction("20.8") and STACK_WMT == 16 and STACK_2023 == 35
assert round(STACK_WMT / STACK_2018 * 100) == STAKE_PCT
# the swatch card: 10 x 10 = 100 squares, 1 square = 1% of UPI transactions
SWATCH_N = 100
SWATCH_ON = UPI_SHARE
assert SWATCH_ON == 45 and SWATCH_N == 10 * 10


# ------------------------------------------------------------------ number formats
def inr_group(n):
    """Indian digit grouping: 105000 -> '1,05,000'."""
    s = str(int(n))
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:])
        head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts + [tail])


assert inr_group(105000) == "1,05,000" and inr_group(10000000) == "1,00,00,000" and inr_group(999) == "999"
RUPEE = "\u20b9"
DOT = " \u00b7 "

# ------------------------------------------------------------------ every string on screen
# A  the hook (frame 0) and the loop
Q_TOP = "WHY DID WALMART PAY"
HOOK_NUM = f"{RUPEE}{float(PAID_INR_LAKH_CR):.2f}"                       # ₹1.05
HOOK_UNIT = "LAKH CRORE"
Q_BOT = "FOR FLIPKART?"
HOOK_SUB = f"= {RUPEE}{inr_group(PAID_INR_CR)} CRORE{DOT}ABOUT ${PAID_USD_B} BILLION{DOT}PTI, MAY 2018"
HOOK_STAMP = f"{STAKE_PCT}%"                                              # stamped on 'seventy-seven'
HOOK_STAMP_TXT = "OF THE COMPANY"
HOOK_STAMP_SUB = f"WALMART PRESS RELEASE{DOT}{WMT_PUB.upper()}"
# B  books, 2007 (lines 3-4)
B_BOOK = "BOOKS"
B_BOOK_SUB = "ONLINE BOOKSTORE"
B_YEAR = str(Y_FOUND)
B_YEAR_TXT = "FLIPKART FOUNDED"
B_NAMES = FOUNDERS
B_NAME_SUB = "EX-AMAZON"
B_NOTE = "NOT RELATED"
B_SRC = f"AFP{DOT}{AFP_PUB.upper()}"
# C  PhonePe bought (line 5)
C_NAME = "PHONEPE"
C_SUB = "PAYMENTS START-UP"
C_YEAR = f"BOUGHT{DOT}APR {Y_PHONEPE}"
C_SRC = f"THE NEWS MINUTE{DOT}{TNM_PUB.upper()}"
# D  everything (line 6)
D_HEAD = f"BY {Y_DEAL}"
D_NUM = f"{PRODUCTS_M} MILLION+"
D_NUM_A, D_NUM_B = f"{PRODUCTS_M}", "MILLION+"                            # the same, set in two rows
D_NUM_TXT = "PRODUCTS"
D_CATS = ["MOBILES", "ELECTRONICS", "FASHION", "APPLIANCES", "BOOKS"]
D_SUB = f"{CATEGORIES}+ CATEGORIES{DOT}WALMART, {WMT_PUB.upper()}"
# E  the stacks, to scale (lines 7-8)
E_KEY = f"1 BOOK = ${BOOK_USD_B} BILLION"
E_18_YEAR = f"MAY {Y_DEAL}"
E_18_NUM = f"${float(VALUE_2018_USD_B):g}B"                              # $20.8B
E_18_TXT = "THE WHOLE COMPANY"
E_WMT = f"WALMART'S {STAKE_PCT}%"
E_WMT_NUM = f"\u2248 ${PAID_USD_B}B"
E_18_SRC = f"PTI{DOT}{PTI_PUB.upper()}"
E_23_YEAR = f"JUL {Y_2023}"
E_23_NUM = f"${VALUE_2023_USD_B}B"
E_23_TXT = "TIGER GLOBAL DEAL"
E_23_SRC = f"BLOOMBERG{DOT}JUL {Y_2023}"
E_23_SRC2 = f"WALMART BOUGHT TIGER GLOBAL'S STAKE FOR ${float(TIGER_USD_B):g}B"
# F  the twist (line 9)
F_NAME = "PHONEPE"
F_NUM = f"{UPI_SHARE}%"
F_PRE = "ABOUT"
F_TXT = "OF ALL UPI TRANSACTIONS"
F_KEY = "1 SQUARE = 1% OF UPI TRANSACTIONS"
F_SRC = f"NOV 2026{DOT}NPCI DATA VIA INC42"
# G  the lesson (lines 10-11)
G_HEAD = "WHAT BUYERS PAY FOR"
G_BIG = ["CUSTOMERS", "& HABITS"]
G_STRIKE = "TODAY'S PRODUCTS"
G_NOTE = "A LESSON, NOT A STOCK TIP"
# fixed lines
SOURCES_TXT = f"SOURCES: WALMART, PTI, AFP (MAY 2018){DOT}BLOOMBERG (2023){DOT}NPCI VIA INC42 (2026){DOT}SEE DESCRIPTION"
DISCLAIMER_TXT = f"FOR EDUCATION ONLY{DOT}NOT FINANCIAL ADVICE{DOT}NO STOCK TIPS"

# every on-screen string that holds a digit, with its source or formula
FIGURES = {
    HOOK_NUM + " " + HOOK_UNIT: "(2) PTI: Rs 1.05 lakh crore, 9 May 2018",
    HOOK_SUB: "(2) 1.05 lakh crore = 1,05,000 crore (asserted); about $16 billion (1)(2)",
    HOOK_STAMP: "(1) approximately 77 percent",
    HOOK_STAMP_SUB: "(1) date",
    WMT_PUB.upper(): "(1) date (the slip under the 77%)",
    B_YEAR: "(1)(3) founded 2007",
    B_SRC: "(3) date",
    C_YEAR: "(4) 1 Apr 2016",
    C_SRC: "(4) date",
    D_HEAD: "(1) 2018",
    D_NUM: "(1) over 80 million products",
    D_NUM_A: "(1) over 80 million products (row 1 of 80 / MILLION+)",
    D_SUB: "(1) 80+ categories; date",
    E_KEY: "scale",
    E_18_YEAR: "(2) May 2018",
    E_18_NUM: "(2) values Flipkart at USD 20.8 billion (20.8 books)",
    E_WMT: "(1)(2) 77%",
    E_WMT_NUM: "(1)(2) about $16 billion (16 gold books; 16/20.8 = 76.9%, asserted)",
    E_18_SRC: "(2) date",
    E_23_YEAR: "(5) Jul 2023",
    E_23_NUM: "(5) valued at $35 billion (35 books)",
    E_23_SRC: "(5) date",
    E_23_SRC2: "(5) $1.4 billion for Tiger Global's remaining stake",
    F_NUM: "(6) 45.30% (Inc42) / 44.9% (11.1 of 24.72 bn) -> about 45% (45 of 100 squares)",
    F_KEY: "scale",
    F_SRC: "(6) Nov 2026",
}
