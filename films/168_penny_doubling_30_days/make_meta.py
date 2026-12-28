"""Writes meta.json for 168 from facts.py and checks the limits (title <= 60 characters, localised titles <= 60,
description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/168_penny_doubling_30_days/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "A Penny Doubled for 30 Days: Only $5,243 on Day 20"
D = lambda d: f"{d.day} {d:%b %Y}"  # noqa: E731

DESC = f"""A penny doubled every day for 30 days grows to {F.D30_BIG}, but on day 20 it is only {F.D20_BIG}. Half of the final pile arrives on the very last day, and about 97% of it in the last five days: that is how compounding works.

The lesson: compounding pays the most at the end, so stopping early costs the most. Real money doesn't double daily: at an example rate of {F.RATE}% a year it doubles about every 10 years (the Rule of 72), so the biggest doublings come decades in.

The numbers (own calculation: day n = $0.01 x 2^(n-1)):
- Day 1: {F.usd(F.DAY1)}. Day 10: {F.D10_BIG} (512 pennies). Day 20: {F.D20_BIG}. Day 25: {F.READ[25][1]} (3.1% of day 30). Day 29: {F.READ[29][1]} (50%). Day 30: {F.D30_BIG}.
- Day 30 is 1,024 times day 20 (ten more doublings), shown as 1,024 dominoes, one domino = {F.D20_BIG}.
- Day 30 alone adds 50% of the final pile; days 26-30 add 96.9%; days 1-25 only 3.1%.
- Rule of 72: 72 / 7 = about 10.3 years to double at 7% a year (exact: 10.2 years).
- $10,000 at 7% a year, compounded yearly (illustration): {F.BAR_VAL[1]} after 10 years, {F.BAR_VAL[2]} after 20, {F.BAR_VAL[3]} after 30, {F.BAR_VAL[4]} after 40. The last 10 years add $73,622, almost half (49.2%). 7% is an example rate, not a promise: real returns vary and can be negative.

Sources:
- U.S. Securities and Exchange Commission, Investor.gov, "What is compound interest?" (Rule of 72; undated page, checked {D(F.AS_OF)}): {F.SEC_URL}
- Nebraska Department of Banking and Finance, "Doubling Your Money With the 'Rule of 72'" (undated page, checked {D(F.AS_OF)}): {F.NE_URL}
- The day-by-day amounts and the $10,000 example: own calculation.

For education only. Not financial advice.
Visuals: drawn for this video (no photos, no logos).

#CompoundInterest #RuleOf72 #MoneyMath #PersonalFinance #Investing"""

