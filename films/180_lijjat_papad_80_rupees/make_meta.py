"""Writes meta.json and credits.md for 180 from facts.py and checks the limits (title <= 60 characters, localised
titles <= 60, description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/180_lijjat_papad_80_rupees/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

RS = F.RS
TITLE = f"Lijjat Papad Started With {RS}80. Seven Women Built It"
SEED = f"{RS}{F.SEED_RS}"                         # Rs 80
Y1 = f"{RS}{F.inr(F.YEAR1_SALES_RS)}"              # Rs 6,000
CR = f"{RS}{F.inr(F.SALES_CR)} crore"              # Rs 1,600 crore
MEM = F.inr(F.MEMBERS)                             # 45,000
CR_HI = f"{RS}{F.inr(F.SALES_CR)} \u0915\u0930\u094b\u0921\u093c"   # Rs 1,600 karod

DESC = f"""Lijjat Papad's story in 40 seconds: in 1959 seven women in Girgaum, Mumbai, borrowed {SEED}, met on their building's terrace on 15 March and made their first batch, four packets of papad. First-year sales were just over {Y1}. They took no donations, every woman who joined became a co-owner, and by {F.MEMBERS_YEAR} the cooperative had {MEM} women; its yearly sales were reported at over {CR} for {F.SALES_YEAR}. In {F.PADMA_YEAR}, co-founder Jaswantiben Jamnadas Popat received the Padma Shri.

The lesson: tiny capital can scale, with strict quality (a lot whose salt is off is destroyed) and shared ownership.

The numbers (on screen, to scale: 1 papad = 1 woman, {MEM} papads on 15 charpais):
- {SEED} borrowed, 7 women, 1959; first output 4 packets; 1959 sales just over {Y1} (WIPO, AFP, Al Jazeera, Financial Express).
- {MEM} women, {F.MEMBERS_YEAR} (AFP). Over {CR} yearly sales: REPORTED for {F.SALES_YEAR} (Financial Express, citing Livemint; The Better India); no company filing was available to check it.
- Padma Shri {F.PADMA_YEAR}, Trade and Industry (PIB, Ministry of Home Affairs).

Sources:
- {F.WIPO_NAME}, {F.WIPO_PUB}: {F.WIPO_URL}
- {F.AFP_NAME}, {F.AFP_PUB}: {F.AFP_URL}
- {F.AJ_NAME}, {F.AJ_PUB}: {F.AJ_URL}
- Financial Express: 'Lijjat Papad: How seven women came together...', {F.FE_PUB}: {F.FE_URL}
- {F.TBI_NAME}, {F.TBI_PUB}: {F.TBI_URL}
- {F.PIB_NAME}, {F.PIB_PUB}: {F.PIB_URL}

No photos: the floor, the charpais, the papads, the packets and the rolling board are drawn for this video. No logos are drawn. Not affiliated with or endorsed by Shri Mahila Griha Udyog Lijjat Papad.

For education only. Not financial advice.

#LijjatPapad #WomenEntrepreneurs #FounderStory #Cooperative #IndianBusiness"""

