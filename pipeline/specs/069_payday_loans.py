"""Video 069 (global/USD): payday loans, why a $15 fee is a 391% APR and how rollovers stack. Pillar: Money Traps.
Fee/term/APR and rollover facts from the CFPB; the $400 loan is our example."""
import json, os

# ---------------------------------------------------------------- sourced facts (checked 2026-12-02)
# CFPB, "Payday Loans and Deposit Advance Products" white paper (Apr 24, 2013) / "Payday Loans: Highlights from CFPB
# Research": median storefront fee $15 per $100 borrowed, median term 14 days -> "an annual percentage rate of 391
# percent". CFPB Ask CFPB "What is an APR and why is it higher than the interest rate for my payday loan?" uses the
# same example ($15 per $100 for two weeks, "391 percent").
FEE_PER_100, TERM_DAYS, CFPB_APR = 15, 14, 391
# CFPB press release + Data Point "Payday Lending" (Mar 25, 2014), 12 million loans in 30 states:
# "Four out of five payday loans are rolled over or renewed within 14 days" and "consumers who take out an initial
# loan and six renewals will have paid more in fees than the original loan amount."
ROLLED_SHARE = 4 / 5
ROUNDS_TO_EXCEED = 1 + 6          # initial loan + six renewals
# NCUA rule 12 CFR 701.21(c)(7)(iii)-(iv): federal credit union "payday alternative loans" (PALs I up to $1,000,
# PALs II up to $2,000); "The federal credit union does not rollover any payday alternative loan."

# ---------------------------------------------------------------- the math
apr = FEE_PER_100 / 100 * 365 / TERM_DAYS
assert round(apr * 100) == CFPB_APR                        # 15% x 365 / 14 = 391.07% -> "three hundred ninety-one"
assert FEE_PER_100 * ROUNDS_TO_EXCEED > 100                # CFPB: 7 fees of $15 = $105 > the $100 borrowed

# our example: a $400 loan rolled over and over
LOAN = 400
fee = LOAN * FEE_PER_100 / 100
rounds = list(range(1, ROUNDS_TO_EXCEED + 1))
cum_fees = [fee * r for r in rounds]
assert fee == 60                                            # "sixty dollars every two weeks"
assert cum_fees[-1] == 420                                  # "after seven rounds, fees hit four hundred twenty"
assert cum_fees[-1] > LOAN and cum_fees[-2] < LOAN          # 7th fee is the one that passes the loan itself
assert ROUNDS_TO_EXCEED * TERM_DAYS == 98                   # 7 two-week rounds = 14 weeks (description)
print(f"APR {apr:.2%}; fees after {ROUNDS_TO_EXCEED} rounds ${cum_fees[-1]:.0f} on a ${LOAN} loan")

