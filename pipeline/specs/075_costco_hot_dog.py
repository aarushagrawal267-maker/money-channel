"""Video 075 (global): why the Costco hot dog combo is still $1.50. Pillar: Case Studies (business breakdown).
(Different angle from L001_costco, which aired 23-28 Nov: this one is about the price promise + membership math.)"""
import json, os

# ---------------------------------------------------------------- sourced facts
# Price: $1.50 hot dog + soda since 1985 (Costco; NPR, June 3, 2024; Spokesman-Review, Mar 19, 2026: began with a cart
# outside Costco's Portland, Oregon, warehouse in 1985). CFO Gary Millerchip, Q3 FY2024 earnings call (May 30, 2024):
# "the $1.50 hot dog price is safe." CEO Ron Vachris (Spokesman-Review, Mar 19, 2026): "The hot dog price will not
# change as long as I'm around." Still $1.50 in 2026 (Axios, May 2, 2026: water option added, price unchanged).
PRICE, SINCE = 1.50, 1985
# Quote: former CEO W. Craig Jelinek's recollection at a 2018 Seattle-area business luncheon (first reported by
# 425 Business; repeated by Business Insider 2020, Spokesman-Review 2026): he told co-founder Jim Sinegal "we can't sell
# this hot dog for a buck fifty. We are losing our rear ends", and Sinegal replied "If you raise the effing hot dog,
# I will kill you. Figure it out." Presented as reported (one person's recollection). Jelinek also said: "We keep it
# at $1.50 and make enough money to get a fair return." -> we do NOT claim it currently loses money.
# CPI-U annual averages (BLS, via Minneapolis Fed CPI table, 1982-84=100): 1985 107.6; 1990 130.7; 2000 172.2;
# 2010 218.1; 2025 321.9.
CPI = {1985: 107.6, 1990: 130.7, 2000: 172.2, 2010: 218.1, 2025: 321.9}
# Costco Form 10-K for fiscal 2026 (52 weeks ended Aug 30, 2026; filed Oct 7, 2026): membership fees $5,907M;
# operating income $11,685M; paid members 84,100 thousand; renewal rate 92.3% U.S./Canada, 89.8% worldwide.
FEES, OP_INC, PAID_MEMBERS = 5_907e6, 11_685e6, 84.1e6

# ---------------------------------------------------------------- checks behind spoken / shown claims
real = {y: PRICE * c / CPI[SINCE] for y, c in CPI.items()}
assert abs(real[1985] - 1.50) < 1e-9
assert 4.45 < real[2025] < 4.55                     # "about four fifty in twenty twenty-five"
assert round(FEES / 1e9, 1) == 5.9                  # "five point nine billion"
assert 0.49 < FEES / OP_INC < 0.52                  # "about half of Costco's operating profit"
assert round(OP_INC / 1e9, 1) == 11.7
assert round(PAID_MEMBERS / 1e6) == 84             # "eighty four million paid members"
print(f"$1.50 in 1985 = ${real[2025]:.2f} in 2025; fees/op income {FEES / OP_INC:.1%}")

