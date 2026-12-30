"""Writes script.json for 183 from facts.py (every on-screen string comes from there).

    python3 films/183_loss_recovery_math/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Lose 50%, Need 100%: The Stock Market Recovery Math"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="131%: what the S&P 500 needed to get back to even.",
             spoken="A hundred thirty-one percent: what the S and P five hundred needed to get back to even.",
             hero="frame 0, THE CLIMBING WALL AFTER CLOSING: a tall indoor climbing wall seen straight on at night; "
                  "+131% JUST TO GET BACK TO EVEN? in white vinyl letters at the top; below, a route of orange holds "
                  "set to the S&P 500's real month-end closes falls from the 2007 record to the 2009 low and climbs "
                  "back; a red tape bracket \u221257% beside the fall",
             typed=J([F.A_BIG, F.A_Q, F.A_NOTE, F.A_DROP, F.C_LEFT, F.C_LEFT2]), gap_after=0.3)]),
    ("T02_rule", [
        dict(id=2, text="Lose 50%: $100 becomes $50.",
             spoken="Lose fifty percent: a hundred dollars becomes fifty.",
             hero="whip left to a bare wall: TRUE SCALE, wall height = money: a green tape band $100 tall; on 'fifty' "
                  "its top half turns red and peels off to the mat (\u221250%): $50 LEFT",
             typed=J([F.B_HEAD, F.B_KEY] + [s for _, s in F.B_TICKS] + [F.B_START, F.B_LOSS, F.B_LEFT, F.B_LEFT2]), gap_after=0.25),
        dict(id=3, text="Getting back needs 100%: doubling what's left.",
             spoken="Getting back needs a hundred percent: doubling what's left.",
             hero="a copy of the $50 band rises and stacks on top of it to the $100 line: +100%, DOUBLE WHAT'S LEFT",
             typed=J([F.B_NEED, F.B_X2, F.B_X2B]), gap_after=0.4)]),
    ("T03_crash", [
        dict(id=4, text="In 2007, the S&P closed at a record: 1,565.",
             spoken="In two thousand seven, the S and P closed at a record: fifteen sixty-five.",
             hero="back to the tall wall, at its top: the route's start hold, tape tag 1,565.15, OCT 9, 2007, RECORD "
                  "CLOSE; S&P 500 DAILY CLOSES, PRICE INDEX",
             typed=J([F.C_HEAD, F.C_HEAD2, F.C_SRC, F.C_PEAK, F.C_PEAK_D, F.C_PEAK_L]), gap_after=0.25),
        dict(id=5, text="By March 2009, it was down about 57%.",
             spoken="By March two thousand nine, it was down about fifty-seven percent.",
             hero="the route of orange holds bolts on down the wall, month by month, to the low hold: 676.53, MAR 9, "
                  "2009; a red tape bracket \u221256.8% lands on 'fifty-seven'; DOWN IN 17 MONTHS",
             typed=J([F.C_LOW, F.C_LOW_D, F.C_LOW_L, F.C_DROP, F.C_LEFT, F.C_LEFT2]), gap_after=0.25),
        dict(id=6, text="Getting even needed 131%.",
             spoken="Getting even needed a hundred thirty-one percent.",
             hero="TRUE SCALE: a green band from the floor to the low hold (43% LEFT); a copy rises on top (+100%), "
                  "then a 0.31 piece (+31%), up to the old record: +131% lands on 'hundred'",
             typed=J([F.C_STACK1, F.C_STACK2, F.C_NEED, F.C_NEED_SUB]), gap_after=0.25),
        dict(id=7, text="Its next record came in March 2013: five and a half years later.",
             spoken="Its next record came in March twenty thirteen: five and a half years later.",
             hero="the route climbs on to the right for four years to the top hold: 1,569.19, MAR 28, 2013, NEW "
                  "RECORD; a tape time line along the foot of the wall: ABOUT 5\u00bd YEARS, HIGH TO HIGH",
             typed=J([F.C_REC, F.C_REC_D, F.C_REC_L, F.C_GONE]), gap_after=0.4)]),
    ("T04_ladder", [
        dict(id=8, text="Small losses need small gains: lose 10%, need 11%.",
             spoken="Small losses need small gains: lose ten percent, need eleven.",
             hero="right to the grade board: THE DEEPER THE FALL / THE STEEPER THE CLIMB; row one: a red tape bar "
                  "\u221210% and a green tape bar +11%",
             typed=J([F.D_HEAD, F.D_HEAD2] + list(F.D_ROWS[0])), gap_after=0.25),
        dict(id=9, text="Lose 20%, need 25%.",
             spoken="Lose twenty, need twenty-five.",
             hero="row two: \u221220% and +25%",
             typed=J(list(F.D_ROWS[1])), gap_after=0.3)]),
    ("T05_lesson", [
        dict(id=10, text="So the big loss is the one to avoid.",
             spoken="So the big loss is the one to avoid.",
             hero="rows three and four land: \u221250% / +100%, \u221257% / +131% (S&P 500, 2007-09): the green bar runs "
                  "far past the red; AVOID THE BIG LOSS",
             typed=J(list(F.D_ROWS[2]) + list(F.D_ROWS[3]) + [F.D_S_P, F.E_HEAD]), gap_after=0.25),
        dict(id=11, text="Spread your money. Never invest borrowed money or cash you'll need soon.",
             spoken="Spread your money. Never invest borrowed money or cash you'll need soon.",
             hero="three route tags taped under the heading: DIVERSIFY, NO BORROWED MONEY, NOT CASH FOR SOON (SEC, "
                  "Investor.gov); NOT A STOCK TIP, NOT FINANCIAL ADVICE",
             typed=J([t for t, _ in F.E_TAGS] + [s for _, s in F.E_TAGS] + [F.E_SRC, F.E_NOTE]), gap_after=0.25),
        dict(id=12, text="After a 57% fall, the way back is...",
             spoken="After a fifty-seven percent fall, the way back is...",
             hero="the camera glides back along the wall and up to the top of the tall wall: the frame-0 hook (+131%): "
                  "the loop into line 1",
             typed="", gap_after=0.0)]),
]

SPX = f"{F.SPX_NAME} ({F.SPX_PUB}): {F.SPX_URL}"
NPR = f"{F.NPR_NAME} ({F.NPR_PUB}): {F.NPR_URL}"
NBC = f"{F.NBC_NAME} ({F.NBC_PUB}): {F.NBC_URL}"
STK = f"{F.STK_NAME} ({F.STK_PUB}): {F.STK_URL}"
SEC = f"{F.SEC_NAME} ({F.SEC_PUB}): {F.SEC_URL}"
INV = f"{F.INV_NAME} ({F.INV_PUB}): {F.INV_URL}"
notes = [
    f"131% to get back to even: 1,565.15 / 676.53 = {F.NEED_X:.4f} -> +{F.NEED_PCT:.2f}% (asserted in facts.py). Closes: "
    f"{SPX}. The 57% fall: (1,565.15 - 676.53) / 1,565.15 = {F.FALL_PCT:.2f}% (asserted); {STK} ('fall 56.8% over 517 "
    f"calendar days', 9 Oct 2007 to 9 Mar 2009). S&P 500 price index (no dividends), as the leads use it.",
    f"Lose 50%: $100 becomes $50: arithmetic (100 x 0.5 = 50), an example, not a market figure.",
    f"Getting back needs 100%, doubling what's left: 50 x 2 = 100 -> +100% (asserted: need(50) = 100).",
    f"In 2007 the S&P closed at a record 1,565 (1,565.15 on 9 Oct 2007): {SPX}; {NPR} (via NPR's KUNC copy: 'the record "
    f"set on Oct. 9, 2007'); {NBC} ('the previous record set on October 9, 2007'). Checked: no higher close before 2008 "
    f"in the series (asserted). S&P DJI's own site answers 403 to this machine (the brief asked to confirm with S&P DJI).",
    f"By March 2009 it was down about 57%: 676.53 on 9 Mar 2009, the lowest close of the series ({SPX}); {STK} (56.8%, 9 "
    f"Mar 2009 trough). 56.78% -> 'about fifty-seven', on screen -56.8%. {F.FALL_DAYS} days = 17 months (asserted).",
    f"Getting even needed 131%: 1,565.15 / 676.53 = 2.3135 -> +131.35% (asserted); shown to true scale: what was left "
    f"(43.2% of the old high) stacked 2.31 times reaches the old high (43.22 x 2.3135 = 100).",
    f"Its next record came in March 2013, five and a half years later: 1,569.19 on 28 Mar 2013, the first close above "
    f"1,565.15 ({SPX}); {NBC} ('record close of 1,569.19 on Thursday'); {NPR} ('closing at 1,569, an all-time high that "
    f"erased the record set on Oct. 9, 2007'). 9 Oct 2007 -> 28 Mar 2013 = {F.GONE_DAYS} days = {F.GONE_YEARS:.2f} years "
    f"(asserted, 'about 5 1/2'); from the low {F.BACK_DAYS} days = about 4 years (Stacker: 'about four years after the "
    f"bottom').",
    f"Small losses need small gains: lose 10% -> need 1/0.9 - 1 = 11.1%; arithmetic (asserted).",
    f"Lose 20% -> need 1/0.8 - 1 = 25%; arithmetic (asserted).",
    f"So the big loss is the one to avoid: the ladder: -50% -> +100%, -57% -> +131% (S&P 500, 2007-09); arithmetic. "
    f"The lesson is arithmetic, not a forecast or a stock tip.",
    f"Spread your money; never invest borrowed money or cash you'll need soon: {SEC} ('spreading money among different "
    f"investments to reduce risk is known as diversification ... you may be able to limit your losses'; a stock-heavy "
    f"portfolio 'would be inappropriate for a short-term goal'; 'The volatility of stocks makes them a very risky "
    f"investment in the short term'); {INV} ('Using margin (borrowed money from your investment firm) to buy stocks or "
    f"other securities can be very risky ... you can lose more money than you have invested').",
    "After a 57% fall, the way back is...: loops into line 1 ('A hundred thirty-one percent'). No new figure.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
