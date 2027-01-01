"""Writes films/L042_india_salary/meta.json from facts.py and the timing, and measures the description as pipeline/upload.py
builds it (photo credits + chapters added).  python3 make_meta42.py [timing.json]
(default: the film's audio/timing.json, else the estimated scratch copy). Re-run after any timing change (it keeps
meta.json's lead / tail / thumb_t)."""
import contextlib, io, json, pathlib, sys
ROOT = pathlib.Path("/home/user/money-channel")
P = ROOT / "films" / "L042_india_salary"
sys.path.insert(0, str(P))
with contextlib.redirect_stdout(io.StringIO()):
    import facts as F
meta_old = json.load(open(P / "meta.json"))
TITLE = F.TITLE_IDEA                                     # "Average Salary in India: ₹22,699 a Month. Who Earns It?"
assert len(TITLE) <= 60 and TITLE.startswith("Average Salary in India") and F.FIG["sal"] in TITLE and F.r25["p"] == 22_699
SRC = [
    "MoSPI/NSO, Annual Report, Periodic Labour Force Survey 2025 (January-December 2025), Mar 2026 (revised file 29 May 2026): https://mospi.gov.in/uploads/publications_reports/publications_reports1780040415321_0624fb13-fb47-40bc-b470-7c7e9635c3ef_PLFS_2025_F_REV_29052026.pdf",
    "PIB (MoSPI), Periodic Labour Force Survey (PLFS) Annual Report, 2025, 27 Mar 2026: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2246009",
    "MoSPI press note on the Annual Report PLFS 2025, 26 Mar 2026: https://www.mospi.gov.in/uploads/latestReleases/latest_release_1774607827733_3e8964a9-268b-4cc9-ad65-cfc8a9e32f08_Press_note_AR_PLFS_2025_23032025_V2.1_26032026_final.pdf",
    "MoSPI, Annual Report, PLFS 2023-24 (July 2023 - June 2024): https://www.mospi.gov.in/sites/default/files/publication_reports/AnnualReport_PLFS2023-24L2.pdf",
    "MoSPI, Annual Report, PLFS 2017-18, 31 May 2019: https://www.mospi.gov.in/sites/default/files/publication_reports/Annual%20Report%2C%20PLFS%202017-18_31052019.pdf",
    "PIB (MoSPI), Changes in Periodic Labour Force Survey (PLFS) from 2025, 14 May 2025: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2128662",
    "MoSPI CPI API, All-India CPI (Combined, General, 2012 = 100), read 31 Dec 2026: https://api.mospi.gov.in/api/cpi/getCPIIndex?base_year=2012&year=2025&state_code=99&sector_code=3&group_code=0&Format=JSON&limit=20",
    "Bharti, Chancel, Piketty, Somanchi, Income and Wealth Inequality in India, 1922-2023, World Inequality Lab WP 2024/09, Mar 2024: https://wid.world/www-site/uploads/2024/03/WorldInequalityLab_WP2024_09_Income-and-Wealth-Inequality-in-India-1922-2023_Final.pdf",
    "World Inequality Lab, World Inequality Report 2026 (India sheet): https://wir2026.wid.world/www-site/uploads/2026/09/World_Inequality_Report_2026.pdf",
    "PIB (Ministry of Finance), income-tax time series and ITR statistics, 26 Oct 2023: https://www.pib.gov.in/PressReleasePage.aspx?PRID=1971680",
    "PTI via The Week, Rajya Sabha reply on crore-plus filers, 6 Feb 2024: https://www.theweek.in/wire-updates/business/2024/02/06/del77-rsq-tax.amp.html",
    "PIB (Ministry of Finance), Union Budget 2025-26 income-tax release, 1 Feb 2025: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2098406",
    "PIB (Ministry of Labour & Employment), the four Labour Codes, 21 Nov 2025: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2192463 ; https://www.pib.gov.in/PressReleasePage.aspx?PRID=2192524",
    "PRS Legislative Research, Code on Wages (Central) Rules, 2026, 30 Jun 2026: https://prsindia.org/files/bills_acts/bills_parliament/2026/Wages_Rules_2026.pdf",
    "PIB (MoLE), ILO report on Indian Workers, 17 Mar 2021: https://www.pib.gov.in/PressReleasePage.aspx?PRID=1705410",
    "IHD and ILO, India Employment Report 2024, executive summary, Mar 2024: https://www.ilo.org/media/534736/download",
]
DESC = (
    "Average salary in India: the official figure is ₹22,699 a month. But who earns it? Using India's official Periodic "
    "Labour Force Survey, this explainer shows what Indians really earn and why the average salary you see online misleads: "
    "that average covers regular wage and salaried employees, fewer than 1 in 4 workers (23.6%). It walks through the three "
    "worlds of work, average vs median income, pay vs prices, what moves earnings (place, job, gender, paperwork), the "
    "income-tax mirror, and questions to ask of any salary figure.\n\n"
    "Notes on the figures:\n"
    "- Three measures, never added or averaged: salaried = average wage/salary for the preceding calendar month (₹22,699); "
    "self-employed = average gross earnings in the last 30 days (₹14,861); casual labour = average earnings per day worked "
    "(₹453, revised table). PLFS 2025: January-December 2025, released 27 Mar 2026; self-reported; worker shares in usual status.\n"
    "- Average vs median: the statistics ministry publishes averages, not medians. The adult median (about ₹1.05 lakh a year) "
    "and average (about ₹2.35 lakh) are World Inequality Lab research estimates for 2022-23: income per adult before tax, "
    "not salary.\n"
    "- Computed here (from the sources): about 62 lakh workers per figure; real pay with MoSPI's consumer price index "
    "(2022-2024: +0.2%; 2025: +3.5%, a new survey design that may not be strictly comparable); 2022 pay in 2025 prices "
    "(₹21,889); the ratios (job groups about 4x, cities vs villages about 1.5x, women's salaried average about ₹76 per ₹100 of "
    "men's, a gap between group averages, not equal work); the ₹12 lakh nil-tax line as about 4.4x the salaried average.\n"
    "- Dated: income-tax returns for AY 2021-22 (released Oct 2023); over 2.16 lakh people above ₹1 crore (AY 2023-24, to "
    "31 Dec 2023); the new-regime nil-tax limit under the rules for the tax years 2025-26 and 2026-27. Tax rules change: a "
    "Union Budget can change them. Labour Codes in force 21 Nov 2025; floor-wage method in rules of 8 May 2026.\n\n"
    "Sources (short): MoSPI, PLFS Annual Report 2025 (27 Mar 2026; revised file 29 May 2026) and PIB release; PLFS 2023-24 and "
    "2017-18 reports; MoSPI CPI (2012 = 100); World Inequality Lab WP 2024/09 (Mar 2024) and World Inequality Report 2026; "
    "PIB (Finance) on ITR statistics (26 Oct 2023) and Budget 2025-26 (1 Feb 2025); PTI (6 Feb 2024); PIB (Labour), Labour "
    "Codes (21 Nov 2025); PRS, Code on Wages Rules 2026; IHD-ILO India Employment Report 2024.\n\n"
    "For education only. Not financial or career advice.\n\n"
    "#AverageSalary #SalaryInIndia #PLFS #IndianEconomy #PersonalFinanceIndia"
)
CHAPTERS = [("Average salary in India: ₹22,699 a month", 1), ("Three questions", 6), ("61.6 crore workers, three worlds", 10),
            ("Three units that never add up", 16), ("Cities vs villages", 23), ("Average vs typical: pay by job", 26),
            ("Median vs average: the middle adult", 31), ("The top 10% and the bottom half", 37),
            ("Pay vs prices, 2022 to 2025", 41), ("Six years on: the older survey", 49),
            ("What moves earnings: place, job, gender", 55), ("Paperwork and the Labour Codes", 62),
            ("The tax mirror: who files returns", 68), ("The ₹12 lakh nil-tax line", 75),
            ("Five questions, three habits", 80), ("One number never described them all", 93)]
