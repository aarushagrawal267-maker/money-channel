"""Writes meta.json for 169 from facts.py and checks the limits (title <= 60 characters, localised titles <= 60,
description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/169_sebi_fno_0_5_percent/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Do F&O Traders Make Money? Only 0.5% Profited 5 Years"
D = lambda d: f"{d.day} {d:%b %Y}"  # noqa: E731
R = F.RUPEE

DESC = f"""Do F&O traders make money? SEBI's August 2026 study of individual traders in India's equity futures and options found that of the {float(F.COHORT_LAKH):g} lakh traders who traded in all five years from FY22 to FY26, only {F.pct(F.WIN_ALL5_PCT)} made a profit in every year, while {F.pct(F.LOSS_ALL5_PCT)} lost money every single year. In FY26, {F.pct(F.LOSS_FY26_PCT)} of individual F&O traders lost money.

The lesson: before costs, derivatives trading is largely a zero-sum game, so one trader's loss is another's gain (SEBI: "{F.ZERO_SUM_QUOTE}"). Brokerage, STT, exchange fees and taxes, about {R}{F.inr(F.COSTS_CR)} crore a year for individual traders, push the total below zero.

The numbers (SEBI data on traders as a group):
- Traded in all five years FY22-FY26: {float(F.COHORT_LAKH):g} lakh traders. Profit in every year: {F.pct(F.WIN_ALL5_PCT)} (about {F.inr(F.WIN_TRADERS_ABOUT)} people). Loss in every year: {F.pct(F.LOSS_ALL5_PCT)}. Net loss over the five years: {F.pct(F.NET_LOSS5_PCT)}. Drawn as {F.inr(F.PAWNS)} pawns (1 pawn = {F.inr(F.PER_PAWN)} traders): {F.WIN_PAWNS} gold queens, {F.LOSS_PAWNS} toppled.
- FY22-FY24: individual traders' aggregate net losses exceeded {R}{float(F.LOSS_FY22_24_LAKH_CR):g} lakh crore; {F.LOSS_FY22_24_PCT}% of them lost money (after costs).
- FY26: {F.pct(F.LOSS_FY26_PCT)} of individual traders lost money ({F.pct(F.LOSS_FY26_GROSS_PCT)} even before costs); aggregate net loss {R}{F.inr(F.LOSS_FY26_CR)} crore.
- FY25-FY26: {F.pct(F.QTR_LOSS_PCT)} of {float(F.QTR_OBS_CR):g} crore trader-quarters were loss-making (about {F.QTR_LOSS_ROUND}%).
- About {F.CONT_PCT}% of traders who lost more than {R}{F.CONT_LOSS_LAKH} lakh in FY22-FY24 kept trading in FY25-FY26.
- Transaction costs paid by individual traders: about {R}{F.inr(F.COSTS_CR)} crore in each of FY25 and FY26. The -{R}{F.EX_AMT} / +{R}{F.EX_AMT} on screen is an example.

Sources:
- SEBI, "Trading Behaviour of Individual Traders in the Equity Derivatives Segment (FY25-FY26)", August 2026 (released {D(F.PUB26)}): {F.BEH_URL}
- SEBI, "Profitability of Individual Traders in the Equity Derivatives Segment (FY25-FY26)", August 2026 (released {D(F.PUB26)}): {F.PROF_URL}
- SEBI press release, "SEBI Studies Indicate Key Trends in Retail Participation, Trading Behaviour and Profitability in the Equity Derivatives", {D(F.PUB26)}: {F.PR26_URL}
- SEBI press release PR No. 22/2024, "Updated SEBI Study Reveals 93% of Individual Traders Incurred Losses in Equity F&O between FY22 and FY24", {D(F.PUB24)}: {F.PR24_URL}

Regulator data about traders as a group: no broker or person is named. For education only. Not financial advice, not a recommendation to buy or sell anything.
Visuals: drawn for this video (no photos, no logos).

#FnO #SEBI #OptionsTrading #StockMarketIndia #PersonalFinance"""

