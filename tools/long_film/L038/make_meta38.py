"""Writes films/L038_maruti_800/meta.json from facts.py and the timing, and measures the description as
pipeline/upload.py builds it (photo credits + chapters added).  python3 make_meta38.py [timing.json]
(default: the film's audio/timing.json, else the estimated scratch copy). Re-run after any timing change (it keeps
meta.json's lead / tail / thumb_t)."""
import contextlib, io, json, pathlib, sys
ROOT = pathlib.Path("/home/user/money-channel")
P = ROOT / "films" / "L038_maruti_800"
sys.path.insert(0, str(P))
with contextlib.redirect_stdout(io.StringIO()):
    import facts as F
meta_old = json.load(open(P / "meta.json"))
TITLE = F.TITLE_IDEA                                   # "Maruti 800 History: How a ₹47,500 Car Put India on Wheels" (57)
assert len(TITLE) <= 60 and TITLE.startswith("Maruti 800 History")
SRC = [
    "Maruti Suzuki, 'Maruti Suzuki completes 25 years', press release, 13 Dec 2008: https://www.marutisuzuki.com/corporate/media/press-releases/2008/december",
    "Maruti Suzuki, FY2025-26 results release, 28 Apr 2026; Q2 FY2026-27 results release, 27 Oct 2026; Annual Integrated Report 2025-26: https://www.marutisuzuki.com/corporate/investors",
    "Maruti Suzuki, 'Maruti 800 Wins FIVA World Vehicle Heritage Award', 16 Nov 2026; '3 crore cumulative production', 3 Apr 2024: https://www.marutisuzuki.com/corporate/media/press-releases",
    "Hormazd Sorabjee, interview with R. C. Bhargava, Autocar Professional, 15 Dec 2023 (1,20,000 bookings, the 20,000 plan, the 1982 terms): https://www.autocarpro.in",
    "Autocar Professional, 'India at 75: RC Bhargava on how Maruti came to be', 14 Aug 2022; 'How the 800 reshaped mobility', 15 Aug 2022; 'Suzuki's passage to India', 4 Sep 2007",
    "Autocar India: 'The car that put India on wheels' (Sorabjee, 14 Dec 2013); '30 years of Maruti' (14 Dec 2013); '35 years of the iconic Maruti 800' (14 Dec 2018); '800 to drive out of 13 major cities' (13 Feb 2010); GST price list (22 Sep 2025): https://www.autocarindia.com",
    "Suzuki Motor Corporation, corporate history and 'Suzuki Gains Majority Stake in Maruti Udyog Limited', 16 May 2002: https://www.globalsuzuki.com/corporate/history/",
    "Government of India, Economic Survey 2002-03 (Table 7.23) and 2003-04 (Table 7.22): https://www.indiabudget.gov.in",
    "Business Today, 30 Nov 2006; UNI via OneIndia, 10 May 2007; Ward's, 2001 and May 2007; Reuters via OneIndia, 21 Dec 2006",
    "PTI via The Hans India, 14 Dec 2023; just-auto (PTI), 10 Feb 2014; AFP via Dawn, 9 Feb 2014; DriveSpark, 18 Feb 2014",
    "World Bank WDI (GNI per person, current rupees, 1983 and 2025), updated 16 Dec 2026: https://data.worldbank.org/indicator/NY.GNP.PCAP.CN?locations=IN",
    "NSE close of 29 Dec 2026 (Rs 12,963.0) via Yahoo Finance's data API; shares outstanding from the 2025-26 annual report",
]
DESC = (
    "Maruti 800 history: how did one small car put India on wheels? Around 1983, India's whole car industry made about "
    "40,000 cars a year; in the year to March 2026, Maruti Suzuki alone sold 24,22,713. This film follows the story: a "
    "frozen market, a government company and its Japanese partner Suzuki (1982), the first delivery on 14 Dec 1983, "
    "1,20,000 bookings for a 20,000-car plan, a local supply chain, the stake that moved to Suzuki, the end of the 800 in "
    "2014, and what an ordinary person can honestly take from it.\n\n"
    "Notes on the figures:\n"
    "- The price: about Rs 47,500 is what the first buyer paid (Autocar); other reports say Rs 48,000-50,000; the city "
    "and ex-showroom basis are not documented.\n"
    "- Computed here: 24,22,713 / 40,000 = 60.6 (about 6 days of FY2025-26 sales); Rs 47,500 = about 15.6 years of "
    "average income per person in 1983, Rs 3.70 lakh (Alto K10, 22 Sep 2025) = about 1.6 years (World Bank, per person, "
    "not per household); 29.2 lakh 800s = under 15 months of FY2025-26 sales; the market value, about Rs 4.08 lakh "
    "crore AS OF 29 DEC 2026, from the NSE close x shares (shown once).\n"
    "- 'Today' figures are dated: FY2025-26 (year to March 2026) and the quarter to Sep 2026 (profit fell 26.9%). "
    "All Rs figures nominal. Market-share figures use different measures and are labelled. Drawn cars are generic "
    "shapes; cards marked RECREATION quote only published words.\n\n"
    "Sources (short): Maruti Suzuki releases (13 Dec 2008; 28 Apr, 27 Oct, 16 Nov 2026) and annual report 2025-26; "
    "R. C. Bhargava in Autocar Professional (14 Aug 2022; 15 Dec 2023); Autocar India (2010, 2013, 2018, 22 Sep 2025); "
    "Suzuki history and release (16 May 2002); Economic Survey 2002-03 and 2003-04; Business Today (30 Nov 2006); UNI "
    "and Ward's (May 2007); PTI (14 Dec 2023; Feb 2014); World Bank WDI (16 Dec 2026); NSE close (29 Dec 2026).\n\n"
    "Past results do not predict future returns. Nothing here is advice to buy, hold or sell any share.\n"
    + F.DISCLAIMER + "\n\n"
    "#Maruti800 #MarutiSuzuki #India #BusinessHistory #CaseStudy"
)
CHAPTERS = [("How did one small car put India on wheels?", 1), ("Three open questions", 7),
            ("1981: two makers, and a new government company", 10),
            ("The Suzuki deal, 1982", 16), ("A car sized for four", 23), ("The first buyer and the price", 27),
            ("1,20,000 bookings for 20,000 cars", 34), ("Why the rush, and the waiting lists", 40),
            ("From Japanese kits to Indian suppliers", 48), ("The supply chain today", 52),
            ("Control: from 26% to a majority", 60), ("The government sells and leaves", 67),
            ("The end of the Maruti 800", 75), ("Maruti Suzuki today, dated", 82),
            ("What you can honestly take from it", 87), ("The limits, and back to the start", 93)]
