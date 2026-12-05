"""Video 056 (global): McDonald's earns more from rent than from royalties. Pillar: Case Studies (business breakdown).
Airs 2 days after the long video "How McDonald's Really Makes Money", so the title is a different (question) phrase."""
import json, os

# ---------------------------------------------------------------- sourced facts
# McDonald's Corp. Form 10-K for 2025 (filed Feb 24, 2026, SEC EDGAR accession 0000063908-26-000035), $ millions.
# Franchise Arrangements note, "Revenues from franchised restaurants consisted of": Rents 10,442; Royalties 6,018;
# Initial fees 88; total 16,548 (2024: 10,017 / 5,606 / 92 / 15,715).
RENT, ROYALTIES, INITIAL_FEES, FRANCHISED_REV = 10_442e6, 6_018e6, 88e6, 16_548e6
# Consolidated statement of income: sales by Company-owned and operated restaurants 9,690; total revenues 26,885.
COMPANY_OP_SALES, TOTAL_REV = 9_690e6, 26_885e6
# MD&A "Restaurant margins": franchised $13,930M; Company-owned and operated $1,422M (= 9,690 sales - 8,268 expenses,
# also in the Q4/FY2025 results release, Feb 11, 2026).
FRANCHISED_MARGIN, COMPANY_OP_MARGIN = 13_930e6, 1_422e6
COMPANY_OP_EXPENSES = 8_268e6
# Business description: "Of the 45,356 McDonald's restaurants at year-end 2025, approximately 95% were franchised."
RESTAURANTS, FRANCHISED_SHARE = 45_356, 95
# MD&A: "As of December 31, 2025 and 2024, the Company owned approximately 56% of the land and approximately 80% of
# the buildings for restaurants in its consolidated markets." Conventional franchise: "the Company generally owns or
# secures a long-term lease on the land and building for the restaurant location".
LAND_OWNED, BUILDINGS_OWNED = 56, 80
YEAR = 2025

# ---------------------------------------------------------------- checks behind spoken / shown claims
assert abs(RENT + ROYALTIES + INITIAL_FEES - FRANCHISED_REV) < 1e6          # note ties out
assert abs(COMPANY_OP_SALES - COMPANY_OP_EXPENSES - COMPANY_OP_MARGIN) < 1e6
assert RENT > 10e9 and round(RENT / 1e9, 1) == 10.4                         # "over ten billion" / "ten point four billion"
assert round(ROYALTIES / 1e9) == 6                                         # "six billion in royalties"
assert RENT > ROYALTIES                                                    # "rent is the bigger check"
assert 45_000 < RESTAURANTS < 46_000                                       # on screen: 45,356 restaurants
assert RENT > COMPANY_OP_SALES                                             # twist: rent > sales of its own restaurants
assert round(COMPANY_OP_SALES / 1e9, 1) == 9.7
share_margin = FRANCHISED_MARGIN / (FRANCHISED_MARGIN + COMPANY_OP_MARGIN)
assert round(share_margin * 100) == 91                                      # "about ninety one percent" / 91%
rent_share_rev = RENT / TOTAL_REV
assert 0.38 < rent_share_rev < 0.40                                        # description: "almost 40% of all revenue"
print(f"rent {RENT/1e9:.2f}B royalties {ROYALTIES/1e9:.2f}B; rent/total rev {rent_share_rev:.1%}; "
      f"franchised share of restaurant margins {share_margin:.1%}")

