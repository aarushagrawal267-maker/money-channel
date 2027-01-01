"""Stage 2: hero / typed of lines 23-47 (chapters II-III) of films/L044_nirma/script.json, as chapters/ch02.py and ch03.py build
them (stage 1's PLAN notes replaced). The typed strings are built from facts.py (the same constants the chapters draw). Asserts id
/ text / spoken / gap_after of ALL lines unchanged against the voiced copy (scratchpad/L044/script_voiced.json, or
tools/long_film/L044/script_voiced.json). Lines outside 23-47 are not touched. The quotes on the RECREATION cards (26, 27, 31-32,
35-36) are described, not copied.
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
H = {
 23: ("2A (chapter II's revealing move): the camera arrives pushed in on a plain manila office file (no emblem, no photo, no "
      "likeness); its rows type on as the line names them", J([F.S2A_HEAD, F.S2A_FILE_HEAD] + list(F.S2A_FILE))),
 24: ("2A: the camera pulls back: a bicycle painted on the salt rides the painted path HOME -> OFFICE, dropping a plain pouch at "
      "each doorstep (15 solid, 5 rose outlines: the range); 15–20 on 'twenty'",
      J([F.S2A_COUNT, F.S2A_COUNT_LAB, F.S2A_BT] + list(F.S2A_PATH))),
 25: ("2A: money-back slips flutter down onto the pouches; a manila slip lands on 'money-back'", J(list(F.S2A_MB))),
 26: ("2B: two RECREATION cards pinned side by side; Nirma's own words marked on 'indigenous' / 'packaging' / 'low-profiled'",
      J([F.S2B_HEAD, F.S2B_NIRMA_HEAD, "[Nirma's website sentence on process, packaging, marketing]", F.S2B_NIRMA_FOOT,
         F.S2B_TAGS[0]])),
 27: ("2B: Prahalad & Hart's card marked on 'formulation' / 'manufacturing'; the note lights",
      J([F.S2B_PH_HEAD, "[Prahalad & Hart's sentence on formulation and process]", F.S2B_PH_FOOT, F.S2B_TAGS[1], F.S2B_SUB])),
 28: ("2C: 1A's plain clear pouch (rimmed rose on 'plain') beside 1A's plain white carton; the quote lights on 'pouches'",
      J([F.S2C_HEAD, F.A_POUCH_TAG[0], F.A_CARTON_TAG[0], F.S2C_POUCH, F.S2C_POUCH_SRC])),
 29: ("2C: a tin plate painted line by line ('agency', 'jingle', 'seventies': '?' before); painted sound arcs pulse while the voice "
      "says the title phrase (spoken, never typed)", J(list(F.S2C_JINGLE))),
 30: ("2D: THE PROCESS: 1E's spray tower beside a dry-mix pan whose paddle turns on 'dry-mixed'; 1978 GRADE on 'seventy-eight', "
      "1968 GRADE on 'spray-dried'; the citation card lies face down", J([F.S2D_HEAD] + list(F.S2D_TOWER) + list(F.S2D_PAN)
                                                                       + [F.S2D_STD, F.S2D_NOTE] + list(F.S2D_CASE_BACK))),
 31: ("2D: THE RULES: the RECREATION citation card flips over on 'eighty-one'; the exemption's words marked on 'powered'; EXCISE "
      "DUTY · EXEMPT on 'exempt'", J([F.S2D_CASE_HEAD, "[the case name]", "[the exemption's words, via the Supreme Court]",
                                      F.S2D_CASE_FOOT, F.S2D_EXEMPT])),
 32: ("2D: the case name marked on 'Nirma'; a rose rubber stamp lands on 'upheld' (never evasion; no duty figure)", F.S2D_STAMP),
 33: ("2E: simple generic figures painted on the salt, inked on their words: at 1F's mixing pan (paddle on 'mixed'), filling plain "
      "pouches ('packed'), behind a teak counter as plain pouches are set on it ('stocked'); the company plate (screen only)",
      J([F.S2E_HEAD, F.S2E_GENERIC] + list(F.S2E_LABS) + list(F.S2E_CO))),
 34: ("2F: ANSWER A: a NEW small tin plate with a rose tick; 1C's plate B lights on 'giant'; NEXT and the arrow out LEFT; then the "
      "turn: U2, over the canal to J3", J([F.S2F_HEAD] + list(F.S2F_A) + [F.S2F_NEXT, "(U2) " + " / ".join(F.PAYOFF[2])])),
 35: ("3A: the INSEAD case abstract on a RECREATION card, marked on 'overtook'; Prahalad & Hart's card lies face down",
      J([F.S3A_HEAD, F.S3A_INSEAD_HEAD, "[the INSEAD abstract's sentence]", F.S3A_INSEAD_FOOT, F.S3A_KEY])),
 36: ("3A: Prahalad & Hart's card flips over: their EXACT words (HLL ... MNC), marked on 'typical' and 'dismissed'",
      J([F.S3A_PH_HEAD, "[Prahalad & Hart's sentence, their exact words]", F.S3A_PH_FOOT])),
 37: ("3B: a manila file for the giant; PROJECT STING stamped on 'sting' (the name only)",
      J([F.S3B_HEAD, F.S3B_STING[2], F.S3B_FILE_ROW, F.S3B_STING[1], F.S3B_STING[0]])),
 38: ("3B: a plain white pouch (the typed word only, no pack design) drops into its dashed spot on 'Wheel'; LAUNCHED IN THE 1980s on "
      "'eighties' (no year)", J([F.S3B_WHEEL_TAG[0]] + list(F.S3B_WHEEL))),
 39: ("3C (chapter III's revealing move): pushed in on a river-wash diagram painted on a tin sheet; the jar's oil layer thins on "
      "'less'", J([F.S3C_HEAD, F.S3C_SRC] + list(F.S3C_RIVER))),
 40: ("3C: the camera pulls back while one plant pictogram splits into five small ones with dashed delivery lines",
      J(list(F.S3C_PLANT))),
 41: ("3C: plain, unlabelled teak blocks re-stacked wider and lower on 'changed'; a dashed rose line at the new top",
      J(list(F.S3C_COST))),
 42: ("3C: the spine: stencilled in rose on 'rebuilt'", J([F.S3C_NOT, F.S3C_REBUILT])),
 43: ("3D: two dated tin cards set down into their dashed spots, never a line or one axis; card 1 lights, 40% on 'forty'",
      J([F.S3D_HEAD] + list(F.S3D_CARD1))),
 44: ("3D: card 2 lights, 38% EACH on 'thirty-eight'", J(list(F.S3D_CARD2))),
 45: ("3D: a rose ≠ painted between the cards on 'measures'; Prahalad & Hart's words stencilled on 'But'",
      J(list(F.S3D_MID) + [F.S3D_CLOSE])),
 46: ("3E: the plain WHEEL pouch with 1B's dated kilo price; a tin card, 167 MILLION on 'sixty-seven' (HUL's undated claim)",
      J([F.S3E_HEAD, F.S3E_NOW[0], F.S3E_NOW[1], F.S3E_FIG, F.S3E_LAB, F.S3E_SRC])),
 47: ("3F: ANSWER B: a NEW small tin plate with a rose tick; 1C's plate C lights on 'ingredients'; NEXT and the arrow out RIGHT; "
      "then the turn: U3 (override), over the canal to J4", J([F.S3F_HEAD] + list(F.S3F_B) + [F.S3F_NEXT, "(U3) " +
                                                                                               " / ".join(F.PAYOFF_OVERRIDE[3])])),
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
assert n == len(H) == 25 and len(rl) == 94
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print("hero / typed written for lines 23-47:", n)
