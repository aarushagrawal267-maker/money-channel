"""L042_india_salary: hero / typed of every line (1-25 = what chapter I builds; 26-95 = stage 1's PLAN, marked "PLAN": later
stages refine their own lines with heroes42_sN.py) and the fact_notes. Asserts text / spoken / gap_after / id unchanged
against script_voiced.json (once it exists). Then run make_beats.py (0 warnings)."""
import json
import pathlib
import sys

P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L042_india_salary/script.json")
VOICED = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L042/script_voiced.json")
doc = json.loads(P.read_text())
if VOICED.exists():
    v = json.loads(VOICED.read_text())
    a = [(l["id"], l["text"], l["spoken"], l["gap_after"]) for t in doc["takes"] for l in t["lines"]]
    b = [(l["id"], l["text"], l["spoken"], l["gap_after"]) for t in v["takes"] for l in t["lines"]]
    assert a == b, "the voice fields changed: the voice is FROZEN"

H = {
 1: ("1A frame 0: the yellow station-board block ₹22,699 / A MONTH beside a 10 x 10 grid of painted boarding squares, one "
     "unlit figure in each", "₹22,699 · A MONTH · AVERAGE SALARY · REGULAR WAGE/SALARIED EMPLOYEES"),
 2: ("1A: the dated source under the tag, underlined yellow on 'Periodic'", "PLFS 2025 · JAN-DEC 2025 · RELEASED 27 MAR 2026"),
 3: ("1A: a wave passes over the hundred figures", "100 WORKERS · 1 FIGURE EACH"),
 4: ("1A: 24 figures fill blue (the salaried); 23.6% OF WORKERS lands", "23.6% OF WORKERS · 24 OF 100 FIGURES · ROUNDED"),
 5: ("1A: the yellow block slides and shrinks to sit beside the 24 only (a yellow bracket); a '?' on every unlit figure",
     "THE SALARIED 24 ONLY"),
 6: ("1B: a teak ticket rack; card ticket A lights (the open question)", "A · NOT SALARIED · WHAT DO THEY EARN?"),
 7: ("1B: ticket B lights", "B · THE SALARIED · TYPICAL, OR LIFTED?"),
 8: ("1B: ticket C lights", "C · YEARLY RAISES · REAL, AFTER PRICES?"),
 9: ("1B: the hand-off to 1C", "NEXT: WHO WORKS, AND HOW"),
 10: ("1C: 61.6 CRORE lands on a yellow block; workers aged 15+, usual status, 2025 average; ≈ 616 million",
      "61.6 CRORE · WORKERS · AGED 15+ · USUAL STATUS · 2025 AVERAGE · ≈ 616 MILLION"),
 11: ("1C: the unit label (a manila label)", "1 FIGURE = 1 IN 100 WORKERS · ≈ 62 LAKH PEOPLE EACH · 61.6 CRORE ÷ 100 · COMPUTED"),
 12: ("1C: the self-employed lane fills with 56 terracotta figures (true to scale); 56 IN 100", "SELF-EMPLOYED · 56.2% · 56 IN 100"),
 13: ("1C: the lane's last 16 turn paler (unpaid family helpers), bracketed", "OWN ACCOUNT, EMPLOYERS · 40.5% · UNPAID FAMILY HELPERS · 15.6%"),
 14: ("1C: the casual lane fills with 20 green figures", "CASUAL LABOUR · 20.2% · 20"),
 15: ("1C: the salaried lane fills with 24 blue figures", "REGULAR WAGE/SALARIED · 23.6% · 24"),
 16: ("1D: three panels, three objects: a calendar month page, a 30-day strip with a cash tin, one day sheet",
      "EACH WORLD, ITS OWN UNIT"),
 17: ("1D: the month page fills blue; ₹22,699 lands on a yellow block", "₹ / MONTH · ₹22,699 · PRECEDING CALENDAR MONTH"),
 18: ("1D: the 30-day strip fills terracotta; ₹14,861 lands", "₹ GROSS / 30 DAYS · ₹14,861 · ZERO OR NOT REPORTED LEFT OUT"),
 19: ("1D: the day sheet fills green; ₹453 lands (the revised table)", "₹ / DAY WORKED · ₹453 · REVISED TABLE, 29 MAY 2026"),
 20: ("1E: three scale dials, each with its own unit on its face, swing one by one", "1 MONTH · 30 DAYS · 1 DAY"),
 21: ("1E: the day's wage times an unknown number of days", "₹453 × ? DAYS = NOT KNOWN"),
 22: ("1E: the '+' signs between the dials are struck; three refusals light", "NO SUM · NO AVERAGE · NO SHARED SCALE"),
 23: ("1F: two small 10 x 10 grids: cities 48 lit blue, villages 14", "CITIES (URBAN) · 48 IN 100 · 47.6% SALARIED · VILLAGES (RURAL) · 14 IN 100 · 14.1% SALARIED"),
 24: ("1F: a NEW ticket A is punched (answer A)", "A · ANSWERED · 3 WORLDS · 3 UNITS"),
 25: ("1F: the hand-off; the yellow arrow out RIGHT", "NEXT: II · AVERAGE VS TYPICAL"),
}
PLAN = {   # stage 1's plan for II-VI (refine freely; keep the facts and the callbacks) — see LAYOUT.md
 26: "PLAN 2A: an ILLUSTRATION of how an average works: ten figures with bars, one tall bar lifts the dashed average line",
 27: "PLAN 2B: nine job-group bars on one scale (Table 51), ₹12,270 to ₹50,408; the dashed yellow line at ₹22,699",
 28: "PLAN 2B: elementary occupations at the bottom, managers at the top: ≈ 4.1× bracket (COMPUTED)",
 29: "PLAN 2B: the 5 groups below the line ringed: 5 OF 9",
 30: "PLAN 2B: RecCard: 'Estimates may be subject to high sampling fluctuations.' (RECREATION) + SELF-REPORTED",
 31: "PLAN 2C: NO MEDIAN PUBLISHED (the statistics ministry publishes averages)",
 32: "PLAN 2C: WORLD INEQUALITY LAB · 2022-23 · PUBLISHED MAR 2024 · RESEARCH ESTIMATE",
 33: "PLAN 2C: INCOME PER ADULT, BEFORE TAX · NOT SALARY",
 34: "PLAN 2D: the queue of 100 adults sorted by income; the AVERAGE ≈ ₹2.35 LAKH A YEAR",
 35: "PLAN 2D: the marker at no. 50: THE MEDIAN ≈ ₹1.05 LAKH",
 36: "PLAN 2D: bars on one axis: MORE THAN 2× (COMPUTED 2.2)",
 37: "PLAN 2E: RecCard: 'one would have to be at nearly the 90th percentile to earn the average income in India' (WIL, MAR 2024)",
 38: "PLAN 2E: 100-cell bar 15 / 27.3 / 57.7 (bottom 50 / middle 40 / top 10); WIR 2026: 58% in 2024",
 39: "PLAN 2F: answer B: a NEW ticket B punched (B · ANSWERED · AVERAGE ≠ TYPICAL)",
 40: "PLAN 2F: NEXT: III · NOMINAL VS REAL; arrow out LEFT",
 41: "PLAN 3A: the salaried-average line from 2022 = 100: ₹19,316 (2022)",
 42: "PLAN 3A: ₹21,455 (2024): +11.1%",
 43: "PLAN 3B: the CPI line (calendar averages): +10.9% (MOSPI CPI · 2012 = 100)",
 44: "PLAN 3B: the lines lie on top of each other: REAL +0.2% (COMPUTED)",
 45: "PLAN 3C: 2025: pay +5.8%, prices +2.2%; OCT 2025: 0.25%",
 46: "PLAN 3C: REAL +3.5% in 2025 (COMPUTED)",
 47: "PLAN 3C: the 2025 segment marked: NEW SURVEY DESIGN · MAY NOT BE STRICTLY COMPARABLE",
 48: "PLAN 3D: ₹19,316 in 2025 prices = ₹21,889 (COMPUTED) vs ₹22,699: three bars, the price part shaded",
 49: "PLAN 3E: six years on: JUL-SEP 2017 vs JUL-SEP 2023 (old design; rural and urban separately)",
 50: "PLAN 3E: salaried urban +1.7% / rural +0.4% (roughly flat); self-employed −4.1% / −1.7% (COMPUTED, own CPI)",
 51: "PLAN 3E: casual +21.7% / +22.4% (₹294 → ₹497, ₹232 → ₹387 a day)",
 52: "PLAN 3E: RecCard: IHD-ILO India Employment Report 2024 on 2012-22 (RECREATION)",
 53: "PLAN 3F: answer C: a NEW ticket C punched (C · ANSWERED · BARELY, UNTIL 2025)",
 54: "PLAN 3F: NEXT: IV · WHAT MOVES EARNINGS; arrow out RIGHT",
 55: "PLAN 4A: URBAN ₹26,247 vs RURAL ₹17,841 (salaried averages, one scale)",
 56: "PLAN 4A: ≈ 1.5× (COMPUTED 1.47)",
 57: "PLAN 4B: 2B's job bars, small: ≈ 4×",
 58: "PLAN 4C: women ₹18,353 vs men ₹24,217 (salaried averages, one scale)",
 59: "PLAN 4C: ≈ ₹76 PER ₹100 (COMPUTED) · GROUP AVERAGES · DIFFERENT JOBS, PLACES, HOURS",
 60: "PLAN 4C: hours a week 50.8 vs 42.9; per hour roughly 90 per 100 (COMPUTED, rough)",
 61: "PLAN 4C: NOT 'EQUAL WORK, LESS PAY'",
 62: "PLAN 4D: three 100-cell squares (non-farm salaried, 2025): 58.2 no written contract",
 63: "PLAN 4D: 47.3 no paid leave, 51.7 no social security (ghost 2024 with the comparability caution)",
 64: "PLAN 4E: a generic appointment letter (ILLUSTRATION); CODE ON WAGES · IN FORCE 21 NOV 2025",
 65: "PLAN 4E: the floor wage: FLOOR-WAGE METHOD · RULES OF 8 MAY 2026 (no amount)",
 66: "PLAN 4E: ₹176 A DAY · NON-STATUTORY · AS STATED MARCH 2021",
 67: "PLAN 4F: NEXT: V · THE TAX MIRROR; arrow out LEFT",
 68: "PLAN 5A: MOST WORKERS NEVER FILE (no share computed)",
 69: "PLAN 5B: 6.37 CRORE INDIVIDUAL RETURNS · INCOME TAX DEPT · AY 2021-22 · RELEASED OCT 2023",
 70: "PLAN 5B: ≈ +90% SINCE AY 2013-14 (3.36 crore)",
 71: "PLAN 5B: split bar: 3.47 CRORE UP TO ₹5 LAKH GROSS TOTAL INCOME (54.5%)",
 72: "PLAN 5B: RecCard: the department's caveat (RECREATION)",
 73: "PLAN 5C: AVERAGE DECLARED ≈ ₹7 LAKH · FILERS ONLY",
 74: "PLAN 5C: OVER 2.16 LAKH ABOVE ₹1 CRORE · AY 2023-24 · TO 31 DEC 2023",
 75: "PLAN 5D: TAX YEARS 2025-26 AND 2026-27 · NEW REGIME",
 76: "PLAN 5D: ₹12 LAKH A YEAR: no income tax (new regime)",
 77: "PLAN 5D: ₹1,00,000 a month vs ₹22,699: ≈ 4.4× (COMPUTED; earnings vs taxable income)",
 78: "PLAN 5E: tax data mirrors the filers",
 79: "PLAN 5F: NEXT: VI · QUESTIONS TO ASK; arrow out RIGHT",
 80: "PLAN 6A: FIVE QUESTIONS, THREE HABITS · NOT ADVICE · FOR EDUCATION ONLY",
 81: "PLAN 6A: Q1 WHOSE? the three lanes; P01 (a market in India, CC BY 2.0) as the self-employed world",
 82: "PLAN 6A: the salaried lane: 23.6%",
 83: "PLAN 6B: Q2 WHICH MEASURE? 1D's three objects",
 84: "PLAN 6C: Q3 AVERAGE OR MEDIAN? 2D's queue markers (2.2×)",
 85: "PLAN 6D: Q4 OFFICIAL SURVEY · RESEARCH ESTIMATE · TAX RETURNS",
 86: "PLAN 6D: Q5 WHICH YEAR? BEFORE OR AFTER PRICES? 3B's lines",
 87: "PLAN 6E: habit 1: the same kind of work, the same place (not a headline)",
 88: "PLAN 6E: habit 2: the paperwork as part of the pay: contract, paid leave, pension, health cover",
 89: "PLAN 6E: MORE THAN HALF: NO WRITTEN CONTRACT (58.2%, non-farm salaried, 2025)",
 90: "PLAN 6F: habit 3: once a year, pay against the consumer price index",
 91: "PLAN 6F: a raise below inflation = a fall in real terms",
 92: "PLAN 6F: the data: self-reported, sampled, dated; arrow out LEFT (the 3.0 s gap is the lift-off)",
 93: "PLAN finale: the 100-figure grid returns: 24 blue ₹22,699 / MONTH",
 94: "PLAN finale: 56 terracotta ₹14,861 GROSS / 30 DAYS; 20 green ₹453 / DAY WORKED",
 95: "PLAN finale: every figure lit in its own colour and unit; no sum (end screen: the right 40 % free)",
}
for t in doc["takes"]:
    for l in t["lines"]:
        i = l["id"]
        if i in H:
            l["hero"], l["typed"] = H[i]
        else:
            l["hero"], l["typed"] = PLAN[i], ""
