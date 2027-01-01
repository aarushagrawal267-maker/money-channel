# ======================================================================================================================
# ============================== THE STAGE-3 BLOCK (chapters IV and V, 1 Jan 2027 UTC): every on-screen string of IV-V ====
# Built ONLY from the MODEL BLOCK, the FILM BLOCK and the STAGE-2 BLOCK above (no new research). Every string that carries a
# figure is computed here and asserted; chapters/ch04.py and ch05.py read them as F.NAME. No number is typed by hand in the
# chapters (axis ticks, scales, the illustration's made-up rows and the RECREATION lines come from here too).
# Rule 5 (show a phrase one way) shaped the wording: no label repeats 3+ consecutive words of the line spoken while it shows
# (e.g. "THE OLD FLOOR" -> "THE EARLIER FLOOR"; "CODE ON WAGES" only after line 65; the tax years only after line 75; "GROUP
# AVERAGES" and "DIFFERENT JOBS, PLACES, HOURS" as two labels, the second after line 59).
# ======================================================================================================================

def _x(v, d=1):
    """'≈ 1.5×'"""
    return f"≈ {v:.{d}f}×"


SRC_S11 = f"PLFS 2025 · STATEMENT 11 · JAN-DEC 2025 · RELEASED {dmy(SURVEY_2025['released'])}"
assert SRC_S11.endswith("RELEASED 27 MAR 2026")

# ---------------------------------------------------------------- 4A · PLACE: cities vs villages (lines 55-56)
S4A_HEAD = "CITIES VS VILLAGES"
S4A_SUB = f"REGULAR WAGE/SALARIED · AVERAGE {MEASURE['sal']} · 2025 · ONE SCALE FROM ₹0"
S4A_ROWS = (("CITIES (URBAN)", r25["urban_p"], rs(r25["urban_p"])), ("VILLAGES (RURAL)", r25["rural_p"], rs(r25["rural_p"])))
assert [r_[2] for r_ in S4A_ROWS] == ["₹26,247", "₹17,841"]
S4A_GRID = (f"{F_N['city']} IN 100 WORKERS SALARIED", f"{F_N['vill']} IN 100 WORKERS SALARIED")   # 1F's grids (chapter I)
assert S4A_GRID == ("48 IN 100 WORKERS SALARIED", "14 IN 100 WORKERS SALARIED")
S4A_GRID_NOTE = f"GRIDS: CHAPTER I · USUAL STATUS · {ROUNDED}"
S4A_RATIO = _x(urban_rural_ratio)
S4A_RATIO_SUB = (f"{rs(r25['urban_p'])} ÷ {rs(r25['rural_p'])} = {urban_rural_ratio:.2f}", COMPUTED)
assert S4A_RATIO == "≈ 1.5×" and S4A_RATIO_SUB[0] == "₹26,247 ÷ ₹17,841 = 1.47"
S4A_TILES = int(urban_rural_ratio)                                       # 1 whole copy of the villages bar along the cities bar
assert S4A_TILES == 1
S4A_TICKS = [(v, rs(v)) for v in (0, 10_000, 20_000)]
S4A_SRC = SRC_S11

# ---------------------------------------------------------------- 4B · JOB: 2B's bars, small (line 57)
S4B_HEAD = "JOB GROUPS · CHAPTER II"
S4B_SUB = f"{MEASURE['sal']} · GROUP AVERAGES · ONE SCALE FROM ₹0"
S4B_ENDS = (S2B_ROWS[0][0], S2B_ROWS[-1][0])                             # MANAGERS / ELEMENTARY OCCUPATIONS
S4B_SRC = f"PLFS 2025 · TABLE 51 · JAN-DEC 2025 · RELEASED {dmy(SURVEY_2025['released'])}"
S4B_RATIO, S4B_RATIO_SUB = S2B_RATIO, S2B_RATIO_SUB                      # ≈ 4.1× · ₹50,408 ÷ ₹12,270 · COMPUTED
assert S4B_RATIO == "≈ 4.1×"

