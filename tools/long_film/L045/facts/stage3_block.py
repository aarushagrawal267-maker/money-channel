# ======================================================================================================================
# ============================== THE STAGE-3 BLOCK (2 Jan 2027 UTC): chapters IV and V (lines 48-71) ===================
# Built ONLY from the MODEL BLOCK, the FILM BLOCK and the STAGE-2 BLOCK above (no new research). Every on-screen string of
# chapters IV-V that carries a figure is computed and asserted here; chapters/ch04.py and ch05.py read them as F.NAME.
# (insert_block45_s3.py)
# ======================================================================================================================
# ---------------------------------------------------------------- IV · 4A (lines 48-49): Experian's average new loan; the formula once
S4A_HEAD = "THE AVERAGE LOAN"
S4A_SLIP = ("EXPERIAN · Q3 2026", "NEW VEHICLES · AVERAGES", f"RELEASED {dmy(EXPERIAN_RELEASED)}")
S4A_ROWS = [("AMOUNT", usd(q3["new_loan"])), ("RATE · APR", f"{q3['new_rate']:.2f}%"), ("TERM", f"{q3['new_term']:.1f} MONTHS")]
assert S4A_ROWS == [("AMOUNT", "$43,898"), ("RATE · APR", "6.36%"), ("TERM", "69.3 MONTHS")]      # 48 "$43,898"; 49 "6.36 ... about 69"
assert S4A_SLIP[2] == "RELEASED 3 DEC 2026" and SRC_EXP.endswith(S4A_SLIP[2])
# the formula once (CARE: "payment = P x r / (1 - (1 + r)^-n), r = APR / 12"): runs of a FormulaStrip, the exponent raised
S4A_FORM_HEAD = "THE STANDARD LOAN FORMULA"
S4A_FORM = (("PAYMENT =", 1.0, 0.0),)
S4A_FORM2 = (("P × r ÷ (1 − (1 + r)", 1.0, 0.0), ("−n", 0.64, -0.46), (")", 1.0, 0.0))     # dy in units of the strip's size
S4A_FORM_KEY = ("P = THE AMOUNT BORROWED", "r = APR ÷ 12 · n = MONTHS")
assert "A = P r / (1 - (1 + r)^-n), r = APR / 12" in payment.__doc__
assert "Formula shown once: payment = P x r / (1 - (1 + r)^-n), r = APR / 12" in " ".join(CARE.split())
_r = APR / 12
assert all(abs(LOAN * _r / (1 - (1 + _r) ** -n) - LOAN_GRID[n]["payment"]) < 1e-9 for n in TERMS)   # the strip's formula IS payment()

# ---------------------------------------------------------------- 4B (lines 50-51): term shares, three dated 100% tapes (never a line)
S4B_HEAD = "LOAN TERMS · NEW VEHICLES"
S4B_YEARS = (2024, 2025, 2026)
S4B_ROW = {y: f"Q3 {y}" for y in S4B_YEARS}
S4B_BUCKETS = _TERMS                                                       # Experian's own buckets (months), slide 48
S4B_BUCKET_LABEL = {"1-48": "1–48", "49-60": "49–60", "61-72": "61–72", "73-84": "73–84", "85+": "85+"}
S4B_KEY_HEAD = "TERM, MONTHS:"
S4B_SHARE = {y: dict(EXP_TERMS["new"][y]) for y in S4B_YEARS}
S4B_LONG = {y: S4B_SHARE[y]["73-84"] + S4B_SHARE[y]["85+"] for y in S4B_YEARS}          # longer than 72 months
S4B_LONG_FIG = {y: f"{v:.1f}%" for y, v in S4B_LONG.items()}
S4B_LONG_LABEL = "73+ MONTHS"                                              # Experian: "Growth occurring 73+ month loans"
S4B_NOTE = "% OF NEW-VEHICLE LOANS BY TERM · Q3 OF EACH YEAR · EACH ROW = 100%"
S4B_SRC_LINES = ("EXPERIAN", "Q3 2026 REPORT", "TERMS: Q3 2024-26", "RELEASED 3 DEC 2026")
assert S4B_LONG_FIG == {2024: "29.0%", 2025: "31.1%", 2026: "35.5%"}
assert abs(S4B_LONG[2026] - new_over_72) < 1e-9 and abs(S4B_LONG[2024] - new_over_72_2024) < 1e-9    # 50 "35.5"; 51 "29"
assert all(abs(sum(S4B_SHARE[y].values()) - 100) <= 0.02 for y in S4B_YEARS) and "73+ month loans" in _DOC
assert S4B_LONG[2026] > 100 / 3                                            # 50 "more than a third"

