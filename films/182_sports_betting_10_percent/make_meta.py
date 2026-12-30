"""Writes meta.json and credits.md for 182 from facts.py and checks the limits (title <= 60 characters, localised
titles <= 60, description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/182_sports_betting_10_percent/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "How Do Sportsbooks Make Money? $10.16 of Every $100"
HANDLE = f"${F.HANDLE_B:.2f} billion"                    # $166.94 billion
REV = f"${F.REV_B:.2f} billion"                          # $16.96 billion
PER = f"${F.PER_100:.2f}"                                # $10.16

DESC = f"""How do sportsbooks make money? In {F.YEAR}, US sportsbooks kept {PER} of every $100 bet. Americans legally wagered {HANDLE} on sports and the books kept a record {REV} of it as revenue: a "hold" of {F.HOLD_PCT}%, up from {F.HOLD24_PCT}% in 2024. The trick is the price: on a standard point spread you risk ${F.RISK} to win ${F.WIN}, so with one bettor on each side the book keeps ${F.KEEP} whichever side wins, and a bettor who wins half of {F.N_BETS} bets ends ${-F.NET} down.

The lesson: the edge works on volume. The more you bet, the closer your results tend to the house's edge. The {F.HOLD_PCT}% hold is an industry-wide average, not a rule for each bettor. No betting tips here.

The numbers (on screen, to scale: 100 yards = every $100 bet, 1 yard = $1):
- {F.YEAR}: {HANDLE} legally wagered (+11.0%); {REV} sportsbook revenue (+{F.REV_GROWTH_PCT}%, a record); national hold {F.HOLD_PCT}%, up {F.HOLD_UP_BP} basis points (AGA, Feb 2026). So the 2024 hold was {F.HOLD_PCT} - 0.98 = {F.HOLD24_PCT}%.
- Standard point-spread price {F.ODDS}: risk ${F.RISK} to win ${F.WIN}; break-even = {F.BREAKEVEN_PCT}% wins (FOX Sports). Two bettors at ${F.RISK} each: ${F.POT} in, ${F.PAYOUT} back to the winner, ${F.KEEP} to the book (Legal Sports Report) = {F.EDGE_PCT:.1f}% of the ${F.POT}.
- {F.N_BETS} bets of ${F.RISK} at {F.ODDS} with {F.N_WINS} wins: +${F.WON:,} - ${F.LOST:,} = -${-F.NET} (an arithmetic example).
- The chart of 40 bettors is a simulation (an illustration, not real data).

Sources:
- {F.AGA_NAME}, {F.AGA_PUB}: {F.AGA_URL}
- {F.AGAPR_NAME}, {F.AGAPR_PUB}: {F.AGAPR_URL}
- {F.AGA24_NAME}, {F.AGA24_PUB}: {F.AGA24_URL}
- {F.FOX_NAME}, {F.FOX_PUB}: {F.FOX_URL}
- {F.LSR_NAME}, {F.LSR_PUB}: {F.LSR_URL}

Gambling problem? In the US, call or text {F.HELPLINE} (National Council on Problem Gambling, 24/7): {F.NCPG_URL}

No photos: the field, the slips, the chips and the coin are drawn for this video. No sportsbook, league or team logos are shown; not affiliated with or endorsed by any of them.

For education only. Not financial advice.

#SportsBetting #PersonalFinance #MoneyLessons #HouseEdge"""

TAGS = ["how do sportsbooks make money", "sportsbook hold", "sports betting revenue 2025", "house edge",
        "vig explained", "-110 odds explained", "why sports bettors lose", "sports betting math", "AGA 2025",
        "point spread vig", "break even 52.38%", "gambling math", "personal finance", "money lessons",
        "financial literacy"]

