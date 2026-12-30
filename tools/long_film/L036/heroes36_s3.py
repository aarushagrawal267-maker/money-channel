"""(stage 3) hero / typed of lines 56-87 of films/L036_scam_1992/script.json = what chapters IV-V build. Asserts id / text /
spoken / gap_after of ALL lines unchanged against the voiced copy (scratchpad/L036/script_voiced.json), touches only hero /
typed of lines 56-87, then run make_beats.py."""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L036_scam_1992") / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L036/script_voiced.json")
H = {
 56: ("4A: a painted month strip JAN-APR 1992; the blue RBI ENQUIRIES arrow draws along it on 'January'; SBI's strongbox and three dashed statement slots",
      "SBI'S BOOKS · APRIL 1992 · RBI COMMITTEE · FIRST REPORT · 31 MAY 1992 · JAN 1992 · FEB · MAR · APR · RBI ENQUIRIES SINCE JAN 1992 · SBI"),
 57: ("4A: a pin at 2 APR on the strip and the dated tag on 'second'", "2 APR 1992 · THE REQUEST TO SBI"),
 58: ("4A: only the JAN 1992 sheet is laid into its slot on 'January's' (ringed); FEB and MAR stay dashed with '?'", "ONLY JANUARY'S STATEMENT · JAN 1992 · FEB 1992 · MAR 1992"),
 59: ("4B: SBI's bay with 6.49 dashed bucket slots (the hole); ₹649 CRORE SHORT lands on 'six'",
      "SBI'S HOLE · APRIL 1992 · RBI COMMITTEE · FINAL REPORT · 29 APR 1993 · SBI · ₹649 CRORE SHORT"),
 60: ("4B: 6.23 buckets pour into the slots on 'six hundred twenty-three' (0.26 of a bucket stays dashed)", "≈ ₹623 CRORE PAID BACK · ₹622.72 CRORE · 13–24 APR 1992"),
 61: ("4B: 4.90 of the poured buckets ringed and ₹489.75 CRORE lands on 'four'; a pipe draws on from the other bay on 'traced' with seven numbered cheque slips; its stencil NHB lights on 'National'",
      "₹489.75 CRORE · TRACED TO SEVEN NHB CHEQUES · 1-7 · NHB"),
 62: ("4B: NHB's 4.90 buckets drain on 'opening' (pinged): the hole has moved", "NATIONAL HOUSING BANK (NHB)"),
 63: ("4C: the committee's sentence on a RECREATION page ('musical chairs' highlighted on 'musical'); a ring of six tanks, one empty, the hole starts hopping",
      "(the committee's words on the RECREATION page) · JANAKIRAMAN COMMITTEE REPORT · RECREATION · EXCERPT · 29 APR 1993 · MUSICAL CHAIRS · THE COMMITTEE'S IMAGE · EACH TANK = A BANK · NO REAL BANK"),
 64: ("4C: the hole hops from tank to tank faster and faster and stops on 'stopped' (ringed); the page highlighted on 'moved' and 'detected'",
      "(the committee's words on the RECREATION page) · CAUGHT HERE"),
 65: ("4D: day cells 23-30 APR 1992; cell 23 and the plain dated card on 'April'; on 'week' the cells fill to 30 (7 DAYS), the committee tag on 'later'",
      "APRIL 1992 · 23 · 30 · A TIMES OF INDIA REPORT · 23 APR 1992 · A SHORTFALL AT SBI · 7 DAYS · RBI COMMITTEE SET UP · 30 APR 1992 · THE JANAKIRAMAN COMMITTEE"),
 66: ("4E: 1A's tube (RBI monthly averages) full to the Apr 1992 peak (4,131); the water runs on down the tube from 'fell'; P02 Dalal Street pinned",
      "THE SENSEX, MONTHLY AVERAGES · RBI HANDBOOK OF STATISTICS 2005 · 4,131 · APR 1992 · MONTHLY AVG · JAN 1991 · JUL 1993 · A LATER PHOTO (NOT 1992) · DALAL STREET, MUMBAI · PHOTO: NIYANTHA · CC BY 2.0"),
 67: ("4E: the water reaches Jul 1993 on 'forty-seven' (2,190); a drop arrow from the peak's level; ≈ −47% lands",
      "2,190 · JUL 1993 · MONTHLY AVG · ≈ −47% · SENSEX MONTHLY AVERAGE · APR 1992 TO JUL 1993 · RBI"),
 68: ("4F: arrives PUSHED IN on a tiny framed cluster of 35.43 buckets beside 3C's field of ≈ 3,234 (one scale); > ₹3,500 CRORE on 'three'; pulls back on 'rupees'; ≈ 1% on 'one'",
      "> ₹3,500 CRORE · PROBLEM EXPOSURE · JUL 1992 · ≈ 35 BUCKETS · ONE SCALE · ONE BUCKET = ₹100 CRORE · ≈ 1% · OF BSE MARKET VALUE, END-MAR 1992 · ₹3,542.79 ÷ ₹3,23,363 CRORE · COMPUTED · BSE MARKET VALUE · END-MAR 1992 · ≈ 3,234 BUCKETS"),
 69: ("4F: IIM Ahmedabad's view, attributed, on a tag lit on 'Ahmedabad'; the small cluster ringed on 'alone'", "THEIR VIEW · IIM AHMEDABAD WORKING PAPER · 1 SEP 1992"),
 70: ("4F: the 'tainted' tag lit on 'tainted' (their word in quotes, the ordinance dated)", "“TAINTED” SHARES · PANIC, IN THEIR VIEW · ORDINANCE OF 6 JUN 1992"),
 71: ("4F: the plain painted line on 'done'", "ORDINARY INVESTORS: NOT AT FAULT"),
 72: ("4F: NEXT and the blue arrow out LEFT into the turn", "NEXT: V · WHAT WAS FOUND"),
 73: ("5A: the first report's sentence on a RECREATION page, highlighted line by line; a branch pipe draws on from BANK MONEY on 'diversion' into three small tanks that fill on 'accounts'",
      "(the committee's words on the RECREATION page) · JANAKIRAMAN COMMITTEE REPORT · RECREATION · EXCERPT · FIRST REPORT · 31 MAY 1992 · BANK MONEY · DIVERTED · BROKERS' ACCOUNTS"),
 74: ("5B: a ledger of the three parts lands from 'total'; the sum ₹3,542.79 CRORE on 'three'; 35.43 buckets fill in THE BANKS' bay",
      "THE COMMITTEE'S COUNT · ₹1,967.84 · NO SECURITIES, SGL FORMS OR BRS HELD · ₹1,470.12 · AGAINST PAPER OF TWO SMALL BANKS · ₹104.83 · A SHORTFALL AT ONE BANK SUBSIDIARY · ₹3,542.79 CRORE · PROBLEM EXPOSURE · JUL 1992 · RBI COMMITTEE · SECOND REPORT · GROSS, FINAL REPORT · 29 APR 1993: ₹4,024.45 CRORE · ONE BUCKET = ₹100 CRORE · THE BANKS"),
 75: ("5B: the buckets slide out on 'paid'; a strongbox slides in and opens EMPTY on 'real'", "PAID OUT · IN RETURN: EMPTY"),
 76: ("5B: A PROFIT and THE FALL IN PRICES struck through on 'profit' and 'drop'", "IT IS NOT · A PROFIT · THE FALL IN PRICES"),
 77: ("5B: ≈ $1.2 BILLION lands on 'one' (computed at the July 1992 rate)", "≈ $1.2 BILLION · AT ₹28.56 PER $ · JUL 1992 AVERAGE · FRED · COMPUTED · DUAL-RATE YEAR"),
 78: ("5C: a time axis 1991-1992; the act's date marked on 'ninety-two'; the window of offences covered fills as a channel on 'offences'",
      "SPECIAL COURT ACT, 1992 (ACT 27) · DATED 18 AUG 1992 · IN FORCE FROM 6 JUN 1992 · OFFENCES COVERED: 1 APR 1991 – 6 JUN 1992 · 1991 · 1992"),
 79: ("5C: 32 case files turn manila and 32 lands on 'thirty-two' (no case named)", "32 · CBI CASES UNDER THE ACT · SOURCE: SUPREME COURT OF INDIA · 14 JAN 2003"),
 80: ("5D: an open ledger book written by a pen from 'ledger'; the committee's two words lit on 'hand'",
      "THE FINAL REPORT · 29 APR 1993 · THE LEDGER · RBI PUBLIC DEBT OFFICE · “MANUALLY MAINTAINED” · THE COMMITTEE'S WORDS"),
 81: ("5D: a plain bay on the roof is painted hatched NO PARKING on 'parking'", "NO PARKING · THE COMMITTEE'S IMAGE · 29 APR 1993"),
 82: ("5D: a bucket of water slides into the bay on 'park'; a FINE slip drops on it on 'fine'", "FINE"),
 83: ("5D: the committee's two words on a tag on 'no inkling'", "“NO INKLING” · THE RBI, IN THE COMMITTEE'S WORDS · FINAL REPORT · 29 APR 1993"),
 84: ("5E: COURT OUTCOMES ONLY: a plain header (the name's one appearance), three dashed card places and a timeline 1999-2003; card 1 prints on 'nineteen' (no colour, no sound)",
      "THE COURTS · HARSHAD MEHTA · SEP 1999 · SPECIAL COURT, BOMBAY: CONVICTED · ≈ ₹39 CRORE · MARUTI UDYOG FUNDS · 1999 · 2000 · 2001 · 2002 · 2003 · AS RECORDED IN THE SUPREME COURT'S JUDGMENT · 14 JAN 2003"),
 85: ("5E: card 2 prints on 'thirty-first' (a plain fade)", "31 DEC 2001 · DIED, APPEAL PENDING"),
 86: ("5E: card 3 prints on 'January' (a plain fade); the camera rests", "14 JAN 2003 · SUPREME COURT, 2–1: · CONVICTION CONFIRMED"),
 87: ("5F: a desk calendar turns slowly (1992, 1999, 2003) on 'slowly'; a valve wheel spins fast and the water speeds up on 'faster'; NEXT and the arrow out RIGHT",
      "SLOW · THE COURTS · 1992 TO 2003 · FAST · THE PLUMBING · FROM JUN 1992 · NEXT: VI · WHAT CHANGED"),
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
assert n == 32
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed written for lines 56-87:", n)
