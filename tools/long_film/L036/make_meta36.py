"""Writes films/L036_scam_1992/meta.json from facts.py and the timing, and measures the description as pipeline/upload.py
builds it (photo credits + chapters added).  python3 make_meta36.py [timing.json]
(default: the film's audio/timing.json, else the estimated scratch copy). Re-run after any timing change."""
import contextlib, io, json, pathlib, sys
ROOT = pathlib.Path("/home/user/money-channel")
P = ROOT / "films" / "L036_scam_1992"
sys.path.insert(0, str(P))
with contextlib.redirect_stdout(io.StringIO()):
    import facts as F
meta_old = json.load(open(P / "meta.json"))
TITLE = "1992 Scam Explained: How ₹3,500 Crore Slipped Out of Banks"
assert len(TITLE) <= 60 and TITLE.startswith("1992 Scam Explained") and "Mehta" not in TITLE
SRC = [
    "Reserve Bank of India, Reports of the Committee to Enquire into Securities Transactions of Banks and Financial "
    "Institutions (Janakiraman Committee): first report 31 May 1992, second Jul 1992, third Aug 1992, final 29 Apr 1993 "
    "(RBI CR58; copy hosted by The 1991 Project): https://the1991project.com/sites/default/files/2023-07/1992-93%20Janakiraman%20Committee%20Reports.PDF",
    "IIM Ahmedabad working paper, 'Securities Scam: Genesis, Mechanics and Impact' (1 Sep 1992): "
    "https://iima.ac.in/sites/default/files/rnpfiles/1992-09-01jrvarma.pdf",
    "RBI Handbook of Statistics: 2004, Table 100 (BSE market value, end-March) and 2005, Table 189 (Sensex monthly averages): "
    "https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=6664 ; https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=7751",
    "RBI, Summary of Instructions on Repos (6 Aug 1999): https://www.rbi.org.in/Scripts/PublicationReportDetails.aspx?ID=43 ; "
    "RBI circulars of 23 Sep 2000 (DVP since Jul 1995) and 20 May 2002",
    "SEBI Act, 1992 (No. 15 of 1992): https://www.sebi.gov.in/acts/act15ac.html ; SEBI circular of 21 Jun 2001 (no new "
    "deferred positions from 2 Jul 2001)",
    "Special Court (Trial of Offences Relating to Transactions in Securities) Act, 1992: https://indiankanoon.org/doc/104507346/",
    "Supreme Court of India, Ram Narain Popli v. CBI, 14 Jan 2003: https://indiankanoon.org/doc/1611623/",
    "NSE, Indian Securities Market: A Review 2000 (NSE milestones); FRED EXINUS (Jul 1992)",
]
DESC = (
    "The 1992 securities scam explained as a money mechanism, not a crime drama. Between January 1991 and April 1992 the "
    "Sensex went from 956 to 4,467. Part of the money behind the rise came from banks' government-securities market, "
    "through ready-forward (repo) deals routed via brokers and bank receipts with no securities behind them - what the "
    "RBI's Janakiraman Committee called \"a kind of paper money\". How it worked, how a shortfall at SBI came to light in "
    "April 1992, what the inquiries and courts found, what changed afterwards, and what an ordinary investor can take "
    "from it.\n\n"
    "Notes on the figures:\n"
    "- Rs 3,542.79 crore (Jul 1992) and Rs 4,024.45 crore gross (Apr 1993) are the committee's \"problem exposure\": bank "
    "money paid out with nothing real held in return. Not anyone's profit, and not the fall in share prices.\n"
    "- The Sensex closes (956.11 on 25 Jan 1991, 4,467.32 on 22 Apr 1992) are the committee's; the line is RBI's monthly "
    "averages. Computed: x4.67 in 453 days; the monthly average about 47% lower by Jul 1993; BSE market value about 42% "
    "lower (end-Mar 1992 to end-Mar 1993); the exposure about 1% of market value; about $1.2 billion at Rs 28.56 per $ "
    "(Jul 1992, a dual-rate year). All ₹ figures are nominal (no inflation adjustment).\n"
    "- Court outcomes only, as documented: Special Court conviction (Sep 1999, Maruti Udyog funds case), confirmed 2-1 by "
    "the Supreme Court on 14 Jan 2003. IIM Ahmedabad's 1992 view of the fall is attributed. Only the RBI's June 1992 "
    "rules, the Special Court Act and the committee's recommendations are tied to the scam; the rest came in the years "
    "after. SEBI's statutory powers date from 30 Jan 1992, before the report. Drawings are illustrations; pages marked "
    "RECREATION quote only the reports' words.\n\n"
    "Sources:\n"
    "- RBI Janakiraman Committee reports (31 May 1992 - 29 Apr 1993)\n"
    "- IIM Ahmedabad working paper (1 Sep 1992)\n"
    "- RBI Handbook of Statistics (2004, 2005); RBI repo summary (6 Aug 1999); RBI circulars (2000, 2002)\n"
    "- SEBI Act, 1992; Special Court Act, 1992; Supreme Court of India (14 Jan 2003); NSE review (2000); FRED\n\n"
    "Ordinary investors who lost money in 1992 did nothing wrong. Past results do not predict future returns. Nothing "
    "here is a recommendation about any security, bank or broker.\n"
    "For education only. Not financial advice.\n\n"
    "#1992Scam #Sensex #StockMarket #India #Finance"
)
CHAPTERS = [("956 to 4,467 in 15 months, then the fall", 1), ("Three open questions", 6),
            ("1991: where bank deposits had to sit", 12), ("Two markets, one scale", 17),
            ("Ready forwards: a pawnbroker's loan", 22), ("How the loan changed shape", 28),
            ("The bank receipt: a kind of paper money", 33), ("Small bank, big receipts", 40),
            ("The boom: market value x3.56", 45), ("What the committee traced", 51),
            ("April 1992: Rs 649 crore short", 56), ("Musical chairs", 62), ("The fall, on an honest scale", 66),
            ("What the inquiries found", 73), ("Why nobody caught it", 80), ("The courts", 84),
            ("What changed afterwards", 88), ("What an ordinary investor can take from it", 100)]
