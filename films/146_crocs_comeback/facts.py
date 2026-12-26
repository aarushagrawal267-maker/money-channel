"""146_crocs_comeback: every figure the film may say or show (NEW topic, new research, verified 26 Dec 2026).

THE STORY: Crocs boomed (revenue $354.7M in 2006, $847.4M in 2007: more than doubled) and, to meet demand, added
production capacity, warehouse space and inventory. In 2008 demand fell: revenue dropped 14.8% to $721.6M, the
company lost $185.1M, its shares traded as low as $0.79 (Q4 2008; Q4 2007 high $75.21), and its auditors raised
substantial doubt about its ability to continue as a going concern. It shut its Canadian and Brazilian factories, cut
staff and discretionary spending. In July 2014 it announced a plan to streamline the product line (fewer SKUs), close or
convert about 75-100 company-owned stores and focus on its core molded footwear. In 2024 revenue hit a record $4.1B
($4,102.1M, 5.7 times 2008; includes the HEYDUDE brand bought in 2022). Lesson (the film's advice, not a sourced fact):
fads die when supply runs ahead of demand; brands survive when they fix the basics.

PRIMARY SOURCES (opened 26 Dec 2026; SEC EDGAR pages with curl, HTTP 200; the Crocs investor pages via WebFetch):
  1. Crocs, Inc. Form 10-K for fiscal 2008, filed with the SEC Mar 17, 2009 (audited):
     https://www.sec.gov/Archives/edgar/data/1334036/000104746909002818/a2190961z10-k.htm
     - Selected data (in thousands): Revenues 2008 $721,589; 2007 $847,350; 2006 $354,728. Net income (loss) 2008
       $(185,076); 2007 $168,228.
     - "We incurred losses of $185.1 million in the year ended December 31, 2008 and experienced a decline in revenues
       from $847.4 million for the year ended December 31, 2007 to $721.6 million for the year ended December 31, 2008."
     - "Revenues decreased 14.8%, or $125.8 million, to $721.6 million"
     - "Our auditors have expressed substantial doubt about our ability to continue as a going concern."
     - "We experienced rapid growth in our revenues and earnings from our inception through December 31, 2007 and had
       difficulty meeting customer demand for our footwear products. During this period, we significantly increased
       production capacity, warehouse space and inventory in an effort to meet demand. This pattern changed in 2008."
     - "Those actions included the closing of our Canadian and Brazilian manufacturing operations, personnel
       reductions, and reductions in certain discretionary spending."
     - Item 5, high and low per-share sales prices (NASDAQ): three months ended December 31, 2008: high $3.69, low $0.79;
       three months ended December 31, 2007: high $75.21, low $33.75.
     - Balance sheet: inventories Dec 31, 2008 $143,205; Dec 31, 2007 $248,391 (thousands).
  2. Crocs, Inc. press release, "Crocs, Inc. Reports Fiscal 2008 Fourth Quarter and Annual Financial Results"
     (Feb 19, 2009), the researcher's lead: https://investors.crocs.com/news-and-events/press-releases/press-release-details/2009/CROCS-INC-REPORTS-FISCAL-2008-FOURTH-QUARTER-AND-ANNUAL-FINANCIAL-RESULTS/default.aspx
     - revenue $721.6M (down 14.8%; 2007 $847.4M, not the lead's $847.3M); "a net loss of $183.6 million or ($2.22) per
       diluted share". This preliminary loss was superseded by the audited 10-K four weeks later: $185.1M, ($2.24) per
       diluted share. The film uses the audited $185.1M (the "$185 million" some outlets give, e.g. CNBC 2020, is this
       figure, not an error). Said in the description.
  3. Crocs, Inc. Form 8-K, Exhibit 99.1, "Crocs, Inc. Reports Second Quarter 2014 Financial Results, Announces Strategic
     Plan for Driving Business Improvement" (Jul 21, 2014):
     https://www.sec.gov/Archives/edgar/data/0001334036/000110465914052535/a14-17453_1ex99d1.htm
     - "First, Crocs intends to focus on its core molded footwear heritage"; "The company will streamline the product
       portfolio, eliminate non-core product development"; "a reduction of the SKU proliferation"; "The company intends
       to close or convert approximately 75 to 100 company-owned retail locations around the world"
  4. Crocs, Inc. Form 10-K for fiscal 2024, filed Feb 13, 2025:
     https://www.sec.gov/Archives/edgar/data/1334036/000133403625000009/crox-20241231.htm  and the release "Crocs, Inc.
     Reports Record 2024 Results with Annual Revenues of $4.1 Billion, Growing 4% Over 2023" (Feb 13, 2025):
     https://investors.crocs.com/news-and-events/press-releases/press-release-details/2025/Crocs-Inc.-Reports-Record-2024-Results-with-Annual-Revenues-of-4.1-Billion-Growing-4-Over-2023/
     - Revenues 2024 $4,102,108 (thousands), up 3.5% from $3,962,347; Crocs Brand $3,277,967, HEYDUDE Brand $824,141.
     - "Our Classic Clog is our icon"
  5. Crocs, Inc. Form 10-K for fiscal 2025, filed Feb 12, 2026 (to check "record"):
     https://www.sec.gov/Archives/edgar/data/1334036/000133403626000006/crox-20251231.htm
     - Revenues 2025 $4,040,647 (thousands), down 1.5%: 2024 is still the record year.
  Secondary, checked: CNBC, "How Crocs turned a widely-mocked clog into a billion-dollar brand" (May 21, 2020): "Crocs
  lost over $185 million that year." (https://www.cnbc.com/video/2020/05/21/how-crocs-turned-a-widely-mocked-clog-into-a-billion-dollar-brand.html)
  The lead's Nasdaq article (Jun 6, 2011; peak $75.21 Oct 2007, low $0.79 Nov 2008) did not open (HTTP 503); its two
  prices are confirmed by the 10-K's Item 5 table (quarters, so the film says Q4 2007 / Q4 2008, not the months).

Every number shown or spoken is a constant here with its source; anything computed is asserted. The *_TXT strings are
exactly what goes on screen. Importing this module re-runs every check (run it as a script to print the figures).
Currency: US dollars; fiscal years end Dec 31.

The film's world is THE MOULD SHOP AFTER THE SHIFT (make_board.py, scene.py): a foam-clog moulding plant at night,
the story built from cut foam sheets clamped to a steel mould wall. TRUE SCALE: one lit vent hole in a perforated foam
sheet = $10 million of revenue (rounded to the nearest hole), so 2008's 72 holes against 2024's 410 show the 5.7x; the
share-price bars are to scale too (1 world px = $0.025).
"""
from datetime import date

