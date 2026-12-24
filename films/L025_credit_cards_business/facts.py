"""L025_credit_cards_business: every figure the film may show or say.

REMAKE of L004_credit_cards_business (owner order, 15 Dec 2026: no new research; owner order for this film, 21 Dec
2026: OLD RESEARCH ONLY). The constants, derived numbers, asserts and source comments between the two ==== markers
below are copied VERBATIM from pipeline/specs/L004_credit_cards_business.py (sources checked there on 2026-11-22);
nothing is added there. Below the second marker: film-only checks (on-screen rounded forms, the pad unit, labels,
dates as the old spec states them): arithmetic on those same figures, every one asserted.
Importing this module re-runs every assert (and prints the old spec's one summary line).

DATING (keep it honest, as the old spec did; the film airs Fri 1 Jan 2027): every figure is as of its own date.
  - card balances $1.29T: Q3 2026 (New York Fed, released Nov 10, 2026)
  - the card rate 22.36%: Q3 2026, PRELIMINARY (Fed G.19, Nov 6, 2026 release), commercial-bank card plans, accounts
    assessed interest
  - interest $160B, fees $31.3B, rewards $47.5B, purchases $3.6T, the revolving / minimum-payer / late-fee shares and
    rewards by credit tier: 2024 DATA (CFPB report to Congress, Dec 30, 2025)
  - swipe fees: Visa's published US default rates EFFECTIVE OCT 24, 2026 (card present; large merchants can negotiate
    lower; stores also pay network and processor fees not shown)
  - Visa: FISCAL 2026 (year ended Sept 30, 2026; 10-K filed Nov 5, 2026)
  - Capital One: 2024 (its 2025 10-K, filed Feb 19, 2026; 2025 is distorted by the Discover acquisition, May 2025)
  - the Boston Fed transfer: a 2010 study; the Fed working paper's $15B: Jan 2023 (the authors' views, not the Fed's)
  - Costco: fiscal 2026 (see L001_costco.py)
The examples ($100 purchase, $5,000 balance kept a year, $1,000 a month on a 2% cash-back card) are EXAMPLES, labelled
on screen; the 2% card is not a product. No card or bank is recommended.

Old spec docstring (verbatim):

Long-form L004: How credit card companies really make money.

Sources (checked 2026-11-22):
  [NYF] New York Fed, Household Debt and Credit Report, Q3 2026 (press release Nov 10, 2026):
        credit card balances $1.285T ("$1.29 trillion"), up $22B from Q2 2026.
  [G19] Federal Reserve G.19 Consumer Credit release, Nov 6, 2026, Terms of Credit table,
        commercial bank credit card plans, accounts assessed interest (%): 2021 16.45, 2022 17.91,
        2023 22.15, 2024 22.89, 2025 22.32, Q3 2026 (preliminary) 22.36. All accounts Q3 2026: 21.19.
  [CFPB] CFPB, The Consumer Credit Card Market (report to Congress, Dec 30, 2025; data for 2024):
        interest assessed $160B in 2024 vs $105B in 2022 (+52%); cardholders +9.5%; fees $31.3B
        (late $17.0B, annual $8.7B, other $5.6B); fees = 16% of the cost of cards; ~50% of accounts
        revolve; ~15% of general purpose cardholders pay only the minimum (highest since at least 2015);
        purchase volume $3.6T; rewards earned $47.5B; rewards redeemed by tier (Figure 103, 2024):
        superprime $18.5B, prime plus $16.6B, prime $5.0B, below-prime $2.9B; deep subprime hold ~14% of
        accounts but generate 40% of late fees, superprime + prime plus hold 59% of accounts and pay 7.8%.
  [VIRF] Visa USA Interchange Reimbursement Fees, rates effective Oct 24, 2026 (Visa's published default
        rates; large merchants can negotiate lower). Consumer credit, card present:
        Retail Credit-Performance Threshold III: All Other Products 1.51% + $0.10, Traditional Rewards
        1.65% + $0.10, Signature Preferred 2.10% + $0.10, Infinite (spend qualified) 2.30% + $0.10.
        Signature Preferred: Supermarket Tier I 1.65% + $0.05, Travel 2.40% + $0.10, Restaurant 2.60%.
  [V10K] Visa FY2026 Form 10-K (fiscal year ended Sep 30, 2026; filed Nov 5, 2026) and Q4 FY2026
        earnings release (8-K, Oct 27, 2026), $ millions: net revenue 45,903; net income 23,504;
        service 19,918; data processing 23,374; international 15,251; other 5,677; client incentives
        (18,317); nominal payments volume FY2026 $15,338B. "Visa is not a financial institution. We do
        not issue cards, extend credit or set rates and fees for account holders..." "Generally, IRFs
        are paid by acquirers to issuers."
  [COF] Capital One 2025 Form 10-K (filed Feb 19, 2026), Table 8 Credit Card Business Results, 2024
        column ($ millions): net interest income 22,088; non-interest income 6,076; total net revenue
        28,164; provision for credit losses 10,272; non-interest expense 13,576; pre-tax 4,316; tax 1,024;
        net income 3,292; net charge-off rate 5.88%. Note 18: interchange fees, net (consolidated, 2024)
        4,882, "presented net of customer reward expenses of ... $9.0 billion" (2024). 2024 is used
        because 2025 is distorted by the Discover acquisition (May 2025).
  [FRB] Agarwal, Presbitero, Silva & Wix, "Who Pays For Your Rewards? Redistribution in the Credit Card
        Market", Federal Reserve FEDS 2023-007 (Jan 2023): ~$15B a year redistributed from poorer/less
        educated to richer/more educated areas. (Authors' views, not the Fed's.)
  [BOS] Schuh, Shy & Stavins, "Who Gains and Who Loses from Credit Card Payments?", Boston Fed Public
        Policy Discussion Paper 10-3 (2010): each cash-using household pays $149 a year to card-using
        households; each card-using household receives $1,133.
  [CARD] Credit CARD Act of 2009 / Regulation Z 12 CFR 1026.5(b)(2)(ii): statements must be mailed or
        delivered at least 21 days before the payment due date.
  [L001] Costco FY2026 net income $9,226M on revenue $303,154M (see L001_costco.py)."""

