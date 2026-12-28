"""Writes script.json for 166 from facts.py (every on-screen string comes from there).

    python3 films/166_gratuity_formula_india/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Gratuity Calculation: ₹50,000 Salary, 10 Years = ₹2.88 Lakh"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="₹2,88,462.", spoken="Two lakh eighty-eight thousand, four hundred sixty-two rupees.",
             hero="frame 0, THE REGISTER IN GRILLE LIGHT: late sun through an iron window grille across a teak office "
                  "table; an open cloth-bound register, its page headed GRATUITY; ₹2,88,462 in red ink, huge; GRATUITY ON "
                  "₹50,000 A MONTH, AFTER 10 YEARS and HOW IS IT WORKED OUT? on the page; the figure flares on 'Two lakh'",
             typed=J([F.REG_TITLE, F.HOOK_BIG] + F.HOOK_SUB + [F.HOOK_Q, F.HOOK_SRC]), gap_after=0.15),
        dict(id=2, text="That's gratuity on ₹50,000 a month, after 10 years.",
             spoken="That's gratuity on fifty thousand rupees a month, after ten years.",
             hero="the camera eases in on the page; ₹50,000 and 10 YEARS are underlined in blue ballpoint on 'fifty' and 'ten'",
             typed="", gap_after=0.45)]),
    ("T02_formula", [
        dict(id=3, text="Take your last monthly wages: basic pay plus DA.",
             spoken="Take your last monthly wages: basic pay plus D A.",
             hero="down the page to the grid: column YR 1 (26 squares tall) fills pale as ONE MONTH; the formula's first "
                  "entry is written in ballpoint: LAST MONTHLY WAGES ₹50,000, BASIC PAY + DA",
             typed=J(F.F1), gap_after=0.12),
        dict(id=4, text="Divide by 26 working days for one day's pay.",
             spoken="Divide by twenty-six working days for one day's pay.",
             hero="the column ticks into 26 squares on 'twenty-six'; one square is ringed: ÷ 26 WORKING DAYS = ₹1,923 A DAY",
             typed=J(F.F2 + [F.GRID_KEY]), gap_after=0.12),
        dict(id=5, text="Each year of service earns 15 days.", spoken="Each year of service earns fifteen days.",
             hero="15 of the 26 squares in YR 1 are inked blue from the bottom on 'fifteen': × 15 DAYS = ₹28,846 A YEAR",
             typed=J(F.F3), gap_after=0.12),
        dict(id=6, text="10 years: 150 days' pay, ₹2.88 lakh.",
             spoken="Ten years: a hundred and fifty days' pay, two point eight eight lakh.",
             hero="columns YR 2..YR 10 ink their 15 squares in a sweep (true scale: 150 squares, each one day's wages); "
                  "the camera pulls back over the whole grid; ₹2,88,462 (₹2.88 LAKH) lands in red under it on 'two point'",
             typed=J(F.F4 + [F.TOTAL_EQ, F.TOTAL_BIG, F.TOTAL_LAKH, F.TOTAL_NOTE, F.GRID_HEAD] + F.GRID_COL), gap_after=0.45)]),
    ("T03_rules", [
        dict(id=7, text="Permanent staff qualify after 5 years;", spoken="Permanent staff qualify after five years;",
             hero="the formula gives way to PERMANENT STAFF: 5 YEARS in red ink; columns 1-5 tint red and a red box is drawn round them",
             typed=J([" ".join(F.PERM_TXT), F.COVER_TXT]), gap_after=0.1),
        dict(id=8, text="since November 2025, fixed-term staff after 1 year, pro rata.",
             spoken="since November twenty twenty-five, fixed-term staff after one year, pro rata.",
             hero="FIXED-TERM STAFF: 1 YEAR in blue, PRO RATA, FROM 21 NOV 2025 (dated on 'November'); column 1 tints blue and a blue box is drawn round it",
             typed=J([F.FTE_DATE, " ".join(F.FTE_TXT[:2]), F.FTE_TXT[2], F.ELIG_SRC]), gap_after=0.4),
        dict(id=9, text="If allowances are over half your pay, the excess counts as wages, raising gratuity.",
             spoken="If allowances are over half your pay, the excess counts as wages, raising gratuity.",
             hero="across the table: a payslip (illustration) in shares of pay: BASIC PAY + DA 40%, HRA AND OTHER "
                  "ALLOWANCES 60%; a pay bar with a red HALF YOUR PAY mark; the 10% over half slides into the wages "
                  "part on 'excess': +10% OVER HALF, ADDED BACK TO WAGES, WAGES FOR GRATUITY: 50%",
             typed=J([F.SLIP_HEAD] + [a + " " + b for a, b in F.SLIP_ROWS] + [" ".join(F.SLIP_TOTAL), F.HALF_TXT,
                     F.OVER_TXT, F.OVER_SUB, F.WAGES_TXT, F.RULE_SRC]), gap_after=0.35),
        dict(id=10, text="It's capped at ₹20 lakh, and up to that can be tax-free.",
             spoken="It's capped at twenty lakh rupees, and up to that can be tax-free.",
             hero="a round red rubber stamp thumps down on 'twenty lakh': GRATUITY CAP ₹20 LAKH; under it a bar to scale "
                  "with the ₹2.88 LAKH of the example at its start; TAX-FREE UP TO ₹20 LAKH, PRIVATE SECTOR on 'tax-free'",
             typed=J([F.CARD_HEAD, F.CAP_TXT, F.CAP_BIG, F.CAP_SRC] + F.TAX_TXT + [F.TAX_SRC, F.BAR_YOU, F.BAR_CAP]), gap_after=0.4)]),
    ("T04_lesson", [
        dict(id=11, text="So know your basic pay and DA: gratuity and PF depend on them.",
             spoken="So know your basic pay and D A: gratuity and P F depend on them.",
             hero="back on the payslip: the BASIC PAY + DA row is ringed in blue ballpoint; KNOW YOUR BASIC PAY + DA; "
                  "GRATUITY AND PF ARE WORKED OUT FROM WAGES",
             typed=J(F.LESSON + [F.LESSON_SUB, F.LESSON_SRC]), gap_after=0.2),
        dict(id=12, text="10 years at ₹50,000 a month:", spoken="Ten years at fifty thousand a month:",
             hero="the camera glides back up the register to the frame-0 page: ₹2,88,462 (the loop into line 1)",
             typed="", gap_after=0.0)]),
]

U = F.COSS_URL
notes = [
    f"₹2,88,462: illustration. {F.COSS_NAME}, s.53(2) (fifteen days' wages per completed year, at the rate of wages "
    "last drawn) and Explanation 3 ('dividing the monthly rate of wages last drawn by him by twenty-six and multiplying "
    f"the quotient by fifteen'), Gazette 29 Sep 2020, in force 21 Nov 2025 (PIB, 21 Nov 2025, {F.PIB_URL}); {U}. "
    "50,000 / 26 x 15 x 10 = 2,88,461.54 -> ₹2,88,462 (asserted in facts.py). Lead: Business Today 10 Apr 2026 "
    f"(formula 15/26 x last drawn salary x years), {F.BT2_URL}.",
    "That's gratuity on ₹50,000 a month, after 10 years: the illustration's inputs (wages ₹50,000 a month, 10 years of "
    "continuous service); labelled ILLUSTRATION on screen. Not a promise of any amount to anyone.",
    f"Take your last monthly wages: basic pay plus DA: Code s.53(2) 'rate of wages last drawn'; s.2(88) 'wages ... "
    f"includes (a) basic pay; (b) dearness allowance; and (c) retaining allowance, if any'; PIB factsheet 22 Nov 2025, "
    f"{F.PIBF_URL}.",
    "Divide by 26 working days for one day's pay: Code s.53 Explanation 3 ('by twenty-six'); 50,000 / 26 = ₹1,923.08 "
    "shown as ₹1,923. ('working days' is the usual reading of the 26; the Code says only twenty-six.)",
    "Each year of service earns 15 days: Code s.53(2) 'fifteen days' wages' for every completed year (or part over six "
    "months); 15 x 1,923.08 = ₹28,846.15 shown as ₹28,846.",
    "10 years: 150 days' pay, ₹2.88 lakh: 15 x 10 = 150 days; 150 x 1,923.08 = ₹2,88,461.54 = ₹2.88 lakh (asserted). "
    "The grid is to scale: 10 columns of 26 squares (one month each), 15 inked per column.",
    f"Permanent staff qualify after 5 years: Code s.53(1) 'continuous service for not less than five years'. Small on "
    f"screen: the Code's gratuity chapter applies to factories, mines, oilfields, plantations, ports, railway companies "
    f"and shops or establishments with ten or more employees (First Schedule).",
    f"since November 2025, fixed-term staff after 1 year, pro rata: PIB 21 Nov 2025 ('Fixed-term employees will become "
    f"eligible for gratuity after one year of continuous service'); PIB factsheet 22 Nov 2025 ('proportionate basis'); "
    f"Code s.53(2) third proviso ('pro rata basis'); {F.RULES_NAME}, 8 May 2026, rule 33(1)(a) ('at least one year'), "
    f"{F.RULES_URL}. Lead: Business Today 22 Nov 2025, {F.BT1_URL}.",
    f"If allowances are over half your pay, the excess counts as wages, raising gratuity: Code s.2(88) first proviso "
    "(payments under the exclusions (a)-(i) beyond 'one-half ... of the all remuneration' are 'added in wages'); PIB "
    "factsheet 22 Nov 2025 ('exceed 50% of the total remuneration ... the excess amount will be added back to wages. "
    "This will increase the wage amount and, in turn, enhance the value of ... gratuity'). Payslip shares 40% / 60% are "
    "an illustration: 60 - 50 = 10 added back; 40 + 10 = 50% counted (asserted).",
    f"It's capped at ₹20 lakh, and up to that can be tax-free: cap: Code s.53(3) (amount notified by the Centre); "
    f"Labour Ministry {F.CAP_SO}, 29 Mar 2018 ('shall not exceed twenty lakh rupees'), {F.CAP_URL}, kept in force by "
    "Code s.164(2)(a); Ministry FAQs (2026): 'currently Rs 20 lakh'. Tax: Income-tax Act, 2025 (from 1 Apr 2026) "
    "s.19(1) Table Sl. 5 (gratuity restricted to the s.4(2)-(3) amount, i.e. at most ₹20 lakh) and Sl. 6 (notified "
    f"limit: {F.CBDT_SO}, 8 Mar 2019, ₹20 lakh, kept by s.536(2)(j)), {F.ITA_URL}. 'can be': the exempt amount is the "
    f"lowest of the formula amount, the limit and the payout (Business Today 16 Apr 2026, {F.BT3_URL}). Government "
    "employees: separate rules (on screen: PRIVATE SECTOR). Bar: 2,88,462 / 20,00,000 = 14.4% (drawn to scale).",
    "So know your basic pay and DA: gratuity and PF depend on them: Code s.2(88) (wages = basic pay + DA + retaining "
    "allowance), s.53(2) (gratuity on wages), s.16(1)(a) (provident fund contributions are a share of wages); PIB "
    "factsheet 22 Nov 2025 (benefits 'linked to wages'). Not financial advice.",
    "10 years at ₹50,000 a month: loops into line 1 (₹2,88,462). Illustration.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
