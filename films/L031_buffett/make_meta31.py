"""Writes films/L031_buffett/meta.json and measures the description as pipeline/upload.py builds it.
   python3 films/L031_buffett/make_meta31.py [timing.json]   (default: the film's audio/timing.json)
(stage 1's generator from the scratch tools, copied into the film folder by stage 4: the thumbnail moment is 1B, see
"thumbnail" and "thumb_t"; everything else as stage 1-3 wrote it.)"""
import contextlib
import io
import json
import pathlib
import sys

ROOT = pathlib.Path("/home/user/money-channel")
P = ROOT / "films" / "L031_buffett"
sys.path.insert(0, str(P))
with contextlib.redirect_stdout(io.StringIO()):
    import facts as F
meta_old = json.load(open(P / "meta.json"))
TITLE = F.TITLE_IDEA          # "Warren Buffett's 'Dumbest' Stock Is Now Worth $1.2 Trillion" (the researcher's; kept)
SRC = [
    "Berkshire Hathaway shareholder letters: 2014 (27 Feb 2015), 2017 (24 Feb 2018), 2021 (26 Feb 2022), 2024 (22 Feb 2025), 2025 by Greg Abel (28 Feb 2026), and 1986-2013 as cited: https://www.berkshirehathaway.com/letters/letters.html",
    "Berkshire Hathaway Q3 2026 10-Q and release (7 Nov 2026); releases of 3 Nov 2009 (BNSF), 5 May 2025, 18 Sep 2026 and 1 Dec 2026: https://www.berkshirehathaway.com/news/2026news.html",
    "Berkshire Hathaway Form 13F filings, SEC EDGAR (Apple share counts, 2018-2026)",
    "CNBC, Squawk Box transcript (18 Oct 2010): https://www.cnbc.com/id/39724884 ; CNBC (28 Aug 2024; 1 Dec 2026)",
    "Reuters via investing.com (28 Aug 2024) and Insurance Journal (2 Jan 2026)",
    "Class A close of 18 Dec 2026: 24/7 Wall St (21 Dec 2026) and stockanalysis.com",
]
DESC = (
    "How Warren Buffett built Berkshire Hathaway from a dying New England textile mill into a company worth about $1.2 "
    "trillion, and what an ordinary investor can honestly take from it. In 1964 a 12.5-cent quarrel over a share "
    "price made him buy control of the mill; he later called Berkshire the dumbest stock he ever bought. Then came the "
    "insurance float that funded everything, See's Candies, GEICO, BNSF and Apple, the record against the S&P 500, a "
    "record tax bill, the handover to Greg Abel, and his own advice for ordinary investors: a low-cost index fund. "
    "Warren Buffett died on 1 December 2026, aged 96.\n\n"
    "Notes on the figures:\n"
    "- The record (19.7% a year vs 10.5% for the S&P 500 with dividends, 1965-2025; 6,099,294% vs 46,061%) is "
    "Berkshire's own table (2025 letter). The index won over 2016-2025 (14.8% vs 14.3% a year).\n"
    "- $1,000 at the start of the table becoming about $61 million (vs about $462,000) is computed from Berkshire's "
    "table, as are the 28% / 11% sub-periods and the five funds' 36.3% average in the bet.\n"
    "- Market value about $1.2 trillion as of 18 Dec 2026: 1,418,900 Class A equivalent shares (30 Sep 2026) x the "
    "$863,236.63 close (computed; CNBC reported $1.2 trillion at the 1 Dec 2026 close).\n"
    "- \"$200 billion\" is his own 2010 what-if (CNBC), not an accounting loss.\n"
    "- Documents shown are recreations quoting only the published words; the mill is drawn for this video.\n\n"
    "Sources:\n" + "\n".join("- " + s for s in [
        "Berkshire Hathaway shareholder letters 1986-2025 (2025 letter by Greg Abel, 28 Feb 2026)",
        "Berkshire Hathaway Q3 2026 10-Q (7 Nov 2026); releases of 3 Nov 2009, 5 May 2025, 18 Sep 2026, 1 Dec 2026",
        "SEC 13F filings (Apple shares, 2018-2026)",
        "CNBC (18 Oct 2010; 28 Aug 2024; 1 Dec 2026); Reuters (28 Aug 2024; 2 Jan 2026)",
        "Class A close, 18 Dec 2026: 24/7 Wall St (21 Dec 2026), stockanalysis.com"]) + "\n\n"
    "Past results do not predict future returns. Nothing here is a recommendation to buy any share.\n"
    "For education only. Not financial advice. Not affiliated with Berkshire Hathaway.\n\n"
    "#WarrenBuffett #BerkshireHathaway #Investing #IndexFunds #Compounding"
)
CHAPTERS = [("12.5 cents, and $1.2 trillion", 1), ("A dying mill, 1954-1962", 10), ("The cigar butt and the takeover", 13),
            ("His mistake, and the engine: float", 21), ("See's Candies and GEICO", 34), ("Ajit Jain and Coca-Cola", 42),
            ("GEICO, the $1M bet, BNSF and Apple", 46), ("$1 trillion and a record tax bill", 59),
            ("The scoreboard: 19.7% vs 10.5%", 67), ("What you can copy", 76), ("The index fund and the bet's result", 82)]