# ==================================================================== VERBATIM from pipeline/specs/L004_credit_cards_business.py
# ---- [NYF]
CARD_BAL = 1.285e12
CARD_BAL_QOQ = 22e9
# ---- [G19]
APR_HIST = {2021: 16.45, 2022: 17.91, 2023: 22.15, 2024: 22.89, 2025: 22.32, 2026: 22.36}  # 2026 = Q3 prelim
APR = APR_HIST[2026] / 100
APR_ALL = 21.19 / 100
# ---- [CFPB]
INTEREST_24, INTEREST_22 = 160e9, 105e9
FEES_24 = 31.3e9
LATE_24, ANNUAL_24, OTHER_FEES_24 = 17.0e9, 8.7e9, 5.6e9
REVOLVE_SHARE = 0.50
MIN_ONLY_SHARE = 0.15
PURCHASES_24 = 3.6e12
REWARDS_24 = 47.5e9
REDEEMED = {"Superprime": 18.5e9, "Prime plus": 16.6e9, "Prime": 5.0e9, "Below prime": 2.9e9}
DEEP_SUB_ACCTS, DEEP_SUB_LATE = 0.14, 0.40
TOP_ACCTS, TOP_LATE = 0.59, 0.078
# ---- [VIRF] (rate, fixed $) on a $100 card-present purchase
SALE = 100
IRF = {"Basic": (0.0151, 0.10), "Rewards": (0.0165, 0.10), "Premium": (0.0210, 0.10), "Top tier": (0.0230, 0.10)}
IRF_PREMIUM_BY_STORE = {"Supermarket": (0.0165, 0.05), "Retail store": (0.0210, 0.10),
                        "Travel": (0.0240, 0.10), "Restaurant": (0.0260, 0.0)}
# ---- [V10K] $
V_REV, V_NI = 45_903e6, 23_504e6
V_GROSS = {"service": 19_918e6, "data": 23_374e6, "intl": 15_251e6, "other": 5_677e6}
V_INCENTIVES = 18_317e6
V_PAY_VOL = 15_338e9
# ---- [COF] 2024 credit card business, $
C_NII, C_NONII, C_REV = 22_088e6, 6_076e6, 28_164e6
C_PROV, C_EXP, C_PRETAX, C_TAX, C_NI = 10_272e6, 13_576e6, 4_316e6, 1_024e6, 3_292e6
C_NCO_RATE = 0.0588
C_IX_NET, C_REWARDS = 4_882e6, 9.0e9
# ---- [FRB], [BOS], [CARD], [L001]
REDISTRIB = 15e9
CASH_PAYS, CARD_GETS = 149, 1133
GRACE_MIN_DAYS = 21
COSTCO_MARGIN = 9_226e6 / 303_154e6

# ---- derived numbers (every spoken one is asserted)
fee = {k: round(SALE * r + f, 2) for k, (r, f) in IRF.items()}
fee_store = {k: round(SALE * r + f, 2) for k, (r, f) in IRF_PREMIUM_BY_STORE.items()}
assert fee == {"Basic": 1.61, "Rewards": 1.75, "Premium": 2.20, "Top tier": 2.40}, fee   # "a dollar sixty", "two forty"
assert fee_store == {"Supermarket": 1.70, "Retail store": 2.20, "Travel": 2.50, "Restaurant": 2.60}, fee_store
store_keeps = SALE - fee["Premium"]
assert abs(store_keeps - 97.80) < 1e-9                    # "ninety-seven dollars and eighty cents"
assert 50e9 < 0.02 * PURCHASES_24 < 100e9                 # "tens of billions of dollars"
assert 1.28e12 < CARD_BAL < 1.30e12                       # "one point two nine trillion" (NY Fed rounds to $1.29T)
interest_5k = 5000 * APR
assert abs(interest_5k - 1118) < 0.5                      # "about eleven hundred dollars a year"
assert 3.0 < interest_5k / 365 < 3.1                      # "roughly three dollars a day"
interest_growth = INTEREST_24 / INTEREST_22 - 1
assert 0.52 <= interest_growth < 0.53                     # "up fifty-two percent"
assert abs(LATE_24 + ANNUAL_24 + OTHER_FEES_24 - FEES_24) < 1e6   # fee breakdown ties out
assert 0.16 <= FEES_24 / (INTEREST_24 + FEES_24) < 0.17   # matches CFPB's "16 percent of the cost"
c_interest_share = C_NII / C_REV
assert 0.78 < c_interest_share < 0.79                     # "almost four out of every five dollars"
assert abs(C_NII + C_NONII - C_REV) < 1e6
assert abs(C_REV - C_PROV - C_EXP - C_PRETAX) < 1e6       # waterfall ties out
assert abs(C_PRETAX - C_TAX - C_NI) < 1e6
c_margin = C_NI / C_REV
assert 0.115 < c_margin < 0.12                            # "about twelve cents"
assert 0.055 < C_NCO_RATE < 0.06                          # "nearly six percent"
c_ix_gross = C_IX_NET + C_REWARDS
rewards_of_ix = C_REWARDS / c_ix_gross
assert 0.64 < rewards_of_ix < 0.67                        # "about two of every three swipe-fee dollars"
assert 13.8e9 < c_ix_gross < 13.95e9                      # "$13.9B"
rewards_vs_cost = REWARDS_24 / (INTEREST_24 + FEES_24)
assert 0.24 < rewards_vs_cost < 0.26                      # "about a quarter"
top2 = (REDEEMED["Superprime"] + REDEEMED["Prime plus"]) / sum(REDEEMED.values())
assert 0.80 < top2 < 0.83                                 # "about four out of every five"
v_margin = V_NI / V_REV
assert 0.51 < v_margin < 0.52                             # "about fifty-one cents"
assert abs(sum(V_GROSS.values()) - V_INCENTIVES - V_REV) < 1e6   # Visa revenue ties out
v_per_100 = V_REV / V_PAY_VOL * 100
assert 0.29 < v_per_100 < 0.31                            # "about thirty cents per hundred dollars"
assert 15e12 < V_PAY_VOL < 15.5e12                        # "over fifteen trillion dollars"
assert 0.029 < COSTCO_MARGIN < 0.031                      # "about three cents"
rewards_2pct = 1000 * 12 * 0.02
assert rewards_2pct == 240                                # "two hundred and forty dollars"
assert interest_5k / rewards_2pct > 4                     # "more than four times over"
net_carry = rewards_2pct - interest_5k
assert abs(net_carry + 878) < 0.5                         # "-$878"
print(f"interest $5k {interest_5k:.0f}; growth {interest_growth:.1%}; COF interest {c_interest_share:.1%} "
      f"margin {c_margin:.1%}; rewards/ix {rewards_of_ix:.1%}; top2 {top2:.1%}; visa {v_margin:.1%} "
      f"{v_per_100:.2f}c/$100; rewards/cost {rewards_vs_cost:.1%}")
