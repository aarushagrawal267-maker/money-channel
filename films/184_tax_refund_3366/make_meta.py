"""Writes meta.json and credits.md for 184 from facts.py and checks the limits (title <= 60 characters, localised
titles <= 60, description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/184_tax_refund_3366/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Is a Big Tax Refund Good? The Average Was $3,366"
AVG, AVG25, PM = F.usd(F.AVG_2026), F.usd(F.AVG_2025), F.usd(F.PER_MONTH, 2)     # $3,366 / $3,052 / $280.50
PCT = f"{F.AVG_PCT:.1f}%"                                                     # 10.3%

DESC = f"""Is a big tax refund good? The average IRS refund in the 2026 filing season was {AVG} (across {F.REFUNDS_2026:,} refunds through Oct 16, 2026, up from {AVG25} a year earlier), but a refund isn't a bonus: it's your own pay, withheld too high, about $280 a month that the IRS held for months without paying interest. Some people like that forced saving; others update their Form W-4 for a bigger paycheck now and a smaller refund later.

The lesson: a smaller refund and a bigger paycheck win, if you use the money well, for example to pay down debt or build savings every month. The IRS suggests checking your withholding every January with its Tax Withholding Estimator.

The numbers (on screen, to scale: the clock dial is {AVG}, each of its 12 panes is one month, {PM}):
- Average refund {AVG} in the 2026 filing season vs {AVG25} in 2025 (+{PCT}); {F.REFUNDS_2026:,} refunds; ${F.AMOUNT_2026 / 1e9:,.3f} billion refunded. IRS cumulative statistics through Oct 16, 2026 (2025: through Oct 17, 2025).
- {AVG} / 12 = {PM} a month.
- No interest while it's withheld: the IRS pays interest on an overpayment only from the return's due date at the earliest, and none on a refund issued within its administrative time (typically 45 days).

Sources:
- {F.IRS_NAME}, {F.IRS_PUB}: {F.IRS_URL}
- {F.TWE_NAME}, {F.TWE_PUB}: {F.TWE_URL}
- {F.W4_NAME}, {F.W4_PUB}: {F.W4_URL}
- {F.WH_NAME}, {F.WH_PUB}: {F.WH_URL}
- {F.INT_NAME}, {F.INT_PUB}: {F.INT_URL}

No photos: the clock room, the dial, the plates and the pay stub (a generic illustration, not a real document) are drawn for this video. Not affiliated with or endorsed by the IRS.

For education only. Not financial advice.

#TaxRefund #IRS #W4 #PersonalFinance #MoneyLessons"""

TAGS = ["is a big tax refund good", "average tax refund 2026", "average IRS refund", "tax refund 2026",
        "tax refund season 2027", "W-4 withholding", "how to adjust W-4", "tax withholding estimator",
        "tax refund interest free loan", "bigger paycheck smaller refund", "IRS filing season statistics",
        "personal finance", "financial literacy", "money lessons"]

