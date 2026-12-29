"""Stage 4 (L033): writes hero / typed of lines 77-100 of script.json to what chapter 6 and the finale build, and refreshes
lines 59, 62 and 64's typed to stage 4's 4F labels (shorter smartphone labels, the shorter footer, bigger price labels).
Asserts that every line's id / text / spoken / gap_after is unchanged against the frozen copy (scratchpad/L033/
script_frozen.json) and that only those lines' hero / typed change. Document words (the memo page) are not typed: they are
the document (a RECREATION page). Then run make_beats.py.   python3 heroes_s4_33.py [PROJECT]"""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L033_nokia") / "script.json"
FROZEN = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L033/script_frozen.json")
if not FROZEN.exists():
    FROZEN = pathlib.Path("/home/user/money-channel/tools/long_film/L033/script_frozen.json")
TYPED_ONLY = {
 59: "11 FEB 2011 · WINDOWS PHONE · 'ITS PRINCIPAL · SMARTPHONE STRATEGY' · NOKIA RELEASE · 11 FEB 2011 · NOKIA 20-F 2008, "
     "2011, 2012 · EUROS OF EACH YEAR · NOT ADJUSTED FOR INFLATION · PHONE UNIT = DEVICES & SERVICES",
 62: "SMARTPHONES SHIPPED · 2010 · 103.6M · 2012 · 35.1M · −66% · COMPUTED · 2010 TO 2012",
}
H = {
 77: ("6A: 1F's generic network sketch returns (same drawing, links draw on on 'call'); 1 JUL 1991 lands on 'first' · FIRST "
      "CALL ON GSM; 5F's three planks: NOKIA NETWORKS lit and KEPT sprayed violet through a stencil plate on 'kept'",
      "1 JUL 1991 · FIRST CALL ON GSM · NOKIA PHONE · NOKIA-BUILT NETWORK · THE NETWORK OF CHAPTER I · 20-F 2014 · LEFT AFTER "
      "THE SALE · 2014 · NOKIA NETWORKS · HERE · NOKIA TECHNOLOGIES · KEPT"),
 78: ("6B: 15 APR 2015 lands on 'twenty fifteen'; ALCATEL-LUCENT lit; €15.6 BILLION (violet) on 'fifteen point six'; ALL-SHARE "
      "DEAL lit and a violet seal pressed on a fan of generic share certificates (ILLUSTRATION) on 'shares'",
      "15 APR 2015 · ALCATEL-LUCENT · €15.6 BILLION · ALL-SHARE DEAL · ILLUSTRATION · COMPLETED JAN 2016 · 20-F 2015"),
 79: ("6B: BELL LABS lit; a transistor's circuit symbol inked violet and 1947 (violet) on 'transistor'; 10 NOBEL PRIZES · "
      "NOKIA SAYS appears after 'invented'",
      "BELL LABS · VIA ALCATEL-LUCENT, 2016 · 1947 · ITS SYMBOL · THE TRANSISTOR · 10 NOBEL PRIZES · NOKIA SAYS · NOKIA.COM"),
 80: ("6B: FROM 2016 lands on 'twenty sixteen'; a generic phone lights and its paper name tag NOKIA is printed on 'Nokia name'; "
      "HMD (plain) on 'HMD'; UNDER LICENCE (violet) on 'licence'",
      "FROM 2016 · NOKIA · GENERIC DRAWING · HMD · NOKIA-BRANDED PHONES · UNDER LICENCE · EXCLUSIVE TO MAR 2026 · NOKIA 20-F "
      "2025"),
 81: ("6C: NOKIA TECHNOLOGIES: 26 log ends hammered one by one with a violet timber mark from 'more than'; 26,000+ (violet) on "
      "'twenty-six' · PATENT FAMILIES",
      "NOKIA TECHNOLOGIES · 26,000+ · PATENT FAMILIES · ONE MARKED LOG = 1,000 FAMILIES · NOKIA 20-F 2025 · BOTH FIGURES"),
 82: ("6C: 250 paper licence tags inked from 'two hundred' to 'companies'; 250+ (violet) · LICENSEES; one tag pulled out: APPLE "
      "(plain type) lit on 'Apple'",
      "250+ · LICENSEES · ONE TAG = ONE LICENSEE · APPLE"),
 83: ("6C: 1B's ring B returns and closes: OPEN QUESTION B · ANSWERED; the question lit; SETTLEMENT 14 JUN 2011 · ONE-TIME "
      "PAYMENT + ONGOING ROYALTIES · AMOUNTS NOT PUBLIC (small)",
      "B · OPEN QUESTION B · ANSWERED · WHY DOES APPLE PAY NOKIA TODAY? · SETTLEMENT 14 JUN 2011 · ONE-TIME PAYMENT + ONGOING "
      "ROYALTIES · AMOUNTS NOT PUBLIC · NOKIA 20-F 2011"),
 84: ("6D: NET SALES on one scale (ONE LOG = €1 BILLION): 2007 THE PHONE UNIT ALONE €37.7B; 2025 · ALL OF NOKIA lands; 19.9 logs "
      "fill and €19.9 BILLION (violet) on 'nineteen point nine'; three masts light; 4.4 BILLION+ (violet) on 'four point four'",
      "NET SALES · ONE LOG = €1 BILLION · 2007 · THE PHONE UNIT ALONE · €37.7B · 2025 · ALL OF NOKIA · €19.9 BILLION · EUROS OF "
      "EACH YEAR · NOT ADJUSTED FOR INFLATION · 4.4 BILLION+ · MOBILE SUBSCRIPTIONS · ON NOKIA NETWORKS · NOKIA SAYS"),
 85: ("6D: 78 figures (ONE FIGURE = 1,000 PEOPLE) lit on 'seventy-eight' (≈ 78,000); 18.3 of them violet and 18,300 on "
      "'Eighteen' · IN INDIA; ≈ 1 IN 4 · COMPUTED on 'one in four'",
      "PEOPLE · 2025 AVERAGE · ≈ 78,000 · 18,300 · IN INDIA · ≈ 1 IN 4 · COMPUTED · ONE FIGURE = 1,000 PEOPLE · 20-F 2025"),
 86: ("6D: NOKIA FACTORY · 2025: CHENNAI lit on 'Chennai'; BASE STATIONS on 'base stations'; 15,500 m² · LARGEST SITE NOKIA "
      "OWNS (20-F 2025, by floor area); a generic mast; never claimed to be the old phone plant",
      "NOKIA FACTORY · 2025 · CHENNAI · BASE STATIONS · RADIO CONTROLLERS, TRANSMISSION · 15,500 m² · LARGEST SITE NOKIA OWNS · "
      "NOKIA 20-F 2025 · BY FLOOR AREA"),
 87: ("6E: THE SELL-OFFS: 2F's tally stick (1ST · 1989-1996 · 9 BUSINESSES cut); its pencilled second notch cut violet on "
      "'Twice': 2ND · 2013-2014 · THE PHONES",
      "THE SELL-OFFS · 1ST · 1989-1996 · 9 BUSINESSES · 2ND · 2013-2014 · THE PHONES"),
 88: ("6E: WHAT TO TAKE FROM IT lit on 'take'; five lesson planks laid out pale",
      "WHAT TO TAKE FROM IT · FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"),
 89: ("6E: lesson plank 1 nailed down on 'First'", "1 · STRONG NUMBERS CAN MASK CHANGE · CHAPTER III: €7.58B PROFIT IN 2007"),
 90: ("6E: lesson plank 2 nailed down on 'Second'", "2 · PLATFORMS OUTLAST DEVICES · CHAPTER IV: SYMBIAN 52% TO 38%"),
 91: ("6E: lesson plank 3 nailed down on 'Third'", "3 · FEAR KEEPS BAD NEWS DOWN · CHAPTER IV: THE STUDY'S FINDING"),
 92: ("6E: lesson plank 4 nailed down on 'Fourth'", "4 · A FIRM IS MORE THAN ITS HIT · CHAPTER VI: NETWORKS, PATENTS, BELL LABS"),
 93: ("6E: lesson plank 5 nailed down on 'investors'", "5 · A BIG SHARE IS NO SHIELD · FOR INVESTORS · SEE CHAPTERS III-IV"),
 94: ("6E: 1A's ten phones, four lit on 'four' (4 IN 10 · Q4 2007); 4F's share-price bars, small: €1.33 on 'did not', −95% "
      "(violet) on 'protect'",
      "SHARE PRICE · HELSINKI · 4 IN 10 · PHONES · Q4 2007 · €28.60 · €1.33 · −95% · Q4 2007 HIGH → Q3 2012 LOW · PAST PRICES · "
      "NOT A FORECAST"),
 95: ("6F: HINDSIGHT lit; 4D's memo page returns (NOKIA · CEO'S MEMO TO STAFF · RECREATION · MEMO TEXT AS PUBLISHED BY "
      "ENGADGET · 8 FEB 2011); its hindsight sentence highlighted on its words",
      "HINDSIGHT · MANY CHOICES LOOKED REASONABLE THEN · NOKIA · CEO'S MEMO TO STAFF · RECREATION · ONLY THE MEMO'S OWN WORDS · "
      "MEMO TEXT AS PUBLISHED BY ENGADGET · 8 FEB 2011 · FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT AFFILIATED WITH NOKIA, "
      "HMD, MICROSOFT OR APPLE"),
 96: ("6F: the memo page's sentence highlighted to 'years behind'", "(the memo page)"),
 97: ("6F: SURVIVORSHIP BIAS: 24 small rafts on a patch of water, all but one sinking dark on 'one famous story'; the one left "
      "ringed violet on 'survivorship bias': ONE STORY TOLD · MANY NEVER TOLD · ILLUSTRATION",
      "SURVIVORSHIP BIAS · ONE STORY TOLD · MANY NEVER TOLD · ILLUSTRATION"),
 98: ("6F: PAST RESULTS · NO PREDICTION and NOT A RECOMMENDATION lit on their words; F.DISCLAIMER on two rows; the violet arrow "
      "out left; then the finale's turn onto U6 and the lift-off to the whole river",
      "PAST RESULTS · NO PREDICTION · NOT A RECOMMENDATION · FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT AFFILIATED WITH "
      "NOKIA, HMD, MICROSOFT OR APPLE · (U6) VI · WHAT WAS LEFT · NETWORKS · BELL LABS · 26,000+ PATENT FAMILIES · A COMPANY IS NOT "
      "ITS MOST FAMOUS PRODUCT"),
 99: ("FINALE: the whole river; 1A's two booms glow violet again; 2007 PROFIT · €7.58B on 'phone profit' and 2013 PRICE · €5.44B "
      "on 'whole price' above the world (the years the voice leaves out); the closing rows",
      "2007 PROFIT · €7.58B · 2013 PRICE · €5.44B · FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT AFFILIATED WITH NOKIA, HMD, "
      "MICROSOFT OR APPLE"),
 100: ("FINALE: a violet glint runs down the whole river from the rapids to the exit; 3A's 'THE PENNY' glows and is sprayed "
       "again, small; the end screen (the right 40 % plain forest edge)", "'THE PENNY'"),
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
        elif l["id"] in TYPED_ONLY:
            l["typed"] = TYPED_ONLY[l["id"]]
            n += 1
P.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print(f"wrote hero / typed of {n} lines -> {P}")
