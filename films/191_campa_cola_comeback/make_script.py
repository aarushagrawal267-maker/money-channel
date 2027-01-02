"""Writes script.json for 191 from facts.py (every on-screen string comes from there).

    python3 films/191_campa_cola_comeback/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Campa Cola Comeback: \u20b922 Crore Buy, \u20b94,700 Crore Sales"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="In 2022, Reliance reportedly paid \u20b922 crore for an old cola: Campa.",
             spoken="In twenty twenty-two, Reliance reportedly paid twenty-two crore rupees for an old cola: Campa.",
             hero="frame 0, THE CARROM BOARD AT NIGHT: a huge carrom board from straight above under a hanging bulb; "
                  "printed in carrom black and red on the pale plywood: CAMPA COLA · 2022 / \u20b922 CRORE (red) / "
                  "REPORTED · PTI, AUG 2022 / WHY BUY A / FADED NAME?; the red queen, a plain coin, sits in the "
                  "centre circle",
             typed=J([F.A_KICK, F.BUY_TXT, F.A_TAG] + F.A_Q), gap_after=0.3)]),
    ("T02_exit", [
        dict(id=2, text="It began in 1977, when Coca-Cola quit India rather than share its formula.",
             spoken="It began in nineteen seventy-seven, when Coca-Cola quit India rather than share its formula.",
             hero="a whip to the top-left pocket: a black coin labelled COCA-COLA; 1977 prints big; on 'quit' the black "
                  "coin slides along the corner arrow into the pocket (a trail wiped through the boric powder); LEFT "
                  "INDIA; a score slip in pencil: THE TERMS: 60% OF ITS SHARES TO INDIANS, PLUS THE FORMULA · FERA "
                  "RULES · PTI, JUN 2025",
             typed=J([F.B_YEAR, F.B_COKE, F.B_LEFT] + F.B_TERMS + [F.B_TERMS_SRC]), gap_after=0.25),
        dict(id=3, text="Campa, from Coke's old bottler, filled the gap.",
             spoken="Campa, from Coke's old bottler, filled the gap.",
             hero="the red queen glides up the diagonal from the centre into the empty spot the black coin left; CAMPA "
                  "prints beside it; PURE DRINKS / COCA-COLA'S FORMER BOTTLER; slip LATE 1970S · OPEN MAGAZINE, "
                  "SEP 2022",
             typed=J([F.B_CAMPA] + F.B_PURE + [F.B_PURE_SRC]), gap_after=0.3)]),
    ("T03_return", [
        dict(id=4, text="In 1993, Coke returned and bought Thums Up and its sister brands.",
             spoken="In nineteen ninety-three, Coke returned and bought Thumbs Up and its sister brands.",
             hero="across the top to the right-hand pocket: 1993 prints; three natural coins THUMS UP, LIMCA, GOLD "
                  "SPOT; a black striker COCA-COLA IS BACK shoots from the baseline on 'returned' and the three coins "
                  "drop into the pocket one after another on 'bought'; BOUGHT FROM PARLE; slip BUSINESS TODAY, DEC 2017",
             typed=J([F.C_YEAR] + F.C_STRIKER + F.PARLE + [F.C_BOUGHT, F.C_SRC]), gap_after=0.25),
        dict(id=5, text="Campa faded away.",
             spoken="Campa faded away.",
             hero="back to the queen: it greys and dims under a film of powder; DELHI PLANT SHUT · 2000\u201301; slip "
                  "BUSINESS TODAY, MAR 2023",
             typed=J([F.C_FADE, F.C_FADE_SRC]), gap_after=0.3)]),
    ("T04_relaunch", [
        dict(id=6, text="In 2023, Reliance relaunched it at low prices, through its huge distribution network.",
             spoken="In twenty twenty-three, Reliance relaunched it at low prices, through its huge distribution network.",
             hero="the queen, red again, slides back down the diagonal to the centre; RELAUNCHED · MAR 2023 / COLA · "
                  "LEMON · ORANGE; a price slip 200 ML \u20b910 (ENTRY PACK · DECCAN HERALD, MAR 2023); on "
                  "'distribution' four red routes run from the centre to the four sides of the board",
             typed=J([F.D_YEAR, F.D_FLAV] + F.D_PRICE + [F.D_PRICE_SRC]), gap_after=0.25),
        dict(id=7, text="The reported \u20b922 crore bought only the name; the new plants cost far more.",
             spoken="The reported twenty-two crore bought only the name; the new plants cost far more.",
             hero="up to the hook's \u20b922 CRORE: a red pencil box and BRAND NAME ONLY; then GREENFIELD PLANTS IN 12 "
                  "STATES (RELIANCE, APR 2026) with twelve small plant marks",
             typed=J([F.BUY_TXT, F.D_NAME] + F.D_PLANTS + [F.D_PLANTS_SRC]), gap_after=0.3)]),
    ("T05_twist", [
        dict(id=8, text="In the year to March 2026, gross sales of Campa topped \u20b94,700 crore.",
             spoken="In the year to March twenty twenty-six, gross sales of Campa topped four thousand seven hundred "
                    "crore rupees.",
             hero="down to the bottom half, TO SCALE: \u20b9?,???+ CRORE printed as a placeholder; on 'four thousand' "
                  "it lands as \u20b94,700+ CRORE and 47 coins settle in an 8-wide grid (key: one coin = 1 COIN = \u20b9100 "
                  "CRORE; slip COINS DRAWN TO SCALE); GROSS SALES · FY26; FY26 = APR 2025\u2013MAR 2026; beside them the 2022 price as a 22% wedge "
                  "of one coin (\u20b922 CRORE / THE NAME, 2022)",
             typed=J([F.SALES_NUM + " CRORE", F.E_LABEL, F.E_KEY, F.E_FY, F.E_SRC, F.E_SCALE] + F.E_SLIVER), gap_after=0.2),
        dict(id=9, text="That's sales, not profit.",
             spoken="That's sales, not profit.",
             hero="a red rubber stamp NOT PROFIT slams across the coins",
             typed=J([F.E_STAMP]), gap_after=0.25),
        dict(id=10, text="Reliance calls it India's fourth-largest fizzy-drink brand.",
             spoken="Reliance calls it India's fourth-largest fizzy drink brand.",
             hero="the queen with a big red 4TH; LARGEST CARBONATED SOFT DRINKS BRAND IN INDIA; RELIANCE SAYS · "
                  "APR 2026",
             typed=J([F.F_RANK] + F.F_CLAIM + [F.F_SRC]), gap_after=0.3)]),
    ("T06_lesson", [
        dict(id=11, text="Old brands live on in memory. Price and reach can wake them up.",
             spoken="Old brands live on in memory. Price and reach can wake them up.",
             hero="the camera pulls back over the whole board: MEMORY + PRICE + REACH; then it glides home to the "
                  "frame-0 hook (the loop into line 1)",
             typed=J(F.G_LESSON), gap_after=0.0)]),
]

P1 = f"{F.PTI22_NAME} ({F.PTI22_PUB}): {F.PTI22_URL}"
R_ = f"{F.RIL_NAME} ({F.RIL_PUB}): {F.RIL_URL}"
P2 = f"{F.PTI25_NAME} ({F.PTI25_PUB}): {F.PTI25_URL}"
O_ = f"{F.OPEN_NAME} ({F.OPEN_PUB}): {F.OPEN_URL}"
notes = [
    f"Rs 22 crore, 2022, REPORTED: {P1}: 'has acquired the home-grown soft drink brand Campa from Delhi-based Pure "
    f"Drinks Group, said sources. The deal is estimated to be around Rs 22 crore'. Not disclosed by Reliance: spoken "
    f"'reportedly', shown with 'REPORTED · PTI, AUG 2022'. Cross-check: {F.BT23_NAME} ({F.BT23_PUB}).",
    f"1977: {P2}: the government wanted Coca-Cola 'to not just transfer 60 per cent of the shares of its Indian firm but "
    f"also the formula for its concentrate to Indian shareholders. The company said it was agreeable to transferring a "
    f"majority of the shares but not the formula ... The company exited the Indian market as the government denied a "
    f"licence to import the Coke concentrate'; the rules were the Foreign Exchange Regulation Act. {O_}: 'evicted from "
    f"India in 1977 for refusing to divulge the secret formula behind Coke'. {F.ATLAS_NAME} ({F.ATLAS_PUB}): FERA "
    f"'required many multinationals to hand over 60% of the equity in their local subsidiaries to Indian partners'. "
    f"(60% to Indians leaves a 40% foreign stake: asserted in facts.py.) No politician named.",
    f"Campa from Coke's old bottler, late 1970s: {O_}: 'Pure Drinks started by being Coca-Cola's local bottling partner "
    f"in 1949'; 'Campa Cola emerged along with a number of soft drinks to fill the void left behind by Coca-Cola'; "
    f"'Campa Cola and Thums Up came to dominate the market through the late '70s and '80s' (not called the biggest). "
    f"Atlas Obscura: 'Pure Drinks used its expansive distribution network to disseminate a new product, Campa Cola'.",
    f"1993 and the Parle brands: {F.BT17_NAME} ({F.BT17_PUB}): 'the desi brands it bought over from the Chauhans of "
    f"Parle back in 1993' (Thums Up, Maaza, Gold Spot, Citra, Limca). {F.BT23_NAME} ({F.BT23_PUB}): 'Coca-Cola acquired "
    f"the three Parle brands [Thums Up, Gold Spot, Limca] on its re-entry'. {P2}: 'Coca-Cola made a comeback in October "
    f"1993'. {F.DH26_NAME} ({F.DH26_PUB}): Gold Spot bought 'as part of its purchase of Parle's beverage business in 1993'.",
    f"Campa faded: {F.BT23_NAME} ({F.BT23_PUB}): 'Campa started losing market share after Pepsi and Coca Cola entered the "
    f"Indian market in the 1990s'; 'In 2000-2001, Campa Cola's bottling plant and offices in Delhi were shut'. {O_}: "
    f"'Campa Cola's decline was swift'.",
    f"Relaunch 2023 at low prices: {F.BT23_NAME} ({F.BT23_PUB}): Reliance Consumer Products 're-launched the iconic "
    f"beverage brand Campa' 'on Thursday' (9 Mar 2023): Campa Cola, Campa Lemon, Campa Orange. {F.DH23_NAME} "
    f"({F.DH23_PUB}): 'Campa Cola's entry point too is their 200 ml polyethene terephthalate (PET) bottles priced at Rs "
    f"10'; Campa 'has its unit prices set considerably lower than its competitors including Coca-Cola and Pepsi'. "
    f"Distribution: {F.BT26_NAME} ({F.BT26_PUB}): the CFO credits 'distribution depth', '5,000-plus distributors' "
    f"(no number shown).",
    f"The name only; plants cost far more: Rs 22 crore bought the brand from Pure Drinks (PTI, above). {R_}, slide 33: "
    f"'addition of high speed bottling lines spanning across multiple greenfield plants in 12 states'. No spending "
    f"figure is shown: Reliance states none. Backing for 'far more' (notes only): {F.OB25_NAME} ({F.OB25_PUB}): RCPL "
    f"'reportedly planning ... an investment plan ranging between Rs 6,000 and Rs 8,000 crore', '10-12 new greenfield and "
    f"co-packing plants' (a plan, several brands).",
    f"Rs 4,700+ crore gross sales in FY26 (1 Apr 2025 - 31 Mar 2026): {R_}, slide 31: 'Campa brand has achieved Rs "
    f"4,700+ Cr gross sales in FY26'. Spoken 'topped'. GROSS SALES, not profit and not a return on the Rs 22 crore (the "
    f"price of a name vs a year's sales). Cross-check: {F.BT26_NAME} ({F.BT26_PUB}). TO SCALE: 1 coin = Rs 100 crore: "
    f"47 coins = Rs 4,700 crore; Rs 22 crore = 0.22 coin (a 79.2 degree wedge) (asserted in facts.py).",
    "Sales, not profit: the figure is gross sales (Reliance's words); Reliance does not give Campa's profit.",
    f"4th largest: {R_}, slide 31: 'making it India's 4th largest carbonated soft drinks brand with double digit market "
    f"share in key markets'. Reliance's own claim: attributed ('Reliance calls it...', 'RELIANCE SAYS'). (The lead's "
    f"'producer' was Business Today's word; the primary says 'brand'.)",
    "Lesson (the film's view, no number): a forgotten brand keeps its memory; low prices (DH, Mar 2023) and distribution "
    "(Business Today, Apr 2026) brought it back. Loops into line 1. Not financial advice.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
