"""135_ferrari_profit_per_car: every figure the film may say or show (NEW topic, new research, verified 26 Dec 2026).

THE STORY: in 2025 Ferrari shipped 13,640 cars, 112 fewer than the 13,752 of 2024, yet its net revenues rose 7% to
EUR 7,146 million and its net profit rose about 5% to EUR 1,600 million (Ferrari N.V., FY2025 results press release,
10 Feb 2026). EUR 1,600 million divided by 13,640 cars shipped is about EUR 117,300 a car (own calculation; net profit
also includes sponsorship, Formula 1 and brand income, so the film says "net profit divided by cars shipped").
The same release: deliveries were "deliberately designed to be substantially flat"; the CEO speaks of a
"carefully-managed volume strategy" and says "our order book extends towards the end of 2027"; revenue from cars and
spare parts rose nearly 5% "thanks to a richer product and country mix, as well as personalizations"; sponsorship,
commercial and brand revenues reached EUR 820 million (+22%). Lesson: scarcity is a pricing strategy.

PRIMARY SOURCE (opened 26 Dec 2026: WebFetch got 403, the PDF was downloaded with curl, HTTP 200, 12 pages, and read
with pdftotext):
  Ferrari N.V., "Strong performance in 2025 sets the foundation for continued growth in 2026" (FY 2025 results press
  release), Maranello, 10 Feb 2026:
  https://cdn.ferrari.com/cms/network/media/pdf/2026_02_10%20-%20Ferrari%20FY%202025%20Results%20Press%20Release.pdf
  The figures are "consolidated preliminary unaudited results" (IFRS); adjusted figures equal the reported ones.

Every number shown or spoken is a constant here with that source; anything computed is asserted. The *_TXT strings
are exactly what goes on screen, pinned to the constants. Importing this module re-runs every check (quietly; run it
as a script to print the figures). Currency stays EUR on screen (meta currency field "usd" = non-INR); no conversion.

The film's world is THE ROSSO ATELIER AT NIGHT: a supercar maker's finishing atelier after hours, carbon-fibre wall
panels between brushed-aluminium rails, LED light bars, red lacquer. No Ferrari logo (no prancing horse, no shield)
is drawn anywhere; the cars are generic silhouettes.
"""
from datetime import date

ACCESSED = date(2026, 12, 26)

# ---------------------------------------------------------------- the source
SRC_NAME = "Ferrari N.V., FY 2025 results press release"
SRC_URL = "https://cdn.ferrari.com/cms/network/media/pdf/2026_02_10%20-%20Ferrari%20FY%202025%20Results%20Press%20Release.pdf"
SRC_PUB = date(2026, 2, 10)
FY = 2025

# ---------------------------------------------------------------- shipments (units), p.1 table and p.8 "Shipments"
# "Shipments (units)  13,640  13,752  (112) units" (twelve months ended December 31, 2025 vs 2024); footnote 9:
# "Excluding strictly limited racing cars (such as the XX Programme and the 499P Modificata), one-off and pre-owned
# cars, and other special sales". p.2: "Deliveries, at 13,640 units in the year, were deliberately designed to be
# substantially flat to ease the significant model change-over".
SHIP_2025 = 13_640
SHIP_2024 = 13_752
SHIP_DIFF = SHIP_2024 - SHIP_2025
assert SHIP_DIFF == 112
SHIP_CHG_PCT = (SHIP_2025 / SHIP_2024 - 1) * 100
assert -0.82 < SHIP_CHG_PCT < -0.81                                 # -0.81 %: "112 fewer"
ONE_IN = round(SHIP_2024 / SHIP_DIFF)                               # 112 = about 1 car in 123 of 2024's
assert ONE_IN == 123 and 122.7 < SHIP_2024 / SHIP_DIFF < 122.8

# ---------------------------------------------------------------- net revenues (EUR million), p.1 and p.3
# "Net revenues of Euro 7,146 million, up 7% versus prior year"; table: 7,146 vs 6,677, change 469, 7%.
REV_2025_M = 7_146
REV_2024_M = 6_677
assert REV_2025_M - REV_2024_M == 469
REV_CHG_PCT = (REV_2025_M / REV_2024_M - 1) * 100
assert round(REV_CHG_PCT) == 7                                      # 7.02 %
REV_PCT = 7
REV_BN_TXT_VAL = round(REV_2025_M / 1000, 1)
assert REV_BN_TXT_VAL == 7.1                                        # "over Euro 7.1 billion" (CEO quote, p.1)

