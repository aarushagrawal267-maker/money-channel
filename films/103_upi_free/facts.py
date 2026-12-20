"""103_upi_free: every figure the film may say or show.

REMAKE of 017_upi_free (owner order, 15 Dec 2026: no new research). The constants, their source comments and the
asserts are copied from pipeline/specs/017_upi_free.py; nothing is added. Importing this module (or running it)
re-runs the old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to the
old constants, so a typo cannot reach the picture.

Two of the facts are TIME-SENSITIVE and are dated wherever they appear (screen and description), never stated as
today's news: the UPI volume is October 2026's (NPCI, released 1 Nov 2026), and the status of the planned fee is as
reported on 20 Nov 2026 ("deferred ... until after Diwali", no new date announced). The film airs 25 Dec 2026.

Units for a global viewer: 1 crore = 10 million (1e7), 1 lakh crore = 1 trillion (1e12). The old spec keeps the
rupee amounts in crore; the film shows and says them in billions as well (the same amounts, asserted below).
There is no dollar conversion (the old spec has none)."""

# ---------------------------------------------------------------- sourced facts (verbatim from the old spec)
# NPCI monthly UPI statistics for October 2026, released Nov 1, 2026 (npci.org.in blocks automated fetches;
# figures as reported citing NPCI by Free Press Journal, updated Nov 2, 2026, and Entrepreneur India).
UPI_OCT26_TXNS = 25.47e9          # transactions
UPI_OCT26_VALUE = 31.53e12        # ₹31.53 lakh crore
# PIB / Ministry of Finance backgrounder, 24 Mar 2025 (Cabinet approval 19 Mar 2025):
# "Since January 2020 ... MDR has been made zero for RuPay Debit Card and BHIM-UPI transactions";
# "As per RBI, MDR of up to 0.90% ... for debit cards"; incentive scheme outlay ₹1,500 crore for
# FY 2024-25 (1 Apr 2024 - 31 Mar 2025), 0.15% on P2M payments up to ₹2,000 to small merchants,
# "paid by the Government to the Acquiring Bank ... then shared among ... Issuer Bank, PSP Bank, App Providers".
ZERO_MDR_SINCE = 2020
DEBIT_MDR_CAP = 0.0090
GOVT_INCENTIVE_FY25 = 1500e7      # ₹1,500 crore
# NPCI, "FAQs: Merchant Discount Rate (MDR) on Select UPI (P2M) Transactions", 15 Sept 2026:
# Q10 "Industry estimates indicate that maintaining UPI ... costs around ~₹20,000 crore annually."
# Q3 "A MDR of 0.4% ... on P2M UPI transactions above ₹2,000 ... ₹75,000 and above ... capped at ₹300."
# Q2 transactions up to ₹2,000 are "more than 95% of the total volume of UPI (P2M)".
# Q15/Q16: consumers and person-to-person transfers are not charged.
UPI_COST_EST = 20_000e7           # ₹20,000 crore a year (industry estimate cited by NPCI)
NEW_MDR, MDR_FLOOR_AMT, MDR_CAP = 0.004, 2000, 300
SMALL_SHARE = 0.95
# Business Today, 20 Nov 2026: the Oct 15 start was "deferred ... until after Diwali"; no new date announced.
# Apps' other income: PhonePe updated DRHP (reported by DT Next, 6 Mar 2026: merchant lending, Smart Speaker
# device subscriptions); Paytm Q2 FY27 results (Oct 27, 2026): financial services distribution revenue ₹912 crore.

# ---------------------------------------------------------------- the old spec's checks behind spoken / shown claims
assert UPI_OCT26_TXNS > 25e9                                  # "over twenty-five billion"
avg_ticket = UPI_OCT26_VALUE / UPI_OCT26_TXNS
assert 1200 < avg_ticket < 1300                               # description: "about ₹1,240 per payment"
SALE = 1000
debit_fee, upi_fee = SALE * DEBIT_MDR_CAP, 0
assert abs(debit_fee - 9) < 1e-9                                      # "up to ₹9 on a ₹1,000 sale"
assert abs(DEBIT_MDR_CAP * 100 - 0.9) < 1e-9                          # "zero point nine percent"
assert UPI_COST_EST / GOVT_INCENTIVE_FY25 > 13                # incentive covers a small slice of the estimate
assert abs(NEW_MDR * 75000 - MDR_CAP) < 1e-9                          # cap kicks in at ₹75,000
assert abs(NEW_MDR * MDR_FLOOR_AMT - 8) < 1e-9                        # fee threshold example

# ---------------------------------------------------------------- units (no new facts: the same amounts)
CRORE = 1e7
LAKH_CRORE = 1e5 * CRORE
BILLION, TRILLION = 1e9, 1e12
assert LAKH_CRORE == TRILLION
COST_BN = UPI_COST_EST / BILLION                              # 200.0  "two hundred billion rupees a year"
INCENTIVE_BN = GOVT_INCENTIVE_FY25 / BILLION                  # 15.0   "fifteen billion"
COST_CR = UPI_COST_EST / CRORE                                # 20,000 crore
INCENTIVE_CR = GOVT_INCENTIVE_FY25 / CRORE                    # 1,500 crore
assert (COST_BN, INCENTIVE_BN, COST_CR, INCENTIVE_CR) == (200.0, 15.0, 20_000.0, 1_500.0)
VALUE_TN = UPI_OCT26_VALUE / TRILLION                         # ₹31.53 trillion = ₹31.53 lakh crore
assert abs(VALUE_TN - 31.53) < 1e-9 and abs(UPI_OCT26_VALUE / LAKH_CRORE - 31.53) < 1e-9