# ---------------------------------------------------------------- 4C (line 52): about 1 in 5 NEW-vehicle LOAN payments are $1,000+
# Experian Q3 2026, slide 39, the "Loan" row (not leases, not "all new"): 19.08%. Edmunds' 19.1% / 21.2% are SECOND and not used.
S4C_HEAD = "PAYMENT SIZE · NEW LOANS"                                  # no figure before "thousand" (the note lands on it)
S4C_SHARE = EXP_PAY_DIST["Loan"]["$1,000+"]
S4C_FIG = f"{S4C_SHARE:.1f}%"
S4C_ONE_IN = "≈ 1 IN 5"
S4C_NOTE = ("EXPERIAN · Q3 2026 · NEW-VEHICLE LOAN PAYMENTS OF $1,000+", "1 SQUARE = 1% OF PAYMENTS · LOANS ONLY, NOT LEASES")
S4C_SRC_LINES = ("EXPERIAN", "Q3 2026", "LOANS, NOT LEASES", "RELEASED 3 DEC 2026")
assert S4C_SHARE == 19.08 and S4C_FIG == "19.1%" and round(S4C_SHARE) == 19 and 0.18 < S4C_SHARE / 100 < 0.22   # 52 "about one in five"
assert "Over 19% of loan payments" in _DOC

# ---------------------------------------------------------------- 4D (lines 53-58): the loan grid, ILLUSTRATION (same rate, every term)
# payments on the MONTHLY tape measure (white tape, 2.0 px per dollar, F.UNIT); the total interest over the whole loan on its OWN
# axis (a steel rule, said on screen). The 60-month row is not spoken: it lands with no word between lines 54 and 55.
S4D_HEAD = A_HEAD
S4D_TERMS = TERMS
S4D_TERM_LABEL = {n: f"{n} MO" for n in TERMS}
S4D_PAY = {n: LOAN_GRID[n]["payment"] for n in TERMS}
S4D_INT = {n: LOAN_GRID[n]["interest"] for n in TERMS}
S4D_PAY_FIG = {n: usd(round(v)) for n, v in S4D_PAY.items()}
S4D_INT_FIG = {n: usd(round(v)) for n, v in S4D_INT.items()}
S4D_INT_HEAD = "TOTAL INTEREST · WHOLE LOAN"
S4D_INT_AXIS_MAX = 12_000
S4D_INT_TICK = lambda v: usd(v)                                           # the steel rule's labels ($2,000 ...)
S4D_ILL = ILLUSTRATION
S4D_SAME = f"SAME {q3['new_rate']:.2f}% RATE, EVERY TERM"                 # rule 5: line 53 says "one rate for every term"
S4D_DIFFER = "ACTUAL RATES DIFFER"                                      # rule 5: line 53 says "real rates vary"
S4D_NOFEES = "NO FEES OR TAXES FINANCED"
S4D_SRC_LINES = ("EXPERIAN", "Q3 2026", f"{usd(LOAN)} · {q3['new_rate']:.2f}%")
S4D_DROP = round(S4D_PAY[48]) - round(S4D_PAY[84])
S4D_EXTRA = round(S4D_INT[84]) - round(S4D_INT[48])
S4D_DROP_TXT = f"−{usd(S4D_DROP)} A MONTH · {COMPUTED}"
S4D_B = (LOOPS[1][1] + " " + LOOPS[1][2], f"INTEREST: +{usd(S4D_EXTRA)}", "84 VS 48 MONTHS · ILLUSTRATION")   # answer B
assert S4D_PAY_FIG == {48: "$1,038", 60: "$856", 72: "$735", 84: "$649"}                                 # 54-56 (60: no word)
assert S4D_INT_FIG == {48: "$5,936", 60: "$7,464", 72: "$9,022", 84: "$10,609"}                          # 54-57 (60: no word)
assert S4D_DROP == 389 == round(pay_drop_84_vs_48) and S4D_DROP == 1_038 - 649                          # 56 "$389 less than on 48"
assert S4D_EXTRA == 4_673 == round(extra_84_vs_48) and S4D_EXTRA == 10_609 - 5_936                      # 57 "$4,673 more"
assert S4D_DROP_TXT == "−$389 A MONTH · COMPUTED" and S4D_B == ("SMALLER PAYMENT, BIGGER WHAT?", "INTEREST: +$4,673",
                                                                "84 VS 48 MONTHS · ILLUSTRATION")
