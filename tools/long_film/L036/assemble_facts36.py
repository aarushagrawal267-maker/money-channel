"""Builds films/L036_scam_1992/facts.py = header + the research docstring VERBATIM + the MODEL BLOCK (research lines
237-740 VERBATIM) + the stage-1 FILM BLOCK + the __main__ summary. Stage 1 only: later stages append their blocks by hand
(above the 'later stages' line) and NEVER re-run this."""
import pathlib
R = pathlib.Path("/home/user/money-channel/pipeline/specs/L036_scam_1992_research.py").read_text().split("\n")
D = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L036/facts")
OUT = pathlib.Path("/home/user/money-channel/films/L036_scam_1992/facts.py")
assert R[0].startswith('"""Research for long film L036_scam_1992') and R[234] == '"""' and R[236] == "from datetime import date"
assert R[739] == '"""' and R[741].startswith('if __name__')
doc = "\n".join(R[0:235])[3:-3]
assert '"""' not in doc and "\\" not in doc
model = R[236:740]                                   # lines 237-740
head = (D / "header.txt").read_text().rstrip("\n")
film = (D / "film_block.py").read_text().rstrip("\n")
bar = "# " + "=" * 115
parts = ['r"""' + head + "\n\n" + "=" * 40 + " THE RESEARCH FILE'S DOCSTRING (VERBATIM) " + "=" * 36 + "\n" + doc + '"""', "",
         bar, "# ============ THE MODEL BLOCK: pipeline/specs/L036_scam_1992_research.py lines 237-740, VERBATIM ============",
         "# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================",
         bar, "\n".join(model), bar,
         "# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================",
         bar, "", film, "", "",
         "# ======================================================================== (later stages: add your blocks ABOVE this line)",
         'if __name__ == "__main__":',
         '    print("L036_scam_1992 facts: every assert passed.")',
         '    print(f"hook: {CLOSE_A_S} ({CLOSE_A_D}) -> {CLOSE_B_S} ({CLOSE_B_D}) {RISE_S} {DAYS_S}; market value {MCAP_FALL_S} ({MCAP_FALL_SUB})")',
         '    print(f"tube: {TUBE_PTS}")',
         '    print(f"1C: SLR {SLR_S} + CRR {CRR_S} = {LOW_S}; {PSU_S} {PSU_SUB}")',
         '    print(f"1D: {GSEC_DAY_S} vs {STOCK_DAY_S}; {COST_A_S} vs {COST_B_S} ({DOUBLE_S}); {BADLA_RANGE_S}")',
         '    print(f"II: {MCB_S} vs {MCB_BR_S}; {FOREIGN_DEP_S} vs {FOREIGN_DEALS_S} | III: {MCAP91_S} -> {MCAP92_S}; avgs {AVG_JAN92_S} {AVG_MAR92_S} {AVG_APR92_S}; {TRACED_S}; SBI {SBI_X_S}, {ONE_BROKER_S}")',
         '    print(f"IV: {SHORT_S}; {REPAID_S}; {NHB_S}; {FALL_AVG_S}; {EXPO_OVER_S} {EXPO_PCT_S} | V: {EXPO_S} {EXPO_USD_S} {GROSS_S}; {CBI_CASES_S} cases; {MARUTI_S}; {COURT_ROWS}")',
         '    for n, c in CHAPTERS.items():',
         '        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))', ""]
OUT.write_text("\n".join(parts))
txt = OUT.read_text().split("\n")
i0 = txt.index("from datetime import date")
assert txt[i0:i0 + len(model)] == model
print("facts.py written;", len(txt), "lines; model block", len(model), "lines verbatim at", i0 + 1)
