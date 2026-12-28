"""Writes meta.json for 173 from facts.py and checks the limits (title <= 60 characters, localised titles <= 60,
description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/173_flipkart_walmart_1_lakh_crore/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Why Walmart Paid \u20b91.05 Lakh Crore for Flipkart"
R = F.RUPEE
LAKH = f"{float(F.PAID_INR_LAKH_CR):.2f}"                             # 1.05

DESC = f"""Why did Walmart pay {R}{LAKH} lakh crore (about ${F.PAID_USD_B} billion) for Flipkart? In May {F.Y_DEAL}, Walmart agreed to buy about {F.STAKE_PCT}% of Flipkart, the company two former Amazon employees started in {F.Y_FOUND} by selling books online; the deal valued all of Flipkart at ${float(F.VALUE_2018_USD_B):g} billion. A {F.Y_2023} stake sale valued it at ${F.VALUE_2023_USD_B} billion, and PhonePe, the payments start-up Flipkart bought in {F.Y_PHONEPE}, now handles about {F.UPI_SHARE}% of India's UPI transactions.

The lesson: buyers pay for customers and habits, not for what a company sells today.

The numbers (on screen, 1 book = $1 billion; 1 square = 1% of UPI transactions):
- Walmart, May 9, 2018: approximately ${F.PAID_USD_B} billion for an initial stake of approximately {F.STAKE_PCT}%. PTI converted it to Rs {LAKH} lakh crore ({R}{F.inr_group(F.PAID_INR_CR)} crore); other outlets used another exchange rate (about Rs 1.07 lakh crore).
- The deal valued Flipkart at ${float(F.VALUE_2018_USD_B):g} billion (PTI). On screen: a stack of 20.8 books, the bottom 16 gold (Walmart's ~${F.PAID_USD_B} billion).
- Flipkart was founded in {F.Y_FOUND} by Sachin Bansal and Binny Bansal (not related), former Amazon employees; like Amazon it started as an online bookstore (AFP). By {F.Y_DEAL} it offered over {F.PRODUCTS_M} million products in {F.CATEGORIES}+ categories (Walmart).
- Flipkart acquired PhonePe, a payments start-up, in April {F.Y_PHONEPE}.
- July {F.Y_2023}: Walmart paid ${float(F.TIGER_USD_B):g} billion for Tiger Global's remaining stake, a deal that valued Flipkart at ${F.VALUE_2023_USD_B} billion (Bloomberg, citing Tiger Global's letter to investors).
- November 2026: PhonePe had {float(F.UPI_SHARE_INC42):.2f}% of UPI transactions by volume (NPCI data via Inc42; 11.1 billion of 24.72 billion), shown as about {F.UPI_SHARE}%.

Sources:
- Walmart, "Walmart to Invest in Flipkart Group, India's Innovative eCommerce Company", {F.WMT_PUB}: {F.WMT_URL}
- PTI, "Walmart buys 77% stake in Flipkart for $16 bn", {F.PTI_PUB} (Millennium Post): {F.PTI_URL}
- AFP, "Walmart buys 77% of India's Flipkart for $16 bn", {F.AFP_PUB} (Phys.org): {F.AFP_URL}
- The News Minute, "Flipkart acquires payment firm PhonePe", {F.TNM_PUB}: {F.TNM_URL}
- Bloomberg, "Walmart Buys Tiger Global's Flipkart Stake for $1.4 Billion", Jul 2023: {F.BBG_URL}
- Inc42, "Navi Gains UPI Market Share In November, Google Pay And Paytm Slip", {F.INC42_PUB}: {F.INC42_URL}

Not affiliated with or endorsed by Walmart, Flipkart, PhonePe or anyone named. No logos are shown; names are typed. Everything on screen is drawn for this video (no photos).

For education only. Not financial advice; no stock tips.

#Flipkart #Walmart #PhonePe #UPI #Business"""

