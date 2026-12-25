"""128_costco_hot_dog: every figure the film may say or show.

REMAKE of 075_costco_hot_dog ("Why Is the Costco Hot Dog Still $1.50? The Real Reason"; owner order, 15 Dec 2026:
no new research). The sourced constants, their source comments and every assert are copied from
pipeline/specs/075_costco_hot_dog.py unchanged (only its print moved under __main__, so importing this file stays
quiet in the render workers); nothing is added but checks, spoken forms and the on-screen strings, all taken from the
old spec's own comments, script, visuals and description. Importing this module (or running it) re-runs the old checks.
The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to the constants, so a typo
cannot reach the picture.

The film's world is THE COLD STORE: a walk-in freezer at night. The price is frozen in a block of ice; inflation is
the heat in five glass thermometers (1 thermometer = 1 year of the old spec's CPI table, liquid height = what 1985's
$1.50 is in that year's dollars, to one scale); the membership is the card that opens the door. Fees and operating
profit are two separate sight-glass gauges side by side (a size comparison, never a share of a whole)."""

# ======================================================================== old spec 075, verbatim
# ---------------------------------------------------------------- sourced facts
# Price: $1.50 hot dog + soda since 1985 (Costco; NPR, June 3, 2024; Spokesman-Review, Mar 19, 2026: began with a cart
# outside Costco's Portland, Oregon, warehouse in 1985). CFO Gary Millerchip, Q3 FY2024 earnings call (May 30, 2024):
# "the $1.50 hot dog price is safe." CEO Ron Vachris (Spokesman-Review, Mar 19, 2026): "The hot dog price will not
# change as long as I'm around." Still $1.50 in 2026 (Axios, May 2, 2026: water option added, price unchanged).
PRICE, SINCE = 1.50, 1985
# Quote: former CEO W. Craig Jelinek's recollection at a 2018 Seattle-area business luncheon (first reported by
# 425 Business; repeated by Business Insider 2020, Spokesman-Review 2026): he told co-founder Jim Sinegal "we can't sell
# this hot dog for a buck fifty. We are losing our rear ends", and Sinegal replied "If you raise the effing hot dog,
# I will kill you. Figure it out." Presented as reported (one person's recollection). Jelinek also said: "We keep it
# at $1.50 and make enough money to get a fair return." -> we do NOT claim it currently loses money.
# CPI-U annual averages (BLS, via Minneapolis Fed CPI table, 1982-84=100): 1985 107.6; 1990 130.7; 2000 172.2;
# 2010 218.1; 2025 321.9.
CPI = {1985: 107.6, 1990: 130.7, 2000: 172.2, 2010: 218.1, 2025: 321.9}
# Costco Form 10-K for fiscal 2026 (52 weeks ended Aug 30, 2026; filed Oct 7, 2026): membership fees $5,907M;
# operating income $11,685M; paid members 84,100 thousand; renewal rate 92.3% U.S./Canada, 89.8% worldwide.
FEES, OP_INC, PAID_MEMBERS = 5_907e6, 11_685e6, 84.1e6

# ---------------------------------------------------------------- checks behind spoken / shown claims
real = {y: PRICE * c / CPI[SINCE] for y, c in CPI.items()}
assert abs(real[1985] - 1.50) < 1e-9
assert 4.45 < real[2025] < 4.55                     # "about four fifty in twenty twenty-five"
assert round(FEES / 1e9, 1) == 5.9                  # "five point nine billion"
assert 0.49 < FEES / OP_INC < 0.52                  # "about half of Costco's operating profit"
assert round(OP_INC / 1e9, 1) == 11.7
assert round(PAID_MEMBERS / 1e6) == 84             # "eighty four million paid members"
# ======================================================================== end of the old spec's block

