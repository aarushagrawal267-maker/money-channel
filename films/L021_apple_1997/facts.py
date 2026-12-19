"""L021_apple_1997: every figure the film may show or say.

REMAKE of L014_apple_1997 (owner order, 15 Dec 2026: no new research). Constants, source comments, date labels and
asserts are copied from pipeline/specs/L014_apple_1997.py (sources checked there on 2026-11-25); nothing is added.
Importing this module re-runs the asserts. The *_LABEL / SRC_* strings go on screen next to their figure.

Sources (verbatim from the old spec; checked 2026-11-25). Apple's fiscal year ends in late September. Dollar figures in $.
  [K96] Apple Form 10-K for fiscal 1996 (filed Dec 19, 1996): 10,896 regular employees at Sept 27, 1996.
  [K97] Apple Form 10-K for fiscal 1997 (filed Dec 5, 1997): net sales 1995/1996/1997 $11,062M / $9,833M / $7,081M;
        net loss 1996 $816M, 1997 $1,045M; cash, cash equivalents and short-term investments $1,745M (Sept 27,
        1996) -> $1,459M (Sept 26, 1997); NeXT acquired Feb 4, 1997, total price $427M (cash to shareholders $319M,
        1.5M shares ~$25M, options ~$16M, cash to NeXT debtholders $56M, closing costs $9M, net liabilities $2M),
        $375M charged at once as in-process R&D; Q2 1997 net loss $708M (incl. the $375M write-off and a $155M
        restructuring charge); quarterly results 1996-97; S&P cut senior/subordinated debt to B-/CCC (Oct 1997);
        "significant voluntary employee turnover"; Microsoft agreements Aug 1997 (patent cross-licences; for five
        years Microsoft makes Office and Internet Explorer for the Mac OS; Internet Explorer the default browser;
        Microsoft bought $150M of non-voting convertible preferred stock); Aug 6, 1997 new board, all but two
        directors replaced (new: Campbell, Ellison, Jobs, York); Amelio resigned Jul 9, 1997; agreement to buy Power
        Computing's Mac OS licence + customer database, ~$110M total ($100M in stock); 8,437 regular employees.
  [K98] Apple Form 10-K405 for fiscal 1998 (filed Dec 23, 1998): net sales $5,941M, net income $309M; profit in all
        four quarters ($47M, $55M, $101M, $106M); "simplified its product line, moving from approximately 15
        separate individual products to three main product families"; MessagePad (Newton) and eMate discontinued,
        imaging and display products "significantly reduced"; inventory $437M -> $78M, days of supply 31 -> 6;
        cash flow from lower inventories $359M; cash etc. $2,300M; gross margin 19% -> 25%; iMac introduced Aug
        1998, 278,000 iMacs = 33% of Macs shipped in Q4 1998; 6,658 regular employees; restructuring "began in
        1996"; officers: Fred Anderson (CFO, joined Apr 1996), Tim Cook (worldwide operations, joined Mar 1998
        from Compaq), Jon Rubinstein (hardware, joined Feb 1997, ex-NeXT), Avie Tevanian (software, from NeXT).
  [K99] Apple Form 10-K for fiscal 1999 (filed Dec 22, 1999): ~1.8M iMacs sold in fiscal 1999; product lines
        Power Macintosh (pro), PowerBook (pro portable), iMac (consumer), iBook ("iMac to Go", Jul 1999).
  [K01] Apple Form 10-K405 for fiscal 2001: Mac OS X released during 2001.
  [K26] Apple Form 10-K for fiscal 2026 (filed Nov 3, 2026; year ended Sept 26, 2026): net sales $478,834M
        (iPhone $254,098M, Services $123,301M, Mac $37,929M, iPad $27,929M, Wearables/Home/Accessories $35,577M);
        net income $132,175M; ~167,000 full-time equivalent employees.
  [PR96] Apple press release, Dec 20, 1996 (exhibit to 8-K filed Dec 24, 1996): agreement to buy NeXT; Jobs to
        return; NEXTSTEP elements to become part of Mac OS.
  [PR97] Apple press releases Jul 9, 1997 (Amelio resigns) and Sept 16, 1997 (Jobs named interim CEO "until a new
        CEO is named"), exhibits to 8-Ks.
  [MS]  Microsoft press release, Aug 6, 1997 (non-voting stock, Office for Mac, IE default browser, cross-licence).
  [MAC] Maclean's, Aug 18, 1997 (Canadian Encyclopedia archive): announcement at Macworld Boston "initially drew
        boos and jeers"; Jobs: "We have to let go of the notion that for Apple to win, Microsoft has to lose."
        (Stratechery's 2013 transcript of the keynote video has "this notion"; same meaning.)
  [IMAC] Apple press release May 6, 1998 (via MacTech) and CNN (May 6, 1998): iMac $1,299; Apple press release
        Aug 19, 1998 (via MacTech): on shelves Saturday, Aug 15, 1998.
  [IVE] CNN / Macworld (Jun 27, 2019): Jony Ive joined Apple in 1992, led industrial design; the iMac was his
        team's first big project.
  [CHM] Computer History Museum, "The Deep History of Your Apps" (2016): Apple bought NeXT to make NeXTSTEP the
        basis of Mac OS X; OS X in turn became the basis of the iPhone's operating system.
  [POD] Apple press releases Oct 23, 2001 (iPod) and Jan 9, 2007 (iPhone).
  [D8]  The Next Web (Jun 2, 2010): Jobs at the D8 conference: "We were 90 days from going bankrupt." (His
        recollection 13 years later; not in any filing, so we label it as his memory.)
  [ISA] Walter Isaacson, "Steve Jobs" (2011): Jobs drew a two-by-two grid (consumer/pro x desktop/portable). We
        present this as the biographer's account; the four product lines themselves are from [K99].
Left out (not confirmed from a primary or reputable source): Apple's exact share-price moves, the "fifteen to
four" wording (the filing says ~15 products to three families), how many iMacs went to first-time buyers.
"""
# ---------------------------------------------------------------- Apple filings (fiscal years, $)   (verbatim from the old spec)
SALES = {1995: 11_062e6, 1996: 9_833e6, 1997: 7_081e6, 1998: 5_941e6}      # [K97] [K98]
NET = {1996: -816e6, 1997: -1_045e6, 1998: 309e6}                              # [K97] [K98]
CASH = {1996: 1_745e6, 1997: 1_459e6, 1998: 2_300e6}                           # [K97] [K98]
EMPLOYEES = {1996: 10_896, 1997: 8_437, 1998: 6_658}                           # [K96] [K97] [K98]
Q_1997 = [-120e6, -708e6, -56e6, -161e6]       # fiscal 1997 Q1..Q4 net income [K97]
Q_1998 = [47e6, 55e6, 101e6, 106e6]            # fiscal 1998 Q1..Q4 net income [K98]
Q4_1996 = 25e6                                 # last profitable quarter before the turnaround [K97]
NEXT_PARTS = {"Cash to owners": 319e6, "Stock": 25e6, "Options": 16e6, "Debt paid": 56e6,
              "Costs & other": 9e6 + 2e6}      # [K97]
