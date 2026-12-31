# =====================================================================================================================
# ============================== THE STAGE-4 BLOCK (31 Dec 2026): chapter VI and the finale (lines 75-96) =============
# =====================================================================================================================
# Every on-screen string of chapter VI and the finale that is not in the blocks above, computed from the MODEL BLOCK and the
# blocks above and asserted. Quotes and quoted phrases are checked word for word against the research file's docstring
# (_in_doc, defined in the STAGE-2 BLOCK); every source label's date too. No new research; nothing here changes a figure the
# voice says. CARE: living people (C. V. Raman, Puneet Dhawan, Hormazd Sorabjee, R. C. Bhargava) by role and date with their
# own published words only; the market value ONCE, dated, computed, with the disclaimers in the world; the Q2 profit fall
# beside the record; Sorabjee's tax line attributed as his view; the later "people's car" without a name or numbers; the
# rule-5 re-wordings of stage 1's drafts (LESSONS[2], the limits, PAST_RESULTS in the world) are noted where they are made.

# ------------------------------------------------------------------------- dated source labels (stage 4)
SRC_ACI10 = "AUTOCAR INDIA · 13 FEB 2010"                  # [ACI-2010]: not upgraded for BS IV, 13 cities, aspirations, the Alto
SRC_JA14 = "JUST-AUTO (REPORTING PTI) · 10 FEB 2014"       # [PTI-JA-2014]: Raman's words; "considerable investment in re-engineering"
SRC_AFP14 = "TO AFP · DAWN · 9 FEB 2014"                   # [AFP-DAWN-2014]: Puneet Dhawan's words
SRC_DS14 = "DRIVESPARK · 18 FEB 2014"                      # [DRIVESPARK-2014]: 'Firebrick Red', a dealership in Shillong
SRC_SOR13 = "H. SORABJEE · AUTOCAR INDIA · 14 DEC 2013"    # [ACI-SORABJEE-2013]: the tax concessions (his view)
SRC_RES_Q2 = "RESULTS · 27 OCT 2026"                       # [MSIL-Q2FY27]
SRC_NSE = "PRICE: YAHOO FINANCE (NSE DATA) · SHARES: ANNUAL REPORT 2025-26"   # [YF-NSE] [MSIL-AR2026]
assert _in_doc("Autocar India, 13 Feb 2010", "\"India: Maruti Suzuki ends production of the Maruti 800\", 10 Feb 2014 (reports PTI)",
               "AFP, \"Maruti halts Indian car that drove road revolution\", Dawn, 9 Feb 2014", "updated 18 Feb 2014",
               "\"The car that put India on wheels\", Autocar India, 14 Dec 2013", "New Delhi, 27 Oct 2026",
               "Yahoo Finance chart API, MARUTI.NS (exchange \"NSE\")")
assert SRC_PTI23 == "PTI · 14 DEC 2023" and SRC_BHAR22 == "BHARGAVA · AUTOCAR PROFESSIONAL · 14 AUG 2022"

# ------------------------------------------------------------------------- VI · THE END OF THE CAR, AND THE LESSON (lines 75-94)
# 6A (75-76) 2010: rising aspirations and the Alto (Autocar India's words, typed: RECREATION); not upgraded for BS IV, 13 cities
S6A_HEAD = "2010 · LOSING POPULARITY"
S6A_Q = ("In recent years, the 800 has lost popularity due to rising buyer aspirations and its more sophisticated sibling, "
         "the Alto")                                                             # Autocar India staff, 13 Feb 2010 (exact)
S6A_Q_HEAD = "AUTOCAR INDIA STAFF"
S6A_CARS = ("MARUTI 800", "ALTO · ITS SIBLING")                                  # generic shapes (DRAWN_CAR)
S6A_BUYERS = "BUYERS"
S6A_TAG = ("THE 800", "NOT UPGRADED", "FOR BS IV NORMS")                       # rule 5: not "tighter emission rules" (line 76)
S6A_NORMS = "BS IV EMISSION NORMS · APRIL 2010 ONWARD"
S6A_CITIES = ("13 BIG CITIES", "800 SALES STOPPED THERE")
S6A_TILES = "ILLUSTRATION · 1 TILE = 1 CITY · NOT A MAP"
S6A_SRC = ("NOT UPGRADED: " + SRC_ACI10, "13 CITIES FROM APRIL 2010: " + SRC_PTI23)
S6A_CITY_N = 13
assert _in_doc(S6A_Q, "Maruti has decided not to upgrade its entry level 800 model to meet the upcoming BS IV norms which come "
               "into effect in 13 cities from April this year.", "sales stopped in 13 cities from April 2010", "800 to drive out of 13 major cities")
