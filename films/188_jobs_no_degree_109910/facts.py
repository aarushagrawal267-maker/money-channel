"""188_jobs_no_degree_109910: every figure the film may say or show (NEW topic, verified 2 Jan 2027 UTC).

THE STORY: the US Bureau of Labor Statistics (Occupational Outlook Handbook, OOH) lists elevator and escalator
installers and repairers at a median annual wage of $109,910 in May 2025 ($52.84 an hour). Their typical entry-level
education is a high school diploma or equivalent, and nearly all learn the work through an apprenticeship: a career
typically begins with a 4-year apprenticeship program (technical instruction and paid on-the-job training each year);
apprentices' starting pay is usually about 50 percent of what fully trained workers make; most states require workers
to be licensed. The work is usually physically demanding, and workers may be on call 24 hours a day. It is a small
trade: about 24,700 jobs in 2025. Electricians start the same way (high school diploma, apprenticeship) and held
821,000 jobs, with a median of $63,190 (May 2025). Median = the middle worker (half earned more, half less), not a
starting salary and not a promise: the lowest 10 percent of elevator installers earned less than $59,270, the highest
10 percent more than $158,890. Lesson: pay tends to follow skills that are scarce and hard to learn, and some of them
can be learned while being paid. Not advice to skip college; not financial advice.

SOURCES (read 2 Jan 2027 UTC with WebFetch / WebSearch: bls.gov refuses plain curl)
  1. US Bureau of Labor Statistics, Occupational Outlook Handbook, "Elevator and Escalator Installers and Repairers"
     (page "Last Modified Date: October 29, 2026"; data: pay May 2025, jobs 2025, projections 2025-35):
     https://www.bls.gov/ooh/construction-and-extraction/elevator-installers-and-repairers.htm
     Quick Facts: "2025 Median Pay: $109,910 per year / $52.84 per hour"; "Typical Entry-Level Education: High school
     diploma or equivalent"; "Work Experience in a Related Occupation: None"; "On-the-job Training: Apprenticeship";
     "Number of Jobs, 2025: 24,700"; "Job Outlook, 2025-35: 6% (Faster than average)" (not used).
     Pay tab (#tab-5): "The median annual wage for elevator and escalator installers and repairers was $109,910 in May
     2025." "The lowest 10 percent earned less than $59,270, and the highest 10 percent earned more than $158,890."
     "The starting pay for apprentices is usually about 50 percent of what fully trained elevator and escalator
     installers and repairers make." "Workers may be on call 24 hours a day." Chart "Median annual wages, May 2025":
     Elevator and escalator installers and repairers $109,910; Other construction and related workers $58,450 (not
     used); Total, all occupations $50,980.
     How to Become One (#tab-4): "Elevator and escalator installers and repairers typically need a high school diploma
     or equivalent." "Nearly all learn how to do the work through an apprenticeship." "A career in elevator or escalator
     installation and repair typically begins with a 4-year apprenticeship program sponsored by a union, industry
     association, or employer." "For each year of a typical program, apprentices must complete a predetermined number
     of hours of technical instruction and paid on-the-job training." "Most states require workers to be licensed."
     Work Environment (#tab-3): "Elevator and escalator installers and repairers held about 24,700 jobs in 2025."
     "Elevator and escalator installation and repair work is usually physically demanding." "They also may work at
     heights in elevator shafts". "They may be on call 24 hours a day." Injuries: falls, burns from electrical shocks,
     muscle strains (not quantified; not used as a figure).
  2. US Bureau of Labor Statistics, Occupational Outlook Handbook, "Electricians" (page "Last Modified Date: November
     30, 2026"): https://www.bls.gov/ooh/construction-and-extraction/electricians.htm
     Quick Facts: "2025 Median Pay: $63,190 per year / $30.38 per hour"; "Typical Entry-Level Education: High school
     diploma or equivalent"; "On-the-job Training: Apprenticeship"; "Number of Jobs, 2025: 821,000".
     Pay tab: "The median annual wage for electricians was $63,190 in May 2025." How to Become One: "Most electricians
     learn their trade in a 4- or 5-year apprenticeship program." "Most states require electricians to pass a test and
     be licensed." (OEWS counts 757,220 wage-and-salary electricians; the OOH's 821,000 jobs include self-employed.
     The film uses the OOH figure, labelled "JOBS, 2025".)
  3. Cross-checks: O*NET OnLine, National Wages, "Source: Bureau of Labor Statistics 2025 wage data":
     47-4021.00 https://www.onetonline.org/link/localwages/47-4021.00 : annual 10% $59,270, 25% $79,290, median
     $109,910, 75% $135,720, 90% $158,890; hourly median $52.84.
     47-2111.00 https://www.onetonline.org/link/localwages/47-2111.00 : annual median $63,190; hourly $30.38.
     BLS, "Occupational Employment and Wages - May 2025" (news release, May 15, 2026),
     https://www.bls.gov/news.release/archives/ocwage_05152026.htm : Table 1, All occupations: median hourly wage
     $24.51 (x 2,080 h = $50,981: the OOH chart's $50,980, asserted below).

  Leads checked:
   - $109,910 median, $52.84/hour, 2025: CONFIRMED (1, 3), "in May 2025". On screen: "MAY 2025".
   - High school diploma, apprenticeship, 24,700 jobs: CONFIRMED (1). "About 24,700" is BLS's own wording.
   - "4-year paid apprenticeship; start at about half pay": CONFIRMED in BLS's words: "typically begins with a 4-year
     apprenticeship" (said as "typically begins"), "paid on-the-job training", "usually about 50 percent of what fully
     trained ... make" (said as "usually ... about half a trained worker's pay").
   - "Most states require a licence": CONFIRMED ("Most states require workers to be licensed").
   - 10% / 90%: CONFIRMED (1, 3): under $59,270 / over $158,890 (shown, not spoken).
   - 6% growth 2025-35: confirmed, NOT USED (not needed).
   - "Why so high: scarce skills": the OOH does not give reasons for the pay; the film says only "a small trade" (24,700
     jobs, vs electricians' 821,000) and states the lesson as a tendency ("pay tends to follow ..."), not as BLS's claim.
   - Added (the brief allows one or two more no-degree jobs from the OOH): electricians, 2025 median $63,190, 821,000
     jobs, high school diploma + apprenticeship (2, 3). The all-occupations median $50,980 (1, 3) was confirmed but is
     NOT shown (the chart stays two cars). Not used: the $774-a-week degree figure of Short 149.
"""

