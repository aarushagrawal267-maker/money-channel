"""118_starbucks_bank: every figure the film may say or show.

REMAKE of 060_starbucks_bank (owner order, 15 Dec 2026: no new research). The sourced constants, their source comments
and the asserts are copied from pipeline/specs/060_starbucks_bank.py; nothing is added. Importing this module (or
running it) re-runs the old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of
them to the constants, so a typo cannot reach the picture.

The film's world is a theatre CLOAKROOM: money handed over now and claimed later hangs on the hooks. The two strips of
claim tickets (money in, money out) are drawn to scale against each other (one length per dollar)."""

# ---------------------------------------------------------------- sourced facts (old spec 060, verbatim)
# Starbucks Corp. Form 10-K for fiscal 2026 (52 weeks ended Sept 27, 2026; filed Nov 12, 2026, SEC EDGAR accession
# 0000829224-26-000162), $ millions.
# Note 11 Deferred Revenue, "Changes in our deferred revenue balance related to our stored value cards and loyalty
# program": balance Sept 28, 2025 1,751.7; "Revenue deferred - card activations, card reloads and Stars earned"
# 15,130.7; "Revenue recognized - card and Stars redemptions and breakage" (14,995.1); other (8.9); divestiture of
# China retail (199.7); balance Sept 27, 2026 1,678.7 (about $1.6B of it current).
BAL_START, LOADED, REDEEMED, OTHER, DIVEST, BAL_END = 1_751.7e6, 15_130.7e6, 14_995.1e6, -8.9e6, -199.7e6, 1_678.7e6
# Note 1 (Stored value cards): "Amounts loaded onto stored value cards are initially recorded as deferred revenue and
# recognized as revenue upon redemption"; in the U.S. cards "do not have an expiration date"; breakage revenue fiscal
# 2026: $198.2M in company-operated coffeehouse revenues + $24.0M in licensed coffeehouse revenues.
BREAKAGE_CO, BREAKAGE_LIC = 198.2e6, 24.0e6
# Consolidated statement of earnings / MD&A: interest expense fiscal 2026 $(531.3)M; total net revenues $37,910.6M.
INTEREST_EXPENSE = 531.3e6
CARD_INTEREST = 0          # card / app balances earn the customer no interest (no interest is paid on them)
TOTAL_REV = 37_910.6e6

# ---------------------------------------------------------------- checks behind spoken / shown claims (old spec, verbatim)
assert abs(BAL_START + LOADED - REDEEMED + OTHER + DIVEST - BAL_END) < 0.1e6   # roll-forward ties out
assert round(BAL_END / 1e9, 1) == 1.7                                     # "one point seven billion"
assert round(LOADED / 1e9) == 15 and round(REDEEMED / 1e9) == 15          # "about fifteen billion went in ... nearly all came out"
BREAKAGE = BREAKAGE_CO + BREAKAGE_LIC
assert abs(BREAKAGE - 222.2e6) < 1e3                                      # "two hundred twenty two million"
assert round(INTEREST_EXPENSE / 1e6) == 531                               # "five hundred thirty one million"

# ---------------------------------------------------------------- the quoted 10-K words (old spec's source comment)
QUOTE_DEFERRED = ("Amounts loaded onto stored value cards are initially recorded as deferred revenue and recognized "
                  "as revenue upon redemption")
QUOTE_EXPIRY = "do not have an expiration date"

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert round(BAL_END / 1e9, 1) == 1.7                                     # line 1 "one point seven billion dollars in drinks"
assert round(LOADED / 1e9) == 15                                          # line 3 "about fifteen billion went in"
assert REDEEMED / LOADED > 0.99                                           # line 4 "nearly all came out"
assert round(INTEREST_EXPENSE / 1e6) == 531                               # line 7 "five hundred thirty-one million"
assert CARD_INTEREST == 0                                                 # line 8 "it pays zero"
assert round(BREAKAGE / 1e6) == 222                                       # line 10 "two hundred twenty-two million"
assert CARD_INTEREST == 0                                                 # lines 11-12 "held interest-free", "earns no interest"


def bn(v, d=1):
    return f"${v / 1e9:.{d}f}B"


def mn(v, d=0):
    return f"${v / 1e6:,.{d}f}M"


# ---------------------------------------------------------------- what the film puts on screen
BAL_TXT = bn(BAL_END)                            # "$1.7B"
BAL_EXACT_TXT = mn(BAL_END, 1)                   # "$1,678.7M"
BAL_START_TXT = bn(BAL_START, 2)                 # "$1.75B" (description)
BAL_END2_TXT = bn(BAL_END, 2)                    # "$1.68B" (description)
DATE_TXT = "SEPT 27, 2026"
FY_TXT = "FISCAL 2026"
IN_TXT = bn(LOADED)                              # "$15.1B"
OUT_TXT = bn(REDEEMED)                           # "$15.0B"
INT_TXT = mn(INTEREST_EXPENSE)                   # "$531M"
CARD_INT_TXT = f"${CARD_INTEREST}"               # "$0"
CARD_RATE_TXT = f"{CARD_INTEREST}%"              # "0%"
BREAK_TXT = mn(BREAKAGE)                         # "$222M"
BREAK_CO_TXT = mn(BREAKAGE_CO, 1)                # "$198.2M"
BREAK_LIC_TXT = mn(BREAKAGE_LIC, 1)              # "$24.0M"
SOURCE_TXT = "STARBUCKS FY2026 10-K"
DISCLAIMER_TXT = "STARBUCKS FY2026 10-K · NOT AFFILIATED · NOT FINANCIAL ADVICE"

# the two ticket strips, to scale (one length per dollar): out as a fraction of in
FR_OUT = REDEEMED / LOADED                       # 0.991

assert (BAL_TXT, BAL_EXACT_TXT, BAL_START_TXT, BAL_END2_TXT) == ("$1.7B", "$1,678.7M", "$1.75B", "$1.68B")
assert (IN_TXT, OUT_TXT, INT_TXT, CARD_INT_TXT, CARD_RATE_TXT) == ("$15.1B", "$15.0B", "$531M", "$0", "0%")
assert (BREAK_TXT, BREAK_CO_TXT, BREAK_LIC_TXT) == ("$222M", "$198.2M", "$24.0M")
assert abs(BREAKAGE_CO + BREAKAGE_LIC - 222.2e6) < 1e3                    # $198.2M + $24.0M = $222.2M (shown as a sum)
assert round(FR_OUT, 3) == 0.991
# the description's figures (old spec description, same rounding)
assert f"${BAL_START/1e9:.2f}B" == "$1.75B" and f"${LOADED/1e9:.1f}B" == "$15.1B" and f"${REDEEMED/1e9:.1f}B" == "$15.0B"
assert f"${INTEREST_EXPENSE/1e6:.0f}M" == "$531M" and f"${BREAKAGE/1e6:.0f}M" == "$222M"


if __name__ == "__main__":
    print(f"balance ${BAL_END/1e9:.2f}B, in ${LOADED/1e9:.1f}B out ${REDEEMED/1e9:.1f}B, breakage ${BREAKAGE/1e6:.1f}M, "
          f"interest ${INTEREST_EXPENSE/1e6:.0f}M")
    print(BAL_TXT, BAL_EXACT_TXT, IN_TXT, OUT_TXT, INT_TXT, CARD_INT_TXT, BREAK_TXT, BREAK_CO_TXT, BREAK_LIC_TXT)
    print(f"strips: out = {FR_OUT:.4f} of in")
