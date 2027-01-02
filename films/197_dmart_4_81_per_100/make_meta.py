"""Writes meta.json and credits.md for 197 from facts.py and checks the limits (title <= 60 characters, localised
titles <= 60, description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice',
'standalone', the FY2025-26 label, the ROUNDED note, the days method, no advice / share-price / market-share words).

    python3 films/197_dmart_4_81_per_100/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "How DMart Makes Money: \u20b94.81 Profit on Every \u20b9100"
RS = "\u20b9"
R2 = F.R2
BUILD_CR = round(-F.CH_INV / 100)                       # the stock build-up, Rs crore
assert BUILD_CR == 825
C = lambda x: f"{RS}{F.inr(round(x))} crore"            # noqa: E731

DESC = f"""How does DMart make money? In FY2025-26 (the year to 31 March 2026), Avenue Supermarts, the company that runs DMart, kept {RS}{R2['np']:.2f} of net profit from every {RS}100 of sales: {C(F.NP_CR)} on {C(F.REV_CR)} of revenue from operations, on its standalone audited results. It ended that year with {F.STORES} stores.

The lesson: DMart's numbers show that a thin margin can still build a big business when money turns over fast. Its year-end stock was about {F.N_INV_SQ} days of goods, and it owed suppliers only about {F.N_PAY_SQ} days of purchases.

Where {RS}100 of sales went (standalone, FY2025-26; each part rounded to the paisa, so the parts do not add exactly):
- Cost of goods sold (purchases {C(F.PURCH_CR)} minus a {RS}{BUILD_CR} crore stock build-up): {RS}{R2['goods']:.2f}
- Employee benefits: {RS}{R2['staff']:.2f}
- Other expenses: {RS}{R2['othx']:.2f}
- Depreciation {RS}{R2['dep']:.2f} + finance costs {RS}{R2['fin']:.2f}: {RS}{R2['depfin']:.2f}
- Tax: {RS}{R2['tax']:.2f}
- Other income: +{RS}{R2['oi']:.2f}
- Net profit: {RS}{R2['np']:.2f} ({RS}{F.inr(F.NP)} lakh / {RS}{F.inr(F.REV)} lakh = {F.P_NP:.3f}%)

How the days were worked out (from the 31 March 2026 balance sheet, so "about"):
- Stock: inventories {C(F.INV_CR)} / cost of goods sold {C(F.COGS_CR)} x 365 = {F.INV_DAYS:.1f} days.
- Owed to suppliers: trade payables {C(F.PAY_CR)} / purchases {C(F.PURCH_CR)} x 365 = {F.PAY_DAYS:.1f} days.

These are Avenue Supermarts' STANDALONE figures. The consolidated group (with DMart Ready and other subsidiaries) reports different numbers; none is used here. {F.STORES} stores at 31 March 2026 (the company's BRSR). The strategy in the company's own words (BRSR FY2025-26, p. 89): "Every Day Low Cost / Every Day Low Price (EDLC/EDLP) strategy ... offering low prices on an everyday basis by achieving low procurement and operations cost rather than as special promotion".

Sources:
- {F.NSE_NAME} ({F.NSE_PUB}): {F.NSE_URL}
- {F.BRSR_NAME} ({F.BRSR_PUB}): {F.BRSR_URL}

Everything on screen (the floor, the crates, the paint, the labels and the clipboard page) is drawn for this video; the clipboard quotes the report's own words (a recreation). No photographs, no logos. One crate = {RS}1 of {RS}100 of sales, drawn to scale.

For education only. Not financial advice.

#DMart #BusinessModel #IndianBusiness #Retail #MoneyLessons"""

TAGS = ["how dmart makes money", "dmart business model", "dmart profit", "avenue supermarts", "dmart profit margin",
        "dmart revenue", "dmart fy26 results", "edlc edlp", "every day low price", "retail business model india",
        "net profit margin", "inventory days", "indian business case study", "business model explained",
        "personal finance india"]

