"""L041_home_loan: write script.json's text / spoken / gap_after (stage 1). Do NOT re-run once the voice is frozen.

Facts ONLY from pipeline/specs/L041_home_loan_research.py (asserted in facts.py). Numbers as words in `spoken`, Indian style,
one style through the film. VOICE RULE (TIME_SENSITIVE): never "today / now / currently / this year" about a rate or a tax
rule: "as of December 2026", "for the tax year 2026-27". Chronology lint: after take 1, years in `text` only move forward
(back-references are said without the year; their dates are on screen only).
Hero / typed are written by heroes41.py (run it after this, then make_beats.py).
"""
import json
import pathlib
import sys

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L041_home_loan/script.json")
E = "E M I"
EBLR = "E B L R"

T = [
 ("T1_hook_emi", [   # HOOK + I · HOW AN EMI IS BUILT (stage 1)
  ("₹50 lakh, borrowed for a home.", "Fifty lakh rupees, borrowed for a home.", 0.35),
  ("₹1.04 crore, paid back.", "One point zero four crore rupees, paid back.", 0.55),
  ("It's one illustration: 20 years at 8.5%, with the rate never changing.",
   "This is one illustration: twenty years at eight point five percent, with the rate never changing.", 0.40),
  ("That's 240 monthly instalments of ₹43,391.",
   "That is two hundred and forty monthly instalments of forty-three thousand, three hundred and ninety-one rupees.", 0.50),
  ("So where does the other ₹54 lakh go?", "So where does the other fifty-four lakh go?", 0.45),
  ("Into interest: more than the loan itself.", "Into interest: more than the loan itself.", 0.70),
  ("Ten years in, the instalments paid add up to ₹52 lakh.",
   "Ten years in, the instalments paid add up to fifty-two lakh rupees.", 0.35),
  ("More than the whole loan. And ₹35 lakh is still owed.",
   "More than the whole loan. And thirty-five lakh rupees is still owed.", 0.80),
  ("Why do ten years of payments clear less than a third of the loan?",
   "Why do ten years of payments clear less than a third of the loan?", 0.45),
  ("When rates rose in 2022, how could a 20-year loan stretch towards 50 years?",
   "When rates rose in twenty twenty-two, how could a twenty-year loan stretch towards fifty years?", 0.45),
  ("And when rates rise, which one choice can cost more than three times as much?",
   "And when rates rise, which one choice can cost more than three times as much?", 0.90),
  ("First: what is inside a single EMI?", f"First: what is inside a single {E}?", 0.45),
  ("Each month, the bank first charges interest on whatever is still owed.",
   "Each month, the bank first charges interest on whatever is still owed.", 0.40),
  ("8.5% a year means one-twelfth of that, each month.",
   "Eight point five percent a year means one-twelfth of that, each month.", 0.40),
  ("Whatever is left of the EMI pays down the loan.", f"Whatever is left of the {E} pays down the loan.", 0.55),
  ("In month one, all ₹50 lakh is still owed.", "In month one, all fifty lakh is still owed.", 0.35),
  ("So ₹35,417 of that first EMI is interest.",
   f"So thirty-five thousand, four hundred and seventeen rupees of that first {E} is interest.", 0.40),
  ("Just ₹7,974 pays down the loan. The first EMI is about 82% interest.",
   f"Just seven thousand, nine hundred and seventy-four rupees pays down the loan. The first {E} is about eighty-two percent interest.", 0.55),
  ("The balance dips a little, so next month's interest is a little less.",
   "The balance dips a little, so next month's interest is a little less.", 0.45),
  ("Over the first year, ₹4.21 lakh goes to interest, and only about ₹1 lakh to the loan.",
   "Over the first year, four point two one lakh rupees goes to interest, and only about one lakh to the loan.", 0.45),
  ("Each of the first twelve EMIs is more than 80% interest.",
   "Each of the first twelve instalments is more than eighty percent interest.", 0.50),
  ("Year after year, the interest part shrinks and the principal part grows.",
   "Year after year, the interest part shrinks, and the principal part grows.", 0.40),
  ("But only at EMI 143, in year 12, does the principal finally win.",
   f"But only at {E} one hundred and forty-three, in year twelve, does the principal finally win.", 0.45),
  ("Half the loan is repaid only at EMI 166, in year 14.",
   f"Half the loan is repaid only at {E} one hundred and sixty-six, in year fourteen.", 0.55),
  ("That's why ten years of payments clear less than a third of it.",
   "That is why ten years of payments clear less than a third of it.", 0.60),
  ("So why not take 30 years, and a smaller EMI?", f"So why not take thirty years, and a smaller {E}?", 2.80),
 ]),
 ("T2_tenure", [     # II · THE TENURE TRADE (stage 2)
  ("Same ₹50 lakh, same 8.5%, over 20, 25 or 30 years.",
   "Same fifty lakh, same eight point five percent, over twenty, twenty-five or thirty years.", 0.45),
  ("The EMI falls: ₹43,391, then ₹40,261, then ₹38,446.",
   f"The {E} falls: forty-three thousand, three hundred and ninety-one; forty thousand, two hundred and sixty-one; then thirty-eight thousand, four hundred and forty-six.", 0.50),
  ("But the interest climbs: ₹54.1 lakh, ₹70.8 lakh, then ₹88.4 lakh.",
   "But the interest climbs: fifty-four point one lakh, seventy point eight lakh, then eighty-eight point four lakh rupees.", 0.50),
  ("Thirty years saves ₹4,945 a month, and costs ₹34.3 lakh more in interest.",
   "Thirty years saves four thousand, nine hundred and forty-five rupees a month, and costs thirty-four point three lakh more in interest.", 0.60),
  ("The rate matters too. At 8%, the 20-year EMI is ₹41,822.",
   f"The rate matters too. At eight percent, the twenty-year {E} is forty-one thousand, eight hundred and twenty-two rupees.", 0.40),
  ("At 9%, it is ₹44,986.", "At nine percent, it is forty-four thousand, nine hundred and eighty-six.", 0.45),
  ("Even at 8%, twenty years costs just over ₹1 crore in all.",
   "Even at eight percent, twenty years costs just over one crore rupees in all.", 0.60),
  ("The RBI also caps a bank's home loan at a share of the home's value.",
   "The R B I also caps a bank's home loan at a share of the home's value.", 0.40),
  ("For loans above ₹30 lakh, up to ₹75 lakh, the cap is 80%.",
   "For loans above thirty lakh, up to seventy-five lakh rupees, the cap is eighty percent.", 0.45),
  ("So a ₹50 lakh loan needs a home of at least ₹62.5 lakh.",
   "So a fifty lakh loan needs a home of at least sixty-two point five lakh.", 0.40),
  ("At least ₹12.5 lakh of the buyer's own money, with stamp duty and registration on top.",
   "At least twelve point five lakh of the buyer's own money, with stamp duty and registration on top.", 0.60),
  ("And on a floating-rate loan, the rate doesn't stay put. So who moves it?",
   "And on a floating-rate loan, the rate does not stay put. So who moves it?", 2.80),
 ]),
 ("T3_rate", [       # III · WHO MOVES YOUR RATE (stage 2)
  ("It starts at the Reserve Bank of India, with its policy repo rate.",
   "It starts at the Reserve Bank of India, with its policy repo rate.", 0.45),
  ("Since 1 October 2019, banks must link new floating-rate home loans to an external benchmark.",
   "Since the first of October, twenty nineteen, banks must link new floating-rate home loans to an external benchmark.", 0.40),
  ("The repo rate itself is one of the benchmarks allowed.", "The repo rate itself is one of the benchmarks allowed.", 0.40),
  ("The bank adds its own spread on top, set when the loan is sanctioned.",
   "The bank adds its own spread on top, set when the loan is sanctioned.", 0.40),
  ("And the rate must be reset at least once in three months.",
   "And the rate must be reset at least once in three months.", 0.60),
  ("From May 2022 to February 2023, the repo rose from 4% to 6.5%.",
   "From May twenty twenty-two to February twenty twenty-three, the repo rose from four percent to six point five percent.", 0.40),
  ("That's 2.5 points in nine months.", "That is two point five points in nine months.", 0.40),
  ("SBI's EBLR, the benchmark for its home loans, rose by the same 2.5 points.",
   f"S B I's {EBLR}, the benchmark for its home loans, rose by the same two point five points.", 0.60),
  ("What does one step do to our loan?", "What does one step do to our loan?", 0.35),
  ("25 basis points more: about ₹800 a month, or about a year longer.",
   "Twenty-five basis points more: about eight hundred rupees a month, or about a year longer.", 0.45),
  ("50 basis points: about ₹1,600 more, or over two years longer.",
   "Fifty basis points: about one thousand, six hundred rupees more, or over two years longer.", 0.45),
  ("Rates fall too. 50 basis points down: ₹1,569 less a month, or 20 months sooner.",
   "Rates fall too. Fifty basis points down: one thousand, five hundred and sixty-nine rupees less a month, or twenty months sooner.", 0.60),
  ("A bigger EMI, or a longer loan. When the rate rises, who decides which?",
   f"A bigger {E}, or a longer loan. When the rate rises, who decides which?", 2.80),
 ]),
 ("T4_creep", [      # IV · THE TENURE-CREEP TRAP (stage 3)
  ("Another illustration: ₹50 lakh over 20 years at 6.75%, an EMI of ₹38,018.",
   f"Another illustration: fifty lakh over twenty years at six point seven five percent, an {E} of thirty-eight thousand and eighteen rupees.", 0.40),
  ("After a year, the rate jumps by that same 2.5 points, to 9.25%.",
   "After a year, the rate jumps by that same two point five points, to nine point two five percent.", 0.45),
  ("Then ₹37,598 of the next EMI is interest.",
   f"Then thirty-seven thousand, five hundred and ninety-eight rupees of the next {E} is interest.", 0.40),
  ("Keep the EMI unchanged, and the loan runs 599 months: about 50 years.",
   f"Keep the {E} unchanged, and the loan runs five hundred and ninety-nine months: about fifty years.", 0.45),
  ("Interest: about ₹1.78 crore, instead of ₹41.2 lakh.",
   "Interest: about one point seven eight crore rupees, instead of forty-one point two lakh.", 0.45),
  ("Above 9.35%, that EMI would not even cover the interest.",
   f"Above nine point three five percent, that {E} would not even cover the interest.", 0.50),
  ("It's arithmetic only: lenders cap tenures by their own policy.",
   "It is arithmetic only: lenders cap tenures by their own policy.", 0.60),
  ("But in August 2023, the RBI said its reviews had revealed several instances of unreasonable elongation of tenor.",
   "But in August twenty twenty-three, the R B I said its reviews had revealed several instances of unreasonable elongation of tenor.", 0.35),
  ("Without proper consent and communication to the borrowers.",
   "Without proper consent and communication to the borrowers.", 0.60),
  ("Its rules, for all loans by the end of 2023: tell borrowers at sanction, and at every increase.",
   "Its rules, for all loans by the end of twenty twenty-three: tell borrowers at sanction, and at every increase.", 0.40),
  ("Borrowers choose a higher EMI, a longer tenure, or a mix, and may prepay at any time.",
   f"Borrowers choose a higher {E}, a longer tenure, or a mix, and may prepay at any time.", 0.40),
  ("No negative amortisation. A quarterly statement with the EMIs left.",
   "No negative amortisation. A quarterly statement with the instalments left.", 0.40),
  ("A switch to a fixed rate? Since October 2025, only where the lender offers it.",
   "A switch to a fixed rate? Since October twenty twenty-five, only where the lender offers it.", 0.60),
  ("So can the race run the other way?", "So can the race run the other way?", 2.80),
 ]),
 ("T5_prepay", [     # V · PREPAYMENT, THE RACE IN REVERSE (stage 3). No year in `text` (VI starts in 2025): dates on screen.
  ("For years, RBI rules have barred banks from charging for prepaying a floating-rate home loan.",
   "For years, R B I rules have barred banks from charging for prepaying a floating-rate home loan.", 0.40),
  ("That later covered every floating-rate loan to individuals, other than for business.",
   "That later covered every floating-rate loan to individuals, other than for business.", 0.40),
  ("Newer Directions put banks, co-operative banks, NBFCs and housing finance companies under one rule, for new loans.",
   "Newer Directions put banks, co-operative banks, N B F Cs and housing finance companies under one rule, for new loans.", 0.40),
  ("Any source of money, no lock-in. Fixed-rate loans follow the lender's own policy.",
   "Any source of money, no lock-in. Fixed-rate loans follow the lender's own policy.", 0.60),
  ("One illustration: ₹5 lakh paid in after the 60th EMI, when ₹44.06 lakh is still owed.",
   f"One illustration: five lakh rupees paid in after the sixtieth {E}, when forty-four point zero six lakh is still owed.", 0.40),
  ("Keep the EMI, and the loan ends 36 instalments early: three years sooner.",
   f"Keep the {E}, and the loan ends thirty-six instalments early: three years sooner.", 0.40),
  ("That's about ₹10.7 lakh less interest.", "That is about ten point seven lakh less interest.", 0.45),
  ("Or keep the end date: the EMI drops by ₹4,924, and about ₹3.9 lakh is saved.",
   f"Or keep the end date: the {E} drops by four thousand, nine hundred and twenty-four rupees, and about three point nine lakh is saved.", 0.50),
  ("Spare money has other jobs too: an emergency fund, a costlier debt.",
   "Spare money has other jobs too: an emergency fund, a costlier debt.", 0.60),
  ("Paying early is one choice. Another comes every time the rate moves.",
   "Paying early is one choice. Another comes every time the rate moves.", 2.80),
 ]),
 ("T6_rise_tax_finale", [  # VI · THE SAME RISE, TWO PRICES · TAX · HABITS + the finale (stage 4)
  ("Rates fell in 2025: four cuts, 1.25 points in all.",
   "Rates fell in twenty twenty-five: four cuts, one point two five points in all.", 0.40),
  ("Then two rises in 2026 took the repo to 6%, as of December 2026.",
   "Then two rises in twenty twenty-six took the repo to six percent, as of December twenty twenty-six.", 0.50),
  ("Put those 75 basis points on our ₹50 lakh loan, from the thirteenth EMI.",
   f"Put those seventy-five basis points on our fifty lakh loan, from the thirteenth {E}.", 0.40),
  ("Keep the EMI: 39 more instalments, and ₹16.6 lakh more interest.",
   f"Keep the {E}: thirty-nine more instalments, and sixteen point six lakh more interest.", 0.40),
  ("Raise it by ₹2,321 instead: the same end date, and ₹5.3 lakh more.",
   "Raise it by two thousand, three hundred and twenty-one rupees instead: the same end date, and five point three lakh more.", 0.45),
  ("The same rise in rates. More than three times the cost.",
   "The same rise in rates. More than three times the cost.", 0.70),
  ("And tax? Under the new Income-tax Act, in force from April 2026, for the tax year 2026-27:",
   "And tax? Under the new Income-tax Act, in force from April twenty twenty-six, for the tax year twenty twenty-six to twenty-seven:", 0.35),
  ("Section 22, formerly 24(b), allows up to ₹2 lakh a year of interest on a self-occupied home.",
   "Section twenty-two, formerly twenty-four B, allows up to two lakh rupees a year of interest on a self-occupied home.", 0.40),
  ("Our loan's first-year interest is ₹4.21 lakh: about twice that cap.",
   "Our loan's first-year interest is four point two one lakh: about twice that cap.", 0.40),
  ("Principal repaid can count inside section 123's shared ₹1.5 lakh, formerly section 80C.",
   "Principal repaid can count inside section one twenty-three's shared one point five lakh, formerly section eighty C.", 0.40),
  ("Both are old-regime only. The default regime, section 202, allows neither for a self-occupied home.",
   "Both are old-regime only. The default regime, section two hundred and two, allows neither for a self-occupied home.", 0.60),
  ("For scale: bank home loans stood at ₹34.92 lakh crore on 30 September 2026, about 15% of all bank credit.",
   "For scale: bank home loans stood at thirty-four point nine two lakh crore rupees on the thirtieth of September, twenty twenty-six, about fifteen percent of all bank credit.", 0.60),
  ("A few habits, not advice. Read the Key Facts Statement: it prints the total interest.",
   "A few habits, not advice. Read the Key Facts Statement: it prints the total interest.", 0.45),
  ("Know your loan's benchmark, its spread, and its reset dates.",
   "Know your loan's benchmark, its spread, and its reset dates.", 0.40),
  ("When a rate changes, ask in writing: did the EMI move, or the tenure? And what does each cost?",
   f"When a rate changes, ask in writing: did the {E} move, or the tenure? And what does each cost?", 0.40),
  ("Check each quarterly statement for the EMIs left.", "Check each quarterly statement for the instalments left.", 0.40),
  ("Before paying early, ask how it will be applied: a smaller EMI, or a shorter loan.",
   f"Before paying early, ask how it will be applied: a smaller {E}, or a shorter loan.", 3.00),
  ("₹50 lakh borrowed. ₹1.04 crore paid back.", "Fifty lakh borrowed. One point zero four crore paid back.", 0.60),
  ("Between the two: the rate, the tenure, and every rupee paid early.",
   "Between the two: the rate, the tenure, and every rupee paid early.", 0.45),
 ]),
]