# ------------------------------------------------------------------ sources
OOH_ELEV_NAME = ("US Bureau of Labor Statistics, Occupational Outlook Handbook, "
                 "'Elevator and Escalator Installers and Repairers'")
OOH_ELEV_URL = "https://www.bls.gov/ooh/construction-and-extraction/elevator-installers-and-repairers.htm"
OOH_ELEV_PUB = "last modified October 29, 2026"
OOH_ELEC_NAME = "US Bureau of Labor Statistics, Occupational Outlook Handbook, 'Electricians'"
OOH_ELEC_URL = "https://www.bls.gov/ooh/construction-and-extraction/electricians.htm"
OOH_ELEC_PUB = "last modified November 30, 2026"
OEWS_NAME = "US Bureau of Labor Statistics, 'Occupational Employment and Wages - May 2025' (news release)"
OEWS_URL = "https://www.bls.gov/news.release/archives/ocwage_05152026.htm"
OEWS_PUB = "May 15, 2026"
ONET_ELEV_URL = "https://www.onetonline.org/link/localwages/47-4021.00"
ONET_ELEC_URL = "https://www.onetonline.org/link/localwages/47-2111.00"

# ------------------------------------------------------------------ figures
PAY_DATE = "May 2025"                 # OEWS reference month of every wage below (1, 2)
JOBS_YEAR = 2025                      # "Number of Jobs, 2025" (1, 2)
ELEV_MEDIAN = 109_910                 # $ a year, median, May 2025 (1, 3)
ELEV_HOURLY = 52.84                   # $ an hour, median (1, 3)
ELEV_P10 = 59_270                     # lowest 10 percent earned less than this (1, 3)
ELEV_P90 = 158_890                    # highest 10 percent earned more than this (1, 3)
ELEV_JOBS = 24_700                    # "held about 24,700 jobs in 2025" (1)
APPR_YEARS = 4                        # "typically begins with a 4-year apprenticeship program" (1)
APPR_START_PCT = 50                   # "usually about 50 percent of what fully trained ... make" (1)
ELEC_MEDIAN = 63_190                  # $ a year, median, May 2025 (2, 3)
ELEC_HOURLY = 30.38                   # (2, 3)
ELEC_JOBS = 821_000                   # "Number of Jobs, 2025: 821,000" (2)
ALL_MEDIAN = 50_980                   # Total, all occupations, median annual wage, May 2025 (1) (NOT SHOWN)
ALL_HOURLY = 24.51                    # All occupations, median hourly wage, May 2025 (3: OEWS Table 1)
HOURS = 2_080                         # BLS annualises hourly wages at 2,080 hours a year

