"""Writes films/L038_maruti_800/script.json: text / spoken / gap_after of every line (stage 1). Hero / typed are set by
heroes38.py and fact_notes by notes38.py. Once the voice is built, do NOT re-run this (the voice is frozen)."""
import json, os, sys
P = "/home/user/money-channel/films/L038_maruti_800/script.json"
CH = 2.8          # the pause after a chapter's last line (scene.py's turn lives in it)
# (text, spoken or None (= text), gap_after)
T = {}
T["T01_a_frozen_market"] = [
 ("Around 1983, India's whole car industry made about forty thousand cars a year.",
  "Around nineteen eighty-three, India's whole car industry made about forty thousand cars a year.", 0.45),
 ("In the year to March 2026, one company, Maruti Suzuki, sold more than sixty times as many.",
  "In the year to March twenty twenty-six, one company, Maruti Suzuki, sold more than sixty times as many.", 0.4),
 ("Forty thousand cars is now about six days of its sales.", None, 0.55),
 ("So how did one small car put India on wheels?", None, 0.75),
 ("The car was the Maruti 800. Its first buyer got the keys on 14 December 1983.",
  "The car was the Maruti eight hundred. Its first buyer got the keys on the fourteenth of December, nineteen eighty-three.", 0.4),
 ("He paid about ₹47,500. Other reports say ₹48,000 to ₹50,000.",
  "He paid about forty-seven thousand five hundred rupees. Other reports say forty-eight to fifty thousand.", 0.6),
 ("In its first year, it drew 1,20,000 bookings, for a plan of 20,000 cars. Why?",
  "In its first year, it drew one lakh twenty thousand bookings, for a plan of twenty thousand cars. Why?", 0.5),
 ("How did a government company end up controlled by its Japanese partner?", None, 0.45),
 ("And why did the car itself have to end? That part holds the lesson.", None, 1.0),
 ("Go back to 1981. India's car industry was two companies.",
  "Go back to nineteen eighty-one. India's car industry was two companies.", 0.4),
 ("Hindustan Motors made the Ambassador. Premier made the Padmini.", None, 0.45),
 ("Between them, sales had been stuck at around thirty-five to forty thousand cars a year.", None, 0.55),
 ("That year, the government set up a company of its own: Maruti Udyog.", None, 0.4),
 ("Its goal: 1,00,000 cars a year.", "Its goal: one lakh cars a year.", 0.35),
 ("That was two and a half times the whole market.", None, 0.6),
 ("And the government wanted a foreign carmaker as a partner, owning 40%.",
  "And the government wanted a foreign carmaker as a partner, owning forty percent.", 0.45),
 ("Talks with Suzuki of Japan began in April 1982.",
  "Talks with Suzuki of Japan began in April nineteen eighty-two.", 0.4),
 ("Maruti's chairman today, R. C. Bhargava, recalls the terms.", None, 0.35),
 ("The whole project was to cost no more than $200 million. Suzuki would take just a quarter of the shares.",
  "The whole project was to cost no more than two hundred million dollars. Suzuki would take just a quarter of the shares.", 0.4),
 ("They settled on twenty-six percent at the start, rising to forty over five years.", None, 0.4),
 ("The agreement was signed on 2 October 1982.",
  "The agreement was signed on the second of October, nineteen eighty-two.", 0.45),
 ("Now the partners needed a car that Indian families would actually buy.", None, CH),
]
T["T02_the_car"] = [
 ("Bhargava recalls a market survey: more than nine times in ten, a car carried four people or fewer.", None, 0.45),
 ("So the car could be small and light, and cheaper to run.", None, 0.35),
 ("Its engine was Suzuki's 796 cc, with three cylinders and about 39 horsepower.",
  "Its engine was Suzuki's seven hundred and ninety-six c c, with three cylinders and about thirty-nine horsepower.", 0.4),
 ("It brought front-wheel drive and front disc brakes, which Autocar Professional lists among its firsts.", None, 0.5),
 ("About fourteen months after the agreement, the first car was ready at Gurgaon, now Gurugram.", None, 0.45),
 ("Its buyer, Harpal Singh, an Indian Airlines employee, had won the chance in a lucky draw.", None, 0.4),
 ("That car, restored, is now on display at Maruti Suzuki's headquarters.", None, 0.5),
 ("In 1983, about ₹47,500 was roughly fifteen and a half years of the average Indian's income.",
  "In nineteen eighty-three, about forty-seven thousand five hundred rupees was roughly fifteen and a half years of the average Indian's income.", 0.45),
 ("Early buyers were the better-off, as with any car then.", None, 0.4),
 ("Recently, Maruti's cheapest car cost about a year and a half of average income.", None, 0.6),
 ("The real test was whether people would book a car they had never seen.", None, CH),
]
T["T03_the_queue"] = [
 ("Bhargava recalls Suzuki's warning: customers don't book cars that aren't even in production.", None, 0.45),
 ("Within the first year, Maruti had 1,20,000 bookings.",
  "Within the first year, Maruti had one lakh twenty thousand bookings.", 0.35),
 ("The plan was 20,000 cars that year, and 40,000 the next.",
  "The plan was twenty thousand cars that year, and forty thousand the next.", 0.4),
 ("Bookings ran at six times what it planned to make.", None, 0.4),
 ("Suzuki, Bhargava recalls, was shocked.", None, 0.45),
 ("Its president, Toshihiro Suzuki, has since said that back then, Suzuki had no idea how big the Indian market would become.", None, 0.5),
 ("So why the rush?", None, 0.3),
 ("Two makers had shared the market for decades.", None, 0.35),
 ("Here was a new, light car that was cheap to run and to keep.", None, 0.5),
 ("Within five or six years, it was making more than one lakh cars a year, its first goal.", None, 0.4),
 ("Waiting lists stayed long: the plant could not expand further until the early nineties, because that needed foreign exchange.", None, 0.45),
 ("Autocar India later wrote that some buyers were willing to pay more than ₹1 lakh.",
  "Autocar India later wrote that some buyers were willing to pay more than one lakh rupees.", 0.45),
 ("And in 1987, a first lot of five hundred went abroad, to Hungary.",
  "And in nineteen eighty-seven, a first lot of five hundred went abroad, to Hungary.", 0.5),
 ("But where did all its parts come from?", None, CH),
]
T["T04_the_suppliers"] = [
 ("The first cars came as kits from Japan, assembled at Gurgaon.", None, 0.4),
 ("Then a phased plan set out to make more of the car in India, year by year.", None, 0.4),
 ("Parts makers set up to supply it, many of them helped by Maruti itself.", None, 0.4),
 ("Some from those years, like Bharat Seats and SKH Metals, are still partners, part-owned by Maruti.",
  "Some from those years, like Bharat Seats and S K H Metals, are still partners, part-owned by Maruti.", 0.45),
 ("Twenty-five years in, Maruti counted about 225 vendors, many of them listed on stock exchanges.",
  "Twenty-five years in, Maruti counted about two hundred and twenty-five vendors, many of them listed on stock exchanges.", 0.4),
 ("Today it buys from more than 450 direct suppliers.",
  "Today it buys from more than four hundred and fifty direct suppliers.", 0.4),
 ("Of every hundred rupees it spends on materials, about ninety-one go to suppliers in India.", None, 0.5),
 ("When the economy opened up, those parts makers became a base for global carmakers too, Maruti says.", None, 0.45),
 ("Bhargava says India's component makers now export more than $20 billion a year.",
  "Bhargava says India's component makers now export more than twenty billion dollars a year.", 0.5),
 ("Maruti also set up service points for owners outside the big cities.", None, 0.4),
 ("By the late nineties, Maruti had about 83% of India's car market.",
  "By the late nineties, Maruti had about eighty-three percent of India's car market.", 0.5),
 ("Then rivals arrived, and so did a question: who controls Maruti?", None, CH),
]
T["T05_control"] = [
 ("Remember the deal: Suzuki began with twenty-six percent.", None, 0.35),
 ("In 1987, it went to forty. By 1992, it was an equal partner, at fifty.",
  "In nineteen eighty-seven, it went to forty. By nineteen ninety-two, it was an equal partner, at fifty.", 0.5),
 ("In 1997, a dispute over the appointment of a senior executive went to arbitration. It was settled in 1998.",
  "In nineteen ninety-seven, a dispute over the appointment of a senior executive went to arbitration. It was settled in nineteen ninety-eight.", 0.45),
 ("Rivals kept coming. By 2000, Maruti's share had fallen to 56.8%.",
  "Rivals kept coming. By two thousand, Maruti's share had fallen to fifty-six point eight percent.", 0.45),
 ("Its edge, Bhargava says, was low cost of ownership and easy access to dealers.", None, 0.5),
 ("In May 2002, through a rights issue the government passed up, Suzuki took a majority: 54.2%.",
  "In May two thousand two, through a rights issue the government passed up, Suzuki took a majority: fifty-four point two percent.", 0.35),
 ("It paid the government a control premium of ₹1,000 crore.",
  "It paid the government a control premium of one thousand crore rupees.", 0.45),
 ("In June 2003, the government sold shares to the public, at ₹125 each.",
  "In June two thousand three, the government sold shares to the public, at one hundred and twenty-five rupees each.", 0.35),
 ("The offer was about ten times oversubscribed.", None, 0.4),
 ("Later, in two steps, it sold the rest to financial institutions.", None, 0.4),
 ("The last 10.27% went in May 2007, and the government left.",
  "The last ten point two seven percent went in May two thousand seven, and the government left.", 0.4),
 ("That year, the company was renamed Maruti Suzuki India.", None, 0.4),
 ("Suzuki's stake has since reached 58.53%.",
  "Suzuki's stake has since reached fifty-eight point five three percent.", 0.45),
 ("So control moved step by step, by agreement, over twenty years.", None, 0.5),
 ("And the little car that started it all? Its time was running out.", None, CH),
]
T["T06_the_end_and_the_lesson"] = [
 ("By 2010, Autocar India wrote, rising aspirations and its own sibling, the Alto, were pulling buyers away.",
  "By twenty ten, Autocar India wrote, rising aspirations and its own sibling, the Alto, were pulling buyers away.", 0.45),
 ("Maruti chose not to upgrade it for tighter emission rules, so from April 2010 it left thirteen big cities.",
  "Maruti chose not to upgrade it for tighter emission rules, so from April twenty ten it left thirteen big cities.", 0.5),
 ("On 18 January 2014, the last one left the Gurgaon plant: Firebrick Red, bound for a dealer in Shillong.",
  "On the eighteenth of January, twenty fourteen, the last one left the Gurgaon plant: Firebrick Red, bound for a dealer in Shillong.", 0.6),
 ("In about thirty years, some twenty-nine lakh had been made. About 2.4 lakh were exported.",
  "In about thirty years, some twenty-nine lakh had been made. About two point four lakh were exported.", 0.45),
 ("That's less than fifteen months of Maruti Suzuki's sales today.",
  "That is less than fifteen months of Maruti Suzuki's sales today.", 0.5),
 ("Why stop? Buyers wanted a more modern car, and new rules would have meant costly re-engineering.", None, 0.5),
 ("The company had outgrown its first car.", None, 0.6),
 ("In the year to March 2026, Maruti Suzuki sold 24,22,713 cars.",
  "In the year to March twenty twenty-six, Maruti Suzuki sold over twenty-four lakh cars.", 0.35),
 ("Its net sales were about ₹1.74 lakh crore, and its profit about ₹14,445 crore.",
  "Its net sales were about one point seven four lakh crore rupees, and its profit about fourteen thousand four hundred and forty-five crore.", 0.45),
 ("In the quarter to September 2026, it sold a record 6,96,654 cars, but its profit fell 26.9%.",
  "In the quarter to September twenty twenty-six, it sold a record six lakh ninety-six thousand cars, but its profit fell twenty-six point nine percent.", 0.5),
 ("On 29 December 2026, the stock market valued it at about ₹4.08 lakh crore.",
  "On the twenty-ninth of December, twenty twenty-six, the stock market valued it at about four point zero eight lakh crore rupees.", 0.4),
 ("Past results do not predict future returns.", None, 0.6),
 ("So what can an ordinary person honestly take from this?", None, 0.45),
 ("Size a product to what people can afford to buy, and to keep.", None, 0.35),
 ("Borrow the know-how you don't have.", "Borrow the know-how you do not have.", 0.35),
 ("Build the supply chain around you.", None, 0.35),
 ("And running cost and reliability matter as much as the price.", None, 0.5),
 ("In Bhargava's words, Maruti succeeded in growing because it actually met the real needs of the market.", None, 0.5),
 ("But be honest about the limits: a protected market, a government owner, reported tax help, and good timing.", None, 0.5),
 ("This is a survivor's story. A later people's car drew huge bookings too, and still failed.", None, 3.0),
 ("Forty thousand cars a year was once the whole country.", None, 0.45),
 ("Now it's about six days, built on one small car and many hands.",
  "Now it is about six days, built on one small car and many hands.", 0.6),
]


def build():
    takes, i = [], 1
    for take, rows in T.items():
        lines = []
        for text, spoken, gap in rows:
            lines.append(dict(id=i, text=text, spoken=spoken or text, hero="", typed="", gap_after=gap))
            i += 1
        takes.append(dict(take=take, lines=lines))
    return dict(title="Maruti 800 History: How a ₹47,500 Car Put India on Wheels", takes=takes, fact_notes=[])


if __name__ == "__main__":
    doc = build()
    words = {t["take"]: sum(len(l["spoken"].split()) for l in t["lines"]) for t in doc["takes"]}
    n = sum(len(t["lines"]) for t in doc["takes"])
    print("lines", n, "spoken words", sum(words.values()), words)
    ks = list(words)
    print("stages:", words[ks[0]], words[ks[1]] + words[ks[2]], words[ks[3]] + words[ks[4]], words[ks[5]])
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
        os.makedirs(os.path.dirname(P), exist_ok=True)
        json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
        print("wrote", P)
