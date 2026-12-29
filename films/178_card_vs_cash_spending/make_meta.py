"""Writes meta.json and credits.md for 178 from facts.py and checks the limits (title <= 60 characters, localised
titles <= 60, description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/178_card_vs_cash_spending/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Do You Spend More With a Credit Card? About 2x, MIT Found"
R = round(float(F.RATIO), 1)
P = round(float(F.PREMIUM_PCT))

DESC = f"""Do you spend more with a credit card than with cash? In one MIT experiment, students made sealed bids for tickets to a sold-out Boston Celtics game. Half were told the winner would pay in cash, half by credit card. The card group's average bid was about ${F.CARD_BID}, the cash group's about ${F.CASH_BID}: {R}x as much, for the same seats.

Researchers call the feeling behind it the "pain of paying": handing over cash stings, tapping a card stings less. The lesson: set your limit before you tap, and check your spending every week.

The numbers (on screen, to scale: 1 note = $1):
- Average bids, rounded, from the first author's own lecture slides: ${F.CASH_BID} cash vs ${F.CARD_BID} card; {F.CARD_BID} / {F.CASH_BID} = {R}x, about +{P}%.
- It is one small study, and the gap is not always that big: in a second test (a dinner for 4, up to ${F.DINNER_MAX}) the card premium was +{F.DINNER_PREM_A}% in one version and not significant ({F.DINNER_PREM_B}%) in the other.

Sources:
- {F.PAPER_NAME}, {F.PAPER_PUB}: {F.PAPER_URL}
- {F.OCW_NAME}, PDF: {F.OCW_URL}
- {F.SPEC_NAME}, {F.SPEC_PUB}: {F.SPEC_URL}
- {F.BLOOM_NAME}, {F.BLOOM_PUB}: {F.BLOOM_URL}
- {F.RB_NAME}, {F.RB_PUB}: {F.RB_URL}

Not affiliated with or endorsed by MIT, the researchers, the Boston Celtics or any card company. No logos are shown. Everything on screen is drawn for this video (no photos); the notes and the card are stylised, and the quote on the receipt is from the 1998 paper's abstract.

For education only. Not financial advice.

#CreditCards #PainOfPaying #Spending #PersonalFinance #MoneyTips"""

