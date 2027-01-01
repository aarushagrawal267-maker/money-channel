"""L042_india_salary: write script.json's text / spoken / gap_after (stage 1). Do NOT re-run once the voice is frozen.

Facts ONLY from pipeline/specs/L042_india_salary_research.py (asserted in facts.py). Numbers as words in `spoken`, Indian style,
one style through the film. VOICE RULES (TIME_SENSITIVE): never "today / now / currently / this year" about a tax rule or an
earnings figure; "for the tax years 2025-26 and 2026-27"; "the latest annual survey, January to December 2025, released in
March 2026"; never "July 2024 to June 2025". "the Periodic Labour Force Survey" once, then "the survey"; "the statistics ministry"
for MoSPI; no "PLFS", "MoSPI", "CPI", "ITR", "NCO", "CWS", "ps+ss" aloud. One global aside per chapter at most.
Chronology lint: after take 1, 4-digit years in `text` only move forward (chapter order I three worlds, II average vs typical,
III nominal vs real, IV what moves earnings, V the tax mirror, VI questions); dates the voice does not need are ON SCREEN only.
Hero / typed are written by heroes42.py (run it after this, then make_beats.py).
"""
import json
import pathlib
import re
import sys

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L042_india_salary/script.json")

T = [
 ("T1_hook_three_worlds", [   # HOOK + I · THREE WORLDS OF WORK (stage 1)
  ("India's official average salary: ₹22,699 a month.",
   "India's official average salary: twenty-two thousand, six hundred and ninety-nine rupees a month.", 0.40),
  ("It comes from the latest annual Periodic Labour Force Survey: January to December 2025, released in March 2026.",
   "It comes from the latest annual Periodic Labour Force Survey: January to December twenty twenty-five, released in March twenty twenty-six.", 0.45),
  ("But picture India's workers as a hundred people.",
   "But picture India's workers as a hundred people.", 0.35),
  ("Fewer than one in four of them has a regular wage or salaried job.",
   "Fewer than one in four of them has a regular wage or salaried job.", 0.40),
  ("That average is theirs alone.",
   "That average is theirs alone.", 0.70),
  ("So what do the other three in four earn, and why can't they share one chart?",
   "So what do the other three in four earn, and why can't they share one chart?", 0.40),
  ("Even among the salaried, is the average typical?",
   "Even among the salaried, is the average typical?", 0.40),
  ("And pay rose every year. But did it beat prices?",
   "And pay rose every year. But did it beat prices?", 0.90),
  ("Start with the three worlds of work.",
   "Start with the three worlds of work.", 0.45),
  ("On average in 2025, about 61.6 crore people aged fifteen and over were working: some 616 million.",
   "On average in twenty twenty-five, about sixty-one point six crore people aged fifteen and over were working: some six hundred and sixteen million.", 0.40),
  ("So each of the hundred stands for about 62 lakh people.",
   "So each of the hundred stands for about sixty-two lakh people.", 0.50),
  ("The biggest world: fifty-six in a hundred are self-employed.",
   "The biggest world: fifty-six in a hundred are self-employed.", 0.35),
  ("Most work on their own account or employ others; about sixteen in a hundred help, unpaid, in a family enterprise.",
   "Most work on their own account or employ others; about sixteen in a hundred help, unpaid, in a family enterprise.", 0.40),
  ("Twenty in a hundred do casual labour, paid for the days they work.",
   "Twenty in a hundred do casual labour, paid for the days they work.", 0.40),
  ("And twenty-four have a regular wage or salary.",
   "And twenty-four have a regular wage or salary.", 0.60),
  ("Each world measures its money differently.",
   "Each world measures its money differently.", 0.40),
  ("Salaried workers report the last calendar month's pay: ₹22,699, on average.",
   "Salaried workers report the last calendar month's pay: twenty-two thousand, six hundred and ninety-nine rupees, on average.", 0.40),
  ("The self-employed report gross earnings for the last thirty days: ₹14,861.",
   "The self-employed report gross earnings for the last thirty days: fourteen thousand, eight hundred and sixty-one rupees.", 0.40),
  ("Casual labourers report earnings per day worked: ₹453.",
   "Casual labourers report earnings per day worked: four hundred and fifty-three rupees.", 0.55),
  ("A month, thirty days of gross earnings, a single day.",
   "A month, thirty days of gross earnings, a single day.", 0.40),
  ("Days worked vary, so a day's wage is not a month's pay.",
   "Days worked vary, so a day's wage is not a month's pay.", 0.40),
  ("These three can never be added, averaged, or put on one scale.",
   "These three can never be added, averaged, or put on one scale.", 0.60),
  ("Place changes the mix: in cities, about forty-eight workers in a hundred are salaried; in villages, about fourteen.",
   "Place changes the mix: in cities, about forty-eight workers in a hundred are salaried; in villages, about fourteen.", 0.45),
  ("So the other three in four earn in other ways, by other measures.",
   "So the other three in four earn in other ways, by other measures.", 0.40),
  ("Now, inside the salaried world: how typical is its average?",
   "Now, inside the salaried world: how typical is its average?", 2.80),
 ]),
 ("T2_average_typical", [     # II · AVERAGE VS TYPICAL (stage 2)
  ("An average adds everyone up and divides, so a few big earners can pull it up.",
   "An average adds everyone up and divides, so a few big earners can pull it up.", 0.40),
  ("Split the salaried by job, and the group averages run from ₹12,270 a month to ₹50,408.",
   "Split the salaried by job, and the group averages run from twelve thousand, two hundred and seventy rupees a month to fifty thousand, four hundred and eight.", 0.40),
  ("Elementary occupations at the bottom, managers at the top: about four times apart.",
   "Elementary occupations at the bottom, managers at the top: about four times apart.", 0.40),
  ("Five of the nine groups sit below the overall average.",
   "Five of the nine groups sit below the overall average.", 0.40),
  ("These are self-reported, and the survey warns they may be subject to high sampling fluctuations.",
   "These are self-reported, and the survey warns they may be subject to high sampling fluctuations.", 0.45),
  ("And the statistics ministry publishes averages, not medians: the earner in the middle.",
   "And the statistics ministry publishes averages, not medians: the earner in the middle.", 0.50),
  ("For the middle, there is a research estimate: the World Inequality Lab's, for 2022-23.",
   "For the middle, there is a research estimate: the World Inequality Lab's, for twenty twenty-two to twenty-three.", 0.40),
  ("It measures income per adult, before tax: not salary.",
   "It measures income per adult, before tax: not salary.", 0.40),
  ("The average adult: about ₹2.35 lakh a year.",
   "The average adult: about two point three five lakh rupees a year.", 0.40),
  ("The adult exactly in the middle, the median: about ₹1.05 lakh.",
   "The adult exactly in the middle, the median: about one point zero five lakh.", 0.40),
  ("The average is more than twice the median.",
   "The average is more than twice the median.", 0.45),
  ("In the researchers' words, one would have to be at nearly the 90th percentile to earn the average income in India.",
   "In the researchers' words, one would have to be at nearly the ninetieth percentile to earn the average income in India.", 0.50),
  ("The top tenth of adults got 57.7% of national income; the bottom half, 15%.",
   "The top tenth of adults got fifty-seven point seven percent of national income; the bottom half, fifteen percent.", 0.50),
  ("So no, an average is not the typical earner: a few high figures lift it.",
   "So no, an average is not the typical earner: a few high figures lift it.", 0.45),
  ("And pay rose every year. Did it beat prices?",
   "And pay rose every year. Did it beat prices?", 2.80),
 ]),
 ("T3_nominal_real", [        # III · NOMINAL VS REAL (stage 2)
  ("In 2022, the salaried average was ₹19,316 a month.",
   "In twenty twenty-two, the salaried average was nineteen thousand, three hundred and sixteen rupees a month.", 0.40),
  ("By 2024, it was ₹21,455: up 11.1%.",
   "By twenty twenty-four, it was twenty-one thousand, four hundred and fifty-five: up eleven point one percent.", 0.40),
  ("But prices, by the statistics ministry's consumer price index, rose 10.9%.",
   "But prices, by the statistics ministry's consumer price index, rose ten point nine percent.", 0.40),
  ("So two years of raises bought about 0.2% more.",
   "So two years of raises bought about zero point two percent more.", 0.55),
  ("Then 2025: pay up 5.8%, prices only 2.2%, with inflation as low as a quarter of one percent in October.",
   "Then twenty twenty-five: pay up five point eight percent, prices only two point two percent, with inflation as low as a quarter of one percent in October.", 0.40),
  ("Real pay rose about 3.5% in that one year.",
   "Real pay rose about three point five percent in that one year.", 0.40),
  ("But the survey's design changed in 2025, and the ministry says its results may not be strictly comparable.",
   "But the survey's design changed in twenty twenty-five, and the ministry says its results may not be strictly comparable.", 0.50),
  ("In 2025 prices, that first ₹19,316 is worth ₹21,889: most of the rise was prices.",
   "In twenty twenty-five prices, that first nineteen thousand, three hundred and sixteen is worth twenty-one thousand, eight hundred and eighty-nine rupees: most of the rise was prices.", 0.50),
  ("The older survey agrees, comparing the same three months six years apart.",
   "The older survey agrees, comparing the same three months six years apart.", 0.40),
  ("After prices, salaried pay was roughly flat, and self-employed earnings slipped a little.",
   "After prices, salaried pay was roughly flat, and self-employed earnings slipped a little.", 0.40),
  ("Casual daily wages rose about 22%, from a low base.",
   "Casual daily wages rose about twenty-two percent, from a low base.", 0.45),
  ("A report with the International Labour Organization found real wages of regular workers either remained stagnant or declined.",
   "A report with the International Labour Organization found real wages of regular workers either remained stagnant or declined.", 0.45),
  ("So did pay beat prices? Barely, until 2025.",
   "So did pay beat prices? Barely, until twenty twenty-five.", 0.45),
  ("If the average barely moves, what does move one person's pay?",
   "If the average barely moves, what does move one person's pay?", 2.80),
 ]),
 ("T4_what_moves", [          # IV · WHAT MOVES EARNINGS (stage 3)
  ("First, place. Salaried workers in cities averaged ₹26,247 a month; in villages, ₹17,841.",
   "First, place. Salaried workers in cities averaged twenty-six thousand, two hundred and forty-seven rupees a month; in villages, seventeen thousand, eight hundred and forty-one.", 0.40),
  ("About one and a half times as much.",
   "About one and a half times as much.", 0.40),
  ("Then the job: the group averages spanned about four times.",
   "Then the job: the group averages spanned about four times.", 0.45),
  ("Then gender. Women in salaried jobs averaged ₹18,353; men, ₹24,217.",
   "Then gender. Women in salaried jobs averaged eighteen thousand, three hundred and fifty-three rupees; men, twenty-four thousand, two hundred and seventeen.", 0.40),
  ("About ₹76 for every ₹100: a gap between group averages, across different jobs, places and hours.",
   "About seventy-six rupees for every hundred: a gap between group averages, across different jobs, places and hours.", 0.40),
  ("Salaried men reported about eight more hours of work a week; per hour, the gap is roughly ten percent.",
   "Salaried men reported about eight more hours of work a week; per hour, the gap is roughly ten percent.", 0.40),
  ("So it does not show unequal pay for the same work.",
   "So it does not show unequal pay for the same work.", 0.50),
  ("Then paperwork. Among salaried employees outside farming in 2025, 58.2% had no written job contract.",
   "Then paperwork. Among salaried employees outside farming in twenty twenty-five, fifty-eight point two percent had no written job contract.", 0.40),
  ("47.3% were not eligible for paid leave, and 51.7% for any social security benefit.",
   "Forty-seven point three percent were not eligible for paid leave, and fifty-one point seven percent for any social security benefit.", 0.50),
  ("The rules are changing. The four Labour Codes, which took effect on 21 November 2025, require appointment letters.",
   "The rules are changing. The four Labour Codes, which took effect on the twenty-first of November, twenty twenty-five, require appointment letters.", 0.40),
  ("The Code on Wages also requires a national floor wage; later rules set the method for fixing it.",
   "The Code on Wages also requires a national floor wage; later rules set the method for fixing it.", 0.40),
  ("The old floor, ₹176 a day, was only advisory.",
   "The old floor, a hundred and seventy-six rupees a day, was only advisory.", 0.45),
  ("One more mirror: the income-tax returns people file.",
   "One more mirror: the income-tax returns people file.", 2.80),
 ]),
 ("T5_tax_mirror", [          # V · THE TAX MIRROR (stage 3)
  ("Most workers never file an income-tax return.",
   "Most workers never file an income-tax return.", 0.40),
  ("In one official breakdown, a few years old, individuals filed 6.37 crore returns.",
   "In one official breakdown, a few years old, individuals filed six point three seven crore returns.", 0.40),
  ("That was about ninety percent more than eight years before.",
   "That was about ninety percent more than eight years before.", 0.40),
  ("More than half, 3.47 crore, declared gross total income of up to ₹5 lakh a year.",
   "More than half, three point four seven crore, declared gross total income of up to five lakh rupees a year.", 0.40),
  ("And the department notes that people below the taxable limit may not be filing at all.",
   "And the department notes that people below the taxable limit may not be filing at all.", 0.45),
  ("The average declared was about ₹7 lakh a year: a figure for filers only.",
   "The average declared was about seven lakh rupees a year: a figure for filers only.", 0.45),
  ("At the very top, in a later year, over 2.16 lakh people declared more than ₹1 crore.",
   "At the very top, in a later year, over two point one six lakh people declared more than one crore rupees.", 0.50),
  ("Then the tax line, under the rules for the tax years 2025-26 and 2026-27.",
   "Then the tax line, under the rules for the tax years twenty twenty-five to twenty-six and twenty twenty-six to twenty-seven.", 0.35),
  ("In the new regime, no income tax is due up to ₹12 lakh a year.",
   "In the new regime, no income tax is due up to twelve lakh rupees a year.", 0.40),
  ("That's ₹1 lakh a month: more than four times the salaried average.",
   "That is one lakh rupees a month: more than four times the salaried average.", 0.45),
  ("So tax data mirrors the people who file, not the typical worker.",
   "So tax data mirrors the people who file, not the typical worker.", 0.45),
  ("So what can one person honestly take from all this?",
   "So what can one person honestly take from all this?", 2.80),
 ]),
 ("T6_questions", [           # VI · QUESTIONS AND HABITS + FINALE (stage 4)
  ("Not advice: five questions to ask of any average salary, and three habits.",
   "Not advice: five questions to ask of any average salary, and three habits.", 0.45),
  ("First, whose average is it? Salaried, self-employed, or casual?",
   "First, whose average is it? Salaried, self-employed, or casual?", 0.35),
  ("The salaried average covers fewer than one in four workers.",
   "The salaried average covers fewer than one in four workers.", 0.45),
  ("Second, which measure? A month's pay, thirty days of gross earnings, or a single day?",
   "Second, which measure? A month's pay, thirty days of gross earnings, or a single day?", 0.40),
  ("Third, an average or a median? For adult incomes, the average was more than twice the median.",
   "Third, an average or a median? For adult incomes, the average was more than twice the median.", 0.40),
  ("Fourth, whose numbers? An official survey, a research estimate, or tax returns most workers never file?",
   "Fourth, whose numbers? An official survey, a research estimate, or tax returns most workers never file?", 0.40),
  ("Fifth, which year? And is it before prices, or after?",
   "Fifth, which year? And is it before prices, or after?", 0.55),
  ("Then three habits. Comparing pay with the same kind of work, in the same place, not with a headline.",
   "Then three habits. Comparing pay with the same kind of work, in the same place, not with a headline.", 0.40),
  ("Counting the paperwork as part of the pay: a written contract, paid leave, a pension, health cover.",
   "Counting the paperwork as part of the pay: a written contract, paid leave, a pension, health cover.", 0.40),
  ("Outside farming, more than half of salaried employees had no written contract.",
   "Outside farming, more than half of salaried employees had no written contract.", 0.45),
  ("And once a year, checking pay against the consumer price index.",
   "And once a year, checking pay against the consumer price index.", 0.35),
  ("A raise smaller than the rise in prices is a fall in real terms.",
   "A raise smaller than the rise in prices is a fall in real terms.", 0.45),
  ("All of this is for learning only; the survey's numbers are self-reported, sampled, and dated.",
   "All of this is for learning only; the survey's numbers are self-reported, sampled, and dated.", 3.00),
  ("₹22,699 a month is a true number, for fewer than one in four.",
   "Twenty-two thousand, six hundred and ninety-nine rupees a month is a true number, for fewer than one in four.", 0.45),
  ("Beside it stand ₹14,861 gross in thirty days, and ₹453 a day worked.",
   "Beside it stand fourteen thousand, eight hundred and sixty-one gross in thirty days, and four hundred and fifty-three a day worked.", 0.50),
  ("A hundred workers, three worlds of work, and one number never described them all.",
   "A hundred workers, three worlds of work, and one number never described them all.", 0.45),
 ]),
]

