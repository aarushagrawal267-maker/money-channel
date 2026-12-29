# COPY of facts.py's STAGE-3 BLOCK (facts.py is the source; do not re-append)
# ======================================================================== THE STAGE-3 BLOCK (chapters IV-V, 29 Dec 2026)
# Every on-screen string of chapters 4-5 that the earlier blocks do not already hold, each computed from the MODEL BLOCK
# (or the stage-1 / stage-2 blocks) and asserted. Names are new (no earlier name is re-bound: checked by a scan when this
# block was added). Rule 5 (show a phrase one way) shaped several strings: see the comments; the brief's suggested
# wordings that repeat 3+ spoken words were re-worded (e.g. "MORE THAN HALF", "ONLY IN DEMAT", "SMALL ON ONE TRADE").
_D3 = _norm(__doc__)


def _pct(v, d):
    """a rate as on screen: 0.001 -> '0.1%', 0.00015 -> '0.015%', 0.18 -> '18%'"""
    s = f"{v * 100:.{d}f}".rstrip("0").rstrip(".")
    return s + "%"


# ---------------------------------------------------------------- IV · 4A two depositories; NSDL coined "demat"
DEP_CARD_S, DEP_CARD_SUB = INSTITUTIONS[3], INST_SUB[3]                  # 1B's card 4 again: DEPOSITORY · NSDL / CDSL
NSDL_NAME, NSDL_DATE = NSDL_S.split(" · ")                              # "NSDL", "NOV 1996" (operations began)
CDSL_NAME, CDSL_DATE = CDSL_S.split(" · ")                              # "CDSL", "1999"
assert (NSDL_NAME, NSDL_DATE, CDSL_NAME, CDSL_DATE) == ("NSDL", "NOV 1996", "CDSL", "1999")
assert "NSDL commenced its operations in November 1996" in _D3 and "Mar 22, 1999: CDSL set up" in _D3
NSDL_OPS_S = "SINCE " + NSDL_DATE                                       # plate subs (hidden until the name is spoken)
CDSL_SET_S = "SET UP " + CDSL_DATE
DEMAT_WORD_S = "DEMAT"
COINED_S = "COINED BY NSDL"                                             # rule 5: never "says it coined the word"
COINED_TAG_S = "AS TOLD BY NSDL"                                        # NSDL's own claim (as 2E: AS TOLD BY BSE)
assert "NSDL coined the word 'demat'" in _D3
DEMATZ_S = "SHARES IN ELECTRONIC FORM"                                  # SEBI FAQ: "converted into electronic form"
assert "physical shares are converted into electronic form" in _D3
DEP_SRC_NSDL_S = "NSDL · OUR STORY · UPDATED 29 DEC 2026"
DEP_SRC_CDSL_S = "CDSL · BUSINESS STANDARD · 9 JUL 2015"
assert "last updated 29 Dec 2026" in _D3 and "140 years of BSE: Banyan Tree to BOLT\", 9 Jul 2015" in _D3
VAULT_NOTE_S = "TWO DEPOSITORIES · DRAWN AS LOCKERS"
# ---------------------------------------------------------------- IV · 4B paper certificates, bad delivery, NSE's words, demat only
CERT_TITLE_S = "SHARE CERTIFICATE"
CERT_NOTE_S = "ILLUSTRATION · NO REAL COMPANY OR DESIGN"
STATUTE_LBL_S = "LIMIT IN THE STATUTES"                                 # rule 5: never "the two months the rules allowed"
STATUTE_S = str(PAPER_TRANSFER_STATUTE_MONTHS) + " MONTHS"              # "2 MONTHS"
assert STATUTE_S == "2 MONTHS" and "took much longer than the two months stipulated in the statutes" in _D3
TRANSFER_LBL_S = "A PAPER TRANSFER"
TRANSFER_SRC_S = "NSE MARKET REVIEW · 2000"
BAD_DELIVERY_S = "BAD DELIVERY"
assert "ended up as bad delivery" in _D3
PAGE4_HEAD_S = "NSE MARKET REVIEW · 2000"                               # the brief's label for the RECREATION page
PAGE4_QUOTE = PAPER_QUOTE                                               # read by the voice on line 61 (the allowed exception)
assert PAGE4_QUOTE in _D3 and PAGE4_QUOTE == "Theft, forgery, mutilation of certificates and other irregularities were rampant."
DEMAT_ONLY_T_S = "TRANSFERS: DEMAT ONLY"                                # rule 5: not "only in demat" (spoken)
DEMAT_ONLY_D_S = "SINCE " + DEMAT_ONLY_TRANSFERS_FROM.upper() + " · SEBI"   # "SINCE 1 APR 2019 · SEBI"
assert DEMAT_ONLY_S == "TRANSFERS ONLY IN DEMAT · " + DEMAT_ONLY_D_S.rsplit(" · ", 1)[0] and "from April 1, 2019" in _D3
HOLD_PAPER_S = "HOLDING PAPER IS STILL ALLOWED"
assert "does not prohibit the investor from holding the shares in physical form" in _D3
# ---------------------------------------------------------------- IV · 4C who holds it: the depository, in your name; you own it
WHO_S = "WHO HOLDS IT?"                                                 # rule 5: not "who holds your share"
LOOP_A_HEAD_S = "OPEN QUESTION A"
LOOP_A_Q_S = LOOP_A[2]                                                  # "DOES THE APP HOLD IT?" (1C)
ANSWERED_S = "ANSWERED"
DEP_CAB_S = "THE DEPOSITORY · " + INST_SUB[3]                           # "THE DEPOSITORY · NSDL / CDSL" (the cabinet's label)
NAME_CARD_S = "YOUR NAME"                                               # the compartment's name card (rule 5: never "in your name")
ACCT_S = "DEMAT A/C"                                                    # the compartment's code plate
REG_OWNER_S = "REGISTERED OWNER: THE DEPOSITORY"
REG_SUB1_S, REG_SUB2_S = "IN THE COMPANY'S BOOKS", "'IN A FIDUCIARY CAPACITY'"
assert "registered owner in the company's books" in BENEFICIAL_OWNER and "'in a fiduciary capacity'" in BENEFICIAL_OWNER
assert "'Beneficial Owner'" in BENEFICIAL_OWNER and OWNER_S == "BENEFICIAL OWNER: YOU"
APP_SHOWS_S, DEP_HOLDS_S = "YOUR APP SHOWS IT", "THE DEPOSITORY HOLDS IT"   # appear on "window" (line 65), never during 64
APP_SCREEN_S = "HOLDINGS"
DIV_S, DIV_SUB_S = "DIVIDENDS", "WHEN DECLARED"
VOTE_S, VOTE_SUB_S = "A VOTE", "AGM / EGM · E-VOTING"
assert "dividends" in OWNER_RIGHTS[0] and "declared" in OWNER_RIGHTS[0] and "AGM / EGM and e-voting" in OWNER_RIGHTS[1]
assert "Receive all the benefits/ material information declared by the Company" in _D3 and "E-voting" in _D3
# ---------------------------------------------------------------- IV · 4D the CAS (a GENERIC statement: RECREATION / EXAMPLE)
ENV_TO_S, ENV_SENDER_S = "TO: YOUR NAME", "SENDER: NSDL / CDSL"         # rule 5: never "from the depository"
CAS_S = "CAS"
CAS_PAGE_HEAD_S = "CAS · NSDL / CDSL"
CAS_ROWS = ["HOLDER · YOUR NAME", "PAN · XXXXXXXXXX", "DEMAT A/C · XXXX XXXX XXXX XXXX", None, "HOLDINGS", None,
            "EXAMPLE SHARE · QTY " + str(EX_QTY), None]                  # no real person, PAN, account or company
