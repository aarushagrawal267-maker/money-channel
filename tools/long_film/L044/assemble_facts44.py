"""Builds films/L044_nirma/facts.py = header + the research docstring VERBATIM + the MODEL BLOCK (research lines 272-814
VERBATIM: everything but the __main__ print block) + the stage-1 FILM BLOCK + a __main__ summary. Stage 1 only: later stages
append their blocks (above the 'later stages' line, with insert_block44_sN.py) and NEVER re-run this."""
import pathlib
R = pathlib.Path("/home/user/money-channel/pipeline/specs/L044_nirma_research.py").read_text().split("\n")
D = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L044/facts")
OUT = pathlib.Path("/home/user/money-channel/films/L044_nirma/facts.py")
assert R[0].startswith('"""Research for long film L044_nirma') and R[269] == '"""' and R[271] == "from datetime import date"
assert R[813] == '"""' and R[815].startswith('if __name__')
doc = "\n".join(R[0:270])[3:-3]
assert '"""' not in doc
model = R[271:814]                                   # lines 272-814
head = (D / "header.txt").read_text().rstrip("\n")
film = (D / "film_block.py").read_text().rstrip("\n")
bar = "# " + "=" * 115
parts = ['r"""' + head + "\n\n" + "=" * 40 + " THE RESEARCH FILE'S DOCSTRING (VERBATIM) " + "=" * 36 + "\n" + doc + '"""', "",
         bar, "# ============== THE MODEL BLOCK: pipeline/specs/L044_nirma_research.py lines 272-814, VERBATIM ==============",
         "# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================",
         bar, "\n".join(model), bar,
         "# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================",
         bar, "", film, "", "",
         "# ======================================================================== (later stages: add your blocks ABOVE this line)",
         'if __name__ == "__main__":',
         '    print("L044_nirma facts: every assert passed.")',
         '    print(f"hook: {A_LO} / {A_HI} vs {A_CHEAP} · {A_QUARTER_SUB} · real terms {B_LO}-{B_HI} vs {B_NOW} ({B_TWICE_SUB[0]})")',
         '    print(f"units: {UNIT} · {UNIT_PAN}; {SRC_AR26} · {SRC_WHEEL} · {SRC_CPI}")',
         '    for n, c in CHAPTERS.items():',
         '        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))', ""]
OUT.write_text("\n".join(parts))
txt = OUT.read_text().split("\n")
i0 = txt.index("from datetime import date")
assert txt[i0:i0 + len(model)] == model
print("facts.py written;", len(txt), "lines; model block", len(model), "lines verbatim at", i0 + 1)
