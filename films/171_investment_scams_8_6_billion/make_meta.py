"""Writes meta.json for 171 from facts.py and checks the limits (title <= 60 characters, localised titles <= 60,
description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/171_investment_scams_8_6_billion/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Investment Scams: Americans Lost $8.6 Billion in 2025"
P = json.loads((HERE / "photos.json").read_text())["photos"][0]

DESC = f"""Investment scams were the costliest crime in the FBI's 2025 internet crime report: ${float(F.INV_B):g} billion in losses reported to the FBI's Internet Crime Complaint Center (IC3) in 2025, about {F.SHARE_PCT}% of all reported internet-crime losses, and ${float(F.CRYPTO_B):g} billion of it involved crypto. How the investment scam trap usually works: a friendly stranger online, an app that shows big "profits", then a fee and taxes to withdraw, and then the money is gone.

The lesson: if you can't withdraw it, it was never yours. Red flags: guaranteed high returns, pressure to act fast, being asked to pay in crypto or by gift card.

The numbers (FBI IC3 2025 report; on screen 1 square = $1 million):
- Investment fraud losses, 2025: ${F.INV_LOSS:,}, the largest crime type by losses.
- All losses reported to IC3, 2025: ${F.TOTAL_LOSS_M / 1000:.3f} billion from {F.COMPLAINTS:,} complaints; investment fraud was 41.4% of it ({F.SQ_INV:,} of {F.SQ_TOTAL:,} squares).
- Crypto investment fraud, 2025: about $7.2 billion ($7.228 billion from 61,559 complaints; {F.SQ_CRYPTO:,} squares).
- IC3 figures are losses as reported by the people who filed complaints. The FBI describes them as losses to Americans; complaints from outside the U.S. made up almost $1.6 billion of all 2025 losses (not split by crime type).

Sources:
- FBI Internet Crime Complaint Center, "2025 IC3 Annual Report", {F.IC3_PUB}: {F.IC3_URL}
- U.S. SEC, Investor.gov, "Red Flags of Investment Fraud Checklist", {F.SEC_PUB}: {F.SEC_URL}
- U.S. FTC, "What To Know About Cryptocurrency and Scams", {F.FTC_PUB}: {F.FTC_URL}

Document shown: page 8 of the FBI's 2025 IC3 Annual Report (U.S. government work, public domain). The phone, the app and the chat are drawn illustrations, not a real app; no company or app is shown. Not affiliated with or endorsed by the FBI.

For education only. Not financial advice.

#InvestmentScams #ScamAlert #FBI #CryptoScams #PersonalFinance"""

LOC = {
    "es": ("Estafas de inversión: US$8.600 millones perdidos en 2025",
           "Las estafas de inversión fueron el delito más costoso del informe del FBI: US$8.600 millones en pérdidas "
           "denunciadas en 2025, el 41% del total, y US$7.200 millones con cripto. El patrón: un desconocido amable, "
           "una app con grandes 'ganancias', luego una comisión e impuestos para retirar, y el dinero desaparece. "
           "Lección: si no puedes retirarlo, nunca fue tuyo. No es asesoramiento financiero."),
    "pt": ("Golpes de investimento: US$ 8,6 bilhões perdidos em 2025",
           "Golpes de investimento foram o crime mais caro do relatório do FBI: US$ 8,6 bilhões em perdas "
           "denunciadas em 2025, 41% do total, e US$ 7,2 bilhões com cripto. O padrão: um estranho simpático, um "
           "app com grandes 'lucros', depois uma taxa e impostos para sacar, e o dinheiro some. Lição: se você não "
           "consegue sacar, nunca foi seu. Não é aconselhamento financeiro."),
    "hi": ("निवेश घोटाले: 2025 में अमेरिकियों ने $8.6 अरब गँवाए",
           "FBI की रिपोर्ट में निवेश धोखाधड़ी सबसे महँगा अपराध रहा: 2025 में $8.6 अरब का नुकसान दर्ज हुआ, कुल नुकसान का "
           "41%, और इसमें $7.2 अरब क्रिप्टो से जुड़ा था। तरीका: ऑनलाइन एक दोस्ताना अजनबी, बड़ा 'मुनाफ़ा' दिखाने वाला "
           "ऐप, फिर पैसे निकालने पर फ़ीस और टैक्स, और फिर पैसा गायब। सबक: जो पैसा निकाल न सकें, वह कभी आपका था ही "
           "नहीं। यह वित्तीय सलाह नहीं है।"),
    "id": ("Penipuan Investasi: Warga AS Rugi $8,6 Miliar pada 2025",
           "Penipuan investasi adalah kejahatan termahal dalam laporan FBI: kerugian $8,6 miliar dilaporkan pada "
           "2025, 41% dari total, dan $7,2 miliar terkait kripto. Polanya: orang asing yang ramah, aplikasi dengan "
           "'untung' besar, lalu biaya dan pajak untuk menarik dana, lalu uangnya hilang. Pelajarannya: kalau tidak "
           "bisa ditarik, itu bukan uangmu. Bukan nasihat keuangan."),
    "de": ("Anlagebetrug: Amerikaner verloren 2025 8,6 Mrd. Dollar",
           "Anlagebetrug war das teuerste Delikt im FBI-Bericht: 8,6 Mrd. US-Dollar gemeldete Verluste im Jahr 2025, "
           "41 % aller Verluste, davon 7,2 Mrd. mit Krypto. Das Muster: ein freundlicher Fremder online, eine App mit "
           "großen 'Gewinnen', dann eine Gebühr und Steuern fürs Auszahlen, und das Geld ist weg. Die Lehre: Was du "
           "nicht abheben kannst, gehörte dir nie. Keine Finanzberatung."),
    "fr": ("Arnaques à l'investissement : 8,6 milliards $ perdus en 2025",
           "Les arnaques à l'investissement ont été le délit le plus coûteux du rapport du FBI : 8,6 milliards de "
           "dollars de pertes déclarées en 2025, 41 % du total, dont 7,2 milliards liés aux cryptos. Le schéma : un "
           "inconnu sympathique en ligne, une appli aux gros « gains », puis des frais et des taxes pour retirer, et "
           "l'argent disparaît. La leçon : si vous ne pouvez pas le retirer, il n'a jamais été à vous. Ce n'est pas "
           "un conseil financier."),
}

