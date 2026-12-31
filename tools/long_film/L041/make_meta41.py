"""Writes films/L041_home_loan/meta.json from facts.py and the timing, and measures the description as pipeline/upload.py
builds it (photo credits + chapters added).  python3 make_meta41.py [timing.json]
(default: the film's audio/timing.json, else the estimated scratch copy). Re-run after any timing change (it keeps
meta.json's lead / tail / thumb_t)."""
import contextlib, io, json, pathlib, sys
ROOT = pathlib.Path("/home/user/money-channel")
P = ROOT / "films" / "L041_home_loan"
sys.path.insert(0, str(P))
with contextlib.redirect_stdout(io.StringIO()):
    import facts as F
meta_old = json.load(open(P / "meta.json"))
TITLE = F.TITLE_IDEA                                     # "Home Loan EMI Explained: Why ₹50 Lakh Costs ₹1.04 Crore"
assert len(TITLE) <= 60 and "Nearly" not in TITLE and TITLE.startswith("Home Loan EMI")
assert round(F.TOTAL_PAID / F.CRORE, 2) == 1.04 and F.TOTAL_PAID > F.CRORE and F.P == 50 * F.LAKH
SRC = [
    "RBI circular RBI/2019-20/53, External Benchmark Based Lending, 4 Sep 2019: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11677",
    "RBI (Commercial Banks - Interest Rates on Advances) Directions, 2025, 28 Nov 2025: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13149",
    "RBI (Interest Rate on Advances) (Amendment Directions), 2025, 29 Sep 2025 (in force 1 Oct 2025): https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12902",
    "RBI, Statement on Developmental and Regulatory Policies, 10 Aug 2023: https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=56174",
    "RBI, edited transcript of the monetary policy press conference of 10 Aug 2023: https://www.rbi.org.in/Scripts/BS_SpeechesView.aspx?Id=1378",
    "RBI circular RBI/2023-24/55, Reset of Floating Interest Rate on EMI based Personal Loans, 18 Aug 2023: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12529",
    "RBI (Commercial Banks - Responsible Business Conduct) Directions, 2025 (updated 1 Oct 2026): https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13140",
    "RBI circulars on pre-payment charges, 5 Jun 2012, 7 May 2014, 2 Aug 2019: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=7258 ; Id=8868 ; Id=11646",
    "RBI (Pre-payment Charges on Loans) Directions, 2025, 2 Jul 2025: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12878",
    "RBI (Commercial Banks - Credit Facilities) Directions, 2025 (updated 1 Oct 2026), para 111 and 113: https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13156",
    "RBI MPC resolutions, 4 May 2022 to 4 Dec 2026: https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=64116",
    "SBI, External Benchmark based Lending Rate and EBLR history (15 Dec 2026): https://sbi.bank.in/web/interest-rates/eblr-historical-data",
    "SBI, Home Loans Interest Rates (Current), w.e.f. 15 Dec 2026: https://sbi.bank.in/web/interest-rates/interest-rates/loan-schemes-interest-rates/home-loans-interest-rates-current",
    "RBI Bulletin, Table 15, Deployment of Gross Bank Credit by Major Sectors, 25 Nov 2026: https://www.rbi.org.in/Scripts/BS_ViewBulletin.aspx?Id=24606",
    "The Income-tax Act, 2025 (No. 30 of 2025), in force 1 Apr 2026; ICAI, Income Tax Act, 2025 with mapping to the 1961 Act, Apr 2026: https://assets.studycafe.in/uploads/2026/04/Income-Tax-Act-2025.pdf",
    "Ministry of Finance, Memorandum to the Finance Bill, 2023 (the new regime as default): https://www.indiabudget.gov.in/budget2023-24/doc/memo.pdf",
]
DESC = (
    "Home loan EMI explained: why does a ₹50 lakh home loan cost about ₹1.04 crore? This explainer takes one 20-year loan "
    "apart: how the EMI is built (interest is charged on what is still owed, so early EMIs are mostly interest), why ten "
    "years of payments clear less than a third of the loan, what a longer tenure costs, who moves a floating rate (the "
    "RBI repo rate and the external benchmark rule), the tenure-creep trap and the RBI's 2023 reset rules, prepayment, and "
    "the tax rules, with dates.\n\n"
    "Notes on the figures:\n"
    "- The loan is an ILLUSTRATION, not anyone's real loan: ₹50 lakh, 20 years, 8.5% floating, rate unchanged unless stated, "
    "principal and interest only (no fees, insurance or taxes). 8.5% is a round rate inside SBI's home-loan card range of "
    "8.00%-9.30% (SBI, 15 Dec 2026).\n"
    "- Computed here: the EMI of ₹43,391 and ₹1.04 crore over 240 EMIs; the EMI splits; year 1; EMI 143 and EMI 166; paid "
    "vs owed after 10 years; the 20/25/30-year and 8%/9% comparisons; each rate step; the 2022-23 tenure-creep "
    "illustration (arithmetic only: lenders cap tenure by policy); the ₹5 lakh prepayment; the minimum own money under the "
    "RBI's 80% cap.\n"
    "- Dated figures: repo rate 6.00% as of December 2026 (RBI, 4 Dec 2026); SBI's EBLR 8.65% and card rates (15 Dec 2026); "
    "bank housing loans ₹34.92 lakh crore (30 Sep 2026, RBI Bulletin); tax rules for the tax year 2026-27 (Income-tax Act, "
    "2025, in force 1 Apr 2026). Rates and tax rules change: the RBI decides again on 5 Feb 2027 and the Union Budget can "
    "propose tax changes.\n"
    "- SBI is named only as the source of dated published rates.\n\n"
    "Sources (short): RBI circulars and directions on external benchmarks (4 Sep 2019; 28 Nov 2025; 1 Oct 2025), EMI reset "
    "(10 and 18 Aug 2023), pre-payment charges (2012, 2014, 2019, 2 Jul 2025), loan-to-value caps (updated 1 Oct 2026) and "
    "the Key Facts Statement; RBI MPC resolutions (May 2022 to 4 Dec 2026); SBI EBLR history and home-loan rates (15 Dec "
    "2026); RBI Bulletin, 25 Nov 2026; Income-tax Act, 2025 and ICAI's mapping (Apr 2026); Finance Bill 2023 memorandum.\n\n"
    "For education only. Not financial advice. No lender is recommended.\n\n"
    "#HomeLoan #EMI #HomeLoanEMI #RBI #PersonalFinanceIndia"
)
CHAPTERS = [("Why ₹50 lakh costs ₹1.04 crore", 1), ("Three questions", 9), ("Inside one EMI", 12),
            ("EMI 1, EMI 2 and year one", 16), ("240 EMIs: when principal wins", 22),
            ("The tenure trade: 20, 25 or 30 years", 27), ("The RBI's cap on borrowing", 34),
            ("Who moves your rate: repo and EBLR", 39), ("What one rate step does", 47), ("The tenure-creep trap", 52),
            ("The RBI's 2023 reset rules", 59), ("Paying early: the rules", 66), ("One ₹5 lakh part-prepayment", 70),
            ("2025-26: one rise, two prices", 76), ("Tax: sections 22, 123 and 202", 82), ("Scale, then habits (not advice)", 87),
            ("Back to ₹50 lakh and ₹1.04 crore", 93)]