assert "April 2010" in M800_STOP_13_CITIES and "BS IV" in M800_STOP_13_CITIES and "not upgraded" in M800_STOP_13_CITIES

# 6B (77-79) the last 800 (18 Jan 2014, Firebrick Red, to a dealership in Shillong); Raman's words (RECREATION); the whole run
# on 1A's scale (2,920 shapes = 73 trays) beside one year of FY2025-26 sales (60.6 trays): less than 15 months, COMPUTED
S6B_HEAD = "THE WHOLE RUN · 1983–2014"
S6B_TAG = ("THE LAST 800", day_s(M800_LAST), "GURGAON PLANT", "‘FIREBRICK RED’", "TO SHILLONG", "PTI 2023 · DRIVESPARK 2014")
S6B_TAG_SRC = ("DATE: " + SRC_PTI23 + " · " + SRC_JA14, "COLOUR, SHILLONG: " + SRC_DS14)
S6B_RAMAN_HEAD = "C. V. RAMAN · EXECUTIVE DIRECTOR"
S6B_RAMAN_SRC = SRC_JA14[:9] + " (PTI) · " + SRC_JA14[-11:]                   # JUST-AUTO (PTI) · 10 FEB 2014
S6B_MADE = (M800_TOTAL_S, "MARUTI 800s MADE, IN ALL", f"IN ≈ {m800_years:.0f} YEARS · DEC 1983 – JAN 2014 · {COMPUTED}")
S6B_TRAYS = M800_TOKENS // TRAY_TOKENS                                          # 73 trays (2,920 shapes)
S6B_TRAYS_S = f"= {S6B_TRAYS} TRAYS"
S6B_SPLIT = (f"{M800_SPLIT_S[0]} SOLD IN INDIA", f"≈ {M800_SPLIT_S[1]} EXPORTED")   # 26.8 LAKH / ≈ 2.4 LAKH
S6B_YEAR = ("FY2025-26 · ONE YEAR'S SALES", A_R_FIG, f"= {TRAYS_FY26:.1f} TRAYS")
S6B_MONTHS = "= LESS THAN 15 MONTHS OF FY2025-26 SALES"
S6B_MONTHS_SUB = f"{M800_TOTAL_S} ÷ {A_R_FIG} A YEAR ≈ {M800_MONTHS:.1f} MONTHS · {COMPUTED}"
S6B_MONTHS_ROWS = ("= LESS THAN 15 MONTHS", f"OF FY2025-26 SALES · ≈ {M800_MONTHS:.1f} MONTHS · {COMPUTED}")   # two rows on screen
S6B_UNIT = UNIT_TOKEN + " · ONE TRAY = " + grp(TRAY_CARS) + " CARS"
S6B_SPAN = "DEC 1983 – JAN 2014"
S6B_SRCS = ("29.2, 26.8, 2.4 LAKH: " + SRC_PTI23, SRC_FY26)
assert S6B_RAMAN_SRC == "JUST-AUTO (PTI) · 10 FEB 2014" and S6B_TAG[5] == "PTI 2023 · DRIVESPARK 2014"
assert S6B_TAG[1] == "SAT 18 JAN 2014" and M800_LAST == date(2014, 1, 18) and M800_LAST_CAR.startswith("Firebrick Red")
assert _in_doc(RAMAN_Q, "C.V. Raman, executive director", "This 'Firebrick Red' 800 went to a dealership in Shillong.",
               "By then, the M800 clocked a cumulative production of 29.2 lakh units.",
               "The model sold a total of 26.8 lakh units in the domestic market and exported 2.4 lakh units")
assert S6B_TRAYS == 73 and S6B_TRAYS * TRAY_TOKENS == M800_TOKENS == 2_920 and S6B_SPLIT == ("26.8 LAKH SOLD IN INDIA", "≈ 2.4 LAKH EXPORTED")
assert S6B_MADE[2] == "IN ≈ 30 YEARS · DEC 1983 – JAN 2014 · COMPUTED" and S6B_YEAR[2] == "= 60.6 TRAYS"
assert S6B_MONTHS_ROWS[0] + " " + S6B_MONTHS_ROWS[1][:18] == S6B_MONTHS and S6B_UNIT == "ONE CAR SHAPE = 1,000 CARS · ONE TRAY = 40,000 CARS"
assert FIRST_DELIVERY.year == 1983 and FIRST_DELIVERY.month == 12 and M800_LAST.year == 2014 and M800_LAST.month == 1
assert M800_MONTHS < 15 and S6B_MONTHS_SUB == "29.2 LAKH ÷ 24,22,713 A YEAR ≈ 14.5 MONTHS · COMPUTED"

