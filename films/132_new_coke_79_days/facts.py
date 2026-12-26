"""132_new_coke_79_days: every figure the film may say or show (NEW topic, new research, verified 26 Dec 2026).

THE STORY: in 1985 The Coca-Cola Company replaced the 99-year-old formula of its flagship drink with a new one that
had won taste tests of nearly 200,000 consumers ("new Coke", announced April 23, 1985). Calls to the consumer hotline
went from 400 a day to 1,500 a day by June, and on July 11, 1985 the original formula came back as Coca-Cola classic:
79 days later. In the two days after that announcement the hotline took 31,600 calls. The company's own conclusion:
the taste tests did not show the bond people felt with the drink.

Every number shown or spoken is a constant here with its source (name, URL, publication date); anything computed is
asserted. The *_TXT strings are exactly what goes on screen, pinned to the constants, so a typo cannot reach the
picture. Importing this module re-runs every check (quietly; run it as a script to print the figures).

The film's world is THE BOTTLING LINE AT NIGHT, seen side-on: stainless conveyors, backlit inspection panels, rows of
plain glass bottles (no label, no logo) of dark cola glowing amber against the light.
"""
from datetime import date

# ---------------------------------------------------------------- sourced facts
# PRIMARY: The Coca-Cola Company, "New Coke: The Most Memorable Marketing Blunder Ever?" (company history page,
# undated; accessed 26 Dec 2026):
# https://www.coca-colacompany.com/about-us/history/new-coke-the-most-memorable-marketing-blunder-ever
#   "April 23, 1985" ... introduced reformulated Coca-Cola, often referred to as "new Coke", "marking the first formula
#   change in 99 years"; the formula was changed, "adopting a formula preferred in taste tests of nearly 200,000
#   consumers"; "What these tests didn't show, of course, was the bond consumers felt with their Coca-Cola";
#   "In 1985, The Coca-Cola Company's share lead over its chief competitor, in its flagship market, with its flagship
#   product, had been slowly slipping for 15 consecutive years"; "By June 1985, The Coca-Cola Company was getting 1,500
#   calls a day on its consumer hotline, compared with 400 a day before the taste change"; "In just two days after the
#   announcement of Coca-Cola classic, the Company received 31,600 telephone calls on the hotline"; "The return of
#   original formula Coca-Cola on July 11, 1985, put the cap on 79 days ..."; "Coca-Cola was obviously more than just
#   a soft drink".
KO_URL = "https://www.coca-colacompany.com/about-us/history/new-coke-the-most-memorable-marketing-blunder-ever"
ACCESSED = date(2026, 12, 26)
ANNOUNCED = date(1985, 4, 23)                 # new formula announced ("new Coke")
RETURNED = date(1985, 7, 11)                  # original formula back, as Coca-Cola classic
DAYS_GONE = 79                                # "put the cap on 79 days"
FORMULA_YEARS = 99                            # "the first formula change in 99 years"
TASTE_TESTERS = 200_000                       # "taste tests of nearly 200,000 consumers" (always shown with NEARLY)
SLIP_YEARS = 15                               # share lead "slowly slipping for 15 consecutive years" (in 1985)
SLIP_ASOF = 1985
CALLS_BEFORE = 400                            # hotline calls a day "before the taste change"
CALLS_JUNE = 1_500                            # hotline calls a day "By June 1985"
CALLS_JUNE_MONTH = date(1985, 6, 1)           # "By June 1985" (month label only)
CALLS_2DAYS = 31_600                          # hotline calls "in just two days after the announcement of Coca-Cola classic"
CALLS_2DAYS_DAYS = 2
QUOTE_BOND = "What these tests didn't show, of course, was the bond consumers felt with their Coca-Cola"
QUOTE_MORE = "more than just a soft drink"     # "Coca-Cola was obviously more than just a soft drink"

# SECOND SOURCE (cross-check): HISTORY.com Editors, "New Coke debuts in one of the biggest product flops in history",
# published Apr 22, 2024, last updated May 27, 2025:
# https://www.history.com/this-day-in-history/April-23/new-coke-debuts-one-of-the-biggest-product-flops-in-history
#   "On April 23, 1985, The Coca-Cola Company announces that it is changing the formula of its signature soft drink for
#   the first time in 99 years"; "On July 11, 1985, 79 days after the release of New Coke, Coke's original formula
#   returned to market, rebranded as Coca-Cola Classic." (Its "up to 8,000 calls a day" and "40,000 complaint letters"
#   are NOT used: the company's own hotline figures are used instead.)
HISTORY_URL = "https://www.history.com/this-day-in-history/April-23/new-coke-debuts-one-of-the-biggest-product-flops-in-history"
HISTORY_PUB = date(2024, 4, 22)
HISTORY_UPD = date(2025, 5, 27)

