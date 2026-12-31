"""Stage 2: hero / typed of lines 24-51 (chapters II-III) of films/L040_amul/script.json, as chapters/ch02.py and ch03.py
build them (stage 1's PLAN notes replaced). Asserts id / text / spoken / gap_after of ALL lines unchanged against the voiced
copy (scratchpad/L040/script_voiced.json, or tools/long_film/L040/script_voiced.json). Lines outside 24-51 are not touched.
Quotes on RECREATION cards are described, not copied (make_beats flags a typed phrase that is also spoken).
Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L040_amul"""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L040_amul") / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L040/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
H = {
 24: ("2A: a generic government creamery drawn from above (ILLUSTRATION; its chimney smoking); the name chit VERGHESE KURIEN lights on 'Kurien' (role and dates only, no portrait)",
      "A GOVERNMENT CREAMERY · ANAND · ILLUSTRATION · A GENERIC CREAMERY · VERGHESE KURIEN · ENGINEER · ANAND FROM 13 MAY 1949 · ROLE AND DATES ONLY · AMUL DAIRY · KAIRA UNION"),
 25: ("2A: a lime footpath runs from the creamery to the KAIRA UNION's tin sign on 'stayed'; the role chit lights on 'manager'",
      "THE KAIRA UNION · MANAGER FROM APR 1950 · LATER GENERAL MANAGER"),
 26: ("2B: arrives pushed in on the buffalo (three drawn from above) and one summer row of cans; the buffalo lights on 'buffalo'",
      "THE BUFFALO · ROWS SHOW THE RATIO, NOT LITRES · SUMMER · WINTER"),
 27: ("2B: on 'two' ten winter cans (2.5 rows) arrive and the camera pulls back (the reveal) as ×2.5 lands",
      "×2.5 · WINTER YIELD VS SUMMER · AMUL DAIRY · HISTORY PAGE"),
 28: ("2B: BY 1953 on 'fifty-three'; the no-market chit on 'nowhere'; the winter pile overflows on 'extra' (1F's spill)",
      "BY 1953 · NO REGULAR MARKET · FOR THE WINTER SURPLUS · AMUL DAIRY · HISTORY PAGE"),
 29: ("2C: a fresh can sours on 'spoils'; a sack of powder and a butter block pop in on their words; KEEPS on 'keep'",
      "SPOILS · KEEPS"),
 30: ("2C: Amul Dairy's words on buffalo milk on a RECREATION card, marked on 'fat' and 'unsuitable'",
      "AMUL DAIRY · H. M. DALAYA PAGE · [Amul Dairy's words on buffalo milk] · RECREATION · REAL WORDS"),
 31: ("2C: the Dalaya chit lights on his name (role and dates only); his team's hand prints on 'team'; the sketched spray-dryer (ILLUSTRATION) mists on 'found'",
      "name chit: H. M. DALAYA · DAIRY TECHNOLOGIST · 1921–2004 · ROLE AND DATES ONLY · AMUL DAIRY · SPRAY-DRYER · MILK IN · HOT AIR · POWDER OUT · ILLUSTRATION · GENERIC"),
 32: ("2D: three crates open on 'UNICEF', 'Zealand', 'F A O'; a plant plan is painted on in lime; ₹50 LAKH lands on 'fifty'",
      "OUTSIDE HELP · UNICEF · NEW ZEALAND · COLOMBO PLAN · FAO · TECHNICAL AID · ILLUSTRATION · NOT THE REAL PLAN · ₹50 LAKH · POWDER + BUTTER PLANT · AMUL DAIRY · HISTORY PAGE"),
 33: ("2D: MON 31 OCT 1955 on 'thirty-first', stamped COMPLETED; a sack and a butter block pop in on 'powder' / 'butter'",
      "MON 31 OCT 1955 · COMPLETED"),
 34: ("2D: the AMUL SAYS chit lights on 'Amool' (its own claim, attributed)",
      "AMUL SAYS · A WORLD FIRST · FOR BUFFALO-MILK PRODUCTS · ITS OWN CLAIM · AMUL DAIRY · HISTORY PAGE"),
 35: ("2E: the winter pile empties can by can into a spray-dryer (drawn from above; the cans come back upside down to dry) and sacks pop out; the spilt milk dries up; twelve month chits turn on 'all'",
      "THE WINTER SURPLUS · MILK ACCEPTED · YEAR-ROUND · PRICES · STEADIER · AMUL DAIRY · LEADERSHIP PAGES · J F M A M J J A S O N D"),
 36: ("2E: AMUL painted in lime as a word on 'Amul' (never the logo); its Sanskrit root on 'amulya'",
      "AMUL · 'AMULYA' (SANSKRIT) = PRICELESS · AMUL DAIRY · HISTORY PAGE"),
 37: ("2F: Kurien's 2004 line on a RECREATION card, marked on 'surplus' and 'powerful'; SNF explained on 'solids'",
      "V. KURIEN · WORLD BANK CASE STUDY · MAY 2004 · [his words on the SNF surplus] · RECREATION · REAL WORDS · SNF = SOLIDS-NOT-FAT"),
 38: ("2F: ANSWER A: a NEW sealed can A is cut open on 'worked' and ringed (1B's three stay sealed); the dryer dims on 'dryer'; NEXT and the neel arrow out LEFT; then the turn: U2, across the cart track to J3",
      "A · SURPLUS MILK · DRIED INTO POWDER · ANSWERED IN II · NEXT: III · THE ANAND PATTERN · (U2) CLOSED II · THE WINTER FLOOD / WINTER MILK TURNED INTO POWDER / ANSWER A: A DRYER FOR BUFFALO MILK"),
 39: ("3A: the village society's counter, tin sign and collection can; the heading lights on 'owned'",
      "TIER 1 · A VILLAGE SOCIETY · SOCIETY"),
 40: ("3A: a member's passbook opens on 'share' (1 SHARE, stamped PAID); a member's can slides in and milk flows to the counter on 'pours'; DAILY on 'every'",
      "MEMBER'S · PASSBOOK · MEMBER · 1 SHARE · PAID · MEMBERSHIP · BUY 1 SHARE · SELL MILK ONLY TO THE SOCIETY · NDDB · THE ANAND PATTERN · DAILY"),
 41: ("3B: the fat-test bottle glints on 'tested'; the payment slip lights on 'fat'",
      "PAY · BONUS · VOTE · PAYMENT SLIP · PAID ON FAT % + SNF % · SNF = SOLIDS-NOT-FAT · NDDB · THE ANAND PATTERN"),
 42: ("3B: three members (3, 2, 1 cans: an illustration) get bonus coins in proportion on 'bonus'",
      "YEAR-END BONUS · SHARED BY LITRES POURED · ILLUSTRATION · 3 MEMBERS"),
 43: ("3B: OPEN TO ALL on 'open'; each member drops ONE slip into a tin ballot box on 'One member'; ONE VOTE EACH on 'vote'",
      "OPEN TO ALL · REGARDLESS OF CASTE, CREED OR COMMUNITY · AMUL DAIRY · LEADERSHIP PAGES · ONE VOTE EACH · WHATEVER THEY POUR"),
 44: ("3C: the societies -> the DISTRICT UNION (a tank, feed) on 'district'; milk flows on 'buys'; the services on 'processes'",
      "MILK OUT · MONEY BACK · SOCIETY · SOCIETIES · DISTRICT UNION · OWNED BY THE SOCIETIES · PROCESSING · FEED · VET CARE · BREEDING · MILK · NDDB · THE ANAND PATTERN"),
 45: ("3C: the STATE FEDERATION (a depot) on 'federation', milk flows on to it; brass coins flow back on 'sells'; ONE BRAND on 'brand'",
      "STATE FEDERATION · OWNED BY THE UNIONS · ONE BRAND · MONEY"),
 46: ("3D: PROFESSIONALS on 'Professionals', ACCOUNTABLE on 'answerable', THE BOARD on 'boards', the members' hand prints on 'farmers'",
      "WHO HIRES WHOM · MEMBERS · THE BOARD · ELECTED BY MEMBERS · PROFESSIONALS · HIRED BY THE BOARD · ACCOUNTABLE TO ELECTED LEADERS · NDDB · THE ANAND PATTERN"),
 47: ("3D: Kurien's 1964 words appear on their RECREATION card on 'Kurien' (grey rows before), marked on 'hire' and 'fire'",
      "V. KURIEN · RECALLING 1964 · [his words, shown when spoken] · RECREATION · REAL WORDS"),
 48: ("3D: his 2004 words on Anand and Bombay appear on 'rule', marked on 'Bombay'; ANSWER B, PART 1: a NEW sealed can B is cut open on 'market' and ringed",
      "V. KURIEN · MAY 2004 · [his words on Anand and Bombay] · RECREATION · REAL WORDS · V. KURIEN · WORLD BANK CASE STUDY · MAY 2004 · B · PART 1 OF 2 · OWNERS: THE FARMERS · WHERE THE RUPEES GO: SEE V"),
 49: ("3E: arrives low and close on the base and rises (the reveal) as the pyramid is built tier by tier: 36 LAKH on 'thirty-six', ≈ 18,600 on 'eighteen', 18 on 'eighteen unions', 1 on 'one federation'",
      "FOUR TIERS · TODAY · AREAS NOT TO SCALE · 36 LAKH · FARMERS · FY2025-26 · GCMMF · 5 APR 2026 · ≈ 18,600 · VILLAGE SOCIETIES · AMUL.COM · READ 31 DEC 2026 · 18 · DISTRICT UNIONS · 1 · FEDERATION · GCMMF · ONE BRAND"),
 50: ("3E: ≈ 194 FARMERS on 'ninety-four', ≈ 1,700 L A DAY on 'seventeen', 6.8 cans on the unit on 'litres' (AVERAGES · COMPUTED)",
      "THE AVERAGE SOCIETY · ≈ 194 FARMERS · ≈ 1,700 L A DAY · = 6.8 CANS · 1 CAN = 250 LITRES · AVERAGES · COMPUTED · 36 LAKH ÷ 18,600 · 3.1 CRORE L ÷ 18,600"),
 51: ("3F: the pattern's stamp is pressed across the clay from 'whole' (copies); NEXT on 'country'; the neel arrow out RIGHT; then the turn: U3, across the cart track to J4",
      "THE ANAND PATTERN · ILLUSTRATION · COPIES · NEXT: IV · OPERATION FLOOD · (U3) CLOSED III · THE ANAND PATTERN / SOCIETY · UNION · FEDERATION / FARMERS OWN EVERY STEP"),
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
assert n == len(H) == 28 and len(rl) == 95
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed written for lines 24-51:", n)
