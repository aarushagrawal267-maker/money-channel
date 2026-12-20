"""L022_compounding: every figure the film may show or say.

REMAKE of L002_compounding (owner order, 15 Dec 2026: no new research). The constants, the two helpers fv() / path(),
every assert and every source comment below are copied from pipeline/specs/L002_compounding.py; nothing is added.
Importing this module re-runs the asserts. The *_LABEL / SRC_* strings go on screen next to their figure.

Old spec header (verbatim):
    Long-form L002: compound interest and the 4 levers (amount, rate, time, leaks).
    Every number below is computed here. Returns are ASSUMPTIONS for illustration (7% a year nominal),
    not forecasts. Monthly contributions are made at the end of each month and grow at the monthly
    rate equivalent to the stated yearly rate, so "7% a year" means exactly 7% per year.
    Only one sourced figure: S&P 500 total return in 2008 (Damodaran, NYU Stern; -36.55%).

Old spec description (verbatim, the assumptions and the source):
    Assumptions: all returns are illustrations, not forecasts. 7% a year before fees unless stated (other rates shown
    for comparison), monthly contributions at the end of each month, 3% yearly inflation, fees modelled as a reduction
    in the yearly return, no taxes in the examples. Real investments go up and down and can lose money.
    Tax-advantaged account rules vary by country.
    Source: S&P 500 total return in 2008 (-36.55%, dividends included): Damodaran, NYU Stern, Historical Returns on
    Stocks, Bonds and Bills: https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histretSP.html
"""
import math

# ================================================================ verbatim from pipeline/specs/L002_compounding.py
R = 0.07            # assumed yearly return
INFL = 0.03         # assumed yearly inflation
P, YEARS = 300, 30  # monthly base case


def fv(monthly, rate, years, step=0.0):
    """Value of `monthly` invested at each month-end for `years`; `step` raises it yearly."""
    i = (1 + rate) ** (1 / 12) - 1
    b = 0.0
    for y in range(years):
        for _ in range(12):
            b = b * (1 + i) + monthly * (1 + step) ** y
    return b


def path(monthly, rate, start_age, first_age=25, last_age=65):
    """Balance at each age from first_age..last_age, investing from start_age."""
    return [fv(monthly, rate, age - start_age) if age > start_age else 0.0
            for age in range(first_age, last_age + 1)]


def K(v):
    return f"${v / 1e3:.0f}K"


# ---------------------------------------------------------------- hook: Maya vs Sam
maya_in, sam_in = 200 * 12 * 40, 400 * 12 * 20
maya, sam = fv(200, R, 40), fv(400, R, 20)
assert maya_in == sam_in == 96_000                     # "ninety-six thousand dollars" each
assert 490e3 < maya < 500e3                             # "almost half a million"
assert 200e3 < sam < 205e3                              # "about two hundred thousand"
assert 2.4 < maya / sam < 2.5                           # "almost two and a half times as much"
ages = list(range(25, 66))
maya_path, sam_path = path(200, R, 25), path(400, R, 45)
assert abs(maya_path[-1] - maya) < 1 and abs(sam_path[-1] - sam) < 1
maya_first10 = fv(200, R, 10) * (1 + R) ** 30          # Maya's first 10 years of deposits, at 65
assert 200 * 12 * 10 == 24_000                          # "just twenty-four thousand dollars"
assert 0.5 < maya_first10 / maya < 0.55                 # "more than half of her final balance"

# ---------------------------------------------------------------- ch1: $10,000 year by year
L0 = 10_000


def bal(y):
    return L0 * (1 + R) ** y


assert round(bal(1) - L0) == 700                        # "seven hundred dollars"
assert round(bal(2) - bal(1)) == 749                    # "seven hundred and forty-nine"
assert round(bal(2) - bal(1) - 700) == 49               # "that extra forty-nine"
int30 = bal(30) - bal(29)
assert 4950 < int30 < 5000                              # "almost five thousand dollars in a single year"
simple30 = L0 + 30 * L0 * R
assert round(simple30) == 31_000                              # "thirty-one thousand dollars"
assert 76e3 < bal(30) < 76.5e3                          # "about seventy-six thousand"
assert bal(30) / simple30 > 2                           # "more than double"
yb_rows = [[str(y), f"${bal(y - 1):,.0f}", f"${bal(y) - bal(y - 1):,.0f}", f"${bal(y):,.0f}"]
           for y in (1, 2, 3, 10, 20, 30)]

