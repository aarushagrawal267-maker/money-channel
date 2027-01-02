"""197_dmart_4_81_per_100: every figure the film may say or show (NEW topic, verified 2 Jan 2027 UTC).

THE STORY: Avenue Supermarts Ltd (it runs the DMart stores) kept Rs 4.81 of net profit from every Rs 100 of revenue
from operations in FY2025-26 (the year to 31 March 2026), on STANDALONE audited results: revenue Rs 66,96,803 lakh
(= Rs 66,968 crore), net profit Rs 3,22,393 lakh (= Rs 3,224 crore). Split Rs 100 of revenue: cost of goods sold
(purchases minus the stock build-up) Rs 85.70, employee benefits Rs 2.02, other expenses Rs 4.43, depreciation Rs 1.40
+ finance costs Rs 0.19 (shown together as Rs 1.59), tax Rs 1.63, plus other income Rs 0.19, leaves Rs 4.81. The
two-decimal parts do NOT add to the paisa (100 + 0.19 - 95.37 = 4.82, not 4.81), so the split carries a ROUNDED tag
(brief, check 2). The BRSR names the plan "Every Day Low Cost / Every Day Low Price (EDLC/EDLP) strategy ... offering
low prices on an everyday basis by achieving low procurement and operations cost rather than as special promotion".
From the 31 March 2026 balances: year-end stock = about 36 days of cost of goods (5,63,044 / 57,39,112 x 365 = 35.8);
trade payables = about 8 days of purchases (1,27,344 / 58,21,611 x 365 = 8.0). 500 stores at 31 March 2026 (BRSR).
These are STANDALONE figures only: no consolidated figure (the group with DMart Ready and other subsidiaries) is used.
No share price, valuation, market share, store ownership or founder story. INR only.

ACCESS NOTE (2 Jan 2027 UTC): both primaries were downloaded with curl into empty scratch folders and read there:
  - the NSE iXBRL results page (HTTP 200, 137,798 bytes) -> /tmp/claude-0/s/304593061043/scratchpad/197/dl1/xbrl.html
  - the BRSR PDF (HTTP 200, 460,240 bytes, 41 pages) -> /tmp/claude-0/s/304593061043/scratchpad/197/dl2/brsr.pdf
Every figure below was read from those files (text extracted in scratch 197/xbrl_text.txt and brsr.txt). Q3 FY27 (year
to 31 Mar 2027) check: two WebSearches (2 Jan 2027) found no NSE/BSE filing or company release with a 31 Dec 2026 store
count (only a news site's unsourced "528"), so no later count is mentioned anywhere.

SOURCES
  1. Avenue Supermarts Ltd, Integrated Filing (Ind AS) - financial results for the quarter and year ended 31 March 2026,
     STANDALONE, AUDITED, board meeting 2 May 2026 (14:35-16:00), amounts in Rs lakh, iXBRL on NSE (file stamped
     02052026191318 = 2 May 2026 19:13):
     https://nsearchives.nseindia.com/corporate/ixbrl/INTEGRATED_FILING_INDAS_155301_02052026191318_iXBRL_WEB.html
     Year to date (01-04-2025 to 31-03-2026): Revenue from operations 66,96,803.00; Other income 12,802.00; Purchases
     of stock-in-trade 58,21,611.00; Changes in inventories (82,499.00); Employee benefit expense 1,35,242.00; Finance
     costs 12,993.00; Depreciation, depletion and amortisation expense 93,481.00; Other Expenses 2,96,927.00; Total
     expenses 62,77,755.00; Profit before tax 4,31,850.00; Total tax expenses 1,09,457.00; Net Profit 3,22,393.00;
     Paid-up equity share capital 65,196.00 (face value 10). Statement of assets and liabilities at 31-03-2026:
     Inventories 5,63,044.00; Total Trade payable (current) 1,27,344.00. "Nature of report standalone or consolidated:
     Standalone"; "Whether results are audited or unaudited: Audited".
  2. Avenue Supermarts Ltd, Business Responsibility and Sustainability Report for FY 2025-26 (part of the Annual
     Report FY 2025-26), filed on NSE with a cover letter dated 23rd July, 2026:
     https://nsearchives.nseindia.com/corporate/DMART_23072026180842_ASLBRSR202526.pdf
     p. 85 (Q18): Number of Stores 500, Number of Offices** 90 ("**Includes Offices and Distribution Centers");
     p. 85 (Q19): "15 States, 1 Union Territory and National Capital Region"; p. 85 (Q13): disclosures "pertain to
     AVENUE SUPERMARTS LIMITED" (standalone); p. 89: "Value Retailing: Our business model is based on the concept of
     offering value retailing to our customers using the Every Day Low Cost / Every Day Low Price (EDLC/EDLP) strategy.
     The EDLC/EDLP strategy is based on offering low prices on an everyday basis by achieving low procurement and
     operations cost rather than as special promotion limited to certain products or to a particular day, week or any
     other specific period in the year."; p. 119 (assurance statement): "Avenue Supermarts Limited, a standalone entity
     as on 31 March 2026, covering 500 stores" -> "500 STORES AT 31 MAR 2026".

  Leads checked (brief):
   - All eleven lakh figures of lead 1 (revenue ... paid-up equity 65,196): CONFIRMED at source 1, exactly.
   - 500 stores, 15 states + 1 UT + NCR, 90 offices and DCs, the EDLC/EDLP sentence: CONFIRMED at source 2 (the
     quote is printed with a slash: "Every Day Low Cost / Every Day Low Price"). "at 31 March 2026": source 2 p. 119.
   - Per Rs 100 split: CONFIRMED by the asserts below (85.70, 2.02, 4.43, 1.40 + 0.19 = 1.59, 1.63, +0.19, 4.81).
     CHANGED: the parts do not add to the paisa -> ROUNDED tag on screen and in the description.
   - 35.8 days / 8.0 days: CONFIRMED (asserts), said "about 36" / "about 8" days; method in the description.
"""

