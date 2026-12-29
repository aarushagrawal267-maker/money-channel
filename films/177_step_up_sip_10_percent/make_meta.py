"""Writes meta.json and credits.md for 177 from facts.py and checks the limits (title <= 60 characters, localised
titles <= 60, description < 5,000 bytes, 3-5 hashtags on the last line, no #shorts, 'not financial advice').

    python3 films/177_step_up_sip_10_percent/make_meta.py [thumb_t] [thumb_cut]
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

R = F.R
TITLE = f"Step-Up SIP: {R}10,000 a Month, {R}99 Lakh vs {R}1.97 Crore"

DESC = f"""Step-up SIP vs regular SIP: the same {R}10,000 monthly SIP for 20 years, at an assumed 12% a year, grows to about {R}98.9 lakh if it is never raised, but to about {R}1.97 crore if you raise it by 10% every year (a step-up or top-up SIP). The step-up does put in more money, about {R}68.7 lakh instead of {R}24 lakh, yet a flat SIP would need about 17% a year to reach the same {R}1.97 crore.

The lesson: tie your SIP to your salary. Each time your pay rises, raise your SIP too: how much you put in can move the result as much as chasing a higher return.

The numbers (an illustration, not a forecast):
- 12% a year taken as 1% a month, each payment at the end of the month, for 240 months.
- Flat: {R}10,000 x 240 = {R}{F.inr(F.FLAT_IN)} put in; value {R}{F.inr(F.FLAT_FV)} (about {R}98.9 lakh; {R}99 lakh rounded).
- Step-up of 10% a year: {R}10,000 a month in year 1, {R}11,000 in year 2, {R}12,100 in year 3 ... {R}{F.inr(F.SIP_Y20)} in year 20; {R}{F.inr(F.STEP_IN)} put in; value {R}{F.inr(F.STEP_FV)} (about {R}1.97 crore).
- To reach {R}1.97 crore, a flat {R}10,000 SIP would need 1.41% a month, about {F.MATCH_YR_PCT:.1f}% a year in the same convention.
- If each payment is made at the start of the month instead (as many online calculators assume, AMFI's included), the results are about {R}99.9 lakh and {R}1.99 crore: the same story.
- Real returns change from year to year and can be negative; mutual funds have no fixed rate of return.

On screen, to scale: a step's height = that year's monthly SIP; 1 block = {R}1 lakh.

Sources:
- Own calculation with the formulas above (checked 28 Dec 2026; also checked month by month).
- AMFI, Mutual Funds Sahi Hai, Step-Up SIP Calculator ({F.AMFI_PUB}): {F.AMFI_URL} (method check: its worked example is reproduced with the same monthly maths)

Visuals: drawn for this video (no photos, no logos).
For education only. Not financial advice.

#StepUpSIP #SIP #MutualFunds #PersonalFinance #Investing"""

LOC = {
    "es": ("SIP escalonado: \u20b910.000 al mes, \u20b999 lakh vs \u20b91,97 crore",
           "El mismo SIP de \u20b910.000 al mes durante 20 a\u00f1os, con un 12% anual supuesto: sin subirlo llega a "
           "unos \u20b998,9 lakh; subi\u00e9ndolo un 10% cada a\u00f1o (SIP escalonado) llega a unos \u20b91,97 crore. "
           "Se aporta m\u00e1s (\u20b968,7 lakh frente a \u20b924 lakh), pero un SIP fijo necesitar\u00eda cerca de un "
           "17% anual para igualarlo. Lecci\u00f3n: ata tu SIP a tu sueldo. Ilustraci\u00f3n; rentabilidad no "
           "garantizada. No es asesoramiento financiero."),
    "pt": ("SIP progressivo: \u20b910.000 por m\u00eas, \u20b999 lakh vs \u20b91,97 crore",
           "O mesmo SIP de \u20b910.000 por m\u00eas durante 20 anos, com 12% ao ano (suposi\u00e7\u00e3o): sem aumento "
           "chega a cerca de \u20b998,9 lakh; com aumento de 10% a cada ano (SIP progressivo) chega a cerca de "
           "\u20b91,97 crore. Investe-se mais (\u20b968,7 lakh contra \u20b924 lakh), mas um SIP fixo precisaria de "
           "cerca de 17% ao ano para chegar l\u00e1. Li\u00e7\u00e3o: ligue o seu SIP ao seu sal\u00e1rio. "
           "Ilustra\u00e7\u00e3o; retornos n\u00e3o garantidos. N\u00e3o \u00e9 aconselhamento financeiro."),
    "hi": ("\u0938\u094d\u091f\u0947\u092a-\u0905\u092a SIP: \u20b910,000 \u092e\u0939\u0940\u0928\u093e, \u20b999 "
           "\u0932\u093e\u0916 \u092c\u0928\u093e\u092e \u20b91.97 \u0915\u0930\u094b\u0921\u093c",
           "\u0935\u0939\u0940 \u20b910,000 \u092e\u0939\u0940\u0928\u0947 \u0915\u0940 SIP, 20 \u0938\u093e\u0932, "
           "12% \u0938\u093e\u0932\u093e\u0928\u093e (\u092e\u093e\u0928\u0915\u0930): \u092c\u093f\u0928\u093e "
           "\u092c\u0922\u093c\u093e\u090f \u0932\u0917\u092d\u0917 \u20b998.9 \u0932\u093e\u0916; \u0939\u0930 "
           "\u0938\u093e\u0932 10% \u092c\u0922\u093c\u093e\u0928\u0947 \u092a\u0930 (\u0938\u094d\u091f\u0947\u092a-"
           "\u0905\u092a SIP) \u0932\u0917\u092d\u0917 \u20b91.97 \u0915\u0930\u094b\u0921\u093c\u0964 "
           "\u0928\u093f\u0935\u0947\u0936 \u091c\u093c\u094d\u092f\u093e\u0926\u093e \u0939\u094b\u0924\u093e "
           "\u0939\u0948 (\u20b968.7 \u0932\u093e\u0916 \u092c\u0928\u093e\u092e \u20b924 \u0932\u093e\u0916), "
           "\u092a\u0930 \u092b\u093c\u094d\u0932\u0948\u091f SIP \u0915\u094b \u0907\u0924\u0928\u093e "
           "\u092c\u0928\u0928\u0947 \u0915\u0947 \u0932\u093f\u090f \u0932\u0917\u092d\u0917 17% "
           "\u0938\u093e\u0932\u093e\u0928\u093e \u091a\u093e\u0939\u093f\u090f\u0964 \u0938\u0940\u0916: "
           "\u0905\u092a\u0928\u0940 SIP \u0915\u094b \u0905\u092a\u0928\u0940 \u0938\u0948\u0932\u0930\u0940 "
           "\u0938\u0947 \u091c\u094b\u0921\u093c\u093f\u090f\u0964 \u092f\u0939 \u0909\u0926\u093e\u0939\u0930\u0923 "
           "\u0939\u0948; \u0930\u093f\u091f\u0930\u094d\u0928 \u0915\u0940 \u0917\u093e\u0930\u0902\u091f\u0940 "
           "\u0928\u0939\u0940\u0902, \u0935\u093f\u0924\u094d\u0924\u0940\u092f \u0938\u0932\u093e\u0939 "
           "\u0928\u0939\u0940\u0902\u0964"),
    "id": ("SIP Step-Up: \u20b910.000 per Bulan, \u20b999 Lakh vs \u20b91,97 Crore",
           "SIP yang sama, \u20b910.000 per bulan selama 20 tahun dengan asumsi 12% per tahun: tanpa dinaikkan menjadi "
           "sekitar \u20b998,9 lakh; dinaikkan 10% setiap tahun (SIP step-up) menjadi sekitar \u20b91,97 crore. "
           "Setorannya lebih besar (\u20b968,7 lakh vs \u20b924 lakh), tetapi SIP tetap butuh sekitar 17% per tahun "
           "untuk menyamainya. Pelajaran: kaitkan SIP dengan gaji Anda. Ilustrasi; imbal hasil tidak dijamin. Bukan "
           "nasihat keuangan."),
    "de": ("Step-up-SIP: \u20b910.000 im Monat, \u20b999 Lakh vs. \u20b91,97 Crore",
           "Derselbe Sparplan (SIP) mit \u20b910.000 im Monat \u00fcber 20 Jahre, bei angenommenen 12% im Jahr: "
           "unver\u00e4ndert w\u00e4chst er auf etwa \u20b998,9 Lakh, j\u00e4hrlich um 10% erh\u00f6ht (Step-up-SIP) "
           "auf etwa \u20b91,97 Crore. Man zahlt mehr ein (\u20b968,7 Lakh statt \u20b924 Lakh), doch ein fester Plan "
           "br\u00e4uchte rund 17% im Jahr, um gleichzuziehen. Lehre: Koppeln Sie den Sparplan an Ihr Gehalt. "
           "Beispielrechnung; Renditen nicht garantiert. Keine Finanzberatung."),
    "fr": ("SIP progressif : 10 000 \u20b9/mois, 99 lakh \u20b9 vs 1,97 crore \u20b9",
           "Le m\u00eame SIP de 10 000 \u20b9 par mois pendant 20 ans, \u00e0 12 % par an (hypoth\u00e8se) : sans "
           "hausse, il atteint environ 98,9 lakh \u20b9 ; augment\u00e9 de 10 % chaque ann\u00e9e (SIP progressif), "
           "environ 1,97 crore \u20b9. On verse davantage (68,7 lakh \u20b9 contre 24 lakh \u20b9), mais un SIP fixe "
           "devrait rapporter environ 17 % par an pour l'\u00e9galer. Le\u00e7on : liez votre SIP \u00e0 votre "
           "salaire. Illustration ; rendements non garantis. Ce n'est pas un conseil financier."),
}

TAGS = ["step up sip", "step-up sip calculator", "top up sip", "sip calculator", "step up sip vs normal sip",
        "sip 10000 per month for 20 years", "10 percent step up sip", "increase sip every year", "sip with salary hike",
        "mutual fund sip", "sip returns", "compounding", "personal finance india", "money math",
        "investing for beginners india"]

CREDITS = f"""# Credits: 177_step_up_sip_10_percent ("{TITLE}")

## Images

- No photos. Everything is drawn for this video (no licence needed): the sandstone stepwell wall and its flights,
  the black granite plaques with gold-leaf and ivory letters, the red-ochre paint, the stair, the two pillars of
  blocks, the niches, the water and the dawn sky. No logo or brand artwork anywhere.
- Drawn to scale: the stair has one step per year, its height = that year's monthly SIP (flat: all 20 at
  {R}10,000; step-up: {R}10,000 x 1.1^k up to {R}{F.inr(F.SIP_Y20)}, 6.12 x the first step). The pillars: 1 block =
  {R}1 lakh, 6 blocks a course: FLAT 24 plain + 74.93 gilded = 98.93 blocks; STEP-UP 68.73 plain + 128.19 gilded =
  196.92 blocks. The dashed outline on the flat pillar rises to the step-up pillar's height (what a flat SIP at
  about {F.MATCH_YR_PCT:.1f}% a year would reach).

## Figures and sources

- Every figure is an illustration computed in facts.py (asserted): 12% a year taken as 1% a month, payments at the
  end of each month, 240 months. Flat {R}{F.inr(F.FLAT_FV)} from {R}{F.inr(F.FLAT_IN)}; step-up {R}{F.inr(F.STEP_FV)}
  from {R}{F.inr(F.STEP_IN)}; matching flat rate 1.4093% a month.
- AMFI, Mutual Funds Sahi Hai, Step-Up SIP Calculator ({F.AMFI_PUB}): {F.AMFI_URL} (opened 28 Dec 2026; its worked
  example is reproduced exactly with the same monthly maths and start-of-month payments; the disclaimers quoted).

## Fonts

See fonts/LICENSES.txt: Halant (Indian Type Foundry, OFL), Martel Sans (Dan Reynolds / Mathieu Reguer, OFL),
Amita (Eduardo Rodriguez Tunni, Modular Infotech, Brian J. Bonislawsky, OFL; installed, not on screen), Bebas Neue (captions, OFL).

## Music and sound

Synthesised by make_score.py (a tanpura drone, a low pad, struck-string plucks, stone clacks, water drips, the
morning air); effects by the skill's build_sfx.py. Nothing sampled, nothing licensed.

## Voice

Chatterbox (open model, /home/user/tts-venv), checked line by line with Whisper small.en and medium.en.
"""


def main():
    thumb_t = float(sys.argv[1]) if len(sys.argv) > 1 else 1.6
    thumb_cut = float(sys.argv[2]) if len(sys.argv) > 2 else 0.67
    assert len(TITLE) <= 60, len(TITLE)
    assert "#shorts" not in (TITLE + DESC).lower()
    assert "Not financial advice" in DESC
    assert len(DESC.encode()) < 5000, len(DESC.encode())
    tags_line = DESC.strip().splitlines()[-1]
    assert 3 <= len(re.findall(r"#\w+", tags_line)) <= 5 and tags_line.startswith("#"), tags_line
    for k, (t, s) in LOC.items():
        assert len(t) <= 60, (k, len(t), t)
        assert "99" in t and "1" in t and "97" in t and "\u20b9" in t, (k, t)
        for v in ("98", "68", "24", "17%" if k not in ("fr",) else "17 %", "\u20b9"):
            assert v in s, (k, v)
    meta = {
        "id": "177_step_up_sip_10_percent", "format": "short", "pillar": "money_math", "speed": 1.0,
        "currency": "inr", "title": TITLE, "description": DESC, "tags": TAGS,
        "localizations": {k: {"title": t, "summary": s} for k, (t, s) in LOC.items()},
        "sources": [f"{F.OWN_NAME} ({F.OWN_PUB})", f"{F.AMFI_NAME} ({F.AMFI_PUB}): {F.AMFI_URL}"],
        "thumbnail": {"big": f"{R}1.97 CRORE", "line": f"vs {R}99 lakh, same {R}10,000 SIP", "color": "gold"},
        "music": "audio/score.wav (synthesised by make_score.py: a tanpura drone, a low pad, struck-string plucks "
                 "that sonify the stair, stone clacks, water drips, the morning air; nothing sampled)",
        "air": "Tue 19 Jan 2027 22:30 IST (Tue 19 Jan, 12:00 pm ET)",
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
