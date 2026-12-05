"""Video 071 (global): why a stock split doesn't make you richer, using Nvidia's 10-for-1 split (June 2024).
Pillar: How Markets Work. No stock tips."""
import json, os

# ---------------------------------------------------------------- sourced facts
# NVIDIA Form 8-K and Q1 FY2025 press release (SEC EDGAR, May 22, 2024): "ten-for-one forward stock split";
# each holder of record at the close on June 6, 2024 receives "nine additional shares" for each share, distributed
# after the close on June 7, 2024; trading "on a split-adjusted basis at market open on Monday, June 10, 2024".
# Reason given (same press release): "to make stock ownership more accessible to employees and investors."
# Dividend: raised from $0.04 to $0.10 per share, "equivalent to $0.01 per share on a post-split basis".
SPLIT = 10
DIV_PRE, DIV_POST = 0.10, 0.01
# NVIDIA Form 10-Q for the quarter ended Apr 28, 2024 (cover page): shares outstanding "as of May 24, 2024,
# was 2.46 billion". Same 10-Q, Note 15 pro forma: basic EPS $6.04 -> $0.60 post-split (not shown on screen).
SHARES_PRE = 2.46e9
# Yahoo Finance NVDA daily history (split-adjusted), fetched 2026-12-02: close Fri June 7, 2024 = 120.888
# (= $1,208.88 before adjusting for the split); open Mon June 10, 2024 = 120.37.
CLOSE_JUN7_PRE = 1208.88
OPEN_JUN10 = 120.37

# ---------------------------------------------------------------- checks behind spoken / shown claims
SHARES_POST = SHARES_PRE * SPLIT
ONE_SHARE_AFTER = CLOSE_JUN7_PRE / SPLIT
CAP_PRE = SHARES_PRE * CLOSE_JUN7_PRE
CAP_POST = SHARES_POST * ONE_SHARE_AFTER
assert abs(CAP_PRE - CAP_POST) < 1                                  # same total value, before and after
assert round(CAP_PRE / 1e12) == 3                                   # "about three trillion dollars"
assert round(ONE_SHARE_AFTER, 2) == 120.89 and abs(SPLIT * ONE_SHARE_AFTER - CLOSE_JUN7_PRE) < 1e-9
assert 1150 < CLOSE_JUN7_PRE < 1250                                 # "twelve hundred dollars"
assert 115 < OPEN_JUN10 < 125                                       # "one twenty"
assert 2.4e9 < SHARES_PRE < 2.6e9 and round(SHARES_POST / 1e9) == 25   # "about two and a half billion to twenty-five billion"
assert abs(DIV_PRE / SPLIT - DIV_POST) < 1e-12                       # description: "$0.10 a share became $0.01"
print(f"cap ${CAP_PRE/1e12:.2f}T both ways; 1 share ${CLOSE_JUN7_PRE} -> 10 x ${ONE_SHARE_AFTER:.2f}; "
      f"shares {SHARES_PRE/1e9:.2f}B -> {SHARES_POST/1e9:.1f}B")

