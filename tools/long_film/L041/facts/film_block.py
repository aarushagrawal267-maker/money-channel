# ======================================================================================================================
# ================================ THE FILM BLOCK (stage 1, 31 Dec 2026): everything the film shows or says ===========
# Built ONLY from the MODEL BLOCK above (no new research). Every string that carries a figure is computed and asserted
# here; chapters read them as F.NAME. Later stages add their own blocks below this one (above the "later stages" line).
# ======================================================================================================================

_DOC = " ".join(__doc__.split())          # the docstring with its line breaks closed up (quotes span lines)


def grp(n):
    """Indian digit grouping: 4339116 -> '43,39,116'; 43391 -> '43,391'"""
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


def rs(n):
    """'₹43,391' (Indian grouping)"""
    return "₹" + grp(n)


def lakh(n, d=1):
    """'₹54.1 LAKH' from rupees"""
    return f"₹{n / LAKH:.{d}f} LAKH"


def crore(n, d=2):
    """'₹1.04 CRORE' from rupees"""
    return f"₹{n / CRORE:.{d}f} CRORE"


_MON = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
_DAY = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]


def dmy(d, day=False):
    """'4 DEC 2026' (day=True: 'FRI 4 DEC 2026')"""
    s = f"{d.day} {_MON[d.month - 1]} {d.year}"
    return (_DAY[d.weekday()] + " " + s) if day else s


assert grp(4_339_116) == "43,39,116" and grp(43_391) == "43,391" and grp(5_000_000) == "50,00,000" and grp(250) == "250"
assert rs(E) == "₹43,391" and lakh(TOTAL_INTEREST) == "₹54.1 LAKH" and crore(TOTAL_PAID) == "₹1.04 CRORE"
assert dmy(REPO_LATEST[0]) == "4 DEC 2026" and dmy(NEXT_MPC[1], True) == "FRI 5 FEB 2027" and dmy(AIR_DATE, True) == "MON 8 FEB 2027"

# ---------------------------------------------------------------- honesty labels (on screen)
ILLUSTRATION = "ILLUSTRATION"
COMPUTED = "COMPUTED"
EDUCATION = "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
NO_LENDER = "NO LENDER IS RECOMMENDED"
RECREATION = "RECREATION · REAL WORDS"
ASSUME = "₹50 LAKH · 20 YEARS · 8.5% FLOATING · RATE UNCHANGED UNLESS STATED · PRINCIPAL AND INTEREST ONLY"
ASSUME_A = "₹50 LAKH · 20 YEARS · 8.5% FLOATING"                 # the short form (two lines when space is short)
ASSUME_B = "RATE UNCHANGED UNLESS STATED · PRINCIPAL AND INTEREST ONLY"
ASSUME_SHOCK = "ILLUSTRATION · ARITHMETIC ONLY · LENDERS CAP TENURE BY POLICY"
NO_FEES = "NO FEES, INSURANCE OR TAXES INCLUDED"
assert ASSUME == ASSUME_A + " · " + ASSUME_B
assert P == 50 * LAKH and YEARS == 20 and RATE == 0.085

# ---------------------------------------------------------------- the dated "today" labels (THE DATE RULE)
SRC_REPO = "AS OF DEC 2026 · RBI · 4 DEC 2026"                  # repo 6.00% (next decision 5 Feb 2027, before airing)
SRC_SBI = "SBI · 15 DEC 2026"                                   # SBI EBLR 8.65%, card 8.00%-9.30%
SRC_CREDIT = "30 SEP 2026 · RBI BULLETIN"                       # bank housing credit Rs 34.92 lakh crore (Bulletin 25 Nov 2026)
SRC_TAX = "INCOME-TAX ACT, 2025 · IN FORCE 1 APR 2026 · TAX YEAR 2026-27"
SRC_MPC = "RBI MPC RESOLUTIONS"
SRC_SBI_HIST = "SBI · EBLR HISTORY"
assert REPO_LATEST == (date(2026, 12, 4), 6.00) and SBI_CARD["wef"] == date(2026, 12, 15) == max(SBI_EBLR)
assert TAX["in_force"] == date(2026, 4, 1) and max(BANK_HOUSING) == date(2026, 9, 30)
RATE_NOTE = (f"8.5%: A ROUND RATE INSIDE SBI'S HOME-LOAN CARD RANGE, {SBI_CARD['low']:.2f}%–{SBI_CARD['high']:.2f}% · " + SRC_SBI)
assert RATE_NOTE == "8.5%: A ROUND RATE INSIDE SBI'S HOME-LOAN CARD RANGE, 8.00%–9.30% · SBI · 15 DEC 2026"