LOC = {
    "es": ("\u00bfEs bueno un gran reembolso de impuestos? La media: $3.366",
           "El reembolso medio del IRS en la temporada de 2026 fue de $3.366 (110,8 millones de reembolsos hasta el "
           "16 de octubre de 2026, frente a $3.052 en 2025). Pero no es un bono: es tu propio sueldo retenido de m\u00e1s, "
           "unos $280,50 al mes que el IRS guard\u00f3 sin pagar intereses. Algunos prefieren ese ahorro forzado; otros "
           "actualizan su formulario W-4 para cobrar m\u00e1s cada mes. Lecci\u00f3n: un reembolso menor y un sueldo mayor "
           "ganan, si usas bien el dinero. No es asesoramiento financiero."),
    "pt": ("Restitui\u00e7\u00e3o de imposto alta \u00e9 boa? A m\u00e9dia: US$ 3.366",
           "A restitui\u00e7\u00e3o m\u00e9dia do IRS na temporada de 2026 foi de US$ 3.366 (110,8 milh\u00f5es de restitui\u00e7\u00f5es "
           "at\u00e9 16 de outubro de 2026, contra US$ 3.052 em 2025). Mas n\u00e3o \u00e9 b\u00f4nus: \u00e9 o seu pr\u00f3prio sal\u00e1rio "
           "retido a mais, cerca de US$ 280,50 por m\u00eas que o IRS guardou sem pagar juros. Alguns gostam dessa "
           "poupan\u00e7a for\u00e7ada; outros atualizam o formul\u00e1rio W-4 para receber mais a cada m\u00eas. Li\u00e7\u00e3o: "
           "restitui\u00e7\u00e3o menor e sal\u00e1rio maior vencem, se voc\u00ea usar bem o dinheiro. N\u00e3o \u00e9 recomenda\u00e7\u00e3o "
           "financeira."),
    "hi": ("\u0915\u094d\u092f\u093e \u092c\u0921\u093c\u093e \u091f\u0948\u0915\u094d\u0938 \u0930\u093f\u092b\u0902\u0921 "
           "\u0905\u091a\u094d\u091b\u093e \u0939\u0948? \u0914\u0938\u0924 $3,366 \u0925\u093e",
           "2026 \u0915\u0947 \u092b\u093e\u0907\u0932\u093f\u0902\u0917 \u0938\u0940\u091c\u093c\u0928 \u092e\u0947\u0902 IRS "
           "\u0915\u093e \u0914\u0938\u0924 \u0930\u093f\u092b\u0902\u0921 $3,366 \u0925\u093e (16 \u0905\u0915\u094d\u091f\u0942\u092c\u0930 "
           "2026 \u0924\u0915 11.08 \u0915\u0930\u094b\u0921\u093c \u0930\u093f\u092b\u0902\u0921, 2025 \u092e\u0947\u0902 $3,052)\u0964 "
           "\u0932\u0947\u0915\u093f\u0928 \u0930\u093f\u092b\u0902\u0921 \u092c\u094b\u0928\u0938 \u0928\u0939\u0940\u0902 \u0939\u0948: "
           "\u092f\u0939 \u0906\u092a\u0915\u0940 \u0905\u092a\u0928\u0940 \u0915\u092e\u093e\u0908 \u0939\u0948 \u091c\u094b "
           "\u091c\u093c\u094d\u092f\u093e\u0926\u093e \u0915\u093e\u091f\u0940 \u0917\u0908, \u0932\u0917\u092d\u0917 $280.50 "
           "\u0939\u0930 \u092e\u0939\u0940\u0928\u0947, \u091c\u093f\u0938 \u092a\u0930 IRS \u0928\u0947 \u0915\u094b\u0908 "
           "\u092c\u094d\u092f\u093e\u091c \u0928\u0939\u0940\u0902 \u0926\u093f\u092f\u093e\u0964 \u0915\u0941\u091b \u0932\u094b\u0917 "
           "\u0907\u0938 \u091c\u093c\u092c\u0930\u0926\u0938\u094d\u0924\u0940 \u0915\u0940 \u092c\u091a\u0924 \u0915\u094b "
           "\u092a\u0938\u0902\u0926 \u0915\u0930\u0924\u0947 \u0939\u0948\u0902; \u0915\u0941\u091b \u0905\u092a\u0928\u093e W-4 "
           "\u092b\u0949\u0930\u094d\u092e \u092c\u0926\u0932\u0915\u0930 \u0939\u0930 \u092e\u0939\u0940\u0928\u0947 \u091c\u093c\u094d\u092f\u093e\u0926\u093e "
           "\u0924\u0928\u0916\u094d\u0935\u093e\u0939 \u0932\u0947\u0924\u0947 \u0939\u0948\u0902\u0964 \u0938\u092c\u0915: "
           "\u091b\u094b\u091f\u093e \u0930\u093f\u092b\u0902\u0921 \u0914\u0930 \u092c\u0921\u093c\u0940 \u0924\u0928\u0916\u094d\u0935\u093e\u0939 "
           "\u092c\u0947\u0939\u0924\u0930 \u0939\u0948, \u0905\u0917\u0930 \u092a\u0948\u0938\u093e \u0938\u0939\u0940 \u091c\u0917\u0939 "
           "\u0932\u0917\u0947\u0964 \u092f\u0939 \u0935\u093f\u0924\u094d\u0924\u0940\u092f \u0938\u0932\u093e\u0939 \u0928\u0939\u0940\u0902 "
           "\u0939\u0948\u0964"),
    "id": ("Apakah Refund Pajak Besar Itu Bagus? Rata-ratanya $3.366",
           "Rata-rata refund IRS pada musim pelaporan 2026 adalah $3.366 (110,8 juta refund hingga 16 Oktober 2026, "
           "naik dari $3.052 pada 2025). Tapi refund bukan bonus: itu gaji Anda sendiri yang dipotong terlalu banyak, "
           "sekitar $280,50 per bulan yang ditahan IRS tanpa bunga. Ada yang suka tabungan paksa itu; ada yang "
           "memperbarui formulir W-4 agar gaji bulanan lebih besar. Pelajaran: refund lebih kecil dan gaji lebih "
           "besar lebih baik, asal uangnya dipakai dengan baik. Bukan nasihat keuangan."),
    "de": ("Ist eine hohe Steuererstattung gut? Im Schnitt 3.366 $",
           "Die durchschnittliche Erstattung der US-Steuerbeh\u00f6rde IRS lag in der Saison 2026 bei 3.366 $ (110,8 "
           "Millionen Erstattungen bis 16. Oktober 2026, nach 3.052 $ im Jahr 2025). Doch eine Erstattung ist kein "
           "Bonus: Es ist das eigene Gehalt, zu hoch einbehalten, etwa 280,50 $ im Monat, die der IRS ohne Zinsen "
           "hielt. Manche m\u00f6gen dieses Zwangssparen; andere passen ihr Formular W-4 an und bekommen jeden Monat mehr. "
           "Lektion: kleinere Erstattung, h\u00f6heres Gehalt, wenn man das Geld gut nutzt. Keine Finanzberatung."),
    "fr": ("Un gros remboursement d'imp\u00f4t est-il bon ? Moyenne 3 366 $",
           "Le remboursement moyen de l'IRS pendant la saison 2026 \u00e9tait de 3 366 $ (110,8 millions de "
           "remboursements jusqu'au 16 octobre 2026, contre 3 052 $ en 2025). Mais ce n'est pas un bonus : c'est votre "
           "propre salaire, trop pr\u00e9lev\u00e9, environ 280,50 $ par mois que l'IRS a gard\u00e9s sans payer d'int\u00e9r\u00eats. "
           "Certains aiment cette \u00e9pargne forc\u00e9e ; d'autres mettent \u00e0 jour leur formulaire W-4 pour toucher plus "
           "chaque mois. Le\u00e7on : un petit remboursement et un plus gros salaire gagnent, si l'argent est bien "
           "utilis\u00e9. Ce n'est pas un conseil financier."),
}

