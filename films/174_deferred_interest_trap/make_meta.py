"""Writes meta.json for 174 from facts.py and checks the limits (title <= 60 characters, localised titles <= 60,
description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/174_deferred_interest_trap/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "No Interest If Paid in Full? The Deferred Interest Trap"
U = F.usd

DESC = f"""No interest if paid in full? That "if" usually means deferred interest. In the CFPB's example, a {U(F.PRICE)} TV on a store card is paid down {U(F.PAY_MONTH)} a month for {F.PROMO_MONTHS} months; {U(F.LEFT)} is still owed at the deadline, so all the interest recorded since the purchase date, {U(F.INTEREST)} at a {F.APR}% rate, is added at once: you owe {U(F.OWE)}. Bankrate's {F.Y_BR} study found retail credit cards charge {F.pct(F.RETAIL_APR, 2)} APR on average.

The lesson: look for the "if". Divide the price by one month less than the promotion (here {U(F.PRICE)} / {F.TIP_MONTHS} = about {U(F.TIP_PAY, 2)} a month) and pay that every month, or pick a true 0% intro APR offer, where interest starts only on what is left when the promotion ends.

The numbers (on screen, 1 bead = $1):
- CFPB example ({F.CFPB_PUB}): a {U(F.PRICE)} TV, "No interest if paid in full in {F.PROMO_MONTHS} months", {F.APR}% during the promotion, {U(F.PAY_MONTH)} a month = {U(F.PAID)} paid, {U(F.LEFT)} left, {U(F.INTEREST)} of deferred interest, {U(F.OWE)} owed. With a 0% promotion you would owe {U(F.OWE_ZERO)}. The CFPB notes that an actual statement might be slightly different.
- Bankrate ({F.BR_PUB}; {F.CARDS_SURVEYED} retail cards surveyed {F.BR_SURVEYED}): average retail card APR {F.pct(F.RETAIL_APR, 2)}; store-only cards {F.pct(F.STORE_ONLY_APR, 2)}; co-branded cards {F.pct(F.COBRAND_APR, 2)}.
- The rule of thumb: {U(F.PRICE)} / {F.TIP_MONTHS} = $36.36..., rounded up to {U(F.TIP_PAY, 2)} a month, clears the balance in {F.TIP_MONTHS} months, one month before the deadline.

Sources:
- CFPB ({F.CFPB_AUTHOR}), "How to understand special promotional financing offers on credit cards", {F.CFPB_PUB}: {F.CFPB_URL}
- Bankrate, "Average Retail Credit Card APR Remains Above 30%, Near a Record High", {F.BR_PUB}: {F.BR_URL}

Not affiliated with or endorsed by the CFPB, Bankrate or any store. No logos are shown. Everything on screen is drawn for this video (no photos); the yellow promo card is a recreation that uses the CFPB example's wording.

For education only. Not financial advice.

#DeferredInterest #CreditCards #StoreCard #PersonalFinance"""

