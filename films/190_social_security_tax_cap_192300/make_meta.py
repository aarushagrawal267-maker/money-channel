"""Writes meta.json and credits.md for 190 from facts.py and checks the limits (title <= 60 characters, localised
titles <= 60, description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice', no policy
debate about the limit, the 2027 / 2026 figures labelled, the 0.9% said as what employers withhold).

    python3 films/190_social_security_tax_cap_192300/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Social Security Tax Limit 2027: It Stops at $192,300"
CAP, CAP26, MAX = F.usd(F.CAP), F.usd(F.CAP_2026), F.MAX_TXT
SAL, ADD_FROM, WEEKLY = F.SAL_TXT, F.ADD_FROM_TXT, F.WEEKLY_TXT

DESC = f"""Social Security tax limit 2027: the 6.2% Social Security payroll tax applies only to the first {CAP} of a worker's earnings in 2027 (it was {CAP26} in 2026), so the most an employee pays is {MAX}. Example: on a $1 million salary paid in equal weekly paychecks, the 2027 limit is passed after about 10 weeks, and no Social Security tax is withheld for the other {F.WEEKS_AFTER} weeks. Medicare tax has no limit: 1.45% of all wages, and employers withhold an extra 0.9% on wages above {ADD_FROM}.

The lesson: payroll tax is not one flat rate. Read your pay stub and find the Social Security line.

The numbers:
- Maximum taxable earnings for Social Security: {CAP} in 2027 ({CAP26} in 2026). It applies to earnings from work: wages and self-employment income.
- Employee rate 6.2%; the employer contributes the same amount. Self-employed people pay 12.4% up to the same limit.
- The most an employee pays in 2027: 6.2% x {CAP} = {MAX}.
- Medicare: 1.45% on all earnings, with no limit. Employers must withhold an extra 0.9% Additional Medicare Tax on an employee's wages above {ADD_FROM} in a calendar year (no employer match). The tax itself starts at $250,000 for married couples filing jointly and $125,000 filing separately, and is settled on the tax return.
- Example (ours): a {SAL} salary, wages only, one employer, 52 equal weekly paychecks of {WEEKLY}. {CAP} / {SAL} = 19.23% of the year, about 10 weeks (9.9996). On screen every week is drawn to the same length. The pay stub shown is an example, not a real one.
- Two or more employers: each withholds Social Security tax on its own wages; if the total withheld is more than the yearly maximum, you may be able to claim the excess as a credit on your income tax return (IRS).

Sources:
- {F.SSA_FS_NAME}, {F.SSA_FS_PUB}: {F.SSA_FS_URL}
- {F.SSA_CBB_NAME}, {F.SSA_CBB_PUB}: {F.SSA_CBB_URL}
- {F.IRS_751_NAME}, {F.IRS_751_PUB}: {F.IRS_751_URL}
- {F.IRS_AMT_NAME}, {F.IRS_AMT_PUB}: {F.IRS_AMT_URL}
- IRS, 'Topic no. 560, Additional Medicare Tax', reviewed November 25, 2026: {F.IRS_560_URL}
- IRS, 'Topic no. 608, Excess Social Security and RRTA tax withheld', reviewed November 17, 2026: {F.IRS_608_URL}
- Cross-check: {F.JOFA_NAME}, {F.JOFA_PUB}: {F.JOFA_URL}

US rules only. Everything on screen (the bench, the glass tubes, the labels, the example pay stub) is drawn for this video.

For education only. Not financial advice.

#SocialSecurity #PayrollTax #Taxes #PersonalFinance #MoneyTips"""

TAGS = ["social security tax limit 2027", "social security wage base 2027", "maximum taxable earnings 2027",
        "social security tax cap", "192300", "social security tax", "payroll tax", "FICA", "medicare tax",
        "additional medicare tax", "6.2% social security", "pay stub", "paycheck taxes", "personal finance",
        "money tips"]

