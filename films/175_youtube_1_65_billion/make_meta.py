"""Writes meta.json for 175 from facts.py and checks the limits (title <= 60 characters, localised titles <= 60,
description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/175_youtube_1_65_billion/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Google Bought YouTube for $1.65B. Now It Makes $60B a Year"
P = F.bn(F.PRICE_B)                                   # $1.65B
DAYS = round(float(F.DAYS))                           # 10
RATIO = f"{float(F.RATIO):.1f}"                       # 36.4

DESC = f"""How much did Google pay for YouTube? $1.65 billion in stock, announced on {F.PR_PUB}, when YouTube was less than two years old, had more than {F.VIEWS_M} million video views a day and had never made a profit. In {F.Y_REV}, YouTube's revenue from ads and subscriptions passed ${F.REV_B} billion: at that pace it brings in $1.65 billion about every {DAYS} days, more than {F.LOTS} times the price in one year (nominal dollars, not adjusted for inflation).

The lesson: Google wasn't paying for that year's profit; it was paying for a habit. When you judge a business, count the habit, not just this year's profit. (YouTube's own profit is not disclosed: the ${F.REV_B} billion is revenue.)

The numbers (on screen, 1 ticket = $1 billion):
- Google press release ({F.PR_PUB}): $1.65 billion in a stock-for-stock transaction; YouTube founded in February {F.Y_FOUNDED}; more than {F.VIEWS_M} million video views every day.
- Betanews ({F.BN_PUB}): the largest acquisition in Google's {F.GOOGLE_AGE}-year history.
- Fortune ({F.FO_PUB}): "the never-profitable video site". CBC News ({F.CBC_PUB}): the doubters feared "countless lawsuits"; Mark Cuban wrote "Would Google be crazy to buy YouTube. No doubt about it."; CBC asked "Is $1.65-billion too much for the company?"
- Alphabet's Q4 {F.Y_REV} results ({F.AB_PUB}): "YouTube revenue across ads and subscriptions exceeded $60 billion for the full year {F.Y_REV}."
- The arithmetic: $60B / $1.65B = {RATIO}; 365 x $1.65B / $60B = {float(F.DAYS):.2f} days; $60B / 365 = ${int(F.PER_DAY_M)}M a day.

Sources:
- Google press release (SEC Form 8-K, Exhibit 99.1), {F.PR_PUB}: {F.PR_URL}
- Betanews, "Google Buys YouTube for $1.65 Billion", {F.BN_PUB}: {F.BN_URL}
- Fortune, "Cost of failure for Google Video: $1.65 billion", {F.FO_PUB}: {F.FO_URL}
- CBC News, "Google and YouTube", {F.CBC_PUB}: {F.CBC_URL}
- Alphabet Q4 and fiscal year {F.Y_REV} results (SEC Form 8-K, Exhibit 99.1), {F.AB_PUB}: {F.AB_URL}
- Sundar Pichai, Q4 earnings call remarks, {F.SP_PUB}: {F.SP_URL}

Not affiliated with or endorsed by Google, YouTube, Alphabet or anyone quoted. No logos and no photos: everything on screen is drawn for this video, and the quotes are typed word for word from the sources.

For education only. Not financial advice.

#YouTube #Google #CaseStudy #TechHistory #Business"""

