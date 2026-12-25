"""L028_nike: every figure the film may show or say.

REMAKE of L015_nike ("How Phil Knight Built Nike, and Nearly Ran Out of Cash"; owner order, 15 Dec 2026: no new
research; owner order for this film, 25 Dec 2026: OLD RESEARCH ONLY). The old spec's docstring (every source comment
[K26] [K24] [K17] [NHS] [NSW] [NMS] [PAT] [IDCH] [AP81] [KGW] [SD] [CPX] [FOOL] [CNBC] and its "Left out" note) is kept
below, verbatim. Between the two ==== markers further down, lines 50-113 of pipeline/specs/L015_nike.py (its imports,
constants, derived values, every assert and its summary print) are copied VERBATIM: that is the MODEL BLOCK, which
later stages must never change. Then its LOOPS (as a record), SOURCES and DESCRIPTION, verbatim. Below them: film-only
checks (on-screen rounded forms, the units, labels, dates as the old spec states them): arithmetic on those same
figures, every one asserted. Importing this module re-runs every assert (and prints the old spec's summary line).
Later stages add their own blocks at the END, never inside an earlier block.

HONESTY NOTES (the old spec's; keep them on screen and in the description):
  - Nike's fiscal year ends May 31: "fiscal 2026" = the year to May 31, 2026. Dollar figures are NOT adjusted for
    inflation.
  - claims that rest only on Phil Knight's memoir Shoe Dog (the car-trunk sales, the borrowing as sales doubled, the
    1975 bank episode and Nissho Iwai paying off the bank) are labelled as KNIGHT'S ACCOUNT ("in his telling",
    "Knight describes", "KNIGHT'S ACCOUNT · SHOE DOG" on screen)
  - the 1971 offer to buy 51% and the ~$400,000 settlement are AS REPORTED BY KGW; the 1983 gift to Carolyn Davidson
    (Nike stock and a gold Swoosh ring) is REPORTED (CNBC, Sep 5, 2018); the Swoosh story and the first Nike shoe are
    NIKE'S OWN ACCOUNT (about.nike.com)
  - the Jordan dates: he signed in Oct 1984 (the widely documented date; one company history, IDCH, says 1985); the
    Air Jordan 1 went on sale Apr 1985; the shoe the NBA objected to in 1984 was most likely the Air Ship, not the Air
    Jordan 1 (Complex, 2017): the "banned" story is Nike's ad
  - the year-1 / year-2 cash example ($10 cost, $15 price, 1,000 then 2,000 pairs) is an ILLUSTRATIVE EXAMPLE, not
    Nike's numbers
  - LEFT OUT (the old spec's list, unconfirmed or conflicting): the IPO price per share, Jordan's contract value, Air
    Jordan first-year sales, the number of shares given to Davidson, the bank's name, any FBI story
  - no stock recommendation ("for education only, not investment advice"); not affiliated with Nike; examples are
    examples. Documents drawn in code (a term paper, an invoice, a patent drawing, a 10-K table, a letter) are labelled
    RECREATION and never show the Swoosh.

Old spec docstring (verbatim):

Long-form L015 (founder story / case study): Phil Knight and Nike, from a car trunk to $46 billion.

Sources (checked 2026-12-02). Nike's fiscal year ends May 31. Dollar figures in $, not inflation-adjusted.
  [K26] Nike Form 10-K for fiscal 2026 (filed Jul 15, 2026; year ended May 31, 2026): revenues FY24/25/26
        $51,362M / $46,309M / $46,398M; net income $5,700M / $3,219M / $3,108M; NIKE Brand revenues FY26
        $45,222M (wholesale $27,453M, NIKE Direct $17,720M); FY25 wholesale $25,883M, NIKE Direct $18,783M;
        Jordan Brand sales (inside NIKE Brand) FY26 $7,034M; inventories $7,501M, accounts receivable $5,931M
        (May 31, 2026); ~73,000 employees; strategy: "Repositioning NIKE Brand Digital as a full-price platform
        and reinvesting in wholesale distribution"; Class A holders elect three-quarters of the board; Swoosh,
        LLC (formed by Philip Knight, "our Chairman Emeritus") owns ~79% of Class A stock (Jun 30, 2026);
        Elliott Hill CEO since 2024; "incorporated in 1967".
  [K24] Nike Form 10-K for fiscal 2024: NIKE Direct $21,519M, NIKE Brand revenues $49,322M.
  [K17] Nike Form 10-K for fiscal 2017: direct-to-consumer sales $9,082M, NIKE Brand revenues $32,233M;
        "In June 2017, we announced the Consumer Direct Offense".
  [NHS] Nike, "The Handshake That Started It All" (about.nike.com): Knight and Bowerman shook hands Jan 25, 1964
        at lunch in Portland -> Blue Ribbon Sports; Bowerman was Knight's University of Oregon track coach;
        Knight's Stanford paper: "Can Japanese sports shoes do to German sports shoes what Japanese cameras did
        to German cameras?"
  [NSW] Nike, "The Nike Swoosh logo" (about.nike.com): Carolyn Davidson, Portland State design student (Knight
        taught accounting there), invoiced $35 in 1971; Knight: "Well, I don't love it, but it will grow on me";
        first Swoosh shoe: "the Nike" football (soccer) boot, made in Mexico, $16.95.
  [NMS] Nike, "From Waffle Iron to World Stage: The True Story of the Nike Moon Shoe" (about.nike.com): Bowerman's
        waffle-iron experiment in 1971 (liquid urethane, iron glued shut, a wedding present ruined); Moon Shoe
        prototypes for the 1972 U.S. Olympic Trials in Eugene; Waffle Trainer 1975 ("first blockbuster").
  [PAT] US Patent 3,793,750, W. J. Bowerman, "Athletic shoe for artificial turf" (studded sole), filed Aug 30,
        1972, granted Feb 26, 1974, application by BRS Inc.
  [IDCH] International Directory of Company Histories, "NIKE, Inc." (Gale, via Encyclopedia.com): Knight set
        up BRS for his Japanese partner; Bowerman put in $500 to equal Knight's investment (1964); 1964: 1,300
        pairs, $8,000; 1965: $20,000; Nissho Iwai financing from 1971; first year of own products $1.96M (1972);
        1974 ~$5M; 1976 $14M; Dec 1980 IPO, two million shares (exact date Dec 2, 1980 per [FOOL]); fiscal 1984 profit down almost 30%; $2.2M loss in
        the quarter to Nov 1984; ~400 layoffs in 1984.
  [AP81] Associated Press, "Nike's empire grows by leaps and bounds" (Oregon Daily Emerald, Oct 2, 1981): sales
        $28.7M (1977) -> $457.7M (fiscal 1981); net income $1.5M -> $25.9M; overtook Adidas as top U.S. athletic
        shoe seller "last year" (1980).
  [KGW] KGW (Portland), "Ten business lessons from the lawsuit that gave birth to Nike": Onitsuka's rep offered to
        buy 51% (1971; Shoji Kitami, per Knight's deposition and the case file); Knight sued in 1973; 10-day trial Apr 1974; judge sided with Knight; ~$400,000 settlement.
  [SD]  Phil Knight, "Shoe Dog" (Scribner, 2016), and the publisher's description (via Stanford GSB): sold shoes
        from the trunk of his Plymouth Valiant; borrowed heavily as sales doubled; in 1975 the bank dropped the
        company and Nissho Iwai paid off the bank debt. MEMOIR-ONLY claims are labelled as Knight's account.
  [CPX] Complex, "The true story behind the 'banned' Air Jordan" (2017): the shoe the NBA objected to in 1984 was
        most likely the Nike Air Ship. Jordan signed Oct 1984 and the Air Jordan 1 went on sale Apr 1985 (sneaker
        press, e.g. Sneaker News; IDCH says 1985 for the signing, the 1984 date is the widely documented one).
  [FOOL] Motley Fool, "If you invested $10,000 in Nike's IPO" (2019): "Nike had its IPO on Dec. 2, 1980."
  [CNBC] CNBC (Sep 5, 2018), what Knight paid for the Swoosh: in 1983 Nike "gifted her Nike stock and a gold
        swoosh ring".
  [AP81] also: the Onitsuka agreement "fell apart in 1972 and ... Blue Ribbon Sports Inc. nearly went bankrupt".
Left out (unconfirmed or conflicting): IPO price per share, Jordan's contract value, Air Jordan first-year sales
($107M-$130M in different sources), the number of shares given to Davidson, the bank's name and any FBI story.
"""
# ==================================================================== VERBATIM from pipeline/specs/L015_nike.py (lines 50-113): THE MODEL BLOCK (never change)
import json, os
from collections import Counter