spec = {
    "id": "071_stock_splits", "hook": "Does a stock split make you richer?",
    "currency": "usd", "voice": "af_heart", "speed": 1.05,
    "badge": "HOW MARKETS WORK",
    "disclaimer": "Sources: NVIDIA SEC filings, Yahoo Finance · not advice",
    "title": "Does a Stock Split Make You Richer? Nvidia's 10-for-1",
    "description": (
        "Does a stock split make you richer? No. When Nvidia did a 10-for-1 stock split in June 2024, its shares "
        "closed at $1,208.88 on Friday, June 7 and opened at about $120 on Monday, June 10. Every share became ten "
        "shares at a tenth of the price, so the value you owned, and the company's total value, stayed the same. "
        "Here's what a stock split really does, and why companies do it.\n\n"
        "Figures: about 2.46 billion shares before the split (as of May 24, 2024) -> about 24.6 billion after; "
        "about $3 trillion of total value either way (our calculation, at the June 7 close). Even the dividend was "
        "split: $0.10 a share became $0.01 a share. Nvidia said the split was \"to make stock ownership more "
        "accessible to employees and investors.\" Prices are shown as examples, not a forecast.\n\n"
        "Sources: NVIDIA Form 8-K and Q1 FY2025 press release (May 22, 2024); NVIDIA Form 10-Q for the quarter ended "
        "April 28, 2024; Yahoo Finance NVDA price history (June 7 and 10, 2024).\n\n"
        "For education only. Not a recommendation to buy or sell any stock.\n\n"
        "#stocksplit #nvidia #stockmarket #investing #personalfinance"
    ),
    "tags": ["stock split", "what is a stock split", "does a stock split make you richer", "nvidia stock split",
             "10 for 1 stock split", "stock split explained", "market cap", "share price", "investing basics"],
    "localizations": {
        "es": {"title": "¿Un split de acciones te hace más rico? El 10 por 1 de Nvidia",
               "summary": "En junio de 2024, Nvidia dividió cada acción en 10: el precio pasó de unos 1.209 dólares a unos 120, pero el valor total no cambió. Qué hace de verdad un split y por qué lo hacen las empresas."},
        "pt": {"title": "Desdobramento de ações deixa você mais rico? O 10 por 1 da Nvidia",
               "summary": "Em junho de 2024, a Nvidia dividiu cada ação em 10: o preço caiu de cerca de US$ 1.209 para uns US$ 120, mas o valor total ficou igual. O que um desdobramento faz de verdade e por que as empresas o fazem."},
        "hi": {"title": "क्या स्टॉक स्प्लिट से आप अमीर होते हैं? Nvidia का 10-फ़ॉर-1",
               "summary": "जून 2024 में Nvidia ने हर शेयर को 10 में बाँटा: दाम लगभग 1,209 डॉलर से करीब 120 डॉलर हुआ, पर कुल मूल्य वही रहा। स्टॉक स्प्लिट असल में क्या करता है और कंपनियाँ ऐसा क्यों करती हैं।"},
        "id": {"title": "Apakah Stock Split Bikin Kaya? Split 10-banding-1 Nvidia",
               "summary": "Juni 2024, Nvidia memecah tiap saham jadi 10: harga turun dari sekitar 1.209 dolar ke sekitar 120 dolar, tapi nilai totalnya sama. Apa yang sebenarnya dilakukan stock split dan kenapa perusahaan melakukannya."},
        "de": {"title": "Macht ein Aktiensplit reicher? Nvidias 10-zu-1-Split",
               "summary": "Im Juni 2024 teilte Nvidia jede Aktie in 10: Der Kurs fiel von rund 1.209 auf etwa 120 Dollar, der Gesamtwert blieb gleich. Was ein Aktiensplit wirklich bewirkt und warum Firmen ihn machen."},
        "fr": {"title": "Une division d'actions rend-elle plus riche ? Nvidia 10 pour 1",
               "summary": "En juin 2024, Nvidia a divisé chaque action en 10 : le cours est passé d'environ 1 209 $ à environ 120 $, mais la valeur totale n'a pas changé. Ce que fait vraiment une division et pourquoi les entreprises la font."},
    },
    "thumbnail": {"big": "$1,209 → $120", "line": "Same total value", "color": "gold",
                  "photo": {"file": "assets/photos/nasdaq_marketsite_wall.jpg", "focus": [0.5, 0.5]}},
    "scenes": [
        # hook: the surprising drop on frame 0 + open loop ("why?")
        {"say": "Nvidia shares dropped from twelve hundred dollars to one twenty overnight. Why?",
         "visual": {"type": "compare", "title": "Nvidia share price, June 2024", "format": "usd",
                    "left": {"label": "Fri close, Jun 7", "value": CLOSE_JUN7_PRE, "color": "green"},
                    "right": {"label": "Mon open, Jun 10", "value": OPEN_JUN10, "color": "red"}}},
        {"say": "Nothing went wrong. It was a ten-for-one stock split.",
         "visual": {"type": "photo", "file": "assets/photos/nasdaq_marketsite_wall.jpg", "focus": [0.5, 0.5],
                    "value": "10-for-1", "label": "Nvidia's stock split, June 2024", "color": "gold"}},
        {"say": "Own one share before? You now own ten, at a tenth of the price.",
         "visual": {"type": "equation", "title": "Your shares",
                    "lines": [{"text": f"1 × ${CLOSE_JUN7_PRE:,.2f}", "color": "text", "size": 96},
                              {"text": f"= 10 × ${ONE_SHARE_AFTER:,.2f}", "color": "gold", "size": 96},
                              {"text": f"= ${CLOSE_JUN7_PRE:,.2f}", "color": "green", "size": 120}]}},
        {"say": "Same pizza, cut into more slices. You don't get more pizza.",
         "visual": {"type": "pair", "title": "Same pizza",
                    "left": {"label": "Before", "sub": "1 big slice", "color": "slate"},
                    "right": {"label": "After", "sub": "10 thin slices", "color": "gold"}}},
        {"say": "Nvidia's share count went from about two and a half billion to twenty-five billion.",
         "visual": {"type": "bars", "title": "Nvidia shares (millions)", "format": "num",
                    "items": [{"label": "Before", "value": round(SHARES_PRE / 1e6), "color": "slate"},
                              {"label": "After", "value": round(SHARES_POST / 1e6), "color": "gold"}]}},
        {"say": "Its total value? About three trillion dollars, before and after.",
         "visual": {"type": "stat", "value": f"≈ ${CAP_PRE / 1e12:.0f}T", "label": "company value, before = after",
                    "sub": "at the June 7, 2024 close (our calculation)", "color": "green"}},
        # mid-video re-hook: opens a second loop (then why bother?)
        {"say": "But here's the catch: if nothing changes, why split at all?",
         "visual": {"type": "photo", "file": "assets/photos/nvidia_hq.jpg", "focus": [0.5, 0.5],
                    "title": "Nvidia's reason", "label": "“more accessible to employees and investors”"}},
        {"say": "Nvidia said it makes shares more accessible to employees and investors.",
         "visual": {"type": "pair", "title": "Smaller price per share",
                    "left": {"label": "Employees", "sub": "easier to grant", "color": "green"},
                    "right": {"label": "Investors", "sub": "easier to buy", "color": "blue"}}},
        # loop line: runs back into "Nvidia shares dropped from twelve hundred dollars..."
        {"say": "So a falling share price isn't always bad news.",
         "visual": {"type": "cta", "lines": ["Price per share", "isn't value."], "sub": "Follow for daily money lessons"}},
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

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "071_stock_splits.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