LOC = {
    "es": (f"Lijjat Papad empez\u00f3 con {SEED}. Siete mujeres lo crearon",
           f"En 1959, siete mujeres de Mumbai pidieron prestados {SEED} y, en la azotea de su edificio, hicieron su "
           f"primer lote: cuatro paquetes de papad. No aceptaron donaciones y cada mujer que se un\u00eda se volv\u00eda "
           f"copropietaria. En {F.MEMBERS_YEAR} eran {MEM} mujeres; sus ventas anuales se informaron en m\u00e1s de "
           f"{CR} ({F.SALES_YEAR}). Lecci\u00f3n: un capital diminuto puede crecer con calidad estricta y propiedad "
           f"compartida. No es asesoramiento financiero."),
    "pt": (f"Lijjat Papad come\u00e7ou com {SEED}. Sete mulheres o criaram",
           f"Em 1959, sete mulheres de Mumbai pegaram {SEED} emprestados e, no terra\u00e7o do pr\u00e9dio, fizeram o "
           f"primeiro lote: quatro pacotes de papad. N\u00e3o aceitaram doa\u00e7\u00f5es e cada mulher que entrava "
           f"virava copropriet\u00e1ria. Em {F.MEMBERS_YEAR} eram {MEM} mulheres; as vendas anuais foram noticiadas "
           f"acima de {CR} ({F.SALES_YEAR}). Li\u00e7\u00e3o: um capital min\u00fasculo pode crescer com qualidade "
           f"rigorosa e propriedade compartilhada. N\u00e3o \u00e9 aconselhamento financeiro."),
    "hi": (f"Lijjat Papad \u0915\u0940 \u0936\u0941\u0930\u0941\u0906\u0924 {SEED} \u0938\u0947 \u0939\u0941\u0908\u0964 "
           f"\u0938\u093e\u0924 \u092e\u0939\u093f\u0932\u093e\u0913\u0902 \u0928\u0947 \u092c\u0928\u093e\u092f\u093e",
           f"1959 \u092e\u0947\u0902 \u092e\u0941\u0902\u092c\u0908 \u0915\u0940 \u0938\u093e\u0924 \u092e\u0939\u093f\u0932\u093e"
           f"\u0913\u0902 \u0928\u0947 {SEED} \u0909\u0927\u093e\u0930 \u0932\u093f\u090f \u0914\u0930 \u0905\u092a\u0928\u0940 "
           f"\u0907\u092e\u093e\u0930\u0924 \u0915\u0940 \u091b\u0924 \u092a\u0930 \u092a\u0939\u0932\u093e \u092c\u0948\u091a "
           f"\u092c\u0928\u093e\u092f\u093e: \u092a\u093e\u092a\u0921\u093c \u0915\u0947 \u091a\u093e\u0930 \u092a\u0948\u0915\u0947"
           f"\u091f\u0964 \u0909\u0928\u094d\u0939\u094b\u0902\u0928\u0947 \u0926\u093e\u0928 \u0928\u0939\u0940\u0902 \u0932\u093f"
           f"\u092f\u093e \u0914\u0930 \u0939\u0930 \u091c\u0941\u0921\u093c\u0928\u0947 \u0935\u093e\u0932\u0940 \u092e\u0939\u093f"
           f"\u0932\u093e \u0938\u0939-\u092e\u093e\u0932\u093f\u0915 \u092c\u0928\u0940\u0964 {F.MEMBERS_YEAR} \u0924\u0915 "
           f"{MEM} \u092e\u0939\u093f\u0932\u093e\u090f\u0901; \u0938\u093e\u0932\u093e\u0928\u093e \u092c\u093f\u0915\u094d\u0930"
           f"\u0940 {CR_HI} \u0938\u0947 \u091c\u093c\u094d\u092f\u093e\u0926\u093e \u092c\u0924\u093e\u0908 \u0917\u0908 "
           f"({F.SALES_YEAR})\u0964 \u0938\u0940\u0916: \u091b\u094b\u091f\u0940 \u092a\u0942\u0901\u091c\u0940 \u092d\u0940 "
           f"\u0938\u0916\u094d\u0924 \u0915\u094d\u0935\u093e\u0932\u093f\u091f\u0940 \u0914\u0930 \u0938\u093e\u091d\u093e "
           f"\u092e\u093e\u0932\u093f\u0915\u093e\u0928\u093e \u0939\u0915 \u0938\u0947 \u092c\u0922\u093c "
           f"\u0938\u0915\u0924\u0940 \u0939\u0948\u0964 \u0935\u093f\u0924\u094d\u0924\u0940\u092f \u0938\u0932\u093e\u0939 "
           f"\u0928\u0939\u0940\u0902\u0964"),
    "id": (f"Lijjat Papad Bermodal {SEED}. Dibangun Tujuh Perempuan",
           f"Pada 1959, tujuh perempuan di Mumbai meminjam {SEED} dan, di teras atap gedung mereka, membuat batch "
           f"pertama: empat bungkus papad. Mereka menolak donasi dan setiap perempuan yang bergabung menjadi pemilik "
           f"bersama. Pada {F.MEMBERS_YEAR} jumlahnya {MEM} perempuan; penjualan tahunannya dilaporkan lebih dari {CR} "
           f"({F.SALES_YEAR}). Pelajaran: modal kecil bisa tumbuh dengan kualitas ketat dan kepemilikan bersama. Bukan "
           f"nasihat keuangan."),
    "de": (f"Lijjat Papad begann mit {SEED}. Sieben Frauen bauten es auf",
           f"1959 liehen sich sieben Frauen in Mumbai {SEED} und machten auf der Dachterrasse ihres Hauses die erste "
           f"Ladung: vier P\u00e4ckchen Papad. Sie nahmen keine Spenden an, und jede Frau, die dazukam, wurde "
           f"Miteigent\u00fcmerin. {F.MEMBERS_YEAR} waren es {MEM} Frauen; der Jahresumsatz wurde mit \u00fcber {CR} "
           f"({F.SALES_YEAR}) angegeben. Lehre: Winziges Kapital kann wachsen, mit strenger Qualit\u00e4t und geteiltem "
           f"Eigentum. Keine Finanzberatung."),
    "fr": (f"Lijjat Papad a commenc\u00e9 avec {SEED}. Sept femmes l'ont b\u00e2ti",
           f"En 1959, sept femmes de Mumbai ont emprunt\u00e9 {SEED} et, sur la terrasse de leur immeuble, ont fait "
           f"leur premi\u00e8re fourn\u00e9e\u00a0: quatre paquets de papad. Elles ont refus\u00e9 les dons et chaque "
           f"femme qui les rejoignait devenait copropri\u00e9taire. En {F.MEMBERS_YEAR}, elles \u00e9taient {MEM}\u00a0; "
           f"les ventes annuelles ont \u00e9t\u00e9 annonc\u00e9es \u00e0 plus de {CR} ({F.SALES_YEAR}). Le\u00e7on\u00a0: un "
           f"capital minuscule peut grandir, avec une qualit\u00e9 stricte et une propri\u00e9t\u00e9 partag\u00e9e. Ce "
           f"n'est pas un conseil financier."),
}

