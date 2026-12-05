"""Video 068 (global/USD): how much value a new car loses in its first years. Pillar: Money Math.
Average new-car price from Kelley Blue Book (Cox Automotive), depreciation curve from Kelley Blue Book averages."""
import json, os

# ---------------------------------------------------------------- sourced facts (checked 2026-12-02)
# Kelley Blue Book / Cox Automotive, October 2026 Average Transaction Price report (released Nov 10, 2026):
# "The average price paid for a new vehicle in the U.S. reached a record $51,109 in October".
ATP = 51_109
ATP_MONTH = "Oct 2026"
# Kelley Blue Book, "Car depreciation" page (kbb.com/car-depreciation, read 2026-12-02), average depreciation table:
# value left after year 1: 84%, year 2: 72%, year 3: 61%, year 4: 52%, year 5: 45%. Same page: "On average, new cars
# depreciate about 30% over the first 2 years". (The page's FAQ also says "about 20% or more" in year one and
# "about 60%" in five years; we use the table, the more conservative figures, and say real cars vary.)
RESIDUAL = {0: 1.00, 1: 0.84, 2: 0.72, 3: 0.61, 4: 0.52, 5: 0.45}

# ---------------------------------------------------------------- worked example (ours): the average new car
value = {y: ATP * r for y, r in RESIDUAL.items()}
loss = {y: ATP - v for y, v in value.items()}
lost_in_year = {y: value[y - 1] - value[y] for y in range(1, 6)}

assert round(value[1]) == 42_932                       # worth about $42,932 after one year
assert 8_100 < lost_in_year[1] < 8_200                 # "about eight thousand dollars gone" in year one
assert round(value[2]) == 36_798                       # worth $36,798 after two years
assert 14_250 < loss[2] < 14_350                       # "fourteen thousand dollars in two years" (14,310)
assert abs(loss[2] / ATP - 0.28) < 1e-9                # 28% in two years ("about 30%" per KBB)
assert 3_550 < lost_in_year[5] < 3_600                 # "year five, about thirty-six hundred" (3,578)
assert 5_600 < lost_in_year[3] < 5_650                 # year three bar (5,622)
assert lost_in_year[1] > 2 * lost_in_year[5]           # the drop slows: year 1 more than double year 5
assert all(lost_in_year[y] > lost_in_year[y + 1] for y in range(1, 5))   # every year loses less than the one before
assert 51_000 < ATP < 51_200                           # "about fifty-one thousand"
print({y: round(v) for y, v in value.items()}, {y: round(v) for y, v in lost_in_year.items()})

