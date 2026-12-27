"""Writes meta.json for 160 from facts.py and checks the limits (title <= 60 characters, localised titles <= 60,
description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/160_freelance_rate_30_percent/make_meta.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "How Much Should You Charge Freelancing? Add the Hidden 30%"

DESC = f"""How much should you charge as a freelancer? Start from what an employer really pays for an hour of work, not the wage. In September 2026, US private employers spent an average $47.39 per hour worked on each employee, but only $33.17 of it was wages: the other $14.22, or 30%, was benefits like paid leave, insurance, retirement and employer taxes. A freelancer gets none of that, pays both halves of Social Security and Medicare (the 15.3% self-employment tax) and has unpaid hours finding clients, so $33 an hour at a job is not $33 an hour freelancing.

The lesson: price your time from the whole pay package, plus your unbilled hours.

The maths:
- Whole package: $33.17 wages + $14.22 benefits = $47.39 per hour worked (benefits = 30.0%)
- Example, not a rule: if 1 hour in 4 goes unbilled (3 of 4 billed), $47.39 / 0.75 = $63.19 per billed hour (+$15.80), about 1.9 times the $33.17 wage. Use your own share of billable hours.
- The $47.39 already includes what employers pay toward Social Security and Medicare, which a freelancer pays as the other half of the 15.3%, so nothing is added twice. It leaves out business costs (software, equipment, insurance you buy yourself) and income tax.
- Self-employment tax is generally figured on 92.35% of net earnings; in 2026 the Social Security part (12.4%) applies to the first $184,500 of combined earnings, the Medicare part (2.9%) to all of it.
- In the video, 1 paper note = $1: one hour worked = 47.39 notes.
- BLS notes that from the December 2026 data, its employer-cost figures will leave out workers' compensation, so later releases may not compare exactly with these.

Sources:
- US Bureau of Labor Statistics, Employer Costs for Employee Compensation, September 2026, released 16 Dec 2026 (private industry: $47.39 total, $33.17 wages and salaries, $14.22 benefits per hour worked): {F.ECEC_URL} (archived: {F.ECEC_ARCHIVE_URL}; table 4: {F.ECEC_T4_URL})
- IRS, Topic no. 554, Self-employment tax (12.4% Social Security + 2.9% Medicare; 92.35% of net earnings), page updated 9 Nov 2026: {F.IRS554_URL}
- IRS, Self-employment tax (Social Security and Medicare taxes) ("The self-employment tax rate is 15.3%"; 2026 limit $184,500), page updated 27 Nov 2026: {F.IRSSE_URL}

For education only. Not financial advice, and not tax advice.
Visuals: drawn for this video (no photos used).

#Freelancing #FreelanceRates #SideHustle #PersonalFinance #MoneyMath"""

LOC = {
    "es": ("¿Cuánto cobrar como freelance? Suma el 30% oculto",
           "En EE. UU., las empresas privadas gastan de media 47,39 $ por hora trabajada en cada empleado, pero solo "
           "33,17 $ son salario: los otros 14,22 $ (30%) son prestaciones como vacaciones pagadas, seguros, jubilación e "
           "impuestos del empleador (BLS, septiembre de 2026). Un freelance no recibe nada de eso y paga el 15,3% de "
           "impuesto de autónomos. Ejemplo: si 1 de cada 4 horas no se factura, 47,39 $ / 0,75 = 63,19 $ por hora "
           "facturada. Lección: pon precio a tu tiempo desde el paquete completo más tus horas no facturadas. No es "
           "asesoramiento financiero."),
    "pt": ("Quanto cobrar como freelancer? Some os 30% ocultos",
           "Nos EUA, as empresas privadas gastam em média US$ 47,39 por hora trabalhada com cada funcionário, mas só "
           "US$ 33,17 são salário: os outros US$ 14,22 (30%) são benefícios como férias pagas, seguros, aposentadoria e "
           "impostos do empregador (BLS, setembro de 2026). O freelancer não recebe nada disso e paga 15,3% de imposto "
           "de autônomo. Exemplo: se 1 em cada 4 horas não é faturada, US$ 47,39 / 0,75 = US$ 63,19 por hora faturada. "
           "Lição: precifique seu tempo pelo pacote completo mais as horas não faturadas. Não é aconselhamento "
           "financeiro."),
    "hi": ("फ्रीलांसिंग में कितना चार्ज करें? छिपे 30% जोड़ें",
           "अमेरिका में निजी कंपनियाँ हर कर्मचारी पर काम के हर घंटे औसतन $47.39 खर्च करती हैं, पर इसमें सिर्फ़ $33.17 "
           "वेतन है: बाकी $14.22 (30%) सुविधाएँ हैं, जैसे सवेतन छुट्टी, बीमा, रिटायरमेंट और नियोक्ता के टैक्स (BLS, "
           "सितंबर 2026)। फ्रीलांसर को इनमें से कुछ नहीं मिलता और वह 15.3% सेल्फ-एम्प्लॉयमेंट टैक्स भी देता है। "
           "उदाहरण: अगर हर 4 में से 1 घंटा बिल नहीं होता, तो $47.39 / 0.75 = $63.19 प्रति बिल किया घंटा। सबक: अपने "
           "समय की कीमत पूरे पैकेज और बिना बिल वाले घंटों से तय करें। यह वित्तीय सलाह नहीं है।"),
    "id": ("Berapa tarif freelance? Tambahkan 30% yang tersembunyi",
           "Di AS, perusahaan swasta rata-rata mengeluarkan $47,39 per jam kerja untuk setiap karyawan, tetapi hanya "
           "$33,17 berupa upah: $14,22 sisanya (30%) adalah tunjangan seperti cuti berbayar, asuransi, pensiun, dan pajak "
           "pemberi kerja (BLS, September 2026). Freelancer tidak mendapat semua itu dan membayar pajak wiraswasta 15,3%. "
           "Contoh: jika 1 dari 4 jam tidak ditagih, $47,39 / 0,75 = $63,19 per jam yang ditagih. Pelajaran: hitung "
           "tarif dari paket lengkap plus jam yang tidak ditagih. Bukan nasihat keuangan."),
    "de": ("Wie viel als Freelancer verlangen? Die versteckten 30 %",
           "In den USA geben private Arbeitgeber im Schnitt 47,39 $ pro geleisteter Arbeitsstunde für jeden "
           "Beschäftigten aus, davon sind nur 33,17 $ Lohn: die übrigen 14,22 $ (30 %) sind Zusatzleistungen wie bezahlter "
           "Urlaub, Versicherungen, Altersvorsorge und Arbeitgeberabgaben (BLS, September 2026). Freelancer bekommen "
           "nichts davon und zahlen 15,3 % Selbstständigensteuer. Beispiel: Bleibt jede 4. Stunde unbezahlt, sind "
           "47,39 $ / 0,75 = 63,19 $ pro abgerechneter Stunde nötig. Lehre: Den Preis aus dem ganzen Paket plus den "
           "unbezahlten Stunden ableiten. Keine Finanzberatung."),
    "fr": ("Combien facturer en freelance ? Ajoutez les 30 % cachés",
           "Aux États-Unis, les employeurs privés dépensent en moyenne 47,39 $ par heure travaillée pour chaque salarié, "
           "mais seuls 33,17 $ sont du salaire : les 14,22 $ restants (30 %) sont des avantages comme les congés payés, "
           "les assurances, la retraite et les cotisations patronales (BLS, septembre 2026). Un freelance n'a rien de "
           "tout cela et paie 15,3 % d'impôt sur le travail indépendant. Exemple : si 1 heure sur 4 n'est pas facturée, "
           "47,39 $ / 0,75 = 63,19 $ par heure facturée. Leçon : fixez votre tarif à partir du paquet complet plus vos "
           "heures non facturées. Pas un conseil financier."),
}

