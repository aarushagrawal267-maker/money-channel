"""153_nintendo_wii_u_to_switch: every figure the film may say or show (NEW topic, new research, verified 27 Dec 2026).

THE STORY: Nintendo's Wii U (launched Nov 18, 2012 in the Americas) shipped 13.56 million units in its life. Nintendo's
own president, Satoru Iwata, said in April 2013 that the company had not communicated what the Wii U was: "Some have
the misunderstanding that Wii U is just Wii with a pad for games, and others even consider Wii U GamePad as a
peripheral device connectable to Wii." Nintendo posted operating losses in the Wii U's first two fiscal years (the
years to March 2013 and March 2014; Nintendo's own results say the Wii U hardware hurt profits in both). The year to
March 2012 was a loss too, but it came before the Wii U (the 3DS price cut): the film does not tie it to the Wii U and
does not show it. On March 3, 2017 Nintendo launched the Switch, "a home video game system that can connect to your
home television ..., and is also a portable video game system". As of Sep 30, 2026 it had shipped 157.20 million
units, more than any other Nintendo hardware in Nintendo's own table (the DS: 154.02 million). Lesson (the channel's,
not Nintendo's): a flop is information; find what customers didn't get, fix that, keep what you're best at.

SOURCES (all opened 27 Dec 2026; Nintendo's figures are shipments = sell-in, "sales units" in its tables):
  1. Nintendo IR, "Dedicated Video Game Sales Units" (Total Unit Sales), data "As of September 30, 2026":
     https://www.nintendo.co.jp/ir/en/finance/hard_soft/index.html
     Nintendo Switch 2 hardware 26.35 million units; Nintendo Switch 157.20 million; Wii U 13.56 million; Nintendo 3DS
     75.94 million ("worldwide consolidated sales in units life-to-date"). Page updated with the Q2 FY3/2027 results
     (Nintendo publishes them in early November; the page shows only the "as of" date).
  2. Nintendo IR, "Consolidated Sales Transition by Region" (Historical Data, file consolidated_sales_e2603.xlsx,
     through FY3/2026 = to Mar 31, 2026), units in ten thousands, life to date:
     https://www.nintendo.co.jp/ir/en/finance/historical_data/index.html
     (https://www.nintendo.co.jp/ir/finance/historical_data/xls/consolidated_sales_e2603.xlsx)
     NES 6191, Game Boy 11869, SNES 4910, N64 3293, Game Boy Advance 8151, GameCube 2174, Nintendo DS 15402, Wii 10163,
     3DS 7594, Wii U 1356 (released on November 18, 2012, The Americas), Nintendo Switch 15592 (released on March 3,
     2017), Switch 2 1986 (released on June 5, 2025).
  3. Nintendo IR, "Consolidated Statements of Income Transition" (Historical Data, consolidated_pl_e2603.xls), millions
     of yen, FY8/1981 to FY3/2026: operating profit positive every year until FY3/2012 -37,320, FY3/2013 -36,410,
     FY3/2014 -46,425; FY3/2015 back to 24,770.
     (https://www.nintendo.co.jp/ir/finance/historical_data/xls/consolidated_pl_e2603.xls)
  4. Nintendo, "Consolidated Financial Statements", April 24, 2013 (year to Mar 31, 2013):
     https://www.nintendo.co.jp/ir/pdf/2013/130424e.pdf
     operating income (36,410) million yen; "Owing to the fact that the 'Wii U' hardware sales have a negative impact
     on Nintendo's profits, the operating loss was 36.4 billion yen."
  5. Nintendo, "Consolidated Financial Statements", May 7, 2014 (year to Mar 31, 2014):
     https://www.nintendo.co.jp/ir/pdf/2014/140507e.pdf
     operating income (46,425) million yen; Wii U hardware 2.72 million units in the year; "The 'Wii U' hardware still
     has a negative impact on Nintendo's profits ... resulting in an operating loss of 46.4 billion yen."
  6. Nintendo, "Consolidated Financial Statements", April 26, 2012 (year to Mar 31, 2012):
     https://www.nintendo.co.jp/ir/pdf/2012/120426e.pdf
     operating income (37,320) million yen (the 3DS price cut, before the Wii U); the Wii U, "the successor of the
     Wii", to be released "at the end of this calendar year" with "its unique controller embedding a 6.2 inch touch
     screen".
  7. Nintendo IR, "Financial Results Briefing for Fiscal Year Ended March 2013", presentation by the president
     (Satoru Iwata), Apr. 25, 2013: https://www.nintendo.co.jp/ir/en/events/130425/02.html
     "we have not been able to solidly communicate the product value of Wii U to our consumers yet ... Some have the
     misunderstanding that Wii U is just Wii with a pad for games, and others even consider Wii U GamePad as a
     peripheral device connectable to Wii. We feel deeply responsible for not having tried hard enough to have
     consumers understand the product."
  8. Nintendo Co., Ltd. news release, Jan. 13, 2017: https://www.nintendo.co.jp/corporate/release/en/2017/170113.html
     "Nintendo Switch ... will launch on March 3, 2017"; "Nintendo Switch is a home video game system that can connect
     to your home television or other monitor, and is also a portable video game system that weighs about 300 g with a
     6.2 inch LCD screen."
  Leads from the brief, checked: Wii U 13.56 M, Switch 157.20 M, Switch 2 26.35 M (1) CONFIRMED; DS 154.02 M is NOT on
  page (1) (it lists current systems only): CONFIRMED from Nintendo's historical data (2). Year to Mar 2012 operating
  loss 37.3 billion yen (Game Informer, Apr 26, 2012) CONFIRMED (3, 6), not shown (it was before the Wii U). Year to
  Mar 2014 operating loss 46.4 billion yen, year before 36.4 billion yen, Wii U 2.72 M (Game Informer, May 7, 2014)
  CONFIRMED (3, 4, 5); the 9 M original target is in Game Informer only (not opened at Nintendo): not used. "First in
  its history": Nintendo's consolidated record starts FY8/1981 (3): not said in the film.

Every number shown or spoken is a constant here with its source; anything computed is asserted. The *_TXT strings are
exactly what goes on screen. Importing this module re-runs every check (run it as a script to print the figures).
Currency: US dollars for the channel; the losses are in Japanese yen (shown as yen).

The film's world is THE ARCADE SCREEN AFTER HOURS (make_board.py, scene.py): one huge pixel screen at night, the type
built from glowing square pixels. TRUE SCALE: 1 block = 1 million consoles shipped: the Wii U's pile is 13.56 blocks,
the Switch's tower 157.20 blocks (the fractions drawn as part-blocks).
"""
from datetime import date