# BLS's annual figures are its hourly medians x 2,080, rounded to $10: the three sources agree
assert round(ELEV_HOURLY * HOURS, -1) == ELEV_MEDIAN          # 109,907.2 -> 109,910
assert round(ELEC_HOURLY * HOURS, -1) == ELEC_MEDIAN          # 63,190.4 -> 63,190
assert round(ALL_HOURLY * HOURS, -1) == ALL_MEDIAN            # 50,980.8 -> 50,980
assert ELEV_P10 < ELEV_MEDIAN < ELEV_P90

# ------------------------------------------------------------------ TRUE SCALE: one floor of the hoistway = $10,000 a year
FLOOR = 10_000                        # $ a year per floor
def floors(v):                        # height of a figure in floors
    return v / FLOOR


FL_ELEV = floors(ELEV_MEDIAN)          # 10.991 floors: the elevator installers' car roof
FL_ELEC = floors(ELEC_MEDIAN)          # 6.319 floors: the electricians' car roof
FL_ALL = floors(ALL_MEDIAN)            # 5.098 floors: the all-jobs line
FL_P10, FL_P90 = floors(ELEV_P10), floors(ELEV_P90)              # 5.927 .. 15.889 floors: the 10-90 range
assert (round(FL_ELEV, 3), round(FL_ELEC, 3), round(FL_ALL, 3)) == (10.991, 6.319, 5.098)
assert (round(FL_P10, 3), round(FL_P90, 3)) == (5.927, 15.889)
assert FL_ALL < FL_ELEC < FL_ELEV < FL_P90
# the jobs bars (line 9-10) share one scale: the elevator installers' bar is 3.0% of the electricians'
JOBS_SHARE = ELEV_JOBS / ELEC_JOBS
assert round(JOBS_SHARE * 100, 1) == 3.0
assert round(ELEC_JOBS / ELEV_JOBS, 1) == 33.2                 # (not said; the bars show it)
PAY_GAP = ELEV_MEDIAN - ELEC_MEDIAN                             # not said; the cars show it
assert PAY_GAP == 46_720


# ------------------------------------------------------------------ on-screen strings
DOT = " \u00b7 "
APOS = "\u2019"


def usd(v):
    return f"${v:,.0f}"


def qmarks(s):
    """The land rule: until the figure is spoken its digits show as question marks ($109,910 -> $???,???)."""
    return "".join("?" if ch.isdigit() else ch for ch in s)


# A: the hook (frame 0; lines 1, 2)
A_Q1 = "JOBS WITHOUT"
A_Q2 = "A DEGREE?"
A_BIG = usd(ELEV_MEDIAN)                                              # $109,910
A_BIG_Q = qmarks(A_BIG)                                               # $???,???
A_JOB = "ELEVATOR INSTALLERS"
A_SUB = "US MEDIAN PAY" + DOT + PAY_DATE.upper()                      # US MEDIAN PAY · MAY 2025
A_CAR = ["ELEVATOR AND ESCALATOR", "INSTALLERS AND REPAIRERS"]        # BLS's name, engraved on the car
A_SRC = ["US BUREAU OF LABOR STATISTICS", "OCCUPATIONAL OUTLOOK HANDBOOK", "UPDATED OCT 29, 2026"]   # (not shown)
assert (A_BIG, A_BIG_Q) == ("$109,910", "$???,???")

# B: the way in (line 3)
B_HEAD = "TYPICAL ENTRY-LEVEL EDUCATION"
B_DIP = "DIPLOMA"                                                     # on the drawn scroll (no school, no seal)
OOH_DATE = "BLS OOH" + DOT + "OCT 2026"                              # the Handbook page's date (1)
B_NOTE = ["OR EQUIVALENT", OOH_DATE]