# ------------------------------------------------------------------ sources (name, URL, date)
NSE_NAME = ("Avenue Supermarts Ltd, financial results for the quarter and year ended 31 March 2026 (standalone, "
            "audited; Integrated Filing, iXBRL on NSE; board meeting 2 May 2026)")
NSE_URL = ("https://nsearchives.nseindia.com/corporate/ixbrl/"
           "INTEGRATED_FILING_INDAS_155301_02052026191318_iXBRL_WEB.html")
NSE_PUB = "May 2, 2026"
BRSR_NAME = ("Avenue Supermarts Ltd, Business Responsibility and Sustainability Report FY 2025-26 (Annual Report "
             "FY 2025-26, pp. 85, 89, 119; filed on NSE)")
BRSR_URL = "https://nsearchives.nseindia.com/corporate/DMART_23072026180842_ASLBRSR202526.pdf"
BRSR_PUB = "July 23, 2026"

# ------------------------------------------------------------------ source 1: FY2025-26 standalone, Rs lakh
REV = 66_96_803          # revenue from operations
OI = 12_802              # other income
PURCH = 58_21_611        # purchases of stock-in-trade
CH_INV = -82_499         # changes in inventories (negative = stock built up, so it lowers the cost of goods)
STAFF = 1_35_242         # employee benefit expense
FIN = 12_993             # finance costs
DEP = 93_481             # depreciation, depletion and amortisation
OTHX = 2_96_927          # other expenses
TOT_EXP = 62_77_755      # total expenses (filing)
PBT = 4_31_850           # profit before tax (filing)
TAX = 1_09_457           # total tax expense
NP = 3_22_393            # net profit for the period
EQUITY = 65_196          # paid-up equity share capital (face value Rs 10) - notes only
INV_END = 5_63_044       # inventories at 31 March 2026
PAY_END = 1_27_344       # total trade payables (current) at 31 March 2026 (non-current: 0)

COGS = PURCH + CH_INV                                   # cost of goods sold = purchases - stock build-up
assert COGS == 57_39_112
assert PURCH + CH_INV + STAFF + FIN + DEP + OTHX == TOT_EXP
assert REV + OI - TOT_EXP == PBT
assert PBT - TAX == NP == 3_22_393
assert REV + OI - COGS - STAFF - FIN - DEP - OTHX - TAX == NP

# ------------------------------------------------------------------ per Rs 100 of revenue (the split)
def per100(x):
    return 100.0 * x / REV


P_GOODS, P_STAFF, P_OTHX = per100(COGS), per100(STAFF), per100(OTHX)
P_DEP, P_FIN, P_DEPFIN = per100(DEP), per100(FIN), per100(DEP + FIN)
P_TAX, P_OI, P_NP = per100(TAX), per100(OI), per100(NP)
assert abs(P_NP - 322393 / 6696803 * 100) < 1e-12 and round(P_NP, 3) == 4.814
R2 = {k: round(v, 2) for k, v in dict(goods=P_GOODS, staff=P_STAFF, othx=P_OTHX, dep=P_DEP, fin=P_FIN,
                                       depfin=P_DEPFIN, tax=P_TAX, oi=P_OI, np=P_NP).items()}
