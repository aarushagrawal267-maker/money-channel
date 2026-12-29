"""Writes script.json for 178 from facts.py (every on-screen string comes from there).

    python3 films/178_card_vs_cash_spending/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Do You Spend More With a Credit Card? About 2x, MIT Found"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="About twice as much, for the same Celtics tickets.",
             spoken="About twice as much, for the same Celtics tickets.",
             hero="frame 0, THE OPEN WALLET: a giant cognac leather wallet opened flat under a warm lamp; on its top "
                  "pocket, heat-stamped in silver foil and cream: SAME TICKETS, SAME SEATS / ONE GROUP BID ABOUT / 2x / CASH OR CARD?, a "
                  "pair of paper tickets tucked in the pocket, a $1 note on the left, a black card on the right; "
                  "the 2x catches the lamp on 'twice'",
             typed=J([F.A_KICK, F.A_BIG_PRE, F.A_BIG, F.A_Q, F.A_SRC]), gap_after=0.3),
        dict(id=2, text="The only difference was how the winner would pay.",
             spoken="The only difference was how the winner would pay.",
             hero="CASH and CARD stamp under the note and the card on 'difference'; a red saddle stitch runs under "
                  "CASH OR CARD? on 'pay'",
             typed=J([F.A_CASH, F.A_CARD]), gap_after=0.45)]),
    ("T02_test", [
        dict(id=3, text="In one MIT experiment, students made sealed bids for sold-out Celtics tickets.",
             spoken="In one M.I.T. experiment, students made sealed bids for sold-out Celtics tickets.",
             hero="down the wallet to a long thermal receipt clipped in a stitched pocket, printing line by line: "
                  "THE MIT AUCTION / BIDDERS: SLOAN STUDENTS (on 'students') / SEALED BIDS (on 'sealed') / "
                  "PRIZE: 2 TICKETS / SOLD-OUT CELTICS GAME (on 'sold-out') / PRELEC & SIMESTER, MARKETING LETTERS, 2001",
             typed=J([F.B_HEAD, F.B_R1, F.B_R2, F.B_R3, F.B_R4, F.B_R5, F.B_R6]), gap_after=0.35),
        dict(id=4, text="Half were told the winner would pay in cash.",
             spoken="Half were told the winner would pay in cash.",
             hero="a kraft envelope with a red SEALED BID wax seal slides in: HALF / WINNER PAYS / IN CASH (red, on 'cash') / "
                  "WITHIN 24 HRS",
             typed=J([F.B_SEAL, F.B_ENV1, F.B_ENV1B, F.B_ENV1S, F.B_ENV1C]), gap_after=0.15),
        dict(id=5, text="The other half, by credit card.",
             spoken="The other half, by credit card.",
             hero="beside it the second envelope: HALF / WINNER PAYS / BY CARD (red, on 'credit')",
             typed=J([F.B_ENV2, F.B_ENV2B, F.B_ENV2S]), gap_after=0.45)]),
    ("T03_result", [
        dict(id=6, text=f"Cash bids averaged about {F.C_CASH_BID}.",
             spoken="Cash bids averaged about twenty-nine dollars.",
             hero="whip down to the bill compartment: TRUE SCALE, 1 note = $1: 29 crisp $1 notes deal into a "
                  "shingled column under CASH; $29 stamps in silver on 'twenty-nine'",
             typed=J([F.C_HEAD, F.C_KEY, F.C_CASH, F.C_CASH_BID]), gap_after=0.25),
        dict(id=7, text=f"Card bids: about {F.C_CARD_BID}.",
             spoken="Card bids? About sixty-one dollars.",
             hero="beside it, the card column: 61 notes deal in, twice as tall; $61 stamps on 'sixty-one'; the camera "
                  "rides up the column",
             typed=J([F.C_CARD, F.C_CARD_BID]), gap_after=0.25),
        dict(id=8, text="More than double, for the exact same seats.",
             spoken="More than double, for the exact same seats.",
             hero="both columns: red stitches outline two 'cash stacks' of 29 notes inside the card column (1x, 2x), "
                  "2.1x / THE CASH BID lands on 'double'; the source line under the columns",
             typed=J([F.C_RATIO, F.C_RATIO_TXT, F.C_SRC]), gap_after=0.45)]),
    ("T04_why", [
        dict(id=9, text="Researchers call it the pain of paying.",
             spoken="Researchers call it the pain of paying.",
             hero="whip right across the wallet's fold to the card side: WHY? in silver foil; a receipt quoting the 1998 "
                  "paper, '...the pleasure of consumption and the pain of paying.', a red stitch under PAIN OF PAYING on "
                  "'pain'; PRELEC & LOEWENSTEIN, 1998",
             typed=J([F.D_HEAD] + F.D_RB + [F.D_SRC]), gap_after=0.3),
        dict(id=10, text="Cash stings as it leaves your hand. Tapping a card stings less.",
             spoken="Cash stings as it leaves your hand. Tapping a card stings less.",
             hero="down to a $1 note and the black card side by side: the note slides out ('leaves') and red sting "
                  "stitches burst round it on 'stings'; the card taps with contactless rings on 'Tapping', one small "
                  "stitch on 'less'; CASH / CARD under them",
             typed=J([F.D_CASH, F.D_CARD]), gap_after=0.4),
        dict(id=11, text="It's one small study, and the gap isn't always that big.",
             spoken="It's one small study, and the gap isn't always that big.",
             hero="up to a receipt: THE FINE PRINT / TICKETS: CARD +110% (on 'study') / 2ND TEST, A DINNER: CARD +36% "
                  "(on 'gap') / OR NO CLEAR GAP (on 'always') / (DINNER FOR 4, UP TO $160); PRELEC, MIT OCW SLIDES, FALL 2002",
             typed=J([F.E_HEAD, F.E_TIX, F.E_DIN, F.E_DIN2, F.E_DIN3, F.E_DIN4, F.E_SRC1, F.E_SRC2]), gap_after=0.45)]),
    ("T05_lesson", [
        dict(id=12, text="So set your limit before you tap,",
             spoken="So set your limit before you tap,",
             hero="up to the card slot: the black card with a cream sticky label, MY LIMIT: $____ written in blue pen on "
                  "'limit'; LIMIT FIRST, (on 'limit') / THEN TAP (on 'tap') in silver foil",
             typed=J([F.F_T1, F.F_T1B, F.F_LIMIT]), gap_after=0.1),
        dict(id=13, text="and check your spending every week.",
             spoken="and check your spending every week.",
             hero="a receipt strip, M T W T F S S, a red stitch ticks the last S on 'week'; WEEKLY SPENDING CHECK on "
                  "'check'; NOT FINANCIAL ADVICE",
             typed=J([F.F_T2, F.F_T2B] + F.F_DAYS + [F.F_NOTE]), gap_after=0.35),
        dict(id=14, text="Remember: in that auction, card bidders offered...",
             spoken="Remember: in that auction, card bidders offered...",
             hero="the camera glides left across the fold to the frame-0 pocket (ONE GROUP BID ABOUT 2x, CASH OR CARD?): "
                  "the loop into line 1",
             typed="", gap_after=0.0)]),
]

PAPER = f"{F.PAPER_NAME} ({F.PAPER_PUB}): {F.PAPER_URL}"
OCW = f"{F.OCW_NAME} ({F.OCW_PUB}): {F.OCW_URL}"
SPEC = f"{F.SPEC_NAME} ({F.SPEC_PUB}): {F.SPEC_URL}"
BLOOM = f"{F.BLOOM_NAME} ({F.BLOOM_PUB}): {F.BLOOM_URL}"
RB = f"{F.RB_NAME} ({F.RB_PUB}): {F.RB_URL}"
notes = [
    f"About twice as much: average bids $61 (card) vs $29 (cash), {OCW}: 'Average bid = $29 for cash, $61 for Credit "
    f"Card (p<.01)'; 61 / 29 = {float(F.RATIO):.3f} (asserted in facts.py). Prelec in {SPEC}: 'On average, we found "
    f"that the credit card buyers bid more than twice as much as the cash buyers bid.' Same Celtics tickets: 'Prize = "
    f"one pair of Celtics tickets' (slides). The study: {PAPER}.",
    "The only difference was how the winner would pay: the slides, '1/2 think payment is in cash (within 24hrs)', "
    "'1/2 think payment is by credit card'.",
    f"In one MIT experiment, students made sealed bids for sold-out Celtics tickets: the slides, 'Second price "
    f"sealed-bid auction', 'Sloan School Masters' Students'; {SPEC}: 'We organized a silent auction for tickets to "
    f"sold-out Celtics basketball games'. Published as {PAPER} (bibliographic data from Crossref; the article is "
    f"closed access, so its own tables were not read).",
    "Half were told the winner would pay in cash: the slides, '1/2 think payment is in cash (within 24hrs)'.",
    "The other half, by credit card: the slides, '1/2 think payment is by credit card'.",
    f"Cash bids averaged about $29: {OCW}. Shown as 29 $1 notes (true scale, 1 note = $1). The lead's secondary "
    f"figure (MSU Extension, 'about $28') could not be opened and is replaced by the first author's own $29.",
    f"Card bids: about $61: {OCW}. Shown as 61 $1 notes. The lead's '$60-65' (MSU Extension, secondary) is replaced "
    f"by the slide's $61.",
    f"More than double, for the exact same seats: 61 / 29 = 2.10, shown as 2.1x (asserted); (61 - 29) / 29 = +110%, "
    f"consistent with {BLOOM}: 'credit card buyers were willing to pay over 100% more for tickets'.",
    f"Researchers call it the pain of paying: {RB}: 'the pleasure of consumption and the pain of paying' (quoted on "
    f"screen on a receipt, with 'PRELEC & LOEWENSTEIN · 1998'); {SPEC}: credit cards 'disconnect the pleasure of "
    f"buying from the pain of paying.'",
    f"Cash stings as it leaves your hand. Tapping a card stings less: the theory as researchers describe it ({SPEC}: "
    f"credit cards 'disconnect the consumption transaction, which is pleasant, from the payment transaction, which is "
    f"painful'); Prelec's own estimate there: 'the psychological cost of spending a dollar on a credit card is only "
    f"fifty cents' (not on screen). On screen: CASH / CARD labels only, no figure.",
    f"It's one small study, and the gap isn't always that big: the second test on the same slides ({OCW}): 'Prize = "
    f"dinner for 4 at Legal's (up to $160)': credit card premium '+ 36%' (p<.05) in one condition and '- 13%' "
    f"('ns', not significant) in the other, shown as '+36% OR NO CLEAR GAP'; vs +110% for the tickets (asserted).",
    "So set your limit before you tap: the lesson (a habit, not advice).",
    "and check your spending every week: the lesson (a habit, not advice). Not financial advice (on screen).",
    "Remember: in that auction, card bidders offered...: loops into line 1 ('About twice as much, for the same Celtics "
    "tickets'). No new figure.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
