"""Writes meta.json and credits.md for 191 from facts.py and checks the limits (title <= 60 characters, localised
titles <= 60 with the same numbers and currency, description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts,
'not financial advice', Rs 22 crore always 'reported', Rs 4,700 crore always gross sales and never a return, a
multiple or profit, INR only, no politician named, no overlap with L013_dhirubhai's title).

    python3 films/191_campa_cola_comeback/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Campa Cola Comeback: \u20b922 Crore Buy, \u20b94,700 Crore Sales"
L013 = "Dhirubhai Ambani: How Reliance Was Built (India story)"      # pipeline/queue.json, L013_dhirubhai (idea)

DESC = f"""Campa Cola's comeback: in 2022 Reliance reportedly paid about \u20b922 crore for the old Campa brand, and in FY26 (April 2025 to March 2026) Campa's gross sales passed \u20b94,700 crore. Coca-Cola left India in 1977, Indian colas like Campa filled the gap, Coke came back in 1993 and bought Thums Up and its sister brands, and Campa faded until Reliance relaunched it in 2023 at low prices.

The lesson: an old brand still lives in people's memory, and price and distribution can wake it up.

What the numbers are (and are not):
- \u20b922 crore is the REPORTED price of the brand name (PTI, citing sources, Aug 2022). Reliance did not disclose it.
- \u20b94,700+ crore is Campa's gross sales for one year, FY26 (Reliance's own figure). It is not profit, and it is not a return on the \u20b922 crore: one is the price of a name, the other is a year of sales. The new bottling plants behind those sales (greenfield plants in 12 states, says Reliance) cost far more than the name; Reliance gives no figure for that spending.
- "India's 4th largest carbonated soft drinks brand" is Reliance's claim (results presentation, 24 Apr 2026).
- 1977: Coca-Cola left India rather than meet the government's terms under the Foreign Exchange Regulation Act (FERA): 60% of its Indian firm's shares to Indians, plus the formula for its concentrate.
- Campa came from Pure Drinks, Coca-Cola's former bottler in India, in the late 1970s. In 1993 Coca-Cola returned and bought Parle's brands, including Thums Up, Limca and Gold Spot. Campa's Delhi plant shut in 2000-01.
- Relaunch, March 2023: Campa Cola, Lemon and Orange; entry pack 200 ml at \u20b910 (Deccan Herald, 16 Mar 2023).
- On screen, one carrom coin = \u20b9100 crore, drawn to scale: 47 coins for FY26 sales, a 22% wedge of one coin for the reported \u20b922 crore.

Sources:
- PTI in The Tribune, Aug 31, 2022: {F.PTI22_URL}
- {F.RIL_NAME}, {F.RIL_PUB} (slides 31, 33): {F.RIL_URL}
- Business Today, Apr 25, 2026: {F.BT26_URL}
- PTI in The Tribune, Jun 22, 2025: {F.PTI25_URL}
- Open Magazine, Sep 2, 2022: {F.OPEN_URL}
- Business Today, Dec 15, 2017: {F.BT17_URL}
- Business Today, Mar 10, 2023: {F.BT23_URL}
- Deccan Herald, Mar 16, 2023: {F.DH23_URL}
- Atlas Obscura, Feb 15, 2019: {F.ATLAS_URL}

No photographs: the carrom board, coins, slips, marks and the plain glass bottle are drawn for this video. Brand names appear in plain type only; no logo is shown. Music and sound synthesised for this video.

For education only. Not financial advice.

#CampaCola #Reliance #BusinessStory #Branding #India"""

TAGS = ["campa cola", "campa cola comeback", "campa cola reliance", "reliance campa", "campa cola 22 crore",
        "campa 4700 crore", "reliance consumer products", "coca cola india 1977", "thums up", "indian cola",
        "brand revival", "business case study", "mukesh ambani fmcg", "india business", "cola wars india"]