takes, i = [], 0
for name, lines in T:
    out = []
    for text, spoken, gap in lines:
        i += 1
        out.append(dict(id=i, text=text, spoken=spoken, hero="PLAN", typed="", gap_after=gap))
    takes.append(dict(take=name, lines=out))
doc = dict(title="Home Loan EMI Explained: Why ₹50 Lakh Costs ₹1.04 Crore", takes=takes, fact_notes=[])
if OUT.exists():
    old = json.loads(OUT.read_text())
    doc["title"] = old.get("title", doc["title"])
OUT.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
import re as _re
def nwords(s):                    # spelled-out acronyms (E M I, R B I, S B I, E B L R, N B F Cs) count as ONE word
    s = _re.sub(r"\b(?:[A-Z] ){1,4}[A-Z](?:'s|s)?\b", "ACR", s)
    return len(s.split())
words = [nwords(l["spoken"]) for t in takes for l in t["lines"]]
print(OUT, f"{i} lines, {sum(words)} spoken words (acronyms = 1 word); by split(): "
      f"{sum(len(l['spoken'].split()) for t in takes for l in t['lines'])}")
for t in takes:
    print(f"  {t['take']:20s} lines {t['lines'][0]['id']:3d}-{t['lines'][-1]['id']:3d}  "
          f"{sum(nwords(l['spoken']) for l in t['lines'])} words")
