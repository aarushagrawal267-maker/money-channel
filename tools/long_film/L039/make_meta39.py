"""Writes films/L039_rupee_vs_dollar/meta.json from facts.py and the timing, and measures the description as
pipeline/upload.py builds it (photo credits + chapters added).  python3 make_meta39.py [timing.json]
(default: the film's audio/timing.json, else the estimated scratch copy). Re-run after any timing change (it keeps
meta.json's lead / tail / thumb_t)."""
import contextlib, io, json, pathlib, sys
ROOT = pathlib.Path("/home/user/money-channel")
P = ROOT / "films" / "L039_rupee_vs_dollar"
sys.path.insert(0, str(P))
with contextlib.redirect_stdout(io.StringIO()):
    import facts as F
meta_old = json.load(open(P / "meta.json"))
TITLE = F.TITLE_IDEA                                   # "Why Does the Rupee Keep Falling? And Is a Weaker Rupee Bad?" (59)
assert len(TITLE) <= 60 and TITLE.startswith("Why Does the Rupee Keep Falling")
SRC = [
    "RBI, FAQ 'Exchange Rate - 1945-1971', 15 Sep 2016: https://rbi.org.in/Scripts/FAQDisplay.aspx?Id=118",
    "RBI History, Chronology of Events (1935-49, 1960s, 1991): https://rbi.org.in/Scripts/chro_1960.aspx and https://rbi.org.in/Scripts/chro_1991.aspx",
    "RBI, Report on Currency and Finance 2002-03, ch. VII 'Foreign Exchange Reserves', 28 Jan 2004: https://www.rbi.org.in/scripts/PublicationsView.aspx?id=10847",
    "Ministry of Finance, Economic Survey 1991-92, ch. 2 'The Payments Crisis'; Economic Survey 1993-94, ch. 5: https://www.indiabudget.gov.in/budget_archive/",
    "Union Budget speeches, 24 Jul 1991 and 29 Feb 1992: https://www.indiabudget.gov.in/doc/bspeech/bs199192.pdf",
    "RBI reference rate archive (to Jul 2018): https://www.rbi.org.in/scripts/ReferenceRateArchive.aspx; FBIL USD/INR reference rates (read 31 Dec 2026): https://www.fbil.org.in",
    "Federal Reserve H.10 via FRED (DEXINUS, AEXINUS), US CPI-U (CPIAUCNS), Brent, broad dollar index, fed funds target (read 31 Dec 2026): https://fred.stlouisfed.org",
    "World Bank WDI (official exchange rate, CPI, remittances, reserves), updated 16 Dec 2026: https://data.worldbank.org",
    "RBI, 'Macroeconomic and Monetary Developments: Third Quarter Review 2013-14', 28 Jan 2014: https://rbi.org.in/Scripts/PublicationsView.aspx?id=15709",
    "RBI, balance of payments releases, 8 Jun 2026 and 1 Dec 2026; Weekly Statistical Supplement, 25 Dec 2026 (as on 18 Dec 2026): https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=64256",
    "RBI, Governor's statements, 5 Jun 2026 and 4 Dec 2026; circular 'Swap Facility for FCNR (B) Deposits', 8 Jun 2026: https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13468",
    "RBI Bulletin, NEER/REER table, 23 Oct 2026; software exports survey 2025-26, 18 Sep 2026: https://www.rbi.org.in",
    "Federal Reserve FOMC statements, 16 Sep and 9 Dec 2026; MoSPI CPI release, 14 Dec 2026; PTI on FY2025-26 gold imports, 17 Apr 2026",
]
DESC = (
    "Why does the rupee keep falling against the US dollar, and is a weaker rupee bad? In 1947-48 a dollar cost about "
    "₹3.32 (RBI); on 23 Dec 2026 the FBIL reference rate was ₹92.91: 28 times as many rupees. This explainer follows the "
    "rupee vs dollar story from the fixed years and the 1949 and 1966 devaluations, through the 1991 payments crisis, to "
    "a market rate from 1 March 1993; the three forces behind the fall (the India-US inflation gap, money flows and the "
    "current account); what the RBI does with its reserves; who wins and who loses; and what a family can honestly take "
    "from it.\n\n"
    "Notes on the figures:\n"
    "- Each rate is labelled by source type: RBI fiscal-year averages (1945-64), World Bank (IMF) calendar-year averages, "
    "New York rates (Fed H.10) for days in 1991 and 1993, the RBI reference rate (2000-2018) and the FBIL reference rate "
    "(since July 2018). All ₹ figures nominal.\n"
    "- 'Today' figures are dated: ₹92.91 per dollar on 23 Dec 2026 (FBIL); reserves $700.9 billion as on 18 Dec 2026 "
    "(RBI); Fed and RBI rates as of December 2026. The rate on the day you watch will differ.\n"
    "- ₹96.84 on 20 May 2026 was the weakest FBIL reference rate of 2026 up to 23 Dec, not an all-time intraday figure.\n"
    "- Computed here: 28x (₹92.91 / ₹3.32); 1966: 57.5% more rupees per dollar = a 36.5% devaluation; the inflation gap "
    "1993-2025 (India CPI, World Bank; US CPI-U, BLS via FRED): about 3.9% a year vs the rupee's 3.3% a year, close but "
    "not exact; the per-rupee sums for software exports, remittances and petroleum imports (arithmetic on a year's "
    "flows, on paper); a $50,000 year abroad in rupees at dated rates (an illustration).\n"
    "- 1991 as the documents put it: foreign currency $975 million on 12 Jul 1991 (RBI); reserves for 'a mere fortnight' "
    "of imports (budget speech, 24 Jul 1991); gold: 20 tonnes leased to SBI to sell abroad (May) and 47 tonnes shipped to "
    "the Bank of England (July), about $600 million; the pledged gold came back within the year (Economic Survey 1991-92).\n"
    "- Coins are drawn in code and generic; no banknote is shown.\n\n"
    "Sources (short): RBI (FAQ on 1945-71 rates; Chronology; Report on Currency and Finance, 28 Jan 2004; reference rates; "
    "review of 28 Jan 2014; BoP releases, 8 Jun and 1 Dec 2026; WSS, 25 Dec 2026; Governor's statements, 5 Jun and 4 Dec "
    "2026; swap circular, 8 Jun 2026; Bulletin, 23 Oct 2026); Economic Surveys 1991-92 and 1993-94; budget speeches, 24 "
    "Jul 1991 and 29 Feb 1992; FBIL; World Bank WDI (16 Dec 2026); FRED; Federal Reserve (Sep and Dec 2026); MoSPI (14 Dec "
    "2026); PTI (17 Apr 2026).\n\n"
    + F.DISCLAIMER + "\n\n"
    "#Rupee #RupeeVsDollar #RBI #IndianEconomy #Explained"
)
CHAPTERS = [("Why does the rupee keep falling?", 1), ("1991 vs 2026: the strange part", 7),
            ("The fixed years: tied to sterling", 14), ("6 June 1966: one event, two measures", 18),
            ("1991: two weeks of dollars", 25), ("1992-93: the market takes over", 35), ("Force 1: prices", 38),
            ("Force 2: money flows", 43), ("Force 3: the current account", 46), ("2026: the slide", 52),
            ("What the RBI does", 56), ("The swap window", 63), ("Who wins, who loses", 68),
            ("Is a weaker rupee bad?", 76), ("Four habits, no forecasts", 81), ("Back to the start", 92)]
