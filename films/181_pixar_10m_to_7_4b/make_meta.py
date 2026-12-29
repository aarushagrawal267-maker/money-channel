"""Writes meta.json and credits.md for 181 from facts.py and checks the limits (title <= 60 characters, localised
titles <= 60, description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/181_pixar_10m_to_7_4b/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Steve Jobs Bought Pixar for $10M. Disney Paid $7.4 Billion"
BIG = f"${F.DEAL_USD / 1e9:.1f} billion"                 # $7.4 billion
BUY = f"${F.BUY_USD / 1e6:.0f} million"                  # $10 million
HALF = f"${F.HALF_USD / 1e6:.0f} million"                # $5 million
SH = f"{F.JOBS_SHARES_M} million"                        # 138 million
MULT = f"{round(F.MULT)}"                                # 740

DESC = f"""How Steve Jobs bought Pixar for about {BUY} and Disney paid {BIG} for it. In {F.BUY_YEAR} Jobs bought Lucasfilm's computer division: about {BUY}, half to Lucasfilm and half invested in the company. The plan was to sell graphics computers; the hardware struggled, but the team's short film Tin Toy won an Oscar, and in {F.TOY_YEAR} Toy Story became the first fully computer-animated feature film. In {F.DEAL_YEAR} Disney bought Pixar in an all-stock deal worth {BIG}; Jobs, who owned {F.JOBS_PIXAR_PCT}% of Pixar, received {SH} Disney shares and became its largest shareholder.

The lesson: the real asset was the team and its technology, once it was aimed at the right market.

The numbers (on screen, to scale: 1 block = {BUY}, {MULT} blocks = {BIG}):
- About {BUY} in {F.BUY_YEAR}: {HALF} to Lucasfilm, {HALF} into the company (The Register citing The Wall Street Journal; AFP; IEEE Spectrum). About {F.STAFF} people (Pixar). Jobs later put in millions more of his own money (AFP), not counted here.
- Tin Toy, a {F.TINTOY_YEAR} Pixar short: Oscar for best animated short, {F.OSCAR_YEAR} (Academy; Pixar 10-K). Toy Story released Nov 22, {F.TOY_YEAR} (Pixar).
- {BIG}, all-stock, 2.3 Disney shares per Pixar share, Jobs {F.JOBS_PIXAR_PCT}% of Pixar (Disney, Jan 24, 2006). {SH} Disney shares at the close on May 5, 2006; {F.JOBS_DIS_PCT}% of Disney as of Jan 2007 (Disney proxy statement); largest shareholder (AP).
- {BIG} / {BUY} = {MULT}.

Sources:
- {F.DIS_NAME}, {F.DIS_PUB}: {F.DIS_URL}
- {F.AP_NAME}, {F.AP_PUB}: {F.AP_URL}
- {F.PROXY_NAME}, filed {F.PROXY_PUB}: {F.PROXY_URL}
- {F.AFP_NAME}, {F.AFP_PUB}: {F.AFP_URL}
- The Register: 'The life and times of Steven Paul Jobs, Part One', {F.REG_PUB}: {F.REG_URL}
- {F.IEEE_NAME}, {F.IEEE_PUB}: {F.IEEE_URL}
- {F.PIX_NAME}, {F.PIX_PUB}: {F.PIX_URL}
- {F.TENK_NAME}, filed {F.TENK_PUB}: {F.TENK_URL}
- {F.OSCARS_NAME}: {F.OSCARS_URL}

No photos: the floor, the blocks, the crayons and the drawings are made for this video. No logos are drawn. Not affiliated with or endorsed by Pixar, Disney or Apple.

For education only. Not financial advice.

#Pixar #SteveJobs #Disney #ToyStory #BusinessStory"""

