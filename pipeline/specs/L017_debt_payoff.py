"""Long-form L017 (smart financing, USD): How to pay off debt fast, avalanche vs snowball with real math.

Sources (checked 2026-12-02):
  [NYF]  New York Fed, Household Debt and Credit Report Q3 2026, press release "Household Debt Increased
         Moderately; Delinquency Transition Rates Remain Flat" (Nov 10, 2026): total household debt +$334B (1.8%)
         to $19.1 trillion; credit card balances +$22B to $1.29 trillion; 5.0% of debt in some stage of delinquency.
  [G19]  Federal Reserve G.19 Consumer Credit, Nov 6, 2026 release, Terms of Credit (commercial banks, %):
         credit card plans, accounts assessed interest: 2021 16.45, 2022 17.91, 2023 22.15, 2024 22.89,
         2025 22.32, 2026 Q3 (preliminary) 22.36. 24-month personal loan: 2026 Q3 (p) 11.90.
         60-month new car loan: 2026 Q3 (p) 7.54.
  [GM]   Gal & McShane, "Can Small Victories Help Win the War? Evidence from Consumer Debt Management",
         Journal of Marketing Research 49(4), Aug 2012 (Kellogg School of Management summary, Aug 7, 2012):
         ~6,000 consumers in a debt settlement program; "closing debt accounts, independent of the dollar
         balances of the closed accounts, predicted successful debt elimination."
  [KT]   Kettle, Trudel, Blanchard & Haeubl, "Repayment Concentration and Consumer Motivation to Get Out of
         Debt", Journal of Consumer Research 43(3), 2016: concentrating repayments on one account (vs spreading
         them) increases motivation to get out of debt, most when it goes to the smallest balances. Described by
         Remi Trudel in Harvard Business Review, "Research: The Best Strategy for Paying Off Credit Card Debt"
         (Dec 27, 2016). Both are correlational field data + lab experiments: we say "linked to", not "proves".
  [EXP]  Experian, "What Is a Balance Transfer Fee?" (Sep 28, 2026): "typically 3% to 5% of the amount being
         transferred."
  [CFPB] CFPB blog "You could still end up paying interest on a zero percent interest credit card offer"
         (updated Jun 25, 2026): new purchases on the card "may get dinged with regular interest charges right
         away"; pay off promotional balances before the promotion ends.
  [APR]  CFPB Ask CFPB #733: "The Annual Percentage Rate (APR) is a measure of the interest rate plus the
         additional fees charged with the loan."
  [REGZ] Regulation Z, 12 CFR 1026.7(b)(12) (Credit CARD Act of 2009): card statements must show a minimum
         payment warning with how long paying only the minimum would take.
  [FTC]  FTC Consumer Advice, "How To Get Out of Debt" (Dec 2025): credit counselors review your finances and
         can set up a debt management plan (unsecured debts only; "can take 48 months or more"); non-profit
         status doesn't guarantee services are free; debt settlement companies can't collect fees before they
         settle a debt; you could be sued while waiting; forgiven debt may be taxable; consolidation loans can be
         "an expensive way to get money", and with a home equity loan "you could lose your home".
  [NFCC] National Foundation for Credit Counseling (nfcc.org): nonprofit network of credit counseling agencies.
Example household and all its numbers are ours (an illustration, said on screen). Card minimum = interest + 1% of
the balance, at least $35 (a common formula; our assumption, same as Short 014). No new spending, rates fixed.
"""
import json, os
from collections import Counter

# ---- sourced
HH_DEBT, HH_DEBT_QOQ = 19.1e12, 334e9               # [NYF] Q3 2026
CARD_DEBT, CARD_DEBT_QOQ = 1.29e12, 22e9            # [NYF]
APR_HIST = {2021: 16.45, 2022: 17.91, 2023: 22.15, 2024: 22.89, 2025: 22.32, 2026: 22.36}   # [G19] 2026 = Q3 p
CARD_AVG = APR_HIST[2026] / 100
PL_AVG = 0.1190                                     # [G19] 24-month personal loan, Q3 2026 (p)
CAR_AVG = 0.0754                                    # [G19] 60-month new car loan, Q3 2026 (p)
GM_N = 6_000                                        # [GM] "about 6,000"
BT_FEE_RANGE = (0.03, 0.05)                         # [EXP]
DMP_MONTHS = 48                                     # [FTC] "48 months or more"

# ---- the example household (ours)
DEBTS = [  # name, balance, APR, kind, fixed payment for loans
    ("Card A", 9_000, 0.24, "card", None),
    ("Card B", 1_500, 0.18, "card", None),
    ("Personal loan", 4_500, 0.12, "loan", 160),
    ("Car loan", 10_000, 0.075, "loan", 260),
]
BUDGET = 1_000            # fixed total a month for debt
FLOOR, PCT = 35, 0.01     # card minimum: interest + 1% of balance, at least $35
TOTAL = sum(d[1] for d in DEBTS)
assert TOTAL == 25_000
assert CARD_AVG < DEBTS[0][2] < CARD_AVG + 0.02         # Card A "a bit above the national average"
assert abs(DEBTS[2][2] - PL_AVG) < 0.002 and abs(DEBTS[3][2] - CAR_AVG) < 0.001   # loans near the Fed averages


def card_min(bal_before_interest, interest):
    return max(FLOOR, bal_before_interest * PCT + interest)


