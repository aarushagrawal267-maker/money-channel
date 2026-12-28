"""Writes meta.json for 167 from facts.py and checks the limits (title <= 60 characters, localised titles <= 60,
description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/167_zimbabwe_35_quadrillion/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Zimbabwe's $100 Trillion Note: Hyperinflation Explained"
D = lambda d: f"{d.day} {d:%b %Y}"  # noqa: E731

DESC = f"""Zimbabwe's 100 trillion dollar note and hyperinflation, explained: in 2015 it took 35 quadrillion Zimbabwe dollars to make one US dollar, the rate at which the central bank paid out old bank balances when it retired the currency. At the peak, in mid-November 2008, prices were doubling about every 24.7 hours (Steve Hanke's estimate).

The lesson: printing money to pay the bills wipes out savings. That is why central banks aim for low, steady inflation of about 2% a year (the US Federal Reserve's longer-run goal).

The numbers:
- 2008: the Reserve Bank of Zimbabwe's spending was financed partly by printing money (IMF, 2009).
- Peak, mid-November 2008: prices doubled about every 24.7 hours; monthly inflation about 79.6 billion percent (Hanke & Kwok 2009; Hanke-Krus table 2012). Official figures had stopped, so these are estimates from exchange rates.
- January 2009: a Z$100 trillion note (dated 2008): 100,000,000,000,000, a 1 and 14 zeros.
- 2009: the country moved to US dollars and other foreign currencies.
- 15 Jun - 30 Sep 2015: the Zimbabwe dollar was demonetised (retired). Bank balances (as at 31 Dec 2008) above Z$175 quadrillion were paid at Z$35 quadrillion = US$1, smaller balances got a flat US$5, and 2008-series cash notes were exchanged at Z$250 trillion = US$1.
- Z$35,000,000,000,000,000 / Z$100,000,000,000,000 = 350 notes (face value), shown as one press sheet of 14 x 25.
- At 2% a year a price of 100 becomes 102 after a year; in Nov 2008 a price of 100 became about 200 in about 24.7 hours. The price tickets and savings bars are illustrations.

Sources:
- Smithsonian National Museum of American History, "100,000,000,000,000 Dollars, Zimbabwe, 2008" (ID 2015.0071.1): {F.SI_URL}
- Dawn (AFP), "Zimbabwe unveils 100 trillion dollar note!", {D(F.DAWN_DATE)}: {F.DAWN_URL}
- Reserve Bank of Zimbabwe, Monetary Policy Statement, Jan 2009: {F.MPS09_URL}
- Hanke & Kwok, "On the Measurement of Zimbabwe's Hyperinflation", Cato Journal 29(2), 2009: {F.HKW_URL}
- Hanke & Krus, "World Hyperinflations" (Hanke-Krus Hyperinflation Table), Cato Working Paper no. 8, {D(F.HK_DATE)}: {F.HK_URL}
- Hanke & Bostrom, "Zimbabwe Hyperinflates, Again", Johns Hopkins Studies in Applied Economics No. 90, Oct 2017: {F.HB_URL}
- IMF, Public Information Notice No. 09/53, {D(F.IMF_DATE)}: {F.IMF_URL}
- Fortune, "Zimbabwe is getting rid of its hyperinflated currency", {D(F.FORTUNE_DATE)}: {F.FORTUNE_URL}
- BusinessTech, {D(F.BTECH_DATE)} (quoting the Reserve Bank of Zimbabwe's statement of {D(F.RBZ_STMT_DATE)}): {F.BTECH_URL}
- The Conversation, "Zimbabwe ditches its dollar, ending an economic era", {D(F.CONV_DATE)}: {F.CONV_URL}
- Reserve Bank of Zimbabwe, Monetary Policy Statement, Jan 2016 (demonetisation): {F.MPS16_URL}
- Federal Reserve Board, "Why does the Federal Reserve aim for inflation of 2 percent over the longer run?", updated {D(F.FED_DATE)}: {F.FED_URL}

Checked on {D(F.AS_OF)}. For education only. Not financial advice.
Visuals: drawn for this video (no photos, no logos). The banknote is a recreation that quotes only the real note's printed text.

#Zimbabwe #Hyperinflation #Inflation #Economics #MoneyHistory"""

LOC = {
    "es": ("El billete de 100 billones de Zimbabue: hiperinflación",
           "El billete de 100 billones de dólares de Zimbabue y la hiperinflación, explicados: en 2015 hacían falta "
           "35.000 billones de dólares zimbabuenses para 1 dólar estadounidense, la tasa con la que el banco central "
           "pagó los saldos bancarios al retirar la moneda. En el pico, a mediados de noviembre de 2008, los precios se "
           "duplicaban más o menos cada 24,7 horas (estimación de Steve Hanke). La lección: imprimir dinero para pagar "
           "las cuentas destruye los ahorros; por eso los bancos centrales buscan una inflación baja y estable, de "
           "alrededor del 2% al año. No es asesoramiento financiero."),
    "pt": ("A nota de 100 trilhões do Zimbábue: hiperinflação explicada",
           "A nota de 100 trilhões de dólares do Zimbábue e a hiperinflação, explicadas: em 2015 eram precisos 35 "
           "quatrilhões de dólares zimbabuanos para US$ 1, a taxa com que o banco central pagou os saldos bancários ao "
           "aposentar a moeda. No pico, em meados de novembro de 2008, os preços dobravam a cada 24,7 horas, mais ou "
           "menos (estimativa de Steve Hanke). A lição: imprimir dinheiro para pagar as contas destrói a poupança; por "
           "isso os bancos centrais buscam uma inflação baixa e estável, de cerca de 2% ao ano. Não é aconselhamento "
           "financeiro."),
    "hi": ("ज़िम्बाब्वे का 100 ट्रिलियन डॉलर का नोट: हाइपरइन्फ़्लेशन",
           "ज़िम्बाब्वे का 100 ट्रिलियन डॉलर का नोट और हाइपरइन्फ़्लेशन: 2015 में 1 अमेरिकी डॉलर के लिए 35 क्वाड्रिलियन "
           "ज़िम्बाब्वे डॉलर लगते थे, इसी दर पर केंद्रीय बैंक ने मुद्रा बंद करते समय पुराने बैंक बैलेंस चुकाए। नवंबर 2008 "
           "के मध्य में, चरम पर, कीमतें लगभग हर 24.7 घंटे में दोगुनी हो रही थीं (Steve Hanke का अनुमान)। सबक: बिल "
           "चुकाने के लिए पैसा छापना बचत को खत्म कर देता है, इसलिए केंद्रीय बैंक साल में लगभग 2% की कम और स्थिर "
           "महँगाई का लक्ष्य रखते हैं। यह वित्तीय सलाह नहीं है।"),
    "id": ("Uang 100 Triliun Dolar Zimbabwe: Hiperinflasi Dijelaskan",
           "Uang kertas 100 triliun dolar Zimbabwe dan hiperinflasi, dijelaskan: pada 2015 butuh 35 kuadriliun dolar "
           "Zimbabwe untuk 1 dolar AS, kurs yang dipakai bank sentral untuk membayar saldo bank lama saat mata uang itu "
           "dipensiunkan. Di puncaknya, pertengahan November 2008, harga berlipat dua kira-kira setiap 24,7 jam "
           "(perkiraan Steve Hanke). Pelajarannya: mencetak uang untuk membayar tagihan menghapus tabungan; karena itu "
           "bank sentral menargetkan inflasi rendah dan stabil, sekitar 2% per tahun. Bukan nasihat keuangan."),
    "de": ("Simbabwes 100-Billionen-Dollar-Schein: Hyperinflation",
           "Simbabwes 100-Billionen-Dollar-Schein und die Hyperinflation, erklärt: 2015 brauchte man 35 Billiarden "
           "Simbabwe-Dollar für 1 US-Dollar, zu diesem Kurs zahlte die Zentralbank alte Kontoguthaben aus, als sie die "
           "Währung abschaffte. Auf dem Höhepunkt, Mitte November 2008, verdoppelten sich die Preise etwa alle 24,7 "
           "Stunden (Schätzung von Steve Hanke). Die Lehre: Geld zu drucken, um Rechnungen zu bezahlen, vernichtet "
           "Ersparnisse; deshalb streben Zentralbanken eine niedrige, stabile Inflation von etwa 2 % pro Jahr an. Keine "
           "Finanzberatung."),
    "fr": ("Le billet de 100 000 milliards du Zimbabwe : hyperinflation",
           "Le billet de 100 000 milliards de dollars du Zimbabwe et l'hyperinflation, expliqués : en 2015, il fallait "
           "35 millions de milliards de dollars zimbabwéens pour 1 dollar américain, le taux auquel la banque centrale a "
           "remboursé les anciens soldes bancaires en retirant la monnaie. Au pic, à la mi-novembre 2008, les prix "
           "doublaient environ toutes les 24,7 heures (estimation de Steve Hanke). La leçon : imprimer de l'argent pour "
           "payer les factures détruit l'épargne ; c'est pourquoi les banques centrales visent une inflation basse et "
           "stable, d'environ 2 % par an. Ce n'est pas un conseil financier."),
}

TAGS = ["zimbabwe 100 trillion dollar note", "zimbabwe hyperinflation", "hyperinflation explained", "zimbabwe dollar",
        "35 quadrillion", "what is hyperinflation", "inflation explained", "money printing", "printing money inflation",
        "why 2 percent inflation target", "steve hanke", "economics explained", "money history", "currency collapse",
        "central banks", "inflation"]

SOURCES = [
    f"{F.SI_NAME}: {F.SI_URL}",
    f"{F.DAWN_NAME}, {D(F.DAWN_DATE)}: {F.DAWN_URL}",
    f"{F.MPS09_NAME}: {F.MPS09_URL}",
    f"{F.HKW_NAME}, 2009: {F.HKW_URL}",
    f"{F.HK_NAME}, {D(F.HK_DATE)}: {F.HK_URL}",
    f"{F.HB_NAME}, Oct 2017: {F.HB_URL}",
    f"{F.IMF_NAME}, {D(F.IMF_DATE)}: {F.IMF_URL}",
    f"{F.FORTUNE_NAME}, {D(F.FORTUNE_DATE)}: {F.FORTUNE_URL}",
    f"{F.BTECH_NAME}, {D(F.BTECH_DATE)}: {F.BTECH_URL}",
    f"{F.CONV_NAME}, {D(F.CONV_DATE)}: {F.CONV_URL}",
    f"{F.MPS16_NAME}: {F.MPS16_URL}",
    f"{F.FED_NAME}, updated {D(F.FED_DATE)}: {F.FED_URL}",
]


def main():
    tt = float(sys.argv[1]) if len(sys.argv) > 1 else 1.6
    tc = float(sys.argv[2]) if len(sys.argv) > 2 else 0.67
    assert len(TITLE) <= 60 and "#shorts" not in TITLE.lower()
    b = len(DESC.encode("utf-8"))
    assert b < 5000, b
    last = DESC.strip().split("\n")[-1]
    tags = re.findall(r"#\w+", last)
    assert 3 <= len(tags) <= 5 and last.strip() == " ".join(tags), last
    assert "Not financial advice" in DESC and "#shorts" not in DESC.lower()
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        assert "100" in t, k
        assert all(n in s for n in ("100", "35", "2008", "24", "2015", "2")), k
        assert "Steve Hanke" in s, k
    meta = {
        "id": "167_zimbabwe_35_quadrillion", "format": "short", "pillar": "markets", "speed": 1.0, "currency": "usd",
        "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": SOURCES,
        "thumbnail": {"big": "Z$35 QUADRILLION = US$1", "line": "How does money get this worthless?", "color": "red"},
        "music": "audio/score.wav (synthesised by make_score.py: a tube-light hum, a low press pulse, struck-bell "
                 "notes, a printing-press clack, a riser and octave bells for the doubling, a warm low chord; nothing "
                 "sampled)",
        "air": "Sat 16 Jan 2027 06:30 IST (Fri 15 Jan 2027, 8:00 pm ET)",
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
