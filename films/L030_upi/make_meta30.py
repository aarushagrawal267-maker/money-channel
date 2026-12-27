"""Writes films/L030_upi/meta.json from facts.py and measures the description as pipeline/upload.py builds it (with the
chapters and the photo credits, and the localized descriptions).
   python3 films/L030_upi/make_meta30.py [timing.json]   (default: the film's audio/timing.json)
Stage 1 wrote it (scratchpad tools/make_meta30.py); stage 4 copied it here so rerender_status.sh can re-run it after a status
change (the "Status as of" line is built from facts.FEE_STATUS / CAP_STATUS / STATUS_AS_OF), and updated its notes."""
import contextlib
import io
import json
import pathlib
import sys

ROOT = pathlib.Path("/home/user/money-channel")
P = ROOT / "films" / "L030_upi"
sys.path.insert(0, str(P))
with contextlib.redirect_stdout(io.StringIO()):
    import facts as F
meta_old = json.load(open(P / "meta.json"))
TITLE = "How India's UPI Works: 800 Million Payments a Day"
SRC = [
    "RBI Bulletin, Payment System Indicators (provisional data; issues of 10 Jan 2017 to 25 Nov 2026): https://www.rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=24640",
    "RBI: ATM & Card Statistics, March 2016; Concept Paper on Card Acceptance Infrastructure (8 Mar 2016); Annual Report 2016-17 (30 Aug 2017); Policy Paper on Authorisation of New Retail Payment Systems (21 Jan 2019); Payment System Report (Dec 2025)",
    "NPCI, FAQs on MDR on select UPI (P2M) transactions (15 Sep 2026); NPCI monthly and app-wise data as reported by Business Today and Inc42 (1 Dec and 15 Dec 2026)",
    "PIB Research, UPI: Transforming India's Payment Landscape (24 Aug 2026); PIB / Ministry of Finance, incentive scheme note (24 Mar 2025)",
    "IMF Fintech Note 2025/004, Growing Retail Digital Payments: The Value of Interoperability (25 Jun 2025); IMF Working Paper 23/78 (31 Mar 2023)",
    "ACI Worldwide, Prime Time for Real-Time 2023 (Mar 2023) and 2024 (Apr 2024)",
    "MAS, PayNow-UPI linkage (21 Feb 2023); Reliance Industries media release on Jio (2 Sep 2016)",
    "Union Budget 2026-27 incentive (Inc42, 1 Feb 2026); Payments Council of India (7 Aug 2026); Standing Committee on Finance (13 Aug 2026 reports)",
    "Ministry of Finance, Lok Sabha written replies on users (21 Jul 2026) and fraud (21 Dec 2026), as reported by News On AIR, Free Press Journal and Inc42",
    "Fee deferral: DT Next (13 Oct 2026); 30% cap: Business Today and Inc42 (31 Dec 2024), Inc42 (1 Dec 2026), Free Press Journal (10 Dec 2026)",
]
SRC_SHORT = [
    "RBI Bulletin, Payment System Indicators (provisional; 10 Jan 2017 to 25 Nov 2026)",
    "RBI: ATM & Card Statistics (Mar 2016); Concept Paper on Card Acceptance (8 Mar 2016); Annual Report 2016-17 (30 Aug 2017); Policy Paper (21 Jan 2019)",
    "NPCI MDR FAQ (15 Sep 2026); NPCI data as reported by Business Today and Inc42 (1 and 15 Dec 2026)",
    "PIB Research (24 Aug 2026); PIB / Ministry of Finance incentive note (24 Mar 2025)",
    "IMF Fintech Note 2025/004 (25 Jun 2025); IMF Working Paper 23/78 (31 Mar 2023)",
    "ACI Worldwide, Prime Time for Real-Time 2023 and 2024",
    "MAS (21 Feb 2023); Reliance Industries (2 Sep 2016); Union Budget 2026-27 via Inc42 (1 Feb 2026)",
    "Lok Sabha written replies (21 Jul and 21 Dec 2026), as reported",
    "Fee deferral: DT Next (13 Oct 2026). 30% cap: Business Today, Inc42 (31 Dec 2024), Inc42 (1 Dec 2026)",
]
DESC = (
    "How India's UPI works, and how it grew to more than 800 million payments a day: about 9,500 every second, on average "
    "(November 2026). In March 2016 India had 13.9 lakh card machines; by September 2026 there were 88.6 crore UPI QR "
    "codes. The idea (one address that lets any app reach any bank), the shock of 8 November 2016, the zero shop fee from "
    "2020, the curve to 24.72 billion payments a month, who pays for free UPI, and where it can crack.\n\n"
    "Notes on the figures:\n"
    "- 9,500 a second is November 2026's average (24.72 billion payments in 30 days), not a peak.\n"
    "- \"Reported\" figures are NPCI or government data seen in press reports, because NPCI's own pages could not be "
    "read: October and November 2026, app shares, the 2016 monthly counts (approximate), incentive payouts and the fraud "
    "reply in Parliament.\n"
    "- The 46% (2022) and 49% (2023) shares of the world's real-time payments are ACI Worldwide's figures.\n"
    "- The ₹20,000 crore a year running cost is an industry estimate cited by NPCI.\n"
    f"- Status as of {F.STATUS_AS_OF.title()}: the 0.4% fee on shop payments above ₹2,000 (announced 15 Sep 2026): "
    f"{F.FEE_STATUS.lower()}. The 30% cap on any one app: {F.CAP_STATUS.lower().replace('dec', 'Dec')}. Both can change.\n"
    "- The switchboard, its lamps and the example address are drawn for this video. Apps and banks are named in plain "
    "type only; no logos.\n\n"
    "Sources:\n" + "\n".join("- " + s for s in SRC_SHORT) + "\n\n"
    "For education only. Not financial advice. Not affiliated with NPCI or any app or bank.\n\n"
    "#UPI #DigitalPayments #India #NPCI #IndianEconomy"
)
CHAPTERS = [("9,500 payments a second", 1), ("A cash country: India before UPI", 10), ("NEFT, IMPS and NPCI", 13),
            ("The idea: one address for every bank", 18), ("The 2016 launch", 30),
            ("8 November 2016", 36), ("Zero fee for shops, from 2020", 45), ("The curve: 1 to 25 billion a month", 49),
            ("Smaller payments, everywhere", 62), ("Who pays for free UPI?", 68),
            ("The 0.4% fee: announced, then on hold", 78), ("Outages and fraud", 83), ("Two apps, 77% of payments", 91),
            ("Three lessons", 96)]
