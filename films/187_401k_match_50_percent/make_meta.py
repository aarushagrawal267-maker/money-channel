"""Writes meta.json and credits.md for 187 from facts.py and checks the limits (title <= 60 characters, localised
titles <= 60, description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/187_401k_match_50_percent/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Is a 401(k) Match Worth It? A 50% Return Before Any Growth"
PAY, YOU, EMP, LOW = F.usd(F.PAY), F.usd(F.YOU), F.usd(F.EMP), F.usd(F.LOW_LEFT)       # $60,000 / $3,600 / $1,800 / $600

DESC = f"""Is a 401(k) match worth it? The most common employer match in Vanguard's plans adds 50 cents for every dollar you save, up to 6% of your pay. That is a 50% return on the money you put in, before the market does anything, but the match is only yours once it vests.

Example: on {PAY} of pay, saving 6% is {YOU} and that match adds {EMP}. The lesson: find out your plan's match formula, its cap and its vesting schedule, and know what saving below the cap leaves on the table.

The numbers (US, Vanguard-recordkept plans):
- 50% on the first 6% of pay is the single most common match formula: {F.COMMON_SHARE}% of plans that offer a match used it in {F.YEAR}.
- The average maximum match plans promise is {F.AVG_MATCH}% of pay; the median is {F.MED_MATCH}% ({F.YEAR}, data as of Dec 31, 2025). 50% on 6% promises {F.EMP_PCT:.0f}% of pay.
- Roughly {F.HIGH_MISS}% (about 1 in 5) of workers earning $150,000 or more don't save enough to get their full match (Vanguard's {F.HIGH_DATA_YEAR} administrative data).
- {F.VEST_NOW}% of plans vest the match at once, so about half ({F.VEST_WAIT}%) make you wait; {F.VEST_5_6}% use a 5- or 6-year graded schedule ({F.YEAR}). Your own contributions are always 100% yours (IRS).
- Example arithmetic (not a forecast): {PAY} x 6% = {YOU}; 50% x {YOU} = {EMP}. Saving 4% instead: {F.usd(F.LOW_YOU)}, a {F.usd(F.LOW_EMP)} match, {LOW} of match not collected. On screen, one locker door = $100.

Sources:
- {F.HAS_NAME}, released {F.HAS_PUB} ({F.HAS_ASOF}): {F.HAS_URL}
- {F.BMF_NAME}, {F.BMF_PUB}: {F.BMF_URL}
- {F.IRS_NAME}, {F.IRS_PUB}: {F.IRS_URL}

Everything on screen (the locker room, the paint, the notices, the padlocks) is drawn for this video. No employer or company is shown; Vanguard is named only as the source of the data; not affiliated with or endorsed by Vanguard or the IRS.

For education only. Not financial advice.

#401k #RetirementSavings #PersonalFinance #EmployerMatch #MoneyTips"""

TAGS = ["is a 401k match worth it", "401k match", "401k employer match", "50% 401k match", "401k match explained",
        "how does a 401k match work", "401k vesting", "401k vesting schedule", "average 401k match",
        "How America Saves 2026", "Vanguard 401k data", "retirement savings", "personal finance",
        "financial literacy", "money math"]

