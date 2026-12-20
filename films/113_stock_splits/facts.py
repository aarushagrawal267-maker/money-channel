"""113_stock_splits: every figure the film may say or show.

REMAKE of 071_stock_splits (owner order, 15 Dec 2026: no new research). The sourced facts (NVIDIA Form 8-K and
Q1 FY2025 press release, May 22, 2024; NVIDIA Form 10-Q for the quarter ended Apr 28, 2024; Yahoo Finance NVDA
history) and the asserts are copied from pipeline/specs/071_stock_splits.py; nothing is added. Importing this module
(or running it) re-runs the old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each
of them to the computed values, so a typo cannot reach the picture.

The glass is drawn from these numbers too: one pane cut by the leading into SPLIT pieces (2 x 5), the company
window's panes each cut into SPLIT, and the dividend roundel cut into SPLIT wedges."""
import datetime

# ---------------------------------------------------------------- sourced facts (old spec, verbatim)
# NVIDIA Form 8-K and Q1 FY2025 press release (SEC EDGAR, May 22, 2024): "ten-for-one forward stock split";
# each holder of record at the close on June 6, 2024 receives "nine additional shares" for each share, distributed
# after the close on June 7, 2024; trading "on a split-adjusted basis at market open on Monday, June 10, 2024".
# Reason given (same press release): "to make stock ownership more accessible to employees and investors."
# Dividend: raised from $0.04 to $0.10 per share, "equivalent to $0.01 per share on a post-split basis".
SPLIT = 10
DIV_PRE, DIV_POST = 0.10, 0.01
# NVIDIA Form 10-Q for the quarter ended Apr 28, 2024 (cover page): shares outstanding "as of May 24, 2024,
# was 2.46 billion". Same 10-Q, Note 15 pro forma: basic EPS $6.04 -> $0.60 post-split (not shown on screen).
SHARES_PRE = 2.46e9
# Yahoo Finance NVDA daily history (split-adjusted), fetched 2026-12-02: close Fri June 7, 2024 = 120.888
# (= $1,208.88 before adjusting for the split); open Mon June 10, 2024 = 120.37.
CLOSE_JUN7_PRE = 1208.88
OPEN_JUN10 = 120.37
QUOTE = "to make stock ownership more accessible to employees and investors"
RECORD_DATE = datetime.date(2024, 6, 6)          # holders of record at the close
CLOSE_DATE = datetime.date(2024, 6, 7)           # last pre-split close; new shares distributed after it
OPEN_DATE = datetime.date(2024, 6, 10)           # split-adjusted trading from the open
RELEASE_DATE = datetime.date(2024, 5, 22)        # 8-K / Q1 FY2025 press release
SHARES_ASOF = datetime.date(2024, 5, 24)         # 10-Q cover-page share count

# ---------------------------------------------------------------- the old spec's checks (verbatim)
SHARES_POST = SHARES_PRE * SPLIT
ONE_SHARE_AFTER = CLOSE_JUN7_PRE / SPLIT
CAP_PRE = SHARES_PRE * CLOSE_JUN7_PRE
CAP_POST = SHARES_POST * ONE_SHARE_AFTER
assert abs(CAP_PRE - CAP_POST) < 1                                  # same total value, before and after
assert round(CAP_PRE / 1e12) == 3                                   # "about three trillion dollars"
assert round(ONE_SHARE_AFTER, 2) == 120.89 and abs(SPLIT * ONE_SHARE_AFTER - CLOSE_JUN7_PRE) < 1e-9
assert 1150 < CLOSE_JUN7_PRE < 1250                                 # "twelve hundred dollars"
assert 115 < OPEN_JUN10 < 125                                       # "one twenty"
assert 2.4e9 < SHARES_PRE < 2.6e9 and round(SHARES_POST / 1e9) == 25   # "about two and a half billion to twenty-five billion"
assert abs(DIV_PRE / SPLIT - DIV_POST) < 1e-12                       # description: "$0.10 a share became $0.01"

