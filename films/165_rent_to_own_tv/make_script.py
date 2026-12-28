"""Writes script.json for 165 from facts.py (every on-screen string comes from there).

    python3 films/165_rent_to_own_tv/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Is Rent-to-Own Worth It? A $300 TV for $832"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="$832 for a $300 TV.", spoken="Eight hundred thirty-two dollars for a three hundred dollar TV.",
             hero="frame 0, THE COUCH IN TV LIGHT: a rust corduroy sofa seen from above at night, lit by the cold "
                  "flicker of a generic 19-inch CRT colour TV lying on the cushions; IS RENT-TO-OWN WORTH IT? glows on "
                  "its screen, a store swing tag on its string reads 19-INCH COLOR TV $300, and $832 sits huge below "
                  "it in cream; the $832 flashes on 'Eight hundred'",
             typed=J(F.HOOK_Q + [F.TAG_TOP, F.TAG_PRICE, F.HOOK_BIG, F.HOOK_SUB, F.HOOK_SRC]), gap_after=0.2),
        dict(id=2, text="Is rent-to-own worth it?", spoken="Is rent to own worth it?",
             hero="the screen's question pulses brighter; the camera eases in on the TV",
             typed="", gap_after=0.5)]),
    ("T02_deal", [
        dict(id=3, text="You take the TV home today. No credit check.",
             spoken="You take the TV home today. No credit check.",
             hero="down the couch: two fluorescent store cards slap down on the cushions, TAKE IT HOME TODAY! and "
                  "NO CREDIT CHECK!, hand-lettered in marker (generic, no store named)",
             typed=J(F.PITCH + F.PITCH2 + [F.PITCH_SRC]), gap_after=0.15),
        dict(id=4, text="In a Congressional Research Service example, it's $16 a week,",
             spoken="In a Congressional Research Service example, it's sixteen dollars a week,",
             hero="a white citation card lands on 'Congressional' (CRS REPORT RS21467, UPDATED 18 APR 2007, EXAMPLE FROM "
                  "2001 HOUSE TESTIMONY: 19-INCH COLOR TV, $300 RETAIL) and a tear-off pad of payment slips below it; on "
                  "'sixteen' an orange store card $16 A WEEK slaps down over the citation and the pad's top slip prints $16.00",
             typed=J(F.CRS_CARD + F.WEEK_CARD + [F.WEEK_SRC]), gap_after=0.12),
        dict(id=5, text="for 52 weeks.", spoken="for fifty-two weeks.",
             hero="52 canary payment slips deal out of a tear-off book into a 4 x 13 grid on 'fifty-two' (true scale: "
                  "one slip per week); 52 WEEKS heads it",
             typed=J([F.GRID_HEAD, F.SLIP_HEAD, F.SLIP_AMT, F.GRID_KEY]), gap_after=0.15),
        dict(id=6, text="Add it up: $832.", spoken="Add it up: eight hundred thirty-two dollars.",
             hero="under the grid 52 x $16 = and then $832 lands on 'eight hundred'",
             typed=J([F.TOTAL_EQ, F.TOTAL_BIG]), gap_after=0.55)]),
    ("T03_cost", [
        dict(id=7, text="Counted as interest, that's about 254% a year.",
             spoken="Counted as interest, that's about two hundred fifty-four percent a year.",
             hero="right of the grid: 254% lands on 'two hundred' on a white rate card; A YEAR, COUNTED AS INTEREST (APR)",
             typed=J([F.APR_BIG] + F.APR_TXT + [F.APR_SRC]), gap_after=0.15),
        dict(id=8, text="The FTC told Congress rent-to-own prices can be two to three times retail.",
             spoken="The F T C told Congress rent to own prices can be two to three times retail.",
             hero="three $300 store tags in a row; a bar of the $832 deal runs across them and stops at 2.8 of them; "
                  "WHAT RENT-TO-OWN CAN COST: 2-3x THE RETAIL PRICE lands on 'two to three'; FTC statement to Congress, 26 Jul 2011",
             typed=J([F.FTC_SUB, F.FTC_BIG, F.FTC_TXT, F.DEAL_MULT, F.FTC_SRC] + F.TAGS3), gap_after=0.5)]),
    ("T04_lesson", [
        dict(id=9, text="You can hand it back any week.", spoken="You can hand it back any week.",
             hero="a white card: WEEK-TO-WEEK LEASE, RETURN IT ANY TIME; small: PRICE INCLUDES DELIVERY AND REPAIRS "
                  "(the deal's own side, CRS and FTC)",
             typed=J(F.BACK_TXT + [F.BACK_SUB, F.BACK_SRC]), gap_after=0.15),
        dict(id=10, text="But pay until it's yours, and that's $532 over the store price.",
             spoken="But pay until it's yours, and that's five hundred thirty-two dollars over the store price.",
             hero="back on the grid: a red marker line cuts slip 19 three-quarters through ($300 STORE PRICE, 18.75 "
                  "slips); every slip after it turns red and +$532 MORE THAN THE $300 PRICE is written over them on 'five hundred'",
             typed=J([F.PRICE_LINE, F.EXTRA_BIG, F.EXTRA_TXT]), gap_after=0.35),
        dict(id=11, text="Instead, save the same $16 a week.", spoken="Instead, save the same sixteen dollars a week.",
             hero="the red fades back; the first slips light up TV-blue one by one from week 1: SAVE $16 A WEEK",
             typed=J(F.SAVE_TXT), gap_after=0.15),
        dict(id=12, text="In 19 weeks, you can buy the TV outright.",
             spoken="In nineteen weeks, you can buy the TV outright.",
             hero="the blue run stops at slip 19 on 'nineteen': a bracket 19 WEEKS, 19 x $16 = $304, BUY IT OUTRIGHT",
             typed=J([F.SAVE_BIG, F.SAVE_EQ, F.SAVE_TXT2]), gap_after=0.25),
        dict(id=13, text="Or rent it for a year, and pay...", spoken="Or rent it for a year, and pay",
             hero="whip back up the couch to the frame-0 TV and $832: the loop into line 1 ('Eight hundred thirty-two "
                  "dollars ...')",
             typed="", gap_after=0.0)]),
]

U, D7, D1 = F.CRS_URL, f"{F.CRS_DATE:%d %b %Y}", f"{F.HEARING_DATE:%d %b %Y}"
notes = [
    f"$832 for a $300 TV: {F.CRS_NAME}, updated {D7}, {U}: 'One example was a 19-inch color television with a retail "
    "price of $300. The rent-to-own agreement was for $16 per week for 52 weeks resulting in a total purchase price of "
    f"$832.' Footnote 2: from testimony at the House Financial Services subcommittee hearing on H.R. 1701, {D1}. "
    "On screen: CRS REPORT RS21467 (2007), EXAMPLE FROM 2001 HOUSE TESTIMONY.",
    "Is rent-to-own worth it?: the hook question (no figure).",
    f"You take the TV home today. No credit check.: CRS {D7}: 'The transaction typically does not require a down "
    "payment or a credit check.' FTC statement 26 Jul 2011 (oral summary, hearing record): 'RTO agreements typically do "
    "not require any downpayment or credit check'. The store cards are generic (no store named).",
    f"In a Congressional Research Service example, it's $16 a week: CRS RS21467 ({D7}): '$16 per week'.",
    "for 52 weeks: CRS RS21467: 'for 52 weeks'. 52 slips, one per weekly payment (illustration of the count).",
    "Add it up: $832: CRS RS21467: 'a total purchase price of $832'; 52 x $16 = $832 (asserted in facts.py).",
    f"Counted as interest, that's about 254% a year: CRS RS21467: 'The APR for this transaction would be about 254%.' "
    "Re-computed in facts.py: 52 weekly payments of $16 against a $300 cash price, first payment one week after "
    "delivery: weekly rate 4.887%, x 52 = 254.1% APR (if the first $16 were paid at delivery it would be 271%: not "
    "shown). Shown as 254% with '\u2248 ABOUT'.",
    f"The FTC told Congress rent-to-own prices can be two to three times retail: {F.FTC_NAME}, {F.FTC_DATE:%d %b %Y}, "
    f"{F.FTC_URL} (the lead's ftc.gov PDF answers 404): 'the prices charged by the industry for purchasing the "
    "merchandise (which can be two to three times higher than retail prices)'. CRS 2007 agrees: 'two to three times "
    "(sometimes more) the retail price'. This deal: 832 / 300 = 2.77 -> shown as 2.8x.",
    f"You can hand it back any week: CRS {D7}: 'The consumer is not obligated to extend the lease beyond the current "
    "monthly or weekly period. If the agreement is not renewed the item may simply be returned.'; FTC 2011: 'consumers "
    "are under no obligation to continue making payments beyond the current weekly or monthly period'. Small line: CRS: "
    "'Rent-to-own agreements usually include delivery, setup, pickup, and repair service. The costs of these \"free\" "
    "services are reflected in the rent-to-own prices.'",
    "But pay until it's yours, and that's $532 over the store price: $832 - $300 = $532 (asserted). The $300 line "
    "sits after 300 / 16 = 18.75 slips. (The FTC's 2000 survey figure of 70% of merchandise bought is disputed by "
    "industry data, under 40%, in the same FTC statement: not used.)",
    "Instead, save the same $16 a week: arithmetic on the CRS example; Consumer Reports, 22 Jun 2011 (release): 'If you "
    "can afford the weekly or monthly payment of a rent-to-own agreement, consider saving that amount instead.'",
    "In 19 weeks, you can buy the TV outright: 19 x $16 = $304 >= $300 > 18 x $16 = $288 (asserted). Prices as in the "
    "2001 example; today's prices differ.",
    "Or rent it for a year, and pay...: 52 weeks = a year; loops into line 1 ('$832 for a $300 TV'). Not financial "
    "advice.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
