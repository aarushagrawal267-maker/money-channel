"""Builds films/L045_car_true_cost/facts.py = header + the research docstring VERBATIM + the MODEL BLOCK (research lines 214-898
VERBATIM: everything but the __main__ print block) + the stage-1 FILM BLOCK + a __main__ summary. Stage 1 only: later stages
append their blocks (above the 'later stages' line, with insert_block45_sN.py) and NEVER re-run this."""
import pathlib
R = pathlib.Path("/home/user/money-channel/pipeline/specs/L045_car_true_cost_research.py").read_text().split("\n")
D = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L045/facts")
OUT = pathlib.Path("/home/user/money-channel/films/L045_car_true_cost/facts.py")
assert R[0].startswith('"""Research for long film L045_car_true_cost') and R[211] == '"""' and R[213] == "from datetime import date"
assert R[897] == "" and R[898].startswith('if __name__')
doc = "\n".join(R[0:212])[3:-3]
assert '"""' not in doc
model = R[213:897]                                   # lines 214-897 (898 is blank, 899 is the __main__ block)
head = (D / "header.txt").read_text().rstrip("\n")
film = (D / "film_block.py").read_text().rstrip("\n")
bar = "# " + "=" * 115
parts = ['r"""' + head + "\n\n" + "=" * 40 + " THE RESEARCH FILE'S DOCSTRING (VERBATIM) " + "=" * 36 + "\n" + doc + '"""', "",
         bar, "# ======== THE MODEL BLOCK: pipeline/specs/L045_car_true_cost_research.py lines 214-897, VERBATIM ========",
         "# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================",
         bar, "\n".join(model), bar,
         "# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================",
         bar, "", film, "", "",
         "# ======================================================================== (later stages: add your blocks ABOVE this line)",
         'if __name__ == "__main__":',
         '    print("L045_car_true_cost facts: every assert passed.")',
         '    print(f"hook: {A_PAY_FIG} vs {A_COST_FIG} ({A_RATIO}) · {A_ASSUME} · {A_THIRD} · {UNIT}")',
         '    print(f"entry: " + " / ".join(f"{l} {usd(v)}" for l, v, _s in C_ROWS) + f" · {C_UP} · real: " + " / ".join(usd(r) for _l, _n, r in D_ROWS))',
         '    for n, c in CHAPTERS.items():',
         '        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))', ""]
OUT.write_text("\n".join(parts))
txt = OUT.read_text().split("\n")
i0 = txt.index("from datetime import date")
assert txt[i0:i0 + len(model)] == model
print("facts.py written;", len(txt), "lines; model block", len(model), "lines verbatim at", i0 + 1)
