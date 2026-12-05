"""Video 063 (global/US): Ray Kroc, the milkshake-mixer salesman who bought out the McDonald brothers. Pillar: Founder story.
Fair to both sides: the brothers built the system; Kroc scaled it; the brothers sold the company, including the name (their first restaurant stayed out of the deal)."""
import json, os

# ---------------------------------------------------------------- sourced facts
# Wikipedia "Richard and Maurice McDonald" (citing McDonald's corporate history): the brothers bought eight Prince
# Castle Multimixers from Kroc, a salesman; he visited their San Bernardino restaurant in 1954 and they hired him as
# their franchise agent that year. Their 1948 redesign cut the menu to nine items (the "Speedee Service System").
MIXERS, VISIT_YEAR = 8, 1954
# Ray Kroc born Oct 5, 1902 (Wikipedia "Ray Kroc") -> 51 or 52 at the 1954 visit (spoken: "in his fifties").
KROC_BORN = 1902
# Marketplace (David Brancaccio interviewing Lisa Napoli, author of "Ray & Joan", Feb 9, 2017): the brothers asked
# for "$2.7 million", enough for "a million dollars" each plus $700,000 set aside for taxes; Harry Sonneborn found the
# money; Napoli says the brothers were "happy with" the buyout. Wikipedia "Ray Kroc" (citing American Dream Story /
# Entrepreneur 2008): "In 1961, he bought the company for $2.7 million".
BUYOUT_YEAR, BUYOUT = 1961, 2.7e6
EACH_AFTER_TAX, TAX_SET_ASIDE = 1.0e6, 0.7e6
# Wikipedia "Ray Kroc" (citing Kroc's memoir "Grinding It Out", 1977, p. 123, and American Dream Story): the brothers'
# original restaurant was "renamed the Big M because the brothers had neglected to retain rights to the name"; after
# Kroc opened a McDonald's nearby, "the Big M eventually closed".
# Disputed (description only, attributed): a claim by a McDonald brothers' nephew that Kroc promised an ongoing
# royalty on a handshake; Wikipedia says there is no evidence of this beyond that claim (its NYT citation, Kenneth
# Gilpin's 1998 obituary of Richard McDonald, supports only the next sentence: he reportedly said he had no regrets).
# Wikipedia "Richard and Maurice McDonald": the brothers said they were giving the original restaurant, "property and
# all, to the founding employees" (so it was left out of the sale; the brothers did not keep running it).
# Fact-check 2026-12-02: the Flickr source of kroc_multimixer_demo.jpg (taken 2022) gives no date for the scene, so
# the on-screen title no longer says 1951.
# McDonald's Q4 and full-year 2025 results release (Feb 11, 2026): "over 45,000 locations in over 100 countries";
# "Approximately 95% of McDonald's restaurants worldwide are owned and operated by independent local business owners";
# Global Systemwide sales "over $139 billion" in 2025.
LOCATIONS = 45_000
LOCAL_OWNED_SHARE = 0.95

# ---------------------------------------------------------------- checks behind spoken / shown claims
assert MIXERS == 8                                                  # "had bought eight"
assert VISIT_YEAR == 1954 and BUYOUT_YEAR == 1961                   # "nineteen fifty-four" / "nineteen sixty-one"
assert 51 <= VISIT_YEAR - KROC_BORN <= 52                           # "Kroc, in his fifties"
assert round(BUYOUT / 1e6, 1) == 2.7                                # "two point seven million"
assert abs(2 * EACH_AFTER_TAX + TAX_SET_ASIDE - BUYOUT) < 1         # "one million each, after tax"
assert LOCATIONS >= 45_000                                          # "over forty-five thousand"
assert LOCAL_OWNED_SHARE >= 0.9                                     # "mostly run by local owners"
print(f"{MIXERS} mixers ({VISIT_YEAR}) -> ${BUYOUT/1e6:.1f}M buyout ({BUYOUT_YEAR}) -> {LOCATIONS:,}+ locations")

