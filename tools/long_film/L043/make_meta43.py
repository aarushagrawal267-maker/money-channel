"""Writes films/L043_sip_explained/meta.json from facts.py and the timing, and measures the description as pipeline/upload.py
builds it (photo credits + chapters added).  python3 make_meta43.py [timing.json]
(default: the film's audio/timing.json, else the estimated scratch copy). Re-run after any timing change (it keeps
meta.json's lead / tail / thumb_t)."""
import contextlib, io, json, pathlib, sys
ROOT = pathlib.Path("/home/user/money-channel")
P = ROOT / "films" / "L043_sip_explained"
sys.path.insert(0, str(P))
with contextlib.redirect_stdout(io.StringIO()):
    import facts as F
meta_old = json.load(open(P / "meta.json"))
TITLE = "How Does SIP Work? ₹10,000 a Month: ₹15 Lakh or ₹41 Lakh"
assert len(TITLE) <= 60 and TITLE.startswith("How Does SIP Work") and round(F.WORST10["value"] / F.LAKH) == 15
assert round(F.BEST10["value"] / F.LAKH) == 41 and F.SIP == 10_000
SRC = [
    "NSE Indices, Historical Data, Total Returns Index, Nifty 50 (daily closes 30 Jun 1999 - 31 Dec 2026, read 31 Dec 2026): https://www.niftyindices.com/reports/historical-data",
    "NSE Indices, Nifty 50 factsheet dated 31 Dec 2026: https://www.niftyindices.com/Factsheet/ind_nifty50.pdf",
    "NSE Indices, Total Returns Index concept: https://www.niftyindices.com/resources/index-concepts/total-return-index",
    "AMFI, SIP data (November 2026; month-wise contributions and accounts), read 31 Dec 2026: https://www.amfiindia.com/mutual-fund",
    "AMFI Monthly Note, November 2026 (with Crisil Intelligence): https://www.amfiindia.com/uploads/AMFI_Monthly_Note_Nov2026_de9a67eb76.pdf",
    "AMFI Monthly Report, November 2026: https://portal.amfiindia.com/spages/amnov2026repo.pdf",
    "AMFI investor education (Mutual Funds Sahi Hai), SIP and Step-Up SIP calculators: https://www.mutualfundssahihai.com/calculators/sip-calculator",
    "SEBI (Mutual Funds) Regulations, 2026 (in force 1 Apr 2026; last amended 10 Oct 2026): https://www.sebi.gov.in/sebi_data/attachdocs/oct-2026/1792659909505.pdf",
    "SEBI circular, Borrowing by Mutual Funds, 13 Mar 2026: https://www.sebi.gov.in/sebi_data/attachdocs/mar-2026/1773399435433.pdf",
    "SEBI Master Circular for Mutual Funds, 20 Mar 2026: https://www.sebi.gov.in/legal/master-circulars/mar-2026/master-circular-for-mutual-funds_100491.html",
    "SEBI consultation paper on Total Expense Ratio, 18 May 2023: https://www.sebi.gov.in/sebi_data/attachdocs/may-2023/1684756281533.pdf",
    "SEBI Annual Report 2025-26, Chapter 5 (Aug 2026): https://www.sebi.gov.in/reports-and-statistics/publications/aug-2026/Chapter%2005.pdf",
    "ICAI, Income Tax Act, 2025 (as amended by the Finance Act, 2026), Apr 2026: https://assets.studycafe.in/uploads/2026/04/Income-Tax-Act-2025.pdf",
    "PIB (Ministry of Finance), CBDT FAQs on capital gains, 24 Jul 2024: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2036604",
    "MoSPI CPI API, All-India CPI (Combined, General, 2012 = 100), read 31 Dec 2026: https://api.mospi.gov.in/api/cpi/getCPIIndex?base_year=2012&year=2020&state_code=99&sector_code=3&group_code=0&Format=JSON",
    "FINRA, The Benefits and Limitations of Dollar-Cost Averaging, 19 May 2026: https://www.finra.org/investors/insights/dollar-cost-averaging",
    "Morningstar, Mind the Gap 2026 (US funds and ETFs), 5 Aug 2026: https://www.morningstar.com/content/cs-assets/v3/assets/blt9415ea4cc4157833/blt852a4301adc2f5db/6a7373d51f7b5ae2da78e1e8/US_Mind_the_Gap_2026.pdf",
    "Fulkerson, Jordan, Riley, Yan, Financial Analysts Journal 82(3), 12 May 2026: https://rpc.cfainstitute.org/research/financial-analysts-journal/2026/bad-timing-does-not-cost-investors-funds-returns",
]
DESC = (
    "How does SIP work? The same ₹10,000 a month put into India's Nifty 50 index for exactly ten years grew to about ₹40.8 "
    "lakh from October 2000 to September 2010, but to about ₹15.2 lakh from April 2010 to March 2020. ₹12 lakh went in both "
    "times. These are past index results, not a fund, before costs and tax. This SIP explained video shows how a systematic "
    "investment plan in a mutual fund actually works: units and NAV, the trust behind a fund, rupee-cost averaging (what it "
    "does and does not do), the maths of time, all 211 ten-year windows since 1999, expense ratios, direct vs regular plans, "
    "tax on gains, and why stopping a SIP is not selling.\n\n"
    "Notes on the figures:\n"
    "- Real windows are COMPUTED from NSE Indices' daily Nifty 50 Total Return Index to 31 Dec 2026: ₹10,000 on the first "
    "trading day of each month, valued at the last close; returns are XIRR, nominal, before fees, costs and tax. An index is "
    "not a fund. Best ten years: Oct 2000 - Sep 2010 (23.2% a year). Worst: Apr 2010 - Mar 2020 (4.6% a year, ending in the "
    "March 2020 crash, below CPI inflation of about 5.9% a year). Of 211 ten-year windows (Jul 1999 - Dec 2026) none lost "
    "money, the median made 13.5% a year and 5 made under 8%. One five-year window lost money.\n"
    "- Illustrations, not forecasts: an assumed steady 10% a year (8% and 12% shown), by AMFI's calculator method (payments at "
    "the start of each month, annual rate / 12). The averaging example uses made-up prices (₹10 to ₹25).\n"
    "- Also computed: the per-account average (about ₹3,200 a month; accounts, not people), ratios, the lump sum vs SIP count "
    "(223 of 319 past twelve-month windows, with waiting cash earning nothing) and the one-point cost gap.\n"
    "- The latest decade (Jan 2017 - Dec 2026) made 11.8% a year (past index, computed). AMFI's October 2026 count: 59.12 lakh "
    "SIPs discontinued or completed vs 50.68 lakh new (three failed instalments in a row count as a stop; completed tenures are "
    "included; no reasons are recorded). The timing-gap studies (Morningstar about 1.2 points a year, FAJ about 0.1) use US "
    "data and disagree.\n"
    "- Dated: SIP data for November 2026 (AMFI, released 10 Dec 2026); expense-ratio caps in force since 1 Apr 2026 (SEBI "
    "(Mutual Funds) Regulations, 2026); the direct vs regular gap is SEBI data for FY 2021-22 (published May 2023); tax: rates "
    "since 23 Jul 2024, the law as it stood in Dec 2026, before surcharge and cess; a Union Budget can change it.\n\n"
    "Sources (short): NSE Indices (Nifty 50 TRI historical data; factsheet, 31 Dec 2026); AMFI (SIP data, Nov 2026; monthly "
    "note; Mutual Funds Sahi Hai calculators); SEBI (Mutual Funds) Regulations, 2026; SEBI Master Circular (20 Mar 2026); SEBI "
    "TER consultation paper (18 May 2023); SEBI Annual Report 2025-26; Income-tax Act, 2025 (ICAI, Apr 2026); CBDT FAQs (PIB, 24 "
    "Jul 2024); MoSPI CPI; FINRA (19 May 2026); Morningstar, Mind the Gap 2026 (US data, decade to Dec 2025; 5 Aug 2026); "
    "Financial Analysts Journal (US data, 12 May 2026).\n\n"
    "For education only. Not financial advice. No fund, AMC, app or platform is named or recommended.\n\n"
    "#SIP #MutualFunds #SIPExplained #Nifty50 #PersonalFinanceIndia"
)
CHAPTERS = [("SIP explained: ₹15 lakh or ₹41 lakh", 1), ("Three open questions", 8),
            ("What an SIP is: units, NAV, 3 pm cut-off", 12), ("Where the money sits: the trust", 18), ("SIP money in India, Nov 2026", 22),
            ("Rupee-cost averaging, honestly", 25), ("The real 2008 unit path", 34), ("Lump sum vs SIP", 36),
            ("The maths of time: 10, 20, 30 years", 41), ("Starting later, and a 5% step-up", 46),
            ("All 211 ten-year windows", 54), ("2008, and the March 2020 end", 58), ("Expense ratios: direct vs regular", 67),
            ("Tax on equity fund gains", 74), ("The latest decade, SIP stops, and stopping vs selling", 78),
            ("Habits and questions, not advice", 87), ("Recap: ₹40.8 lakh vs ₹15.2 lakh, and 211 windows", 94)]