spec = {
    "id": "069_payday_loans", "hook": "Is a $15 fee really 391%?",
    "currency": "usd", "voice": "af_heart", "speed": 1.05,
    "badge": "MONEY TRAP",
    "disclaimer": "Source: CFPB · fees vary by state · $400 loan is an example",
    "title": "Payday Loan APR: Why a $15 Fee Is 391%",
    "description": (
        "Why is a payday loan's APR so high? A typical payday loan charges $15 for every $100 borrowed for two weeks. "
        "Over a year, that works out to an APR of about 391%, according to the Consumer Financial Protection Bureau. "
        "And the CFPB found that four out of five payday loans are rolled over or renewed within 14 days, so the "
        "fees keep stacking.\n\n"
        f"Example: a ${LOAN} loan at $15 per $100 costs ${fee:.0f} every two weeks. After seven rounds (the first loan "
        f"plus six renewals, about 14 weeks), the fees reach ${cum_fees[-1]:.0f} and the ${LOAN} is still owed. "
        "Fees and rules vary by state. Safer options to ask about first: a payment plan with the company you owe, "
        "or a small-dollar loan from a credit union (federal credit union payday alternative loans can't be rolled "
        "over). Not financial advice.\n\n"
        "Sources: CFPB, Payday Loans and Deposit Advance Products white paper (Apr 24, 2013); CFPB, What is an APR "
        "and why is it higher than the interest rate for my payday loan? (consumerfinance.gov); CFPB, Data Point: "
        "Payday Lending and press release (Mar 25, 2014); NCUA rule 12 CFR 701.21(c)(7).\n\n"
        "#paydayloans #debt #personalfinance #moneytips #APR"
    ),
    "tags": ["payday loans", "payday loan apr", "payday loan interest", "how payday loans work", "391% apr",
             "payday loan rollover", "cash advance", "debt trap", "personal finance", "cfpb"],
    "localizations": {
        "es": {"title": "Préstamos de día de pago: por qué $15 equivalen a 391%",
               "summary": "Un préstamo de día de pago típico cobra 15 dólares por cada 100 durante dos semanas: una TAE de unos 391%, según la CFPB. Y cuatro de cada cinco se renuevan, así que las comisiones se acumulan."},
        "pt": {"title": "Empréstimo payday: por que uma taxa de $15 vira 391%",
               "summary": "Um empréstimo payday típico cobra US$ 15 a cada US$ 100 por duas semanas: uma taxa anual de cerca de 391%, segundo a CFPB. E quatro em cada cinco são renovados, então as taxas se acumulam."},
        "hi": {"title": "Payday लोन: $15 की फ़ीस 391% APR कैसे बनती है",
               "summary": "आम payday लोन हर $100 पर दो हफ़्ते के लिए $15 लेता है: CFPB के मुताबिक़ यह सालाना करीब 391% APR है। और हर पाँच में से चार लोन रोलओवर या रिन्यू होते हैं, इसलिए फ़ीस बढ़ती जाती है।"},
        "id": {"title": "Pinjaman Payday: Kenapa Biaya $15 Sama dengan 391%",
               "summary": "Pinjaman payday biasa memungut 15 dolar per 100 dolar untuk dua minggu: APR sekitar 391%, menurut CFPB. Empat dari lima pinjaman diperpanjang, jadi biayanya terus menumpuk."},
        "de": {"title": "Payday-Kredite: Warum 15 $ Gebühr 391 % Zins sind",
               "summary": "Ein typischer Payday-Kredit kostet 15 Dollar pro 100 Dollar für zwei Wochen: laut CFPB rund 391 % effektiver Jahreszins. Vier von fünf werden verlängert, und die Gebühren stapeln sich."},
        "fr": {"title": "Prêts sur salaire : pourquoi 15 $ de frais = 391 %",
               "summary": "Un prêt sur salaire typique coûte 15 dollars pour 100 dollars sur deux semaines : un TAEG d'environ 391 %, selon la CFPB. Et quatre sur cinq sont reconduits, donc les frais s'accumulent."},
    },
    "thumbnail": {"big": f"{CFPB_APR}%", "line": "The $15 fee trap", "color": "red",
                  "photo": {"file": "assets/photos/payday_loans_storefront.jpg", "focus": [0.4, 0.5]}},
    "scenes": [
        # hook: the payoff number on frame 0 + open loop ("how?")
        {"say": "A fifteen dollar payday fee can equal three hundred ninety-one percent. How?",
         "visual": {"type": "photo", "file": "assets/photos/payday_loans_storefront.jpg", "focus": [0.4, 0.5],
                    "value": f"{CFPB_APR}%", "label": "APR of a typical payday loan (CFPB)", "color": "red"}},
        {"say": "The typical fee: fifteen dollars per hundred, for two weeks.",
         "visual": {"type": "equation", "title": "A typical payday loan",
                    "lines": [{"text": f"${FEE_PER_100} per $100", "color": "text", "size": 120},
                              {"text": f"due in {TERM_DAYS} days", "color": "gold", "size": 96}]}},
        {"say": "Over a year, that works out to three hundred ninety-one percent.",
         "visual": {"type": "stat", "value": f"{CFPB_APR}%", "label": "APR  =  15% × 365 ÷ 14 days",
                    "sub": "CFPB", "color": "red"}},
        # mid-video re-hook
        {"say": "Here's the catch: four in five payday loans get rolled over or renewed.",
         "visual": {"type": "photo", "file": "assets/photos/bill_due_dates_planner.jpg", "focus": [0.5, 0.5],
                    "value": "4 in 5", "label": "rolled over or renewed within 14 days (CFPB)", "color": "gold"}},
        {"say": "Each rollover means another fee. Borrow four hundred: sixty dollars every two weeks.",
         "visual": {"type": "equation", "title": f"Example: a ${LOAN} loan",
                    "lines": [{"text": f"${LOAN} × 15%", "color": "text", "size": 110},
                              {"text": f"= ${fee:.0f} fee", "color": "red", "size": 120},
                              {"text": "every two weeks", "color": "muted", "size": 72}]}},
        {"say": "After seven rounds, fees hit four hundred twenty.",
         "visual": {"type": "line", "title": "Fees paid so far (example)", "format": "usd",
                    "x": rounds, "x_label": "two-week rounds",
                    "series": [{"label": "Fees", "values": cum_fees, "color": "red"}],
                    "hline": {"value": LOAN, "label": f"the loan: ${LOAN}", "at": 1.2}}},
        {"say": "And you still owe the original four hundred.",
         "visual": {"type": "compare", "title": "After 7 rounds (~14 weeks)", "format": "usd",
                    "left": {"label": "Fees paid", "value": cum_fees[-1], "color": "red"},
                    "right": {"label": "Still owed", "value": LOAN, "color": "gold"}}},
        {"say": "Safer options: a payment plan with the biller, or a credit union.",
         "visual": {"type": "pair", "title": "Ask first",
                    "left": {"label": "Payment plan", "sub": "ask who you owe", "color": "green"},
                    "right": {"label": "Credit union", "sub": "small-dollar loan", "color": "blue"}}},
        {"say": "Federal credit union payday alternative loans can't be rolled over.",
         "visual": {"type": "equation", "title": "Federal credit union PALs",
                    "lines": [{"text": "No rollovers.", "color": "green", "size": 120},
                              {"text": "By rule.", "color": "text", "size": 96}]}},
        # loop line: runs back into "A fifteen dollar payday fee..."
        {"say": "Because fifteen dollars is never just fifteen dollars.",
         "visual": {"type": "cta", "lines": ["$15 is never", "just $15."], "sub": "Follow for daily money lessons"}},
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
assert sum(s["visual"]["type"] == "photo" for s in spec["scenes"]) in (2, 3)
print(f"{len(words)} scenes, {sum(words)} words (~{sum(words) / 2.9:.0f} s)")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "069_payday_loans.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
