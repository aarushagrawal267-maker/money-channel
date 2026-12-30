"""Builds films/L037_retirement_number/facts.py = header + the research docstring VERBATIM + the MODEL BLOCK (research lines
197-754 VERBATIM) + the stage-1 FILM BLOCK + the __main__ summary. Stage 1 only: later stages append their blocks by hand
(above the 'later stages' line) and NEVER re-run this."""
import pathlib
R = pathlib.Path("/home/user/money-channel/pipeline/specs/L037_retirement_number_research.py").read_text().split("\n")
D = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L037/facts")
OUT = pathlib.Path("/home/user/money-channel/films/L037_retirement_number/facts.py")
assert R[0].startswith('"""Research for long film L037_retirement_number') and R[194] == '"""' and R[196] == "from datetime import date"
assert R[753] == '"""' and R[755].startswith('if __name__')
doc = "\n".join(R[0:195])[3:-3]
assert '"""' not in doc and "\\" not in doc
model = R[196:754]                                   # lines 197-754
head = (D / "header.txt").read_text().rstrip("\n")
film = (D / "film_block.py").read_text().rstrip("\n")
bar = "# " + "=" * 115
parts = ['r"""' + head + "\n\n" + "=" * 40 + " THE RESEARCH FILE'S DOCSTRING (VERBATIM) " + "=" * 36 + "\n" + doc + '"""', "",
         bar, "# ======= THE MODEL BLOCK: pipeline/specs/L037_retirement_number_research.py lines 197-754, VERBATIM ========",
         "# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================",
         bar, "\n".join(model), bar,
         "# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================",
         bar, "", film, "", "",
         "# ======================================================================== (later stages: add your blocks ABOVE this line)",
         'if __name__ == "__main__":',
         '    print("L037_retirement_number facts: every assert passed.")',
         '    print(f"hook: {ROW_A_HEAD} {ROW_A_X} = {ROW_A_SUM} / {ROW_A_USD}; {ROW_B_HEAD} {\'\'.join(ROW_B_X)} = {ROW_B_SUM}; gap {GAP_S}")',
         '    print(f"1C: {TEST_N_S} start years {YEARS_FIRST}-{YEARS_LAST}; 1D: {RULE_W_S}; 1E: cap {RES_AT_CAP}, mid {RES_MID}, short {RES_SHORT} ({RES_WORST})")',
         '    print(f"1F: {TRIN_VALUES}")',
         '    print(f"II: {MULT_S} zero-real {ZERO_REAL_YEARS:.1f}y, {REAL_NEEDED_S}, 3%: {REAL_3_S}; US 1pt {US_1PT:.1f}y 2pt {US_2PT:.1f}y")',
         '    print(f"III: A empty year {SEQ_A_EMPTY_YEAR}, B {SEQ_B_END_S}; IV: {MSTAR_RATES}; V: {INFL_IN_S} vs {INFL_US_S}, {BILL_IN_Y30_S}, {BILL_US_Y30_S}, {WORKED_4}, {WORKED_3}, {SWR_X_S}")',
         '    for n, c in CHAPTERS.items():',
         '        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))', ""]
OUT.write_text("\n".join(parts))
txt = OUT.read_text().split("\n")
i0 = txt.index("from datetime import date")
assert txt[i0:i0 + len(model)] == model
print("facts.py written;", len(txt), "lines; model block", len(model), "lines verbatim at", i0 + 1)