LOC = {
    "es": dict(title="¿Cómo funciona un SIP? ₹10.000 al mes: ₹15 o ₹41 lakh",
               summary="Cómo funciona de verdad un SIP (plan de inversión sistemática) en un fondo indio: los mismos ₹10.000 al "
                       "mes en el índice Nifty 50 durante diez años dieron unos ₹40,8 lakh (oct 2000 - sep 2010) o ₹15,2 lakh "
                       "(abr 2010 - mar 2020). Datos pasados del índice, no de un fondo, antes de costes e impuestos. Unidades y "
                       "NAV, promediado, el tiempo, costes e impuestos, con fechas. Solo con fines educativos; no es "
                       "asesoramiento financiero."),
    "pt": dict(title="Como funciona o SIP? ₹10.000 por mês: ₹15 ou ₹41 lakh",
               summary="Como um SIP (plano de investimento sistemático) num fundo indiano funciona de fato: os mesmos ₹10.000 "
                       "por mês no índice Nifty 50 por dez anos viraram cerca de ₹40,8 lakh (out 2000 - set 2010) ou ₹15,2 lakh "
                       "(abr 2010 - mar 2020). Dados passados do índice, não de um fundo, antes de custos e impostos. Cotas e "
                       "NAV, média de custo, o tempo, custos e impostos, com datas. Apenas educativo; não é aconselhamento "
                       "financeiro."),
    "hi": dict(title="SIP कैसे काम करता है? ₹10,000 महीना: ₹15 लाख या ₹41 लाख",
               summary="म्यूचुअल फ़ंड में SIP असल में कैसे काम करता है: Nifty 50 इंडेक्स में दस साल तक हर महीने वही ₹10,000 "
                       "अक्टूबर 2000 - सितंबर 2010 में लगभग ₹40.8 लाख और अप्रैल 2010 - मार्च 2020 में लगभग ₹15.2 लाख बने। "
                       "ये इंडेक्स के पुराने नतीजे हैं, किसी फ़ंड के नहीं, लागत और टैक्स से पहले। यूनिट और NAV, औसत लागत, समय "
                       "का गणित, लागत और टैक्स, तारीख़ों के साथ। सिर्फ़ शिक्षा के लिए; यह वित्तीय सलाह नहीं है।"),
    "id": dict(title="Bagaimana SIP Bekerja? ₹10.000 Sebulan: ₹15 atau ₹41 Lakh",
               summary="Cara kerja SIP (rencana investasi sistematis) di reksa dana India: ₹10.000 yang sama setiap bulan di "
                       "indeks Nifty 50 selama sepuluh tahun menjadi sekitar ₹40,8 lakh (Okt 2000 - Sep 2010) atau ₹15,2 lakh "
                       "(Apr 2010 - Mar 2020). Data indeks masa lalu, bukan reksa dana, sebelum biaya dan pajak. Unit dan NAV, "
                       "rata-rata biaya, waktu, biaya dan pajak, dengan tanggal. Hanya untuk edukasi; bukan nasihat keuangan."),
    "de": dict(title="Wie funktioniert SIP? ₹10.000 im Monat: ₹15 oder ₹41 Lakh",
               summary="Wie ein SIP (Sparplan) in einem indischen Fonds wirklich funktioniert: dieselben ₹10.000 im Monat im "
                       "Index Nifty 50 über zehn Jahre wurden zu etwa ₹40,8 Lakh (Okt 2000 - Sep 2010) oder ₹15,2 Lakh (Apr "
                       "2010 - Mär 2020). Vergangene Indexdaten, kein Fonds, vor Kosten und Steuern. Anteile und NAV, "
                       "Durchschnittskosten, Zeit, Kosten und Steuern, mit Datum. Nur zur Bildung; keine Finanzberatung."),
    "fr": dict(title="Comment marche un SIP ? 10 000 ₹ par mois : 15 ou 41 lakhs",
               summary="Comment fonctionne vraiment un SIP (plan d'investissement programmé) dans un fonds indien : les mêmes "
                       "10 000 ₹ par mois dans l'indice Nifty 50 pendant dix ans sont devenus environ 40,8 lakhs (oct. 2000 - "
                       "sept. 2010) ou 15,2 lakhs (avr. 2010 - mars 2020). Données passées de l'indice, pas d'un fonds, avant "
                       "frais et impôts. Parts et NAV, coût moyen, temps, frais et impôts, avec les dates. À but éducatif ; "
                       "pas un conseil financier."),
}
TAGS = ["how does sip work", "sip explained", "what is sip", "sip mutual fund", "systematic investment plan", "sip returns",
        "nifty 50 sip returns", "rupee cost averaging", "lump sum vs sip", "sip calculator", "step up sip", "expense ratio",
        "direct vs regular mutual fund", "mutual fund tax india", "stop sip", "personal finance india"]
