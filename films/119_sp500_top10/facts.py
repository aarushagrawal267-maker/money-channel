"""119_sp500_top10: every figure the film may say or show.

REMAKE of 072_sp500_top10 (owner order, 15 Dec 2026: no new research). The sourced constants, their source comments
and the asserts are copied from pipeline/specs/072_sp500_top10.py; nothing is added. Importing this module (or running
it) re-runs the old checks. The *_TXT strings are what goes on screen; the checks at the bottom pin each of them to the
constants, so a typo cannot reach the picture.

The film's world is a LOG YARD: every company is a log, and the AREA of a log's end is its weight in the index. The
ten biggest logs are drawn to scale from TOP10; the 490 other logs share the area that is left (their total is to
scale, and so is the total of the 237 smallest; each small log's own size is illustrative: see stack.py)."""

# ---------------------------------------------------------------- sourced facts (old spec 072, verbatim)
# State Street SPDR S&P 500 ETF Trust (SPY), daily holdings file "holdings-daily-us-en-spy.xlsx", holdings
# "As of 30-Nov-2026" (downloaded from ssga.com 2026-12-02). SPY tracks the S&P 500 (float-adjusted market-cap
# weighted), so its weights are a close proxy for index weights (not identical: SPY's weights are % of fund assets,
# incl. ~0.13% cash). Alphabet's two share classes (GOOGL 2.730730 + GOOG 2.186582) combined. 503 share lines =
# 500 companies (Alphabet, Fox and News Corp each have two classes) + a cash line + a Hologic CVR line (0.000003%).
# Fact-check 2026-12-02: earlier draft said 503 companies / 240 smallest; recounted from the file (see below).
TOP10 = {                       # company: weight %
    "Apple": 8.144785,
    "Nvidia": 5.819995,
    "Microsoft": 5.703342,
    "Alphabet": 2.730730 + 2.186582,
    "Amazon": 4.003725,
    "Broadcom": 2.432557,
    "Meta": 2.202336,
    "Tesla": 1.838284,
    "Eli Lilly": 1.758929,
    "Berkshire Hathaway": 1.685735,
}
NEXT = 1.350707                 # no. 11 (JPMorgan Chase), to confirm the top-10 cut-off
N_COMPANIES = 500
# Same file, our calculation (dual share classes combined per company): the 237 smallest companies by weight add up
# to 8.0975% (238 smallest: 8.1593%), i.e. less than Apple's 8.1448% on its own.
N_SMALLEST = 237
SMALLEST_SUM = 8.0975
SMALLEST_PLUS1_SUM = 8.1593
# S&P Dow Jones Indices, S&P 500 methodology: constituents are weighted by float-adjusted market capitalization.
CASH = 0.13                     # old spec comment: SPY's weights include ~0.13% cash (approximate)

# ---------------------------------------------------------------- checks behind spoken / shown claims (old spec, verbatim)
top10 = sum(TOP10.values())
assert min(TOP10.values()) > NEXT                                # really the 10 biggest
assert round(top10, 1) == 38.5 and top10 > 38                    # "over thirty-eight percent", "38.5%"
assert round(100 * 10 / N_COMPANIES) == 2                        # equal weights: ten would be "just two percent"
assert round(TOP10["Apple"]) == 8                                # "Apple alone is about eight percent"
assert 5.5 < TOP10["Nvidia"] < 6 and 5.5 < TOP10["Microsoft"] < 6   # "almost six each"
assert SMALLEST_SUM < TOP10["Apple"] < SMALLEST_PLUS1_SUM       # "Apple outweighs the 237 smallest combined" (and no more)
assert N_COMPANIES - 10 == 490                                   # "the other 490"
REST = 100 - round(top10, 1)
assert REST == 61.5                                              # $61.50 of every $100 -> everything else (incl. ~0.13% cash)

# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert top10 > 38                                                # line 1 "over thirty-eight percent"
assert round(100 * 10 / N_COMPANIES) == 2                        # line 2 "those ten would be just two percent"
assert round(TOP10["Apple"]) == 8                                # line 5 "about eight percent"
assert 5.5 < TOP10["Nvidia"] < 6 and 5.5 < TOP10["Microsoft"] < 6   # line 6 "almost six each"
assert list(TOP10)[3:] == ["Alphabet", "Amazon", "Broadcom", "Meta", "Tesla", "Eli Lilly", "Berkshire Hathaway"]  # line 7
assert sorted(TOP10.values(), reverse=True) == list(TOP10.values())   # line 7 names them in weight order
assert round(top10, 1) == 38.5                                   # line 8 "about thirty-eight fifty" of $100
assert N_COMPANIES - 10 == 490 and REST == 61.5                  # line 9 "the other four hundred ninety share the rest"
assert SMALLEST_SUM < TOP10["Apple"]                             # line 10 "Apple alone outweighs the 237 smallest combined"
assert N_SMALLEST == 237
assert N_COMPANIES == 500                                        # lines 12, 14 "still diversified", "five hundred names"


def pct(v, d=2):
    return f"{v:.{d}f}%"


# ---------------------------------------------------------------- what the film puts on screen
TOP10_TXT = pct(top10, 1)                                        # "38.5%"
EQUAL_TXT = f"{100 * 10 / N_COMPANIES:.0f}%"                     # "2%"
W_TXT = {k: pct(v) for k, v in TOP10.items()}                    # "8.14%", "5.82%", ...
SMALL_TXT = pct(SMALLEST_SUM)                                    # "8.10%"
TOP10_USD = f"${round(top10, 1):.2f}"                            # "$38.50"
REST_USD = f"${REST:.2f}"                                        # "$61.50"
HUNDRED = "$100"
N_TXT, N_OTHER_TXT, N_SMALL_TXT = str(N_COMPANIES), str(N_COMPANIES - 10), str(N_SMALLEST)
DATE_TXT = "NOV 30, 2026"
SOURCE_TXT = f"SPY HOLDINGS, {DATE_TXT}"
DISCLAIMER_TXT = f"SPY HOLDINGS, {DATE_TXT} · NOT A STOCK TIP · NOT FINANCIAL ADVICE"
NAMES = {"Apple": "APPLE", "Nvidia": "NVIDIA", "Microsoft": "MICROSOFT", "Alphabet": "ALPHABET", "Amazon": "AMAZON",
         "Broadcom": "BROADCOM", "Meta": "META", "Tesla": "TESLA", "Eli Lilly": "ELI LILLY",
         "Berkshire Hathaway": "BERKSHIRE"}                       # written on the log ends (Berkshire Hathaway on a tag)

assert (TOP10_TXT, EQUAL_TXT, SMALL_TXT, TOP10_USD, REST_USD) == ("38.5%", "2%", "8.10%", "$38.50", "$61.50")
assert list(W_TXT.values()) == ["8.14%", "5.82%", "5.70%", "4.92%", "4.00%", "2.43%", "2.20%", "1.84%", "1.76%", "1.69%"]
assert (N_TXT, N_OTHER_TXT, N_SMALL_TXT) == ("500", "490", "237")
assert abs(round(top10, 1) + REST - 100) < 1e-9                  # the two pieces of the $100 log add up
# the description's rounded weights (old spec description, one decimal)
assert [f"{v:.1f}" for v in TOP10.values()] == ["8.1", "5.8", "5.7", "4.9", "4.0", "2.4", "2.2", "1.8", "1.8", "1.7"]

# ---------------------------------------------------------------- the picture's scale (log end AREA = weight)
OTHER490 = 100 - top10 - CASH                                    # the 490 other companies' total, ~61.37% (excl. cash)
MID253 = OTHER490 - SMALLEST_PLUS1_SUM                           # ranks 11..262: 252 companies (238 smallest incl. rank 263)
R263 = SMALLEST_PLUS1_SUM - SMALLEST_SUM                         # weight of rank 263 (the biggest NOT in the 237 smallest)
assert 0 < R263 < NEXT and abs(R263 - 0.0618) < 1e-9
assert 53 < MID253 < 53.5


if __name__ == "__main__":
    print(f"top 10 = {top10:.4f}% -> {TOP10_TXT}; equal 10 = {EQUAL_TXT}; rest {REST_USD}; 237 smallest {SMALL_TXT} "
          f"< Apple {W_TXT['Apple']}")
    print(" ".join(f"{NAMES[k]} {v}" for k, v in W_TXT.items()))
    print(f"other 490 (excl. cash) {OTHER490:.4f}%, ranks 11-262 {MID253:.4f}%, rank 263 {R263:.4f}%")
