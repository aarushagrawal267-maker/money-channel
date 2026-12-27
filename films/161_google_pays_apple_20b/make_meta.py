"""Writes meta.json for 161 from facts.py and checks the limits (title <= 60 characters, localised titles <= 60,
description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice', no 'monopoly' or
'illegal' in the title or the thumbnail line).

    python3 films/161_google_pays_apple_20b/make_meta.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Why Google Paid Apple $20 Billion in One Year"

DESC = f"""Why does Google pay Apple? To be the default search engine in Safari on the iPhone: Google shares the ad revenue from those searches with Apple, and a US federal court put Google's 2022 payment to Apple at an estimated $20 billion, about ${F.PER_SEC_SAY} every second. It is worth that much because people rarely change a default: in 2020 only {F.RIVAL_TXT} of searches on iPhones went to a rival search engine.

In August 2024 Judge Amit P. Mehta of the US District Court for the District of Columbia ruled that Google broke antitrust law through its exclusive default-search deals, Apple's included. Google disagrees and has appealed; its appeal brief says it "{F.GOOGLE_QUOTE}". The appeal was still pending in December 2026; the US government has cross-appealed, asking for a ban on these payments. The court's final judgment of December 2025 still lets Google pay Apple for the default, as long as the deal is not exclusive (Apple may promote rivals) and lasts one year at most.

The lesson: defaults are worth billions to whoever sets them, so check yours (your search engine, auto-renewals, app permissions).

The numbers:
- $20 billion: the court's estimate of Google's 2022 revenue-share payment to Apple (worldwide queries). The ruling blacks out the percentage of ad revenue Google pays.
- $20,000,000,000 / (365 days x 86,400 seconds) = about ${F.PER_SEC_SAY} a second (2022 average). The tube meter in the video counts at that rate.
- {F.RIVAL_TXT} of searches on iPhones went to a rival search engine in 2020 (court finding). In the video, 1 lamp = 1 search: {F.LAMPS_GOOGLE} of 1,000 lamps amber (Google), {F.LAMPS_RIVAL} white (a rival).

