"""Video 061 (global): why stores push extended warranties, and what to do instead. Pillar: Money Traps."""
import json, os

# ---------------------------------------------------------------- sourced facts
# Abito, J.M. & Salant, Y. (2019), "The Effect of Product Misperception on Economic Outcomes: Evidence from the
# Extended Warranty Market", Review of Economic Studies 86(6): 2285-2318 (doi 10.1093/restud/rdy045); figures as
# summarised by Kellogg Insight ("No, Extended Warranties Are Usually Not Worth It", R. Kwok, Oct 3, 2019):
# ~45,000 transactions at a major U.S. electronics retailer, 1998-2004; across electronics an extended warranty cost
# 24% of the product's price; TVs failed 5-8% of the time in the warranty period (Consumer Reports data); when the
# actual failure rate was 5%, buyers behaved as if it was 13%; the authors estimate TV warranty profit margins as high
# as 62% to 73%.
MARGIN_LOW, MARGIN_HIGH = 62, 73
WARRANTY_PRICE_SHARE = 24
FAIL_LOW, FAIL_HIGH = 5, 8
REAL_RISK, FELT_RISK = 5, 13
STUDY_SALES = 45_000
# Consumer Reports, "3 questions to ask yourself before opting for an extended warranty" (Nov 27, 2026, syndicated on
# News4JAX): "on average, extended warranties cost $126 for large appliances and $21 for small appliances"; "Some card
# issuers offer warranties on big ticket purchases."
CR_LARGE, CR_SMALL = 126, 21
# FTC consumer advice, "Warranties" (consumer.ftc.gov): extended warranties and service contracts "cost extra" and
# "your warranty may cover the same repairs for the same time."

# ---------------------------------------------------------------- checks behind spoken / shown claims
assert MARGIN_HIGH == 73 and MARGIN_LOW < MARGIN_HIGH                    # "up to seventy three percent"
assert round(WARRANTY_PRICE_SHARE / 100 * 4) == 1                        # 24% ~ "about a quarter"
assert REAL_RISK == FAIL_LOW and FELT_RISK == 13                         # "five percent ... acted like thirteen"
assert round(FELT_RISK / REAL_RISK, 1) == 2.6                            # description: "more than twice"
assert CR_LARGE == 126 and CR_SMALL == 21                                # "one hundred twenty six dollars"
print(f"margin up to {MARGIN_HIGH}%, price share {WARRANTY_PRICE_SHARE}%, risk {REAL_RISK}% felt as {FELT_RISK}%")

