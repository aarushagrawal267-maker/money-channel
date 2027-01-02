"""Writes script.json for 187 from facts.py (every on-screen string comes from there).

    python3 films/187_401k_match_50_percent/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Is a 401(k) Match Worth It? A 50% Return Before Any Growth"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="50%.", spoken="Fifty percent.",
             hero="frame 0, THE LOCKER ROOM AFTER THE SHIFT (straight on): IS A 401(K) MATCH WORTH IT? sign-painted in "
                  "cream across the petrol-blue locker doors; below it 50% painted huge in safety yellow",
             typed=J([F.A_Q1, F.A_Q2, F.A_BIG]), gap_after=0.2),
        dict(id=2, text="That's what the most common 401(k) match adds to your savings.",
             spoken="That's what the most common four-oh-one-K match adds to your savings.",
             hero="ON THE MONEY YOU PUT IN, BEFORE ANY GROWTH painted under 50%; a paper notice held by magnets: MOST COMMON FORMULA "
                  "IN VANGUARD PLANS / 12% OF PLANS WITH A MATCH, 2025",
             typed=J([F.A_NOTE1, F.A_NOTE1B, F.A_NOTE2, F.A_ON]), gap_after=0.25),
        dict(id=3, text="50 cents per dollar you save, capped at 6% of pay.",
             spoken="Fifty cents per dollar you save, capped at six percent of pay.",
             hero="the rule: a cream door marked $1 and beside it a yellow door half its height marked +50\u00a2 (to "
                  "scale); 50\u00a2 PER $1 YOU SAVE; CAP: 6% OF PAY lands on 'six'",
             typed=J([F.A_RULE_L, F.A_RULE_R, F.A_RULE, F.A_CAP]), gap_after=0.35)]),
    ("T02_example", [
        dict(id=4, text="Say you earn $60,000 and put in 6%: $3,600.",
             spoken="Say you earn sixty thousand and put in six percent: thirty-six hundred.",
             hero="down the wall: EXAMPLE, $60,000 PAY; 36 doors turn cream one after another (TO SCALE, 1 DOOR = "
                  "$100); YOU PUT IN 6% and $3,600 painted across them on 'thirty-six'; $60,000 x 6% = $3,600",
             typed=J([F.B_HEAD, F.B_KEY, F.B_YOU, F.B_YOU_V, F.B_SUM1]), gap_after=0.25),
        dict(id=5, text="Your employer adds $1,800 before the market does anything.",
             spoken="Your employer adds eighteen hundred before the market does anything.",
             hero="18 doors below turn safety yellow, exactly half the cream block: EMPLOYER ADDS 50%, +$1,800 on "
                  "'eighteen'; 50% x $3,600 = $1,800; the camera pulls back to both blocks; BEFORE ANY MARKET GROWTH",
             typed=J([F.B_EMP, F.B_EMP_V, F.B_SUM2, F.B_GROW]), gap_after=0.4)]),
    ("T03_plans", [
        dict(id=6, text="Across Vanguard plans, the average promised match is 4.7% of pay.",
             spoken="Across Vanguard plans, the average promised match is four point seven percent of pay.",
             hero="MAXIMUM MATCH PLANS PROMISE, AS A SHARE OF PAY, VANGUARD PLANS, 2025: three yellow bars painted across the "
                  "doors from 0%: 50% ON 6% (MOST COMMON) 3.0%, MEDIAN PLAN 4.0%, AVERAGE PLAN 4.7% on 'four point seven'",
             typed=J([F.C_HEAD, F.C_SUB] + F.C_TICKS + F.C_NOTE + [s for r, v in zip(F.C_ROWS, F.C_FMT) for s in (r[0], v)]), gap_after=0.3),
        dict(id=7, text="Yet about 1-in-5 workers earning $150,000 or more don't get the full match.",
             spoken="Yet about one in five workers earning a hundred fifty thousand or more don't get the full match.",
             hero="across the room: EARNING $150,000+; five doors, four painted yellow and ticked (= CLAIMS IT ALL), one left bare with "
                  "a red tag (SOME MATCH UNCLAIMED); ROUGHLY 20% painted big; VANGUARD RESEARCH, JUL 2026, 2023 DATA",
             typed=J([F.D_HEAD, F.D_OK, F.D_TAG, F.D_ROUGH, F.D_BIG] + F.D_SUB2 + F.D_NOTE), gap_after=0.4)]),
    ("T04_vest", [
        dict(id=8, text="And the match is only yours once it vests.",
             spoken="And the match is only yours once it vests.",
             hero="VESTED = YOURS; a row of doors: four cream (your money, no lock) and two yellow (the "
                  "match); brass padlocks snap onto the yellow doors on 'yours'; YOUR MONEY / ALWAYS 100% YOURS "
                  "painted on the cream doors; notice: UNVESTED MATCH CAN BE LOST IF YOU LEAVE (IRS, APR 2026)",
             typed=J([F.E_HEAD, F.E_MINE, F.E_MINE2, F.E_MATCH] + F.E_IRS), gap_after=0.25),
        dict(id=9, text="About half of plans make you wait.",
             spoken="About half of plans make you wait.",
             hero="a bank of 100 small lockers = 100 PLANS WITH A MATCH: 49 stand open (49% VEST AT ONCE), 51 get "
                  "padlocks (51% VEST LATER); VANGUARD, HOW AMERICA SAVES 2026, 2025",
             typed=J([F.E_KEY, F.E_NOW, F.E_WAIT] + F.E_NOTE), gap_after=0.2),
        dict(id=10, text="Some for up to 6 years.",
             spoken="Some for up to six years.",
             hero="22 of the padlocked lockers get red tags: 22%: 5 OR 6 YEARS",
             typed=J([F.E_LONG]), gap_after=0.4)]),
    ("T05_lesson", [
        dict(id=11, text="So find out your plan's match and vesting rules.",
             spoken="So find out your plan's match and vesting rules.",
             hero="up the wall: CHECK YOUR PLAN; a paper checklist held by magnets: THE MATCH FORMULA, THE CAP, THE "
                  "VESTING SCHEDULE, ticked on 'match' and 'vesting'",
             typed=J([F.F_HEAD] + F.F_ITEMS), gap_after=0.25),
        dict(id=12, text="And know what saving below the cap leaves on the table.",
             spoken="And know what saving below the cap leaves on the table.",
             hero="a strip of 18 small yellow doors (the example's match): six go dark on 'below the cap': SAVE 4%, NOT "
                  "6%: $600 OF MATCH LEFT (same example); then the camera glides back to the frame-0 hook (50%): the "
                  "loop into line 1",
             typed=J([F.F_LOW, F.F_LOW_V, F.F_LOW_NOTE]), gap_after=0.0)]),
]

HAS = f"{F.HAS_NAME} ({F.HAS_PUB}; {F.HAS_ASOF}): {F.HAS_URL}"
BMF = f"{F.BMF_NAME} ({F.BMF_PUB}): {F.BMF_URL}"
IRS = f"{F.IRS_NAME} ({F.IRS_PUB}): {F.IRS_URL}"
notes = [
    f"50%: the most common match adds 50 cents per dollar you put in, up to the cap (line 2-3); 50% is the match on "
    f"what you contribute, before any investment growth. {HAS}, p. 22.",
    f"The most common 401(k) match: {HAS}, p. 22: 'The most common match formula in Vanguard plans ... is $0.50 per "
    f"dollar on the first 6% of pay. Among plans offering a match, 12% provided this formula in 2025 (Figure 6).' "
    f"(Vanguard plans; 12% shown on screen. Not called 'typical'.)",
    f"50 cents per dollar, capped at 6% of pay: the same formula ($0.50 per dollar on the first 6% of pay), {HAS}.",
    f"EXAMPLE (computed, labelled): $60,000 x 6% = ${F.YOU:,} (asserted in facts.py). One door = $100: 36 doors.",
    f"EXAMPLE (computed): 50% x $3,600 = ${F.EMP:,} = {F.EMP_PCT:.1f}% of pay (HAS 2026 p. 23: 50% on 6% 'promises ... "
    f"3% of pay'); 18 doors, exactly half of 36 (asserted). 'Before the market does anything': the match is added to "
    f"contributions; no investment return is assumed or shown.",
    f"Average promised match 4.7% of pay (median 4.0%), 2025 estimated: {HAS}, p. 23 and Figure 7. The most common "
    f"formula's 3.0% = 50% x 6% (HAS p. 23). Bars drawn to one scale from 0%.",
    f"About 1 in 5 workers earning $150,000 or more don't save enough to capture the full match: {BMF}, p. 3 ('Even "
    f"among workers earning $150,000 or more, roughly 20% do not save enough to capture the full match'); Figure 1a: "
    f"$150K-$180K 80% and >$180K 80% match maximizers; 'Results are based on the administrative population in the "
    f"Vanguard data in 2023.' On screen: ROUGHLY 20%, 2023 DATA.",
    f"Only yours once it vests: {IRS}: 'An employee's own contributions to the plan ... are always 100% vested'; "
    f"employer contributions can follow a vesting schedule; 'Amounts that are not vested may be forfeited ... (for "
    f"example, when the employee terminates employment)'.",
    f"About half of plans make you wait: {HAS}, p. 20: 'Nearly one-half of plans immediately vested participants in "
    f"employer matching contributions in 2025' (Figure 3: 49% of plans); 100 - 49 = 51% use a schedule (asserted "
    f"against the Figure 3 values, which sum to 100).",
    f"Some for up to six years: {HAS}, p. 20: 'Twenty-two percent of plans with employer matching contributions used a "
    f"5- or 6-year graded vesting schedule' (Figure 3: 5-year graded 13%, 6-year graded 9%); the IRS graded table ends "
    f"at 100% after 6 years of service ({IRS}).",
    "So find out your plan's match and vesting rules: the lesson (framing), in line with the sources above. Not "
    "financial advice.",
    f"Saving below the cap leaves part of the match unclaimed: same example, at 4% of pay you put in ${F.LOW_YOU:,} and "
    f"the 50%-on-6% match is ${F.LOW_EMP:,}: ${F.LOW_LEFT:,} of match not collected (computed, asserted). Loops into "
    f"line 1 ('Fifty percent').",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