# ==================================================================== end of the verbatim block

# ==================================================================== film-only checks (stage 1, 21 Dec 2026)
# Everything below is arithmetic on the figures above, rounded for the screen; every rounding is asserted.
BN = 1e9


def B(v, d=1):
    """$ billions for the screen: B(160e9, 0) -> '$160B', B(31.3e9) -> '$31.3B'."""
    return f"${v / BN:,.{d}f}B"


def T(v, d=2):
    """$ trillions: T(1.285e12) -> '$1.29T'"""
    return f"${v / 1e12:.{d}f}T"


def USD(v, d=2):
    """dollars and cents: USD(2.2) -> '$2.20'"""
    return f"${v:,.{d}f}"


# ---- the film's unit: ONE GOLD PAD = $1 BILLION (a PCB contact pad; a HOLLOW pad = money that went elsewhere)
PAD = 1e9
UNIT = "ONE PAD = $1 BILLION"
def pads(v):
    return v / PAD
INT24_PADS, FEES24_PADS = pads(INTEREST_24), pads(FEES_24)
assert INT24_PADS == 160 and abs(FEES24_PADS - 31.3) < 1e-9
PAID24 = INTEREST_24 + FEES_24                       # what cardholders paid in 2024: interest + fees
assert abs(PAID24 - 191.3e9) < 1e6

# ---- dates and sources as the old spec states them (on screen with every figure)
D_CFPB = "2024 DATA"
SRC_CFPB = "CFPB, THE CONSUMER CREDIT CARD MARKET · DEC 30, 2025 · 2024 DATA"
SRC_CFPB_S = "CFPB REPORT · DEC 2025 · 2024 DATA"
SRC_NYF = "NEW YORK FED, HOUSEHOLD DEBT AND CREDIT · Q3 2026 · NOV 10, 2026"
SRC_G19 = "FEDERAL RESERVE G.19 · NOV 6, 2026 · CARD PLANS, ACCOUNTS ASSESSED INTEREST"
SRC_VIRF = "VISA USA INTERCHANGE REIMBURSEMENT FEES · RATES EFFECTIVE OCT 24, 2026"
D_VIRF = "RATES EFFECTIVE OCT 24, 2026"
SRC_V10K = "VISA FORM 10-K · FISCAL YEAR TO SEPT 30, 2026 · FILED NOV 5, 2026"
D_VISA = "FISCAL 2026 · YEAR TO SEPT 30, 2026"
SRC_COF = "CAPITAL ONE 2025 FORM 10-K · FILED FEB 19, 2026 · 2024 FIGURES"
D_COF = "CAPITAL ONE · CARD BUSINESS · 2024"
SRC_FRB = "AGARWAL, PRESBITERO, SILVA & WIX · FEDERAL RESERVE FEDS 2023-007 · JAN 2023 · THE AUTHORS' VIEWS"
SRC_BOS = "SCHUH, SHY & STAVINS · BOSTON FED PUBLIC POLICY DISCUSSION PAPER 10-3 · 2010"
SRC_CARD = "CREDIT CARD ACT OF 2009 · REGULATION Z, 12 CFR 1026.5(b)(2)(ii)"
SRC_COSTCO = "COSTCO FY2026: NET INCOME $9.2B ON $303.2B REVENUE"
assert f"${9_226e6 / BN:.1f}B" == "$9.2B" and f"${303_154e6 / BN:.1f}B" == "$303.2B"

# ---- chapter 1 (I · ONE TAP): the hook, the five parties, network vs bank, the tap in order
INT24_S = B(INTEREST_24, 0)                          # "$160B"   (spoken: one hundred and sixty billion)
FEES24_S = B(FEES_24)                                # "$31.3B"  (spoken: thirty-one billion)
assert (INT24_S, FEES24_S) == ("$160B", "$31.3B")
assert round(FEES_24 / BN) == 31                     # the voice says "thirty-one billion dollars in fees"
HOOK_Q = ("WHO REALLY", "PAYS?")
TAP = SALE                                           # the example purchase: $100
TAP_S = USD(TAP, 0)
assert TAP_S == "$100"
EXAMPLE = "AN EXAMPLE PURCHASE"
# the five parties (the voice names them; the screen shows the trade names: issuer, acquirer, merchant)
PARTIES = [("YOU", "CARDHOLDER"), ("YOUR BANK", "THE ISSUER"), ("NETWORK", "E.G. VISA, MASTERCARD"),
           ("STORE", "THE MERCHANT"), ("STORE'S BANK", "THE ACQUIRER")]
assert len(PARTIES) == 5                             # "Every card payment involves five parties."
# Visa's own words (V10K), typeset as an excerpt (a recreation quoting only the real words; the old spec quotes
# the sentence with "..." after "account holders")
Q_VISA = ("Visa is not a financial institution. We do not issue cards, extend credit or set rates and fees for "
          "account holders")
Q_VISA_MARK = "We do not issue cards, extend credit or set rates and fees"
assert Q_VISA_MARK in Q_VISA
Q_IRF = "Generally, IRFs are paid by acquirers to issuers."   # V10K: the swipe fee's direction (chapter II)