def simulate(order, budget=BUDGET, debts=DEBTS, minimum_only=False, promo=None, months_max=1200):
    """Month by month: each debt accrues a month of interest, every minimum is paid, then whatever is left of the
    budget goes to debts in `order` (freed-up payments roll into the next debt). promo = (index, months, fee):
    that debt's balance gets the fee added and 0% interest for `months`, then its normal rate again.
    Returns dict(months, interest, paid_off{name: month}, total[], cum_interest[], minimums_m1, per-debt bal)."""
    bal = [float(d[1]) for d in debts]
    if promo:
        bal[promo[0]] *= 1 + promo[2]
    m, interest, paid_off, total, cum, first_mins, hist = 0, 0.0, {}, [sum(bal)], [0.0], None, [list(bal)]
    while sum(bal) > 0.005 and m < months_max:
        m += 1
        mins = []
        for k, (name, _, apr, kind, pay) in enumerate(debts):
            if bal[k] <= 0:
                mins.append(0.0); continue
            rate = 0.0 if (promo and k == promo[0] and m <= promo[1]) else apr
            it = bal[k] * rate / 12
            interest += it
            due = card_min(bal[k], it) if kind == "card" else pay
            bal[k] += it
            mins.append(min(due, bal[k]))
        first_mins = first_mins or list(mins)
        for k in range(len(debts)):
            bal[k] -= mins[k]
        extra = 0.0 if minimum_only else budget - sum(mins)
        assert minimum_only or extra >= 0, "budget must cover the minimums"
        for k in order:
            if extra <= 0:
                break
            p = min(extra, bal[k]); bal[k] -= p; extra -= p
        for k in range(len(debts)):
            if bal[k] <= 0.005:
                bal[k] = 0.0
                paid_off.setdefault(debts[k][0], m)
        total.append(sum(bal)); cum.append(interest); hist.append(list(bal))
    return dict(months=m, interest=interest, paid_off=paid_off, total=total, cum=cum, mins1=first_mins, hist=hist)


AVAL = sorted(range(len(DEBTS)), key=lambda k: -DEBTS[k][2])   # highest rate first
SNOW = sorted(range(len(DEBTS)), key=lambda k: DEBTS[k][1])     # smallest balance first
assert [DEBTS[k][0] for k in AVAL] == ["Card A", "Card B", "Personal loan", "Car loan"]
assert [DEBTS[k][0] for k in SNOW] == ["Card B", "Personal loan", "Card A", "Car loan"]
A = simulate(AVAL)
SN = simulate(SNOW)
GAP_CUM = [SN["cum"][m] - A["cum"][min(m, A["months"])] for m in range(SN["months"] + 1)]
assert all(g >= -0.01 for g in GAP_CUM) and abs(GAP_CUM[-1] - (SN["interest"] - A["interest"])) < 0.01
MO = simulate(AVAL, minimum_only=True)
print("aval", A["months"], round(A["interest"], 2), A["paid_off"])
print("snow", SN["months"], round(SN["interest"], 2), SN["paid_off"])
print("min-only", MO["months"], round(MO["interest"], 2), MO["paid_off"])

mins1 = A["mins1"]
MIN_TOTAL = sum(mins1)
assert round(mins1[0]) == 270 and abs(mins1[1] - 37.5) < 0.01          # Card A $270, Card B $37.50
assert abs(MIN_TOTAL - 727.5) < 0.01                                      # "about seven hundred twenty-eight"
EXTRA1 = BUDGET - MIN_TOTAL
assert abs(EXTRA1 - 272.5) < 0.01                                         # "about two hundred seventy-two"

# race results
assert A["months"] == 30 and SN["months"] == 31                           # "thirty months" vs "thirty-one"
assert A["paid_off"] == {"Card A": 21, "Card B": 23, "Personal loan": 25, "Car loan": 30}
assert SN["paid_off"] == {"Card B": 5, "Personal loan": 14, "Card A": 26, "Car loan": 31}
assert 4_460 < A["interest"] < 4_475                                      # "about four thousand four hundred seventy"
assert 5_050 < SN["interest"] < 5_060                                     # "about five thousand fifty-five"
SAVE = SN["interest"] - A["interest"]
assert 585 < SAVE < 590                                                   # "about five hundred eighty-seven"
FIRST_A, FIRST_S = min(A["paid_off"].values()), min(SN["paid_off"].values())
assert FIRST_A - FIRST_S == 16                                            # first win "sixteen months sooner"
assert FIRST_A - 1 == 20                                                  # "for twenty months, not a single debt gets crossed off"
assert abs(SAVE / A["interest"] - 0.131) < 0.002                          # snowball: "about thirteen percent more interest"

# minimums only (the trap)
assert MO["months"] == 259 and 21 < MO["months"] / 12 < 22                # "more than twenty-one years"
assert 19_600 < MO["interest"] < 19_660                                   # "about nineteen thousand six hundred"
PAID_MO = TOTAL + MO["interest"]
assert 44_600 < PAID_MO < 44_660                                          # "about forty-four thousand six hundred"
# Card A's minimum shrinks as the balance shrinks
cardA_bal_y5 = MO["hist"][60][0]
it5 = cardA_bal_y5 * 0.24 / 12
min_y5 = card_min(cardA_bal_y5, it5)
print("card A min-only bal y5", round(cardA_bal_y5), "min", round(min_y5))
assert 4_900 < cardA_bal_y5 < 4_950 and 147 < min_y5 < 149              # five years in: still ~$4,900, minimum now ~$148
# fix: keep paying the first month's minimum total, never let it shrink
FX = simulate(AVAL, budget=MIN_TOTAL)
print("fixed min total", FX["months"], round(FX["interest"]))
assert FX["months"] == 47 and FX["interest"] < 0.45 * MO["interest"]       # "forty-seven months", "less than half the interest"
assert MO["months"] / FX["months"] > 5

