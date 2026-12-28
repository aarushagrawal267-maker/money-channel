"""169_sebi_fno_0_5_percent: every figure the film may say or show (NEW topic, verified 28 Dec 2026).

THE STORY: SEBI's August 2026 study followed individual traders in India's equity futures and options (F&O). Of the
13.25 lakh traders (FY22 cohort) who traded in all five years FY22-FY26, only 0.5% made a profit in every year, while
65.6% lost money in every single year. As 1,000 pawns: 5 gold queens and 656 toppled pawns. From FY22 to FY24
individual traders lost more than Rs 1.8 lakh crore (SEBI, Sep 2024). In FY26, 87.7% of individual traders still lost
money (82.1% even before costs). Of 4.02 crore trader-quarters in FY25-FY26, 84.6% (about 85%) were loss-making, yet
about 88% of traders who had lost more than Rs 10 lakh in FY22-FY24 kept trading in FY25-FY26. SEBI: derivatives
trading is largely a zero-sum activity before transaction costs; individuals paid about Rs 25,000 crore of costs in
each of FY25 and FY26, which pushes the total below zero.

SOURCES (all opened and read 28 Dec 2026; copies in scratch 169/src):
  1. SEBI, Department of Economic and Policy Analysis II (P. Patankar, P. K. Rath), "Trading Behaviour of Individual
     Traders in the Equity Derivatives Segment (FY25-FY26)", August 2026 (released 20 Aug 2026):
     https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1787233601328.pdf
       p7 exec summary: "among traders active throughout FY22-FY26, only 0.5% were profitable in all five years, while
       65.6% incurred losses in every year"; p35 Table 16 (FY22 cohort): 5 years traded = 13.25 lakh traders, 65.6%
       consistent loss-makers, 0.5% consistent profit-makers (95.3% with total P&L < 0).
       p6: "Profitable quarters accounted for only 15% of client-quarter observations, while 85% were loss-making";
       p44-45 sec 5.25 / Table 21: 4.02 crore PAN-quarter observations, 15.4% profitable, 84.6% loss-making.
       p7: "Traders with cumulative losses exceeding Rs 10 lakh during FY22-FY24 had a continuation rate of about
       88%"; p43 sec 5.23: "... continued trading in FY25-FY26".
       p10: "During FY22-FY24 alone, individual traders incurred aggregate net losses exceeding Rs 1.8 lakh crore,
       with around 93% of traders making losses after transaction costs" (citing SEBI's Sep 2024 study, source 4).
       p14 Table 3: % loss-makers FY26, population (78.6 lakh) 87.7%.
  2. SEBI, DEPA II, "Profitability of Individual Traders in the Equity Derivatives Segment (FY25-FY26)", August 2026
     (released 20 Aug 2026): https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1787233506209.pdf
       p5: "Aggregate net losses declined 18% to Rs 91,685 crore in FY26"; "The share of loss-making individuals ...
       to 87.7% in FY26"; average loss per person Rs 1.17 lakh.
       p47: "On a gross basis (before transaction costs), 82.1% of traders made losses in FY26 ... from 82.1% (gross)
       to 87.7% (net) shows the real impact of transaction costs".
       p39 sec 6.15: "Derivatives trading is largely a zero-sum activity before transaction costs, so one
       participant's loss broadly corresponds to another's gain."
       p7: "Individual traders incurred transaction costs of about Rs 25,000 crore in each of FY25 and FY26"; p65
       Chart 39: Rs 24,827 crore (FY25), Rs 24,859 crore (FY26); FY22-FY26 about Rs 1 lakh crore.
  3. SEBI press release "SEBI Studies Indicate Key Trends in Retail Participation, Trading Behaviour and
     Profitability in the Equity Derivatives", 20 Aug 2026 (PR No. 50/2026 on the PDF):
     https://www.sebi.gov.in/media-and-notifications/press-releases/aug-2026/sebi-studies-indicate-key-trends-in-retail-participation-trading-behaviour-and-profitability-in-the-equity-derivatives_103838.html
       A2 Rs 91,685 crore FY26; A3 87.7%; A4 Rs 1.17 lakh; A7 "transaction costs of around Rs 25,000 crore during
       FY26"; B7 "Approximately 85% of trader-quarter observations ... were loss-making".
  4. SEBI press release PR No. 22/2024, "Updated SEBI Study Reveals 93% of Individual Traders Incurred Losses in
     Equity F&O between FY22 and FY24; Aggregate Losses Exceed Rs 1.8 Lakh Crores Over Three Years", 23 Sep 2024:
     https://www.sebi.gov.in/media-and-notifications/press-releases/sep-2024/updated-sebi-study-reveals-93-of-individual-traders-incurred-losses-in-equity-fando-between-fy22-and-fy24-aggregate-losses-exceed-1-8-lakh-crores-over-three-years_86906.html
       "The aggregate losses of individual traders exceeded Rs 1.8 lakh crores over the three-year period between
       FY22 and FY24"; "93% of over 1 crore individual F&O traders incurred average losses ... (inclusive of
       transaction costs)".

  Leads checked:
   - 0.5% profitable all five years FY22-FY26, 65.6% losses every year, 85% of client-quarters loss-making, ~88%
     continuation for cumulative losses over Rs 10 lakh: CONFIRMED (1). The 88% is for losses during FY22-FY24 and
     continuing in FY25-FY26. The 85% is the rounded 84.6% (both shown).
   - FY26 87.7% loss-makers: CONFIRMED (1 Table 3; 2; 3). The lead's '78.6 lakh' is the broker-sample population of
     Table 3 (SEBI's full count is 87.5 lakh active traders): not shown.
   - FY22-FY24 more than Rs 1.8 lakh crore, ~93% loss-makers after costs: CONFIRMED (1 p10; 4).
   - FY26 Rs 91,685 crore, average Rs 1.17 lakh (Moneylife lead, 'govt figures'): CONFIRMED in SEBI's own study and
     press release (2, 3); cited to SEBI, not to Moneylife (its page refuses this machine). Rs 91,685 crore is shown
     small; the average loss is not used.
   - Added from the primary sources: SEBI's own zero-sum sentence (2), 82.1% before costs (2), ~Rs 25,000 crore of
     costs a year (2, 3), 13.25 lakh five-year traders (1 Table 16), 4.02 crore trader-quarters (1 Table 21).
"""
import datetime as dt
from fractions import Fraction

