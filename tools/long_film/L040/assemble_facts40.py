"""Builds films/L040_amul/facts.py = header + the research docstring VERBATIM + the MODEL BLOCK (research lines 263-807
VERBATIM) + the stage-1 FILM BLOCK + the __main__ summary. Stage 1 only: later stages append their blocks (above the
'later stages' line, with insert_block40_sN.py) and NEVER re-run this."""
import pathlib
R = pathlib.Path("/home/user/money-channel/pipeline/specs/L040_amul_research.py").read_text().split("\n")
D = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L040/facts")
OUT = pathlib.Path("/home/user/money-channel/films/L040_amul/facts.py")
assert R[0].startswith('"""Research for long film L040_amul') and R[260] == '"""' and R[262] == "from datetime import date"
assert R[806] == '"""' and R[808].startswith('if __name__')
doc = "\n".join(R[0:261])[3:-3]
assert '"""' not in doc and "\\" not in doc
model = R[262:807]                                   # lines 263-807
head = (D / "header.txt").read_text().rstrip("\n")
film = (D / "film_block.py").read_text().rstrip("\n")
bar = "# " + "=" * 115
parts = ['r"""' + head + "\n\n" + "=" * 40 + " THE RESEARCH FILE'S DOCSTRING (VERBATIM) " + "=" * 36 + "\n" + doc + '"""', "",
         bar, "# ============== THE MODEL BLOCK: pipeline/specs/L040_amul_research.py lines 263-807, VERBATIM ===============",
         "# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================",
         bar, "\n".join(model), bar,
         "# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================",
         bar, "", film, "", "",
         "# ======================================================================== (later stages: add your blocks ABOVE this line)",
         'if __name__ == "__main__":',
         '    print("L040_amul facts: every assert passed.")',
         '    print(f"hook: {A_1948[\'fig\']} ({A_1948[\'head\']}) vs {A_NOW[\'fig\']} ({A_NOW[\'head\']}) = {A_TIMES} = {A_POOLS}; {SRC_FY26}")',
         '    print(f"unit: {UNIT_CAN} ({UNIT_CAN_SUB}); {UNIT_POOL} ({UNIT_POOL_SUB}); end 1948 {F_CANS} {F_TIMES}")',
         '    for n, c in CHAPTERS.items():',
         '        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))', ""]
OUT.write_text("\n".join(parts))
txt = OUT.read_text().split("\n")
i0 = txt.index("from datetime import date")
assert txt[i0:i0 + len(model)] == model
print("facts.py written;", len(txt), "lines; model block", len(model), "lines verbatim at", i0 + 1)
