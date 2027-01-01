# ======================================================================================================================
# ============================== THE STAGE-4 BLOCK (chapter VI and the finale, 1 Jan 2027 UTC): every on-screen string ===
# Built ONLY from the MODEL BLOCK, the FILM BLOCK and the STAGE-2 / STAGE-3 BLOCKS above (no new research). Every string that
# carries a figure is computed here and asserted; chapters/ch06.py and finale.py read them as F.NAME. Plotted points come from
# the embedded data only (TRI_LAST month-end closes, TRI_DAYS, SIP_FY_TOTAL, SIP_ACCOUNTS, W10 via S4A_TOKENS). A RECREATION
# line stands word for word in the research docstring (_q2). No cause is given for any fall; no reason for any stop.
# ======================================================================================================================

# ================================================================ CHAPTER VI · STAYING POWER (lines 78-93)
# ---- 6A (78-79): the latest decade (PAST) with its falls; AMFI's yearly SIP money, FY 2020-21's dip beside the index's year
S6A_HEAD = "THE MOST RECENT TEN YEARS"
S6A_WIN = f"{my(LATEST10['start'])} – {my(LATEST10['end'])}"                          # "JAN 2017 – DEC 2026"
S6A_XIRR = "XIRR " + pct(LATEST10["xirr"]) + " A YEAR"                                 # "XIRR 11.8% A YEAR" (as 1A / 4B)
S6A_VAL = lakh_s(LATEST10["value"])                                                   # "₹22.1 LAKH"
S6A_IN = f"{lakh_s(LATEST10['invested'], 0)} IN"                                      # "₹12 LAKH IN"
S6A_VALUED = f"VALUED {dmy(LATEST10['end'])} · COMPUTED"                              # "VALUED 31 DEC 2026 · COMPUTED"
_d6 = sorted(set([TRI_LAST[ym] for ym in TRI_LAST if (2017, 1) <= ym <= (2026, 12)]
                 + [(d, TRI_DAYS[d]) for d in (CRASH_2020["peak"], CRASH_2020["low"], date(2026, 1, 2), date(2026, 3, 30))]))
S6A_PATH = [(d, v) for d, v in _d6]                                                   # month-end closes + the marked days
S6A_AXIS = "INDEX · MONTH-END CLOSES"
S6A_FALLS = ((_pct_s(fall_2020, 0), f"{CRASH_2020['peak'].day} JAN – {CRASH_2020['low'].day} MAR 2020"),
             (_pct_s(fall_2026, 0), "2 JAN – 30 MAR 2026"))
S6A_FALL_NOTE = "HIGH TO LOW, BY DAY · COMPUTED"
S6A_YEARS = [(y, str(y)) for y in (2017, 2020, 2023, 2026)]
assert S6A_WIN == "JAN 2017 – DEC 2026" and S6A_XIRR == "XIRR 11.8% A YEAR" and S6A_VAL == "₹22.1 LAKH" and S6A_IN == "₹12 LAKH IN"
assert LATEST10["invested"] == 12 * LAKH and LATEST10["months"] == 120 and S6A_VALUED == "VALUED 31 DEC 2026 · COMPUTED"
assert len(S6A_PATH) == 120 + 3 and all(a[0] < b[0] for a, b in zip(S6A_PATH, S6A_PATH[1:]))          # 30 Mar 2026 is both
assert S6A_PATH[0][0] == TRI_LAST[(2017, 1)][0] and S6A_PATH[-1] == TRI_LAST[(2026, 12)]
assert S6A_FALLS == (("−38%", "14 JAN – 23 MAR 2020"), ("−15%", "2 JAN – 30 MAR 2026"))
assert TRI_DAYS[date(2026, 1, 2)] == max(v for d, v in S6A_PATH if d.year == 2026 and d.month <= 3)    # the 2026 high, then the low
assert TRI_DAYS[date(2026, 3, 30)] == min(v for d, v in S6A_PATH if d.year == 2026)