NEXT_TOTAL, NEXT_IPRD = 427e6, 375e6           # [K97]
NEXT_ANNOUNCED = 400e6                         # [PR96] "$400 million" headline price
Q2_1997_LOSS, Q2_1997_RESTRUCT = 708e6, 155e6  # [K97]
MSFT = 150e6                                   # [K97] [MS]
MSFT_YEARS = 5                                 # [K97]
NEW_DIRECTORS = ("Campbell", "Ellison", "Jobs", "York")   # [K97] Aug 6, 1997 new board (the source comment's names)
DIRECTORS_KEPT = 2                             # [K97] "all but two directors replaced"
PCC_PRICE, PCC_STOCK = 110e6, 100e6            # [K97] Power Computing deal
PRODUCTS_BEFORE, FAMILIES_AFTER = 15, 3        # [K98] "approximately 15" -> "three main product families"
LINES_1999 = 4                                 # [K99] iMac, iBook, Power Mac, PowerBook
INV = {1997: 437e6, 1998: 78e6}                # [K98]
INV_DAYS = {1997: 31, 1998: 6}                 # [K98]
INV_CASH_1998 = 359e6                          # [K98] cash flow statement, decrease in inventories
GM = {1997: 0.19, 1998: 0.25}                  # [K98]
IMAC_PRICE = 1_299                             # [IMAC]
IMAC_Q4_98, IMAC_SHARE_Q4_98 = 278_000, 0.33   # [K98]
IMAC_FY99 = 1.8e6                              # [K99]
# ---- Apple today [K26]
FY26 = dict(sales=478_834e6, net=132_175e6, iphone=254_098e6, services=123_301e6, mac=37_929e6,
            ipad=27_929e6, wear=35_577e6)
