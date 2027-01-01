"""L044_nirma: hero / typed of every line (1-22 = what chapter I builds; 23-94 = stage 1's PLAN, marked "PLAN": later stages
refine their own lines with heroes44_sN.py) and the fact_notes. Asserts id / text / spoken / gap_after unchanged against
script_voiced.json (once it exists). Then run make_beats.py (0 warnings)."""
import json
import pathlib
import sys

P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L044_nirma/script.json")
VOICED = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L044/script_voiced.json")
doc = json.loads(P.read_text())
if VOICED.exists():
    v = json.loads(VOICED.read_text())
    a = [(l["id"], l["text"], l["spoken"], l["gap_after"]) for t in doc["takes"] for l in t["lines"]]
    b = [(l["id"], l["text"], l["spoken"], l["gap_after"]) for t in v["takes"] for l in t["lines"]]
    assert a == b, "the voice fields changed: the voice is FROZEN"

H = {
 1: ("1A frame 0 (moving): a plain clear pouch pours white powder into the left teak trough on ONE linear price axis (₹0-14 a "
     "kilo) as the camera pushes in; the fill lands at ₹3 on 'three'", "ONE KILO · 1969 · ₹3 · NIRMA'S OWN SITE · OUTLOOK, 2017"),
 2: ("1A: a thin layer tops the left trough up to ₹3.50 on 'half' (the ₹3 tick stays: the price BY SOURCE)",
     "₹3.50 · OUTLOOK, 1997 · BUSINESS TODAY"),
 3: ("1A: the plain white carton pours the right trough up to ₹13 on 'thirteen'", "₹13 · CHEAPEST BRAND · 1969"),
 4: ("1A: the tall column is ruled into quarters; the first quarter lights rose and meets the short column", "≈ ¼ · ₹3–₹3.50 = 23–27% OF ₹13 · COMPUTED"),
 5: ("1A: the question painted on the salt in rose (a tin stencil lifts away)", "CHEAP — AND STILL IN BUSINESS? · 1 POUCH = 1 KILO"),
 6: ("1B: the same two kilos on ONE linear axis ₹0-700 in 2025 rupees; the troughs fill to ₹160-₹186 and ≈ ₹690",
     "THE SAME KILOS · AT 2025 PRICES · ₹160 · ₹186 · ≈ ₹690 · COMPUTED · WORLD BANK CPI FOR INDIA, 1969 → 2025"),
 7: ("1B: a third trough (a plain white pouch) fills to ₹93 on 'ninety-three'", "₹93 · A MASS-MARKET KILO · WHEEL 1 KG MRP · AS REPORTED 10 NOV 2026"),
 8: ("1B: two dashed copies of the ₹93 column stack up beside the ₹186 column: it matches", "≈ 2× · ₹186 ÷ ₹93 = 2.0 · ₹160 ÷ ₹93 = 1.7 · COMPUTED"),
 9: ("1B: the caveat tag lights under the chart", "NOT THE SAME PRODUCT OR PACK · CPI TO 2025 ONLY · 57 YEARS"),
 10: ("1C: tin plate A lights (open question)", "A · PRICE OR COST? · ANSWER: CHAPTER II"),
 11: ("1C: tin plate B lights", "B · THE GIANT'S REPLY? · ANSWER: CHAPTER III"),
 12: ("1C: tin plate C lights", "C · SODA ASH IN CALIFORNIA? · ANSWER: CHAPTERS IV – V"),
 13: ("1C: tin plate D lights", "D · CHEAP: DID IT LAST? · ANSWER: CHAPTER VI"),
 14: ("1C: the hand-off, an arrow out", "NEXT: THE MARKET, 1959 – 1969"),
 15: ("1D: the year line 1959-1969 painted on the salt; 1959 marked on 'fifty-nine'", "1959 · SURF LAUNCHED · HUL CHRONOLOGY"),
 16: ("1D: Nirma's own words on a RECREATION card, 'only premium segment' marked", "NIRMA LTD · OUR HISTORY (WEBSITE) · RECREATION"),
 17: ("1D: the card's 'very few players ... MNCs' marked", "NIRMA.CO.IN · READ 31 DEC 2026"),
 18: ("1E: the BIS foreword on a RECREATION card, 'spray dried ... large scale sector' marked", "IS 4955 · FOREWORD · RECREATION"),
 19: ("1E: a generic spray tower draws itself; slurry sprays in, powder falls out", "SPRAY TOWER · GENERIC DIAGRAM · LARGE-SCALE PLANTS"),
 20: ("1E: a dated tin plate: soap prices controlled informally, 1968-1974", "SOAP PRICES · CONTROLLED INFORMALLY · 1968 – 1974 · HUL CHRONOLOGY"),
 21: ("1F: the Darden case abstract on a RECREATION card, 'previously ignored market segment' marked",
      "DARDEN SCHOOL · CASE SERIES · 3 SEP 2004 · RECREATION"),
 22: ("1F: a generic mixing pan: the paddle turns, powder heaps; empty plain pouches stacked; NEXT: II and the arrow",
      "1969 · AHMEDABAD · A MIXING PAN · GENERIC · NEXT: II · CHEAP BY DESIGN"),
}
PLAN = {   # stage 1's plan for lines 23-94 (later stages refine; keep CARE and the DATE RULE)
 23: "2A: a plain government-office file tag (no emblem) · KARSANBHAI PATEL · CHEMISTRY GRADUATE · GUJARAT GOVT, MINING AND GEOLOGY (no likeness)",
 24: "2A: a bicycle path painted across the salt; 15-20 plain pouches drop into a carrier basket one by one · AS BUSINESS TODAY TELLS IT",
 25: "2A: a typed slip on each pouch: MONEY BACK · THE BETTER INDIA, 4 FEB 2019",
 26: "2B: Nirma's words on a RECREATION card: indigenous process, packaging and low-profiled marketing · NIRMA.CO.IN · READ 31 DEC 2026",
 27: "2B: Prahalad & Hart's words on a RECREATION card · STRATEGY+BUSINESS · 10 JAN 2002",
 28: "2C: THE PACK: a plain clear plastic pouch beside a plain carton (generic) · OUTLOOK, 18 OCT 1997",
 29: "2C: THE SELLING: a tin plate · JINGLE · LATE 1970s · POORNIMA ADVERTISING (AFAQS, 15 DEC 2025) · title phrase only",
 30: "2D: THE PROCESS: a spray tower (1A's 1968 grade) beside a dry-mix pan: IS 4955 · DRY-MIXED GRADE ADDED 1978 · BIS",
 31: "2D: the 1981 case file (RECREATION citation only): GUJARAT HIGH COURT · 1981 E.L.T. 617 · WITHOUT THE AID OF POWER · EXEMPT",
 32: "2D: NIRMA CHEMICAL WORKS & ORS. v. UNION OF INDIA · A COURT-UPHELD EXEMPTION (never 'evasion'; no duty figure)",
 33: "2E: MANY HANDS: simple figures (no likeness) mixing and packing, a shopkeeper's counter with plain pouches; NIRMA PRIVATE LIMITED · INCORPORATED 25 FEB 1980 · TRIKAMPURA (screen only)",
 34: "2F: NEXT: III · THE GIANT'S ANSWER + arrow",
 35: "3A: the INSEAD abstract on a RECREATION card · INSEAD CASE 4985 · 18 DEC 2002",
 36: "3A: Prahalad & Hart: 'initially dismissed' (RECREATION)",
 37: "3B: a tin plate: PROJECT STING · DARDEN CASE SERIES, 2004 (the acronym's expansion is SECOND: never shown)",
 38: "3B: WHEEL · LAUNCHED 'IN THE 1980s' · HUL (no year, no pack: a plain white pouch labelled only by a typed word)",
 39: "3C: a river-wash diagram: LESS OIL TO WATER · FOR RIVERS AND PUBLIC WATER · PRAHALAD & HART",
 40: "3C: one big plant splits into many small ones on the map of pans (decentralised)",
 41: "3C: the cost structure rebuilt: a stack of blocks re-stacked lower (no invented figures)",
 42: "3C: the spine: COSTS REBUILT",
 43: "3D: dated card 1: 40% · DETERGENTS AND WASHING POWDER · OUTLOOK, 18 OCT 1997",
 44: "3D: dated card 2: 38% EACH · NIRMA AND HLL · c.2001 · PRAHALAD & HART, CITING INDIAINFOLINE",
 45: "3D: DIFFERENT MEASURES · TWO SNAPSHOTS, NOT A LINE",
 46: "3E: HUL'S CLAIM · 167 MILLION HOUSEHOLDS · UNDATED PAGE, READ 31 DEC 2026",
 47: "3F: NEXT: IV · MAKING THE INGREDIENTS + arrow",
 48: "4A: Nirma's timeline: 1987 DETERGENT CAKE · 1990 BATHING SOAP (NIRMA'S TIMELINE)",
 49: "4A: LISTED · BSE 4 APR 1994 (a date only: no share talk)",
 50: "4A: OVER 7 LAKH TONNES A YEAR · 1997 · OUTLOOK (vs 15-20 packets a day, 1969: separate panels)",
 51: "4B: Karsanbhai Patel's only quote on a RECREATION card · OUTLOOK, 18 OCT 1997",
 52: "4B: BACKWARD INTEGRATION = MAKING YOUR OWN RAW MATERIALS",
 53: "4C: the supply chain on the salt: SALT + LIMESTONE → SODA ASH; LAB → POWDER",
 54: "4C: ALINDRA · LAB PLANT · 1997 · 18 MONTHS (a Gujarat map inset)",
 55: "4D: KALATALAV · SODA ASH + SALT WORKS · 1997 (the salt pans of this world)",
 56: "4D: SALT + LIMESTONE → SODA ASH (generic diagram)",
 57: "4D: PORBANDAR · 2005 · SAURASHTRA CHEMICALS",
 58: "4E: Nirma's words: 'including its competitors' (RECREATION)",
 59: "4E: SODA ASH 4,000 TONNES A DAY · NIRMA.CO.IN · READ 31 DEC 2026 (undated page: 'the company says')",
 60: "4F: NEXT: V · TWO COUNTRIES AND CEMENT + arrow",
 61: "5A: a map: Gujarat + Trona, California · SEARLES VALLEY MINERALS · 27 DEC 2007",
 62: "5A: 3 PLANTS · A 30-MILE RAILWAY · TERMS NOT DISCLOSED (P01 photo: Searles mineral facility, Trona; credit line)",
 63: "5B: DELISTED · BSE / NSE 28 MAR 2012 (a date only)",
 64: "5C: cement capacity panels (NOT one axis with the rest): NIMBOL 2014 · 2.3 MMTPA",
 65: "5C: LAFARGE INDIA · 2016 · ≈ 11 MTPA · 3 PLANTS + 2 GRINDING STATIONS",
 66: "5C: EV ≈ $1.4 BN ≈ ₹9,400 CRORE · COMPUTED · 2016 AVERAGE RATE",
 67: "5C: NUVOCO VISTAS · LISTED 23 AUG 2021 (a date only)",
 68: "5D: PHARMA INGREDIENTS · 2024 · 74.87% (ALIVUS)",
 69: "5C: 27 MMTPA · NUVOCO · FY2025-26 (REPORTED 12 OCT 2026)",
 70: "5E: NIRMA LTD · FY2025-26 · ANNUAL REPORT, 28 MAY 2026",
 71: "5E: ₹12,005 CRORE · CONSOLIDATED · THE GROUP, INCL. US AND PHARMA",
 72: "5E: ₹7,091 CRORE · STANDALONE · 71 PANS (1 PAN = ₹100 CRORE OF SALES A YEAR)",
 73: "5E: the pans fill: SODA ASH ₹2,520 CR (36%) vs SOAPS AND DETERGENTS ₹1,846 CR (26%) · COMPUTED",
 74: "5E: the soda ash heap outgrows the powder heap (payoff)",
 75: "5F: NEXT: VI + arrow",
 76: "6A: the two dated share cards again (38% EACH, c.2001)",
 77: "6A: the 2026 report line on a RECREATION card · 28 MAY 2026",
 78: "6A: CHEAP HAS CHEAPER RIVALS (the company's word: unorganised players)",
 79: "6B: the US bill: ₹533 CR WRITTEN DOWN · FY2025-26 (pans drained)",
 80: "6B: TURNOVER ₹2,371 CR · LOSS ₹211 CR · FY2025-26 · AOC-1",
 81: "6B: + ₹346 CR PROVIDED · JUL-SEP 2026 · RESULTS OF 5 NOV 2026 (≈ ₹879 CR IN TWO PERIODS · COMPUTED)",
 82: "6B: the company's words (RECREATION): earthquake 2019, COVID, California regulation, trade uncertainty",
 83: "6B: AS OF THE NOVEMBER 2026 RESULTS",
 84: "6C: IISc · MARCH 2017 · PHOSPHATE BUILDERS AND LAKES · GENERAL, NOT ABOUT NIRMA'S FORMULA",
 85: "6C: DEMERGER · PROPOSED 15 APR 2026 · WITHDRAWN 25 AUG 2026",
 86: "6C: 'CHANGE IN BUSINESS PRIORITIES' (the company's words)",
 87: "6D: NOT ADVICE · FOUR OBSERVATIONS (four tin plates)",
 88: "6D: plate 1: PROCESS · PACK · ROUTE",
 89: "6D: plate 2: OWNING THE RAW MATERIALS",
 90: "6D: plate 3: THE SAME INTEGRATION, ABROAD",
 91: "6D: plate 4: SOURCE AND DATE (₹3 OR ₹3.50)",
 92: "FINALE: 1A's two kilos return BIG with a third: ₹93 (WHEEL 1 KG MRP · AS REPORTED 10 NOV 2026)",
 93: "FINALE: a soda ash heap beside the powder heap: ₹2,520 CR > ₹1,846 CR · STANDALONE · FY2025-26",
 94: "FINALE: the whole salt works, left of 54%; FOR EDUCATION ONLY · NOT FINANCIAL ADVICE",
}
for t in doc["takes"]:
    for l in t["lines"]:
        i = l["id"]
        if i in H:
            l["hero"], l["typed"] = H[i]
        else:
            l["hero"], l["typed"] = "PLAN: " + PLAN[i], ""

