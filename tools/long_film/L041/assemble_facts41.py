"""Builds films/L041_home_loan/facts.py = header + the research docstring VERBATIM + the MODEL BLOCK (research lines 253-843
VERBATIM) + the stage-1 FILM BLOCK + the __main__ summary. Stage 1 only: later stages append their blocks (above the
'later stages' line, with insert_block41_sN.py) and NEVER re-run this."""
import pathlib
R = pathlib.Path("/home/user/money-channel/pipeline/specs/L041_home_loan_research.py").read_text().split("\n")
D = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L041/facts")
OUT = pathlib.Path("/home/user/money-channel/films/L041_home_loan/facts.py")
assert R[0].startswith('"""Research for long film L041_home_loan') and R[250] == '"""' and R[252] == "import math"
assert R[842] == '"""' and R[844].startswith('if __name__')
doc = "\n".join(R[0:251])[3:-3]
assert '"""' not in doc and "\\" not in doc
model = R[252:843]                                   # lines 253-843
head = (D / "header.txt").read_text().rstrip("\n")
film = (D / "film_block.py").read_text().rstrip("\n")
bar = "# " + "=" * 115
parts = ['r"""' + head + "\n\n" + "=" * 40 + " THE RESEARCH FILE'S DOCSTRING (VERBATIM) " + "=" * 36 + "\n" + doc + '"""', "",
         bar, "# =========== THE MODEL BLOCK: pipeline/specs/L041_home_loan_research.py lines 253-843, VERBATIM ===========",
         "# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================",
         bar, "\n".join(model), bar,
         "# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================",
         bar, "", film, "", "",
         "# ======================================================================== (later stages: add your blocks ABOVE this line)",
         'if __name__ == "__main__":',
         '    print("L041_home_loan facts: every assert passed.")',
         '    print(f"hook: {A_BORROWED} vs {A_REPAID} = {A_TIMES}; interest {A_INT_PART[\'fig\']}; 10 yrs paid {B_PAID_FIG}, owed {B_OWED_FIG}")',
         '    print(f"unit: {UNIT_TREAD} ({UNIT_TREAD_SUB}); EMI 1 {D1_INT}+{D1_PRIN}; EMI 2 {D2_INT}+{D2_PRIN}; {F_CROSS}; {F_HALF}")',
         '    for n, c in CHAPTERS.items():',
         '        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))', ""]
OUT.write_text("\n".join(parts))
txt = OUT.read_text().split("\n")
i0 = txt.index("import math")
assert txt[i0:i0 + len(model)] == model
print("facts.py written;", len(txt), "lines; model block", len(model), "lines verbatim at", i0 + 1)
