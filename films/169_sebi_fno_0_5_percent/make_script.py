"""Writes script.json for 169 from facts.py (every on-screen string comes from there).

    python3 films/169_sebi_fno_0_5_percent/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Do F&O Traders Make Money? Only 0.5% Profited 5 Years"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="Only 0.5% of F&O traders profited five years running.",
             spoken="Only zero point five percent of F and O traders profited five years running.",
             hero="frame 0, THE CHESS HALL AFTER THE LAST ROUND: dark bottle-green felt under a warm pendant lamp; DO F&O "
                  "TRADERS / MAKE MONEY? in cream serif; 0.5% in gold (flares on 'zero point five'), PROFITED IN ALL 5 "
                  "YEARS; one gold queen standing among toppled boxwood pawns",
             typed=J(F.Q_TXT + [F.HOOK_BIG, F.HOOK_KICK, F.HOOK_SRC]), gap_after=0.15),
        dict(id=2, text="That's SEBI's count of traders who stayed all five years.",
             spoken="That's Seebee's count of traders who stayed all five years.",
             hero="down to a tournament pairing card: 13.25 LAKH TRADERS / TRADED IN ALL 5 YEARS; five round plates "
                  "ROUND 1 FY22 ... ROUND 5 FY26 light in turn on 'all five years'",
             typed=J([F.B_HEAD, F.B_SUB] + [f"{a} {b}" for a, b in F.B_ROUNDS] + [F.B_SRC]), gap_after=0.4)]),
    ("T02_mat", [
        dict(id=3, text="Picture them as 1,000 chess pawns.",
             spoken="Picture them as a thousand chess pawns.",
             hero="whip right to the mat: 25 x 40 green and buff squares; 1,000 boxwood pawns stand up row by row on "
                  "'thousand'; 1,000 PAWNS, 1 PAWN = 1,325 TRADERS",
             typed=J([F.C_HEAD, F.C_EQ]), gap_after=0.12),
        dict(id=4, text="656 lost money every single year.",
             spoken="Six hundred and fifty-six lost money every single year.",
             hero="TRUE SCALE: 656 pawns topple in a wave and turn red on 'six hundred'; 656 LOST MONEY EVERY YEAR, "
                  "65.6% OF THEM",
             typed=J([F.C_LOSS_BIG, F.C_LOSS_TXT, F.C_LOSS_SUB]), gap_after=0.12),
        dict(id=5, text="Just 5 won every year.",
             spoken="Just five won every year.",
             hero="five pawns turn into gold queens with a ring each on 'five'; the camera finds one; 5 PROFIT EVERY "
                  "YEAR, 0.5%",
             typed=J([F.C_WIN_BIG, F.C_WIN_TXT, F.C_WIN_SUB]), gap_after=0.4)]),
    ("T03_losses", [
        dict(id=6, text="From FY22 to FY24, traders lost over \u20b91.8 lakh crore.",
             spoken="From F Y twenty-two to twenty-four, traders lost over one point eight lakh crore rupees.",
             hero="down to a results board: NET LOSS FY22-FY24, MORE THAN \u20b91.8 LAKH CRORE lands on 'one point "
                  "eight'; captured pawns pile in a box",
             typed=J([F.D_LBL, F.D_OVER, F.D_BIG, F.D_UNIT, F.D_SUB, F.D_SRC]), gap_after=0.12),
        dict(id=7, text="In FY26, 87.7% still lost money.",
             spoken="In F Y twenty-six, eighty-seven point seven percent still lost money.",
             hero="a long vinyl strip fills red to 87.7% on 'eighty-seven'; 87.7% LOST MONEY IN FY26, NET LOSS "
                  "\u20b991,685 CRORE",
             typed=J([F.E_LBL, F.E_BIG, F.E_SUB, F.E_SRC]), gap_after=0.4)]),
    ("T04_twist", [
        dict(id=8, text="85% of trading quarters ended in a loss.",
             spoken="Eighty-five percent of trading quarters ended in a loss.",
             hero="a carbon scoresheet: 20 rows are filled in pencil, 17 of them 0-1 in red; 85% WERE LOSS-MAKING on "
                  "'Eighty-five'; 84.6% OF 4.02 CRORE, FY25-FY26",
             typed=J([F.F_HEAD, F.F_BIG, F.F_TXT, F.F_SUB, F.F_ROW]), gap_after=0.12),
        dict(id=9, text="Yet 88% of those down over \u20b910 lakh kept trading.",
             spoken="Yet eighty-eight percent of those down over ten lakh rupees kept trading.",
             hero="25 red pawns (LOST OVER \u20b910 LAKH, FY22-FY24); on 'kept trading' 22 slide on into the next board, "
                  "3 step off; 88% KEPT TRADING IN FY25-FY26 on 'eighty-eight'",
             typed=J([F.G_HEAD, F.G_HEAD_SUB, F.G_BIG, F.G_TXT, F.G_SUB, F.G_LEFT]), gap_after=0.4)]),
    ("T05_lesson", [
        dict(id=10, text="Before costs, it's zero-sum: one trader's loss is another's gain.",
             spoken="Before costs, it's zero sum: one trader's loss is another's gain.",
             hero="two pawns across a board's centre line: a coin slides from the red one (-\u20b9100) to the green one "
                  "(+\u20b9100); SUM \u20b90 lands on 'zero sum'; EXAMPLE; SEBI's own sentence in small type",
             typed=J([F.H_HEAD, F.H_LOSS, F.H_GAIN, F.H_SUM, F.H_EX, F.H_QUOTE]), gap_after=0.12),
        dict(id=11, text="Costs drag it below zero: around \u20b925,000 crore a year.",
             spoken="Costs drag it below zero: around twenty-five thousand crore rupees a year.",
             hero="chips slide off both sides into a COSTS box; SUM BELOW \u20b90 in red on 'below zero'; \u20b925,000 "
                  "CRORE IN COSTS A YEAR on 'twenty-five'",
             typed=J([F.I_SUM, F.I_BIG, F.I_TXT, F.I_SUB, F.I_SRC, F.I_GROSS]), gap_after=0.2),
        dict(id=12, text="So who won every year?", spoken="So who won every year?",
             hero="the camera whips back up the hall to the frame-0 hook (the loop into line 1: 'Only 0.5%')",
             typed="", gap_after=0.0)]),
]

B, P, R, R24 = (f"{F.BEH_NAME} (Aug 2026)", f"{F.PROF_NAME} (Aug 2026)", "SEBI press release, 20 Aug 2026",
                "SEBI press release PR No. 22/2024, 23 Sep 2024")
notes = [
    f"Only 0.5% of F&O traders profited five years running: {B}, p7 + Table 16 (FY22 cohort): among traders active "
    f"throughout FY22-FY26, only 0.5% were profitable in all five years. {F.BEH_URL}",
    f"That's SEBI's count of traders who stayed all five years: {B}, Table 16: 13.25 lakh traders of the FY22 cohort "
    f"traded in all five years FY22-FY26 (data from the top 15 brokers, about 90% of individual traders). {F.BEH_URL}",
    f"Picture them as 1,000 chess pawns: scale device, 13,25,000 / 1,000 = {F.inr(F.PER_PAWN)} traders per pawn "
    f"(asserted).",
    f"656 lost money every single year: {B}, p7 + Table 16: 65.6% incurred losses in every year; 65.6% of 1,000 = "
    f"656 pawns (asserted). {F.BEH_URL}",
    f"Just 5 won every year: {B}: 0.5% profitable in all five years; 0.5% of 1,000 = 5 pawns (asserted); 339 pawns "
    f"(33.9%) had mixed years. {F.BEH_URL}",
    f"From FY22 to FY24, traders lost over Rs 1.8 lakh crore: {R24}: 'The aggregate losses of individual traders "
    f"exceeded Rs 1.8 lakh crores over the three-year period between FY22 and FY24'; 93% of them lost (inclusive of "
    f"transaction costs). {F.PR24_URL} Also quoted in {B}, p10.",
    f"In FY26, 87.7% still lost money: {P}, p5 and p47 (net, after costs); {R}, A3. On screen also the FY26 aggregate "
    f"net loss Rs 91,685 crore ({P} p5; {R} A2). {F.PROF_URL}",
    f"85% of trading quarters ended in a loss: {B}, p6 (85%) and Table 21: of 4.02 crore PAN-quarter observations in "
    f"FY25-FY26, 84.6% were loss-making (15.4% profitable); {R}, B7 'Approximately 85%'. Scoresheet: 17 of 20 rows "
    f"(1 row = 5%; 84.6% of 20 = 16.9, asserted). {F.BEH_URL}",
    f"Yet 88% of those down over Rs 10 lakh kept trading: {B}, p7 + sec 5.23: traders with cumulative losses over "
    f"Rs 10 lakh during FY22-FY24 had a continuation rate of about 88% (continued trading in FY25-FY26); drawn as 22 "
    f"of 25 pawns (asserted). {F.BEH_URL}",
    f"Before costs, it's zero-sum: one trader's loss is another's gain: {P}, sec 6.15: 'Derivatives trading is largely "
    f"a zero-sum activity before transaction costs, so one participant's loss broadly corresponds to another's gain.' "
    f"The -Rs 100 / +Rs 100 is an EXAMPLE (labelled). {F.PROF_URL}",
    f"Costs drag it below zero: around Rs 25,000 crore a year: {P}, p7: 'Individual traders incurred transaction costs "
    f"of about Rs 25,000 crore in each of FY25 and FY26' (Chart 39: Rs 24,827 crore and Rs 24,859 crore); {R}, A7. "
    f"On screen also: FY26 loss-makers 82.1% before costs, 87.7% after ({P}, p47). {F.PROF_URL}",
    "So who won every year?: loops into line 1 (only 0.5%).",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