# ---------------------------------------------------------------- THE UNIT: ONE TREAD = ONE EMI
TREADS = N                                                       # 240 treads = 240 EMIs = 20 flights of 12
FLIGHT = 12                                                      # one flight = one year
UNIT_TREAD = f"1 TREAD = 1 EMI = {rs(E)}"
UNIT_TREAD_SUB = f"{FLIGHT} TREADS = 1 YEAR · {TREADS} TREADS = {YEARS} YEARS"
UNIT_COLOURS = "RED-OXIDE CHIPS = INTEREST · WHITE CHIPS = THE LOAN REPAID"
assert TREADS == 240 and TREADS == FLIGHT * YEARS and UNIT_TREAD == "1 TREAD = 1 EMI = ₹43,391"
assert abs(E * TREADS - TOTAL_PAID) < 1e-6
# the rupee scale for every compared amount (borrowed vs repaid; paid vs owed): one scale through the film
SCALE_NOTE = "ONE SCALE · ₹ LAKH"

# ---------------------------------------------------------------- chapter I: the hook (lines 1-8)
HOOK_Q = ("WHY DOES ₹50 LAKH", "COST ₹1.04 CRORE?")
assert HOOK_Q[1] == f"COST {crore(TOTAL_PAID)}?"
A_BORROWED = dict(head="BORROWED", fig=lakh(P, 0))                                   # ₹50 LAKH
A_REPAID = dict(head="REPAID", fig=crore(TOTAL_PAID))                                # ₹1.04 CRORE
A_LOAN_PART = "THE LOAN"                                                             # the white part of the repaid bar
A_INT_PART = dict(head="INTEREST", fig=lakh(TOTAL_INTEREST))                         # ₹54.1 LAKH
A_TIMES = f"{PAID_TO_BORROWED:.2f}×"                                                 # 2.08×
A_EMIS = f"{TREADS} × {rs(E)}"                                                       # 240 × ₹43,391
A_GT = f"{lakh(TOTAL_INTEREST)} > {lakh(P, 0)}"                                      # ₹54.1 LAKH > ₹50 LAKH (line 6)
assert A_BORROWED["fig"] == "₹50 LAKH" and A_REPAID["fig"] == "₹1.04 CRORE" and A_INT_PART["fig"] == "₹54.1 LAKH"
assert A_TIMES == "2.08×" and A_EMIS == "240 × ₹43,391" and TOTAL_INTEREST > P
assert round(TOTAL_INTEREST / LAKH) == 54                    # voice line 5: "the other fifty-four lakh"
assert lakh(P, 0) == "₹50 LAKH" and abs(P + TOTAL_INTEREST - TOTAL_PAID) < 1e-6
# line 7-8: ten years in
B_YEARS = 10
B_PAID = PAID_AFTER[B_YEARS]                                  # Rs 52.07 lakh
B_OWED = OWED_AFTER[B_YEARS]                                  # Rs 34.96 lakh
B_REPAID = P - B_OWED                                         # Rs 15.04 lakh of the loan repaid
B_SHARE = B_REPAID / P                                        # 30.1%
B_HEAD = f"AFTER {B_YEARS} YEARS · {B_YEARS * 12} EMIs"
B_PAID_LBL, B_PAID_FIG = "PAID SO FAR", lakh(B_PAID)          # ₹52.1 LAKH
B_OWED_LBL, B_OWED_FIG = "STILL OWED", lakh(B_OWED)           # ₹35.0 LAKH
B_REPAID_LBL = f"{lakh(B_REPAID)} OF THE LOAN REPAID"         # ₹15.0 LAKH OF THE LOAN REPAID
B_SHARE_LBL = f"{B_SHARE:.0%} · UNDER A THIRD"                # 30% · UNDER A THIRD
assert round(B_PAID / LAKH) == 52 and B_PAID > P                                     # voice: "fifty-two lakh", "more than the whole loan"
assert round(B_OWED / LAKH) == 35 and B_OWED_FIG == "₹35.0 LAKH" and B_PAID_FIG == "₹52.1 LAKH"
assert B_REPAID_LBL == "₹15.0 LAKH OF THE LOAN REPAID" and B_SHARE < 1 / 3 and B_SHARE_LBL == "30% · UNDER A THIRD"
# lines 9-11: the open questions (tied files A B C; stages open a NEW file at each answer)
LOOPS = {
    "A": ("10 YEARS PAID,", "UNDER A THIRD CLEARED?", "OPENED IN I"),
    "B": ("THE STRETCH", "20 YEARS INTO 50?", "OPENED IN IV"),
    "C": ("ONE CHOICE", "OVER 3× THE COST?", "OPENED IN VI"),
}
assert TENURE_CREEP_COST_075 > 3 * EMI_RISE_COST_075 and SHOCK_TOTAL_MONTHS // 12 == 49 and B_SHARE < 1 / 3