LOC = {
    "es": dict(title="Salario medio en India: ₹22.699 al mes. ¿Quién lo gana?",
               summary="Qué ganan de verdad los indios, con datos oficiales (encuesta PLFS 2025): el salario medio de ₹22.699 "
                       "al mes describe a menos de 1 de cada 4 trabajadores. Tres mundos del trabajo con tres medidas distintas, "
                       "media frente a mediana, salarios frente a precios y qué mueve los ingresos, con fechas. Solo con fines "
                       "educativos; no es asesoramiento financiero ni laboral."),
    "pt": dict(title="Salário médio na Índia: ₹22.699 por mês. Quem ganha isso?",
               summary="Quanto os indianos ganham de fato, com dados oficiais (pesquisa PLFS 2025): o salário médio de ₹22.699 "
                       "por mês descreve menos de 1 em cada 4 trabalhadores. Três mundos do trabalho com três medidas diferentes, "
                       "média e mediana, salários e preços, e o que muda a renda, com datas. Apenas educativo; não é "
                       "aconselhamento financeiro nem de carreira."),
    "hi": dict(title="भारत में औसत सैलरी: ₹22,699 महीना। इसे कौन कमाता है?",
               summary="भारतीय असल में कितना कमाते हैं, सरकारी आंकड़ों (PLFS 2025) से: ₹22,699 महीने की औसत सैलरी चार में से "
                       "एक से भी कम कामगारों की है। काम की तीन दुनिया और उनकी तीन अलग इकाइयां, औसत और मीडियन, वेतन और "
                       "महंगाई, और कमाई पर किसका असर पड़ता है, तारीख़ों के साथ। सिर्फ़ शिक्षा के लिए; यह वित्तीय या करियर "
                       "सलाह नहीं है।"),
    "id": dict(title="Gaji Rata-rata di India: ₹22.699 Sebulan. Siapa Dapat?",
               summary="Berapa sebenarnya penghasilan orang India, dengan data resmi (survei PLFS 2025): gaji rata-rata ₹22.699 "
                       "sebulan hanya menggambarkan kurang dari 1 dari 4 pekerja. Tiga dunia kerja dengan tiga ukuran berbeda, "
                       "rata-rata dan median, upah dan harga, serta apa yang menggerakkan penghasilan, dengan tanggal. Hanya "
                       "untuk edukasi; bukan nasihat keuangan atau karier."),
    "de": dict(title="Durchschnittsgehalt Indien: ₹22.699 im Monat. Für wen?",
               summary="Was Inder wirklich verdienen, mit amtlichen Daten (Erhebung PLFS 2025): Das Durchschnittsgehalt von "
                       "₹22.699 im Monat beschreibt weniger als jeden vierten Erwerbstätigen. Drei Arbeitswelten mit drei "
                       "Maßen, Durchschnitt und Median, Löhne und Preise und was Einkommen bewegt, mit Datum. Nur zur Bildung; "
                       "keine Finanz- oder Berufsberatung."),
    "fr": dict(title="Salaire moyen en Inde : 22 699 ₹ par mois. Qui le gagne ?",
               summary="Ce que gagnent vraiment les Indiens, avec les données officielles (enquête PLFS 2025) : le salaire "
                       "moyen de 22 699 ₹ par mois ne décrit pas même un travailleur sur quatre. Trois mondes du travail et "
                       "trois mesures, moyenne et médiane, salaires et prix, et ce qui fait varier les revenus, avec les dates. "
                       "À but éducatif ; pas un conseil financier ni professionnel."),
}
TAGS = ["average salary in india", "average salary in india per month", "how much do indians earn", "india average salary 2025",
        "plfs 2025", "periodic labour force survey", "median income india", "salary in india", "self employed income india",
        "casual labour wages india", "real wages india", "nominal vs real salary", "income tax returns india",
        "12 lakh no income tax", "labour codes india", "personal finance india"]