LOC = {
    "es": ("\u00bfVale la pena el match del 401(k)? Un 50% antes de ganancias",
           "La aportaci\u00f3n de contrapartida m\u00e1s com\u00fan en los planes de Vanguard a\u00f1ade 50 centavos por cada "
           "d\u00f3lar que ahorras, hasta el 6% del sueldo: un 50% sobre ese dinero antes de cualquier rendimiento. Ejemplo: "
           "con $60,000 de sueldo, ahorras $3,600 y el empleador a\u00f1ade $1,800. La media prometida es del 4.7% del "
           "sueldo (2025); cerca de 1 de cada 5 personas que ganan $150,000 o m\u00e1s no recibe el match completo, y el 49% "
           "de los planes lo consolida de inmediato (el 22% tarda 5 o 6 a\u00f1os). Lecci\u00f3n: revisa la f\u00f3rmula, el "
           "tope y la consolidaci\u00f3n de tu plan. No es asesoramiento financiero."),
    "pt": ("O match do 401(k) vale a pena? 50% antes de qualquer ganho",
           "A contrapartida mais comum nos planos da Vanguard adiciona 50 centavos para cada d\u00f3lar que voc\u00ea "
           "poupa, at\u00e9 6% do sal\u00e1rio: 50% sobre esse dinheiro antes de qualquer rendimento. Exemplo: com US$ "
           "60.000 de sal\u00e1rio, voc\u00ea poupa US$ 3.600 e o empregador adiciona US$ 1.800. A m\u00e9dia prometida \u00e9 "
           "de 4,7% do sal\u00e1rio (2025); cerca de 1 em cada 5 pessoas que ganham US$ 150.000 ou mais n\u00e3o recebe o "
           "match completo, e 49% dos planos o liberam na hora (22% levam 5 ou 6 anos). Li\u00e7\u00e3o: confira a "
           "f\u00f3rmula, o teto e o prazo de car\u00eancia do seu plano. N\u00e3o \u00e9 recomenda\u00e7\u00e3o financeira."),
    "hi": ("\u0915\u094d\u092f\u093e 401(k) \u092e\u0948\u091a \u092b\u093e\u092f\u0926\u0947\u092e\u0902\u0926 \u0939\u0948? "
           "\u092c\u0922\u093c\u0924 \u0938\u0947 \u092a\u0939\u0932\u0947 \u0939\u0940 50% \u0930\u093f\u091f\u0930\u094d\u0928",
           "Vanguard \u0915\u0947 \u092a\u094d\u0932\u093e\u0928\u094b\u0902 \u092e\u0947\u0902 \u0938\u092c\u0938\u0947 \u0906\u092e "
           "\u090f\u092e\u094d\u092a\u094d\u0932\u0949\u092f\u0930 \u092e\u0948\u091a \u0906\u092a\u0915\u0947 \u0939\u0930 \u092c\u091a\u093e\u090f "
           "\u0921\u0949\u0932\u0930 \u092a\u0930 50 \u0938\u0947\u0902\u091f \u091c\u094b\u0921\u093c\u0924\u093e \u0939\u0948, \u0935\u0947\u0924\u0928 "
           "\u0915\u0947 6% \u0924\u0915: \u092f\u093e\u0928\u0940 \u0915\u093f\u0938\u0940 \u092d\u0940 \u0928\u093f\u0935\u0947\u0936 \u092c\u0922\u093c\u0924 "
           "\u0938\u0947 \u092a\u0939\u0932\u0947 \u0909\u0938 \u092a\u0948\u0938\u0947 \u092a\u0930 50%\u0964 \u0909\u0926\u093e\u0939\u0930\u0923: $60,000 "
           "\u0935\u0947\u0924\u0928 \u092a\u0930 6% \u092f\u093e\u0928\u0940 $3,600 \u092c\u091a\u093e\u090f\u0901, \u0924\u094b \u090f\u092e\u094d\u092a\u094d\u0932\u0949\u092f\u0930 "
           "$1,800 \u091c\u094b\u0921\u093c\u0924\u093e \u0939\u0948\u0964 \u0914\u0938\u0924 \u0935\u093e\u0926\u093e \u0915\u093f\u092f\u093e \u0917\u092f\u093e "
           "\u092e\u0948\u091a \u0935\u0947\u0924\u0928 \u0915\u093e 4.7% (2025); $150,000 \u092f\u093e \u0905\u0927\u093f\u0915 \u0915\u092e\u093e\u0928\u0947 "
           "\u0935\u093e\u0932\u094b\u0902 \u092e\u0947\u0902 \u0932\u0917\u092d\u0917 5 \u092e\u0947\u0902 \u0938\u0947 1 \u092a\u0942\u0930\u093e "
           "\u092e\u0948\u091a \u0928\u0939\u0940\u0902 \u0932\u0947\u0924\u093e, \u0914\u0930 49% \u092a\u094d\u0932\u093e\u0928 \u092e\u0948\u091a \u0924\u0941\u0930\u0902\u0924 "
           "\u0906\u092a\u0915\u093e \u0915\u0930\u0924\u0947 \u0939\u0948\u0902 (22% \u092e\u0947\u0902 5 \u092f\u093e 6 \u0938\u093e\u0932 \u0932\u0917\u0924\u0947 "
           "\u0939\u0948\u0902)\u0964 \u0938\u092c\u0915: \u0905\u092a\u0928\u0947 \u092a\u094d\u0932\u093e\u0928 \u0915\u093e \u092b\u0949\u0930\u094d\u092e\u0942\u0932\u093e, "
           "\u0938\u0940\u092e\u093e \u0914\u0930 \u0935\u0947\u0938\u094d\u091f\u093f\u0902\u0917 \u0928\u093f\u092f\u092e \u091c\u093e\u0928\u0947\u0902\u0964 "
           "\u092f\u0939 \u0935\u093f\u0924\u094d\u0924\u0940\u092f \u0938\u0932\u093e\u0939 \u0928\u0939\u0940\u0902 \u0939\u0948\u0964"),
    "id": ("Apakah Match 401(k) Layak? Untung 50% Sebelum Investasi Naik",
           "Match pemberi kerja yang paling umum di paket Vanguard menambah 50 sen untuk setiap dolar yang Anda tabung, "
           "hingga 6% gaji: 50% atas uang itu sebelum ada hasil investasi. Contoh: dengan gaji $60.000, Anda menabung "
           "$3.600 dan pemberi kerja menambah $1.800. Rata-rata match yang dijanjikan 4,7% gaji (2025); sekitar 1 dari 5 "
           "pekerja bergaji $150.000 atau lebih tidak mendapat match penuh, dan 49% paket langsung memberikannya (22% "
           "butuh 5 atau 6 tahun). Pelajaran: cek formula, batas, dan jadwal vesting paket Anda. Bukan nasihat keuangan."),
    "de": ("Lohnt sich der 401(k)-Match? 50 % Rendite vor jedem Wachstum",
           "Der h\u00e4ufigste Arbeitgeberzuschuss in Vanguard-Pl\u00e4nen legt auf jeden gesparten Dollar 50 Cent drauf, "
           "bis 6 % des Gehalts: 50 % auf dieses Geld, bevor die B\u00f6rse \u00fcberhaupt etwas tut. Beispiel: Bei 60.000 $ "
           "Gehalt sparen Sie 3.600 $, der Arbeitgeber legt 1.800 $ dazu. Im Schnitt versprechen Pl\u00e4ne 4,7 % des "
           "Gehalts (2025); etwa 1 von 5 Besch\u00e4ftigten mit 150.000 $ oder mehr holt sich nicht den vollen Zuschuss, "
           "und 49 % der Pl\u00e4ne geben ihn sofort unverfallbar (22 % erst nach 5 oder 6 Jahren). Lektion: Formel, "
           "Obergrenze und Unverfallbarkeit des eigenen Plans pr\u00fcfen. Keine Finanzberatung."),
    "fr": ("Le match 401(k) vaut-il le coup ? 50 % avant tout rendement",
           "L'abondement le plus courant dans les plans Vanguard ajoute 50 cents pour chaque dollar \u00e9pargn\u00e9, "
           "jusqu'\u00e0 6 % du salaire : 50 % sur cet argent avant tout rendement. Exemple : avec 60 000 $ de salaire, vous "
           "\u00e9pargnez 3 600 $ et l'employeur ajoute 1 800 $. L'abondement maximal promis est de 4,7 % du salaire en "
           "moyenne (2025) ; environ 1 personne sur 5 gagnant 150 000 $ ou plus ne touche pas l'abondement complet, et 49 % "
           "des plans l'acqui\u00e8rent tout de suite (22 % en 5 ou 6 ans). Le\u00e7on : v\u00e9rifiez la formule, le plafond "
           "et le calendrier d'acquisition de votre plan. Ce n'est pas un conseil financier."),
}

