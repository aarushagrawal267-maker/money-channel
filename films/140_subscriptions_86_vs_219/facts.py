"""140_subscriptions_86_vs_219: every figure the film may say or show (NEW topic, new research, verified 26 Dec 2026).

THE STORY: in a survey run from 22 April to 2 May 2022, the market-research firm C+R Research gave 1,000 consumers ten
seconds to estimate what they spend on subscriptions each month. The average first guess was $86. A while later the same
people broke their payments down service by service (streaming, apparel, cosmetics, food and other categories): the
average itemised total was $219, "a whopping $133 higher than their original estimate". 72% said they set all their
monthly subscription payments to auto-pay; 42% admitted they had stopped using a subscription but forgot they were still
paying for it. $133 a month is $1,596 (about $1,600) a year. Lesson (the film's advice, not a sourced fact): once a year,
pull up three months of statements, circle every charge that repeats, and cancel what you did not use last month.

PRIMARY SOURCE (opened 26 Dec 2026 with curl, HTTP 200, text read from the HTML):
  1. C+R Research, "Subscription Service Statistics and Costs" (blog report; page metadata article:published_time
     2022-05-18, shown "Last Updated: July 26, 2024"):
     https://www.crresearch.com/blog/subscription-service-statistics
     - "Respondents were given 10 seconds to complete this question."
     - "On average, $86 per month was the initial amount consumers estimated they spent on subscription services."
     - "the average monthly spend for consumers was more than 2.5 times the amount they thought at $219 - a whopping
       $133 higher than their original estimate."
     - "these same consumers were asked to individually break down their monthly payments for each subscription service
       across various categories such as streaming, apparel, cosmetics, food, and other categories."
     - "a significant minority (42%) admit that they've stopped using a subscription service(s) but forgot they were
       still paying for the service"
     - "the majority (72%) said they set all their monthly subscription payments to auto-pay."
     - Methodology: "From April 22 to May 2, 2022, we surveyed 1,000 self-reporting consumers across the country".
CONFIRMING (opened 26 Dec 2026, HTTP 200):
  2. CNBC (Sarah O'Brien), "Consumers Spend an Average $133 More Each Month on Subscriptions Than They Realize, Study
     Shows", 2 Jun 2022 (syndicated by NBC4 Washington, datePublished 2022-06-02): guess "averaged $86, according to a
     survey commissioned by market research firm C+R Research. Yet when asked about subscriptions in specific
     categories, the actual amount was $219 on average - $133 more than estimated"; "The survey for the study was
     conducted in late April and early May among 1,000 consumers.":
     https://www.nbcwashington.com/news/business/money-report/consumers-spend-an-average-133-more-each-month-on-subscriptions-than-they-realize-study-shows/3067565/
  The lead's Business Insider India page (Jun 2022) could not be opened from this machine (host unreachable); its two
  figures (72% on autopay, 10 seconds) are confirmed above on C+R's own page, which is cited instead.

Every number shown or spoken is a constant here with its source; anything computed is asserted. The *_TXT strings are
exactly what goes on screen, pinned to the constants. Importing this module re-runs every check (quietly; run it as a
script to print the figures). Currency: US dollars, nominal, 2022 survey answers (averages, not one person's bill).

The film's world is THE NIGHT BILLING RUN: a 1970s data-centre print room after midnight; two line printers feed
green-bar fanfold paper down a dark machine-room wall, and every cluster is printed on that paper. TRUE SCALE: the
printer types one $ for every dollar: 86 black $ for the guess, 133 more in red for what the guess missed (219 in all);
the ten seconds tick in real time; percentages as 100 printed cells.
"""
from datetime import date

ACCESSED = date(2026, 12, 26)

# ------------------------------------------------------------------ the survey (C+R Research, published 18 May 2022)
SOURCE = "C+R Research"
PUBLISHED = date(2022, 5, 18)            # article:published_time 2022-05-18 (page "Last Updated: July 26, 2024")
SURVEY_FROM = date(2022, 4, 22)          # "From April 22 to May 2, 2022"
SURVEY_TO = date(2022, 5, 2)
YEAR = 2022
RESPONDENTS = 1_000                      # "we surveyed 1,000 self-reporting consumers across the country"
GUESS_SECONDS = 10                       # "Respondents were given 10 seconds to complete this question."
GUESS = 86                               # USD a month, average first estimate ("$86 per month")
REAL = 219                               # USD a month, average itemised total ("$219")
GAP = 133                                # USD a month ("a whopping $133 higher than their original estimate")
AUTOPAY_ALL_PCT = 72                     # % who "set all their monthly subscription payments to auto-pay"
FORGOT_PCT = 42                          # % who "stopped using a subscription service(s) but forgot they were still paying"
CATEGORIES = ("STREAMING", "CLOTHES", "COSMETICS", "FOOD", "OTHER")   # "streaming, apparel, cosmetics, food, and other"

# CNBC, 2 Jun 2022: the same three figures and the same sample (confirmation only)
CNBC_DATE = date(2022, 6, 2)
CNBC_FIGURES = (86, 219, 133, 1_000)

