"""Writes meta.json for 163 from facts.py and checks the limits (title <= 60 characters, localised titles <= 60,
description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/163_nirma_vs_surf/make_meta.py
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

R = F.RS
TITLE = f"Nirma vs Surf: How a {R}3 Detergent Took On a Giant"

DESC = f"""Nirma vs Surf, the story: in {F.YEAR_START} Karsanbhai Patel, a chemist in a Gujarat government department, mixed detergent powder at home in Ahmedabad and sold it door to door from his bicycle for about {R}3 a kilo, when Hindustan Lever's Surf cost about {R}{F.SURF_PRICE}: less than a third of the price. With wide distribution, a low price and a catchy jingle, Nirma became a household name and in the 1980s moved ahead of Surf. The giant then answered with the underdog's own idea: a low-price detergent of its own, Wheel.

The lesson: below every premium price there is a huge market, and whoever serves it well can take on a giant.

The numbers ({F.YEAR_START} prices, as reported):
- Nirma: {R}3 (The Better India) or {R}3.50 a kilo (Business Today); said "about {R}3". Surf: {R}{F.SURF_PRICE} (Business Today; The Better India says {R}10 to {R}15).
- {R}3 / {R}13 = 23% and {R}3.50 / {R}13 = 27%: under a third either way. In the video each one-rupee coin is drawn to the same scale (3 coins against 13).
- Wheel: Hindustan Unilever says it was launched in the 1980s; sources differ on the exact year, so none is given.

