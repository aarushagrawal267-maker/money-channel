"""Writes meta.json for 176 from facts.py and checks the limits (title <= 60 characters, localised titles <= 60,
description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/176_spotify_18_years_profit/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "How Spotify Makes Money: First Yearly Profit After 18 Years"
NET24 = F.eur_b(F.NET_2024_M, 2)                       # EUR1.14B
REV24 = F.eur_b(F.REV_2024_M, 1)                       # EUR15.7B
NET25 = F.eur_b(F.NET_2025_M, 1)                       # EUR2.2B
REV25 = F.eur_b(F.REV_2025_M, 1)                       # EUR17.2B
E = F.EUR

DESC = f"""How does Spotify make money, and why did it take so long to profit? Spotify, founded in {F.Y_FOUNDED}, reported its first full-year profit for {F.Y_PROFIT}: {E}1.14 billion of net income on {E}15.7 billion of revenue, after a {E}{-F.NET_2023_M} million loss in 2023. It pays roughly two-thirds of its revenue to music rights holders (more than ${F.PAID_2025_USD_B} billion to the music industry in {F.Y_PAID}, by its own count), so for years more listeners meant bigger royalty bills, not profit.

What changed: prices went up (US Premium from $9.99 to $11.99 a month, in July 2023 and July 2024) and the staff shrank by about a fifth. In 2025, net income nearly doubled to {E}2.2 billion while revenue grew about 10%. The lesson: when your biggest cost grows with every sale, profit comes from price and cost, not just growth.

The numbers (on screen, 1 LED cell = {E}100 million):
- Founded in {F.Y_FOUNDED} (Spotify 20-F); first full-year profit in {F.Y_PROFIT}: {F.YEARS} years.
- FY2024: net income {E}{F.NET_2024_M:,} million, revenue {E}{F.REV_2024_M:,} million (about {round(float(F.CENTS_2024))} cents of profit per euro); FY2023: net loss {E}{-F.NET_2023_M} million.
- FY2025: net income {E}{F.NET_2025_M:,} million (operating income {E}{F.OP_2025_M:,} million), revenue {E}{F.REV_2025_M:,} million (+10%; about {round(float(F.CENTS_2025))} cents per euro).
- Paid to the music industry: over $11 billion in 2025 (Spotify). Roughly two-thirds of revenue to rights holders (Spotify for Artists).
- Monthly users: {F.MAU_2020_M}M (2020) to {F.MAU_2023_M}M (2023). Staff: {F.STAFF_END23:,} full-time at the end of 2023, {F.STAFF_END24:,} at the end of 2024 (-21%; Variety reported -20.4%).
- Figures in euros are Spotify's reporting currency; the payout and the US price are in dollars, as reported.

Sources:
- Spotify Q4 2024 shareholder deck (SEC Form 6-K, Ex. 99.1), {F.SP24_PUB}: {F.SP24_URL}
- Spotify Q4 2025 shareholder deck (SEC Form 6-K, Ex. 99.1), {F.SP25_PUB}: {F.SP25_URL}
- Spotify Q4 2023 shareholder deck (SEC Form 6-K, Ex. 99.1), {F.SP23_PUB}: {F.SP23_URL}
- Spotify annual report 2024 (Form 20-F), {F.F20_PUB}: {F.F20_URL}
- Spotify newsroom, Q4 2024 earnings, {F.NR24_PUB}: {F.NR24_URL}
- Spotify newsroom, Loud & Clear, {F.LC_PUB}: {F.LC_URL}
- Spotify for Artists, Royalties guide (undated page, read Dec 28, 2026): {F.SFA_URL}
- The Irish Times (Bloomberg), {F.IT_PUB}: {F.IT_URL}
- Variety, {F.VA_PUB}: {F.VA_URL}
- TechCrunch, {F.TC_PUB}: {F.TC_URL}
- Music Business Worldwide, {F.MBW_PUB}: {F.MBW_URL}

