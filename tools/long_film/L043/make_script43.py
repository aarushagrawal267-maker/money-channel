"""L043_sip_explained: write script.json's text / spoken / gap_after (stage 1). Do NOT re-run once the voice is frozen.

Facts ONLY from pipeline/specs/L043_sip_explained_research.py (asserted in facts.py). Numbers as words in `spoken`, Indian style
(lakh / crore), one style through the film. VOICE RULES: "systematic investment plan" once (line 7), then "S-I-P" letter by letter
(the spelling SIP_SP below, chosen by the pronunciation test); "N-A-V" (NAV_SP); XIRR is never said ("a year" / "yearly");
"Nifty fifty"; no dollar figures. TIME_SENSITIVE: never "today / now / currently / this year / this month" about a figure or a
rule; the scale is dated "in November 2026, by AMFI data released on 10 December 2026"; the tax line is "rates in place since
23 July 2024, under the tax law in force in December 2026" and a Union Budget can change it; "the latest decade, to December
2026". CARE: no instructions (the closing is habits as gerunds and questions); stopping is not selling; no shaming; the gap
studies in one breath; costs: "cut in April 2026", "about one point", dated 2021-22.
Chronology lint: after take 1, 4-digit years in `text` only move forward: II none (the 2008 unit path is dated ON SCREEN), III
none, IV 1999, 2000, 2008, 2010, 2020, 2020, 2021, V 2021(-22), 2024, 2026, 2026, VI 2026, 2026 (the 2020-21 dip in SIP money and
the real 20-year path are dated ON SCREEN only).
Hero / typed are written by heroes43.py (run it after this, then make_beats.py).
"""
import json
import pathlib
import re
import sys

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L043_sip_explained/script.json")
SIP_SP = "S-I-P"            # the pronunciation test's choice (see STATE.md "The voice")
SIPS_SP = "S-I-Ps"
NAV_SP = "N-A-V"
SEBI_SP = "SEBI"
AMFI_SP = "AMFI"


def sp(s):
    return (s.replace("{SIPs}", SIPS_SP).replace("{SIP}", SIP_SP).replace("{NAV}", NAV_SP).replace("{SEBI}", SEBI_SP)
            .replace("{AMFI}", AMFI_SP))


