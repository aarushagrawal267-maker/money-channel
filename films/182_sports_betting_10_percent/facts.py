"""182_sports_betting_10_percent: every figure the film may say or show (NEW topic, verified 30 Dec 2026).

THE STORY: In 2025 Americans legally wagered $166.94 billion on sports and US commercial sportsbooks kept $16.96
billion of it as revenue (a record, +22.8%): a national "hold" of 10.16%, up 98 basis points from 9.18% in 2024.
So the house kept $10.16 of every $100 bet. How: the price. On a standard point spread both sides are priced at
-110: risk $110 to win $100. Two bettors on opposite sides put in $220; the winner gets $210 back; the book keeps
$10 whichever side wins. So a bettor can win half the bets and still lose: 100 bets of $110, 50 wins -> +$5,000,
50 losses -> -$5,500 = -$500 (break-even needs 52.38% wins). Lesson: the edge works on volume; the more you bet,
the closer your result tends to the house's edge. (Hold is an industry-wide average, not a per-bettor guarantee.)

SOURCES (opened and read 30 Dec 2026; text copies in scratch 182/src/)
  1. American Gaming Association (AGA), "Commercial Gaming Revenue Tracker, CY 2025" (PDF, released with the press
     release of 26 Feb 2026): https://www.americangaming.org/wp-content/uploads/2026/03/CY-2025_CGRT.pdf
     "Sports betting revenue rose 22.8% year-over-year to $16.96 billion"; "Nationally, hold increased 98 basis
     points to 10.16% in 2025."; "Americans legally wagered $166.94 billion on sports in 2025, up 11.0% from the
     previous year."
  2. AGA press release, "Commercial Gaming Revenue Hits $78.7 Billion in 2025, Driving Record $18.1 Billion in
     Gaming Taxes Nationwide", 26 Feb 2026:
     https://www.americangaming.org/commercial-gaming-revenue-hits-78-7-billion-in-2025-driving-record-18-1-billion/
     "Sports Betting revenue rose to $16.96 billion, a 22.8 percent increase, on a total handle of $166.94 billion
     (+11.0 percent)."; commercial gaming "$78.72 billion in gross gaming revenue (GGR)" (not used on screen).
  3. AGA press release, "2024 Commercial Gaming Revenue Reaches $71.9B, Marking Fourth-Straight Year of Record
     Revenue", 19 Feb 2025:
     https://www.americangaming.org/2024-commercial-gaming-revenue-reaches-71-9b-marking-fourth-straight-year-of-record-revenue/
     "In 2024, nationwide sports betting revenue reached $13.71 billion, a 25.4% increase from 2023's record of
     11.04 billion." -> $16.96 billion (2025) is above both earlier records: "a record" (asserted below).
  4. FOX Sports, "What Is Vig in Sports Betting and How Does It Work" (updated 27 Apr 2026):
     https://www.foxsports.com/stories/betting/what-is-the-vig
     "The most common way vig appears is through the standard -110 pricing on point spreads and totals."; "That means
     you must risk $110 to win $100 on either side."; "At standard -110 pricing, you need to win approximately
     52.38% of your bets just to break even."
  5. Legal Sports Report (Brad Szalach), "What Is Vig In Sports Betting?" (last updated 14 Dec 2026):
     https://www.legalsportsreport.com/sports-betting/vigorish/
     "One bettor wagers $110 on Team A, and another wagers $110 on Team B."; "The sportsbook's cut, then, is $10.";
     the vig "helps to make sure that the book makes money regardless of how a game goes".
  6. National Council on Problem Gambling, National Problem Gambling Helpline (read 30 Dec 2026):
     https://ncpgambling.org/help-treatment/national-helpline-1-800-522-4700/  "Call. 1-800-MY-RESET"; "Text.
     1-800-MY-RESET"; "call, text and chat services 24/7/365". (1-800-GAMBLER moved to another council in Sep 2025:
     not used.)

  Leads checked:
   - $16.96 billion (+22.8%) on handle of $166.94 billion (ESPN, Feb 2026): the ESPN page returns nothing to this
     machine (HTTP 202, empty); its headline ("Sports betting hits record $16.96 billion in revenue in 2025") shows
     in search results. CONFIRMED in the primary source, the AGA tracker (1) and release (2).
   - Hold 10.2% in 2025 said by an AGA research VP (Covers, Feb 2026): the Covers page confirms $16.96B (+22.8%),
     $166.94B (+11%), but has NO hold figure and names no research VP. REPLACED by the AGA tracker's own words (1):
     "hold increased 98 basis points to 10.16% in 2025".
   - Implied hold about 10.2% in 2025, up from 9.2% in 2024 (Legal Sports Report, article 263300, dated 14 May 2026,
     not Feb): CONFIRMED in substance, but that article uses AGA's later State of the States 2026 total ($16.89B,
     +22.6%, which leaves out tribal sportsbooks and Florida). The film uses AGA's tracker throughout (1): 10.16%
     and 10.16 - 0.98 = 9.18% for 2024 (spoken "nine point two").
   - Commercial gaming revenue $78.7 billion in 2025 (AGA): CONFIRMED (2) ($78.72B); not used in the film.
   - The working title's "$10.20 of every $100" over-states the precision (10.2% is a rounding of 10.16%): the film
     says $10.16, AGA's own figure.
   - No parlay-hold figure is used (the brief: it would need a named state-regulator source).
"""

