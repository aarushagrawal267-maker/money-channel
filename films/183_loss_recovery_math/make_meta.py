"""Writes meta.json and credits.md for 183 from facts.py and checks the limits (title <= 60 characters, localised
titles <= 60, description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/183_loss_recovery_math/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Lose 50%, Need 100%: The Stock Market Recovery Math"
P, L_, R = F.pts(F.PEAK), F.pts(F.LOW), F.pts(F.REC)             # 1,565.15 / 676.53 / 1,569.19
FALL = f"{F.FALL_PCT:.1f}%"                                      # 56.8%
NEED = f"{F.NEED_PCT:.0f}%"                                      # 131%

DESC = f"""Why does a 50% loss need a 100% gain to recover? Lose half and $100 becomes $50, so getting back to $100 means doubling what's left. The S&P 500 shows it: from a record close of {P} on Oct 9, 2007, it fell {FALL} to {L_} on Mar 9, 2009, so it needed +{NEED} just to get back to even, and it only closed at a new record ({R}) on Mar 28, 2013, about 5{F.HALF} years after the old high.

The lesson: the deeper the fall, the steeper the climb back (-10% needs +11%, -20% needs +25%, -50% needs +100%), so the big loss is the one to avoid: spread your money, never invest borrowed money, and keep cash you'll need soon out of stocks. No stock tips here.

The numbers (on screen, to scale: height on the wall = money):
- S&P 500 price index, daily closes (no dividends): {P} on Oct 9, 2007 (record close); {L_} on Mar 9, 2009 (low close); {R} on Mar 28, 2013 (the first close above the old record). The route of holds uses the month-end closes in between.
- Fall: ({P} - {L_}) / {P} = {FALL}. Gain needed: {P} / {L_} = {F.NEED_X:.2f}x = +{F.NEED_PCT:.1f}%. Oct 9, 2007 to Mar 28, 2013 = {F.GONE_DAYS:,} days, about 5{F.HALF} years.
- The rule: after a loss of L%, getting back needs 1 / (1 - L) - 1: 10% -> 11.1%, 20% -> 25%, 50% -> 100%.

Sources:
- {F.SPX_NAME}, {F.SPX_PUB}: {F.SPX_URL}
- {F.NPR_NAME}, {F.NPR_PUB}: {F.NPR_URL}
- {F.NBC_NAME}, {F.NBC_PUB}: {F.NBC_URL}
- {F.STK_NAME}, {F.STK_PUB}: {F.STK_URL}
- {F.SEC_NAME}, {F.SEC_PUB}: {F.SEC_URL}
- {F.INV_NAME}, {F.INV_PUB}: {F.INV_URL}

No photos: the climbing wall, the holds, the tape and the lettering are drawn for this video. Not affiliated with or endorsed by S&P Dow Jones Indices.

For education only. Not financial advice.

#StockMarket #Investing #SP500 #PersonalFinance #MoneyLessons"""

TAGS = ["stock market recovery math", "lose 50% need 100%", "how long to recover from a stock market crash",
        "S&P 500 2008 crash recovery", "131% to break even", "loss recovery formula", "percentage loss vs gain",
        "S&P 500 record 2013", "stock market crash 2008", "diversification", "investing basics", "personal finance",
        "financial literacy", "money lessons"]