LOC = {
    "es": {"title": "Warren Buffett: su acción 'más tonta' vale 1,2 billones de $",
           "summary": "Cómo Warren Buffett convirtió una fábrica textil moribunda en Berkshire Hathaway, una empresa de "
                      "unos 1,2 billones de dólares, y qué puede copiar de verdad un inversor normal: el float de los "
                      "seguros, las grandes compras, el historial frente al S&P 500 y su consejo, un fondo indexado de bajo "
                      "coste. Solo con fines educativos; no es asesoramiento financiero."},
    "pt": {"title": "Warren Buffett: a ação 'mais burra' vale US$ 1,2 trilhão",
           "summary": "Como Warren Buffett transformou uma tecelagem decadente na Berkshire Hathaway, avaliada em cerca de "
                      "US$ 1,2 trilhão, e o que um investidor comum pode copiar de verdade: o float dos seguros, as grandes "
                      "compras, o histórico contra o S&P 500 e o conselho dele, um fundo de índice de baixo custo. Apenas "
                      "educativo; não é recomendação de investimento."},
    "hi": {"title": "Warren Buffett का 'सबसे बेवकूफ़' शेयर: अब 1.2 ट्रिलियन $",
           "summary": "Warren Buffett ने एक डूबती कपड़ा मिल को Berkshire Hathaway में कैसे बदला, जिसकी कीमत आज करीब 1.2 "
                      "ट्रिलियन डॉलर है, और एक आम निवेशक इससे सच में क्या सीख सकता है: बीमा का float, बड़ी खरीदें, S&P 500 "
                      "के मुकाबले रिकॉर्ड और उनकी सलाह, कम खर्च वाला index fund. सिर्फ़ शिक्षा के लिए; निवेश सलाह नहीं."},
    "id": {"title": "Saham 'Terbodoh' Warren Buffett Kini Bernilai $1,2 Triliun",
           "summary": "Bagaimana Warren Buffett mengubah pabrik tekstil yang sekarat menjadi Berkshire Hathaway, bernilai "
                      "sekitar 1,2 triliun dolar AS, dan apa yang benar-benar bisa ditiru investor biasa: float asuransi, "
                      "pembelian besar, rekor melawan S&P 500, dan sarannya, reksa dana indeks berbiaya rendah. Hanya untuk "
                      "edukasi; bukan nasihat keuangan."},
    "de": {"title": "Warren Buffetts 'dümmste' Aktie: heute 1,2 Billionen $ wert",
           "summary": "Wie Warren Buffett aus einer sterbenden Textilfabrik Berkshire Hathaway machte, heute rund 1,2 "
                      "Billionen Dollar wert, und was ein normaler Anleger wirklich übernehmen kann: den Float der "
                      "Versicherer, die großen Käufe, die Bilanz gegen den S&P 500 und seinen Rat, einen kostengünstigen "
                      "Indexfonds. Nur zur Bildung; keine Anlageberatung."},
    "fr": {"title": "L'action « la plus bête » de Buffett vaut 1 200 milliards $",
           "summary": "Comment Warren Buffett a fait d'une filature mourante Berkshire Hathaway, valant environ 1 200 "
                      "milliards de dollars, et ce qu'un investisseur ordinaire peut vraiment en retenir : le float de "
                      "l'assurance, les grands achats, le bilan face au S&P 500 et son conseil, un fonds indiciel à bas "
                      "coûts. À but éducatif uniquement ; pas un conseil financier."},
}
TAGS = ["warren buffett", "berkshire hathaway", "warren buffett story", "how warren buffett got rich", "berkshire hathaway history",
        "dumbest stock warren buffett", "insurance float explained", "see's candies", "geico", "bnsf", "warren buffett apple",
        "warren buffett index fund", "buffett bet hedge funds", "greg abel", "value investing", "investing for beginners"]
