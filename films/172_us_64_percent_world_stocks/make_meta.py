"""Writes meta.json for 172 from facts.py and checks the limits (title <= 60 characters, localised titles <= 60,
description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/172_us_64_percent_world_stocks/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "How Much of the World Stock Market Is American? 64.66%"
P = F.pct
top10 = ", ".join(f"{n.title().replace('Nvidia', 'NVIDIA').replace('.Com', '.com')} {P(w)}" for n, _, w in F.TOP10)

DESC = f"""How much of the world stock market is American? {P(F.W_US)} of MSCI's All Country World Index (MSCI ACWI) was US stocks on November 30, 2026, while the US is home to about {float(F.PEOPLE_PCT):g}% of the world's people. Japan came next at {P(F.W_JP)}, then the UK, Taiwan and Canada at about 3% each; India was about {float(F.IN_SPOKEN):g}%.

Why: the index weights each company by its market value, and America has the giants. {F.N_US_TOP10} of the index's 10 biggest holdings are American, and Apple alone ({P(F.W_APPLE)}) outweighed all of Japan ({P(F.W_JP)}). The mix shifts over the decades: at the start of 1989 Japan was {F.W89_JP // 100}% of the world index and the US {F.W89_US // 100}%. The lesson: when headlines say "the market", they mostly mean American companies.