# ---------------------------------------------------------------- net profit (EUR million), p.1 and p.9
# "Net profit of Euro 1,600 million"; table: 1,600 vs 1,526, change 74, 5%; p.4: "the Net profit for the year was
# Euro 1.6 billion, up 5% versus the prior year".
NP_2025_M = 1_600
NP_2024_M = 1_526
assert NP_2025_M - NP_2024_M == 74
NP_CHG_PCT = (NP_2025_M / NP_2024_M - 1) * 100
assert round(NP_CHG_PCT) == 5 and 4.8 < NP_CHG_PCT < 4.9           # 4.85 %: "about 5%"
NP_PCT = 5
assert round(NP_2025_M / 1000, 1) == 1.6

# ---------------------------------------------------------------- net profit per car shipped (own calculation)
PER_CAR = NP_2025_M * 1_000_000 / SHIP_2025
assert 117_302 <= PER_CAR < 117_303                                  # EUR 117,302.05
PER_CAR_ROUND = 117_000                                              # "about EUR 117,000"
assert round(PER_CAR, -3) == PER_CAR_ROUND
PER_CAR_EXACT = int(PER_CAR)                                         # 117,302 (shown in the small arithmetic line)
assert PER_CAR_EXACT == 117_302
CHIP_EUR = 1_000                                                     # on screen: 1 CHIP = EUR 1,000 of net profit
CHIPS = PER_CAR_ROUND // CHIP_EUR
assert CHIPS == 117 == 13 * 9                                        # a 13 x 9 board of paint chips
# 2024 for reference only (not shown): 1,526 m / 13,752 = EUR 110,966 a car
assert 110_965 < NP_2024_M * 1e6 / SHIP_2024 < 110_967

# ---------------------------------------------------------------- revenue by line (EUR million), p.3 table
# "Cars and spare parts (3)  6,005  5,728  5%"; footnote 3: "Includes net revenues generated from shipments of our
# cars, any personalization generated on these cars, as well as sales of spare parts".
# "Sponsorship, commercial and brand (4)  820  670  22%"; footnote 4: racing teams' sponsorship, "our share of the
# Formula 1 World Championship commercial revenues", and the Ferrari brand (lifestyle, merchandising, licensing,
# royalties). "Other (5)  321  279  15%" (financial services, Mugello, engine rental to other F1 teams, ...).
# Text p.3: "Revenues from Cars and spare parts were more than Euro 6.0 billion, up nearly 5%, thanks to a richer
# product and country mix, as well as personalizations. Sponsorship, commercial and brand revenues reached more than
# Euro 800 million, up 22%".
CARS_PARTS_2025_M = 6_005
CARS_PARTS_2024_M = 5_728
SPONSOR_2025_M = 820
SPONSOR_2024_M = 670
OTHER_2025_M = 321
assert CARS_PARTS_2025_M + SPONSOR_2025_M + OTHER_2025_M == REV_2025_M
CARS_PARTS_CHG = (CARS_PARTS_2025_M / CARS_PARTS_2024_M - 1) * 100
assert round(CARS_PARTS_CHG) == 5 and CARS_PARTS_CHG < 5           # 4.84 %: "up nearly 5%"
SPONSOR_CHG = (SPONSOR_2025_M / SPONSOR_2024_M - 1) * 100
assert round(SPONSOR_CHG) == 22                                      # 22.4 %
SHARE_CARS = CARS_PARTS_2025_M / REV_2025_M                          # 0.840 of revenue (the split bar)
SHARE_SPONSOR = SPONSOR_2025_M / REV_2025_M                          # 0.115
SHARE_OTHER = OTHER_2025_M / REV_2025_M                              # 0.045
assert abs(SHARE_CARS + SHARE_SPONSOR + SHARE_OTHER - 1) < 1e-9 and round(SHARE_CARS * 100) == 84

# ---------------------------------------------------------------- demand and the volume strategy (words, p.1-2)
# CEO Benedetto Vigna, p.1: "In 2025, Ferrari confirmed the strength of its carefully-managed volume strategy, pursuing
# value" ... "Demand for Ferrari remains very solid and is managed with discipline in every market reflecting our
# exclusivity model: our order book extends towards the end of 2027."
# p.6 (risk factors): "the Group's ability to successfully carry out its low volume and controlled growth strategy".
CEO = "Benedetto Vigna"
CEO_QUOTE = "carefully-managed volume strategy"
ORDER_BOOK_YEAR = 2027
ORDER_BOOK_WORDS = "our order book extends towards the end of 2027"
DELIBERATE_WORDS = "deliberately designed to be substantially flat"
MIX_WORDS = "a richer product and country mix, as well as personalizations"
# the order-book calendar on screen: months from the release (Feb 2026) toward the end of 2027
OB_FROM = date(2026, 2, 1)
OB_MONTHS = (ORDER_BOOK_YEAR - OB_FROM.year) * 12 + 12 - OB_FROM.month + 1
assert OB_MONTHS == 23                                               # Feb 2026 .. Dec 2027


