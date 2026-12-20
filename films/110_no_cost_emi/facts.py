"""110_no_cost_emi: every figure, date, name, quote and source line the film may say or show.

REMAKE of 045_no_cost_emi (owner order, 15 Dec 2026: no new research). The constants, their source comments and the
asserts are copied from pipeline/specs/045_no_cost_emi.py; nothing is added. Importing this module (or running it)
re-runs the old checks. The *_TXT strings are what goes on screen; the checks below pin each of them to the old
constants, so a typo cannot reach the picture.

The old spec's cautions are kept:
  * the worked example is SBI Card's own (its No Cost EMI terms page): ₹35,000, 6 months, 14% a year on a reducing
    balance, a 3.96% (₹1,386) brand cashback, so the loan is booked on ₹33,614 and the EMI is ₹5,833;
  * 6 x ₹5,833 = ₹34,998: SBI Card's page gives the total paid as ₹35,000 (rounded EMIs), so the board writes
    "6 x ₹5,833 ≈ ₹35,000", never "=";
  * the GST figure applies HDFC Bank's rule (18% GST on the interest part of an EMI) to SBI Card's example: about
    ₹250 (₹249.48); the processing fee is HDFC Bank's range (₹99 to ₹699 + GST); fees vary by bank, card and offer;
  * Kotak: sellers and brands fund No Cost EMI, while the bank still charges interest + GST;
  * RBI 2013: quoted word for word, from the circular's paragraph 3.

The balance on the board (scene.py) tips with the square root of the rupees out of balance (tilt_for), so the ₹250 of
GST tips it a little and the interest alone a lot; with the fee it settles between the ₹99 and ₹699 ends. It is a
picture of the sums, not a chart, and no figure is read off it."""

import math

# ---------------------------------------------------------------- sourced facts (verbatim from the old spec)
# SBI Card, "No Cost EMI" terms/calculator page (sbicard.com/.../offers/calculator/cal-tc.html, checked 25 Nov 2026):
# "The Brands or Manufacturer/OEMs ... bear the interest cost for EMI on specific tenures" (called "Interest
# Subvention"); "Manufacturer cashback equivalent to interest levied amount is credited / adjusted upfront".
# Worked example on that page: transaction Rs 35,000, 6-month EMI, "14% rate of interest on monthly reducing
# balance", manufacturer cashback 3.96% = Rs 1,386, loan booked on Rs 33,614, EMI Rs 5,833, total paid Rs 35,000.
# The page also says SBI Card does not use the "No Cost" label in promotions because of RBI guidelines.
PRICE = 35_000
MONTHS = 6
RATE = 0.14
CASHBACK = 1_386
BOOKED = 33_614
EMI_SBI = 5_833
# HDFC Bank, "EasyEMI on Credit Card" (hdfc.bank.in/easyemi/credit-card, checked 25 Nov 2026):
# "Processing Fee - ₹99 to ₹699 + GST (*varies by product and merchant) applicable on EMI transactions";
# "GST of 18% is applicable. GST will be applicable on the Interest Component of EMI."
FEE_MIN, FEE_MAX = 99, 699
GST = 0.18
# Kotak Mahindra Bank, "How to avail Amazon No Cost EMI on credit cards" (10 Dec 2025): "Participating sellers and
# brands fund No Cost EMI"; "Bank will continue to charge interest + GST"; "GST & processing fees may be applicable".
# RBI circular RBI/2013-14/292, "Pernicious practices of select banks deterring customer protection and accounting
# integrity" (17 Sept 2013), para 3: in credit card zero percent EMI schemes "the interest element is often
# camouflaged and passed on to customer in the form of processing fee"; "the very concept of zero percent interest
# is non-existent".
RBI_YEAR = 2013
# FX for the one USD equivalent: rupee closed at 93.44 per US dollar on 18 Nov 2026 (PTI, via Telangana Today).
INR_PER_USD = 93.44

