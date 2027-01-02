"""Writes meta.json and credits.md for 188 from facts.py and checks the limits (title <= 60 characters, localised
titles <= 60, description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice', no
promise framing).

    python3 films/188_jobs_no_degree_109910/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Jobs Without a Degree: Elevator Installers' $109,910 Median"
MED, P10, P90 = F.usd(F.ELEV_MEDIAN), F.usd(F.ELEV_P10), F.usd(F.ELEV_P90)       # $109,910 / $59,270 / $158,890
ELEC = F.usd(F.ELEC_MEDIAN)                                                        # $63,190

DESC = f"""Jobs without a degree: US elevator and escalator installers and repairers earned a median {MED} a year in May 2025, and the typical way in is a high school diploma and an apprenticeship, according to the Bureau of Labor Statistics. Median means the middle worker, not a starting salary: the lowest 10% earned under {P10}, the highest 10% over {P90}.

The lesson: pay tends to follow skills that are scarce and hard to learn, and some of them can be learned while being paid. This is not advice to skip college; a median is not a promise.

The numbers (BLS Occupational Outlook Handbook):
- Elevator and escalator installers and repairers: median pay {MED} a year (${F.ELEV_HOURLY:.2f} an hour), May 2025. Typical entry-level education: high school diploma or equivalent. About {F.ELEV_JOBS:,} jobs in {F.JOBS_YEAR}.
- Training typically begins with a {F.APPR_YEARS}-year apprenticeship (classes plus paid on-the-job training each year). Apprentices usually start at about {F.APPR_START_PCT}% of a fully trained worker's pay. Most states require a license.
- The work is usually physically demanding, can be at heights in elevator shafts, and workers may be on call 24 hours a day.
- Electricians: a similar path (high school diploma, apprenticeship), {F.ELEC_JOBS:,} jobs in {F.JOBS_YEAR}, median pay {ELEC} (May 2025).
- On screen, one floor of the lift shaft = $10,000 a year ({MED} = {F.FL_ELEV:.2f} floors, {ELEC} = {F.FL_ELEC:.2f} floors); the jobs bars share one scale ({F.ELEV_JOBS:,} is {F.JOBS_SHARE:.1%} of {F.ELEC_JOBS:,}).

Sources:
- {F.OOH_ELEV_NAME}, {F.OOH_ELEV_PUB} (pay data May 2025): {F.OOH_ELEV_URL}
- {F.OOH_ELEC_NAME}, {F.OOH_ELEC_PUB} (pay data May 2025): {F.OOH_ELEC_URL}

Everything on screen (the lift shaft, the two cars, the paint, the steel plates, the diploma) is drawn for this video. No elevator maker, union, school or company is shown.

For education only. Not financial advice.

#JobsWithoutADegree #SkilledTrades #Apprenticeship #ElevatorInstaller #Careers"""

TAGS = ["jobs without a degree", "high paying jobs without a degree", "jobs that pay well without a degree",
        "elevator installer salary", "elevator mechanic salary", "elevator installer apprenticeship",
        "elevator and escalator installers", "skilled trades", "trade jobs", "apprenticeship", "electrician salary",
        "BLS Occupational Outlook Handbook", "median pay", "careers without college", "earn more"]