# ---------------------------------------------------------------- 4C · GENDER, HONESTLY (lines 58-61)
S4C_HEAD = "WOMEN AND MEN · SALARIED AVERAGES"
S4C_SUB = f"{MEASURE['sal']} · ONE SCALE FROM ₹0 · PLFS 2025 · STATEMENT 11 · 2025"
S4C_ROWS = (("WOMEN", r25["f"], rs(r25["f"])), ("MEN", r25["m"], rs(r25["m"])))
assert [r_[2] for r_ in S4C_ROWS] == ["₹18,353", "₹24,217"]
S4C_RATIO = f"≈ ₹{round(gender['regular'] * 100)} PER ₹100"
S4C_RATIO_SUB = (f"{rs(r25['f'])} ÷ {rs(r25['m'])} = {gender['regular']:.2f}", COMPUTED)
assert S4C_RATIO == "≈ ₹76 PER ₹100" and S4C_RATIO_SUB[0] == "₹18,353 ÷ ₹24,217 = 0.76"
S4C_GROUP = "GROUP AVERAGES"                                              # lit on "group" (line 59)
S4C_DIFF = "DIFFERENT JOBS, PLACES, HOURS"                                # lit AFTER line 59 (which says these words)
S4C_NOT = "NOT “EQUAL WORK, LESS PAY”"                                    # line 61 says "does not show unequal pay for the same work"
S4C_HOURS_HEAD = "HOURS ACTUALLY WORKED A WEEK"
HRS = HOURS_PER_WEEK_2025
S4C_HOURS = (("WOMEN", HRS["regular_f"], f"{HRS['regular_f']} HOURS"), ("MEN", HRS["regular_m"], f"{HRS['regular_m']} HOURS"))
assert [h_[2] for h_ in S4C_HOURS] == ["42.9 HOURS", "50.8 HOURS"]
S4C_CELLS = 52                                                            # cells laid out per row (1 cell = 1 hour)
assert HRS["regular_m"] < S4C_CELLS
S4C_MORE = f"+{HRS['regular_m'] - HRS['regular_f']:.1f} HOURS"
assert S4C_MORE == "+7.9 HOURS"                                           # PIB "7.9 hours"; the voice "about eight more hours"
S4C_CELL = "1 CELL = 1 HOUR · PLFS 2025 · STATEMENT 14"
S4C_PERHOUR_HEAD = "PER HOUR"
S4C_PERHOUR = f"≈ ₹{round(per_hour_ratio_regular * 100)} PER ₹100"
S4C_PERHOUR_SUB = ("EARNINGS ÷ HOURS, EACH GROUP · COMPUTED", "ROUGH: PAY AND HOURS ARE SEPARATE QUESTIONS")
assert S4C_PERHOUR == "≈ ₹90 PER ₹100" and round((1 - per_hour_ratio_regular) * 100) == 10   # "roughly ten percent"
assert abs((r25["f"] / HRS["regular_f"]) / (r25["m"] / HRS["regular_m"]) - per_hour_ratio_regular) < 1e-12

# ---------------------------------------------------------------- 4D · PAPERWORK: three 100-cell squares (lines 62-63)
S4D_HEAD = "PAPERWORK · NON-FARM SALARIED EMPLOYEES"
S4D_SUB = "1 CELL = 1% OF EMPLOYEES · 2025"
C25 = CONDITIONS[2025]
S4D_SQ = (("NO WRITTEN CONTRACT", C25["no_written_contract"]), ("NO PAID LEAVE", C25["no_paid_leave"]),
          ("NO SOCIAL SECURITY", C25["no_social_security"]))
S4D_VAL = tuple(pct(v) for _n, v in S4D_SQ)
assert S4D_VAL == ("58.2%", "47.3%", "51.7%")
S4D_SS_NOTE = "NO SOCIAL SECURITY: NONE OF PF/PENSION, GRATUITY, HEALTH/MATERNITY"   # "any specified social security benefit" (TRUE_SCALE)
S4D_SRC = f"PLFS 2025 · STATEMENT 10 · NON-AGRICULTURE · JAN-DEC 2025 · RELEASED {dmy(SURVEY_2025['released'])}"

