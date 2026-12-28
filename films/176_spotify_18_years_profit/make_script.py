"""Writes script.json for 176 from facts.py (every on-screen string comes from there).

    python3 films/176_spotify_18_years_profit/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "How Spotify Makes Money: First Yearly Profit After 18 Years"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="18 years: that's how long Spotify, founded in 2006, waited for its first full-year profit.",
             spoken="Eighteen years: that's how long Spotify, founded in two thousand six, waited for its first "
                    "full-year profit.",
             hero="frame 0, THE CONTROL ROOM AFTER THE SESSION: a recording console at night from above; a red "
                  "7-segment readout 18 YEARS, masking tape WHY SO LONG / FOR A PROFIT? in black marker, and below it "
                  "18 channel strips at true scale (2006 ... 2023, a red LED on each: NO FULL-YEAR PROFIT) and a 19th, "
                  "2024 ????; on 'profit' the 2024 meter climbs green: FIRST PROFITABLE YEAR",
             typed=J([F.A_HEAD, F.A_NUM, F.A_UNIT, F.A_Q1, F.A_Q2, F.A_LEGEND, F.A_LAST, F.A_FIRST, F.A_SRC]),
             gap_after=0.45),
        dict(id=2, text="Why? It pays most of what it earns to the music industry:",
             spoken="Why? It pays most of what it earns to the music industry:",
             hero="down the desk: a big SEND knob, SEND TO MUSIC RIGHTS HOLDERS, turns to 2/3 on 'most' (Spotify for "
                  "Artists: roughly two-thirds of its revenue)",
             typed=J([F.B_HEAD, F.B_SHARE, F.B_SHARE_SRC]), gap_after=0.2),
        dict(id=3, text="over $11 billion in 2025, by its own count.",
             spoken="over eleven billion dollars in twenty twenty-five, by its own count.",
             hero="a red readout under the knob lands $11B+ on 'eleven': PAID TO THE MUSIC INDUSTRY, FY2025",
             typed=J([F.B_PAID, F.B_PAID_TXT, F.B_PAID_SRC]), gap_after=0.4)]),
    ("T02_bills", [
        dict(id=4, text="So more listeners meant bigger bills, not profit.",
             spoken="So more listeners meant bigger bills, not profit.",
             hero="two faders with a lit LINK button: LISTENERS (345M -> 602M monthly users, 2020 -> 2023) slides up "
                  "and ROYALTY BILLS follows; the PROFIT meter stays red: -EUR532M, NET LOSS FY2023",
             typed=J([F.C_LINK, F.C_USERS, F.C_USERS_A, F.C_USERS_B, F.C_USERS_SUB, F.C_BILLS, F.C_PROFIT, F.C_LOSS,
                      F.C_LOSS_SUB, F.C_NOTE]), gap_after=0.55)]),
    ("T03_fix", [
        dict(id=5, text="Then it raised prices and cut about a fifth of its staff.",
             spoken="Then it raised prices and cut about a fifth of its staff.",
             hero="whip right to two more faders: PRICE goes up on 'prices' ($9.99 -> $11.99, US Premium, Jul 2023 + "
                  "Jul 2024); STAFF comes down on 'fifth' (9,248 -> 7,261, -21%)",
             typed=J([F.D_PRICE, F.D_PRICE_A, F.D_PRICE_B, F.D_PRICE_UP, F.D_PRICE_SUB, F.D_STAFF, F.D_STAFF_A, F.D_STAFF_B,
                      F.D_STAFF_CUT, F.D_STAFF_SUB, F.D_SRC]), gap_after=0.45),
        dict(id=6, text="In 2024, it finally came: \u20ac1.14 billion,",
             spoken="In twenty twenty-four, it finally came: one point one four billion euros,",
             hero="down to the LED panel FY2024 (1 cell = EUR100M): the last 11.4 cells turn green on 'one point one "
                  "four': NET PROFIT EUR1.14B (after FY2023: -EUR532M)",
             typed=J([F.E_YEAR, F.E_KEY, F.E_NET, F.E_NET_TXT]), gap_after=0.15),
        dict(id=7, text="on \u20ac15.7 billion of revenue.",
             spoken="on fifteen point seven billion euros of revenue.",
             hero="the camera pulls back over the whole panel: 156.7 cells = REVENUE EUR15.7B lands on 'fifteen'",
             typed=J([F.E_REV, F.E_REV_TXT, F.E_SRC]), gap_after=0.3),
        dict(id=8, text="About 7 cents of every euro.",
             spoken="About seven cents of every euro.",
             hero="a 10 x 10 dot meter beside it (100 dots = EUR1): 7 dots green; \u2248 7\u00a2 OF EVERY EUR1",
             typed=J([F.E_DOTS_KEY, F.E_CENTS, F.E_CENTS_TXT]), gap_after=0.45),
        dict(id=9, text="In 2025, profit nearly doubled,",
             spoken="In twenty twenty-five, profit nearly doubled,",
             hero="whip right to the second panel FY2025: 22.1 green cells, NET PROFIT EUR2.2B, NEARLY 2x on 'doubled'",
             typed=J([F.F_YEAR, F.F_NET, F.F_NET_TXT, F.F_X]), gap_after=0.15),
        dict(id=10, text="while revenue grew about 10%.",
             spoken="while revenue grew about ten percent.",
             hero="pull back over both panels: REVENUE EUR17.2B, +10% on 'ten' (a row and a half more cells); NOW "
                  "\u2248 13\u00a2 OF EVERY EUR1",
             typed=J([F.F_REV, F.F_REV_TXT, F.F_REV_UP, F.F_CENTS, F.F_KEY, F.F_SRC]), gap_after=0.55)]),
    ("T04_lesson", [
        dict(id=11, text="When your biggest cost grows with every sale,",
             spoken="When your biggest cost grows with every sale,",
             hero="back up to the desk, the master section: tape COST TIED TO / EVERY SALE?; the GROWTH "
                  "fader drags the COST fader with it (linked)",
             typed=J([F.G_T1, F.G_T2, F.G_LEVERS[0]]), gap_after=0.2),
        dict(id=12, text="profit comes from price and cost, not just growth.",
             spoken="profit comes from price and cost, not just growth.",
             hero="PRICE and COST faders light up on 'price' and 'cost', the master meter goes green; NOT JUST is "
                  "written over GROWTH; A WAY OF THINKING, NOT FINANCIAL ADVICE",
             typed=J(list(F.G_LEVERS[1:]) + [F.G_NOT, F.G_NOTE]), gap_after=0.35),
        dict(id=13, text="For Spotify, that lesson took...",
             spoken="For Spotify, that lesson took",
             hero="the camera glides up the console back to the 18 YEARS readout (frame 0): the loop into line 1, "
                  "'Eighteen years'",
             typed="", gap_after=0.0)]),
]

P = lambda n, p, u: f"{n} ({p}): {u}"  # noqa: E731
S24 = P(F.SP24_NAME, F.SP24_PUB, F.SP24_URL)
N24 = P(F.NR24_NAME, F.NR24_PUB, F.NR24_URL)
IT = P(F.IT_NAME, F.IT_PUB, F.IT_URL)
S23 = P(F.SP23_NAME, F.SP23_PUB, F.SP23_URL)
S25 = P(F.SP25_NAME, F.SP25_PUB, F.SP25_URL)
LC = P(F.LC_NAME, F.LC_PUB, F.LC_URL)
F20 = P(F.F20_NAME, F.F20_PUB, F.F20_URL)
SFA = P(F.SFA_NAME, F.SFA_PUB, F.SFA_URL)
TC = P(F.TC_NAME, F.TC_PUB, F.TC_URL)
VA = P(F.VA_NAME, F.VA_PUB, F.VA_URL)
MBW = P(F.MBW_NAME, F.MBW_PUB, F.MBW_URL)
notes = [
    f"18 years ... founded in 2006 ... first full-year profit: {F20}: 'Since our founding in 2006'. {S24}: net income "
    f"attributable to owners FY2024 EUR 1,138 million (FY2023: EUR (532) million). {N24}: 'our first full year of "
    f"profitability'. {IT}: 'record its first-ever annual profit'. 2024 - 2006 = 18 (asserted); the 18 strips are "
    f"2006-2023, the years before the first full-year profit.",
    f"It pays most of what it earns to the music industry: {SFA}: 'Spotify pays out roughly two-thirds of its revenue "
    f"to recording and publishing rightsholders'. Shown as \u2248 2/3 OF REVENUE.",
    f"over $11 billion in 2025, by its own count: {S25}: 'Paid out over $11 billion to the music industry in 2025'. "
    f"{LC}: 'paying the music industry more than $11 billion in 2025'. (Dollars, as Spotify reports it; the other "
    f"figures are in euros, labelled.)",
    f"So more listeners meant bigger bills, not profit: {S24}: Total MAUs 345M (2020) -> 602M (2023); net loss FY2023 "
    f"EUR 532M. Royalties are paid as a share of revenue ({SFA}), so they grow with it. The LINK between the faders is "
    f"an illustration (said on screen).",
    f"Then it raised prices and cut about a fifth of its staff: {TC}: US Premium Individual $9.99 -> $10.99 (July 2023) "
    f"-> $11.99 (July 2024). {IT}: 'two rounds of price increases in a little more than a year'. {F20}: Premium ARPU "
    f"+7% in 2024 'primarily driven by price increases'. Staff: {S23}: 9,248 FTEs at the end of 2023; {S24}: 7,261 "
    f"full-time employees at the end of 2024: -21.5% (asserted; 'about a fifth'). {VA}: 'cut headcount by 20.4%' "
    f"(on a base of 9,123). {F20}: reduction in force of about 17% announced Dec 4, 2023.",
    f"In 2024, it finally came: EUR 1.14 billion: {S24}: net income FY2024 EUR 1,138 million; {IT}: 'net income of "
    f"EUR 1.14 billion for all of 2024'. The lead's 'EUR 505 million loss a year earlier' is FY2023's loss before tax; "
    f"the net loss was EUR 532 million (shown). On screen 1 cell = EUR 100 million: 11.38 green cells.",
    f"on EUR 15.7 billion of revenue: {S24}: revenue FY2024 EUR 15,673 million = 156.73 cells.",
    f"About 7 cents of every euro: 1,138 / 15,673 = 7.26 cents per euro (asserted). 100 dots = EUR 1, 7 green.",
    f"In 2025, profit nearly doubled: {S25}: net income FY2025 EUR 2,212 million vs EUR 1,138 million = 1.94x "
    f"(asserted); operating income EUR 2,198 million (also EUR 2.2 billion; {MBW}). 22.12 green cells.",
    f"while revenue grew about 10%: {S25}: revenue EUR 17,186 million vs EUR 15,673 million = +9.65% (the deck: 10% "
    f"Y/Y); 171.86 cells. Net income per euro of revenue 12.87 cents (shown \u2248 13\u00a2).",
    f"When your biggest cost grows with every sale: the lesson (opinion). Cost of revenue (mostly royalties) was EUR "
    f"10,949M of EUR 15,673M in 2024 and EUR 11,690M of EUR 17,186M in 2025 ({S24}, {S25}).",
    f"profit comes from price and cost, not just growth: the lesson, a way of thinking; not financial advice (on screen).",
    f"For Spotify, that lesson took...: loops into line 1 ('Eighteen years: ...'). No figure.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