# ---------------------------------------------------------------- from the old spec's own source comments / visuals
RENEW_US_CA, RENEW_WORLD = 0.923, 0.898        # comment: "renewal rate 92.3% U.S./Canada, 89.8% worldwide"
FY_END = "AUG 30, 2026"                         # comment: "52 weeks ended Aug 30, 2026"
TENK_FILED = "OCT 7, 2026"                      # comment: "filed Oct 7, 2026"
QUOTE_TALK_YEAR = 2018                          # comment: "a 2018 Seattle-area business luncheon"
VACHRIS_YEAR = 2026                             # comment: "CEO Ron Vachris (Spokesman-Review, Mar 19, 2026)"
STILL_YEAR = 2026                               # comment: "Still $1.50 in 2026 (Axios, May 2, 2026)"
assert (RENEW_US_CA, RENEW_WORLD, QUOTE_TALK_YEAR, VACHRIS_YEAR, STILL_YEAR) == (0.923, 0.898, 2018, 2026, 2026)
assert SINCE < QUOTE_TALK_YEAR < VACHRIS_YEAR                   # story time only moves forward after the hook

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert PRICE == 1.50 and SINCE == 1985                          # line 1 "a dollar fifty since nineteen eighty-five"
assert 4.45 < real[2025] < 4.55                                 # line 2 "about four fifty in twenty twenty-five"
assert round(FEES / 1e9, 1) == 5.9                              # line 7 "five point nine billion dollars in fiscal 2026"
assert 0.49 < FEES / OP_INC < 0.52                              # line 8 "equal to about half of Costco's operating profit"
assert round(PAID_MEMBERS / 1e6, 1) == 84.1                     # line 9 "eighty-four point one million paid members"


# ---------------------------------------------------------------- what the film puts on screen
def usd(v):
    """$1.50 / $4.49"""
    return f"${v:.2f}"


def busd(v):
    """$5.9B / $11.7B"""
    return f"${v / 1e9:.1f}B"


PRICE_TXT = usd(PRICE)                                     # "$1.50"
SINCE_TXT = str(SINCE)                                     # "1985"
ABOUT_TXT = f"${round(real[2025] * 2) / 2:.2f}"            # "$4.50" (shown as ABOUT $4.50; the thermometer says $4.49)
YEARS = tuple(CPI)                                         # (1985, 1990, 2000, 2010, 2025)
REAL = tuple(real[y] for y in YEARS)                       # liquid heights, $ of that year
REAL_TXT = tuple(usd(v) for v in REAL)                     # ("$1.50", "$1.82", "$2.40", "$3.04", "$4.49")
FEES_TXT = busd(FEES)                                      # "$5.9B"
OP_TXT = busd(OP_INC)                                      # "$11.7B"
MEMBERS_TXT = f"{PAID_MEMBERS / 1e6:.1f}M"                 # "84.1M"
RENEW_TXT = f"{RENEW_US_CA:.1%} RENEW IN THE U.S. & CANADA \u00b7 {RENEW_WORLD:.1%} WORLDWIDE"