# ---------------------------------------------------------------- 4E · THE RULES: the Labour Codes (lines 64-66)
S4E_HEAD = "THE LABOUR CODES"
S4E_FORCE = ("LABOUR CODES", f"IN FORCE {dmy(CODE_ON_WAGES['in_force'])}")   # the date lands on "twenty-first"
assert S4E_FORCE[1] == "IN FORCE 21 NOV 2025" and "21 NOV 2025" in SRC_CODES
S4E_LETTER = "EVERY WORKER: AN APPOINTMENT LETTER"
S4E_LETTER_NOTE = f"{ILLUSTRATION} · A GENERIC LETTER · NO REAL TEXT"
assert "Mandatory appointment letters to all workers" in _DOC
S4E_FLOOR_HEAD = "THE FLOOR WAGE"
S4E_RULES = f"RULES OF {dmy(CODE_ON_WAGES['central_rules'])}"
S4E_FLOOR = (SRC_RULES, "BASED ON MINIMUM LIVING STANDARDS", "A METHOD, NOT AN AMOUNT")
assert S4E_RULES == "RULES OF 8 MAY 2026" and S4E_RULES in SRC_RULES and CODE_ON_WAGES["floor_wage_amount"] is None
assert "based on minimum living standards" in _DOC and "The Rules do not specify the exact norms" in _DOC
S4E_CODES = SRC_CODES                                                     # "CODE ON WAGES · IN FORCE 21 NOV 2025": after line 65
S4E_OLD_HEAD = "THE EARLIER FLOOR"                                        # line 66 says "the old floor"
S4E_OLD = (rs(NFLMW_RS_PER_DAY), "A DAY")
S4E_OLD_SUB = SRC_NFLMW
assert S4E_OLD == ("₹176", "A DAY") and S4E_OLD_SUB == "NON-STATUTORY · AS STATED MARCH 2021" and "Rs.176/- per day" in _DOC
S4E_PLATES = (dmy(CODE_ON_WAGES["in_force"]), dmy(CODE_ON_WAGES["central_rules"]), "MAR 2021")
S4E_ROW1 = ("LABOUR CODES IN FORCE", "APPOINTMENT LETTERS · A FLOOR WAGE")
assert S4E_PLATES == ("21 NOV 2025", "8 MAY 2026", "MAR 2021") and "17 Mar 2021" in _DOC

# ---------------------------------------------------------------- 4F · NEXT: V (line 67)
S4F_HEAD = "WHAT MOVES EARNINGS · SALARIED, 2025"
S4F_RECAP = (("PLACE", f"CITIES {S4A_RATIO} VILLAGES"), ("JOB", f"TOP GROUP {S4B_RATIO} LOWEST"),
             ("GENDER", f"{S4C_RATIO} · GROUP AVERAGES"), ("PAPERWORK", f"{S4D_VAL[0]} NO WRITTEN CONTRACT"))
S4F_NOTE = f"RATIOS {COMPUTED} · PLFS 2025 · JAN-DEC 2025"
S4F_MIRROR = f"TAX RETURNS · {ILLUSTRATION}"
S4F_NEXT = f"NEXT: V · {CHAPTERS[5][1]}"
assert S4F_NEXT == "NEXT: V · THE TAX MIRROR"

# ---------------------------------------------------------------- 5A · MOST NEVER FILE (line 68): no share is computed
S5A_HEAD = "WHO FILES A RETURN?"
S5A_GRID = f"100 WORKERS · {UNIT}"
S5A_MOST = "MOST NEVER FILE"
S5A_NOTE = ("RETURNS ARE COUNTED AS RETURNS, NOT WORKERS", "DIFFERENT COUNTS, DIFFERENT YEARS · NO SHARE COMPUTED")
S5A_LANE = "TAX RETURNS"

# ---------------------------------------------------------------- 5B · THE WINDOW OF RETURNS (lines 69-72), AY 2021-22
S5B_HEAD = "INDIVIDUAL TAX RETURNS"
S5B_SUB = SRC_ITR                                                         # INCOME TAX DEPT · AY 2021-22 · RELEASED OCT 2023
S5B_ROWS = (("AY 2013-14", ITR["individual_returns_ay2013_14"], crore(ITR["individual_returns_ay2013_14"])),
            ("AY 2021-22", ITR["individual_returns_ay2021_22"], crore(ITR["individual_returns_ay2021_22"])))
