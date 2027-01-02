"""Writes films/L045_car_true_cost/meta.json from facts.py and the timing, and measures the description as pipeline/upload.py
builds it (photo credits + chapters added).  python3 make_meta45.py [timing.json]
(default: the film's audio/timing.json, else the estimated scratch copy). Re-run after any timing change (it keeps meta.json's
lead / tail / thumb_t)."""
import contextlib, io, json, pathlib, re, sys
ROOT = pathlib.Path("/home/user/money-channel")
P = ROOT / "films" / "L045_car_true_cost"
sys.path.insert(0, str(P))
with contextlib.redirect_stdout(io.StringIO()):
    import facts as F
meta_old = json.load(open(P / "meta.json"))
TITLE = F.TITLE_IDEA                       # "How Much Does a New Car Really Cost? $1,072 a Month"
assert TITLE == "How Much Does a New Car Really Cost? $1,072 a Month" and len(TITLE) <= 60
for short in ("How Much Value Does a New Car Lose? About $14,000", "Car Loan Math: 72 vs 48 Months on a $35,000 Car",
              "Underwater on Your Car Loan? 29.1% of Trade-Ins Are"):
    assert TITLE != short
SRC = [
    "AAA, AAA: New Vehicle Ownership Costs Hit $12,863 Annually (15 Sep 2026): https://newsroom.aaa.com/2026/09/aaa-new-vehicle-ownership-costs-hit-12863-annually/",
    "AAA, Your Driving Costs 2026 fact sheet: https://newsroom.aaa.com/wp-content/uploads/2026/09/AAA_YDC-Fact-Sheet_2026.pdf",
    "AAA, Your Driving Costs 2026 brochure: https://newsroom.aaa.com/wp-content/uploads/2026/09/8-YDC-Brochure_2026-1.pdf",
    "Cox Automotive / Kelley Blue Book, November 2026 ATP report (9 Dec 2026): https://www.coxautoinc.com/insights-hub/nov-2026-atp-report/",
    "Kelley Blue Book, December 2019 ATP (3 Jan 2020): https://mediaroom.kbb.com/2020-01-03-Average-New-Vehicle-Prices-Up-Nearly-2-Year-Over-Year-in-December-2019-According-to-Kelley-Blue-Book",
    "Kelley Blue Book, December 2021 ATP (11 Jan 2022): https://mediaroom.kbb.com/2022-01-11-Strong-Luxury-Vehicle-Sales-in-December-2021-Drive-Average-New-Vehicle-Prices-Further-into-Record-Territory,-According-to-Kelley-Blue-Book",
    "Cox Automotive, used-vehicle inventory, November 2026 (11 Dec 2026): https://www.coxautoinc.com/insights/used-vehicle-inventory-november-2026/",
    "Kelley Blue Book, Car Depreciation (read 1 Jan 2027): https://www.kbb.com/car-depreciation/",
    "iSeeCars, cars that hold their value study (Mar 2026): https://www.iseecars.com/cars-that-hold-their-value-study",
    "Experian, State of the Automotive Finance Market Q3 2026: https://www.experian.com/content/dam/noindex/na/us/automotive/finance-trends/2026/experian-safm-q3-2026.pdf",
    "Experian press release (3 Dec 2026): https://www.experianplc.com/newsroom/press-releases/2026/car-segment-gains-ground-in-new-vehicle-financing-in-q3-2026--ac",
    "US Bureau of Labor Statistics, Consumer Expenditures 2025 (29 Oct 2026): https://www.bls.gov/news.release/cesan.nr0.htm",
    "US Bureau of Labor Statistics, CPI-U all items (Nov 2026): https://data.bls.gov/timeseries/CUUR0000SA0",
    "US Energy Information Administration, regular gasoline retail prices (release 29 Dec 2026): https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=EMM_EPMR_PTE_NUS_DPG&f=M",
    "US Census Bureau, Commuting at a Glance, ACS 2025 1-year: https://www.census.gov/topics/employment/commuting/guidance/acs-1yr.html",
]
DESC = (
    "How much does a new car really cost per month? The number most people shop by is the loan payment: $773 a month on "
    "average for a new car (Experian, Q3 2026, released 3 Dec 2026). AAA puts the full cost of owning and running an average "
    "new car at $12,863 a year, or $1,071.92 a month (Your Driving Costs 2026, released 15 Sep 2026). Two different measures, "
    "never added together: the payment repays a loan; AAA's cost counts depreciation, fuel, insurance, maintenance, loan "
    "interest, license and taxes. The biggest part, depreciation ($4,422 a year in AAA's study), never arrives as a bill.\n\n"
    "AAA's assumptions: a new car, 5 years and 75,000 miles (15,000 a year), 34 top-selling models in 7 categories, "
    "full-coverage insurance for a driver under 65 with 6+ years' experience and no accidents in a suburb or city, a 5-year "
    "loan with 15% down at the national average rate, national-average taxes and fees, regular gas at $4.152 a gallon. AAA's "
    "range: $9,259 (small sedan) to $16,449 (half-ton pickup) a year; $10,992 at 10,000 miles a year, $14,799 at 20,000. "
    "Actual costs vary.\n\n"
    "Price of entry: Kelley Blue Book's average transaction price was $51,091 in Nov 2026 (as first published 9 Dec 2026; "
    "KBB revises monthly), $38,948 in Dec 2019 and $47,077 in Dec 2021 (as first published). Used: average listing (asking) "
    "price $26,955, Nov 2026 (Cox Automotive, 11 Dec 2026).\n\n"
    "Illustrations (assumptions, not forecasts): the loan table uses Experian's average new loan, $43,898 at 6.36% (Q3 2026), "
    "the same rate for every term, no fees or taxes financed; real rates vary. Used vs new: a 3-year-old car at 61% of AAA's "
    "average sticker price ($39,376), value after year 5 falling at KBB's year-5 pace, Experian's average used rate 11.16% on "
    "a 5-year loan with 15% down, insurance, fees and fuel held equal, repairs at 1x, 1.5x and 2x AAA's new-car rate. "
    "Set-aside sums at assumed 0% and 4% a year. 20/4/10 is a commonly cited rule of thumb (versions differ), compared with "
    "the mean household pre-tax income (BLS, 2025).\n\n"
    "Computed here: $1,072 = $12,863 / 12; 1.39x; 34%; prices in Nov 2026 dollars (CPI-U); the payment up 40% since Q3 2019; "
    "loan payments and interest; used-vs-new totals; set-aside sums.\n\n"
    "Sources (short): AAA Your Driving Costs 2026 (15 Sep 2026); Experian auto finance Q3 2026 (3 Dec 2026); Kelley Blue "
    "Book/Cox Automotive price reports (9 Dec 2026; 3 Jan 2020; 11 Jan 2022); Cox Automotive used inventory (11 Dec 2026); "
    "KBB depreciation table (read 1 Jan 2027); iSeeCars (Mar 2026); BLS CPI (Nov 2026) and Consumer Expenditures 2025 "
    "(29 Oct 2026); EIA gasoline prices (Nov 2026); US Census ACS 2025.\n\n"
    "US figures only. For education only. Not financial advice.\n\n"
    "#CarCosts #CarLoan #PersonalFinance #CarBuying #MoneyMath"
)
CHAPTERS = [("$773 vs $1,072: two different measures", 1), ("Three questions", 9),
            ("The price of entry, Dec 2019 to Nov 2026", 13), ("After inflation: level with 2019", 17),
            ("The payment then and now, and used prices", 20), ("The whole bill: AAA's six parts", 24),
            ("By car type, miles and fuel", 33), ("The cost with no bill: depreciation", 38),
            ("The loan: 48, 72 or 84 months", 48), ("Where it sits in a household budget", 62),
            ("Used or new: an illustration", 66), ("Honest limits", 72), ("A cost gap, set aside (illustration)", 77),
            ("20/4/10 and questions worth asking", 80), ("Back to $773 and $1,072", 90)]