# ---- chapter 2 (II · THE SWIPE FEE)
FEE_S = {k: USD(v) for k, v in fee.items()}         # $1.61 / $1.75 / $2.20 / $2.40
assert FEE_S == {"Basic": "$1.61", "Rewards": "$1.75", "Premium": "$2.20", "Top tier": "$2.40"}
RATE_S = {k: f"{r * 100:.2f}% + {int(round(f * 100))}¢" for k, (r, f) in IRF.items()}
assert RATE_S["Premium"] == "2.10% + 10¢" and RATE_S["Basic"] == "1.51% + 10¢"
TIER_NAMES = {"Basic": "TRADITIONAL (ALL OTHER)", "Rewards": "TRADITIONAL REWARDS", "Premium": "SIGNATURE PREFERRED",
              "Top tier": "INFINITE (SPEND QUALIFIED)"}   # Visa's own product names behind the old labels
STORE_FEE_S = {k: USD(v) for k, v in fee_store.items()}
assert STORE_FEE_S == {"Supermarket": "$1.70", "Retail store": "$2.20", "Travel": "$2.50", "Restaurant": "$2.60"}
KEEPS_S = USD(store_keeps)                           # "$97.80"
assert KEEPS_S == "$97.80"
PREMIUM_PCT = IRF["Premium"][0] * 100                # 2.1 %: "two point one percent of the sale, plus ten cents"
assert abs(PREMIUM_PCT - 2.1) < 1e-9 and IRF["Premium"][1] == 0.10
PURCH_S = T(PURCHASES_24, 1)                         # "$3.6T"
assert PURCH_S == "$3.6T"
CUT2_V = 0.02 * PURCHASES_24                         # "a cut of around 2%": $72B -> "tens of billions"
assert CUT2_V == 72e9
CUT2_S = "TENS OF BILLIONS"

# ---- chapter 3 (III · THE NETWORK'S SLICE)
V_VOL_S = T(V_PAY_VOL, 1)                           # "$15.3T"  (spoken: over fifteen trillion)
V_REV_S, V_NI_S = B(V_REV), B(V_NI)                 # "$45.9B", "$23.5B"
V_INC_S = B(V_INCENTIVES)                           # "$18.3B"
assert (V_VOL_S, V_REV_S, V_NI_S, V_INC_S) == ("$15.3T", "$45.9B", "$23.5B", "$18.3B")
V_PER100_S = f"{v_per_100 * 100:.0f}¢"              # "30¢" per $100 paid
V_MARGIN_S = f"{v_margin * 100:.0f}¢"               # "51¢" per $1 of revenue
COSTCO_S = f"{COSTCO_MARGIN * 100:.0f}¢"            # "3¢"
assert (V_PER100_S, V_MARGIN_S, COSTCO_S) == ("30¢", "51¢", "3¢")

# ---- chapter 4 (IV · THE INTEREST ENGINE)
GRACE_S = f"{GRACE_MIN_DAYS}+ DAYS"                  # "21+ DAYS"
BAL_S = "$1.29T"                                    # the NY Fed's own rounding of $1.285T ("$1.29 trillion")
assert abs(CARD_BAL / 1e12 - 1.29) <= 0.005 + 1e-12
QOQ_S = "+" + B(CARD_BAL_QOQ, 0)                    # "+$22B" from Q2 2026
assert (BAL_S, QOQ_S) == ("$1.29T", "+$22B")
APR_S = f"{APR * 100:.2f}%"                         # "22.36%"
APR_HIST_S = {y: f"{v:.2f}%" for y, v in APR_HIST.items()}
assert APR_S == "22.36%" and APR_HIST_S[2021] == "16.45%"
assert 16.25 < APR_HIST[2021] < 16.75               # "about sixteen and a half percent"
assert APR_HIST[2023] > 22 and all(v > 22 for y, v in APR_HIST.items() if y >= 2023)   # "passed 22 ... stayed there"
INT5K_S = USD(interest_5k, 0)                       # "$1,118" (spoken: about eleven hundred dollars)
PER_DAY_S = f"≈ ${interest_5k / 365:.0f}"           # "≈ $3" a day
assert (INT5K_S, PER_DAY_S) == ("$1,118", "≈ $3")
INT22_S = B(INTEREST_22, 0)                         # "$105B" (2022)
GROWTH_S = f"+{interest_growth * 100:.0f}%"         # "+52%"
HOLDERS_S = "+9.5%"                                 # cardholders, 2022 -> 2024 (CFPB): "less than ten percent"
assert (INT22_S, GROWTH_S) == ("$105B", "+52%")
REVOLVE_S, MIN_ONLY_S = f"≈ {REVOLVE_SHARE:.0%}", f"≈ {MIN_ONLY_SHARE:.0%}"   # "≈ 50%", "≈ 15%"
C_REV_S, C_NII_S, C_NONII_S = B(C_REV), B(C_NII), B(C_NONII)    # "$28.2B", "$22.1B", "$6.1B"
assert (C_REV_S, C_NII_S, C_NONII_S) == ("$28.2B", "$22.1B", "$6.1B")
assert 0.75 < c_interest_share < 0.8                # "almost four of every five dollars"