# ------------------------------------------------------------------ sources
AGA_NAME = "American Gaming Association: Commercial Gaming Revenue Tracker, CY 2025"
AGA_URL = "https://www.americangaming.org/wp-content/uploads/2026/03/CY-2025_CGRT.pdf"
AGA_PUB = "Feb 26, 2026"
AGAPR_NAME = "American Gaming Association: 'Commercial Gaming Revenue Hits $78.7 Billion in 2025' (press release)"
AGAPR_URL = "https://www.americangaming.org/commercial-gaming-revenue-hits-78-7-billion-in-2025-driving-record-18-1-billion/"
AGAPR_PUB = "Feb 26, 2026"
AGA24_NAME = "American Gaming Association: '2024 Commercial Gaming Revenue Reaches $71.9B' (press release)"
AGA24_URL = ("https://www.americangaming.org/2024-commercial-gaming-revenue-reaches-71-9b-marking-fourth-straight-"
             "year-of-record-revenue/")
AGA24_PUB = "Feb 19, 2025"
FOX_NAME = "FOX Sports: 'What Is Vig in Sports Betting and How Does It Work'"
FOX_URL = "https://www.foxsports.com/stories/betting/what-is-the-vig"
FOX_PUB = "updated Apr 27, 2026"
LSR_NAME = "Legal Sports Report (Brad Szalach): 'What Is Vig In Sports Betting?'"
LSR_URL = "https://www.legalsportsreport.com/sports-betting/vigorish/"
LSR_PUB = "updated Dec 14, 2026"
NCPG_NAME = "National Council on Problem Gambling: National Problem Gambling Helpline"
NCPG_URL = "https://ncpgambling.org/help-treatment/national-helpline-1-800-522-4700/"
NCPG_PUB = "read Dec 30, 2026"

# ------------------------------------------------------------------ figures
YEAR = 2025
HANDLE_B = 166.94                  # $ billion legally wagered on sports in 2025 (1), (2)
REV_B = 16.96                      # $ billion sportsbook revenue 2025 (1), (2)
REV_GROWTH_PCT = 22.8              # +22.8% vs 2024 (1), (2)
HOLD_PCT = 10.16                   # national hold 2025 (1)
HOLD_UP_BP = 98                    # "increased 98 basis points" (1)
REV24_B = 13.71                    # 2024 sports betting revenue, a record then (3)
REV23_B = 11.04                    # "2023's record of 11.04 billion" (3)
RISK = 110                         # standard -110: risk $110 ... (4), (5)
WIN = 100                          # ... to win $100 (4)
ODDS = -110
BREAKEVEN_PCT = 52.38              # (4)
HELPLINE = "1-800-MY-RESET"        # (6)

