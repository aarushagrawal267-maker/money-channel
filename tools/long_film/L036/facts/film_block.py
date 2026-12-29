# =====================================================================================================================
# ============ THE FILM BLOCK (stage 1, 29 Dec 2026): every on-screen and spoken number, computed and asserted ===========
# ============ (later stages: never edit this block; add yours below it, above the `__main__` line) ==================
# =====================================================================================================================


def grp(n):
    """Indian digit grouping: 323363 -> '3,23,363'; 90836 -> '90,836'; 4467 -> '4,467'"""
    s = str(int(round(n)))
    neg = s.startswith("-")
    s = s.lstrip("-")
    if len(s) <= 3:
        out = s
    else:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        out = ",".join(parts + [tail])
    return ("-" if neg else "") + out


def inr(n):
    """₹ with Indian grouping: inr(3000) -> '₹3,000'"""
    return "₹" + grp(n)


def cr(n):
    """₹ crore: cr(649) -> '₹649 CRORE'"""
    return inr(n) + " CRORE"


assert grp(323363) == "3,23,363" and grp(90836) == "90,836" and grp(4467) == "4,467" and grp(135217) == "1,35,217"
assert grp(1285549) == "12,85,549" and inr(3000) == "₹3,000" and cr(649) == "₹649 CRORE"

# ------------------------------------------------------------------ dated labels (source lines on screen; short forms)
NOMINAL_ALL = "ALL ₹ FIGURES NOMINAL"
COMPUTED = "COMPUTED"
RECREATION = "RECREATION · ONLY THE PUBLISHED WORDS"
ILLUSTRATION = "ILLUSTRATION"
NOT_ADVICE = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
PAST_RESULTS = "PAST RESULTS DO NOT PREDICT FUTURE RETURNS"
DISCLAIMER = NOT_ADVICE
SRC_JC1 = "RBI JANAKIRAMAN COMMITTEE · FIRST REPORT · 31 MAY 1992"
SRC_JC2 = "RBI JANAKIRAMAN COMMITTEE · SECOND REPORT · JUL 1992"
SRC_JC6 = "RBI JANAKIRAMAN COMMITTEE · FINAL REPORT · 29 APR 1993"
SRC_JC = "RBI JANAKIRAMAN COMMITTEE · 1992–93"
SRC_IIMA = "IIM AHMEDABAD WORKING PAPER · 1 SEP 1992"
SRC_HBS05 = "MONTHLY AVERAGES · RBI HANDBOOK OF STATISTICS 2005"
SRC_HBS04 = "BSE MARKET VALUE, END-MARCH · RBI HANDBOOK 2004"
SRC_REPO99 = "RBI SUMMARY OF REPO INSTRUCTIONS · 6 AUG 1999"
SRC_SC03 = "SUPREME COURT OF INDIA · 14 JAN 2003"
SRC_SEBI = "SEBI ACT, 1992 (NO. 15) · SEBI.GOV.IN"
SRC_ISMR = "NSE · INDIAN SECURITIES MARKET REVIEW 2000"
TOI_CARD = "A TIMES OF INDIA REPORT · 23 APR 1992"             # the brief's dated plain card (no headline, no masthead)

# ------------------------------------------------------------------ the unit: ONE BUCKET = ₹100 CRORE (money as water)
UNIT_RS_CRORE = 100
UNIT_S = "ONE BUCKET = ₹100 CRORE"


def buckets(crore):
    """amount in buckets of ₹100 crore (fractions drawn as a part-filled bucket)"""
    return crore / UNIT_RS_CRORE


assert buckets(GSEC_MARKET_PER_DAY_CRORE[0]) == 30 and buckets(GSEC_MARKET_PER_DAY_CRORE[1]) == 40
assert buckets(STOCK_MARKET_PER_DAY_CRORE[0]) == 0.5 and buckets(STOCK_MARKET_PER_DAY_CRORE[1]) == 2
assert round(buckets(exposure), 2) == 35.43 and round(buckets(mcap[1992])) == 3_234          # (for stages 3-4: ≈ 1%)
assert round(buckets(SBI_SHORTFALL_CRORE), 2) == 6.49 and round(buckets(NHB_FUNDED_CRORE), 2) == 4.90