T = [
 ("T1_hook_machine", [   # HOOK + I · THE MACHINE (stage 1)
  ("₹10,000 a month into the Nifty 50, India's top-50 index, for exactly ten years.",
   "Ten thousand rupees a month into the Nifty fifty, India's top-fifty index, for exactly ten years.", 0.35),
  ("One saver started in October 2000 and ended with about ₹40.8 lakh.",
   "One saver started in October two thousand and ended with about forty point eight lakh rupees.", 0.35),
  ("Another started in April 2010 and ended with about ₹15.2 lakh.",
   "Another started in April twenty ten and ended with about fifteen point two lakh rupees.", 0.40),
  ("Both put in ₹12 lakh.",
   "Both put in twelve lakh rupees.", 0.45),
  ("Same amount. Same index. Ten years each. Almost three times the money.",
   "Same amount. Same index. Ten years each. Almost three times the money.", 0.50),
  ("These are past results of the index itself: not any fund, and before fees or tax.",
   "These are past results of the index itself: not any fund, and before fees or tax.", 0.40),
  ("They show how a systematic investment plan, or SIP, really works.",
   "They show how a systematic investment plan, or {SIP}, really works.", 0.55),
  ("So what did the second saver do wrong? Nothing. The answer is in the dates.",
   "So what did the second saver do wrong? Nothing. The answer is in the dates.", 0.45),
  ("SIPs are said to average out the market. They do, but not the way most people think.",
   "{SIPs} are said to average out the market. They do, but not the way most people think.", 0.40),
  ("And one cost compounds just as surely as the returns.",
   "And one cost compounds just as surely as the returns.", 0.70),
  ("First, the machine itself.",
   "First, the machine itself.", 0.45),
  ("The mutual-fund industry body, AMFI, defines an SIP as a fixed amount, invested at fixed intervals.",
   "The mutual-fund industry body, {AMFI}, defines an {SIP} as a fixed amount, invested at fixed intervals.", 0.35),
  ("Say once a month, from as little as ₹500.",
   "Say once a month, from as little as five hundred rupees.", 0.45),
  ("Each instalment buys units at that day's NAV: the net asset value.",
   "Each instalment buys units at that day's {NAV}: the net asset value.", 0.40),
  ("SEBI's rules make the fund company work it out every day: net assets, divided by units outstanding.",
   "{SEBI}'s rules make the fund company work it out every day: net assets, divided by units outstanding.", 0.45),
  ("In an equity fund, money that reaches the scheme's account by 3 pm gets that day's closing NAV.",
   "In an equity fund, money that reaches the scheme's account by three in the afternoon gets that day's closing {NAV}.", 0.45),
  ("So the same ₹10,000 buys more units on a cheap day, and fewer on a dear one.",
   "So the same ten thousand rupees buys more units on a cheap day, and fewer on a dear one.", 0.55),
  ("Where does the money sit? Under SEBI's rules, in force since April 2026, a mutual fund is a trust.",
   "Where does the money sit? Under {SEBI}'s rules, in force since April twenty twenty-six, a mutual fund is a trust.", 0.40),
  ("A trustee company holds its property in trust for the unit holders.",
   "A trustee company holds its property in trust for the unit holders.", 0.35),
  ("An asset management company, appointed by the trustee, runs the money.",
   "An asset management company, appointed by the trustee, runs the money.", 0.35),
  ("And a custodian keeps the assets safe.",
   "And a custodian keeps the assets safe.", 0.60),
  ("In November 2026, by AMFI data released on 10 December 2026, SIPs brought in ₹31,965 crore.",
   "In November twenty twenty-six, by {AMFI} data released on the tenth of December, twenty twenty-six, {SIPs} brought in thirty-one thousand, nine hundred and sixty-five crore rupees.", 0.40),
  ("That came from about 9.99 crore accounts: roughly ₹3,200 each.",
   "That came from about nine point nine nine crore accounts: roughly three thousand, two hundred rupees each.", 0.55),
  ("So what happens to all those units when prices swing?",
   "So what happens to all those units when prices swing?", 2.80),
 ]),
 ("T2_averaging", [   # II · AVERAGING, HONESTLY (stage 2)
  ("Take five months, ₹10,000 each, with the NAV at ₹10, ₹12, ₹15, ₹20 and ₹25.",
   "Take five months, ten thousand rupees each, with the {NAV} at ten, twelve, fifteen, twenty and twenty-five rupees.", 0.40),
  ("At ₹10, the money buys 1,000 units. At ₹25, just 400.",
   "At ten rupees, the money buys a thousand units. At twenty-five, just four hundred.", 0.40),
  ("In all, ₹50,000 buys 3,400 units.",
   "In all, fifty thousand rupees buys three thousand, four hundred units.", 0.40),
  ("So a unit cost ₹14.71 on average, while the average price was ₹16.40.",
   "So a unit cost fourteen point seven one rupees on average, while the average price was sixteen point four.", 0.45),
  ("That is rupee-cost averaging: more units when they are cheap.",
   "That is rupee cost averaging: more units when they are cheap.", 0.55),
  ("Then run the same five prices backwards, from ₹25 down to ₹10.",
   "Then run the same five prices backwards, from twenty-five rupees down to ten.", 0.40),
  ("Again 3,400 units, at the same average cost.",
   "Again three thousand, four hundred units, at the same average cost.", 0.40),
  ("But at ₹10 a unit, they are worth ₹34,000, for ₹50,000 put in.",
   "But at ten rupees a unit, they are worth thirty-four thousand rupees, for fifty thousand put in.", 0.45),
  ("Averaging sets what a unit costs. The price on the day you value or sell sets the result.",
   "Averaging sets what a unit costs. The price on the day you value or sell sets the result.", 0.60),
  ("On the real index, rescaled to ₹10 near a market top, the first instalment bought 1,000 units.",
   "On the real index, rescaled to ten rupees near a market top, the first instalment bought a thousand units.", 0.40),
  ("Eleven months later, after a crash, the same amount bought about 2,270.",
   "Eleven months later, after a crash, the same amount bought about two thousand, two hundred and seventy.", 0.55),
  ("Does spreading money out beat putting it all in at once?",
   "Does spreading money out beat putting it all in at once?", 0.40),
  ("With the money already in hand, investing all at once did better in about 7 of 10 past 12-month windows.",
   "With the money already in hand, investing all at once did better in about seven of ten past twelve-month windows.", 0.40),
  ("A US regulator's investor guide warns that spreading out often brings lower returns.",
   "A US regulator's investor guide warns that spreading out often brings lower returns.", 0.40),
  ("But for money invested as it is earned, like a monthly salary, that comparison does not apply.",
   "But for money invested as it is earned, like a monthly salary, that comparison does not apply.", 0.55),
  ("If the timing of each rupee matters this much, what does time itself do?",
   "If the timing of each rupee matters this much, what does time itself do?", 2.80),
 ]),
 ("T3_time", [   # III · THE MATHS OF TIME (stage 2)
  ("Assume, for illustration only, a steady 10% a year, by the industry body's calculator method.",
   "Assume, for illustration only, a steady ten percent a year, by the industry body's calculator method.", 0.40),
  ("Ten years of ₹10,000 a month: ₹12 lakh in, about ₹20.7 lakh at the end.",
   "Ten years of ten thousand a month: twelve lakh in, about twenty point seven lakh at the end.", 0.40),
  ("Twenty years: about ₹76.6 lakh.",
   "Twenty years: about seventy-six point six lakh.", 0.40),
  ("Thirty years: about ₹2.28 crore. Three times the years, eleven times the money.",
   "Thirty years: about two point two eight crore. Three times the years, eleven times the money.", 0.45),
  ("The last ten years add more than the first twenty did, because growth earns growth.",
   "The last ten years add more than the first twenty did, because growth earns growth.", 0.60),
  ("Start at 30 and stop at 60: that is the ₹2.28 crore.",
   "Start at thirty and stop at sixty: that is the two point two eight crore.", 0.40),
  ("Start at 35 instead: about ₹1.34 crore. Start at 40: about ₹76.6 lakh.",
   "Start at thirty-five instead: about one point three four crore. Start at forty: about seventy-six point six lakh.", 0.40),
  ("Catching up from 40 would take nearly ₹30,000 a month.",
   "Catching up from forty would take nearly thirty thousand rupees a month.", 0.55),
  ("Or raise the ₹10,000 by 5% every year.",
   "Or raise the ten thousand by five percent every year.", 0.40),
  ("Over twenty years, about ₹39.7 lakh goes in, and it grows to about ₹1.08 crore.",
   "Over twenty years, about thirty-nine point seven lakh goes in, and it grows to about one point zero eight crore.", 0.55),
  ("At 8% or 12% instead, every one of these numbers moves.",
   "At eight or twelve percent instead, every one of these numbers moves.", 0.40),
  ("The calculator page itself says it plainly: mutual funds do not have a fixed rate of return.",
   "The calculator page itself says it plainly: mutual funds do not have a fixed rate of return.", 0.55),
  ("So nobody gets a steady rate. What did real years do?",
   "So nobody gets a steady rate. What did real years do?", 2.80),
 ]),
 ("T4_history", [   # IV · REAL HISTORY (stage 3)
  ("Take every ten-year run of monthly instalments since July 1999. There are 211 of them.",
   "Take every ten-year run of monthly instalments since July nineteen ninety-nine. There are two hundred and eleven of them.", 0.40),
  ("Not one lost money. The middle one made 13.5% a year.",
   "Not one lost money. The middle one made thirteen point five percent a year.", 0.40),
  ("But five made less than 8%, and the dates decided which.",
   "But five made less than eight percent, and the dates decided which.", 0.55),
  ("The best began in October 2000, after a fall, and rode a boom: 23.2% a year.",
   "The best began in October two thousand, after a fall, and rode a boom: twenty-three point two percent a year.", 0.45),
  ("Even a start in January 2008, near the peak, turned ₹1 lakh into about ₹62,000 after ten instalments.",
   "Even a start in January two thousand eight, near the peak, turned one lakh rupees into about sixty-two thousand after ten instalments.", 0.40),
  ("After two years, it was up 31%. Over ten years, 12.7% a year.",
   "After two years, it was up thirty-one percent. Over ten years, twelve point seven percent a year.", 0.55),
  ("The worst began in April 2010 and ended in March 2020, inside a crash.",
   "The worst began in April twenty ten and ended in March twenty twenty, inside a crash.", 0.40),
  ("From 14 January to 23 March 2020, the index fell 38%.",
   "From the fourteenth of January to the twenty-third of March twenty twenty, the index fell thirty-eight percent.", 0.40),
  ("Its 4.6% a year did not keep up with prices, which rose about 5.9% a year.",
   "Its four point six percent a year did not keep up with prices, which rose about five point nine percent a year.", 0.45),
  ("That saver did nothing wrong. The last month did it.",
   "That saver did nothing wrong. The last month did it.", 0.55),
  ("Twelve more instalments, to March 2021, and it was worth ₹27.8 lakh, for ₹13.2 lakh put in.",
   "Twelve more instalments, to March twenty twenty-one, and it was worth twenty-seven point eight lakh, for thirteen point two lakh put in.", 0.45),
  ("And over five years, one window did lose money, ending in the same crash.",
   "And over five years, one window did lose money, ending in the same crash.", 0.55),
  ("But these are index figures. A real fund takes its costs first.",
   "But these are index figures. A real fund takes its costs first.", 2.80),
 ]),
 ("T5_costs_tax", [   # V · COSTS AND TAX (stage 3)
  ("SEBI caps what an equity fund may charge as its base expense ratio.",
   "{SEBI} caps what an equity fund may charge as its base expense ratio.", 0.40),
  ("Up to 2.10% a year on its first ₹500 crore of assets, falling in steps to 0.95% above ₹50,000 crore.",
   "Up to two point one percent a year on its first five hundred crore of assets, falling in steps to zero point nine five percent above fifty thousand crore.", 0.40),
  ("Brokerage, transaction costs and levies come on top, and an exit load can take up to 3%.",
   "Brokerage, transaction costs and levies come on top, and an exit load can take up to three percent.", 0.55),
  ("Direct plans pay no distributor commission, so they cost less.",
   "Direct plans pay no distributor commission, so they cost less.", 0.40),
  ("In SEBI's data for 2021-22, regular plans of equity funds cost about one point more a year.",
   "In {SEBI}'s data for twenty twenty-one to twenty-two, regular plans of equity funds cost about one point more a year.", 0.55),
  ("Over twenty years, at an assumed 10% against 9%, that is ₹76.6 lakh against ₹67.3 lakh.",
   "Over twenty years, at an assumed ten percent against nine, that is seventy-six point six lakh against sixty-seven point three.", 0.45),
  ("On the real index over twenty years, one point more cost about ₹9.7 lakh.",
   "On the real index over twenty years, one point more cost about nine point seven lakh rupees.", 0.60),
  ("Tax is dated too: rates in place since 23 July 2024, under the tax law in force in December 2026.",
   "Tax is dated too: rates in place since the twenty-third of July twenty twenty-four, under the tax law in force in December twenty twenty-six.", 0.40),
  ("Gains on units held up to twelve months: 20%. Held longer: 12.5% on gains above ₹1.25 lakh a year.",
   "Gains on units held up to twelve months: twenty percent. Held longer: twelve point five percent on gains above one point two five lakh a year.", 0.45),
  ("Rules change: the cost caps were cut in April 2026, and a Union Budget can change the tax.",
   "Rules change: the cost caps were cut in April twenty twenty-six, and a Union Budget can change the tax.", 0.55),
  ("The maths and the costs can be worked out. The hardest part is the investor.",
   "The maths and the costs can be worked out. The hardest part is the investor.", 2.80),
 ]),
 ("T6_staying_power", [   # VI · STAYING POWER (stage 4) + the FINALE (lines 93-95)
  ("The latest decade, to December 2026, made 11.8% a year, with falls along the way.",
   "The latest decade, to December twenty twenty-six, made eleven point eight percent a year, with falls along the way.", 0.45),
  ("In AMFI's yearly table, SIP money fell just once: in the year the index jumped 72.5%.",
   "In {AMFI}'s yearly table, {SIP} money fell just once: in the year the index jumped seventy-two point five percent.", 0.45),
  ("In October 2026, after a September fall, 59.12 lakh SIPs were discontinued or completed, against 50.68 lakh new.",
   "In October twenty twenty-six, after a September fall, fifty-nine point one two lakh {SIPs} were discontinued or completed, against fifty point six eight lakh new.", 0.40),
  ("The count treats three failed monthly instalments in a row as a stop, and includes plans that simply ran their course.",
   "The count treats three failed monthly instalments in a row as a stop, and includes plans that simply ran their course.", 0.40),
  ("The data gives no reasons. People stop for many, from a lost job to a finished plan.",
   "The data gives no reasons. People stop for many, from a lost job to a finished plan.", 0.45),
  ("And stopping is not selling: the units already bought stay invested.",
   "And stopping is not selling: the units already bought stay invested.", 0.40),
  ("A loss or a gain is locked in only when units are sold.",
   "A loss or a gain is locked in only when units are sold.", 0.60),
  ("How much does bad timing cost? In US data, Morningstar puts the gap at 1.2 points a year.",
   "How much does bad timing cost? In US data, Morningstar puts the gap at one point two points a year.", 0.40),
  ("A 2026 study in the Financial Analysts Journal puts it nearer 0.1. The size is disputed.",
   "A twenty twenty-six study in the Financial Analysts Journal puts it nearer zero point one. The size is disputed.", 0.60),
  ("So, not advice: habits and questions.",
   "So, not advice: habits and questions.", 0.45),
  ("Knowing that an SIP buys units, not returns.",
   "Knowing that an {SIP} buys units, not returns.", 0.40),
  ("Reading the assumed rate behind every illustration.",
   "Reading the assumed rate behind every illustration.", 0.40),
  ("Asking what a plan costs each year, and how its gains are taxed.",
   "Asking what a plan costs each year, and how its gains are taxed.", 0.40),
  ("Deciding in advance what a fall would mean for you.",
   "Deciding in advance what a fall would mean for you.", 0.40),
  ("Checking whether a planned stop is a stop, or a sale.",
   "Checking whether a planned stop is a stop, or a sale.", 0.40),
  ("And asking of any number: which dates?",
   "And asking of any number: which dates?", 3.00),
  ("The same ₹10,000 a month, the same index: ₹40.8 lakh, or ₹15.2 lakh.",
   "The same ten thousand rupees a month, the same index: forty point eight lakh, or fifteen point two.", 0.45),
  ("Behind them stand 211 ten-year runs, each with its own dates.",
   "Behind them stand two hundred and eleven ten-year runs, each with its own dates.", 0.50),
  ("One decade never described all of them.",
   "One decade never described all of them.", 0.60),
 ]),
]