# ---------------------------------------------------------------- the old spec's checks behind spoken / shown claims
r = RATE / 12
emi = BOOKED * r / (1 - (1 + r) ** -MONTHS)
assert abs(emi - EMI_SBI) < 2, emi                           # SBI Card's EMI reproduces at 14% on reducing balance
assert abs(EMI_SBI * MONTHS - PRICE) < 5                     # "you still repay thirty-five thousand" (rounded EMIs)
assert BOOKED + CASHBACK == PRICE                            # loan = price minus the brand's discount
assert abs(emi * MONTHS - BOOKED - CASHBACK) < 15            # interest at 14% ≈ the discount (Rs 1,386)
assert round(CASHBACK / PRICE * 100, 2) == 3.96              # SBI Card: "3.96%"
assert round(RATE * 100) == 14                               # "fourteen percent"
gst_on_interest = CASHBACK * GST
assert abs(gst_on_interest - 249.48) < 0.01                  # "about two hundred fifty rupees"
assert round(gst_on_interest, -1) == 250
usd = PRICE / INR_PER_USD
assert 370 < usd < 380 and round(usd / 5) * 5 == 375, usd  # "about three hundred seventy-five dollars"
assert (FEE_MIN, FEE_MAX) == (99, 699)                       # "ninety-nine to six hundred ninety-nine rupees"
extra_low = gst_on_interest + FEE_MIN * (1 + GST)
extra_high = gst_on_interest + FEE_MAX * (1 + GST)
assert 365 < extra_low < 370 and 1070 < extra_high < 1075    # description: "roughly ₹366 to ₹1,074 extra"
assert RBI_YEAR == 2013

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert PRICE == 35_000                                       # line 2 "thirty-five thousand rupees"; line 6 "thirty-five thousand"
assert round(usd / 5) * 5 == 375                             # line 2 "about three hundred seventy-five dollars"
assert MONTHS == 6 and round(RATE * 100) == 14               # line 3 "over six months at fourteen percent a year"
assert CASHBACK == 1_386                                     # line 4 "thirteen hundred eighty-six rupees of interest"
assert MONTHS == 6 and abs(EMI_SBI * MONTHS - PRICE) < 5     # line 6 "your six payments still add up to thirty-five thousand"
assert round(GST * 100) == 18 and round(gst_on_interest, -1) == 250   # line 8 "eighteen percent ... about two hundred fifty"
assert (FEE_MIN, FEE_MAX) == (99, 699)                       # line 9 "ninety-nine to six hundred ninety-nine rupees"
assert RBI_YEAR == 2013                                      # line 10 "In twenty thirteen"

# ---------------------------------------------------------------- what the film puts on screen
PRICE_TXT = f"₹{PRICE:,}"                                    # "₹35,000"
USD_TXT = f"≈ ${round(usd / 5) * 5:.0f}"                     # "≈ $375"
FX_TXT = f"AT ₹{INR_PER_USD:.2f} PER $ · 18 NOV 2026"         # "AT ₹93.44 PER $ · 18 NOV 2026"
MONTHS_TXT = f"{MONTHS} MONTHLY EMIs"                        # "6 MONTHLY EMIs"
RATE_TXT = f"{RATE * 100:.0f}% A YEAR"                       # "14% A YEAR"
RATE_NUM_TXT = f"{RATE * 100:.0f}%"                          # "14%"
INTEREST_TXT = f"₹{CASHBACK:,}"                              # "₹1,386" (the interest = the brand's cashback)
CASHBACK_PCT_TXT = f"{CASHBACK / PRICE * 100:.2f}%"          # "3.96%"
LOAN_TXT = f"₹{BOOKED:,}"                                    # "₹33,614"
EMI_TXT = f"₹{EMI_SBI:,}"                                    # "₹5,833"
TOTAL_TXT = f"₹{PRICE:,}"                                    # "₹35,000" (SBI Card's total paid)
GST_RATE_TXT = f"{GST * 100:.0f}%"                           # "18%"
GST_TXT = f"₹{round(gst_on_interest, -1):.0f}"               # "₹250" (shown with "≈"; exact ₹249.48)
GST_EXACT_TXT = f"₹{gst_on_interest:.2f}"                    # "₹249.48"
FEE_TXT = f"₹{FEE_MIN}–₹{FEE_MAX}"                            # "₹99–₹699"
RBI_TXT = f"{RBI_YEAR}"                                      # "2013"
ZERO_TXT = "0%"                                              # the "0% INTEREST" claim being weighed
EXTRA_TXT = f"₹{extra_low:,.0f} to ₹{extra_high:,.0f}"       # description only: "₹366 to ₹1,074"
assert (PRICE_TXT, USD_TXT, MONTHS_TXT, RATE_TXT, RATE_NUM_TXT) == ("₹35,000", "≈ $375", "6 MONTHLY EMIs", "14% A YEAR", "14%")
assert (INTEREST_TXT, CASHBACK_PCT_TXT, LOAN_TXT, EMI_TXT, TOTAL_TXT) == ("₹1,386", "3.96%", "₹33,614", "₹5,833", "₹35,000")
assert (GST_RATE_TXT, GST_TXT, GST_EXACT_TXT, FEE_TXT, RBI_TXT) == ("18%", "₹250", "₹249.48", "₹99–₹699", "2013")
assert FX_TXT == "AT ₹93.44 PER $ · 18 NOV 2026" and EXTRA_TXT == "₹366 to ₹1,074"
# the board's arithmetic, re-checked from the strings themselves
_rs = lambda s: int(s.replace("₹", "").replace(",", ""))     # noqa: E731
assert _rs(LOAN_TXT) + _rs(INTEREST_TXT) == _rs(PRICE_TXT)   # ₹33,614 + ₹1,386 = ₹35,000 (the loan card)
assert abs(MONTHS * _rs(EMI_TXT) - _rs(TOTAL_TXT)) < 5       # 6 x ₹5,833 ≈ ₹35,000 (written with ≈)
assert MONTHS * _rs(EMI_TXT) == 34_998                       # ... it is ₹34,998, hence "≈"
assert abs(float(GST_RATE_TXT[:-1]) / 100 * _rs(INTEREST_TXT) - float(GST_EXACT_TXT[1:])) < 0.005
assert float(CASHBACK_PCT_TXT[:-1]) == round(_rs(INTEREST_TXT) / _rs(PRICE_TXT) * 100, 2)

