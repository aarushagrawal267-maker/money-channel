"""130_extended_warranty: every figure the film may say or show.

REMAKE of 061_extended_warranty ("Are Extended Warranties Worth It? Why Stores Push Them"; owner order, 15 Dec
2026: no new research). The sourced constants, their source comments and every claim assert are copied from
pipeline/specs/061_extended_warranty.py unchanged (only its print moved under __main__, so importing this file stays
quiet in the render workers). The old spec's retention asserts checked ITS scene list; the same checks run here on
the new script (script.json) at the bottom. Nothing is added but checks, spoken forms and the on-screen strings, all
taken from the old spec's own comments, script, visuals and description. Importing this module re-runs every check.
The *_TXT strings are what goes on screen; the checks pin each of them to the constants, so a typo cannot reach the
picture.

The film's world is THE FORTUNE TELLER'S TABLE: a long table at a night fair, seen from above, under a plum velvet
cloth, lit by candles and by the violet glow of a crystal ball. The ball is fear: it shows the future the seller
wants you to see. A spread of 100 little TV cards shows the real risk at true scale (5 cracked) and the felt risk
(13 lit by the ball)."""

# ======================================================================== old spec 061, verbatim
# ---------------------------------------------------------------- sourced facts
# Abito, J.M. & Salant, Y. (2019), "The Effect of Product Misperception on Economic Outcomes: Evidence from the
# Extended Warranty Market", Review of Economic Studies 86(6): 2285-2318 (doi 10.1093/restud/rdy045); figures as
# summarised by Kellogg Insight ("No, Extended Warranties Are Usually Not Worth It", R. Kwok, Oct 3, 2019):
# ~45,000 transactions at a major U.S. electronics retailer, 1998-2004; across electronics an extended warranty cost
# 24% of the product's price; TVs failed 5-8% of the time in the warranty period (Consumer Reports data); when the
# actual failure rate was 5%, buyers behaved as if it was 13%; the authors estimate TV warranty profit margins as high
# as 62% to 73%.
MARGIN_LOW, MARGIN_HIGH = 62, 73
WARRANTY_PRICE_SHARE = 24
FAIL_LOW, FAIL_HIGH = 5, 8
REAL_RISK, FELT_RISK = 5, 13
STUDY_SALES = 45_000
# Consumer Reports, "3 questions to ask yourself before opting for an extended warranty" (Nov 27, 2026, syndicated on
# News4JAX): "on average, extended warranties cost $126 for large appliances and $21 for small appliances"; "Some card
# issuers offer warranties on big ticket purchases."
CR_LARGE, CR_SMALL = 126, 21
# FTC consumer advice, "Warranties" (consumer.ftc.gov): extended warranties and service contracts "cost extra" and
# "your warranty may cover the same repairs for the same time."

# ---------------------------------------------------------------- checks behind spoken / shown claims
assert MARGIN_HIGH == 73 and MARGIN_LOW < MARGIN_HIGH                    # "up to seventy three percent"
assert round(WARRANTY_PRICE_SHARE / 100 * 4) == 1                        # 24% ~ "about a quarter"
assert REAL_RISK == FAIL_LOW and FELT_RISK == 13                         # "five percent ... acted like thirteen"
assert round(FELT_RISK / REAL_RISK, 1) == 2.6                            # description: "more than twice"
assert CR_LARGE == 126 and CR_SMALL == 21                                # "one hundred twenty six dollars"
# ======================================================================== end of the old spec's block

# ---------------------------------------------------------------- from the old spec's own source comments / text
STUDY_Y0, STUDY_Y1 = 1998, 2004    # comment: "~45,000 transactions at a major U.S. electronics retailer, 1998-2004"
STUDY_YEAR = 2019                  # comment: Abito & Salant (2019), Review of Economic Studies 86(6)
CR_DATE = "NOV 27, 2026"           # comment: Consumer Reports (Nov 27, 2026)
PER = 100                          # the card spread: one card per percentage point ("5 in 100" = 5%)
FEAR_EXTRA = FELT_RISK - REAL_RISK # 8 more cards lit by the ball than really break
assert STUDY_Y1 - STUDY_Y0 == 6 and STUDY_YEAR == 2019
assert FEAR_EXTRA == 8 and REAL_RISK + FEAR_EXTRA == FELT_RISK and FELT_RISK < PER
assert FELT_RISK / REAL_RISK > 2                                        # "more than twice as high"
assert FAIL_HIGH - FAIL_LOW == 3 and FAIL_HIGH < FELT_RISK               # even the worst real rate is far under 13
PROFIT_MIN_SHARE = MARGIN_LOW / 100                                      # the margin bar: the gold part, 62..73 %
PROFIT_MAX_SHARE = MARGIN_HIGH / 100
assert 0.6 < PROFIT_MIN_SHARE < PROFIT_MAX_SHARE < 0.75                  # "most of the price is profit"
CR_RATIO = CR_LARGE / CR_SMALL                                           # bar heights on one scale
assert 5.9 < CR_RATIO < 6.1

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert MARGIN_HIGH == 73                         # lines 1, 7 "up to seventy-three percent"
assert STUDY_SALES == 45_000                     # line 2 "about forty-five thousand (sales of electronics)"
assert round(WARRANTY_PRICE_SHARE / 100 * 4) == 1   # line 3 "about a quarter (to the price)"
assert (FAIL_LOW, FAIL_HIGH) == (5, 8)           # line 4 "five to eight percent of the time"
assert (REAL_RISK, FELT_RISK) == (5, 13)         # line 5 "real risk: five percent; buyers acted like thirteen"
assert CR_LARGE == 126                           # line 8 "one hundred twenty-six dollars"


