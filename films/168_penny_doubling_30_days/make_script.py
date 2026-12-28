"""Writes script.json for 168 from facts.py (every on-screen string comes from there).

    python3 films/168_penny_doubling_30_days/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "A Penny Doubled for 30 Days: Only $5,243 on Day 20"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="$5.37 million on day 30.",
             spoken="Five point three seven million dollars on day thirty.",
             hero="frame 0, THE COURT AFTER HOURS: a school sports hall's honey-maple floor at night from above, warm "
                  "high-bay light, glossy varnish, painted court lines; WHY SO LITTLE / ON DAY 20? in white court paint; "
                  "DAY 30 $5,368,709.12 in gold varsity paint (flares on 'Five'), DAY 20 $5,242.88 under it",
             typed=J(F.Q_TXT + [F.KICK, F.D30_LBL, F.D30_BIG, F.D20_LBL, F.D20_BIG, F.HOOK_SRC]), gap_after=0.15),
        dict(id=2, text="But only $5,243 on day 20.",
             spoken="But only five thousand two hundred forty-three on day twenty.",
             hero="the camera eases down to DAY 20 $5,242.88; a yellow court-paint ring closes round it on 'five thousand'",
             typed="", gap_after=0.45)]),
    ("T02_penny", [
        dict(id=3, text="It's one penny, doubled every day.",
             spoken="It's one penny, doubled every day.",
             hero="close on one copper penny on the maple; the camera pulls back as 2, 4, 8, 16 pennies land beside it "
                  "(days 2-5, 1¢ 2¢ 4¢ 8¢ 16¢) on 'doubled every day'",
             typed=J([F.PEN_HEAD] + [f"{d} {v}" for d, v in F.PEN_DAYS]), gap_after=0.12),
        dict(id=4, text="Day 1: one cent. Day 10: about $5.",
             spoken="Day one: one cent. Day ten: about five dollars.",
             hero="DAY 1: $0.01 on 'one'; DAY 10 $5.12 on 'ten': 512 pennies sweep in, 32 x 16, to scale",
             typed=J([F.D1_ROW, F.D10_LBL, F.D10_BIG, F.D10_SUB]), gap_after=0.45)]),
    ("T03_floor", [
        dict(id=5, text="Make day 20's pile one domino.",
             spoken="Make day twenty's pile one domino.",
             hero="whip right to the domino floor: one ivory domino stands in a pool of light and falls flat on "
                  "'domino'; 1 DOMINO = DAY 20 = $5,242.88",
             typed=J([F.DOM_LBL, F.DOM5_EQ, F.DOM5_SUB, F.DOM_EQ]), gap_after=0.12),
        dict(id=6, text="Day 30 is 1,024 of them.",
             spoken="Day thirty is one thousand and twenty-four of them.",
             hero="TRUE SCALE: the camera pulls back as 1,024 dominoes stand up row by row, 32 x 32; 1,024 DOMINOES = "
                  "DAY 30 lands on 'one thousand'",
             typed=J([F.FIELD_BIG, F.FIELD_TXT, F.FIELD_SUB]), gap_after=0.12),
        dict(id=7, text="By day 25, just one row.",
             spoken="By day twenty-five, just one row.",
             hero="the top row falls in a doubling run (2, 4, 8, 16, 32); DAY 25 $167,772.16 3.1% OF DAY 30",
             typed=J(F.READ[25]), gap_after=0.12),
        dict(id=8, text="Day 29: half the floor.",
             spoken="Day twenty-nine: half the floor.",
             hero="rows fall in waves (64, 128, 256, 512) to the halfway line; DAY 29 $2,684,354.56 50% OF DAY 30",
             typed=J(F.READ[29]), gap_after=0.12),
        dict(id=9, text="The last day doubles it again.",
             spoken="The last day doubles it again.",
             hero="the whole lower half (512) goes down in one wave, gold, on 'doubles'; DAY 30 $5,368,709.12 100%",
             typed=J(F.READ[30]), gap_after=0.12),
        dict(id=10, text="Half arrives on the last day, about 97% in the last five.",
             spoken="Half arrives on the last day, about ninety-seven percent in the last five.",
             hero="the gold half glows: DAY 30 ALONE: 50% on 'Half'; then everything below row 1 is boxed: DAYS 26-30: "
                  "96.9% on 'ninety-seven', DAYS 1-25: 3.1% beside the top row",
             typed=J([F.S_LAST, F.S_LAST5, F.S_REST, F.CALC_SRC]), gap_after=0.45)]),
    ("T04_real", [
        dict(id=11, text="Real money doesn't double daily.",
             spoken="Real money doesn't double daily.",
             hero="up the court to REAL MONEY: x2 EVERY DAY, struck through in red court paint on 'doesn't'",
             typed=J([F.REAL_HEAD, F.REAL_STRIKE]), gap_after=0.12),
        dict(id=12, text="At 7% a year, it doubles about every 10 years.",
             spoken="At seven percent a year, it doubles about every ten years.",
             hero="RULE OF 72: 7% PER YEAR on 'seven percent', 72 / 7 = 10.3 YEARS on 'ten years'; EXACT 10.2, EXAMPLE "
                  "RATE NOT A PROMISE; SEC INVESTOR.GOV",
             typed=J([F.R72_HEAD, F.R72_RATE, F.R72_EQ, F.R72_EXACT, F.R72_SRC]), gap_after=0.12),
        dict(id=13, text="So the biggest doublings come decades in.",
             spoken="So the biggest doublings come decades in.",
             hero="$10,000 AT 7% A YEAR (illustration): five painted bars to scale land in turn, $10,000 ... $149,745 at "
                  "year 40",
             typed=J([F.BARS_HEAD, F.BARS_NOTE] + [f"{a} {b}" for a, b in zip(F.BAR_LBL, F.BAR_VAL)]), gap_after=0.45)]),
    ("T05_lesson", [
        dict(id=14, text="Compounding pays the most at the end, so stopping early costs the most.",
             spoken="Compounding pays the most at the end, so stopping early costs the most.",
             hero="the last bar's top section lights gold: LAST 10 YEARS: +$73,622, ALMOST HALF (49.2%) on 'end'",
             typed=J([F.LAST10_TXT, F.LAST10_SUB]), gap_after=0.2),
        dict(id=15, text="Quit on day 20, and you miss", spoken="Quit on day twenty, and you miss",
             hero="the camera whips back across the court to the frame-0 hook: DAY 30 $5,368,709.12 (the loop into line 1)",
             typed="", gap_after=0.0)]),
]

calc = (f"{F.CALC_NAME} (the brief's lead; exact Decimal arithmetic, asserted in facts.py)")
notes = [
    f"$5.37 million on day 30: {calc}: day 30 = $0.01 x 2^29 = {F.D30_BIG}. On screen in full; spoken rounded to 5.37 "
    f"million (asserted). Also on screen at frame 0: DAY 20 {F.D20_BIG} ($0.01 x 2^19).",
    f"But only $5,243 on day 20: {calc}: day 20 = {F.D20_BIG}, spoken rounded to 5,243 (asserted).",
    f"It's one penny, doubled every day: the premise. Days 1-5: 1, 2, 4, 8, 16 cents = 1, 2, 4, 8, 16 pennies drawn "
    f"(asserted).",
    f"Day 1: one cent. Day 10: about $5: {calc}: day 1 = $0.01, day 10 = $0.01 x 2^9 = {F.D10_BIG} = {F.PENNIES10} "
    f"pennies, drawn to scale as {F.PEN_COLS} x {F.PEN_ROWS} (asserted).",
    f"Make day 20's pile one domino: scale device; one domino = day 20 = {F.D20_BIG}.",
    f"Day 30 is 1,024 of them: {calc}: day 30 / day 20 = 2^10 = {F.DOMINOES:,} (asserted), drawn as a {F.COLS} x "
    f"{F.ROWS} field of dominoes.",
    f"By day 25, just one row: {calc}: day 25 = {F.READ[25][1]} = 32 dominoes = one row of 32; 3.125% of day 30, "
    f"shown 3.1% (asserted).",
    f"Day 29: half the floor: {calc}: day 29 = {F.READ[29][1]} = 512 dominoes = 50% of day 30 (asserted).",
    f"The last day doubles it again: {calc}: day 30 = 2 x day 29 = {F.READ[30][1]} (asserted).",
    f"Half arrives on the last day, about 97% in the last five: {calc}: (day 30 - day 29) / day 30 = 50%; (day 30 - "
    f"day 25) / day 30 = 96.875%, shown 96.9%, said 'about ninety-seven percent'; days 1-25 = 3.125%, shown 3.1% "
    f"(asserted).",
    "Real money doesn't double daily: general fact (a doubling every day is 100% a day); the next line gives the "
    "example rate.",
    f"At 7% a year, it doubles about every 10 years: Rule of 72 from {F.SEC_NAME}, undated page read "
    f"{F.AS_OF:%d %b %Y} ('Simply divide the number 72 by your investment's expected rate of return (interest rate)'), "
    f"{F.SEC_URL}; also {F.NE_NAME}, undated, read {F.AS_OF:%d %b %Y}, {F.NE_URL}. 72 / 7 = {F.R72:.2f} -> 10.3; exact "
    f"ln 2 / ln 1.07 = {F.EXACT:.2f} -> 10.2 (asserted). 7% is an EXAMPLE RATE, labelled NOT A PROMISE on screen.",
    f"So the biggest doublings come decades in: ILLUSTRATION, $10,000 at 7% a year compounded yearly: "
    f"{', '.join(f'year {y} {v}' for y, v in zip(F.YEARS, F.BAR_VAL))} (= 10,000 x 1.07^years, asserted); each "
    f"decade adds more than the one before (asserted).",
    f"Compounding pays the most at the end, so stopping early costs the most: the lesson. On screen: year 40 - year 30 = "
    f"$73,622, {F.LAST10_SHARE:.1f}% of the year-40 balance, shown ALMOST HALF (49.2%) (asserted).",
    "Quit on day 20, and you miss: loops into line 1 ($5.37 million on day 30).",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
