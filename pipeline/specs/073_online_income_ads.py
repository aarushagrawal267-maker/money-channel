"""Video 073 (global/USD): why "make $10K a month online" ads mislead (survivorship bias + FTC data). Pillar: Earn More.
No individuals or companies named."""
import json, os

# ---------------------------------------------------------------- sourced facts (checked 2026-12-02)
# FTC Business Blog, "FTC staff report analyzes 70 MLM income disclosure statements" (Sept 4, 2024) and the staff
# report "Multi-Level Marketing Income Disclosure Statements" (Aug 2024): "an analysis of 70 publicly available income
# disclosure statements"; "most participants made $1,000 or less per year" ("less than $84 dollars per month", and
# that may not account for expenses); "In at least 17 MLMs, most participants didn't make any money at all";
# statements emphasize "the high dollar amounts made by a relatively small number of MLM participants".
# (Staff report: views of FTC staff, not necessarily of the Commission.)
STATEMENTS = 70
MOST_EARN_AT_MOST_YR = 1_000
MLMS_MOST_ZERO = 17
# FTC press release, "New FTC Data Show a Big Jump in Reported Losses to Fraud to $12.5 Billion in 2024"
# (Mar 10, 2025): "business and job opportunities, where reported losses totaled $750.6 million" (2024).
BIZOP_LOSSES_2024 = 750.6e6

# ---------------------------------------------------------------- checks behind spoken / shown claims
AD_MONTH = 10_000                                   # the ad's promise (illustration)
assert AD_MONTH * 12 == 120_000                     # compare bar: the ad = $120K a year
per_month = MOST_EARN_AT_MOST_YR / 12
assert 83 < per_month < 84                          # "under eighty-four dollars a month" (FTC: "less than $84")
assert AD_MONTH * 12 / MOST_EARN_AT_MOST_YR == 120  # the ad promises 120x what most participants made
assert round(BIZOP_LOSSES_2024 / 1e6) == 751 and BIZOP_LOSSES_2024 > 750e6   # "over seven hundred fifty million"
print(f"${per_month:.2f}/month; ad = {AD_MONTH * 12 / MOST_EARN_AT_MOST_YR:.0f}x")

