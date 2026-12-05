"""Video 057 (India story for a global viewer): how the IPL makes billions: media rights, title sponsorship and
what teams are now worth. Pillar: Business Breakdowns."""
import json, os

CRORE = 1e7
# ---------------------------------------------------------------- sourced facts
# BCCI media advisory, June 15, 2022 ("BCCI announces the successful bidders for acquiring the media rights for the
# IPL seasons 2023-2027"): "cumulative INR 48,390.32 crores" for seasons 2023 to 2027 (TV + digital packages).
MEDIA_2023_27 = 48390.32 * CRORE
SEASONS = 5
# ESPNcricinfo, "196%, 2, $950m - the key numbers from a record-breaking IPL rights auction" (June 2022):
# about INR 48,390.5 crore = "US$ 6.2 billion approx" (at the 2022 exchange rate); "2.96 times" the previous
# (2018-22) deal of INR 16,347.5 crore.
MEDIA_USD = 6.2e9
MEDIA_2018_22 = 16347.5 * CRORE
# BCCI / IPL media advisory, Jan 20, 2024 ("Tata Group secures title sponsorship rights for IPL 2024-28"):
# INR 2,500 crore for five seasons; Reuters (Jan 20, 2024): "$300 million".
TITLE_2024_28 = 2500 * CRORE
TITLE_USD = 300e6
# United Spirits (Diageo's Indian unit) stock-exchange filing, Mar 24, 2026, as reported by ThePrint, Outlook Business
# and Sportcal (Mar 24-25, 2026): sale of 100% of Royal Challengers Sports Pvt Ltd (RCB's IPL + WPL teams) to a
# consortium of Aditya Birla Group, Times of India Group, Bolt Ventures and Blackstone for Rs 16,660 crore
# ($1.78 billion); subject to approvals (BCCI). We say "a deal valued" the team, not that the sale has closed.
RCB_DEAL = 16660 * CRORE
RCB_USD = 1.78e9
# BCCI media advisory, Oct 25, 2021: two new teams, RPSG Ventures - Lucknow for "INR 7090 crores" (description only).
LUCKNOW_2021 = 7090 * CRORE
# Teams' share: ESPNcricinfo (2018) reported that franchises receive 50% of the BCCI's central rights income
# (45% fixed + 5% by league position) for the 2018-22 cycle. Not shown as a number (current split not published).

# ---------------------------------------------------------------- checks behind spoken / shown claims
assert MEDIA_USD > 6e9 and round(MEDIA_USD / 1e9, 1) == 6.2          # "over six billion dollars"
assert 75 < MEDIA_2023_27 / MEDIA_USD < 82                            # implied ~78 Rs/$ (June 2022 rate)
assert round(MEDIA_2023_27 / CRORE) == 48390                          # "₹48,390 Cr"
ratio = MEDIA_2023_27 / MEDIA_2018_22
assert 2.9 < ratio < 3                                                 # "almost three times"
assert TITLE_2024_28 / CRORE == 2500 and SEASONS == 5                 # "two thousand five hundred crore ... five years"
assert 80 < TITLE_2024_28 / TITLE_USD < 86                            # implied ~83 Rs/$ (Jan 2024)
assert round(RCB_USD / 1e9, 1) == 1.8                                 # "about one point eight billion dollars"
assert 88 < RCB_DEAL / RCB_USD < 98                                   # implied ~94 Rs/$ (Mar 2026)
assert RCB_DEAL > 2 * LUCKNOW_2021                                    # description: more than twice the 2021 record
print(f"media ₹{MEDIA_2023_27/CRORE:,.0f} Cr ≈ ${MEDIA_USD/1e9}B, {ratio:.2f}x last cycle; "
      f"title ₹{TITLE_2024_28/CRORE:,.0f} Cr ≈ ${TITLE_USD/1e6:.0f}M; RCB ₹{RCB_DEAL/CRORE:,.0f} Cr ≈ ${RCB_USD/1e9}B")

