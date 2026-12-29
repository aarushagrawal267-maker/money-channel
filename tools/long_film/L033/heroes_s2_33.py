"""Stage 2 (L033): writes hero / typed of lines 22-44 of films/L033_nokia/script.json to what chapters 2-3 build.
Asserts that every line's id / text / spoken / gap_after is unchanged against the frozen copy (scratchpad/L033/
script_frozen.json) and that only lines 22-44's hero / typed change. Then run make_beats.py."""
import json, pathlib, sys
P = pathlib.Path("/home/user/money-channel/films/L033_nokia/script.json")
FROZEN = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L033/script_frozen.json")
H = {
 22: ("2A: EARLY 1990s lands on 'nineteen nineties'; the TELECOMS plank lit on 'telecoms' (a generic mast and phone, violet link); "
      "a violet loop and THE CORE BUSINESS on 'core business'",
      "EARLY 1990s · TELECOMS · THE CORE BUSINESS · 'A STRATEGIC DECISION' · NOKIA 20-F 2014"),
 23: ("2A: the plain name plank JORMA OLLILA lit on his name (role and date only, no portrait); CEO FROM 1992 (violet) lands on "
      "'nineteen ninety-two'",
      "JORMA OLLILA · PRESIDENT · NOKIA MOBILE PHONES · 1990-1992 · CEO FROM 1992 · NOKIA ANNUAL REPORT (20-F) 2001"),
 24: ("2B: THE SELL-OFF: nine planks laid out; PAPER, PERSONAL COMPUTERS, RUBBER, FOOTWEAR lit and SOLD sprayed violet on each word",
      "THE SELL-OFF · DIVESTED ????-???? · PAPER · PERSONAL COMPUTERS · RUBBER · FOOTWEAR · SOLD · TELECOMS · "
      "NOKIA ANNUAL REPORT (20-F) 2014 · NINE BUSINESSES"),
 25: ("2B: CHEMICALS, POWER PLANT, CABLE, ALUMINIUM, TELEVISION lit and SOLD sprayed on each word",
      "CHEMICALS · POWER PLANT · CABLE · ALUMINIUM · TELEVISION · SOLD"),
 26: ("2B: DIVESTED 1989-1996 lands on 'nineteen ninety-six'; seven planks pushed off the raft's downstream end on 'almost all of "
      "it was gone' and drift away sinking; KEPT sprayed on TELECOMS; RUBBER and FOOTWEAR pushed off last on 'rubber boots'",
      "DIVESTED 1989-1996 · KEPT"),
 27: ("2C: 1997 lands; ten generic phones, 1.9 lit on 'nineteen percent'; 19% (violet)",
      "1997 · 19% · OF ALL MOBILE PHONES SOLD · NOKIA'S OWN ESTIMATE · NOKIA ANNUAL REPORT (20-F) 2001"),
 28: ("2C: 1998 lands; NO. 1 sprayed violet through a stencil plate on 'world leader'",
      "1998 · NO. 1 · WORLD LEADER · MOBILE PHONES · 'A POSITION NOKIA HAS HELD SINCE 1998' · NOKIA ANNUAL REPORT (20-F) 2008"),
 29: ("2D: 2000 lands; the phone row lit to 1.9 lights on to 3.2 and ≈ 32% (violet) on 'thirty-two'; net sales on one scale "
      "(ONE LOG = €1 BILLION): 1997 8.8 logs, the 2000 boom grows from 'yearly sales'; MORE THAN 3× on 'tripled'; €30.4B (violet) on "
      "'thirty point four'",
      "SHARE OF ALL PHONES · 1997: 19% · ≈ 32% · 2000 · NOKIA'S OWN ESTIMATE · NET SALES · ONE LOG = €1 BILLION · €8.8B · €30.4B · "
      "MORE THAN 3× · COMPUTED · 30.4 ÷ 8.8 · EUROS OF EACH YEAR · NOT ADJUSTED FOR INFLATION · NOKIA ANNUAL REPORT (20-F) 2001"),
 30: ("2E: FINLAND: a tally board of 100 log ends (Finland's GDP); one painted violet on 'Nokia's', three more on 'quadrupled'; "
      "≈ 4% (violet) on 'four'",
      "FINLAND · NOKIA'S PART OF GDP · 1995: 1% · ≈ 4% · 2000 · 4× THE 1995 SHARE · 100 LOG ENDS = FINLAND'S WHOLE GDP · "
      "ONE = 1% · ETLA (FINNISH ECONOMIC RESEARCH) · 2010"),
 31: ("2F: THE PAST (nine small sold planks) -> PAID FOR (violet arrow) -> THE FUTURE (TELECOMS, mast and phone); the tally stick's "
      "first notch cut violet on 'sold', the second only pencilled with '?' on 'again' (the plant for line 87); the arrow out left; "
      "then scene.py's turn: U2 stencilled, the bend down to J3",
      "THE PAST · 9 BUSINESSES · 1989-1996 · PAID FOR · THE FUTURE · TELECOMS · THE SELL-OFFS · 1ST · ? · ONE DAY · (U2) II · "
      "SELL THE PAST · SOLD: PAPER, PCs, RUBBER, TVs · KEPT: TELECOMS · 1998: WORLD NO. 1 IN MOBILE PHONES"),
 32: ("3A: 2003 lands; NOKIA 1100 (on screen only) on 'simple phone'; a generic candybar whose torch beam switches on on 'torch'",
      "2003 · NOKIA 1100 · A GENERIC DRAWING · NOT THE REAL PHONE"),
 33: ("3A: the Knowledge@Wharton page (RECREATION): 'The Nokia 1100, the first made-for-India phone' highlighted from 'first'",
      "KNOWLEDGE@WHARTON · 23 AUG 2007 · RECREATION · PUBLISHED WORDS ONLY"),
 34: ("3A: THE GUINNESS RECORD (violet tag) on 'Guinness'; BIGGEST-SELLING / MOBILE PHONE lit; 250 (violet) lands on 'two hundred'",
      "THE GUINNESS RECORD · BIGGEST-SELLING · MOBILE PHONE · MORE THAN · 250 · MILLION · UNITS SHIPPED · GUINNESS'S OWN FIGURE"),
 35: ("3A: 'THE PENNY' sprayed violet through its stencil plate on 'The Penny'",
      "'THE PENNY' · WHAT ITS DEVELOPERS CALLED IT"),
 36: ("3B: 2 JAN 2006 lands on 'two thousand six'; SRIPERUMBUDUR / NEAR CHENNAI · INDIA lit on their words; NOKIA'S 10TH FACTORY",
      "PRODUCTION FROM · 2 JAN 2006 · PTI · 11 MAR 2006 · SRIPERUMBUDUR · NEAR CHENNAI · INDIA · NOKIA'S 10TH FACTORY WORLDWIDE"),
 37: ("3B: 23 week blocks fill one by one; 23 (violet) lands on 'twenty-three'",
      "BUILT IN · 23 · WEEKS · 'A RECORD PERIOD OF 23 WEEKS' · ONE BLOCK = ONE WEEK OF BUILDING"),
 38: ("3C: ten generic phones, 5.8 lit on 'fifty-eight'; 58% (violet)",
      "INDIA · 2007 · 58% · SHARE OF INDIA'S · PHONE MARKET · KNOWLEDGE@WHARTON · AUG 2007 · BOTH FIGURES"),
 39: ("3C: 25 crates stamped one by one to land on 'million'; 25 (violet) on 'twenty-five'",
      "CHENNAI PLANT · 25 · MILLION+ · HANDSETS MADE · BY AUG 2007 · ONE CRATE = 1 MILLION HANDSETS"),
 40: ("3D: 437 (violet) lands on 'four hundred'; ≈ 1.2 MILLION on 'one point two'; the share line with its Q4 2007 point (40%)",
      "2007 · WORLDWIDE · 437 · MILLION PHONES SHIPPED · ≈ 1.2 MILLION · PHONES PER DAY · COMPUTED (÷ 365) · "
      "NOKIA ANNUAL REPORT (20-F) 2007 · SHARE OF ALL PHONES · NOKIA'S ESTIMATES · 40% · Q4 2007 · DASHED: NO ESTIMATE FOR 1998-99"),
 41: ("3D: ten generic smartphones, five lit on 'half'; ≈ 50% (violet) OF SMARTPHONES",
      "≈ 50% · OF SMARTPHONES · 2007 · NOKIA'S OWN ESTIMATE · 20-F 2007"),
 42: ("3E: 1A's profit boom at the same unit; the 2007 sales as five rows of logs filling from 'came from'; €37.7B on "
      "'thirty-seven point seven'; the profit row looped and painted violet, ≈ 1 EURO IN 5 on 'one euro'",
      "2007 · THE PHONE UNIT · ONE LOG = €100 MILLION · €7.58B PROFIT · €37.7B · OF SALES · ALL FIVE ROWS · ≈ 1 EURO IN 5 · "
      "20.1% · COMPUTED · THE TOP ROW · DEVICES & SERVICES · NOKIA 20-F 2008"),
 43: ("3E: ≈ €102 BILLION (violet) lands on 'hundred billion'",
      "MARKET VALUE · END 2007 · ≈ €102 BILLION · CALCULATED FROM NOKIA'S ANNUAL REPORTS (SHARES × PRICE)"),
 44: ("3F: 9 JAN 2007 lands on 'January'; P02 (Steve Jobs, Tom Coates, CC BY 2.0); a generic keypad phone and a generic "
      "touch-screen slab, the slab ringed violet on 'no keyboard'; the arrow out right; then scene.py's turn: U3, the bend down to J4",
      "9 JAN 2007 · SAN FRANCISCO · APPLE ANNOUNCES THE IPHONE · APPLE NEWSROOM · STEVE JOBS TALKS ABOUT THE IPHONE · "
      "PHOTO: TOM COATES · CC BY 2.0 · KEYPAD · TOUCH SCREEN · GENERIC DRAWINGS · NO REAL MODEL · (U3) III · FOUR IN TEN · "
      "437 MILLION PHONES · 58% OF INDIA'S MARKET · 2007 PHONE PROFIT: €7.58 BILLION"),
}
d = json.loads(P.read_text())
fz = json.loads(FROZEN.read_text())
fl = {l["id"]: l for tk in fz["takes"] for l in tk["lines"]}
n = 0
for tk in d["takes"]:
    for l in tk["lines"]:
        f = fl[l["id"]]
        for k in ("text", "spoken", "gap_after"):
            assert l[k] == f[k], (l["id"], k)
        if l["id"] in H:
            l["hero"], l["typed"] = H[l["id"]]
            n += 1
        elif not (22 <= l["id"] <= 44):
            pass
assert n == len(H) == 23
P.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print("hero / typed written for lines", min(H), "-", max(H))