LOC = {
    "es": ("\u00bfC\u00f3mo ganan las casas de apuestas? $10,16 de cada $100",
           "En 2025, en EE. UU. se apostaron legalmente $166,94 mil millones en deportes y las casas de apuestas se "
           "quedaron con un r\u00e9cord de $16,96 mil millones: $10,16 de cada $100 (un margen del 10,16 %, frente al "
           "9,18 % de 2024). El truco es el precio: arriesgas $110 para ganar $100, as\u00ed que con un apostador en "
           "cada lado la casa se queda $10 gane quien gane; quien acierta la mitad de 100 apuestas pierde $500. "
           "Lecci\u00f3n: cuanto m\u00e1s apuestas, m\u00e1s te acercas a la ventaja de la casa. No es asesoramiento "
           "financiero."),
    "pt": ("Como as casas de apostas lucram? US$10,16 a cada US$100",
           "Em 2025, os americanos apostaram legalmente US$166,94 bilh\u00f5es em esportes e as casas ficaram com um "
           "recorde de US$16,96 bilh\u00f5es: US$10,16 a cada US$100 (margem de 10,16%, contra 9,18% em 2024). O truque "
           "\u00e9 o pre\u00e7o: voc\u00ea arrisca US$110 para ganhar US$100, ent\u00e3o com um apostador de cada lado a "
           "casa fica com US$10, ven\u00e7a quem vencer; quem acerta metade de 100 apostas perde US$500. Li\u00e7\u00e3o: "
           "quanto mais voc\u00ea aposta, mais perto chega da vantagem da casa. N\u00e3o \u00e9 recomenda\u00e7\u00e3o "
           "financeira."),
    "hi": ("\u0938\u094d\u092a\u094b\u0930\u094d\u091f\u094d\u0938\u092c\u0941\u0915 \u0915\u0948\u0938\u0947 "
           "\u0915\u092e\u093e\u0924\u0947 \u0939\u0948\u0902? \u0939\u0930 $100 \u092e\u0947\u0902 \u0938\u0947 $10.16",
           "2025 \u092e\u0947\u0902 \u0905\u092e\u0947\u0930\u093f\u0915\u093e \u092e\u0947\u0902 \u0916\u0947\u0932\u094b\u0902 "
           "\u092a\u0930 \u0915\u093e\u0928\u0942\u0928\u0940 \u0924\u094c\u0930 \u092a\u0930 $166.94 \u092c\u093f\u0932\u093f\u092f\u0928 "
           "\u0915\u093e \u0926\u093e\u0902\u0935 \u0932\u0917\u093e \u0914\u0930 \u0938\u094d\u092a\u094b\u0930\u094d\u091f\u094d\u0938\u092c\u0941\u0915 "
           "\u0928\u0947 \u0930\u093f\u0915\u0949\u0930\u094d\u0921 $16.96 \u092c\u093f\u0932\u093f\u092f\u0928 \u0930\u0916\u0947: \u0939\u0930 "
           "$100 \u092e\u0947\u0902 \u0938\u0947 $10.16 (10.16% \u0939\u094b\u0932\u094d\u0921; 2024 \u092e\u0947\u0902 9.18%)\u0964 "
           "\u0930\u093e\u091c\u093c \u0915\u0940\u092e\u0924 \u092e\u0947\u0902 \u0939\u0948: $100 \u091c\u0940\u0924\u0928\u0947 "
           "\u0915\u0947 \u0932\u093f\u090f $110 \u0932\u0917\u093e\u0928\u0947 \u092a\u0921\u093c\u0924\u0947 \u0939\u0948\u0902, "
           "\u0907\u0938\u0932\u093f\u090f \u0926\u094b\u0928\u094b\u0902 \u0924\u0930\u092b \u090f\u0915-\u090f\u0915 "
           "\u0916\u093f\u0932\u093e\u0921\u093c\u0940 \u0939\u094b \u0924\u094b \u0915\u094b\u0908 \u092d\u0940 \u091c\u0940\u0924\u0947, "
           "\u092c\u0941\u0915 $10 \u0930\u0916\u0924\u0940 \u0939\u0948; 100 \u092e\u0947\u0902 \u0938\u0947 \u0906\u0927\u0947 "
           "\u0926\u093e\u0902\u0935 \u091c\u0940\u0924\u0928\u0947 \u0935\u093e\u0932\u093e $500 \u0939\u093e\u0930\u0924\u093e "
           "\u0939\u0948\u0964 \u0938\u092c\u0915: \u091c\u093f\u0924\u0928\u093e \u091c\u093c\u094d\u092f\u093e\u0926\u093e "
           "\u0926\u093e\u0902\u0935, \u0928\u0924\u0940\u091c\u093e \u0909\u0924\u0928\u093e \u0939\u0940 \u0939\u093e\u0909\u0938 "
           "\u090f\u091c \u0915\u0947 \u0915\u0930\u0940\u092c\u0964 \u092f\u0939 \u0935\u093f\u0924\u094d\u0924\u0940\u092f "
           "\u0938\u0932\u093e\u0939 \u0928\u0939\u0940\u0902 \u0939\u0948\u0964"),
    "id": ("Bagaimana bandar taruhan untung? $10,16 dari setiap $100",
           "Pada 2025, warga AS bertaruh legal $166,94 miliar pada olahraga dan bandar menyimpan rekor $16,96 miliar: "
           "$10,16 dari setiap $100 (hold 10,16%, naik dari 9,18% pada 2024). Triknya ada di harga: pertaruhkan $110 "
           "untuk menang $100, jadi dengan satu petaruh di tiap sisi, bandar menyimpan $10 siapa pun yang menang; yang "
           "menang separuh dari 100 taruhan tetap rugi $500. Pelajaran: makin sering bertaruh, hasilmu makin mendekati "
           "keunggulan bandar. Bukan nasihat keuangan."),
    "de": ("Wie verdienen Sportwettenanbieter? 10,16 $ von je 100 $",
           "2025 wurden in den USA legal 166,94 Mrd. $ auf Sport gewettet, und die Anbieter behielten einen Rekord von "
           "16,96 Mrd. $: 10,16 $ von je 100 $ (Hold 10,16 %, nach 9,18 % im Jahr 2024). Der Trick ist der Preis: Man "
           "setzt 110 $, um 100 $ zu gewinnen; mit je einem Wettenden auf jeder Seite beh\u00e4lt der Anbieter 10 $, egal "
           "wer gewinnt, und wer die H\u00e4lfte von 100 Wetten gewinnt, liegt 500 $ im Minus. Lektion: Je mehr man "
           "wettet, desto n\u00e4her kommt man dem Vorteil des Hauses. Keine Finanzberatung."),
    "fr": ("Comment les bookmakers gagnent-ils ? 10,16 $ sur 100 $",
           "En 2025, les Am\u00e9ricains ont pari\u00e9 l\u00e9galement 166,94 Md$ sur le sport et les bookmakers en ont "
           "gard\u00e9 un record de 16,96 Md$ : 10,16 $ sur chaque 100 $ (marge de 10,16 %, contre 9,18 % en 2024). "
           "L'astuce, c'est le prix : on mise 110 $ pour gagner 100 $, donc avec un parieur de chaque c\u00f4t\u00e9, le "
           "bookmaker garde 10 $ quel que soit le gagnant ; gagner la moiti\u00e9 de 100 paris fait perdre 500 $. "
           "Le\u00e7on : plus on parie, plus on se rapproche de l'avantage de la maison. Ce n'est pas un conseil "
           "financier."),
}