# ------------------------------------------------------------------ checks and computed figures
assert SURVEY_FROM < SURVEY_TO < PUBLISHED < CNBC_DATE
assert SURVEY_FROM.year == SURVEY_TO.year == YEAR
assert REAL - GUESS == GAP                                   # 219 - 86 = 133 (the source's own gap)
assert CNBC_FIGURES == (GUESS, REAL, GAP, RESPONDENTS)
RATIO = REAL / GUESS                                         # "more than 2.5 times" (not shown; checked)
assert 2.5 < RATIO < 2.6
MONTHS_A_YEAR = 12
GAP_YEAR = GAP * MONTHS_A_YEAR                               # $1,596 a year
assert GAP_YEAR == 1_596
GAP_YEAR_SAID = 1_600                                        # said "about sixteen hundred dollars a year"
assert abs(GAP_YEAR - GAP_YEAR_SAID) / GAP_YEAR < 0.01 and round(GAP_YEAR, -2) == GAP_YEAR_SAID
assert 0 < FORGOT_PCT < AUTOPAY_ALL_PCT < 100                # two separate answers, never drawn as one inside the other

# ------------------------------------------------------------------ the film's own units (drawn, not sourced)
DOLLAR_PER_MARK = 1                                          # one printed $ = $1 of the monthly average
MARKS_PER_ROW = 20                                           # the $ block prints 20 marks a row
GUESS_MARKS = GUESS // DOLLAR_PER_MARK                       # 86 black marks
GAP_MARKS = GAP // DOLLAR_PER_MARK                           # 133 red marks
assert GUESS_MARKS + GAP_MARKS == REAL                       # 219 marks in all
GRID = 100                                                   # 100 printed cells = 100 % of those asked
TIMER_CELLS = GUESS_SECONDS                                  # one cell a second, ticked in real time

# ------------------------------------------------------------------ the lesson (the film's advice, not a sourced fact)
LESSON_EVERY = "YEARLY CHECK"
LESSON_MONTHS = 3                                            # "pull up three months of statements"
LESSON_ROWS = 8                                              # charge rows drawn on each mini statement (grey, no amounts)
LESSON_REPEATS = (1, 3, 6)                                   # the rows that repeat in all three months (circled)
LESSON_UNUSED = 3                                            # the circled row struck out (not used last month)
assert LESSON_UNUSED in LESSON_REPEATS and max(LESSON_REPEATS) < LESSON_ROWS

# ------------------------------------------------------------------ what goes on screen
DASH = "\u2013"
TIMES = "\u00d7"
APPROX = "\u2248"
GUESS_TXT = f"${GUESS}"                                      # "$86"
REAL_TXT = f"${REAL}"                                        # "$219"
GAP_TXT = f"+${GAP}"                                         # "+$133"
GAP_PLAIN_TXT = f"${GAP}"                                    # "$133"
YEAR_MATH_TXT = f"${GAP} {TIMES} {MONTHS_A_YEAR} = ${GAP_YEAR:,}"           # "$133 × 12 = $1,596"
YEAR_TXT = f"{APPROX}${GAP_YEAR_SAID:,}"                     # "≈$1,600"
RESP_TXT = f"{RESPONDENTS:,}"                                # "1,000"
SECONDS_TXT = f"{GUESS_SECONDS}"                             # "10"
AUTOPAY_TXT = f"{AUTOPAY_ALL_PCT}%"                          # "72%"
FORGOT_TXT = f"{FORGOT_PCT}%"                                # "42%"
SURVEY_TXT = f"APR 22 {DASH} MAY 2, {YEAR}"                  # "APR 22 – MAY 2, 2022"
YEAR_LABEL = f"{YEAR}"                                       # "2022"
SRC_TXT = f"C+R RESEARCH, {YEAR}"                            # "C+R RESEARCH, 2022"
SRC_LONG_TXT = f"C+R RESEARCH SURVEY  \u00b7  {RESP_TXT} CONSUMERS  \u00b7  {SURVEY_TXT}"
MARK_KEY_TXT = f"1 $ = ${DOLLAR_PER_MARK}"                   # "1 $ = $1"
GRID_KEY_TXT = "1 CELL = 1% OF THOSE ASKED"
LESSON_MONTHS_TXT = f"{LESSON_MONTHS} MONTHS OF STATEMENTS"  # "3 MONTHS OF STATEMENTS"
SOURCES_TXT = f"Sources: C+R Research survey ({YEAR}), CNBC ({YEAR}) \u00b7 see description"
DISCLAIMER_TXT = "For education only \u00b7 Not financial advice"

assert (GUESS_TXT, REAL_TXT, GAP_TXT, GAP_PLAIN_TXT) == ("$86", "$219", "+$133", "$133")
assert YEAR_MATH_TXT == "$133 \u00d7 12 = $1,596" and YEAR_TXT == "\u2248$1,600"
assert int(YEAR_MATH_TXT.split("= $")[1].replace(",", "")) == GAP * MONTHS_A_YEAR
assert (RESP_TXT, SECONDS_TXT, AUTOPAY_TXT, FORGOT_TXT) == ("1,000", "10", "72%", "42%")
assert SURVEY_TXT == "APR 22 \u2013 MAY 2, 2022"
assert SURVEY_TXT.startswith(SURVEY_FROM.strftime("%b").upper() + f" {SURVEY_FROM.day}")
assert SURVEY_TXT.endswith(SURVEY_TO.strftime("%b").upper() + f" {SURVEY_TO.day}, {SURVEY_TO.year}")
assert date(2027, 1, 6).weekday() == 2                       # airs Wednesday 6 Jan 2027

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper():
            print(f"{k:18s} {v}")
