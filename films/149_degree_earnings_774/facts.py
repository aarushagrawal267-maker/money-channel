"""149_degree_earnings_774: every figure the film may say or show (NEW topic, new research, verified 26 Dec 2026).

THE STORY: In 2025 (annual averages), US full-time wage and salary workers aged 25 and over with a bachelor's degree or
higher had median usual weekly earnings of $1,740; high-school graduates with no college had $966. The gap is $774 a
week, about $40,000 a year ($774 x 52 = $40,248). The catch: a median is the middle earner. In the same table, the top
quarter of high-school graduates earn more than $1,374 a week, while the bottom quarter of bachelor's-or-higher workers
earn less than $1,166, so the best-paid quarter of high-school grads out-earn the lowest-paid quarter of college grads.
What a degree pays back depends on the major, the school and the debt (Georgetown CEW, from College Scorecard data).
Lesson (the film's advice, not a sourced figure): before you borrow, look up earnings for that field at that school
(the US Department of Education's College Scorecard has earnings by field of study for each school).

SOURCES (opened 26 Dec 2026; bls.gov answers 403 to curl from this machine, so the release was read with the web
fetch tool, three times, the table rows copied verbatim):
  1. US Bureau of Labor Statistics, "Usual Weekly Earnings of Wage and Salary Workers" news release USDL-26-0119 (2025
     annual averages; no fourth-quarter 2025 estimates, October 2025 was not collected), for release 10:00 a.m. (ET)
     Wednesday, January 28, 2026:
     https://www.bls.gov/news.release/archives/wkyeng_01282026.htm
     - Text: "By educational attainment, full-time workers age 25 and over without a high school diploma had median
       weekly earnings of $770, high school graduates (no college) had earnings of $966, and those holding a
       bachelor's degree and higher had earnings of $1,740."
     - Table 9, "Quartiles and selected deciles of usual weekly earnings of full-time wage and salary workers by
       selected characteristics, 2025 annual averages", Total, 25 years and over (number of workers in thousands,
       first decile, first quartile, median, third quartile, ninth decile; upper limits, dollars a week):
         Less than a high school diploma      6,012   493   613   770  1,002  1,381
         High school graduates, no college   26,126   586   729   966  1,374  1,910
         Some college or associate degree    26,223   632   806 1,097  1,568  2,227
         Bachelor's degree and higher        52,484   835 1,166 1,740  2,586  3,848
         Bachelor's degree only              31,797   782 1,083 1,578  2,380  3,455
         Advanced degree                     20,687   944 1,353 1,918  2,911  4,317
       Footnotes: high school "includes persons with a high school diploma or equivalent"; bachelor's and higher
       "includes persons with bachelor's, master's, professional, and doctoral degrees".
     - Note (Table 7): "Annual estimates for 2025 are 11-month averages that exclude October. (Data for October 2025
       were not collected due to the federal government shutdown.) As a result, 2025 annual estimates are not
       strictly comparable with annual averages for other years."
  2. Georgetown University Center on Education and the Workforce, "Buyer Beware: First-Year Earnings and Debt for
     37,000 College Majors at 4,400 Institutions" (13 Oct 2020; page updated 19 Aug 2024), an analysis of US Department
     of Education College Scorecard data: https://cew.georgetown.edu/cew-reports/collegemajorroi/
     - "first-year earnings for the same degree in the same major can vary by $80,000 at different colleges and
       universities"; "workers with less education can often make more than workers with more education"; "higher
       levels of education do not always result in higher student loan payments". (Qualitative support for lines 9-10;
       the $80,000 is NOT shown or spoken.)
  3. US Department of Education, College Scorecard, https://collegescorecard.ed.gov/ (field-of-study data: earnings
     at the credential level and 4-digit CIP code for each institution; technical documentation dated Sep 2025).
     collegescorecard.ed.gov and ed.gov answer 403 to this machine; confirmed through web search results quoting the
     Scorecard's data page and documentation, the Scorecard team's release notes (RTICWDT/college-scorecard v2.8.0,
     14 Mar 2022: "Field of Study data files", 1-year and 3-year median earnings) and source 2 (built on Scorecard
     data by major and institution). Used for line 12 (no figure).
  Leads checked: $1,740 (bachelor's or higher) vs $966 (high school, no college), 2025 annual averages, full-time
  workers 25+ (BLS, 28 Jan 2026): CONFIRMED in the text and Table 9. $774 x 52 = $40,248: computed and asserted here
  (spoken "about forty thousand dollars"). Added from the same release: the quartiles $1,374 (high school, Q3) and
  $1,166 (bachelor's and higher, Q1). Note for wording: $1,740 is "bachelor's degree AND HIGHER" (bachelor's only:
  $1,578); the film says "college grads" and shows BACHELOR'S DEGREE OR HIGHER.

Every number shown or spoken is a constant here with its source; anything computed is asserted. The *_TXT strings are
exactly what goes on screen. Importing this module re-runs every check (run it as a script to print the figures).
Currency: US dollars.

The film's world is THE CARD CATALOGUE AFTER HOURS (make_board.py, scene.py): a dark walnut reading-room table under a
green banker's lamp, seen from above, with catalogue drawers pulled out and laid on it, cream catalogue cards typed on
a typewriter, violet date-due stamps, brass label frames and a red pencil. TRUE SCALE: one catalogue card per dollar of
weekly pay: a drawer of 966 cards beside a drawer of 1,740; the 774 extra cards are the gap.
"""
from datetime import date

ACCESSED = date(2026, 12, 26)
MID = "\u00b7"

