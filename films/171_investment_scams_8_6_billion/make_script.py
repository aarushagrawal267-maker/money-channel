"""Writes script.json for 171 from facts.py (every on-screen string comes from there).

    python3 films/171_investment_scams_8_6_billion/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Investment Scams: Americans Lost $8.6 Billion in 2025"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="$8.6 billion.",
             spoken="Eight point six billion dollars.",
             hero="frame 0, THE WHARF AT NIGHT: wet grey dock planks under one sodium lamp, black water in the gaps; "
                  "HOW DOES THE / TRAP WORK? in bone and rope yellow; $8.6 BILLION in buoy red (flares on 'Eight'); a green "
                  "wire trap on the planks with gold coins piled inside, its funnel open",
             typed=J(F.Q_TXT + [F.HOOK_BIG, F.HOOK_UNIT, F.HOOK_KICK, F.HOOK_DATE]), gap_after=0.12),
        dict(id=2, text="That's what Americans reported losing to investment scams in 2025.",
             spoken="That's what Americans reported losing to investment scams in twenty twenty-five.",
             hero="down to the trap: coins slide down its funnel on 'losing' and land in the parlour; the trap tag "
                  "reads 2025",
             typed="", gap_after=0.12),
        dict(id=3, text="No crime type in the FBI's report cost more.",
             spoken="No crime type in the FBI's report cost more.",
             hero="the yellow rope leads down to the real report page in a clear dry bag (FBI IC3 2025 annual "
                  "report, p. 8, losses by crime type); a highlighter sweeps the first row, Investment "
                  "$8,648,617,756, on 'cost more'; tag #1 CRIME TYPE BY LOSSES",
             typed=J([F.B1_HEAD, F.B1_TAG] + F.B1_SRC), gap_after=0.4)]),
    ("T02_report", [
        dict(id=4, text="It logged over a million complaints and $20.9 billion in losses.",
             spoken="It logged over a million complaints and twenty point nine billion dollars in losses.",
             hero="TRUE SCALE: a panel of trap wire mesh, 1 square = $1 million, 20,877 squares (116 x 180) "
                  "light up row by row; $20.9 BILLION on 'twenty'; 1,008,597 COMPLAINTS on 'million'",
             typed=J([F.B2_HEAD, F.B2_KEY, F.B2_TOTAL, F.B2_TOTAL_UNIT, F.B2_TOTAL_SUB, F.B2_TOTAL_SQ, F.B2_SRC]),
             gap_after=0.12),
        dict(id=5, text="Investment fraud alone was 41% of it.",
             spoken="Investment fraud alone was forty-one percent of it.",
             hero="8,649 of the squares are painted buoy red from the top on 'Investment'; 41% lands on 'forty-one'",
             typed=J([F.B2_PCT, F.B2_PCT_TXT, F.B2_PCT_SQ]), gap_after=0.12),
        dict(id=6, text="Most of that, $7.2 billion, involved crypto.",
             spoken="Most of that, seven point two billion, involved crypto.",
             hero="7,228 of the red squares take a gold hatch; $7.2B INVOLVED CRYPTO on 'seven'",
             typed=J([F.B2_CRYPTO, F.B2_CRYPTO_TXT, F.B2_CRYPTO_SQ]), gap_after=0.4)]),
    ("T03_pattern", [
        dict(id=7, text="It usually starts with a friendly stranger online.",
             spoken="It usually starts with a friendly stranger online.",
             hero="whip right along the rope to a phone in a clear dry bag on a fish crate: chat bubbles arrive "
                  "(grey rows, a smiling avatar); A FRIENDLY STRANGER, TEXT, SOCIAL MEDIA, DATING APP",
             typed=J(F.C_STRANGER + [F.C_STRANGER_SUB, F.C_SRC, F.C_ILLU]), gap_after=0.12),
        dict(id=8, text="Then an app shows big profits.",
             spoken="Then an app shows big profits.",
             hero="the screen turns into a drawn trading app (no brand): a green line climbs, Profit bars rise; "
                  "BIG 'PROFITS'; coins drop down the trap's funnel beside the phone",
             typed=J([F.C_PROFITS, F.C_APP_TITLE, F.C_APP_PROFIT, F.C_APP_WITHDRAW]), gap_after=0.12),
        dict(id=9, text="To withdraw, you're charged a fee. Then taxes.",
             spoken="To withdraw, you're charged a fee. Then taxes.",
             hero="Withdraw is tapped; a pop-up 'Pay withdrawal fee first', then 'Pay taxes first'; FEE and TAX tags "
                  "clip onto the trap's door one after the other",
             typed=J(F.C_FEE_TXT + [F.C_FEE_POP, F.C_TAX_POP, F.C_FEE, F.C_TAX]), gap_after=0.12),
        dict(id=10, text="Then the money is gone.",
             spoken="Then the money is gone.",
             hero="the screen goes black, the coins in the trap fade away; THE MONEY IS GONE. in buoy red",
             typed=J(F.C_GONE), gap_after=0.4)]),
    ("T04_flags", [
        dict(id=11, text="Red flags: guaranteed high returns, pressure to act fast,",
             spoken="Red flags: guaranteed high returns, pressure to act fast,",
             hero="down the rope to three marker buoys with red flags on their poles, laid on the planks; each "
                  "flag snaps up on its words: GUARANTEED HIGH RETURNS, PRESSURE TO ACT FAST",
             typed=J([F.D_HEAD] + F.D_FLAGS[0] + F.D_FLAGS[1] + [F.D_SRC]), gap_after=0.12),
        dict(id=12, text="and payment in crypto or gift cards.",
             spoken="and payment in crypto or gift cards.",
             hero="the third flag: PAY IN CRYPTO OR BY GIFT CARD",
             typed=J(F.D_FLAGS[2]), gap_after=0.15),
        dict(id=13, text="If you can't withdraw it, it was never yours.",
             spoken="If you can't withdraw it, it was never yours.",
             hero="the lesson painted on the planks in white deck paint: CAN'T / CASH OUT? / IT'S NOT / YOUR MONEY. "
                  "(the spoken line is in the captions)",
             typed=J([F.E_HEAD] + F.E_TXT), gap_after=0.15),
        dict(id=14, text="In one year, that trap took...",
             spoken="In one year, that trap took",
             hero="pull back over the whole wharf and glide back into the frame-0 hook (the loop into line 1: "
                  "'$8.6 billion')",
             typed="", gap_after=0.0)]),
]

N, U = F.IC3_NAME + f" ({F.IC3_PUB})", F.IC3_URL
notes = [
    f"$8.6 billion: {N}, p.8 (2025 Crime Types by Complaint Loss): Investment ${F.INV_LOSS:,} = $8.6B (asserted). {U}",
    f"That's what Americans reported losing to investment scams in 2025: {N}: losses in complaints filed with IC3 in "
    f"2025, Investment ${F.INV_LOSS:,}. The FBI frames them as losses to Americans (p.11; FBI press release "
    f"'Cryptocurrency and AI Scams Bilk Americans of Billions', Apr 2026); p.24: complaints from outside the U.S. "
    f"made up almost $1.6 billion of all 2025 losses (not split by crime type), so the screen says 'reported to the "
    f"FBI'. {U}",
    f"No crime type in the FBI's report cost more: {N}, p.8: Investment is the first row of the losses table (next: "
    f"Business Email Compromise ${F.BEC_LOSS:,}, Tech/Customer Support ${F.TECH_LOSS:,}); p.3: 'Investment-related "
    f"fraud was once again the largest component of these losses'. The page is shown as a real document (U.S. "
    f"government work, public domain). {U}",
    f"It logged over a million complaints and $20.9 billion in losses: {N}, p.4/p.6: {F.COMPLAINTS:,} complaints; "
    f"$20.877 billion in losses in 2025 = $20.9B. Mesh: 1 square = $1 million, {F.SQ_TOTAL:,} squares. {U}",
    f"Investment fraud alone was 41% of it: ${F.INV_LOSS:,} / $20,877,000,000 = 41.4% -> 41% (asserted); "
    f"{F.SQ_INV:,} of {F.SQ_TOTAL:,} squares. Source {N}, pp.4, 8. {U}",
    f"Most of that, $7.2 billion, involved crypto: {N}, p.11: 'Cryptocurrency investment fraud was the highest source "
    f"of financial losses to Americans in 2025 with $7.2 billion reported in losses'; p.53: 61,559 complaints, $7.228 "
    f"billion ({F.SQ_CRYPTO:,} squares); 7.228/8.649 = 84% (asserted > 4/5). {U}",
    f"It usually starts with a friendly stranger online: {N}, p.11: scammers 'typically initiate contact through text "
    f"messages, social media sites, advertisements, or dating applications'. {U}",
    f"Then an app shows big profits: {N}, p.11: victims 'are enticed to send cryptocurrency to fake investment scam "
    f"platforms or apps and are shown fake profits'. The phone and app are drawn (no real app, no brand), labelled "
    f"illustration. {U}",
    f"To withdraw, you're charged a fee. Then taxes.: {N}, p.11-12: 'when the victims try to withdraw their money, "
    f"they will be charged taxes and fees'. {F.FTC_NAME} ({F.FTC_PUB}): 'you won't be able to withdraw your money at "
    f"all, or only if you pay high fees.' {U} {F.FTC_URL}",
    f"Then the money is gone.: {N}, p.12: '... before the scammers disappear with all the victim funds.' {U}",
    f"Red flags: guaranteed high returns, pressure to act fast,: {F.SEC_NAME} ({F.SEC_PUB}): 'Promises of great "
    f"wealth and guaranteed returns', 'Pressure to invest right now'. {F.FTC_NAME} ({F.FTC_PUB}): 'Only scammers will "
    f"guarantee profits or big returns.' {F.SEC_URL} {F.FTC_URL}",
    f"and payment in crypto or gift cards.: {F.FTC_NAME} ({F.FTC_PUB}): 'Only scammers demand payment in "
    f"cryptocurrency.' {F.SEC_NAME} ({F.SEC_PUB}): 'Asked to pay for investments by credit card, gift card, or wiring "
    f"money abroad or to a personal account'. {F.FTC_URL} {F.SEC_URL}",
    "If you can't withdraw it, it was never yours.: lesson (general advice, no figure), drawn from the pattern above.",
    "In one year, that trap took...: loops into line 1 ($8.6 billion, 2025).",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
