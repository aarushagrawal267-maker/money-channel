"""115_lego_comeback: every figure the film may say or show.

REMAKE of 065_lego_comeback (owner order, 15 Dec 2026: no new research). The sourced facts (LEGO Group Annual Report
2004; Federal Reserve G.5A annual average exchange rates; Knowledge@Wharton, Jul 18, 2012; NBC News/AP, Feb 15, 2006;
LEGO Group 2025 annual results, Mar 10, 2026), their source comments and the asserts are copied from
pipeline/specs/065_lego_comeback.py; nothing is added. Importing this module (or running it) re-runs the old checks.
The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to the computed values, so a
typo cannot reach the picture.

The pine boards on the pegboard are drawn to scale from these numbers: one board per year, its length proportional to
that year's revenue (2002 = the full board)."""

# ---------------------------------------------------------------- sourced facts (old spec 065, verbatim)
# LEGO Group Annual Report 2004 (published 2005; copy filed with the UN Global Compact), financial highlights (mDKK):
# revenue 2002 10,116 -> 2003 7,196 -> 2004 6,704 (toy business); net loss 2003 (935), 2004 (1,931).
# Text: "In 2004 the LEGO Group had to take radical new steps to tackle its most serious financial crisis to date";
# "efforts are again being concentrated on the Group's classic, core products - LEGO bricks"; "decided to sell off
# the LEGOLAND Parks"; "computer games and film production have been contracted out"; electronic games
# "transferred to licensed partners"; workforce reduced by approximately 1,000.
REV_2002, REV_2004 = 10_116e6, 6_704e6          # DKK
REV_2003 = 7_196e6                               # DKK (same table, old spec's source comment)
NET_LOSS_2003, NET_LOSS_2004 = 935e6, 1_931e6   # DKK
JOBS_CUT = 1_000                                 # "approximately 1,000" (same report)
QUOTE_CRISIS = ("In 2004 the LEGO Group had to take radical new steps to tackle its most serious financial crisis "
                "to date")
QUOTE_CRISIS_HI = "its most serious financial crisis to date"
QUOTE_CORE = "efforts are again being concentrated on the Group's classic, core products - LEGO bricks"
QUOTE_CORE_HI = "classic, core products"
# Federal Reserve G.5A, annual average exchange rates: DKK per USD 2004 = 5.9891 (release Jan 3, 2005);
# 2025 = 6.6137 (release Jan 5, 2026).
DKK_PER_USD_2004, DKK_PER_USD_2025 = 5.9891, 6.6137
# Knowledge@Wharton (July 18, 2012, "Innovation Almost Bankrupted LEGO"): by 2003 LEGO was "virtually out of cash";
# it sold a 70% stake in the LEGOLAND parks to Blackstone for $460 million. NBC News/AP (Feb 15, 2006): LEGO
# returned to profit in 2005 (net profit DKK 505 million) under CEO Joergen Vig Knudstorp; parks sold to Blackstone.
CASH_YEAR = 2003
PROFIT_BACK_YEAR = 2005
PARKS_STAKE = 0.70
PARKS_PRICE_USD = 460e6
NET_PROFIT_2005 = 505e6                          # DKK
CEO = "Jørgen Vig Knudstorp"
# LEGO Group 2025 annual results (Mar 10, 2026): revenue DKK 83.5 billion (83,530 m), net profit DKK 16.7 billion
# (16,710 m), "record results".
REV_2025, NET_PROFIT_2025 = 83_530e6, 16_710e6   # DKK

# ---------------------------------------------------------------- the old spec's checks (verbatim)
loss_2004_usd = NET_LOSS_2004 / DKK_PER_USD_2004
assert 320e6 < loss_2004_usd < 325e6, loss_2004_usd       # "over three hundred twenty million dollars"
drop = 1 - REV_2004 / REV_2002
assert 0.32 < drop < 0.35, drop                            # "fell by a third in two years" (2002 -> 2004)
assert NET_LOSS_2004 > NET_LOSS_2003 > 0                   # losses in both 2003 and 2004
assert PARKS_STAKE > 0.5                                   # "sold control of its LEGOLAND parks"
profit_2025_usd = NET_PROFIT_2025 / DKK_PER_USD_2025
assert 2.5e9 <= profit_2025_usd < 2.55e9, profit_2025_usd  # "about two and a half billion dollars"

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert 2004 - 2002 == 2                                    # line 2 "in two years" (2002 -> 2004)
assert round(PARKS_STAKE * 100) == 70                      # line 7 "seventy percent"
assert JOBS_CUT == 1_000                                   # line 8 "about a thousand jobs"
assert PROFIT_BACK_YEAR == 2005 and NET_PROFIT_2005 > 0    # line 10 "by two thousand five ... back in profit"
assert CASH_YEAR == 2003                                   # line 3 "by two thousand three"
assert QUOTE_CRISIS_HI in QUOTE_CRISIS and QUOTE_CORE_HI in QUOTE_CORE


