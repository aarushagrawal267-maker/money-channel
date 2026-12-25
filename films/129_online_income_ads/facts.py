"""129_online_income_ads: every figure the film may say or show.

REMAKE of 073_online_income_ads ("Make $10K a Month Online? What FTC Data Shows"; owner order, 15 Dec 2026: no new
research). The sourced constants, their source comments and every claim assert are copied from
pipeline/specs/073_online_income_ads.py unchanged (only its print moved under __main__, so importing this file stays
quiet in the render workers). The old spec's retention asserts checked ITS scene list; the same checks run here on
the new script (script.json) at the bottom. Nothing is added but checks, spoken forms and the on-screen strings, all
taken from the old spec's own comments, script, visuals and description. Importing this module re-runs every check.
The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to the constants, so a typo
cannot reach the picture.

The film's world is THE BILLBOARD: a roadside billboard at night above a dark field. The front is the glossy, lit
promise (an invented, generic ad, labelled AN AD'S PROMISE); under it, on the bare timber of its scaffold, the FTC
staff's numbers on plain paper notices; behind it, when the ad's paper strips peel away, a field of tiny figures:
everyone who tried (an illustration, not a count)."""

# ======================================================================== old spec 073, verbatim
# ---------------------------------------------------------------- sourced facts (checked 2026-12-02)
# FTC Business Blog, "FTC staff report analyzes 70 MLM income disclosure statements" (Sept 4, 2024) and the staff
# report "Multi-Level Marketing Income Disclosure Statements" (Aug 2024): "an analysis of 70 publicly available income
# disclosure statements"; "most participants made $1,000 or less per year" ("less than $84 dollars per month", and
# that may not account for expenses); "In at least 17 MLMs, most participants didn't make any money at all";
# statements emphasize "the high dollar amounts made by a relatively small number of MLM participants".
# (Staff report: views of FTC staff, not necessarily of the Commission.)
STATEMENTS = 70
MOST_EARN_AT_MOST_YR = 1_000
MLMS_MOST_ZERO = 17
# FTC press release, "New FTC Data Show a Big Jump in Reported Losses to Fraud to $12.5 Billion in 2024"
# (Mar 10, 2025): "business and job opportunities, where reported losses totaled $750.6 million" (2024).
BIZOP_LOSSES_2024 = 750.6e6

# ---------------------------------------------------------------- checks behind spoken / shown claims
AD_MONTH = 10_000                                   # the ad's promise (illustration)
assert AD_MONTH * 12 == 120_000                     # compare bar: the ad = $120K a year
per_month = MOST_EARN_AT_MOST_YR / 12
assert 83 < per_month < 84                          # "under eighty-four dollars a month" (FTC: "less than $84")
assert AD_MONTH * 12 / MOST_EARN_AT_MOST_YR == 120  # the ad promises 120x what most participants made
assert round(BIZOP_LOSSES_2024 / 1e6) == 751 and BIZOP_LOSSES_2024 > 750e6   # "over seven hundred fifty million"
# ======================================================================== end of the old spec's block

# ---------------------------------------------------------------- from the old spec's own source comments / text
REPORT_DATE = "AUG 2024"           # comment: the staff report "Multi-Level Marketing Income Disclosure Statements" (Aug 2024)
BLOG_DATE = "SEPT 4, 2024"         # comment: FTC Business Blog (Sept 4, 2024)
PRESS_DATE = "MAR 10, 2025"        # comment: FTC press release (Mar 10, 2025)
LOSS_YEAR = 2024                   # comment: "reported losses totaled $750.6 million" (2024)
REPORT_YEAR = 2024                 # old disclaimer: "FTC staff report (2024)"
EMPHASIS_QUOTE = "THE HIGH DOLLAR AMOUNTS MADE BY A RELATIVELY SMALL NUMBER OF MLM PARTICIPANTS"   # verbatim, upper-cased
assert (LOSS_YEAR, REPORT_YEAR) == (2024, 2024)
assert EMPHASIS_QUOTE.lower() == "the high dollar amounts made by a relatively small number of mlm participants"
AD_YEAR = AD_MONTH * 12                            # $120,000: the ad's month times 12 (the old spec's compare bar)
RATIO = AD_YEAR // MOST_EARN_AT_MOST_YR            # 120: the old spec's own assert
assert AD_YEAR == 120_000 and RATIO == 120 and AD_YEAR / MOST_EARN_AT_MOST_YR == RATIO

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert AD_MONTH == 10_000                                       # line 1 "ten thousand a month", line 12 "the ten thousand"
assert 83 < per_month < 84                                      # lines 1, 4 "under eighty-four (dollars a month)"
assert STATEMENTS == 70                                         # line 2 "seventy income statements"
assert MOST_EARN_AT_MOST_YR == 1_000                            # line 3 "a thousand dollars a year or less"
assert MLMS_MOST_ZERO == 17                                     # line 5 "in at least seventeen of them"
assert BIZOP_LOSSES_2024 > 750e6                                # line 9 "over seven hundred fifty million"