LOC = {
    "es": dict(title="¿Por qué la rupia no deja de caer? ¿Es mala una rupia débil?",
               summary="Por qué la rupia india sigue cayendo frente al dólar: unas ₹3,32 por dólar en 1947-48 (RBI) y ₹92,91 el "
                       "23 dic 2026 (FBIL). Los años del tipo fijo, la crisis de 1991, las tres fuerzas (inflación, flujos de "
                       "dinero, cuenta corriente), lo que hace el RBI y quién gana y quién pierde. Solo con fines educativos; "
                       "no es asesoramiento financiero ni un pronóstico."),
    "pt": dict(title="Por que a rupia não para de cair? Rupia fraca é ruim?",
               summary="Por que a rupia indiana continua caindo frente ao dólar: cerca de ₹3,32 por dólar em 1947-48 (RBI) e "
                       "₹92,91 em 23 dez 2026 (FBIL). Os anos de câmbio fixo, a crise de 1991, as três forças (inflação, fluxos "
                       "de dinheiro, conta corrente), o que o RBI faz e quem ganha e quem perde. Apenas educativo; não é "
                       "recomendação financeira nem previsão."),
    "hi": dict(title="रुपया क्यों गिरता जा रहा है? क्या कमज़ोर रुपया बुरा है?",
               summary="रुपया डॉलर के मुकाबले लगातार क्यों गिरता है: 1947-48 में एक डॉलर लगभग ₹3.32 (RBI) का था, 23 दिसंबर "
                       "2026 को ₹92.91 (FBIL)। तय दर के साल, 1991 का भुगतान संकट, तीन ताकतें (महंगाई का अंतर, पैसे का "
                       "आना-जाना, चालू खाता), RBI क्या करता है, और किसका फ़ायदा, किसका नुकसान। सिर्फ़ शिक्षा के लिए; "
                       "वित्तीय सलाह या भविष्यवाणी नहीं।"),
    "id": dict(title="Mengapa Rupee Terus Melemah? Apakah Rupee Lemah Itu Buruk?",
               summary="Mengapa rupee India terus melemah terhadap dolar: sekitar ₹3,32 per dolar pada 1947-48 (RBI) dan ₹92,91 "
                       "pada 23 Des 2026 (FBIL). Masa kurs tetap, krisis 1991, tiga kekuatan (selisih inflasi, arus uang, neraca "
                       "berjalan), peran RBI, serta siapa untung dan siapa rugi. Hanya untuk edukasi; bukan nasihat keuangan "
                       "atau ramalan."),
    "de": dict(title="Warum fällt die Rupie? Und ist eine schwache Rupie schlecht?",
               summary="Warum die indische Rupie gegenüber dem Dollar immer weiter fällt: etwa ₹3,32 je Dollar 1947-48 (RBI), "
                       "₹92,91 am 23. Dez. 2026 (FBIL). Die Jahre des festen Kurses, die Krise von 1991, drei Kräfte "
                       "(Inflationsgefälle, Kapitalflüsse, Leistungsbilanz), was die RBI tut, wer gewinnt und wer verliert. Nur "
                       "zur Bildung; keine Finanzberatung und keine Prognose."),
    "fr": dict(title="Pourquoi la roupie baisse-t-elle ? Est-ce grave ?",
               summary="Pourquoi la roupie indienne ne cesse de baisser face au dollar : environ 3,32 ₹ par dollar en 1947-48 "
                       "(RBI), 92,91 ₹ le 23 déc. 2026 (FBIL). Les années du taux fixe, la crise de 1991, trois forces (écart "
                       "d'inflation, flux de capitaux, compte courant), le rôle de la RBI, les gagnants et les perdants. À but "
                       "éducatif ; ni conseil financier ni prévision."),
}
TAGS = ["why rupee is falling", "why does the rupee keep falling", "rupee vs dollar", "rupee dollar exchange rate",
        "rupee depreciation explained", "is a weak rupee bad", "rupee history 1947 to 2026", "dollar rupee rate history",
        "1991 balance of payments crisis", "1966 rupee devaluation", "rbi forex reserves", "inflation and exchange rate",
        "taper tantrum 2013 rupee", "current account deficit india", "rupee fall 2026", "indian economy explained"]