LOC = {
    "es": dict(title="Cómo funciona UPI en la India: 800 millones de pagos al día",
               summary="Cómo funciona UPI, el sistema de pagos instantáneos de la India: unos 9.500 pagos por segundo de "
                       "media (noviembre de 2026). En 2016 había 13,9 lakh de datáfonos; en 2026, 88,6 crore de códigos QR "
                       "de UPI. La idea, el choque de 2016, la curva, quién paga lo gratis y dónde puede fallar."),
    "pt": dict(title="Como funciona o UPI da Índia: 800 milhões de pagamentos/dia",
               summary="Como funciona o UPI, o sistema de pagamentos instantâneos da Índia: cerca de 9.500 pagamentos por "
                       "segundo, em média (novembro de 2026). Em 2016 havia 13,9 lakh de maquininhas; em 2026, 88,6 crore de "
                       "códigos QR do UPI. A ideia, o choque de 2016, a curva, quem paga o gratuito e onde pode falhar."),
    "hi": dict(title="भारत का UPI कैसे काम करता है: हर दिन 80 करोड़+ पेमेंट",
               summary="UPI कैसे काम करता है: नवंबर 2026 में औसतन हर सेकंड लगभग 9,500 पेमेंट। मार्च 2016 में देश में 13.9 "
                       "लाख कार्ड मशीनें थीं; सितंबर 2026 तक 88.6 करोड़ UPI QR कोड। एक पता जो किसी भी ऐप को किसी भी बैंक "
                       "से जोड़ता है, 8 नवंबर 2016, ज़ीरो MDR, ग्रोथ, मुफ़्त UPI का ख़र्च (लगभग ₹20,000 करोड़ सालाना, "
                       "इंडस्ट्री अनुमान) और जोखिम।"),
    "id": dict(title="Cara Kerja UPI India: 800 Juta Pembayaran Sehari",
               summary="Cara kerja UPI, sistem pembayaran instan India: rata-rata sekitar 9.500 pembayaran per detik "
                       "(November 2026). Pada 2016 ada 13,9 lakh mesin kartu; pada 2026 ada 88,6 crore kode QR UPI. "
                       "Idenya, guncangan 2016, kurvanya, siapa yang membayar layanan gratis, dan risikonya."),
    "de": dict(title="So funktioniert Indiens UPI: 800 Millionen Zahlungen am Tag",
               summary="Wie UPI funktioniert, Indiens Echtzeit-Zahlungssystem: im Schnitt rund 9.500 Zahlungen pro "
                       "Sekunde (November 2026). 2016 gab es 13,9 Lakh Kartenterminals, 2026 schon 88,6 Crore UPI-QR-Codes. "
                       "Die Idee, der Schock von 2016, die Kurve, wer für das Kostenlose zahlt und wo es Risse gibt."),
    "fr": dict(title="Comment marche l'UPI indien : 800 millions de paiements/jour",
               summary="Comment fonctionne l'UPI, le système de paiement instantané de l'Inde : environ 9 500 paiements par "
                       "seconde en moyenne (novembre 2026). En 2016, 13,9 lakh de terminaux de carte ; en 2026, 88,6 crore de "
                       "QR codes UPI. L'idée, le choc de 2016, la courbe, qui paie la gratuité et les fragilités."),
}
TAGS = ["how upi works", "upi india", "unified payments interface", "upi explained", "npci", "upi 800 million payments a day",
        "who pays for upi", "upi mdr", "digital payments india", "upi growth", "demonetisation upi", "india stack",
        "phonepe google pay market share", "upi fraud", "indian economy", "business explained"]