assert S4D_SAME == "SAME 6.36% RATE, EVERY TERM" and S4D_SRC_LINES[2] == "$43,898 · 6.36%"
assert max(S4D_INT.values()) < S4D_INT_AXIS_MAX and max(S4D_PAY.values()) < A_AXIS_MAX
assert "No fees, taxes or add-ons financed" in " ".join(CARE.split())

# ---------------------------------------------------------------- 4E (line 59): value vs balance, ILLUSTRATION at YEAR MARKS ONLY
# value = KBB's Nov 2026 ATP x KBB's value-left table; owed = Experian's average loan at 6.36% over 84 months (and 48). Separate
# marks per year (never a curve). Cushion = value - owed (84 months), COMPUTED.
S4E_HEAD = "VALUE VS LOAN BALANCE"
S4E_YEARS = (1, 2, 3, 4, 5)
S4E_ROW = {y: f"YEAR {y}" for y in S4E_YEARS}
S4E_VALUE = {y: VALUE_VS_BALANCE[y]["value"] for y in S4E_YEARS}
S4E_OWED84 = {y: VALUE_VS_BALANCE[y]["owed_84"] for y in S4E_YEARS}
S4E_OWED48 = {y: VALUE_VS_BALANCE[y]["owed_48"] for y in S4E_YEARS}
S4E_CUSHION = {y: CUSHION[y]["m84"] for y in S4E_YEARS}
S4E_CUSHION_FIG = {y: "+" + usd(round(v)) for y, v in S4E_CUSHION.items()}
S4E_KEY = ("VALUE", "OWED · 84-MONTH LOAN", "OWED · 48-MONTH LOAN")
S4E_CUSHION_KEY = "+$ = VALUE − OWED (84 MO)"
S4E_NOTE = (f"{ILLUSTRATION} · {COMPUTED}", "YEAR MARKS ONLY", "AVERAGE PRICE AND LOAN", "KBB AVERAGE DEPRECIATION", "NO TAXES OR FEES FINANCED")
S4E_PAID = "48 MO: PAID OFF BY YEAR 4"
S4E_SRC_LINES = ("KBB PRICE, NOV 2026", f"PUB. {dmy(ATP['Nov 2026']['released'])}", "EXPERIAN Q3 2026 LOAN")   # sources (no figure: dated)
S4E_AXIS_MAX = 50_000
assert S4E_CUSHION_FIG == {1: "+$4,161", 2: "+$3,510", 3: "+$3,729", 4: "+$5,352", 5: "+$8,404"}
assert all(S4E_CUSHION[y] > 0 for y in S4E_YEARS) and all(S4E_OWED48[y] == 0 for y in (4, 5))             # above water, on average
assert all(S4E_OWED48[y] < S4E_OWED84[y] < S4E_VALUE[y] for y in (1, 2, 3))
assert [round(S4E_VALUE[y]) for y in S4E_YEARS] == [42_916, 36_786, 31_166, 26_567, 22_991]
assert [round(S4E_OWED84[y]) for y in S4E_YEARS] == [38_755, 33_275, 27_437, 21_216, 14_587]
assert max(S4E_VALUE.values()) < S4E_AXIS_MAX and S4E_SRC_LINES[1] == "PUB. 9 DEC 2026" and SRC_KBB.endswith("9 DEC 2026")
assert all(len(s) <= 21 for s in S4E_SRC_LINES)
assert all(abs(S4E_VALUE[y] - ATP_LATEST * KBB_LEFT[y]) < 1e-6 for y in S4E_YEARS)