# C: the median, to scale (line 4): the 10-90 range painted up the pillar between the lanes
C_KEY = ["TO SCALE", "1 FLOOR = $10,000 A YEAR"]
C_TOP = ["TOP 10%", "OVER " + usd(ELEV_P90)]
C_MID = ["MEDIAN"]
C_BOT = ["BOTTOM 10%", "UNDER " + usd(ELEV_P10)]
C_UP = "HALF EARNED MORE"
C_DN = "HALF EARNED LESS"
C_NOTE = ["ELEVATOR INSTALLERS" + DOT + PAY_DATE.upper(), "BLS"]                     # (not shown)
assert C_TOP[1] == "OVER $158,890" and C_BOT[1] == "UNDER $59,270"

# D: the apprenticeship (lines 5, 6, 7)
D_HEAD = "APPRENTICESHIP"
D_YEARS = [f"YEAR {k}" for k in range(1, APPR_YEARS + 1)]
D_SUB = ["CLASSES + PAID ON-THE-JOB", "TRAINING, EVERY YEAR"]
D_PAY_HEAD = "STARTING PAY"
D_ROWS = [("APPRENTICE", "ABOUT " + str(APPR_START_PCT) + "%", APPR_START_PCT / 100),
          ("FULLY TRAINED", "100%", 1.0)]
D_LIC = ["LICENSE", "REQUIRED IN MOST STATES"]
D_NOTE = [OOH_DATE]
assert len(D_YEARS) == 4 and D_ROWS[0][1] == "ABOUT 50%"

# E: the catch (line 8)
E_HEAD = ["PHYSICALLY", "DEMANDING"]
E_HEIGHT = "AT HEIGHTS, IN CRAMPED SPACES"                    # BLS: "at heights in elevator shafts", "cramped areas"
E_CALL = ["ON CALL:", "24 HOURS A DAY"]
E_NOTE = [OOH_DATE]

# F: a small trade (lines 9, 10): jobs, one scale
F_HEAD = "JOBS" + DOT + str(JOBS_YEAR)
F_ELEV = "ELEVATOR INSTALLERS"
F_ELEV_V = f"{ELEV_JOBS:,}"                                           # 24,700
F_ELEC = "ELECTRICIANS"
F_ELEC_V = f"{ELEC_JOBS:,}"                                           # 821,000
F_ELEC_V_Q = qmarks(F_ELEC_V)
F_PATH = "SAME WAY IN: DIPLOMA + APPRENTICESHIP"
F_NOTE = ["BLS" + DOT + "JOBS IN " + str(JOBS_YEAR), "ONE SCALE"]
assert (F_ELEV_V, F_ELEC_V, F_ELEC_V_Q) == ("24,700", "821,000", "???,???")

# G: the chart, to scale (line 10): the two cars ride to their medians; the all-jobs line
G_ELEC = "ELECTRICIANS"
G_ELEC_V = usd(ELEC_MEDIAN)                                           # $63,190
G_ELEC_V_Q = qmarks(G_ELEC_V)
G_SUB = "MEDIAN" + DOT + PAY_DATE.upper()
G_ALL = ["ALL US JOBS", usd(ALL_MEDIAN)]                              # (not shown: the chart is two cars)
G_TICKS = [(5, "$50K"), (10, "$100K")]
assert G_ELEC_V == "$63,190" and G_ALL[1] == "$50,980"

# H: the lesson (lines 11, 12)
H_1 = ["SCARCE SKILLS,", "YEARS TO LEARN"]
H_2 = "SOME: PAID TO LEARN"

# fixed lines (all film long)
SOURCES_TXT = "SOURCES: US BLS OCCUPATIONAL OUTLOOK HANDBOOK" + DOT + "SEE DESCRIPTION"
DISCLAIMER_TXT = "US DATA, MAY 2025" + DOT + "EDUCATIONAL ONLY" + DOT + "NOT FINANCIAL ADVICE"

if __name__ == "__main__":
    print("facts OK:", A_BIG, C_TOP, C_BOT, F_ELEV_V, F_ELEC_V, G_ELEC_V, G_ALL, round(FL_ELEV, 3), round(FL_ELEC, 3),
          round(FL_ALL, 3), f"{JOBS_SHARE:.3%}")
