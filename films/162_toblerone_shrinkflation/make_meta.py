"""Writes meta.json for 162 from facts.py and checks the limits (title <= 60 characters, localised titles <= 60,
description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/162_toblerone_shrinkflation/make_meta.py
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "What Is Shrinkflation? Toblerone Cut 10% and Kept the Box"
P = F.GBP

DESC = f"""What is shrinkflation? It is when a product shrinks but the price and the pack stay the same: a price rise you cannot see on the sticker. In 2016 Mondelez, the maker of Toblerone, widened the gaps between the peaks in the UK (reported on 8 November 2016): the {F.BIG_OLD}g bar became {F.BIG_NEW}g (10% less chocolate) and the {F.SMALL_OLD}g bar became {F.SMALL_NEW}g, with the same box and the same price. Mondelez blamed higher ingredient costs.

After a backlash, the classic shape came back in 2018 in a bigger {F.BACK_G}g bar. But the {F.SMALL_NEW}g bar sold for {P}1, and the {F.BACK_G}g bar was expected to retail at {P}2.50 ({P}2 on promotion), so the price per 100g went from about 67p to {P}1.25: 87.5% more for every gram. The lesson: compare the unit price (the price per 100g on the shelf label), not the size of the box or the sticker price.

The numbers (UK prices, pounds sterling):
- {F.BIG_OLD}g to {F.BIG_NEW}g = {F.CUT_BIG_G}g less, 10%. At the same price that is 11.1% more per gram. {F.SMALL_OLD}g to {F.SMALL_NEW}g = {F.CUT_SMALL_G}g less (11.8%).
- {P}1.00 / 150g x 100 = 66.7p per 100g; {P}2.50 / 200g x 100 = {P}1.25 per 100g; {P}1.25 / {P}0.667 = 1.875, so +87.5%.
- {P}2.50 was the expected price reported by The Grocer in July 2018 ({P}2 on promotion = +50% per gram). The Guardian reported a recommended price of {P}3.09 (+131.7% per gram). Shops set their own prices.
- In the video the chocolate is drawn to scale by weight, and the coins are drawn at their true relative sizes.