ACCESSED = date(2026, 12, 27)
MID = "\u00b7"

# ------------------------------------------------------------------ sources (name, date, url)
IR_UNITS_URL = "https://www.nintendo.co.jp/ir/en/finance/hard_soft/index.html"           # (1) as of Sep 30, 2026
IR_UNITS_ASOF = date(2026, 9, 30)
HIST_URL = "https://www.nintendo.co.jp/ir/en/finance/historical_data/index.html"          # (2), (3) through FY3/2026
HIST_ASOF = date(2026, 3, 31)
FS2013_URL = "https://www.nintendo.co.jp/ir/pdf/2013/130424e.pdf"                         # (4) Apr 24, 2013
FS2013 = date(2013, 4, 24)
FS2014_URL = "https://www.nintendo.co.jp/ir/pdf/2014/140507e.pdf"                         # (5) May 7, 2014
FS2014 = date(2014, 5, 7)
FS2012_URL = "https://www.nintendo.co.jp/ir/pdf/2012/120426e.pdf"                         # (6) Apr 26, 2012
FS2012 = date(2012, 4, 26)
IWATA_URL = "https://www.nintendo.co.jp/ir/en/events/130425/02.html"                      # (7) Apr 25, 2013
IWATA = date(2013, 4, 25)
SWITCH_PR_URL = "https://www.nintendo.co.jp/corporate/release/en/2017/170113.html"        # (8) Jan 13, 2017
SWITCH_PR = date(2017, 1, 13)

