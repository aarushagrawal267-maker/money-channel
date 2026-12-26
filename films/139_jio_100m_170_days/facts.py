"""139_jio_100m_170_days: every figure the film may say or show (NEW topic, new research, verified 26 Dec 2026).

THE STORY: Reliance Jio Infocomm ("Jio", a subsidiary of Reliance Industries, RIL) started its 4G services across
India on 5 September 2016 under the "Jio Welcome Offer": unlimited data, national voice, video and messaging and the
Jio apps, free of cost up to 31 December 2016. On 1 December 2016 the "Jio Happy New Year Offer" kept data, voice,
video and apps free till 31 March 2017. On 21 February 2017 RIL said Jio had crossed 100 million customers in 170 days,
about seven new members a second, and announced "Jio Prime": a one-time Rs 99 enrolment fee, then an introductory
Rs 303 a month, with tariff plans applicable from 1 April 2017. The twist: free was the price Reliance paid to buy a
market almost overnight (Fortune, 28 Feb 2017: Jio "added 100 million subscribers in its first 170 days of
availability by giving away free wireless service"). Lesson: when something is free, ask who is paying for it and how
they plan to earn it back.

PRIMARY SOURCES (all opened 26 Dec 2026 with curl, HTTP 200, text read with pdftotext):
  1. RIL media release "Jio family 100 million strong in 170 days / announces launch of 'Jio Prime Membership'",
     Mumbai, 21 Feb 2017: "the Jio family of subscribers is a 100 million strong! Jio's offering saw record additions
     of 7 new members per second, every single day for the last 170 days"; "Jio announced that its tariff plans will
     become applicable from 1 April 2017"; Prime: "for a nominal, one-time enrolment fee of just Rs. 99/- and a
     rock-bottom introductory price of only Rs. 303/- per month"; enrolment window 1-31 March 2017:
     https://www.ril.com/sites/default/files/2023-01/Media-Release-JIO-21022017.pdf
  2. Mukesh D. Ambani, chairman's "Jio 100 million" speech, RIL, 21 Feb 2017: "Jio launched its services on Sept 5th of
     last year. Today... just 170 days later... Jio has crossed the 100 MILLION CUSTOMER mark"; "For 170 days... Jio has
     added... on average... nearly 7 customers on its network every single second"; "Happy New Year Offer is
     approaching its end on 31st March of this year. Starting 1st April, Jio will start offering its tariff plans.";
     Prime "for a nominal, one-time fee of only Rs. 99"; "only Rs 303/- PER MONTH":
     https://www.ril.com/sites/default/files/2023-01/RIL%20Sh%20Mukesh%20D%20Ambani%20Speech%20-%2021%20Feb%202017.pdf
  3. RIL media release "Launch of Digital Services by Reliance Jio Infocomm Limited", Mumbai, 1 Sep 2016: "the launch
     of its digital services with Jio Welcome Offer which will be effective from 5 September, 2016. As part of the Jio
     Welcome Offer, users will have access to unlimited LTE data and national voice, video and messaging services along
     with the full bouquet of Jio applications and content, free of cost up to 31 December 2016":
     https://www.ril.com/sites/default/files/2023-01/Media-Release-Jio-01092016-1.pdf
  4. RIL media release "Jio announces commencement of services from 5th September across the country", Mumbai,
     2 Sep 2016: commencement of wireless services "in all 22 service areas from 5 September 2016"; Welcome Offer
     benefits "completely free up to 31 December 2016":
     https://www.ril.com/sites/default/files/2023-01/Media-Release-JIO-02092016.pdf
  5. RIL media release "Jio creates a world record / 'Jio Welcome Offer' enrols 16 Million customers in 26 days",
     Mumbai, 9 Oct 2016: "crossing 16 Million subscribers in its first month of operations (September, 2016)":
     https://www.ril.com/sites/default/files/2023-01/Media_Release_Jio_09102016.pdf
  6. Mukesh D. Ambani, chairman's "Jio Happy New Year Offer" speech, RIL, 1 Dec 2016: "In 83 days, Jio has crossed
     50 MILLION CUSTOMERS"; "Every new Jio user will get... Jio's Data, Voice, Video and the full bouquet of Jio
     applications and content, absolutely FREE, till 31st March 2017"; existing users moved to it on New Year's Day:
     https://www.ril.com/sites/default/files/2023-11/RIL-Chairmans-Speech-01122016.pdf
  7. Fortune, "How the Fastest Telecom to Hit 100 Million Users Plans to Keep Growing", 28 Feb 2017 (page metadata
     1 Mar 2017 00:29 UTC): "Jio, added 100 million subscribers in its first 170 days of availability by giving away
     free wireless service"; "all customers who sign up for free before the start of April will be eligible for the
     pay service starting at 303 rupees, or about $4.50, per month"; "Many competitors and other telecom carriers
     worldwide question how Jio can ever become profitable":
     https://fortune.com/2017/02/28/jio-india-mobile-subscribers/

Every number shown or spoken is a constant here with its source; anything computed is asserted. The *_TXT strings are
exactly what goes on screen, pinned to the constants. Importing this module re-runs every check (quietly; run it as a
script to print the figures). Currency: Indian rupees, nominal, as announced (Rs 99 and Rs 303 are prices, not totals).

The film's world is THE TOWER IN THE MONSOON: a red-and-white banded steel lattice telecom tower at night in monsoon
rain; every cluster is a white enamel tower plate bolted to the lattice. TRUE SCALE: the seven-a-second pace ticks in
real time on a station-clock dial; 170 day tiles (one per real day, 5 Sep 2016 - 21 Feb 2017) light in a calendar; 100
SIM cards (1 SIM = 1 million customers) fill in step with the reported milestones (16, 50, 100).
"""
from datetime import date, timedelta

