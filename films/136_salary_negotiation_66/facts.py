"""136_salary_negotiation_66: every figure the film may say or show (NEW topic, new research, verified 26 Dec 2026).

THE STORY: in a Pew Research Center survey of US workers (American Trends Panel wave 121, 6-12 Feb 2023), 60% of
workers who are not self-employed said they did NOT ask for higher pay than first offered the last time they were
hired; 30% asked, 10% don't remember. Of those who asked, 28% were given the pay they asked for, 38% more than first
offered but less than they asked for, 35% only the first offer. 28% + 38% = 66% came out above the first offer.
The money math (our own illustration, not a Pew figure): an extra $3,000 a year at the start, carried through 30 years
of 3% raises, adds up to $3,000 x (1.03^30 - 1) / 0.03 = $142,726 of extra pay before tax (about $143,000).
Lesson: your first salary is the base every percentage raise multiplies, so ask once, politely, with a market number.

PRIMARY SOURCES (opened 26 Dec 2026 with curl, HTTP 200; WebFetch is not needed):
  1. Pew Research Center, "When negotiating starting salaries, most U.S. women and men don't ask for higher pay",
     short read by Kim Parker, published 5 Apr 2023:
     https://www.pewresearch.org/short-reads/2023/04/05/when-negotiating-starting-salaries-most-us-women-and-men-dont-ask-for-higher-pay/
  2. Pew Research Center, topline "2023 Pew Research Center's American Trends Panel, Survey of U.S. Workers, Wave 121
     February 2023, Final Topline, February 6-12, 2023" (file dated 4 Apr 2023, 2 pages, read with pdftotext):
     https://www.pewresearch.org/wp-content/uploads/2023/04/sr_2023.04.04_salaryneg_topline.pdf
     (the lead's legacy.pewresearch.org copy of the same file fails TLS on this machine; the www copy is the one the
     short read links to.)

Every number shown or spoken is a constant here with its source; anything computed is asserted. The *_TXT strings
are exactly what goes on screen, pinned to the constants. Importing this module re-runs every check (quietly; run it
as a script to print the figures). Currency: US dollars.

The film's world is THE NIGHT BRICKYARD: a bricklayer's site after dark under halogen work lamps, brick piers and
pallets of bricks, galvanised scaffold tubes, a builder's string line, stencilled site markings. Bricks are the unit
of every count (1 brick = 1% of workers; 1 brick = $100 of extra pay).
"""
from datetime import date

ACCESSED = date(2026, 12, 26)

# ---------------------------------------------------------------- the sources
SR_NAME = "Pew Research Center, short read (Kim Parker)"
SR_TITLE = "When negotiating starting salaries, most U.S. women and men don't ask for higher pay"
SR_URL = ("https://www.pewresearch.org/short-reads/2023/04/05/"
          "when-negotiating-starting-salaries-most-us-women-and-men-dont-ask-for-higher-pay/")
SR_PUB = date(2023, 4, 5)
TOP_NAME = "Pew Research Center, ATP Wave 121 topline (Survey of U.S. Workers)"
TOP_URL = "https://www.pewresearch.org/wp-content/uploads/2023/04/sr_2023.04.04_salaryneg_topline.pdf"
TOP_PUB = date(2023, 4, 4)
FIELD_FROM, FIELD_TO = date(2023, 2, 6), date(2023, 2, 12)          # topline: "FEBRUARY 6-12, 2023"
assert FIELD_FROM.weekday() == 0 and FIELD_TO.weekday() == 6        # a Monday to a Sunday
assert FIELD_FROM < FIELD_TO < TOP_PUB < SR_PUB

