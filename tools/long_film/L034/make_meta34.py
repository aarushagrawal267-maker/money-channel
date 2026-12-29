"""Writes films/L034_buy_a_stock/meta.json from facts.py and the timing, and measures the description as pipeline/upload.py
builds it (photo credits + chapters added).  python3 make_meta34.py [timing.json]
(default: the film's audio/timing.json, else the estimated scratch copy). Re-run after any timing change."""
import contextlib, io, json, pathlib, sys
ROOT = pathlib.Path("/home/user/money-channel")
P = ROOT / "films" / "L034_buy_a_stock"
sys.path.insert(0, str(P))
with contextlib.redirect_stdout(io.StringIO()):
    import facts as F
meta_old = json.load(open(P / "meta.json"))
TITLE = F.TITLE_IDEA
assert TITLE == "What Happens When You Buy a Share in India? Who Holds It?" and len(TITLE) <= 60
SRC = [
    "NSE, Indian Securities Market: A Review 2000, ch. 2 and 6 (open outcry; 'about 7 to 14 days'; paper transfers): "
    "https://nsearchives.nseindia.com/web/sites/default/files/inline-files/ismr2000ch6.pdf",
    "NSE Clearing, Equities - Clearing & Settlement (updated 10 Mar 2026; T+1 timeline, direct payout from 11 Nov 2024): "
    "https://www.nseclearing.in/clearing-settlement/capital-market ; Core SGF, Nov 2026",
    "SEBI circulars: T+1 (7 Sep 2021), T+0 (21 Mar 2024), margin pledge (25 Feb / 29 Jul 2020), upstreaming of client funds "
    "(8 Jun 2023); SEBI order on Karvy Stock Broking (29 Nov 2019): https://www.sebi.gov.in/sebi_data/attachdocs/nov-2019/1575044648236.pdf",
    "NSE: Trading System, Pre-Open Session (4 Sep 2026), levies; circulars of 27 Feb 2026 (transaction charges) and 31 Mar "
    "2026 (STT); Market Pulse, Dec 2026: https://www.nseindia.com",
    "NSDL: Our Story; NSDL at a Glance (30 Nov 2026); Know Your CAS: https://nsdl.com ; SEBI FAQ on the depository system",
    "SEC press release 2024-62 (21 May 2024): https://www.sec.gov/newsroom/press-releases/2024-62",
    "Business Standard (5 Sep 2022, 7 Dec 2026: demat accounts; 28 Apr 2023: SEBI's final order; 2025: BSE at 150); "
    "Business Today (19 Dec 2026); PTI (2 Dec 2019); Union Budget speech (23 Jul 2024)",
]
DESC = (
    "What actually happens when you buy a share in India, and who holds it? One Rs 10,000 order, followed from the tap in "
    "a broker app to your demat account the next business day: the stockbroker, NSE's order book and price-time "
    "matching, the clearing corporation in the middle, the depository (NSDL / CDSL), T+1 settlement, every rupee on the "
    "contract note, what you own as the beneficial owner, and the guard rails since the Karvy case of 2019, with their "
    "limits. Then vs now: about 7 to 14 days to settle in 2000 (NSE's own review), T+1 today.\n\n"
    "Notes on the figures:\n"
    "- The Rs 10,000 trade and 'four round trips a month' are arithmetic illustrations, not strategies. The contract note "
    "is an example with rates as of 29 Dec 2026 (STT 0.1% each side, unchanged from 1 Apr 2026; NSE Rs 307 per crore each "
    "side from 1 Mar 2026; SEBI Rs 10 per crore; stamp duty 0.015% on the buy from 1 Jul 2020; GST 18%; the DP charge on "
    "a sell). The two brokerage scenarios (zero; Rs 20 or 0.1%, whichever is lower) are as published by large brokers; "
    "no broker is named. Totals, percentages, the trades a second and the multiples are computed.\n"
    "- The 2000 figure counts calendar days; T+n counts business days. All Rs figures are nominal. Demat accounts are "
    "accounts, not people. Capital-gains rates as announced on 23 Jul 2024 (unchanged in Budget 2026); not tax advice.\n"
    "- Karvy is described only as SEBI's orders found (interim order Nov 2019, final order Apr 2023, as reported).\n"
    "- Pages shown are recreations quoting only published words; the phone and app are generic drawings.\n\n"
    "Sources:\n"
    "- NSE: Indian Securities Market Review (2000); trading system and pre-open pages; circulars (27 Feb and 31 Mar 2026); "
    "Market Pulse (Dec 2026)\n"
    "- NSE Clearing: clearing and settlement page (10 Mar 2026); Core SGF (Nov 2026)\n"
    "- SEBI: circulars (2001-2024) and the Karvy order (29 Nov 2019); NSDL (30 Nov 2026); SEC (21 May 2024)\n"
    "- Business Standard (2022-2026), Business Today (19 Dec 2026), PTI (2 Dec 2019), Union Budget (23 Jul 2024)\n\n"
    "Past returns do not predict future returns. Nothing here is a recommendation to buy or sell any security.\n"
    "For education only. Not financial advice. Not affiliated with NSE, BSE, SEBI or any broker.\n\n"
    "#StockMarket #India #Investing #Demat #PersonalFinance"
)
CHAPTERS = [("Settlement: about 7-14 days in 2000, T+1 today", 1), ("Three questions: the holder, the bill, 2019", 7),
            ("The tap: your app is a stockbroker", 13), ("Limit vs market; the 9:00 pre-open; open outcry", 17),
            ("The book: best price first, then the earliest", 26), ("4 crore trades a day; BSE's story", 32),
            ("The middle: the clearing corporation", 40), ("Overnight: T+1, from 9 pm to 3:30 pm", 46),
            ("From T+5 (2001) to T+1 (2023)", 52), ("The vault: NSDL, CDSL and paper certificates", 57),
            ("Who holds your share? The beneficial owner", 63), ("The bill: a Rs 10,000 contract note", 73),
            ("Costs that add up, and capital gains tax", 81), ("A 2019 SEBI order, and the guard rails since", 86),
            ("What no fund covers; five lessons", 97)]
