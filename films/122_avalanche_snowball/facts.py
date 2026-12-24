"""122_avalanche_snowball: every figure the film may say or show.

REMAKE of 070_avalanche_vs_snowball (owner order, 15 Dec 2026: no new research). The example household, the card
minimum rule, simulate() (month by month) and every assert are copied from pipeline/specs/070_avalanche_vs_snowball.py
unchanged; nothing is added but checks. Importing this module (or running it) re-runs the old checks. The *_TXT
strings are what goes on screen; the checks at the bottom pin each of them to the computed values, so a typo cannot
reach the picture.

The film's world is a GOODS LINE AT DAWN: two trains on two parallel lines, one per method, each hauling the same
three debts as three open wagons of coal. A wagon's heap is its balance, month by month (track() below replays
simulate() and records the balances; its results are asserted equal to simulate()'s). One month = one milepost."""

# ---------------------------------------------------------------- sourced (old spec 070, verbatim)
# Gal, D. & McShane, B. (2012), "Can Small Victories Help Win the War? Evidence from Consumer Debt Management",
# Journal of Marketing Research 49(4): 487-501 (Kellogg School, Northwestern University). Data from a debt
# settlement firm: closing debt accounts, regardless of their dollar balances, predicted eliminating all the debt.
# (A correlation, not proof that the snowball works for everyone: said as "linked".)
STUDY_AUTHORS = "Gal & McShane"
STUDY_YEAR = 2012
STUDY_JOURNAL = "Journal of Marketing Research"
STUDY_CITE = "49(4): 487-501"
STUDY_SCHOOL = "Kellogg School, Northwestern University"

# ---------------------------------------------------------------- the example (ours; old spec 070, verbatim)
DEBTS = [  # name, balance, APR, kind, fixed monthly payment for loans
    ("Credit card", 9_000, 0.24, "card", None),
    ("Car loan", 7_000, 0.07, "loan", 220),
    ("Personal loan", 2_000, 0.12, "loan", 90),
]
BUDGET = 800                  # fixed total a month for all three debts
FLOOR, PCT = 35, 0.01         # card minimum: interest + 1% of balance, at least $35 (same formula as Short 014/L017)


def simulate(order, budget=BUDGET):
    """Each month: every debt accrues a month of interest, every minimum is paid, then the rest of the budget goes to
    debts in `order` (a paid-off debt's payment rolls into the next). Returns months, total interest, payoff months,
    cumulative interest by month."""
    bal = [float(d[1]) for d in DEBTS]
    m, interest, paid_off, cum = 0, 0.0, {}, [0.0]
    while sum(bal) > 0.005 and m < 600:
        m += 1
        mins = []
        for k, (name, _, apr, kind, pay) in enumerate(DEBTS):
            if bal[k] <= 0:
                mins.append(0.0); continue
            it = bal[k] * apr / 12
            interest += it
            due = max(FLOOR, bal[k] * PCT + it) if kind == "card" else pay
            bal[k] += it
            mins.append(min(due, bal[k]))
        for k in range(len(DEBTS)):
            bal[k] -= mins[k]
        extra = budget - sum(mins)
        assert extra >= 0, "budget must cover the minimums"
        for k in order:
            if extra <= 0:
                break
            p = min(extra, bal[k]); bal[k] -= p; extra -= p
        for k in range(len(DEBTS)):
            if bal[k] <= 0.005:
                bal[k] = 0.0
                paid_off.setdefault(DEBTS[k][0], m)
        cum.append(interest)
    return dict(months=m, interest=interest, paid_off=paid_off, cum=cum)


AVAL = sorted(range(3), key=lambda k: -DEBTS[k][2])      # highest rate first
SNOW = sorted(range(3), key=lambda k: DEBTS[k][1])       # smallest balance first
assert [DEBTS[k][0] for k in AVAL] == ["Credit card", "Personal loan", "Car loan"]
assert [DEBTS[k][0] for k in SNOW] == ["Personal loan", "Car loan", "Credit card"]
A, S = simulate(AVAL), simulate(SNOW)
EXTRA = S["interest"] - A["interest"]

# ---------------------------------------------------------------- checks behind spoken / shown claims (old spec, verbatim)
assert sum(d[1] for d in DEBTS) == 18_000
assert 3_250 < A["interest"] < 3_350                     # "about thirty-three hundred" (3,302)
assert 4_250 < S["interest"] < 4_350                     # "about forty-three hundred" (4,303)
assert 975 < EXTRA < 1_025                               # "a thousand more" / hook "costs a thousand more" (1,001)
assert A["months"] == 27 and S["months"] == 28           # debt-free in 27 vs 28 months (description)
assert S["paid_off"]["Personal loan"] == 7               # "snowball clears its first debt in month seven"
assert min(A["paid_off"].values()) == 24                 # avalanche's first payoff: month 24 (shown on screen)
first_month_mins = 9_000 * 0.24 / 12 + 9_000 * PCT + 220 + 90
assert abs(first_month_mins - 580) < 0.01 and BUDGET - first_month_mins == 220   # budget covers the minimums