# ------------------------------------------------------------------ sources
BEH_NAME = "SEBI: Trading Behaviour of Individual Traders in the Equity Derivatives Segment (FY25-FY26)"
BEH_URL = "https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1787233601328.pdf"
PROF_NAME = "SEBI: Profitability of Individual Traders in the Equity Derivatives Segment (FY25-FY26)"
PROF_URL = "https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1787233506209.pdf"
PR26_NAME = ("SEBI press release: SEBI Studies Indicate Key Trends in Retail Participation, Trading Behaviour and "
             "Profitability in the Equity Derivatives")
PR26_URL = ("https://www.sebi.gov.in/media-and-notifications/press-releases/aug-2026/sebi-studies-indicate-key-trends-"
            "in-retail-participation-trading-behaviour-and-profitability-in-the-equity-derivatives_103838.html")
PR24_NAME = ("SEBI press release PR No. 22/2024: Updated SEBI Study Reveals 93% of Individual Traders Incurred Losses "
             "in Equity F&O between FY22 and FY24")
PR24_URL = ("https://www.sebi.gov.in/media-and-notifications/press-releases/sep-2024/updated-sebi-study-reveals-93-of-"
            "individual-traders-incurred-losses-in-equity-fando-between-fy22-and-fy24-aggregate-losses-exceed-1-8-lakh-"
            "crores-over-three-years_86906.html")
PUB26 = dt.date(2026, 8, 20)                # both August 2026 studies and their press release
PUB24 = dt.date(2024, 9, 23)
READ_ON = dt.date(2026, 12, 28)

# ------------------------------------------------------------------ the five-year cohort (1: p7, Table 16)
COHORT_LAKH = Fraction("13.25")             # FY22 cohort, traded in all 5 years FY22-FY26 (lakh traders)
COHORT = int(COHORT_LAKH * 100_000)
assert COHORT == 1_325_000
WIN_ALL5_PCT = Fraction("0.5")              # profitable in all five years
LOSS_ALL5_PCT = Fraction("65.6")            # losses in every year
NET_LOSS5_PCT = Fraction("95.3")            # total P&L < 0 over the five years (description only)
YEARS = ["FY22", "FY23", "FY24", "FY25", "FY26"]

# the true-scale hero: 1,000 pawns, one per square of a 25 x 40 mat
PAWNS = 1000
COLS, ROWS = 25, 40
assert COLS * ROWS == PAWNS
WIN_PAWNS = WIN_ALL5_PCT / 100 * PAWNS
LOSS_PAWNS = LOSS_ALL5_PCT / 100 * PAWNS
assert WIN_PAWNS == 5 and LOSS_PAWNS == 656          # exact: 0.5% and 65.6% of 1,000
WIN_PAWNS, LOSS_PAWNS = int(WIN_PAWNS), int(LOSS_PAWNS)
MIXED_PAWNS = PAWNS - WIN_PAWNS - LOSS_PAWNS
assert MIXED_PAWNS == 339
PER_PAWN = COHORT // PAWNS
assert PER_PAWN * PAWNS == COHORT and PER_PAWN == 1325                   # 1 pawn = 1,325 traders
WIN_TRADERS = int(COHORT * WIN_ALL5_PCT / 100)
assert WIN_TRADERS == 6625                                              # about 6,600 people (description only)
WIN_TRADERS_ABOUT = int(round(WIN_TRADERS, -2))
assert WIN_TRADERS_ABOUT == 6600

