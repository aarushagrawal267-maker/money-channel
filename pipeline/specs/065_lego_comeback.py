"""Video 065 (global/US): LEGO's 2003-2004 crisis and how focusing on the brick brought it back. Pillar: Case Studies."""
import json, os

# ---------------------------------------------------------------- sourced facts
# LEGO Group Annual Report 2004 (published 2005; copy filed with the UN Global Compact), financial highlights (mDKK):
# revenue 2002 10,116 -> 2003 7,196 -> 2004 6,704 (toy business); net loss 2003 (935), 2004 (1,931).
# Text: "In 2004 the LEGO Group had to take radical new steps to tackle its most serious financial crisis to date";
# "efforts are again being concentrated on the Group's classic, core products - LEGO bricks"; "decided to sell off
# the LEGOLAND Parks"; "computer games and film production have been contracted out"; electronic games
# "transferred to licensed partners"; workforce reduced by approximately 1,000.
REV_2002, REV_2004 = 10_116e6, 6_704e6          # DKK
NET_LOSS_2003, NET_LOSS_2004 = 935e6, 1_931e6   # DKK
# Federal Reserve G.5A, annual average exchange rates: DKK per USD 2004 = 5.9891 (release Jan 3, 2005);
# 2025 = 6.6137 (release Jan 5, 2026).
DKK_PER_USD_2004, DKK_PER_USD_2025 = 5.9891, 6.6137
# Knowledge@Wharton (July 18, 2012, "Innovation Almost Bankrupted LEGO"): by 2003 LEGO was "virtually out of cash";
# it sold a 70% stake in the LEGOLAND parks to Blackstone for $460 million. NBC News/AP (Feb 15, 2006): LEGO
# returned to profit in 2005 (net profit DKK 505 million) under CEO Joergen Vig Knudstorp; parks sold to Blackstone.
PROFIT_BACK_YEAR = 2005
PARKS_STAKE = 0.70
# LEGO Group 2025 annual results (Mar 10, 2026): revenue DKK 83.5 billion (83,530 m), net profit DKK 16.7 billion
# (16,710 m), "record results".
REV_2025, NET_PROFIT_2025 = 83_530e6, 16_710e6   # DKK

# ---------------------------------------------------------------- checks behind spoken / shown claims
loss_2004_usd = NET_LOSS_2004 / DKK_PER_USD_2004
assert 320e6 < loss_2004_usd < 325e6, loss_2004_usd       # "over three hundred twenty million dollars"
drop = 1 - REV_2004 / REV_2002
assert 0.32 < drop < 0.35, drop                            # "fell by a third in two years" (2002 -> 2004)
assert NET_LOSS_2004 > NET_LOSS_2003 > 0                   # losses in both 2003 and 2004
assert PARKS_STAKE > 0.5                                   # "sold control of its LEGOLAND parks"
profit_2025_usd = NET_PROFIT_2025 / DKK_PER_USD_2025
assert 2.5e9 <= profit_2025_usd < 2.55e9, profit_2025_usd  # "about two and a half billion dollars"
print(f"2004 loss ${loss_2004_usd/1e6:.0f}M; revenue -{drop:.1%} 2002->2004; 2025 profit ${profit_2025_usd/1e9:.2f}B "
      f"(revenue ${REV_2025/DKK_PER_USD_2025/1e9:.1f}B)")