seg_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else P / "audio" / "timing.json"
if not seg_path.exists():
    seg_path = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L043/est/audio/timing.json")
tim = json.load(open(seg_path))
seg = {s["id"]: s for s in tim["segments"]}
es0 = round(tim["total_duration"] - 16.0, 3)
meta = {
    "id": "L043_sip_explained", "format": "long", "pillar": "money_math", "speed": 1.0,
    "lead": meta_old.get("lead", 0.4), "tail": meta_old.get("tail", 5.0), "currency": "INR (lakh / crore)",
    "airs": "Fri 12 Feb 2027, 23:30 IST (= 2027-02-12T18:00:00Z)",
    "title": TITLE, "title_alternates": [F.TITLE_IDEA] + list(F.TITLE_ALTERNATES),
    "description": DESC, "tags": TAGS, "localizations": LOC, "sources": SRC,
    "disclaimer": "For education only. Not financial advice.",
    "care": ("No advice as instructions: habits and questions only, never 'start a SIP', 'choose direct', 'switch', 'stop' or "
             "'don't stop'; no fund, AMC, app, platform, broker, bank or distributor named or shown; no logos. No promise or "
             "forecast: every assumed rate stamped ILLUSTRATION; real windows stamped PAST · INDEX, NOT A FUND · BEFORE COSTS AND "
             "TAX · COMPUTED. Averaging honestly (what it does and does not do; the lump-sum comparison with its conditions and "
             "FINRA's flip side). Stopping is not selling. No shaming (discontinued includes completed tenures; no cause guessed). "
             "The gap studies together (Morningstar 1.2 with FAJ 0.10; both US). Costs: caps are maximums, extras on top, 'cut in "
             "April 2026', the direct vs regular gap dated FY 2021-22, no judgement of distributors. Nominal vs real. No politics. "
             "Every 'today' figure dated on screen; the voice never says today / now / currently / this year / this month about "
             "a figure or rule (AMFI's January 2027 data lands 9-11 Feb 2027; the Union Budget 2027-28 is due about 1 Feb 2027)."),
    "photos": "See photos.json: no photograph on screen (P01, Dalal Street, was planned but left out: the film is drawn); four RECREATION cards R1-R4 (AMFI's definition, FINRA, AMFI's calculator disclaimer, AMFI's SIP-table footnote).",
    "thumbnail": {"big": "₹15 LAKH OR ₹41 LAKH", "line": "Same ₹10,000 a month, ten years", "tag": F.A_TAG,
                  "color": "vermilion", "photo": None,
                  "note": "the real thumbnail is the film's own hook frame at thumb_t (tools/film_thumb.py): station 1A with both "
                          "bins risen (₹40.8 LAKH / ₹15.2 LAKH), the red chalk line at ₹12 LAKH PUT IN, BOTH, 2.7× and the slate "
                          "PAST · 10 YEARS · INDEX, NOT A FUND (required on the thumbnail). Stage 4 picks the frame on the render "
                          "and LOOKS at the png"},
    "thumb_t": meta_old.get("thumb_t", round(seg[5]["end"] + 0.15, 1)),
    "chapters": [{"title": t, "line": l} for (t, l) in CHAPTERS],
    "end_screen": {"start": es0, "end": round(es0 + 16.0, 3), "after_line": 93,
                   "note": "the last 16.0 s of the film (tail set by set_tail43.py so it starts at L(94) - 0.4): line 93's 3.0 s "
                           "gap_after is the turn onto U6 and the lift-off to the whole godown, parked about 6-54 % across from "
                           "L(94) - 0.45; lines 94-96 are all spoken over it; from the end screen's start nothing enters the "
                           "right 40 % (stage 4: chapters/finale.py)"},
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
import re as _re
assert not _re.search(r"\b(now|today|current|currently|this year)\b", DESC, _re.I), "undated word in the description"
assert len(DESC.encode()) < 3600 and len(d.encode()) <= 4700