# ------------------------------------------------------------------ the money lost (4; 1 p10; 2; 3)
LOSS_FY22_24_LAKH_CR = Fraction("1.8")      # "exceeded Rs 1.8 lakh crores" FY22-FY24, net of costs
LOSS_FY22_24_PCT = 93                       # "93% of over 1 crore individual F&O traders" lost
LOSS_FY26_PCT = Fraction("87.7")            # FY26 share of individual traders with a net loss
LOSS_FY26_GROSS_PCT = Fraction("82.1")      # FY26 share with a loss before transaction costs
LOSS_FY26_CR = 91_685                       # FY26 aggregate net loss, Rs crore
assert LOSS_FY26_GROSS_PCT < LOSS_FY26_PCT
assert LOSS_FY26_PCT - LOSS_FY26_GROSS_PCT == Fraction("5.6")           # costs tipped 5.6 points more into loss

# ------------------------------------------------------------------ the twist (1: Table 21, sec 5.23)
QTR_OBS_CR = Fraction("4.02")               # PAN-quarter observations FY25-FY26 (crore)
QTR_LOSS_PCT = Fraction("84.6")             # loss-making quarters
QTR_WIN_PCT = Fraction("15.4")
assert QTR_LOSS_PCT + QTR_WIN_PCT == 100
QTR_LOSS_ROUND = 85                         # SEBI's own rounding (exec summary p6, press release B7); spoken
assert abs(QTR_LOSS_PCT - QTR_LOSS_ROUND) < 1
SHEET_ROWS = 20                             # the scoresheet: 20 rows, each about 5% of all trader-quarters
SHEET_LOSS = 17
assert Fraction(SHEET_LOSS, SHEET_ROWS) * 100 == QTR_LOSS_ROUND
assert round(QTR_LOSS_PCT / 100 * SHEET_ROWS) == SHEET_LOSS             # 84.6% of 20 rows = 16.9 -> 17

CONT_PCT = 88                               # continuation rate, cumulative losses > Rs 10 lakh in FY22-FY24
CONT_LOSS_LAKH = 10
CONT_N = 25                                 # drawn as 25 pawns, 22 of them carry on into FY25-FY26
CONT_ON = 22
assert Fraction(CONT_ON, CONT_N) * 100 == CONT_PCT
assert Fraction(100, CONT_N) == 4 and Fraction(100, SHEET_ROWS) == 5          # 1 PAWN = 4%, 1 ROW = 5%

# ------------------------------------------------------------------ the lesson (2: sec 6.15, p7)
ZERO_SUM_QUOTE = "largely a zero-sum activity before transaction costs"
COSTS_CR = 25_000                           # "about Rs 25,000 crore in each of FY25 and FY26"
COSTS_FY25_CR, COSTS_FY26_CR = 24_827, 24_859           # Chart 39
assert all(abs(x - COSTS_CR) / COSTS_CR < 0.01 for x in (COSTS_FY25_CR, COSTS_FY26_CR))
EX_AMT = 100                                # EXAMPLE: one trader's -Rs 100 is another's +Rs 100
assert -EX_AMT + EX_AMT == 0


# ------------------------------------------------------------------ number formats
def inr(n):
    """Indian digit grouping: 91685 -> '91,685', 125000 -> '1,25,000'."""
    s = str(int(n))
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:])
        head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts + [tail])


assert inr(91685) == "91,685" and inr(1325000) == "13,25,000" and inr(25000) == "25,000" and inr(1325) == "1,325"


def pct(f):
    return f"{float(f):g}%"


assert pct(WIN_ALL5_PCT) == "0.5%" and pct(LOSS_ALL5_PCT) == "65.6%" and pct(LOSS_FY26_PCT) == "87.7%"
RUPEE = "\u20b9"
DASH = "\u2013"
MID = " \u00b7 "