TAGS = ["lijjat papad", "lijjat papad story", "lijjat papad success story", "lijjat papad 80 rupees",
        "jaswantiben jamnadas popat", "shri mahila griha udyog lijjat papad", "women entrepreneurs india",
        "women cooperative india", "padma shri 2021", "indian business story", "founder story", "small capital business",
        "papad business", "women empowerment", "business lessons"]

CREDITS = f"""# Credits: 180_lijjat_papad_80_rupees ("{TITLE}")

## Images

- No photos. Everything is drawn for this video (no licence needed): the red-oxide floor, the charpais (string
  cots) with their jute weave and muslin sheets, the papads, the papad packets, the rolling board and pin, the
  poured rice-flour lettering and the indigo ink on the cloth. No logos are drawn.
- Drawn to scale: 1 papad = 1 woman: {MEM} papads on 15 charpais of {F.COT_COLS} x {F.COT_ROWS} (asserted in facts.py),
  spreading out from the seven papads of the founders (1959).
- The quotes on screen are the speakers' own words as reported: Lijjat president Swati Ravindra Paradkar to AFP
  ({F.AFP_PUB}): "We believe that only someone who can roll out papads can become president."

## Figures and sources

- {F.WIPO_NAME}, {F.WIPO_PUB}: {F.WIPO_URL}
- {F.AFP_NAME}, {F.AFP_PUB}: {F.AFP_URL}
- {F.AJ_NAME}, {F.AJ_PUB}: {F.AJ_URL}
- {F.FE_NAME}, {F.FE_PUB}: {F.FE_URL}
- {F.TBI_NAME}, {F.TBI_PUB}: {F.TBI_URL}
- {F.PIB_NAME}, {F.PIB_PUB}: {F.PIB_URL}
- Rs 1,600 crore (2019) is second-hand (Financial Express citing Livemint; The Better India citing Femina): labelled
  REPORTED FOR 2019 on screen and in the voice. lijjat.com could not be opened (509 Bandwidth Limit Exceeded).

## Fonts

See fonts/LICENSES.txt: Baloo 2 (Ek Type, OFL; static instances of the variable font), Kalam (Indian Type Foundry,
OFL), Bebas Neue (captions, OFL).

## Music and sound

Synthesised by make_score.py (a tanpura drone, a tabla-like hand drum, a santoor-like dulcimer, a small bell; flour
pours, paper taps, papad ticks, a rolling pin, papads crunching, warm room air); effects by the skill's build_sfx.py.
Nothing sampled, nothing licensed.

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
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        assert SEED in t and "Lijjat Papad" in t, (k, t)
        assert SEED in s and MEM in s and (CR if k != "hi" else CR_HI) in s and "1959" in s, (k, s)
    meta = {
        "id": "180_lijjat_papad_80_rupees", "format": "short", "pillar": "founder", "speed": 1.0,
        "currency": "inr", "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": [f"{F.WIPO_NAME} ({F.WIPO_PUB}): {F.WIPO_URL}", f"{F.AFP_NAME} ({F.AFP_PUB}): {F.AFP_URL}",
                    f"{F.AJ_NAME} ({F.AJ_PUB}): {F.AJ_URL}", f"{F.FE_NAME} ({F.FE_PUB}): {F.FE_URL}",
                    f"{F.TBI_NAME} ({F.TBI_PUB}): {F.TBI_URL}", f"{F.PIB_NAME} ({F.PIB_PUB}): {F.PIB_URL}"],
        "thumbnail": {"big": SEED, "line": "Seven women. How did it grow?", "color": "gold"},
        "music": "audio/score.wav (synthesised by make_score.py: tanpura drone, tabla-like drum, santoor-like "
                 "dulcimer, a small bell; flour pours, paper taps, papad ticks and crunch; nothing sampled)",
        "air": "Wed 20 Jan 2027 22:30 IST (Wed 20 Jan, 12:00 pm ET)",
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