CREDITS = f"""# Credits: 184_tax_refund_3366 ("{TITLE}")

## Images

- No photos. Everything is drawn for this video (no licence needed): the clock room (brick, the iron beam, conduit and
  caged bulbs), the lit opal-glass dial with its iron ring and hub, the clock movement and pendulum, the brass
  figures, rods, plates and tokens, the gift tag, the red enamel sign, the oak trays and the sign-painted lettering.
- The pay stub is a generic illustration, labelled ILLUSTRATION on screen: grey bars for amounts, no real document,
  employer or person.
- No clock maker's, agency or other logo is drawn; no IRS seal.
- Drawn to scale: the dial is the average 2026 refund ({AVG}); each of its 12 panes is one month, {PM} (30 degrees).
  The two brass rods are to one scale ({AVG25} and {AVG}).

## Figures and sources

- {F.IRS_NAME}, {F.IRS_PUB}: {F.IRS_URL}
- {F.TWE_NAME}, {F.TWE_PUB}: {F.TWE_URL}
- {F.W4_NAME}, {F.W4_PUB}: {F.W4_URL}
- {F.WH_NAME}, {F.WH_PUB}: {F.WH_URL}
- {F.INT_NAME}, {F.INT_PUB}: {F.INT_URL}
- Lead (IRS filing season statistics through Oct 16, 2026: 110,802,000 refunds, average $3,366, 2025 $3,052, +10.3%,
  $372.945 billion; page updated Nov 18, 2026): confirmed word for word. "About $280 a month": $3,366 / 12 = $280.50.
  "0% interest": confirmed in substance by the IRS Interest page (overpayment interest starts no earlier than the due
  date; none within the administrative time, typically 45 days).

## Fonts

See fonts/LICENSES.txt: Alfa Slab One (OFL), Bitter (OFL), Bebas Neue (captions, OFL).

## Music and sound

Synthesised by make_score.py (the clock's tick and tock on the pendulum's beats, a soft synth bass, a pad, a celesta
figure of our own, twelve rising glass notes as the months fill, a low tower bell; brush strokes, brass knocks, enamel
tinks, a paper flutter, grease-pencil scrapes, a pushpin, brass tokens into oak trays, a shimmer, the tower's wind and
hum); effects by the skill's build_sfx.py. Nothing sampled, nothing licensed.

## Voice

Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and medium.en.
"""