LOC = {
    "es": dict(title="Escándalo de 1992: cómo salieron ₹3.500 crore de los bancos",
               summary="El escándalo bursátil de India de 1992 explicado como un mecanismo de dinero: el Sensex pasó de 956 "
                       "a 4.467 entre enero de 1991 y abril de 1992; parte del dinero salió del mercado de deuda pública de "
                       "los bancos mediante operaciones con pacto de recompra y recibos bancarios sin valores detrás. Qué "
                       "encontraron el comité del RBI y los tribunales, qué cambió después y qué puede aprender un inversor. "
                       "Solo con fines educativos; no es asesoramiento financiero."),
    "pt": dict(title="Escândalo de 1992: como ₹3.500 crore saíram dos bancos",
               summary="O escândalo do mercado indiano de 1992 explicado como um mecanismo de dinheiro: o Sensex foi de 956 a "
                       "4.467 entre janeiro de 1991 e abril de 1992; parte do dinheiro saiu do mercado de títulos públicos "
                       "dos bancos por meio de operações compromissadas e recibos bancários sem títulos por trás. O que o "
                       "comitê do RBI e os tribunais encontraram, o que mudou depois e o que um investidor pode aprender. "
                       "Apenas educativo; não é recomendação de investimento."),
    "hi": dict(title="1992 घोटाला समझिए: बैंकों से ₹3,500 करोड़ कैसे निकले",
               summary="1992 का प्रतिभूति घोटाला, पैसे की एक व्यवस्था के रूप में: जनवरी 1991 से अप्रैल 1992 के बीच Sensex "
                       "956 से 4,467 पर पहुंचा; इसका कुछ पैसा बैंकों के सरकारी प्रतिभूति बाज़ार से ready forward (repo) सौदों "
                       "और ऐसी bank receipts के ज़रिए आया जिनके पीछे कोई प्रतिभूति नहीं थी। RBI की Janakiraman Committee "
                       "और अदालतों ने क्या पाया, बाद में क्या बदला, और एक आम निवेशक क्या सीख सकता है। सिर्फ़ शिक्षा के लिए; "
                       "निवेश सलाह नहीं।"),
    "id": dict(title="Skandal 1992 Dijelaskan: Cara ₹3.500 Crore Keluar dari Bank",
               summary="Skandal sekuritas India 1992 dijelaskan sebagai mekanisme uang: Sensex naik dari 956 ke 4.467 antara "
                       "Januari 1991 dan April 1992; sebagian uangnya berasal dari pasar surat utang negara milik bank lewat "
                       "transaksi repo melalui broker dan tanda terima bank tanpa efek di baliknya. Temuan komite RBI dan "
                       "pengadilan, apa yang berubah, dan pelajaran bagi investor biasa. Hanya untuk edukasi; bukan nasihat "
                       "keuangan."),
    "de": dict(title="Der Skandal von 1992: Wie ₹3.500 Crore aus Banken flossen",
               summary="Indiens Wertpapierskandal von 1992 als Geldmechanismus erklärt: Der Sensex stieg zwischen Januar "
                       "1991 und April 1992 von 956 auf 4.467; ein Teil des Geldes kam aus dem Staatsanleihenmarkt der Banken, "
                       "über Repo-Geschäfte via Makler und Bankquittungen ohne Wertpapiere dahinter. Was der RBI-Ausschuss und "
                       "die Gerichte fanden, was sich danach änderte und was Anleger daraus lernen können. Nur zur Bildung, "
                       "keine Anlageberatung."),
    "fr": dict(title="Scandale de 1992 : comment ₹3 500 crore ont fui les banques",
               summary="Le scandale boursier indien de 1992 expliqué comme un mécanisme monétaire : le Sensex est passé de 956 "
                       "à 4 467 entre janvier 1991 et avril 1992 ; une partie de l'argent venait du marché des titres d'État "
                       "des banques, via des pensions livrées passant par des courtiers et des reçus bancaires sans titres "
                       "derrière. Ce qu'ont trouvé le comité de la RBI et les tribunaux, ce qui a changé ensuite, et ce qu'un "
                       "investisseur peut en retenir. À but éducatif ; pas un conseil financier."),
}
TAGS = ["1992 scam explained", "1992 securities scam", "harshad mehta case", "sensex 1992", "janakiraman committee",
        "bank receipts scam", "ready forward repo", "stock market crash 1992", "indian stock market history",
        "sbi 1992 shortfall", "bse sensex history", "sebi history", "how stock market scams work", "finance explained india",
        "money mechanism", "national housing bank 1992"]