LOC = {
    "es": dict(title="EMI de una hipoteca en India: ₹50 lakh cuestan ₹1,04 crore",
               summary="Cómo funciona un préstamo hipotecario en India, con un ejemplo ILUSTRATIVO (₹50 lakh, 20 años, 8,5% "
                       "variable): por qué las primeras cuotas son casi todo intereses, el plazo, el tipo repo del RBI, la "
                       "trampa del plazo que se alarga, el prepago y los impuestos, con fechas. Solo con fines educativos; no es "
                       "asesoramiento financiero."),
    "pt": dict(title="EMI do financiamento na Índia: ₹50 lakh viram ₹1,04 crore",
               summary="Como funciona um empréstimo para casa na Índia, com um exemplo ILUSTRATIVO (₹50 lakh, 20 anos, 8,5% "
                       "variável): por que as primeiras prestações são quase só juros, o prazo, a taxa repo do RBI, a armadilha "
                       "do prazo que se estica, o pré-pagamento e os impostos, com datas. Apenas educativo; não é "
                       "aconselhamento financeiro."),
    "hi": dict(title="होम लोन EMI समझिए: ₹50 लाख का लोन ₹1.04 करोड़ क्यों बनता है",
               summary="भारत में होम लोन कैसे काम करता है, एक उदाहरण के साथ (₹50 लाख, 20 साल, 8.5% फ़्लोटिंग; ILLUSTRATION): "
                       "शुरुआती EMI में ज़्यादातर ब्याज क्यों होता है, अवधि, RBI का रेपो रेट, बढ़ती अवधि का जाल, प्रीपेमेंट और "
                       "टैक्स के नियम, तारीख़ों के साथ। सिर्फ़ शिक्षा के लिए; यह वित्तीय सलाह नहीं है।"),
    "id": dict(title="Cicilan KPR di India: Kenapa ₹50 Lakh Jadi ₹1,04 Crore",
               summary="Cara kerja kredit rumah di India dengan satu contoh ILUSTRASI (₹50 lakh, 20 tahun, bunga mengambang "
                       "8,5%): mengapa cicilan awal hampir semuanya bunga, tenor, suku bunga repo RBI, jebakan tenor yang "
                       "memanjang, pelunasan dipercepat, dan pajak, dengan tanggal. Hanya untuk edukasi; bukan nasihat keuangan."),
    "de": dict(title="Kreditrate in Indien: Warum ₹50 Lakh ₹1,04 Crore kosten",
               summary="Wie ein Immobilienkredit in Indien funktioniert, an einem BEISPIEL (₹50 Lakh, 20 Jahre, 8,5 % variabel): "
                       "warum die ersten Raten fast nur Zinsen sind, die Laufzeit, der Repo-Satz der RBI, die Falle der "
                       "verlängerten Laufzeit, Sondertilgung und Steuern, mit Datum. Nur zur Bildung; keine Finanzberatung."),
    "fr": dict(title="Prêt immobilier en Inde : ₹50 lakh coûtent ₹1,04 crore",
               summary="Comment fonctionne un prêt immobilier en Inde, sur un exemple ILLUSTRATIF (₹50 lakh, 20 ans, 8,5 % "
                       "variable) : pourquoi les premières mensualités sont surtout des intérêts, la durée, le taux repo de la "
                       "RBI, le piège de la durée qui s'allonge, le remboursement anticipé et les impôts, avec les dates. À but "
                       "éducatif ; pas un conseil financier."),
}
TAGS = ["home loan emi explained", "home loan emi", "how home loan works", "home loan interest", "emi calculation formula",
        "reducing balance emi", "home loan tenure", "repo rate home loan", "eblr", "rbi repo rate 2026",
        "home loan prepayment", "home loan tenure increase", "section 24b home loan", "income tax act 2025 home loan",
        "50 lakh home loan emi", "personal finance india"]