TAGS = ["investment scams", "investment fraud", "fbi internet crime report 2025", "ic3 report 2025",
        "crypto investment scam", "how investment scams work", "investment scam red flags", "fake trading app",
        "can't withdraw money scam", "withdrawal fee scam", "online scams", "scam warning signs",
        "fraud prevention", "personal finance", "8.6 billion"]


def main():
    thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 1.6
    thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    assert len(TITLE) <= 60, len(TITLE)
    assert "#shorts" not in (TITLE + DESC).lower()
    assert "pig butcher" not in (TITLE + DESC).lower()
    assert len(DESC.encode()) < 5000, len(DESC.encode())
    assert "not financial advice" in DESC.lower()
    tags_line = DESC.strip().splitlines()[-1]
    assert 3 <= len(re.findall(r"#\w+", tags_line)) <= 5 and tags_line.startswith("#")
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        assert any(x in t for x in ("8,6", "8.6", "8.600")) and ("$" in t or "Dollar" in t), k
        assert any(x in s for x in ("8,6", "8.6", "8.600")) and "41" in s and any(x in s for x in ("7,2", "7.2", "7.200")), k
    meta = dict(id="171_investment_scams_8_6_billion", format="short", pillar="financing_traps", speed=1.0,
                currency="usd", title=TITLE, description=DESC, tags=TAGS,
                localizations={k: dict(title=t, summary=s) for k, (t, s) in LOC.items()},
                sources=[f"{F.IC3_NAME} ({F.IC3_PUB}): {F.IC3_URL}", f"{F.SEC_NAME} ({F.SEC_PUB}): {F.SEC_URL}",
                         f"{F.FTC_NAME} ({F.FTC_PUB}): {F.FTC_URL}"],
                thumbnail=dict(big=F.HOOK_BIG + "B", line="How does the investment scam trap work?", color="gold"),
                music="audio/score.wav (synthesised by make_score.py: harbour water, a far-off bell buoy, a low "
                      "drone and dark pad, a muted plucked string, coin clinks, tick runs, flag snaps, a riser; "
                      "nothing sampled)",
                air="Sun 17 Jan 2027 18:30 IST (Sun 17 Jan 2027, 8:00 am ET)",
                photos=[dict(file=f"assets/photos/{P['asset']}.jpg", credit=P["credit"], license=P["license"],
                             source=P["source"])],
                thumb_t=thumb_t, thumb_cut=thumb_cut)
    (HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")
    print("meta.json:", TITLE, len(TITLE), "chars; description", len(DESC.encode()), "bytes; thumb", thumb_t, thumb_cut)
    for k, (t, s) in LOC.items():
        print(f"  {k} {len(t):2d} {t}")


if __name__ == "__main__":
    main()