NOTES = [
 "NO NEW RESEARCH. Every fact, figure, date and quote is from pipeline/specs/L044_nirma_research.py and L044_nirma_sources.md "
 "(built 31 Dec 2026; tags READ / READ* / SECOND / COMPUTED). facts.py holds the research file's docstring and code VERBATIM (the "
 "MODEL BLOCK) and the FILM BLOCK, which asserts every figure and rounding the voice says.",
 "TITLE: 'Nirma Success Story: From a Bicycle to Soda Ash and Cement' (58 characters; the research's TITLE_IDEA): searchable "
 "phrase first (search = 35% of views, docs/analytics/2026-12-30.md); the gap (why would a detergent maker end up with soda ash and "
 "cement?) is paid by IV-V; true: the bicycle is Business Today's telling (line 24, attributed), soda ash from 1997 (Kalatalav, "
 "Porbandar 2005, California 2007), cement from 2014 (Nimbol) and 2016 (Lafarge India). Not 'Nirma vs Surf', no 'took on a giant', "
 "no ₹ price, not L040's 'How Did X Start? A to B'.",
 "HOOK (1-9): ₹3 a kilo (Nirma's own site; Outlook 2017) and ₹3.50 (Outlook 18 Oct 1997; Business Today) vs ₹13 'the cheapest "
 "brand' (Nirma's site; Outlook 1997) in 1969: 23-27% of the price (COMPUTED: 3/13, 3.5/13) = 'roughly a quarter'. Real terms "
 "(COMPUTED, World Bank CPI for India 2010 = 100: 1969 4.3753, 2025 233.0631, x53.3): ₹3 -> ₹160, ₹3.50 -> ₹186, ₹13 -> ≈ ₹690 in 2025 "
 "rupees; a mass-market kilo (Wheel 1 kg MRP) ₹93 as reported 10 Nov 2026 (Daily Jagran with PTI; BW Retail World): 186/93 = 2.0, "
 "160/93 = 1.7 -> 'nearly twice'; different products and packs; CPI to 2025 only (still ~2x with 5% more inflation: asserted). "
 "The 1969 price is stated ONCE (the hook), with both figures, as the brief allows (Short 163 is the door into this film).",
 "CHAPTER I (14-22): Surf launched 1959 (HUL chronology); Nirma's website: the 1960s-70s market 'had only premium segment, with "
 "very few players and was dominated by MNCs' (RECREATION card, real words); IS 4955 foreword (BIS, Dec 2001): first published 1968, "
 "'covered primarily the spray dried powders produced by large scale sector' (RECREATION); HUL chronology: informal price control "
 "on soap 1968-1974; Darden case series (3 Sep 2004) abstract: 'previously ignored market segment' (RECREATION). The founder: a "
 "chemistry graduate (Gujarat University, DRHP 2021) in the Gujarat government's Department of Mining and Geology (The Better India "
 "2019; Business Today 2023). No likeness, no age.",
 "CHAPTERS II-VI (PLAN; the voice is frozen): II process / pouch / selling / rules with every 'cheaper because' attributed (Nirma's "
 "words; Prahalad & Hart 10 Jan 2002; Outlook 1997 pouches; afaqs 15 Dec 2025 jingle late 1970s; BIS 1978 dry-mix grade and the "
 "1981 Gujarat High Court case, 1981 E.L.T. 617, cited by the Supreme Court 17 Sep 1991, side by side; a court-upheld exemption). "
 "III INSEAD 18 Dec 2002 'overtakes'; Prahalad & Hart 'initially dismissed', Wheel's design and rebuilt costs; Darden 'STING' (name "
 "only); Wheel 'in the 1980s' (HUL); shares as two dated cards (40%, Outlook Oct 1997; 38% each, c.2001, Prahalad & Hart citing "
 "IndiaInfoline); HUL's undated 167 million households claim. IV cake 1987, soap 1990 (Nirma's timeline); listed BSE 4 Apr 1994 "
 "(date only); over 7 lakh tonnes a year (Outlook 1997); the 1997 quote; LAB plant at Alindra (18 months) and soda ash + salt works "
 "at Kalatalav (1997); Porbandar 2005; 'including its competitors'; soda ash 4,000 t/day (website, read 31 Dec 2026). V Searles "
 "Valley Minerals 27 Dec 2007 (3 plants, 30-mile railway, terms not disclosed); delisted 28 Mar 2012 (date only); Nimbol 2014 2.3 "
 "MMTPA; Lafarge India 11 Jul 2016 ~11 MTPA, EV ~$1.4 bn ≈ ₹9,400 crore (COMPUTED at the 2016 average rate 67.195); Nuvoco listed 23 "
 "Aug 2021; Alivus 6 Mar 2024 (74.87%); Nuvoco 27 MMTPA FY2025-26 (reported 12 Oct 2026); FY2025-26 (annual report 28 May 2026): "
 "consolidated ₹12,005 crore, standalone ₹7,091 crore, soda ash ₹2,520 crore > soaps and detergents ₹1,846 crore. VI the giant caught "
 "up; the 2026 report's 'unorganized players'; ₹533 crore impairment (FY26), SVM turnover ₹2,371 crore and loss ₹211 crore (FY26 "
 "AOC-1), ₹346 crore guarantee provision (Jul-Sep 2026, results of 5 Nov 2026), causes in the company's words; IISc (Mar 2017) on "
 "phosphates (general); demerger approved 15 Apr 2026, withdrawn 25 Aug 2026 ('change in business priorities'); four observations, "
 "not advice; the finale back to the hook's kilos with ₹93 and the soda ash heap.",
 "DATE RULE / TIME_SENSITIVE: the voice dates every results figure ('in the year to March 2026', 'annual report of 28 May 2026', "
 "'July to September 2026', 'as of the November 2026 results'; 'proposed ... April 2026 ... withdrew it ... August 2026'; Nuvoco '27 "
 "million tonnes a year ... in the year to March 2026'; the ₹93 kilo 'reported in November 2026'); never today / now / currently / "
 "this year / latest (make_script44.py checks). On screen: SRC_AR26, SRC_H1, SRC_NUVOCO, SRC_HUL, SRC_WHEEL, SRC_WEB, SRC_CPI, "
 "SRC_FX; CONSOLIDATED / STANDALONE every time.",
 "LEFT OUT (research LEFT_OUT / CARE): the family tragedy and the brand name's origin (not a word); jingle lyrics beyond the title "
 "phrase; every pack, logo, mascot and ad (drawn packs are plain, typed tags only); politics; share prices, IPO / delisting prices, "
 "market cap, promoter stakes, net worth; folklore (phosphate-free, cash-only dealers, STING's expansion, 'world's largest brand'); "
 "SECOND market shares (HLL 41%->7%, FY2014-15 shares); Wheel's year; Mahuva (optional: not used); honorifics.",
 "PRONUNCIATION (name test, 1 Jan 2027; tools/long_film/L044/names_test.log): see STATE.md 'The voice'.",
]
doc["fact_notes"] = NOTES
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print("heroes written:", len(H), "built lines,", len(PLAN), "planned")