LOC = {
    "es": ("Steve Jobs compr\u00f3 Pixar por $10 M. Disney pag\u00f3 $7.400 M",
           f"En {F.BUY_YEAR}, Steve Jobs compr\u00f3 la divisi\u00f3n inform\u00e1tica de Lucasfilm por unos $10 millones "
           f"(la mitad para Lucasfilm y la mitad invertida en la empresa). El plan era vender ordenadores gr\u00e1ficos; "
           f"no funcion\u00f3, pero en {F.TOY_YEAR} lleg\u00f3 Toy Story, el primer largometraje animado por completo por "
           f"ordenador. En {F.DEAL_YEAR}, Disney compr\u00f3 Pixar en acciones por $7.400 millones, unas {MULT} veces "
           f"m\u00e1s, y Jobs recibi\u00f3 {F.JOBS_SHARES_M} millones de acciones de Disney. Lecci\u00f3n: el activo real "
           f"era el equipo y su tecnolog\u00eda, apuntados al mercado correcto. No es asesoramiento financiero."),
    "pt": ("Jobs comprou a Pixar por US$10 mi. Disney pagou US$7,4 bi",
           f"Em {F.BUY_YEAR}, Steve Jobs comprou a divis\u00e3o de computa\u00e7\u00e3o da Lucasfilm por cerca de US$10 "
           f"milh\u00f5es (metade para a Lucasfilm, metade investida na empresa). O plano era vender computadores "
           f"gr\u00e1ficos; n\u00e3o deu certo, mas em {F.TOY_YEAR} veio Toy Story, o primeiro longa totalmente animado "
           f"por computador. Em {F.DEAL_YEAR}, a Disney comprou a Pixar em a\u00e7\u00f5es por US$7,4 bilh\u00f5es, cerca de "
           f"{MULT} vezes mais, e Jobs recebeu {F.JOBS_SHARES_M} milh\u00f5es de a\u00e7\u00f5es da Disney. Li\u00e7\u00e3o: o "
           f"ativo real era a equipe e sua tecnologia, no mercado certo. N\u00e3o \u00e9 aconselhamento financeiro."),
    "hi": ("Steve Jobs \u0928\u0947 Pixar $10M \u092e\u0947\u0902 \u0916\u0930\u0940\u0926\u093e, Disney \u0928\u0947 "
           "$7.4 \u0905\u0930\u092c \u0926\u093f\u090f",
           f"{F.BUY_YEAR} \u092e\u0947\u0902 Steve Jobs \u0928\u0947 Lucasfilm \u0915\u093e \u0915\u0902\u092a\u094d\u092f\u0942"
           f"\u091f\u0930 \u0921\u093f\u0935\u0940\u091c\u093c\u0928 \u0932\u0917\u092d\u0917 $10 \u092e\u093f\u0932\u093f"
           f"\u092f\u0928 \u092e\u0947\u0902 \u0916\u0930\u0940\u0926\u093e (\u0906\u0927\u093e Lucasfilm \u0915\u094b, "
           f"\u0906\u0927\u093e \u0915\u0902\u092a\u0928\u0940 \u092e\u0947\u0902)\u0964 \u092f\u094b\u091c\u0928\u093e "
           f"\u0917\u094d\u0930\u093e\u092b\u093c\u093f\u0915\u094d\u0938 \u0915\u0902\u092a\u094d\u092f\u0942\u091f\u0930 "
           f"\u092c\u0947\u091a\u0928\u0947 \u0915\u0940 \u0925\u0940; \u0935\u0939 \u0928\u0939\u0940\u0902 \u091a\u0932\u0940, "
           f"\u092a\u0930 {F.TOY_YEAR} \u092e\u0947\u0902 Toy Story \u0906\u0908, \u092a\u0939\u0932\u0940 \u092a\u0942\u0930"
           f"\u0940 \u0924\u0930\u0939 \u0915\u0902\u092a\u094d\u092f\u0942\u091f\u0930-\u090f\u0928\u093f\u092e\u0947\u091f"
           f"\u0947\u0921 \u092b\u093c\u0940\u091a\u0930 \u092b\u093c\u093f\u0932\u094d\u092e\u0964 {F.DEAL_YEAR} \u092e\u0947"
           f"\u0902 Disney \u0928\u0947 Pixar \u0915\u094b $7.4 \u0905\u0930\u092c \u0915\u0947 \u0936\u0947\u092f\u0930"
           f" \u0938\u094c\u0926\u0947 \u092e\u0947\u0902 \u0916\u0930\u0940\u0926\u093e (\u0932\u0917\u092d\u0917 {MULT} "
           f"\u0917\u0941\u0928\u093e) \u0914\u0930 Jobs \u0915\u094b Disney \u0915\u0947 {F.JOBS_SHARES_M} \u092e\u093f"
           f"\u0932\u093f\u092f\u0928 \u0936\u0947\u092f\u0930 \u092e\u093f\u0932\u0947\u0964 \u0938\u0940\u0916: \u0905"
           f"\u0938\u0932\u0940 \u0938\u0902\u092a\u0924\u094d\u0924\u093f \u091f\u0940\u092e \u0914\u0930 \u0909\u0938"
           f"\u0915\u0940 \u0924\u0915\u0928\u0940\u0915 \u0925\u0940, \u0938\u0939\u0940 \u092c\u093e\u091c\u093c\u093e"
           f"\u0930 \u0915\u0940 \u0913\u0930\u0964 \u0935\u093f\u0924\u094d\u0924\u0940\u092f \u0938\u0932\u093e\u0939 "
           f"\u0928\u0939\u0940\u0902\u0964"),
    "id": ("Steve Jobs Beli Pixar $10 Juta. Disney Bayar $7,4 Miliar",
           f"Pada {F.BUY_YEAR}, Steve Jobs membeli divisi komputer Lucasfilm sekitar $10 juta (separuh untuk Lucasfilm, "
           f"separuh diinvestasikan ke perusahaan). Rencananya menjual komputer grafis; itu gagal, tetapi pada "
           f"{F.TOY_YEAR} hadir Toy Story, film panjang pertama yang sepenuhnya animasi komputer. Pada {F.DEAL_YEAR}, "
           f"Disney membeli Pixar lewat saham senilai $7,4 miliar, sekitar {MULT} kali lipat, dan Jobs menerima "
           f"{F.JOBS_SHARES_M} juta saham Disney. Pelajaran: aset sebenarnya adalah tim dan teknologinya, diarahkan ke "
           f"pasar yang tepat. Bukan nasihat keuangan."),
    "de": ("Jobs kaufte Pixar f\u00fcr 10 Mio. $, Disney zahlte 7,4 Mrd. $",
           f"{F.BUY_YEAR} kaufte Steve Jobs die Computerabteilung von Lucasfilm f\u00fcr rund 10 Mio. $ (die H\u00e4lfte "
           f"an Lucasfilm, die H\u00e4lfte in die Firma investiert). Der Plan: Grafikcomputer verkaufen; das klappte "
           f"nicht, aber {F.TOY_YEAR} kam Toy Story, der erste komplett computeranimierte Spielfilm. {F.DEAL_YEAR} kaufte "
           f"Disney Pixar in Aktien f\u00fcr 7,4 Mrd. $, rund das {MULT}-Fache, und Jobs erhielt {F.JOBS_SHARES_M} Mio. "
           f"Disney-Aktien. Lehre: Der wahre Wert waren das Team und seine Technik, auf den richtigen Markt gerichtet. "
           f"Keine Finanzberatung."),
    "fr": ("Steve Jobs a achet\u00e9 Pixar 10 M$. Disney l'a pay\u00e9 7,4 Md$",
           f"En {F.BUY_YEAR}, Steve Jobs a achet\u00e9 la division informatique de Lucasfilm pour environ 10 M$ (la "
           f"moiti\u00e9 pour Lucasfilm, la moiti\u00e9 investie dans l'entreprise). Le plan\u00a0: vendre des ordinateurs "
           f"graphiques\u00a0; \u00e7a n'a pas march\u00e9, mais en {F.TOY_YEAR} est sorti Toy Story, le premier long "
           f"m\u00e9trage enti\u00e8rement anim\u00e9 par ordinateur. En {F.DEAL_YEAR}, Disney a achet\u00e9 Pixar en actions "
           f"pour 7,4 Md$, environ {MULT} fois plus, et Jobs a re\u00e7u {F.JOBS_SHARES_M} millions d'actions Disney. "
           f"Le\u00e7on\u00a0: le vrai actif, c'\u00e9taient l'\u00e9quipe et sa technologie, vis\u00e9es sur le bon march\u00e9. "
           f"Ce n'est pas un conseil financier."),
}

