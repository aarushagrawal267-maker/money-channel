"""Stage 4: hero / typed of lines 78-95 (chapter VI and the finale) of films/L040_amul/script.json, as chapters/ch06.py and
chapters/finale.py build them (stage 1's PLAN notes replaced). Asserts id / text / spoken / gap_after of ALL lines unchanged
against the voiced copy (scratchpad/L040/script_voiced.json, or tools/long_film/L040/script_voiced.json). Lines outside
78-95 are not touched. Quotes on RECREATION cards are described, not copied (make_beats flags a typed phrase that is also
spoken). Writes atomically (a render worker may read script.json).
Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L040_amul"""
import json, os, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L040_amul") / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L040/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
H = {
 78: ("6A: 1C's chain recalled pale (1945: villages, contractor, middleman, Polson) and struck through on 'owned'; the farmers' own route draws on below it, a hand print at every step; the dairy, brand and market steps light on their words",
      "WHY IT WORKED · 1945 · 1C · VILLAGES · CONTRACTOR · MIDDLEMAN · POLSON · PRIVATE BUYERS IN BETWEEN · THE FARMERS' OWN ROUTE · SOCIETY · UNION DAIRY · BRAND · MARKET · EVERY STEP OWNED BY THE FARMERS · NDDB · THE ANAND PATTERN"),
 79: ("6A: three objects from II-IV light on their words: the dryer on 'technology', the federation's depot on 'unions', the ballot box on 'managers'",
      "THE DRYER · FOR BUFFALO MILK · 1955 · ONE SELLER · UNIONS MARKET JOINTLY · AN ELECTED BOARD · IT HIRES THE MANAGERS"),
 80: ("6B: OUTSIDE MONEY · TWICE: 2D's three aid crates open again on 'powder'; 4C's gift sacks and drums light on 'Operation'",
      "OUTSIDE MONEY · TWICE · 1955 · POWDER + BUTTER PLANT · UNICEF · NEW ZEALAND · FAO · AMUL DAIRY · HISTORY PAGE · 1970–1996 · OPERATION FLOOD · EEC GIFT VIA THE WFP · WORLD BANK LOANS · NDDB · OPERATION FLOOD · WORLD BANK OED · 1998"),
 81: ("6B: a low lime-washed wall around a little yard of cans (A PROTECTED MARKET, an ILLUSTRATION) edges neel on 'sheltered'; Sudha Narayanan's own words on a RECREATION card (2 Dec 2019) appear on 'Narayanan'",
      "A PROTECTED MARKET · INDIAN DAIRY · ILLUSTRATION · S. NARAYANAN · ECONOMIST · THE INDIA FORUM · 2 DEC 2019 · [her words on Indian dairy's context] · RECREATION · REAL WORDS"),
 82: ("6C: six prints of the pattern (copies); three wash out on 'everywhere'; the World Bank review's STATE INTERFERENCE on 'interference'; critics' POLITICS · CULTURE · CASTE on 'caste'; ANSWER C: a NEW sealed can C cut open on 'caste' and ringed",
      "NOT EVERYWHERE · ILLUSTRATION · COPIES · WORLD BANK OED · 1998 · STATE INTERFERENCE · IN APPOINTMENTS, STAFFING, PRICES · CRITICS · AS S. NARAYANAN REPORTS · 2019 · POLITICS · CULTURE · CASTE · C · ANSWERED · STATE INTERFERENCE · LOCAL POLITICS · CASTE"),
 83: ("6C: her words on a RECREATION card appear on 'writes', marked on 'burden'",
      "S. NARAYANAN · THE INDIA FORUM · 2 DEC 2019 · [her words on women's work] · RECREATION · REAL WORDS"),
 84: ("6C: the observers' words she cites on a second RECREATION card appear on 'Observers', marked on 'multinationals'",
      "CITED BY S. NARAYANAN · 2 DEC 2019 · [the observers' charge] · RECREATION · REAL WORDS"),
 85: ("6D: the federation's board as 12 union plaques; NO-CONFIDENCE MOVE BY MOST OF THEM on 'majority'; V. KURIEN · GCMMF CHAIRMAN 1973–2006 on 'Kurien'; RESIGNED · 20 MAR 2006 stamped on 'resigned'",
      "THE BOARD · 2006 · GCMMF BOARD · 12 UNION CHAIRMEN · NO-CONFIDENCE MOVE BY MOST OF THEM · V. KURIEN · GCMMF CHAIRMAN · 1973–2006 · ROLE AND DATES ONLY · RESIGNED · 20 MAR 2006 · UNI · 20 MAR 2006 · ACCEPTED 24 MAR 2006"),
 86: ("6D: COSTS · DEC 2026: two bars on one axis from 0 %; the fat price bar grows and +2.3% lands on 'two point'",
      "COSTS · DEC 2026 · AS REPORTED · DESHGUJARAT · 2 DEC 2026 · FAT PRICE · PER KG · ₹875 TO ₹895 · +2.3% · 0% 4% 8% 12% · RISE IN ONE MONTH · ONE AXIS FROM 0"),
 87: ("6D: the feed bar grows and +11.6% lands on 'eleven'; ONE UNION, ONE MONTH",
      "FEED · 70 KG BAG · ₹1,720 TO ₹1,920 · +11.6% · ONE UNION · ONE MONTH · AMUL DAIRY (KAIRA UNION) · FROM 1 DEC 2026"),
 88: ("6E: Kurien's own 1987 caution on a big RECREATION card, its words appearing on 'Operation', marked on 'not' and 'poverty'; HIS OWN CAUTION (role and dates); 4C's gift beside it",
      "V. KURIEN · 1987 · QUOTED IN HIS MAY 2004 CASE STUDY · [his words on what Operation Flood is not] · RECREATION · REAL WORDS · HIS OWN CAUTION · V. KURIEN · NDDB CHAIRMAN 1965–1998 · ROLE AND DATES ONLY · OPERATION FLOOD · 1970–1996"),
 89: ("6F: FOUR LESSONS lights on 'lessons'; four numbered objects laid out dim; the honesty lines printed in the world",
      "FOUR LESSONS · GENERAL LESSONS · NOT ADVICE · 1 · 2 · 3 · 4 · A CLAIM · MARKET · FOR EDUCATION ONLY · AMUL IS A CO-OPERATIVE, NOT A LISTED COMPANY"),
 90: ("6F: lesson 1: a milk route draws on from a can to a market sign, its numeral lit",
      "OWN THE ROUTE · FARM TO CUSTOMER"),
 91: ("6F: lesson 2: six small cans pour into one big can",
      "POOL TO BARGAIN · MANY CANS, ONE SELLER"),
 92: ("6F: lesson 3: a dryer starts (the bottleneck fixed)",
      "FIX THE BOTTLENECK · LIKE THE 1955 DRYER"),
 93: ("6F: lesson 4: the claim chit is stamped SOURCED · DATED; the neel arrow out LEFT on 'date'; then the turn onto U6 and the lift-off to the whole yard",
      "CHECK SOURCE AND DATE · EVERY FIGURE DATED · SOURCED · DATED · (U6) CLOSED VI · WHY IT WORKED / OWNERSHIP · A DRYER · ONE SELLER / AND ITS LIMITS, EACH DATED"),
 94: ("FINALE: the whole yard (right 40 % the plain dark: the end screen); 1A's one can (the 1948 day) ringed and glinting; a drawn can beside 1948 · 2 VILLAGE SOCIETIES lands on 'two'; the closing rows under the yard",
      "1948 · 2 VILLAGE SOCIETIES · FOR EDUCATION ONLY · AMUL IS A CO-OPERATIVE, NOT A LISTED COMPANY · ALL ₹ FIGURES NOMINAL UNLESS MARKED COMPUTED"),
 95: ("FINALE: TODAY · ≈ 18,600 village societies (AMUL.COM · READ 31 DEC 2026) lands on 'eighteen'; on 'three' 1A's pools glow neel and 3.1 CRORE L A DAY = 12.4 POOLS (FY2025-26 · GCMMF · 5 APR 2026) lands under the yard",
      "TODAY · ≈ 18 600 · VILLAGE SOCIETIES · AMUL.COM · READ 31 DEC 2026 · 3.1 CRORE · L A DAY = 12.4 POOLS · FY2025-26 · GCMMF · 5 APR 2026"),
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
assert n == len(H) == 18 and len(rl) == 95
tmp = P.with_suffix(".json.tmp")
json.dump(doc, open(tmp, "w"), indent=1, ensure_ascii=False)
os.replace(tmp, P)
print("hero / typed written for lines 78-95:", n)
