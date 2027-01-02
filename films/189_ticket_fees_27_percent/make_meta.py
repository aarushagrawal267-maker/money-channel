"""Writes meta.json and credits.md for 189 from facts.py and checks the limits (title <= 60 characters, localised
titles <= 60, description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice', no ticket
company named, the 27% / 31% dated to GAO's 2018 sample, the rule not called a ban on fees).

    python3 films/189_ticket_fees_27_percent/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Why Are Ticket Fees So High? A GAO Study Found 27%"
P27, P31, P40 = F.pct(F.PRIMARY_FEE_PCT), F.pct(F.RESALE_FEE_PCT), F.pct(F.WHITE_LABEL_OVER_PCT)
T100, T127 = F.usd(F.EX_TICKET), F.usd(F.EX_TOTAL)

DESC = f"""Why are ticket fees so high? In a 2018 study of US online ticket sales, the Government Accountability Office (GAO) found that fees averaged {P27} of the ticket's price at original ticket sellers and {P31} on resale sites, in its own sample of concert, theater and sporting events (data from 2017-18). Some resale sites charged more than {P40}, and some showed the fees only after buyers entered payment details.

The lesson: compare the all-in price at checkout, not the first price you see. Since May 12, 2025, a Federal Trade Commission rule requires sellers of live-event tickets to show the total price up front, more prominently than other pricing information. The rule does not ban fees, and the total may still leave out government charges, shipping and optional extras.