# ---- Nike filings ($)
REV = {2024: 51_362e6, 2025: 46_309e6, 2026: 46_398e6}          # [K26]
NET = {2024: 5_700e6, 2025: 3_219e6, 2026: 3_108e6}             # [K26]
BRAND_26, WHOLE_26, DIRECT_26 = 45_222e6, 27_453e6, 17_720e6    # [K26]
WHOLE_25, DIRECT_25 = 25_883e6, 18_783e6                        # [K26]
JORDAN_26 = 7_034e6                                             # [K26]
INV_26, AR_26 = 7_501e6, 5_931e6                                # [K26]
EMP_26 = 73_000                                                 # [K26]
SWOOSH_LLC_A = 0.79                                             # [K26]
DIRECT_24, BRAND_24 = 21_519e6, 49_322e6                        # [K24]
DIRECT_17, BRAND_17 = 9_082e6, 32_233e6                         # [K17]
# ---- early years
STAKE = 500                                                     # [IDCH] each partner, 1964
PAIRS_64, SALES_64, SALES_65 = 1_300, 8_000, 20_000             # [IDCH]
SWOOSH_FEE, SWOOSH_YEAR = 35, 1971                              # [NSW]
FIRST_SHOE_PRICE = 16.95                                        # [NSW]
OWN_SHARE_OFFER = 0.51                                          # [KGW]
SETTLEMENT = 400_000                                            # [KGW] reported, approximate
EARLY = {1972: 1.96e6, 1974: 5e6, 1976: 14e6, 1977: 28.7e6}     # [IDCH] ([AP81] for 1977)
FY81_SALES, NI_77, NI_81 = 457.7e6, 1.5e6, 25.9e6               # [AP81]
IPO_SHARES = 2_000_000                                          # [IDCH]
FY84_PROFIT_DROP, Q_LOSS_84, LAYOFFS_84 = 0.30, 2.2e6, 400      # [IDCH] "almost 30 percent", "about 400"

# ---- derived numbers (every spoken one is asserted)
per_pair_64 = SALES_64 / PAIRS_64
growth_77_81 = FY81_SALES / EARLY[1977]
cagr_72_81 = (FY81_SALES / EARLY[1972]) ** (1 / 9) - 1
profit_drop_24_26 = 1 - NET[2026] / NET[2024]
jordan_share = JORDAN_26 / REV[2026]
direct_share = {2017: DIRECT_17 / BRAND_17, 2024: DIRECT_24 / BRAND_24, 2026: DIRECT_26 / BRAND_26}
whole_chg = WHOLE_26 / WHOLE_25 - 1
direct_chg = DIRECT_26 / DIRECT_25 - 1
tied_up = INV_26 + AR_26
years_since_swoosh = 2026 - SWOOSH_YEAR
# illustrative cash-trap example (not Nike's numbers)
COST, PRICE, Y1, Y2 = 10, 15, 1_000, 2_000
y1_outlay, y1_back = COST * Y1, PRICE * Y1
y1_profit = y1_back - y1_outlay
y2_outlay = COST * Y2
short = y2_outlay - y1_back

assert 46.3e9 < REV[2026] < 46.5e9                 # "about forty-six billion" / "$46.4B"
assert 3.1e9 <= NET[2026] < 3.15e9                 # "about three point one billion"
assert 6.1 < per_pair_64 < 6.2                     # "about six dollars a pair"
assert SALES_65 / SALES_64 == 2.5
assert 15.5 < growth_77_81 < 16.5                  # "about sixteen times"
assert 0.8 < cagr_72_81 < 0.85                     # "sales nearly doubled every year" (avg +83%/yr, 1972-81)
assert EARLY[1977] / EARLY[1976] > 2 and EARLY[1976] / EARLY[1974] > 2.7   # doubling / tripling in the 1970s
assert 0.44 < profit_drop_24_26 < 0.46             # "down about forty-five percent"
assert 0.15 < jordan_share < 0.155                 # "about fifteen percent"
assert 7.0e9 < JORDAN_26 < 7.05e9                  # "about seven billion"
assert 0.28 < direct_share[2017] < 0.285           # "twenty-eight percent"
assert 0.435 < direct_share[2024] < 0.44           # "about forty-four percent"
assert 0.39 < direct_share[2026] < 0.395           # "thirty-nine percent"
assert 0.055 < whole_chg < 0.065 and -0.06 < direct_chg < -0.055   # "up six percent" / "down six percent"
assert 13.4e9 < tied_up < 13.45e9                  # "about thirteen point four billion"
assert years_since_swoosh == 55                    # "fifty-five years"
assert y1_profit == 5_000 and y2_outlay == 20_000 and y1_back == 15_000 and short == 5_000
print(f"$/pair 1964 {per_pair_64:.2f} · 77->81 x{growth_77_81:.1f} · CAGR 72-81 {cagr_72_81:.1%} · profit -{profit_drop_24_26:.1%}"
      f" · Jordan {jordan_share:.1%} · direct {direct_share[2017]:.1%}/{direct_share[2024]:.1%}/{direct_share[2026]:.1%}"
      f" · wholesale {whole_chg:+.1%} direct {direct_chg:+.1%} · tied up ${tied_up/1e9:.2f}B")