doc["fact_notes"] = [
 "NO NEW RESEARCH: every fact, figure, date and quote is from pipeline/specs/L042_india_salary_research.py and "
 "L042_india_salary_sources.md (built 31 Dec 2026); facts.py holds the research file's MODEL BLOCK verbatim and asserts every "
 "on-screen and spoken figure (FILM BLOCK). SECOND-hand items (the unofficial Rs 15,000 median, CBDT range counts after AY "
 "2021-22, the Rs 178 floor, the first-edition casual wages) are left out.",
 "PLFS 2025 [PLFS-AR-2025] [PIB-PLFS-2025] (January-December 2025, released 27 Mar 2026; the file online is the revised edition "
 "of 29 May 2026): worker shares in usual status 56.2 / 23.6 / 20.2 (self-employed 40.5 own-account + employers, 15.6 unpaid "
 "helpers); 61.6 crore workers aged 15+ (PIB); salaried Rs 22,699 a month (preceding calendar month; Statement 11), self-employed "
 "Rs 14,861 gross in the last 30 days (Statement 13), casual Rs 453 per day worked (Statement 12, REVISED); urban 47.6% / rural "
 "14.1% salaried. COMPUTED: 61.6 crore / 100 = 61.6 lakh per figure ('about 62 lakh'); 56 + 24 + 20 = 100 figures (rounded); "
 "48 and 14 of 100 (rounded).",
 "II (PLAN): Table 51 (2025): managers Rs 50,408 ... elementary occupations Rs 12,270 (4.1x, COMPUTED); 5 of 9 groups below "
 "Rs 22,699; note 'Estimates may be subject to high sampling fluctuations.' WIL 2022-23 [WIL-2024] (pre-tax income per adult, "
 "research estimate, Mar 2024): average Rs 2,34,551, median Rs 1,05,413 (2.2x), top 10% 57.7%, bottom 50% 15.0%; quote 'one would "
 "have to be at nearly the 90th percentile to earn the average income in India.' WIR 2026: top 10% 58% in 2024.",
 "III (PLAN): salaried 19,316 (2022) / 20,408 / 21,455 / 22,699 (2025); CPI calendar averages 172.15 / 181.88 / 190.88 / 195.08 "
 "(MoSPI API, 2012 = 100). COMPUTED: 2022-24 pay +11.1%, prices +10.9%, real +0.2%; 2024-25 pay +5.8%, prices +2.2%, real +3.5% "
 "(Oct 2025 inflation 0.25%); 2022's Rs 19,316 = Rs 21,889 in 2025 prices. 2025 'may not be strictly comparable'. Six years, "
 "Jul-Sep 2017 vs 2023, own CPI: regular urban +1.7 / rural +0.4, self -4.1 / -1.7, casual +21.7 / +22.4 (real). ILO/IHD: 'real "
 "wages of regular workers either remained stagnant or declined' (2012-22).",
 "IV (PLAN): urban Rs 26,247 vs rural Rs 17,841 (1.47x); women Rs 18,353 vs men Rs 24,217 (0.76); hours 50.8 vs 42.9 a week "
 "(7.9 more; PIB); per hour ~0.90 (COMPUTED, rough). Non-farm salaried 2025: 58.2% no written contract, 47.3% not eligible for "
 "paid leave, 51.7% not eligible for any social security benefit (Statement 10). Labour Codes effective 21 Nov 2025 "
 "[PIB-CODES-2025]: appointment letters; a statutory national floor wage; central rules 8 May 2026 set the method, no amount "
 "[PRS-WAGES-2026]; the old non-statutory floor Rs 176 a day (as stated 17 Mar 2021) [PIB-NFLMW-2021].",
 "V (PLAN): 6.37 crore individual returns, AY 2021-22 (3.36 crore in AY 2013-14: +90%); 3.47 crore with gross total income up to "
 "Rs 5 lakh (54.5%); caveat 'This range of income includes individuals having income below taxable limit who may not be filing "
 "returns.'; average gross total income about Rs 7 lakh [PIB-ITR-2023, 26 Oct 2023]. Over 2.16 lakh declared above Rs 1 crore, "
 "AY 2023-24 to 31 Dec 2023 [PTI-RS-2024]. No income tax up to Rs 12 lakh (new regime) from FY 2025-26 [PIB-BUDGET-2025]: Rs 1 lakh "
 "a month = 4.4x the salaried average (COMPUTED).",
 "VI (PLAN): questions and habits only (no instructions; no employer, course, app or platform); 'more than twice' (WIL 2.2x); "
 "'more than half ... no written contract' (58.2%); a raise below the rise in prices is a fall in real terms (definition).",
 "DATE RULE / TIME_SENSITIVE: the voice never says today / now / currently / this year about a tax rule or an earnings figure "
 "(Union Budget 2027-28 due ~1 Feb 2027, nine days before airing): 'the latest annual ... January to December 2025, released in "
 "March 2026'; 'under the rules for the tax years 2025-26 and 2026-27'. Never 'July 2024 to June 2025'. Screen: SRC_PLFS, SRC_WIL, "
 "SRC_ITR, SRC_CRORE, SRC_TAX, SRC_CODES, SRC_RULES, SRC_NFLMW.",
 "CARE: no advice as instructions; no politics (no minister, party, credit or blame; PIB praise lines not quoted); no shaming; "
 "every measure labelled and never mixed; average vs median said each time; COMPUTED labels; the gender gap as group averages "
 "across different jobs, places and hours; data quality said once (line 30).",
 "Chronology lint: after take 1 the years in `text` only move forward (II 2022; III 2022, 2024, 2025; IV 2025; V 2025, 2026). "
 "The ITR years (AY 2021-22, AY 2023-24), the Labour Codes' rules (8 May 2026) and the six-year quarters (2017, 2023) are ON "
 "SCREEN only; the voice says 'a few years old', 'in a later year', 'later rules', 'six years apart'.",
 "Pronunciation test (name_test42.py, small.en + medium.en, beam 5): Periodic Labour Force Survey, lakh, crore (Whisper writes "
 "'core'), casual labour, self-employed, sampling fluctuations, statistics ministry, medians, World Inequality Lab, ninetieth "
 "percentile, consumer price index, International Labour Organization, Code on Wages, gross total income, tax years heard right; "
 "'in force' was heard 'in four' (re-worded: 'which took effect on'); 'Through 2025' was heard 'To 2025' (re-worded: 'On average "
 "in 2025'). PLFS, MoSPI, ITR, CPI, NCO, CWS, ps+ss are not said.",
]
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print("hero / typed / fact_notes written:", P)
