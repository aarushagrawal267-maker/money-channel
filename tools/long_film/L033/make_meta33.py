"""Writes films/L033_nokia/meta.json from facts.py and the timing, and measures the description as pipeline/upload.py
builds it (photo credits + chapters added).  python3 make_meta33.py [timing.json]
(default: the film's audio/timing.json, else the estimated scratch copy). Re-run after any timing change."""
import contextlib, io, json, pathlib, sys
ROOT = pathlib.Path("/home/user/money-channel")
P = ROOT / "films" / "L033_nokia"
sys.path.insert(0, str(P))
with contextlib.redirect_stdout(io.StringIO()):
    import facts as F
meta_old = json.load(open(P / "meta.json"))
TITLE = F.TITLE_60
assert TITLE == "Why Nokia Lost: One Year of Phone Profit Beat the Sale Price" and len(TITLE) <= 60
SRC = [
    "Nokia, Annual Reports on Form 20-F: 2001, 2007, 2008, 2012, 2014 (history: '150 years of reinvention'), 2015, 2025 "
    "(filed 5 Mar 2026): https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000924613&type=20-F",
    "Nokia Q4 2007 results, Form 6-K (24 Jan 2008); FY2025 report (29 Jan 2026): https://www.nokia.com/newsroom/",
    "Microsoft: release of 3 Sep 2013 (EUR 3.79B + EUR 1.65B = EUR 5.44B); 8-K exhibits of 17 Jul 2014 and 8 Jul 2015: "
    "https://news.microsoft.com/2013/09/03/microsoft-to-acquire-nokias-devices-services-business-license-nokias-patents-and-mapping-services/",
    "Engadget, 8 Feb 2011, the CEO's memo to staff (full text): https://www.engadget.com/2011/02/08/nokia-ceo-stephen-elop-rallies-troops-in-brutally-honest-burnin/",
    "Vuori & Huy, Administrative Science Quarterly 61(1), 2016, 'How Nokia Lost the Smartphone Battle': "
    "https://journals.sagepub.com/doi/10.1177/0001839215606951 ; INSEAD Knowledge, 22 Sep 2015",
    "Knowledge@Wharton, 23 Aug 2007 (India: 58%); Guinness World Records (Nokia 1100); PTI, 11 Mar 2006 (Chennai plant); "
    "Gartner via Computerworld / TechCrunch (Symbian share); ETLA (2002, 2010)",
]
DESC = (
    "Why Nokia lost the smartphone era, and why the company never died. In 2007 Nokia's phone business made EUR 7.58 "
    "billion of operating profit in one year; in 2013 Microsoft agreed to buy that business, with a patent licence, for "
    "EUR 5.44 billion. How a wood pulp mill on a Finnish river (1865) became the world's biggest phone maker (four in "
    "ten phones sold at the end of 2007; 58% of India's market, Knowledge@Wharton, Aug 2007; the Nokia 1100), how it fell, "
    "and how it survived on networks and patents (Apple is among its licensees).\n\n"
    "Notes on the figures:\n"
    "- All euro figures are nominal (euros of each year, not adjusted for inflation); Microsoft's own figures are in US$.\n"
    "- 'Four in ten' is all phones in Q4 2007 and 'about half' is smartphones in 2007, both Nokia's own estimates.\n"
    "- Market values (about EUR 100 billion at the end of 2007) are calculated from Nokia's annual reports (shares x price).\n"
    "- One log on screen = EUR 100 million (computed). The memo, study and article pages are recreations quoting only "
    "published words; the river, rafts and phones are drawn for this video (generic, no real model or logo).\n"
    "- Microsoft bought the phone business plus a patent licence, not Nokia. Apple's settlement terms are not public.\n"
    "- Latest figures as of Nokia's FY2025 report (29 Jan 2026) and 2025 annual report (filed 5 Mar 2026); nokia.com read "
    "29 Dec 2026.\n\n"
    "Sources:\n"
    "- Nokia annual reports (Form 20-F, 2001-2025) and results (24 Jan 2008; 29 Jan 2026)\n"
    "- Microsoft (3 Sep 2013; 17 Jul 2014; 8 Jul 2015)\n"
    "- Engadget (8 Feb 2011): the CEO's memo; Vuori & Huy, Administrative Science Quarterly (2016)\n"
    "- Knowledge@Wharton (23 Aug 2007); Guinness World Records; PTI (11 Mar 2006); Gartner; ETLA\n\n"
    "Past results do not predict future returns. Nothing here is a recommendation to buy, sell or hold any security.\n"
    "For education only. Not financial advice. Not affiliated with Nokia, HMD, Microsoft or Apple.\n\n"
    "#Nokia #BusinessHistory #CaseStudy #Smartphones #India"
)
CHAPTERS = [("EUR 7.58B profit in 2007, sold for EUR 5.44B", 1), ("Two open questions", 5),
            ("1865: a pulp mill on the rapids", 11), ("1991: the first GSM call", 18),
            ("Selling the past: telecoms only", 22), ("The Nokia 1100, Chennai and India", 32),
            ("2007: four in ten phones", 40), ("2008: the peak, and the touch screen myth", 45),
            ("The memo and the study: why Nokia fell", 51), ("2011-2012: Windows Phone, cuts, losses", 59),
            ("2013: the sale to Microsoft", 66), ("What was left: networks, Bell Labs, patents", 77),
            ("Nokia today: India, Chennai, EUR 19.9B", 84), ("Lessons, and their limits", 88)]
