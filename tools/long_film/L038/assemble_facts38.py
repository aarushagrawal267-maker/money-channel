"""Builds films/L038_maruti_800/facts.py = header + the research docstring VERBATIM + the MODEL BLOCK (research lines
234-693 VERBATIM) + the stage-1 FILM BLOCK + the __main__ summary. Stage 1 only: later stages append their blocks by hand
(above the 'later stages' line) and NEVER re-run this."""
import pathlib
R = pathlib.Path("/home/user/money-channel/pipeline/specs/L038_maruti_800_research.py").read_text().split("\n")
D = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L038/facts")
OUT = pathlib.Path("/home/user/money-channel/films/L038_maruti_800/facts.py")
assert R[0].startswith('"""Research for long film L038_maruti_800') and R[231] == '"""' and R[233] == "from datetime import date"
assert R[692] == '"""' and R[694].startswith('if __name__')
doc = "\n".join(R[0:232])[3:-3]
assert '"""' not in doc and "\\" not in doc
model = R[233:693]                                   # lines 234-693
head = (D / "header.txt").read_text().rstrip("\n")
film = (D / "film_block.py").read_text().rstrip("\n")
bar = "# " + "=" * 115
parts = ['r"""' + head + "\n\n" + "=" * 40 + " THE RESEARCH FILE'S DOCSTRING (VERBATIM) " + "=" * 36 + "\n" + doc + '"""', "",
         bar, "# ========= THE MODEL BLOCK: pipeline/specs/L038_maruti_800_research.py lines 234-693, VERBATIM ===========",
         "# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================",
         bar, "\n".join(model), bar,
         "# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================",
         bar, "", film, "", "",
         "# ======================================================================== (later stages: add your blocks ABOVE this line)",
         'if __name__ == "__main__":',
         '    print("L038_maruti_800 facts: every assert passed.")',
         '    print(f"hook: {A_L_FIG} (1983) vs {A_R_FIG} ({A_R_SUB}); {A_DAYS_FIG} {A_DAYS_SUB}; {UNIT_S}")',
         '    print(f"1B {B_PRICE} / {B_OTHER}; 1E {E_GOAL} {E_TIMES}; 1F {F_START} {F_OPTION} {F_TERMS[1]} {F_SIGNED[1]}")',
         '    print(f"II {INCOME_YEARS_S} vs {ALTO_YEARS_S}; III {BOOK_S} vs {PLAN_S} = {BOOK_X}; IV {INPUTS_S}; V {STAKE_S}")',
         '    print(f"VI {M800_TOTAL_S} ({M800_MONTHS:.1f} months of FY26), {FY26_SALES_S}, {FY26_PROFIT_S}, Q2 {Q2_PROFIT_S}, {MCAP_S}")',
         '    for n, c in CHAPTERS.items():',
         '        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))', ""]
OUT.write_text("\n".join(parts))
txt = OUT.read_text().split("\n")
i0 = txt.index("from datetime import date")
assert txt[i0:i0 + len(model)] == model
print("facts.py written;", len(txt), "lines; model block", len(model), "lines verbatim at", i0 + 1)
