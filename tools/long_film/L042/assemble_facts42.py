"""Builds films/L042_india_salary/facts.py = header + the research docstring VERBATIM + the MODEL BLOCK (research lines 185-653
VERBATIM) + the stage-1 FILM BLOCK + the __main__ summary. Stage 1 only: later stages append their blocks (above the
'later stages' line, with insert_block42_sN.py) and NEVER re-run this."""
import pathlib
R = pathlib.Path("/home/user/money-channel/pipeline/specs/L042_india_salary_research.py").read_text().split("\n")
D = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L042/facts")
OUT = pathlib.Path("/home/user/money-channel/films/L042_india_salary/facts.py")
assert R[0].startswith('"""Research for long film L042_india_salary') and R[182] == '"""' and R[184] == "from datetime import date"
assert R[652] == '"""' and R[654].startswith('if __name__')
doc = "\n".join(R[0:183])[3:-3]
assert '"""' not in doc and "\\" not in doc
model = R[184:653]                                   # lines 185-653
head = (D / "header.txt").read_text().rstrip("\n")
film = (D / "film_block.py").read_text().rstrip("\n")
bar = "# " + "=" * 115
parts = ['r"""' + head + "\n\n" + "=" * 40 + " THE RESEARCH FILE'S DOCSTRING (VERBATIM) " + "=" * 36 + "\n" + doc + '"""', "",
         bar, "# ========= THE MODEL BLOCK: pipeline/specs/L042_india_salary_research.py lines 185-653, VERBATIM =========",
         "# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================",
         bar, "\n".join(model), bar,
         "# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================",
         bar, "", film, "", "",
         "# ======================================================================== (later stages: add your blocks ABOVE this line)",
         'if __name__ == "__main__":',
         '    print("L042_india_salary facts: every assert passed.")',
         '    print(f"hook: {HOOK_FIG} {HOOK_UNIT} ({HOOK_TAG}) · {SRC_PLFS}; salaried {A_LIT}; per 100: {PER100}")',
         '    print(f"unit: {UNIT} ({UNIT_SUB}); measures {MEASURE}; figures {FIG}")',
         '    for n, c in CHAPTERS.items():',
         '        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))', ""]
OUT.write_text("\n".join(parts))
txt = OUT.read_text().split("\n")
i0 = txt.index("from datetime import date")
assert txt[i0:i0 + len(model)] == model
print("facts.py written;", len(txt), "lines; model block", len(model), "lines verbatim at", i0 + 1)
