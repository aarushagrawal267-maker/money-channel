"""Writes meta.json for 159 from facts.py, so a new CPI (update_cpi.md) re-words the title, description and
localisations by itself. Checks the limits (title <= 60 characters, description < 5,000 bytes, 3-5 hashtags last).

    python3 films/159_fd_real_return_india/make_meta.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

r1 = f"{abs(F.REAL_1):.1f}"                 # "1.5"
r1c = r1.replace(".", ",")                  # "1,5"
cpi = f"{F.CPI:.2f}"                        # "6.17"
cpic = cpi.replace(".", ",")
tf = f"{F.TAXFREE_1:.1f}"                   # "0.3"
tfc = tf.replace(".", ",")
mon = F.CPI_MONTH                           # "November 2026"
neg = F.REAL_1 < 0
assert neg, "the copy below says the real return is negative: rewrite it if the new CPI makes it positive"

TITLE = f"FD Real Return: 6.5% Interest, -{r1}% After Tax & Inflation"

DESC = f"""What is the real return on a fixed deposit in India? SBI's one-year FD pays 6.5% a year (from 15 Dec 2026), so ₹1 lakh earns ₹6,500. In the 30% tax slab you keep ₹4,550, or 4.55%, and with retail inflation at {cpi}% in {mon}, the real return is about -{r1}%: a year later your money buys less than it did. Even with zero tax, the FD gains only about {tf}% after inflation.

The lesson: judge every return after tax and inflation. "Safe" isn't the same as growing.

The maths:
- Interest: ₹1,00,000 x 6.50% = ₹6,500 a year (interest paid out, not reinvested)
- Tax at 30%: ₹1,950, so you keep ₹4,550 = 4.55% (the 4% cess and any surcharge are left out; with the cess the real return is about {F.CESS_1}%)
- Real return = (1 + after-tax return) / (1 + inflation) - 1 = (1.0455 / {1 + F.CPI / 100:.4f}) - 1 = {F.REAL_2:.2f}%
- With zero tax: (1.065 / {1 + F.CPI / 100:.4f}) - 1 = +{F.TAXFREE_2:.2f}%
- In the video, 1 bowl of rice = what ₹1,000 buys today. If prices keep rising {cpi}% a year, ₹1,04,550 a year on buys about {F.BOWLS_REAL:.1f} bowls: {F.BOWLS_GAP:.1f} fewer than the 100 you started with.

Sources:
- State Bank of India, interest rates on retail domestic term deposits below ₹3 crore, revised w.e.f. 15 Dec 2026, 1 year to less than 2 years: 6.50% (page updated 14 Dec 2026): {F.RATE_URL}
- MoSPI (National Statistics Office), Press Release of CPI on base 2024=100 for {mon}, {F.CPI_DATE.day} {F.CPI_DATE:%b %Y}: all-India CPI inflation {cpi}% ({F.CPI_STATUS.lower()}): {F.CPI_URL}
- Income Tax Department, tax rates for individuals (AY 2026-27, page updated 18 Aug 2026): 30% top slab, 4% cess: {F.TAX_URL}
- Business Today, "Income Tax slabs FY 2026-27", 1 Apr 2026 (slabs unchanged for FY 2026-27): {F.BT_URL}

For education only. Not financial advice; no product is recommended.
Visuals: drawn for this video (no photos used).

#FixedDeposit #Inflation #PersonalFinance #MoneyMath #India"""