LOC = {
    "es": ("Google compr\u00f3 YouTube por $1,65 mil M. Hoy ingresa $60 mil M",
           "Google pag\u00f3 $1,65 mil millones en acciones por YouTube en octubre de 2006, cuando ten\u00eda menos de "
           "dos a\u00f1os, m\u00e1s de 100 millones de visualizaciones al d\u00eda y ninguna ganancia. En 2025, los "
           "ingresos de YouTube por anuncios y suscripciones superaron los $60 mil millones: a ese ritmo ingresa "
           "$1,65 mil millones cada 10 d\u00edas, m\u00e1s de 36 veces el precio en un a\u00f1o. Lecci\u00f3n: Google "
           "compr\u00f3 un h\u00e1bito, no las ganancias de un a\u00f1o. No es asesoramiento financiero."),
    "pt": ("Google pagou $1,65 bi pelo YouTube; hoje fatura $60 bi/ano",
           "O Google pagou $1,65 bilh\u00e3o em a\u00e7\u00f5es pelo YouTube em outubro de 2006, quando o site tinha "
           "menos de dois anos, mais de 100 milh\u00f5es de visualiza\u00e7\u00f5es por dia e nenhum lucro. Em 2025, a "
           "receita do YouTube com an\u00fancios e assinaturas passou de $60 bilh\u00f5es: nesse ritmo, entram $1,65 "
           "bilh\u00e3o a cada 10 dias, mais de 36 vezes o pre\u00e7o em um ano. Li\u00e7\u00e3o: o Google comprou um "
           "h\u00e1bito, n\u00e3o o lucro de um ano. N\u00e3o \u00e9 aconselhamento financeiro."),
    "hi": ("Google \u0928\u0947 YouTube $1.65B \u092e\u0947\u0902 \u0916\u0930\u0940\u0926\u093e, \u0905\u092c "
           "\u0938\u093e\u0932\u093e\u0928\u093e $60B \u0915\u0940 \u0915\u092e\u093e\u0908",
           "Google \u0928\u0947 \u0905\u0915\u094d\u091f\u0942\u092c\u0930 2006 \u092e\u0947\u0902 YouTube \u0915\u094b "
           "$1.65 \u092c\u093f\u0932\u093f\u092f\u0928 \u0915\u0947 \u0936\u0947\u092f\u0930\u094b\u0902 \u092e\u0947"
           "\u0902 \u0916\u0930\u0940\u0926\u093e, \u091c\u092c \u0935\u0939 \u0926\u094b \u0938\u093e\u0932 \u0915"
           "\u093e \u092d\u0940 \u0928\u0939\u0940\u0902 \u0925\u093e, \u0930\u094b\u091c\u093c 100 \u092e\u093f\u0932"
           "\u093f\u092f\u0928 \u0938\u0947 \u091c\u093c\u094d\u092f\u093e\u0926\u093e \u0935\u094d\u092f\u0942\u091c"
           "\u093c \u0925\u0947 \u0914\u0930 \u0915\u094b\u0908 \u092e\u0941\u0928\u093e\u092b\u093c\u093e \u0928\u0939"
           "\u0940\u0902\u0964 2025 \u092e\u0947\u0902 \u0935\u093f\u091c\u094d\u091e\u093e\u092a\u0928\u094b\u0902 "
           "\u0914\u0930 \u0938\u092c\u094d\u0938\u0915\u094d\u0930\u093f\u092a\u094d\u0936\u0928 \u0938\u0947 "
           "YouTube \u0915\u0940 \u0915\u092e\u093e\u0908 $60 \u092c\u093f\u0932\u093f\u092f\u0928 \u0938\u0947 "
           "\u091c\u093c\u094d\u092f\u093e\u0926\u093e \u0930\u0939\u0940: \u092f\u093e\u0928\u0940 \u0939\u0930 10 "
           "\u0926\u093f\u0928 \u092e\u0947\u0902 $1.65 \u092c\u093f\u0932\u093f\u092f\u0928, \u090f\u0915 \u0938\u093e"
           "\u0932 \u092e\u0947\u0902 \u0915\u0940\u092e\u0924 \u0915\u093e 36 \u0917\u0941\u0928\u093e \u0938\u0947 "
           "\u091c\u093c\u094d\u092f\u093e\u0926\u093e\u0964 \u0938\u092c\u0915: Google \u0928\u0947 \u090f\u0915 "
           "\u0906\u0926\u0924 \u0916\u0930\u0940\u0926\u0940, \u090f\u0915 \u0938\u093e\u0932 \u0915\u093e "
           "\u092e\u0941\u0928\u093e\u092b\u093c\u093e \u0928\u0939\u0940\u0902\u0964 \u092f\u0939 \u0935\u093f\u0924"
           "\u094d\u0924\u0940\u092f \u0938\u0932\u093e\u0939 \u0928\u0939\u0940\u0902 \u0939\u0948\u0964"),
    "id": ("Google Beli YouTube $1,65 Miliar, Kini $60 Miliar Setahun",
           "Google membayar $1,65 miliar dalam bentuk saham untuk YouTube pada Oktober 2006, saat YouTube belum "
           "berumur dua tahun, punya lebih dari 100 juta tayangan video per hari dan belum pernah untung. Pada 2025, "
           "pendapatan YouTube dari iklan dan langganan melampaui $60 miliar: dengan laju itu, $1,65 miliar masuk "
           "setiap 10 hari, lebih dari 36 kali harganya dalam setahun. Pelajaran: Google membeli kebiasaan, bukan laba "
           "setahun. Bukan nasihat keuangan."),
    "de": ("Google kaufte YouTube f\u00fcr $1,65 Mrd. Heute: $60 Mrd. im Jahr",
           "Google zahlte im Oktober 2006 $1,65 Milliarden in Aktien f\u00fcr YouTube, als die Seite noch keine zwei "
           "Jahre alt war, mehr als 100 Millionen Videoaufrufe am Tag hatte und nie Gewinn gemacht hatte. 2025 lag "
           "YouTubes Umsatz aus Werbung und Abos \u00fcber $60 Milliarden: In diesem Tempo kommen $1,65 Milliarden "
           "etwa alle 10 Tage herein, mehr als das 36-Fache des Preises in einem Jahr. Lektion: Google kaufte eine "
           "Gewohnheit, nicht den Gewinn eines Jahres. Keine Finanzberatung."),
    "fr": ("Google a pay\u00e9 YouTube 1,65 Md$ ; il rapporte 60 Md$ par an",
           "Google a pay\u00e9 YouTube 1,65 milliard de dollars en actions en octobre 2006, quand le site avait moins "
           "de deux ans, plus de 100 millions de vues par jour et aucun b\u00e9n\u00e9fice. En 2025, le chiffre "
           "d'affaires de YouTube (publicit\u00e9 et abonnements) a d\u00e9pass\u00e9 60 milliards de dollars : \u00e0 ce "
           "rythme, il encaisse 1,65 milliard environ tous les 10 jours, plus de 36 fois le prix en un an. Le\u00e7on : "
           "Google a achet\u00e9 une habitude, pas le b\u00e9n\u00e9fice d'une ann\u00e9e. Ce n'est pas un conseil "
           "financier."),
}