seg_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else P / "audio" / "timing.json"
if not seg_path.exists():
    seg_path = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L031/est/audio/timing.json")
tim = json.load(open(seg_path))
seg = {s["id"]: s for s in tim["segments"]}
es0 = round(seg[92]["start"] - 0.4, 3)
meta = {
    "id": "L031_buffett", "format": "long", "pillar": "markets", "speed": 1.0,
    "lead": meta_old.get("lead", 0.4), "tail": meta_old.get("tail", 8.0), "currency": "USD",
    "airs": "Fri 15 Jan 2027, 23:30 IST",
    "title": TITLE, "description": DESC, "tags": TAGS, "localizations": LOC,
    "sources": SRC, "disclaimer": F.DISCLAIMER,
    "care": "Warren Buffett died on 1 Dec 2026, aged 96: past tense; stated once (line 75, chapter V) and in the "
            "description's summary; never in the title or thumbnail; no cause, no eulogy, nothing on the estate or the stock.",
    "thumbnail": {"big": "$1.2 TRILLION", "line": "Buffett's dumbest stock", "tag": "BERKSHIRE HATHAWAY", "color": "cobalt",
                  "photo": {"file": "assets/photos/warren_buffett_2010_cropped.jpg", "focus": [0.45, 0.4]},
                  "note": "the real thumbnail is the film's own frame (tools/film_thumb.py at thumb_t): stage 4 compared "
                          "the 1A hook (16.18 s: 12.5¢ ringed, both prices, $1.2 TRILLION small) with 1B at the end of "
                          "its hold (28.2 s: P01's portrait of Buffett beside BERKSHIRE HATHAWAY and the big cobalt "
                          "$1.2 TRILLION, landed, the camera still) at 540 px wide and chose 1B: the face and the "
                          "title's figure read at phone size; the frame is the film's own, all landed, no '?'. Never a "
                          "mourning cue."},
    "chapters": [{"title": t, "line": l} for t, l in CHAPTERS],
    "end_screen": {"start": es0, "end": round(es0 + 16.0, 3), "after_line": 91,
                   "note": "the last 16.0 s, from L(92) - 0.4: line 91's 3.6 s gap_after is the turn onto U6 and the "
                           "lift-off to the whole mill; from the end screen's start the mill sits about 6-54 % across and "
                           "nothing enters the right 40 % (the morning sky); lines 92-93 are spoken over it "
                           "(stage 4: chapters/finale.py)"},
    "thumb_t": round(seg[6]["end"] - 0.24, 2),          # 1B, the end of its hold (28.2 s): stage 4's choice
}
assert len(meta["title"]) < 70 and all(len(v["title"]) <= 60 for v in meta["localizations"].values()), \
    [(k, len(v["title"])) for k, v in LOC.items()]
json.dump(meta, open(P / "meta.json", "w"), indent=1, ensure_ascii=False)
sys.path.insert(0, str(ROOT / "pipeline"))
import upload  # noqa: E402
photos = json.load(open(P / "photos.json"))["photos"]
spec = {"id": meta["id"], "title": meta["title"], "description": DESC, "tags": meta["tags"],
        "localizations": meta["localizations"], "thumbnail": meta["thumbnail"],
        "scenes": [{"say": "", "visual": {"type": "photo", "file": f"assets/photos/{p['asset']}.jpg"}} for p in photos]}
rows, starts = [], []
for i, (t, l) in enumerate(CHAPTERS):
    tt = 0 if i == 0 else int(seg[l]["start"])
    starts.append(tt)
    rows.append(f"{tt // 60}:{tt % 60:02d} {t}")
body = upload.build_body(spec, "\n".join(rows))
d = body["snippet"]["description"]
print("timing:", seg_path)
print("description bytes (before credits/chapters):", len(DESC.encode()), "| as uploaded (all", len(photos), "photos):",
      len(d.encode()), "| title", len(meta["title"]), "| end screen", es0, "-", round(es0 + 16, 3), "of", tim["total_duration"])
print("loc titles:", {k: len(v["title"]) for k, v in LOC.items()})
lens = [b - a for a, b in zip(starts, starts[1:] + [int(tim["total_duration"])])]
print("\n".join(f"{r}   ({n} s)" for r, n in zip(rows, lens)))
assert min(lens) >= 10, lens
assert len(DESC.encode()) < 3600 and len(d.encode()) <= 5000