LOC = {
    "es": ("Campa Cola vuelve: costó \u20b922 crore, vende \u20b94,700 crore",
           "En 2022 Reliance pag\u00f3, seg\u00fan PTI, unos \u20b922 crore por la vieja marca Campa Cola; en el a\u00f1o fiscal 2026 "
           "(abril 2025 a marzo 2026) sus ventas brutas superaron los \u20b94,700 crore. No es beneficio ni un retorno: "
           "uno es el precio de un nombre y el otro un a\u00f1o de ventas. Coca-Cola dej\u00f3 India en 1977, volvi\u00f3 en 1993 y "
           "Campa se apag\u00f3 hasta su relanzamiento en 2023 a precios bajos. Lecci\u00f3n: una marca olvidada sigue en la "
           "memoria; precio y distribuci\u00f3n pueden despertarla. No es asesoramiento financiero."),
    "pt": ("Campa Cola volta: custou \u20b922 crore, vende \u20b94.700 crore",
           "Em 2022 a Reliance pagou, segundo a PTI, cerca de \u20b922 crore pela antiga marca Campa Cola; no ano fiscal "
           "2026 (abril de 2025 a mar\u00e7o de 2026) as vendas brutas passaram de \u20b94.700 crore. N\u00e3o \u00e9 lucro nem "
           "retorno: um \u00e9 o pre\u00e7o de um nome, o outro um ano de vendas. A Coca-Cola saiu da \u00cdndia em 1977, voltou em "
           "1993 e a Campa sumiu at\u00e9 o relan\u00e7amento de 2023 com pre\u00e7os baixos. Li\u00e7\u00e3o: uma marca esquecida continua "
           "na mem\u00f3ria; pre\u00e7o e distribui\u00e7\u00e3o podem acord\u00e1-la. N\u00e3o \u00e9 recomenda\u00e7\u00e3o financeira."),
    "hi": ("Campa Cola \u0915\u0940 \u0935\u093e\u092a\u0938\u0940: \u20b922 \u0915\u0930\u094b\u0921\u093c \u0916\u0930\u0940\u0926, \u20b94,700 \u0915\u0930\u094b\u0921\u093c \u092c\u093f\u0915\u094d\u0930\u0940",
           "2022 \u092e\u0947\u0902 Reliance \u0928\u0947 PTI \u0915\u0947 \u0905\u0928\u0941\u0938\u093e\u0930 \u092a\u0941\u0930\u093e\u0928\u0947 \u092c\u094d\u0930\u093e\u0902\u0921 Campa Cola \u0915\u0947 \u0932\u093f\u090f \u0932\u0917\u092d\u0917 \u20b922 \u0915\u0930\u094b\u0921\u093c "
           "\u0926\u093f\u090f; FY26 (\u0905\u092a\u094d\u0930\u0948\u0932 2025 \u0938\u0947 \u092e\u093e\u0930\u094d\u091a 2026) \u092e\u0947\u0902 Campa \u0915\u0940 \u0938\u0915\u0932 \u092c\u093f\u0915\u094d\u0930\u0940 \u20b94,700 \u0915\u0930\u094b\u0921\u093c \u0938\u0947 "
           "\u091c\u093c\u094d\u092f\u093e\u0926\u093e \u0930\u0939\u0940\u0964 \u092f\u0939 \u092e\u0941\u0928\u093e\u092b\u093c\u093e \u092f\u093e \u0930\u093f\u091f\u0930\u094d\u0928 \u0928\u0939\u0940\u0902 \u0939\u0948: \u090f\u0915 \u0928\u093e\u092e \u0915\u0940 \u0915\u0940\u092e\u0924 \u0939\u0948, \u0926\u0942\u0938\u0930\u093e \u090f\u0915 \u0938\u093e\u0932 "
           "\u0915\u0940 \u092c\u093f\u0915\u094d\u0930\u0940\u0964 Coca-Cola 1977 \u092e\u0947\u0902 \u092d\u093e\u0930\u0924 \u0938\u0947 \u0917\u0908, 1993 \u092e\u0947\u0902 \u0932\u094c\u091f\u0940, \u0914\u0930 Campa 2023 \u0915\u0947 \u0938\u0938\u094d\u0924\u0947 "
           "\u0926\u093e\u092e\u094b\u0902 \u0935\u093e\u0932\u0947 \u0930\u0940\u0932\u0949\u0928\u094d\u091a \u0924\u0915 \u0917\u093e\u092f\u092c \u0930\u0939\u093e\u0964 \u0938\u092c\u0915: \u092d\u0942\u0932\u093e \u0939\u0941\u0906 \u092c\u094d\u0930\u093e\u0902\u0921 \u092f\u093e\u0926\u094b\u0902 \u092e\u0947\u0902 \u0930\u0939\u0924\u093e \u0939\u0948; \u0915\u0940\u092e\u0924 "
           "\u0914\u0930 \u0935\u093f\u0924\u0930\u0923 \u0909\u0938\u0947 \u091c\u0917\u093e \u0938\u0915\u0924\u0947 \u0939\u0948\u0902\u0964 \u092f\u0939 \u0935\u093f\u0924\u094d\u0924\u0940\u092f \u0938\u0932\u093e\u0939 \u0928\u0939\u0940\u0902 \u0939\u0948\u0964"),
    "id": ("Campa Cola bangkit: beli \u20b922 crore, penjualan \u20b94.700 crore",
           "Pada 2022 Reliance dilaporkan PTI membayar sekitar \u20b922 crore untuk merek lama Campa Cola; pada FY26 (April "
           "2025 sampai Maret 2026) penjualan kotornya melewati \u20b94.700 crore. Itu bukan laba dan bukan imbal hasil: "
           "yang satu harga sebuah nama, yang lain penjualan setahun. Coca-Cola keluar dari India pada 1977, kembali pada "
           "1993, dan Campa meredup sampai diluncurkan ulang pada 2023 dengan harga murah. Pelajaran: merek yang terlupa "
           "masih hidup di ingatan; harga dan distribusi bisa membangunkannya. Bukan nasihat keuangan."),
    "de": ("Campa Colas Comeback: \u20b922 Crore Kauf, \u20b94.700 Crore Umsatz",
           "2022 zahlte Reliance laut PTI rund \u20b922 Crore f\u00fcr die alte Marke Campa Cola; im Gesch\u00e4ftsjahr FY26 "
           "(April 2025 bis M\u00e4rz 2026) lag der Bruttoumsatz \u00fcber \u20b94.700 Crore. Das ist weder Gewinn noch Rendite: "
           "Das eine ist der Preis eines Namens, das andere ein Jahr Umsatz. Coca-Cola verlie\u00df Indien 1977, kam 1993 "
           "zur\u00fcck, und Campa verblasste bis zum Neustart 2023 zu niedrigen Preisen. Lektion: Eine vergessene Marke "
           "lebt in der Erinnerung weiter; Preis und Vertrieb k\u00f6nnen sie wecken. Keine Finanzberatung."),
    "fr": ("Campa Cola revient : achat \u20b922 crore, ventes \u20b94 700 crore",
           "En 2022, Reliance aurait pay\u00e9, selon PTI, environ \u20b922 crore pour la vieille marque Campa Cola ; sur "
           "l'exercice FY26 (avril 2025 \u00e0 mars 2026), ses ventes brutes ont d\u00e9pass\u00e9 \u20b94 700 crore. Ce n'est ni un "
           "b\u00e9n\u00e9fice ni un rendement : l'un est le prix d'un nom, l'autre une ann\u00e9e de ventes. Coca-Cola a quitt\u00e9 "
           "l'Inde en 1977, est revenu en 1993, et Campa s'est effac\u00e9 jusqu'\u00e0 sa relance en 2023 \u00e0 petits prix. "
           "Le\u00e7on : une marque oubli\u00e9e reste dans les m\u00e9moires ; le prix et la distribution peuvent la r\u00e9veiller. Ce "
           "n'est pas un conseil financier."),
}