Not affiliated with or endorsed by Spotify. No logos and no photos: everything on screen is drawn for this video.

For education only. Not financial advice.

#Spotify #HowCompaniesMakeMoney #Business #MusicStreaming #CaseStudy"""

LOC = {
    "es": ("C\u00f3mo gana dinero Spotify: 1.\u00aa ganancia anual en 18 a\u00f1os",
           "Spotify, fundada en 2006, tuvo su primer a\u00f1o completo con ganancias en 2024: \u20ac1,14 mil millones de "
           "beneficio neto con \u20ac15,7 mil millones de ingresos. Paga cerca de dos tercios de sus ingresos a los "
           "titulares de derechos musicales (m\u00e1s de $11 mil millones en 2025), as\u00ed que m\u00e1s oyentes "
           "significaban facturas m\u00e1s grandes. Subi\u00f3 precios y redujo su plantilla en un quinto; en 2025 el "
           "beneficio casi se duplic\u00f3, a \u20ac2,2 mil millones. Lecci\u00f3n: si tu mayor costo crece con cada "
           "venta, la ganancia sale del precio y del costo. No es asesoramiento financiero."),
    "pt": ("Como o Spotify ganha dinheiro: 1\u00ba lucro anual em 18 anos",
           "O Spotify, fundado em 2006, teve seu primeiro ano inteiro de lucro em 2024: \u20ac1,14 bilh\u00e3o de lucro "
           "l\u00edquido sobre \u20ac15,7 bilh\u00f5es de receita. Ele paga cerca de dois ter\u00e7os da receita aos "
           "detentores de direitos musicais (mais de $11 bilh\u00f5es em 2025), ent\u00e3o mais ouvintes significavam "
           "contas maiores. Subiu pre\u00e7os e cortou um quinto da equipe; em 2025 o lucro quase dobrou, para \u20ac2,2 "
           "bilh\u00f5es. Li\u00e7\u00e3o: se o seu maior custo cresce a cada venda, o lucro vem do pre\u00e7o e do custo. "
           "N\u00e3o \u00e9 aconselhamento financeiro."),
    "hi": ("Spotify \u0915\u0948\u0938\u0947 \u0915\u092e\u093e\u0924\u093e \u0939\u0948: 18 \u0938\u093e\u0932 "
           "\u092c\u093e\u0926 \u092a\u0939\u0932\u093e \u0938\u093e\u0932\u093e\u0928\u093e \u092e\u0941\u0928\u093e"
           "\u092b\u093c\u093e",
           "2006 \u092e\u0947\u0902 \u0936\u0941\u0930\u0942 \u0939\u0941\u0908 Spotify \u0915\u094b \u092a\u0939\u0932"
           "\u093e \u092a\u0942\u0930\u0947 \u0938\u093e\u0932 \u0915\u093e \u092e\u0941\u0928\u093e\u092b\u093c\u093e "
           "2024 \u092e\u0947\u0902 \u0939\u0941\u0906: \u20ac15.7 \u092c\u093f\u0932\u093f\u092f\u0928 \u0915\u0940 "
           "\u0915\u092e\u093e\u0908 \u092a\u0930 \u20ac1.14 \u092c\u093f\u0932\u093f\u092f\u0928 \u0915\u093e \u0936"
           "\u0941\u0926\u094d\u0927 \u092e\u0941\u0928\u093e\u092b\u093c\u093e\u0964 \u0935\u0939 \u0905\u092a\u0928"
           "\u0940 \u0915\u092e\u093e\u0908 \u0915\u093e \u0932\u0917\u092d\u0917 \u0926\u094b-\u0924\u093f\u0939\u093e"
           "\u0908 \u0938\u0902\u0917\u0940\u0924 \u0915\u0947 \u0905\u0927\u093f\u0915\u093e\u0930\u0927\u093e\u0930"
           "\u0915\u094b\u0902 \u0915\u094b \u0926\u0947\u0924\u0940 \u0939\u0948 (2025 \u092e\u0947\u0902 $11 "
           "\u092c\u093f\u0932\u093f\u092f\u0928 \u0938\u0947 \u091c\u093c\u094d\u092f\u093e\u0926\u093e), \u0907\u0938"
           "\u0932\u093f\u090f \u091c\u093c\u094d\u092f\u093e\u0926\u093e \u0936\u094d\u0930\u094b\u0924\u093e "
           "\u092e\u0924\u0932\u092c \u092c\u0921\u093c\u0947 \u092c\u093f\u0932\u0964 \u0915\u0940\u092e\u0924\u0947"
           "\u0902 \u092c\u0922\u093c\u0940\u0902 \u0914\u0930 \u0938\u094d\u091f\u093e\u092b\u093c \u0932\u0917\u092d"
           "\u0917 \u092a\u093e\u0901\u091a\u0935\u093e\u0901 \u0939\u093f\u0938\u094d\u0938\u093e \u0918\u091f\u093e; "
           "2025 \u092e\u0947\u0902 \u092e\u0941\u0928\u093e\u092b\u093c\u093e \u0932\u0917\u092d\u0917 \u0926\u094b"
           "\u0917\u0941\u0928\u093e, \u20ac2.2 \u092c\u093f\u0932\u093f\u092f\u0928\u0964 \u0938\u092c\u0915: \u091c"
           "\u092c \u0938\u092c\u0938\u0947 \u092c\u0921\u093c\u0940 \u0932\u093e\u0917\u0924 \u0939\u0930 \u092c"
           "\u093f\u0915\u094d\u0930\u0940 \u0915\u0947 \u0938\u093e\u0925 \u092c\u0922\u093c\u0947, \u0924\u094b "
           "\u092e\u0941\u0928\u093e\u092b\u093c\u093e \u0915\u0940\u092e\u0924 \u0914\u0930 \u0932\u093e\u0917\u0924 "
           "\u0938\u0947 \u0906\u0924\u093e \u0939\u0948\u0964 \u092f\u0939 \u0935\u093f\u0924\u094d\u0924\u0940\u092f "
           "\u0938\u0932\u093e\u0939 \u0928\u0939\u0940\u0902 \u0939\u0948\u0964"),
    "id": ("Cara Spotify Cari Uang: Laba Tahunan Pertama Usai 18 Tahun",
           "Spotify, didirikan pada 2006, mencatat laba setahun penuh pertamanya pada 2024: laba bersih \u20ac1,14 "
           "miliar dari pendapatan \u20ac15,7 miliar. Spotify membayar sekitar dua pertiga pendapatannya kepada "
           "pemegang hak musik (lebih dari $11 miliar pada 2025), jadi lebih banyak pendengar berarti tagihan lebih "
           "besar. Harga dinaikkan dan jumlah staf berkurang sekitar seperlima; pada 2025 laba hampir dua kali lipat, "
           "menjadi \u20ac2,2 miliar. Pelajaran: jika biaya terbesarmu naik bersama setiap penjualan, laba datang "
           "dari harga dan biaya. Bukan nasihat keuangan."),
    "de": ("So verdient Spotify Geld: Erster Jahresgewinn nach 18 Jahren",
           "Spotify, gegr\u00fcndet 2006, meldete f\u00fcr 2024 den ersten Gewinn \u00fcber ein ganzes Jahr: \u20ac1,14 "
           "Mrd. Nettogewinn bei \u20ac15,7 Mrd. Umsatz. Rund zwei Drittel des Umsatzes gehen an die Rechteinhaber der "
           "Musik (2025 mehr als $11 Mrd.), also hie\u00dfen mehr H\u00f6rer gr\u00f6\u00dfere Rechnungen. Spotify erh"
           "\u00f6hte die Preise und baute etwa ein F\u00fcnftel der Belegschaft ab; 2025 hat sich der Gewinn auf "
           "\u20ac2,2 Mrd. fast verdoppelt. Lektion: Wenn die gr\u00f6\u00dften Kosten mit jedem Verkauf wachsen, kommt "
           "Gewinn aus Preis und Kosten. Keine Finanzberatung."),
    "fr": ("Comment Spotify gagne sa vie : 1er bénéfice annuel en 18 ans",
           "Spotify, fond\u00e9 en 2006, a annonc\u00e9 son premier b\u00e9n\u00e9fice sur une ann\u00e9e enti\u00e8re "
           "pour 2024 : 1,14 milliard d'euros de b\u00e9n\u00e9fice net pour 15,7 milliards d'euros de chiffre "
           "d'affaires. Il reverse environ deux tiers de ses revenus aux ayants droit de la musique (plus de 11 "
           "milliards de dollars en 2025) : plus d'auditeurs voulait dire plus de factures. Hausse des prix et "
           "effectifs r\u00e9duits d'environ un cinqui\u00e8me ; en 2025 le b\u00e9n\u00e9fice a presque doubl\u00e9, "
           "\u00e0 2,2 milliards d'euros. Le\u00e7on : quand votre plus gros co\u00fbt grandit avec chaque vente, le "
           "profit vient du prix et des co\u00fbts. Ce n'est pas un conseil financier."),
}