ACCESSED = date(2026, 12, 26)

# ------------------------------------------------------------------ sources (dates)
K08_FILED = date(2009, 3, 17)                 # Form 10-K FY2008, filed (EDGAR index: Filing Date 2009-03-17)
PR08_DATE = date(2009, 2, 19)                 # the FY2008 results release (preliminary loss $183.6M)
PLAN14_DATE = date(2014, 7, 21)               # 8-K Ex. 99.1, the strategic plan
K24_FILED = date(2025, 2, 13)                 # Form 10-K FY2024 (and the record-2024 release, same date)
K25_FILED = date(2026, 2, 12)                 # Form 10-K FY2025

# ------------------------------------------------------------------ revenue, $ thousands (10-K FY2008; 10-K FY2024/25)
REV_2006 = 354_728                            # 10-K FY2008 selected data
REV_2007 = 847_350                            # 10-K FY2008: "$847.4 million"
REV_2008 = 721_589                            # 10-K FY2008: "$721.6 million"
REV_2023 = 3_962_347                          # 10-K FY2024
REV_2024 = 4_102_108                          # 10-K FY2024 (record; release: "$4.1 Billion")
REV_2025 = 4_040_647                          # 10-K FY2025 (lower: 2024 is still the record)
REV_2024_CROCS = 3_277_967                    # Crocs Brand, 2024 (description only)
REV_2024_HEYDUDE = 824_141                    # HEYDUDE Brand, 2024 (bought Feb 2022; description / small note)
assert REV_2024_CROCS + REV_2024_HEYDUDE == REV_2024
assert REV_2024 > REV_2025 and REV_2024 > REV_2023                       # the record still stands
assert round((REV_2024 / REV_2023 - 1) * 100, 1) == 3.5                  # "up 3.5%" (headline rounds to 4%)
assert round((1 - REV_2008 / REV_2007) * 100, 1) == 14.8                 # "decreased 14.8%"
assert REV_2007 / REV_2006 > 2                                           # "more than doubled" (2.39x)
DROP_PCT = 14.8                                                          # shown small on line 5