def main():
    thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 1.2
    thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    assert len(TITLE) <= 60, len(TITLE)
    assert "#shorts" not in (TITLE + DESC).lower()
    assert "Not financial advice" in DESC
    assert len(DESC.encode()) < 5000, len(DESC.encode())
    tags_line = DESC.strip().splitlines()[-1]
    assert 3 <= len(re.findall(r"#\w+", tags_line)) <= 5 and tags_line.startswith("#"), tags_line
    assert (AVG, AVG25, PM, PCT) == ("$3,366", "$3,052", "$280.50", "10.3%")
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        assert re.search(r"3[.,\u00a0 ]?366", t), (k, t)
        assert re.search(r"3[.,\u00a0 ]?366", s) and re.search(r"3[.,\u00a0 ]?052", s), (k, s)
        assert re.search(r"280[.,]50", s) and "W-4" in s and "2026" in s and "2025" in s, (k, s)
        assert "$" in t and "$" in s, (k, t)
    assert "11.08" in LOC["hi"][1] and all("110,8" in LOC[k][1] for k in ("es", "pt", "id", "de", "fr"))
    meta = {
        "id": "184_tax_refund_3366", "format": "short", "pillar": "money_math", "speed": 1.0,
        "currency": "usd", "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": [f"{F.IRS_NAME} ({F.IRS_PUB}): {F.IRS_URL}", f"{F.TWE_NAME} ({F.TWE_PUB}): {F.TWE_URL}",
                    f"{F.W4_NAME} ({F.W4_PUB}): {F.W4_URL}", f"{F.WH_NAME} ({F.WH_PUB}): {F.WH_URL}",
                    f"{F.INT_NAME} ({F.INT_PUB}): {F.INT_URL}"],
        "thumbnail": {"big": AVG, "line": "is a big refund good news?", "color": "gold"},
        "music": "audio/score.wav (synthesised by make_score.py: clock tick-tock on the pendulum, synth bass, pad, "
                 "celesta, twelve rising pane notes, a tower bell; brush, brass, enamel, paper, pencil, tokens; "
                 "nothing sampled)",
        "air": "Fri 22 Jan 2027 06:30 IST (Thu 21 Jan, 8:00 pm ET)",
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
