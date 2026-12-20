"""107_narayana_murthy: every figure, date, name and quote the film may say or show.

REMAKE of 054_narayana_murthy (owner order, 15 Dec 2026: no new research). The constants, their source comments and
the asserts are copied from pipeline/specs/054_narayana_murthy.py; nothing is added. Importing this module (or running
it) re-runs the old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to the
old constants, so a typo cannot reach the picture.

The old spec's cautions are kept:
  * the ₹10,000 is "the money came from his wife" (her own words call it a little risk and her "only investment");
    the film never calls it a loan;
  * the 1993 share sale "scraped through" (Business Today) after Morgan Stanley picked up 13% of the equity;
  * "first India-registered company on Nasdaq" (the old script's careful wording of "first Indian company");
  * balance: his 2023 call for young people to work 70 hours a week was criticised (the union's word "illegal" stays
    in the description only, as in the old spec), and his own 2024 remark that keeping his wife out of Infosys was
    "wrongly idealistic";
  * revenue is the year to March 2026 (FY2025-26), dated wherever it appears; ₹ and $ figures are not
    inflation-adjusted (said in the description).

Units for a global viewer: 1 crore = 10 million (1e7); 1 lakh crore = 1 trillion (1e12)."""

# ---------------------------------------------------------------- sourced facts (verbatim from the old spec)
# Founding. Infosys was incorporated as Infosys Consultants Private Limited in Pune on 2 July 1981 by seven engineers:
# N. R. Narayana Murthy, Nandan Nilekani, Kris Gopalakrishnan, S. D. Shibulal, K. Dinesh, N. S. Raghavan and Ashok
# Arora (Wikipedia "Infosys", citing Moneycontrol company history and Rediff "Major events in the history of Infosys",
# 7 Oct 2017); moved to Bangalore in 1983 (Infosys "About Infosys", archived).
FOUNDED_YEAR, FOUNDERS = 1981, 7
# The seed money. Business Today (15 Mar 2024, Sudha Murty at the India Today Conclave): "Infosys started with a
# loan of Rs 10,000 that Sudha Murty gave her husband Narayana Murthy in 1981"; she "gave Rs 10,000 to her husband
# from the Rs 10,250 she had"; her words: "I took a little bit of risk. I assumed I will write off whether he
# succeeds or not". (She also calls it her "only investment"; the script says "the money came from", not "loan".)
SEED, SHE_HAD = 10_000, 10_250
# 1993 IPO. Business Today, "Year 1993 round-up" (print edition, 9 Jan 2011): "The IPO scraped through after
# investment banker Morgan Stanley picked up 13 per cent of the company's equity". Wikipedia (citing in.com):
# launched February 1993, "initially undersubscribed".
IPO_YEAR, MS_STAKE = 1993, 13
# Nasdaq. Listed its ADRs on Nasdaq on 11 March 1999, "the first Indian company to be listed on Nasdaq"
# (Wikipedia, citing Jairam Ramesh, India Today, 29 Mar 1999).
NASDAQ_YEAR = 1999
# Today. Infosys press release, 23 Apr 2026 (Q4 and FY2025-26 results): FY26 revenue $20,158 million.
# PTI via ThePrint (23 Apr 2026): FY26 revenue "rose 9.6 per cent to Rs 178,650 crore".
REV_FY26_USD = 20_158e6
CRORE = 1e7
REV_FY26_INR = 178_650 * CRORE
# Criticism / balance. Business Today (4 Jan 2024), Murthy to CNBC-TV18 on keeping his wife out of Infosys:
# "I think what I was doing those days was wrong. I was wrongly idealistic."
# CNBC (6 Nov 2023): Murthy said "young people should be working 70 hours a week"; the All India IT and ITeS
# Employees' Union called a 70-hour week "illegal" (description only).