# A: frame 0 (the old spec's hook "Why is this hot dog still $1.50?" and its photo card "hot dog + soda, since 1985")
KICK_TXT = "COSTCO FOOD COURT \u00b7 HOT DOG + SODA"
Q_TXT = ("WHY IS IT STILL ", PRICE_TXT + "?")             # one line: white, then ice
HOOK_L_SUB = f"SINCE {SINCE}"
HOOK_R_PRE = "ABOUT"
HOOK_R_SUB = f"WITH INFLATION, {YEARS[-1]}"
P01_TXT = "PHOTO: GOTOVAN \u00b7 CC BY 2.0"
# T: line 2 (the old spec's line chart "$1.50 hot dog vs inflation", x = CPI years, x_label "CPI-U, BLS")
T_HEAD_TXT = "WITH INFLATION"
T_SUB_TXT = f"{PRICE_TXT} OF {SINCE}, IN EACH YEAR'S DOLLARS"
T_SRC_TXT = "CPI-U ANNUAL AVERAGES, BLS"
T_ICE_TXT = f"HOT DOG + SODA: STILL {PRICE_TXT}"
T_SCALE = tuple(f"${k}" for k in range(1, 5))             # "$1" .. "$4" on the tubes
# B: lines 3-4 (the old spec's photo label "As Craig Jelinek tells it (2018)" and its quote card)
JEL_TXT = ("CRAIG", "JELINEK", "EX-CEO")
SIN_TXT = ("JIM", "SINEGAL", "CO-FOUNDER")
ASK_TXT = "ASKED HIM TO RAISE IT"
RECALL_TXT = f"AS JELINEK RECALLS IT \u00b7 {QUOTE_TALK_YEAR} TALK"
REPLY_TXT = ("\u201c\u2026I WILL KILL YOU.", "FIGURE IT OUT.\u201d")   # verbatim, from the reported quote's end
REPLY_SRC1_TXT = "SINEGAL'S REPLY, AS JELINEK RECALLS IT"
REPLY_SRC2_TXT = f"{QUOTE_TALK_YEAR} TALK, REPORTED BY 425 BUSINESS"
# C: line 5 (CEO Ron Vachris, 2026, verbatim) + the real food-court sign
VACHRIS_Q_TXT = ("\u201cTHE HOT DOG PRICE", "WILL NOT CHANGE AS", "LONG AS I'M AROUND.\u201d")
VACHRIS_BY_TXT = f"RON VACHRIS, COSTCO CEO \u00b7 {VACHRIS_YEAR}"
STILL_TXT = f"STILL {PRICE_TXT} IN {STILL_YEAR}"
P02_TXT = "A COSTCO FOOD COURT SIGN"
P02_CREDIT_TXT = "PHOTO: BASYKES \u00b7 CC BY 2.0"
# D: line 6 (the old spec's "The catch" pair: hot dog = gets you in / membership)
CATCH_TXT = "THE CATCH"
DOOR1_TXT, DOOR2_TXT = "THE REAL", "PRODUCT:"
MEMBERSHIP_TXT = "MEMBERSHIP"
CARD_TXT = "MEMBER"
# F: line 7 (the old spec's stat card "$5.9B membership fees, fiscal 2026 (10-K)")
F_HEAD_TXT = "MEMBERSHIP FEES"
F_SUB_TXT = f"FISCAL 2026 \u00b7 YEAR ENDED {FY_END}"
F_SRC_TXT = f"COSTCO FORM 10-K, FILED {TENK_FILED}"
# G: line 8 (the old spec's bars "Costco, fiscal 2026": Op. profit / Fees), side by side, one scale
G_HEAD_TXT = "COSTCO, FISCAL 2026"
G_OP_TXT = "OPERATING PROFIT"
G_FEES_TXT = "MEMBERSHIP FEES"
G_HALF_TXT = "ABOUT HALF"
G_EQ_TXT = "EQUAL TO ABOUT HALF OF OPERATING PROFIT"
# M: line 9 (one tiny card = one million paid members: 84 cards and a tenth of one)
M_SUB_TXT = "PAID MEMBERS"
CARD_UNIT = 1e6
CARD_UNIT_TXT = "1 CARD = 1 MILLION PAID MEMBERS"
# A again: lines 10-11 (the old spec's lesson card "Cheap on purpose? / Ask what it's / really selling.")
LESSON_TXT = ("CHEAP ON PURPOSE?", "WHAT IS IT REALLY SELLING?")
HERE_TXT = ("HERE, IT'S", "THE MEMBERSHIP.")
# the fixed line (the old spec's disclaimer, verbatim)
DISCLAIMER_TXT = "Sources: Costco FY2026 10-K, BLS CPI, news reports \u00b7 see description"

assert PRICE_TXT == "$1.50" and SINCE_TXT == "1985" and ABOUT_TXT == "$4.50"
assert REAL_TXT == ("$1.50", "$1.82", "$2.40", "$3.04", "$4.49") and YEARS == (1985, 1990, 2000, 2010, 2025)
assert abs(float(ABOUT_TXT[1:]) - real[2025]) < 0.05                    # "about": $4.49 -> $4.50
assert FEES_TXT == "$5.9B" and OP_TXT == "$11.7B" and MEMBERS_TXT == "84.1M"
assert RENEW_TXT.startswith("92.3% RENEW") and "89.8% WORLDWIDE" in RENEW_TXT
assert HOOK_R_SUB.endswith("2025") and RECALL_TXT.endswith("2018 TALK") and VACHRIS_BY_TXT.endswith("2026")
assert STILL_TXT == "STILL $1.50 IN 2026" and F_SUB_TXT.endswith("AUG 30, 2026")
assert DISCLAIMER_TXT == "Sources: Costco FY2026 10-K, BLS CPI, news reports \u00b7 see description"
_screen = " ".join([KICK_TXT, *Q_TXT, *REPLY_TXT, REPLY_SRC1_TXT, *VACHRIS_Q_TXT, G_EQ_TXT, *LESSON_TXT, *HERE_TXT]).upper()
assert "EFF" not in _screen and "LOS" not in _screen                    # no swear word, no "losing money" claim
assert "COMES FROM" not in _screen and "OF PROFIT" not in _screen       # a size comparison, never a share of profit
assert int(PAID_MEMBERS // CARD_UNIT) == 84 and abs(PAID_MEMBERS / CARD_UNIT - 84.1) < 1e-9
assert G_EQ_TXT.startswith("EQUAL TO ABOUT HALF")

if __name__ == "__main__":
    print(f"$1.50 in 1985 = ${real[2025]:.2f} in 2025; fees/op income {FEES / OP_INC:.1%}")
    print("thermometers:", dict(zip(YEARS, REAL_TXT)), "| fees", FEES_TXT, "op", OP_TXT, "members", MEMBERS_TXT)
