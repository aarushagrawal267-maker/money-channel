"""Writes films/L040_amul/script.json: text / spoken / gap_after of every line (stage 1). Hero / typed and the fact_notes
are set by heroes40.py. Once the voice is built, do NOT re-run this (the voice is frozen).

Chronology (make_beats lints years in `text` after take 1): take 2 1949-1955; take 3 1964; take 4 1964-2025; take 5 2025-2026;
take 6 only 2026 (back-references in words; their dates are ON SCREEN only)."""
import json, os, re, sys
P = "/home/user/money-channel/films/L040_amul/script.json"
DALAYA = "Duh-laa-ya"   # the name test: "Dalaya" heard "DeLea" (both models), "Duh-laa-ya" heard "de la Aya" (the right sounds)
AMUL = "Amool"     # (re-voice, lines 34 and 71) "Amul" at those spots was heard "Amel / Amol" by both models; "Amool" heard "Amul" by both
CH = 2.8          # the pause after a chapter's last line (scene.py's turn lives in it)
T = {}
T["T01_the_middleman_problem"] = [
 # ---- the hook (true scale: the 1948 day vs the 2025-26 day)
 ("June 1948: a handful of farmers in two village societies. About 250 litres of milk a day.",
  "June, nineteen forty-eight. A handful of farmers in two village societies. About two hundred and fifty litres of milk a day.", 0.45),
 ("In the year to March 2026, the federation behind Amul collected about 3.1 crore litres a day.",
  "In the year to March twenty twenty-six, the federation behind Amul collected about three point one crore litres a day.", 0.4),
 ("That is about 1,24,000 times as much.", "That is about one lakh twenty-four thousand times as much.", 0.4),
 ("Every day, enough milk to fill more than twelve Olympic pools.", None, 0.55),
 ("So how did a farmers' strike become this?", None, 0.7),
 ("Not through one hero. It took farmers, milk testers, engineers, donors, and a great many buffaloes.", None, 0.6),
 ("Why did too much milk nearly sink it?", None, 0.4),
 ("Why do farmers own a brand that sells over a lakh crore rupees a year? Does the money reach them?", None, 0.4),
 ("And if it worked here, why didn't it work everywhere?", None, 0.8),
 # ---- chapter I: the middleman problem (1945-1948)
 ("In 1945, the government of Bombay started a milk scheme for the city.",
  "In nineteen forty-five, the government of Bombay started a milk scheme for the city.", 0.4),
 ("The milk came from Kaira district, around the town of Anand, 427 kilometres away.",
  "The milk came from Kaira district, around the town of Anand, four hundred and twenty-seven kilometres away.", 0.4),
 ("A private dairy at Anand, Polson, supplied it, and farmers sold through contractors and middlemen.", None, 0.4),
 ("Nobody had fixed what the farmers would be paid.", None, 0.55),
 ("On 4 January 1946, farmers' leaders called a meeting at Samarkha village.",
  "On the fourth of January, nineteen forty-six, farmers' leaders called a meeting at Samarkha village.", 0.4),
 ("They demanded a co-operative of their own, and called a milk strike to press it.", None, 0.4),
 ("For fifteen days, not a drop of milk was sold to the milk merchants.", None, 0.55),
 ("Bombay's milk commissioner accepted the farmers' demand.", None, 0.4),
 ("On 14 December 1946, their union was registered: the Kaira District Co-operative Milk Producers' Union.",
  "On the fourteenth of December, nineteen forty-six, their union was registered: the Kaira District Co-operative Milk Producers' Union.", 0.4),
 ("Its founding chairman was Tribhuvandas Patel.", None, 0.5),
 ("In June 1948, the union began pasteurising milk for Bombay, from just those two village societies.",
  "In June nineteen forty-eight, the union began pasteurising milk for Bombay, from just those two village societies.", 0.45),
 ("By the end of 1948, 432 farmers had joined, and it handled 5,000 litres a day.",
  "By the end of nineteen forty-eight, four hundred and thirty-two farmers had joined, and it handled five thousand litres a day.", 0.4),
 ("Twenty times as much, in about six months.", None, 0.5),
 ("And more milk was about to become a problem.", None, CH),
]
T["T02_the_winter_flood"] = [
 ("In May 1949, an engineer, Verghese Kurien, was posted to the government creamery at Anand.",
  "In May nineteen forty-nine, an engineer, Verghese Kurien, was posted to the government creamery at Anand.", 0.4),
 ("He stayed to help the union, becoming its manager in 1950, and later its general manager.",
  "He stayed to help the union, becoming its manager in nineteen fifty, and later its general manager.", 0.5),
 ("The union's trouble was the buffalo.", None, 0.35),
 ("In winter, buffaloes gave about two and a half times their summer milk.", None, 0.4),
 ("By 1953, the farmers had nowhere steady to sell the extra winter milk.",
  "By nineteen fifty-three, the farmers had nowhere steady to sell the extra winter milk.", 0.45),
 ("Fresh milk spoils. Milk powder and butter keep.", None, 0.45),
 ("But buffalo milk is rich in fat, and it was thought unsuitable for spray-drying.", None, 0.4),
 ("A dairy technologist, H. M. Dalaya, and his team found a way to do it.",
  "A dairy technologist, H. M. Duh-laa-ya, and his team found a way to do it.", 0.45),
 ("UNICEF, New Zealand under the Colombo Plan, and FAO experts helped build a fifty lakh rupee plant.",
  "UNICEF, New Zealand under the Colombo Plan, and experts from the F A O helped build a fifty lakh rupee plant.", 0.4),
 ("It was completed on 31 October 1955, making powder and butter from buffalo milk.",
  "It was completed on the thirty-first of October, nineteen fifty-five, making powder and butter from buffalo milk.", 0.4),
 ("Amul says it was the first plant in the world to do that.", f"{AMUL} says it was the first plant in the world to do that.", 0.45),
 ("Now the union could take its farmers' milk all year, and keep prices steadier.", None, 0.45),
 ("The new products needed a name: Amul, from the Sanskrit amulya, priceless.", None, 0.5),
 ("Kurien later wrote that the surplus milk solids from the powder plant were a source of powerful competitive advantage.", None, 0.5),
 ("One district now had a dairy that worked. Its real strength was not the dryer.", None, CH),
]
T["T03_the_anand_pattern"] = [
 ("It was who owned what.", None, 0.45),
 ("A farmer buys a share in the village society, and pours milk there every day.", None, 0.4),
 ("Each member's milk is tested, and paid for by its fat and its solids other than fat.", None, 0.4),
 ("At the end of the year, part of the society's profit comes back as a bonus, by milk poured.", None, 0.45),
 ("The society is open to every producer in the village, whatever their caste. One member, one vote.", None, 0.45),
 ("The societies own the district union. It buys all their milk, processes it, and provides feed and vets.", None, 0.4),
 ("The unions own a state federation, which sells everything under one brand.", None, 0.45),
 ("Who runs it? Professionals, answerable to boards the farmers elect.", None, 0.4),
 ("In 1964, by his own account, Kurien put it simply: they can hire me, they can fire me.",
  "In nineteen sixty-four, by his own account, Kurien put it simply: they can hire me, they can fire me.", 0.55),
 ("His other rule: to build an Anand, first find a Bombay. Own the market, not just the cows.", None, 0.5),
 ("Today the pyramid has 36 lakh farmers, about 18,600 village societies, 18 unions and one federation.",
  "Today the pyramid has thirty-six lakh farmers, about eighteen thousand six hundred village societies, eighteen unions, and one federation.", 0.4),
 ("On average, about 194 farmers and 1,700 litres a day per society.",
  "On average, that is about a hundred and ninety-four farmers, and seventeen hundred litres a day, per society.", 0.5),
 ("Then the whole country copied it.", None, CH),
]
T["T04_operation_flood"] = [
 ("In 1964, the government decided to copy the model nationally.",
  "In nineteen sixty-four, the government decided to copy the model nationally.", 0.4),
 ("The National Dairy Development Board was set up at Anand in 1965.",
  "The National Dairy Development Board was set up at Anand in nineteen sixty-five.", 0.45),
 ("India was short of milk. In 1968-69, it produced 21.2 million tonnes.",
  "India was short of milk. In nineteen sixty-eight sixty-nine, it produced twenty-one point two million tonnes.", 0.4),
 ("By 1970, milk per person had fallen to 107 grams a day.",
  "By nineteen seventy, milk per person had fallen to a hundred and seven grams a day.", 0.45),
 ("Operation Flood began that year, and its first phase was paid for in an unusual way.", None, 0.45),
 ("Milk powder and butter oil, gifted by the European Economic Community through the World Food Programme, were sold in India.",
  None, 0.4),
 ("The money built co-operative dairies in eighteen milksheds, linked to the four metro cities.", None, 0.4),
 ("Kurien's rule: outside help should prime the pump, not create a disabling dependence.", None, 0.45),
 ("In 1973, six Gujarat unions formed the Gujarat Co-operative Milk Marketing Federation.",
  "In nineteen seventy-three, six Gujarat unions formed the Gujarat Co-operative Milk Marketing Federation.", 0.4),
 ("Later, World Bank loans were added.", None, 0.4),
 ("When it ended in 1996, there were about 73,000 village co-operatives. The cost: about 1,700 crore rupees.",
  "When it ended in nineteen ninety-six, there were about seventy-three thousand village co-operatives. The cost: about seventeen hundred crore rupees.", 0.45),
 ("A World Bank review found that dairy growth rose from under one percent a year to over four.", None, 0.45),
 ("By 1998, India was the world's largest milk producer.", "By nineteen ninety-eight, India was the world's largest milk producer.", 0.4),
 ("In 2025-26, it produced 253.81 million tonnes, about twelve times as much as before Operation Flood.",
  "In twenty twenty-five twenty-six, it produced two hundred and fifty-three point eight one million tonnes, about twelve times as much as before Operation Flood.", 0.4),
 ("It now makes a whole year of that old output in about a month.", None, 0.45),
 ("Milk available per person: 492 grams a day, against a world average of 333.",
  "Milk available per person: four hundred and ninety-two grams a day, against a world average of three hundred and thirty-three.", 0.55),
 ("So what did the Gujarat federation become?", None, CH),
]
T["T05_amul_today"] = [
 ("Here is Amul by its own latest full-year figures, for 2025-26, released on 5 April 2026.",
  "Here is Amul by its own latest full-year figures, for twenty twenty-five twenty-six, released on the fifth of April, twenty twenty-six.", 0.45),
 ("The federation's own sales: 73,450 crore rupees, up 11.4%.",
  "The federation's own sales: seventy-three thousand four hundred and fifty crore rupees, up eleven point four percent.", 0.4),
 ("Everything sold under the Amul brand, unions included: over one lakh crore rupees. Over ten billion dollars.",
  f"Everything sold under the {AMUL} brand, unions included: over one lakh crore rupees. Over ten billion dollars.", 0.45),
 ("Thirty-six lakh farmers, eighteen unions, about 3.1 crore litres of milk a day.",
  "Thirty-six lakh farmers, eighteen unions, about three point one crore litres of milk a day.", 0.45),
 ("After inflation, the federation's sales are about fifteen times its first year's.", None, 0.45),
 ("Where does the money go? In November 2026, the federation said 80% of what consumers pay goes back to farmers.",
  "Where does the money go? In November twenty twenty-six, the federation said eighty percent of what consumers pay goes back to farmers.", 0.4),
 ("That is its own figure, not an independent audit.", None, 0.5),
 ("And for all that size, it handles only about one litre in every twenty of India's milk.", None, 0.5),
 ("So why did it work, and where does it fall short?", None, CH),
]
T["T06_why_it_worked"] = [
 ("It worked because the farmers owned the whole route to the customer: the dairy, the brand, the market.", None, 0.45),
 ("The technology fitted their milk, the unions sold as one, and managers answered to elected farmers.", None, 0.5),
 ("But it did not work alone. Outside money helped at both big moments: the powder plant, and Operation Flood.", None, 0.45),
 ("The economist Sudha Narayanan notes that Indian dairy was sheltered from global competition.", None, 0.45),
 ("Copies did not succeed everywhere. A World Bank review pointed to state interference; others to politics, culture and caste.",
  None, 0.45),
 ("Narayanan also writes that Operation Flood increased the burden on women.", None, 0.45),
 ("Observers she cites say co-operatives such as Amul can behave like multinationals in other states' markets.", None, 0.5),
 ("In the end, a majority of the federation's own board moved against Kurien, and he resigned as chairman.", None, 0.55),
 ("Costs bite too. In December 2026, Amul Dairy raised its price per kilo of fat by 2.3%.",
  "Costs bite too. In December twenty twenty-six, Amul Dairy raised its price per kilo of fat by two point three percent.", 0.4),
 ("In the same report, a seventy-kilo bag of cattle feed rose 11.6%.",
  "In the same report, a seventy-kilo bag of cattle feed rose eleven point six percent.", 0.5),
 ("Kurien himself warned: Operation Flood is not an all purpose poverty removal program.", None, 0.6),
 ("So what can anyone take from it? Four plain lessons.", None, 0.45),
 ("Whoever owns the route to the customer keeps most of the value.", None, 0.4),
 ("Small producers gain bargaining power when they pool.", None, 0.4),
 ("Fixing a real bottleneck matters more than a slogan.", None, 0.4),
 ("And a big claim deserves its source and its date.", None, 3.0),
 # ---- finale (inside take 6)
 ("It began with two village societies, and about 250 litres a day.",
  "It began with two village societies, and about two hundred and fifty litres a day.", 0.45),
 ("Eighty years on: about 18,600 village societies, and 3.1 crore litres of milk a day, by many hands.",
  "Eighty years on: about eighteen thousand six hundred village societies, and three point one crore litres of milk a day, by many hands.", 0.6),
]
TITLE = "How Did Amul Start? 250 Litres a Day to 3.1 Crore Litres"


