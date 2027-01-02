"""L045_car_true_cost: write script.json's text / spoken / gap_after (stage 1). Do NOT re-run once the voice is frozen.

Facts ONLY from pipeline/specs/L045_car_true_cost_research.py (asserted in facts.py). Numbers as words in `spoken`, US style,
one style through the film ("seven hundred seventy-three dollars", "twelve thousand, eight hundred sixty-three dollars",
"six point three six percent", "four dollars and fifteen cents"). Years: "twenty nineteen", "twenty twenty-one", "twenty twenty-five",
"twenty twenty-six".
VOICE (research CARE / VOICE): "AAA" -> "Triple A" (text keeps AAA); "iSeeCars" -> "Eye-See-Cars" (the name test: medium.en heard
"iSeeCars"); "US" not "U.S."; "EIA" -> "the Energy Information Administration"; "BLS" -> "the Bureau of Labor Statistics"; "APR" is
never said (interest rate / rate); "MSRP" is never said; "20/4/10" -> "twenty, four, ten".
TIME_SENSITIVE: the KBB price and Cox's used listing price are DATED and ROUNDED in the voice ("In November 2026 ... about $51,000",
"about $27,000"); the screen carries the exact figure with "AS FIRST PUBLISHED". Experian "in the third quarter of 2026" (line 2; IV
says "the same third quarter"). Gasoline "In November" (the screen: EIA · NOV 2026). Never today / now / currently / this year /
latest / right now about a figure.
CARE: payment and cost never added (line 6); the AAA cost always with "a new car, five years, 75,000 miles" (line 5 voice; screen
every time); no advice as instructions (VI asks questions); no brands; no shaming; no politics; ILLUSTRATIONs said as such.
Chronology lint (make_beats: any 4-digit 1000-2099 number in `text` is a year; take 1 is exempt): after take 1 the only years in
`text` are 2025 (V, line 63) and 2025 (VI, line 76): non-decreasing. II says "In November" and IV "the same third quarter" for that.
Hero / typed are written by heroes45.py (run it after this, then make_beats.py).
"""
import json
import pathlib
import re
import sys

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L045_car_true_cost/script.json")
TITLE = "How Much Does a New Car Really Cost? $1,072 a Month"
ISC = "Eye-See-Cars"          # the name test's choice for iSeeCars (see STATE.md "The voice")


def sp(s):
    return s.replace("{ISC}", ISC)