# ==================================================================== end of the verbatim block

# ==================================================================== copied from the old spec's script part (lines 326-328, 333-364)
# (its other asserts, lines 308-325, 329-331 and 419-423, check the old scene list itself: word counts, visual types,
#  the old first line, the old chapter loops, the old title / thumbnail lengths; not applicable to the film. LOOPS is
#  kept as a record of the old chapter endings.)
LOOPS = ["That was about to become a problem.", "That idea started in a kitchen.",
         "So why did Knight keep running out of money?", "You sell a piece of it.",
         "why is it reversing one of its biggest bets?", "what can you actually use?"]
SOURCES = [
    "Nike Form 10-K, fiscal 2026: https://www.sec.gov/Archives/edgar/data/320187/000032018726000088/nke-20260531.htm",
    "Nike Form 10-K, fiscal 2024: https://www.sec.gov/Archives/edgar/data/320187/000032018724000044/nke-20240531.htm",
    "Nike Form 10-K, fiscal 2017: https://www.sec.gov/Archives/edgar/data/320187/000032018717000090/nke-5312017x10k.htm",
    "Nike, The Handshake That Started It All: https://about.nike.com/en/magazine/the-handshake-that-started-it-all",
    "Nike, The Swoosh logo story: https://about.nike.com/en/stories/nike-swoosh-logo-history",
    "Nike, The true story of the Moon Shoe: https://about.nike.com/en/stories/nike-moon-shoe-waffle-iron-true-history",
    "US Patent 3,793,750 (Bowerman, 1974): https://patents.google.com/patent/US3793750A/en",
    "International Directory of Company Histories, NIKE, Inc.: https://www.encyclopedia.com/books/politics-and-business-magazines/nike-inc-0",
    "AP, Nike's empire grows by leaps and bounds (Oregon Daily Emerald, Oct 2, 1981): https://oregonnews.uoregon.edu/lccn/2004260239/1981-10-02/ed-1/seq-7/",
    "KGW, Lessons from the lawsuit that gave birth to Nike: https://www.kgw.com/article/money/business/ten-business-lessons-from-the-lawsuit-that-gave-birth-to-nike/283-143350858",
    "Motley Fool, If you invested $10,000 in Nike's IPO (IPO date): https://www.fool.com/investing/2019/11/11/if-you-invested-10000-in-nikes-ipo-this-is-how-muc.aspx",
    "CNBC, How much Nike paid for its Swoosh logo: https://www.cnbc.com/2018/09/05/heres-how-much-nikes-billionaire-founder-paid-for-its-swoosh-logo.html",
    "Complex, The true story behind the banned Air Jordan: https://www.complex.com/sneakers/a/marvin-barias/the-true-story-behind-the-banned-air-jordan",
    "Phil Knight, Shoe Dog (Scribner, 2016)",
]

DESCRIPTION = (
    "How did Phil Knight build Nike? This founder story follows Nike from Blue Ribbon Sports, selling Onitsuka "
    "Tiger shoes out of a car, to Bill Bowerman's waffle-iron sole, the $35 Swoosh logo, the cash crunch that "
    "nearly sank a fast-growing company, the 1980 IPO, the Air Jordan bet, and Nike today ($46.4 billion in "
    "sales). Plus three business lessons you can use: growth eats cash, a brand is earned, and don't depend on "
    "one source.\n\n"
    "Nike's fiscal year ends May 31; dollar figures are not adjusted for inflation. Car-trunk sales, the borrowing "
    "and the 1975 bank episode are Phil Knight's own account in Shoe Dog. The 1971 offer for 51% and the lawsuit "
    "settlement are as reported by KGW; the 1983 gift to Carolyn Davidson is widely reported. The \"banned\" Air "
    "Jordan story is Nike's ad; historians say the Air Ship was most likely the shoe the NBA objected to. The "
    "$10/$15 shoe example is illustrative.\n\n"
    "Sources:\n" + "\n".join("- " + s for s in SOURCES) + "\n\n"
    "For education only. Not financial or investment advice.\n\n"
    "#nike #philknight #shoedog #casestudy #business"
)

# ==================================================================== film-only checks (stage 1, 25 Dec 2026)
# Everything below is arithmetic on the figures above (no new source), rounded for the screen; every rounding is asserted.
# Dollar figures above are in $ (not millions): REV[2026] = 46_398e6.


def B(v, d=1):
    """$ billions: B(46_398e6) -> '$46.4B'"""
    return f"${v / 1e9:,.{d}f}B"


def M(v, d=1):
    """$ millions: M(1.96e6) -> '$2.0M'; M(457.7e6) -> '$457.7M'"""
    return f"${v / 1e6:,.{d}f}M"


def USD(v, d=0):
    """dollars: USD(8_000) -> '$8,000'"""
    return f"${v:,.{d}f}"


def PCT(v, d=0):
    return f"{v * 100:.{d}f}%"


def N(v):
    return f"{v:,}"


# ---- the film's unit: ONE STUD (one square stud of a waffle-tread rubber sole sheet, Bowerman's idea; a generic
# rubber sheet, no shoe's trade dress). The stud's value is set per era and always stated on screen:
#   $1,000 (1964-65, the stakes, the illustrative example) · $1 MILLION (1972-1984) · $1 BILLION (fiscal 2017-2026).
# The materials code the money: BLACK RUBBER = sales (revenue); BLUE (the accent) = cash and the key figure;
# GUM RUBBER (honey) = money owed / tied up / borrowed; a PUNCHED HOLE = cash that is not there; PENCIL = laid out.
STUD_K, STUD_M, STUD_B = 1_000, 1_000_000, 1_000_000_000
UNIT_K, UNIT_M, UNIT_B = "ONE STUD = $1,000", "ONE STUD = $1 MILLION", "ONE STUD = $1 BILLION"


def studs(v, unit):
    return v / unit