CREDITS = f"""# Credits: 187_401k_match_50_percent ("{TITLE}")

## Images

- No photographs are used. Everything is drawn for this video (no licence needed): the wall of steel box lockers
  (louvres, brass card frames, latches, scuffs), the lamp light, the sign-painted words, the repainted doors, the
  paper notices and magnets, the padlocks, the red paper tags and the open small lockers.
- No brand logo, employer or company is drawn. Vanguard is named only as the source of the data, in type.
- Drawn to scale: one locker door = $100 (the example's $3,600 = 36 cream doors; the $1,800 match = 18 yellow doors,
  exactly half; the last line's $600 = 6 doors). In the chart of promised matches, one door width = 1% of pay, from 0%.
  The bank of 100 small lockers = 100 plans with a match (49 open, 51 padlocked, 22 red-tagged).

## Figures and sources

- {F.HAS_NAME}, released {F.HAS_PUB} ({F.HAS_ASOF}): {F.HAS_URL}
- {F.BMF_NAME}, {F.BMF_PUB}: {F.BMF_URL}
- {F.IRS_NAME}, {F.IRS_PUB}: {F.IRS_URL}
- Leads: "a typical plan" changed to "the most common formula" (HAS 2026: 50% on the first 6% of pay, 12% of plans with
  a match, 2025); 4.7% / 4.0% confirmed; "about 1 in 5 earning $150,000+" confirmed (Vanguard 2023 data); 43% above
  the cap and the 12.1% total savings rate confirmed but not used; the $60,000 example computed (asserted in facts.py).

## Fonts

See fonts/LICENSES.txt: League Gothic (OFL), Public Sans (OFL), Bebas Neue (captions, OFL).

## Music and sound

Synthesised by make_score.py (an after-hours groove in B-flat major: round bass, soft kick, brushed hat, an
electric-piano-like chord of our own; a G-minor drone under vesting; a ventilation hum), plus brush strokes, locker
door taps, padlock clicks, paper and magnets; effects by the skill's build_sfx.py. Nothing sampled, nothing licensed.

## Voice

Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and medium.en.
"""