LOC = {
    "es": dict(title="¿Qué pasa al comprar una acción en India? ¿Quién la guarda?",
               summary="Qué ocurre cuando compras una acción en India: una orden de 10.000 rupias, del toque en la app del "
                       "bróker a tu cuenta demat al día hábil siguiente (T+1). El libro de órdenes de NSE, la cámara de "
                       "compensación, el depositario (NSDL / CDSL), cada rupia del contrato y las protecciones, con sus "
                       "límites. Solo con fines educativos; no es asesoramiento financiero."),
    "pt": dict(title="O que acontece ao comprar uma ação na Índia? Quem a guarda?",
               summary="O que acontece quando você compra uma ação na Índia: uma ordem de 10.000 rúpias, do toque no app da "
                       "corretora à conta demat no dia útil seguinte (T+1). O livro de ofertas da NSE, a câmara de "
                       "compensação, o depositário (NSDL / CDSL), cada rúpia da nota de corretagem e as proteções, com seus "
                       "limites. Apenas educativo; não é recomendação de investimento."),
    "hi": dict(title="भारत में शेयर खरीदने पर क्या होता है? शेयर कौन रखता है?",
               summary="भारत में शेयर खरीदने पर असल में क्या होता है: ₹10,000 का एक ऑर्डर, ब्रोकर ऐप पर एक टैप से अगले "
                       "कारोबारी दिन (T+1) आपके डीमैट खाते तक। NSE की ऑर्डर बुक, क्लियरिंग कॉरपोरेशन, डिपॉज़िटरी (NSDL / "
                       "CDSL), कॉन्ट्रैक्ट नोट का हर रुपया, और सुरक्षा के नियम व उनकी सीमाएँ। सिर्फ़ शिक्षा के लिए; निवेश "
                       "सलाह नहीं।"),
    "id": dict(title="Beli Saham di India: Apa yang Terjadi? Siapa Pemegangnya?",
               summary="Apa yang terjadi saat Anda membeli saham di India: satu order Rs 10.000, dari ketukan di aplikasi "
                       "broker ke rekening demat pada hari kerja berikutnya (T+1). Buku order NSE, lembaga kliring, "
                       "kustodian (NSDL / CDSL), setiap rupee di nota transaksi, dan perlindungan beserta batasnya. Hanya "
                       "untuk edukasi; bukan nasihat keuangan."),
    "de": dict(title="Was passiert beim Aktienkauf in Indien? Wer verwahrt sie?",
               summary="Was beim Kauf einer Aktie in Indien wirklich passiert: eine Order über 10.000 Rupien, vom Tippen in "
                       "der Broker-App bis ins Demat-Depot am nächsten Geschäftstag (T+1). Das Orderbuch der NSE, die "
                       "Clearingstelle, die Verwahrstelle (NSDL / CDSL), jede Rupie der Abrechnung und die Schutzregeln samt "
                       "ihrer Grenzen. Nur zur Bildung, keine Anlageberatung."),
    "fr": dict(title="Action achetée en Inde : que se passe-t-il ? Qui la garde ?",
               summary="Ce qui se passe quand on achète une action en Inde : un ordre de 10 000 roupies, du geste dans "
                       "l'appli du courtier au compte demat le jour ouvré suivant (T+1). Le carnet d'ordres de la NSE, la "
                       "chambre de compensation, le dépositaire (NSDL / CDSL), chaque roupie de l'avis d'opéré et les "
                       "protections, avec leurs limites. À but éducatif ; pas un conseil financier."),
}
TAGS = ["what happens when you buy a share", "how stock market works in india", "demat account", "t+1 settlement",
        "nse", "bse", "clearing corporation", "nsdl cdsl", "contract note charges", "stt", "beneficial owner",
        "karvy case", "share market for beginners", "how to buy shares in india", "stock market india", "cas statement"]