LOC = {
    "es": ("L\u00edmite del impuesto del Seguro Social 2027: $192,300",
           "El impuesto del Seguro Social de EE. UU. (6.2% para el empleado) solo se aplica a los primeros $192,300 de "
           "ingresos laborales en 2027, as\u00ed que lo m\u00e1ximo que paga un empleado es $11,922.60. Ejemplo: con un salario "
           "de $1 mill\u00f3n en pagos semanales iguales, el l\u00edmite se alcanza en unas 10 semanas. Medicare no tiene "
           "l\u00edmite: 1.45% de todo el salario, y el empleador retiene un 0.9% extra sobre los salarios de m\u00e1s de "
           "$200,000. Lecci\u00f3n: el impuesto sobre la n\u00f3mina no es una tasa fija; revisa tu talonario de pago. No es "
           "asesoramiento financiero."),
    "pt": ("Social Security: imposto para em US$ 192.300 em 2027",
           "O imposto do Social Security dos EUA (6,2% para o empregado) s\u00f3 incide sobre os primeiros US$ 192.300 de "
           "rendimentos do trabalho em 2027, ent\u00e3o o m\u00e1ximo que um empregado paga \u00e9 US$ 11.922,60. Exemplo: com um "
           "sal\u00e1rio de US$ 1 milh\u00e3o em pagamentos semanais iguais, o limite \u00e9 atingido em cerca de 10 semanas. O "
           "Medicare n\u00e3o tem limite: 1,45% de todo o sal\u00e1rio, e o empregador ret\u00e9m 0,9% a mais sobre sal\u00e1rios "
           "acima de US$ 200.000. Li\u00e7\u00e3o: o imposto sobre a folha n\u00e3o \u00e9 uma taxa fixa; confira seu contracheque. N\u00e3o "
           "\u00e9 recomenda\u00e7\u00e3o financeira."),
    "hi": ("Social Security \u091f\u0948\u0915\u094d\u0938 \u0938\u0940\u092e\u093e 2027: $192,300 \u092a\u0930 \u0930\u0941\u0915\u0924\u093e \u0939\u0948",
           "\u0905\u092e\u0947\u0930\u093f\u0915\u093e \u092e\u0947\u0902 Social Security \u091f\u0948\u0915\u094d\u0938 (\u0915\u0930\u094d\u092e\u091a\u093e\u0930\u0940 \u0915\u0947 \u0932\u093f\u090f 6.2%) "
           "2027 \u092e\u0947\u0902 \u0915\u092e\u093e\u0908 \u0915\u0947 \u0915\u0947\u0935\u0932 \u092a\u0939\u0932\u0947 $192,300 \u092a\u0930 \u0932\u0917\u0924\u093e \u0939\u0948, "
           "\u0907\u0938\u0932\u093f\u090f \u090f\u0915 \u0915\u0930\u094d\u092e\u091a\u093e\u0930\u0940 \u0905\u0927\u093f\u0915\u0924\u092e $11,922.60 \u0926\u0947\u0924\u093e \u0939\u0948\u0964 "
           "\u0909\u0926\u093e\u0939\u0930\u0923: $1 \u092e\u093f\u0932\u093f\u092f\u0928 \u0915\u0940 \u0938\u0948\u0932\u0930\u0940 \u092c\u0930\u093e\u092c\u0930 \u0938\u093e\u092a\u094d\u0924\u093e\u0939\u093f\u0915 "
           "\u0915\u093f\u0936\u094d\u0924\u094b\u0902 \u092e\u0947\u0902 \u0939\u094b, \u0924\u094b \u092f\u0939 \u0938\u0940\u092e\u093e \u0932\u0917\u092d\u0917 10 \u0939\u092b\u094d\u0924\u094b\u0902 "
           "\u092e\u0947\u0902 \u092a\u093e\u0930 \u0939\u094b \u091c\u093e\u0924\u0940 \u0939\u0948\u0964 Medicare \u0915\u0940 \u0915\u094b\u0908 \u0938\u0940\u092e\u093e \u0928\u0939\u0940\u0902: "
           "\u092a\u0942\u0930\u0947 \u0935\u0947\u0924\u0928 \u092a\u0930 1.45%, \u0914\u0930 $200,000 \u0938\u0947 \u090a\u092a\u0930 \u0915\u0947 \u0935\u0947\u0924\u0928 \u092a\u0930 "
           "\u0928\u093f\u092f\u094b\u0915\u094d\u0924\u093e 0.9% \u0905\u0924\u093f\u0930\u093f\u0915\u094d\u0924 \u0915\u093e\u091f\u0924\u093e \u0939\u0948\u0964 \u0938\u092c\u0915: "
           "\u092a\u0947\u0930\u094b\u0932 \u091f\u0948\u0915\u094d\u0938 \u090f\u0915 \u0938\u092e\u093e\u0928 \u0926\u0930 \u0928\u0939\u0940\u0902 \u0939\u0948; \u0905\u092a\u0928\u0940 "
           "\u092a\u0947 \u0938\u094d\u0932\u093f\u092a \u0926\u0947\u0916\u0947\u0902\u0964 \u092f\u0939 \u0935\u093f\u0924\u094d\u0924\u0940\u092f \u0938\u0932\u093e\u0939 \u0928\u0939\u0940\u0902 \u0939\u0948\u0964"),
    "id": ("Batas Pajak Social Security 2027: Berhenti di $192.300",
           "Pajak Social Security di AS (6,2% untuk karyawan) hanya berlaku untuk $192.300 pertama dari penghasilan kerja "
           "pada 2027, jadi jumlah terbesar yang dibayar karyawan adalah $11.922,60. Contoh: dengan gaji $1 juta yang "
           "dibayar mingguan dalam jumlah sama, batas itu terlewati setelah sekitar 10 minggu. Medicare tidak punya batas: "
           "1,45% dari seluruh gaji, dan pemberi kerja memotong tambahan 0,9% atas gaji di atas $200.000. Pelajaran: pajak "
           "gaji bukan satu tarif tetap; periksa slip gaji Anda. Bukan nasihat keuangan."),
    "de": ("Social-Security-Steuer 2027: Grenze bei 192.300 $",
           "Die US-Sozialversicherungssteuer Social Security (6,2 % f\u00fcr Arbeitnehmer) gilt 2027 nur f\u00fcr die ersten "
           "192.300 $ des Arbeitseinkommens, also zahlt ein Arbeitnehmer h\u00f6chstens 11.922,60 $. Beispiel: Bei einem Gehalt "
           "von 1 Million $ in gleichen Wochenzahlungen ist die Grenze nach etwa 10 Wochen erreicht. Medicare hat keine "
           "Grenze: 1,45 % des ganzen Lohns, und Arbeitgeber behalten auf L\u00f6hne \u00fcber 200.000 $ zus\u00e4tzlich 0,9 % ein. "
           "Lektion: Die Lohnsteuer ist kein fester Satz; schau auf deine Gehaltsabrechnung. Keine Finanzberatung."),
    "fr": ("Imp\u00f4t Social Security 2027 : il s'arr\u00eate \u00e0 192 300 $",
           "L'imp\u00f4t Social Security aux \u00c9tats-Unis (6,2 % pour le salari\u00e9) ne s'applique qu'aux premiers 192 300 $ "
           "de revenus du travail en 2027 : un salari\u00e9 paie donc au maximum 11 922,60 $. Exemple : avec un salaire de "
           "1 million $ vers\u00e9 en paies hebdomadaires \u00e9gales, la limite est franchie apr\u00e8s environ 10 semaines. "
           "Medicare n'a pas de limite : 1,45 % de tout le salaire, et l'employeur retient 0,9 % de plus sur les salaires "
           "au-del\u00e0 de 200 000 $. Le\u00e7on : les cotisations sur la paie ne sont pas un taux unique ; lisez votre "
           "fiche de paie. Ce n'est pas un conseil financier."),
}