CREDITS = f"""# Credits: 191_campa_cola_comeback ("{TITLE}")

## Images

- No photographs are used. Everything is drawn for this video (no licence needed): the carrom board (plywood, boric
  powder, rosewood frame, net pockets, the board's markings), every coin, the printed type, the score-pad slips, the
  red pencil marks, the NOT PROFIT stamp, the small factory marks, the cotton rug and a plain, unmarked glass bottle.
- No logo, lettering style, mascot or bottle design of Campa, Coca-Cola, Thums Up, Limca, Gold Spot, Parle, Pure
  Drinks or Reliance is drawn. Brand names appear only in plain type (Khand, Rajdhani, Kalam).
- Drawn to scale: one carrom coin = \u20b9{F.COIN_CR} crore. FY26 gross sales (\u20b9{F.SALES_CR:,}+ crore) = {F.SALES_COINS} coins;
  the reported 2022 price of the name (\u20b9{F.BUY_CR} crore) = a {F.BUY_FRAC:.0%} wedge of one coin ({F.BUY_DEG:.1f} degrees).

## Figures and sources

- \u20b922 crore (REPORTED; not disclosed by Reliance): {F.PTI22_NAME}, {F.PTI22_PUB}: {F.PTI22_URL}
- \u20b94,700+ crore gross sales in FY26 and "India's 4th largest carbonated soft drinks brand" (Reliance's claim);
  greenfield plants in 12 states: {F.RIL_NAME}, {F.RIL_PUB}, slides 31 and 33: {F.RIL_URL} (cross-check: {F.BT26_NAME},
  {F.BT26_PUB}: {F.BT26_URL})
- 1977 (FERA terms: 60% of the Indian firm's shares to Indians plus the concentrate's formula) and the October 1993
  comeback: {F.PTI25_NAME}, {F.PTI25_PUB}: {F.PTI25_URL}; {F.ATLAS_NAME}, {F.ATLAS_PUB}: {F.ATLAS_URL}
- Pure Drinks (Coca-Cola's bottling partner from 1949), Campa in the late '70s: {F.OPEN_NAME}, {F.OPEN_PUB}: {F.OPEN_URL}
- 1993 purchase of Parle's brands (Thums Up, Limca, Gold Spot, ...): {F.BT17_NAME}, {F.BT17_PUB}: {F.BT17_URL}; {F.DH26_NAME},
  {F.DH26_PUB}: {F.DH26_URL}
- Campa's Delhi plant shut 2000-01; relaunch in March 2023 (cola, lemon, orange): {F.BT23_NAME}, {F.BT23_PUB}: {F.BT23_URL}
- Entry pack 200 ml at \u20b910; prices below Coca-Cola's and Pepsi's: {F.DH23_NAME}, {F.DH23_PUB}: {F.DH23_URL}
- Notes only (no number shown): {F.OB25_NAME}, {F.OB25_PUB}: {F.OB25_URL} (a reported \u20b96,000-8,000 crore capex plan for
  10-12 plants, several brands).
- Leads: \u20b922 crore and \u20b94,700+ crore confirmed (the first as reported, the second at Reliance's own presentation: its
  word is "brand", not "producer"). No politician is named. Business Standard and ThePrint refused this machine; nothing
  rests on them, and no figure rests on search-result text alone.

## Fonts

See fonts/LICENSES.txt: Khand (OFL), Rajdhani (OFL), Kalam (OFL); Bebas Neue (captions, OFL).

## Music and sound

Synthesised by make_score.py (a relaxed evening groove in D minor: a reed-organ pad, a plucked bass, a soft synthesised
hand-drum pattern and a plucked string; it thins out while Campa fades and lifts to F major for the twist), plus a woody
press for printed words, coin slides, pocket thunks, clacks, the striker's crack, paper slips, pencil scratches and the
room at night (a ceiling fan, faint crickets); whooshes and the stamp by the skill's build_sfx.py. Nothing sampled,
nothing licensed.

## Voice

Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and medium.en (every spoken
figure heard correctly).
"""