LOC = {
    "es": dict(title="Maruti 800: el coche de ₹47.500 que puso a la India a rodar",
               summary="Cómo un coche pequeño puso a la India sobre ruedas: un mercado congelado de unos 40.000 coches al año, "
                       "una empresa estatal y su socio japonés Suzuki (1982), 1,2 lakh reservas para un plan de 20.000 coches, "
                       "proveedores locales y el fin del 800 en 2014. Unas ₹47.500 pagó el primer comprador (otras fuentes: "
                       "₹48.000-50.000). Solo con fines educativos; no es asesoramiento de inversión."),
    "pt": dict(title="Maruti 800: o carro de ₹47.500 que pôs a Índia sobre rodas",
               summary="Como um carro pequeno colocou a Índia sobre rodas: um mercado parado em cerca de 40.000 carros por ano, "
                       "uma estatal e sua parceira japonesa Suzuki (1982), 1,2 lakh reservas para um plano de 20.000 carros, "
                       "fornecedores locais e o fim do 800 em 2014. Cerca de ₹47.500 pagos pelo primeiro comprador (outras "
                       "fontes: ₹48.000-50.000). Apenas educativo; não é recomendação de investimento."),
    "hi": dict(title="Maruti 800 का इतिहास: ₹47,500 की कार ने भारत को कैसे चलाया",
               summary="एक छोटी कार ने भारत को पहियों पर कैसे लाया: लगभग 40,000 कारें सालाना वाला ठहरा बाज़ार, एक सरकारी "
                       "कंपनी और उसकी जापानी साझेदार Suzuki (1982), 20,000 कारों की योजना पर 1,20,000 बुकिंग, स्थानीय "
                       "सप्लायर और 2014 में Maruti 800 का अंत। पहले खरीदार ने लगभग ₹47,500 दिए (अन्य रिपोर्ट: ₹48,000-50,000)। "
                       "सिर्फ़ शिक्षा के लिए, निवेश सलाह नहीं।"),
    "id": dict(title="Sejarah Maruti 800: Mobil ₹47.500 yang Menggerakkan India",
               summary="Bagaimana satu mobil kecil membuat India berkendara: pasar yang beku di sekitar 40.000 mobil per tahun, "
                       "perusahaan negara dan mitra Jepangnya Suzuki (1982), 1,2 lakh pesanan untuk rencana 20.000 mobil, "
                       "pemasok lokal, dan akhir 800 pada 2014. Pembeli pertama membayar sekitar ₹47.500 (laporan lain: "
                       "₹48.000-50.000). Hanya untuk edukasi, bukan nasihat investasi."),
    "de": dict(title="Maruti 800: Wie ein Auto für ₹47.500 Indien mobil machte",
               summary="Wie ein kleines Auto Indien mobil machte: ein erstarrter Markt von etwa 40.000 Autos im Jahr, ein "
                       "Staatsunternehmen und sein japanischer Partner Suzuki (1982), 1,2 Lakh Bestellungen für einen Plan von "
                       "20.000 Autos, lokale Zulieferer und das Ende des 800 im Jahr 2014. Etwa ₹47.500 zahlte der erste Käufer "
                       "(andere Berichte: ₹48.000-50.000). Nur zur Bildung, keine Anlageberatung."),
    "fr": dict(title="Maruti 800 : la voiture à 47 500 ₹ qui a motorisé l'Inde",
               summary="Comment une petite voiture a mis l'Inde sur roues : un marché figé à environ 40 000 voitures par an, une "
                       "entreprise publique et son partenaire japonais Suzuki (1982), 1,2 lakh réservations pour un plan de "
                       "20 000 voitures, des fournisseurs locaux et la fin de la 800 en 2014. Environ 47 500 ₹ payés par le "
                       "premier acheteur (autres sources : 48 000-50 000 ₹). À but éducatif, pas un conseil en investissement."),
}
TAGS = ["maruti 800 history", "maruti 800", "maruti suzuki", "maruti udyog", "how maruti 800 put india on wheels",
        "maruti 800 price 1983", "first maruti 800", "maruti suzuki history", "indian car industry history",
        "suzuki india joint venture", "maruti 800 launch", "india business history", "case study india company",
        "ambassador padmini maruti", "indian automobile history", "maruti suzuki explained"]