# ---- chapter 5 (V · WHO PAYS FOR REWARDS)
LATE_S, ANNUAL_S, OTHER_S = B(LATE_24), B(ANNUAL_24), B(OTHER_FEES_24)     # "$17.0B", "$8.7B", "$5.6B"
assert (LATE_S, ANNUAL_S, OTHER_S) == ("$17.0B", "$8.7B", "$5.6B")
LOW_ACCTS_S, LOW_LATE_S = f"{DEEP_SUB_ACCTS:.0%}", f"{DEEP_SUB_LATE:.0%}"  # "14%", "40%"  (deep subprime)
TOP_ACCTS_S, TOP_LATE_S = f"{TOP_ACCTS:.0%}", f"{TOP_LATE * 100:.1f}%"     # "59%", "7.8%" (superprime + prime plus)
assert (LOW_ACCTS_S, LOW_LATE_S, TOP_ACCTS_S, TOP_LATE_S) == ("14%", "40%", "59%", "7.8%")
assert TOP_LATE < 0.08                              # "and pay under eight percent"
REWARDS_S = B(REWARDS_24)                           # "$47.5B"
PAID24_S = B(PAID24)                                # "$191.3B"
QUARTER_S = f"≈ {rewards_vs_cost:.0%}"              # "≈ 25%": "only about a quarter"
assert (REWARDS_S, PAID24_S, QUARTER_S) == ("$47.5B", "$191.3B", "≈ 25%")
C_IX_GROSS_S, C_REWARDS_S, C_IX_NET_S = B(c_ix_gross), B(C_REWARDS), B(C_IX_NET)   # "$13.9B", "$9.0B", "$4.9B"
assert (C_IX_GROSS_S, C_REWARDS_S, C_IX_NET_S) == ("$13.9B", "$9.0B", "$4.9B")
TWO_OF_3_S = f"{rewards_of_ix:.0%}"                 # "65%": "about two of every three swipe-fee dollars"
assert TWO_OF_3_S == "65%"
REDEEMED_S = {k: B(v) for k, v in REDEEMED.items()} # $18.5B / $16.6B / $5.0B / $2.9B
assert REDEEMED_S == {"Superprime": "$18.5B", "Prime plus": "$16.6B", "Prime": "$5.0B", "Below prime": "$2.9B"}
assert REDEEMED["Below prime"] < 3e9               # "under three billion"
TOP2_S = f"{top2:.0%}"                              # "82%": "about four of every five reward dollars"
assert TOP2_S == "82%"
REDISTRIB_S = B(REDISTRIB, 0) + " A YEAR"           # "$15B A YEAR"
CASH_PAYS_S, CARD_GETS_S = f"−${CASH_PAYS}", f"+${CARD_GETS:,}"   # "−$149", "+$1,133" per household per year
assert (REDISTRIB_S, CASH_PAYS_S, CARD_GETS_S) == ("$15B A YEAR", "−$149", "+$1,133")

# ---- chapter 6 (VI · THE BOTTOM LINE) and the finale
C_PROV_S, C_EXP_S, C_TAX_S, C_NI_S, C_PRETAX_S = B(C_PROV), B(C_EXP), B(C_TAX), B(C_NI), B(C_PRETAX)
assert (C_PROV_S, C_EXP_S, C_TAX_S, C_NI_S, C_PRETAX_S) == ("$10.3B", "$13.6B", "$1.0B", "$3.3B", "$4.3B")
C_MARGIN_S = f"{c_margin * 100:.0f}¢"               # "12¢" per $1 of revenue
NCO_S = f"{C_NCO_RATE * 100:.2f}%"                  # "5.88%": "nearly six percent"
assert (C_MARGIN_S, NCO_S) == ("12¢", "5.88%")
SPEND_MO = 1000                                     # the example: $1,000 a month on a 2% cash-back card
CASHBACK = 0.02
assert SPEND_MO * 12 * CASHBACK == rewards_2pct == 240
REWARDS_2_S = f"+${rewards_2pct:.0f}"               # "+$240" a year
NET_CARRY_S = f"−${-net_carry:,.0f}"                # "−$878" a year
assert (REWARDS_2_S, NET_CARRY_S) == ("+$240", "−$878")
assert interest_5k / rewards_2pct > 4               # "more than four times the rewards"
EXAMPLE_CARD = "AN EXAMPLE CARD, NOT A PRODUCT"

# ---- the chapter titles (the bus connectors J2..J6 between the columns) and payoffs (the chips U1..U6)
CHAPTERS = {1: ("I", "ONE TAP", "FIVE PARTIES"),
            2: ("II", "THE SWIPE FEE", "RATES OF OCT 24, 2026"),
            3: ("III", "THE NETWORK'S SLICE", "VISA · FISCAL 2026"),
            4: ("IV", "INTEREST AND FEES", "2021–2026"),
            5: ("V", "WHO PAYS FOR REWARDS", "2024 DATA"),
            6: ("VI", "THE BOTTOM LINE", "2024")}
PAYOFF = {1: ("I · ONE TAP", "NETWORK: THE RAILS", "YOUR BANK: THE LOAN"),
          2: ("II · THE SWIPE FEE", "$2.20 OF EVERY $100", "PAID BY THE STORE, IN YOUR PRICES"),
          3: ("III · THE NETWORK", "≈ 30¢ PER $100", "51¢ PROFIT PER $1"),
          4: ("IV · INTEREST AND FEES", "22.36% · Q3 2026", "$160B + $31.3B IN 2024"),
          5: ("V · REWARDS", "PAID BY MANY", "COLLECTED BY THE FEW"),
          6: ("VI · THE BOTTOM LINE", "PAY IN FULL", "BE THE CHEAPEST CUSTOMER")}
assert PAYOFF[2][1].startswith(FEE_S["Premium"]) and PAYOFF[4][1].startswith(APR_S) and INT24_S in PAYOFF[4][2]
DISCLAIMER = "Figures: NY Fed, Federal Reserve, CFPB, Visa & Capital One filings · education, not financial advice"
# the voice's spans of time (lint: no year may step back after chapter I, so the voice says spans, the screen the years)
assert 2024 - 2015 == 9                             # line 55: "the highest share in at least nine years" (2024 data, since at least 2015)
assert 2026 - 2021 == 5                             # line 59: "Five years earlier" (Q3 2026 vs 2021)
assert 2024 - 2022 == 2                             # line 64: "up fifty-two percent in just two years" (2022 -> 2024)
assert 2023 - 2021 == 2                             # line 60: "Within two years it passed twenty-two" (2021 16.45 -> 2023 22.15)

# ==================================================================== film-only checks (stage 2, 21 Dec 2026): chapters II and III
# Arithmetic on the verbatim figures above, rounded for the screen; every rounding asserted. Nothing new is sourced here.
# ---- chapter 2 (II · THE SWIPE FEE)
TIERS = [("Basic", "BASIC", "plain"), ("Rewards", "REWARDS", "rewards"), ("Premium", "PREMIUM", "premium"),
         ("Top tier", "TOP TIER", "top")]                       # (IRF key, the old video's label, the PayCard drawing)
