"""(stage 4) hero / typed of lines 88-109 of films/L036_scam_1992/script.json = what chapter VI and the finale build.
Asserts id / text / spoken / gap_after of ALL lines unchanged against the voiced copy (scratchpad/L036/script_voiced.json),
touches only hero / typed of lines 88-109, then run make_beats.py."""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L036_scam_1992") / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L036/script_voiced.json")
H = {
 88: ("6A: OPEN QUESTION C: a new stub C unscrews on 'legal' (ringed; C · ANSWERED); the Act's dates on 'legal powers'",
      "OPEN QUESTION C · SEBI'S POWERS · SEBI ACT, 1992 (NO. 15) · SEBI.GOV.IN · C · ANSWERED · IN FORCE BEFORE THE NEWS · DATED 4 APR 1992 · IN FORCE FROM 30 JAN 1992 · JAN – APR 1992 · 4 APR · 23 APR"),
 89: ("6A: the 19 days from the Act to the report, enlarged under a painted strip, fill on 'nineteen'; 30 JAN lights on 'thirtieth'",
      "19 DAYS BEFORE THE 23 APR REPORT · 4 APR TO 23 APR 1992 · COMPUTED · 23 APR · THE REPORT · 30 JAN · IN FORCE"),
 90: ("6B: 1E's bays BANK A / BANK B, two pipes between them; a valve is fitted on each on 'banking'", "NEW VALVES · FROM JUN 1992 · BANK A · BANK B · RBI SUMMARY OF REPO INSTRUCTIONS · 6 AUG 1999"),
 91: ("6B: the upper valve turns shut on 'barred' and the bank-to-bank ready-forward route sinks to a ghost; the dated tag lands",
      "NO BANK-TO-BANK READY FORWARDS · IN DATED GOVT SECURITIES · FROM 22 JUN 1992 · RBI · PER THE COMMITTEE'S ADVICE"),
 92: ("6B: the RBI's ledger (5D's hand-kept book) lands on the lower pipe and the money runs into it on 'ledger'", "EVERY G-SEC DEAL VIA SGL · SUBSIDIARY GENERAL LEDGER · RBI"),
 93: ("6B: a generic SGL FORM slides from A to B on 'transfer'; only on 'arrived' does the lower valve open; a BROKER box tied to both banks by dashed lines only on 'broker'",
      "SGL FORM · PAYMENT ONLY ON RECEIPT OF THE SGL FORM · BROKER · BROKER'S ROLE: BRINGING THE PARTIES TOGETHER"),
 94: ("6B: the book turns into a small terminal on 'computerising'", "SGL PROCESSING COMPUTERISED · RBI COMMITTEE · THIRD REPORT · AUG 1992"),
 95: ("6B: a dashed tank drawn on the roof with a dashed pipe from the banks on 'central' (a recommendation)",
      "CENTRAL · DEPOSITORY · RECOMMENDED · RBI COMMITTEE · 29 APR 1993"),
 96: ("6C: a terminal's screen lights on 'screen'; the station's label is painted once the line has said it",
      "THE SOURCES DO NOT TIE THESE TO THE SCAM · NOV 1994 · NSE · SCREEN TRADING"),
 97: ("6C: DvP as a coupled valve: one wheel lifts both gates and a box of securities and the water pass together on 'payment'",
      "IN THE YEARS AFTER · DvP · RBI, MUMBAI · JUL 1995 · SECURITIES FOR MONEY, AT ONCE"),
 98: ("6C: a clearing hub fills on 'clearing', paper certificates dissolve into a depository tank on 'demat', a cap is screwed onto the carry-forward branch on 'end'",
      "APR 1996 · CLEARING CORPORATION (NSCCL) · NOV 1996 · DEPOSITORY: NSDL · DEC 1996 · DEMAT TRADING BEGINS · 2 JUL 2001 · NO NEW CARRY-FORWARD POSITIONS"),
 99: ("6C: a tag points to the channel's share-buying film on 'another'", "SEE ALSO · WHAT HAPPENS WHEN YOU BUY A SHARE IN INDIA?"),
 100: ("6D: three lessons laid out: 2A's numbered discs 1 2 3 pale, a bucket fed from two tanks, two receipts, a statement's place",
       "THREE LESSONS · FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · 1 · 2 · 3 · RECEIPT · CAS"),
 101: ("6D: 1 lit on 'One'; the bucket fills on 'rising'; a blue trace runs back up the pipe to its two tanks on 'Ask'",
       "TRACE THE MONEY · A BORROWED BOOM CAN REVERSE · BORROWED? · DIVERTED?"),
 102: ("6D: 2 lit on 'Two'; the receipts slide aside on 'behind': a steel box under one, nothing under the other", "CHECK THE BACKING · BACKED · NOTHING BEHIND"),
 103: ("6D: lesson 2's second line on 'records'", "RECORDS > TIPS"),
 104: ("6D: 3 lit on 'Three'; a generic depository statement lands, its NAME row ringed on 'name'",
       "CHECK YOUR CAS · STATEMENT (CAS) · NAME: · HOLDINGS: · AS OF: · ILLUSTRATION · IT LISTS WHAT YOU HOLD"),
 105: ("6E: 1A's tube again with its line after Apr 1992 hidden; the rest shows on 'hindsight'",
       "THE LIMITS · SEEN IN APR 1992: TO HERE · JAN 1991 · APR 1992 · JUL 1993 · MONTHLY AVERAGES · RBI HANDBOOK OF STATISTICS 2005 · HINDSIGHT · THE REST: KNOWN ONLY LATER"),
 106: ("6E: a valve narrows a flow on 'reduced' but the water keeps running, ringed on 'remove'", "RISK REDUCED, · NOT REMOVED"),
 107: ("6F: a channel with water to its middle and dry ahead with a '?'; the no-advice rows; the arrow out LEFT",
       "PAST RESULTS ≠ FUTURE RETURNS · SO FAR · AHEAD: NOT KNOWN · ? · FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · ALL ₹ FIGURES NOMINAL"),
 108: ("finale: after the turn onto U6 and the lift-off to the whole roofscape (I-VI beside the roofs), 1A's tube lights water-blue again: up on 'sixty-seven', down on 'down'",
       "956 · 4,467 · SENSEX CLOSES · 25 JAN 1991 · 22 APR 1992 · FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · ALL ₹ FIGURES NOMINAL"),
 109: ("finale: a bright pulse runs along the stream in every gutter; 2B's receipts glint once on 'nobody'; the right 40 % stays dark (end screen)",
       "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · ALL ₹ FIGURES NOMINAL"),
}
doc = json.load(open(P))
ref = json.load(open(V))
rl = {l["id"]: l for t in ref["takes"] for l in t["lines"]}
n = 0
for t in doc["takes"]:
    for l in t["lines"]:
        r = rl[l["id"]]
        assert (l["id"], l["text"], l["spoken"], l["gap_after"]) == (r["id"], r["text"], r["spoken"], r["gap_after"]), l["id"]
        if l["id"] in H:
            l["hero"], l["typed"] = H[l["id"]]
            n += 1
assert n == 22
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed written for lines 88-109:", n)
