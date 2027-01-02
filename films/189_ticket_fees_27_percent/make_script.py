"""Writes script.json for 189 from facts.py (every on-screen string comes from there).

    python3 films/189_ticket_fees_27_percent/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Why Are Ticket Fees So High? A GAO Study Found 27%"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="Ticket fees were 27% of the ticket's price, on average.",
             spoken="Ticket fees were twenty-seven percent of the ticket's price, on average.",
             hero="frame 0, THE FLY-POSTED WALL IN LATE SUN: a fresh gig-style poster WHY ARE / TICKET FEES / SO HIGH? "
                  "in black wood type on cream newsprint, and under it a fluorescent-pink ??% that a pasted snipe turns "
                  "into 27% on 'twenty-seven'; AVERAGE FEE ON TOP",
             typed=J(F.A_Q + [F.A_BIG, F.A_UNDER]), gap_after=0.2),
        dict(id=2, text="That's at original ticket sellers, in a 2018 US government study.",
             spoken="That's at original ticket sellers, in a twenty eighteen US government study.",
             hero="snipes pasted under the number: ORIGINAL SELLERS on 'original', GAO · 2018 STUDY on 'twenty "
                  "eighteen', and a small paper label US GOVERNMENT ACCOUNTABILITY OFFICE · GAO-18-347 · APR 2018 · "
                  "DATA 2017-18 · IN GAO'S SAMPLE",
             typed=J([F.A_WHO] + F.A_SRC + F.A_SNIPE), gap_after=0.3)]),
    ("T02_resale", [
        dict(id=3, text="On resale sites, fees averaged 31%.",
             spoken="On resale sites, fees averaged thirty-one percent.",
             hero="down the wall to the chart, TO SCALE: three cream tickets of one length (TICKET PRICE = 100%), each "
                  "with a pink fee stub pasted on its end: ORIGINAL SELLERS 27% (already there), RESALE SITES 31% on "
                  "'thirty-one'",
             typed=J(F.B_HEAD + [r[0] for r in F.B_ROWS[:2]] + [r[2] for r in F.B_ROWS[:2]] + [F.B_BODY]),
             gap_after=0.25),
        dict(id=4, text="Some resale sites topped 40%.",
             spoken="Some resale sites topped forty percent.",
             hero="the third ticket: WHITE-LABEL RESALE (LOOKALIKE SITES IN SEARCH ADS), its stub runs to 40% and past "
                  "it (an arrow): OVER 40% on 'forty'; the chart holds; label AVERAGES · WHITE-LABEL: SOME SITES",
             typed=J([F.B_ROWS[2][0], F.B_ROWS[2][2], F.B_WL_SUB] + F.B_NOTE), gap_after=0.3),
        dict(id=5, text="Some sites showed fees only after payment details went in.",
             spoken="Some sites showed fees only after payment details went in.",
             hero="across to a column of checkout steps pasted as small posters: PICK SEATS, EMAIL, CARD NUMBER; a pink "
                  "+ FEES snipe slaps on only after CARD NUMBER; note 3 OF 11 RESALE SITES GAO REVIEWED",
             typed=J([F.C_HEAD] + F.C_STEPS + [F.C_FEES] + F.C_NOTE), gap_after=0.35)]),
    ("T03_who", [
        dict(id=6, text="Who gets the fees? Venues usually pick one ticket seller, and the two usually share them.",
             spoken="Who gets the fees? Venues usually pick one ticket seller, and the two usually share them.",
             hero="two posters, VENUE and TICKET SELLER, joined by an EXCLUSIVE CONTRACT snipe; a pink FEES strip tears "
                  "and runs to both: SHARED; note SPLIT VARIES; SOMETIMES THE VENUE GETS MOST · GAO-18-347 · P. 15",
             typed=J([F.D_VENUE, F.D_SELLER, F.D_DEAL, F.D_FEES, F.D_SHARE] + F.D_NOTE), gap_after=0.35)]),
    ("T04_example", [
        dict(id=7, text="Example: at 27%, a $100 ticket costs $127.",
             spoken="Example: at twenty-seven percent, a hundred-dollar ticket costs a hundred and twenty-seven "
                    "dollars.",
             hero="EXAMPLE, TO SCALE: a long cream ticket $100; a pink stub +27% (27% of its length) pasted on its end; "
                  "a bracket over both: $127 on 'twenty-seven dollars'; it holds",
             typed=J([F.E_TAG, F.E_KEY, F.E_TICKET, F.E_FEE, F.E_TOTAL]), gap_after=0.35)]),
    ("T05_rule", [
        dict(id=8, text="Since May 2025, a federal rule makes ticket sellers show the total price up front.",
             spoken="Since May twenty twenty-five, a federal rule makes ticket sellers show the total price up front.",
             hero="up the wall: SINCE MAY 12, 2025 pasted big, an FTC FEE RULE snipe under it; below, an old-style "
                  "listing FROM $100 / + FEES AT CHECKOUT (EXAMPLE) is pasted over on 'total' by the rule's listing: "
                  "TOTAL $127 in the biggest type, the breakdown TICKET $100 + FEES $27 tiny under it",
             typed=J(F.F_HEAD + [F.F_WHO, "FROM", F.E_TICKET, "+ FEES AT CHECKOUT"] + F.F_LIST + [F.F_SMALL]),
             gap_after=0.25),
        dict(id=9, text="The total must stand out the most. The rule does not ban fees.",
             spoken="The total must stand out the most. The rule does not ban fees.",
             hero="the rule's own words on a snipe: \u201cMORE PROMINENTLY THAN ANY OTHER PRICING INFORMATION\u201d; "
                  "then NOT A BAN ON FEES; small: TOTAL MAY LEAVE OUT GOVERNMENT CHARGES & SHIPPING · FTC · 16 CFR 464",
             typed=J(F.F_PROM + [F.F_NOBAN] + F.F_NOTE), gap_after=0.3)]),
    ("T06_lesson", [
        dict(id=10, text="So compare the all-in price at checkout.",
             spoken="So compare the all-in price at checkout.",
             hero="COMPARE pasted in pink where the date was; the $127 total circled in pink marker; a snipe TOTAL VS. "
                  "TOTAL under the listing",
             typed=J([F.G_HEAD, F.G_CMP]), gap_after=0.25),
        dict(id=11, text="The first price you see may not be the price you pay.",
             spoken="The first price you see may not be the price you pay.",
             hero="the camera glides back across to the frame-0 poster (WHY ARE TICKET FEES SO HIGH?, the pink ??% "
                  "again): the loop into line 1",
             typed=J(F.A_Q + [F.A_BIG_Q]), gap_after=0.0)]),
]

G_ = f"{F.GAO_NAME}, {F.GAO_PUB}: {F.GAO_URL} (PDF {F.GAO_PDF})"
R_ = f"{F.FTC_PR_NAME} (press release, {F.FTC_PR_PUB}): {F.FTC_PR_URL}"
T_ = f"{F.FR_NAME} ({F.FR_PUB}): {F.FR_URL}; rule text 16 CFR Part 464 (eCFR, up to date as of Dec 30, 2026): {F.ECFR_URL}"
notes = [
    f"27%: {G_}, Highlights: 'In a nongeneralizable sample of events GAO reviewed, primary and secondary market ticketing "
    f"companies charged total fees averaging 27 percent and 31 percent, respectively, of the ticket's price.' p. 16: 31 "
    f"concert, theater and sporting events on five primary sellers' sites; data collected June 19, 2017 - January 16, "
    f"2018. Not today's fees: on screen GAO · 2018 STUDY and IN GAO'S SAMPLE.",
    f"Original ticket sellers, 2018 US government study: same report (GAO, April 2018). p. 1: tickets 'can be purchased "
    f"... from the original seller (primary market) or a reseller (secondary market).'",
    f"31% on resale sites: {G_}, Highlights (above) and p. 17: 'In total, the combined fees averaged 31 percent of the "
    f"ticket's listed price' (10 secondary exchanges that charged fees). Chart to one scale: every ticket = 100% of its "
    f"price, fee stubs 27%, 31%, 40% of that length (asserted).",
    f"Some resale sites topped 40%: {G_}, Highlights: 'White-label' resale sites 'often charged higher fees than other "
    f"ticket websites - sometimes in excess of 40 percent of the ticket price'; p. 28: 17 white-label sites, total fees "
    f"32% to 46% of the list price, average 38%. On screen: OVER 40%, 'SOME SITES'.",
    f"Fees shown only after payment details: {G_}, Highlights: 'Some ticket websites GAO reviewed did not clearly display "
    f"fees or disclosed them only after users entered payment information.' p. 23: 'Three of those seven websites "
    f"displayed fee information only after the credit card number or other payment information was submitted' (of 11 "
    f"secondary exchanges and aggregators).",
    f"Who gets the fees: {G_}, p. 15: 'Venues usually have an exclusive contract with a single ticketing company' and "
    f"'Ticketing companies and venues usually share fee revenue and in some cases, the venue receives the majority of the "
    f"fee revenue, according to primary ticketing companies.' No company is named.",
    f"EXAMPLE, not a GAO figure: 27% of $100 = $27; $100 + $27 = $127 (asserted in facts.py). Drawn to scale: the stub is "
    f"27% of the ticket's length.",
    f"FTC rule since May 12, 2025: {R_} and {T_}. 16 CFR 464.2(a): no business may 'offer, display, or advertise any "
    f"price of a covered good or service without clearly and conspicuously disclosing the total price' (covered: "
    f"live-event tickets and short-term lodging). FTC: 'tell consumers the whole truth up-front about total prices and "
    f"fees'. Status 2 Jan 2027: in force and unamended (eCFR single version 2025-05-12; FTC enforcement press release "
    f"April 9, 2026); the TICKET Act (H.R. 1402 / S. 281) passed the House on April 29, 2025 but was not enacted "
    f"(congress.gov). The listing on screen reuses the EXAMPLE ($127 = $100 + $27).",
    f"Total must stand out most; not a ban on fees: 16 CFR 464.2(b): 'a business must disclose the total price more "
    f"prominently than any other pricing information'; FTC press release: the rule does not prohibit 'any type or amount "
    f"of fee'. 464.1: total price may exclude 'government charges, shipping charges, and fees or charges for any "
    f"optional ancillary good or service' (shown small).",
    "Compare the all-in price at checkout: the film's lesson, from the facts above (fees vary by seller; the total may "
    "still leave out government charges and shipping; the rule is US only). Not financial advice.",
    "The first price you see may not be the price you pay: true before the rule (GAO 2018) and still possible after it "
    "(excluded government charges, shipping and optional add-ons; sites outside the rule). Loops into line 1 (27%).",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