assert [k for k, _, _ in TIERS] == list(IRF) == list(TIER_NAMES)
FEE_MAX = 2.50                                       # ch2 C's fee meters' full scale ($): every card tier's fee fits
assert max(fee.values()) < FEE_MAX
assert sorted(fee.values()) == [fee[k] for k, _, _ in TIERS]      # "the fancier the card, the bigger the fee"
PREM_FEE = fee["Premium"]                            # $2.20 on the $100 example (premium rewards card, retail)
PREM_FRAC = PREM_FEE / SALE                          # 2.2 % of the $100 bar
assert abs(PREM_FRAC - 0.022) < 1e-12
FORMULA_S = ("2.10%", "× $100", "+ 10¢", "= " + FEE_S["Premium"])   # 2.10% x $100 + 10¢ = $2.20
assert FORMULA_S[0] == f"{IRF['Premium'][0] * 100:.2f}%" and abs(SALE * IRF["Premium"][0] + IRF["Premium"][1] - PREM_FEE) < 1e-9
assert FORMULA_S[3] == "= $2.20" and int(round(IRF["Premium"][1] * 100)) == 10
STORES = [("Supermarket", "SUPERMARKET"), ("Retail store", "RETAIL STORE"), ("Travel", "TRAVEL"), ("Restaurant", "RESTAURANT")]
assert [k for k, _ in STORES] == list(IRF_PREMIUM_BY_STORE)
RATE_STORE_S = {k: f"{r * 100:.2f}%" + (f" + {int(round(f_ * 100))}¢" if f_ else "") for k, (r, f_) in IRF_PREMIUM_BY_STORE.items()}
assert RATE_STORE_S == {"Supermarket": "1.65% + 5¢", "Retail store": "2.10% + 10¢", "Travel": "2.40% + 10¢", "Restaurant": "2.60%"}
assert fee_store["Retail store"] == fee["Premium"]  # the same premium card at a plain retail store: B's $2.20
KEEPS_FRAC = store_keeps / SALE                      # 97.8 % of the bar goes on to the store
assert abs(KEEPS_FRAC + PREM_FRAC - 1) < 1e-12
CUT2_PADS = pads(CUT2_V)                             # ≈ 2% x $3.6T drawn as pads (no "$72B" typed: the voice says
assert CUT2_PADS == 72 and 10 <= CUT2_PADS < 100     # "tens of billions"; 72 pads ARE tens of billions)
IRF_NOTE = "IRF = INTERCHANGE REIMBURSEMENT FEE"
SRC_VIRF_2 = "VISA USA DEFAULT RATES · CONSUMER CREDIT · RETAIL · CARD PRESENT"
NEGOTIATE = "LARGE STORES CAN NEGOTIATE LOWER RATES"   # [VIRF] "large merchants can negotiate lower"
NOT_SHOWN = "STORES ALSO PAY NETWORK AND PROCESSOR FEES (NOT SHOWN)"   # the DATING header: "stores also pay ... not shown"
# ---- chapter 3 (III · THE NETWORK'S SLICE)
V_GROSS_TOT = sum(V_GROSS.values())                  # revenue before client incentives
V_GROSS_S = B(V_GROSS_TOT)
V_LINES_S = [("SERVICE", B(V_GROSS["service"])), ("DATA PROCESSING", B(V_GROSS["data"])),
             ("INTERNATIONAL", B(V_GROSS["intl"])), ("OTHER", B(V_GROSS["other"]))]
assert V_GROSS_S == "$64.2B"
assert V_LINES_S == [("SERVICE", "$19.9B"), ("DATA PROCESSING", "$23.4B"), ("INTERNATIONAL", "$15.3B"), ("OTHER", "$5.7B")]
V_REV_PADS, V_NI_PADS, V_INC_PADS, V_GROSS_PADS = pads(V_REV), pads(V_NI), pads(V_INCENTIVES), pads(V_GROSS_TOT)
assert abs(V_REV_PADS + V_INC_PADS - V_GROSS_PADS) < 0.01 and V_NI_PADS < V_REV_PADS
assert (round(V_REV_PADS, 1), round(V_NI_PADS, 1), round(V_INC_PADS, 1), round(V_GROSS_PADS, 1)) == (45.9, 23.5, 18.3, 64.2)
V_SLICE_FRAC = v_per_100 / 100                       # 30¢ of a $100 bar: 0.3 %
assert 0.0029 < V_SLICE_FRAC < 0.0031
V_MARGIN_FRAC, COSTCO_FRAC = v_margin, COSTCO_MARGIN   # 51¢ and 3¢ of a $1 bar
assert 0.51 < V_MARGIN_FRAC < 0.52 and 0.029 < COSTCO_FRAC < 0.031
V_PER100_LBL = "≈ " + V_PER100_S                     # "≈ 30¢"
SRC_COSTCO_2 = "COSTCO FY2026 · NET INCOME $9.2B ON $303.2B REVENUE"
assert SRC_COSTCO_2.split(" · ")[1] == SRC_COSTCO.split(": ")[1]
V_KEEP_S = f"{V_NI_S} ON {V_REV_S} REVENUE"          # "$23.5B ON $45.9B REVENUE"
assert V_KEEP_S == "$23.5B ON $45.9B REVENUE"

# ==================================================================== film-only checks (stage 3, 21 Dec 2026): chapters IV and V
# Arithmetic on the verbatim figures above, rounded for the screen; every rounding asserted. Nothing new is sourced here.
# ---- chapter 4 (IV · INTEREST AND FEES)
GRACE_PADS = GRACE_MIN_DAYS                          # 4A: the delay line, one test pad = one day (21 pads)
assert GRACE_PADS == 21 and GRACE_S == "21+ DAYS"
ZERO_S = "$0"                                        # 4A: interest on purchases when the full balance is paid by the due
                                                     # date (most cards; the old spec's script: "you pay no interest")
