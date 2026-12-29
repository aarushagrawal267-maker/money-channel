# ======================================================================== THE STAGE-4 BLOCK (chapter VI and the finale, 29 Dec 2026)
# Every on-screen string of chapter 6 and the finale that the earlier blocks do not already hold, each computed from the
# MODEL BLOCK (or the stage-1 to stage-3 blocks) and asserted; quotes and claims are checked against the research
# docstring (_D3). Names are new (a scan found no earlier name re-bound). Rule 5 (show a phrase one way) re-worded the
# brief's suggestions that repeat 3+ spoken words: "MISUSE OF POWERS OF ATTORNEY" -> MISUSE OF CLIENTS' POA, "HAD THEIR
# SECURITIES BACK" -> GOT THEIRS BACK (stage 1's KARVY_S), "MARGIN = A PLEDGE IN YOUR OWN DEMAT" -> MARGIN: A PLEDGE, NOT A
# TRANSFER, "SHARES PAID OUT DIRECTLY TO YOUR DEMAT" -> PAYOUT DIRECT TO THE CLIENT'S DEMAT, "NSE INVESTOR PROTECTION FUND"
# -> NSE · IPF, "UP TO ₹35 LAKH PER CLAIM" -> ₹35 LAKH + LIMIT PER CLAIM, "IF A BROKER DEFAULTS" -> FOR CLAIMS AGAINST A
# DEFAULTED BROKER, the lessons as short titles. CARE: Karvy only in SEBI's words, attributed and dated; no promoter name;
# the reforms as dated rules; the IPF's limits plainly.


def _day(d):
    """a date as on screen: date(2019, 11, 22) -> '22 NOV 2019'"""
    return f"{d.day} {d.strftime('%b').upper()} {d.year}"


# ---------------------------------------------------------------- VI · 6A 1C's question C returns; SEBI's interim order
LOOP_C_CARD = (LOOP_C[0], "2019 · SEBI ORDER: A BROKER MOVED", "CLIENTS' SHARES. WHAT STOPS IT NOW?", LOOP_C[3])  # as 1C shows it
assert LOOP_C_CARD[1].startswith(str(KARVY["interim_order"].year)) and LOOP_C[3] == "ANSWERED AT STOP VI"
K_INTERIM_S, K_ORDER_S = _day(KARVY["interim_order"]), _day(KARVY["order_on_representations"])
assert (K_INTERIM_S, K_ORDER_S) == ("22 NOV 2019", "29 NOV 2019") and SRC_KARVY == f"SEBI ORDER · {K_ORDER_S} (INTERIM ORDER OF {K_INTERIM_S})"
K_HEAD_S = "SEBI · INTERIM ORDER · " + K_INTERIM_S                      # never "SEBI'S INTERIM ORDER" (line 87 says it)
K_PAGE_HEAD_S = "SEBI · ORDER · " + K_ORDER_S                           # the page: the order of 29 Nov 2019 (it quotes NSE)
K_PAGE_FOOT_S = "RECREATION · ONLY THE ORDER'S OWN WORDS"
K_QUOTE = ("the securities worth Rs. 2300 crore (approx.) of more than 95,000 clients, were unauthorizedly transferred "
           "into this account by KSBL, by misusing the PoA given by its clients.")              # [SEBI-KARVY-2019] verbatim