LOC = {
    "es": dict(title="¿Cuánto cuesta de verdad un auto nuevo? $1,072 al mes",
               summary="El pago mensual medio de un préstamo para auto nuevo en EE. UU. fue de $773 (Experian, T3 2026). AAA "
                       "calcula el costo total de tener y usar un auto nuevo promedio en $12,863 al año, $1,072 al mes (estudio "
                       "2026: 5 años, 75,000 millas). Son dos medidas distintas, que no se suman. La parte más grande, la "
                       "depreciación, nunca llega como factura. Datos de EE. UU. Solo con fines educativos; no es "
                       "asesoramiento financiero."),
    "pt": dict(title="Quanto custa de verdade um carro novo? US$1.072 por mês",
               summary="A parcela média de um financiamento de carro novo nos EUA foi de US$773 (Experian, 3º tri 2026). A AAA "
                       "calcula o custo total de ter e usar um carro novo médio em US$12.863 por ano, US$1.072 por mês "
                       "(estudo 2026: 5 anos, 75 mil milhas). São duas medidas diferentes, que não se somam. A maior parte, a "
                       "depreciação, nunca chega como conta. Dados dos EUA. Apenas educativo; não é aconselhamento financeiro."),
    "hi": dict(title="नई कार असल में कितने की पड़ती है? $1,072 हर महीने",
               summary="अमेरिका में नई कार के लोन की औसत मासिक किस्त $773 थी (Experian, Q3 2026)। AAA के 2026 अध्ययन के "
                       "अनुसार एक औसत नई कार रखने और चलाने का पूरा ख़र्च $12,863 सालाना, यानी $1,072 महीना है (5 साल, 75,000 "
                       "मील)। ये दो अलग पैमाने हैं, इन्हें जोड़ा नहीं जाता। सबसे बड़ा हिस्सा, मूल्यह्रास, कभी बिल बनकर नहीं आता। "
                       "अमेरिकी आँकड़े। सिर्फ़ शिक्षा के लिए; यह वित्तीय सलाह नहीं है।"),
    "id": dict(title="Berapa Biaya Asli Mobil Baru? $1.072 per Bulan",
               summary="Cicilan bulanan rata-rata kredit mobil baru di AS adalah $773 (Experian, K3 2026). AAA menghitung biaya "
                       "penuh memiliki dan memakai mobil baru rata-rata $12.863 per tahun, $1.072 per bulan (studi 2026: 5 "
                       "tahun, 75.000 mil). Dua ukuran berbeda yang tidak dijumlahkan. Bagian terbesar, penyusutan, tidak "
                       "pernah datang sebagai tagihan. Data AS. Hanya untuk edukasi; bukan nasihat keuangan."),
    "de": dict(title="Was kostet ein Neuwagen wirklich? 1.072 $ im Monat",
               summary="Die durchschnittliche Monatsrate für einen Neuwagenkredit in den USA lag bei 773 $ (Experian, Q3 2026). "
                       "AAA beziffert die vollen Kosten für Besitz und Betrieb eines durchschnittlichen Neuwagens auf 12.863 $ "
                       "im Jahr, 1.072 $ im Monat (Studie 2026: 5 Jahre, 75.000 Meilen). Zwei verschiedene Maße, die nicht "
                       "addiert werden. Der größte Teil, der Wertverlust, kommt nie als Rechnung. US-Daten. Nur zur Bildung; "
                       "keine Finanzberatung."),
    "fr": dict(title="Combien coûte vraiment une voiture neuve ? 1 072 $ par mois",
               summary="La mensualité moyenne d'un crédit auto neuf aux États-Unis était de 773 $ (Experian, T3 2026). AAA "
                       "estime le coût complet de possession et d'usage d'une voiture neuve moyenne à 12 863 $ par an, soit "
                       "1 072 $ par mois (étude 2026 : 5 ans, 75 000 miles). Deux mesures différentes, qu'on n'additionne pas. "
                       "La plus grosse part, la dépréciation, n'arrive jamais sous forme de facture. Données américaines. À but "
                       "éducatif ; pas un conseil financier."),
}
TAGS = ["how much does a new car really cost", "true cost of owning a car", "car ownership cost", "cost of owning a car per month",
        "aaa your driving costs", "car depreciation", "car loan math", "average car payment", "car loan term", "72 month car loan",
        "84 month car loan", "used vs new car", "car budget", "personal finance", "money math"]