# ------------------------------------------------------------------ computed (asserted)
HOLD24_PCT = round(HOLD_PCT - HOLD_UP_BP / 100, 2)
assert HOLD24_PCT == 9.18                                       # 2024 hold: 10.16 - 0.98
assert round(HOLD24_PCT, 1) == 9.2                              # spoken "nine point two percent"
assert abs(REV_B / HANDLE_B * 100 - HOLD_PCT) < 0.005           # 16.96 / 166.94 = 10.159% ~ AGA's 10.16%
PER_100 = HOLD_PCT                                              # $ kept of every $100 bet
assert f"${PER_100:.2f}" == "$10.16"
assert round(HANDLE_B) == 167                                   # spoken "about a hundred sixty-seven billion"
assert REV_B > REV24_B > REV23_B                                # "a record"
assert abs(REV_B / (1 + REV_GROWTH_PCT / 100) - 13.81) < 0.01   # implied (revised) 2024 base, check only
POT = 2 * RISK                                                  # two bettors, opposite sides
PAYOUT = RISK + WIN                                             # the winner's stake back plus the win
KEEP = POT - PAYOUT
assert (POT, PAYOUT, KEEP) == (220, 210, 10)
EDGE_PCT = KEEP / POT * 100                                     # = 4.545...% of all money bet at -110
assert abs(EDGE_PCT - 4.545) < 0.001
assert abs(RISK / PAYOUT * 100 - BREAKEVEN_PCT) < 0.005         # 110 / 210 = 52.38%
N_BETS, N_WINS = 100, 50
N_LOSS = N_BETS - N_WINS
WON = N_WINS * WIN
LOST = N_LOSS * RISK
NET = WON - LOST
assert (WON, LOST, NET) == (5000, 5500, -500)
STAKED = N_BETS * RISK
assert abs(-NET / STAKED * 100 - (RISK - WIN) / 2 / RISK * 100) < 1e-9   # -500 / 11,000 = the -110 edge per $ risked
assert abs(-NET / STAKED * 100 - 4.545) < 0.001

# the true-scale field: 100 yards = every $100 bet (1 yard = $1); also 100 yards = the year's $166.94 billion
YARDS = 100
HOUSE_YD = PER_100 / 100 * YARDS                                # 10.16 yards
HOUSE24_YD = HOLD24_PCT / 100 * YARDS                           # 9.18 yards
assert abs(HOUSE_YD - 10.16) < 1e-9 and abs(HOUSE24_YD - 9.18) < 1e-9
assert abs(REV_B / HANDLE_B * YARDS - HOUSE_YD) < 0.005         # $16.96B of $166.94B is the same 10.16 yards
YD_B = HANDLE_B / YARDS                                         # one yard of the year = $1.67 billion
assert abs(YD_B - 1.6694) < 1e-9


def sim_paths(n_paths=40, n=10000, seed=182, samples=120):
    """The lesson's chart (an ILLUSTRATION, labelled as one): n_paths simulated bettors, each making n coin-flip
    (50/50) bets of $110 at -110. Returns (ks, paths): ks = log-spaced bet counts 1..n, and for each bettor the running
    result per dollar staked (in %) after ks[i] bets. Deterministic (seed). Every path tends to -4.55% (EDGE_PCT)."""
    import math
    import random
    rng = random.Random(seed)
    ks = sorted({max(1, round(math.exp(math.log(n) * i / (samples - 1)))) for i in range(samples)})
    paths = []
    for _ in range(n_paths):
        tot, k_i, out = 0.0, 0, []
        for k in range(1, n + 1):
            tot += WIN if rng.random() < 0.5 else -RISK
            if k == ks[k_i]:
                out.append(tot / (k * RISK) * 100)
                k_i += 1
                if k_i == len(ks):
                    break
        paths.append(out)
    return ks, paths


# ------------------------------------------------------------------ on-screen strings
DOT = " \u00b7 "
MINUS = "\u2212"
ARROW = "\u2192"

# A: the hook (frame 0; line 1, line 12)
A_Q1 = "HOW DO SPORTSBOOKS"
A_Q2 = "MAKE MONEY?"
A_BIG = f"${PER_100:.2f}"                                       # $10.16
A_SUB = "KEPT PER $100 BET"
A_NOTE = f"US SPORTSBOOKS{DOT}{YEAR}{DOT}AGA"
A_HOUSE = "THE HOUSE"
A_KEY = "1 YARD = $1"
A_LINE = f"{HOUSE_YD:.2f} YD"
assert A_BIG == "$10.16"