# balance transfer: Card A to an example 0% offer for 15 months, 3% fee, then back to 24%
BT_FEE, BT_MONTHS = 0.03, 15
assert BT_FEE_RANGE[0] <= BT_FEE <= BT_FEE_RANGE[1]
FEE = DEBTS[0][1] * BT_FEE
assert FEE == 270                                                         # "two hundred seventy dollars"
BT = simulate(AVAL, promo=(0, BT_MONTHS, BT_FEE))
print("bt", BT["months"], round(BT["interest"]), BT["paid_off"], "cardA left m15", round(BT["hist"][15][0]))
BT_LEFT = BT["hist"][BT_MONTHS][0]
assert BT["months"] == 28                                                 # "twenty-eight months"
BT_COST = BT["interest"] + FEE
print("bt cost", round(BT_COST), "saves", round(A["interest"] - BT_COST))
assert 2_295 < BT["interest"] < 2_310                                     # interest ~$2,300 (fee is on top)
assert 2_565 < BT_COST < 2_580                                            # "about two thousand five hundred seventy" incl. fee
assert 1_890 < A["interest"] - BT_COST < 1_900                            # "about one thousand nine hundred less"
assert 1_100 < BT_LEFT < 1_110                                            # with the plan, Card A ~$1,105 left when the promo ends
# the 0% trap: only the minimum (1%, $35 floor) on the transferred card during the promo
lone = DEBTS[0][1] * (1 + BT_FEE)
for _ in range(BT_MONTHS):
    lone -= max(FLOOR, lone * PCT)
print("bt minimum-only left", round(lone))
assert 7_950 < lone < 8_000                                               # "almost eight thousand dollars"
# consolidation: the two cards ($10,500) into a 24-month loan at the Fed's average personal-loan rate
CONS = DEBTS[0][1] + DEBTS[1][1]
i_m = PL_AVG / 12
CONS_PMT = CONS * i_m / (1 - (1 + i_m) ** -24)
assert CONS == 10_500 and 493 < CONS_PMT < 495                            # "about four hundred ninety-four a month"
assert 1.85 < CARD_AVG / PL_AVG < 1.9                                     # card rate "almost double"

# hook / misc spoken numbers
assert abs(CARD_AVG / 12 * 100 - 1.86) < 0.01                             # "about one point eight six percent a month"
assert round(5_000 * CARD_AVG / 12) == 93                                 # "about ninety-three dollars"
assert 0.06 < CARD_DEBT / HH_DEBT < 0.07                                  # cards ~7% of household debt (not spoken)

K = lambda v: f"${v / 1e3:,.1f}K"
D = lambda v: f"${v:,.0f}"
S = []
def scene(say, **visual):
    S.append({"say": say, "visual": visual})

# ---------------------------------------------------------------- Hook
scene("Twenty-five thousand dollars of debt. Paid off in thirty months, or in more than twenty-one years. Same family, same debts. The difference is the plan.",
      type="versus", title="Same $25,000 of debt",
      left={"label": "Minimum payments only", "value": "21+ years", "sub": f"≈ {D(MO['interest'])} in interest", "color": "red"},
      right={"label": "A fixed $1,000 a month", "value": "30 months", "sub": f"≈ {D(A['interest'])} in interest", "color": "green"},
      verdict="Example household · our simulation")
scene("We'll take one household, run their debts month by month, and race the two most famous payoff methods: the avalanche and the snowball.",
      type="title", title="Avalanche vs Snowball", sub="one household · month by month · real math")
scene("One saves more money. The other gets the first debt crossed off sixteen months sooner. By the end, you'll know which one research links to people actually finishing, plus a simple four-step plan.",
      type="bullets", title="What you'll see",
      items=["Which method saves more", "Which gets the first win sooner", "What research says about sticking with it",
             "A simple 4-step plan"])

# ---------------------------------------------------------------- 1
scene("Chapter one. Why debt costs so much.", type="chapter", n=1, title="Why debt costs so much")
scene("First, the big picture. Americans owed about nineteen point one trillion dollars at the end of September, according to the New York Fed. Credit cards alone: one point two nine trillion.",
      type="photo", file="assets/photos/ny_fed_cornerstone.jpg", layout="side", focus=[0.45, 0.45],
      value="$19.1 trillion", label="US household debt, Q3 2026", sub="credit cards: $1.29 trillion · New York Fed", color="gold")
scene("And it keeps growing. Household debt rose three hundred thirty-four billion dollars in just three months. Card balances rose twenty-two billion.",
      type="stat_grid", title="Q3 2026 (New York Fed)",
      items=[{"value": "+$334B", "label": "household debt", "sub": "to $19.1 trillion", "color": "gold"},
             {"value": "+$22B", "label": "credit card balances", "sub": "to $1.29 trillion", "color": "red"},
             {"value": "5.0%", "label": "of debt delinquent", "sub": "in some stage", "color": "blue"}])
scene("Card debt is also expensive. The Federal Reserve says the average rate on card accounts that paid interest was twenty-two point three six percent in the third quarter. In twenty twenty-one, it was sixteen point four five.",
      type="line", title="Avg card rate, accounts charged interest (%) · 2026 = Q3", format="num", x=list(APR_HIST),
      series=[{"label": "22.36%", "values": list(APR_HIST.values()), "color": "red"}])
scene("At that rate, a balance grows by about one point eight six percent every month. On five thousand dollars, that's about ninety-three dollars of interest in the first month alone.",
      type="equation", title="What 22.36% a year means",
      lines=[{"text": "22.36% ÷ 12 ≈ 1.86% a month", "color": "muted", "size": 80},
             {"text": f"$5,000 → ≈ ${round(5_000 * CARD_AVG / 12)} interest", "color": "red", "size": 110},
             {"text": "in the first month · Federal Reserve G.19, Q3 2026", "color": "text", "size": 44}])
