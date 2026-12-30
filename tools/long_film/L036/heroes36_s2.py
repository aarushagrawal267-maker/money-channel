"""(stage 2) hero / typed of lines 28-55 of films/L036_scam_1992/script.json = what chapters II-III build. Asserts id / text /
spoken / gap_after of ALL lines unchanged against the voiced copy (scratchpad/L036/script_voiced.json), touches only hero /
typed of lines 28-55, then run make_beats.py."""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L036_scam_1992") / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L036/script_voiced.json")
H = {
 28: ("2A: 1E's bays again (BANK A with the strongbox, BANK B with the cash) and the DIRECT pipe; on 'change' it sinks to a ghost and a new route draws on down through a BROKER box",
      "A READY FORWARD, RE-ROUTED · ILLUSTRATION · NO REAL BANK · BANK A · BANK B · GOVT SECURITIES · DIRECT · BROKER"),
 29: ("2A: three numbered joints appear pale on 'three'; the IIMA tag lit on 'Ahmedabad'", "THREE STEPS · IIM AHMEDABAD WORKING PAPER · 1 SEP 1992 · 1 · 2 · 3"),
 30: ("2A: joint 1 lit on 'through': water runs from bank B down the new route to the broker", "VIA A BROKER"),
 31: ("2A: a generic cheque PAY: BANK A slides in on 'cheque' and drops into the broker's own bucket on 'broker's' (joint 2 lit; the bucket fills; the pipe on to bank A stays dry)",
      "CHEQUE · PAY: BANK A · CHEQUE TO THE BROKER"),
 32: ("2A: joint 3 lit on 'dropped': the strongbox lifts away, bank A's bay left empty", "NO SECURITY DELIVERED"),
 33: ("2B: the lender's bay (BANK B) with a dashed outline where the securities were due; a GENERIC receipt form laid in on 'bank' (ILLUSTRATION)",
      "THE BANK RECEIPT (BR) · BANK B · THE LENDER · SECURITIES DUE · BANK RECEIPT (BR) · RECEIVED: RS. · SECURITIES: · HELD FOR THE BUYER · ILLUSTRATION · NO REAL BANK"),
 34: ("2B: IIM Ahmedabad's own words on a manila tag, lit on 'I O U' (an attributed quote)", "(IIMA's quote on the tag) · THE BR, IN THEIR WORDS · IIM AHMEDABAD · 1 SEP 1992"),
 35: ("2B: 16 receipt slips, 9 go hollow on 'more'; > ½ and the bracket on 'half' (no number)", "THE TOTAL AMOUNT · HALF · > ½ · FAKE RECEIPTS: NOTHING BEHIND THEM · IIM AHMEDABAD'S ESTIMATE · 1 SEP 1992"),
 36: ("2C: the committee's sentence on a RECREATION page; a new stub B unscrews on 'became', ringed (open question B answered)",
      "JANAKIRAMAN COMMITTEE REPORT · RECREATION · FINAL REPORT · 29 APR 1993 · B · ANSWERED · THE BANK RECEIPT · EACH TANK = A BANK"),
 37: ("2C: 'a kind of paper money' highlighted on the page on 'kind'", "(the committee's words on the RECREATION page)"),
 38: ("2C: the stage army: numbered receipt slips go round an oval pipe through four bank tanks from 'circulated'; 'stage army of soldiers' highlighted on 'stage'",
      "STAGE ARMY: THE COMMITTEE'S IMAGE · TIMES COUNTED"),
 39: ("2C: the same five slips pass the gate again and again; a tally adds a mark at every pass from 'same' (no number)", "(2C holds)"),
 40: ("2D: pushed in on a tiny square tank in a CO-OP BANK bay (a tenth of a bucket's water, true scale); < ₹10 CRORE lands on 'ten'",
      "ONE SMALL BANK'S PAPER · CO-OP BANK · < ₹10 CRORE · ALL ITS ASSETS · RBI COMMITTEE · ASSETS: 31 MAY 1992 · ₹575.90 CRORE: JUL 1992"),
 41: ("2D: the camera pulls back on 'large' to a LARGE BANK bay; 5.76 buckets fill and ₹576 CRORE lands on 'five'",
      "LARGE BANK · ₹576 CRORE · THE CO-OP'S RECEIPTS AND SGL FORMS · ONE BUCKET = ₹100 CRORE · ONE SCALE"),
 42: ("2D: > 57× on 'fifty'; the tiny tank ringed again on 'small'", "> 57× · COMPUTED"),
 43: ("2E: two 100-cell grids: 3 cells fill on 'three', 68 on 'two-thirds' (the report's aggregate, no bank named)",
      "4 BANKS, ALL FOREIGN · THE REPORT'S GROUPING · RBI JANAKIRAMAN COMMITTEE · SECOND REPORT · JUL 1992 · ≈ 3% · OF BANK DEPOSITS · 1990–91 · ≈ 68% · OF DEALS EXAMINED · 1 APR 1991 – 23 MAY 1992 · 100 SQUARES = ALL"),
 44: ("2F: a wide channel fed by three pipes carries the water (and floating receipts) LEFT, speeding up on 'somewhere'; the arrow out LEFT into the turn",
      "NEXT: III · THE BOOM · 1991 – APR 1992"),
 45: ("3A: a field of ≈ 908 buckets laid out empty, filling bottom-up as ₹90,836 CRORE lands on 'ninety thousand'",
      "BSE MARKET VALUE · END-MAR 1991 · ₹90,836 CRORE · ≈ 908 BUCKETS · ONE BUCKET = ₹100 CRORE · ALL SHARES LISTED ON THE BSE · BSE MARKET VALUE, END-MARCH · RBI HANDBOOK 2004"),
 46: ("3B: 1A's tube again (same axes, RBI monthly averages): the water climbs month by month from 'kept'",
      "THE SENSEX, MONTHLY AVERAGES · RBI HANDBOOK OF STATISTICS 2005 · JAN 1991 · APR 1992 · MAR 1993 · LINE AND TAGS: MONTHLY AVERAGES OF DAILY CLOSES"),
 47: ("3B: the JAN 1992 tag 2,074 lands on 'above'", "2,074 · JAN 1992 · MONTHLY AVG"),
 48: ("3B: the water climbs on; 3,487 (MAR 1992) lands on 'three', 4,131 (APR 1992) on 'four thousand'", "3,487 · MAR 1992 · MONTHLY AVG · 4,131 · APR 1992 · MONTHLY AVG"),
 49: ("3C: pushed in on the 1991 field; the camera pulls back on 'market' as the 1992 field rises beside it (one scale); ₹3,23,363 CRORE on 'three lakh', × 3.56 on 'three and'; P01 pinned",
      "₹90,836 CRORE · END-MAR 1991 · END-MAR 1992 · ₹3,23,363 CRORE · ≈ 3,234 BUCKETS · × 3.56 · COMPUTED · IN ONE YEAR · ONE BUCKET = ₹100 CRORE · ONE SCALE · A LATER PHOTO (NOT 1992) · BSE TOWER, MUMBAI · PHOTO: NIYANTHA · CC BY 2.0"),
 50: ("3C: on 'felt' a glint runs over every bucket in both fields", "(3C holds)"),
 51: ("3D: the committee's words on a RECREATION page (an excerpt); six broker-account tanks drain into one pipe on 'traced'",
      "JANAKIRAMAN COMMITTEE REPORT · RECREATION · EXCERPT · 29 APR 1993 · BROKER ACCOUNTS · 6 BANKS · TRACED"),
 52: ("3D: 4.33 buckets fill and > ₹433 CRORE lands on 'four hundred'; the page's lines highlighted", "> ₹433 CRORE · USED TO BUY SHARES · DEBENTURES · MF UNITS · ONE BUCKET = ₹100 CRORE"),
 53: ("3E: a thin channel (Apr 1991) and one ≈ 8.7× wider (Mar 1992) on one width scale, flowing on 'grew'; ≈ 8.7× on 'ninefold'",
      "SBI · SECURITIES DEALS A MONTH · APR 1991 · ≈ ₹1,000 CRORE · MAR 1992 · ≈ ₹8,700 CRORE · ≈ 8.7× · COMPUTED · WIDTH = DEALS A MONTH · RBI COMMITTEE · FIRST REPORT · 31 MAY 1992"),
 54: ("3E: a round tank's 35.6% wedge slides out on 'third' (the broker unnamed)", "35.6% · OF SBI'S G-SEC DEALS, 1991–92 · VIA A SINGLE BROKER · ₹17,300 OF ₹48,562 CRORE · 29 APR 1993"),
 55: ("3F: SBI's strongbox with a big tag lit on 'asked'; NEXT: IV · THE BREAK and the arrow out RIGHT into the turn",
      "SBI · INVESTMENT STATEMENT? · THE RBI ASKS SBI · 2 APR 1992 · RBI COMMITTEE · 31 MAY 1992 · NEXT: IV · THE BREAK"),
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
assert n == 28
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed written for lines 28-55:", n)