TAGS = ["google youtube acquisition", "google bought youtube", "how much did google pay for youtube",
        "youtube acquisition 2006", "youtube revenue 2025", "youtube revenue", "google youtube deal",
        "best acquisitions ever", "alphabet earnings", "youtube business", "business case study", "case study",
        "tech history", "mark cuban youtube", "money lessons"]


def main():
    thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 1.6
    thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    assert len(TITLE) <= 60, len(TITLE)
    assert "#shorts" not in (TITLE + DESC).lower()
    assert len(DESC.encode()) < 5000, len(DESC.encode())
    assert "not financial advice" in DESC.lower()
    assert "ad revenue" not in DESC.lower() and "profit of" not in DESC.lower()
    tags_line = DESC.strip().splitlines()[-1]
    assert 3 <= len(re.findall(r"#\w+", tags_line)) <= 5 and tags_line.startswith("#")
    assert sum(len(t) + 1 for t in TAGS) < 500
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        dec = "1.65" if k == "hi" else "1,65"
        assert dec in t and "60" in t and "$" in t and "YouTube" in t and "Google" in t, (k, t)
        for num in (dec, "60", "100", "36", "10", "2006", "2025"):
            assert num in s, (k, num)
        assert "Google" in s and "YouTube" in s, k
    meta = dict(id="175_youtube_1_65_billion", format="short", pillar="case_study", speed=1.0,
                currency="usd", title=TITLE, description=DESC, tags=TAGS,
                localizations={k: dict(title=t, summary=s) for k, (t, s) in LOC.items()},
                sources=[f"{F.PR_NAME} ({F.PR_PUB}): {F.PR_URL}",
                         f"{F.BN_NAME} ({F.BN_PUB}): {F.BN_URL}",
                         f"{F.FO_NAME} ({F.FO_PUB}): {F.FO_URL}",
                         f"{F.CBC_NAME} ({F.CBC_PUB}): {F.CBC_URL}",
                         f"{F.AB_NAME} ({F.AB_PUB}): {F.AB_URL}",
                         f"{F.SP_NAME} ({F.SP_PUB}): {F.SP_URL}"],
                thumbnail=dict(big=P, line=f"Now ${F.REV_B}B a year", color="red"),
                music="audio/score.wav (synthesised by make_score.py: a soft electric piano, a plucked bass, a pad, "
                      "a vibraphone-like bell, brushes, the booth's room tone, ticket and letter sounds; nothing "
                      "sampled)",
                air="Tue 19 Jan 2027 06:30 IST (Mon 18 Jan, 8:00 pm ET)",
                photos=[],
                thumb_t=thumb_t, thumb_cut=thumb_cut)
    (HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
    print("meta.json:", TITLE, len(TITLE), "chars; description", len(DESC.encode()), "bytes; thumb", thumb_t, thumb_cut)
    for k, (t, s) in LOC.items():
        print(f"  {k} {len(t):2d} {t}")


if __name__ == "__main__":
    main()
