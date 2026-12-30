"""Writes films/L037_retirement_number/script.json: text / spoken / gap_after of every line (stage 1). Hero / typed are set
by heroes37.py and fact_notes by notes37.py. Once the voice is built, do NOT re-run this (the voice is frozen)."""
import json, os, sys
P = "/home/user/money-channel/films/L037_retirement_number/script.json"
# (text, spoken or None (= text), gap_after)
T = {}
T["T01_where_four_percent_came_from"] = [
 ("How much money do you need to retire?", None, 0.55),
 ("Count it in years of spending. Take a household that spends ₹50,000 a month: ₹6 lakh a year.",
  "Count it in years of spending. Take a household that spends fifty thousand rupees a month: six lakh rupees a year.", 0.45),
 ("The famous answer is twenty-five years' worth: ₹1.5 crore.",
  "The famous answer is twenty-five years' worth: one point five crore rupees.", 0.35),
 ("For $40,000 a year, that's $1 million.",
  "For forty thousand dollars a year, that is one million dollars.", 0.5),
 ("Studies of India suggest as much as thirty-three years' worth: ₹2 crore.",
  "Studies of India suggest as much as thirty-three years' worth: two crore rupees.", 0.35),
 ("That gap is ₹50 lakh.", "That gap is fifty lakh rupees.", 0.7),
 ("Which is right? It depends on things the famous rule quietly assumes.", None, 0.5),
 ("It was built from one country's history. Which years almost broke it?", None, 0.5),
 ("One researcher's number for India is lower than 4%. Why?",
  "One researcher's number for India is lower than four percent. Why?", 0.45),
 ("And three things matter more than the number itself.", None, 1.0),
 ("The famous number goes back to one paper, published in October 1994.",
  "The famous number goes back to one paper, published in October nineteen ninety-four.", 0.3),
 ("Its author, William Bengen, was a financial planner in the United States.", None, 0.45),
 ("He tested a retirement starting in every year from 1926: fifty-one start years in all.",
  "He tested a retirement starting in every year from nineteen twenty-six: fifty-one start years in all.", 0.35),
 ("Each used real US returns and inflation, with half in stocks and half in Treasury notes.", None, 0.55),
 ("In year one, the retiree withdraws 4% of the starting pot.",
  "In year one, the retiree withdraws four percent of the starting pot.", 0.4),
 ("After that, the rate is set aside. Each year takes last year's amount, plus inflation.", None, 0.4),
 ("Not 4% of whatever is left.", "Not four percent of whatever is left.", 0.7),
 ("His result: in no past case did the money run out in less than thirty-three years.", None, 0.35),
 ("The worst start year was 1966.", "The worst start year was nineteen sixty-six.", 0.55),
 ("Start at four and a quarter percent instead, and it could run out in twenty-eight years.", None, 0.4),
 ("Three percent, he wrote, was absolutely safe, to the extent history is a guide.", None, 0.7),
 ("In 1998, three professors at Trinity University ran a similar test.",
  "In nineteen ninety-eight, three professors at Trinity University ran a similar test.", 0.35),
 ("With half in stocks, a 4% start survived 95% of past thirty-year periods.",
  "With half in stocks, a four percent start survived ninety-five percent of past thirty-year periods.", 0.45),
 ("That is a count of the past, not a 95% promise for the future.",
  "That is a count of the past, not a ninety-five percent promise for the future.", 0.6),
 ("So where does the famous twenty-five come from?", None, 2.8),
]
T["T02_the_25x_shortcut"] = [
 ("Turn 4% upside down and you get twenty-five.", "Turn four percent upside down and you get twenty-five.", 0.4),
 ("That's the shortcut: a pot of twenty-five times one year of spending.", None, 0.45),
 ("Three and a half percent means about twenty-nine times. Three percent, about thirty-three.", None, 0.6),
 ("But the shortcut hides an assumption.", None, 0.5),
 ("Each year takes one twenty-fifth of the starting pot, in today's money.", None, 0.35),
 ("If the pot only keeps up with inflation, that lasts exactly twenty-five years.", None, 0.4),
 ("Not thirty. Twenty-five.", None, 0.6),
 ("Meanwhile, the money not yet spent keeps earning.", None, 0.35),
 ("To last thirty years, the pot must beat inflation by about 1.3% every year.",
  "To last thirty years, the pot must beat inflation by about one point three percent, every year.", 0.45),
 ("With steady returns one point above inflation, $1 million lasts about twenty-eight and a half years.",
  "With steady returns one point above inflation, a million dollars lasts about twenty-eight and a half years.", 0.3),
 ("Two points above, about thirty-three and a half.", None, 0.5),
 ("So the rule spends your capital, and counts on growth to stretch it.", None, 0.5),
 ("At 3%, the pot lasts thirty years even if returns trail inflation slightly.",
  "At three percent, the pot lasts thirty years even if returns trail inflation slightly.", 0.6),
 ("But real markets don't move steadily.", "But real markets do not move steadily.", 0.35),
 ("And the order of good and bad years can matter more than their average.", None, 2.8),
]
T["T03_the_order_of_returns"] = [
 ("Meet two retirees with $1 million each.", "Meet two retirees with one million dollars each.", 0.35),
 ("Each takes $40,000 in year one, then 3% more every year.",
  "Each takes forty thousand dollars in year one, then three percent more every year.", 0.35),
 ("Both get the same thirty yearly returns, averaging 6%.",
  "Both get the same thirty yearly returns, averaging six percent.", 0.4),
 ("Only the order differs.", None, 0.6),
 ("Retiree A gets the three bad years first: minus 20%, minus 10%, then minus 6%.",
  "Retiree A gets the three bad years first: minus twenty, minus ten, then minus six percent.", 0.3),
 ("Then twenty-seven years of plus 8%.", "Then twenty-seven years of plus eight percent.", 0.45),
 ("Retiree A's money runs out in year twenty-three.", None, 0.6),
 ("Retiree B gets the same bad years last, and ends with about $1.8 million.",
  "Retiree B gets the same bad years last, and ends with about one point eight million dollars.", 0.5),
 ("Same returns. Same average. Opposite order.", None, 0.7),
 ("Early losses hurt most: withdrawals sell while prices are down, and that money never gets to recover.", None, 0.6),
 ("Bengen called planning on averages a logical fallacy.", None, 0.5),
 ("Morningstar's simulations show the same pattern.", None, 0.3),
 ("Nearly 70% of its failed cases had lost money by the end of year five.",
  "Nearly seventy percent of its failed cases had lost money by the end of year five.", 0.35),
 ("After five good years, the chance of running out later was only about 4%.",
  "After five good years, the chance of running out later was only about four percent.", 0.6),
 ("Inflation can do the same damage early.", None, 0.35),
 ("The worst start year that Bengen found saw prices rise more than 25% in its first five years.",
  "The worst start year that Bengen found saw prices rise more than twenty-five percent in its first five years.", 0.4),
 ("Even so, a 4% start from that year lasted thirty-three years in his test.",
  "Even so, a four percent start from that year lasted thirty-three years in his test.", 0.6),
 ("Those were the years that almost broke the rule. So what do researchers say today?", None, 2.8),
]
T["T04_what_researchers_say_now"] = [
 ("Since 2021, the research firm Morningstar has estimated a safe starting rate for new US retirees every year.",
  "Since twenty twenty-one, the research firm Morningstar has estimated a safe starting rate for new US retirees every year.", 0.4),
 ("Its estimates: 3.3%, then 3.8, 4.0, 3.7 and 3.9.",
  "Its estimates: three point three percent, then three point eight, four, three point seven and three point nine.", 0.4),
 ("In December 2026: 4.1%, a record for its annual report.",
  "In December twenty twenty-six: four point one percent, a record for its annual report.", 0.6),
 ("Why does it move? When bond yields rise, the estimate tends to rise.", None, 0.3),
 ("When shares look expensive, it tends to fall.", None, 0.55),
 ("It also assumes a lot: thirty years, a nine-in-ten chance of money left, about 40% in stocks.",
  "It also assumes a lot: thirty years, a nine-in-ten chance of money left, about forty percent in stocks.", 0.35),
 ("And no taxes or fees.", None, 0.3),
 ("In its previous report, 1% a year in fees cut 3.9% to 3.4%.",
  "In its previous report, one percent a year in fees cut three point nine percent to three point four.", 0.45),
 ("A longer retirement needs a lower start: for thirty-five years, 3.5%.",
  "A longer retirement needs a lower start: for thirty-five years, three point five percent.", 0.6),
 ("Bengen himself has since raised his figure to 4.7%, using more kinds of investments.",
  "Bengen himself has since raised his figure to four point seven percent, using more kinds of investments.", 0.6),
 ("But America had an unusually good century for investors.", None, 0.35),
 ("Across seventeen countries' histories, one study found 4% would have been safe in only four.",
  "Across seventeen countries' histories, one study found four percent would have been safe in only four.", 0.6),
 ("Now take the rule to India.", None, 2.8),
]
T["T05_india"] = [
 ("Over twenty-five recent years, prices in India rose about 6.1% a year.",
  "Over twenty-five recent years, prices in India rose about six point one percent a year.", 0.3),
 ("In the US, about 2.6%.", "In the US, about two point six.", 0.5),
 ("At 6% a year, ₹50,000 a month becomes about ₹2.7 lakh a month by year thirty.",
  "At six percent a year, fifty thousand rupees a month becomes about two point seven lakh a month by year thirty.", 0.35),
 ("At 3%, $40,000 a year becomes about $94,000.",
  "At three percent, forty thousand dollars a year becomes about ninety-four thousand.", 0.6),
 ("With steady 7% returns, ₹1.5 crore at 4% runs out in year twenty-nine, at age eighty-eight.",
  "With steady seven percent returns, one point five crore at four percent runs out in year twenty-nine, at age eighty-eight.", 0.45),
 ("At 3%, ₹2 crore still holds about ₹3.2 crore at ninety: about ₹56 lakh in today's money.",
  "At three percent, two crore still holds about three point two crore at ninety: about fifty-six lakh in today's money.", 0.6),
 ("That's why researchers test lower rates for India.", None, 0.35),
 ("Ravi Saraogi found that 4% ran out early in nearly a third of his simulated cases.",
  "Ravi Saraogi found that four percent ran out early in nearly a third of his simulated cases.", 0.35),
 ("A later paper with Rajan Raju suggested a safer range: three to three and a half percent.", None, 0.35),
 ("That's twenty-nine to thirty-three times a year of spending.", None, 0.6),
 ("Time matters too. An Indian who reaches sixty lives about eighteen more years, on average.", None, 0.35),
 ("But an average is not a plan: about one in four live past eighty-five.", None, 0.45),
 ("For a couple, it's close to a coin flip that at least one of them does.", None, 0.6),
 ("And under the EPS-95 pension scheme, more than half of pensioners got under ₹1,500 a month.",
  "And under the E P S ninety-five pension scheme, more than half of pensioners got under fifteen hundred rupees a month.", 0.6),
 ("So is the only answer to save more?", None, 2.8),
]
T["T06_the_levers_and_the_lesson"] = [
 ("No. Three things matter more than the number itself.", None, 0.6),
 ("One: flexibility.", None, 0.3),
 ("Bengen also showed that a retiree who cut spending by just 5% early on had 20% more wealth twenty years later.",
  "Bengen also showed that a retiree who cut spending by just five percent early on had twenty percent more wealth twenty years later.", 0.4),
 ("Morningstar found flexible spending methods allowed starting rates as high as 5.7%.",
  "Morningstar found flexible spending methods allowed starting rates as high as five point seven percent.", 0.3),
 ("The trade-off: spending that rises and falls with the markets.", None, 0.45),
 ("And unlike markets, Bengen noted, spending is something a retiree controls.", None, 0.6),
 ("Two: other income.", None, 0.3),
 ("At 4%, every lakh a year from work, rent or a pension cuts the pot you need by ₹25 lakh.",
  "At four percent, every lakh rupees a year from work, rent or a pension cuts the pot you need by twenty-five lakh.", 0.35),
 ("Every $10,000 a year cuts it by a quarter of a million.",
  "Every ten thousand dollars a year cuts it by a quarter of a million.", 0.6),
 ("Three: income that is guaranteed, like a pension or an annuity.", None, 0.35),
 ("US Social Security even rises with prices every year.", None, 0.4),
 ("Each of these lowers the number you need, or makes it safer.", None, 0.7),
 ("So what can you honestly take from all this?", None, 0.5),
 ("Know your yearly spending. The number is a multiple of it.", None, 0.45),
 ("Treat twenty-five times as a starting estimate from US history, not a promise.", None, 0.45),
 ("Check what any estimate assumes: how many years, what inflation, what fees.", None, 0.45),
 ("In India, plan for higher inflation and a long life: a lower start, or more flexibility.", None, 0.45),
 ("Starting early makes every part of this easier.", None, 0.35),
 ("And look at it again every year.", None, 0.6),
 ("The limits: this is past data, the future is unknown, and taxes, fees and health costs vary.", None, 0.4),
 ("It's a rule of thumb to start from, not advice for anyone.", None, 3.6),
 ("Twenty-five years of spending, or thirty-three.", None, 0.5),
 ("The difference is inflation, time and flexibility.", None, 0.5),
 ("And it all starts from one figure: what you spend in a year.", None, 0.6),
]


def build():
    takes, i = [], 1
    for take, rows in T.items():
        lines = []
        for text, spoken, gap in rows:
            lines.append(dict(id=i, text=text, spoken=spoken or text, hero="", typed="", gap_after=gap))
            i += 1
        takes.append(dict(take=take, lines=lines))
    return dict(title="How Much Money Do You Need to Retire?", takes=takes, fact_notes=[])


if __name__ == "__main__":
    doc = build()
    words = {t["take"]: sum(len(l["spoken"].split()) for l in t["lines"]) for t in doc["takes"]}
    wtext = {t["take"]: sum(len(l["text"].split()) for l in t["lines"]) for t in doc["takes"]}
    n = sum(len(t["lines"]) for t in doc["takes"])
    print("lines", n, "spoken words", sum(words.values()), words)
    print("text words", sum(wtext.values()), wtext)
    for t in doc["takes"]:
        print(t["take"], t["lines"][0]["id"], "-", t["lines"][-1]["id"])
        for l in t["lines"]:
            if len(l["text"].split()) > 22: print("LONG", l["id"], len(l["text"].split()))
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
        json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
        print("wrote", P)
