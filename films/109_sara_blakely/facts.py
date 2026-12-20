"""109_sara_blakely: every figure, date, name and source line the film may say or show.

REMAKE of 047_sara_blakely (owner order, 15 Dec 2026: no new research). The constants, their source comments and the
asserts are copied from pipeline/specs/047_sara_blakely.py; nothing is added. Importing this module (or running it)
re-runs the old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to the
old constants, so a typo cannot reach the picture.

The old spec's cautions are kept:
  * Spanx is private: the first-year and second-year sales ($4M, $10M) are company / founder figures reported by
    Fortune, not audited; the film says "reported" and the board says REPORTED;
  * "billionaire" is a Forbes ESTIMATE (2012); Fortune says her net worth fell below $1 billion in 2020 (attributed);
  * 2021: Blackstone bought a MAJORITY stake that VALUED Spanx at $1.2 billion; the price paid was not disclosed and
    Blakely kept a significant stake. $1.2 billion is a valuation of the company, not money she was paid;
  * the hosiery mills: "after multiple rejections" (Fortune); no count of mills is given, so the film shows none.

The board is a cutting mat with a one-inch grid (scene.py: INCH world px). Two things on it are drawn to scale from
these numbers: the elastic strips of line 7 (one grid square = $1 million of reported sales: 4 and 10 squares) and
the tape measure of line 8 (one inch = one year: 2000 at 0, 2012 at 12)."""

# ---------------------------------------------------------------- sourced facts (verbatim from the old spec)
# CNN Business (Rob McLean, Jill Disis, Oct 21, 2021, "Spanx is now worth $1.2 billion"): Blakely "started the
# company in 2000 with $5,000 in savings"; Forbes named her "the youngest self-made female billionaire in 2012".
# Fortune (Sept 20, 2025): she started Spanx with "five grand from selling fax machines"; founded 2000, aged 29.
SAVINGS = 5_000
FOUNDED, FOUNDED_AGE = 2000, 29
# CNBC (Apr 3, 2019) and Fortune (Sept 20, 2025): seven years selling fax machines door to door (Fortune: before
# joining office-supply company Danka as a national sales trainer). CNBC: she cut the feet out of pantyhose to
# look better in "fitted white pants".
FAX_YEARS = 7
# Fortune (Sept 20, 2025): found a hosiery mill to make the prototype "after multiple rejections"; Spanx on Oprah's
# Favorite Things in November 2000; sales of $4 million in the first year and $10 million in the second
# (as reported by Fortune; Spanx is private, so these are not audited figures).
SALES_Y1, SALES_Y2 = 4e6, 10e6
# Forbes billionaires list, March 2012 (reported by CNN Business 2021, The Week 2012, Marketplace Mar 14, 2012):
# youngest self-made woman billionaire, aged 41; Spanx "estimated to be worth $1 billion"; Blakely "is the sole
# owner of the company, which has no debt and has never received outside investment" (The Week, citing Forbes).
FORBES_YEAR, FORBES_AGE = 2012, 41
FORBES_VALUE = 1e9
# Reuters via CNBC (Oct 20, 2021): Blackstone to buy a majority stake in Spanx, "valuing the shapewear maker at
# $1.2 billion". CNN Business (Oct 21, 2021): price paid not disclosed; Blakely keeps a "significant" equity stake
# and becomes executive chairwoman.
DEAL_YEAR, DEAL_VALUATION = 2021, 1.2e9
# Fortune (Sept 20, 2025): her net worth fell below $1 billion in 2020 (description only, attributed).
# (The old spec kept this in the description; the film also shows it, attributed to Fortune, as the "other side".)
DIP_YEAR = 2020
OPRAH_YEAR = 2000                                             # "Oprah's Favorite Things in November 2000" (Fortune)

# ---------------------------------------------------------------- the old spec's checks behind spoken / shown claims
assert SAVINGS == 5000                                        # "five thousand dollars in savings"
assert FORBES_YEAR - FOUNDED == 12                            # "twelve years later"
assert FORBES_AGE - (FORBES_YEAR - FOUNDED) == FOUNDED_AGE    # sources agree: 29 in 2000, 41 in 2012
assert FAX_YEARS == 7                                         # "seven years"
assert (SALES_Y1, SALES_Y2) == (4e6, 10e6)                    # "four million, then ten million"
assert FORBES_VALUE >= 1e9                                    # "a billionaire" (Forbes estimate)
assert round(DEAL_VALUATION / 1e9, 1) == 1.2                  # "one point two billion"
assert DEAL_YEAR - FOUNDED == 21                              # "twenty-one years" self-funded (Fortune) / shown
multiple = DEAL_VALUATION / SAVINGS
assert multiple == 240_000                                    # description: valuation = 240,000x the savings

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert SAVINGS == 5_000                                       # lines 1, 13->1 "five thousand dollars in savings"
assert round(DEAL_VALUATION / 1e9, 1) == 1.2                  # lines 1, 11 "one point two billion"
assert FAX_YEARS == 7                                         # line 2 "for seven years"
assert FOUNDED == 2000 == OPRAH_YEAR                          # line 4 "In two thousand"; line 6 "That November"
assert SALES_Y1 / 1e6 == 4 and SALES_Y2 / 1e6 == 10           # line 7 "four million in year one, then ten million"
assert FORBES_YEAR == 2012                                    # line 8 "In twenty twelve"
assert DIP_YEAR == 2020 and FORBES_YEAR < DIP_YEAR < DEAL_YEAR   # line 10 "in twenty twenty" (story order holds)
assert FOUNDED < FORBES_YEAR < DIP_YEAR < DEAL_YEAR           # 2000, 2012, 2020, 2021: time only moves forward

