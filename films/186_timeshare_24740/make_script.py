"""Writes script.json for 186 from facts.py (every on-screen string comes from there).

    python3 films/186_timeshare_24740/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Are Timeshares Worth It? $24,740, Then $1,550 Every Year"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="$24,740: the average timeshare sale in the US.",
             spoken="Twenty-four thousand, seven hundred forty dollars: the average timeshare sale in the US.",
             hero="frame 0, THE BEACH AT GOLDEN HOUR (from straight above): ARE TIMESHARES WORTH IT? drawn deep in the "
                  "sand; below it a turquoise beach towel with $24,740 printed across it (the price towel, to scale); "
                  "AVERAGE PRICE PER SALE / US, 2025, SOLD BY DEVELOPERS, ARDA",
             typed=J([F.A_Q1, F.A_Q2, F.A_KICK, F.A_BIG, F.A_NOTE]), gap_after=0.3),
        dict(id=2, text="Then about $1,550 in fees, every single year.",
             spoken="Then about fifteen hundred fifty dollars in fees, every single year.",
             hero="under the price towel a coral towel begins: ONE stripe, to scale (one year's fee); THEN $1,550 "
                  "EVERY YEAR drawn in the sand lands on 'fifteen'; AVERAGE MAINTENANCE FEE, PER WEEK OWNED, 2025",
             typed=J([F.A_THEN, F.A_FEE, F.A_EVERY, F.A_FEE_NOTE]), gap_after=0.3)]),
    ("T02_source", [
        dict(id=3, text="Both come from the industry's own trade body.",
             spoken="Both come from the industry's own trade body.",
             hero="down the beach: ARDA drawn big in the sand, THE TIMESHARE DEVELOPERS' TRADE BODY / AMERICAN RESORT "
                  "DEVELOPMENT ASSOCIATION on a white resort keycard; STATE OF THE VACATION TIMESHARE INDUSTRY, 2026 EDITION / PUBLISHED JUNE 23, 2026, FIGURES "
                  "FOR 2025",
             typed=J([F.B_HEAD, F.B_SUB, F.B_SUB2, F.B_SRC, F.B_SRC2]), gap_after=0.25),
        dict(id=4, text="In 2021, that fee was $1,120.",
             spoken="In twenty twenty-one, that fee was eleven hundred twenty.",
             hero="five coral towels laid as bars from $0 (one scale): 2021 $1,120 lands on 'eleven', then 2022 "
                  "$1,170, 2023 $1,260, 2024 $1,480, 2025 $1,550 (the report's own yearly averages)",
             typed=J([F.B_KEY] + [s for r in F.B_ROWS for s in r] + [F.B_NOTE]), gap_after=0.35)]),
    ("T03_ten", [
        dict(id=5, text="Ten years at the 2025 fee: $15,500 more.",
             spoken="Ten years at the twenty twenty-five fee: fifteen thousand, five hundred more.",
             hero="back up to the price towel: the coral fee towel unrolls beside it, one stripe a year, ten stripes "
                  "(TO SCALE, 1 STRIPE = 1 YEAR = $1,550); +$15,500 lands on 'fifteen'; 10 x $1,550 = $15,500; 10 "
                  "YEARS AT 2025'S LEVEL",
             typed=J([F.C_HEAD, F.C_BIG, F.C_SUM, F.C_KEY]), gap_after=0.25),
        dict(id=6, text="Before any increase.",
             spoken="Before any increase.",
             hero="BEFORE ANY INCREASES underlined in the sand; the FTC's words in small type: fees 'typically increase "
                  "at rates that equal or exceed inflation'",
             typed=J([F.C_NOTE, F.C_FTC1 + " " + F.C_FTC2]), gap_after=0.4)]),
    ("T04_twist", [
        dict(id=7, text="You're not just buying a week of vacation.",
             spoken="You're not just buying a week of vacation.",
             hero="right, across the sand: a year raked into 52 squares, one lit turquoise (YOUR WEEK, 1 WEEK OF 52); "
                  "a holiday snapshot (photo) on the sand; ONE WEEK A YEAR",
             typed=J([F.D_HEAD, F.D_GRID, F.D_YOURS, F.D_PHOTO]), gap_after=0.25),
        dict(id=8, text="You're buying a bill that comes every year, even if you don't go.",
             spoken="You're buying a bill that comes every year, even if you don't go.",
             hero="white envelopes (MAINTENANCE FEE, ANNUAL BILL; no amounts) drop onto the sand one after another: + A "
                  "BILL EVERY YEAR; on 'don't go' the lit week is crossed out and the bills keep coming: EVEN IF YOU "
                  "DON'T GO (the FTC's words in small type)",
             typed=J([F.D_BILL, F.D_EVEN, F.D_ENV, F.D_ENV2, F.D_FTC]), gap_after=0.4)]),
    ("T05_exit", [
        dict(id=9, text="Getting out? The FTC says selling might be hard, or even impossible.",
             spoken="Getting out? The FTC says selling might be hard, or even impossible.",
             hero="down the beach: GETTING OUT? in the sand beside a small FOR SALE stake sign; a white card with the "
                  "FTC's own words: 'the timeshare market is overcrowded, and it might be hard, if not impossible, to "
                  "sell a timeshare.'; US FTC, CONSUMER ADVICE, DEC 2023",
             typed=J([F.E_HEAD, F.E_SALE] + F.E_Q1 + [F.E_SRC]), gap_after=0.25),
        dict(id=10, text="Don't assume you'll get back what you paid.",
             spoken="Don't assume you'll get back what you paid.",
             hero="a second card: 'Don't assume you'll get back what you paid for your timeshare.'",
             typed=J(F.E_Q2), gap_after=0.25),
        dict(id=11, text="Start with your timeshare company, and beware exit scams.",
             spoken="Start with your timeshare company, and beware exit scams.",
             hero="a third card: 'Start by contacting your timeshare company directly.'; BEWARE OF EXIT SCAMS drawn in "
                  "the sand",
             typed=J(F.E_Q3 + [F.E_SCAM]), gap_after=0.35)]),
    ("T06_lesson", [
        dict(id=12, text="Before you sign, count every year of fees, and know the way out.",
             spoken="Before you sign, count every year of fees, and know the way out.",
             hero="near the waterline: a generic purchase agreement on a clipboard (ILLUSTRATION) with a pen; CHECK "
                  "FIRST; two ticks in the sand: ALL THE FEES, ALL THE YEARS / HOW YOU'D GET OUT; NOT FINANCIAL ADVICE",
             typed=J([F.F_HEAD, F.F_C1, F.F_C2, F.F_DOC, F.F_ILLU, F.F_NOTE]), gap_after=0.25),
        dict(id=13, text="Not just the price tag of...",
             spoken="Not just the price tag of...",
             hero="the camera lifts off the beach and glides back up to the price towel: the frame-0 hook ($24,740): "
                  "the loop into line 1",
             typed="", gap_after=0.0)]),
]

ARDA = f"{F.ARDA_NAME} ({F.ARDA_PUB}): {F.ARDA_URL}"
ARDAF = f"{F.ARDA_FULL_NAME} ({F.ARDA_PUB}): {F.ARDA_FULL_URL}"
FTC = f"{F.FTC_NAME} ({F.FTC_PUB}; read 2 Jan 2027): {F.FTC_URL}"
notes = [
    f"$24,740, the average timeshare sale in the US, 2025: {ARDA} ('In 2025, sales volume was $10.7 billion, with an "
    f"average transaction price of $24,740'; 'Sales price per transaction $24,740'; footnote: 'All sales discussed in "
    f"the report are first generation or developer sales'). Check: $10.7 billion / 432,780 transactions = "
    f"${F.SALES_VOLUME / F.TRANSACTIONS:,.0f} (asserted within 0.1%). On screen: AVERAGE PRICE PER SALE, US, 2025, SOLD BY DEVELOPERS, ARDA.",
    f"About $1,550 in fees every year: {ARDA} ('the average billed maintenance fee was $1,550 per weekly interval "
    f"equivalent'); {ARDAF} p. 16 ('The average annual maintenance fee billed was $1,550 per interval'; footnote: "
    f"'including contributions to reserves but excluding taxes and special assessments'). On screen: AVERAGE "
    f"MAINTENANCE FEE, PER WEEK OWNED, 2025. 'About' = it is an average.",
    f"Both come from the industry's own trade body: ARDA (American Resort Development Association) commissioned the study "
    f"(survey by Ernst & Young, 610 of 1,434 resorts responded); ARDA's listing dates the 2026 edition June 23, 2026 "
    f"and says it covers calendar year 2025. {ARDA}",
    f"In 2021 that fee was $1,120: {ARDA}, KEY TIMESHARE INDUSTRY TRENDS 2021 TO 2025, Average Maintenance Fee: 2021 "
    f"$1,120, 2022 $1,170, 2023 $1,260, 2024 $1,480, 2025 $1,550 (years read off the chart; the same in {ARDAF}, "
    f"Figures ES.1 and 3.1). The report notes overall averages can move with the respondent pool; all five values "
    f"are shown with their years, from $0, nothing projected.",
    f"Ten years at the 2025 fee, $15,500 more: 10 x $1,550 = ${F.TEN_YEARS:,} (asserted), at 2025's level with no "
    f"increase, labelled so on screen. The towels are to one scale: ten stripes = {F.TEN_SHARE:.1%} of the price "
    f"towel.",
    f"Before any increase: the $15,500 assumes none. {FTC}: 'Those fees typically increase at rates that equal or "
    f"exceed inflation, so ask whether your plan has a fee cap' (quoted on screen). No future rate is assumed or "
    f"shown.",
    f"A week of vacation: ARDA's weekly interval is 'seven nights worth of vacation time' ({ARDAF}); 1 week of 52 in a "
    f"year (calendar). The holiday snapshot is a CC BY 2.0 photo (credits.md), illustration only.",
    f"A bill that comes every year, even if you don't go: {FTC}: 'Most timeshares have an annual maintenance fee.' "
    f"'You'll have to pay fees and taxes, even if you don't use your timeshare.' The envelopes carry no amounts.",
    f"Getting out, selling might be hard, or even impossible (the FTC's 'hard, if not impossible', quoted on screen): {FTC}: 'The truth is, the timeshare market is overcrowded, "
    f"and it might be hard, if not impossible, to sell a timeshare.' (quoted from 'the timeshare market' on).",
    f"Don't assume you'll get back what you paid: {FTC}: 'Don't assume you'll get back what you paid for your "
    f"timeshare.' (quoted in full).",
    f"Start with your timeshare company, beware exit scams: {FTC}: 'Want to explore your exit options? Start by "
    f"contacting your timeshare company directly.' (quoted); section 'How To Avoid Timeshare Exit Scams'.",
    f"Before you sign, count every year of fees and know the way out: the lesson (framing), in line with {FTC} ('Find "
    f"out the true cost.'). The purchase agreement on screen is a generic illustration (labelled), no real document "
    f"or company. Not financial advice.",
    "Not just the price tag of...: loops into line 1 ('Twenty-four thousand, seven hundred forty dollars'). No new "
    "figure.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