EMP_26 = 167_000

# ---------------------------------------------------------------- derived numbers (every spoken one is asserted; old spec)
sales_drop_95_97 = 1 - SALES[1997] / SALES[1995]
loss_2y = -(NET[1996] + NET[1997])
cash_drop_97 = CASH[1996] - CASH[1997]
profit_per_day_26 = FY26["net"] / 365
days_to_earn_97_loss = -NET[1997] / profit_per_day_26
msft_share_of_cash = MSFT / CASH[1997]
emp_cut = 1 - EMPLOYEES[1998] / EMPLOYEES[1996]
inv_cut = INV[1997] - INV[1998]
inv_left = INV[1998] / INV[1997]
iphone_share = FY26["iphone"] / FY26["sales"]
sales_mult = FY26["sales"] / SALES[1997]

assert abs(sum(FY26[k] for k in ("iphone", "services", "mac", "ipad", "wear")) - FY26["sales"]) < 1e6  # ties out
assert abs(sum(NEXT_PARTS.values()) - NEXT_TOTAL) < 1e6        # NeXT price parts add up to $427M
assert abs(sum(Q_1997) - NET[1997]) < 1e6 and abs(sum(Q_1998) - NET[1998]) < 1e6   # quarters add up
assert all(q < 0 for q in Q_1997) and all(q > 0 for q in Q_1998) and Q4_1996 > 0   # "four losing quarters in a row"
assert 1.04e9 < -NET[1997] < 1.05e9         # "over a billion dollars" / "one point oh four billion"
assert 0.35 < sales_drop_95_97 < 0.37       # "more than a third"
assert 1.85e9 < loss_2y < 1.9e9             # "nearly one point nine billion"
assert 285e6 < cash_drop_97 < 287e6         # "about two hundred and eighty-six million"
assert 132e9 < FY26["net"] < 132.5e9        # "about a hundred and thirty-two billion"
assert 2.8 < days_to_earn_97_loss < 3       # "in under three days"
assert 0.09 < msft_share_of_cash < 0.11     # "about a tenth"
assert 0.385 < emp_cut < 0.395              # "nearly four in ten"
assert inv_cut == INV_CASH_1998 == 359e6    # "about three hundred and fifty-nine million"
assert inv_cut / MSFT > 2                   # "more than twice what Microsoft invested"
assert 0.17 < inv_left < 0.18 and 1 - inv_left > 0.8   # "more than eighty percent"
assert 0.52 < iphone_share < 0.54           # "over half"
assert 67 < sales_mult < 68                 # "nearly sixty-eight times"
assert NET[1998] > 0 and SALES[1998] < SALES[1997]   # "sales still shrinking in 1998" (balance)
assert 9_000 / 3_000 == 3                   # runway example