# ---------------------------------------------------------------- formatting
def eur_thousands(n):
    """117000 -> '\u20ac117,000'."""
    return "\u20ac" + f"{int(n):,}"


assert eur_thousands(117_000) == "\u20ac117,000"

EUR = "\u20ac"
DIV = "\u00f7"
APPROX = "\u2248"

# ---------------------------------------------------------------- what the film puts on screen
PER_CAR_TXT = eur_thousands(PER_CAR_ROUND)                            # "€117,000"
PER_CAR_SUB_TXT = "NET PROFIT \u00f7 CARS SHIPPED"
FY_TXT = f"FY{FY}"                                                    # "FY2025"
SHIP25_TXT = f"{SHIP_2025:,}"                                         # "13,640"
SHIP24_TXT = f"{SHIP_2024:,}"                                         # "13,752"
SHIP_DIFF_TXT = f"\u2212{SHIP_DIFF}"                                  # "−112"
ICON_KEY_TXT = "1 ICON = 1 CAR SHIPPED"
SHIP_PCT_TXT = f"\u2212{abs(SHIP_CHG_PCT):.1f}%"                       # "−0.8%"
REV_PCT_TXT = f"+{REV_PCT}%"                                          # "+7%"
REV_TXT = f"{EUR}{REV_BN_TXT_VAL} BILLION"                            # "€7.1 BILLION"
REV_EXACT_TXT = f"{EUR}{REV_2025_M:,}M VS {EUR}{REV_2024_M:,}M"        # "€7,146M VS €6,677M"
NP_PCT_TXT = f"+{NP_PCT}%"                                            # "+5%"
NP_TXT = f"{EUR}{NP_2025_M / 1000:.1f} BILLION"                       # "€1.6 BILLION"
NP_EXACT_TXT = f"{EUR}{NP_2025_M:,}M VS {EUR}{NP_2024_M:,}M"           # "€1,600M VS €1,526M"
DIVIDE_TXT = f"{EUR}1.6 BILLION {DIV} {SHIP25_TXT} CARS"               # "€1.6 BILLION ÷ 13,640 CARS"
ARITH_TXT = f"{EUR}{NP_2025_M * 1_000_000:,} {DIV} {SHIP_2025:,} = {EUR}{PER_CAR_EXACT:,}"   # "€1,600,000,000 ÷ 13,640 = €117,302"
CHIP_KEY_TXT = f"1 CHIP = {EUR}{CHIP_EUR:,} OF NET PROFIT"             # "1 CHIP = €1,000 OF NET PROFIT"
SPONSOR_TXT = f"{EUR}{SPONSOR_2025_M}M"                               # "€820M"
SPONSOR_PCT_TXT = f"+{round(SPONSOR_CHG)}%"                           # "+22%"
CARS_PARTS_TXT = f"{EUR}{CARS_PARTS_2025_M:,}M"                       # "€6,005M"
OTHER_TXT = f"{EUR}{OTHER_2025_M}M"                                   # "€321M"
CARS_PARTS_PCT_TXT = f"+{round(CARS_PARTS_CHG)}%"                     # "+5%" (Ferrari: "up nearly 5%")
ORDER_TXT = f"TOWARD THE END OF {ORDER_BOOK_YEAR}"                    # "TOWARD THE END OF 2027"
SRC_DATE_TXT = "FERRARI, 10 FEB 2026"
ORDER_SRC_TXT = "FERRARI CEO, 10 FEB 2026"
CEO_TXT = f"CEO {CEO.upper()}, 10 FEB 2026"
SOURCES_TXT = "Source: Ferrari FY2025 results (10 Feb 2026) \u00b7 see description"
DISCLAIMER_TXT = "For education only \u00b7 Not financial advice"

assert PER_CAR_TXT == "\u20ac117,000" and SHIP25_TXT == "13,640" and SHIP24_TXT == "13,752" and SHIP_DIFF_TXT == "\u2212112"
assert (REV_PCT_TXT, REV_TXT, NP_PCT_TXT, NP_TXT) == ("+7%", "\u20ac7.1 BILLION", "+5%", "\u20ac1.6 BILLION")
assert ARITH_TXT == "\u20ac1,600,000,000 \u00f7 13,640 = \u20ac117,302"
assert (SPONSOR_TXT, SPONSOR_PCT_TXT, CARS_PARTS_TXT, OTHER_TXT) == ("\u20ac820M", "+22%", "\u20ac6,005M", "\u20ac321M")
assert SHIP_PCT_TXT == "\u22120.8%" and ONE_IN == 123
assert ORDER_TXT == "TOWARD THE END OF 2027" and CHIP_KEY_TXT == "1 CHIP = \u20ac1,000 OF NET PROFIT"

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper() and not k.startswith("_"):
            print(f"{k:20s} {v}")
