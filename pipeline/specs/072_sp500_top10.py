"""Video 072 (global): the S&P 500 isn't 500 equal companies: the 10 biggest are ~38.5% of it (market-cap
weighting) and what that means for an index-fund investor. Pillar: How Markets Work. No stock tips."""
import json, os

# ---------------------------------------------------------------- sourced facts
# State Street SPDR S&P 500 ETF Trust (SPY), daily holdings file "holdings-daily-us-en-spy.xlsx", holdings
# "As of 30-Nov-2026" (downloaded from ssga.com 2026-12-02). SPY tracks the S&P 500 (float-adjusted market-cap
# weighted), so its weights are a close proxy for index weights (not identical: SPY's weights are % of fund assets,
# incl. ~0.13% cash). Alphabet's two share classes (GOOGL 2.730730 + GOOG 2.186582) combined. 503 share lines =
# 500 companies (Alphabet, Fox and News Corp each have two classes) + a cash line + a Hologic CVR line (0.000003%).
# Fact-check 2026-12-02: earlier draft said 503 companies / 240 smallest; recounted from the file (see below).
TOP10 = {                       # company: weight %
    "Apple": 8.144785,
    "Nvidia": 5.819995,
    "Microsoft": 5.703342,
    "Alphabet": 2.730730 + 2.186582,
    "Amazon": 4.003725,
    "Broadcom": 2.432557,
    "Meta": 2.202336,
    "Tesla": 1.838284,
    "Eli Lilly": 1.758929,
    "Berkshire Hathaway": 1.685735,
}
NEXT = 1.350707                 # no. 11 (JPMorgan Chase), to confirm the top-10 cut-off
N_COMPANIES = 500
# Same file, our calculation (dual share classes combined per company): the 237 smallest companies by weight add up
# to 8.0975% (238 smallest: 8.1593%), i.e. less than Apple's 8.1448% on its own.
N_SMALLEST = 237
SMALLEST_SUM = 8.0975
SMALLEST_PLUS1_SUM = 8.1593
# S&P Dow Jones Indices, S&P 500 methodology: constituents are weighted by float-adjusted market capitalization.

# ---------------------------------------------------------------- checks behind spoken / shown claims
top10 = sum(TOP10.values())
assert min(TOP10.values()) > NEXT                                # really the 10 biggest
assert round(top10, 1) == 38.5 and top10 > 38                    # "over thirty-eight percent", "38.5%"
assert round(100 * 10 / N_COMPANIES) == 2                        # equal weights: ten would be "just two percent"
assert round(TOP10["Apple"]) == 8                                # "Apple alone is about eight percent"
assert 5.5 < TOP10["Nvidia"] < 6 and 5.5 < TOP10["Microsoft"] < 6   # "almost six each"
assert SMALLEST_SUM < TOP10["Apple"] < SMALLEST_PLUS1_SUM       # "Apple outweighs the 237 smallest combined" (and no more)
assert N_COMPANIES - 10 == 490                                   # "the other 490"
REST = 100 - round(top10, 1)
assert REST == 61.5                                              # $61.50 of every $100 -> everything else (incl. ~0.13% cash)
print(f"top 10 = {top10:.2f}%, equal-weight 10 = {100 * 10 / N_COMPANIES:.2f}%, Apple {TOP10['Apple']:.2f}% "
      f"vs smallest {N_SMALLEST} {SMALLEST_SUM}%")