assert [r_[2] for r_ in S5B_ROWS] == ["3.36 CRORE", "6.37 CRORE"]
S5B_UP = f"≈ +{round(itr_growth * 100)}%"
S5B_UP_SUB = f"{S5B_ROWS[1][2].split()[0]} ÷ {S5B_ROWS[0][2]} = {1 + itr_growth:.2f} · {COMPUTED}"
assert S5B_UP == "≈ +90%" and S5B_UP_SUB == "6.37 ÷ 3.36 CRORE = 1.90 · COMPUTED"
S5B_PART = crore(ITR["upto_5_lakh_gti_ay2021_22"])
S5B_PART_LAB = f"₹{round(5 * LAKH / LAKH)} LAKH OR LESS A YEAR"
S5B_PART_PCT = f"{pct(itr_upto5_share * 100)} OF THESE RETURNS · {COMPUTED}"
assert (S5B_PART, S5B_PART_LAB) == ("3.47 CRORE", "₹5 LAKH OR LESS A YEAR") and S5B_PART_PCT.startswith("54.5% ")
S5B_REST = "MORE THAN ₹5 LAKH"
S5B_MEASURE = ("GROSS TOTAL INCOME DECLARED", "ONE RETURN ≠ ONE WORKER")          # lit after line 71 (which says the measure)
S5B_WINDOW = "RETURNS"
S5B_CARD_HEAD = "INCOME TAX DEPT · ITR DATA · 26 OCT 2023"
S5B_CARD = _card(["This range of income includes individuals having income", "below taxable limit who may not be filing returns."])
assert "26 Oct 2023" in _DOC

# ---------------------------------------------------------------- 5C · THE AVERAGE DECLARED; THE TOP (lines 73-74)
S5C_HEAD = "AVERAGE GROSS TOTAL INCOME"
S5C_SUB = "INDIVIDUAL RETURNS · AY 2021-22 · RELEASED OCT 2023"
S5C_AVG = ("≈ " + lakh(ITR["avg_gti_ay2021_22"], 0), "A YEAR")
assert S5C_AVG == ("≈ ₹7 LAKH", "A YEAR")
S5C_STAMP = "FILERS ONLY"
S5C_FORM = f"A RETURN · {ILLUSTRATION} · NO REAL TEXT"
S5C_AVG_NOTE = "AN AVERAGE, NOT A MEDIAN · ONLY PEOPLE WHO FILED"
S5C_TOP_HEAD = "THE TOP"
_top = CRORE_PLUS_FILERS["AY 2023-24 (to 31 Dec 2023)"]
S5C_TOP = ("OVER", f"{_top / LAKH:.2f} LAKH")
S5C_TOP_LAB = ("PEOPLE DECLARING", "MORE THAN ₹1 CRORE A YEAR")
S5C_TOP_SRC = SRC_CRORE                                                   # INCOME TAX DEPT · AY 2023-24 · TO 31 DEC 2023
assert S5C_TOP == ("OVER", "2.16 LAKH") and "AY 2023-24" in S5C_TOP_SRC
S5C_TOP_NOTE = "AY 2023-24: NOT COMBINED WITH AY 2021-22"
S5C_AVG_NOTE2 = ("AN AVERAGE, NOT A MEDIAN", "ONLY PEOPLE WHO FILED")
S5C_SCALE = ("₹ DECLARED A YEAR", "ONE SCALE FROM ₹0")
S5C_SCALE_TOP = "₹1 CRORE"
S5C_SCALE_AVG = S5C_AVG[0]
assert CRORE / ITR["avg_gti_ay2021_22"] > 14          # the ₹1 crore line sits over 14× the average on the scale

# ---------------------------------------------------------------- 5D · THE TAX LINE (lines 75-77)
S5D_HEAD = "EARNINGS VS TAXABLE INCOME"
S5D_SUB = "₹ A MONTH · ONE SCALE FROM ₹0 · DIFFERENT CONCEPTS"
_limit_m = ZERO_TAX_LIMIT["new_regime"] / 12
S5D_ROWS = (("SALARIED AVERAGE · EARNINGS, 2025", r25["p"], rs(r25["p"])),
            ("NIL-TAX LIMIT · TAXABLE INCOME", _limit_m, rs(_limit_m)))
