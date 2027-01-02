"""Writes meta.json and credits.md for 196 from facts.py and checks the limits (title <= 60 characters, localised
titles <= 60, description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice', 'past
returns don't predict future returns', which average the 10% is, the data dated 1928-2025, no advice words).

    python3 films/196_average_stock_return_10_percent/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Average Stock Market Return: 10%, but Rarely in One Year"
L020_TITLE = "Why 93% of Fund Managers Lose to a Simple Index Fund"
M = "-"
GEO2, AR2 = f"{F.GEO:.2f}%", f"{F.ARITH:.2f}%"
B = F.BAND_TXT

DESC = f"""What is the average stock market return? From 1928 to 2025 the S&P 500, with dividends reinvested, compounded at about 10% a year ({GEO2}, before inflation), in the historical returns data kept by Aswath Damodaran at NYU Stern. But single years almost never land near that average: only 4 of those 98 years ended between 8% and 12% (1968, 1993, 2004 and 2016). 26 years lost money, and 36 gained more than 20%.

The lesson: an average return describes decades, not next year. Know the range behind it: from {M}43.8% (1931) to +52.6% (1954). Past returns don't predict future returns.

The numbers (S&P 500 total return with dividends, calendar years 1928-2025, nominal):
- Compounded (geometric) average: {GEO2} a year. $100 at the start of 1928 grew to about ${F.FILE_VALUE_100_2025:,.0f} by the end of 2025.
- Simple (arithmetic) average of the 98 yearly returns: {AR2}. It is higher because ups and downs pull the compounded rate down.
- Between 8.00% and 12.00%: 4 years. 1968 {B[1968]}, 1993 {B[1993]}, 2004 {B[2004]}, 2016 {B[2016]}. The nearest miss: 1959, +12.06%.
- Below 0%: 26 years. Above 20%: 36 years. The other 32 years were between 0% and 8% (14) or 12% and 20% (18).
- Wild years: 1928 +43.8%, 1931 {M}43.8%. Best year 1954 +52.6%, worst 1931.
- Counts computed by us from the file's 98 yearly returns (1928-2025). Before 1957 the series uses the S&P 500's forerunner, S&P's 90-stock composite index (the S&P 500 launched on March 4, 1957). Damodaran usually adds the latest year in January; the file used here ends in 2025.
- On screen, each bottle is one year, on the shelf of its return (4-point bands).

Sources:
- {F.SRC['DAMO'][0]}: {F.SRC['DAMO'][1]} (downloaded Jan 2, 2027)
- {F.SRC['DAMO_PAGE'][0]}: {F.SRC['DAMO_PAGE'][1]}
- {F.SRC['SPDJI'][0]}: {F.SRC['SPDJI'][1]}

Everything on screen (the cellar, the rack, the bottles, the signs and tags) is drawn for this video. No photographs.

For education only. Not financial advice.

#StockMarket #Investing #SP500 #PersonalFinance #MoneyTips"""

TAGS = ["average stock market return", "average stock market return per year", "s&p 500 average return",
        "s&p 500 annual returns", "stock market returns by year", "historical stock market returns",
        "average return of the stock market", "10 percent return", "compound annual return", "damodaran",
        "s&p 500 history", "stock market", "investing basics", "personal finance", "money tips"]