# ---------------------------------------------------------------- 4F (lines 60-61): a possible shortfall (no figure, no lender)
S4F_HEAD = "SOLD OR TRADED EARLY?"
S4F_OWED = "STILL OWED"
S4F_VALUE = "WHAT THE CAR FETCHES"
S4F_SHORT = "SHORTFALL?"
S4F_NEXTLOAN = "NEXT LOAN"
S4F_NOTE = ("IF THE CAR FETCHES LESS THAN IS STILL OWED", "A POSSIBILITY, NOT AN AVERAGE · NOT TO SCALE")
S4F_NEXT = "NEXT: V · THE BUDGET · USED OR NEW"
assert not any(ch.isdigit() for ch in " ".join((S4F_HEAD, S4F_OWED, S4F_VALUE, S4F_SHORT, S4F_NEXTLOAN) + S4F_NOTE))   # no figure

# ---------------------------------------------------------------- V · 5A (lines 62-63): BLS 2025, every $100 of household spending
S5A_HEAD = "EVERY $100 SPENT · 2025"
_other = round(100 - sum(BLS_SHARES_2025.values()), 1)
S5A_CATS = [("HOUSING", BLS_SHARES_2025["Housing"]), ("TRANSPORTATION", BLS_SHARES_2025["Transportation"]),
            ("FOOD", BLS_SHARES_2025["Food"]), ("PERSONAL INSURANCE + PENSIONS", BLS_SHARES_2025["Personal insurance and pensions"]),
            ("HEALTHCARE", BLS_SHARES_2025["Healthcare"]), ("ALL OTHER · COMPUTED", _other)]
S5A_CAT_FIG = [f"{v:.1f}%" for _n, v in S5A_CATS]
S5A_TRANS_FIG = f"{transport_share * 100:.1f}%"
S5A_YEAR = usd(ce["transport"])
S5A_YEAR_SUB = "A YEAR · TRANSPORTATION"
S5A_MONTH = f"≈ {usd(round(transport_monthly))} / MONTH"                 # (make_beats: "124 A MONTH" would match the caption)
S5A_MONTH_SUB = f"{usd(ce['transport'])} ÷ 12 · {COMPUTED}"
S5A_RANK = "#2 AFTER HOUSING"                                              # rule 5: line 63 says "second only to housing"
S5A_CU = "AVERAGE OF ALL HOUSEHOLDS (CONSUMER UNITS)"
S5A_GRID = "1 SQUARE = 1% OF SPENDING"
S5A_SRC_LINES = ("BLS", "CONSUMER EXPENDITURE", "SURVEY · 2025", f"RELEASED {dmy(BLS_CE_RELEASED)}")
S5A_SRC_LINES2 = ("BLS", "CONSUMER EXPENDITURE", "SURVEY · 2025", "ALL HOUSEHOLDS", "(CONSUMER UNITS)", f"RELEASED {dmy(BLS_CE_RELEASED)}")
assert _other == 16.3 and abs(sum(v for _n, v in S5A_CATS) - 100) < 1e-9                                    # ALL OTHER = 100 - the five
assert S5A_CAT_FIG == ["33.9%", "16.5%", "13.0%", "12.4%", "7.9%", "16.3%"] and S5A_TRANS_FIG == "16.5%"     # 62
assert (S5A_YEAR, S5A_MONTH) == ("$13,492", "≈ $1,124 / MONTH") and round(ce["transport"] / 12) == 1_124    # 63
assert sorted(BLS_SHARES_2025, key=BLS_SHARES_2025.get)[-2] == "Transportation"                              # 63 "#2"
assert "all consumer units" in _DOC and S5A_SRC_LINES[3] == "RELEASED 29 OCT 2026" and SRC_BLS.endswith("29 OCT 2026")