seg_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else P / "audio" / "timing.json"
if not seg_path.exists():
    seg_path = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L038/est/audio/timing.json")
tim = json.load(open(seg_path))
seg = {s["id"]: s for s in tim["segments"]}
es0 = round(seg[95]["start"] - 0.4, 3)
meta = {
    "id": "L038_maruti_800", "format": "long", "pillar": "case_study", "speed": 1.0,
    "lead": meta_old.get("lead", 0.4), "tail": meta_old.get("tail", 6.0), "currency": "INR (lakh / crore)",
    "airs": "Mon 1 Feb 2027, 23:30 IST (= 2027-02-01T18:00:00Z)",
    "title": TITLE, "title_alternates": F.TITLE_ALTERNATES,
    "description": DESC, "tags": TAGS, "localizations": LOC, "sources": SRC,
    "disclaimer": F.DISCLAIMER,
    "care": ("No investment advice (the market value shown once, dated AS OF 29 DEC 2026 and computed, with 'Past results do "
             "not predict future returns. For education only. Not investment advice.'; Q2 FY2026-27's 26.9% profit fall shown "
             "with the good). No politics: 'the government' with dates; no minister, party or Prime Minister named or shown; no "
             "ceremony photos. Living people (R. C. Bhargava, Toshihiro Suzuki, Hisashi Takeuchi, C. V. Raman, Puneet Dhawan, "
             "Hormazd Sorabjee): roles, dates and their own words; 'Bhargava recalls'. Harpal Singh (a private person): name, "
             "an Indian Airlines employee, won the chance in a lucky draw, paid about Rs 47,500; nothing more, no photo. No hero "
             "worship (many hands). Ambassador and Padmini described factually. Maruti / Suzuki / Hindustan Motors / Premier in "
             "plain type; no logo as artwork; drawn cars are generic shapes. All Rs figures nominal; 'today' figures dated."),
    "photos": "P01: Premier Padmini and Hindustan Ambassador, Goa, Oct 1994 (Andrew Bone, CC BY 2.0; plate blurred)",
    "thumbnail": {"big": "₹47,500", "line": "How the Maruti 800 put India on wheels", "tag": "40,000 CARS A YEAR, 1983",
                  "color": "firebrick", "photo": None,
                  "note": "the real thumbnail is the film's own hook frame at thumb_t (tools/film_thumb.py): station 1A, the "
                          "question HOW DID ONE SMALL CAR / PUT INDIA ON WHEELS? big, one tray (1983) beside the 60.6-tray yard "
                          "(24,22,713). Stage 4 picks the frame on the render and LOOKS at the png"},
    "thumb_t": meta_old.get("thumb_t", 1.6),
    "chapters": [{"title": t, "line": l} for (t, l) in CHAPTERS],
    "end_screen": {"start": es0, "end": round(es0 + 16.0, 3), "after_line": 94,
                   "note": "the last 16.0 s, from L(95) - 0.4: line 94's 3.0 s gap_after is the turn onto U6 and the lift-off "
                           "to the whole hall; from the end screen's start the hall sits about 6-54 % across and nothing enters "
                           "the right 40 % (the hall's dark surround); lines 95-96 are spoken over it (stage 4: chapters/finale.py)"},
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
