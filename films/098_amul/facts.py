"""098_amul: every figure the film may say or show.

REMAKE of 049_amul (owner order, 15 Dec 2026: no new research). The constants, their source comments and the
asserts are copied from pipeline/specs/049_amul.py; nothing is added. Importing this module (or running it)
re-runs the old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to the
old constants, so a typo cannot reach the picture."""

# ---------------------------------------------------------------- sourced facts (verbatim from the old spec)
# Jayen Mehta (then COO, now managing director of GCMMF, the federation that markets Amul), Rural Voice dialogue
# "Sahakar se Samriddhi", reported by Rural Voice (eng.ruralvoice.in, 25 Jun 2022): "In India, farmers get about
# 80-85 per cent of the rupee spent by the consumer. In other parts of the world, only one-third goes to the
# farmer; the rest is shared equally between the retailer and the processor." This is AMUL'S OWN figure (not an
# independent audit), so the video attributes it ("Amul says" / on-screen "Amul's own estimate").
FARMER_SHARE_LOW, FARMER_SHARE_HIGH = 80, 85
FARMER_SHARE_ELSEWHERE = 1 / 3
# GCMMF FY2025-26 results (5 Apr 2026, as published by DeshGujarat and Dairy Industries International, 7 Apr 2026):
# Amul brand turnover "crossed the ₹1 Lakh Crore mark for the financial year 2025-26", up 11% "over a base of
# Rs. 90,000 crores in 2024-25"; GCMMF sales turnover ₹73,450 crore (+11.4% from ₹65,911 crore); "3.6 million
# farmers"; "31 million Liters of milk every day"; "its 18 member district cooperatives".
CRORE = 1e7
LAKH_CRORE = 1e5 * CRORE                                    # = 1 trillion rupees
BRAND_TURNOVER_FY26 = 1 * LAKH_CRORE                         # "crossed" -> spoken as "topped"
BRAND_TURNOVER_FY25 = 90_000 * CRORE
GCMMF_TURNOVER_FY26 = 73_450 * CRORE
FARMERS = 3.6e6
MILK_LITRES_PER_DAY = 31e6
DISTRICT_UNIONS = 18
# Three-tier "Amul model": village dairy cooperative societies collect milk, district milk unions (owned by the
# societies) process it, the state federation (GCMMF) markets it. Source: Amul, "The Amul Model" / "A note on the
# achievements of the dairy cooperatives" (amul.com): "dairy cooperative societies at the village level federated
# under a milk union at the district level and a federation of member unions at the state level".
# FX for the one USD equivalent: rupee closed at 93.44 per US dollar on 18 Nov 2026 (PTI, via Telangana Today).
INR_PER_USD = 93.44
INR_PER_USD_FY26_LOW = 85.0                                   # conservative bound for rates during Apr 2025-Mar 2026

# ---------------------------------------------------------------- the old spec's checks behind spoken / shown claims
per_100 = (FARMER_SHARE_LOW, FARMER_SHARE_HIGH)
assert per_100[0] == 80                                       # "about eighty rupees of every hundred"
left_over = 100 - FARMER_SHARE_LOW
assert left_over == 20                                        # "at most twenty rupees for everything else"
assert round(FARMER_SHARE_ELSEWHERE * 100) == 33              # "about a third" (bars show 33)
assert abs(BRAND_TURNOVER_FY25 * 1.11 - BRAND_TURNOVER_FY26) / BRAND_TURNOVER_FY26 < 0.01   # +11% is consistent
usd_now = BRAND_TURNOVER_FY26 / INR_PER_USD
usd_fy = BRAND_TURNOVER_FY26 / INR_PER_USD_FY26_LOW
assert usd_now > 10e9 and usd_fy > 10e9                       # "over ten billion dollars" at today's or last year's rates
assert round(usd_now / 1e9, 1) == 10.7                        # on screen "≈ $10.7B"
assert FARMERS == 3_600_000                                   # "three point six million"
assert MILK_LITRES_PER_DAY == 31_000_000 and DISTRICT_UNIONS == 18
assert GCMMF_TURNOVER_FY26 < BRAND_TURNOVER_FY26              # description: federation's own sales are a part of it

