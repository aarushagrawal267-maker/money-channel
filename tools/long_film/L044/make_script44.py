"""L044_nirma: write script.json's text / spoken / gap_after (stage 1). Do NOT re-run once the voice is frozen.

Facts ONLY from pipeline/specs/L044_nirma_research.py (asserted in facts.py). Numbers as words in `spoken`, Indian style
(lakh / crore), one style through the film ("three rupees fifty paise", "twelve thousand and five crore rupees", "two thousand
five hundred and twenty crore rupees"). Years: "nineteen sixty-nine", "two thousand seven", "twenty twelve", "twenty twenty-six".
VOICE RULES (research CARE / VOICE): "L-A-B, linear alkyl benzene" once, then "L-A-B"; "soda ash, or sodium carbonate" explained
once; INSEAD, Poornima, Trikampura, Saurashtra, Alivus are never said (screen only).
TIME_SENSITIVE: never "today / now / currently / this year / latest" about a figure, price, capacity or rule; every results figure
is dated in the voice ("in the year to March 2026", "the annual report of 28 May 2026", "July to September 2026", "as of the
November 2026 results"); the demerger "proposed in April 2026 ... withdrew it in August 2026"; Nuvoco "27 million tonnes a year
in the year to March 2026"; the ₹93 kilo "reported in November 2026"; the founder's age is never stated.
CARE: the price BY SOURCE (₹3 / ₹3.50) said once, in the hook; ₹13 = "the cheapest brand"; Surf named as the leader without its
own price; process wording: the 1978 BIS grade and the 1981 court case side by side (never "invented / used dry mixing"); the
excise case is a court-upheld exemption; Wheel "in the 1980s" (HUL's words); every "cheaper because" line attributed; many hands;
no hero words; no politics; no share talk (listing / delisting as dates only).
Chronology lint (make_beats: any 4-digit 1000-2099 number in `text` is a year; take 1 is exempt): II 1978, 1980, 1981; III none
(the 1997 / c.2001 shares are dated ON SCREEN, voice "by the late 1990s", "a few years later"); IV 1987, 1990, 1994, 1997, 1997,
2005; V 2007, 2012, 2014, 2016, 2021, 2024, 2026, 2026; VI 2026 only (the IISc report's March 2017 date is ON SCREEN only).
Hero / typed are written by heroes44.py (run it after this, then make_beats.py).
"""
import json
import pathlib
import re
import sys

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L044_nirma/script.json")
TITLE = "Nirma Success Story: From a Bicycle to Soda Ash and Cement"
LAB_SP = "L-A-B"          # the pronunciation test's choice (see STATE.md "The voice")
KB_SP = "Kursunbhai"     # the name test: "Kursunbhai" is heard "Kursumbhai" (medium), "Karsanbhai" "Carson Bai"


def sp(s):
    return s.replace("{LAB}", LAB_SP).replace("{KB}", KB_SP)