LOC = {
    "es": ("Un centavo duplicado 30 días: solo US$5.243 el día 20",
           "Un centavo duplicado cada día durante 30 días llega a US$5.368.709,12, pero el día 20 son solo US$5.242,88. "
           "La mitad llega el último día y cerca del 97% en los últimos cinco: así funciona el interés compuesto. El "
           "dinero real no se duplica cada día: al 7% anual (tasa de ejemplo, no una promesa) se duplica más o menos "
           "cada 10 años (regla del 72), así que las grandes duplicaciones llegan décadas después. La lección: el "
           "interés compuesto paga más al final, por eso parar pronto es lo que más cuesta. No es asesoramiento "
           "financiero."),
    "pt": ("Um centavo dobrado por 30 dias: só US$ 5.243 no dia 20",
           "Um centavo dobrado todo dia por 30 dias chega a US$ 5.368.709,12, mas no dia 20 são só US$ 5.242,88. "
           "Metade chega no último dia e cerca de 97% nos últimos cinco: é assim que os juros compostos funcionam. O "
           "dinheiro real não dobra todo dia: a 7% ao ano (taxa de exemplo, não uma promessa) ele dobra mais ou menos "
           "a cada 10 anos (regra do 72), então as grandes dobras vêm décadas depois. A lição: os juros compostos "
           "pagam mais no fim, por isso parar cedo é o que mais custa. Não é aconselhamento financeiro."),
    "hi": ("1 सेंट 30 दिन तक रोज़ दोगुना: दिन 20 पर सिर्फ़ $5,243",
           "1 सेंट को 30 दिन तक रोज़ दोगुना करें तो दिन 30 पर $5,368,709.12 बनते हैं, पर दिन 20 पर सिर्फ़ $5,242.88। "
           "आधा पैसा आख़िरी दिन आता है और लगभग 97% आख़िरी पाँच दिनों में: यही चक्रवृद्धि (कंपाउंडिंग) है। असली पैसा "
           "रोज़ दोगुना नहीं होता: 7% सालाना पर (सिर्फ़ उदाहरण, कोई वादा नहीं) वह लगभग हर 10 साल में दोगुना होता है "
           "(Rule of 72), इसलिए बड़ी बढ़त दशकों बाद आती है। सबक: कंपाउंडिंग सबसे ज़्यादा आख़िर में देती है, इसलिए "
           "जल्दी रुकना सबसे महँगा पड़ता है। यह वित्तीय सलाह नहीं है।"),
    "id": ("Satu Sen Dilipatgandakan 30 Hari: Hanya $5.243 di Hari 20",
           "Satu sen yang dilipatgandakan setiap hari selama 30 hari menjadi $5.368.709,12, tetapi di hari ke-20 hanya "
           "$5.242,88. Separuhnya datang di hari terakhir dan sekitar 97% di lima hari terakhir: begitulah bunga "
           "majemuk bekerja. Uang sungguhan tidak berlipat dua setiap hari: dengan 7% per tahun (contoh, bukan janji) "
           "uang berlipat dua kira-kira setiap 10 tahun (aturan 72), jadi lonjakan besar datang puluhan tahun kemudian. "
           "Pelajarannya: bunga majemuk paling besar di akhir, jadi berhenti terlalu cepat paling mahal. Bukan nasihat "
           "keuangan."),
    "de": ("Ein Cent 30 Tage lang verdoppelt: nur 5.243 $ an Tag 20",
           "Ein Cent, 30 Tage lang jeden Tag verdoppelt, wird zu 5.368.709,12 $, an Tag 20 sind es aber nur "
           "5.242,88 $. Die Hälfte kommt am letzten Tag dazu, rund 97 % in den letzten fünf Tagen: So wirkt der "
           "Zinseszins. Echtes Geld verdoppelt sich nicht täglich: Bei 7 % pro Jahr (ein Beispiel, kein Versprechen) "
           "verdoppelt es sich etwa alle 10 Jahre (72er-Regel), die großen Verdopplungen kommen also erst nach "
           "Jahrzehnten. Die Lehre: Der Zinseszins zahlt am Ende am meisten, darum kostet frühes Aufhören am meisten. "
           "Keine Finanzberatung."),
    "fr": ("Un centime doublé 30 jours : seulement 5 243 $ au jour 20",
           "Un centime doublé chaque jour pendant 30 jours atteint 5 368 709,12 $, mais au jour 20 il ne vaut que "
           "5 242,88 $. La moitié arrive le dernier jour, et environ 97 % pendant les cinq derniers jours : c'est ça, "
           "les intérêts composés. L'argent réel ne double pas chaque jour : à 7 % par an (un exemple, pas une "
           "promesse), il double environ tous les 10 ans (règle de 72), donc les grands doublements arrivent après des "
           "décennies. La leçon : les intérêts composés rapportent le plus à la fin, c'est pourquoi s'arrêter tôt coûte "
           "le plus cher. Ce n'est pas un conseil financier."),
}

TAGS = ["penny doubled every day for 30 days", "penny doubled for 30 days", "doubling penny", "penny doubled",
        "power of compounding", "compound interest", "compound interest explained", "rule of 72",
        "exponential growth", "money math", "5.37 million", "penny or a million dollars", "compounding",
        "personal finance", "investing basics", "long term investing"]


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
    meta = dict(id="168_penny_doubling_30_days", format="short", pillar="money_math", speed=1.0, currency="usd",
                title=TITLE, description=DESC, tags=TAGS,
                localizations={k: dict(title=t, summary=s) for k, (t, s) in LOC.items()},
                sources=[f"{F.SEC_NAME} (undated, checked {D(F.AS_OF)}): {F.SEC_URL}",
                         f"{F.NE_NAME} (undated, checked {D(F.AS_OF)}): {F.NE_URL}",
                         F.CALC_NAME],
                thumbnail=dict(big=F.D30_BIG, line="Why so little on day 20?", color="gold"),
                music="audio/score.wav (synthesised by make_score.py: hall air, a ball-bounce pulse, a marimba, the "
                      "dominoes' clatter, a riser, a warm low chord; nothing sampled)",
                air="Sat 16 Jan 2027 18:30 IST (Sat 16 Jan 2027, 8:00 am ET)",
                photos=[], thumb_t=thumb_t, thumb_cut=thumb_cut)
    (HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
    print("meta.json:", TITLE, len(TITLE), "chars; description", len(DESC.encode()), "bytes; thumb", thumb_t, thumb_cut)
    for k, (t, s) in LOC.items():
        print(f"  {k} {len(t):2d} {t}")


if __name__ == "__main__":
    main()
