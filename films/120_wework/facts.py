"""120_wework: every figure the film may say or show.

REMAKE of 052_wework (owner order, 15 Dec 2026: no new research). The sourced constants, their source comments and
the asserts are copied from pipeline/specs/052_wework.py; nothing is added. Importing this module (or running it)
re-runs the old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to the
constants, so a typo cannot reach the picture.

The film's world is an office TOWER AT NIGHT seen face on: its windows are the pixels. Lit windows spell the big
figures and draw the bars (one lit window = a fixed amount, stated on screen), so every bar of windows is to scale."""
import datetime

# ---------------------------------------------------------------- sourced facts (old spec 052, verbatim)
# Reuters (Jan 8, 2019): WeWork received $2 billion of new funding from SoftBank, valuing it at $47 billion.
# CNBC (Nov 6, 2023): "Valued in 2019 at $47 billion in a round led by Masayoshi Son's SoftBank".
VALUATION_2019 = 47e9
VALUATION_YEAR = 2019
# WeWork Companies / The We Company Form S-1 (SEC EDGAR, filed Aug 14, 2019), selected financial data
# ($ thousands): 2018 revenue 1,821,751; 2018 net loss (1,927,419). Risk factors: "The average length of the
# initial term of our U.S. leases is approximately 15 years, and our future undiscounted minimum lease cost
# payment obligations under signed operating and finance leases was $47.2 billion as of June 30, 2019";
# leases "are for terms that are significantly longer than the terms of our membership agreements".
REV_2018 = 1_821.751e6
NET_LOSS_2018 = 1_927.419e6
LEASE_OBLIGATIONS = 47.2e9
US_LEASE_YEARS = 15
# AP (Sept 30, 2019, via Fox 35 / The Daily Record): new leaders formally suspended the planned stock market debut;
# the company failed to generate enthusiasm "after its IPO filings revealed massive losses". IPO filing withdrawn
# Sept 30, 2019 (CBS News, TechCrunch). NPR (Sept 24, 2019): co-founder Adam Neumann stepped down as CEO.
IPO_PULLED_YEAR, IPO_PULLED_MONTH = 2019, 9
# Reuters (Nov 7, 2023, Roumeliotis/Knauth/Dey): Chapter 11 filed Monday (Nov 6, 2023) in New Jersey; "listed
# assets of $15.06 billion and liabilities of $18.66 billion as of June 30"; "Paying for space consumed 74% of
# WeWork's revenue in the second quarter of 2023, the last time it reported financial results."
CH11_YEAR = 2023
ASSETS_2023, LIABILITIES_2023 = 15.06e9, 18.66e9
SPACE_COST_SHARE_Q2_2023 = 74
# AP (June 12, 2024, via NY1): WeWork emerged from bankruptcy (description only).

# ---------------------------------------------------------------- checks behind spoken / shown claims (old spec, verbatim)
assert round(VALUATION_2019 / 1e9) == 47                      # "forty-seven billion dollars"
assert CH11_YEAR - VALUATION_YEAR == 4                        # "bankrupt by twenty twenty-three"
assert round(REV_2018 / 1e9, 1) == 1.8                        # "one point eight billion revenue"
assert round(NET_LOSS_2018 / 1e9, 1) == 1.9                   # "one point nine billion lost"
loss_per_dollar = NET_LOSS_2018 / REV_2018
assert round(loss_per_dollar, 2) == 1.06, loss_per_dollar     # "a dollar six lost per dollar of revenue"
assert round(LEASE_OBLIGATIONS / 1e9) == 47                   # "also about forty-seven billion"
assert SPACE_COST_SHARE_Q2_2023 == 74                         # "seventy-four percent"
assert LIABILITIES_2023 > ASSETS_2023                         # shown: liabilities exceeded assets
gap = LIABILITIES_2023 - ASSETS_2023
assert round(gap / 1e9, 1) == 3.6                              # description: "$3.6 billion more"

