"""Video 064 (India story for a global viewer): why the ₹1 lakh Tata Nano failed. Pillar: Case Studies (positioning)."""
import json, os

# ---------------------------------------------------------------- sourced facts
# The Tribune (Jan 11, 2008), Auto Expo unveiling on Jan 10, 2008: "The standard version will cost Rs 1 lakh,
# excluding VAT and transportation"; Ratan Tata: "a promise is a promise" despite rising input costs.
PRICE_INR, UNVEIL_YEAR = 100_000, 2008
# Tata Motors press release (May 4, 2009): "The Tata Nano has drawn over 2.03 lakh fully paid bookings amounting to
# nearly Rs.2,500 crores"; 6.10 lakh forms sold; first 100,000 owners chosen by computerised random draw.
BOOKINGS = 203_000
# Business Standard (Mar 23, 2009): Nano launched in Mumbai, Mar 23, 2009; bookings from Apr 9.
LAUNCH_YEAR = 2009
# Just-auto / Al Jazeera (Oct 2008): on Oct 3, 2008 Tata Motors announced it would move the Nano project out of
# Singur, West Bengal, blaming the land agitation led by Mamata Banerjee. Tata Motors press release (Oct 7, 2008):
# "the mother plant for the Nano will be relocated to Sanand in Gujarat", initial capacity "250,000 cars per annum".
SINGUR_EXIT_YEAR, SANAND_CAPACITY = 2008, 250_000
# Business Today (Apr 11, 2018, citing company/SIAM data): "At its peak in 2011-12, its sales touched 74,527
# units"; "Last fiscal [2017-18], only 1852 units were sold."
PEAK_SALES_FY12, SALES_FY18 = 74_527, 1_852
# PTI via Business Standard (Jan 6, 2020), from Tata Motors' regulatory filings: last Nano production December 2018
# (82 units at Sanand); zero production in 2019; one unit sold in all of 2019 (February). The company said it had
# not taken a formal decision to stop production (PTI, Jul 2019 / Jan 2020).
LAST_BUILD = "Dec 2018"
LAST_BUILD_UNITS = 82
# Ratan Tata, TV interview reported by OneIndia and Business Standard (Nov 30, 2013): "It became termed as a cheapest
# car by the public and, I am sorry to say, by ourselves". Business Today / IANS (July 2015): he said branding it
# the cheapest car was a mistake and it should have been marketed as "affordable" rather than "cheap" (Great Lakes
# Institute convocation, Chennai, per CarWale).

# ---------------------------------------------------------------- checks behind spoken / shown claims
assert BOOKINGS > 200_000                                         # "over two hundred thousand people booked"
assert PRICE_INR == 1 * 100_000                                   # "one lakh rupees" (1 lakh = 100,000)
assert SINGUR_EXIT_YEAR == UNVEIL_YEAR                            # protests forced the move in the same year
assert 74_000 < PEAK_SALES_FY12 < 75_000                          # "near seventy-five thousand a year"
assert SALES_FY18 < 2_000                                         # "below two thousand"
assert PEAK_SALES_FY12 / SANAND_CAPACITY < 0.3                    # description: peak < 30% of planned capacity
assert LAST_BUILD.endswith("2018")                                # "December twenty eighteen"
print(f"₹{PRICE_INR:,}; {BOOKINGS:,} bookings; peak {PEAK_SALES_FY12:,} (FY12) = "
      f"{PEAK_SALES_FY12 / SANAND_CAPACITY:.0%} of capacity; FY18 {SALES_FY18:,}; last built {LAST_BUILD}")

