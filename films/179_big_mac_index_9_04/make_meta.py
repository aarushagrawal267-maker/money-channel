"""Writes meta.json and credits.md for 179 from facts.py and checks the limits (title <= 60 characters, localised
titles <= 60, description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/179_big_mac_index_9_04/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Big Mac Index: Same Burger, $9.04 vs $2.38. Why?"
CH, ID, US, IN, TW = F.usd(F.CH), F.usd(F.ID), F.usd(F.US_PRICE), F.usd(F.IN), F.usd(F.TW)
NM = f"{float(F.N_MACS):.1f}"
PHOTO = json.loads((HERE.parents[1] / "assets" / "photos" / "mcdonalds_big_mac.json").read_text())

DESC = f"""The Big Mac index explained: in The Economist's July 2026 edition, the same Big Mac cost {CH} in Switzerland and {ID} in Indonesia, against {US} in the US. That made Switzerland's burger {F.CH_PCT}% dearer than America's and Indonesia's {F.ID_PCT}% cheaper, the lowest of {F.N_ENTRIES} places; India's entry, a chicken Maharaja Mac, cost {IN}. Swap {CH} into rupiah and it buys about {NM} Indonesian Big Macs.

By the index's logic, a cheap burger means a currency looks undervalued. But wages and rents are lower there too, which keeps the burger cheap. The lesson: an exchange rate isn't the whole story; the same money buys very different amounts in different places.

The numbers (on screen, to scale: 1 patty = $1):
- Big Mac prices in US dollars at market exchange rates, July 2026: Switzerland {CH} (CHF 7.30), US {US}, India {IN} (Rs 236.25), Indonesia {ID} (Rp 43,000), the cheapest; Taiwan ({TW}) was next.
- The arithmetic: {CH} / {US} - 1 = +{F.CH_PCT}%; {ID} / {US} - 1 = -{F.ID_PCT}%; {CH} / {ID} = {NM} (at the July 2026 market rate, $1 = Rp {int(F.ID_EX):,}).

Sources:
- {F.ECON_NAME}: {F.ECON_URL}
- {F.DH_NAME}, {F.DH_PUB}: {F.DH_URL}
- {F.CAL_NAME}, {F.CAL_PUB}: {F.CAL_URL}
- {F.CNBC_NAME}, {F.CNBC_PUB}: {F.CNBC_URL}
- {F.WEEK_NAME}, {F.WEEK_PUB}: {F.WEEK_URL}

Photo: "{PHOTO['title']}" by {PHOTO['creator']}, {PHOTO['license']}, {PHOTO['source_url']} (cropped). The other burgers and patties are drawn for this video. No logos are drawn. Not affiliated with or endorsed by McDonald's or The Economist.

For education only. Not financial advice.

#BigMacIndex #PurchasingPower #ExchangeRates #Economics #Money"""