spec = {
    "id": "073_online_income_ads", "hook": "Can you make $10K a month online?",
    "currency": "usd", "voice": "af_heart", "speed": 1.05,
    "badge": "EARN MORE",
    "disclaimer": "Sources: FTC staff report (2024), FTC Consumer Sentinel · see description",
    "title": "Make $10K a Month Online? What FTC Data Shows",
    "description": (
        "Do those make $10K a month online ads tell the truth? When FTC staff analyzed 70 income disclosure "
        "statements from multi-level marketing companies, most participants made $1,000 or less a year: under $84 a "
        "month, before expenses. In at least 17 of them, most people made nothing at all. The ads show the few who "
        "won (survivorship bias), not everyone who tried.\n\n"
        "The $10,000-a-month figure is the typical ad's promise, not a statistic. The FTC data covers MLMs, one common "
        "kind of income pitch; other online money schemes publish even less data. Before you pay for any income "
        "opportunity, ask for the median earnings after expenses. Not financial advice.\n\n"
        "Sources: FTC Business Blog, FTC staff report analyzes 70 MLM income disclosure statements (Sept 4, 2024) "
        "and the FTC staff report on MLM income disclosure statements (2024); FTC press release, New FTC Data Show a "
        "Big Jump in Reported Losses to Fraud to $12.5 Billion in 2024 (Mar 10, 2025): $750.6 million reported lost "
        "to business and job opportunities in 2024.\n\n"
        "#makemoneyonline #sidehustle #scams #personalfinance #moneytips"
    ),
    "tags": ["make money online", "make 10k a month online", "online income scams", "mlm income",
             "survivorship bias", "side hustle", "get rich quick scams", "ftc", "personal finance"],
    "localizations": {
        "es": {"title": "¿Ganar $10.000 al mes online? Lo que muestran los datos",
               "summary": "La FTC analizó 70 informes de ingresos de empresas de marketing multinivel: la mayoría de participantes ganó 1.000 dólares al año o menos, menos de 84 al mes antes de gastos. Por qué los anuncios solo muestran a los ganadores."},
        "pt": {"title": "Ganhar US$ 10 mil por mês online? O que os dados mostram",
               "summary": "A FTC analisou 70 relatórios de renda de empresas de marketing multinível: a maioria dos participantes ganhou US$ 1.000 por ano ou menos, menos de US$ 84 por mês antes das despesas. Por que os anúncios só mostram os vencedores."},
        "hi": {"title": "ऑनलाइन $10K महीना? FTC के आंकड़े क्या कहते हैं",
               "summary": "FTC स्टाफ़ ने MLM कंपनियों के 70 इनकम स्टेटमेंट देखे: ज़्यादातर लोगों ने साल में $1,000 या उससे कम कमाए, यानी ख़र्च से पहले महीने के $84 से भी कम। विज्ञापन सिर्फ़ जीतने वालों को क्यों दिखाते हैं।"},
        "id": {"title": "Hasilkan $10 Ribu Sebulan Online? Ini Kata Data FTC",
               "summary": "Staf FTC menganalisis 70 laporan pendapatan perusahaan MLM: sebagian besar peserta menghasilkan 1.000 dolar setahun atau kurang, di bawah 84 dolar sebulan sebelum biaya. Kenapa iklan hanya menunjukkan pemenangnya."},
        "de": {"title": "10.000 $ im Monat online? Was die FTC-Daten zeigen",
               "summary": "FTC-Mitarbeiter werteten 70 Einkommensberichte von MLM-Firmen aus: Die meisten Teilnehmer verdienten 1.000 Dollar im Jahr oder weniger, unter 84 Dollar im Monat vor Kosten. Warum Werbung nur die Gewinner zeigt."},
        "fr": {"title": "10 000 $ par mois en ligne ? Ce que montrent les données",
               "summary": "Le personnel de la FTC a analysé 70 déclarations de revenus de sociétés de marketing de réseau : la plupart des participants ont gagné 1 000 dollars par an ou moins, moins de 84 par mois avant frais. Pourquoi les pubs ne montrent que les gagnants."},
    },
    "thumbnail": {"big": "<$84", "line": "What most made a month", "color": "red",
                  "photo": {"file": "assets/photos/supercar_orange_parked.jpg", "focus": [0.5, 0.55]}},
    "scenes": [
        # hook: the payoff contrast on frame 0 + open loop (why do the ads look so real?)
        {"say": "Ten thousand a month? Regulators found most M-L-M participants made under eighty-four.",
         "visual": {"type": "photo", "file": "assets/photos/supercar_orange_parked.jpg", "focus": [0.5, 0.55],
                    "value": "<$84", "label": "a month, most MLM participants (FTC staff)", "color": "red"}},
        {"say": "F-T-C staff studied seventy income reports from multi-level marketing companies.",
         "visual": {"type": "stat", "value": str(STATEMENTS), "label": "MLM income disclosure statements",
                    "sub": "FTC staff report, 2024", "color": "gold"}},
        {"say": "Most participants made a thousand dollars a year or less.",
         "visual": {"type": "compare", "title": "A year", "format": "usd",
                    "left": {"label": "The ad", "value": AD_MONTH * 12, "color": "gold"},
                    "right": {"label": "Most made ≤", "value": MOST_EARN_AT_MOST_YR, "color": "red"}}},
        {"say": "Under eighty-four dollars a month, before expenses.",
         "visual": {"type": "equation", "title": "Per month",
                    "lines": [{"text": f"${MOST_EARN_AT_MOST_YR:,} ÷ 12", "color": "text", "size": 110},
                              {"text": f"= ${per_month:.2f}", "color": "red", "size": 130},
                              {"text": "before expenses", "color": "muted", "size": 72}]}},
        {"say": "In at least seventeen of them, most people made nothing at all.",
         "visual": {"type": "photo", "file": "assets/photos/freelancer_laptop_sunset.jpg", "focus": [0.6, 0.5],
                    "value": "$0", "label": "most participants, in at least 17 MLMs", "color": "red"}},
        # mid-video re-hook
        {"say": "So why do the ads look real? Survivorship bias.",
         "visual": {"type": "pair", "title": "Survivorship bias",
                    "left": {"label": "Winners", "sub": "post the ads", "color": "gold"},
                    "right": {"label": "Everyone else", "sub": "stays quiet", "color": "slate"}}},
        {"say": "You see the winner on the beach, not everyone who quit.",
         "visual": {"type": "photo", "file": "assets/photos/beach_hammock_palms.jpg", "focus": [0.5, 0.5],
                    "title": "What the ads show", "label": "One winner. Not everyone who tried."}},
        {"say": "Reported losses to job and business opportunity scams: over seven hundred fifty million.",
         "visual": {"type": "stat", "value": f"${BIZOP_LOSSES_2024 / 1e6:.1f}M", "label": "reported lost in 2024",
                    "sub": "business & job opportunities (FTC)", "color": "red"}},
        {"say": "The test: ask for the median income, after expenses.",
         "visual": {"type": "equation", "title": "The test",
                    "lines": [{"text": "Ask for the", "color": "text", "size": 90},
                              {"text": "median income,", "color": "gold", "size": 110},
                              {"text": "after expenses.", "color": "gold", "size": 110}]}},
        # loop line: runs back into "Ten thousand a month?..."
        {"say": "Because the ten thousand is the exception, not the rule.",
         "visual": {"type": "cta", "lines": ["The exception,", "not the rule."], "sub": "Follow for daily money lessons"}},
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

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "073_online_income_ads.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