LOC = {
    "es": ("C\u00f3mo gana dinero DMart: \u20b94,81 de beneficio por cada \u20b9100",
           "En el a\u00f1o fiscal 2025-26 (hasta el 31 de marzo de 2026), Avenue Supermarts, la empresa que gestiona DMart, "
           "gan\u00f3 \u20b94,81 netos por cada \u20b9100 de ventas: \u20b93.224 crore sobre \u20b966.968 crore de ingresos, seg\u00fan "
           "sus resultados individuales (standalone) auditados; cerr\u00f3 ese a\u00f1o con 500 tiendas. Su existencia al cierre "
           "equival\u00eda a unos 36 d\u00edas de mercanc\u00eda y deb\u00eda a proveedores solo unos 8 d\u00edas de compras. Lecci\u00f3n: un "
           "margen fino puede sostener un gran negocio si el dinero rota r\u00e1pido. No es asesoramiento financiero."),
    "pt": ("Como a DMart ganha dinheiro: \u20b94,81 de lucro a cada \u20b9100",
           "No ano fiscal 2025-26 (at\u00e9 31 de mar\u00e7o de 2026), a Avenue Supermarts, empresa que opera a DMart, lucrou "
           "\u20b94,81 l\u00edquidos a cada \u20b9100 de vendas: \u20b93.224 crore sobre \u20b966.968 crore de receita, nos resultados "
           "individuais (standalone) auditados; fechou o ano com 500 lojas. O estoque no fim do ano equivalia a cerca de 36 "
           "dias de mercadorias e a d\u00edvida com fornecedores a s\u00f3 uns 8 dias de compras. Li\u00e7\u00e3o: uma margem fina pode "
           "sustentar um grande neg\u00f3cio quando o dinheiro gira r\u00e1pido. N\u00e3o \u00e9 recomenda\u00e7\u00e3o financeira."),
    "hi": ("DMart \u092a\u0948\u0938\u0947 \u0915\u0948\u0938\u0947 \u0915\u092e\u093e\u0924\u093e \u0939\u0948: \u0939\u0930 \u20b9100 \u092a\u0930 \u20b94.81 \u092e\u0941\u0928\u093e\u092b\u093c\u093e",
           "\u0935\u093f\u0924\u094d\u0924 \u0935\u0930\u094d\u0937 2025-26 (31 \u092e\u093e\u0930\u094d\u091a 2026 \u0924\u0915) \u092e\u0947\u0902 DMart \u091a\u0932\u093e\u0928\u0947 \u0935\u093e\u0932\u0940 \u0915\u0902\u092a\u0928\u0940 Avenue Supermarts "
           "\u0928\u0947 \u0939\u0930 \u20b9100 \u0915\u0940 \u092c\u093f\u0915\u094d\u0930\u0940 \u092a\u0930 \u20b94.81 \u0936\u0941\u0926\u094d\u0927 \u092e\u0941\u0928\u093e\u092b\u093c\u093e \u0915\u092e\u093e\u092f\u093e: \u20b966,968 \u0915\u0930\u094b\u0921\u093c \u0915\u0940 "
           "\u0906\u092f \u092a\u0930 \u20b93,224 \u0915\u0930\u094b\u0921\u093c (\u0938\u094d\u091f\u0948\u0902\u0921\u0905\u0932\u094b\u0928, \u0911\u0921\u093f\u091f\u0947\u0921 \u0928\u0924\u0940\u091c\u0947); \u0938\u093e\u0932 \u0915\u0947 \u0905\u0902\u0924 \u092e\u0947\u0902 500 "
           "\u0938\u094d\u091f\u094b\u0930 \u0925\u0947\u0964 \u0938\u093e\u0932 \u0915\u0947 \u0905\u0902\u0924 \u0915\u093e \u0938\u094d\u091f\u0949\u0915 \u0932\u0917\u092d\u0917 36 \u0926\u093f\u0928 \u0915\u0947 \u092e\u093e\u0932 \u091c\u093f\u0924\u0928\u093e \u0925\u093e \u0914\u0930 "
           "\u0938\u092a\u094d\u0932\u093e\u092f\u0930\u094b\u0902 \u0915\u093e \u092c\u0915\u093e\u092f\u093e \u0938\u093f\u0930\u094d\u092b\u093c \u0932\u0917\u092d\u0917 8 \u0926\u093f\u0928 \u0915\u0940 \u0916\u093c\u0930\u0940\u0926 \u091c\u093f\u0924\u0928\u093e\u0964 \u0938\u092c\u0915: "
           "\u092a\u0948\u0938\u093e \u0924\u0947\u091c\u093c\u0940 \u0938\u0947 \u0918\u0942\u092e\u0947 \u0924\u094b \u092a\u0924\u0932\u0947 \u092e\u093e\u0930\u094d\u091c\u093f\u0928 \u092a\u0930 \u092d\u0940 \u092c\u0921\u093c\u093e \u0915\u093e\u0930\u094b\u092c\u093e\u0930 \u092c\u0928 \u0938\u0915\u0924\u093e "
           "\u0939\u0948\u0964 \u092f\u0939 \u0935\u093f\u0924\u094d\u0924\u0940\u092f \u0938\u0932\u093e\u0939 \u0928\u0939\u0940\u0902 \u0939\u0948\u0964"),
    "id": ("Cara DMart menghasilkan uang: laba \u20b94,81 dari tiap \u20b9100",
           "Pada tahun fiskal 2025-26 (hingga 31 Maret 2026), Avenue Supermarts, perusahaan yang menjalankan DMart, meraih "
           "laba bersih \u20b94,81 dari setiap \u20b9100 penjualan: \u20b93.224 crore dari pendapatan \u20b966.968 crore, menurut "
           "laporan standalone yang diaudit; akhir tahun itu ada 500 toko. Stok akhir tahun setara sekitar 36 hari barang, "
           "dan utang ke pemasok hanya sekitar 8 hari pembelian. Pelajaran: margin tipis tetap bisa membangun bisnis besar "
           "bila uang berputar cepat. Bukan nasihat keuangan."),
    "de": ("Wie DMart Geld verdient: \u20b94,81 Gewinn pro \u20b9100 Umsatz",
           "Im Gesch\u00e4ftsjahr 2025-26 (bis 31. M\u00e4rz 2026) behielt Avenue Supermarts, das Unternehmen hinter DMart, von "
           "jeden \u20b9100 Umsatz \u20b94,81 Nettogewinn: \u20b93.224 Crore bei \u20b966.968 Crore Umsatz, laut den gepr\u00fcften "
           "Einzelabschl\u00fcssen (standalone); am Jahresende waren es 500 Filialen. Der Lagerbestand zum Jahresende reichte "
           "f\u00fcr rund 36 Tage, die Lieferantenschulden entsprachen nur rund 8 Tagen Eink\u00e4ufen. Lektion: Eine d\u00fcnne Marge "
           "kann ein gro\u00dfes Gesch\u00e4ft tragen, wenn das Geld schnell umschl\u00e4gt. Keine Finanzberatung."),
    "fr": ("Comment DMart gagne de l'argent : \u20b94,81 de profit par \u20b9100",
           "Sur l'exercice 2025-26 (clos le 31 mars 2026), Avenue Supermarts, la soci\u00e9t\u00e9 qui exploite DMart, a gard\u00e9 "
           "\u20b94,81 de b\u00e9n\u00e9fice net sur chaque \u20b9100 de ventes : \u20b93 224 crore pour \u20b966 968 crore de chiffre "
           "d'affaires, selon ses comptes individuels (standalone) audit\u00e9s ; elle comptait 500 magasins en fin d'exercice. "
           "Son stock de fin d'ann\u00e9e valait environ 36 jours de marchandises et ses dettes fournisseurs seulement 8 jours "
           "d'achats environ. Le\u00e7on : une marge fine peut porter une grande entreprise quand l'argent tourne vite. Ce n'est "
           "pas un conseil financier."),
}