# ------------------------------------------------------------------ 1A: THE HOOK (frame 0): the Sensex line, true scale
CLOSE_A_S, CLOSE_B_S = grp(start), grp(peak)                     # "956", "4,467" (closes, the committee's)
assert (CLOSE_A_S, CLOSE_B_S) == ("956", "4,467")
CLOSE_A_D, CLOSE_B_D = "CLOSE · 25 JAN 1991", "CLOSE · 22 APR 1992"
RISE_S = f"× {rise_mult:.2f}"                                    # "× 4.67" (the voice: "almost five times higher")
assert RISE_S == "× 4.67" and 4.5 < rise_mult < 5
DAYS_S = f"IN {rise_days} DAYS"                                  # "IN 453 DAYS" (the voice: "in about fifteen months")
assert DAYS_S == "IN 453 DAYS" and round(rise_months) == 15
HOOK_Q = "WHERE DID THE MONEY COME FROM?"
HOOK_KICK = "THE SENSEX, 1991–93"
LINE_NOTE = "LINE: MONTHLY AVERAGES (RBI) · TAGS: DAILY CLOSES (RBI COMMITTEE)"
MCAP_FALL_S = f"−{round(mcap_fall * 100)}%"                      # "−42%" (the voice: "about forty-two percent")
assert MCAP_FALL_S == "−42%"
MCAP_FALL_SUB = "BSE MARKET VALUE · END-MAR 1992 TO END-MAR 1993"
TOI_SUB = "A SHORTFALL AT SBI"                                    # rule 5: not the spoken "a shortfall in government securities"
# the tube's points: RBI monthly averages, in calendar order (only the months the file gives; the line joins them)
_MON = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}


def month_index(key):
    """'Apr 1992' -> months since Jan 1991 (Jan 1991 = 0)"""
    m, y = key.split()
    return (int(y) - 1991) * 12 + _MON[m] - 1


TUBE_PTS = [(month_index(k), v) for k, v in SENSEX_MONTHLY_AVG.items() if month_index(k) <= month_index("Jul 1993")]
TUBE_PEAK_I = month_index("Apr 1992")                            # 15
TUBE_MAR93_I = month_index("Mar 1993")                           # 26
TUBE_END_I = month_index("Jul 1993")                             # 30
assert TUBE_PTS[0] == (0, 996.45) and TUBE_PTS[-1] == (30, 2_190.34) and (15, 4_131.01) in TUBE_PTS
assert [p[0] for p in TUBE_PTS] == sorted(p[0] for p in TUBE_PTS)

# ------------------------------------------------------------------ 1B: three open questions (capped pipes)
LOOP_A = ("A · THE OTHER MARKET", "DAILY: 15–80× SHARE TRADING", "ANSWERED AT STOP 1D")
LOOP_B = ("B · WHICH DOCUMENT?", "THE COMMITTEE'S OWN PHRASE", "ANSWERED AT STOP II")
LOOP_C = ("C · SEBI'S LEGAL POWERS", "IN FORCE FROM 30 JAN 1992", "SO WHAT FIXED IT? · STOP VI")
assert gsec_vs_stock_volume == (15.0, 80.0) and sebi_act_before_report_days == 19

# ------------------------------------------------------------------ 1C: a bank's tank (1991): where deposits had to sit
SLR_S, CRR_S, LOW_S = f"{SLR_PCT}%", f"{CRR_INCREMENTAL_PCT:.0f}%", f"{LOW_OR_NO_INTEREST_PCT}%"
assert (SLR_S, CRR_S, LOW_S) == ("38.5%", "25%", "63.5%")
SLR_LAB, CRR_LAB = ("GOVERNMENT SECURITIES", "OF ALL DEPOSITS"), ("CASH AT THE RBI", "OF NEW DEPOSITS")
SLR_CODE, CRR_CODE = "SLR", "CRR"
LOW_LAB = "LITTLE OR NO RETURN · THE COMMITTEE'S SUM"
REST_LAB = "THE REST"
TANK_HEAD = "A BANK'S DEPOSITS · 1991"
PSU_S = cr(PSU_BONDS_1986_92_CRORE)                              # "₹20,700 CRORE"
assert PSU_S == "₹20,700 CRORE"
PSU_SUB = ("PSU BONDS ISSUED", "APR 1986 – MAR 1992")
WANT_S = "WANTED: A HIGHER RETURN"