S6A_FY_HEAD = "SIP MONEY IN EACH FINANCIAL YEAR"
S6A_FY_SUB = "₹ CRORE · " + SRC_AMFI_PAGE                                              # AMFI's yearly table (read 31 Dec 2026)
_FY10 = ["2016-17", "2017-18", "2018-19", "2019-20", "2020-21", "2021-22", "2022-23", "2023-24", "2024-25", "2025-26"]
S6A_FY = [(fy, SIP_FY_TOTAL[fy]) for fy in _FY10]                                     # ten full financial years, one scale
S6A_FY_LAB = {"2016-17": "FY 2016-17", "2020-21": "FY 2020-21", "2025-26": "FY 2025-26"}
S6A_FY_TICKS = [(v * LAKH, f"₹{v} LAKH CR") for v in (1, 2, 3)]                       # ₹ crore: 1 lakh crore = 1,00,000 crore
S6A_DIP = f"{MINUS}{abs(fy21_drop) * 100:.1f}%"                                       # "−4.0%"
S6A_DIP_SUB = ("THE ONLY YEAR BELOW", "THE ONE BEFORE · COMPUTED")
S6A_IDX = "INDEX +" + pct(tri_fy21)                                                   # "INDEX +72.5%"
S6A_IDX_SUB = (f"{dmy(TRI_LAST[(2020, 3)][0])} – {dmy(TRI_LAST[(2021, 3)][0])}", "NIFTY 50 TRI · COMPUTED")
assert S6A_FY[0] == ("2016-17", 43_921) and S6A_FY[-1] == ("2025-26", 349_589) and max(v for _f, v in S6A_FY) < 3.6 * LAKH
assert S6A_DIP == "−4.0%" and S6A_IDX == "INDEX +72.5%" and S6A_IDX_SUB[0] == "31 MAR 2020 – 31 MAR 2021"
assert [fy for fy, v in zip(_FY10[1:], [b / a - 1 for (_x, a), (_y, b) in zip(S6A_FY, S6A_FY[1:])]) if v < 0] == ["2020-21"]

# ---- 6B (80-82): new SIPs vs SIPs discontinued or tenure completed, Apr-Nov 2026; Oct 2026 lit; AMFI's footnote (R4)
S6B_HEAD = "NEW SIPS · SIPS ENDED"
S6B_SUB = "EACH MONTH, APR – NOV 2026 · LAKH ACCOUNTS"
_M6 = ["Apr-26", "May-26", "Jun-26", "Jul-26", "Aug-26", "Sep-26", "Oct-26", "Nov-26"]
S6B_PAIRS = [(k[:3].upper(), SIP_ACCOUNTS[k][1], SIP_ACCOUNTS[k][2]) for k in _M6]   # (month, new registered, discontinued or completed)
S6B_LEG = ("LEFT BAR: NEW SIPS REGISTERED", "RIGHT BAR: DISCONTINUED OR TENURE COMPLETED")
S6B_SRC = SRC_AMFI_PAGE
S6B_TICKS = [(v, str(v)) for v in (20, 40, 60)]
S6B_OCT = ("OCT 2026", f"{SIP_ACCOUNTS['Oct-26'][1]:.2f} LAKH", f"{SIP_ACCOUNTS['Oct-26'][2]:.2f} LAKH")
S6B_OCT_LAB = ("NEW SIPS:", "ENDED:")
S6B_SEP = (f"SEP 2026: INDEX {_pct_s(tri_sep_2026)}", f"{dmy(TRI_LAST[(2026, 8)][0])} – {dmy(TRI_LAST[(2026, 9)][0])} · COMPUTED")
S6B_IDX = [(ym, TRI_LAST[ym][1]) for ym in sorted(TRI_LAST) if (2026, 3) <= ym <= (2026, 11)]   # the index under the pairs
S6B_IDX_NOTE = "NIFTY 50 TRI · MONTH-END CLOSES"
assert [p[0] for p in S6B_PAIRS] == ["APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV"]
assert S6B_OCT == ("OCT 2026", "50.68 LAKH", "59.12 LAKH") and max(max(n, d) for _m, n, d in S6B_PAIRS) < 70
assert S6B_SEP == ("SEP 2026: INDEX −6.0%", "31 AUG 2026 – 30 SEP 2026 · COMPUTED") and len(S6B_IDX) == 9
S6B_CARD_HEAD = "AMFI · SIP TABLE · FOOTNOTE"
S6B_CARD = ("“No. of SIPs discontinued*/ tenure completed”",
            "“* … the SIPs where - 3 consecutive instalments",
            "with respect to daily, weekly, fortnightly, and",
            "monthly intervals … are failed, are treated as",
            "ceased/discontinued.”")
_q2("No. of SIPs discontinued*/ tenure completed")
_q2("the SIPs where - 3 consecutive instalments with respect to daily, weekly, fortnightly, and monthly intervals")
_q2("are failed, are treated as ceased/discontinued.")
assert "3 consecutive instalments" in S6B_CARD[1] and "tenure completed" in S6B_CARD[0]
S6B_NONE = "NO REASONS RECORDED"
S6B_NONE_SUB = "THE TABLE COUNTS STOPS, NOT WHY"

# ---- 6C (83-84): stopping is not selling: new sacks stop arriving, the stack stays; a sale carries sacks out
S6C_HEAD = "STOP ≠ SALE"
S6C_STOP = ("STOPPED:", "NO NEW SACKS")
S6C_STAY = ("THE STACK STAYS", "EVERY UNIT STILL HELD")
S6C_SALE = ("A SALE:", "SACKS GO OUT")
S6C_FIX = "THE RESULT IS FIXED ONLY AT A SALE"
S6C_UNIT = UNIT