CAS_HOLD_ROW = 6                                                       # highlighted on "really hold"
assert CAS_ROWS[CAS_HOLD_ROW].endswith(" 100") and EX_QTY * EX_LIMIT == TRADE_VALUE
CAS_FOOT_S = "RECREATION / EXAMPLE · NO REAL PERSON"
CAS_SENT_S = "SENT BY NSDL / CDSL"                                      # rule 5: never "from the depository directly"
CAS_QUOTE_S = "'REFLECTS TRUE STATUS OF YOUR INVESTMENTS'"
CAS_SRC_S = "NSDL · KNOW YOUR CAS"
assert CAS_QUOTE_S.strip("'").lower() in "since it comes from the depository directly, cas reflects true status of your investments."
assert "Since it comes from the depository directly, CAS reflects true status of your investments." in _D3
CAS_FREQ_S = "MONTHLY IF THERE WAS A TRANSACTION · ELSE HALF-YEARLY"
assert "monthly if there was a transaction, half-yearly" in _D3
# ---------------------------------------------------------------- IV · 4E accounts on ONE TIER = 1 CRORE ACCOUNTS; people paler
DEMAT_HEAD_S = "DEMAT ACCOUNTS · NSDL + CDSL"
DEMAT_SRC_S = SRC_DEMAT                                                 # "BUSINESS STANDARD · 5 SEP 2022; 7 DEC 2026"
assert "40.9 million in March 2020" in _D3 and "246.52 million as of" in _D3
ACCOUNTS_LBL_S = "ACCOUNTS"
TIERS_PEOPLE = NSE_UNIQUE_INVESTORS_CRORE["17 Dec 2026"]                # 14 pale tiers
UNIT_PEOPLE_S = "PALE TIER = 1 CRORE PEOPLE"
NEQ_S = "ACCOUNTS ≠ PEOPLE"
MULT_NOTE_S = "COMPUTED · " + DEMAT_2026_S.split()[0] + " ÷ " + DEMAT_2020_S.split()[0]   # "COMPUTED · 24.65 ÷ 4.09"
assert MULT_NOTE_S == "COMPUTED · 24.65 ÷ 4.09" and round(TIERS_DEMAT[1] / TIERS_DEMAT[0]) == 6
PEOPLE_SRC_S = SRC_BT                                                   # "BUSINESS TODAY · 19 DEC 2026"
assert "crossed 14 crore unique registered investors on December 17, 2026" in _D3 and TIERS_PEOPLE == 14
assert TIERS_PEOPLE < TIERS_DEMAT[1]                                    # accounts outnumber people
# ---------------------------------------------------------------- IV · 4F the bill is next
NEXT_BILL_S = "NEXT STOP: THE BILL"                                     # rule 5: not "now, the bill"; as 1F's NEXT STOP: THE BOOK
LOOP_B_CARD = (LOOP_B[0], LOOP_B[1], "OVER HALF IS A SINGLE TAX", LOOP_B[3])   # 1C's card B as chapter 1 shows it
assert LOOP_B_CARD[1] == "ZERO BROKERAGE, YET ≈ ₹38" and stt_share_a > 0.5
# ---------------------------------------------------------------- V · 5A the contract note (SCENARIO A, line by line)
NOTE_HEAD_S = "CONTRACT NOTE"
EXAMPLE_TAG_S = "AN EXAMPLE"
NOTE_META1_S = "RATES AS OF 29 DEC 2026 · NO BROKER NAMED"
NOTE_META2_S = "SCENARIO A · ZERO DELIVERY BROKERAGE"
assert SRC_RATES == "AN EXAMPLE · " + NOTE_META1_S.split(" · ")[0]
STT_RATE_S = _pct(STT_DELIVERY, 3)                                      # "0.1%"
STAMP_RATE_S = _pct(STAMP_DELIVERY_BUY, 4)                              # "0.015%"
GST_RATE_S = _pct(GST, 2)                                               # "18%"
assert (STT_RATE_S, STAMP_RATE_S, GST_RATE_S) == ("0.1%", "0.015%", "18%")
NSE_TXN_S = inr(NSE_TXN_PER_CRORE + NSE_IPFT_PER_CRORE)                 # "₹307" per crore, each side (from 1 Mar 2026)
SEBI_FEE_S = inr(SEBI_FEE_PER_CRORE)                                    # "₹10" per crore
assert NSE_TXN_S == "₹307" and SEBI_FEE_S == "₹10"
TRADE_ROW_S = f"{EX_QTY} × {inr(EX_LIMIT, 2)}"                          # "100 × ₹100.00"
TRADE_AMT_S = inr(TRADE_VALUE, 2)                                       # "₹10,000.00"
assert TRADE_ROW_S == "100 × ₹100.00" and TRADE_AMT_S == "₹10,000.00"
# (label, rate · effective date, amount): the six charge rows are stage 1's NOTE_ROWS_S, in order
NOTE_TABLE = [("BUY · " + TRADE_ROW_S, "TRADE VALUE", TRADE_AMT_S),
              ("SELL · " + TRADE_ROW_S, "SAME PRICE", TRADE_AMT_S),
              ("BROKERAGE", "SCENARIO A · AS PUBLISHED BY LARGE BROKERS", inr(NOTE_A["buy"]["brokerage"] + NOTE_A["sell"]["brokerage"], 2)),
              ("STT · BUY", STT_RATE_S + " ON DELIVERY · UNCHANGED FROM 1 APR 2026", NOTE_ROWS_S[0][1]),
              ("STT · SELL", STT_RATE_S + " ON DELIVERY · EACH SIDE", NOTE_ROWS_S[1][1]),
              ("STAMP DUTY · BUY ONLY", STAMP_RATE_S + " · FROM " + STAMP_DUTY_FROM.upper(), NOTE_ROWS_S[2][1]),
              ("EXCHANGE + SEBI", "NSE " + NSE_TXN_S + "/CR FROM 1 MAR 2026 + SEBI " + SEBI_FEE_S + "/CR · EACH SIDE", NOTE_ROWS_S[3][1]),
              ("GST", GST_RATE_S + " ON EXCHANGE + SEBI CHARGES", NOTE_ROWS_S[4][1]),
              ("DP CHARGE · SELL", "PER SCRIP SOLD · INCL. GST · SCENARIO A", NOTE_ROWS_S[5][1])]
