"""Writes script.json for 167 from facts.py (every on-screen string comes from there).

    python3 films/167_zimbabwe_35_quadrillion/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Zimbabwe's $100 Trillion Note: Hyperinflation Explained"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="35 quadrillion Zimbabwe dollars for one US dollar.",
             spoken="Thirty-five quadrillion Zimbabwe dollars for one US dollar.",
             hero="frame 0, THE INSPECTION TABLE: a banknote works' steel inspection table at night under a cold tube "
                  "light; a cream proof sheet in red numbering ink: Z$35 QUADRILLION, 35,000,000,000,000,000 in full, "
                  "= US$1 in green; HOW DOES MONEY GET THIS WORTHLESS? in white above it; the figure flares on 'Thirty-five'",
             typed=J(F.Q_TXT + [F.RATE_HEAD, F.HOOK_BIG, F.RATE_DIGITS, F.HOOK_EQ, F.HOOK_DATE, F.HOOK_SRC]),
             gap_after=0.15),
        dict(id=2, text="How does money lose that much value?",
             spoken="How does money lose that much value?",
             hero="the camera eases in on the digits; a red grease-pencil bracket runs under the zeros: 15 ZEROS on 'that much'",
             typed=F.ZEROS_TXT, gap_after=0.45)]),
    ("T02_2008", [
        dict(id=3, text="Zimbabwe's central bank kept printing money to fund spending.",
             spoken="Zimbabwe's central bank kept printing money to fund spending.",
             hero="down the table: uncut sheets of fresh notes slap down one on another (printing); 2008 in white; "
                  "NEW MONEY TO FUND SPENDING, IMF, 6 MAY 2009",
             typed=J([F.YEAR_TXT, F.PRINT_TXT, F.PRINT_SRC]), gap_after=0.12),
        dict(id=4, text="By mid-November 2008, prices doubled about every 24.7 hours.",
             spoken="By mid-November two thousand eight, prices doubled about every twenty-four point seven hours.",
             hero="an inspection card: TIME FOR PRICES TO DOUBLE / 24.7 HOURS in red, landing on 'twenty-four'; "
                  "PEAK MID-NOV 2008 dated on 'November'; HANKE & KRUS (2012), HANKE & BOSTROM (2017)",
             typed=J([F.DBL_TXT, F.DBL_BIG, F.DBL_DATE, F.DBL_SRC]), gap_after=0.12),
        dict(id=5, text="100 on Monday, about 200 by Tuesday.",
             spoken="One hundred on Monday, about two hundred by Tuesday.",
             hero="a strip of numbered price tickets (illustration): MON 100 on 'Monday', TUE 200 on 'Tuesday', then "
                  "WED 400, THU 800, FRI 1,600 punch out in a run, each ticket twice as tall",
             typed=J([F.TAG_HEAD, F.TAG_NOTE] + [f"{d} {v:,}" for d, v in F.TAGS]), gap_after=0.45)]),
    ("T03_note", [
        dict(id=6, text="In January 2009: a 100 trillion dollar note.",
             spoken="In January two thousand nine: a one hundred trillion dollar note.",
             hero="the note itself (a recreation in code that quotes only its real text): RESERVE BANK OF ZIMBABWE, "
                  "100 000 000 000 000, ONE HUNDRED TRILLION DOLLARS, HARARE 2008; ISSUED JAN 2009 on 'January'",
             typed=J([F.NOTE_LBL, F.NOTE_ISSUE, F.NOTE_SRC]), gap_after=0.12),
        dict(id=7, text="A one and 14 zeros.", spoken="A one and fourteen zeros.",
             hero="the loupe slides along the figure; 14 grease-pencil ticks count the zeros; 14 ZEROS on 'fourteen'",
             typed=F.ZEROS14, gap_after=0.4),
        dict(id=8, text="The country switched to US dollars, and in 2015 retired its own.",
             spoken="The country switched to US dollars, and in twenty fifteen retired its own.",
             hero="a green 2009: US DOLLARS tag lands on 'US dollars'; a perforating punch cancels the note with a row "
                  "of holes and a red RETIRED 2015 stamp on 'retired'; 15 JUN - 30 SEP 2015",
             typed=J([F.USD_TAG, F.USD_SRC, F.RETIRED + " " + F.RETIRED_YR, F.RETIRED_DATES]), gap_after=0.45)]),
    ("T04_rate", [
        dict(id=9, text="Bank balances were converted at 35 quadrillion to one US dollar.",
             spoken="Bank balances were converted at thirty-five quadrillion to one US dollar.",
             hero="a bank conversion slip: BANK BALANCES, 2015; Z$35 QUADRILLION on 'thirty-five', an arrow, US$1 on "
                  "'one'; BALANCES UP TO Z$175 QUADRILLION: A FLAT US$5",
             typed=J([F.CONV_HEAD, F.CONV_FROM, F.CONV_TO, F.CONV_NOTE, F.CONV_SRC]), gap_after=0.12),
        dict(id=10, text="On paper, that's 350 of those notes.",
             spoken="On paper, that's three hundred and fifty of those notes.",
             hero="TRUE SCALE: the camera pulls back over one uncut press sheet of 14 x 25 = 350 hundred-trillion notes, "
                  "printing row by row; 350 NOTES x Z$100 TRILLION = Z$35 QUADRILLION lands on 'three hundred'",
             typed=J([F.SHEET_BIG, F.SHEET_EQ, F.SHEET_NOTE]), gap_after=0.45)]),
    ("T05_lesson", [
        dict(id=11, text="Printing money to pay the bills wipes out savings.",
             spoken="Printing money to pay the bills wipes out savings.",
             hero="SAVINGS OF 100: eight bars, each half the last (100% ... 0.8%), what they buy each time prices double "
                  "(illustration); the last bars crushed to slivers on 'wipes out'",
             typed=J([F.SAVE_HEAD, F.SAVE_SUB] + F.SAVE_LBL), gap_after=0.2),
        dict(id=12, text="So central banks aim for low, steady inflation: about 2% a year.",
             spoken="So central banks aim for low, steady inflation: about two percent a year.",
             hero="an inspection card: THE TARGET 2% PER YEAR in green on 'two percent'; AT 2% PER YEAR: 100 -> 102 AFTER A "
                  "YEAR against NOV 2008: 100 -> 200 IN ABOUT 24.7 HOURS; US FEDERAL RESERVE (PCE), 22 AUG 2025",
             typed=J([F.TARGET_HEAD, F.TARGET_BIG + " " + F.TARGET_TXT, F.CMP_A, F.CMP_A_SUB, F.CMP_B, F.CMP_B_SUB,
                      F.TARGET_SRC]), gap_after=0.2),
        dict(id=13, text="Lose that, and you get", spoken="Lose that, and you get",
             hero="the camera whips back up the table to the frame-0 proof sheet: Z$35 QUADRILLION = US$1 (the loop "
                  "into line 1)",
             typed="", gap_after=0.0)]),
]

notes = [
    f"35 quadrillion Zimbabwe dollars for one US dollar: {F.FORTUNE_NAME}, {F.FORTUNE_DATE} ('at a rate of 35 quadrillion "
    f"to $1'), {F.FORTUNE_URL}; {F.BTECH_NAME}, {F.BTECH_DATE}, quoting the RBZ statement of {F.RBZ_STMT_DATE} "
    f"('Accounts with balances above Z$175 quadrillion will be paid the equivalent value after applying the UN exchange "
    f"rate of US$1/Z$35 quadrillion'), {F.BTECH_URL}; {F.CONV_NAME}, {F.CONV_DATE}, {F.CONV_URL}. Shown in full: "
    f"{F.RATE_DIGITS} (asserted = 35 x 10^15). On screen: JUNE 2015.",
    f"How does money lose that much value?: the question. On screen 15 ZEROS: {F.RATE_DIGITS} has 15 zeros (asserted).",
    f"Zimbabwe's central bank kept printing money to fund spending: {F.IMF_NAME}, {F.IMF_DATE} ('Quasi-fiscal "
    f"activities undertaken by the Reserve Bank of Zimbabwe (RBZ)' ... 'Financing for these activities included "
    f"monetization'), {F.IMF_URL}; {F.HKW_NAME}, {F.HKW_DATE} ('the Reserve Bank of Zimbabwe produced an "
    f"ever-increasing torrent of money, and with it ever more inflation'), {F.HKW_URL}. On screen: 2008.",
    f"By mid-November 2008, prices doubled about every 24.7 hours: {F.HK_NAME}, {F.HK_DATE}: Zimbabwe, highest monthly "
    f"inflation Mid-Nov. 2008, 7.96 x 10^10 %, time required for prices to double 24.7 hours, {F.HK_URL}; {F.HB_NAME}, "
    f"Oct 2017 ('Prices were doubling every 24.7 hours'), {F.HB_URL}; {F.HKW_NAME} ('peaking at an astounding monthly "
    f"rate of 79.6 billion percent in mid-November 2008'). Hanke's estimate from implied exchange rates (official data "
    f"stopped in 2008): said as 'about'.",
    f"100 on Monday, about 200 by Tuesday: ILLUSTRATION of one doubling (about 24.7 hours); the tickets continue 400, "
    f"800, 1,600 (each x2, asserted). Labelled ILLUSTRATION on screen; no real prices.",
    f"In January 2009: a 100 trillion dollar note: {F.DAWN_NAME}, {F.DAWN_DATE} ('Zimbabwe will introduce a 100 "
    f"trillion dollar note ... state media said Friday'), {F.DAWN_URL}; {F.MPS09_NAME}, p.102 ('The current $100 "
    f"trillion note'), {F.MPS09_URL}; the note itself: {F.SI_NAME} ('Obverse Text: 100 000 000 000 000 / RESERVE BANK OF "
    f"ZIMBABWE / I PROMISE TO PAY THE BEARER ON DEMAND / ONE HUNDRED TRILLION DOLLARS / ... / HARARE / 2008'), "
    f"{F.SI_URL} (read via the Open Access metadata, CC0, {F.SI_OA_URL}). The museum says 'issued ... in 2008' (the date "
    "on the note); on screen DATED 2008, ISSUED JAN 2009. The note on screen is a RECREATION in code (proportions "
    "14.7 x 7.4 cm) quoting only its real text; no portrait, signature or official's name.",
    f"A one and 14 zeros: 100,000,000,000,000 = 1 followed by 14 zeros (asserted in facts.py).",
    f"The country switched to US dollars, and in 2015 retired its own: {F.IMF_NAME}, {F.IMF_DATE} ('De facto "
    f"dollarization was recognized by the official transition to use of hard currencies', early 2009); {F.CONV_NAME}, "
    f"{F.CONV_DATE} ('In 2009 ... the government adopt the US dollar as its main currency'); {F.MPS16_NAME}, p.31 "
    f"('commenced on 15 June 2015 and ended on 30 September 2015 ... legally retiring the Z$. A Statutory Instrument "
    f"was promulgated to that effect on 12 June 2015'), {F.MPS16_URL}. On screen: 2009: US DOLLARS; RETIRED 2015; "
    "15 JUN - 30 SEP 2015.",
    f"Bank balances were converted at 35 quadrillion to one US dollar: {F.BTECH_NAME}, {F.BTECH_DATE} (RBZ statement: "
    f"balances as at 31 Dec 2008; 'Zero to Z$175 quadrillion will be paid a flat US$5'; above that 'US$1/Z$35 "
    f"quadrillion'), {F.BTECH_URL}; {F.FORTUNE_NAME}, {F.FORTUNE_DATE}. 175 quadrillion / 35 quadrillion = US$5 (the flat "
    f"payment is the same rate; asserted). Cash notes of the 2008 series were exchanged at Z$250 trillion = US$1 (same "
    f"source; in the description).",
    f"On paper, that's 350 of those notes: 35,000,000,000,000,000 / 100,000,000,000,000 = 350 (asserted); drawn to scale "
    f"as one sheet of 14 x 25 = 350 notes. Face value only (labelled FACE VALUE): the RBZ paid cash notes at a different "
    f"rate (Z$250 trillion per US$1, in the description).",
    "Printing money to pay the bills wipes out savings: the lesson (general economics; Zimbabwe: IMF 2009, Hanke & Kwok "
    "2009 above). Savings bars: ILLUSTRATION, each half the last as prices double: 100, 50, 25, 12.5, 6.25, 3.125, "
    "1.5625, 0.78125 -> 100%, 50%, 25%, 12.5%, 6.3%, 3.1%, 1.6%, 0.8% (asserted).",
    f"So central banks aim for low, steady inflation: about 2% a year: {F.FED_NAME}, last update {F.FED_DATE} ('the "
    f"Federal Open Market Committee (FOMC) judges that inflation of 2 percent over the longer run, as measured by the "
    f"annual change in the price index for personal consumption expenditures, is most consistent with the Federal "
    f"Reserve's mandate'), {F.FED_URL}. 100 x 1.02 = 102 (asserted); 100 -> 200 in about 24.7 hours = one doubling "
    f"(Hanke & Krus above).",
    "Lose that, and you get: loops into line 1 (35 quadrillion Zimbabwe dollars for one US dollar).",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