# ------------------------------------------------------------------ source dates
BLS_RELEASE = date(2026, 1, 28)             # BLS Usual Weekly Earnings news release USDL-26-0119 (2025 annual averages)
BLS_URL = "https://www.bls.gov/news.release/archives/wkyeng_01282026.htm"
CEW_REPORT = date(2020, 10, 13)             # Georgetown CEW, "Buyer Beware" (page updated 19 Aug 2024)
CEW_URL = "https://cew.georgetown.edu/cew-reports/collegemajorroi/"
SCORECARD_URL = "https://collegescorecard.ed.gov/"
DATA_YEAR = 2025                            # 2025 annual averages (11-month averages, October 2025 not collected)

# ------------------------------------------------------------------ medians, full-time wage & salary workers 25+, 2025 (BLS Table 9 + text)
MEDIAN_HS = 966                             # high school graduates, no college: $966 a week
MEDIAN_BA = 1_740                           # bachelor's degree and higher: $1,740 a week
MEDIAN_BA_ONLY = 1_578                      # bachelor's degree only (description only)
MEDIAN_ADV = 1_918                          # advanced degree (description only)
MEDIAN_NO_HS = 770                          # less than a high school diploma (not used)
MEDIAN_SOME = 1_097                         # some college or associate degree (not used)
MEDIAN_ALL25 = 1_268                        # total, 25 years and over (not used)
assert MEDIAN_NO_HS < MEDIAN_HS < MEDIAN_SOME < MEDIAN_BA_ONLY < MEDIAN_BA < MEDIAN_ADV
assert MEDIAN_BA_ONLY < MEDIAN_BA < MEDIAN_ADV          # "and higher" sits between bachelor's only and advanced

GAP = MEDIAN_BA - MEDIAN_HS                 # $774 a week (the hook)
assert GAP == 774
WEEKS = 52
GAP_YEAR = GAP * WEEKS                      # $40,248 a year (spoken "about forty thousand dollars")
assert GAP_YEAR == 40_248
assert abs(GAP_YEAR - 40_000) / 40_000 < 0.01          # "about $40,000" is within 1%
RATIO = MEDIAN_BA / MEDIAN_HS               # 1.80x (description only)
assert round(RATIO, 2) == 1.80

# ------------------------------------------------------------------ quartiles (BLS Table 9, 2025 annual averages)
HS_Q1, HS_Q3 = 729, 1_374                   # high school, no college: first and third quartile (upper limits)
BA_Q1, BA_Q3 = 1_166, 2_586                 # bachelor's degree and higher: first and third quartile
assert HS_Q1 < MEDIAN_HS < HS_Q3 and BA_Q1 < MEDIAN_BA < BA_Q3
assert HS_Q3 > BA_Q1                        # the top quarter of HS grads (> $1,374) out-earn the bottom quarter of
                                            # bachelor's-or-higher workers (< $1,166)
QGAP = HS_Q3 - BA_Q1                        # $208 apart (not shown)
assert QGAP == 208
WORKERS_HS_K, WORKERS_BA_K = 26_126, 52_484  # thousands (description only)

# ------------------------------------------------------------------ on-screen text
GAP_TXT = f"${GAP}"                         # "$774"
HS_TXT = f"${MEDIAN_HS}"                    # "$966"
BA_TXT = f"${MEDIAN_BA:,}"                  # "$1,740"
YEAR_TXT = f"${GAP_YEAR:,}"                 # "$40,248"
YEAR_ABOUT_TXT = "$40,000"                  # captions ("about $40,000")
HS_Q3_TXT = f"${HS_Q3:,}"                   # "$1,374"
BA_Q1_TXT = f"${BA_Q1:,}"                   # "$1,166"
assert (GAP_TXT, HS_TXT, BA_TXT, YEAR_TXT, HS_Q3_TXT, BA_Q1_TXT) == \
    ("$774", "$966", "$1,740", "$40,248", "$1,374", "$1,166")
YEAR_LABEL_TXT = "2025"                     # the data year label on screen
assert YEAR_LABEL_TXT == str(DATA_YEAR)
AGE_MIN = 25                                # "full-time workers age 25 and over" (BLS text and Table 9)
WORKERS_TXT = "MEDIAN " + MID + f" FULL-TIME WORKERS {AGE_MIN}+"
WEEK_YEAR_TXT = "A WEEK " + MID + " " + YEAR_LABEL_TXT
YEAR_BLS_TXT = YEAR_LABEL_TXT + " " + MID + " BLS"
assert (WORKERS_TXT, WEEK_YEAR_TXT, YEAR_BLS_TXT) == ("MEDIAN \u00b7 FULL-TIME WORKERS 25+", "A WEEK \u00b7 2025",
                                                      "2025 \u00b7 BLS")
SOURCE_TAG_TXT = "BLS " + MID + " JAN 28, 2026"
assert SOURCE_TAG_TXT.endswith(f"{BLS_RELEASE.year}") and BLS_RELEASE.day == 28 and BLS_RELEASE.month == 1

# the TRUE-SCALE drawers: one catalogue card per dollar of median weekly pay
CARDS_HS, CARDS_BA = MEDIAN_HS, MEDIAN_BA
CARDS_GAP = CARDS_BA - CARDS_HS
assert CARDS_GAP == GAP == 774
GUIDE_EVERY = 100                           # a tabbed guide card every 100 cards ($100 a week)
assert CARDS_BA // GUIDE_EVERY == 17 and CARDS_HS // GUIDE_EVERY == 9

# ------------------------------------------------------------------ fixed lines
SOURCES_TXT = "Sources: US Bureau of Labor Statistics (Jan 28, 2026) " + MID + " see description"
DISCLAIMER_TXT = "Education only " + MID + " not financial advice"

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper():
            print(f"{k:22s} {v}")