# cumulative interest lines, padded to the same length (old spec, verbatim)
N = S["months"]
cumA = [round(A["cum"][min(m, A["months"])]) for m in range(N + 1)]
cumS = [round(S["cum"][m]) for m in range(N + 1)]
assert cumS[-1] - cumA[-1] in (1000, 1001, 1002)


# ---------------------------------------------------------------- the film's replay (same model, balances recorded)
def track(order, budget=BUDGET):
    """simulate() again, step for step, keeping every debt's balance at the end of each month (index 0 = the start),
    so the wagons' heaps show the model's own numbers. Checked against simulate() below."""
    bal = [float(d[1]) for d in DEBTS]
    rows, m, interest, paid_off = [list(bal)], 0, 0.0, {}
    while sum(bal) > 0.005 and m < 600:
        m += 1
        mins = []
        for k, (name, _, apr, kind, pay) in enumerate(DEBTS):
            if bal[k] <= 0:
                mins.append(0.0); continue
            it = bal[k] * apr / 12
            interest += it
            due = max(FLOOR, bal[k] * PCT + it) if kind == "card" else pay
            bal[k] += it
            mins.append(min(due, bal[k]))
        for k in range(len(DEBTS)):
            bal[k] -= mins[k]
        extra = budget - sum(mins)
        for k in order:
            if extra <= 0:
                break
            p = min(extra, bal[k]); bal[k] -= p; extra -= p
        for k in range(len(DEBTS)):
            if bal[k] <= 0.005:
                bal[k] = 0.0
                paid_off.setdefault(DEBTS[k][0], m)
        rows.append(list(bal))
    return dict(months=m, interest=interest, paid_off=paid_off, rows=rows)


TA, TS = track(AVAL), track(SNOW)
for T_, R_ in ((TA, A), (TS, S)):
    assert T_["months"] == R_["months"] and abs(T_["interest"] - R_["interest"]) < 1e-9 and T_["paid_off"] == R_["paid_off"]
BAL_A, BAL_S = TA["rows"], TS["rows"]                     # [month][debt] balances, months 0..27 / 0..28
CARD, CAR, PERS = 0, 1, 2                                 # DEBTS index
PAY_A = [A["paid_off"][DEBTS[k][0]] for k in range(3)]    # payoff month of card, car, personal
PAY_S = [S["paid_off"][DEBTS[k][0]] for k in range(3)]
assert PAY_A == [24, 27, 24] and PAY_S == [28, 18, 7]     # avalanche clears card + personal in month 24
ORDER_A = [AVAL.index(k) + 1 for k in range(3)]           # payoff order chalked on card, car, personal wagons
ORDER_S = [SNOW.index(k) + 1 for k in range(3)]
assert ORDER_A == [1, 3, 2] and ORDER_S == [3, 2, 1]


def bal_at(rows, k, month):
    """A debt's balance at a fractional month (linear between month ends): what a heap shows mid-way."""
    m = max(0.0, min(month, len(rows) - 1))
    i = int(m)
    if i >= len(rows) - 1:
        return rows[-1][k]
    f = m - i
    return rows[i][k] * (1 - f) + rows[i + 1][k] * f


def money(v):
    return f"${v:,.0f}"


# ---------------------------------------------------------------- the new script's spoken forms (same constants)
assert round(EXTRA, -3) == 1_000                          # line 1 "one plan costs a thousand dollars more"
assert DEBTS[0][2] == 0.24 and DEBTS[1][2] == 0.07 and DEBTS[2][2] == 0.12   # lines 2-3 "twenty-four", "seven", "twelve"
assert BUDGET == 800 and BUDGET - first_month_mins == 220                     # line 4 "eight hundred ... two hundred twenty extra"
assert AVAL[0] == max(range(3), key=lambda k: DEBTS[k][2])                    # line 5 "highest rate first"
assert SNOW[0] == min(range(3), key=lambda k: DEBTS[k][1])                    # line 6 "smallest balance first"
assert min(S["paid_off"].values()) == 7                                       # line 8 "month seven ... first debt"
assert min(A["paid_off"].values()) == 24                                      # line 9 "until month twenty-four"
assert (A["months"], S["months"]) == (27, 28)                                 # line 10 "twenty-seven months ... twenty-eight"
assert round(A["interest"], -2) == 3_300 and round(S["interest"], -2) == 4_300  # line 11 "about thirty-three hundred
                                                                              #   versus forty-three hundred"