assert NOTE_TABLE[2][2] == "₹0.00" and [r[2] for r in NOTE_TABLE[3:]] == ["₹10.00", "₹10.00", "₹1.50", "₹0.63", "₹0.11", "₹15.34"]
assert "0.1 per cent" in _D3 and "(No Change)" in _D3 and "with effect from July 1, 2020" in _D3 and "Rs. 307 each" in _D3
assert "Rs 15.34 incl. GST" in _D3 and abs(NOTE_A["sell"]["dp"] - 15.34) < 1e-9
NOTE_CR_S = "CR = CRORE"
# ---------------------------------------------------------------- V · 5B the total as a true-scale sliver; ₹20 of it is STT
OPEN_B_HEAD_S = "OPEN QUESTION B"
TOTAL_LBL_S = "TOTAL · SCENARIO A"
TOTAL_PCT_NOTE_S = "COMPUTED · " + BILL_A_S + " ÷ " + ORDER_S          # "COMPUTED · ₹37.59 ÷ ₹10,000"
assert TOTAL_PCT_NOTE_S == "COMPUTED · ₹37.59 ÷ ₹10,000" and a_rt / TRADE_VALUE < 0.004
TRADE_BAR_S = "THE TRADE · " + ORDER_S                                  # the ₹10,000 bar
TRUE_SCALE_S = "TRUE SCALE"
SLIVER_FRAC = a_rt / TRADE_VALUE                                        # 0.00376 of the bar
MAG_S = "MAGNIFIED"
MAG_BLOCKS = [("STT", stt_round_trip), ("DP", NOTE_A["sell"]["dp"]),
              ("SMALL", NOTE_A["buy"]["stamp"] + exchange_plus_sebi_rt + NOTE_A["buy"]["gst"] + NOTE_A["sell"]["gst"])]
