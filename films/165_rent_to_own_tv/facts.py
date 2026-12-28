"""165_rent_to_own_tv: every figure the film may say or show (NEW topic, new research, verified 27 Dec 2026).

THE STORY: rent-to-own lets you take a TV home today for a weekly payment, typically with no credit check and no
down payment. In the Congressional Research Service's example (from testimony at a 2001 House hearing), a 19-inch
colour TV with a $300 retail price cost $16 a week for 52 weeks: $832 in total, an effective APR of about 254%. The
FTC told Congress (2011) that rent-to-own prices can be two to three times retail. The lease is week to week (you can
hand the item back), but pay until you own it and you pay $532 over the store price. Lesson: saving the same $16 a
week buys the TV outright in 19 weeks.

SOURCES (opened 27 Dec 2026):
  1. Pauline Smale, "Consumer Rental-Purchase (Rent-to-Own) Agreements", Congressional Research Service report
     RS21467, updated April 18, 2007 (the lead called it undated: the report's own header says "Updated April 18,
     2007"), read on EveryCRSReport: https://www.everycrsreport.com/reports/RS21467.html
     "One example was a 19-inch color television with a retail price of $300. The rent-to-own agreement was for $16
     per week for 52 weeks resulting in a total purchase price of $832. The APR for this transaction would be about
     254%." Footnote 2: the example comes from "Testimony at recent hearings": House Committee on Financial Services,
     Subcommittee on Financial Institutions and Consumer Credit, hearing on H.R. 1701, 107th Cong., July 12, 2001.
     Also: "The transaction typically does not require a down payment or a credit check."; "The total of the
     installment payments can be two to three times (sometimes more) the retail price of the item."; "If the
     agreement is not renewed the item may simply be returned."; "Rent-to-own agreements usually include delivery,
     setup, pickup, and repair service. The costs of these 'free' services are reflected in the rent-to-own prices."
  2. Prepared Statement of the Federal Trade Commission on Rent-to-Own Transactions, before the House Financial
     Services Committee, Subcommittee on Financial Institutions and Consumer Credit, July 26, 2011 (presented by
     Charles Harwood, Deputy Director, Bureau of Consumer Protection). The lead's ftc.gov PDF now answers 404 (and so
     does its alternative address); the same statement was read on the committee's site:
     https://financialservices.house.gov/UploadedFiles/072611harwood.pdf
     (hearing record: "Examining Rental Purchase Agreements and the Potential Role for Federal Regulation", Serial
     No. 112-49, https://www.govinfo.gov/content/pkg/CHRG-112hhrg67944/html/CHRG-112hhrg67944.htm)
     "... the prices charged by the industry for purchasing the merchandise (which can be two to three times higher
     than retail prices) ..."; "RTO agreements typically do not require any downpayment or credit check"
     (oral summary, hearing record); "consumers are under no obligation to continue making payments beyond the
     current weekly or monthly period".
  3. Consumer Reports, press release "Rent-to-own services can have equivalent interest rates as high as 311
     percent", 22 Jun 2011:
     https://www.consumerreports.org/media-room/press-releases/2011/06/rent-to-own-services-can-have-equivalent-interest-rates-as-high-as-311-percent-/
     "a $612 Toshiba laptop ... at $38.99 a week for 48 weeks, for a total of $1,872 ... the same as buying the laptop
     at the manufacturer's suggested retail price and financing it at an interest rate of 311 percent."; "you can
     easily end up paying two to three times the amount it would cost to buy an item outright"; "If you can afford the
     weekly or monthly payment of a rent-to-own agreement, consider saving that amount instead." Used in the
     description only (corroboration); not on screen, not spoken.

  Leads checked:
   - $300 TV, $16 x 52 = $832, about 254% APR (CRS RS21467): CONFIRMED (report updated 18 Apr 2007; example from 2001
     House testimony). The APR is re-computed below: 254.1% (52 weekly payments, first one week after delivery).
   - "two to three times retail, and sometimes more" (FTC, 26 Jul 2011): CONFIRMED "two to three times higher than
     retail prices" in the FTC statement; the "sometimes more" is the CRS report's wording, not the FTC's.
   - up to 311% (Consumer Reports, Jun 2011): CONFIRMED (release dated 22 Jun 2011); description only.
   - "70% end up buying" / "most customers keep paying until they own it": the FTC's 2000 survey found 70% of rented
     MERCHANDISE was bought (FTC statement 2011, CRS 2007), but the same FTC statement says industry store data put the
     purchase rate under 40%. Disputed, and about items not customers: DROPPED. The film says only "pay until it's
     yours" (a condition), never "most customers".
"""
import datetime as dt
import math

