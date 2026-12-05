"""Video 058 (India story for a global viewer): how 10-minute delivery works (dark stores, small baskets) and what
it costs, from Swiggy Instamart's and Blinkit's own quarterly figures. Pillar: Business Breakdowns."""
import json, os

CRORE = 1e7
# ---------------------------------------------------------------- sourced facts (quarter Jul-Sep 2026 = Q2 FY27)
# Swiggy Q2 FY27 results / shareholder letter (Oct 2026), as reported by Inc42 (Oct 22, 2026) and Kotak Neo
# (Oct 23, 2026): Instamart 1,240 dark stores in 133 cities (+69 in the quarter); 130.3 million orders; net average
# order value Rs 506; GOV Rs 9,230 crore; NOV Rs 6,594 crore; contribution margin -1% of GOV; adjusted EBITDA loss
# Rs 895 crore (-9.7% of GOV).
IM_STORES, IM_CITIES = 1240, 133
IM_ORDERS = 130.3e6
IM_AOV = 506
IM_GOV = 9230 * CRORE
IM_NOV = 6594 * CRORE
IM_ADJ_EBITDA = -895 * CRORE
# Eternal (Zomato's parent) Q2 FY27 results / shareholder letter (Oct 21, 2026), as reported by Kotak Neo and Open
# magazine (Oct 21, 2026): Blinkit 2,751 stores (+308 in the quarter); NOV Rs 20,940 crore (+79.3% YoY); adjusted
# EBITDA Rs 184 crore (profit), "0.9% of net order value".
BL_STORES = 2751
BL_NOV = 20940 * CRORE
BL_ADJ_EBITDA = 184 * CRORE

# ---------------------------------------------------------------- checks behind spoken / shown claims
loss_per_order = -IM_ADJ_EBITDA / IM_ORDERS                 # our calculation, not a company figure
assert round(loss_per_order) == 69                          # "about sixty-nine rupees per order"
assert abs(IM_NOV / IM_ORDERS - IM_AOV) < 1                 # AOV x orders = NOV (figures agree)
assert round(IM_AOV, -2) == 500                             # "about five hundred rupees"
assert round(-IM_ADJ_EBITDA / IM_GOV * 100, 1) == 9.7       # matches Swiggy's -9.7% of GOV
assert BL_STORES == 2751 and IM_STORES == 1240              # bars
assert BL_STORES / IM_STORES > 2                            # "with twice the stores"
bl_margin = BL_ADJ_EBITDA / BL_NOV
assert round(bl_margin * 100, 1) == 0.9 and bl_margin * 100 < 1   # "under one rupee per hundred rupees sold"
assert round(loss_per_order / IM_AOV * 100) == 14           # loss = ~14% of an average basket (description)
print(f"Instamart loss/order Rs {loss_per_order:.1f} on AOV Rs {IM_AOV}; Blinkit margin {bl_margin:.2%}")

