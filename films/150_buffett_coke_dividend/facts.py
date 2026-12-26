"""150_buffett_coke_dividend: every figure the film may say or show (NEW topic, new research, verified 26 Dec 2026).

THE STORY: In August 1994 Berkshire Hathaway completed a seven-year purchase of Coca-Cola shares (counted today as
400 million shares; 100,000,000 shares at year-end 1994, before later stock splits) for a total cost of $1.3 billion.
The cash dividend Berkshire received from Coke was $75 million in 1994 and $704 million in 2022; "Growth occurred every
year, just as certain as birthdays." At year-end 2022 the Coke investment was valued at $25 billion. Buffett's
contrast: a similarly sized investment that "flat-lined" at $1.3 billion ("An example would be a high-grade 30-year
bond") would deliver "an unchanged $80 million or so of annual income". So in 2022 one year's dividend ($704M) was
more than half of the whole original cost ($704M / $1.3B = 54%). Lesson (the film's, not a sourced figure): income
that grows is compounding you can see. A past example, not a stock tip.

SOURCES (opened 26 Dec 2026; both downloaded with curl from berkshirehathaway.com and read in full around the
Coca-Cola passages):
  1. Warren E. Buffett, Berkshire Hathaway Inc. 2022 shareholder letter ("To the Shareholders of Berkshire Hathaway
     Inc."), signed February 25, 2023, PDF: https://www.berkshirehathaway.com/letters/2022ltr.pdf
     Section "The Secret Sauce" (pages 4-5), verbatim:
     - "In August 1994 - yes, 1994 - Berkshire completed its seven-year purchase of the 400 million shares of
       Coca-Cola we now own. The total cost was $1.3 billion - then a very meaningful sum at Berkshire."
     - "The cash dividend we received from Coke in 1994 was $75 million. By 2022, the dividend had increased to
       $704 million. Growth occurred every year, just as certain as birthdays. All Charlie and I were required to do
       was cash Coke's quarterly dividend checks. We expect that those checks are highly likely to grow."
     - "At yearend, our Coke investment was valued at $25 billion while Amex was recorded at $22 billion."
     - "Assume, for a moment, I had made a similarly-sized investment mistake in the 1990s, one that flat-lined and
       simply retained its $1.3 billion value in 2022. (An example would be a high-grade 30-year bond.) That
       disappointing investment would now represent an insignificant 0.3% of Berkshire's net worth and would be
       delivering to us an unchanged $80 million or so of annual income."
  2. Warren E. Buffett, Berkshire Hathaway Inc. 1994 Chairman's letter, signed March 7, 1995:
     https://www.berkshirehathaway.com/letters/1994.html
     - Common stock table, 12/31/94: "100,000,000 The Coca-Cola Company ... Cost 1,298,888 ... Market 5,150,000"
       (000s omitted). Corroborates the $1.3 billion cost (not shown beyond "$1.3B"); 100 million shares then, which
       the 2022 letter counts as 400 million (so the film says "400 MILLION SHARES, AS COUNTED IN 2022").
  Leads checked: purchase completed Aug 1994 for $1.3 billion, 400 million shares: CONFIRMED (letter 1; share count is
  today's count, see letter 2). Dividend $75 million (1994) and $704 million (2022): CONFIRMED. Stake valued at
  $25 billion at year-end 2022: CONFIRMED. A flat $1.3 billion bond would pay about $80 million: CONFIRMED ("an
  unchanged $80 million or so", Buffett's hypothetical, "a high-grade 30-year bond" as his example).
  Wording kept to the source: the dividend is Berkshire's (the company's), Buffett wrote the letter; "now" in the
  letter means early 2023, so the film dates every figure (1994, 2022, YEAR-END 2022) and never says "now".

Every number shown or spoken is a constant here with its source; anything computed is asserted. The *_TXT strings are
exactly what goes on screen. Importing this module re-runs every check (run it as a script to print the figures).
Currency: US dollars.

The film's world is THE PROPAGATION HOUSE AT NIGHT (make_board.py, scene.py): a glasshouse seen from straight above,
galvanised mesh benches, black plug trays, peat, seedlings, white plant labels in grease pencil, a kraft seed packet,
magenta grow lights. TRUE SCALE: one tray cell = $1 million; the bed of 1,300 cells is the $1.3 billion cost; one
seedling = $1 million of dividend a year (75 sprouts in 1994, 704 in 2022, 80 in the flat bond's bed); the $25 billion
value = 25,000 cells = 19 full beds and a part bed of 300 cells.
"""
from datetime import date