# ---------------------------------------------------------------- ch2: amount
base = fv(P, R, YEARS)
base_in = P * 12 * YEARS
growth_share = (base - base_in) / base
assert base_in == 108_000                               # "one hundred and eight thousand dollars"
assert 350e3 < base < 352e3                             # "about three hundred and fifty thousand"
assert 0.68 < growth_share < 0.71                       # "about seventy percent ... is growth"
f100, f500 = fv(100, R, YEARS), fv(500, R, YEARS)
assert 116e3 < f100 < 118e3                             # "about one hundred and seventeen thousand"
assert 584e3 < f500 < 586e3                             # "about five hundred and eighty-five thousand"
assert abs(fv(600, R, YEARS) / base - 2) < 1e-9         # "double what you put in, double the result"
stepup = fv(P, R, YEARS, step=0.03)
stepup_in = sum(P * 12 * 1.03 ** y for y in range(YEARS))
assert 475e3 < stepup < 485e3                           # "about four hundred and eighty thousand"

# ---------------------------------------------------------------- ch3: rate
f3, f5, f7, f9 = (fv(P, r, YEARS) for r in (0.03, 0.05, 0.07, 0.09))
assert 173e3 < f3 < 175e3                               # "about one hundred and seventy-four thousand"
assert 244e3 < f5 < 246e3                               # "about two hundred and forty-five thousand"
assert 350e3 < f7 < 352e3                               # "three hundred and fifty-one thousand"
assert f9 > 500e3                                       # "over half a million"
assert 155e3 < f9 - f7 < 165e3                          # "about one hundred and sixty thousand dollars"
assert 0.43 < (f9 - f7) / f7 < 0.5                      # "grows by almost half"
SP500_2008 = -0.3655                                    # Damodaran, S&P 500 incl. dividends, 2008
assert -0.38 < SP500_2008 < -1 / 3                      # "lost over a third ... about thirty-seven percent"
up, down = L0 * 1.5, L0 * 1.5 * 0.5
assert (0.5 + -0.5) / 2 == 0 and down == 7_500          # "average is zero ... seven thousand five hundred"
wild_avg = (0.40 + -0.20) / 2
wild_geo = math.sqrt(1.40 * 0.80) - 1
assert abs(wild_avg - 0.10) < 1e-12                     # "averages ten percent a year"
assert 0.0575 < wild_geo < 0.0585 and wild_geo < R      # "about five point eight percent, less than seven"


# ---------------------------------------------------------------- ch4: time
def dbl(r):
    return math.log(2) / math.log(1 + r)


assert abs(dbl(0.03) - 72 / 3) < 0.6                    # "about every twenty-four years"
assert abs(dbl(0.07) - 10) < 0.3 and 10 < 72 / 7 < 10.5 # "about every ten"
assert abs(dbl(0.09) - 72 / 9) < 0.1                    # "about every eight"
d35, d45, d55, d65 = (bal(a - 25) for a in (35, 45, 55, 65))
assert 19.5e3 < d35 < 20e3                              # "about twenty thousand"
assert 38.5e3 < d45 < 39e3                              # "about thirty-nine thousand"
assert 76e3 < d55 < 76.5e3                              # "seventy-six thousand"
assert 149e3 < d65 < 150e3                              # "almost one hundred and fifty thousand"
gains = [d35 - L0, d45 - d35, d55 - d45, d65 - d55]
assert gains[3] > gains[0] + gains[1] + gains[2]        # "last decade adds more than the first three combined"
s25, s35, s45 = fv(P, R, 40), fv(P, R, 30), fv(P, R, 20)
assert 740e3 < s25 < 745e3                              # "about seven hundred and forty thousand"
assert 350e3 < s35 < 352e3                              # "about three hundred and fifty thousand"
assert 150e3 < s45 < 155e3                              # "about one hundred and fifty thousand"
assert P * 12 * 10 == 36_000                            # "only thirty-six thousand dollars in contributions"
assert s35 / s25 < 0.5                                  # "cuts your ending balance by more than half"
assert 385e3 < s25 - s35 < 395e3                        # "nearly four hundred thousand dollars"

