"""Writes films/L040_amul/meta.json from facts.py and the timing, and measures the description as pipeline/upload.py
builds it (photo credits + chapters added).  python3 make_meta40.py [timing.json]
(default: the film's audio/timing.json, else the estimated scratch copy). Re-run after any timing change (it keeps
meta.json's lead / tail / thumb_t)."""
import contextlib, io, json, pathlib, sys
ROOT = pathlib.Path("/home/user/money-channel")
P = ROOT / "films" / "L040_amul"
sys.path.insert(0, str(P))
with contextlib.redirect_stdout(io.StringIO()):
    import facts as F
meta_old = json.load(open(P / "meta.json"))
TITLE = "How Did Amul Start? 250 Litres a Day to 3.1 Crore Litres"
assert len(TITLE) <= 60 and "Business Model" not in TITLE and "Litres" in TITLE.split("Crore")[-1]
assert F.FY26["litres_a_day"] / F.CRORE == 3.1 and F.START["litres_a_day"] == 250
SRC = [
    "Kaira District Co-operative Milk Producers' Union (Amul Dairy), History, Overview, plant-visit FAQ and leadership pages (read 31 Dec 2026): https://www.amuldairy.com/history.php",
    "amul.com, 'Our Legacy' and 'Our Co-operative' (undated; read 31 Dec 2026): https://amul.com/our-cooperative",
    "GCMMF statement on FY2025-26, 5 Apr 2026, via DeshGujarat: https://deshgujarat.com/2026/04/05/amul-brand-turnover-crosses-%E2%82%B91-lakh-crore-with-11-growth/ and Dairy Industries International, 7 Apr 2026",
    "GCMMF AGM statements 14 May 2015, 19 Jul 2022, 19 Aug 2023, 28 Sep 2024 (via DeshGujarat): https://deshgujarat.com/2023/08/19/amul-achieves-turnover-of-rs-72000-crores-making-it-the-largest-fmcg-brand-in-india/",
    "DeshGujarat, 'Amul Hikes Milk Prices by Up to ₹4 Per Litre', 11 Nov 2026 (GCMMF's 80% statement): https://deshgujarat.com/2026/11/11/amul-hikes-milk-prices-by-up-to-%e2%82%b94-per-litre/",
    "DeshGujarat, 'Amul hikes pay for milk producers by Rs. 20 per Kg fat', 2 Dec 2026: https://deshgujarat.com/2026/12/02/amul-hikes-pay-for-milk-producers-by-rs-20-per-kg-fat/",
    "NDDB: Cooperative Dairying Movement, The Anand Pattern, Operation Flood, Genesis, milk statistics: https://www.nddb.coop/about/genesis/flood",
    "PIB, 'Milk Production in India', 7 Sep 2022: https://pib.gov.in/FeaturesDeatils.aspx?NoteId=151137; PIB, National Milk Day, 25 Nov 2024 and 25 Nov 2025",
    "DD News, BAHS 2026, 26 Nov 2026 and DAHD year-end review, 16 Dec 2026: https://ddnews.gov.in/en/indias-milk-production-reaches-253-81-million-tonnes-retains-worlds-top-position/",
    "FAO, Gateway to dairy production and products, milk production: https://www.fao.org/dairy-production-products/production/milk-production/en",
    "V. Kurien, 'India's Milk Revolution', World Bank case study, May 2004: https://documents1.worldbank.org/curated/en/748851468771700148/pdf/308270IN0Milk01ion01see0also0307591.pdf",
    "World Bank OED, Precis 168, 'India's Dairy Revolution', 1998: https://documents.worldbank.org/curated/en/643881468750024505/text/1940277890Precis168.txt",
    "S. Narayanan, 'After the Flood', The India Forum, 2 Dec 2019: https://www.theindiaforum.in/article/after-flood",
    "UNI via OneIndia, 20 and 24 Mar 2006: https://www.oneindia.com/2006/03/20/milkman-of-india-dr-kurien-quits-as-gcmmf-chairman-1142844620.html",
    "World Bank WDI (India CPI, population, exchange rate), updated 16 Dec 2026: https://data.worldbank.org",
]
DESC = (
    "How did Amul start? In June 1948 a handful of farmers in two village societies in Kaira district sent about 250 "
    "litres of milk a day; in 2025-26 the federation behind Amul collected about 3.1 crore litres a day. This documentary "
    "tells the history of India's farmer-owned milk co-operative and explains how it works: the 1946 milk strike against "
    "the middlemen, the 1955 plant that turned surplus winter buffalo milk into powder and butter, the three-tier Anand "
    "pattern (village society, district union, state federation), Operation Flood and India's milk, Amul today with "
    "dated figures, and where the model falls short.\n\n"
    "Notes on the figures:\n"
    "- 'Today' figures are dated: GCMMF's own sales ₹73,450 crore, Amul brand over ₹1 lakh crore, 36 lakh farmers, about "
    "3.1 crore litres a day, 18 unions (FY2025-26, GCMMF statement, 5 Apr 2026); India's milk 253.81 million tonnes and "
    "492 g per person a day (BAHS 2026, released 26 Nov 2026); about 18,600 village societies (amul.com, read 31 Dec 2026).\n"
    "- The 80% is GCMMF's own statement (11 Nov 2026) that 80% of what consumers pay goes back to farmers, not an "
    "independent audit.\n"
    "- Different measures, never added together: litres (co-operative figures) vs tonnes (national statistics); milk "
    "available per person (production divided by population) vs what people drink; GCMMF's own sales vs the sales of "
    "everything sold under the Amul brand (GCMMF plus its member unions).\n"
    "- All ₹ figures nominal unless marked computed. Computed here: 1,24,000 times and 12.4 Olympic pools a day (31 "
    "million ÷ 250 litres; a pool is 50 x 25 x 2 m); 20 times in 1948; about 194 farmers and 1,700 litres a day per "
    "society (averages); about 12 times India's 1968-69 milk; GCMMF's sales about 15 times its 1973 level after inflation "
    "(India CPI, World Bank); about one litre in twenty of India's milk (approximate); +2.3% vs +11.6% (one union, one "
    "month, Dec 2026).\n"
    "- 'First in the world' for buffalo-milk powder is Amul's own claim. Cans and objects are drawn and generic; no logo, "
    "mascot or ad is shown.\n\n"
    "Sources (short): Amul Dairy (Kaira union) history, overview and leadership pages; amul.com (read 31 Dec 2026); "
    "GCMMF statements 5 Apr 2026 and 11 Nov 2026 and AGMs 2015-2024 (DeshGujarat, Dairy Industries International); "
    "DeshGujarat 2 Dec 2026; NDDB (Anand pattern, Operation Flood, statistics); PIB 7 Sep 2022, 25 Nov 2024, 25 Nov 2025; "
    "DD News 26 Nov and 16 Dec 2026 (BAHS 2026); FAO; V. Kurien, World Bank case study, May 2004; World Bank OED, 1998; "
    "S. Narayanan, The India Forum, 2 Dec 2019; UNI, 20 Mar 2006; World Bank WDI (16 Dec 2026).\n\n"
    "For education only. Amul is a co-operative, not a listed company.\n\n"
    "#Amul #AmulHistory #OperationFlood #WhiteRevolution #IndianBusiness"
)
CHAPTERS = [("How did Amul start?", 1), ("Three questions", 6), ("1945: Bombay's milk and the middlemen", 10),
            ("1946: the milk strike", 14), ("1948: 250 litres, then 5,000", 20), ("Too much winter milk", 24),
            ("1955: powder from buffalo milk", 30), ("The Anand pattern: who owns what", 39), ("Who runs it", 46),
            ("Operation Flood", 52), ("Paid for by gifted milk powder", 56), ("India's milk, then and now", 62),
            ("Amul today, with dates", 69), ("Does the money reach farmers?", 74), ("Why it worked", 78),
            ("Where it falls short", 80), ("Four lessons, and back to 1948", 89)]