# ------------------------------------------------------------------ hardware shipped, life to date (million units)
WIIU = 13.56                        # (1) as of Sep 30, 2026 (= 1356 ten-thousands in (2), to Mar 31, 2026: final)
SWITCH = 157.20                     # (1) as of Sep 30, 2026
SWITCH_MAR26 = 155.92               # (2) to Mar 31, 2026 (not shown)
SWITCH2 = 26.35                     # (1) as of Sep 30, 2026 (not shown)
DS = 154.02                         # (2) life to date, to Mar 31, 2026 (15402 ten-thousands; sales ended)
GAMEBOY = 118.69                    # (2) 11869 (not shown)
WII = 101.63                        # (2) 10163 (not shown)
assert SWITCH_MAR26 < SWITCH
HIST_TEN_K = {"NES": 6191, "GAME BOY": 11869, "SNES": 4910, "N64": 3293, "GBA": 8151, "GAMECUBE": 2174, "DS": 15402,
              "WII": 10163, "3DS": 7594, "WII U": 1356}                                  # (2), units in ten thousands
assert HIST_TEN_K["DS"] / 100 == DS and HIST_TEN_K["WII U"] / 100 == WIIU and HIST_TEN_K["GAME BOY"] / 100 == GAMEBOY
ALL = {k: v / 100 for k, v in HIST_TEN_K.items()}
ALL.update({"SWITCH": SWITCH, "SWITCH 2": SWITCH2, "3DS": 75.94})                       # newest figures, (1)
assert max(ALL, key=ALL.get) == "SWITCH"                       # "No Nintendo hardware has shipped more"
assert sorted(ALL, key=ALL.get, reverse=True)[1] == "DS"      # "... not even the DS" (the record it passed)
assert min(ALL, key=ALL.get) == "WII U"                       # the Wii U is last in Nintendo's own table (not said)
RATIO = SWITCH / WIIU
assert 11 < RATIO < 12 and f"{RATIO:.1f}" == "11.6"           # "over eleven times the Wii U"

# ------------------------------------------------------------------ launches
WIIU_LAUNCH = date(2012, 11, 18)    # (2) "released on November 18, 2012 (The Americas)"
SWITCH_LAUNCH = date(2017, 3, 3)    # (2), (8) "March 3, 2017"
assert WIIU_LAUNCH.year == 2012 and SWITCH_LAUNCH.year == 2017
assert SWITCH_LAUNCH.weekday() == 4                              # a Friday (not shown)
PAD_INCH = 6.2                      # (6) the Wii U controller's touch screen, inches (not shown)

# ------------------------------------------------------------------ operating profit (million yen), (3)-(6)
OP_FY2011 = 171_076                 # year to Mar 31, 2011 (not shown)
OP_FY2012 = -37_320                 # year to Mar 31, 2012: before the Wii U (not shown, not tied to the Wii U)
OP_FY2013 = -36_410                 # year to Mar 31, 2013 (Wii U launched Nov 2012) (4)
OP_FY2014 = -46_425                 # year to Mar 31, 2014 (5)
OP_FY2015 = 24_770                  # year to Mar 31, 2015: back to a profit (not shown)
assert OP_FY2013 < 0 and OP_FY2014 < 0 and OP_FY2015 > 0
assert date(2012, 4, 1) <= WIIU_LAUNCH <= date(2013, 3, 31)  # the Wii U's first fiscal year = FY3/2013
LOSS13_B = round(-OP_FY2013 / 1000, 1)                         # 36.4 (billion yen)
LOSS14_B = round(-OP_FY2014 / 1000, 1)                         # 46.4
assert (LOSS13_B, LOSS14_B) == (36.4, 46.4)
WIIU_FY2014 = 2.72                  # (5) Wii U hardware shipped in the year to Mar 2014 (not shown)

# ------------------------------------------------------------------ the TRUE-SCALE world
BLOCK = 1.0                         # 1 block = 1 million consoles shipped
WIIU_BLOCKS = WIIU / BLOCK          # 13.56 blocks: 13 whole + a 0.56 part-block
SWITCH_BLOCKS = SWITCH / BLOCK      # 157.20 blocks: 157 whole + a 0.20 part-block
ROW = 10                            # blocks per row in a pile
assert int(WIIU_BLOCKS) == 13 and int(SWITCH_BLOCKS) == 157
assert abs((WIIU_BLOCKS - 13) - 0.56) < 1e-9 and abs((SWITCH_BLOCKS - 157) - 0.20) < 1e-9


# ------------------------------------------------------------------ on-screen text (exactly as drawn)
def m(v):
    return f"{v:.2f}M"


