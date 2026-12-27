"""Writes script.json for 162 from facts.py (every on-screen string comes from there).

    python3 films/162_toblerone_shrinkflation/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "What Is Shrinkflation? Toblerone Cut 10% and Kept the Box"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join
P = F.GBP

takes = [
    ("T01_hook", [
        dict(id=1, text="10% less chocolate, in the same box.",
             spoken="Ten percent less chocolate, in the same box.",
             hero="frame 0, THE AISLE AFTER HOURS: a header card WHAT IS SHRINKFLATION? over a chocolate shelf; a cut-away "
                  "carton holds the bar drawn to scale by weight, its gaps glowing red; an e-paper label reads 400 G -> 360 G "
                  "and a big red -10% CHOCOLATE; SAME BOX bracket; the gaps flare on 'Ten'",
             typed=J(F.Q_TXT + [F.HOOK_PCT, F.HOOK_PCT_LAB, F.HOOK_G, F.HOOK_SAME, F.HOOK_SRC, F.SCALE_NOTE]),
             gap_after=0.12),
        dict(id=2, text="That's shrinkflation. Toblerone did it in 2016.",
             spoken="That's shrinkflation. Toblerone did it in twenty sixteen.",
             hero="down one shelf: an e-paper label refreshes to SHRINKFLATION: LESS IN THE PACK, SAME PRICE; a tag "
                  "TOBLERONE · UK · 2016 lands on 'twenty'",
             typed=J([F.DEF_HEAD] + F.DEF_LINES + [F.DEF_TAG]), gap_after=0.3)]),
    ("T02_cut", [
        dict(id=3, text="In the UK, Mondelez widened the gaps between the peaks.",
             spoken="In the UK, Mondelez widened the gaps between the peaks.",
             hero="the next shelf: a full bar (peaks touching) in its carton; on 'widened' the peaks narrow and the gaps "
                  "open while the carton stays the same length; UK · REPORTED 8 NOV 2016, MONDELEZ WIDENS THE GAPS",
             typed=J([F.CUT_HEAD, F.CUT_MAKER]), gap_after=0.25),
        dict(id=4, text="The 400-gram bar became 360 grams,",
             spoken="The four hundred gram bar became three hundred sixty grams,",
             hero="the big bar's e-paper label: 400 G (on 'four'), then the refresh flash to 360 G (on 'three'); -40 G in red",
             typed=J(list(F.LBL_BIG) + [F.CUT_BIG_TXT]), gap_after=0.15),
        dict(id=5, text="the 170 bar, 150.",
             spoken="the one seventy bar, one fifty.",
             hero="a smaller carton below: 170 G -> 150 G lands on 'fifty'; -20 G",
             typed=J(list(F.LBL_SMALL) + [F.CUT_SMALL_TXT]), gap_after=0.25),
        dict(id=6, text="Same box, same price.",
             spoken="Same box, same price.",
             hero="the barcode scanner's red line sweeps the two labels; SAME LENGTH · SAME BOX · SAME PRICE tick on",
             typed=J(F.SAME + [F.SAME_SRC]), gap_after=0.25),
        dict(id=7, text="Mondelez blamed higher ingredient costs.",
             spoken="Mondelez blamed higher ingredient costs.",
             hero="a printed notice taped to the shelf edge: MONDELEZ, 2016, its own words 'we are experiencing higher "
                  "costs for numerous ingredients'",
             typed=J([F.WHY_HEAD] + F.WHY_QUOTE + [F.WHY_SRC]), gap_after=0.4)]),
    ("T03_back", [
        dict(id=8, text="After a backlash, the peaks returned in 2018, at 200 grams.",
             spoken="After a backlash, the peaks returned in twenty eighteen, at two hundred grams.",
             hero="the next bay: 2018: THE PEAKS COME BACK; the 150 g gapped bar beside the new 200 g bar with no gaps, "
                  "both to scale by weight; 200 G lands on 'two'",
             typed=J([F.BACK_HEAD, F.BACK_SUB] + list(F.BACK_LBL)), gap_after=0.25),
        dict(id=9, text=f"The 150 sold for {P}1. The new bar was expected at {P}2.50.",
             spoken="The one fifty sold for one pound. The new bar was expected at two pounds fifty.",
             hero="two e-paper price labels: £1.00 lands on 'one pound' with one coin in the tray; £2.50 EXPECTED lands "
                  "on 'two' with two £1 coins and a 50p (true diameters); THE GROCER · JUL 2018",
             typed=J([F.PRICE_TXT_150, F.PRICE_TXT_200, F.EXPECTED, F.PRICE_SRC]), gap_after=0.25),
        dict(id=10, text=f"Per 100 grams, that's 67p, then {P}1.25:",
             spoken="Per hundred grams, that's sixty-seven pence, then one pound twenty-five:",
             hero="a thermal receipt curls out: PRICE PER 100 G; two bars to scale: 67p (on 'sixty') and £1.25 (on "
                  "'one pound'); the division lines print",
             typed=J([F.UNIT_HEAD, F.UNIT_TXT_150, F.UNIT_TXT_200] + F.UNIT_MATH), gap_after=0.12),
        dict(id=11, text="87.5% more for every gram.",
             spoken="eighty-seven point five percent more for every gram.",
             hero="the extra part of the £1.25 bar turns red; +87.5% MORE PER GRAM lands on 'eighty'; AT THE EXPECTED "
                  "£2.50 · 2018",
             typed=J([F.UP_TXT, F.UP_LAB, F.UP_NOTE]), gap_after=0.4)]),
    ("T04_lesson", [
        dict(id=12, text="Shrinkflation hides a price rise in the pack.",
             spoken="Shrinkflation hides a price rise in the pack.",
             hero="the header card at the top of bay two: THE PRICE RISE YOU DON'T SEE",
             typed=J(F.LESSON_HEAD), gap_after=0.25),
        dict(id=13, text="So check the price per 100 grams, not the box or sticker,",
             spoken="So check the price per hundred grams, not the box or sticker,",
             hero="a big e-paper shelf label close up: the small PER 100 G line is swept by the red scanner line and "
                  "circled; UNIT PRICE: THE ONE TO COMPARE; IGNORE BOX SIZE AND STICKER PRICE",
             typed=J([F.CHECK, F.NOT_BOX]), gap_after=0.12),
        dict(id=14, text="or you'll pay the same for...",
             spoken="or you'll pay the same for",
             hero="a whip back up to the hook shelf, exactly as at frame 0: the loop into line 1",
             typed="", gap_after=0.0)]),
]

notes = [
    f"10% less chocolate, in the same box: the UK 400g bar became 360g in Nov 2016 (40 g = 10%, asserted): {F.ITV16_NAME}, "
    f"{F.ITV16_DATE:%d %b %Y}, {F.ITV16_URL} (read in the STV News archive copy, {F.STV16_URL}: 'The move has resulted in "
    "the weight of a 400g bar being reduced to 360g, whilst the 170g bar now weighs 150g.'); "
    f"{F.IT_NAME}, {F.IT_DATE:%d %b %Y}, {F.IT_URL}: Mondelez reduced the weight of its 400g and 170g bars 'while keeping "
    f"the price and the packaging the same'; {F.ESM_NAME}, {F.ESM_DATE:%d %b %Y}, {F.ESM_URL}: 'about 10 percent smaller'. "
    "On screen: 400 G -> 360 G, -10% CHOCOLATE, SAME BOX, TOBLERONE, UK · 2016. The bar is drawn with its chocolate to "
    "scale by weight (90% of the carton), an illustration, no brand art.",
    f"That's shrinkflation. Toblerone did it in 2016: {F.IT_NAME}: 'shrinkflation, where shrinking pack contents allows for "
    "a backdoor price rise'. Definition on screen: LESS IN THE PACK, SAME PRICE.",
    f"In the UK, Mondelez widened the gaps between the peaks: {F.FORT_NAME}, {F.FORT_DATE:%d %b %Y}, {F.FORT_URL}: 'The length "
    "of the bar will stay the same, but there will be a bigger space between each chunky chocolate triangle'; UK only "
    "(Irish Times: the 170g bar stayed full size in the Republic of Ireland). ITV/STV: 'increased the gap between the peaks'.",
    "The 400-gram bar became 360 grams: ITV/STV 8 Nov 2016 and Fortune 8 Nov 2016 (both quoted above). -40 G asserted.",
    "the 170 bar, 150: same sources; Fortune calls the 170g bar 'the most common'. -20 G (11.8%) asserted.",
    f"Same box, same price: {F.IT_NAME}: 'while keeping the price and the packaging the same'; Fortune: 'The length of the bar "
    f"will stay the same'; {F.ESM_NAME}: 'Rather than increasing prices'. No 2016 shelf price is shown (none confirmed).",
    f"Mondelez blamed higher ingredient costs: Mondelez's Facebook statement quoted by {F.FORT_NAME}: 'like many other "
    "companies, we are experiencing higher costs for numerous ingredients'; ITV/STV: 'the move was due to the higher cost "
    "of ingredients'. The notice on screen quotes those words (a recreation, typed, not a copy of the post).",
    f"After a backlash, the peaks returned in 2018, at 200 grams: {F.ITV16_NAME} (the backlash, 8 Nov 2016); {F.ITV18_NAME}, "
    f"{F.ITV18_DATE:%d %b %Y}, {F.ITV18_URL} (STV copy {F.STV18_URL}): 'Toblerone is to revert back to its original design', "
    f"'increase in weight from 150g to 200g'; {F.CN_NAME}, {F.CN_DATE:%d %b %Y}, {F.CN_URL}: '150g Toblerone is no longer "
    "being manufactured'. The 200g bar is drawn to scale by weight beside the 150g bar (illustration).",
    f"The 150 sold for £1. The new bar was expected at £2.50: {F.GROCER_NAME}, {F.GROCER_MONTH}, {F.GROCER_URL}: 'The 150g bar "
    "sells for £1, while the 200g one is expected to retail at £2.50, or £2 on promotion, a price hike of at least 50% by "
    "weight' (the site refused this machine with a captcha; confirmed through two standard web searches of the article, "
    f"27 Dec 2026). The £1 is confirmed independently: {F.CP_NAME}, {F.CP_DATE:%d %b %Y}, {F.CP_URL}: 'more than double "
    "previous price of around £1'; the Guardian put the 200g RRP at £3.09 (higher; description only). On screen: £1.00, "
    "£2.50 EXPECTED, THE GROCER · JUL 2018 · UK PRICES. Coins: one £1; two £1 + a 50p (Royal Mint diameters 23.43 mm "
    "and 27.30 mm, drawn to scale, generic faces).",
    "Per 100 grams, that's 67p, then £1.25: £1.00 / 150 g x 100 = 66.7p, said and shown as 67p; £2.50 / 200 g x 100 = "
    "£1.25 (asserted in facts.py). The two bars on the receipt are to scale (125 : 66.7).",
    "87.5% more for every gram: £1.25 / £0.6667 - 1 = 0.875 (asserted). At the £2 promotional price it is +50% (The "
    "Grocer's 'at least 50% by weight'); at the Guardian's £3.09 RRP it is +131.7% (description only). On screen: AT THE "
    "EXPECTED £2.50 · 2018.",
    f"Shrinkflation hides a price rise in the pack: {F.IT_NAME}: 'shrinking pack contents allows for a backdoor price rise'. "
    "Same price for 10% less chocolate = 11.1% more per gram (asserted; description only).",
    "So check the price per 100 grams, not the box or sticker: the lesson (the unit price, price per 100 g, is the "
    "comparable figure; shown on an e-paper shelf label drawn for the film, a generic label).",
    "or you'll pay the same for...: the loop line back into line 1 ('ten percent less chocolate, in the same box').",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