spec = {
    "id": "075_costco_hot_dog", "hook": "Why is this hot dog still $1.50?",
    "currency": "usd", "voice": "af_heart", "speed": 1.05,
    "badge": "BUSINESS BREAKDOWN",
    "disclaimer": "Sources: Costco FY2026 10-K, BLS CPI, news reports · see description",
    "title": "Why Is the Costco Hot Dog Still $1.50? The Real Reason",
    "description": (
        "Why is the Costco hot dog and soda combo still $1.50? The price hasn't changed since 1985; adjusted for "
        "inflation it would be about $4.50 in 2025 money. The answer is Costco's membership model: membership fees "
        "brought in $5.9 billion in fiscal 2026, equal to about half of Costco's $11.7 billion operating profit, from 84.1 "
        "million paid members. CEO Ron Vachris said in 2026: \"The hot dog price will not change as long as I'm "
        "around.\"\n\n"
        "The Jim Sinegal quote is former CEO Craig Jelinek's recollection, from a 2018 talk reported by 425 Business "
        "and others. Costco does not report food court or hot dog profits, and Jelinek has said the price still "
        "earns \"a fair return\", so this video does not claim the hot dog loses money. Inflation adjustment uses "
        "CPI-U annual averages (1985: 107.6; 2025: 321.9).\n\n"
        "Sources: Costco Form 10-K for fiscal 2026 (filed Oct 7, 2026); BLS CPI-U (Minneapolis Fed table); NPR "
        "(June 3, 2024); USA Today via The Spokesman-Review (Mar 19, 2026); Axios (May 2, 2026).\n\n"
        "For education only. Not investment advice.\n\n"
        "#costco #hotdog #business #inflation #howcompaniesmakemoney"
    ),
    "tags": ["costco hot dog", "costco hot dog price", "why is costco hot dog 1.50", "costco 1.50 hot dog",
             "costco business model", "costco membership", "loss leader", "business breakdown", "inflation"],
    "localizations": {
        "es": {"title": "¿Por qué el hot dog de Costco sigue a $1,50?",
               "summary": "El combo de hot dog y refresco de Costco cuesta 1,50 dólares desde 1985. Con la inflación costaría unos 4,50. La clave: 5.900 millones en cuotas de socios."},
        "pt": {"title": "Por que o cachorro-quente da Costco ainda custa US$ 1,50?",
               "summary": "O combo de cachorro-quente e refrigerante da Costco custa US$ 1,50 desde 1985. Com a inflação, custaria cerca de US$ 4,50. O segredo: US$ 5,9 bilhões em anuidades."},
        "hi": {"title": "Costco का हॉट डॉग आज भी $1.50 का क्यों है?",
               "summary": "Costco का हॉट डॉग और सोडा कॉम्बो 1985 से 1.50 डॉलर का है। महंगाई के हिसाब से यह करीब 4.50 डॉलर होता। असली वजह: 5.9 अरब डॉलर की मेंबरशिप फ़ीस।"},
        "id": {"title": "Kenapa Hot Dog Costco Masih $1,50?",
               "summary": "Paket hot dog dan soda Costco seharga 1,50 dolar sejak 1985. Jika disesuaikan inflasi, harganya sekitar 4,50 dolar. Kuncinya: 5,9 miliar dolar dari biaya keanggotaan."},
        "de": {"title": "Warum kostet der Costco-Hotdog immer noch 1,50 $?",
               "summary": "Das Hotdog-und-Getränk-Menü bei Costco kostet seit 1985 1,50 Dollar. Inflationsbereinigt wären es etwa 4,50. Der Grund: 5,9 Milliarden Dollar Mitgliedsbeiträge."},
        "fr": {"title": "Pourquoi le hot-dog Costco coûte encore 1,50 $ ?",
               "summary": "Le menu hot-dog et soda de Costco coûte 1,50 dollar depuis 1985. Avec l'inflation, il coûterait environ 4,50. La clé : 5,9 milliards de dollars de cotisations."},
    },
    "thumbnail": {"big": "$1.50", "line": "Since 1985", "color": "gold",
                  "photo": {"file": "assets/photos/costco_food_court_hot_dog_sign.jpg", "focus": [0.75, 0.5]}},
    "scenes": [
        # hook: payoff number on frame 0 + open loop
        {"say": "Costco's hot dog combo costs a dollar fifty. Since nineteen eighty-five. Why?",
         "visual": {"type": "photo", "file": "assets/photos/costco_food_court_hot_dog_sign.jpg", "focus": [0.7, 0.5],
                    "value": f"${PRICE:.2f}", "label": f"hot dog + soda, since {SINCE}", "color": "gold"}},
        {"say": "Adjusted for inflation, that's about four fifty in twenty twenty-five.",
         "visual": {"type": "line", "title": "$1.50 hot dog vs inflation", "format": "usd",
                    "x": list(CPI), "x_label": "CPI-U, BLS",
                    "series": [{"label": f"Inflation: ${real[2025]:.2f}", "values": [round(v, 2) for v in real.values()],
                                "color": "red"},
                               {"label": "Costco: $1.50", "values": [PRICE] * len(CPI), "color": "gold"}]}},
        {"say": "Ex-CEO Craig Jelinek recalls asking co-founder Jim Sinegal to raise it.",
         "visual": {"type": "photo", "file": "assets/photos/costco_food_court_menu.jpg", "focus": [0.5, 0.25],
                    "label": "As Craig Jelinek tells it (2018)"}},
        {"say": "His reported answer: raise it, and I'll kill you. Figure it out.",
         "visual": {"type": "equation", "title": "Jim Sinegal, as recalled by Jelinek",
                    "lines": [{"text": "“If you raise the", "color": "text", "size": 80},
                              {"text": "effing hot dog,", "color": "text", "size": 80},
                              {"text": "I will kill you.”", "color": "gold", "size": 96}]}},
        # mid-video re-hook
        {"say": "But here's the catch: the hot dog isn't the real product.",
         "visual": {"type": "pair", "title": "The catch",
                    "left": {"label": "Hot dog", "sub": "gets you in", "color": "gold"},
                    "right": {"label": "Membership", "sub": "pays the bills", "color": "green"}}},
        {"say": "Membership fees brought in five point nine billion dollars last year.",
         "visual": {"type": "stat", "value": f"${FEES / 1e9:.1f}B", "label": "membership fees",
                    "sub": "fiscal 2026 (10-K)", "color": "green"}},
        {"say": "That equals about half of Costco's operating profit, from eighty four million paid members.",
         "visual": {"type": "bars", "title": "Costco, fiscal 2026", "format": "usd",
                    "items": [{"label": "Op. profit", "value": OP_INC, "color": "slate"},
                              {"label": "Fees", "value": FEES, "color": "green"}]}},
        {"say": "The lesson: when something's cheap on purpose, ask what it's really selling.",
         "visual": {"type": "equation", "title": "The lesson",
                    "lines": [{"text": "Cheap on purpose?", "color": "text", "size": 100},
                              {"text": "Ask what it's", "color": "gold", "size": 90},
                              {"text": "really selling.", "color": "gold", "size": 90}]}},
        # loop line: runs back into "Costco's hot dog combo costs a dollar fifty..."
        {"say": "Here, it's the membership. The hot dog just brings you in.",
         "visual": {"type": "cta", "lines": ["$1.50 hot dog.", "$5.9B in fees."], "sub": "Follow for daily money lessons"}},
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

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "075_costco_hot_dog.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
