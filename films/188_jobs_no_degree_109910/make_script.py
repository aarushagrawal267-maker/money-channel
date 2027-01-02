"""Writes script.json for 188 from facts.py (every on-screen string comes from there).

    python3 films/188_jobs_no_degree_109910/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Jobs Without a Degree: Elevator Installers' $109,910 Median"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="$109,910 a year.",
             spoken="One hundred nine thousand, nine hundred ten dollars a year.",
             hero="frame 0, THE HOISTWAY AT NIGHT (a two-car lift shaft seen straight on): JOBS WITHOUT A DEGREE? in "
                  "white marking paint on the concrete, $???,??? in hi-vis lime until 'One hundred', then $109,910; "
                  "below it the right-hand car's roof parked at floor 10.99 (1 floor = $10,000 a year)",
             typed=J([F.A_Q1, F.A_Q2, F.A_BIG]), gap_after=0.2),
        dict(id=2, text="The median pay of US elevator installers in 2025.",
             spoken="The median pay of US elevator installers in twenty twenty-five.",
             hero="US MEDIAN PAY · MAY 2025 sprayed under the figure on 'median', ELEVATOR INSTALLERS on "
                  "'elevator'; BLS's full name engraved on a steel plate screwed to the car's panel",
             typed=J([F.A_JOB, F.A_SUB] + F.A_CAR), gap_after=0.3)]),
    ("T02_in", [
        dict(id=3, text="The typical way in: a high school diploma.",
             spoken="The typical way in: a high school diploma.",
             hero="the camera drops ten floors to the ground landing: TYPICAL ENTRY-LEVEL EDUCATION painted on the "
                  "wall, a generic diploma (no school, no name, a lime rosette) is taped up on 'high school'; "
                  "plate: OR EQUIVALENT · BLS OOH · OCT 2026",
             typed=J([F.B_HEAD, F.B_DIP] + F.B_NOTE), gap_after=0.3),
        dict(id=4, text="Median means the middle worker, not a starting salary.",
             spoken="Median means the middle worker, not a starting salary.",
             hero="pull back over both lanes: the 10-90 range painted up the pillar between the lanes TO SCALE (1 FLOOR "
                  "= $10,000 A YEAR): BOTTOM 10% UNDER $59,270 at floor 5.93, MEDIAN at the car roof (10.99), TOP 10% "
                  "OVER $158,890 at floor 15.89; HALF EARNED MORE / HALF EARNED LESS arrows",
             typed=J(F.C_KEY + F.C_TOP + F.C_MID + F.C_BOT + [F.C_UP, F.C_DN] + [t for _, t in F.G_TICKS] + ["$150K"]),
             gap_after=0.35)]),
    ("T03_path", [
        dict(id=5, text="Training typically begins with a 4-year paid apprenticeship.",
             spoken="Training typically begins with a four-year paid apprenticeship.",
             hero="under the right-hand car: APPRENTICESHIP; four steel rail sections bolt on, one per year (YEAR 1-4), "
                  "the fourth on 'four-year'; plate: CLASSES + PAID ON-THE-JOB TRAINING, EVERY YEAR",
             typed=J([F.D_HEAD] + F.D_YEARS + F.D_SUB), gap_after=0.25),
        dict(id=6, text="Apprentices usually start at about half a trained worker's pay.",
             spoken="Apprentices usually start at about half a trained worker's pay.",
             hero="STARTING PAY: two rails to one scale, FULLY TRAINED 100% and APPRENTICE ABOUT 50% (half its length) "
                  "on 'half'",
             typed=J([F.D_PAY_HEAD] + [s for r in F.D_ROWS for s in r[:2]]), gap_after=0.2),
        dict(id=7, text="Most states require a license.",
             spoken="Most states require a license.",
             hero="an engraved steel plate screws on: LICENSE / REQUIRED IN MOST STATES / BLS OOH · OCT 2026",
             typed=J(F.D_LIC + F.D_NOTE), gap_after=0.35)]),
    ("T04_catch", [
        dict(id=8, text="The work is physically demanding; some are on call around the clock.",
             spoken="The work is physically demanding; some are on call around the clock.",
             hero="up past the hook to the top of the right-hand lane: PHYSICALLY DEMANDING painted, a white hard hat and "
                  "a harness hook on a bolt, AT HEIGHTS, IN CRAMPED SPACES; a pager lights ON CALL: 24 HOURS A DAY on "
                  "'on call'",
             typed=J(F.E_HEAD + [F.E_HEIGHT] + F.E_CALL + F.E_NOTE), gap_after=0.35)]),
    ("T05_scarce", [
        dict(id=9, text="Elevator work is a small trade: about 24,700 jobs.",
             spoken="Elevator work is a small trade: about twenty-four thousand, seven hundred jobs.",
             hero="across to the left-hand lane: JOBS · 2025, one scale: ELEVATOR INSTALLERS, a lime sliver, 24,700 on "
                  "'twenty-four'; below it the ELECTRICIANS rail waits as a dashed outline, ???,???",
             typed=J([F.F_HEAD, F.F_ELEV, F.F_ELEV_V, F.F_ELEC, F.F_ELEC_V_Q] + F.F_NOTE), gap_after=0.3),
        dict(id=10, text="Electricians take a similar path: 821,000 jobs, with a median of $63,190.",
             spoken="Electricians take a similar path: eight hundred twenty-one thousand jobs, with a median of "
                    "sixty-three thousand, one hundred ninety.",
             hero="the electricians' rail fills the full width on 'eight hundred' (821,000; the lime sliver is 3.0% of "
                  "it); SAME WAY IN: DIPLOMA + APPRENTICESHIP; then the pull-back to both lanes, TO SCALE: the left car "
                  "rides up to floor 6.32 and ELECTRICIANS $63,190 lands on 'sixty-three', the right car at 10.99 "
                  "($109,910); both lanes' rails light up from the ground to the cars; TO SCALE, 1 FLOOR = $10,000 A "
                  "YEAR; the chart holds",
             typed=J([F.F_PATH, F.F_ELEC_V, F.G_ELEC, F.G_ELEC_V, F.G_SUB] + F.C_KEY),
             gap_after=0.35)]),
    ("T06_lesson", [
        dict(id=11, text="Pay tends to follow skills that are scarce and hard to learn.",
             spoken="Pay tends to follow skills that are scarce and hard to learn.",
             hero="over the chart, in the left lane above the electricians' car: SCARCE SKILLS, / YEARS TO LEARN",
             typed=J(F.H_1), gap_after=0.25),
        dict(id=12, text="Some of those, you can learn while being paid.",
             spoken="Some of those, you can learn while being paid.",
             hero="SOME: PAID TO LEARN painted under it in lime; then the camera glides back up the right-hand lane "
                  "to the frame-0 hook ($109,910): the loop into line 1",
             typed=J([F.H_2]), gap_after=0.0)]),
]

E_ = f"{F.OOH_ELEV_NAME} ({F.OOH_ELEV_PUB}): {F.OOH_ELEV_URL}"
C_ = f"{F.OOH_ELEC_NAME} ({F.OOH_ELEC_PUB}): {F.OOH_ELEC_URL}"
notes = [
    f"$109,910 a year: median annual wage of elevator and escalator installers and repairers, May 2025 ($52.84 an "
    f"hour; {F.ELEV_HOURLY} x 2,080 = 109,907, rounded to $10 by BLS, asserted). {E_}, Quick Facts and Pay tab: "
    f"'The median annual wage for elevator and escalator installers and repairers was $109,910 in May 2025.' "
    f"Cross-check: O*NET, BLS 2025 wage data: {F.ONET_ELEV_URL}. On screen: MAY 2025.",
    f"Median pay of US elevator installers in 2025: same source (OOH Quick Facts '2025 Median Pay'). BLS's occupation "
    f"name (elevator and escalator installers and repairers) is engraved on the car.",
    f"Typical way in: a high school diploma: {E_}, Quick Facts 'Typical Entry-Level Education: High school diploma or "
    f"equivalent'; How to Become One: 'typically need a high school diploma or equivalent'.",
    f"Median = the middle worker (half earned more, half less), not a starting salary: definition. The range on "
    f"screen: {E_}, Pay tab: 'The lowest 10 percent earned less than $59,270, and the highest 10 percent earned more "
    f"than $158,890.' (O*NET cross-check: 10% $59,270, 90% $158,890.) Drawn to one scale: 1 floor = $10,000 a year "
    f"({F.FL_P10:.3f} and {F.FL_P90:.3f} floors, asserted).",
    f"Training typically begins with a four-year paid apprenticeship: {E_}, How to Become One: 'A career in elevator "
    f"or escalator installation and repair typically begins with a 4-year apprenticeship program'; 'For each year of a "
    f"typical program, apprentices must complete a predetermined number of hours of technical instruction and paid "
    f"on-the-job training.' 'Nearly all learn how to do the work through an apprenticeship.'",
    f"Apprentices usually start at about half a trained worker's pay: {E_}, Pay tab: 'The starting pay for "
    f"apprentices is usually about 50 percent of what fully trained elevator and escalator installers and repairers "
    f"make.' No dollar figure is computed for it.",
    f"Most states require a license: {E_}, How to Become One: 'Most states require workers to be licensed.'",
    f"Physically demanding; on call around the clock: {E_}, Work Environment: 'Elevator and escalator installation and "
    f"repair work is usually physically demanding.' 'They also may work at heights in elevator shafts' ... 'often "
    f"work in cramped areas'; 'They may be on call 24 hours a day.' (said as 'some are on call').",
    f"About 24,700 jobs: {E_}, Work Environment: 'Elevator and escalator installers and repairers held about 24,700 "
    f"jobs in 2025.' 'A small trade' is the film's description (vs 821,000 electricians, line 10).",
    f"Electricians: similar path (high school diploma or equivalent; apprenticeship, 'a 4- or 5-year apprenticeship "
    f"program'), 821,000 jobs (2025), median $63,190 (May 2025; $30.38 an hour x 2,080 = 63,190, asserted): {C_}. "
    f"O*NET cross-check: {F.ONET_ELEC_URL}. The jobs bars share one scale (24,700 / 821,000 = 3.0%, asserted). Cars "
    f"to one scale: {F.FL_ELEC:.3f} and {F.FL_ELEV:.3f} floors (1 floor = $10,000 a year). (The all-occupations "
    f"median, $50,980 in May 2025, was confirmed but is not shown.)",
    "Pay tends to follow skills that are scarce and hard to learn: the film's lesson (a tendency, not a BLS claim), "
    "illustrated by the two trades above: the same way in, a small trade with a long apprenticeship vs a large one.",
    "Some of those skills can be learned while being paid: the apprenticeship's paid on-the-job training (line 5). "
    "Not advice to skip college; not financial advice. Loops into line 1 ($109,910).",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