REV26_STUDS = studs(REV[2026], STUD_B)                 # 46.398 studs (frame 0)
assert 46.3 < REV26_STUDS < 46.5
SALES64_STUDS, SALES65_STUDS = studs(SALES_64, STUD_K), studs(SALES_65, STUD_K)   # 8 and 20 studs
assert (SALES64_STUDS, SALES65_STUDS) == (8, 20)
STAKE_STUDS = studs(STAKE, STUD_K)                     # 0.5 + 0.5 = ONE stud ($1,000)
assert STAKE_STUDS == 0.5 and 2 * STAKE == STUD_K
EARLY_STUDS = {y: studs(v, STUD_M) for y, v in EARLY.items()}   # 1.96, 5, 14, 28.7 studs
FY81_STUDS = studs(FY81_SALES, STUD_M)                 # 457.7 studs
assert abs(FY81_STUDS - 457.7) < 1e-9 and abs(EARLY_STUDS[1972] - 1.96) < 1e-9
# at frame 0's scale ($1 billion a stud), 1964's $8,000 is 1/5.8 millionth of 2026's sales: too small to draw
SPECK = SALES_64 / REV[2026]
assert 1 / 5.9e6 < SPECK < 1 / 5.7e6

# ---- dated source labels (on screen with every figure; plain type, no logos)
SRC_K26 = "NIKE 10-K, FISCAL 2026 · YEAR TO MAY 31, 2026"
SRC_K26_S = "NIKE 10-K · FISCAL 2026"
SRC_K24, SRC_K17 = "NIKE 10-K, FISCAL 2024", "NIKE 10-K, FISCAL 2017"
SRC_NHS = "NIKE, 'THE HANDSHAKE THAT STARTED IT ALL'"
SRC_NSW = "NIKE, 'THE NIKE SWOOSH LOGO'"
SRC_NMS = "NIKE, 'FROM WAFFLE IRON TO WORLD STAGE'"
SRC_PAT = "US PATENT 3,793,750 · FILED AUG 30, 1972 · GRANTED FEB 26, 1974"
SRC_IDCH = "INTERNATIONAL DIRECTORY OF COMPANY HISTORIES"
SRC_AP81 = "AP · OCT 2, 1981"
SRC_KGW = "AS REPORTED BY KGW, PORTLAND"
SRC_SD = "KNIGHT'S ACCOUNT · SHOE DOG"
SRC_CPX = "COMPLEX · 2017"
SRC_FOOL = "MOTLEY FOOL · 2019"
SRC_CNBC = "CNBC · SEP 5, 2018 · REPORTED"
RECREATION = "RECREATION"
NO_INFL = "NOT ADJUSTED FOR INFLATION"
FY_NOTE = "NIKE'S FISCAL YEAR ENDS MAY 31"
EXAMPLE_NOTE = "AN ILLUSTRATIVE EXAMPLE · NOT NIKE'S NUMBERS"
NOT_ADVICE = "FOR EDUCATION ONLY · NOT INVESTMENT ADVICE · NOT AFFILIATED WITH NIKE"
MODERN_REISSUE = "A MODERN REISSUE SHOWN"

# ---- chapter 1 (I · THE SHOE DOG): the hook, then 1962-1965
REV26_S = B(REV[2026])                                 # "$46.4B" ("about forty-six billion dollars")
assert REV26_S == "$46.4B"
HOOK_BIG = "$46.4 BILLION"
assert HOOK_BIG == f"${REV[2026] / 1e9:.1f} BILLION"
HOOK_KICK = "NIKE'S SALES · FISCAL 2026"
SWOOSH_S = USD(SWOOSH_FEE)                             # "$35"
assert SWOOSH_S == "$35" and SWOOSH_YEAR == 1971
SALES64_S, SALES65_S = USD(SALES_64), USD(SALES_65)    # "$8,000", "$20,000"
PAIRS64_S = N(PAIRS_64)                                # "1,300" ("thirteen hundred pairs")
PER_PAIR_S = "≈ $6 A PAIR"                             # $6.15 ("about six dollars a pair")
assert round(per_pair_64) == 6 and f"{per_pair_64:.2f}" == "6.15"
X65_S = "×2.5"                                         # 1965 / 1964 ("two and a half times as much")
assert SALES_65 / SALES_64 == 2.5
STAKE_S = USD(STAKE)                                   # "$500" each ("each put in five hundred dollars")
assert STAKE_S == "$500"
HANDSHAKE_S = "JAN 25, 1964 · PORTLAND, OREGON"        # [NHS]
CAGR_S = f"≈ +{cagr_72_81 * 100:.0f}% A YEAR"          # "≈ +83% A YEAR" ("sales nearly doubled every year")
assert CAGR_S == "≈ +83% A YEAR"
S72_S, S81_S = M(EARLY[1972]), M(FY81_SALES)           # "$2.0M" (1972), "$457.7M" (fiscal 1981)
assert (S72_S, S81_S) == ("$2.0M", "$457.7M")
X72_81 = FY81_SALES / EARLY[1972]                      # ≈ 234 times in nine years (on screen only as the studs)
assert 233 < X72_81 < 234
OFFER_S = PCT(OWN_SHARE_OFFER)                         # "51%" (1971, chapter II)
assert OFFER_S == "51%"

# ---- the voice's figures for chapters II-VI (asserted now; later stages only lay them out)
FIRST_SHOE_S = f"${FIRST_SHOE_PRICE:.2f}"              # "$16.95" (line 28: "sixteen dollars and ninety-five cents")
assert FIRST_SHOE_S == "$16.95"
SETTLE_S = "≈ " + USD(SETTLEMENT)                      # "≈ $400,000" (line 39, as reported by KGW)
S74_S, S76_S, S77_S = "$5M", "$14M", M(EARLY[1977])    # "about five million", "fourteen million", "$28.7M"
assert (EARLY[1974], EARLY[1976], S77_S) == (5e6, 14e6, "$28.7M")
assert EARLY[1974] / EARLY[1972] > 2.5                 # "sales were exploding" (1972 -> 1974: x2.55)
EX = dict(cost=COST, price=PRICE, y1=Y1, y2=Y2, out1=y1_outlay, back1=y1_back, profit1=y1_profit, out2=y2_outlay,
          short=short)                                 # the ILLUSTRATIVE example (chapter IV)