TAGS = ["steve jobs pixar", "pixar story", "disney pixar acquisition", "disney buys pixar", "pixar 7.4 billion",
        "steve jobs 10 million pixar", "lucasfilm computer division", "toy story 1995", "tin toy oscar",
        "pixar image computer", "steve jobs disney largest shareholder", "business case study", "company pivot",
        "business lessons", "animation history"]

CREDITS = f"""# Credits: 181_pixar_10m_to_7_4b ("{TITLE}")

## Images

- No photos. Everything is drawn for this video (no licence needed): the pine floorboards, the braided rag rug, the
  maple building blocks with their carved shapes, the wax crayons, the marbles, the crayon lettering and the crayon
  drawings (a generic boxy computer, a star, share tickets, a pie). No logos and no film characters are drawn.
- Drawn to scale: 1 block = {BUY} (what Jobs paid in {F.BUY_YEAR}); {MULT} blocks ({F.COLS} x {F.ROWS}, asserted in
  facts.py) = {BIG} (Disney, {F.DEAL_YEAR}).

## Figures and sources

- {F.DIS_NAME}, {F.DIS_PUB}: {F.DIS_URL}
- {F.AP_NAME}, {F.AP_PUB}: {F.AP_URL}
- {F.PROXY_NAME}, filed {F.PROXY_PUB}: {F.PROXY_URL}
- {F.AFP_NAME}, {F.AFP_PUB}: {F.AFP_URL}
- {F.REG_NAME}, {F.REG_PUB}: {F.REG_URL}
- {F.IEEE_NAME}, {F.IEEE_PUB}: {F.IEEE_URL}
- {F.PIX_NAME}, {F.PIX_PUB}: {F.PIX_URL}
- {F.TENK_NAME}, filed {F.TENK_PUB}: {F.TENK_URL}
- {F.OSCARS_NAME} ({F.OSCARS_PUB}): {F.OSCARS_URL}
- Leads not used: CNN Money (24 Jan 2006; the page answers 404), the NYT 1986 reprint (410 Gone; its '43 employees'
  replaced by Pixar's 'about 40 people'), HISTORY.com (no percentage; the 6.7% comes from Disney's 2007 proxy).

## Fonts

See fonts/LICENSES.txt: Fredoka (OFL; static instances of the variable font), Bebas Neue (captions, OFL).

## Music and sound

Synthesised by make_score.py (a felt-piano bass, a music-box figure of our own, small wooden blocks, a chime; crayon
scratches, wooden clacks, a block split, a patter of 740 small clicks, quiet night air); effects by the skill's
build_sfx.py. Nothing sampled, nothing licensed.

## Voice

Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and medium.en.
"""