LOC = {
    "es": ("\u00bfSin intereses si pagas todo? La trampa del inter\u00e9s diferido",
           "En el ejemplo de la CFPB, un televisor de $400 con tarjeta de tienda y \u00absin intereses si se paga "
           "todo en 12 meses\u00bb, al 25%: pagas $25 al mes ($300) y al final del plazo quedan $100, as\u00ed que "
           "se suman los $65 de inter\u00e9s acumulados desde el primer d\u00eda: debes $165. Seg\u00fan Bankrate "
           "(2025), las tarjetas de tiendas cobran de media un 30,14%. Lecci\u00f3n: busca el \u00absi\u00bb; divide "
           "el precio entre un mes menos que la promoci\u00f3n o elige un 0% real. No es asesoramiento financiero."),
    "pt": ("Sem juros se pagar tudo? A armadilha dos juros diferidos",
           "No exemplo do CFPB, uma TV de $400 num cart\u00e3o de loja com \u201csem juros se pago integralmente em "
           "12 meses\u201d, a 25%: voc\u00ea paga $25 por m\u00eas ($300) e restam $100 no prazo final, ent\u00e3o "
           "entram os $65 de juros acumulados desde o primeiro dia: voc\u00ea deve $165. Segundo o Bankrate (2025), "
           "cart\u00f5es de lojas cobram em m\u00e9dia 30,14%. Li\u00e7\u00e3o: procure o \u201cse\u201d; divida o "
           "pre\u00e7o por um m\u00eas a menos que a promo\u00e7\u00e3o ou escolha um 0% de verdade. N\u00e3o \u00e9 "
           "aconselhamento financeiro."),
    "hi": ("\u092a\u0942\u0930\u093e \u091a\u0941\u0915\u093e\u0913 \u0924\u094b \u092c\u094d\u092f\u093e\u091c "
           "\u0928\u0939\u0940\u0902? \u0938\u094d\u0925\u0917\u093f\u0924 \u092c\u094d\u092f\u093e\u091c "
           "\u0915\u093e \u091c\u093e\u0932",
           "CFPB \u0915\u0947 \u0909\u0926\u093e\u0939\u0930\u0923 \u092e\u0947\u0902 $400 \u0915\u093e TV "
           "\u0938\u094d\u091f\u094b\u0930 \u0915\u093e\u0930\u094d\u0921 \u092a\u0930, \u0911\u092b\u093c\u0930 "
           "\u201c12 \u092e\u0939\u0940\u0928\u0947 \u092e\u0947\u0902 \u092a\u0942\u0930\u093e \u091a\u0941\u0915"
           "\u093e\u0913 \u0924\u094b \u092c\u094d\u092f\u093e\u091c \u0928\u0939\u0940\u0902\u201d, \u0926\u0930 "
           "25%\u0964 \u0939\u0930 \u092e\u0939\u0940\u0928\u0947 $25 ($300) \u091a\u0941\u0915\u093e\u090f, "
           "\u0906\u0916\u093f\u0930\u0940 \u0924\u093e\u0930\u0940\u0916 \u092a\u0930 $100 \u092c\u093e\u0915"
           "\u0940, \u0924\u094b \u092a\u0939\u0932\u0947 \u0926\u093f\u0928 \u0938\u0947 \u091c\u0941\u0921\u093c"
           "\u093e $65 \u092c\u094d\u092f\u093e\u091c \u091c\u0941\u0921\u093c \u0917\u092f\u093e: \u0905\u092c "
           "$165 \u0926\u0947\u0928\u0947 \u0939\u0948\u0902\u0964 Bankrate (2025) \u0915\u0947 \u0905\u0928\u0941"
           "\u0938\u093e\u0930 \u0938\u094d\u091f\u094b\u0930 \u0915\u093e\u0930\u094d\u0921\u094b\u0902 \u0915"
           "\u0940 \u0914\u0938\u0924 \u0926\u0930 30.14% \u0939\u0948\u0964 \u0938\u092c\u0915: \u201c\u0905\u0917"
           "\u0930\u201d \u0926\u0947\u0916\u093f\u090f; \u0915\u0940\u092e\u0924 \u0915\u094b \u0911\u092b\u093c"
           "\u0930 \u0938\u0947 \u090f\u0915 \u092e\u0939\u0940\u0928\u093e \u0915\u092e \u0938\u0947 \u092d\u093e"
           "\u0917 \u0926\u0947\u0915\u0930 \u091a\u0941\u0915\u093e\u0907\u090f, \u092f\u093e \u0938\u091a\u094d"
           "\u091a\u093e 0% \u0911\u092b\u093c\u0930 \u091a\u0941\u0928\u093f\u090f\u0964 \u092f\u0939 \u0935\u093f"
           "\u0924\u094d\u0924\u0940\u092f \u0938\u0932\u093e\u0939 \u0928\u0939\u0940\u0902 \u0939\u0948\u0964"),
    "id": ("Tanpa Bunga Jika Lunas? Jebakan Bunga Tertunda",
           "Dalam contoh CFPB, TV seharga $400 dengan kartu toko dan tawaran \u201ctanpa bunga jika lunas dalam 12 "
           "bulan\u201d, bunga 25%: Anda membayar $25 per bulan ($300) dan sisa $100 saat tenggat, jadi bunga $65 "
           "yang tercatat sejak hari pertama ditambahkan: utang Anda $165. Menurut Bankrate (2025), kartu toko rata-"
           "rata mengenakan 30,14%. Pelajaran: cari kata \u201cjika\u201d; bagi harga dengan satu bulan lebih "
           "sedikit dari masa promo, atau pilih 0% sungguhan. Bukan nasihat keuangan."),
    "de": ("Keine Zinsen bei voller Zahlung? Die Falle der Zinsstundung",
           "Im Beispiel der US-Verbraucherbeh\u00f6rde CFPB: ein Fernseher f\u00fcr $400 auf einer Kundenkarte mit "
           "\u201ekeine Zinsen bei voller Zahlung in 12 Monaten\u201c, 25 % Zins. Sie zahlen $25 im Monat ($300), "
           "zum Stichtag fehlen $100, also kommen die seit dem ersten Tag notierten $65 Zinsen dazu: Sie schulden "
           "$165. Laut Bankrate (2025) kosten Kundenkreditkarten im Schnitt 30,14 %. Lektion: Achten Sie auf das "
           "\u201ewenn\u201c; teilen Sie den Preis durch einen Monat weniger als die Aktion, oder w\u00e4hlen Sie "
           "echte 0 %. Keine Finanzberatung."),
    "fr": ("Sans int\u00e9r\u00eats si tout est pay\u00e9 ? Le pi\u00e8ge du diff\u00e9r\u00e9",
           "Dans l'exemple de la CFPB, un t\u00e9l\u00e9viseur \u00e0 $400 sur une carte de magasin avec \u00ab sans "
           "int\u00e9r\u00eats si pay\u00e9 en totalit\u00e9 en 12 mois \u00bb, \u00e0 25 % : vous payez $25 par mois "
           "($300) et il reste $100 \u00e0 l'\u00e9ch\u00e9ance, donc les $65 d'int\u00e9r\u00eats not\u00e9s depuis "
           "le premier jour s'ajoutent : vous devez $165. Selon Bankrate (2025), les cartes de magasin co\u00fbtent en "
           "moyenne 30,14 %. Le\u00e7on : rep\u00e9rez le \u00ab si \u00bb ; divisez le prix par un mois de moins que "
           "la promotion, ou choisissez un vrai 0 %. Ce n'est pas un conseil financier."),
}

