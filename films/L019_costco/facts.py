"""L019_costco: the fact base. Every constant, date label and assert of pipeline/specs/L001_costco.py, copied
(owner order, 15 Dec 2026: remakes use ONLY the old spec's facts; no new research, no new number).

    python3 films/L019_costco/facts.py        re-runs the asserts and prints the derived figures

Chapters read numbers from here (ctx.F). Nothing may be shown or said that is not in this file.

Sources of the old spec (checked 2026-11-21), verbatim:
  [R] Costco FY2026 Q4/full-year release (52 weeks ended Aug 30, 2026), dollars in millions.
  [K] Costco FY2026 Form 10-K (filed Oct 2026): members, Executive share of sales, SKUs, warehouses.
  [F] Fee increase effective Sept 1, 2024 (Costco announcement, widely reported): Gold Star $60->$65,
      Executive $120->$130, Executive 2% reward cap $1,000->$1,250. Previous increase: June 2017.
  [H] Company history: Price Club (Sol Price) opened 1976 in San Diego; first Costco opened 1983 in
      Seattle; $1.50 hot dog + soda since 1985; Costco and Price Club merged in 1993.
  Markup caps (14% / 15% Kirkland) are reported by press and analysts, not in filings, so said as "reportedly".
"""
# ---- date labels to put on screen next to the figures
FY = "FISCAL 2026"                                   # the year of every [R] / [K] figure
FY_LONG = "FISCAL 2026  ·  52 WEEKS ENDED AUG 30, 2026"
SRC_R = "COSTCO FY2026 RESULTS"
SRC_K = "COSTCO FY2026 FORM 10-K"
FEE_DATE = "SEPT 1, 2024"                            # the fee increase; the one before it: JUNE 2017
FEE_PREV = "JUNE 2017"
REPORTED = "AS REPORTED BY PRESS AND ANALYSTS, NOT IN COMPANY FILINGS"       # markup caps

# ---- [R] FY2026 and FY2025, $
NET_SALES, NET_SALES_25 = 297_247e6, 269_912e6
FEES, FEES_25 = 5_907e6, 5_323e6
MERCH_COSTS = 264_279e6
SGA = 27_190e6
OP_INC, OP_INC_25 = 11_685e6, 10_383e6
NET_INC = 9_226e6
REVENUE = NET_SALES + FEES
# ---- [K]
PAID = {2024: 76.2e6, 2025: 81.0e6, 2026: 84.1e6}    # paid members, fiscal year end
EXEC_MEMBERS = 42.3e6
EXEC_SALES_SHARE = 0.752
RENEW_US_CA, RENEW_WORLD = 0.923, 0.898
SKUS = 4000                 # "less than 4,000 active SKUs per warehouse"
WAREHOUSES = 939
WAREHOUSES_BY = {"US & PUERTO RICO": 647, "CANADA": 115, "OTHER COUNTRIES": 177}      # end of fiscal 2026 (old spec, hbars scene)
SUPERMARKET_ITEMS = "TENS OF THOUSANDS"              # "a typical supermarket carries tens of thousands" (no figure)
# ---- [F]
GOLD, EXEC, EXEC_REWARD, EXEC_CAP = 65, 130, 0.02, 1250
GOLD_OLD, EXEC_OLD = 60, 120
# ---- [H]
PRICE_CLUB_YEAR, PRICE_CLUB_CITY, FOUNDER = 1976, "SAN DIEGO", "SOL PRICE"
COSTCO_YEAR, COSTCO_CITY = 1983, "SEATTLE"
HOT_DOG_PRICE, HOT_DOG_YEAR = 1.50, 1985             # hot dog + soda combo
MERGER_YEAR = 1993
# ---- reported, not in filings
MARKUP_CAP, MARKUP_CAP_KIRKLAND = 0.14, 0.15
# ---- the one quoted phrase (old spec: quote scene, source "Costco FY2026 annual report (10-K)")
Q_MARGINS = "significantly lower gross margins than most other retailers"
# ---- examples (assumptions, not Costco figures): always carry EXAMPLE on screen
EX_SAVING = 0.05                                     # "say Costco saves you five percent": an assumption
EX_SPEND_LOW, EX_SPEND_HIGH = 2000, 6000             # the two Executive examples
EX_ROLLS = 36                                        # "thirty-six rolls you need is a deal"

