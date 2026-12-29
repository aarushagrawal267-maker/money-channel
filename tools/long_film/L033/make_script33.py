"""Writes films/L033_nokia/script.json: text / spoken / gap_after of every line (hero / typed: a first PLAN, refined by
heroes33.py), fact_notes by notes33.py. Run ONCE before the voice; after the voice is frozen do NOT re-run."""
import json, pathlib, re
P = pathlib.Path("/home/user/money-channel/films/L033_nokia")
# (id, text, spoken, gap_after) per take; spoken=None means spoken == text
T = {}
T["T01_mill"] = [
 (1, "In 2007, Nokia's phone business made €7.58 billion of operating profit, in one year.",
     "In two thousand seven, Nokia's phone business made seven point five eight billion euros of operating profit, in one year.", 0.6),
 (2, "By the end of that year, four in every ten phones sold in the world were Nokias.", None, 0.6),
 (3, "In 2013, Microsoft agreed to buy that phone business, with a patent licence, for €5.44 billion.",
     "In twenty thirteen, Microsoft agreed to buy that phone business, with a patent licence, for five point four four billion euros.", 0.6),
 (4, "So one year of profit, in 2007, was more than the whole price, six years later.",
     "So one year of profit, in two thousand seven, was more than the whole price, six years later.", 1.0),
 (5, "How did the world's biggest phone maker lose the smartphone era that fast?", None, 0.7),
 (6, "One Nokia manager told researchers they knew the iPhone was coming about a year in advance.", None, 0.5),
 (7, "So why couldn't Nokia stop it?", None, 0.7),
 (8, "And why, today, does the company behind the iPhone pay Nokia?", None, 0.9),
 (9, "This is how a pulp mill on a Finnish river became a phone giant,", None, 0.3),
 (10, "how it fell, why the company survived, and what you can honestly take from it.", None, 1.2),
 (11, "It started in 1865, at the Tammerkoski rapids in Finland.",
      "It started in eighteen sixty-five, at the Tammerkoski rapids in Finland.", 0.45),
 (12, "A mining engineer, Fredrik Idestam, set up a wood pulp mill there.", None, 0.5),
 (13, "A few years later, he opened a second mill, on the Nokianvirta river.", None, 0.4),
 (14, "In 1871, the company took that river's name: Nokia.",
      "In eighteen seventy-one, the company took that river's name: Nokia.", 0.8),
 (15, "In 1967, Nokia merged with Finnish Rubber Works, makers of rubber boots and tyres,",
      "In nineteen sixty-seven, Nokia merged with Finnish Rubber Works, makers of rubber boots and tyres,", 0.3),
 (16, "and with Finnish Cable Works, makers of telephone and power cables.", None, 0.5),
 (17, "The new Nokia had five businesses: rubber, cable, forestry, electronics and power generation.", None, 0.7),
 (18, "In 1982, it made the world's first car phone for the Nordic NMT standard.",
      "In nineteen eighty-two, it made the world's first car phone for the Nordic N M T standard.", 0.6),
 (19, "On 1 July 1991, the first GSM call was made on a Nokia phone,",
      "On the first of July, nineteen ninety-one, the first G S M call was made on a Nokia phone,", 0.3),
 (20, "over a network that Nokia had built. Remember that network.", None, 0.9),
 (21, "Then it made its boldest choice: to sell almost everything else.", None, 2.8),
]
T["T02_selloff"] = [
 (22, "In the early 1990s, Nokia decided to make telecoms its core business.",
      "In the early nineteen nineties, Nokia decided to make telecoms its core business.", 0.45),
 (23, "Jorma Ollila, who had run its mobile phone unit, became chief executive in 1992.",
      "Jorma Ollila, who had run its mobile phone unit, became chief executive in nineteen ninety-two.", 0.6),
 (24, "One by one, the other businesses were sold: paper, computers, rubber, footwear,", None, 0.2),
 (25, "chemicals, power plants, cables, aluminium and televisions.", None, 0.5),
 (26, "By 1996, almost all of it was gone. Even the rubber boots.",
      "By nineteen ninety-six, almost all of it was gone. Even the rubber boots.", 0.8),
 (27, "In 1997, Nokia sold 19% of the world's mobile phones, by its own estimate.",
      "In nineteen ninety-seven, Nokia sold nineteen percent of the world's mobile phones, by its own estimate.", 0.45),
 (28, "By 1998, it was the world leader in mobile phones.",
      "By nineteen ninety-eight, it was the world leader in mobile phones.", 0.6),
 (29, "By 2000, its share was about 32%, and its yearly sales had more than tripled, to €30.4 billion.",
      "By two thousand, its share was about thirty-two percent, and its yearly sales had more than tripled, to thirty point four billion euros.", 0.6),
 (30, "In Finland, Nokia's share of the whole economy had quadrupled in five years, to about 4%.",
      "In Finland, Nokia's share of the whole economy had quadrupled in five years, to about four percent.", 0.4),
 (31, "Nokia had sold its past to pay for its future. One day, it would have to do that again.", None, 2.8),
]
T["T03_four"] = [
 (32, "In 2003, Nokia launched a simple phone with a torch built in.",
      "In two thousand three, Nokia launched a simple phone with a torch built in.", 0.45),
 (33, "Knowledge@Wharton called it \u201cthe first made-for-India phone.\u201d",
      "Knowledge at Wharton called it the first made-for-India phone.", 0.5),
 (34, "Guinness World Records calls it the biggest-selling mobile phone: more than 250 million shipped.",
      "Guinness World Records calls it the biggest-selling mobile phone: more than two hundred fifty million shipped.", 0.4),
 (35, "Its developers had a nickname for it: The Penny.", None, 0.8),
 (36, "In January 2006, Nokia's new factory at Sriperumbudur, near Chennai, started production.",
      "In January two thousand six, Nokia's new factory at Shree-perum-budur, near Chennai, started production.", 0.4),
 (37, "It had been built in 23 weeks.", "It had been built in twenty-three weeks.", 0.6),
 (38, "By 2007, Nokia had 58% of India's mobile phone market, Wharton reported.",
      "By two thousand seven, Nokia had fifty-eight percent of India's mobile phone market, Wharton reported.", 0.4),
 (39, "And the Chennai plant had made more than 25 million handsets.",
      "And the Chennai plant had made more than twenty-five million handsets.", 0.7),
 (40, "Worldwide that year, Nokia shipped 437 million phones, about 1.2 million a day.",
      "Worldwide that year, Nokia shipped four hundred thirty-seven million phones, about one point two million a day.", 0.45),
 (41, "It also sold about half of all the world's smartphones.", None, 0.6),
 (42, "That €7.58 billion profit came from €37.7 billion of sales: about one euro in every five.",
      "That seven point five eight billion euro profit came from thirty-seven point seven billion euros of sales: about one euro in every five.", 0.6),
 (43, "At the end of 2007, all of Nokia's shares together were worth about €100 billion.",
      "At the end of two thousand seven, all of Nokia's shares together were worth about a hundred billion euros.", 0.8),
 (44, "But that January, in San Francisco, Apple had announced a phone with no keyboard.", None, 2.8),
]
T["T04_fall"] = [
 (45, "In 2008, Nokia shipped more phones than ever: 468 million, about 15 every second.",
      "In two thousand eight, Nokia shipped more phones than ever: four hundred sixty-eight million, about fifteen every second.", 0.5),
 (46, "That October, the first Android phone went on sale in the US.", None, 0.7),
 (47, "It is often said that Nokia ignored touch screens. That is too simple.", None, 0.4),
 (48, "It had announced a touch-screen phone, with a pen, more than two years before the iPhone.", None, 0.4),
 (49, "But its first mass-market touch phone came in October 2008: about a year and a half late, researchers say.",
      "But its first mass-market touch phone came in October two thousand eight: about a year and a half late, researchers say.", 0.6),
 (50, "Its smartphone software, Symbian, ran 52% of the smartphones sold in 2008, and 38% in 2010.",
      "Its smartphone software, Symbian, ran fifty-two percent of the smartphones sold in two thousand eight, and thirty-eight percent in twenty ten.", 0.8),
 (51, "Why? In February 2011, its chief executive, Stephen Elop, wrote to staff.",
      "Why? In February twenty eleven, its chief executive, Stephen Elop, wrote to staff.", 0.4),
 (52, "\"The battle of devices has now become a war of ecosystems.\"", None, 0.5),
 (53, "And: \"We fell behind, we missed big trends, and we lost time.\"", None, 0.8),
 (54, "A study of Nokia, built on 76 interviews, found another explanation: fear.",
      "A study of Nokia, built on seventy-six interviews, found another explanation: fear.", 0.5),
 (55, "Top managers were afraid of the world outside and of missing quarterly targets, the researchers wrote.", None, 0.4),
 (56, "Short-term products won out, and bad news did not travel up.", None, 0.5),
 (57, "Keyboard phones still sold in such huge numbers, one manager said, that some questioned making touch phones at all.", None, 0.6),
 (58, "So the researchers argue it was not blindness, not complacency, and not weaker technology.", None, 0.8),
 (59, "In February 2011, Nokia chose Microsoft's Windows Phone for its smartphones.",
      "In February twenty eleven, Nokia chose Microsoft's Windows Phone for its smartphones.", 0.5),
 (60, "It announced about 4,000 job cuts that year; in 2012, plans for up to 10,000.",
      "It announced about four thousand job cuts that year; in twenty twelve, plans for up to ten thousand.", 0.5),
 (61, "By 2012, Nokia's share of all phones was down to 21%.",
      "By twenty twelve, Nokia's share of all phones was down to twenty-one percent.", 0.4),
 (62, "Its smartphone shipments had fallen by two-thirds in two years.", None, 0.4),
 (63, "The phone business lost €1.1 billion that year.",
      "The phone business lost one point one billion euros that year.", 0.4),
 (64, "And Nokia's share price had fallen 95% in under five years.",
      "And Nokia's share price had fallen ninety-five percent in under five years.", 0.8),
 (65, "By 2013, the question was who would buy the phones.",
      "By twenty thirteen, the question was who would buy the phones.", 2.8),
]
T["T05_sale"] = [
 (66, "First, in August 2013, Nokia bought Siemens' half of their networks business, for €1.7 billion.",
      "First, in August twenty thirteen, Nokia bought Siemens' half of their networks business, for one point seven billion euros.", 0.6),
 (67, "Then, in September, it agreed to sell its phone business to Microsoft:", None, 0.3),
 (68, "€3.79 billion for the business, and €1.65 billion for a ten-year patent licence.",
      "three point seven nine billion euros for the business, and one point six five billion euros for a ten-year patent licence.", 0.5),
 (69, "About 32,000 people were expected to move to Microsoft.",
      "About thirty-two thousand people were expected to move to Microsoft.", 0.6),
 (70, "Microsoft bought the phones, not Nokia. Nokia kept its networks and its patents.", None, 0.7),
 (71, "The deal closed in April 2014. The Chennai factory was not part of it.",
      "The deal closed in April twenty fourteen. The Chennai factory was not part of it.", 0.5),
 (72, "From 1 November 2014, Nokia suspended phone production there, after Microsoft ended its orders.",
      "From the first of November twenty fourteen, Nokia suspended phone production there, after Microsoft ended its orders.", 0.4),
 (73, "Its assets had been frozen in a tax dispute. Thousands of people had worked there.", None, 0.8),
 (74, "In 2014, Microsoft announced it would cut about 12,500 jobs from the former Nokia business.",
      "In twenty fourteen, Microsoft announced it would cut about twelve thousand five hundred jobs from the former Nokia business.", 0.4),
 (75, "In 2015, it took a $7.6 billion write-down on the phone business, and announced up to 7,800 more job cuts.",
      "In twenty fifteen, it took a seven point six billion dollar write-down on the phone business, and announced up to seven thousand eight hundred more job cuts.", 0.8),
 (76, "Nokia had sold the thing it was famous for. So what was left?", None, 2.8),
]
T["T06_left"] = [
 (77, "Remember the network behind that first GSM call? That was what Nokia kept.",
      "Remember the network behind that first G S M call? That was what Nokia kept.", 0.5),
 (78, "In 2015, it agreed to buy Alcatel-Lucent, for €15.6 billion in shares.",
      "In twenty fifteen, it agreed to buy Alcatel-Lucent, for fifteen point six billion euros in shares.", 0.4),
 (79, "With it came Bell Labs, where the transistor was invented.", None, 0.5),
 (80, "From 2016, phones with the Nokia name were made by another company, HMD, under licence.",
      "From twenty sixteen, phones with the Nokia name were made by another company, HMD, under licence.", 0.6),
 (81, "Nokia kept its patents: more than 26,000 patent families today.",
      "Nokia kept its patents: more than twenty-six thousand patent families today.", 0.4),
 (82, "More than 250 companies license them, including Apple.",
      "More than two hundred fifty companies license them, including Apple.", 0.4),
 (83, "So the company behind the iPhone pays Nokia to use its inventions.", None, 0.9),
 (84, "In 2025, Nokia's sales were €19.9 billion, and its networks support over 4.4 billion mobile subscriptions.",
      "In twenty twenty-five, Nokia's sales were nineteen point nine billion euros, and its networks support over four point four billion mobile subscriptions.", 0.5),
 (85, "It employs about 78,000 people. 18,300 of them are in India: nearly one in four.",
      "It employs about seventy-eight thousand people. Eighteen thousand three hundred of them are in India: nearly one in four.", 0.4),
 (86, "And its largest factory is in Chennai, making base stations for mobile networks.", None, 0.8),
 (87, "Nokia survived the way it had grown: by selling its past to pay for its future. Twice.", None, 1.0),
 (88, "So what can an ordinary person honestly take from this?", None, 0.6),
 (89, "First: a leader's numbers can hide a shift in what customers value.", None, 0.3),
 (90, "Second: hardware wins a product cycle. Software and ecosystems win a decade.", None, 0.6),
 (91, "Third: fear and short-term targets can stop bad news travelling up, in any company, or any family business.", None, 0.6),
 (92, "Fourth: a company is not its most famous product.", None, 0.6),
 (93, "And for investors: market share is not a moat.", None, 0.3),
 (94, "Selling four in ten phones did not protect its shareholders.", None, 0.8),
 (95, "But be careful with hindsight. The memo itself said: \"At that time, we thought we were making the right decisions;",
      "But be careful with hindsight. The memo itself said: At that time, we thought we were making the right decisions;", 0.2),
 (96, "but, with the benefit of hindsight, we now find ourselves years behind.\"",
       "but, with the benefit of hindsight, we now find ourselves years behind.", 0.6),
 (97, "And one famous story can't prove a rule. That is survivorship bias.", None, 0.5),
 (98, "Past results don't predict future returns, and nothing here is a recommendation.", None, 3.6),
 (99, "One year of phone profit had been worth more than the whole price.", None, 0.5),
 (100, "But Nokia was never just its phones. That is why it is still here.", None, 0.5),
]
takes = []
for name, rows in T.items():
    lines = []
    for (i, text, spoken, gap) in rows:
        sp = spoken if spoken is not None else text
        sp = sp.replace("\u201c", "").replace("\u201d", "")
        lines.append({"id": i, "text": text, "spoken": sp.replace('"', ''), "hero": "PLAN", "typed": "--", "gap_after": gap})
    takes.append({"take": name, "lines": lines})
ids = [l["id"] for t in takes for l in t["lines"]]
assert ids == list(range(1, len(ids) + 1)), ids
for t in takes:
    for l in t["lines"]:
        assert not re.search(r"\d", l["spoken"]), l
        assert len(l["text"].split()) <= 22, (l["id"], len(l["text"].split()))
doc = {"title": "Why Nokia Lost: One Year of Phone Profit Beat the Sale Price", "takes": takes, "fact_notes": []}
old = P / "script.json"
if old.exists():
    o = json.loads(old.read_text())
    byid = {l["id"]: l for t in o["takes"] for l in t["lines"]}
    for t in takes:
        for l in t["lines"]:
            if l["id"] in byid:
                l["hero"], l["typed"] = byid[l["id"]]["hero"], byid[l["id"]]["typed"]
    doc["fact_notes"] = o.get("fact_notes", [])
P.mkdir(parents=True, exist_ok=True)
old.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
words = sum(len(l["spoken"].split()) for t in takes for l in t["lines"])
print(len(ids), "lines", words, "spoken words")
for t in takes:
    print(t["take"], len(t["lines"]), sum(len(l["spoken"].split()) for l in t["lines"]))