# ---------------------------------------------------------------- dates named in the old spec's source comments
VALUATION_DATE = datetime.date(2019, 1, 8)     # Reuters, Jan 8, 2019 (the SoftBank round)
S1_DATE = datetime.date(2019, 8, 14)           # S-1 filed
LEASE_DATE = datetime.date(2019, 6, 30)        # lease obligations "as of June 30, 2019"
CEO_DATE = datetime.date(2019, 9, 24)          # NPR: Neumann stepped down as CEO (description only)
IPO_PULLED_DATE = datetime.date(2019, 9, 30)   # IPO filing withdrawn
CH11_DATE = datetime.date(2023, 11, 6)         # Chapter 11 filed "Monday (Nov 6, 2023)"
BAL_DATE_2023 = datetime.date(2023, 6, 30)     # assets / liabilities "as of June 30" (2023)
EMERGED = (2024, 6)                            # AP, June 12, 2024 (description only)
assert CH11_DATE.weekday() == 0                                # Reuters: filed Monday
assert (IPO_PULLED_DATE.year, IPO_PULLED_DATE.month) == (IPO_PULLED_YEAR, IPO_PULLED_MONTH)
assert CEO_DATE < IPO_PULLED_DATE and (IPO_PULLED_DATE - CEO_DATE).days == 6   # "days earlier"
assert S1_DATE < IPO_PULLED_DATE                                # the filing came first, then the pull
assert VALUATION_DATE.year == VALUATION_YEAR and CH11_DATE.year == CH11_YEAR

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert round(VALUATION_2019 / 1e9) == 47                      # line 1 "forty-seven billion dollars in twenty nineteen"
assert VALUATION_YEAR == 2019 and CH11_YEAR == 2023           # line 1 "bankrupt by twenty twenty-three"
assert US_LEASE_YEARS == 15                                   # line 3 "leases of about fifteen years"
assert round(REV_2018 / 1e9, 1) == 1.8                        # line 5 "one point eight billion"
assert round(NET_LOSS_2018 / 1e9, 1) == 1.9                   # line 6 "one point nine billion"
assert round(loss_per_dollar, 2) == 1.06                      # line 7 "a dollar six lost per dollar of revenue"
assert round(LEASE_OBLIGATIONS / 1e9) == 47                   # line 8 "about forty-seven billion too"
assert S1_DATE.year == IPO_PULLED_YEAR                        # line 9 the filing (Aug 2019), then the pull (Sept 2019)
assert SPACE_COST_SHARE_Q2_2023 == 74 and CH11_YEAR == 2023   # line 10 "by twenty twenty-three ... seventy-four percent"
assert CH11_DATE.month == 11 and CH11_DATE.year == CH11_YEAR  # line 11 "that November"
assert round(LIABILITIES_2023 / 1e9, 1) == 18.7               # line 12 "eighteen point seven billion"
assert round(ASSETS_2023 / 1e9, 1) == 15.1                    # line 12 "fifteen point one billion"


def bn(v, d=1):
    return f"${v / 1e9:.{d}f}B"


def mn(v, d=1):
    return f"${v / 1e6:,.{d}f}M"


MON = ["JAN", "FEB", "MARCH", "APRIL", "MAY", "JUNE", "JULY", "AUG", "SEPT", "OCT", "NOV", "DEC"]


def dt(d, day=True):
    return f"{MON[d.month - 1]} {d.day}, {d.year}" if day else f"{MON[d.month - 1]} {d.year}"


# ---------------------------------------------------------------- what the film puts on screen
VAL_TXT = bn(VALUATION_2019, 0)                  # "$47B"   (lit windows, the hook)
VAL_DATE_TXT = dt(VALUATION_DATE, False)         # "JAN 2019"
CH11_MON_TXT = dt(CH11_DATE, False)              # "NOV 2023"
CH11_DAY_TXT = dt(CH11_DATE)                     # "NOV 6, 2023"
REV_TXT = bn(REV_2018)                           # "$1.8B"
LOSS_TXT = bn(NET_LOSS_2018)                     # "$1.9B"
REV_EXACT_TXT = mn(REV_2018)                     # "$1,821.8M"
LOSS_EXACT_TXT = mn(NET_LOSS_2018)               # "$1,927.4M"
LPD_TXT = f"${loss_per_dollar:.2f}"              # "$1.06"  (lit windows)
ONE_TXT = "$1.00"
LEASE_TXT = bn(LEASE_OBLIGATIONS)                # "$47.2B"
LEASE_DATE_TXT = dt(LEASE_DATE)                  # "JUNE 30, 2019"
YEARS_TXT = f"~{US_LEASE_YEARS} YEARS"           # "~15 YEARS"
S1_TXT = f"WEWORK S-1 · {dt(S1_DATE)}"           # "WEWORK S-1 · AUG 14, 2019"
IPO_MON_TXT = dt(IPO_PULLED_DATE, False)         # "SEPT 2019"
IPO_DAY_TXT = dt(IPO_PULLED_DATE)                # "SEPT 30, 2019"
SPACE_TXT = f"{SPACE_COST_SHARE_Q2_2023}%"       # "74%"
LIAB_TXT = bn(LIABILITIES_2023)                  # "$18.7B"
ASSET_TXT = bn(ASSETS_2023)                      # "$15.1B"
LIAB_EXACT_TXT = bn(LIABILITIES_2023, 2)         # "$18.66B"
ASSET_EXACT_TXT = bn(ASSETS_2023, 2)             # "$15.06B"
GAP_TXT = bn(gap)                                # "$3.6B"
BAL_DATE_TXT = dt(BAL_DATE_2023)                 # "JUNE 30, 2023"
DISCLAIMER_TXT = "WEWORK S-1 2019 · REUTERS · AP · NOT FINANCIAL ADVICE"