# ---------------------------------------------------------------- ch5: leaks
fee01, fee1, fee2 = fv(P, R - 0.001, YEARS), fv(P, R - 0.01, YEARS), fv(P, R - 0.02, YEARS)
assert 343e3 < fee01 < 345e3                            # "about three hundred and forty-four thousand"
assert 291e3 < fee1 < 293e3                             # "about two hundred and ninety-two thousand"
assert 244e3 < fee2 < 246e3                             # "just two hundred and forty-five thousand"
fee_lost = base - fee1
fee_share = fee_lost / base
assert 0.16 < fee_share < 0.175                         # "about one sixth of your final balance"
assert 57e3 < fee_lost < 60e3                           # "almost sixty thousand dollars"
assert abs(dbl(INFL) - 24) < 0.6                        # "prices roughly double every twenty-four years"
infl_years = list(range(0, 31, 5))
buys = [100 / (1 + INFL) ** y for y in infl_years]
assert 41 < buys[-1] < 42                               # "$100 buys about $41 of today's stuff"
base_real = base / (1 + INFL) ** YEARS
assert 144e3 < base_real < 146e3                        # "about one hundred and forty-five thousand"
real_net = (1 + R - 0.01) / (1 + INFL) - 1
assert 0.028 < real_net < 0.031                         # "roughly three percent a year"

# ---------------------------------------------------------------- ch6: which lever wins
dbl_amt = fv(2 * P, R, YEARS)
assert 700e3 < dbl_amt < 705e3                          # "about seven hundred thousand"
assert s25 > dbl_amt                                    # "ten extra years beats doubling the amount"
assert P * 12 * 40 - base_in == 36_000                  # "thirty-six thousand dollars more"
assert 2 * P * 12 * YEARS - base_in == 108_000          # "one hundred and eight thousand more"
assert 505e3 < f9 < 515e3                               # "about five hundred and ten thousand"
# ================================================================ end of the verbatim block

# ---------------------------------------------------------------- film-only checks (arithmetic on the figures above; no new data)
BLOCK = 1_000                                   # the film's unit: ONE SNOW BLOCK = $1,000 (white = deposits, orange = growth)
MAYA_BLOCKS, SAM_BLOCKS, IN_BLOCKS = round(maya / BLOCK), round(sam / BLOCK), maya_in // BLOCK
assert (MAYA_BLOCKS, SAM_BLOCKS, IN_BLOCKS) == (494, 203, 96)
assert K(maya) == "$494K" and K(sam) == "$203K" and f"{maya / sam:.1f}" == "2.4"      # shown $494K / $203K / 2.4x
MAYA_PLAN = dict(monthly=200, start=25, years=40)                                     # "two hundred a month, from 25"
SAM_PLAN = dict(monthly=400, start=45, years=20)                                      # "four hundred a month, from 45"
assert MAYA_PLAN["start"] + MAYA_PLAN["years"] == SAM_PLAN["start"] + SAM_PLAN["years"] == 65
assert MAYA_PLAN["monthly"] * 12 * MAYA_PLAN["years"] == SAM_PLAN["monthly"] * 12 * SAM_PLAN["years"] == maya_in
assert SAM_PLAN["monthly"] == 2 * MAYA_PLAN["monthly"]                                # "Sam saved twice as hard"
assert round(maya_first10 / maya * 100) == 53 and K(maya_first10) == "$260K"          # "more than half" (53%)
YEAR1, YEAR2 = round(bal(1) - L0), round(bal(2) - bal(1))                             # $700, $749
EXTRA49 = YEAR2 - YEAR1
assert (YEAR1, YEAR2, EXTRA49) == (700, 749, 49) and round(bal(1)) == 10_700
assert round(R * 700) == 49                                                           # the $49 is 7% of the first $700
assert round(int30) == 4_980                                                          # shown $4,980 ("almost five thousand")
assert round(bal(30)) == 76_123 and K(bal(30)) == "$76K" and f"{bal(30) / simple30:.1f}" == "2.5"   # $76,123 vs $31,000
growth_per_year = [bal(y) - bal(y - 1) for y in range(1, 31)]                         # ch1 F: each year's growth
assert all(b > a for a, b in zip(growth_per_year, growth_per_year[1:]))              # it grows every single year
BASE_BLOCKS, BASE_IN_BLOCKS = round(base / BLOCK), base_in // BLOCK
assert (BASE_BLOCKS, BASE_IN_BLOCKS) == (351, 108) and round(growth_share * 100) == 69   # 351 blocks, 108 white (69%: "about 70")
assert K(base) == "$351K" and K(f100) == "$117K" and K(f500) == "$585K" and K(stepup) == "$481K"
assert round(stepup_in) == 171_271                                                    # (raised 3% a year: you put in $171,271)
assert [K(v) for v in (f3, f5, f7, f9)] == ["$174K", "$245K", "$351K", "$511K"]
assert K(f9 - f7) == "$160K" and round((f9 - f7) / f7 * 100) == 46                    # "+$160K", "+46%" ("almost half")
assert f"{abs(SP500_2008) * 100:.2f}" == "36.55"                                      # shown −36.55% (sourced)
assert up == 15_000 and down == 7_500                                                 # $10,000 -> $15,000 -> $7,500
assert f"{wild_geo * 100:.1f}" == "5.8"                                               # "about 5.8%"
DOUBLE_72 = {3: 72 / 3, 7: 72 / 7, 9: 72 / 9}                                         # Rule of 72: 24, ~10, 8 years
assert DOUBLE_72[3] == 24 and round(DOUBLE_72[7]) == 10 and DOUBLE_72[9] == 8
assert [K(v) for v in (d35, d45, d55, d65)] == ["$20K", "$39K", "$76K", "$150K"]
assert [f"+${g / 1e3:.1f}K" for g in gains] == ["+$9.7K", "+$19.0K", "+$37.4K", "+$73.6K"]
assert K(sum(gains[:3])) == "$66K"                                                    # the first three decades combined
assert [K(v) for v in (s25, s35, s45)] == ["$741K", "$351K", "$152K"]
START_IN = {25: P * 12 * 40, 35: P * 12 * 30, 45: P * 12 * 20}                        # deposits until 65
assert START_IN == {25: 144_000, 35: 108_000, 45: 72_000}
assert K(s25 - s35) == "$391K" and round(s35 / s25 * 100) == 47                       # "nearly $400K", "more than half"
assert [K(v) for v in (fee01, fee1, fee2)] == ["$344K", "$292K", "$245K"]
assert K(fee_lost) == "$58K" and round(fee_share * 100) == 17                         # "almost $60K", "about one sixth"
assert round(fee2) == round(f5)                                                       # a 2% fee on 7% = the 5% result
assert f"{buys[-1]:.0f}" == "41" and K(base_real) == "$145K" and f"{real_net * 100:.1f}" == "2.9"
assert K(dbl_amt) == "$702K"                                                          # "about seven hundred thousand"
LEVER_TEST = [("A 1% FEE", fee1), ("+2 POINTS OF RETURN", f9), ("DOUBLE THE AMOUNT", dbl_amt),
              ("START 10 YEARS EARLIER", s25)]                                        # ch6, in the order spoken