# ---------------------------------------------------------------- 5B (line 64): what the average covers (explained BEFORE compared)
S5B_HEAD = "WHAT THE AVERAGE COVERS"
S5B_PARTS = [("VEHICLE PURCHASES", ce["veh_purchases"]), ("GASOLINE + OTHER FUELS", ce["gas_fuels"]),
             ("OTHER VEHICLE EXPENSES", ce["other_veh"]), ("PUBLIC + OTHER TRANSPORTATION", ce["public"])]
S5B_PART_FIG = [usd(v) for _n, v in S5B_PARTS]
S5B_OTHER_SUB = "(INSURANCE, REPAIRS, LEASES, LICENSES, FINANCE)"
S5B_TOTAL = usd(ce["transport"])
S5B_TOTAL_SUB = "BLS · 2025 · A HOUSEHOLD'S TRANSPORTATION"
S5B_ROUND = "BLS'S PARTS AS PUBLISHED (ROUNDED)"
S5B_ALL = "ALL HOUSEHOLDS (CONSUMER UNITS) · NEW AND OLD VEHICLES"      # rule 5: line 64 says "every household, new cars and old"
S5B_VEH = f"{BLS_VEHICLES_PER_CU} VEHICLES PER HOUSEHOLD"
S5B_HAVE = f"{BLS_WITH_VEHICLE_PCT}% HAVE ONE OR MORE"
S5B_PURCH = "MANY BOUGHT NO VEHICLE THAT YEAR"
S5B_AXIS_MAX = 14_000
assert abs(sum(v for _n, v in S5B_PARTS) - ce["transport"]) <= 2 and sum(v for _n, v in S5B_PARTS) == 13_490   # BLS rounding ($2)
assert S5B_PART_FIG == ["$5,023", "$2,503", "$4,765", "$1,199"] and S5B_VEH == "1.9 VEHICLES PER HOUSEHOLD"       # 64 "1.9"
assert abs(ce["other_veh"] - (ce["insurance"] + ce["maint"] + ce["rent_lease_lic"] + ce["finance"])) <= 1
assert "many with no purchase that year" in " ".join(CARE.split()) and "At least one vehicle owned or leased" in _DOC

# ---------------------------------------------------------------- 5C (line 65): one new car (AAA) beside a household (BLS): DIFFERENT
# MEASURES, never one sum; the point is the size (AAA's full cost of ONE new car vs all a household spent on transport in 2025)
S5C_HEAD = "ONE CAR · ONE HOUSEHOLD"
S5C_ROWS = [("AAA 2026 · NEW CAR", AAA_TOTAL, AAA_ASSUME, "FULL COST, PER YEAR"),
            ("BLS 2025 · HOUSEHOLD", ce["transport"], "ALL ITS VEHICLES, FUEL, INSURANCE, FARES", "CASH SPENT, PER YEAR")]
S5C_FIG = [usd(v) for _n, v, _a, _b in S5C_ROWS]
S5C_RATIO = f"≈ {aaa_vs_household_transport * 100:.0f}%"
S5C_RATIO_SUB = f"{usd(AAA_TOTAL)} ÷ {usd(ce['transport'])} · {COMPUTED}"
S5C_AAA_LINES = A_COST_SRC_LINES
S5C_BLS_LINES = ("BLS · 2025", "CONSUMER", "EXPENDITURES", dmy(BLS_CE_RELEASED))
S5C_DIFF = A_NOTSUM                                                        # "TWO DIFFERENT MEASURES · NOT A SUM" (1A's words)
S5C_AXIS_MAX = 14_000
assert S5C_FIG == ["$12,863", "$13,492"] and S5C_RATIO == "≈ 95%" and 0.9 < aaa_vs_household_transport < 1.0   # 65 "about as much"
assert S5C_DIFF == "TWO DIFFERENT MEASURES · NOT A SUM" and all(len(s) <= 12 for s in S5C_BLS_LINES + S5C_AAA_LINES)

