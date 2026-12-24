"""125_quick_commerce: every figure the film may say or show.

REMAKE of 058_quick_commerce ("How Does 10-Minute Delivery Make Money? (India)"; owner order, 15 Dec 2026: no new
research). The sourced constants, their source comments and every assert are copied from
pipeline/specs/058_quick_commerce.py unchanged; nothing is added but checks, spoken forms and the on-screen strings.
Importing this module (or running it) re-runs the old checks. The *_TXT strings are what goes on screen; the checks
at the bottom pin each of them to the constants, so a typo cannot reach the picture.

The film's world is THE TEN-MINUTE CITY: an invented Indian city at night seen from above, mapped in light (dark
stores with their ten-minute rings, rider light trails, neon numbers). One unit, to scale and stated on screen:
  one DOT = one dark store (the store tally of line 4)."""

# ======================================================================== old spec 058, verbatim
CRORE = 1e7
# ---------------------------------------------------------------- sourced facts (quarter Jul-Sep 2026 = Q2 FY27)
# Swiggy Q2 FY27 results / shareholder letter (Oct 2026), as reported by Inc42 (Oct 22, 2026) and Kotak Neo
# (Oct 23, 2026): Instamart 1,240 dark stores in 133 cities (+69 in the quarter); 130.3 million orders; net average
# order value Rs 506; GOV Rs 9,230 crore; NOV Rs 6,594 crore; contribution margin -1% of GOV; adjusted EBITDA loss
# Rs 895 crore (-9.7% of GOV).
IM_STORES, IM_CITIES = 1240, 133
IM_ORDERS = 130.3e6
IM_AOV = 506
IM_GOV = 9230 * CRORE
IM_NOV = 6594 * CRORE
IM_ADJ_EBITDA = -895 * CRORE
# Eternal (Zomato's parent) Q2 FY27 results / shareholder letter (Oct 21, 2026), as reported by Kotak Neo and Open
# magazine (Oct 21, 2026): Blinkit 2,751 stores (+308 in the quarter); NOV Rs 20,940 crore (+79.3% YoY); adjusted
# EBITDA Rs 184 crore (profit), "0.9% of net order value".
BL_STORES = 2751
BL_NOV = 20940 * CRORE
BL_ADJ_EBITDA = 184 * CRORE

# ---------------------------------------------------------------- checks behind spoken / shown claims
loss_per_order = -IM_ADJ_EBITDA / IM_ORDERS                 # our calculation, not a company figure
assert round(loss_per_order) == 69                          # "about sixty-nine rupees per order"
assert abs(IM_NOV / IM_ORDERS - IM_AOV) < 1                 # AOV x orders = NOV (figures agree)
assert round(IM_AOV, -2) == 500                             # "about five hundred rupees"
assert round(-IM_ADJ_EBITDA / IM_GOV * 100, 1) == 9.7       # matches Swiggy's -9.7% of GOV
assert BL_STORES == 2751 and IM_STORES == 1240              # bars
assert BL_STORES / IM_STORES > 2                            # "with twice the stores"
bl_margin = BL_ADJ_EBITDA / BL_NOV
assert round(bl_margin * 100, 1) == 0.9 and bl_margin * 100 < 1   # "under one rupee per hundred rupees sold"
assert round(loss_per_order / IM_AOV * 100) == 14           # loss = ~14% of an average basket (description)
# ======================================================================== end of the old spec's block

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert round(loss_per_order) == 69                     # line 1 "lost about sixty-nine rupees per order"; line 9 again
assert IM_STORES == 1240 and BL_STORES == 2751         # line 4 "two thousand seven hundred fifty-one ... twelve hundred forty"
assert round(IM_AOV, -2) == 500                        # line 5 "about five hundred rupees" (₹506 on screen)
assert round(IM_ORDERS / 1e6) == 130                   # line 6 "a hundred thirty million orders in three months"
assert IM_ADJ_EBITDA == -895 * CRORE                   # line 8 "adjusted loss was eight hundred ninety-five crore rupees"
assert CRORE == 10e6                                   # line 9 "a crore is ten million"
assert BL_STORES / IM_STORES > 2                       # line 10 "with over twice the stores"
assert BL_ADJ_EBITDA > 0                               # line 10 "made an adjusted profit"
assert bl_margin * 100 < 1                             # line 11 "under one rupee per hundred sold"

# ---------------------------------------------------------------- what the film puts on screen


def inr(v):
    """₹ with Indian digit grouping is not needed for these figures (all under 100,000)."""
    return f"₹{v:,.0f}"