seg_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else P / "audio" / "timing.json"
assert seg_path.exists(), seg_path
tim = json.load(open(seg_path))
seg = {s["id"]: s for s in tim["segments"]}
es0 = round(seg[101]["start"] - 0.4, 3)
meta = {
    "id": "L030_upi", "format": "long", "pillar": "business", "speed": 1.0,
    "lead": meta_old.get("lead", 0.4), "tail": meta_old.get("tail", 8.0), "currency": "INR",
    "airs": "Wed 13 Jan 2027, 23:30 IST",
    "title": TITLE, "description": DESC, "tags": TAGS, "localizations": LOC,
    "sources": SRC, "disclaimer": F.DISCLAIMER,
    "status": {"fee": F.FEE_STATUS, "cap": F.CAP_STATUS, "as_of": F.STATUS_AS_OF,
               "note": "ON SCREEN and in the description only (facts.py FEE_STATUS / CAP_STATUS / STATUS_AS_OF); the owner's "
                       "coordinator re-checks both before the final render and upload, then re-runs this generator"},
    "thumbnail": {"big": "9,500/SEC", "line": "How UPI works", "tag": "800 MILLION A DAY", "color": "green",
                  "note": "the real thumbnail is the film's own hook frame (tools/film_thumb.py at thumb_t = E(3) + 0.3: "
                          "position 1A held still through line 3's pause, 9,500 / PAYMENTS EVERY SECOND, the 87 green lamps "
                          "and 87%, ₹0 lit, the call meter running; checked at 540 px wide in stage 4)"},
    "chapters": [{"title": t, "line": l} for t, l in CHAPTERS],
    "end_screen": {"start": es0, "end": round(es0 + 16.0, 3), "after_line": 100,
                   "note": "the last 16.0 s, from L(101) - 0.4: line 100's 3.6 s gap_after is the turn onto U6 and the "
                           "lift-off to the whole switchboard; from the end screen's start the board sits about 6.5-54.5 % "
                           "across and nothing enters the right 40 % (the plain dark wall); lines 101-102 are spoken over it: "
                           "the board dark on 'Ten', ablaze on 'Now', 1A's call meter and its big twin under the board glow on "
                           "'nine', the board settles on 'run'; the closing line (F.DISCLAIMER, two rows) under the board, left "
                           "of 56 %; the end captions centred under the board (burn_captions_end.py) (chapters/finale.py)"},
    "thumb_t": round(seg[3]["end"] + 0.3, 2),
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
loc_max = max(len((v["summary"].strip() + "\n\n" + d).strip().encode()) for v in LOC.values())   # as upload.build_body
print("localized descriptions (summary + the English description), the longest:", loc_max, "bytes")
assert len(DESC.encode()) < 3600 and len(d.encode()) <= 4700 and loc_max <= 5000, (len(d.encode()), loc_max)