# ---------------------------------------------------------------- what the film puts on screen
def pct(v):
    return f"{v}%"


MARGIN_TXT = pct(MARGIN_HIGH)                                    # "73%"
RANGE_TXT = f"{MARGIN_LOW}\u2013{MARGIN_HIGH}%"                  # "62–73%"
LOW_TXT, HIGH_TXT = pct(MARGIN_LOW), pct(MARGIN_HIGH)            # bar ticks "62%", "73%"
SALES_TXT = f"{STUDY_SALES:,}"                                   # "45,000"
SHARE_TXT = pct(WARRANTY_PRICE_SHARE)                            # "24%"
QUARTER_TXT = "\u2248 \u00bc"                                    # "≈ ¼" (the old spec's "about a quarter")
FAIL_TXT = f"{FAIL_LOW}\u2013{FAIL_HIGH}%"                       # "5–8%"
REAL_TXT, FELT_TXT = pct(REAL_RISK), pct(FELT_RISK)              # "5%", "13%"
REAL_N_TXT = f"{REAL_RISK} IN {PER}"                             # "5 IN 100"
FELT_N_TXT = f"{FELT_RISK} IN {PER}"                             # "13 IN 100"
TIMES_TXT = f"{FELT_RISK / REAL_RISK:.1f}\u00d7 THE REAL RISK"   # "2.6× THE REAL RISK"
LARGE_TXT, SMALL_TXT = f"${CR_LARGE}", f"${CR_SMALL}"            # "$126", "$21"
YEARS_TXT = f"{STUDY_Y0}\u2013{STUDY_Y1}"                        # "1998–2004"
STUDY_TXT = f"STUDY: {YEARS_TXT} SALES"                          # the brief's small honesty line

