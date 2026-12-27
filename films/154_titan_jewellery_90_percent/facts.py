"""154_titan_jewellery_90_percent: every figure the film may say or show (NEW topic, new research, verified 27 Dec 2026).

THE STORY: Titan Company began in 1984 as a watch company (the Tata Group and Tamil Nadu's TIDCO came together; watch
production from 1987). In the 1990s it moved into jewellery: its jewellery plant opened in 1994 and it launched Tanishq
in 1996 (Titan's own annual report and heritage page; its jewellery-division page says the "foray into jewellery began
in 1994 with Tanishq", so the film says "in the nineties"). In the year to 31 March 2026 (FY2025-26), Titan's own
consolidated segment table gives revenue (including other income) of Rs 88,136 crore: Jewellery Rs 79,660 crore
(90.4 %), Watches Rs 5,267 crore (6.0 %), Eyecare Rs 916 crore, Others Rs 2,006 crore, Corporate (unallocated)
Rs 287 crore. So the company named for its watches is, by money, a jewellery business: gold prices and wedding demand
move it more than wristwatches (its annual report names gold prices and "festive and wedding-led occasions" as what
drove the jewellery year). Lesson (the channel's): a company's name is not its business; read where the money comes
from.

SOURCES (all opened 27 Dec 2026; copies in the scratchpad 154/src/):
  1. Titan Company Limited, 42nd Annual Report 2025-26 (published Jul 2026; financial statements dated 8 May 2026;
     AGM 27 Jul 2026): https://www.titancompany.in/sites/default/files/2026-07/Titan%20AR%202026.pdf
     a. Notes to consolidated financial statements, note 27(b) "Segment revenues and segment profit/loss", printed
        page 431 (PDF page 433), Rs in crore, "Revenue (including other income)", year ended 31st March 2026 (2025):
        Watches 5,267 (4,598); Jewellery 79,660 (53,966); Eyecare 916 (801); Others 2,006 (1,275); Corporate
        (unallocated) 287 (302); total 88,136 (60,942). Segment profit: Jewellery 7,209, Watches 824, total 8,082.
        "There is no inter segment revenue."
     b. Consolidated revenue note: "Include sale of gold-ingots aggregating Rs 10,568 crore (Previous year:
        Rs 3,124 crore) to various customers dealing in bullion." (inside the jewellery segment's revenue)
     c. Journey timeline (printed page 8): "1984 Incorporated the Company"; "1987 Commenced the production of
        watches"; "1994 Inaugurated the Jewellery facility"; "1996 Launched Tanishq". Page 4: "Titan's story began in
        1984, when the Tata Group and TIDCO came together"; "What started as a watch company has since evolved into
        one of India's leading lifestyle companies".
     d. Management Discussion & Analysis, Jewellery Division: "The Financial Year 2025-26 was a year that saw a
        continued rise in gold prices, from about 33% year on year in Quarter 1 to 78% year on year in Quarter 4";
        "The volatile gold prices impacted consumer sentiment"; jewellery growth "driven by resilient consumer demand,
        continued premiumisation and strong traction across festive and wedding-led occasions". Risk map: "Gold
        Price Fluctuation".
  2. Titan Company, "Our heritage": https://www.titancompany.in/our-heritage  ("1984: Incorporation of Titan
     Company Limited"; "1996: Tanishq jewellery launch"). Page undated (lists 2026 milestones).
  3. Titan Company, Jewellery division: https://www.titancompany.in/business-division/jewellery-division
     ("Titan's foray into jewellery began in 1994 with Tanishq"). Undated.
  4. Titan Company, "Titan crosses Rs 75,000 crores in FY 2025-26, grows 46% for the quarter" (results, May 2026):
     https://www.titancompany.in/news/titan-FY26-results  (Q4 FY26 consolidated total income Rs 20,300 crore,
     jewellery Rs 18,195 crore, +50 %, excl. bullion and digi-gold). Context only, not shown.
  Leads from the brief, checked:
   - Goodreturns, May 8, 2026 (jewellery Rs 79,660 crore, over 90 %; watches Rs 5,267 crore, about 6 %; revenue
     Rs 88,136 crore): CONFIRMED against the annual report's segment table (1a), which is the basis used here.
   - Titan results page (crossed Rs 75,000 crore; Q4 jewellery +50 % to Rs 18,195 crore excl. bullion and
     digi-gold): CONFIRMED (4); not used (a quarter, and a different base).
   - Business Today, May 8, 2026 (FY26 consolidated total income Rs 76,078 crore; PAT Rs 5,073 crore): a different
     base (total income without bullion); not used. The brief's rule: take the share from the annual report table.

Every number shown or spoken is a constant here with its source; anything computed is asserted. The *_TXT strings are
exactly what goes on screen (Indian digit grouping). Importing this module re-runs every check.

The film's world is THE JEWELLER'S SHOWCASE AT NIGHT (make_board.py, scene.py), seen from above. TRUE SCALE: one watch
dial = all of FY2025-26 segment revenue: its 60 minutes are 100 %, so jewellery fills 54.2 minutes, watches 3.6.
"""
from datetime import date