spec = {
    "id": "057_ipl_money", "hook": "How does the IPL make billions?",
    "currency": "inr", "voice": "af_heart", "speed": 1.05,
    "badge": "INDIA STORY",
    "disclaimer": "Sources: BCCI, United Spirits, ESPNcricinfo · $ at rates of each deal",
    "title": "How Does the IPL Make Money? The $6.2 Billion Answer",
    "description": (
        "How does the IPL make money? Mostly by selling the right to show it. TV and streaming companies agreed to "
        "pay ₹48,390 crore (about $6.2 billion) for five IPL seasons, 2023-2027, almost three times the previous deal. "
        "Tata pays ₹2,500 crore (about $300 million) for five years as title sponsor, and in March 2026 a deal valued "
        "Royal Challengers Bengaluru at ₹16,660 crore (about $1.78 billion).\n\n"
        "How it flows: the BCCI sells the central rights; teams get a share of that money (reported as 50% of central "
        "rights income in the 2018-22 cycle), plus their own sponsors and tickets. For comparison, a brand-new "
        "Lucknow team cost ₹7,090 crore in 2021. Dollar figures use the exchange rate at the time of each deal. The "
        "RCB sale was announced subject to approvals.\n\n"
        "Sources: BCCI media advisories (June 15, 2022; Oct 25, 2021); BCCI/IPL release on Tata title sponsorship "
        "(Jan 20, 2024) and Reuters (Jan 20, 2024); ESPNcricinfo on the 2023-27 rights auction (June 2022) and "
        "franchise revenue share (2018); United Spirits filing (Mar 24, 2026) as reported by ThePrint, Outlook "
        "Business and Sportcal. 1 crore = 10 million. Not financial advice.\n\n"
        "#ipl #cricket #india #business #sportsbusiness"
    ),
    "tags": ["ipl", "how ipl makes money", "ipl media rights", "ipl business model", "bcci", "ipl title sponsor",
             "rcb sale", "cricket business", "india story", "sports business"],
    "localizations": {
        "es": {"title": "¿Cómo gana dinero la IPL? La respuesta de $6.200 millones",
               "summary": "La liga india de críquet IPL vendió sus derechos de TV y streaming 2023-2027 por ₹48.390 crore (unos 6.200 millones de dólares), casi el triple que antes. Patrocinio, equipos y por qué valen tanto."},
        "pt": {"title": "Como a IPL ganha dinheiro? A resposta de US$ 6,2 bilhões",
               "summary": "A liga indiana de críquete IPL vendeu seus direitos de TV e streaming 2023-2027 por ₹48.390 crore (cerca de US$ 6,2 bilhões), quase o triplo do contrato anterior. Patrocínio, times e por que valem tanto."},
        "hi": {"title": "IPL पैसे कैसे कमाता है? $6.2 अरब का जवाब",
               "summary": "IPL के 2023-2027 के टीवी और स्ट्रीमिंग अधिकार ₹48,390 करोड़ (लगभग 6.2 अरब डॉलर) में बिके, पिछली डील से लगभग तीन गुना। टाइटल स्पॉन्सरशिप, टीमें और उनकी कीमत इतनी क्यों है।"},
        "id": {"title": "Bagaimana IPL Menghasilkan Uang? Jawaban $6,2 Miliar",
               "summary": "Liga kriket India IPL menjual hak siar TV dan streaming 2023-2027 seharga ₹48.390 crore (sekitar 6,2 miliar dolar), hampir tiga kali kontrak sebelumnya. Sponsor, tim, dan kenapa nilainya begitu besar."},
        "de": {"title": "Wie verdient die IPL Geld? Die 6,2-Milliarden-Dollar-Antwort",
               "summary": "Die indische Cricket-Liga IPL verkaufte ihre TV- und Streamingrechte 2023-2027 für ₹48.390 Crore (rund 6,2 Mrd. Dollar), fast dreimal so viel wie zuvor. Sponsoring, Teams und warum sie so viel wert sind."},
        "fr": {"title": "Comment l'IPL gagne-t-elle de l'argent ? 6,2 milliards $",
               "summary": "La ligue indienne de cricket IPL a vendu ses droits TV et streaming 2023-2027 pour ₹48 390 crore (environ 6,2 milliards de dollars), près du triple du contrat précédent. Sponsors, équipes et leur valeur."},
    },
    "thumbnail": {"big": f"${MEDIA_USD / 1e9:.1f}B", "line": "Just to show cricket", "color": "gold",
                  "photo": {"file": "assets/photos/ipl_stadium_floodlights.jpg", "focus": [0.5, 0.5]}},
    "scenes": [
        # hook: payoff number on frame 0 + open loop ("who pays that?")
        {"say": "Over six billion dollars, just to show five seasons of IPL cricket.",
         "visual": {"type": "photo", "file": "assets/photos/ipl_stadium_floodlights.jpg", "focus": [0.5, 0.5],
                    "value": f"${MEDIA_USD / 1e9:.1f}B", "label": "IPL TV + streaming rights, 2023–27", "color": "gold"}},
        {"say": "That's forty-eight thousand crore rupees, almost three times the previous deal.",
         "visual": {"type": "bars", "title": "IPL media rights, 5 seasons", "format": "inr",
                    "items": [{"label": "2018–22", "value": round(MEDIA_2018_22 / CRORE) * CRORE, "color": "slate"},
                              {"label": "2023–27", "value": round(MEDIA_2023_27 / CRORE) * CRORE, "color": "gold"}]}},
        {"say": "Why? Huge crowds watch, and advertisers pay to reach them.",
         "visual": {"type": "pair", "title": "Who really pays",
                    "left": {"label": "Viewers", "sub": "watch", "color": "green"},
                    "right": {"label": "Advertisers", "sub": "pay to reach them", "color": "gold"}}},
        {"say": "Then Tata pays two thousand five hundred crore for five years of naming rights.",
         "visual": {"type": "equation", "title": "Title sponsor, 2024–28",
                    "lines": [{"text": "TATA IPL", "color": "text", "size": 120},
                              {"text": f"₹{TITLE_2024_28 / CRORE:,.0f} Cr", "color": "gold", "size": 120},
                              {"text": f"≈ ${TITLE_USD / 1e6:.0f}M", "color": "muted", "size": 84}]}},
        # mid-video re-hook
        {"say": "But here's the twist: that money goes to the cricket board first.",
         "visual": {"type": "pair", "title": "The twist",
                    "left": {"label": "BCCI", "sub": "sells the rights", "color": "blue"},
                    "right": {"label": "Teams", "sub": "get a share", "color": "green"}}},
        {"say": "Teams get a share, plus their own sponsors and ticket sales.",
         "visual": {"type": "equation", "title": "A team's income",
                    "lines": [{"text": "Share of TV money", "color": "gold", "size": 84},
                              {"text": "+ own sponsors", "color": "text", "size": 84},
                              {"text": "+ tickets", "color": "text", "size": 84}]}},
        {"say": "In March, a deal valued Bengaluru's team at about one point eight billion dollars.",
         "visual": {"type": "photo", "file": "assets/photos/cricket_fans_india_flags.jpg", "focus": [0.5, 0.5],
                    "value": f"${RCB_USD / 1e9:.2f}B", "label": "RCB sale deal, March 2026 (₹16,660 Cr)", "color": "gold"}},
        {"say": "The lesson: own what millions want to watch, and sell access to it.",
         "visual": {"type": "equation", "title": "The lesson",
                    "lines": [{"text": "Own what millions watch.", "color": "text", "size": 76},
                              {"text": "Sell access to it.", "color": "gold", "size": 96}]}},
        # loop line: runs back into "Over six billion dollars, just to show..."
        {"say": "That's how a cricket league gets paid",
         "visual": {"type": "cta", "lines": ["Sell attention.", "Not just cricket."], "sub": "Follow for daily money lessons"}},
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

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "057_ipl_money.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
