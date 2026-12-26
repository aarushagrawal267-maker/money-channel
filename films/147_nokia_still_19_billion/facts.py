"""147_nokia_still_19_billion: every figure the film may say or show (NEW topic, new research, verified 26 Dec 2026).

THE STORY: In 2025 Nokia reported net sales of EUR 19,889 million (2024: EUR 19,220 million). It does not make phones:
on 25 April 2014 it completed the sale of substantially all of its Devices & Services business (Smart Devices and
Mobile Phones) to Microsoft, a deal with a total purchase price of EUR 5,440 million (EUR 3,790 million for the business
plus EUR 1,650 million for a ten-year patent licence). Nokia emerged with three businesses: Nokia Networks (mobile
connectivity infrastructure), HERE (maps) and Nokia Technologies (innovation and licensing; Microsoft only licensed
Nokia's patents). In 2025 its sales came from telecom providers (EUR 15,313M), AI & cloud and mission-critical
enterprise & defense customers (EUR 3,085M) and patent licensees (EUR 1,501M). Nokia-branded phones are made under
licence by HMD (since 2016). Reinvention is the company's own story: it began in 1865 as Fredrik Idestam's wood pulp
mill at the Tammerkoski Rapids, and took its current form in 1967 by merging with Finnish Rubber Works (rubber boots,
founded 1898) and Finnish Cable Works (telephone and power cables, founded 1912); from the mid-1990s to 2014 it was known
for mobile phones. Lesson (the film's advice, not a sourced fact): a famous product can die while the company lives, so
judge the business, not the logo.

PRIMARY SOURCES (all opened 26 Dec 2026; nokia.com pages with curl, HTTP 200; SEC EDGAR with curl, HTTP 200):
  1. Nokia Corporation, "Nokia Corporation Financial Report for Q4 2025 and full year 2025" (stock exchange release,
     29 January 2026): https://www.nokia.com/newsroom/nokia-corporation-financial-report-for-q4-2025-and-full-year-2025/
     - table "FINANCIAL RESULTS, EUR million": Reported results, Net sales Q1-Q4'25 19 889, Q1-Q4'24 19 220, YoY 3%.
       (Comparable net sales 19 904: not used; the film uses the reported figure.)
  2. Nokia Corporation, Annual Report on Form 20-F 2025 (filed with the SEC 5 March 2026):
     https://www.sec.gov/Archives/edgar/data/924613/000162828026015034/nok-20251231.htm
     - selected data: Net sales 2025 19 889, 2024 19 220, 2023 21 138 (EURm).
     - net sales by customer type, 2025 (EURm): Telecom providers 15 313; AI & Cloud and Mission Critical Enterprise &
       Defense 3 085; Licensees 1 501; Other (10); Total 19 889.
     - "Nokia Technologies is responsible for managing Nokia's patent portfolio and monetizing Nokia's intellectual
       property, including patents and technologies." Nokia Technologies net sales 2025 EUR 1 501 million.
     - "In 2016, Nokia entered into a strategic agreement with HMD Global Oy (HMD) granting HMD an exclusive global
       license to create Nokia branded mobile phones and tablets for 10 years ... In August 2023, Nokia and HMD amended
       the licensing agreement so that HMD's exclusive license to create Nokia branded devices would expire by March
       2026. In October 2025, Nokia and HMD agreed to extend the license period for the Nokia-branded feature phones
       until March 2029 for limited countries."
  3. Nokia Corporation, "Nokia completes sale of substantially all of its Devices & Services business to Microsoft"
     (stock exchange release, 25 April 2014):
     https://www.nokia.com/newsroom/nokia-completes-sale-of-substantially-all-of-its-devices--services-business-to-microsoft/
     - "Nokia today announced that it has completed the sale of substantially all of its Devices & Services business to
       Microsoft. The transaction, which also includes an agreement to license patents to Microsoft ..."; "we currently
       expect the total transaction price to be slightly higher than the earlier-announced transaction price of EUR 5.44
       billion after the final adjustments".
  4. Nokia Corporation, Annual Report on Form 20-F 2014 (filed with the SEC 19 March 2015):
     https://www.sec.gov/Archives/edgar/data/924613/000119312515098475/d861743d20f.htm
     - "The Sale of the D&S Business was completed on April 25, 2014. The total purchase price is EUR 5 440 million
       comprising the Sale of the D&S Business and a 10-year non-exclusive license to patents ... The value allocated to
       the Sale of the D&S Business is EUR 3 790 million and the fair value of the mutual patent agreement and the future
       option is EUR 1 650 million."
     - "Nokia emerged with three businesses - Nokia Networks, HERE and Nokia Technologies ... Nokia Networks provides
       trusted mobile connectivity infrastructure and services; HERE is our mapping and location intelligence business;
       and Nokia Technologies is our engine for future innovation and licensing."
     - "Nokia's history dates back to 1865, when mining engineer Fredrik Idestam set up his first wood pulp mill at the
       Tammerkoski Rapids in Southwestern Finland." "In 1967, we took our current form as Nokia Corporation as a result of
       the merger of Idestam's Nokia AB, Finnish Rubber Works, a manufacturer of rubber boots, tires and other rubber
       products founded in 1898, and Finnish Cable Works Ltd, a manufacturer of telephone and power cables founded in
       1912." "From the mid-1990s through to 2014, many came to know Nokia for its mobile phones ... Reinventing itself
       once again, Nokia changed its course". Section title: "150 years of reinvention".
  Secondary, checked (the researcher's lead): finland.fi (thisisFINLAND), "Nokia's tradition of adaptability" (undated,
  accessed 26 Dec 2026): https://finland.fi/business-innovation/nokias-tradition-of-adaptability/ : wood pulp mill near
  Tampere in 1865, rubber boots, Finnish Cable Works, formally merged in 1967 (agrees with the 20-F).
  The lead's exact founding day (12 May 1865, Wikipedia) is not used: the film shows only the year 1865.

Every number shown or spoken is a constant here with its source; anything computed is asserted. The *_TXT strings are
exactly what goes on screen. Importing this module re-runs every check (run it as a script to print the figures).
Currency: euros (EUR); Nokia's fiscal year ends 31 December.

The film's world is THE CABLE WORKS FLOOR AT NIGHT (make_board.py, scene.py), seen from above: a dark concrete factory
floor with painted lane lines, birch-plywood cable drums lying flat, and cables run across the floor between them.
TRUE SCALE: two cables laid side by side, one metre-mark per EUR 1 billion: the 2014 phone deal (EUR 5.44B) and Nokia's
2025 net sales (EUR 19.889B), so the sales cable is 3.66 times as long; the sales cable is split by customer type
(network customers EUR 18.4B in blue, patent licensees EUR 1.5B in gold).
"""
from datetime import date

