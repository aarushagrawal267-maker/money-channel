"""Stage 4: hero / typed of lines 81-97 (chapter VI and the finale) of films/L039_rupee_vs_dollar/script.json, as chapters/ch06.py
and chapters/finale.py build them (stage 1's PLAN notes replaced). Asserts id / text / spoken / gap_after of ALL lines unchanged
against the voiced copy (scratchpad/L039/script_voiced.json, or tools/long_film/L039/script_voiced.json). Lines outside 81-97 are
not touched. Quotes on typed RECREATION sheets are described, not copied (make_beats flags a typed phrase that is also spoken).
Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L039_rupee_vs_dollar"""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L039_rupee_vs_dollar") / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L039/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
RAIL = "(the rail) 1 BUDGET THE ₹ COST / PLUS A BUFFER · 2 A LOW IS NEWS / NOT A PREDICTION · 3 WATCH THE CAUSES / NOT DAILY MOVES · 4 RBI DAMPS SPEED / NO TARGET LEVEL"
H = {
 81: ("6A: the two fast slides on ONE coin size (₹0-₹100): the 2013 row fills to 55.52 on 'taper' and steps to 68.36 on 'tantrum' (98 DAYS, RBI reference rate); the 2026 row fills to 89.98 on 'twenty' and steps to 96.84 on 'twenty-six' (the exact weakest-reference-rate label, FBIL; never 'record')",
      "WHEN IT FALLS FAST · ONE COIN = ₹1 · ONE SCALE FOR BOTH ROWS · ₹0 … ₹100 · 2013 · 22 MAY · ₹55.52 · RBI REFERENCE RATE · ₹68.36 · 28 AUG 2013 · 98 DAYS · 2026 · 1 JAN · ₹89.98 · FBIL REFERENCE RATE · ₹96.84 · WEAKEST REFERENCE RATE OF 2026 (TO 23 DEC): ₹96.84 · 20 MAY · FBIL"),
 82: ("6A: the RBI's own words of 4 Dec 2026 (para 17) typed on a RECREATION sheet on 'says', marked on 'absorbers' and 'amplifiers'; P01 the RBI, Mumbai",
      "RBI · 4 DEC 2026 · GOVERNOR'S STATEMENT · PARA 17 · [its words, para 17: exchange-rate adjustments as absorbers or amplifiers, depending on the scale of movement] · RECREATION · THE RBI, MUMBAI / PHOTO: DESIBOY101 / CC BY 4.0 · SEP 2024"),
 83: ("6B: HABITS, NOT PREDICTIONS on 'four'; the honesty line printed on the cotton on 'forecasts'; the rail of the four habits laid out (numbered, pale)",
      "HABITS, NOT PREDICTIONS · FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT A FORECAST · " + RAIL),
 84: ("6B: habit 1 lit on 'One'; PAID IN DOLLARS: DEGREE / TRIP / LOAN ABROAD on their words; a $ weight on 'dollars', the arrow on 'plan', a ₹ weight on 'rupees'; a tufted cushion slides into its dashed place on 'cushion' (BUFFER)",
      "PAID IN DOLLARS: · DEGREE · TRIP · LOAN ABROAD · $ · ₹ · BUFFER · (rail) 1 BUDGET THE ₹ COST / PLUS A BUFFER"),
 85: ("6B: the same $50,000 (ILLUSTRATION) in 2013: two price tags on the suitcase, ≈ ₹27.8 LAKH on 'twenty-seven' and ≈ ₹34.2 LAKH on 'thirty-four' (RBI reference rates, COMPUTED); the gap + ≈ ₹6.4 LAKH IN 98 DAYS on 'ninety-eight'",
      "ONE SUM, TWO DATES / $50,000 · ILLUSTRATION / COMPUTED AT RBI RATES · ≈ ₹27.8 LAKH / 22 MAY 2013 / ₹55.52 · RBI · ≈ ₹34.2 LAKH / 28 AUG 2013 / ₹68.36 · RBI · + ≈ ₹6.4 LAKH / IN 98 DAYS · COMPUTED"),
 86: ("6C: habit 2 lit on 'Two'; AFTER THE LOW; the 2026 row on the ₹0-₹100 rule from 1 JAN ₹89.98 (FBIL); the labels laid out pale ('?' figures)",
      "AFTER THE LOW · RUPEES FOR $1 · FBIL REFERENCE RATE · ONE COIN = ₹1 · ₹0 … ₹100 · 1 JAN · ₹89.98 · FBIL · (rail) 2 A LOW IS NEWS / NOT A PREDICTION"),
 87: ("6C: the row steps to 96.84 on 'ninety-seven' (₹96.84 · 20 MAY 2026, the exact weakest-reference-rate label) and back to 92.91 on 'ninety-two' (₹92.91 · 23 DEC 2026: the dated label replaced at once; the latest-rate label); the removed coins outlined",
      "₹96.84 · 20 MAY 2026 · FBIL -> ₹92.91 · 23 DEC 2026 · FBIL · WEAKEST REFERENCE RATE OF 2026 (TO 23 DEC): / ₹96.84 · 20 MAY · FBIL · THE LATEST RATE IN THIS FILM: / ₹92.91 PER DOLLAR · 23 DEC 2026 · FBIL REFERENCE RATE · THE SAME ROW · 217 DAYS LATER · COMPUTED"),
 88: ("6D: habit 3 lit on 'Three'; THE DRIVERS, DATED: five objects on one row, the group labels lit on 'inflation' / 'oil' / 'interest'; the oil drum glints and $93.3 lands on 'oil' (Nov 2026 average, PPAC via RBI 4 Dec 2026)",
      "THE DRIVERS, DATED · ONE SCALE FOR ALL FOUR: 0–10% A YEAR · INFLATION · NOV 2026 · INDIA · US · OIL · NOV 2026 AVERAGE · $93.3 · A BARREL / INDIAN CRUDE BASKET / PPAC VIA RBI / 4 DEC 2026 · RATES · AS OF DEC 2026 · US FED · RBI REPO · (rail) 3 WATCH THE CAUSES / NOT DAILY MOVES"),
 89: ("6D: the two inflation dials (0-10 %): INDIA 6.17% on 'six' (CPI · MoSPI, PROVISIONAL), US ≈ 3.7% on 'three' (BLS CPI-U via FRED, COMPUTED)",
      "6.17% · CPI · MoSPI / PROVISIONAL · ≈ 3.7% · BLS CPI-U VIA FRED / COMPUTED · CONSUMER PRICES OVER 12 MONTHS"),
 90: ("6D: the two rate dials: US FED 4.00–4.25% on 'quarter' (target range from 10 Dec 2026), RBI REPO 6.00% on 'six' (from 4 Dec 2026); the group label AS OF DEC 2026",
      "4.00–4.25% · TARGET RANGE / FROM 10 DEC 2026 · 6.00% · FROM 4 DEC 2026 / RBI"),
 91: ("6E: habit 4 lit on 'Four'; SPEED, NOT LEVEL; 4F's chart recorder again: the damper engages on 'smooths' and the trace calms; ledger B (4C) seen again, open, its pencil answer ringed on 'says' (its own words, in IV)",
      "SPEED, NOT LEVEL · ILLUSTRATION · NOT DATA · HOW FAST: RBI SMOOTHING · A BRAKE, NOT A WALL · WHERE IT SITS: MARKET FORCES · B · hold the line? / 1 · no level, no band / 2 · damps fast swings · ITS OWN WORDS, IN IV / RBI / 5 JUN 2026 · GOVERNOR'S STATEMENT · (rail) 4 RBI DAMPS SPEED / NO TARGET LEVEL"),
 92: ("6F: THE THREE LEDGERS, OPEN: ledger A pings on 'falling' and is untied and opened on 'Mostly' (1C's A opens too); in pencil: the long climb, prices (on 'prices'), oil and flows (on 'oil')",
      "THE THREE LEDGERS, OPEN · A · the long climb / prices: the trend / oil, flows: swings · OPENED IN III · WHERE THE RATE GOES NEXT: (pale)"),
 93: ("6F: ledger B pings on 'stop' and opens on 'slows' (1C's B too); in pencil: hold the line? no level promised, it damps the speed (on 'design')",
      "B · hold the line? / no level promised / it damps the speed · OPENED IN IV"),
 94: ("6F: ledger C pings on 'bad' and opens on 'Not' (1C's C too); in pencil: weaker = worse? not on its own (on 'itself'), fast falls hurt (on 'Speed')",
      "C · weaker = worse? / not on its own / fast falls hurt · OPENED IN V"),
 95: ("6F: WHERE THE RATE GOES NEXT: on 'None', NOT SHOWN HERE on 'next'; a stamp FOR EDUCATION ONLY / NO ADVICE · NO FORECAST on 'advice'; the arrow out LEFT; then the turn onto U6 (its payoff engraved) and the lift-off to the whole room",
      "WHERE THE RATE GOES NEXT: · NOT SHOWN HERE · FOR EDUCATION ONLY / NO ADVICE · NO FORECAST · (U6) CLOSED VI · WHAT YOU CAN TAKE / BUDGET IN ₹ · KEEP A BUFFER · WATCH THE CAUSES / HABITS, NOT FORECASTS"),
 96: ("FINALE: the whole room (6-54 % across; the right 40 % dark for the end screen); 1A's two coin rows glow and are ringed: the 1947-48 row and 79 YEARS on 'Seventy-nine', the 23 Dec 2026 row and ×28 on 'twenty-eight'; the closing rows under the room",
      "79 YEARS · ×28 · FOR EDUCATION ONLY · NOT FINANCIAL ADVICE / NOT A FORECAST · ALL ₹ FIGURES NOMINAL"),
 97: ("FINALE: the market years as two rods from ₹0 (1993 = ₹31 pale): the actual rate (New York calendar averages) draws on to ≈ ₹87 on 'climb', the price-gap path to ≈ ₹105 on 'gap' (2025; COMPUTED: close, the rupee fell a little less); never past 2025",
      "1993 = ₹31 · COMPUTED · PRICE-GAP PATH · ≈ ₹105 · ACTUAL (NEW YORK) · ≈ ₹87"),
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
assert n == len(H) == 17 and len(rl) == 97
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed written for lines 81-97:", n)