takes, i = [], 0
old = {}
if OUT.exists():
    for t in json.loads(OUT.read_text())["takes"]:
        for l in t["lines"]:
            old[l["id"]] = l
for name, lines in T:
    out = []
    for text, spoken, gap in lines:
        i += 1
        l = dict(id=i, text=text, spoken=sp(spoken), hero=old.get(i, {}).get("hero", "PLAN"), typed=old.get(i, {}).get("typed", ""),
                 gap_after=gap)
        out.append(l)
    takes.append(dict(take=name, lines=out))
doc = dict(title="How Does SIP Work? ₹10,000 a Month: ₹15 Lakh or ₹41 Lakh", takes=takes,
           fact_notes=json.loads(OUT.read_text()).get("fact_notes", []) if OUT.exists() else [])
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")


def nwords(s):
    return len(s.split())


words = [nwords(l["spoken"]) for t in takes for l in t["lines"]]
print(OUT, f"{i} lines, {sum(words)} spoken words")
for t in takes:
    print(f"  {t['take']:24s} lines {t['lines'][0]['id']:3d}-{t['lines'][-1]['id']:3d}  "
          f"{sum(nwords(l['spoken']) for l in t['lines'])} words, longest text {max(len(l['text'].split()) for l in t['lines'])}")
st = {1: (1, 24), 2: (25, 53), 3: (54, 77), 4: (78, 96)}
allines = {l["id"]: l for t in takes for l in t["lines"]}
for s, (a, b) in st.items():
    print(f"  stage {s}: lines {a}-{b}: {sum(nwords(allines[k]['spoken']) for k in range(a, b + 1))} words")
bad = [l["id"] for t in takes for l in t["lines"] if re.search(r"\d", l["spoken"])]
assert not bad, bad
ban = re.compile(r"\b(today|now|currently|this year|this month|right now|XIRR|we|our|dollars?)\b", re.I)
for t in takes:
    for l in t["lines"]:
        m = ban.findall(l["spoken"])
        if m:
            print("  CHECK", l["id"], m, l["spoken"][:70])
