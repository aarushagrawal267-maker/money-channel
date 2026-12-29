"""Writes script.json for 181 from facts.py (every on-screen string comes from there).

    python3 films/181_pixar_10m_to_7_4b/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Steve Jobs Bought Pixar for $10M. Disney Paid $7.4 Billion"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="$7.4 billion: what Disney paid for Pixar in 2006.",
             spoken="Seven point four billion dollars: what Disney paid for Pixar in two thousand six.",
             hero="frame 0, THE BLOCK CORNER AT BEDTIME: a moonlit pine playroom floor, a braided rag rug; $7.4 BILLION "
                  "in red crayon, ALL-STOCK DEAL \u00b7 JAN 24, 2006, and the question FOR A STUDIO STEVE JOBS BOUGHT "
                  "FOR ABOUT $10M? beside one maple block (1 BLOCK = $10M)",
             typed=J([F.A_KICK, F.A_BIG + " " + F.A_BIG2, F.A_DATE, F.A_Q1, F.A_Q2, F.A_Q_NOTE, F.A_KEY]),
             gap_after=0.3)]),
    ("T02_origin", [
        dict(id=2, text="Twenty years earlier, Steve Jobs paid about $10 million for it.",
             spoken="Twenty years earlier, Steve Jobs paid about ten million for it.",
             hero="down the floor: one maple block set down; ABOUT $10M lands on 'ten'; STEVE JOBS \u00b7 1986; "
                  "1 BLOCK = $10 MILLION",
             typed=J([F.B_BIG, F.B_WHO, F.B_KEY]), gap_after=0.25),
        dict(id=3, text="In 1986, it was Lucasfilm's computer division.",
             spoken="In nineteen eighty-six, it was Lucasfilm's computer division.",
             hero="1986 lands on 'nineteen'; LUCASFILM'S COMPUTER DIVISION in white crayon; ABOUT 40 PEOPLE",
             typed=J([F.B_YEAR, F.B_T1, F.B_T2, F.B_NOTE]), gap_after=0.25),
        dict(id=4, text="Half went to Lucasfilm, half into the company.",
             spoken="Half went to Lucasfilm, half into the company.",
             hero="the block splits in two: $5M TO LUCASFILM slides left on the first 'Half', $5M INTO THE COMPANY "
                  "right on the second",
             typed=J([F.C_HEAD, F.C_L, F.C_L_SUB1 + " " + F.C_L_SUB2, F.C_R, F.C_R_SUB1 + " " + F.C_R_SUB2, F.C_SRC]),
             gap_after=0.4)]),
    ("T03_pivot", [
        dict(id=5, text="The plan: sell graphics computers.",
             spoken="The plan: sell graphics computers.",
             hero="a crayon drawing of a boxy graphics computer draws itself on the floor; THE BUSINESS PLAN: BUILD AND "
                  "SELL GRAPHICS HARDWARE",
             typed=J([F.D_HEAD, F.D_T1 + " " + F.D_T2, F.D_NOTE, F.D_SRC]), gap_after=0.25),
        dict(id=6, text="The hardware struggled, but its short Tin Toy won an Oscar.",
             spoken="The hardware struggled, but its short Tin Toy won an Oscar.",
             hero="the computer is scribbled out (HARDWARE: STRUGGLED); a crayon star: TIN TOY, PIXAR SHORT FILM "
                  "\u00b7 1988, OSCAR WINNER",
             typed=J([F.E_HW + " " + F.E_HW2, F.E_T1, F.E_T1_SUB, F.E_T2, F.E_T2_SUB]), gap_after=0.25),
        dict(id=7, text="In 1995 came Toy Story, the first fully computer-animated feature.",
             spoken="In nineteen ninety-five came Toy Story, the first fully computer-animated feature.",
             hero="1995 lands on 'nineteen'; TOY STORY; THE FIRST FULLY COMPUTER-ANIMATED FEATURE FILM",
             typed=J([F.F_YEAR, F.F_T1, F.F_T2 + " " + F.F_T3 + " " + F.F_T4, F.F_SRC]), gap_after=0.4)]),
    ("T04_deal", [
        dict(id=8, text="Disney paid in stock, and Jobs owned about half of Pixar.",
             spoken="Disney paid in stock, and Jobs owned about half of Pixar.",
             hero="ALL-STOCK DEAL, 2.3 DISNEY SHARES FOR EACH PIXAR SHARE; a crayon pie half filled: 50.6% OF PIXAR",
             typed=J([F.G_HEAD, F.G_TK_P, F.G_TK_D, F.G_RATIO + " " + F.G_RATIO2, F.G_PCT, F.G_PCT_SUB, F.G_SRC8]), gap_after=0.25),
        dict(id=9, text="So he got 138 million Disney shares, more than anyone.",
             spoken="So he got a hundred thirty-eight million Disney shares, more than anyone.",
             hero="138 MILLION DISNEY SHARES lands on 'hundred'; DISNEY'S LARGEST SHAREHOLDER, 6.7% AS OF JAN 2007",
             typed=J([F.G_SH, F.G_SH_SUB, F.G_TOP, F.G_TOP_SUB, F.G_SRC9]), gap_after=0.25),
        dict(id=10, text="Disney's price: about 740 times what he paid.",
             spoken="Disney's price: about seven hundred forty times what he paid.",
             hero="TRUE SCALE, 1 block = $10 million: close on the one block of 1986, the camera rises as 739 more "
                  "spread out from it: 740 blocks (37 x 20) = $7.4 billion; 740\u00d7 on 'seven'",
             typed=J([F.H_ONE2, F.H_ONE3, F.H_BIG, F.H_ALL, F.H_ALL2, F.H_KEY, F.H_NOTE]), gap_after=0.4)]),
    ("T05_lesson", [
        dict(id=11, text="The lesson: the real asset was the team and its technology, aimed at the right market.",
             spoken="The lesson: the real asset was the team and its technology, aimed at the right market.",
             hero="THE LESSON: THE ASSET: / TEAM + TECHNOLOGY / a crayon arrow / RIGHT MARKET in crayon; NOT FINANCIAL ADVICE",
             typed=J([F.I_HEAD, F.I_T1, F.I_T2, F.I_T3, F.I_NOTE]), gap_after=0.25),
        dict(id=12, text="From about $10 million, to...",
             spoken="From about ten million dollars, to...",
             hero="the camera glides back across the floor from the block to the frame-0 hook ($7.4 BILLION): the "
                  "loop into line 1",
             typed="", gap_after=0.0)]),
]

DIS = f"{F.DIS_NAME} ({F.DIS_PUB}): {F.DIS_URL}"
AP = f"{F.AP_NAME} ({F.AP_PUB}): {F.AP_URL}"
PROXY = f"{F.PROXY_NAME} ({F.PROXY_PUB}): {F.PROXY_URL}"
AFP = f"{F.AFP_NAME} ({F.AFP_PUB}): {F.AFP_URL}"
REG = f"{F.REG_NAME} ({F.REG_PUB}): {F.REG_URL}"
IEEE = f"{F.IEEE_NAME} ({F.IEEE_PUB}): {F.IEEE_URL}"
PIX = f"{F.PIX_NAME} ({F.PIX_PUB}): {F.PIX_URL}"
TENK = f"{F.TENK_NAME} ({F.TENK_PUB}): {F.TENK_URL}"
OSC = f"{F.OSCARS_NAME} ({F.OSCARS_PUB}): {F.OSCARS_URL}"
notes = [
    f"$7.4 billion, what Disney paid for Pixar, announced 24 Jan 2006, all-stock: {DIS} ('Disney has agreed to acquire "
    f"computer animation leader Pixar ... in an all-stock transaction'; 'the transaction value is $7.4 billion ($6.3 "
    f"billion net of Pixar's cash of just over $1 billion)'); {AP} ('buying longtime partner Pixar Animation Studios "
    f"Inc. for $7.4 billion'). The hook question's 'about $10M' and 1986 are line 2/3's figures. The lead (CNN Money, "
    f"24 Jan 2006) answered 503 / 404 on 29 Dec 2026 and was replaced by these.",
    f"Twenty years earlier (1986; 2006 - 1986 = 20, asserted), Steve Jobs paid about $10 million for it: {AFP} ('When he "
    f"bought it for $10 million, Pixar was more of a computer company than a creative studio'); {REG} ('a $10m deal'); "
    f"{IEEE} ('Steve capitalized the company with $10 million'). Said as 'about', and Jobs is not called a founder. "
    f"1 block = $10 million (the board's unit).",
    f"In 1986 it was Lucasfilm's computer division: {PIX} ('Steve Jobs purchases the Computer Division from George Lucas "
    f"and establishes the group as an independent company'; 'At this time about 40 people are employed.'); {AFP} "
    f"('Jobs bought Pixar from \"Star Wars\" creator George Lucas in 1986'). The NYT reprint lead (1986, 43 employees) "
    f"answered 410 Gone and is not used.",
    f"Half went to Lucasfilm, half into the company ($5M + $5M = $10M, asserted): {REG} ('$5m to Lucas and $5m to be "
    f"invested in the company', according to The Wall Street Journal); {IEEE} ('We took the first check from him at the "
    f"signing for $5 million, and Ed immediately endorsed it over to Lucasfilm'). On screen: THE REGISTER (CITING THE "
    f"WSJ), 2011.",
    f"The plan: sell graphics computers: {IEEE} ('a business plan to build and sell Pixar Image Computers'); {AFP} ('more "
    f"of a computer company than a creative studio').",
    f"The hardware struggled: {IEEE} ('selling off bits and pieces of the failing hardware part of the company'). Its "
    f"short Tin Toy (1988) won an Oscar: {OSC} (Short Film (Animated): 'Tin Toy', John Lasseter, William Reeves); "
    f"{TENK} ('In 1988, another of Pixar's short films, Tin Toy, became the first computer animated film to win the "
    f"Academy Award for Best Short Film (Animated)'). On screen: PIXAR SHORT FILM, 1988; BEST ANIMATED SHORT, 1989.",
    f"In 1995 came Toy Story, the first fully computer-animated feature: {TENK} ('Toy Story, was released on November "
    f"22, 1995'; 'the first feature-length computer animated film -- Toy Story'); {PIX} ('Toy Story, the world's first "
    f"computer animated feature film, is released in theaters on November 22'); {AP} ('the world's first fully "
    f"computer animated feature film').",
    f"Disney paid in stock (2.3 Disney shares for each Pixar share) and Jobs owned about half of Pixar (50.6%): {DIS} "
    f"('2.3 Disney shares will be issued for each Pixar share'; 'Jobs, who owns approximately 50.6% of the outstanding "
    f"Pixar shares'); {PROXY} ('a holder of 50.6% of the outstanding shares').",
    f"So he got 138 million Disney shares, more than anyone: {PROXY} ('As a shareholder of Pixar, Mr. Jobs received "
    f"138,000,004 shares of Company common stock' at the close on May 5, 2006; ownership table as of January 8, 2007: "
    f"'Steven P. Jobs 138,000,007 ... 6.7%'; 'unaware of any holders of more than 5% ... other than Steven P. Jobs'); "
    f"{AP} ('an all-stock transaction that makes Jobs Disney's largest shareholder'). The lead (HISTORY.com, about 7%) "
    f"gives no percentage on the page and is replaced by the proxy's 6.7% (as of Jan 2007). 138,000,004 / 2.3 = about "
    f"60 million Pixar shares (asserted, not shown).",
    f"Disney's price, about 740 times what he paid: $7.4 billion / $10 million = 740 (asserted in facts.py). Shown TRUE "
    f"SCALE: 1 block = $10 million; 740 blocks in 37 x 20 (asserted) beside the one block of 1986. On screen also: NOT "
    f"COUNTING THE MILLIONS JOBS PUT IN LATER (AFP): {AFP} ('at first spent millions of dollars of his own money to "
    f"keep the graphics firm going').",
    "The lesson: the real asset was the team and its technology, aimed at the right market: drawn from lines 2-10 (no "
    "new figure). Not financial advice (on screen).",
    "From about $10 million, to...: loops into line 1 ('Seven point four billion dollars'). No new figure.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