scene("Many households juggle several debts, at very different rates. Where do you even start? With a list.",
      type="quote", text="Several debts.\nDifferent rates.\nWhere do you start?", first_color="text", color="gold")

# ---------------------------------------------------------------- 2
scene("Chapter two. List your debts.", type="chapter", n=2, title="List your debts")
scene("Step one is boring, and it's the easiest one to skip. Write every debt down: the balance, the interest rate, and the minimum payment. All of them, in one place.",
      type="photo", file="assets/photos/bill_due_dates_planner.jpg", layout="side", focus=[0.5, 0.5],
      title="Step one: the list", value="3 numbers", label="balance · rate · minimum", sub="for every debt, in one place", color="gold")
scene("Here's our example household. The numbers are made up, but realistic. A big card at twenty-four percent, a bit above the national average. A smaller card at eighteen. A personal loan at twelve, and a car loan at seven and a half, both close to average bank rates.",
      type="table", title="Our example household (illustration)",
      header=["Debt", "Balance", "Rate", "Minimum"],
      rows=[[n, D(b), f"{r * 100:g}%", D(m) if m >= 100 else f"${m:,.2f}"] for (n, b, r, _, _), m in zip(DEBTS, mins1)],
      col_colors={"1": "text", "2": "red", "3": "gold"})
scene("On the cards, we use a common minimum formula: the month's interest plus one percent of the balance, at least thirty-five dollars. The loans have fixed payments.",
      type="equation", title="Card minimum payment (our assumption)",
      lines=[{"text": "Interest + 1% of the balance", "color": "gold", "size": 96},
             {"text": "at least $35", "color": "text", "size": 70},
             {"text": f"Card A, month one: $180 + $90 = ${round(mins1[0])}", "color": "muted", "size": 56}])
scene("In total, they owe twenty-five thousand dollars, and the minimums add up to about seven hundred twenty-eight dollars a month.",
      type="donut", title="$25,000 of debt",
      segments=[{"label": n, "value": b, "color": c, "display": f"${b / 1e3:g}K"}
                for (n, b, *_), c in zip(DEBTS, ["red", "gold", "blue", "slate"])],
      center="$25,000", center_sub=f"minimums ≈ ${MIN_TOTAL:,.0f}/mo")
scene("Now the key decision. They pick one fixed number, one thousand dollars a month for debt, every month, even as minimums fall. That leaves about two hundred seventy-two dollars extra in month one.",
      type="waterfall", title="Month one: where the $1,000 goes",
      steps=[{"label": "Budget", "value": BUDGET, "kind": "start", "display": "$1,000"},
             {"label": "Card A", "value": mins1[0], "kind": "minus", "display": f"−${mins1[0]:,.0f}", "color": "red"},
             {"label": "Card B", "value": mins1[1], "kind": "minus", "display": f"−${mins1[1]:,.0f}", "color": "red"},
             {"label": "Personal", "value": mins1[2], "kind": "minus", "display": f"−${mins1[2]:,.0f}", "color": "red"},
             {"label": "Car", "value": mins1[3], "kind": "minus", "display": f"−${mins1[3]:,.0f}", "color": "red"},
             {"label": "Extra", "value": EXTRA1, "kind": "total", "display": f"${EXTRA1:,.0f}", "color": "green"}])
scene("The real question is where that extra money goes. And that's exactly where the two methods split.",
      type="stat", value=f"${EXTRA1:,.0f}", label="extra in month one", sub="but which debt gets it?", color="green")

# ---------------------------------------------------------------- 3
scene("Chapter three. The race.", type="chapter", n=3, title="The race")
scene("The avalanche sends the extra to the highest interest rate first. The snowball sends it to the smallest balance first, whatever its rate.",
      type="versus", title="Two ways to aim the extra",
      left={"label": "Avalanche", "value": "Top rate", "sub": "Card A · 24%", "color": "blue"},
      right={"label": "Snowball", "value": "Smallest", "sub": "Card B · $1,500", "color": "green"})
scene("Both pay every minimum, every month. And when a debt is gone, its whole payment rolls into the next one. That's why both pick up speed.",
      type="photo", file="assets/photos/credit_cards_fanned.jpg", layout="full", focus=[0.5, 0.5],
      title="When one debt is gone", value="Its payment rolls on", label="into the next debt on the list", color="gold")
scene("Avalanche first. All the extra goes to Card A at twenty-four percent. It's the biggest debt, so it takes a while: gone in month twenty-one. Then Card B in month twenty-three, the personal loan in twenty-five, and the car in month thirty.",
      type="timeline", title="Avalanche: debts paid off",
      events=[{"when": f"Month {A['paid_off'][n]}", "text": n.replace(" loan", "\nloan") if " " in n and "Card" not in n else n,
               "color": "blue"} for n in ["Card A", "Card B", "Personal loan", "Car loan"]])
scene("Notice something. For twenty months, not a single debt gets crossed off. That's a long time to keep going on willpower.",
      type="stat", value="20 months", label="before the first debt is gone", sub="avalanche, in our example", color="gold")
scene("Now the snowball. Card B is gone in month five. The personal loan in month fourteen. Card A in month twenty-six, and the car in month thirty-one.",
      type="timeline", title="Snowball: debts paid off",
      events=[{"when": f"Month {SN['paid_off'][n]}", "text": n.replace(" loan", "\nloan") if "Card" not in n else n,
               "color": "green"} for n in ["Card B", "Personal loan", "Card A", "Car loan"]])
