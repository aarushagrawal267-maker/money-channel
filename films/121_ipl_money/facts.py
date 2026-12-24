"""121_ipl_money: every figure the film may say or show.

REMAKE of 057_ipl_money (owner order, 15 Dec 2026: no new research). The sourced constants, their source comments and
the asserts are copied from pipeline/specs/057_ipl_money.py; nothing is added. Importing this module (or running it)
re-runs the old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to the
constants, so a typo cannot reach the picture.

The film's world is an old HAND-OPERATED SCOREBOARD: painted timber, sign-written labels, steel number plates hung
on hooks. Tally plates in a row are to scale (one plate = a fixed amount, stated on screen)."""
import datetime

CRORE = 1e7
# ---------------------------------------------------------------- sourced facts (old spec 057, verbatim)
# BCCI media advisory, June 15, 2022 ("BCCI announces the successful bidders for acquiring the media rights for the
# IPL seasons 2023-2027"): "cumulative INR 48,390.32 crores" for seasons 2023 to 2027 (TV + digital packages).
MEDIA_2023_27 = 48390.32 * CRORE
SEASONS = 5
# ESPNcricinfo, "196%, 2, $950m - the key numbers from a record-breaking IPL rights auction" (June 2022):
# about INR 48,390.5 crore = "US$ 6.2 billion approx" (at the 2022 exchange rate); "2.96 times" the previous
# (2018-22) deal of INR 16,347.5 crore.
MEDIA_USD = 6.2e9
MEDIA_2018_22 = 16347.5 * CRORE
# BCCI / IPL media advisory, Jan 20, 2024 ("Tata Group secures title sponsorship rights for IPL 2024-28"):
# INR 2,500 crore for five seasons; Reuters (Jan 20, 2024): "$300 million".
TITLE_2024_28 = 2500 * CRORE
TITLE_USD = 300e6
# United Spirits (Diageo's Indian unit) stock-exchange filing, Mar 24, 2026, as reported by ThePrint, Outlook Business
# and Sportcal (Mar 24-25, 2026): sale of 100% of Royal Challengers Sports Pvt Ltd (RCB's IPL + WPL teams) to a
# consortium of Aditya Birla Group, Times of India Group, Bolt Ventures and Blackstone for Rs 16,660 crore
# ($1.78 billion); subject to approvals (BCCI). We say "a deal valued" the team, not that the sale has closed.
RCB_DEAL = 16660 * CRORE
RCB_USD = 1.78e9
# BCCI media advisory, Oct 25, 2021: two new teams, RPSG Ventures - Lucknow for "INR 7090 crores" (description only).
LUCKNOW_2021 = 7090 * CRORE
# Teams' share: ESPNcricinfo (2018) reported that franchises receive 50% of the BCCI's central rights income
# (45% fixed + 5% by league position) for the 2018-22 cycle. Not shown as a number (current split not published).
TEAM_SHARE_2018_22 = 50          # description only, named as the 2018-22 cycle; never on screen as a current number

# ---------------------------------------------------------------- checks behind spoken / shown claims (old spec, verbatim)
assert MEDIA_USD > 6e9 and round(MEDIA_USD / 1e9, 1) == 6.2          # "over six billion dollars"
assert 75 < MEDIA_2023_27 / MEDIA_USD < 82                            # implied ~78 Rs/$ (June 2022 rate)
assert round(MEDIA_2023_27 / CRORE) == 48390                          # "₹48,390 Cr"
ratio = MEDIA_2023_27 / MEDIA_2018_22
assert 2.9 < ratio < 3                                                 # "almost three times"
assert TITLE_2024_28 / CRORE == 2500 and SEASONS == 5                 # "two thousand five hundred crore ... five years"
assert 80 < TITLE_2024_28 / TITLE_USD < 86                            # implied ~83 Rs/$ (Jan 2024)
assert round(RCB_USD / 1e9, 1) == 1.8                                 # "about one point eight billion dollars"
assert 88 < RCB_DEAL / RCB_USD < 98                                   # implied ~94 Rs/$ (Mar 2026)
assert RCB_DEAL > 2 * LUCKNOW_2021                                    # description: more than twice the 2021 record

