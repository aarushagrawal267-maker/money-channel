"""Builds films/L033_nokia/facts.py = header + the research docstring VERBATIM + the MODEL BLOCK (research lines 205-733
VERBATIM) + the stage-1 FILM BLOCK + the __main__ summary. Stage 1 only: later stages append their blocks by hand (above
the 'later stages' line) and NEVER re-run this."""
import pathlib
R = pathlib.Path("/home/user/money-channel/pipeline/specs/L033_nokia_research.py").read_text().split("\n")
D = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L033/facts")
OUT = pathlib.Path("/home/user/money-channel/films/L033_nokia/facts.py")
assert R[0].startswith('"""Research for long film L033_nokia') and R[202] == '"""' and R[204] == "B, M = 1e9, 1e6"
assert R[732] == '"""' and R[734].startswith('if __name__')
doc = "\n".join(R[0:203])[3:-3]                      # the research docstring's text
assert '"""' not in doc and "\\" not in doc
model = R[204:733]                                   # lines 205-733
head = (D / "header.txt").read_text().rstrip("\n")
film = (D / "film_block.py").read_text().rstrip("\n")
bar = "# " + "=" * 115
parts = ['r"""' + head + "\n\n" + "=" * 40 + " THE RESEARCH FILE'S DOCSTRING (VERBATIM) " + "=" * 36 + "\n" + doc + '"""', "",
         bar, "# ===================== THE MODEL BLOCK: pipeline/specs/L033_nokia_research.py lines 205-733, VERBATIM =================",
         "# ===================== (do not edit; later stages add their own blocks after the FILM BLOCK) ======================",
         bar, "\n".join(model), bar,
         "# ======================================== END OF THE MODEL BLOCK (verbatim) ========================================",
         bar, "", film, "", "",
         "# ======================================================================== (later stages: add your blocks ABOVE this line)",
         'if __name__ == "__main__":',
         '    print("L033_nokia facts: every assert passed.")',
         '    print(f"hook: 2007 phone profit {PROFIT_S} = {LOGS_PROFIT:.2f} logs vs 2013 price {PRICE_S} = {LOGS_PRICE:.1f} logs "',
         '          f"({LOGS_BUSINESS:.1f} + {LOGS_LICENCE:.1f}); {HOOK_MULT_S}; {FOUR_S} {FOUR_NOTE}")',
         '    print(f"II: {SHARE_1997_S} (1997) -> {SHARE_2000_S} (2000); sales {SALES_1997_S} -> {SALES_2000_S}; Finland GDP {FIN_GDP_S}")',
         '    print(f"III: {N1100_S} {GWR_S} {PENNY_S}; {CHENNAI_S}; India {INDIA_SHARE_S}; {UNITS_2007_S} {PER_DAY_2007_S}; {SMART_2007_S}; "',
         '          f"{DS_SALES_2007_S}; market value {MV_2007_S}")',
         '    print(f"IV: {UNITS_2008_S} {PER_SEC_2008_S}; Symbian {SYMBIAN_S}; share 2012 {SHARE_2012_S}; smartphones {SMART_FALL_S}; "',
         '          f"D&S 2012 {DS_LOSS_2012_S}; price {PRICE_FALL_S} {PRICE_PTS_S}")',
         '    print(f"V: {NSN_S}; {STAFF_TO_MS_S}; {CLOSED_S}; {CHENNAI_STOP_S}; Microsoft {MS_CUTS_S} {MS_IMPAIR_S}")',
         '    print(f"VI: {ALU_S}; {BELL_S}; {HMD_S}; {PATENTS_S}; {LICENSEES_S}; FY2025 {FY25_S}; {STAFF_S}; {CHENNAI_NOW_S}")',
         '    for n, c in CHAPTERS.items():',
         '        print(n, " · ".join(c), "|", " / ".join(PAYOFF[n]))', ""]
OUT.write_text("\n".join(parts))
# check: the model block is byte-identical to the research lines
txt = OUT.read_text().split("\n")
i0 = txt.index("B, M = 1e9, 1e6")
assert txt[i0:i0 + len(model)] == model
print("facts.py written;", len(txt), "lines; model block", len(model), "lines verbatim at", i0 + 1)