# the balance: a SENSITIVE balance (a picture of the sums, not a chart): it tips with the square root of the rupees out
# of balance, so the interest alone (₹1,386) tips it 6.5 degrees and the ₹250 of GST still shows (2.8 degrees)
TILT_FULL = 6.5
def tilt_for(rupees):
    return TILT_FULL * math.sqrt(max(0.0, rupees) / CASHBACK)
TILT_INTEREST = tilt_for(CASHBACK)                                       # 6.5: line 4, nobody has paid it yet
TILT_LEVEL = tilt_for(0)                                                 # 0: line 5, discount = interest
TILT_GST = tilt_for(gst_on_interest)                                     # ≈ 2.76: line 8
TILT_FEE_LO = tilt_for(extra_low)                                        # ≈ 3.34: GST + a ₹99 fee + its GST
TILT_FEE_HI = tilt_for(extra_high)                                       # ≈ 5.72: GST + a ₹699 fee + its GST
TILT_FEE = (TILT_FEE_LO + TILT_FEE_HI) / 2                               # line 9: it settles between the two ends
assert abs(TILT_INTEREST - 6.5) < 1e-9 and TILT_LEVEL == 0 and 2.7 < TILT_GST < 2.8
assert TILT_GST < TILT_FEE_LO < TILT_FEE < TILT_FEE_HI < TILT_INTEREST

# source lines shown on the board (the old spec's sources and dates)
SRC = dict(
    sbi="SBI CARD, NO COST EMI TERMS · CHECKED 25 NOV 2026",
    hdfc="HDFC BANK, EASYEMI ON CREDIT CARD · CHECKED 25 NOV 2026",
    kotak="KOTAK MAHINDRA BANK · 10 DEC 2025",
    rbi="RBI/2013-14/292 · 17 SEPT 2013",
    fx="₹93.44 PER $ · PTI, 18 NOV 2026",
)
RBI_QUOTE = "the very concept of zero percent interest is non-existent"
RBI_QUOTE2 = "the interest element is often camouflaged and passed on to customer in the form of processing fee"
RBI_TITLE = "Pernicious practices of select banks deterring customer protection and accounting integrity"
KOTAK_QUOTE = "Participating sellers and brands fund No Cost EMI"
SBI_TERM = "Interest Subvention"
SOURCE_LINE = "SBI CARD'S WORKED EXAMPLE · FEES VARY BY BANK · NOT FINANCIAL ADVICE"

if __name__ == "__main__":
    print(f"EMI ₹{emi:.2f} (SBI ₹{EMI_SBI}); interest ₹{CASHBACK} = {CASHBACK_PCT_TXT}; loan {LOAN_TXT}; "
          f"6 x {EMI_TXT} = ₹{MONTHS * EMI_SBI:,} ≈ {TOTAL_TXT}; GST {GST_EXACT_TXT} ≈ {GST_TXT}; {USD_TXT}; "
          f"extra {EXTRA_TXT}; tilts {TILT_INTEREST:.2f} / {TILT_GST:.2f} / {TILT_FEE_LO:.2f}-{TILT_FEE_HI:.2f} -> {TILT_FEE:.2f} deg")
