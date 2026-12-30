"""Writes films/L037_retirement_number/meta.json from facts.py and the timing, and measures the description as
pipeline/upload.py builds it (photo credits + chapters added).  python3 make_meta37.py [timing.json]
(default: the film's audio/timing.json, else the estimated scratch copy). Re-run after any timing change (it keeps
meta.json's lead / tail / thumb_t)."""
import contextlib, io, json, pathlib, sys
ROOT = pathlib.Path("/home/user/money-channel")
P = ROOT / "films" / "L037_retirement_number"
sys.path.insert(0, str(P))
with contextlib.redirect_stdout(io.StringIO()):
    import facts as F
meta_old = json.load(open(P / "meta.json"))
TITLE = F.TITLE_IDEA                                   # "How Much Money Do You Need to Retire? 25x or 33x?" (49)
assert len(TITLE) <= 60 and TITLE.startswith("How Much Money Do You Need to Retire?")
SRC = [
    "William P. Bengen, 'Determining Withdrawal Rates Using Historical Data', Journal of Financial Planning, Oct 1994 "
    "(reprint, Mar 2004): https://www.financialplanningassociation.org/sites/default/files/2021-04/MAR04%20Determining%20Withdrawal%20Rates%20Using%20Historical%20Data.pdf",
    "Cooley, Hubbard & Walz (Trinity University), AAII Journal, Feb 1998 (95% for 50/50, via AAII Journal, Jul 2008 and "
    "Pfau, JFP Aug 2015); their 1999 update, Financial Counseling and Planning 10(1): https://everywhereonce.com/wp-content/uploads/2011/10/trinity-study1.pdf",
    "Morningstar, The State of Retirement Income: 2023 (13 Nov 2023), 2024 (11 Dec 2024), 2025 (3 Dec 2025): "
    "https://assets.contentstack.io/v3/assets/blt9415ea4cc4157833/bltb73b87c5d0c70ead/The_State_of_Retirement_Income_2025.pdf",
    "Morningstar's 8 Dec 2026 report (4.1%) as reported by Bloomberg / WealthManagement.com, 8 Dec 2026: "
    "https://www.wealthmanagement.com/retirement/new-retirees-can-spend-more-in-2027-thanks-to-rising-rates",
    "Wade D. Pfau, 'An International Perspective on Safe Withdrawal Rates', Journal of Financial Planning, Dec 2010: "
    "https://www.financialplanningassociation.org/sites/default/files/2021-10/DEC10%20JFP%20Pfau%20PDF.pdf",
    "Money.com, 'The Popular 4% Rule for Retirees Just Got an Update', 15 Aug 2025: https://money.com/4-rule-retirement-withdrawal-rate-update",
    "World Bank WDI, Inflation, consumer prices (annual %), India and US, updated 16 Dec 2026: "
    "https://api.worldbank.org/v2/country/IND/indicator/FP.CPI.TOTL.ZG?format=json",
    "Business Today (21 Jul 2025) on Ravi Saraogi (2022) and Rajan Raju & Ravi Saraogi (2024), SSRN working papers: "
    "https://www.businesstoday.in/personal-finance/retirement-planning/story/senior-savings-at-risk-advisor-says-indian-retirees-must-ditch-the-4-withdrawal-rule-485445-2025-07-21",
    "Registrar General of India, SRS Based Abridged Life Tables 2016-20: https://censusindia.gov.in/nada/index.php/catalog/44377 ; "
    "WHO Global Health Estimates, life expectancy at 60 (2023)",
    "Business Today / PTI (23 Aug 2025), EPS-95 pensions, Labour Ministry data as of 31 Mar 2025",
]
DESC = (
    "How much money do you need to retire? The famous answer is 25 times your yearly spending: the 4% rule. This film "
    "shows where that number came from (William Bengen, 1994; the Trinity study, 1998), how the rule really works, the "
    "hidden assumption behind 25x, why the order of good and bad years matters, how researchers' estimates have moved, "
    "what changes in India, where some studies point nearer 29-33x, and the levers that matter more than the number.\n\n"
    "Notes on the figures:\n"
    "- The 4% rule: 4% of the STARTING pot in year one, then last year's amount plus inflation (not 4% of what is left).\n"
    "- Examples are ILLUSTRATIONS, not forecasts: a household spending Rs 50,000 a month (Rs 6 lakh a year) and a separate "
    "US household spending $40,000 a year (never a currency conversion). Rs 1.5 crore = 25 x Rs 6 lakh; Rs 2 crore = 33.3x.\n"
    "- Computed here: 25x lasts exactly 25 years if returns only match inflation, and needs about 1.3% a year above "
    "inflation to last 30 (steady returns); the Rs example (steady 7% return, 6% inflation, no tax or fees): Rs 1.5 crore "
    "at 4% runs out in year 29, Rs 2 crore at 3% holds about Rs 3.2 crore at 90 (about Rs 56 lakh in today's money); the "
    "two-retiree example uses the same 30 returns in opposite order (not real data); the bill at 6% vs 3% inflation; "
    "inflation averages 2000-2024 (India 6.1%, US 2.6%); 26 in 100 Indians who reach 60 live past 85 (SRS 2016-20).\n"
    "- Research numbers are dated: Morningstar's reports are named a year ahead (the Dec 2025 report is 'for 2026'); "
    "the Indian studies are working papers. Pages marked RECREATION quote only the authors' published words.\n\n"
    "Sources (short):\n"
    "- Bengen, Journal of Financial Planning (Oct 1994); Bengen via Money.com (15 Aug 2025)\n"
    "- Cooley, Hubbard & Walz, AAII Journal (Feb 1998) and their 1999 update\n"
    "- Morningstar, State of Retirement Income (Nov 2023, Dec 2024, Dec 2025); 4.1% via Bloomberg (8 Dec 2026)\n"
    "- Pfau, Journal of Financial Planning (Dec 2010); World Bank CPI (2000-2024)\n"
    "- Saraogi (2022), Raju & Saraogi (2024), via Business Today (21 Jul 2025); SRS life tables 2016-20; EPS-95 data "
    "(31 Mar 2025)\n\n"
    "Nothing here names a product, fund, annuity or firm as a recommendation. Taxes, fees and health costs vary.\n"
    + F.DISCLAIMER + "\n\n"
    "#Retirement #4PercentRule #PersonalFinance #India #Investing"
)
CHAPTERS = [("How much do you need? 25x or 33x", 1), ("Three open questions", 7),
            ("Where the 4% rule came from: Bengen, 1994", 11), ("How the rule really works", 15),
            ("What Bengen found: 33 years, and 1966", 18), ("The Trinity study, 1998", 22),
            ("The 25x shortcut", 26), ("The hidden assumption in 25x", 29),
            ("Two retirees, same returns, opposite order", 41), ("Why early losses hurt most", 50),
            ("Morningstar's estimates, 2021 to 2026", 59), ("What the estimates assume", 64),
            ("Beyond the US: 17 countries", 69), ("India: inflation and the bill", 72),
            ("A rupee example: Rs 1.5 crore vs Rs 2 crore", 76), ("Indian studies: 3 to 3.5%", 78),
            ("Time and pensions in India", 82), ("Three levers that matter more", 87),
            ("What to take from it, and the limits", 99)]