# ------------------------------------------------------------------ 1D: two markets, one scale (width = ₹ a day)
GSEC_HEAD, STOCK_HEAD = "GOVERNMENT SECURITIES", "SHARES"
GSEC_DAY_S = f"₹{grp(GSEC_MARKET_PER_DAY_CRORE[0])}–{grp(GSEC_MARKET_PER_DAY_CRORE[1])} CRORE / DAY"   # ₹3,000–4,000
STOCK_DAY_S = f"₹{STOCK_MARKET_PER_DAY_CRORE[0]}–{STOCK_MARKET_PER_DAY_CRORE[1]} CRORE / DAY"          # ₹50–200
assert GSEC_DAY_S == "₹3,000–4,000 CRORE / DAY" and STOCK_DAY_S == "₹50–200 CRORE / DAY"
GSEC_BROKERS_S, STOCK_BROKERS_S = "≈ 12 RBI-APPROVED BROKERS", "≈ 500 BSE BROKERS"
COST_A_S = f"{COST_FORMAL_PCT[0]}–{COST_FORMAL_PCT[1]}%"          # "18–20%"
COST_B_S = f"{COST_BADLA_PCT[0]}–{COST_BADLA_PCT[1]}%"            # "35–40%"
assert (COST_A_S, COST_B_S) == ("18–20%", "35–40%")
COST_A_LAB, COST_B_LAB = "MONEY · A YEAR", "BADLA"
DOUBLE_S = "≈ 2×"                                                # 1.75× to 2.2× (the voice: "about double")
assert 1.7 < badla_vs_formal[0] < 2 < badla_vs_formal[1] < 2.3
BADLA_RANGE_S = f"THE COMMITTEE'S RANGE, JAN 1991 – APR 1992: {BADLA_RANGE_PCT[0]}–{BADLA_RANGE_PCT[1]}%"
WIDTH_NOTE = "WIDTH = MONEY TRADED A DAY · ONE SCALE"

# ------------------------------------------------------------------ 1E: the ready forward, a pawnbroker's loan
RF_HEAD = "READY FORWARD (REPO)"
RF_BOX = "GOVT SECURITIES"
RF_DAYS = 14                                                     # "normally a fortnight" (JC-1 annexure)
RF_DAYS_S = "≈ 14 DAYS, THEN BOUGHT BACK"
RF_PRICE_S = "AT A FIXED, AGREED PRICE"
RF_NOTE = "A PAWNBROKER'S LOAN · " + SRC_IIMA

# ------------------------------------------------------------------ 1F: the stage was set (the committee's sentence)
assert STAGE_SET.startswith("Thus the stage was set for an era of irregular dealings")
NEXT_II = "NEXT: II · THE PAPER"

