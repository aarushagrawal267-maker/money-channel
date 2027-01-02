"""Writes meta.json and credits.md for 192 from facts.py (numbers) and photos.json (credits).

    python3 films/192_news_gold_worst_year/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
TITLE = "Why Did Gold Fall 17% in 2026? Worst Year Since 2013"
S = F.SRC
photos = json.loads((HERE / "photos.json").read_text())["photos"]


def ptitle(p):
    """The photo's own title, from its credit file in assets/photos/."""
    return json.loads((HERE.parents[1] / "assets" / "photos" / f"{p['asset']}.json").read_text())["title"]


def src_line(k, extra=""):
    return f"- {S[k][0]}{extra}: {S[k][1]}"


desc = (
    f"Why did gold fall in 2026? Spot gold had its worst calendar year since 2013, down about 17% in US dollars: from "
    f"{F.P_2025} an ounce at the 31 Dec 2025 close to {F.P_2026} at the 31 Dec 2026 close. The main reason reported is "
    f"interest rates: the US Federal Reserve raised rates twice in 2026 (16 Sep and 9 Dec, to {F.FFR_2}), and gold pays "
    f"no interest, so when a 10-year US Treasury yields about 5% ({F.UST10} on 30 Dec 2026), holding gold means giving "
    f"that up. A stronger dollar added to the pressure.\n\n"
    f"What it means for you: the metal itself costs less than a year ago (in rupees about {F.INR_PCT}, the "
    f"international price converted, before duty and GST). Higher rates cut both ways: savings can earn more, and loans "
    f"cost more (the US 30-year mortgage rate was {F.MORT1} on 31 Dec 2026, {F.MORT0} a year earlier). The Fed's "
    f"minutes, released 30 Dec 2026, say \"almost all participants judged that further increases in the target range "
    f"for the federal funds rate would likely be appropriate\": a judgement, not a promise.\n\n"
    f"The numbers (on screen, the bar is drawn to scale from $0):\n"
    f"- Spot gold, US$ per ounce: {F.P_2025} (31 Dec 2025 close) -> {F.P_2026} (31 Dec 2026 close) = "
    f"{F.SPOT_CHANGE:.2f}%, about 17%. 2013 was a worse year; 2026 was the worst since.\n"
    f"- Fed target range: {F.FFR_0} at the end of 2025 -> {F.FFR_1} (16 Sep 2026) -> {F.FFR_2} (9 Dec 2026).\n"
    f"- 10-year US Treasury yield {F.UST10} on 30 Dec 2026 (nominal). Fed broad dollar index {F.USD_PCT}, 31 Dec 2025 "
    f"to 24 Dec 2026.\n"
    f"- Gold in rupees about {F.INR_PCT}: World Gold Council price in INR, 30 Dec 2025 to 30 Dec 2026, before Indian duty "
    f"and GST.\n\n"
    f"Sources:\n"
    + "\n".join([
        src_line("WGC"),
        src_line("TEX"),
        src_line("BBG"),
        src_line("REUTERS"),
        src_line("ABC"),
        src_line("FED0916"),
        src_line("FED1209"),
        src_line("MIN"),
        "- FRED, St. Louis Fed (read 1 Jan 2027): DGS10 (10-year Treasury), DTWEXBGS (broad dollar index), "
        "DFEDTARL/DFEDTARU (Fed target range), MORTGAGE30US (Freddie Mac 30-year mortgage): https://fred.stlouisfed.org/",
    ])
    + "\n\nPrices are year-end closes; gold trades again from 2 Jan 2027, so later prices will differ. Past prices "
    "don't predict future ones.\n\n"
    "Photos: " + "; ".join(f"\"{ptitle(p)}\" by {p['credit']} ({p['license']}, {p['source']})" for p in photos)
    + ". The assay bench, the bars, the rule, the slips and the minutes page (a recreation that quotes only the "
    "minutes' own words) are drawn for this video. Voice: Chatterbox (open voice model). Music: synthesised for this "
    "video. Not affiliated with or endorsed by the Federal Reserve or the World Gold Council.\n\n"
    "For education only. Not financial advice.\n\n"
    "#gold #goldprice #interestrates #moneynews #economy"
)
assert len(desc.encode("utf-8")) < 5000, len(desc.encode("utf-8"))
assert "now" not in desc.lower().replace("known", "")