# ---------------------------------------------------------------- JOBNEG1 (topline p.1; short read)
# "ASK ALL EMPLOYED ADULTS WITH ONE JOB OR A PRIMARY JOB AND NOT SELF-EMPLOYED (JOBTYPEMOD=1-3,5,99) [n=5,188]:
#  JOBNEG1 Thinking about the last time you were hired for a job, did you ask for higher pay than what was offered
#  at first?  30 Yes, asked for higher pay / 60 No, did not ask for higher pay / 10 Don't remember / * No answer"
# Short read: "Most U.S. workers who are not self-employed say they did not ask for higher pay than what was
# initially offered the last time they were hired for a job".
N_WORKERS = 5_188
Q_TEXT = "Thinking about the last time you were hired for a job, did you ask for higher pay than what was offered at first?"
ASKED_PCT = 30
DIDNT_PCT = 60
DONT_REMEMBER_PCT = 10
assert ASKED_PCT + DIDNT_PCT + DONT_REMEMBER_PCT == 100              # one brick each on a 10 x 10 pallet face
assert DIDNT_PCT / 100 * 10 == 6                                     # "six in ten didn't ask"
assert DIDNT_PCT == 2 * ASKED_PCT                                    # twice as many didn't ask as did

# ---------------------------------------------------------------- JOBNEG2 (topline p.2; short read)
# "... WHO ASKED FOR HIGHER PAY WHEN THEY WERE LAST HIRED (JOBNEG1=1) [n=1,673]: JOBNEG2 When you asked for higher pay,
#  were you...  28 Given the pay you asked for / 38 Given more than was offered at first, but less than what you asked
#  for / 35 Only given the pay that was offered at first / * No answer"
# Short read: "Among workers who did ask for higher pay, 28% say they were given the pay they asked for, 38% say they were
# given more than was originally offered but less than they had asked for, and 35% say they were only given what was
# first offered."
N_ASKED = 1_673
GOT_ASKED_PCT = 28
GOT_SOME_PCT = 38
FIRST_ONLY_PCT = 35
assert GOT_ASKED_PCT + GOT_SOME_PCT + FIRST_ONLY_PCT == 101          # rounding (topline: rows may not total 100%)
GOT_MORE_PCT = GOT_ASKED_PCT + GOT_SOME_PCT                          # own sum of the two published shares
assert GOT_MORE_PCT == 66                                            # (true value between 65 and 67: rounded inputs)
assert round(GOT_MORE_PCT / 100 * 3) == 2                            # "about two in three"

# ---------------------------------------------------------------- the money math (own illustration, not from Pew)
# An EXAMPLE: asking adds $3,000 a year to the first salary; every raise is 3% of pay, so the extra $3,000 grows 3% a
# year with it; 30 years of pay; nominal dollars, before tax, no investment return, no job changes.
EXTRA_START = 3_000
RAISE = 0.03
YEARS = 30
EXTRA_BY_YEAR = [EXTRA_START * (1 + RAISE) ** k for k in range(YEARS)]   # year 1 .. year 30
TOTAL = sum(EXTRA_BY_YEAR)
assert abs(TOTAL - EXTRA_START * ((1 + RAISE) ** YEARS - 1) / RAISE) < 1e-6   # the geometric-series formula
assert 142_726 < TOTAL < 142_727                                     # $142,726.24
TOTAL_EXACT = int(round(TOTAL))
assert TOTAL_EXACT == 142_726
TOTAL_ROUND = 143_000                                                # "about one hundred forty-three thousand"
assert round(TOTAL, -3) == TOTAL_ROUND
YEAR30 = EXTRA_BY_YEAR[-1]
assert 7_069 < YEAR30 < 7_070                                         # $7,069.70 in year 30 (3,000 x 1.03^29)
YEAR30_ROUND = int(round(YEAR30))
assert YEAR30_ROUND == 7_070
assert abs(EXTRA_BY_YEAR[1] - 3_090) < 1e-9                          # year 2: $3,090
MULT = TOTAL / EXTRA_START
assert 47.5 < MULT < 47.6                                            # 30 years of pay = 47.6 x the first extra $3,000
NAIVE = EXTRA_START * YEARS                                          # without raises: 30 x $3,000 = $90,000
assert NAIVE == 90_000 and TOTAL - NAIVE > 52_000                    # raises add $52,726 on top

# bricks: 1 brick = $100 of extra pay (true scale): a pier per year, 30 bricks in year 1 up to 70.7 in year 30
BRICK_USD = 100
PIER_BRICKS = [v / BRICK_USD for v in EXTRA_BY_YEAR]
assert PIER_BRICKS[0] == 30 and 70.69 < PIER_BRICKS[-1] < 70.70
BRICKS = TOTAL / BRICK_USD
assert 1_427 < BRICKS < 1_428                                        # 1,427.3 bricks in all
START_BRICKS = EXTRA_START // BRICK_USD
assert START_BRICKS == 30