EX_S = {k: USD(v) for k, v in EX.items()}
assert EX_S["out1"] == "$10,000" and EX_S["back1"] == "$15,000" and EX_S["profit1"] == "$5,000"
assert EX_S["out2"] == "$20,000" and EX_S["short"] == "$5,000" and EX["y2"] == 2 * EX["y1"]
EX_STUDS = {k: v / STUD_K for k, v in EX.items() if k in ("out1", "back1", "profit1", "out2", "short")}
assert EX_STUDS == dict(out1=10, back1=15, profit1=5, out2=20, short=5)
IPO_S = "DEC 2, 1980"                                  # [FOOL]; two million shares [IDCH]
IPO_SHARES_S = N(IPO_SHARES)                           # "2,000,000"
X77_81_S = "×16"                                       # line 59: "about sixteen times the level of four years earlier"
assert round(growth_77_81) == 16 and 1981 - 1977 == 4
NI77_S, NI81_S = M(NI_77), M(NI_81)                    # line 60: "Profit grew from one point five million dollars to
assert (NI77_S, NI81_S) == ("$1.5M", "$25.9M")         # twenty-five point nine million" (AP81: 1977 -> fiscal 1981)
PROFIT84_S = "≈ −30%"                                  # line 63: "profit fell almost thirty percent" (fiscal 1984)
assert FY84_PROFIT_DROP == 0.30
QLOSS84_S, LAYOFFS_S = "−" + M(Q_LOSS_84), "≈ " + N(LAYOFFS_84)   # "−$2.2M", "≈ 400"
assert (QLOSS84_S, LAYOFFS_S) == ("−$2.2M", "≈ 400")
DIRECT_S = {y: PCT(v) for y, v in direct_share.items()}           # 28% / 44% / 39% of NIKE Brand revenue
assert DIRECT_S == {2017: "28%", 2024: "44%", 2026: "39%"}
WHOLE26_S, DIRECT26_S = B(WHOLE_26), B(DIRECT_26)      # "$27.5B" (+6%), "$17.7B" (−6%)
assert (WHOLE26_S, DIRECT26_S) == ("$27.5B", "$17.7B") and round(whole_chg * 100) == 6 and round(direct_chg * 100) == -6
NET_S = {y: B(v) for y, v in NET.items()}              # $5.7B / $3.2B / $3.1B
assert NET_S[2024] == "$5.7B" and NET_S[2026] == "$3.1B"
PROFIT_DROP_S = "−" + PCT(profit_drop_24_26)           # "−45%" ("down about forty-five percent")
assert PROFIT_DROP_S == "−45%"
REV_S = {y: B(v) for y, v in REV.items()}              # $51.4B / $46.3B / $46.4B
assert REV_S == {2024: "$51.4B", 2025: "$46.3B", 2026: "$46.4B"}
JORDAN_S, JORDAN_SHARE_S = B(JORDAN_26), PCT(jordan_share)        # "$7.0B", "15%"
assert (JORDAN_S, JORDAN_SHARE_S) == ("$7.0B", "15%")
SWOOSH_LLC_S = "≈ " + PCT(SWOOSH_LLC_A)                # "≈ 79%" OF CLASS A (Jun 30, 2026)
BOARD_S = "3/4"                                        # Class A holders elect three-quarters of the board
INV_S, AR_S, TIED_S = B(INV_26), B(AR_26), B(tied_up)  # "$7.5B" + "$5.9B" = "$13.4B" (May 31, 2026)
assert (INV_S, AR_S, TIED_S) == ("$7.5B", "$5.9B", "$13.4B")
YEARS_S = f"{years_since_swoosh} YEARS"                # "55 YEARS" (1971-2026)
assert 2026 - 1964 > 60                                # line 80: "after more than sixty years"

# ---- the chapter titles (the J tags) and payoffs (the U tags, stamped at each chapter's end)
CHAPTERS = {1: ("I", "THE SHOE DOG", "1962–1965"),
            2: ("II", "THE BREAKUP, AND A $35 LOGO", "1971"),
            3: ("III", "THE WAFFLE IRON", "1971–1975"),
            4: ("IV", "GROWING BROKE", "THE CASH GAP · 1972–1977"),
            5: ("V", "GOING PUBLIC, AND THE JORDAN BET", "1980–1985"),
            6: ("VI", "NIKE TODAY, AND THREE LESSONS", "FISCAL 2017–2026")}
PAYOFF = {1: ("I · THE SHOE DOG", "1964: " + SALES64_S + " · 1965: " + SALES65_S, "ONE SUPPLIER FOR EVERY SHOE"),
          2: ("II · THE BREAKUP", "A " + OFFER_S + " OFFER · OWN FACTORIES", "A " + SWOOSH_S + " LOGO · A " + FIRST_SHOE_S + " BOOT"),
          3: ("III · THE WAFFLE IRON", "1972: " + S72_S + " · 1974: " + S74_S, "A SOLE NOBODY ELSE HAD"),
          4: ("IV · GROWING BROKE", "PROFITABLE, AND STILL SHORT", "THE BIGGER THE ORDER, THE BIGGER THE GAP"),
          5: ("V · THE JORDAN BET", IPO_S + " · " + IPO_SHARES_S + " SHARES", "SIGNED OCT 1984 · ON SALE APR 1985"),
          6: ("VI · THE LESSONS", "GROWTH EATS CASH · A BRAND IS EARNED", "NEVER ONE SOURCE")}
assert PAYOFF[1][1] == "1964: $8,000 · 1965: $20,000"
DISCLAIMER = "Figures: Nike 10-K filings & cited reports · the cash example is illustrative · not investment advice · not affiliated with Nike"

# ==================================================================== film-only checks (stage 2, 25 Dec 2026): chapters II-III
# Arithmetic on the figures above only (no new source); every rounded or derived form the screen shows is asserted. The
# dates and words below are the old spec's source comments ([KGW] [IDCH] [NSW] [NMS] [PAT], in the docstring above).

# ---- II (2A): the offer as a sheet of 100 studs = the whole company (here ONE STUD = 1% OF THE COMPANY, said on the card)
COMPANY_STUDS = 100
OFFER_STUDS = round(OWN_SHARE_OFFER * COMPANY_STUDS)    # 51 of the 100 studs lift toward Onitsuka
assert OFFER_STUDS == 51 and abs(OFFER_STUDS / COMPANY_STUDS - OWN_SHARE_OFFER) < 1e-12
UNIT_PCT = "ONE STUD = 1% OF THE COMPANY"
assert UNIT_PCT == f"ONE STUD = {PCT(1 / COMPANY_STUDS)} OF THE COMPANY"
OFFER_OF_S = f"{OFFER_STUDS} OF {COMPANY_STUDS} STUDS"     # "51 OF 100 STUDS"
assert OFFER_OF_S == "51 OF 100 STUDS" and OFFER_S == PCT(OFFER_STUDS / COMPANY_STUDS)
OFFER_YEAR = 1971                                       # [KGW] the offer, 1971 (Knight's deposition and the case file)
NISSHO_FROM = 1971                                      # [IDCH] "Nissho Iwai financing from 1971"
assert OFFER_YEAR == NISSHO_FROM == SWOOSH_YEAR == 1971