Sources:
- Business Today (visual story), Meet Nirma founder Karsanbhai Patel, 2023 (no date on the page): {F.BT_URL}
- The Better India, How a Brilliant Gujarati Created 'Sabki Pasand Nirma' in His Backyard, 4 Feb 2019: {F.TBI_URL}
- Business Standard, Inventor of low-cost detergents, 4 Aug 2010: {F.BS_URL}
- C.K. Prahalad and Stuart L. Hart, The fortune at the bottom of the pyramid, strategy+business, 10 Jan 2002 (Wheel as Hindustan Lever's low-price answer): {F.SB_URL}
- Hindustan Unilever, Active Wheel brand page ("Launched in the 1980s"): {F.HUL_URL}
- INSEAD case, Hindustan Lever Limited: Levers for Change (Butler and Ghoshal), 18 Dec 2002: {F.INS_URL}

For education only. Not financial advice. Nirma, Surf, Wheel and Hindustan Unilever are named only to tell the story; no endorsement.
Visuals: drawn for this video (no photos, no logos).

#Nirma #BusinessStory #Marketing #IndianBusiness #FounderStory"""

LOC = {
    "es": (f"Nirma vs Surf: el detergente de {R}3 que retó a un gigante",
           f"En {F.YEAR_START}, Karsanbhai Patel, químico del gobierno de Gujarat, mezclaba detergente en casa en Ahmedabad "
           f"y lo vendía puerta a puerta en bicicleta por unas {R}3 el kilo, cuando Surf, de Hindustan Lever, costaba unas "
           f"{R}13: menos de un tercio del precio. Con amplia distribución y un jingle pegadizo, Nirma superó a Surf en los "
           "años 80, y el gigante respondió con su propio detergente barato, Wheel. Lección: bajo cada precio premium hay un "
           "mercado enorme. No es asesoramiento financiero."),
    "pt": (f"Nirma vs Surf: o detergente de {R}3 que enfrentou um gigante",
           f"Em {F.YEAR_START}, Karsanbhai Patel, químico do governo de Gujarat, misturava detergente em casa em Ahmedabad e "
           f"vendia de porta em porta de bicicleta por cerca de {R}3 o quilo, quando o Surf, da Hindustan Lever, custava cerca "
           f"de {R}13: menos de um terço do preço. Com ampla distribuição e um jingle marcante, a Nirma passou o Surf nos anos "
           "80, e a gigante respondeu com seu próprio detergente barato, o Wheel. Lição: abaixo de todo preço premium há um "
           "mercado enorme. Não é aconselhamento financeiro."),
    "hi": (f"Nirma vs Surf: {R}3 के डिटर्जेंट ने दिग्गज को कैसे दी टक्कर",
           f"{F.YEAR_START} में गुजरात सरकार के केमिस्ट Karsanbhai Patel अहमदाबाद में घर पर डिटर्जेंट बनाते और साइकिल पर "
           f"घर-घर जाकर लगभग {R}3 किलो बेचते थे, जब Hindustan Lever का Surf लगभग {R}13 का था: एक-तिहाई से भी कम दाम। "
           "बड़े वितरण और मशहूर जिंगल से Nirma 1980 के दशक में Surf से आगे निकल गया, और दिग्गज ने अपना सस्ता डिटर्जेंट "
           "Wheel उतारा। सीख: हर प्रीमियम दाम के नीचे एक बड़ा बाज़ार है। यह वित्तीय सलाह नहीं है।"),
    "id": (f"Nirma vs Surf: Deterjen {R}3 yang Menantang Raksasa",
           f"Tahun {F.YEAR_START}, Karsanbhai Patel, ahli kimia pemerintah Gujarat, meracik deterjen di rumahnya di Ahmedabad "
           f"dan menjualnya dari pintu ke pintu dengan sepeda seharga sekitar {R}3 per kilo, saat Surf milik Hindustan Lever "
           f"sekitar {R}13: kurang dari sepertiga harganya. Dengan distribusi luas dan jingle yang melekat, Nirma menyalip Surf "
           "pada 1980-an, lalu sang raksasa membalas dengan deterjen murahnya sendiri, Wheel. Pelajaran: di bawah setiap harga "
           "premium ada pasar yang besar. Bukan nasihat keuangan."),
    "de": (f"Nirma vs. Surf: Wie ein {R}3-Waschmittel einen Riesen forderte",
           f"{F.YEAR_START} mischte Karsanbhai Patel, Chemiker bei der Regierung von Gujarat, zu Hause in Ahmedabad Waschpulver "
           f"und verkaufte es mit dem Fahrrad von Tür zu Tür für etwa {R}3 pro Kilo, als Surf von Hindustan Lever etwa {R}13 "
           "kostete: weniger als ein Drittel des Preises. Mit breitem Vertrieb und einem Ohrwurm-Jingle zog Nirma in den "
           "1980ern an Surf vorbei, und der Riese antwortete mit einem eigenen billigen Waschmittel, Wheel. Lehre: Unter jedem "
           "Premiumpreis liegt ein riesiger Markt. Keine Finanzberatung."),
    "fr": (f"Nirma vs Surf : la lessive à {R}3 qui a défié un géant",
           f"En {F.YEAR_START}, Karsanbhai Patel, chimiste du gouvernement du Gujarat, mélangeait de la lessive chez lui à "
           f"Ahmedabad et la vendait au porte-à-porte à vélo pour environ {R}3 le kilo, quand Surf, de Hindustan Lever, coûtait "
           f"environ {R}13 : moins d'un tiers du prix. Grâce à une large distribution et à un jingle entêtant, Nirma a dépassé "
           "Surf dans les années 1980, et le géant a répondu avec sa propre lessive bon marché, Wheel. Leçon : sous chaque prix "
           "premium se cache un énorme marché. Ce n'est pas un conseil financier."),
}

meta = {
    "id": "163_nirma_vs_surf",
    "format": "short",
    "pillar": "founder",
    "speed": 1.0,
    "currency": "inr",
    "tail": 1.0,
    "title": TITLE,
    "description": DESC,
    "tags": ["nirma vs surf", "nirma story", "karsanbhai patel", "nirma founder", "nirma detergent", "surf detergent",
             "hindustan lever", "hindustan unilever", "wheel detergent", "nirma washing powder", "indian business story",
             "founder story", "underdog brand", "low price strategy", "pricing strategy", "bottom of the pyramid",
             "marketing case study", "business case study", "business lessons"],
    "localizations": {k: {"title": v[0], "summary": v[1]} for k, v in LOC.items()},
    "sources": [
        f"{F.BT_NAME}, {F.BT_DATE}: {F.BT_URL}",
        f"{F.TBI_NAME}, {F.TBI_DATE:%d %b %Y}: {F.TBI_URL}",
        f"{F.BS_NAME}, {F.BS_DATE:%d %b %Y}: {F.BS_URL} (403 to this machine; text confirmed via web-search excerpts)",
        f"{F.SB_NAME}, {F.SB_DATE:%d %b %Y}: {F.SB_URL}",
        f"{F.HUL_NAME} (no date; read on www-vercel.hul.co.in): {F.HUL_URL}",
        f"{F.INS_NAME}, {F.INS_DATE:%d %b %Y}: {F.INS_URL}",
    ],
    "thumbnail": {"big": f"{R}3 vs {R}13", "line": "How did a \u20b93 detergent take on a giant?", "color": "gold"},
    "music": "audio/score.wav (synthesised by make_score.py: a light plucked figure on the G major pentatonic, a round "
             "sine bass and, from the price section, a soft synthesised hand drum; a morning breeze and sparrow chirps; "
             "one-rupee coins clinking and a short original radio motif, all synthesised)",
    "air": "Thu 14 Jan 2027 22:30 IST (Thu 14 Jan 2027, 12:00 pm ET)",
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
    assert f"{R}3" in t and "Nirma" in t and "Surf" in t, k
    for num in (f"{R}3", f"{R}13", str(F.YEAR_START)):
        assert num in s, (k, num)
    assert "Karsanbhai Patel" in s and "Wheel" in s and "Hindustan Lever" in s, k
assert abs(F.SHARE_LO - 0.23) < 0.005 and abs(F.SHARE_HI - 0.27) < 0.005      # the 23% / 27% in the description
(HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
print("meta.json:", TITLE, len(TITLE), "| description", len(DESC.encode("utf-8")), "bytes |",
      {k: len(v[0]) for k, v in LOC.items()})