ACCESSED = date(2026, 12, 26)

# ------------------------------------------------------------------ source dates
FY25_REPORT = date(2026, 1, 29)             # Q4 and full-year 2025 financial report (stock exchange release)
F20_2025_FILED = date(2026, 3, 5)           # Annual Report on Form 20-F 2025, SEC filing date
SALE_DONE = date(2014, 4, 25)               # sale of Devices & Services to Microsoft completed (release, same day)
F20_2014_FILED = date(2015, 3, 19)          # Annual Report on Form 20-F 2014, SEC filing date

# ------------------------------------------------------------------ net sales, EUR million (reported)
NET_SALES_2025 = 19_889                     # Q4/FY2025 report (29 Jan 2026) and 20-F 2025
NET_SALES_2024 = 19_220                     # same sources (description only)
assert round((NET_SALES_2025 / NET_SALES_2024 - 1) * 100) == 3                     # "YoY change 3%"
SALES_YEAR = 2025

# 2025 net sales by customer type, EUR million (20-F 2025)
CUST_TELECOM = 15_313                       # Telecom providers
CUST_AI_ENT = 3_085                         # AI & Cloud and Mission Critical Enterprise & Defense
CUST_LICENSEES = 1_501                      # Licensees (= Nokia Technologies net sales 2025, EUR 1 501 million)
CUST_OTHER = -10                            # Other: eliminations, unallocated items
assert CUST_TELECOM + CUST_AI_ENT + CUST_LICENSEES + CUST_OTHER == NET_SALES_2025
NETWORK_CUSTOMERS = CUST_TELECOM + CUST_AI_ENT                                      # 18 398
NET_EX_LICENSEES = NET_SALES_2025 - CUST_LICENSEES                                  # 18 388 (drawn length of blue)
assert round(NETWORK_CUSTOMERS / 1000, 1) == round(NET_EX_LICENSEES / 1000, 1) == 18.4

# ------------------------------------------------------------------ the 2014 sale to Microsoft, EUR million (20-F 2014)
DEAL_TOTAL = 5_440                          # "total purchase price is EUR 5 440 million" (release: "EUR 5.44 billion")
DEAL_BUSINESS = 3_790                       # value allocated to the Sale of the D&S Business
DEAL_PATENT_LICENCE = 1_650                 # mutual patent agreement and future option
assert DEAL_BUSINESS + DEAL_PATENT_LICENCE == DEAL_TOTAL
SALE_YEAR = SALE_DONE.year                  # 2014

# ------------------------------------------------------------------ the multiple (line 6)
MULT = round(NET_SALES_2025 / DEAL_TOTAL, 1)                                        # 3.7 (3.656)
assert MULT == 3.7 and 3.65 < NET_SALES_2025 / DEAL_TOTAL < 3.66