seg_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else P / "audio" / "timing.json"
if not seg_path.exists():
    seg_path = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L041/est/audio/timing.json")
tim = json.load(open(seg_path))
seg = {s["id"]: s for s in tim["segments"]}
es0 = round(seg[93]["start"] - 0.4, 3)
meta = {
    "id": "L041_home_loan", "format": "long", "pillar": "financing_traps", "speed": 1.0,
    "lead": meta_old.get("lead", 0.4), "tail": meta_old.get("tail", 5.0), "currency": "INR (lakh / crore)",
    "airs": "Mon 8 Feb 2027, 23:30 IST (= 2027-02-08T18:00:00Z)",
    "title": TITLE, "title_alternates": list(F.TITLE_ALTERNATES),
    "description": DESC, "tags": TAGS, "localizations": LOC, "sources": SRC,
    "disclaimer": "For education only. Not financial advice. No lender is recommended.",
    "care": ("No advice for any person: habits and questions, never 'prepay', 'choose fixed / floating', 'pick a shorter "
             "tenure', 'pick this regime' or 'switch banks'. No lender recommended: SBI only as the source of dated published "
             "rates (no logo, no branch, no comparison). Every loan figure labelled ILLUSTRATION / COMPUTED with its "
             "assumptions; the 2022-23 case 'arithmetic only; lenders cap tenure by policy'. Every 'today' figure dated on "
             "screen; the voice never says today / now / currently / this year about a rate or a tax rule (the RBI decides on "
             "5 Feb 2027, three days before airing). Rules with their dates and limits; quotes exact, attributed and dated, "
             "RBI officials not named. Tax as dated facts (sections 22, 123 with Schedule XV, 202), no regime advice, no rupee "
             "tax savings for the example. No fear-mongering (rates also fell in 2025). No politics."),
    "photos": "See photos.json (stage 1).",
    "thumbnail": {"big": "₹50 LAKH → ₹1.04 CRORE", "line": "Home loan EMI explained", "tag": "ILLUSTRATION · 20 YEARS · 8.5%",
                  "color": "society green", "photo": None,
                  "note": "the real thumbnail is the film's own hook frame at thumb_t (tools/film_thumb.py): station 1A with "
                          "WHY DOES ₹50 LAKH / COST ₹1.04 CRORE?, the two bars on one scale with the red-oxide interest "
                          "block and ₹54.1 LAKH landed. Stage 4 picks the frame on the render and LOOKS at the png"},
    "thumb_t": meta_old.get("thumb_t", round(seg[6]["end"] - 0.2, 1)),
    "chapters": [{"title": t, "line": l} for (t, l) in CHAPTERS],
    "end_screen": {"start": es0, "end": round(es0 + 16.0, 3), "after_line": 92,
                   "note": "the last 16.0 s, from L(93) - 0.4: line 92's 3.0 s gap_after is the turn onto U6 and the lift-off "
                           "to the whole stairwell; from the end screen's start the world sits about 6-54 % across and nothing "
                           "enters the right 40 %; lines 93-94 are spoken over it (stage 4: chapters/finale.py)"},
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
# (P02's credit json sits beside the photo in the film's assets, not in the repo's assets/photos)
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