scene("Now the cost. This line is the extra interest the snowball pays, month by month. It keeps growing while Card A sits at twenty-four percent, then it stops.",
      type="line", title="Extra interest paid with the snowball, so far", x=list(range(0, 32)),
      series=[{"label": f"+${GAP_CUM[-1]:,.0f}", "values": GAP_CUM, "color": "red"}])
scene("Final score. Avalanche: debt-free in thirty months, about four thousand four hundred seventy dollars of interest. Snowball: thirty-one months, about five thousand fifty-five. So the avalanche saves about five hundred eighty-seven dollars, and a month.",
      type="table", title="Final score (our example)",
      header=["", "Debt-free", "Interest", "First win"],
      rows=[["Avalanche", f"{A['months']} mo", D(A["interest"]), f"month {FIRST_A}"],
            ["Snowball", f"{SN['months']} mo", D(SN["interest"]), f"month {FIRST_S}"],
            ["Difference", "1 mo", D(SAVE), "16 mo"]],
      highlight_row=2, col_colors={"1": "text", "2": "red", "3": "green"})
scene("So on the math alone, the avalanche wins. The snowball paid about thirteen percent more interest here. But the snowball got its first win sixteen months sooner. Does that matter? Researchers have actually tested it.",
      type="columns", title="Months until the first debt is gone", format="num", highlight=1,
      items=[{"label": "Snowball", "value": FIRST_S, "display": f"month {FIRST_S}", "color": "green"},
             {"label": "Avalanche", "value": FIRST_A, "display": f"month {FIRST_A}", "color": "blue"}])

# ---------------------------------------------------------------- 4
scene("Chapter four. What research says.", type="chapter", n=4, title="What research says")
scene("In twenty twelve, Kellogg researchers David Gal and Blakeley McShane studied about six thousand people in a debt settlement program.",
      type="photo", file="assets/photos/piggy_bank_coin_drop.jpg", layout="side", focus=[0.5, 0.5],
      title="Gal & McShane (2012)", value="≈ 6,000 people", label="in a debt settlement program",
      sub="Journal of Marketing Research", color="gold")
scene("They found that closing accounts, no matter how small the balances, predicted who went on to wipe out all their debt.",
      type="quote", text="Closing accounts predicted\nsuccessful debt elimination", first_color="text", color="green",
      source="regardless of the dollar size · Gal & McShane, Journal of Marketing Research, 2012")
scene("A twenty sixteen study in the Journal of Consumer Research found something similar. Focusing payments on one account, instead of spreading them out, boosted people's motivation to get out of debt. The boost was biggest when the money went to the smallest balances.",
      type="bullets", title="Kettle, Trudel, Blanchard & Häubl (2016)",
      items=["Focus on one account, not all of them", "Motivation goes up", "Biggest boost: the smallest balances"])
scene("Two honest caveats. These studies link small wins with sticking with it. They don't prove the snowball works better for everyone. And the math doesn't change: the avalanche still costs less.",
      type="stat_grid", title="Read the research carefully",
      items=[{"value": "Linked", "label": "small wins & finishing", "sub": "not proof for everyone", "color": "gold"},
             {"value": f"${SAVE:,.0f}", "label": "avalanche still saves", "sub": "in our example", "color": "blue"}])
scene("So here's a fair rule. If you'll stick with it no matter what, use the avalanche. If you need early wins to keep going, the snowball's extra cost may be worth it. The best method is the one you finish.",
      type="versus", title="Which should you pick?",
      left={"label": "You stay on track", "value": "Avalanche", "sub": "least interest", "color": "blue"},
      right={"label": "You need early wins", "value": "Snowball", "sub": "faster first win", "color": "green"},
      verdict="The best method is the one you finish")
scene("But what if you could shrink the interest rate itself? That's the pitch of balance transfers and consolidation loans. Both can help. Both have traps.",
      type="photo", file="assets/photos/card_payment_terminal.jpg", layout="full", focus=[0.5, 0.45],
      title="Can you lower the rate?", label="balance transfers & consolidation loans: both have traps")

# ---------------------------------------------------------------- 5
scene("Chapter five. Balance transfers and consolidation.", type="chapter", n=5, title="Transfers and consolidation")
scene("A balance transfer moves card debt to a new card with a low or zero percent rate for a set time. It's rarely free. Experian says transfer fees are typically three to five percent of the amount.",
      type="stat", value="3%–5%", label="typical balance transfer fee", sub="of the amount you move · Experian, 2026", color="gold")
scene("Say Card A's nine thousand moves to an example offer: zero percent for fifteen months, with a three percent fee. That's two hundred seventy dollars, added to the balance.",
      type="equation", title="Example transfer (illustration)",
      lines=[{"text": "$9,000 × 3% fee", "color": "muted", "size": 84},
             {"text": f"= ${FEE:,.0f} added", "color": "red", "size": 120},
             {"text": "then 0% for 15 months, 24% after", "color": "text", "size": 54}])
scene("Keep the same thousand-dollar avalanche plan, and the total cost falls from about four thousand four hundred seventy dollars to about two thousand five hundred seventy, fee included. Debt-free two months sooner. Even so, about eleven hundred dollars is still on that card when the promo ends.",
      type="hbars", title="Interest + fees, avalanche plan",
      items=[{"label": "No transfer", "value": A["interest"], "display": D(A["interest"]), "color": "red"},
             {"label": "With transfer", "value": BT_COST, "display": D(BT_COST), "color": "green"}])
