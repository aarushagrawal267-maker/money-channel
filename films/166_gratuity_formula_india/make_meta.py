"""Writes meta.json for 166 from facts.py and checks the limits (title <= 60 characters, localised titles <= 60,
description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/166_gratuity_formula_india/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Gratuity Calculation: ₹50,000 Salary, 10 Years = ₹2.88 Lakh"
D = lambda d: f"{d.day} {d:%b %Y}"  # noqa: E731
G, W = F.inr(F.GRATUITY), F.inr(F.WAGES)

DESC = f"""Gratuity calculation, step by step: on {W} monthly wages (basic pay + DA), 10 years of service gives a gratuity of {G}, about ₹{F.LAKH_TXT} lakh. Under India's Code on Social Security, 2020 (in force since {D(F.IN_FORCE)}), the gratuity formula is last drawn wages × 15/26 × years of service: 15 days' wages for every year, with a day's wages = the monthly wages divided by 26.

The lesson: know your basic pay and DA. Gratuity and PF are worked out from your wages, and if allowances such as HRA are more than half your total pay, the excess is added back to wages, which can raise your gratuity.

The numbers (an illustration, not a promise of any amount):
- {W} ÷ 26 = {F.inr(F.DAY)} a day; × 15 = {F.inr(F.YEAR_AMT)} a year; × 10 years = 150 days' pay = ₹2,88,461.54, rounded to {G}.
- Permanent staff qualify after 5 years of continuous service; since {D(F.IN_FORCE)} fixed-term staff qualify after 1 year, pro rata. A part year of more than 6 months counts as a year.
- The 15/26 formula applies where the Code covers the employer: factories, mines, plantations, ports and railway companies, and shops or establishments with 10 or more employees. A contract or award can give better terms.
- Payslip in the video: basic + DA 40% of pay, allowances 60%, so 10% is added back and wages count as 50% of pay (illustration).
- The gratuity cap is ₹20 lakh (Labour Ministry S.O. 1420(E), 29 Mar 2018, still in force as of Dec 2026). For private-sector employees up to ₹20 lakh can be tax-free (Income-tax Act, 2025, s.19, from 1 Apr 2026): the exempt amount is the lowest of the limit, the formula amount and the gratuity received, so part of a payout raised by the new wage rule may be taxable. Government employees have separate rules.

Sources:
- The Code on Social Security, 2020 (No. 36 of 2020), Gazette of India, {D(F.COSS_DATE)} (s.2(88) wages, s.53 gratuity, First Schedule): {F.COSS_URL}
- PIB, Ministry of Labour & Employment, "Government Makes the Four Labour Codes effective", {D(F.PIB_DATE)}: {F.PIB_URL}
- PIB factsheet, "Code on Social Security, 2020: Towards Universal and Inclusive Social Protection", {D(F.PIBF_DATE)}: {F.PIBF_URL}
- Social Security (Central) Rules, 2026, G.S.R. 344(E), {D(F.RULES_DATE)} (rule 33): {F.RULES_URL}
- Ministry of Labour and Employment, S.O. 1420(E), {D(F.CAP_DATE)} (gratuity cap ₹20 lakh): {F.CAP_URL}
- Income-tax Act, 2025, s.19(1) Table (text as passed, PRS): {F.ITA_URL}; CBDT Notification No. 16/2019, S.O. 1213(E), {D(F.CBDT_DATE)} (₹20 lakh limit)
- Business Today, {D(F.BT1_DATE)}: {F.BT1_URL}
- Business Today, {D(F.BT2_DATE)}: {F.BT2_URL}
- Business Today, {D(F.BT3_DATE)}: {F.BT3_URL}

Rules checked on {D(F.AS_OF)}; check your employer's terms and the current rules. For education only. Not financial advice.
Visuals: drawn for this video (no photos, no logos; the register and payslip are generic illustrations).

#Gratuity #GratuityCalculation #LabourCodes #PersonalFinance #SalaryIndia"""