# ---------------------------------------------------------------- film-only checks (arithmetic on the facts above; no new data)
RUNWAY_CASH, RUNWAY_BURN = 9_000, 3_000     # the old spec's illustrative runway example ($), lesson two
RUNWAY_MONTHS = RUNWAY_CASH // RUNWAY_BURN
assert RUNWAY_MONTHS == 3
D8_YEAR, D8_DAYS = 2010, 90                 # [D8] "We were 90 days from going bankrupt." (his memory)
assert D8_YEAR - 1997 == 13                 # "his memory, thirteen years on"
assert round(SALES[1995] / 1e9) == 11 and round(SALES[1997] / 1e9) == 7 and SALES[1998] < 6e9   # "eleven", "seven", "under six"
assert round(-NET[1996] / 1e6) == 816 and f"{-NET[1997] / 1e9:.3f}" == "1.045"                    # "$816M", "$1.045B"
assert f"{loss_2y / 1e9:.2f}" == "1.86"     # shown $1.86B ("nearly one point nine billion")
assert f"{CASH[1996] / 1e9:.2f}" == "1.75" and f"{CASH[1997] / 1e9:.2f}" == "1.46"   # "one point seven five" -> "one point four six"
assert round(cash_drop_97 / 1e6) == 286     # shown "DOWN $286M"
assert round(sales_drop_95_97 * 100) == 36  # shown "−36%" ("more than a third")
assert round(profit_per_day_26 / 1e6) == 362 and f"{FY26['net'] / 1e9:.1f}" == "132.2"   # "$132.2B ÷ 365 ≈ $362M a day"
assert 2 * profit_per_day_26 < -NET[1997] < 3 * profit_per_day_26   # the loss is covered on day three (2.9 days)
assert f"{days_to_earn_97_loss:.1f}" == "2.9"
assert NEXT_TOTAL - NEXT_ANNOUNCED == 27e6 and NEXT_IPRD < NEXT_TOTAL   # headline $400M vs full $427M
assert Q2_1997_LOSS > NEXT_IPRD + Q2_1997_RESTRUCT   # the $708M quarter includes both charges
assert round(msft_share_of_cash * 100) == 10  # "about a tenth"
assert round(EMPLOYEES[1996], -2) == 10_900 and round(EMPLOYEES[1998], -2) == 6_700   # "about ten thousand nine hundred", "six thousand seven hundred"
assert round(emp_cut * 100) == 39           # shown "−39%" ("nearly four in ten")
assert round(inv_cut / 1e6) == 359 and round((1 - inv_left) * 100) == 82   # "more than eighty percent" (82%)
assert f"{inv_cut / MSFT:.1f}" == "2.4"     # "more than twice" (2.4x)
assert INV_DAYS[1997] == 31 and INV_DAYS[1998] == 6
assert round(IMAC_SHARE_Q4_98 * 3) == 1     # "a third of all the Macs it shipped"
assert Q_1998[0] > 0 and len(Q_1998) == 4   # profit from Q1 fiscal 1998 (Oct-Dec 1997), before the iMac shipped (Aug 1998, Q4)
assert sum(Q_1998[:3]) == 203e6             # (not spoken) profit made before the iMac's quarter
assert round(FY26["iphone"] / 1e9) == 254 and round(FY26["services"] / 1e9) == 123
assert round(iphone_share * 100) == 53      # "over half" (53%)
assert f"{FY26['sales'] / 1e9:.1f}" == "478.8" and f"{SALES[1997] / 1e9:.2f}" == "7.08"
assert 1 - inv_left > 0.8                   # lesson three: "fell by more than eighty percent"
assert 2007 - 1998 == 9                     # "the iPhone was nearly a decade away" (from fiscal 1998)
assert round(GM[1997] * 100) == 19 and round(GM[1998] * 100) == 25

# The bottom line per chapter (the ledger's money column; scene.py inks one entry at the end of each chapter).
# Net income only, in $ millions, with its period. Red ink and parentheses = a loss.
BOTTOM_LINE = {
    1: (NET[1997], "FISCAL 1997"),                 # the hole
    2: (Q_1997[1], "JAN–MAR 1997"),                # Q2 fiscal 1997: the NeXT write-off quarter
    3: (Q_1997[3], "JUL–SEPT 1997"),               # Q4 fiscal 1997: Microsoft's deal, the new board
    4: (Q_1998[0], "OCT–DEC 1997"),                # Q1 fiscal 1998: the first profit after the cuts
    5: (NET[1998], "FISCAL 1998"),                 # the iMac year
    6: (FY26["net"], "FISCAL 2026"),               # today
}
assert BOTTOM_LINE[2][0] == -Q2_1997_LOSS and BOTTOM_LINE[1][0] < 0 < BOTTOM_LINE[4][0] < BOTTOM_LINE[5][0] < BOTTOM_LINE[6][0]


def ledger(v):
    """A ledger figure in $ millions: losses in parentheses ((1,045)), profits plain (132,175)."""
    m = round(abs(v) / 1e6)
    return f"({m:,})" if v < 0 else f"{m:,}"


assert [ledger(BOTTOM_LINE[c][0]) for c in range(1, 7)] == ["(1,045)", "(708)", "(161)", "47", "309", "132,175"]

