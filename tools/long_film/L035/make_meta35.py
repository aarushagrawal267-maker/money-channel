"""Writes films/L035_infosys/meta.json from facts.py and the timing, and measures the description as pipeline/upload.py
builds it (photo credits + chapters added).  python3 make_meta35.py [timing.json]
(default: the film's audio/timing.json, else the estimated scratch copy). Re-run after any timing change."""
import contextlib, io, json, pathlib, sys
ROOT = pathlib.Path("/home/user/money-channel")
P = ROOT / "films" / "L035_infosys"
sys.path.insert(0, str(P))
with contextlib.redirect_stdout(io.StringIO()):
    import facts as F
meta_old = json.load(open(P / "meta.json"))
TITLE = "How Infosys Started With ₹10,000, and Who Got Rich"
assert len(TITLE) <= 60 and TITLE.startswith("How Infosys")
SRC = [
    "Infosys Technologies, Nasdaq prospectus (424B4), 11 Mar 1999: https://www.sec.gov/Archives/edgar/data/1067491/0001012870-99-000740.txt",
    "Infosys 20-F and annual reports: FY1999 (17 May 1999), FY2000 (3 May 2000; letter to shareholders, 11 Apr 2000), FY2001 "
    "(4 May 2001), FY2004 (7 May 2004), FY2026 (15 Jun 2026): https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001067491",
    "Infosys results: FY2025-26 (23 Apr 2026) and Q2 FY2026-27 (23 Oct 2026), on Form 6-K (SEC EDGAR)",
    "Business Today: Sudha Murty at India Today Conclave (15 Mar 2024); '1993: An IPO that flew' (9 Jan 2011); $100 billion "
    "market cap (24 Aug 2021); top-10 exit (13 Feb 2026): https://www.businesstoday.in",
    "Forbes India: 'What will Infy do after they are gone?' (5 Jun 2009); 'Why management quality should matter' (2 Feb 2015): "
    "https://www.forbesindia.com",
    "Knowledge at Wharton, Murthy's commencement talk (23 May 2001): https://knowledge.wharton.upenn.edu/article/infosys-murthy-sharing-a-simple-yet-powerful-vision/ ; "
    "Computerworld (1 Aug 2006)",
    "NSE bhavcopy (28 Dec 2026); ECB euro reference rates (28 Dec 2026); FRED EXINUS (Jul 1981, Feb 1993)",
]
DESC = (
    "How did Infosys start with Rs 10,000 in 1981, and who got rich along the way? Seven founders and the Rs 10,000 Sudha "
    "Murty gave from her savings; a year's wait for a telephone and two years for a computer licence; a 1990 offer to sell "
    "for $1 million that went nowhere; the 1991 reforms; the 1993 share sale that almost bombed; the Global Delivery Model; "
    "the 1999 Nasdaq listing; and the employee stock options that made about 270 staff dollar millionaires by 2000, while "
    "the founders kept themselves out of the plans. Then Infosys in 2026, and what you can and cannot copy from it.\n\n"
    "Notes on the figures:\n"
    "- Every 'today' figure is dated: the year to March 2026 (FY2025-26: revenue Rs 1,78,650 crore or $20,158 million, "
    "profit Rs 29,474 crore, 3,28,594 employees); the 1%-2% forecast is from the quarter to Sep 2026 (23 Oct 2026); the "
    "market value (about Rs 4.43 lakh crore, about $47.4 billion at Rs 93.50 per $) is as of 28 Dec 2026, computed from "
    "the NSE close (Rs 1,093.30) and the share count.\n"
    "- Computed: Rs 10,000 of revenue every 0.18 s (the FY2025-26 average); about $1,100 and about Rs 13.2 crore at the "
    "time (FRED, Jul 1981 and Feb 1993). 100 shares from the 1993 issue = 1,02,400 shares today, about Rs 11.2 crore at "
    "the 28 Dec 2026 close: price only, before dividends, taxes and costs; one 1994 bonus is seen only second-hand "
    "(Infosys FAQ); a survivor's result (most companies that listed in 1993 did not do this; the share fell about 35% "
    "between 16 Jan and 28 Dec 2026).\n"
    "- All Rs figures are nominal, not adjusted for inflation. The 1990 offer is Forbes India's account (2009); the 1993 "
    "rescue is told in two attributed accounts (Business Today 2011, Forbes India 2015). Quotes are the speakers' own "
    "published words. The drawings are illustrations; the founders appear as names and paper figures, not portraits.\n\n"
    "Sources:\n"
    "- Infosys: Nasdaq prospectus (11 Mar 1999), annual reports and 20-F filings (1999-2004; 15 Jun 2026), results (23 Apr "
    "and 23 Oct 2026), SEC EDGAR\n"
    "- Business Today (15 Mar 2024; 9 Jan 2011; 24 Aug 2021; 13 Feb 2026); Forbes India (5 Jun 2009; 2 Feb 2015)\n"
    "- Knowledge at Wharton (23 May 2001); Computerworld (1 Aug 2006)\n"
    "- NSE bhavcopy and ECB rates (28 Dec 2026); FRED EXINUS\n\n"
    "Past returns do not predict future returns. Nothing here is a recommendation to buy, sell or hold any security.\n"
    "For education only. Not financial advice. Not affiliated with Infosys.\n\n"
    "#Infosys #India #FounderStory #StockOptions #Business"
)
CHAPTERS = [("Rs 10,000 in 1981 vs every 0.18 s (FY2026)", 1), ("7 founders vs 3,28,594 employees", 3),
            ("Three open questions", 6), ("1981: Pune, seven founders, Rs 10,000", 10),
            ("1983: Bengaluru, a rented scooter, the US", 18), ("A year for a phone, two for a licence", 24),
            ("1990: the $1 million offer", 29), ("1991 and the 1993 share sale", 35),
            ("It almost bombed: two accounts", 41), ("The Global Delivery Model", 50), ("Revenue, Y2K and timing", 55),
            ("Stock options for nearly everyone", 63), ("1999 Nasdaq; 270 dollar millionaires", 68),
            ("$1 billion and a bonus for staff", 76), ("2021 to 2026: the figures, dated", 79),
            ("What 100 issue shares became (computed)", 85), ("What you can copy, and what you can't", 90)]