CREDITS = f"""# Credits: 182_sports_betting_10_percent ("{TITLE}")

## Images

- No photos. Everything is drawn for this video (no licence needed): the grass, the field paint and its generic
  markings (yard lines, hash marks, yard numbers), the oxblood end zones, the running track, two blank paper bet
  slips, the clay chips, a plain coin, the broadcast-yellow band and tags, the grid of results and the chart.
- No sportsbook, league or team logo or name is drawn.
- Drawn to scale: 100 yards = every $100 bet (1 yard = $1); the house's band runs {F.HOUSE_YD:.2f} yards from the
  goal line (the 2025 hold, {F.HOLD_PCT}%), its 2024 ghost line {F.HOUSE24_YD:.2f} yards.
- The chart of 40 bettors is a seeded simulation of coin-flip bets at {F.ODDS} (facts.sim_paths), labelled as an
  illustration on screen.

## Figures and sources

- {F.AGA_NAME}, {F.AGA_PUB}: {F.AGA_URL}
- {F.AGAPR_NAME}, {F.AGAPR_PUB}: {F.AGAPR_URL}
- {F.AGA24_NAME}, {F.AGA24_PUB}: {F.AGA24_URL}
- {F.FOX_NAME}, {F.FOX_PUB}: {F.FOX_URL}
- {F.LSR_NAME}, {F.LSR_PUB}: {F.LSR_URL}
- {F.NCPG_NAME}, {F.NCPG_PUB}: {F.NCPG_URL}
- Leads not used as given: ESPN (Feb 2026; the page returns nothing to this machine, its headline matches AGA);
  Covers (Feb 2026; it has no hold figure and names no AGA research VP: the hold comes from the AGA tracker); Legal
  Sports Report 263300 (14 May 2026; uses AGA's later $16.89 billion commercial-only total; agrees on about 10.2% vs
  9.2%); the working title's "$10.20" (a rounding of 10.16%).

## Fonts

See fonts/LICENSES.txt: Big Shoulders Display (OFL), Barlow Condensed (OFL), Graduate (OFL), Bebas Neue (captions,
OFL).

## Music and sound

Synthesised by make_score.py (a round synth bass in eighths, a game-clock tick, a muted pluck figure of our own, a soft
pad, sub hits, a small bell; aerosol paint, broadcast blips, paper slips, clay chips, a spinning coin, a swish, the
stadium's night air and floodlight hum); effects by the skill's build_sfx.py. Nothing sampled, nothing licensed.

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
    assert PER == "$10.16" and HANDLE == "$166.94 billion" and REV == "$16.96 billion"
    nums = {"es": ("$10,16", "$100", "$166,94", "$16,96"), "pt": ("US$10,16", "US$100", "US$166,94", "US$16,96"),
            "hi": ("$10.16", "$100", "$166.94", "$16.96"), "id": ("$10,16", "$100", "$166,94", "$16,96"),
            "de": ("10,16 $", "100 $", "166,94 Mrd. $", "16,96 Mrd. $"), "fr": ("10,16 $", "100 $", "166,94 Md$", "16,96 Md$")}
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        a, b, c, d = nums[k]
        assert a in t and b in t and a in s and c in s and d in s, (k, t, s)
        assert "110" in s and "500" in s and ("9,18" in s or "9.18" in s) and "2025" in s, (k, s)
    meta = {
        "id": "182_sports_betting_10_percent", "format": "short", "pillar": "financing_traps", "speed": 1.0,
        "currency": "usd", "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": [f"{F.AGA_NAME} ({F.AGA_PUB}): {F.AGA_URL}", f"{F.AGAPR_NAME} ({F.AGAPR_PUB}): {F.AGAPR_URL}",
                    f"{F.AGA24_NAME} ({F.AGA24_PUB}): {F.AGA24_URL}", f"{F.FOX_NAME} ({F.FOX_PUB}): {F.FOX_URL}",
                    f"{F.LSR_NAME} ({F.LSR_PUB}): {F.LSR_URL}", f"{F.NCPG_NAME} ({F.NCPG_PUB}): {F.NCPG_URL}"],
        "thumbnail": {"big": PER, "line": "of every $100 bet. How?", "color": "gold"},
        "music": "audio/score.wav (synthesised by make_score.py: synth bass, game-clock tick, muted pluck, pad, a "
                 "small bell; aerosol paint, broadcast blips, paper slips, clay chips, a coin; nothing sampled)",
        "air": "Thu 21 Jan 2027 18:30 IST (Thu 21 Jan, 8:00 am ET)",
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