# ---------------------------------------------------------------- on-screen labels (date and source of each figure)
FY_NOTE = "APPLE'S FISCAL YEAR ENDS IN LATE SEPTEMBER"
SRC_K96 = "APPLE 10-K, FISCAL 1996"
SRC_K97 = "APPLE 10-K, FISCAL 1997"
SRC_K98 = "APPLE 10-K405, FISCAL 1998"
SRC_K99 = "APPLE 10-K, FISCAL 1999"
SRC_K26 = "APPLE 10-K, FISCAL 2026"
SRC_D8 = "STEVE JOBS, D8 CONFERENCE, 2010 (HIS MEMORY)"
SRC_MAC = "MACLEAN'S, AUG 18, 1997"
SRC_ISA = "WALTER ISAACSON, STEVE JOBS (2011)"
FY26_LABEL = "FISCAL 2026 (YEAR TO SEPT 26, 2026)"
FY97_LABEL = "FISCAL 1997 (YEAR TO SEPT 26, 1997)"
NOT_INFLATION = "NOT ADJUSTED FOR INFLATION"
RUNWAY_ILLUS = "ILLUSTRATION"
# Words really written (typeset in the film; listed in photos.json recreations). Exact wording from the source comments.
Q_D8 = "We were 90 days from going bankrupt."
Q_TURNOVER = "significant voluntary employee turnover"                       # [K97]
Q_INTERIM = "until a new CEO is named"                                       # [PR97]
Q_MACWORLD = "We have to let go of the notion that for Apple to win, Microsoft has to lose."   # [MAC]
Q_PRODUCTS = ("simplified its product line, moving from approximately 15 separate individual products to three main "
              "product families")                                            # [K98]
Q_REDUCED = "significantly reduced"                                          # [K98] imaging and display products
Q_RESTRUCT = "began in 1996"                                                 # [K98] the restructuring
Q_BOOS = "initially drew boos and jeers"                                     # [MAC]
assert str(D8_DAYS) in Q_D8 and str(PRODUCTS_BEFORE) in Q_PRODUCTS

# ---------------------------------------------------------------- stage 3 (chapters 4-5): named from the source comments above
# (no new research: every value below is already written in the [K97] [K98] [K99] [IMAC] [IVE] [ISA] comments)
import datetime as _dt                                              # noqa: E402
LINES_1999_NAMES = ("iMac", "iBook", "Power Mac", "PowerBook")     # [K99] the four lines (Power Macintosh = "Power Mac")
GRID_1999 = {"iMac": ("CONSUMER", "DESKTOP"), "iBook": ("CONSUMER", "PORTABLE"),     # [ISA] the grid's axes; [K99]: iMac
             "Power Mac": ("PRO", "DESKTOP"), "PowerBook": ("PRO", "PORTABLE")}      # consumer, iBook "iMac to Go",
assert len(LINES_1999_NAMES) == LINES_1999 == len(GRID_1999)                          # Power Macintosh pro, PowerBook
assert len(set(GRID_1999.values())) == 4                                              # pro portable: one line per box
IMAC_UNVEILED = _dt.date(1998, 5, 6)           # [IMAC] Apple press release May 6, 1998: iMac $1,299
IMAC_ON_SALE = _dt.date(1998, 8, 15)           # [IMAC] release Aug 19, 1998: on shelves Saturday, Aug 15, 1998
assert IMAC_ON_SALE.weekday() == 5             # "Saturday", as the release says
AUG_1998_FIRST = (_dt.date(1998, 8, 1).weekday() + 1) % 7     # weekday of Aug 1, 1998 for a Sunday-first calendar (6 = Sat)
assert AUG_1998_FIRST == 6
IVE_JOINED = 1992                              # [IVE] Jony Ive joined Apple in 1992, led industrial design
RUBINSTEIN_JOINED = "FEB 1997"                 # [K98] officers: Jon Rubinstein (hardware, joined Feb 1997, ex-NeXT)
COOK_JOINED, COOK_FROM = "MARCH 1998", "COMPAQ"   # [K98] officers: Tim Cook (worldwide operations, joined Mar 1998 from Compaq)
FQ = ("OCT–DEC", "JAN–MAR", "APR–JUN", "JUL–SEPT")   # Apple's fiscal quarters Q1..Q4 (FY_NOTE: the year ends in late Sept)
assert BOTTOM_LINE[2][1] == f"{FQ[1]} 1997" and BOTTOM_LINE[3][1] == f"{FQ[3]} 1997" and BOTTOM_LINE[4][1] == f"{FQ[0]} 1997"
assert 7 <= IMAC_ON_SALE.month <= 9            # the iMac's first quarter on sale = Q4 of fiscal 1998 (JUL–SEPT 1998), [K98]
EMP_MARKS = {y: round(EMPLOYEES[y] / 100) for y in EMPLOYEES}       # ch4 E: one mark = 100 regular employees (rounded)
assert EMP_MARKS == {1996: 109, 1997: 84, 1998: 67}
assert round((1 - EMP_MARKS[1998] / EMP_MARKS[1996]) * 100) == round(emp_cut * 100) == 39   # the marks tell the same −39%
assert INV[1998] + INV_CASH_1998 == INV[1997]  # ch5 D -> E: the freed $359M is the part of the $437M bar that is gone
assert 2 * MSFT < INV_CASH_1998 < 3 * MSFT     # two whole $150M blocks fit under the $359M, and a part of a third (2.4x)
assert IMAC_Q4_98 == 278_000 and f"{IMAC_SHARE_Q4_98:.0%}" == "33%"
assert f"{CASH[1998] / 1e9:.2f}" == "2.30" and round(NET[1998] / 1e6) == 309 and f"{SALES[1998] / 1e9:.2f}" == "5.94"

