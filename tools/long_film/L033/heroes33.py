"""Writes hero / typed of every line of films/L033_nokia/script.json (lines 1-21 = what chapter 1 builds; 22-100 = stage
1's PLAN, marked PLAN: later stages refine them). Asserts id / text / spoken / gap_after unchanged (the voice is frozen)."""
import hashlib, json, pathlib
P = pathlib.Path("/home/user/money-channel/films/L033_nokia/script.json")
d = json.loads(P.read_text())
before = hashlib.md5(json.dumps([(l["id"], l["text"], l["spoken"], l["gap_after"]) for t in d["takes"] for l in t["lines"]]).encode()).hexdigest()
H = {
 1: ("FRAME 0 (1A raft, true scale): 2007 · ONE YEAR · THE PHONE UNIT · OPERATING PROFIT, a boom of 75.84 logs (ONE LOG = €100 MILLION) and €7.58 BILLION in violet, all on screen at t = 0",
     "2007 · ONE YEAR · THE PHONE UNIT · OPERATING PROFIT · €7.58 · BILLION · DEVICES & SERVICES · NOKIA ANNUAL REPORT (20-F) 2008 · ONE LOG = €100 MILLION · EUROS OF EACH YEAR · NOT ADJUSTED FOR INFLATION"),
 2: ("1A: ten generic candybar phones between the rows, four lit violet on 'four'; 4 IN 10 PHONES SOLD lights", "4 IN 10 PHONES SOLD · Q4 2007 · NOKIA'S OWN ESTIMATE"),
 3: ("1A: 2013 · THE SALE PRICE, the same logs: 37.9 (€3.79B · BUSINESS) + 16.5 (€1.65B · LICENCE), €5.44 BILLION", "2013 · THE SALE PRICE · MICROSOFT · PHONE BUSINESS + PATENT LICENCE · €3.79B · BUSINESS · €1.65B · LICENCE · €5.44 · BILLION · MICROSOFT RELEASE · 3 SEP 2013"),
 4: ("1A: the profit logs beyond the price's length painted violet, a bracket, ≈ 1.4× lands", "≈ 1.4×"),
 5: ("1B raft: THE QUESTION; P01 old Nokia phones (credited photo) pinned", "THE QUESTION · OLD NOKIA PHONES · PHOTO: ABDULLA AL MUHAIRI · CC BY 2.0"),
 6: ("1B: the study's page (RECREATION) with the anonymous manager's sentence highlighted as the voice paraphrases it", "ADMIN. SCIENCE QUARTERLY · 2016 · RECREATION · MANAGER ANONYMOUS · VUORI & HUY · 76 INTERVIEWS"),
 7: ("1B: OPEN QUESTION A lit (ring A)", "OPEN QUESTION A · IF THEY SAW IT COMING · WHY COULDN'T THEY STOP IT? · ANSWERED IN CHAPTER IV"),
 8: ("1B: OPEN QUESTION B lit (ring B)", "OPEN QUESTION B · WHY DOES APPLE · PAY NOKIA TODAY? · ANSWERED IN CHAPTER VI"),
 9: ("1C raft: IN THIS FILM, plank tags I-III lit on 'pulp mill' / 'phone giant'; the river sketch's reaches I-III lit", "IN THIS FILM · I THE MILL ON THE RAPIDS · II SELL THE PAST · III FOUR IN TEN · ONE RIVER · SIX REACHES"),
 10: ("1C: tags IV-VI lit on 'fell' / 'survived' / 'honestly'; the whole river sketch violet", "IV THE FALL · V THE SALE · VI WHAT WAS LEFT · DOWNSTREAM = FORWARD IN TIME"),
 11: ("1D raft at the foot of the rapids: 1865 lands on 'eighteen sixty-five' ('????' before); TAMMERKOSKI RAPIDS · FINLAND", "1865 · TAMMERKOSKI RAPIDS · FINLAND"),
 12: ("1D: WOOD -> PULP (a log, an arrow, pulp sheets) lights on 'pulp mill'; FREDRIK IDESTAM · MINING ENGINEER", "WOOD · PULP · FREDRIK IDESTAM · MINING ENGINEER"),
 13: ("1D: NOKIANVIRTA · MILL NO. 2 lights", "NOKIANVIRTA · MILL NO. 2"),
 14: ("1D: 1871 lands; NOKIA (violet) AB on 'Nokia', ringed", "1871 · NOKIA · AB · THE COMPANY'S NAME FROM 1871 · NOKIA ANNUAL REPORT (20-F) 2014 · '150 YEARS OF REINVENTION'"),
 15: ("1E raft: 1967 lands; planks NOKIA AB and RUBBER WORKS lit (their FINNISH · FOUNDED subs appear)", "1967 · THREE COMPANIES · NOKIA AB · FINNISH · FOUNDED 1865 · PULP, FORESTRY · RUBBER WORKS · FINNISH · FOUNDED 1898 · BOOTS, TYRES"),
 16: ("1E: CABLE WORKS plank lit", "CABLE WORKS · FINNISH · FOUNDED 1912 · CABLES"),
 17: ("1E: a violet bracket gathers the three: 1967 · ONE COMPANY · 5 BUSINESSES; five planks lit one by one on their words", "1967 · ONE COMPANY · 5 BUSINESSES · RUBBER · CABLE · FORESTRY · ELECTRONICS · POWER GENERATION · ELECTRONICS DEPT · CABLE WORKS · 1960 · NOKIA ANNUAL REPORT (20-F) 2014"),
 18: ("1F raft: 1982 lands; CAR PHONE · NMT · NORDIC ANALOG / STANDARD · A WORLD FIRST", "1982 · CAR PHONE · NMT · NORDIC ANALOG · STANDARD · A WORLD FIRST"),
 19: ("1F: 1 JUL 1991 lands; FIRST CALL ON GSM (violet); the generic network sketch's links draw on (phone, three masts, phone)", "1 JUL 1991 · FIRST CALL ON GSM"),
 20: ("1F: NOKIA PHONE · NOKIA-BUILT NETWORK lights; the violet tag REMEMBER THIS NETWORK · CHAPTER VI on 'Remember'", "NOKIA PHONE · NOKIA-BUILT NETWORK · OPERATOR: RADIOLINJA, FINLAND · NOKIA ANNUAL REPORT (20-F) 2014 · REMEMBER THIS NETWORK · CHAPTER VI"),
 21: ("1F: the tag NEXT: THE GREAT SELL-OFF on 'boldest'; the violet arrow out right over the water; the raft sinks back; then scene.py's turn: U1 stencilled, the bend down to J2", "NEXT: THE GREAT SELL-OFF · (U1) I · THE MILL ON THE RAPIDS · PULP · RUBBER · CABLE · ELECTRONICS · POWER · 1991: THE FIRST GSM CALL, ON NOKIA KIT"),
}
PLAN = {
 22: "2A: EARLY 1990s · TELECOMS: THE CORE BUSINESS", 23: "2A: JORMA OLLILA · CEO FROM 1992 (a name plank; role and date only)",
 24: "2B: nine planks PAPER · PERSONAL COMPUTERS · RUBBER · FOOTWEAR ... sprayed SOLD on their words", 25: "2B: CHEMICALS · POWER PLANT · CABLE · ALUMINIUM · TELEVISION sprayed SOLD",
 26: "2B: the planks pushed off into the water, drifting away; DIVESTED 1989-1996; the RUBBER / FOOTWEAR plank last", 27: "2C: 19% (1997) · NOKIA'S OWN ESTIMATE (ten phones, about two lit)",
 28: "2C: 1998 · WORLD LEADER IN MOBILE PHONES", 29: "2C/2D: ≈ 32% (2000); NET SALES €8.8B (1997) vs €30.4B (2000) in logs (ONE LOG = €1 BILLION)",
 30: "2E: FINLAND · NOKIA'S SHARE OF GDP 1% (1995) TO ≈ 4% (2000) · ETLA", 31: "2F: PAST -> FUTURE; the violet arrow out left",
 32: "3A: NOKIA 1100 · LAUNCHED 2003 (screen only); a generic candybar with a torch beam", 33: "3A: Knowledge@Wharton's page (RECREATION, 23 AUG 2007), the phrase highlighted",
 34: "3A: GUINNESS WORLD RECORDS · BIGGEST-SELLING MOBILE PHONE · MORE THAN 250 MILLION UNITS", 35: "3A: 'THE PENNY' stencilled violet",
 36: "3B: SRIPERUMBUDUR, NEAR CHENNAI · PRODUCTION FROM 2 JAN 2006 · NOKIA'S 10TH FACTORY · PTI", 37: "3B: BUILT IN 23 WEEKS (23 week-blocks fill)",
 38: "3C: INDIA · 58% · KNOWLEDGE@WHARTON, AUG 2007 (ten phones, 5.8 lit)", 39: "3C: CHENNAI · 25 MILLION+ HANDSETS (BY AUG 2007)",
 40: "3D: 2007 · 437 MILLION · ≈ 1.2 MILLION A DAY", 41: "3D: ≈ 50% OF SMARTPHONES · NOKIA'S OWN ESTIMATE; the share line to 40% in Q4 2007",
 42: "3E: €7.58B FROM €37.7B · ABOUT 1 IN 5 (the 1A profit boom returns small)", 43: "3E: MARKET VALUE ≈ €102 BILLION · END 2007 · CALCULATED FROM NOKIA'S ANNUAL REPORTS",
 44: "3F: 9 JAN 2007 · SAN FRANCISCO · APPLE ANNOUNCES THE IPHONE; P02 (Tom Coates, CC BY 2.0); a generic touchscreen slab; the arrow out right",
 45: "4A: 2008 · 468 MILLION · ≈ 15 EVERY SECOND", 46: "4A: 22 OCT 2008 · FIRST ANDROID PHONE ON SALE IN THE US",
 47: "4B: the myth struck through: TOO SIMPLE", 48: "4B: NOKIA 7710 · ANNOUNCED 2 NOV 2004 · TOUCH SCREEN + PEN",
 49: "4B: NOKIA 5800 · OCT 2008 · 'ONE AND A HALF YEARS LATE' · INSEAD", 50: "4C: SYMBIAN 52% (2008) TO 38% (2010) · GARTNER",
 51: "4D: the memo page (RECREATION, MEMO TEXT AS PUBLISHED BY ENGADGET · 8 FEB 2011); P03 STEPHEN ELOP · 2015, AS A MICROSOFT EXECUTIVE",
 52: "4D: the memo's 'war of ecosystems' sentence highlighted", 53: "4D: 'We fell behind ...' highlighted",
 54: "4E: the study (RECREATION, VUORI & HUY · ASQ 2016 · 76 INTERVIEWS): SHARED FEAR", 55: "4E: the INSEAD sentence on its page (quarterly targets)",
 56: "4E: SHORT-TERM TARGETS · BAD NEWS STAYED DOWN", 57: "4E: the keyboard-phones quote on the study page (with '...')",
 58: "4E: OPEN QUESTION A ANSWERED (ring A returns): THE RESEARCHERS' ARGUMENT", 59: "4F: 11 FEB 2011 · WINDOWS PHONE",
 60: "4F: JOBS ≈ 4,000 (APR 2011) · UP TO 10,000 (JUN 2012)", 61: "4F: ALL PHONES 39% TO 21% (STRATEGY ANALYTICS, IN NOKIA'S 20-F)",
 62: "4F: SMARTPHONES 103.6M TO 35.1M", 63: "4F: PHONE BUSINESS 2012: −€1.1 BILLION", 64: "4F: SHARE PRICE −95% (€28.60 Q4 2007 HIGH TO €1.33 Q3 2012 LOW)",
 65: "4F: the arrow out left", 66: "5A: AUG 2013 · €1.7B · SIEMENS' HALF OF NOKIA SIEMENS NETWORKS · KEPT",
 67: "5B: 3 SEP 2013 · MICROSOFT; P04 (a Lumia on a Microsoft desk)", 68: "5B: 1A's price booms return: €3.79B + €1.65B = €5.44B",
 69: "5B: ≈ 32,000 PEOPLE", 70: "5B: SOLD: THE PHONES · KEPT: NETWORKS, PATENTS", 71: "5C: CLOSED 25 APR 2014 · CHENNAI NOT IN THE DEAL",
 72: "5C: PHONE PRODUCTION SUSPENDED FROM 1 NOV 2014", 73: "5C: TAX DISPUTE · THOUSANDS OF JOBS (plain, no amounts)",
 74: "5D: MICROSOFT 8-K · ≈ 12,500 JOBS · JUL 2014", 75: "5D: $7.6 BILLION IMPAIRMENT · UP TO 7,800 JOBS · JUL 2015 (Microsoft's figures)",
 76: "5F: what was left: NETWORKS · HERE · TECHNOLOGIES; the arrow out right", 77: "6A: 1F's network sketch returns: KEPT",
 78: "6B: ALCATEL-LUCENT · €15.6B · ALL SHARES", 79: "6B: BELL LABS · THE TRANSISTOR · 1947 · 10 NOBEL PRIZES, NOKIA SAYS",
 80: "6B: HMD · NOKIA-BRANDED PHONES UNDER LICENCE FROM 2016", 81: "6C: 26,000+ PATENT FAMILIES · 20-F 2025",
 82: "6C: 250+ LICENSEES · INCLUDING APPLE", 83: "6C: OPEN QUESTION B ANSWERED (ring B returns); SETTLEMENT 14 JUN 2011 · AMOUNTS NOT PUBLIC",
 84: "6D: FY2025 €19.9 BILLION · 4.4 BILLION+ SUBSCRIPTIONS (NOKIA SAYS)", 85: "6D: ≈ 78,000 PEOPLE · 18,300 IN INDIA (78 figures, 18 lit)",
 86: "6D: CHENNAI · BASE STATIONS · LARGEST SITE NOKIA OWNS (never the phone plant)", 87: "6E: PAST -> FUTURE, twice (2B and 5B echoed)",
 88: "6E: WHAT TO TAKE FROM IT", 89: "6E: lesson plank 1", 90: "6E: lesson plank 2", 91: "6E: lesson plank 3", 92: "6E: lesson plank 4",
 93: "6E: lesson plank 5", 94: "6E: the share price picture: Q4 2007 high vs Q3 2012 low", 95: "6F: the memo page returns: the hindsight sentence highlighted",
 96: "6F: (continued)", 97: "6F: SURVIVORSHIP BIAS (one lit raft among many dark: an illustration)",
 98: "6F: PAST RESULTS / NOT A RECOMMENDATION re-worded on screen; DISCLAIMER; the arrow out left, then the turn onto U6 and the lift-off",
 99: "FINALE: the whole river; 1A's booms glow again", 100: "FINALE: a violet glint runs down the whole river; 'THE PENNY' small; the end screen",
}
for t in d["takes"]:
    for l in t["lines"]:
        i = l["id"]
        if i in H:
            l["hero"], l["typed"] = H[i]
        else:
            l["hero"], l["typed"] = "PLAN: " + PLAN[i], "PLAN (stage 1): see hero"
after = hashlib.md5(json.dumps([(l["id"], l["text"], l["spoken"], l["gap_after"]) for t in d["takes"] for l in t["lines"]]).encode()).hexdigest()
assert before == after
P.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print("hero / typed written for", sum(len(t["lines"]) for t in d["takes"]), "lines")