spec = {
    "id": "072_sp500_top10", "hook": "Is the S&P 500 really 500 stocks?",
    "currency": "usd", "voice": "af_heart", "speed": 1.05,
    "badge": "HOW MARKETS WORK",
    "disclaimer": "Weights: SPDR S&P 500 ETF holdings, Nov 30, 2026 · not advice",
    "title": "How Much of the S&P 500 Is Just 10 Stocks?",
    "description": (
        "How much of the S&P 500 is the top 10? About 38.5%: on Nov 30, 2026, the ten biggest companies made up "
        "38.5% of an S&P 500 index fund, because the index is weighted by market value, not split equally across "
        "500 companies. Apple alone was about 8%, more than the 237 smallest companies combined. Here's what that "
        "means if you own an S&P 500 index fund.\n\n"
        "Weights from the SPDR S&P 500 ETF Trust (SPY) daily holdings as of Nov 30, 2026 (a fund that tracks the "
        "index, so its weights are close to, but not exactly, the index's own; Alphabet's two share classes combined): Apple 8.1%, Nvidia 5.8%, Microsoft 5.7%, Alphabet 4.9%, "
        "Amazon 4.0%, Broadcom 2.4%, Meta 2.2%, Tesla 1.8%, Eli Lilly 1.8%, Berkshire Hathaway 1.7%. "
        "\"Equal\" = 10 of 500 companies, about 2% (the fund holds 503 stocks because Alphabet, Fox and News Corp each have two share classes). Weights change every day.\n\n"
        "Sources: State Street SPDR S&P 500 ETF Trust holdings file (as of Nov 30, 2026); S&P Dow Jones Indices, "
        "S&P 500 methodology (float-adjusted market-cap weighting).\n\n"
        "For education only. This is not a recommendation to buy or sell any stock or fund.\n\n"
        "#sp500 #indexfunds #investing #stockmarket #personalfinance"
    ),
    "tags": ["s&p 500", "s&p 500 top 10", "s&p 500 concentration", "index funds", "market cap weighted",
             "how the s&p 500 works", "spy etf", "diversification", "investing for beginners"],
    "localizations": {
        "es": {"title": "¿Cuánto del S&P 500 son solo 10 acciones?",
               "summary": "Al 30 de noviembre de 2026, las 10 mayores empresas eran el 38,5% del S&P 500, porque el índice pondera por valor de mercado. Apple sola pesaba más que las 237 más pequeñas juntas. Qué significa para tu fondo indexado."},
        "pt": {"title": "Quanto do S&P 500 são só 10 ações?",
               "summary": "Em 30 de novembro de 2026, as 10 maiores empresas eram 38,5% do S&P 500, porque o índice pondera pelo valor de mercado. Só a Apple pesava mais que as 237 menores juntas. O que isso significa para seu fundo de índice."},
        "hi": {"title": "S&P 500 में सिर्फ़ 10 शेयरों का कितना हिस्सा है?",
               "summary": "30 नवंबर 2026 को S&P 500 में 10 सबसे बड़ी कंपनियों का हिस्सा 38.5% था, क्योंकि इंडेक्स बाज़ार मूल्य से तौला जाता है। अकेले Apple का वज़न सबसे छोटी 237 कंपनियों से ज़्यादा था। इंडेक्स फ़ंड निवेशक के लिए इसका मतलब।"},
        "id": {"title": "Berapa Bagian S&P 500 yang Cuma 10 Saham?",
               "summary": "Per 30 November 2026, 10 perusahaan terbesar mencakup 38,5% S&P 500, karena indeks dibobot menurut nilai pasar. Apple saja lebih berat dari 237 perusahaan terkecil digabung. Artinya bagi pemilik reksa dana indeks."},
        "de": {"title": "Wie viel vom S&P 500 sind nur 10 Aktien?",
               "summary": "Am 30. November 2026 machten die 10 größten Firmen 38,5 % des S&P 500 aus, weil der Index nach Börsenwert gewichtet ist. Apple allein wog mehr als die 237 kleinsten zusammen. Was das für Indexfonds-Anleger heißt."},
        "fr": {"title": "Quelle part du S&P 500 pour seulement 10 actions ?",
               "summary": "Au 30 novembre 2026, les 10 plus grandes entreprises pesaient 38,5 % du S&P 500, car l'indice est pondéré par la valeur de marché. Apple pesait plus que les 237 plus petites réunies. Ce que cela change pour un fonds indiciel."},
    },
    "thumbnail": {"big": f"{top10:.1f}%", "line": "Just 10 companies", "color": "gold",
                  "photo": {"file": "assets/photos/nyse_trading_floor_gotfryd.jpg", "focus": [0.5, 0.5]}},
    "scenes": [
        # hook: payoff number on frame 0; open loop answered by the bars (which ten?)
        {"say": "Ten companies are over thirty-eight percent of the S&P five hundred.",
         "visual": {"type": "stat", "value": f"{top10:.1f}%", "label": "of the S&P 500 = just 10 companies",
                    "sub": "SPDR S&P 500 ETF holdings · Nov 30, 2026", "color": "gold"}},
        {"say": "If all five hundred were equal, those ten would be just two percent.",
         "visual": {"type": "equation", "title": "If every company were equal",
                    "lines": [{"text": f"10 of {N_COMPANIES} companies", "color": "text", "size": 84},
                              {"text": f"≈ {100 * 10 / N_COMPANIES:.0f}%", "color": "muted", "size": 120},
                              {"text": f"Real: {top10:.1f}%", "color": "gold", "size": 120}]}},
        {"say": "Why? The index is weighted by market value: bigger company, bigger slice.",
         "visual": {"type": "photo", "file": "assets/photos/nyse_trading_floor_gotfryd.jpg", "focus": [0.5, 0.5],
                    "title": "Weighted by market value", "label": "Bigger company = bigger slice"}},
        {"say": "Apple alone is about eight percent. Nvidia and Microsoft, almost six each.",
         "visual": {"type": "bars", "title": "% of the S&P 500 (rounded)", "format": "num",
                    "items": [{"label": "Apple", "value": round(TOP10["Apple"]), "color": "gold"},
                              {"label": "Nvidia", "value": round(TOP10["Nvidia"]), "color": "green"},
                              {"label": "Microsoft", "value": round(TOP10["Microsoft"]), "color": "blue"}]}},
        {"say": "Put in a hundred dollars, and about thirty-eight fifty goes to ten companies.",
         "visual": {"type": "equation", "title": "Every $100 in an S&P 500 fund",
                    "lines": [{"text": f"≈ ${round(top10, 1):.2f} → top 10", "color": "gold", "size": 92},
                              {"text": f"≈ ${REST:.2f} → everything else", "color": "text", "size": 76}]}},
        # mid-video re-hook: a second surprising number
        {"say": "Now the twist: Apple alone outweighs the two hundred thirty-seven smallest companies combined.",
         "visual": {"type": "photo", "file": "assets/photos/apple_store_fifth_avenue.jpg", "focus": [0.5, 0.45],
                    "value": f"> {N_SMALLEST}", "label": f"Apple outweighs the {N_SMALLEST} smallest, combined", "color": "gold"}},
        {"say": "So your index fund rides heavily on a few giants.",
         "visual": {"type": "pair", "title": "What drives your fund",
                    "left": {"label": "Top 10", "sub": "big effect", "color": "gold"},
                    "right": {"label": f"Other {N_COMPANIES - 10}", "sub": "smaller effect", "color": "slate"}}},
        {"say": "Still diversified, just not equally. Check your fund's top ten holdings.",
         "visual": {"type": "stat", "value": "Top 10", "label": "check your fund's holdings list",
                    "sub": "you may own more of the giants than you think", "color": "green"}},
        # loop line: runs back into "Ten companies are over thirty-eight percent..."
        {"say": "Five hundred names, but ten carry the weight:",
         "visual": {"type": "cta", "lines": ["500 names.", "10 carry it."], "sub": "Follow for daily money lessons"}},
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

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "072_sp500_top10.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