LOC = {
    "es": ("Empleos sin t\u00edtulo: instaladores de ascensores, $109,910",
           "Empleos sin t\u00edtulo universitario: en EE. UU., los instaladores y reparadores de ascensores y escaleras "
           "mec\u00e1nicas ganaron una mediana de $109,910 al a\u00f1o en mayo de 2025, seg\u00fan la Oficina de "
           "Estad\u00edsticas Laborales (BLS). La entrada t\u00edpica: un diploma de secundaria y un aprendizaje pagado de "
           "unos 4 a\u00f1os; los aprendices suelen empezar con cerca del 50% del sueldo de un trabajador formado, y la "
           "mayor\u00eda de los estados exige licencia. Mediana significa el trabajador del medio, no un sueldo inicial: "
           "el 10% m\u00e1s bajo gan\u00f3 menos de $59,270 y el 10% m\u00e1s alto m\u00e1s de $158,890. Es un oficio "
           "peque\u00f1o (unos 24,700 empleos); los electricistas, con un camino parecido, son 821,000 y su mediana es "
           "$63,190. Lecci\u00f3n: el sueldo tiende a seguir a las habilidades escasas y dif\u00edciles de aprender. No es "
           "asesoramiento financiero."),
    "pt": ("Empregos sem diploma: mediana de US$ 109.910 em elevadores",
           "Empregos sem faculdade: nos EUA, instaladores e reparadores de elevadores e escadas rolantes ganharam uma "
           "mediana de US$ 109.910 por ano em maio de 2025, segundo o Bureau of Labor Statistics (BLS). A entrada "
           "t\u00edpica: diploma do ensino m\u00e9dio e um aprendizado pago de cerca de 4 anos; aprendizes costumam "
           "come\u00e7ar com uns 50% do sal\u00e1rio de um profissional formado, e a maioria dos estados exige "
           "licen\u00e7a. Mediana \u00e9 o trabalhador do meio, n\u00e3o um sal\u00e1rio inicial: os 10% mais baixos "
           "ganharam menos de US$ 59.270 e os 10% mais altos mais de US$ 158.890. \u00c9 um of\u00edcio pequeno (cerca "
           "de 24.700 vagas); eletricistas, com caminho parecido, s\u00e3o 821.000 e t\u00eam mediana de US$ 63.190. "
           "Li\u00e7\u00e3o: o sal\u00e1rio tende a seguir habilidades raras e dif\u00edceis de aprender. N\u00e3o \u00e9 "
           "recomenda\u00e7\u00e3o financeira."),
    "hi": ("\u092c\u093f\u0928\u093e \u0921\u093f\u0917\u094d\u0930\u0940 \u0915\u0940 \u0928\u094c\u0915\u0930\u0940: "
           "\u0932\u093f\u092b\u094d\u091f \u0907\u0902\u0938\u094d\u091f\u0949\u0932\u0930 \u0915\u0940 \u092e\u0940\u0921\u093f\u092f\u0928 "
           "\u0906\u092f $109,910",
           "\u092c\u093f\u0928\u093e \u0915\u0949\u0932\u0947\u091c \u0921\u093f\u0917\u094d\u0930\u0940 \u0915\u0940 "
           "\u0928\u094c\u0915\u0930\u093f\u092f\u093e\u0901: \u0905\u092e\u0947\u0930\u093f\u0915\u093e \u092e\u0947\u0902 "
           "\u0932\u093f\u092b\u094d\u091f \u0914\u0930 \u090f\u0938\u094d\u0915\u0947\u0932\u0947\u091f\u0930 "
           "\u0932\u0917\u093e\u0928\u0947 \u0935 \u0920\u0940\u0915 \u0915\u0930\u0928\u0947 \u0935\u093e\u0932\u094b\u0902 "
           "\u0915\u0940 \u092e\u0940\u0921\u093f\u092f\u0928 \u0938\u093e\u0932\u093e\u0928\u093e \u0906\u092f \u092e\u0908 2025 "
           "\u092e\u0947\u0902 $109,910 \u0925\u0940 (US Bureau of Labor Statistics)\u0964 \u0906\u092e \u0930\u093e\u0938\u094d\u0924\u093e: "
           "\u0939\u093e\u0908 \u0938\u094d\u0915\u0942\u0932 \u0921\u093f\u092a\u094d\u0932\u094b\u092e\u093e \u0914\u0930 "
           "\u0932\u0917\u092d\u0917 4 \u0938\u093e\u0932 \u0915\u0940 \u092a\u0947\u0921 \u0905\u092a\u094d\u0930\u0947\u0902\u091f\u093f\u0938\u0936\u093f\u092a; "
           "\u0936\u0941\u0930\u0941\u0906\u0924 \u092e\u0947\u0902 \u092a\u094d\u0930\u0936\u093f\u0915\u094d\u0937\u0941 \u0906\u092e\u0924\u094c\u0930 "
           "\u092a\u0930 \u092a\u0942\u0930\u0940 \u0924\u0930\u0939 \u092a\u094d\u0930\u0936\u093f\u0915\u094d\u0937\u093f\u0924 "
           "\u0915\u093e\u0930\u0940\u0917\u0930 \u0915\u0947 \u0932\u0917\u092d\u0917 50% \u0935\u0947\u0924\u0928 \u0938\u0947 "
           "\u0936\u0941\u0930\u0942 \u0915\u0930\u0924\u0947 \u0939\u0948\u0902, \u0914\u0930 \u091c\u093c\u094d\u092f\u093e\u0926\u093e\u0924\u0930 "
           "\u0930\u093e\u091c\u094d\u092f\u094b\u0902 \u092e\u0947\u0902 \u0932\u093e\u0907\u0938\u0947\u0902\u0938 \u091c\u093c\u0930\u0942\u0930\u0940 "
           "\u0939\u0948\u0964 \u092e\u0940\u0921\u093f\u092f\u0928 \u092f\u093e\u0928\u0940 \u092c\u0940\u091a \u0935\u093e\u0932\u093e "
           "\u0915\u093e\u0930\u0940\u0917\u0930, \u0936\u0941\u0930\u0941\u0906\u0924\u0940 \u0935\u0947\u0924\u0928 \u0928\u0939\u0940\u0902: "
           "\u0938\u092c\u0938\u0947 \u0928\u0940\u091a\u0947 \u0915\u0947 10% \u0928\u0947 $59,270 \u0938\u0947 \u0915\u092e \u0914\u0930 "
           "\u0938\u092c\u0938\u0947 \u090a\u092a\u0930 \u0915\u0947 10% \u0928\u0947 $158,890 \u0938\u0947 \u091c\u093c\u094d\u092f\u093e\u0926\u093e "
           "\u0915\u092e\u093e\u090f\u0964 \u092f\u0939 \u091b\u094b\u091f\u093e \u092a\u0947\u0936\u093e \u0939\u0948 "
           "(\u0932\u0917\u092d\u0917 24,700 \u0928\u094c\u0915\u0930\u093f\u092f\u093e\u0901); \u0907\u0932\u0947\u0915\u094d\u091f\u094d\u0930\u0940\u0936\u093f\u092f\u0928 "
           "\u0915\u093e \u0930\u093e\u0938\u094d\u0924\u093e \u092e\u093f\u0932\u0924\u093e-\u091c\u0941\u0932\u0924\u093e \u0939\u0948, "
           "\u0909\u0928\u0915\u0940 821,000 \u0928\u094c\u0915\u0930\u093f\u092f\u093e\u0901 \u0914\u0930 \u092e\u0940\u0921\u093f\u092f\u0928 "
           "$63,190 \u0939\u0948\u0964 \u0938\u092c\u0915: \u0906\u092f \u0905\u0915\u094d\u0938\u0930 \u0926\u0941\u0930\u094d\u0932\u092d "
           "\u0914\u0930 \u0938\u0940\u0916\u0928\u0947 \u092e\u0947\u0902 \u0915\u0920\u093f\u0928 \u0939\u0941\u0928\u0930 \u0915\u0947 "
           "\u092a\u0940\u091b\u0947 \u091a\u0932\u0924\u0940 \u0939\u0948\u0964 \u092f\u0939 \u0935\u093f\u0924\u094d\u0924\u0940\u092f "
           "\u0938\u0932\u093e\u0939 \u0928\u0939\u0940\u0902 \u0939\u0948\u0964"),
    "id": ("Kerja Tanpa Gelar: Median Gaji Pemasang Lift $109.910",
           "Pekerjaan tanpa gelar kuliah: di AS, pemasang dan teknisi lift serta eskalator berpenghasilan median "
           "$109.910 per tahun pada Mei 2025, menurut Bureau of Labor Statistics (BLS). Jalur masuk yang umum: ijazah "
           "SMA dan magang berbayar sekitar 4 tahun; peserta magang biasanya mulai dengan sekitar 50% gaji pekerja "
           "terlatih, dan sebagian besar negara bagian mewajibkan lisensi. Median artinya pekerja di tengah, bukan gaji "
           "awal: 10% terbawah berpenghasilan di bawah $59.270 dan 10% teratas di atas $158.890. Ini profesi kecil "
           "(sekitar 24.700 pekerjaan); teknisi listrik, dengan jalur serupa, berjumlah 821.000 dengan median $63.190. "
           "Pelajaran: gaji cenderung mengikuti keterampilan yang langka dan sulit dipelajari. Bukan nasihat keuangan."),
    "de": ("Jobs ohne Studium: Aufzugsmonteure, Median 109.910 $",
           "Jobs ohne Studium: In den USA verdienten Monteure und Reparateure von Aufz\u00fcgen und Rolltreppen im Mai "
           "2025 im Median 109.910 $ im Jahr, so das Bureau of Labor Statistics (BLS). Der \u00fcbliche Weg: ein "
           "High-School-Abschluss und eine bezahlte Ausbildung von meist 4 Jahren; Auszubildende beginnen meist mit "
           "etwa 50 % des Lohns einer Fachkraft, und die meisten Bundesstaaten verlangen eine Lizenz. Median hei\u00dft: "
           "die mittlere Person, kein Einstiegsgehalt. Die unteren 10 % verdienten unter 59.270 $, die oberen 10 % \u00fcber "
           "158.890 $. Ein kleiner Beruf (etwa 24.700 Stellen); Elektriker, mit \u00e4hnlichem Weg, haben 821.000 Stellen "
           "und einen Median von 63.190 $. Lektion: Der Lohn folgt oft F\u00e4higkeiten, die selten und schwer zu lernen "
           "sind. Keine Finanzberatung."),
    "fr": ("M\u00e9tiers sans dipl\u00f4me : ascensoristes, 109 910 $ m\u00e9dian",
           "M\u00e9tiers sans dipl\u00f4me universitaire : aux \u00c9tats-Unis, les installateurs et r\u00e9parateurs "
           "d'ascenseurs et d'escalators ont gagn\u00e9 un salaire m\u00e9dian de 109 910 $ par an en mai 2025, selon le "
           "Bureau of Labor Statistics (BLS). L'entr\u00e9e type : un dipl\u00f4me de fin d'\u00e9tudes secondaires et un "
           "apprentissage pay\u00e9 d'environ 4 ans ; les apprentis commencent en g\u00e9n\u00e9ral \u00e0 environ 50 % du "
           "salaire d'un ouvrier form\u00e9, et la plupart des \u00c9tats exigent une licence. M\u00e9dian veut dire le "
           "travailleur du milieu, pas un salaire de d\u00e9part : les 10 % les plus bas ont gagn\u00e9 moins de 59 270 $, "
           "les 10 % les plus hauts plus de 158 890 $. Un petit m\u00e9tier (environ 24 700 emplois) ; les \u00e9lectriciens, "
           "au parcours proche, sont 821 000 avec un m\u00e9dian de 63 190 $. Le\u00e7on : le salaire suit souvent les "
           "comp\u00e9tences rares et longues \u00e0 apprendre. Ce n'est pas un conseil financier."),
}