assert '"' + K_QUOTE[:-1] in _D3 and "by misusing the PoA given by its clients." in _D3
K_ACCOUNT_S = "'THIS ACCOUNT': UNDISCLOSED DEMAT ACCOUNT"              # a tag on the page (the research: "in an undisclosed
assert "in an undisclosed demat account" in _D3                         #  demat account"); rule 5: never "an undisclosed account"
K_AMOUNT_S = KARVY_S[0]                                                 # "≈ ₹2,300 CRORE" (lands on "two thousand")
assert K_AMOUNT_S == "≈ " + inr(KARVY["securities_crore"]) + " CRORE" and "Rs. 2300 crore (approx.)" in K_QUOTE
K_AMOUNT_SUB = "OF SECURITIES · APPROX."
K_CLIENTS_S = KARVY_S[1]                                                # "95,000+ CLIENTS" (lands on "ninety-five")
assert K_CLIENTS_S == grp(KARVY["clients"]) + "+ CLIENTS" and "of more than 95,000 clients" in K_QUOTE
K_POA_S = "MISUSE OF CLIENTS' POA"                                      # rule 5: never "powers of attorney" (line 89)
K_POA_SUB = ("PER NSE'S INTERIM REPORT", "CITED IN THE ORDER")          # two rows (rule 5: never "NSE'S INTERIM REPORT" alone)
assert "per NSE's interim report" in _D3 and "misusing the PoA" in K_QUOTE
# ---------------------------------------------------------------- VI · 6B nearly 83,000 got theirs back (PTI); the final order
K_BACK_DAY, K_BACK_MON = "2", "DEC 2019"                                # a desk-calendar leaf: the PTI report's date
assert KARVY_S[2].endswith(K_BACK_DAY + " " + K_BACK_MON) and SRC_PTI == "PTI · " + K_BACK_DAY + " " + K_BACK_MON
K_BACK_FIG_S = "NEARLY " + grp(KARVY["got_back"])                       # "NEARLY 83,000" (lands on "eighty-three")
K_BACK_SUB_S = "GOT THEIRS BACK"                                        # rule 5: never "had their securities back"
assert KARVY_S[2] == K_BACK_FIG_S + " " + K_BACK_SUB_S + " BY " + K_BACK_DAY + " " + K_BACK_MON
assert "nearly 83,000 of them have got back their securities" in _D3
K_OF_S = "OF " + K_CLIENTS_S                                            # "OF 95,000+ CLIENTS": the bar's outline
K_BAR = (KARVY["got_back"], KARVY["clients"])                           # one scale: 83,000 of 95,000 (a picture, no % typed)
assert K_BAR[0] < K_BAR[1] and 0.87 < karvy_got_back_share < 0.88
K_FIN_DAY, K_FIN_MON = str(KARVY["final_order"].day), _day(KARVY["final_order"]).split(" ", 1)[1]   # "28", "APR 2023"
assert FINAL_S[0] == K_FIN_DAY + " " + K_FIN_MON == "28 APR 2023"
K_FINAL_HEAD_S = "SEBI · FINAL ORDER"                                   # rule 5: never "SEBI'S FINAL ORDER"
K_BAN_S = FINAL_S[1]                                                    # "7-YEAR BAN" (lands on "seven years")
assert K_BAN_S == f"{KARVY['ban_years']}-YEAR BAN"
K_BAN_SUB = "FROM THE SECURITIES MARKET · BROKER AND PROMOTER"
assert "from accessing the securities market for seven years" in _D3 and "barred KSBL and its promoter" in _D3
K_PEN_S = FINAL_S[2]                                                    # "₹21 CRORE PENALTY" (lands on "twenty-one")
assert K_PEN_S == inr(KARVY["penalty_crore"]) + " CRORE PENALTY"
K_PEN_SUB = "FOR MISUSE OF CLIENTS' POA"
assert "penalty of Rs 21 crore for misusing power of attorney (PoA) granted by the clients" in _D3
K_FIN_SRC_S = SRC_BS_KARVY                                              # "BUSINESS STANDARD · 28 APR 2023"
K6B_HEAD_S = "AFTER THE ORDERS · TWO DATES"
# ---------------------------------------------------------------- VI · 6C ring C answered; four dated rules (guard rails)
C_HEAD_S = "SINCE 2019 · FOUR DATED RULES"                              # the voice: "The rules have changed since."
OPEN_C_HEAD_S = "OPEN QUESTION C"
LOOP_C_Q_S = "WHAT STOPS IT NOW?"
assert LOOP_C[2].endswith(LOOP_C_Q_S) and LOOP_C_CARD[2].endswith(LOOP_C_Q_S)
RAILS = [(REFORMS_S[0][0], "MARGIN: A PLEDGE, NOT A TRANSFER", "COLLATERAL ONLY AS A 'MARGIN PLEDGE' · SEBI"),
         (REFORMS_S[1][0], REFORMS_S[1][1], "UPSTREAMED TO THE CLEARING CORPORATION · SEBI"),
         (REFORMS_S[2][0], REFORMS_S[2][1], "OPTIONAL · BLOCKED UNTIL SETTLEMENT"),
         (REFORMS_S[3][0], "PAYOUT DIRECT TO THE CLIENT'S DEMAT", "NOT VIA THE BROKER'S POOL · NSE CLEARING")]
