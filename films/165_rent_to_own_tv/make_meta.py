"""Writes meta.json for 165 from facts.py and checks the limits (title <= 60 characters, localised titles <= 60,
description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/165_rent_to_own_tv/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Is Rent-to-Own Worth It? A $300 TV for $832"
D = lambda d: f"{d.day} {d:%b %Y}"  # noqa: E731

DESC = f"""Is rent-to-own worth it? Rent-to-own lets you take a TV home today for a weekly payment, usually with no credit check. In the Congressional Research Service's example, a {F.TV_INCH}-inch TV with a ${F.RETAIL} retail price cost ${F.WEEKLY} a week for {F.WEEKS} weeks: ${F.TOTAL} in total, about {F.APR_PCT}% APR. The FTC told Congress that rent-to-own prices can be two to three times retail.

The lesson: the lease runs week to week, so you can hand the TV back, but pay until it's yours and you pay ${F.EXTRA} more than the store price. Saving the same ${F.WEEKLY} a week buys the TV outright in {F.SAVE_WEEKS} weeks.

The numbers:
- ${F.WEEKLY} x {F.WEEKS} weeks = ${F.TOTAL}; ${F.TOTAL} - ${F.RETAIL} = ${F.EXTRA}; ${F.TOTAL} / ${F.RETAIL} = {F.MULT_TXT}x the retail price.
- About {F.APR_PCT}% APR (CRS). Re-computed: {F.WEEKS} weekly payments of ${F.WEEKLY} against a ${F.RETAIL} cash price, the first a week after delivery, = {F.APR_CALC:.1f}% APR ({F.APR_DUE:.0f}% if the first ${F.WEEKLY} is paid at delivery).
- {F.SAVE_WEEKS} x ${F.WEEKLY} = ${F.SAVED}, enough for the ${F.RETAIL} TV (18 weeks = $288 is not).
- The example's prices come from {F.HEARING_DATE.year} House testimony quoted in the CRS report (updated {F.CRS_DATE.year}); today's prices differ. Rent-to-own prices usually include delivery, setup and repairs, and you can return the item and stop paying (CRS). Consumer Reports ({D(F.CR_DATE)}) found deals equal to interest rates as high as {F.CR_PCT}%.
- In the video, 52 slips stand for the 52 weekly payments (an illustration); the store cards are generic.

Sources:
- Congressional Research Service, "Consumer Rental-Purchase (Rent-to-Own) Agreements", {F.CRS_ID} (Pauline Smale), updated {D(F.CRS_DATE)}: {F.CRS_URL}
- Prepared Statement of the Federal Trade Commission on Rent-to-Own Transactions, House Financial Services Subcommittee on Financial Institutions and Consumer Credit, {D(F.FTC_DATE)}: {F.FTC_URL} (hearing record: {F.FTC_RECORD_URL})
- Consumer Reports, "Rent-to-own services can have equivalent interest rates as high as 311 percent", {D(F.CR_DATE)}: {F.CR_URL}

No store or company is named or recommended. For education only. Not financial advice.
Visuals: drawn for this video (no photos, no logos).

#RentToOwn #PersonalFinance #MoneyTips #Budgeting #Debt"""