# ---------------------------------------------------------------- stage 4 (chapter 6 and the finale): named from the source comments above
# (no new research: every value below is already written in the [K01] [POD] [K97] [K98] [K99] [K26] comments)
OSX_YEAR = 2001                                # [K01] Mac OS X released during 2001
IPOD_DATE = _dt.date(2001, 10, 23)             # [POD] Apple press release Oct 23, 2001 (iPod)
IPHONE_DATE = _dt.date(2007, 1, 9)             # [POD] Apple press release Jan 9, 2007 (iPhone)
NEXT_CLOSED = _dt.date(1997, 2, 4)             # [K97] NeXT acquired Feb 4, 1997
assert IPOD_DATE.year == OSX_YEAR              # "That same year, Apple introduced the iPod"
assert IPHONE_DATE.year - 1998 == 9            # "the iPhone was nearly a decade away" (counted from fiscal 1998)
assert f"{FY26['iphone'] / 1e9:.1f}" == "254.1" and round(FY26["iphone"] / 1e9) == 254   # "$254.1B" ("two hundred and fifty-four")
assert round(iphone_share * 100) == 53 and iphone_share > 0.5                           # "over half" (53%)
assert f"{SALES[1998] / 1e9:.2f}" == "5.94" and SALES[1998] < SALES[1997]                # 1998 sales on the 2026 scale
assert round((1 - inv_left) * 100) == 82       # lesson three: "more than eighty percent" (−82%)
assert RUNWAY_CASH == RUNWAY_MONTHS * RUNWAY_BURN   # the $9,000 bar ruled at every $3,000 gives exactly 3 months
TEAM = (("Gil Amelio", "[K97] [PR97]"), ("Steve Jobs", "[PR97]"), ("Jony Ive", "[IVE]"), ("Jon Rubinstein", "[K98]"),
        ("Avie Tevanian", "[K98]"), ("Fred Anderson", "[K98]"), ("Tim Cook", "[K98]"))   # lines 71-72, in the order spoken
assert NEXT_CLOSED < IMAC_UNVEILED < IPOD_DATE < IPHONE_DATE


if __name__ == "__main__":
    print(f"sales -{sales_drop_95_97:.1%} · 2y loss ${loss_2y/1e9:.2f}B · cash -{cash_drop_97/1e6:.0f}M · "
          f"FY26 ${profit_per_day_26/1e6:.0f}M/day -> 1997 loss in {days_to_earn_97_loss:.2f} days · MSFT "
          f"{msft_share_of_cash:.1%} of cash · staff -{emp_cut:.1%} · inventory -{inv_cut/1e6:.0f}M "
          f"({1-inv_left:.0%}) · iPhone {iphone_share:.1%} · sales x{sales_mult:.1f}")
    print("bottom line:", [ledger(BOTTOM_LINE[c][0]) + " " + BOTTOM_LINE[c][1] for c in range(1, 7)])