spec = {
    "id": "063_ray_kroc", "hook": "Did Ray Kroc found McDonald's?",
    "currency": "usd", "voice": "af_heart", "speed": 1.05,
    "badge": "FOUNDER STORY",
    "disclaimer": "Sources: McDonald's, Marketplace, Kroc memoir · see description",
    "title": "Did Ray Kroc Found McDonald's? The $2.7M Buyout",
    "description": (
        "Did Ray Kroc found McDonald's? No: Richard and Maurice McDonald built the restaurant and its fast, short-menu "
        "system in San Bernardino, California. Kroc sold Multimixer milkshake machines; in 1954 he visited because "
        "the brothers had bought eight, and became their franchise agent. In 1961 he bought them out for $2.7 million, "
        "about $1 million each after tax. Their original restaurant stayed out of the deal (they handed it to its "
        "founding employees), but the McDonald's name did not: it became The Big M and later closed after Kroc "
        "opened a McDonald's nearby. Author Lisa Napoli says the "
        "brothers were happy with the deal; a nephew later claimed Kroc also promised an ongoing royalty on a "
        "handshake, but there is no evidence for it beyond that claim, and Richard McDonald reportedly said he had "
        "no regrets (The New York Times, 1998). Today "
        "McDonald's has over 45,000 locations, about 95% run by independent local owners. The lesson: when you "
        "sell, know exactly what you keep.\n\n"
        "Sources: McDonald's Q4 and full-year 2025 results release (Feb 11, 2026); Marketplace interview with Lisa "
        "Napoli (Feb 9, 2017); Ray Kroc, Grinding It Out (1977); The New York Times obituary of Richard McDonald "
        "(Kenneth Gilpin, 1998); Entrepreneur (2008), via Wikipedia's Ray Kroc and McDonald brothers articles. "
        "Educational content, not investment advice.\n\n"
        "#mcdonalds #raykroc #founderstory #business #franchise"
    ),
    "tags": ["ray kroc", "did ray kroc found mcdonalds", "mcdonald brothers", "mcdonalds history",
             "the founder", "franchise", "founder story", "business case study", "multimixer"],
    "localizations": {
        "es": {"title": "¿Ray Kroc fundó McDonald's? La compra de 2,7 M$",
               "summary": "Los hermanos McDonald crearon el restaurante y su sistema rápido. Ray Kroc vendía batidoras; en 1961 les compró la empresa por 2,7 millones de dólares, incluido el nombre. La lección: al vender, sabe exactamente qué conservas."},
        "pt": {"title": "Ray Kroc fundou o McDonald's? A compra de US$ 2,7 mi",
               "summary": "Os irmãos McDonald criaram o restaurante e o sistema rápido. Ray Kroc vendia batedeiras; em 1961 comprou a empresa por 2,7 milhões de dólares, inclusive o nome. A lição: ao vender, saiba exatamente o que você mantém."},
        "hi": {"title": "क्या Ray Kroc ने McDonald's बनाया? 2.7 मिलियन डॉलर की डील",
               "summary": "McDonald भाइयों ने रेस्टोरेंट और उसका तेज़ सिस्टम बनाया। Ray Kroc मिल्कशेक मशीनें बेचते थे; 1961 में उन्होंने नाम समेत कंपनी 2.7 मिलियन डॉलर में खरीद ली। सीख: बेचते समय जानिए कि आपके पास क्या बचेगा।"},
        "id": {"title": "Apakah Ray Kroc Pendiri McDonald's? Akuisisi $2,7 Juta",
               "summary": "McDonald bersaudara membangun restoran dan sistem cepatnya. Ray Kroc menjual mesin milkshake; pada 1961 ia membeli perusahaannya seharga 2,7 juta dolar, termasuk namanya. Pelajarannya: saat menjual, ketahui apa yang tetap jadi milik Anda."},
        "de": {"title": "Hat Ray Kroc McDonald's gegründet? Der 2,7-Mio-$-Deal",
               "summary": "Die McDonald-Brüder bauten das Restaurant und sein schnelles System. Ray Kroc verkaufte Milchshake-Mixer; 1961 kaufte er ihnen die Firma für 2,7 Millionen Dollar ab, samt Namen. Die Lehre: Wer verkauft, sollte genau wissen, was er behält."},
        "fr": {"title": "Ray Kroc a-t-il fondé McDonald's ? Le rachat à 2,7 M$",
               "summary": "Les frères McDonald ont créé le restaurant et son système rapide. Ray Kroc vendait des mixeurs à milkshake ; en 1961, il leur a racheté l'entreprise pour 2,7 millions de dollars, nom compris. La leçon : quand vous vendez, sachez ce que vous gardez."},
    },
    "thumbnail": {"big": f"${BUYOUT / 1e6:.1f}M", "line": "Buying out the founders", "color": "gold",
                  "photo": {"file": "assets/photos/mcdonalds_des_plaines_museum.jpg", "focus": [0.6, 0.4]}},
    "scenes": [
        # hook: the claim on frame 0 + open loop ("how?")
        {"say": "A milkshake mixer salesman bought McDonald's for two point seven million. How?",
         "visual": {"type": "stat", "value": f"${BUYOUT / 1e6:.1f}M", "label": f"to buy out the McDonald brothers, {BUYOUT_YEAR}",
                    "sub": "paid by Ray Kroc, a mixer salesman", "color": "gold"}},
        {"say": "In nineteen fifty-four, Ray Kroc found one burger stand using eight of his mixers.",
         "visual": {"type": "photo", "file": "assets/photos/kroc_multimixer_demo.jpg", "focus": [0.45, 0.6],
                    "title": "Ray Kroc demos the Multimixer",
                    "label": f"One stand had bought {MIXERS} of them"}},
        {"say": "The McDonald brothers' secret: a short menu, made fast.",
         "visual": {"type": "pair", "title": "The brothers' system",
                    "left": {"label": "Short menu", "sub": "nine items (1948)", "color": "gold"},
                    "right": {"label": "Made fast", "sub": "like a factory line", "color": "green"}}},
        {"say": "Kroc, in his fifties, signed on to sell franchises.",
         "visual": {"type": "photo", "file": "assets/photos/mcdonalds_des_plaines_museum.jpg", "focus": [0.5, 0.5],
                    "title": "Mixer salesman → franchise agent",
                    "label": "Replica of his first store, Des Plaines (1955)"}},
        {"say": "In nineteen sixty-one, he bought them out: one million each, after tax.",
         "visual": {"type": "compare", "title": f"The buyout, {BUYOUT_YEAR}",
                    "left": {"label": "Total price", "value": BUYOUT, "color": "slate"},
                    "right": {"label": "Each, after tax", "value": EACH_AFTER_TAX, "color": "gold"}}},
        # mid-video re-hook: opens a second loop (what did the brothers lose?)
        {"say": "Now the twist: the deal took the name, but not their first restaurant.",
         "visual": {"type": "photo", "file": "assets/photos/mcdonalds_arches_sign.jpg", "focus": [0.35, 0.45],
                    "title": "The twist", "label": "The name went with the sale"}},
        {"say": "It became The Big M, and closed after Kroc opened nearby.",
         "visual": {"type": "pair", "title": "San Bernardino",
                    "left": {"label": "Big M", "sub": "later closed", "color": "red"},
                    "right": {"label": "McDonald's", "sub": "opened nearby", "color": "gold"}}},
        {"say": "Today: over forty-five thousand McDonald's, mostly run by local owners.",
         "visual": {"type": "stat", "value": f"{LOCATIONS:,}+", "label": "McDonald's locations today",
                    "sub": f"about {LOCAL_OWNED_SHARE:.0%} run by independent local owners", "color": "gold"}},
        {"say": "The lesson: when you sell, know exactly what you keep.",
         "visual": {"type": "equation", "title": "The lesson",
                    "lines": [{"text": "Selling?", "color": "text", "size": 110},
                              {"text": "Know exactly", "color": "gold", "size": 90},
                              {"text": "what you keep.", "color": "gold", "size": 90}]}},
        # loop line: runs back into "A milkshake mixer salesman bought McDonald's..."
        {"say": "All from eight milkshake mixers.",
         "visual": {"type": "cta", "lines": ["8 mixers.", "One giant."],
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

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "063_ray_kroc.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