def main():
    thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 1.2
    thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 0.665
    assert len(TITLE) <= 60, len(TITLE)
    assert "#shorts" not in (TITLE + DESC).lower()
    assert "Not financial advice" in DESC
    assert len(DESC.encode()) < 5000, len(DESC.encode())
    tags_line = DESC.strip().splitlines()[-1]
    assert 3 <= len(re.findall(r"#\w+", tags_line)) <= 5 and tags_line.startswith("#"), tags_line
    assert F.MULT == 740 and BIG == "$7.4 billion" and BUY == "$10 million" and SH == "138 million"
    nums = {"es": ("$10", "$7.400"), "pt": ("US$10", "US$7,4"), "hi": ("$10", "$7.4"), "id": ("$10", "$7,4"),
            "de": ("10 Mio. $", "7,4 Mrd. $"), "fr": ("10 M$", "7,4 Md$")}
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        assert "Pixar" in t and "Disney" in t, (k, t)
        a, b = nums[k]
        assert a in t and b in t and b in s, (k, t, s)
        assert MULT in s and str(F.JOBS_SHARES_M) in s and "1986" in s and "1995" in s and "2006" in s, (k, s)
    meta = {
        "id": "181_pixar_10m_to_7_4b", "format": "short", "pillar": "case_study", "speed": 1.0,
        "currency": "usd", "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": [f"{F.DIS_NAME} ({F.DIS_PUB}): {F.DIS_URL}", f"{F.AP_NAME} ({F.AP_PUB}): {F.AP_URL}",
                    f"{F.PROXY_NAME} ({F.PROXY_PUB}): {F.PROXY_URL}", f"{F.AFP_NAME} ({F.AFP_PUB}): {F.AFP_URL}",
                    f"{F.REG_NAME} ({F.REG_PUB}): {F.REG_URL}", f"{F.IEEE_NAME} ({F.IEEE_PUB}): {F.IEEE_URL}",
                    f"{F.PIX_NAME} ({F.PIX_PUB}): {F.PIX_URL}", f"{F.TENK_NAME} ({F.TENK_PUB}): {F.TENK_URL}",
                    f"{F.OSCARS_NAME} ({F.OSCARS_PUB}): {F.OSCARS_URL}"],
        "thumbnail": {"big": "$7.4 BILLION", "line": "Bought for about $10M. How?", "color": "blue"},
        "music": "audio/score.wav (synthesised by make_score.py: felt-piano bass, music-box figure, small wooden "
                 "blocks, a chime; crayon scratches, wooden clacks; nothing sampled)",
        "air": "Thu 21 Jan 2027 06:30 IST (Wed 20 Jan, 8:00 pm ET)",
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