loc = {
    "es": ("¿Por qué cayó el oro un 17% en 2026? Peor año desde 2013",
           f"El oro al contado tuvo en 2026 su peor año desde 2013: bajó cerca de un 17% en dólares, de US$4.318 la onza "
           f"(cierre del 31 dic 2025) a US$3.577 (cierre del 31 dic 2026). La razón principal: la Reserva Federal subió los "
           f"tipos dos veces, hasta 4,00–4,25%, y el oro no paga intereses, mientras el bono a 10 años de EE. UU. rendía "
           f"5,06%. Un dólar más fuerte sumó presión. No es asesoramiento financiero."),
    "pt": ("Por que o ouro caiu 17% em 2026? Pior ano desde 2013",
           f"O ouro à vista teve em 2026 seu pior ano desde 2013: caiu cerca de 17% em dólares, de US$ 4.318 a onça "
           f"(fechamento de 31 dez 2025) para US$ 3.577 (fechamento de 31 dez 2026). O principal motivo: o Fed subiu os "
           f"juros duas vezes, para 4,00–4,25%, e o ouro não paga juros, enquanto o título de 10 anos dos EUA rendia "
           f"5,06%. Um dólar mais forte aumentou a pressão. Não é recomendação financeira."),
    "hi": ("2026 में सोना 17% क्यों गिरा? 2013 के बाद सबसे बुरा साल",
           f"2026 सोने के लिए 2013 के बाद सबसे बुरा साल रहा: स्पॉट गोल्ड डॉलर में लगभग 17% गिरा, $4,318 प्रति औंस "
           f"(31 दिसंबर 2025 का बंद भाव) से $3,577 (31 दिसंबर 2026 का बंद भाव) तक। मुख्य वजह ब्याज दरें: US Federal "
           f"Reserve ने दो बार दरें बढ़ाकर 4.00–4.25% कीं, और सोना कोई ब्याज नहीं देता, जबकि 10 साल का US बॉन्ड 5.06% दे "
           f"रहा था। रुपये में गिरावट लगभग 15% रही (ड्यूटी और GST से पहले)। यह वित्तीय सलाह नहीं है।"),
    "id": ("Kenapa Emas Turun 17% di 2026? Tahun Terburuk Sejak 2013",
           f"Emas spot mengalami tahun terburuk sejak 2013: turun sekitar 17% dalam dolar AS, dari $4.318 per ons "
           f"(penutupan 31 Des 2025) ke $3.577 (penutupan 31 Des 2026). Alasan utamanya suku bunga: The Fed menaikkan suku "
           f"bunga dua kali menjadi 4,00–4,25%, dan emas tidak memberi bunga, sementara obligasi AS 10 tahun memberi 5,06%. "
           f"Dolar yang lebih kuat menambah tekanan. Bukan nasihat keuangan."),
    "de": ("Warum fiel Gold 2026 um 17%? Schlechtestes Jahr seit 2013",
           f"Gold hatte 2026 sein schlechtestes Kalenderjahr seit 2013: Der Spotpreis fiel in US-Dollar um etwa 17 %, von "
           f"4.318 $ je Unze (Schluss 31.12.2025) auf 3.577 $ (Schluss 31.12.2026). Hauptgrund laut Berichten: Die US-"
           f"Notenbank Fed hob die Zinsen zweimal auf 4,00–4,25 % an, und Gold bringt keine Zinsen, während zehnjährige US-"
           f"Staatsanleihen 5,06 % rentierten. Ein stärkerer Dollar verstärkte den Druck. Keine Finanzberatung."),
    "fr": ("Pourquoi l'or a perdu 17 % en 2026 ? Pire année depuis 2013",
           f"L'or au comptant a connu en 2026 sa pire année depuis 2013 : environ -17 % en dollars, de 4 318 $ l'once "
           f"(clôture du 31 déc. 2025) à 3 577 $ (clôture du 31 déc. 2026). Raison principale : la Réserve fédérale a relevé "
           f"ses taux deux fois, à 4,00–4,25 %, et l'or ne rapporte aucun intérêt, alors que le bon du Trésor américain à 10 "
           f"ans rapportait 5,06 %. Un dollar plus fort a accentué la pression. Ce n'est pas un conseil financier."),
}
for k, (t, s_) in loc.items():
    assert len(t) <= 60, (k, len(t), t)
    assert "17" in t and "2026" in t and "2013" in t, k