REVOLVE_LEDS = round(REVOLVE_SHARE * 100)            # 4B: 50 of 100 LEDs (accounts that revolve)
MIN_ONLY_LEDS = round(MIN_ONLY_SHARE * 100)          # 4B: 15 of 100 LEDs (general purpose cardholders paying the minimum)
assert (REVOLVE_LEDS, MIN_ONLY_LEDS) == (50, 15) and (REVOLVE_S, MIN_ONLY_S) == ("≈ 50%", "≈ 15%")
MIN_SINCE = 2024 - 9                                 # 4B: "highest since at least 2015" (2024 data; the voice: nine years)
assert MIN_SINCE == 2015
SINCE_S = f"HIGHEST SINCE AT LEAST {MIN_SINCE}"
APR_YEARS = [2021, 2022, 2023, 2024, 2025, 2026]     # 4C: the G.19 rate line (2026 = Q3, preliminary)
assert list(APR_HIST) == APR_YEARS
APR_XLAB = {y: (str(y) if y < 2026 else "Q3 2026") for y in APR_YEARS}
APR_VMIN, APR_VMAX = 15.0, 24.0                      # 4C: the chart's scale (every value inside it)
assert all(APR_VMIN < v < APR_VMAX for v in APR_HIST.values())
APR_GUIDE = 22.0                                     # 4C: "within two years it passed twenty-two": the 22% guide
assert APR_HIST[2021] < APR_HIST[2022] < APR_GUIDE < APR_HIST[2023] and min(APR_HIST[y] for y in (2023, 2024, 2025, 2026)) > APR_GUIDE
APR_GUIDE_S = f"{APR_GUIDE:.0f}%"
APR_ABOUT_S = "≈ 16.5%"                              # the voice: "about sixteen and a half percent" (2021: 16.45%)
assert abs(APR_HIST[2021] - 16.5) < 0.06
EX_BAL = 5000                                        # 4D: the example balance, kept a year at the Q3 2026 rate
EX_BAL_S = USD(EX_BAL, 0)
assert EX_BAL_S == "$5,000" and abs(EX_BAL * APR - interest_5k) < 1e-9
EX_INT_FRAC = APR                                    # 4D: the year's interest as a share of the balance bar (22.36 %)
EX_FORMULA_S = (EX_BAL_S, "× " + APR_S, "= " + INT5K_S)
assert EX_FORMULA_S == ("$5,000", "× 22.36%", "= $1,118")
DAYS_YEAR = 365
INT22_PADS = pads(INTEREST_22)                       # 4D: 2022's $105B as pads, the 55 more of 2024 lit
GROWTH_PADS = INT24_PADS - INT22_PADS
assert (INT22_PADS, GROWTH_PADS) == (105, 55) and abs(GROWTH_PADS / INT22_PADS - interest_growth) < 1e-12
HOLDERS_GROWTH = 0.095                               # CFPB: cardholders +9.5% (2022 -> 2024): the string above as a number
assert HOLDERS_S == f"+{HOLDERS_GROWTH * 100:.1f}%" and HOLDERS_GROWTH < 0.10      # "less than ten percent"
LATE_PADS, ANNUAL_PADS, OTHER_PADS = pads(LATE_24), pads(ANNUAL_24), pads(OTHER_FEES_24)   # 4E: 17.0 / 8.7 / 5.6
assert abs(LATE_PADS + ANNUAL_PADS + OTHER_PADS - FEES24_PADS) < 1e-6
FEE_KINDS = [("LATE", LATE_PADS, LATE_S), ("ANNUAL", ANNUAL_PADS, ANNUAL_S), ("OTHER", OTHER_PADS, OTHER_S)]
assert LATE_24 > ANNUAL_24 > OTHER_FEES_24          # "late fees were the biggest piece ... annual fees came next"
# 4F: late fees by credit score, as the CFPB gives them (deep subprime ~14% of accounts, 40% of late fees; superprime +
# prime plus 59% of accounts, 7.8% of late fees). The middle of each bar (all other scores) is drawn without a figure.
LOW_TIER, TOP_TIER = "DEEP SUBPRIME", "SUPERPRIME + PRIME PLUS"
LOW_ACCTS_LBL = "≈ " + LOW_ACCTS_S                   # the report's "~14%" (the voice: "about fourteen percent")
MID_ACCTS, MID_LATE = 1 - DEEP_SUB_ACCTS - TOP_ACCTS, 1 - DEEP_SUB_LATE - TOP_LATE
assert MID_ACCTS > 0 and MID_LATE > 0
# ---- chapter 5 (V · WHO PAYS FOR REWARDS)
REWARDS_PADS, PAID24_PADS = pads(REWARDS_24), pads(PAID24)     # 5A: 47.5 pads next to 191.3 (= 160 + 31.3)
assert (REWARDS_PADS, round(PAID24_PADS, 1)) == (47.5, 191.3) and abs(PAID24_PADS - INT24_PADS - FEES24_PADS) < 1e-9
C_IX_GROSS_PADS, C_REWARDS_PADS, C_IX_NET_PADS = pads(c_ix_gross), pads(C_REWARDS), pads(C_IX_NET)   # 5B: 13.9 / 9.0 / 4.9
assert abs(C_IX_GROSS_PADS - C_REWARDS_PADS - C_IX_NET_PADS) < 1e-9 and round(C_IX_GROSS_PADS, 1) == 13.9
COF_NOTE = 'NOTE 18: INTERCHANGE FEES, "PRESENTED NET OF CUSTOMER REWARD EXPENSES"  ·  CONSOLIDATED'
TIER_ROWS = [("Superprime", "SUPERPRIME"), ("Prime plus", "PRIME PLUS"), ("Prime", "PRIME"), ("Below prime", "BELOW PRIME")]
assert [k for k, _ in TIER_ROWS] == list(REDEEMED)
REDEEMED_PADS = {k: pads(v) for k, v in REDEEMED.items()}
REDEEMED_TOT = sum(REDEEMED.values())
assert REDEEMED_PADS["Superprime"] == 18.5 and REDEEMED_TOT < REWARDS_24      # redeemed (43.0) < earned (47.5)
REDISTRIB_PADS = pads(REDISTRIB)                     # 5F: 15 pads a year
assert REDISTRIB_PADS == 15
CASH_PAYS_LBL, CARD_GETS_LBL = CASH_PAYS_S + " A YEAR", CARD_GETS_S + " A YEAR"
assert CARD_GETS / CASH_PAYS > 7                     # 5E's two bars on one scale (the card bar is 7.6 x the cash bar)
SRC_BOS_S = "BOSTON FED PUBLIC POLICY DISCUSSION PAPER 10-3 · 2010"
SRC_FRB_S = "FEDERAL RESERVE FEDS 2023-007 · JAN 2023 · THE AUTHORS' VIEWS, NOT THE FED'S"