scene("Now the trap. Pay only the minimum on that card during the promo, and fifteen months later almost eight thousand dollars is still there, now back at twenty-four percent. And new purchases on that card may be charged interest right away.",
      type="photo", file="assets/photos/credit_card_tap_terminal_hand.jpg", layout="side", focus=[0.5, 0.4],
      title="The 0% trap", value=f"≈ ${lone:,.0f}", label="still owed after 15 months of minimums",
      sub="back at 24% · new purchases may be charged right away (CFPB)", color="red")
scene("A consolidation loan rolls several debts into one fixed loan. The Fed's average rate on a two-year bank personal loan was eleven point nine percent. Card accounts paying interest averaged twenty-two point three six, almost double.",
      type="versus", title="Bank rates, Q3 2026 (Federal Reserve)",
      left={"label": "Credit card", "value": "22.36%", "sub": "accounts charged interest", "color": "red"},
      right={"label": "2-year personal loan", "value": "11.9%", "sub": "average at banks", "color": "green"})
scene("Our two cards, ten and a half thousand dollars, at that rate over two years, if you qualify for it: about four hundred ninety-four dollars a month, then done. Compare the A-P-R, which adds the loan's fees to the rate, not just the rate itself.",
      type="count", to=round(CONS_PMT), prefix="$", label="a month for 24 months", sub="$10,500 at 11.9% · illustration", color="green")
scene("The catch with both: they only work if the cards stay at zero. Run them up again, and you owe the loan and the cards. The F-T-C also warns that a loan backed by your home puts the home at risk.",
      type="bullets", title="Before you transfer or consolidate", color="red",
      items=["Pay it off before the promo ends", "Don't run the cards up again", "Compare APRs, not just rates",
             "Home-backed loan = home at risk (FTC)"])
scene("Which brings us to the most common debt plan of all, and the most expensive one.",
      type="photo", file="assets/photos/online_shopping_phone_cart.jpg", layout="full", focus=[0.5, 0.5],
      title="The most common plan", label="...and the most expensive one")

# ---------------------------------------------------------------- 6
scene("Chapter six. The minimum payment trap.", type="chapter", n=6, title="The minimum payment trap")
scene("Paying only the minimums. Same household, same debts. Instead of thirty months, it takes two hundred fifty-nine months. That's more than twenty-one years.",
      type="line", title="Total balance owed, by year", x=list(range(0, 23)),
      series=[{"label": "Minimums only", "values": [MO["total"][min(12 * y, MO["months"])] for y in range(0, 23)], "color": "red"},
              {"label": "Plan", "values": [A["total"][min(12 * y, A["months"])] for y in range(0, 4)], "color": "green"}])
scene("Why? The minimum shrinks as the balance shrinks. Five years in, Card A still owes about four thousand nine hundred dollars, and its minimum is down to about one hundred forty-eight. You pay less, so you pay longer.",
      type="stat_grid", title="Card A, minimums only",
      items=[{"value": "$270", "label": "minimum, month one", "sub": "on $9,000", "color": "gold"},
             {"value": f"${round(min_y5)}", "label": "minimum, year five", "sub": f"still owes ≈ ${cardA_bal_y5 / 1e3:.1f}K", "color": "red"}])
scene("In total, they'd pay about nineteen thousand six hundred dollars in interest, on twenty-five thousand borrowed. About forty-four thousand six hundred dollars in all.",
      type="waterfall", title="Minimums only: what they'd pay",
      steps=[{"label": "Borrowed", "value": TOTAL, "kind": "start", "display": "$25,000"},
             {"label": "Interest", "value": MO["interest"], "kind": "plus", "display": f"+{D(MO['interest'])}", "color": "red"},
             {"label": "Total paid", "value": PAID_MO, "kind": "total", "display": D(PAID_MO), "color": "gold"}])
scene("The fix doesn't even need a bigger budget. Just never let the payment shrink. Keep paying the first month's seven hundred twenty-eight dollars, and the same avalanche plan is done in forty-seven months, not two hundred fifty-nine, with less than half the interest.",
      type="hbars", title="Months to debt-free", format="num",
      items=[{"label": "Minimums only", "value": MO["months"], "display": f"{MO['months']} mo", "color": "red"},
             {"label": "Keep $728 fixed", "value": FX["months"], "display": f"{FX['months']} mo", "color": "gold"},
             {"label": "$1,000 fixed", "value": A["months"], "display": f"{A['months']} mo", "color": "green"}])
scene("In the US, most card statements must show how long the minimum alone would take. Look for the minimum payment warning box. And if even the minimums don't fit your budget, there's help that doesn't cost a fortune.",
      type="photo", file="assets/photos/check_credit_report_tiles.jpg", layout="side", focus=[0.5, 0.5],
      title="Check your statement", value="The warning box", label="\"Minimum Payment Warning\" on US card bills",
      sub="Regulation Z · Credit CARD Act", color="gold")

# ---------------------------------------------------------------- 7
scene("Chapter seven. Getting help, and your plan.", type="chapter", n=7, title="Getting help, and your plan")
scene("If you're missing payments, or the minimums don't fit, talk to a nonprofit credit counselor. In the US, the National Foundation for Credit Counseling is one nonprofit network. The F-T-C says a counselor reviews your finances and can set up a debt management plan, which can take forty-eight months or more.",
      type="photo", file="assets/photos/business_meeting_coworkers.jpg", layout="full", focus=[0.5, 0.45],
      title="Nonprofit credit counseling", value="48+ months", label="a debt management plan can take this long (FTC)", color="gold")