LOC = {
    "es": dict(title="Cómo empezó Infosys con 10.000 rupias, y quién se hizo rico",
               summary="Cómo empezó Infosys en 1981 con 10.000 rupias de los ahorros de Sudha Murty: siete fundadores, años "
                       "de espera por un teléfono y una licencia, una oferta de un millón de dólares rechazada, la salida a "
                       "bolsa de 1993 que casi fracasa, el modelo de entrega global, Nasdaq en 1999 y las opciones sobre "
                       "acciones que hicieron millonarios en dólares a unos 270 empleados. Cifras de 2026 fechadas. Solo con "
                       "fines educativos; no es asesoramiento financiero. Sin relación con Infosys."),
    "pt": dict(title="Como a Infosys começou com 10.000 rúpias, e quem ficou rico",
               summary="Como a Infosys começou em 1981 com 10.000 rúpias das economias de Sudha Murty: sete fundadores, anos "
                       "de espera por um telefone e uma licença, uma oferta de 1 milhão de dólares recusada, o IPO de 1993 "
                       "que quase fracassou, o modelo de entrega global, a Nasdaq em 1999 e as opções de ações que tornaram "
                       "cerca de 270 funcionários milionários em dólares. Números de 2026 datados. Apenas educativo; não é "
                       "recomendação de investimento. Sem vínculo com a Infosys."),
    "hi": dict(title="Infosys ₹10,000 से कैसे शुरू हुई, और अमीर कौन बना",
               summary="1981 में Infosys की शुरुआत Sudha Murty की बचत के ₹10,000 से कैसे हुई: सात संस्थापक, फ़ोन और "
                       "कंप्यूटर लाइसेंस के लिए बरसों का इंतज़ार, 10 लाख डॉलर का प्रस्ताव जो ठुकराया गया, 1993 का IPO जो "
                       "लगभग नाकाम रहा, Global Delivery Model, 1999 में Nasdaq, और वे स्टॉक ऑप्शन जिनसे लगभग 270 कर्मचारी "
                       "डॉलर करोड़पति बने। 2026 के आंकड़े तारीख़ के साथ। सिर्फ़ शिक्षा के लिए; निवेश सलाह नहीं। Infosys से "
                       "कोई संबंध नहीं।"),
    "id": dict(title="Cara Infosys Dimulai dari Rs 10.000, dan Siapa yang Kaya",
               summary="Bagaimana Infosys dimulai pada 1981 dengan Rs 10.000 dari tabungan Sudha Murty: tujuh pendiri, "
                       "bertahun-tahun menunggu telepon dan izin komputer, tawaran 1 juta dolar yang ditolak, IPO 1993 yang "
                       "nyaris gagal, Global Delivery Model, Nasdaq pada 1999, dan opsi saham yang membuat sekitar 270 "
                       "karyawan menjadi jutawan dolar. Angka 2026 bertanggal. Hanya untuk edukasi; bukan nasihat keuangan. "
                       "Tidak berafiliasi dengan Infosys."),
    "de": dict(title="Wie Infosys mit 10.000 Rupien begann – und wer reich wurde",
               summary="Wie Infosys 1981 mit 10.000 Rupien aus Sudha Murtys Ersparnissen begann: sieben Gründer, Jahre des "
                       "Wartens auf Telefon und Computerlizenz, ein abgelehntes Angebot über 1 Million Dollar, der Börsengang "
                       "1993, der fast scheiterte, das Global Delivery Model, die Nasdaq 1999 und die Aktienoptionen, die "
                       "rund 270 Beschäftigte zu Dollar-Millionären machten. Zahlen von 2026 mit Datum. Nur zur Bildung, "
                       "keine Anlageberatung. Keine Verbindung zu Infosys."),
    "fr": dict(title="Infosys : partie de 10 000 roupies, qui s'est enrichi ?",
               summary="Comment Infosys a débuté en 1981 avec 10 000 roupies tirées de l'épargne de Sudha Murty : sept "
                       "fondateurs, des années d'attente pour un téléphone et une licence, une offre d'un million de dollars "
                       "refusée, l'introduction en Bourse de 1993 qui a failli échouer, le Global Delivery Model, le Nasdaq "
                       "en 1999 et les stock-options qui ont fait d'environ 270 salariés des millionnaires en dollars. "
                       "Chiffres de 2026 datés. À but éducatif ; pas un conseil financier. Sans lien avec Infosys."),
}
TAGS = ["infosys story", "how infosys started", "infosys history", "narayana murthy", "sudha murty 10000",
        "infosys ipo 1993", "infosys esop", "infosys employees millionaires", "global delivery model",
        "infosys nasdaq 1999", "indian it industry", "founder story india", "nandan nilekani", "business case study india",
        "infosys founders", "indian startup story"]
