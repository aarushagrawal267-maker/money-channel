"""124_toys_r_us: every figure the film may say or show.

REMAKE of 066_toys_r_us ("Why Did Toys R Us Go Bankrupt? Debt From a Buyout"; owner order, 15 Dec 2026: no new
research). The sourced constants, their source comments and every assert are copied from
pipeline/specs/066_toys_r_us.py unchanged; nothing is added but checks and the on-screen strings. Importing this
module (or running it) re-runs the old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin
each of them to the constants, so a typo cannot reach the picture.

The film's world is THE STOCKROOM AFTER CLOSING: the back stockroom of a big toy store at night, blue-and-orange
pallet racking against a painted block wall. Two units, both to scale and stated on screen:
  one toy CARTON = $10 million of a year's money (operating profit, interest);
  one DEBT CRATE = $100 million of debt (rounded to the nearest crate)."""
import datetime

# ---------------------------------------------------------------- sourced facts (old spec 066, verbatim; all SEC EDGAR, CIK 1005414)
# Form 10-K for fiscal 2016 (filed Apr 12, 2017): "On July 21, 2005, we were acquired through a $6.6 billion merger
# (the "Merger") by an investment group led by ... Bain Capital ..., Kohlberg Kravis Roberts & Co. ... and Vornado
# Realty Trust". Fiscal 2016 (year ended Jan 28, 2017): operating earnings $460M; interest expense $457M; net loss
# $29M; net sales $11,540M; "As of January 28, 2017, our total indebtedness was $4.8 billion".
DEAL_YEAR, DEAL_PRICE = 2005, 6.6e9
OP_EARNINGS_FY16, INTEREST_FY16, NET_LOSS_FY16 = 460e6, 457e6, 29e6
DEBT_FY16 = 4.8e9
# Form 10-K for fiscal 2005 (filed Apr 28, 2006): balance sheet long-term debt $5,540M + current portion $407M at
# Jan 28, 2006, vs $1,860M + $452M at Jan 29, 2005; interest expense $394M in fiscal 2005 vs $130M in fiscal 2004,
# "primarily due to the substantial increased borrowings as a result of the" Merger.
DEBT_BEFORE = 1_860e6 + 452e6
DEBT_AFTER = 5_540e6 + 407e6
INTEREST_FY04, INTEREST_FY05 = 130e6, 394e6
# Form 8-K (Sept 19, 2017): Chapter 11 petitions filed Sept 18, 2017 (E.D. Virginia).
# Form 8-K exhibit 99.3 (press release, Mar 15, 2018): motion to wind down the U.S. business and liquidate inventory
# "in all 735 of the Company's U.S. stores".
BANKRUPTCY_YEAR, US_STORES_CLOSED = 2017, 735

# ---------------------------------------------------------------- checks behind spoken / shown claims (old spec, verbatim)
assert round(OP_EARNINGS_FY16 / 1e6) == 460                          # "made four hundred sixty million"
assert INTEREST_FY16 / OP_EARNINGS_FY16 > 0.99                        # "interest ate nearly all of it"
assert round(DEAL_PRICE / 1e9, 1) == 6.6                              # "six point six billion dollars"
assert round(DEBT_BEFORE / 1e9, 1) == 2.3                             # "two point three"
assert 5.9e9 <= DEBT_AFTER < 6e9                                      # "nearly six billion"
assert round(INTEREST_FY05 / INTEREST_FY04) == 3                      # "interest tripled"
assert round(DEBT_FY16 / 1e9, 1) == 4.8                               # "four point eight billion"
assert BANKRUPTCY_YEAR - DEAL_YEAR == 12                              # "twelve years after the buyout"