assert [v for _, v in LEVER_TEST] == sorted(v for _, v in LEVER_TEST)                # lowest -> highest, time last
EXTRA_IN = {"time": P * 12 * 40 - base_in, "amount": 2 * P * 12 * YEARS - base_in}  # $36,000 vs $108,000 more put in
assert EXTRA_IN == {"time": 36_000, "amount": 108_000}

# ---------------------------------------------------------------- stage 2 (chapters 2-3): rounded and block forms of the figures above
BASE_GROWTH_BLOCKS = BASE_BLOCKS - BASE_IN_BLOCKS                                     # ch2 C: the orange part of the 351 pile
assert BASE_GROWTH_BLOCKS == 243 and K(base - base_in) == "$243K"
assert round((1 - growth_share) * 100) == 31                                          # your own money: 31% ("the smaller slice")
assert K(base_in) == "$108K" and K(stepup_in) == "$171K"                              # ch2 E: put in, flat vs raised 3% a year
AMOUNTS = {100: f100, 300: base, 500: f500, 600: dbl_amt}                             # ch2 D: monthly amount -> value after 30 years
assert all(abs(v / m - base / P) < 1e-6 for m, v in AMOUNTS.items())                 # one straight line through zero
assert abs(dbl_amt - 2 * base) < 1e-6 and K(2 * base) == "$702K"                     # 2x in = 2x out
RAISE_STEPS = [1.03 ** y for y in range(YEARS)]                                       # ch2 E: the monthly amount by year (x $300)
assert abs(sum(P * 12 * k for k in RAISE_STEPS) - stepup_in) < 1e-6
RATES = [(3, f3), (5, f5), (7, f7), (9, f9)]                                          # ch3 B: $300 a month for 30 years
RATE_BLOCKS = [round(v / BLOCK) for _, v in RATES]
assert RATE_BLOCKS == [174, 245, 351, 511] and RATE_BLOCKS[3] - RATE_BLOCKS[2] == 160 == round((f9 - f7) / BLOCK)
assert all(v > base_in for _, v in RATES)                                             # every column holds the same 108 white blocks
SP_2008 = f"−{abs(SP500_2008) * 100:.2f}%"                                            # ch3 C (sourced: SRC_SP)
assert SP_2008 == "−36.55%" and abs(SP500_2008) > 1 / 3                              # "over a third"
SWING = 50                                                                            # ch3 D: rise 50%, then fall 50%
assert up == L0 * (1 + SWING / 100) and down == up * (1 - SWING / 100) and (SWING - SWING) / 2 == 0   # average 0%
UPDOWN = [(L0, "START"), (up, f"+{SWING}%"), (down, f"THEN −{SWING}%")]               # $10,000 -> $15,000 -> $7,500
assert (up - L0, up - down) == (5_000, 7_500) and down < L0
RAISE = 0.03                                                                          # ch2 E: the amount raised 3% a year
assert abs(fv(P, R, YEARS, step=RAISE) - stepup) < 1e-6 and all(abs(k - (1 + RAISE) ** y) < 1e-12 for y, k in enumerate(RAISE_STEPS))
POINTS = RATES[3][0] - RATES[2][0]                                                    # ch3: 7% -> 9% = 2 points
assert POINTS == 2 and RATES[2][1] == f7 and RATES[3][1] == f9