# ---- 6D (85-86): the timing gap, two US studies side by side, dated; DISPUTED
S6D_HEAD = "THE TIMING GAP · TWO US STUDIES"
S6D_SUB = "INVESTORS' RETURN VS THEIR FUNDS' RETURN"
S6D_MSTAR = _split2(SRC_MSTAR)                                                        # "MORNINGSTAR · MIND THE GAP 2026" / "US FUNDS · ..."
S6D_M_VAL = "≈ 1.2 POINTS"
S6D_M_SUB = "PER YEAR · INVESTORS 8.7%, FUNDS 9.9%"
S6D_FAJ = ("FAJ STUDY · 12 MAY 2026", "SAME US DATA, RE-MEASURED")
S6D_F_VAL = "0.10 POINT"
S6D_F_SUB = "PER YEAR, BY ITS COUNT"
S6D_DISPUTED = "DISPUTED"
S6D_TICKS = [(v, f"{v:.1f}") for v in (0.0, 0.5, 1.0, 1.5)]
S6D_AXIS = "PERCENTAGE POINTS PER YEAR · ONE SCALE FROM 0"
assert S6D_MSTAR == ("MORNINGSTAR · MIND THE GAP 2026", "US FUNDS · DECADE TO DEC 2025") and " · ".join(S6D_MSTAR) == SRC_MSTAR
assert "about 1.2 percentage points per year" in _DOC and "earned 8.7% per year" in _DOC and "9.9% aggregate" in _DOC
assert "only 0.10% per year" in _DOC and "12 May 2026" in _DOC and "on the same sample" in _DOC and "US data only" in _DOC

# ---- 6E (87-92): not advice: five habits on slates (gerunds and questions, never orders), each lit on its line
S6E_NOT = "NOT ADVICE"
S6E_SUB = "HABITS, AS QUESTIONS"
S6E_SLATES = (("1", "KNOWING", ("A SACK BUYS", "UNITS, NOT", "A RETURN")),
              ("2", "READING", ("WHAT RATE", "WAS ASSUMED?")),
              ("3", "ASKING", ("WHAT COST", "EACH YEAR?", "WHAT TAX?")),
              ("4", "DECIDING", ("BEFORE A FALL:", "WHAT WOULD", "IT MEAN?")),
              ("5", "CHECKING", ("STOP OR SALE?", "UNITS KEPT", "OR SOLD?")))
assert all(s[1].endswith("ING") for s in S6E_SLATES)                                  # habits (gerunds), never orders

# ---- 6F (93): which dates? F.EDUCATION in the world; the arrow out LEFT
S6F_ASK = "AND OF EVERY FIGURE:"
S6F_Q = "WHICH DATES?"
S6F_TAGS = (f"{my(BEST10['start'])} – {my(BEST10['end'])}", f"{my(WORST10['start'])} – {my(WORST10['end'])}")
S6F_EDU = EDUCATION
assert S6F_TAGS == ("OCT 2000 – SEP 2010", "APR 2010 – MAR 2020")

PAYOFF_OVERRIDE.update({6: ("CLOSED · VI · STAYING POWER", "STOP ≠ SALE · THE UNITS STAY", "HABITS, NOT ORDERS · WHICH DATES?")})

# ================================================================ THE FINALE (lines 94-96): 1A's two bins, big, with the 211 behind
S7_VAL = A_VAL                                                                         # "₹40.8 LAKH", "₹15.2 LAKH"
S7_WIN = S6F_TAGS                                                                      # their dates
S7_PAST = PAST_A                                                                       # "PAST · INDEX, NOT A FUND"
S7_XIRR = (pct(BEST10["xirr"]), pct(WORST10["xirr"]))                                  # "23.2%", "4.6%" (the histogram's two ends)
S7_COUNT = S4A_COUNT                                                                   # "211"
S7_COUNT_W = "WINDOWS"
S7_TOKENS = S4A_TOKENS                                                                 # 4A's grains again (the tokens ARE HIST10)
S7_END = (EDUCATION, "EVERY FIGURE DATED AND SOURCED", "PAST RESULTS, NOT A PROMISE")
assert S7_VAL == ("₹40.8 LAKH", "₹15.2 LAKH") and S7_PAST == "PAST · INDEX, NOT A FUND" and S7_XIRR == ("23.2%", "4.6%")
assert S7_COUNT == "211" and len(S7_TOKENS) == 211 and S7_END[0] == "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"
assert [b for b, _f in S7_TOKENS].count(int(WORST10["xirr"] * 100)) == 1 and [b for b, _f in S7_TOKENS].count(23) == 1   # the ends