T = [
 ("T1_hook_market", [   # HOOK + I · A PREMIUM-ONLY MARKET (stage 1)
  ("In 1969, a washing powder made at home was sold door to door in Ahmedabad for about ₹3 a kilo.",
   "In nineteen sixty-nine, a washing powder made at home was sold door to door in Ahmedabad for about three rupees a kilo.", 0.35),
  ("Some accounts say ₹3.50.",
   "Some accounts say three and a half rupees.", 0.35),     # re-voiced: "fifty paise" was heard "50 pays / 50 pes" by both models
  ("The cheapest brand on the market cost ₹13.",
   "The cheapest brand on the market cost thirteen rupees.", 0.40),
  ("Roughly a quarter of the price.",
   "Roughly a quarter of the price.", 0.30),
  ("How do you sell that cheap, and stay in business?",
   "How do you sell that cheap, and stay in business?", 0.55),
  ("Adjusted with the World Bank's consumer price index for India, that kilo comes to about ₹160 to ₹186 in 2025 rupees.",
   "Adjusted with the World Bank's consumer price index for India, that kilo comes to about one hundred and sixty to one hundred and eighty-six rupees, in the rupees of twenty twenty-five.", 0.40),
  ("In November 2026, a kilo of mass-market powder was reported at ₹93.",
   "In November twenty twenty-six, a kilo of mass-market powder was reported at ninety-three rupees.", 0.40),
  ("So in real terms, the cheap kilo of 1969 cost nearly twice as much.",
   "So in real terms, the cheap kilo of nineteen sixty-nine cost nearly twice as much.", 0.35),
  ("Different products, and fifty-seven years apart.",
   "Different products, and fifty-seven years apart.", 0.60),
  ("The price was not the trick. The cost was.",
   "The price was not the trick. The cost was.", 0.45),
  ("The giant it faced had every advantage. Its answer came from the challenger's own playbook.",
   "The giant it faced had every advantage. Its answer came from the challenger's own playbook.", 0.40),
  ("Then a washing-powder maker ended up with a soda ash works in a California desert. Why?",
   "Then a washing-powder maker ended up with a soda ash works in a California desert. Why?", 0.40),
  ("And did cheap win in the end?",
   "And did cheap win in the end?", 0.60),
  ("First, the market it walked into.",
   "First, the market it walked into.", 0.45),
  ("Hindustan Lever, Unilever's Indian arm, launched Surf in 1959.",
   "Hindustan Lever, Unilever's Indian arm, launched Surf in nineteen fifty-nine.", 0.40),
  ("Nirma's own history says that in the 1960s and 70s, the market had only a premium segment.",
   "Nirma's own history says that in the nineteen sixties and seventies, the market had only a premium segment.", 0.35),
  ("Very few players, it says, and dominated by multinationals.",
   "Very few players, it says, and dominated by multinationals.", 0.45),
  ("India's first standard for detergent powder, in 1968, covered mainly spray-dried powder from large-scale makers.",
   "India's first standard for detergent powder, in nineteen sixty-eight, covered mainly spray-dried powder from large-scale makers.", 0.35),
  ("That meant big plants, with tall spray towers.",
   "That meant big plants, with tall spray towers.", 0.45),
  ("From 1968 to 1974, Hindustan Lever's own chronology records an informal price control on soap.",
   "From nineteen sixty-eight to nineteen seventy-four, Hindustan Lever's own chronology records an informal price control on soap.", 0.40),
  ("A Darden School case series from 2004 calls the buyers Nirma went on to reach a previously ignored market segment.",
   "A Darden School case series from two thousand four calls the buyers Nirma went on to reach a previously ignored market segment.", 0.45),
  ("In 1969, a chemistry graduate in a Gujarat government job began mixing his own.",
   "In nineteen sixty-nine, a chemistry graduate in a Gujarat government job began mixing his own.", 2.80),
 ]),
 ("T2_cheap_by_design", [   # II · CHEAP BY DESIGN (stage 2)
  ("His name was Karsanbhai Patel. He worked in the state's Department of Mining and Geology.",
   "His name was {KB} Patel. He worked in the state's Department of Mining and Geology.", 0.40),
  ("As Business Today tells it, he sold 15 to 20 packets a day from his bicycle, on the way to work.",
   "As Business Today tells it, he sold fifteen to twenty packets a day from his bicycle, on the way to work.", 0.40),
  ("Each packet, The Better India reports, came with a money-back guarantee.",
   "Each packet, The Better India reports, came with a money-back guarantee.", 0.50),
  ("How was it so cheap? Nirma's own answer: an indigenous process, packaging and low-profiled marketing.",
   "How was it so cheap? Nirma's own answer: an indigenous process, packaging and low-profiled marketing.", 0.45),
  ("Two business writers, Prahalad and Hart, credited a new formulation and a low-cost manufacturing process.",
   "Two business writers, Prahalad and Hart, credited a new formulation and a low-cost manufacturing process.", 0.45),
  ("The pack: plain plastic pouches, as Outlook magazine described them.",
   "The pack: plain plastic pouches, as Outlook magazine described them.", 0.40),
  ("The selling: an ad agency gave it a jingle, first aired in the late 1970s: Washing powder Nirma.",
   "The selling: an ad agency gave it a jingle, first aired in the late nineteen seventies: Washing powder Nirma.", 0.45),
  ("The process: in 1978, India's standard added a separate grade for dry-mixed powder, beside spray-dried.",
   "The process: in nineteen seventy-eight, India's standard added a separate grade for dry-mixed powder, beside spray-dried.", 0.40),
  ("And in 1981, the Gujarat High Court accepted that powder made without powered machinery was exempt from excise duty.",
   "And in nineteen eighty-one, the Gujarat High Court accepted that powder made without powered machinery was exempt from excise duty.", 0.40),
  ("The case was brought by Nirma Chemical Works and others: a legal exemption, upheld in court, under the rules of the day.",
   "The case was brought by Nirma Chemical Works and others: a legal exemption, upheld in court, under the rules of the day.", 0.45),
  ("Many hands built it: the workers who mixed and packed, and the shopkeepers who stocked a plain pouch.",
   "Many hands built it: the workers who mixed and packed, and the shopkeepers who stocked a plain pouch.", 0.55),
  ("By the 1980s, the giant had noticed.",
   "By the nineteen eighties, the giant had noticed.", 2.80),
 ]),
 ("T3_giants_answer", [   # III · THE GIANT'S ANSWER (stage 2)
  ("A business-school case study says Nirma overtook the long-time market leader, Hindustan Lever.",
   "A business-school case study says Nirma overtook the long-time market leader, Hindustan Lever.", 0.40),
  ("In Prahalad and Hart's account, Lever, in typical multinational fashion, initially dismissed Nirma's strategy.",
   "In Prahalad and Hart's account, Lever, in typical multinational fashion, initially dismissed Nirma's strategy.", 0.45),
  ("A Darden School case series tells of a Lever project code-named STING.",
   "A Darden School case series tells of a Lever project code-named sting.", 0.40),
  ("Then, in the 1980s, by its own account, Hindustan Lever launched Wheel.",
   "Then, in the nineteen eighties, by its own account, Hindustan Lever launched Wheel.", 0.40),
  ("Wheel was made for washing in rivers and public water, with less oil to water in the mix.",
   "Wheel was made for washing in rivers and public water, with less oil to water in the mix.", 0.40),
  ("Its production and distribution were decentralised.",
   "Its production and distribution were decentralised.", 0.30),
  ("And Lever's teams changed the cost structure of the detergent business to reach a low price.",
   "And Lever's teams changed the cost structure of the detergent business to reach a low price.", 0.45),
  ("The giant did not just cut a price. It rebuilt its costs.",
   "The giant did not just cut a price. It rebuilt its costs.", 0.55),
  ("By the late 1990s, Outlook put Nirma at 40 percent of detergents and washing powder.",
   "By the late nineteen nineties, Outlook put Nirma at forty percent of detergents and washing powder.", 0.40),
  ("A few years later, Prahalad and Hart cited 38 percent each.",
   "A few years later, Prahalad and Hart cited thirty-eight percent each.", 0.40),
  ("Different measures, and only two dated snapshots. But the gap had closed.",
   "Different measures, and only two dated snapshots. But the gap had closed.", 0.50),
  ("Wheel lasted: Hindustan Unilever's website says it is trusted by over 167 million Indian households.",
   "Wheel lasted: Hindustan Unilever's website says it is trusted by over one hundred and sixty-seven million Indian households.", 0.55),
  ("Nirma's answer to the answer was to make its own ingredients.",
   "Nirma's answer to the answer was to make its own ingredients.", 2.80),
 ]),
 ("T4_ingredients", [   # IV · MAKING THE INGREDIENTS (stage 3)
  ("First the range grew: a detergent cake in 1987, and bathing soap by 1990, Nirma's timeline says.",
   "First the range grew: a detergent cake in nineteen eighty-seven, and bathing soap by nineteen ninety, Nirma's timeline says.", 0.40),
  ("In April 1994, Nirma's shares were listed on the stock exchange.",
   "In April nineteen ninety-four, Nirma's shares were listed on the stock exchange.", 0.40),
  ("By 1997, Outlook reported, it sold over seven lakh tonnes of detergent a year.",
   "By nineteen ninety-seven, Outlook reported, it sold over seven lakh tonnes of detergent a year.", 0.40),
  ("That year, Karsanbhai Patel told the magazine: I had backward integration in mind from day one.",
   "That year, {KB} Patel told the magazine: I had backward integration in mind from day one.", 0.45),
  ("Backward integration means making your own raw materials.",
   "Backward integration means making your own raw materials.", 0.35),
  ("Two of them were LAB, linear alkyl benzene, and soda ash, or sodium carbonate.",
   "Two of them were {LAB}, linear alkyl benzene, and soda ash, or sodium carbonate.", 0.40),
  ("In 1997, its engineers set up an LAB plant at Alindra in eighteen months.",
   "In nineteen ninety-seven, its engineers set up an {LAB} plant at Alindra in eighteen months.", 0.35),
  ("And at Kalatalav, a soda ash works with its own salt pans.",
   "And at Kalatalav, a soda ash works with its own salt pans.", 0.35),
  ("Soda ash is made from salt and limestone.",
   "Soda ash is made from salt and limestone.", 0.45),
  ("In 2005, it bought a soda ash maker at Porbandar.",
   "In two thousand five, it bought a soda ash maker at Porbandar.", 0.40),
  ("At first, Nirma says, the plants supplied its own powder. Later they sold to others, including its competitors.",
   "At first, Nirma says, the plants supplied its own powder. Later they sold to others, including its competitors.", 0.45),
  ("The company's website gives its soda ash capacity as 4,000 tonnes a day.",
   "The company's website gives its soda ash capacity as four thousand tonnes a day.", 0.45),
  ("Then it went looking for soda ash abroad, and for something bigger than soap.",
   "Then it went looking for soda ash abroad, and for something bigger than soap.", 2.80),
 ]),
 ("T5_two_countries", [   # V · TWO COUNTRIES AND CEMENT (stage 3)
  ("In December 2007, it bought Searles Valley Minerals, in California.",
   "In December two thousand seven, it bought Searles Valley Minerals, in California.", 0.35),
  ("Natural soda ash and boron, three plants and a thirty-mile railway. The price was not disclosed.",
   "Natural soda ash and boron, three plants and a thirty-mile railway. The price was not disclosed.", 0.45),
  ("In March 2012, Nirma's shares were delisted. It was a private company again.",
   "In March twenty twelve, Nirma's shares were delisted. It was a private company again.", 0.45),
  ("In 2014 came its first cement plant, at Nimbol: 2.3 million tonnes a year.",
   "In twenty fourteen came its first cement plant, at Nimbol: two point three million tonnes a year.", 0.40),
  ("In 2016, it agreed to buy Lafarge's Indian cement business, about 11 million tonnes a year.",
   "In twenty sixteen, it agreed to buy Lafarge's Indian cement business, about eleven million tonnes a year.", 0.35),
  ("The enterprise value was about $1.4 billion: roughly ₹9,400 crore at that year's average rate.",
   "The enterprise value was about one point four billion dollars: roughly nine thousand four hundred crore rupees at that year's average rate.", 0.45),
  ("Renamed Nuvoco Vistas and held by the founder's own company, it was listed in August 2021.",
   "Renamed Nuvoco Vistas and held by the founder's own company, it was listed in August twenty twenty-one.", 0.40),
  ("In 2024, Nirma also bought control of a maker of pharmaceutical ingredients.",
   "In twenty twenty-four, Nirma also bought control of a maker of pharmaceutical ingredients.", 0.40),
  ("Nuvoco reported 27 million tonnes a year of cement capacity in the year to March 2026.",
   "Nuvoco reported twenty-seven million tonnes a year of cement capacity in the year to March twenty twenty-six.", 0.45),
  ("Then came Nirma's annual report of 28 May 2026.",
   "Then came Nirma's annual report of the twenty-eighth of May, twenty twenty-six.", 0.35),
  ("In the year to March 2026, the whole group's revenue was ₹12,005 crore.",
   "In the year to March twenty twenty-six, the whole group's revenue was twelve thousand and five crore rupees.", 0.40),
  ("The Indian company on its own made ₹7,091 crore.",
   "The Indian company on its own made seven thousand and ninety-one crore rupees.", 0.40),
  ("Soda ash brought in ₹2,520 crore. Soaps and detergents: ₹1,846 crore.",
   "Soda ash brought in two thousand five hundred and twenty crore rupees. Soaps and detergents: one thousand, eight hundred and forty-six crore rupees.", 0.50),
  ("The ingredient had overtaken the powder.",
   "The ingredient had overtaken the powder.", 0.60),
  ("So did cheap win?",
   "So did cheap win?", 2.80),
 ]),
 ("T6_what_cheap_costs", [   # VI · WHAT CHEAP COSTS (stage 4) + the FINALE (the last three lines)
  ("Not simply. The giant copied the model and caught up.",
   "Not simply. The giant copied the model and caught up.", 0.45),
  ("Nirma's annual report of May 2026 says its economy focus exposes it to competition from unorganised players.",
   "Nirma's annual report of May twenty twenty-six says its economy focus exposes it to competition from unorganised players.", 0.40),
  ("Cheap has cheaper rivals.",
   "Cheap has cheaper rivals.", 0.45),
  ("The American bet: in the year to March 2026, Nirma wrote down ₹533 crore on its US investment.",
   "The American bet: in the year to March twenty twenty-six, Nirma wrote down five hundred and thirty-three crore rupees on its US investment.", 0.35),
  ("That year, the US business turned over ₹2,371 crore, with a loss of ₹211 crore.",
   "That year, the US business turned over two thousand, three hundred and seventy-one crore rupees, with a loss of two hundred and eleven crore.", 0.40),
  ("In July to September 2026, it set aside ₹346 crore more, against a guarantee for its US subsidiary's loan.",
   "In July to September twenty twenty-six, it set aside three hundred and forty-six crore rupees more, against a guarantee for its US subsidiary's loan.", 0.40),
  ("The company's reasons: an earthquake, COVID, California's regulations, and trade uncertainty.",
   "The company's reasons: an earthquake, COVID, California's regulations, and trade uncertainty.", 0.35),
  ("That is the picture as of the November 2026 results.",
   "That is the picture as of the November twenty twenty-six results.", 0.45),
  ("Cheap powder has other costs: the Indian Institute of Science has urged cutting the phosphates that detergents add to lakes.",
   "Cheap powder has other costs: the Indian Institute of Science has urged cutting the phosphates that detergents add to lakes.", 0.45),
  ("In April 2026, Nirma's board proposed a demerger. In August 2026, it withdrew it.",
   "In April twenty twenty-six, Nirma's board proposed a demerger. In August twenty twenty-six, it withdrew it.", 0.35),
  ("Its reason, in its own words: a change in business priorities.",
   "Its reason, in its own words: a change in business priorities.", 0.60),
  ("So what can be taken from it? Not advice: four observations.",
   "So what can be taken from it? Not advice: four observations.", 0.40),
  ("A low price lasts only while the cost is low: the process, the pack, the route to the buyer.",
   "A low price lasts only while the cost is low: the process, the pack, the route to the buyer.", 0.45),
  ("A big rival can copy a price. Nirma's second defence was owning its raw materials.",
   "A big rival can copy a price. Nirma's second defence was owning its raw materials.", 0.45),
  ("The same integration that protects a company at home can lose money abroad.",
   "The same integration that protects a company at home can lose money abroad.", 0.45),
  ("And every famous number needs its source and its date, like the price of that first kilo.",
   "And every famous number needs its source and its date, like the price of that first kilo.", 3.00),
  ("Fifty-seven years after that first kilo, a mass-market kilo was reported at ₹93.",
   "Fifty-seven years after that first kilo, a mass-market kilo was reported at ninety-three rupees.", 0.45),
  ("And soda ash, the powder's own ingredient, outsold the powder.",
   "And soda ash, the powder's own ingredient, outsold the powder.", 0.60),
  ("Cheap was never only a price. It was a cost, kept low.",
   "Cheap was never only a price. It was a cost, kept low.", 0.0),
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
doc = dict(title=TITLE, takes=takes,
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
allines = {l["id"]: l for t in takes for l in t["lines"]}
ids = [t["lines"][0]["id"] for t in takes] + [i + 1]
st = {1: (ids[0], ids[1] - 1), 2: (ids[1], ids[3] - 1), 3: (ids[3], ids[5] - 1), 4: (ids[5], i)}
for s, (a, b) in st.items():
    print(f"  stage {s}: lines {a}-{b}: {sum(nwords(allines[k]['spoken']) for k in range(a, b + 1))} words")
bad = [l["id"] for t in takes for l in t["lines"] if re.search(r"\d", l["spoken"])]
assert not bad, bad
ban = re.compile(r"\b(today|now|currently|this year|this month|right now|latest|we|our|us|legend|visionary|rags|self-made|"
                 r"took on|daughter|Dr)\b", re.I)
for t in takes:
    for l in t["lines"]:
        m = [w for w in ban.findall(l["spoken"]) if w != "US"]
        if m:
            print("  CHECK", l["id"], m, l["spoken"][:70])
long_ = [(l["id"], len(l["text"].split())) for t in takes for l in t["lines"] if len(l["text"].split()) > 22]
assert not long_, long_
