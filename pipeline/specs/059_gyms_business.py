"""Video 059 (global): how Planet Fitness fits ~7,000 members per gym, and what a famous study found members really pay
per visit. Pillar: Case Studies (business breakdown)."""
import json, os

# ---------------------------------------------------------------- sourced facts
# Planet Fitness, Inc. Form 10-K for 2025 (filed Feb 25, 2026, SEC EDGAR accession 0001637207-26-000011):
# "We ended the year with approximately 20.8 million members and 2,896 clubs (2,604 franchisee-owned and 292
# corporate-owned)"; clubs "are typically 20,000 square feet"; Classic Card "starting at only $15 per month to new
# members"; "over 90% of both our corporate-owned club and franchise revenues consisted of recurring revenue streams,
# which include royalties, monthly dues and annual fees"; franchisees "are obligated to purchase fitness equipment from
# us or our required vendors for their new clubs and to replace this equipment approximately every five to nine years".
MEMBERS, CLUBS, CLUB_SQFT, CLASSIC_PRICE = 20.8e6, 2_896, 20_000, 15
# Segment revenue 2025 ($ thousands): Franchise 467,958; Corporate-owned clubs 546,097; Equipment 310,089;
# total 1,324,144.
REV = {"franchise": 467_958e3, "own_clubs": 546_097e3, "equipment": 310_089e3}
REV_TOTAL = 1_324_144e3
# DellaVigna, S. & Malmendier, U. (2006), "Paying Not to Go to the Gym", American Economic Review 96(3): 694-719.
# Data: 7,752 members of three U.S. (New England) health clubs, April 1997 - 2001. "Members who choose a contract
# with a flat monthly fee of over $70 attend on average 4.3 times per month. They pay a price per expected visit of
# more than $17, even though they could pay $10 per visit using a 10-visit pass." Price per average attendance in the
# first six months: $17.27. "Only 20 percent ... pays less than $10 per visit. The remaining 80 percent would have
# saved money choosing the pay-per-visit contract, holding constant the number of visits."
STUDY_MEMBERS, STUDY_CLUBS = 7_752, 3
STUDY_FEE_MIN, STUDY_VISITS = 70, 4.3
PRICE_PER_VISIT, PASS_PER_VISIT = 17.27, 10
SHARE_WOULD_SAVE = 80

# ---------------------------------------------------------------- checks behind spoken / shown claims
per_club = MEMBERS / CLUBS
assert 7_100 < per_club < 7_250                                          # "about seven thousand members per gym"
assert round(MEMBERS / 1e6, 1) == 20.8                                   # "twenty point eight million members"
assert 2_850 < CLUBS < 2_900                                             # "nearly twenty nine hundred clubs"
assert abs(sum(REV.values()) - REV_TOTAL) < 1e3                          # segment revenues tie out
assert PRICE_PER_VISIT > 17 and PASS_PER_VISIT == 10                     # "over seventeen dollars ... ten"
assert STUDY_FEE_MIN / STUDY_VISITS > 16                                 # consistent: $70+/4.3 visits > $16
assert SHARE_WOULD_SAVE == 80                                            # "eighty percent"
assert 7_700 < STUDY_MEMBERS < 8_000 and STUDY_CLUBS == 3                # on screen: 3 U.S. gyms
print(f"members/club {per_club:,.0f}; revenue mix own {REV['own_clubs']/REV_TOTAL:.0%} franchise "
      f"{REV['franchise']/REV_TOTAL:.0%} equipment {REV['equipment']/REV_TOTAL:.0%}")