QUARTER_TXT = "JUL–SEP 2026"                       # Q2 FY27 = Jul-Sep 2026 (old spec)
STORES_ASOF_TXT = "SEPT 2026"                      # old spec bars: "Dark stores, Sept 2026"
HOOK1_TXT, HOOK2_TXT = "DOES 10-MINUTE", "DELIVERY MAKE MONEY?"    # old spec hook "Does 10-minute delivery make money?"
IM_NAME_TXT, BL_NAME_TXT = "SWIGGY INSTAMART", "BLINKIT"
IM_SHORT_TXT = "INSTAMART"
AOV_TXT = inr(IM_AOV)                              # "₹506"   net average order value
LOSS_ORDER_TXT = "–" + inr(round(loss_per_order))  # "–₹69"   OUR calculation: adjusted EBITDA loss / orders
LOSS_ORDER_NOTE_TXT = "LOST PER ORDER · OUR CALC"
LOSS_SHARE_TXT = f"≈ {round(loss_per_order / IM_AOV * 100)}% OF AN AVERAGE BASKET"   # "≈ 14% ..."
LOSS_SHARE = loss_per_order / IM_AOV               # 0.1357: the red arc of the basket ring
TEN_MIN_TXT = "10 MIN"
BL_STORES_TXT = f"{BL_STORES:,}"                   # "2,751"
IM_STORES_TXT = f"{IM_STORES:,}"                   # "1,240"
IM_CITIES_TXT = f"IN {IM_CITIES} CITIES"           # "IN 133 CITIES"
DOT_TXT = "1 DOT = 1 STORE"
ORDERS_TXT = f"{IM_ORDERS / 1e6:.1f} MILLION"      # "130.3 MILLION"  (spoken "a hundred thirty million")
LOSS_CR_TXT = f"–₹{-IM_ADJ_EBITDA / CRORE:,.0f}"   # "–₹895"   + CRORE beside it
LOSS_PCT_TXT = f"–{-IM_ADJ_EBITDA / IM_GOV * 100:.1f}% OF GROSS ORDER VALUE"   # "–9.7% OF GROSS ORDER VALUE"
CRORE_TXT = f"1 CRORE = {CRORE / 1e6:.0f} MILLION"  # "1 CRORE = 10 MILLION"
LOSS_BN_TXT = f"= ₹{-IM_ADJ_EBITDA / 1e9:.2f} BILLION"   # "= ₹8.95 BILLION"   (895 crore x 10 million)
CALC_TXT = f"₹{-IM_ADJ_EBITDA / CRORE:,.0f} CR ÷ {IM_ORDERS / 1e6:.1f}M ORDERS"   # "₹895 CR ÷ 130.3M ORDERS"
BL_PROFIT_TXT = f"₹{BL_ADJ_EBITDA / CRORE:,.0f}"   # "₹184"   + CRORE
BL_NOV_TXT = f"ON ₹{BL_NOV / CRORE:,.0f} CRORE OF ORDERS"   # "ON ₹20,940 CRORE OF ORDERS"
BL_MARGIN_TXT = f"{bl_margin * 100:.1f}%"          # "0.9%"
BL_MARGIN = bl_margin                              # 0.00879: the lit share of one cell in the ₹100 grid
HUNDRED_TXT = "₹100 SOLD"
UNDER1_TXT = "LESS THAN ₹1 OF EVERY ₹100"
TWICE_TXT = "OVER 2×"                                # line 10 "with over twice the stores": 2,751 / 1,240 = 2.22
STORES_RATIO = BL_STORES / IM_STORES               # the two store bars of line 10 are to this scale
DISCLAIMER1_TXT = "FIGURES: SWIGGY & ETERNAL RESULTS, JUL–SEP 2026"
DISCLAIMER2_TXT = "PER-ORDER LOSS = OUR CALC · NOT FINANCIAL ADVICE"

assert (HOOK1_TXT + " " + HOOK2_TXT).lower() == "does 10-minute delivery make money?"
assert (AOV_TXT, LOSS_ORDER_TXT, LOSS_SHARE_TXT) == ("₹506", "–₹69", "≈ 14% OF AN AVERAGE BASKET")
assert abs(LOSS_SHARE - 0.1357) < 0.001
assert (BL_STORES_TXT, IM_STORES_TXT, IM_CITIES_TXT) == ("2,751", "1,240", "IN 133 CITIES")
assert ORDERS_TXT == "130.3 MILLION"
assert (LOSS_CR_TXT, LOSS_PCT_TXT) == ("–₹895", "–9.7% OF GROSS ORDER VALUE")
assert (CRORE_TXT, LOSS_BN_TXT, CALC_TXT) == ("1 CRORE = 10 MILLION", "= ₹8.95 BILLION", "₹895 CR ÷ 130.3M ORDERS")
assert abs(895 * CRORE / IM_ORDERS - loss_per_order) < 1e-9          # the on-screen division is the calc behind ₹69
assert (BL_PROFIT_TXT, BL_NOV_TXT, BL_MARGIN_TXT) == ("₹184", "ON ₹20,940 CRORE OF ORDERS", "0.9%")
assert BL_MARGIN * 100 < 1                                           # "LESS THAN ₹1 OF EVERY ₹100"
assert TWICE_TXT == "OVER 2×" and 2 < STORES_RATIO < 3 and round(STORES_RATIO, 2) == 2.22   # "over twice the stores"
# the description's figures (old spec description, same rounding)
assert f"₹{IM_AOV}" == "₹506" and f"₹{-IM_ADJ_EBITDA / CRORE:.0f} crore" == "₹895 crore"
assert f"{IM_STORES:,} dark stores in {IM_CITIES} cities" == "1,240 dark stores in 133 cities"
assert f"{IM_ORDERS / 1e6:.1f} million orders" == "130.3 million orders"
assert f"₹{BL_NOV / CRORE:,.0f} crore" == "₹20,940 crore" and f"₹{BL_ADJ_EBITDA / CRORE:.0f} crore" == "₹184 crore"

# ---------------------------------------------------------------- the store tally (line 4), to scale
TALLY_COLS = 25                                    # dots per row in both columns (1 DOT = 1 STORE)
BL_ROWS = BL_STORES / TALLY_COLS                   # 110.04 rows
IM_ROWS = IM_STORES / TALLY_COLS                   # 49.6 rows
assert BL_ROWS / IM_ROWS == BL_STORES / IM_STORES and BL_ROWS > 2 * IM_ROWS

if __name__ == "__main__":
    print(f"Instamart loss/order Rs {loss_per_order:.1f} on AOV Rs {IM_AOV}; Blinkit margin {bl_margin:.2%}")
    print(f"loss share of basket {LOSS_SHARE:.3f}; stores ratio {BL_STORES / IM_STORES:.2f}; tally rows {BL_ROWS:.2f} / {IM_ROWS:.2f}")
