"""170_meta_reality_labs_83b: every figure the film may say or show (NEW topic, verified 28 Dec 2026).

THE STORY: Meta's Reality Labs segment (virtual, augmented and mixed reality: headsets, glasses, software) has
reported an operating loss in every year since Meta began reporting it (2020 comparatives, first published with the
Q4 2021 results). The six yearly losses 2020-2025 add up to about $83.6 billion; 2025 alone was $19.19 billion, on
revenue of only $2.21 billion. Facebook renamed itself Meta on 28 Oct 2021 to bet on the metaverse. The twist: Meta
still made $60.46 billion of net income in 2025, because advertising on Facebook, Instagram and WhatsApp brought in
$196.2 billion (97.6% of revenue). Meta's own outlook (Jan 2026): Reality Labs operating losses in 2026 "similar to
2025 levels". Lesson: only a business with a cash machine can afford losses this size; everyone else should test small.

SOURCES (all opened and read 28 Dec 2026; each a Meta press release on investor.atmeta.com, the primary source):
  1. Meta, "Meta Reports Fourth Quarter and Full Year 2025 Results", 28 Jan 2026:
     https://investor.atmeta.com/investor-news/press-release-details/2026/Meta-Reports-Fourth-Quarter-and-Full-Year-2025-Results/default.aspx
       FY2025 revenue $200,966M; net income $60,458M; advertising $196,175M; Family of Apps revenue $198,759M,
       income from operations $102,469M; Reality Labs revenue $2,207M (2024: $2,146M), income (loss) from operations
       $(19,193)M (2024: $(17,729)M). CFO outlook: 2026 total expenses $162-169 billion, "with Reality Labs operating
       losses remaining similar to 2025 levels".
  2. Meta, "Meta Reports Fourth Quarter and Full Year 2024 Results", 29 Jan 2025:
     https://investor.atmeta.com/investor-news/press-release-details/2025/Meta-Reports-Fourth-Quarter-and-Full-Year-2024-Results/default.aspx
       Reality Labs income (loss) from operations FY2024 $(17,729)M, FY2023 $(16,120)M.
  3. Meta, "Meta Reports Fourth Quarter and Full Year 2023 Results; Initiates Quarterly Dividend", 1 Feb 2024:
     https://investor.atmeta.com/investor-news/press-release-details/2024/Meta-Reports-Fourth-Quarter-and-Full-Year-2023-Results-Initiates-Quarterly-Dividend/default.aspx
       FY2023 $(16,120)M, FY2022 $(13,717)M.
  4. Meta, "Meta Reports Fourth Quarter and Full Year 2022 Results", 1 Feb 2023:
     https://investor.atmeta.com/investor-news/press-release-details/2023/Meta-Reports-Fourth-Quarter-and-Full-Year-2022-Results/default.aspx
       FY2022 $(13,717)M, FY2021 $(10,193)M.
  5. Meta, "Meta Reports Fourth Quarter and Full Year 2021 Results", 2 Feb 2022:
     https://investor.atmeta.com/investor-news/press-release-details/2022/Meta-Reports-Fourth-Quarter-and-Full-Year-2021-Results/default.aspx
       FY2021 $(10,193)M, FY2020 $(6,623)M; "Beginning in the fourth quarter of 2021, we report our financial results
       based on two reportable segments" (Family of Apps, Reality Labs).
  6. Meta Newsroom, "Introducing Meta: A Social Technology Company", 28 Oct 2021:
     https://about.fb.com/news/2021/10/facebook-company-is-now-meta/
       the company brand becomes Meta; its focus is to "bring the metaverse to life".

  Leads checked:
   - FY2025 revenue $200.97B, net income $60.46B, 2026 guidance 'similar to 2025': CONFIRMED (1).
   - Reality Labs 2025 loss $19.19B vs $17.73B in 2024, 2025 revenue about $2.21B (GamesBeat lead): CONFIRMED in
     Meta's own release (1); GamesBeat itself answers 403 to this machine, so it is not cited.
   - Yearly losses 2020-2025 summing to about $83.6B (Outlook Respawn lead, 31 Jan 2026): CONFIRMED from Meta's
     releases (1-5). Changed: the lead's $13.71B and $17.72B are truncations; Meta's figures $13,717M and $17,729M
     round to $13.72B and $17.73B. Exact sum $83,575M = $83.6B (asserted below).
   - Added from the primary sources: advertising $196.2B = 97.6% of revenue (1), the rename date (6).
"""
import datetime as dt
from fractions import Fraction

# ------------------------------------------------------------------ sources
R25_NAME = "Meta: Meta Reports Fourth Quarter and Full Year 2025 Results"
R25_URL = ("https://investor.atmeta.com/investor-news/press-release-details/2026/"
           "Meta-Reports-Fourth-Quarter-and-Full-Year-2025-Results/default.aspx")
