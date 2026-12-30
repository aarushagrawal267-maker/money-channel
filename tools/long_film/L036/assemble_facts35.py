"""Builds films/L035_infosys/facts.py = header + the research docstring VERBATIM + the MODEL BLOCK (research lines
181-677 VERBATIM) + the stage-1 FILM BLOCK + the __main__ summary. Stage 1 only: later stages append their blocks by hand
(above the 'later stages' line) and NEVER re-run this."""
import pathlib
R = pathlib.Path("/home/user/money-channel/pipeline/specs/L035_infosys_research.py").read_text().split("\n")
D = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L035/facts")
OUT = pathlib.Path("/home/user/money-channel/films/L035_infosys/facts.py")
assert R[0].startswith('"""Research for long film L035_infosys') and R[178] == '"""' and R[180] == "from datetime import date"
assert R[676] == '"""' and R[678].startswith('if __name__')
doc = "\n".join(R[0:179])[3:-3]                      # the research docstring's text
assert '"""' not in doc and "\\" not in doc
model = R[180:677]                                   # lines 181-677
head = (D / "header.txt").read_text().rstrip("\n")
film = (D / "film_block.py").read_text().rstrip("\n")
bar = "# " + "=" * 115
parts = ['r"""' + head + "\n\n" + "=" * 40 + " THE RESEARCH FILE'S DOCSTRING (VERBATIM) " + "=" * 36 + "\n" + doc + '"""', "",
         bar, "# ============ THE MODEL BLOCK: pipeline/specs/L035_infosys_research.py lines 181-677, VERBATIM ==================",
         "# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================",
         bar, "\n".join(model), bar,
         "# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================",
         bar, "", film, "", "",
         "# ======================================================================== (later stages: add your blocks ABOVE this line)",
         'if __name__ == "__main__":',
         '    print("L035_infosys facts: every assert passed.")',
         '    print(f"hook: {HOOK_YEAR} {SEED_S} {HOOK_L_SUB} | {HOOK_R_HEAD} {HOOK_R_SUB} {SECS_S} ({HOOK_R_NOTE}); watch 10 s = {inr(watch_rs(10))}")',
         '    print(f"1B: {FOUNDERS_S} vs {EMP26_S} ({PER_FOUNDER_S}); dots {DOT_GROUPS} blocks of {DOT_G_COLS}x{DOT_G_ROWS}, {DOT_G_EMPTY} empty each")',
         '    print(f"1F: {HAD_S} -> {GAVE_S} ({SHARE_S}, {SQ_GAVE} of {SQ_N} squares of ₹{SQUARE_RS}; {LEFT_S} left); {USD81_S} ({SRC_FRED81})")',
         '    print(f"III: {ISSUE_S} = {PAR_S} + {PREM_S}; ≈ ${ISSUE_USD}; {MS_PCT_S}; {IPO_USD_S} {IPO_RS_S}; lot {LOT_COST_S}")',
         '    print(f"IV: {OFFSHORE_S} in India; NA {NA99_S}; {REV94_S} -> {REV98_S} -> {REV99_S}; Y2K {Y2K_PEAK_S} -> {Y2K_FY00_S}")',
         '    print(f"V: ESOP {ESOP_PRICE_S}; Nasdaq {NASDAQ_PRICE_S} {NASDAQ_RAISED_S}; {MILLIONAIRES_S}; attrition {ATTRITION_S}; {OPTIONS_S}; bonus {BONUS_S}")',
         '    print(f"VI: {MCAP21_S} (2021) | {FY26_REV_LK_S} {FY26_USD_S} | {PROFIT_S} | {GUIDE_S} | {MCAP26_S} {MCAP26_USD_S} | {LOT_SHARES_S} -> {LOT_VALUE_S} | {DROP26_S}")',
         '    for n, c in CHAPTERS.items():',
         '        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))', ""]
OUT.write_text("\n".join(parts))
txt = OUT.read_text().split("\n")
i0 = txt.index("from datetime import date")
assert txt[i0:i0 + len(model)] == model
print("facts.py written;", len(txt), "lines; model block", len(model), "lines verbatim at", i0 + 1)