# ------------------------------------------------------------------ sources
CRS_NAME = "Congressional Research Service, \"Consumer Rental-Purchase (Rent-to-Own) Agreements\", RS21467 (Pauline Smale)"
CRS_ID = "RS21467"
CRS_DATE = dt.date(2007, 4, 18)          # (1) "Updated April 18, 2007"
CRS_URL = "https://www.everycrsreport.com/reports/RS21467.html"
HEARING_DATE = dt.date(2001, 7, 12)      # (1) footnote 2: the example's source, House hearing on H.R. 1701
FTC_NAME = "Prepared Statement of the Federal Trade Commission on Rent-to-Own Transactions, House Financial Services Subcommittee on Financial Institutions and Consumer Credit"
FTC_DATE = dt.date(2011, 7, 26)          # (2)
FTC_URL = "https://financialservices.house.gov/UploadedFiles/072611harwood.pdf"
FTC_URL_LEAD = "https://www.ftc.gov/sites/default/files/documents/public_statements/prepared-statement-federal-trade-commission-rent-own-transactions/110726renttoowntestimony.pdf"
FTC_RECORD_URL = "https://www.govinfo.gov/content/pkg/CHRG-112hhrg67944/html/CHRG-112hhrg67944.htm"
CR_NAME = "Consumer Reports, \"Rent-to-own services can have equivalent interest rates as high as 311 percent\""
CR_DATE = dt.date(2011, 6, 22)           # (3) "Release date 06/22/2011"
CR_URL = ("https://www.consumerreports.org/media-room/press-releases/2011/06/"
          "rent-to-own-services-can-have-equivalent-interest-rates-as-high-as-311-percent-/")

# ------------------------------------------------------------------ the CRS example (1)
TV_INCH = 19                             # "a 19-inch color television"
RETAIL = 300                             # "with a retail price of $300"
WEEKLY = 16                              # "$16 per week"
WEEKS = 52                               # "for 52 weeks"
TOTAL = 832                              # "a total purchase price of $832"
APR_PCT = 254                            # "The APR for this transaction would be about 254%"

assert WEEKLY * WEEKS == TOTAL           # 16 x 52 = 832


def _apr(price, pay, n, due=False):
    """Nominal APR (weekly rate x 52) of n weekly payments `pay` against a cash price; first payment a week later
    (due=False) or at delivery (due=True). Bisection on the weekly rate."""
    lo, hi = 1e-9, 1.0
    for _ in range(200):
        i = (lo + hi) / 2
        pv = pay * (1 - (1 + i) ** -n) / i * ((1 + i) if due else 1)
        lo, hi = (i, hi) if pv > price else (lo, i)
    return 52 * (lo + hi) / 2 * 100


APR_CALC = _apr(RETAIL, WEEKLY, WEEKS)                   # 254.14%: the report's "about 254%"
assert round(APR_CALC) == APR_PCT, APR_CALC
assert abs(APR_CALC - 254.14) < 0.01
APR_DUE = _apr(RETAIL, WEEKLY, WEEKS, due=True)          # 271%: if the first $16 is paid at delivery (not shown)
assert 270 < APR_DUE < 272

# ------------------------------------------------------------------ computed for the film
EXTRA = TOTAL - RETAIL                   # $532 over the store price
assert EXTRA == 532
MULT = TOTAL / RETAIL                    # 2.77x the retail price: inside the FTC's "two to three times"
MULT_TXT = f"{MULT:.1f}"
assert MULT_TXT == "2.8" and 2 <= MULT <= 3
PRICE_SLIPS = RETAIL / WEEKLY            # 18.75 weekly payments add up to the store price
assert PRICE_SLIPS == 18.75
SAVE_WEEKS = math.ceil(RETAIL / WEEKLY)  # save $16 a week: 19 weeks to have the $300
SAVED = SAVE_WEEKS * WEEKLY              # $304 after 19 weeks (18 weeks = $288 is not enough)
assert SAVE_WEEKS == 19 and SAVED == 304 and SAVED >= RETAIL > (SAVE_WEEKS - 1) * WEEKLY
WEEKS_SPARED = WEEKS - SAVE_WEEKS        # 33 weeks (not shown)
assert WEEKS_SPARED == 33

# ------------------------------------------------------------------ the FTC (2)
FTC_LO, FTC_HI = 2, 3                    # "can be two to three times higher than retail prices"