# ---------------------------------------------------------------- chapter I: inside one EMI (lines 12-19)
MONTH_RATE = RATE / 12                                        # 0.7083% a month
C_HEAD = f"ONE EMI = {rs(E)}"
C_OWED = "STILL OWED"
C_RULE = "INTEREST = BALANCE × 8.5% ÷ 12"
C_MONTH = f"8.5% ÷ 12 = {MONTH_RATE * 100:.3f}% A MONTH"      # 0.708% A MONTH
C_FIRST = "INTEREST FIRST"
C_REST = "THE REST REPAYS THE LOAN"
C_MONTHLY_RESTS = "INTEREST AT MONTHLY RESTS · RBI DIRECTIONS 2025"
assert C_MONTH == "8.5% ÷ 12 = 0.708% A MONTH" and C_HEAD == "ONE EMI = ₹43,391"
assert "Interest shall be charged on all advances at monthly rests." in _DOC
D_EMI = [dict(n=m, owed=b + p, interest=i, principal=p, after=b) for (m, i, p, b) in BASE[:2]]
D1, D2 = D_EMI
D1_OWED, D1_INT, D1_PRIN = rs(D1["owed"]), rs(D1["interest"]), rs(D1["principal"])   # ₹50,00,000 ₹35,417 ₹7,974
D2_OWED, D2_INT, D2_PRIN = rs(D2["owed"]), rs(D2["interest"]), rs(D2["principal"])   # ₹49,92,026 ₹35,360 ₹8,031
D1_SHARE = f"{FIRST_EMI_INTEREST_SHARE:.0%} INTEREST"                                 # 82% INTEREST
assert (D1_OWED, D1_INT, D1_PRIN) == ("₹50,00,000", "₹35,417", "₹7,974") and D1_SHARE == "82% INTEREST"
assert (D2_OWED, D2_INT, D2_PRIN) == ("₹49,92,026", "₹35,360", "₹8,031")
assert abs(D1["interest"] + D1["principal"] - E) < 1e-6 and abs(D2["interest"] + D2["principal"] - E) < 1e-6
assert D2["interest"] < D1["interest"] and D2["principal"] > D1["principal"]            # line 19: "a little less"
D_EMI1, D_EMI2 = "EMI 1", "EMI 2"
D_INT_LBL, D_PRIN_LBL = "INTEREST", "OFF THE LOAN"

# ---------------------------------------------------------------- chapter I: year one, the stair (lines 20-26)
E_HEAD = "YEAR 1 · 12 EMIs"
E_INT = lakh(YEAR1_INTEREST, 2)                                # ₹4.21 LAKH
E_PRIN = rs(YEAR1_PRINCIPAL)                                   # ₹99,511
E_80 = "80% LINE"
E_ALL80 = "ALL 12 ABOVE 80% INTEREST"
assert E_INT == "₹4.21 LAKH" and E_PRIN == "₹99,511" and round(YEAR1_PRINCIPAL / LAKH) == 1     # "only about one lakh"
assert all(BASE[k][1] / E > 0.80 for k in range(12))
SHARES = [r[1] / E for r in BASE]                              # each EMI's interest share (the red-oxide part of its tread)
F_HEAD = "THE WHOLE LOAN · 240 TREADS"
F_YEAR = [f"Y{y}" for y in range(1, YEARS + 1)]
F_CROSS = f"EMI {CROSSOVER_MONTH} · YEAR {CROSSOVER_YEAR}"      # EMI 143 · YEAR 12
F_CROSS_SUB = "PRINCIPAL > INTEREST AT LAST"
F_HALF = f"EMI {HALF_REPAID_MONTH} · YEAR {(HALF_REPAID_MONTH - 1) // 12 + 1}"   # EMI 166 · YEAR 14
F_HALF_SUB = "HALF THE LOAN REPAID"
F_TEN = f"10 YEARS · {lakh(B_REPAID)} OF {lakh(P, 0)}"        # 10 YEARS · ₹15.0 LAKH OF ₹50 LAKH
F_TEN_SUB = f"{B_SHARE:.0%} OF THE LOAN · UNDER A THIRD"
F_NEXT = "NEXT: II · THE TENURE TRADE"
F_30 = "30 YEARS?"
assert F_CROSS == "EMI 143 · YEAR 12" and F_HALF == "EMI 166 · YEAR 14" and F_TEN == "10 YEARS · ₹15.0 LAKH OF ₹50 LAKH"
assert SHARES[CROSSOVER_MONTH - 1] < 0.5 < SHARES[CROSSOVER_MONTH - 2]
assert (CROSSOVER_MONTH - 1) % 12 == 10                         # EMI 143 = flight 12, tread 11
assert (HALF_REPAID_MONTH - 1) % 12 == 9                        # EMI 166 = flight 14, tread 10
ANSWER_A = ("A · ANSWERED", "INTEREST IS CHARGED ON", "WHAT IS STILL OWED")