CREDITS = f"""# Credits: 190_social_security_tax_cap_192300 ("{TITLE}")

## Images

- No photographs are used. Everything is drawn for this video (no licence needed): the black steel bench, the kraft
  pattern sheets and masking tape, every glass tube (the words, the figures, the four rows of the year), the ribbon
  burner, the spare glass, the wires and the unbranded transformer, and the EXAMPLE pay stub (not a real stub; its
  amounts are computed in facts.py for the example salary).
- No logo, agency seal or brand mark is drawn. SSA and IRS are named only as sources, in type.
- Drawn to scale: the EXAMPLE year ({SAL} in 52 equal weekly paychecks of {WEEKLY}) is four rows of 13 weeks, one
  week = one length. The red Social Security tube is lit for the first 9.9996 weeks ({CAP} = 19.23% of the year)
  and dark for the other {F.WEEKS_AFTER}; the violet 0.9% tube starts at week 10.4 ({ADD_FROM}).

## Figures and sources

- {F.SSA_FS_NAME}, {F.SSA_FS_PUB}: {F.SSA_FS_URL} (table "Maximum Taxable Earnings": {CAP26} in 2026, {CAP} in 2027;
  Medicare "No Limit"; OASDI 6.2%, HI 1.45%).
- {F.SSA_CBB_NAME}, {F.SSA_CBB_PUB}: {F.SSA_CBB_URL} ("an individual with wages equal to or larger than {CAP} would
  contribute {MAX} to the OASDI program in 2027, and his or her employer would contribute the same amount").
  ssa.gov answers 403 to this machine, so both SSA pages were read through ssa.gov-restricted web search (2 Jan 2027).
- {F.IRS_751_NAME}, {F.IRS_751_PUB}: {F.IRS_751_URL} ("For earnings in 2027, this base limit is {CAP}").
- {F.IRS_AMT_NAME}, {F.IRS_AMT_PUB}: {F.IRS_AMT_URL} (employers withhold the 0.9% on wages above {ADD_FROM} in a
  calendar year; no employer match). IRS Topics 554, 560 and 608 for self-employment, the filing-status thresholds and
  excess withholding with two employers.
- Cross-check: {F.JOFA_NAME}, {F.JOFA_PUB}: {F.JOFA_URL}
- Leads: {CAP} (2027) and {CAP26} (2026), {MAX}, 1.45% with no limit: confirmed. "About 10 weeks" for $1 million:
  computed and asserted, labelled EXAMPLE (equal weekly paychecks, wages only, one employer). "Take-home pay rises"
  was not said: the film says no Social Security tax is withheld for the other {F.WEEKS_AFTER} weeks, that Medicare
  keeps going and that employers withhold an extra 0.9% above {ADD_FROM}. The 2026 figure is in the description only.

## Fonts

See fonts/LICENSES.txt: Tilt Neon (OFL), Barlow Condensed (OFL),
Bebas Neue (captions, OFL).

## Music and sound

Synthesised by make_score.py (a slow night-drive groove in A minor: a warm detuned pad, a plucked pulse bass, a soft
kick and rim, a sparse FM electric piano; the bass drops out while the red glass is dark and the harmony lifts to C
major for the lesson), plus a relay click and high-voltage crackle for every tube that strikes, a rising buzz for
every run of light, a tape tear for every label and the bench's transformer hum and gas hiss; whooshes by the skill's
build_sfx.py. Nothing sampled, nothing licensed.

## Voice

Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and medium.en (with a check
of every spoken figure).
"""