LOC = {
    "es": ("\u00bfPor qu\u00e9 Walmart pag\u00f3 \u20b91,05 lakh crore por Flipkart?",
           "En 2018 Walmart pag\u00f3 unos 16.000 millones de d\u00f3lares (\u20b91,05 lakh crore, seg\u00fan PTI) por "
           "el 77% de Flipkart, que empez\u00f3 en 2007 vendiendo libros en l\u00ednea; el acuerdo la valor\u00f3 en "
           "20.800 millones. En 2023 vali\u00f3 35.000 millones, y PhonePe, que Flipkart compr\u00f3 en 2016, maneja "
           "cerca del 45% de los pagos UPI de India. Lecci\u00f3n: se paga por clientes y h\u00e1bitos. No es "
           "asesoramiento financiero."),
    "pt": ("Por que o Walmart pagou \u20b91,05 lakh crore pela Flipkart?",
           "Em 2018, o Walmart pagou cerca de US$ 16 bilh\u00f5es (\u20b91,05 lakh crore, segundo a PTI) por 77% da "
           "Flipkart, que come\u00e7ou em 2007 vendendo livros on-line; o neg\u00f3cio avaliou a empresa em US$ 20,8 "
           "bilh\u00f5es. Em 2023, valia US$ 35 bilh\u00f5es, e a PhonePe, comprada pela Flipkart em 2016, faz cerca "
           "de 45% dos pagamentos UPI da \u00cdndia. Li\u00e7\u00e3o: paga-se por clientes e h\u00e1bitos. N\u00e3o "
           "\u00e9 aconselhamento financeiro."),
    "hi": ("Walmart \u0928\u0947 Flipkart \u0915\u0947 \u0932\u093f\u090f \u20b91.05 \u0932\u093e\u0916 "
           "\u0915\u0930\u094b\u0921\u093c \u0915\u094d\u092f\u094b\u0902 \u0926\u093f\u090f?",
           "2018 \u092e\u0947\u0902 Walmart \u0928\u0947 Flipkart \u0915\u0940 77% \u0939\u093f\u0938\u094d\u0938"
           "\u0947\u0926\u093e\u0930\u0940 \u0915\u0947 \u0932\u093f\u090f \u0932\u0917\u092d\u0917 $16 \u0905"
           "\u0930\u092c (PTI \u0915\u0947 \u0905\u0928\u0941\u0938\u093e\u0930 \u20b91.05 \u0932\u093e\u0916 "
           "\u0915\u0930\u094b\u0921\u093c) \u0926\u093f\u090f\u0964 Flipkart 2007 \u092e\u0947\u0902 \u0911\u0928"
           "\u0932\u093e\u0907\u0928 \u0915\u093f\u0924\u093e\u092c\u0947\u0902 \u092c\u0947\u091a\u0915\u0930 "
           "\u0936\u0941\u0930\u0942 \u0939\u0941\u0906 \u0925\u093e; \u0938\u094c\u0926\u0947 \u092e\u0947\u0902 "
           "\u0909\u0938\u0915\u0940 \u0915\u0940\u092e\u0924 $20.8 \u0905\u0930\u092c \u0906\u0901\u0915\u0940 "
           "\u0917\u0908\u0964 2023 \u092e\u0947\u0902 $35 \u0905\u0930\u092c, \u0914\u0930 2016 \u092e\u0947\u0902 "
           "\u0916\u0930\u0940\u0926\u093e \u0917\u092f\u093e PhonePe \u0906\u091c \u0932\u0917\u092d\u0917 45% "
           "UPI \u092d\u0941\u0917\u0924\u093e\u0928 \u0938\u0902\u092d\u093e\u0932\u0924\u093e \u0939\u0948\u0964 "
           "\u0938\u092c\u0915: \u0916\u0930\u0940\u0926\u093e\u0930 \u0917\u094d\u0930\u093e\u0939\u0915\u094b"
           "\u0902 \u0914\u0930 \u0906\u0926\u0924\u094b\u0902 \u0915\u0947 \u0932\u093f\u090f \u092a\u0948\u0938"
           "\u0947 \u0926\u0947\u0924\u0947 \u0939\u0948\u0902\u0964 \u092f\u0939 \u0935\u093f\u0924\u094d\u0924"
           "\u0940\u092f \u0938\u0932\u093e\u0939 \u0928\u0939\u0940\u0902 \u0939\u0948\u0964"),
    "id": ("Kenapa Walmart Bayar \u20b91,05 Lakh Crore untuk Flipkart?",
           "Pada 2018 Walmart membayar sekitar US$16 miliar (\u20b91,05 lakh crore menurut PTI) untuk 77% Flipkart, "
           "yang dimulai pada 2007 dengan menjual buku online; nilai seluruh Flipkart dalam kesepakatan itu US$20,8 "
           "miliar. Pada 2023 nilainya US$35 miliar, dan PhonePe, yang dibeli Flipkart pada 2016, kini menangani "
           "sekitar 45% transaksi UPI India. Pelajaran: pembeli membayar pelanggan dan kebiasaan. Bukan nasihat "
           "keuangan."),
    "de": ("Warum zahlte Walmart \u20b91,05 Lakh Crore f\u00fcr Flipkart?",
           "2018 zahlte Walmart rund 16 Mrd. US-Dollar (laut PTI \u20b91,05 Lakh Crore) f\u00fcr 77 % von Flipkart, "
           "das 2007 mit dem Online-Verkauf von B\u00fcchern begann; der Deal bewertete Flipkart mit 20,8 Mrd. "
           "Dollar. 2023 waren es 35 Mrd., und PhonePe, 2016 von Flipkart gekauft, wickelt heute rund 45 % der "
           "UPI-Zahlungen Indiens ab. Lektion: K\u00e4ufer zahlen f\u00fcr Kunden und Gewohnheiten. Keine "
           "Finanzberatung."),
    "fr": ("Pourquoi Walmart a pay\u00e9 \u20b91,05 lakh crore pour Flipkart ?",
           "En 2018, Walmart a pay\u00e9 environ 16 milliards de dollars (\u20b91,05 lakh crore selon PTI) pour 77 % "
           "de Flipkart, n\u00e9e en 2007 en vendant des livres en ligne ; l'accord valorisait Flipkart \u00e0 20,8 "
           "milliards. En 2023, 35 milliards, et PhonePe, rachet\u00e9e par Flipkart en 2016, traite environ 45 % des "
           "paiements UPI en Inde. Le\u00e7on : on paie pour des clients et des habitudes. Ce n'est pas un conseil "
           "financier."),
}

