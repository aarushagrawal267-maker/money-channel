"""Writes script.json for 184 from facts.py (every on-screen string comes from there).

    python3 films/184_tax_refund_3366/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Is a Big Tax Refund Good? The Average Was $3,366"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="$3,366: the average IRS refund in 2026. Good news?",
             spoken="Three thousand three hundred sixty-six dollars: the average IRS refund in twenty twenty-six. "
                    "Good news?",
             hero="frame 0, THE CLOCK ROOM AT NIGHT: inside a brick clock tower behind the lit opal-glass dial; "
                  "$3,366 in black enamel across the glowing dial, AVERAGE TAX REFUND / 2026 FILING SEASON, THROUGH "
                  "OCT 16, 2026; IS A BIG REFUND GOOD NEWS? in cream sign paint on the brick below",
             typed=J([F.A_KICK, F.A_BIG, F.A_NOTE, F.A_Q1, F.A_Q2]), gap_after=0.3)]),
    ("T02_season", [
        dict(id=2, text="Averaged over 110.8 million refunds.",
             spoken="Averaged over a hundred ten point eight million refunds.",
             hero="down-left to the keeper's board on the brick: THE 2026 FILING SEASON; 110.8 MILLION REFUNDS SENT "
                  "lands on 'million' (a brass plate)",
             typed=J([F.B_HEAD, F.B_REF, F.B_REF2, F.B_SRC]), gap_after=0.25),
        dict(id=3, text="Up from $3,052 in 2025.",
             spoken="Up from three thousand fifty-two dollars in twenty twenty-five.",
             hero="two brass rods to one scale: 2025 $3,052 (through Oct 17, 2025), 2026 $3,366 (through Oct 16, "
                  "2026); +10.3% chalked between them",
             typed=J([F.B_KEY] + [s for r in F.B_ROWS for s in r[:2]] + [F.B_PCT]), gap_after=0.35)]),
    ("T03_reframe", [
        dict(id=4, text="But a refund isn't a bonus.",
             spoken="But a refund isn't a bonus.",
             hero="right, under the dial: a brass gift tag BONUS; on 'isn't' a red grease-pencil stroke cuts through "
                  "it: NOT A BONUS",
             typed=J([F.C_BONUS, F.C_NOT]), gap_after=0.25),
        dict(id=5, text="It's your own pay, withheld too high all year.",
             spoken="It's your own pay, withheld too high all year.",
             hero="a generic pay stub (ILLUSTRATION) pinned to the brick; its FEDERAL INCOME TAX WITHHELD row is "
                  "circled in red; YOUR MONEY / TOO MUCH WITHHELD",
             typed=J([F.C_OWN, F.C_OWN2, F.C_STUB, F.C_ILLU]), gap_after=0.25),
        dict(id=6, text="About $280 a month.",
             spoken="About two hundred eighty dollars a month.",
             hero="up to the dial: TRUE SCALE, the dial = $3,366, its 12 panes = 12 months; the panes light one by "
                  "one JAN..DEC, $280.50 each; $3,366 \u00f7 12 = $280.50 A MONTH lands on 'two hundred'",
             typed=J([F.D_SUM, F.D_A_MONTH, F.D_PANE, F.D_KEY] + F.D_MONTHS), gap_after=0.25),
        dict(id=7, text="The IRS held it for months, and paid no interest.",
             spoken="The IRS held it for months, and paid no interest.",
             hero="the dial's hand sweeps the year; at its hub a red enamel plate: 0% INTEREST, NONE PAID WHILE IT'S "
                  "WITHHELD (IRS)",
             typed=J([F.D_INT, F.D_INT2]), gap_after=0.4)]),
    ("T04_choice", [
        dict(id=8, text="Some like that forced saving. Others update their W-4.",
             spoken="Some like that forced saving. Others update their W four.",
             hero="down to the clock movement: the drive splits two ways, two brass plates: FORCED SAVING / ONE BIG "
                  "REFUND A YEAR (left), UPDATE YOUR W-4 / LESS WITHHELD EACH PAYDAY (right, green)",
             typed=J([F.E_L, F.E_L2, F.E_R, F.E_R2]), gap_after=0.25),
        dict(id=9, text="In the IRS's words: a bigger paycheck now, but a smaller refund later.",
             spoken="In the IRS's words: a bigger paycheck now, but a smaller refund later.",
             hero="the IRS's own words in cream sign paint on the brick, in quotes, IRS TAX WITHHOLDING ESTIMATOR",
             typed=J([F.E_Q.replace("|", " "), F.E_SRC]), gap_after=0.35)]),
    ("T05_lesson", [
        dict(id=10, text="That $280 can pay down debt or build savings every month.",
             spoken="That two hundred eighty can pay down debt or build savings every month.",
             hero="the twelve month panes come off the dial as twelve brass tokens and drop one a month into two "
                  "trays: DEBT, SAVINGS; $280.50 A MONTH",
             typed=J([F.F_HEAD] + F.F_TO), gap_after=0.25),
        dict(id=11, text="A smaller refund and a bigger paycheck wins, if you use it well.",
             spoken="A smaller refund and a bigger paycheck wins, if you use it well.",
             hero="SMALLER REFUND / BIGGER PAYCHECK (green) / IF USED WELL; CHECK YOUR WITHHOLDING EVERY "
                  "JANUARY (IRS); NOT FINANCIAL ADVICE",
             typed=J([F.F_LESSON1, F.F_LESSON2, F.F_IF, F.F_JAN, F.F_NOTE]), gap_after=0.25),
        dict(id=12, text="So before you cheer for a refund of...",
             spoken="So before you cheer for a refund of...",
             hero="the camera rises back up the tower to the lit dial: the frame-0 hook ($3,366): the loop into line 1",
             typed="", gap_after=0.0)]),
]

IRS = f"{F.IRS_NAME} ({F.IRS_PUB}): {F.IRS_URL}"
TWE = f"{F.TWE_NAME} ({F.TWE_PUB}): {F.TWE_URL}"
W4 = f"{F.W4_NAME} ({F.W4_PUB}): {F.W4_URL}"
WH = f"{F.WH_NAME} ({F.WH_PUB}): {F.WH_URL}"
INT = f"{F.INT_NAME} ({F.INT_PUB}): {F.INT_URL}"
notes = [
    f"$3,366 average IRS refund, 2026 filing season, cumulative through Oct 16, 2026: {IRS} ('Average refund amount "
    f"$3,052 $3,366 10.3'). Check: $372.945 billion / 110,802,000 refunds = ${F.AMOUNT_2026 / F.REFUNDS_2026:,.2f} "
    f"(asserted, rounds to $3,366). 'In 2026' = the 2026 filing season (mostly tax-year 2025 returns), on screen.",
    f"110.8 million refunds: {IRS} ('Total number of refunds 102,122,000 110,802,000 8.5'), through Oct 16, 2026.",
    f"Up from $3,052 in 2025: {IRS}, the 2025 column is cumulative through Oct 17, 2025; +10.3% published, "
    f"(3,366 - 3,052) / 3,052 = {F.AVG_PCT:.2f}% (asserted).",
    f"A refund isn't a bonus: {WH} (withholding is 'the amount of federal income tax withheld from your paycheck'); a "
    f"refund pays back tax withheld above what was owed. Framing, no figure.",
    f"Your own pay, withheld too high all year: {WH}; {TWE} ('avoid having too much tax withheld'). The pay stub on "
    f"screen is a generic illustration (labelled), not a real document.",
    f"About $280 a month: $3,366 / 12 = ${F.PER_MONTH:.2f} (asserted); on screen $280.50; spoken 'about two hundred "
    f"eighty'. The dial is drawn to scale: the dial = $3,366, each of its 12 panes = $280.50 (30 degrees).",
    f"The IRS held it for months and paid no interest: {INT} ('we pay interest on the amount you overpay starting from "
    f"the later of the: Tax return filing due date ...'; 'We have administrative time (typically 45 days) to issue your "
    f"refund without paying interest on it'): no interest while the pay is withheld during the year.",
    f"Some like that forced saving; others update their W-4: {W4} ('Complete Form W-4 so that your employer can "
    f"withhold the correct federal income tax from your pay'); {WH} (withholding depends on the information you give "
    f"your employer on Form W-4). 'Some like that forced saving' is framing, no figure.",
    f"In the IRS's words, a bigger paycheck now, but a smaller refund later: {TWE} ('giving you a bigger paycheck now "
    f"but a smaller refund later'), quoted word for word on screen.",
    f"That $280 can pay down debt or build savings every month: the same $280.50 a month (asserted), as an option, "
    f"not advice.",
    f"A smaller refund and a bigger paycheck wins, if you use it well: the lesson (framing); {TWE} ('Check your "
    f"withholding every January to make sure it's correct for the year'), on screen. Not financial advice.",
    "So before you cheer for a refund of...: loops into line 1 ('Three thousand three hundred sixty-six dollars'). No new "
    "figure.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