LOC = {
    "es": ("Rentabilidad media de la bolsa: 10%, pero rara vez en un a\u00f1o",
           "De 1928 a 2025, el S&P 500 con dividendos creci\u00f3 a un 10% anual compuesto (10,02%, antes de inflaci\u00f3n), "
           "seg\u00fan los datos de Aswath Damodaran en NYU Stern. Pero solo 4 de esos 98 a\u00f1os terminaron entre el 8% y el "
           "12%: 1968, 1993, 2004 y 2016. 26 a\u00f1os perdieron dinero y 36 ganaron m\u00e1s del 20%. Lecci\u00f3n: un promedio "
           "describe d\u00e9cadas, no el pr\u00f3ximo a\u00f1o; conoce el rango (de -43,8% en 1931 a +52,6% en 1954). Los "
           "rendimientos pasados no predicen los futuros. No es asesoramiento financiero."),
    "pt": ("Retorno m\u00e9dio da bolsa: 10%, mas raramente em um ano s\u00f3",
           "De 1928 a 2025, o S&P 500 com dividendos rendeu 10% ao ano composto (10,02%, antes da infla\u00e7\u00e3o), segundo os "
           "dados de Aswath Damodaran na NYU Stern. Mas s\u00f3 4 desses 98 anos terminaram entre 8% e 12%: 1968, 1993, 2004 "
           "e 2016. 26 anos perderam dinheiro e 36 ganharam mais de 20%. Li\u00e7\u00e3o: uma m\u00e9dia descreve d\u00e9cadas, n\u00e3o o "
           "pr\u00f3ximo ano; conhe\u00e7a a faixa (de -43,8% em 1931 a +52,6% em 1954). Retornos passados n\u00e3o preveem os "
           "futuros. N\u00e3o \u00e9 recomenda\u00e7\u00e3o financeira."),
    "hi": ("\u0936\u0947\u092f\u0930 \u092c\u093e\u091c\u093c\u093e\u0930 \u0915\u093e \u0914\u0938\u0924 \u0930\u093f\u091f\u0930\u094d\u0928: 10%, \u092a\u0930 \u090f\u0915 \u0938\u093e\u0932 \u092e\u0947\u0902 \u0915\u092d\u0940-\u0915\u092d\u093e\u0930",
           "1928 \u0938\u0947 2025 \u0924\u0915 S&P 500 \u0928\u0947 \u0921\u093f\u0935\u093f\u0921\u0947\u0902\u0921 \u0938\u092e\u0947\u0924 \u0938\u093e\u0932\u093e\u0928\u093e \u0932\u0917\u092d\u0917 10% "
           "\u091a\u0915\u094d\u0930\u0935\u0943\u0926\u094d\u0927\u093f \u0930\u093f\u091f\u0930\u094d\u0928 \u0926\u093f\u092f\u093e (10.02%, \u092e\u0939\u0902\u0917\u093e\u0908 \u0938\u0947 \u092a\u0939\u0932\u0947), "
           "NYU Stern \u092e\u0947\u0902 Aswath Damodaran \u0915\u0947 \u0906\u0902\u0915\u0921\u093c\u094b\u0902 \u0915\u0947 \u0905\u0928\u0941\u0938\u093e\u0930\u0964 \u092a\u0930 98 \u092e\u0947\u0902 \u0938\u0947 "
           "\u0938\u093f\u0930\u094d\u092b\u093c 4 \u0938\u093e\u0932 8% \u0938\u0947 12% \u0915\u0947 \u092c\u0940\u091a \u0930\u0939\u0947: 1968, 1993, 2004 \u0914\u0930 2016\u0964 "
           "26 \u0938\u093e\u0932 \u0928\u0941\u0915\u0938\u093e\u0928 \u092e\u0947\u0902 \u0930\u0939\u0947 \u0914\u0930 36 \u0938\u093e\u0932 20% \u0938\u0947 \u091c\u093c\u094d\u092f\u093e\u0926\u093e \u092c\u0922\u093c\u0947\u0964 "
           "\u0938\u092c\u0915: \u0914\u0938\u0924 \u0926\u0936\u0915\u094b\u0902 \u0915\u094b \u092c\u0924\u093e\u0924\u093e \u0939\u0948, \u0905\u0917\u0932\u0947 \u0938\u093e\u0932 \u0915\u094b \u0928\u0939\u0940\u0902; "
           "\u0926\u093e\u092f\u0930\u093e \u091c\u093e\u0928\u093f\u090f (1931 \u092e\u0947\u0902 -43.8% \u0938\u0947 1954 \u092e\u0947\u0902 +52.6%)\u0964 \u092a\u093f\u091b\u0932\u093e "
           "\u0930\u093f\u091f\u0930\u094d\u0928 \u092d\u0935\u093f\u0937\u094d\u092f \u0915\u093e \u0938\u0902\u0915\u0947\u0924 \u0928\u0939\u0940\u0902 \u0939\u0948\u0964 \u092f\u0939 \u0935\u093f\u0924\u094d\u0924\u0940\u092f "
           "\u0938\u0932\u093e\u0939 \u0928\u0939\u0940\u0902 \u0939\u0948\u0964"),
    "id": ("Rata-rata return pasar saham: 10%, tapi jarang dalam setahun",
           "Dari 1928 sampai 2025, S&P 500 dengan dividen tumbuh sekitar 10% per tahun secara majemuk (10,02%, sebelum "
           "inflasi), menurut data Aswath Damodaran di NYU Stern. Tapi hanya 4 dari 98 tahun itu berakhir antara 8% dan "
           "12%: 1968, 1993, 2004 dan 2016. 26 tahun merugi dan 36 tahun naik lebih dari 20%. Pelajaran: rata-rata "
           "menggambarkan puluhan tahun, bukan tahun depan; kenali rentangnya (dari -43,8% pada 1931 hingga +52,6% pada "
           "1954). Return masa lalu tidak memprediksi masa depan. Bukan nasihat keuangan."),
    "de": ("Mittlere Aktienmarktrendite: 10 %, aber selten in einem Jahr",
           "Von 1928 bis 2025 wuchs der S&P 500 mit Dividenden um rund 10 % pro Jahr (10,02 %, vor Inflation), laut den "
           "Daten von Aswath Damodaran an der NYU Stern. Doch nur 4 dieser 98 Jahre endeten zwischen 8 % und 12 %: 1968, "
           "1993, 2004 und 2016. 26 Jahre brachten Verluste, 36 mehr als 20 %. Lektion: Ein Durchschnitt beschreibt "
           "Jahrzehnte, nicht das n\u00e4chste Jahr; kenne die Spanne (von -43,8 % 1931 bis +52,6 % 1954). Vergangene "
           "Renditen sagen k\u00fcnftige nicht voraus. Keine Finanzberatung."),
    "fr": ("Rendement moyen de la Bourse : 10 %, mais rarement en un an",
           "De 1928 \u00e0 2025, le S&P 500 dividendes compris a progress\u00e9 d'environ 10 % par an en compos\u00e9 (10,02 %, avant "
           "inflation), selon les donn\u00e9es d'Aswath Damodaran \u00e0 NYU Stern. Mais seules 4 de ces 98 ann\u00e9es ont fini "
           "entre 8 % et 12 % : 1968, 1993, 2004 et 2016. 26 ann\u00e9es ont perdu de l'argent et 36 ont gagn\u00e9 plus de 20 %. "
           "Le\u00e7on : une moyenne d\u00e9crit des d\u00e9cennies, pas l'ann\u00e9e prochaine ; connaissez la fourchette (de -43,8 % "
           "en 1931 \u00e0 +52,6 % en 1954). Les rendements pass\u00e9s ne pr\u00e9disent pas les futurs. Ce n'est pas un conseil "
           "financier."),
}