spec = {
    "id": "064_tata_nano", "hook": "Why did the ₹1 lakh car fail?",
    "currency": "inr", "voice": "af_heart", "speed": 1.05,
    "badge": "INDIA STORY",
    "caption_fix": {"Naano": "Nano", "Naanos": "Nanos", "lahk": "lakh", "Ruttun": "Ratan"},   # Kokoro: "nan-oh", "lack", "ra-TAN"
    "disclaimer": "Sources: Tata Motors, SIAM data, PTI · see description",
    "title": "Why Did the Tata Nano Fail? The ₹1 Lakh Car",
    "description": (
        "Why did the Tata Nano fail? The ₹1 lakh \"people's car\" drew over 2.03 lakh (203,000) paid bookings in "
        "2009. But farmland protests forced Tata Motors to move the plant from Singur, West Bengal, to Sanand, "
        "Gujarat, and the car became known as the world's cheapest car, a label Ratan Tata later said came from "
        "the public and, in his words, \"I am sorry to say, by ourselves\". Sales peaked at 74,527 in 2011-12 "
        "(under 30% of the 250,000 a year the plant was built for) and fell to 1,852 in 2017-18. The last Nanos were "
        "built in December 2018 (Tata Motors said at the time it had not formally ended the model). The lesson: price gets attention, positioning decides who buys.\n\n"
        "Sources: The Tribune (Jan 11, 2008) for the ₹1 lakh price; Tata Motors press releases (Oct 7, 2008; "
        "May 4, 2009); Just-auto and Al Jazeera (Oct 2008) on the Singur exit; Business Standard (Mar 23, 2009); "
        "Business Today (Apr 11, 2018) for sales; PTI via Business Standard (Jan 6, 2020) for the end of "
        "production; Ratan Tata interview as reported by OneIndia and Business Standard (Nov 30, 2013) and "
        "IANS via Business Standard and Business Today (July 15, 2015). ₹1 lakh = ₹100,000, before tax and transport. Educational content, "
        "not investment advice.\n\n"
        "#tatanano #tatamotors #business #casestudy #india"
    ),
    "tags": ["tata nano", "why tata nano failed", "tata nano failure", "ratan tata", "1 lakh car",
             "cheapest car", "singur", "business case study", "marketing lessons"],
    "localizations": {
        "es": {"title": "¿Por qué fracasó el Tata Nano, el coche de ₹1 lakh?",
               "summary": "El Tata Nano de ₹1 lakh tuvo más de 203.000 reservas en 2009, pero quedó marcado como el coche más barato del mundo. Las ventas cayeron de 74.527 a 1.852 al año. La lección: el precio atrae, el posicionamiento decide quién compra."},
        "pt": {"title": "Por que o Tata Nano, o carro de ₹1 lakh, fracassou?",
               "summary": "O Tata Nano de ₹1 lakh teve mais de 203 mil reservas em 2009, mas virou o carro mais barato do mundo. As vendas caíram de 74.527 para 1.852 por ano. A lição: o preço chama atenção, o posicionamento decide quem compra."},
        "hi": {"title": "Tata Nano क्यों फ़ेल हुई? ₹1 लाख की कार",
               "summary": "₹1 लाख की Tata Nano को 2009 में 2.03 लाख से ज़्यादा बुकिंग मिलीं, पर उसे दुनिया की सबसे सस्ती कार कहा जाने लगा। बिक्री 74,527 से घटकर 1,852 सालाना रह गई। सीख: कीमत ध्यान खींचती है, पोज़िशनिंग तय करती है कि कौन खरीदेगा।"},
        "id": {"title": "Mengapa Tata Nano Gagal? Mobil Seharga ₹1 Lakh",
               "summary": "Tata Nano seharga ₹1 lakh mendapat lebih dari 203.000 pemesanan pada 2009, tetapi dicap mobil termurah di dunia. Penjualan turun dari 74.527 menjadi 1.852 per tahun. Pelajarannya: harga menarik perhatian, positioning menentukan siapa yang membeli."},
        "de": {"title": "Warum scheiterte der Tata Nano, das ₹1-Lakh-Auto?",
               "summary": "Der Tata Nano für ₹1 Lakh hatte 2009 über 203.000 Buchungen, galt aber bald als billigstes Auto der Welt. Der Absatz fiel von 74.527 auf 1.852 pro Jahr. Die Lehre: Der Preis bringt Aufmerksamkeit, die Positionierung entscheidet, wer kauft."},
        "fr": {"title": "Pourquoi la Tata Nano à ₹1 lakh a échoué",
               "summary": "La Tata Nano à ₹1 lakh a reçu plus de 203 000 réservations en 2009, mais est devenue la voiture la moins chère du monde. Ses ventes sont passées de 74 527 à 1 852 par an. La leçon : le prix attire, le positionnement décide qui achète."},
    },
    "thumbnail": {"big": "₹1 lakh", "line": "Why the Nano failed", "color": "red",
                  "photo": {"file": "assets/photos/tata_nano_showroom.jpg", "focus": [0.35, 0.5]}},
    "scenes": [
        # hook: the big number on frame 0 + open loop ("why?")
        {"say": "Over two hundred thousand people booked this car. Then it flopped. Why?",
         "visual": {"type": "stat", "value": "203K+", "label": "paid bookings for the Tata Nano, 2009",
                    "sub": "over 2.03 lakh, per Tata Motors", "color": "gold"}},
        {"say": "The Tata Naano, unveiled in two thousand eight at one lahk rupees.",
         "visual": {"type": "photo", "file": "assets/photos/tata_nano_showroom.jpg", "focus": [0.35, 0.5],
                    "value": "₹1 lakh", "label": "promised price, before tax and transport", "color": "gold"}},
        {"say": "Then farmland protests forced Tata to move its factory to Gujarat.",
         "visual": {"type": "pair", "title": f"Factory move, {SINGUR_EXIT_YEAR}",
                    "left": {"label": "Singur", "sub": "left in 2008", "color": "red"},
                    "right": {"label": "Sanand", "sub": "opened 2010", "color": "green"}}},
        # mid-video re-hook: opens a second loop (why does a label matter?)
        {"say": "But here's the bigger problem: the label. World's cheapest car.",
         "visual": {"type": "equation", "title": "The bigger problem",
                    "lines": [{"text": "“World's", "color": "text", "size": 110},
                              {"text": "cheapest car”", "color": "red", "size": 110}]}},
        {"say": "Ruttun Tata later admitted Tata itself used the cheapest car label.",
         "visual": {"type": "photo", "file": "assets/photos/tata_nano_street.jpg", "focus": [0.5, 0.5],
                    "title": "Ratan Tata, interview, Nov 2013",
                    "label": "“I am sorry to say, by ourselves”"}},
        {"say": "He said it should have been sold as affordable.",
         "visual": {"type": "pair", "title": "What he said it should have been",
                    "left": {"label": "Cheap", "sub": "what stuck", "color": "red"},
                    "right": {"label": "Affordable", "sub": "the better pitch", "color": "green"}}},
        {"say": "Sales peaked near seventy-five thousand a year, then fell below two thousand.",
         "visual": {"type": "bars", "title": "Nano sales per year", "format": "num",
                    "items": [{"label": "2011-12", "value": PEAK_SALES_FY12, "color": "gold"},
                              {"label": "2017-18", "value": SALES_FY18, "color": "red"}]}},
        {"say": "The last Naanos were built in December twenty eighteen.",
         "visual": {"type": "stat", "value": LAST_BUILD, "label": "last Nanos built",
                    "sub": f"{LAST_BUILD_UNITS} cars; none in 2019", "color": "red"}},
        {"say": "The lesson: price gets attention. Positioning decides who buys.",
         "visual": {"type": "equation", "title": "The lesson",
                    "lines": [{"text": "Price", "color": "text", "size": 90},
                              {"text": "gets attention.", "color": "muted", "size": 70},
                              {"text": "Positioning", "color": "gold", "size": 90},
                              {"text": "decides who buys.", "color": "gold", "size": 70}]}},
        # loop line: runs back into "Over two hundred thousand people booked this car."
        {"say": "Cheap gets headlines, not loyalty. Ask the car that...",
         "visual": {"type": "cta", "lines": ["Headlines: yes.", "Loyalty: no."],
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

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "064_tata_nano.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