def m1(v):
    """$ thousands -> millions, one decimal (as the company writes it)."""
    return round(v / 1000, 1)


assert (m1(REV_2006), m1(REV_2007), m1(REV_2008)) == (354.7, 847.4, 721.6)
assert round(REV_2024 / 1e6, 1) == 4.1 and round(REV_2025 / 1e6, 2) == 4.04

# ------------------------------------------------------------------ the loss (10-K FY2008, audited)
LOSS_2008 = 185_076                           # $ thousands, net loss 2008 ("losses of $185.1 million")
LOSS_2008_PRELIM = 183_600                    # $ thousands, the Feb 19, 2009 release (superseded; description only)
assert m1(LOSS_2008) == 185.1
NET_2007 = 168_228                            # $ thousands, 2007 net income (checked, not shown)

# ------------------------------------------------------------------ inventory (10-K FY2008 balance sheet)
INV_2007 = 248_391                            # $ thousands, Dec 31, 2007
INV_2008 = 143_205                            # $ thousands, Dec 31, 2008 (checked, not shown)
assert m1(INV_2007) == 248.4

# ------------------------------------------------------------------ share price (10-K FY2008, Item 5, NASDAQ)
PX_HIGH_Q4_2007 = 75.21                       # $ per share, high, three months ended Dec 31, 2007
PX_LOW_Q4_2008 = 0.79                         # $ per share, low, three months ended Dec 31, 2008
assert PX_LOW_Q4_2008 / PX_HIGH_Q4_2007 < 0.011                          # about 1% of the high (not said)

# ------------------------------------------------------------------ the 2014 plan (8-K Ex. 99.1, Jul 21, 2014)
PLAN_YEAR = 2014
STORES_LO, STORES_HI = 75, 100                # "close or convert approximately 75 to 100 company-owned retail locations"

# ------------------------------------------------------------------ the record and the multiple
RECORD_YEAR = 2024
MULT = round(REV_2024 / REV_2008, 1)          # 5.7 ("5.7x 2008")
assert MULT == 5.7 and 5.68 < REV_2024 / REV_2008 < 5.69

# ------------------------------------------------------------------ TRUE SCALE: 1 lit hole = $10 million of revenue
USD_PER_HOLE = 10_000                         # $ thousands per hole
HOLES_2006 = round(REV_2006 / USD_PER_HOLE)   # 35
HOLES_2007 = round(REV_2007 / USD_PER_HOLE)   # 85
HOLES_2008 = round(REV_2008 / USD_PER_HOLE)   # 72
HOLES_2024 = round(REV_2024 / USD_PER_HOLE)   # 410
assert (HOLES_2006, HOLES_2007, HOLES_2008, HOLES_2024) == (35, 85, 72, 410)
assert abs(HOLES_2024 / HOLES_2008 - REV_2024 / REV_2008) < 0.01         # the holes keep the 5.7x
HOLES_LOST_08 = HOLES_2007 - HOLES_2008       # 13 holes go dark in 2008
assert HOLES_LOST_08 == 13
INV_BOXES = round(INV_2007 / USD_PER_HOLE)    # 25 crates of inventory at the same $10M unit (line 4)
assert INV_BOXES == 25

# share-price bars (true scale): 1 world px = $0.025
USD_PER_PX_PRICE = 0.025
BAR_HIGH = PX_HIGH_Q4_2007 / USD_PER_PX_PRICE   # 3,008.4 px
BAR_LOW = PX_LOW_Q4_2008 / USD_PER_PX_PRICE     # 31.6 px
assert abs(BAR_HIGH - 3008.4) < 0.01 and abs(BAR_LOW - 31.6) < 0.01

# ------------------------------------------------------------------ what goes on screen
MID = "\u00b7"
DASH = "\u2013"
TIMES = "\u00d7"
ARROW = "\u2192"


def musd(v):
    """$ thousands -> '$185.1M'."""
    return f"${m1(v):,.1f}M"