CREDITS = f"""# Credits: 196_average_stock_return_10_percent ("{TITLE}")

## Images

- No photographs are used. Everything is drawn for this video (no licence needed): the chalk cellar wall, the oak
  rack and its brass plates, the 98 bottles (no labels, no brands: each capsule carries only its year), the branded
  oak signs, barrel head and wine-crate ends, the cream cellar tags, the candles.
- No logo or brand mark is drawn. NYU Stern, Aswath Damodaran and S&P are named only as sources, in type.
- Drawn true to the data: one bottle per calendar year 1928-2025 (98), each on the shelf of its S&P 500 total return
  (25 shelves of 4 percentage points, aligned so 8% to 12% is one shelf; facts.py asserts every year is in exactly one
  shelf and none sits on a shelf edge). Red wax = below 0% (26 years), gold foil = above 20% (36), tin = in between.

## Figures and sources

- {F.SRC['DAMO'][0]}: {F.SRC['DAMO'][1]}. Downloaded 2 Jan 2027 (HTTP Last-Modified 24 Aug 2026); sheet
  'Returns by year', column 'S&P 500 (includes dividends)', 1928-2025. Every count and average was recomputed from the
  98 yearly returns (facts.py, with asserts): compounded {GEO2}, simple {AR2}, 4 years in 8.00%-12.00% (1968, 1993,
  2004, 2016), 26 below 0%, 36 above 20%, best 1954 +52.56%, worst 1931 -43.84%. The January 2027 update (data to
  2026) was not online yet.
- Damodaran's notes in the same file: the S&P 500 "was created in 1957", earlier years are back-filled with "other
  indices of large market cap companies". {F.SRC['SPDJI'][0]}: {F.SRC['SPDJI'][1]} (page blocked to this machine;
  read through web search results, 2 Jan 2027).
- Leads: all confirmed from the file (10.02%, 11.85%, 1928 +43.81%, 1931 -43.84%, 1968 +10.81%, 1993 +9.97%, 2004
  +10.74%, 2016 +11.77%, 2025 +17.72%, 4 / 26 / 36). Not shown: 2025's return (the data page dated Jan 5, 2026 had
  17.78%, the Aug 2026 file 17.72%).

## Fonts

See fonts/LICENSES.txt: Rokkitt (OFL), Barlow Condensed (OFL), Courier Prime (OFL), Bebas Neue (captions, OFL).

## Music and sound

Synthesised by make_score.py (a slow candlelit waltz in D minor: a bowed pad, pizzicato bass, a soft felt piano;
F major for the lesson), plus a branding-iron press and sizzle for every branded word, a glass tick for every bottle
laid in the rack, a glassy shimmer when capsules catch the light, paper flicks for the tags, a knock and chain rattle
for the signs and the cellar's low room tone; whooshes by the skill's build_sfx.py. Nothing sampled, nothing licensed.

## Voice

Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and medium.en (beam 5).
"""