meta = {
    "id": "160_freelance_rate_30_percent", "format": "short", "pillar": "earn_more", "speed": 1.0, "currency": "usd",
    "tail": 1.0,
    "title": TITLE,
    "description": DESC,
    "tags": ["how much should i charge freelancing", "freelance rates", "freelance hourly rate", "how to price freelance work",
             "freelancer rate calculator", "freelance pricing", "hourly rate freelance", "self employment tax",
             "15.3% self employment tax", "employee benefits cost", "total compensation", "side hustle",
             "freelancing for beginners", "billable hours", "employer costs for employee compensation",
             "personal finance", "money math"],
    "localizations": {k: {"title": v[0], "summary": v[1]} for k, v in LOC.items()},
    "sources": [
        f"{F.ECEC_NAME}, released 16 Dec 2026: {F.ECEC_URL} (archived {F.ECEC_ARCHIVE_URL}; table 4 {F.ECEC_T4_URL})",
        f"{F.IRS554_NAME} (page updated 9 Nov 2026): {F.IRS554_URL}",
        f"{F.IRSSE_NAME} (page updated 27 Nov 2026): {F.IRSSE_URL}",
    ],
    "thumbnail": {"big": "30%", "line": "What should a freelancer charge?", "color": "green"},
    "music": "audio/score.wav (synthesised by make_score.py: a pulsing sub-bass, soft electric-piano chords, sparse "
             "filtered plucks and off-beat ticks in A minor; a UV lamp's ballast hum that flickers on for the "
             "reveals and clicks off for the freelancer; a small glass ping when figures land)",
    "air": "Wed 13 Jan 2027 22:30 IST (Wed 13 Jan 2027, 12:00 pm ET)",
    "photos": [],
    "thumb_t": 0.0,
    "thumb_cut": 1.0,
}

assert len(TITLE) <= 60, len(TITLE)
for k, v in meta["localizations"].items():
    assert len(v["title"]) <= 60, (k, len(v["title"]), v["title"])
    assert "30" in v["title"], (k, v["title"])
    s = v["summary"].replace(".", ",")
    for num in ("47,39", "33,17", "14,22", "15,3", "63,19"):
        assert num in s, (k, num)
nb = len(DESC.encode("utf-8"))
assert nb < 5000, nb
last = DESC.strip().splitlines()[-1]
assert last.startswith("#") and 3 <= last.count("#") <= 5, last
assert "#shorts" not in (TITLE + DESC).lower()
assert "not financial advice" in DESC.lower()
for fig in (F.TOTAL_TXT, F.WAGES_TXT, F.BEN_TXT, "30%", F.SE_TXT, F.RATE_TXT, F.UNB_TXT.lstrip("+")):
    assert fig in DESC, fig
(HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
print("meta.json:", TITLE, f"({len(TITLE)} chars), description {nb} bytes")
for k, v in meta["localizations"].items():
    print(f"  {k} {len(v['title']):2d} {v['title']}")