LOC = {
    "es": dict(title="¿Cómo empezó Amul? De 250 litros al día a 3,1 crore",
               summary="La historia de Amul, la cooperativa lechera de India propiedad de sus ganaderos: de unos 250 litros al "
                       "día en junio de 1948 a unos 31 millones de litros al día en 2025-26 (GCMMF). La huelga de 1946, la "
                       "planta de leche en polvo de 1955, el modelo Anand, la Operación Flood, cifras fechadas y sus límites. "
                       "Solo con fines educativos; Amul es una cooperativa y no cotiza en bolsa."),
    "pt": dict(title="Como a Amul começou? De 250 litros por dia a 3,1 crore",
               summary="A história da Amul, a cooperativa de leite da Índia que pertence aos produtores: de cerca de 250 litros "
                       "por dia em junho de 1948 a cerca de 31 milhões de litros por dia em 2025-26 (GCMMF). A greve de 1946, "
                       "a fábrica de leite em pó de 1955, o modelo Anand, a Operação Flood, números datados e limites. Apenas "
                       "educativo; a Amul é uma cooperativa, não uma empresa listada."),
    "hi": dict(title="Amul की शुरुआत कैसे हुई? रोज़ 250 लीटर से 3.1 करोड़ लीटर तक",
               summary="किसानों की अपनी दूध सहकारी Amul की कहानी: जून 1948 में रोज़ लगभग 250 लीटर से 2025-26 में रोज़ लगभग "
                       "3.1 करोड़ लीटर (GCMMF) तक। 1946 की दूध हड़ताल, 1955 का भैंस के दूध से पाउडर बनाने वाला संयंत्र, "
                       "आणंद पैटर्न, ऑपरेशन फ्लड, तारीख़ वाले आँकड़े और इसकी सीमाएँ। सिर्फ़ शिक्षा के लिए; Amul एक "
                       "सहकारी संस्था है, शेयर बाज़ार में सूचीबद्ध कंपनी नहीं।"),
    "id": dict(title="Bagaimana Amul Dimulai? Dari 250 Liter Sehari ke 3,1 Crore",
               summary="Kisah Amul, koperasi susu India milik para peternak: dari sekitar 250 liter sehari pada Juni 1948 menjadi "
                       "sekitar 31 juta liter sehari pada 2025-26 (GCMMF). Mogok susu 1946, pabrik susu bubuk 1955, pola Anand, "
                       "Operation Flood, angka bertanggal, dan batas-batasnya. Hanya untuk edukasi; Amul adalah koperasi, "
                       "bukan perusahaan tercatat."),
    "de": dict(title="Wie begann Amul? Von 250 Litern am Tag zu 31 Mio. Litern",
               summary="Die Geschichte von Amul, Indiens Milchgenossenschaft im Besitz der Bauern: von etwa 250 Litern am Tag im "
                       "Juni 1948 zu etwa 31 Millionen Litern am Tag 2025-26 (GCMMF). Der Milchstreik von 1946, das "
                       "Milchpulverwerk von 1955, das Anand-Modell, Operation Flood, datierte Zahlen und die Grenzen. Nur zur "
                       "Bildung; Amul ist eine Genossenschaft, kein börsennotiertes Unternehmen."),
    "fr": dict(title="Comment Amul a commencé : de 250 litres à 31 M de litres",
               summary="L'histoire d'Amul, la coopérative laitière indienne détenue par ses éleveurs : d'environ 250 litres par "
                       "jour en juin 1948 à environ 31 millions de litres par jour en 2025-26 (GCMMF). La grève de 1946, l'usine "
                       "de lait en poudre de 1955, le modèle d'Anand, l'Operation Flood, des chiffres datés et ses limites. À "
                       "but éducatif ; Amul est une coopérative, pas une société cotée."),
}
TAGS = ["how did amul start", "amul history", "amul story", "history of amul", "amul dairy anand",
        "kaira district co-operative milk producers union", "anand pattern", "operation flood", "white revolution india",
        "verghese kurien", "nddb", "gcmmf", "milk cooperative india", "india milk production", "farmer owned cooperative",
        "indian business history"]