spec = {
    "id": "065_lego_comeback", "hook": "How did LEGO almost go broke?",
    "currency": "usd", "voice": "af_heart", "speed": 1.05,
    "badge": "CASE STUDY",
    "disclaimer": "Sources: LEGO annual reports, Wharton, Fed FX · see description",
    "title": "Why LEGO Almost Went Bankrupt (and How It Came Back)",
    "description": (
        "Why did LEGO almost go bankrupt? In 2004 LEGO lost DKK 1.93 billion (over $320 million), after sales fell "
        "by a third in two years; its own annual report called it the most serious financial crisis in its history, "
        "and Wharton reports it was virtually out of cash. It had spread into theme parks, video games and films. "
        "The fix was doing less: LEGO sold control of the LEGOLAND parks, handed games to licensed partners, cut "
        "costs and went back to the classic brick. It was back in profit in 2005, and in 2025 it made a record "
        "DKK 16.7 billion net profit (about $2.5 billion). The lesson: in trouble, cut back to what customers love "
        "most.\n\n"
        "Sources: LEGO Group Annual Report 2004 (revenue DKK 10.1bn in 2002, 6.7bn in 2004; net loss DKK 1,931m); "
        "Knowledge@Wharton (July 18, 2012); NBC News/AP (Feb 15, 2006); LEGO Group 2025 annual results (Mar 10, "
        "2026). Dollar figures converted at Federal Reserve G.5A annual average rates (5.9891 DKK/USD for 2004, "
        "6.6137 for 2025). Educational content, not investment advice.\n\n"
        "#lego #business #casestudy #turnaround #toys"
    ),
    "tags": ["lego", "why lego almost went bankrupt", "lego comeback", "lego turnaround", "lego history",
             "business case study", "business lessons", "focus", "knudstorp"],
    "localizations": {
        "es": {"title": "Por qué LEGO casi quiebra (y cómo volvió)",
               "summary": "En 2004 LEGO perdió más de 320 millones de dólares y sus ventas cayeron un tercio en dos años. La solución fue hacer menos: vender los parques, licenciar los videojuegos y volver al ladrillo. La lección: en crisis, céntrate en lo que más quieren tus clientes."},
        "pt": {"title": "Por que a LEGO quase faliu (e como voltou)",
               "summary": "Em 2004 a LEGO perdeu mais de 320 milhões de dólares e as vendas caíram um terço em dois anos. A solução foi fazer menos: vender os parques, licenciar os games e voltar ao tijolinho. A lição: na crise, foque no que os clientes mais amam."},
        "hi": {"title": "LEGO लगभग दिवालिया क्यों हुई (और कैसे लौटी)",
               "summary": "2004 में LEGO को 32 करोड़ डॉलर से ज़्यादा का घाटा हुआ और दो साल में बिक्री एक-तिहाई गिर गई। इलाज था कम करना: पार्क बेचे, गेम्स लाइसेंस पर दिए और फिर से ईंट पर ध्यान दिया। सीख: मुश्किल में वही रखें जो ग्राहक सबसे ज़्यादा पसंद करते हैं।"},
        "id": {"title": "Mengapa LEGO Hampir Bangkrut (dan Cara Bangkit)",
               "summary": "Pada 2004 LEGO rugi lebih dari 320 juta dolar dan penjualannya turun sepertiga dalam dua tahun. Solusinya: mengerjakan lebih sedikit, menjual taman hiburan, melisensikan gim, dan kembali ke balok klasik. Pelajarannya: saat sulit, fokus pada yang paling disukai pelanggan."},
        "de": {"title": "Warum LEGO fast pleiteging (und das Comeback)",
               "summary": "2004 verlor LEGO über 320 Millionen Dollar, der Umsatz war in zwei Jahren um ein Drittel gefallen. Die Lösung war weniger: Parks verkaufen, Spiele lizenzieren, zurück zum Stein. Die Lehre: In der Krise auf das konzentrieren, was Kunden am meisten lieben."},
        "fr": {"title": "Pourquoi LEGO a failli faire faillite (et son retour)",
               "summary": "En 2004, LEGO a perdu plus de 320 millions de dollars et ses ventes avaient chuté d'un tiers en deux ans. Le remède : faire moins, vendre les parcs, confier les jeux vidéo sous licence et revenir à la brique. La leçon : en crise, se concentrer sur ce que les clients préfèrent."},
    },
    "thumbnail": {"big": f"-${loss_2004_usd / 1e6:.0f}M", "line": "Then LEGO came back", "color": "red",
                  "photo": {"file": "assets/photos/lego_classic_bricks.jpg", "focus": [0.5, 0.5]}},
    "scenes": [
        # hook: payoff number on frame 0 + open loop ("why?")
        {"say": "LEGO lost over three hundred twenty million dollars in a year. Why?",
         "visual": {"type": "stat", "value": f"${loss_2004_usd / 1e6:.0f}M", "label": "LEGO's net loss in 2004",
                    "sub": "DKK 1.93 billion", "color": "red"}},
        {"say": "Sales had fallen by a third in just two years.",
         "visual": {"type": "bars", "title": "LEGO revenue (DKK million)", "format": "num",
                    "items": [{"label": "2002", "value": REV_2002 / 1e6, "color": "slate"},
                              {"label": "2004", "value": REV_2004 / 1e6, "color": "red"}]}},
        {"say": "LEGO's own report called it its most serious crisis yet.",
         "visual": {"type": "photo", "file": "assets/photos/lego_bricks_bin.jpg", "focus": [0.5, 0.5],
                    "title": "LEGO Annual Report 2004",
                    "label": "“its most serious financial crisis to date”"}},
        {"say": "It had spread into theme parks, games and films.",
         "visual": {"type": "pair", "title": "Too much at once",
                    "left": {"label": "Parks", "sub": "LEGOLAND", "color": "slate"},
                    "right": {"label": "Media", "sub": "games and films", "color": "slate"}}},
        # mid-video re-hook: opens a second loop (what does "doing less" mean?)
        {"say": "But here's the twist: the fix was doing less.",
         "visual": {"type": "equation", "title": "The twist",
                    "lines": [{"text": "The fix?", "color": "text", "size": 110},
                              {"text": "Do less.", "color": "gold", "size": 130}]}},
        {"say": "It sold control of its LEGOLAND parks and licensed out games.",
         "visual": {"type": "photo", "file": "assets/photos/legoland_billund_miniland.jpg", "focus": [0.5, 0.45],
                    "value": f"{PARKS_STAKE:.0%}", "label": "stake in the LEGOLAND parks sold (2005)", "color": "gold"}},
        {"say": "And went back to the classic brick.",
         "visual": {"type": "pair", "title": "Back to the core",
                    "left": {"label": "Everything", "sub": "before", "color": "red"},
                    "right": {"label": "The brick", "sub": "after", "color": "green"}}},
        {"say": "By twenty oh five, LEGO was back in profit.",
         "visual": {"type": "stat", "value": str(PROFIT_BACK_YEAR), "label": "LEGO back in profit",
                    "sub": "a year after losing DKK 1.9 billion", "color": "green"}},
        {"say": "Last year: about two and a half billion dollars in profit.",
         "visual": {"type": "photo", "file": "assets/photos/lego_store_mall.jpg", "focus": [0.45, 0.4],
                    "value": f"${profit_2025_usd / 1e9:.1f}B", "label": "LEGO net profit, 2025 (a record)", "color": "green"}},
        {"say": "The lesson: in trouble, cut back to what customers love most.",
         "visual": {"type": "equation", "title": "The lesson",
                    "lines": [{"text": "In trouble?", "color": "text", "size": 110},
                              {"text": "Cut back to what", "color": "gold", "size": 80},
                              {"text": "customers love most", "color": "gold", "size": 80}]}},
        # loop line: runs back into "LEGO lost over three hundred twenty million dollars in a year."
        {"say": "Focus fixed it. Even after...",
         "visual": {"type": "cta", "lines": ["Less, but better.", "Then record profit."],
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

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "065_lego_comeback.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
