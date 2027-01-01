"""Stage 4: hero / typed of lines 78-96 (chapter VI and the finale) of films/L043_sip_explained/script.json (or the film folder
given as argv[1]), as chapters/ch06.py and finale.py build them (stage 1's PLAN notes replaced). The typed strings are built from
facts.py (the same constants the chapters draw). Asserts id / text / spoken / gap_after of ALL lines unchanged against the voiced
copy (scratchpad/L043/script_voiced.json, or tools/long_film/L043/script_voiced.json). Lines outside 78-96 are not touched.
Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L043_sip_explained"""
import json
import pathlib
import sys

FILM = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L043_sip_explained")
P = FILM / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L043/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
sys.path.insert(0, str(FILM))
import facts as F  # noqa: E402

J = " · ".join
H = {
 78: ("6A (PAST · INDEX, NOT A FUND · BEFORE COSTS AND TAX · COMPUTED and the source top right): the decade's bin fills (jute to "
      "₹12 lakh, wheat to ₹22.1 lakh) and XIRR 11.8% A YEAR lands on 'eleven'; the index's month-end closes over the same ten "
      "years chalked point by point, its two deep falls dotted and dated on 'falls' (no cause given)",
      J([F.S6A_HEAD, F.S6A_WIN, F.S6A_XIRR, F.S6A_VAL, F.S6A_IN, F.S6A_VALUED] + [a + " " + b for a, b in F.S6A_FALLS]
        + [F.S6A_FALL_NOTE, F.S6A_AXIS])),
 79: ("6A: AMFI's SIP money in each financial year, FY 2016-17 .. FY 2025-26, ten jute bars on one scale from ₹0; FY 2020-21 "
      "boxed vermilion on 'fell', its −4.0% on 'once'; INDEX +72.5% on 'seventy-two' (no cause given)",
      J([F.S6A_FY_HEAD, "FY 2016-17", "FY 2020-21: " + F.S6A_DIP] + list(F.S6A_DIP_SUB) + [F.S6A_IDX] + list(F.S6A_IDX_SUB)
        + ["FY 2025-26", F.S6A_FY_SUB])),
 80: ("6B: eight pairs of chalk bars, Apr - Nov 2026 (new SIPs registered vs discontinued or tenure completed), one scale from 0; "
      "SEP 2026: INDEX −6.0% on 'September'; October boxed: ENDED: 59.12 LAKH on 'fifty-nine', NEW SIPS: 50.68 LAKH on 'fifty'",
      J([F.S6B_HEAD, F.S6B_SUB, F.S6B_OCT[0], F.S6B_OCT_LAB[0] + " " + F.S6B_OCT[1], F.S6B_OCT_LAB[1] + " " + F.S6B_OCT[2],
         F.S6B_SEP[0]] + list(F.S6B_LEG))),
 81: ("6B: AMFI's column and footnote on a RECREATION card (R4, real words), marked on 'three' and 'includes'",
      J([F.S6B_CARD_HEAD, F.RECREATION])),
 82: ("6B: NO REASONS RECORDED on 'reasons' (no reason is given, nobody is blamed)", J([F.S6B_NONE, F.S6B_NONE_SUB])),
 83: ("6C: the saver's stack of sacks; on 'stopping' a vermilion chalk line and the empty slots beyond it; THE STACK STAYS on "
      "'stay'", J([F.S6C_HEAD, F.S6C_STOP[0] + " " + F.S6C_STOP[1], F.S6C_STAY[0], F.S6C_STAY[1]])),
 84: ("6C: on 'only' four sacks are carried out of the stack; THE RESULT IS FIXED ONLY AT A SALE on 'locked'",
      J([F.S6C_SALE[0] + " " + F.S6C_SALE[1], F.S6C_FIX])),
 85: ("6D: two rate bars on one scale from 0, both US and dated: Morningstar ≈ 1.2 POINTS on 'two'",
      J([F.S6D_HEAD, F.S6D_SUB] + list(F.S6D_MSTAR) + [F.S6D_M_VAL, F.S6D_M_SUB])),
 86: ("6D: the FAJ study's 0.10 POINT on 'zero'; DISPUTED stencilled in vermilion from 'size' (clean on 'disputed')",
      J(list(F.S6D_FAJ) + [F.S6D_F_VAL, F.S6D_F_SUB, F.S6D_DISPUTED])),
 87: ("6E: NOT ADVICE stencilled on 'advice', HABITS, AS QUESTIONS on 'habits'; five slates laid out pale",
      J([F.S6E_NOT, F.S6E_SUB])),
}
for k, (num, verb, parts) in enumerate(F.S6E_SLATES):
    H[88 + k] = (f"6E: slate {num} lit with a vermilion tick on '{verb.capitalize()}'", J([num + " " + verb, " ".join(parts)]))
H[93] = ("6F: WHICH DATES? stencilled from 'number' (clean on 'which'); 1A's two windows on sack tags lit on 'which'; F.EDUCATION in the world; "
         "the arrow out LEFT; then the turn onto U6 and the lift-off",
         J([F.S6F_ASK, F.S6F_Q] + list(F.S6F_TAGS) + [F.S6F_EDU, "(U6) " + " / ".join(F.PAYOFF_OVERRIDE[6])]))
H[94] = ("finale: the whole godown; a tally slate above it; 1A's two bins come back big at its two ends: ₹40.8 LAKH on 'forty', "
         "₹15.2 LAKH on 'fifteen'; 1B's three slates ticked in the world", J([F.S7_VAL[0], F.S7_WIN[0], F.S7_VAL[1], F.S7_WIN[1],
                                                                              F.S7_PAST]))
H[95] = ("finale: 4A's 211 grains drop into their one-point bins behind the two bins, from 'two' to 'eleven'; 211 WINDOWS lands",
         J([F.S7_COUNT + " " + F.S7_COUNT_W]))
H[96] = ("finale: no new figure; the closing rows under the godown; the end screen (nothing in the right 40 %)", J(list(F.S7_END)))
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
assert n == len(H) == 19 and len(rl) == 96
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print("hero / typed written for lines 78-96:", n)