# ---------------------------------------------------------------- the voice's figures for II-VI and the finale (asserted now;
# the voice is frozen after stage 1). Lines 27-94 say exactly these, rounded as asserted.
S2_EMIS = [round(GRID[(RATE, y)]["emi"]) for y in (20, 25, 30)]                       # 43,391 / 40,261 / 38,446
S2_INT = [round(GRID[(RATE, y)]["interest"] / LAKH, 1) for y in (20, 25, 30)]         # 54.1 / 70.8 / 88.4
S2_SAVE, S2_MORE = round(GRID[(RATE, 20)]["emi"] - GRID[(RATE, 30)]["emi"]), round((GRID[(RATE, 30)]["interest"] - GRID[(RATE, 20)]["interest"]) / LAKH, 1)
S2_TOTAL30 = round(GRID[(RATE, 30)]["total"] / CRORE, 2)
S2_8, S2_9 = round(GRID[(0.08, 20)]["emi"]), round(GRID[(0.09, 20)]["emi"])
assert S2_EMIS == [43_391, 40_261, 38_446] and S2_INT == [54.1, 70.8, 88.4] and (S2_SAVE, S2_MORE) == (4_945, 34.3)
assert S2_TOTAL30 == 1.38 and (S2_8, S2_9) == (41_822, 44_986) and GRID[(0.08, 20)]["total"] > CRORE
assert LTV_CAPS[1] == ("above Rs 30 lakh and up to Rs 75 lakh", 80) and (MIN_HOME_VALUE_50L, MIN_OWN_MONEY_50L) == (62.5 * LAKH, 12.5 * LAKH)
S3_RISE = REPO_RISE_2022_23                                                            # 2.5 points, 4.00 -> 6.50
S3_MONTHS = (date(2023, 2, 8).year - date(2022, 5, 4).year) * 12 + (2 - 5)             # May 2022 -> Feb 2023 = 9 months
assert S3_RISE == 2.5 and S3_MONTHS == 9 and SBI_EBLR_RISE_2022_23 == 2.5 and REPO_BEFORE_MAY_2022 == 4.00
assert EBLR_RULE["effective"] == date(2019, 10, 1) and EBLR_RULE["reset_max_months"] == 3
assert round(STEPS[0.0025]["emi_change"], -2) == 800 and 11.5 < STEPS[0.0025]["months_change"] < 13   # "about 800", "about a year"
assert round(STEPS[0.005]["emi_change"], -2) == 1_600 and STEPS[0.005]["months_change"] > 24          # "about 1,600", "over two years"
assert round(STEPS[-0.005]["emi_change"]) == -1_569 and round(STEPS[-0.005]["months_change"]) == -20    # "1,569 less", "20 months"
S4 = dict(emi=round(E_SHOCK), rate=SHOCK_RATE_AFTER, int13=round(SHOCK_INTEREST_MONTH13), months=SHOCK_TOTAL_MONTHS,
          interest=round(SHOCK_INTEREST_KEEP_EMI / CRORE, 2), base=round(SHOCK_BASE_INTEREST / LAKH, 1),
          breakeven=round(SHOCK_BREAKEVEN_RATE * 100, 2))
assert S4 == dict(emi=38_018, rate=SHOCK_START + 0.025, int13=37_598, months=599, interest=1.78, base=41.2, breakeven=9.35)
assert round(SHOCK_RATE_AFTER * 100, 2) == 9.25 and round(SHOCK_START * 100, 2) == 6.75
assert RESET_RULE["deadline"] == date(2023, 12, 31) and RESET_RULE["fixed_switch_changed"] == date(2025, 10, 1)
assert "several instances of unreasonable elongation of tenor" in RBI_QUOTES["2023 statement"]
assert "without proper consent and communication to the borrowers" in RBI_QUOTES["2023 statement"]
S5 = dict(bal=round(BAL_60 / LAKH, 2), emis=PP_EMIS_TOTAL, fewer=PP_MONTHS_SAVED, saved=round(PP_SAVED_KEEP_EMI / LAKH, 1),
          emi_down=round(E - PP_NEW_EMI), saved2=round(PP_SAVED_KEEP_TENURE / LAKH, 1))