LOC = {
    "es": dict(title="Por qué perdió Nokia: un año de ganancias superó su venta",
               summary="Por qué Nokia perdió la era del smartphone y por qué la empresa no murió. En 2007 su negocio de "
                       "teléfonos ganó 7.580 millones de euros de beneficio operativo; en 2013 Microsoft acordó comprarlo, con "
                       "una licencia de patentes, por 5.440 millones. Del molino de pasta de 1865 a cuatro de cada diez "
                       "móviles, la caída y la supervivencia con redes y patentes. Solo con fines educativos."),
    "pt": dict(title="Por que a Nokia perdeu: um ano de lucro superou a venda",
               summary="Por que a Nokia perdeu a era do smartphone e por que a empresa não morreu. Em 2007 o negócio de "
                       "celulares teve 7,58 bilhões de euros de lucro operacional; em 2013 a Microsoft aceitou comprá-lo, com "
                       "uma licença de patentes, por 5,44 bilhões. Do moinho de celulose de 1865 a quatro em cada dez "
                       "celulares, a queda e a sobrevivência com redes e patentes. Apenas educativo."),
    "hi": dict(title="Nokia क्यों हारी: एक साल का मुनाफ़ा बिक्री कीमत से ज़्यादा",
               summary="Nokia स्मार्टफोन का दौर क्यों हारी और कंपनी ख़त्म क्यों नहीं हुई। 2007 में Nokia के फोन बिज़नेस का "
                       "ऑपरेटिंग मुनाफ़ा €7.58 अरब था; 2013 में Microsoft ने वही बिज़नेस, पेटेंट लाइसेंस के साथ, €5.44 अरब "
                       "में खरीदने का सौदा किया। 1865 की लुगदी मिल से दुनिया के हर दस में चार फोन तक, भारत में 58% हिस्सा "
                       "(2007), Nokia 1100, गिरावट और नेटवर्क-पेटेंट के सहारे बचाव। सिर्फ़ शिक्षा के लिए; निवेश सलाह नहीं।"),
    "id": dict(title="Kenapa Nokia Kalah: Laba Setahun Melebihi Harga Jualnya",
               summary="Mengapa Nokia kalah di era smartphone dan mengapa perusahaannya tidak mati. Pada 2007 bisnis "
                       "ponselnya meraup laba operasi 7,58 miliar euro; pada 2013 Microsoft sepakat membelinya, bersama "
                       "lisensi paten, seharga 5,44 miliar euro. Dari pabrik pulp 1865 hingga empat dari sepuluh ponsel, "
                       "kejatuhan, dan bertahan lewat jaringan dan paten. Hanya untuk edukasi."),
    "de": dict(title="Warum Nokia verlor: Ein Jahresgewinn über dem Kaufpreis",
               summary="Warum Nokia das Smartphone-Zeitalter verlor und warum das Unternehmen nicht starb. 2007 machte "
                       "Nokias Handysparte 7,58 Milliarden Euro operativen Gewinn; 2013 einigte sich Microsoft, sie samt "
                       "Patentlizenz für 5,44 Milliarden zu kaufen. Von der Holzschleiferei 1865 zu vier von zehn Handys, der "
                       "Absturz und das Überleben mit Netzen und Patenten. Nur zur Bildung."),
    "fr": dict(title="Pourquoi Nokia a perdu : un an de profit, plus que sa vente",
               summary="Pourquoi Nokia a perdu l'ère du smartphone et pourquoi l'entreprise n'est pas morte. En 2007, sa "
                       "branche téléphones a dégagé 7,58 milliards d'euros de résultat opérationnel ; en 2013, Microsoft a "
                       "accepté de la racheter, avec une licence de brevets, pour 5,44 milliards. Du moulin à pâte de 1865 à "
                       "quatre téléphones sur dix, la chute et la survie par les réseaux. À but éducatif."),
}
TAGS = ["why nokia failed", "why nokia lost", "nokia", "nokia history", "nokia smartphone", "nokia microsoft deal",
        "nokia 1100", "nokia india", "symbian", "burning platform memo", "business case study", "nokia story",
        "what happened to nokia", "nokia networks", "nokia chennai", "tech history"]