# ---------------------------------------------------------------- what the film puts on screen
SAVINGS_TXT = f"${SAVINGS:,}"                                 # "$5,000"
VAL_TXT = f"${DEAL_VALUATION / 1e9:.1f} BILLION"              # "$1.2 BILLION"
VAL_NUM_TXT = f"${DEAL_VALUATION / 1e9:.1f}"                  # "$1.2" (+ BILLION on its own line)
FOUNDED_TXT = f"{FOUNDED}"                                    # "2000"
AGE0_TXT = f"AGE {FOUNDED_AGE}"                               # "AGE 29"
FAX_TXT = f"{FAX_YEARS} YEARS"                                # "7 YEARS"
OPRAH_TXT = f"NOV {OPRAH_YEAR}"                               # "NOV 2000"
Y1_TXT = f"${SALES_Y1 / 1e6:.0f}M"                            # "$4M"
Y2_TXT = f"${SALES_Y2 / 1e6:.0f}M"                            # "$10M"
SQ_UNIT = 1e6                                                 # one grid square of the mat = $1 million
Y1_SQ, Y2_SQ = SALES_Y1 / SQ_UNIT, SALES_Y2 / SQ_UNIT          # 4 and 10 squares long (to scale)
FORBES_TXT = f"{FORBES_YEAR}"                                 # "2012"
AGE1_TXT = f"AGE {FORBES_AGE}"                                # "AGE 41"
SPAN_TXT = f"{FORBES_YEAR - FOUNDED} YEARS"                   # "12 YEARS" (the tape: one inch per year)
TAPE_INCHES = FORBES_YEAR - FOUNDED                           # 12
OWNED_TXT = "100%"                                            # sole owner (The Week, citing Forbes)
OWNED_SHARE = 1.0
DIP_TXT = f"{DIP_YEAR}"                                       # "2020"
BELOW_TXT = f"BELOW ${FORBES_VALUE / 1e9:.0f} BILLION"        # "BELOW $1 BILLION" (Fortune)
LINE_TXT = f"${FORBES_VALUE / 1e9:.0f} BILLION"               # "$1 BILLION" (the hem line of the dip)
DEAL_TXT = f"{DEAL_YEAR}"                                     # "2021"
assert (SAVINGS_TXT, VAL_TXT, VAL_NUM_TXT, FOUNDED_TXT, AGE0_TXT, FAX_TXT) == (
    "$5,000", "$1.2 BILLION", "$1.2", "2000", "AGE 29", "7 YEARS")
assert (OPRAH_TXT, Y1_TXT, Y2_TXT, Y1_SQ, Y2_SQ) == ("NOV 2000", "$4M", "$10M", 4.0, 10.0)
assert (FORBES_TXT, AGE1_TXT, SPAN_TXT, TAPE_INCHES, OWNED_TXT) == ("2012", "AGE 41", "12 YEARS", 12, "100%")
assert (DIP_TXT, BELOW_TXT, LINE_TXT, DEAL_TXT) == ("2020", "BELOW $1 BILLION", "$1 BILLION", "2021")
assert int(OWNED_TXT[:-1]) == round(OWNED_SHARE * 100)
assert int(SAVINGS_TXT[1:].replace(",", "")) == SAVINGS and float(VAL_NUM_TXT[1:]) * 1e9 == DEAL_VALUATION
assert int(FAX_TXT.split()[0]) == FAX_YEARS and int(SPAN_TXT.split()[0]) == FORBES_YEAR - FOUNDED
assert int(AGE1_TXT.split()[1]) - int(AGE0_TXT.split()[1]) == TAPE_INCHES   # 41 - 29 = 12 on the same tape

# source dates shown on the board (the old spec's sources)
SRC = dict(
    cnn="CNN BUSINESS, 21 OCT 2021",
    reuters="REUTERS VIA CNBC, 20 OCT 2021",
    cnbc="CNBC, 3 APR 2019",
    fortune="FORTUNE, 20 SEPT 2025",
    forbes="FORBES, MARCH 2012",
    week="THE WEEK, 2012 (CITING FORBES)",
)
SOURCES_LINE = "SOURCES: CNN, REUTERS, FORBES, FORTUNE, CNBC · SEE DESCRIPTION"

if __name__ == "__main__":
    print(f"{SAVINGS_TXT} ({FOUNDED}, {AGE0_TXT}) -> {VAL_TXT} valuation ({DEAL_TXT}, {multiple:,.0f}x the savings); "
          f"{FAX_TXT} of fax machines; {OPRAH_TXT}; sales {Y1_TXT} then {Y2_TXT} (reported); Forbes {FORBES_TXT} "
          f"{AGE1_TXT}, {SPAN_TXT}, {OWNED_TXT} owned; {DIP_TXT} {BELOW_TXT} (Fortune)")
