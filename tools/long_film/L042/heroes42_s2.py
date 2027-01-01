"""Stage 2: hero / typed of lines 26-54 (chapters II-III) of films/L042_india_salary/script.json, as chapters/ch02.py and
ch03.py build them (stage 1's PLAN notes replaced). The typed strings are built from facts.py (the same constants the
chapters draw). Asserts id / text / spoken / gap_after of ALL lines unchanged against the voiced copy
(scratchpad/L042/script_voiced.json, or tools/long_film/L042/script_voiced.json). Lines outside 26-54 are not touched. The
quotes on the RECREATION cards (lines 30, 37, 52) are described, not copied (make_beats flags a typed phrase that is spoken).
Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L042_india_salary"""
import json
import pathlib
import sys

FILM = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L042_india_salary")
P = FILM / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L042/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
sys.path.insert(0, str(FILM))
import facts as F  # noqa: E402

J = " · ".join
rows2b = [f"{n} {s}" for (n, _v, s) in F.S2B_ROWS]
p3d = F.S3D_PANELS
H = {
 26: ("2A (ILLUSTRATION): ten painted earners with bars; the camera arrives close; the bars brighten on 'adds', the dashed "
      "average line draws on 'divides'; two bars grow on 'big earners', the line rises with them and the camera pulls back",
      J([F.S2A_HEAD, F.S2A_NOTE, F.S2A_SUM, F.S2A_LINE, F.S2A_AFTER])),
 27: ("2B: nine job-group bars on ONE scale from ₹0 (Table 51) roll on from 'twelve' (the bottom) to 'fifty' (the top); the "
      "dashed yellow line at ₹22,699 (all salaried)",
      J([F.S2B_HEAD, F.S2B_SUB, F.S2B_LINE] + rows2b + [F.S2B_NOTE, F.S2B_SRC])),
 28: ("2B: the two ends turn yellow; four copies of the lowest bar laid along the highest; ≈ 4.1× on 'four' (COMPUTED)",
      J([F.S2B_RATIO] + list(F.S2B_RATIO_SUB))),
 29: ("2B: the five bars under the line pulse; a bracket; 5 OF 9 on 'Five'", J([F.S2B_BELOW, F.S2B_BELOW_SUB])),
 30: ("2B: MoSPI's note under Table 51 on a RECREATION card (its own words), stamped on 'self-reported', marked on 'high'",
      J([F.S2B_CARD_HEAD, "[MoSPI's sampling note]", F.RECREATION, F.S2B_STAMP])),
 31: ("2C: a small indicator board: the AVERAGE plate slides in on 'averages', the MEDIAN slot stays empty (marked on "
      "'medians'); nine made-up earners, the middle one ringed on 'middle'",
      J([F.S2C_HEAD] + [J(p_) for p_ in F.S2C_PLATES] + [F.S2C_BOARD, F.S2C_MEDIAN, F.S2C_NOTE])),
 32: ("2C: the manila slip of the research estimate (laid out from arrival) lights on 'research'",
      J(list(F.S2C_SLIP))),
 33: ("2C: the lab's name painted (as line 32 ends); 1D's month page (salary) ≠ a dial with its own unit (1 YEAR); the needle "
      "swings on 'income'; NOT SALARY stamped",
      J([F.S2C_LAB] + list(F.S2C_MONTH) + [F.S2C_YEAR_UNIT] + list(F.S2C_YEAR) + [F.S2C_STAMP])),
 34: ("2D: 100 painted adults in two rows of 50 (WIL 2022-23); the average ringed near no. 90; the AVERAGE bar on one scale "
      "from ₹0, ≈ ₹2.35 lakh lands on 'two point three five'",
      J([F.S2D_HEAD, F.WIL_TAG] + list(F.S2D_ENDS) + [F.S2D_AVG_TAG, F.S2D_BARS[1][0], F.S2D_BARS[1][2], F.S2D_AXIS,
                                                    F.S2D_SRC])),
 35: ("2D: no. 50 ringed on 'middle'; the MEDIAN bar, ≈ ₹1.05 lakh lands on 'one point zero five'",
      J([F.S2D_MEDIAN_TAG, F.S2D_BARS[0][0], F.S2D_BARS[0][2]])),
 36: ("2D: two copies of the median bar laid along the average bar; MORE THAN 2× on 'twice' (2.2×, COMPUTED)",
      J([F.S2D_TWICE, F.S2D_TWICE_SUB])),
 37: ("2E: WIL's sentence on a RECREATION card (exact words, Mar 2024), marked on 'nearly'; two 100-cell bars laid out",
      J([F.S2E_CARD_HEAD, "[WIL's 90th-percentile sentence]", F.RECREATION] + list(F.S2E_ROWS))),
 38: ("2E: the top 10 cells light on 'top'; 57.7 income cells fill yellow and 57.7% lands on 'fifty-seven'; the middle; the "
      "bottom 50 / 15% on 'bottom' / 'fifteen'; bands join who to what",
      J([g[0] for g in F.S2E_GROUPS] + list(F.S2E_SHARES) + [F.S2E_CELL, F.S2E_WIR, F.WIL_TAG])),
 39: ("2F: 2B's bars small; a NEW ticket B punched on 'not'; the four bars above the line pulse on 'lift'",
      J([F.S2F_HEAD, F.S2F_SUB] + list(F.LOOPS["B"][:2]) + list(F.ANSWER_B))),
 40: ("2F: ticket C printed pale, lit on 'prices'; NEXT and the yellow arrow out LEFT; then the turn: U2, over the footbridge "
      "to J3", J(list(F.LOOPS["C"][:2]) + [F.S2F_NEXT, "(U2) " + " / ".join(F.PAYOFF_OVERRIDE[2])])),
 41: ("3A: 1D's month page; three columns on one scale from ₹0 laid out as slots; 2022 rises, ₹19,316 lands on 'nineteen'",
      J([F.S3A_HEAD, F.S3A_MONTH[1], F.S3A_COLS[0][0], F.S3A_COLS[0][2], F.S3A_COLS[0][3], F.S3A_IDX, F.SRC_PAY])),
 42: ("3A: 2023 and 2024 rise; ₹21,455 lands on 'twenty-one'; a bracket and +11.1% on 'eleven' (COMPUTED)",
      J([c_[2] for c_ in F.S3A_COLS[1:]] + [c_[3] for c_ in F.S3A_COLS[1:]] + [F.S3A_UP] + list(F.S3A_UP_SUB)
        + list(F.S3A_SPAN))),
 43: ("3B: the index chart; the pay line (straight segments between yearly points); the price line draws on over "
      "'consumer price index', +10.9% on 'ten': the two lie on top of each other",
      J(F.S3B_HEAD.split(" · ") + [F.S3B_PAY + " " + F.S3B_UP_PAY, F.S3B_CPI + " " + F.S3B_UP_CPI, F.S3B_CPI_SUB, F.S3B_SRC])),
 44: ("3B: the camera pushes in on 2024; a loupe (× 6) shows the hair's gap; REAL +0.2% on 'zero' (COMPUTED)",
      J([F.S3B_LOUPE, F.S3B_REAL] + list(F.S3B_REAL_SUB))),
 45: ("3B: pull back; the 2025 column hatched; the 2025 segments draw dashed: +5.8% on 'five point', +2.2% on 'two point'; "
      "the OCT 2025 slip on 'quarter'",
      J([F.S3B_NEW, F.S3B_UP25_PAY, F.S3B_UP25_CPI, F.S3B_PAY + " " + F.S3B_PAY_PTS[2025], F.S3B_CPI + " " + F.S3B_CPI_PTS[2025]]
        + list(F.S3B_OCT))),
 46: ("3B: REAL +3.5% IN 2025 on 'three' (COMPUTED) on a yellow block in the 2025 column",
      J([F.S3B_REAL25] + list(F.S3B_REAL25_SUB))),
 47: ("3B: the hatch flares on 'design'; NOT STRICTLY COMPARABLE stamped on 'comparable'", F.S3B_NOTCOMP),
 48: ("3C: three bars on one scale from ₹0: 2022 as paid; the same pay at 2025 prices (the price part hatched), ₹21,889 on "
      "'twenty-one' (COMPUTED); 2025 as paid; on 'most' its price part hatched, its real part yellow",
      J([F.S3C_HEAD] + [J(r_) for r_ in F.S3C_ROWS] + [F.S3C_CALC, F.S3C_NEW] + list(F.S3C_PARTS) + [F.S3C_NOTE])),
 49: ("3D: three panels, three measures (never one rupee scale), rural and urban bars laid out with '?'",
      J([F.S3D_HEAD, F.S3D_SUB] + [p_["name"] + " " + p_["measure"] for p_ in p3d] + [F.S3D_SRC, F.S3D_CPI])),
 50: ("3D: salaried bars on 'salaried' (ROUGHLY FLAT on 'roughly'); self-employed bars fall on 'self' (SLIGHTLY DOWN)",
      J([b["area"] + " " + b["lab"] + " " + b["y17"] + " " + b["y23"] for p_ in p3d[:2] for b in p_["bars"]]
        + [F.S3D_VERDICT["sal"], F.S3D_VERDICT["se"]])),
 51: ("3D: casual bars rise, +22.4% / +21.7% on 'twenty-two'; the low base boxed on 'low'",
      J([b["area"] + " " + b["lab"] + " " + b["y17"] + " " + b["y23"] for b in p3d[2]["bars"]] + [F.S3D_VERDICT["cas"]])),
 52: ("3E: the IHD-ILO sentence on a RECREATION card (exact words, Mar 2024), marked on 'real'; a rail of years 2012-2025 with "
      "three spans (the report's 2012-22 lit on 'report')",
      J([F.S3E_CARD_HEAD, "[the IHD-ILO sentence on 2012-22]", F.RECREATION, F.S3E_HEAD] + [s_[0] for s_ in F.S3E_SPANS])),
 53: ("3F: 3B's chart small (the near-touch ringed on 'Barely', the 2025 parting on 'twenty-five'); a NEW ticket C punched",
      J([F.S3F_HEAD, F.S3F_SUB] + list(F.LOOPS["C"][:2]) + list(F.ANSWER_C))),
 54: ("3F: NEXT and the yellow arrow out RIGHT; then the turn: U3, over the footbridge to J4",
      J([F.S3F_NEXT, "(U3) " + " / ".join(F.PAYOFF[3])])),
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
assert n == len(H) == 29 and len(rl) == 95
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print("hero / typed written for lines 26-54:", n)