assert R2 == dict(goods=85.70, staff=2.02, othx=4.43, dep=1.40, fin=0.19, depfin=1.59, tax=1.63, oi=0.19, np=4.81), R2
# exact: 100 + other income - all costs and tax = profit
assert abs(100 + P_OI - (P_GOODS + P_STAFF + P_OTHX + P_DEPFIN + P_TAX) - P_NP) < 1e-9
# ROUNDED: the two-decimal parts do not add to the paisa (brief check 2) -> a ROUNDED tag on screen
COSTS_R2 = round(R2["goods"] + R2["staff"] + R2["othx"] + R2["depfin"] + R2["tax"], 2)
assert COSTS_R2 == 95.37 and round(100 + R2["oi"] - COSTS_R2, 2) == 4.82 != R2["np"]
assert round(R2["dep"] + R2["fin"], 2) == R2["depfin"]           # 1.40 + 0.19 = 1.59 (folded part adds up itself)
# one decimal does not add up either (85.7+2.0+4.4+1.6+1.6 = 95.3; 100+0.2-95.3 = 4.9 != 4.8): two decimals + ROUNDED
assert round(100 + 0.2 - (85.7 + 2.0 + 4.4 + 1.6 + 1.6), 1) == 4.9

# ------------------------------------------------------------------ TRUE SCALE: one crate = Rs 1 of Rs 100 of sales
CRATES = 100                                             # a 10 x 10 block of crates
GRID = 10
CUM = []                                                 # (key, start, end) in crates, exact, in the film's order
_c = 0.0
for key, v in (("goods", P_GOODS), ("staff", P_STAFF), ("othx", P_OTHX), ("depfin", P_DEPFIN), ("tax", P_TAX)):
    CUM.append((key, _c, _c + v))
    _c += v
KEPT_IN_GRID = CRATES - _c                              # 4.623 crates left in the block ...
KEPT_OI = P_OI                                          # ... + 0.191 crate of other income beside it = 4.814
CUM.append(("kept", _c, float(CRATES)))
assert abs(KEPT_IN_GRID + KEPT_OI - P_NP) < 1e-9
assert round(KEPT_IN_GRID, 2) == 4.62 and round(_c, 2) == 95.38
assert [round(a, 2) for _, a, _b in CUM] == [0.0, 85.70, 87.72, 92.15, 93.74, 95.38]

# ------------------------------------------------------------------ crore, stores, days
REV_CR = REV / 100                                      # Rs crore (1 crore = 100 lakh)
NP_CR = NP / 100
assert round(REV_CR) == 66_968 and round(NP_CR) == 3_224
NEARLY_CR = 67_000                                      # spoken "nearly sixty-seven thousand crore"
assert 0 < NEARLY_CR - REV_CR < 0.001 * NEARLY_CR
STORES = 500                                            # at 31 March 2026 (source 2, pp. 85, 119)
OFFICES_DC = 90                                         # offices and distribution centres (source 2, p. 85) - notes only
INV_DAYS = INV_END / COGS * 365                         # year-end stock in days of cost of goods
PAY_DAYS = PAY_END / PURCH * 365                        # year-end trade payables in days of purchases
assert round(INV_DAYS, 1) == 35.8 and round(INV_DAYS) == 36
assert round(PAY_DAYS, 1) == 8.0 and round(PAY_DAYS) == 8
INV_CR, COGS_CR, PAY_CR, PURCH_CR = INV_END / 100, COGS / 100, PAY_END / 100, PURCH / 100
assert (round(INV_CR), round(COGS_CR), round(PAY_CR), round(PURCH_CR)) == (5_630, 57_391, 1_273, 58_216)

# ------------------------------------------------------------------ on-screen strings (every one from here)
DOT = " \u00b7 "
RS = "\u20b9"
MINUS = "\u2212"
APPROX = "\u2248"


def inr(x):
    """Indian digit grouping: 6696803 -> 66,96,803."""
    s = str(int(x))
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


assert inr(6696803) == "66,96,803" and inr(66968) == "66,968" and inr(500) == "500" and inr(322393) == "3,22,393"


def rs2(v):
    return f"{RS}{v:.2f}"


def qmarks(s):
    return "".join("?" if ch.isdigit() else ch for ch in s)


FY = "FY2025-26"
FY_LONG = "FY2025-26" + DOT + "YEAR TO 31 MAR 2026"
ASOF = "AT 31 MAR 2026"

# A  the hook (frame 0; line 1)
A_Q = ["HOW DOES", "DMART MAKE MONEY?"]
A_NUM = rs2(R2["np"])                                          # Rs 4.81
A_PER = f"PER {RS}100 OF SALES"
A_KEY = f"1 CRATE = {RS}1" + DOT + FY
assert A_NUM == "\u20b94.81"

# B  sales and stores (lines 2, 3)
B_HEAD = "REVENUE FROM OPERATIONS"
B_NUM = f"{RS}{inr(round(REV_CR))} CRORE"                     # Rs 66,968 CRORE
B_NUM_Q = qmarks(B_NUM)
B_FY = FY_LONG
B_TAG = ["AVENUE SUPERMARTS (DMART)", "STANDALONE" + DOT + "AUDITED", "NSE FILING" + DOT + "2 MAY 2026"]
B_STORES = str(STORES)
B_STORES_SUB = "STORES " + ASOF
B_DOTS = "1 DOT = 1 STORE"
B_STORES_SRC = "BRSR FY2025-26" + DOT + "NSE, 23 JUL 2026"
assert (B_NUM, B_NUM_Q) == ("\u20b966,968 CRORE", "\u20b9??,??? CRORE")