LOC = {
    "es": ("Pierde 50 %, necesitas 100 %: la matemática de la bolsa",
           "Si pierdes la mitad, $100 se vuelven $50 y para volver a $100 hay que duplicar lo que queda: +100 %. El "
           "S&P 500 lo muestra: de su cierre récord de 1.565,15 (9 oct 2007) cayó un 56,8 % hasta 676,53 (9 mar "
           "2009), así que necesitó +131 % solo para volver a empatar, y no marcó un nuevo récord hasta el 28 de "
           "marzo de 2013, unos 5 años y medio después. Lección: la gran pérdida es la que hay que evitar. No es "
           "asesoramiento financiero."),
    "pt": ("Perdeu 50%, precisa de 100%: a matemática da bolsa",
           "Se você perde metade, US$100 viram US$50, e voltar a US$100 exige dobrar o que sobrou: +100%. O S&P 500 "
           "mostra isso: do fechamento recorde de 1.565,15 (9 out 2007) caiu 56,8% até 676,53 (9 mar 2009), então "
           "precisou de +131% só para empatar, e só fechou em novo recorde em 28 de março de 2013, cerca de 5 anos e "
           "meio depois. Lição: a grande perda é a que deve ser evitada. Não é recomendação financeira."),
    "hi": ("50% \u0918\u093e\u091f\u093e, 100% \u091a\u093e\u0939\u093f\u090f: \u0936\u0947\u092f\u0930 "
           "\u092c\u093e\u091c\u093c\u093e\u0930 \u0930\u093f\u0915\u0935\u0930\u0940 \u0915\u093e \u0917\u0923\u093f\u0924",
           "\u0906\u0927\u093e \u0917\u0902\u0935\u093e\u0928\u0947 \u092a\u0930 $100 \u0915\u0947 $50 \u0930\u0939 "
           "\u091c\u093e\u0924\u0947 \u0939\u0948\u0902, \u0914\u0930 \u0935\u093e\u092a\u0938 $100 \u0924\u0915 "
           "\u092a\u0939\u0941\u0901\u091a\u0928\u0947 \u0915\u0947 \u0932\u093f\u090f \u092c\u091a\u0947 \u0939\u0941\u090f "
           "\u092a\u0948\u0938\u0947 \u0915\u094b \u0926\u094b\u0917\u0941\u0928\u093e \u0915\u0930\u0928\u093e "
           "\u092a\u0921\u093c\u0924\u093e \u0939\u0948: +100%\u0964 S&P 500 \u0907\u0938\u0915\u093e "
           "\u0909\u0926\u093e\u0939\u0930\u0923 \u0939\u0948: 9 \u0905\u0915\u094d\u091f\u0942\u092c\u0930 2007 "
           "\u0915\u0947 \u0930\u093f\u0915\u0949\u0930\u094d\u0921 \u0915\u094d\u0932\u094b\u091c\u093c 1,565.15 "
           "\u0938\u0947 \u092f\u0939 56.8% \u0917\u093f\u0930\u0915\u0930 9 \u092e\u093e\u0930\u094d\u091a 2009 "
           "\u0915\u094b 676.53 \u092a\u0930 \u0906 \u0917\u092f\u093e, \u0907\u0938\u0932\u093f\u090f \u092c\u0930\u093e\u092c\u0930\u0940 "
           "\u092a\u0930 \u0932\u094c\u091f\u0928\u0947 \u0915\u0947 \u0932\u093f\u090f +131% "
           "\u091a\u093e\u0939\u093f\u090f \u0925\u093e, \u0914\u0930 \u0928\u092f\u093e \u0930\u093f\u0915\u0949\u0930\u094d\u0921 "
           "28 \u092e\u093e\u0930\u094d\u091a 2013 \u0915\u094b \u0939\u0940 \u092c\u0928\u093e, \u0932\u0917\u092d\u0917 "
           "\u0938\u093e\u0922\u093c\u0947 5 \u0938\u093e\u0932 \u092c\u093e\u0926\u0964 \u0938\u092c\u0915: \u092c\u0921\u093c\u0947 "
           "\u0918\u093e\u091f\u0947 \u0938\u0947 \u092c\u091a\u0947\u0902\u0964 \u092f\u0939 \u0935\u093f\u0924\u094d\u0924\u0940\u092f "
           "\u0938\u0932\u093e\u0939 \u0928\u0939\u0940\u0902 \u0939\u0948\u0964"),
    "id": ("Rugi 50%, Butuh 100%: Matematika Pemulihan Pasar Saham",
           "Rugi separuh, $100 jadi $50, dan untuk kembali ke $100 sisanya harus berlipat dua: +100%. S&P 500 "
           "menunjukkannya: dari penutupan rekor 1.565,15 (9 Okt 2007) indeks turun 56,8% ke 676,53 (9 Mar 2009), "
           "jadi butuh +131% hanya untuk balik modal, dan baru ditutup di rekor baru pada 28 Maret 2013, sekitar 5,5 "
           "tahun kemudian. Pelajaran: kerugian besar itulah yang harus dihindari. Bukan nasihat keuangan."),
    "de": ("50 % Verlust, 100 % nötig: die Mathe der Börsenerholung",
           "Wer die Hälfte verliert, hat aus 100 $ nur noch 50 $, und zurück auf 100 $ heißt: den Rest verdoppeln, "
           "+100 %. Der S&P 500 zeigt es: vom Rekordschluss 1.565,15 (9. Okt. 2007) fiel er um 56,8 % auf 676,53 (9. "
           "März 2009), brauchte also +131 %, nur um wieder auf null zu kommen, und schloss erst am 28. März 2013 auf "
           "einem neuen Rekord, rund 5,5 Jahre später. Lektion: Den großen Verlust gilt es zu vermeiden. Keine "
           "Finanzberatung."),
    "fr": ("Perdre 50 %, devoir gagner 100 % : les maths de la Bourse",
           "Perdre la moitié, c'est passer de 100 $ à 50 $, et revenir à 100 $ demande de doubler ce qui reste : "
           "+100 %. Le S&P 500 le montre : de sa clôture record de 1 565,15 (9 oct. 2007), il a chuté de 56,8 % "
           "jusqu'à 676,53 (9 mars 2009), il lui fallait donc +131 % rien que pour revenir à l'équilibre, et il n'a "
           "clôturé à un nouveau record que le 28 mars 2013, environ 5 ans et demi plus tard. Leçon : c'est la grosse "
           "perte qu'il faut éviter. Ce n'est pas un conseil financier."),
}