# ---------------------------------------------------------------- 5D (lines 66-67): used vs new, ILLUSTRATION: every assumption on a receipt
S5D_HEAD = "USED OR NEW · ILLUSTRATION"
S5D_TAG_NEW = ("NEW · AAA 2026", f"AVERAGE MSRP {usd(AAA_MSRP)}")
S5D_TAG_USED = ("3 YEARS OLD", "SAME CAR TYPE")          # rule 5: line 67 says "the same type of car"
S5D_RECEIPTS = [
    ("USED: 3 YEARS OLD", f"{round(KBB_LEFT[USED_AGE] * 100)}% OF NEW LEFT (KBB)", f"× {usd(AAA_MSRP)} AAA MSRP",
     f"= {usd(round(USED_PRICE))} · {COMPUTED}"),
    ("VALUE, YEARS 6-8:", "KBB'S YEAR-5 PACE", "CONTINUED · ASSUMED"),
    (f"USED LOAN: {q3['used_rate']:.2f}%", "EXPERIAN · Q3 2026", "5 YEARS · 15% DOWN"),
    ("INSURANCE, FUEL,", "LICENSE + TAXES:", "SAME · ASSUMED"),
    ("REPAIRS: AAA'S", "NEW-CAR FIGURE", "× 1, 1.5, 2 · ASSUMED"),
    ("BOTH: 5 YEARS,", f"{AAA_MILES:,} MILES", "NEW = AAA 2026"),
]
assert S5D_RECEIPTS[0][1:] == ("61% OF NEW LEFT (KBB)", "× $39,376 AAA MSRP", "= $24,019 · COMPUTED") and USED_AGE == 3   # 67 "three"
assert round(USED_PRICE) == 24_019 and abs(USED_PRICE - 0.61 * AAA_MSRP) < 1e-6
assert S5D_RECEIPTS[2][0] == "USED LOAN: 11.16%" and abs(USED_LOAN - 0.85 * USED_PRICE) < 1e-9          # AAA's 5 years, 15% down
assert abs(_pace - KBB_LEFT[5] / KBB_LEFT[4]) < 1e-12 and S5D_RECEIPTS[5][1] == "75,000 MILES"           # 67 "five ... 75,000"
assert all(len(s) <= 21 for r in S5D_RECEIPTS for s in r)                                               # a receipt line at w 930

# ---------------------------------------------------------------- 5E (lines 68-70): the stacked 5-year tapes, the repair block grows
# per-5-year axis ($0-$70,000, said on screen) in II's six colours and F.PART_ORDER (depreciation charcoal, named since III).
S5E_HEAD = "5-YEAR TOTALS"
S5E_UNIT = "1 TAPE SEGMENT = $5,000 · OVER 5 YEARS"
S5E_SEG = 5_000.0
S5E_AXIS_MAX = 70_000
S5E_MULTS = (1.0, 1.5, 2.0)
S5E_NEW = {k: AAA_PARTS[k] * AAA_YEARS for k in PART_ORDER}                # AAA's parts x 5 (the tape; the figure is AAA's total x 5)
S5E_USED = {m: {"Insurance": W["ins"] * AAA_YEARS, "Fuel": W["fuel_c"] / 100 * AAA_MILES, "Maintenance, repair, tires": MAINT_NEW_5Y * m,
                "Finance charges": USED_FIN_5Y, "Licence, registration, taxes": W["lrt"] * AAA_YEARS, "Depreciation": USED_DEP_5Y}
            for m in S5E_MULTS}
S5E_NEW_FIG = usd(AAA_5Y)
S5E_USED_FIG = {m: usd(round(USED_5Y[m])) for m in S5E_MULTS}
S5E_DEP_FIG = (usd(AAA_DEP_5Y), usd(round(USED_DEP_5Y)))
S5E_INT_FIG = (usd(NEW_FIN_5Y), usd(round(USED_FIN_5Y)))
S5E_DEP_DIFF = f"DEPRECIATION −{usd(round(DEP_SAVING))}"
S5E_INT_DIFF = f"INTEREST +{usd(round(FIN_EXTRA))} · {COMPUTED}"
S5E_DIFF = S5E_DEP_DIFF + " · " + S5E_INT_DIFF
S5E_BOTH = f"BOTH: {AAA_YEARS} YEARS · {AAA_MILES:,} MILES · NEW = AAA 2026"
S5E_GAP = {1.0: f"GAP {usd(round(USED_GAP[1.0]))} · {COMPUTED}", 1.5: f"REPAIRS × 1.5 · GAP {usd(round(USED_GAP[1.5]))} ≈ HALF",
           2.0: f"REPAIRS × 2 · LEVEL ({usd(round(USED_GAP[2.0]))})"}
