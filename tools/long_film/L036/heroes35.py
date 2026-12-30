"""Sets hero / typed of every line of films/L035_infosys/script.json (lines 1-17 = what chapter 1 builds; 18-99 = stage
1's PLAN, marked PLAN: later stages refine them). Asserts id / text / spoken / gap_after of every line unchanged against
scratchpad/L035/script_voiced.json (the voice was built from it). Then run make_beats.py."""
import json, pathlib
P = pathlib.Path("/home/user/money-channel/films/L035_infosys/script.json")
FROZEN = json.load(open("/tmp/claude-0/s/304593061043/scratchpad/L035/script_voiced.json"))
H = {
 1: ("FRAME 0 (1A, a true-scale contrast in TIME): 1981 · ₹10,000 (coral) · SUDHA MURTY · HER SAVINGS on the left; the paper "
     "stopwatch dial between (ONE SECOND round the face, the FY2025-26 average 0.18 s as a coral wedge, a split-pin hand "
     "turning once a second); WHILE YOU WATCH: a counter stepping ₹10,000 at a time at that average; all on screen at t = 0",
     "1981 · ₹10,000 · SUDHA MURTY · HER SAVINGS · HER OWN ACCOUNT, 2024 · BUSINESS TODAY · 15 MAR 2024 · ONE SECOND · "
     "FY2025-26 AVERAGE · WHILE YOU WATCH · AT THE FY2025-26 AVERAGE"),
 2: ("1A: the right block FY2025-26 · ₹10,000 OF REVENUE, ON AVERAGE, EVERY · 0.18 s (coral); the wedge pings on 'fifth'; "
     "₹1,78,650 CRORE A YEAR = ₹56,650 A SECOND · NOMINAL ₹ · INFOSYS · 23 APR 2026",
     "FY2025-26 · ₹10,000 OF REVENUE, ON AVERAGE, EVERY · 0.18 s · ₹1,78,650 CRORE A YEAR · = ₹56,650 A SECOND · NOMINAL ₹ · "
     "INFOSYS · 23 APR 2026"),
 3: ("1B (TRUE SCALE, ONE DOT = ONE PERSON): a printed field of 3,28,594 dots (640 x 514, the last row cut short), the first 7 "
     "coral (the founders) with a ring and a magnifier callout; 7 FOUNDERS · 1981 on 'Seven'; 3,28,594 lands on 'Three'; "
     "≈ 46,942 FOR EVERY FOUNDER on 'March'; the camera pushes in until the grey resolves into dots, then pulls back",
     "7 · FOUNDERS · 1981 · 3,28,594 · EMPLOYEES · 31 MAR 2026 · ≈ 46,942 FOR EVERY FOUNDER · INFOSYS 20-F · FILED 15 JUN 2026 · "
     "ONE DOT = ONE PERSON"),
 4: ("1C: a cut-paper rotary telephone (silent); a strip of 12 months pulled out from under it on 'year', bracketed ≈ 1 YEAR "
     "(coral); the source in Murthy's words",
     "A TELEPHONE CONNECTION · J F M A M J J A S O N D · ≈ 1 YEAR · IN N. R. NARAYANA MURTHY'S WORDS · N. R. NARAYANA MURTHY · WHARTON TALK · "
     "20 MAY 2001"),
 5: ("1C: two lift-the-flaps light on 'copy', both closed until chapter VI", "YOU CAN COPY · YOU CAN'T COPY · OPENS AT STOP VI"),
 6: ("1D: THREE OPEN QUESTIONS as lift-the-flaps (laid out pale, fronts hidden until lit): A lights on 'how' (1990 · AN OFFER "
     "TO SELL THE COMPANY / PRICE: $ ? / OPENS AT STOP II); right, THE ROUTE · SIX STOPS (I-VI), a coral ring A beside II",
     "A · 1990 · AN OFFER TO SELL THE COMPANY · PRICE: $ ? · OPENS AT STOP II · THE ROUTE · SIX STOPS · I THE START · II THE WAIT · "
     "III THE ISSUE · IV THE MODEL · V THE SHARE · VI TODAY"),
 7: ("1D: B lights on 'hundred' (1993 · THE FIRST PUBLIC ISSUE / 100 SHARES: ₹ ? / OPENS AT STOP VI), ring B beside VI",
     "B · 1993 · THE FIRST PUBLIC ISSUE · 100 SHARES: ₹ ? · OPENS AT STOP VI"),
 8: ("1D: C lights on 'seventy' (BY APRIL 2000 · THE STAFF / ≈ 270 DOLLAR MILLIONAIRES / OPENS AT STOP V), ring C beside V",
     "C · BY APRIL 2000 · THE STAFF · ≈ 270 DOLLAR MILLIONAIRES · OPENS AT STOP V"),
 9: ("1D: FOUNDERS: OUTSIDE THE PLAN lights (coral) under card C on 'out'; III and IV light", "FOUNDERS: OUTSIDE THE PLAN"),
 10: ("1E: a printed card INCORPORATED · 20-F: 2 JUL (on 'registered'), 1981 (coral, on 'nineteen'), PUNE (on 'Pune'), "
      "INFOSYS CONSULTANTS / PVT. LTD. (on 'Consultants'); seven paper-doll figures holding hands, laid out pale",
      "INCORPORATED · 20-F · 2 JUL · 1981 · PUNE · INFOSYS CONSULTANTS · PVT. LTD."),
 11: ("1E: each of the seven figures lit (a coral dot) with its name tag on its name; then THE CHAIN (the courier: the same "
      "seven, small) appears on the dock with a coral 1981 tag",
      "THE SEVEN NAMES ON TAGS (name bars) · SIX NAMES AS IN THE 1999 PROSPECTUS · ASHOK ARORA AS IN LATER LISTS · 1981"),
 12: ("1F: SHE HAD ₹10,250 lands on 'two hundred'; a perforated sheet of 41 squares of card in rows of 8 (ONE SQUARE = ₹250)",
      "SHE HAD · ₹10,250 · SUDHA MURTY'S OWN ACCOUNT · BUSINESS TODAY · 15 MAR 2024 · ONE SQUARE = ₹250"),
 13: ("1F: 40 squares turn coral on 'ten' and come away as one piece on 'start' (₹10,000 lands; 97.6% OF IT, GIVEN); one "
      "square stays: ₹250 LEFT", "₹10,000 · 97.6% OF IT · GIVEN · ₹250 LEFT"),
 14: ("1F: her words are spoken, not typed: a coral quotation mark and its source", "SUDHA MURTY · INDIA TODAY CONCLAVE · "
      "15 MAR 2024 · VIA BUSINESS TODAY"),
 15: ("1F: write-off? pencilled in coral beside the torn block", "write-off? · HER WORDS · 2024"),
 16: ("1F: ≈ $1,100 lands on 'eleven'", "≈ $1,100 · AT ₹8.91 PER $ · JUL 1981 AVERAGE · FRED · COMPUTED"),
 17: ("1F: NEXT: II · THE WAIT lit on 'waiting'; the coral arrow out right along the card; the turn: the payoff printed on U1, "
      "the fold down to J2 (II · THE WAIT)", "NEXT: II · THE WAIT"),
}
PLAN = {
 18: "PLAN 2A: a paper map strip PUNE -> BENGALURU (then Bangalore), 1983, dated; the chain re-tagged 1983",
 19: "PLAN 2A: N. S. RAGHAVAN · EMPLOYEE NO. 1 (Murthy's note, AR 2000) as a paper ID tag",
 20: "PLAN 2A: a cut-paper scooter (generic, no brand drawn) with A RENTED VESPA · 1983 in plain type, Murthy's words as source",
 21: "PLAN 2B: three of the seven paper figures slide across to a US panel strip",
 22: "PLAN 2B: NILEKANI · MARKETING, US, TO 1987; DINESH · SHIBULAL · PROJECTS, ABOUT A DECADE (1999 prospectus roles)",
 23: "PLAN 2B: ADVANCES FROM CUSTOMERS (Murthy, Computerworld 2006) as a paper receipt slip",
 24: "PLAN 2C: 1C's rotary phone again; a 12-month strip pulled out: 1 YEAR",
 25: "PLAN 2C: a crate / import form, 24 months: 2 YEARS (a computer licence)",
 26: "PLAN 2C: ≈ 15 DAYS (foreign currency, PARAPHRASE)",
 27: "PLAN 2D: Murthy's 2001 sentence on a RECREATION page, highlighted on 'interminable'",
 28: "PLAN 2D: 'floundering' highlighted; a paper boat? (no: his words only)",
 29: "PLAN 2E: 1990 · AN OUTSIDE INVESTOR (a sealed offer card)",
 30: "PLAN 2E: OPEN QUESTION A answered: the flap opens: $1 MILLION (Forbes India's account, 2009)",
 31: "PLAN 2E: FORBES INDIA'S ACCOUNT · 5 JUN 2009",
 32: "PLAN 2E: the chain holds together; BUY-OUT OFFER, NO MONEY IN HAND (their account)",
 33: "PLAN 2E: NOT SOLD stamped on the offer card",
 34: "PLAN 2F: NEXT: III · THE ISSUE; the arrow out left into the turn",
 35: "PLAN 3A: 1991 · THE ECONOMIC REFORMS (no politics)",
 36: "PLAN 3A: 'lifeboat' in Murthy's 2001 words on a RECREATION page",
 37: "PLAN 3A: the 2026 20-F's sentence on liberalisation (words only, no governments credited)",
 38: "PLAN 3B: FEB 1993 · ₹95 A SHARE: a share application form (RECREATION / EXAMPLE, published words only)",
 39: "PLAN 3B: ₹95 = ₹10 FACE VALUE + ₹85 PREMIUM as stacked paper blocks (9.5x face value)",
 40: "PLAN 3B: ≈ $3.16 A SHARE · AT ₹30.04 PER $ · FEB 1993 · FRED · COMPUTED",
 41: "PLAN 3C: BUSINESS TODAY · 9 JAN 2011: 'ALMOST BOMBED' as the magazine's words on a clipping RECREATION",
 42: "PLAN 3C: the premium 'too high for an obscure company' (BT's words)",
 43: "PLAN 3C: 13% of a paper disc lifted out: MORGAN STANLEY · 13% (BUSINESS TODAY'S ACCOUNT)",
 44: "PLAN 3C: FORBES INDIA (NEMISH SHAH'S ACCOUNT) · 2 FEB 2015: UNDERSUBSCRIBED; ENAM HAD TO CONVINCE INVESTORS (separate card)",
 45: "PLAN 3D: $4.4 MILLION (INFOSYS, 1999 PROSPECTUS) ≈ ₹13.2 CRORE (COMPUTED, FRED FEB 1993)",
 46: "PLAN 3D: LISTED · JUN 1993 (20-F)",
 47: "PLAN 3D: 100 SHARES = ₹9,500 as a paper bundle (keeps OPEN QUESTION B for VI)",
 48: "PLAN 3E: ELECTRONICS CITY · ≈ 5 ACRES · 1993 (a land plot cut-out; 1999 prospectus)",
 49: "PLAN 3F: NEXT: IV · THE MODEL; the arrow out right",
 50: "PLAN 4A: GLOBAL DELIVERY MODEL (Infosys's term) in plain type",
 51: "PLAN 4A: a project card cut into pieces (illustration)",
 52: "PLAN 4A: pieces sent to a CLIENT SITE card and an INDIA card at once; Infosys's 2004 sentence on a RECREATION page",
 53: "PLAN 4B: 68% OF BILLED PERSON-MONTHS IN INDIA · FY2004 (20-F)",
 54: "PLAN 4B: 82% OF REVENUE FROM NORTH AMERICA · FY1999 (20-F 1999)",
 55: "PLAN 4C: revenue bars on one scale: FY1994 $9.5M (unaudited, restated)",
 56: "PLAN 4C: FY1998 $68M",
 57: "PLAN 4C: ABOUT 480 -> ABOUT 2,200 IT PROFESSIONALS (FY1994 -> FY1998) as dots (ONE DOT = ONE PERSON)",
 58: "PLAN 4C: FY1999 $121M",
 59: "PLAN 4D: Y2K (YEAR 2000 CONVERSION WORK)",
 60: "PLAN 4D: 23.3% OF REVENUE · FY1998",
 61: "PLAN 4D: 6.3% · FY2000: helped, then faded",
 62: "PLAN 4F: NEXT: V · THE SHARE; the arrow out left",
 63: "PLAN 5A: 1994 · ONE OF THE FIRST EMPLOYEE STOCK OPTION PLANS IN INDIA (prospectus words)",
 64: "PLAN 5A: ₹100 A SHARE · FIVE-YEAR VESTING · BELOW THE MARKET PRICE",
 65: "PLAN 5A: the seven paper figures outside the plan card: FOUNDERS NOT ELIGIBLE (1999 prospectus)",
 66: "PLAN 5B: US ACCOUNTING (US GAAP) FROM FISCAL 1995 · ONE OF THE FIRST (prospectus)",
 67: "PLAN 5B: QUARTERLY AUDITED RESULTS FROM FISCAL 1998",
 68: "PLAN 5C: 11 MAR 1999 · NASDAQ · $34 PER ADS; P02 (a later photo)",
 69: "PLAN 5C: the 20-F's words on a RECREATION page (the voice reads them)",
 70: "PLAN 5C: $70.38M RAISED · MARCH 1999 LOW $37.375 > $34",
 71: "PLAN 5D: OPEN QUESTION C answered: ≈ 270 DOLLAR-EQUIVALENT MILLIONAIRES · LETTER OF 11 APR 2000 (270 coral dots among 5,390)",
 72: "PLAN 5D: their letter's words 'a huge success' (RECREATION page, quote)",
 73: "PLAN 5D: ATTRITION 9.2% · FY2000",
 74: "PLAN 5E: 9,767 OF 9,831 EMPLOYEES OFFERED OPTIONS · MAR 2001: a 100-dot grid, 99 coral",
 75: "PLAN 5E: the six founders outside the grid: VOLUNTARILY EXCLUDED THEMSELVES (AR 2001)",
 76: "PLAN 5F: FY2004 · $1,062.6M: PAST $1 BILLION · 23 YEARS",
 77: "PLAN 5F: A ONE-TIME INCENTIVE ≈ $23 MILLION FOR EMPLOYEES (20-F 2004)",
 78: "PLAN 5F: NEXT: VI · TODAY; the arrow out right",
 79: "PLAN 6A: $100 BILLION · 24 AUG 2021 · THE 4TH INDIAN FIRM (BT)",
 80: "PLAN 6A: FY2025-26 · ₹1,78,650 CRORE · $20,158M (dated)",
 81: "PLAN 6A: PROFIT ₹29,474 CRORE · FY2025-26",
 82: "PLAN 6B: GUIDANCE 1%-2% FOR FY2026-27 · QUARTER TO SEP 2026 · 23 OCT 2026",
 83: "PLAN 6B: ≈ ₹4.43 LAKH CRORE · AS OF 28 DEC 2026 · COMPUTED FROM THE NSE CLOSE AND THE SHARE COUNT",
 84: "PLAN 6B: $100B (2021) vs ≈ $47.4B (28 DEC 2026) as two squares on one scale",
 85: "PLAN 6C: OPEN QUESTION B: the flap opens",
 86: "PLAN 6C: the share staircase 100 -> 1,02,400 (9 events, dated; FY1994 bonus SECOND-HAND)",
 87: "PLAN 6C: ≈ ₹11.2 CRORE · PRICE ONLY · COMPUTED · NOMINAL",
 88: "PLAN 6C: MOST COMPANIES THAT LISTED THAT YEAR DID NOT DO THIS",
 89: "PLAN 6C: ≈ 35% FALL · 16 JAN -> 28 DEC 2026; PAST RETURNS DO NOT PREDICT FUTURE RETURNS",
 90: "PLAN 6D: 1C's two flaps open",
 91: "PLAN 6D: lesson 1 card",
 92: "PLAN 6D: lesson 2 card (12 YEARS · 23 YEARS)",
 93: "PLAN 6D: lesson 3 card",
 94: "PLAN 6D: lesson 4 card",
 95: "PLAN 6E: the limits: timing (THE REFORMS · Y2K · THE INTERNET BOOM)",
 96: "PLAN 6E: survivorship",
 97: "PLAN 6E: PAST RETURNS... on screen; FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT AFFILIATED WITH INFOSYS; the turn onto U6",
 98: "PLAN FINALE: the lift-off to the whole fold-out; 1A's stopwatch and 1B's seven coral dots glint",
 99: "PLAN FINALE: the chain at the end of the strip; the world 6-54 % across, the right 40 % empty (end screen)",
}
doc = json.load(open(P))
fro = {l["id"]: l for t in FROZEN["takes"] for l in t["lines"]}
n = 0
for t in doc["takes"]:
    for l in t["lines"]:
        f = fro[l["id"]]
        assert (l["text"], l["spoken"], l["gap_after"]) == (f["text"], f["spoken"], f["gap_after"]), l["id"]
        if l["id"] in H:
            l["hero"], l["typed"] = H[l["id"]]
        else:
            l["hero"], l["typed"] = PLAN[l["id"]], ""
        n += 1
assert n == 99
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed set for", n, "lines")