LOC = {
    "es": ("\u00bfGastas m\u00e1s con tarjeta de cr\u00e9dito? Unas 2x, seg\u00fan el MIT",
           f"En un experimento del MIT, unos estudiantes pujaron en sobre cerrado por entradas para un partido "
           f"agotado de los Boston Celtics. A la mitad le dijeron que el ganador pagar\u00eda en efectivo; a la otra "
           f"mitad, con tarjeta. La puja media con tarjeta fue de unos ${F.CARD_BID}; en efectivo, unos "
           f"${F.CASH_BID}: 2,1 veces m\u00e1s por los mismos asientos. Es un solo estudio peque\u00f1o. Lecci\u00f3n: fija "
           f"tu l\u00edmite antes de pagar y revisa tus gastos cada semana. No es asesoramiento financiero."),
    "pt": ("Voc\u00ea gasta mais no cart\u00e3o de cr\u00e9dito? Cerca de 2x, diz o MIT",
           f"Num experimento do MIT, estudantes deram lances fechados por ingressos de um jogo esgotado do Boston "
           f"Celtics. Metade ouviu que o vencedor pagaria em dinheiro; a outra metade, no cart\u00e3o. O lance m\u00e9dio "
           f"no cart\u00e3o foi de cerca de ${F.CARD_BID}; em dinheiro, cerca de ${F.CASH_BID}: 2,1 vezes mais pelos "
           f"mesmos lugares. \u00c9 um \u00fanico estudo pequeno. Li\u00e7\u00e3o: defina seu limite antes de pagar e "
           f"confira seus gastos toda semana. N\u00e3o \u00e9 aconselhamento financeiro."),
    "hi": ("\u0915\u094d\u092f\u093e \u0915\u094d\u0930\u0947\u0921\u093f\u091f \u0915\u093e\u0930\u094d\u0921 "
           "\u0938\u0947 \u091c\u093c\u094d\u092f\u093e\u0926\u093e \u0916\u0930\u094d\u091a \u0939\u094b\u0924\u093e "
           "\u0939\u0948? MIT: \u0932\u0917\u092d\u0917 2x",
           f"MIT \u0915\u0947 \u090f\u0915 \u092a\u094d\u0930\u092f\u094b\u0917 \u092e\u0947\u0902 \u091b\u093e\u0924\u094d\u0930\u094b\u0902 "
           f"\u0928\u0947 Boston Celtics \u0915\u0947 \u0939\u093e\u0909\u0938\u092b\u093c\u0941\u0932 \u092e\u0948\u091a "
           f"\u0915\u0947 \u091f\u093f\u0915\u091f\u094b\u0902 \u092a\u0930 \u092c\u0902\u0926 \u092c\u094b\u0932\u0940 "
           f"\u0932\u0917\u093e\u0908\u0964 \u0906\u0927\u094b\u0902 \u0915\u094b \u0915\u0939\u093e \u0917\u092f\u093e "
           f"\u0915\u093f \u091c\u0940\u0924\u0928\u0947 \u0935\u093e\u0932\u093e \u0928\u0915\u0926 \u0926\u0947\u0917\u093e, "
           f"\u0906\u0927\u094b\u0902 \u0915\u094b \u0915\u093f \u0915\u093e\u0930\u094d\u0921 \u0938\u0947\u0964 "
           f"\u0915\u093e\u0930\u094d\u0921 \u0935\u093e\u0932\u094b\u0902 \u0915\u0940 \u0914\u0938\u0924 \u092c\u094b\u0932\u0940 "
           f"\u0932\u0917\u092d\u0917 ${F.CARD_BID}, \u0928\u0915\u0926 \u0935\u093e\u0932\u094b\u0902 \u0915\u0940 "
           f"\u0932\u0917\u092d\u0917 ${F.CASH_BID}: \u0909\u0928\u094d\u0939\u0940\u0902 \u0938\u0940\u091f\u094b\u0902 "
           f"\u0915\u0947 \u0932\u093f\u090f 2.1 \u0917\u0941\u0928\u093e\u0964 \u092f\u0939 \u090f\u0915 \u091b\u094b\u091f\u093e "
           f"\u0905\u0927\u094d\u092f\u092f\u0928 \u0939\u0948\u0964 \u0938\u0940\u0916: \u091f\u0948\u092a \u0915\u0930\u0928\u0947 "
           f"\u0938\u0947 \u092a\u0939\u0932\u0947 \u0905\u092a\u0928\u0940 \u0938\u0940\u092e\u093e \u0924\u092f \u0915\u0930\u0947\u0902 "
           f"\u0914\u0930 \u0939\u0930 \u0939\u092b\u093c\u094d\u0924\u0947 \u0916\u0930\u094d\u091a \u091c\u093e\u0901\u091a\u0947\u0902\u0964 "
           f"\u0935\u093f\u0924\u094d\u0924\u0940\u092f \u0938\u0932\u093e\u0939 \u0928\u0939\u0940\u0902\u0964"),
    "id": ("Lebih Boros Pakai Kartu Kredit? Sekitar 2x, Temuan MIT",
           f"Dalam satu eksperimen MIT, mahasiswa mengajukan tawaran tertutup untuk tiket laga Boston Celtics yang "
           f"terjual habis. Separuh diberi tahu pemenang membayar tunai, separuh lagi dengan kartu kredit. Tawaran "
           f"rata-rata dengan kartu sekitar ${F.CARD_BID}, dengan tunai sekitar ${F.CASH_BID}: 2,1 kali lipat untuk "
           f"kursi yang sama. Ini satu studi kecil. Pelajaran: tetapkan batas sebelum membayar dan periksa pengeluaran "
           f"setiap minggu. Bukan nasihat keuangan."),
    "de": ("Gibt man mit Kreditkarte mehr aus? Rund 2x, laut MIT",
           f"In einem MIT-Experiment boten Studierende verdeckt auf Tickets f\u00fcr ein ausverkauftes Spiel der Boston "
           f"Celtics. Der H\u00e4lfte wurde gesagt, der Gewinner zahle bar, der anderen H\u00e4lfte, er zahle mit Karte. "
           f"Das Durchschnittsgebot mit Karte lag bei etwa ${F.CARD_BID}, bar bei etwa ${F.CASH_BID}: das 2,1-Fache "
           f"f\u00fcr dieselben Pl\u00e4tze. Es ist eine einzelne kleine Studie. Lehre: Limit vor dem Bezahlen festlegen "
           f"und die Ausgaben jede Woche pr\u00fcfen. Keine Finanzberatung."),
    "fr": ("Plus de d\u00e9penses par carte de cr\u00e9dit\u00a0? 2x, selon le MIT",
           f"Dans une exp\u00e9rience du MIT, des \u00e9tudiants ont fait des offres sous pli pour des billets d'un match "
           f"complet des Boston Celtics. \u00c0 la moiti\u00e9, on a dit que le gagnant paierait en esp\u00e8ces\u00a0; \u00e0 "
           f"l'autre moiti\u00e9, par carte. L'offre moyenne par carte \u00e9tait d'environ {F.CARD_BID} $, en esp\u00e8ces "
           f"d'environ {F.CASH_BID} $\u00a0: 2,1 fois plus pour les m\u00eames places. C'est une seule petite \u00e9tude. "
           f"Le\u00e7on\u00a0: fixez votre limite avant de payer et v\u00e9rifiez vos d\u00e9penses chaque semaine. Ce n'est pas "
           f"un conseil financier."),
}

