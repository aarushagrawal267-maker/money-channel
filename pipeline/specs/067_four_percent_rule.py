"""Video 067 (global): the 4% rule for retirement: $1M -> $40,000 in year one, then raise it with inflation.
Origin (Bengen 1994, Trinity study 1998), the 30-year horizon, and its limits. Pillar: Money Math."""
import json, os

# ---------------------------------------------------------------- sourced facts
# William P. Bengen, "Determining Withdrawal Rates Using Historical Data", Journal of Financial Planning,
# October 1994 (pp. 14-24). Uses historical US stock, bond and inflation data. Key findings (quoted in the paper's
# summary): "Assuming a minimum requirement of 30 years of portfolio longevity, a first-year withdrawal of 4
# percent, followed by inflation-adjusted withdrawals in subsequent years, should be safe"; "In no past case has
# it caused a portfolio to be exhausted before 33 years" (that test, Figure 1(B), is a 50/50 stock/bond mix; the
# 75%-stock minimum is "a year or less" different, so the 33 years is NOT claimed for 50-75% stocks); recommended
# starting allocation "between 50-percent and 75-percent" stocks. (Fact-checked 2026-12-02 vs JFP reprint, Mar 2004.)
BENGEN_YEAR = 1994
RULE = 0.04
HORIZON_YEARS = 30
SHORTEST_LASTED = 33
STOCKS_MIN, STOCKS_MAX = 50, 75
# Cooley, Hubbard & Walz ("Trinity study"), "Retirement Savings: Choosing a Withdrawal Rate That Is Sustainable",
# AAII Journal, Feb 1998 (US data 1926-1995): 3%-4% inflation-adjusted withdrawals gave high success rates for
# stock-heavy portfolios. Mentioned in the description only.
TRINITY_YEAR = 1998
# Morningstar, "The State of Retirement Income" (published Dec 3, 2025, for 2026): base-case safe starting
# withdrawal rate 3.9% for a 30-year retirement, 90% probability of not running out, 30%-50% in stocks,
# excluding Social Security. Down to 3.5% for a 35-year horizon (same research).
MSTAR_RATE = 0.039
MSTAR_35Y = 0.035

# ---------------------------------------------------------------- illustration (not a forecast)
NEST_EGG = 1_000_000
INFLATION_EXAMPLE = 0.03                     # example inflation rate, clearly labelled on screen
Y1 = NEST_EGG * RULE
Y2 = Y1 * (1 + INFLATION_EXAMPLE)
MSTAR_Y1 = NEST_EGG * MSTAR_RATE
MULTIPLE = 1 / RULE                          # "25 times your yearly spending"

# ---------------------------------------------------------------- checks behind spoken / shown claims
assert Y1 == 40_000                                          # "forty thousand a year"
assert round(Y2) == 41_200                                   # "forty-one thousand two hundred"
assert round(MSTAR_Y1) == 39_000 and MSTAR_RATE * 1000 == 39  # "three point nine percent" -> $39,000 a year
assert round(MULTIPLE) == 25 and abs(40_000 * MULTIPLE - NEST_EGG) < 1e-6   # "twenty-five times" / $40K x 25 = $1M
assert BENGEN_YEAR == 1994 and SHORTEST_LASTED == 33 and HORIZON_YEARS == 30
assert (STOCKS_MIN, STOCKS_MAX) == (50, 75)                  # description: "he suggested 50-75% stocks"
assert MSTAR_35Y < MSTAR_RATE < RULE                         # longer retirement -> lower safe rate
print(f"Y1 ${Y1:,.0f}, Y2 ${Y2:,.0f}; Morningstar ${MSTAR_Y1:,.0f}; target {MULTIPLE:.0f}x")