# ---------------------------------------------------------------- the window scales (one lit window = a fixed amount)
WIN_2018 = 100e6                                 # line 5-6: one window = $100 million
REV_WINDOWS = REV_2018 / WIN_2018                # 18.22 windows
LOSS_WINDOWS = NET_LOSS_2018 / WIN_2018          # 19.27 windows
FLOOR_LEASE = 1e9                                # line 8: one floor of the tower = $1 billion of future rent
LEASE_FLOORS = LEASE_OBLIGATIONS / FLOOR_LEASE   # 47.2 floors
WIN_2023 = 1e9                                   # line 12: one window = $1 billion
LIAB_WINDOWS = LIABILITIES_2023 / WIN_2023       # 18.66 windows
ASSET_WINDOWS = ASSETS_2023 / WIN_2023           # 15.06 windows
SPACE_GRID = 100                                 # line 10: a 10 x 10 block of windows = Q2 2023 revenue
SPACE_LIT = SPACE_COST_SHARE_Q2_2023             # 74 of them turn red

assert (VAL_TXT, VAL_DATE_TXT, CH11_MON_TXT, CH11_DAY_TXT) == ("$47B", "JAN 2019", "NOV 2023", "NOV 6, 2023")
assert (REV_TXT, LOSS_TXT, REV_EXACT_TXT, LOSS_EXACT_TXT) == ("$1.8B", "$1.9B", "$1,821.8M", "$1,927.4M")
assert (LPD_TXT, LEASE_TXT, LEASE_DATE_TXT, YEARS_TXT) == ("$1.06", "$47.2B", "JUNE 30, 2019", "~15 YEARS")
assert (S1_TXT, IPO_MON_TXT, IPO_DAY_TXT, SPACE_TXT) == ("WEWORK S-1 · AUG 14, 2019", "SEPT 2019", "SEPT 30, 2019", "74%")
assert (LIAB_TXT, ASSET_TXT, LIAB_EXACT_TXT, ASSET_EXACT_TXT, GAP_TXT) == ("$18.7B", "$15.1B", "$18.66B", "$15.06B", "$3.6B")
assert BAL_DATE_TXT == "JUNE 30, 2023"
assert round(REV_WINDOWS, 2) == 18.22 and round(LOSS_WINDOWS, 2) == 19.27 and LOSS_WINDOWS > REV_WINDOWS
assert round(LEASE_FLOORS, 1) == 47.2
assert round(LIAB_WINDOWS, 2) == 18.66 and round(ASSET_WINDOWS, 2) == 15.06
assert round(LIAB_WINDOWS - ASSET_WINDOWS, 1) == 3.6
assert 0 < SPACE_LIT < SPACE_GRID
# the description's figures (old spec description, same rounding)
assert f"${NET_LOSS_2018/1e9:.2f}B" == "$1.93B" and f"${REV_2018/1e9:.2f}B" == "$1.82B"
assert f"${loss_per_dollar:.2f}" == "$1.06" and f"${LEASE_OBLIGATIONS/1e9:.1f}B" == "$47.2B"
assert f"${LIABILITIES_2023/1e9:.2f}B" == "$18.66B" and f"${ASSETS_2023/1e9:.2f}B" == "$15.06B"
assert f"${gap/1e9:.1f}B" == "$3.6B"
# minority owners' note (old spec description): the S-1 net loss includes noncontrolling interests; the loss
# attributable to WeWork was "about $1.6 billion" (stated in the description, not on screen).
LOSS_ATTRIB_NOTE = "about $1.6 billion"


if __name__ == "__main__":
    print(f"2018: rev ${REV_2018/1e9:.2f}B, loss ${NET_LOSS_2018/1e9:.2f}B ({loss_per_dollar:.3f} per $1); "
          f"leases ${LEASE_OBLIGATIONS/1e9:.1f}B; 2023 gap ${gap/1e9:.1f}B")
    print(VAL_TXT, REV_TXT, LOSS_TXT, LPD_TXT, LEASE_TXT, SPACE_TXT, LIAB_TXT, ASSET_TXT, GAP_TXT)
    print(f"windows: rev {REV_WINDOWS:.2f}, loss {LOSS_WINDOWS:.2f}; lease floors {LEASE_FLOORS:.1f}; "
          f"2023 {LIAB_WINDOWS:.2f} vs {ASSET_WINDOWS:.2f}")