seg_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else P / "audio" / "timing.json"
if not seg_path.exists():
    seg_path = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L045/est/audio/timing.json")
tim = json.load(open(seg_path))
seg = {s["id"]: s for s in tim["segments"]}
es0 = round(tim["total_duration"] - 16.0, 3)
meta = {
    "id": "L045_car_true_cost", "format": "long", "pillar": "financing_traps", "speed": 1.0, "engine": "chatterbox",
    "lead": meta_old.get("lead", 0.4), "tail": meta_old.get("tail", 3.0), "currency": "USD (nominal unless labelled)",
    "airs": "Wed 17 Feb 2027, 23:30 IST (= 2027-02-17T18:00:00Z, 1 PM US Eastern)",
    "title": TITLE, "title_alternates": list(F.TITLE_ALTERNATES),
    "description": DESC, "tags": TAGS, "localizations": LOC, "sources": SRC,
    "disclaimer": "For education only. Not financial advice.",
    "care": ("No advice as instructions (chapter VI asks questions). No brands, models, dealers, lenders, insurers or apps: "
             "category averages only; drawn cars are generic (no badge, grille or plate). No shaming. No politics (dates and "
             "figures only, no causes). AAA's $12,863 / $1,072 always with NEW CAR · 5 YEARS · 75,000 MILES and its range. "
             "AAA's MSRP ($39,376) and KBB's transaction price ($51,091) never summed. The payment ($773) and the cost ($1,072) "
             "never added. Depreciation as a spread of measures. Loan table, used vs new, set-aside and 20/4/10 are "
             "ILLUSTRATIONS with their assumptions. BLS vs AAA explained before compared. Nominal unless 'in Nov 2026 dollars'. "
             "Every 'today' figure dated on screen; KBB's and Cox's monthly prices dated and rounded in the voice (exact on "
             "screen, 'as first published'); the voice never says today / now / currently / this year / latest."),
    "photos": "See photos.json: no photograph in stage 1 (the film is drawn in code); leads for later stages listed.",
    "thumbnail": {"big": "$1,072 A MONTH", "line": "the payment: $773 · two different measures", "color": "orange", "photo": None,
                  "note": "the real thumbnail is the film's own hook frame at thumb_t (tools/film_thumb.py): station 1A with both "
                          "tapes landed ($773 white, $1,072 orange) on one tape measure, NEW CAR · 5 YEARS · 75,000 MILES. Stage 4 "
                          "chooses on the render and LOOKS at the png."},
    "thumb_t": meta_old.get("thumb_t", round(seg[5]["end"] - 0.3, 1)),
    "chapters": [{"title": t, "line": l} for (t, l) in CHAPTERS],
    "end_screen": {"start": es0, "end": round(es0 + 16.0, 3), "after_line": 89,
                   "note": "the last 16.0 s of the film (tail set by set_tail45.py so it starts at L(90) - 0.4): line 89's 3.0 s "
                           "gap_after is the turn onto U6 and the lift-off; lines 90-92 are all spoken over the end-screen "
                           "composition; from the end screen's start nothing enters the right 40 % and closing text stays left "
                           "of about 54 % (stage 4: chapters/finale.py, key figures about 56 px caps)"},
}
assert all(len(v["title"]) <= 60 for v in LOC.values()), [(k, len(v["title"])) for k, v in LOC.items()]
json.dump(meta, open(P / "meta.json", "w"), indent=1, ensure_ascii=False)
sys.path.insert(0, str(ROOT / "pipeline"))
import upload  # noqa: E402
photos = json.load(open(P / "photos.json"))["photos"]
spec = {"id": meta["id"], "title": meta["title"], "description": DESC, "tags": meta["tags"],
        "scenes": [{"visual": {"type": "photo", "file": ("assets/photos/" + p["asset"] + ".jpg")
                               if (ROOT / "assets" / "photos" / (p["asset"] + ".json")).exists()
                               else str((P / "assets" / "photos" / p["file"]).relative_to(ROOT))}} for p in photos]}