LOC = {
    "es": (f"Plazo fijo: 6,5% de interés, rendimiento real de -{r1c}%",
           f"El depósito a un año de SBI paga un 6,5% (desde el 15 de diciembre de 2026): ₹1 lakh gana ₹6.500. Con el "
           f"tramo fiscal del 30% te quedas ₹4.550 (4,55%), y con la inflación minorista de la India en el {cpic}% "
           f"({mon.replace('November', 'noviembre de')}), la rentabilidad real es de -{r1c}%. Sin impuestos, apenas "
           f"+{tfc}%. Lección: mide toda rentabilidad después de impuestos e inflación. No es asesoramiento financiero."),
    "pt": (f"Depósito a prazo: 6,5% de juros, rendimento real de -{r1c}%",
           f"O depósito de um ano do SBI paga 6,5% (desde 15 de dezembro de 2026): ₹1 lakh rende ₹6.500. Na faixa de "
           f"imposto de 30% você fica com ₹4.550 (4,55%), e com a inflação ao consumidor da Índia em {cpic}% "
           f"({mon.replace('November', 'novembro de')}), o rendimento real é de -{r1c}%. Sem imposto, só +{tfc}%. "
           f"Lição: avalie todo rendimento depois de impostos e inflação. Não é aconselhamento financeiro."),
    "hi": (f"FD का असली रिटर्न: 6.5% ब्याज, टैक्स और महंगाई के बाद -{r1}%",
           f"SBI की एक साल की FD 6.5% देती है (15 दिसंबर 2026 से): ₹1 लाख पर ₹6,500 ब्याज। 30% टैक्स स्लैब में आपके "
           f"हाथ ₹4,550 (4.55%) आते हैं, और {mon.replace('November 2026', 'नवंबर 2026')} में खुदरा महंगाई {cpi}% थी, "
           f"तो असली रिटर्न लगभग -{r1}% है। बिना टैक्स के भी सिर्फ़ +{tf}%। सबक: हर रिटर्न को टैक्स और महंगाई के "
           f"बाद परखें। यह वित्तीय सलाह नहीं है।"),
    "id": (f"Deposito berjangka: bunga 6,5%, imbal hasil riil -{r1c}%",
           f"Deposito satu tahun SBI memberi bunga 6,5% (sejak 15 Desember 2026): ₹1 lakh menghasilkan ₹6.500. Di "
           f"lapisan pajak 30% Anda menyimpan ₹4.550 (4,55%), dan dengan inflasi ritel India {cpic}% "
           f"({mon.replace('November', 'November')}), imbal hasil riilnya sekitar -{r1c}%. Tanpa pajak pun hanya "
           f"+{tfc}%. Pelajaran: nilai setiap imbal hasil setelah pajak dan inflasi. Bukan nasihat keuangan."),
    "de": (f"Realrendite Festgeld: 6,5 % Zinsen, -{r1c} % nach Steuer",
           f"Das einjährige Festgeld der SBI zahlt 6,5 % (seit 15. Dezember 2026): ₹1 Lakh bringt ₹6.500. In der "
           f"30-%-Steuerstufe bleiben ₹4.550 (4,55 %), und bei Indiens Verbraucherpreis-Inflation von {cpic} % "
           f"({mon.replace('November', 'November')}) liegt die Realrendite bei etwa -{r1c} %. Ganz ohne Steuer nur "
           f"+{tfc} %. Lehre: Jede Rendite nach Steuern und Inflation beurteilen. Keine Finanzberatung."),
    "fr": (f"Rendement réel d'un dépôt à terme : 6,5 %, puis -{r1c} % net",
           f"Le dépôt à un an de SBI rapporte 6,5 % (depuis le 15 décembre 2026) : ₹1 lakh rapporte ₹6 500. Dans la "
           f"tranche d'impôt à 30 %, il vous reste ₹4 550 (4,55 %), et avec une inflation de {cpic} % en Inde "
           f"({mon.replace('November', 'novembre')}), le rendement réel est d'environ -{r1c} %. Même sans impôt, "
           f"à peine +{tfc} %. Leçon : jugez tout rendement après impôt et inflation. Pas un conseil financier."),
}

meta = {
    "id": "159_fd_real_return_india", "format": "short", "pillar": "money_math", "speed": 1.0, "currency": "inr",
    "tail": 1.0,
    "title": TITLE,
    "description": DESC,
    "tags": ["fd real return", "fixed deposit", "real return", "fd interest rate", "sbi fd rates",
             "sbi fd interest rate", "inflation india", "cpi inflation india", "fd after tax", "30% tax slab",
             "fd vs inflation", "real rate of return", "money math", "personal finance india", "fixed deposit returns",
             "is fd safe"],
    "localizations": {k: {"title": v[0], "summary": v[1]} for k, v in LOC.items()},
    "sources": [
        f"State Bank of India, Interest Rates on Retail Domestic Term Deposits (below Rs 3 crore), w.e.f. 15 Dec 2026 "
        f"(page updated 14 Dec 2026): {F.RATE_URL}",
        f"{F.CPI_NAME}, {F.CPI_DATE.day} {F.CPI_DATE:%b %Y}: {F.CPI_URL}",
        f"Income Tax Department e-filing portal, tax rates for individuals, AY 2026-27 (page updated 18 Aug 2026): "
        f"{F.TAX_URL}",
        f"Business Today, Income Tax slabs FY 2026-27 (1 Apr 2026): {F.BT_URL}",
        f"State Bank of India, Fixed Deposit (interest payment terms): {F.FD_PAGE_URL}",
    ],
    "thumbnail": {"big": f"-{r1}%", "line": "What does a 6.5% FD really earn?", "color": "gold"},
    "music": "audio/score.wav (synthesised by make_score.py: a tanpura drone, a soft harmonium-like reed, sparse "
             "hammered-dulcimer notes in D, a quiet low drum, a kitchen's mains hum; a small steel-bowl ting when "
             "figures land; the chords turn minor for 'a year on')",
    "air": "Wed 13 Jan 2027 18:30 IST (Wed 13 Jan 2027, 8:00 am ET)",
    "cpi": {"value": F.CPI, "month": F.CPI_MONTH, "released": str(F.CPI_DATE), "note": "see update_cpi.md"},
    "photos": [],
    "thumb_t": 0.0,
    "thumb_cut": 1.0,
}

assert len(TITLE) <= 60, len(TITLE)
for k, v in meta["localizations"].items():
    assert len(v["title"]) <= 60, (k, len(v["title"]), v["title"])
    assert "6" in v["title"] and r1.replace(".", "") in v["title"].replace(",", "").replace(".", ""), (k, v["title"])
    assert "SBI" in v["summary"] and "₹" in v["summary"], k
nb = len(DESC.encode("utf-8"))
assert nb < 5000, nb
last = DESC.strip().splitlines()[-1]
assert last.startswith("#") and 3 <= last.count("#") <= 5, last
assert "#shorts" not in (TITLE + DESC).lower()
assert "not financial advice" in DESC.lower()
(HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
print("meta.json:", TITLE, f"({len(TITLE)} chars), description {nb} bytes")
for k, v in meta["localizations"].items():
    print(f"  {k} {len(v['title']):2d} {v['title']}")