seg_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else P / "audio" / "timing.json"
if not seg_path.exists():
    seg_path = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L035/est/audio/timing.json")
tim = json.load(open(seg_path))
seg = {s["id"]: s for s in tim["segments"]}
es0 = round(seg[98]["start"] - 0.4, 3)
meta = {
    "id": "L035_infosys", "format": "long", "pillar": "founder", "speed": 1.0,
    "lead": meta_old.get("lead", 0.4), "tail": meta_old.get("tail", 9.3), "currency": "INR",
    "airs": "Mon 25 Jan 2027, 23:30 IST (= 2027-01-25T18:00:00Z)",
    "title": TITLE, "description": DESC, "tags": TAGS, "localizations": LOC, "sources": SRC,
    "disclaimer": F.DISCLAIMER,
    "care": ("Living people (the seven founders, Sudha Murty, executives): Infosys roles, dates and their own published words "
             "only; no praise adjectives; nothing on character, wealth or family beyond the record; no portraits (paper figures "
             "and names). No politics: '1991 economic reforms', no ministers, parties or governments. The Rs 10,000 came from "
             "Sudha Murty's savings (her 2024 account): never a loan, never that it became the company. The 1993 rescue in two "
             "attributed accounts (BT 2011: Morgan Stanley 13%; Forbes India 2015: Enam had to convince investors), never "
             "merged. The 100-share line is computed, price only, survivorship, paired with the 2021-2026 fall and PAST "
             "RETURNS DO NOT PREDICT FUTURE RETURNS. Every today figure dated (FY2025-26; QUARTER TO SEP 2026; AS OF 28 DEC "
             "2026 · COMPUTED FROM THE NSE CLOSE AND THE SHARE COUNT). Nasdaq wording exactly as the 20-F. No advice; not "
             "affiliated with Infosys; Infosys, Nasdaq, NYSE, Morgan Stanley in plain type, no logos. The 2017 dispute is left out."),
    "thumbnail": {"big": "₹10,000 → EVERY 0.18 s", "line": "Who got rich?", "tag": "INFOSYS · 1981 vs FY2026",
                  "color": "coral",
                  "photo": {"file": "assets/photos/infosys_pyramid_bangalore.jpg", "focus": [0.45, 0.45]},
                  "note": "the real thumbnail is the film's own hook frame at thumb_t (tools/film_thumb.py; long films use no "
                          "thumb_cut): station 1A at the end of line 2: 1981 · ₹10,000 · FROM SUDHA MURTY'S SAVINGS vs "
                          "FY2025-26 · EVERY 0.18 s, the paper stopwatch with its coral wedge between them; stage 4 checks it "
                          "on the render (the dial's hand turns: pick a frame where it does not cross a label) and LOOKS at the png"},
    "thumb_t": 9.25,                                  # (stage 4) the hand at 3 o'clock, no ping: chosen on the render
    "chapters": [{"title": t, "line": l} for (t, l) in CHAPTERS],
    "end_screen": {"start": es0, "end": round(es0 + 16.0, 3), "after_line": 97,
                   "note": "the last 16.0 s, from L(98) - 0.4: line 97's 3.6 s gap_after is the turn onto U6 and the "
                           "lift-off to the whole world; from the end screen's start the world sits about 6-54 % across and "
                           "nothing enters the right 40 % (the dark beyond the felt); lines 98-99 are spoken over it (stage 4: "
                           "chapters/finale.py)"},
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