# ---------------------------------------------------------------- formatting
def usd(n):
    return "$" + f"{int(round(n)):,}"


assert usd(142_726.24) == "$142,726" and usd(3000) == "$3,000"
APPROX = "\u2248"
DOT = "\u00b7"

# ---------------------------------------------------------------- what the film puts on screen
GOT_MORE_TXT = f"{GOT_MORE_PCT}%"                                    # "66%"
DIDNT_TXT = f"{DIDNT_PCT}%"                                          # "60%"
ASKED_TXT = f"{ASKED_PCT}%"                                          # "30%"
DONT_REM_TXT = f"{DONT_REMEMBER_PCT}%"                               # "10%"
GOT_ASKED_TXT = f"{GOT_ASKED_PCT}%"                                  # "28%"
GOT_SOME_TXT = f"{GOT_SOME_PCT}%"                                    # "38%"
FIRST_ONLY_TXT = f"{FIRST_ONLY_PCT}%"                                # "35%"
SUM_TXT = f"{GOT_ASKED_PCT}% + {GOT_SOME_PCT}% = {GOT_MORE_PCT}%"     # "28% + 38% = 66%"
SURVEY_TXT = "PEW RESEARCH  \u00b7  FEB 2023"
FIELD_TXT = f"{N_WORKERS:,} U.S. WORKERS  \u00b7  FEB 6\u201312, 2023"   # "5,188 U.S. WORKERS · FEB 6–12, 2023"
ASKED_N_TXT = f"OF {N_ASKED:,} WHO ASKED  \u00b7  FEB 2023"           # "OF 1,673 WHO ASKED · FEB 2023"
BRICK_PCT_KEY = "1 BRICK = 1% OF WORKERS"
BRICK_USD_KEY = f"1 BRICK = ${BRICK_USD} OF EXTRA PAY"               # "1 BRICK = $100 OF EXTRA PAY"
EXTRA_TXT = "+" + usd(EXTRA_START)                                   # "+$3,000"
TOTAL_TXT = APPROX + " " + usd(TOTAL_ROUND)                          # "≈ $143,000"
FORMULA_TXT = (f"{usd(EXTRA_BY_YEAR[0])} + {usd(EXTRA_BY_YEAR[1])} + \u2026 + {usd(YEAR30)} = {usd(TOTAL)}")
# "$3,000 + $3,090 + … + $7,070 = $142,726": the year-by-year sum (the same as $3,000 x (1.03^30 - 1) / 0.03)
YEAR1_TXT = usd(EXTRA_BY_YEAR[0])                                    # "$3,000"
YEAR30_TXT = usd(YEAR30)                                             # "$7,070"
RAISE_TXT = f"{round(RAISE * 100)}% RAISES"                          # "3% RAISES"
YEARS_TXT = f"{YEARS} YEARS"                                         # "30 YEARS"
EXAMPLE_TXT = "EXAMPLE  \u00b7  BEFORE TAX  \u00b7  NOT A PROMISE"
SOURCES_TXT = "Sources: Pew Research Center (Apr 2023) \u00b7 see description"
DISCLAIMER_TXT = "For education only \u00b7 Not financial advice"

assert (GOT_MORE_TXT, DIDNT_TXT, ASKED_TXT, DONT_REM_TXT) == ("66%", "60%", "30%", "10%")
assert (GOT_ASKED_TXT, GOT_SOME_TXT, FIRST_ONLY_TXT) == ("28%", "38%", "35%")
assert SUM_TXT == "28% + 38% = 66%" and FIELD_TXT == "5,188 U.S. WORKERS \u00b7 FEB 6\u201312, 2023".replace(" \u00b7 ", "  \u00b7  ")
assert TOTAL_TXT == "\u2248 $143,000" and FORMULA_TXT == "$3,000 + $3,090 + \u2026 + $7,070 = $142,726"
assert YEAR30_TXT == "$7,070"
assert EXTRA_TXT == "+$3,000" and BRICK_USD_KEY == "1 BRICK = $100 OF EXTRA PAY"

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper() and not k.startswith("_") and not isinstance(v, list):
            print(f"{k:20s} {v}")
