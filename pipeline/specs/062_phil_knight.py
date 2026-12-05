"""Video 062 (global/US): Phil Knight, from a $50 loan and shoes sold from a car to Nike. Pillar: Founder story.
(The long video L015 "Phil Knight and Nike: From a Car Trunk to a Global Brand" airs the day before; this Short's
title is a different search question on purpose.)"""
import json, os

# ---------------------------------------------------------------- sourced facts
# Shoe Dog (Phil Knight, 2016), publisher's description as carried by Stanford GSB alumni books page
# ("Shoe Dog: A Memoir by the Creator of Nike", checked 2026-12-02): "Phil Knight borrowed fifty dollars from his
# father and launched a company"; "Selling the shoes from the trunk of his Plymouth Valiant, Knight grossed $8,000
# that first year, 1963." (Other sources date the partnership with Bill Bowerman to Jan 25, 1964, so the Short
# says "that first year" and gives no year for the $8,000.)
LOAN = 50
FIRST_YEAR_SALES = 8_000
# Wikipedia "Phil Knight", citing University of Virginia "Nike History and Timeline" and KGW: Tiger shoes made by
# Onitsuka Co. (Kobe, Japan) for which Knight got western US distribution rights (Nov 1962); he worked as a
# Certified Public Accountant (Coopers & Lybrand, then Price Waterhouse) while the business grew; "By 1969" he could
# work full-time for Blue Ribbon Sports. First sales at track meets from his Plymouth Valiant.
TIGER_YEAR, FULL_TIME_YEAR = 1962, 1969
# Wikipedia "Nike, Inc." (history section): tensions with Onitsuka grew in 1971 and the relationship ended in 1972;
# the Swoosh was first used in 1971 and the first Nike-branded shoes were ordered in 1971.
SPLIT_YEAR = 1972
# NIKE, Inc. Q4 FY2026 results, Form 8-K exhibit 99.1 (SEC EDGAR, June 30, 2026): "Full year revenues were $46.4
# billion" (income statement: $46,398 million for the twelve months ended May 31, 2026).
REVENUE_FY26 = 46_398e6

# ---------------------------------------------------------------- checks behind spoken / shown claims
assert LOAN == 50                                             # "a fifty dollar loan from Dad"
assert FIRST_YEAR_SALES == 8000                               # "about eight thousand dollars"
assert round(REVENUE_FY26 / 1e9, 1) == 46.4                   # "forty-six point four billion dollars"
assert int(REVENUE_FY26 / 1e9) == 46                          # hook: "forty-six billion a year"
assert FULL_TIME_YEAR - TIGER_YEAR >= 5                       # "kept a day job for years"
assert SPLIT_YEAR == 1972                                     # "in nineteen seventy-two, that deal ended"
print(f"${LOAN} loan, ${FIRST_YEAR_SALES:,} first year -> ${REVENUE_FY26/1e9:.1f}B revenue FY2026")

