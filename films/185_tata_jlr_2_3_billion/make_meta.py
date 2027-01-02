"""Writes meta.json and credits.md for 185 from facts.py (numbers and sources).

    python3 films/185_tata_jlr_2_3_billion/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
TITLE = "Jaguar Land Rover: Tata Paid $2.3B. Was It a Bargain?"
INR = f"\u20b9{round(F.PRICE_INR_CR):,} crore"
SRC = [
    (F.TATA08_NAME, F.TATA08_PUB, F.TATA08_URL),
    (F.AP_NAME, F.AP_PUB, F.AP_URL),
    (F.FY25_NAME, F.FY25_PUB, F.FY25_URL),
    (F.GOV_NAME, F.GOV_PUB, F.GOV_URL),
    (F.Q2FY26_NAME, F.Q2FY26_PUB, F.Q2FY26_URL),
    (F.FY26_NAME, F.FY26_PUB, F.FY26_URL),
    (F.Q1FY27_NAME, F.Q1FY27_PUB, F.Q1FY27_URL),
    (F.Q2FY27_NAME, F.Q2FY27_PUB, F.Q2FY27_URL),
    (F.TMPV_NAME, F.TMPV_PUB, F.TMPV_URL),
    ("FRED, St. Louis Fed: DEXINUS (rupees per $), EXUSUK ($ per pound), CPIAUCNS (US CPI-U)", F.FRED_PUB, F.FRED_URL),
]

desc = (
    f"Why did Tata Motors get Jaguar Land Rover for $2.3 billion? In 2008 Ford sold both brands to Tata Motors for "
    f"$2.3 billion (about {INR} at the day's rate), less than half the $5.2 billion it had paid for them in 1989 and "
    f"2000 (in the money of the day): Ford was losing billions and wanted to focus on its main brands. In FY25 JLR made "
    f"£2.5 billion before tax and exceptional items, its best in a decade and nearly the whole 2008 price even after "
    f"inflation; then the September 2025 cyber attack and US tariffs cut FY26 to £14 million, and the latest quarter "
    f"(Jul-Sep 2026) made £6 million.\n\n"
    f"The lesson: a business is worth what its owner can make it earn, every year, not what the last owner paid.\n\n"
    f"The numbers (drawn to scale on screen: one grid square = $1 billion):\n"
    f"- Price: US$2.3 billion, cash-free and debt-free, completed 2 Jun 2008; Ford also put about $600 million into "
    f"JLR's pension plans. {INR} = $2.3B x \u20b9{F.INR_PER_USD_0602} per $ (FRED, 2 Jun 2008).\n"
    f"- Ford's prices (AP): $2.5B for Jaguar (1989) + $2.7B for Land Rover (2000) = $5.2B in the money of the day, not "
    f"adjusted for inflation. Ford lost $12.6B in 2006 and $2.7B in 2007.\n"
    f"- FY25 (Apr 2024-Mar 2025): profit before tax and exceptional items £2.5B = about $3.2B at the FY25 average "
    f"${F.FX_FY25:.2f} per £. The 2008 price is about $3.3B in FY25 dollars (US CPI-U), so about "
    f"{round(F.SHARE_REAL * 100)}%.\n"
    f"- Cyber attack: announced by JLR on 2 Sep 2025; phased restart of production from 8 Oct 2025.\n"
    f"- FY26 (Apr 2025-Mar 2026): £14M before tax and exceptional items (about $19M); loss after tax £244M. US tariff "
    f"on UK cars: 27.5%, then 10% within a 100,000-car quota (US-UK deal, May 2025).\n"
    f"- Latest quarter, Jul-Sep 2026 (Q2 FY27, published 13 Nov 2026): £6M before tax and exceptional items; one-off "
    f"costs £530M; loss after tax £451M. Apr-Jun 2026: £109M.\n"
    f"- Owner today: Tata Motors Passenger Vehicles Ltd (the 2008 buyer, Tata Motors Ltd, renamed on 13 Oct 2025 "
    f"after the demerger).\n\n"
    f"Sources:\n"
    + "\n".join(f"- {n} ({d}): {u}" for n, d, u in SRC)
    + "\n\nThe wall, the tape, the calendar, the price tags and the car outline (a generic car, not a real model) are "
    "drawn for this video; no photos are used. Voice: Chatterbox (open voice model). Music: synthesised for this video. "
    "Not affiliated with or endorsed by JLR, Tata Motors or Ford.\n\n"
    "For education only. Not financial advice.\n\n"
    "#jaguarlandrover #tatamotors #jlr #businessstory #finance"
)
assert len(desc.encode("utf-8")) < 5000, len(desc.encode("utf-8"))

loc = {
    "es": ("Jaguar Land Rover: Tata pagó US$2.300 millones. ¿Una ganga?",
           f"En 2008 Tata Motors compró Jaguar Land Rover a Ford por US$2.300 millones, menos de la mitad de los US$5.200 "
           f"millones que Ford había pagado en 1989 y 2000 (en dinero de cada época). En el año fiscal 2025 JLR ganó £2.500 "
           f"millones antes de impuestos; tras el ciberataque de septiembre de 2025 y los aranceles de EE. UU., el año "
           f"fiscal 2026 dejó £14 millones. Lección: un negocio vale lo que su dueño logra que gane, cada año. No es "
           f"asesoramiento financiero."),
    "pt": ("Jaguar Land Rover: Tata pagou US$ 2,3 bilhões. Foi barato?",
           f"Em 2008 a Tata Motors comprou a Jaguar Land Rover da Ford por US$ 2,3 bilhões, menos da metade dos US$ 5,2 "
           f"bilhões que a Ford pagou em 1989 e 2000 (em dinheiro da época). No ano fiscal 2025 a JLR lucrou £2,5 bilhões "
           f"antes de impostos; depois do ataque cibernético de setembro de 2025 e das tarifas dos EUA, o ano fiscal 2026 "
           f"rendeu £14 milhões. Lição: um negócio vale o que o dono consegue fazê-lo ganhar, todo ano. Não é "
           f"recomendação financeira."),
    "hi": ("Jaguar Land Rover: Tata ने $2.3 अरब दिए। क्या सौदा सस्ता था?",
           f"2008 में Tata Motors ने Ford से Jaguar Land Rover $2.3 अरब (उस दिन की दर पर लगभग {INR.replace('crore', 'करोड़')}) "
           f"में खरीदा, जो Ford के 1989 और 2000 में चुकाए $5.2 अरब (उस समय के पैसे में) के आधे से भी कम था। FY25 में "
           f"JLR ने टैक्स से पहले £2.5 अरब कमाए; सितंबर 2025 के साइबर हमले और US टैरिफ के बाद FY26 में सिर्फ £14 "
           f"मिलियन। सीख: किसी कारोबार की कीमत वह है जो उसका मालिक उससे हर साल कमवा सके। यह वित्तीय सलाह नहीं है।"),
    "id": ("Jaguar Land Rover: Tata Bayar $2,3 Miliar. Murah atau Tidak?",
           f"Pada 2008 Tata Motors membeli Jaguar Land Rover dari Ford seharga US$2,3 miliar, kurang dari separuh US$5,2 "
           f"miliar yang dibayar Ford pada 1989 dan 2000 (nilai uang saat itu). Pada tahun fiskal 2025 JLR meraih laba "
           f"sebelum pajak £2,5 miliar; setelah serangan siber September 2025 dan tarif AS, tahun fiskal 2026 hanya £14 "
           f"juta. Pelajaran: nilai bisnis adalah apa yang bisa dihasilkan pemiliknya, setiap tahun. Bukan nasihat "
           f"keuangan."),
    "de": ("Jaguar Land Rover: Tata zahlte 2,3 Mrd. $. Ein Schnäppchen?",
           f"2008 kaufte Tata Motors Jaguar Land Rover von Ford für 2,3 Mrd. US-Dollar, weniger als die Hälfte der 5,2 "
           f"Mrd. $, die Ford 1989 und 2000 gezahlt hatte (in damaligem Geld). Im Geschäftsjahr 2025 verdiente JLR vor "
           f"Steuern 2,5 Mrd. £; nach dem Cyberangriff im September 2025 und US-Zöllen blieben im Geschäftsjahr 2026 14 "
           f"Mio. £. Lehre: Ein Unternehmen ist so viel wert, wie sein Eigentümer es jedes Jahr verdienen lässt. Keine "
           f"Finanzberatung."),
    "fr": ("Jaguar Land Rover : Tata a payé 2,3 Md$. Une bonne affaire ?",
           f"En 2008, Tata Motors a racheté Jaguar Land Rover à Ford pour 2,3 milliards de dollars, moins de la moitié des "
           f"5,2 milliards payés par Ford en 1989 et 2000 (en argent de l'époque). Sur l'exercice 2025, JLR a gagné 2,5 "
           f"milliards de livres avant impôts ; après la cyberattaque de septembre 2025 et les droits de douane américains, "
           f"l'exercice 2026 n'a rapporté que 14 millions de livres. Leçon : une entreprise vaut ce que son propriétaire "
           f"lui fait gagner, chaque année. Ce n'est pas un conseil financier."),
}
for k, (t, s_) in loc.items():
    assert len(t) <= 60, (k, len(t), t)
    assert "2,3" in t or "2.3" in t or "2.300" in t, k
    assert "Jaguar Land Rover" in t and "Tata" in t, k

tags = ["tata jaguar land rover", "jaguar land rover tata", "why tata bought jaguar land rover",
        "ford sold jaguar land rover", "tata motors jlr deal", "jlr 2.3 billion", "jlr profit", "jlr fy26 results",
        "jlr cyber attack", "tata motors passenger vehicles", "jaguar land rover history", "business case study",
        "indian company bought british brand", "tata motors"]

sources = [f"{n} ({d}): {u}" for n, d, u in SRC]

meta = {
    "id": "185_tata_jlr_2_3_billion",
    "format": "short",
    "pillar": "case_study",
    "speed": 1.0,
    "currency": "inr",
    "tail": 1.2,
    "title": TITLE,
    "description": desc,
    "tags": tags,
    "localizations": {k: {"title": t, "summary": s_} for k, (t, s_) in loc.items()},
    "sources": sources,
    "thumbnail": {"big": F.A_BIG, "line": "was it a bargain?", "color": "gold"},
    "music": "audio/score.wav (synthesised by make_score.py: A-minor pulse, felt-hammer figure, pad, bass, shaker; "
             "tape peeling, tape presses, pencil strokes, the rip, the studio's ventilation; nothing sampled)",
    "air": "Fri 22 Jan 2027 18:30 IST (8:00 am ET)",
    "related": None,
    "photos": [],
    "thumb_t": thumb_t,
    "thumb_cut": thumb_cut,
}
assert len(meta["title"]) <= 60
(HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")

credits = [f"# Credits: 185_tata_jlr_2_3_billion (\"{TITLE}\")", "", "## Images", "",
           "- No photos. Drawn for this video (no licence needed): the drafting-film wall and its blue grid, the crepe "
           "tape (black, red, green), all tape lettering and pencil notes, the tape rolls, the "
           "calendar, the manila price tags and the car outline in tape (a generic car, not any real model). No brand "
           "logo or badge is drawn.",
           "- Drawn to scale: one grid square = $1 billion. Tapes: $2.3B (2008 price), $2.5B + $2.7B (Ford's 1989 and "
           "2000 prices), $12.6B (Ford's 2006 loss, running off the frame), $2.7B (2007 loss), $3.3B (the 2008 price in "
           "FY25 dollars, pencil), $3.2B (FY25 profit at the FY25 average rate), about $19M (FY26 profit, a sliver).",
           "", "## Figures and sources", ""]
credits += [f"- {s_}" for s_ in sources]
credits += ["", "## Fonts", "", "See fonts/LICENSES.txt: Anton, Archivo Narrow, IBM Plex Mono, Bebas Neue (captions): "
            "all SIL Open Font License 1.1.", "",
            "## Music and sound", "",
            "Synthesised by make_score.py (an A-minor pulse, a felt-hammer figure of our own, pad, bass, shaker; tape "
            "peeling off the roll, tape presses, pencil strokes, the rip of red tape, the studio's ventilation); "
            "whooshes by the skill's build_sfx.py. Nothing sampled, nothing licensed.", "",
            "## Voice", "", "Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and "
            "medium.en (beam 5).", ""]
(HERE / "credits.md").write_text("\n".join(credits))
print("meta.json:", TITLE, len(TITLE), "chars; description", len(desc.encode("utf-8")), "bytes;",
      {k: len(v[0]) for k, v in loc.items()})
