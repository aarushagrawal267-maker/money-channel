"""Video 060 (global): Starbucks holds customers' prepaid money interest-free, and keeps what's never spent (breakage).
Pillar: Case Studies (business breakdown)."""
import json, os

# ---------------------------------------------------------------- sourced facts
# Starbucks Corp. Form 10-K for fiscal 2026 (52 weeks ended Sept 27, 2026; filed Nov 12, 2026, SEC EDGAR accession
# 0000829224-26-000162), $ millions.
# Note 11 Deferred Revenue, "Changes in our deferred revenue balance related to our stored value cards and loyalty
# program": balance Sept 28, 2025 1,751.7; "Revenue deferred - card activations, card reloads and Stars earned"
# 15,130.7; "Revenue recognized - card and Stars redemptions and breakage" (14,995.1); other (8.9); divestiture of
# China retail (199.7); balance Sept 27, 2026 1,678.7 (about $1.6B of it current).
BAL_START, LOADED, REDEEMED, OTHER, DIVEST, BAL_END = 1_751.7e6, 15_130.7e6, 14_995.1e6, -8.9e6, -199.7e6, 1_678.7e6
# Note 1 (Stored value cards): "Amounts loaded onto stored value cards are initially recorded as deferred revenue and
# recognized as revenue upon redemption"; in the U.S. cards "do not have an expiration date"; breakage revenue fiscal
# 2026: $198.2M in company-operated coffeehouse revenues + $24.0M in licensed coffeehouse revenues.
BREAKAGE_CO, BREAKAGE_LIC = 198.2e6, 24.0e6
# Consolidated statement of earnings / MD&A: interest expense fiscal 2026 $(531.3)M; total net revenues $37,910.6M.
INTEREST_EXPENSE = 531.3e6
CARD_INTEREST = 0          # card / app balances earn the customer no interest (no interest is paid on them)
TOTAL_REV = 37_910.6e6

# ---------------------------------------------------------------- checks behind spoken / shown claims
assert abs(BAL_START + LOADED - REDEEMED + OTHER + DIVEST - BAL_END) < 0.1e6   # roll-forward ties out
assert round(BAL_END / 1e9, 1) == 1.7                                     # "one point seven billion"
assert round(LOADED / 1e9) == 15 and round(REDEEMED / 1e9) == 15          # "about fifteen billion went in ... nearly all came out"
BREAKAGE = BREAKAGE_CO + BREAKAGE_LIC
assert abs(BREAKAGE - 222.2e6) < 1e3                                      # "two hundred twenty two million"
assert round(INTEREST_EXPENSE / 1e6) == 531                               # "five hundred thirty one million"
print(f"balance ${BAL_END/1e9:.2f}B, in ${LOADED/1e9:.1f}B out ${REDEEMED/1e9:.1f}B, breakage ${BREAKAGE/1e6:.1f}M, "
      f"interest ${INTEREST_EXPENSE/1e6:.0f}M")