takes, i = [], 0
for name, lines in T:
    out = []
    for text, spoken, gap in lines:
        i += 1
        out.append(dict(id=i, text=text, spoken=spoken, hero="PLAN", typed="", gap_after=gap))
    takes.append(dict(take=name, lines=out))
doc = dict(title="Average Salary in India: ₹22,699 a Month. Who Earns It?", takes=takes, fact_notes=[])
if OUT.exists():
    old = json.loads(OUT.read_text())
    doc["title"] = old.get("title", doc["title"])
    doc["fact_notes"] = old.get("fact_notes", [])
    oldl = {l["id"]: l for t in old["takes"] for l in t["lines"]}
    for t in takes:                                  # keep hero / typed written by heroes42.py
        for l in t["lines"]:
            if l["id"] in oldl and oldl[l["id"]]["text"] == l["text"]:
                l["hero"], l["typed"] = oldl[l["id"]].get("hero", "PLAN"), oldl[l["id"]].get("typed", "")
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")


def nwords(s):
    return len(s.split())


words = [nwords(l["spoken"]) for t in takes for l in t["lines"]]
print(OUT, f"{i} lines, {sum(words)} spoken words")
for t in takes:
    print(f"  {t['take']:24s} lines {t['lines'][0]['id']:3d}-{t['lines'][-1]['id']:3d}  "
          f"{sum(nwords(l['spoken']) for l in t['lines'])} words, longest text {max(len(l['text'].split()) for l in t['lines'])}")
bad = [l["id"] for t in takes for l in t["lines"] if re.search(r"\d", l["spoken"])]
assert not bad, bad
ban = re.compile(r"\b(today|now|currently|this year|PLFS|MoSPI|CPI|ITR|NCO|CWS|we|our|I)\b")
for t in takes:
    for l in t["lines"]:
        m = ban.findall(l["spoken"])
        if m:
            print("  CHECK", l["id"], m, l["spoken"][:70])
