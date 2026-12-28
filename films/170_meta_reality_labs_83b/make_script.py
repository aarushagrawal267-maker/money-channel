"""Writes script.json for 170 from facts.py (every on-screen string comes from there).

    python3 films/170_meta_reality_labs_83b/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "How Much Has Meta Lost on the Metaverse? $83.6 Billion"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="$83.6 billion: Meta's metaverse losses since 2020.",
             spoken="Eighty-three point six billion dollars: Meta's metaverse losses since twenty twenty.",
             hero="frame 0, THE VIEWPORT AFTER HOURS: a graphite 3D-modelling viewport, isometric grid floor; HOW MUCH "
                  "HAS META / LOST ON THE / METAVERSE? in white grotesk; $83.6 BILLION in loss red (flares on "
                  "'Eighty-three'); a clay VR headset model selected in orange",
             typed=J(F.Q_TXT + [F.HOOK_BIG, F.HOOK_UNIT, F.HOOK_KICK]), gap_after=0.12),
        dict(id=2, text="$19.2 billion of it in 2025 alone.",
             spoken="Nineteen point two billion of it in twenty twenty-five alone.",
             hero="down to the tower field: the 2025 tower of 19.19 red blocks drops in block by block (1 block = $1 "
                  "billion), the other five years still dashed wireframes; $19.2B IN 2025 ALONE on 'Nineteen'",
             typed=J([F.HOOK_25, F.C_LBL[2025], F.C_YEAR[2025], F.C_KEY]), gap_after=0.4)]),
    ("T02_towers", [
        dict(id=3, text="In 2020, its Reality Labs unit lost $6.6 billion.",
             spoken="In twenty twenty, its Reality Labs unit lost six point six billion.",
             hero="whip left to 2020: REALITY LABS / OPERATING LOSS EACH YEAR; the 2020 tower builds 6.62 blocks on "
                  "'six point six'; $6.62B",
             typed=J([F.C_HEAD, F.C_SUB, F.C_YEAR[2020], F.C_LBL[2020], F.C_SRC]), gap_after=0.12),
        dict(id=4, text="In 2021, Facebook renamed itself Meta, betting on virtual reality.",
             spoken="In twenty twenty-one, Facebook renamed itself Meta, betting on virtual reality.",
             hero="the Facebook HQ sign photo pinned as a reference image above the towers; FACEBOOK \u2192 META, "
                  "RENAMED OCT 28, 2021 on 'renamed'; the 2021 tower builds 10.19 blocks",
             typed=J([F.C_REN_OLD, F.C_REN_NEW, F.C_REN_DATE, F.C_YEAR[2021], F.C_LBL[2021], F.C_PHOTO_CR]), gap_after=0.12),
        dict(id=5, text="The losses grew every year.",
             spoken="The losses grew every year.",
             hero="the camera sweeps right as 2022, 2023, 2024 build (13.72, 16.12, 17.73) and 2025 flashes",
             typed=J([F.C_YEAR[y] + " " + F.C_LBL[y] for y in (2022, 2023, 2024)]), gap_after=0.12),
        dict(id=6, text="One block per billion, they stack up to 83.6.",
             spoken="One block per billion, they stack up to eighty-three point six.",
             hero="pull back to all six towers (83.6 blocks at true scale); $83.6 BILLION, 6 YEARS \u00b7 83.6 BLOCKS \u00b7 2020-2025 on "
                  "'eighty-three'",
             typed=J([F.C_KEY, F.C_TOTAL, F.C_TOTAL_UNIT, F.C_TOTAL_SUB]), gap_after=0.4)]),
    ("T03_twist", [
        dict(id=7, text="Its revenue in 2025? Just $2.2 billion.",
             spoken="Its revenue in twenty twenty-five? Just two point two billion.",
             hero="push in on 2025: a cyan tower of 2.21 blocks rises in front of the 19.19 red ones on 'two point "
                  "two'; REVENUE 2025 $2.2B vs LOSS 2025",
             typed=J([F.C_REV, F.C_REV_TXT, F.C_LOSS_TXT]), gap_after=0.15),
        dict(id=8, text="So who pays for it?", spoken="So who pays for it?",
             hero="whip right to a new field: WHO COVERS THE BILL? typed as a viewport label",
             typed=J(F.D_Q), gap_after=0.1),
        dict(id=9, text="Ads on Facebook, Instagram and WhatsApp.",
             spoken="Ads on Facebook, Instagram and WhatsApp.",
             hero="three graphite app slabs pop in on each name (FACEBOOK, INSTAGRAM, WHATSAPP typed, no logos); ADS, "
                  "$196.2B, 97.6% OF META'S REVENUE, FY2025; green blocks stream down from them",
             typed=J(F.D_APPS + [F.D_ADS, F.D_ADS_AMT, F.D_ADS_SUB]), gap_after=0.12),
        dict(id=10, text="Meta still made $60.5 billion of profit in 2025.",
             spoken="Meta still made sixty point five billion dollars of profit in twenty twenty-five.",
             hero="TRUE SCALE: a green wall of 60.46 blocks (five wide) builds beside the red wall of 19.19; $60.5 "
                  "BILLION on 'sixty'; NET INCOME $60.46B FY2025",
             typed=J([F.D_NET, F.D_NET_TXT, F.D_NET_SUB, F.D_LOSS] + F.D_LOSS_TXT + [F.D_KEY]), gap_after=0.12),
        dict(id=11, text="And it expects similar losses in 2026.",
             spoken="And it expects similar losses in twenty twenty-six.",
             hero="a dashed wireframe wall the size of the red one appears beside it: 2026?, LOSSES 'SIMILAR TO 2025 "
                  "LEVELS', META OUTLOOK JAN 28, 2026",
             typed=J([F.D_26] + F.D_26_TXT + [F.D_26_SRC]), gap_after=0.4)]),
    ("T04_lesson", [
        dict(id=12, text="Only a business with a cash machine can afford this.",
             spoken="Only a business with a cash machine can afford this.",
             hero="pull back over both walls: THE LESSON, BETS THIS BIG / NEED A / CASH MACHINE",
             typed=J([F.E_HEAD] + F.E_L1), gap_after=0.12),
        dict(id=13, text="Everyone else should test small first.",
             spoken="Everyone else should test small first.",
             hero="one small clay block, selected in orange with a move gizmo: EVERYONE ELSE: START WITH / A SMALL TEST",
             typed=J([F.E_L2] + F.E_L3), gap_after=0.15),
        dict(id=14, text="So what has the metaverse cost Meta?", spoken="So what has the metaverse cost Meta?",
             hero="pull back over the whole viewport and glide back into the frame-0 hook (the loop into line 1: "
                  "'$83.6 billion')",
             typed="", gap_after=0.0)]),
]

N, Y = F.R25_NAME, "28 Jan 2026"
notes = [
    f"$83.6 billion: Meta's metaverse losses since 2020: sum of Reality Labs income (loss) from operations 2020-2025, "
    f"$6,623M + $10,193M + $13,717M + $16,120M + $17,729M + $19,193M = $83,575M = $83.6B (asserted in facts.py). "
    f"Sources: {F.R21_NAME} (2 Feb 2022) {F.R21_URL}; {F.R22_NAME} (1 Feb 2023) {F.R22_URL}; {F.R23_NAME} (1 Feb "
    f"2024) {F.R23_URL}; {F.R24_NAME} (29 Jan 2025) {F.R24_URL}; {N} ({Y}) {F.R25_URL}.",
    f"$19.2 billion of it in 2025 alone: {N} ({Y}): Reality Labs loss from operations FY2025 $(19,193)M. {F.R25_URL}",
    f"In 2020, its Reality Labs unit lost $6.6 billion: {F.R21_NAME} (2 Feb 2022): Reality Labs loss from operations "
    f"FY2020 $(6,623)M (segment reporting began with Q4 2021, with 2020 comparatives). {F.R21_URL}",
    f"In 2021, Facebook renamed itself Meta, betting on virtual reality: {F.NEWS_NAME} (28 Oct 2021): the company brand "
    f"becomes Meta, to 'bring the metaverse to life'. 2021 tower: FY2021 loss $(10,193)M ({F.R22_NAME}, 1 Feb 2023). "
    f"{F.NEWS_URL} Photo: Facebook HQ sign, 1 Hacker Way, Menlo Park, by Anthony Quintano, CC BY 2.0.",
    f"The losses grew every year: FY2022 $(13,717)M ({F.R23_NAME}, 1 Feb 2024), FY2023 $(16,120)M and FY2024 "
    f"$(17,729)M ({F.R24_NAME}, 29 Jan 2025), FY2025 $(19,193)M ({N}); each larger than the year before (asserted).",
    "One block per billion, they stack up to 83.6: scale device, 1 block = $1 billion; the six towers hold 83.575 "
    "blocks (exact heights); labels to two decimals add up to 83.57 = $83.6B (asserted).",
    f"Its revenue in 2025? Just $2.2 billion: {N} ({Y}): Reality Labs revenue FY2025 $2,207M (2024: $2,146M). "
    f"{F.R25_URL}",
    "So who pays for it?: question, no figure.",
    f"Ads on Facebook, Instagram and WhatsApp: {N} ({Y}): advertising revenue FY2025 $196,175M of total revenue "
    f"$200,966M = 97.6% (asserted); Family of Apps revenue $198,759M. {F.R25_URL}",
    f"Meta still made $60.5 billion of profit in 2025: {N} ({Y}): net income FY2025 $60,458M (after the Reality Labs "
    f"loss). Green wall 60.458 blocks vs red wall 19.193 blocks (asserted). {F.R25_URL}",
    f"And it expects similar losses in 2026: {N} ({Y}), CFO outlook: 2026 total expenses $162-169 billion, 'with "
    f"Reality Labs operating losses remaining similar to 2025 levels'. {F.R25_URL}",
    "Only a business with a cash machine can afford this: lesson (opinion), drawn from the figures above: Family of "
    f"Apps income from operations FY2025 $102,469M ({N}) covered the $19,193M Reality Labs loss.",
    "Everyone else should test small first: lesson (general advice, no figure).",
    "So what has the metaverse cost Meta?: loops into line 1 ($83.6 billion).",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