# ---------------------------------------------------------------- calendar (the on-screen dates and weekdays)
assert RECORD_DATE.strftime("%A") == "Thursday"
assert CLOSE_DATE.strftime("%A") == "Friday"                        # line 4 "closed Friday"
assert OPEN_DATE.strftime("%A") == "Monday"                         # line 6 "Monday"
assert (OPEN_DATE - CLOSE_DATE).days == 3                           # the weekend in between
assert CLOSE_DATE.year == 2024 and CLOSE_DATE.month == 6            # line 2 "In June twenty twenty-four"

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert SPLIT == 10                                                  # line 2 "ten-for-one"; line 3 "became ten"
assert SPLIT - 1 == 9                                               # on screen: "+9 NEW SHARES FOR EACH ONE"
assert int(CLOSE_JUN7_PRE) == 1208 and round(CLOSE_JUN7_PRE % 1 * 100) == 88
#                                                                     line 4 "twelve hundred and eight dollars,
#                                                                     eighty-eight cents"
assert int(round(ONE_SHARE_AFTER, 2)) == 120 and round(round(ONE_SHARE_AFTER, 2) % 1 * 100) == 89
#                                                                     line 5 "one hundred twenty dollars,
#                                                                     eighty-nine cents each"
assert round(OPEN_JUN10) == 120                                     # line 6 "opened near one twenty"
assert 2.4e9 < SHARES_PRE < 2.6e9 and round(SHARES_POST / 1e9) == 25   # line 9 "about two and a half billion
#                                                                     became twenty-five billion"
assert round(CAP_PRE / 1e12) == 3 and round(CAP_POST / 1e12) == 3   # line 10 "about three trillion dollars,
#                                                                     before and after"
assert round(DIV_PRE * 100) == 10 and round(DIV_POST * 100) == 1    # line 11 "ten cents became one cent"


def usd(v, d=2):
    return f"${v:,.{d}f}"


# ---------------------------------------------------------------- what the film puts on screen
SPLIT_TXT = f"{SPLIT}-FOR-1"                           # "10-FOR-1"
PRE_TXT = usd(CLOSE_JUN7_PRE)                          # "$1,208.88"
POST_TXT = usd(ONE_SHARE_AFTER)                        # "$120.89"
OPEN_TXT = usd(OPEN_JUN10)                             # "$120.37"
SH_PRE_TXT = f"{SHARES_PRE / 1e9:.2f} BILLION"         # "2.46 BILLION"
SH_POST_TXT = f"{SHARES_POST / 1e9:.1f} BILLION"       # "24.6 BILLION"
CAP_TXT = f"≈ ${CAP_PRE / 1e12:.0f} TRILLION"          # "≈ $3 TRILLION" (both ways)
DIV_PRE_TXT = usd(DIV_PRE)                             # "$0.10"
DIV_POST_TXT = usd(DIV_POST)                           # "$0.01"
DIV_CENT_TXT = f"{round(DIV_POST * 100)}¢"             # "1¢" on each wedge
NINE_TXT = f"+{SPLIT - 1}"                             # "+9"
CLOSE_TAG = "FRI JUNE 7, 2024 · CLOSE"
OPEN_TAG = "MON JUNE 10, 2024 · OPEN"
RECORD_TAG = "HOLDERS OF RECORD AT THE CLOSE, JUNE 6, 2024"
SHARES_ASOF_TAG = "SHARES OUTSTANDING · MAY 24, 2024 · 10-Q"
CAP_NOTE = "AT THE JUNE 7, 2024 CLOSE · OUR CALCULATION"
QUOTE_SRC = "NVIDIA PRESS RELEASE · MAY 22, 2024"
DISCLAIMER_TXT = "NVIDIA FILINGS · NOT A STOCK TIP · NOT FINANCIAL ADVICE"