LOC = {
    "es": dict(title="¿Cuánto dinero necesitas para jubilarte? ¿25x o 33x?",
               summary="La regla del 4% explicada con honestidad: de dónde viene (Bengen, 1994; el estudio Trinity, 1998), cómo "
                       "funciona de verdad, el supuesto oculto del atajo de 25 veces, por qué importa el orden de los "
                       "rendimientos, cómo han cambiado las estimaciones y qué cambia en India. Ejemplos ilustrativos; solo con "
                       "fines educativos, no es asesoramiento financiero."),
    "pt": dict(title="Quanto dinheiro você precisa para se aposentar? 25x ou 33x?",
               summary="A regra dos 4% explicada com honestidade: de onde veio (Bengen, 1994; o estudo Trinity, 1998), como "
                       "funciona de fato, a suposição escondida no atalho de 25 vezes, por que a ordem dos retornos importa, "
                       "como as estimativas mudaram e o que muda na Índia. Exemplos ilustrativos; apenas educativo, não é "
                       "recomendação financeira."),
    "hi": dict(title="रिटायर होने के लिए कितना पैसा चाहिए? 25x या 33x?",
               summary="4% rule की ईमानदार व्याख्या: यह कहां से आया (Bengen, 1994; Trinity study, 1998), असल में कैसे काम "
                       "करता है, 25 गुना वाले शॉर्टकट की छिपी धारणा, रिटर्न का क्रम क्यों मायने रखता है, Morningstar के अनुमान "
                       "कैसे बदले, और भारत में क्या अलग है। उदाहरण केवल चित्रण हैं; सिर्फ़ शिक्षा के लिए, निवेश सलाह नहीं।"),
    "id": dict(title="Berapa Uang yang Dibutuhkan untuk Pensiun? 25x atau 33x?",
               summary="Aturan 4% dijelaskan dengan jujur: asal-usulnya (Bengen, 1994; studi Trinity, 1998), cara kerjanya yang "
                       "sebenarnya, asumsi tersembunyi di balik jalan pintas 25 kali, mengapa urutan imbal hasil penting, "
                       "bagaimana perkiraan para peneliti berubah, dan apa bedanya di India. Contoh hanya ilustrasi; untuk "
                       "edukasi, bukan nasihat keuangan."),
    "de": dict(title="Wie viel Geld brauchst du für den Ruhestand? 25x oder 33x?",
               summary="Die 4-Prozent-Regel ehrlich erklärt: woher sie stammt (Bengen, 1994; die Trinity-Studie, 1998), wie sie "
                       "wirklich funktioniert, die versteckte Annahme hinter dem 25-fachen, warum die Reihenfolge der Renditen "
                       "zählt, wie sich die Schätzungen verändert haben und was in Indien anders ist. Beispiele sind "
                       "Illustrationen; nur zur Bildung, keine Anlageberatung."),
    "fr": dict(title="Combien d'argent faut-il pour la retraite ? 25x ou 33x ?",
               summary="La règle des 4 % expliquée honnêtement : d'où elle vient (Bengen, 1994 ; l'étude Trinity, 1998), comment "
                       "elle fonctionne vraiment, l'hypothèse cachée derrière le raccourci de 25 fois, pourquoi l'ordre des "
                       "rendements compte, comment les estimations ont évolué et ce qui change en Inde. Exemples illustratifs ; "
                       "à but éducatif, pas un conseil financier."),
}
TAGS = ["how much money do you need to retire", "4% rule", "4 percent rule explained", "retirement planning",
        "safe withdrawal rate", "25x rule", "retirement corpus india", "trinity study", "bengen 4% rule",
        "sequence of returns risk", "morningstar safe withdrawal rate", "how much to retire in india",
        "inflation and retirement", "retirement number", "financial independence", "personal finance explained"]