def main():
    thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 0.6
    thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    assert len(TITLE) <= 60, len(TITLE)
    assert "#shorts" not in (TITLE + DESC).lower()
    assert "Not financial advice" in DESC and "free money" not in DESC.lower() and "guarantee" not in DESC.lower()
    assert "typical" not in DESC.lower()
    assert len(DESC.encode()) < 5000, len(DESC.encode())
    tags_line = DESC.strip().splitlines()[-1]
    assert 3 <= len(re.findall(r"#\w+", tags_line)) <= 5 and tags_line.startswith("#"), tags_line
    assert (PAY, YOU, EMP, LOW) == ("$60,000", "$3,600", "$1,800", "$600")
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        assert "50" in t and "401(k)" in t, (k, t)
        assert re.search(r"60[.,\u00a0 ]?000", s) and re.search(r"3[.,\u00a0 ]?600", s) and re.search(r"1[.,\u00a0 ]?800", s), (k, s)
        assert re.search(r"4[.,]7", s) and re.search(r"150[.,\u00a0 ]?000", s) and "50" in s and "6%" in s.replace(" %", "%"), (k, s)
        assert "Vanguard" in s and "49" in s and "22" in s and "$" in s, (k, s)
    meta = {
        "id": "187_401k_match_50_percent", "format": "short", "pillar": "money_math", "speed": 1.0,
        "currency": "usd", "tail": 1.2, "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": [f"{F.HAS_NAME} ({F.HAS_PUB}): {F.HAS_URL}", f"{F.BMF_NAME} ({F.BMF_PUB}): {F.BMF_URL}",
                    f"{F.IRS_NAME} ({F.IRS_PUB}): {F.IRS_URL}"],
        "thumbnail": {"big": "50%", "line": "the most common 401(k) match", "color": "gold"},
        "music": "audio/score.wav (synthesised by make_score.py: B-flat major after-hours groove, round bass, soft "
                 "kick, brushed hat, electric-piano-like chords, a G-minor drone under vesting, ventilation hum; "
                 "nothing sampled)",
        "air": "Sat 23 Jan 2027 06:30 IST (Fri 22 Jan, 8:00 pm ET)",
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
