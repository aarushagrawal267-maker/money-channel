"""Video 070 (global/USD): debt avalanche vs debt snowball, 3 debts simulated month by month. Pillar: Smart Financing.
Airs the same day as long video L017 ("How to Pay Off Debt Fast: Avalanche vs Snowball, Real Math"): different
title and a different (simpler, 3-debt) example. All numbers computed here; the household is ours."""
import json, os

# ---------------------------------------------------------------- sourced
# Gal, D. & McShane, B. (2012), "Can Small Victories Help Win the War? Evidence from Consumer Debt Management",
# Journal of Marketing Research 49(4): 487-501 (Kellogg School, Northwestern University). Data from a debt
# settlement firm: closing debt accounts, regardless of their dollar balances, predicted eliminating all the debt.
# (A correlation, not proof that the snowball works for everyone: said as "linked".)

# ---------------------------------------------------------------- the example (ours)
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
print("avalanche", A["months"], round(A["interest"], 2), A["paid_off"])
print("snowball ", S["months"], round(S["interest"], 2), S["paid_off"], "extra", round(EXTRA, 2))

assert sum(d[1] for d in DEBTS) == 18_000
assert 3_250 < A["interest"] < 3_350                     # "about thirty-three hundred" (3,302)
assert 4_250 < S["interest"] < 4_350                     # "about forty-three hundred" (4,303)
assert 975 < EXTRA < 1_025                               # "a thousand more" / hook "costs a thousand more" (1,001)
assert A["months"] == 27 and S["months"] == 28           # debt-free in 27 vs 28 months (description)
assert S["paid_off"]["Personal loan"] == 7               # "snowball clears its first debt in month seven"
assert min(A["paid_off"].values()) == 24                 # avalanche's first payoff: month 24 (shown on screen)
first_month_mins = 9_000 * 0.24 / 12 + 9_000 * PCT + 220 + 90
assert abs(first_month_mins - 580) < 0.01 and BUDGET - first_month_mins == 220   # budget covers the minimums

# cumulative interest lines for the chart, padded to the same length
N = S["months"]
cumA = [round(A["cum"][min(m, A["months"])]) for m in range(N + 1)]
cumS = [round(S["cum"][m]) for m in range(N + 1)]
assert cumS[-1] - cumA[-1] in (1000, 1001, 1002)

