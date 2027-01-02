"""Writes script.json for 185 from facts.py (every on-screen string comes from there).

    python3 films/185_tata_jlr_2_3_billion/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Jaguar Land Rover: Tata Paid $2.3B. Was It a Bargain?"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="$2.3 billion: what Tata Motors paid Ford for Jaguar Land Rover in 2008.",
             spoken="Two point three billion dollars: what Tata Motors paid Ford for Jaguar Land Rover in two thousand "
                    "eight.",
             hero="frame 0, THE TAPE-DRAWING WALL AFTER HOURS: white drafting film on a design-studio wall, a faint blue "
                  "grid (1 square = $1 billion); $2.3 BILLION laid in black crepe tape, a black tape 2.3 squares long "
                  "under it, and the question WAS IT A BARGAIN? in red tape",
             typed=J([F.A_KICK, F.A_BIG, F.A_FOR, F.A_KEY, F.A_Q, F.A_INR, F.A_SRC]), gap_after=0.3)]),
    ("T02_ford", [
        dict(id=2, text="Ford had paid $5.2 billion, in the money of the day.",
             spoken="Ford had paid five point two billion, in the money of the day.",
             hero="down the wall: two black tapes to scale, $2.5B JAGUAR 1989 (2.5 squares) and $2.7B LAND ROVER 2000 "
                  "(2.7 squares); a pencil bracket = $5.2B (1989 + 2000 DOLLARS, NOT INFLATION-ADJUSTED)",
             typed=J([F.B_HEAD, F.B_JAG, F.B_JAG_L, F.B_LR, F.B_LR_L, F.B_SUM, F.B_SUM_L, F.B_SRC]), gap_after=0.25),
        dict(id=3, text="Tata paid less than half.",
             spoken="Tata paid less than half.",
             hero="Tata's tape (2.3 squares) is laid under them; a pencil tick at HALF OF $5.2B = $2.6B; it stops short: "
                  "UNDER HALF in red tape",
             typed=J([F.B_TATA, F.B_TATA_L, F.B_HALF, F.B_LESS, F.B_NOTE]), gap_after=0.25),
        dict(id=4, text="Losing billions, Ford wanted to focus on its main brands.",
             spoken="Losing billions, Ford wanted to focus on its main brands.",
             hero="CASH-HUNGRY FORD: \u2212$12.6B (FORD'S LOSS IN 2006) and \u2212$2.7B (2007) in red tape, the two "
                  "brands' tapes peeled off the wall",
             typed=J([F.C_HEAD, F.C_L06, F.C_L06_L, F.C_L07, F.C_L07_L, F.C_WHY, F.C_SRC]),
             gap_after=0.4)]),
    ("T03_fy25", [
        dict(id=5, text="In fiscal 2025, JLR made \u00a32.5 billion before tax:",
             spoken="In fiscal twenty twenty-five, JLR made two point five billion pounds before tax:",
             hero="FY2025 (APR 2024 \u2013 MAR 2025): \u00a32.5 BILLION in green tape lands on 'two'; JLR PROFIT BEFORE "
                  "TAX & EXCEPTIONAL ITEMS",
             typed=J([F.D_YEAR, F.D_YEAR_L, F.D_BIG, F.D_WHAT]), gap_after=0.2),
        dict(id=6, text="its best in a decade, nearly the whole price even after inflation.",
             spoken="its best in a decade, nearly the whole price even after inflation.",
             hero="BEST PROFIT IN A DECADE; TRUE SCALE on the grid: Tata's black tape ($2.3B) with a pencil dashed run to $3.3B "
                  "(the 2008 price in FY25 dollars), and the green FY25 tape \u2248 $3.2B beside it: \u2248 96% OF THE "
                  "PRICE, AFTER INFLATION",
             typed=J([F.D_BEST, F.D_P, F.D_PR, F.D_G, F.D_G_FX, F.D_SHARE, F.D_SRC]), gap_after=0.4)]),
    ("T04_fall", [
        dict(id=7, text="Then, in September 2025, a cyber attack stopped production.",
             spoken="Then, in September twenty twenty-five, a cyber attack stopped production.",
             hero="across the wall: CYBER ATTACK in red tape; SEP and OCT 2025 drawn as a calendar; red tape runs over "
                  "the days from 2 SEP (JLR announces it) to 8 OCT (phased restart): 36 DAYS, PRODUCTION STOPPED",
             typed=J([F.E_HEAD, F.E_SUB, F.E_M1, F.E_M2, F.E_ANN, F.E_RES, F.E_DAYS, F.E_SRC]), gap_after=0.25),
        dict(id=8, text="With US tariffs too, the next year made just \u00a314 million.",
             spoken="With US tariffs too, the next year made just fourteen million pounds.",
             hero="FY2026: \u00a314M lands on 'fourteen'; AFTER TAX \u2212\u00a3244M; TRUE SCALE: the FY25 tape as a "
                  "pencil ghost 3.2 squares long, and FY26 \u2248 $19M as a green sliver 0.02 of a square: the camera "
                  "pushes in to find it",
             typed=J([F.F_YEAR, F.F_YEAR_L, F.F_BIG, F.F_WHAT, F.F_PAT, F.F_WHY, F.F_TARIFF, F.F_GHOST, F.F_STUB,
                      F.F_STUB_FX, F.F_SRC]), gap_after=0.25),
        dict(id=9, text="Latest quarter, to September 2026: \u00a36 million.",
             spoken="Latest quarter, to September twenty twenty-six: six million.",
             hero="LATEST QUARTER, JUL \u2013 SEP 2026: \u00a36M lands on 'six'; APR \u2013 JUN 2026 \u00a3109M; ONE-OFF "
                  "COSTS \u00a3530M \u2192 AFTER TAX \u2212\u00a3451M; OWNER TODAY: TATA MOTORS PASSENGER VEHICLES LTD",
             typed=J([F.G_HEAD, F.G_HEAD_L, F.G_BIG, F.G_WHAT, F.G_PREV, F.G_EXC, F.G_STUB, F.G_OWN, F.G_OWN2, F.G_OWN3,
                      F.G_SRC]), gap_after=0.4)]),
    ("T05_lesson", [
        dict(id=10, text="A business is worth what its owner can make it earn, every year,",
             spoken="A business is worth what its owner can make it earn, every year,",
             hero="THE LESSON in black tape: WORTH = / WHAT THE OWNER / MAKES IT EARN / EVERY YEAR (green, over three "
                  "green tapes: FY25 long, FY26 and the latest quarter slivers)",
             typed=J([F.H_HEAD, F.H_T1, F.H_T2, F.H_T3, F.H_T4]), gap_after=0.15),
        dict(id=11, text="not what the last owner paid.",
             spoken="not what the last owner paid.",
             hero="NOT THE PRICE TAG: the two price tags $5.2B FORD and $2.3B TATA struck through with red tape; NOT "
                  "FINANCIAL ADVICE in pencil",
             typed=J([F.H_NOT, F.H_TAG1, F.H_TAG2, F.H_NOTE]), gap_after=0.3),
        dict(id=12, text="Was it a bargain at...",
             spoken="Was it a bargain at...",
             hero="the camera glides back across the wall to the frame-0 hook ($2.3 BILLION, WAS IT A BARGAIN?): the "
                  "loop into line 1",
             typed="", gap_after=0.0)]),
]

T08 = f"{F.TATA08_NAME} ({F.TATA08_PUB}): {F.TATA08_URL}"
AP = f"{F.AP_NAME} ({F.AP_PUB}): {F.AP_URL}"
FY25 = f"{F.FY25_NAME} ({F.FY25_PUB}): {F.FY25_URL}"
GOV = f"{F.GOV_NAME} ({F.GOV_PUB}): {F.GOV_URL}"
Q2FY26 = f"{F.Q2FY26_NAME} ({F.Q2FY26_PUB}): {F.Q2FY26_URL}"
FY26 = f"{F.FY26_NAME} ({F.FY26_PUB}): {F.FY26_URL}"
Q1FY27 = f"{F.Q1FY27_NAME} ({F.Q1FY27_PUB}): {F.Q1FY27_URL}"
Q2FY27 = f"{F.Q2FY27_NAME} ({F.Q2FY27_PUB}): {F.Q2FY27_URL}"
TMPV = f"{F.TMPV_NAME} ({F.TMPV_PUB}): {F.TMPV_URL}"
FRED = f"{F.FRED_NAME} ({F.FRED_PUB}): {F.FRED_URL}"
notes = [
    f"$2.3 billion, what Tata Motors paid Ford for Jaguar Land Rover, completed 2 Jun 2008: {T08} ('Tata Motors today "
    f"acquired the Jaguar Land Rover businesses from Ford Motor Company for a net consideration of US $2.3 billion'; "
    f"'acquired at a cost of US$ 2.3 billion on a cash free, debt-free basis'). On screen also: about Rs 9,747 crore = "
    f"$2.3B x Rs 42.38 per $ (FRED DEXINUS, 2 Jun 2008; asserted in facts.py): {FRED}. The lead's Rs 9,200 crore "
    f"(Autocar Pro, secondary) is not used. 1 grid square = $1 billion (the wall's scale).",
    f"Ford had paid $5.2 billion, in the money of the day: {AP} ('Ford bought Jaguar for $2.5 billion in 1989 and Land "
    f"Rover for $2.7 billion in 2000.'). $2.5B + $2.7B = $5.2B (asserted); the two are from different years, so the "
    f"sum is always labelled 'in the money of the day'. The lead (The Daily Record, 26 Mar 2008, same AP text) answers "
    f"403; the wording is confirmed in the AP story on NBC News.",
    f"Tata paid less than half: $2.3B < $5.2B / 2 = $2.6B (asserted; in the money of the day). On screen also: Ford put "
    f"about $600 million into the JLR pension plans: {T08} ('Ford has contributed about US $600 million to the Jaguar "
    f"Land Rover pension plans'). The Business Standard lead (27 Mar 2008: under half; largest acquisition by an Indian "
    f"automobile company) answers 403; 'largest acquisition' is dropped.",
    f"Losing billions, Ford wanted to focus on its main brands: {AP} ('Cash-hungry Ford, which lost $12.6 billion in "
    f"2006 and $2.7 billion last year'; 'wants to focus on its main brands').",
    f"In fiscal 2025 (year to 31 March 2025) JLR made GBP 2.5 billion before tax (profit before tax and exceptional "
    f"items): {FY25} ('full year profit before tax was £2.5 billion, up 15% year-on-year and the best PBT in a "
    f"decade'); confirmed again in {FY26} ('down from a profit of ... £2.5bn ... a year ago').",
    f"Its best in a decade ({FY25}), nearly the whole price even after inflation: GBP 2.5B x $1.2762 per GBP (FRED "
    f"EXUSUK, average of the 12 monthly averages Apr 2024-Mar 2025) = $3.19B, about $3.2B; the 2008 price in FY25 "
    f"dollars = $2.3B x 315.812 / 218.815 (FRED CPIAUCNS, FY25 average / Jun 2008) = $3.32B, about $3.3B; $3.19B / "
    f"$3.32B = 96% (all asserted in facts.py): {FRED}. In the money of the day it is more than the price ($3.2B vs "
    f"$2.3B); after inflation it is 'nearly the whole price'. Drawn to scale: 1 square = $1B.",
    f"Then, in September 2025, a cyber attack stopped production: {Q2FY26} ('On 2 September 2025, JLR announced that "
    f"it had been impacted by a cyber incident ... Following a pause in production, manufacturing restarted on a "
    f"phased basis from 8 October 2025'; 'a cyber incident that stopped our vehicle production in September'); {GOV} "
    f"('following the recent cyber-attack'). 36 days = 8 Oct - 2 Sep 2025 (asserted), labelled from the announcement "
    f"to the phased restart.",
    f"With US tariffs too, the next year (FY26, year to 31 March 2026) made just GBP 14 million (profit before tax and "
    f"exceptional items); loss after tax GBP 244 million: {FY26} ('£14m for the full year'; 'the loss after tax was "
    f"£(244)m'; volumes 'impacted by US tariffs, China market challenges ... in addition to production stoppages "
    f"following the cyber incident'). Tariff line: {FY25} ('reduces US trade tariffs on UK auto exports to the US from "
    f"27.5% to 10%, within a quota of 100,000 vehicles'). FY26 in dollars: GBP 14M x $1.3406 (FRED EXUSUK average Apr "
    f"2025-Mar 2026) = $18.8M, about $19M, drawn to scale (0.019 of a square) beside the FY25 ghost.",
    f"Latest quarter published before 2 Jan 2027, to September 2026 (Q2 FY27, Jul-Sep 2026): GBP 6 million before tax "
    f"and exceptional items; exceptional items GBP 530 million; loss after tax GBP 451 million: {Q2FY27}. The quarter "
    f"before (Apr-Jun 2026): GBP 109 million: {Q1FY27}. 109 + 6 = 115 = H1 (asserted). Owner today: Tata Motors "
    f"Passenger Vehicles Limited, the 2008 buyer Tata Motors Limited renamed 13 Oct 2025 under the demerger effective "
    f"1 Oct 2025: {TMPV}; {FY26} ('JLR is a wholly owned subsidiary of Tata Motors Passenger Vehicles Limited').",
    "The lesson, reworded for the latest figures: a business is worth what its owner can make it earn, every year: drawn "
    "from lines 5-9 (GBP 2.5 billion in FY25, GBP 14 million in FY26, GBP 6 million in the latest quarter). No new figure.",
    "Not what the last owner paid: lines 1-3 ($5.2B in the money of the day vs $2.3B). Not financial advice (on screen).",
    "Was it a bargain at...: loops into line 1 ('Two point three billion dollars'). No new figure.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