spec = {
    "id": "059_gyms_business", "hook": "How do 7,000 people share ONE gym?",
    "currency": "usd", "voice": "af_heart", "speed": 1.05,
    "badge": "BUSINESS BREAKDOWN",
    "disclaimer": "Sources: Planet Fitness 2025 10-K; DellaVigna & Malmendier (2006)",
    "title": "How Does Planet Fitness Make Money? 7,000 Members a Gym",
    "description": (
        "How do gyms make money? Planet Fitness ended 2025 with about 20.8 million members in 2,896 clubs, roughly "
        "7,000 members per club, in clubs that are typically 20,000 square feet. It works because members never all "
        "show up at once. A famous study found monthly gym members paid over $17 per visit when a 10-visit pass cost "
        "$10, and 80% would have saved by paying per visit. Here's the simple math to check your own membership.\n\n"
        "Members per club = 20.8M / 2,896 (average; real clubs vary). The study (DellaVigna & Malmendier, American "
        "Economic Review, 2006) tracked 7,752 members of three U.S. health clubs from 1997 to 2001 on plans of over "
        "$70 a month; it is not about Planet Fitness. Planet Fitness 2025 revenue: $546M from its own clubs, $468M "
        "from its franchise segment (royalties and fees) and $310M from selling equipment.\n\n"
        "Sources: Planet Fitness, Inc. Form 10-K for 2025 (filed Feb 25, 2026); Stefano DellaVigna and Ulrike "
        "Malmendier, Paying Not to Go to the Gym, American Economic Review 96(3), 2006.\n\n"
        "For education only. Not financial advice.\n\n"
        "#gym #planetfitness #business #personalfinance #money"
    ),
    "tags": ["how do gyms make money", "planet fitness business model", "how planet fitness makes money",
             "gym membership", "paying not to go to the gym", "gym membership worth it", "business breakdown",
             "personal finance", "subscriptions"],
    "localizations": {
        "es": {"title": "¿Cómo gana dinero Planet Fitness? 7.000 socios por gimnasio",
               "summary": "Planet Fitness tiene unos 20,8 millones de socios en 2.896 gimnasios: unos 7.000 por club. Un estudio famoso halló que los socios mensuales pagaban más de 17 dólares por visita."},
        "pt": {"title": "Como a Planet Fitness ganha dinheiro? 7 mil sócios por academia",
               "summary": "A Planet Fitness tem cerca de 20,8 milhões de membros em 2.896 academias: uns 7 mil por unidade. Um estudo famoso mostrou que mensalistas pagavam mais de US$ 17 por visita."},
        "hi": {"title": "Planet Fitness पैसे कैसे कमाता है? हर जिम में 7,000 मेंबर",
               "summary": "Planet Fitness के 2,896 जिम में करीब 2.08 करोड़ मेंबर हैं, यानी हर जिम में लगभग 7,000। एक मशहूर स्टडी में मासिक मेंबर हर विज़िट के 17 डॉलर से ज़्यादा चुका रहे थे।"},
        "id": {"title": "Bagaimana Planet Fitness Cari Uang? 7.000 Anggota per Gym",
               "summary": "Planet Fitness punya sekitar 20,8 juta anggota di 2.896 gym: sekitar 7.000 per gym. Sebuah studi terkenal menemukan anggota bulanan membayar lebih dari 17 dolar per kunjungan."},
        "de": {"title": "Wie verdient Planet Fitness Geld? 7.000 Mitglieder pro Studio",
               "summary": "Planet Fitness hat rund 20,8 Millionen Mitglieder in 2.896 Studios, etwa 7.000 pro Studio. Eine bekannte Studie zeigt: Monatsmitglieder zahlten über 17 Dollar pro Besuch."},
        "fr": {"title": "Comment Planet Fitness gagne de l'argent ? 7 000 membres par salle",
               "summary": "Planet Fitness compte environ 20,8 millions de membres dans 2 896 salles, soit 7 000 par salle. Une étude célèbre montre que les abonnés mensuels payaient plus de 17 dollars par visite."},
    },
    "thumbnail": {"big": f"{per_club:,.0f}", "line": "Members per gym", "color": "gold",
                  "photo": {"file": "assets/photos/planet_fitness_storefront.jpg", "focus": [0.45, 0.45]}},
    "scenes": [
        # hook: payoff number on frame 0 + open loop
        {"say": "About seven thousand members per Planet Fitness. How do they all fit?",
         "visual": {"type": "photo", "file": "assets/photos/planet_fitness_storefront.jpg", "focus": [0.45, 0.45],
                    "value": f"{per_club:,.0f}", "label": "members per club, end of 2025 (average)", "color": "gold"}},
        {"say": "Twenty point eight million members, nearly twenty nine hundred clubs.",
         "visual": {"type": "equation", "title": "Planet Fitness, end of 2025",
                    "lines": [{"text": f"{MEMBERS / 1e6:.1f}M members", "color": "text", "size": 100},
                              {"text": f"÷ {CLUBS:,} clubs", "color": "text", "size": 100},
                              {"text": f"≈ {per_club:,.0f} each", "color": "gold", "size": 120}]}},
        {"say": "Each club is typically twenty thousand square feet.",
         "visual": {"type": "stat", "value": f"{CLUB_SQFT:,}", "label": "square feet: a typical club",
                    "sub": "Planet Fitness 10-K", "color": "blue"}},
        {"say": "It works because they never all show up at once.",
         "visual": {"type": "pair", "title": "The gym's math",
                    "left": {"label": "Members", "sub": "thousands", "color": "slate"},
                    "right": {"label": "In the gym", "sub": "a fraction", "color": "green"}}},
        # mid-video re-hook
        {"say": "The catch: a famous study tracked visits at three pricey American gyms.",
         "visual": {"type": "photo", "file": "assets/photos/gym_empty_machines.jpg", "focus": [0.5, 0.5],
                    "label": f"{STUDY_MEMBERS:,} members, 3 U.S. gyms, 1997–2001"}},
        {"say": "Monthly members paid over seventeen dollars a visit. A ten-visit pass: ten.",
         "visual": {"type": "compare", "title": "Cost per visit (study)", "format": "usd",
                    "left": {"label": "Monthly plan", "value": PRICE_PER_VISIT, "color": "red"},
                    "right": {"label": "10-visit pass", "value": PASS_PER_VISIT, "color": "green"}}},
        {"say": "Eighty percent would've saved just paying per visit.",
         "visual": {"type": "stat", "value": f"{SHARE_WOULD_SAVE}%", "label": "would have saved paying per visit",
                    "sub": "DellaVigna & Malmendier, 2006", "color": "red"}},
        {"say": "It also earns royalties and equipment sales from franchise owners.",
         "visual": {"type": "bars", "title": "Planet Fitness revenue, 2025", "format": "usd",
                    "items": [{"label": "Own gyms", "value": round(REV["own_clubs"], -6), "color": "blue"},
                              {"label": "Franchise", "value": round(REV["franchise"], -6), "color": "green"},
                              {"label": "Equipment", "value": round(REV["equipment"], -6), "color": "gold"}]}},
        {"say": "The lesson: fee divided by visits is your real price.",
         "visual": {"type": "equation", "title": "The lesson",
                    "lines": [{"text": "Monthly fee ÷ visits", "color": "text", "size": 90},
                              {"text": "= your real price", "color": "gold", "size": 110}]}},
        # loop line: runs back into "About seven thousand members per Planet Fitness. How do they all fit?"
        {"say": "Skipping the gym? You're why seven thousand members fit.",
         "visual": {"type": "cta", "lines": ["Fee ÷ visits.", "Check yours."], "sub": "Follow for daily money lessons"}},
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

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "059_gyms_business.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