seg_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else P / "audio" / "timing.json"
if not seg_path.exists():
    seg_path = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L040/est/audio/timing.json")
tim = json.load(open(seg_path))
seg = {s["id"]: s for s in tim["segments"]}
es0 = round(seg[94]["start"] - 0.4, 3)
meta = {
    "id": "L040_amul", "format": "long", "pillar": "business", "speed": 1.0,
    "lead": meta_old.get("lead", 0.4), "tail": meta_old.get("tail", 6.0), "currency": "INR (lakh / crore)",
    "airs": "Fri 5 Feb 2027, 23:30 IST (= 2027-02-05T18:00:00Z)",
    "title": TITLE, "title_alternates": [F.TITLE_IDEA + " Litres"[:0]] + F.TITLE_ALTERNATES,
    "description": DESC, "tags": TAGS, "localizations": LOC, "sources": SRC,
    "disclaimer": F.EDUCATION + ". " + F.NOT_LISTED[0] + F.NOT_LISTED[1:].lower() + ".",
    "care": ("No politics: 'the government' (of Bombay, of India) with dates; no minister, party, CM, President or PM named or "
             "shown; the leaders who called the Samarkha meeting, who laid the stone and opened the plant, and the 1964 visit "
             "are left out. Tribhuvandas Patel by role (founding chairman); Verghese Kurien as an engineer who became the "
             "union's general manager (roles and dates); H. M. Dalaya, dairy technologist; living people by role and their own "
             "published words. No hero worship, no honorifics; many hands. Folklore left out. 'About 250 litres'; 'two village "
             "societies when it began pasteurising in June 1948'; GCMMF's founding turnover Rs 121 crore (its 2023 statement). "
             "'First in the world' only as 'Amul says'. Every 'today' figure dated on screen. The 80% always attributed to "
             "GCMMF (11 Nov 2026), not an audit. Different measures labelled, never joined. Money nominal unless COMPUTED. No "
             "investment angle (a co-operative, not listed). No logo, mascot or ad; drawn cans generic. Honest limits in VI."),
    "photos": ("None in stage 1: Wikimedia Commons (upload.wikimedia.org) answered 429 to every file request and Openverse was "
               "throttled for 22 h on 31 Dec 2026, so the world is drawn. The research file's PHOTOS leads (the Amul plant at "
               "Anand, CC BY-SA 3.0; the 1951 Delhi Milk Supply Scheme photos, public domain in India; buffaloes near Mehsana, "
               "CC BY-SA 4.0; a rail milk wagon, CC BY-SA 4.0; a village milk collection point, CC BY-SA 4.0) may be retried by "
               "later stages (credit file in the assets/photos/*.json format; label honestly)."),
    "thumbnail": {"big": "250 L → 3.1 CRORE L", "line": "How did Amul start?", "tag": "JUNE 1948 vs FY2025-26",
                  "color": "neel", "photo": None,
                  "note": "the real thumbnail is the film's own hook frame at thumb_t (tools/film_thumb.py): station 1A with "
                          "the question HOW DID 250 LITRES A DAY / BECOME 3.1 CRORE?, the 1948 figure, 3.1 CRORE L (dated) and "
                          "the 12.4 pools with ×1,24,000 landed. Stage 4 picks the frame on the render and LOOKS at the png"},
    "thumb_t": round(seg[5]["start"] + 0.3, 1),            # 1A: ×1,24,000 and 12.4 OLYMPIC POOLS landed, the camera holding
    "chapters": [{"title": t, "line": l} for (t, l) in CHAPTERS],
    "end_screen": {"start": es0, "end": round(es0 + 16.0, 3), "after_line": 93,
                   "note": "the last 16.0 s, from L(94) - 0.4: line 93's 3.0 s gap_after is the turn onto U6 and the lift-off "
                           "to the whole yard; from the end screen's start the yard sits about 6-54 % across and nothing "
                           "enters the right 40 % (the dark earth beyond the yard); lines 94-95 are spoken over it (stage 4: "
                           "chapters/finale.py)"},
}
meta["title_alternates"] = F.TITLE_ALTERNATES + [F.TITLE_IDEA + " (researcher's idea: unit unclear, not used)"]
assert all(len(v["title"]) <= 60 for v in LOC.values()), [(k, len(v["title"])) for k, v in LOC.items()]
json.dump(meta, open(P / "meta.json", "w"), indent=1, ensure_ascii=False)
sys.path.insert(0, str(ROOT / "pipeline"))
import upload  # noqa: E402
photos = json.load(open(P / "photos.json"))["photos"]
spec = {"id": meta["id"], "title": meta["title"], "description": DESC, "tags": meta["tags"],
        "scenes": [{"visual": {"type": "photo", "file": "assets/photos/" + p["asset"] + ".jpg"}} for p in photos]}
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
assert min(lens) >= 10, lens
assert len(DESC.encode()) < 3600 and len(d.encode()) <= 4700