def main():
    thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
    thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    assert len(TITLE) <= 60, len(TITLE)
    low = (TITLE + DESC).lower()
    assert "#shorts" not in low and "Not financial advice" in DESC
    tw = set(re.findall(r"[a-z]+", TITLE.lower()))
    assert not ({"dhirubhai", "ambani", "built"} & tw) and TITLE != L013
    low_nourl = re.sub(r"https?://\S+", "", low)                  # a source URL's slug may name a party; our text never
    for bad in ("200x", "213x", "return of", "profit of", "multibagger", "fernandes", "desai", "indira", "gandhi",
                "janata", "minister", "$", "usd", "dollar"):
        assert bad not in low_nourl, bad
    assert "reportedly" in DESC and "REPORTED" in DESC and "gross sales" in DESC and "not profit" in DESC
    assert "Reliance's claim" in DESC
    assert len(DESC.encode()) < 5000, len(DESC.encode())
    tags_line = DESC.strip().splitlines()[-1]
    assert 3 <= len(re.findall(r"#\w+", tags_line)) <= 5 and tags_line.startswith("#"), tags_line
    digits = lambda s: re.sub(r"[^0-9]", "", s)          # noqa: E731
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        assert "22" in digits(t) and "4700" in digits(t) and t.count("\u20b9") == 2, (k, t)
        for num in ("2022", "4700", "2026", "1977", "1993", "2023"):
            assert num in digits(s), (k, num)
        assert "Campa" in t and "Reliance" in s and "PTI" in s, k
        assert "$" not in t + s, k
    meta = {
        "id": "191_campa_cola_comeback", "format": "short", "pillar": "case_study", "speed": 1.0,
        "currency": "inr", "tail": 1.2, "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": [f"{F.PTI22_NAME}, {F.PTI22_PUB}: {F.PTI22_URL}",
                    f"{F.RIL_NAME}, {F.RIL_PUB}: {F.RIL_URL}",
                    f"{F.PTI25_NAME}, {F.PTI25_PUB}: {F.PTI25_URL}",
                    f"{F.OPEN_NAME}, {F.OPEN_PUB}: {F.OPEN_URL}",
                    f"{F.BT17_NAME}, {F.BT17_PUB}: {F.BT17_URL}",
                    f"{F.BT23_NAME}, {F.BT23_PUB}: {F.BT23_URL}",
                    f"{F.DH23_NAME}, {F.DH23_PUB}: {F.DH23_URL}"],
        "thumbnail": {"big": F.BUY_TXT, "line": "Campa Cola, reported price 2022", "color": "red"},
        "music": "audio/score.wav (synthesised by make_score.py: a D-minor evening groove, reed-organ pad, plucked bass, "
                 "synthesised hand drums, plucked string; F major for the twist; nothing sampled)",
        "air": "Sun 24 Jan 2027 18:30 IST (Sun 24 Jan, 8:00 am ET)",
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