# ---------------------------------------------------------------- dates named in the old spec's source comments
DEAL_DATE = datetime.date(2005, 7, 21)         # 10-K FY2016: "On July 21, 2005, we were acquired"
FY04_END = datetime.date(2005, 1, 29)          # 10-K FY2005: balance sheet "Jan 29, 2005" (debt before)
FY05_END = datetime.date(2006, 1, 28)          # 10-K FY2005: balance sheet "Jan 28, 2006" (debt after)
FY16_END = datetime.date(2017, 1, 28)          # 10-K FY2016: fiscal 2016 = year ended Jan 28, 2017
CH11_DATE = datetime.date(2017, 9, 18)         # 8-K (Sept 19, 2017): petitions filed Sept 18, 2017
WIND_DOWN_DATE = datetime.date(2018, 3, 15)    # 8-K exhibit 99.3 (Mar 15, 2018): close all 735 U.S. stores
TENK_FY16_FILED = datetime.date(2017, 4, 12)
TENK_FY05_FILED = datetime.date(2006, 4, 28)
EIGHTK_CH11 = datetime.date(2017, 9, 19)
assert DEAL_DATE.year == DEAL_YEAR and CH11_DATE.year == BANKRUPTCY_YEAR
assert FY04_END < DEAL_DATE < FY05_END                                # the buyout falls between the two balance sheets
assert FY16_END.year == 2017 and WIND_DOWN_DATE > CH11_DATE

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert round(OP_EARNINGS_FY16 / 1e6) == 460            # line 1 "made four hundred sixty million in operating profit"
assert round(INTEREST_FY16 / 1e6) == 457               # line 2 "interest ate four hundred fifty-seven million of it"
assert INTEREST_FY16 < OP_EARNINGS_FY16                # ... "of it": less than, and nearly all of, the profit
assert DEAL_YEAR == 2005 and round(DEAL_PRICE / 1e9, 1) == 6.6     # line 3 "in twenty oh five ... six point six billion"
assert round(DEBT_BEFORE / 1e9, 1) == 2.3 and 5.9e9 <= DEBT_AFTER < 6e9   # line 5 "two point three billion to nearly six"
assert round(INTEREST_FY05 / INTEREST_FY04) == 3 and round(INTEREST_FY05 / 1e6) == 394   # line 6 "tripled, to 394M"
assert round(DEBT_FY16 / 1e9, 1) == 4.8                # line 7 "by twenty sixteen, it still owed four point eight billion"
assert BANKRUPTCY_YEAR - DEAL_YEAR == 12               # line 8 "twelve years after the buyout ... Chapter Eleven"
assert US_STORES_CLOSED == 735                         # line 9 "close all seven hundred thirty-five U.S. stores"


def bn(v, d=1):
    return f"${v / 1e9:.{d}f}B"


def mn(v):
    return f"${v / 1e6:,.0f}M"


MON = ["JAN", "FEB", "MARCH", "APRIL", "MAY", "JUNE", "JULY", "AUG", "SEPT", "OCT", "NOV", "DEC"]


def dt(d, day=False):
    return f"{MON[d.month - 1]} {d.day}, {d.year}" if day else f"{MON[d.month - 1]} {d.year}"


# ---------------------------------------------------------------- what the film puts on screen
NAME_TXT = 'TOYS "R" US'
HEAD1_TXT, HEAD2_TXT = "WHAT REALLY KILLED", NAME_TXT + "?"      # the old spec's hook "What really killed Toys R Us?"
FY16_TXT = "FISCAL 2016"                         # year ended Jan 28, 2017
OP_TXT = mn(OP_EARNINGS_FY16)                    # "$460M"   operating profit (10-K: "operating earnings")
INT16_TXT = mn(INTEREST_FY16)                    # "$457M"   interest expense
LOSS_TXT = mn(NET_LOSS_FY16)                     # "$29M"    net loss (fiscal 2016)
DEAL_TXT = bn(DEAL_PRICE)                        # "$6.6B"
DEAL_DATE_TXT = dt(DEAL_DATE)                    # "JULY 2005"
BUYERS = ("BAIN CAPITAL", "KKR", "VORNADO")
DEBT_BEFORE_TXT = bn(DEBT_BEFORE)                # "$2.3B"   Jan 29, 2005
DEBT_AFTER_TXT = bn(DEBT_AFTER)                  # "$5.9B"   Jan 28, 2006 ("nearly six billion")
DEBT_BEFORE_DATE_TXT = dt(FY04_END)              # "JAN 2005"
DEBT_AFTER_DATE_TXT = dt(FY05_END)               # "JAN 2006"
INT04_TXT = mn(INTEREST_FY04)                    # "$130M"
INT05_TXT = mn(INTEREST_FY05)                    # "$394M"
FY04_TXT, FY05_TXT = "FISCAL 2004", "FISCAL 2005"
TRIPLE_TXT = f"×{round(INTEREST_FY05 / INTEREST_FY04)}"   # "×3"
DEBT16_TXT = bn(DEBT_FY16)                       # "$4.8B"
DEBT16_DATE_TXT = dt(FY16_END)                   # "JAN 2017"
CH11_TXT = "CHAPTER 11"
CH11_DATE_TXT = dt(CH11_DATE)                    # "SEPT 2017"
YEARS_TXT = f"{BANKRUPTCY_YEAR - DEAL_YEAR} YEARS ON"     # "12 YEARS ON"
SPAN_TXT = f"{DEAL_YEAR} → {BANKRUPTCY_YEAR}"    # "2005 → 2017"
STORES_TXT = str(US_STORES_CLOSED)               # "735"
STORES_DATE_TXT = dt(WIND_DOWN_DATE)             # "MARCH 2018"
DISCLAIMER_TXT = 'SOURCE: TOYS "R" US SEC FILINGS (10-K, 8-K) · NOT INVESTMENT ADVICE'