# A: frame 0 (the old spec's hook "TV warranties: estimated profit up to 73%. Who keeps it?")
A_HEAD_TXT = "TV WARRANTIES"
A_UPTO_TXT = "UP TO"
A_LABEL_TXT = "ESTIMATED PROFIT MARGIN"
A_SRC_TXT = f"ONE RETAILER \u00b7 {STUDY_TXT}"
A_Q_TXT = ("WHO KEEPS", "THE PROFIT?")
# S: line 2 (the study)
S_HEAD_TXT = "ONE STUDY TRACKED"
S_PRE_TXT = "ABOUT"
S_UNIT_TXT = "SALES"
S_SUB_TXT = "AT ONE BIG U.S. ELECTRONICS RETAILER"
S_SRC_TXT = f"ABITO & SALANT \u00b7 REVIEW OF ECONOMIC STUDIES ({STUDY_YEAR})"
S_NOTE_TXT = "TICKETS: AN ILLUSTRATION, NOT A COUNT"
# Q: line 3 (the old spec's stat "24% / warranty price vs product price / big U.S. electronics chain, 1998-2004")
Q_HEAD_TXT = "ACROSS ELECTRONICS"
Q_PROD_TXT = "THE PRODUCT'S PRICE"
Q_WAR_TXT = "THE WARRANTY"
Q_SUB_TXT = f"ONE SCALE \u00b7 {STUDY_TXT}"
# G: lines 4-6 (the old spec's bars "Chance the TV breaks (%)": Real 5, Felt like 13)
G_HEAD_TXT = f"EVERY {PER} TVs SOLD"
G_FAIL_SUB_TXT = "BROKE IN THE WARRANTY PERIOD"
G_FAIL_SRC_TXT = "CONSUMER REPORTS DATA, IN THE STUDY"
G_REAL_TXT = "REAL RISK"
G_FELT_TXT = "FELT LIKE"
G_CATCH_TXT = "THE CATCH"
G_FEAR_TXT = "FEAR"
G_REPAIR_TXT = "REPAIRS"
G_NOTE_TXT = f"1 CARD = 1 TV IN {PER}"
# M: line 7 (the old spec's hook card "73% / est. profit margin, TV warranties (study)")
M_HEAD_TXT = "THE WARRANTY'S PRICE"
M_PROFIT_TXT = "EST. PROFIT"
M_REST_TXT = "REPAIRS & COSTS"
M_LABEL_TXT = "ESTIMATED MARGIN, TV WARRANTIES"
M_STORE_TXT = "THE STORE"
M_NOTE_TXT = f"{STUDY_TXT} \u00b7 TODAY'S MARGINS MAY DIFFER"
# CR: line 8 (the old spec's compare "Average warranty cost (CR)": Large appliance $126, Small appliance $21)
CR_HEAD_TXT = "AVERAGE EXTENDED WARRANTY"
CR_LARGE_LAB_TXT = "LARGE APPLIANCES"
CR_SMALL_LAB_TXT = "SMALL APPLIANCES"
CR_SRC_TXT = f"CONSUMER REPORTS \u00b7 {CR_DATE}"
# FTC: line 9 (the old spec's "FTC: check the warranty you already have")
FTC_MAKER_TXT = "THE MAKER'S WARRANTY"
FTC_MAKER_SUB_TXT = "COMES WITH IT"
FTC_EXT_TXT = "EXTENDED WARRANTY"
FTC_EXT_SUB_TXT = "COSTS EXTRA"
FTC_QUOTE_TXT = ("\u201cYOUR WARRANTY MAY COVER THE SAME", "REPAIRS FOR THE SAME TIME.\u201d")
FTC_SRC_TXT = "FTC CONSUMER ADVICE, WARRANTIES"
# FUND: line 10 (the old spec's lesson "Skip the warranty. / Fund your own repairs.")
FUND_TXT = "REPAIR FUND"
FUND_SUB_TXT = "YOUR OWN"
SKIP_TXT = "SKIP"
USUALLY_TXT = "USUALLY"
# CARD: line 11 (the old spec's "Some cards add warranty cover: read the terms")
CARD_HEAD_TXT = "CHECK YOUR CARD'S BENEFITS"
CARD_SUB_TXT = "SOME ISSUERS COVER BIG PURCHASES"
CARD_TERMS_TXT = "READ THE TERMS \u00b7 CONSUMER REPORTS"
CARD_FACE_TXT = "YOUR CARD"
# FAIR: line 12 (fairness, "usually" not "always"; the old description's smartphone exception)
FAIR_HEAD_TXT = "THE EXCEPTION"
FAIR_L1_TXT = "A REPAIR YOU"
FAIR_L2_TXT = "COULDN'T COVER?"
FAIR_L3_TXT = "A WARRANTY CAN HELP"
FAIR_PHONE_TXT = "CR: SMARTPHONES TOO (THEY GO EVERYWHERE)"
# frame furniture
DISCLAIMER_TXT = "Sources: Abito & Salant (2019), Consumer Reports, FTC \u00b7 see description"   # the old spec's own

assert MARGIN_TXT == "73%" and RANGE_TXT == "62\u201373%" and SALES_TXT == "45,000" and SHARE_TXT == "24%"
assert FAIL_TXT == "5\u20138%" and REAL_TXT == "5%" and FELT_TXT == "13%" and LARGE_TXT == "$126" and SMALL_TXT == "$21"
assert REAL_N_TXT == "5 IN 100" and FELT_N_TXT == "13 IN 100" and TIMES_TXT == "2.6\u00d7 THE REAL RISK"
assert YEARS_TXT == "1998\u20132004" and STUDY_TXT == "STUDY: 1998\u20132004 SALES" and LOW_TXT == "62%" and HIGH_TXT == "73%"
assert S_SRC_TXT.endswith("(2019)") and CR_SRC_TXT == "CONSUMER REPORTS \u00b7 NOV 27, 2026"
assert DISCLAIMER_TXT == "Sources: Abito & Salant (2019), Consumer Reports, FTC \u00b7 see description"
assert " ".join(FTC_QUOTE_TXT).lower().strip("\u201c\u201d.") == "your warranty may cover the same repairs for the same time"
_screen = " ".join(v for k, v in dict(globals()).items() if k.endswith("_TXT") and isinstance(v, str)).upper()
for _name in ("BEST BUY", "VISA", "MASTERCARD", "AMEX", "AMERICAN EXPRESS", "GEEK SQUAD", "SQUARETRADE", "ALWAYS",
              "GUARANTEE"):
    assert _name not in _screen, _name                                  # no retailer / brand / issuer; "usually", not "always"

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
        _all = " ".join(l["spoken"] for l in _lines).lower()
        assert "always" not in _all and "usually" in _all                       # "usually", not "always"
        assert "one study estimated" in _all                                    # the brief's hedge, spoken

if __name__ == "__main__":
    print(f"margin up to {MARGIN_HIGH}%, price share {WARRANTY_PRICE_SHARE}%, risk {REAL_RISK}% felt as {FELT_RISK}%")
    print("on screen:", MARGIN_TXT, RANGE_TXT, SALES_TXT, SHARE_TXT, FAIL_TXT, REAL_TXT, FELT_TXT, LARGE_TXT, SMALL_TXT,
          YEARS_TXT, TIMES_TXT)