LOC = {
    "es": ("\u00cdndice Big Mac: misma hamburguesa, $9.04 vs $2.38. \u00bfPor qu\u00e9?",
           f"En la edici\u00f3n de julio de 2026 del \u00edndice Big Mac de The Economist, la misma hamburguesa costaba "
           f"{CH} en Suiza, {ID} en Indonesia (la m\u00e1s barata de {F.N_ENTRIES}) y {US} en EE. UU.; en India, el "
           f"Maharaja Mac de pollo, {IN}. Con {CH} cambiados a rupias se compran unos 3,8 Big Mac en Indonesia. "
           f"Lecci\u00f3n: el tipo de cambio no lo es todo; el mismo dinero compra cantidades muy distintas. No es "
           f"asesoramiento financiero."),
    "pt": ("\u00cdndice Big Mac: mesmo hamb\u00farguer, $9.04 vs $2.38. Por qu\u00ea?",
           f"Na edi\u00e7\u00e3o de julho de 2026 do \u00edndice Big Mac da The Economist, o mesmo hamb\u00farguer custava "
           f"{CH} na Su\u00ed\u00e7a, {ID} na Indon\u00e9sia (o mais barato de {F.N_ENTRIES}) e {US} nos EUA; na \u00cdndia, o "
           f"Maharaja Mac de frango, {IN}. {CH} trocados por rupias compram cerca de 3,8 Big Macs na Indon\u00e9sia. "
           f"Li\u00e7\u00e3o: o c\u00e2mbio n\u00e3o \u00e9 a hist\u00f3ria toda; o mesmo dinheiro compra quantidades muito "
           f"diferentes. N\u00e3o \u00e9 aconselhamento financeiro."),
    "hi": ("Big Mac \u0907\u0902\u0921\u0947\u0915\u094d\u0938: \u0935\u0939\u0940 \u092c\u0930\u094d\u0917\u0930, "
           "$9.04 \u092c\u0928\u093e\u092e $2.38\u0964 \u0915\u094d\u092f\u094b\u0902?",
           f"The Economist \u0915\u0947 Big Mac \u0907\u0902\u0921\u0947\u0915\u094d\u0938 (\u091c\u0941\u0932\u093e\u0908 2026) "
           f"\u092e\u0947\u0902 \u0935\u0939\u0940 \u092c\u0930\u094d\u0917\u0930 \u0938\u094d\u0935\u093f\u091f\u094d\u091c\u093c"
           f"\u0930\u0932\u0948\u0902\u0921 \u092e\u0947\u0902 {CH}, \u0907\u0902\u0921\u094b\u0928\u0947\u0936\u093f\u092f\u093e "
           f"\u092e\u0947\u0902 {ID} ({F.N_ENTRIES} \u092e\u0947\u0902 \u0938\u092c\u0938\u0947 \u0938\u0938\u094d\u0924\u093e) "
           f"\u0914\u0930 \u0905\u092e\u0947\u0930\u093f\u0915\u093e \u092e\u0947\u0902 {US} \u0915\u093e \u0925\u093e; "
           f"\u092d\u093e\u0930\u0924 \u092e\u0947\u0902 \u091a\u093f\u0915\u0928 Maharaja Mac {IN} \u0915\u093e\u0964 "
           f"{CH} \u0915\u094b \u0930\u0941\u092a\u093f\u092f\u093e \u092e\u0947\u0902 \u092c\u0926\u0932\u0947\u0902 \u0924\u094b "
           f"\u0907\u0902\u0921\u094b\u0928\u0947\u0936\u093f\u092f\u093e \u092e\u0947\u0902 \u0932\u0917\u092d\u0917 3.8 Big Mac "
           f"\u0906\u0924\u0947 \u0939\u0948\u0902\u0964 \u0938\u0940\u0916: \u0938\u093f\u0930\u094d\u092b\u093c "
           f"\u090f\u0915\u094d\u0938\u091a\u0947\u0902\u091c \u0930\u0947\u091f \u092a\u0942\u0930\u0940 \u0915\u0939\u093e\u0928\u0940 "
           f"\u0928\u0939\u0940\u0902 \u092c\u0924\u093e\u0924\u093e\u0964 \u0935\u093f\u0924\u094d\u0924\u0940\u092f "
           f"\u0938\u0932\u093e\u0939 \u0928\u0939\u0940\u0902\u0964"),
    "id": ("Indeks Big Mac: Burger Sama, $9.04 vs $2.38. Kenapa?",
           f"Dalam indeks Big Mac The Economist edisi Juli 2026, burger yang sama berharga {CH} di Swiss, {ID} di "
           f"Indonesia (termurah dari {F.N_ENTRIES}) dan {US} di AS; di India, Maharaja Mac ayam, {IN}. {CH} yang "
           f"ditukar ke rupiah bisa membeli sekitar 3,8 Big Mac di Indonesia. Pelajaran: kurs bukan seluruh cerita; "
           f"uang yang sama membeli jumlah yang sangat berbeda. Bukan nasihat keuangan."),
    "de": ("Big-Mac-Index: Gleicher Burger, $9.04 vs. $2.38. Warum?",
           f"Im Big-Mac-Index des Economist (Juli 2026) kostete derselbe Burger in der Schweiz {CH}, in Indonesien "
           f"{ID} (der g\u00fcnstigste von {F.N_ENTRIES}) und in den USA {US}; in Indien der Maharaja Mac mit H\u00e4hnchen "
           f"{IN}. F\u00fcr {CH}, in Rupiah getauscht, bekommt man in Indonesien etwa 3,8 Big Macs. Lehre: Der "
           f"Wechselkurs ist nicht alles; dasselbe Geld kauft sehr unterschiedlich viel. Keine Finanzberatung."),
    "fr": ("Indice Big Mac\u00a0: m\u00eame burger, $9.04 contre $2.38. Pourquoi\u00a0?",
           f"Dans l'indice Big Mac de The Economist (juillet 2026), le m\u00eame burger co\u00fbtait {CH} en Suisse, "
           f"{ID} en Indon\u00e9sie (le moins cher sur {F.N_ENTRIES}) et {US} aux \u00c9tats-Unis\u00a0; en Inde, le Maharaja "
           f"Mac au poulet, {IN}. Avec {CH} chang\u00e9s en roupies, on ach\u00e8te environ 3,8 Big Mac en Indon\u00e9sie. "
           f"Le\u00e7on\u00a0: le taux de change ne dit pas tout\u00a0; le m\u00eame argent ach\u00e8te des quantit\u00e9s tr\u00e8s "
           f"diff\u00e9rentes. Ce n'est pas un conseil financier."),
}

TAGS = ["big mac index", "big mac index 2026", "big mac index explained", "purchasing power parity",
        "the economist big mac index", "big mac price switzerland", "big mac price indonesia", "maharaja mac",
        "why is a big mac cheaper in indonesia", "exchange rates explained", "undervalued currency",
        "burgernomics", "ppp explained", "economics shorts", "personal finance"]