# ---------------------------------------------------------------- the new script's figures (same constants)
TXNS_BN = UPI_OCT26_TXNS / BILLION                            # 25.47
assert abs(TXNS_BN - 25.47) < 1e-9
assert int(TXNS_BN) == 25 and TXNS_BN > 25                    # "over twenty-five billion" (line 1)
assert round(avg_ticket) == 1238                              # description: "about ₹1,240" (1,238 rounds to 1,240)
assert round(avg_ticket, -1) == 1240
RATIO = UPI_COST_EST / GOVT_INCENTIVE_FY25                    # the two receipt strips are drawn to this scale
assert abs(RATIO - 40 / 3) < 1e-9 and 13 < RATIO < 14        # 13.3x: the incentive is about 7.5% of the estimate
assert abs(1 / RATIO - 0.075) < 1e-9
FY_TXT = "FY 2024-25"                                         # 1 Apr 2024 - 31 Mar 2025 ("twenty twenty-four to -five")
FEE_EXAMPLE_BIG = 75_000
assert NEW_MDR * FEE_EXAMPLE_BIG == MDR_CAP                    # the cap is reached at ₹75,000
assert NEW_MDR * 100 == 0.4                                    # "zero point four percent"
assert MDR_FLOOR_AMT == 2000                                  # "over two thousand rupees"
assert SMALL_SHARE * 100 == 95                                # "more than 95%" of P2M volume is up to ₹2,000

# ---------------------------------------------------------------- what the film puts on screen
TXNS_TXT = f"{TXNS_BN:.2f}"                                   # "25.47" (+ BILLION)
VALUE_TXT = f"₹{VALUE_TN:.2f} TRILLION"                       # "₹31.53 TRILLION"
VALUE_LC_TXT = f"₹{UPI_OCT26_VALUE / LAKH_CRORE:.2f} LAKH CRORE"   # "₹31.53 LAKH CRORE"
SALE_TXT = f"₹{SALE:,}"                                       # "₹1,000"
DEBIT_PCT_TXT = f"{DEBIT_MDR_CAP * 100:.1f}%"                 # "0.9%"
DEBIT_FEE_TXT = f"₹{debit_fee:.0f}"                           # "₹9"
UPI_FEE_TXT = f"₹{upi_fee}"                                   # "₹0"
SINCE_TXT = f"SINCE JAN {ZERO_MDR_SINCE}"                     # "SINCE JAN 2020" (PIB: "Since January 2020")
COST_TXT = f"₹{COST_BN:.0f} BILLION"                          # "₹200 BILLION"
COST_CR_TXT = f"₹{COST_CR:,.0f} CRORE"                        # "₹20,000 CRORE"
INC_TXT = f"₹{INCENTIVE_BN:.0f} BILLION"                      # "₹15 BILLION"
INC_CR_TXT = f"₹{INCENTIVE_CR:,.0f} CRORE"                    # "₹1,500 CRORE"
NEW_MDR_TXT = f"{NEW_MDR * 100:.1f}%"                         # "0.4%"
FLOOR_TXT = f"₹{MDR_FLOOR_AMT:,}"                             # "₹2,000"
CAP_TXT = f"₹{MDR_CAP}"                                       # "₹300"
SMALL_TXT = f"{SMALL_SHARE * 100:.0f}%"                       # "95%" (shown as "OVER 95%", NPCI: "more than 95%")
assert (TXNS_TXT, VALUE_TXT, VALUE_LC_TXT) == ("25.47", "₹31.53 TRILLION", "₹31.53 LAKH CRORE")
assert (SALE_TXT, DEBIT_PCT_TXT, DEBIT_FEE_TXT, UPI_FEE_TXT, SINCE_TXT) == ("₹1,000", "0.9%", "₹9", "₹0", "SINCE JAN 2020")
assert (COST_TXT, COST_CR_TXT, INC_TXT, INC_CR_TXT) == ("₹200 BILLION", "₹20,000 CRORE", "₹15 BILLION", "₹1,500 CRORE")
assert (NEW_MDR_TXT, FLOOR_TXT, CAP_TXT, SMALL_TXT) == ("0.4%", "₹2,000", "₹300", "95%")
assert int(DEBIT_FEE_TXT[1:]) == round(int(SALE_TXT[1:].replace(",", "")) * DEBIT_MDR_CAP)   # ₹9 = 0.9% of ₹1,000
# dates shown with the time-sensitive facts
VOLUME_DATE_TXT = "OCTOBER 2026"                               # NPCI monthly data, released 1 Nov 2026
FAQ_DATE_TXT = "15 SEP 2026"                                   # NPCI FAQ on MDR (the announcement, the cost estimate)
STATUS_DATE_TXT = "20 NOV 2026"                                # Business Today: start deferred, no new date
PIB_DATE_TXT = "24 MAR 2025"                                   # PIB backgrounder on the incentive scheme
PLANNED_START_TXT = "15 OCT 2026"                              # the start that was deferred

if __name__ == "__main__":
    print(f"UPI Oct 2026: {UPI_OCT26_TXNS / 1e9:.2f}B payments, ₹{VALUE_TN:.2f}T (avg ₹{avg_ticket:,.0f}); "
          f"debit MDR up to {DEBIT_PCT_TXT} = {DEBIT_FEE_TXT} on {SALE_TXT}; cost est {COST_TXT} ({COST_CR_TXT}) vs "
          f"incentive {INC_TXT} ({INC_CR_TXT}) = {RATIO:.2f}x; new MDR {NEW_MDR_TXT} over {FLOOR_TXT}, cap {CAP_TXT} "
          f"at ₹{FEE_EXAMPLE_BIG:,}")