R24_NAME = "Meta: Meta Reports Fourth Quarter and Full Year 2024 Results"
R24_URL = ("https://investor.atmeta.com/investor-news/press-release-details/2025/"
           "Meta-Reports-Fourth-Quarter-and-Full-Year-2024-Results/default.aspx")
R23_NAME = "Meta: Meta Reports Fourth Quarter and Full Year 2023 Results; Initiates Quarterly Dividend"
R23_URL = ("https://investor.atmeta.com/investor-news/press-release-details/2024/"
           "Meta-Reports-Fourth-Quarter-and-Full-Year-2023-Results-Initiates-Quarterly-Dividend/default.aspx")
R22_NAME = "Meta: Meta Reports Fourth Quarter and Full Year 2022 Results"
R22_URL = ("https://investor.atmeta.com/investor-news/press-release-details/2023/"
           "Meta-Reports-Fourth-Quarter-and-Full-Year-2022-Results/default.aspx")
R21_NAME = "Meta: Meta Reports Fourth Quarter and Full Year 2021 Results"
R21_URL = ("https://investor.atmeta.com/investor-news/press-release-details/2022/"
           "Meta-Reports-Fourth-Quarter-and-Full-Year-2021-Results/default.aspx")
NEWS_NAME = "Meta Newsroom: Introducing Meta: A Social Technology Company"
NEWS_URL = "https://about.fb.com/news/2021/10/facebook-company-is-now-meta/"
PUB25 = dt.date(2026, 1, 28)
PUB24 = dt.date(2025, 1, 29)
PUB23 = dt.date(2024, 2, 1)
PUB22 = dt.date(2023, 2, 1)
PUB21 = dt.date(2022, 2, 2)
RENAME = dt.date(2021, 10, 28)
READ_ON = dt.date(2026, 12, 28)

# ------------------------------------------------------------------ Reality Labs, income (loss) from operations, $M
YEARS = [2020, 2021, 2022, 2023, 2024, 2025]
RL_LOSS_M = {2020: 6_623,      # (5) FY2021 release, 2 Feb 2022
             2021: 10_193,     # (5) and (4)
             2022: 13_717,     # (4) FY2022 release, 1 Feb 2023, and (3)
             2023: 16_120,     # (3) FY2023 release, 1 Feb 2024, and (2)
             2024: 17_729,     # (2) FY2024 release, 29 Jan 2025, and (1)
             2025: 19_193}     # (1) FY2025 release, 28 Jan 2026
RL_REV_M = {2024: 2_146, 2025: 2_207}                   # (1) Reality Labs revenue
TOTAL_M = sum(RL_LOSS_M.values())
assert TOTAL_M == 83_575                                # the six yearly losses, 2020-2025
TOTAL_B = round(Fraction(TOTAL_M, 1000), 1)
assert TOTAL_B == Fraction("83.6")                      # $83.6 billion
assert all(RL_LOSS_M[a] < RL_LOSS_M[b] for a, b in zip(YEARS, YEARS[1:]))     # 'lost more every year'
B2 = {y: f"{v / 1000:.2f}" for y, v in RL_LOSS_M.items()}                      # tower labels, two decimals
assert B2 == {2020: "6.62", 2021: "10.19", 2022: "13.72", 2023: "16.12", 2024: "17.73", 2025: "19.19"}
assert sum(Fraction(v) for v in B2.values()) == Fraction("83.57")                 # the labels add up to 83.57 ...
assert round(sum(Fraction(v) for v in B2.values()), 1) == TOTAL_B                 # ... which is $83.6B too
B1 = {y: f"{v / 1000:.1f}" for y, v in RL_LOSS_M.items()}                      # spoken, one decimal
assert B1[2020] == "6.6" and B1[2025] == "19.2"
LOSS25_B = Fraction("19.2")
assert round(Fraction(RL_LOSS_M[2025], 1000), 1) == LOSS25_B
REV25_B = Fraction("2.2")
assert round(Fraction(RL_REV_M[2025], 1000), 1) == REV25_B
assert RL_REV_M[2025] < RL_LOSS_M[2025] / 8              # the loss was more than 8x the revenue (not shown)

# ------------------------------------------------------------------ Meta as a whole, FY2025 (1)
REV_M = 200_966
NET_M = 60_458
ADS_M = 196_175
FOA_REV_M = 198_759
FOA_OP_M = 102_469
NET_B = Fraction("60.5")
assert round(Fraction(NET_M, 1000), 1) == NET_B         # spoken 'sixty point five billion'
NET_B2 = f"{NET_M / 1000:.2f}"
assert NET_B2 == "60.46"
ADS_PCT = round(Fraction(ADS_M * 100, REV_M), 1)
assert ADS_PCT == Fraction("97.6")                      # ads = 97.6% of revenue
ADS_B = round(Fraction(ADS_M, 1000), 1)
assert ADS_B == Fraction("196.2")
assert FOA_REV_M + RL_REV_M[2025] == REV_M              # the two segments make up the revenue
GUIDE_QUOTE = "similar to 2025 levels"                  # (1): "with Reality Labs operating losses remaining similar
                                                        # to 2025 levels"