# The payoff of each chapter, written on the trail sign at the bend where the chapter ends (scene.py; the finale reads
# them top to bottom). Strings only from the figures above.
PAYOFF = {
    1: ("INTEREST ON INTEREST", f"{K(bal(30))} VS {K(simple30)}"),          # compound vs simple, $10,000 for 30 years
    2: ("THE AMOUNT", "2× IN = 2× OUT"),                                     # a straight line
    3: ("THE RATE", f"+2 POINTS = +{K(f9 - f7)}"),                           # 7% -> 9%
    4: ("TIME", f"10 YEARS LATE = −{K(s25 - s35)}"),                        # start at 35 instead of 25
    5: ("THE LEAKS", f"1% FEE = −{K(fee_lost)}"),                           # $300 a month, 30 years
    6: ("WHICH LEVER WINS", "TIME"),
}
assert PAYOFF[1][1] == "$76K VS $31K" and PAYOFF[3][1] == "+2 POINTS = +$160K"

# ---------------------------------------------------------------- on-screen labels (date / source / assumption of each figure)
ASSUMED = "ASSUMED 7% A YEAR · AN EXAMPLE, NOT A PROMISE"
DISCLAIMER = "ILLUSTRATIONS · ASSUMED RETURNS · NOT INVESTMENT ADVICE"                # the old spec's on-screen disclaimer
MONTHLY_NOTE = "DEPOSITS AT EACH MONTH-END · NO FEES, NO TAXES"
SRC_SP = "DAMODARAN, NYU STERN · S&P 500 TOTAL RETURN, 2008, DIVIDENDS INCLUDED"
EXAMPLE = "AN EXAMPLE"
INFL_NOTE = "ASSUMED 3% INFLATION A YEAR"
UNIT = "ONE BLOCK = $1,000"
RATES_NOTE = "ASSUMED RATES · EXAMPLES, NOT PROMISES"                                 # ch3 B (several assumed rates)
ILLUSTRATION = "ILLUSTRATION, NOT REAL DATA"                                          # ch3 C (made-up lines)