CREDITS = f"""# Credits: 197_dmart_4_81_per_100 ("{TITLE}")

## Images

- No photographs are used. Everything is drawn for this video (no licence needed): the distribution centre's
  concrete floor, yellow lane lines, the generic ventilated plastic crates, a generic pallet truck, floor paint,
  white barcode labels and the clipboard.
- No logo, store front, uniform colour or mascot is drawn (no DMart green); "DMart" and "Avenue Supermarts" appear
  only as type.
- Recreation (photos.json R1): the clipboard page quotes only the BRSR's own words, with ellipses, and is labelled
  "BRSR FY2025-26, P. 89 \u00b7 RECREATION".
- Drawn true to the figures: 1 crate = {RS}1 of {RS}100 of revenue from operations; 85.70 / 2.02 / 4.43 / 1.59 / 1.63
  crates of costs and tax (part crates cut at the exact fraction), 4.62 yellow crates + a 0.19-crate sliver of other
  income = {RS}4.81 kept; 500 dots = 500 stores; 1 calendar square = 1 day (36 and 8).

## Figures and sources

- {F.NSE_NAME} ({F.NSE_PUB}): {F.NSE_URL}
  Downloaded 2 Jan 2027; every lakh figure read from the file and recomputed in facts.py with asserts (cost of goods
  sold, total expenses, profit before tax, net profit, the per-{RS}100 split, the days).
- {F.BRSR_NAME} ({F.BRSR_PUB}): {F.BRSR_URL}
  Downloaded 2 Jan 2027: 500 stores (p. 85; "as on 31 March 2026", p. 119), the EDLC/EDLP sentence (p. 89).
- STANDALONE figures only; no consolidated figure is used. No later store count is mentioned: no NSE/BSE filing or
  company release with a 31 Dec 2026 count was found on 2 Jan 2027.
- The two-decimal parts do not add to the paisa (95.37 + 4.81 = 100.18 vs 100 + 0.19): a ROUNDED sticker is on screen
  and the description says so.

## Fonts

See fonts/LICENSES.txt: Anek Latin (OFL), Source Serif 4 (OFL), Bebas Neue (OFL).

## Music and sound

Synthesised by make_score.py (a night-shift pulse in A minor: a soft pad, sub-bass, muted electric-piano stabs, a
brushed hat; C major for the lesson), plus a paint roller for every painted word, label peels, plastic crate clacks,
taps for the dots and calendar squares, a clipboard clack, a marker squeak and the hall's ventilation hum; whooshes by
the skill's build_sfx.py. Nothing sampled, nothing licensed.

## Voice

Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and medium.en (beam 5).
"""


