"""Stage 4: hero / typed of lines 86-106 (what chapter 6 and the finale build). Asserts id / text / spoken / gap_after of
all 106 lines against script_frozen.json and that nothing outside 86-106 changes; then run make_beats.py.
    python3 heroes34_s4.py PROJECT"""
import json, pathlib, sys
proj = pathlib.Path(sys.argv[1])
P = proj / "script.json"
d = json.loads(P.read_text())
frozen = json.loads(pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L034/script_frozen.json").read_text())
before = json.loads(P.read_text())
H = {
 86: ("6A: 1C's card C again (2019 · SEBI ORDER: A BROKER MOVED / CLIENTS' SHARES. WHAT STOPS IT NOW?) lit on 'broker'; "
      "SEBI's order page (RECREATION) laid out", "2019 · SEBI ORDER: A BROKER MOVED · CLIENTS' SHARES. WHAT STOPS IT NOW? · ANSWERED AT STOP VI"),
 87: ("6A: push-in on SEBI's order page (29 NOV 2019, its own words only): 'unauthorizedly transferred into this account' "
      "highlighted on 'moved'; the tag 'THIS ACCOUNT': UNDISCLOSED DEMAT ACCOUNT on 'undisclosed'",
      "SEBI · INTERIM ORDER · 22 NOV 2019 · SEBI · ORDER · 29 NOV 2019 · 'THIS ACCOUNT': UNDISCLOSED DEMAT ACCOUNT · "
      "RECREATION · ONLY THE ORDER'S OWN WORDS"),
 88: ("6A: pull back; ≈ ₹2,300 CRORE on 'two thousand' (OF SECURITIES · APPROX.), 95,000+ CLIENTS on 'ninety-five', "
      "the page's lines highlighted", "≈ ₹2,300 CRORE · OF SECURITIES · APPROX. · 95,000+ CLIENTS"),
 89: ("6A: MISUSE OF CLIENTS' POA on 'powers' (PER NSE'S INTERIM REPORT / CITED IN THE ORDER); 'by misusing the PoA' "
      "highlighted on the page", "MISUSE OF CLIENTS' POA · PER NSE'S INTERIM REPORT · CITED IN THE ORDER"),
 90: ("6B: a desk-calendar leaf 2 DEC 2019 (day printed on 'December'); NEARLY 83,000 on 'eighty-three', GOT THEIRS BACK, "
      "a bar of 83,000 on the 95,000+ clients' scale; PTI · 2 DEC 2019",
      "AFTER THE ORDERS · TWO DATES · DEC 2019 · NEARLY 83,000 · GOT THEIRS BACK · OF 95,000+ CLIENTS · PTI · 2 DEC 2019"),
 91: ("6B: a leaf 28 APR 2023 on 'April'; SEBI · FINAL ORDER; 7-YEAR BAN on 'seven years' (FROM THE SECURITIES MARKET / "
      "BROKER AND PROMOTER); ₹21 CRORE PENALTY on 'twenty-one' (FOR MISUSE OF CLIENTS' POA); BUSINESS STANDARD · 28 APR 2023",
      "APR 2023 · SEBI · FINAL ORDER · 7-YEAR BAN · FROM THE SECURITIES MARKET · BROKER AND PROMOTER · ₹21 CRORE PENALTY · "
      "FOR MISUSE OF CLIENTS' POA · BUSINESS STANDARD · 28 APR 2023"),
 92: ("6C: SINCE 2019 · FOUR DATED RULES; 1C's ring C with OPEN QUESTION C / WHAT STOPS IT NOW? stamped ANSWERED on "
      "'changed'; four steel guard rails laid out", "SINCE 2019 · FOUR DATED RULES · OPEN QUESTION C · WHAT STOPS IT NOW? · ANSWERED"),
 93: ("6C: rail 1 painted orange on 'margin': 1 AUG 2020 · MARGIN: A PLEDGE, NOT A TRANSFER",
      "1 AUG 2020 · MARGIN: A PLEDGE, NOT A TRANSFER · COLLATERAL ONLY AS A 'MARGIN PLEDGE' · SEBI"),
 94: ("6C: rail 2 on 'client': 1 JUL 2023 · NO CLIENT MONEY WITH BROKERS OVERNIGHT",
      "1 JUL 2023 · NO CLIENT MONEY WITH BROKERS OVERNIGHT · UPSTREAMED TO THE CLEARING CORPORATION · SEBI"),
 95: ("6C: rail 3 on 'blocked': 1 JAN 2024 · UPI BLOCK: MONEY STAYS IN YOUR BANK",
      "1 JAN 2024 · UPI BLOCK: MONEY STAYS IN YOUR BANK · OPTIONAL · BLOCKED UNTIL SETTLEMENT"),
 96: ("6C: rail 4 on 'paid': 11 NOV 2024 · PAYOUT DIRECT TO THE CLIENT'S DEMAT",
      "11 NOV 2024 · PAYOUT DIRECT TO THE CLIENT'S DEMAT · NOT VIA THE BROKER'S POOL · NSE CLEARING"),
 97: ("6D: NSE · IPF / FOR CLAIMS AGAINST A DEFAULTED BROKER (NSE · 13 AUG 2024); a claim slip falls into a cord safety "
      "net on 'defaults'; ₹35 LAKH on 'thirty-five' · LIMIT PER CLAIM · PER INVESTOR · RAISED FROM ₹25 LAKH",
      "NSE · IPF · FOR CLAIMS AGAINST A DEFAULTED BROKER · NSE · 13 AUG 2024 · A CLAIM · BROKER DECLARED A DEFAULTER · "
      "₹35 LAKH · LIMIT PER CLAIM · PER INVESTOR · RAISED FROM ₹25 LAKH"),
 98: ("6D: 3B's falling price card, its fall drawn on 'market': NOT MARKET LOSSES / NOT THE IPF · NOT THE CORE SGF",
      "NOT MARKET LOSSES · NOT THE IPF · NOT THE CORE SGF · ILLUSTRATION · NO REAL COMPANY"),
 99: ("6D: 3B's SETTLEMENT SAFETY ≠ INVESTMENT SAFETY returns on 'settles'", "SETTLEMENT SAFETY ≠ INVESTMENT SAFETY"),
 100: ("6E: FIVE LESSONS · 1–3 OF 5 (FOR EDUCATION ONLY · NOT FINANCIAL ADVICE); 1 READ IT lit on 'contract' with 5A's "
       "contract note (its total row highlighted)", "FIVE LESSONS · 1–3 OF 5 · FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · "
       "READ IT · EVERY CHARGE AND ITS DATE · CONTRACT NOTE · TOTAL · ₹37.59 · CHAPTER V · AN EXAMPLE"),
 101: ("6E: 2 COSTS ADD UP on 'add up' with 5E's year planner looped (TAXES TOO · ≈ ₹1,800 A YEAR)",
       "COSTS ADD UP · TAXES TOO · ≈ ₹1,800 A YEAR · 48 ROUND TRIPS · ILLUSTRATION"),
 102: ("6E: 3 CHECK YOUR CAS / NOT ONLY THE APP on 'statement' with 4D's CAS page (its holding row highlighted)",
       "CHECK YOUR CAS · NOT ONLY THE APP · CAS · NSDL / CDSL · RECREATION · EXAMPLE"),
 103: ("6F: FIVE LESSONS · 4–5 OF 5; 4 LIMIT OR MARKET? on 'limit' with 1E's two cards (LIMIT on 'limit', MARKET on 'market')",
       "FIVE LESSONS · 4–5 OF 5 · LIMIT OR MARKET? · KNOW WHICH, BEFORE THE TAP · LIMIT · YOU NAME THE PRICE · MARKET · "
       "BEST PRICE ON OFFER, NOW"),
 104: ("6F: 5 PAST RETURNS ≠ FUTURE RETURNS on 'past' (a price card: the past drawn, the futures dashed to '?'); NOT A "
       "RECOMMENDATION on 'recommendation'; F.DISCLAIMER on two rows; the arrow out left; then the turn onto U6 and the "
       "lift-off to the whole floor", "PAST RETURNS ≠ FUTURE RETURNS · NOT A RECOMMENDATION · TODAY · ILLUSTRATION · NO REAL "
       "DATA · FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT AFFILIATED WITH NSE, BSE, SEBI OR ANY BROKER"),
 105: ("FINALE: the whole floor (the end screen: the right 40 % dark); 1A's two tier rows glow again; 2000 · ABOUT 7–14 DAYS "
       "on 'Seven', TODAY · T+1 on 'One business'", "2000 · ABOUT 7–14 DAYS · TODAY · T+1 · FOR EDUCATION ONLY · NOT "
       "FINANCIAL ADVICE · NOT AFFILIATED WITH NSE, BSE, SEBI OR ANY BROKER"),
 106: ("FINALE: an orange glint runs the courier's route from 1B's tap through rows I-IV into 4C's locker, from 'tap' to "
       "'in your name'; the compartment glows; BENEFICIAL OWNER: YOU under the floor; the end screen holds",
       "BENEFICIAL OWNER: YOU"),
}
for t in d["takes"]:
    for l in t["lines"]:
        if l["id"] in H:
            l["hero"], l["typed"] = H[l["id"]]
fl = {l["id"]: l for t in frozen["takes"] for l in t["lines"]}
bl = {l["id"]: l for t in before["takes"] for l in t["lines"]}
n = 0
for t in d["takes"]:
    for l in t["lines"]:
        f = fl[l["id"]]
        for k in ("id", "text", "spoken", "gap_after"):
            assert l.get(k) == f.get(k), (l["id"], k)
        if l["id"] < 86:
            assert l == bl[l["id"]], l["id"]
        n += 1
assert n == 106
P.write_text(json.dumps(d, indent=1, ensure_ascii=False))
print("hero / typed of 86-106 written; voice fields of all 106 lines unchanged")