assert [r[0] for r in RAILS] == ["1 AUG 2020", "1 JUL 2023", "1 JAN 2024", "11 NOV 2024"]
assert [r[0].split(" (")[0].upper() for r in REFORMS[1:5]] == [r[0] for r in RAILS]
assert "only by way of 'margin pledge', created in the Depository system" in _D3 and "upstreamed to clearing corporations" in _D3
assert "The block mechanism for the secondary market has been optional since January 2024" in _D3
assert "not via the broker's pool" in REFORMS[4][1] and "title transfer collateral" in _D3
C_SRC_S = "SEBI CIRCULARS 29 JUL 2020 & 8 JUN 2023 · BUSINESS STANDARD · 11 NOV 2024 · NSE CLEARING"
assert "29 Jul 2020" in _D3 and "8 Jun 2023" in _D3 and "Business Standard (Khushboo Tiwari), 11 Nov 2024" in _D3
# ---------------------------------------------------------------- VI · 6D the IPF and its limits
IPF_HEAD_S = "NSE · IPF"                                                # rule 5: the voice says the fund's full name
IPF_FOR_S = "FOR CLAIMS AGAINST A DEFAULTED BROKER"                     # rule 5: never "if a broker defaults"
assert 'claims against members "declared defaulter or ... expelled"' in _D3
IPF_FIG_S = inr(NSE_IPF["limit_per_claim"] / LAKH) + " LAKH"           # "₹35 LAKH" (lands on "thirty-five")
assert IPF_FIG_S == "₹35 LAKH" and IPF_S == "UP TO " + IPF_FIG_S + " PER CLAIM"
IPF_PER_S = "LIMIT PER CLAIM"                                           # rule 5: never "up to ₹35 lakh per claim"
IPF_SUB_S = "PER INVESTOR · RAISED FROM " + inr(NSE_IPF["limit_before"] / LAKH) + " LAKH"
assert IPF_SUB_S == "PER INVESTOR · RAISED FROM ₹25 LAKH" and "Rs. 35 Lakh per investor per claim" in _D3
IPF_SRC_S = SRC_IPF                                                     # "NSE · 13 AUG 2024"
assert SRC_IPF.endswith(NSE_IPF["from_date"].upper())
IPF_CLAIM_S, IPF_CLAIM_SUB = "A CLAIM", "BROKER DECLARED A DEFAULTER"   # the slip that drops into the net
NOTML_S = "NOT MARKET LOSSES"                                           # (line 98: "covers market losses")
NOTML_SUB_S = "NOT THE IPF · NOT THE CORE SGF"                          # "neither fund": 3B's fund and this one
# ---------------------------------------------------------------- VI · 6E / 6F five lessons, each with a callback object
LESSON_HEAD_S = "FIVE LESSONS"
LESSON_PART_S = ("1–3 OF 5", "4–5 OF 5")
LESSONS6 = [("1", "READ IT", "EVERY CHARGE AND ITS DATE"),         # 5A's contract note
            ("2", "COSTS ADD UP", "TAXES TOO · " + FREQ_S),               # 5E's year planner (≈ ₹1,800 A YEAR)
            ("3", "CHECK YOUR CAS", "NOT ONLY THE APP"),                  # 4D's CAS page
            ("4", "LIMIT OR MARKET?", "KNOW WHICH, BEFORE THE TAP"),      # 1E's two cards
            ("5", "PAST RETURNS ≠ FUTURE RETURNS", "NOT A RECOMMENDATION")]   # a price card: the past drawn, the future open
assert LESSONS6[2][1] + ", " + LESSONS6[2][2] == LESSONS[2] and LESSONS6[3][1][:-1] + ": KNOW WHICH" == LESSONS[3]
assert PAST_RETURNS == "PAST RETURNS DO NOT PREDICT FUTURE RETURNS · NOTHING HERE IS A RECOMMENDATION"
L1_NOTE_S = "CHAPTER V · " + EXAMPLE_TAG_S                              # "CHAPTER V · AN EXAMPLE"
L1_TOTAL_S = "TOTAL · " + BILL_A_S                                     # the mini contract note's last row: "TOTAL · ₹37.59"
L2_NOTE_S = str(FREQ_ROUND_TRIPS_PER_YEAR) + " ROUND TRIPS · ILLUSTRATION"   # "48 ROUND TRIPS · ILLUSTRATION" (5E's planner)
L3_FOOT_S = "RECREATION · EXAMPLE"                                    # the mini CAS page's footer
L3_ROWS = [CAS_ROWS[0], None, CAS_ROWS[4], CAS_ROWS[6]]                 # HOLDER · YOUR NAME / - / HOLDINGS / EXAMPLE SHARE · QTY 100
assert L3_ROWS[3] == "EXAMPLE SHARE · QTY 100"
L5_NOTE_S = "ILLUSTRATION · NO REAL DATA"
L5_NOW_S = "TODAY"
# ---------------------------------------------------------------- the finale: 1A's two rows again, the route to the locker
END_THEN_S = "2000 · " + THEN_S                                         # "2000 · ABOUT 7–14 DAYS" (the voice has no year)
END_NOW_S = "TODAY · " + NOW_S                                          # "TODAY · T+1"
END_OWNER_S = OWNER_S                                                   # "BENEFICIAL OWNER: YOU" at 4C's locker (line 106)
CLOSE_ROWS = (NOT_ADVICE, NOT_AFFILIATED)                               # = F.DISCLAIMER on two rows under the floor
assert " · ".join(CLOSE_ROWS) == DISCLAIMER