seg_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else P / "audio" / "timing.json"
if not seg_path.exists():
    seg_path = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L042/est/audio/timing.json")
tim = json.load(open(seg_path))
seg = {s["id"]: s for s in tim["segments"]}
es0 = round(seg[94]["start"] - 0.4, 3)
meta = {
    "id": "L042_india_salary", "format": "long", "pillar": "earn_more", "speed": 1.0,
    "lead": meta_old.get("lead", 0.4), "tail": meta_old.get("tail", 8.5), "currency": "INR (lakh / crore)",
    "airs": "Wed 10 Feb 2027, 23:30 IST (= 2027-02-10T18:00:00Z)",
    "title": TITLE, "title_alternates": list(F.TITLE_ALTERNATES),
    "description": DESC, "tags": TAGS, "localizations": LOC, "sources": SRC,
    "disclaimer": "For education only. Not financial or career advice.",
    "care": ("No advice as instructions: questions and habits only, never 'switch jobs', 'learn X', 'negotiate' or 'move to a "
             "city'; no employer, course, college, app, job portal or platform named. No politics: 'the government', 'the "
             "statistics ministry', 'the Income Tax Department' with dates; no minister or party; no credit or blame. No "
             "shaming of low earners, casual or unpaid family workers, women, any state or group; no state rankings. Every "
             "measure labelled and never mixed (salaried a month, self-employed gross per 30 days, casual per day worked; "
             "usual status; WIL income per adult per year, a research estimate; ITR returns filed); average vs median said "
             "each time; nominal unless 'in 2025 prices'. 2025 may not be strictly comparable (new survey design). The gender "
             "gap is between group averages across different jobs, places and hours. COMPUTED labels on derived figures. Every "
             "'today' figure dated on screen; the voice never says today / now / currently / this year about a tax rule or an "
             "earnings figure (the Union Budget 2027-28 is due about 1 Feb 2027)."),
    "photos": "See photos.json (stage 1).",
    "thumbnail": {"big": "₹22,699 A MONTH", "line": "Average salary in India: who earns it?", "tag": "PLFS 2025 · FEWER THAN 1 IN 4",
                  "color": "signal yellow", "photo": None,
                  "note": "the real thumbnail is the film's own hook frame at thumb_t (tools/film_thumb.py): station 1A with the "
                          "yellow ₹22,699 / A MONTH block, the 10 x 10 grid with 24 figures lit blue and 23.6% OF WORKERS landed. "
                          "Stage 4 picks the frame on the render and LOOKS at the png"},
    "thumb_t": meta_old.get("thumb_t", round(seg[4]["end"] + 0.35, 1)),
    "chapters": [{"title": t, "line": l} for (t, l) in CHAPTERS],
    "end_screen": {"start": es0, "end": round(es0 + 16.0, 3), "after_line": 93,
                   "note": "the last 16.0 s, from L(94) - 0.4: line 92's 3.0 s gap_after is the turn onto U6 and the lift-off "
                           "to the whole station, parked about 6-54 % across from L(93) - 0.45; lines 93-95 are spoken over it; "
                           "from the end screen's start nothing enters the right 40 % (stage 4: chapters/finale.py)"},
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
assert min(lens) >= 10, lens
assert len(DESC.encode()) < 3600 and len(d.encode()) <= 4700