CREDITS = f"""# Credits: 188_jobs_no_degree_109910 ("{TITLE}")

## Images

- No photographs are used. Everything is drawn for this video (no licence needed): the lift shaft (board-formed
  concrete, guide rails, brackets, fishplates, plumb wires, stencilled floor numbers, the pit's buffers), the two
  generic lift cars, the work lamps, the marking-paint words, the engraved steel plates, the generic diploma (no
  school, no name, no seal text; an illustration, not a real document), the hard hat, snap hook and pager.
- No brand, elevator maker, union, school or company mark is drawn. The Bureau of Labor Statistics is named only as
  the source of the data, in type.
- Drawn to scale: one floor of the shaft = $10,000 a year. The elevator installers' car roof is at floor
  {F.FL_ELEV:.2f} ({MED}), the electricians' at {F.FL_ELEC:.2f} ({ELEC}); the 10-90 range is painted from floor
  {F.FL_P10:.2f} ({P10}) to {F.FL_P90:.2f} ({P90}). The jobs bars share one scale ({F.ELEV_JOBS:,} is {F.JOBS_SHARE:.1%}
  of {F.ELEC_JOBS:,}); the starting-pay bars too (about 50% of 100%).

## Figures and sources

- {F.OOH_ELEV_NAME}, {F.OOH_ELEV_PUB}: {F.OOH_ELEV_URL}
- {F.OOH_ELEC_NAME}, {F.OOH_ELEC_PUB}: {F.OOH_ELEC_URL}
- Cross-checks: O*NET OnLine national wages, "Bureau of Labor Statistics 2025 wage data" ({F.ONET_ELEV_URL},
  {F.ONET_ELEC_URL}); {F.OEWS_NAME}, {F.OEWS_PUB}: {F.OEWS_URL}
- Leads: $109,910 / $52.84, high school diploma, apprenticeship, 24,700 jobs, 10% / 90% ({P10} / {P90}) confirmed;
  "4-year paid apprenticeship, about half pay, licence in most states" said in BLS's own terms ("typically begins with
  a 4-year apprenticeship", "usually about 50 percent", "Most states require workers to be licensed"); 6% growth
  confirmed but not used; "scarce skills" is the film's lesson, stated as a tendency, not as a BLS finding.
  Added: electricians (BLS OOH, 2025 median {ELEC}, {F.ELEC_JOBS:,} jobs). The all-occupations median ($50,980) was
  confirmed but is not shown.

## Fonts

See fonts/LICENSES.txt: Big Shoulders Display and Big Shoulders Stencil Display (OFL), Archivo (OFL), Bebas Neue
(captions, OFL).

## Music and sound

Synthesised by make_score.py (a night-shift groove in A minor: round bass, a muted pluck of our own, soft kick, a
spanner's tink, a shaker; an A drone under the catch; C major for the lesson), plus marking-paint sprays, plate clunks
and screwdriver zips, rail clanks, a paint roller, the diploma's paper and tape, a hard hat, pager beeps, a car motor,
lift chimes and the shaft's air; effects by the skill's build_sfx.py. Nothing sampled, nothing licensed.

## Voice

Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and medium.en (with a check
of every spoken figure).
"""


