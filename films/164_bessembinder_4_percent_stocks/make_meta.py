"""Writes meta.json for 164 from facts.py and checks the limits (title <= 60 characters, localised titles <= 60,
description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/164_bessembinder_4_percent_stocks/make_meta.py
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "4% of Stocks Made All the Stock Market's Net Gain. Why?"
N, TOP, NEG = f"{F.N_COMPANIES:,}", f"{F.TOP_N:,}", f"{F.N_NEGATIVE:,}"

DESC = f"""Why did just 4% of stocks make all of the US stock market's net gain? Finance professor Hendrik Bessembinder (Arizona State University) followed every US common stock from 1926 to 2016, {N} companies, and found that 58% did worse over their lifetimes than one-month Treasury bills. The best {TOP} companies, about 4%, created all of the market's ${F.TOTAL_T} trillion of net gain over T-bills; the other 96% together just matched T-bills.

Why: a stock can only fall 100%, but a winner can rise many times over, so a few giant winners carry thousands of losers ({F.TOP90} companies made over half of the gain). The lesson: pick just a handful of stocks and the odds are you miss every one of the few winners. Broad diversification is how you make sure you own them.

The numbers (US stocks, 1926 to 2016):
- {TOP} / {N} = 4.3% (the "4%"); 100% - 4% = 96%.
- 58% did worse than one-month T-bills over their lives (ASU W. P. Carey, 17 Sep 2018). The author's data file agrees: {NEG} of {N} companies (57.9%) created less wealth than T-bills would have.
- ${F.TOTAL_T} trillion: the market's net wealth creation over one-month T-bills, 1926-2016 ($34.824 trillion as of Dec 2016).
- {F.TOP90} companies = 50.15% of that total (data file).
- {F.P_MISS_PCT}% = C(24,240, 5) / C({N}, 5): the chance that 5 companies picked at random from all {N} include none of the top {TOP}. An illustration, not a forecast.
- In the video the sluice holds {N} pebbles, one per company, in the data file's order (best first); the top {TOP} fill its first 13 rows (84 x 13). The -100%, +100%, +1,000% and +10,000% marks illustrate the maths; they are not real stocks.

Sources:
- Hendrik Bessembinder, "Do stocks outperform Treasury bills?", Journal of Financial Economics 129(3):440-457, 2018: {F.JFE_DOI} (abstract: {F.JFE_URL})
- Bessembinder, US public stock market wealth creation by company, measured as of 31 Dec 2016 (data file, ASU W. P. Carey): {F.DATA_PAGE}
- ASU W. P. Carey News, "Do stocks outperform Treasury bills?", 17 Sep 2018: {F.ASU_URL}
- ASU W. P. Carey News, "Research shows most stocks haven't outperformed Treasury bills", 12 Dec 2018: {F.ASU2_URL}

Past results are not a forecast; other periods and markets differ. No stock or fund is recommended. For education only. Not financial advice.
Visuals: drawn for this video (no photos, no logos).

#Investing #StockMarket #Diversification #Stocks #PersonalFinance"""