# ------------------------------------------------------------------ every string on screen
# A  the hook (frame 0) and the loop
Q_TXT = ["DO F&O TRADERS", "MAKE MONEY?"]
HOOK_BIG = pct(WIN_ALL5_PCT)                                            # 0.5%
HOOK_KICK = "PROFITED IN ALL 5 YEARS"
HOOK_SRC = f"TRADERS ACTIVE FY22{DASH}FY26{MID}SEBI STUDY, AUG 2026"
# B  the five rounds (line 2)
B_HEAD = f"{float(COHORT_LAKH):g} LAKH TRADERS"                                   # 13.25 LAKH TRADERS
B_SUB = "TRADED IN ALL 5 YEARS"
B_ROUNDS = [(f"ROUND {i + 1}", y) for i, y in enumerate(YEARS)]
B_SRC = f"FY22 COHORT{MID}SEBI, AUG 2026"
# C  the mat (lines 3-5)
C_HEAD = f"{inr(PAWNS)} PAWNS"                                          # 1,000 PAWNS
C_EQ = f"1 PAWN = {inr(PER_PAWN)} TRADERS"                              # 1 PAWN = 1,325 TRADERS
C_LOSS_BIG = str(LOSS_PAWNS)                                            # 656
C_LOSS_TXT = "LOST MONEY EVERY YEAR"
C_LOSS_SUB = f"{pct(LOSS_ALL5_PCT)} OF THEM{MID}FY22{DASH}FY26"
C_WIN_BIG = str(WIN_PAWNS)                                              # 5
C_WIN_TXT = "PROFIT EVERY YEAR"
C_WIN_SUB = f"{pct(WIN_ALL5_PCT)}{MID}FY22{DASH}FY26"
# D  three years of losses (line 6)
D_LBL = f"NET LOSS{MID}FY22{DASH}FY24"
D_BIG = f"{RUPEE}{float(LOSS_FY22_24_LAKH_CR):g}"                                 # ₹1.8
D_UNIT = "LAKH CRORE"
D_OVER = "MORE THAN"
D_SUB = f"INDIVIDUAL TRADERS{MID}{LOSS_FY22_24_PCT}% OF THEM LOST"
D_SRC = "SEBI, SEP 2024"
# E  FY26 (line 7)
E_LBL = "LOST MONEY IN FY26"
E_BIG = pct(LOSS_FY26_PCT)                                              # 87.7%
E_SUB = f"OF INDIVIDUAL TRADERS{MID}NET LOSS {RUPEE}{inr(LOSS_FY26_CR)} CRORE"
E_SRC = "SEBI, AUG 2026"
# F  the scoresheet (line 8)
F_HEAD = "TRADER-QUARTERS"
F_BIG = f"{QTR_LOSS_ROUND}%"                                            # 85%
F_TXT = "WERE LOSS-MAKING"
F_SUB = f"{pct(QTR_LOSS_PCT)} OF {float(QTR_OBS_CR):g} CRORE{MID}FY25{DASH}FY26"
F_ROW = "1 ROW = 5%"
F_LOSS, F_WIN = "0-1", "1-0"
# G  kept trading (line 9)
G_HEAD = f"LOST OVER {RUPEE}{CONT_LOSS_LAKH} LAKH"
G_HEAD_SUB = f"FY22{DASH}FY24{MID}1 PAWN = 4%"
G_BIG = f"{CONT_PCT}%"                                                  # 88%
G_TXT = "KEPT TRADING"
G_SUB = f"IN FY25{DASH}FY26"
G_LEFT = "STOPPED"
# H  zero-sum before costs (line 10)
H_HEAD = "BEFORE COSTS"
H_LOSS = f"\u2212{RUPEE}{EX_AMT}"
H_GAIN = f"+{RUPEE}{EX_AMT}"
H_SUM = f"SUM {RUPEE}0"
H_EX = "EXAMPLE"
H_QUOTE = f"SEBI: \u201c{ZERO_SUM_QUOTE.upper()}\u201d"
# I  costs (line 11)
I_SUM = f"SUM BELOW {RUPEE}0"
I_BIG = f"{RUPEE}{inr(COSTS_CR)} CRORE"                                 # ₹25,000 CRORE
I_TXT = "IN COSTS A YEAR"
I_SUB = "BROKERAGE \u00b7 STT \u00b7 EXCHANGE FEES \u00b7 GST"
I_SRC = f"INDIVIDUAL TRADERS{MID}FY25 AND FY26 EACH{MID}SEBI, AUG 2026"
I_GROSS = f"LOSS-MAKERS FY26: {pct(LOSS_FY26_GROSS_PCT)} BEFORE COSTS, {pct(LOSS_FY26_PCT)} AFTER"
# the fixed lines
SOURCES_TXT = "SOURCES: SEBI STUDIES (AUG 2026) AND SEBI (SEP 2024) \u00b7 SEE DESCRIPTION"
DISCLAIMER_TXT = "FOR EDUCATION ONLY \u00b7 NOT INVESTMENT ADVICE"