rows, starts = [], []
for i, (t, l) in enumerate(CHAPTERS):
    tt = 0 if i == 0 else int(seg[l]["start"])
    starts.append(tt)
    rows.append(f"{tt // 60}:{tt % 60:02d} {t}")
body = upload.build_body(spec, "\n".join(rows))
d = body["snippet"]["description"]
print("timing:", seg_path)
print("description bytes (before credits/chapters):", len(DESC.encode()), "| as uploaded (", len(photos), "photos):",
      len(d.encode()), "| title", len(meta["title"]), "| end screen", es0, "-", round(es0 + 16, 3), "of",
      tim["total_duration"], "| thumb_t", meta["thumb_t"])
print("loc titles:", {k: len(v["title"]) for k, v in LOC.items()})
lens = [b - a for a, b in zip(starts, starts[1:] + [int(tim["total_duration"])])]
print("\n".join(f"{r}   ({n} s)" for r, n in zip(rows, lens)))
assert min(lens) >= 11 and starts[0] == 0 and len(rows) >= 3, lens
assert not re.search(r"\b(now|today|current|currently|this year|latest)\b", DESC, re.I), "undated word in the description"
assert not re.search(r"\b(should|buy used|don't lease|refinance|pre-approved)\b", DESC, re.I), "advice words in the description"
assert "two different measures" in DESC.lower() and "US figures only. For education only. Not financial advice." in DESC
assert len(DESC.encode()) < 3600 and len(d.encode()) <= 4700
