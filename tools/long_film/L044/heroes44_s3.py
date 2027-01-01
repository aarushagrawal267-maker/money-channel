"""Stage 3: hero / typed of lines 48-75 (chapters IV-V) of films/L044_nirma/script.json, as chapters/ch04.py and ch05.py build
them (stage 1's PLAN notes replaced). The typed strings are built from facts.py (the same constants the chapters draw). Asserts id
/ text / spoken / gap_after of ALL lines unchanged against the voiced copy (scratchpad/L044/script_voiced.json, or
tools/long_film/L044/script_voiced.json). Lines outside 48-75 are not touched. The quotes on the RECREATION cards (51, 58, 61-62)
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
H = {
 48: ("4A: a year rail painted by the bund (1987 ... 1997); plain white cartons drop at 1987 ('cake') and 1990 ('soap'), the years "
      "land on their words; the two panels lie pale ('?')", J([F.S4A_HEAD, F.S4A_CAKE[0], "1987", F.S4A_SOAP[0], "1990", F.S4A_SRC])),
 49: ("4A: a rose stamp LISTED · BSE · 4 APR 1994 on 'listed' (a DATE only; 1994 on 'ninety-four')",
      J([F.S4A_LISTED, F.S4A_LISTED_SRC, "1994"])),
 50: ("4A: two SEPARATE panels light, never one axis: the 1969 packets (II's figure, 20 small pouches) and OVER 7 LAKH TONNES EACH "
      "YEAR on 'seven' (a heap grows on 'tonnes'); a dashed rose line from 1997 up to it",
      J(list(F.S4A_P1) + list(F.S4A_P2) + [F.S4A_MID])),
 51: ("4B: Karsanbhai Patel's only quote on a RECREATION card (face down, flips on 'had'; no likeness), marked on 'backward'",
      J([F.S4B_HEAD] + list(F.S4B_BACK) + [F.S4B_CARD_HEAD, "[his 1997 sentence on backward integration]", F.S4B_CARD_FOOT])),
 52: ("4B: a plain pouch; its two inputs grow and rose arrows draw BACKWARD to them on 'Backward'; the definition stencilled on "
      "'making'", J(list(F.S4B_DEF) + [F.S4B_TAGS[0]])),
 53: ("4C: a plain drum (LAB) and a white heap (SODA ASH), rose arrows into a plain pouch (POWDER)",
      J([F.S4C_HEAD] + list(F.S4C_TAGS) + list(F.S4C_SRC))),
 54: ("4C: a Gujarat inset (coastline only, Natural Earth; places approximate): ALINDRA lights with a plant pictogram; three generic "
      "pictogram figures ink on 'engineers'", J([F.S4C_MAP[0]] + list(F.S4C_ALINDRA) + [F.S4C_ALINDRA_SRC, F.S4C_MAP_NOTE_S]
                                                + list(F.S4C_HANDS))),
 55: ("4D (chapter IV's revealing move): pushed in on THIS world's own pans: six beds flood with brine and crystallise, a rose line "
      "round them", J([F.S4D_HEAD] + list(F.S4D_KAL))),
 56: ("4D: the camera pulls back: a salt heap (a dashed line from the pans) and a grey limestone heap, rose arrows into a white soda "
      "ash heap", J(list(F.S4D_ROUTE_TAGS) + [F.S4D_ROUTE, F.S4D_ROUTE_SUB])),
 57: ("4D: a tin plate set down with a plant pictogram; 2005 on 'five'", J(list(F.S4D_POR))),
 58: ("4E: Nirma's words on a RECREATION card, marked on 'supplied' and 'competitors'; a soda ash heap -> a plain pouch (captive use) "
      "and -> two generic plant pictograms (other makers)", J([F.S4E_HEAD, F.S4E_CARD_HEAD, "[Nirma's sentence on captive use and "
                                                              "competitors]", F.S4E_CARD_FOOT] + list(F.S4E_FLOW))),
 59: ("4E: the capacity plate (set down pale on arrival) lights; 4,000 TONNES on 'four' (the company says, undated page)",
      J(list(F.S4E_CAP))),
 60: ("4F: the Gujarat inset, three plants lit; a dashed rose route leaves the coast on 'abroad'; plate C (half an answer); NEXT and "
      "the arrow out LEFT; then the turn: U4, over the canal to J5",
      J([F.S4F_HEAD] + [" ".join(p) for p in F.S4F_PLANTS] + [F.S4F_NOTE, F.S4F_ROUTE] + list(F.S4F_C) + [F.S4F_NEXT, "(U4) " +
                                                                                                        " / ".join(F.PAYOFF[4])])),
 61: ("5A: a coastline route map (land only, Natural Earth): a dashed rose route draws from Gujarat to Trona, California; Nirma's "
      "own timeline on a RECREATION card, marked on 'Searles'; 27 DEC 2007 on 'seven'",
      J([F.S5A_HEAD] + list(F.S5A_MAP) + [F.S5A_MAP_NOTE, F.S5A_CARD_HEAD, "[Nirma's timeline entry for 2007]", F.S5A_CARD_FOOT,
                                           F.S5A_PLATE[0], F.S5A_PLATE[1], F.S5A_PLATE_SRC])),
 62: ("5A: 3 PLANTS on 'three', 30-MILE RAILWAY on 'thirty-mile', TERMS NOT DISCLOSED stamped on 'disclosed' (no invented price); "
      "the photo P01 (Mds08011, CC BY 4.0): a desert works, not IV's pans",
      J([F.S5A_PLATE[2], F.S5A_PLATE[3], F.S5A_STAMP] + list(F.S5A_PHOTO_TAG))),
 63: ("5B: IV's listing file: 28 MAR 2012 on 'twelve', DELISTED stamped on 'delisted' (a DATE only); PRIVATE AGAIN on 'private'",
      J([F.S5B_HEAD, F.S5B_FILE_HEAD] + list(F.S5B_FILE) + [F.S5B_STAMP, " ".join(F.S5B_PRIVATE), F.S5B_SRC])),
 64: ("5C: separate labelled cement panels (never one axis), pale from arrival; Nimbol lights, 2.3 MMTPA on 'three', 2.3 plain "
      "kraft bags set down (1 BAG = 1 MMTPA)", J([F.S5C_HEAD, F.S5C_UNIT] + list(F.S5C_NIMBOL))),
 65: ("5C: the Lafarge India panel lights, ≈ 11 MMTPA on 'eleven', 11 bags", J(list(F.S5C_LAFARGE))),
 66: ("5C: EV ≈ $1.4 BN on 'four' and ≈ ₹9,400 CRORE on 'nine', COMPUTED at the 2016 average rate", J(list(F.S5C_EV))),
 67: ("5C: the third panel lights (renamed, its owner); a rose stamp LISTED · 23 AUG 2021 on 'listed' (a DATE only)",
      J(list(F.S5C_NUVOCO) + [F.S5C_LISTED, F.S5C_LISTED_SRC])),
 68: ("5D: a painted ring fills rose to 74.87% on 'control' (a stake held; screen only, no share talk)",
      J([F.S5D_HEAD] + list(F.S5D_PHARMA))),
 69: ("5D: the third cement panel (separate, labelled, dated): 27 MMTPA on 'twenty-seven', 27 kraft bags set down",
      J(list(F.S5D_NUVOCO))),
 70: ("5E (chapter V's revealing move): pushed in on a plain annual report file, typed on as the line names it",
      J([F.S5E_HEAD, F.S5E_REPORT_HEAD] + list(F.S5E_REPORT))),
 71: ("5E: the consolidated plate lights: ₹12,005 CRORE on 'twelve'", J([F.S5E_CONSO[0], F.S5E_CONSO_ROW, F.S5E_CONSO[2],
                                                                        F.S5E_SRC_ROW])),
 72: ("5E: the camera pulls back as 71 salt pans are dug; ₹7,091 CRORE on 'seven'; the pan unit stencilled where first used",
      J([F.S5E_STAND[0], F.S5E_STAND_ROW, F.S5E_STAND[2], F.S5E_PANS_LAB, F.S5E_UNIT])),
 73: ("5E: the pans fill business by business, true to scale (white soda ash on 'Soda', kraft soaps and detergents on 'Soaps', then "
      "the rest)", J([F.S5E_SODA, F.S5E_SD, F.S5E_REST, F.S5E_NOTE])),
 74: ("5E: the soda ash heap grows past the powder heap on 'overtaken' (areas to scale); the soda ash pans rimmed rose; the payoff "
      "stencilled", J([" ".join(F.S5E_OVER2), F.S5E_OVER_SUB, F.S5E_HEAPS[2]])),
 75: ("5F: ANSWER C: a NEW small tin plate with a rose tick; 1C's plate D lights on 'cheap'; NEXT and the arrow out RIGHT; then the "
      "turn: U5 (override), over the canal to J6",
      J([F.S5F_HEAD] + list(F.S5F_C) + [F.S5F_NEXT, "(U5) " + " / ".join(F.PAYOFF_OVERRIDE[5])])),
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
assert n == len(H) == 28 and len(rl) == 94
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print("hero / typed written for lines 48-75:", n)