# ---------------------------------------------------------------- computed (asserted)
assert (RETURNED - ANNOUNCED).days == DAYS_GONE == 79            # Apr 23 -> Jul 11, 1985 = 7 + 31 + 30 + 11 days
assert ANNOUNCED.weekday() == 1 and RETURNED.weekday() == 3       # a Tuesday, a Thursday
CALLS_RATIO = CALLS_JUNE / CALLS_BEFORE
assert CALLS_RATIO == 3.75                                        # the true-scale rows: 1,500 is 3.75 x 400
CAPS_PER = 10                                                     # on screen one bottle cap = 10 calls
CAPS_BEFORE, CAPS_JUNE = CALLS_BEFORE // CAPS_PER, CALLS_JUNE // CAPS_PER
assert (CAPS_BEFORE, CAPS_JUNE) == (40, 150) and CAPS_BEFORE * CAPS_PER == CALLS_BEFORE and CAPS_JUNE * CAPS_PER == CALLS_JUNE
assert CALLS_2DAYS / CALLS_2DAYS_DAYS == 15_800                   # (not shown: 15,800 a day; kept for the record)
assert ANNOUNCED.year == RETURNED.year == SLIP_ASOF == 1985
BOTTLES = DAYS_GONE                                               # the hook: one bottle per day, 79 bottles
ROW_N = 20                                                        # four conveyor tiers: 20 + 20 + 20 + 19
assert 3 * ROW_N + (BOTTLES - 3 * ROW_N) == 79 and BOTTLES - 3 * ROW_N == 19

# ---------------------------------------------------------------- spoken forms (same constants)
assert DAYS_GONE == 79                       # line 1 "Seventy-nine days" ... "in nineteen eighty-five"
assert SLIP_YEARS == 15                      # line 2 "had slipped for fifteen years"
assert TASTE_TESTERS == 200_000              # line 3 "nearly two hundred thousand consumers"
assert ANNOUNCED == date(1985, 4, 23)        # line 5 "On April twenty-third, nineteen eighty-five"
assert (CALLS_BEFORE, CALLS_JUNE) == (400, 1500)   # line 6 "from four hundred a day to fifteen hundred a day by June"
assert RETURNED == date(1985, 7, 11)         # line 7 "On July eleventh"
assert CALLS_2DAYS == 31_600                 # line 8 "In the next two days ... thirty-one thousand six hundred calls"


# ---------------------------------------------------------------- what the film puts on screen
def dtxt(d):
    return d.strftime("%b %d, %Y").upper().replace(" 0", " ")      # "APR 23, 1985"


DAYS_TXT = f"{DAYS_GONE}"                                          # "79"
ANN_TXT = dtxt(ANNOUNCED)                                          # "APR 23, 1985"
RET_TXT = dtxt(RETURNED)                                           # "JUL 11, 1985"
RANGE_TXT = f"{ANN_TXT[:6]} \u2013 {RET_TXT}"                      # "APR 23 – JUL 11, 1985"
LATER_TXT = f"{DAYS_GONE} DAYS LATER"                              # "79 DAYS LATER"
YEARS99_TXT = f"FIRST FORMULA CHANGE IN {FORMULA_YEARS} YEARS"
TESTERS_TXT = f"{TASTE_TESTERS:,}"                                 # "200,000"
SLIP_TXT = f"{SLIP_YEARS}"                                         # "15"
BEFORE_TXT = f"{CALLS_BEFORE:,}"                                   # "400"
JUNE_TXT = f"{CALLS_JUNE:,}"                                       # "1,500"
JUNE_LBL = "BY " + CALLS_JUNE_MONTH.strftime("%B %Y").upper()      # "BY JUNE 1985"
CALLS2_TXT = f"{CALLS_2DAYS:,}"                                    # "31,600"
CAP_KEY_TXT = f"1 CAP = {CAPS_PER} CALLS"
TESTS_WHEN_TXT = f"TASTE TESTS BEFORE THE {ANN_TXT} CHANGE"                # the tests came before the switch
CALLS2_WHEN_TXT = "AFTER THE RETURN WAS ANNOUNCED, " + RETURNED.strftime("%b %Y").upper()   # "..., JUL 1985"
SOURCES_TXT = "Sources: The Coca-Cola Company history page \u00b7 HISTORY.com (2024) \u00b7 see description"
DISCLAIMER_TXT = "For education only \u00b7 Not financial advice"

assert DAYS_TXT == "79" and ANN_TXT == "APR 23, 1985" and RET_TXT == "JUL 11, 1985"
assert RANGE_TXT == "APR 23 \u2013 JUL 11, 1985" and LATER_TXT == "79 DAYS LATER"
assert YEARS99_TXT == "FIRST FORMULA CHANGE IN 99 YEARS" and TESTERS_TXT == "200,000" and SLIP_TXT == "15"
assert BEFORE_TXT == "400" and JUNE_TXT == "1,500" and JUNE_LBL == "BY JUNE 1985" and CALLS2_TXT == "31,600"
assert CAP_KEY_TXT == "1 CAP = 10 CALLS"
assert TESTS_WHEN_TXT == "TASTE TESTS BEFORE THE APR 23, 1985 CHANGE"
assert CALLS2_WHEN_TXT == "AFTER THE RETURN WAS ANNOUNCED, JUL 1985"

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper() and not k.startswith("_"):
            print(f"{k:18s} {v}")