# ------------------------------------------------------------------ the voice's figures for chapters 2-6 (asserted now)
FOURTEEN_MONTHS = TXN_DAYS / 30.44                               # "In about fourteen months" (cut from the voice; kept)
assert 13.5 < FOURTEEN_MONTHS < 14.0
FAKE_BR_S = "A LITTLE MORE THAN HALF"                            # IIMA's words (line 35)
MCB_S, MCB_BR_S = "< ₹10 CRORE", cr(round(MCB_BR_HELD_BY_ONE_BANK_CRORE))   # "₹576 CRORE"
assert MCB_BR_S == "₹576 CRORE" and mcb_br_vs_assets > 57
FOREIGN_DEP_S, FOREIGN_DEALS_S = "3%", f"{FOUR_FOREIGN_BANKS['share_of_deals'] * 100:.0f}%"   # "68%" ("about two-thirds")
assert FOREIGN_DEALS_S == "68%" and abs(FOUR_FOREIGN_BANKS["share_of_deals"] - 2 / 3) < 0.015
MCAP91_S, MCAP92_S = cr(mcap[1991]), cr(mcap[1992])              # ₹90,836 / ₹3,23,363 CRORE (lines 45, 49)
assert (MCAP91_S, MCAP92_S) == ("₹90,836 CRORE", "₹3,23,363 CRORE") and 3.5 <= mcap_rise < 3.6
AVG_JAN92_S, AVG_MAR92_S, AVG_APR92_S = grp(mavg["Jan 1992"]), grp(mavg["Mar 1992"]), grp(mavg["Apr 1992"])
assert (AVG_JAN92_S, AVG_MAR92_S, AVG_APR92_S) == ("2,074", "3,487", "4,131") and mavg["Jan 1992"] > 2000
TRACED_S = "OVER " + cr(FUNDS_TRACED["shares_units_crore"])     # "OVER ₹433 CRORE" (line 52)
SBI_X_S = f"≈ {sbi_volume_mult:.1f}×"                            # "≈ 8.7×" ("nearly ninefold", line 53)
assert SBI_X_S == "≈ 8.7×" and 8.5 < sbi_volume_mult < 9
ONE_BROKER_S = f"{sbi_one_broker_share * 100:.1f}%"              # "35.6%" ("more than a third", line 54)
assert ONE_BROKER_S == "35.6%" and sbi_one_broker_share > 1 / 3
SHORT_S = cr(SBI_SHORTFALL_CRORE)                                # "₹649 CRORE" (line 59)
REPAID_S = f"₹{sbi_repaid:.2f} CRORE"                            # "₹622.72 CRORE" (line 60: "about ₹623 crore")
assert REPAID_S == "₹622.72 CRORE" and round(sbi_repaid) == 623
NHB_S = f"₹{NHB_FUNDED_CRORE:.2f} CRORE"                         # "₹489.75 CRORE" (line 61: "nearly ₹490 crore")
assert NHB_S == "₹489.75 CRORE" and 489 < NHB_FUNDED_CRORE < 490
REPAY_DAYS = (date(1992, 4, 24) - date(1992, 4, 13)).days + 1    # 12 days ("within two weeks")
assert REPAY_DAYS == 12
FALL_AVG_S = f"−{round(mavg_fall * 100)}%"                       # "−47%" (line 67), Apr 1992 avg -> Jul 1993 avg
assert FALL_AVG_S == "−47%" and month_index("Jul 1993") - month_index("Apr 1992") == 15   # "the next fifteen months"
EXPO_OVER_S = "OVER ₹3,500 CRORE"                                # line 68
EXPO_PCT_S = f"≈ {exposure_share_mcap * 100:.0f}%"               # "≈ 1%" of BSE market value, end-Mar 1992
assert EXPO_PCT_S == "≈ 1%"
EXPO_S = f"₹{grp(int(exposure))}.{round((exposure % 1) * 100):02d} CRORE"   # "₹3,542.79 CRORE" (line 74)
assert EXPO_S == "₹3,542.79 CRORE"
EXPO_USD_S = f"≈ ${exposure_usd / B:.1f} BILLION"                # "≈ $1.2 BILLION" (line 77) at ₹28.56 / $ (Jul 1992)
assert EXPO_USD_S == "≈ $1.2 BILLION"
SRC_FRED92 = "AT ₹28.56 PER $ · JUL 1992 AVERAGE · FRED · COMPUTED · DUAL-RATE YEAR"
GROSS_S = f"₹{grp(int(gross))}.{round((gross % 1) * 100):02d} CRORE"       # "₹4,024.45 CRORE" (screen only, ch5)
assert GROSS_S == "₹4,024.45 CRORE"
CBI_CASES_S = str(CBI_SPECIAL_COURT_CASES)                       # "32" (line 79)
MARUTI_S = f"≈ ₹{MARUTI_TOTAL_RS / CRORE:.0f} CRORE"             # "≈ ₹39 CRORE" (line 84)
assert MARUTI_S == "≈ ₹39 CRORE"
COURT_ROWS = ("SEP 1999 · SPECIAL COURT: CONVICTED (MARUTI UDYOG FUNDS)", "31 DEC 2001 · DIED, APPEAL PENDING",
              "14 JAN 2003 · SUPREME COURT, 2–1: CONVICTION CONFIRMED")