# ---- II (2C-2F): the logo, the name, the first shoe ([NSW]: Nike's own account)
FIRST_SHOE_TAG = FIRST_SHOE_S                           # "$16.95" on the swing tag (written by hand) and landed big
assert FIRST_SHOE_TAG == "$16.95" and abs(FIRST_SHOE_PRICE - 16.95) < 1e-9

# ---- III: the unit grows a thousandfold (ONE STUD = $1,000 in 1964-65 -> $1 MILLION from 1972), said on 3C
UNIT_GROWS = STUD_M // STUD_K
assert UNIT_GROWS == 1_000
UNIT_FROM_S, UNIT_TO_S = USD(STUD_K), "$1 MILLION"      # "$1,000" -> "$1 MILLION"
assert UNIT_FROM_S == "$1,000" and UNIT_M == "ONE STUD = " + UNIT_TO_S
WAFFLE_YEAR, MOON_YEAR, TRAINER_YEAR = 1971, 1972, 1975   # [NMS] the iron (1971), the Moon Shoe at the 1972 trials, 1975
assert WAFFLE_YEAR == SWOOSH_YEAR and MOON_YEAR == 1972 and TRAINER_YEAR == 1975
S72_STUDS = EARLY_STUDS[1972]                           # 1.96 studs at ONE STUD = $1 MILLION (3D, 3F)
S74_STUDS = EARLY_STUDS[1974]                           # 5 studs (3F)
assert abs(S72_STUDS - 1.96) < 1e-9 and abs(S74_STUDS - 5.0) < 1e-9
X72_74 = EARLY[1974] / EARLY[1972]                      # 1972 -> 1974: x2.55 ("sales were exploding")
X74_S = f"≈ ×{X72_74:.1f}"                             # "≈ ×2.6" IN TWO YEARS
assert X74_S == "≈ ×2.6" and 2.5 < X72_74 < 2.6 and 1974 - 1972 == 2

# ---- III (3D): the patent ([PAT]); the recreated drawing quotes only these words
PAT_NO = "US 3,793,750"
PAT_TITLE = "ATHLETIC SHOE FOR ARTIFICIAL TURF"
PAT_BY = "W. J. BOWERMAN"
PAT_FILED, PAT_GRANTED = "FILED AUG 30, 1972", "GRANTED FEB 26, 1974"
assert PAT_FILED in SRC_PAT and PAT_GRANTED in SRC_PAT and PAT_NO.replace("US ", "US PATENT ") in SRC_PAT
assert PAT_FILED.endswith(str(MOON_YEAR))               # filed "that August" (line 36: the year of line 35)

# ---- III (3E): the lawsuit ([KGW]: Knight sued in 1973; a 10-day trial in Apr 1974; the judge sided with Knight;
# a settlement of about $400,000, as reported). On the 3E card at ONE STUD = $1 MILLION: 0.4 of one stud.
SUIT_YEAR, TRIAL_S, TRIAL_DAYS = 1973, "APR 1974", 10
assert TRIAL_S.endswith("1974") and PAT_GRANTED.endswith("1974")    # "That same year" (line 37) = the patent's grant year
SETTLE_STUDS = studs(SETTLEMENT, STUD_M)               # 0.4 of one stud
assert abs(SETTLE_STUDS - 0.4) < 1e-12 and SETTLE_S == "≈ $400,000"
SETTLE_OF_S = f"≈ {SETTLE_STUDS:.1f} OF ONE STUD"        # "≈ 0.4 OF ONE STUD"
assert SETTLE_OF_S == "≈ 0.4 OF ONE STUD"
assert EARLY[1974] / SETTLEMENT == 12.5                 # 1974's sales on the next card: 5 studs vs 0.4 (one scale)
PAT_FILED_D, PAT_GRANTED_D = "AUG 30, 1972", "FEB 26, 1974"     # the two dates alone (3D's span: FILED ... GRANTED)
assert PAT_FILED == "FILED " + PAT_FILED_D and PAT_GRANTED == "GRANTED " + PAT_GRANTED_D

# ==================================================================== film-only checks (stage 3, 25 Dec 2026): chapters IV-V
# Arithmetic on the figures above only (no new source); every rounded or derived form the screen shows is asserted. The
# dates and words below are the old spec's source comments ([IDCH] [AP81] [SD] [FOOL] [CNBC] [CPX], in the docstring).

# ---- IV (4A): THE CASH GAP as a picture (no figures on the card): money OUT at month 0 hangs under the rule as blue
# studs, money BACK months later stands over it; the studs keep the example's proportions (cost : price = 10 : 15), and a
# bigger order (×2, as the example's year two) doubles both columns and the depth of the punched gap between them.
GAP_OUT = (2, 4)                                        # studs out: an order, then one twice as big
GAP_BACK = (3, 6)                                       # studs back from the stores
assert all(b * COST == o * PRICE for o, b in zip(GAP_OUT, GAP_BACK)) and GAP_OUT[1] == 2 * GAP_OUT[0]
assert Y2 == 2 * Y1                                     # the bigger order is the example's own doubling
GAP_PROFIT = tuple(b - o for o, b in zip(GAP_OUT, GAP_BACK))   # (1, 2): the top stud(s) of BACK are the profit
assert GAP_PROFIT == (1, 2)

# ---- IV (4B-4C): THE ILLUSTRATIVE EXAMPLE (EXAMPLE_NOTE on both cards; ONE STUD = $1,000 there)
COST_S, PRICE_S = USD(COST), USD(PRICE)                 # "$10", "$15" a pair
assert (COST_S, PRICE_S) == ("$10", "$15")
PAIRS_Y1_S, PAIRS_Y2_S = N(Y1) + " PAIRS", N(Y2) + " PAIRS"     # "1,000 PAIRS", "2,000 PAIRS"
assert (PAIRS_Y1_S, PAIRS_Y2_S) == ("1,000 PAIRS", "2,000 PAIRS")
OUT1_S, BACK1_S, PROFIT1_S = "−" + EX_S["out1"], "+" + EX_S["back1"], "+" + EX_S["profit1"]   # −$10,000 · +$15,000 · +$5,000
assert (OUT1_S, BACK1_S, PROFIT1_S) == ("−$10,000", "+$15,000", "+$5,000")
assert EX_STUDS["back1"] - EX_STUDS["out1"] == EX_STUDS["profit1"] == 5
OUT2_S, SHORT_S = EX_S["out2"], EX_S["short"]          # "$20,000" wanted up front; "$5,000" short
assert (OUT2_S, SHORT_S) == ("$20,000", "$5,000")
assert EX_STUDS["out2"] - EX_STUDS["back1"] == EX_STUDS["short"] == 5 and EX_STUDS["out2"] == 20
assert y1_profit > 0                                    # "You're profitable" (year 1 made $5,000) ... and short in year 2
DEMAND_X_S = f"×{Y2 // Y1}"                             # "×2" ("demand doubles")
assert DEMAND_X_S == "×2"
ROW5 = 5                                                # five studs a row on the example sheets: 10 = 2 rows, 15 = 3, 20 = 4
assert EX_STUDS["out1"] % ROW5 == EX_STUDS["back1"] % ROW5 == EX_STUDS["out2"] % ROW5 == 0