# B: the whole field (lines 2-4)
B_BIG = f"${HANDLE_B:.2f}"                                      # $166.94
B_BIG2 = "BILLION BET"
B_NOTE = "LEGAL US SPORTS BETS"
B_NOTE2 = f"{YEAR}{DOT}AGA, FEB 2026"
B_KEY = "THE WHOLE FIELD = ALL OF IT"
C_BIG = f"${REV_B:.2f}"                                         # $16.96
C_BIG2 = "BILLION KEPT"
C_TAG = "A RECORD"
C_NOTE = f"+{REV_GROWTH_PCT}% VS 2024{DOT}AGA, FEB 2026"
D_HEAD = "THE HOLD"
D_OLD = f"{HOLD24_PCT:.2f}%"                                    # 9.18%
D_OLD_Y = "2024"
D_NEW = f"{HOLD_PCT:.2f}%"                                      # 10.16%
D_NEW_Y = "2025"
D_NOTE = f"UP {HOLD_UP_BP} BASIS POINTS{DOT}AGA"
assert (D_OLD, D_NEW) == ("9.18%", "10.16%")

# E: the price (lines 5-8)
E_HEAD = "THE PRICE"
E_ODDS = f"{MINUS}{abs(ODDS)}"                                  # -110
E_NOTE = f"STANDARD POINT-SPREAD ODDS{DOT}FOX SPORTS, 2026"
E_RISK = f"BET ${RISK}"
E_WIN = f"PROFIT ${WIN}"
F_SIDE_A = "SIDE A"
F_SIDE_B = "SIDE B"
F_STAKE = f"${RISK}"
F_POT = f"${POT} IN"
G_WIN = f"TO THE WINNER: ${PAYOUT}"
H_KEEP = f"THE HOUSE: ${KEEP}"
H_EITHER = "IF A WINS OR IF B WINS"
H_NOTE = f"= {EDGE_PCT:.1f}% OF THE ${POT}{DOT}LSR, 2026"
assert H_NOTE.startswith("= 4.5%")

# I: the twist (lines 9-10)
I_HEAD1 = "50% WINS"
I_HEAD2 = "STILL A LOSS"
I_GRID = f"{N_BETS} BETS OF ${RISK} AT {MINUS}{abs(ODDS)}"
I_WON = f"{N_WINS} WINS  +${WON:,}"
I_LOST = f"{N_LOSS} LOSSES  {MINUS}${LOST:,}"
I_NET = f"{MINUS}${-NET}"
I_NET_SUB = "AFTER 100 BETS"
I_BE = f"BREAK-EVEN: {BREAKEVEN_PCT}% WINS"
assert (I_WON, I_LOST, I_NET) == ("50 WINS  +$5,000", "50 LOSSES  \u2212$5,500", "\u2212$500")

# J: the lesson (line 11)
J_HEAD = "THE EDGE WORKS ON VOLUME"
J_T1 = "MORE BETS:"
J_T2 = "RESULTS NARROW"
J_T3 = "ONTO THE EDGE"
J_EDGE = f"{MINUS}{EDGE_PCT:.1f}% PER $ BET AT {MINUS}{abs(ODDS)}"
J_SIM = "ILLUSTRATION: 40 SIMULATED BETTORS, 50/50 BETS AT \u2212110"
J_X0, J_X1 = "1 BET", "10,000 BETS"
J_HOLD = "THE 10.16% HOLD IS AN INDUSTRY AVERAGE, NOT A PER-BETTOR RULE"
J_HELP = f"GAMBLING PROBLEM? CALL OR TEXT {HELPLINE} (US, NCPG)"

# fixed lines (all film long)
SOURCES_TXT = "SOURCES: AGA (FEB 2026), FOX SPORTS, LEGAL SPORTS REPORT \u00b7 SEE DESCRIPTION"
DISCLAIMER_TXT = f"EDUCATIONAL ONLY \u00b7 NOT FINANCIAL ADVICE \u00b7 HELP: {HELPLINE} (US)"