def main():
    thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 5.0
    thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    assert len(TITLE) <= 60, len(TITLE)
    low = (TITLE + DESC).lower()
    assert "#shorts" not in low
    assert "Not financial advice" in DESC
    for bad in ("six figures", "six-figure", "guarantee", "skip college and", "get rich", "$100k without"):
        assert bad not in low, bad
    assert len(DESC.encode()) < 5000, len(DESC.encode())
    tags_line = DESC.strip().splitlines()[-1]
    assert 3 <= len(re.findall(r"#\w+", tags_line)) <= 5 and tags_line.startswith("#"), tags_line
    assert (MED, P10, P90, ELEC) == ("$109,910", "$59,270", "$158,890", "$63,190")
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        assert re.search(r"109[.,\u00a0 ]?910", t), (k, t)
        for num in (r"109[.,\u00a0 ]?910", r"59[.,\u00a0 ]?270", r"158[.,\u00a0 ]?890", r"24[.,\u00a0 ]?700",
                    r"821[.,\u00a0 ]?000", r"63[.,\u00a0 ]?190", r"2025", r"50"):
            assert re.search(num, s), (k, num)
        assert "$" in s, (k, s)
    meta = {
        "id": "188_jobs_no_degree_109910", "format": "short", "pillar": "earn_more", "speed": 1.0,
        "currency": "usd", "tail": 1.2, "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": [f"{F.OOH_ELEV_NAME} ({F.OOH_ELEV_PUB}): {F.OOH_ELEV_URL}",
                    f"{F.OOH_ELEC_NAME} ({F.OOH_ELEC_PUB}): {F.OOH_ELEC_URL}"],
        "thumbnail": {"big": MED, "line": "elevator installers' median pay, May 2025", "color": "green"},
        "music": "audio/score.wav (synthesised by make_score.py: A-minor night-shift groove, round bass, muted plucks, "
                 "soft kick, a spanner's tink, shaker, an A drone under the catch, C major for the lesson; nothing "
                 "sampled)",
        "air": "Sat 23 Jan 2027 18:30 IST (Sat 23 Jan, 8:00 am ET)",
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