seg_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else P / "audio" / "timing.json"
if not seg_path.exists():
    seg_path = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L033/est/audio/timing.json")
tim = json.load(open(seg_path))
seg = {s["id"]: s for s in tim["segments"]}
es0 = round(seg[99]["start"] - 0.4, 3)
meta = {
    "id": "L033_nokia", "format": "long", "pillar": "case_study", "speed": 1.0,
    "lead": meta_old.get("lead", 0.4), "tail": meta_old.get("tail", 7.5), "currency": "EUR",
    "airs": "Wed 20 Jan 2027, 23:30 IST (= 2027-01-20T18:00:00Z)",
    "title": TITLE, "description": DESC, "tags": TAGS, "localizations": LOC, "sources": SRC,
    "disclaimer": F.DISCLAIMER,
    "care": ("The fall has explanations, each with its owner: the CEO's memo (exact words, as published by Engadget, 8 Feb "
             "2011, a labelled recreation), the 2016 Vuori & Huy study (anonymous informants), and the numbers. Living "
             "people: roles, dates and their own published words only; no blame, no mockery, no number or mark over a face. "
             "India warm and factual (Chennai 2006 opening and 1 Nov 2014 suspension stated plainly; today's Chennai "
             "base-station factory never claimed to be the same building). Microsoft bought the phone business + a licence, "
             "not Nokia; its impairment and cuts are its own figures. Apple: a licensee, amounts not public."),
    "thumbnail": {"big": "€7.58B > €5.44B", "line": "Why Nokia lost", "tag": "ONE YEAR'S PROFIT vs THE SALE", "color": "violet",
                  "photo": {"file": "assets/photos/nokia_classic_phones.jpg", "focus": [0.5, 0.45]},
                  "note": "the real thumbnail is the film's own hook frame at thumb_t (tools/film_thumb.py; long films use no "
                          "thumb_cut): station 1A held still near the end of line 4, both log booms on one scale, €7.58 "
                          "(violet) over €5.44, the 4 IN 10 phones lit, ≈ 1.4× landed; stage 4 checks it on the render "
                          "(no motion blur) and LOOKS at the png"},
    "thumb_t": round(seg[4]["end"] - 0.2, 2),
    "chapters": [{"title": t, "line": l} for (t, l) in CHAPTERS],
    "end_screen": {"start": es0, "end": round(es0 + 16.0, 3), "after_line": 98,
                   "note": "the last 16.0 s, from L(99) - 0.4: line 98's 3.6 s gap_after is the turn onto U6 and the "
                           "lift-off to the whole river; from the end screen's start the world sits about 6-54 % across "
                           "and nothing enters the right 40 % (the dark forest edge); lines 99-100 are spoken over it "
                           "(stage 4: chapters/finale.py)"},
}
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
print("description bytes (before credits/chapters):", len(DESC.encode()), "| as uploaded (all", len(photos), "photos):",
      len(d.encode()), "| title", len(meta["title"]), "| end screen", es0, "-", round(es0 + 16, 3), "of",
      tim["total_duration"], "| thumb_t", meta["thumb_t"])
print("loc titles:", {k: len(v["title"]) for k, v in LOC.items()})
lens = [b - a for a, b in zip(starts, starts[1:] + [int(tim["total_duration"])])]
print("\n".join(f"{r}   ({n} s)" for r, n in zip(rows, lens)))
assert min(lens) >= 10, lens
assert len(DESC.encode()) < 3600 and len(d.encode()) <= 5000