CREDITS = f"""# Credits: 183_loss_recovery_math ("{TITLE}")

## Images

- No photos. Everything is drawn for this video (no licence needed): the climbing wall (textured plywood panels,
  T-nuts, resin holds of no brand, birch volumes, chalk, crash mats), the S&P 500 route of orange holds and its rope,
  the green panels and red tape outlines, the tape bars and tags, the vinyl lettering.
- No gym, hold maker, index provider or other logo is drawn.
- Drawn to scale: height on the wall = money (1% of the old high = 40 px, floor = 0). The route of holds is the S&P
  500's real closes: {P} (Oct 9, 2007), the month-end closes, {L_} (Mar 9, 2009) and {R} (Mar 28, 2013), placed by
  date. At the low, {F.LEFT_PCT:.1f}% of the old high was left; that panel stacked {F.NEED_X:.2f} times reaches the
  old high (+{F.NEED_PCT:.0f}%). The ladder's bars are to scale in percentage points.

## Figures and sources

- {F.SPX_NAME}, {F.SPX_PUB}: {F.SPX_URL}
- {F.NPR_NAME}, {F.NPR_PUB}: {F.NPR_URL}
  (npr.org refuses this machine; read in NPR's syndicated copy on KUNC:
  https://www.kunc.org/npr-news/2013-03-28/1-569-s-p-500-closes-at-all-time-high-rising-above-oct-2007-mark)
- {F.NBC_NAME}, {F.NBC_PUB}: {F.NBC_URL}
- {F.STK_NAME}, {F.STK_PUB}: {F.STK_URL}
- {F.SEC_NAME}, {F.SEC_PUB}: {F.SEC_URL}
- {F.INV_NAME}, {F.INV_PUB}: {F.INV_URL}
- Leads: NPR (1,569 record on Mar 28, 2013, above the Oct 9, 2007 record): confirmed; Stacker (56.8%, Oct 9, 2007 to
  Mar 9, 2009): confirmed, the page is dated Aug 11, 2026 (the lead called it undated) and has no index values (676.53
  comes from the S&P DJI closes); own calculation 1,565.15 / 676.53 = 2.31 (+131%): confirmed. S&P Dow Jones
  Indices' own site (spglobal.com) answers 403 to this machine, so its closes were read through Yahoo Finance's ^GSPC
  history and cross-checked with NPR and NBC/Reuters.

## Fonts

See fonts/LICENSES.txt: Bricolage Grotesque (OFL), Shantell Sans (OFL), Bebas Neue (captions, OFL).

## Music and sound

Synthesised by make_score.py (a round synth bass in eighths, a carabiner tick, a muted pluck figure of our own that
steps down on the fall and climbs after it, a soft pad, sub hits, a small bell; vinyl squeegee, cloth-tape rips, hold
knocks, a rope's rustle, a panel peeling off onto the mats, a pulley's whir, a carabiner clink, the gym's night air);
effects by the skill's build_sfx.py. Nothing sampled, nothing licensed.

## Voice

Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and medium.en.
"""


def main():
    thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 1.2
    thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    assert len(TITLE) <= 60, len(TITLE)
    assert "#shorts" not in (TITLE + DESC).lower()
    assert "Not financial advice" in DESC
    assert len(DESC.encode()) < 5000, len(DESC.encode())
    tags_line = DESC.strip().splitlines()[-1]
    assert 3 <= len(re.findall(r"#\w+", tags_line)) <= 5 and tags_line.startswith("#"), tags_line
    assert (P, L_, R, FALL, NEED) == ("1,565.15", "676.53", "1,569.19", "56.8%", "131%")
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        assert "50" in t and "100" in t, (k, t)
        assert "131" in s and ("56,8" in s or "56.8" in s), (k, s)
        assert "2013" in s and ("676,53" in s or "676.53" in s) and ("1.565,15" in s or "1,565.15" in s or
                                                                     "1 565,15" in s), (k, s)
        assert ("$100" in s or "100 $" in s) and ("$50" in s or "50 $" in s), (k, s)
    meta = {
        "id": "183_loss_recovery_math", "format": "short", "pillar": "markets", "speed": 1.0,
        "currency": "usd", "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": [f"{F.SPX_NAME} ({F.SPX_PUB}): {F.SPX_URL}", f"{F.NPR_NAME} ({F.NPR_PUB}): {F.NPR_URL}",
                    f"{F.NBC_NAME} ({F.NBC_PUB}): {F.NBC_URL}", f"{F.STK_NAME} ({F.STK_PUB}): {F.STK_URL}",
                    f"{F.SEC_NAME} ({F.SEC_PUB}): {F.SEC_URL}", f"{F.INV_NAME} ({F.INV_PUB}): {F.INV_URL}"],
        "thumbnail": {"big": f"+{NEED}", "line": "just to get back to even?", "color": "green"},
        "music": "audio/score.wav (synthesised by make_score.py: synth bass, carabiner tick, muted pluck, pad, a small "
                 "bell; vinyl squeegee, tape rips, hold knocks, rope, panel peel and thud, pulley; nothing sampled)",
        "air": "Thu 21 Jan 2027 22:30 IST (Thu 21 Jan, 12:00 pm ET)",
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
