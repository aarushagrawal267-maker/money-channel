"""Writes films/L035_infosys/script.json: text / spoken / gap_after of every line (stage 1). Hero / typed are set by
heroes35.py and fact_notes by notes35.py. Once the voice is built, do NOT re-run this (the voice is frozen)."""
import json, re, sys
P = "/home/user/money-channel/films/L035_infosys/script.json"
# (text, spoken or None (= text), gap_after)
T = {}
T["T01_start"] = [
 ("In 1981, Infosys started with ₹10,000 from Sudha Murty's savings.",
  "In nineteen eighty-one, Infosys started with ten thousand rupees from Sudha Murty's savings.", 0.6),
 ("In the year to March 2026, it took in that much revenue, on average, in under a fifth of a second.",
  "In the year to March twenty twenty-six, it took in that much revenue, on average, in under a fifth of a second.", 0.8),
 ("Seven founders then. 3,28,594 employees by March 2026.",
  "Seven founders then. Three lakh, twenty-eight thousand, five hundred and ninety-four employees by March twenty twenty-six.", 0.8),
 ("How did a company that waited a year for a telephone line get this big?", None, 0.5),
 ("And what can an ordinary person honestly copy from it?", None, 0.9),
 ("Nine years in, the founders nearly sold the whole thing. For how much?", None, 0.6),
 ("Its first share sale almost bombed. So what happened to someone who bought a hundred shares?", None, 0.6),
 ("And by 2000, about 270 of its employees were dollar millionaires.",
  "And by two thousand, about two hundred and seventy of its employees were dollar millionaires.", 0.35),
 ("The founders had kept themselves out of the plan that did it.", None, 1.3),
 ("It was registered in Pune on July 2nd, 1981, as Infosys Consultants Private Limited.",
  "It was registered in Pune on July the second, nineteen eighty-one, as Infosys Consultants Private Limited.", 0.5),
 ("Its seven founders were Narayana Murthy, Nandan Nilekani, N. S. Raghavan, S. Gopalakrishnan, K. Dinesh, S. D. Shibulal and Ashok Arora.",
  None, 0.7),
 ("In her own account, Sudha Murty had ₹10,250.",
  "In her own account, Sudha Murty had ten thousand two hundred and fifty rupees.", 0.4),
 ("She gave ₹10,000 of it to her husband, Narayana Murthy, to start the company.",
  "She gave ten thousand of it to her husband, Narayana Murthy, to start the company.", 0.5),
 ("\"I took a little bit of risk,\" she said in 2024.",
  "I took a little bit of risk, she said, in twenty twenty-four.", 0.4),
 ("She assumed she would write it off, whether he succeeded or not.", None, 0.6),
 ("That was about $1,100 at the time: a start, not a fortune.",
  "That was about eleven hundred dollars at the time: a start, not a fortune.", 0.6),
 ("What came next was years of waiting.", None, 2.8),
]
T["T02_wait"] = [
 ("By 1983, the company was based in Bengaluru, then Bangalore.",
  "By nineteen eighty-three, the company was based in Bengaluru, then Bangalore.", 0.45),
 ("N. S. Raghavan, Murthy wrote, was employee Number One.", None, 0.35),
 ("And the first ever chauffeur of an Infosys vehicle: a rented Vespa scooter.", None, 0.6),
 ("Three founders spent years in the United States.", None, 0.3),
 ("Nandan Nilekani on marketing, until 1987. K. Dinesh and S. D. Shibulal on projects, for about a decade.",
  "Nandan Nilekani on marketing, until nineteen eighty-seven. K. Dinesh and S. D. Shibulal on projects, for about a decade.", 0.5),
 ("They paid their way, Murthy said, by collecting advances from customers.", None, 0.6),
 ("At home, everything took time. In Murthy's words, a telephone connection took a year.", None, 0.35),
 ("A licence to import a computer took two years.", None, 0.35),
 ("Even foreign currency for a work trip took about fifteen days.", None, 0.5),
 ("He later called those first ten years interminable and frustrating.", None, 0.35),
 ("They kept their heads above water, he said, but they were floundering.", None, 0.7),
 ("Then, in 1990, an outside investor was ready to buy the company.",
  "Then, in nineteen ninety, an outside investor was ready to buy the company.", 0.35),
 ("For $1 million.", "For one million dollars.", 0.7),
 ("According to Forbes India, the other founders wanted to sell.", None, 0.35),
 ("Murthy offered to buy them out, even though he didn't have the money.", None, 0.5),
 ("They did not sell.", None, 0.6),
 ("A year later, the rules changed.", None, 2.8),
]
T["T03_issue"] = [
 ("In 1991 came India's economic reforms.", "In nineteen ninety-one came India's economic reforms.", 0.35),
 ("Murthy called them the lifeboat that rescued Infosys.", None, 0.35),
 ("Infosys's own filings still say it benefited from the liberalisation that began then.", None, 0.6),
 ("In February 1993, Infosys offered its shares to the public, at ₹95 each.",
  "In February nineteen ninety-three, Infosys offered its shares to the public, at ninety-five rupees each.", 0.35),
 ("That was ₹10 of face value, plus a premium of ₹85.",
  "That was ten rupees of face value, plus a premium of eighty-five.", 0.35),
 ("About $3 a share, at the exchange rate of the time.",
  "About three dollars a share, at the exchange rate of the time.", 0.5),
 ("Business Today later wrote that the issue almost bombed.", None, 0.3),
 ("Investors thought the premium too high for an obscure company.", None, 0.4),
 ("It scraped through, the magazine said, after Morgan Stanley picked up 13% of the company.",
  "It scraped through, the magazine said, after Morgan Stanley picked up thirteen percent of the company.", 0.5),
 ("In Forbes India's account, the issue was undersubscribed, and the bank that ran it had to convince investors.", None, 0.5),
 ("It raised about $4.4 million, around ₹13 crore at the time.",
  "It raised about four point four million dollars, around thirteen crore rupees at the time.", 0.5),
 ("The shares began trading in June 1993.", "The shares began trading in June nineteen ninety-three.", 0.35),
 ("A hundred of them had cost ₹9,500. Keep them in mind.",
  "A hundred of them had cost nine thousand five hundred rupees. Keep them in mind.", 0.6),
 ("The same year, Infosys acquired land in Electronics City, Bengaluru: about five acres.", None, 0.5),
 ("What it built there was a way of working.", None, 2.8),
]
T["T04_model"] = [
 ("Infosys called it the Global Delivery Model.", None, 0.35),
 ("Split each project into parts.", None, 0.25),
 ("Do some of the work at the client's own site, and most of it in India, at the same time.", None, 0.5),
 ("By its own count, about two thirds of the work it charged clients for was done in India.", None, 0.5),
 ("And most clients were abroad: about 82% of revenue came from North America.",
  "And most clients were abroad: about eighty-two percent of revenue came from North America.", 0.6),
 ("In the year to March 1994, revenue was about $9.5 million.",
  "In the year to March nineteen ninety-four, revenue was about nine and a half million dollars.", 0.35),
 ("Four years later, about $68 million.", "Four years later, about sixty-eight million dollars.", 0.35),
 ("Over those four years, its IT professionals went from about 480 to about 2,200.",
  "Over those four years, its I T professionals went from about four hundred and eighty to about two thousand two hundred.", 0.4),
 ("The year after, revenue reached about $121 million.",
  "The year after, revenue reached about a hundred and twenty-one million dollars.", 0.6),
 ("Some of it was timing: Y2K work, fixing old computer systems before the new century.",
  "Some of it was timing: Y two K work, fixing old computer systems before the new century.", 0.35),
 ("At one point, that was nearly a quarter of revenue.", None, 0.35),
 ("Two years later, about 6%. It helped, then it faded.", "Two years later, about six percent. It helped, then it faded.", 0.7),
 ("But the boldest idea was not about clients. It was about who owned the company.", None, 2.8),
]
T["T05_share"] = [
 ("In 1994, Infosys started one of the first employee stock option plans in India.",
  "In nineteen ninety-four, Infosys started one of the first employee stock option plans in India.", 0.35),
 ("Employees could buy shares at ₹100 each, well below the market price, vesting over five years.",
  "Employees could buy shares at a hundred rupees each, well below the market price, vesting over five years.", 0.35),
 ("The founders could not join it.", None, 0.6),
 ("From fiscal 1995, it also reported under US accounting rules, one of the first Indian companies to do so.",
  "From fiscal nineteen ninety-five, it also reported under American accounting rules, one of the first Indian companies to do so.", 0.3),
 ("And from fiscal 1998, audited results every quarter.", "And from fiscal nineteen ninety-eight, audited results every quarter.", 0.6),
 ("In March 1999, it listed on Nasdaq.", "In March nineteen ninety-nine, it listed on Nasdaq.", 0.3),
 ("The first India-registered company to be listed on a stock exchange in the United States.", None, 0.4),
 ("It raised about $70 million, and that month it never traded below its $34 offer price.",
  "It raised about seventy million dollars, and that month it never traded below its thirty-four dollar offer price.", 0.6),
 ("By April 2000, Infosys said it had around 270 dollar millionaires in its workforce.",
  "By April two thousand, Infosys said it had around two hundred and seventy dollar millionaires in its workforce.", 0.35),
 ("Its letter to shareholders called the plan a huge success.", None, 0.35),
 ("And people stayed: staff turnover that year was 9.2%.", "And people stayed: staff turnover that year was nine point two percent.", 0.5),
 ("By March 2001, 99 of every 100 employees had been offered stock options.",
  "By March two thousand one, ninety-nine of every hundred employees had been offered stock options.", 0.35),
 ("The founders on its board stayed out of all three plans, by their own choice.", None, 0.7),
 ("In the year to March 2004, revenue passed $1 billion, 23 years after the start.",
  "In the year to March two thousand four, revenue passed one billion dollars, twenty-three years after the start.", 0.35),
 ("Employees got a one-time incentive for it: about $23 million in all.",
  "Employees got a one-time incentive for it: about twenty-three million dollars in all.", 0.6),
 ("More than twenty years on, here is where it stands.", None, 2.8),
]
T["T06_today"] = [
 ("In August 2021, its market value passed $100 billion, the fourth Indian company to get there.",
  "In August twenty twenty-one, its market value passed one hundred billion dollars, the fourth Indian company to get there.", 0.4),
 ("In the year to March 2026, revenue was nearly ₹1.8 lakh crore, about $20.2 billion.",
  "In the year to March twenty twenty-six, revenue was nearly one point eight lakh crore rupees, about twenty point two billion dollars.", 0.3),
 ("Profit was about ₹29,500 crore.", "Profit was about twenty-nine thousand five hundred crore rupees.", 0.4),
 ("But growth has slowed: in October, it forecast just 1% to 2% for this financial year.",
  "But growth has slowed: in October, it forecast just one to two percent for this financial year.", 0.5),
 ("By the close on 28 December 2026, its market value was about ₹4.4 lakh crore.",
  "By the close on December twenty-eighth, twenty twenty-six, its market value was about four point four lakh crore rupees.", 0.3),
 ("In dollars, less than half that peak.", None, 0.7),
 ("And those hundred shares from the first share sale?", None, 0.4),
 ("Through bonus shares and a split, they became 1,02,400 shares.",
  "Through bonus shares and a split, they became one lakh two thousand four hundred shares.", 0.35),
 ("At that close, about ₹11.2 crore, counting price alone.",
  "At that close, about eleven point two crore rupees, counting price alone.", 0.5),
 ("But that is a survivor's story: most companies that listed that year did not do this.", None, 0.35),
 ("And even this share fell about 35% between mid-January and late December 2026.",
  "And even this share fell about thirty-five percent between mid-January and late December twenty twenty-six.", 0.8),
 ("So what can anyone actually take from this?", None, 0.5),
 ("One: share ownership with the people who build the value.", None, 0.35),
 ("Two: patience. Twelve years to the share sale. Twenty-three to a billion dollars.", None, 0.35),
 ("Three: open books build trust.", None, 0.35),
 ("Four: sell a skill to a bigger market.", None, 0.6),
 ("What no one can copy is the timing: the reforms, Y2K, the internet boom.",
  "What no one can copy is the timing: the reforms, Y two K, the internet boom.", 0.35),
 ("And most start-ups from those years never became anything like this.", None, 0.35),
 ("Past returns do not predict future returns.", None, 3.6),
 ("Ten thousand rupees from her savings, at the start.", None, 0.5),
 ("And a company that shared itself with the people who built it.", None, 1.0),
]
old = {}
try:
    for t in json.load(open(P))["takes"]:
        for l in t["lines"]:
            old[l["id"]] = l
except Exception:
    pass
takes, i = [], 0
for tk, lines in T.items():
    out = []
    for text, spoken, gap in lines:
        i += 1
        o = old.get(i, {})
        out.append(dict(id=i, text=text, spoken=spoken or text, hero=o.get("hero") or "PLAN", typed=o.get("typed", ""),
                        gap_after=gap))
    takes.append(dict(take=tk, lines=out))
doc = dict(title="How Infosys Started With ₹10,000, and Who Got Rich", takes=takes, fact_notes=[])
try:
    doc["fact_notes"] = json.load(open(P)).get("fact_notes", [])
except Exception:
    pass
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
tot = 0
for t in takes:
    w = sum(len(re.findall(r"[A-Za-z']+", l["spoken"])) for l in t["lines"])
    tot += w
    print(f"{t['take']:12s} lines {t['lines'][0]['id']:3d}-{t['lines'][-1]['id']:3d}  {w:4d} spoken words")
print("total spoken words", tot, "lines", i)
for t in takes:
    for l in t["lines"]:
        n = len(l["text"].split())
        if n > 22: print("LONG", l["id"], n)
        if re.search(r"\d", l["spoken"]): print("DIGIT", l["id"])
