"""L018_airlines: the fact base. Every constant, date label and assert is copied from the old spec
pipeline/specs/L005_airlines.py (owner order 15 Dec 2026: remake, no new research, no new number).
Chapters take on-screen figures from here (ctx.F.<NAME>), never from memory.   python3 facts.py  re-runs the asserts.

Sources (checked 2026-11-22, copied from the old spec):
  [I]  IATA press release "Middle East disruptions, high fuel prices halve airline industry profitability"
       (7 June 2026) + IATA "Industry Statistics" fact sheet (updated 6/2026, next update 12/2026).
       2025 = estimate, 2026 = forecast. Historical data subject to revision (2020 loss now $137.7B;
       IATA's Aug 2021 first count was $126.4B).
  [C]  IATA Chart of the Week "Profits and Margins to Shrink in 2026 - but Remain Positive" (19 June 2026):
       "the industry has never posted a net profit margin higher than 5%".
  [B]  US Bureau of Transportation Statistics release "US Airlines gained $6.0 billion in 2025, a decrease
       over 2024" (May 12, 2026): scheduled passenger airlines, systemwide.
  [D]  Delta Air Lines December quarter and full-year 2025 results (Jan 13, 2026).
  [A]  American Airlines Group 2025 Form 10-K (Feb 2026) + Q4/FY2025 earnings release (Jan 27, 2026).
  [U1] United Airlines Holdings Form 8-K (report date June 12, 2020, signed June 15, 2020): "Multiplying MPH
       2019 EBITDA by a factor of 12 equates to a MileagePlus valuation of approximately $21.9 billion."
  [U2] Exhibit 99.1 to that 8-K (MileagePlus investor presentation, June 15, 2020): "$1.8 billion & 34%
       2019 EBITDA and margin"; "~$5.3B cash flows from sales in 2019"; "Over 100 million total members".
  [U3] United press release, July 2, 2020: $3.8B 6.50% MileagePlus senior secured notes + $3.0B term loan.
  [W]  Berkshire Hathaway 2007 shareholder letter (published Feb 2008), verbatim from the PDF.
  Break-even load factor: IATA doesn't publish it in the public release/fact sheet, so the per-flight
  example is our own rough illustration from IATA's 2026 averages (said as such on screen).
"""
# ---- [I] global industry, USD
REV_26, EXP_26, EBIT_26, NET_26 = 1165e9, 1117e9, 48.0e9, 23.0e9
NET_25 = 45.0e9
FUEL_26, FUEL_25, FUEL_SHARE_26 = 350e9, 252e9, 0.314
LABOR_26, LABOR_SHARE_26 = 271e9, 0.242
NONFUEL_26 = 767e9
PAX_26 = 5085e6                 # segment passengers
PER_PAX_26 = 4.5                # net profit per departing passenger, $
LF_26 = 0.84                    # passenger load factor (record)
PAX_REV_26, ANC_26, CARGO_26 = 839e9, 165e9, 162e9
NET_MARGIN = {2019: 0.031, 2023: 0.043, 2024: 0.037, 2025: 0.042, 2026: 0.020}
NET_PROFIT = {2020: -137.7e9, 2021: -40.4e9, 2022: -3.5e9, 2023: 40.5e9, 2024: 37.7e9, 2025: 45.0e9, 2026: 23.0e9}
PER_PAX_2020 = -77.4
CARGO_REV = {2019: 101, 2020: 140, 2021: 210, 2022: 206, 2023: 139, 2024: 147, 2025: 151, 2026: 162}  # $B
EBITDAR_MARGIN_2019 = 0.182
# ---- [C]
MAX_NET_MARGIN_EVER = 0.05
# ---- [B] US scheduled passenger airlines, 2025
US_NET_25, US_OPREV_25, US_BAGS_25, US_CHANGE_25 = 6.0e9, 252.6e9, 7.4e9, 1.1e9
# ---- [D] Delta FY2025, $
DAL_AMEX, DAL_REV, DAL_PRETAX = 8.2e9, 63.364e9, 6.185e9
DAL_PREMIUM = {2024: 20.599e9, 2025: 22.097e9}
DAL_MAIN = {2024: 24.497e9, 2025: 23.391e9}
# ---- [A] American FY2025
AAL_PARTNER_CASH, AAL_NET = 6.2e9, 111e6
# ---- [U1-U3] United MileagePlus
MP_VALUE, MP_EBITDA_2019, MP_MARGIN_2019, MP_MULT = 21.9e9, 1.8e9, 0.34, 12
MP_NOTES, MP_LOAN = 3.8e9, 3.0e9
U1_SENTENCE = ("Multiplying MPH 2019 EBITDA by a factor of 12 equates to a MileagePlus valuation of "
               "approximately $21.9 billion.")                       # verbatim, [U1]
# ---- [W] Buffett, Berkshire Hathaway 2007 letter: the words the old spec quotes (use only these on screen)
W_WORST = ("the worst sort of business is one that grows rapidly, requires significant capital to engender the "
           "growth, and then earns little or no money. Think airlines.")
W_ORVILLE = ("if a farsighted capitalist had been present at Kitty Hawk, he would have done his successors a huge "
             "favor by shooting Orville down.")
USAIR = [("1989", "BERKSHIRE BUYS US AIR PREFERRED"), ("SOON AFTER", "DIVIDEND STOPS"),
         ("1998", "SOLD AT A HEFTY GAIN"), ("NEXT DECADE", "AIRLINE GOES BANKRUPT TWICE")]