# ---------------------------------------------------------------- what the film puts on screen
def usd0(v):
    """$1,000 / $120,000"""
    return f"${v:,.0f}"


AD_TXT = f"${AD_MONTH // 1000}K"                                 # "$10K" (the ad's promise)
AD_FULL_TXT = usd0(AD_MONTH)                                     # "$10,000"
UNDER_TXT = f"${int(per_month) + 1}"                             # "$84" (shown as UNDER $84 / <$84)
LT_TXT = "<" + UNDER_TXT                                         # "<$84"
PER_MONTH_TXT = f"${per_month:.2f}"                              # "$83.33"
STATEMENTS_TXT = str(STATEMENTS)                                 # "70"
YEAR_MOST_TXT = usd0(MOST_EARN_AT_MOST_YR)                       # "$1,000"
AD_YEAR_TXT = usd0(AD_YEAR)                                      # "$120,000"
RATIO_TXT = f"{RATIO}\u00d7"                                     # "120x"
ZERO_MLMS_TXT = str(MLMS_MOST_ZERO)                              # "17"
ZERO_TXT = "$0"                                                  # what most made, in at least 17 MLMs ("no money at all")
LOSS_TXT = f"${BIZOP_LOSSES_2024 / 1e6:.1f}M"                    # "$750.6M"

# A: frame 0 / the ad (an invented, generic ad: the old spec's hook "Can you make $10K a month online?")
AD_L1_TXT = "MAKE"
AD_L3_TXT = "A MONTH"
AD_L4_TXT = "ONLINE!"
AD_SUB_TXT = "FROM YOUR LAPTOP \u00b7 START TODAY"              # the generic pitch of such ads (invented mock-up)
PROMISE_TXT = "AN AD'S PROMISE"
PROMISE_SUB_TXT = "AN ILLUSTRATION, NOT A STATISTIC"
# P: the truth notice under the catwalk (the old spec's hook card "<$84 a month, most MLM participants (FTC staff)")
P_HEAD_TXT = "WHAT MOST MLM PARTICIPANTS MADE"
P_UNIT_TXT = "A MONTH"
P_SRC_TXT = f"FTC STAFF \u00b7 {STATEMENTS} MLM INCOME STATEMENTS"
# S: line 2 (the old spec's stat card "70 MLM income disclosure statements / FTC staff report, 2024")
S_HEAD_TXT = "MLM INCOME DISCLOSURE STATEMENTS"
S_SUB_TXT = f"ANALYSED BY FTC STAFF \u00b7 REPORT, {REPORT_DATE}"
S_NOTE_TXT = "1 SHEET = 1 STATEMENT \u00b7 NO NAMES SHOWN"
# Y: line 3 (the old spec's compare bars "A year": The ad $120,000 vs Most made <= $1,000)
Y_HEAD_TXT = "IN A YEAR"
Y_AD_TXT = "THE AD"
Y_AD_SUB_TXT = f"{AD_TXT} \u00d7 12"
Y_MOST_TXT = "MOST MADE"
Y_MOST_PRE_TXT = "\u2264"                                        # "<=" before $1,000
Y_RATIO_SUB_TXT = "THE AD PROMISES"
Y_SCALE_TXT = "ONE SCALE"
# M: line 4 (the old spec's equation "Per month: $1,000 / 12 = $83.33 / before expenses")
M_HEAD_TXT = "A MONTH"
M_EQ_TXT = f"{YEAR_MOST_TXT} \u00f7 12"
M_EQ2_TXT = f"= {PER_MONTH_TXT}"
M_UNDER_TXT = "UNDER"
M_EXP_TXT = "MAY NOT COUNT EXPENSES"
M_SRC_TXT = f"FTC STAFF REPORT, {REPORT_DATE}"
# Z: line 5 (the old spec's photo card "$0 / most participants, in at least 17 MLMs")
Z_HEAD_TXT = "MOST MADE"
Z_SUB_TXT = f"OR MORE OF THE {STATEMENTS}:"                 # 17 or more = "at least 17"
# lines 6-8: why the ads look real (the old spec's "Survivorship bias" pair + "What the ads show")
WHY_TXT = ("WHY DO THEY", "LOOK REAL?")
SB_TXT = "SURVIVORSHIP BIAS"
SB_FRONT_TXT = "THE AD SHOWS THE FEW WHO WON"
SB_BACK_TXT = "NOT EVERYONE WHO TRIED AND QUIT"
CROWD_NOTE_TXT = "ILLUSTRATION, NOT A COUNT"
EMPH_HEAD_TXT = "THE STATEMENTS EMPHASISE"
EMPH_BY_TXT = f"FTC STAFF REPORT, {REPORT_DATE}"
# L: line 9 (the old spec's stat card "$750.6M reported lost in 2024 / business & job opportunities (FTC)")
L_HEAD_TXT = f"REPORTED LOST IN {LOSS_YEAR}"
L_SUB_TXT = "BUSINESS & JOB OPPORTUNITY SCAMS"
L_SRC_TXT = f"FTC CONSUMER SENTINEL DATA \u00b7 PRESS RELEASE, {PRESS_DATE}"
# lines 10-11: the test (the old spec's "The test: ask for the median income, after expenses.")
NEWYEAR_TXT = "NEW YEAR, NEW INCOME PLAN?"
REAL_TXT = "REAL ONLINE WORK: YES"
TEST_HEAD_TXT = "THE TEST"
TEST_L1_TXT = "BEFORE PAYING, ASK:"
TEST_L2_TXT = "WHAT'S THE MEDIAN,"
TEST_L3_TXT = "AFTER EXPENSES?"
MEDIAN_TXT = "MEDIAN"
MEDIAN_NOTE_TXT = "THE MIDDLE PERSON, NOT THE TOP ONE \u00b7 ILLUSTRATION"
# line 12 (the old spec's cta "The exception, / not the rule.")
EXC_TXT = "THE EXCEPTION"
# frame furniture
SCOPE_TXT = f"FTC DATA: {STATEMENTS} MLM INCOME STATEMENTS"
DISCLAIMER_TXT = f"Sources: FTC staff report ({REPORT_YEAR}), FTC \u00b7 see description"