CREDITS = f"""# Credits: 179_big_mac_index_9_04 ("{TITLE}")

## Images

- One photo: "{PHOTO['title']}" by {PHOTO['creator']}, {PHOTO['license']} ({PHOTO['license_url']}), {PHOTO['source_url']}
  (assets/photos/mcdonalds_big_mac.jpg; cropped to the burger, so the box's wordmark is out of frame). Shown as a
  print clipped to the order rail in the opening, with its credit written on the print.
- Everything else is drawn for this video (no licence needed): the black-steel griddle, the chrome order rail, the
  guest-check order tickets, the grease-pencil words, the stylised burgers (no logo, no box, no wrapper art), the beef
  and chicken patties, the spatula.
- Drawn to scale: 1 patty = $1: rows of {float(F.CH):.2f}, {float(F.US_PRICE):.2f}, {float(F.IN):.2f} and
  {float(F.ID):.2f} patties (the last patty of each row cut to its share by area); one Swiss Big Mac ({CH}) next to
  {NM} Indonesian Big Macs (four burgers, the fourth cut at 80%).

## Figures and sources

- {F.ECON_NAME}: {F.ECON_URL} (output-data/big-mac-raw-index.csv, rows dated 2026-07-01; downloaded 29 Dec 2026).
- {F.DH_NAME}, {F.DH_PUB}: {F.DH_URL}
- {F.CAL_NAME}, {F.CAL_PUB}: {F.CAL_URL}
- {F.CNBC_NAME}, {F.CNBC_PUB}: {F.CNBC_URL}
- {F.WEEK_NAME}, {F.WEEK_PUB}: {F.WEEK_URL}
- Computed in facts.py (asserted): CHF 7.30 / 0.80735 = ${float(F.CH):.4f}; IDR 43,000 / 18,065 = ${float(F.ID):.4f};
  INR 236.25 / 96.26375 = ${float(F.IN):.4f}; {float(F.CH):.4f} / 6.22 - 1 = +{float(F.CH_VS_US) * 100:.1f}%;
  {float(F.ID):.4f} / 6.22 - 1 = {float(F.ID_VS_US) * 100:.1f}%; {float(F.CH):.4f} / {float(F.ID):.4f} = {float(F.N_MACS):.3f}.

## Fonts

See fonts/LICENSES.txt: Permanent Marker (Font Diner, Apache 2.0), Barlow Condensed (The Barlow Project Authors,
OFL), Kalam (Indian Type Foundry, OFL), Bebas Neue (captions, OFL).

## Music and sound

Synthesised by make_score.py (a soft kick and rim, a shaker, a sine bass, vibraphone chords, a service bell;
patty sizzles, grease-pencil squeaks, pencil scratches, burger thuds, the cooling griddle); effects by the skill's
build_sfx.py. Nothing sampled, nothing licensed.

## Voice

Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and medium.en.
"""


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
        assert "$9.04" in t and "$2.38" in t and "Big" in t, (k, t)
        assert CH in s and ID in s and US in s and IN in s and "Big Mac" in s and "Maharaja Mac" in s, (k, s)
    meta = {
        "id": "179_big_mac_index_9_04", "format": "short", "pillar": "markets", "speed": 1.0,
        "currency": "usd", "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": [f"{F.ECON_NAME}: {F.ECON_URL}", f"{F.DH_NAME} ({F.DH_PUB}): {F.DH_URL}",
                    f"{F.CAL_NAME} ({F.CAL_PUB}): {F.CAL_URL}", f"{F.CNBC_NAME} ({F.CNBC_PUB}): {F.CNBC_URL}",
                    f"{F.WEEK_NAME} ({F.WEEK_PUB}): {F.WEEK_URL}"],
        "thumbnail": {"big": f"{CH} vs {ID}", "line": "Same burger. Why?", "color": "gold"},
        "music": "audio/score.wav (synthesised by make_score.py: kick, rim, shaker, sine bass, vibraphone, a service "
                 "bell; patty sizzles, grease-pencil squeaks, pencil scratches, burger thuds; nothing sampled)",
        "air": "Wed 20 Jan 2027 18:30 IST (Wed 20 Jan, 8:00 am ET)",
        "photos": [{"file": "assets/photos/mcdonalds_big_mac.jpg", "credit": PHOTO["creator"],
                    "license": PHOTO["license"], "source": PHOTO["source_url"]}],
        "thumb_t": thumb_t, "thumb_cut": thumb_cut,
    }
    (HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
    (HERE / "credits.md").write_text(CREDITS)
    print("meta.json:", TITLE, len(TITLE), "chars; description", len(DESC.encode()), "bytes; thumb", thumb_t, thumb_cut)
    for k, (t, s) in LOC.items():
        print(f"  {k} {len(t):2d} {t}")


if __name__ == "__main__":
    main()
