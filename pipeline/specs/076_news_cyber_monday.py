"""Video 076 (global, news): record Cyber Monday online spending, and the January bill. Pillar: Money News.
Made Sat 5 Dec 2026, airs Sun 6 Dec 22:30 IST."""
import json, os

# ---------------------------------------------------------------- sourced facts (checked 2026-12-05)
# Adobe news release, "U.S. Cyber Monday Hits Record $15.6 Billion Online..." (San Jose, Dec 1, 2026),
# https://news.adobe.com/news/2026/12/us-cyber-monday-hits-record : "Consumers spent a total of $15.6 billion online
# on Cyber Monday, up 9.5% YoY", "above Adobe's initial projection of $15.1 billion", "the biggest online shopping day
# of the year—and of all time"; Cyber Week (Thanksgiving to Cyber Monday) "$48.6 billion online (up 9.9% YoY)";
# buy now, pay later "$1.10 billion" on Cyber Monday, "up 6.0% YoY", "an all-time high". Also reported by CBS and
# ABC News (Dec 1-2, 2026).
CYBER_MONDAY, CM_GROWTH, CM_FORECAST = 15.6e9, 0.095, 15.1e9
CYBER_WEEK, CW_GROWTH = 48.6e9, 0.099
BNPL_CM = 1.10e9
# Federal Reserve G.19 Consumer Credit (Nov 6, 2026), average credit-card rate on accounts assessed interest,
# commercial banks, 2026 Q3 (preliminary): 22.36%.
CARD_APR = 0.2236

# illustration: $1,000 of holiday spending on a card, paid off in 12 equal monthly payments at that rate
BAL, MONTHS = 1000, 12
r = CARD_APR / 12
PMT = r * BAL / (1 - (1 + r) ** -MONTHS)
PAID = PMT * MONTHS
INTEREST = PAID - BAL

# ---------------------------------------------------------------- checks behind spoken / shown claims
assert round(CYBER_MONDAY / 1e9, 1) == 15.6 and round(CM_FORECAST / 1e9, 1) == 15.1   # "fifteen point six" / "point one"
assert CYBER_MONDAY > CM_FORECAST                                                       # "shoppers beat it"
assert round(CYBER_WEEK / 1e9, 1) == 48.6                                               # "forty-eight point six billion"
assert round(BNPL_CM / 1e9, 1) == 1.1                                                   # "one point one billion"
assert round(CARD_APR * 100) == 22                                                      # "twenty-two percent"
assert 1120 < PAID < 1130 and 120 < INTEREST < 130                                      # "about eleven twenty-five", "a hundred twenty-five"
print(f"payment ${PMT:.2f}/mo, paid ${PAID:.0f}, interest ${INTEREST:.0f}")