ACCESSED = date(2026, 12, 27)
MID = "\u00b7"
RS = "\u20b9"

# ------------------------------------------------------------------ sources (name, url, date)
AR_URL = "https://www.titancompany.in/sites/default/files/2026-07/Titan%20AR%202026.pdf"   # (1) Jul 2026
AR_NAME = "Titan Company Annual Report 2025-26"
AR_PUBLISHED = date(2026, 7, 1)          # month of publication (file path 2026-07; BRSR notice to NSE 3 Jul 2026)
AR_FS_DATE = date(2026, 5, 8)            # financial statements and auditors' report dated 8 May 2026
FY_END = date(2026, 3, 31)               # FY2025-26 = 1 Apr 2025 .. 31 Mar 2026
HERITAGE_URL = "https://www.titancompany.in/our-heritage"                                  # (2) undated
JEWEL_DIV_URL = "https://www.titancompany.in/business-division/jewellery-division"         # (3) undated
RESULTS_URL = "https://www.titancompany.in/news/titan-FY26-results"                        # (4) May 2026

# ------------------------------------------------------------------ FY2025-26 segment revenue, Rs crore (1a)
# "Revenue (including other income)", consolidated, year ended 31 March 2026
SEG = {"JEWELLERY": 79_660, "WATCHES": 5_267, "EYECARE": 916, "OTHERS": 2_006, "CORPORATE": 287}
TOTAL = 88_136
assert sum(SEG.values()) == TOTAL                                  # the table adds up
JEWEL, WATCH = SEG["JEWELLERY"], SEG["WATCHES"]
REST = TOTAL - JEWEL - WATCH                                       # eyecare + others + corporate
assert REST == 916 + 2_006 + 287 == 3_209
SEG_FY25 = {"JEWELLERY": 53_966, "WATCHES": 4_598, "EYECARE": 801, "OTHERS": 1_275, "CORPORATE": 302}   # not shown
assert sum(SEG_FY25.values()) == 60_942

JEWEL_SHARE = JEWEL / TOTAL                                        # 0.90383
WATCH_SHARE = WATCH / TOTAL                                        # 0.05976
REST_SHARE = REST / TOTAL                                          # 0.03641
assert JEWEL_SHARE > 0.90                                          # "over ninety percent"
assert f"{100 * JEWEL_SHARE:.1f}" == "90.4"
assert f"{100 * WATCH_SHARE:.1f}" == "6.0" and round(100 * WATCH_SHARE) == 6       # "about six percent"
assert JEWEL / WATCH > 15                                          # (not said: 15.1 x)

BULLION = 10_568                       # (1b) gold-ingot sales inside the jewellery segment (description only)
JEWEL_EX_BULLION_SHARE = (JEWEL - BULLION) / (TOTAL - BULLION)     # 0.8907: still ~89 % without bullion
assert 0.89 < JEWEL_EX_BULLION_SHARE < 0.90

SEG_PROFIT = {"JEWELLERY": 7_209, "WATCHES": 824}                  # (1a) not shown

# ------------------------------------------------------------------ the TRUE-SCALE dial: 60 minutes = 100 %
JEWEL_MIN = 60 * JEWEL_SHARE                                       # 54.23 minutes of the hour
WATCH_MIN = 60 * WATCH_SHARE                                       # 3.59
REST_MIN = 60 * REST_SHARE                                         # 2.18
assert abs(JEWEL_MIN + WATCH_MIN + REST_MIN - 60) < 1e-9
assert 54 < JEWEL_MIN < 55                                         # "over fifty-four minutes of the hour"
assert WATCH_MIN < 4                                               # "watches get less than four"
assert f"{JEWEL_MIN:.1f}" == "54.2" and f"{WATCH_MIN:.1f}" == "3.6"

# ------------------------------------------------------------------ history (1c), (2), (3)
INCORPORATED = 1984                    # (1c) "1984 Incorporated the Company"; (2) "1984: Incorporation of ..."
WATCH_PRODUCTION = 1987                # (1c) "1987 Commenced the production of watches"
JEWEL_PLANT = 1994                     # (1c) "1994 Inaugurated the Jewellery facility"; (3) "began in 1994"
TANISHQ_LAUNCH = 1996                  # (1c) "1996 Launched Tanishq"; (2) "1996: Tanishq jewellery launch"
assert 1990 <= JEWEL_PLANT < TANISHQ_LAUNCH < 2000                 # "in the nineties"
assert INCORPORATED < WATCH_PRODUCTION < JEWEL_PLANT

# ------------------------------------------------------------------ gold prices (1d), Titan's own words
GOLD_YOY_Q1 = 33                       # "about 33% year on year in Quarter 1" (FY2025-26)
GOLD_YOY_Q4 = 78                       # "78% year on year in Quarter 4"
assert GOLD_YOY_Q4 > GOLD_YOY_Q1