seg_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else P / "audio" / "timing.json"
if not seg_path.exists():
    seg_path = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L036/est/audio/timing.json")
tim = json.load(open(seg_path))
seg = {s["id"]: s for s in tim["segments"]}
es0 = round(seg[108]["start"] - 0.4, 3)
meta = {
    "id": "L036_scam_1992", "format": "long", "pillar": "markets", "speed": 1.0,
    "lead": meta_old.get("lead", 0.4), "tail": meta_old.get("tail", 10.0), "currency": "INR",
    "airs": "Wed 27 Jan 2027, 23:30 IST (= 2027-01-27T18:00:00Z)",
    "title": TITLE, "description": DESC, "tags": TAGS, "localizations": LOC, "sources": SRC,
    "disclaimer": F.DISCLAIMER,
    "care": ("Official findings in their own words, attributed and dated; the committee's figures are 'problem exposure' "
             "(never losses, loot or stolen). Court outcomes only: Harshad Mehta (died 31 Dec 2001) named once in the voice "
             "(line 84) with the Special Court conviction (Sep 1999, Maruti Udyog funds, about Rs 39 crore), his death with "
             "the appeal pending, and the Supreme Court's 2-1 confirmation (14 Jan 2003); no adjectives, motives, lifestyle, "
             "wealth, health or family; never in the title, thumbnail or the description's first line; no photo of anyone. "
             "No living individual named (the IIM Ahmedabad researchers unnamed). Institutions as the reports named them, "
             "dated (SBI, NHB, 'four foreign banks', 'one small co-operative bank'); nothing implied about any bank today. No "
             "dramatisation, no politics, no mockery; ordinary investors did nothing wrong. The crash: never 'caused by the "
             "scam money'; about 47% (monthly averages) and 42% (market value); exposure about 1% of market value; IIMA's view "
             "attributed. What changed: only the RBI's June 1992 rules, the Special Court Act and the committee's "
             "recommendations tied to the scam; the rest 'in the years after'; SEBI's powers predate the report. No advice."),
    "thumbnail": {"big": "956 → 4,467", "line": "Where did the money come from?", "tag": "1992 SCAM EXPLAINED",
                  "color": "water blue",
                  "photo": {"file": "assets/photos/bse_building_mumbai.jpg", "focus": [0.5, 0.4]},
                  "note": "the real thumbnail is the film's own hook frame at thumb_t (tools/film_thumb.py): station 1A, the "
                          "Sensex tube full to the Apr 1992 peak with the two closes 956 and 4,467 on their tags, WHERE DID "
                          "THE MONEY COME FROM? and x 4.67; no person, no name. Stage 4 picks the frame on the render (no "
                          "ping ring crossing a tag) and LOOKS at the png"},
    "thumb_t": meta_old.get("thumb_t", 2.0),
    "chapters": [{"title": t, "line": l} for (t, l) in CHAPTERS],
    "end_screen": {"start": es0, "end": round(es0 + 16.0, 3), "after_line": 107,
                   "note": "the last 16.0 s, from L(108) - 0.4: line 107's 3.6 s gap_after is the turn onto U6 and the "
                           "lift-off to the whole world; from the end screen's start the world sits about 6-54 % across and "
                           "nothing enters the right 40 % (the dark lanes beyond the roofs); lines 108-109 are spoken over it "
                           "(stage 4: chapters/finale.py)"},
}
assert all(len(v["title"]) <= 60 for v in LOC.values()), [(k, len(v["title"])) for k, v in LOC.items()]
assert "Mehta" not in DESC.split("\n")[0]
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