def main():
    thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
    thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    assert len(TITLE) <= 60, len(TITLE)
    assert TITLE.startswith("Average Stock Market Return") and "10%" in TITLE and TITLE != L020_TITLE
    low = (TITLE + DESC).lower()
    assert "#shorts" not in low
    assert "For education only. Not financial advice." in DESC and "Past returns don't predict future returns." in DESC
    for bad in ("expect 10", "you can expect", "stay invested", "buy index", "index fund", "guaranteed", "will return",
                "should return", "today", "so far"):
        assert bad not in low, bad
    assert "compounded" in low and "with dividends" in low and "before inflation" in low and "1928 to 2025" in low
    assert len(DESC.encode()) < 5000, len(DESC.encode())
    tags_line = DESC.strip().splitlines()[-1]
    assert 3 <= len(re.findall(r"#\w+", tags_line)) <= 5 and tags_line.startswith("#"), tags_line
    assert (GEO2, AR2) == ("10.02%", "11.85%")
    assert F.N_BAND == 4 and F.N_LOSS == 26 and F.N_BIG == 36
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        assert "10" in t, (k, t)
        for num in ("1928", "2025", "10,02" if k not in ("hi",) else "10.02", "98", "1968", "1993", "2004", "2016", "26",
                    "36", "20", "43,8" if k != "hi" else "43.8", "52,6" if k != "hi" else "52.6"):
            assert num in s, (k, num)
        assert "S&P 500" in s and "Damodaran" in s, k
    meta = {
        "id": "196_average_stock_return_10_percent", "format": "short", "pillar": "markets", "speed": 1.0,
        "currency": "usd", "tail": 1.2, "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": [f"{F.SRC['DAMO'][0]}: {F.SRC['DAMO'][1]}",
                    f"{F.SRC['DAMO_PAGE'][0]}: {F.SRC['DAMO_PAGE'][1]}",
                    f"{F.SRC['SPDJI'][0]}: {F.SRC['SPDJI'][1]}"],
        "thumbnail": {"big": "10%", "line": "Average stock market return", "color": "gold"},
        "music": "audio/score.wav (synthesised by make_score.py: a D-minor candlelit waltz, bowed pad, pizzicato bass, "
                 "felt piano; F major for the lesson; nothing sampled)",
        "air": "Mon 25 Jan 2027 06:30 IST (Sun 24 Jan, 8:00 pm ET)",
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