S5E_REP = {1.5: "× 1.5", 2.0: "× 2"}
S5E_NEW_LABEL = "NEW · AAA 2026"
S5E_USED_LABEL = f"3 YEARS OLD · {ILLUSTRATION}"
S5E_ASSUMED = "REPAIRS × 1, 1.5, 2 · OTHER ASSUMPTIONS AT LEFT"
S5E_C = (LOOPS[2][1] + " " + LOOPS[2][2], "CHEAPER HERE, BY LESS THAN IT LOOKS", f"IT DEPENDS ON REPAIRS · {ILLUSTRATION}")   # answer C
S5E_KEY = [PART_LABEL[k] for k in PART_ORDER]
assert S5E_NEW_FIG == "$64,315" and S5E_USED_FIG == {1.0: "$55,401", 1.5: "$59,800", 2.0: "$64,199"}      # 68, 69, (70: no word)
assert all(abs(sum(S5E_USED[m].values()) - USED_5Y[m]) < 1e-6 for m in S5E_MULTS)                           # the tape = the figure
assert abs(sum(S5E_NEW.values()) - AAA_5Y) <= 2.5                  # AAA's parts x 5 = $64,317.50 (AAA's cents); the figure = AAA's total x 5
assert S5E_DEP_FIG == ("$22,110", "$12,798") and S5E_INT_FIG == ("$5,920", "$6,316")
assert S5E_DIFF == "DEPRECIATION −$9,312 · INTEREST +$396 · COMPUTED" and round(DEP_SAVING, -2) == 9_300   # 69 "about $9,300 ... $396"
assert round(DEP_SAVING) == 22_110 - 12_798 and round(FIN_EXTRA) == 6_316 - 5_920
assert S5E_GAP == {1.0: "GAP $8,914 · COMPUTED", 1.5: "REPAIRS × 1.5 · GAP $4,515 ≈ HALF", 2.0: "REPAIRS × 2 · LEVEL ($116)"}   # 70
assert 0.45 < USED_GAP[1.5] / USED_GAP[1.0] < 0.55 and 0 < USED_GAP[2.0] <= 120                             # "halves"; "gone" (never 0)
assert S5E_C[0] == "USED: REALLY CHEAPER?" and max(USED_5Y.values()) < S5E_AXIS_MAX and AAA_5Y < S5E_AXIS_MAX
assert round(USED_GAP[1.0]) == round(AAA_5Y) - round(USED_5Y[1.0]) and round(USED_GAP[1.5]) == 64_315 - 59_800

# ---------------------------------------------------------------- 5F (line 71): the hand-off to VI
S5F_NEXT = "NEXT: VI · WHAT YOU CAN TAKE"
assert S5F_NEXT.endswith(CHAPTERS[6][1])

# ---------------------------------------------------------------- the U panels of IV and V (the payoff written as a chapter closes)
PAYOFF_OVERRIDE.update({
    4: ("CLOSED · IV · THE LOAN · SAME-RATE ILLUSTRATION", f"84 VS 48 MONTHS: {usd(S4D_DROP)} LESS A MONTH",
        f"ANSWER B: {usd(S4D_EXTRA)} MORE INTEREST"),
    5: ("CLOSED · V · THE BUDGET · USED OR NEW", f"ONE NEW CAR {S5C_RATIO} OF A HOUSEHOLD'S TRANSPORT",
        "ANSWER C: CHEAPER, BY LESS THAN IT LOOKS"),
})
assert PAYOFF_OVERRIDE[4][2] == "ANSWER B: $4,673 MORE INTEREST" and PAYOFF_OVERRIDE[5][1] == "ONE NEW CAR ≈ 95% OF A HOUSEHOLD'S TRANSPORT"
assert set(PAYOFF_OVERRIDE) == {3, 4, 5}