SC_SPLIT_S = f"{SC_BENCH_SPLIT[0]}–{SC_BENCH_SPLIT[1]}"
assert SC_SPLIT_S == "2–1"
SEBI_DAYS_S = f"{sebi_act_before_report_days} DAYS BEFORE"       # line 89
RF_BAN_DAYS_S = f"{days_report_to_rf_ban} DAYS AFTER"            # line 91 ("within two months")
assert days_report_to_rf_ban <= 61
CHANGES_AFTER = (("NOV 1994", "NSE SCREEN TRADING"), ("JUL 1995", "RBI DELIVERY VERSUS PAYMENT"),
                 ("1996", "CLEARING CORPORATION · DEPOSITORIES · DEMAT"), ("2 JUL 2001", "NO NEW CARRY-FORWARD POSITIONS"))
LESSONS = ("ASK WHERE THE MONEY COMES FROM", "PAPER IS ONLY AS GOOD AS WHAT STANDS BEHIND IT",
           "CHECK WHAT IS HELD IN YOUR NAME (CAS)")        # drafts: stage 4 re-words any that repeat 3+ spoken words
LIMITS = ("HINDSIGHT MAKES IT LOOK OBVIOUS", "REFORMS REDUCE RISK; THEY DO NOT REMOVE IT", PAST_RESULTS)

# ------------------------------------------------------------------ the chapter plates (J) and the payoffs (U)
CHAPTERS = {
    1: ("I", "TWO MARKETS", "1991–92 · WHERE THE MONEY SAT"),
    2: ("II", "THE PAPER", "THE BANK RECEIPT"),
    3: ("III", "THE BOOM", "1991 – APR 1992"),
    4: ("IV", "THE BREAK", "APR 1992 – 1993"),
    5: ("V", "WHAT WAS FOUND", "REPORTS AND COURTS, 1992–2003"),
    6: ("VI", "WHAT CHANGED", "AND WHAT TO TAKE FROM IT"),
}
PAYOFF = {          # drafts: a later stage may replace one in its own block as PAYOFF_OVERRIDE = {n: (...)} (scene.py reads it)
    1: ("STOP I · TWO MARKETS", "BANK MONEY 18–20% · BADLA 35–40%", "THE STAGE WAS SET"),
    2: ("STOP II · THE PAPER", "RECEIPTS FOR SECURITIES NOBODY HELD", "A KIND OF PAPER MONEY"),
    3: ("STOP III · THE BOOM", "MARKET VALUE ₹90,836 TO ₹3,23,363 CRORE", "× 3.56 IN A YEAR"),
    4: ("STOP IV · THE BREAK", "₹649 CRORE SHORT · THE MUSIC STOPPED", "−47% IN FIFTEEN MONTHS"),
    5: ("STOP V · WHAT WAS FOUND", "PROBLEM EXPOSURE ₹3,542.79 CRORE · JUL 1992", "PUNISHMENT CAME SLOWLY"),
    6: ("STOP VI · WHAT CHANGED", "SECURITIES AND MONEY MOVE TOGETHER", "ASK WHERE THE MONEY COMES FROM"),
}
LEGEND = ("1992 SCAM EXPLAINED", UNIT_S + " · " + NOMINAL_ALL, "SOURCES: RBI COMMITTEE 1992–93 · IIM AHMEDABAD 1992 · RBI · SEBI · NSE",
          NOT_ADVICE)