LOC = {
    "es": ("Cálculo de gratuity: sueldo de ₹50.000, 10 años = ₹2,88 lakh",
           "Cómo se calcula la gratuity (indemnización por años de servicio) en India: con un salario de ₹50.000 al mes "
           "(sueldo base + DA) y 10 años de servicio, la gratuity es de ₹2,88 lakh (₹288.462). La fórmula del Código de "
           "Seguridad Social de 2020, vigente desde el 21 de noviembre de 2025: último salario × 15/26 × años de servicio. "
           "El personal fijo la cobra tras 5 años; el personal con contrato temporal, tras 1 año, a prorrata. El tope es de "
           "₹20 lakh, y en el sector privado hasta ₹20 lakh pueden estar exentos de impuestos. Ilustración. No es "
           "asesoramiento financiero."),
    "pt": ("Cálculo da gratuity: salário ₹50.000, 10 anos = ₹2,88 lakh",
           "Como se calcula a gratuity (gratificação por tempo de serviço) na Índia: com salário de ₹50.000 por mês "
           "(salário-base + DA) e 10 anos de serviço, a gratuity é de ₹2,88 lakh (₹288.462). A fórmula do Código de "
           "Seguridade Social de 2020, em vigor desde 21 de novembro de 2025: último salário × 15/26 × anos de serviço. "
           "Funcionários efetivos recebem após 5 anos; contratos por prazo determinado, após 1 ano, proporcionalmente. O "
           "teto é de ₹20 lakh, e no setor privado até ₹20 lakh podem ser isentos de imposto. Ilustração. Não é "
           "aconselhamento financeiro."),
    "hi": ("ग्रेच्युटी कैलकुलेशन: ₹50,000 सैलरी, 10 साल = ₹2.88 लाख",
           "ग्रेच्युटी कैसे निकलती है: ₹50,000 मासिक वेतन (बेसिक पे + DA) और 10 साल की सेवा पर ग्रेच्युटी ₹2,88,462 "
           "यानी लगभग ₹2.88 लाख बनती है। सामाजिक सुरक्षा संहिता 2020 (21 नवंबर 2025 से लागू) का फ़ॉर्मूला: आख़िरी वेतन × "
           "15/26 × सेवा के साल। स्थायी कर्मचारियों को 5 साल बाद, फ़िक्स्ड-टर्म कर्मचारियों को 1 साल बाद अनुपात में "
           "ग्रेच्युटी मिलती है। अधिकतम सीमा ₹20 लाख है, और प्राइवेट सेक्टर में ₹20 लाख तक टैक्स-फ़्री हो सकती है। यह "
           "उदाहरण है, वित्तीय सलाह नहीं।"),
    "id": ("Hitung Gratuity India: Gaji ₹50.000, 10 Tahun = ₹2,88 Lakh",
           "Cara menghitung gratuity (pesangon masa kerja) di India: dengan upah ₹50.000 per bulan (gaji pokok + DA) dan "
           "masa kerja 10 tahun, gratuity-nya ₹2,88 lakh (₹288.462). Rumus Kode Jaminan Sosial 2020, berlaku sejak 21 "
           "November 2025: upah terakhir × 15/26 × tahun masa kerja. Karyawan tetap berhak setelah 5 tahun; karyawan "
           "kontrak waktu tertentu setelah 1 tahun, secara proporsional. Batasnya ₹20 lakh, dan di sektor swasta hingga "
           "₹20 lakh bisa bebas pajak. Ilustrasi. Bukan nasihat keuangan."),
    "de": ("Gratuity berechnen: ₹50.000 Gehalt, 10 Jahre = ₹2,88 Lakh",
           "So wird die Gratuity (Abfindung nach Dienstjahren) in Indien berechnet: Bei ₹50.000 Monatslohn (Grundgehalt + "
           "DA) und 10 Dienstjahren beträgt sie ₹2,88 Lakh (₹288.462). Die Formel des Sozialgesetzbuchs von 2020, in Kraft "
           "seit 21. November 2025: letzter Monatslohn × 15/26 × Dienstjahre. Festangestellte haben nach 5 Jahren Anspruch, "
           "befristet Beschäftigte nach 1 Jahr, anteilig. Die Obergrenze liegt bei ₹20 Lakh; im Privatsektor können bis zu "
           "₹20 Lakh steuerfrei sein. Beispielrechnung. Keine Finanzberatung."),
    "fr": ("Calcul gratuity : salaire 50 000 ₹, 10 ans = 2,88 lakh ₹",
           "Comment se calcule la gratuity (indemnité d'ancienneté) en Inde : avec un salaire de 50 000 ₹ par mois "
           "(salaire de base + DA) et 10 ans de service, elle atteint 2,88 lakh ₹ (288 462 ₹). La formule du Code de "
           "sécurité sociale de 2020, en vigueur depuis le 21 novembre 2025 : dernier salaire × 15/26 × années de service. "
           "Les salariés permanents y ont droit après 5 ans, les contrats à durée déterminée après 1 an, au prorata. Le "
           "plafond est de 20 lakh ₹, et dans le privé jusqu'à 20 lakh ₹ peuvent être exonérés d'impôt. Illustration. Ce "
           "n'est pas un conseil financier."),
}