# ---- IV (4D-4E): Knight's account ([SD]); the squeeze as a picture (the example's sheet: its 5 holes filled with gum =
# borrowed, then pulled out and filled again from Nissho Iwai's tag); the near-doubling = the 1972-81 average (stage 1)
BANK_YEAR = 1975                                        # [SD] "in 1975 the bank dropped the company"
assert BANK_YEAR == TRAINER_YEAR == 1975
assert CAGR_S == "≈ +83% A YEAR"                        # line 48: "Sales nearly doubled every year"

# ---- IV (4F): sales 1976 and 1977 on 3F's scale (ONE STUD = $1 MILLION, five a row)
S76_STUDS, S77_STUDS = EARLY_STUDS[1976], EARLY_STUDS[1977]    # 14 and 28.7 studs
assert abs(S76_STUDS - 14) < 1e-9 and abs(S77_STUDS - 28.7) < 1e-9 and (S76_S, S77_S) == ("$14M", "$28.7M")
X76_77 = EARLY[1977] / EARLY[1976]                      # ×2.05 in a year (the model block asserts > 2)
X77_S = f"≈ ×{X76_77:.0f} IN A YEAR"                    # "≈ ×2 IN A YEAR"
assert X77_S == "≈ ×2 IN A YEAR" and 2.0 < X76_77 < 2.1

# ---- V (5A): going public ([FOOL] the date, [IDCH] the shares; no price per share: left out)
IPO_SHARES_LONG = IPO_SHARES_S + " SHARES"              # "2,000,000 SHARES"
assert IPO_SHARES_LONG == "2,000,000 SHARES" and IPO_S == "DEC 2, 1980"