WIIU_TXT = m(WIIU)                                    # "13.56M"
SWITCH_TXT = m(SWITCH)                                # "157.20M"
DS_TXT = m(DS)                                        # "154.02M"
assert (WIIU_TXT, SWITCH_TXT, DS_TXT) == ("13.56M", "157.20M", "154.02M")
RATIO_TXT = f"\u00d7{RATIO:.1f}"                      # "x11.6"
LOSS13_TXT = f"-\u00a5{LOSS13_B:.1f}B"               # "-¥36.4B"
LOSS14_TXT = f"-\u00a5{LOSS14_B:.1f}B"               # "-¥46.4B"

Q_TXT = ["WHY DID THE", "WII U FAIL?"]                # the hook question
WIIU_SUB_TXT = "WII U " + MID + " UNITS SHIPPED, EVER"
NEXT_TXT = "THEN: NINTENDO SWITCH"
NEXT_SUB_TXT = "SHIPPED " + MID + " AS OF SEP 30, 2026"
ASOF_TXT = "AS OF SEP 30, 2026"
SRC_UNITS_TXT = "NINTENDO IR " + MID + " AS OF SEP 30, 2026"
BLOCK_TXT = "1 BLOCK = 1 MILLION CONSOLES"

LAUNCH_YEAR_TXT = "2012"
LAUNCH_TXT = "WII U LAUNCHES"
LAUNCH_SUB_TXT = "NOV 18, 2012 " + MID + " TOUCHSCREEN PAD"
QUOTE_TXT = ["SOME HAVE THE", "MISUNDERSTANDING", "THAT WII U IS", "JUST WII WITH A", "PAD FOR GAMES."]
QUOTE_WHO_TXT = "SATORU IWATA, NINTENDO PRESIDENT"
QUOTE_SRC_TXT = "NINTENDO RESULTS BRIEFING " + MID + " APR 25, 2013"
QUOTE_GLOSS_TXT = "OTHERS SAW THE PAD AS A WII ADD-ON"     # paraphrase of the next sentence (labelled as such)

LOSS_HEAD_TXT = "OPERATING LOSS"
LOSS13_SUB_TXT = "YEAR TO MAR 2013"
LOSS14_SUB_TXT = "YEAR TO MAR 2014"
LOSS_SRC_TXT = "NINTENDO RESULTS " + MID + " APR 2013, MAY 2014"
GAMEOVER_TXT = "GAME OVER?"
CONTINUE_TXT = "CONTINUE?"

SWITCH_YEAR_TXT = "2017"
SWITCH_NAME_TXT = "NINTENDO SWITCH"
SWITCH_DATE_TXT = "MAR 3, 2017"
TV_TXT = "ON THE TV"
HANDS_TXT = "IN YOUR HANDS"
SWITCH_SRC_TXT = "NINTENDO NEWS RELEASE " + MID + " JAN 13, 2017"

HI_HEAD_TXT = "HIGH SCORES"
HI_SUB_TXT = "NINTENDO HARDWARE " + MID + " UNITS SHIPPED"
HI_ROWS = [("1ST", "SWITCH", SWITCH_TXT), ("2ND", "DS", DS_TXT)]
HI_NEW_TXT = "NEW RECORD!"
HI_SRC_TXT = "NINTENDO IR " + MID + " SWITCH: SEP 30, 2026 " + MID + " DS: MAR 31, 2026"

SCALE_HEAD_TXT = "TO SCALE"
WIIU_LBL_TXT = "WII U"
SWITCH_LBL_TXT = "SWITCH"

LESSON_HEAD_TXT = "FLOP ="
LESSON_HEAD2_TXT = "INFORMATION"
RULES_TXT = ["FIND WHAT BUYERS", "DIDN'T GET", "FIX THAT", "KEEP YOUR", "STRENGTHS"]
NFA_TXT = "NOT FINANCIAL ADVICE"

# ------------------------------------------------------------------ fixed lines
SOURCES_TXT = "Sources: Nintendo IR (data to Sep 30, 2026), Nintendo results " + MID + " see description"
DISCLAIMER_TXT = "For education only " + MID + " not financial advice"

if __name__ == "__main__":
    for k, v in sorted(globals().items()):
        if k.isupper():
            print(f"{k:16s} {v}")