def main():
    thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
    thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    assert len(TITLE) <= 60, len(TITLE)
    low = (TITLE + DESC).lower()
    assert "#shorts" not in low
    assert "For education only. Not financial advice." in DESC
    assert "standalone" in low and "fy2025-26 (the year to 31 march 2026)" in low and "rounded" in low
    assert "x 365" in DESC and "about" in low and "500 stores at 31 march 2026" in low
    for bad in ("buy ", "share price", "valuation", "market share", "owns its stores", "today", "has 500", "stock tip",
                "target price", "invest in dmart"):
        assert bad not in low, bad
    for x in ("\u20b94.81", "\u20b93,224 crore", "\u20b966,968 crore", "\u20b985.70", "\u20b92.02", "\u20b94.43",
              "\u20b91.40", "\u20b90.19", "\u20b91.59", "\u20b91.63", "+\u20b90.19", "35.8 days", "8.0 days",
              "\u20b95,630 crore", "\u20b957,391 crore", "\u20b91,273 crore", "\u20b958,216 crore", "\u20b9825 crore",
              "3,22,393", "66,96,803", "4.814%"):
        assert x in DESC, x
    assert len(DESC.encode()) < 5000, len(DESC.encode())
    tags_line = DESC.strip().splitlines()[-1]
    assert 3 <= len(re.findall(r"#\w+", tags_line)) <= 5 and tags_line.startswith("#"), tags_line
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        dec = "4.81" if k == "hi" else "4,81"
        assert dec in t and "100" in t and "DMart" in t, (k, t)
        assert "\u20b9" in s and dec in s and "500" in s and "36" in s and "8" in s and "2025-26" in s, k
        assert ("3,224" if k == "hi" else ("3 224" if k == "fr" else "3.224")) in s, k
        assert ("66,968" if k == "hi" else ("66 968" if k == "fr" else "66.968")) in s, k
        assert "Avenue Supermarts" in s and "DMart" in s, k
    meta = {
        "id": "197_dmart_4_81_per_100", "format": "short", "pillar": "business", "speed": 1.0,
        "currency": "inr", "tail": 1.5, "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": [f"{F.NSE_NAME} ({F.NSE_PUB}): {F.NSE_URL}", f"{F.BRSR_NAME} ({F.BRSR_PUB}): {F.BRSR_URL}"],
        "thumbnail": {"big": "\u20b94.81", "line": "How DMart makes money", "color": "gold"},
        "music": "audio/score.wav (synthesised by make_score.py: an A-minor night-shift pulse, soft pad, sub-bass, muted "
                 "electric-piano stabs, brushed hat; C major for the lesson; nothing sampled)",
        "air": "Mon 25 Jan 2027 18:30 IST (Mon 25 Jan, 8:00 am ET)",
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