spec = {
    "id": "058_quick_commerce", "hook": "Does 10-minute delivery make money?",
    "currency": "inr", "voice": "af_heart", "speed": 1.05,
    "badge": "INDIA STORY",
    "disclaimer": "Figures: Swiggy, Eternal results, Jul–Sep 2026 · per-order loss = our calc",
    "title": "How Does 10-Minute Delivery Make Money? (India)",
    "description": (
        "How does 10-minute grocery delivery work in India, and does it make money? Apps like Blinkit and Swiggy "
        "Instamart run 'dark stores', small warehouses close to customers, so a rider can bring a small basket in "
        "minutes. In July-September 2026, Instamart's average order was about ₹506 and its adjusted loss was ₹895 "
        "crore, roughly ₹69 per order, while Blinkit made an adjusted profit of 0.9% of order value.\n\n"
        "Figures: Instamart 1,240 dark stores in 133 cities, 130.3 million orders, adjusted EBITDA loss ₹895 crore "
        "(-9.7% of gross order value); Blinkit 2,751 stores, net order value ₹20,940 crore, adjusted EBITDA ₹184 "
        "crore. The ~₹69 loss per order is our calculation (adjusted EBITDA loss ÷ orders), not a company figure. "
        "Adjusted EBITDA leaves out some costs such as depreciation and share-based pay.\n\n"
        "Sources: Swiggy Q2 FY27 results (Oct 2026), as reported by Inc42 (Oct 22, 2026) and Kotak Neo (Oct 23, "
        "2026); Eternal Q2 FY27 results (Oct 21, 2026), as reported by Kotak Neo and Open magazine (Oct 21, 2026). "
        "1 crore = 10 million. Not financial advice.\n\n"
        "#quickcommerce #blinkit #swiggy #india #business"
    ),
    "tags": ["quick commerce", "10 minute delivery", "how blinkit makes money", "swiggy instamart",
             "dark stores", "blinkit", "quick commerce india", "business breakdown", "india story"],
    "localizations": {
        "es": {"title": "¿Cómo gana dinero la entrega en 10 minutos? (India)",
               "summary": "Blinkit y Swiggy Instamart usan 'dark stores', pequeños almacenes cerca de ti. En julio-septiembre de 2026, Instamart perdió unas ₹69 por pedido (cálculo propio) y Blinkit ganó el 0,9% del valor de los pedidos."},
        "pt": {"title": "Como a entrega em 10 minutos ganha dinheiro? (Índia)",
               "summary": "Blinkit e Swiggy Instamart usam 'dark stores', pequenos armazéns perto de você. Em julho-setembro de 2026, a Instamart perdeu cerca de ₹69 por pedido (cálculo nosso) e a Blinkit lucrou 0,9% do valor dos pedidos."},
        "hi": {"title": "10 मिनट डिलीवरी से कमाई कैसे होती है?",
               "summary": "Blinkit और Swiggy Instamart 'डार्क स्टोर' चलाते हैं, यानी आपके पास छोटे गोदाम। जुलाई-सितंबर 2026 में Instamart को हर ऑर्डर पर लगभग ₹69 का नुकसान हुआ (हमारी गणना), जबकि Blinkit ने ऑर्डर वैल्यू का 0.9% मुनाफ़ा कमाया।"},
        "id": {"title": "Bagaimana Pengiriman 10 Menit Menghasilkan Uang? (India)",
               "summary": "Blinkit dan Swiggy Instamart memakai 'dark store', gudang kecil dekat pelanggan. Juli-September 2026, Instamart rugi sekitar ₹69 per pesanan (hitungan kami), sementara Blinkit untung 0,9% dari nilai pesanan."},
        "de": {"title": "Wie verdient 10-Minuten-Lieferung Geld? (Indien)",
               "summary": "Blinkit und Swiggy Instamart nutzen 'Dark Stores', kleine Lager nahe der Kunden. Im Juli-September 2026 verlor Instamart rund ₹69 pro Bestellung (eigene Rechnung), Blinkit verdiente 0,9 % des Bestellwerts."},
        "fr": {"title": "Comment la livraison en 10 minutes gagne-t-elle de l'argent ?",
               "summary": "Blinkit et Swiggy Instamart utilisent des 'dark stores', de petits entrepôts proches des clients. En juillet-septembre 2026, Instamart a perdu environ ₹69 par commande (notre calcul) et Blinkit a gagné 0,9 % de la valeur des commandes."},
    },
    "thumbnail": {"big": f"-₹{loss_per_order:.0f}", "line": "Lost per order", "color": "red",
                  "photo": {"file": "assets/photos/grocery_shelves_produce_crates.jpg", "focus": [0.5, 0.5]}},
    "scenes": [
        # hook: surprising number on frame 0 + open loop ("so why keep going?")
        {"say": "Swiggy's ten-minute delivery lost about sixty-nine rupees per order. Why keep going?",
         "visual": {"type": "photo", "file": "assets/photos/grocery_shelves_produce_crates.jpg", "focus": [0.5, 0.5],
                    "value": f"-₹{loss_per_order:.0f}", "label": "Instamart, per order, Jul–Sep 2026", "color": "red"}},
        {"say": "It runs on dark stores: small warehouses minutes from your door.",
         "visual": {"type": "pair", "title": "How 10 minutes works",
                    "left": {"label": "Dark store", "sub": "near your home", "color": "green"},
                    "right": {"label": "Rider", "sub": "short trip", "color": "gold"}}},
        {"say": "Blinkit runs two thousand seven hundred fifty-one. Swiggy Instamart, twelve hundred forty.",
         "visual": {"type": "bars", "title": "Dark stores, Sept 2026", "format": "num",
                    "items": [{"label": "Blinkit", "value": BL_STORES, "color": "gold"},
                              {"label": "Instamart", "value": IM_STORES, "color": "green"}]}},
        {"say": "The average Instamart order? About five hundred rupees. Small baskets, many trips.",
         "visual": {"type": "stat", "value": f"₹{IM_AOV}", "label": "average Instamart order",
                    "sub": "Jul–Sep 2026 · Swiggy results", "color": "gold"}},
        {"say": "Each order must cover rent, packing and a rider.",
         "visual": {"type": "equation", "title": "Every order pays for",
                    "lines": [{"text": "Rent + packing", "color": "text", "size": 100},
                              {"text": "+ a rider", "color": "text", "size": 100},
                              {"text": f"from ₹{IM_AOV}", "color": "gold", "size": 120}]}},
        # mid-video re-hook
        {"say": "The catch: in three months, Instamart's adjusted loss was eight hundred ninety-five crore.",
         "visual": {"type": "photo", "file": "assets/photos/online_shopping_phone_cart.jpg", "focus": [0.5, 0.5],
                    "value": "-₹895 Cr", "label": "Instamart adjusted loss, Jul–Sep 2026", "color": "red"}},
        {"say": "Blinkit, with twice the stores, earns a thin profit: under a rupee per hundred.",
         "visual": {"type": "stat", "value": f"{bl_margin * 100:.1f}%", "label": "Blinkit's adjusted profit margin",
                    "sub": "of order value · Jul–Sep 2026 · Eternal results", "color": "green"}},
        {"say": "So speed is expensive. The bet: more stores, more orders, costs spread thinner.",
         "visual": {"type": "equation", "title": "The bet",
                    "lines": [{"text": "More orders per store", "color": "text", "size": 84},
                              {"text": "= cheaper each order", "color": "gold", "size": 84}]}},
        # loop line: runs back into "Swiggy's ten-minute delivery lost about sixty-nine rupees per order..."
        {"say": "Until then, someone pays for those ten minutes.",
         "visual": {"type": "cta", "lines": ["Fast isn't", "free."], "sub": "Follow for daily money lessons"}},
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

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "058_quick_commerce.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
