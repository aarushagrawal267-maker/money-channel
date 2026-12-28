"""Writes meta.json for 170 from facts.py and checks the limits (title <= 60 characters, localised titles <= 60,
description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/170_meta_reality_labs_83b/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "How Much Has Meta Lost on the Metaverse? $83.6 Billion"
D = lambda d: f"{d:%b} {d.day}, {d.year}"  # noqa: E731
P = json.loads((HERE / "photos.json").read_text())["photos"][0]
B = lambda m: f"${m / 1000:.2f}B"  # noqa: E731

DESC = f"""How much has Meta lost on the metaverse? Meta's Reality Labs unit, which builds its virtual and augmented reality headsets, glasses and software, has reported an operating loss every year since 2020: about ${float(F.TOTAL_B):g} billion in total, ${float(F.LOSS25_B):g} billion of it in 2025 alone, on just ${float(F.REV25_B):g} billion of revenue. Yet Meta still made ${float(F.NET_B):g} billion of profit in 2025, because ads on Facebook, Instagram and WhatsApp pay for the bet.

The lesson: only a business with a cash machine can afford losses this size, year after year. Everyone else should test small first.

The numbers (Meta's own reports; on screen 1 block = $1 billion):
- Reality Labs operating loss: 2020 {B(F.RL_LOSS_M[2020])}, 2021 {B(F.RL_LOSS_M[2021])}, 2022 {B(F.RL_LOSS_M[2022])}, 2023 {B(F.RL_LOSS_M[2023])}, 2024 {B(F.RL_LOSS_M[2024])}, 2025 {B(F.RL_LOSS_M[2025])}. Sum 2020-2025: ${F.TOTAL_M / 1000:.3f}B, about ${float(F.TOTAL_B):g}B.
- Reality Labs revenue, 2025: {B(F.RL_REV_M[2025])}.
- Meta, 2025: revenue {B(F.REV_M)}, of which advertising {B(F.ADS_M)} ({float(F.ADS_PCT):g}%); net income {B(F.NET_M)}, after the Reality Labs loss.
- Facebook renamed itself Meta on {D(F.RENAME)}.
- Meta's outlook ({D(F.PUB25)}): Reality Labs operating losses in 2026 "{F.GUIDE_QUOTE}". Meta's 2026 results are due in late January 2027; every figure here is for 2025 or earlier.

Sources:
- Meta, "Meta Reports Fourth Quarter and Full Year 2025 Results", {D(F.PUB25)}: {F.R25_URL}
- Meta, "Meta Reports Fourth Quarter and Full Year 2024 Results", {D(F.PUB24)}: {F.R24_URL}
- Meta, "Meta Reports Fourth Quarter and Full Year 2023 Results; Initiates Quarterly Dividend", {D(F.PUB23)}: {F.R23_URL}
- Meta, "Meta Reports Fourth Quarter and Full Year 2022 Results", {D(F.PUB22)}: {F.R22_URL}
- Meta, "Meta Reports Fourth Quarter and Full Year 2021 Results", {D(F.PUB21)}: {F.R21_URL}
- Meta Newsroom, "Introducing Meta: A Social Technology Company", {D(F.RENAME)}: {F.NEWS_URL}

Photo: Facebook headquarters sign, 1 Hacker Way, Menlo Park, by {P["credit"]}, {P["license"]}, {P["source"]}. Everything else is drawn for this video; no logos are drawn, company and app names are typed only. Not affiliated with or endorsed by Meta.

Company figures as reported; no stock tips. For education only. Not financial advice.

#Meta #Metaverse #RealityLabs #BusinessExplained #Facebook"""

LOC = {
    "es": ("¿Cuánto ha perdido Meta en el metaverso? US$83.600 millones",
           "Reality Labs, la división de realidad virtual y aumentada de Meta, ha perdido dinero todos los años desde "
           "2020: unos US$83.600 millones en total, US$19.200 millones solo en 2025, con apenas US$2.200 millones de "
           "ingresos. Aun así, Meta ganó US$60.500 millones en 2025 gracias a la publicidad en Facebook, Instagram y "
           "WhatsApp. Lección: solo un negocio con una máquina de dinero puede permitirse algo así; los demás, a "
           "probar en pequeño. No es asesoramiento financiero."),
    "pt": ("Quanto a Meta perdeu no metaverso? US$ 83,6 bilhões",
           "A Reality Labs, divisão de realidade virtual e aumentada da Meta, perdeu dinheiro todos os anos desde "
           "2020: cerca de US$ 83,6 bilhões no total, US$ 19,2 bilhões só em 2025, com receita de apenas US$ 2,2 "
           "bilhões. Mesmo assim a Meta lucrou US$ 60,5 bilhões em 2025, graças aos anúncios no Facebook, Instagram "
           "e WhatsApp. Lição: só um negócio com uma máquina de dinheiro aguenta isso; os outros devem testar em "
           "pequeno. Não é aconselhamento financeiro."),
    "hi": ("मेटावर्स पर Meta ने कितना गँवाया? $83.6 अरब",
           "Meta की वर्चुअल और ऑगमेंटेड रियलिटी यूनिट Reality Labs को 2020 से हर साल घाटा हुआ है: कुल लगभग $83.6 अरब, "
           "जिसमें अकेले 2025 में $19.2 अरब, जबकि उस साल उसकी कमाई सिर्फ़ $2.2 अरब थी। फिर भी Meta ने 2025 में $60.5 अरब "
           "का मुनाफ़ा कमाया, क्योंकि Facebook, Instagram और WhatsApp के विज्ञापन यह दांव चुकाते हैं। सबक: इतना बड़ा "
           "घाटा सिर्फ़ वही झेल सकता है जिसके पास कमाई की मशीन हो; बाकी सब छोटे से शुरुआत करें। यह वित्तीय सलाह नहीं है।"),
    "id": ("Berapa Kerugian Meta di Metaverse? $83,6 Miliar",
           "Reality Labs, unit realitas virtual dan tertambah milik Meta, merugi setiap tahun sejak 2020: total sekitar "
           "$83,6 miliar, $19,2 miliar di 2025 saja, dengan pendapatan hanya $2,2 miliar. Meski begitu, Meta tetap "
           "untung $60,5 miliar di 2025 berkat iklan di Facebook, Instagram, dan WhatsApp. Pelajarannya: hanya bisnis "
           "dengan mesin uang yang sanggup menanggung kerugian sebesar ini; yang lain sebaiknya uji coba kecil dulu. "
           "Bukan nasihat keuangan."),
    "de": ("Wie viel hat Meta im Metaverse verloren? 83,6 Mrd. Dollar",
           "Reality Labs, Metas Sparte für virtuelle und erweiterte Realität, schreibt seit 2020 jedes Jahr Verluste: "
           "insgesamt rund 83,6 Mrd. US-Dollar, allein 2025 19,2 Mrd. bei nur 2,2 Mrd. Umsatz. Trotzdem verdiente Meta "
           "2025 60,5 Mrd. Dollar, weil Werbung auf Facebook, Instagram und WhatsApp die Wette bezahlt. Die Lehre: "
           "Nur ein Geschäft mit einer Geldmaschine kann sich das leisten; alle anderen sollten klein testen. Keine "
           "Finanzberatung."),
    "fr": ("Combien Meta a perdu dans le métavers ? 83,6 milliards $",
           "Reality Labs, la division de réalité virtuelle et augmentée de Meta, perd de l'argent chaque année depuis "
           "2020 : environ 83,6 milliards de dollars au total, dont 19,2 milliards rien qu'en 2025, pour seulement "
           "2,2 milliards de chiffre d'affaires. Meta a pourtant gagné 60,5 milliards en 2025 grâce à la publicité sur "
           "Facebook, Instagram et WhatsApp. La leçon : seule une entreprise avec une machine à cash peut se le "
           "permettre ; les autres doivent tester petit. Ce n'est pas un conseil financier."),
}

TAGS = ["how much has meta lost on the metaverse", "meta metaverse losses", "reality labs", "meta reality labs loss",
        "metaverse", "meta", "facebook meta", "reality labs 2025", "meta 2025 results", "how does meta make money",
        "meta ad revenue", "virtual reality business", "big tech losses", "business explained", "83.6 billion"]


def main():
    thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 1.6
    thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    assert len(TITLE) <= 60, len(TITLE)
    assert "#shorts" not in (TITLE + DESC).lower()
    assert len(DESC.encode()) < 5000, len(DESC.encode())
    assert "not financial advice" in DESC.lower()
    tags_line = DESC.strip().splitlines()[-1]
    assert 3 <= len(re.findall(r"#\w+", tags_line)) <= 5 and tags_line.startswith("#")
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        assert "83" in t and "Meta" in t, k
        assert "83" in s and "19" in s and "60" in s and any(x in s for x in ("2,2", "2.2", "2.200")), k
    meta = dict(id="170_meta_reality_labs_83b", format="short", pillar="business", speed=1.0, currency="usd",
                title=TITLE, description=DESC, tags=TAGS,
                localizations={k: dict(title=t, summary=s) for k, (t, s) in LOC.items()},
                sources=[f"{F.R25_NAME} ({D(F.PUB25)}): {F.R25_URL}", f"{F.R24_NAME} ({D(F.PUB24)}): {F.R24_URL}",
                         f"{F.R23_NAME} ({D(F.PUB23)}): {F.R23_URL}", f"{F.R22_NAME} ({D(F.PUB22)}): {F.R22_URL}",
                         f"{F.R21_NAME} ({D(F.PUB21)}): {F.R21_URL}", f"{F.NEWS_NAME} ({D(F.RENAME)}): {F.NEWS_URL}"],
                thumbnail=dict(big=F.HOOK_BIG + "B", line="How much has Meta lost on the metaverse?", color="gold"),
                music="audio/score.wav (synthesised by make_score.py: a workstation fan, a slow analog pad, a sine "
                      "sequencer, a glassy pip for every block placed, sub hits, a riser, warm chords; nothing "
                      "sampled)",
                air="Sun 17 Jan 2027 06:30 IST (Sat 16 Jan 2027, 8:00 pm ET)",
                photos=[dict(file=f"assets/photos/{P['asset']}.jpg", credit=P["credit"], license=P["license"],
                             source=P["source"])],
                thumb_t=thumb_t, thumb_cut=thumb_cut)
    (HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
    print("meta.json:", TITLE, len(TITLE), "chars; description", len(DESC.encode()), "bytes; thumb", thumb_t, thumb_cut)
    for k, (t, s) in LOC.items():
        print(f"  {k} {len(t):2d} {t}")


if __name__ == "__main__":
    main()
