"""Writes films/L039_rupee_vs_dollar/script.json: text / spoken / gap_after of every line (stage 1). Hero / typed and the
fact_notes are set by heroes39.py. Once the voice is built, do NOT re-run this (the voice is frozen)."""
import json, os, re, sys
P = "/home/user/money-channel/films/L039_rupee_vs_dollar/script.json"
CH = 2.8          # the pause after a chapter's last line (scene.py's turn lives in it)
PS = "pie-say"    # how the voice says paise: "paise" was heard "pays" (small + medium); "pie-say" heard "paise" (name test 2)
T = {}
T["T01_the_fixed_years"] = [
 ("In 1947, one US dollar cost about ₹3.32.",
  f"In nineteen forty-seven, one US dollar cost about three rupees thirty-two {PS}.", 0.45),
 ("On 23 December 2026, the official benchmark rate was ₹92.91.",
  "On the twenty-third of December, twenty twenty-six, the official benchmark rate was ninety-two point nine one rupees.", 0.4),
 ("Twenty-eight times as many rupees, for the same one dollar.", None, 0.55),
 ("So why does the rupee keep falling?", None, 0.7),
 ("First, how to read it: the rate is the price of one dollar, in rupees.", None, 0.35),
 ("So a higher number means a weaker rupee.", None, 0.6),
 ("Now the strange part. In July 1991, a dollar cost about twenty-six rupees.",
  "Now the strange part. In July nineteen ninety-one, a dollar cost about twenty-six rupees.", 0.35),
 ("India's reserves could pay for about two weeks of imports, and its gold was being shipped abroad.", None, 0.55),
 ("In late 2026, at about ninety-three rupees, the RBI said its reserves covered around ten months of imports.",
  "In late twenty twenty-six, at about ninety-three rupees, the RBI said its reserves covered around ten months of imports.", 0.5),
 ("A weaker rupee, and a far stronger position. How can both be true?", None, 0.6),
 ("Why does it keep falling, decade after decade?", None, 0.4),
 ("Does the RBI try to stop it?", None, 0.4),
 ("And is a weaker rupee actually bad?", None, 0.75),
 ("It starts with a rate that was not free to move at all.", None, 0.6),
 ("After 1947, the rupee was tied to the pound sterling, not set by a market.",
  "After nineteen forty-seven, the rupee was tied to the pound sterling, not set by a market.", 0.4),
 ("In September 1949, other sterling-area countries devalued, and India followed, by 30.5%.",
  "In September nineteen forty-nine, other sterling-area countries devalued, and India followed, by thirty point five percent.", 0.4),
 ("From then on, a dollar cost close to ₹4.76, and it barely moved for almost seventeen years.",
  f"From then on, a dollar cost close to four rupees seventy-six {PS}, and it barely moved for almost seventeen years.", 0.5),
 ("Then, on 6 June 1966, a dollar cost ₹7.50, overnight.",
  f"Then, on the sixth of June, nineteen sixty-six, a dollar cost seven rupees fifty {PS}, overnight.", 0.4),
 ("That is 57.5% more rupees for one dollar.", "That is fifty-seven point five percent more rupees for one dollar.", 0.35),
 ("The RBI counts it the other way: a devaluation of 36.5%.",
  "The RBI counts it the other way: a devaluation of thirty-six point five percent.", 0.5),
 ("From 1975, the RBI set the rate against a basket of currencies, inside a narrow band.",
  "From nineteen seventy-five, the RBI set the rate against a basket of currencies, inside a narrow band.", 0.4),
 ("By 1990, a dollar cost about ₹17.50.", f"By nineteen ninety, a dollar cost about seventeen rupees fifty {PS}.", 0.45),
 ("But a rate set by officials does not adjust to prices by itself. The pressure builds.", None, 0.5),
 ("In 1991, it broke.", "In nineteen ninety-one, it broke.", CH),
]
T["T02_two_weeks_of_dollars"] = [
 ("In 1990, the Gulf War sent oil prices sharply higher.", "In nineteen ninety, the Gulf War sent oil prices sharply higher.", 0.4),
 ("Foreign currency, $3.1 billion that August, began to drain.",
  "Foreign currency, three point one billion dollars that August, began to drain.", 0.45),
 ("In May 1991, the government leased twenty tonnes of gold to the State Bank of India, to sell abroad.",
  "In May nineteen ninety-one, the government leased twenty tonnes of gold to the State Bank of India, to sell abroad.", 0.45),
 ("By June, the Economic Survey later said, a default had become a serious possibility.", None, 0.5),
 ("On 1 and 3 July, the rupee was cut by about eighteen percent.",
  "On the first and third of July, the rupee was cut by about eighteen percent.", 0.4),
 ("The reason, said the RBI: the inflation gap with trading partners.", None, 0.5),
 ("On 12 July, foreign currency was down to $975 million.",
  "On the twelfth of July, foreign currency was down to nine hundred and seventy-five million dollars.", 0.4),
 ("That month, the RBI shipped forty-seven tonnes of gold to the Bank of England.", None, 0.4),
 ("On 24 July, the government told Parliament the reserves would pay for imports for a mere fortnight.",
  "On the twenty-fourth of July, the government told Parliament the reserves would pay for imports for a mere fortnight.", 0.5),
 ("The gold raised about $600 million, and the pledged gold came back within the year.",
  "The gold raised about six hundred million dollars, and the pledged gold came back within the year.", 0.5),
 ("In March 1992, 60% of foreign exchange earnings moved to market rates.",
  "In March nineteen ninety-two, sixty percent of foreign exchange earnings moved to market rates.", 0.4),
 ("On 1 March 1993, the two rates became one, set by the market.",
  "On the first of March, nineteen ninety-three, the two rates became one, set by the market.", 0.5),
 ("So once the market decides, why does the line keep climbing?", None, CH),
]
T["T03_the_three_forces"] = [
 ("Three forces move it. First, prices.", None, 0.35),
 ("Since 1993, prices in India have risen about seven and a half times; in the US, about two point two times.",
  "Since nineteen ninety-three, prices in India have risen about seven and a half times; in the US, about two point two times.", 0.4),
 ("That is a gap of about 3.9% a year.", "That is a gap of about three point nine percent a year.", 0.35),
 ("And a dollar cost about 3.3% more rupees each year: close, not exact.",
  "And a dollar cost about three point three percent more rupees each year: close, not exact.", 0.45),
 ("When prices here rise faster, each rupee buys less, and the rate follows.", None, 0.55),
 ("Second, money flows: when US rates rise or fear spreads, foreign money can leave.", None, 0.4),
 ("On 22 May 2013, the US Federal Reserve hinted at tapering. Money rushed out.",
  "On the twenty-second of May, twenty thirteen, the US Federal Reserve hinted at tapering. Money rushed out.", 0.4),
 ("In ninety-eight days, a dollar went from ₹55.52 to ₹68.36.",
  "In ninety-eight days, a dollar went from fifty-five rupees fifty-two to sixty-eight rupees thirty-six.", 0.55),
 ("Third, the current account: dollars earned and spent abroad.", None, 0.35),
 ("In FY2025-26, India paid about $174 billion for petroleum, and $72 billion for gold.",
  "In the year to March twenty twenty-six, India paid about a hundred and seventy-four billion dollars for petroleum, and seventy-two billion for gold.", 0.35),
 ("But it earned $421 billion from services, over half of it from software.",
  "But it earned four hundred and twenty-one billion dollars from services, over half of it from software.", 0.35),
 ("And Indians abroad sent home about $151 billion a year, more than any other country.",
  "And Indians abroad sent home about a hundred and fifty-one billion dollars a year, more than any other country.", 0.4),
 ("Counting everything, the deficit was just $25.2 billion: 0.6% of GDP.",
  "Counting everything, the deficit was just twenty-five point two billion dollars: zero point six percent of GDP.", 0.5),
 ("So prices set the long climb. Oil and money flows set the swings.", None, CH),
]
T["T04_what_the_rbi_does"] = [
 ("Then came 2026. Energy prices rose sharply with the conflict in West Asia, as the RBI put it.",
  "Then came twenty twenty-six. Energy prices rose sharply with the conflict in West Asia, as the RBI put it.", 0.35),
 ("At its weakest, in May 2026, a dollar cost about ₹97.",
  "At its weakest, in May twenty twenty-six, a dollar cost about ninety-seven rupees.", 0.4),
 ("Yet the dollar was no stronger worldwide than in January.", None, 0.4),
 ("This slide was India's own: oil and money leaving.", None, 0.5),
 ("The RBI holds the country's reserves: dollars, other currencies and gold.", None, 0.4),
 ("When the rupee slides too fast, it sells dollars. When money floods in, it buys.", None, 0.45),
 ("But in June 2026, it said it does not target any specific level or band.",
  "But in June twenty twenty-six, it said it does not target any specific level or band.", 0.4),
 ("Its aim, it says, is to curb excessive volatility.", None, 0.5),
 ("From late February to late June, reserves fell by $61.6 billion.",
  "From late February to late June, reserves fell by sixty-one point six billion dollars.", 0.4),
 ("Nearly half of that was a lower gold price, not dollars sold.", None, 0.4),
 ("In foreign currency, the RBI used part of its reserves to slow the slide.", None, 0.45),
 ("On 8 June, it opened a swap window for NRI dollar deposits of three to five years.",
  "On the eighth of June, it opened a swap window for NRI dollar deposits of three to five years.", 0.4),
 ("From July to September, NRI deposits brought in a net $122.8 billion.",
  "From July to September, NRI deposits brought in a net one hundred and twenty-two point eight billion dollars.", 0.4),
 ("By 4 September, reserves hit the year's high, nearly $786 billion.",
  "By the fourth of September, reserves hit the year's high, nearly seven hundred and eighty-six billion dollars.", 0.45),
 ("So the market sets the level. The RBI tries to slow the speed.", None, 0.6),
 ("But when the rupee falls, someone pays, and someone gains.", None, CH),
]
T["T05_winners_and_losers"] = [
 ("Now add one rupee to the rate, for a year of dollar flows.", None, 0.4),
 ("Software exporters, paid mostly in dollars, would get about ₹22,000 crore more.",
  "Software exporters, paid mostly in dollars, would get about twenty-two thousand crore rupees more.", 0.4),
 ("Families receiving money from abroad, about ₹15,000 crore more.",
  "Families receiving money from abroad, about fifteen thousand crore rupees more.", 0.4),
 ("But petroleum importers would pay about ₹17,000 crore more.",
  "But petroleum importers would pay about seventeen thousand crore rupees more.", 0.4),
 ("On paper only: contracts, hedges and prices all shift.", None, 0.5),
 ("In May 2026, as energy prices soared, petrol went up 7.4% and diesel 8.4%.",
  "In May twenty twenty-six, as energy prices soared, petrol went up seven point four percent and diesel eight point four.", 0.45),
 ("A $50,000 year abroad cost about ₹39 lakh at the average rate four years earlier.",
  "A fifty-thousand-dollar year abroad cost about thirty-nine lakh rupees at the average rate four years earlier.", 0.35),
 ("At the rate of 23 December 2026, about ₹46.5 lakh.",
  "At the rate of the twenty-third of December, twenty twenty-six, about forty-six and a half lakh.", 0.55),
 ("So is weaker worse? The real exchange rate allows for inflation.", None, 0.4),
 ("Against forty currencies, in FY2024-25 the rupee was 9% weaker than in its base year, in plain terms.",
  "Against forty currencies, in the year to March twenty twenty-five, the rupee was nine percent weaker than in its base year, in plain terms.", 0.35),
 ("But after inflation, it was 5% stronger.", "But after inflation, it was five percent stronger.", 0.45),
 ("The fall in plain terms had not even kept up with India's higher inflation.", None, 0.5),
 ("So weaker is not automatically worse. Speed is another matter.", None, CH),
]
T["T06_what_you_can_take"] = [
 ("A fast fall hurts: in the taper tantrum and in 2026, costs rose quickly.",
  "A fast fall hurts: in the taper tantrum and in twenty twenty-six, costs rose quickly.", 0.4),
 ("The RBI itself says exchange rate moves can be absorbers or amplifiers of shocks.", None, 0.5),
 ("So, four habits. No forecasts.", None, 0.45),
 ("One: if you will pay in dollars, for a degree, a trip or a loan abroad, plan in rupees, with a cushion.", None, 0.4),
 ("In the taper tantrum, the same $50,000 went from ₹27.8 lakh to ₹34.2 lakh in ninety-eight days.",
  "In the taper tantrum, the same fifty thousand dollars went from twenty-seven point eight lakh rupees to thirty-four point two lakh in ninety-eight days.", 0.55),
 ("Two: a new low is a headline, not a signal.", None, 0.35),
 ("May's weakest point was about ₹97. By 23 December, the rate was ₹92.91.",
  "May's weakest point was about ninety-seven rupees. By the twenty-third of December, the rate was ninety-two point nine one.", 0.55),
 ("Three: watch the drivers, not the daily tick: the inflation gap, oil, and US interest rates.", None, 0.4),
 ("In November 2026, prices rose 6.17% in a year in India, and about 3.7% in the US.",
  "In November twenty twenty-six, prices rose six point one seven percent in a year in India, and about three point seven percent in the US.", 0.4),
 ("As of December 2026, the Fed's range was 4 to 4.25%, and the RBI's repo rate 6%.",
  "As of December twenty twenty-six, the Fed's range was four to four and a quarter percent, and the RBI's repo rate six percent.", 0.5),
 ("Four: the RBI smooths the speed. It does not promise a level, and it says so.", None, 0.6),
 ("So why does the rupee keep falling? Mostly prices, plus oil and money flows.", None, 0.45),
 ("Does the RBI stop it? It slows it, by design.", None, 0.45),
 ("Is weaker bad? Not by itself. Speed is what hurts.", None, 0.6),
 ("None of this says where the rupee goes next. It is not advice, and not a forecast.", None, 3.0),
 ("Seventy-nine years, twenty-eight times as many rupees for a dollar.", None, 0.45),
 ("Since the market took over, the climb has roughly tracked the gap in prices.", None, 0.6),
]

def build():
    takes, i = [], 1
    for take, rows in T.items():
        lines = []
        for text, spoken, gap in rows:
            lines.append(dict(id=i, text=text, spoken=spoken or text, hero="", typed="", gap_after=gap))
            i += 1
        takes.append(dict(take=take, lines=lines))
    return dict(title="Why Does the Rupee Keep Falling? And Is a Weaker Rupee Bad?", takes=takes, fact_notes=[])


if __name__ == "__main__":
    doc = build()
    words = {t["take"]: sum(len(l["spoken"].split()) for l in t["lines"]) for t in doc["takes"]}
    n = sum(len(t["lines"]) for t in doc["takes"])
    print("lines", n, "spoken words", sum(words.values()), words)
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