def build():
    takes, i = [], 1
    for take, rows in T.items():
        lines = []
        for text, spoken, gap in rows:
            lines.append(dict(id=i, text=text, spoken=spoken or text, hero="", typed="", gap_after=gap))
            i += 1
        takes.append(dict(take=take, lines=lines))
    return dict(title=TITLE, takes=takes, fact_notes=[])


if __name__ == "__main__":
    doc = build()
    words = {t["take"]: sum(len(l["spoken"].split()) for l in t["lines"]) for t in doc["takes"]}
    n = sum(len(t["lines"]) for t in doc["takes"])
    print("lines", n, "spoken words", sum(words.values()), words, "title", len(TITLE))
    ks = list(words)
    fin = sum(len(l["spoken"].split()) for l in doc["takes"][-1]["lines"][-2:])
    print("stages:", words[ks[0]], words[ks[1]] + words[ks[2]], words[ks[3]] + words[ks[4]], words[ks[5]], "(finale", fin, ")")
    mx = None
    for t in doc["takes"]:
        print(t["take"], t["lines"][0]["id"], "-", t["lines"][-1]["id"], len(t["lines"]), "lines")
        for l in t["lines"]:
            if len(l["text"].split()) > 22: print("LONG", l["id"], len(l["text"].split()))
            if re.search(r"\d", l["spoken"]): print("DIGIT", l["id"])
            if t is not doc["takes"][0]:
                for y in map(int, re.findall(r"\b(1[0-9]{3}|20[0-9]{2})\b", l["text"])):
                    if mx is not None and y < mx: print("YEAR BACK", l["id"], y, mx)
                    mx = y if mx is None else max(mx, y)
    if "--write" in sys.argv:
        old = json.load(open(P)) if os.path.exists(P) else None
        if old:
            byid = {l["id"]: l for t in old["takes"] for l in t["lines"]}
            for t in doc["takes"]:
                for l in t["lines"]:
                    o = byid.get(l["id"])
                    if o and o["text"] == l["text"]:
                        l["hero"], l["typed"] = o.get("hero", ""), o.get("typed", "")
            doc["fact_notes"] = old.get("fact_notes", [])
        os.makedirs(os.path.dirname(P), exist_ok=True)
        json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
        print("wrote", P)