# ------------------------------------------------------------------ history (20-F 2014)
FOUNDED = 1865                              # Idestam's first wood pulp mill, Tammerkoski Rapids
MERGER = 1967                               # Nokia AB + Finnish Rubber Works + Finnish Cable Works
RUBBER_WORKS_FOUNDED = 1898                 # "a manufacturer of rubber boots, tires and other rubber products"
CABLE_WORKS_FOUNDED = 1912                  # "a manufacturer of telephone and power cables"
PHONES_FROM_TXT = "MID-1990s"               # "From the mid-1990s through to 2014 ... its mobile phones"
assert FOUNDED < RUBBER_WORKS_FOUNDED < CABLE_WORKS_FOUNDED < MERGER < SALE_YEAR < SALES_YEAR
YEARS_SINCE_SALE = SALES_YEAR - SALE_YEAR   # 11 (description: "eleven years after")
assert YEARS_SINCE_SALE == 11

# ------------------------------------------------------------------ HMD licence (20-F 2025; description and one small tag)
HMD_LICENCE_FROM = 2016
HMD_EXCLUSIVE_TO_TXT = "March 2026"
HMD_FEATURE_TO_TXT = "March 2029"

# ------------------------------------------------------------------ TRUE SCALE: one metre-mark per EUR 1 billion
PX_PER_BN = 500.0                           # world px per EUR 1 billion of cable
LEN_SALES = NET_SALES_2025 / 1000 * PX_PER_BN       # 9,944.5 px
LEN_DEAL = DEAL_TOTAL / 1000 * PX_PER_BN            # 2,720 px
LEN_BLUE = NET_EX_LICENSEES / 1000 * PX_PER_BN      # 9,194 px (network customers, incl. the EUR -10M 'other')
LEN_GOLD = CUST_LICENSEES / 1000 * PX_PER_BN        # 750.5 px (patent licensees)
assert abs(LEN_BLUE + LEN_GOLD - LEN_SALES) < 1e-6
assert abs(LEN_SALES / LEN_DEAL - NET_SALES_2025 / DEAL_TOTAL) < 1e-9


# ------------------------------------------------------------------ what goes on screen
MID = "\u00b7"
DASH = "\u2013"
TIMES = "\u00d7"
EUR = "\u20ac"


def bn(v_m, d=1):
    """EUR million -> 'EUR19.9B' (euro sign)."""
    return f"{EUR}{v_m / 1000:.{d}f}B"


SALES_TXT = bn(NET_SALES_2025)              # "€19.9B"
DEAL_TXT = bn(DEAL_TOTAL, 2)                # "€5.44B"
DEAL_BUS_TXT = bn(DEAL_BUSINESS, 2)         # "€3.79B"
DEAL_PAT_TXT = bn(DEAL_PATENT_LICENCE, 2)   # "€1.65B"
NETWORK_TXT = bn(NETWORK_CUSTOMERS)         # "€18.4B"
LICENSEES_TXT = bn(CUST_LICENSEES)          # "€1.5B"
MULT_TXT = f"{MULT}{TIMES}"                 # "3.7×"
PH = "?"                                    # a figure's placeholder until its word is spoken
assert (SALES_TXT, DEAL_TXT, DEAL_BUS_TXT, DEAL_PAT_TXT) == ("\u20ac19.9B", "\u20ac5.44B", "\u20ac3.79B", "\u20ac1.65B")
assert (NETWORK_TXT, LICENSEES_TXT, MULT_TXT) == ("\u20ac18.4B", "\u20ac1.5B", "3.7\u00d7")
SALES_LABEL_TXT = f"NET SALES {MID} FY{SALES_YEAR}"
SALE_DATE_TXT = f"APR {SALE_DONE.day}, {SALE_YEAR}"                                 # "APR 25, 2014"
DEAL_SPLIT_TXT = f"{DEAL_BUS_TXT} PHONE BUSINESS + {DEAL_PAT_TXT} PATENT LICENCE"
assert SALE_DATE_TXT == "APR 25, 2014"
SCALE_KEY_TXT = f"1 MARK = {EUR}1 BILLION"
SOURCES_TXT = "Sources: Nokia FY2025 report (Jan 2026), 20-F 2014 & 2025 \u00b7 see description"
DISCLAIMER_TXT = "Education only \u00b7 not financial advice \u00b7 no endorsement"


def report():
    print(f"net sales 2025 {SALES_TXT} ({NET_SALES_2025}M; 2024 {NET_SALES_2024}M, +3%)")
    print(f"  by customer: telecom {CUST_TELECOM}, AI/cloud/enterprise {CUST_AI_ENT} -> {NETWORK_TXT}; licensees {LICENSEES_TXT}")
    print(f"deal {DEAL_TXT} = {DEAL_BUS_TXT} + {DEAL_PAT_TXT}; multiple {NET_SALES_2025 / DEAL_TOTAL:.3f} -> {MULT_TXT}")
    print(f"cables: sales {LEN_SALES:.1f} px (blue {LEN_BLUE:.1f} + gold {LEN_GOLD:.1f}), deal {LEN_DEAL:.1f} px")
    print(f"history: {FOUNDED} pulp mill; {MERGER} merger (rubber {RUBBER_WORKS_FOUNDED}, cables {CABLE_WORKS_FOUNDED})")


if __name__ == "__main__":
    report()