spec = {
    "id": "062_phil_knight", "hook": "How did Nike really start?",
    "currency": "usd", "voice": "af_heart", "speed": 1.05,
    "badge": "FOUNDER STORY",
    "caption_fix": {"Nykee": "Nike"},   # Kokoro says "Nike" as "nyke"
    "disclaimer": "Sources: Shoe Dog, Nike 8-K · see description",
    "title": "How Did Nike Start? A $50 Loan From Phil Knight's Dad",
    "description": (
        "How did Nike start? According to his memoir Shoe Dog, Phil Knight borrowed $50 from his father, imported "
        "Japanese running shoes (Onitsuka's Tiger brand) and sold them from his Plymouth Valiant at track meets, "
        "grossing about $8,000 in the first year. He kept working as an accountant for years while the business "
        "grew. The catch: he sold someone else's brand. When the Onitsuka deal ended in 1972, his company had to "
        "stand on its own brand, Nike. In the year to May 2026, Nike's revenue was $46.4 billion. The lesson: "
        "keep your paycheck while you prove an idea, and own the brand you build.\n\n"
        "Sources: Phil Knight, Shoe Dog (2016), publisher's description via Stanford GSB ($50 loan, Plymouth "
        "Valiant, $8,000 first-year sales); University of Virginia Nike timeline and Wikipedia (Onitsuka rights, "
        "accounting job, full-time by 1969, 1972 split); NIKE, Inc. Form 8-K, Q4 and full-year fiscal 2026 results "
        "(June 30, 2026). The $8,000 and $46.4 billion are not inflation-adjusted. The Plymouth Valiant photo shows "
        "the same model, not Knight's own car. Educational content, not investment advice.\n\n"
        "#nike #philknight #founderstory #business #entrepreneur"
    ),
    "tags": ["how did nike start", "phil knight", "nike story", "shoe dog", "blue ribbon sports",
             "onitsuka tiger", "founder story", "business case study", "nike history"],
    "localizations": {
        "es": {"title": "¿Cómo empezó Nike? Un préstamo de 50 $ de su padre",
               "summary": "Phil Knight pidió 50 dólares a su padre y vendía zapatillas japonesas desde su coche. Cuando terminó el trato con Onitsuka en 1972, nació su propia marca: Nike, que facturó 46.400 millones de dólares en el año a mayo de 2026."},
        "pt": {"title": "Como a Nike começou? 50 dólares emprestados do pai",
               "summary": "Phil Knight pegou 50 dólares emprestados do pai e vendia tênis japoneses no próprio carro. Quando o acordo com a Onitsuka acabou em 1972, nasceu a marca própria: Nike, com receita de 46,4 bilhões de dólares no ano até maio de 2026."},
        "hi": {"title": "Nike कैसे शुरू हुई? पिता से 50 डॉलर का कर्ज़",
               "summary": "Phil Knight ने पिता से 50 डॉलर उधार लिए और अपनी कार से जापानी रनिंग शूज़ बेचे। 1972 में Onitsuka से सौदा टूटा तो अपना ब्रांड आया: Nike, जिसकी मई 2026 तक के साल की कमाई 46.4 अरब डॉलर रही।"},
        "id": {"title": "Bagaimana Nike Dimulai? Pinjaman $50 dari Ayah",
               "summary": "Phil Knight meminjam 50 dolar dari ayahnya dan menjual sepatu lari Jepang dari mobilnya. Saat kerja sama dengan Onitsuka berakhir pada 1972, lahirlah merek sendiri: Nike, dengan pendapatan 46,4 miliar dolar pada tahun hingga Mei 2026."},
        "de": {"title": "Wie begann Nike? Mit 50 $ Kredit vom Vater",
               "summary": "Phil Knight lieh sich 50 Dollar von seinem Vater und verkaufte japanische Laufschuhe aus dem Auto. Als der Deal mit Onitsuka 1972 endete, kam die eigene Marke: Nike, mit 46,4 Milliarden Dollar Umsatz im Jahr bis Mai 2026."},
        "fr": {"title": "Comment Nike a commencé : 50 $ prêtés par son père",
               "summary": "Phil Knight a emprunté 50 dollars à son père et vendait des chaussures japonaises depuis sa voiture. Quand l'accord avec Onitsuka a pris fin en 1972, sa propre marque est née : Nike, 46,4 milliards de dollars de chiffre d'affaires sur l'année à mai 2026."},
    },
    "thumbnail": {"big": f"${LOAN}", "line": "Dad's loan to Nike", "color": "gold",
                  "photo": {"file": "assets/photos/nike_store_canada.jpg", "focus": [0.35, 0.4]}},
    "scenes": [
        # hook: the gap on frame 0 + open loop ("how?")
        {"say": "A fifty dollar loan from Dad. Now: forty-six billion a year. How?",
         "visual": {"type": "compare", "title": "Phil Knight → Nike",
                    "left": {"label": "Loan from Dad", "value": LOAN, "color": "slate"},
                    "right": {"label": "Nike, 2026", "value": REVENUE_FY26, "color": "green"}}},
        {"say": "Phil Knight's memoir says he sold Japanese running shoes from his car.",
         "visual": {"type": "photo", "file": "assets/photos/plymouth_valiant_1962.jpg", "focus": [0.5, 0.55],
                    "title": "Same model: Plymouth Valiant",
                    "label": "Shoes from the car, at track meets"}},
        {"say": "First year sales: about eight thousand dollars.",
         "visual": {"type": "stat", "value": f"${FIRST_YEAR_SALES:,}", "label": "first-year sales (Shoe Dog)",
                    "sub": "not exactly a rocket ship", "color": "gold"}},
        {"say": "So he kept a day job as an accountant for years.",
         "visual": {"type": "equation", "title": "The safety net",
                    "lines": [{"text": "Accountant", "color": "text", "size": 110},
                              {"text": "by day", "color": "muted", "size": 80},
                              {"text": "Shoes on the side", "color": "gold", "size": 90}]}},
        # mid-video re-hook: opens a second loop (whose brand was it?)
        {"say": "But here's the catch: he didn't own the brand. Onitsuka did.",
         "visual": {"type": "photo", "file": "assets/photos/onitsuka_tiger_shoe.jpg", "focus": [0.5, 0.6],
                    "title": "The catch", "label": "Tiger shoes: Onitsuka's brand, not his"}},
        {"say": "In nineteen seventy-two, that deal ended. His own brand took over: Nykee.",
         "visual": {"type": "pair", "title": str(SPLIT_YEAR),
                    "left": {"label": "Onitsuka", "sub": "deal ended", "color": "red"},
                    "right": {"label": "Nike", "sub": "his own brand", "color": "green"}}},
        {"say": "Last fiscal year, Nykee brought in forty-six point four billion dollars.",
         "visual": {"type": "photo", "file": "assets/photos/nike_store_canada.jpg", "focus": [0.35, 0.4],
                    "value": f"${REVENUE_FY26 / 1e9:.1f}B", "label": "Nike revenue, year to May 2026", "color": "green"}},
        {"say": "The lesson: keep your paycheck while you prove the idea.",
         "visual": {"type": "equation", "title": "The lesson",
                    "lines": [{"text": "Keep the paycheck", "color": "text", "size": 96},
                              {"text": "while you", "color": "muted", "size": 70},
                              {"text": "prove the idea", "color": "gold", "size": 100}]}},
        {"say": "And own your brand, so no supplier can take it away.",
         "visual": {"type": "pair", "title": "Lesson two",
                    "left": {"label": "Supplier", "sub": "can walk away", "color": "slate"},
                    "right": {"label": "Your brand", "sub": "stays yours", "color": "gold"}}},
        # loop line: runs back into "A fifty dollar loan from Dad..."
        {"say": "Every giant starts small. This one started with...",
         "visual": {"type": "cta", "lines": [f"${LOAN} and a car.", "Then a brand."],
                    "sub": "Follow for daily money lessons"}},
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
assert 2 <= sum(s["visual"]["type"] == "photo" for s in spec["scenes"]) <= 3
print(f"{len(words)} scenes, {sum(words)} words (~{sum(words) / 2.9:.0f} s)")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "062_phil_knight.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