TAGS = ["why walmart bought flipkart", "walmart flipkart deal", "flipkart walmart 16 billion",
        "walmart flipkart 77 percent", "1.05 lakh crore", "flipkart history", "flipkart founders",
        "sachin bansal binny bansal", "flipkart valuation", "phonepe", "phonepe upi market share",
        "upi market share", "indian startups", "business lessons", "acquisitions explained"]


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
        assert any(x in t for x in ("1,05", "1.05")) and "\u20b9" in t and "Walmart" in t and "Flipkart" in t, k
        assert any(x in s for x in ("1,05", "1.05")) and "77" in s and "45" in s and "35" in s, k
        assert "PhonePe" in s and "UPI" in s, k
    meta = dict(id="173_flipkart_walmart_1_lakh_crore", format="short", pillar="business", speed=1.0,
                currency="inr", title=TITLE, description=DESC, tags=TAGS,
                localizations={k: dict(title=t, summary=s) for k, (t, s) in LOC.items()},
                sources=[f"{F.WMT_NAME} ({F.WMT_PUB}): {F.WMT_URL}",
                         f"{F.PTI_NAME} ({F.PTI_PUB}): {F.PTI_URL}",
                         f"{F.AFP_NAME} ({F.AFP_PUB}): {F.AFP_URL}",
                         f"{F.TNM_NAME} ({F.TNM_PUB}): {F.TNM_URL}",
                         f"{F.BBG_NAME} ({F.BBG_PUB}): {F.BBG_URL}",
                         f"{F.INC42_NAME} ({F.INC42_PUB}): {F.INC42_URL}"],
                thumbnail=dict(big=f"{R}{LAKH} LAKH CRORE", line="Why did Walmart pay this for Flipkart?",
                               color="gold"),
                music="audio/score.wav (synthesised by make_score.py: a tanpura-like drone, a soft pad, a hammered-"
                      "dulcimer figure, the room, book drops, gold glints, swatch ticks, sub hits; nothing sampled)",
                air="Mon 18 Jan 2027 18:30 IST (8:00 am ET)",
                photos=[],
                thumb_t=thumb_t, thumb_cut=thumb_cut)
    (HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
    print("meta.json:", TITLE, len(TITLE), "chars; description", len(DESC.encode()), "bytes; thumb", thumb_t, thumb_cut)
    for k, (t, s) in LOC.items():
        print(f"  {k} {len(t):2d} {t}")


if __name__ == "__main__":
    main()