LOC = {
    "es": ("El 4% de las acciones hizo toda la ganancia neta. ¿Por qué?",
           f"El profesor de finanzas Hendrik Bessembinder estudió todas las acciones de EE. UU. de 1926 a 2016 ({N} "
           "empresas): el 58% rindió menos en su vida que las letras del Tesoro a un mes. Las mejores 1.092 empresas, "
           "cerca del 4%, crearon toda la ganancia neta del mercado sobre las letras (35 billones de dólares); el otro "
           "96%, en conjunto, solo las igualó. Una acción solo puede caer un 100%, pero una ganadora puede multiplicarse. "
           "Si eliges pocas acciones, lo probable es que te pierdas a las ganadoras: diversifica. No es asesoramiento "
           "financiero."),
    "pt": ("4% das ações geraram todo o ganho líquido da bolsa. Por quê?",
           f"O professor de finanças Hendrik Bessembinder estudou todas as ações dos EUA de 1926 a 2016 ({N} "
           "empresas): 58% renderam menos na vida do que títulos do Tesouro de um mês. As 1.092 melhores empresas, "
           "cerca de 4%, criaram todo o ganho líquido do mercado acima desses títulos (US$ 35 trilhões); os outros 96%, "
           "juntos, só empataram. Uma ação só pode cair 100%, mas uma vencedora pode se multiplicar. Quem escolhe "
           "poucas ações provavelmente perde as vencedoras: diversifique. Não é aconselhamento financeiro."),
    "hi": ("सिर्फ 4% शेयरों ने बनाया बाज़ार का पूरा शुद्ध लाभ। क्यों?",
           f"फ़ाइनेंस प्रोफ़ेसर Hendrik Bessembinder ने 1926 से 2016 तक अमेरिका के हर शेयर ({N} कंपनियाँ) को परखा: "
           "58% शेयर अपनी पूरी उम्र में एक महीने के Treasury bills से भी पीछे रहे। सबसे अच्छी 1,092 कंपनियों, यानी "
           "करीब 4%, ने T-bills के ऊपर बाज़ार का पूरा शुद्ध मुनाफ़ा (35 ट्रिलियन डॉलर) बनाया; बाकी 96% मिलकर सिर्फ़ "
           "T-bills के बराबर रहे। शेयर ज़्यादा से ज़्यादा 100% गिर सकता है, पर विजेता कई गुना बढ़ सकता है। गिने-चुने "
           "शेयर चुनेंगे तो विजेता छूटने की संभावना ज़्यादा है: विविधीकरण करें। यह वित्तीय सलाह नहीं है।"),
    "id": ("4% Saham Menghasilkan Seluruh Untung Bersih Pasar. Kenapa?",
           f"Profesor keuangan Hendrik Bessembinder meneliti semua saham AS dari 1926 hingga 2016 ({N} perusahaan): "
           "58% hasilnya sepanjang umurnya kalah dari surat utang Treasury satu bulan. 1.092 perusahaan terbaik, sekitar "
           "4%, menciptakan seluruh untung bersih pasar di atas T-bills (US$35 triliun); 96% sisanya bersama-sama hanya "
           "menyamai T-bills. Saham paling banyak turun 100%, tetapi pemenang bisa naik berlipat-lipat. Pilih sedikit "
           "saham dan kemungkinan besar Anda melewatkan pemenangnya: diversifikasi. Bukan nasihat keuangan."),
    "de": ("4 % der Aktien schufen den ganzen Nettogewinn. Warum?",
           f"Finanzprofessor Hendrik Bessembinder untersuchte alle US-Aktien von 1926 bis 2016 ({N.replace(',', '.')} "
           "Unternehmen): 58 % schnitten über ihre Lebensdauer schlechter ab als einmonatige Treasury Bills. Die besten "
           "1.092 Unternehmen, rund 4 %, schufen den gesamten Nettogewinn des Marktes über T-Bills (35 Billionen "
           "Dollar); die übrigen 96 % zusammen kamen nur auf T-Bill-Niveau. Eine Aktie kann höchstens 100 % verlieren, "
           "ein Gewinner sich aber vervielfachen. Wer wenige Aktien wählt, verpasst wahrscheinlich die Gewinner: breit "
           "streuen. Keine Finanzberatung."),
    "fr": ("4 % des actions ont fait tout le gain net. Pourquoi ?",
           f"Le professeur de finance Hendrik Bessembinder a étudié toutes les actions américaines de 1926 à 2016 "
           f"({N.replace(',', ' ')} entreprises) : 58 % ont fait moins bien sur leur vie que les bons du Trésor à un "
           "mois. Les 1 092 meilleures entreprises, environ 4 %, ont créé tout le gain net du marché au-dessus des "
           "T-bills (35 000 milliards de dollars) ; les 96 % restantes, ensemble, les ont seulement égalés. Une action "
           "peut perdre au plus 100 %, mais une gagnante peut se multiplier. Avec peu d'actions, vous risquez de rater "
           "les gagnantes : diversifiez. Ce n'est pas un conseil financier."),
}

meta = {
    "id": "164_bessembinder_4_percent_stocks",
    "format": "short",
    "pillar": "markets",
    "speed": 1.0,
    "currency": "usd",
    "title": TITLE,
    "description": DESC,
    "tags": ["4% of stocks", "bessembinder", "hendrik bessembinder", "do stocks outperform treasury bills",
             "most stocks underperform", "stock market returns", "stock market facts", "diversification",
             "why diversify", "stock picking", "treasury bills", "skewness", "investing basics", "long term investing",
             "personal finance", "money tips"],
    "localizations": {k: {"title": v[0], "summary": v[1]} for k, v in LOC.items()},
    "sources": [
        f"{F.JFE_NAME}, {F.JFE_YEAR}: {F.JFE_DOI} (abstract read on EconPapers: {F.JFE_URL})",
        f"{F.DATA_NAME}: {F.DATA_URL} (from {F.DATA_PAGE})",
        f"{F.ASU_NAME}, {F.ASU_DATE:%d %b %Y}: {F.ASU_URL}",
        f"{F.ASU2_NAME}, {F.ASU2_DATE:%d %b %Y}: {F.ASU2_URL}",
    ],
    "thumbnail": {"big": "4%", "line": "of US companies made the market's whole net gain. Why so few?", "color": "gold"},
    "music": "audio/score.wav (synthesised by make_score.py: a slow fingerpicked figure in D minor (Karplus-Strong "
             "strings), a sine drone and a muted pulse; a river trickle, pebbles pouring and clacking, a low swell "
             "and a small gold shimmer, all synthesised)",
    "air": "Fri 15 Jan 2027 06:30 IST (Thu 14 Jan 2027, 8:00 pm ET)",
    "photos": [],
    "thumb_t": 0.0,
    "thumb_cut": 0.67,
}

assert len(TITLE) <= 60, len(TITLE)
assert "#shorts" not in TITLE.lower() and "#shorts" not in DESC.lower()
assert "not financial advice" in DESC.lower()
assert len(DESC.encode("utf-8")) < 5000, len(DESC.encode("utf-8"))
tags_line = DESC.strip().splitlines()[-1]
assert tags_line.startswith("#") and 3 <= len(re.findall(r"#\w+", tags_line)) <= 5, tags_line
for k, (t, s) in LOC.items():
    assert len(t) <= 60, (k, len(t), t)
    assert "4" in t and "Bessembinder" in s, k
    for num in ("1926", "2016", "58", "96", "35"):
        assert num in s, (k, num)
    assert any(x in s for x in ("1,092", "1.092", "1 092")), k
    assert any(x in s for x in ("25,332", "25.332", "25 332")), k
(HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
print("meta.json:", TITLE, len(TITLE), "| description", len(DESC.encode("utf-8")), "bytes |",
      {k: len(v[0]) for k, v in LOC.items()})