The numbers (on screen, 1 flap = 0.01% of the index, 10,000 flaps = 100%):
- MSCI ACWI country weights, Nov 30, 2026: United States {P(F.W_US)}, Japan {P(F.W_JP)}, United Kingdom {P(F.W_UK)}, Taiwan {P(F.W_TW)}, Canada {P(F.W_CA)}, other {P(F.W_OTHER)}; {F.N_STOCKS:,} stocks in {F.N_COUNTRIES} countries; total free-float market value about ${float(F.ACWI_CAP_T):g} trillion.
- India, about {P(F.W_IN)}: computed from the same-date MSCI factsheets (India is {float(F.IN_OF_EM):g}% of the MSCI Emerging Markets Index, which is {float(round(F.EM_SHARE * 100, 2)):g}% of ACWI by market value).
- Top 10 holdings, Nov 30, 2026: {top10} (Alphabet's two share classes are listed separately).
- US population {F.US_POP:,} on July 1, 2026, of a world population of about {float(F.WORLD_POP_B):g} billion = {float(F.PEOPLE_PCT):g}%.
- Start of 1989: Japan {F.W89_JP // 100}%, US {F.W89_US // 100}% of the DMS world index (Dimson, Marsh & Staunton), a different index from MSCI ACWI.

Sources:
- MSCI, "MSCI ACWI Index (USD)" factsheet, data as of {F.MSCI_ASOF} (published Dec 2026): {F.MSCI_URL}
- MSCI, "MSCI Emerging Markets Index (USD)" factsheet, {F.MSCI_ASOF}: {F.EM_URL}
- U.S. Census Bureau, "World Population Day: July 11, 2026", {F.CENSUS_PUB}: {F.CENSUS_URL}
- Dimson, Marsh & Staunton, "UBS Global Investment Returns Yearbook 2024: Summary Edition", {F.DMS_PUB}: {F.DMS_URL}

Index weights change every day. Not affiliated with or endorsed by MSCI or any company named. No logos are shown; company names are listed as in the index factsheet. Everything on screen is drawn for this video (no photos).

For education only. Not financial advice; no stock or country tips.

#StockMarket #MSCI #GlobalInvesting #Investing #PersonalFinance"""

LOC = {
    "es": ("¿Cuánto de la bolsa mundial es de EE. UU.? 64,66%",
           "El 64,66% del índice MSCI ACWI (todas las bolsas del mundo) eran acciones de EE. UU. el 30 de noviembre "
           "de 2026, aunque EE. UU. tiene solo un 4,2% de la población mundial. Japón: 5,03%; India: cerca del 1,6%. "
           "El índice pondera por valor de mercado y Apple sola (5,32%) pesaba más que todo Japón. En 1989 Japón era "
           "el 40%. No es asesoramiento financiero."),
    "pt": ("Quanto da bolsa mundial é dos EUA? 64,66%",
           "64,66% do índice MSCI ACWI (as bolsas do mundo todo) eram ações dos EUA em 30 de novembro de 2026, embora "
           "os EUA tenham só 4,2% da população mundial. Japão: 5,03%; Índia: cerca de 1,6%. O índice pondera pelo "
           "valor de mercado, e só a Apple (5,32%) pesava mais que o Japão inteiro. Em 1989, o Japão era 40%. Não é "
           "aconselhamento financeiro."),
    "hi": ("दुनिया के शेयर बाज़ार में अमेरिका का हिस्सा? 64.66%",
           "30 नवंबर 2026 को MSCI ACWI (दुनिया भर के शेयरों का इंडेक्स) में 64.66% हिस्सा अमेरिकी शेयरों का था, जबकि "
           "दुनिया की आबादी में अमेरिका का हिस्सा सिर्फ़ 4.2% है। जापान 5.03%, भारत लगभग 1.6%। इंडेक्स कंपनियों को "
           "बाज़ार मूल्य से तौलता है, और अकेले Apple (5.32%) पूरे जापान से भारी था। 1989 में जापान 40% था। यह वित्तीय "
           "सलाह नहीं है।"),
    "id": ("Berapa Porsi AS di Pasar Saham Dunia? 64,66%",
           "Pada 30 November 2026, 64,66% indeks MSCI ACWI (saham seluruh dunia) adalah saham AS, padahal AS hanya "
           "4,2% penduduk dunia. Jepang 5,03%; India sekitar 1,6%. Indeks ini menimbang perusahaan menurut nilai "
           "pasarnya, dan Apple saja (5,32%) lebih besar dari seluruh Jepang. Pada 1989 Jepang 40%. Bukan nasihat "
           "keuangan."),
    "de": ("Wie viel vom Weltaktienmarkt ist amerikanisch? 64,66 %",
           "Am 30. November 2026 waren 64,66 % des MSCI ACWI (Aktien aus aller Welt) US-Aktien, obwohl die USA nur "
           "4,2 % der Weltbevölkerung stellen. Japan: 5,03 %; Indien: etwa 1,6 %. Der Index gewichtet nach "
           "Marktwert, und Apple allein (5,32 %) wog mehr als ganz Japan. 1989 lag Japan bei 40 %. Keine "
           "Finanzberatung."),
    "fr": ("Quelle part de la Bourse mondiale est américaine ? 64,66 %",
           "Le 30 novembre 2026, 64,66 % de l'indice MSCI ACWI (les actions du monde entier) étaient des actions "
           "américaines, alors que les États-Unis ne comptent que 4,2 % de la population mondiale. Japon : 5,03 % ; "
           "Inde : environ 1,6 %. L'indice pondère selon la valeur de marché, et Apple seule (5,32 %) pesait plus que "
           "tout le Japon. En 1989, le Japon pesait 40 %. Ce n'est pas un conseil financier."),
}

TAGS = ["how much of the world stock market is american", "us share of world stock market", "msci acwi",
        "msci acwi country weights", "msci all country world index", "us stocks share of global market",
        "global stock market by country", "japan stock market 1989", "apple bigger than japan",
        "india share of world stock market", "global index fund", "world stock market", "stock market explained",
        "investing basics", "64.66%"]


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
        assert any(x in t for x in ("64,66", "64.66")), k
        assert any(x in s for x in ("64,66", "64.66")) and any(x in s for x in ("4,2", "4.2")) and "40" in s, k
    meta = dict(id="172_us_64_percent_world_stocks", format="short", pillar="markets", speed=1.0,
                currency="usd", title=TITLE, description=DESC, tags=TAGS,
                localizations={k: dict(title=t, summary=s) for k, (t, s) in LOC.items()},
                sources=[f"{F.MSCI_NAME}, data as of {F.MSCI_ASOF} ({F.MSCI_PUB}): {F.MSCI_URL}",
                         f"{F.EM_NAME}, {F.MSCI_ASOF}: {F.EM_URL}",
                         f"{F.CENSUS_NAME} ({F.CENSUS_PUB}): {F.CENSUS_URL}",
                         f"{F.DMS_NAME} ({F.DMS_PUB}): {F.DMS_URL}"],
                thumbnail=dict(big=F.HOOK_NUM, line="How much of the world stock market is American?", color="gold"),
                music="audio/score.wav (synthesised by make_score.py: the hall's air handling, a far jet, a soft pad, "
                      "a bell-like electric piano, split-flap clicks and clatter, a two-tone hall chime, sub hits; "
                      "nothing sampled)",
                air="Mon 18 Jan 2027 06:30 IST (Sun 17 Jan 2027, 8:00 pm ET)",
                photos=[],
                thumb_t=thumb_t, thumb_cut=thumb_cut)
    (HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
    print("meta.json:", TITLE, len(TITLE), "chars; description", len(DESC.encode()), "bytes; thumb", thumb_t, thumb_cut)
    for k, (t, s) in LOC.items():
        print(f"  {k} {len(t):2d} {t}")


if __name__ == "__main__":
    main()