# ---------------------------------------------------------------- dates named in the old spec's source comments
MEDIA_DATE = datetime.date(2022, 6, 15)        # BCCI media advisory (the 2023-27 rights)
MEDIA_SEASONS = (2023, 2027)                   # "IPL seasons 2023-2027"
PREV_SEASONS = (2018, 2022)                    # the previous deal, "2018-22"
TITLE_DATE = datetime.date(2024, 1, 20)        # BCCI / IPL advisory + Reuters (Tata title sponsorship)
TITLE_SEASONS = (2024, 2028)                   # "IPL 2024-28"
RCB_DATE = datetime.date(2026, 3, 24)          # United Spirits filing
LUCKNOW_DATE = datetime.date(2021, 10, 25)     # BCCI advisory (description only)
assert MEDIA_SEASONS[1] - MEDIA_SEASONS[0] + 1 == SEASONS                # 2023-27 = five seasons
assert PREV_SEASONS[1] - PREV_SEASONS[0] + 1 == SEASONS                  # the old deal was five seasons too
assert TITLE_SEASONS[1] - TITLE_SEASONS[0] + 1 == SEASONS                # Tata: five seasons
assert PREV_SEASONS[1] + 1 == MEDIA_SEASONS[0]                           # "the previous deal" ran right before
assert MEDIA_DATE < datetime.date(MEDIA_SEASONS[0], 1, 1)                # sold before the first season it covers
assert RCB_DATE.month == 3 and RCB_DATE.year == 2026                     # "In March" (the film airs Dec 31, 2026)

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert round(MEDIA_USD / 1e9, 1) == 6.2 and SEASONS == 5                 # line 1 "six point two billion dollars ... five seasons"
assert 48000 < MEDIA_2023_27 / CRORE < 49000                              # line 3 "over forty-eight thousand crore"
assert 2.9 < ratio < 3                                                    # line 4 "almost three times the previous deal"
assert TITLE_2024_28 / CRORE == 2500 and TITLE_USD == 300e6               # line 7 "two thousand five hundred crore rupees,
                                                                          #   about three hundred million dollars"
assert round(RCB_USD / 1e9, 1) == 1.8 and RCB_DATE.month == 3             # line 11 "In March ... about one point eight billion"


def cr(v, d=0):
    return f"₹{v / CRORE:,.{d}f} CR"


MON = ["JAN", "FEB", "MARCH", "APRIL", "MAY", "JUNE", "JULY", "AUG", "SEPT", "OCT", "NOV", "DEC"]


def dt(d, day=True):
    return f"{MON[d.month - 1]} {d.day}, {d.year}" if day else f"{MON[d.month - 1]} {d.year}"


def yrs(a):
    return f"{a[0]}-{str(a[1])[2:]}"


# ---------------------------------------------------------------- what the film puts on screen
MEDIA_USD_TXT = f"${MEDIA_USD / 1e9:.1f}B"        # "$6.2B"      plates (the hook)
SEASONS_TXT = f"{SEASONS}"                        # "5"          plate
MEDIA_YRS_TXT = yrs(MEDIA_SEASONS)                # "2023-27"
MEDIA_CR_TXT = cr(MEDIA_2023_27)                  # "₹48,390 CR" plates
MEDIA_EXACT_TXT = f"₹{MEDIA_2023_27 / CRORE:,.2f} CRORE"   # "₹48,390.32 CRORE" (the BCCI's own figure, small)
PREV_CR_TXT = cr(MEDIA_2018_22)                   # "₹16,348 CR"
PREV_YRS_TXT = yrs(PREV_SEASONS)                  # "2018-22"
RATIO_TXT = f"{ratio:.2f}×"                       # "2.96×"
MEDIA_DATE_TXT = dt(MEDIA_DATE)                   # "JUNE 15, 2022"
MEDIA_RATE_TXT = f"$ AT THE {dt(MEDIA_DATE, False)} RATE"  # "$ AT THE JUNE 2022 RATE"
CRORE_TXT = "1 CRORE = 10 MILLION"
TITLE_CR_TXT = cr(TITLE_2024_28)                  # "₹2,500 CR"  plates
TITLE_USD_TXT = f"${TITLE_USD / 1e6:.0f}M"        # "$300M"      plates
TITLE_YRS_TXT = yrs(TITLE_SEASONS)                # "2024-28"
TITLE_DATE_TXT = dt(TITLE_DATE)                   # "JAN 20, 2024"
TITLE_RATE_TXT = f"$ AT THE {dt(TITLE_DATE, False)} RATE"  # "$ AT THE JAN 2024 RATE"
RCB_CR_TXT = cr(RCB_DEAL)                         # "₹16,660 CR" plates
RCB_USD_TXT = f"${RCB_USD / 1e9:.2f}B"            # "$1.78B"     plates
RCB_MON_TXT = dt(RCB_DATE, False)                 # "MARCH 2026"
RCB_DATE_TXT = dt(RCB_DATE)                       # "MARCH 24, 2026"
RCB_RATE_TXT = f"$ AT THE {dt(RCB_DATE, False)} RATE"      # "$ AT THE MARCH 2026 RATE"
DISCLAIMER_TXT = "BCCI · ESPNCRICINFO · REUTERS · $ AT EACH DEAL'S RATE · NOT FINANCIAL ADVICE"