TAGS = ["gratuity calculation", "gratuity formula", "gratuity calculator", "gratuity rules 2026", "new labour codes",
        "gratuity after 1 year", "gratuity for fixed term employees", "code on social security 2020", "15/26 formula",
        "gratuity tax exemption", "basic salary", "salary structure india", "pf and gratuity", "personal finance india",
        "money math", "salaried employees"]

SOURCES = [
    f"{F.COSS_NAME}, Gazette of India, {D(F.COSS_DATE)}: {F.COSS_URL}",
    f"{F.PIB_NAME}, {D(F.PIB_DATE)}: {F.PIB_URL}",
    f"{F.PIBF_NAME}, {D(F.PIBF_DATE)}: {F.PIBF_URL}",
    f"{F.RULES_NAME}, {D(F.RULES_DATE)}: {F.RULES_URL}",
    f"Ministry of Labour and Employment, {F.CAP_SO}, {D(F.CAP_DATE)}: {F.CAP_URL}",
    f"{F.ITA_NAME} (in force {D(F.ITA_IN_FORCE)}), as passed: {F.ITA_URL}",
    f"{F.CBDT_SO}, {D(F.CBDT_DATE)}: {F.CBDT_URL}",
    f"Business Today, {D(F.BT1_DATE)}: {F.BT1_URL}",
    f"Business Today, {D(F.BT2_DATE)}: {F.BT2_URL}",
    f"Business Today, {D(F.BT3_DATE)}: {F.BT3_URL}",
]


def main():
    tt = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0
    tc = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    assert len(TITLE) <= 60 and "#shorts" not in TITLE.lower()
    b = len(DESC.encode("utf-8"))
    assert b < 5000, b
    last = DESC.strip().split("\n")[-1]
    tags = re.findall(r"#\w+", last)
    assert 3 <= len(tags) <= 5 and last.strip() == " ".join(tags), last
    assert "Not financial advice" in DESC and "#shorts" not in DESC.lower()
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        assert "50" in t and "10" in t and "2" in t and "88" in t, k
        assert all(n in s for n in ("50", "10", "15/26", "20", "88")), k
    meta = {
        "id": "166_gratuity_formula_india", "format": "short", "pillar": "money_math", "speed": 1.0, "currency": "inr",
        "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": SOURCES,
        "thumbnail": {"big": G, "line": f"gratuity on {W} a month after 10 years. How is it worked out?",
                      "color": "gold"},
        "music": "audio/score.wav (synthesised by make_score.py: a drone in the manner of a tanpura, a plucked "
                 "hammered-string motif on a five-note scale, a muted hand-drum pulse, a ceiling fan's whir, ballpoint "
                 "scratches and pen ticks; nothing sampled)",
        "air": "Fri 15 Jan 2027 22:30 IST (Fri 15 Jan 2027, 12:00 pm ET)",
        "photos": [],
        "thumb_t": tt,
        "thumb_cut": tc,
    }
    (HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
    print("meta.json:", TITLE, len(TITLE), "| description", b, "bytes |", " ".join(tags), "| thumb", tt, tc)
    for k, (t, s) in LOC.items():
        print(f"  {k} {len(t):2d} {t}")


if __name__ == "__main__":
    main()