seg_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else P / "audio" / "timing.json"
if not seg_path.exists():
    seg_path = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L034/est/audio/timing.json")
tim = json.load(open(seg_path))
seg = {s["id"]: s for s in tim["segments"]}
es0 = round(seg[105]["start"] - 0.4, 3)
meta = {
    "id": "L034_buy_a_stock", "format": "long", "pillar": "markets", "speed": 1.0,
    "lead": meta_old.get("lead", 0.4), "tail": meta_old.get("tail", 8.0), "currency": "INR",
    "airs": "Fri 22 Jan 2027, 23:30 IST (= 2027-01-22T18:00:00Z)",
    "title": TITLE, "description": DESC, "tags": TAGS, "localizations": LOC, "sources": SRC,
    "disclaimer": F.DISCLAIMER,
    "care": ("No broker or app named, shown or ranked; zero brokerage is not zero cost; tariffs are scenarios A / B as "
             "published by large brokers (29 Dec 2026). Karvy only as SEBI found and ordered, attributed and dated, then what "
             "changed and what still matters (check your CAS); never implying brokers in general misuse money. No advice; "
             "the trade is an illustration; tax in one dated line. Settlement safety is not investment safety. Ownership: "
             "you are the beneficial owner; the depository holds the shares in your demat account, in your name. NSE, BSE, "
             "SEBI, NSDL, CDSL in plain type, no logos. Never 'first' on T+1 (Bloomberg: second after China)."),
    "thumbnail": {"big": "7–14 DAYS → T+1", "line": "Who holds your share?", "tag": "ONE ₹10,000 ORDER", "color": "orange",
                  "photo": {"file": "assets/photos/bse_building_mumbai.jpg", "focus": [0.5, 0.4]},
                  "note": "the real thumbnail is the film's own hook frame at thumb_t (tools/film_thumb.py; long films use no "
                          "thumb_cut): station 1A held still at the end of line 2, ABOUT 7–14 DAYS over seven steel tiers "
                          "and seven pale ones, TODAY: one orange tier, T+1, PAID OUT TO YOUR DEMAT BY 3:30 PM lit; stage 4 "
                          "checks it on the render (no motion blur) and LOOKS at the png"},
    "thumb_t": round(seg[2]["end"] - 0.2, 2),
    "chapters": [{"title": t, "line": l} for (t, l) in CHAPTERS],
    "end_screen": {"start": es0, "end": round(es0 + 16.0, 3), "after_line": 104,
                   "note": "the last 16.0 s, from L(105) - 0.4: line 104's 3.6 s gap_after is the turn onto U6 and the "
                           "lift-off to the whole floor; from the end screen's start the world sits about 6-54 % across "
                           "and nothing enters the right 40 % (the dark beyond the floor); lines 105-106 are spoken over "
                           "it (stage 4: chapters/finale.py)"},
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