LOC = {
    "es": ("¿Ganan dinero los traders de F&O? Solo el 0,5% ganó 5 años",
           "El estudio de SEBI (agosto de 2026) sobre los traders individuales de futuros y opciones de India: de los "
           "13,25 lakh traders que operaron los cinco años FY22-FY26, solo el 0,5% ganó dinero todos los años y el "
           "65,6% perdió todos los años. Entre FY22 y FY24 perdieron más de ₹1,8 lakh crore; en FY26 perdió el 87,7%. "
           "El 85% de los trimestres terminó en pérdida, pero cerca del 88% de quienes habían perdido más de ₹10 lakh "
           "siguió operando. Antes de costes es un juego de suma cero; los costes (unos ₹25.000 crore al año) lo "
           "vuelven negativo. No es asesoramiento financiero."),
    "pt": ("Traders de F&O ganham dinheiro? Só 0,5% lucraram 5 anos",
           "O estudo da SEBI (agosto de 2026) sobre traders individuais de futuros e opções na Índia: dos 13,25 lakh "
           "traders que operaram nos cinco anos FY22-FY26, só 0,5% lucraram em todos os anos e 65,6% perderam em "
           "todos. De FY22 a FY24 perderam mais de ₹1,8 lakh crore; em FY26, 87,7% perderam. 85% dos trimestres "
           "deram prejuízo, mas cerca de 88% de quem havia perdido mais de ₹10 lakh continuou operando. Antes dos "
           "custos é um jogo de soma zero; os custos (cerca de ₹25.000 crore por ano) o deixam negativo. Não é "
           "aconselhamento financeiro."),
    "hi": ("क्या F&O ट्रेडर पैसा कमाते हैं? सिर्फ़ 0.5% को 5 साल मुनाफ़ा",
           "SEBI की अगस्त 2026 की स्टडी: FY22 से FY26 तक पाँचों साल ट्रेड करने वाले 13.25 लाख F&O ट्रेडरों में से "
           "सिर्फ़ 0.5% ने हर साल मुनाफ़ा कमाया, जबकि 65.6% को हर साल घाटा हुआ। FY22 से FY24 के बीच ट्रेडरों ने "
           "₹1.8 लाख करोड़ से ज़्यादा गँवाए; FY26 में 87.7% को घाटा हुआ। 85% तिमाहियाँ घाटे में रहीं, फिर भी ₹10 लाख "
           "से ज़्यादा गँवाने वाले लगभग 88% ट्रेडर ट्रेड करते रहे। लागत से पहले यह ज़ीरो-सम खेल है; लागत (लगभग "
           "₹25,000 करोड़ सालाना) इसे घाटे का बना देती है। यह वित्तीय सलाह नहीं है।"),
    "id": ("Apakah Trader F&O Untung? Hanya 0,5% Untung 5 Tahun",
           "Studi SEBI (Agustus 2026) tentang trader individu futures dan opsi di India: dari 13,25 lakh trader yang "
           "bertransaksi selama lima tahun FY22-FY26, hanya 0,5% yang untung setiap tahun, sementara 65,6% rugi setiap "
           "tahun. Pada FY22-FY24 mereka rugi lebih dari ₹1,8 lakh crore; pada FY26, 87,7% merugi. 85% kuartal "
           "berakhir rugi, tetapi sekitar 88% trader yang sudah rugi lebih dari ₹10 lakh terus bertransaksi. Sebelum "
           "biaya, ini permainan zero-sum; biaya (sekitar ₹25.000 crore per tahun) membuatnya negatif. Bukan nasihat "
           "keuangan."),
    "de": ("Verdienen F&O-Trader Geld? Nur 0,5 % 5 Jahre im Plus",
           "SEBI-Studie (August 2026) zu privaten Händlern von Futures und Optionen in Indien: Von 13,25 Lakh "
           "Tradern, die in allen fünf Jahren FY22-FY26 handelten, machten nur 0,5 % jedes Jahr Gewinn, 65,6 % jedes "
           "Jahr Verlust. Von FY22 bis FY24 verloren sie über ₹1,8 Lakh Crore; in FY26 verloren 87,7 %. 85 % der "
           "Quartale endeten im Minus, doch rund 88 % derer, die über ₹10 Lakh verloren hatten, handelten weiter. Vor "
           "Kosten ist es ein Nullsummenspiel; die Kosten (rund ₹25.000 Crore pro Jahr) machen es negativ. Keine "
           "Finanzberatung."),
    "fr": ("Les traders F&O gagnent-ils ? Seuls 0,5 % ont gagné 5 ans",
           "Étude de la SEBI (août 2026) sur les traders particuliers en futures et options en Inde : sur 13,25 lakh "
           "traders actifs les cinq années FY22-FY26, seuls 0,5 % ont gagné de l'argent chaque année et 65,6 % en ont "
           "perdu chaque année. De FY22 à FY24, ils ont perdu plus de ₹1,8 lakh crore ; en FY26, 87,7 % ont perdu. "
           "85 % des trimestres ont fini en perte, mais environ 88 % de ceux qui avaient perdu plus de ₹10 lakh ont "
           "continué. Avant frais, c'est un jeu à somme nulle ; les frais (environ ₹25 000 crore par an) le rendent "
           "négatif. Ce n'est pas un conseil financier."),
}

TAGS = ["do f&o traders make money", "f&o traders", "sebi f&o study", "sebi study 2026", "f&o losses",
        "futures and options india", "options trading india", "equity derivatives", "retail traders losses",
        "sebi report f&o", "zero sum game", "nifty options", "stock market india", "trading losses",
        "personal finance india", "0.5% traders"]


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
        assert "0,5" in t or "0.5" in t, k
    meta = dict(id="169_sebi_fno_0_5_percent", format="short", pillar="markets", speed=1.0, currency="inr",
                title=TITLE, description=DESC, tags=TAGS,
                localizations={k: dict(title=t, summary=s) for k, (t, s) in LOC.items()},
                sources=[f"{F.BEH_NAME} (released {D(F.PUB26)}): {F.BEH_URL}",
                         f"{F.PROF_NAME} (released {D(F.PUB26)}): {F.PROF_URL}",
                         f"{F.PR26_NAME} ({D(F.PUB26)}): {F.PR26_URL}",
                         f"{F.PR24_NAME} ({D(F.PUB24)}): {F.PR24_URL}"],
                thumbnail=dict(big=F.HOOK_BIG, line="Do F&O traders make money?", color="gold"),
                music="audio/score.wav (synthesised by make_score.py: hall air and lamp hum, a wooden tick-tock, a felt "
                      "piano, the pawns' clicks and clatter, five glass chimes, a riser, warm low chords; nothing "
                      "sampled)",
                air="Sat 16 Jan 2027 22:30 IST (Sat 16 Jan 2027, 12:00 pm ET)",
                photos=[], thumb_t=thumb_t, thumb_cut=thumb_cut)
    (HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
    print("meta.json:", TITLE, len(TITLE), "chars; description", len(DESC.encode()), "bytes; thumb", thumb_t, thumb_cut)
    for k, (t, s) in LOC.items():
        print(f"  {k} {len(t):2d} {t}")


if __name__ == "__main__":
    main()