# C  the split, under the block (lines 4-7)
C_ROWS = [("goods", "COST OF GOODS SOLD", rs2(R2["goods"])),
          ("staff", "EMPLOYEE BENEFITS", rs2(R2["staff"])),
          ("othx", "OTHER EXPENSES", rs2(R2["othx"])),
          ("depfin", "DEPRECIATION + FINANCE COSTS", rs2(R2["depfin"])),
          ("tax", "TAX", rs2(R2["tax"])),
          ("oi", "OTHER INCOME", "+" + rs2(R2["oi"])),
          ("kept", "NET PROFIT", rs2(R2["np"]))]
C_ROUNDED = "ROUNDED"
C_ROUND_NOTE = "EACH PART ROUNDED TO THE PAISA"
C_SRC = "NSE FILING, 2 MAY 2026" + DOT + "STANDALONE"
assert [v for _, _, v in C_ROWS] == ["\u20b985.70", "\u20b92.02", "\u20b94.43", "\u20b91.59", "\u20b91.63", "+\u20b90.19",
                                    "\u20b94.81"]

# D  the strategy (lines 8, 9): the BRSR's own words (a recreation, quoted exactly, with ellipses)
D_BIG = "EDLC / EDLP"
D_SUB = "ITS STRATEGY" + DOT + "BRSR " + FY
D_QUOTE = ("\u2026offering low prices on an everyday basis by achieving low procurement and operations cost rather "
           "than as special promotion\u2026")
D_QUOTE_SRC = "BRSR FY2025-26, P. 89" + DOT + "RECREATION"
D_HI1 = "low procurement and operations cost"
D_HI2 = "rather than as special promotion"
_BRSR_SENTENCE = ("The EDLC/EDLP strategy is based on offering low prices on an everyday basis by achieving low "
                  "procurement and operations cost rather than as special promotion limited to certain products or to "
                  "a particular day, week or any other specific period in the year.")
assert D_QUOTE.strip("\u2026") in _BRSR_SENTENCE and D_HI1 in D_QUOTE and D_HI2 in D_QUOTE

# E  the days (lines 10, 11): 1 square = 1 day
E1_HEAD = "STOCK " + ASOF
E1_NUM = f"{APPROX}{round(INV_DAYS)} DAYS"                    # ~36 DAYS
E1_HOW = f"INVENTORY {RS}{inr(round(INV_CR))} CR {chr(247)} COST OF GOODS {RS}{inr(round(COGS_CR))} CR \u00d7 365"
E2_HEAD = "TRADE PAYABLES " + ASOF
E2_NUM = f"{APPROX}{round(PAY_DAYS)} DAYS"                    # ~8 DAYS
E2_HOW = f"TRADE PAYABLES {RS}{inr(round(PAY_CR))} CR {chr(247)} PURCHASES {RS}{inr(round(PURCH_CR))} CR \u00d7 365"
E_KEY = "1 SQUARE = 1 DAY" + DOT + "YEAR-END BALANCES"
N_INV_SQ, N_PAY_SQ = round(INV_DAYS), round(PAY_DAYS)
assert (E1_NUM, E2_NUM, N_INV_SQ, N_PAY_SQ) == ("\u224836 DAYS", "\u22488 DAYS", 36, 8)

# F  the lesson (line 12)
F_LESSON = ["LOW MARGIN", "+ HIGH TURNOVER"]             # not the voice's words ("a thin margin ... turns fast")
F_SUB = "READ FROM THE " + FY + " FILINGS"
END_Q = "HOW DOES DMART MAKE MONEY?"

# the fixed lines under the scene
SOURCES_TXT = "SOURCES: AVENUE SUPERMARTS NSE FILINGS (2 MAY, 23 JUL 2026)" + DOT + "SEE DESCRIPTION"
DISCLAIMER_TXT = "STANDALONE" + DOT + FY + DOT + "NOT FINANCIAL ADVICE"

if __name__ == "__main__":
    for k, a, b in CUM:
        print(f"{k:7s} {a:8.4f} -> {b:8.4f}  ({b - a:.4f})")
    print("kept in grid", round(KEPT_IN_GRID, 4), "+ other income", round(KEPT_OI, 4), "=", round(P_NP, 4))
    print(R2, "costs r2", COSTS_R2)
    print("crore", round(REV_CR, 2), round(NP_CR, 2), "days", round(INV_DAYS, 2), round(PAY_DAYS, 2))
    print(E1_HOW)
    print(E2_HOW)
