"""Writes script.json for 196 from facts.py (every on-screen string and figure comes from there).

    python3 films/196_average_stock_return_10_percent/make_script.py

Takes: Chatterbox voices line by line, so takes are only grouping. Lines 1-10 share the first take on purpose: the years
in them are data points (1928, 1968, 1931 ...), not story time, and make_beats.py's chronology lint only checks takes after
the first.
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Average Stock Market Return: 10%, but Rarely in One Year"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join
M = F.MINUS

takes = [
    ("T01_data", [
        dict(id=1, text="What do stocks return on average? You'll hear: about 10% a year.",
             spoken="What do stocks return on average? You'll hear: about ten percent a year.",
             hero="frame 0, THE CHALK CELLAR BY CANDLELIGHT: an oak plank branded S&P 500 · 1928-2025 / AVERAGE STOCK / "
                  "MARKET RETURN? over a big oak barrel head branded 10% A YEAR, a cream tag COMPOUNDED · DIVIDENDS "
                  "INCLUDED · BEFORE INFLATION, a smaller plank HOW MANY YEARS CAME CLOSE?",
             typed=J([F.A_KICK] + F.A_Q + [F.A_NUM, F.A_UNIT, F.A_NOTE, F.A_TEASE]), gap_after=0.3),
        dict(id=2, text="NYU Stern's S&P 500 data, 1928 to 2025, agrees:",
             spoken="NYU Stern's S and P five hundred data, nineteen twenty-eight to twenty twenty-five, agrees:",
             hero="down to a wine crate end: NYU STERN brands on (tag ASWATH DAMODARAN · HISTRETSP.XLS · DATA TO 2025), "
                  "then S&P 500 and 1928 TO 2025 on the words; tag S&P 500 · BEFORE 1957 ITS 90-STOCK FORERUNNER · "
                  "DIVIDENDS INCLUDED",
             typed=J([F.B_WHO, F.B_WHO_TAG, F.B_SP, F.B_YEARS, F.B_SP_TAG]), gap_after=0.15),
        dict(id=3, text="With dividends, before inflation, it compounded at 10% a year.",
             spoken="With dividends, before inflation, it compounded at ten percent a year.",
             hero="the second crate end: WITH DIVIDENDS, BEFORE INFLATION brand on, then COMPOUNDED 10.0% A YEAR on "
                  "'ten'; small print SIMPLE AVERAGE OF THE 98 YEARS: 11.85%. UPS AND DOWNS PULL THE COMPOUNDED RATE LOWER.",
             typed=J([F.B_DIV, F.B_INF, F.B_COMP, F.B_GEO, F.B_GEO_UNIT] + F.B_ARITH), gap_after=0.35),
        dict(id=4, text="But look year by year.",
             spoken="But look year by year.",
             hero="across to the rack, TO SCALE: a tall oak wine rack, 25 shelves of 4-point return bands (brass plates "
                  "-44 TO -40% ... 52 TO 56%); 98 bottles slide in one by one, 1928 to 2025, each capsule stamped with "
                  "its year (red wax for a loss, gold foil above 20%); header ONE BOTTLE = ONE YEAR",
             typed=J([F.C_HEAD, F.C_HEAD_TAG, "SHELF PLATES " + F.shelf_label(F.K_MIN) + " ... " + F.shelf_label(F.K_MAX)]),
             gap_after=0.25),
        dict(id=5, text="Only 4 of those 98 years ended between 8% and 12%.",
             spoken="Only four of those ninety-eight years ended between eight and twelve percent.",
             hero="in on the 8 TO 12% shelf: its plate and four capsules light, a branded oak slat 4 OF 98 drops into "
                  "the empty cubbies beside them on 'four'",
             typed=J([F.C_BAND]), gap_after=0.25),
        dict(id=6, text="1968, 1993, 2004 and 2016.",
             spoken="Nineteen sixty-eight, nineteen ninety-three, two thousand four, and twenty sixteen.",
             hero="closer on the four bottles (the rest of the rack in shadow): each capsule lights on its year, the "
                  "year stamped on it: 1968, 1993, 2004, 2016",
             typed="(the years stamped on the four capsules)", gap_after=0.3),
        dict(id=7, text="26 years lost money.",
             spoken="Twenty-six years lost money.",
             hero="down the rack below the 0% rail: the 26 red-wax bottles glint; branded board 26 / YEARS BELOW 0%",
             typed=J([F.C_LOSS, F.C_LOSS_SUB]), gap_after=0.2),
        dict(id=8, text="36 gained more than 20%.",
             spoken="Thirty-six gained more than twenty percent.",
             hero="up above the +20% rail: the 36 gold-foil bottles glint; branded board 36 / YEARS ABOVE 20%",
             typed=J([F.C_BIG, F.C_BIG_SUB]), gap_after=0.3),
        dict(id=9, text="The average is real, but the years behind it are wild:",
             spoken="The average is real, but the years behind it are wild:",
             hero="back across to the frame-0 barrel head (10% A YEAR, its tag COMPOUNDED · DIVIDENDS INCLUDED · BEFORE "
                  "INFLATION): the average is real; on 'wild' the camera leaves for the top of the rack",
             typed="(the hook's barrel head again)", gap_after=0.15),
        dict(id=10, text="up 43.8% in 1928, down 43.8% in 1931.",
             spoken="up forty-three point eight percent in nineteen twenty-eight, down forty-three point eight percent in "
                    "nineteen thirty-one.",
             hero="up to the 40 TO 44% shelf: a tag on the 1928 bottle +43.8%; then a whip down to the bottom shelf: "
                  "a tag on the 1931 bottle " + M + "43.8%",
             typed=J([f"{a} {b}" for a, b in F.C_WILD.values()]), gap_after=0.4)]),
    ("T02_lesson", [
        dict(id=11, text="An average describes decades, not next year.",
             spoken="An average describes decades, not next year.",
             hero="across to an oak plank: THE 10.0% SUMS UP / 98 YEARS brand on, then NOT A FORECAST FOR NEXT YEAR",
             typed=J(F.D_LESSON + [F.D_LESSON_SUB]), gap_after=0.25),
        dict(id=12, text="So know the range behind the average.",
             spoken="So know the range behind the average.",
             hero="on the same plank: THE RANGE BEHIND 10.0% and " + F.C_RANGE[1] + " brand on, a tag 1931 TO 1954 · "
                  "WORST AND BEST YEAR, 1928-2025; then the camera glides home to the frame-0 hook (the loop into line 1)",
             typed=J([F.D_RANGE, F.C_RANGE[1], F.C_RANGE_NOTE]), gap_after=0.0)]),
]

D_ = f"{F.SRC['DAMO'][0]}: {F.SRC['DAMO'][1]} (downloaded 2 Jan 2027)"
S_ = f"{F.SRC['SPDJI'][0]}: {F.SRC['SPDJI'][1]}"
notes = [
    f"Hook 'about 10% a year': the compounded (geometric) average of the S&P 500 with dividends, 1928-2025 = "
    f"{F.GEO:.4f}% a year, rebuilt in facts.py from the file's 98 yearly returns (file's own figure "
    f"{F.FILE_GEO_1928_2025:.4f}%). {D_}. Framed as what people hear; the on-screen tag says COMPOUNDED · DIVIDENDS "
    f"INCLUDED · BEFORE INFLATION. Damodaran's January 2027 update (data to 2026) was not online on 2 Jan 2027.",
    f"NYU Stern data, S&P 500, 1928 to 2025: {D_}, sheet 'Returns by year', column 'S&P 500 (includes dividends)', "
    f"years 1928-2025 (98). File last modified {F.FILE_DATE}. Before 1957: Damodaran's notes: 'I use the S&P 500, which "
    f"was created in 1957, and then back fill the data using other indices of large market cap companies that existed "
    f"prior.' {S_}: the S&P 500 launched 4 Mar 1957; its forerunner from 1926 was S&P's 90-stock composite (the raw "
    f"index levels in the file, 24.35 at end-1928 ... 46.67 at end-1956, run as one series into the S&P 500).",
    f"Compounded 10.0% a year with dividends, before inflation: geometric average {F.GEO:.4f}% (asserted = file row "
    f"'Geometric Average Historical Return' 1928-2025); nominal (the file also has a separate real-returns sheet, not "
    f"used). $100 at the start of 1928 -> ${F.FILE_VALUE_100_2025:,.0f} at the end of 2025 (file column; asserted = "
    f"product of the 98 returns). Simple (arithmetic) average {F.ARITH:.4f}% = {F.ARITH_TXT} (asserted = file row "
    f"'Arithmetic Average Historical Return'); small print only, labelled simple average.",
    "Year by year: the rack shows all 98 years, one bottle each, in 25 shelves of 4 percentage points aligned so that 8% "
    "to 12% is one shelf (-44 to -40% ... +52 to +56%); each year sits in the shelf holding its return (asserted in "
    "facts.py: every year exactly once, none within 0.02 points of a shelf edge). Bottles are in year order within a "
    "shelf. Red wax = a year below 0%, gold foil = above 20%.",
    f"Only 4 of 98 between 8% and 12%: boundary rule 8.00% <= r <= 12.00% on the file's unrounded returns: "
    f"{F.BAND_YEARS}; nearest miss 1959 at +12.06%. Computed 2 Jan 2027 from {D_}.",
    f"The four years: 1968 {F.BAND_TXT[1968]}, 1993 {F.BAND_TXT[1993]}, 2004 {F.BAND_TXT[2004]}, 2016 {F.BAND_TXT[2016]} "
    f"(file values, 2 decimals). {D_}.",
    f"26 years lost money: returns below 0% (with dividends), counted from the 98 yearly returns: {F.N_LOSS}. No year "
    f"is exactly 0. {D_}.",
    f"36 gained more than 20%: returns above 20.00%, counted: {F.N_BIG}. Nearest: 1982 +20.42%, 1999 +20.89% (in). "
    f"{D_}.",
    "The average is real: the compounded 10.0% is what $100 grew at over 1928-2025 (file column 'Value of $100 invested "
    "at start of 1928'); the years behind it are spread from -43.84% to +52.56% (the rack).",
    f"Wild years: 1928 {F.pct2(F.R1928)} and 1931 {F.pct2(F.R1931)} (file values; said and shown to one decimal: "
    f"+43.8%, minus 43.8%). {D_}.",
    "Lesson (the film's, not a source's): an average return describes many years together, not what the next year will "
    "do. Damodaran's FAQ: 'The returns, especially on stocks and bonds, are noisy, with up years and down years. The "
    "averages that have been computed come with error.' On screen all film long: 'Past returns don't predict future "
    "returns. For education only. Not financial advice.'",
    f"The range 1928-2025: worst year 1931 {F.pct2(F.R1931)}, best year 1954 {F.pct2(F.R1954)} (asserted min and max of "
    f"the 98 returns). {D_}. Loops into line 1. Not financial advice.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