# ------------------------------------------------------------------ Consumer Reports (3), description only
CR_PRICE, CR_WEEKLY, CR_WEEKS, CR_TOTAL, CR_PCT = 612, 38.99, 48, 1872, 311
assert round(CR_WEEKLY * CR_WEEKS) == CR_TOTAL                      # 1,871.52
assert round(_apr(CR_PRICE, CR_WEEKLY, CR_WEEKS)) == CR_PCT         # 310.9% -> "311 percent"

# ------------------------------------------------------------------ on-screen strings (every figure from above)
D = "\u2013"
X = "\u00d7"
HOOK_Q = ["IS RENT-TO-OWN", "WORTH IT?"]                 # on the TV screen
TAG_TOP = f"{TV_INCH}-INCH COLOR TV"                      # the store's swing tag
TAG_PRICE = f"${RETAIL}"
HOOK_BIG = f"${TOTAL}"
HOOK_SUB = "IN WEEKLY PAYMENTS"
HOOK_SRC = f"CRS REPORT {CRS_ID}, {CRS_DATE.year} \u00b7 {HEARING_DATE.year} EXAMPLE"
PITCH = ["TAKE IT", "HOME TODAY!"]                        # day-glo store cards (generic, no store named)
PITCH2 = ["NO CREDIT", "CHECK!"]
PITCH_SRC = f"STORE CARDS: ILLUSTRATION \u00b7 CRS {CRS_DATE.year}, FTC {FTC_DATE.year}"
WEEK_CARD = [f"${WEEKLY}", "A WEEK"]
WEEK_SRC = f"CRS {CRS_ID} \u00b7 {HEARING_DATE.year} EXAMPLE"
CRS_CARD = [f"CRS REPORT {CRS_ID}", f"UPDATED {CRS_DATE.day} {CRS_DATE:%b %Y}".upper(),
            f"EXAMPLE FROM {HEARING_DATE.year} HOUSE TESTIMONY:", f"{TV_INCH}-INCH COLOR TV, ${RETAIL} RETAIL"]
SLIP_HEAD = "WEEKLY PAYMENT"
SLIP_AMT = f"${WEEKLY}.00"
GRID_HEAD = f"{WEEKS} WEEKS"
GRID_KEY = f"1 SLIP = 1 WEEK'S ${WEEKLY} (ILLUSTRATION)"
TOTAL_EQ = f"{WEEKS} {X} ${WEEKLY} ="
TOTAL_BIG = f"${TOTAL}"
APR_BIG = f"{APR_PCT}%"
APR_TXT = ["A YEAR, COUNTED", "AS INTEREST (APR)"]
APR_ABOUT = "ABOUT"
APR_SRC = f"CRS {CRS_ID}, {CRS_DATE.year} \u00b7 {HEARING_DATE.year} EXAMPLE"
FTC_BIG = f"{FTC_LO}{D}{FTC_HI}{X}"
FTC_TXT = "THE RETAIL PRICE"
FTC_SUB = "WHAT RENT-TO-OWN CAN COST"
FTC_SRC = f"FTC STATEMENT TO CONGRESS \u00b7 {FTC_DATE:%d %b %Y}".upper()
TAGS3 = [f"${RETAIL}"] * 3                                # three store tags = 3x retail
DEAL_MULT = f"THIS DEAL: {MULT_TXT}{X}"
BACK_TXT = ["WEEK-TO-WEEK LEASE", "RETURN IT", "ANY TIME"]
BACK_SUB = "PRICE USUALLY INCLUDES DELIVERY AND REPAIRS"
BACK_SRC = f"CRS {CRS_DATE.year} \u00b7 FTC {FTC_DATE.year}"
PRICE_LINE = f"${RETAIL} STORE PRICE"
EXTRA_BIG = f"+${EXTRA}"
EXTRA_TXT = f"MORE THAN THE ${RETAIL} PRICE"
SAVE_TXT = [f"SAVE ${WEEKLY}", "A WEEK"]
SAVE_BIG = f"{SAVE_WEEKS} WEEKS"
SAVE_EQ = f"{SAVE_WEEKS} {X} ${WEEKLY} = ${SAVED}"
SAVE_TXT2 = "BUY IT OUTRIGHT"
SOURCES_TXT = f"Sources: CRS {CRS_ID} ({CRS_DATE.year}); FTC to Congress ({FTC_DATE.year}) \u00b7 see description"
DISCLAIMER_TXT = "For education only \u00b7 Not financial advice"

assert HOOK_BIG == TOTAL_BIG == "$832" and TAG_PRICE == "$300" and EXTRA_BIG == "+$532"
assert APR_BIG == "254%" and SAVE_EQ == "19 \u00d7 $16 = $304" and TOTAL_EQ == "52 \u00d7 $16 ="