# ---- V (5B): fiscal 1981 against 1977 on ONE scale (ONE STUD = $1 MILLION) ([AP81]); profit 1977 -> fiscal 1981
FY81_ROW = 24                                           # the big sheet: 24 a row -> 20 rows (19 full + 1.7)
assert -(-FY81_STUDS // FY81_ROW) == 20
NI77_STUDS, NI81_STUDS = studs(NI_77, STUD_M), studs(NI_81, STUD_M)     # 1.5 and 25.9 studs
assert abs(NI77_STUDS - 1.5) < 1e-9 and abs(NI81_STUDS - 25.9) < 1e-9
X16_S = X77_81_S + " IN FOUR YEARS"                     # "×16 IN FOUR YEARS" (457.7 / 28.7 = 15.9)
assert X16_S == "×16 IN FOUR YEARS" and 15.9 < FY81_STUDS / S77_STUDS < 16.0

# ---- V (5C): the Adidas pass ([AP81]: "last year", i.e. 1980, in an Oct 1981 story) and the 1983 gift ([CNBC], reported)
ADIDAS_PASS_YEAR = 1981 - 1                             # "overtook Adidas as top U.S. athletic shoe seller 'last year'"
assert ADIDAS_PASS_YEAR == 1980
NO1_S = "#1 IN U.S. ATHLETIC SHOES · " + str(ADIDAS_PASS_YEAR)
GIFT_YEAR = 1983                                        # [CNBC] "in 1983 ... gifted her Nike stock and a gold swoosh ring"
assert GIFT_YEAR - SWOOSH_YEAR == 12

# ---- V (5D): fiscal 1984 ([IDCH]): profit down almost 30% (a picture: 10 studs = the year before's profit, 3 fall off);
# the quarter to Nov 1984: a $2.2M loss = 2.2 studs punched through at ONE STUD = $1 MILLION; about 400 layoffs
PROFIT84_PIC = (10, 7)
assert abs(1 - PROFIT84_PIC[1] / PROFIT84_PIC[0] - FY84_PROFIT_DROP) < 1e-9
QLOSS84_STUDS = studs(Q_LOSS_84, STUD_M)                # 2.2 holes
assert abs(QLOSS84_STUDS - 2.2) < 1e-9
LAYOFFS_LONG_S = LAYOFFS_S + " LAYOFFS"                 # "≈ 400 LAYOFFS"
assert LAYOFFS_LONG_S == "≈ 400 LAYOFFS"

# ---- V (5E-5F): the Jordan dates ([CPX]; IDCH says 1985 for the signing) and the "banned" story ([CPX])
JORDAN_SIGNED_S, JORDAN_SALE_S = "OCT 1984", "APR 1985"
assert PAYOFF[5][2] == "SIGNED " + JORDAN_SIGNED_S + " · ON SALE " + JORDAN_SALE_S
JORDAN_CAVEAT = "THE WIDELY DOCUMENTED DATE · ONE HISTORY SAYS 1985"
assert JORDAN_SALE_S.endswith("1985") and JORDAN_SIGNED_S.endswith(str(1984))

# ==================================================================== film-only checks (stage 4, 25 Dec 2026): chapter VI and the finale
# Arithmetic on the figures above only (no new source); every rounded or derived form the screen shows is asserted. The
# words quoted on screen are the old spec's source comments ([K17] [K26], in the docstring above), checked against it here.
import re as _re
_DOC = _re.sub(r"\s+", " ", __doc__)

# ---- VI (6A): the June 2017 push ([K17]: "In June 2017, we announced the Consumer Direct Offense"), attributed
CDO_WORDS = "CONSUMER DIRECT OFFENSE"
CDO_DATE = "JUNE 2017"
assert "In June 2017, we announced the Consumer Direct Offense" in _DOC and CDO_WORDS.title() in _DOC
# the direct share of NIKE Brand revenue as three strips of 25 studs (ONE STUD = 4% of that year's NIKE Brand revenue)
STRIP_N = 25
STRIP_UNIT = "ONE STUD = 4%"
assert 100 // STRIP_N == 4 and STRIP_UNIT == f"ONE STUD = {100 // STRIP_N}%"
DIRECT_STUDS = {y: v * STRIP_N for y, v in direct_share.items()}          # 7.04 / 10.91 / 9.80 studs of 25
assert abs(DIRECT_STUDS[2017] - 7.04) < 0.01 and abs(DIRECT_STUDS[2024] - 10.91) < 0.01 and abs(DIRECT_STUDS[2026] - 9.80) < 0.01
assert [round(DIRECT_STUDS[y] / STRIP_N * 100) for y in (2017, 2024, 2026)] == [28, 44, 39]

# ---- VI (6B): the strategy in the 10-K's own words ([K26]), on a RECREATED page; wholesale vs NIKE Direct (ONE STUD = $1 BILLION)
K26_QUOTE = ("Repositioning NIKE Brand Digital", "as a full-price platform and", "reinvesting in wholesale",
             "distribution")
assert '"' + " ".join(K26_QUOTE) + '"' in _DOC
WHOLE25_STUDS, WHOLE26_STUDS = studs(WHOLE_25, STUD_B), studs(WHOLE_26, STUD_B)      # 25.883 -> 27.453
DIRECT25_STUDS, DIRECT26_STUDS = studs(DIRECT_25, STUD_B), studs(DIRECT_26, STUD_B)  # 18.783 -> 17.720
assert WHOLE26_STUDS > WHOLE25_STUDS and DIRECT26_STUDS < DIRECT25_STUDS
WHOLE_CHG_S, DIRECT_CHG_S = f"+{whole_chg * 100:.0f}%", f"−{-direct_chg * 100:.0f}%"  # "+6%", "−6%"
assert (WHOLE_CHG_S, DIRECT_CHG_S) == ("+6%", "−6%")
WHOLE25_S, DIRECT25_S = B(WHOLE_25), B(DIRECT_25)       # "$25.9B", "$18.8B" (fiscal 2025, in pencil)
assert (WHOLE25_S, DIRECT25_S) == ("$25.9B", "$18.8B")
UNIT_BACK = UNIT_B + " · AS ON CARD 1A"                 # the unit goes back to frame 0's ($1 MILLION in IV-V)

# ---- VI (6C): fiscal 2026 on 1A's sheet; profit two years apart; Jordan Brand's share of the same sheet ([K26])
FY_END_S = "YEAR ENDED MAY 31, 2026"
assert FY_END_S.endswith("MAY 31, 2026") and SRC_K26.endswith("YEAR TO MAY 31, 2026")
REV_PAST_S = "FY2024 " + REV_S[2024] + "  ·  FY2025 " + REV_S[2025]                # "$51.4B", "$46.3B"
assert REV_PAST_S == "FY2024 $51.4B  ·  FY2025 $46.3B"
NET24_STUDS, NET26_STUDS = studs(NET[2024], STUD_B), studs(NET[2026], STUD_B)        # 5.7 and 3.108 studs
assert abs(NET24_STUDS - 5.7) < 1e-9 and abs(NET26_STUDS - 3.108) < 1e-9
assert PROFIT_DROP_S == "−45%" and 2026 - 2024 == 2                                  # "down about 45% from two years earlier"
JORDAN_STUDS = studs(JORDAN_26, STUD_B)                 # 7.034 of the 46.398 studs
assert abs(JORDAN_STUDS / REV26_STUDS - jordan_share) < 1e-12 and 7.0 < JORDAN_STUDS < 7.05
JORDAN_SHARE_LONG = "≈ " + JORDAN_SHARE_S + " OF ALL SALES"                         # "≈ 15% OF ALL SALES"
assert JORDAN_SHARE_LONG == "≈ 15% OF ALL SALES"

# ---- VI (6D): who controls Nike ([K26]: Swoosh, LLC, formed by Philip Knight, "our Chairman Emeritus", owns ~79% of the
# Class A stock (Jun 30, 2026); Class A holders elect three-quarters of the board)
assert "formed by Philip Knight" in _DOC and '"our Chairman Emeritus"' in _DOC and "(Jun 30, 2026)" in _DOC
SWOOSH_LLC_DATE = "JUN 30, 2026"
assert SWOOSH_LLC_S == "≈ 79%" and BOARD_S == "3/4" and "three-quarters of the board" in _DOC
BOARD_PIC = (3, 4)                                      # a picture: 3 of 4 seats lit (not the board's size)
assert BOARD_PIC[0] / BOARD_PIC[1] == 0.75

# ---- VI (6E): lesson one: what is tied up at May 31, 2026 (inventories + receivables, [K26]) as GUM studs ($1 BILLION each);
# chapter IV's example bill again (4C: 15 of 20 studs, 5 punched; ONE STUD = $1,000 there)
INV_STUDS, AR_STUDS = studs(INV_26, STUD_B), studs(AR_26, STUD_B)                   # 7.501 + 5.931 = 13.432
assert abs(INV_STUDS + AR_STUDS - studs(tied_up, STUD_B)) < 1e-12 and TIED_S == "$13.4B"
TIED_DATE = "MAY 31, 2026"
SINCE_S = "SINCE 1964  ·  60+ YEARS"                    # line 80: "after more than sixty years" (the handshake, 1964)
assert 2026 - 1964 >= 60
assert (EX_STUDS["out2"], EX_STUDS["back1"], EX_STUDS["short"]) == (20, 15, 5)

# ---- VI (6F): lesson two: the $35 fee and 55 years (1971-2026); lesson three; hindsight; the team ([K26] ~73,000 employees)
YEARS_SPAN_S = f"{SWOOSH_YEAR}–2026"
assert YEARS_SPAN_S == "1971–2026" and YEARS_S == "55 YEARS" and 2026 - SWOOSH_YEAR == years_since_swoosh
EMP_S = f"≈ {EMP_26:,} PEOPLE WORK AT NIKE TODAY"       # "THOUSANDS MORE" ([K26] ~73,000 employees, fiscal 2026)
assert EMP_S == "≈ 73,000 PEOPLE WORK AT NIKE TODAY" and EMP_26 > 2000
TEAM = ("KNIGHT", "BOWERMAN", "DAVIDSON", "NISSHO IWAI", "THOUSANDS MORE")

# ---- the finale's closing line (under the whole bench, after the last word)
CLOSE_1, CLOSE_2 = " · ".join(NOT_ADVICE.split(" · ")[:2]), NOT_ADVICE.split(" · ")[2]
assert (CLOSE_1, CLOSE_2) == ("FOR EDUCATION ONLY · NOT INVESTMENT ADVICE", "NOT AFFILIATED WITH NIKE")
