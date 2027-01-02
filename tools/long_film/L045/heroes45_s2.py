"""Stage 2: hero / typed of lines 24-47 (chapters II-III) of films/L045_car_true_cost/script.json, as chapters/ch02.py and
ch03.py build them (stage 1's PLAN notes replaced). The typed strings are built from facts.py (the constants the chapters draw).
Asserts id / text / spoken / gap_after of ALL lines unchanged against the voiced copy (scratchpad/L045/script_voiced.json, or
tools/long_film/L045/script_voiced.json). Lines outside 24-47 are not touched.
Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L045_car_true_cost"""
import json
import pathlib
import sys

FILM = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L045_car_true_cost")
P = FILM / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L045/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
sys.path.insert(0, str(FILM))
import facts as F  # noqa: E402

J = " · ".join
PL = F.PART_LABEL
H = {
 24: ("2A (PER YEAR: II's own axis): the yearly tape measure ($0-$3,000) is pulled out; PER YEAR sprayed on 'year'; two rolls "
      "wait at $0 with $?,??? placeholders; the AAA receipt", J([F.S2A_HEAD, F.S2_UNIT] + list(F.S2_SRC_LINES))),
 25: ("2A: the blue insurance tape lands at $2,098 on 'two'; AAA's driver profile under it",
      J([PL["Insurance"], F.S2_FIG["Insurance"]] + list(F.S2A_INS_DEF))),
 26: ("2A: the yellow fuel tape lands at $2,598 on 'two' (17.32 cents a mile x 15,000, COMPUTED); a generic red fuel can; AAA's "
      "gas price on a receipt, the figure on 'four'", J([PL["Fuel"], F.S2_FIG["Fuel"], F.S2A_FUEL_DEF] + list(F.S2A_GAS_LINES))),
 27: ("2A: EIA's November average on a second dated receipt beside AAA's, the figure on 'three' (never 'AAA is wrong')",
      J(F.S2A_EIA_LINES)),
 28: ("2B: the green tape lands at $1,760 on 'one'; a stack of tires drops on 'tires'",
      J([F.S2B_HEAD, PL["Maintenance, repair, tires"], F.S2_FIG["Maintenance, repair, tires"], F.S2B_MAINT_DEF])),
 29: ("2B: the violet tape lands at $1,184 on 'one'", J([PL["Finance charges"], F.S2_FIG["Finance charges"], F.S2B_FIN_DEF])),
 30: ("2B: the teal tape lands at $802 on 'eight'; a BLANK plate-sized tag drops on 'License'",
      J([PL["Licence, registration, taxes"], F.S2_FIG["Licence, registration, taxes"], F.S2B_LRT_DEF])),
 31: ("2C (revealing move: pushed in on the bill): the five parts end to end (PART_ORDER); on 'block' a DASHED, UNNAMED block is "
      "drawn on, $4,422 on 'four'; five bills on a spike beside an EMPTY spike, ringed on 'no'",
      J([F.S2C_Q, F.S2_FIG["Depreciation"], F.S2C_NOBILL])),
 32: ("2C: the camera pulls back on 'Altogether'; AAA'S TOTAL $12,863 at the end of the tape on 'twelve' with its assumptions; "
      "$35 / DAY on 'thirty-five', 86 cents / MILE on 'eighty-six'; the tie to 1A; a colour key",
      J([F.S2C_HEAD, "AAA'S TOTAL", F.S2_TOTAL_FIG, F.AAA_ASSUME, F.S2_DAY, F.S2_MILE, F.S2_MONTH])),
 33: ("2D: eight rows true to scale from $0: seven categories (grey tape) and AAA's average (orange); $9,259 on 'nine', "
      "$16,449 on 'sixteen', the middle five as their tapes unroll",
      J([F.S2D_HEAD, f"{F.S2D_ROWS[0][0]} {F.usd(F.S2D_ROWS[0][1])}", f"{F.S2D_ROWS[-1][0]} {F.usd(F.S2D_ROWS[-1][1])}",
         F.S2D_AVG, F.AAA_ASSUME])),
 34: ("2E: three mileages on 2D's axis: $10,992 on 'ten', $12,863 (AAA'S BASE, orange), $14,799 on 'fourteen'; cost a mile; a "
      "generic car rolls along the bottom", J([F.S2E_HEAD] + [f"{a} {F.usd(b)} {c}" for a, b, c in F.S2E_ROWS] + [F.S2E_BASE])),
 35: ("2F: MEDIUM SEDANS ONLY; three generic cars roll in on 'Electric' / 'gas' / 'hybrid'; three stacked tapes (fuel first) "
      "unroll to fuel: $712.50 on 'seven', $2,215 on 'two', $1,436 after",
      J([F.S2F_HEAD, F.S2F_NOTE] + [f"{n} {F.S2F_FUEL[n.title()]}" for n, _p, _t in F.S2F_ROWS])),
 36: ("2F: the tapes unroll on to the totals: $13,662 on 'thirteen', $10,582 on 'ten', $10,204 on 'ten' (2nd)",
      J(F.S2F_TOTAL.values())),
 37: ("2F: the fuel tapes ringed on 'saving' (the gap, COMPUTED); the three dashed blocks glow on 'biggest' with their figures; "
      "NEXT and the arrow out LEFT", J([F.S2F_SAVING] + list(F.S2F_DEP.values()) + [F.S2F_NEXT])),
 38: ("3A: II's whole bill; the dashed block is filled charcoal and named on 'depreciation'; answer A: a new small tag + an "
      "orange tick; AAA's definition on 'gap'", J([F.S3A_HEAD, F.S3A_NAME] + list(F.S3A_A) + [F.S3A_DEF])),
 39: ("3A: $4,422 pings on 'four'; the block laid five times under itself, $22,110 on 'twenty-two' (2nd)",
      J([F.S2_FIG["Depreciation"], F.S3A_5Y] + F.S3A_5Y_SUB.split(" · "))),
 40: ("3A: 34% written on the block on 'third', ringed orange", J([F.S3A_PCT, F.S3A_PCT_SUB])),
 41: ("3A: a generic car with a manila trade-in tag tied to its mirror, lit on the words", J(F.S3A_TAG)),
 42: ("3B: KBB's table as separate rows on a percent tape measure (never a curve): NEW 100%, 84% unrolls on 'eighty-four'",
      J([F.S3B_HEAD, F.S3B_NOTE] + list(F.S3B_SRC_LINES) + [f"{a} {b}%" for a, b in F.S3B_ROWS[:2]])),
 43: ("3B: 72% on 'Seventy-two', 61% on 'sixty-one', 52% (year 4, no word) just before 45% on 'forty-five'",
      J(f"{a} {b}%" for a, b in F.S3B_ROWS[2:])),
 44: ("3C: iSeeCars: the last 41.8% of the 5-year-old car's tape peeled away on 'forty-one'; KBB's year-5 mark dashed on 'differ'; "
      "a generic car's tag ASKING PRICE on 'asking'",
      J([F.S3C_HEAD, F.S3C_LOST, F.S3C_KBB, F.S3C_TAG] + list(F.S3C_NOTE) + list(F.S3C_SRC_LINES))),
 45: ("3D: % lost in charcoal tape: 9.6% on 'nine', 63.1% on 'sixty-three' (no model names); the bracket",
      J([F.S3D_HEAD] + [f"{a} {b}" for (a, _v), b in zip(F.S3D_ROWS, F.S3D_FIG)] + [F.S3D_RANGE])),
 46: ("3E (revealing move): pushed in on three markers on one axis; on 'range' the camera pulls back as a hatched band unrolls "
      "9.6-63.1%", J([F.S3E_HEAD] + [m[2] for m in F.S3E_MARKS] + [F.S3E_MODELS, F.S3E_STRIP])),
 47: ("3F: 1A's white $773 tape on the monthly tape measure, 1B's tag B lit; NEXT and the arrow out RIGHT",
      J([F.A_HEAD, F.A_PAY_FIG, F.S3F_PAY_SRC, F.S3F_NEXT])),
}
doc = json.loads(P.read_text())
ref = json.loads(V.read_text())
rl = {l["id"]: l for t in ref["takes"] for l in t["lines"]}
n = 0
for t in doc["takes"]:
    for l in t["lines"]:
        r = rl[l["id"]]
        assert (l["id"], l["text"], l["spoken"], l["gap_after"]) == (r["id"], r["text"], r["spoken"], r["gap_after"]), l["id"]
        if l["id"] in H:
            l["hero"], l["typed"] = H[l["id"]]
            n += 1
assert n == 24
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print("heroes 24-47 written:", P)