assert [r_[2] for r_ in S5D_ROWS] == ["₹22,699", "₹1,00,000"]
S5D_YEAR = (lakh(ZERO_TAX_LIMIT["new_regime"], 0), "A YEAR")
S5D_DIV = f"{S5D_YEAR[0]} ÷ 12 = {rs(_limit_m)} A MONTH"
assert S5D_YEAR == ("₹12 LAKH", "A YEAR") and S5D_DIV == "₹12 LAKH ÷ 12 = ₹1,00,000 A MONTH"
S5D_RATIO = _x(tax_free_vs_salary)
S5D_RATIO_SUB = (f"{rs(_limit_m)} ÷ {rs(r25['p'])}", COMPUTED)
S5D_TILES = int(tax_free_vs_salary)
assert S5D_RATIO == "≈ 4.4×" and S5D_TILES == 4
S5D_LINE = "NIL-TAX LIMIT"
S5D_DATE = "NEW REGIME · TAX YEARS 2025-26 AND 2026-27"                  # shown from the end of line 75 (which says the years)
assert all(p_ in SRC_TAX for p_ in ("NEW REGIME", "TAX YEARS 2025-26 AND 2026-27")) and ZERO_TAX_LIMIT["from_fy"] == "2025-26"
S5D_SAL = f"SALARIED TAXPAYERS: {lakh(ZERO_TAX_LIMIT['salaried_with_std_deduction'])} WITH THE STANDARD DEDUCTION"
assert S5D_SAL == "SALARIED TAXPAYERS: ₹12.75 LAKH WITH THE STANDARD DEDUCTION"
S5D_SRC = f"TAX LINE: UNION BUDGET 2025-26, 1 FEB 2025 · EARNINGS: {SRC_PLFS}"
assert "1 Feb 2025" in _DOC and "Rs.1 lakh per month" in _DOC
S5D_TICKS = [(v, rs(v)) for v in (0, 50_000, 1_00_000)]

# ---------------------------------------------------------------- 5E · THE MIRROR (line 78)
S5E_HEAD = "A MIRROR OF THE FILERS"
S5E_MIRROR = "IN THE MIRROR: RETURNS"
S5E_GRID = "100 WORKERS · 3 WORLDS · 3 UNITS"
S5E_NOTE = "MOST OF THE 100 ARE NOT IN IT"                                # line 68: "most workers never file"

# ---------------------------------------------------------------- 5F · NEXT: VI (line 79)
S5F_HEAD = "FROM FIGURES TO QUESTIONS"
S5F_RACK = "5 QUESTIONS · 3 HABITS · NOT ADVICE"
S5F_RECAP = ("RETURNS: FILERS ONLY", f"THE TOP: {S5C_TOP[0]} {S5C_TOP[1]} · AY 2023-24", f"TAX LINE {S5D_RATIO} · {COMPUTED}")
S5F_NEXT = f"NEXT: VI · {CHAPTERS[6][1]}"
assert S5F_NEXT == "NEXT: VI · QUESTIONS TO ASK"

# ---------------------------------------------------------------- U5 (the payoff plates after V): stage 1's accent plate compared
# "₹12 LAKH" (a year) with "THE AVERAGE SALARY" (₹22,699 a month) without the unit or the concepts; the override keeps the
# kicker and the line and says what 4.4× compares (the nil-tax limit a month vs salaried earnings a month). U4 keeps stage 1's.
PAYOFF_OVERRIDE.update({5: ("CLOSED · V · THE TAX MIRROR", "RETURNS MIRROR THE FILERS",
                            f"NIL-TAX LIMIT {S5D_RATIO} SALARIED EARNINGS · {COMPUTED}")})
assert PAYOFF_OVERRIDE[5][2] == "NIL-TAX LIMIT ≈ 4.4× SALARIED EARNINGS · COMPUTED" and 2 in PAYOFF_OVERRIDE