# the leaded table (lines 9-10): number and unit in separate cells
SH_PRE_NUM, SH_POST_NUM = f"{SHARES_PRE / 1e9:.2f}", f"{SHARES_POST / 1e9:.1f}"   # "2.46", "24.6" (BILLION)
CAP_NUM = f"≈ ${CAP_PRE / 1e12:.0f}"                  # "≈ $3" (TRILLION), before
CAP_NUM_POST = f"≈ ${CAP_POST / 1e12:.0f}"            # after: the same
assert (SH_PRE_NUM, SH_POST_NUM, CAP_NUM, CAP_NUM_POST) == ("2.46", "24.6", "≈ $3", "≈ $3")
assert SPLIT_TXT == "10-FOR-1" and NINE_TXT == "+9"
assert (PRE_TXT, POST_TXT, OPEN_TXT) == ("$1,208.88", "$120.89", "$120.37")
assert (SH_PRE_TXT, SH_POST_TXT, CAP_TXT) == ("2.46 BILLION", "24.6 BILLION", "≈ $3 TRILLION")
assert (DIV_PRE_TXT, DIV_POST_TXT, DIV_CENT_TXT) == ("$0.10", "$0.01", "1¢")
assert CLOSE_TAG.startswith(CLOSE_DATE.strftime("%a").upper()) and OPEN_TAG.startswith(OPEN_DATE.strftime("%a").upper())
# the division shown: $1,208.88 / 10 = $120.888, shown to the cent as $120.89. The film never writes
# "10 x $120.89 = $1,208.88" (that product is $1,208.90); the ten pieces are "the same $1,208.88" because each is
# exactly a tenth of it.
DIV10_TXT = f"{PRE_TXT} ÷ {SPLIT}"                     # "$1,208.88 ÷ 10"
assert abs(SPLIT * ONE_SHARE_AFTER - CLOSE_JUN7_PRE) < 1e-9 and round(CLOSE_JUN7_PRE / SPLIT, 2) == 120.89
assert abs(SPLIT * 120.89 - CLOSE_JUN7_PRE) > 0.01          # why the product is never written with rounded cents
DIV_EQ_TXT = f"{SPLIT} × {DIV_POST_TXT} = {DIV_PRE_TXT}"   # "10 × $0.01 = $0.10"
assert abs(SPLIT * DIV_POST - DIV_PRE) < 1e-12
# the company value, both ways: shares x price
CAP_PRE_EQ = f"{SHARES_PRE / 1e9:.2f}B × {PRE_TXT}"    # "2.46B × $1,208.88"
CAP_POST_EQ = f"{SHARES_POST / 1e9:.1f}B × {POST_TXT}" # "24.6B × $120.89"
assert abs(SHARES_PRE * CLOSE_JUN7_PRE - SHARES_POST * ONE_SHARE_AFTER) < 1

# ---------------------------------------------------------------- the glass (drawn from the facts)
PANE_COLS, PANE_ROWS = 2, 5                            # one share cut into 2 x 5 = SPLIT pieces
assert PANE_COLS * PANE_ROWS == SPLIT
WIN_COLS, WIN_ROWS = 3, 2                              # the company window: 6 panes, each cut into 2 x 5 = 60
SUB_COLS, SUB_ROWS = 2, 5
assert SUB_COLS * SUB_ROWS == SPLIT
WEDGES = SPLIT                                         # the dividend roundel: 10 wedges of 1 cent

if __name__ == "__main__":
    print(f"cap ${CAP_PRE/1e12:.3f}T both ways; 1 share ${CLOSE_JUN7_PRE} -> 10 x ${ONE_SHARE_AFTER:.3f}; "
          f"shares {SHARES_PRE/1e9:.2f}B -> {SHARES_POST/1e9:.1f}B; open {OPEN_JUN10}")
    print(SPLIT_TXT, PRE_TXT, POST_TXT, OPEN_TXT, SH_PRE_TXT, SH_POST_TXT, CAP_TXT, DIV_PRE_TXT, DIV_POST_TXT,
          DIV10_TXT, DIV_EQ_TXT, CAP_PRE_EQ, CAP_POST_EQ)
