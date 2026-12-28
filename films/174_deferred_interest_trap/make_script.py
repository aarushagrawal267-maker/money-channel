"""Writes script.json for 174 from facts.py (every on-screen string comes from there).

    python3 films/174_deferred_interest_trap/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "No Interest If Paid in Full? The Deferred Interest Trap"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="$65 of interest on a $100 balance.",
             spoken="Sixty-five dollars of interest on a one hundred dollar balance.",
             hero="frame 0, THE BEAD RUG: an oatmeal wool work rug in morning light, seen from above; a white number "
                  "card with $65 (red) OF INTEREST / ON A $100 BALANCE?; under it, at true scale (1 bead = $1), one "
                  "square of 100 gold glass beads and 65 red glass beads",
             typed=J([F.A_NUM, F.A_TXT, F.A_ON, F.A_GOLD, F.A_RED, F.A_KEY, F.A_SRC]), gap_after=0.25),
        dict(id=2, text="That's the catch behind \u201cno interest if paid in full.\u201d",
             spoken="That's the catch behind \"no interest if paid in full.\"",
             hero="down the rug to a yellow promo card (a recreation of the CFPB example's offer wording): big NO "
                  "INTEREST, a small pale 'if', PAID IN FULL / IN 12 MONTHS*, grey fine-print rows; the camera "
                  "leans in on the small 'if'",
             typed="", gap_after=0.45)]),
    ("T02_example", [
        dict(id=3, text="The CFPB's example: a $400 TV on a store card,",
             spoken="The CFPB's example: a four hundred dollar TV on a store card,",
             hero="a picture card of a TV labelled $400 TV and a plain store card; a birch tray fills with four "
                  "squares of gold beads on 'four hundred' (400 beads = $400)",
             typed=J([F.C_HEAD, F.C_SRC, F.C_TV, F.C_CARD]), gap_after=0.15),
        dict(id=4, text="\u201cno interest if paid in full in 12 months,\u201d at 25%.",
             spoken="no interest if paid in full in twelve months, at twenty-five percent.",
             hero="the promo card's IN 12 MONTHS* gets a pencil underline; a round red 25% APR sticker lands on the "
                  "TV card on 'twenty-five'",
             typed=J([F.C_APR, F.C_APR_TXT]), gap_after=0.3),
        dict(id=5, text="You pay $25 a month: $300 total.",
             spoken="You pay twenty-five dollars a month: three hundred total.",
             hero="the tray: 25 gold beads lift away per month, 12 months ticked off on a month strip; $300 PAID "
                  "over three empty squares on 'three hundred'; beside the tray a frosted lid over a small tray "
                  "where faint red beads gather month by month",
             typed=J([F.D_PAY] + [F.D_PAID]), gap_after=0.35),
        dict(id=6, text="At the deadline, $100 is left,",
             spoken="At the deadline, one hundred dollars is left,",
             hero="the last square of 100 gold beads: $100 LEFT; THE DEADLINE stamped on month 12",
             typed=J([F.D_LEFT, F.D_DEAD]), gap_after=0.2)]),
    ("T03_reveal", [
        dict(id=7, text="so the card adds all the interest it tracked since day one:",
             spoken="so the card adds all the interest it tracked since day one:",
             hero="the frosted lid lifts off: under it 65 red beads, gathered since month 1; INTEREST SINCE DAY ONE",
             typed=J([F.E_LID, F.E_LID_SUB]), gap_after=0.15),
        dict(id=8, text="$65. Now you owe $165.",
             spoken="sixty-five dollars. Now you owe one hundred sixty-five.",
             hero="+$65 lands on 'sixty-five' beside the red beads (true scale next to the 100 gold); a bracket "
                  "over gold and red: NOW YOU OWE $165 on 'one hundred sixty-five'",
             typed=J([F.E_NUM, F.E_NUM_TXT, F.E_OWE, F.E_OWE_NUM, F.E_OWE_SUB, F.E_SRC]), gap_after=0.45),
        dict(id=9, text="Bankrate found retail cards averaged 30.14%.",
             spoken="Bankrate found retail cards averaged thirty point one four percent.",
             hero="whip right to a white card: AVERAGE RETAIL CARD APR / 30.14% on 'thirty'; bars to scale: the CFPB "
                  "example 25% vs 30.14%; store-only cards 31.64%; BANKRATE, 110 CARDS, JUL 2025",
             typed=J([F.F_HEAD, F.F_NUM, F.F_EX, F.F_STORE, F.F_SRC]), gap_after=0.5)]),
    ("T04_lesson", [
        dict(id=10, text="The tell is the word \u201cif.\u201d",
             spoken="The tell is the word \"if.\"",
             hero="up to the lesson: THE TELL over a big 'if' cut from the promo card, circled in red pencil on 'if'",
             typed=J([F.B_TELL, F.B_FINE]), gap_after=0.25),
        dict(id=11, text="Divide the price by one month less than the promo, and pay that monthly,",
             spoken="Divide the price by one month less than the promo, and pay that monthly,",
             hero="a rule card: $400 \u00f7 11 = $36.37 A MONTH; a strip of 11 month boxes, the tray of 400 beads "
                  "emptying in 11 handfuls, PAID OFF IN 11 MONTHS",
             typed=J([F.G_RULE, F.G_CALC, F.G_PAY, F.G_PAY_TXT, F.G_DONE]), gap_after=0.2),
        dict(id=12, text="or pick a true 0% offer, before the \u201cif\u201d costs you...",
             spoken="or pick a true zero percent offer, before the \"if\" costs you",
             hero="a green-edged card: 0% INTRO APR FOR 12 MONTHS / OWE $100, NOT $165; then the pull-back over the "
                  "whole rug and back up into the frame-0 card (the loop into line 1: '$65 of interest')",
             typed=J([F.G_ZERO_SUB, F.G_ZERO, F.G_ZERO_OWE, F.G_NOTE]), gap_after=0.0)]),
]

C = F.CFPB_NAME + f" ({F.CFPB_AUTHOR}, {F.CFPB_PUB})"
B = F.BR_NAME + f" ({F.BR_PUB})"
notes = [
    f"$65 of interest on a $100 balance: {C}: table 'Remaining principal balance after promo ends $100'; 'Accrued "
    f"interest during the first 12 months $65' (deferred-interest promotion). {F.CFPB_URL}. On screen 1 bead = $1: "
    f"100 gold beads and 65 red beads.",
    f"That's the catch behind 'no interest if paid in full': {C}: 'Deferred interest offers use language like "
    f"\"No interest if paid in full within 12 months.\" The \"if\" means you could end up paying more than you "
    f"expected.' The promo card is a recreation of that example wording (no real store's card).",
    f"The CFPB's example: a $400 TV on a store card: {C}: 'Here's an example based on buying a $400 TV with a card "
    f"that has one of these two promotions'; 'Many retailers offer special promotional financing for big purchases "
    f"through deferred interest offers'. 400 gold beads = $400.",
    f"'no interest if paid in full in 12 months,' at 25%: {C}: table 'Promotional offer ... No interest if paid in "
    f"full in 12 months'; 'Interest rate during the promotional period ... 25%'.",
    f"You pay $25 a month: $300 total: {C}: 'What you pay off during the promotional period (assume payment of $25 "
    f"per month) $300'. 12 x $25 = $300 (asserted); 25 beads leave per month.",
    f"At the deadline, $100 is left: {C}: 'Remaining principal balance after promo ends $100'; '$400 - $300 = $100' "
    f"(asserted).",
    f"so the card adds all the interest it tracked since day one: {C}: 'interest going back to the date of the "
    f"purchase will be added on top of the remaining balance'; 'the credit card company will charge you the $65 "
    f"interest that had been accruing during the promotional period'; each month the interest is recorded 'But, this "
    f"interest is not charged yet.' The red beads gather under the lid month by month (illustrative pacing from a "
    f"re-check: 25%/12 on the balance before each payment, 8.33 + 7.81 + ... = 65.63, floored per month).",
    f"$65. Now you owe $165: {C}: 'you will owe $165 after the promotional period ends - $100 on the TV itself and "
    f"another $65 in interest charges.' $100 + $65 = $165 (asserted).",
    f"Bankrate found retail cards averaged 30.14% (survey of Jul 2025, shown on screen): {B}: 'Retail credit cards charge an average 30.14% APR "
    f"this year, according to Bankrate's annual Retail Cards Study'; 'Among store-only cards ... the average APR is "
    f"31.64%'; 'Bankrate surveyed 110 retail credit cards on July 21, 2025'. {F.BR_URL}. No newer retail study "
    f"found (the study page, modified 26 Oct 2026, is still the 2025 study). The bars compare it with the CFPB "
    f"example's 25% (1).",
    f"The tell is the word 'if': {C}: 'How do you tell the difference between a zero interest and deferred, or "
    f"\"no\" interest credit card offer? Look for the \"if.\"'",
    f"Divide the price by one month less than the promo, and pay that monthly: the film's rule of thumb (the CFPB "
    f"says to 'figure out how much you will need to pay each month to pay off the promotional balance before the "
    f"promotional period ends'). $400 / 11 = $36.36.., rounded up to $36.37; 11 x $36.37 = $400.07 (asserted).",
    f"or pick a true 0% offer: {C}: 'Zero interest offers use language like \"0% intro APR on purchases for 12 "
    f"months.\"'; with the zero-interest promotion 'you will owe $100 after the promotional period ends' (vs $165). "
    f"Loops into line 1.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
