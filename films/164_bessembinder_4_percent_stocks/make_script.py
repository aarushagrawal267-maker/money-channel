"""Writes script.json for 164 from facts.py (every on-screen string comes from there).

    python3 films/164_bessembinder_4_percent_stocks/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "4% of Stocks Made All the Stock Market's Net Gain. Why?"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="4%.", spoken="Four percent.",
             hero="frame 0, THE SLUICE AT FIRST LIGHT: on the riverbed at dawn, a weathered silver-pine sign board with 4% in gold "
                  "leaf, OF US COMPANIES MADE THE MARKET'S WHOLE NET GAIN painted under it, WHY SO FEW? in gold; a steel "
                  "gold pan on the gravel holds 25 wet pebbles, one of them a gold nugget (1 in 25 = 4%); the nugget "
                  "glints on 'Four'",
             typed=J([F.HOOK_BIG] + F.HOOK_TXT + [F.HOOK_Q, F.HOOK_SRC]), gap_after=0.12),
        dict(id=2, text="That's the share of US companies behind the stock market's entire net gain since 1926.",
             spoken="That's the share of US companies behind the stock market's entire net gain since nineteen twenty-six.",
             hero="the same board; the camera drifts down the painted lines to the source line US STOCKS 1926-2016",
             typed="", gap_after=0.12),
        dict(id=3, text="Why so few?", spoken="Why so few?",
             hero="the gold WHY SO FEW? glints; the camera starts down the riverbed",
             typed="", gap_after=0.35)]),
    ("T02_study", [
        dict(id=4, text="Finance professor Hendrik Bessembinder tracked every US stock's whole life.",
             spoken="Finance professor Hendrik Bessem-binder tracked every US stock's whole life.",
             hero="the next board: FINANCE PROFESSOR / HENDRIK BESSEMBINDER / ARIZONA STATE UNIVERSITY painted on; a "
                  "brass assay tag on wire stamped CRSP 1926-2016; EVERY US COMMON STOCK, BIRTH TO END",
             typed=J([F.STUDY_HEAD, F.STUDY_NAME, F.STUDY_SUB, F.STUDY_LINE, F.STUDY_Y0, F.STUDY_Y1, F.STUDY_SRC]), gap_after=0.2),
        dict(id=5, text="More than 25,000 companies.", spoken="More than twenty-five thousand companies.",
             hero="the sluice: a long timber box with riffle bars, filled from the head with 25,332 wet pebbles (one per "
                  "company, at true scale, best at top left); 25,332 COMPANIES lands on 'twenty-five'",
             typed=J([F.FIELD_BIG, F.FIELD_UNIT] + F.FIELD_KEY + [F.FIELD_SRC]), gap_after=0.15),
        dict(id=6, text="58% did worse, over their lifetimes, than one-month Treasury bills.",
             spoken="Fifty-eight percent did worse, over their lifetimes, than one-month Treasury bills.",
             hero="dark water rises through the sluice from the bottom: the bottom 14,663 pebbles (57.9%) sink dark; 58% lands on "
                  "'Fifty-eight' beside them",
             typed=J([F.BELOW_BIG] + F.BELOW_TXT + [F.BELOW_SUB, F.BELOW_SRC]), gap_after=0.2),
        dict(id=7, text="The best 4% created all of the net gain.",
             spoken="The best four percent created all of the net gain.",
             hero="push in on the head of the sluice: the first 13 riffle rows (84 x 13 = 1,092 pebbles) turn to gold nuggets "
                  "on 'four'; TOP 1,092 COMPANIES = 4%",
             typed=J([F.TOP_A, F.TOP_B, F.TOP_C, F.TOP_D, F.TOP_SRC]), gap_after=0.15),
        dict(id=8, text="The other 96%, all together, just matched Treasury bills.",
             spoken="The other ninety-six percent, all together, just matched Treasury bills.",
             hero="pull back: every other pebble settles to one flat wet grey; a bracket down the side 96% ALL TOGETHER "
                  "= T-BILLS",
             typed=J([F.REST_BIG] + F.REST_TXT + [F.REST_SRC]), gap_after=0.35)]),
    ("T03_why", [
        dict(id=9, text="Why? A stock can only fall 100%.", spoken="Why? A stock can only fall one hundred percent.",
             hero="right of the sluice: a gauge board; a grey pebble drops down it and stops dead on the bedrock "
                  "line -100%: THE MOST IT CAN LOSE",
             typed=J([F.FLOOR_HEAD, F.ZERO_TXT, F.FLOOR_BIG, F.FLOOR_TXT]), gap_after=0.15),
        dict(id=10, text="But a winner can rise many times over.", spoken="But a winner can rise many times over.",
             hero="beside it a gold nugget climbs a tall gauge board past +100%, +1,000%, +10,000% and out of the top: NO "
                  "CEILING (illustration)",
             typed=J([F.SKY_HEAD] + F.SKY_MARKS + [F.SKY_TXT] + F.SKY_NOTE), gap_after=0.2),
        dict(id=11, text="Just 90 companies made more than half the gain.",
             spoken="Just ninety companies made more than half the gain.",
             hero="back to the head of the sluice: the first 90 nuggets flare white-gold; 90 COMPANIES, OVER HALF "
                  "OF THE NET GAIN",
             typed=J([F.T90_BIG, F.T90_TXT] + F.T90_SUB + [F.T90_SRC]), gap_after=0.35)]),
    ("T04_lesson", [
        dict(id=12, text="Pick just a few stocks, and the odds are you miss every winner.",
             spoken="Pick just a few stocks, and the odds are you miss every winner.",
             hero="a gold pan: five pebbles dropped in at random, all grey; PICK 5 AT RANDOM, 80% CHANCE NONE "
                  "IS IN THE TOP 1,092 (illustration)",
             typed=J([F.PICK_HEAD, F.PICK_BIG] + F.PICK_TXT + F.PICK_NOTE), gap_after=0.2),
        dict(id=13, text="Broad diversification is how you make sure you own that...",
             spoken="Broad diversification is how you make sure you own that",
             hero="a plank OWN THE MANY AND YOU OWN THE FEW WINNERS over a pan of 25 pebbles with one nugget; then a whip left to "
                  "the frame-0 board: the loop into line 1 ('Four percent.')",
             typed=J(F.LESSON_TXT), gap_after=0.0)]),
]

U = F.ASU_URL
notes = [
    f"4% (line 1): {F.JFE_NAME}, {F.JFE_YEAR}, abstract read on EconPapers {F.JFE_URL}: 'the best-performing 4% of "
    "listed companies explain the net gain for the entire US stock market since 1926, as other stocks collectively "
    f"matched Treasury bills.' {F.ASU_NAME}, {F.ASU_DATE:%d %b %Y}, {U}: 'Just over 4 percent of stocks are responsible "
    "...'; '1,092 companies, or 4.3 percent'. The pan's 1 gold pebble in 25 is 4% exactly (illustration).",
    f"That's the share of US companies behind the stock market's entire net gain since 1926: same abstract ('since "
    f"1926', 'net gain for the entire US stock market'); ASU: 'between 1926 and 2016'. Shown {F.HOOK_SRC}.",
    "Why so few?: the hook question (no figure).",
    f"Finance professor Hendrik Bessembinder tracked every US stock's whole life: ASU, {F.ASU_DATE:%d %b %Y}: 'Research "
    "by Hendrik Bessembinder, finance professor ... evaluated lifetime returns to every U.S. common stock traded on the "
    "New York and American stock exchanges and the Nasdaq since 1926.' Arizona State University, W. P. Carey School of "
    f"Business (ASU research page {F.DATA_PAGE}). CRSP data from Jul 1926 (data file note) to Dec 2016; JFE 2018.",
    f"More than 25,000 companies: {F.DATA_NAME}, {F.DATA_URL} (linked from {F.DATA_PAGE}): 25,332 company rows (CRSP "
    "Permco), counted 27 Dec 2026. ASU 17 Sep 2018: 'nearly 26,000 stocks' (stocks = share classes, so more than "
    "companies). The paper's own text could not be opened (403). Sluice: 25,332 pebbles, 84 columns x 301 rows + 48, "
    "sorted by lifetime wealth creation as in the data file.",
    f"58% did worse, over their lifetimes, than one-month Treasury bills: ASU, {F.ASU_DATE:%d %b %Y}, {U}: '58 percent "
    "of the stocks failed to beat Treasury bill returns over their lives'; abstract: 'The majority of common stocks ... "
    "have lifetime buy-and-hold returns less than one-month Treasuries.' The sluice darkens the data file's 14,663 "
    "companies with negative lifetime wealth creation (worse than T-bills in dollars): 14,663 / 25,332 = 57.9% "
    "(asserted in facts.py to round to 58).",
    f"The best 4% created all of the net gain: ASU: 'all of the $35 trillion in wealth that stocks created over and "
    "above Treasury bills returns between 1926 and 2016 could be attributed to just 1,092 companies, or 4.3 percent'; "
    "data file: the top 1,092 reach 99.998% of the $34,823,942 million total ('Cumulative % of Total'). 1,092 / 25,332 "
    "= 4.31%; 84 x 13 = 1,092, so they fill the sluice's first 13 rows exactly.",
    "The other 96%, all together, just matched Treasury bills: ASU: 'the remaining 96 percent of stocks collectively "
    "matched one-month Treasury bills'; abstract: 'other stocks collectively matched Treasury bills'. 100 - 4 = 96.",
    "Why? A stock can only fall 100%: arithmetic (a price cannot go below zero); the abstract attributes the result "
    "to 'positive skewness in the distribution of individual stock returns, attributable to skewness in monthly "
    "returns and to the effects of compounding'. -100% is shown as the floor.",
    "But a winner can rise many times over: arithmetic of compounding (no upper limit). The +100%, +1,000%, +10,000% "
    "marks are a scale, labelled 'ILLUSTRATION OF THE MATHS, NOT REAL STOCKS'; no stock is named.",
    f"Just 90 companies made more than half the gain: ASU, {F.ASU_DATE:%d %b %Y}: 'More than half of the $35 trillion "
    "came from just 90 companies'; data file: top 90 = 50.15% of the total. (ASU's 'less than one-third of 1 percent' "
    "does not hold for 90 / 25,332 = 0.36%: not used.) The first 90 pebbles of the sluice flare.",
    f"Pick just a few stocks, and the odds are you miss every winner: ASU takeaways: 'The odds are that picking just a "
    "few stocks will lead to underperformance.' On screen, an illustration computed in facts.py: 5 picks at random "
    "from the 25,332, chance that none is among the top 1,092 = C(24,240, 5) / C(25,332, 5) = 0.802 -> 80% "
    "(labelled ILLUSTRATION).",
    "Broad diversification is how you make sure you own that...: ASU takeaways: 'The results reinforce the "
    "desirability of having a well-diversified portfolio, which increases the chances that some of your stocks will "
    "become big performers'. Loops into line 1 ('Four percent.'). No fund or stock is named. Not financial advice.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
