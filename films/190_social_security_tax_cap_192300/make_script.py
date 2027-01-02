"""Writes script.json for 190 from facts.py (every on-screen string comes from there).

    python3 films/190_social_security_tax_cap_192300/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Social Security Tax Limit 2027: It Stops at $192,300"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="In 2027, Social Security tax stops at $192,300 of earnings.",
             spoken="In twenty twenty-seven, Social Security tax stops at one hundred ninety-two thousand, three hundred "
                    "dollars of earnings.",
             hero="frame 0, THE NEON BENCH AT NIGHT: a sign-maker's bench from above, kraft pattern paper; lit neon "
                  "SOCIAL SECURITY · 2027 / WHERE DOES / THIS TAX (red) / STOP? and under it an unlit glass $???,??? "
                  "that strikes red as $192,300 on 'one hundred'; 2027 LIMIT; masking-tape label MAXIMUM TAXABLE "
                  "EARNINGS · 2027 · WAGES & SELF-EMPLOYMENT · SSA, OCT 14, 2026",
             typed=J([F.A_KICK] + F.A_Q + [F.CAP_TXT, F.A_UNDER] + F.A_TAPE), gap_after=0.3)]),
    ("T02_rate", [
        dict(id=2, text="The Social Security rate for employees is 6.2% of pay.",
             spoken="The Social Security rate for employees is six point two percent of pay.",
             hero="down the bench: a big red neon 6.2% strikes on 'six point two', SOCIAL SECURITY in white neon over "
                  "it, EMPLOYEE RATE · 2027 on tape; a tape note EMPLOYER CONTRIBUTES THE SAME AMOUNT · SSA",
             typed=J([F.B_HEAD, F.B_WHO, F.R_SS] + F.B_EMP), gap_after=0.25),
        dict(id=3, text="So the most an employee pays is $11,922.60.",
             spoken="So the most an employee pays is eleven thousand, nine hundred twenty-two dollars and sixty cents.",
             hero="under it the sum in neon: 6.2% × $192,300 = (a 2027 LIMIT tape under the $192,300) and an unlit "
                  "$??,???.?? that strikes white on 'eleven'; MAXIMUM · 2027 / PER EMPLOYEE · SSA on tape",
             typed=J([F.B_MATH, F.A_UNDER, F.MAX_TXT, F.B_MAX_LABEL] + F.B_TAPE), gap_after=0.35)]),
    ("T03_example", [
        dict(id=4, text="Example: a $1 million salary, in equal weekly paychecks.",
             spoken="Example: a one-million-dollar salary, in equal weekly paychecks.",
             hero="across to the year, TO SCALE (the whole year in one frame): EXAMPLE tag, SALARY, $1,000,000 in "
                  "white neon; four rows of 13 weeks, three glass tubes per row (red, blue, violet), all unlit; tapes "
                  "WEEKS 1-13 ... 40-52 and 52 WEEKLY PAYCHECKS OF $19,230.77 · WAGES ONLY · ONE EMPLOYER · 2027",
             typed=J([F.C_TAG, F.SAL_TXT, F.C_SAL_LABEL] + F.C_TAPE + [F.C_KEY]), gap_after=0.25),
        dict(id=5, text="That salary passes $192,300 in about ten weeks.",
             spoken="That salary passes one hundred ninety-two thousand, three hundred dollars in about ten weeks.",
             hero="closer on row 1: a dashed marker line at week 10 and a red neon $192,300 (on 'one hundred'); the "
                  "red Social Security tube strikes and runs from week 1 to the line, landing on 'ten'; tape 2027 LIMIT "
                  "· WEEK 10 (the red is 19.23% of the year's length); the legend's SOCIAL SECURITY 6.2%",
             typed=J([F.C_SS, F.C_CAPWEEK, F.C_CAP_LABEL]), gap_after=0.25),
        dict(id=6, text="For the other 42 weeks, no Social Security tax comes out.",
             spoken="For the other forty-two weeks, no Social Security tax comes out.",
             hero="down over all four rows: the red glass dark for weeks 11 to 52 (42 of 52 weeks); a red-marker tape "
                  "WEEKS 11-52: $0",
             typed=J([F.C_OFF]), gap_after=0.3)]),
    ("T04_medicare", [
        dict(id=7, text="Medicare tax has no limit: 1.45% of every dollar.",
             spoken="Medicare tax has no limit: one point four five percent of every dollar.",
             hero="the blue Medicare tube strikes along all four rows, row by row; legend MEDICARE 1.45%",
             typed=J([F.C_HI]), gap_after=0.25),
        dict(id=8, text="Above $200,000, employers withhold an extra 0.9% for Medicare.",
             spoken="Above two hundred thousand dollars, employers withhold an extra zero point nine percent for "
                    "Medicare.",
             hero="legend ABOVE $200,000 on 'two hundred thousand' (a violet tick at week 10.4), then +0.9% strikes on "
                  "'zero point nine' and the violet tube runs from week 10.4 to 52; the finished year holds",
             typed=J([F.C_ADD_FROM, F.C_ADD]), gap_after=0.3)]),
    ("T05_lesson", [
        dict(id=9, text="Payroll tax is not one flat rate.",
             spoken="Payroll tax is not one flat rate.",
             hero="the camera pulls back over the whole sheet: red for 10 weeks, blue for 52, violet from 10.4; NOT "
                  "FLAT in white neon; 1 WEEK = $19,230.77 · TO SCALE",
             typed=J([F.C_FLAT, F.C_KEY]), gap_after=0.25),
        dict(id=10, text="Read your pay stub, and find the Social Security line.",
             spoken="Read your pay stub, and find the Social Security line.",
             hero="an EXAMPLE pay stub (week 12 of the salary): a red neon ring strikes around SOCIAL SECURITY $0.00 "
                  "(year to date $11,922.60); then the camera glides home to the frame-0 sign (the loop into line 1)",
             typed=J([F.D_TAG] + F.D_COLS + [r[0] for r in F.D_ROWS]), gap_after=0.0)]),
]

C_ = f"{F.SSA_CBB_NAME} ({F.SSA_CBB_PUB}): {F.SSA_CBB_URL}"
S_ = f"{F.SSA_FS_NAME} ({F.SSA_FS_PUB}): {F.SSA_FS_URL}"
I_ = f"{F.IRS_751_NAME} ({F.IRS_751_PUB}): {F.IRS_751_URL}"
A_ = f"{F.IRS_AMT_NAME} ({F.IRS_AMT_PUB}): {F.IRS_AMT_URL}"
notes = [
    f"$192,300 in 2027: {S_}, table 'Maximum Taxable Earnings': Social Security (OASDI only) $192,300 for 2027 "
    f"($184,500 for 2026). {C_}: 'For earnings in 2027, this base is $192,300.' {I_}: 'For earnings in 2027, this base "
    f"limit is $192,300.' Earnings = wages and self-employment earnings (IRS Topic 554: 'The law sets a maximum amount of "
    f"net earnings subject to the Social Security tax'). Cross-check: {F.JOFA_NAME}, {F.JOFA_PUB}. ssa.gov answers 403 "
    f"here: read via ssa.gov-restricted web search (2 Jan 2027).",
    f"6.2% for employees: {C_}: 'The OASDI tax rate for wages paid in 2027 is set by statute at 6.2 percent for "
    f"employees and employers, each.' {S_}: 'The Social Security portion (OASDI) is 6.2 percent on earnings up to the "
    f"applicable taxable maximum amount.' Employer shown only in SSA's words: 'his or her employer would contribute the "
    f"same amount'.",
    f"$11,922.60: {C_}: 'an individual with wages equal to or larger than $192,300 would contribute $11,922.60 to the "
    f"OASDI program in 2027'. Computed: 6.2% x $192,300 = $11,922.60 (asserted in facts.py). JofA (Oct 14, 2026): 'the "
    f"employee and employer each will pay $11,922.60'. With two employers an excess can be withheld and is claimed back "
    f"as a credit (IRS Topic 608, {F.IRS_608_URL}), so the most an employee pays stays $11,922.60.",
    "EXAMPLE (ours): a $1,000,000 salary, wages only, one employer, 52 equal weekly paychecks of $19,230.77 "
    "(1,000,000 / 52, asserted).",
    "About ten weeks: $192,300 / $1,000,000 = 19.23% of the year; x 52 weeks = 9.9996 weeks; the running total passes "
    "$192,300 in the 10th weekly paycheck (9 x $19,230.77 = $173,076.92 < $192,300 <= 10 x $19,230.77 = $192,307.69; "
    "asserted). Drawn to scale: the red tube is lit for 10 of the 52 weeks.",
    "The other 42 weeks: 52 - 10 = 42 weekly paychecks (weeks 11-52) with no Social Security tax withheld, because the "
    "year's wages have passed the 2027 base ($192,300; SSA). Week 10 carries the last $1,191.83.",
    f"Medicare 1.45%, no limit: {S_}: 'The Medicare portion (HI) is 1.45 percent on all earnings'; table: Medicare (HI "
    f"only) 'No Limit'. {I_}: 'There's no wage base limit for Medicare tax.' JofA: '1.45% ... has no wage limit'.",
    f"Extra 0.9% above $200,000: {A_}: 'An employer must withhold Additional Medicare Tax from wages it pays to an "
    f"individual in excess of $200,000 in a calendar year, without regard to the individual's filing status or wages "
    f"paid by another employer.' 'The rate is 0.9 percent.' 'There is no employer match for Additional Medicare Tax.' "
    f"Also {I_}. (The tax itself starts at $250,000 married filing jointly / $125,000 separately / $200,000 others: IRS "
    f"Topic 560, {F.IRS_560_URL}; the film says only what employers withhold.) In the EXAMPLE, $200,000 = week 10.4.",
    "Not one flat rate: from the facts above (employee: 6.2% + 1.45% up to $192,300; 1.45% from $192,300 to $200,000; "
    "1.45% + 0.9% withheld above $200,000). No policy view on the limit.",
    "Read your pay stub: the film's lesson. The stub on screen is an EXAMPLE drawn for the video (week 12 of the $1,000,000 "
    "salary: Social Security $0.00 this pay, $11,922.60 year to date; Medicare $278.85 = 1.45% of $19,230.77; Additional "
    "Medicare $173.08 = 0.9% of $19,230.77; all asserted). Loops into line 1. Not financial advice.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