# ---- derived numbers (every spoken one is asserted; copied from the old spec)
assert sum(WAREHOUSES_BY.values()) == WAREHOUSES
assert abs(REVENUE - 303_154e6) < 1                      # matches reported total revenue
assert abs(REVENUE - MERCH_COSTS - SGA - OP_INC) < 1e6   # statement ties out
gross_margin = (NET_SALES - MERCH_COSTS) / NET_SALES     # cents kept per sales $ before running costs
fee_share_rev = FEES / REVENUE
fee_share_op = FEES / OP_INC
op_margin = OP_INC / REVENUE                             # old spec: f"{OP_INC / REVENUE * 100:.1f}¢ operating profit"
merch_margin = (OP_INC - FEES) / NET_SALES               # operating profit from products per sales $
op_without_fees = OP_INC - FEES
fee_growth = FEES / FEES_25 - 1
exec_member_share = EXEC_MEMBERS / PAID[2026]
breakeven = (EXEC - GOLD) / EXEC_REWARD                  # Executive upgrade: spend at which 2% back = $65 extra
gold_breakeven = GOLD / EX_SAVING                        # example: 5% saving vs usual store
cap_spend = EXEC_CAP / EXEC_REWARD
new_members = PAID[2026] - PAID[2024]
ex_low_back, ex_high_back = EX_SPEND_LOW * EXEC_REWARD, EX_SPEND_HIGH * EXEC_REWARD
ex_low_net, ex_high_net = ex_low_back - (EXEC - GOLD), ex_high_back - (EXEC - GOLD)

assert 302e9 < REVENUE < 304e9            # "just over three hundred and three billion"
assert 297e9 < NET_SALES < 297.5e9        # "almost three hundred billion" / "$297B"
assert 0.110 < gross_margin < 0.112       # "about eleven cents"  (so about eighty-nine cents went to buy the products)
assert 0.019 < fee_share_rev < 0.02       # "less than two percent"
assert 0.50 < fee_share_op < 0.51         # "about half"
assert 0.038 < op_margin < 0.04           # "less than four cents on every dollar"  (3.9 cents)
assert 0.019 < merch_margin < 0.02        # "about two cents"
assert 9.2e9 < NET_INC < 9.3e9            # "over nine billion"
assert 0.10 < fee_growth < 0.12           # "about eleven percent"
assert 0.50 < exec_member_share < 0.51    # "about half"
assert gold_breakeven == 1300             # "about thirteen hundred dollars"
assert 105 < gold_breakeven / 12 < 112    # "roughly a hundred and ten a month"
assert op_without_fees < 6e9              # "under six billion"
assert breakeven == 3250                  # "three thousand two hundred and fifty"
assert cap_spend == 62500                 # "sixty-two thousand five hundred" (cut from the film's script)
assert 7.8e6 < new_members < 8.0e6        # "almost eight million"
assert (ex_low_back, ex_low_net) == (40, -25) and (ex_high_back, ex_high_net) == (120, 55)
assert round(RENEW_US_CA * 100) == 92 and round(RENEW_WORLD * 100) == 90
assert round(EXEC_SALES_SHARE * 100) == 75            # "about three quarters"

if __name__ == "__main__":
    print(f"revenue {REVENUE/1e9:.1f}B  net sales {NET_SALES/1e9:.1f}B  gross margin {gross_margin:.2%}  op margin {op_margin:.2%}")
    print(f"fees {FEES/1e9:.2f}B = {fee_share_rev:.2%} of revenue, {fee_share_op:.1%} of operating profit; without fees {op_without_fees/1e9:.2f}B")
    print(f"products: {merch_margin:.2%} operating profit per sales $;  fee growth {fee_growth:.1%};  executive {exec_member_share:.1%} of paid members")
    print(f"gold break-even ${gold_breakeven:,.0f}/yr (${gold_breakeven/12:,.0f}/month at {EX_SAVING:.0%}); executive break-even ${breakeven:,.0f}/yr; cap spend ${cap_spend:,.0f}")
    print("all asserts pass")
