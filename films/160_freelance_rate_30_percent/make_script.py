"""Writes script.json for 160 from facts.py (every on-screen string comes from there).

    python3 films/160_freelance_rate_30_percent/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "How Much Should You Charge Freelancing? Add the Hidden 30%"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="30% of what employers spend on a worker isn't wages.",
             spoken="Thirty percent of what employers spend on a worker isn't wages.",
             hero="frame 0, BLACKLIGHT: a matte-black desk under a UV lamp; the question WHAT SHOULD A FREELANCER "
                  "CHARGE? in glowing white, a giant 30% in fluorescent green, a row of ten $1 notes (7 printed WAGES, "
                  "3 glowing BENEFITS); 30% pulses on 'Thirty'",
             typed=J(F.Q_TXT + [F.HOOK_PCT] + F.HOOK_LAB + [F.HOOK_ROW, F.HOOK_ROW_A, F.HOOK_ROW_B, F.HOOK_SRC]),
             gap_after=0.15),
        dict(id=2, text="So what should a freelancer charge?",
             spoken="So what should a freelancer charge?",
             hero="a pink highlighter swipe under FREELANCER CHARGE?; the camera leans into the question",
             typed="", gap_after=0.35)]),
    ("T02_package", [
        dict(id=3, text="On average, US private employers spend $47.39 per hour worked.",
             spoken="On average, US private employers spend forty-seven dollars thirty-nine per hour worked.",
             hero="down the desk: ONE HOUR WORKED, 1 NOTE = $1; 47.39 note shapes sweep on in rows of five (33.17 "
                  "printed, 14.22 blank paper); $47.39 lands on 'forty-seven' ($??.?? before)",
             typed=J([F.FIELD_HEAD, F.FIELD_SUB, F.FIELD_KEY, F.TOTAL_TXT, F.FIELD_SRC]), gap_after=0.3),
        dict(id=4, text="Only $33.17 of it is wages.",
             spoken="Only thirty-three seventeen of it is wages.",
             hero="a white bracket along the printed notes: $33.17 WAGES, ON THE PAYCHECK, lands on 'thirty'",
             typed=J([F.WAGES_TXT, F.WAGES_LAB, F.WAGES_SUB]), gap_after=0.3),
        dict(id=5, text="The other $14.22, 30%, is benefits:",
             spoken="The other fourteen twenty-two, thirty percent, is benefits:",
             hero="the UV beam sweeps the blank notes: 14.22 notes light up in invisible green ink; $14.22 lands on "
                  "'fourteen', 30% on 'thirty', BENEFITS",
             typed=J([F.BEN_TXT, F.BEN_PCT_TXT, F.BEN_LAB]), gap_after=0.12),
        dict(id=6, text="paid leave, insurance, retirement, employer taxes.",
             spoken="paid leave, insurance, retirement, employer taxes.",
             hero="four green highlighter tags stick on, one per word, beside the glowing notes",
             typed=J(F.TAGS + [F.TAGS_NOTE]), gap_after=0.35)]),
    ("T03_freelancer", [
        dict(id=7, text="A freelancer gets none of it,",
             spoken="A freelancer gets none of it,",
             hero="the UV lamp leaves the green notes: they go blank again; NO BENEFITS scrawled in pink across them, "
                  "FREELANCER",
             typed=J([F.NONE_LAB, F.NONE_TXT]), gap_after=0.12),
        dict(id=8, text="and pays both halves of Social Security and Medicare: 15.3%.",
             spoken="and pays both halves of Social Security and Medicare: fifteen point three percent.",
             hero="a torn slip: EMPLOYER'S HALF slides over to YOUR HALF and the two join; 15.3% SELF-EMPLOYMENT TAX "
                  "lands on 'fifteen'; 12.4% + 2.9%, IRS 2026",
             typed=J([F.SE_HALF_A, F.SE_HALF_B, F.SE_TXT, F.SE_LAB, F.SE_SPLIT, F.SE_SRC]), gap_after=0.3),
        dict(id=9, text="Plus unpaid hours finding clients.",
             spoken="Plus unpaid hours finding clients.",
             hero="a timesheet strip of eight hour blocks, A WORKDAY, FOR EXAMPLE: six CLIENT WORK, two glow pink: "
                  "FINDING CLIENTS, INVOICES, ADMIN (UNPAID HOURS)",
             typed=J([F.DAY_HEAD, F.DAY_BILLED, F.DAY_LAB] + F.DAY_UNPAID), gap_after=0.3),
        dict(id=10, text="So a $33-an-hour job isn't $33 an hour freelancing.",
             spoken="So a thirty-three dollar an hour job isn't thirty-three dollars an hour freelancing.",
             hero="two price tags: $33/HR AT A JOB and $33/HR FREELANCING; a pink not-equal sign drawn on 'isn't'",
             typed=J([F.JOB_TXT, F.JOB_LAB_A, F.JOB_LAB_B, F.NE]), gap_after=0.35)]),
    ("T04_price", [
        dict(id=11, text="Start with the whole package: $47.39.",
             spoken="Start with the whole package: forty-seven thirty-nine.",
             hero="back to the notes: the UV lamp returns, the green notes light again; PRICE FROM THE WHOLE PACKAGE, "
                  "$47.39 pulses on 'forty-seven', PER HOUR WORKED",
             typed=J([F.START_LAB, F.TOTAL_TXT, F.START_SUB]), gap_after=0.3),
        dict(id=12, text="If one hour out of four goes unbilled, that's $63.19.",
             spoken="If one hour out of four goes unbilled, that's sixty-three nineteen.",
             hero="15.80 pink notes add on in rows (true scale), +$15.80 UNBILLED HOURS; $63.19 PER BILLED HOUR lands "
                  "on 'sixty-three'; $47.39 / 0.75 = $63.19, EXAMPLE: 3 OF 4 HOURS BILLED, about 1.9x THE $33.17 WAGE",
             typed=J([F.UNB_TXT, F.UNB_LAB, F.RATE_TXT, F.RATE_LAB, F.RATE_F, F.RATE_NOTE]), gap_after=0.3),
        dict(id=13, text="Because a paycheck hides it:",
             spoken="Because a paycheck hides it:",
             hero="a whip back up the desk to the hook, exactly as at frame 0: the loop into line 1",
             typed="", gap_after=0.0)]),
]

notes = [
    f"30% of what employers spend on a worker isn't wages: {F.ECEC_NAME}, released {F.ECEC_DATE:%d %b %Y}, "
    f"{F.ECEC_URL} (archive {F.ECEC_ARCHIVE_URL}): 'Total employer compensation costs for private industry workers "
    "averaged $47.39 per hour worked in September 2026. Wages and salaries averaged $33.17 and accounted for 70.0 "
    "percent of employer costs, while benefit costs averaged $14.22 and accounted for the remaining 30.0 percent.' "
    "On screen: 30% · US PRIVATE INDUSTRY · SEP 2026 · BLS. The hook's row of ten $1 notes: of every $10, "
    "10 x 33.17 / 47.39 = $7.00 wages and 10 x 14.22 / 47.39 = $3.00 benefits (asserted).",
    "So what should a freelancer charge?: the question the film answers (lines 11-12).",
    f"On average, US private employers spend $47.39 per hour worked: BLS ECEC, September 2026 (released "
    f"{F.ECEC_DATE:%d %b %Y}), private industry workers, total compensation, $ per hour worked. TRUE SCALE: 1 note = $1, "
    "47.39 notes in rows of five (drawn props).",
    "Only $33.17 of it is wages: BLS ECEC Sep 2026, wages and salaries $33.17 per hour worked (70.0%).",
    "The other $14.22, 30%, is benefits: BLS ECEC Sep 2026, total benefits $14.22 per hour worked (30.0%); "
    "33.17 + 14.22 = 47.39 and 14.22 / 47.39 = 30.0% (asserted).",
    f"paid leave, insurance, retirement, employer taxes: BLS ECEC Table 4, private industry, 2026 Q03 ({F.ECEC_T4_URL}): "
    "paid leave $3.56, supplemental pay $1.91, insurance $3.73, retirement and savings $1.59, legally required benefits "
    "(Social Security, Medicare, federal and state unemployment insurance, workers' compensation) $3.42. 'Employer taxes' "
    "is the plain-words name for legally required benefits; on screen a small line adds bonuses and overtime premiums "
    "(supplemental pay), which BLS also counts as benefits. Component amounts are not shown.",
    "A freelancer gets none of it: an independent contractor has no employer paying paid leave, insurance, retirement "
    "or the employer's payroll taxes (general rule; the IRS pages below treat the self-employed as paying both halves).",
    f"and pays both halves of Social Security and Medicare: 15.3%: {F.IRSSE_NAME} (updated {F.IRSSE_DATE:%d %b %Y}), "
    f"{F.IRSSE_URL}: 'The self-employment tax rate is 15.3%.' {F.IRS554_NAME} (updated {F.IRS554_DATE:%d %b %Y}), "
    f"{F.IRS554_URL}: 'This rate consists of 12.4% for Social Security and 2.9% for Medicare taxes.' 'Generally, the "
    "amount subject to self-employment tax is 92.35% of your net earnings from self-employment.' (12.4 + 2.9 = 15.3, "
    "asserted.) The Social Security part applies to the first $184,500 of combined earnings in 2026 (description).",
    "Plus unpaid hours finding clients: general point, no figure. The timesheet strip (8 blocks, 2 unpaid) is labelled "
    "A WORKDAY, FOR EXAMPLE and matches the example in line 12 (1 hour in 4 unbilled).",
    "So a $33-an-hour job isn't $33 an hour freelancing: $33 = the $33.17 average wage, rounded; the point is lines 3-9.",
    "Start with the whole package: $47.39: the lesson (price your time from the whole package); $47.39 = BLS total compensation per hour worked, which "
    "already includes what employers pay toward Social Security and Medicare (no double counting with the 15.3%). "
    "Business costs and income tax are left out (said in the description).",
    "If one hour out of four goes unbilled, that's $63.19: an EXAMPLE (assumption), not a rule: $47.39 / 0.75 = $63.1867 -> "
    "$63.19 per billed hour; +$15.80 = $63.19 - $47.39 (= $47.39 / 3); 63.19 / 33.17 = 1.905 -> about 1.9x the "
    "$33.17 wage (all asserted in facts.py). On screen: EXAMPLE: 3 OF 4 HOURS BILLED. TRUE SCALE: 15.80 pink notes "
    "added to the 47.39.",
    "Because a paycheck hides it: the loop line back into line 1 (a paycheck shows wages, not the employer's benefit "
    "costs).",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