# ---------------------------------------------------------------- the tally plates (one plate = a fixed amount)
PLATE_CR = 2000 * CRORE                           # line 4: one tally plate = ₹2,000 crore
PLATE_TXT = f"ONE PLATE = {cr(PLATE_CR)}"         # "ONE PLATE = ₹2,000 CR"
NEW_PLATES = MEDIA_2023_27 / PLATE_CR             # 24.20 plates
OLD_PLATES = MEDIA_2018_22 / PLATE_CR             # 8.17 plates

assert (MEDIA_USD_TXT, SEASONS_TXT, MEDIA_YRS_TXT, MEDIA_CR_TXT) == ("$6.2B", "5", "2023-27", "₹48,390 CR")
assert (MEDIA_EXACT_TXT, PREV_CR_TXT, PREV_YRS_TXT, RATIO_TXT) == ("₹48,390.32 CRORE", "₹16,348 CR", "2018-22", "2.96×")
assert (MEDIA_DATE_TXT, MEDIA_RATE_TXT) == ("JUNE 15, 2022", "$ AT THE JUNE 2022 RATE")
assert (TITLE_CR_TXT, TITLE_USD_TXT, TITLE_YRS_TXT, TITLE_DATE_TXT) == ("₹2,500 CR", "$300M", "2024-28", "JAN 20, 2024")
assert TITLE_RATE_TXT == "$ AT THE JAN 2024 RATE"
assert (RCB_CR_TXT, RCB_USD_TXT, RCB_MON_TXT, RCB_DATE_TXT) == ("₹16,660 CR", "$1.78B", "MARCH 2026", "MARCH 24, 2026")
assert RCB_RATE_TXT == "$ AT THE MARCH 2026 RATE"
assert CRORE == 10e6                                                      # "1 crore = 10 million"
assert round(NEW_PLATES, 2) == 24.20 and round(OLD_PLATES, 2) == 8.17
assert abs(NEW_PLATES / OLD_PLATES - ratio) < 1e-9                         # the two rows are to scale
assert 2 < NEW_PLATES / OLD_PLATES < 3                                     # the old row fits almost three times
# description figures (old spec description, same rounding)
assert f"{LUCKNOW_2021 / CRORE:,.0f}" == "7,090" and RCB_DEAL / LUCKNOW_2021 > 2
assert TEAM_SHARE_2018_22 == 50


if __name__ == "__main__":
    print(f"media ₹{MEDIA_2023_27/CRORE:,.0f} Cr ≈ ${MEDIA_USD/1e9}B, {ratio:.4f}x last cycle; "
          f"title ₹{TITLE_2024_28/CRORE:,.0f} Cr ≈ ${TITLE_USD/1e6:.0f}M; RCB ₹{RCB_DEAL/CRORE:,.0f} Cr ≈ ${RCB_USD/1e9}B")
    print(f"implied Rs/$: {MEDIA_2023_27/MEDIA_USD:.1f} (2022), {TITLE_2024_28/TITLE_USD:.1f} (2024), {RCB_DEAL/RCB_USD:.1f} (2026)")
    print(MEDIA_USD_TXT, MEDIA_CR_TXT, PREV_CR_TXT, RATIO_TXT, TITLE_CR_TXT, TITLE_USD_TXT, RCB_CR_TXT, RCB_USD_TXT)
    print(f"plates: new {NEW_PLATES:.2f}, old {OLD_PLATES:.2f}")
