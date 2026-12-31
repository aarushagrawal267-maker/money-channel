"""Stage 4: hero / typed of lines 87-110 (chapter VI and the finale) of films/L037_retirement_number/script.json, as chapters/ch06.py
and finale.py build them (stage 1's PLAN notes replaced). Asserts id / text / spoken / gap_after of ALL lines unchanged
against the voiced copy (scratchpad/L037/script_voiced.json, or tools/long_film/L037/script_voiced.json). Lines outside
87-110 are not touched. Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L037_retirement_number"""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L037_retirement_number") / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L037/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
H = {
 87: ("6A: THREE LEVERS lit on 'Three'; OPEN QUESTION C answered: a new lying glass C stands up on 'matter', ringed; the card QUESTION C lights",
      "THREE LEVERS · 1 FLEXIBILITY · 2 OTHER INCOME · 3 GUARANTEED INCOME · QUESTION C · THREE LEVERS THAT COUNT · FOR MORE THAN 25× OR 33× · ANSWERED: LEVERS 1, 2 AND 3"),
 88: ("6A: LEVER 1 (a brass signal-box lever) is pulled over on 'flexibility'", "LEVER 1 · FLEXIBILITY"),
 89: ("6A: Bengen's 1929 retiree: A 5% CUT IN 1930 lands on 'five'; two lying tubes fill to 100 on 'early', the cut one on to 120: 20% MORE WEALTH BY 1949 on 'twenty'",
      "BENGEN · OCT 1994 · 1929 RETIREE · A 5% CUT IN 1930 · NO CUT · 5% CUT · 20% MORE WEALTH BY 1949 · WEALTH IN 1949 · NO CUT = 100"),
 90: ("6A: Morningstar (Dec 2025): STEADY 3.9% and FLEXIBLE METHODS UP TO 5.7% on one 0-6% scale; 5.7% lands on 'seven'",
      "MORNINGSTAR · PUBLISHED DEC 2025 · STEADY, INFLATION-ADJUSTED: 3.9% · FLEXIBLE METHODS: UP TO 5.7% · 0 · 2% · 4% · 6%"),
 91: ("6A: TRADE-OFF: YEARLY SPENDING MOVES on 'trade-off'; eight glasses' sand rises on 'rises' and falls on 'falls'",
      "TRADE-OFF: · YEARLY SPENDING MOVES · ILLUSTRATION · NOT DATA"),
 92: ("6A: Bengen's sentence on a RECREATION page in the card's place; 'markets' line highlighted on 'markets', 'controls completely: his spending' on 'controls'",
      "W. BENGEN · OCT 1994 · RECREATION · HIS WORDS (the page quotes: ...it does not depend on the fickle performance of markets, but on factors the client controls completely: his spending.)"),
 93: ("6B: LEVER 2 is pulled over on 'other'; two rows of 25 glasses (₹ on a ledge, $ on the shelf)",
      "LEVER 2 · OTHER INCOME · COMPUTED AT A 4% START · 1 GLASS = 1 YEAR'S SPENDING · $ AND ₹ ARE SEPARATE EXAMPLES · ₹ EXAMPLE · 25 GLASSES OF ₹6 LAKH = ₹1.5 CRORE · $ EXAMPLE · 25 GLASSES OF $40,000 = $1,000,000"),
 94: ("6B: + ₹1 LAKH / YEAR on 'lakh'; on 'twenty-five' about 4.2 glasses lift off to dashed outlines: ₹25 LAKH LESS POT",
      "+ ₹1 LAKH / YEAR · WORK · RENT · PENSION · ₹25 LAKH LESS POT · ≈ 4.2 GLASSES FEWER · COMPUTED"),
 95: ("6B: + $10,000 / YEAR on 'ten'; on 'quarter' 6¼ glasses go: $250,000 LESS", "+ $10,000 / YEAR · $250,000 LESS · 6¼ GLASSES FEWER · COMPUTED"),
 96: ("6C: LEVER 3 is pulled over on 'guaranteed'; a brass rail pours a gold share into twelve yearly tubes; PENSION / ANNUITY lit on their words",
      "LEVER 3 · GUARANTEED INCOME · CONCEPTS ONLY · NO PRODUCT, INSURER OR SCHEME SHOWN · PENSION · ANNUITY · EACH TUBE: ONE YEAR'S SPENDING · GOLD: THE GUARANTEED SHARE · ILLUSTRATION · PRICES +3% A YEAR (AS IN V) · NO FIGURES"),
 97: ("6C: on 'rises' the gold shares rise in step with the tubes (a yearly raise that keeps pace)",
      "SOCIAL SECURITY (US) · A YEARLY COST-OF-LIVING RAISE · MORNINGSTAR · 3 DEC 2025"),
 98: ("6C: EACH LEVER: A LOWER NUMBER OR A SAFER ONE lands on 'lowers'", "EACH LEVER: A LOWER NUMBER OR A SAFER ONE"),
 99: ("6D: WHAT TO TAKE AWAY lit on 'take'; four numbered brass discs, the lessons laid out", "WHAT TO TAKE AWAY · GENERAL LESSONS FROM THIS FILM · NOT PERSONAL ADVICE"),
 100: ("6D 1: one big glass lit on 'spending'; 25 small glasses light on 'multiple'", "1 · ONE YEAR'S SPENDING · × A MULTIPLE · ×"),
 101: ("6D 2: 1C's notched ruler of 51 start years lights on 'history'", "2 · 25×: A FIRST ESTIMATE · BUILT ON US HISTORY · 1926 · 1976 · BENGEN · 51 START YEARS"),
 102: ("6D 3: three brass tags polished on 'years', 'inflation', 'fees'", "3 · CHECK: · YEARS · INFLATION · FEES"),
 103: ("6D 4: 5A's thermometer rises to ≈ 6.1% on 'inflation'; SAFER: START LOWER OR FLEX on 'lower'",
       "4 · INDIA: HIGHER INFLATION, · A LONG TAIL · ≈ 6.1% · 4% · 8% · SAFER: START LOWER OR FLEX · RESEARCHERS: 3–3.5%"),
 104: ("6E: START EARLY lit on 'early'; two rows of glasses fill, the earlier start fills more (schematic)",
       "START EARLY · MORE YEARS TO FILL THE GLASSES · SCHEMATIC · NO FIGURES · EARLIER START · LATER START"),
 105: ("6E: REVIEW YEARLY lit on 'again'; five glasses ringed one a year on 'every year'", "REVIEW YEARLY · SPENDING · POT · ASSUMPTIONS · YEAR · 1 · 2 · 3 · 4 · 5"),
 106: ("6E: THE LIMITS on 'limits'; past tubes to a dashed TODAY line on 'past'; dashed tubes' '?' on 'future'; a siphon drains the fee tube on 'taxes'",
       "THE LIMITS · PAST DATA · US HISTORY · UNKNOWN FUTURE · TAXES · FEES · HEALTH COSTS · 1% FEES: 3.9% TO 3.4% · MORNINGSTAR · DEC 2025 · TODAY · ?"),
 107: ("6F: A STARTING POINT, on 'rule' / NOT PERSONAL ADVICE on 'advice' over 1A's two rows; the gold arrow out LEFT; then the turn onto U6",
       "A STARTING POINT, · NOT PERSONAL ADVICE · FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · PAST RESULTS DON'T GUARANTEE FUTURE RETURNS · 25× · 33⅓×"),
 108: ("finale: the lift-off to the whole wall in line 107's gap; 1A's two rows glow gold on 'Twenty-five' / 'thirty-three'; the closing rows appear",
       "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · PAST RESULTS DON'T GUARANTEE FUTURE RETURNS"),
 109: ("finale: three glints: 5A's thermometers on 'inflation', 5D's tokens on 'time', 6A's lever on 'flexibility'", ""),
 110: ("finale: one glass glints on 'spend' (6D's big glass: one year's spending); the end screen: the right 40 % stays dark", ""),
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
assert n == len(H) == 24 and len(rl) == 110
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed written for lines 87-110:", n)