assert AD_TXT == "$10K" and AD_FULL_TXT == "$10,000" and UNDER_TXT == "$84" and LT_TXT == "<$84"
assert PER_MONTH_TXT == "$83.33" and STATEMENTS_TXT == "70" and YEAR_MOST_TXT == "$1,000"
assert AD_YEAR_TXT == "$120,000" and RATIO_TXT == "120\u00d7" and ZERO_MLMS_TXT == "17" and LOSS_TXT == "$750.6M"
assert float(PER_MONTH_TXT[1:]) < int(UNDER_TXT[1:]) and abs(float(PER_MONTH_TXT[1:]) - per_month) < 0.005
assert Y_AD_SUB_TXT == "$10K \u00d7 12" and M_EQ_TXT == "$1,000 \u00f7 12" and M_EQ2_TXT == "= $83.33"
assert L_HEAD_TXT.endswith("2024") and P_SRC_TXT.startswith("FTC STAFF \u00b7 70 MLM") and SCOPE_TXT == "FTC DATA: 70 MLM INCOME STATEMENTS"
assert Z_SUB_TXT == "OR MORE OF THE 70:" and DISCLAIMER_TXT == "Sources: FTC staff report (2024), FTC \u00b7 see description"
_screen = " ".join([AD_L1_TXT, AD_L3_TXT, AD_L4_TXT, AD_SUB_TXT, SB_FRONT_TXT, SB_BACK_TXT, REAL_TXT, NEWYEAR_TXT]).upper()
assert "SCAM" not in _screen.replace("SCAMS", "")                       # no "all online income is a scam" claim
assert "GUARANTEE" not in _screen                                       # the mock-up promises nothing specific but the $10K

# ---------------------------------------------------------------- retention checks (the old spec's, on the new script)
if True:
    import json as _json
    import pathlib as _pl
    _sp = _pl.Path(__file__).resolve().parent / "script.json"
    if _sp.exists():
        _lines = [l for t in _json.loads(_sp.read_text())["takes"] for l in t["lines"]]
        _words = [len(l["spoken"].split()) for l in _lines]
        for _l in _lines:
            assert len(_l["spoken"].split()) <= 14, _l["spoken"]                # one visual per ~4 s
        assert len(_lines[0]["spoken"].split()) <= 12                           # hook: payoff first, ~2 s
        assert 90 <= sum(_words) <= 125, sum(_words)                            # brief: 90-125 spoken words
        assert "follow" not in _lines[-1]["spoken"].lower()                     # loop line, not a spoken CTA

if __name__ == "__main__":
    print(f"${per_month:.2f}/month; ad = {AD_MONTH * 12 / MOST_EARN_AT_MOST_YR:.0f}x")
    print("on screen:", AD_TXT, LT_TXT, STATEMENTS_TXT, YEAR_MOST_TXT, AD_YEAR_TXT, RATIO_TXT, PER_MONTH_TXT,
          ZERO_MLMS_TXT, ZERO_TXT, LOSS_TXT)
