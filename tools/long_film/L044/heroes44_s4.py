"""Stage 4: hero / typed of lines 76-94 (chapter VI and the finale) of films/L044_nirma/script.json, as chapters/ch06.py and
finale.py build them (stage 1's PLAN notes replaced). The typed strings are built from facts.py (the same constants the chapters
draw). Asserts id / text / spoken / gap_after of ALL lines unchanged against the voiced copy (scratchpad/L044/script_voiced.json,
or tools/long_film/L044/script_voiced.json). Lines outside 76-94 are not touched. The quotes on the RECREATION cards (77, 82, 86)
are described, not copied.
Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L044_nirma"""
import json
import pathlib
import sys

FILM = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L044_nirma")
P = FILM / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L044/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
sys.path.insert(0, str(FILM))
import facts as F  # noqa: E402

J = " · ".join
pl = F.S6F_PLATES
H = {
 76: ("6A: III's two dated share cards set down again ('?' until 'giant' / 'caught'); a rose ≠ and DIFFERENT MEASURES: never a line",
      J([F.S6A_HEAD, F.S6A_CARD1[0], F.S6A_CARD1[1], F.S6A_CARD1[3], F.S6A_CARD2[0], F.S6A_CARD2[1], F.S6A_CARD2[2],
         F.S6A_MID, F.S3D_MID[1]])),
 77: ("6A: the Board's Report on a RECREATION card, marked on 'economy' and 'unorganised'; small plain pouches (no brand) drop in "
      "round it", J([F.S6A_CARD_HEAD, "[the report's sentence on the economy segment and unorganised players]", F.S6A_CARD_FOOT]
                    + list(F.S6A_PACKS))),
 78: ("6A: EVEN CHEAPER RIVALS stencilled in rose on 'rivals'", F.S6A_STENCIL),
 79: ("6B: the US bill in pans (1 PAN = ₹100 CRORE; a charge, not sales): 5.33 pans fill rose and are struck on 'thirty-three'; "
      "V's photo P01 again with its credit (which US business)",
      J([F.S6B_HEAD, F.S6B_UNIT, F.S6B_UNIT_SUB] + list(F.S6B_WD) + list(F.S6B_PHOTO_TAG))),
 80: ("6B: two separate plates (never one axis): TURNOVER on 'seventy-one', LOSS on 'eleven'",
      J([F.S6B_SVM_HEAD] + list(F.S6B_TURN) + list(F.S6B_LOSS))),
 81: ("6C: the pans again (FY2025-26 pale, struck); 3.46 more fill rose on 'forty-six'; ≈ ₹879 CR IN TWO PERIODS (COMPUTED) on "
      "'guarantee', the pans rimmed rose", J(list(F.S6B_GA) + list(F.S6B_SUM) + [F.S6C_HEAD])),
 82: ("6C: the company's reasons on a RECREATION card (its words), marked on 'earthquake', 'COVID', 'California's', 'trade'",
      J([F.S6C_CARD_HEAD, "[its note on the earthquake of 2019, COVID, California's rules and trade]", F.S6C_CARD_FOOT])),
 83: ("6C: a rose stamp on 'November'", F.S6C_STAMP),
 84: ("6D: a GENERIC diagram on a tin sheet (a pouch tips powder into a drain, water runs into a pond; foam and algal patches spread "
      "on 'lakes'; no particular lake); the IISc plate lit on 'Indian', the report's title words on 'urged'; GENERAL stamp",
      J([F.S6D_HEAD] + list(F.S6D_SRC) + list(F.S6D_LABS) + [F.S6D_URGES, F.S6D_GENERAL, F.S6D_DIAG])),
 85: ("6E: a plain file; PROPOSED 15 APR 2026 on the first 'twenty-six', WITHDRAWN 25 AUG 2026 on the second; a rose stamp on "
      "'withdrew'", J([F.S6E_HEAD, F.S6E_FILE_HEAD] + list(F.S6E_FILE) + [F.S6E_STAMP, F.S6E_SRC])),
 86: ("6E: the company's words on a RECREATION card, marked on 'priorities' (no speculation about why)",
      J([F.S6E_CARD_HEAD, "[its words on business priorities]", F.S6E_CARD_FOOT])),
 87: ("6F: NOT ADVICE stencilled on 'advice'; four tin plates laid out pale; QUESTION D ANSWERED: a NEW small plate with a rose tick "
      "as the camera arrives", J([F.S6F_HEAD, F.S6F_STENCIL] + list(F.S6F_D))),
 88: ("6F: plate 1 lit (the light walks along the plates)", J(pl[0])),
 89: ("6F: plate 2 lit", J(pl[1])),
 90: ("6F: plate 3 lit", J(pl[2])),
 91: ("6F: plate 4 lit ('?' until lit); F.EDUCATION in the world; NEXT and the arrow out LEFT; then the turn onto U6 (override)",
      J(list(pl[3]) + [F.S6F_EDU, F.S6F_NEXT, "(U6) " + " / ".join(F.PAYOFF_OVERRIDE[6])])),
 92: ("FINALE: one lift-off to the whole salt works, small; a tin sheet: 1A's two troughs BIG on 1A's own axis (₹3 / ₹3.50 BY "
      "SOURCE on 'first', ₹13 on 'kilo'); on its own plate a plain white pouch and ₹93 on 'ninety-three' (2026 rupees, not "
      "adjusted)", J([F.S7_KILO_HEAD] + list(F.S7_LO) + list(F.S7_HI) + list(F.S7_CHEAP) + list(F.S7_NOW) + list(F.S7_REAL))),
 93: ("FINALE: the kraft powder heap grows on 'powder's', the white soda ash heap grows past it on 'outsold' (areas to scale)",
      J(list(F.S7_SODA) + ["> " + F.S7_SD[0], F.S7_SD[1]] + list(F.S7_HEAP_SRC[:2]))),
 94: ("FINALE: no new figure; the closing rows right of the works (left of 54 %); the right 40 % stays the plain dry earth",
      J(F.S7_END)),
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
assert n == len(H) == 19 and len(rl) == 94
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print("hero / typed written for lines 76-94:", n)