# ---- derived numbers (every spoken one is asserted)
assert abs(EXP_26 - FUEL_26 - NONFUEL_26) < 1e9 and abs(REV_26 - EXP_26 - EBIT_26) < 1e9   # release ties out
other_26 = NONFUEL_26 - LABOR_26
margin_26 = NET_26 / REV_26
rev_per_pax = REV_26 / PAX_26
fuel_labor = FUEL_SHARE_26 + LABOR_SHARE_26
other_share = 1 - fuel_labor
fuel_jump = FUEL_26 / FUEL_25 - 1
assert 1.16e12 < REV_26 < 1.17e12                  # "one point one seven trillion"
assert 0.0195 < margin_26 < 0.0205                 # "two percent"
assert abs(NET_26 / PAX_26 - PER_PAX_26) < 0.05    # "four dollars and fifty cents"
assert 228.5 < rev_per_pax < 229.5                 # "two hundred and twenty-nine dollars"
assert 0.0195 < PER_PAX_26 / rev_per_pax < 0.0200  # "about two cents of every dollar"
assert fuel_labor > 0.5                            # "more than half"
assert abs(other_26 - 496e9) < 1e9                 # "everything else"
assert 0.38 < fuel_jump < 0.40                     # "nearly forty percent"
assert 0.5 < NET_26 / NET_25 < 0.52                # "roughly in half"
assert max(NET_MARGIN.values()) < MAX_NET_MARGIN_EVER

# per-flight illustration (our example, built from IATA 2026 averages)
SEATS = 180
pax = round(SEATS * LF_26)
flight_rev = pax * rev_per_pax
flight_profit = pax * PER_PAX_26
breakeven_pax = pax - flight_profit / rev_per_pax
assert pax == 151                                  # "about a hundred and fifty-one passengers"
assert 34_500 < flight_rev < 34_700                # "about thirty-four thousand six hundred dollars"
assert 675 < flight_profit < 685                   # "about six hundred and eighty"
assert 3 * rev_per_pax > flight_profit             # "lose three passengers ... the profit with it"
assert 685 < 3 * rev_per_pax < 690                 # "about six hundred and ninety dollars"
assert 147.5 < breakeven_pax < 148.5               # "about a hundred and forty-eight passengers"
assert 0.815 < 148 / SEATS < 0.825                 # "about eighty-two percent full"

# shocks
lost_20_22 = -(NET_PROFIT[2020] + NET_PROFIT[2021] + NET_PROFIT[2022])
made_23_26 = NET_PROFIT[2023] + NET_PROFIT[2024] + NET_PROFIT[2025] + NET_PROFIT[2026]
assert 181e9 < lost_20_22 < 182e9                  # "about a hundred and eighty-two billion"
assert 146e9 < made_23_26 < 146.5e9                # "about a hundred and forty-six billion"
assert made_23_26 < lost_20_22                     # "still not enough to win it back"

# loyalty
aal_ratio = AAL_PARTNER_CASH / AAL_NET
amex_share = DAL_AMEX / DAL_REV
assert 55 < aal_ratio < 57                         # "about fifty-six times"
assert DAL_AMEX > DAL_PRETAX                       # "more than Delta's entire pre-tax profit"
assert abs(amex_share - 1 / 8) < 0.01              # "about one in every eight dollars"
assert abs(MP_EBITDA_2019 * MP_MULT - MP_VALUE) / MP_VALUE < 0.02   # 1.8B x 12 "about" 21.9B (1.8 is rounded)
assert MP_NOTES + MP_LOAN == 6.8e9                 # "six point eight billion"
assert MP_MARGIN_2019 > EBITDAR_MARGIN_2019        # generous comparison still favours miles

# fees, premium, cargo
assert US_BAGS_25 > US_NET_25                      # bags > whole US industry's after-tax profit
assert abs(US_BAGS_25 / US_OPREV_25 - 0.029) < 0.001
assert ANC_26 > CARGO_26                           # "more than air cargo"
prem_g = DAL_PREMIUM[2025] / DAL_PREMIUM[2024] - 1
main_g = DAL_MAIN[2025] / DAL_MAIN[2024] - 1
assert 0.07 < prem_g < 0.075 and -0.05 < main_g < -0.04   # "grew seven percent" / "fell five percent"
ticket_share = PAX_REV_26 / (PAX_REV_26 + ANC_26 + CARGO_26)
assert 0.715 < ticket_share < 0.725                # "about seventy-two cents of every dollar"

# traveller maths (hypothetical examples, labelled on screen)
FARE, MILES, MILES_NEW = 250, 25_000, 35_000
cpm, cpm_new = FARE / MILES * 100, FARE / MILES_NEW * 100     # cents per mile
loss = 1 - cpm_new / cpm
assert cpm == 1.0 and 0.71 < cpm_new < 0.72        # "one cent" / "about seven tenths of a cent"
assert 0.28 < loss < 0.29                          # "almost thirty percent"
CARD_FEE = 95
assert round(CARD_FEE / (cpm / 100)) == 9500        # "nine thousand five hundred dollars"
BAL, APR = 2000, 0.20
assert BAL * APR == 400 and BAL * cpm / 100 == 20  # "four hundred" vs "twenty"

if __name__ == "__main__":
    print(f"asserts pass: margin {margin_26:.2%} rev/pax ${rev_per_pax:.0f} flight rev ${flight_rev:,.0f} profit ${flight_profit:.0f} "
          f"BE pax {breakeven_pax:.1f} lost {lost_20_22/1e9:.1f}B made {made_23_26/1e9:.1f}B AAL x{aal_ratio:.0f} "
          f"amex {amex_share:.1%} tickets {ticket_share:.1%}")
