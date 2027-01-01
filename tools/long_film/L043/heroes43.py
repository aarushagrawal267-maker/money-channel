"""L043_sip_explained: hero / typed of every line (1-24 = what chapter I builds; 25-96 = stage 1's PLAN, marked "PLAN": later
stages refine their own lines with heroes43_sN.py) and the fact_notes. Asserts id / text / spoken / gap_after unchanged
against script_voiced.json (once it exists). Then run make_beats.py (0 warnings)."""
import json
import pathlib
import sys

P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L043_sip_explained/script.json")
VOICED = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L043/script_voiced.json")
doc = json.loads(P.read_text())
if VOICED.exists():
    v = json.loads(VOICED.read_text())
    a = [(l["id"], l["text"], l["spoken"], l["gap_after"]) for t in doc["takes"] for l in t["lines"]]
    b = [(l["id"], l["text"], l["spoken"], l["gap_after"]) for t in v["takes"] for l in t["lines"]]
    assert a == b, "the voice fields changed: the voice is FROZEN"

H = {
 1: ("1A frame 0 (moving): two grain bins on one linear ₹ scale, the jute (money put in) rising in both as the camera pushes in; "
     "the slate PAST · 10 YEARS · INDEX, NOT A FUND", "PAST · 10 YEARS · INDEX, NOT A FUND · NIFTY 50 TRI · NSE INDICES · TO 31 DEC 2026"),
 2: ("1A: the left bin's wheat surges to ₹40.8 lakh on 'forty'; XIRR lit", "OCT 2000 – SEP 2010 · ₹40.8 LAKH · XIRR 23.2% A YEAR"),
 3: ("1A: the right bin's wheat rises to ₹15.2 lakh on 'fifteen'", "APR 2010 – MAR 2020 · ₹15.2 LAKH · XIRR 4.6% A YEAR"),
 4: ("1A: the red chalk line snaps across both bins at ₹12 lakh on 'twelve'", "₹12 LAKH PUT IN, BOTH"),
 5: ("1A: dashed copies of the short bin stacked along the tall one on 'three'", "2.7× · COMPUTED · 40.8 ÷ 15.2"),
 6: ("1A: the slate's honesty lines underlined vermilion on 'past' and 'fees'", "BEFORE COSTS AND TAX · COMPUTED"),
 7: ("1A: HOW DOES SIP WORK? stencilled on the floor on 'S-I-P'", "HOW DOES SIP WORK?"),
 8: ("1B: slate A lights (the open question)", "A · THE LATER START: A MISTAKE? · ANSWER: CHAPTER IV"),
 9: ("1B: slate B lights", "B · AVERAGING: WHAT IT REALLY DOES · ANSWER: CHAPTER II"),
 10: ("1B: slate C lights", "C · A COST THAT COMPOUNDS · ANSWER: CHAPTER V"),
 11: ("1B: the hand-off to 1C, an arrow", "NEXT: THE MACHINE"),
 12: ("1C: AMFI's definition on a RECREATION card, 'a fixed amount' marked", "WHAT AN SIP IS · AMFI · WHAT SIP MEANS · RECREATION"),
 13: ("1C: twelve monthly sacks drop into their chalked slots on 'once'; THE UNIT stencilled",
      "1 SACK = ONE MONTH'S ₹10,000 · THE GRAIN IN IT = THE UNITS IT BUYS · MINIMUM ₹500 A MONTH · ₹250 UNDER CHHOTI SIP"),
 14: ("1D: the formula slate, NAV = lit", "NAV · THE PRICE OF ONE UNIT"),
 15: ("1D: the formula fills in on 'net' and 'divided'; worked out daily", "NAV = NET ASSETS ÷ UNITS OUTSTANDING · REG. 43"),
 16: ("1D: the clock at 3:00, the cut-off sector fills on 'three'", "MONEY IN BY 3:00 PM · CLOSING NAV OF THE DAY"),
 17: ("1D: the same ₹10,000 sack pours a big heap (cheap day) and a small heap (dear day)",
      "SAME ₹10,000 · CHEAP DAY · MORE UNITS · DEAR DAY · FEWER UNITS"),
 18: ("1E: the trust as a sealed godown; the regulations dated", "THE TRUST · SEBI (MUTUAL FUNDS) REGULATIONS, 2026 · IN FORCE 1 APR 2026"),
 19: ("1E: the trustee's padlock on the door lights; unit-holder tokens outside", "TRUSTEE COMPANY · HOLDS IT IN TRUST · UNIT HOLDERS"),
 20: ("1E: the AMC's register lights", "AMC · MANAGES THE SCHEME · REG. 12"),
 21: ("1E: the custodian's strongbox and key light", "CUSTODIAN · SAFEKEEPING OF ASSETS · REG. 13"),
 22: ("1F: eleven November jute bars; the 2026 bar and ₹31,965 CRORE land on 'thirty-one'",
      "SIP MONEY, EVERY NOVEMBER · ₹31,965 CRORE · AMFI · NOVEMBER 2026 · RELEASED 10 DEC 2026 · 8.2× IN TEN YEARS"),
 23: ("1F: 9.99 CRORE SIP ACCOUNTS on 'nine', ≈ ₹3,200 PER ACCOUNT on 'three'",
      "9.99 CRORE SIP ACCOUNTS · ≈ ₹3,200 PER ACCOUNT · COMPUTED · ACCOUNTS, NOT PEOPLE"),
 24: ("1F: the hand-off; then U1 (the payoff chalked on) and the turn over the weighing scale to J2", "NEXT: II · AVERAGING, HONESTLY"),
 # ---- PLANS (stages 2-4 refine)
 25: ("PLAN 2A: five SAME ₹10,000 sacks at five chalked price slates (₹10 ... ₹25)", "ILLUSTRATION · MADE-UP PRICES"),
 26: ("PLAN 2A: heaps sized true to units: 1,000 ... 400", "1,000 UNITS · 400 UNITS"),
 27: ("PLAN 2A: the five heaps add up", "3,400 UNITS · ₹50,000"),
 28: ("PLAN 2A: two lines on one ₹ axis: average cost vs average price", "AVERAGE COST ₹14.71 · AVERAGE PRICE ₹16.40 · COMPUTED"),
 29: ("PLAN 2A: more grain in the cheap months (never type the spoken name of the method)", "MORE UNITS WHEN CHEAP"),
 30: ("PLAN 2B: the same five prices reversed", "₹25 → ₹10"),
 31: ("PLAN 2B: the same heaps in reverse", "3,400 UNITS · ₹14.71"),
 32: ("PLAN 2B: a bin ending below the red chalk line", "WORTH ₹34,000 · ₹50,000 IN"),
 33: ("PLAN 2C: two bins side by side (₹85,000 / ₹34,000), the red line at ₹50,000; answer B", "B · ANSWERED"),
 34: ("PLAN 2D: the real 2008 path: 24 monthly heaps, rescaled", "INDEX RESCALED TO ₹10 ON 1 JAN 2008 · NOT A FUND NAV"),
 35: ("PLAN 2D: the biggest heap, 1 Dec 2008", "≈ 2,270 UNITS · 1 DEC 2008 · ₹4.41"),
 36: ("PLAN 2E: a strip of 319 twelve-month windows", "319 PAST 12-MONTH WINDOWS"),
 37: ("PLAN 2E: 223 lump-sum ahead", "≈ 7 IN 10 · COMPUTED · WAITING CASH EARNING NOTHING"),
 38: ("PLAN 2E: FINRA's words on a RECREATION card", "FINRA (US REGULATOR) · 19 MAY 2026 · RECREATION"),
 39: ("PLAN 2E: the salary flip side lit", "A SALARY SIP IS NOT A CHOICE AGAINST A LUMP SUM"),
 40: ("PLAN 2F: the hand-off", "NEXT: III · THE MATHS OF TIME"),
 41: ("PLAN 3A: the calculator formula chalked; the ILLUSTRATION stamp", "ILLUSTRATION · ASSUMED 10% A YEAR · NOT A FORECAST"),
 42: ("PLAN 3A: a 10-year bin", "₹20.7 LAKH · ₹12 LAKH PUT IN"),
 43: ("PLAN 3B: the 20-year bin", "₹76.6 LAKH"),
 44: ("PLAN 3B: the 30-year bin runs off the top; the camera pans up", "₹2.28 CRORE · 3× THE YEARS · 11× THE MONEY"),
 45: ("PLAN 3B: a bracket on the last ten years", "YEARS 21-30 ADD ₹1.51 CRORE"),
 46: ("PLAN 3C: start at 30, stop at 60", "AGE 30 → 60 · ₹2.28 CRORE"),
 47: ("PLAN 3C: start at 35 / 40", "AGE 35 → ₹1.34 CRORE · AGE 40 → ₹76.6 LAKH"),
 48: ("PLAN 3C: the catch-up", "≈ ₹29,768 A MONTH FROM 40 · COMPUTED"),
 49: ("PLAN 3D: yearly sacks growing 5% a row", "+5% A YEAR"),
 50: ("PLAN 3D: the step-up bin beside the flat one", "₹39.7 LAKH IN · ₹1.08 CRORE"),
 51: ("PLAN 3E: 8% and 12% as ghost marks (no hero number for 12%)", "8% · 12% · ASSUMED"),
 52: ("PLAN 3E: AMFI's disclaimer on a RECREATION card", "AMFI CALCULATOR PAGE · RECREATION"),
 53: ("PLAN 3F: the hand-off", "NEXT: IV · REAL HISTORY"),
 54: ("PLAN 4A: the 211-window histogram", "211 WINDOWS · JUL 1999 – DEC 2026 · PAST · COMPUTED"),
 55: ("PLAN 4A: none below zero; the median marked", "NONE LOST · MEDIAN 13.5%"),
 56: ("PLAN 4A: the 5 under 8% lit", "5 UNDER 8%"),
 57: ("PLAN 4B: the best window lit; its monthly path", "OCT 2000 – SEP 2010 · 23.2%"),
 58: ("PLAN 4C: the 2008 ride: value vs money in", "₹1 LAKH → ≈ ₹62,000 · INDEX −59.5% PEAK TO LOW"),
 59: ("PLAN 4C: +31% after 24; 12.7% over ten years", "+31% · 12.7% XIRR"),
 60: ("PLAN 4D: the worst window lit", "APR 2010 – MAR 2020"),
 61: ("PLAN 4D: the crash days", "14 JAN → 23 MAR 2020 · −38%"),
 62: ("PLAN 4D: 4.6% vs prices", "4.6% VS CPI ≈ 5.9% A YEAR · COMPUTED"),
 63: ("PLAN 4D: answer A", "A · ANSWERED · THE DATES DECIDED"),
 64: ("PLAN 4E: twelve more instalments", "₹27.8 LAKH · ₹13.2 LAKH IN · 12.9%"),
 65: ("PLAN 4F: five-year windows: one lost", "APR 2015 – MAR 2020 · −2.8% A YEAR"),
 66: ("PLAN 4F: the hand-off", "NEXT: V · COSTS AND TAX"),
 67: ("PLAN 5A: the BER staircase, 2026 beside 2018", "MAXIMUMS · SEBI (MUTUAL FUNDS) REGULATIONS, 2026"),
 68: ("PLAN 5A: the slabs", "2.10% → 0.95%"),
 69: ("PLAN 5A: extras on top; the exit-load cap", "BROKERAGE UP TO 0.06% · EXIT LOAD ≤ 3% OF NAV"),
 70: ("PLAN 5B: direct vs regular", "DIRECT PLANS: NO COMMISSION"),
 71: ("PLAN 5B: SEBI's FY 2021-22 table", "SEBI DATA · FY 2021-22 · PUBLISHED MAY 2023 · ≈ 0.9-1.1 POINTS"),
 72: ("PLAN 5C: 10% vs 9% over 20 years (ILLUSTRATION)", "₹76.6 LAKH · ₹67.3 LAKH"),
 73: ("PLAN 5C: the real path minus 1% vs 2%; answer C", "₹9.7 LAKH · JAN 2007 – DEC 2026 · C · ANSWERED"),
 74: ("PLAN 5D: the tax slate dated", "TAX LAW IN FORCE DEC 2026 · RATES SINCE 23 JUL 2024"),
 75: ("PLAN 5D: the two rules", "≤ 12 MONTHS: 20% · LONGER: 12.5% ABOVE ₹1.25 LAKH · BEFORE SURCHARGE AND CESS"),
 76: ("PLAN 5E: the old caps struck, the new chalked", "CAPS CUT · 1 APR 2026"),
 77: ("PLAN 5F: the hand-off", "NEXT: VI · STAYING POWER"),
 78: ("PLAN 6A: the latest decade bin", "JAN 2017 – DEC 2026 · 11.8%"),
 79: ("PLAN 6A: yearly SIP money, FY 2020-21's dip beside the index's rise", "FY 2020-21 · −4.0% · INDEX +72.5%"),
 80: ("PLAN 6B: new vs discontinued-or-completed pairs, Oct 2026 lit", "OCT 2026 · 50.68 LAKH NEW SIPS · 59.12 LAKH ENDED"),
 81: ("PLAN 6B: AMFI's footnote on a RECREATION card", "AMFI · FOOTNOTE · RECREATION"),
 82: ("PLAN 6B: no reasons in the data", "NO REASONS RECORDED"),
 83: ("PLAN 6C: new sacks stop arriving; the stack stays", "STOP ≠ SALE"),
 84: ("PLAN 6C: a sale carries sacks out", "LOCKED IN ONLY ON REDEMPTION"),
 85: ("PLAN 6D: Morningstar's US gap", "1.2 POINTS · MORNINGSTAR · US · DECADE TO DEC 2025"),
 86: ("PLAN 6D: the FAJ study beside it", "0.10 · FAJ · 12 MAY 2026 · DISPUTED"),
 87: ("PLAN 6E: habits and questions, not advice", "NOT ADVICE"),
 88: ("PLAN 6E: habit 1", "UNITS, NOT RETURNS"),
 89: ("PLAN 6E: habit 2", "WHAT RATE WAS ASSUMED?"),
 90: ("PLAN 6E: habit 3", "WHAT DOES IT COST? HOW IS IT TAXED?"),
 91: ("PLAN 6E: habit 4", "WHAT WOULD A FALL MEAN?"),
 92: ("PLAN 6E: habit 5", "A STOP OR A SALE?"),
 93: ("PLAN 6F: the last question; then U6 and the lift-off", "WHICH DATES?"),
 94: ("PLAN finale: the two bins again, over the whole godown", "₹40.8 LAKH · ₹15.2 LAKH"),
 95: ("PLAN finale: the 211-window histogram behind them", "211 TEN-YEAR WINDOWS"),
 96: ("PLAN finale: the end screen (nothing in the right 40 %)", "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"),
}
NOTES = [
    "NO NEW RESEARCH: every fact, figure, date and quote is from pipeline/specs/L043_sip_explained_research.py and "
    "L043_sip_explained_sources.md (built 31 Dec 2026); facts.py holds the research file's MODEL BLOCK verbatim and asserts every "
    "on-screen and spoken figure (FILM BLOCK). SECOND-hand items (SEBI Handbook Table 69 'premature terminations', the 8-digit "
    "account counts, fund-house behaviour-gap figures, the ~1.35 crore FY17 accounts, FIFO per instalment) are left out.",
    "THE TITLE WINDOWS (PAST, INDEX NOT A FUND, BEFORE COSTS AND TAX, COMPUTED): ₹10,000 on the first trading day of each month "
    "into the Nifty 50 TRI (NSE Indices daily closes), valued at the last close of month 120: Oct 2000 - Sep 2010 -> ₹40,82,833 "
    "(XIRR 23.2%); Apr 2010 - Mar 2020 -> ₹15,21,288 (XIRR 4.6%); ₹12 lakh in both; 40.8 / 15.2 = 2.7 ('almost three times'). "
    "Title 'How Does SIP Work? ₹10,000 a Month: ₹15 Lakh or ₹41 Lakh' rounds them (asserted).",
    "I · THE MACHINE: AMFI's definition (exact, RECREATION R1) and minimums ₹500 / ₹250 (Chhoti SIP) [AMFI-SIP-PAGE]; NAV "
    "computed daily = net assets ÷ units outstanding, reg. 43 [SEBI-MFREGS-2026]; the 3:00 pm cut-off and closing NAV of the day "
    "funds are available, master circular paras 9.4.2-9.4.3 [SEBI-MC-2026]; trust (reg. 9(1)), trustee company holds in trust "
    "(2(1)(bbb)), appoints the AMC (12(1)(a)), custodian for safekeeping (13) [SEBI-MFREGS-2026], regulations in force 1 Apr "
    "2026; November 2026: ₹31,965 crore, 998.92 lakh contributing accounts (9.99 crore), released 10 Dec 2026 [AMFI-SIP-PAGE, "
    "AMFI-NOTE-2026-11]; ₹3,200 per account = 31,965 crore ÷ 998.92 lakh (COMPUTED); Nov 2016 ₹3,884 crore -> 8.2× (COMPUTED).",
    "II · AVERAGING (ILLUSTRATION, made-up prices ₹10 / 12 / 15 / 20 / 25): 1,000 / 833.3 / 666.7 / 500 / 400 units = 3,400 for "
    "₹50,000; average cost ₹14.71 vs average price ₹16.40; reversed: the same 3,400, worth ₹34,000 at ₹10. Real path: the index "
    "rescaled to ₹10 on 1 Jan 2008: 1,000 units, then 2,269 ('about 2,270') on 1 Dec 2008 at ₹4.41 (eleven months later). Lump "
    "sum vs 12-month SIP: the lump sum ahead in 223 of 319 past windows (70%, cash earning nothing; 195 = 61% at 6%) [NI-TRI, "
    "COMPUTED]; FINRA 19 May 2026 (exact words).",
    "III · TIME (ILLUSTRATION, assumed 10%, AMFI calculator method FV = P((1+i)^n - 1)/i × (1+i), i = rate/12) [AMFI-MFSH]: 10 "
    "years ₹20,65,520; 20 ₹76,56,969; 30 ₹2,27,93,253 (11.0×); years 21-30 add ₹1.51 crore > ₹76.6 lakh; start 35 ₹1.34 crore, "
    "40 ₹76.6 lakh; catch-up from 40 ₹29,768 a month ('nearly ₹30,000'); 5% step-up 20 years ₹1,08,25,700 for ₹39,67,914 put "
    "in; the AMFI calculator page's disclaimer (exact). 177's 12% / end-of-month / ₹99 lakh figures are NOT used.",
    "IV · HISTORY [NI-TRI, COMPUTED]: 211 ten-year windows Jul 1999 - Dec 2026: none negative, median 13.5%, 5 under 8%, 151 at "
    "12%+; best Oct 2000 - Sep 2010 23.2% (the index fell from Feb 2000's close to Oct 2000); S2008: Jan 2008, ten instalments "
    "₹1 lakh -> ₹61,868 ('about ₹62,000', -38.1%), 24 -> +31.2%, ten years 12.7%; index -59.5% 8 Jan -> 27 Oct 2008; worst Apr "
    "2010 - Mar 2020 4.6% vs CPI 5.9% a year (Apr 2011 - Mar 2020, MoSPI, COMPUTED); the index -38.3% 14 Jan -> 23 Mar 2020; "
    "+12 instalments to Mar 2021 ₹27.8 lakh for ₹13.2 lakh (12.9%); five-year windows: one negative (Apr 2015 - Mar 2020, -2.8%).",
    "V · COSTS AND TAX: BER caps (maximums) 2.10% first ₹500 crore ... 0.95% above ₹50,000 crore (500 + 250 + 1,250 + 3,000 + 5,000 "
    "+ 40,000), in force 1 Apr 2026, every slab below 2018's; brokerage up to 0.06% and levies on top; exit load ≤ 3% of NAV "
    "[SEBI-MFREGS-2026]; direct plans (no distribution commission, separate NAV) [SEBI-MC-2026]; FY 2021-22 regular minus direct "
    "total TER 0.87-1.12 points ('about one point') [SEBI-CP-TER-2023]; 10% vs 9% over 20 years ₹76.6 vs ₹67.3 lakh "
    "(ILLUSTRATION); real Jan 2007 - Dec 2026 path minus 1% vs 2% a year ₹78.3 vs ₹68.6 lakh = ₹9.7 lakh (COMPUTED); tax in force "
    "Dec 2026 (Income-tax Act, 2025 ss. 196 / 198; rates since 23 Jul 2024): 20% up to 12 months, 12.5% above ₹1.25 lakh a year, "
    "before surcharge and cess [ITA-2025-ICAI, CBDT-FAQ-2024].",
    "VI · STAYING POWER: latest decade Jan 2017 - Dec 2026 11.8% [NI-TRI]; FY 2020-21 SIP money -4.0% (the only fall FY17-FY26) "
    "while the index rose 72.5% Apr 2020 - Mar 2021 [AMFI-SIP-PAGE, NI-TRI]; Oct 2026 50.68 lakh new vs 59.12 lakh discontinued / "
    "tenure completed, after Sep 2026's -6.0%; the SEBI guideline footnote (3 failed consecutive instalments) [AMFI-SIP-PAGE]; "
    "Morningstar Mind the Gap 2026 (US, decade to Dec 2025) 1.2 points; FAJ 12 May 2026 0.10% a year on the same data, disputed.",
    "THE DATE RULE / TIME_SENSITIVE: the voice dates the scale ('In November 2026, by AMFI data released on 10 December 2026') "
    "and the tax ('rates in place since 23 July 2024, under the tax law in force in December 2026'; 'a Union Budget can change "
    "the tax'), says 'the latest decade, to December 2026', and never says today / now / currently / this year / this month "
    "about a figure or rule. On screen: SRC_AMFI, SRC_TRI + PAST, SRC_REGS, SRC_DVR, SRC_TAX, ILLUS (facts.py).",
    "CARE: no instructions (habits are gerunds, questions; 'So, not advice'); no fund, AMC, app, platform or distributor named; "
    "stopping is not selling (lines 83-84); no shaming ('People stop for many [reasons]'); the gap studies in one breath (85-86); "
    "costs 'cut in April 2026', 'about one point', dated 2021-22; nominal vs real (62). Chronology lint: after take 1 the years "
    "in `text` only move forward (IV 1999 -> 2021, V 2021 -> 2026, VI 2026); the 2008 unit path (II), the FY 2020-21 dip and the "
    "real 20-year path are dated ON SCREEN only.",
    "PRONUNCIATION TEST (31 Dec / 1 Jan, tools/long_film/L043/name_test43.py, names.txt): 'S-I-P' read as letters (Whisper 'SIP', "
    "0.58-0.68 s a token, like 'ess eye pee'), 'N-A-V' as letters, 'SEBI' and 'AMFI' as written, lakh / crore heard right; "
    "'see-bee' heard 'CB' (not used); 'rupee-cost' heard 'root-be-cost' by medium (the spoken text drops the hyphen); FINRA is "
    "never said aloud ('A US regulator's investor guide'); 'cess' heard 'SES' (screen only).",
]
for t in doc["takes"]:
    for l in t["lines"]:
        l["hero"], l["typed"] = H[l["id"]]
doc["fact_notes"] = NOTES
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print("heroes written:", len(H), "lines;", len(NOTES), "fact notes")
