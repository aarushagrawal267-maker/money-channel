"""Writes script.json for 177 from facts.py (every on-screen string comes from there).

    python3 films/177_step_up_sip_10_percent/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Step-Up SIP: \u20b910,000 a Month, \u20b999 Lakh vs \u20b91.97 Crore"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join
R = F.R

takes = [
    ("T01_hook", [
        dict(id=1, text=f"{F.A_BIG1.replace('CRORE', 'crore')}, or {F.A_BIG2.replace('LAKH', 'lakh')}. "
                        f"Same {R}10,000 SIP.",
             spoken="One point nine seven crore, or ninety-nine lakh. Same ten thousand rupee SIP.",
             hero="frame 0, THE STEPWELL AT SUNRISE: a sandstone stepwell wall seen straight on, a black granite "
                  "plaque set in it with gold-leaf letters: SAME SIP: \u20b910,000 A MONTH, 20 YEARS / WHAT CHANGED? / "
                  "\u20b91.97 CRORE / OR / \u20b999 LAKH; the two figures catch the sun on 'one point' and 'ninety'",
             typed=J([F.A_HEAD, F.A_Q, F.A_BIG1, F.A_OR, F.A_BIG2, F.A_SRC]), gap_after=0.3),
        dict(id=2, text="One just raises it 10% every year.",
             spoken="One just raises it ten percent every year.",
             hero="under \u20b91.97 CRORE the words +10% EACH YEAR are cut in gold on 'raises'; under \u20b999 LAKH, "
                  "NEVER RAISED in ivory on 'every'",
             typed=J([F.A_TAG1, F.A_TAG2]), gap_after=0.45)]),
    ("T02_flat", [
        dict(id=3, text="20 years, at an assumed 12% a year.",
             spoken="Twenty years, at an assumed twelve percent a year.",
             hero="down the wall to a second plaque: THE MATHS, 20 YEARS (on 'twenty'), 12% YEARLY RETURN (on 'twelve') "
                  "with a red-ochre ASSUMED; small: 1% A MONTH, PAID AT MONTH-END, NOT GUARANTEED",
             typed=J([F.B_HEAD, F.B_YEARS, F.B_RATE, F.B_ASSUMED, F.B_NOTE1, F.B_NOTE2]), gap_after=0.35),
        dict(id=4, text=f"Flat: {R}10,000 a month puts in {R}24 lakh,",
             spoken="Flat: ten thousand a month puts in twenty-four lakh rupees,",
             hero="down to the stepwell floor: 20 sandstone steps, one per year, all at the same height (TRUE SCALE: "
                  "a step's height = that year's monthly SIP), FLAT \u20b910,000 carved in the base; the treads catch the "
                  "sun one by one; \u20b910,000 \u00d7 240 MONTHS = \u20b924 LAKH PUT IN lands on 'twenty-four'",
             typed=J([F.S_HEAD, F.S_KEY, F.S_FLAT_BASE, F.S_FLAT_IN, F.S_FLAT_IN2, F.S_Y[0], F.S_Y[9], F.S_Y[-1]]),
             gap_after=0.12),
        dict(id=5, text=f"and grows to about {R}98.9 lakh.",
             spoken="and grows to about ninety-eight point nine lakh.",
             hero="whip right to a deep niche: the FLAT SIP pillar (TRUE SCALE, 1 block = \u20b91 lakh, 6 a course): "
                  "24 plain blocks PUT IN \u20b924 LAKH, then 74.9 gilded blocks stack up on 'grows': "
                  "\u20b998.9 LAKH lands on 'ninety-eight'",
             typed=J([F.P_KEY, F.P_FLAT, F.P_IN, F.P_FLAT_IN, F.P_GROW, F.P_FLAT_FV, F.P_AT12]), gap_after=0.45)]),
    ("T03_step", [
        dict(id=6, text=f"Step-up: {R}11,000 in year 2, then {R}12,100,",
             spoken="Step up: eleven thousand in year two, then twelve thousand one hundred,",
             hero="back to the stair: STEP-UP: +10% EACH YEAR; step 2 rises 10% on 'eleven' (YR 2 \u20b911,000), "
                  "step 3 on 'twelve' (YR 3 \u20b912,100), then the rest begin to climb",
             typed=J([F.S_STEPUP, F.S_Y[1], F.S_AMT[1], F.S_Y[2], F.S_AMT[2]]), gap_after=0.1),
        dict(id=7, text=f"and by year 20, about {R}61,000 a month.",
             spoken="and by year twenty, about sixty-one thousand a month.",
             hero="the camera rides up the stair as the steps climb to year 20, six times the first step: "
                  "\u20b961,159 A MONTH IN YEAR 20 lands on 'sixty-one'; the flat line stays at \u20b910,000",
             typed=J([F.S_Y[-1], F.S_AMT[-1], F.S_TOP_SUB]), gap_after=0.4),
        dict(id=8, text=f"You put in more: about {R}68.7 lakh,",
             spoken="You put in more, about sixty-eight point seven lakh,",
             hero="whip right to the second pillar, STEP-UP SIP: 68.7 plain blocks stack up, PUT IN \u20b968.7 LAKH "
                  "lands on 'sixty-eight' (beside the flat pillar's \u20b924 LAKH)",
             typed=J([F.P_STEP, F.P_IN, F.P_STEP_IN]), gap_after=0.12),
        dict(id=9, text=f"but it grows to about {R}1.97 crore.",
             spoken="but it grows to about one point nine seven crore.",
             hero="128 gilded blocks climb on 'grows' and the camera rides up with them: \u20b91.97 CRORE lands on "
                  "'one point nine seven', twice the flat pillar's height",
             typed=J([F.P_GROW, F.P_STEP_FV]), gap_after=0.45)]),
    ("T04_lesson", [
        dict(id=10, text="A flat SIP would need about 17% a year to match.",
             spoken="A flat SIP would need about seventeen percent a year to match.",
             hero="pull back over both pillars: a red-ochre dashed outline climbs the flat pillar to the step-up "
                  "pillar's height: A FLAT SIP NEEDS \u224817% A YEAR (on 'seventeen'), vs AT 12% A YEAR",
             typed=J([F.P_MATCH_SUB, F.P_MATCH, F.P_MATCH_NOTE]), gap_after=0.45),
        dict(id=11, text="So tie your SIP to your salary: each pay rise, raise it.",
             spoken="So tie your SIP to your salary: each pay rise, raise it.",
             hero="up to the top of the wall in full sun, a plaque: PAY RISE (gold, on 'salary') \u2192 SIP RISE (on 'raise'), "
                  "EVERY YEAR, LIFT THE SIP WITH YOUR PAY; a red-ochre arrow",
             typed=J([F.F_T1, F.F_T2, F.F_RULE]), gap_after=0.3),
        dict(id=12, text="Illustrative maths: returns are not guaranteed.",
             spoken="Illustrative maths: returns are not guaranteed.",
             hero="under it, cut in ivory: ILLUSTRATION \u00b7 RETURNS NOT GUARANTEED / NOT FINANCIAL ADVICE "
                  "lands on 'returns'",
             typed=J([F.F_NOTE, F.F_NOTE2]), gap_after=0.3),
        dict(id=13, text="Raise it, or don't:",
             spoken="Raise it, or don't:",
             hero="the camera glides left along the top of the wall back to the frame-0 plaque (\u20b91.97 CRORE OR "
                  "\u20b999 LAKH): the loop into line 1",
             typed="", gap_after=0.0)]),
]

OWN = f"{F.OWN_NAME} ({F.OWN_PUB})"
AMFI = f"{F.AMFI_NAME} ({F.AMFI_PUB}): {F.AMFI_URL}"
notes = [
    f"\u20b91.97 crore or \u20b999 lakh, same \u20b910,000 SIP: {OWN}. Step-up FV = sum over years k=0..19 of 10,000 x "
    f"1.1^k x 12.6825 x 1.126825^(19-k) = \u20b9{F.inr(F.STEP_FV)} = \u20b91.97 crore; flat FV = 10,000 x ((1.01^240 - 1) "
    f"/ 0.01) = \u20b9{F.inr(F.FLAT_FV)} = \u20b998.9 lakh, said as 'ninety-nine lakh' (rounded; asserted in facts.py). "
    f"Illustration at an assumed 12% a year (1% a month), payments at the end of each month, 20 years.",
    f"One just raises it 10% every year: the illustration's only difference (step-up of 10% a year on the monthly "
    f"amount, as in {AMFI}: 'A Step-Up SIP involves gradually increasing mutual fund investments over time').",
    f"20 years, at an assumed 12% a year: assumptions, not a forecast; taken as 1% a month (12%/12, the same "
    f"conversion AMFI's calculator uses: its worked example Rs 5,000, 10%, 10 years, 12% -> invested Rs 9,56,245 and "
    f"total Rs 16,87,163 is reproduced exactly with 1% a month and start-of-month payments; asserted). AMFI: 'Mutual "
    f"Funds do not have a fixed rate of return and it is not possible to predict the rate of return.'",
    f"Flat: \u20b910,000 a month puts in \u20b924 lakh: 10,000 x 240 months = \u20b9{F.inr(F.FLAT_IN)} (asserted). The "
    f"stair is to scale: each step's height = that year's monthly SIP.",
    f"and grows to about \u20b998.9 lakh: \u20b9{F.inr(F.FLAT_FV)} ({OWN}); checked month by month as well (asserted). "
    f"Pillar to scale: 1 block = \u20b91 lakh, 24 plain (put in) + 74.93 gilded (growth) = 98.93 blocks.",
    f"Step-up: \u20b911,000 in year 2, then \u20b912,100: 10,000 x 1.1 = 11,000; x 1.1 = 12,100 (asserted).",
    f"and by year 20, about \u20b961,000 a month: 10,000 x 1.1^19 = \u20b9{F.inr(F.SIP_Y20)} (shown \u20b961,159; asserted). "
    f"The top step is 6.12 times the first.",
    f"You put in more: about \u20b968.7 lakh: 1,20,000 x (1 + 1.1 + ... + 1.1^19) = 1,20,000 x 57.275 = "
    f"\u20b9{F.inr(F.STEP_IN)} (asserted). Pillar: 68.73 plain blocks.",
    f"but it grows to about \u20b91.97 crore: \u20b9{F.inr(F.STEP_FV)} ({OWN}; month-by-month check asserted). Pillar: "
    f"68.73 plain + 128.19 gilded = 196.92 blocks, 1.99 times the flat pillar. If payments were made at the start "
    f"of each month (as in AMFI's calculator) the results would be \u20b999.9 lakh and \u20b91.99 crore.",
    f"A flat SIP would need about 17% a year to match: solving 10,000 x ((1+i)^240 - 1) / i = \u20b9{F.inr(F.STEP_FV)} "
    f"gives i = 1.409% a month = {F.MATCH_YR_PCT:.1f}% a year in the same convention (12% = 1% a month); shown "
    f"\u224817% (asserted). Note: the step-up also puts in more money (\u20b968.7 lakh vs \u20b924 lakh), shown on the "
    f"pillars.",
    "So tie your SIP to your salary: each pay rise, raise it: the lesson (a way of thinking, not advice).",
    f"Illustrative maths: returns are not guaranteed: AMFI ({F.AMFI_URL}): 'Past performance may or may not be "
    f"sustained in future and is not a guarantee of any future returns.' Not financial advice (on screen).",
    "Raise it, or don't: loops into line 1 ('One point nine seven crore, or ninety-nine lakh'). No figure.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