assert abs(sum(v for _, v in MAG_BLOCKS) - a_rt) < 1e-9
MAG_STT_S, MAG_DP_S = "STT " + inr(stt_round_trip, 2), "DP " + inr(NOTE_A["sell"]["dp"], 2)    # "STT ₹20.00", "DP ₹15.34"
MAG_SMALL_S = "STAMP " + NOTE_ROWS_S[2][1][1:] + " · EXCH. + SEBI " + NOTE_ROWS_S[3][1][1:] + " · GST " + NOTE_ROWS_S[4][1][1:]
assert MAG_SMALL_S == "STAMP 1.50 · EXCH. + SEBI 0.63 · GST 0.11"
OVER_HALF_S = "OVER HALF · ≈ " + str(round(stt_share_a * 100)) + "% · COMPUTED"   # rule 5: not "more than half" (spoken)
assert OVER_HALF_S == "OVER HALF · ≈ 53% · COMPUTED" and STT_S == "₹20 = STT"
# ---------------------------------------------------------------- V · 5C scenario B on one scale; the STT block identical
TARIFF_HEAD_S = "ONE ROUND TRIP · TWO TARIFFS"                          # rule 5: not "the same round trip"
SCEN_A_LBL_S = "SCENARIO A · ZERO DELIVERY BROKERAGE"
SCEN_B_LBL_S = "SCENARIO B · BROKERAGE " + inr(20) + " OR " + _pct(0.001, 3) + " PER ORDER, THE LOWER · MIN " + inr(5)
assert SCENARIOS["B: Rs 20 or 0.1% (min Rs 5) per order"]["brokerage"](1_000_000) == 20.0
assert SCENARIOS["B: Rs 20 or 0.1% (min Rs 5) per order"]["brokerage"](1_000) == 5.0 and "whichever is" in _D3
assert SCEN_B_LBL_S == "SCENARIO B · BROKERAGE ₹20 OR 0.1% PER ORDER, THE LOWER · MIN ₹5" and SCEN_A_LBL_S == NOTE_META2_S
B_TOTAL_S = "≈ " + inr(round(b_rt))                                     # "≈ ₹69" (line 80)
B_EXACT_S = "(" + BILL_B_S + " · " + BILL_B_PCT + ")"                   # "(₹69.45 · ≈ 0.7%)"
A_EXACT_S = BILL_A_S + " · " + BILL_A_PCT                               # "₹37.59 · UNDER 0.4%"
assert B_TOTAL_S == "≈ ₹69" and B_EXACT_S == "(₹69.45 · ≈ 0.7%)"
_a_small = a_rt - stt_round_trip - NOTE_A["sell"]["dp"]
_b_brok = NOTE_B["buy"]["brokerage"] + NOTE_B["sell"]["brokerage"]
_b_small = b_rt - stt_round_trip - _b_brok - NOTE_B["sell"]["dp"]
BAR_A = [("STT", stt_round_trip), ("SMALL", _a_small), ("DP", NOTE_A["sell"]["dp"])]
BAR_B = [("STT", NOTE_B["buy"]["stt"] + NOTE_B["sell"]["stt"]), ("BROKERAGE", _b_brok), ("SMALL", _b_small), ("DP", NOTE_B["sell"]["dp"])]
assert abs(sum(v for _, v in BAR_A) - a_rt) < 1e-9 and abs(sum(v for _, v in BAR_B) - b_rt) < 1e-9
assert BAR_B[0][1] == BAR_A[0][1] == 20.0 and _b_brok == 20.0 and NOTE_B["sell"]["dp"] == 23.60
BAR_LBL = {"STT": "STT " + inr(20), "BROKERAGE": "BROKERAGE " + inr(_b_brok), "DP_A": "DP " + inr(NOTE_A["sell"]["dp"], 2),
           "DP_B": "DP " + inr(NOTE_B["sell"]["dp"], 2)}