# ---------------------------------------------------------------- the two units (to scale)
CARTON = 10e6                                    # one toy carton = $10 million of a year's money
CRATE = 100e6                                    # one debt crate = $100 million of debt
CARTON_TXT = "1 CARTON = " + mn(CARTON)          # "1 CARTON = $10M"
CRATE_TXT = "1 CRATE = " + mn(CRATE)             # "1 CRATE = $100M"
OP_CARTONS = OP_EARNINGS_FY16 / CARTON           # 46.0
INT16_CARTONS = INTEREST_FY16 / CARTON           # 45.7
INT04_CARTONS = INTEREST_FY04 / CARTON           # 13.0
INT05_CARTONS = INTEREST_FY05 / CARTON           # 39.4
CRATES_BEFORE = round(DEBT_BEFORE / CRATE)       # 23  ($2.312B)
CRATES_AFTER = round(DEBT_AFTER / CRATE)         # 59  ($5.947B)
CRATES_FY16 = round(DEBT_FY16 / CRATE)           # 48  ($4.8B)

assert (HEAD1_TXT, HEAD2_TXT, FY16_TXT) == ("WHAT REALLY KILLED", 'TOYS "R" US?', "FISCAL 2016")
assert (OP_TXT, INT16_TXT, LOSS_TXT) == ("$460M", "$457M", "$29M")
assert (DEAL_TXT, DEAL_DATE_TXT) == ("$6.6B", "JULY 2005")
assert (DEBT_BEFORE_TXT, DEBT_AFTER_TXT, DEBT_BEFORE_DATE_TXT, DEBT_AFTER_DATE_TXT) == ("$2.3B", "$5.9B", "JAN 2005", "JAN 2006")
assert (INT04_TXT, INT05_TXT, TRIPLE_TXT) == ("$130M", "$394M", "×3")
assert (DEBT16_TXT, DEBT16_DATE_TXT) == ("$4.8B", "JAN 2017")
assert (CH11_DATE_TXT, YEARS_TXT, SPAN_TXT) == ("SEPT 2017", "12 YEARS ON", "2005 → 2017")
assert (STORES_TXT, STORES_DATE_TXT) == ("735", "MARCH 2018")
assert (CARTON_TXT, CRATE_TXT) == ("1 CARTON = $10M", "1 CRATE = $100M")
assert abs(OP_CARTONS - 46) < 1e-9 and abs(INT16_CARTONS - 45.7) < 1e-9
assert abs(INT04_CARTONS - 13) < 1e-9 and abs(INT05_CARTONS - 39.4) < 1e-9
assert (CRATES_BEFORE, CRATES_AFTER, CRATES_FY16) == (23, 59, 48)
assert abs(DEBT_BEFORE / CRATE - CRATES_BEFORE) < 0.5 and abs(DEBT_AFTER / CRATE - CRATES_AFTER) < 0.5
assert OP_CARTONS - INT16_CARTONS < 0.5          # the two rows differ by less than half a carton ("nearly all")
assert round(INT05_CARTONS / INT04_CARTONS) == 3 # the 2005 row is three times the 2004 row
# the description's figures (old spec description, same rounding)
assert f"${DEBT_BEFORE / 1e9:.1f} billion" == "$2.3 billion" and DEBT_AFTER < 6e9
assert f"${INTEREST_FY04 / 1e6:.0f} million" == "$130 million" and f"${INTEREST_FY05 / 1e6:.0f} million" == "$394 million"
assert f"${OP_EARNINGS_FY16 / 1e6:.0f} million" == "$460 million" and f"${INTEREST_FY16 / 1e6:.0f} million" == "$457 million"

if __name__ == "__main__":
    print(f"debt ${DEBT_BEFORE/1e9:.3f}B -> ${DEBT_AFTER/1e9:.3f}B; interest ${INTEREST_FY04/1e6:.0f}M -> "
          f"${INTEREST_FY05/1e6:.0f}M (x{INTEREST_FY05/INTEREST_FY04:.2f}); FY16 op ${OP_EARNINGS_FY16/1e6:.0f}M vs "
          f"interest ${INTEREST_FY16/1e6:.0f}M ({INTEREST_FY16/OP_EARNINGS_FY16:.1%}); debt ${DEBT_FY16/1e9:.1f}B")
    print("cartons", OP_CARTONS, INT16_CARTONS, INT04_CARTONS, INT05_CARTONS, "crates", CRATES_BEFORE, CRATES_AFTER, CRATES_FY16)