tags = ["why did gold fall", "gold price 2026", "gold worst year since 2013", "gold price fall", "gold price news",
        "gold down 17 percent", "fed rate hike 2026", "interest rates and gold", "why gold pays no interest",
        "gold vs bonds", "gold price in rupees", "strong dollar gold", "money news", "economy news"]

sources = [f"{S[k][0]}: {S[k][1]}" for k in ("WGC", "TEX", "BBG", "REUTERS", "ABC", "FED0916", "FED1209", "MIN", "FRED")]

meta = {
    "id": "192_news_gold_worst_year",
    "format": "short",
    "pillar": "news",
    "speed": 1.0,
    "currency": "usd",
    "tail": 1.2,
    "badge": "MONEY NEWS",
    "title": TITLE,
    "description": desc,
    "tags": tags,
    "localizations": {k: {"title": t, "summary": s_} for k, (t, s_) in loc.items()},
    "sources": sources,
    "thumbnail": {"big": F.HERO_PCT, "line": "gold's worst year since 2013", "color": "gold"},
    "music": "audio/score.wav (synthesised by make_score.py: D-minor news pulse, struck-steel figure, pad, bass; chisel, "
             "steel taps, saw rasp and clink, iron weight, furnace breathing; nothing sampled)",
    "air": "Sun 3 Jan 2027 22:30 IST (17:00 UTC, noon ET)",
    "related": "040 'Why Gold Rises When the World Is Scared (It Pays $0)' (linked by the owner; not mentioned in the film)",
    "photos": [{"file": f"assets/photos/{p['asset']}.jpg", "credit": p["credit"], "license": p["license"],
                "source": p["source"]} for p in photos],
    "thumb_t": thumb_t,
    "thumb_cut": thumb_cut,
}
assert len(meta["title"]) <= 60
(HERE / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n")

credits = [f"# Credits: 192_news_gold_worst_year (\"{TITLE}\")", "", "## Images", ""]
for p in photos:
    credits.append(f"- {p['id']} `{p['file']}`: \"{p['what']}\". Photo by {p['credit']}, {p['license']} "
                   f"({p['license_url']}), source {p['source']}. Shown with its credit written on the print's border.")
credits += [
    "- R01: the first page of the Minutes of the FOMC, December 8-9, 2026 (released 30 Dec 2026) is a RECREATION drawn "
    "in code and labelled so on screen; it quotes only the minutes' own words; the rest is grey rows.",
    "- Drawn for this video (no licence needed): the black soapstone bench, the window light, the muffle furnace, the "
    "fire-clay crucibles, bone-ash cupels, tongs, the gold bars, the steel rule, the iron weight, the assay slip and "
    "all inlaid lettering. No refiner's, maker's or agency mark or seal is drawn.",
    "- Drawn to scale: the bar on the steel rule is $4,318 long from $0 (ticks every $1,000); the cut leaves 82.8% "
    "($3,577). The rate bars are drawn from a 0% line (length = the top of each target range).",
    "", "## Figures and sources", "",
]
credits += [f"- {s_}" for s_ in sources]
credits += ["", "## Fonts", "", "See fonts/LICENSES.txt: Anton, Archivo Black, Archivo Narrow, IBM Plex Mono, Source "
            "Serif 4, Bebas Neue (captions): all SIL Open Font License 1.1.", "",
            "## Music and sound", "",
            "Synthesised by make_score.py (a D-minor news pulse, a struck-steel figure of our own, pad, bass, a lab "
            "timer's tick; chisel strokes, steel taps, the saw's rasp and clink, the iron weight, a warm shimmer, the "
            "furnace breathing); effects by the skill's build_sfx.py. Nothing sampled, nothing licensed.", "",
            "## Voice", "", "Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and "
            "medium.en (beam 5).", ""]
(HERE / "credits.md").write_text("\n".join(credits))
print("meta.json:", TITLE, len(TITLE), "chars; description", len(desc.encode("utf-8")), "bytes;",
      {k: len(v[0]) for k, v in loc.items()})