# ---------------------------------------------------------------- the old spec's checks behind spoken / shown claims
assert SEED == 10_000                                         # "ten thousand rupees"
assert SEED / SHE_HAD > 0.97                                  # "almost everything she had" (97.6%)
assert FOUNDERS - 1 == 6                                      # "Narayana Murthy and six other engineers"
assert REV_FY26_USD > 20e9 and round(REV_FY26_USD / 1e9, 1) == 20.2   # "twenty billion dollars a year" / "$20.2B"
lakh_crore = REV_FY26_INR / (1e5 * CRORE)
assert round(lakh_crore, 2) == 1.79                           # on screen "₹1.79 lakh crore"
assert MS_STAKE == 13                                         # "thirteen percent"
assert IPO_YEAR - FOUNDED_YEAR == 12                          # "twelve years to go public"
assert NASDAQ_YEAR == 1999                                    # "by nineteen ninety-nine"

# ---------------------------------------------------------------- the old spec's names, dates and quotes (strings)
FOUNDED_DATE_TXT = "2 JULY 1981"                              # incorporation date (old spec comment)
CITY_TXT = "PUNE"
FIRST_NAME_TXT = "INFOSYS CONSULTANTS PRIVATE LIMITED"        # the name it was incorporated under
FOUNDER_NAMES = ("N. R. NARAYANA MURTHY", "NANDAN NILEKANI", "KRIS GOPALAKRISHNAN", "S. D. SHIBULAL", "K. DINESH",
                 "N. S. RAGHAVAN", "ASHOK ARORA")                # the old spec's list, in its order
assert len(FOUNDER_NAMES) == FOUNDERS and FOUNDER_NAMES[0].endswith("NARAYANA MURTHY")
SUDHA_QUOTE = "I took a little bit of risk."                  # her words, Business Today, 15 Mar 2024
MURTHY_QUOTE = "I was wrongly idealistic."                    # his words, Business Today, 4 Jan 2024 (CNBC-TV18)
HOURS_REMARK = 70                                             # CNBC, 6 Nov 2023: "...70 hours a week"
HOURS_WORDS = "young people should be working 70 hours a week"   # his reported words (CNBC, 6 Nov 2023)
IPO_MONTH_TXT = "FEBRUARY 1993"                               # Wikipedia (citing in.com): launched February 1993
NASDAQ_DATE_TXT = "11 MARCH 1999"                             # ADRs listed on Nasdaq
assert IPO_MONTH_TXT.endswith(str(IPO_YEAR)) and NASDAQ_DATE_TXT.endswith(str(NASDAQ_YEAR))
assert FOUNDED_DATE_TXT.endswith(str(FOUNDED_YEAR))
# the old spec's source dates, shown on the cards and source lines
SUDHA_SRC_DATE_TXT = "15 MAR 2024"                            # Business Today, Sudha Murty at the India Today Conclave
SUDHA_MONTH_TXT = "MARCH 2024"
HOURS_SRC_DATE_TXT = "6 NOV 2023"                             # CNBC, the 70-hour remark
HOURS_YEAR_TXT = "2023"
IDEALISTIC_MONTH_TXT = "JAN 2024"                             # Business Today, 4 Jan 2024 (Murthy to CNBC-TV18)
IDEALISTIC_YEAR_TXT = "2024"
IPO_SRC_DATE_TXT = "9 JAN 2011"                               # Business Today, "Year 1993 round-up"
NASDAQ_SRC_DATE_TXT = "29 MAR 1999"                           # India Today (Jairam Ramesh)
assert SUDHA_SRC_DATE_TXT.endswith(SUDHA_MONTH_TXT[-4:]) and HOURS_SRC_DATE_TXT.endswith(HOURS_YEAR_TXT)
assert IDEALISTIC_MONTH_TXT.endswith(IDEALISTIC_YEAR_TXT) and int(HOURS_YEAR_TXT) < int(IDEALISTIC_YEAR_TXT)
assert NASDAQ_SRC_DATE_TXT.endswith(str(NASDAQ_YEAR))

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
REV_BN = REV_FY26_USD / 1e9                                   # 20.158
assert REV_BN > 20                                            # line 2: "over twenty billion dollars a year"
assert SHE_HAD - SEED == 250                                  # the sliver left on screen: ₹250 (10,250 - 10,000)
SHARE_GIVEN = SEED / SHE_HAD                                  # 0.9756...
assert round(SHARE_GIVEN * 100, 1) == 97.6                    # the old spec's "(97.6%)"
assert FOUNDERS == 1 + 6                                      # line 3: Murthy "and six other engineers"
assert IPO_YEAR - FOUNDED_YEAR == 12                          # line 12: "twelve years just to go public"
assert FOUNDED_YEAR < IPO_YEAR < NASDAQ_YEAR                  # story order: 1981, 1993, 1999