def main():
    thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 3.2
    thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    assert len(TITLE) <= 60, len(TITLE)
    low = (TITLE + DESC).lower()
    assert "#shorts" not in low
    assert "Not financial advice" in DESC
    for bad in ("raise the cap", "should be", "unfair", "loophole", "the rich", "stop paying tax", "take-home pay rises"):
        assert bad not in low, bad
    assert f"{CAP26} in 2026" in DESC and f"{CAP} in 2027" in DESC
    assert "employers withhold an extra 0.9%" in DESC
    assert len(DESC.encode()) < 5000, len(DESC.encode())
    tags_line = DESC.strip().splitlines()[-1]
    assert 3 <= len(re.findall(r"#\w+", tags_line)) <= 5 and tags_line.startswith("#"), tags_line
    assert (CAP, CAP26, MAX, SAL, ADD_FROM, WEEKLY) == ("$192,300", "$184,500", "$11,922.60", "$1,000,000", "$200,000",
                                                        "$19,230.77")
    digits = lambda s: re.sub(r"[^0-9]", "", s)          # noqa: E731
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        assert "192300" in digits(t) and "2027" in t, (k, t)
        for num in ("192300", "1192260", "145", "09", "200000", "10", "2027"):
            assert num in digits(s), (k, num)
        assert "Social Security" in t + s or "Seguro Social" in t + s, k
    meta = {
        "id": "190_social_security_tax_cap_192300", "format": "short", "pillar": "money_math", "speed": 1.0,
        "currency": "usd", "tail": 1.2, "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": [f"{F.SSA_FS_NAME}, {F.SSA_FS_PUB}: {F.SSA_FS_URL}",
                    f"{F.SSA_CBB_NAME}, {F.SSA_CBB_PUB}: {F.SSA_CBB_URL}",
                    f"{F.IRS_751_NAME}, {F.IRS_751_PUB}: {F.IRS_751_URL}",
                    f"{F.IRS_AMT_NAME}, {F.IRS_AMT_PUB}: {F.IRS_AMT_URL}"],
        "thumbnail": {"big": CAP, "line": "2027 Social Security tax limit", "color": "red"},
        "music": "audio/score.wav (synthesised by make_score.py: an A-minor night-drive groove, warm pad, plucked pulse "
                 "bass, soft kick and rim, FM electric piano; C major for the lesson; nothing sampled)",
        "air": "Sun 24 Jan 2027 06:30 IST (Sat 23 Jan, 8:00 pm ET)",
        "photos": [],
        "thumb_t": thumb_t, "thumb_cut": thumb_cut,
    }
    (HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
    (HERE / "credits.md").write_text(CREDITS)
    print("meta.json:", TITLE, len(TITLE), "chars; description", len(DESC.encode()), "bytes; thumb", thumb_t, thumb_cut)
    for k, (t, s) in LOC.items():
        print(f"  {k} {len(t):2d} {t}")


if __name__ == "__main__":
    main()