TAGS = ["how spotify makes money", "spotify profit", "spotify first profit", "spotify first annual profit",
        "spotify 18 years", "spotify business model", "spotify royalties", "spotify earnings 2024",
        "spotify earnings 2025", "spotify price increase", "spotify layoffs", "music streaming business",
        "business case study", "how companies make money", "money lessons"]


def main():
    thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 1.6
    thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    assert len(TITLE) <= 60, len(TITLE)
    assert "#shorts" not in (TITLE + DESC).lower()
    assert "Not financial advice" in DESC
    assert len(DESC.encode()) < 5000, len(DESC.encode())
    tags_line = DESC.strip().splitlines()[-1]
    assert 3 <= len(re.findall(r"#\w+", tags_line)) <= 5 and tags_line.startswith("#"), tags_line
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        assert "18" in t and "Spotify" in t, (k, t)
        for v in ("1,14" if k not in ("hi",) else "1.14", "2006", "11"):
            assert v in s, (k, v)
    meta = {
        "id": "176_spotify_18_years_profit", "format": "short", "pillar": "business", "speed": 1.0,
        "currency": "usd", "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": [f"{n} ({p}): {u}" for n, p, u in (
            (F.SP24_NAME, F.SP24_PUB, F.SP24_URL), (F.SP25_NAME, F.SP25_PUB, F.SP25_URL),
            (F.SP23_NAME, F.SP23_PUB, F.SP23_URL), (F.F20_NAME, F.F20_PUB, F.F20_URL),
            (F.NR24_NAME, F.NR24_PUB, F.NR24_URL), (F.LC_NAME, F.LC_PUB, F.LC_URL),
            (F.SFA_NAME, F.SFA_PUB, F.SFA_URL), (F.IT_NAME, F.IT_PUB, F.IT_URL), (F.VA_NAME, F.VA_PUB, F.VA_URL),
            (F.TC_NAME, F.TC_PUB, F.TC_URL), (F.MBW_NAME, F.MBW_PUB, F.MBW_URL))],
        "thumbnail": {"big": "18 YEARS", "line": "to a full-year profit", "color": "red"},
        "music": "audio/score.wav (synthesised by make_score.py: a soft electric piano, a sine bass, a pad, a soft "
                 "kick and rim, the control room's air, fader, knob and button sounds; nothing sampled)",
        "air": "Tue 19 Jan 2027 18:30 IST (Tue 19 Jan, 8:00 am ET)",
        "photos": [],
        "thumb_t": thumb_t, "thumb_cut": thumb_cut,
    }
    (HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
    print("meta.json:", TITLE, len(TITLE), "chars; description", len(DESC.encode()), "bytes; thumb", thumb_t, thumb_cut)


if __name__ == "__main__":
    main()