assert S5 == dict(bal=44.06, emis=204, fewer=36, saved=10.7, emi_down=4_924, saved2=3.9) and PREPAY_AMT == 5 * LAKH
assert PREPAY_RULE[0][0] == date(2012, 6, 5) and PREPAY_RULE[1][0] == date(2014, 5, 7) and PREPAY_NEW_RULE_FROM == date(2026, 1, 1)
S6 = dict(cuts=REPO_CUTS_2025, hikes=REPO_HIKES_2026, repo=REPO_LATEST[1], extra=RISE[0.0075]["extra_emis"],
          more_keep=round(TENURE_CREEP_COST_075 / LAKH, 1), up=round(RISE[0.0075]["emi_up"]), more_raise=round(EMI_RISE_COST_075 / LAKH, 1),
          cap=TAX["interest_cap_self_occupied"], y1=round(YEAR1_INTEREST / LAKH, 2), cap123=TAX["principal_cap_shared"],
          credit=round(BANK_HOUSING[date(2026, 9, 30)] * CRORE / LAKH_CRORE, 2), share=round(HOUSING_SHARE_OF_BANK_CREDIT * 100))
assert S6 == dict(cuts=1.25, hikes=0.75, repo=6.00, extra=39, more_keep=16.6, up=2_321, more_raise=5.3, cap=200_000, y1=4.21,
                  cap123=150_000, credit=34.92, share=15)
assert len([d for d in REPO if d.year == 2025 and REPO[d] < REPO[max(k for k in REPO if k < d)]]) == 4   # four cuts in 2025
assert len([d for d in REPO if d.year == 2026 and REPO[d] > REPO[max(k for k in REPO if k < d)]]) == 2   # two rises in 2026
assert round(YEAR1_INTEREST_VS_CAP, 1) == 2.1 and KFS_FROM == date(2024, 10, 1)

# ---------------------------------------------------------------- the J plates (chapter numeral, title, sub) and the U boards
CHAPTERS = {
    1: ("I", "HOW AN EMI IS BUILT", "INTEREST FIRST · THEN THE LOAN"),
    2: ("II", "THE TENURE TRADE", "20 · 25 · 30 YEARS · THE RBI'S CAP"),
    3: ("III", "WHO MOVES YOUR RATE", "THE REPO · THE BENCHMARK · THE RESET"),
    4: ("IV", "THE TENURE-CREEP TRAP", "2022–23 · THE RBI'S 2023 RULES"),
    5: ("V", "PAYING EARLY", "THE RACE IN REVERSE"),
    6: ("VI", "ONE RISE, TWO PRICES", "TAX · SCALE · HABITS"),
}
PAYOFF = {   # (kicker, line, accent line): chalked on the U board as the chapter ends (drafts: a later stage may override one
             # with PAYOFF_OVERRIDE in its own block)
    1: ("CLOSED · I · HOW AN EMI IS BUILT", "INTEREST COMES OFF THE BALANCE FIRST", "EARLY EMIs ARE MOSTLY INTEREST"),
    2: ("CLOSED · II · THE TENURE TRADE", "A SMALLER EMI BUYS A LONGER LOAN", f"30 YRS: ₹{S2_MORE} LAKH MORE INTEREST"),
    3: ("CLOSED · III · WHO MOVES YOUR RATE", "THE REPO, THEN THE BENCHMARK, THEN YOUR RATE", "RESET AT LEAST EVERY 3 MONTHS"),
    4: ("CLOSED · IV · THE TENURE-CREEP TRAP", "A KEPT EMI CAN STRETCH THE LOAN", "SINCE 2023: BE TOLD, AND CHOOSE"),
    5: ("CLOSED · V · PAYING EARLY", "NO CHARGE ON FLOATING-RATE LOANS TO INDIVIDUALS", "KEEP THE EMI: 3 YEARS SOONER"),
    6: ("CLOSED · VI · ONE RISE, TWO PRICES", "KEEP THE EMI OR RAISE IT", "ASK WHICH ONE MOVED"),
}
LEGEND = ("1 TREAD = 1 EMI · RED-OXIDE = INTEREST · WHITE = THE LOAN REPAID", "ILLUSTRATION · " + ASSUME_A, EDUCATION)