spec = {
    "id": "060_starbucks_bank", "hook": "Is Starbucks secretly a bank?",
    "currency": "usd", "voice": "af_heart", "speed": 1.05,
    "badge": "BUSINESS BREAKDOWN",
    "disclaimer": "Source: Starbucks fiscal 2026 Form 10-K · see description",
    "title": "Is Starbucks a Bank? Its $1.7B Interest-Free Loan",
    "description": (
        "Is Starbucks a bank? Not quite, but at the end of fiscal 2026 it owed customers $1.7 billion in drinks: money "
        "loaded on Starbucks gift cards and the app, plus unused Rewards Stars. Starbucks pays no interest on that "
        "balance, while interest on its own debt cost it $531 million, and $222 million of card money that's never "
        "spent (breakage) became revenue. Here's how prepaid cards work like an interest-free loan.\n\n"
        "Fiscal 2026 = 52 weeks ended Sept 27, 2026. The $1.7B is Starbucks' deferred revenue for stored value cards "
        "and the loyalty program (it fell from $1.75B partly because Starbucks sold its China retail operations). "
        "$15.1B was loaded on cards or earned as Stars during the year, and $15.0B was redeemed or recognized as "
        "breakage. U.S. Starbucks cards don't expire. Rewards members can earn bonus Stars when they reload a card, "
        "a small perk in return, but no interest.\n\n"
        "Source: Starbucks Corporation Form 10-K for fiscal 2026 (filed Nov 12, 2026): Note 1 (stored value cards, "
        "breakage), Note 11 (deferred revenue), consolidated statement of earnings; reload bonus Stars: The Points Guy, Starbucks Rewards guide (Jul 31, 2026).\n\n"
        "For education only. Not investment advice.\n\n"
        "#starbucks #business #giftcards #howcompaniesmakemoney #money"
    ),
    "tags": ["starbucks", "is starbucks a bank", "starbucks gift card", "starbucks business model",
             "how starbucks makes money", "breakage", "gift card breakage", "deferred revenue", "business breakdown"],
    "localizations": {
        "es": {"title": "¿Starbucks es un banco? Su préstamo sin intereses",
               "summary": "Starbucks debe a sus clientes 1.700 millones de dólares en bebidas: saldo en tarjetas, la app y estrellas Rewards. No paga intereses por ese dinero, y 222 millones nunca se gastan."},
        "pt": {"title": "A Starbucks é um banco? Seu empréstimo sem juros",
               "summary": "A Starbucks deve aos clientes US$ 1,7 bilhão em bebidas: saldo em cartões, no app e Stars do Rewards. Ela não paga juros sobre esse dinheiro, e US$ 222 milhões nunca são gastos."},
        "hi": {"title": "क्या Starbucks एक बैंक है? $1.7 अरब का बिना ब्याज क़र्ज़",
               "summary": "Starbucks पर ग्राहकों का 1.7 अरब डॉलर का ड्रिंक बाकी है: गिफ़्ट कार्ड, ऐप बैलेंस और Rewards Stars। इस पैसे पर वह कोई ब्याज नहीं देता, और 222 मिलियन डॉलर कभी ख़र्च ही नहीं होते।"},
        "id": {"title": "Apakah Starbucks Bank? Pinjaman $1,7 M Tanpa Bunga",
               "summary": "Starbucks berutang minuman senilai 1,7 miliar dolar kepada pelanggan: saldo kartu, aplikasi, dan Stars Rewards. Tidak ada bunga yang dibayar, dan 222 juta dolar tidak pernah dipakai."},
        "de": {"title": "Ist Starbucks eine Bank? 1,7 Mrd. $ zinsfreier Kredit",
               "summary": "Starbucks schuldet Kunden Getränke im Wert von 1,7 Milliarden Dollar: Guthaben auf Karten, in der App und Rewards-Sterne. Zinsen zahlt Starbucks dafür nicht, und 222 Millionen werden nie ausgegeben."},
        "fr": {"title": "Starbucks, une banque ? Son prêt de 1,7 Md$ sans intérêts",
               "summary": "Starbucks doit 1,7 milliard de dollars de boissons à ses clients : soldes de cartes, de l'appli et étoiles Rewards. Aucun intérêt n'est versé, et 222 millions ne sont jamais dépensés."},
    },
    "thumbnail": {"big": f"${BAL_END / 1e9:.1f}B", "line": "Interest-free money", "color": "green",
                  "photo": {"file": "assets/photos/starbucks_card_in_hand.jpg", "focus": [0.5, 0.45]}},
    "scenes": [
        # hook: payoff number on frame 0 + open loop
        {"say": "Starbucks owes one point seven billion dollars in drinks. Why's that smart?",
         "visual": {"type": "photo", "file": "assets/photos/starbucks_store_street.jpg", "focus": [0.6, 0.4],
                    "value": f"${BAL_END / 1e9:.1f}B", "label": "owed in drinks, Sept 2026 (10-K)", "color": "green"}},
        {"say": "That's gift card and app balances, plus unused Rewards stars.",
         "visual": {"type": "equation", "title": "What customers prepaid",
                    "lines": [{"text": "Card + app balances", "color": "text", "size": 76},
                              {"text": "+ unused Stars", "color": "text", "size": 76},
                              {"text": f"= ${BAL_END / 1e9:.1f}B", "color": "green", "size": 130}]}},
        {"say": "About fifteen billion went in last year. Nearly all came out.",
         "visual": {"type": "bars", "title": "Cards + Stars, fiscal 2026", "format": "usd",
                    "items": [{"label": "In", "value": LOADED, "color": "green"},
                              {"label": "Out", "value": REDEEMED, "color": "slate"}]}},
        {"say": "You pay today. You get the latte later.",
         "visual": {"type": "pair", "title": "The deal",
                    "left": {"label": "You", "sub": "pay today", "color": "slate"},
                    "right": {"label": "Starbucks", "sub": "serves later", "color": "green"}}},
        {"say": "Its debt cost Starbucks five hundred thirty one million in interest.",
         "visual": {"type": "stat", "value": f"${INTEREST_EXPENSE / 1e6:.0f}M", "label": "interest expense on its debt",
                    "sub": "fiscal 2026", "color": "red"}},
        # mid-video re-hook
        {"say": "But here's the catch: on your card money, it pays zero.",
         "visual": {"type": "compare", "title": "Interest Starbucks pays", "format": "usd",
                    "left": {"label": "On its debt", "value": INTEREST_EXPENSE, "color": "red"},
                    "right": {"label": "On card money", "value": CARD_INTEREST, "color": "green"}}},
        {"say": "Some balances are never spent. That's called breakage.",
         "visual": {"type": "photo", "file": "assets/photos/starbucks_card_in_hand.jpg", "focus": [0.5, 0.45],
                    "label": "Breakage: card money never spent"}},
        {"say": "That added two hundred twenty two million in revenue last year.",
         "visual": {"type": "stat", "value": f"${BREAKAGE / 1e6:.0f}M", "label": "breakage revenue, fiscal 2026",
                    "sub": "no drink ever made for it", "color": "gold"}},
        {"say": "Lesson: a card balance is an interest-free loan. Load only what you'll spend.",
         "visual": {"type": "equation", "title": "The lesson",
                    "lines": [{"text": "Card balance", "color": "text", "size": 100},
                              {"text": "= 0% loan", "color": "gold", "size": 120},
                              {"text": "Load only what you'll spend", "color": "text", "size": 64}]}},
        # loop line: runs back into "Starbucks owes one point seven billion dollars in drinks..."
        {"say": "Otherwise your money sits there, working for Starbucks.",
         "visual": {"type": "cta", "lines": ["Your money.", "Their loan."], "sub": "Follow for daily money lessons"}},
    ],
}
# ---------------------------------------------------------------- retention checks (AUTOPILOT "Retention rules")
words = [len(s["say"].split()) for s in spec["scenes"]]
for s in spec["scenes"]:
    assert len(s["say"].split()) <= 14, s["say"]
assert len(spec["scenes"][0]["say"].split()) <= 12
for a, b in zip(spec["scenes"], spec["scenes"][1:]):
    assert a["visual"]["type"] != b["visual"]["type"], a["say"]
assert 80 <= sum(words) <= 105, sum(words)
assert "follow" not in spec["scenes"][-1]["say"].lower()
assert len(spec["title"]) <= 60, len(spec["title"])
assert sum(s["visual"]["type"] == "photo" for s in spec["scenes"]) in (2, 3)
print(f"{len(words)} scenes, {sum(words)} words (~{sum(words) / 2.9:.0f} s)")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "060_starbucks_bank.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