seg_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else P / "audio" / "timing.json"
if not seg_path.exists():
    seg_path = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L037/est/audio/timing.json")
tim = json.load(open(seg_path))
seg = {s["id"]: s for s in tim["segments"]}
es0 = round(seg[108]["start"] - 0.4, 3)
meta = {
    "id": "L037_retirement_number", "format": "long", "pillar": "money_math", "speed": 1.0,
    "lead": meta_old.get("lead", 0.4), "tail": meta_old.get("tail", 8.0), "currency": "INR (with $ twins)",
    "airs": "Fri 29 Jan 2027, 23:30 IST (= 2027-01-29T18:00:00Z)",
    "title": TITLE, "title_alternates": F.TITLE_ALTERNATES,
    "description": DESC, "tags": TAGS, "localizations": LOC, "sources": SRC,
    "disclaimer": F.DISCLAIMER,
    "care": ("No advice for any person: a rule of thumb and what research found; never what rate to use, what to buy or "
             "when to retire. No product, fund, annuity, insurer, broker or advisory firm named as a recommendation; "
             "Morningstar a research source only; Ravi Saraogi named only as the studies' author (never his firm). Every "
             "Rs / $ projection labelled ILLUSTRATION with its assumptions; the 6% / 3% inflation rates are assumptions, not "
             "forecasts; $ and Rs are separate example households. Every research number attributed and dated (Morningstar's "
             "publication month on screen). Quotes exact (RECREATION pages). No fear-mongering. India: not 'longer "
             "retirements' on averages (18.8 vs 23.3 years at 60, WHO 2023); the long tail: 26 in 100 past 85 (SRS 2016-20). "
             "NOT_ADVICE + PAST_RESULTS on screen throughout (items.Disclaimer, top right)."),
    "photos": "none: the world is drawn (THE HOURGLASS SHELVES); recreations listed in photos.json",
    "thumbnail": {"big": "25× OR 33×?", "line": "How much do you need to retire?", "tag": "THE 4% RULE, HONESTLY",
                  "color": "sand gold", "photo": None,
                  "note": "the real thumbnail is the film's own hook frame at thumb_t (tools/film_thumb.py): station 1A, the "
                          "title question big, the two rows of hourglasses (25 vs 33⅓) with ₹1.5 CRORE and ₹2 CRORE; the "
                          "honesty line appears only after line 1 (E(1) + 0.3), so the hook frame is clean. Stage 4 picks "
                          "the frame on the render and LOOKS at the png"},
    "thumb_t": meta_old.get("thumb_t", 1.6),
    "chapters": [{"title": t, "line": l} for (t, l) in CHAPTERS],
    "end_screen": {"start": es0, "end": round(es0 + 16.0, 3), "after_line": 107,
                   "note": "the last 16.0 s, from L(108) - 0.4: line 107's 3.6 s gap_after is the turn onto U6 and the "
                           "lift-off to the whole wall of shelves; from the end screen's start the wall sits about 6-54 % "
                           "across and nothing enters the right 40 % (the dark room beyond the shelving); lines 108-110 are "
                           "spoken over it (stage 4: chapters/finale.py)"},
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
