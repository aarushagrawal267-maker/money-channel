"""Stage 2 (29 Dec 2026): sets hero / typed of lines 18-49 of films/L035_infosys/script.json to what chapters 2-3 build.
Asserts id / text / spoken / gap_after of ALL 99 lines unchanged against scratchpad/L035/script_voiced.json (the voice was
built from it) and that nothing outside lines 18-49 changes. Then run make_beats.py --project films/L035_infosys."""
import copy
import json
import pathlib

P = pathlib.Path("/home/user/money-channel/films/L035_infosys/script.json")
FROZEN = json.load(open("/tmp/claude-0/s/304593061043/scratchpad/L035/script_voiced.json"))
H = {
 18: ("2A: a paper strip map folded in three unfolds; a coral route PUNE -> BENGALURU (BANGALORE); BY 1983 lit on "
      "'Bengaluru'; the chain re-tagged 1983",
      "PUNE · 1981 · REGISTERED · BENGALURU (BANGALORE) · BY 1983 · ALL FROM MURTHY'S NOTE · ANNUAL REPORT · 11 APR 2000"),
 19: ("2A: a paper staff tag (illustration): the numeral 1 punched through it hole by hole on 'Number'; RAGHAVAN, N. S. on "
      "'One'", "ILLUSTRATION · EMPLOYEE · NO. · RAGHAVAN, N. S."),
 20: ("2A: a generic cut-paper scooter rolls a short way on 'chauffeur'; a pencil link from the tag to its seat on "
      "'vehicle'; its hire tag 'rented'; A VESPA SCOOTER, RENTED on 'Vespa'",
      "its chauffeur · rented · A VESPA SCOOTER, RENTED · THE FIRST INFOSYS VEHICLE · 1983"),
 21: ("2B: UNITED STATES card with a year ruler '81-'91; three figures of THE CHAIN walk off it onto the card's three rows "
      "on 'United States'", "UNITED STATES · '81 ... '91 · ONE TICK = ONE YEAR · INFOSYS PROSPECTUS (NASDAQ) · 11 MAR 1999"),
 22: ("2B: a year slip pulls out from under each figure on its name: NILEKANI, NANDAN · MARKETING to 1987, DINESH, K. · "
      "PROJECTS to 1990, SHIBULAL, S. D. · PROJECTS to 1991 (1999 prospectus); ≈ A DECADE on 'decade'",
      "NILEKANI, NANDAN · MARKETING · TO 1987 · DINESH, K. · PROJECTS · TO 1990 · SHIBULAL, S. D. · PROJECTS · TO 1991 · "
      "≈ A DECADE"),
 23: ("2B: the ADVANCE slip tears off a receipt pad on 'advances'; his words on a small RECREATION clipping lit "
      "(Computerworld, 1 Aug 2006); the three figures walk back into the chain",
      "RECEIPT · ADVANCE · PAID BEFORE THE WORK · COMPUTERWORLD · 1 AUG 2006 · (his words, RECREATION) · RECREATION"),
 24: ("2C: ONE TAB = ONE MONTH: 1C's rotary phone again, 12 month tabs pulled out on 'telephone', ≈ 1 YEAR on 'year'",
      "AT HOME, THE 1980s · ONE TAB = ONE MONTH · PHONE LINE · J F M ... D · ≈ 1 YEAR · N. R. NARAYANA MURTHY · WHARTON "
      "TALK · 20 MAY 2001 · A YEAR, TWO YEARS: HIS WORDS"),
 25: ("2C: an import crate; 24 month tabs on the same scale; ≈ 2 YEARS on 'two'", "COMPUTER IMPORT LICENCE · IMPORT · ≈ 2 YEARS"),
 26: ("2C: a generic currency note; a sliver of half a tab; ≈ 15 DAYS · PARAPHRASE on 'fifteen'",
      "FOREX FOR A TRIP · ≈ 15 DAYS · PARAPHRASE"),
 27: ("2D: his 2001 sentences on a RECREATION page, 'interminable and frustrating' highlighted on its words; ten year tabs "
      "'81-'90 lit on 'ten'; the camera pushes in on the page",
      "1981–1990 · TEN YEARS · '81 ... '90 · REFLECTIONS OF AN ENTREPRENEUR · WHARTON · 20 MAY 2001 · (his words, RECREATION) · "
      "RECREATION · ONLY HIS PUBLISHED WORDS (KNOWLEDGE AT WHARTON)"),
 28: ("2D: 'floundering' highlighted on its word (still pushed in on the page)", "(his words, RECREATION)"),
 29: ("2E: a sealed offer envelope, 1990 · FROM AN EXTERNAL INVESTOR lit on 'nineteen' (the chain re-tagged 1990); it opens "
      "on 'ready' (the wax seal splits) and 1D's flap card A slides out",
      "1990 · FROM AN EXTERNAL INVESTOR · A · 1990 · AN OFFER TO SELL THE COMPANY · PRICE: $ ? · OPEN QUESTION A · ANSWERED"),
 30: ("2E: the camera pushes in as flap A opens on 'million': $1 MILLION; ring A (OPEN QUESTION A answered)", "$1 MILLION"),
 31: ("2E: pull back: FORBES INDIA'S ACCOUNT · 5 JUN 2009 on 'Forbes'; OTHER FOUNDERS: SELL on 'sell'",
      "FORBES INDIA'S ACCOUNT · 5 JUN 2009 · OTHER FOUNDERS: SELL · THE MAGAZINE'S ACCOUNT, NOT A QUOTE"),
 32: ("2E: MURTHY: A BUY-OUT OFFER on 'buy', NO MONEY IN HAND on 'money'", "MURTHY: A BUY-OUT OFFER · NO MONEY IN HAND"),
 33: ("2E: NOT SOLD stamped into the empty envelope on 'not'; the chain at the dock pinged, still together", "NOT SOLD"),
 34: ("2F: a tear-off desk calendar flips 1990 -> 1991 on 'later'; ONE YEAR ON; NEXT: III · THE ISSUE on 'changed'; the coral "
      "arrow out left; the turn (U2, J3)", "1990 · 1991 · ONE YEAR ON · NEXT: III · THE ISSUE"),
 35: ("3A: 1991 (coral) on 'nineteen'; THE ECONOMIC REFORMS on 'economic' (no politics); the chain re-tagged 1991",
      "1991 · THE ECONOMIC REFORMS · A PICTURE FOR HIS WORD · WHARTON TALK · 20 MAY 2001 · RECREATION · EXCERPT · INFOSYS 20-F · "
      "FILED 15 JUN 2026"),
 36: ("3A: a paper lifebuoy dropped on 'lifeboat'; his words on a RECREATION page (excerpt), 'lifeboat that rescued Infosys' "
      "highlighted", "(his words, RECREATION · EXCERPT)"),
 37: ("3A: the 2026 20-F's sentence on a RECREATION page (excerpt, no government named), 'liberalization' highlighted on "
      "'liberalisation'", "(the filing's words, RECREATION · EXCERPT)"),
 38: ("3B: a generic share-application form (RECREATION · AN EXAMPLE): DATE filled on 'February' (the chain re-tagged 1993), "
      "PRICE PER SHARE 95 on 'ninety-five'; ₹95 A SHARE lands",
      "₹95 · A SHARE · FEB 1993 ISSUE · INFOSYS 20-F · SHARE APPLICATION FORM · PUBLIC ISSUE · DATE · NO. OF EQUITY SHARES · "
      "PRICE PER SHARE (₹) · SIGNATURE · Feb 1993 · 95 · GENERIC RECREATION · AN EXAMPLE"),
 39: ("3B: two paper blocks on ONE scale in ₹10 bands: ₹10 FACE VALUE drops in on 'ten', the coral ₹85 PREMIUM (8.5 bands) "
      "on 'eighty-five'", "₹10 FACE VALUE · ₹85 PREMIUM · BUSINESS TODAY · 9 JAN 2011 · ONE BAND = ₹10"),
 40: ("3B: ≈ $3.16 A SHARE lands on 'three'", "≈ $3.16 A SHARE · AT ₹30.04 PER $ · FEB 1993 · AVERAGE · FRED · COMPUTED"),
 41: ("3C: two accounts kept apart by a dashed fold; left, a Business Today clipping (RECREATION, 9 JAN 2011), 'almost "
      "bombed' lit on 'almost'; right, a card lying face down (ACCOUNT 2)",
      "BUSINESS TODAY · 9 JAN 2011 · (the magazine's words, RECREATION) · RECREATION · ACCOUNT 2"),
 42: ("3C: 'too high for an obscure company' lit on its words", "(the magazine's words, RECREATION)"),
 43: ("3C: 'scraped through' and '13 per cent' lit; a paper disc's 13% wedge lifted out on 'thirteen': MORGAN STANLEY · 13% "
      "· OF THE EQUITY", "MORGAN STANLEY · 13% · OF THE EQUITY"),
 44: ("3C: the right card turns over on 'Forbes': FORBES INDIA · 2 FEB 2015 · NEMISH SHAH'S ACCOUNT, UNDERSUBSCRIBED, "
      "INVESTORS HAD TO BE CONVINCED, THE BANK: ENAM, each on its word",
      "FORBES INDIA · 2 FEB 2015 · NEMISH SHAH'S ACCOUNT · UNDERSUBSCRIBED · INVESTORS HAD TO · BE CONVINCED · THE BANK: ENAM"),
 45: ("3D: RAISED IN THE ISSUE: $4.4 MILLION on 'four', ≈ ₹13.2 CRORE on 'thirteen' (FRED, COMPUTED); a bundle of generic "
      "share certificates; 1D's flap B laid out, shut",
      "RAISED IN THE ISSUE · $4.4 MILLION · INFOSYS PROSPECTUS (NASDAQ) · 11 MAR 1999 · ≈ ₹13.2 CRORE · AT ₹30.04 PER $ · "
      "FEB 1993 · AVERAGE · FRED · COMPUTED · SHARE CERTIFICATE · EXAMPLE · ₹10 SHARES · B · 1993 · THE FIRST PUBLIC ISSUE · "
      "OPENS AT STOP VI"),
 46: ("3D: LISTED · JUN 1993 stamped on the top certificate on 'June'", "LISTED · JUN 1993"),
 47: ("3D: a coral string tied round the bundle on 'hundred'; 100 SHARES = ₹9,500 on 'nine'; flap B lit, still shut, ringed, "
      "THIS BUNDLE RETURNS AT STOP VI on 'Keep'", "100 SHARES = · ₹9,500 · 100 SHARES: ₹ ? · THIS BUNDLE RETURNS AT STOP VI"),
 48: ("3E: a plot printed on the card is cut out on 'land', lifts, pegs and a coral string go round it; the camera pushes in "
      "and pulls back: ELECTRONICS CITY, BENGALURU · ACQUIRED 1993, ≈ 5 ACRES on 'five'",
      "ELECTRONICS CITY · BENGALURU · ACQUIRED 1993 · ≈ 5 ACRES · INFOSYS PROSPECTUS (NASDAQ) · 11 MAR 1999"),
 49: ("3F: a cut-paper building, its outline cut; NEXT: IV · THE MODEL on 'working'; the coral arrow out right; the turn "
      "(U3, J4)", "NEXT: IV · THE MODEL"),
}
doc = json.load(open(P))
before = copy.deepcopy(doc)
fro = {l["id"]: l for t in FROZEN["takes"] for l in t["lines"]}
n = 0
for t in doc["takes"]:
    for l in t["lines"]:
        f = fro[l["id"]]
        assert (l["text"], l["spoken"], l["gap_after"]) == (f["text"], f["spoken"], f["gap_after"]), l["id"]
        if l["id"] in H:
            l["hero"], l["typed"] = H[l["id"]]
        n += 1
assert n == 99 and set(H) == set(range(18, 50))
old = {l["id"]: l for t in before["takes"] for l in t["lines"]}
for t in doc["takes"]:
    for l in t["lines"]:
        o = old[l["id"]]
        for k in l:
            if k in ("hero", "typed") and 18 <= l["id"] <= 49:
                continue
            assert l[k] == o[k], (l["id"], k)
assert {k: v for k, v in doc.items() if k != "takes"} == {k: v for k, v in before.items() if k != "takes"}
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed of lines 18-49 set;", n, "lines checked")