ACCESSED = date(2026, 12, 26)

# ---------------------------------------------------------------- the launch (sources 2, 3, 4)
LAUNCH = date(2016, 9, 5)                        # services start, all 22 service areas (source 4); "Sept 5th" (source 2)
SERVICE_AREAS = 22                               # (source 4; on screen only)
WELCOME_END = date(2016, 12, 31)                 # Welcome Offer free "up to 31 December 2016" (sources 3, 4)
HNY_ANNOUNCED = date(2016, 12, 1)                # Happy New Year Offer announced (source 6)
HNY_END = date(2017, 3, 31)                      # free "till 31st March 2017" (source 6)
assert LAUNCH.weekday() == 0                     # a Monday

# ---------------------------------------------------------------- the milestone (sources 1, 2)
MILESTONE = date(2017, 2, 21)                    # release and speech date
CUSTOMERS_M = 100                                # million customers
DAYS = 170                                       # "in 170 days"
assert (MILESTONE - LAUNCH).days + 1 == DAYS     # 5 Sep 2016 .. 21 Feb 2017, both days counted = 170 (169 days apart)
PER_SECOND = CUSTOMERS_M * 1e6 / (DAYS * 86_400)  # 6.808: "nearly 7 customers ... every single second" (source 2)
assert 6.80 < PER_SECOND < 6.81
PER_SECOND_SAID = 7                              # "about seven" (source 1: "7 new members per second")
assert round(PER_SECOND) == PER_SECOND_SAID
PER_DAY = CUSTOMERS_M * 1e6 / DAYS               # 588,235 a day on average (NOT shown or spoken)
assert 588_000 < PER_DAY < 588_300

# ---------------------------------------------------------------- the climb (sources 5, 6; on screen beside the SIM grid)
M1_CUSTOMERS_M, M1_DAY = 16, 26                  # 16 million in the first month, Sept 2016 ("in 26 days", source 5)
assert (date(2016, 9, 30) - LAUNCH).days + 1 == M1_DAY
M2_CUSTOMERS_M, M2_DAY = 50, 83                  # 50 million "in 83 days" (source 6, speech of 1 Dec 2016)
assert LAUNCH + timedelta(days=M2_DAY - 1) == date(2016, 11, 26) < HNY_ANNOUNCED
assert M1_CUSTOMERS_M < M2_CUSTOMERS_M < CUSTOMERS_M and M1_DAY < M2_DAY < DAYS
# every day of the 170 was inside a free offer: Welcome Offer to 31 Dec 2016, then Happy New Year Offer to 31 Mar 2017
FREE_DAYS_WELCOME = (WELCOME_END - LAUNCH).days + 1                    # 118 day tiles in the Welcome Offer
FREE_DAYS_HNY = (MILESTONE - WELCOME_END).days                         # 52 day tiles in the Happy New Year Offer
assert FREE_DAYS_WELCOME + FREE_DAYS_HNY == DAYS and MILESTONE < HNY_END
MONTHS = [("SEP", 5, 30), ("OCT", 1, 31), ("NOV", 1, 30), ("DEC", 1, 31), ("JAN", 1, 31), ("FEB", 1, 21)]
assert sum(b - a + 1 for _, a, b in MONTHS) == DAYS                   # the calendar has exactly 170 tiles

