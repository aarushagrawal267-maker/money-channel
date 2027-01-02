"""Writes script.json for 192 from facts.py (every on-screen string comes from there).

    python3 films/192_news_gold_worst_year/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Why Did Gold Fall 17% in 2026? Worst Year Since 2013"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="Gold's worst year since 2013: down about 17% in 2026.",
             spoken="Gold's worst year since twenty thirteen: down about seventeen percent in twenty twenty-six.",
             hero="frame 0, THE ASSAY BENCH AT DAWN: black soapstone bench from above, cool window light, the muffle "
                  "furnace glow; MONEY NEWS; GOLD IN 2026; -17% inlaid in oxide red; WORST YEAR SINCE 2013; WHY DID THE "
                  "SAFE HAVEN FALL?; spot gold, US$, 31 Dec 2025 to 31 Dec 2026 closes",
             typed=J([F.A_BADGE, F.A_HEAD, F.HERO_PCT, F.A_SUB, F.A_Q, F.A_NOTE]), gap_after=0.3)]),
    ("T02_fall", [
        dict(id=2, text="An ounce fell from about $4,320 to $3,577.",
             spoken="An ounce fell from about four thousand three hundred and twenty dollars to three thousand five "
                    "hundred and seventy-seven.",
             hero="TRUE SCALE: one gold bar on a steel rule from $0 (ticks every $1,000), its length = $4,318 (31 Dec "
                  "2025 close); on 'three thousand' a saw cut at $3,577 (31 Dec 2026 close, World Gold Council) and the "
                  "-17% slice slides off",
             typed=J([F.B_HEAD, F.P_2025, F.B_L25, F.P_2026, F.B_L26, F.HERO_PCT, F.B_KEY]), gap_after=0.25),
        dict(id=3, text="Often called a safe haven, it still fell in a tense year.",
             spoken="Often called a safe haven, it still fell in a tense year.",
             hero="a real photo of gold bars (Brian Giesen, CC BY 2.0) laid on the bench: OFTEN CALLED A SAFE HAVEN; "
                  "YET IN 2026 IT FELL (oxide red)",
             typed=J([F.C_HEAD, F.C_HEAD2, F.C_YET]), gap_after=0.35)]),
    ("T03_why", [
        dict(id=4, text="The main reason reported: interest rates.",
             spoken="The main reason reported: interest rates.",
             hero="a real photo of the Federal Reserve building (pedrik, CC BY 2.0): THE MAIN REASON REPORTED / "
                  "INTEREST RATES",
             typed=J([F.D_HEAD, F.D_HEAD2, F.D_SRC]), gap_after=0.2),
        dict(id=5, text="The Fed raised them twice.",
             spoken="The Fed raised them twice.",
             hero="three steps of cupels: 3.50-3.75% (end of 2025), 3.75-4.00% (16 Sep 2026), 4.00-4.25% (9 Dec 2026); "
                  "FED TARGET RANGE, TWO RISES OF 0.25 POINTS",
             typed=J([s for st in F.D_STEPS for s in st] + [F.D_KEY]), gap_after=0.3),
        dict(id=6, text="Gold pays no interest.",
             spoken="Gold pays no interest.",
             hero="two crucibles side by side: GOLD PAYS 0% (an empty crucible)",
             typed=J([F.E_GOLD, F.GOLD0]), gap_after=0.2),
        dict(id=7, text="When US 10-year bonds pay about 5%, holding gold means giving that up.",
             spoken="When US ten-year bonds pay about five percent, holding gold means giving that up.",
             hero="10-YEAR US TREASURY 5.06% (yield on 30 Dec 2026, nominal, FRED) in the other crucible; HOLDING GOLD "
                  "MEANS GIVING THAT UP",
             typed=J([F.E_BOND, F.UST10, F.E_BOND_NOTE, F.E_GIVE]), gap_after=0.25),
        dict(id=8, text="A stronger dollar added to the pressure.",
             spoken="A stronger dollar added to the pressure.",
             hero="A STRONGER DOLLAR +4.7% (Fed broad dollar index, 31 Dec 2025 to 24 Dec 2026), an arrow up",
             typed=J([F.F_HEAD, F.USD_PCT, F.F_NOTE]), gap_after=0.35)]),
    ("T04_you", [
        dict(id=9, text="For buyers, the metal itself costs less than a year ago.",
             spoken="For buyers, the metal itself costs less than a year ago.",
             hero="an assay slip: THE METAL ITSELF COSTS LESS; IN RUPEES ABOUT -15% (international price converted, "
                  "before duty and GST; World Gold Council, 30 Dec 2025 to 30 Dec 2026)",
             typed=J([F.G_HEAD, F.G_SPOT, F.P_2025, F.P_2026, F.G_INR, F.G_INR_NOTE, F.G_INR_SRC]), gap_after=0.25),
        dict(id=10, text="Higher rates cut both ways: savings can earn more, and loans cost more.",
             spoken="Higher rates cut both ways: savings can earn more, and loans cost more.",
             hero="HIGHER RATES CUT BOTH WAYS: SAVINGS CAN EARN MORE (green) / LOANS COST MORE (red); US 30-YEAR "
                  "MORTGAGE 7.25% (Freddie Mac, 31 Dec 2026; 6.15% a year earlier)",
             typed=J([F.H_HEAD, F.H_SAVE, F.H_LOAN, F.H_MORT, F.MORT1, F.H_MORT_NOTE]), gap_after=0.35)]),
    ("T05_next", [
        dict(id=11, text="Fed minutes released December 30: almost all officials judged further increases would likely "
                         "be appropriate.",
             spoken="Fed minutes released December thirtieth: almost all officials judged further increases would "
                    "likely be appropriate.",
             hero="the minutes of the 8-9 Dec 2026 meeting (a RECREATION quoting only their words), released 30 Dec "
                  "2026; the quote highlighted; A JUDGEMENT, NOT A PROMISE",
             typed=J([F.I_HEAD, F.I_DOC_T, F.I_DOC_D, F.I_QUOTE_FULL, F.I_REC, F.I_JUDGE]), gap_after=0.25),
        dict(id=12, text="That's the story of...",
             spoken="That's the story of...",
             hero="the camera glides back up the bench to the furnace and the frame-0 hook (-17%): the loop into line 1",
             typed="", gap_after=0.0)]),
]

S = F.SRC
def src(k):
    return f"{S[k][0]}: {S[k][1]}"


notes = [
    f"Worst year since 2013, down about 17% in 2026: spot gold, US$, 31 Dec 2025 close $4,318.11 ({src('TEX')}; "
    f"cross-check {src('BBG')}, 'around $4,320') to 31 Dec 2026 close $3,577.17 ({src('WGC')}, raw chart JSON, value "
    f"carried through 1 Jan 2027). (3,577.17 / 4,318.11 - 1) x 100 = {F.SPOT_CHANGE:.2f}% -> 'about 17%' (asserted). "
    f"'Worst since 2013': {src('REUTERS')} ('biggest annual decline since 2013'); on the WGC daily series the worst year "
    f"of 2014-2025 was 2015 ({F.PM_WORST_2014_2025}%), and 2013 was worse ({F.PM_CHANGE_2013}%): never 'worst ever'.",
    f"From about $4,320 to $3,577: on screen $4,318 labelled '31 DEC 2025 CLOSE' ({src('TEX')}, '$4,318.11'; said "
    f"'about four thousand three hundred and twenty' after {src('BBG')}, 'hovered around $4,320') and $3,577 labelled "
    f"'31 DEC 2026 CLOSE · WORLD GOLD COUNCIL' ({src('WGC')}). Bar to scale from $0: the cut leaves "
    f"{F.SHARE_LEFT:.1%} of the bar (3,577.17 / 4,318.11).",
    f"Often called a safe haven, it still fell in a tense year: framing (no figure). 'Safe haven' is the common "
    f"description of gold; 'a tense year' stands in for the year's conflicts, kept general on purpose. It fell: line 1.",
    f"The main reason reported: interest rates: {src('REUTERS')} ('rate hikes dim its shine'); {src('ABC')} (rising "
    f"interest rates; 'gold doesn't pay interest').",
    f"The Fed raised them twice: {src('FED0916')} ('raise the target range ... by 1/4 percentage point to 3-3/4 to 4 "
    f"percent'); {src('FED1209')} ('... to 4 to 4-1/4 percent'); range held at 3-1/2 to 3-3/4 percent from 31 Dec 2025 "
    f"(FRED DFEDTARL/DFEDTARU) until September. On screen {F.FFR_0} -> {F.FFR_1} -> {F.FFR_2}.",
    f"Gold pays no interest: {src('ABC')} (Campbell Harvey, Duke: 'gold doesn't pay interest'). On screen 0%.",
    f"US 10-year bonds about 5%: FRED DGS10 = 5.06% on 30 Dec 2026 (10-year Treasury constant maturity, Board H.15; "
    f"nominal; 31 Dec not yet posted when read), {src('FRED')}. Labelled '10-YEAR US TREASURY · YIELD ON 30 DEC 2026 · "
    f"NOMINAL · FRED'. 'Holding gold means giving that up': the opportunity cost ({src('ABC')}).",
    f"A stronger dollar added to the pressure: FRED DTWEXBGS (Fed broad dollar index, H.10) 119.7456 on 31 Dec 2025 -> "
    f"125.3748 on 24 Dec 2026 (latest weekly value) = +{F.USD_BROAD_CHANGE:.2f}% -> '+4.7%'; {src('MIN')} ('the U.S. "
    f"dollar appreciated'); {src('REUTERS')} (dollar strength).",
    f"The metal itself costs less than a year ago: the spot price at the 31 Dec 2026 close ($3,577) is below the 31 Dec "
    f"2025 close ($4,318) (line 2). Retail coins and jewellery were NOT checked, so not claimed. In rupees: WGC daily "
    f"series in INR, 392,417 (30 Dec 2025) -> 333,254 (30 Dec 2026) = {F.INR_CHANGE:.2f}% -> 'about -15%', the "
    f"international price converted, before Indian duty and GST ({src('WGC')}).",
    f"Higher rates cut both ways: savings can earn more, loans cost more: framing; on screen US 30-year fixed mortgage "
    f"7.25% on 31 Dec 2026, 6.15% on 31 Dec 2025 (Freddie Mac PMMS via FRED MORTGAGE30US, {src('FRED')}).",
    f"Fed minutes released December 30: {src('MIN')}: 'almost all participants judged that further increases in the "
    f"target range for the federal funds rate would likely be appropriate under their baseline outlooks.' Quoted word for "
    f"word on a recreation (labelled); spoken as 'officials'; a judgement, not a promise. Next decision 27 Jan 2027 "
    f"(FOMC calendar), after airing: no forecast made.",
    "That's the story of...: loops into line 1 ('Gold's worst year since 2013'). No new figure.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