# ------------------------------------------------------------------ on-screen text (exactly as drawn)
def inr(v):
    """Indian digit grouping: 79660 -> '79,660', 1234567 -> '12,34,567'."""
    s = str(int(v))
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


assert inr(79_660) == "79,660" and inr(88_136) == "88,136" and inr(1_234_567) == "12,34,567" and inr(916) == "916"

FY_TXT = "FY2025-26"
SHARE_TXT = f"{100 * JEWEL_SHARE:.1f}%"                    # "90.4%"
WATCH_SHARE_TXT = f"{100 * WATCH_SHARE:.1f}%"              # "6.0%"
REST_SHARE_TXT = f"{100 * REST_SHARE:.1f}%"                # "3.6%"
TOTAL_TXT = RS + inr(TOTAL)                                # "₹88,136"
JEWEL_TXT = RS + inr(JEWEL)                                # "₹79,660"
WATCH_TXT = RS + inr(WATCH)                                # "₹5,267"
JEWEL_MIN_TXT = f"{JEWEL_MIN:.1f} MIN"                     # "54.2 MIN"
WATCH_MIN_TXT = f"{WATCH_MIN:.1f} MIN"                     # "3.6 MIN"
assert (SHARE_TXT, WATCH_SHARE_TXT, TOTAL_TXT, JEWEL_TXT, WATCH_TXT) == ("90.4%", "6.0%", "\u20b988,136",
                                                                         "\u20b979,660", "\u20b95,267")

Q_TXT = ["HOW DOES", "TITAN REALLY", "MAKE MONEY?"]          # the hook question (3 lines)
HOOK_TAG_A = ["OF REVENUE:", "JEWELLERY"]                    # under the big 90.4%
HOOK_TAG_B = ["JEWELLERY:", JEWEL_MIN_TXT]                   # the same tag turned over (lines 9-10)
WATCH_TAG_A = ["WATCHES:", WATCH_SHARE_TXT]
WATCH_TAG_B = ["WATCHES:", WATCH_MIN_TXT]
UNDER_TAG_A = [FY_TXT + " " + MID + " SEGMENT REVENUE " + MID + " TITAN ANNUAL REPORT"]
UNDER_TAG_B = ["60 MIN = ALL OF " + FY_TXT + " REVENUE"]

Y1984_TXT = "1984"
WATCHCO_TAG = ["STARTED WITH WATCHES"]
JV_TAG = ["TATA GROUP + TIDCO"]
WATCHPROD_TAG = ["WATCH PRODUCTION FROM 1987", "TITAN ANNUAL REPORT 2025-26"]

Y1990_TXT = "1990s"
TANISHQ_TXT = "TANISHQ"
TANISHQ_TAG = ["JEWELLERY PLANT 1994", "TANISHQ LAUNCHED 1996", "TITAN ANNUAL REPORT 2025-26"]

PAGE_HEAD_TXT = "TITAN COMPANY " + MID + " ANNUAL REPORT 2025-26"
SEG_HEAD_TXT = "SEGMENT REVENUE"
SEG_SUB_TXT = "INCL. OTHER INCOME " + MID + " YEAR TO 31 MAR 2026"
CRORE_TXT = RS + " CRORE"
ROWS = [("JEWELLERY", inr(JEWEL)), ("WATCHES", inr(WATCH)), ("EYECARE", inr(SEG["EYECARE"])),
        ("OTHERS", inr(SEG["OTHERS"])), ("CORPORATE", inr(SEG["CORPORATE"]))]
TOTAL_ROW = ("TOTAL", inr(TOTAL))
JEWEL_OF_TXT = SHARE_TXT + " OF TOTAL"                       # "90.4% OF TOTAL"
WATCH_OF_TXT = WATCH_SHARE_TXT + " OF TOTAL"                 # "6.0% OF TOTAL"
REC_TXT = "RECREATION OF NOTE 27, CONSOLIDATED SEGMENT TABLE"
NUM_PH = "\u2014 \u2014 \u2014"                              # a blank figure until it is spoken

GOLD_TXT = "GOLD PRICES"
GOLD_Q1_TXT = f"ABOUT {GOLD_YOY_Q1}%"
GOLD_Q4_TXT = f"{GOLD_YOY_Q4}%"
GOLD_TAG = ["GOLD PRICE, YEAR ON YEAR", FY_TXT + " " + MID + " TITAN ANNUAL REPORT"]
WED_TXT = "+ WEDDINGS"
MORE_TAG = ["MATTER MORE THAN"]
WRIST_TXT = "WRISTWATCHES"

LESSON_TXT = ["A NAME IS NOT", "A BUSINESS"]
LESSON_TAG = ["FOLLOW THE MONEY,", "NOT THE NAME"]
NFA_TAG = ["NOT FINANCIAL ADVICE"]

# ------------------------------------------------------------------ fixed lines
SOURCES_TXT = "Sources: Titan Company Annual Report 2025-26 " + MID + " see description"
DISCLAIMER_TXT = "For education only " + MID + " not financial advice"

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper():
            print(f"{k:24s} {v}")
