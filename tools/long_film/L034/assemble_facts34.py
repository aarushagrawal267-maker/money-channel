"""Builds films/L034_buy_a_stock/facts.py = header + the research docstring VERBATIM + the MODEL BLOCK (research lines
233-679 VERBATIM) + the stage-1 FILM BLOCK + the __main__ summary. Stage 1 only: later stages append their blocks by hand
(above the 'later stages' line) and NEVER re-run this."""
import pathlib
R = pathlib.Path("/home/user/money-channel/pipeline/specs/L034_buy_a_stock_research.py").read_text().split("\n")
D = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L034/facts")
OUT = pathlib.Path("/home/user/money-channel/films/L034_buy_a_stock/facts.py")
assert R[0].startswith('"""Research for long film L034_buy_a_stock') and R[230] == '"""' and R[232] == "from datetime import date"
assert R[678] == '"""' and R[680].startswith('if __name__')
doc = "\n".join(R[0:231])[3:-3]                      # the research docstring's text
assert '"""' not in doc and "\\" not in doc
model = R[232:679]                                   # lines 233-679
head = (D / "header.txt").read_text().rstrip("\n")
film = (D / "film_block.py").read_text().rstrip("\n")
bar = "# " + "=" * 115
parts = ['r"""' + head + "\n\n" + "=" * 40 + " THE RESEARCH FILE'S DOCSTRING (VERBATIM) " + "=" * 36 + "\n" + doc + '"""', "",
         bar, "# ============ THE MODEL BLOCK: pipeline/specs/L034_buy_a_stock_research.py lines 233-679, VERBATIM ===============",
         "# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================",
         bar, "\n".join(model), bar,
         "# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================",
         bar, "", film, "", "",
         "# ======================================================================== (later stages: add your blocks ABOVE this line)",
         'if __name__ == "__main__":',
         '    print("L034_buy_a_stock facts: every assert passed.")',
         '    print(f"hook: {THEN_S} ({THEN_SUB}) vs {NOW_S} ({NOW_SUB}); {PAYOUT_S}; {ORDER_TAG}; loops: {LOOP_A[2]} | {LOOP_B[1]} | {LOOP_C[2]}")',
         '    print(f"II: {TRADES_DAY_S} trades/day, {ADT_S}/day, {PER_SEC_S}/s, avg trade {AVG_TRADE_S} ({THIRD_S}); BSE {BSE_1875_SUB}; {BOLT_S}")',
         '    print(f"III: SGF {SGF_S}; clock {CLOCK}; cycles {[c[:2] for c in CYCLES]}; {US_T1_S} ({US_LAG_S})")',
         '    print(f"IV: {NSDL_S}, {CDSL_S}; {DEMAT_ONLY_S}; demat {DEMAT_2020_S} ({DEMAT_2020_SUB}) -> {DEMAT_2026_S} ({DEMAT_2026_SUB}) {MULT_S}; {INVESTORS_S} {INVESTORS_SUB}")',
         '    print(f"V: {NOTE_ROWS_S} = {BILL_A_S} ({BILL_A_PCT}); B {BILL_B_S} ({BILL_B_PCT}); {STT_S}; {DP_FLAT_S}; {FREQ_S}; {CGT_S}")',
         '    print(f"VI: Karvy {KARVY_S}; final {FINAL_S}; reforms {REFORMS_S}; IPF {IPF_S}")',
         '    for n, c in CHAPTERS.items():',
         '        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))', ""]
OUT.write_text("\n".join(parts))
txt = OUT.read_text().split("\n")
i0 = txt.index("from datetime import date")
assert txt[i0:i0 + len(model)] == model
print("facts.py written;", len(txt), "lines; model block", len(model), "lines verbatim at", i0 + 1)