# 6C (80-81) why stop: Dhawan's words to AFP (2014) and just-auto's words (2014) on typed cards; question C answered
S6C_HEAD = "WHY STOP MAKING IT?"                                                 # 1C's question C, in its own words
S6C_DHAWAN_Q = "But people wanted a more modern car and sales were slowing."
S6C_DHAWAN_HEAD = "PUNEET DHAWAN · DGM (2014)"
S6C_JA_Q = "without considerable investment in re-engineering"
S6C_JA_HEAD = "JUST-AUTO, ON THE ENGINE AND THE NORMS"
S6C_ANSWER = ("QUESTION C", "ANSWER: THE COMPANY OUTGREW IT", "BUYERS · NEW NORMS · COST")   # rule 5: not line 81's words
assert _in_doc("Puneet Dhawan (DGM)", S6C_DHAWAN_Q, "\"" + S6C_JA_Q + "\" (just-auto's words)",
               "the engine could not meet tighter emission standards")
assert LOOPS[2][1].startswith("WHY STOP MAKING IT") and LOOPS[2][0] == S6C_ANSWER[0]

# 6D (82-84) Maruti Suzuki, dated: FY2025-26 (60.6 trays again), net sales, profit; the quarter to Sep 2026: a record, and the
# profit fall with the company's own reason
S6D_HEAD = "MARUTI SUZUKI NOW · DATED"
S6D_FY = ("FY2025-26 · APR 2025 – MAR 2026", A_R_FIG, f"CARS SOLD · = {TRAYS_FY26:.1f} TRAYS", SRC_FY26)
S6D_SALES = ("FY2025-26 · NET SALES", "≈ " + FY26_SALES_S)
S6D_PROFIT = ("FY2025-26 · NET PROFIT", "≈ " + FY26_PROFIT_S)
Q2_TRAYS = Q2FY27["total_units"] / TRAY_CARS                                     # 17.4 trays
S6D_Q2 = (Q2_LABEL, Q2_UNITS_S, "A RECORD", f"CARS SOLD · = {Q2_TRAYS:.1f} TRAYS", SRC_RES_Q2)
S6D_BARS = ("NET PROFIT · JUL–SEP QUARTER", "2025", "2026", "BAR LENGTH = NET PROFIT · ONE SCALE")
S6D_BAR_RATIO = Q2FY27["net_profit_rs"] / Q2FY27["net_profit_prev_rs"]          # 0.731
S6D_FALL = Q2_PROFIT_S.replace("-", "−")                                          # −26.9%
S6D_WHY = ("THE COMPANY'S REASON:", "“OWING TO MARK-TO-MARKET LOSSES ON INVESTED SURPLUS”")
S6D_WHY_ROWS = (S6D_WHY[0] + " " + S6D_WHY[1].split(" LOSSES ")[0], "LOSSES " + S6D_WHY[1].split(" LOSSES ")[1])   # two rows
S6D_BARS_TITLE = S6D_BARS[0] + " · ONE SCALE"
assert S6D_FY[1] == "24,22,713" and S6D_SALES[1] == "≈ ₹1.74 LAKH CRORE" and S6D_PROFIT[1] == "≈ ₹14,445 CRORE"
assert S6D_Q2[1] == "6,96,654" and round(Q2_TRAYS, 1) == 17.4 and S6D_Q2[3] == "CARS SOLD · = 17.4 TRAYS"
assert abs(S6D_BAR_RATIO - (1 + q2_profit_change)) < 1e-12 and round(1 - S6D_BAR_RATIO, 3) == 0.269 and S6D_FALL == "−26.9%"
assert _in_doc("highest-ever quarterly total sales volume of 696,654 units", "owing to mark-to-market losses on invested surplus")
assert S6D_WHY_ROWS == ("THE COMPANY'S REASON: “OWING TO MARK-TO-MARKET", "LOSSES ON INVESTED SURPLUS”")
assert Q2FY27["period"] == "Jul-Sep 2026" and Q2FY27["released"] == date(2026, 10, 27)

