"""Builds films/L039_rupee_vs_dollar/facts.py = header + the research docstring VERBATIM + the MODEL BLOCK (research lines
250-815 VERBATIM) + the stage-1 FILM BLOCK + the __main__ summary. Stage 1 only: later stages append their blocks (above
the 'later stages' line, with insert_block39_sN.py) and NEVER re-run this."""
import pathlib
R = pathlib.Path("/home/user/money-channel/pipeline/specs/L039_rupee_vs_dollar_research.py").read_text().split("\n")
D = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L039/facts")
OUT = pathlib.Path("/home/user/money-channel/films/L039_rupee_vs_dollar/facts.py")
assert R[0].startswith('"""Research for long film L039_rupee_vs_dollar') and R[247] == '"""' and R[249] == "from datetime import date"
assert R[814] == '"""' and R[816].startswith('if __name__')
doc = "\n".join(R[0:248])[3:-3]
assert '"""' not in doc and "\\" not in doc
model = R[249:815]                                   # lines 250-815
head = (D / "header.txt").read_text().rstrip("\n")
film = (D / "film_block.py").read_text().rstrip("\n")
bar = "# " + "=" * 115
parts = ['r"""' + head + "\n\n" + "=" * 40 + " THE RESEARCH FILE'S DOCSTRING (VERBATIM) " + "=" * 36 + "\n" + doc + '"""', "",
         bar, "# ========= THE MODEL BLOCK: pipeline/specs/L039_rupee_vs_dollar_research.py lines 250-815, VERBATIM ========",
         "# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================",
         bar, "\n".join(model), bar,
         "# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================",
         bar, "", film, "", "",
         "# ======================================================================== (later stages: add your blocks ABOVE this line)",
         'if __name__ == "__main__":',
         '    print("L039_rupee_vs_dollar facts: every assert passed.")',
         '    print(f"hook: {A_R1[\'fig\']} ({A_R1[\'label\']}) vs {A_R2[\'fig\']} ({A_R2[\'label\']}) = {A_TIMES}; {LATEST_LABEL}; {RES_LABEL}")',
         '    print(f"twist: {B_91[\'cover\']} vs {B_26[\'cover\']} ({COVER_2026_WEEKS:.1f} weeks); {LOW_2026_LABEL}")',
         '    print(f"1D {D_DEV49}; {D_R50[\'fig\']} {D_FLAT}; 1E {E_BEFORE[\'fig\']} -> {E_AFTER[\'fig\']} {E_MORE} / {E_DEV}; 1F {F_R90[\'fig\']}")',
         '    for n, c in CHAPTERS.items():',
         '        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))', ""]
OUT.write_text("\n".join(parts))
txt = OUT.read_text().split("\n")
i0 = txt.index("from datetime import date")
assert txt[i0:i0 + len(model)] == model
print("facts.py written;", len(txt), "lines; model block", len(model), "lines verbatim at", i0 + 1)