# ---------------------------------------------------------------- what the film puts on screen
SEED_TXT = f"₹{SEED:,}"                                       # "₹10,000"
SHE_HAD_TXT = f"₹{SHE_HAD:,}"                                 # "₹10,250"
LEFT_TXT = f"₹{SHE_HAD - SEED:,}"                             # "₹250"
SHARE_TXT = f"{SHARE_GIVEN * 100:.1f}%"                       # "97.6%"
YEAR_TXT = f"{FOUNDED_YEAR}"                                  # "1981"
REV_TXT = f"${REV_BN:.1f}"                                    # "$20.2" (+ BILLION)
REV_M_TXT = f"${REV_FY26_USD / 1e6:,.0f} MILLION"             # "$20,158 MILLION" (the press release figure)
REV_INR_TXT = f"₹{lakh_crore:.2f} LAKH CRORE"                 # "₹1.79 LAKH CRORE"
FY_TXT = "FY2025-26"                                          # the year to March 2026
FY_LONG_TXT = "YEAR TO MARCH 2026"
SRC_REV_TXT = "INFOSYS RESULTS, 23 APR 2026"
IPO_TXT = f"{IPO_YEAR}"                                       # "1993"
MS_TXT = f"{MS_STAKE}%"                                       # "13%"
NASDAQ_TXT = f"{NASDAQ_YEAR}"                                 # "1999"
HOURS_TXT = f"{HOURS_REMARK} HOURS A WEEK"                    # "70 HOURS A WEEK"
YEARS_TXT = f"{IPO_YEAR - FOUNDED_YEAR} YEARS"                # "12 YEARS"
MS_ANGLE = 360.0 * MS_STAKE / 100                             # 46.8 degrees: the wedge cut from the disc, to scale
assert (SEED_TXT, SHE_HAD_TXT, LEFT_TXT, SHARE_TXT, YEAR_TXT) == ("₹10,000", "₹10,250", "₹250", "97.6%", "1981")
assert (REV_TXT, REV_M_TXT, REV_INR_TXT) == ("$20.2", "$20,158 MILLION", "₹1.79 LAKH CRORE")
assert (IPO_TXT, MS_TXT, NASDAQ_TXT, HOURS_TXT, YEARS_TXT) == ("1993", "13%", "1999", "70 HOURS A WEEK", "12 YEARS")
assert HOURS_WORDS.upper().endswith(HOURS_TXT) and str(HOURS_REMARK) in HOURS_WORDS
assert abs(MS_ANGLE - 46.8) < 1e-9
assert float(REV_TXT[1:]) > 20 and int(REV_TXT[1:].split(".")[0]) == 20     # the hook's "over twenty billion"
assert int(SEED_TXT[1:].replace(",", "")) == SEED and int(SHE_HAD_TXT[1:].replace(",", "")) == SHE_HAD
# the ruler (line 12): one inch per year, 1981 at 0 and 1993 at 12
RULER_YEARS = list(range(FOUNDED_YEAR, IPO_YEAR + 1))
assert len(RULER_YEARS) - 1 == IPO_YEAR - FOUNDED_YEAR == 12 and RULER_YEARS[-1] == IPO_YEAR

if __name__ == "__main__":
    print(f"seed {SEED_TXT} of {SHE_HAD_TXT} ({SHARE_TXT}, {LEFT_TXT} left); founded {FOUNDED_DATE_TXT}, {CITY_TXT}, "
          f"{FOUNDERS} founders; IPO {IPO_MONTH_TXT}, Morgan Stanley {MS_TXT} ({MS_ANGLE:.1f} deg); Nasdaq "
          f"{NASDAQ_DATE_TXT}; FY26 revenue {REV_TXT} billion ({REV_M_TXT}, {REV_INR_TXT}); {YEARS_TXT} to the IPO")