assert BAR_LBL == {"STT": "STT ₹20", "BROKERAGE": "BROKERAGE ₹20", "DP_A": "DP ₹15.34", "DP_B": "DP ₹23.60"}
SMALL_KEY_S = "PALE: STAMP, EXCHANGE + SEBI, GST"
ONE_SCALE_S = "BOTH BARS ON ONE SCALE"
STT_BOTH_S = "THE SAME ₹20 OF STT IN BOTH"
SMALL_S = "SMALL · FOR ONE ROUND TRIP"                                  # rule 5: not "on one trade, that is small"
# ---------------------------------------------------------------- V · 5D the DP charge is flat
DP_HEAD_S = "DP CHARGE: FLAT · " + inr(NOTE_A["sell"]["dp"], 2) + " PER SCRIP SOLD"   # rule 5: not "the DP charge is flat"
SALE_10K_S, SALE_1K_S = "SALE · " + inr(TRADE_VALUE), "SALE · " + inr(1_000)
DP_10K_PCT_S = "≈ " + f"{NOTE_A['sell']['dp'] / TRADE_VALUE * 100:.2f}" + "%"   # "≈ 0.15%"
DP_1K_PCT_S = "≈ " + f"{dp_pct_on_1000_sale * 100:.1f}" + "%"            # "≈ 1.5%" (line 82)
assert DP_10K_PCT_S == "≈ 0.15%" and DP_1K_PCT_S == "≈ 1.5%" and DP_FLAT_S.startswith(DP_1K_PCT_S[2:])
DP_SAME_S = "THE SAME " + inr(NOTE_A["sell"]["dp"], 2)
DP_10K_NOTE_S = inr(NOTE_A["sell"]["dp"], 2) + " ÷ " + inr(TRADE_VALUE)       # "₹15.34 ÷ ₹10,000"
DP_1K_NOTE_S = inr(NOTE_A["sell"]["dp"], 2) + " ÷ " + inr(1_000)              # "₹15.34 ÷ ₹1,000"
assert (DP_10K_NOTE_S, DP_1K_NOTE_S) == ("₹15.34 ÷ ₹10,000", "₹15.34 ÷ ₹1,000")
GRID_UNIT_S = "1 SQUARE = 1% OF THE SALE"
DP_CELLS = (NOTE_A["sell"]["dp"] / TRADE_VALUE * 100, dp_pct_on_1000_sale * 100)   # 0.1534 and 1.534 squares
assert abs(DP_CELLS[1] - 1.534) < 1e-9 and abs(DP_CELLS[0] - 0.1534) < 1e-9
# ---------------------------------------------------------------- V · 5E four round trips a month: ≈ ₹1,800 a year (illustration)
CAL_HEAD_S = "A YEAR OF ROUND TRIPS · ILLUSTRATION"                     # rule 5: never "four round trips a month"
CAL_MONTHS = ("JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC")
PER_MONTH = 4
assert PER_MONTH * len(CAL_MONTHS) == FREQ_ROUND_TRIPS_PER_YEAR == 48
PER_MONTH_S = str(PER_MONTH) + " A MONTH"
TRIPS_YEAR_S = "× 12 = " + str(FREQ_ROUND_TRIPS_PER_YEAR) + " ROUND TRIPS"
FREQ_NOTE_S = "COMPUTED · " + str(FREQ_ROUND_TRIPS_PER_YEAR) + " × " + BILL_A_S + " = " + inr(round(freq_cost_a))
assert FREQ_NOTE_S == "COMPUTED · 48 × ₹37.59 = ₹1,804" and FREQ_S == "≈ ₹1,800 A YEAR"
SAME_10K_S = "SAME " + ORDER_S + " EACH TIME · SCENARIO A"
FREQ_FIG_S, FREQ_UNIT_S = FREQ_S[:-len(" A YEAR")], "A YEAR"            # "≈ ₹1,800" / "A YEAR" (two lines)
assert FREQ_FIG_S + " " + FREQ_UNIT_S == FREQ_S and FREQ_FIG_S == "≈ ₹1,800"
# ---------------------------------------------------------------- V · 5F capital-gains tax, one dated line; fast, cheap, safe?
CGT_HEAD_S = "CAPITAL-GAINS TAX · LISTED SHARES"
ST_LBL_S, LT_LBL_S = "SHORT-TERM · HELD UP TO 12 MONTHS", "LONG-TERM · HELD OVER 12 MONTHS"   # rule 5: not "within a year"
ST_RATE_S, LT_RATE_S = _pct(CGT["stcg"], 1), _pct(CGT["ltcg"], 1)        # "20%", "12.5%"
assert (ST_RATE_S, LT_RATE_S) == ("20%", "12.5%") and CGT["long_term_after_months"] == 12
assert 'listed assets held "more than a year" are long-term' in _D3
EXEMPT_S = "FIRST " + inr(CGT["exemption"] / LAKH, 2).rstrip("0") + " LAKH OF LONG-TERM GAINS A YEAR: EXEMPT"
assert EXEMPT_S == "FIRST ₹1.25 LAKH OF LONG-TERM GAINS A YEAR: EXEMPT" and "gains up to Rs 1.25 lakh exempt" in _D3
EXEMPT1_S, EXEMPT2_S = "FIRST " + EXEMPT_S.split(" OF ")[0][6:] + " A YEAR", "OF LONG-TERM GAINS: EXEMPT"
assert (EXEMPT1_S, EXEMPT2_S) == ("FIRST ₹1.25 LAKH A YEAR", "OF LONG-TERM GAINS: EXEMPT")
CGT_DATE_S = "RATES AS ANNOUNCED " + CGT["announced"].upper() + " · NOT TAX ADVICE"   # the one dated line (line 84)
assert CGT_DATE_S == "RATES AS ANNOUNCED 23 JUL 2024 · NOT TAX ADVICE"
CGT_SRC_S = "UNION BUDGET · UNCHANGED IN BUDGET 2026"
assert SRC_BUDGET == "UNION BUDGET · " + CGT["announced"].upper() + " · UNCHANGED IN BUDGET 2026"
MONTHS_RULER = 24                                                       # the holding-period ruler: 0..24 months, true scale
FAST_S, CHEAP_S, SAFE_S = "FAST", "CHEAP", "SAFE?"