TAGS = ["do you spend more with a credit card", "credit card vs cash", "pain of paying", "credit card spending",
        "cash vs card spending", "mit credit card study", "prelec simester", "spending psychology",
        "behavioral economics", "why credit cards make you spend more", "contactless payments", "how to stop overspending",
        "budgeting tips", "personal finance", "money tips"]

CREDITS = f"""# Credits: 178_card_vs_cash_spending ("{TITLE}")

## Images

- No photos. Everything is drawn for this video (no licence needed): the cognac leather wallet and its stitched
  pockets, the thermal receipts, the kraft envelopes with wax seals, the stylised $1 notes (no portrait and no real
  note design: a green frame, a rosette with a 1, the word ONE), the black card (no brand: a chip, a contactless mark,
  dotted digits), the two paper tickets (BOSTON CELTICS typed; no logo), the sticky label and the week strip.
- Drawn to scale: 1 note = $1: {F.N_CASH} notes for the average cash bid, {F.N_CARD} for the average card bid (3 a row,
  one note size, one pitch); two red-stitched groups of {F.N_CASH} notes inside the card grid show {R}x.
- Quoted on a receipt: "...the pleasure of consumption and the pain of paying." (Prelec & Loewenstein, Marketing
  Science, 1998, abstract).

## Figures and sources

- {F.PAPER_NAME} ({F.PAPER_PUB}): {F.PAPER_URL} (bibliographic data from Crossref; closed access).
- {F.OCW_NAME}: {F.OCW_URL} (average bids $29 cash, $61 card; the dinner test +36% / -13% n.s.; opened 29 Dec 2026).
- {F.SPEC_NAME} ({F.SPEC_PUB}): {F.SPEC_URL}
- {F.BLOOM_NAME} ({F.BLOOM_PUB}): {F.BLOOM_URL}
- {F.RB_NAME} ({F.RB_PUB}): {F.RB_URL}
- Computed in facts.py (asserted): {F.CARD_BID} / {F.CASH_BID} = {float(F.RATIO):.3f} (2.1x); ({F.CARD_BID} - {F.CASH_BID}) / {F.CASH_BID} = +{float(F.PREMIUM_PCT):.1f}%.

## Fonts

See fonts/LICENSES.txt: DM Serif Display (Adobe, Google, OFL), Encode Sans Condensed (The Encode Project Authors,
OFL), DM Mono (The DM Mono Project Authors, OFL), Nanum Pen Script (NHN, Sandoll, OFL), Bebas Neue (captions, OFL).

## Music and sound

Synthesised by make_score.py (a walking bass, a soft electric piano, brushes; paper flicks, a thermal printer,
needle pulls, a card reader's beep, a pen, the room); effects by the skill's build_sfx.py. Nothing sampled, nothing
licensed.

## Voice

Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and medium.en.
"""


def main():
    thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 1.6
    thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 0.67
    assert len(TITLE) <= 60, len(TITLE)
    assert "#shorts" not in (TITLE + DESC).lower()
    assert "Not financial advice" in DESC
    assert len(DESC.encode()) < 5000, len(DESC.encode())
    tags_line = DESC.strip().splitlines()[-1]
    assert 3 <= len(re.findall(r"#\w+", tags_line)) <= 5 and tags_line.startswith("#"), tags_line
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        assert "2x" in t and "MIT" in t, (k, t)
        assert str(F.CARD_BID) in s and str(F.CASH_BID) in s and "2" in s and "MIT" in s and "Celtics" in s, (k, s)
    meta = {
        "id": "178_card_vs_cash_spending", "format": "short", "pillar": "financing_traps", "speed": 1.0,
        "currency": "usd", "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": [f"{F.PAPER_NAME} ({F.PAPER_PUB}): {F.PAPER_URL}", f"{F.OCW_NAME}: {F.OCW_URL}",
                    f"{F.SPEC_NAME} ({F.SPEC_PUB}): {F.SPEC_URL}", f"{F.BLOOM_NAME} ({F.BLOOM_PUB}): {F.BLOOM_URL}",
                    f"{F.RB_NAME} ({F.RB_PUB}): {F.RB_URL}"],
        "thumbnail": {"big": "ABOUT 2x", "line": "Cash or card? Same tickets, same seats", "color": "gold"},
        "music": "audio/score.wav (synthesised by make_score.py: a walking bass, a soft electric piano, brushes; "
                 "paper flicks, a thermal printer, needle pulls, a card reader's beep, a pen; nothing sampled)",
        "air": "Wed 20 Jan 2027 06:30 IST (Tue 19 Jan, 8:00 pm ET)",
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