# ==================================================================== film-only checks (stage 4, 24 Dec 2026): chapter VI and the finale
# Arithmetic on the verbatim figures above, rounded for the screen; every rounding asserted. Nothing new is sourced here.
# ---- 6A: Capital One's CREDIT CARD BUSINESS (Table 8, 2024 column), not the consolidated Note 18 of 5B
D_COF_T8 = "CAPITAL ONE  ·  CREDIT CARD BUSINESS  ·  2024"
SRC_COF_T8 = "CAPITAL ONE 2025 FORM 10-K  ·  TABLE 8, CREDIT CARD BUSINESS RESULTS  ·  2024 COLUMN"
C_REV_PADS, C_NII_PADS, C_NONII_PADS = pads(C_REV), pads(C_NII), pads(C_NONII)          # 28.164 / 22.088 / 6.076
assert abs(C_NII_PADS + C_NONII_PADS - C_REV_PADS) < 1e-9 and round(C_REV_PADS, 1) == 28.2 and round(C_NII_PADS, 1) == 22.1
C_INT_SHARE_S = f"{c_interest_share:.0%}"            # "78%": "almost four of every five of those dollars"
assert C_INT_SHARE_S == "78%" and 0.75 < c_interest_share < 0.80
# ---- 6B: the waterfall in pads (one pile, five pads a row; every column shows its own slice of the same pile)
C_PROV_PADS, C_EXP_PADS, C_TAX_PADS, C_NI_PADS = pads(C_PROV), pads(C_EXP), pads(C_TAX), pads(C_NI)
WATERFALL = [("REVENUE", 0.0, C_REV_PADS), ("CREDIT LOSSES", C_REV_PADS - C_PROV_PADS, C_REV_PADS),
             ("COSTS", C_NI_PADS + C_TAX_PADS, C_REV_PADS - C_PROV_PADS), ("TAX", C_NI_PADS, C_NI_PADS + C_TAX_PADS),
             ("NET INCOME", 0.0, C_NI_PADS)]
assert abs((C_REV_PADS - C_PROV_PADS) - (C_NI_PADS + C_TAX_PADS + C_EXP_PADS)) < 1e-9      # the slices tile the pile
assert abs(WATERFALL[2][2] - WATERFALL[2][1] - C_EXP_PADS) < 1e-9 and abs(C_PRETAX - C_NI - C_TAX) < 1e6
# ---- 6C: profit per $1 of revenue (Visa fiscal 2026 vs Capital One's card business 2024), the risk
C_MARGIN_FRAC = c_margin                             # 12¢ of a $1 bar
assert 0.115 < C_MARGIN_FRAC < 0.12 and C_MARGIN_S == "12¢" and V_MARGIN_S == "51¢"
NCO_FRAC = C_NCO_RATE                                # 5.88 % of a CARD LOANS bar nicked off ("nearly six percent")
assert NCO_S == "5.88%" and NCO_FRAC < 0.06
# ---- 6D / 6E: the example card (not a product): $1,000 a month, 2% cash back, paid in full; then a $5,000 balance carried
SPEND_MO_S = USD(SPEND_MO, 0)                        # "$1,000"
CASHBACK_S = f"{CASHBACK:.0%}"                       # "2%"
MONTHS = 12
assert (SPEND_MO_S, CASHBACK_S) == ("$1,000", "2%") and SPEND_MO * MONTHS * CASHBACK == rewards_2pct
EX_YEAR_S = ("× " + str(MONTHS) + " MONTHS", "× " + CASHBACK_S)                 # $1,000 × 12 MONTHS × 2% = +$240
assert EX_YEAR_S == ("× 12 MONTHS", "× 2%")
INT_VS_REWARDS = interest_5k / rewards_2pct          # 4.66: "more than four times the rewards" (6E: four $240 blocks under
assert 4 * rewards_2pct < interest_5k < 5 * rewards_2pct   # the $1,118 bar leave a piece over; the 5th would not fit)
NET_CARRY_MATH = (REWARDS_2_S, "− " + INT5K_S, "= " + NET_CARRY_S)              # +$240 − $1,118 = −$878
assert NET_CARRY_MATH == ("+$240", "− $1,118", "= −$878") and abs(rewards_2pct - interest_5k - net_carry) < 1e-9
# ---- 6F: four general habits (the old spec's four rules), each with what it saves, from figures shown earlier
HABITS = [("PAY IN FULL", "THE WHOLE BILL, BY THE DUE DATE", ZERO_S + " INTEREST", "ON PURCHASES · MOST CARDS"),
          ("AUTOPAY", "NEVER MISS A DUE DATE", "NO LATE FEES", LATE_S + " OF THEM IN 2024"),
          ("ANNUAL FEE < PERKS YOU USE", "OTHERWISE, SKIP THE FEE", "PERKS > FEE", ANNUAL_S + " IN ANNUAL FEES IN 2024"),
          ("PAY DOWN A BALANCE FIRST", "THEN THINK ABOUT REWARDS", APR_S + " > " + CASHBACK_S, "THE RATE OUTRUNS CASH BACK")]
assert APR * 100 > CASHBACK * 100 and HABITS[1][3] == "$17.0B OF THEM IN 2024" and HABITS[2][3].startswith("$8.7B")