spec = {
    "id": "056_mcdonalds_rent", "hook": "Is McDonald's really a landlord?",
    "currency": "usd", "voice": "af_heart", "speed": 1.05,
    "badge": "BUSINESS BREAKDOWN",
    "disclaimer": "Source: McDonald's 2025 Form 10-K · see description",
    "title": "Is McDonald's a Real Estate Company? $10.4B in Rent",
    "description": (
        "Is McDonald's really a real estate company? In 2025 its franchisees paid McDonald's $10.4 billion in rent, "
        "far more than the $6.0 billion they paid in royalties, and almost 40% of all McDonald's revenue. Rent alone was "
        "bigger than the $9.7 billion in sales from the restaurants McDonald's runs itself, and franchised restaurants "
        "produced about 91% of its restaurant margins. Here's how the landlord model works.\n\n"
        "Figures for calendar 2025. Under a conventional franchise, McDonald's generally owns or holds a long-term lease "
        "on the land and building; in its consolidated markets it owned about 56% of the land and 80% of the buildings. "
        "Restaurant margins = franchised revenues minus occupancy costs ($13.9B) vs. company-operated sales minus "
        "restaurant expenses ($1.4B), as defined by McDonald's.\n\n"
        "Sources: McDonald's Corporation Form 10-K for 2025 (filed Feb 24, 2026): Franchise Arrangements note, "
        "Restaurant margins, Description of the Business; McDonald's Q4 and full year 2025 results release "
        "(Feb 11, 2026).\n\n"
        "For education only. Not investment advice.\n\n"
        "#mcdonalds #business #realestate #franchise #howcompaniesmakemoney"
    ),
    "tags": ["mcdonalds real estate", "is mcdonalds a real estate company", "how mcdonalds makes money",
             "mcdonalds franchise", "mcdonalds rent", "franchise business model", "business breakdown",
             "real estate business", "business explained"],
    "localizations": {
        "es": {"title": "¿McDonald's es una inmobiliaria? $10.400M en alquiler",
               "summary": "En 2025, los franquiciados pagaron a McDonald's 10.400 millones de dólares de alquiler, mucho más que los 6.000 millones en regalías. Así funciona su negocio de propietario."},
        "pt": {"title": "McDonald's é imobiliária? US$ 10,4 bi em aluguel",
               "summary": "Em 2025, os franqueados pagaram ao McDonald's US$ 10,4 bilhões de aluguel, bem mais que os US$ 6 bilhões em royalties. Veja como funciona o modelo de senhorio."},
        "hi": {"title": "क्या McDonald's असल में रियल एस्टेट कंपनी है?",
               "summary": "2025 में फ्रैंचाइज़ी मालिकों ने McDonald's को 10.4 अरब डॉलर किराया दिया, जो 6 अरब डॉलर की रॉयल्टी से कहीं ज़्यादा है। समझिए मकान-मालिक वाला यह बिज़नेस मॉडल।"},
        "id": {"title": "Apakah McDonald's Perusahaan Properti? $10,4 M Sewa",
               "summary": "Pada 2025, pewaralaba membayar McDonald's 10,4 miliar dolar untuk sewa, jauh di atas 6 miliar dolar royalti. Begini cara kerja model bisnis pemilik properti ini."},
        "de": {"title": "Ist McDonald's ein Immobilienkonzern? 10,4 Mrd. $ Miete",
               "summary": "2025 zahlten Franchisenehmer McDonald's 10,4 Milliarden Dollar Miete, deutlich mehr als 6 Milliarden an Lizenzgebühren. So funktioniert das Vermieter-Modell."},
        "fr": {"title": "McDonald's, une société immobilière ? 10,4 Md$ de loyers",
               "summary": "En 2025, les franchisés ont versé à McDonald's 10,4 milliards de dollars de loyers, bien plus que 6 milliards de redevances. Voici comment fonctionne ce modèle de propriétaire."},
    },
    "thumbnail": {"big": f"${RENT / 1e9:.1f}B", "line": "Paid in rent", "color": "gold",
                  "photo": {"file": "assets/photos/mcdonalds_restaurant_exterior.jpg", "focus": [0.45, 0.5]}},
    "scenes": [
        # hook: payoff number on frame 0 + open loop ("why?")
        {"say": "McDonald's collected over ten billion dollars in rent in one year. Why?",
         "visual": {"type": "stat", "value": f"${RENT / 1e9:.1f}B", "label": f"rent paid to McDonald's in {YEAR}",
                    "sub": "by its franchisees (10-K)", "color": "gold"}},
        {"say": "Roughly ninety five percent of its restaurants are franchised.",
         "visual": {"type": "photo", "file": "assets/photos/mcdonalds_restaurant_exterior.jpg", "focus": [0.45, 0.5],
                    "value": f"{FRANCHISED_SHARE}%", "label": f"of {RESTAURANTS:,} restaurants are franchised",
                    "color": "gold"}},
        {"say": "They paid ten point four billion in rent, just six billion in royalties.",
         "visual": {"type": "bars", "title": f"Paid by franchisees, {YEAR}", "format": "usd",
                    "items": [{"label": "Rent", "value": RENT, "color": "gold"},
                              {"label": "Royalties", "value": ROYALTIES, "color": "blue"}]}},
        {"say": "Rent is bigger because McDonald's usually controls the property.",
         "visual": {"type": "pair", "title": "Who owns what",
                    "left": {"label": "Property", "sub": "McDonald's", "color": "gold"},
                    "right": {"label": "Kitchen", "sub": "the franchisee", "color": "green"}}},
        {"say": "In its core markets, it owns over half the land and most buildings.",
         "visual": {"type": "equation", "title": "Owned by McDonald's*",
                    "lines": [{"text": f"Land: {LAND_OWNED}%", "color": "text", "size": 110},
                              {"text": f"Buildings: {BUILDINGS_OWNED}%", "color": "gold", "size": 110},
                              {"text": "*consolidated markets, end 2025", "color": "muted", "size": 40}]}},
        # mid-video re-hook: second loop
        {"say": "Now the twist: rent beats the combined sales of all restaurants McDonald's runs itself.",
         "visual": {"type": "compare", "title": f"McDonald's, {YEAR}", "format": "usd",
                    "left": {"label": "Rent collected", "value": RENT, "color": "gold"},
                    "right": {"label": "Own stores' sales", "value": COMPANY_OP_SALES, "color": "slate"}}},
        {"say": "And franchised restaurants produced about ninety one percent of its restaurant margins.",
         "visual": {"type": "stat", "value": f"{share_margin * 100:.0f}%",
                    "label": "of restaurant margins: franchised", "sub": f"$13.9B vs $1.4B, {YEAR}",
                    "color": "green"}},
        {"say": "The lesson: judge a company by how it gets paid.",
         "visual": {"type": "photo", "file": "assets/photos/mcdonalds_counter_customers.jpg", "focus": [0.5, 0.35],
                    "label": "What it sells ≠ how it's paid"}},
        # loop line: runs back into "McDonald's collected over ten billion dollars in rent..."
        {"say": "Burger company or landlord? The answer is in the rent.",
         "visual": {"type": "cta", "lines": ["Burgers sell.", "Rent pays."], "sub": "Follow for daily money lessons"}},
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

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "056_mcdonalds_rent.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