seg_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else P / "audio" / "timing.json"
if not seg_path.exists():
    seg_path = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L039/est/audio/timing.json")
tim = json.load(open(seg_path))
seg = {s["id"]: s for s in tim["segments"]}
es0 = round(seg[96]["start"] - 0.4, 3)
meta = {
    "id": "L039_rupee_vs_dollar", "format": "long", "pillar": "markets", "speed": 1.0,
    "lead": meta_old.get("lead", 0.4), "tail": meta_old.get("tail", 8.5), "currency": "INR (lakh / crore)",
    "airs": "Wed 3 Feb 2027, 23:30 IST (= 2027-02-03T18:00:00Z)",
    "title": TITLE, "title_alternates": F.TITLE_ALTERNATES,
    "description": DESC, "tags": TAGS, "localizations": LOC, "sources": SRC,
    "disclaimer": F.DISCLAIMER,
    "care": ("No politics: 'the government' and 'the RBI' with dates; no minister, party or Prime Minister named or shown; "
             "geopolitics only in the RBI's words. No forecasts and no advice ('For education only. Not financial advice. Not a "
             "forecast.'; habits, not trades). Every 'today' figure dated (₹92.91 · 23 DEC 2026 · FBIL; reserves $700.9 bn as "
             "on 18 Dec 2026; Fed / RBI rates as of December 2026). The 2026 low: ₹96.84 is FBIL's weakest reference rate of "
             "2026 to 23 Dec, never 'record' or 'all-time'. Rate source types named, never mixed on one label. 'Fall' said "
             "one way per sentence. The inflation gap honestly (1993-2025: 3.3% vs 3.9% a year, COMPUTED). Weaker is not worse, "
             "but the costs are shown. 1991 exactly as the documents word it. Reserves: 'the RBI used part of its reserves'; "
             "1991 vs now on the same measure. Winners / losers arithmetic on paper, COMPUTED, no company named. Coins, "
             "not notes; drawn coins generic. All ₹ figures nominal."),
    "photos": ("P01: Reserve Bank of India, Mumbai HQ, Sep 2024 (DesiBoy101, CC BY 4.0); P02: gold bars, illustrative (Brian "
               "Giesen, CC BY 2.0); P03: the Federal Reserve (pedrik, CC BY 2.0); P04: an Indian vegetable market (shankar s., "
               "CC BY 2.0); P05: airport baggage claim (ToastyKen, CC BY 2.0). Stage 1 registers them; later stages place them."),
    "thumbnail": {"big": "₹3.32 vs ₹92.91", "line": "Why does the rupee keep falling?", "tag": "1947-48 vs 23 DEC 2026",
                  "color": "peacock", "photo": None,
                  "note": "the real thumbnail is the film's own hook frame at thumb_t (tools/film_thumb.py): station 1A, the "
                          "question WHY DOES THE RUPEE / KEEP FALLING? big, the two coin rows (₹3.32 and ₹92.91, dated) and "
                          "×28 once landed. Stage 4 picks the frame on the render and LOOKS at the png"},
    "thumb_t": meta_old.get("thumb_t", 15.0),
    "chapters": [{"title": t, "line": l} for (t, l) in CHAPTERS],
    "end_screen": {"start": es0, "end": round(es0 + 16.0, 3), "after_line": 95,
                   "note": "the last 16.0 s, from L(96) - 0.4: line 95's 3.0 s gap_after is the turn onto U6 and the lift-off "
                           "to the whole room; from the end screen's start the room sits about 6-54 % across and nothing enters "
                           "the right 40 % (the dark room beyond the floor); lines 96-97 are spoken over it (stage 4: chapters/finale.py)"},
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