assert STUDY_YEAR == 2012                                                     # line 12 "a Northwestern study"

# ---------------------------------------------------------------- what the film puts on screen
TOTAL_TXT = money(sum(d[1] for d in DEBTS))               # "$18,000"
BAL_TXT = [money(d[1]) for d in DEBTS]                    # "$9,000", "$7,000", "$2,000"
RATE_TXT = [f"{d[2] * 100:.0f}%" for d in DEBTS]          # "24%", "7%", "12%"
NAME_TXT = ["CREDIT CARD", "CAR LOAN", "PERSONAL LOAN"]
SHORT_TXT = ["CARD", "CAR", "LOAN"]
PAY_TXT = ["MIN. = INTEREST + 1%", f"${DEBTS[1][4]} A MONTH", f"${DEBTS[2][4]} A MONTH"]   # "$220 A MONTH", "$90 A MONTH"
CARD_RULE_TXT = f"CARD MINIMUM: INTEREST + {PCT * 100:.0f}% OF BALANCE, AT LEAST ${FLOOR}"
BUDGET_TXT = money(BUDGET)                                # "$800"
MINS_TXT = money(first_month_mins)                        # "$580"
EXTRA1_TXT = money(BUDGET - first_month_mins)             # "$220"
INT_A_TXT = money(A["interest"])                          # "$3,302"
INT_S_TXT = money(S["interest"])                          # "$4,303"
GAP_TXT = f"ABOUT {money(round(EXTRA, -3))} MORE"         # "ABOUT $1,000 MORE"
HOOK_GAP_TXT = money(round(EXTRA, -3))                    # "$1,000"
MONTHS_A_TXT, MONTHS_S_TXT = str(A["months"]), str(S["months"])        # "27", "28"
FIRST_A_TXT, FIRST_S_TXT = str(min(A["paid_off"].values())), str(min(S["paid_off"].values()))   # "24", "7"
STUDY_TXT = f"{STUDY_AUTHORS.upper()} ({STUDY_YEAR})"     # "GAL & MCSHANE (2012)"
STUDY_REF_TXT = f"{STUDY_JOURNAL.upper()} {STUDY_CITE}"   # "JOURNAL OF MARKETING RESEARCH 49(4): 487-501"
DISCLAIMER_TXT = "AN EXAMPLE HOUSEHOLD · MONTH-BY-MONTH MATH · NOT FINANCIAL ADVICE"

assert TOTAL_TXT == "$18,000" and BAL_TXT == ["$9,000", "$7,000", "$2,000"] and RATE_TXT == ["24%", "7%", "12%"]
assert PAY_TXT[1:] == ["$220 A MONTH", "$90 A MONTH"] and CARD_RULE_TXT.endswith("AT LEAST $35")
assert (BUDGET_TXT, MINS_TXT, EXTRA1_TXT) == ("$800", "$580", "$220")
assert (INT_A_TXT, INT_S_TXT, HOOK_GAP_TXT, GAP_TXT) == ("$3,302", "$4,303", "$1,000", "ABOUT $1,000 MORE")
assert 4_303 - 3_302 == 1_001 and round(1_001, -3) == 1_000                   # the two shown totals are "about $1,000" apart
assert (MONTHS_A_TXT, MONTHS_S_TXT, FIRST_A_TXT, FIRST_S_TXT) == ("27", "28", "24", "7")
assert STUDY_TXT == "GAL & MCSHANE (2012)"
# every milepost number shown (0..28) is a month of the replay, and the trains stop at their own debt-free month
assert len(BAL_A) == A["months"] + 1 and len(BAL_S) == S["months"] + 1
assert all(sum(r) == 0 for r in (BAL_A[-1], BAL_S[-1])) and sum(BAL_A[-2]) > 0 and sum(BAL_S[-2]) > 0


if __name__ == "__main__":
    print("avalanche", A["months"], round(A["interest"], 2), A["paid_off"])
    print("snowball ", S["months"], round(S["interest"], 2), S["paid_off"], "extra", round(EXTRA, 2))
    print(TOTAL_TXT, BAL_TXT, RATE_TXT, BUDGET_TXT, MINS_TXT, EXTRA1_TXT, INT_A_TXT, INT_S_TXT, GAP_TXT)
    print("order A", ORDER_A, "order S", ORDER_S, "payoff A", PAY_A, "payoff S", PAY_S)