# ------------------------------------------------------------------ the true-scale blocks: 1 block = $1 billion
BLOCK_B = 1
TOWERS = {y: Fraction(v, 1000) for y, v in RL_LOSS_M.items()}          # tower heights in blocks (exact)
assert sum(TOWERS.values()) == Fraction(TOTAL_M, 1000)
NET_BLOCKS = Fraction(NET_M, 1000)                       # 60.458 green blocks
LOSS25_BLOCKS = TOWERS[2025]                             # 19.193 red blocks
WALL_W = 5                                               # D: both walls five blocks wide
assert int(NET_BLOCKS) // WALL_W == 12 and int(LOSS25_BLOCKS) // WALL_W == 3
assert round(NET_BLOCKS / LOSS25_BLOCKS, 1) == Fraction("3.2")          # the profit wall is 3.2x the loss wall


# ------------------------------------------------------------------ number formats
def usd_b(x, d=1):
    return f"${float(x):.{d}f}B"


assert usd_b(TOTAL_B) == "$83.6B" and usd_b(NET_B) == "$60.5B"
DASH = "\u2013"
MID = " \u00b7 "

# ------------------------------------------------------------------ every string on screen
# A  the hook (frame 0) and the loop
Q_TXT = ["HOW MUCH", "HAS META", "LOST ON THE", "METAVERSE?"]
HOOK_BIG = f"${float(TOTAL_B):g}"                                        # $83.6
HOOK_UNIT = "BILLION"
HOOK_KICK = f"REALITY LABS LOSSES{MID}2020{DASH}2025"
HOOK_25 = f"${float(LOSS25_B):g}B IN 2025 ALONE"                          # $19.2B IN 2025 ALONE
# C  the towers (lines 2-7)
C_HEAD = "REALITY LABS"
C_SUB = "OPERATING LOSS EACH YEAR"
C_KEY = "1 BLOCK = $1 BILLION"
C_LBL = {y: f"${B2[y]}B" for y in YEARS}                                 # $6.62B ... $19.19B
C_YEAR = {y: str(y) for y in YEARS}
C_SRC = "META ANNUAL RESULTS, FY2020" + DASH + "FY2025"
C_TOTAL = f"${float(TOTAL_B):g}"                                         # $83.6
C_TOTAL_UNIT = "BILLION"
C_TOTAL_SUB = f"6 YEARS{MID}{float(TOTAL_B):g} BLOCKS{MID}2020{DASH}2025"
C_REN_OLD = "FACEBOOK"
C_REN_NEW = "\u2192 META"
C_REN_DATE = "RENAMED OCT 28, 2021"
C_PHOTO_CR = "FACEBOOK HQ SIGN, MENLO PARK" + MID + "PHOTO: ANTHONY QUINTANO / CC BY 2.0"
C_REV = f"${float(REV25_B):g}B"                                          # $2.2B
C_REV_TXT = "REVENUE 2025"
C_LOSS_TXT = "LOSS 2025"
# D  the cash machine (lines 8-11)
D_Q = ["WHO COVERS", "THE BILL?"]
D_APPS = ["FACEBOOK", "INSTAGRAM", "WHATSAPP"]
D_ADS = "ADS"
D_ADS_AMT = f"${float(ADS_B):g}B"                                     # $196.2B
D_ADS_SUB = f"{float(ADS_PCT):g}% OF META'S REVENUE{MID}FY2025"          # 97.6% OF META'S REVENUE · FY2025
D_NET = f"${float(NET_B):g} BILLION"                                     # $60.5 BILLION
D_NET_TXT = "META'S PROFIT, 2025"
D_NET_SUB = f"NET INCOME ${NET_B2}B{MID}FY2025"
D_LOSS = f"${float(LOSS25_B):g}B"
D_LOSS_TXT = ["REALITY LABS", "LOSS, 2025"]
D_26 = "2026?"
D_26_TXT = ["\u201cSIMILAR TO", "2025 LEVELS\u201d"]
D_26_SRC = "META, JAN 28, 2026"
D_KEY = C_KEY
# E  the lesson (lines 12-13)
E_HEAD = "THE LESSON"
E_L1 = ["BETS THIS BIG", "NEED A", "CASH MACHINE"]
E_L2 = "EVERYONE ELSE:"
E_L3 = ["START WITH", "A SMALL TEST"]
# the fixed lines
SOURCES_TXT = "SOURCES: META QUARTERLY RESULTS (2022\u20132026) \u00b7 SEE DESCRIPTION"
DISCLAIMER_TXT = "FOR EDUCATION ONLY \u00b7 NOT FINANCIAL ADVICE"