scene("Ask about fees first. Nonprofit doesn't always mean free. And be careful with debt settlement companies. The F-T-C says they can't charge you before they settle a debt. You could be sued while you wait, and forgiven debt may be taxed.",
      type="bullets", title="Red flags (FTC)", color="red",
      items=["Fees before any help is given", "\"Nonprofit\" isn't the same as free",
             "Settlement: you could be sued meanwhile", "Forgiven debt may be taxable"])
scene("Here's the whole plan in four steps. One: list every debt. Two: pick one fixed monthly number, and never let it shrink. Three: choose avalanche or snowball, and aim all the extra at one debt. Four: when a debt is gone, roll its payment into the next.",
      type="flywheel", title="Your 4-step plan", center="Debt-free",
      steps=["1 · List every debt", "2 · One fixed number", "3 · Avalanche or snowball", "4 · Roll payments on"])
scene("Same twenty-five thousand dollars. Thirty months with a plan, more than twenty-one years without one. The method matters less than the plan. And the plan only works if you start.",
      type="photo", file="assets/photos/family_beach_sunset.jpg", layout="full", focus=[0.5, 0.5],
      title="30 months, or 21+ years", label="the method matters less than the plan")
scene("If this helped, subscribe. We break down how money really works, every week.",
      type="cta", lines=["How money", "really works."], sub="Subscribe for weekly breakdowns")

# ---------------------------------------------------------------- checks
types = [s["visual"]["type"] for s in S]
for a, b in zip(S, S[1:]):
    assert a["visual"]["type"] != b["visual"]["type"], ("same visual twice in a row", a["say"][:40])
words = sum(len(s["say"].split()) for s in S)
chapters = [s["visual"]["title"] for s in S if s["visual"]["type"] == "chapter"]
photos = [s["visual"]["file"] for s in S if s["visual"]["type"] == "photo"]
assert 1400 <= words <= 1700, words
assert 40 <= len(S) <= 70, len(S)
assert 6 <= len(chapters) <= 7
assert len(set(types)) >= 10
assert 6 <= len(photos) <= 10 and len(set(photos)) == len(photos)
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
for f in photos:
    assert os.path.exists(os.path.join(root, f)) and os.path.exists(os.path.join(root, f[:-4] + ".json")), f
# retention: payoff number inside the first ~10 s; intro under ~60 s of speech
assert S[0]["say"].startswith("Twenty-five thousand dollars of debt. Paid off in thirty months, or in more than twenty-one years.")
intro_words = sum(len(x["say"].split()) for x in S[:types.index("chapter")])
assert intro_words <= 150, intro_words
LOOPS = ["Where do you even start? With a list.", "that's exactly where the two methods split.",
         "Researchers have actually tested it.", "Both can help. Both have traps.",
         "the most common debt plan of all, and the most expensive one.", "there's help that doesn't cost a fortune."]
ends = [S[k - 1]["say"] for k, t in enumerate(types) if t == "chapter" and k > types.index("chapter")]
assert len(ends) == len(LOOPS) and all(l in e for l, e in zip(LOOPS, ends)), ends

SOURCES = [
    "New York Fed, Household Debt and Credit Report, Q3 2026 (Nov 10, 2026): https://www.newyorkfed.org/newsevents/news/research/2026/20261110",
    "Federal Reserve, G.19 Consumer Credit (Nov 6, 2026; Terms of Credit, commercial banks): https://www.federalreserve.gov/releases/g19/current/default.htm",
    "Gal & McShane, Can Small Victories Help Win the War? Evidence from Consumer Debt Management, Journal of Marketing Research (2012); Kellogg summary: https://www.kellogg.northwestern.edu/news/blog/2012/08/07/the-snowball-approach-to-debt/",
    "Kettle, Trudel, Blanchard & Häubl, Repayment Concentration and Consumer Motivation to Get Out of Debt, Journal of Consumer Research 43(3) (2016); HBR summary (Dec 27, 2016): https://hbr.org/2016/12/research-the-best-strategy-for-paying-off-credit-card-debt",
    "Experian, What Is a Balance Transfer Fee? (Sep 28, 2026): https://www.experian.com/blogs/ask-experian/what-is-a-balance-transfer-fee/",
    "CFPB, You could still end up paying interest on a zero percent interest credit card offer: https://www.consumerfinance.gov/about-us/blog/you-could-still-end-up-paying-interest-on-a-zero-percent-interest-credit-card-offer/",
    "CFPB, What is the difference between a loan interest rate and the APR?: https://www.consumerfinance.gov/ask-cfpb/what-is-the-difference-between-a-loan-interest-rate-and-the-apr-en-733/",
    "Regulation Z, 12 CFR 1026.7(b)(12), minimum payment warning: https://www.consumerfinance.gov/rules-policy/regulations/1026/7/",
    "FTC, How To Get Out of Debt (Dec 2025): https://consumer.ftc.gov/articles/how-get-out-debt",
    "National Foundation for Credit Counseling: https://www.nfcc.org",
]

DESCRIPTION = (
    "How to pay off debt fast: we race the debt avalanche vs the debt snowball month by month for one example "
    "household with $25,000 of debt and a fixed $1,000 a month. The avalanche saves about $587 in interest and a "
    "month; the snowball crosses off the first debt 16 months sooner. Paying only the minimums would take more than "
    "21 years. Plus what research says about motivation, balance transfers, consolidation loans, credit counseling "
    "and a simple 4-step plan.\n\n"
    "Example (ours, an illustration): Card A $9,000 at 24%, Card B $1,500 at 18%, personal loan $4,500 at 12% "
    "($160/month), car loan $10,000 at 7.5% ($260/month). Card minimum = interest + 1% of the balance, at least $35 "
    "(a common formula). Rates fixed, no new spending. Balance transfer example: 0% for 15 months, 3% fee, 24% after. "
    "Consolidation example: $10,500 over 24 months at 11.9%. Your card terms and results will differ.\n\n"
    "Sources:\n" + "\n".join("- " + s for s in SOURCES) + "\n\n"
    "For education only. Not financial advice. We don't recommend any lender, card or company.\n\n"
    "#debtfree #personalfinance #creditcarddebt #debtsnowball #moneytips"
)