spec = {
    "id": "070_avalanche_vs_snowball", "hook": "Snowball or avalanche: which costs less?",
    "currency": "usd", "voice": "af_heart", "speed": 1.05,
    "badge": "SMART FINANCING",
    "disclaimer": "Example debts and rates · your numbers will differ · not financial advice",
    "title": "Debt Snowball vs Avalanche: Which One Costs Less?",
    "description": (
        "Debt snowball vs debt avalanche: which payoff method saves more money? We ran the same three debts and the "
        f"same ${BUDGET}-a-month budget through both, month by month. The avalanche (highest interest rate first) paid "
        f"about ${A['interest']:,.0f} in interest; the snowball (smallest balance first) paid about "
        f"${S['interest']:,.0f}, about ${EXTRA:,.0f} more. But the snowball paid off its first debt in month "
        f"{S['paid_off']['Personal loan']}, versus month {min(A['paid_off'].values())} for the avalanche.\n\n"
        "Example (ours): credit card $9,000 at 24% APR (minimum = interest + 1% of the balance, at least $35), car "
        "loan $7,000 at 7% ($220/month), personal loan $2,000 at 12% ($90/month); $800 a month in total, no new "
        f"spending, rates fixed. Debt-free in {A['months']} months (avalanche) vs {S['months']} (snowball). Your "
        "numbers will differ. Not financial advice.\n\n"
        "Research: Gal & McShane, Can Small Victories Help Win the War? Evidence from Consumer Debt Management, "
        "Journal of Marketing Research (2012): closing accounts, regardless of their size, was linked with paying "
        "off all the debt.\n\n"
        "#debtfree #debtsnowball #personalfinance #moneytips #budgeting"
    ),
    "tags": ["debt snowball vs avalanche", "debt avalanche", "debt snowball", "how to pay off debt",
             "pay off credit card debt", "debt payoff method", "debt free", "personal finance", "budgeting"],
    "localizations": {
        "es": {"title": "Bola de nieve vs avalancha: ¿qué método cuesta menos?",
               "summary": "Mismas tres deudas, mismos 800 dólares al mes: la avalancha (tasa más alta primero) pagó unos 1.000 dólares menos de intereses. Pero la bola de nieve liquidó su primera deuda en el mes 7."},
        "pt": {"title": "Bola de neve x avalanche: qual método custa menos?",
               "summary": "Mesmas três dívidas, mesmos US$ 800 por mês: a avalanche (maior juro primeiro) pagou cerca de US$ 1.000 a menos em juros. Mas a bola de neve quitou a primeira dívida no mês 7."},
        "hi": {"title": "Debt Snowball vs Avalanche: कौन सा तरीका सस्ता है?",
               "summary": "वही तीन क़र्ज़, वही $800 महीना: avalanche (सबसे ऊँची ब्याज दर पहले) ने करीब $1,000 कम ब्याज दिया। लेकिन snowball ने पहला क़र्ज़ 7वें महीने में ही चुका दिया।"},
        "id": {"title": "Debt Snowball vs Avalanche: Mana yang Lebih Murah?",
               "summary": "Tiga utang yang sama, 800 dolar per bulan: metode avalanche (bunga tertinggi dulu) membayar sekitar 1.000 dolar lebih sedikit bunga. Tapi snowball melunasi utang pertamanya di bulan ke-7."},
        "de": {"title": "Schneeball vs. Lawine: Welche Methode kostet weniger?",
               "summary": "Gleiche drei Schulden, gleiche 800 Dollar im Monat: Die Lawine (höchster Zins zuerst) zahlte rund 1.000 Dollar weniger Zinsen. Der Schneeball tilgte seine erste Schuld aber schon in Monat 7."},
        "fr": {"title": "Boule de neige ou avalanche : quelle méthode coûte moins ?",
               "summary": "Mêmes trois dettes, mêmes 800 dollars par mois : l'avalanche (taux le plus élevé d'abord) a payé environ 1 000 dollars d'intérêts en moins. Mais la boule de neige a soldé sa première dette dès le mois 7."},
    },
    "thumbnail": {"big": f"${EXTRA:,.0f}", "line": "Same debts, extra cost", "color": "red",
                  "photo": {"file": "assets/photos/credit_cards_fanned.jpg", "focus": [0.5, 0.5]}},
    "scenes": [
        # hook: payoff number on frame 0 + open loop ("which?")
        {"say": "Same debts, same budget: one payoff method costs a thousand more. Which?",
         "visual": {"type": "photo", "file": "assets/photos/credit_cards_fanned.jpg", "focus": [0.5, 0.5],
                    "value": f"+${EXTRA:,.0f}", "label": "extra interest, same debts (our example)", "color": "red"}},
        {"say": "Example: a twenty-four percent card, a car loan, a personal loan.",
         "visual": {"type": "bars", "title": "Our example: 3 debts", "format": "usd",
                    "items": [{"label": "Card 24%", "value": DEBTS[0][1], "color": "red"},
                              {"label": "Car 7%", "value": DEBTS[1][1], "color": "blue"},
                              {"label": "Loan 12%", "value": DEBTS[2][1], "color": "gold"}]}},
        {"say": "Eight hundred a month: minimums, then extra to one debt.",
         "visual": {"type": "equation", "title": "The budget",
                    "lines": [{"text": f"${BUDGET} a month", "color": "gold", "size": 120},
                              {"text": "minimums first,", "color": "text", "size": 80},
                              {"text": "extra to one debt", "color": "text", "size": 80}]}},
        {"say": "Avalanche: highest rate first. Snowball: smallest balance first.",
         "visual": {"type": "pair", "title": "Two methods",
                    "left": {"label": "Avalanche", "sub": "highest rate first", "color": "blue"},
                    "right": {"label": "Snowball", "sub": "smallest first", "color": "green"}}},
        {"say": "The avalanche pays about thirty-three hundred in interest.",
         "visual": {"type": "line", "title": "Interest paid so far", "format": "usd",
                    "x": list(range(N + 1)), "x_label": "months",
                    "series": [{"label": "Snowball", "values": cumS, "color": "green"},
                               {"label": "Avalanche", "values": cumA, "color": "blue"}]}},
        {"say": "The snowball, about forty-three hundred. A thousand more.",
         "visual": {"type": "compare", "title": "Total interest (our example)", "format": "usd",
                    "left": {"label": "Avalanche", "value": round(A["interest"]), "color": "blue"},
                    "right": {"label": "Snowball", "value": round(S["interest"]), "color": "red"}}},
        # mid-video re-hook
        {"say": "But here's the catch: the snowball clears its first debt in month seven.",
         "visual": {"type": "stat", "value": f"{S['paid_off']['Personal loan']} mo",
                    "label": "until the snowball's first payoff",
                    "sub": f"avalanche: {min(A['paid_off'].values())} months", "color": "green"}},
        {"say": "A Northwestern study linked closing accounts to clearing all debt.",
         "visual": {"type": "photo", "file": "assets/photos/piggy_bank_coins.jpg", "focus": [0.5, 0.5],
                    "title": "Gal & McShane (2012), Northwestern",
                    "label": "Closing accounts linked to paying off all debt"}},
        {"say": "Want the lowest cost? Avalanche. Need quick wins? Snowball.",
         "visual": {"type": "equation", "title": "The rule",
                    "lines": [{"text": "Lowest cost: avalanche", "color": "blue", "size": 80},
                              {"text": "Quick wins: snowball", "color": "green", "size": 80}]}},
        # loop line: ends on a question that runs back into "Same debts, same budget... Which?"
        {"say": "The best plan is the one you finish. So, which one?",
         "visual": {"type": "cta", "lines": ["The best plan:", "the one you finish."], "sub": "Follow for daily money lessons"}},
    ],
}
# ---------------------------------------------------------------- retention checks (AUTOPILOT "Retention rules")
words = [len(s["say"].split()) for s in spec["scenes"]]
for s in spec["scenes"]:
    assert len(s["say"].split()) <= 14, s["say"]                        # one visual per ~4 s
assert len(spec["scenes"][0]["say"].split()) <= 12                         # hook: payoff first, ~2 s
for a, b in zip(spec["scenes"], spec["scenes"][1:]):
    assert a["visual"]["type"] != b["visual"]["type"], a["say"]           # never the same visual twice in a row
assert 80 <= sum(words) <= 105, sum(words)                                 # ~30-40 s
assert "follow" not in spec["scenes"][-1]["say"].lower()                   # loop line, not a spoken CTA
assert len(spec["title"]) <= 60, len(spec["title"])
assert spec["title"] != "How to Pay Off Debt Fast: Avalanche vs Snowball, Real Math"   # L017's title, same day
assert sum(s["visual"]["type"] == "photo" for s in spec["scenes"]) in (2, 3)
print(f"{len(words)} scenes, {sum(words)} words (~{sum(words) / 2.9:.0f} s)")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "070_avalanche_vs_snowball.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