# 6E (85-86) the market value ONCE, dated and computed; the disclaimers painted in the world. PAST_RESULTS (the CARE wording)
# would type line 86 word for word: the world shows the same warning re-worded (the closing rows use it too)
S6E_HEAD = "ONE DAY'S MARKET VALUE"
S6E_FIG = MCAP_S                                                                  # ≈ ₹4.08 LAKH CRORE
S6E_DATED = SRC_MCAP                                                              # AS OF 29 DEC 2026 · COMPUTED FROM THE NSE CLOSE
S6E_CALC = (f"NSE CLOSE, {day_s(NSE_CLOSE['date'])}: {inr(NSE_CLOSE['rs'])} A SHARE",
            f"× {grp(SHARES_OUTSTANDING)} SHARES (31 MAR 2026)")
S6_PAST = "PAST RESULTS DON'T GUARANTEE FUTURE RETURNS"
S6E_WORLD = (NOT_ADVICE, S6_PAST)
assert S6E_CALC == ("NSE CLOSE, TUE 29 DEC 2026: ₹12,963 A SHARE", "× 31,44,02,574 SHARES (31 MAR 2026)")
assert mcap_rs == NSE_CLOSE["rs"] * SHARES_OUTSTANDING and S6E_FIG == "≈ ₹4.08 LAKH CRORE"
assert _in_doc("Close Tue 29 Dec 2026 = Rs 12,963.0", "Shares: 314,402,574 equity shares of Rs 5 (31 Mar 2026 and 2025)")

# 6F (87-94) four general lessons (stage 1's drafts; LESSONS[2] re-worded: it typed line 90's "chain around you"); Bhargava's line
# is spoken, not typed (his source only); the limits (re-worded: "a protected market" / "a government owner" / "reported tax
# help" would type line 93); Sorabjee's tax line attributed as his view; survivorship: a later "people's car", no name, no numbers
S6F_HEAD = "WHAT TO TAKE AWAY"
S6F_SUB = "GENERAL LESSONS · NOT ADVICE"
S6F_LESSONS = (LESSONS[0], LESSONS[1], "BUILD LOCAL SUPPLIERS", LESSONS[3])
S6F_LESSON_TITLE = tuple(f"LESSON {k} OF 4" for k in range(1, 5))
S6F_BHARGAVA = SRC_BHAR22
S6F_LIMITS_HEAD = "THE LIMITS"
S6F_LIMITS = ("PROTECTED MARKET", "GOVERNMENT OWNER", "TAX CONCESSIONS, REPORTED", "TIMING")
S6F_TAX_NOTE = ("“SEVERAL TAX CONCESSIONS WHICH FAVOURED MARUTI CARS”", SRC_SOR13 + " · HIS VIEW")
S6F_TAX_ROWS = ("“SEVERAL TAX CONCESSIONS", "WHICH FAVOURED MARUTI CARS”", "H. SORABJEE · HIS VIEW", "AUTOCAR INDIA · 14 DEC 2013")
S6F_SURV = ("SURVIVORSHIP", "ANOTHER “PEOPLE'S CAR”, LATER:", "BIG BOOKINGS, THEN IT FAILED")
assert _in_doc("Maruti succeeded in growing because it actually met the real needs of the market.",
               "several tax concessions which favoured Maruti cars", "also drew huge bookings and still failed")
assert " ".join(S6F_TAX_ROWS[:2]) == S6F_TAX_NOTE[0] and S6F_TAX_ROWS[3] == SRC_SOR13[14:]
assert LIMITS[:4] == ("A PROTECTED MARKET", "A GOVERNMENT OWNER", "REPORTED TAX HELP", "TIMING") and LIMITS[4] == "SURVIVORSHIP"
assert [s.split()[-1] for s in S6F_LIMITS[:2]] == ["MARKET", "OWNER"] and S6F_LESSONS[3] == "RUNNING COST COUNTS"

# ------------------------------------------------------------------------- the finale (lines 95-96) and the end screen
FIN_1983 = "1983 · ALL OF INDIA"                                                  # rule 5: not line 95's "the whole country"
FIN_DAYS = A_DAYS_FIG                                                             # ≈ 6 DAYS
END_ROWS = (NOT_ADVICE, S6_PAST)                                                  # the closing rows under the hall
assert FIN_DAYS == "≈ 6 DAYS" and A_L_SUB.startswith("ALL OF INDIA") and END_ROWS[0] == "FOR EDUCATION ONLY · NOT INVESTMENT ADVICE"