# ---------------------------------------------------------------- the new script's other figures (same constants)
# "at most twenty": the farmers' share is 80 to 85, so everything else gets 15 to 20 of every 100
left_over_low = 100 - FARMER_SHARE_HIGH
assert (left_over_low, left_over) == (15, 20) and max(left_over_low, left_over) == 20
# the quote's "the rest is shared equally between the retailer and the processor": (100 - 33.3) / 2 = 33.3 each
ELSEWHERE_EACH = (1 - FARMER_SHARE_ELSEWHERE) / 2
assert abs(ELSEWHERE_EACH - FARMER_SHARE_ELSEWHERE) < 1e-12   # three equal thirds: farmer, processor, retailer
# the three tiers: many village societies -> 18 district unions -> 1 federation
FEDERATIONS = 1
assert DISTRICT_UNIONS > FEDERATIONS
# "three point six million" owners, drawn as milk cans of 100,000 farmers each
FARMERS_PER_CAN = 100_000
CANS = FARMERS / FARMERS_PER_CAN
assert CANS == 36 and CANS * FARMERS_PER_CAN == FARMERS
# the elsewhere farmer share against Amul's: 80 vs 33, i.e. Amul's estimate is more than twice the elsewhere share
assert FARMER_SHARE_LOW > 2 * round(FARMER_SHARE_ELSEWHERE * 100)

# ---------------------------------------------------------------- what the film puts on screen
SHARE_TXT = f"₹{FARMER_SHARE_LOW}"                            # "₹80" (the jug's milk line; "about eighty")
SHARE_RANGE_TXT = f"₹{FARMER_SHARE_LOW}–{FARMER_SHARE_HIGH}"  # "₹80–85" (Amul's own range, small print)
OF_TXT = "₹100"                                               # the whole rupee a shopper spends
ELSE_SHARE = round(FARMER_SHARE_ELSEWHERE * 100)              # 33
ELSE_TXT = f"≈ ₹{ELSE_SHARE}"                                 # "≈ ₹33" ("about a third")
LEFT_TXT = f"₹{left_over}"                                    # "₹20" ("at most twenty")
FARMERS_TXT = f"{FARMERS / 1e6:.1f} MILLION"                  # "3.6 MILLION"
UNIONS_TXT = f"{DISTRICT_UNIONS}"                             # "18"
BRAND_TXT = f"₹{BRAND_TURNOVER_FY26 / LAKH_CRORE:.0f} LAKH CRORE"   # "₹1 LAKH CRORE" (crossed -> "+")
BRAND_PREV_TXT = f"₹{BRAND_TURNOVER_FY25 / CRORE:,.0f} CRORE"       # "₹90,000 CRORE" (FY2024-25, small print)
USD_TXT = f"${usd_now / 1e9:.1f}B"                            # "$10.7B"
LITRES_TXT = f"{MILK_LITRES_PER_DAY / 1e6:.0f} MILLION"       # "31 MILLION"
FX_TXT = f"₹{INR_PER_USD:.2f} PER $ · NOV 18, 2026"           # "₹93.44 PER $ · NOV 18, 2026"
CAN_TXT = f"1 CAN = {FARMERS_PER_CAN:,} FARMERS"              # "1 CAN = 100,000 FARMERS"

assert SHARE_TXT == "₹80" and SHARE_RANGE_TXT == "₹80–85" and ELSE_TXT == "≈ ₹33" and LEFT_TXT == "₹20"
assert FARMERS_TXT == "3.6 MILLION" and UNIONS_TXT == "18"
assert BRAND_TXT == "₹1 LAKH CRORE" and BRAND_PREV_TXT == "₹90,000 CRORE"
assert USD_TXT == "$10.7B" and LITRES_TXT == "31 MILLION"
assert FX_TXT == "₹93.44 PER $ · NOV 18, 2026" and CAN_TXT == "1 CAN = 100,000 FARMERS"

# drawn to scale: the measuring jugs are graduated 0-100 and fill to these exact values
JUG_AMUL = FARMER_SHARE_LOW                                   # 80 (milk), the top 20 is "everything else"
JUG_ELSE = (FARMER_SHARE_ELSEWHERE * 100, ELSEWHERE_EACH * 100, ELSEWHERE_EACH * 100)   # farmer, processor, shop

if __name__ == "__main__":
    print(f"farmers ₹{per_100[0]}-{per_100[1]} of ₹100 (left {left_over_low}-{left_over}); elsewhere {ELSE_SHARE} each; "
          f"brand ₹{BRAND_TURNOVER_FY26 / LAKH_CRORE:.0f} lakh crore ≈ ${usd_now / 1e9:.2f}B (≥ ${usd_fy / 1e9:.2f}B at 85); "
          f"GCMMF ₹{GCMMF_TURNOVER_FY26 / CRORE:,.0f} Cr; cans {CANS:.0f}")