spec = {
    "id": "L017_debt_payoff", "currency": "usd", "voice": "af_heart", "speed": 1.0, "gap": 0.35,
    "badge": "SMART FINANCING",
    "disclaimer": "Example household · illustration · education, not financial advice",
    "caption_fix": {"A-P-R": "APR", "F-T-C": "FTC"},
    "title": "How to Pay Off Debt Fast: Avalanche vs Snowball, Real Math",
    "intro_chapter": "30 months or 21 years?",
    "thumbnail": {"big": "21 YRS", "line": "On minimum payments", "tag": "AVALANCHE VS SNOWBALL", "color": "red",
                  "photo": {"file": "assets/photos/credit_cards_fanned.jpg", "focus": [0.5, 0.5]}},
    "description": DESCRIPTION,
    "tags": ["how to pay off debt fast", "debt avalanche vs debt snowball", "debt snowball", "debt avalanche",
             "pay off credit card debt", "minimum payment trap", "balance transfer", "debt consolidation loan",
             "credit counseling", "get out of debt", "personal finance", "debt free"],
    "localizations": {
        "es": {"title": "Cómo pagar deudas rápido: avalancha vs bola de nieve",
               "summary": "Cómo salir de deudas rápido: comparamos mes a mes el método avalancha y el método bola de "
                          "nieve para un hogar de ejemplo con 25.000 dólares de deuda y 1.000 dólares al mes. La "
                          "avalancha ahorra unos 587 dólares; la bola de nieve elimina la primera deuda 16 meses antes. "
                          "Pagando solo el mínimo, tardarían más de 21 años."},
        "pt": {"title": "Como quitar dívidas rápido: avalanche vs bola de neve",
               "summary": "Como sair das dívidas mais rápido: comparamos mês a mês o método avalanche e o bola de neve "
                          "para uma família de exemplo com 25.000 dólares de dívida e 1.000 dólares por mês. O avalanche "
                          "economiza cerca de 587 dólares; o bola de neve quita a primeira dívida 16 meses antes. "
                          "Pagando só o mínimo, levariam mais de 21 anos."},
        "hi": {"title": "क़र्ज़ जल्दी कैसे चुकाएँ: एवलांच बनाम स्नोबॉल, असली हिसाब",
               "summary": "क़र्ज़ जल्दी चुकाने के दो मशहूर तरीक़े, एवलांच और स्नोबॉल, एक उदाहरण परिवार पर महीने-दर-महीने: "
                          "25,000 डॉलर का क़र्ज़ और हर महीने 1,000 डॉलर। एवलांच लगभग 587 डॉलर बचाता है; स्नोबॉल पहला "
                          "क़र्ज़ 16 महीने पहले ख़त्म करता है। सिर्फ़ मिनिमम भरने पर 21 साल से ज़्यादा लगेंगे।"},
        "id": {"title": "Cara Cepat Lunasi Utang: Avalanche vs Snowball",
               "summary": "Cara cepat melunasi utang: kami bandingkan metode avalanche dan snowball bulan demi bulan "
                          "untuk satu rumah tangga contoh dengan utang 25.000 dolar dan 1.000 dolar per bulan. Avalanche "
                          "menghemat sekitar 587 dolar; snowball melunasi utang pertama 16 bulan lebih cepat. Jika hanya "
                          "membayar minimum, butuh lebih dari 21 tahun."},
        "de": {"title": "Schulden schnell abbezahlen: Lawine vs Schneeball",
               "summary": "Schulden schneller abbezahlen: Wir vergleichen die Lawinen- und die Schneeball-Methode Monat "
                          "für Monat für einen Beispielhaushalt mit 25.000 Dollar Schulden und 1.000 Dollar im Monat. "
                          "Die Lawine spart rund 587 Dollar; der Schneeball tilgt die erste Schuld 16 Monate früher. "
                          "Nur mit Mindestzahlungen dauert es über 21 Jahre."},
        "fr": {"title": "Rembourser ses dettes vite : avalanche ou boule de neige",
               "summary": "Rembourser ses dettes plus vite : nous comparons mois par mois la méthode avalanche et la "
                          "boule de neige pour un foyer type avec 25 000 dollars de dettes et 1 000 dollars par mois. "
                          "L'avalanche économise environ 587 dollars ; la boule de neige solde la première dette 16 mois "
                          "plus tôt. Avec seulement le minimum, plus de 21 ans."},
    },
    "scenes": S,
}
assert len(spec["title"]) <= 60, len(spec["title"])
assert len(spec["thumbnail"]["big"]) <= 7 and len(spec["thumbnail"]["line"]) <= 22
assert all(len(l["title"]) <= 60 for l in spec["localizations"].values())
assert len(DESCRIPTION.encode()) < 4_000, len(DESCRIPTION.encode())

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "L017_debt_payoff.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out, len(S), "scenes,", words, "words,", len(chapters), "chapters, intro", intro_words, "words, title",
      len(spec["title"]), "chars, photos", len(photos), "desc bytes", len(DESCRIPTION.encode()))
print("types:", dict(Counter(types)))