# ---------------------------------------------------------------- stage 3 (chapters 4-5): arithmetic on the figures above
# ch4 B: the Rule of 72 over the 40 years from 25 to 65: a doubling mark every 72 / rate years
HORIZON = 65 - 25
DOUBLE_MARKS = {r: [k * d for k in range(1, 10) if k * d <= HORIZON + 1e-9] for r, d in DOUBLE_72.items()}
assert {r: len(v) for r, v in DOUBLE_MARKS.items()} == {3: 1, 7: 3, 9: 5}       # 24 | ~10, ~21, ~31 | 8, 16, 24, 32, 40
assert [f"{d:.0f}" for d in (DOUBLE_72[3], DOUBLE_72[7], DOUBLE_72[9])] == ["24", "10", "8"]
# ch4 C: $10,000 once at 25 as blocks: 10 white + each decade's growth (10, 19, 37, 74 blocks)
DECADE_AGES = [25, 35, 45, 55, 65]
DECADE_BLOCKS = [round(g / BLOCK) for g in gains]
assert DECADE_BLOCKS == [10, 19, 37, 74] and L0 // BLOCK == 10
assert [L0 // BLOCK + sum(DECADE_BLOCKS[:k]) for k in range(1, 5)] == [round(v / BLOCK) for v in (d35, d45, d55, d65)] == [20, 39, 76, 150]
assert sum(DECADE_BLOCKS[:3]) == 66 < DECADE_BLOCKS[3]                               # the last decade > the first three
GAIN_LABELS = [f"+${g / 1e3:.1f}K" for g in gains]                                     # +$9.7K +$19.0K +$37.4K +$73.6K
assert GAIN_LABELS[3] == "+$73.6K" and K(sum(gains[:3])) == "$66K"
# ch4 D: $300 a month until 65, from 25 / 35 / 45: the balance at every age (the ball's AREA = the balance)
START_PATHS = {a: path(P, R, a) for a in (25, 35, 45)}
START_END = {25: s25, 35: s35, 45: s45}
assert all(abs(START_PATHS[a][-1] - START_END[a]) < 1 for a in START_PATHS)
assert [K(START_END[a]) for a in (25, 35, 45)] == ["$741K", "$351K", "$152K"] and [K(START_IN[a]) for a in (25, 35, 45)] == ["$144K", "$108K", "$72K"]
# ch4 E: waiting ten years: 36 white blocks saved vs 390 blocks of the result lost (741 -> 351)
S25_BLOCKS, S35_BLOCKS = round(s25 / BLOCK), round(s35 / BLOCK)
WAIT_SAVED_BLOCKS = (START_IN[25] - START_IN[35]) // BLOCK
assert (S25_BLOCKS, S35_BLOCKS, WAIT_SAVED_BLOCKS) == (741, 351, 36) and START_IN[25] // BLOCK == 144
assert S25_BLOCKS - S35_BLOCKS == 390 and K(s25 - s35) == "$391K"                    # (390.6K: the blocks round down)
# ch4 F: Maya's $494K by WHEN it went in: her deposits at 25-35 ($24,000) -> $260K; at 35-65 ($72,000) -> $234K
maya_rest = maya - maya_first10
assert abs(maya_rest - fv(200, R, 30)) < 1e-6                                         # the later deposits: 30 years of $200
MAYA_SPLIT = dict(early_in=200 * 12 * 10, early=round(maya_first10 / BLOCK), late_in=200 * 12 * 30,
                  late=MAYA_BLOCKS - round(maya_first10 / BLOCK))
assert MAYA_SPLIT == dict(early_in=24_000, early=260, late_in=72_000, late=234) and K(maya_rest) == "$234K"
assert MAYA_SPLIT["early_in"] + MAYA_SPLIT["late_in"] == maya_in
assert MAYA_SPLIT["early"] - 24 == 236 > MAYA_SPLIT["late"] - 72 == 162                # 24 early blocks grew more than 72 later
assert round(maya_first10 / maya * 100) == 53
# ch5 B: the fee bars (fees modelled as a lower yearly return)
FEES = [(0.0, base), (0.1, fee01), (1.0, fee1), (2.0, fee2)]
assert [K(v) for _, v in FEES] == ["$351K", "$344K", "$292K", "$245K"] and K(fee2) == K(f5)   # a 2% fee on 7% = the 5% result
# ch5 C: the 1% fee's share of the balance: 17%, about one sixth
assert abs(fee_share - 1 / 6) < 0.005 and round(fee_share * 100) == 17
# ch5 D: what $100 buys at 3% inflation (years 0, 5, ... 30); $351K -> $145K in today's dollars (blocks: 145 of 351)
assert [f"{b:.0f}" for b in (buys[0], buys[-1])] == ["100", "41"] and 72 / (INFL * 100) == 24
REAL_BLOCKS = round(base_real / BLOCK)
assert REAL_BLOCKS == 145 and BASE_BLOCKS - REAL_BLOCKS == 206
# ch5 E: tax-advantaged accounts: the old spec's examples, verbatim in caps ("US: 401(k) and IRA accounts", "UK: ISAs and
# pensions", "Canada: TFSA and RRSP", "Rules and limits vary by country"); no figures
TAX_EXAMPLES = [("US", "401(K) AND IRA"), ("UK", "ISAS AND PENSIONS"), ("CANADA", "TFSA AND RRSP")]
TAX_HEAD = "TAX-ADVANTAGED ACCOUNTS (EXAMPLES)"
# ch5 F: the leaks together: 7% - 1% fee = 6%, then 3% inflation: 1.06 / 1.03 - 1 = 2.9% real
NET_FEE = R - 0.01
assert abs(NET_FEE - 0.06) < 1e-12 and abs((1 + NET_FEE) / (1 + INFL) - 1 - real_net) < 1e-12
FEE_NOTE = "FEES MODELLED AS A LOWER YEARLY RETURN"                                   # the old spec's assumption

# ---------------------------------------------------------------- stage 4 (chapter 6 + finale): arithmetic on the figures above
# ch6 A: the base case = $300 a month for 30 years at 7 %, i.e. from age 35 to 65 (ch4 D's FROM 35 lane)
assert abs(base - START_END[35]) < 1e-6 and 35 + YEARS == 65 and K(base) == "$351K"
# ch6 B: change ONE lever of the base case, in the order spoken (lines 68-71): (lever no., label, value at 65, put in)
LEVER_ROWS = [(2, "9% A YEAR", f9, P * 12 * YEARS),                 # +2 points of return
              (1, f"${2 * P} A MONTH", dbl_amt, 2 * P * 12 * YEARS),  # double the monthly amount
              (3, "FROM AGE 25", s25, START_IN[25]),                   # start ten years earlier (40 years)
              (4, "1% A YEAR IN FEES", fee1, P * 12 * YEARS)]        # a 1% fee
assert [v for _, _, v, _ in LEVER_ROWS] == [f9, dbl_amt, s25, fee1] and sorted(v for _, v in LEVER_TEST) == sorted(
    v for _, _, v, _ in LEVER_ROWS)
assert [K(v) for _, _, v, _ in LEVER_ROWS] == ["$511K", "$702K", "$741K", "$292K"]
assert [i for _, _, _, i in LEVER_ROWS] == [108_000, 216_000, 144_000, 108_000] and RATES[3][0] == 9 and FEES[2][0] == 1.0
assert max(v for _, _, v, _ in LEVER_ROWS) == s25                                    # "time wins": the longest bar
assert K(base - fee1) == "$58K" and fee1 < base                                       # the fee bar ends short of the base
# ch6 C: what each win costs in extra deposits (blocks of $1,000): 36 vs 108; the bigger result anyway
EXTRA_BLOCKS = {k: v // BLOCK for k, v in EXTRA_IN.items()}
assert EXTRA_BLOCKS == {"time": 36, "amount": 108} and s25 > dbl_amt
assert START_IN[25] - base_in == EXTRA_IN["time"] and 2 * P * 12 * YEARS - base_in == EXTRA_IN["amount"]
# ch6 E: the hook's plans again (Maya $200 a month from 25, Sam $400 a month from 45): MAYA_PLAN / SAM_PLAN above
# finale: the payoff signs re-set big, short forms of facts.PAYOFF (the figure each sign ends on)
PAYOFF_BIG = {1: ("INTEREST ON INTEREST", PAYOFF[1][1]), 2: ("THE AMOUNT", PAYOFF[2][1]),
              3: ("THE RATE, +2 POINTS", f"+{K(f9 - f7)}"), 4: ("TIME, 10 YEARS LATE", f"−{K(s25 - s35)}"),
              5: ("THE LEAKS, A 1% FEE", f"−{K(fee_lost)}"), 6: ("WHICH LEVER WINS", PAYOFF[6][1])}
assert all(PAYOFF[c][1].endswith(PAYOFF_BIG[c][1]) for c in PAYOFF)                    # the same figures, shortened


if __name__ == "__main__":
    print(f"Maya {maya:,.0f} Sam {sam:,.0f} ratio {maya / sam:.2f} first10 {maya_first10 / maya:.0%}")
    print(f"base {base:,.0f} growth {growth_share:.1%} stepup {stepup:,.0f} rates {f3:,.0f} {f5:,.0f} {f9:,.0f}")
    print(f"start25 {s25:,.0f} start45 {s45:,.0f} fees {fee01:,.0f} {fee1:,.0f} {fee2:,.0f} "
          f"lost {fee_lost:,.0f} ({fee_share:.1%}) real {base_real:,.0f} realnet {real_net:.2%}")
    print("payoff:", PAYOFF)