ACCESSED = date(2026, 12, 26)
MID = "\u00b7"
ARROW = "\u2192"

# ------------------------------------------------------------------ source dates
LETTER_2022 = date(2023, 2, 25)             # Berkshire Hathaway 2022 shareholder letter, signed Feb 25, 2023
LETTER_2022_URL = "https://www.berkshirehathaway.com/letters/2022ltr.pdf"
LETTER_1994 = date(1995, 3, 7)              # Berkshire Hathaway 1994 Chairman's letter, signed Mar 7, 1995
LETTER_1994_URL = "https://www.berkshirehathaway.com/letters/1994.html"

# ------------------------------------------------------------------ the purchase (letter 1; corroborated by letter 2)
DONE_YEAR, DONE_MONTH = 1994, 8             # "In August 1994 ... Berkshire completed its seven-year purchase"
BUY_YEARS = 7                               # "seven-year purchase"
SHARES_M = 400                              # "the 400 million shares of Coca-Cola we now own" (2022 count)
SHARES_1994 = 100_000_000                   # letter 2, 12/31/94 table (before later splits; not shown)
assert SHARES_M * 1_000_000 == 4 * SHARES_1994
COST_M = 1_300                              # "The total cost was $1.3 billion" (in $ millions)
COST_1994_K = 1_298_888                     # letter 2: cost, $ thousands (corroboration)
assert round(COST_1994_K / 1e6, 1) == COST_M / 1000

# ------------------------------------------------------------------ the dividend (letter 1)
DIV_1994_M = 75                             # "The cash dividend we received from Coke in 1994 was $75 million."
DIV_2022_M = 704                            # "By 2022, the dividend had increased to $704 million."
YEAR_A, YEAR_B = 1994, 2022
assert YEAR_A == DONE_YEAR
YEARS_HELD = YEAR_B - YEAR_A                # 28 years (not shown)
assert YEARS_HELD == 28

# ------------------------------------------------------------------ value and the bond (letter 1)
VALUE_M = 25_000                            # "At yearend, our Coke investment was valued at $25 billion"
BOND_M = 80                                 # "an unchanged $80 million or so of annual income" (hypothetical)
BOND_YEARS = 30                             # "(An example would be a high-grade 30-year bond.)"

# ------------------------------------------------------------------ computed (asserted)
HALF_PCT = round(100 * DIV_2022_M / COST_M)     # one year's dividend as a share of the original cost
assert HALF_PCT == 54 and DIV_2022_M > COST_M / 2   # "more than half the whole cost"
assert abs(100 * DIV_2022_M / COST_M - 54.15) < 0.01
GROWTH_X = DIV_2022_M / DIV_1994_M              # 9.39x (description only)
assert round(GROWTH_X, 1) == 9.4
VALUE_X = VALUE_M / COST_M                      # 19.2x (description only)
assert round(VALUE_X, 1) == 19.2
BOND_X = DIV_2022_M / BOND_M                    # 8.8x (description only)
assert round(BOND_X, 1) == 8.8
assert DIV_1994_M < BOND_M < DIV_2022_M         # in 1994 the stock paid less than the bond would; by 2022 far more