TAGS = ["deferred interest", "no interest if paid in full", "deferred interest explained", "how deferred interest works",
        "store credit card", "store card trap", "0% apr vs deferred interest", "retail credit card apr",
        "credit card interest", "promotional financing", "same as cash financing", "cfpb", "credit card tips",
        "personal finance", "money tips"]


def main():
    thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 1.6
    thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    assert len(TITLE) <= 60, len(TITLE)
    assert "#shorts" not in (TITLE + DESC).lower()
    assert len(DESC.encode()) < 5000, len(DESC.encode())
    assert "not financial advice" in DESC.lower()
    tags_line = DESC.strip().splitlines()[-1]
    assert 3 <= len(re.findall(r"#\w+", tags_line)) <= 5 and tags_line.startswith("#")
    assert sum(len(t) + 1 for t in TAGS) < 500
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        for num in ("$400", "$25", "$300", "$100", "$65", "$165", "25", "12", "30,14" if k != "hi" else "30.14"):
            assert num in s, (k, num)
        assert "CFPB" in s and "Bankrate" in s, k
    meta = dict(id="174_deferred_interest_trap", format="short", pillar="financing_traps", speed=1.0,
                currency="usd", title=TITLE, description=DESC, tags=TAGS,
                localizations={k: dict(title=t, summary=s) for k, (t, s) in LOC.items()},
                sources=[f"{F.CFPB_NAME} ({F.CFPB_AUTHOR}, {F.CFPB_PUB}): {F.CFPB_URL}",
                         f"{F.BR_NAME} ({F.BR_PUB}): {F.BR_URL}"],
                thumbnail=dict(big=f"{U(F.INTEREST)} OF INTEREST", line=f"On a {U(F.LEFT)} balance?", color="red"),
                music="audio/score.wav (synthesised by make_score.py: a felt piano, a soft pad, a glass bell, a low "
                      "pulse, the room, glass beads; nothing sampled)",
                air="Mon 18 Jan 2027 22:30 IST (12:00 pm ET)",
                photos=[],
                thumb_t=thumb_t, thumb_cut=thumb_cut)
    (HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
    print("meta.json:", TITLE, len(TITLE), "chars; description", len(DESC.encode()), "bytes; thumb", thumb_t, thumb_cut)
    for k, (t, s) in LOC.items():
        print(f"  {k} {len(t):2d} {t}")


if __name__ == "__main__":
    main()