T = [
 ("T1_hook_price", [   # HOOK + I · THE PRICE OF GETTING IN (stage 1)
  ("The average new-car loan payment: $773 a month.",
   "The average new-car loan payment: seven hundred seventy-three dollars a month.", 0.35),
  ("That's in the third quarter of 2026, according to Experian. It's the number most people shop by.",
   "That's in the third quarter of twenty twenty-six, according to Experian. It's the number most people shop by.", 0.40),
  ("Next to it: the full cost of owning and running an average new car.",
   "Next to it: the full cost of owning and running an average new car.", 0.30),
  ("AAA puts it at $1,072 a month.",
   "Triple A puts it at one thousand seventy-two dollars a month.", 0.35),
  ("That's from AAA's 2026 study, for a new car kept five years and driven 75,000 miles.",
   "That's from Triple A's twenty twenty-six study, for a new car kept five years and driven seventy-five thousand miles.", 0.40),
  ("They measure different things, so they're never added together.",
   "They measure different things, so they're never added together.", 0.35),
  ("But the full cost is almost 40 percent more than the payment.",
   "But the full cost is almost forty percent more than the payment.", 0.40),
  ("And about a third of it never arrives as a bill. No due date, no reminder.",
   "And about a third of it never arrives as a bill. No due date, no reminder.", 0.55),
  ("Stretching a loan makes the payment smaller. What does it make bigger?",
   "Stretching a loan makes the payment smaller. What does it make bigger?", 0.45),
  ("And is a used car really cheaper? The math is closer than most people think.",
   "And is a used car really cheaper? The math is closer than most people think.", 0.50),
  ("Every figure here is US data, with its date and its source.",
   "Every figure here is US data, with its date and its source.", 0.40),
  ("First, the price of getting in.",
   "First, the price of getting in.", 0.55),
  ("In November 2026, the average new vehicle sold for about $51,000, by Kelley Blue Book's figures.",
   "In November twenty twenty-six, the average new vehicle sold for about fifty-one thousand dollars, by Kelley Blue Book's figures.", 0.40),
  ("In December 2019, it was about $39,000.",
   "In December twenty nineteen, it was about thirty-nine thousand.", 0.30),
  ("By December 2021, about $47,000: a record at the time.",
   "By December twenty twenty-one, about forty-seven thousand: a record at the time.", 0.35),
  ("So since 2019, the price is up about 31 percent, in dollars.",
   "So since twenty nineteen, the price is up about thirty-one percent, in dollars.", 0.35),
  ("But prices in general rose about 31 percent too.",
   "But prices in general rose about thirty-one percent too.", 0.40),
  ("In November 2026 dollars, the 2019 average comes to about $51,000 as well.",
   "In November twenty twenty-six dollars, the twenty nineteen average comes to about fifty-one thousand as well.", 0.35),
  ("So after inflation, the price is about level with 2019, and about 10 percent below the 2021 peak.",
   "So after inflation, the price is about level with twenty nineteen, and about ten percent below the twenty twenty-one peak.", 0.50),
  ("What changed is how it's paid.",
   "What changed is how it's paid.", 0.35),
  ("Experian's average new-car payment was $553 in the third quarter of 2019. By 2026, it was up about 40 percent.",
   "Experian's average new-car payment was five hundred fifty-three dollars in the third quarter of twenty nineteen. By twenty twenty-six, it was up about forty percent.", 0.45),
  ("And used? In November 2026, the average used listing price was about $27,000, Cox Automotive reported.",
   "And used? In November twenty twenty-six, the average used listing price was about twenty-seven thousand dollars, Cox Automotive reported.", 0.45),
  ("So what does a car cost once it's in the driveway?",
   "So what does a car cost once it's in the driveway?", 2.80),
 ]),
 ("T2_whole_bill", [   # II · THE WHOLE BILL, IN PARTS (stage 2)
  ("AAA's study adds up every part of owning a new car, year by year.",
   "Triple A's study adds up every part of owning a new car, year by year.", 0.40),
  ("Insurance: $2,098, for full coverage and an experienced driver with no accidents.",
   "Insurance: two thousand, ninety-eight dollars, for full coverage and an experienced driver with no accidents.", 0.40),
  ("Fuel: $2,598, with gas priced at $4.15 a gallon.",
   "Fuel: two thousand, five hundred ninety-eight dollars, with gas priced at four dollars and fifteen cents a gallon.", 0.35),
  ("In November, regular gasoline averaged $3.82, says the Energy Information Administration.",
   "In November, regular gasoline averaged three dollars and eighty-two cents, says the Energy Information Administration.", 0.40),
  ("Maintenance, repairs and tires: $1,760.",
   "Maintenance, repairs and tires: one thousand, seven hundred sixty dollars.", 0.30),
  ("Interest on the loan: $1,184.",
   "Interest on the loan: one thousand, one hundred eighty-four dollars.", 0.30),
  ("License, registration and taxes: $802.",
   "License, registration and taxes: eight hundred two dollars.", 0.40),
  ("And one more block, the largest: $4,422, with no bill at all.",
   "And one more block, the largest: four thousand, four hundred twenty-two dollars, with no bill at all.", 0.45),
  ("Altogether, $12,863 a year. That's about $35 a day, or 86 cents a mile.",
   "Altogether, twelve thousand, eight hundred sixty-three dollars a year. That's about thirty-five dollars a day, or eighty-six cents a mile.", 0.45),
  ("It swings with the car: from $9,259 a year for a small sedan to $16,449 for a half-ton pickup.",
   "It swings with the car: from nine thousand, two hundred fifty-nine dollars a year for a small sedan to sixteen thousand, four hundred forty-nine for a half-ton pickup.", 0.40),
  ("And with the miles: $10,992 at 10,000 miles a year, $14,799 at 20,000.",
   "And with the miles: ten thousand, nine hundred ninety-two dollars at ten thousand miles a year, fourteen thousand, seven hundred ninety-nine at twenty thousand.", 0.45),
  ("Electric, gas or hybrid? For medium sedans, AAA put fuel at about $713 a year for electric, against $2,215 for gas.",
   "Electric, gas or hybrid? For medium sedans, Triple A put fuel at about seven hundred thirteen dollars a year for electric, against two thousand, two hundred fifteen for gas.", 0.40),
  ("Yet the electric car's total was the highest: $13,662, against $10,582 for gas and $10,204 for a hybrid.",
   "Yet the electric car's total was the highest: thirteen thousand, six hundred sixty-two dollars, against ten thousand, five hundred eighty-two for gas and ten thousand, two hundred four for a hybrid.", 0.45),
  ("The fuel saving was real. The biggest difference was another part: the block with no bill.",
   "The fuel saving was real. The biggest difference was another part: the block with no bill.", 2.80),
 ]),
 ("T3_no_bill", [   # III · THE COST WITH NO BILL (stage 2)
  ("It's depreciation: the gap between what a car cost and what it's worth when it goes.",
   "It's depreciation: the gap between what a car cost and what it's worth when it goes.", 0.40),
  ("AAA puts it at $4,422 a year: $22,110 over five years.",
   "Triple A puts it at four thousand, four hundred twenty-two dollars a year: twenty-two thousand, one hundred ten over five years.", 0.40),
  ("That's about a third of the total, the largest part.",
   "That's about a third of the total, the largest part.", 0.40),
  ("It never arrives as a bill. It's paid when the car is sold, traded or written off.",
   "It never arrives as a bill. It's paid when the car is sold, traded or written off.", 0.50),
  ("Kelley Blue Book's average table leaves 84 percent of the value after one year.",
   "Kelley Blue Book's average table leaves eighty-four percent of the value after one year.", 0.35),
  ("72 percent after two, 61 after three, and 45 after five.",
   "Seventy-two percent after two, sixty-one after three, and forty-five after five.", 0.45),
  ("Other measures differ. iSeeCars put the average loss after five years at 41.8 percent, from asking prices.",
   "Other measures differ. {ISC} put the average loss after five years at forty-one point eight percent, from asking prices.", 0.40),
  ("And by model, it ranged from 9.6 to 63.1 percent.",
   "And by model, it ranged from nine point six to sixty-three point one percent.", 0.45),
  ("So there's no single true number. There's a range, and it's wide.",
   "So there's no single true number. There's a range, and it's wide.", 0.45),
  ("And then there's the loan.",
   "And then there's the loan.", 2.80),
 ]),
 ("T4_loan", [   # IV · THE LOAN (stage 3)
  ("In the same third quarter, Experian's average new-car loan was $43,898.",
   "In the same third quarter, Experian's average new-car loan was forty-three thousand, eight hundred ninety-eight dollars.", 0.35),
  ("At 6.36 percent, for about 69 months.",
   "At six point three six percent, for about sixty-nine months.", 0.40),
  ("More than a third of new loans, 35.5 percent, ran longer than six years.",
   "More than a third of new loans, thirty-five point five percent, ran longer than six years.", 0.35),
  ("Two years earlier, it was 29 percent.",
   "Two years earlier, it was twenty-nine percent.", 0.40),
  ("And about one in five new-car loan payments was $1,000 or more.",
   "And about one in five new-car loan payments was one thousand dollars or more.", 0.45),
  ("Take that average loan, at one rate for every term. An illustration: real rates vary.",
   "Take that average loan, at one rate for every term. An illustration: real rates vary.", 0.40),
  ("Over 48 months, it's $1,038 a month, and $5,936 in interest.",
   "Over forty-eight months, it's one thousand thirty-eight dollars a month, and five thousand, nine hundred thirty-six in interest.", 0.35),
  ("Over 72 months, $735 a month, and $9,022 in interest.",
   "Over seventy-two months, seven hundred thirty-five dollars a month, and nine thousand, twenty-two in interest.", 0.35),
  ("Over 84 months, $649 a month: $389 less than on 48.",
   "Over eighty-four months, six hundred forty-nine dollars a month: three hundred eighty-nine less than on forty-eight.", 0.35),
  ("But $10,609 in interest: $4,673 more.",
   "But ten thousand, six hundred nine dollars in interest: four thousand, six hundred seventy-three more.", 0.45),
  ("A smaller payment. A bigger total.",
   "A smaller payment. A bigger total.", 0.50),
  ("Meanwhile, the car loses value. On the long loan, its worth stays only a little above what's owed, for years.",
   "Meanwhile, the car loses value. On the long loan, its worth stays only a little above what's owed, for years.", 0.40),
  ("Sell or trade it early, and any shortfall can roll into the next loan.",
   "Sell or trade it early, and any shortfall can roll into the next loan.", 0.45),
  ("So where does all of this sit in a household budget?",
   "So where does all of this sit in a household budget?", 2.80),
 ]),
 ("T5_budget_used", [   # V · THE BUDGET AND THE USED-CAR QUESTION (stage 3)
  ("In 2025, transportation took 16.5 percent of the average US household's spending, the Bureau of Labor Statistics found.",
   "In twenty twenty-five, transportation took sixteen point five percent of the average US household's spending, the Bureau of Labor Statistics found.", 0.40),
  ("That's $13,492 a year, about $1,124 a month: second only to housing.",
   "That's thirteen thousand, four hundred ninety-two dollars a year, about one thousand, one hundred twenty-four a month: second only to housing.", 0.40),
  ("That average spans every household, new cars and old, with 1.9 vehicles each.",
   "That average spans every household, new cars and old, with one point nine vehicles each.", 0.40),
  ("So one new car, by AAA's measure, costs about as much as the average household spends on all its transport.",
   "So one new car, by Triple A's measure, costs about as much as the average household spends on all its transport.", 0.50),
  ("Then, the used-car question. An illustration, with every assumption on screen.",
   "Then, the used-car question. An illustration, with every assumption on screen.", 0.35),
  ("The same type of car, bought three years old, then kept five years and 75,000 miles.",
   "The same type of car, bought three years old, then kept five years and seventy-five thousand miles.", 0.40),
  ("New, on AAA's numbers: $64,315 over those five years.",
   "New, on Triple A's numbers: sixty-four thousand, three hundred fifteen dollars over those five years.", 0.35),
  ("Used: $55,401. About $9,300 less depreciation, but $396 more interest, at the used-car rate.",
   "Used: fifty-five thousand, four hundred one. About nine thousand, three hundred less depreciation, but three hundred ninety-six more interest, at the used-car rate.", 0.40),
  ("If its repairs run 50 percent higher, the gap halves. If they double, it's gone.",
   "If its repairs run fifty percent higher, the gap halves. If they double, it's gone.", 0.45),
  ("So what can anyone honestly take from all this?",
   "So what can anyone honestly take from all this?", 2.80),
 ]),
 ("T6_take", [   # VI · HONEST LIMITS, AND WHAT YOU CAN TAKE + FINALE (stage 4)
  ("First, the limits. These are averages, and AAA itself says actual driving costs vary.",
   "First, the limits. These are averages, and Triple A itself says actual driving costs vary.", 0.35),
  ("The place, the driver, the model and the miles all move them.",
   "The place, the driver, the model and the miles all move them.", 0.40),
  ("And the figures move. Kelley Blue Book publishes a new average price every month, so each figure here carries its date.",
   "And the figures move. Kelley Blue Book publishes a new average price every month, so each figure here carries its date.", 0.45),
  ("And a car can earn its cost. In 2025, 69.8 percent of US workers drove alone to work.",
   "And a car can earn its cost. In twenty twenty-five, sixty-nine point eight percent of US workers drove alone to work.", 0.35),
  ("3.8 percent took public transportation. For many, a car is part of how income gets earned.",
   "Three point eight percent took public transportation. For many, a car is part of how income gets earned.", 0.45),
  ("Still, a cost gap adds up. Take the used-car gap from before: $149 a month.",
   "Still, a cost gap adds up. Take the used-car gap from before: one hundred forty-nine dollars a month.", 0.35),
  ("Set aside for five years, it's $8,914 before any growth, or about $9,849 at an assumed 4 percent a year.",
   "Set aside for five years, it's eight thousand, nine hundred fourteen dollars before any growth, or about nine thousand, eight hundred forty-nine at an assumed four percent a year.", 0.35),
  ("That's arithmetic, not a promise. Most of that pile is the money itself.",
   "That's arithmetic, not a promise. Most of that pile is the money itself.", 0.50),     # re-voiced by splice45 (stamp rule 5)
  ("Rules of thumb exist. A commonly cited one is called 20/4/10, and its versions differ.",
   "Rules of thumb exist. A commonly cited one is called twenty slash four slash ten, and its versions differ.", 0.40),
  ("As an illustration on these averages, its payment-only version points to a gross income of about $116,000 a year.",
   "As an illustration on these averages, its payment-only version points to a gross income of about one hundred sixteen thousand dollars a year.", 0.40),
  ("That's above the average household's income before taxes.",
   "That's above the average household's income before taxes.", 0.50),
  ("So no rules here. Just questions worth asking.",
   "So no rules here. Just questions worth asking.", 0.45),
  ("What's the total cost, not just the payment?",
   "What's the total cost, not just the payment?", 0.40),
  ("What's the total interest at each loan length?",
   "What's the total interest at each loan length?", 0.40),
  ("What will the car be worth when the loan ends?",
   "What will the car be worth when the loan ends?", 0.40),
  ("What will insurance cost for this car and this driver?",
   "What will insurance cost for this car and this driver?", 0.40),
  ("What do your own miles cost?",
   "What do your own miles cost?", 0.40),
  ("And how long will you keep it?",
   "And how long will you keep it?", 3.00),
  ("The payment people shop by was $773 a month.",
   "The payment people shop by was seven hundred seventy-three dollars a month.", 0.40),
  ("The full cost was $1,072, in six parts.",
   "The full cost was one thousand seventy-two dollars, in six parts.", 0.45),
  ("And the biggest part never sent a bill.",
   "And the biggest part never sent a bill.", 0.0),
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
ban = re.compile(r"\b(today|now|currently|this year|this month|right now|latest|we|our|us|should|must|buy used|don't lease|"
                 r"refinance|pre-approved|waste)\b", re.I)
for t in takes:
    for l in t["lines"]:
        m = [w for w in ban.findall(l["spoken"]) if w != "US"]
        if m:
            print("  CHECK", l["id"], m, l["spoken"][:70])
long_ = [(l["id"], len(l["text"].split())) for t in takes for l in t["lines"] if len(l["text"].split()) > 22]
assert not long_, long_
yrs = []
for t in takes[1:]:
    for l in t["lines"]:
        yrs += [(l["id"], int(y)) for y in re.findall(r"\b(1[0-9]{3}|20[0-9]{2})\b", l["text"])]
assert all(a[1] <= b[1] for a, b in zip(yrs, yrs[1:])), yrs
print("  years after take 1:", yrs)
