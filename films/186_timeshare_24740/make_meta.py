"""Writes meta.json and credits.md for 186 from facts.py and checks the limits (title <= 60 characters, localised
titles <= 60, description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/186_timeshare_24740/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Are Timeshares Worth It? $24,740, Then $1,550 Every Year"
P, FEE, TEN = F.usd(F.PRICE), F.usd(F.FEE), F.usd(F.TEN_YEARS)                  # $24,740 / $1,550 / $15,500
SERIES = ", ".join(f"{y} {F.usd(v)}" for y, v in F.FEES.items())

DESC = f"""Are timeshares worth it? In the US, the average timeshare sale in 2025 was {P}, and the average maintenance fee was {FEE} a year for each week owned, says ARDA, the timeshare industry's own trade body. That fee was {F.usd(F.FEE_2021)} in 2021; ten years at 2025's level add {TEN}, before any increase, and the FTC warns that selling a timeshare might be hard, if not impossible.

The lesson: before you sign, count every year of fees and know how you'd get out. The FTC suggests starting with your timeshare company if you want to exit, and warns about exit scams.

The numbers (on screen, to scale: the turquoise towel is {P}, each coral stripe is one year's fee, {FEE}):
- {P}: average price per timeshare sale in the US in 2025 (first-generation / developer sales; {F.TRANSACTIONS:,} transactions, $10.7 billion in sales).
- {FEE}: average billed maintenance fee per weekly interval (one week owned), per year, 2025 (includes contributions to reserves; excludes taxes and special assessments).
- The same average, year by year: {SERIES}.
- {F.YEARS} x {FEE} = {TEN}: ten years at 2025's level with no increase (simple arithmetic, not a forecast). The FTC says these fees "typically increase at rates that equal or exceed inflation".

Sources:
- {F.ARDA_NAME}, {F.ARDA_PUB}: {F.ARDA_URL}
- {F.ARDA_FULL_NAME}, {F.ARDA_PUB}: {F.ARDA_FULL_URL}
- {F.FTC_NAME}, {F.FTC_PUB}: {F.FTC_URL}

Everything on screen except the holiday snapshot (the beach, the towels, the keycards, the cards, the envelopes and the purchase agreement, a generic illustration) is drawn for this video. No resort or company is shown; not affiliated with or endorsed by ARDA or the FTC.

For education only. Not financial advice.

#Timeshare #PersonalFinance #MoneyTips #FinancialLiteracy"""

TAGS = ["are timeshares worth it", "timeshare maintenance fees", "timeshare cost", "average timeshare price",
        "timeshare fees 2025", "how to get out of a timeshare", "timeshare exit", "timeshare resale",
        "timeshare scams FTC", "vacation ownership", "ARDA timeshare report", "personal finance",
        "financial literacy", "money lessons"]

LOC = {
    "es": ("\u00bfVale la pena un tiempo compartido? $24.740 y $1.550 al a\u00f1o",
           "En EE. UU., la venta media de un tiempo compartido en 2025 fue de $24.740 y la cuota de mantenimiento "
           "media, de $1.550 al a\u00f1o por cada semana, seg\u00fan ARDA, la asociaci\u00f3n del propio sector. En 2021 la "
           "cuota era de $1.120; diez a\u00f1os al nivel de 2025 suman $15.500 m\u00e1s, sin contar subidas, y la FTC "
           "advierte que vender puede ser dif\u00edcil o incluso imposible. Lecci\u00f3n: antes de firmar, suma todos los "
           "a\u00f1os de cuotas y c\u00f3mo saldr\u00edas. No es asesoramiento financiero."),
    "pt": ("Timeshare vale a pena? US$ 24.740 e depois US$ 1.550 por ano",
           "Nos EUA, a venda m\u00e9dia de um timeshare em 2025 foi de US$ 24.740 e a taxa de manuten\u00e7\u00e3o m\u00e9dia, de "
           "US$ 1.550 por ano para cada semana, segundo a ARDA, a associa\u00e7\u00e3o do pr\u00f3prio setor. Em 2021 a taxa "
           "era de US$ 1.120; dez anos no n\u00edvel de 2025 somam mais US$ 15.500, sem aumentos, e a FTC alerta que "
           "vender pode ser dif\u00edcil ou at\u00e9 imposs\u00edvel. Li\u00e7\u00e3o: antes de assinar, some todos os anos de taxas "
           "e veja como sair. N\u00e3o \u00e9 recomenda\u00e7\u00e3o financeira."),
    "hi": ("\u0915\u094d\u092f\u093e \u091f\u093e\u0907\u092e\u0936\u0947\u092f\u0930 \u092b\u093e\u092f\u0926\u0947\u092e\u0902\u0926 "
           "\u0939\u0948? $24,740, \u092b\u093f\u0930 \u0939\u0930 \u0938\u093e\u0932 $1,550",
           "\u0905\u092e\u0947\u0930\u093f\u0915\u093e \u092e\u0947\u0902 2025 \u092e\u0947\u0902 \u091f\u093e\u0907\u092e\u0936\u0947\u092f\u0930 "
           "\u0915\u0940 \u0914\u0938\u0924 \u092c\u093f\u0915\u094d\u0930\u0940 $24,740 \u0915\u0940 \u0925\u0940, \u0914\u0930 "
           "\u0939\u0930 \u0939\u092b\u094d\u0924\u0947 \u0915\u0947 \u0932\u093f\u090f \u0914\u0938\u0924 \u092e\u0947\u0902\u091f\u0947\u0928\u0947\u0902\u0938 "
           "\u092b\u0940\u0938 $1,550 \u0938\u093e\u0932\u093e\u0928\u093e \u0925\u0940 \u2014 \u092f\u0939 \u0907\u0938 "
           "\u0909\u0926\u094d\u092f\u094b\u0917 \u0915\u0940 \u0905\u092a\u0928\u0940 \u0938\u0902\u0938\u094d\u0925\u093e ARDA "
           "\u0915\u0947 \u0906\u0902\u0915\u0921\u093c\u0947 \u0939\u0948\u0902\u0964 2021 \u092e\u0947\u0902 \u092f\u0939 \u092b\u0940\u0938 "
           "$1,120 \u0925\u0940; 2025 \u0915\u0947 \u0938\u094d\u0924\u0930 \u092a\u0930 \u0926\u0938 \u0938\u093e\u0932 \u092e\u0947\u0902 "
           "$15,500 \u0914\u0930, \u092c\u093f\u0928\u093e \u0915\u093f\u0938\u0940 \u092c\u0922\u093c\u094b\u0924\u0930\u0940 \u0915\u0947, "
           "\u0914\u0930 FTC \u0915\u0939\u0924\u093e \u0939\u0948 \u0915\u093f \u092c\u0947\u091a\u0928\u093e \u092e\u0941\u0936\u094d\u0915\u093f\u0932 "
           "\u092f\u093e \u0928\u093e\u092e\u0941\u092e\u0915\u093f\u0928 \u092d\u0940 \u0939\u094b \u0938\u0915\u0924\u093e \u0939\u0948\u0964 "
           "\u0938\u092c\u0915: \u0938\u093e\u0907\u0928 \u0915\u0930\u0928\u0947 \u0938\u0947 \u092a\u0939\u0932\u0947 \u0939\u0930 "
           "\u0938\u093e\u0932 \u0915\u0940 \u092b\u0940\u0938 \u091c\u094b\u0921\u093c\u0947\u0902 \u0914\u0930 \u091c\u093e\u0928\u0947\u0902 "
           "\u0915\u093f \u092c\u093e\u0939\u0930 \u0915\u0948\u0938\u0947 \u0928\u093f\u0915\u0932\u0947\u0902\u0917\u0947\u0964 "
           "\u092f\u0939 \u0935\u093f\u0924\u094d\u0924\u0940\u092f \u0938\u0932\u093e\u0939 \u0928\u0939\u0940\u0902 \u0939\u0948\u0964"),
    "id": ("Apakah Timeshare Layak? $24.740, Lalu $1.550 Tiap Tahun",
           "Di AS, rata-rata penjualan timeshare pada 2025 adalah $24.740, dan rata-rata biaya pemeliharaan $1.550 per "
           "tahun untuk setiap minggu yang dimiliki, menurut ARDA, asosiasi industri itu sendiri. Pada 2021 biayanya "
           "$1.120; sepuluh tahun pada level 2025 menambah $15.500, belum termasuk kenaikan, dan FTC memperingatkan "
           "bahwa menjualnya bisa sulit, bahkan mustahil. Pelajaran: sebelum tanda tangan, hitung biaya setiap tahun dan "
           "cara keluarnya. Bukan nasihat keuangan."),
    "de": ("Lohnt sich ein Timeshare? 24.740 $, dann 1.550 $ pro Jahr",
           "In den USA kostete ein Timeshare-Verkauf 2025 im Schnitt 24.740 $, die durchschnittliche Instandhaltungs"
           "geb\u00fchr lag bei 1.550 $ pro Jahr f\u00fcr jede Woche, laut ARDA, dem eigenen Branchenverband. 2021 waren es "
           "1.120 $; zehn Jahre auf dem Niveau von 2025 kosten weitere 15.500 $, ohne jede Erh\u00f6hung, und die FTC warnt, "
           "dass ein Verkauf schwer oder sogar unm\u00f6glich sein kann. Lektion: vor der Unterschrift alle Jahresgeb\u00fchren "
           "zusammenrechnen und den Ausstieg kennen. Keine Finanzberatung."),
    "fr": ("Un timeshare, \u00e7a vaut le coup ? 24 740 $ puis 1 550 $ par an",
           "Aux \u00c9tats-Unis, la vente moyenne d'un timeshare en 2025 \u00e9tait de 24 740 $, et les frais d'entretien "
           "moyens de 1 550 $ par an pour chaque semaine poss\u00e9d\u00e9e, selon l'ARDA, l'association du secteur lui-m\u00eame. "
           "En 2021, ces frais \u00e9taient de 1 120 $ ; dix ans au niveau de 2025 ajoutent 15 500 $, sans aucune hausse, et "
           "la FTC pr\u00e9vient que revendre peut \u00eatre difficile, voire impossible. Le\u00e7on : avant de signer, additionnez "
           "toutes les ann\u00e9es de frais et sachez comment en sortir. Ce n'est pas un conseil financier."),
}

CREDITS = f"""# Credits: 186_timeshare_24740 ("{TITLE}")

## Images

- P01 "Family Silhouette" by Weekend Wayfarers, CC BY 2.0, https://www.flickr.com/photos/135146612@N03/21242605585
  (assets/photos/family_beach_sunset.jpg): a family walking on a beach at sunset, silhouettes; used as a generic
  holiday snapshot ("the week you buy"), credited on the print's border on screen.
- Everything else is drawn for this video (no licence needed): the beach (sand, wind ripples, the sea, footprints, a
  beach umbrella, a bucket and spade, flip-flops, shells, a starfish), the writing in the sand, the beach towels, the
  keycards, the paper cards, the envelopes, the FOR SALE sign and the clipboard.
- The purchase agreement is a generic illustration, labelled ILLUSTRATION on screen: grey bars for the terms, no real
  document, resort, company or person. No brand logo is drawn; no resort or company is named.
- The FTC's words on the cards are quoted word for word from its Consumer Advice page (December 2023).
- Drawn to scale: the turquoise towel is the average 2025 sale ({P}); the coral towel grows one stripe per year, each
  stripe one year's average fee ({FEE}); ten stripes = {TEN}. The five series towels (2021-2025) share one scale from $0.

## Figures and sources

- {F.ARDA_NAME}, {F.ARDA_PUB}: {F.ARDA_URL}
- {F.ARDA_FULL_NAME}, {F.ARDA_PUB}: {F.ARDA_FULL_URL}
- {F.FTC_NAME}, {F.FTC_PUB}: {F.FTC_URL}
- Leads: $24,740, $1,550 (per weekly interval equivalent) and the 2021-2025 fee series confirmed in ARDA's 2026
  edition (years read off its chart); "17.5% in 2024" (a press release) dropped, ARDA's report does not state it;
  $15,500 = 10 x $1,550 (arithmetic, no increase assumed). Newer ARDA items (Financial Performance 2026, H1 2026 Pulse)
  cover a handful of companies and do not update either industry-wide figure.

## Fonts

See fonts/LICENSES.txt: Fredoka (OFL), Barlow Semi Condensed (OFL), Source Serif 4 (OFL), Bebas Neue (captions, OFL).

## Music and sound

Synthesised by make_score.py (a warm groove in F major: round bass, pad, a marimba figure of our own and a quiet
shaker; a D-minor drone on the twist; one rising marimba note per towel stripe; the surf's wash in time with the sea on
screen; a finger through sand, cloth flaps, paper envelopes, soft footsteps); effects by the skill's build_sfx.py.
Nothing sampled, nothing licensed.

## Voice

Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and medium.en.
"""


def main():
    thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 6.5
    thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    assert len(TITLE) <= 60, len(TITLE)
    assert "#shorts" not in (TITLE + DESC).lower()
    assert "Not financial advice" in DESC
    assert len(DESC.encode()) < 5000, len(DESC.encode())
    tags_line = DESC.strip().splitlines()[-1]
    assert 3 <= len(re.findall(r"#\w+", tags_line)) <= 5 and tags_line.startswith("#"), tags_line
    assert (P, FEE, TEN) == ("$24,740", "$1,550", "$15,500")
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        assert re.search(r"24[.,\u00a0 ]?740", t) and re.search(r"1[.,\u00a0 ]?550", t), (k, t)
        assert re.search(r"24[.,\u00a0 ]?740", s) and re.search(r"1[.,\u00a0 ]?550", s), (k, s)
        assert re.search(r"1[.,\u00a0 ]?120", s) and re.search(r"15[.,\u00a0 ]?500", s), (k, s)
        assert "2025" in s and "2021" in s and "$" in t and "$" in s and "ARDA" in s and "FTC" in s, (k, s)
    meta = {
        "id": "186_timeshare_24740", "format": "short", "pillar": "financing_traps", "speed": 1.0,
        "currency": "usd", "tail": 1.2, "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": [f"{F.ARDA_NAME} ({F.ARDA_PUB}): {F.ARDA_URL}",
                    f"{F.ARDA_FULL_NAME} ({F.ARDA_PUB}): {F.ARDA_FULL_URL}",
                    f"{F.FTC_NAME} ({F.FTC_PUB}): {F.FTC_URL}"],
        "thumbnail": {"big": P, "line": "then $1,550 every year", "color": "gold"},
        "music": "audio/score.wav (synthesised by make_score.py: F-major groove, round bass, pad, marimba figure, "
                 "shaker, a D-minor drone on the twist, rising stripe notes, surf; sand, cloth, paper; nothing sampled)",
        "air": "Fri 22 Jan 2027 22:30 IST (Fri 22 Jan, 12:00 pm ET)",
        "photos": [{"file": "assets/photos/family_beach_sunset.jpg", "credit": "Weekend Wayfarers",
                    "license": "CC BY 2.0", "source": "https://www.flickr.com/photos/135146612@N03/21242605585"}],
        "thumb_t": thumb_t, "thumb_cut": thumb_cut,
    }
    (HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n")
    (HERE / "credits.md").write_text(CREDITS)
    print("meta.json:", TITLE, len(TITLE), "chars; description", len(DESC.encode()), "bytes; thumb", thumb_t, thumb_cut)
    for k, (t, s) in LOC.items():
        print(f"  {k} {len(t):2d} {t}")


if __name__ == "__main__":
    main()
