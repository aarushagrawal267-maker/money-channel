"""Writes script.json for 163 from facts.py (every on-screen string comes from there).

    python3 films/163_nirma_vs_surf/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Nirma vs Surf: How a \u20b93 Detergent Took On a Giant"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join
R = F.RS

takes = [
    ("T01_hook", [
        dict(id=1, text=f"{R}3 a kilo, against Surf's {R}13.",
             spoken="Three rupees a kilo, against Surf's thirteen.",
             hero="frame 0, THE WASH LINE: a bedsheet pegged on a coir line, block-printed HOW DID A RS 3 DETERGENT TAKE "
                  "ON A GIANT?; below it a yellow cloth NIRMA ABOUT RS 3 A KILO and a blue cloth SURF RS 13 A KILO; on the "
                  "ledge, stacks of one-rupee coins at true scale, 3 against 13; the 3 stack clinks on 'Three', the 13 on "
                  "'thirteen'",
             typed=J(F.Q_TXT + [F.TAG_N, F.ABOUT, F.PRICE_N, F.PER_KG, F.TAG_S, F.PRICE_S, F.HOOK_SRC, F.COIN_NOTE]),
             gap_after=0.12),
        dict(id=2, text="That's how a backyard detergent took on a giant.",
             spoken="That's how a backyard detergent took on a giant.",
             hero="down one line: a small handkerchief A BACKYARD BRAND (ONE MAN, ONE BICYCLE) pegged beside a huge blue "
                  "sheet A GIANT (HINDUSTAN LEVER), VS between them; the giant's sheet drops in on 'giant'",
             typed=J(F.DUEL + F.DUEL_SUB), gap_after=0.3)]),
    ("T02_then", [
        dict(id=3, text="In 1969, Karsanbhai Patel was a government chemist in Gujarat.",
             spoken="In nineteen sixty-nine, Karsanbhai Patel was a government chemist in Gujarat.",
             hero="the next line: a white lab coat on a wire hanger and a towel printed 1969 (lands on 'nineteen'); the "
                  "name KARSANBHAI PATEL and CHEMIST, GUJARAT GOVT, MINING & GEOLOGY DEPT print on the cloth",
             typed=J([F.YEAR_TXT, F.WHO] + F.JOB), gap_after=0.25),
        dict(id=4, text="At home in Ahmedabad, he mixed detergent powder,",
             spoken="At home in Ahmedabad, he mixed detergent powder,",
             hero="the ledge below: a tin basin heaped with yellow powder (the heap rises on 'mixed'), a jute sack; a cloth "
                  "AHMEDABAD, MIXED AT HOME",
             typed=J(F.HOME + [F.POWDER]), gap_after=0.15),
        dict(id=5, text="and sold it door to door from his bicycle.",
             spoken="and sold it door to door from his bicycle.",
             hero="a bicycle's shadow on the plaster, its carrier loaded; small polythene packets of yellow powder pegged "
                  "one after another along a line; HOUSE BY HOUSE, IN POLYTHENE PACKETS",
             typed=J(F.CYCLE), gap_after=0.35)]),
    ("T03_price", [
        dict(id=6, text=f"He called it Nirma, and charged about {R}3 a kilo.",
             spoken="He called it Nirma, and charged about three rupees a kilo.",
             hero="column B, the price line: 1 KILO, 1969; the yellow cloth NIRMA, ABOUT RS 3 prints on 'three'; three "
                  "one-rupee coins drop onto the ledge, true scale; REPORTED RS 3-RS 3.50",
             typed=J([F.P_HEAD] + F.P_N + [F.P_N_NOTE]), gap_after=0.15),
        dict(id=7, text=f"Surf, from Hindustan Lever, cost about {R}13.",
             spoken="Surf, from Hindustan Lever, cost about thirteen.",
             hero="the blue cloth SURF, RS 13 prints on 'thirteen'; thirteen coins stack up beside the three, true scale",
             typed=J(F.P_S), gap_after=0.12),
        dict(id=8, text="Less than a third of the price.",
             spoken="Less than a third of the price.",
             hero="a red mark cuts the thirteen-coin stack at a third (1/3 OF RS 13); the three-coin stack sits under it; "
                  "UNDER A THIRD OF THE PRICE",
             typed=J([F.THIRD_TXT] + F.LESS + [F.P_SRC]), gap_after=0.35)]),
    ("T04_rise", [
        dict(id=9, text="Wide distribution and a catchy jingle made it a household name.",
             spoken="Wide distribution and a catchy jingle made it a household name.",
             hero="up the column: a long line fills with packets, peg after peg (on 'distribution'); a transistor radio on "
                  "the ledge sends up printed notes (on 'jingle'); WIDE DISTRIBUTION, THE JINGLE, LOW PRICE",
             typed=J(F.GROW), gap_after=0.2),
        dict(id=10, text="In the 1980s, it moved ahead of Surf.",
             spoken="In the nineteen eighties, it moved ahead of Surf.",
             hero="the yellow NIRMA cloth slides along its line past the blue SURF cloth (on 'ahead'); 1980s lands on "
                  "'nineteen'; NIRMA OVERTAKES THE MARKET LEADER",
             typed=J([F.DECADE_TXT] + F.AHEAD + [F.AHEAD_SRC]), gap_after=0.3),
        dict(id=11, text="So the giant answered with the underdog's idea:",
             spoken="So the giant answered with the underdog's idea:",
             hero="the next line: the giant's big blue sheet; THE GIANT'S ANSWER prints",
             typed=J(F.ANSWER), gap_after=0.1),
        dict(id=12, text="a low-price detergent of its own, Wheel.",
             spoken="a low-price detergent of its own, Wheel.",
             hero="a small blue cloth WHEEL is pegged beside the small yellow NIRMA cloth, the same size (on 'Wheel'); LOW "
                  "PRICE, HINDUSTAN LEVER, 1980s",
             typed=J([F.WHEEL] + F.WHEEL_SUB + [F.WHEEL_SRC]), gap_after=0.35)]),
    ("T05_lesson", [
        dict(id=13, text="The lesson: below every premium price is a huge market.",
             spoken="The lesson: below every premium price is a huge market.",
             hero="the top of column B: one big premium sheet high on its line; the line below it fills edge to edge with "
                  "small cloths; THE PREMIUM PRICE above, THE MARKET UNDER IT below",
             typed=J(F.LESSON + F.LESSON2), gap_after=0.12),
        dict(id=14, text="Serve it well, and you can win, even at...",
             spoken="Serve it well, and you can win, even at",
             hero="a whip back to the hook line, exactly as at frame 0: the loop into line 1",
             typed="", gap_after=0.0)]),
]

notes = [
    f"{R}3 a kilo, against Surf's {R}13: {F.BT_NAME}, {F.BT_DATE}, {F.BT_URL}: 'His new yellow detergent powder was "
    "priced at Rs 3.50 per kg, at a time when Hindustan Lever's (now HUL) Surf was priced at Rs 13.' "
    f"{F.TBI_NAME}, {F.TBI_DATE:%d %b %Y}, {F.TBI_URL}: 'started selling it for Rs 3'; Surf 'Priced between Rs 10 and "
    "Rs 15'. Said 'three rupees a kilo' and shown ABOUT RS 3 with the small line '1969 PRICES · NIRMA REPORTED RS 3-RS "
    "3.50' (the brief: price is Rs 3 or Rs 3.50 by source, say 'about'). The coins are one-rupee coins drawn at true "
    "relative scale (generic faces): 3 and 13.",
    f"That's how a backyard detergent took on a giant: {F.BS_NAME}, {F.BS_DATE:%d %b %Y}, {F.BS_URL} (site refused this "
    "machine; excerpt confirmed by standard web searches): 'started manufacturing phosphate-free detergent powder ... in "
    f"his backyard'; {F.INS_NAME}, {F.INS_DATE:%d %b %Y}, {F.INS_URL}: Nirma 'overtakes the long-time market leader, "
    "Hindustan Lever (HLL)'. 'A giant' = Hindustan Lever, Unilever's Indian company (TBI: Surf 'had complete monopoly').",
    f"In 1969, Karsanbhai Patel was a government chemist in Gujarat: {F.TBI_NAME}: 'a chemist at the Gujarat Government's "
    f"Department of Mining and Geology', 'The year was 1969'; {F.BT_NAME}: 'working as a junior chemist in a government "
    "laboratory', 'on a day in 1969'. The lab coat is an illustration (no photo of him is used).",
    f"At home in Ahmedabad, he mixed detergent powder: {F.TBI_NAME}: 'make a detergent from scratch in his backyard in "
    f"Ahmedabad, Gujarat'; {F.BT_NAME}: 'trying to mix Soda Ash and a few other intermediaries', 'His new yellow "
    "detergent powder'. The basin of yellow powder is an illustration.",
    f"and sold it door to door from his bicycle: {F.BT_NAME}: 'would pack them in polythene bags and cycle through the "
    f"neighbourhoods selling the handmade detergent packets door-to-door on his bicycle'; {F.BS_NAME}: 'He continued with "
    "his day job, and sold the detergent while cycling to work'; TBI: 'He would go from door to door'.",
    f"He called it Nirma, and charged about {R}3 a kilo: see line 1 (BT Rs 3.50 per kg; TBI Rs 3). On screen: NIRMA, "
    "ABOUT RS 3, REPORTED RS 3-RS 3.50, 1 KILO · 1969; three Rs 1 coins.",
    f"Surf, from Hindustan Lever, cost about {R}13: BT 'Hindustan Lever's (now HUL) Surf was priced at Rs 13'; TBI 'Priced "
    "between Rs 10 and Rs 15'. On screen: SURF, RS 13; thirteen Rs 1 coins.",
    "Less than a third of the price: Rs 3 / Rs 13 = 0.231 and Rs 3.50 / Rs 13 = 0.269, both under 1/3 (asserted in "
    "facts.py). The third of the 13-coin stack is 4.33 coins high; the 3-coin stack is below it.",
    f"Wide distribution and a catchy jingle made it a household name: {F.SB_NAME}, {F.SB_DATE:%d %b %Y}, {F.SB_URL}: "
    "'Nirma created a new business system that included a new product formulation' ... distribution, packaging and "
    "value pricing; TBI: 'The catchy jingle ... [was] exactly what Karsanbhai Patel ... used to capture India's attention'. "
    "The radio and the packets are illustrations; no jingle words or music are quoted.",
    f"In the 1980s, it moved ahead of Surf: {F.BS_NAME}: 'In the 1980s Nirma took on the might of Hindustan Lever (now "
    "Hindustan Unilever) and moved ahead of Surf to capture a large market share' (via search excerpts); TBI: 'overtake the "
    "big names in the market in the early 1980s'; INSEAD case: 'overtakes the long-time market leader, Hindustan Lever'. "
    "No market-share figure is used (second-hand).",
    f"So the giant answered with the underdog's idea: {F.SB_NAME}: 'HLL, in typical MNC fashion, initially dismissed "
    "Nirma's strategy. However, as Nirma grew rapidly, HLL could see its local competitor was winning in a market it had "
    "disregarded.' The company 'responded with its own offering for this market'.",
    f"a low-price detergent of its own, Wheel: {F.SB_NAME}: 'HLL's new detergent, called Wheel'; 'introduce Wheel at a low "
    f"price point'; {F.HUL_NAME}, {F.HUL_URL}: 'Launched in the 1980s by Hindustan Unilever', 'at an affordable price', "
    "'Mass Fabric Wash segment'. The exact launch year differs between secondary sources (1985/1987/1988; Prahalad and "
    "Hart say 1995): only HUL's '1980s' is shown.",
    "The lesson: below every premium price is a huge market: the film's lesson, from the story above (Prahalad and Hart: "
    "HLL had disregarded that market; Nirma's low price won it). Not financial advice.",
    "Serve it well, and you can win, even at...: the loop line back into line 1 ('three rupees a kilo, against Surf's "
    "thirteen').",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
