"""Builds films/L043_sip_explained/facts.py = header + the research docstring VERBATIM + the MODEL BLOCK (research lines 215-1063
VERBATIM: everything but the __main__ print block) + the stage-1 FILM BLOCK + a __main__ summary. Stage 1 only: later stages
append their blocks (above the 'later stages' line, with insert_block43_sN.py) and NEVER re-run this."""
import pathlib
R = pathlib.Path("/home/user/money-channel/pipeline/specs/L043_sip_explained_research.py").read_text().split("\n")
D = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L043/facts")
OUT = pathlib.Path("/home/user/money-channel/films/L043_sip_explained/facts.py")
assert R[0].startswith('"""Research for long film L043_sip_explained') and R[212] == '"""' and R[214] == "from datetime import date"
assert R[1062] == '"""' and R[1064].startswith('if __name__')
doc = "\n".join(R[0:213])[3:-3]
assert '"""' not in doc
model = R[214:1063]                                  # lines 215-1063
head = (D / "header.txt").read_text().rstrip("\n")
film = (D / "film_block.py").read_text().rstrip("\n")
bar = "# " + "=" * 115
parts = ['r"""' + head + "\n\n" + "=" * 40 + " THE RESEARCH FILE'S DOCSTRING (VERBATIM) " + "=" * 36 + "\n" + doc + '"""', "",
         bar, "# ========= THE MODEL BLOCK: pipeline/specs/L043_sip_explained_research.py lines 215-1063, VERBATIM =========",
         "# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================",
         bar, "\n".join(model), bar,
         "# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================",
         bar, "", film, "", "",
         "# ======================================================================== (later stages: add your blocks ABOVE this line)",
         'if __name__ == "__main__":',
         '    print("L043_sip_explained facts: every assert passed.")',
         '    print(f"hook: {A_VAL} {A_XIRR} · put in {A_PUT_L} lakh · {A_RATIO} · {A_TAG} · {SRC_TRI}")',
         '    print(f"unit: {UNIT} ({UNIT_SUB}); scale: {F_VAL} · {F_ACC} · {F_PER} · {SRC_AMFI}")',
         '    for n, c in CHAPTERS.items():',
         '        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))', ""]
OUT.write_text("\n".join(parts))
txt = OUT.read_text().split("\n")
i0 = txt.index("from datetime import date")
assert txt[i0:i0 + len(model)] == model
print("facts.py written;", len(txt), "lines; model block", len(model), "lines verbatim at", i0 + 1)