Sources:
- Memorandum Opinion, United States v. Google LLC, No. 1:20-cv-03010 (APM), US District Court for the District of Columbia, 5 Aug 2024 (finding 299: "an estimated $20 billion (worldwide queries)"; p. 213: 5.1% in 2020; conclusion, p. 276): {F.OP_URL}
- Final Judgment, United States v. Google LLC, 5 Dec 2025 (section IV.M: Apple deals must expire after one year and let Apple promote rivals): {F.FJ_URL}
- Bloomberg (Leah Nylen) via Yahoo Finance, "Google Payments to Apple Reached $20 Billion in 2022, Cue Says", updated 2 May 2024: {F.BBG_URL}
- 9to5Mac, 5 Aug 2024 (the ruling; Google: "we plan to appeal"): {F.M9_24_URL}
- 9to5Mac, 2 Sep 2025 (the remedies ruling keeps non-exclusive payments): {F.M9_25_URL}
- MacRumors, 22 May 2026 (Google's appeal brief: "{F.GOOGLE_QUOTE}"): {F.MR_URL}
- Brief for the United States, D.C. Circuit Nos. 26-5023, 26-5047, 26-5049, 21 Oct 2026 ("oral argument not yet scheduled"; the cross-appeal asks for a payment ban): {F.DOJ_BRIEF_URL}

For education only. Not financial advice. Company names are used only to describe the court case; no endorsement.
Visuals: drawn for this video (no photos, no logos). The court's sentence shown on paper is a recreation typed from the opinion.

#Google #Apple #Antitrust #Business #PersonalFinance"""

LOC = {
    "es": ("¿Por qué Google pagó a Apple US$20.000 millones en un año?",
           "Google paga a Apple para ser el buscador predeterminado de Safari en el iPhone: comparte con Apple los "
           "ingresos publicitarios de esas búsquedas. Un tribunal federal de EE. UU. estimó el pago de 2022 en "
           "US$20.000 millones, unos US$634 por segundo, porque casi nadie cambia la opción predeterminada: en 2020 "
           "solo el 5,1% de las búsquedas en iPhone fue a un rival. En 2024 el juez Amit P. Mehta falló que los "
           "acuerdos exclusivos violaron la ley antimonopolio; Google ha apelado. La sentencia de 2025 permite los "
           "pagos si no son exclusivos. Lección: revisa tus opciones predeterminadas. No es asesoramiento financiero."),
    "pt": ("Por que o Google pagou US$ 20 bilhões à Apple em um ano?",
           "O Google paga a Apple para ser o buscador padrão do Safari no iPhone: divide com a Apple a receita de "
           "anúncios dessas buscas. Um tribunal federal dos EUA estimou o pagamento de 2022 em US$ 20 bilhões, cerca "
           "de US$ 634 por segundo, porque quase ninguém muda o padrão: em 2020 só 5,1% das buscas no iPhone foram "
           "para um rival. Em 2024 o juiz Amit P. Mehta decidiu que os acordos exclusivos violaram a lei antitruste; "
           "o Google recorreu. A sentença de 2025 permite os pagamentos se não forem exclusivos. Lição: confira os "
           "seus padrões. Não é aconselhamento financeiro."),
    "hi": ("Google ने Apple को एक साल में $20 अरब क्यों दिए?",
           "Google, iPhone के Safari में डिफ़ॉल्ट सर्च इंजन बने रहने के लिए Apple को पैसे देता है: इन सर्च से होने "
           "वाली विज्ञापन कमाई का हिस्सा। अमेरिका की एक संघीय अदालत ने 2022 का भुगतान अनुमानित $20 अरब बताया, यानी "
           "लगभग $634 प्रति सेकंड, क्योंकि लोग डिफ़ॉल्ट शायद ही बदलते हैं: 2020 में iPhone की सिर्फ़ 5.1% सर्च किसी "
           "प्रतिद्वंद्वी के पास गईं। 2024 में जज Amit P. Mehta ने फ़ैसला दिया कि ये एक्सक्लूसिव सौदे एंटीट्रस्ट "
           "क़ानून के ख़िलाफ़ थे; Google ने अपील की है। 2025 के फ़ैसले में भुगतान की अनुमति है, अगर सौदा एक्सक्लूसिव "
           "न हो। सीख: अपनी डिफ़ॉल्ट सेटिंग्स जाँचें। यह वित्तीय सलाह नहीं है।"),
    "id": ("Kenapa Google Membayar Apple $20 Miliar dalam Setahun?",
           "Google membayar Apple agar menjadi mesin pencari bawaan di Safari pada iPhone: Google berbagi pendapatan "
           "iklan dari pencarian itu dengan Apple. Pengadilan federal AS memperkirakan pembayaran tahun 2022 sebesar "
           "$20 miliar, sekitar $634 per detik, karena orang jarang mengubah pengaturan bawaan: pada 2020 hanya 5,1% "
           "pencarian di iPhone pergi ke pesaing. Pada 2024 hakim Amit P. Mehta memutuskan kesepakatan eksklusif itu "
           "melanggar hukum antimonopoli; Google mengajukan banding. Putusan 2025 tetap mengizinkan pembayaran asalkan "
           "tidak eksklusif. Pelajaran: periksa pengaturan bawaan Anda. Bukan nasihat keuangan."),
    "de": ("Warum Google Apple 20 Mrd. Dollar in einem Jahr zahlte",
           "Google zahlt Apple dafür, die Standardsuchmaschine in Safari auf dem iPhone zu sein: Apple bekommt einen "
           "Anteil an den Werbeeinnahmen dieser Suchen. Ein US-Bundesgericht schätzte die Zahlung für 2022 auf 20 "
           "Milliarden Dollar, etwa 634 Dollar pro Sekunde, denn kaum jemand ändert eine Voreinstellung: 2020 gingen "
           "nur 5,1 % der Suchen auf iPhones an einen Konkurrenten. 2024 entschied Richter Amit P. Mehta, dass die "
           "exklusiven Deals gegen das Kartellrecht verstießen; Google hat Berufung eingelegt. Das Urteil von 2025 "
           "erlaubt die Zahlungen, solange sie nicht exklusiv sind. Lehre: Prüfe deine Voreinstellungen. Keine "
           "Finanzberatung."),
    "fr": ("Pourquoi Google a payé 20 milliards $ à Apple en un an",
           "Google paie Apple pour être le moteur de recherche par défaut de Safari sur l'iPhone : il partage avec "
           "Apple les revenus publicitaires de ces recherches. Un tribunal fédéral américain a estimé le paiement de "
           "2022 à 20 milliards de dollars, environ 634 $ par seconde, car presque personne ne change un réglage par "
           "défaut : en 2020, seules 5,1 % des recherches sur iPhone sont allées à un concurrent. En 2024, le juge "
           "Amit P. Mehta a jugé que ces accords exclusifs violaient le droit antitrust ; Google a fait appel. Le "
           "jugement de 2025 autorise les paiements s'ils ne sont pas exclusifs. Leçon : vérifiez vos réglages par "
           "défaut. Ce n'est pas un conseil financier."),
}

meta = {
    "id": "161_google_pays_apple_20b",
    "format": "short",
    "pillar": "business",
    "speed": 1.0,
    "currency": "usd",
    "tail": 1.0,
    "title": TITLE,
    "description": DESC,
    "tags": ["why does google pay apple", "google pays apple", "google apple deal", "google apple 20 billion",
             "default search engine", "safari default search engine", "google antitrust", "google antitrust ruling",
             "judge mehta", "google appeal", "us v google", "search engine deal", "default settings",
             "power of defaults", "big tech", "business explained", "personal finance"],
    "localizations": {k: {"title": v[0], "summary": v[1]} for k, v in LOC.items()},
    "sources": [
        f"{F.OP_NAME}, {F.OP_DATE:%d %b %Y}: {F.OP_URL}",
        f"{F.FJ_NAME}, {F.FJ_DATE:%d %b %Y}: {F.FJ_URL}",
        f"{F.BBG_NAME}, updated {F.BBG_DATE:%d %b %Y}: {F.BBG_URL}",
        f"{F.M9_24_NAME}, {F.M9_24_DATE:%d %b %Y}: {F.M9_24_URL}",
        f"{F.M9_25_NAME}, {F.M9_25_DATE:%d %b %Y}: {F.M9_25_URL}",
        f"{F.MR_NAME}, {F.MR_DATE:%d %b %Y}: {F.MR_URL}",
        f"{F.DOJ_BRIEF_NAME}, {F.DOJ_BRIEF_DATE:%d %b %Y}: {F.DOJ_BRIEF_URL}",
    ],
    "thumbnail": {"big": "$20 BILLION", "line": "Why did Google pay Apple?", "color": "gold"},
    "music": "audio/score.wav (synthesised by make_score.py: a warm bass pulse, a soft FM bell chord on each bar and "
             "a light relay clatter in D minor; the exchange's transformer hum; a small ignition crackle when a "
             "figure strikes in the nixie tubes and a relay clatter when a cord seats or a key flips)",
    "air": "Thu 14 Jan 2027 06:30 IST (Wed 13 Jan 2027, 8:00 pm ET)",
    "photos": [],
    "thumb_t": 0.0,
    "thumb_cut": 1.0,
}

assert len(TITLE) <= 60, len(TITLE)
for bad in ("monopol", "illegal"):
    assert bad not in TITLE.lower() and bad not in json.dumps(meta["thumbnail"]).lower()
for k, v in meta["localizations"].items():
    assert len(v["title"]) <= 60, (k, len(v["title"]), v["title"])
    assert "20" in v["title"] and ("$" in v["title"] or "Dollar" in v["title"]), (k, v["title"])
    s = v["summary"].replace(",", ".")
    for num in ("20", "634", "5.1", "2022", "2020", "2024", "2025"):
        assert num in s, (k, num)
    for nm in ("Google", "Apple", "Safari", "iPhone", "Amit P. Mehta"):
        assert nm in v["summary"], (k, nm)
nb = len(DESC.encode("utf-8"))
assert nb < 5000, nb
last = DESC.strip().splitlines()[-1]
assert last.startswith("#") and 3 <= last.count("#") <= 5, last
assert "#shorts" not in (TITLE + DESC).lower()
assert "not financial advice" in DESC.lower()
for fig in ("$20 billion", f"${F.PER_SEC_SAY}", F.RIVAL_TXT, "2022", "2020", "2024", "2025"):
    assert fig in DESC, fig
(HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
print("meta.json:", TITLE, f"({len(TITLE)} chars), description {nb} bytes")
for k, v in meta["localizations"].items():
    print(f"  {k} {len(v['title']):2d} {v['title']}")
