"""Writes script.json for 179 from facts.py (every on-screen string comes from there).

    python3 films/179_big_mac_index_9_04/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Big Mac Index: Same Burger, $9.04 vs $2.38. Why?"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text=f"{F.A_CH} in Switzerland.",
             spoken="Nine dollars and four cents in Switzerland.",
             hero="frame 0, THE FLAT-TOP AFTER CLOSE: a long black-steel griddle under amber heat lamps; a real Big Mac "
                  "photo clipped to the chrome order rail; two order tickets, SWITZERLAND $9.04 and INDONESIA $2.38, "
                  "SAME BURGER. WHY? in white grease pencil; $9.04 catches the lamp on 'Nine'",
             typed=J([F.A_KICK, F.A_CH_NAME, F.A_CH, F.A_ID_NAME, F.A_ID, F.A_SAME, F.A_Q, F.A_SRC]), gap_after=0.25),
        dict(id=2, text=f"{F.A_ID} in Indonesia. The same Big Mac.",
             spoken="Two dollars and thirty-eight cents in Indonesia. The same Big Mac.",
             hero="the $2.38 ticket lights on 'Two'; a grease-pencil ring round SAME BURGER on 'same'",
             typed="", gap_after=0.45)]),
    ("T02_index", [
        dict(id=3, text=f"Since {F.YEAR0}, The Economist has priced it worldwide to test exchange rates.",
             spoken="Since nineteen eighty-six, The Economist has priced it worldwide to test exchange rates.",
             hero="down the griddle: THE BIG MAC INDEX / THE ECONOMIST · SINCE 1986 (on 'nineteen'); two order "
                  "tickets slide in: CHF 7.30 -> $9.04 and RP 43,000 -> $2.38 (on 'exchange'); 54 PLACES · JUL 2026",
             typed=J([F.B_HEAD, F.B_SINCE] + F.B_T1 + F.B_T2 + [F.B_EX, F.B_NOTE]), gap_after=0.35),
        dict(id=4, text=f"In July 2026, it cost {F.usd(F.US_PRICE)} in the US.",
             spoken="In July twenty twenty-six, it cost six dollars twenty-two in the US.",
             hero="down to the patty rows, TRUE SCALE, 1 patty = $1: the US row, 6.22 patties sizzle down in a line; "
                  "$6.22 lands on 'six'; THE BENCHMARK",
             typed=J([F.C_HEAD, F.C_KEY, "US", F.usd(F.US_PRICE), F.C_US_SUB, F.C_SRC]), gap_after=0.3)]),
    ("T03_gap", [
        dict(id=5, text=f"Switzerland: {F.CH_PCT}% more.",
             spoken="Switzerland: forty-five percent more.",
             hero="the Swiss row above it, 9.04 patties; $9.04, then +45% VS US in red on 'forty-five'",
             typed=J(["SWITZERLAND", F.A_CH, F.C_CH_PCT]), gap_after=0.25),
        dict(id=6, text=f"Indonesia, the cheapest: {F.ID_PCT}% less.",
             spoken="Indonesia, the cheapest: sixty-two percent less.",
             hero="the bottom row, 2.38 patties; $2.38, CHEAPEST OF 54 on 'cheapest', -62% VS US in green on "
                  "'sixty-two'",
             typed=J(["INDONESIA", F.A_ID, F.C_ID_SUB, F.C_ID_PCT]), gap_after=0.25),
        dict(id=7, text=f"India's entry, a chicken Maharaja Mac: {F.usd(F.IN)}.",
             spoken="India's entry, a chicken Maharaja Mac: two dollars forty-five.",
             hero="the India row, 2.45 golden chicken patties; MAHARAJA MAC: CHICKEN, NOT BEEF on 'Maharaja'; $2.45 on 'two'; "
                  "then all four rows at once",
             typed=J(["INDIA", F.usd(F.IN), F.C_IN_SUB]), gap_after=0.45)]),
    ("T04_why", [
        dict(id=8, text="By the index, a cheap burger means a currency looks undervalued.",
             spoken="By the index, a cheap burger means a currency looks undervalued.",
             hero="right across the griddle: CHEAP BURGER = / CURRENCY LOOKS / UNDERVALUED? stamped in red on "
                  "'undervalued'",
             typed=J([F.E_HEAD, F.E_HEAD2, F.E_STAMP]), gap_after=0.3),
        dict(id=9, text="But wages and rents are lower there too, which keeps the burger cheap.",
             spoken="But wages and rents are lower there too, which keeps the burger cheap.",
             hero="a burger lifts apart into layers, each labelled with what the price pays for: RENT, WAGES, POWER, "
                  "TRANSPORT; WAGES (on 'wages') and RENT (on 'rents') get down arrows, LOWER IN INDONESIA",
             typed=J(F.E_LAYERS + [F.E_LOWER, F.E_SRC]), gap_after=0.4),
        dict(id=10, text=f"Swap {F.A_CH} into rupiah, and it buys almost four Big Macs.",
             spoken="Swap nine dollars and four cents into rupiah, and it buys almost four Big Macs.",
             hero="up to TRUE SCALE: one Swiss burger ($9.04) slides in; on 'rupiah' it turns into Rp; four burgers "
                  "line up, the fourth cut at 80%: 3.8 BIG MACS IN INDONESIA lands on 'four'; RP 43,000 EACH",
             typed=J([F.F_FROM, F.F_FROM_SUB, F.F_N, F.F_N_SUB, F.F_EACH, F.F_SRC]), gap_after=0.45)]),
    ("T05_lesson", [
        dict(id=11, text="So an exchange rate is not the whole story:",
             spoken="So an exchange rate is not the whole story:",
             hero="up to the lesson in grease pencil: the rate itself, $1 = RP 18,065 (on 'exchange'), then LOOK PAST "
                  "THE RATE: (on 'not') / ASK WHAT IT BUYS (on 'story')",
             typed=J([F.G_RATE, F.G_RATE_SUB, F.G_T1, F.G_T2]), gap_after=0.15),
        dict(id=12, text="the same money buys very different amounts.",
             spoken="the same money buys very different amounts.",
             hero="SAME MONEY, / DIFFERENT AMOUNTS; NOT FINANCIAL ADVICE",
             typed=J([F.G_T3, F.G_T4, F.G_NOTE]), gap_after=0.35),
        dict(id=13, text="Even the same burger costs...",
             spoken="Even the same burger costs...",
             hero="the camera glides left across the griddle back to the frame-0 rail (SAME BURGER. WHY?): the loop "
                  "into line 1",
             typed="", gap_after=0.0)]),
]

ECON = f"{F.ECON_NAME} ({F.ECON_PUB}): {F.ECON_URL}"
DH = f"{F.DH_NAME} ({F.DH_PUB}): {F.DH_URL}"
CAL = f"{F.CAL_NAME} ({F.CAL_PUB}): {F.CAL_URL}"
CNBC = f"{F.CNBC_NAME} ({F.CNBC_PUB}): {F.CNBC_URL}"
WEEK = f"{F.WEEK_NAME} ({F.WEEK_PUB}): {F.WEEK_URL}"
notes = [
    f"$9.04 in Switzerland: CHF 7.30 at CHF 0.80735 per dollar = ${float(F.CH):.4f} (asserted), {ECON}, "
    f"output-data/big-mac-raw-index.csv, row 2026-07-01 CHE; the most expensive of the {F.N_ENTRIES} entries. Same "
    f"figure in {DH} and {CAL}. Photo on the rail: {F.PHOTO_CREDIT} (assets/photos/mcdonalds_big_mac.jpg).",
    f"$2.38 in Indonesia: IDR 43,000 at IDR 18,065 per dollar = ${float(F.ID):.4f} (asserted), {ECON}, row IDN; the "
    f"cheapest of the {F.N_ENTRIES}. Same figure in {DH}, {CAL} and {CNBC}. The lead's 'Taiwan $2.38' is wrong: Taiwan "
    f"is ${float(F.TW):.2f} (TWD 78 / 32.1875).",
    f"Since 1986: {CAL} ('celebrating its 40th anniversary', published since 1986); {CNBC} ('pertama kali "
    f"diperkenalkan pada 1986'); {WEEK} ('started as a joke in 1986'). To test exchange rates: local price at the "
    f"market exchange rate (the README of {F.ECON_URL}: exchange rates from Refinitiv Datastream). On screen: CHF 7.30 "
    f"-> $9.04, RP 43,000 -> $2.38, {F.N_ENTRIES} places (rows in the July 2026 edition; the euro area is one).",
    f"In July 2026, it cost $6.22 in the US: {ECON}, row USA (local_price 6.22); {DH}; {CAL}; also JNS, 'Israel "
    f"ranked second in Big Mac Index 2026' (Aug 2, 2026). Shown as 6.22 patties (true scale, 1 patty = $1).",
    f"Switzerland: 45% more: {float(F.CH):.4f} / 6.22 - 1 = +{float(F.CH_VS_US) * 100:.2f}% (asserted; The "
    f"Economist's raw index vs the dollar, USD column 0.45369). Shown as 9.04 patties.",
    f"Indonesia, the cheapest: 62% less: {float(F.ID):.4f} / 6.22 - 1 = {float(F.ID_VS_US) * 100:.2f}% (asserted; USD "
    f"column -0.61732); the lowest dollar price of the {F.N_ENTRIES} (asserted in facts.py against Taiwan and India). "
    f"Shown as 2.38 patties.",
    f"India's entry, a chicken Maharaja Mac: $2.45: INR 236.25 at INR 96.26375 per dollar = ${float(F.IN):.4f} "
    f"({ECON}, row IND; {CAL}: '$2.45'). The Maharaja Mac 'is made out of chicken, not beef': {WEEK}. The lead's "
    f"'about $2.62' (World Population Review, second-hand, a 2025 table) is replaced by The Economist's July 2026 "
    f"figure.",
    f"By the index, a cheap burger means a currency looks undervalued: the raw index (USD column) reads a dollar "
    f"price below the US price as an undervalued currency ({ECON}: Indonesia -0.61732). No new figure on screen.",
    f"But wages and rents are lower there too: {CNBC}: burger prices reflect 'biaya tenaga kerja, sewa restoran, "
    f"listrik, transportasi' (labour, restaurant rent, electricity, transport) and, for Indonesia, 'rendahnya upah, "
    f"biaya sewa dan tingkat pendapatan' (low wages, rents and incomes) help explain the gap. The layers on screen "
    f"are those four costs (words only, no figures).",
    f"Swap $9.04 into rupiah, and it buys almost four Big Macs: CHF 7.30 / 0.80735 x 18,065 = Rp "
    f"{float(F.SWAP_IDR):,.0f}; / Rp 43,000 = {float(F.N_MACS):.4f} = 3.8 (asserted; 9.04 / 2.38 = 3.80 too), at the "
    f"July 2026 exchange rates in {ECON}. Shown as 3.8 burgers (true scale).",
    f"So an exchange rate is not the whole story: the lesson. On screen the rate itself, $1 = Rp 18,065 (dollar_ex "
    f"for Indonesia in {ECON}, July 2026).",
    "the same money buys very different amounts: the lesson (no figure). Not financial advice (on screen).",
    "Even the same burger costs...: loops into line 1 ('$9.04 in Switzerland'). No new figure.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
