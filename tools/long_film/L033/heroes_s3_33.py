"""Stage 3 (L033): writes hero / typed of lines 45-76 of films/L033_nokia/script.json to what chapters 4-5 build.
Asserts that every line's id / text / spoken / gap_after is unchanged against the frozen copy (scratchpad/L033/
script_frozen.json) and that only lines 45-76's hero / typed change. Then run make_beats.py. Document words (the memo,
the study page) are not listed as typed: they are the documents (RECREATION pages)."""
import json, pathlib
P = pathlib.Path("/home/user/money-channel/films/L033_nokia/script.json")
FROZEN = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L033/script_frozen.json")
H = {
 45: ("4A: 2008 lands; 468 (violet) on 'four hundred' · MILLION PHONES SHIPPED · THE MOST IN ANY YEAR; ≈ 15 EVERY SECOND on "
      "'fifteen'; a conveyor belt carries generic phones into a crate at the true 2008 rate (14.8 a second)",
      "2008 · 468 · MILLION PHONES SHIPPED · THE MOST IN ANY YEAR · ≈ 15 EVERY SECOND · COMPUTED · ÷ 366 DAYS ÷ 86,400 SECONDS "
      "· NOKIA ANNUAL REPORT (20-F) 2008 · THE BELT RUNS AT THE 2008 RATE · GENERIC DRAWING"),
 46: ("4A: 22 OCT 2008 lands on 'October'; T-Mobile's headline lit; the month strip 2007-2008: JAN 2007 (iPhone, grey), "
      "OCT 2008 lit violet",
      "22 OCT 2008 · 'THE FIRST PHONE POWERED BY ANDROID' · T-MOBILE G1 · IN US STORES · T-MOBILE NEWSROOM · SEP 2008 · "
      "JAN 2007 · IPHONE ANNOUNCED · OCT 2008 · ANDROID ARRIVES"),
 47: ("4B: THE MYTH: the plank 'NOKIA IGNORED / TOUCH SCREENS' (the claim, on two lines) struck through in violet on 'too', "
      "TOO SIMPLE sprayed on 'simple'",
      "THE MYTH · TOO SIMPLE"),
 48: ("4B: a generic wide-screen device with a pen lit; NOKIA 7710 · ANNOUNCED 2 NOV 2004 (on 'two years') · TOUCH SCREEN + PEN; "
      "the timeline's 7710 dot and the bracket 26 MONTHS EARLIER (to the iPhone, 9 Jan 2007)",
      "NOKIA 7710 · ANNOUNCED 2 NOV 2004 · TOUCH SCREEN + PEN · RCR WIRELESS · 2 NOV 2004 · 7710 · IPHONE · 26 MONTHS EARLIER · "
      "GENERIC DRAWINGS, NOT THE REAL PHONES"),
 49: ("4B: a generic touch slab ringed violet; NOKIA 5800 · OCT 2008 on 'October' · 'FIRST TOUCH-PHONE' (the study); "
      "≈ 1½ YEARS LATE on 'year and a half' · THE RESEARCHERS (INSEAD 2015)",
      "NOKIA 5800 · OCT 2008 · 'FIRST TOUCH-PHONE' · THE STUDY · ≈ 1½ YEARS LATE · THE RESEARCHERS · INSEAD 2015 · 5800"),
 50: ("4C: SYMBIAN; three river gauge staffs filled violet: 52% (2008) on 'fifty-two', 47% (2009), 38% (2010) on "
      "'thirty-eight'; a dashed level; ≈ 15 POINTS LOWER · COMPUTED",
      "SYMBIAN · SOFTWARE ON NOKIA'S SMARTPHONES · SHARE OF ALL SMARTPHONES SOLD · 52% · 47% · 38% · ≈ 15 POINTS LOWER · "
      "COMPUTED · EACH POST: 0 TO 100% OF SMARTPHONES SOLD · GARTNER, VIA TECHCRUNCH (23 FEB 2010) · AND COMPUTERWORLD "
      "(9 FEB 2011)"),
 51: ("4D: P03 (Stephen Elop, credited; 2015, as a Microsoft executive; no mark near the face) beside the memo page "
      "(RECREATION · MEMO TEXT AS PUBLISHED BY ENGADGET · 8 FEB 2011); FEB 2011 lands on 'February'; STEPHEN ELOP · NOKIA CEO "
      "FROM 21 SEP 2010 lit",
      "FEB 2011 · STEPHEN ELOP · NOKIA CEO FROM 21 SEP 2010 · PHOTO: 2015, AS A MICROSOFT EXECUTIVE · PESTOVERDE (MAURIZIO "
      "PESCE) · CC BY 2.0 · NOKIA · CEO'S MEMO TO STAFF · RECREATION · ONLY THE MEMO'S OWN WORDS · MEMO TEXT AS PUBLISHED BY "
      "ENGADGET · 8 FEB 2011"),
 52: ("4D: on the memo page the sentence (shown with '...': it goes on) highlighted on its words; 'war of ecosystems' looped "
      "violet", "(the memo page)"),
 53: ("4D: on the memo page 'We fell behind, we missed big trends, and we lost time.' highlighted on its words",
      "(the memo page)"),
 54: ("4E: the study page (RECREATION · VUORI & HUY · 2016 · ADMINISTRATIVE SCIENCE QUARTERLY · 76 INTERVIEWS · ANONYMOUS); "
      "THE RESEARCHERS' FINDINGS: SHARED FEAR lit on 'fear'",
      "VUORI & HUY · 2016 · ADMINISTRATIVE SCIENCE QUARTERLY · RECREATION · 76 INTERVIEWS · ANONYMOUS · THE RESEARCHERS' "
      "FINDINGS · SHARED FEAR · THE STUDY'S WORDS"),
 55: ("4E: QUARTERLY TARGETS lit on 'quarterly' (FEAR OF MISSING THEM)", "QUARTERLY TARGETS · FEAR OF MISSING THEM"),
 56: ("4E: SHORT-TERM FOCUS ('temporal myopia', the study's term) on 'short-term'; BAD NEWS STAYED DOWN on 'bad news'",
      "SHORT-TERM FOCUS · 'TEMPORAL MYOPIA' · THE STUDY · BAD NEWS STAYED DOWN"),
 57: ("4E: the camera eases toward the page; the anonymous manager's sentence ('goddamn' cut with '...') highlighted on the "
      "page; ONE MANAGER · ANONYMOUS lit", "ONE MANAGER · ANONYMOUS"),
 58: ("4E: 1B's ring A returns: OPEN QUESTION A · ANSWERED · THE RESEARCHERS' ARGUMENT: NOT BLINDNESS · NOT COMPLACENCY · "
      "NOT INFERIOR TECHNOLOGY, each lit on its word",
      "A · OPEN QUESTION A · ANSWERED · THE RESEARCHERS' ARGUMENT: · NOT BLINDNESS · NOT COMPLACENCY · NOT INFERIOR "
      "TECHNOLOGY · VUORI & HUY, ASQ 2016 · HUY & VUORI, INSEAD 2015"),
 59: ("4F: six panels laid out; 11 FEB 2011 lands on 'February'; WINDOWS PHONE lit; 'its principal smartphone strategy'",
      "11 FEB 2011 · WINDOWS PHONE · 'ITS PRINCIPAL · SMARTPHONE STRATEGY' · NOKIA RELEASE · 11 FEB 2011 · NOKIA 20-F 2008, "
      "2011, 2012 · 2012 SHARE: STRATEGY ANALYTICS (IN THE 20-F 2012) · EUROS OF EACH YEAR · NOT ADJUSTED FOR INFLATION · "
      "PHONE UNIT = DEVICES & SERVICES"),
 60: ("4F: JOB CUTS ANNOUNCED as figures (ONE FIGURE = 1,000 JOBS): 4 lit and ≈ 4,000 (APR 2011) on 'four thousand', 10 lit "
      "and UP TO 10,000 (JUN 2012) on 'ten thousand'",
      "JOB CUTS ANNOUNCED · ≈ 4,000 · APR 2011 · UP TO + 10,000 · JUN 2012 · ONE FIGURE = 1,000 JOBS"),
 61: ("4F: the ten-phone row lit 3.9 (2008: 39%) falls to 2.1 on 'twenty-one': 21% (violet)",
      "PHONES SOLD · NOKIA'S PART · 2008: 39% · 21% · 2012 · 2008: NOKIA'S ESTIMATE · 2012: STRATEGY ANALYTICS"),
 62: ("4F: SMARTPHONES SHIPPED as two planks on one scale (103.6M in 2010, 35.1M in 2012); the missing two-thirds dashed and "
      "−66% (violet, COMPUTED) on 'two-thirds'",
      "SMARTPHONES SHIPPED · 2010 · 103.6 MILLION · 2012 · 35.1 MILLION · −66% · COMPUTED · 2010 TO 2012"),
 63: ("4F: PHONE UNIT · OPERATING PROFIT in 1A's logs (ONE LOG = €100 MILLION): 2007 +75.84 logs, 2012 −11 logs left of the "
      "zero line painted violet; −€1.1B on 'one point one'",
      "PHONE UNIT · OPERATING PROFIT · ONE LOG = €100 MILLION · 2007 · €7.58B · 2012 · −€1.1B"),
 64: ("4F: SHARE PRICE · HELSINKI: two bars on one scale; −95% (violet) on 'ninety-five'; PAST PRICES · NOT A FORECAST",
      "SHARE PRICE · HELSINKI · −95% · Q4 2007 HIGH · Q3 2012 LOW · €28.60 · €1.33 · PAST PRICES · NOT A FORECAST"),
 65: ("4F: the camera eases back over all six panels; the violet arrow out left; then scene.py's turn: U4 stencilled, the bend "
      "down to J5",
      "(U4) IV · THE FALL · SYMBIAN 52% TO 38% · ALL PHONES 39% TO 21% · 2012: THE PHONE BUSINESS LOST €1.1 BILLION"),
 66: ("5A: AUG 2013 lands on 'August'; NOKIA · 50% | SIEMENS · 50% half planks, the Siemens half lit and BOUGHT sprayed; "
      "€1.7 BILLION (violet) on 'one point seven'; a generic mast and phone, NETWORKS · 100% NOKIA, KEPT sprayed (see VI)",
      "AUG 2013 · NOKIA SIEMENS NETWORKS · NOKIA · 50% · SIEMENS · 50% · BOUGHT · €1.7 BILLION · FOR SIEMENS' 50% · CLOSED 7 "
      "AUG 2013 · NOKIA 20-F 2014 · ANNOUNCED 1 JUL 2013 · NETWORKS · 100% NOKIA · KEPT · SEE CHAPTER VI"),
 67: ("5B: 3 SEP 2013 lands on 'September'; MICROSOFT AGREES TO BUY lit; 1A's price logs laid out faint",
      "3 SEP 2013 · MICROSOFT AGREES TO BUY · THE PHONE BUSINESS + A PATENT LICENCE · MICROSOFT RELEASE · 3 SEP 2013 · ONE LOG "
      "= €100 MILLION · THE SAME LOGS AS CHAPTER I · ONE FIGURE = 1,000 PEOPLE"),
 68: ("5B: 37.9 logs fill on 'three point seven nine' (€3.79B · BUSINESS), 16.5 more on 'one point six five' (€1.65B · PATENT "
      "LICENCE · 10 YEARS); = €5.44 BILLION (violet)",
      "€3.79B · BUSINESS · €1.65B · PATENT LICENCE · 10 YEARS · = €5.44 BILLION"),
 69: ("5B: 32 generic figures light on 'thirty-two' and walk a step on 'move'; ≈ 32,000 (violet) PEOPLE · EXPECTED TO TRANSFER",
      "≈ 32,000 · PEOPLE · EXPECTED TO TRANSFER"),
 70: ("5C: P04 (a Lumia on a Microsoft desk, Matty Ring, CC BY 2.0); KEPT: NETWORKS, PATENTS planks lit on their words; SOLD: "
      "THE PHONES lit, SOLD sprayed, pushed off the raft's downstream end and drifting away; TO MICROSOFT · NOT THE COMPANY",
      "A NOKIA LUMIA ON A MICROSOFT DESK · PHOTO: MATTY RING · CC BY 2.0 · KEPT · NETWORKS · PATENTS · SOLD · THE PHONES · "
      "TO MICROSOFT · NOT THE COMPANY · NOKIA 20-F 2014 · MICROSOFT RELEASE · 3 SEP 2013"),
 71: ("5C/5D: CHENNAI PLANT: 25 APR 2014 lands on 'April' · MICROSOFT DEAL · CLOSED; CHENNAI · NOT IN THE DEAL lit on 'Chennai'; "
      "a timeline from 2 JAN 2006 (production starts)",
      "CHENNAI PLANT · SRIPERUMBUDUR · 25 APR 2014 · MICROSOFT DEAL · CLOSED · CHENNAI · NOT IN THE DEAL · NOKIA RELEASE · 25 APR "
      "2014 · 2 JAN 2006 · PRODUCTION STARTS · APR"),
 72: ("5D: FROM 1 NOV 2014 (violet) lands on 'first of November'; PHONE PRODUCTION SUSPENDED · MICROSOFT'S ORDERS HAD ENDED lit "
      "on their words; the timeline's NOV 2014 dot",
      "FROM 1 NOV 2014 · PHONE PRODUCTION SUSPENDED · MICROSOFT'S ORDERS HAD ENDED · AFP · THE REGISTER · PCWORLD · 7 OCT 2014 · "
      "NOV"),
 73: ("5D: TAX DISPUTE · ASSETS FROZEN and THOUSANDS OF JOBS lit on their words (no amounts, no headcount, no blame)",
      "TAX DISPUTE · ASSETS FROZEN · THOUSANDS OF JOBS"),
 74: ("5E: MICROSOFT'S FIGURES (US$): 17 JUL 2014 lands; ≈ 12,500 JOBS (violet) and 12.5 figures on 'twelve thousand'",
      "MICROSOFT'S FIGURES · US$, AS IT REPORTED THEM · 17 JUL 2014 · ≈ 12,500 JOBS · TIED TO NOKIA DEVICES & SERVICES · OF UP "
      "TO 18,000 CUTS · MICROSOFT RELEASE (8-K) · 17 JUL 2014"),
 75: ("5E: 8 JUL 2015 lands; $7.6 BILLION (violet) on 'seven point six' · IMPAIRMENT ('WRITE-DOWN'); UP TO + 7,800 MORE JOBS and "
      "7.8 figures on 'seven thousand'",
      "8 JUL 2015 · $7.6 BILLION · IMPAIRMENT ('WRITE-DOWN') · UP TO + 7,800 MORE JOBS · 'PRIMARILY' PHONES · NOT CONVERTED TO € · "
      "ONE FIGURE = 1,000 JOBS · MICROSOFT RELEASE (8-K) · 8 JUL 2015"),
 76: ("5F: LEFT AFTER THE SALE: the dashed empty place THE PHONES · SOLD lit on 'sold'; three pale planks NOKIA NETWORKS · HERE · "
      "NOKIA TECHNOLOGIES waiting for VI; a violet '?' on 'left'; the arrow out right; then scene.py's turn: U5, the bend down "
      "to J6",
      "LEFT AFTER THE SALE · 2014 · THE PHONES · SOLD · NOKIA NETWORKS · HERE · NOKIA TECHNOLOGIES · ? · NOKIA 20-F 2014 · "
      "'THREE BUSINESSES' · (U5) V · THE SALE · €3.79B BUSINESS + €1.65B LICENCE = €5.44B · KEPT: NETWORKS AND PATENTS"),
}
d = json.loads(P.read_text())
fz = json.loads(FROZEN.read_text())
fl = {l["id"]: l for tk in fz["takes"] for l in tk["lines"]}
n = 0
for tk in d["takes"]:
    for l in tk["lines"]:
        f = fl[l["id"]]
        for k in ("id", "text", "spoken", "gap_after"):
            assert l[k] == f[k], (l["id"], k)
        if l["id"] in H:
            l["hero"], l["typed"] = H[l["id"]]
            n += 1
assert n == len(H) == 32
P.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print("hero / typed written for lines", min(H), "-", max(H))