def dkk_b(v, nd=1):
    return f"DKK {v / 1e9:.{nd}f}B"


def dkk_m(v):
    return f"DKK {v / 1e6:,.0f}M"


# ---------------------------------------------------------------- what the film puts on screen
LOSS04_TXT = f"−${loss_2004_usd / 1e6:.0f}M"              # "−$322M" (2004 net loss in dollars)
PROFIT25_TXT = f"+${profit_2025_usd / 1e9:.1f}B"           # "+$2.5B" (2025 net profit in dollars)
LOSS04_DKK_TXT = dkk_m(NET_LOSS_2004)                      # "DKK 1,931M"
LOSS03_DKK_TXT = dkk_m(NET_LOSS_2003)                      # "DKK 935M"
PROFIT25_DKK_TXT = dkk_b(NET_PROFIT_2025)                  # "DKK 16.7B"
REV25_DKK_TXT = dkk_b(REV_2025)                            # "DKK 83.5B"
PROFIT05_DKK_TXT = dkk_m(NET_PROFIT_2005)                  # "DKK 505M"
FX04_TXT = f"{LOSS04_DKK_TXT} ÷ {DKK_PER_USD_2004} = ${loss_2004_usd / 1e6:.0f}M"          # "DKK 1,931M ÷ 5.9891 = $322M"
FX25_TXT = f"DKK {NET_PROFIT_2025 / 1e6:,.0f}M ÷ {DKK_PER_USD_2025} = ${profit_2025_usd / 1e9:.2f}B"   # "... = $2.53B"
REV_YEARS = [2002, 2003, 2004]
REV_VALUES = [REV_2002, REV_2003, REV_2004]
REV_TXT = [dkk_b(v) for v in REV_VALUES]                   # "DKK 10.1B", "DKK 7.2B", "DKK 6.7B"
REV_FRAC = [v / REV_2002 for v in REV_VALUES]              # board lengths: 1.000, 0.711, 0.663
DROP_TXT = f"−{drop * 100:.0f}%"                           # "−34%" (2002 -> 2004)
STAKE_TXT = f"{PARKS_STAKE * 100:.0f}%"                    # "70%"
PARKS_PRICE_TXT = f"${PARKS_PRICE_USD / 1e6:.0f}M"         # "$460M"
JOBS_TXT = f"≈{JOBS_CUT:,} JOBS CUT"                       # "≈1,000 JOBS CUT"
YEAR05_TXT, YEAR25_TXT, YEAR04_TXT, YEAR03_TXT = "2005", "2025", "2004", "2003"
FX_NOTE_TXT = f"$ AT FED G.5A AVERAGE RATES: {DKK_PER_USD_2004} DKK/$ (2004) · {DKK_PER_USD_2025} (2025)"
DISCLAIMER_TXT = "LEGO ANNUAL REPORTS · NOT AFFILIATED · NOT FINANCIAL ADVICE"

assert LOSS04_TXT == "−$322M" and PROFIT25_TXT == "+$2.5B"
assert (LOSS04_DKK_TXT, LOSS03_DKK_TXT, PROFIT25_DKK_TXT, REV25_DKK_TXT, PROFIT05_DKK_TXT) == (
    "DKK 1,931M", "DKK 935M", "DKK 16.7B", "DKK 83.5B", "DKK 505M")
assert FX04_TXT == "DKK 1,931M ÷ 5.9891 = $322M" and FX25_TXT == "DKK 16,710M ÷ 6.6137 = $2.53B"
assert REV_TXT == ["DKK 10.1B", "DKK 7.2B", "DKK 6.7B"] and DROP_TXT == "−34%"
assert [round(f, 3) for f in REV_FRAC] == [1.0, 0.711, 0.663]
assert (STAKE_TXT, PARKS_PRICE_TXT, JOBS_TXT) == ("70%", "$460M", "≈1,000 JOBS CUT")
assert abs(drop - 1 / 3) < 0.01                            # "a third" (33.7%)

if __name__ == "__main__":
    print(f"2004 loss ${loss_2004_usd/1e6:.1f}M; revenue -{drop:.2%} 2002->2004; 2025 profit ${profit_2025_usd/1e9:.3f}B "
          f"(revenue ${REV_2025/DKK_PER_USD_2025/1e9:.1f}B)")
    print(LOSS04_TXT, PROFIT25_TXT, FX04_TXT, FX25_TXT, REV_TXT, DROP_TXT, STAKE_TXT, PARKS_PRICE_TXT, JOBS_TXT)