# ------------------------------------------------------------------ the TRUE-SCALE beds: 1 cell = $1 million
COLS, ROWS = 50, 26                         # a bed of plug cells, 50 across x 26 down
CELLS = COLS * ROWS
assert CELLS == COST_M == 1_300             # one bed = the $1.3 billion cost
SPROUT_A, SPROUT_B, SPROUT_BOND = DIV_1994_M, DIV_2022_M, BOND_M    # 1 seedling = $1 million a year
assert divmod(SPROUT_A, COLS) == (1, 25)    # 1994: one row and a half
assert divmod(SPROUT_B, COLS) == (14, 4)    # 2022: 14 rows and 4
assert divmod(SPROUT_BOND, COLS) == (1, 30) # the bond: one row and 30
HALF_CELLS = CELLS // 2
assert HALF_CELLS == 650 and divmod(HALF_CELLS, COLS) == (13, 0)   # the half line sits under row 13 (of 26)
FULL_BEDS, PART_CELLS = divmod(VALUE_M, CELLS)                    # $25B = 19 full beds + 300 cells
assert (FULL_BEDS, PART_CELLS) == (19, 300) and divmod(PART_CELLS, COLS) == (6, 0)
assert FULL_BEDS * CELLS + PART_CELLS == VALUE_M

# ------------------------------------------------------------------ on-screen text (exactly as drawn)
DIV_B_TXT = f"${DIV_2022_M}M"               # "$704M"
DIV_A_TXT = f"${DIV_1994_M}M"               # "$75M"
COST_TXT = f"${COST_M / 1000:.1f}B"         # "$1.3B"
VALUE_TXT = f"${VALUE_M // 1000}B"          # "$25B"
BOND_TXT = f"\u2248${BOND_M}M"              # "≈$80M"
HALF_TXT = f"{HALF_PCT}%"                   # "54%"
assert (DIV_B_TXT, DIV_A_TXT, COST_TXT, VALUE_TXT, BOND_TXT, HALF_TXT) == \
    ("$704M", "$75M", "$1.3B", "$25B", "\u2248$80M", "54%")
HOOK_Q_TXT = f"FROM A {COST_TXT} PURCHASE?"
YEAR_B_TXT, YEAR_A_TXT = str(YEAR_B), str(YEAR_A)                 # "2022", "1994"
DONE_TXT = f"AUG {DONE_YEAR}"                                     # "AUG 1994"
assert DONE_TXT == "AUG 1994" and DONE_MONTH == 8
BUY_TXT = f"BOUGHT OVER {BUY_YEARS} YEARS"
SHARES_TXT = f"{SHARES_M} MILLION SHARES"
SHARES_NOTE_TXT = f"AS COUNTED IN {YEAR_B}"
CELL_TXT = "1 CELL = $1 MILLION"
CELLS_TXT = f"{CELLS:,} CELLS"                                    # "1,300 CELLS"
SPROUT_TXT = "1 SEEDLING = $1 MILLION A YEAR"
SPROUT_SHORT_TXT = "1 SEEDLING = $1M A YEAR"                      # the tag on the bed (line 5)
HALF_LINE_TXT = f"HALF = {HALF_CELLS}"                            # "HALF = 650"
SHARE_TXT = f"{SPROUT_B} OF {CELLS:,} = {HALF_TXT}"              # "704 OF 1,300 = 54%"
assert SHARE_TXT == "704 OF 1,300 = 54%"
VALUE_CELLS_TXT = f"{VALUE_M:,} CELLS"                            # "25,000 CELLS"
YEAR_END_TXT = f"YEAR-END {YEAR_B}"
BOND_NAME_TXT = f"HIGH-GRADE {BOND_YEARS}-YEAR BOND"
BOND_SAME_TXT = f"SAME {COST_TXT}, FLAT"
GROW_TXT = f"{DIV_A_TXT} {ARROW} {DIV_B_TXT}"                     # "$75M → $704M"
SOURCE_TAG_TXT = f"BUFFETT'S {YEAR_B} LETTER {MID} FEB 25, 2023"
assert LETTER_2022.year == 2023 and LETTER_2022.month == 2 and LETTER_2022.day == 25
QUOTE_TXT = "\u201cJUST AS CERTAIN AS BIRTHDAYS.\u201d"            # letter 1, verbatim words (capitalised)

# ------------------------------------------------------------------ fixed lines
SOURCES_TXT = "Sources: Berkshire Hathaway shareholder letters (2022, 1994) " + MID + " see description"
DISCLAIMER_TXT = "Past example, not a stock tip " + MID + " not financial advice"

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper():
            print(f"{k:22s} {v}")