LOSS_TXT = musd(LOSS_2008)                    # "$185.1M"
REV06_TXT = musd(REV_2006)                    # "$354.7M"
REV07_TXT = musd(REV_2007)                    # "$847.4M"
REV08_TXT = musd(REV_2008)                    # "$721.6M"
REV24_TXT = f"${REV_2024 / 1e6:.1f}B"         # "$4.1B"
REV25_TXT = f"${REV_2025 / 1e6:.2f}B"         # "$4.04B"
INV07_TXT = musd(INV_2007)                    # "$248.4M"
PX_HIGH_TXT = f"${PX_HIGH_Q4_2007:.2f}"       # "$75.21"
PX_LOW_TXT = f"${PX_LOW_Q4_2008:.2f}"         # "$0.79"
PX_LOW_CENTS_TXT = f"{round(PX_LOW_Q4_2008 * 100)}\u00a2"   # "79¢"
DROP_TXT = f"DOWN {DROP_PCT}%"                # "DOWN 14.8%"
MULT_TXT = f"{MULT}{TIMES}"                   # "5.7×"
STORES_TXT = f"{STORES_LO}{DASH}{STORES_HI}"  # "75–100"
PH = "?"                                      # a figure's placeholder until its word is spoken
assert (LOSS_TXT, REV06_TXT, REV07_TXT, REV08_TXT, REV24_TXT) == ("$185.1M", "$354.7M", "$847.4M", "$721.6M", "$4.1B")
assert (PX_HIGH_TXT, PX_LOW_TXT, PX_LOW_CENTS_TXT, MULT_TXT, REV25_TXT) == ("$75.21", "$0.79", "79\u00a2", "5.7\u00d7", "$4.04B")
assert INV07_TXT == "$248.4M"
LOSS_YEAR, Y2006, Y2007 = 2008, 2006, 2007     # fiscal years (Dec 31 year ends) shown beside the figures
INV_LABEL_TXT = f"INVENTORY, DEC 31, {Y2007}"
PX_HIGH_LABEL_TXT = f"Q4 {Y2007} HIGH"          # three months ended Dec 31, 2007 (10-K FY2008 Item 5)
PX_LOW_LABEL_TXT = f"Q4 {LOSS_YEAR} LOW"        # three months ended Dec 31, 2008
PLAN_TXT = f"JUL {PLAN_YEAR} PLAN"
PLAN_SRC_TXT = f"CROCS 8-K \u00b7 JUL 21, {PLAN_YEAR}"
assert PLAN14_DATE.year == PLAN_YEAR and K08_FILED.year == LOSS_YEAR + 1
assert PLAN_SRC_TXT.endswith(f"JUL {PLAN14_DATE.day}, {PLAN14_DATE.year}")
HOLE_KEY_TXT = "1 LIT HOLE = $10 MILLION OF SALES"
HOLE_NOTE_TXT = "ROUNDED TO THE NEAREST HOLE"
QUOTE_TXT = ("\u201cSUBSTANTIAL DOUBT", "ABOUT OUR ABILITY", "TO CONTINUE AS A", "GOING CONCERN\u201d")
QUOTE_SRC_TXT = "CROCS 2008 ANNUAL REPORT (10-K) \u00b7 MAR 17, 2009"
assert K08_FILED == date(2009, 3, 17) and QUOTE_SRC_TXT.endswith(f"MAR {K08_FILED.day}, {K08_FILED.year}")
SOURCES_TXT = "Sources: Crocs 10-K filings (FY2008, FY2024), Jul 2014 plan \u00b7 see description"
DISCLAIMER_TXT = "Education only \u00b7 not financial advice \u00b7 no endorsement"


def report():
    print(f"revenue 2006 {REV06_TXT}  2007 {REV07_TXT}  2008 {REV08_TXT} ({DROP_TXT})  2024 {REV24_TXT}  2025 {REV25_TXT}")
    print(f"loss 2008 {LOSS_TXT} (release said $183.6M)  inventory end-2007 {INV07_TXT}")
    print(f"share price Q4 2007 high {PX_HIGH_TXT}, Q4 2008 low {PX_LOW_TXT}")
    print(f"holes: 2006 {HOLES_2006}, 2007 {HOLES_2007}, 2008 {HOLES_2008}, 2024 {HOLES_2024}; x{MULT}")
    print(f"price bars: {BAR_HIGH:.1f} px vs {BAR_LOW:.1f} px")


if __name__ == "__main__":
    report()