Sources:
- ITV News, "Toblerone faces backlash after size reduction", 8 Nov 2016: {F.ITV16_URL}
- Fortune, "Mondelez cuts the size of Toblerone, U.K. panics", 8 Nov 2016 (Mondelez: "we are experiencing higher costs for numerous ingredients"): {F.FORT_URL}
- The Irish Times, 8 Nov 2016 ("keeping the price and the packaging the same"): {F.IT_URL}
- ITV News, "Toblerone to go back to original design and scrap the gaps after struggle to convince fans", 21 Jul 2018: {F.ITV18_URL}
- The Grocer, "Toblerone bars lose the big gaps - with a price hike", Jul 2018: {F.GROCER_URL}
- Confectionery Production, 24 Jul 2018 (the Guardian's {P}3.09; "previous price of around {P}1"): {F.CP_URL}
- ConfectioneryNews, 31 Jul 2018 (the 150g bar discontinued): {F.CN_URL}

For education only. Not financial advice. Toblerone and Mondelez are named only to describe the news reports; no endorsement.
Visuals: drawn for this video (no photos, no logos). The quoted statement on the notice is a recreation typed from the quote.

#Shrinkflation #Toblerone #Inflation #PersonalFinance #MoneyTips"""

LOC = {
    "es": ("¿Qué es la reduflación? Toblerone quitó 10% y dejó la caja",
           "La shrinkflation (reduflación) es cuando un producto encoge pero el precio y el envase siguen igual. En 2016 "
           "Mondelez ensanchó los huecos entre los picos de Toblerone en el Reino Unido: la barra de 400 g pasó a 360 g "
           "(10% menos chocolate) y la de 170 g a 150 g, con la misma caja y el mismo precio. En 2018 volvió la forma "
           "clásica en una barra de 200 g, pero la de 150 g costaba £1 y la nueva se esperaba a £2,50: por 100 g, de "
           "67 peniques a £1,25, un 87,5% más por gramo. Lección: compara el precio por 100 g, no la caja. No es "
           "asesoramiento financiero."),
    "pt": ("O que é reduflação? Toblerone cortou 10% e manteve a caixa",
           "Reduflação (shrinkflation) é quando um produto encolhe, mas o preço e a embalagem continuam iguais. Em 2016 "
           "a Mondelez aumentou os espaços entre os picos do Toblerone no Reino Unido: a barra de 400 g virou 360 g "
           "(10% menos chocolate) e a de 170 g virou 150 g, com a mesma caixa e o mesmo preço. Em 2018 o formato "
           "clássico voltou numa barra de 200 g, mas a de 150 g custava £1 e a nova era esperada a £2,50: por 100 g, de "
           "67 pence para £1,25, 87,5% a mais por grama. Lição: compare o preço por 100 g, não a caixa. Não é "
           "aconselhamento financeiro."),
    "hi": ("श्रिंकफ़्लेशन क्या है? Toblerone ने 10% घटाया, डिब्बा वही",
           "श्रिंकफ़्लेशन तब होता है जब सामान छोटा हो जाए पर दाम और पैकेट वही रहें। 2016 में Mondelez ने UK में "
           "Toblerone की चोटियों के बीच की जगह बढ़ा दी: 400 ग्राम की बार 360 ग्राम (10% कम चॉकलेट) और 170 ग्राम की "
           "बार 150 ग्राम की हो गई, डिब्बा और दाम वही। 2018 में पुराना आकार 200 ग्राम की बार में लौटा, पर 150 ग्राम "
           "की बार £1 की थी और नई £2.50 की होने की उम्मीद थी: 100 ग्राम का दाम 67 पेंस से £1.25, यानी हर ग्राम "
           "87.5% महँगा। सीख: डिब्बा नहीं, 100 ग्राम का दाम देखें। यह वित्तीय सलाह नहीं है।"),
    "id": ("Apa Itu Shrinkflation? Toblerone Dipangkas 10%, Kotak Sama",
           "Shrinkflation terjadi saat produk mengecil tetapi harga dan kemasannya tetap. Pada 2016 Mondelez melebarkan "
           "celah antarpuncak Toblerone di Inggris: batang 400 g menjadi 360 g (10% lebih sedikit cokelat) dan 170 g "
           "menjadi 150 g, dengan kotak dan harga yang sama. Pada 2018 bentuk klasik kembali dalam batang 200 g, tetapi "
           "batang 150 g dijual £1 dan yang baru diperkirakan £2,50: per 100 g, dari 67 pence menjadi £1,25, naik 87,5% "
           "per gram. Pelajaran: bandingkan harga per 100 g, bukan kotaknya. Bukan nasihat keuangan."),
    "de": ("Was ist Shrinkflation? Toblerone: 10 % weniger, gleiche Box",
           "Shrinkflation heißt: Ein Produkt schrumpft, Preis und Packung bleiben gleich. 2016 vergrößerte Mondelez in "
           "Großbritannien die Lücken zwischen den Toblerone-Zacken: Der 400-g-Riegel wog nun 360 g (10 % weniger "
           "Schokolade), der 170-g-Riegel 150 g, bei gleicher Packung und gleichem Preis. 2018 kehrte die klassische "
           "Form als 200-g-Riegel zurück, doch der 150-g-Riegel kostete £1 und der neue sollte £2,50 kosten: pro 100 g "
           "von 67 Pence auf £1,25, also 87,5 % mehr pro Gramm. Lehre: Vergleiche den Preis pro 100 g, nicht die "
           "Packung. Keine Finanzberatung."),
    "fr": ("C'est quoi la shrinkflation ? Toblerone : -10 %, même boîte",
           "La shrinkflation, c'est quand un produit rétrécit mais que le prix et l'emballage restent les mêmes. En 2016, "
           "Mondelez a élargi les espaces entre les pics du Toblerone au Royaume-Uni : la barre de 400 g est passée à "
           "360 g (10 % de chocolat en moins) et celle de 170 g à 150 g, même boîte et même prix. En 2018, la forme "
           "classique est revenue en barre de 200 g, mais celle de 150 g coûtait 1 £ et la nouvelle était attendue à "
           "2,50 £ : pour 100 g, de 67 pence à 1,25 £, soit 87,5 % de plus par gramme. Leçon : comparez le prix aux "
           "100 g, pas la boîte. Ce n'est pas un conseil financier."),
}

meta = {
    "id": "162_toblerone_shrinkflation",
    "format": "short",
    "pillar": "financing_traps",
    "speed": 1.0,
    "currency": "usd",
    "tail": 1.0,
    "title": TITLE,
    "description": DESC,
    "tags": ["what is shrinkflation", "shrinkflation", "shrinkflation explained", "toblerone", "toblerone shrinkflation",
             "toblerone gaps", "toblerone 360g", "mondelez", "unit price", "price per 100g", "hidden price increase",
             "inflation", "grocery prices", "consumer tips", "smart shopping", "personal finance", "money tips"],
    "localizations": {k: {"title": v[0], "summary": v[1]} for k, v in LOC.items()},
    "sources": [
        f"{F.ITV16_NAME}, {F.ITV16_DATE:%d %b %Y}: {F.ITV16_URL} (read in the STV News archive copy: {F.STV16_URL})",
        f"{F.FORT_NAME}, {F.FORT_DATE:%d %b %Y}: {F.FORT_URL}",
        f"{F.IT_NAME}, {F.IT_DATE:%d %b %Y}: {F.IT_URL}",
        f"{F.ESM_NAME}, {F.ESM_DATE:%d %b %Y}: {F.ESM_URL}",
        f"{F.ITV18_NAME}, {F.ITV18_DATE:%d %b %Y}: {F.ITV18_URL} (STV copy: {F.STV18_URL})",
        f"{F.GROCER_NAME}, {F.GROCER_MONTH}: {F.GROCER_URL}",
        f"{F.CP_NAME}, {F.CP_DATE:%d %b %Y}: {F.CP_URL}",
        f"{F.CN_NAME}, {F.CN_DATE:%d %b %Y}: {F.CN_URL}",
    ],
    "thumbnail": {"big": "-10% CHOCOLATE", "line": "What is shrinkflation?", "color": "red"},
    "music": "audio/score.wav (synthesised by make_score.py: a soft plucked figure and a round sine bass in A minor; "
             "the shop's fluorescent tube buzz and a chiller drone; e-paper label ticks, scanner beeps, coin clinks "
             "and a receipt printer, all synthesised)",
    "air": "Thu 14 Jan 2027 18:30 IST (Thu 14 Jan 2027, 8:00 am ET)",
    "photos": [],
    "thumb_t": 0.0,
    "thumb_cut": 1.0,
}

assert len(TITLE) <= 60, len(TITLE)
assert "#shorts" not in TITLE.lower() and "#shorts" not in DESC.lower()
assert "not financial advice" in DESC.lower()
assert len(DESC.encode("utf-8")) < 5000, len(DESC.encode("utf-8"))
tags_line = DESC.strip().splitlines()[-1]
assert tags_line.startswith("#") and 3 <= len(re.findall(r"#\w+", tags_line)) <= 5, tags_line
for k, (t, s) in LOC.items():
    assert len(t) <= 60, (k, len(t), t)
    for num in ("400", "360", "170", "150", "200", "87,5" if k not in ("hi",) else "87.5"):
        assert num in s or num.replace(",", ".") in s, (k, num)
    assert "Toblerone" in s and "Mondelez" in s, k
(HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
print("meta.json:", TITLE, len(TITLE), "| description", len(DESC.encode("utf-8")), "bytes |",
      {k: len(v[0]) for k, v in LOC.items()})