spec = {
    "id": "067_four_percent_rule", "hook": "Is $1 million enough to retire?",
    "currency": "usd", "voice": "af_heart", "speed": 1.05,
    "badge": "MONEY MATH",
    "disclaimer": "Education only, not advice · past results don't guarantee future returns",
    "title": "What Is the 4% Rule? $1 Million = $40,000 a Year?",
    "description": (
        "The 4% rule for retirement says you can spend 4% of your savings in year one, so $1 million gives "
        "$40,000, then raise that amount by inflation each year. It comes from financial planner William Bengen's "
        "1994 study of US stocks and bonds, which aimed for a 30-year retirement; the Trinity study (1998) found "
        "similar results. Here's where it works, where it breaks, and how to use it to set a savings target.\n\n"
        "Assumptions: the 3% inflation rate and the year-by-year amounts are an illustration, not a forecast. "
        "In Bengen's tests with half stocks and half bonds, 4% never ran out in under 33 years; he suggested 50-75% stocks. Morningstar's latest "
        "estimate (Dec 2025) for a 30-year retirement is 3.9% (90% chance of not running out, 30-50% stocks, "
        "excluding Social Security), and lower (3.5%) for 35 years. Taxes, fees, a longer retirement or a crash "
        "early in retirement can make 4% too high.\n\n"
        "Sources: W. Bengen, Determining Withdrawal Rates Using Historical Data, Journal of Financial Planning "
        "(Oct 1994); Cooley, Hubbard & Walz, Retirement Savings: Choosing a Withdrawal Rate That Is Sustainable, "
        "AAII Journal (Feb 1998); Morningstar, The State of Retirement Income (Dec 3, 2025).\n\n"
        "For education only. Not financial advice. Past results don't guarantee future returns.\n\n"
        "#retirement #4percentrule #personalfinance #fire #investing"
    ),
    "tags": ["4% rule", "4 percent rule", "what is the 4% rule", "safe withdrawal rate", "how much to retire",
             "retirement planning", "1 million dollars retirement", "william bengen", "trinity study", "fire movement"],
    "localizations": {
        "es": {"title": "¿Qué es la regla del 4%? ¿$1 millón = $40.000 al año?",
               "summary": "La regla del 4% dice que con 1 millón de dólares puedes gastar 40.000 el primer año y luego subirlo con la inflación. De dónde viene (Bengen, 1994), sus límites y cómo usarla para fijar tu meta de ahorro."},
        "pt": {"title": "O que é a regra dos 4%? US$ 1 milhão = US$ 40 mil por ano?",
               "summary": "A regra dos 4% diz que com US$ 1 milhão você gasta US$ 40 mil no primeiro ano e depois corrige pela inflação. A origem (Bengen, 1994), os limites e como usá-la para definir sua meta."},
        "hi": {"title": "4% नियम क्या है? $1 मिलियन से $40,000 सालाना?",
               "summary": "4% नियम कहता है कि 10 लाख डॉलर ($1 मिलियन) से पहले साल 40,000 डॉलर ख़र्च करें, फिर हर साल महंगाई के हिसाब से बढ़ाएँ। यह कहाँ से आया (Bengen, 1994), इसकी सीमाएँ, और बचत का लक्ष्य कैसे तय करें।"},
        "id": {"title": "Apa Itu Aturan 4%? $1 Juta = $40.000 per Tahun?",
               "summary": "Aturan 4% bilang dari 1 juta dolar kamu bisa belanja 40.000 dolar di tahun pertama, lalu naikkan sesuai inflasi. Asalnya (Bengen, 1994), batasannya, dan cara memakainya untuk target tabungan."},
        "de": {"title": "Was ist die 4%-Regel? 1 Mio. $ = 40.000 $ im Jahr?",
               "summary": "Die 4%-Regel: Aus 1 Million Dollar im ersten Jahr 40.000 entnehmen, danach mit der Inflation erhöhen. Woher sie kommt (Bengen, 1994), wo sie scheitert und wie man damit ein Sparziel setzt."},
        "fr": {"title": "La règle des 4 % : 1 M$ = 40 000 $ par an ?",
               "summary": "La règle des 4 % : avec 1 million de dollars, on dépense 40 000 $ la première année, puis on suit l'inflation. Son origine (Bengen, 1994), ses limites et comment fixer son objectif d'épargne."},
    },
    "thumbnail": {"big": "$40,000", "line": "a year from $1M?", "color": "gold",
                  "photo": {"file": "assets/photos/retired_couple_hand_in_hand.jpg", "focus": [0.5, 0.4]}},
    "scenes": [
        # hook: the answer on frame 0 + open loop (does it hold up?)
        {"say": "A million dollars? The four percent rule says forty thousand a year.",
         "visual": {"type": "photo", "file": "assets/photos/retired_couple_hand_in_hand.jpg", "focus": [0.5, 0.4],
                    "value": f"${Y1:,.0f}", "label": "a year from $1 million: the 4% rule", "color": "gold"}},
        {"say": "Each year after, add inflation. At three percent: forty-one thousand two hundred.",
         "visual": {"type": "bars", "title": "Spending, if inflation is 3% (example)", "format": "usd",
                    "items": [{"label": "Year 1", "value": Y1, "color": "slate"},
                              {"label": "Year 2", "value": round(Y2), "color": "gold"}]}},
        {"say": "It comes from planner William Bengen's nineteen ninety-four study.",
         "visual": {"type": "photo", "file": "assets/photos/wall_street_sign.jpg", "focus": [0.5, 0.45],
                    "value": str(BENGEN_YEAR), "label": "Bengen's study of US stocks + bonds", "color": "blue"}},
        {"say": "In his tests with half stocks, it always lasted at least thirty-three years.",
         "visual": {"type": "stat", "value": f"{SHORTEST_LASTED}+ yrs", "label": "shortest it lasted in past US data",
                    "sub": f"Bengen 1994 · 50% stocks, 50% bonds · aim: {HORIZON_YEARS} yrs", "color": "green"}},
        # mid-video re-hook: opens a second loop (where it breaks)
        {"say": "But here's the catch: it's a rule of thumb, not a promise.",
         "visual": {"type": "pair", "title": "The catch",
                    "left": {"label": "Rule of thumb", "sub": "a starting point", "color": "green"},
                    "right": {"label": "Promise", "sub": "it isn't one", "color": "red"}}},
        {"say": "Morningstar's latest estimate for a thirty-year retirement is three point nine percent.",
         "visual": {"type": "compare", "title": "Year one from $1M: rule vs Morningstar", "format": "usd",
                    "left": {"label": "At 4%", "value": Y1, "color": "gold"},
                    "right": {"label": "At 3.9%", "value": MSTAR_Y1, "color": "blue"}}},
        {"say": "A longer retirement, or a crash in the first years, can break it.",
         "visual": {"type": "photo", "file": "assets/photos/stock_screens_tokyo_chart.jpg", "focus": [0.5, 0.5],
                    "value": "Risk", "label": "early crashes + long retirements", "color": "red"}},
        {"say": "Best use: a savings target of twenty-five times your yearly spending.",
         "visual": {"type": "equation", "title": "Savings target",
                    "lines": [{"text": "25 × yearly spending", "color": "gold", "size": 92},
                              {"text": f"$40,000 × 25 = $1M", "color": "text", "size": 80}]}},
        # loop line: runs back into "A million dollars? The four percent rule says..."
        {"say": "Then check it every year, and ask again:",
         "visual": {"type": "cta", "lines": ["A target,", "not a promise."], "sub": "Follow for daily money lessons"}},
    ],
}
# ---------------------------------------------------------------- retention checks (AUTOPILOT "Retention rules")
words = [len(s["say"].split()) for s in spec["scenes"]]
for s in spec["scenes"]:
    assert len(s["say"].split()) <= 14, s["say"]                        # one visual per ~4 s
assert len(spec["scenes"][0]["say"].split()) <= 12                         # hook: payoff first, ~2 s
for a, b in zip(spec["scenes"], spec["scenes"][1:]):
    assert a["visual"]["type"] != b["visual"]["type"], a["say"]           # never the same visual twice in a row
assert 80 <= sum(words) <= 105, sum(words)                                 # ~30-40 s
assert "follow" not in spec["scenes"][-1]["say"].lower()                   # loop line, not a spoken CTA
assert len(spec["title"]) <= 60, len(spec["title"])
assert sum(s["visual"]["type"] == "photo" for s in spec["scenes"]) in (2, 3)
print(f"{len(words)} scenes, {sum(words)} words (~{sum(words) / 2.9:.0f} s)")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "067_four_percent_rule.json")
json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
print(out)