spec = {
    "id": "076_news_cyber_monday", "hook": "Who really pays for Cyber Monday?",
    "currency": "usd", "voice": "af_heart", "speed": 1.05,
    "badge": "MONEY NEWS",
    "disclaimer": "Sources: Adobe (Dec 1, 2026), Fed G.19 · example illustrative",
    "title": "Cyber Monday Hit a Record $15.6B. Now Comes the Bill",
    "description": (
        "Americans spent a record $15.6 billion online on Cyber Monday 2026, up 9.5% from last year and above "
        "Adobe's $15.1 billion forecast, the biggest online shopping day ever. Cyber Week reached $48.6 billion, and "
        "buy now, pay later hit a record $1.1 billion on Cyber Monday. Here's what holiday spending costs if the "
        "bill isn't paid in full.\n\n"
        "The $1,000 example assumes 12 equal monthly payments at 22.36% APR, the Federal Reserve's average rate on "
        "credit-card accounts charged interest (G.19, Q3 2026, preliminary); your card's rate may differ.\n\n"
        "Sources: Adobe news release, U.S. Cyber Monday Hits Record $15.6 Billion Online (Dec 1, 2026): "
        "https://news.adobe.com/news/2026/12/us-cyber-monday-hits-record ; also reported by CBS and ABC News "
        "(Dec 1-2, 2026); Federal Reserve G.19 Consumer Credit (Nov 6, 2026): "
        "https://www.federalreserve.gov/releases/g19/current/\n\n"
        "For education only. Not financial advice.\n\n"
        "#cybermonday #moneynews #creditcards #personalfinance #holidayshopping"
    ),
    "tags": ["cyber monday 2026", "cyber monday sales record", "adobe analytics", "holiday shopping 2026",
             "buy now pay later", "credit card interest", "holiday debt", "money news", "personal finance"],
    "localizations": {
        "es": {"title": "Cyber Monday: récord de $15.600 millones. Ahora llega la cuenta",
               "summary": "Los estadounidenses gastaron un récord de 15.600 millones de dólares online en Cyber Monday 2026 (Adobe). Cuánto cuesta lo comprado si la tarjeta no se paga completa."},
        "pt": {"title": "Cyber Monday bate recorde de US$ 15,6 bi. Agora vem a conta",
               "summary": "Os americanos gastaram um recorde de US$ 15,6 bilhões online na Cyber Monday 2026 (Adobe). Quanto custam as compras se o cartão não for pago integralmente."},
        "hi": {"title": "Cyber Monday पर रिकॉर्ड $15.6 अरब ख़र्च। अब आएगा बिल",
               "summary": "Adobe के मुताबिक़ Cyber Monday 2026 पर अमेरिकियों ने रिकॉर्ड 15.6 अरब डॉलर ऑनलाइन ख़र्च किए। कार्ड का पूरा बिल न चुकाने पर यह ख़रीदारी कितनी महंगी पड़ती है।"},
        "id": {"title": "Cyber Monday Cetak Rekor $15,6 Miliar. Kini Tagihannya Datang",
               "summary": "Warga AS belanja online rekor 15,6 miliar dolar saat Cyber Monday 2026 (Adobe). Berapa biaya belanja itu jika kartu kredit tidak dilunasi penuh."},
        "de": {"title": "Cyber Monday: Rekord von 15,6 Mrd. $. Jetzt kommt die Rechnung",
               "summary": "Amerikaner gaben am Cyber Monday 2026 online einen Rekord von 15,6 Milliarden Dollar aus (Adobe). Was die Einkäufe kosten, wenn die Kreditkarte nicht voll bezahlt wird."},
        "fr": {"title": "Cyber Monday : record de 15,6 Md$. Voici la facture",
               "summary": "Les Américains ont dépensé un record de 15,6 milliards de dollars en ligne lors du Cyber Monday 2026 (Adobe). Ce que coûtent ces achats si la carte n'est pas remboursée en entier."},
    },
    "thumbnail": {"big": f"${CYBER_MONDAY / 1e9:.1f}B", "line": "Spent in one day", "color": "gold",
                  "photo": {"file": "assets/photos/online_shopping_cart_phone.jpg", "focus": [0.5, 0.5]}},
    "scenes": [
        # hook: payoff number on frame 0 + open loop
        {"say": "Fifteen point six billion online in one day. Now comes the bill.",
         "visual": {"type": "photo", "file": "assets/photos/online_shopping_cart_phone.jpg", "focus": [0.5, 0.5],
                    "value": f"${CYBER_MONDAY / 1e9:.1f}B", "label": "US online spend, Cyber Monday 2026 (Adobe)",
                    "color": "gold"}},
        {"say": "Adobe forecast fifteen point one. Shoppers beat it.",
         "visual": {"type": "bars", "title": "Cyber Monday 2026, online", "format": "usd",
                    "items": [{"label": "Forecast", "value": CM_FORECAST, "color": "slate"},
                              {"label": "Actual", "value": CYBER_MONDAY, "color": "gold"}]}},
        {"say": "Across the five days from Thanksgiving: forty-eight point six billion.",
         "visual": {"type": "stat", "value": f"${CYBER_WEEK / 1e9:.1f}B", "label": "Thanksgiving to Cyber Monday",
                    "sub": f"up {CW_GROWTH:.1%} · Adobe", "color": "green"}},
        {"say": "Buy now, pay later hit a record: one point one billion.",
         "visual": {"type": "photo", "file": "assets/photos/credit_cards_fanned.jpg", "focus": [0.5, 0.5],
                    "value": f"${BNPL_CM / 1e9:.1f}B", "label": "buy now, pay later on Cyber Monday, a record",
                    "color": "red"}},
        # mid-video re-hook
        {"say": "Here's the catch: a lot of that gets paid in January.",
         "visual": {"type": "pair", "title": "The catch",
                    "left": {"label": "Bought", "sub": "November", "color": "green"},
                    "right": {"label": "Paid", "sub": "January +", "color": "red"}}},
        {"say": "Put a thousand dollars on a card at twenty-two percent.",
         "visual": {"type": "equation", "title": "Example",
                    "lines": [{"text": f"${BAL:,} on a card", "color": "text", "size": 100},
                              {"text": f"at {CARD_APR:.2%} APR", "color": "gold", "size": 100},
                              {"text": "Fed average, Q3 2026", "color": "muted", "size": 48}]}},
        {"say": "Paid off over a year, it costs about eleven twenty-five.",
         "visual": {"type": "compare", "title": "Paid over 12 months", "format": "usd",
                    "left": {"label": "Price", "value": BAL, "color": "green"},
                    "right": {"label": "You pay", "value": round(PAID), "color": "red"}}},
        {"say": "That's a hundred twenty-five dollars, just for waiting.",
         "visual": {"type": "stat", "value": f"${INTEREST:.0f}", "label": "interest on $1,000", "sub": "illustration",
                    "color": "red"}},
        {"say": "The rule: pay the full balance before interest starts.",
         "visual": {"type": "pair", "title": "The rule",
                    "left": {"label": "Full balance", "sub": "$0 interest", "color": "green"},
                    "right": {"label": "Minimum", "sub": "interest grows", "color": "red"}}},
        # loop line: runs back into "Fifteen point six billion..."
        {"say": "Then fifteen point six billion is a deal, not a debt.",
         "visual": {"type": "cta", "lines": ["A deal,", "not a debt."], "sub": "Follow for daily money lessons"}},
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
print(f"{len(words)} scenes, {sum(words)} words (~{sum(words) / 2.9:.0f} s)")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "076_news_cyber_monday.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