# ---------------------------------------------------------------- Jio Prime (sources 1, 2, 7)
PRIME_FEE_RS = 99                                # one-time enrolment fee
PRIME_MONTH_RS = 303                             # introductory price per month (Prime members)
TARIFF_START = date(2017, 4, 1)                  # tariff plans applicable from 1 April 2017 (source 1)
PRIME_ENROL = (date(2017, 3, 1), date(2017, 3, 31))
assert HNY_END + timedelta(days=1) == TARIFF_START
PRIME_PER_DAY_RS = 10                            # "effectively at just Rs. 10/- per day" (source 1; NOT shown or spoken)
assert round(PRIME_MONTH_RS / 30) == PRIME_PER_DAY_RS

# ---------------------------------------------------------------- the schedule (meta only)
AIR = "Wed 6 Jan 2027 18:30 IST (Wed 6 Jan 2027, 8:00 am ET)"
assert date(2027, 1, 6).weekday() == 2

DOT = "\u00b7"
RS = "\u20b9"
APPROX = "\u2248"
TIMES = "\u00d7"
DIV = "\u00f7"
DASH = "\u2013"

# ---------------------------------------------------------------- what the film puts on screen
CUST_TXT = f"{CUSTOMERS_M} MILLION"                                    # "100 MILLION"
DAYS_TXT = f"{DAYS} DAYS"                                              # "170 DAYS"
PER_SEC_TXT = f"{APPROX}{PER_SECOND_SAID}"                             # "≈7"
PER_SEC_MATH_TXT = f"100,000,000 {DIV} ({DAYS} {TIMES} 86,400 s) = {PER_SECOND:.1f}"   # "100,000,000 ÷ (170 × 86,400 s) = 6.8"
LAUNCH_DAY_TXT = "5"
LAUNCH_MON_TXT = "SEP 2016"
WELCOME_TXT = "FREE TO 31 DEC 2016"
HNY_TXT = "FREE TO 31 MAR 2017"
M1_TXT = f"{M1_CUSTOMERS_M}M"                                          # "16M"
M2_TXT = f"{M2_CUSTOMERS_M}M"                                          # "50M"
M3_TXT = f"{CUSTOMERS_M}M"                                             # "100M"
M1_SUB = "SEP 2016"
M2_SUB = f"DAY {M2_DAY}"                                               # "DAY 83"
M3_SUB = "21 FEB 2017"
MILESTONE_TXT = "21 FEB 2017"
PRIME_FEE_TXT = f"{RS}{PRIME_FEE_RS}"                                  # "₹99"
PRIME_MONTH_TXT = f"{RS}{PRIME_MONTH_RS}"                              # "₹303"
TARIFF_TXT = "FROM 1 APR 2017"
SOURCES_TXT = "Sources: Reliance Industries releases (2016\u20132017), Fortune (2017) \u00b7 see description"
DISCLAIMER_TXT = "For education only \u00b7 Not financial advice"

assert (CUST_TXT, DAYS_TXT, PER_SEC_TXT) == ("100 MILLION", "170 DAYS", "\u22487")
assert PER_SEC_MATH_TXT == "100,000,000 \u00f7 (170 \u00d7 86,400 s) = 6.8"
assert int(PER_SEC_MATH_TXT.split()[0].replace(",", "")) == CUSTOMERS_M * 1_000_000
assert (M1_TXT, M2_TXT, M3_TXT, M2_SUB) == ("16M", "50M", "100M", "DAY 83")
assert (PRIME_FEE_TXT, PRIME_MONTH_TXT) == ("\u20b999", "\u20b9303")
assert LAUNCH_DAY_TXT == str(LAUNCH.day) and LAUNCH_MON_TXT == LAUNCH.strftime("%b %Y").upper()
assert MILESTONE_TXT == f"{MILESTONE.day} {MILESTONE.strftime('%b %Y').upper()}" == M3_SUB
assert WELCOME_TXT.endswith(f"{WELCOME_END.day} DEC {WELCOME_END.year}") and HNY_TXT.endswith(f"{HNY_END.day} MAR {HNY_END.year}")
assert TARIFF_TXT == f"FROM {TARIFF_START.day} APR {TARIFF_START.year}"

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper() and not k.startswith("_") and not isinstance(v, (list, tuple)):
            print(f"{k:20s} {v}")