LOC = {
    "es": ("¿Conviene alquilar con opción a compra? Un TV de $300: $832",
           "Con el alquiler con opción a compra (rent-to-own) te llevas un televisor hoy, sin revisión de crédito, "
           "pagando cada semana. En el ejemplo del Servicio de Investigación del Congreso de EE. UU., un TV de 19 "
           "pulgadas de $300 costaba $16 a la semana durante 52 semanas: $832 en total, una TAE de cerca del 254%. La "
           "FTC dijo al Congreso que estos precios pueden ser de dos a tres veces el precio de tienda. Ahorrando los "
           "mismos $16 a la semana, lo compras al contado en 19 semanas. No es asesoramiento financiero."),
    "pt": ("Rent-to-own vale a pena? Uma TV de US$ 300 por US$ 832",
           "No aluguel com opção de compra (rent-to-own), você leva a TV hoje, sem consulta de crédito, pagando por "
           "semana. No exemplo do Serviço de Pesquisa do Congresso dos EUA, uma TV de 19 polegadas de US$ 300 custava "
           "US$ 16 por semana durante 52 semanas: US$ 832 no total, cerca de 254% ao ano. A FTC disse ao Congresso que "
           "esses preços podem ser de duas a três vezes o preço de loja. Guardando os mesmos US$ 16 por semana, você "
           "compra à vista em 19 semanas. Não é aconselhamento financeiro."),
    "hi": ("क्या रेंट-टू-ओन फ़ायदेमंद है? $300 का TV $832 में",
           "रेंट-टू-ओन में आप बिना क्रेडिट चेक के TV आज घर ले जाते हैं और हर हफ़्ते किस्त भरते हैं। अमेरिकी कांग्रेस की "
           "रिसर्च सर्विस (CRS) के उदाहरण में $300 का 19-इंच TV $16 प्रति हफ़्ते, 52 हफ़्तों तक: कुल $832, यानी "
           "लगभग 254% सालाना ब्याज (APR)। FTC ने कांग्रेस को बताया कि रेंट-टू-ओन की कीमत दुकान की कीमत की दो से तीन गुना "
           "हो सकती है। वही $16 हर हफ़्ते बचाएँ तो 19 हफ़्तों में TV नकद ख़रीद सकते हैं। यह वित्तीय सलाह नहीं है।"),
    "id": ("Apakah Sewa-Beli Layak? TV $300 Jadi $832",
           "Dengan sewa-beli (rent-to-own), TV bisa dibawa pulang hari ini tanpa cek kredit, dibayar mingguan. Dalam "
           "contoh Congressional Research Service AS, TV 19 inci seharga $300 dicicil $16 per minggu selama 52 minggu: "
           "total $832, sekitar 254% per tahun (APR). FTC mengatakan kepada Kongres bahwa harga sewa-beli bisa dua "
           "sampai tiga kali harga toko. Menabung $16 yang sama tiap minggu, TV itu bisa dibeli tunai dalam 19 "
           "minggu. Bukan nasihat keuangan."),
    "de": ("Lohnt sich Mietkauf? Ein 300-$-Fernseher für 832 $",
           "Beim Mietkauf (Rent-to-own) nimmt man den Fernseher sofort mit, ohne Bonitätsprüfung, und zahlt "
           "wöchentlich. Im Beispiel des Congressional Research Service kostete ein 19-Zoll-Fernseher für 300 $ "
           "16 $ pro Woche, 52 Wochen lang: 832 $ insgesamt, rund 254 % effektiver Jahreszins. Die FTC sagte dem "
           "Kongress, Mietkaufpreise könnten das Zwei- bis Dreifache des Ladenpreises betragen. Wer dieselben 16 $ "
           "pro Woche spart, kauft ihn nach 19 Wochen bar. Keine Finanzberatung."),
    "fr": ("Location-vente : une télé de 300 $ payée 832 $",
           "Avec la location-vente (rent-to-own), on repart avec la télé le jour même, sans vérification de crédit, "
           "en payant chaque semaine. Dans l'exemple du Congressional Research Service, une télé de 19 pouces à "
           "300 $ coûtait 16 $ par semaine pendant 52 semaines : 832 $ au total, environ 254 % de taux annuel. La FTC "
           "a dit au Congrès que ces prix peuvent atteindre deux à trois fois le prix en magasin. En épargnant les "
           "mêmes 16 $ par semaine, on l'achète comptant en 19 semaines. Ce n'est pas un conseil financier."),
}

TAGS = ["rent to own", "rent-to-own", "is rent to own worth it", "rent to own tv", "rent to own explained",
        "rental purchase", "rent to own apr", "rent to own vs saving", "financing traps", "weekly payments",
        "no credit check", "consumer finance", "personal finance", "money tips", "budgeting", "save money"]

SOURCES = [
    f"Congressional Research Service, \"Consumer Rental-Purchase (Rent-to-Own) Agreements\", {F.CRS_ID} (Pauline Smale), "
    f"updated {D(F.CRS_DATE)}: {F.CRS_URL}",
    f"Prepared Statement of the Federal Trade Commission on Rent-to-Own Transactions, House Financial Services "
    f"Subcommittee on Financial Institutions and Consumer Credit, {D(F.FTC_DATE)}: {F.FTC_URL} (hearing record "
    f"{F.FTC_RECORD_URL}; the lead's address {F.FTC_URL_LEAD} answers 404)",
    f"{F.CR_NAME}, {D(F.CR_DATE)}: {F.CR_URL}",
]


def main():
    tt = float(sys.argv[1]) if len(sys.argv) > 1 else 0.0
    tc = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    assert len(TITLE) <= 60 and "#shorts" not in TITLE.lower()
    b = len(DESC.encode("utf-8"))
    assert b < 5000, b
    last = DESC.strip().split("\n")[-1]
    tags = re.findall(r"#\w+", last)
    assert 3 <= len(tags) <= 5 and last.strip() == " ".join(tags), last
    assert "Not financial advice" in DESC and "#shorts" not in DESC.lower()
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        assert "832" in t and "300" in t, k
        assert all(n in s for n in ("832", "300", "16", "52", "254", "19")), k
    meta = {
        "id": "165_rent_to_own_tv", "format": "short", "pillar": "financing_traps", "speed": 1.0, "currency": "usd",
        "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": SOURCES,
        "thumbnail": {"big": f"${F.TOTAL}", "line": f"for a ${F.RETAIL} TV. Is rent-to-own worth it?", "color": "gold"},
        "music": "audio/score.wav (synthesised by make_score.py: two-operator FM electric piano in A minor, a sine bass, "
                 "a muted kick and brushed hat, the TV's mains hum and static, paper flicks and a low swell; nothing "
                 "sampled)",
        "air": "Fri 15 Jan 2027 18:30 IST (Fri 15 Jan 2027, 8:00 am ET)",
        "photos": [],
        "thumb_t": tt,
        "thumb_cut": tc,
    }
    (HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
    print("meta.json:", TITLE, len(TITLE), "| description", b, "bytes |", " ".join(tags), "| thumb", tt, tc)
    for k, (t, s) in LOC.items():
        print(f"  {k} {len(t):2d} {t}")


if __name__ == "__main__":
    main()