The numbers:
- GAO, in its words: "primary and secondary market ticketing companies charged total fees averaging 27 percent and 31 percent, respectively, of the ticket's price" (a nongeneralizable sample, data collected June 2017 to January 2018). These are not today's fees.
- White-label resale sites (often paid search ads for a venue or event) charged fees "sometimes in excess of 40 percent of the ticket price". Three of the 11 resale sites GAO reviewed showed fees only after payment information was entered.
- Venues usually have an exclusive contract with one ticketing company, and the two usually share the fee revenue (sometimes the venue gets most of it).
- Example (ours, not GAO's): {P27} on a {T100} ticket makes {T127}. On screen every ticket is 100% of its price and each pink fee stub is drawn to the same scale.

Sources:
- {F.GAO_NAME}, {F.GAO_PUB}: {F.GAO_URL}
- {F.FTC_PR_NAME}, press release, {F.FTC_PR_PUB}: {F.FTC_PR_URL}
- {F.FR_NAME}, {F.FR_PUB}: {F.FR_URL}

US rules only. Everything on screen (the wall, the posters, the tickets) is drawn for this video; no ticket company, venue or band is shown.

For education only. Not financial advice.

#TicketFees #ConcertTickets #JunkFees #MoneyTips #PersonalFinance"""

TAGS = ["ticket fees", "why are ticket fees so high", "concert ticket fees", "ticket service fees", "hidden fees",
        "junk fees", "FTC junk fee rule", "all-in pricing", "ticket prices", "resale tickets", "GAO ticket report",
        "event tickets", "drip pricing", "personal finance", "money tips"]

LOC = {
    "es": ("\u00bfPor qu\u00e9 son tan altos los cargos de boletos? 27% (GAO)",
           "\u00bfPor qu\u00e9 son tan altos los cargos por boletos? En un estudio de 2018 sobre la venta de boletos en "
           "EE. UU., la Oficina de Rendici\u00f3n de Cuentas del Gobierno (GAO) hall\u00f3 que los cargos promediaban el "
           "27% del precio del boleto en los vendedores originales y el 31% en sitios de reventa, en su propia muestra "
           "(datos de 2017-18). Algunos sitios de reventa cobraban m\u00e1s del 40% y algunos mostraban los cargos solo "
           "despu\u00e9s de ingresar los datos de pago. Ejemplo: 27% sobre un boleto de $100 da $127. Desde el 12 de mayo "
           "de 2025, una norma de la FTC exige mostrar el precio total desde el principio; no proh\u00edbe los cargos. "
           "Lecci\u00f3n: compara el precio total al pagar. No es asesoramiento financiero."),
    "pt": ("Por que as taxas de ingressos s\u00e3o t\u00e3o altas? 27% (GAO)",
           "Por que as taxas de ingressos s\u00e3o t\u00e3o altas? Num estudo de 2018 sobre a venda de ingressos nos EUA, "
           "o Government Accountability Office (GAO) constatou que as taxas somavam em m\u00e9dia 27% do pre\u00e7o do "
           "ingresso nos vendedores originais e 31% em sites de revenda, na sua pr\u00f3pria amostra (dados de 2017-18). "
           "Alguns sites de revenda cobravam mais de 40%, e alguns s\u00f3 mostravam as taxas depois dos dados de "
           "pagamento. Exemplo: 27% sobre um ingresso de US$ 100 d\u00e1 US$ 127. Desde 12 de maio de 2025, uma regra da "
           "FTC exige mostrar o pre\u00e7o total logo de in\u00edcio; ela n\u00e3o pro\u00edbe taxas. Li\u00e7\u00e3o: compare "
           "o pre\u00e7o final no checkout. N\u00e3o \u00e9 recomenda\u00e7\u00e3o financeira."),
    "hi": ("\u091f\u093f\u0915\u091f \u092b\u0940\u0938 \u0907\u0924\u0928\u0940 \u091c\u093c\u094d\u092f\u093e\u0926\u093e "
           "\u0915\u094d\u092f\u094b\u0902? GAO \u0905\u0927\u094d\u092f\u092f\u0928: 27%",
           "\u091f\u093f\u0915\u091f \u092b\u0940\u0938 \u0907\u0924\u0928\u0940 \u091c\u093c\u094d\u092f\u093e\u0926\u093e "
           "\u0915\u094d\u092f\u094b\u0902 \u0939\u094b\u0924\u0940 \u0939\u0948? \u0905\u092e\u0947\u0930\u093f\u0915\u093e "
           "\u0915\u0947 Government Accountability Office (GAO) \u0915\u0947 2018 \u0915\u0947 \u0905\u0927\u094d\u092f\u092f\u0928 "
           "\u092e\u0947\u0902, \u0909\u0938\u0915\u0947 \u0905\u092a\u0928\u0947 \u0938\u0948\u0902\u092a\u0932 (2017-18 "
           "\u0915\u0947 \u0906\u0901\u0915\u0921\u093c\u0947) \u092e\u0947\u0902, \u092e\u0942\u0932 \u0935\u093f\u0915\u094d\u0930\u0947\u0924\u093e\u0913\u0902 "
           "\u092a\u0930 \u092b\u0940\u0938 \u091f\u093f\u0915\u091f \u0915\u0940\u092e\u0924 \u0915\u093e \u0914\u0938\u0924\u0928 27% "
           "\u0914\u0930 \u0930\u0940\u0938\u0947\u0932 \u0938\u093e\u0907\u091f\u094b\u0902 \u092a\u0930 31% \u0925\u0940\u0964 "
           "\u0915\u0941\u091b \u0930\u0940\u0938\u0947\u0932 \u0938\u093e\u0907\u091f\u0947\u0902 40% \u0938\u0947 "
           "\u091c\u093c\u094d\u092f\u093e\u0926\u093e \u0932\u0947\u0924\u0940 \u0925\u0940\u0902, \u0914\u0930 \u0915\u0941\u091b "
           "\u092d\u0941\u0917\u0924\u093e\u0928 \u0935\u093f\u0935\u0930\u0923 \u0921\u093e\u0932\u0928\u0947 \u0915\u0947 \u092c\u093e\u0926 "
           "\u0939\u0940 \u092b\u0940\u0938 \u0926\u093f\u0916\u093e\u0924\u0940 \u0925\u0940\u0902\u0964 \u0909\u0926\u093e\u0939\u0930\u0923: "
           "$100 \u0915\u0947 \u091f\u093f\u0915\u091f \u092a\u0930 27% \u092f\u093e\u0928\u0940 $127\u0964 12 \u092e\u0908 2025 "
           "\u0938\u0947 FTC \u0915\u093e \u0928\u093f\u092f\u092e \u0915\u0941\u0932 \u0915\u0940\u092e\u0924 \u0936\u0941\u0930\u0942 "
           "\u092e\u0947\u0902 \u0926\u093f\u0916\u093e\u0928\u093e \u091c\u093c\u0930\u0942\u0930\u0940 \u0915\u0930\u0924\u093e \u0939\u0948; "
           "\u092f\u0939 \u092b\u0940\u0938 \u092a\u0930 \u0930\u094b\u0915 \u0928\u0939\u0940\u0902 \u0939\u0948\u0964 \u0938\u092c\u0915: "
           "\u091a\u0947\u0915\u0906\u0909\u091f \u092a\u0930 \u0915\u0941\u0932 \u0915\u0940\u092e\u0924 \u0915\u0940 \u0924\u0941\u0932\u0928\u093e "
           "\u0915\u0930\u0947\u0902\u0964 \u092f\u0939 \u0935\u093f\u0924\u094d\u0924\u0940\u092f \u0938\u0932\u093e\u0939 \u0928\u0939\u0940\u0902 "
           "\u0939\u0948\u0964"),
    "id": ("Kenapa Biaya Tiket Begitu Mahal? Studi GAO: 27%",
           "Kenapa biaya tiket begitu mahal? Dalam studi 2018 tentang penjualan tiket di AS, Government Accountability "
           "Office (GAO) menemukan biaya rata-rata 27% dari harga tiket di penjual asli dan 31% di situs jual ulang, "
           "dalam sampelnya sendiri (data 2017-18). Beberapa situs jual ulang memungut lebih dari 40%, dan beberapa "
           "baru menampilkan biaya setelah data pembayaran dimasukkan. Contoh: 27% pada tiket $100 menjadi $127. Sejak "
           "12 Mei 2025, aturan FTC mewajibkan harga total ditampilkan di awal; aturan ini tidak melarang biaya. "
           "Pelajaran: bandingkan harga total saat checkout. Bukan nasihat keuangan."),
    "de": ("Warum sind Ticketgeb\u00fchren so hoch? GAO-Studie: 27 %",
           "Warum sind Ticketgeb\u00fchren so hoch? In einer Studie von 2018 zum Ticketverkauf in den USA fand das "
           "Government Accountability Office (GAO) in seiner eigenen Stichprobe (Daten von 2017-18), dass die Geb\u00fchren "
           "bei Erstverk\u00e4ufern im Schnitt 27 % des Ticketpreises ausmachten und auf Wiederverkaufsseiten 31 %. Manche "
           "Wiederverkaufsseiten verlangten mehr als 40 %, und manche zeigten die Geb\u00fchren erst nach Eingabe der "
           "Zahlungsdaten. Beispiel: 27 % auf ein Ticket f\u00fcr 100 $ ergeben 127 $. Seit dem 12. Mai 2025 verlangt eine "
           "FTC-Regel, den Gesamtpreis von Anfang an zu zeigen; Geb\u00fchren verbietet sie nicht. Lektion: Vergleiche an der "
           "Kasse den Endpreis. Keine Finanzberatung."),
    "fr": ("Pourquoi les frais de billets sont si \u00e9lev\u00e9s ? GAO : 27 %",
           "Pourquoi les frais de billets sont-ils si \u00e9lev\u00e9s ? Dans une \u00e9tude de 2018 sur la vente de billets "
           "aux \u00c9tats-Unis, le Government Accountability Office (GAO) a constat\u00e9, dans son propre \u00e9chantillon "
           "(donn\u00e9es 2017-18), des frais de 27 % du prix du billet en moyenne chez les vendeurs d'origine et de 31 % "
           "sur les sites de revente. Certains sites de revente d\u00e9passaient 40 %, et certains n'affichaient les frais "
           "qu'apr\u00e8s la saisie des donn\u00e9es de paiement. Exemple : 27 % sur un billet de 100 $ font 127 $. Depuis le "
           "12 mai 2025, une r\u00e8gle de la FTC impose d'afficher le prix total d\u00e8s le d\u00e9part ; elle n'interdit pas "
           "les frais. Le\u00e7on : comparez le prix final au paiement. Ce n'est pas un conseil financier."),
}

CREDITS = f"""# Credits: 189_ticket_fees_27_percent ("{TITLE}")

## Images

- No photographs are used. Everything is drawn for this video (no licence needed): the brick wall, the old
  wheat-pasted posters on it (faded blocks, discs, bands and bars: no letters, no bands, no venues, no logos), the
  downpipe, the fresh posters and snipes, the tickets and pink fee stubs, the paint-marker marks, the generic arena
  and ticket outlines on the VENUE and TICKET SELLER posters, and the two listing posters (labelled EXAMPLE).
- No ticket company, venue, band or brand mark is drawn or named. GAO and the FTC are named only as sources, in type.
- Drawn to scale: every ticket is 100% of its price and each pink fee stub is that share of the same length
  ({P27}, {P31}, {P40} and past it). The EXAMPLE ticket is {T100} long and its stub ${F.EX_FEE} ({P27} of it); the
  bracket over both is {T127}.

## Figures and sources

- {F.GAO_NAME}, {F.GAO_PUB}: {F.GAO_URL} (PDF: {F.GAO_PDF}). Highlights and pp. 1, 15-17, 23, 28.
- {F.FTC_PR_NAME}, press release, {F.FTC_PR_PUB}: {F.FTC_PR_URL}
- {F.FR_NAME}, {F.FR_PUB}: {F.FR_URL}; rule text, 16 CFR Part 464 (eCFR, up to date as of Dec 30, 2026):
  {F.ECFR_URL}
- Status checked 2 Jan 2027: the rule is in force and unamended (eCFR lists one version, dated May 12, 2025; no later
  Federal Register document amends Part 464; FTC enforcement press release of April 9, 2026). The TICKET Act (H.R.
  1402 / S. 281) passed the House on April 29, 2025 but was not enacted (congress.gov). The film describes only what
  the FTC rule requires.
- Leads: 27% / 31% / "sometimes in excess of 40 percent" / fees shown only after payment information: confirmed in
  GAO's words and dated to its 2017-18 sample; "$100 became $127" is our EXAMPLE (27% of $100), not a GAO figure;
  "total price up front" confirmed (FTC; 16 CFR 464.2). Added from the same GAO report: venues' exclusive contracts
  and shared fee revenue (p. 15). Not used: GAO's concert-only figure (~30%), any ticket company, the DOJ case, the
  April 2026 FTC case, state laws.

## Fonts

See fonts/LICENSES.txt: Anton (OFL), Alfa Slab One (OFL), Barlow Condensed (OFL), Bebas Neue (captions, OFL).

## Music and sound

Synthesised by make_score.py (a band's soundcheck heard through the brick wall: an E-minor groove, kick, muffled
snare, round bass, a muted strum of our own, a soft hat; the filter opens and the harmony turns to G major for the
lesson), plus the paste brush's swish and the slap of wet paper for every sheet, a felt-tip squeak for every marker
mark and the alley's distant traffic; whooshes by the skill's build_sfx.py. Nothing sampled, nothing licensed.

## Voice

Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and medium.en (with a check
of every spoken figure).
"""


def main():
    thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
    thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    assert len(TITLE) <= 60, len(TITLE)
    low = (TITLE + DESC).lower()
    assert "#shorts" not in low
    assert "Not financial advice" in DESC
    for bad in ("ticketmaster", "live nation", "stubhub", "seatgeek", "vivid", "axs", "department of justice", "doj",
                "bans fees", "banned fees", "ban on fees"):
        assert bad not in low, bad
    assert "2018" in DESC.split("\n\n")[0] and "does not ban fees" in DESC
    assert len(DESC.encode()) < 5000, len(DESC.encode())
    tags_line = DESC.strip().splitlines()[-1]
    assert 3 <= len(re.findall(r"#\w+", tags_line)) <= 5 and tags_line.startswith("#"), tags_line
    assert (P27, P31, P40, T100, T127) == ("27%", "31%", "40%", "$100", "$127")
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        assert "27" in t and "GAO" in t, (k, t)
        for num in ("27", "31", "40", "100", "127", "2018", "2025"):
            assert num in s, (k, num)
        assert "$" in s and "FTC" in s and "GAO" in s, (k, s)
    meta = {
        "id": "189_ticket_fees_27_percent", "format": "short", "pillar": "financing_traps", "speed": 1.0,
        "currency": "usd", "tail": 1.2, "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": [f"{F.GAO_NAME}, {F.GAO_PUB}: {F.GAO_URL}",
                    f"{F.FTC_PR_NAME} (press release, {F.FTC_PR_PUB}): {F.FTC_PR_URL}",
                    f"{F.FR_NAME} ({F.FR_PUB}): {F.FR_URL}"],
        "thumbnail": {"big": P27, "line": "average ticket fees in a 2018 GAO study", "color": "pink"},
        "music": "audio/score.wav (synthesised by make_score.py: a soundcheck heard through a brick wall, E-minor "
                 "groove, kick, muffled snare, round bass, muted strum, soft hat; G major for the lesson; nothing "
                 "sampled)",
        "air": "Sat 23 Jan 2027 22:30 IST (Sat 23 Jan, 12:00 pm ET)",
        "photos": [],
        "thumb_t": thumb_t, "thumb_cut": thumb_cut,
    }
    (HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
    (HERE / "credits.md").write_text(CREDITS)
    print("meta.json:", TITLE, len(TITLE), "chars; description", len(DESC.encode()), "bytes; thumb", thumb_t, thumb_cut)
    for k, (t, s) in LOC.items():
        print(f"  {k} {len(t):2d} {t}")


if __name__ == "__main__":
    main()