K = lambda v: f"${v / 1e3:.1f}K"
spec = {
    "id": "068_car_depreciation", "hook": "How much does a new car lose?",
    "currency": "usd", "voice": "af_heart", "speed": 1.05,
    "badge": "MONEY MATH",
    "disclaimer": "Kelley Blue Book averages · real cars vary by model · example",
    "title": "How Much Value Does a New Car Lose? About $14,000",
    "description": (
        "How much does a new car depreciate? Using Kelley Blue Book's average depreciation figures, the average new "
        f"car (about ${ATP:,}, Kelley Blue Book, {ATP_MONTH}) is worth about 84% after one year and 72% after two: "
        f"roughly ${loss[2]:,.0f} gone in two years. The drop is steepest at the start and slows every year, which is "
        "why buying slightly used and keeping a car longer usually costs less.\n\n"
        f"Example: the October 2026 average new-car transaction price of ${ATP:,} with Kelley Blue Book's average "
        "value left after each year (84%, 72%, 61%, 52%, 45%). These are averages: some models lose far more, some far "
        "less. Not financial advice.\n\n"
        "Sources: Kelley Blue Book / Cox Automotive, October 2026 Average Transaction Price report (Nov 10, 2026); "
        "Kelley Blue Book, Car depreciation (kbb.com/car-depreciation, accessed Dec 2, 2026).\n\n"
        "#cars #personalfinance #moneytips #carbuying #depreciation"
    ),
    "tags": ["car depreciation", "how much does a new car depreciate", "new car vs used car", "new car value",
             "buying a car", "car buying tips", "kelley blue book", "personal finance", "money math"],
    "localizations": {
        "es": {"title": "¿Cuánto valor pierde un auto nuevo? Unos $14.000",
               "summary": "Con los promedios de Kelley Blue Book, un auto nuevo promedio de 51.109 dólares pierde unos 14.000 en dos años. La caída es más fuerte al principio, por eso comprar seminuevo y conservarlo más tiempo suele costar menos."},
        "pt": {"title": "Quanto um carro novo desvaloriza? Cerca de US$ 14.000",
               "summary": "Pelas médias da Kelley Blue Book, um carro novo médio de US$ 51.109 perde cerca de US$ 14.000 em dois anos. A queda é maior no início, por isso comprar seminovo e ficar mais tempo com o carro costuma sair mais barato."},
        "hi": {"title": "नई कार कितनी वैल्यू खोती है? करीब $14,000",
               "summary": "Kelley Blue Book के औसत आंकड़ों से, $51,109 की औसत नई कार दो साल में करीब $14,000 की वैल्यू खो देती है। सबसे बड़ी गिरावट शुरू में होती है, इसलिए थोड़ी पुरानी कार लेना और उसे लंबे समय तक रखना अक्सर सस्ता पड़ता है।"},
        "id": {"title": "Berapa Nilai yang Hilang dari Mobil Baru? Sekitar $14.000",
               "summary": "Menurut rata-rata Kelley Blue Book, mobil baru seharga 51.109 dolar kehilangan sekitar 14.000 dolar dalam dua tahun. Penurunan terbesar terjadi di awal, jadi membeli mobil bekas muda dan memakainya lebih lama biasanya lebih hemat."},
        "de": {"title": "Wie viel Wert verliert ein Neuwagen? Rund 14.000 $",
               "summary": "Nach Durchschnittswerten von Kelley Blue Book verliert ein durchschnittlicher Neuwagen für 51.109 Dollar in zwei Jahren rund 14.000 Dollar. Der Wertverlust ist am Anfang am größten, daher sind junge Gebrauchte und langes Fahren meist günstiger."},
        "fr": {"title": "Combien perd une voiture neuve ? Environ 14 000 $",
               "summary": "Selon les moyennes de Kelley Blue Book, une voiture neuve moyenne à 51 109 dollars perd environ 14 000 dollars en deux ans. La baisse est la plus forte au début : acheter un peu d'occasion et la garder longtemps coûte souvent moins cher."},
    },
    "thumbnail": {"big": K(loss[2]), "line": "Gone in 2 years", "color": "red",
                  "photo": {"file": "assets/photos/car_dealership_new_cars.jpg", "focus": [0.55, 0.6]}},
    "scenes": [
        # hook: the payoff number on frame 0 + open loop ("here's why")
        {"say": "The average new car loses fourteen thousand in two years. Here's how.",
         "visual": {"type": "photo", "file": "assets/photos/car_dealership_new_cars.jpg", "focus": [0.55, 0.6],
                    "value": "-" + K(loss[2]), "label": "lost in 2 years, average new car", "color": "red"}},
        {"say": "The average new car now sells for about fifty-one thousand.",
         "visual": {"type": "stat", "value": f"${ATP:,}", "label": f"average new-car price, {ATP_MONTH}",
                    "sub": "Kelley Blue Book", "color": "gold"}},
        {"say": "Kelley Blue Book averages: after year one, it keeps about eighty-four percent.",
         "visual": {"type": "line", "title": "What it's worth (KBB average)", "format": "usd",
                    "x": list(range(6)), "x_label": "years owned",
                    "series": [{"label": "Car's value", "values": [round(value[y]) for y in range(6)],
                                "color": "red"}]}},
        {"say": "That's roughly eight thousand dollars gone in twelve months.",
         "visual": {"type": "equation", "title": "Year one",
                    "lines": [{"text": f"${ATP:,} × 84%", "color": "text", "size": 96},
                              {"text": f"= ${value[1]:,.0f}", "color": "muted", "size": 96},
                              {"text": f"−${lost_in_year[1]:,.0f}", "color": "red", "size": 130}]}},
        {"say": "After two years: about seventy-two percent. Fourteen thousand gone.",
         "visual": {"type": "compare", "title": "After 2 years", "format": "usd",
                    "left": {"label": "You paid", "value": ATP, "color": "slate"},
                    "right": {"label": "It's worth", "value": round(value[2]), "color": "red"}}},
        # mid-video re-hook
        {"say": "But here's the catch: the biggest drop comes first.",
         "visual": {"type": "pair", "title": "The catch",
                    "left": {"label": "Early years", "sub": "steepest drop", "color": "red"},
                    "right": {"label": "Later years", "sub": "smaller drops", "color": "green"}}},
        {"say": "Year one costs about eight thousand. Year five, about thirty-six hundred.",
         "visual": {"type": "bars", "title": "Value lost in that year", "format": "usd",
                    "items": [{"label": "Year 1", "value": round(lost_in_year[1]), "color": "red"},
                              {"label": "Year 3", "value": round(lost_in_year[3]), "color": "gold"},
                              {"label": "Year 5", "value": round(lost_in_year[5]), "color": "green"}]}},
        {"say": "So the first owner pays for the steepest part.",
         "visual": {"type": "photo", "file": "assets/photos/car_showroom_interior.jpg", "focus": [0.5, 0.5],
                    "value": "-28%", "label": "value lost in the first 2 years", "color": "red"}},
        {"say": "The lesson: buy two or three years old, then keep it longer.",
         "visual": {"type": "equation", "title": "The lesson",
                    "lines": [{"text": "Buy 2–3 years old.", "color": "text", "size": 96},
                              {"text": "Keep it longer.", "color": "gold", "size": 110}]}},
        # loop line: runs back into "The average new car loses fourteen thousand..."
        {"say": "Let someone else pay for those first two years.",
         "visual": {"type": "cta", "lines": ["Skip the", "steepest drop."], "sub": "Follow for daily money lessons"}},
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

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "068_car_depreciation.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