spec = {
    "id": "061_extended_warranty", "hook": "Why do stores push warranties?",
    "currency": "usd", "voice": "af_heart", "speed": 1.05,
    "badge": "MONEY TRAP",
    "disclaimer": "Sources: Abito & Salant (2019), Consumer Reports, FTC · see description",
    "title": "Are Extended Warranties Worth It? Why Stores Push Them",
    "description": (
        "Are extended warranties worth it? Usually not, and stores push them because they are so profitable. One "
        "study of a big U.S. electronics chain estimated profit margins on TV warranties as high as 62% to 73%: "
        "warranties added about 24% to the price, TVs broke only 5-8% of the time, and buyers acted as if a 5% "
        "risk were 13%, more than twice as high. Here's what to do instead.\n\n"
        "The study used about 45,000 sales from 1998-2004, so today's margins may differ; retailers don't publish "
        "them. Consumer Reports (Nov 2026) puts the average extended warranty at $126 for large appliances and $21 "
        "for small ones. The FTC notes the manufacturer's warranty may already cover the same repairs, and some "
        "credit cards add warranty coverage; check your card's terms. Exceptions exist: Consumer Reports suggests one for "
        "smartphones, which go everywhere and break easily.\n\n"
        "Sources: J.M. Abito and Y. Salant, The Effect of Product Misperception on Economic Outcomes: Evidence from "
        "the Extended Warranty Market, Review of Economic Studies 86(6), 2019 (summary: Kellogg Insight, Oct 3, "
        "2019); Consumer Reports, 3 questions to ask before opting for an extended warranty (Nov 27, 2026); FTC "
        "consumer advice, Warranties.\n\n"
        "For education only. Not financial advice.\n\n"
        "#extendedwarranty #moneytips #personalfinance #shopping #savemoney"
    ),
    "tags": ["are extended warranties worth it", "extended warranty", "should i buy extended warranty",
             "protection plan worth it", "best buy protection plan", "money traps", "personal finance",
             "save money", "consumer tips"],
    "localizations": {
        "es": {"title": "¿Vale la pena la garantía extendida? Por qué la venden",
               "summary": "Un estudio estimó márgenes de hasta el 73% en garantías extendidas de televisores. Los clientes creían que el riesgo de avería era de 13% cuando era de 5%. Qué hacer en su lugar."},
        "pt": {"title": "Garantia estendida vale a pena? Por que as lojas empurram",
               "summary": "Um estudo estimou margens de até 73% em garantias estendidas de TVs. Os clientes agiam como se o risco de defeito fosse 13%, quando era 5%. O que fazer em vez disso."},
        "hi": {"title": "क्या एक्सटेंडेड वारंटी लेना सही है? दुकानें क्यों बेचती हैं",
               "summary": "एक स्टडी के मुताबिक़ TV की एक्सटेंडेड वारंटी पर मुनाफ़ा 73% तक था। ख़रीदार 5% ख़राबी के जोखिम को 13% मानकर चलते थे। इसकी जगह क्या करें, जानिए।"},
        "id": {"title": "Apakah Garansi Tambahan Layak? Kenapa Toko Menawarkannya",
               "summary": "Sebuah studi memperkirakan margin garansi tambahan TV hingga 73%. Pembeli menganggap risiko rusak 13% padahal hanya 5%. Ini yang sebaiknya dilakukan."},
        "de": {"title": "Lohnt sich eine Garantieverlängerung? Warum Händler drängen",
               "summary": "Eine Studie schätzt die Gewinnmarge bei TV-Garantieverlängerungen auf bis zu 73 %. Käufer handelten, als läge das Ausfallrisiko bei 13 % statt 5 %. Was du stattdessen tun kannst."},
        "fr": {"title": "L'extension de garantie vaut-elle le coup ? Pourquoi on vous la vend",
               "summary": "Une étude estime des marges allant jusqu'à 73 % sur les extensions de garantie de téléviseurs. Les acheteurs voyaient un risque de panne de 13 % au lieu de 5 %. Que faire à la place."},
    },
    "thumbnail": {"big": f"{MARGIN_HIGH}%", "line": "Est. warranty margin", "color": "red",
                  "photo": {"file": "assets/photos/tv_remote_hand.jpg", "focus": [0.5, 0.5]}},
    "scenes": [
        # hook: payoff number on frame 0 + open loop
        {"say": "TV warranties: estimated profit up to seventy three percent. Who keeps it?",
         "visual": {"type": "photo", "file": "assets/photos/tv_remote_hand.jpg", "focus": [0.5, 0.5],
                    "value": f"{MARGIN_HIGH}%", "label": "est. profit margin, TV warranties (study)", "color": "red"}},
        {"say": "One study found warranties added about a quarter to the product's price.",
         "visual": {"type": "stat", "value": f"{WARRANTY_PRICE_SHARE}%", "label": "warranty price vs product price",
                    "sub": "big U.S. electronics chain, 1998–2004 data", "color": "gold"}},
        {"say": "A TV with a five percent chance of breaking? Buyers acted like thirteen.",
         "visual": {"type": "bars", "title": "Chance the TV breaks (%)", "format": "num",
                    "items": [{"label": "Real", "value": REAL_RISK, "color": "green"},
                              {"label": "Felt like", "value": FELT_RISK, "color": "red"}]}},
        # mid-video re-hook
        {"say": "But here's the catch: you're paying for fear, not repairs.",
         "visual": {"type": "pair", "title": "What you're buying",
                    "left": {"label": "Fear", "sub": "priced high", "color": "red"},
                    "right": {"label": "Repairs", "sub": "rarely needed", "color": "green"}}},
        {"say": "Consumer Reports: big appliance warranties average one hundred twenty six dollars.",
         "visual": {"type": "compare", "title": "Average warranty cost (CR)", "format": "usd",
                    "left": {"label": "Large appliance", "value": CR_LARGE, "color": "red"},
                    "right": {"label": "Small appliance", "value": CR_SMALL, "color": "gold"}}},
        {"say": "And the maker's own warranty may already cover the same repairs.",
         "visual": {"type": "photo", "file": "assets/photos/appliance_store_night.jpg", "focus": [0.5, 0.5],
                    "label": "FTC: check the warranty you already have"}},
        {"say": "The lesson: usually skip it, and put that money in a repair fund.",
         "visual": {"type": "equation", "title": "The lesson",
                    "lines": [{"text": "Skip the warranty.", "color": "text", "size": 96},
                              {"text": "Fund your", "color": "gold", "size": 110},
                              {"text": "own repairs.", "color": "gold", "size": 110}]}},
        {"say": "Check your credit card too. Some issuers add warranty coverage.",
         "visual": {"type": "photo", "file": "assets/photos/credit_cards_fanned.jpg", "focus": [0.5, 0.5],
                    "label": "Some cards add warranty cover: read the terms"}},
        # loop line: runs back into "TV warranties: estimated profit up to seventy three percent..."
        {"say": "Then that profit stays in your pocket, not the store's.",
         "visual": {"type": "cta", "lines": ["Skip it.", "Self-insure."], "sub": "Follow for daily money lessons"}},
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

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "061_extended_warranty.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
